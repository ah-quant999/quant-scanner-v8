# -*- coding: utf-8 -*-
"""股息策略数据抓取：年报分红方案 + 每股经营现金流

产物（raw_data/div_quality/）：
  fhps_{report_date}.parquet   东财分红送配（按报告期）
  yjbb_{report_date}.parquet   东财业绩报表（含每股经营现金流量）

设计要点：
  * 只取年报（1231）—— A 股现金分红主体在年报，中报分红占比小
  * 「现金分红-股息率」是方案公告时点的股息率，带时点属性，回测用它排序不会前视
  * 每股经营现金流量用于筛「分红是否被真实现金覆盖」
  * 断点续存：已存在的 parquet 跳过；单期失败重试 3 次
"""
from __future__ import annotations

import io
import sys
import time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import pandas as pd
import akshare as ak

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "raw_data" / "div_quality"
OUT.mkdir(parents=True, exist_ok=True)

YEARS = [2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
MID = [20250630, 20260630]   # 中期分红（TTM 股息率需叠加）


def fetch_with_retry(fn, tag, retries=3, wait=8):
    for k in range(retries):
        try:
            df = fn()
            if df is None or len(df) == 0:
                raise RuntimeError("empty frame")
            return df
        except Exception as e:
            print(f"  [{tag}] 第{k+1}次失败: {type(e).__name__}: {str(e)[:120]}")
            if k < retries - 1:
                time.sleep(wait * (k + 1))
    return None


def main():
    print(f"输出目录: {OUT}")
    for y in YEARS:
        rd = f"{y}1231"

        # --- 分红方案 ---
        p1 = OUT / f"fhps_{rd}.csv"
        if p1.exists():
            print(f"[skip] {p1.name} ({p1.stat().st_size//1024} KB)")
        else:
            print(f"[fetch] 分红 {rd} ...")
            df = fetch_with_retry(lambda: ak.stock_fhps_em(date=rd), f"fhps {rd}")
            if df is not None:
                df.to_csv(p1, index=False, encoding="utf-8-sig")
                print(f"  OK rows={len(df)} -> {p1.name}")
            else:
                print(f"  FAIL {rd}")
            time.sleep(3)

        # --- 业绩报表（每股经营现金流）---
        p2 = OUT / f"yjbb_{rd}.csv"
        if p2.exists():
            print(f"[skip] {p2.name} ({p2.stat().st_size//1024} KB)")
        else:
            print(f"[fetch] 业绩 {rd} ...")
            df = fetch_with_retry(lambda: ak.stock_yjbb_em(date=rd), f"yjbb {rd}")
            if df is not None:
                df.to_csv(p2, index=False, encoding="utf-8-sig")
                print(f"  OK rows={len(df)} -> {p2.name}")
            else:
                print(f"  FAIL {rd}")
            time.sleep(3)

    # --- 中期分红（仅分红表，TTM 叠加用）---
    for rd in [str(x) for x in MID]:
        p1 = OUT / f"fhps_{rd}.csv"
        if p1.exists():
            print(f"[skip] {p1.name} ({p1.stat().st_size//1024} KB)")
            continue
        print(f"[fetch] 中报分红 {rd} ...")
        df = fetch_with_retry(lambda: ak.stock_fhps_em(date=rd), f"fhps {rd}")
        if df is not None:
            df.to_csv(p1, index=False, encoding="utf-8-sig")
            print(f"  OK rows={len(df)} -> {p1.name}")
        else:
            print(f"  FAIL {rd}")
        time.sleep(3)

    print("\n=== 完成 ===")
    for p in sorted(OUT.glob("*.csv")):
        print(f"  {p.name:<22} {p.stat().st_size//1024:>6} KB")
    return 0

if __name__ == "__main__":
    sys.exit(main())
