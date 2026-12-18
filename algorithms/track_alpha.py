# -*- coding: utf-8 -*-
"""长线池 vs 红利指数 · 超额跟踪（可证伪，事前定规则，跑完不许改口径）

主人令（2026-12-03）：「我要的就是超额！」「2-3 个月小资金，只跑一个可证伪的假设，
每周出一张对比表，跑出 t>2 再加钱」→ 本脚本就是那张表的唯一真源。

【唯一假设】（中途不得修改，否则失去证伪意义）
  低换手 + 高股息 + 质量剔除 的 5 只组合，在未来 8~12 周，
  相对「红利指数」取得正的**价格超额**。

【为什么两边都用不复权价格】
  组合与基准都取不含分红的价格涨跌 ⇒ 分红差异被完全剔除，量到的是纯选股超额。
  组合预期股息约 5.5%/年、基准约 4.5%/年，两者接近，剔除后不产生系统性偏差。
  ETF 除息日会出现假跌，脚本会显式标注「疑似除息待核」，绝不静默调整。

【判定档位】（事前写死）
  · 周数 < 8        → 样本不足，不加不减
  · 累计超额>0 且 周度 t>2 → 可加钱
  · 累计超额<0 且 t<-1  → 该停（别摊平）
  · 其余            → 继续观察
  注：8 周内 t>2 的概率本身很低（约 5%），所以另设「周胜率」作一致性参考；
      真正该看的是「超额是否稳定为正」，不是单周谁赢。

数据源（全部新浪，避免东财 push2 限流导致周更失败）
  ETF    : fund_etf_hist_sina('sh512890')
  个股   : stock_zh_a_hist_sina(symbol='sh600015', adjust='') ← 不复权，故意（1.20.46 起新名，旧名 stock_zh_a_daily 已移除）
  基准   : stock_zh_index_daily('sh000015')  上证红利指数（新浪 000922 是死数据，停在 2019）
  T0 价  : 取自 data/LONGLINE_POOL.js 的建仓价（与生成器同一口径，避免二次抓取不一致）
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from math import sqrt
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
STATE_F = BASE / "raw_data" / "alpha_track" / "state.json"
REPORT_F = BASE / "raw_data" / "alpha_track" / "report.md"
OUT_JS = BASE / "data" / "ALPHA_TRACK.js"
POOL_F = BASE / "data" / "LONGLINE_POOL.js"

BENCH_NAME = "上证红利指数(000015)"
BENCH_SYM = "sh000015"
MIN_WEEKS = 8


def _ak():
    import akshare as ak
    return ak


def load_pool() -> dict:
    """读长线池：拿到 T0 标的、T0 建仓价、建仓日。"""
    s = POOL_F.read_text(encoding="utf-8")
    j = json.loads(s[s.index("{"): s.rindex("}") + 1])
    items = [{"code": str(it["code"]), "type": it.get("type", "stock"),
              "name": it.get("name", "")} for it in j["items"]]
    px = {str(it["code"]): float(it.get("cost") or it.get("px") or 0) for it in j["items"]}
    return {"as_of": str(j.get("as_of") or j.get("update_time", ""))[:10], "items": items, "px": px}


def sina_series(code: str, is_etf: bool) -> pd.Series:
    """新浪日线收盘（不复权），返回 index=date(字符串 yyyy-mm-dd) 的 Series。"""
    ak = _ak()
    sym = ("sh" if code[0] in "56" else "sz") + code
    for attempt in range(3):
        try:
            if is_etf:
                d = ak.fund_etf_hist_sina(symbol=sym)
            else:
                # 🔧 2026-12-18 一劳永逸（主人令）：akshare 1.20.46 移除 stock_zh_a_daily
                #   （12-04/12-10/12-12 三轮 [FATAL] 血证），更名 stock_zh_a_hist_sina
                #   同参同回；新名优先、旧名回退，云端/本地双版本兼容。
                _fn = getattr(ak, "stock_zh_a_hist_sina", None) or getattr(ak, "stock_zh_a_daily", None)
                if _fn is None:
                    raise AttributeError("akshare 无 stock_zh_a_hist_sina 也无 stock_zh_a_daily")
                d = _fn(symbol=sym, adjust="")
            d = d[["date", "close"]].copy()
            d["date"] = pd.to_datetime(d["date"]).dt.strftime("%Y-%m-%d")
            return pd.Series(pd.to_numeric(d["close"], errors="coerce").values, index=d["date"]).dropna()
        except Exception as e:                                    # noqa: BLE001
            if attempt == 2:
                raise SystemExit(f"[FATAL] 取 {code} 日线失败：{type(e).__name__}: {e}")
    raise AssertionError


def bench_series() -> pd.Series:
    ak = _ak()
    # 🔧 2026-12-18 一劳永逸：akshare 1.20.44 起移除 stock_zh_index_daily（dispatch 血证：
    #   12-18 09:29 轮个股修复后倒在基准指数上），更名 index_zh_daily_sina 同参同回；
    #   新名优先、旧名回退，云端/本地双版本兼容。
    _fn = getattr(ak, "stock_zh_index_daily", None) or getattr(ak, "index_zh_daily_sina", None)
    if _fn is None:
        raise AttributeError("akshare 无 stock_zh_index_daily 也无 index_zh_daily_sina")
    d = _fn(symbol=BENCH_SYM)
    d = d[["date", "close"]].copy()
    d["date"] = pd.to_datetime(d["date"]).dt.strftime("%Y-%m-%d")
    return pd.Series(pd.to_numeric(d["close"], errors="coerce").values, index=d["date"]).dropna()


def week_last(dates: list[str]) -> list[str]:
    """每个自然周（周一~周日）取最后一个交易日。"""
    s = pd.Series(pd.to_datetime(dates), index=range(len(dates)))
    grp = s.dt.to_period("W-SUN")
    return [s[grp == g].max().strftime("%Y-%m-%d") for g in sorted(grp.unique())]


def max_dd(nav: pd.Series) -> float:
    return float((nav / nav.cummax() - 1).min())


def main() -> int:
    pool = load_pool()
    t0 = pool["as_of"]
    codes = [it["code"] for it in pool["items"]]
    if not t0 or len(codes) < 2:
        raise SystemExit("[FATAL] 长线池缺 as_of 或标的不足")

    # ── 1. 取数 ────────────────────────────────────────────────
    ser: dict[str, pd.Series] = {}
    for it in pool["items"]:
        ser[it["code"]] = sina_series(it["code"], it["type"] == "etf")
    b = bench_series()

    # ── 2. 对齐到 T0 之后（T0 用池子建仓价，避免 ETF 新浪滞后/口径差） ──
    idx = sorted(set.intersection(*[set(s.index) for s in ser.values()]) | {t0})
    idx = [d for d in idx if d >= t0]
    px = pd.DataFrame({c: s.reindex(idx).ffill() for c, s in ser.items()})
    px.loc[t0] = [pool["px"][c] for c in px.columns]          # T0 强制用建仓价
    bpx = b.reindex(idx).ffill()
    if pd.isna(bpx.loc[t0]):
        bpx.loc[t0] = float(b.loc[:t0].iloc[-1])

    # ── 3. 归一化（等权）────────────────────────────────────────
    norm = px / px.loc[t0]
    port = norm.mean(axis=1)                                  # 5 只等权，不调仓
    bnav = bpx / float(bpx.loc[t0])

    # ── 4. 除息假跌体检（ETF 单日跌 >2% 而同日其它 ETF 未同步 ⇒ 疑似除息）──
    flags = []
    etf_cols = [it["code"] for it in pool["items"] if it["type"] == "etf"]
    ret = norm.pct_change()
    for d in ret.index[1:]:
        row = ret.loc[d]
        for c in etf_cols:
            if row.get(c, 0) < -0.02:
                peers = [row.get(x, 0) for x in etf_cols if x != c]
                if peers and np.nanmedian(peers) > -0.01:
                    flags.append(f"{d} {c} 单日 {row[c]*100:.2f}%，同业未同步 → 疑似除息，需人工核对")

    # ── 5. 周度表 ──────────────────────────────────────────────
    wd = week_last([d for d in idx if d <= px.dropna().index[-1]])
    rows = []
    for i, d in enumerate(wd):
        if d not in port.index:
            continue
        rows.append({"date": d,
                     "port": float(port.loc[d] - 1),
                     "bench": float(bnav.loc[d] - 1),
                     "ex": float(port.loc[d] - bnav.loc[d])})
    wk = pd.DataFrame(rows)
    n_weeks = max(len(wk) - 1, 0)                             # 扣掉 T0 当周
    ex_w = wk["ex"].diff().dropna()
    t_stat = float(ex_w.mean() / (ex_w.std(ddof=1) / sqrt(len(ex_w)))) if len(ex_w) >= 3 and ex_w.std(ddof=1) > 0 else float("nan")
    win_rate = float((ex_w > 0).mean()) if len(ex_w) else float("nan")

    cum_port = float(port.iloc[-1] - 1)
    cum_bench = float(bnav.iloc[-1] - 1)
    cum_ex = cum_port - cum_bench
    dd_port, dd_bench = max_dd(port), max_dd(bnav)

    # ── 6. 判定档位（事前写死，此处只是照规则读结论）─────────────
    if n_weeks < MIN_WEEKS:
        verdict, tag = f"样本不足（{n_weeks}/{MIN_WEEKS} 周）· 不加不减，继续观察", "wait"
    elif cum_ex > 0 and t_stat > 2:
        verdict, tag = f"累计超额 {cum_ex*100:+.2f}% 且 t={t_stat:.2f}>2 → 可加钱", "add"
    elif cum_ex < 0 and t_stat < -1:
        verdict, tag = f"累计超额 {cum_ex*100:+.2f}% 且 t={t_stat:.2f}<-1 → 该停（别摊平）", "stop"
    else:
        verdict, tag = f"累计超额 {cum_ex*100:+.2f}%、t={t_stat:.2f} → 继续观察", "wait"

    last_day = str(port.index[-1])

    # ── 7. 落盘：JS（聚合口径，不含个券，可公开引用）+ 人读报告 ──
    payload = {
        "update_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "t0_date": t0,
        "last_date": last_day,
        "weeks": n_weeks,
        "bench": BENCH_NAME,
        "cum_port": round(cum_port, 6),
        "cum_bench": round(cum_bench, 6),
        "cum_excess": round(cum_ex, 6),
        "t_stat": None if not np.isfinite(t_stat) else round(t_stat, 3),
        "win_rate": None if not np.isfinite(win_rate) else round(win_rate, 4),
        "mdd_port": round(dd_port, 6),
        "mdd_bench": round(dd_bench, 6),
        "verdict": verdict,
        "verdict_tag": tag,
        "rule": {
            "假设": "低换手+高股息+质量剔除的 5 只，8~12 周内相对红利指数取得正的价格超额",
            "口径": "两边均为不复权价格，分红差异已剔除",
            "加钱": f"累计超额>0 且 周度 t>2（且周数≥{MIN_WEEKS}）",
            "该停": "累计超额<0 且 t<-1",
            "其余": "继续观察，不加不减",
        },
        "weekly": [{"date": r["date"], "port": round(r["port"], 6), "bench": round(r["bench"], 6),
                    "ex": round(r["ex"], 6)} for r in rows],
        "flags": flags[-8:],
    }
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    OUT_JS.write_text("window.ALPHA_TRACK = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8", newline="\n")

    STATE_F.parent.mkdir(parents=True, exist_ok=True)
    STATE_F.write_text(json.dumps({
        "t0_date": t0, "t0_px": pool["px"], "bench": BENCH_NAME,
        "bench_t0": float(bpx.loc[t0]),
        "last_date": last_day,
        "history": payload["weekly"],
    }, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    # 人读报告
    L = [f"# 超额跟踪 · {BENCH_NAME}", "",
         f"- 起点 T0：{t0}（5 只等权，按建仓价计）",
         f"- 最新：{last_day} ｜ 已完成 {n_weeks} 周（判定需 ≥{MIN_WEEKS} 周）",
         f"- 组合累计 {cum_port*100:+.2f}% ｜ 基准 {cum_bench*100:+.2f}% ｜ 超额 **{cum_ex*100:+.2f}%**",
         f"- 周度超额 t = {t_stat:.2f} ｜ 周胜率 {win_rate*100:.0f}% ｜ 回撤 组合 {dd_port*100:.2f}% / 基准 {dd_bench*100:.2f}%",
         f"- 判定：**{verdict}**", ""]
    if not wk.empty:
        L += ["| 周 | 组合 | 基准 | 超额 |", "|---|---|---|---|"]
        for r in rows:
            L.append(f"| {r['date']} | {r['port']*100:+.2f}% | {r['bench']*100:+.2f}% | {r['ex']*100:+.2f}% |")
    if flags:
        L += ["", "⚠️ 待核："] + [f"- {x}" for x in flags[-5:]]
    REPORT_F.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    print("\n".join(L[:6]))
    try:
        print(f"\n[OK] {OUT_JS.relative_to(BASE)} / {REPORT_F.relative_to(BASE)} 已更新")
    except ValueError:                                  # 被测试桩改到别处时不炸
        print(f"\n[OK] {OUT_JS} / {REPORT_F} 已更新")
    return 0


if __name__ == "__main__":
    sys.exit(main())
