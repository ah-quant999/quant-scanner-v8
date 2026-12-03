# -*- coding: utf-8 -*-
"""调仓规则对照 —— 「第二天有更好的怎么办」到底该不该换？

之前的结论只到「20 日调仓是持有期里最差的一档」，还没回答：**换人的规则**怎么定。
本脚本在同一份数据、同一套质量门、同一份交易成本下，模拟等权组合走完整段行情，
比较 4 种调仓节奏 × 3 种排序键 × 4 种持仓只数：

  调仓节奏
    daily   每日按排名换（= 现在的行为）
    gap20   每 20 个交易日按排名换（月度）
    gap60   每 60 个交易日按排名换（季度）
    watch   每 20 日只「审核」一次：候选须连续满足条件才换，一次最多换 1 只，
            每季最多换 2 只；基本面破坏（出池 / 流动性枯竭）立即换出

  排序键
    dy      当期真实股息率降序
    lowvol  过去 60 日波动率升序
    mix     两者排名平均（对应此前 C50/L50 各半的思路）

计价口径
  * 净值按日结算，等权 n 只，价格用 _verify_cache 前复权价
  * 交易成本：单边 0.065%（佣金 0.025% + 卖出印花税 0.05% 分摊），双边 0.13%
  * 换手统计：买入只次 + 卖出只次，年化

⚠ 首版符号写反了：`rank(-dy)` 得到的 pct 排名是「股息率越高、排名越小」，
  再 `argsort(-sc)` 反而选了股息率最低的一批（实测给出「dy 组 +20.78%」的假优势）。
  正解：`sc_dy = rank(dy)`、`sc_vol = rank(-vol)`，两者都是「越大越好」。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import pandas as pd

from _div_backtest import build, cum_years, load_div_panel

DY_MIN = 0.03
COVER = 1.5
PAYOUT_MAX = 1.0
STREAK_MIN = 3
LIQ = 5e7
WARM = 120
N_HOLD = 5
COST_SIDE = 0.00065      # 单边
CONFIRM_REBALS = 1       # 观察席需要连续几次审核满足（1 = 20 个交易日）
DUP_DY = 1.20            # 候选股息率须 ≥ 现持仓最弱一只的 1.2 倍
MAX_SWAP_PER_REBAL = 1
MAX_SWAP_PER_QUARTER = 2


def ms(daily):
    s = np.asarray(daily, dtype=float)
    s = s[np.isfinite(s)]
    if s.size < 20:
        return dict(n=s.size, ann=np.nan, sd=np.nan, sharpe=np.nan, mdd=np.nan, win=np.nan)
    m, sd = s.mean(), s.std(ddof=1)
    nav = np.cumprod(1.0 + s)
    pk = np.maximum.accumulate(nav)
    return dict(n=s.size, ann=(np.prod(1.0 + s) ** (250.0 / s.size) - 1) * 100,
                sd=sd * np.sqrt(250) * 100,
                sharpe=m / sd * np.sqrt(250) if sd > 0 else np.nan,
                mdd=((nav - pk) / pk).min() * 100, win=(s > 0).mean() * 100)


def main():
    panel = load_div_panel()
    streak = cum_years(panel)
    idx, cal, codes, C, V = build()
    nS, nT = C.shape
    AMT = V * 100.0 * C
    code_pos = {c: i for i, c in enumerate(codes)}
    print(f"样本 {nS} 只 × {nT} 日  {cal[0].date()} ~ {cal[-1].date()}")

    R = np.full_like(C, np.nan)
    R[:, 1:] = C[:, 1:] / C[:, :-1] - 1.0
    VOL = pd.DataFrame(R.T, index=cal, columns=codes).rolling(60, min_periods=40).std().values.T

    ann_t = {}
    for y in sorted(panel):
        for i in range(nT):
            if cal[i].year == y + 1 and cal[i].month >= 5:
                ann_t[y] = i
                break

    pool_cache = {}

    def get_pool(y):
        if y in pool_cache:
            return pool_cache[y]
        if y not in panel or y not in ann_t:
            pool_cache[y] = None
            return None
        P = panel[y]
        S = streak.get(y)
        ids, dps, dy = [], [], []
        for c, i in code_pos.items():
            if c not in P.index:
                continue
            r = P.loc[c]
            if isinstance(r, pd.DataFrame):
                r = r.iloc[0]
            try:
                d, oc, eps = float(r["dps"]), float(r["oc"]), float(r["eps"])
                dyv = float(r["dy_ann"])
            except (TypeError, ValueError, KeyError):
                continue
            if not np.isfinite([d, oc, eps, dyv]).all():
                continue
            if d <= 0 or oc <= COVER * d or eps <= 0 or d > PAYOUT_MAX * eps:
                continue
            if dyv < DY_MIN:
                continue
            st = 0
            if S is not None and c in S.index:
                try:
                    st = int(S.loc[c])
                except (TypeError, ValueError):
                    st = 0
            if st < STREAK_MIN:
                continue
            ids.append(i)
            dps.append(d)
            dy.append(dyv)
        out = (np.array(ids), np.array(dps), np.array(dy))
        pool_cache[y] = out
        return out

    def year_for(t):
        d = cal[t]
        return d.year - 1 if d.month >= 5 else d.year - 2

    cnt = np.isfinite(C).sum(0)
    first_t = int(np.argmax(cnt >= 2000)) if (cnt >= 2000).any() else 0
    print(f"  个股数据实际起点 {cal[first_t].date()}")
    for y in sorted({year_for(t) for t in range(WARM, nT)}):
        p = get_pool(y)
        print(f"  池 {y} 年报口径: {0 if p is None else len(p[0])} 只")

    def dy_at(t):
        y = year_for(t)
        p = get_pool(y)
        if p is None:
            return None, None
        pidx, dps, dyann = p
        ta = max(ann_t[y], first_t)
        px_t, px_a = C[pidx, t], C[pidx, ta]
        ok = np.isfinite(px_t) & np.isfinite(px_a) & (px_t > 0) & (px_a > 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(ok, dyann * (px_a / np.where(px_t > 0, px_t, np.nan)), np.nan)
        amt = AMT[pidx, t]
        v = np.where(np.isfinite(amt) & (amt >= LIQ), v, np.nan)
        return v, pidx

    def ranked(t, key):
        """返回 (cand, sc, dyv, vv, pidx)；sc 越大越好"""
        v, pidx = dy_at(t)
        if v is None:
            return None
        vol = VOL[pidx, t]
        ok = np.isfinite(v) & np.isfinite(vol) & (vol > 0)
        cand = np.where(ok)[0]
        if cand.size < N_HOLD:
            return None
        dyv, vv = v[cand], vol[cand]
        s_dy = pd.Series(dyv).rank(pct=True).values        # 股息率高 → 大
        s_vol = pd.Series(-vv).rank(pct=True).values       # 波动低 → 大
        if key == "dy":
            sc = s_dy
        elif key == "lowvol":
            sc = s_vol
        else:
            sc = 0.5 * s_dy + 0.5 * s_vol
        return cand, sc, dyv, vv, pidx

    def pick(t, key, n):
        r = ranked(t, key)
        if r is None:
            return None
        cand, sc, dyv, vv, pidx = r
        o = np.argsort(-sc)[:n]
        return [(int(pidx[cand[k]]), float(dyv[k]), float(vv[k])) for k in o]

    def run(mode, key, n=N_HOLD, thr=0.0, stop=None):
        holdings, entry, watch = [], {}, {}
        nav, daily = 1.0, []
        trades, hold_days = 0, []
        last_reb, qkey, qswaps, rebals = -10 ** 9, None, 0, 0

        def swap(t, target):
            nonlocal holdings, trades, qswaps
            cur = [h[0] for h in holdings]
            tgt = [x[0] for x in target]
            removed = [j for j in cur if j not in tgt]
            added = [j for j in tgt if j not in cur]
            for j in removed:
                if j in entry:
                    hold_days.append(t - entry.pop(j))
            cost = (len(added) + len(removed)) / max(1, n) * COST_SIDE
            holdings = target
            for j in added:
                entry[j] = t
            trades += len(added) + len(removed)
            return cost

        for t in range(first_t, nT - 1):
            cost = 0.0
            # 强制换出：出池 / 流动性枯竭
            if holdings:
                p = get_pool(year_for(t))
                keep = []
                for h in holdings:
                    j = h[0]
                    inpool = p is not None and j in p[0]
                    amt_ok = np.isfinite(AMT[j, t]) and AMT[j, t] >= LIQ
                    if inpool and amt_ok:
                        keep.append(h)
                    else:
                        cost += COST_SIDE / max(1, n)
                        trades += 1
                        if j in entry:
                            hold_days.append(t - entry.pop(j))
                holdings = keep

            reb = False
            if mode == "daily":
                reb = True
            else:
                gap = 60 if mode == "gap60" else 20
                if t - last_reb >= gap:
                    reb = True

            if reb:
                last_reb = t
                rebals += 1
                if mode in ("daily", "gap20", "gap60"):
                    pk = pick(t, key, n)
                    if pk is not None:
                        cost += swap(t, pk)
                elif mode == "hold_exit":
                    # 中长线持有 + 撤退纪律：只审核「是否还及格」，不按排名重排
                    r = ranked(t, key)
                    if r is not None:
                        cand, sc, dyv, vv, pidx = r
                        pct = pd.Series(sc).rank(pct=True).values
                        jmap = {int(pidx[cand[k]]): k for k in range(cand.size)}
                        kept = []
                        for h in holdings:
                            j = h[0]
                            k = jmap.get(j)
                            bad = False
                            if k is None:
                                bad = True                      # 已不在候选（数据/流动性原因）
                            elif pct[k] < thr:
                                bad = True                      # 排名恶化到 cutoff 之外
                            elif stop is not None:
                                e0 = h[3]                       # 买入价
                                if np.isfinite(e0) and C[j, t] / e0 - 1.0 <= -stop:
                                    bad = True                  # 触发硬止损
                            if bad:
                                cost += COST_SIDE / max(1, n)
                                trades += 1
                                if j in entry:
                                    hold_days.append(t - entry.pop(j))
                            else:
                                kept.append(h)
                        holdings = kept
                        if len(holdings) < n:
                            have = {x[0] for x in holdings}
                            for x in pick(t, key, n):
                                if len(holdings) >= n:
                                    break
                                if x[0] not in have:
                                    holdings.append((x[0], x[1], x[2], C[x[0], t]))
                                    entry[x[0]] = t
                                    trades += 1
                                    cost += COST_SIDE / max(1, n)
                else:
                    if not holdings:
                        pk = pick(t, key, n)
                        if pk is not None:
                            cost += swap(t, pk)
                    else:
                        r = ranked(t, key)
                        if r is not None:
                            cand, sc, dyv, vv, pidx = r
                            jmap = {int(pidx[cand[k]]): k for k in range(cand.size)}
                            cur_j = {h[0] for h in holdings}
                            weak = min(h[1] for h in holdings)
                            med_vol = float(np.median([h[2] for h in holdings]))
                            newwatch = {}
                            for j, k in jmap.items():
                                if j in cur_j:
                                    continue
                                if dyv[k] >= DUP_DY * weak and vv[k] <= med_vol:
                                    newwatch[j] = watch.get(j, 0) + 1
                            watch = newwatch
                            ready = [j for j, c in watch.items() if c >= CONFIRM_REBALS]
                            q = (cal[t].year, (cal[t].month - 1) // 3)
                            if q != qkey:
                                qkey, qswaps = q, 0
                            n_swap = min(MAX_SWAP_PER_REBAL,
                                         MAX_SWAP_PER_QUARTER - qswaps, len(ready))
                            if n_swap > 0:
                                order = sorted(range(len(holdings)), key=lambda i: holdings[i][1])
                                drop = {holdings[i][0] for i in order[:n_swap]}
                                ready.sort(key=lambda j: -sc[jmap[j]])
                                newh = [h for h in holdings if h[0] not in drop]
                                for j in ready[:n_swap]:
                                    k = jmap[j]
                                    newh.append((j, float(dyv[k]), float(vv[k])))
                                if len(newh) < n:
                                    pk = pick(t, key, n)
                                    if pk:
                                        have = {x[0] for x in newh}
                                        for x in pk:
                                            if len(newh) >= n:
                                                break
                                            if x[0] not in have:
                                                newh.append(x)
                                cost += swap(t, newh[:n])
                                qswaps += n_swap

            nav *= (1.0 - cost)
            if holdings:
                rets = [C[h[0], t + 1] / C[h[0], t] - 1.0 for h in holdings
                        if np.isfinite(C[h[0], t]) and np.isfinite(C[h[0], t + 1]) and C[h[0], t] > 0]
                if rets:
                    nav *= (1.0 + float(np.mean(rets)))
            daily.append(nav)

        d = pd.Series(daily)
        dn = d.pct_change().dropna().values
        s = ms(dn)
        years = len(daily) / 250.0
        s.update(mode=mode, key=key, n=n,
                 trades_yr=trades / years if years > 0 else np.nan,
                 hold_avg=float(np.mean(hold_days)) if hold_days else np.nan,
                 rebals=rebals, ret=dn)
        return s

    def show(rows, title):
        print()
        print("=" * 106)
        print(title)
        print("=" * 106)
        print(f"{'方案':<30}{'年化净%':>9}{'年波动%':>9}{'夏普':>8}{'最大回撤%':>10}"
              f"{'胜率%':>8}{'年换手(只次)':>13}{'平均持有日':>11}")
        print("-" * 106)
        for s in rows:
            print(f"{s['label']:<30}{s['ann']:>9.2f}{s['sd']:>9.1f}{s['sharpe']:>8.3f}"
                  f"{s['mdd']:>10.2f}{s['win']:>8.1f}{s['trades_yr']:>13.1f}{s['hold_avg']:>11.0f}")

    # ---------- A. 调仓节奏（多只数） ----------
    res = {}
    for n in (5, 20, 50):
        for mode, lbl in (("daily", "每日按排名换"), ("gap20", "每20日按排名换"),
                          ("gap60", "每60日按排名换"), ("watch", "观察席(20日确认/季≤2)")):
            s = run(mode, "mix", n)
            s["label"] = f"{lbl} · {n}只"
            res[(mode, n)] = s
        show([res[(m, n)] for m in ("daily", "gap20", "gap60", "watch")],
             f"A. 调仓节奏对照 —— 排序键 mix（股息率排名+低波排名 各半），等权 {n} 只，含 0.13% 双边成本")

    # ---------- B. 排序键 ----------
    rows = []
    for n in (5, 20):
        for key, lbl in (("dy", "股息率降序"), ("lowvol", "低波升序"), ("mix", "两者各半")):
            s = run("watch", key, n)
            s["label"] = f"{lbl} · {n}只"
            rows.append(s)
    show(rows, "B. 排序键对照 —— 节奏固定 watch")

    # ---------- C. 配对检验（同一段行情，日收益差） ----------
    print()
    print("=" * 106)
    print("C. 配对检验 —— 同一段行情下，两个方案的日收益差值（消除行情 beta）")
    print("=" * 106)
    print(f"{'对比':<44}{'日差均值%':>12}{'t 值':>9}{'结论':>16}")
    print("-" * 106)

    def pair(a, b, lbl):
        ra, rb = a["ret"], b["ret"]
        m = min(len(ra), len(rb))
        d = ra[:m] - rb[:m]
        d = d[np.isfinite(d)]
        if d.size < 60:
            print(f"{lbl:<44}   样本不足")
            return
        t = d.mean() / (d.std(ddof=1) / np.sqrt(d.size))
        concl = "显著" if abs(t) >= 2 else ("接近" if abs(t) >= 1.5 else "不显著")
        print(f"{lbl:<44}{d.mean()*100:>12.3f}{t:>9.2f}{concl:>16}")

    for n in (5, 20, 50):
        pair(res[("gap60", n)], res[("daily", n)], f"gap60 − daily · {n}只")
        pair(res[("watch", n)], res[("daily", n)], f"watch − daily · {n}只")
        pair(res[("watch", n)], res[("gap20", n)], f"watch − gap20 · {n}只")

    # ---------- D. 中长线持有 + 撤退纪律 ----------
    rows2 = []
    for n in (5, 20):
        for thr, stop in ((0.0, None), (0.0, 0.20), (0.30, None), (0.30, 0.20), (0.50, 0.20)):
            s = run("hold_exit", "mix", n, thr=thr, stop=stop)
            s["label"] = (f"{n}只 · 退出:排名<{thr:.0%}"
                          + (f"+止损{stop:.0%}" if stop else "（仅出池/流动性）"))
            rows2.append(s)
    show(rows2, "D. 中长线持有 + 撤退纪律 —— 每 20 日只审核「是否还及格」，不按排名重排")

    print()
    print("=" * 106)
    print("E. 与「每20日按排名换」的配对检验")
    print("=" * 106)
    print(f"{'对比':<48}{'日差均值%':>12}{'t 值':>9}{'结论':>16}")
    print("-" * 106)
    for s in rows2:
        pair(s, res[("gap20", s["n"])], f"{s['label']} − gap20·{s['n']}只")
    return 0


if __name__ == "__main__":
    sys.exit(main())
