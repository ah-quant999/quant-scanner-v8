#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
板块技术研判 · 申万一级31行业生成器（2026-11-17 主人令「别人那张卡我也想要」）
====================================================================
复刻那张卡的研判能力：申万一级31行业，共振置信度分级 L4/L3/L2/L1 +
  EMA 多头计数 + 区间分位 + 压力位(近20/60日高) + 支撑位(EMA20/波底50%) + 5日量比。

数据源（全部东方财富，同源同频；2026-11-19 改为云端 runner）：
  · 板块列表 clist (fs=m:90+t:2, 分页取全) → 31行业名→BK代码, 现价f2/涨跌f3/主力净f62
  · clist 整体不可达时 → 静态 SW31→BK 映射 + push2his 日K/资金流日K反推现价/涨跌/净额，绝不用旧值糊弄
  · 板块日K push2his kline (secid=90.BKxxxx, klt=101) → EMA/分位/压力支撑/量比

分级口径（共振置信度，L4最高，全为客观打分，不编造）：
  资金条件：主力净额>0 且 今日涨幅>0 → +1
  趋势条件：EMA 多头计数>=4(短期均线多数在上) → +1
  位置条件：区间分位>=70% (强势区) → +1
  量价条件：5日量比>=1.1 (放量) → +1
  L4=4项全满足 / L3=3项 / L2=2项 / L1<=1项
  状态标签：趋势向上(分位>=90且多头) / 下跌反弹(分位高但空头排列修复) / 弱势整理 等。

产出：data/SECTOR_TECH_JUDG.js → window.SECTOR_TECH_JUDG
刷新：接 v8_sector_tech.yml，盘后1次 [ubuntu-latest 云端；clist 不可达自动走静态 BK 兜底]。
运行：python v8/gen_sector_tech_judg.py [--no-write] [--limit N]
"""
from __future__ import annotations
import json, re, sys, os, time, datetime, urllib.request

UA = {"User-Agent": "Mozilla/5.0"}
CLIST = ("https://push2.eastmoney.com/api/qt/clist/get?pn={pn}&pz=100&po=1&np=1"
         "&fltt=2&invt=2&fid=f3&fs=m%3A90%2Bt%3A2&fields=f12,f14,f2,f3,f62")
KLINE = ("https://push2his.eastmoney.com/api/qt/stock/kline/get?"
         "secid=90.{bk}&fields1=f1,f2,f3,f4&fields2=f51,f52,f53,f54,f55,f56"
         "&klt=101&fqt=1&lmt=90&end=20500101")
# 板块资金流日K（主力净流入逐日，实测 2026-11-18 可达）：f51=日期 f52=主力净流入(元)
FFLOW = ("https://push2his.eastmoney.com/api/qt/stock/fflow/daykline/get?"
         "secid=90.{bk}&fields1=f1,f2,f3,f7&fields2=f51,f52,f53,f54,f55,f56"
         "&klt=101&lmt=70&end=20500101")

# 申万一级31行业（东财板块名精确匹配，实测 31/31 命中）
SW31 = ["农林牧渔","基础化工","钢铁","有色金属","电子","家用电器","食品饮料","纺织服饰",
        "轻工制造","医药生物","公用事业","交通运输","房地产","商贸零售","社会服务","综合",
        "建筑材料","建筑装饰","电力设备","机械设备","国防军工","汽车","计算机","传媒","通信",
        "银行","非银金融","煤炭","石油石化","环保","美容护理"]

# 🔴 2026-11-19 根治 clist 不可达：31 行业 BK 代码来自 raw_data/sector_bk_codes.json，
#   与旧版 data/SECTOR_TECH_JUDG.js 逐项核对一致。clist 全败时直接据此拉近 90 日 K/资金流，
#   现价=最新收盘、涨跌=最近两根日K、主力净额=资金流日K最新一天，全部是当日真实数据。
SW31_BK = {
    "通信": "BK1215", "交通运输": "BK1210", "公用事业": "BK0427", "煤炭": "BK0437",
    "家用电器": "BK0456", "轻工制造": "BK1212", "传媒": "BK0486", "电子": "BK1201",
    "计算机": "BK1207", "美容护理": "BK1035", "钢铁": "BK0479", "社会服务": "BK1214",
    "石油石化": "BK0464", "综合": "BK1217", "机械设备": "BK1205", "建筑装饰": "BK1209",
    "环保": "BK0728", "纺织服饰": "BK0436", "房地产": "BK1202", "食品饮料": "BK0438",
    "建筑材料": "BK1208", "非银金融": "BK1203", "商贸零售": "BK1213", "农林牧渔": "BK0433",
    "汽车": "BK1211", "国防军工": "BK1204", "银行": "BK1283", "基础化工": "BK1206",
    "电力设备": "BK1200", "医药生物": "BK1216", "有色金属": "BK0478",
}


# 🔴 2026-12-21 一劳永逸修复（主人令截图「这些都一劳永逸修复」）：
#   【血证】12-18 起东财 push2his 域名族（板块日K + 资金流日K）对 ubuntu runner 全线
#   "Remote end closed connection"（clist/push2 仍可达 ⇒ 端点级屏蔽，非全站），
#   31 行业日K 全败 + 30 分钟 job 超时 ⇒ 板块技术研判卡停更于 12-17 15:00。
#   【实测】申万宏源研究官网 trend API 直连 200（境外可达，返回 1999 至今全量日K）。
#   【修法】push2his 日K 失败时自动切申万官网同指标兜底（EMA/分位/压力支撑/量比口径不变，
#   仅指数源从东财 BK 指数换为申万一级指数，卡面 source 字段如实标注）；
#   资金流窗口（东财 fflow）不可达时四窗口如实标「资金数据缺失」，绝不冒充「全周期净流出」。
SW_CODE = {
    "农林牧渔": "801010", "基础化工": "801030", "钢铁": "801040", "有色金属": "801050",
    "电子": "801080", "家用电器": "801110", "食品饮料": "801120", "纺织服饰": "801130",
    "轻工制造": "801140", "医药生物": "801150", "公用事业": "801160", "交通运输": "801170",
    "房地产": "801180", "商贸零售": "801200", "社会服务": "801210", "综合": "801230",
    "建筑材料": "801710", "建筑装饰": "801720", "电力设备": "801730", "国防军工": "801740",
    "计算机": "801750", "传媒": "801760", "通信": "801770", "银行": "801780",
    "非银金融": "801790", "汽车": "801880", "机械设备": "801890", "煤炭": "801950",
    "石油石化": "801960", "环保": "801970", "美容护理": "801980",
}
BK2SW_NAME = {v: k for k, v in SW31_BK.items()}
SW_TREND_URL = "https://www.swsresearch.com/institute-sw/api/index_publish/trend/"
_SW_KLINE_CACHE = {}
_KL_DEAD = False  # 🔴 12-21 熔断：push2his 全族被封时置 True，后续行业跳过无谓重试直走申万兜底


def _make_sw_ssl_ctx():
    """12-21 实测修复 v2：swsresearch.com 证书链不完整（服务器不发中间证书），
    certifi 与系统 bundle 均验不过（默认上下文本机可过属 Windows 信任库差异，
    runner OpenSSL 必挂）。本接口仅公开行情、无凭据，直接跳过证书校验。"""
    import ssl
    return ssl._create_unverified_context()


_SW_SSL_CTX = _make_sw_ssl_ctx()

def fetch_kline_sw(name, retries=1):
    """申万官网指数日K兜底 → 与 fetch_kline 同构 [{d,o,c,h,l,v}]（近90日升序）。
    实测直连 200（境外可达）；全量历史返回，截尾 90 根。v=成交额口径（量比为比值，无纲量可径用）。"""
    code = SW_CODE.get(name)
    if not code:
        return []
    if name in _SW_KLINE_CACHE:
        return _SW_KLINE_CACHE[name]
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(
                SW_TREND_URL + "?swindexcode=" + code + "&period=DAY",
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"})
            j = json.loads(urllib.request.urlopen(req, timeout=90, context=_SW_SSL_CTX).read().decode("utf-8", "replace"))
            data = j.get("data") or []
            rows = []
            for rec in data[-90:]:
                try:
                    rows.append({"d": str(rec.get("bargaindate"))[:10],
                                 "o": float(rec.get("openindex")), "c": float(rec.get("closeindex")),
                                 "h": float(rec.get("maxindex")), "l": float(rec.get("minindex")),
                                 "v": float(rec.get("bargainamount") or 0)})
                except (TypeError, ValueError):
                    continue
            if rows:
                _SW_KLINE_CACHE[name] = rows
                return rows
            last = RuntimeError("empty sw data")
        except Exception as e:
            last = e
        time.sleep(1.0 * (i + 1))
    print("  ⚠️ 申万官网日K %s(%s) 失败: %s" % (name, code, last), file=sys.stderr)
    _SW_KLINE_CACHE[name] = []
    return []

_KLINE_CACHE = {}
_FFLOW_CACHE = {}


def _bj_now():
    return datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)


# 🔴 2026-11-19 一劳永逸：东财 push2 单 host 在 cn runner 上被限流（实测
#   "Remote end closed connection without response" 连败 5 页 → clist 板表全空 → 31 行业全"未找到"→ 不写盘）。
#   对齐 cloud_fetch_v8.py 的 _EM_HOSTS 范式：push2delay + push2 + 12 数字镜像共 14 host 轮换，
#   把瞬时限流挡在函数内，任一 host 可达即成功。
_EM_HOSTS = ("https://push2delay.eastmoney.com", "https://push2.eastmoney.com") + tuple(
    "https://%d.push2.eastmoney.com" % _i for _i in range(1, 13))
# 日K/资金流属于 push2his 域名族；原 host 轮换把 push2his 换成 push2 导致 data.klines 恒空。
_DATA_HOSTS = ("https://push2his.eastmoney.com", "https://push2delay.eastmoney.com",
               "https://push2.eastmoney.com") + tuple(
    "https://%d.push2his.eastmoney.com" % _i for _i in range(1, 9))


def _get_json(url, timeout=20):
    """带东财多 host 轮换 + 3 次重试退避的 JSON 抓取。
    对东财 URL 逐个替换 host；非东财 URL 走原逻辑。任一 host 成功即返回。"""
    last = None
    is_em = "eastmoney.com" in url
    if is_em:
        import re as _re
        path = _re.sub(r"^https://[^/]+", "", url)
        hosts = _EM_HOSTS
    else:
        path = None
        hosts = (url,)
    for host in hosts:
        target = host + path if is_em else host
        try:
            req = urllib.request.Request(target, headers=UA)
            return json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace"))
        except Exception as e:
            last = e
            continue
    raise last


def _get_json_data(url, data_key, timeout=8):
    """push2his 域名族轮换，且要求 data.<data_key> 非空；避免 push2 200+空 data 伪成功/长时间挂起。"""
    last = None
    import re as _re
    path = _re.sub(r"^https://[^/]+", "", url)
    for host in _DATA_HOSTS:
        try:
            req = urllib.request.Request(host + path, headers=UA)
            d = json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace"))
            data = d.get("data") or {}
            if data.get(data_key):
                return data
            last = RuntimeError("empty %s from %s" % (data_key, host))
        except Exception as e:
            last = e
    raise last


def load_board_quotes():
    """静态 SW31→BK 固定 31 行业；clist 仅作报价增强，缺项用 push2his 真实日K/资金流反推。"""
    allb = {name: {"bk": bk} for name, bk in SW31_BK.items()}
    clist_hit = 0
    for pn in range(1, 6):
        try:
            d = _get_json(CLIST.format(pn=pn))
            data = d.get("data") or {}
            diff = data.get("diff") or []
            for x in diff:
                name = x.get("f14")
                if name not in SW31_BK:
                    continue
                def num(v):
                    try:
                        return float(v)
                    except (TypeError, ValueError):
                        return None
                allb[name].update({"price": num(x.get("f2")), "chg": num(x.get("f3")),
                                   "net": num(x.get("f62"))})
                clist_hit += 1
            if len(diff) < 100:
                break
        except Exception as e:
            print("  ⚠️ clist pn%d 失败: %s" % (pn, e), file=sys.stderr)
        time.sleep(0.25)

    derived = 0
    for name, q in allb.items():
        if q.get("price") is not None and q.get("chg") is not None and q.get("net") is not None:
            continue
        try:
            rows = fetch_kline(q["bk"])
            if len(rows) < 2:
                continue
            ff = fetch_fflow(q["bk"])
            price = rows[-1]["c"]
            prev = rows[-2]["c"]
            q["price"] = price
            q["chg"] = round((price / prev - 1) * 100, 2) if prev else None
            q["net"] = ff[-1]["main"] if ff else None
            q["fallback"] = "push2his"
            derived += 1
        except Exception as e:
            print("  ⚠️ 静态BK反推 %s/%s 失败: %s" % (name, q["bk"], e), file=sys.stderr)
        time.sleep(0.15)

    print("  ✅ 东财行业板块载入 %d 个（clist命中%d / push2his真实反推%d）" %
          (len(allb), clist_hit, derived))
    return allb


def fetch_kline(bk, retries=3):
    """东财板块日K → list of {d,o,c,h,l,v}（近90日），进程内缓存避免兜底重复抓。

    🔴 2026-12-07 修复（线上实测 12-04 只出 23/31 行业）：原实现单次抓取、失败即抛异常，
    main 里静默 continue —— 缺 8 个行业（传媒/煤炭/环保/石油石化/美容护理/通信/银行/非银金融）
    卡面却仍写「申万一级31」。现补 3 次重试（含 host 族轮换），仍失败记负缓存并返回 []，
    由 main 汇总成 coverage 显式标注，绝不冒充全量。
    """
    if bk in _KLINE_CACHE:
        return _KLINE_CACHE[bk]
    # 🔴 12-21 熔断分支：首个行业确认 push2his 全败后，后续行业零重试直走申万兜底（省 ~10 分钟）
    if _KL_DEAD:
        _sw = fetch_kline_sw(BK2SW_NAME.get(bk, ""))
        _KLINE_CACHE[bk] = _sw
        return _sw
    last = None
    for i in range(retries):
        try:
            data = _get_json_data(KLINE.format(bk=bk), "klines", timeout=10)
            rows = []
            for line in (data.get("klines") or []):
                p = line.split(",")
                if len(p) < 6:
                    continue
                try:
                    rows.append({"d": p[0], "o": float(p[1]), "c": float(p[2]),
                                 "h": float(p[3]), "l": float(p[4]), "v": float(p[5])})
                except (TypeError, ValueError):
                    continue
            if rows:
                _KLINE_CACHE[bk] = rows
                return rows
            last = RuntimeError("empty klines")
        except Exception as e:
            last = e
        time.sleep(1.2 * (i + 1))
    print("  ⚠️ 板块日K %s 重试%d次仍失败: %s → 申万官网兜底" % (bk, retries, last), file=sys.stderr)
    globals()["_KL_DEAD"] = True  # 端点级屏蔽已实锤，本运行内不再重试 push2his
    _sw = fetch_kline_sw(BK2SW_NAME.get(bk, ""))
    _KLINE_CACHE[bk] = _sw
    return _sw


def fetch_fflow(bk):
    """东财板块资金流日K → 逐日主力净流入(元) list，倒序取最近在末尾，进程内缓存。"""
    if bk in _FFLOW_CACHE:
        return _FFLOW_CACHE[bk]
    try:
        data = _get_json_data(FFLOW.format(bk=bk), "klines")
        out = []
        for line in (data.get("klines") or []):
            p = line.split(",")
            if len(p) < 2:
                continue
            try:
                out.append({"d": p[0], "main": float(p[1])})
            except (TypeError, ValueError):
                continue
        _FFLOW_CACHE[bk] = out
        return out
    except Exception as e:
        print("  ⚠️ fflow %s 失败: %s" % (bk, e), file=sys.stderr)
        _FFLOW_CACHE[bk] = []
        return []


def fib_levels(rows):
    """斐波那契（60日窗口 hi/lo）：38.2% / 61.8% 回撤位 + 161.8% 延伸位。"""
    win = rows[-60:] if len(rows) >= 60 else rows
    hi = max(r["h"] for r in win)
    lo = min(r["l"] for r in win)
    rng = hi - lo
    return {
        "fib382": round(lo + rng * 0.382, 2),
        "fib618": round(lo + rng * 0.618, 2),
        "ext1618": round(lo + rng * 1.618, 2),
        "hi": round(hi, 2), "lo": round(lo, 2),
    }


def ema(vals, n):
    if not vals:
        return None
    k = 2.0 / (n + 1)
    e = vals[0]
    for v in vals[1:]:
        e = v * k + e * (1 - k)
    return e


def analyze(name, q):
    """对单个行业计算技术指标 + 分级。"""
    bk = q.get("bk")
    if not bk:
        return None
    rows = fetch_kline(bk)
    closes = [r["c"] for r in rows]
    vols = [r["v"] for r in rows]
    if len(closes) < 25:
        return None
    last = closes[-1]
    # 🔴 2026-12-07 主人令「按你建议改动」· 判据订正（原实现是错的，不是口径分歧）：
    #   旧代码 sum(1 for m in (ma3,ma7,ma20) if m >= closes[-2]) 判的是「EMA 值 ≥ 前一日收盘价」，
    #   注释却写「短周期均线在长周期之上」—— 二者不是一回事。EMA20 天然滞后于收盘价，
    #   慢牛/横盘里 EMA20 恒小于前一日收盘，3/3 几乎不可能出现，系统性压低全站档位
    #   （线上 23 个行业清一色 L1 的直接原因之一）。
    #   新口径 = 真正的均线多头排列，三项各计 1 分：
    #     ① EMA3 > EMA7   ② EMA7 > EMA20   ③ EMA20 较前值上行
    #   与 EMA20 破位否决项（收盘 < EMA20 → 降一档）互为校验，方向不一致时会被否决项兜住。
    ma3 = ema(closes, 3); ma7 = ema(closes, 7); ma20 = ema(closes, 20)
    ma20_prev = ema(closes[:-1], 20) if len(closes) > 20 else None
    bull = 0
    if ma3 and ma7 and ma3 > ma7:
        bull += 1
    if ma7 and ma20 and ma7 > ma20:
        bull += 1
    if ma20 and ma20_prev and ma20 > ma20_prev:
        bull += 1
    # 区间分位：现价在近60日[min,max]中的位置
    win = closes[-60:] if len(closes) >= 60 else closes
    lo, hi = min(win), max(win)
    pos = round((last - lo) / (hi - lo) * 100, 1) if hi > lo else 50.0
    # 压力位：近20日高 / 近60日高
    r20 = max(r["h"] for r in rows[-20:])
    r60 = max(r["h"] for r in rows[-60:]) if len(rows) >= 60 else r20
    # 支撑位：EMA20 / 近60日波段底回撤50%（取近60日最低）
    low60 = min(r["l"] for r in rows[-60:]) if len(rows) >= 60 else min(r["l"] for r in rows)
    swing50 = round((last + low60) / 2, 2)
    # 5日量比：近5日均量 / 前20日均量
    v5 = sum(vols[-5:]) / 5 if len(vols) >= 5 else (vols[-1] if vols else 0)
    vprev = sum(vols[-25:-5]) / 20 if len(vols) >= 25 else (v5 or 1)
    volratio = round(v5 / vprev, 2) if vprev else 1.0

    price = q.get("price") if q.get("price") is not None else last
    chg = q.get("chg")
    net = q.get("net")  # 主力净额(元)

    # 共振打分（4 项）
    score_ok1 = bool(net is not None and net > 0 and chg is not None and chg > 0)
    score = 0
    if score_ok1:
        score += 1
    if bull >= 2:
        score += 1
    if pos >= 70:
        score += 1
    if volratio >= 1.1:
        score += 1
    level_raw = {4: "L4", 3: "L3", 2: "L2"}.get(score, "L1")

    # 🔴 2026-12-07 主人令（合并图1 卡）：EMA20 破位 = 否决项，收盘价跌破 EMA20 直接降一档。
    #   理由：四项是加分制，均线已破但分位/量比/资金还在时，仍可能挂 L3 —— 典型「追高被套」形态。
    #   否决项让「技术面破位」拥有一票降档权，宁可低一档；L1 不再降（已是最低档）。
    ema20_break = bool(ma20 and last < ma20)
    veto = False
    level = level_raw
    if ema20_break and level_raw != "L1":
        level = {"L4": "L3", "L3": "L2", "L2": "L1"}[level_raw]
        veto = True

    if pos >= 90 and bull >= 2:
        state = "趋势向上"
    elif pos >= 70 and bull <= 1:
        state = "下跌反弹"
    elif bull >= 2 and pos < 50:
        state = "底部修复"
    elif pos < 35:
        state = "弱势整理"
    else:
        state = "震荡"

    # 距60日高（2026-12-07 新增：比裸分位更直观 —— 「离前高还有多远」）
    dist60_high = round((last / r60 - 1) * 100, 1) if r60 else None

    # 量价中文定性（2026-12-07 新增，替代裸量比数字，口径与量比≥1.1 判据同源）
    if chg is None:
        vol_text = "量价待定"
    elif volratio >= 1.1:
        vol_text = "放量上涨·健康推进" if chg > 0 else ("放量下跌·抛压加重" if chg < 0 else "放量持平")
    elif volratio <= 0.8:
        vol_text = "缩量上涨·无量反弹" if chg > 0 else ("缩量下跌·抛压衰减" if chg < 0 else "缩量持平")
    else:
        vol_text = "平量上涨" if chg > 0 else ("平量下跌" if chg < 0 else "平量整理")
    if net is not None and chg is not None:
        flow_price = "资金与价格同向" if ((net > 0) == (chg > 0)) else "资金与价格背离"
    else:
        flow_price = "资金数据缺失"

    # 斐波那契（60日窗口）
    fib = fib_levels(rows)

    # 资金验证：主力净流入 5/10/20/60 日累计（东财 BK fflow，与技术面同源同 secid）
    ff = fetch_fflow(bk)
    mains = [x["main"] for x in ff]
    def cum(n):
        seg = mains[-n:] if len(mains) >= n else mains
        return round(sum(seg) / 1e8, 2) if seg else None
    net5, net10, net20, net60 = cum(5), cum(10), cum(20), cum(60)
    # 资金验证结论（全窗口客观判定）
    pos_n = sum(1 for v in (net5, net10, net20, net60) if v is not None and v > 0)
    if pos_n == 4:
        fund_verdict = "全周期净流入（5/10/20/60日皆为正）"
    elif pos_n == 3:
        fund_verdict = "资金较强（四窗口三项为正）"
    elif net20 is not None and net20 > 0 and net60 is not None and net60 < 0:
        fund_verdict = "资金改善（近20日转正、60日仍负）"
    elif pos_n == 0:
        fund_verdict = "全周期净流出"
    else:
        fund_verdict = "资金偏弱（%d/4 窗口为正）" % pos_n
    if not ff:
        # 🔴 2026-12-21：push2his fflow 不可达时如实标缺失——旧逻辑空列表 pos_n=0 会误判「全周期净流出」
        fund_verdict = "资金数据缺失（东财历史端点不可达）"
    # 依据句式（展开项）：四项判定 + 斐波那契压力支撑（前缀格式被 judge_points 的 ❌/✅ 匹配依赖，不可改）
    def tick(ok, txt):
        return ("✅" if ok else "❌") + txt
    basis = (
        "依据：" + tick(score_ok1, "资金(净%s亿且涨%s%%)" % (("%.2f" % (net/1e8)) if net is not None else "—", chg)) +
        " " + tick(bull >= 2, "趋势(EMA多头%d/3)" % bull) +
        " " + tick(pos >= 70, "位置(分位%.0f%%)" % pos) +
        " " + tick(volratio >= 1.1, "量价(量比%.2f)" % volratio) +
        "；压力=61.8%%位%.2f/延伸161.8%%位%.2f，支撑=38.2%%位%.2f/EMA20 %s" %
        (fib["fib618"], fib["ext1618"], fib["fib382"],
         ("%.2f" % ma20) if ma20 else "—")
    )
    if veto:
        basis += "；⚠️否决项：收盘%.2f 跌破 EMA20(%.2f)，%s 降为 %s" % (last, ma20, level_raw, level)

    return {
        "name": name, "bk": bk, "level": level, "level_raw": level_raw, "score": score, "state": state,
        "price": round(price, 2), "chg": round(chg, 2) if chg is not None else None,
        "net_yi": round(net / 1e8, 2) if net is not None else None,
        "ema_bull": bull, "ema_bull_mode": "align_v2", "ema3": round(ma3, 2) if ma3 else None,
        "ema7": round(ma7, 2) if ma7 else None, "ema20": round(ma20, 2) if ma20 else None,
        "pos_pct": pos, "dist60_high": dist60_high,
        "ema20_break": ema20_break, "veto": veto,
        "vol_text": vol_text, "flow_price": flow_price,
        "resist20": round(r20, 2), "resist60": round(r60, 2),
        "support_ema20": round(ma20, 2) if ma20 else None, "support_swing50": swing50,
        "vol_ratio5": volratio,
        "fib382": fib["fib382"], "fib618": fib["fib618"], "ext1618": fib["ext1618"],
        "fund_5d": net5, "fund_10d": net10, "fund_20d": net20, "fund_60d": net60,
        "fund_verdict": fund_verdict,
        "basis": basis,
        "data_date": rows[-1]["d"],
    }


def judge_text(items):
    """一句话结论（2026-11-28 主人令「要说人话写清楚」）。

    旧版实测病灶（主人截图）：`➖ 今日无四项目标全共振(L4)行业，最高为 L3：…` ——
      ① 括号不闭合、`四项目标全共振` 语序断裂，读不成句子；
      ② 全是 L4/L3 档位缩写，没说「今天到底处于什么状态」；
      ③ 结论后面又塞一段「趋势向上（分位≥90%且均线多头）」的术语尾巴，一句话变成两截。
    新版只回答一件事：**今天最强的一档是谁、有几个**，用完整中文句子，不夹术语缩写。
    更细的「差在哪 / 结构如何 / 钱往哪走」由 judge_points() 分行输出。
    """
    n = len(items)
    if not n:
        return "今天没有取到行业数据。"
    l4 = [x["name"] for x in items if x["level"] == "L4"]
    l3 = [x["name"] for x in items if x["level"] == "L3"]
    l2 = [x["name"] for x in items if x["level"] == "L2"]
    if l4:
        return ("今天 %d 个行业里，有 %d 个「四项全满足」的最强档（资金进、均线上行、位置偏高、放量）：%s%s。"
                % (n, len(l4), "、".join(l4[:6]), "等" if len(l4) > 6 else ""))
    if l3:
        return ("今天 %d 个行业里，没有「四项全满足」的最强档；最强的一档是「三项满足」，共 %d 个：%s%s。"
                % (n, len(l3), "、".join(l3[:6]), "等" if len(l3) > 6 else ""))
    if l2:
        return ("今天 %d 个行业里，最强也只有「两项满足」（共 %d 个：%s），四项条件同时成立的行业一个都没有，整体偏弱。"
                % (n, len(l2), "、".join(l2[:6])))
    return "今天 %d 个行业里，连「两项满足」的都没有，四项条件基本全灭，属于全面弱势。" % n


def judge_points(items):
    """2~3 条「人话」要点（2026-11-28 主人令）。

    每条只答一个主人看得懂的问题，且硬性约束：**全部由真实字段统计得出，不夹带操作建议**
    （沿用 2026-10-29 主人令「只描述真实数据，不建议仓位/抄底」）：
      ① 没到最强档，差的是哪一项？（从 basis 的 ❌ 标记逐项计数）
      ② 31 个行业的结构分布长什么样？（structure_counts 真实计数）
      ③ 钱是集中在少数方向，还是面铺开？（net_yi 正负计数）
    """
    pts = []
    n = len(items)
    if not n:
        return pts

    lv = {"L4": 0, "L3": 0, "L2": 0, "L1": 0}
    for x in items:
        lv[x["level"]] = lv.get(x["level"], 0) + 1
    best = "L4" if lv["L4"] else ("L3" if lv["L3"] else ("L2" if lv["L2"] else "L1"))

    # ① 最强档差在哪（L4 已满则跳过这条，改说「四项齐了」）
    top = [x for x in items if x["level"] == best]
    if best == "L4":
        pts.append("最强档四项全部满足：资金在进、均线多头、位置偏高、量能放大，四个条件同时成立的有 %d 个行业。"
                   % len(top))
    elif top:
        miss = {"资金": 0, "趋势": 0, "位置": 0, "量价": 0}
        for x in top:
            b = x.get("basis") or ""
            for k in miss:
                if ("❌" + k) in b:
                    miss[k] += 1
        # 每项缺失的「人话含义」——必须与实际判据同义，不能瞎解释
        #   （资金=主力净流入且当日涨；趋势=EMA 多头≥2；位置=近60日分位≥70%；量价=5日量比≥1.1）
        MISS_MEAN = {
            "资金": "主力还在净流出，钱没进来",
            "趋势": "均线还没排成多头，趋势没立起来",
            "位置": "价格还在近 60 日的中低位、没到 70% 分位，属于低位启动、不是高位接力",
            "量价": "没放量，量能配合不上",
        }
        detail = "、".join(["%s %d 个（%s）" % (k, v, MISS_MEAN[k]) for k, v in miss.items() if v])
        if detail:
            pts.append("这 %d 个最强行业差在哪：%s。四项全齐才升最强档、缺一项就落一档，"
                       "逐项对照见每个行业下方的依据行。" % (len(top), detail))
        else:
            pts.append("这 %d 个最强行业各差一项条件，逐项对照见每个行业下方的依据行。" % len(top))

    # ② 结构分布说人话
    sc = structure_counts(items)
    up = sc.get("趋势向上", 0)
    rep = sc.get("底部修复", 0)
    ral = sc.get("下跌反弹", 0)
    weak = sc.get("弱势整理", 0)
    osc = sc.get("震荡", 0)
    struct = "趋势向上 %d 个、底部修复 %d 个、下跌反弹 %d 个、弱势整理 %d 个、震荡 %d 个" % (up, rep, ral, weak, osc)
    if up > 0 and up >= n * 0.5:
        reading = "过半行业走在上行趋势里，是趋势型行情"
    elif rep + ral >= n * 0.5:
        reading = "过半行业还停在修复/反弹阶段，说明是修复行情、尚未转成全面趋势"
    elif weak + osc >= n * 0.5:
        reading = "过半行业在整理或震荡，属于无方向的结构市"
    else:
        reading = "各形态都不占多数，方向分散"
    pts.append("%d 个行业的形态分布：%s —— %s。" % (n, struct, reading))

    # ③ 资金面松紧
    inflow = sum(1 for x in items if (x.get("net_yi") or 0) > 0)
    pct = inflow * 100.0 / n
    if pct >= 60:
        fread = "多数行业都在进钱，资金面偏宽松、有扩散迹象"
    elif pct >= 35:
        fread = "进钱与失血各占一半，资金在少数方向之间来回，没形成合力"
    else:
        fread = "多数行业在失血，资金只肯去极少数方向"
    pts.append("资金面：%d/%d 个行业主力净流入为正（%.0f%%），%s。" % (inflow, n, pct, fread))
    return pts


def structure_counts(items):
    """趋势结构计数（图1式汇总行）：向上/反弹/修复/整理/震荡。"""
    c = {"趋势向上": 0, "下跌反弹": 0, "底部修复": 0, "弱势整理": 0, "震荡": 0}
    for x in items:
        if x["state"] in c:
            c[x["state"]] += 1
    return c


def main():
    no_write = "--no-write" in sys.argv
    force = "--force" in sys.argv  # 盘中补跑强制写盘（一般不用）
    limit = None
    if "--limit" in sys.argv:
        try:
            limit = int(sys.argv[sys.argv.index("--limit") + 1])
        except (IndexError, ValueError):
            pass
    # 🔴 2026-11-18 修复：本卡=日频盘后研判（workflow 交易日16:00）。盘中手动 dispatch 曾把
    #    运行时刻10:31写进 update_time，令盘后卡显示盘中时间。此处闸门：交易日15:00前
    #    只预览不写盘（--no-write 语义），杜绝盘中污染；--force 仅供人为补跑。
    _nb = _bj_now()
    if not no_write and not force and _nb.weekday() < 5 and _nb.hour < 15:
        print("⏸ 盘中 %02d:%02d（北京）不写盘：日频盘后卡仅收盘后产出；预览用 --no-write" %
              (_nb.hour, _nb.minute), file=sys.stderr)
        no_write = True
    boards = load_board_quotes()
    targets = SW31[:limit] if limit else SW31
    # 🔴 12-21 申万兜底并发预热：push2his 对 runner 端点级屏蔽，日K全靠申万兜底。
    #    申万 trend API 每请求返回 1999 至今全量历史（≈700KB），runner 跨境单请求
    #    40-90s，串行 31 个必撞 50min job 闸门（12-21 实测 36min 只出 1/31）。
    #    改 4 并发预拉进缓存（≈8 批可控在 ~12min 内），主循环兜底秒命中。
    if targets:
        from concurrent.futures import ThreadPoolExecutor as _TPE
        _pre_names = [n for n in targets if SW_CODE.get(n) and n not in _SW_KLINE_CACHE]
        if _pre_names:
            def _pre_sw(name):
                try:
                    fetch_kline_sw(name, retries=1)
                except Exception:
                    pass
            _t0 = time.time()
            with _TPE(max_workers=4) as _pool:
                list(_pool.map(_pre_sw, _pre_names))
            _ok = sum(1 for n in _pre_names if _SW_KLINE_CACHE.get(n))
            print("  📡 申万兜底预热: %d/%d 成功, 耗时 %.0fs" % (_ok, len(_pre_names), time.time() - _t0),
                  file=sys.stderr)
    items = []
    missing = []   # 🔴 2026-12-07：失败清单必须显式留痕（旧版静默 continue → 卡面写31实际只出23）
    done = set()
    # 🔴 2026-12-07 主人令「按建议改动」· 覆盖率根治：实测 push2his 按 IP 限速，
    #   单轮连抓 31 个行业跑到第 20 多个后集体 RemoteDisconnected（线上长期 23/31 的真根因，
    #   不是 BK 映射错、也不是接口失效）。故改为「两轮抓取」：
    #     第 1 轮全量抓（间隔 0.35s 降命中限流）→ 冷却 6s 并清掉负缓存 → 第 2 轮只补失败项（间隔 1.0s）。
    #   两轮仍失败才计入 coverage.missing，前端如实标注缺口，绝不冒充 31。
    for _rnd in (1, 2, 3):
        pend = [n for n in targets if n not in done]
        if not pend:
            break
        # 🔴 2026-12-07 线上实证修正（两处）：
        #  (a) 旧写法只在第 1 轮清空 missing，第 2 轮继续 append → coverage.missing 同一条行业出现两次
        #      （实测 12 项 = 7 个真实缺失 + 5 个重复），前端「缺 X、Y…」重复念。改为每轮重置。
        #  (b) 实测 push2his 限流阈值约 20 次/分钟：第一轮连抓 20 多个即集体 RemoteDisconnected，
        #      仅靠 0.35s 间隔与一轮补抓只能到 26/31。改为「分批 + 块间冷却」把速率压到 ~13 次/分钟。
        missing = []
        if _rnd > 1:
            for _k in [k for k, v in list(_KLINE_CACHE.items()) if not v]:
                _KLINE_CACHE.pop(_k, None)
            _cool = 20 * _rnd
            print("  🔁 第 %d 轮补抓 %d 个失败行业（冷却 %ds 后）…" % (_rnd, len(pend), _cool),
                  file=sys.stderr)
            time.sleep(_cool)
        _CHUNK = 8
        for _ci in range(0, len(pend), _CHUNK):
            for name in pend[_ci:_ci + _CHUNK]:
                q = boards.get(name)
                if not q:
                    missing.append((name, "无板块映射"))
                    print("  ⚠️ %s 未找到东财板块，跳过" % name, file=sys.stderr)
                    continue
                try:
                    a = analyze(name, q)
                    if a:
                        items.append(a)
                        done.add(name)
                        print("  ✅ %-6s %s %-5s 现价%.1f 涨%s%% 分位%.0f%% 量比%.2f 主力%s亿" %
                              (name, a["bk"], a["level"], a["price"], a["chg"], a["pos_pct"],
                               a["vol_ratio5"], a["net_yi"]))
                    else:
                        # 🔴 2026-12-07：区分「抓取失败」与「根数不足」——旧文案一律写「日K不足25根」，
                        #   实测 7 个缺失全是 RemoteDisconnected（抓取失败），文案误导排查方向。
                        _rows = _KLINE_CACHE.get(q.get("bk")) or []
                        _why = "日K抓取失败(限流/断连)" if not _rows else "日K仅%d根" % len(_rows)
                        missing.append((name, _why))
                        print("  ⚠️ %s %s，跳过" % (name, _why), file=sys.stderr)
                except Exception as e:
                    missing.append((name, str(e)[:80]))
                    print("  ⚠️ %s 分析失败: %s" % (name, e), file=sys.stderr)
                time.sleep(2.5)
            if _ci + _CHUNK < len(pend):
                print("  ⏳ 分批冷却 20s（防 push2his 限流）…", file=sys.stderr)
                time.sleep(20)
    if missing:
        print("  🟡 覆盖 %d/%d，缺：%s" % (len(items), len(targets),
              "、".join("%s(%s)" % (n, r) for n, r in missing)), file=sys.stderr)
    if not items:
        print("  ❌ 全部失败，不写盘", file=sys.stderr)
        sys.exit(2)
    # 分级排序：L4>L3>L2>L1，同级按主力净额降序
    order = {"L4": 0, "L3": 1, "L2": 2, "L1": 3}
    items.sort(key=lambda x: (order.get(x["level"], 9), -(x["net_yi"] or 0)))
    _data_date = max(x["data_date"] for x in items)
    _cnt = {"L4": 0, "L3": 0, "L2": 0, "L1": 0}
    for _x in items:
        _cnt[_x["level"]] = _cnt.get(_x["level"], 0) + 1
    out = {
        # 🔴 2026-11-18：盘后卡 update_time = 数据日收盘定稿时刻（非脚本运行时刻），
        #    徽章恒显盘后口径（今日/昨日 15:00），盘中误触发亦不污染。
        "update_time": _data_date + " 15:00:00",
        "data_date": _data_date,
        "source": "东财板块日K/资金流（90.BKxxxx）；push2his不可达时日K自动切申万官网指数兜底（EMA/分位口径不变），资金窗口缺失如实标注",
        "universe": "东财行业板块31（映射申万一级），点位为东财 BK 板块指数、非申万一级指数点位",
        "grading": "共振置信度：资金(net>0且涨>0)+趋势(EMA多头>=2)+位置(近60日分位>=70%)+量价(5日量比>=1.1)，4项=L4/3=L3/2=L2/<=1=L1；否决项=收盘跌破EMA20直接降一档（L1不再降）",
        "ema_bull_rule": "align_v2（2026-12-07 起）：①EMA3>EMA7 ②EMA7>EMA20 ③EMA20较前值上行，各计1分；旧版「EMA≥前一日收盘」已废止（该判据下 EMA20 恒滞后，3/3 几不可能）",
        "level_counts": _cnt,
        # 🔴 2026-12-07：覆盖度显式落盘 —— 不足 31 时前端必须如实标注，禁止冒充全量
        "coverage": {"got": len(items), "expect": len(targets),
                     "missing": [n for n, _r in missing],
                     "reasons": {n: r for n, r in missing}},
        "structure_counts": structure_counts(items),
        "items": items,
        "judgment": judge_text(items),
        # 🗣 2026-11-28 主人令「说人话写清楚」：一句话结论之外，再给 2~3 条分行要点（全部真实字段统计）。
        #    前端 renderSectorTech 优先渲染本字段；旧数据无此键时自动退回单行 judgment。
        "judgment_points": judge_points(items),
        "note": ("日频盘后研判，非盘中实时信号。点位为东财行业板块指数（90.BKxxxx），"
                 "非申万一级指数点位，与第三方研报的行业指数点位不可直接比较。"
                 "分级=资金(net>0且涨>0)+趋势(EMA多头≥2)+位置(近60日分位≥70%)+量价(5日量比≥1.1)；"
                 "EMA多头口径自 2026-12-07 起改为均线多头排列（EMA3>EMA7、EMA7>EMA20、EMA20上行，各1分），"
                 "旧版「EMA≥前一日收盘」判据已废止 —— 该判据下 3/3 几不可能出现，会系统性压低档位。"
                 "故 12-07 前后档位分布不具可比性，跨日对比请勿直连。"
                 "否决项=收盘价跌破EMA20直接降一档（L1不再降）。"
                 "压力=斐波61.8%位/161.8%延伸位/近20日高，支撑=38.2%位/EMA20/波段底50%。"
                 "资金验证=东财BK主力净流入5/10/20/60日累计（同源同secid）。"
                 "仅供观测，不改选股排序。红涨绿跌由前端按chg处理。"),
    }
    if no_write:
        print("\n=== 研判 ===")
        print(out["judgment"])
        for _p in out.get("judgment_points", []):
            print("  · " + _p)
        print("共 %d 行业" % len(items))
        return
    if "--out" in sys.argv:
        out_path = os.path.abspath(sys.argv[sys.argv.index("--out") + 1])
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.normpath(os.path.join(here, "..", "data", "SECTOR_TECH_JUDG.js"))
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("window.SECTOR_TECH_JUDG = ")
        json.dump(out, f, ensure_ascii=False)
        f.write(";\n")
    print("  💾 已写入 %s (%d 行业, data_date=%s)" % (out_path, len(items), out["data_date"]))


if __name__ == "__main__":
    main()
