#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_verdict.py — 今日作战指令（唯一裁决卡）· 2026-11-26 主人令

主人原话：「我就是觉得现在卡片信息太多了，而我很混乱，我不知道该怎么买买多少买什么。
           我做 v8 就是想给我提供对大盘和持仓的判断，什么信号出现了我该进场该清仓，
           进多少出多少。希望你帮我全面整合一下，给一个综合研判。」

设计铁律（不得违反）：
  1. **纯合成器，零新预测**。所有数字只从已上线产物读，不新增任何模型/权重/回测。
     理由：2026-11-26 实测 17 个因子 0 个 PASS、共振 5 日 +0.01%、10 日 -0.30%
     ⇒ 现阶段「加法越多噪声越大」，本卡只做**收敛**（把 9 个信号收敛成 1 个动作）。
  2. **仓位取最小值**，不取平均：min(攻防档位, 情绪闸门, 风控系数) —— 保守优先，
     任一维度说不行就不行。这是唯一不易错的合成方式。
  3. **每个结论必须配「人话」+「依据数字」**，缺一不输出（主人要能自己复核）。
  4. **未样本外验证的规则必须自报家门**（caveat 字段强制非空），不许美化。
  5. 每日留痕：raw_data/history/verdict_YYYYMMDD.json 存当日全量输入 + 裁决，
     3-6 个月后即为「情绪周期当仓位闸门」的真样本（成本≈0）。

输入（全部本地 data/*.js，缺失自动降级不崩）：
  MARKET_TACTIC · MARKET_VERDICT · SENTIMENT_CYCLE · INDEX_QUOTES
  SECTOR_FUND_FLOW · SECTOR_FUND_FLOW_TREND · CRISIS_DATA · RISK_GUARD
  TOP10_DAILY · LIMIT_UP_HEATMAP
  （⚠️ 2026-11-26 起**不读 PORTFOLIO**：主人令「不用管我的持仓，只要给我判断」）

输出：
  raw_data/verdict.json                 → 由 update_v8 生成 data/V8_VERDICT.js
  raw_data/history/verdict_YYYYMMDD.json → 每日留痕（不注入前端）
"""
import os, re, json, sys
import urllib.request
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("V8_ROOT") or os.path.dirname(BASE)
DATA = os.path.join(ROOT, "data")
RAW = os.path.join(ROOT, "raw_data")
HIST = os.path.join(RAW, "history")
OUT = os.path.join(RAW, "verdict.json")

# 🔴 2026-11-30 主人令（截图「更新于 今日 13:53 盘中 短线」，问「这不是盘中高频更新么？」）：
#   根因：原来是 datetime.now()（无时区）⇒ 云端 ubuntu runner 是 UTC，写进 update_time 的时间
#   比北京时间少 8 小时，页面再把 21:53 读成「13:53 盘中」。
#   血证：commit 6cce6354d0 于 13:53:41Z 落地，file 里 update_time=13:53:38 —— 精确是 UTC。
#   修法：NOW 统一取北京时间（UTC+8），与全站时间口径同源。
TZ_CN = timezone(timedelta(hours=8))
NOW = datetime.now(TZ_CN)
TODAY = NOW.strftime("%Y-%m-%d")
# 🔴 2026-11-26 主人令「全站北京时间」：第 8 条榜单闸门显式 UTC+8，
#    期望日走仓内权威交易日历（休市日回退上一交易日），失败才回落当天。
TODAY_CN = datetime.now(TZ_CN).strftime("%Y-%m-%d")
# 🔴 2026-12-13 根因修复（缺陷 A 的真凶）：本文件此前**从未**把仓库根目录放进 sys.path。
#   直接 `python algorithms/gen_verdict.py` 时 sys.path[0]=algorithms/ ⇒ `import v8_date` 必失败
#   ⇒ EXPECT_DATE 静默回落纯日历日 ⇒ 周末/节假日前夜跑批「周五榜单 vs 周六期望日」必然误判陈旧，
#   叠加 validity 一票否决 ⇒ 可买额度永久 0。
try:
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
except Exception:
    pass
# 🔴 2026-12-15 修复（P0-1 盘前额度恒 0）：原 EXPECT_DATE = today_data_date()（= 今天交易日），
#   而 TOP10_DAILY 是每个交易日盘后（约 22:44）用当日收盘数据生成的（update_time = 前一交易日）
#   ⇒ 交易日全天（00:00 至当晚榜单产出前）恒判「榜单陈旧」⇒ 一票否决 ⇒ quota_pct=0「今天不买」，
#   只有当晚 22:44 算完榜才放行（已收盘，无法交易）。
#   现改用「此刻应有日期」：交易日 23:00 前 = 上一交易日；之后 = 当日；非交易日 = 最近交易日。
try:
    from v8_date import expected_board_date as _expected_board_date
    EXPECT_DATE = _expected_board_date(NOW)
except Exception as _e:
    # 回落时也先走交易日历，仍不行才用日历日。⚠️ 警告只写 stderr（stdout 被 workflow $(...) 捕获，
    # 多一行警告就 'Invalid format'，见 v8_date.py:55-69 历史 P0 注释）。
    try:
        from v8_date import last_trading_day as _ltd
        EXPECT_DATE = _ltd((NOW - timedelta(days=1)).strftime("%Y-%m-%d"))
        print("  ! v8_date.expected_board_date 异常(%s)，回落 last_trading_day(昨起)=%s"
              % (_e, EXPECT_DATE), file=sys.stderr)
    except Exception as _e2:
        EXPECT_DATE = TODAY_CN
        print("  ! v8_date 完全不可用(%s / %s)，expect_date 回落日历日 %s"
              % (_e, _e2, EXPECT_DATE), file=sys.stderr)


# ────────────────────────── 读取 data/*.js ──────────────────────────
def load_raw(name):
    """读 raw_data/<name> 纯 JSON，失败返回 {}。用于「卡已删、信号还要用」的数据。"""
    p = os.path.join(RAW, name)
    if not os.path.exists(p):
        return {}
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception as e:
        print("  ! load_raw %s 失败: %s" % (name, e))
        return {}


def load(name, win=None):
    """读 data/<name>.js 里的 window.<win> = {...}，失败返回 {}。
    win 缺省同 name（个别文件文件名与全局名不一致，如 PORTFOLIO.js → window.PORTFOLIO_DATA）。"""
    win = win or name
    p = os.path.join(DATA, name + ".js")
    if not os.path.exists(p):
        return {}
    try:
        s = open(p, encoding="utf-8", errors="ignore").read()
        m = re.search(r"window\." + win + r"\s*=\s*(\{.*\})\s*;?\s*$", s, re.S)
        if not m:
            m = re.search(r"window\." + win + r"\s*=\s*(\{.*\})", s, re.S)
        if not m:
            return {}
        return json.loads(m.group(1))
    except Exception as e:
        print("  ! load %s 失败: %s" % (name, e))
        return {}


def _f(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d


def _i(x, d=0):
    try:
        return int(float(x))
    except Exception:
        return d


def _datestr(x):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(x or ""))
    return "%s-%s-%s" % (m.group(1), m.group(2), m.group(3)) if m else ""


def _as_iso_date(x):
    """'12/15' / '2026-12-15 ...' → 'YYYY-MM-DD'（年份缺省取 TODAY 年）。"""
    s = str(x or "").strip()
    m = re.match(r"^(\d{1,2})/(\d{1,2})$", s)
    if m:
        return "%s-%02d-%02d" % (TODAY[:4], int(m.group(1)), int(m.group(2)))
    return _datestr(s)


def _as_trading_day(ds):
    """把 'YYYY-MM-DD' 归一到「当天或往前最近的 A 股交易日」；取不到就原值返回。

    🔴 2026-12-13 缺陷 A：期望日必须是**交易日**。周六/周日/节假日跑批时，
       update_time 必然是上一交易日，拿日历日当期望日 ⇒ 每天必报「榜单陈旧」。
    """
    ds = str(ds or "").strip()
    if not ds:
        return ds
    try:
        import v8_date as _vd
        return _vd.last_trading_day(ds)
    except Exception:
        return ds


def check_list_validity(top10, expect_date=None):
    """第 8 条开仓检查「榜单有效」：一票否决，不进 7 条加仓条件的命中计数。
    字段缺失/格式异常一律 fail-closed（只允许「不买」）；零新预测。

    🔴 2026-11-30 修复（主人令「科学靠谱」）：本函数改为**消费** validity 单一真源，不再自行复判。
       原缺陷有三处，叠加后把一句真话写成三句假话：
         ① 用**乘子后** max_score 判 <10 —— 大盘观望时 gate≈0.52，必然假降级
            （generate_top10 已于同日改用乘子前 raw_max_score，本处漏同步）；
         ② data_missing 非空即报，而 _assess_validity 的门槛是 ≥3，口径不一致；
         ③ 与 validity 重复判定，同一事实出现两次且措辞不同。
       现口径：日期/陈旧独立校验（安全底线保留）+ validity.status 一票否决 +
       理由直接引用 validity.reason（权威原文，含乘子前分数）。缺维度不再单列——
       它若真构成问题，validity 已把它写进 reason；未构成问题就不该报。
    """
    td = top10 if isinstance(top10, dict) else {}
    v = td.get("validity") if isinstance(td.get("validity"), dict) else {}
    ut = _datestr(td.get("update_time"))
    # 🆕 2026-12-13 缺陷 A：期望日归一为交易日（周末/节假日不再误判陈旧）
    exp = _as_trading_day(expect_date or EXPECT_DATE)
    ms = _f(td.get("max_score"), _f(v.get("max_score")))
    # 乘子前分数：优先取产物显式字段，缺失时用 gate_multiplier 还原（与 generate_top10 同式）
    _gm = _f(v.get("gate_multiplier"), 1.0) or 1.0
    raw = _f(v.get("raw_max_score"), None)
    if raw is None:
        raw = (ms / _gm) if _gm > 0 else ms
    missing = v.get("data_missing") if isinstance(v.get("data_missing"), list) else []
    reasons = []
    if not ut:
        reasons.append("榜单日期缺失")
    elif ut < exp:
        reasons.append("榜单陈旧%s" % ut[5:])
    elif ut > exp:
        # 2026-12-15：今晚榜已产出（更新日晚于应有日）→ 更新鲜，放行；不再用 != 判死
        pass
    _st = str(v.get("status") or "").strip().lower()
    if _st != "ok":
        reasons.append("validity=%s" % (v.get("status") or "缺失"))
        if v.get("reason"):
            reasons.append(str(v.get("reason")))
    return (not reasons), {
        "name": "榜单有效", "gate": True,
        # 🆕 2026-12-13 缺陷 B/C：判定口径已改为自校准（绝对地板 + 近20日中位数），
        #   不再写死「≥10」这种与评分类量纲脱节的绝对阈值。
        "need": "update_time=%s / validity=ok（分辩度过地板且不低于近20日中位数75%%、头部有区分、缺失维度<3）" % exp,
        "now": "榜单%s · validity=%s · 乘子前最高分=%.1f · 择时闸门×%.2f"
               % (ut or "缺失", v.get("status") or "缺失", raw, _gm),
        "met": not reasons, "why": "、".join(reasons) or "榜单有效",
        "date": ut, "expect_date": exp, "status": str(v.get("status") or ""),
        "max_score": ms, "raw_max_score": round(raw, 1), "gate_multiplier": round(_gm, 4),
        "data_missing": missing,
    }


# ────────────────────────── 防陈旧 / 防降级（2026-12-15 12:xx）──────────────────────────
REPO_SLUG = os.environ.get("GITHUB_REPOSITORY") or "ah-quant999/quant-scanner-v8"


def _gh_get_published(path, timeout=6):
    """从 GitHub main 取已发布文件原字节（Contents API，base64，同域 api.github.com）。失败返回 None。"""
    import base64 as _b64
    try:
        url = "https://api.github.com/repos/%s/contents/%s?ref=main" % (REPO_SLUG, path)
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json", "User-Agent": "v8-gen-verdict"})
        tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if tok:
            req.add_header("Authorization", "token " + tok)
        with urllib.request.urlopen(req, timeout=timeout) as f:
            d = json.loads(f.read().decode("utf-8"))
        if not isinstance(d, dict) or d.get("encoding") != "base64":
            return None
        raw = _b64.b64decode(d.get("content") or "")
        return raw or None
    except Exception:
        return None


def _top10_rank(t):
    """榜单新鲜度排序键：(update_time 日期, validity 是否 ok)。"""
    v = (t or {}).get("validity") if isinstance((t or {}).get("validity"), dict) else {}
    return (_datestr((t or {}).get("update_time")) or "",
            1 if str(v.get("status") or "").strip().lower() == "ok" else 0)


def refresh_fresh_top10(top10, expect_date=None):
    """本机 TOP10_DAILY 缺失/陈旧/非 ok 时，用 main 已发布的最新榜自愈覆盖本地并返回之。"""
    ut, ok = _top10_rank(top10)
    exp = _as_trading_day(expect_date or EXPECT_DATE)
    stale = (not ut) or (ut < exp) or (ok == 0)
    if not stale:
        return top10, False
    raw = _gh_get_published("data/TOP10_DAILY.js")
    if not raw:
        print("  ! TOP10 自愈：取 main 失败，沿用本机 %s（ok=%d）" % (ut or "缺失", ok))
        return top10, False
    try:
        s = raw.decode("utf-8", "ignore")
        m = re.search(r"window\.TOP10_DAILY\s*=\s*(\{.*\})\s*;?\s*$", s, re.S)
        if not m:
            return top10, False
        rt = json.loads(m.group(1))
        rut, rok = _top10_rank(rt)
        if not rut or (rut, rok) <= (ut, ok):
            return top10, False
        with open(os.path.join(DATA, "TOP10_DAILY.js"), "wb") as f:
            f.write(raw)
        print("  ↻ TOP10 自愈：本机 %s(ok=%d) 陈旧 → 采用 main 最新 %s(ok=%d)"
              % (ut or "缺失", ok, rut, rok))
        return rt, True
    except Exception as e:
        print("  ! TOP10 自愈解析失败: %s" % str(e)[:80])
        return top10, False


def _existing_verdict_rank():
    """本工作区已存在的裁决卡榜单新鲜度键（用于防降级覆盖）。"""
    for p in (OUT, os.path.join(DATA, "V8_VERDICT.js")):
        try:
            s = open(p, encoding="utf-8", errors="ignore").read()
            if p.endswith(".js"):
                m = re.search(r"window\.V8_VERDICT\s*=\s*(\{.*\})\s*;?\s*$", s, re.S)
                if not m:
                    continue
                d = json.loads(m.group(1))
            else:
                d = json.loads(s)
            lc = d.get("list_check") or {}
            if lc.get("date"):
                return (lc.get("date"), 1 if str(lc.get("status") or "").lower() == "ok" else 0)
        except Exception:
            continue
    return ("", 0)


# ────────────────────────── 仓位闸门 ──────────────────────────
def compute_cap(tactic, senti, rg, breadth):
    """仓位上限 = min(攻防档位, 情绪闸门, 风控系数)，任一维度否决即生效。
    返回 (cap, parts[])，parts 每项都带「人话」供前端直接展示。"""
    parts = []

    # ① 攻防档位（五信号合成）
    tac_exp = _f(tactic.get("exposure"), 0.0)
    tac_lab = tactic.get("label") or "未知"
    tac_score = _i(tactic.get("score"), 0)
    parts.append({
        "k": "攻防档位",
        "v": "%d%%" % round(tac_exp * 100),
        "raw": tac_exp,
        "plain": "趋势/宽度/涨停/量能/危机五个信号合起来 %+d 分 → 「%s」，允许仓位 %d%%"
                 % (tac_score, tac_lab, round(tac_exp * 100)),
    })

    # ② 情绪周期闸门（经验规则·未回测，故单独标注）
    phase = senti.get("phase") or ""
    sscore = _f(senti.get("score"))
    gate = 1.0
    if "狂热" in phase:
        gate = 0.5
        gate_txt = "情绪狂热（%d 分）⇒ 不追高，仓位上限压到 50%%" % round(sscore)
    elif "高潮" in phase:
        gate = 0.6
        gate_txt = "情绪高潮（%d 分）⇒ 只留强势，上限 60%%" % round(sscore)
    elif "退潮" in phase:
        gate = 0.3
        gate_txt = "情绪退潮 ⇒ 收缩到 30% 以内，等止跌"
    elif "冰点" in phase:
        gate = 0.6
        gate_txt = "情绪冰点（%d 分）⇒ 往往是报复性反弹前夜，可小仓试错，但必须分批" % round(sscore)
    elif "修复" in phase or "回暖" in phase:
        gate = 0.8
        gate_txt = "情绪修复 ⇒ 可正常参与，上限 80%"
    else:
        gate = 0.8
        gate_txt = "情绪中性 ⇒ 不额外限制（上限 80%）"
    parts.append({
        "k": "情绪闸门",
        "v": "%d%%" % round(gate * 100),
        "raw": gate,
        "plain": gate_txt,
        "untested": True,
    })

    # ③ 风控系数（组合最大回撤分档）
    mult = _f(rg.get("multiplier"), 1.0)
    if rg:
        parts.append({
            "k": "风控系数",
            "v": "×%.2f" % mult,
            "raw": mult,
            "plain": "策略组合回撤 %.1f%%（%s档）⇒ 攻防额度再打 %.2f 折"
                     % (_f(rg.get("max_drawdown")) * 100, rg.get("tier") or "正常", mult),
        })

    cap = tac_exp * mult
    cap = min(cap, gate)

    # ④ 情绪-宽度背离否决：情绪热但个股普跌 ⇒ 这种「热」是假的，不许按热做
    div = None
    if breadth is not None and breadth < 0.45 and ("狂热" in phase or "高潮" in phase):
        cap = min(cap, 0.3)
        div = ("情绪说热（%s），但上涨家数只占 %.0f%% —— 涨停集中在少数题材，"
               "大盘是普跌的。这种背离日不许按「热」加仓，上限压到 30%%。"
               % (phase, breadth * 100))

    return round(cap, 2), parts, div


# ────────────────────────── 买卖清单 ──────────────────────────
def _nm(s):
    """板块名归一：去掉 概念/行业/Ⅱ/指数 等后缀噪声，供模糊匹配。"""
    s = str(s or "")
    for w in ("概念", "行业", "Ⅱ", "Ⅲ", "指数", "板块", "精选"):
        s = s.replace(w, "")
    return s.strip()


def _match_sector(name, pool):
    """在 pool(list[{name,leaders}]) 里找同名或包含关系的板块，返回该条或 None。"""
    n = _nm(name)
    if not n:
        return None
    best = None
    for it in pool or []:
        m = _nm(it.get("name"))
        if not m:
            continue
        if m == n:
            return it
        if len(n) >= 3 and len(m) >= 3 and (n in m or m in n):
            best = best or it
    return best


def build_buy(trend, flow, top10, avoid_names, sl, etfm, stop_map=None):
    # 持续净流入板块：5 日净流入 > 0 且 连流入天数 ≥ 3
    cands = []
    pool = trend.get("trend_5d") or trend.get("sectors_in") or []
    for s in pool:
        n5 = _f(s.get("net_5d"))
        days = _i(s.get("consecutive_days"))
        if n5 > 0 and days >= 3:
            cands.append({
                "name": s.get("name"),
                "type": s.get("type") or "",
                "net_5d": round(n5, 1),
                "days": days,
                "net_today": round(_f(s.get("net")), 1),
            })
    cands.sort(key=lambda x: (-x["net_5d"]))
    cands = [c for c in cands if not any(a and (a in c["name"] or c["name"] in a) for a in avoid_names)]
    sectors = cands[:3]

    # 资金主线 → 该板块的龙头（lu_sectors=涨停龙头 / fr_sectors=资金龙头）→ 再不行给 ETF
    lus = sl.get("lu_sectors") or []
    frs = sl.get("fr_sectors") or []
    for c in sectors:
        hit = _match_sector(c["name"], lus)
        src = "涨停龙头"
        if not hit:
            hit = _match_sector(c["name"], frs)
            src = "资金龙头"
        lead = (hit or {}).get("leaders") or []
        c["leaders"] = [{"code": x.get("code"), "name": x.get("name"),
                         "price": x.get("price"), "chg": x.get("chg")} for x in lead[:2]]
        c["lead_src"] = src if lead else ""
        # ETF 兜底（概念→ETF 映射，覆盖 56 个常炒概念）
        c["etf"] = None
        for key in (c["name"], _nm(c["name"])):
            e = etfm.get(key)
            if isinstance(e, dict) and e.get("etf"):
                c["etf"] = {"code": e["etf"].get("code"), "name": e["etf"].get("name")}
                break

    # 因子榜个股（独立一条线，标明与资金主线是否同向；当日大跌的不许喊买）
    ind_sets = [_nm(c["name"]) for c in sectors]
    stocks = []
    for s in (top10.get("top10") or [])[:5]:
        ind = s.get("industry") or ""
        if any(a and (a in ind or ind in a) for a in avoid_names):
            continue
        same = any(k and (_nm(ind) in k or k in _nm(ind)) for k in ind_sets)
        chg = _f(s.get("pct_chg"))
        sig_n = _i(s.get("sig_count"))
        close_px = s.get("close")
        stop_px = s.get("stop_loss")
        target_px = s.get("target_price")
        rr_px = s.get("risk_reward")
        price_src = "TOP10_DAILY"
        # 🔴 2026-12-16 取价同源修复：TOP10 的 close/stop 曾取到早盘旧快照（优刻得 25.78/23.20，
        #   而全站单一真源 STOCK_STOP_DATA 收盘为 26.12/23.51）。凡真源有该票，展示价/止损/目标一律以它为准。
        _sm = (stop_map or {}).get(str(s.get("code")))
        if _sm:
            if _sm.get("close"):
                close_px = _sm["close"]
            if _sm.get("stop_loss"):
                stop_px = _sm["stop_loss"]
            if _sm.get("target_price"):
                target_px = _sm["target_price"]
            if _sm.get("risk_reward") is not None:
                rr_px = _sm["risk_reward"]
            price_src = "STOCK_STOP_DATA"
        _ok_px = chg >= -1.0
        _ok_sig = sig_n >= 1
        _why = "今日因子榜第 %s 名 · 信号 %s 个" % (s.get("rank"), s.get("sig_count"))
        if not _ok_px:
            _why += " · 当日 %+.1f%% 在跌，等企稳" % chg
        if not _ok_sig:
            _why += " · 今日无信号命中"
        stocks.append({
            "code": s.get("code"), "name": s.get("name"), "rank": _i(s.get("rank")),
            "close": close_px, "chg": chg, "close_source": price_src,
            "stop": stop_px, "target": target_px,
            "rr": rr_px, "industry": ind, "same_theme": same,
            "sig_count": sig_n,
            # 🔴 2026-12-16 标签口径修复：「可买」≠ 当日跌幅 < 1%；须当日有信号命中且不与资金主线打架。
            "buyable": bool(_ok_px and _ok_sig),
            "why": _why,
        })
        if len(stocks) >= 3:
            break

    # 两条线是否打架：因子榜前 3 有没有跟资金主线同向的
    conflict = bool(stocks) and not any(x["same_theme"] for x in stocks)
    if conflict:
        # 打架时因子榜个股只是「名单里有」，不构成今日买入标的（撤「可买」标，理由同文）
        for x in stocks:
            x["buyable"] = False
            if "与资金主线不同向" not in x["why"]:
                x["why"] += " · 与资金主线不同向，别急着买"

    # 第三层：今日涨停最集中的板块 + 龙头（有具体票，但属于追高，防守档只等回调）
    chase = []
    for x in (lus or [])[:6]:
        if any(a and (a in (x.get("name") or "") or (x.get("name") or "") in a) for a in avoid_names):
            continue
        chase.append({
            "name": x.get("name"), "today": _i(x.get("today")), "sum5": _i(x.get("sum5")),
            "leaders": [{"code": l.get("code"), "name": l.get("name"),
                         "price": l.get("price"), "chg": l.get("chg")}
                        for l in (x.get("leaders") or [])[:3]],
        })
        if len(chase) >= 2:
            break

    return {"sectors": sectors, "stocks": stocks, "conflict": conflict, "chase": chase}


def build_avoid(flow, trend):
    out = []
    for s in (flow.get("sectors_out") or [])[:40]:
        net = _f(s.get("net"))
        chg = _f(s.get("chg"))
        if net >= -0.5:
            continue
        # 涨超 1% 还在净流出 = 派发，最危险（涨 0.02% 这种不算）
        dist = chg > 1.0
        tag = ("涨 %.1f%% 却在净流出 → 有人借涨出货" % chg) if dist else ("净流出 %.1f 亿 · 当日 %.1f%%" % (net, chg))
        out.append({"name": s.get("name"), "net": round(net, 1), "chg": round(chg, 2),
                    "why": tag, "dist": dist})
    # 派发的排前面
    out.sort(key=lambda x: (0 if x["dist"] else 1, x["net"]))
    return out[:4]


# ────────────────────────── 持仓动作 ──────────────────────────
# 🔴 2026-11-26 主人令：「这早就不是我的持仓了，你不用管我的持仓，只要给我判断就行。」
#   ⇒ 整块「持仓明细 + 逐只动作」**彻底删除**，不再读 PORTFOLIO.js，也不再输出
#     holdings / 现仓% / 现金 / 总资产 任何字段。
#   理由（主人原话）：v8 的职责是给「大盘 + 方向 + 标的」的判断，不是记账。
#   记账口径各有各的（券商 App 才是真账本），v8 里那份早就过期，
#   继续显示「你亏了 45%、该清仓」只会误导 —— 报的是一份不存在的持仓。
#   ⚠️ 保留的仍是纯判断：仓位上限（该用几成）、加仓条件（能不能加）、
#     买卖方向（买什么/别碰什么）、触发线（什么信号该减/该清）。
#   ⚠️ 结构性防复发：本文件不再 import/读取任何持仓源；若将来要恢复，
#     必须是主人明确要求「重新接入我的真实持仓」并给出同步方式，不得默认恢复。


# ────────────────────────── 加仓检查表 ──────────────────────────
def build_checks(tactic, senti, flow, trend, idx, crisis, top10=None, up=None, down=None):
    d = tactic.get("dims") or {}
    br = d.get("breadth") or {}
    # 🔴 2026-12-15 修复：原读 tactic.dims.breadth（常为 0/0 缺失）⇒ 第 1 条显示「0 涨 / 0 跌」；
    #   改为直接用 main() 统一解析好的宽度（INDEX_QUOTES 优先、缺失才回落 tactic），全卡同源。
    if up is None or down is None:
        up, down = _i(br.get("up")), _i(br.get("down"))
    up, down = _i(up), _i(down)
    _zt_det = d.get("zt") or {}
    zt = _i(_zt_det.get("zt"))
    zt_ratio = _f(_zt_det.get("zt_ratio"))
    zt_is_prev = bool(_zt_det.get("zt_is_prev"))
    zt_date = _as_iso_date(_zt_det.get("zt_date"))
    ratio = _f(br.get("ratio"))
    in_cnt = _i((trend.get("summary") or {}).get("in_count"))
    phase = senti.get("phase") or "—"
    scale = idx.get("items") or []
    sh = next((x for x in scale if str(x.get("code")) == "000001"), {})
    sh_chg = _f(sh.get("chg"))
    radar = _f(crisis.get("score"), _f(tactic.get("dims", {}).get("crisis", {}).get("radar")))

    checks = [
        {"name": "个股普涨", "need": "上涨家数 > 下跌家数",
         "now": "%d 涨 / %d 跌" % (up, down), "met": up > down},
        {"name": "指数不拖后腿", "need": "沪指当日收涨",
         "now": "%+.2f%%" % sh_chg, "met": sh_chg > 0},
        {"name": "攻防不否决", "need": "五信号 ≥ 0 分（中性以上）",
         "now": "%+d 分 · %s" % (_i(tactic.get("score")), tactic.get("label") or "—"),
         "met": _i(tactic.get("score")) >= 0},
        {"name": "涨停有量", "need": "涨停 ≥ 80 家 且 不低于近10日均值",
         "now": "%s%d 家（均值比 %.2f）" % (("上一交易日(%s) " % zt_date[5:]) if (zt_is_prev and zt_date) else "", zt, zt_ratio),
         "met": zt >= 80 and zt_ratio >= 1.0},
        {"name": "资金有主线", "need": "至少 10 个板块连续净流入",
         "now": "%d 个板块流入" % in_cnt, "met": in_cnt >= 10},
        {"name": "情绪不衰退", "need": "情绪阶段不是退潮/冰点",
         "now": phase, "met": ("退" not in phase and "冰" not in phase)},
        {"name": "宏观无警报", "need": "危机雷达 < 40",
         "now": "%.1f（%s）" % (radar, crisis.get("level") or "—"), "met": radar < 40},
    ]
    _gate_ok, _gate = check_list_validity(top10)
    checks.append(_gate)   # 第 8 条只展示 + 一票否决；gate=True 不参与 7 条命中计数
    hit = sum(1 for c in checks if c["met"] and not c.get("gate"))
    return checks, hit


def build_triggers(checks, cap):
    add_items = [c for c in checks]
    return {
        "add": {
            "need": 5,
            "hit": sum(1 for c in checks if c["met"] and not c.get("gate")),
            "total": sum(1 for c in checks if not c.get("gate")),
            "rule": "上面 7 条加仓条件里满足 ≥5 条才把仓位往 5 成加；第 8 条「榜单有效」一票否决，不满足当日只观察",
            "_old_rule": "上面 7 条里满足 ≥5 条，才把仓位往 5 成加；只满足 3-4 条，维持现在的上限不动",
            "items": add_items,
        },
        "cut": {
            "rule": "出现任一条，当天就把仓位砍到 1 成以内",
            "items": [
                {"cond": "危机雷达 > 60（高风险）", "act": "降到 1 成"},
                {"cond": "沪指单日跌超 2%", "act": "当天不新开仓，已有仓位减半"},
                {"cond": "持仓个股跌破买入价 -7%", "act": "单票止损，不许扛"},
                {"cond": "情绪转「退潮」（涨停比前一日少 30% 以上）", "act": "清掉跟风票，只留主线龙头"},
            ],
        },
        "exit": {
            "rule": "总账户从最高点回撤 8% 即触发强制降档（风控系数 0.5），回撤 15% 清仓",
            "items": [
                {"cond": "组合回撤 ≥ 8%", "act": "仓位上限减半"},
                {"cond": "组合回撤 ≥ 12%", "act": "上限压到 25%"},
                {"cond": "组合回撤 ≥ 15%", "act": "清仓，停手复盘"},
            ],
        },
    }


# ────────────────────────── 主流程 ──────────────────────────
def main():
    tac = load("MARKET_TACTIC")
    mv = load("MARKET_VERDICT")
    senti = load("SENTIMENT_CYCLE")
    idx = load("INDEX_QUOTES")
    flow = load("SECTOR_FUND_FLOW")
    trend = load("SECTOR_FUND_FLOW_TREND")
    crisis = load("CRISIS_DATA")
    rg = load("RISK_GUARD")
    top10 = load("TOP10_DAILY")
    # 🔴 2026-12-15 12:xx 防陈旧（血证：云端 cn fetch 慢跑 10:12 发起 / 11:03 才提交，用自己工作区
    #   12-11 旧榜 degraded(6.2) 重算，把 tick 用真榜 12-14 ok(13.3) 写的裁决卡覆盖成「榜单陈旧/无效」）。
    #   修法：本机榜陈旧/非 ok 时，尝试从 GitHub main 取已发布最新 data/TOP10_DAILY.js 自愈覆盖本地；
    #   取不到就保持原样（fail-safe 不阻断）。仅在「本机确实陈旧/降级」时才发请求，正常路径零网络。
    top10, _top10_healed = refresh_fresh_top10(top10)
    # 🔴 2026-11-26：不再读 PORTFOLIO（主人令「不用管我的持仓，只要给我判断」）
    # 🔴 2026-12-16 过期龙头榜闸门：SECTOR_LEADERS 实际 data_date=2026-12-09（上游 SECTOR_RS 断供四天），
    #   旧版无任何新鲜度校验仍当今日「主线龙头」，输出「等回调买 冰山冷热（机器人执行器）」
    #   （该股 12-10 收 11.72 后 12-15 已跌停收 12.37）。规定：data_date 必须 ≥ 应有榜单日 EXPECT_DATE，
    #   否则整份弃用、不输出个股龙头标的，并把原因写进卡面。
    _sl_exp = _as_trading_day(EXPECT_DATE)
    _sl_raw = load("SECTOR_LEADERS")
    _sl_date = _datestr(_sl_raw.get("data_date")) or _datestr(_sl_raw.get("update_time"))
    _sl_missing = not _sl_raw
    _sl_stale = bool(_sl_raw) and (not _sl_date or _sl_date < _sl_exp)
    if _sl_stale:
        sl = {}
        print("  ! SECTOR_LEADERS 已过期（data_date=%s < 期望 %s）→ 弃用，不输出龙头标的"
              % (_sl_date or "缺失", _sl_exp))
    else:
        sl = _sl_raw
    _sl_note = ""
    if _sl_stale:
        _sl_note = ("板块龙头榜数据已过期（数据日 %s，应为 %s）→ 今日不输出个股龙头标的"
                    % (_sl_date or "缺失", _sl_exp))
    elif _sl_missing:
        _sl_note = "板块龙头榜缺失 → 今日不输出个股龙头标的"
    # 单一真源止损快照（STOCK_STOP_DATA）：因子榜个股的展示价/止损/目标一律对齐它，避免盘中旧快照混入
    _stop = load("STOCK_STOP_DATA")
    _stop_map = {}
    _stop_date = _datestr(_stop.get("update_time"))
    if _stop_date and (_stop_date >= _sl_exp or _stop_date == TODAY):
        for _k, _v in (_stop.get("stocks") or {}).items():
            if not isinstance(_v, dict):
                continue
            _c = "".join(ch for ch in str(_k) if ch.isdigit())[-6:]
            if len(_c) == 6 and _v.get("close") and _v.get("stop_loss"):
                _stop_map[_c] = _v
    etfm = load("CONCEPT_ETF_MAP")
    heat = load("LIMIT_UP_HEATMAP")
    alpha = load_raw("stock_forward_alpha.json")

    # 宽度（🔴 2026-12-16 盘前占位修复：集合竞价时段 INDEX_QUOTES 的 up/down=0 占位 ⇒
    #   旧版回落 tactic.dims.breadth（同为 0/0）→ 裁决卡第 1 条又出现「0 涨 / 0 跌」。
    #   现优先级：INDEX_QUOTES(非零) → SH_SZ_HISTORY 最近已收盘交易日两市家数 → 攻防 dims 宽度；
    #   全程带 breadth_date/breadth_src，文案按真实数据日写「上一交易日（MM-DD）」。）
    items = idx.get("items") or []
    sh = next((x for x in items if str(x.get("code")) == "000001"), {})
    up, down = _i(sh.get("up")), _i(sh.get("down"))
    breadth_date = _datestr(idx.get("update_time"))
    breadth_src = "INDEX_QUOTES"
    if up + down <= 0:
        _hz = load_raw("sh_sz_history.json")
        _ud = _hz.get("up_down") or _hz.get("daily_stats") or []
        if _ud and isinstance(_ud[-1], dict):
            up, down = _i(_ud[-1].get("up")), _i(_ud[-1].get("down"))
            breadth_date = _as_iso_date(_ud[-1].get("date")) or breadth_date
            breadth_src = "SH_SZ_HISTORY"
    breadth = (up / float(up + down)) if (up + down) else None

    # 若 INDEX_QUOTES / SH_SZ 都无宽度，回落攻防档位的宽度
    if breadth is None:
        br = (tac.get("dims") or {}).get("breadth") or {}
        breadth = br.get("ratio")
        up, down = _i(br.get("up")), _i(br.get("down"))
        breadth_date = br.get("breadth_date") or breadth_date
        breadth_src = br.get("breadth_src") or breadth_src

    cap, parts, div = compute_cap(tac, senti, rg, breadth)
    avoid = build_avoid(flow, trend)
    avoid_names = [a["name"] for a in avoid]
    buy = build_buy(trend, flow, top10, avoid_names, sl, etfm, stop_map=_stop_map)
    buy["leader_stale"] = _sl_stale
    buy["leader_date"] = _sl_date
    buy["leader_expect"] = _sl_exp
    buy["leader_note"] = _sl_note
    checks, hit = build_checks(tac, senti, flow, trend, idx, crisis, top10, up=up, down=down)
    triggers = build_triggers(checks, cap)

    # ── 能不能买：由加仓条件命中数决定，不看心情 ──
    if hit >= 5:
        buy["mode"] = "full"
        buy["mode_txt"] = "可以买"
        buy["factor"] = 1.0
    elif hit >= 3:
        buy["mode"] = "half"
        buy["mode_txt"] = "只能试"
        buy["factor"] = 0.5
    else:
        buy["mode"] = "none"
        buy["mode_txt"] = "今天别买"
        buy["factor"] = 0.0
    # 🔴 2026-12-16 龙头榜过期/缺失闸门：sl 已弃用 ⇒ 无龙头标的；若也没有「与资金主线同向且可买」
    #   的因子股，则当日只能不买（mode 同步置 none，避免 advice 说「不买」而 mode_txt 仍「只能试」）。
    _same_ok = [x for x in buy["stocks"] if x.get("same_theme") and x.get("buyable")]
    if _sl_note and not _same_ok:
        buy["mode"] = "none"
        buy["mode_txt"] = "今天别买"
        buy["factor"] = 0.0

    _sec0 = buy["sectors"][0]["name"] if buy["sectors"] else ""
    _veh = ""
    if buy["sectors"]:
        _s0 = buy["sectors"][0]
        if _s0.get("leaders"):
            _veh = "标的看 %s（%s）" % ("、".join(x["name"] for x in _s0["leaders"]),
                                      _s0.get("lead_src") or "龙头")
        elif _s0.get("etf"):
            _veh = "不想挑个股就买 %s（%s）" % (_s0["etf"]["name"], _s0["etf"]["code"])
        else:
            _veh = "这个方向 v8 里没有现成标的，要买只能自己挑该方向的票，或买对应行业 ETF"
    if _sl_note and not _same_ok:
        buy["advice"] = ("加仓条件只满足 %d/%d 条，且%s —— 今天不买，空仓等；"
                         "方向「%s」没有可验证的成型标的，不硬凑。"
                         % (hit, 7, _sl_note, _sec0 or "无"))
        if buy["conflict"]:
            buy["advice"] += " 注意：因子榜那几只跟资金主线不是同一条线，别急着买。"
    elif buy["mode"] == "none":
        buy["advice"] = ("加仓条件只满足 %d/%d 条 —— 今天不买。不是没机会，是赔率不够，"
                         "硬买等于用确定的亏损换不确定的收益。" % (hit, 7))
    elif buy["mode"] == "half":
        buy["advice"] = ("加仓条件满足 %d/%d 条，只能小仓试：方向是 %s；%s。"
                         "单票额度按半档算，错了立刻走。" % (hit, 7, _sec0, _veh))
    else:
        buy["advice"] = ("加仓条件满足 %d/%d 条，可以按额买：方向是 %s；%s。"
                         % (hit, 7, _sec0, _veh))
    if _sl_note and _same_ok:
        buy["advice"] += "（注：%s；仅用同向因子股 %s。）" % (
            _sl_note, "、".join(x["name"] for x in _same_ok))
    elif buy["mode"] != "none" and buy["conflict"]:
        buy["advice"] += (" 注意：今天因子榜（%s）跟资金主线不是同一条线 —— "
                          "两条线打架时以资金为准，因子榜那几只别急着买。"
                          % "、".join(x["name"] for x in buy["stocks"][:2]))

    # ── 第 8 条：榜单有效一票否决 ⇒ 当日只观察，判定位写明理由 ──
    _gate = next((c for c in checks if c.get("gate")), None)
    _gate_ok = bool(_gate and _gate.get("met"))
    buy["list_gate"] = _gate or {"name": "榜单有效", "met": False, "why": "榜单检查缺失"}
    if not _gate_ok:
        _parts = []
        if str(_gate.get("status") or "").lower() != "ok": _parts.append("降级")
        if (_gate.get("max_score") or 0) < 10: _parts.append("低分辨")
        if _gate.get("data_missing"): _parts.append("缺维度")
        _why = "榜单" + ("/".join(_parts) if _parts else "无效")
        buy["mode"] = "none"
        buy["mode_txt"] = "只观察"
        buy["factor"] = 0.0
        buy["advice"] = "榜单无效（%s）⇒ 今天不买、只观察；榜单修好再谈仓位。" % _why
        buy["answer"] = "今天不买，只观察 —— 榜单无效（%s）。" % _why
        buy["answer_short"] = "不买（榜单无效：%s）" % _why

    # ── 一句话回答「今天到底买不买」：方向与标的必须对得上，否则不硬凑 ──
    # 🔴 2026-12-16 方向与标的错配修复：旧版 `_lead_ok = [x for s in buy["sectors"] for x in s["leaders"]]`
    #   跨全部方向取龙头，而 advice 只写 sectors[0] ⇒ 出现「方向是次新股（无标的）」+
    #   「只买主线龙头 冰山冷热（实际来自第 3 个方向 机器人执行器，且数据还陈旧）」。
    #   现在只认第 1 方向自己的龙头（且 SECTOR_LEADERS 过期时 sl={} 已无龙头）。
    _lead_ok = (buy["sectors"][0].get("leaders") or []) if buy["sectors"] else []
    if buy["mode"] == "none" and _gate_ok and not _sl_note:
        buy["answer"] = "今天不买，空仓等。"
        buy["answer_short"] = "不买"
    elif _same_ok:
        buy["answer"] = ("买 %s（资金主线和因子榜同向，这种最稳），单票 %.1f%% 起步。"
                         % (_same_ok[0]["name"], round(cap * 20 * buy["factor"], 1)))
        buy["answer_short"] = "买 " + _same_ok[0]["name"]
    elif _lead_ok:
        buy["answer"] = ("只买主线龙头 %s，等它回调、不追当天涨幅，单票 %.1f%% 起步。"
                         % (_lead_ok[0]["name"], round(cap * 20 * buy["factor"], 1)))
        buy["answer_short"] = "等回调买 " + _lead_ok[0]["name"]
    elif _sl_note:
        buy["answer"] = ("今天不买。%s；方向「%s」缺少可验证的成型标的，不硬凑。"
                         % (_sl_note, _sec0 or "无"))
        buy["answer_short"] = "不买（龙头榜数据过期/缺失）"
    else:
        buy["answer"] = ("今天不买。方向和票对不上 —— 钱在进的方向（%s）没有成型标的，"
                         "有票的方向（%s）又没资金进来。这种日子硬凑就是送钱，空仓等明天。"
                         % (_sec0 or "无", "、".join(x["name"] for x in buy["stocks"][:2]) or "无"))
        buy["answer_short"] = "不买（方向与标的对不上）"

    # ── 人话三段 ──
    _zdim = (tac.get("dims") or {}).get("zt") or {}
    zt = _i(_zdim.get("zt"))
    _zt_prev = bool(_zdim.get("zt_is_prev"))
    _zt_d = _as_iso_date(_zdim.get("zt_date"))
    phase = senti.get("phase") or "—"
    tac_lab = tac.get("label") or "—"
    top_sec = buy["sectors"][0]["name"] if buy["sectors"] else "没有明显主线"
    _zt_rel = ("上一交易日（%s）" % _zt_d[5:]) if (_zt_prev and _zt_d) else "今天"
    _br_rel = ("上一交易日（%s）" % breadth_date[5:]) if (breadth_date and breadth_date != TODAY) else "今天"

    # 🗣 2026-11-26 主人令「不能给我建议的、没必要的可以删除」：删掉「最容易骗人」这类说教；
    #   并把「大盘整体失血」改为条件表述 —— 普涨日不许硬套空头措辞（旧版无条件写死，读起来像编的）。
    _rd_head = ("%s涨停 %d 家、情绪 %s（%d 分），" % (_zt_rel, zt, phase, round(_f(senti.get("score")))))
    if up > down:
        read = (_rd_head + "%s上涨 %d 家、下跌 %d 家 —— 个股是普涨的。五个攻防信号合起来 %+d 分，档位是「%s」。"
                % (_br_rel, up, down, _i(tac.get("score")), tac_lab))
    else:
        read = (_rd_head + "但%s上涨 %d 家、下跌 %d 家 —— 下跌家数多于上涨，个股整体偏弱。"
                "五个攻防信号合起来 %+d 分，档位是「%s」。"
                % (_br_rel, up, down, _i(tac.get("score")), tac_lab))

    # 🔴 榜单闸门最后兜底：上面方向/标的分支会覆盖 answer，这里把「榜单无效」写回判定位
    if not _gate_ok:
        _parts = []
        if str(_gate.get("status") or "").lower() != "ok": _parts.append("降级")
        if (_gate.get("max_score") or 0) < 10: _parts.append("低分辨")
        if _gate.get("data_missing"): _parts.append("缺维度")
        _why = "榜单" + ("/".join(_parts) if _parts else "无效")
        buy["answer"] = "今天不买，只观察 —— 榜单无效（%s）。" % _why
        buy["answer_short"] = "不买（榜单无效：%s）" % _why

    # ── 🔴🔴 2026-12-18 一劳永逸（主人令·截图「可动手 又 不买（方向与标的对不上）」）──
    #   病灶：「方向与标的对不上」「龙头榜数据过期/缺失」两个不买分支只改了
    #         answer/answer_short，没同步 buy.mode —— mode 仍是 normal/full ⇒
    #         today.html actOf() 照 mode 印大字「可动手」（红）、今日额度仍 30%，
    #         同一张卡三处自相矛盾（12-18 截图实锤）。
    #   修法：答案定稿后加一道**口径同步闸**——只要答案是「不买」，mode/mode_txt/factor
    #         必须同步归零。下游全部自动跟随、无需各改一处：
    #         · L~888 sizing._per_adj = 单票 × factor ⇒ 0（走「今日额度 0%（被否决）」文案）
    #         · L~934 quota_pct = 上限 × factor ⇒ 0（写「被否决，天花板不启用」）
    #         · 前端 actOf(mode='none') ⇒ 大字「不买」、额度「未启用」——全卡/全端一致。
    #   今后新增任何「不买」分支都不可能再漏（一处兜底，永不二犯）。
    if buy["answer_short"].startswith("不买"):
        buy["mode"] = "none"
        buy["mode_txt"] = "只观察"
        buy["factor"] = 0.0

    # 🗣 2026-11-28 主人令 P0-2：根治「7/7 条却说不加仓」的自相矛盾。
    #   病灶：旧模板无条件写「只满足 %d/%d 条」，而 hit 与 total 都是 7 时，
    #         会印出「加仓条件只满足 7/7 条，不加仓」—— 字面就是逻辑错乱，主人一眼看出卡在自打嘴巴。
    #   真相：7 条盘面条件确实全满足了，否决来自第 8 条「榜单有效」（一票否决、不进 7 条计数）。
    #   修法：按「谁在拦」分四种情形说人话，不再一律甩给「只满足 X 条」。
    _need_n = _i((triggers.get("add") or {}).get("need"), 5)
    _miss = (_gate.get("data_missing") or []) if isinstance(_gate, dict) else []
    _gate_why = "、".join(_miss) if _miss else ((_gate or {}).get("why") or "榜单降级")
    if buy["answer_short"].startswith("不买"):
        if not _gate_ok and hit >= 7:
            so = ("所以今天不动，但**不是盘面不给机会** —— 7 条开仓条件全满足了（%d/%d），"
                  "卡在第 8 条「榜单有效」上：%s。"
                  "这是自家榜单数据没修好，不是行情问题；榜单补齐的那天，这 7 条会直接变成「可以加仓」。"
                  % (hit, 7, _gate_why))
        elif not _gate_ok:
            so = ("所以今天不动：仓位上限 %d%%，盘面只满足 %d/%d 条（需 ≥%d 条），"
                  "并且「榜单有效」这一条也没过（%s）。两道都得补上才谈仓位。"
                  % (round(cap * 100), hit, 7, _need_n, _gate_why))
        elif hit < _need_n:
            so = ("所以今天不用动：仓位上限是 %d%%，但加仓条件只满足 %d/%d 条（需 ≥%d 条），**不加仓**。"
                  "上限是天花板，不是让你必须用满 —— 空仓也是一种仓位。"
                  % (round(cap * 100), hit, 7, _need_n))
        else:
            so = ("所以今天不用动：仓位上限 %d%%，盘面条件够了，但**方向与标的对不上**"
                  "（钱在进的板块没有成型标的）⇒ 硬凑就是送钱，空仓等明天。"
                  % round(cap * 100))
    else:
        so = ("所以今天可以做，但**只能拿上限以内的钱做**：仓位上限 %d%%，分批建，"
              "一次打满明天一个低开就全吐回去。" % round(cap * 100))

    if buy["answer_short"].startswith("不买"):
        how = (buy["answer"] + " 今天的可买额度就是 0，别手痒；明天开仓前先看「加仓检查表」，"
               "凑够 5 条再动手。仓位上限 %d%% 是天花板，不是目标。" % round(cap * 100))
    else:
        how = (buy["advice"] + " 额度：单票不超过总资产的 %.1f%%，首批只用一半；"
               "买进去就设 -7%% 止损，破了就走，不讨论。"
               % (cap * 20 * buy["factor"],))

    # ⚠️ 量价背离（缩量新高）：原「预警 · 缩量新高灯」独立卡已按主人令删除，
    #   但信号本身有统计意义（255 次信号 T+20 平均 -2.05%、跑输基准 3.0pp、胜率 40%<45%），
    #   唯一用途是「别追高」⇒ 并进「别碰」一行，不再单开一张表。
    _vd = load_raw("volume_divergence.json")
    _vd_hits = [x for x in (_vd.get("hits") or []) if x.get("name")]
    _vd_vs = (_vd.get("backtest") or {})
    avoid_note = ""
    if _vd_hits:
        _ex = _vd_vs.get("excess")
        _ex_txt = ("%.1f" % abs(_ex)) if isinstance(_ex, (int, float)) else "3"
        avoid_note = ("另有 %d 只「缩量新高」票别追高（%s 等）。这类票历史上信号后 20 日平均跑输基准 %s 个百分点。"
                      % (len(_vd_hits), "、".join(x["name"] for x in _vd_hits[:3]), _ex_txt))

    _per = cap * 100 / 5
    _per_adj = _per * buy["factor"]
    # 🔴 2026-12-08：factor=0 时旧文案印「今天只能试 ⇒ 再打 0.00 折到 0.0%」——
    #   「只能试」与「0 折」又是同一类自相矛盾（说了能试，额度却是 0）。按 factor 分三种说法。
    if buy["factor"] <= 0:
        _sz_rule = ("环境上限 %d%% ÷ 最多 5 只 = 单票 %.1f%%；但今日额度 0%%（被否决）"
                    "⇒ 今天不建仓，存量仓位仍按 -7%% 止损执行" % (round(cap * 100), _per))
    else:
        _sz_rule = ("环境上限 %d%% ÷ 最多 5 只 = 单票 %.1f%%；%s首批只下一半（%.1f%%），确认走强再补齐"
                    % (round(cap * 100), _per,
                       ("今天只能试 ⇒ 再打 %.2f 折到 %.1f%%；" % (buy["factor"], _per_adj))
                       if buy["factor"] < 1.0 else "",
                       _per_adj / 2))

    # ⚠️ 2026-11-28 修正（主人核对时发现「是编的」）：旧版 evidence 把五信号写死成
    #   「趋势 -1、宽度 -1、涨停 0、量能 -1、资金 +1」，与 MARKET_TACTIC.dims 真实值不符
    #   （宽度实际 +1、量能实际 0），且五项加总为 -2 却印着「合计 +1」—— 完全对不上账。
    #   现改为逐项读 dims 生成，任何一项变动都自动跟随，杜绝硬编码。
    _DIMS = tac.get("dims") or {}
    _dim_parts = []
    for _k, _n in (("trend", "趋势"), ("breadth", "宽度"), ("zt", "涨停"), ("volume", "量能"), ("flow", "资金")):
        _sc = _i((_DIMS.get(_k) or {}).get("score"), 0)
        _dim_parts.append("%s %s" % (_n, ("%+d" % _sc) if _sc else "0"))
    _dim_txt = "、".join(_dim_parts)

    # 🔴 2026-11-28 主人令 P1-5（数据日期标注的配套）：data_date 必须是「行情真实归属日」。
    #   病灶：旧版取 MARKET_TACTIC.data_date —— 该字段由凌晨重算写入、恒等于「今天」，
    #         于是周六上午打开页面会看到「今天涨停 97 家、上涨 2227 家」，而 97 家实际是周五的；
    #         卡头胶囊又把 update_time 刷成本轮时刻 ⇒ 双重伪装成实时。
    #   修法：优先取 INDEX_QUOTES.update_time 的日期（行情快照的真实时点，收盘后不再变），
    #         其次涨停热力，最后才回落 tactic。前端据此在卡头标注「数据归属 X 收盘」。
    def _md(s):
        return str(s or "")[:10]

    _asof = (_md(idx.get("update_time")) or _md(heat.get("update_time"))
             or _md(tac.get("data_date")) or TODAY)

    # 🔴🔴 2026-12-08 主人令（截图：「不买又仓位突然 80%，你不自相矛盾么？」）
    #   ── 病灶（呈现层，非计算错）：cap_pct 与 mode/factor 是**两套独立判据**，
    #      cap_pct = min(攻防档位, 情绪闸门, 风控系数) 是「环境允许的天花板」，与能不能买无关；
    #      能不能买由「加仓条件 + 第 8 条榜单有效（一票否决）」定。今天 7/7 却被榜单否 ⇒ factor=0。
    #      但卡面把 cap_pct 叫「仓位上限」，head.label 更派生出「攻 · 8 成」——
    #      一个「8 成仓」的字面指令紧贴「不买」并列，读起来就是自打嘴巴。
    #   ── 修法（数据层拆名，前端只能照抄、不许再自己换算）：
    #      cap_pct   → 环境上限：客观天花板，只作依据标注
    #      quota_pct → 今日额度：cap_pct × factor，**这才是「今天能动多少」的唯一口径**（归零即不启用）
    #      head.label 补「上限」二字，杜绝把天花板读成当日仓位指令。
    _quota_pct = round(cap * 100 * buy["factor"], 1)
    buy["quota_pct"] = _quota_pct
    if buy["factor"] <= 0:
        buy["quota_note"] = ("环境上限 %d%%；今日额度 0%%（被否决，天花板不启用）"
                             % round(cap * 100))
    else:
        buy["quota_note"] = ("环境上限 %d%% × 今日因子 %.2f ⇒ 今日额度 %g%%"
                             % (round(cap * 100), buy["factor"], _quota_pct))

    verdict = {
        "update_time": NOW.strftime("%Y-%m-%d %H:%M:%S"),
        "data_date": _asof,
        # 🆕 2026-12-16 盘前/口径标记：前端与审计据此标注真实数据日，不再把上一交易日数据说成今天
        "data_flags": {
            "zt_is_prev": _zt_prev, "zt_date": _zt_d,
            "breadth_date": breadth_date, "breadth_src": breadth_src,
            "leader_stale": _sl_stale, "leader_date": _sl_date,
            "leader_expect": _sl_exp, "leader_note": _sl_note,
            "stop_src": ("STOCK_STOP_DATA" if _stop_map else ""), "stop_date": _stop_date,
        },
        "head": {
            "label": "%s · 上限 %d 成" % (tac_lab, round(cap * 10)),
            "stance": tac.get("regime") or "",
            "icon": tac.get("icon") or "🛡️",
            "color": tac.get("color") or "#26a69a",
            "cap_pct": round(cap * 100),
            "quota_pct": _quota_pct,
        },
        "plain": {"读今天": read, "所以": so, "怎么做": how},
        # 📊 档位明细（2026-11-26 主人令：不在最终推荐页显示，移交「综合研判」卡合并展示）
        "position": {"cap_pct": round(cap * 100), "parts": parts, "diverge": div},
        "buy": buy,
        "avoid": avoid,
        "avoid_note": avoid_note,
        "sizing": {
            # 🔴 2026-11-26 修：旧版 first_batch 按「上限÷2」算、per_stock 按「上限÷5」算，
            #   两个基准不同 ⇒ 首批 7.5% 大于单票 3%，同一行里自相矛盾。
            #   正确口径：单票 = 上限÷5（再乘试仓折扣）；首批 = 单票的一半。
            "per_stock_pct": round(_per_adj, 1),
            "first_batch_pct": round(_per_adj / 2, 1),
            "max_positions": 5,
            "stop_loss_pct": -7,
            "rule": _sz_rule,
        },
        "triggers": triggers,
        # P2：榜单体检 + 前瞻 Alpha 明示（只进折叠块，不占首屏）
        "list_check": {
            "date": _gate.get("date") if _gate else "",
            "expect_date": _gate.get("expect_date") if _gate else EXPECT_DATE,
            "status": _gate.get("status") if _gate else "",
            "max_score": _gate.get("max_score") if _gate else 0.0,
            # 🆕 2026-12-13 缺陷 C：乘子前最高分单列，前端横幅只展示这一个数（不再与乘子后并列）
            "raw_max_score": _gate.get("raw_max_score") if _gate else 0.0,
            "gate_multiplier": _gate.get("gate_multiplier") if _gate else 1.0,
            "data_missing": _gate.get("data_missing") if _gate else [],
            "met": _gate_ok,
            "why": _gate.get("why") if _gate else "榜单检查缺失",
        },
        "alpha": {"verdict": str(alpha.get("verdict") or "—"),
                  "ir_oos": alpha.get("ir_oos"), "update_time": alpha.get("update_time") or ""},
        "evidence": [
            {"name": "攻防档位", "plain": "五个信号打分：%s，合计 %+d"
             % (_dim_txt, _i(tac.get("score"))), "value": "%+d" % _i(tac.get("score"))},
            {"name": "个股宽度", "plain": "%s%d 家涨 / %d 家跌，上涨占比 %.0f%%（低于 45%% 就是普跌；来源 %s）"
             % (("上一交易日(%s) " % breadth_date[5:]) if (breadth_date and breadth_date != TODAY) else "",
                up, down, (breadth or 0) * 100, breadth_src), "value": "%.0f%%" % ((breadth or 0) * 100)},
            {"name": "情绪周期", "plain": "%s（%d 分），%s涨停 %d 家、最高 %s 板"
             % (phase, round(_f(senti.get("score"))),
                ("上一交易日(%s) " % _zt_d[5:]) if (_zt_prev and _zt_d) else "今日",
                zt, (senti.get("metrics") or {}).get("max_ladder", "—")), "value": phase},
            {"name": "危机雷达", "plain": "%s 分（%s），低于 40 不扣分、高于 60 强制降档"
             % (round(_f(crisis.get("score"))), crisis.get("level") or "—"),
             "value": "%.0f" % _f(crisis.get("score"))},
            {"name": "资金主线", "plain": "今日净流入 %d 个板块、净流出 %d 个；主线是 %s"
             % (_i((trend.get("summary") or {}).get("in_count")),
                _i((trend.get("summary") or {}).get("out_count")), top_sec),
             "value": top_sec},
        ],
        "caveat": ("本卡是「把已有 9 个信号收敛成一个动作」的纪律工具，**不是**预测模型。"
                   "其中「情绪周期当仓位闸门」这条规则**还没有样本外验证**（涨停热力历史只有 30 天），"
                   "从今天起每天留痕，攒够 3-6 个月再回测。在此之前它只约束你别乱来，不代表能提高收益。"),
        "sources": {"tactic": tac.get("update_time"), "verdict": mv.get("update_time"),
                    "senti": senti.get("update_time"), "flow": flow.get("update_time"),
                    "trend": trend.get("update_time")},
    }

    # 🔴 2026-12-15 12:xx 防降级覆盖护栏：新算出的榜单日期/有效性劣于本工作区已有裁决 → 拒绝写入。
    #   （云端慢跑旧工作区即便自愈失败，也不能把 tick 用真榜写好的卡改回「榜单陈旧」）
    _new_rk = _top10_rank(top10)
    _old_rk = _existing_verdict_rank()
    if _old_rk[0] and _new_rk[0] and _new_rk < _old_rk:
        print("⚠️ 拒绝降级覆盖：新裁决榜单 %s(ok=%d) 劣于已有 %s(ok=%d)，保留既有裁决不写。"
              % (_new_rk[0], _new_rk[1], _old_rk[0], _old_rk[1]))
        return

    os.makedirs(RAW, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(verdict, f, ensure_ascii=False, indent=1)

    # 双写 data/V8_VERDICT.js（update_v8 的映射也会从 verdict.json 重建；
    #   这里直写是为了「生成器单独跑一次也能立刻上线」，避免 raw 新 js 旧）
    jsp = os.path.join(DATA, "V8_VERDICT.js")
    try:
        with open(jsp, "w", encoding="utf-8") as f:
            f.write("// V8_VERDICT · 今日作战指令（唯一裁决卡）· algorithms/gen_verdict.py\n")
            f.write("// 纯合成器：只读已上线产物，不新增模型/权重/回测；口径见 logic.html\n")
            f.write("window.V8_VERDICT = " + json.dumps(verdict, ensure_ascii=False) + ";\n")
    except Exception as e:
        print("  ! 写 data/V8_VERDICT.js 失败: %s" % e)

    # ── 每日留痕（回测样本，成本≈0）──
    os.makedirs(HIST, exist_ok=True)
    snap = {
        "date": verdict["data_date"],
        "generated": verdict["update_time"],
        "verdict": {"cap_pct": round(cap * 100), "label": tac_lab},
        "inputs": {
            "tactic_score": _i(tac.get("score")), "tactic_exposure": _f(tac.get("exposure")),
            "senti_phase": phase, "senti_score": _f(senti.get("score")),
            "zt": zt, "max_ladder": (senti.get("metrics") or {}).get("max_ladder"),
            "up": up, "down": down, "breadth": breadth,
            "crisis": _f(crisis.get("score")),
            "sh_close": sh.get("price"), "sh_chg": sh.get("chg"),
            "zz1000_close": (mv.get("risk_anchor") or {}).get("close"),
            "flow_in_cnt": _i((trend.get("summary") or {}).get("in_count")),
            "top_sectors": [s["name"] for s in buy["sectors"]],
            "top_stocks": [s["name"] for s in buy["stocks"]],
        },
        "checks_hit": hit,
        "checks_total": len(checks),
        "list_gate_ok": _gate_ok,
        "list_gate_why": (_gate.get("why") if _gate else ""),
        # 未来兑现位：3/5/10 日后由复盘脚本按这两个价位算前瞻收益
        "forward_ref": {"sh_close": sh.get("price"), "date": verdict["data_date"]},
    }
    hp = os.path.join(HIST, "verdict_%s.json" % NOW.strftime("%Y%m%d"))
    with open(hp, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=1)

    print("✅ verdict.json  %s" % OUT)
    print("   档位 %s · 仓位上限 %d%% · 加仓条件 %d/%d"
          % (tac_lab, round(cap * 100), hit, 7))
    print("   买 %s | 避 %s" % ([s["name"] for s in buy["sectors"]],
                                [a["name"] for a in avoid[:2]]))
    print("   留痕 %s" % hp)


if __name__ == "__main__":
    main()
