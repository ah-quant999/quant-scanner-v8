# -*- coding: utf-8 -*-
"""
v8/gen_national_team.py —— 「国家队活跃度」复合信号（盘后规则生成，落 data/NATIONAL_TEAM.js）

设计原则（主人铁律：绝不编造）：
  - 全部数值来自仓内真实数据源；
  - 任一子源缺失 ⇒ 该子项标「未接入/未就绪」，权重按比例重分给其余可用子项；
  - 本指标是「国家队托盘」的代理推算，卡面明确标注「代理·非实时」与「T+1 滞后说明」。
  - 汇金持仓环比（季报滞后约2年）胶囊已于 2026-11-04 应主人令移除：其权重本就 0%、与实时信号并列易误读，
    留卡无增量信息；历史数据仍存于 data/HUIJIN_HOLDINGS.js，需要时单独调用。

子信号（权重合计 100%，缺失项权重重分）：
  A. 宽基ETF净申购突变（30%）  ← ETF_NET_SUBSCRIPTION.js 官方「宽基」分类合计（全量口径，count 只）；
                                  缺失时兜底 ETF_SUBSCRIPTION_TYPE.js 股票型 top_sub 头部宽基（detail 注明非全量）
  B. 大金融相对强度（30%）     ← SECTOR_RS.js（银行/证券/保险/多元金融 relative_5d 均值）
  C. 大金融资金净流入（15%）   ← SECTOR_FUND_FLOW.js（sectors_in+out+top_list 合并池，关键词模糊匹配行业板块，
                                  净流入/净流出两侧都计入；概念名如「保险新进」不冒充行业资金）
  D. 宽基ETF放量异动（15%）    ← raw_data/broad_etf_volume.json（cloud_fetch_v8 f_broad_etf_volume·post_close 档：
                                  6 只头部宽基ETF 当日成交额/前20日均额 取最大倍数；仅大盘下跌日计护盘分，
                                  非下跌日按中性 50。push2his 为 cn-IP 硬约束源，17:20 selfhosted 落盘 →
                                  本生成器 20:50 消费；缺文件/过期 ⇒ D 未就绪、权重自动重分，不影响 A/B/C）
  （2026-11-05 主人令「找可靠新数据源，能说明国家队活跃度的」：D 路即「下跌日宽基ETF放量」——
    国家队护盘的经典公开指纹，数据可日频验证、无披露滞后；权重从 A/B/C 各让 5/5/5 而来。）

调度：.github/workflows/v8_national_team.yml 工作日 20:50 CST（GitHub Actions ubuntu-latest，
      Contents API 稳健推送）；18:20/19:20 两档盘后资金流链落盘后运行，上游未就绪则保留上版不写盘（宁缺勿错）。
"""
import json, os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

def load(p):
    try:
        s = open(os.path.join(ROOT, p), encoding='utf-8').read()
        return json.loads(s[s.index('{'):s.rindex('}')+1])
    except Exception as e:
        return None

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def bj_now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))

# ── A. 宽基ETF净申购突变 ──
# 口径（🟡 2026-12-16 审计修复 P1-2）：
#   旧实现只从「股票型 top_sub 前 5」里按名称/代码筛宽基 → 命中 588080、560010 两只 = 28.0 亿，
#   却标成「宽基净申购 28.0 亿（2 只宽基ETF）」；而同源官方「宽基」分类（181 只）合计仅 6.5 亿——
#   相差 4 倍：拿「头部 2 只」冒充「全量宽基口径」，且易被单只 ETF 扭曲。
#   现改为：① 优先读同源 ETF_NET_SUBSCRIPTION.js 的官方「宽基」分类合计（全量口径 · 注明只数）；
#          ② top_sub 老口径仅作兜底，detail 如实写「仅头部 N 只·非全量口径」。
KW_BROAD = ['沪深300','中证500','中证1000','50ETF','科创50','创业板','中证A500','中证2000',
            '300ETF','华夏300','500ETF','1000ETF','A500','科创综']
BROAD_CODES = {'588000','510050','510300','510500','512100','159915','510310','510330',
               '512500','560010','588080','159919','510180','510880','515800','563000','561550','563300'}
a_val = None; a_detail = None; a_ready = False; a_src = ''
leg = load('data/ETF_NET_SUBSCRIPTION.js')
if leg:
    bcat = ((leg.get('categories') or {}).get('宽基') or {})
    bnet = bcat.get('net_amount_yi')
    if bnet is not None:
        a_val = round(float(bnet), 1)
        a_detail = '宽基净申购 %.1f 亿（官方宽基分类 %s 只·全量口径）' % (
            a_val, bcat.get('count') or len(bcat.get('top_sub') or []))
        a_ready = True
        a_src = 'official_broad'
e = load('data/ETF_SUBSCRIPTION_TYPE.js')
if not a_ready and e:
    stock = (e.get('categories') or {}).get('股票型') or {}
    subs = stock.get('top_sub') or []
    broad = [s for s in subs
             if any(k in (s.get('name') or '') for k in KW_BROAD) or (s.get('code') in BROAD_CODES)]
    if broad:
        net = sum((s.get('d_amount_yi') or 0) for s in broad)
        a_val = round(net, 1)
        a_detail = '宽基净申购 %.1f 亿（仅头部 %d 只宽基ETF·非全量口径；官方宽基分类合计未取到）' % (net, len(broad))
        a_ready = True
        a_src = 'eastmoney_topsub'

# ── B. 大金融相对强度 ────────────────────────────────────────────────
KW_FIN = ['银行','证券','保险','多元金融']
b_val = None; b_detail = None; b_ready = False
rs = load('data/SECTOR_RS.js')
if rs and rs.get('sectors'):
    fins = [s for s in rs['sectors'] if (s.get('name') or '') in KW_FIN]
    if fins:
        rels = [ (s.get('relative_5d') or 0) for s in fins ]
        b_val = round(sum(rels)/len(rels), 2)
        b_detail = '大金融 relative_5d 均值 %.2f%%（%s）' % (b_val, '/'.join(s.get('name') for s in fins))
        b_ready = True

# ── C. 大金融资金净流入 ──────────────────────────────────────────────
# 🟡 2026-12-16 审计修复（P1-1）：
#   旧实现用 KW_FIN（银行/证券/保险/多元金融）**精确匹配** SECTOR_FUND_FLOW 的 sectors_in/top_list
#   名单名 ⇒ 东财板块名是「国有大型银行Ⅲ」「保险新进」这类细分/概念名，精确匹配 0 命中 ⇒
#   c_ready=False（误判未就绪，15% 权重重分）；且只看 sectors_in/top_list，完全不看 sectors_out
#   （净流出侧缺失）。
#   现改为：合并 sectors_in + sectors_out + top_list 成 name→(net,type) 池；每个关键词「精确优先
#   → 行业板块包含匹配」（如 国有大型银行Ⅲ→银行）；概念名（如「保险新进」≠保险行业资金）不冒充
#   行业资金。命中 ≥1 个即 c_ready，detail 写明命中来源与未命中项（不补齐、不编造）。
c_val = None; c_detail = None; c_ready = False
sf = load('data/SECTOR_FUND_FLOW.js')
if sf:
    _pool = {}
    for _k in ('sectors_out', 'sectors_in', 'top_list'):
        for x in (sf.get(_k) or []):
            _nm = (x.get('name') or '').strip()
            if not _nm:
                continue
            _prev = _pool.get(_nm)
            if _prev is None or abs(x.get('net') or 0) > abs(_prev[0]):
                _pool[_nm] = (x.get('net') or 0, x.get('type') or '')

    def _fin_pick(kw):
        if kw in _pool:
            return kw
        _cands = [nm for nm, (v, tp) in _pool.items() if kw in nm and tp == '行业']
        if not _cands:
            return None
        _cands.sort(key=lambda nm: (len(nm), -abs(_pool[nm][0])))
        return _cands[0]

    fin_net = 0.0; hit = []; miss = []
    for kw in KW_FIN:
        _nm = _fin_pick(kw)
        if _nm is None:
            miss.append(kw)
            continue
        _v = _pool[_nm][0]
        fin_net += _v
        hit.append(('%s→%s %.1f' % (kw, _nm, _v)) if _nm != kw else ('%s %.1f' % (kw, _v)))
    if hit:
        c_val = round(fin_net, 1)
        c_detail = '大金融净流入 %.1f 亿（%s%s）' % (
            fin_net, ';'.join(hit),
            ('；%s 行业榜未命中(未计入)' % '/'.join(miss)) if miss else '')
        c_ready = True

# ── D. 宽基ETF放量异动（护盘指纹，2026-11-05 主人令新接入）──────────
# 口径见文档头。仅大盘下跌日放量计护盘分（50 + (ratio-1)*33，ratio≥2.5≈满分），
#   非下跌日按中性 50 计（放量不判护盘，不编造语义）；数据缺失/过期 ⇒ 未就绪重分权。
d_val = None; d_detail = None; d_ready = False; d_base = None; d_down = None
bv = load('raw_data/broad_etf_volume.json')

# ── 🎯 2026-12-08 一劳永逸：「最近一个已收盘交易日」统一基准日 ──────────
# 血证（2026-12-08 主人报「实时数据盘前没更新」）：
#   12-07（周一）盘后 20:50 档 cron 哑火 → 当日未重算；12-08 08:37 A 源（上交所份额）
#   才把 12-07 份额推上 main，而 workflow_run 兜底被旧窗口 UTC T07–T15（北京 15:00–23:59）
#   挡掉 ⇒ 早上 08:44 主链完成后生不成新卡，卡面 data_date 卡在 12-04 长达两个交易日。
# 根因二层：
#   ① 口径错位：旧 data_date 直接取 A 源（T+1 份额披露日），天然比 B/C 盘后源落后一天，
#      于是「20:50 正常跑」也总是显示前一天，用户无法分辨「正常滞后」与「真断更」；
#   ② 调度错位：唯一能拿到 T-1 份额的早晨时段被窗口排除。
# 现统一以「最近一个已收盘交易日」为基准日（盘前/盘中取昨日，收盘后取今日，周末回退），
#   A 源披露日单列 a_data_date，卡面不再因 T+1 滞后而误显陈旧。
def _last_closed_day(now):
    d = now.date()
    if now.hour < 15:                      # 今日尚未收盘（盘前/盘中）
        d = d - datetime.timedelta(days=1)
    while d.weekday() >= 5:                # 周六/周日回退到周五
        d = d - datetime.timedelta(days=1)
    return d.strftime('%Y-%m-%d')

_nt_dt0 = bj_now()
_d_today = _last_closed_day(_nt_dt0)       # D 路（收盘定稿口径）与 data_date 同基准
if bv and bv.get('ratio_max') and bv.get('data_date') == _d_today:
    d_val = round(float(bv['ratio_max']), 2)
    d_down = bool(bv.get('down_day'))
    d_base = (50 + (d_val - 1) * 33.0) if d_down else 50.0
    d_detail = '%s 当日成交 %.1f 亿 = 20日均 %.2f×（%s）' % (
        bv.get('ratio_etf') or '宽基ETF',
        float(bv.get('amount_max_yi') or 0), d_val,
        '大盘%s' % (('跌 %.2f%%' % bv['index_chg_pct']) if bv.get('index_chg_pct') is not None else '下跌日') if d_down else '非下跌日·放量不判护盘')
    if bv.get('ok_count'):
        d_detail += '，覆盖 %d/6 只' % int(bv['ok_count'])
    d_ready = True

# ── 🛡️ 盘后新鲜度闸门（防假新鲜·主人令 09-23，2026-12-08 改「数据归属日」判据） ──
# 目的不变：上游未就绪时保留上版不写盘（宁缺勿错）。
# 🔴 2026-12-08 一劳永逸修法（血证见上方基准日注释）：原判据「C 源 update_time 必须是
#   『今日』且 hour ≥ 15」有两个硬伤：
#     ① 数据落盘时刻 ≠ 数据所属交易日 —— 12-07 的盘后资金流实测 12-08 04:56 才落盘
#        （push2his 限速+重试），旧判据在 20:50 与次日早盘两个时点都会把它判成「未就绪」；
#     ② 早盘补算（唯一能拿 T-1 份额的时段）被 hour<15 全时段封死。
#   更严重的是「反向污染」（2026-12-08 09:40 实测）：盘中 09:32 的 SECTOR_FUND_FLOW
#   被盘前/实时档写入后，旧判据只看到「今日且…」便放行 ⇒ C 路拿**盘中资金流**充当盘后值
#   （银行 +1.88 亿 = 开盘 2 分钟数据），整卡分数从 -5.8 翻成 +1.7，属口径错误。
#   现改为「先还原数据归属日，再与基准日比对」：
#     落盘时刻 <07:00 ⇒ 跨零点补跑 = 前一工作日盘后数据（周末回退到周五）；
#     ≥15:00        ⇒ 当日盘后数据；
#     07:00–15:00   ⇒ 盘前/盘中实时数据，**一律不用于盘后卡**（data_day=None）。
#   归属日 == 基准日才放行/计分，否则 C 标未就绪、权重重分（宁可少一路，不混时点）。
_nt_now = bj_now()
_sf_ut = (sf or {}).get('update_time') or ''
_sf_ok = False
_sf_data_day = None
_sf_age_h = None
if _sf_ut:
    try:
        _sf_dt = datetime.datetime.strptime(_sf_ut[:16], '%Y-%m-%d %H:%M')
        _sf_dt = _sf_dt.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
        _sf_age_h = (bj_now() - _sf_dt).total_seconds() / 3600.0
        _h = _sf_dt.hour
        if _h < 7:                                   # 跨零点补跑 ⇒ 前一工作日盘后
            _d = _sf_dt.date() - datetime.timedelta(days=1)
            while _d.weekday() >= 5:
                _d = _d - datetime.timedelta(days=1)
            _sf_data_day = _d.strftime('%Y-%m-%d')
        elif _h >= 15:                               # 当日盘后
            _sf_data_day = _sf_dt.strftime('%Y-%m-%d')
        else:                                        # 07:00–15:00 = 盘前/盘中实时，不可用于盘后卡
            _sf_data_day = None
        _sf_ok = (_sf_data_day == _d_today) and (-1.0 <= _sf_age_h <= 20.0)
    except ValueError:
        _sf_ok = False
if not _sf_ok and os.environ.get('NT_FORCE') != '1':
    print('⏸️ NATIONAL_TEAM: 盘后资金流未就绪（SECTOR_FUND_FLOW.update_time=%r, 归属日=%s, 基准日=%s, age=%s h），'
          '保留上版不写盘（宁缺勿错）'
          % (_sf_ut, _sf_data_day, _d_today, ('%.1f' % _sf_age_h) if _sf_age_h is not None else 'n/a'))
    sys.exit(0)
if not _sf_ok:
    print('⚠️ NATIONAL_TEAM: NT_FORCE=1 强制写盘（盘后资金流仍未就绪：%r）' % _sf_ut)
if _sf_data_day != _d_today:
    # C 路（大金融净流入）单独降级：时点不对就不用它的值，标未就绪让权重重分。
    # 仅在 NT_FORCE=1 强制写盘时走到这里（否则上面已 exit）；此时也不许拿错时点数据计分。
    c_ready = False
    c_val = None
    c_detail = ('大金融资金流为%s数据（归属日 %s ≠ 基准日 %s），不用于盘后卡'
                % ('盘前/盘中实时' if _sf_data_day is None else '旧',
                   _sf_data_day or '—', _d_today))

# ── 权重重分 + 计分 ─────────────────────────────────────────────────
W = {'A':30, 'B':30, 'C':15, 'D':25}
# 2026-11-05 主人令：接入 D 路（宽基ETF放量），A/B/C 各让 5 分。
# 2026-11-27 主人令「权重科学化」：A 40→30 / D 15→25（B30·C15 不变，合计100）。
#   理由（深交所 2026-11-30 停 ETF 实时申赎四指标引发的复核）：
#     A 路用上交所「基金份额日环比」= T+1 滞后 + 单点依赖（与所谓兜底老源同源，非真冗余）；
#     D 路用头部宽基 ETF 成交额/20日均额 = 公开行情、盘中即可得、不可能被任何停供通知影响。
#     故降低对滞后单点源的依赖、提高不可停源的权重。历史分不可直接横向对比（权重口径已变）。
ready = {'A':a_ready, 'B':b_ready, 'C':c_ready, 'D':d_ready}
base = {'A':50 + (a_val or 0)/2, 'B':50 + (b_val or 0)*4, 'C':50 + (c_val or 0)/3, 'D':(d_base if d_base is not None else 50)}
# 仅对就绪项计分；缺失项权重按比例分给就绪项
tot_w = sum(W[k] for k in W if ready[k])
score = 0.0
for k in ['A','B','C','D']:
    if ready[k]:
        score += clamp(base[k], 10, 100) * (W[k]/tot_w if tot_w else 0)
score = round(score, 1) if tot_w else None

def verdict(s):
    if s is None: return ('未就绪', '#9ca3af')
    if s >= 70: return ('高活跃·国家队明确托盘', '#ef5350')
    if s >= 55: return ('偏活跃', '#f59e0b')
    if s >= 40: return ('中性', '#38bdf8')
    return ('静默·未见托盘', '#26a69a')

vtxt, vcol = verdict(score)

# ── 一句话结论（规则拼装自子信号状态，数值全部来自真实源，禁编造） ──
sc_str = ('—' if score is None else '%.1f' % score)
def _oneline():
    if score is None:
        return '数据未就绪，无法给出结论。'
    parts = []
    if a_val is not None:
        if a_val > 40:   parts.append('宽基ETF净申购 %.1f 亿＝国资托盘指纹明确' % a_val)
        elif a_val >= 0: parts.append('宽基ETF净申购 %.1f 亿＝托盘力度中性' % a_val)
        else:            parts.append('宽基ETF净赎回 %.1f 亿＝未见托盘' % a_val)
    if b_val is not None:
        if b_val > 1:    parts.append('大金融强势')
        elif b_val < -1: parts.append('大金融弱势')
        else:            parts.append('大金融中性')
    if c_val is not None:
        parts.append('大金融资金净%s %.1f 亿' % ('流入' if c_val > 0 else '流出', abs(c_val)))
    if d_val is not None:
        if d_down and d_val >= 2:   parts.append('宽基ETF放量 %.2f×＝疑似托盘进场' % d_val)
        elif d_down and d_val >= 1.3: parts.append('下跌日宽基ETF温和放量 %.2f×' % d_val)
        elif d_down:               parts.append('下跌日宽基ETF未显著放量 %.2f×' % d_val)
        else:                      parts.append('非下跌日·放量信号中性 %.2f×' % d_val)
    if not parts:
        return '数据未就绪。'
    tail = ''
    if a_val is not None and b_val is not None:
        if a_val > 40 and b_val < -1:
            tail = '——国家队托指数、市场缩量轮动，回调低吸优于追高'
        elif a_val > 40 and b_val > 1:
            tail = '——托盘与市场共振，风险偏好可适度放宽'
        elif a_val <= 0 and b_val < -1:
            tail = '——无托盘且市场走弱，宜收紧防守'
    return '综合 %s（%s）：' % (sc_str, vtxt) + '，'.join(parts) + tail + '。'

subs = []
subs.append({
    'key':'A','name':'宽基ETF净申购突变','weight':W['A'],'ready':a_ready,'freq':'T+1',
    'value':a_val,'unit':'亿','detail':a_detail or '宽基ETF数据源（主源/老源）均未就绪',
    'status':('✅活跃' if (a_val is not None and a_val>40) else ('🟡中性' if (a_val is not None and a_val>=0) else ('❌净赎回' if a_val is not None else '—未就绪')))
})
subs.append({
    'key':'B','name':'大金融相对强度','weight':W['B'],'ready':b_ready,'freq':'盘后',
    'value':b_val,'unit':'%','detail':b_detail or 'SECTOR_RS.js 未就绪',
    'status':('✅强势' if (b_val is not None and b_val>1) else ('🟡中性' if (b_val is not None and b_val>=-1) else ('❌弱势' if b_val is not None else '—未就绪')))
})
subs.append({
    'key':'C','name':'大金融资金净流入','weight':W['C'],'ready':c_ready,'freq':'盘后',
    'value':c_val,'unit':'亿','detail':c_detail or 'SECTOR_FUND_FLOW.js 未就绪',
    'status':('✅流入' if (c_val is not None and c_val>0) else ('❌流出' if (c_val is not None and c_val<0) else ('—未就绪' if c_val is None else '🟡持平')))
})

subs.append({
    'key':'D','name':'宽基ETF放量异动','weight':W['D'],'ready':d_ready,'freq':'盘中',
    'value':d_val,'unit':'×','detail':d_detail or 'broad_etf_volume.json 缺失/过期（post_close 档未落盘）',
    # 2026-11-06 主人令·一劳永逸修复：下跌日 ratio∈[1.0,1.3) 原误标「❌缩量」——
    #   但 ratio>1 即「放量(扩张)」而非「缩量(萎缩)」，标签与真实数据/计分公式矛盾（伪造语义）。
    #   现按真实口径分级：>=2 放量护盘 / >=1.3 温和放量 / >=1.0 略放量 / <1.0 真缩量；非下跌日中性。
    'status':(('✅放量护盘' if (d_down and d_val>=2)
               else ('🟡温和放量' if (d_down and d_val>=1.3)
                     else ('🟡略放量' if (d_down and d_val>=1.0)
                           else ('❌缩量' if d_down else '🟡中性'))))
              if (d_ready and d_val is not None) else '—未就绪')
})

import re as _re
_rs_dd = str((rs or {}).get('data_date') or '')
_a_dd = str((e or {}).get('data_date') or '')
if not _re.match(r'^\d{4}-\d{2}-\d{2}$', _rs_dd):
    _rs_dd = ''      # B 源缺失/无 data_date ⇒ 不冒充，回落基准日


# 2026-12-16（审计 P1-1 连带）：lag_summary 改为按 ready 实况动态拼装 ——
#   旧版写死「盘后 2 路（B30+C15=45%）」，C 路未就绪时与该卡 ready_count=3/4、权重重分自相矛盾。
_lag = {'盘中': [], '盘后': [], 'T+1': []}
for _k, _slot in (('D', '盘中'), ('B', '盘后'), ('C', '盘后'), ('A', 'T+1')):
    if ready[_k]:
        _lag[_slot].append('%s %d%%' % (_k, W[_k]))


def _lag_txt(_slot):
    _ws = _lag[_slot]
    if not _ws:
        return '%s 0 路' % _slot
    _wsum = sum(int(x.split()[1].rstrip('%')) for x in _ws)
    return '%s %d 路（%s=%d%%）' % (_slot, len(_ws), '+'.join(x.split()[0] for x in _ws), _wsum)


_lag_summary = ' · '.join(_lag_txt(x) for x in ('盘中', '盘后', 'T+1'))
if not all(ready.values()):
    _lag_summary += '（未就绪：%s，权重已按比例重分）' % '/'.join(k for k in 'ABCD' if not ready[k])

out = {
    # 🎯 2026-12-08：卡面数据日 = 盘后定稿源（B 源 SECTOR_RS.data_date，与 D 路同基准）。
    # 旧版直接取 A 源披露日 ⇒ T+1 滞后被误读成「整卡断更」。A 源披露日单列 a_data_date。
    'data_date': _rs_dd or _d_today,
    'a_data_date': _a_dd or None,
    'update_time': bj_now().strftime('%Y-%m-%d %H:%M:%S'),
    'source_time': max(x for x in [(e or {}).get('update_time') or '',
                                   (rs or {}).get('update_time') or '',
                                   (sf or {}).get('update_time') or '',
                                   (bv or {}).get('update_time') or '']),
    'score': score,
    'verdict': vtxt,
    'verdict_color': vcol,
    'ready_count': sum(1 for k in ['A','B','C','D'] if ready[k]),
    'subs': subs,
    'method': '4 子信号加权（缺失项权重重分）；宽基ETF净申购30%（T+1·上交所份额日环比） + 大金融相对强度30%（盘后） + 大金融资金净流入15%（盘后） + 宽基ETF放量异动25%（盘中·头部宽基成交额/20日均额，护盘公开指纹）。'
              '2026-11-05 主人令新接入 D 路；2026-11-27 主人令权重科学化 A40→30 / D15→25（滞后单点源降权、不可停源升权，历史分不可横向对比）。'
              '汇金持仓环比胶囊已于 2026-11-04 移除（季报滞后约2年、权重0%、无增量信息）。',
    'disclaimer': '代理推算·非汇金官方实时持仓；宽基ETF净申购为最强国资托盘指纹，份额披露存 T+1 滞后，如实标注。'
                  '盘中实时可得的只有 D 路（成交额口径），A 路须等次日份额披露——两者不同时点，勿混读。不构成交易建议。',
    'lag_note': {'A': 'T+1（上交所份额次日披露）', 'B': '盘后（当日收盘后）',
                 'C': '盘后（当日收盘后）', 'D': '盘中（成交额实时，当日盘后亦可复核）'},
    'lag_summary': (_lag_summary
                    + ('' if (not _a_dd or _a_dd == (_rs_dd or _d_today)) else ('（A 路份额披露日 %s，落后卡面数据日）' % _a_dd))),
    'oneline': _oneline()
}

# ── 🛡️ 同源去重（防假新鲜·主人令 09-23）：四源 update_time 均未变 ⇒ 不写盘 ──
_prev_nt = load('data/NATIONAL_TEAM.js')
_prev_st = (_prev_nt or {}).get('source_time') or ''
if _prev_st and _prev_st == out['source_time']:
    if os.environ.get('NT_FORCE') == '1':
        print('⚠️ NATIONAL_TEAM: NT_FORCE=1 强制写盘（跳过同源去重）')
    else:
        print('⏸️ NATIONAL_TEAM: 四源 update_time 未变（%s），保留上版不写盘' % _prev_st)
        sys.exit(0)

with open(os.path.join(ROOT, 'data/NATIONAL_TEAM.js'), 'w', encoding='utf-8') as f:
    f.write('window.NATIONAL_TEAM = ' + json.dumps(out, ensure_ascii=False, indent=2) + ';')

print('✅ NATIONAL_TEAM.js 生成： score=%s verdict=%s ready=%d/4' % (score, vtxt, out['ready_count']))
for s in subs:
    print('  [%s] %s w%s%% %s %s val=%s %s' % (s['key'], s['name'], s['weight'], s.get('freq','-'), s['status'], s['value'], s['detail']))

