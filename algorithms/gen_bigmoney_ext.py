#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""大资金观测 · 扩展层（2026-12-22 主人令「按你判断的3点都做」）

三块内容：
  ① 其他季报大资金（与社保同一套筛选口径）：
     · 险资：机构持仓 RPT_MAIN_ORGHOLD ORG_TYPE=05 保险（新进/增仓 + 扣非低PE + 位置门槛）
     · 养老金：十大流通股东 RPT_F10_EH_FREEHOLDERS HOLDER_TYPE="基本养老基金"，
       与上一季对比得出 新进/增仓，再走同一套扣非估值 + 涨幅带 + MA20 门槛
  ② 实时大资金事件（T+0 / 无季报滞后）：
     · 回购（东财 RPTA_WEB_GETHGLIST_NEW）：新方案 / 实施中进度 / 完成实施，剔终止
     · 大股东·董监高增持（东财 RPT_SHARE_HOLDER_INCREASE，近 14 日，剔 ETF/基金申赎）
     · 举牌 / 权益变动公告（巨潮公告检索「权益变动报告书」，标题匹配，剔 ETF 类）
  ③ 市场底参考（不入选股池）：
     · 汇金（中央汇金投资 10061230 + 汇金资管 10506881）/ 证金 10196008 十大流通股东持股
     · 4 只沪深300ETF 季末份额（天天基金 F10 规模变动）→ 份额增减 = 托底资金动向

输出：data/BIGMONEY_EXT.js → window.BIGMONEY_EXT
用法：python algorithms/gen_bigmoney_ext.py
      （测试：BIGMONEY_OUT_DIR=E:/Temp/_bm_out python algorithms/gen_bigmoney_ext.py）
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import gen_bigmoney_observe as obs  # noqa: E402

ROOT = obs.ROOT
OUT_DIR = obs.OUT_DIR
DATA_DIR = obs.DATA_DIR
OUT_JS = os.path.join(DATA_DIR, "BIGMONEY_EXT.js")

log = obs.log
DC = obs.DC
_get_text = obs._get_text

# 险资 / 养老金 与社保共用同一套门槛
ORG_INSURANCE = "05"

HOLDER_CODES = {
    "汇金投资": "10061230",
    "汇金资管": "10506881",
    "证金公司": "10196008",
}
ETF_LIST = [("510300", "沪深300ETF华泰柏瑞"), ("510330", "沪深300ETF华夏"),
            ("510310", "沪深300ETF易方达"), ("159919", "沪深300ETF嘉实")]
REPUR_LABEL = {
    "001": "董事会预案", "002": "股东大会通过", "003": "实施中",
    "004": "实施中", "005": "实施中", "006": "完成实施", "007": "停止实施",
}
EVENT_EXCLUDE_KW = ("基金", "ETF", "指数", "资管", "理财", "信托计划")
JUPAI_EXCLUDE_KW = ("减持", "ETF", "指数", "基金", "减少", "不存在", "更正", "出让", "被动稀释")


# --------------------------------------------------------------------------
# 通用：带重试分页拉数（东财 datacenter）
# --------------------------------------------------------------------------
def dc_all(params, max_pages=40, host=DC, sleep=0.12):
    rows, page = [], 1
    while page <= max_pages:
        p = dict(params)
        p["pageSize"] = 500
        p["pageNumber"] = page
        url = host + "?" + urllib.parse.urlencode(p, quote_via=urllib.parse.quote)
        j = None
        for attempt in range(4):
            try:
                j = json.loads(_get_text(url, timeout=30))
                if j.get("result"):
                    break
                log("[warn] dc_all empty %s p%d: %s" % (params.get("reportName"), page, j.get("message")))
            except Exception as e:  # noqa
                log("[warn] dc_all err %s p%d: %s" % (params.get("reportName"), page, str(e)[:80]))
            time.sleep(1.0 + attempt)
        if not j or not j.get("result"):
            break
        r = j["result"]
        data = r.get("data") or []
        rows.extend(data)
        if len(rows) >= int(r.get("count") or 0) or not data:
            break
        page += 1
        time.sleep(sleep)
    return rows


# --------------------------------------------------------------------------
# 1) 季报大资金：统一筛选管线（与社保同一套硬门槛）
# --------------------------------------------------------------------------
def screen_and_score(cands, report_date, ind_map, tag=""):
    """cands: [{code,name,action,qchange_pct,hold_ratio,hold_value_yi}]
    返回 (pool, funnel)。门槛与 gen_bigmoney_observe 完全一致。"""
    funnel = {
        "act": len(cands),
        "new": sum(1 for c in cands if c["action"] == "新进"),
        "add": sum(1 for c in cands if c["action"] == "增仓"),
    }
    clean = []
    for c in cands:
        code = str(c.get("code") or "")
        if len(code) != 6 or not obs._is_main_board(code) or obs._is_st(c.get("name")):
            continue
        clean.append(c)
    funnel["clean"] = len(clean)

    quotes = obs.fetch_quotes([c["code"] for c in clean])
    clean = [c for c in clean if (quotes.get(c["code"]) or {}).get("mcap_yi", 0) >= obs.MIN_MCAP_YI]
    funnel["mcap"] = len(clean)

    f10 = obs.fetch_f10([c["code"] for c in clean])
    value_pass = []
    drop = {"kcf_none": 0, "kcf_le0": 0, "pe_gt": 0, "yoy_le0": 0}
    for c in clean:
        code = c["code"]
        q = quotes.get(code) or {}
        ttm, ld, yoy = obs.calc_ttm_kcf(f10.get(code) or [])
        if ttm is None:
            drop["kcf_none"] += 1
            continue
        if ttm <= 0:
            drop["kcf_le0"] += 1
            continue
        mcap_yuan = (q.get("mcap_yi") or 0) * 1e8
        if mcap_yuan <= 0:
            drop["kcf_none"] += 1
            continue
        pe_kcf = mcap_yuan / ttm
        if pe_kcf > obs.MAX_PE_KCF:
            drop["pe_gt"] += 1
            continue
        if yoy is None or yoy <= 0:
            drop["yoy_le0"] += 1
            continue
        value_pass.append({"c": c, "q": q, "ttm": ttm, "pe_kcf": pe_kcf, "yoy": yoy})
    funnel["value"] = len(value_pass)
    funnel["value_drop"] = drop

    pool = []
    band_pass = 0
    kfail = 0
    for v in value_pass:
        c = v["c"]
        code = c["code"]
        ks = obs.fetch_kline_stats(code, report_date, v["q"].get("price"))
        if ks is None:
            kfail += 1
            continue
        chg = ks["chg_since_report"]
        if chg < obs.MIN_CHG_SINCE or chg > obs.MAX_CHG_SINCE:
            continue
        band_pass += 1
        px = v["q"].get("price") or 0
        if not ks.get("ma20") or px < ks["ma20"]:
            continue
        action = c["action"]
        qchange = float(c.get("qchange_pct") or 0)
        score, parts = obs.score_stock(action, qchange, v["pe_kcf"], chg, v["yoy"])
        pool.append({
            "code": code,
            "name": c.get("name") or "",
            "industry": ind_map.get(code, ""),
            "action": action,
            "qchange_pct": round(qchange, 1),
            "hold_ratio": round(float(c.get("hold_ratio") or 0), 2),
            "hold_value_yi": round(float(c.get("hold_value_yi") or 0), 2),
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
            "grade": obs.grade_of(score),
            "score_parts": parts,
        })
        time.sleep(0.12)
    pool.sort(key=lambda x: (-x["score"], x["code"]))
    funnel["band"] = band_pass
    funnel["pool"] = len(pool)
    funnel["kfail"] = kfail
    log("[ext%s] 漏斗：动作 %d → 非ST主板 %d → 市值≥30亿 %d → 扣非门槛 %d → 涨幅带 %d → 站上MA20 入池 %d（K线缺 %d）" % (
        tag, funnel["act"], funnel["clean"], funnel["mcap"], funnel["value"], band_pass, len(pool), kfail))
    return pool, funnel


def build_insurance(report_date, ind_map):
    rows = obs.fetch_org_hold(report_date, ORG_INSURANCE)
    cands = []
    for r in rows:
        act = r.get("HOLDCHA")
        if act not in ("新进", "增仓"):
            continue
        cands.append({
            "code": str(r.get("SECURITY_CODE") or ""),
            "name": str(r.get("SECURITY_NAME_ABBR") or ""),
            "action": act,
            "qchange_pct": float(r.get("QCHANGE_RATE") or 0),
            "hold_ratio": float(r.get("FREESHARES_RATIO") or 0),
            "hold_value_yi": float(r.get("HOLD_VALUE") or 0) / 1e8,
        })
    pool, funnel = screen_and_score(cands, report_date, ind_map, tag="·险资")
    funnel["holders"] = len(rows)
    return {"label": "保险资金", "holders": len(rows), "pool": pool, "funnel": funnel}


def _pension_fetch(end_date):
    rows = dc_all({
        "reportName": "RPT_F10_EH_FREEHOLDERS",
        "columns": "SECURITY_CODE,SECURITY_NAME_ABBR,HOLDER_NAME,HOLD_NUM,FREE_HOLDNUM_RATIO",
        "filter": '(END_DATE=\'%s\')(HOLDER_TYPE="基本养老基金")' % end_date,
        "sortColumns": "SECURITY_CODE", "sortTypes": "1",
    })
    agg = {}
    for r in rows:
        code = str(r.get("SECURITY_CODE") or "")
        if len(code) != 6:
            continue
        a = agg.setdefault(code, {"code": code, "name": str(r.get("SECURITY_NAME_ABBR") or ""),
                                  "shares": 0.0, "ratio": 0.0, "combos": set()})
        a["shares"] += float(r.get("HOLD_NUM") or 0)
        a["ratio"] += float(r.get("FREE_HOLDNUM_RATIO") or 0)
        if r.get("HOLDER_NAME"):
            a["combos"].add(r["HOLDER_NAME"])
    return agg


def prev_quarter(report_date):
    """报告期的上一季末（09-30→06-30, 06-30→03-31, 03-31→上年12-31, 12-31→09-30）"""
    try:
        dt = datetime.strptime(report_date, "%Y-%m-%d").date()
    except Exception:
        return None
    y, m = dt.year, dt.month - 3
    if m <= 0:
        m += 12
        y -= 1
    day = 31 if m in (3, 12) else 30
    if y < 2015:
        return None
    return "%04d-%02d-%02d" % (y, m, day)


def build_pension(report_date, ind_map):
    cur = _pension_fetch(report_date)
    prev_d = prev_quarter(report_date)
    prev = _pension_fetch(prev_d) if prev_d else {}
    cands = []
    for code, a in cur.items():
        p = prev.get(code)
        if p is None:
            action = "新进"
            qchg = 100.0
        else:
            if a["shares"] <= p["shares"] + 1e-6:
                continue
            action = "增仓"
            qchg = (a["shares"] / p["shares"] - 1) * 100.0 if p["shares"] > 0 else 0.0
        cands.append({
            "code": code, "name": a["name"], "action": action,
            "qchange_pct": round(min(qchg, 9999.0), 1),
            "hold_ratio": round(a["ratio"], 2),
            "hold_value_yi": 0.0,  # 养老金不做市值口径，占位
            "combos": sorted(a["combos"])[:3],
            "n_combos": len(a["combos"]),
        })
    pool, funnel = screen_and_score(cands, report_date, ind_map, tag="·养老金")
    # 补写组合数与占流通比（screen 已带 hold_ratio）
    cmap = {c["code"]: c for c in cands}
    for p in pool:
        c = cmap.get(p["code"]) or {}
        p["n_combos"] = c.get("n_combos", 0)
    funnel["holders"] = len(cur)
    funnel["prev_date"] = prev_d
    return {"label": "基本养老保险基金", "holders": len(cur), "prev_date": prev_d,
            "pool": pool, "funnel": funnel}


# --------------------------------------------------------------------------
# 2) 实时大资金事件
# --------------------------------------------------------------------------
def _yn(v):
    try:
        return float(v or 0)
    except Exception:
        return 0.0


def build_repurchase(today):
    since = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=21)).strftime("%Y-%m-%d")
    rows = dc_all({
        "reportName": "RPTA_WEB_GETHGLIST_NEW",
        "columns": "DIM_SCODE,SECURITYSHORTNAME,REPURPROGRESS,REPURAMOUNT,REPURNUM,"
                   "REPURAMOUNTLOWER,REPURAMOUNTLIMIT,REPURPRICECAP,REPURSTARTDATE,"
                   "REPURENDDATE,UPDATEDATE,DIM_DATE,FINISHDATE",
        "filter": "(UPDATEDATE>='%s')" % since,
        "sortColumns": "UPD,DIM_DATE,DIM_SCODE", "sortTypes": "-1,-1,-1",
    }, max_pages=12)
    latest = {}
    for r in rows:
        code = str(r.get("DIM_SCODE") or "")
        name = str(r.get("SECURITYSHORTNAME") or "")
        if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
            continue
        prog = str(r.get("REPURPROGRESS") or "")
        if prog == "007":
            continue
        upd = str(r.get("UPDATEDATE") or "")[:10]
        key = code
        old = latest.get(key)
        if old is None or upd > old["updated"]:
            low = _yn(r.get("REPURAMOUNTLOWER")) / 1e8
            high = _yn(r.get("REPURAMOUNTLIMIT")) / 1e8
            done = _yn(r.get("REPURAMOUNT")) / 1e8
            latest[key] = {
                "code": code, "name": name,
                "progress": prog, "progress_label": REPUR_LABEL.get(prog, prog),
                "plan_low_yi": round(low, 2), "plan_high_yi": round(high, 2),
                "done_yi": round(done, 2),
                "done_pct": round(done / low * 100, 0) if low > 0 else None,
                "price_cap": float(r.get("REPURPRICECAP") or 0) or None,
                "updated": upd,
                "start": str(r.get("REPURSTARTDATE") or "")[:10] or None,
                "end": str(r.get("REPURENDDATE") or "")[:10] or None,
            }
    items = sorted(latest.values(), key=lambda x: (x["updated"], x["plan_high_yi"]), reverse=True)
    n_active = sum(1 for x in items if x["progress"] in ("003", "004", "005"))
    n_done = sum(1 for x in items if x["progress"] == "006")
    n_plan = sum(1 for x in items if x["progress"] in ("001", "002"))
    log("[ext·回购] 近21日 %d 条 → 去重后 %d 只（预案/通过 %d · 实施中 %d · 完成 %d）" % (
        len(rows), len(items), n_plan, n_active, n_done))
    return {"since": since, "total": len(items), "n_plan": n_plan, "n_active": n_active,
            "n_done": n_done, "items": items[:20]}


def build_increase(today):
    since = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=14)).strftime("%Y-%m-%d")
    rows = dc_all({
        "reportName": "RPT_SHARE_HOLDER_INCREASE",
        "columns": "NOTICE_DATE,SECURITY_CODE,SECURITY_NAME_ABBR,HOLDER_NAME,DIRECTION,"
                   "CHANGE_NUM,HOLD_RATIO,CLOSE_PRICE,REAL_PRICE,NEWEST_PRICE,START_DATE,"
                   "END_DATE,TRADE_DATE,AFTER_CHANGE_RATE,CHANGE_RATE,HOLD_RATIO",
        "filter": "(NOTICE_DATE>='%s')(DIRECTION=\"增持\")" % since,
        "sortColumns": "NOTICE_DATE", "sortTypes": "-1",
    }, max_pages=8)
    best = {}
    for r in rows:
        code = str(r.get("SECURITY_CODE") or "")
        name = str(r.get("SECURITY_NAME_ABBR") or "")
        holder = str(r.get("HOLDER_NAME") or "")
        if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
            continue
        if any(k in holder for k in EVENT_EXCLUDE_KW):
            continue
        num = _yn(r.get("CHANGE_NUM"))  # 万股
        if num <= 0:
            continue
        px = _yn(r.get("REAL_PRICE")) or _yn(r.get("CLOSE_PRICE")) or _yn(r.get("NEWEST_PRICE"))
        if px <= 0:
            px = 0.0
        amt_yi = num * 1e4 * px / 1e8
        nd = str(r.get("NOTICE_DATE") or "")[:10]
        key = (code, holder)
        old = best.get(key)
        if old is None or nd > old["date"]:
            best[key] = {
                "code": code, "name": name, "holder": holder[:40],
                "date": nd, "shares_wan": round(num, 1), "amount_yi": round(amt_yi, 2),
                "price": round(px, 2) if px else None,
                "hold_pct": round(_yn(r.get("HOLD_RATIO")), 2) if r.get("HOLD_RATIO") is not None else None,
                "chg_ratio": round(_yn(r.get("AFTER_CHANGE_RATE")), 2) if r.get("AFTER_CHANGE_RATE") is not None else None,
            }
    items = sorted(best.values(), key=lambda x: x["amount_yi"], reverse=True)
    log("[ext·增持] 近14日 %d 条 → 合格 %d 条（剔ETF/基金/ST）" % (len(rows), len(items)))
    return {"since": since, "total": len(items), "items": items[:20]}


def build_jupai(today):
    since = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=14)).strftime("%Y-%m-%d")
    items = []
    try:
        data = urllib.parse.urlencode({
            "searchkey": "权益变动报告书", "sdate": since, "edate": today,
            "isfulltext": "false", "sortName": "pubdate", "sortType": "desc", "pageNum": 1,
        }).encode()
        req = urllib.request.Request(
            "http://www.cninfo.com.cn/new/fulltextSearch/full", data=data,
            headers={"User-Agent": obs.UA, "Referer": "http://www.cninfo.com.cn/",
                     "X-Requested-With": "XMLHttpRequest"})
        with urllib.request.urlopen(req, timeout=25, context=obs.CTX) as r:
            j = json.loads(r.read().decode("utf-8", "replace"))
        seen = {}
        for a in (j.get("announcements") or []):
            code = str(a.get("secCode") or "")
            name = str(a.get("secName") or "")
            title = re.sub(r"</?em>", "", str(a.get("announcementTitle") or ""))
            if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
                continue
            if "权益变动" not in title:
                continue
            if any(k in title for k in JUPAI_EXCLUDE_KW):
                continue
            ts = int(a.get("announcementTime") or 0) / 1000
            d = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts > 0 else ""
            old = seen.get(code)
            if old is None or d > old["date"]:
                seen[code] = {"code": code, "name": name, "title": title[:48], "date": d}
        items = sorted(seen.values(), key=lambda x: x["date"], reverse=True)
        log("[ext·举牌] 巨潮检索 %s~%s → 标题匹配 %d 只" % (since, today, len(items)))
    except Exception as e:  # noqa
        log("[warn] 巨潮举牌检索失败: %s" % (str(e)[:120],))
    return {"since": since, "total": len(items), "items": items[:15],
            "note": "巨潮公告标题匹配「权益变动报告书」，已剔除 ETF/指数基金/减持类；含 5% 举牌与权益变动披露。"}


# --------------------------------------------------------------------------
# 3) 市场底参考：汇金/证金 + 300ETF 份额
# --------------------------------------------------------------------------
def _holder_rows(end_date, holder_code):
    return dc_all({
        "reportName": "RPT_F10_EH_FREEHOLDERS",
        "columns": "SECURITY_CODE,SECURITY_NAME_ABBR,HOLDER_NAME,HOLD_NUM,HOLDER_MARKET_CAP,FREE_HOLDNUM_RATIO",
        "filter": '(END_DATE=\'%s\')(HOLDER_CODE="%s")' % (end_date, holder_code),
        "sortColumns": "SECURITY_CODE", "sortTypes": "1",
    }, max_pages=3)


def _agg_holder(rows):
    agg = {}
    for r in rows:
        code = str(r.get("SECURITY_CODE") or "")
        if len(code) != 6:
            continue
        a = agg.setdefault(code, {"code": code, "name": str(r.get("SECURITY_NAME_ABBR") or ""),
                                  "mcap_yi": 0.0, "ratio": 0.0})
        a["mcap_yi"] += _yn(r.get("HOLDER_MARKET_CAP")) / 1e8
        a["ratio"] += _yn(r.get("FREE_HOLDNUM_RATIO"))
    return agg


def build_bottom(report_date, prev_date):
    def one(label, codes):
        cur, prev = {}, {}
        for c in codes:
            rows_c = _holder_rows(report_date, c)
            rows_p = _holder_rows(prev_date, c) if prev_date else []
            for k, v in _agg_holder(rows_c).items():
                a = cur.setdefault(k, {"code": k, "name": v["name"], "mcap_yi": 0.0, "ratio": 0.0})
                a["mcap_yi"] += v["mcap_yi"]
                a["ratio"] += v["ratio"]
            for k, v in _agg_holder(rows_p).items():
                a = prev.setdefault(k, {"code": k, "name": v["name"], "mcap_yi": 0.0, "ratio": 0.0})
                a["mcap_yi"] += v["mcap_yi"]
                a["ratio"] += v["ratio"]
            time.sleep(0.1)
        top = sorted(cur.values(), key=lambda x: -x["mcap_yi"])[:8]
        new_cnt = sum(1 for k in cur if k not in prev)
        exit_cnt = sum(1 for k in prev if k not in cur)
        return {
            "label": label, "stocks": len(cur), "prev_stocks": len(prev),
            "new_cnt": new_cnt, "exit_cnt": exit_cnt,
            "total_mcap_yi": round(sum(v["mcap_yi"] for v in cur.values()), 1),
            "top": [{"code": t["code"], "name": t["name"], "mcap_yi": round(t["mcap_yi"], 1),
                     "ratio": round(t["ratio"], 2)} for t in top],
        }
    huijin = one("汇金", [HOLDER_CODES["汇金投资"], HOLDER_CODES["汇金资管"]])
    zhengjin = one("证金", [HOLDER_CODES["证金公司"]])

    etfs = []
    for code, name in ETF_LIST:
        try:
            txt = _get_text("https://fund.eastmoney.com/pingzhongdata/%s.js" % code,
                            timeout=25, retries=2, referer="https://fund.eastmoney.com/")
            m = re.search(r"Data_fluctuationScale\s*=\s*(\{.*?\});", txt)
            if not m:
                continue
            j = json.loads(m.group(1))
            cats = j.get("categories") or []
            ser = j.get("series") or []
            pts = [(cats[i], _yn((ser[i] or {}).get("y"))) for i in range(min(len(cats), len(ser)))]
            if not pts:
                continue
            q, sh = pts[-1]
            pq, psh = pts[-2] if len(pts) >= 2 else (None, None)
            etfs.append({
                "code": code, "name": name, "quarter": q, "shares_yi": round(sh, 1),
                "prev_quarter": pq, "prev_shares_yi": round(psh, 1) if psh is not None else None,
                "chg_yi": round(sh - psh, 1) if psh is not None else None,
                "qoq_pct": round((sh / psh - 1) * 100, 1) if psh else None,
            })
        except Exception as e:  # noqa
            log("[warn] ETF份额 %s 失败: %s" % (code, str(e)[:80]))
        time.sleep(0.15)

    tot = sum(x["shares_yi"] for x in etfs) if etfs else 0
    tot_prev = sum(x["prev_shares_yi"] for x in etfs if x.get("prev_shares_yi") is not None) if etfs else 0
    chg_tot = round(tot - tot_prev, 1) if etfs else 0
    if etfs:
        q = etfs[0]["quarter"]
        if chg_tot > 0:
            etf_txt = "4 只沪深300ETF %s 季末份额合计 %.0f 亿份，较上季 %+.0f 亿份（+%.1f%%）→ 托底资金在增配" % (
                q, tot, chg_tot, chg_tot / tot_prev * 100 if tot_prev else 0)
        else:
            etf_txt = "4 只沪深300ETF %s 季末份额合计 %.0f 亿份，较上季 %+.0f 亿份（%.1f%%）→ 份额在缩减" % (
                q, tot, chg_tot, chg_tot / tot_prev * 100 if tot_prev else 0)
    else:
        etf_txt = "ETF 份额数据暂缺"
    hz_txt = "汇金十大流通股东持股 %d 只（上季 %d，新进 %d / 退出 %d）· 证金 %d 只（上季 %d，新进 %d / 退出 %d）" % (
        huijin["stocks"], huijin["prev_stocks"], huijin["new_cnt"], huijin["exit_cnt"],
        zhengjin["stocks"], zhengjin["prev_stocks"], zhengjin["new_cnt"], zhengjin["exit_cnt"])
    log("[ext·市场底] %s | %s" % (hz_txt, etf_txt))
    return {
        "report_date": report_date, "prev_date": prev_date,
        "huijin": huijin, "zhengjin": zhengjin,
        "etf": etfs, "etf_total_yi": round(tot, 1), "etf_total_prev_yi": round(tot_prev, 1),
        "etf_chg_yi": chg_tot, "etf_quarter": etfs[0]["quarter"] if etfs else None,
        "etf_txt": etf_txt, "hz_txt": hz_txt,
    }


# --------------------------------------------------------------------------
# 主流程
# --------------------------------------------------------------------------
def _write_atomic(path, text):
    obs._write_atomic(path, text)


def main():
    today = datetime.now().strftime("%Y-%m-%d")
    log("[ext] start %s" % datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    ind_map = obs.load_industry_map()

    report_date = obs.latest_report_date("03")
    # 保险最新季报（一般与社保同期）
    try:
        insure_rd = obs.latest_report_date(ORG_INSURANCE)
    except Exception:
        insure_rd = report_date
    log("[ext] 社保 report_date=%s / 险资 report_date=%s" % (report_date, insure_rd))

    try:
        ins = build_insurance(insure_rd, ind_map)
    except Exception as e:  # noqa
        log("[warn] 险资池失败: %s" % (str(e)[:160],))
        ins = {"label": "保险资金", "holders": 0, "pool": [], "funnel": {}, "error": str(e)[:120]}

    try:
        pen = build_pension(report_date, ind_map)
    except Exception as e:  # noqa
        log("[warn] 养老金池失败: %s" % (str(e)[:160],))
        pen = {"label": "基本养老保险基金", "holders": 0, "pool": [], "funnel": {}, "error": str(e)[:120]}

    try:
        rep = build_repurchase(today)
    except Exception as e:  # noqa
        log("[warn] 回购事件失败: %s" % (str(e)[:160],))
        rep = {"since": None, "total": 0, "items": [], "n_plan": 0, "n_active": 0, "n_done": 0}
    try:
        inc = build_increase(today)
    except Exception as e:  # noqa
        log("[warn] 增持事件失败: %s" % (str(e)[:160],))
        inc = {"since": None, "total": 0, "items": []}
    try:
        jp = build_jupai(today)
    except Exception as e:  # noqa
        log("[warn] 举牌事件失败: %s" % (str(e)[:160],))
        jp = {"since": None, "total": 0, "items": []}

    try:
        bot = build_bottom(report_date, prev_quarter(report_date))
    except Exception as e:  # noqa
        log("[warn] 市场底参考失败: %s" % (str(e)[:160],))
        bot = {}

    payload = {
        "update_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "report_date": report_date,
        "insure": ins,
        "pension": pen,
        "events": {"date": today, "repurchase": rep, "increase": inc, "jupai": jp},
        "bottom": bot,
    }
    js = ("// 大资金观测 · 扩展层（险资/养老金 + 实时事件 + 市场底参考）· 自动生成 勿手改\n"
          "// 生成器 algorithms/gen_bigmoney_ext.py\n"
          "window.BIGMONEY_EXT = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n")
    _write_atomic(OUT_JS, js)
    log("[ext] wrote %s (%d bytes)" % (OUT_JS, len(js.encode("utf-8"))))
    log("[ext] done")


if __name__ == "__main__":
    main()
