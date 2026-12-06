# -*- coding: utf-8 -*-
"""长线池生成器 —— 「每天该拿哪 5 只」，不是「每天该换成哪 5 只」

标的构成：3 只红利类 ETF（打底、压方差、彼此去同质）+ 2 只个股（股息率 + 低波 双排名）
          2026-12-03 主人令由「2 ETF + 3 股」调整为「3 ETF + 2 股」，
          依据 scripts/verify/_mix_compare.py 同区间等权实测：波动 12.46%→12.19%、夏普 -0.423→-0.336。

调仓规则（由 _rebalance_test.py 实测选定，非拍脑袋）：
  · **不按排名每天换**。每日按排名换 = 一年买卖 297 只次，成本确定性吃掉 3~4pp/年，
    且 5 只集中组合的日换手几乎全是噪声交易。
  · **每 20 个交易日「审核」一次**，只审核「是否还及格」，不重排座次：
      退出条件 ① 年报重筛时已不在质量池（基本面破坏）
               ② 成交额跌破 5000 万（流动性枯竭）
               ③ 池内综合排名跌破前 30%（相对优势消失）
               ④ 相对买入价跌 ≥20%（硬止损）
               ⑤ 已持有满 250 个交易日（到期复核）
      换入规则 空出几个位补几个，按综合排名取，同一行业最多 1 只。
  · 实测（2023-08 ~ 2026-09，含 0.13% 双边成本）：
      每20日按排名换 5只：年化 24.08% / 夏普 1.231 / 回撤 -13.45% / 持 38 日 / 年换手 53.4
      本规则     5只(排名<30%)：年化 20.87% / 夏普 1.089 / 回撤 -17.09% / 持 195 日 / 年换手 11.7
      两者日收益差 t = -0.35（统计上无差别），故取换手低 78%、持有长 5 倍的那一侧。

数据来源
  个股：东财分红送配 + 业绩报表（raw_data/div_quality/fhps_*.csv / yjbb_*.csv）
        价格 = 新浪实时快照（dy 用当期价）+ 腾讯前复权日线（vol60，本地缓存增量更新）
  ETF ：新浪 ETF 日线（未复权 → 内置份额折算复权；成交额 >50 亿标「待核」剔除）
输出
  data/LONGLINE_POOL.js     前端注入（window.LONGLINE_POOL）
  raw_data/longline/state.json  持仓状态（跨日持久化）
"""
from __future__ import annotations

import io
import json
import sys
import time
from datetime import datetime
from pathlib import Path

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "raw_data" / "div_quality"
QD = ROOT / "raw_data" / "longline"
QD.mkdir(parents=True, exist_ok=True)
PXDIR = D / "_px"
ETFDIR = D / "_etfpx"
PXDIR.mkdir(exist_ok=True)
ETFDIR.mkdir(exist_ok=True)
OUTJS = ROOT / "data" / "LONGLINE_POOL.js"
STATE = QD / "state.json"

DY_MIN, COVER, PAYOUT_MAX, STREAK_MIN = 0.03, 1.5, 1.0, 3
MIN_PX, MIN_AMT = 3.0, 5e7
VOL_WIN, RCAP = 60, 0.21
REVIEW_GAP = 20            # 每 20 个交易日审核一次
EXIT_PCT = 0.30            # 池内综合排名跌破前 30% → 退出
STOP_LOSS = 0.20           # 相对买入价
MAX_HOLD_TD = 250          # 到期复核
AMT_CAP = 50e8             # ETF 单日成交额上限（超过标记待核，剔除）

N_STOCK, N_ETF = 2, 3

# 🔴 2026-12-03 主人令「是不是 ETF 更好？那就 3 只 ETF + 2 只股票」——
#   实测（scripts/verify/_mix_compare.py，2025-08~2026-12 共 324 个交易日，等权）：
#     2ETF+3股 波动 12.46% / 夏普 -0.423
#     3ETF+2股 波动 12.19% / 夏普 -0.336   ← 采纳
#    4ETF+1股 波动 11.69% / 夏普 -0.350
#     纯 5 股  波动 13.89% / 夏普 -0.543
#   ETF 的优势在「压方差」，不在「多赚」；个股只数从 3 降到 2，单票踩雷敞口从 20% 降到 20%->10%。
#   注意：A 股红利 ETF 之间高度同质（512890 与 563020 近 60 日相关 0.969），
#   所以第三只**不能**再按「成交额+低波」直接排序取，否则挑到的是同一个篮子。
#   加去同质约束：与已选 ETF 的 60 日收益相关 > CORR_MAX 则跳过。
CORR_MAX = 0.93

ETF_WATCH = {
    "512890": "华泰柏瑞中证红利低波动ETF",
    "510880": "华泰柏瑞上证红利ETF",
    "515180": "易方达中证红利ETF",
    "563020": "易方达中证红利低波动ETF",
    "515450": "南方标普A股大盘红利低波50ETF",
    "515080": "招商中证红利ETF",
    "515300": "嘉实沪深300红利低波动ETF",
}


# ---------------------------------------------------------------- 数据读取
def read_div(rd):
    p = D / f"fhps_{rd}.csv"
    if not p.exists():
        return None
    f = pd.read_csv(p, dtype={"代码": str})
    f["代码"] = f["代码"].astype(str).str.zfill(6)
    f = f[f["方案进度"].astype(str).str.contains("实施", na=False)].copy()
    f["dps"] = pd.to_numeric(f["现金分红-现金分红比例"], errors="coerce") / 10.0
    f["eps_div"] = pd.to_numeric(f["每股收益"], errors="coerce")
    f = f.drop_duplicates("代码").set_index("代码")
    return f[["dps", "eps_div", "名称"]]


def latest_reports():
    """返回 (最新年报 rd, 其后中期 rd 或 None)。当前 = 20251231 + 20260630"""
    yrs = sorted(int(p.stem.split("_")[1][:4]) for p in D.glob("fhps_*1231.csv"))
    if not yrs:
        raise SystemExit("缺少年报分红数据 fhps_*1231.csv")
    y = yrs[-1]
    mid = D / f"fhps_{y}0630.csv"
    return f"{y}1231", (f"{y}0630" if mid.exists() else None)


def mkt(code: str) -> str:
    # 2026-12-06 修复：原实现只判 code[0]=="6"，把 512890/515180/563020/515450/515080/515300
    # 这些上交所 ETF 全拼成 sz（如 sz512890），新浪 fund_etf_hist_sina 返回空表或异形表，
    # 取列时抛 KeyError('close') —— 该异常被外层 try 吞掉后 d 已非 None，于是继续用坏数据，
    # 整个 ETF 阶段必挂。5=上交所基金/ETF，6=上交所股票，9=上交所B股；其余走深交所。
    return ("sh" if code[0] in "569" else "sz") + code


def fetch_spot():
    """新浪全市场快照（一次请求覆盖全部，含价/成交额）"""
    import akshare as ak
    for i in range(3):
        try:
            sp = ak.stock_zh_a_spot()
            sp["code"] = sp["代码"].astype(str).str.extract(r"(\d{6})")[0]
            sp["mk"] = sp["代码"].astype(str).str.extract(r"^([a-z]+)")[0]
            sp = sp[sp["mk"].isin(["sh", "sz"])].dropna(subset=["code"])
            sp["px"] = pd.to_numeric(sp["最新价"], errors="coerce")
            sp["amt"] = pd.to_numeric(sp["成交额"], errors="coerce")
            sp = sp.drop_duplicates("code").set_index("code")
            if len(sp) > 3000:
                return sp[["px", "amt"]]
        except Exception as e:
            print(f"  [spot] 第{i+1}次失败 {type(e).__name__}: {str(e)[:80]}")
            time.sleep(3 + 3 * i)
    raise SystemExit("实时行情获取失败")


def fetch_px(code: str, force=False):
    """腾讯前复权日线，本地增量缓存"""
    import akshare as ak
    p = PXDIR / f"{code}.csv"
    if p.exists() and not force:
        try:
            d = pd.read_csv(p)
            if len(d) > 80:
                return d
        except Exception:
            pass
    for attempt in range(2):
        try:
            d = ak.stock_zh_a_hist_tx(symbol=mkt(code), start_date="20250801",
                                      end_date=datetime.now().strftime("%Y%m%d"),
                                      adjust="qfq")
            if d is None or len(d) < 60:
                return None
            d = d[["date", "close", "amount"]].copy()
            d.to_csv(p, index=False, encoding="utf-8-sig")
            return d
        except Exception:
            time.sleep(0.5 + attempt)
    return None


def stat_of(d):
    cl = pd.to_numeric(d["close"], errors="coerce").dropna().values.astype(float)
    if len(cl) < 80:
        return None
    r = np.clip(np.diff(cl) / cl[:-1], -RCAP, RCAP)
    return {
        "vol60": float(np.std(r[-VOL_WIN:], ddof=1)),
        "p20": float(cl[-1] / cl[-21] - 1) if len(cl) > 21 else np.nan,
        "p60": float(cl[-1] / cl[-61] - 1) if len(cl) > 61 else np.nan,
        "dd250": float(cl[-1] / np.max(cl[-250:]) - 1),
        "last_date": str(d["date"].iloc[-1])[:10],
        "n": len(cl),
    }


def adjust_etf(cl):
    """ETF 份额折算复权：|log r| > log(1.25) 视为折算，剔除后从末值向前累加"""
    cl = np.asarray(cl, dtype=float)
    lr = np.diff(np.log(cl))
    lr = np.where(np.abs(lr) > np.log(1.25), 0.0, lr)
    back = np.concatenate([np.cumsum(lr[::-1])[::-1], [0.0]])
    return np.exp(np.log(cl[-1]) - back)


def etf_stat(code):
    import akshare as ak
    p = ETFDIR / f"{code}.csv"
    d = None
    if p.exists():
        try:
            d = pd.read_csv(p)
        except Exception:
            d = None
    if d is None or len(d) < 120 or str(d["date"].iloc[-1])[:10] < datetime.now().strftime("%Y-%m-01"):
        try:
            d = ak.fund_etf_hist_sina(symbol=mkt(code))
            d = d[["date", "close", "volume", "amount"]].copy()
            d.to_csv(p, index=False, encoding="utf-8-sig")
        except Exception as e:
            print(f"  [etf {code}] 抓取失败 {type(e).__name__}")
            if d is None:
                return None
    cl = adjust_etf(pd.to_numeric(d["close"], errors="coerce").values)
    amt = pd.to_numeric(d["amount"], errors="coerce").values
    if len(cl) < 120 or not np.isfinite(cl[-1]):
        return None
    r = np.clip(np.diff(cl) / cl[:-1], -RCAP, RCAP)
    nav = cl / cl[0]
    pk = np.maximum.accumulate(cl[-250:])
    return {
        "name": ETF_WATCH.get(code, code),
        "px": float(cl[-1]),
        "amt20": float(np.nanmean(amt[-20:])),
        "vol": float(np.std(r[-250:], ddof=1) * np.sqrt(250)),
        "r60": float(cl[-1] / cl[-61] - 1),
        "r250": float(cl[-1] / cl[-251] - 1) if len(cl) > 251 else np.nan,
        "dd250": float(cl[-1] / pk[-1] - 1),
        "mdd1y": float(np.min(cl[-250:] / np.maximum.accumulate(cl[-250:]) - 1)),
        "last_date": str(d["date"].iloc[-1])[:10],
        "rets60": r[-60:],          # 近 60 日收益，仅用于 ETF 之间「去同质」相关性判断
    }


# ---------------------------------------------------------------- 质量池
def build_pool():
    rd, mid_rd = latest_reports()
    print(f"年报口径 {rd}，中期 {mid_rd or '无'}")
    a = read_div(rd)
    b = read_div(mid_rd) if mid_rd else None
    ttm = a[["dps", "eps_div", "名称"]].copy()
    ttm["dps_mid"] = b["dps"].reindex(ttm.index).fillna(0) if b is not None else 0.0
    ttm["dps_ttm"] = ttm["dps"].fillna(0) + ttm["dps_mid"]

    y = pd.read_csv(D / f"yjbb_{rd}.csv", dtype={"股票代码": str})
    y["股票代码"] = y["股票代码"].astype(str).str.zfill(6)
    y["oc"] = pd.to_numeric(y["每股经营现金流量"], errors="coerce")
    y["ind"] = y["所处行业"].astype(str)
    y = y.drop_duplicates("股票代码").set_index("股票代码")

    y0 = int(rd[:4])
    years = {}
    for yy in range(y0 - 8, y0 + 1):
        p = D / f"fhps_{yy}1231.csv"
        if not p.exists():
            continue
        f = pd.read_csv(p, dtype={"代码": str})
        f["代码"] = f["代码"].astype(str).str.zfill(6)
        f = f[f["方案进度"].astype(str).str.contains("实施", na=False)]
        f["dps"] = pd.to_numeric(f["现金分红-现金分红比例"], errors="coerce") / 10.0
        for c in f.loc[f["dps"].fillna(0) > 0, "代码"]:
            years.setdefault(c, set()).add(yy)
    streak = {}
    for c, s in years.items():
        n = 0
        while (y0 - n) in s:
            n += 1
        streak[c] = n

    sp = fetch_spot()
    m = ttm.join(y[["oc", "ind"]], how="left").join(sp[["px", "amt"]], how="left")
    m["streak"] = [streak.get(c, 0) for c in m.index]
    m["dy"] = np.where(m["px"] > 0, m["dps_ttm"] / m["px"], np.nan)
    payout = m["dps_ttm"] / m["eps_div"].where(m["eps_div"] > 0)

    base = m[(m["px"] >= MIN_PX) & (m["amt"] >= MIN_AMT) & m["dy"].notna()]
    s1 = base[base["dy"] >= DY_MIN]
    s2 = s1[s1["oc"].notna() & (s1["oc"] > COVER * s1["dps_ttm"])]
    s3 = s2[s2["eps_div"] > 0]
    s4 = s3[s3["dps_ttm"] <= PAYOUT_MAX * s3["eps_div"]]
    s5 = s4[s4["streak"] >= STREAK_MIN].copy()
    s5["payout"] = payout.reindex(s5.index)
    s5["cover"] = s5["oc"] / s5["dps_ttm"]
    print(f"质量池 {len(s5)} 只（漏斗 {len(m)}→{len(base)}→{len(s1)}→{len(s2)}"
          f"→{len(s3)}→{len(s4)}→{len(s5)}）")
    return s5, sp


def enrich(pool, holdings_codes):
    """为池内个股补 vol60；持仓与新候选强制刷新行情"""
    need_fresh = set(holdings_codes)
    # 先按 dy 取前 40 作为候选刷新
    top = list(pool.sort_values("dy", ascending=False).head(40).index)
    need_fresh |= set(top)
    stat, fail = {}, []
    t0 = time.time()
    for k, c in enumerate(pool.index, 1):
        d = fetch_px(c, force=(c in need_fresh))
        if d is None:
            fail.append(c)
            continue
        s = stat_of(d)
        if s is None:
            fail.append(c)
            continue
        stat[c] = s
        if k % 60 == 0:
            print(f"  行情 {k}/{len(pool)}  {time.time()-t0:.0f}s")
    print(f"  行情完成 {len(stat)} 只，失败 {len(fail)} 只")
    st = pd.DataFrame(stat).T                      # 行 = 代码，列 = 字段
    st = st[pd.to_numeric(st["vol60"], errors="coerce").notna()]
    pool = pool.join(st[["vol60", "p20", "p60", "dd250", "last_date", "n"]], how="inner")
    pool["vol60"] = pd.to_numeric(pool["vol60"], errors="coerce")
    return pool


def score_pool(pool):
    """综合分 = 0.5 × 股息率排名 + 0.5 × 低波排名（均 pct）"""
    p = pool[(pool["vol60"] > 0)].copy()
    p["s_dy"] = p["dy"].rank(pct=True)
    p["s_vol"] = (-p["vol60"]).rank(pct=True)
    p["score"] = 0.5 * p["s_dy"] + 0.5 * p["s_vol"]
    p["pct"] = p["score"].rank(pct=True)
    return p.sort_values("score", ascending=False)


# ---------------------------------------------------------------- 状态机
def load_state():
    if STATE.exists():
        try:
            return json.load(open(STATE, encoding="utf-8"))
        except Exception:
            pass
    return {"holdings": [], "last_review": None, "history": []}


def td_between(cal_dates, d0, d1):
    """两个日期之间的交易日数（用 510880 的日线日期作交易日历）"""
    if not d0:
        return 0
    # 建仓当日记 0 个交易日，之后每过一个交易日 +1
    return len([d for d in cal_dates if d0 < d <= d1])


def last_trade_day(fallback: str) -> str:
    """以 ETF 日线缓存的最后交易日为准，避免周末/节假日跑出「未来」的 as_of。

    2026-12-06（周日）实测：原实现 as_of 直接取 datetime.now()，写出 as_of=12-06，
    但行情实际停在 12-04 收盘 —— 等于用运行时间冒充数据日期。
    取 ETFDIR 下各 CSV 末行日期的最大值（max 可容忍个别标的抓取滞后）；
    全部读不到才回退 fallback。
    """
    best = None
    for p in sorted(ETFDIR.glob("*.csv")):
        try:
            with open(p, encoding="utf-8-sig") as f:
                lines = f.read().strip().splitlines()
        except Exception:
            continue
        if len(lines) >= 2:
            d = lines[-1].split(",")[0].strip()
            if len(d) == 10 and d[4] == "-" and d[7] == "-" and (best is None or d > best):
                best = d
    return best or fallback


def main():
    now = datetime.now()
    today = now.strftime("%Y-%m-%d")
    as_of = last_trade_day(today)
    if as_of != today:
        print(f"  注意：今日 {today} 无新行情（非交易日或数据未出），数据日取 {as_of}")
    today = as_of
    print(f"=== 长线池生成 {now:%Y-%m-%d %H:%M}（数据日 {today}）===")

    pool, spot = build_pool()
    state = load_state()
    held = [h["code"] for h in state.get("holdings", []) if h.get("type") == "stock"]
    pool = enrich(pool, held)
    pool = score_pool(pool)
    print(f"可打分 {len(pool)} 只；分数区间 {pool['score'].min():.3f}~{pool['score'].max():.3f}")

    # 交易日历（用上证红利 ETF 的日期序列）
    cal = []
    try:
        d510 = pd.read_csv(ETFDIR / "510880.csv")
        cal = [str(x)[:10] for x in d510["date"]]
    except Exception:
        cal = sorted({str(x)[:10] for x in pool["last_date"].dropna()})
    if today not in cal:
        cal = cal + [today]
    cal = sorted(set(cal))

    # ---- ETF 端 ----
    etfs = []
    for c in ETF_WATCH:
        s = etf_stat(c)
        if s is None:
            continue
        s["code"] = c
        s["pending"] = s["amt20"] > AMT_CAP or s["amt20"] < 0.3e8
        etfs.append(s)
    ok = [e for e in etfs if not e["pending"]]
    if len(ok) < N_ETF:
        raise SystemExit(f"可用 ETF 不足 {N_ETF} 只（{len(ok)}）")
    df_e = pd.DataFrame(ok).set_index("code")
    df_e["s_amt"] = df_e["amt20"].rank(pct=True)
    df_e["s_vol"] = (-df_e["vol"]).rank(pct=True)
    df_e["score"] = 0.5 * df_e["s_amt"] + 0.5 * df_e["s_vol"]
    df_e = df_e.sort_values("score", ascending=False)
    print("\nETF 候选（成交额 0.3~50 亿区间，按 流动性+低波 排序）:")
    for c, r in df_e.iterrows():
        print(f"  {c} {r['name'][:20]:<22} 价{r['px']:>6.3f} 20日均额{r['amt20']/1e8:>6.2f}亿 "
              f"年化波动{r['vol']*100:>5.1f}% 1年回撤{r['mdd1y']*100:>6.1f}%")

    # 去同质挑选：按分数从高到低，跳过与已选高度相关的（同一篮子不重复买）
    def _corr(a, b):
        n = min(len(a), len(b))
        if n < 20:
            return 0.0
        x, y = np.asarray(a[-n:], float), np.asarray(b[-n:], float)
        if np.std(x) == 0 or np.std(y) == 0:
            return 0.0
        return float(np.corrcoef(x, y)[0, 1])

    picked_etf = []
    for c in df_e.index:
        if len(picked_etf) >= N_ETF:
            break
        dup = [x for x in picked_etf if _corr(df_e.loc[c, "rets60"], df_e.loc[x, "rets60"]) > CORR_MAX]
        if dup:
            print(f"  [去同质] {c} 与 {','.join(dup)} 近60日相关 >{CORR_MAX}，跳过（同一个篮子）")
            continue
        picked_etf.append(c)
    if len(picked_etf) < N_ETF:
        for c in df_e.index:
            if len(picked_etf) >= N_ETF:
                break
            if c not in picked_etf:
                print(f"  ⚠ [去同质] 低相关标的不足，回退补入 {c}（分散效果打折）")
                picked_etf.append(c)
    print(f"\n最终 ETF 组合：{picked_etf}")

    # ---- 个股端：先判退出 ----
    holdings = state.get("holdings", [])
    print(f"\n现有持仓 {len(holdings)} 条")
    exits, keep = [], []
    for h in holdings:
        c = h["code"]
        if h.get("type") == "etf":
            keep.append(h)      # ETF 按季度评估，见下
            continue
        reasons = []
        if c not in pool.index:
            reasons.append("已不在质量池（基本面不再满足门槛）")
        else:
            r = pool.loc[c]
            amt = float(spot["amt"].get(c, np.nan)) if c in spot.index else np.nan
            if not (np.isfinite(amt) and amt >= MIN_AMT):
                reasons.append(f"成交额跌破 5000 万（{amt/1e8:.2f} 亿）")
            pct = float(r["pct"])
            if pct < EXIT_PCT:
                reasons.append(f"综合排名掉至池内 {pct*100:.0f}% 分位（门槛 {EXIT_PCT*100:.0f}%）")
            px = float(r["px"])
            cost = float(h.get("cost", 0) or 0)
            if cost > 0 and px / cost - 1.0 <= -STOP_LOSS:
                reasons.append(f"相对成本 {cost:.2f} 跌 {(px/cost-1)*100:.1f}%（止损线 -{STOP_LOSS*100:.0f}%）")
        held_td = td_between(cal, h.get("entry_date"), today)
        if held_td >= MAX_HOLD_TD:
            reasons.append(f"已持有 {held_td} 个交易日（到期复核）")
        if reasons:
            exits.append({"code": c, "name": h.get("name", ""), "reasons": reasons,
                          "px": float(pool.loc[c, "px"]) if c in pool.index else h.get("cost")})
        else:
            h["hold_td"] = held_td
            h["px"] = float(pool.loc[c, "px"]) if c in pool.index else h.get("px")
            keep.append(h)

    # ---- 分类型 + 超员裁剪 ----
    # 🔴 2026-12-03 修：原实现 new_holdings = keep + added + added_etf，用的是全量 keep，
    #   导致「配置从 3 股 2ETF 改为 2 股 3ETF」时超额持仓只会被补、不会被裁（截断只作用在 etf_keep 局部变量上）。
    #   现在先按 N_STOCK / N_ETF 真正裁到位，再补位。
    stock_keep = [h for h in keep if h.get("type") != "etf"]
    etf_keep = [h for h in keep if h.get("type") == "etf"]

    def _trim(lst, n, key, label):
        if len(lst) <= n:
            return lst, []
        s = sorted(lst, key=key, reverse=True)
        cut = s[n:]
        for h in cut:
            print(f"  [让位] {h['code']} {h.get('name', '')} —— 配置调整（{label}保持 {n} 只）")
        return s[:n], cut

    stock_keep, cut_s = _trim(stock_keep, N_STOCK, lambda h: float(h.get("score") or 0), "个股")
    for h in cut_s:
        exits.append({"code": h["code"], "name": h.get("name", ""),
                      "reasons": [f"配置调整：个股由 3 只降为 {N_STOCK} 只，本只让位"],
                      "px": h.get("px")})

    # ---- 个股补位 ----
    cur = {h["code"] for h in stock_keep}
    inds = {str(pool.loc[h["code"], "ind"]) for h in stock_keep if h["code"] in pool.index}
    need = N_STOCK - len(cur)
    added = []
    if need > 0:
        for c, r in pool.iterrows():
            if len(added) >= need:
                break
            if c in cur:
                continue
            ind = str(r["ind"])
            if ind in inds:            # 同行业不重复
                continue
            added.append({
                "code": c, "name": str(r["名称"]), "type": "stock",
                "entry_date": today, "cost": float(r["px"]),
                "entry_px": float(r["px"]), "ind": ind,
                "hold_td": 0, "px": float(r["px"]),
                "dy": float(r["dy"]), "vol60": float(r["vol60"]),
                "pct": float(r["pct"]), "score": float(r["score"]),
                "streak": int(r["streak"]), "cover": float(r["cover"]),
                "payout": float(r["payout"]) if np.isfinite(r["payout"]) else None,
            })
            inds.add(ind)

    # ---- ETF 端：以本期 picked_etf 为准，在名单内的继承持有，不在的让位 ----
    kp_map = {h["code"]: h for h in etf_keep}
    final_etf, added_etf = [], []
    for c in picked_etf:
        if c in kp_map:
            final_etf.append(kp_map[c])
            continue
        r = df_e.loc[c]
        h = {"code": c, "name": r["name"], "type": "etf",
             "entry_date": today, "cost": float(r["px"]), "entry_px": float(r["px"]),
             "hold_td": 0, "px": float(r["px"]),
             "vol": float(r["vol"]), "amt20": float(r["amt20"]),
             "mdd1y": float(r["mdd1y"])}
        final_etf.append(h)
        added_etf.append(h)
    for h in etf_keep:
        if h["code"] not in picked_etf:
            print(f"  [让位] {h['code']} {h.get('name', '')} —— 不在本期 ETF 组合（去同质/排名）")
            exits.append({"code": h["code"], "name": h.get("name", ""),
                          "reasons": ["配置调整：不在本期 ETF 组合（去同质或流动性排序）"],
                          "px": h.get("px")})

    new_holdings = stock_keep + final_etf + added
    # 按类型与分数排序，保证展示稳定
    new_holdings.sort(key=lambda h: (0 if h["type"] == "etf" else 1, -float(h.get("score") or h.get("amt20") or 0)))

    # ---- 更新 ETF 现价 ----
    for h in new_holdings:
        if h["type"] == "etf" and h["code"] in df_e.index:
            h["px"] = float(df_e.loc[h["code"], "px"])
            h["vol"] = float(df_e.loc[h["code"], "vol"])
            h["amt20"] = float(df_e.loc[h["code"], "amt20"])
            h["mdd1y"] = float(df_e.loc[h["code"], "mdd1y"])

    # ---- 输出条目 ----
    items = []
    for i, h in enumerate(new_holdings, 1):
        is_new = str(h.get("entry_date")) == today or h["code"] in {x["code"] for x in added + added_etf}
        px, cost = float(h.get("px") or 0), float(h.get("cost") or 0)
        pnl = (px / cost - 1) * 100 if cost > 0 else 0.0
        htd = td_between(cal, h.get("entry_date"), today)
        if is_new:
            action, atext = "new", "新建仓"
        else:
            action, atext = "hold", "继续持有"
        items.append({
            "slot": i, "type": h["type"], "code": h["code"], "name": h.get("name", ""),
            "action": action, "action_text": atext,
            "px": round(px, 4), "cost": round(cost, 4), "pnl_pct": round(pnl, 2),
            "hold_td": int(htd), "hold_months": round(htd / 20.0, 1),
            "dy": round(float(h["dy"]) * 100, 2) if h.get("dy") else None,
            # 统一年化口径：股票 vol60 是日波动，×√250；ETF 已是年化
            "vol": (round(float(h["vol60"]) * np.sqrt(250) * 100, 1) if h.get("vol60")
                    else (round(float(h["vol"]) * 100, 1) if h.get("vol") else None)),
            "amt_yi": (round(float(spot.loc[h["code"], "amt"]) / 1e8, 2)
                       if h["code"] in spot.index and np.isfinite(spot.loc[h["code"], "amt"]) else None),
            "ind": h.get("ind"),
            "score_pct": round(float(h["pct"]) * 100, 1) if h.get("pct") else None,
            "streak": h.get("streak"), "cover": round(float(h["cover"]), 2) if h.get("cover") else None,
            "amt20_yi": round(float(h["amt20"]) / 1e8, 2) if h.get("amt20") else None,
            "mdd1y": round(float(h["mdd1y"]) * 100, 1) if h.get("mdd1y") else None,
        })

    # ---- 观察席（下一批候选，不构成买入指令）----
    cur_all = {h["code"] for h in new_holdings}
    watch, w_ind = [], set()
    for c, r in pool.head(80).iterrows():
        if c in cur_all:
            continue
        if str(r["ind"]) in w_ind:          # 观察席也做行业去重，避免一屏 5 家银行
            continue
        watch.append({"code": c, "name": str(r["名称"]), "dy": round(float(r["dy"]) * 100, 2),
                      "vol60": round(float(r["vol60"]) * 100, 2),
                      "pct": round(float(r["pct"]) * 100, 1),
                      "ind": str(r["ind"]),
                      "dd250": round(float(r["dd250"]) * 100, 1)})
        w_ind.add(str(r["ind"]))
        if len(watch) >= 8:
            break

    last_review = state.get("last_review")
    # last_review 为空 = 今天首次建仓，距上次审核应为 0 个交易日（而不是 REVIEW_GAP）
    since = td_between(cal, last_review, today) if last_review else 0
    out = {
        "update_time": now.strftime("%Y-%m-%d %H:%M"),
        "as_of": today,
        "pool_size": int(len(pool)),
        "review_gap": REVIEW_GAP,
        "next_review_in": max(0, REVIEW_GAP - since),
        "last_review": last_review or today,
        "items": items,
        "watch": watch,
        "exits": [{"code": e["code"], "name": e["name"], "reasons": e["reasons"],
                   "px": round(float(e["px"]), 3) if e.get("px") else None} for e in exits],
        "rule": {
            "组成": f"{N_ETF} 只红利 ETF + {N_STOCK} 只个股",
            "换人": f"每 {REVIEW_GAP} 个交易日审核一次，只在「出池/流动性枯竭/排名跌破{int(EXIT_PCT*100)}%/止损-{int(STOP_LOSS*100)}%/满{MAX_HOLD_TD}日」时换",
            "不换": "排名每天变化不触发换仓；名单稳定优先于择优",
            "税": "持股满 1 年股息红利税 0%，1 月~1 年 10%，<1 月 20%",
        },
    }
    OUTJS.parent.mkdir(exist_ok=True)
    OUTJS.write_text("window.LONGLINE_POOL = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n",
                     encoding="utf-8")
    print(f"\n已写 {OUTJS}")
    print(f"  池 {len(pool)} 只｜持仓 {len(items)} 条（新建 {len(added)+len(added_etf)}）｜"
          f"退出 {len(exits)} 条｜下次审核还需 {out['next_review_in']} 个交易日")

    # 更新状态（只有审核日才推进 last_review）
    state["holdings"] = new_holdings
    if since >= REVIEW_GAP:
        state["last_review"] = today
    # 2026-12-06 修：原实现无条件 append，同日重跑（手动补跑、失败重试）会在
    # history 里留下同一交易日的多条记录，污染后续统计。改为同日覆盖。
    hist = state.setdefault("history", [])
    rec = {
        "date": today, "n_hold": len(items), "n_new": len(added) + len(added_etf),
        "n_exit": len(exits),
    }
    if hist and hist[-1].get("date") == today:
        hist[-1] = rec
    else:
        hist.append(rec)
    state["history"] = hist[-120:]
    json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  状态已存 {STATE}")

    print("\n=== 今日长线池 ===")
    for it in items:
        tag = "ETF" if it["type"] == "etf" else "股票"
        dy = f"{it['dy']:.2f}%" if it["dy"] else "—"
        print(f"  {it['slot']}. [{tag}] {it['code']} {it['name'][:16]:<18} "
              f"{it['action_text']:<5} 价{it['px']:>8.3f} 股息率{dy:>7} "
              f"持有{it['hold_td']:>3}日 盈亏{it['pnl_pct']:>+6.2f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
