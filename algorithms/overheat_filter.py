# -*- coding: utf-8 -*-
"""过热降仓过滤器 —— 「过去20日涨超30%」降权

═══════════════════════════════════════════════════════════════════════════
实证依据（2026-12-02，全市场 5107 只 · 2022-02 ~ 2026-08 · 87605 个不重叠观测）
───────────────────────────────────────────────────────────────────────────
  过去20日涨幅      样本    绝对%    中位%    胜率%     判定
  涨 5-15%       10876   +0.32   -1.44   44.5     边缘
  涨15-30%        5203   +0.43   -2.05   44.1     边缘
  涨30-50%        1847   +0.12   -3.55   41.7   ✅降仓
  涨超50%          809   -0.30   -5.23   39.9   ✅降仓
  ─────────────────────────────────────────────────────────────────────
  涨超30% 合计     2657   -0.01   -4.23   41.1   ✅降仓

  分年稳健性（涨超30%）：2023 中位 -8.42% / 2024 -3.07% / 2025 -1.75% / 2026 -6.32%
  → 四年中位数全负、胜率全 < 47%，三个窗口（5/20/60日）方向一致，不是单年现象。

═══════════════════════════════════════════════════════════════════════════
为什么是「降仓」而不是「剔除」
───────────────────────────────────────────────────────────────────────────
  该档均值 -0.01% ≈ 0，但中位 -4.23% → 典型右偏分布：
  多数票回落，少数妖股继续暴涨拉高均值。
  · 剔除 → 会误杀那些真正继续走强的票（均值不为负，说明它们确实存在）
  · 重仓 → 大概率吃到中位数（-4.23%）
  · 降仓 → 保留机会但压小暴露，这正是主人「亏得少也是赚」的宗旨
  故采用「分数乘子」等比降权，而非剔除、也不是一票否决。

═══════════════════════════════════════════════════════════════════════════
口径纪律
───────────────────────────────────────────────────────────────────────────
  · 只用截至信号日（asof）的 K 线，绝不使用未来数据
  · K 线不足 21 根 → 返回 None（不降权、不伪造「已检查」）
  · 仅对 6 位纯数字 A 股生效（港股/北交所代码不参与）
  · 数据缺失时降级放行，并在明细里如实标注，绝不静默假装检查过
"""
from __future__ import annotations

import json
import os
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KLINE_DIR = ROOT / "raw_data" / "kline_cache"

# ═══ 配置（改这里即可调参，全部有实证出处，勿凭感觉动）═══
R20_THRESHOLD = 0.30     # 过去 20 日涨幅阈值（实证：≥30% 档中位 -4.23%、胜率 41.1%）
PENALTY_MULT = 0.70      # 降权乘子：分数 ×0.70（≈ 降 30% 权重）
LOOKBACK = 20            # 回看交易日数

# 手动缓存：同一次运行内，同一只票只读一次文件
_CACHE: dict[str, list | None] = {}


def _is_a_share(code: str) -> bool:
    c = str(code).strip()
    return len(c) == 6 and c.isdigit() and c[0] not in ("4", "8")


def _load(code: str):
    """读 kline_cache（带进程内缓存）；失败返回 None，绝不抛异常。"""
    c = str(code).strip()
    if c in _CACHE:
        return _CACHE[c]
    recs = None
    p = KLINE_DIR / f"{c}.json"
    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            recs = [r for r in data
                    if r.get("date") and isinstance(r.get("close"), (int, float))
                    and r["close"] > 0]
            recs.sort(key=lambda r: r["date"])
    except Exception:
        recs = None
    _CACHE[c] = recs
    return recs


def r20_of(code: str, asof=None):
    """过去 20 个交易日涨幅（小数）。数据不足返回 None。"""
    if not _is_a_share(code):
        return None
    recs = _load(code)
    if not recs:
        return None
    if asof:
        a = asof.isoformat() if isinstance(asof, (date, datetime)) else str(asof)[:10]
        recs = [r for r in recs if r["date"] <= a]
    if len(recs) < LOOKBACK + 1:
        return None
    c_now = recs[-1]["close"]
    c_prev = recs[-1 - LOOKBACK]["close"]
    if not c_prev or c_prev <= 0:
        return None
    return c_now / c_prev - 1.0


def overheat_penalty(code: str, asof=None):
    """返回 (乘子, 明细)

    明细为 None 表示「未触发降权」或「数据不足」——两者用 applied 字段区分，
    调用方应如实透出，不得把「没查到」伪装成「已检查通过」。
    """
    r20 = r20_of(code, asof=asof)
    if r20 is None:
        return 1.0, {"applied": False, "reason": "kline_insufficient", "r20_pct": None}
    if r20 >= R20_THRESHOLD:
        return PENALTY_MULT, {
            "applied": True,
            "r20_pct": round(r20 * 100, 2),
            "mult": PENALTY_MULT,
            "reason": f"过去{LOOKBACK}日涨{r20*100:.1f}%（≥{R20_THRESHOLD*100:.0f}%）"
                      f"⇒ 实证中位-4.23%/胜率41.1%，按×{PENALTY_MULT:.2f}降仓",
        }
    return 1.0, {"applied": False, "r20_pct": round(r20 * 100, 2), "reason": "ok"}


def main():
    """自检：打印缓存内所有票的过热分布，确认阈值合理、命中率可接受。"""
    files = sorted(KLINE_DIR.glob("*.json"))
    codes = [p.stem for p in files if _is_a_share(p.stem)]
    print(f"扫描 kline_cache：{len(codes)} 只 A 股")
    hit, ok, na = [], 0, 0
    for c in codes:
        m, d = overheat_penalty(c)
        if d["applied"]:
            hit.append(d["r20_pct"])
        elif d["reason"] == "kline_insufficient":
            na += 1
        else:
            ok += 1
    print(f"  ✅ 未过热 {ok} 只    🔥 过热降仓 {len(hit)} 只    ⚠️ 数据不足 {na} 只")
    if hit:
        hit.sort()
        print(f"  过热组涨幅：min {hit[0]:.1f}%  中位 {hit[len(hit)//2]:.1f}%  max {hit[-1]:.1f}%")
        print(f"  命中率 {len(hit)/max(1,len(codes))*100:.1f}%（阈值 {R20_THRESHOLD*100:.0f}%）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
