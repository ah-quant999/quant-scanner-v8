#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""大资金多源共振 · 历史回放回测（2026-12-23 主人令「可，加回测吧」）

验证「大资金 ≥2 源共振」作为选股加权因子是否有真实超额。
产出: raw_data/backtest_bigmoney_resonance.json + data/BACKTEST_BIGMONEY_RESONANCE.js
登记: gen_backtest_all_algos.py SOURCES（策略回测页）+ update_v8.DATA_SOURCES

口径（诚实声明，写进产物 meta.assumptions）:
  1. 回放窗口 REPLAY_START=2026-11-01 起（Q3 持仓披露截止 10-31 之后）——
     险资/养老金源全程用 Q3 持仓静态池，无未来函数；合格判定用当前评分快照
     score>=RES_MIN_SCORE 近似（真值需逐日历史行情重评，当前评分时点漂移是已知近似）。
  2. 事件源（回购 21 日 / 增持 14 日 / 举牌 14 日）按公告日期逐日精确重放，
     评分复用 gen_bigmoney_ext 的纯函数 score_*，价格代入 T 日前复权收盘价。
  3. 共振 = 当日 ≥2 个来源合格（对齐 RES_MIN_SRC_SCORE=65）；同票连续共振取首日为信号。
  4. 交易口径: T 日收盘确认信号 → T+1 开盘买入（开盘≥昨收×1.097 视为一字/开盘涨停
     不可买，丢弃计数）→ T+1+N 收盘卖出（卖出日收盘≤昨收×0.902 视为跌停顺延，最多 3 日）
     → 扣双边 0.30%。
  5. 基准 = 全候选宇宙（任一源池出现过的全部标的）同档等权均值（β 代理，
     与 backtest_expectancy build_excess 的 baseline 口径同构）；excess = 组合均值 − baseline。
  6. K 线优先读 raw_data/kline_cache（6801 文件），缺失在线拉 qq proxy 日线并回填缓存。

运行: python algorithms/gen_bigmoney_resonance_bt.py [--push] [--days N]
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_bigmoney_observe as obs  # noqa: E402
import gen_bigmoney_ext as gext     # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RAW = os.path.join(ROOT, "raw_data")
DATA_DIR = os.path.join(ROOT, "data")
KLINE_CACHE = os.path.join(RAW, "kline_cache")
OUT_RAW = os.path.join(RAW, "backtest_bigmoney_resonance.json")
OUT_JS = os.path.join(DATA_DIR, "BACKTEST_BIGMONEY_RESONANCE.js")

REPLAY_START = "2026-11-01"
HORIZONS = [1, 5, 10, 20]
RES_MIN_SCORE = 65.0
FEE = 0.30          # 双边合计 %
BLOCK_UP = 1.097    # 开盘≥昨收×1.097 视为一字/开盘涨停
DEF_DOWN = 0.902    # 收盘≤昨收×0.902 视为跌停
MAX_DEFER = 3


def log(msg):
    print("[%s] %s" % (datetime.now().strftime("%H:%M:%S"), msg), flush=True)


# ------------------------------------------------------------------
# K 线：缓存优先（含 OHLC），缺失在线拉并回填
# ------------------------------------------------------------------
def _kline_online(code):
    pf = obs._pf(code)
    start = (datetime.now() - timedelta(days=400)).strftime("%Y-%m-%d")
    url = ("https://proxy.finance.qq.com/ifzqgtimg/appstock/app/newfqkline/get"
           "?param=%s,day,%s,,320,qfq" % (pf, start))
    try:
        txt = obs._get_text(url, timeout=20, retries=1, referer="https://gu.qq.com/")
        j = json.loads(txt)
        d = (j.get("data") or {}).get(pf) or {}
        arr = d.get("qfqday") or d.get("day") or None
        if not arr:
            return None
        rows = []
        for r in arr:
            try:
                rows.append({"date": r[0], "open": float(r[1]), "close": float(r[2]),
                             "high": float(r[3])})
            except Exception:
                continue
        return rows
    except Exception:
        return None


_KLINE_MEMO = {}


def kline_of(code):
    if code in _KLINE_MEMO:
        return _KLINE_MEMO[code]
    rows = None
    for fn in (os.path.join(KLINE_CACHE, "%s.json" % code),):
        try:
            with open(fn, "r", encoding="utf-8") as f:
                rows = json.load(f)
            if not isinstance(rows, list) or not rows:
                rows = None
        except Exception:
            rows = None
    if rows is None:
        rows = _kline_online(code)
        if rows:
            try:
                if not os.path.isdir(KLINE_CACHE):
                    os.makedirs(KLINE_CACHE, exist_ok=True)
                with open(os.path.join(KLINE_CACHE, "%s.json" % code), "w",
                          encoding="utf-8") as f:
                    json.dump(rows, f, ensure_ascii=False, separators=(",", ":"))
            except Exception:
                pass
            time.sleep(0.08)
    # date -> (open, high, close)
    out = {}
    if rows:
        for r in rows:
            try:
                d = r.get("date")
                o = r.get("open")
                c = r.get("close")
                h = r.get("high", c)
                if not d or not c:
                    continue
                out[d] = (float(o) if o else float(c), float(h) if h else float(c), float(c))
            except Exception:
                continue
    _KLINE_MEMO[code] = out
    return out


# ------------------------------------------------------------------
# 公告拉取（窗口覆盖整个回放期，一次拉全，逐日重放过滤）
# ------------------------------------------------------------------
def fetch_repurchase_rows(start):
    rows = gext.dc_all({
        "reportName": "RPTA_WEB_GETHGLIST_NEW",
        "columns": "DIM_SCODE,SECURITYSHORTNAME,REPURPROGRESS,REPURAMOUNT,REPURNUM,"
                   "REPURAMOUNTLOWER,REPURAMOUNTLIMIT,REPURPRICECAP,REPURSTARTDATE,"
                   "REPURENDDATE,UPDATEDATE,DIM_DATE,FINISHDATE",
        "filter": "(UPDATEDATE>='%s')" % start,
        "sortColumns": "UPD,DIM_DATE,DIM_SCODE", "sortTypes": "-1,-1,-1",
    }, max_pages=40)
    log("[拉取] 回购公告 %d 条" % len(rows))
    return rows


def fetch_increase_rows(start):
    rows = gext.dc_all({
        "reportName": "RPT_SHARE_HOLDER_INCREASE",
        "columns": "NOTICE_DATE,SECURITY_CODE,SECURITY_NAME_ABBR,HOLDER_NAME,DIRECTION,"
                   "CHANGE_NUM,HOLD_RATIO,CLOSE_PRICE,REAL_PRICE,NEWEST_PRICE,START_DATE,"
                   "END_DATE,TRADE_DATE,AFTER_CHANGE_RATE,CHANGE_RATE,HOLD_RATIO",
        "filter": "(NOTICE_DATE>='%s')(DIRECTION=\"增持\")" % start,
        "sortColumns": "NOTICE_DATE", "sortTypes": "-1",
    }, max_pages=20)
    log("[拉取] 增持公告 %d 条" % len(rows))
    return rows


def fetch_jupai_rows(start, today):
    items = {}
    for page in range(1, 11):
        data = urllib.parse.urlencode({
            "searchkey": "权益变动报告书", "sdate": start, "edate": today,
            "isfulltext": "false", "sortName": "pubdate", "sortType": "desc",
            "pageNum": page,
        }).encode()
        req = urllib.request.Request(
            "http://www.cninfo.com.cn/new/fulltextSearch/full", data=data,
            headers={"User-Agent": obs.UA, "Referer": "http://www.cninfo.com.cn/",
                     "X-Requested-With": "XMLHttpRequest"})
        try:
            with urllib.request.urlopen(req, timeout=25, context=obs.CTX) as r:
                j = json.loads(r.read().decode("utf-8", "replace"))
        except Exception as e:  # noqa
            log("[warn] 巨潮第 %d 页失败: %s" % (page, str(e)[:100]))
            break
        anns = j.get("announcements") or []
        for a in anns:
            code = str(a.get("secCode") or "")
            name = str(a.get("secName") or "")
            title = re.sub(r"</?em>", "", str(a.get("announcementTitle") or ""))
            if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
                continue
            if "权益变动" not in title or any(k in title for k in gext.JUPAI_EXCLUDE_KW):
                continue
            ts = int(a.get("announcementTime") or 0) / 1000
            d = datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts > 0 else ""
            old = items.get(code)
            if old is None or d > old["date"]:
                items[code] = {"code": code, "name": name, "title": title[:48], "date": d}
        if len(anns) < 20:
            break
        time.sleep(0.15)
    log("[拉取] 举牌/权益变动 %d 只" % len(items))
    return list(items.values())


def norm_repurchase(rows, asof):
    """按 T 日可见状态重放回购池（复刻 build_repurchase 去重/剔除规则）"""
    latest = {}
    for r in rows:
        code = str(r.get("DIM_SCODE") or "")
        name = str(r.get("SECURITYSHORTNAME") or "")
        if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
            continue
        if str(r.get("REPURPROGRESS") or "") == "007":
            continue
        upd = str(r.get("UPDATEDATE") or "")[:10]
        if not upd or upd > asof:
            continue
        old = latest.get(code)
        if old is None or upd > old["updated"]:
            latest[code] = {
                "code": code, "name": name,
                "progress": str(r.get("REPURPROGRESS") or ""),
                "plan_low_yi": gext._yn(r.get("REPURAMOUNTLOWER")) / 1e8,
                "plan_high_yi": gext._yn(r.get("REPURAMOUNTLIMIT")) / 1e8,
                "done_yi": gext._yn(r.get("REPURAMOUNT")) / 1e8,
                "price_cap": float(r.get("REPURPRICECAP") or 0) or None,
                "updated": upd,
            }
    return latest


def norm_increase(rows, asof):
    best = {}
    for r in rows:
        code = str(r.get("SECURITY_CODE") or "")
        name = str(r.get("SECURITY_NAME_ABBR") or "")
        holder = str(r.get("HOLDER_NAME") or "")
        if len(code) != 6 or obs._is_st(name) or not obs._is_main_board(code):
            continue
        if any(k in holder for k in gext.EVENT_EXCLUDE_KW):
            continue
        nd = str(r.get("NOTICE_DATE") or "")[:10]
        if not nd or nd > asof:
            continue
        num = gext._yn(r.get("CHANGE_NUM"))
        if num <= 0:
            continue
        px = gext._yn(r.get("REAL_PRICE")) or gext._yn(r.get("CLOSE_PRICE")) or gext._yn(r.get("NEWEST_PRICE"))
        key = (code, holder)
        old = best.get(key)
        if old is None or nd > old["date"]:
            best[key] = {
                "code": code, "name": name, "holder": holder[:40], "date": nd,
                "amount_yi": round(num * 1e4 * (px or 0) / 1e8, 2),
                "hold_pct": round(gext._yn(r.get("HOLD_RATIO")), 2) if r.get("HOLD_RATIO") is not None else None,
                "chg_ratio": round(gext._yn(r.get("AFTER_CHANGE_RATE")), 2) if r.get("AFTER_CHANGE_RATE") is not None else None,
            }
    # per code 取最大增持额条目（对齐台账口径的近似：池以「股票」为单位）
    per_code = {}
    for x in best.values():
        o = per_code.get(x["code"])
        if o is None or x["amount_yi"] > o["amount_yi"]:
            per_code[x["code"]] = x
    return per_code


# ------------------------------------------------------------------
# 交易回测
# ------------------------------------------------------------------
def trade(kl, days, t_idx, hold):
    """kl: {date:(o,h,c)}, days: 交易日序列, t_idx: 信号日在 days 的下标。
    返回 (net_pct 或 None, buy_date)"""
    if t_idx + 1 >= len(days):
        return None, None
    d_buy = days[t_idx + 1]
    b = kl.get(d_buy)
    if not b:
        return None, None          # 停牌/无数据
    prev_c = kl.get(days[t_idx], (None, None, None))[2]
    if not prev_c:
        return None, None
    if b[0] >= prev_c * BLOCK_UP:
        return "BLOCKED", d_buy    # 一字/开盘涨停不可买
    buy_px = b[0]
    k = t_idx + 1 + hold
    if k >= len(days):
        return None, None          # 未来数据不足
    sell_idx = k
    for _ in range(MAX_DEFER):
        d_s = days[sell_idx]
        s = kl.get(d_s)
        if not s:
            return None, None
        prev_s = kl.get(days[sell_idx - 1], (None, None, None))[2]
        if prev_s and s[2] <= prev_s * DEF_DOWN and sell_idx < k + MAX_DEFER:
            sell_idx += 1          # 跌停顺延
            continue
        sell_px = s[2]
        return (sell_px / buy_px - 1) * 100.0 - FEE, d_buy
    return (kl[days[sell_idx]][2] / buy_px - 1) * 100.0 - FEE, d_buy


def mean(xs):
    xs = [x for x in xs if x is not None]
    return (sum(xs) / len(xs)) if xs else None


def main():
    today = datetime.now().strftime("%Y-%m-%d")
    t0 = datetime.now()
    days_n = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 130
    do_push = "--push" in sys.argv
    start = (datetime.strptime(today, "%Y-%m-%d") - timedelta(days=days_n)).strftime("%Y-%m-%d")
    replay_from = max(start, REPLAY_START)
    log("回放窗口 %s ~ %s" % (replay_from, today))

    # 1) 公告与季报池
    rep_rows = fetch_repurchase_rows(replay_from)
    inc_rows = fetch_increase_rows(replay_from)
    jup_rows = fetch_jupai_rows(replay_from, today)
    ind_map = obs.load_industry_map()
    log("[季报] 拉取险资/养老金 Q3 持仓 …")
    ins_pool = gext.build_insurance("2026-09-30", ind_map)
    pen_pool = gext.build_pension("2026-09-30", ind_map)
    ins_ok = {x["code"] for x in (ins_pool.get("pool") or []) if (x.get("score") or 0) >= RES_MIN_SCORE}
    pen_ok = {x["code"] for x in (pen_pool.get("pool") or []) if (x.get("score") or 0) >= RES_MIN_SCORE}
    log("[季报] 险资合格 %d 只 / 养老金合格 %d 只" % (len(ins_ok), len(pen_ok)))

    # 2) 候选宇宙与交易日历
    universe = {}
    for r in rep_rows:
        c = str(r.get("DIM_SCODE") or "")
        if len(c) == 6:
            universe[c] = 1
    for r in inc_rows:
        c = str(r.get("SECURITY_CODE") or "")
        if len(c) == 6:
            universe[c] = 1
    for x in jup_rows:
        universe[x["code"]] = 1
    for c in ins_ok:
        universe[c] = 1
    for c in pen_ok:
        universe[c] = 1
    universe = sorted(universe)
    log("[宇宙] 候选 %d 只，拉 K 线 …" % len(universe))
    kl_all = {}
    for i, c in enumerate(universe):
        kl_all[c] = kline_of(c)
        if (i + 1) % 60 == 0:
            log("  K 线 %d/%d" % (i + 1, len(universe)))
    have_kl = {c for c, k in kl_all.items() if k}
    log("[宇宙] 有 K 线 %d 只" % len(have_kl))
    cal = sorted({d for c in have_kl for d in kl_all[c]})
    days = [d for d in cal if d >= replay_from]
    log("[日历] 交易日 %d 个（%s ~ %s）" % (len(days), days[0] if days else "-", days[-1] if days else "-"))

    def qualified(T):
        """返回 {code: [source,...]} 当日各源合格名单"""
        q = {}
        def add(src, code):
            q.setdefault(code, []).append(src)
        for c, x in norm_repurchase(rep_rows, T).items():
            sc, _ = gext.score_repurchase(x, kl_all.get(c, {}).get(T, (None, None, None))[2] or 0)
            if sc >= RES_MIN_SCORE:
                add("回购", c)
        for c, x in norm_increase(inc_rows, T).items():
            sc, _ = gext.score_increase(x, T)
            if sc >= RES_MIN_SCORE:
                add("增持", c)
        for x in jup_rows:
            if x["date"] and x["date"] <= T and gext._days_between(T, x["date"]) <= 14:
                sc, _ = gext.score_jupai(x, T)
                if sc >= RES_MIN_SCORE:
                    add("举牌", x["code"])
        for src, ok in (("保险资金", ins_ok), ("社保基金", pen_ok)):
            for c in ok:
                add(src, c)
        return q

    # 3) 逐日共振 → 信号（同票连续共振取首日）
    idx_of = {d: i for i, d in enumerate(days)}
    signals = []
    last_res_day = {}
    for T in days:
        q = qualified(T)
        res = {c: s for c, s in q.items() if len(s) >= 2}
        for c, srcs in res.items():
            if last_res_day.get(c) == T:
                continue
            prev = last_res_day.get(c)
            consecutive = prev is not None and (datetime.strptime(T, "%Y-%m-%d") - datetime.strptime(prev, "%Y-%m-%d")).days <= 7 and prev in days
            if consecutive:
                last_res_day[c] = T
                continue
            last_res_day[c] = T
            signals.append({"code": c, "date": T, "sources": sorted(set(srcs))})
    log("[共振] 信号 %d 条（去连续后）" % len(signals))

    # 4) 回测各档 + 基准
    results = {}
    combo_stat = {}
    detail = []
    for h in HORIZONS:
        sig_rets = []
        for s in signals:
            r, _ = trade(kl_all.get(s["code"]) or {}, days, idx_of[s["date"]], h)
            if isinstance(r, float):
                sig_rets.append(r)
        results["T+%d" % h] = {
            "n": len(sig_rets),
            "win_rate": round(100.0 * sum(1 for x in sig_rets if x > 0) / len(sig_rets), 2) if sig_rets else None,
            "avg_ret": round(mean(sig_rets), 2) if sig_rets else None,
        }
    # 基准逐信号日计算（β 代理：与 backtest_expectancy baseline 同构）
    sig_days = sorted({s["date"] for s in signals})
    baseline = {}
    for h in HORIZONS:
        all_rets = []
        for T in sig_days:
            ti = idx_of[T]
            for c in have_kl:
                r, _ = trade(kl_all[c], days, ti, h)
                if isinstance(r, float):
                    all_rets.append(r)
        baseline["T+%d" % h] = round(mean(all_rets), 2) if all_rets else None
        log("基准 T+%d: n=%d avg=%.2f%%" % (h, len(all_rets), mean(all_rets) or 0))
    for h in HORIZONS:
        key = "T+%d" % h
        if results[key]["avg_ret"] is not None and baseline[key] is not None:
            results[key]["baseline"] = baseline[key]
            results[key]["excess"] = round(results[key]["avg_ret"] - baseline[key], 2)

    # 5) 共振组合分组（T+5 主口径）
    for s in signals:
        combo = " × ".join(s["sources"])
        combo_stat.setdefault(combo, []).append(s["code"])
    combo_out = {}
    for combo, codes in sorted(combo_stat.items(), key=lambda kv: -len(kv[1])):
        combo_out[combo] = {"n": len(codes)}
    for s in signals:
        r, _ = trade(kl_all.get(s["code"]) or {}, days, idx_of[s["date"]], 5)
        s["ret_t5"] = round(r, 2) if isinstance(r, float) else r
    combo_out2 = {}
    for combo in combo_out:
        rs = [s["ret_t5"] for s in signals if " × ".join(s["sources"]) == combo and isinstance(s["ret_t5"], float)]
        combo_out2[combo] = {
            "n": len(rs),
            "win_t5": round(100.0 * sum(1 for x in rs if x > 0) / len(rs), 1) if rs else None,
            "avg_t5": round(mean(rs), 2) if rs else None,
        }

    out = {
        "meta": {
            "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "method": "大资金多源共振历史回放：公告逐日重放+当日收盘价评分（事件源精确），季报源 Q3 静态池；"
                      "T 收盘信号→T+1 开盘买（涨停弃）→T+1+N 收盘卖（跌停顺延≤3）→扣双边 0.30%；"
                      "基准=候选宇宙同档等权（β代理）",
            "replay_window": [replay_from, today],
            "horizons": HORIZONS,
            "n_signals": len(signals),
            "n_universe": len(have_kl),
            "res_min_score": RES_MIN_SCORE,
            "assumptions": [
                "季报源（保险/养老金）合格判定用当前评分快照近似（评分时点漂移）",
                "举牌池当日可见性按公告日（巨潮）重放；回购/增持按 UPDATE/NOTICE 日期重放",
                "同票连续共振（间隔≤7日）取首日计信号，避免重复",
            ],
        },
        "summary": results,
        "by_combo_t5": combo_out2,
        "signals": signals[:400],
    }
    with open(OUT_RAW, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    js = ("// 大资金共振 · 历史回放回测 · 自动生成 勿手改\n"
          "// 生成器 algorithms/gen_bigmoney_resonance_bt.py\n"
          "window.BACKTEST_BIGMONEY_RESONANCE = " +
          json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write(js)
    log("[产物] %s (%dB) + %s (%dB)" % (OUT_RAW, os.path.getsize(OUT_RAW), OUT_JS, os.path.getsize(OUT_JS)))
    log("[结论] " + json.dumps({k: v for k, v in results.items()}, ensure_ascii=False))
    if do_push:
        sys.path.insert(0, "E:/v8data/scripts")
        from _v8ops_common import gh
        import base64 as b64
        for path in ("raw_data/backtest_bigmoney_resonance.json", "data/BACKTEST_BIGMONEY_RESONANCE.js"):
            local = os.path.join(ROOT, path)
            with open(local, "rb") as f:
                content = f.read()
            c, obj = gh("GET", "/repos/ah-quant999/quant-scanner-v8/contents/%s?ref=main" % path)
            body = {"message": "chore: 大资金共振回放回测产物（gen_bigmoney_resonance_bt.py）",
                    "content": b64.b64encode(content).decode(), "branch": "main"}
            if c == 200:
                body["sha"] = obj["sha"]
            c2, _ = gh("PUT", "/repos/ah-quant999/quant-scanner-v8/contents/%s" % path, body=body)
            log("[推送] %s -> HTTP %s" % (path, c2))
    log("done in %.1fs" % (datetime.now() - t0).total_seconds())


if __name__ == "__main__":
    main()
