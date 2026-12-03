# -*- coding: utf-8 -*-
"""2ETF+3股 vs 3ETF+2股 vs 5ETF vs 5股 —— 真实日线等权组合对比

⚠️ 2026-12-03 自我纠错（主人质疑「这真的没错么」）—— 本脚本有两个必须先知道的缺陷：

  【缺陷一·样本选择偏差】组合里的 5 只是「今天」按股息率/低波排出来的，
  然后拿它们去回溯过去 16 个月。而股息率 = 分红/股价，股价跌得多 → 股息率才高，
  所以「今天的名单」天然偏向「最近跌得多的」。等于先挑出输家、再量它们输了多深。
  结论：任何基于本脚本的「X 配比比 Y 配比好 / 红利逆风 / 所有配比都亏」
        都不成立，只能当「个案事后归因」看。策略层面的证据在 _div_backtest.py
        （33 期、无前视、按期调仓）。

  【缺陷二·ETF 分红漏算】新浪 ETF 日线是不含分红的行情价，原版直接把分红当亏损。
  已按基金公告逐年补回（见下方 DIV 表，来源 fundf10.eastmoney.com/fhsp_<code>.html）：
        512890 无分红（仅 2021-10-22 份额 1:2 拆分）
        515450 窗口内 4 次共 0.080 元/份（约 +5.6%）
        515300 窗口内 2 次共 0.0461 元/份（约 +3.3%）
        513530 每月 0.010 元/份，窗口内 16 次共 0.160 元/份
        563020 公告有 5 次但页面未披露金额 → 含 563020 的组合只作参考
  个股走 _px（前复权），分红已含在价格里，无需补。

数据：raw_data/div_quality/_etfpx（新浪 ETF 日线）、_px（个股前复权日线）
区间：所有标的的公共交集（个股缓存起于 2025-08，故区间约 1 年+）
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
D = ROOT / "raw_data" / "div_quality"
PXC = D / "_etfpx"
PXS = D / "_px"

RF = 0.02          # 无风险利率，仅用于夏普
TRADING_DAYS = 250

# ETF 现金分红（除息日, 每份元）。来源：fundf10.eastmoney.com/fhsp_<code>.html，2026-12-03 抓取。
# 只影响 2025-08 以后的窗口；512890 无分红记录。
DIV = {
    "515450": [("2025-12-15", 0.030), ("2026-07-15", 0.010),
               ("2026-09-09", 0.015), ("2026-11-10", 0.025)],
    "515300": [("2025-09-18", 0.0233), ("2025-12-15", 0.0228)],
    "513530": [("2025-08-18", 0.010), ("2025-09-15", 0.010), ("2025-10-20", 0.010),
               ("2025-11-17", 0.010), ("2025-12-15", 0.010), ("2026-01-21", 0.010),
               ("2026-02-26", 0.010), ("2026-03-23", 0.010), ("2026-04-20", 0.010),
               ("2026-05-18", 0.010), ("2026-06-15", 0.010), ("2026-07-20", 0.010),
               ("2026-08-17", 0.010), ("2026-09-14", 0.010), ("2026-10-19", 0.010),
               ("2026-11-16", 0.010)],
}


def load_etf(code):
    p = PXC / f"{code}.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p, parse_dates=["date"])
    cl = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
    # 与 _etf_pick.adjust 同口径：|log r|>log(1.25) 视为份额折算，归零后从末尾回推
    if len(cl) >= 3:
        lr = np.diff(np.log(cl))
        lr = np.where(np.abs(lr) > np.log(1.25), 0.0, lr)
        back = np.concatenate([np.cumsum(lr[::-1])[::-1], [0.0]])
        cl = np.exp(np.log(cl[-1]) - back)
    return pd.Series(cl, index=d["date"], name=code)


def load_stock(code):
    p = PXS / f"{code}.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p, parse_dates=["date"])
    return pd.Series(pd.to_numeric(d["close"], errors="coerce").values.astype(float),
                     index=d["date"], name=code)


def metrics(r):
    r = r.dropna()
    if len(r) < 60:
        return None
    nav = (1 + r).cumprod()
    yrs = len(r) / TRADING_DAYS
    cagr = nav.iloc[-1] ** (1 / yrs) - 1
    vol = r.std(ddof=1) * np.sqrt(TRADING_DAYS)
    pk = nav.cummax()
    mdd = ((nav - pk) / pk).min()
    sharpe = (cagr - RF) / vol if vol > 0 else np.nan
    return dict(cagr=cagr, vol=vol, mdd=mdd, sharpe=sharpe, n=len(r))


def main():
    ETF = {"512890": "红利低波", "515450": "标普红利低波50", "563020": "易方达红利低波",
           "515300": "300红利低波", "510880": "上证红利", "515180": "中证红利",
           "513530": "港股通高股息", "513630": "港股低波红利"}
    STK = {"600015": "华夏银行", "601668": "中国建筑", "600461": "洪城环境",
           "601818": "光大银行", "600023": "浙能电力", "000651": "格力电器"}

    px = {}
    for c in ETF:
        s = load_etf(c)
        if s is not None:
            px[c] = s
    for c in STK:
        s = load_stock(c)
        if s is not None:
            px[c] = s

    df = pd.DataFrame(px).sort_index()
    miss = [c for c in list(ETF) + list(STK) if c not in df.columns]
    if miss:
        print("缺数据：", miss)

    # 组合只用数据完整的标的
    etf_ok = [c for c in ["512890", "515450", "563020", "515300", "510880", "515180",
                          "513530", "513630"] if c in df.columns]
    stk_ok = [c for c in ["600015", "601668", "600461", "601818", "600023", "000651"]
              if c in df.columns]
    use = etf_ok + stk_ok
    df = df[use].dropna()
    print(f"\n公共区间 {df.index[0].date()} ~ {df.index[-1].date()}，{len(df)} 个交易日（约 {len(df)/250:.2f} 年）")
    print(f"可用 ETF {len(etf_ok)} 只 / 个股 {len(stk_ok)} 只\n")

    ret = df.pct_change().dropna()

    # 把 ETF 现金分红加回当天收益（除息日价格已扣掉分红，需补回才是总回报）
    for code, rows in DIV.items():
        if code not in df.columns:
            continue
        pos = {d: i for i, d in enumerate(df.index)}
        for ds, amt in rows:
            dt = pd.Timestamp(ds)
            if dt not in pos or pos[dt] == 0:
                continue
            prev = df[code].iloc[pos[dt] - 1]
            if np.isfinite(prev) and prev > 0:
                ret.loc[dt, code] += amt / prev
    print("已补回 ETF 分红：", {c: round(sum(a for _, a in v), 4) for c, v in DIV.items()})

    defs = [
        ("A 当前 2ETF+3股", ["512890", "515450"], ["600015", "601668", "600461"]),
        ("B 3ETF+2股 第三=563020", ["512890", "515450", "563020"], ["600015", "601668"]),
        ("C 3ETF+2股 第三=515300", ["512890", "515450", "515300"], ["600015", "601668"]),
        ("D 3ETF+2股 第三=513530", ["512890", "515450", "513530"], ["600015", "601668"]),
        ("E 4ETF+1股", ["512890", "515450", "563020", "513530"], ["600015"]),
        ("F 纯 5 只 ETF", ["512890", "515450", "563020", "515300", "513530"], []),
        ("G 纯 5 只个股", [], ["600015", "601668", "600461", "601818", "600023"]),
    ]

    print("=" * 96)
    print(f"{'组合':<22}{'年化%':>9}{'年化波动%':>11}{'最大回撤%':>11}{'夏普':>8}{'卡玛':>8}{'标的数':>7}")
    print("=" * 96)
    rows = []
    for name, es, ss in defs:
        cols = [c for c in es + ss if c in ret.columns]
        if len(cols) != len(es + ss) or not cols:
            print(f"{name:<22} 数据不全，跳过（缺 {[c for c in es+ss if c not in ret.columns]}）")
            continue
        r = ret[cols].mean(axis=1)          # 等权，等价于每日再平衡
        m = metrics(r)
        if m is None:
            continue
        rows.append((name, m, cols))
        calmar = m["cagr"] / abs(m["mdd"]) if m["mdd"] else np.nan
        print(f"{name:<22}{m['cagr']*100:>9.2f}{m['vol']*100:>11.2f}"
              f"{m['mdd']*100:>11.2f}{m['sharpe']:>8.3f}{calmar:>8.2f}{len(cols):>7}")

    # 差异显著性：两个配比的日收益差是否有统计意义（|t|<2 就是噪声，不能说谁更好）
    print("\n" + "=" * 96)
    print("配比差异显著性（日收益差 t 检验；|t|<2 → 差别在噪声里，不能下结论）")
    print("=" * 96)

    def series(es, ss):
        cols = [c for c in es + ss if c in ret.columns]
        return ret[cols].mean(axis=1) if cols else None

    defs_d = {n: series(e, s) for n, e, s in defs}
    pairs = [("C 3ETF+2股 第三=515300", "A 当前 2ETF+3股"),
             ("F 纯 5 只 ETF", "G 纯 5 只个股"),
             ("C 3ETF+2股 第三=515300", "F 纯 5 只 ETF")]
    for x, y in pairs:
        sx, sy = defs_d.get(x), defs_d.get(y)
        if sx is None or sy is None:
            continue
        d = (sx - sy).dropna()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))
        h = len(d) // 2
        c1, c2 = (1 + d.iloc[:h]).prod() - 1, (1 + d.iloc[h:]).prod() - 1
        print(f"{x} − {y}")
        print(f"   日差 {d.mean()*1e4:+.2f} bp  t={t:+.2f}  n={len(d)}"
              f" | 前半累计差 {c1:+.2%} / 后半 {c2:+.2%}")
        print(f"   {'两段同号' if c1 * c2 > 0 else '⚠ 两段符号相反 —— 排序会翻转，稳定性不足'}")

    # 相关性：当前 2+3 与「跨市场」候选
    print("\n" + "=" * 96)
    print("日收益相关性（同涨同跌 = 分散无效）")
    print("=" * 96)
    focus = [c for c in ["512890", "515450", "563020", "513530", "600015", "601668", "600461"]
             if c in ret.columns]
    corr = ret[focus].corr()
    head = "        " + "".join(f"{c:>9}" for c in focus)
    print(head)
    for c in focus:
        print(f"{c:<8}" + "".join(f"{corr.loc[c, x]:>9.3f}" for x in focus))

    # 每个标的单独表现，用来看「个股方差到底多大」
    print("\n" + "=" * 96)
    print("单只标的（不是组合）：这轮里各自的表现")
    print("=" * 96)
    print(f"{'代码':<8}{'名称':<14}{'累计%':>10}{'年化波动%':>11}{'最大回撤%':>11}")
    print("-" * 96)
    for c in use:
        m = metrics(ret[c])
        if m is None:
            continue
        nav = (1 + ret[c]).cumprod().iloc[-1]
        nm = ETF.get(c) or STK.get(c) or ""
        print(f"{c:<8}{nm:<14}{(nav-1)*100:>10.2f}{m['vol']*100:>11.2f}{m['mdd']*100:>11.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
