#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""最终推荐 Top3 稳定性红线检查（AGENTS.md 第 8 条 · 2026-12-14 落地）

背景（为什么必须有这个脚本）
--------------------------------------------------------------------------
`AGENTS.md` 第 8 条「最终推荐 top3 稳定性红线」明文写着：
    `data/FINAL_RECOMMEND_DATA.js` 前 3 名**连续 3 个交易日（日历 ≥3 天）完全不变
    ⇒ 立即自查算法链**，不许等主人发现。
并声称配套 automation `v8-top3-stability-watch`。

2026-12-14 审计实测（只读、线上 origin/main 真身）：
  · 12-10 / 12-11 / 12-12 / 12-13 四个归因日 Top3 **一字不变**
    （华锐精密 688059 / 宏发股份 600885 / 三环集团 300408）——红线已破；
  · 控制台 41 个 automation 中**不存在** `v8-top3-stability-watch`
    （只有「最终推荐产出监控」＝管"有没有文件"，不管"名单是否连续不变"）；
  · `.github/workflows/` 与 `.github/scripts/` 也零命中。
  ⇒ 铁律写了、监控没建，所以破了也没人报。本脚本补的就是这个缺口。

检查项（一次覆盖 AGENTS 第 8 条自查清单的两项）
--------------------------------------------------------------------------
  A. 连续不变：最近 N 个交易日 Top3 是否完全一致（默认 N=3）
  B. 单源垄断：`stocks` 是否 100% 来自同一个 signals 源（第 8 条自查项④）

退出码
--------------------------------------------------------------------------
  0 = 正常；2 = 命中红线（WARN，需自查）；1 = 读取失败（文件缺失/解析失败）

用法
--------------------------------------------------------------------------
  python scripts/check_top3_stability.py                # 人读
  python scripts/check_top3_stability.py --json         # 机器读
  python scripts/check_top3_stability.py --days 3 --quiet
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def _read_window_js(path: Path, var: str):
    """读 `window.X = {...};` 形态的 data/*.js。

    ⚠️ 禁止 `json.load` 直接读整文件（含 `window.X = ` 前缀，且部分文件含 NaN）。
    这里只截取首个 `{` 到末个 `}`，再做三层降级解析。
    """
    if not path.exists():
        raise FileNotFoundError(str(path))
    raw = path.read_text(encoding="utf-8", errors="replace")
    i, j = raw.find("{"), raw.rfind("}")
    if i < 0 or j <= i:
        raise ValueError("未找到 JSON 主体: %s" % path)
    body = raw[i:j + 1]
    # ① 标准 JSON
    try:
        return json.loads(body)
    except Exception:
        pass
    # ② NaN / Infinity（JS 方言）
    fixed = re.sub(r"\bNaN\b", "null", body)
    fixed = re.sub(r"\b-?Infinity\b", "null", fixed)
    try:
        return json.loads(fixed)
    except Exception:
        pass
    # ③ JS 对象字面量（无引号键 / 单引号）
    try:
        fixed = re.sub(r"([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:", r'\1"\2":', fixed)
        fixed = fixed.replace("'", '"')
        return json.loads(fixed)
    except Exception as e:
        raise ValueError("解析失败 %s: %s" % (path.name, e))


def _codes_of(entry) -> tuple:
    """把某归因日的 top3 归一成可比较签名（代码优先，其次名称）。"""
    items = None
    if isinstance(entry, dict):
        for k in ("top3", "stocks", "list", "codes"):
            if isinstance(entry.get(k), list):
                items = entry[k]
                break
    elif isinstance(entry, list):
        items = entry
    if items is None:
        return ()
    out = []
    for x in items:
        if isinstance(x, str):
            out.append(x.strip())
        elif isinstance(x, dict):
            v = x.get("code") or x.get("name") or x.get("symbol")
            out.append(str(v).strip() if v else "?")
        else:
            out.append(str(x))
    return tuple(out)


def _count_trade_days(dates: list[str]) -> int:
    """统计给定日期串里真正的交易日个数（用仓库唯一口径 v8_date）。"""
    try:
        sys.path.insert(0, str(ROOT))
        import v8_date  # noqa: WPS433
        return sum(1 for d in dates if v8_date.is_trading_day(d))
    except Exception:
        # 退化：按周一~周五粗算，宁可多报不漏报
        import datetime as _dt
        n = 0
        for d in dates:
            try:
                if _dt.date.fromisoformat(d).weekday() < 5:
                    n += 1
            except Exception:
                continue
        return n


def check_streak(days: int = 3):
    """A. 连续不变检查：返回 (status, payload)。"""
    hist = _read_window_js(DATA / "FINAL_RECOMMEND_HISTORY.js", "FINAL_RECOMMEND_HISTORY")
    by_date = hist.get("by_date") or {}
    if not by_date:
        return "error", {"reason": "FINAL_RECOMMEND_HISTORY.by_date 为空"}

    ordered = sorted(by_date.keys())
    latest = ordered[-1]
    latest_codes = _codes_of(by_date[latest])
    streak_dates = [latest]
    for d in reversed(ordered[:-1]):
        if _codes_of(by_date[d]) == latest_codes:
            streak_dates.append(d)
        else:
            break
    streak_dates.reverse()

    n_cal = len(streak_dates)
    n_trade = _count_trade_days(streak_dates)
    # 🔴 判定口径（2026-12-14 实测纠偏）：**以交易日为主判据**。
    #   血证：12-11/12-12/12-13 三天 Top3 完全相同，但其中只有 12-11 是交易日，
    #   12-12/12-13 是同一份数据在周末**重复归档**。若按"日历 ≥3 天"判，
    #   一个只走完 1 个交易日的榜单会被误判成红线（假报警）；
    #   反之若只按日历判，真连涨 3 个交易日反而可能被稀释。
    #   ⇒ 主判：连续**交易日** ≥ 阈值；仅当完全无法判定交易日（n_trade==0）时，
    #     才退回日历口径兜底，宁可多报不漏报。
    dup = max(0, n_cal - n_trade)
    hit = (n_trade >= days) or (n_trade == 0 and n_cal >= days + 1)

    payload = {
        "latest_date": latest,
        "top3": list(latest_codes),
        "streak_dates": streak_dates,
        "streak_calendar_days": n_cal,
        "streak_trading_days": n_trade,
        "duplicate_archive_days": dup,
        "threshold_trading_days": days,
        "hit": hit,
    }
    return ("warn" if hit else "ok"), payload


def check_single_source():
    """B. 单源垄断检查：stocks 是否全部来自同一个源。"""
    fr = _read_window_js(DATA / "FINAL_RECOMMEND_DATA.js", "FINAL_RECOMMEND_DATA")
    stocks = fr.get("stocks") or []
    if not stocks:
        return "error", {"reason": "stocks 为空（可能是数据降级或停更）"}

    src_sets = []
    for s in stocks:
        if isinstance(s, dict):
            ss = s.get("sources")
            src_sets.append(tuple(sorted(ss)) if isinstance(ss, list) else ())
        else:
            src_sets.append(())
    uniq = {t for t in src_sets}
    single = len(uniq) == 1 and len(next(iter(uniq), ())) == 1
    payload = {
        "n_stocks": len(stocks),
        "per_stock_sources": [list(t) for t in src_sets],
        "single_source": bool(single),
        "sole_source": (next(iter(uniq))[0] if single else None),
        "validity": (fr.get("validity") or {}).get("status"),
        "data_degraded": bool(fr.get("data_degraded")),
        "update_time": fr.get("update_time"),
    }
    return ("warn" if single else "ok"), payload


def main() -> int:
    ap = argparse.ArgumentParser(description="最终推荐 Top3 稳定性红线检查")
    ap.add_argument("--days", type=int, default=3, help="连续不变交易日阈值（默认 3）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--quiet", action="store_true", help="仅在异常时打印")
    args = ap.parse_args()

    result = {"checked_at": None, "items": {}}
    import datetime as _dt
    result["checked_at"] = _dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    code = 0
    for key, fn in (("streak", lambda: check_streak(args.days)), ("single_source", check_single_source)):
        try:
            status, payload = fn()
        except Exception as e:
            status, payload = "error", {"reason": "%s: %s" % (type(e).__name__, e)}
        result["items"][key] = {"status": status, **payload}
        if status == "warn":
            code = 2
        elif status == "error" and code == 0:
            code = 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return code

    st = result["items"]["streak"]
    if not args.quiet or code:
        print("=" * 68)
        print("最终推荐 Top3 稳定性红线检查 · %s" % result["checked_at"])
        print("=" * 68)
        if st.get("status") == "error":
            print("❌ 连续不变检查失败：%s" % st.get("reason"))
        else:
            print("最新归因日 : %s" % st["latest_date"])
            print("当前 Top3  : %s" % " / ".join(st["top3"]))
            print("连续不变   : %d 个交易日 / %d 个归因日（阈值 %d 交易日）"
                  % (st["streak_trading_days"], st["streak_calendar_days"], args.days))
            if st["streak_dates"]:
                print("连续区间   : %s ~ %s" % (st["streak_dates"][0], st["streak_dates"][-1]))
            if st.get("duplicate_archive_days"):
                print("⚠️ 重复归档 : %d 个归因日非交易日（同一份数据周末重复落档，"
                      "会虚增「连续不变」天数，污染回测样本）" % st["duplicate_archive_days"])
            print("判定       : %s" % ("🔴 命中红线，必须自查算法链" if st["hit"] else "✅ 正常"))

        ss = result["items"]["single_source"]
        if ss.get("status") == "error":
            print("❌ 单源检查失败：%s" % ss.get("reason"))
        else:
            print("-" * 68)
            print("推荐源构成 : %s" % (("全部来自单一源「%s」" % ss["sole_source"])
                                     if ss["single_source"] else "多源混合"))
            print("有效度     : validity=%s / data_degraded=%s / update_time=%s"
                  % (ss["validity"], ss["data_degraded"], ss["update_time"]))

        if code == 2:
            print("-" * 68)
            print("自查清单（AGENTS.md 第 8 条，逐项核，别猜）：")
            print("  ① 已下架源（四量终极/三重共识/CRDS）是否又被注入 sources")
            print("  ② IMA／各活跃源门控是否退化为整源跳过（0 命中）")
            print("  ③ 上游 raw_data 是否过期（update_time 停滞）")
            print("  ④ 因子榜 total_score 是否被单一源垄断 ← 本脚本已自动核")
        print("=" * 68)
    return code


if __name__ == "__main__":
    sys.exit(main())
