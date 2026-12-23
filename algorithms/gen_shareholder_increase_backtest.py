#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""股东增持榜·真实回测生成器（2026-11-23 10:00 主人打包令·任务A）

问题：股东增持的股票是否在底部？增持后是否回暖拉升？

【样本口径】
  主样本 = 东方财富数据中心 RPT_SHARE_HOLDER_INCREASE 近 120 日**全部增持公告**
           —— 复用 algorithms/fetch_shareholder_change.py 的 fetch_page / 字段归一逻辑，
              不新建重复抓取管线；未来时戳截断与看板生成器完全一致。
  兜底样本 = data/SHAREHOLDER_CHANGE.js 的 increase_top（仅金额前 30 条，强偏差样本）——
              仅在东财接口不可达时启用，并在输出 sample.source 明确标注。
  看板 data/SHAREHOLDER_CHANGE.js 仅作 update_time / window_days 元信息对齐（20:30 链刷新后读取）。

【方法】
  ① 位置判定（信号日 = 公告日，T0 = 该股不晚于公告日的最后一根日K）：
       距250日低点涨幅 = close_T0 / min(low_T0-249..T0) - 1；
       位置分位 pos250 = (close - low250)/(high250-low250)（0=最低、1=最高）；
       距MA60偏离 = close_T0 / MA60_T0 - 1。
       「底部」定义：pos250 ≤ 0.30 且 close_T0 ≤ MA60_T0。样本 K 线不足 250 根 ⇒ 该股位置判 [MISSING]。
  ② 前瞻收益：入场 = 公告日之后首个交易日**开盘**（与仓内 backtest_lib 口径一致）；
       出场 = 持有 N 个交易日**收盘**（N=5/10/20）；净收益扣双边 0.30% 成本；
       超额 = 净收益 − 上证指数同期收益（raw_data/index_history.json，已收盘定稿日K）；
       最大回撤 = 持仓窗口内相对窗口最高收盘价的最大跌幅，与指数同期窗口同口径对比。
  ③ 分组：底部/非底部、增持金额中位数二分、变动后持股比例中位数二分、
       公告当日市场状态（上证收盘 vs MA20 → 牛/熊）、股东类型。
      ⚠ ratio 字段 = HOLD_RATIO「变动后持股比例」，**不是本次增持比例**；
        本次增持比例无历史期初持股字段 ⇒ 如实标 [MISSING]，绝不改名冒充。
  ④ 未成熟（T+N 尚未走完）/ 缺 K 线 / 缺指数对齐一律 None，不写 0，不污染胜率。

【诚实边界】
  · 公告日通常滞后于实际增持执行区间（start~end），位置为**公告日口径**，非增持执行日口径。
  · 全量样本仅覆盖近 120 日，市场环境分组基本落在单一年度；跨牛熊结论样本有限。
  · 同一股票多份公告为相关观测，未做事件窗口去重（另报 unique_codes 供参考）。
  · 本回测为观测统计，不进 Top3 / 终选，不构成投资建议。

产出： raw_data/shareholder_increase_backtest.json + data/SHAREHOLDER_INCREASE_BACKTEST.js
用法： python algorithms/gen_shareholder_increase_backtest.py [--dry] [--window 120]
"""
from __future__ import annotations

import argparse
import bisect
import datetime as dt
import json
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = ROOT / "raw_data"
KC = RAW / "kline_cache"
KCE = RAW / "kline_cache_ext"
sys.path.insert(0, str(ROOT / "algorithms"))

CST = dt.timezone(dt.timedelta(hours=8))
HORIZONS = (5, 10, 20)
COST_PCT = 0.30
POS_BOTTOM = 0.30
MIN_SAMPLE = 8                 # 低于此数标 small_sample=true，不据此下强结论
SAMPLE_PREVIEW = 25

_BARS: dict[str, dict | None] = {}
_IDX: dict | None = None


def bj_now() -> dt.datetime:
    return dt.datetime.now(CST)


def _parse_bar_rows(x):
    if isinstance(x, dict):
        x = x.get("bars") or x.get("data") or x.get("klines") or []
    rows = []
    for b in x:
        d = b.get("date") or b.get("d")
        c = b.get("close") if "close" in b else b.get("c")
        if not d or c is None:
            continue
        rows.append((str(d)[:10], float(b.get("open") if "open" in b else (b.get("o") or c)),
                     float(c), float(b.get("high") if "high" in b else (b.get("h") or c)),
                     float(b.get("low") if "low" in b else (b.get("l") or c))))
    rows.sort(key=lambda r: r[0])
    return rows


def bars_of(code: str):
    """优先 kline_cache，缺失退 kline_cache_ext（仓内既有管线，不新抓）。"""
    code = str(code).strip().lstrip(".")
    if code in _BARS:
        return _BARS[code]
    out = None
    for folder in (KC, KCE):
        p = folder / (code + ".json")
        if not p.exists():
            continue
        try:
            rows = _parse_bar_rows(json.loads(p.read_text(encoding="utf-8")))
            if rows:
                out = {
                    "dates": [r[0] for r in rows],
                    "open": [r[1] for r in rows],
                    "close": [r[2] for r in rows],
                    "high": [r[3] for r in rows],
                    "low": [r[4] for r in rows],
                }
                break
        except Exception:
            continue
    _BARS[code] = out
    return out


def index_series():
    """上证指数日K（raw_data/index_history.json，仓内既有管线）。"""
    global _IDX
    if _IDX is not None:
        return _IDX
    _IDX = {"dates": [], "close": []}
    p = RAW / "index_history.json"
    if p.exists():
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            rows = sorted(((str(x["d"])[:10], float(x["c"])) for x in d.get("klines", [])),
                          key=lambda r: r[0])
            _IDX = {"dates": [r[0] for r in rows], "close": [r[1] for r in rows]}
        except Exception as e:
            print("[sh-inc-bt] 指数历史读取失败: %s" % e, file=sys.stderr)
    return _IDX


def at_or_before(dates: list[str], target: str):
    return bisect.bisect_right(dates, target) - 1


def mdd_of(closes: list[float]):
    if not closes:
        return None
    peak, worst = closes[0], 0.0
    for c in closes:
        peak = max(peak, c)
        worst = min(worst, c / peak - 1.0)
    return round(worst * 100.0, 3)


def load_events(window_days: int):
    """返回 (events, source, errors)。优先上游全量，失败退看板 top30。"""
    errors = []
    cutoff = (bj_now().date() - dt.timedelta(days=window_days)).isoformat()
    today = bj_now().date().isoformat()
    try:
        import fetch_shareholder_change as fsh
        rows, seen = [], set()
        for pg in range(1, 13):
            _, data = fsh.fetch_page(pg, fsh.PAGE_SIZE)
            if not data:
                break
            stop = False
            for r in data:
                nd = str(r.get("NOTICE_DATE") or "")[:10]
                if not nd or nd > today:
                    continue
                if nd < cutoff:
                    stop = True
                    break
                if str(r.get("DIRECTION") or "") and "增" not in str(r.get("DIRECTION") or ""):
                    continue
                hname = str(r.get("HOLDER_NAME") or "")
                shares = fsh._f(r.get("CHANGE_NUM"), 0.0)
                price = fsh._price(r)
                key = (nd, str(r.get("SECURITY_CODE") or ""), hname, shares)
                if key in seen:
                    continue
                seen.add(key)
                rows.append({
                    "date": nd,
                    "code": str(r.get("SECURITY_CODE") or ""),
                    "name": str(r.get("SECURITY_NAME_ABBR") or ""),
                    "holder": hname,
                    "holder_type": fsh._classify(hname),
                    "shares": round(shares, 3),
                    "amount": round(abs(shares) * price / 1e4, 4) if (price and shares) else None,
                    "ratio": fsh._f(r.get("HOLD_RATIO")),
                    "start": str(r.get("START_DATE") or "")[:10],
                    "end": str(r.get("END_DATE") or "")[:10],
                })
            if stop:
                break
        if not rows:
            raise RuntimeError("上游返回 0 条增持记录")
        return rows, "东财上游全量明细（复用 fetch_shareholder_change.fetch_page，近%d日，未来时戳截断）" % window_days, errors
    except Exception as e:  # noqa: BLE001
        errors.append("上游失败: %s" % str(e)[:160])
    p = DATA / "SHAREHOLDER_CHANGE.js"
    txt = p.read_text(encoding="utf-8")
    d = json.loads(txt[txt.find("{"):txt.rfind("}") + 1])
    return list(d.get("increase_top") or []), "看板 data/SHAREHOLDER_CHANGE.js increase_top（上游失败兜底·金额前30强偏差样本）", errors


def _pct(x, n=1):
    return None if x is None else round(x, n)


def stats_of(events: list[dict], horizon: int) -> dict:
    """单 horizon 聚合。events 为已计算该档指标的样本。"""
    key = "T%d" % horizon
    v = [e[key]["net"] for e in events if e.get(key) and e[key].get("net") is not None]
    if not v:
        return {"n": 0, "note": "[MISSING] 该档无成熟样本"}
    ex = [e[key]["excess"] for e in events if e.get(key) and e[key].get("excess") is not None]
    gr = [e[key]["gross"] for e in events if e.get(key) and e[key].get("gross") is not None]
    mdd = [e[key]["mdd"] for e in events if e.get(key) and e[key].get("mdd") is not None]
    imdd = [e[key]["idx_mdd"] for e in events if e.get(key) and e[key].get("idx_mdd") is not None]
    better = [1 for e in events if e.get(key) and e[key].get("mdd") is not None
              and e[key].get("idx_mdd") is not None and e[key]["mdd"] > e[key]["idx_mdd"]]
    return {
        "n": len(v),
        "small_sample": len(v) < MIN_SAMPLE,
        "win_rate": round(100.0 * sum(1 for x in v if x > 0) / len(v), 1),
        "avg_net": round(st.mean(v), 2),
        "med_net": round(st.median(v), 2),
        "avg_gross": round(st.mean(gr), 2) if gr else None,
        "avg_excess": round(st.mean(ex), 2) if ex else None,
        "excess_win_rate": round(100.0 * sum(1 for x in ex if x > 0) / len(ex), 1) if ex else None,
        "n_excess": len(ex),
        "avg_mdd": round(st.mean(mdd), 2) if mdd else None,
        "avg_index_mdd": round(st.mean(imdd), 2) if imdd else None,
        "mdd_better_than_index_pct": round(100.0 * len(better) / len(mdd), 1) if mdd else None,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--window", type=int, default=120)
    args = ap.parse_args()

    idx = index_series()
    events, source, errors = load_events(args.window)
    print("[sh-inc-bt] 样本 %d 条公告，来源：%s" % (len(events), source))

    used, reasons = [], {"no_kline": 0, "signal_out_of_range": 0}
    for e in events:
        bars = bars_of(e.get("code"))
        if not bars:
            reasons["no_kline"] += 1
            continue
        ds = bars["dates"]
        i0 = at_or_before(ds, e.get("date", ""))
        if i0 < 0:
            reasons["signal_out_of_range"] += 1
            continue
        sig_gap = (dt.date.fromisoformat(ds[i0]) - dt.date.fromisoformat(e["date"])).days
        if sig_gap > 20:                       # 公告日前超过 20 自然日无K线：疑似长期停牌/退市，剔除
            reasons["signal_out_of_range"] += 1
            continue
        rec = dict(e)
        # ① 位置
        rec["pos"] = None
        if i0 >= 249 and i0 >= 59:
            lo = min(bars["low"][i0 - 249:i0 + 1])
            hi = max(bars["high"][i0 - 249:i0 + 1])
            ma60 = st.mean(bars["close"][i0 - 59:i0 + 1])
            c0 = bars["close"][i0]
            rec["pos"] = {
                "rise_from_low250": _pct((c0 / lo - 1) * 100) if lo > 0 else None,
                "pos250": _pct((c0 - lo) / (hi - lo), 3) if hi > lo else None,
                "dev_ma60": _pct((c0 / ma60 - 1) * 100),
                "is_bottom": bool((hi > lo and (c0 - lo) / (hi - lo) <= POS_BOTTOM)
                                  and c0 <= ma60),
            }
        # 市场状态（公告日的上证 vs MA20）
        jr = at_or_before(idx["dates"], e.get("date", ""))
        rec["regime"] = None
        if jr >= 19:
            rec["regime"] = "bull" if idx["close"][jr] > st.mean(idx["close"][jr - 19:jr + 1]) else "bear"
        # ② 前瞻
        ei = i0 + 1
        if ei >= len(ds):
            rec["entry_missing"] = True
            used.append(rec)
            continue
        rec["entry_missing"] = False
        d0 = ds[ei]
        px0 = bars["open"][ei] or bars["close"][ei]
        j0 = at_or_before(idx["dates"], d0)
        for n in HORIZONS:
            k = "T%d" % n
            xi = ei + n - 1
            if xi >= len(ds):
                rec[k] = None                  # 未成熟，绝不写 0
                continue
            d1 = ds[xi]
            px1 = bars["close"][xi]
            if not px0 or not px1:
                rec[k] = None
                continue
            gross = (px1 / px0 - 1.0) * 100.0
            net = gross - COST_PCT
            j1 = at_or_before(idx["dates"], d1)
            ex = ir = imdd = None
            if j0 >= 0 and j1 > j0:
                ir = (idx["close"][j1] / idx["close"][j0] - 1.0) * 100.0
                ex = net - ir
                imdd = mdd_of(idx["close"][j0:j1 + 1])
            rec[k] = {
                "entry": d0, "exit": d1,
                "gross": round(gross, 2), "net": round(net, 2),
                "index_ret": _pct(ir, 2) if ir is not None else None,
                "excess": _pct(ex, 2) if ex is not None else None,
                "mdd": mdd_of(bars["close"][ei:xi + 1]),
                "idx_mdd": imdd,
            }
        used.append(rec)

    overall = {"T%d" % n: stats_of(used, n) for n in HORIZONS}
    maturity = {"T%d" % n: {
        "mature": sum(1 for e in used if e.get("T%d" % n)),
        "immature_or_missing": sum(1 for e in used if not e.get("T%d" % n)),
    } for n in HORIZONS}

    bottom_rows = [e for e in used if e.get("pos")]
    bot = [e for e in bottom_rows if e["pos"]["is_bottom"]]
    notbot = [e for e in bottom_rows if not e["pos"]["is_bottom"]]

    def median_split(vals, field):
        good = [e for e in used if e.get(field) is not None]
        if len(good) < 4:
            return None
        med = st.median([e[field] for e in good])
        return med, [e for e in good if e[field] >= med], [e for e in good if e[field] < med]

    amt = median_split(used, "amount")
    ratio = median_split(used, "ratio")
    groups = {
        "bottom": {
            "definition": "pos250 ≤ 0.30 且 公告日收盘 ≤ MA60（K线≥250根）",
            "valid": len(bottom_rows), "bottom_cnt": len(bot),
            "bottom_pct": round(100.0 * len(bot) / len(bottom_rows), 1) if bottom_rows else None,
            "bottom_missing": len(used) - len(bottom_rows),
            "rise_from_low250_median": _pct(st.median([e["pos"]["rise_from_low250"] for e in bottom_rows
                                                       if e["pos"]["rise_from_low250"] is not None])) if bottom_rows else None,
            "dev_ma60_median": _pct(st.median([e["pos"]["dev_ma60"] for e in bottom_rows])) if bottom_rows else None,
            "pos250_median": _pct(st.median([e["pos"]["pos250"] for e in bottom_rows
                                            if e["pos"]["pos250"] is not None]), 3) if bottom_rows else None,
            "yes_T20": stats_of(bot, 20), "no_T20": stats_of(notbot, 20),
        },
        "amount": {
            "note": "按增持金额中位数二分（亿元）",
            "threshold": amt[0] if amt else None,
            "large_T20": stats_of(amt[1], 20) if amt else {"n": 0, "note": "[MISSING]"},
            "small_T20": stats_of(amt[2], 20) if amt else {"n": 0, "note": "[MISSING]"},
        },
        "ratio": {
            "note": "⚠ 源字段 ratio=HOLD_RATIO「变动后持股比例」，不是本次增持比例；本次增持比例 [MISSING]",
            "threshold": ratio[0] if ratio else None,
            "high_T20": stats_of(ratio[1], 20) if ratio else {"n": 0, "note": "[MISSING]"},
            "low_T20": stats_of(ratio[2], 20) if ratio else {"n": 0, "note": "[MISSING]"},
            "increase_pct_field": "[MISSING] 上游无期初持股/变动比例字段，禁止用 ratio 冒充",
        },
        "regime": {
            "note": "公告日上证收盘 vs MA20：bull=上方 / bear=下方（raw_data/index_history.json）",
            "bull_T20": stats_of([e for e in used if e.get("regime") == "bull"], 20),
            "bear_T20": stats_of([e for e in used if e.get("regime") == "bear"], 20),
        },
        "holder_type": {},
    }
    for t in sorted({e.get("holder_type") for e in used if e.get("holder_type")}):
        groups["holder_type"][t] = stats_of([e for e in used if e.get("holder_type") == t], 20)

    buckets_def = [(0.0, 0.10, "≤10%"), (0.10, 0.25, "10~25%"), (0.25, 0.50, "25~50%"), (0.50, 1.01, ">50%")]
    buckets = []
    for lo, hi, label in buckets_def:
        rows = [e for e in bottom_rows if e["pos"].get("pos250") is not None and lo <= e["pos"]["pos250"] < hi]
        buckets.append({"label": label, "n": len(rows), "T20": stats_of(rows, 20)})

    js = DATA / "SHAREHOLDER_CHANGE.js"
    meta = {}
    if js.exists():
        txt = js.read_text(encoding="utf-8")
        try:
            meta = json.loads(txt[txt.find("{"):txt.rfind("}") + 1])
        except Exception:
            meta = {}

    out = {
        "version": 1,
        "update_time": bj_now().strftime("%Y-%m-%d %H:%M:%S"),
        "task": "A·增持榜回测（股东增持是否在底部、随后是否回暖拉升）",
        "board_update_time": meta.get("update_time"),
        "sample": {
            "source": source,
            "window_days": args.window,
            "announcements": len(used),
            "unique_codes": len({e.get("code") for e in used}),
            "excluded": reasons,
            "maturity": maturity,
            "errors": errors,
        },
        "method": {
            "signal": "公告日（NOTICE_DATE，未来时戳截断）；公告日≠增持执行日，公告滞后",
            "entry_exit": "公告后首个交易日开盘买入，持有 T+N 交易日收盘卖出（N=5/10/20）",
            "cost": "双边 0.30%（15bps×2），胜率按净收益判定；同时给毛收益",
            "bottom": "pos250≤0.30 且 收盘≤MA60；250日高低点/MA60 用公告日前定稿日K",
            "benchmark": "上证指数 raw_data/index_history.json 同窗口，超额=净收益−指数收益",
            "missing_policy": "未成熟/缺K线/缺指数对齐 → null，绝不写 0",
        },
        "bottom": groups["bottom"],
        "price_position_buckets": buckets,
        "overall": overall,
        "groups": groups,
        "sample_preview": [
            {"date": e.get("date"), "code": e.get("code"), "name": e.get("name"),
             "amount": e.get("amount"), "bottom": (e.get("pos") or {}).get("is_bottom"),
             "T5": (e.get("T5") or {}).get("net"), "T20": (e.get("T20") or {}).get("net")}
            for e in used[:SAMPLE_PREVIEW]
        ],
        "boundary": ("观测统计，非预测。公告日滞后于增持执行期；近120日样本市场环境单一；"
                     "ratio 为变动后持股比例非增持比例；同一股票多公告相关；小样本组已标注。"
                     "不进 Top3 / 终选，不构成投资建议。"),
    }
    rawp = RAW / "shareholder_increase_backtest.json"
    jsp = DATA / "SHAREHOLDER_INCREASE_BACKTEST.js"
    if not args.dry:
        RAW.mkdir(exist_ok=True)
        DATA.mkdir(exist_ok=True)
        rawp.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        jsp.write_text("window.SHAREHOLDER_INCREASE_BACKTEST = "
                       + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n",
                       encoding="utf-8")
        print("[sh-inc-bt] 写出 %s / %s" % (rawp.name, jsp.name))
    print("[sh-inc-bt] 有效 %d 条 / 唯一股票 %d；底部 %d 条" %
          (len(used), out["sample"]["unique_codes"], groups["bottom"]["bottom_cnt"]))
    for n in HORIZONS:
        s = overall["T%d" % n]
        print("[sh-inc-bt] T+%d  n=%d 胜率=%s%% 均值=%s%% 超额=%s%%" %
              (n, s["n"], s.get("win_rate"), s.get("avg_net"), s.get("avg_excess")))
    return out


if __name__ == "__main__":
    main()
