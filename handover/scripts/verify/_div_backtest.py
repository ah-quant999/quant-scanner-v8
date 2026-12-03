# -*- coding: utf-8 -*-
"""股息策略回测 —— 「稳定赚股息」到底能不能成立

核心问题：高股息 + 现金流好，是否比全池更稳（回撤小、夏普高），且不牺牲收益？
更关键：股息质量门（现金流覆盖）到底有没有用，还是纯高股息就够？

六组对照（每期 20 交易日，不重叠，各持 PICK=50 只等权）：
  A 全池等权                      —— 基准
  B 纯高股息 top50（不看质量）      —— 只看股息率排序
  C 质量股息 top50（dy≥3% + 现金流覆盖 1.5x + eps>0）
  D 质量股息全体等权               —— 自制「红利指数」
  E 股息陷阱组（dy≥3% 但 现金流<DPS）—— 反向验证质量门
  F 中证1000                      —— 宽基对照

口径说明（必须写进报告）：
  * 价格用前复权，故组合收益 = 含分红再投资的总回报
  * 股息率用「最新已披露年报 DPS / 当期前复权价」近似排序
    → 前复权价已扣掉历史分红，绝对股息率会偏高 15~20%，但排序基本不变
  * 年报数据在次年 5 月后才可用（避免前视），故 t.month<5 用 y-2 年报
  * 幸存者偏差：缓存只含当前仍在的股票，A 组同受影响，故「组间差」可信，
    「绝对收益」不可信
"""
from __future__ import annotations

import io
import json
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
CACHE = ROOT / "raw_data" / "_verify_cache"
DIV = ROOT / "raw_data" / "div_quality"
STEP, HOLD, WARM = 20, 20, 120
PICK = 50
DY_MIN = 0.03          # 名义股息率门槛（前复权口径下偏高，实际约 2.5%）
COVER = 1.5            # 现金流 / 分红 覆盖倍数
PAYOUT_MAX = 1.0       # 分红率上限：分红不得超过当年每股收益（堵「动用留存收益/借钱分红」）
STREAK_MIN = 3         # 连续分红年数下限


# ---------------- 分红面板 ----------------
def load_div_panel():
    """{year: DataFrame(index=6位代码, columns=[dps, dy_ann, oc, eps, roe, ind])}"""
    panel = {}
    for y in range(2017, 2026):   # 2025 年报已抓（_div_fetch YEARS 含 2025），原先写 2025 会漏用最近一年
        fp = DIV / f"fhps_{y}1231.csv"
        yp = DIV / f"yjbb_{y}1231.csv"
        if not fp.exists():
            continue
        f = pd.read_csv(fp, dtype={"代码": str})
        f["代码"] = f["代码"].astype(str).str.zfill(6)
        f = f[f["方案进度"].astype(str).str.contains("实施", na=False)].copy()
        f["dps"] = pd.to_numeric(f["现金分红-现金分红比例"], errors="coerce") / 10.0
        f["dy_ann"] = pd.to_numeric(f["现金分红-股息率"], errors="coerce")
        f["eps"] = pd.to_numeric(f["每股收益"], errors="coerce")
        cols = ["代码", "dps", "dy_ann", "eps"]
        if yp.exists():
            q = pd.read_csv(yp, dtype={"股票代码": str})
            q["股票代码"] = q["股票代码"].astype(str).str.zfill(6)
            q["oc"] = pd.to_numeric(q["每股经营现金流量"], errors="coerce")
            q["roe"] = pd.to_numeric(q["净资产收益率"], errors="coerce")
            q["ind"] = q["所处行业"]
            f = f.merge(q[["股票代码", "oc", "roe", "ind"]],
                        left_on="代码", right_on="股票代码", how="left")
        else:
            f["oc"] = np.nan
            f["roe"] = np.nan
            f["ind"] = None
        f = f.drop_duplicates("代码").set_index("代码")
        panel[y] = f[["dps", "dy_ann", "eps", "oc", "roe", "ind"]]
    return panel


def cum_years(panel):
    """每只股票在每年之前连续分红（dps>0）的年数，返回 {year: Series}"""
    years = sorted(panel)
    out = {}
    streak = None
    for y in years:
        has = (panel[y]["dps"].fillna(0) > 0)
        streak = has.astype(int) if streak is None else (
            has.astype(int) * (streak.reindex(has.index).fillna(0).astype(int) + 1))
        out[y] = streak
    return out


# ---------------- 价格 ----------------
def load_idx(path, key):
    d = json.load(open(path, encoding="utf-8"))
    kl = d["data"][key]["klines"]
    s = pd.Series({x["d"]: x["c"] for x in kl})
    s.index = pd.to_datetime(s.index)
    return s.sort_index()


def build():
    idx = load_idx(ROOT / "raw_data" / "index_history_multi.json", "000852.SH")
    cal = idx.index
    pos = {d.strftime("%Y-%m-%d"): i for i, d in enumerate(cal)}
    nT = len(cal)
    codes, C, V = [], [], []
    for p in sorted(CACHE.glob("*.json")):
        c = p.stem
        if not (len(c) == 6 and c.isdigit()) or c[0] in ("4", "8"):
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(d, list) or len(d) < 200:
            continue
        cl = np.full(nT, np.nan)
        v = np.full(nT, np.nan)
        for r in d:
            i = pos.get(str(r.get("date"))[:10])
            if i is None:
                continue
            cl[i] = float(r.get("close") or 0) or np.nan
            v[i] = float(r.get("volume") or 0) or np.nan
        if np.sum(~np.isnan(cl)) < 200:
            continue
        codes.append(c); C.append(cl); V.append(v)
    return idx, cal, codes, np.vstack(C), np.vstack(V)


def main():
    panel = load_div_panel()
    streak = cum_years(panel)
    idx, cal, codes, C, V = build()
    nS, nT = C.shape
    print(f"样本 {nS} 只 × {nT} 日  {cal[0].date()} ~ {cal[-1].date()}")
    print(f"分红面板年份: {sorted(panel)}")

    code_pos = {c: i for i, c in enumerate(codes)}
    AMT = V * 100.0 * C
    FWD = np.full((nS, nT), np.nan)
    FWD[:, :nT - HOLD] = C[:, HOLD:] / C[:, :nT - HOLD] - 1.0
    FWD[~np.isfinite(FWD)] = np.nan

    ic = idx.values.astype(float)
    IR = np.full(nT, np.nan)
    IR[:nT - HOLD] = ic[HOLD:] / ic[:nT - HOLD] - 1.0

    # 每期先按年缓存列向量（dps/oc/eps/streak），避免重复 reindex
    def year_vec(y, field):
        v = np.full(nS, np.nan)
        if y not in panel or field not in panel[y].columns:
            return v
        s = panel[y][field]
        for code, i in code_pos.items():
            if code in s.index:
                val = s.loc[code]
                if isinstance(val, pd.Series):
                    val = val.iloc[0]
                try:
                    v[i] = float(val)
                except (TypeError, ValueError):
                    v[i] = np.nan
        return v

    cache_vec = {}
    def vec(y, field):
        k = (y, field)
        if k not in cache_vec:
            cache_vec[k] = year_vec(y, field)
        return cache_vec[k]

    # 连续分红年数（dps>0 的连续年数），用于堵「一次性特别分红」
    div_years = {}
    for yy, dfy in panel.items():
        mask = dfy["dps"].fillna(0) > 0
        for code in dfy.index[mask]:
            div_years.setdefault(code, set()).add(yy)

    def streak_vec(y):
        """截至 y 年（含）的连续分红年数"""
        v = np.zeros(nS)
        for code, i in code_pos.items():
            s = div_years.get(code)
            if not s:
                continue
            n = 0
            while (y - n) in s:
                n += 1
            v[i] = float(n)
        return v

    streak_cache = {}
    def stkv(y):
        if y not in streak_cache:
            streak_cache[y] = streak_vec(y)
        return streak_cache[y]

    rng = np.random.default_rng(7)
    rows = []
    used_years = set()

    for t in range(WARM, nT - HOLD, STEP):
        dt = cal[t]
        # 年报可用年：5 月后可用 y-1 年报，5 月前只能 y-2
        y = dt.year - 1 if dt.month >= 5 else dt.year - 2
        if y not in panel or y < 2017:
            continue
        used_years.add(y)

        dps = vec(y, "dps")
        oc = vec(y, "oc")
        eps = vec(y, "eps")
        stk = stkv(y)

        ok_base = np.isfinite(FWD[:, t]) & np.isfinite(AMT[:, t]) & np.isfinite(C[:, t])
        ok_base &= (AMT[:, t] >= 5e7) & (C[:, t] >= 3.0)

        # 名义股息率 = dps / 前复权价
        with np.errstate(invalid="ignore", divide="ignore"):
            dy_t = np.where(C[:, t] > 0, dps / C[:, t], np.nan)
        dy_t[~np.isfinite(dy_t)] = np.nan
        dy_t[dy_t > 0.5] = np.nan          # 剔除明显异常（>50%）

        ii = np.where(ok_base)[0]
        if len(ii) < 200:
            continue

        def pick_top(cand, n=PICK):
            cand = np.asarray(cand)
            if len(cand) == 0:
                return cand
            order = cand[np.argsort(-dy_t[cand])]
            return order[:n]

        def pick_rand(cand, n=PICK):
            cand = np.asarray(cand)
            if len(cand) <= n:
                return cand
            return rng.choice(cand, n, replace=False)

        # A 全池等权
        sA = pick_rand(ii)

        # 有股息率的子集
        hasdiv = ii[np.isfinite(dy_t[ii]) & (dy_t[ii] > 0)]
        if len(hasdiv) < 100:
            continue

        # B 纯高股息 top50
        sB = pick_top(hasdiv)

        # C 质量股息：dy≥3% + 现金流>1.5*dps + eps>0 + 分红率≤100% + 连续分红≥3年
        q = hasdiv[(dy_t[hasdiv] >= DY_MIN)]
        q = q[np.isfinite(oc[q]) & (oc[q] > COVER * dps[q])]
        q = q[np.isfinite(eps[q]) & (eps[q] > 0)]
        q = q[dps[q] <= PAYOUT_MAX * eps[q]]
        q = q[stk[q] >= STREAK_MIN]
        if len(q) < 30:
            continue
        sC = pick_top(q)

        # D 质量股息全体等权
        sD = q

        # E 股息陷阱：dy≥3% 但 现金流 < dps（含负）
        trap = hasdiv[(dy_t[hasdiv] >= DY_MIN)]
        trap = trap[~(np.isfinite(oc[trap]) & (oc[trap] > COVER * dps[trap]))]
        trap = trap[np.isfinite(oc[trap])]
        sE = pick_top(trap) if len(trap) >= 20 else np.array([], dtype=int)

        rows.append({
            "date": dt, "year": dt.year, "dy_year": y,
            "A": float(np.mean(FWD[sA, t])),
            "B": float(np.mean(FWD[sB, t])),
            "C": float(np.mean(FWD[sC, t])),
            "D": float(np.mean(FWD[sD, t])),
            "E": float(np.mean(FWD[sE, t])) if len(sE) >= 20 else np.nan,
            "F": IR[t],
            "n_pool": len(ii), "n_div": len(hasdiv),
            "n_qual": len(q), "n_trap": len(trap),
            "dy_med_C": float(np.nanmedian(dy_t[sC])) if len(sC) else np.nan,
        })

    df = pd.DataFrame(rows)
    print(f"\n有效期数 {len(df)}  用到年报: {sorted(used_years)}")
    print(f"质量池规模 中位 {df['n_qual'].median():.0f} 只 "
          f"(min {df['n_qual'].min()} / max {df['n_qual'].max()})")
    print(f"陷阱池规模 中位 {df['n_trap'].median():.0f} 只")
    print(f"C 组名义股息率 中位 {df['dy_med_C'].median()*100:.2f}%")

    def metrics(s):
        s = s.dropna().values
        m, sd = s.mean(), s.std(ddof=1)
        sh = m / sd if sd else np.nan
        nav = np.cumprod(1 + s)
        peak = np.maximum.accumulate(nav)
        mdd = float(((nav - peak) / peak).min())
        return m, sd, sh, (s > 0).mean(), mdd, s.min()

    norm = {"A": "A 全池等权", "B": "B 纯高股息top50", "C": "C 质量股息top50",
            "D": "D 质量股息全体", "E": "E 股息陷阱组", "F": "F 中证1000"}
    print(f"\n{'='*100}")
    print(f"组合表现（单期={HOLD}交易日，每期最多 {PICK} 只等权）")
    print(f"{'='*100}")
    print(f"{'组合':<22}{'期均%':>9}{'波动%':>9}{'夏普':>8}{'胜率%':>8}{'最大回撤%':>11}{'最差期%':>10}{'期数':>6}")
    print("-" * 100)
    for k in ["A", "B", "C", "D", "E", "F"]:
        m, sd, sh, wr, mdd, worst = metrics(df[k])
        print(f"{norm[k]:<22}{m*100:>9.2f}{sd*100:>9.2f}{sh:>8.3f}{wr*100:>8.1f}"
              f"{mdd*100:>11.2f}{worst*100:>10.2f}{df[k].notna().sum():>6}")

    print(f"\n{'='*100}")
    print("逐期配对差（vs A 全池等权）与 t 检验")
    print(f"{'='*100}")
    for k in ["B", "C", "D", "E"]:
        d = (df[k] - df["A"]).dropna().values
        if len(d) < 5:
            print(f"  {norm[k]:<22} 样本不足")
            continue
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))
        print(f"  {norm[k]:<22} 均值差 {d.mean()*100:+.3f}%  t={t:+.2f}  n={len(d)}")

    print(f"\n{'='*100}")
    print("分年（期均%）")
    print(f"{'='*100}")
    print(f"{'年':<6}{'期数':>5}" + "".join(f"{norm[k]:>18}" for k in ["A", "B", "C", "D", "F"]))
    print("-" * 100)
    for y, g in df.groupby("year"):
        print(f"{y:<6}{len(g):>5}" + "".join(f"{g[k].mean()*100:>18.2f}" for k in ["A", "B", "C", "D", "F"]))

    out = ROOT / "raw_data" / "div_quality" / "_div_bt_result.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"\n明细已存 {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
