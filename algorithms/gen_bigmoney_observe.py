#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""大资金观测 · 社保基金重仓观测池（选股策略 → 大资金观测 tab）

2026-12-22 主人令：把「跟大资金走（社保 104 组合那种）——动作新进/增持 + 真实低估值(扣非PE) + 未脱离成本区」
做成一个正式选股算法，放选股策略单独 TAB，要有长期跟踪 + 每日分析。

数据源（全部公开接口，无编造）：
  ① 社保持仓：东方财富数据中心 · 机构持仓 RPT_MAIN_ORGHOLD（ORG_TYPE=03 社保，最新季报）
     · 字段：SECURITY_CODE/SECURITY_NAME_ABBR/REPORT_DATE/HOLDCHA(新进/增仓/减仓/不变)
             TOTAL_SHARES/HOLD_VALUE/FREESHARES_RATIO/QCHANGE_RATE
  ② 扣非净利润：东方财富 F10 · RPT_F10_FINANCE_MAINFINADATA（KCFJCXSYJLR 扣非归母累计 / KCFJCXSYJLRTZ 同比）
  ③ 实时行情：腾讯 qt.gtimg.cn（现价 / 总市值 / PE）
  ④ 日K（前复权）：腾讯 web.ifzq.gtimg.cn（算季报期末→现在涨幅、距高回撤）

选股口径（v1，全部硬门槛，任一不过不入池）：
  ① 社保最新季报动作 = 新进 或 增仓（减仓/不变 剔除）
  ② 非 ST/*ST/退市；沪深主板/创业板/科创板（剔北交所）
  ③ 总市值 ≥ 30 亿（流动性）
  ④ 扣非 TTM > 0 且 扣非 TTM PE ≤ 40（总市值 ÷ 扣非 TTM，剔一次性收益/浮盈）
  ⑤ 最新报告期扣非同比 > 0
  ⑥ 季报期末以来涨幅 ≤ 30%（前复权）—— 未脱离 社保 成本区，不追高
评分（100 分制，仅排序用）：
  动作 30 · 估值 25 · 位置 25 · 质量 20

输出：
  data/BIGMONEY.js            → window.BIGMONEY（前端「选股策略 → 大资金观测」消费）
  raw_data/bigmoney_track.json → 长期跟踪台账（逐日入池记录 + 最新收益回填 + 每日快照）

用法：python algorithms/gen_bigmoney_observe.py
      （测试：BIGMONEY_OUT_DIR=E:/Temp/_bm_out python ...）
"""
from __future__ import annotations

import json
import os
import sys
import ssl
import time
import urllib.parse
import urllib.request
from datetime import datetime, date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.environ.get("BIGMONEY_OUT_DIR") or ROOT
DATA_DIR = os.path.join(OUT_DIR, "data")
RAW_DIR = os.path.join(OUT_DIR, "raw_data")
OUT_JS = os.path.join(DATA_DIR, "BIGMONEY.js")
TRACK_FILE = os.path.join(RAW_DIR, "bigmoney_track.json")

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

DC = "https://datacenter-web.eastmoney.com/api/data/v1/get"
DC_F10 = "https://datacenter.eastmoney.com/securities/api/data/v1/get"

ORG_TYPE = "03"          # 社保
MIN_MCAP_YI = 30.0       # 总市值 ≥ 30 亿
MAX_PE_KCF = 40.0        # 扣非 TTM PE ≤ 40
MIN_CHG_SINCE = -10.0    # 季报以来涨幅下限（跌超 -10% 视为破位，不算「还在上升」）
MAX_CHG_SINCE = 30.0     # 季报以来涨幅 ≤ 30%
MIN_SCORE = 0            # 入池最低分（0=全量展示，按分排序）


def log(msg):
    print(msg, flush=True)


def _get_text(url, timeout=25, retries=2, referer="https://data.eastmoney.com/"):
    last = None
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer})
            with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa
            last = e
            if i < retries:
                time.sleep(0.8 + 0.5 * i)
    raise last  # type: ignore


def dc_query(params, host=DC, referer="https://data.eastmoney.com/"):
    url = host + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    txt = _get_text(url, referer=referer)
    j = json.loads(txt)
    if not j or not j.get("result"):
        raise RuntimeError("dc_query empty: %s" % (txt[:200],))
    return j


# --------------------------------------------------------------------------
# 1) 社保基金持仓（最新季报）
# --------------------------------------------------------------------------
def latest_report_date():
    j = dc_query({
        "reportName": "RPT_MAIN_ORGHOLD",
        "columns": "REPORT_DATE",
        "filter": '(ORG_TYPE="%s")' % ORG_TYPE,
        "sortColumns": "REPORT_DATE", "sortTypes": "-1", "pageSize": 1, "pageNumber": 1,
    })
    return j["result"]["data"][0]["REPORT_DATE"][:10]


def fetch_org_hold(report_date):
    rows, page = [], 1
    while True:
        j = dc_query({
            "reportName": "RPT_MAIN_ORGHOLD",
            "columns": "SECURITY_CODE,SECURITY_NAME_ABBR,REPORT_DATE,ORG_TYPE,ORG_TYPE_NAME,"
                       "TOTAL_SHARES,HOLD_VALUE,FREESHARES_RATIO,HOLDCHA,HOLDCHA_NUM,HOLDCHA_VALUE,"
                       "QCHANGE_RATE,FREE_MARKET_CAP",
            "filter": '(ORG_TYPE="%s")(REPORT_DATE=\'%s\')' % (ORG_TYPE, report_date),
            "sortColumns": "HOLD_VALUE", "sortTypes": "-1",
            "pageSize": 500, "pageNumber": page,
        })
        r = j["result"]
        data = r.get("data") or []
        rows.extend(data)
        if len(rows) >= int(r.get("count") or 0) or not data:
            break
        page += 1
        if page > 20:
            break
    return rows


# --------------------------------------------------------------------------
# 2) 腾讯行情（批量）
# --------------------------------------------------------------------------
def _pf(code):
    return ("sh" if code[0] == "6" else "sz") + code


def fetch_quotes(codes):
    """返回 {code: {price, prev, pct, pe, mcap_yi, pb, name}}"""
    out = {}
    codes = list(dict.fromkeys([c for c in codes if c]))
    for i in range(0, len(codes), 60):
        batch = codes[i:i + 60]
        q = ",".join(_pf(c) for c in batch)
        url = "https://qt.gtimg.cn/q=" + q
        txt = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
                    raw = r.read()
                txt = raw.decode("gbk", "replace")
                break
            except Exception as e:  # noqa
                log("[warn] quotes batch fail (try %d): %s" % (attempt + 1, e))
                time.sleep(1.0 + attempt)
        if txt is None:
            continue
        for line in txt.split(";"):
            line = line.strip()
            if not line.startswith("v_"):
                continue
            try:
                head, val = line.split("=", 1)
                f = val.strip().strip('"').split("~")
                code = f[2]
                out[code] = {
                    "name": f[1], "price": float(f[3] or 0), "prev": float(f[4] or 0),
                    "pct": float(f[32] or 0), "pe": float(f[39] or 0),
                    "mcap_yi": float(f[45] or 0), "pb": float(f[46] or 0),
                }
            except Exception:
                continue
        time.sleep(0.08)
    return out


# --------------------------------------------------------------------------
# 3) F10 扣非（批量 in 语法）
# --------------------------------------------------------------------------
def _secucode(code):
    return code + (".SH" if code[0] == "6" else ".SZ")


def fetch_f10(codes):
    """返回 {code: [(report_date, kcf, kcf_yoy), ...按报告期降序]}"""
    out = {}
    codes = list(dict.fromkeys(codes))
    for i in range(0, len(codes), 40):
        batch = codes[i:i + 40]
        secs = ",".join('"%s"' % _secucode(c) for c in batch)
        flt = '(SECUCODE in (%s))' % secs
        rows, page = [], 1
        while True:
            j = dc_query({
                "reportName": "RPT_F10_FINANCE_MAINFINADATA",
                "columns": "SECUCODE,REPORT_DATE,KCFJCXSYJLR,KCFJCXSYJLRTZ",
                "filter": flt,
                "pageSize": 500, "pageNumber": page,
            }, host=DC_F10, referer="https://emweb.securities.eastmoney.com/")
            r = j["result"]
            data = r.get("data") or []
            rows.extend(data)
            if len(rows) >= int(r.get("count") or 0) or not data:
                break
            page += 1
            if page > 12:
                break
        for row in rows:
            try:
                sc = row.get("SECUCODE", "")
                code = sc.split(".")[0]
                rd = (row.get("REPORT_DATE") or "")[:10]
                kcf = row.get("KCFJCXSYJLR")
                yoy = row.get("KCFJCXSYJLRTZ")
                if not code or not rd:
                    continue
                out.setdefault(code, []).append((
                    rd,
                    float(kcf) if kcf is not None else None,
                    float(yoy) if yoy is not None else None,
                ))
            except Exception:
                continue
        for k in list(out.keys()):
            out[k].sort(key=lambda x: x[0], reverse=True)
        time.sleep(0.1)
    return out


def calc_ttm_kcf(rows):
    """扣非 TTM（元）：最新报告期累计 + 上年年报 − 上年同期累计；最新期若为年报直接取年报。
    返回 (ttm, latest_report_date, latest_kcf_yoy)。数据不足返回 (None, latest_date, yoy)。"""
    if not rows:
        return None, None, None
    rows = sorted(rows, key=lambda x: x[0], reverse=True)
    latest_d, latest_kcf, latest_yoy = rows[0]
    if latest_kcf is None:
        return None, latest_d, latest_yoy
    d = datetime.strptime(latest_d, "%Y-%m-%d")
    if d.month == 12:
        return latest_kcf, latest_d, latest_yoy
    prev_year = str(d.year - 1)
    annual_d = prev_year + "-12-31"
    same_d = "%s-%02d-%02d" % (prev_year, d.month, d.day)
    m = {r[0]: r[1] for r in rows}
    annual = m.get(annual_d)
    same = m.get(same_d)
    if annual is None or same is None:
        return None, latest_d, latest_yoy
    return latest_kcf + annual - same, latest_d, latest_yoy


# --------------------------------------------------------------------------
# 4) 腾讯日K（前复权）→ 季报期末以来涨幅 / 距高回撤
# --------------------------------------------------------------------------
def fetch_kline_stats(code, report_date, last_price=None):
    """返回 dict(chg_since_report, high_since_report, dd_from_high, base_close, ma20, chg20) 或 None"""
    pf = _pf(code)
    # 主源：proxy.finance.qq.com（web.ifzq.gtimg.cn 遭 WAF 限流后切此源）
    _bd = datetime.strptime(report_date, "%Y-%m-%d")
    _start = (_bd - timedelta(days=45)).strftime("%Y-%m-%d")
    _end = datetime.now().strftime("%Y-%m-%d")
    urls = [
        "https://proxy.finance.qq.com/ifzqgtimg/appstock/app/newfqkline/get?param=%s,day,%s,%s,140,qfq" % (pf, _start, _end),
        "https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=%s,day,,,140,qfq" % pf,
    ]
    arr = None
    for url in urls:
        try:
            txt = _get_text(url, timeout=20, retries=1, referer="https://gu.qq.com/")
            j = json.loads(txt)
            d = (j.get("data") or {}).get(pf) or {}
            arr = d.get("qfqday") or d.get("day") or None
            if arr:
                break
        except Exception:
            continue
    if not arr:
        return None
    base = None
    seg = []
    closes = []
    for row in arr:
        try:
            dt, c, h = row[0], float(row[2]), float(row[3])
        except Exception:
            continue
        closes.append(c)
        if dt <= report_date:
            base = c  # 取报告期末（或之前最近交易日）收盘
        if dt >= report_date:
            seg.append((dt, c, h))
    if not base or base <= 0 or not seg:
        return None
    last = float(last_price) if (last_price and last_price > 0) else seg[-1][1]
    hi = max(x[2] for x in seg)
    if last > hi:
        hi = last
    closes_eff = closes + ([last] if last_price else [])
    ma20 = (sum(closes_eff[-20:]) / 20.0) if len(closes_eff) >= 20 else None
    chg20 = ((last / closes_eff[-21] - 1) * 100.0) if len(closes_eff) >= 21 and closes_eff[-21] > 0 else None
    return {
        "chg_since_report": (last / base - 1) * 100.0,
        "high_since_report": hi,
        "dd_from_high": (last / hi - 1) * 100.0 if hi > 0 else None,
        "base_close": base,
        "ma20": ma20,
        "chg20": chg20,
    }


# --------------------------------------------------------------------------
# 5) 筛选 + 评分
# --------------------------------------------------------------------------
def load_industry_map():
    """从 data/STOCK_LIST.js 取 industry 映射（文件缺失/解析失败则空）"""
    p = os.path.join(DATA_DIR, "STOCK_LIST.js")
    out = {}
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            txt = f.read()
        i = txt.find("{")
        j = json.loads(txt[i:].rstrip().rstrip(";"))
        for it in (j.get("data") or []):
            c = str(it.get("code") or "")
            if c:
                out[c] = it.get("industry") or ""
    except Exception:
        return {}
    return out


def _is_st(name):
    n = (name or "").upper()
    return ("ST" in n) or ("退" in n) or ("退市" in n)


def _is_main_board(code):
    return code[:2] in ("60", "68", "00", "30")


def score_stock(action, qchange, pe, chg, yoy):
    # ① 动作 30
    if action == "新进":
        s_act = 30.0
    else:  # 增仓
        try:
            q = float(qchange or 0)
        except Exception:
            q = 0.0
        s_act = 20.0 + min(10.0, max(0.0, q) * 0.1)
    # ② 估值 25（扣非 TTM PE 越低越高）
    if pe <= 10:
        s_val = 25.0
    elif pe <= 15:
        s_val = 22.0
    elif pe <= 20:
        s_val = 18.0
    elif pe <= 25:
        s_val = 14.0
    elif pe <= 30:
        s_val = 10.0
    elif pe <= 35:
        s_val = 6.0
    else:
        s_val = 3.0
    # ③ 位置 25（离社保成本区越近越高，带[-10,30]内）
    if chg <= -5:
        s_pos = 16.0
    elif chg <= 5:
        s_pos = 25.0
    elif chg <= 15:
        s_pos = 20.0
    elif chg <= 25:
        s_pos = 13.0
    else:
        s_pos = 7.0
    # ④ 质量 20（扣非同比）
    if yoy >= 100:
        s_q = 20.0
    elif yoy >= 50:
        s_q = 17.0
    elif yoy >= 30:
        s_q = 14.0
    elif yoy >= 15:
        s_q = 11.0
    elif yoy >= 5:
        s_q = 8.0
    else:
        s_q = 5.0
    return round(s_act + s_val + s_pos + s_q, 1), {
        "action": s_act, "value": s_val, "position": s_pos, "quality": s_q}


def grade_of(score):
    if score >= 80:
        return "A"
    if score >= 65:
        return "B"
    return "C"


# --------------------------------------------------------------------------
# 6) 长期跟踪台账
# --------------------------------------------------------------------------
def load_track():
    try:
        with open(TRACK_FILE, encoding="utf-8") as f:
            j = json.load(f)
        if isinstance(j, dict) and isinstance(j.get("entries"), list):
            return j
    except Exception:
        pass
    return {"since": None, "entries": [], "daily": []}


def update_track(track, report_date, pool, quotes, today):
    """逐日入池记录 + 最新价回填 + 每日快照（长期跟踪）"""
    if not track.get("since"):
        track["since"] = today
    entries = track.setdefault("entries", [])
    # 幂等键：code + report_date（同一报告期只登记一次）
    have = {(e.get("code"), e.get("report_date")) for e in entries}
    added = 0
    for p in pool:
        key = (p["code"], report_date)
        if key in have:
            continue
        q = quotes.get(p["code"]) or {}
        entries.append({
            "code": p["code"], "name": p["name"], "action": p["action"],
            "report_date": report_date,
            "entry_date": today,
            "entry_price": p.get("price") or q.get("price") or 0,
            "entry_chg_since": round(p.get("chg_since_report", 0), 2),
            "entry_pe_kcf": p.get("pe_kcf"),
            "entry_score": p.get("score"),
            "last_price": p.get("price") or q.get("price") or 0,
            "last_date": today,
            "ret_pct": 0.0,
        })
        added += 1
    # 回填所有跟踪记录的最新价
    need = [e["code"] for e in entries if e.get("code")]
    qq = quotes if all(c in quotes for c in need) else fetch_quotes(need)
    for e in entries:
        q = qq.get(e.get("code")) or {}
        lp = q.get("price")
        if lp and e.get("entry_price"):
            e["last_price"] = lp
            e["last_date"] = today
            e["ret_pct"] = round((lp / e["entry_price"] - 1) * 100.0, 2)
    # 统计
    rets = [e.get("ret_pct", 0) for e in entries if isinstance(e.get("ret_pct"), (int, float))]
    stats = {
        "entries": len(entries),
        "avg_ret": round(sum(rets) / len(rets), 2) if rets else 0,
        "win_rate": round(sum(1 for r in rets if r > 0) / len(rets) * 100, 1) if rets else 0,
        "best": round(max(rets), 2) if rets else 0,
        "worst": round(min(rets), 2) if rets else 0,
        "updated": today,
    }
    track["stats"] = stats
    # 每日快照（最多 90 条）
    d = track.setdefault("daily", [])
    snap = {
        "date": today,
        "pool_cnt": len(pool),
        "new_cnt": sum(1 for p in pool if p["action"] == "新进"),
        "add_cnt": sum(1 for p in pool if p["action"] == "增仓"),
        "added_entries": added,
        "avg_pe": round(sum(p["pe_kcf"] for p in pool) / len(pool), 1) if pool else None,
        "avg_chg": round(sum(p["chg_since_report"] for p in pool) / len(pool), 1) if pool else None,
        "top": [p["code"] for p in sorted(pool, key=lambda x: -x["score"])[:5]],
        "codes": {p["code"]: p["name"] for p in pool},
    }
    d = [x for x in d if x.get("date") != today]
    d.append(snap)
    d.sort(key=lambda x: x.get("date", ""))
    track["daily"] = d[-90:]
    track["update_time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    return added


# --------------------------------------------------------------------------
# 7) 每日分析文本（规则生成，非编造）
# --------------------------------------------------------------------------
def build_analysis(report_date, funnel, pool, today, verdict_txt, track=None):
    lag = (date.today() - datetime.strptime(report_date, "%Y-%m-%d").date()).days
    lines = []
    lines.append(
        "数据：%s 季报社保基金持仓（披露于 2026-10 下旬，距报告期末已 %d 天）——只代表「上季度买过」，"
        "不是实时持仓，期间增减持看不到；本池定位是「跟踪名单」，不是买入信号。" % (report_date, lag)
    )
    lines.append(
        "筛选漏斗：社保重仓 %d 只 → 新进 %d + 增仓 %d = %d 只动作正向 → 过【非ST·沪深·市值≥30亿】%d 只 → "
        "过【扣非TTM>0·扣非PE≤40·扣非同比>0】%d 只 → 过【季报以来涨幅-10%%~+30%%】%d 只 → 过【现价站上20日线】%d 只。" % (
            funnel.get("holders", 0), funnel.get("new", 0), funnel.get("add", 0), funnel.get("act", 0),
            funnel.get("clean", 0), funnel.get("value", 0),
            funnel.get("band", 0), funnel.get("pool", 0))
    )
    if pool:
        top = sorted(pool, key=lambda x: -x["score"])[:3]
        parts = []
        for p in top:
            parts.append("%s（%s·扣非PE %.1f·季报以来%+.1f%%）" % (
                p["name"], p["action"], p["pe_kcf"], p["chg_since_report"]))
        lines.append("今日焦点（评分前三）：" + "；".join(parts) + "。")
        new_n = sum(1 for p in pool if p["action"] == "新进")
        add_n = len(pool) - new_n
        pe_avg = sum(p["pe_kcf"] for p in pool) / len(pool)
        chg_avg = sum(p["chg_since_report"] for p in pool) / len(pool)
        lines.append("池内结构：新进 %d / 增仓 %d；平均扣非PE %.1f 倍；季报以来平均涨幅 %+.1f%%。" % (
            new_n, add_n, pe_avg, chg_avg))
    else:
        lines.append("今日观测池为空：社保持仓中暂无同时满足「新进/增仓 + 扣非低估 + 未脱离成本区」的标的；宁缺毋滥，不凑数。")
    # 日变化（与上一交易日快照对比）
    try:
        daily = (track or {}).get("daily") or []
        prev = None
        for snap in daily:
            if snap.get("date") and snap.get("date") != today:
                prev = snap
        if prev and isinstance(prev.get("codes"), dict):
            cur_map = {p["code"]: p["name"] for p in pool}
            old_map = prev.get("codes") or {}
            adds = [cur_map[c] for c in cur_map if c not in old_map]
            dels = [old_map[c] for c in old_map if c not in cur_map]
            if adds or dels:
                seg = []
                if adds:
                    seg.append("新入池 %d 只（%s）" % (len(adds), "、".join(adds[:8]) + ("…" if len(adds) > 8 else "")))
                if dels:
                    seg.append("移出池 %d 只（%s）" % (len(dels), "、".join(dels[:8]) + ("…" if len(dels) > 8 else "")))
                lines.append("较 %s：" % prev.get("date") + "；".join(seg) + "。")
            else:
                lines.append("较 %s：观测池无变化。" % prev.get("date"))
    except Exception:
        pass
    if verdict_txt:
        lines.append("系统闸门（今日操作指南）：%s —— 观测池 ≠ 买入信号，买点仍由系统七条加仓条件决定。" % verdict_txt)
    headline = "今日观测池 %d 只（新进 %d / 增仓 %d）" % (
        len(pool), funnel.get("pool_new", 0), funnel.get("pool_add", 0))
    return {
        "date": today,
        "headline": headline,
        "lag_days": lag,
        "lines": lines,
    }


def _load_verdict_txt():
    """读 raw_data/verdict.json（若存在）取当日系统裁决一句话，读不到返回空串"""
    p = os.path.join(OUT_DIR, "raw_data", "verdict.json")
    try:
        with open(p, encoding="utf-8") as f:
            j = json.load(f)
        b = j.get("buy") or {}
        s = b.get("answer_short") or b.get("answer") or ""
        if s:
            return str(s)[:120]
    except Exception:
        pass
    return ""


# --------------------------------------------------------------------------
# 8) 输出
# --------------------------------------------------------------------------
def _write_atomic(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)
    # 回读自验
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise RuntimeError("readback mismatch: %s" % path)


def main():
    today = datetime.now().strftime("%Y-%m-%d")
    log("[bigmoney] start %s" % datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    # 1) 社保最新季报
    report_date = latest_report_date()
    log("[bigmoney] latest 社保 report_date = %s" % report_date)
    rows = fetch_org_hold(report_date)
    log("[bigmoney] 社保持仓记录 %d 条" % len(rows))

    act_rows = [r for r in rows if (r.get("HOLDCHA") in ("新进", "增仓"))]
    funnel = {
        "holders": len(rows),
        "new": sum(1 for r in rows if r.get("HOLDCHA") == "新进"),
        "add": sum(1 for r in rows if r.get("HOLDCHA") == "增仓"),
        "act": len(act_rows),
    }
    log("[bigmoney] 新进 %d / 增仓 %d → 动作正向 %d" % (funnel["new"], funnel["add"], funnel["act"]))

    # 2) 基础过滤（ST / 板块 / 北交所）
    clean = []
    for r in act_rows:
        code = str(r.get("SECURITY_CODE") or "")
        name = str(r.get("SECURITY_NAME_ABBR") or "")
        if len(code) != 6 or not _is_main_board(code):
            continue
        if _is_st(name):
            continue
        clean.append(r)
    funnel["clean"] = len(clean)

    # 3) 行情 + 市值门槛
    codes = [str(r["SECURITY_CODE"]) for r in clean]
    quotes = fetch_quotes(codes)
    clean = [r for r in clean if (quotes.get(str(r["SECURITY_CODE"])) or {}).get("mcap_yi", 0) >= MIN_MCAP_YI]
    funnel["mcap"] = len(clean)
    log("[bigmoney] 非ST/主板 %d → 市值≥30亿 %d" % (funnel["clean"], len(clean)))

    # 4) F10 扣非 → 门槛（扣非 TTM > 0、扣非PE ≤ 40、扣非同比 > 0）
    f10 = fetch_f10([str(r["SECURITY_CODE"]) for r in clean])
    value_pass = []
    value_drop = {"kcf_none": 0, "kcf_le0": 0, "pe_gt": 0, "yoy_le0": 0}
    for r in clean:
        code = str(r["SECURITY_CODE"])
        q = quotes.get(code) or {}
        ttm, ld, yoy = calc_ttm_kcf(f10.get(code) or [])
        if ttm is None:
            value_drop["kcf_none"] += 1
            continue
        if ttm <= 0:
            value_drop["kcf_le0"] += 1
            continue
        mcap_yuan = (q.get("mcap_yi") or 0) * 1e8
        if mcap_yuan <= 0:
            value_drop["kcf_none"] += 1
            continue
        pe_kcf = mcap_yuan / ttm
        if pe_kcf > MAX_PE_KCF:
            value_drop["pe_gt"] += 1
            continue
        if yoy is None or yoy <= 0:
            value_drop["yoy_le0"] += 1
            continue
        value_pass.append({
            "row": r, "q": q, "ttm": ttm, "pe_kcf": pe_kcf, "yoy": yoy,
            "report_latest": ld,
        })
    funnel["value"] = len(value_pass)
    funnel["value_drop"] = value_drop
    log("[bigmoney] 过扣非门槛 %d（剔除：无扣非%d 亏损%d PE>40 %d 同比≤0 %d）" % (
        len(value_pass), value_drop["kcf_none"], value_drop["kcf_le0"],
        value_drop["pe_gt"], value_drop["yoy_le0"]))

    # 5) 季报期末以来涨幅 + 均线（K线）→ 位置门槛：「未脱离成本区 + 还在上升（未破位）」
    ind_map = load_industry_map()
    pool = []
    kfail = 0
    band_pass = 0
    for v in value_pass:
        r = v["row"]
        code = str(r["SECURITY_CODE"])
        ks = fetch_kline_stats(code, report_date, v["q"].get("price"))
        if ks is None:
            kfail += 1
            continue
        chg = ks["chg_since_report"]
        if chg < MIN_CHG_SINCE or chg > MAX_CHG_SINCE:
            continue
        band_pass += 1
        px = v["q"].get("price") or 0
        if not ks.get("ma20") or px < ks["ma20"]:
            continue  # 跌破 20 日线 = 趋势走坏，不算「还在上升」
        action = r.get("HOLDCHA")
        try:
            qchange = float(r.get("QCHANGE_RATE") or 0)
        except Exception:
            qchange = 0.0
        score, parts = score_stock(action, qchange, v["pe_kcf"], chg, v["yoy"])
        if score < MIN_SCORE:
            continue
        pool.append({
            "code": code,
            "name": str(r.get("SECURITY_NAME_ABBR") or ""),
            "industry": ind_map.get(code, ""),
            "action": action,
            "qchange_pct": round(qchange, 1),
            "hold_ratio": round(float(r.get("FREESHARES_RATIO") or 0), 2),
            "hold_value_yi": round(float(r.get("HOLD_VALUE") or 0) / 1e8, 2),
            "price": round(px, 2),
            "mcap_yi": round(v["q"].get("mcap_yi") or 0, 1),
            "pe_kcf": round(v["pe_kcf"], 1),
            "kcf_yoy": round(v["yoy"], 1),
            "kcf_ttm_yi": round(v["ttm"] / 1e8, 2),
            "chg_since_report": round(chg, 1),
            "dd_from_high": round(ks["dd_from_high"], 1) if ks.get("dd_from_high") is not None else None,
            "chg20": round(ks["chg20"], 1) if ks.get("chg20") is not None else None,
            "ma20": round(ks["ma20"], 2) if ks.get("ma20") else None,
            "score": score,
            "grade": grade_of(score),
            "score_parts": parts,
        })
        time.sleep(0.12)
    pool.sort(key=lambda x: (-x["score"], x["code"]))
    funnel["band"] = band_pass
    funnel["pool"] = len(pool)
    funnel["pool_new"] = sum(1 for p in pool if p["action"] == "新进")
    funnel["pool_add"] = sum(1 for p in pool if p["action"] == "增仓")
    funnel["kfail"] = kfail
    log("[bigmoney] 涨幅带[-10,30] %d → 站上MA20 入池 %d 只（K线缺失 %d）" % (band_pass, len(pool), kfail))

    # 6) 长期跟踪台账
    track = load_track()
    added = update_track(track, report_date, pool, quotes, today)
    log("[bigmoney] 台账 entries=%d (+%d) stats=%s" % (
        track.get("stats", {}).get("entries", 0), added,
        json.dumps(track.get("stats", {}), ensure_ascii=False)))

    # 7) 每日分析
    verdict_txt = _load_verdict_txt()
    analysis = build_analysis(report_date, funnel, pool, today, verdict_txt, track)

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    payload = {
        "update_time": now_str,
        "report_date": report_date,
        "source": "东方财富 机构持仓 RPT_MAIN_ORGHOLD（社保 ORG_TYPE=03）+ F10 扣非 + 腾讯行情",
        "caliber": "社保最新季报新进/增仓 · 非ST沪深主板创业板 · 市值≥30亿 · 扣非TTM>0且扣非PE≤40 · 扣非同比>0 · 季报以来涨幅-10%~+30% · 现价站上20日线",
        "rules": {
            "org": "社保基金", "action": ["新进", "增仓"],
            "min_mcap_yi": MIN_MCAP_YI, "max_pe_kcf": MAX_PE_KCF,
            "min_chg_since_report": MIN_CHG_SINCE, "max_chg_since_report": MAX_CHG_SINCE,
            "above_ma20": True,
            "score": "动作30 + 估值25 + 位置25 + 质量20",
        },
        "funnel": funnel,
        "analysis": analysis,
        "pool": pool,
        "track": {
            "since": track.get("since"),
            "stats": track.get("stats"),
            "daily": track.get("daily", [])[-30:],
            "entries": track.get("entries", []),
        },
    }
    js = ("// 大资金观测 · 社保基金重仓观测池（选股策略→大资金观测 tab）· 自动生成 勿手改\n"
          "// 生成器 algorithms/gen_bigmoney_observe.py\n"
          "window.BIGMONEY = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n")
    _write_atomic(OUT_JS, js)
    _write_atomic(TRACK_FILE, json.dumps(track, ensure_ascii=False, indent=1))
    log("[bigmoney] wrote %s (%d bytes)" % (OUT_JS, len(js.encode("utf-8"))))
    log("[bigmoney] wrote %s" % TRACK_FILE)
    log("[bigmoney] done")


if __name__ == "__main__":
    main()
