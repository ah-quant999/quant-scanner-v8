# -*- coding: utf-8 -*-
"""
fetch_option_vol.py — 波动率温度计数据链（2026-12-18 主人令「这个很好，就这么做」）

产出:
  raw_data/option_vol/state.json  全量日序列(state, IV+PCR)
  data/OPTION_VOL.js              window.OPTION_VOL 注入(series 尾部≤252条)

口径:
  ATM IV : 上交所官方风险指标(option_risk_indicator_sse), 按 CONTRACT_ID 前缀分标的,
           过滤 IV>0 且 |Δ|∈[0.3,0.7](平值带), 取中位数。单位小数(0.187=18.7%)。
  PCR    : 沪 option_daily_stats_sse「认沽/认购」成交比(%);
           深 option_daily_stats_szse 自算成交比(%)+官方持仓比(%)。
  标的   : 510050(50ETF) / 510300(300ETF) / 588000(科创50) / 159915(创业板ETF,仅PCR)

模式:
  默认            增量抓最近 3 个交易日缺失日期(当日未出→次日自愈补漏, 幂等防倒退)
  --backfill N    回填最近 N 个交易日中缺失的日期(限速 1.2s/请求, 断点续跑)

纪律:
  - 判数据新鲜度只认 TRADE_DATE 字段, 绝不用文件 mtime(铁律⑧)
  - 单标的失败不阻断(IV 必须全成; PCR 任一失败置 null, 前端容忍)
  - state 合并时只增不改(防回退), 新日期必须 >= 现有最大日期(增量模式)
"""

import argparse
import json
import os
import statistics
import sys
import time
from datetime import date as ddate, datetime, timedelta

import akshare as ak

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_PATH = os.path.join(ROOT, "raw_data", "option_vol", "state.json")
OUT_PATH = os.path.join(ROOT, "data", "OPTION_VOL.js")

IV_TARGETS = {"510050": "e50", "510300": "e300", "588000": "kc"}
PCR_SSE_TARGETS = {"510050": "e50", "510300": "e300", "588000": "kc"}
PCR_SZSE_TARGETS = {"159915": "cyb"}
REQUEST_GAP_SEC = 1.2
MAX_SERIES = 252


def _sleep():
    time.sleep(REQUEST_GAP_SEC)


def fetch_atm_iv(yyyymmdd, tries=4):
    """返回 {e50:0.187, e300:..., kc:...} 或 None(数据未出/失败)。"""
    df = None
    for i in range(tries):
        try:
            df = ak.option_risk_indicator_sse(date=yyyymmdd)
            break
        except Exception:
            time.sleep(2 + i * 2)
    if df is None or len(df) == 0:
        return None
    out = {"trade_date": str(df["TRADE_DATE"].iloc[0])}
    ids = df["CONTRACT_ID"].astype(str)
    for prefix, key in IV_TARGETS.items():
        sub = df[ids.str.startswith(prefix)]
        sub = sub[(sub["IMPLC_VOLATLTY"] > 0)
                  & (sub["DELTA_VALUE"].abs().between(0.3, 0.7))]
        ivs = sub["IMPLC_VOLATLTY"].dropna().tolist()
        if not ivs:
            return None  # IV 不全则整日作废(宁缺毋滥)
        out[key] = round(statistics.median(ivs), 4)
    return out


def fetch_pcr_sse(yyyymmdd, tries=3):
    for i in range(tries):
        try:
            df = ak.option_daily_stats_sse(date=yyyymmdd)
            if len(df) == 0:
                return None
            out = {"trade_date": str(df["交易日"].iloc[0])}
            for _, row in df.iterrows():
                key = PCR_SSE_TARGETS.get(str(row["合约标的代码"]))
                if key:
                    out[key] = round(float(row["认沽/认购"]), 2)
            return out if len(out) > 1 else None
        except Exception:
            time.sleep(2 + i * 2)
    return None


def fetch_pcr_szse(yyyymmdd, tries=3):
    for i in range(tries):
        try:
            df = ak.option_daily_stats_szse(date=yyyymmdd)
            if len(df) == 0:
                return None
            out = {}
            for _, row in df.iterrows():
                key = PCR_SZSE_TARGETS.get(str(row["合约标的代码"]))
                if key:
                    call = float(row["认购成交量"])
                    put = float(row["认沽成交量"])
                    out[key] = round(put / call * 100, 2) if call > 0 else None
                    out[key + "_pos"] = round(float(row["认沽/认购持仓比"]), 2)
            return out if out else None
        except Exception:
            time.sleep(2 + i * 2)
    return None


def trade_dates_backfill(n_days):
    cal = ak.tool_trade_date_hist_sina()
    today = ddate.today()
    cutoff = today - timedelta(days=n_days * 2 + 15)
    dates = [d for d in cal["trade_date"] if cutoff <= d <= today]
    return [d.strftime("%Y%m%d") for d in dates[-n_days:]]


def merge_state(state, rec):
    """只增不改: 同日期已有数据且含 IV 则跳过(防回退); IV 缺失的旧记录允许补全。"""
    dates = state.setdefault("dates", {})
    d = rec["d"]
    old = dates.get(d)
    if old and old.get("iv"):
        return False
    dates[d] = rec
    return True


def write_outputs(state):
    dates = state["dates"]
    keys = sorted(dates.keys())[-MAX_SERIES:]
    series = []
    for k in keys:
        r = dates[k]
        series.append({
            "d": k,
            "iv": r.get("iv"),
            "pcr": r.get("pcr"),
        })
    last = dates[keys[-1]] if keys else {}
    payload = {
        "update_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "meta": {
            "window": MAX_SERIES,
            "source": "上交所/深交所官方",
            "iv_method": "ATM |delta|in[0.3,0.7] median",
            "targets": {"e50": "50ETF", "e300": "300ETF",
                        "kc": "科创50", "cyb": "创业板ETF"},
        },
        "latest": {
            "d": keys[-1] if keys else None,
            "iv": last.get("iv"),
            "pcr": last.get("pcr"),
        },
        "series": series,
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    js = "window.OPTION_VOL=" + body + ";\n"
    assert len(js) > 500 and "window.OPTION_VOL" in js, "产物断言失败"
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(js)
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    with open(STATE_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)
    return len(series)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backfill", type=int, default=0,
                    help="回填最近 N 个交易日缺失日期")
    args = ap.parse_args()

    state = {"dates": {}}
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, encoding="utf-8") as f:
            state = json.load(f)

    if args.backfill > 0:
        targets = trade_dates_backfill(args.backfill)
    else:
        # 增量模式: 抓最近 3 个交易日中缺失的日期(自愈漏抓)。
        # 背景: 上交所盘后风险指标偶晚于 16:45 发布, 只抓当天会永久漏掉当日点;
        # existing 过滤 + merge_state 只增不改保证幂等, 已有 IV 的日期不会重抓。
        targets = trade_dates_backfill(3)

    existing = {d for d, r in state.get("dates", {}).items() if r.get("iv")}
    targets = [d for d in targets if d not in existing]
    if not targets:
        print("no new dates to fetch, state has", len(existing), "days")
        write_outputs(state)
        return

    added = 0
    for i, d in enumerate(targets):
        iv = fetch_atm_iv(d)
        if iv is None:
            print(f"[{i+1}/{len(targets)}] {d}: iv empty (holiday/not closed), skip")
            continue
        _sleep()
        pcr_sse = fetch_pcr_sse(d)
        _sleep()
        pcr_szse = fetch_pcr_szse(d)
        pcr = {}
        if pcr_sse:
            pcr.update({k: v for k, v in pcr_sse.items() if k != "trade_date"})
        if pcr_szse:
            pcr.update(pcr_szse)
        rec = {"d": d, "iv": {k: v for k, v in iv.items() if k != "trade_date"},
               "pcr": pcr or None}
        if merge_state(state, rec):
            added += 1
            print(f"[{i+1}/{len(targets)}] {d}: ok "
                  f"iv={rec['iv']} pcr={rec['pcr']}")

    n = write_outputs(state)
    print(f"added {added} days, series now {n} -> {OUT_PATH}")


if __name__ == "__main__":
    main()
