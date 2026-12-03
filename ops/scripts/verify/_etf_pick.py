# -*- coding: utf-8 -*-
"""ETF 侧落地清单 —— 红利（核心仓）+ 主线（卫星仓）

数据源：新浪 ETF 日线（fund_etf_hist_sina，含成交额），不走东财（当前被限流）
本地缓存：raw_data/div_quality/_etfpx/{code}.csv

指标：
  amt20   近 20 日日均成交额（亿元）—— 流动性，直接决定能不能进得去出得来
  r5/r20/r60/r250  区间涨跌幅
  dd250   距近 250 日高点
  vol_ann 近 250 日年化波动
  mdd1y   近 250 日最大回撤
"""
from __future__ import annotations

import io
import sys
import time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import akshare as ak
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
D = ROOT / "raw_data" / "div_quality"
PXC = D / "_etfpx"
PXC.mkdir(exist_ok=True)

DIV_KW = ["红利", "股息"]
AMT_CAP = 50.0     # 单只 ETF 日均成交额上限（亿元）：超过即判「数据量级异常」，剔除出排序
TECH_KW = ["芯片", "半导体", "科创", "人工智能", "通信", "算力", "消费电子",
           "云计算", "软件", "信创", "5G", "光模块", "机器人", "电子"]


def mkt(code):
    return ("sh" if code[0] == "5" else "sz") + code


def hist(code):
    p = PXC / f"{code}.csv"
    if p.exists():
        try:
            d = pd.read_csv(p)
            if len(d) > 200 and str(d["date"].iloc[-1]) >= "2026-12-01":
                return d
        except Exception:
            pass
    try:
        d = ak.fund_etf_hist_sina(symbol=mkt(code))
    except Exception:
        return None
    if d is None or len(d) < 60:
        return None
    d[["date", "open", "high", "low", "close", "volume", "amount"]].to_csv(
        p, index=False, encoding="utf-8-sig")
    return d


def adjust(cl):
    """份额折算（1拆2/1拆3 等）复权

    新浪 ETF 日线是**未复权**价，拆分当天价格腰斩，会把 250 日收益、距高点、
    回撤全部算错（实测 59 只 ETF 存在 >25% 跳变，如 588170 于 2026-07-06
    3.579→1.192 即 1拆3、515880 于 2026-02-03 3.160→1.084 即 1拆3）。
    ETF 受涨跌停约束，单日真实波动不可能 >25%，故 |log r|>log(1.25) 一律视为
    公司行为并归零，再从末尾向前累加得到复权序列。
    """
    cl = np.asarray(cl, dtype=float)
    if len(cl) < 3:
        return cl
    lr = np.diff(np.log(cl))
    lim = np.log(1.25)
    lr = np.where(np.abs(lr) > lim, 0.0, lr)
    back = np.concatenate([np.cumsum(lr[::-1])[::-1], [0.0]])
    return np.exp(np.log(cl[-1]) - back)


def stat(code, d):
    c = adjust(pd.to_numeric(d["close"], errors="coerce").values)
    a = pd.to_numeric(d["amount"], errors="coerce").values
    n = len(c)
    r = np.diff(c) / c[:-1]
    out = {"code": code, "px": float(c[-1]), "days": n,
           "amt20": float(np.nanmean(a[-20:]) / 1e8),
           "r5": float(c[-1] / c[-6] - 1) if n > 6 else np.nan,
           "r20": float(c[-1] / c[-21] - 1) if n > 21 else np.nan,
           "r60": float(c[-1] / c[-61] - 1) if n > 61 else np.nan,
           "r250": float(c[-1] / c[-251] - 1) if n > 251 else np.nan}
    k = min(250, n - 1)
    hi = float(np.max(c[-k:]))
    out["dd250"] = float(c[-1] / hi - 1)
    out["vol_ann"] = float(np.std(r[-250:], ddof=1) * np.sqrt(250))
    nav = c[-k:] / c[-k]
    pk = np.maximum.accumulate(nav)
    out["mdd1y"] = float(((nav - pk) / pk).min())
    return out


def run(df, kw, title, min_amt=0.3, topn=20, excl=()):
    sub = df[df["基金名称"].str.contains("|".join(kw), na=False)].copy()
    for e in excl:
        sub = sub[~sub["基金名称"].str.contains(e, na=False)]
    sub["基金代码"] = sub["基金代码"].str.zfill(6)
    print(f"\n>>> {title}：候选 {len(sub)} 只，抓行情...")
    rows, t0 = [], time.time()
    for i, (c, nm, typ) in enumerate(zip(sub["基金代码"], sub["基金名称"], sub["基金类型"]), 1):
        d = hist(c)
        if d is None:
            continue
        try:
            s = stat(c, d)
        except Exception:
            continue
        s["name"] = nm
        s["type"] = typ
        rows.append(s)
        if i % 40 == 0:
            print(f"   {i}/{len(sub)}  {time.time()-t0:.0f}s")
    o = pd.DataFrame(rows)
    if o.empty:
        print("   无数据")
        return o
    o = o[o["amt20"] >= min_amt]
    # 🔴 2026-12-02 主人令「这个不能错啊」——数据可信度硬闸门：
    #   单只 ETF 日成交额 > AMT_CAP 一律标「待核」并从排序中剔除。
    #   实测 513310（中韩半导体 QDII）被新浪回报 408 亿/日，量级不可能（A 股最大 ETF 也就几十亿），
    #   但 amount/(close*volume) 仍=1.0000 —— 说明是**整条成交量被放大**，ratio 自洽校验抓不到，
    #   只能靠量级上限兜住。宁可漏掉一只真·巨无霸，也不能把脏数据当「流动性最好」推给主人。
    sus = o[o["amt20"] > AMT_CAP].sort_values("amt20", ascending=False)
    o = o[o["amt20"] <= AMT_CAP].sort_values("amt20", ascending=False)
    if len(sus):
        print(f"\n⚠ 待核（日均成交额 > {AMT_CAP:.0f} 亿，量级不合理，已剔除出排序）：")
        for _, r in sus.iterrows():
            print(f"   {r['code']}  {str(r['name'])[:24]:<26} {r['amt20']:>9.2f} 亿  "
                  f"价{r['px']:.3f}  —— 下单前请自行核对盘口")
    print(f"\n{'='*122}")
    print(f"{title} —— 按近20日日均成交额排序（已筛 {min_amt}~{AMT_CAP:.0f}亿，{len(o)} 只）")
    print(f"{'='*122}")
    print(f"{'代码':<8}{'名称':<26}{'价':>7}{'成交额亿':>9}{'5日%':>7}{'20日%':>7}"
          f"{'60日%':>8}{'250日%':>8}{'距250高%':>9}{'年化波动%':>10}{'1年回撤%':>10}")
    print("-" * 122)
    for _, r in o.head(topn).iterrows():
        nm = str(r["name"])[:24]
        print(f"{r['code']:<8}{nm:<26}{r['px']:>7.3f}{r['amt20']:>9.2f}"
              f"{r['r5']*100:>7.2f}{r['r20']*100:>7.2f}{r['r60']*100:>8.2f}"
              f"{r['r250']*100:>8.1f}{r['dd250']*100:>9.1f}"
              f"{r['vol_ann']*100:>10.1f}{r['mdd1y']*100:>10.1f}")
    return o


def main():
    sp = pd.read_csv(D / "_etf_spot_ths.csv", dtype={"基金代码": str})
    print(f"同花顺 ETF 快照 {len(sp)} 只")
    o1 = run(sp, DIV_KW, "红利 / 股息类 ETF", min_amt=0.3, topn=25,
             excl=("债", "货币", "短融", "国开", "存单"))
    o2 = run(sp, TECH_KW, "科技主线类 ETF（芯片/半导体/科创/AI/通信…）", min_amt=0.5, topn=30,
             excl=("债", "货币", "短融", "国开", "存单"))
    if not o1.empty:
        o1.to_csv(D / "_etf_div.csv", index=False, encoding="utf-8-sig")
    if not o2.empty:
        o2.to_csv(D / "_etf_tech.csv", index=False, encoding="utf-8-sig")
    print("\n已存 _etf_div.csv / _etf_tech.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
