#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""黑名单过滤器（负向筛选，不做任何正向预测）

设计依据：2026-12-01 解禁事件研究（scripts/verify/_release_event_study.py）
  样本 8177 条，2023-01 ~ 2026-08，双基准（中证1000 / 国证A指）同向：
    解禁【前】20日超额  -1.24%  (t=-6.30)  → 即将解禁会跑输，应回避
    解禁【后】20日超额  +1.31%  (t=+6.32)  → 已解禁反而反弹，绝不能剔
  ⇒ 本模块只剔「持有期内会跨过解禁日」的票，不剔「已解禁」的票。
    剔「已解禁」是负 alpha（会剔掉反弹票）。

判定规则：
  设今天 B、拟持有 20 个交易日、解禁日 D、解禁规模占流通市值比 r

  ⚠️ 不能把「未来 20 日内解禁」全部剔除 —— gap（距解禁交易日数）越小，
     20 日持有窗口里「解禁后反弹段」占比越大，剔了反而吃亏。

  gap 曲线实测（scripts/verify/_release_gap_curve.py，n=25640 观测，2023-08~2026-11）：
    gap=1   +0.34%  t=+0.85   不显著 → 明天就解禁，不该剔
    gap=5   -0.71%  t=-1.80   不显著
    gap=6   -0.84%  t=-2.15   刚显著
    gap=8   -1.27%  t=-3.39   强显著  ← 阈值取这里
    gap=12  -1.49%  t=-4.11
    gap=16  -1.84%  t=-4.90
    gap=20  -2.54%  t=-6.66   最负
  胜率从 43.1% 单调降到 35.3%（gap=1→20），是干净的负向信号，不是个别极端值。
  曲线不是线性过零，而是「越接近解禁日跌得越狠」—— 剔除必须覆盖整段。

  最终规则：8 <= 交易日(B→D) <= 20 且 r >= 3%  → 拦截
  gap 1-5 段实测 t=-1.34 不显著，不剔，避免误杀 + 白付换手成本。

  r < 3% 的档位实证不显著（3-5% 档 t=0.92），不构成拦截依据，避免误杀。

为什么不剔 D > B+20（解禁更远）：实证只覆盖紧邻解禁的 20 日窗口，更远无负向证据。
为什么不剔 D <= B（已解禁）：实证 +1.31% (t=+6.32)，剔了就是负 alpha。

用法（库）：
  from blacklist_filter import filter_codes
  passed, blocked = filter_codes(["600000", "000001"])
用法（CLI，打印当前应拦截的票）：
  python algorithms/blacklist_filter.py
"""
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "raw_data" / "restricted_release_full.json"

HOLD_TD = 20          # 持有期（交易日）
GAP_MIN = 8           # 距解禁最少交易日：gap<8 实测不显著（t=-1.34），剔了白付换手成本
RATIO_MIN = 0.03      # 解禁规模占流通市值下限
STALE_HOURS = 72      # 数据超过 72h 视为陈旧，降级为不过滤


def _parse_date(s):
    s = str(s or "").strip()[:10]
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except Exception:
            continue
    return None


def _td_gap(d0, d1):
    """d0→d1 的交易日数（不含 d0，含 d1）。按周一~五近似，未剔法定节假日。
    节假日会把 gap 算大 → 拦截范围偏窄（保守），不会误杀。"""
    if d1 <= d0:
        return 0
    n = 0
    cur = d0
    while cur < d1:
        cur += timedelta(days=1)
        if cur.weekday() < 5:
            n += 1
    return n


def load_full(asof=None):
    """返回 (items, ok, msg)。ok=False 时调用方必须放弃过滤，不能默认放行后当成已过滤。"""
    if not FULL.exists():
        return [], False, "缺 restricted_release_full.json（先跑 fetch_restricted_release.py）"
    try:
        d = json.loads(FULL.read_text(encoding="utf-8"))
    except Exception as e:
        return [], False, f"解析失败: {e}"
    items = d.get("items") or []
    if not items:
        return [], False, "全量解禁为空"
    ut = str(d.get("update_time") or "")
    try:
        age = (datetime.now() - datetime.strptime(ut, "%Y-%m-%d %H:%M:%S")).total_seconds() / 3600
        if age > STALE_HOURS:
            return items, False, f"解禁数据陈旧 {age:.1f}h > {STALE_HOURS}h"
    except Exception:
        pass
    return items, True, "ok"


def build_map(items, asof=None):
    """返回 {code: (解禁日 date, ratio)}，同票取最近一次解禁"""
    asof = asof or date.today()
    m = {}
    for it in items:
        code = str(it.get("code") or "").strip().zfill(6)
        if not code or code == "000000":
            continue
        d = _parse_date(it.get("date"))
        if not d or d < asof:
            continue
        r = it.get("ratio")
        try:
            r = float(r)
        except Exception:
            r = 0.0
        if code not in m or d < m[code][0]:
            m[code] = (d, r)
    return m


def _norm_a(code):
    """只有标准 6 位纯数字才当 A 股；港股(hk_01024/01024)、带后缀(600036.SH) 一律返回 None 不参与过滤。
    理由：港股代码补零后可能撞车 A 股 6 位代码（01024 → 001024），会造成误杀。"""
    s = str(code or "").strip()
    if s.isdigit() and len(s) == 6:
        return s
    return None


def filter_codes(codes, asof=None, verbose=False):
    """返回 (passed, blocked)
       blocked: [{"code","date","td_gap","ratio","name","reason"}]
       ⚠️ 数据不可用时返回 (codes, []) 并在 verbose 下打印告警 —— 宁可不滤，不伪造结果。
       ⚠️ 只过滤 A 股；港股/非 6 位代码原样放行（见 _norm_a）。
    """
    asof = asof or date.today()
    items, ok, msg = load_full(asof)
    if not ok:
        if verbose:
            print(f"  ⚠️ 解禁过滤跳过：{msg}")
        return list(codes), []
    m = build_map(items, asof)
    passed, blocked = [], []
    seen = set()
    for c in codes:
        code = _norm_a(c)
        if code is None:
            passed.append(str(c).strip())
            continue
        if code in seen:
            continue
        seen.add(code)
        hit = m.get(code)
        if hit:
            d, r = hit
            gap = _td_gap(asof, d)
            if GAP_MIN <= gap <= HOLD_TD and r >= RATIO_MIN:
                blocked.append({
                    "code": code,
                    "date": d.isoformat(),
                    "td_gap": gap,
                    "ratio": round(r * 100, 2),
                    "reason": f"还有{gap}个交易日解禁，规模占流通市值{r*100:.1f}%，20日持有窗口跨解禁",
                })
                continue
        passed.append(code)
    return passed, blocked


def main():
    asof = date.today()
    items, ok, msg = load_full(asof)
    print(f"解禁全量 {len(items)} 条  {msg}")
    if not ok:
        return 1
    m = build_map(items, asof)
    rows = []
    for code, (d, r) in m.items():
        gap = _td_gap(asof, d)
        if GAP_MIN <= gap <= HOLD_TD and r >= RATIO_MIN:
            rows.append((gap, code, d.isoformat(), round(r * 100, 2)))
    rows.sort()
    print(f"\n应拦截（距解禁 {GAP_MIN}~{HOLD_TD} 个交易日 且 占流通市值≥{RATIO_MIN*100:.0f}%）：{len(rows)} 只")
    for gap, code, d, r in rows[:40]:
        print(f"  {code}  解禁 {d}  还有{gap:>3}个交易日  占比{r:>6.2f}%")
    if len(rows) > 40:
        print(f"  ... 其余 {len(rows)-40} 只略")
    return 0


if __name__ == "__main__":
    sys.exit(main())
