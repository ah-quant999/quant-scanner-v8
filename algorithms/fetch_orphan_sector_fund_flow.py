#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v8 孤儿模块 SECTOR_FUND_FLOW_TREND：板块资金流趋势（5/10/20/60 日滚动累计）

2026-08-02 从 v6 fetch_sector_fund_flow.py 移植，路径适配 v8 raw_data，去 fetch_logger 依赖。
原 fetch_sector_fund_flow.py 在 stock-scanner 仓（1200+ 行，含多源降级与历史累加），本仓聚焦保留
全部成熟逻辑（akshare 主源 + neodata/同花顺/westock 多源降级 + 历史累加 + carry-forward），仅改：
  - OUTPUT  → raw_data/sector_fund_flow_trend.json
  - HISTORY → raw_data/sector_fund_flow_history.json（放 raw_data，既不被 cloud_fetch 按类别清空，
              又随 api_push_raw 自动持久化到 main，跨运行/跨机器一致）
  - net_10d / trend_10d 富集：原由 sync_v6_to_v8._enrich_sector_fund_flow_trend 负责，现移入原生 fetcher
  - V6 历史预热种子：首次运行若 raw_data 历史缺失，从 V6_DATA 复制，避免趋势从零冷启动
  - 修复 v6 潜在 bug：load_westock_items 用到 io.open 但顶部未 import io

用法：python algorithms/fetch_orphan_sector_fund_flow.py
输出：raw_data/sector_fund_flow_trend.json  (+ raw_data/sector_fund_flow_history.json 累加器)
"""

import json
import os
import re
import time
import io
from datetime import datetime, timedelta
import requests
import sys
import subprocess

try:
    import akshare as ak
except ImportError:
    print("❌ akshare 未安装，将使用模拟数据")
    ak = None

# ── v8 路径：向上两级到仓根 + raw_data/ ──
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY_FILE = os.path.join(ROOT, "raw_data", "sector_fund_flow_history.json")
OUTPUT_FILE = os.path.join(ROOT, "raw_data", "sector_fund_flow_trend.json")
BASE_DIR = ROOT  # 兼容 v6 代码里 BASE_DIR 派生路径（.neodata_token / westock 缓存）
V6_DATA_DIR = os.environ.get("V6_DATA_DIR", r"\E:\workspace\quant-scanner-v8\raw_data")

# 板块代码模式（东方财富内部编码 pt02xxxx / pt01xxxx），不应作为板块名称存入历史
_INVALID_SECTOR_CODE_RE = re.compile(r"^pt\d+[A-Za-z0-9]+$")


def is_valid_sector_name(name):
    """校验板块名称：过滤空值、纯代码、疑似内部编码"""
    if not name or not isinstance(name, str):
        return False
    name = name.strip()
    if not name:
        return False
    if _INVALID_SECTOR_CODE_RE.match(name):
        return False
    return True


# ──────────────────────────────────────────────────────────────
# 腾讯自选股(westock) 第三数据源 — 独立于东财(akshare) + 腾讯 neodata 的冗余管线
# 通过 subprocess 调用 fetch_sector_fund_flow_westock.py 解析 markdown 表格。
# v8 仓未内置该拉取器 → refresh_westock_cache 自动跳过（优雅降级）。
# ──────────────────────────────────────────────────────────────
WESTOCK_CACHE = os.path.join(ROOT, "raw_data", "sector_fund_flow_westock.json")
WESTOCK_PULLER = os.path.join(ROOT, "algorithms", "fetch_sector_fund_flow_westock.py")
WESTOCK_MAX_AGE_MIN = 30   # 缓存新鲜窗口（分钟）
WESTOCK_MAX_STALE_H = 18   # 超过此陈旧时长直接弃用缓存


def _westock_cache_fresh(path, max_age_min=WESTOCK_MAX_AGE_MIN):
    """判断 westock 缓存是否新鲜（存在且在有效期）"""
    if not os.path.exists(path):
        return False
    age_min = (time.time() - os.path.getmtime(path)) / 60.0
    return age_min <= max_age_min


def refresh_westock_cache():
    """缓存缺失或超龄时，调用独立拉取器刷新 westock 板块资金缓存（失败静默）。"""
    try:
        if _westock_cache_fresh(WESTOCK_CACHE):
            return
        print("  🔄 刷新腾讯自选股(westock)板块资金缓存...")
        if not os.path.exists(WESTOCK_PULLER):
            print("    ⚠️ 未找到 westock 拉取器，跳过")
            return
        env = dict(os.environ)
        proc = subprocess.run(
            [sys.executable, WESTOCK_PULLER],
            cwd=ROOT, capture_output=True, text=True,
            timeout=240, env=env,
        )
        if proc.returncode != 0:
            print(f"    ⚠️ westock 拉取器返回非零: {proc.returncode}")
            return
        if os.path.exists(WESTOCK_CACHE):
            print("    ✅ westock 缓存已刷新")
        else:
            print("    ⚠️ westock 缓存未生成")
    except Exception as e:
        print(f"  ⚠️ westock 缓存刷新异常: {e}")


def load_westock_items():
    """读取 westock 缓存；超期 18h 直接弃用。"""
    try:
        if not os.path.exists(WESTOCK_CACHE):
            return []
        age_h = (time.time() - os.path.getmtime(WESTOCK_CACHE)) / 3600.0
        if age_h > WESTOCK_MAX_STALE_H:
            print(f"  ⚠️ westock 缓存已陈旧({age_h:.1f}h)，弃用")
            return []
        with io.open(WESTOCK_CACHE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("items", [])
    except Exception:
        return []


def _seed_history_from_v6():
    """首次运行预热：若 raw_data 历史缺失，从 V6_DATA 复制，避免趋势从零冷启动。"""
    if os.path.exists(HISTORY_FILE):
        return
    src = os.path.join(V6_DATA_DIR, "sector_fund_flow_history.json")
    if os.path.exists(src):
        try:
            import shutil
            os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
            shutil.copy2(src, HISTORY_FILE)
            print(f"  🌱 V6 历史预热种子：复制 {src} → {HISTORY_FILE}")
        except Exception as e:
            print(f"  ⚠️ V6 历史种子复制失败: {e}")


def load_history():
    """加载历史数据（带损坏保护：解析失败则从 .bak 恢复）"""
    _seed_history_from_v6()
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and data:
                return data
            raise ValueError("empty or invalid format")
        except Exception as e:
            print(f"  ⚠️ [历史] 加载失败({e})，尝试.bak恢复")
            bak = HISTORY_FILE + ".bak"
            if os.path.exists(bak):
                try:
                    with open(bak, "r", encoding="utf-8") as f:
                        print(f"  ↩️ 从 {bak} 恢复历史")
                        return json.load(f)
                except Exception:
                    pass
    return {}


def save_history(history):
    """保存历史数据（只保留最近60天，带防清空保护）"""
    os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
    # ── 防清空保护 ──
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                old = json.load(f)
            old_max = max((len(v) for v in old.values()), default=0)
            new_max = max((len(v) for v in history.values()), default=0)
            if old_max >= 10 and new_max <= 2:
                print(f"  🛑 [历史防清空] 拒绝保存：旧最大{old_max}天→新{new_max}天，保留旧文件")
                return
        except Exception:
            pass
    # 备份当前版本
    if os.path.exists(HISTORY_FILE):
        try:
            import shutil
            shutil.copy2(HISTORY_FILE, HISTORY_FILE + ".bak")
        except Exception:
            pass
    for name in history:
        history[name] = history[name][-60:]
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def _carry_forward_history(today):
    """全源失败时：对已有历史的板块沿用上次净额追加今日（carry-forward，已标记不计入趋势）。"""
    history = load_history()
    cf = 0
    for name in list(history.keys()):
        hist = history[name]
        if not hist:
            continue
        last_net = hist[-1].get("net", 0)
        carried_entry = {"date": today, "net": last_net, "carried": True}
        if hist and hist[-1].get("date") == today:
            hist[-1] = carried_entry
        else:
            hist.append(carried_entry)
            history[name] = hist[-60:]
        cf += 1
    if cf:
        save_history(history)
        print(f"  🔄 [历史carry-forward] {cf} 个板块沿用上次净额追加今日（已标记 carried）")


def calc_consecutive_days(records):
    """计算连续流入/流出天数"""
    if not records:
        return 0, "neutral"
    days = 0
    trend = None
    for record in reversed(records):
        net = record["net"]
        if trend is None:
            if net > 0:
                trend = "in"
            elif net < 0:
                trend = "out"
            else:
                return 0, "neutral"
            days = 1
        else:
            if trend == "in" and net > 0:
                days += 1
            elif trend == "out" and net < 0:
                days += 1
            else:
                break
    return days, trend


# ═══════════════════════════════════════════════════════════════════════════
# 🔴 2026-09-29 二修（主人令：「这4个的金额确定没错？修很多次了，能靠谱一点吗」）
#
# 为什么还要二修：当天 13:59 的「一修」只给 P0 块的 net_5d / net_20d 加了 _span_ok，
#   但**卡片实际取数的候选池块用的是另一套 _real_n（零校验）**，60 日分支也没加 ⇒ 守卫形同虚设。
# 实测实锤（真实 history 复现，分毫吻合卡面数字）：
#   数据中心(AIDC) 5d = 459.69+459.69+347.97+208.33+57.05 = +1532.73 亿，
#   而这 5 条记录横跨 09-07 → 09-29 共 **22 个自然日**（且 459.69 被重复计两次）。
#   同型：5G +1393.50 / CPO +1061.30 / 人民币贬值受益 +1051.96 / 汽车电子 +915.62 / 新能源汽车 +660.15。
#
# 根治口径：**「N 日累计」只允许有唯一实现**，所有稀疏求和点一律走 _hist_window()；
#   跨度超限即拒绝出数（宁空勿假 —— 前端自然隐藏该板块，而不是显示一个假的天文数字）。
#   跨度上限按**实际条数 k** 计算（≈1.6k，含周末/节假日余量），而非按窗口名字，
#   这样「有几天出几天」的旧设计（如 60 日实 45 天）仍被保留、但稀疏冒充被彻底封死。
# ═══════════════════════════════════════════════════════════════════════════
_DAYS_MIN = {5: 5, 10: 8, 20: 8, 60: 5}   # 各窗口出数所需最少真实条数（沿用原阈值，不缩覆盖）


def _cal_cap(k):
    """k 条记录允许的最大自然日跨度（≈1.6k，含周末/节假日余量；下限 10 天）。"""
    if k <= 0:
        return 0
    return max(10, int(k * 1.6) + 4)


def _hist_window(hist, n):
    """从本地 history 取「最近 n 条真实记录」累加，并**强制校验自然日跨度**。

    返回 (累计值, 实际天数)；条数不足 / 跨度超限 / 日期异常 ⇒ (None, None)。
    为什么必须卡跨度：history 只记「板块上榜日」，稀疏记录求和 ≠ N 日累计
    （曾致数据中心(AIDC)「5日」被算成 +1532.73 亿，真值是另一个数量级）。
    """
    real = [x for x in (hist or []) if not x.get("carried")]
    k = min(n, len(real))
    if k < _DAYS_MIN.get(n, n):
        return None, None
    seg = real[-k:]
    try:
        d0 = datetime.strptime(str(seg[0].get("date", "")), "%Y-%m-%d")
        d1 = datetime.strptime(str(seg[-1].get("date", "")), "%Y-%m-%d")
    except Exception:
        return None, None
    if (d1 - d0).days > _cal_cap(k):
        return None, None
    return round(sum(x.get("net", 0) for x in seg), 2), k


def _try_stock_fund_flow(flow_type):
    """兼容 akshare 新旧版 API（行业/概念资金流）"""
    if flow_type == "industry":
        try:
            return ak.stock_fund_flow_industry()
        except Exception:
            pass
        try:
            return ak.stock_board_industry_flow_em(symbol="今日")
        except Exception:
            return None
    elif flow_type == "concept":
        try:
            return ak.stock_fund_flow_concept()
        except Exception:
            pass
        try:
            return ak.stock_concept_fund_flow_hist() if hasattr(ak, 'stock_concept_fund_flow_hist') else None
        except Exception:
            pass
        try:
            return ak.stock_board_concept_flow_em(symbol="今日")
        except Exception:
            return None
    return None


def fetch_with_retry(func, max_retries=3, delay=2):
    """带重试的抓取函数"""
    for i in range(max_retries):
        try:
            return func()
        except Exception as e:
            if i < max_retries - 1:
                print(f"  ⚠️ 重试 {i+1}/{max_retries}: {e}")
                time.sleep(delay)
            else:
                raise e


def fetch_neodata_5d20d_supplement(sector_names):
    """用 neodata 接口补充 5日/20日累计净流入（返回失败就保持为0，绝不造假）"""
    import requests as req
    import time as tm

    alt_paths = [
        os.path.join(BASE_DIR, ".neodata_token"),
        "E:/WorkBuddy/resources/app.asar.unpacked/resources/builtin-skills/.neodata_token",
        os.path.expanduser("~/.workbuddy/.neodata_token"),
    ]
    token = None
    for tp in alt_paths:
        if os.path.exists(tp):
            try:
                with open(tp, "r") as f:
                    cache = json.load(f)
                    t = cache.get("token")
                    if t:
                        token = t
                        break
            except Exception:
                continue

    if not token:
        print("  ℹ️ neodata token 文件缺失或格式错误，跳过5d/20d补充")
        return {}

    def _call_neodata(query_desc, query_text):
        try:
            resp = req.post(
                "https://copilot.tencent.com/agenttool/v1/neodata",
                json={"query": query_text, "channel": "neodata", "sub_channel": "workbuddy"},
                headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
                timeout=30
            )
            if resp.status_code != 200:
                print(f"    ❌ {query_desc} HTTP {resp.status_code}")
                return []
            data = resp.json()
            if not data.get("suc"):
                return []
            api_recall = data.get("data", {}).get("apiData", {}).get("apiRecall", [])
            results = []
            for item in api_recall:
                if item.get("type") != "板块当日资金主力统计":
                    continue
                content = item.get("content", "")
                for line in content.strip().split("\n"):
                    cols = [c.strip() for c in line.split("|")]
                    if len(cols) < 15:
                        continue
                    hdr_keywords = ["近N天数据", "板块名称", "板块代码", ":---:"]
                    if any(k in cols[2] for k in hdr_keywords):
                        continue
                    name = cols[5]
                    if not is_valid_sector_name(name):
                        continue
                    try:
                        net_wan = float(cols[12])
                        net5_wan = float(cols[13]) if cols[13] else 0
                        net20_wan = float(cols[14]) if cols[14] else 0
                    except (ValueError, TypeError):
                        continue
                    results.append({
                        "name": name,
                        "net": round(net_wan / 10000, 2),
                        "net_5d": round(net5_wan / 10000, 2),
                        "net_20d": round(net20_wan / 10000, 2),
                    })
            filtered = []
            for r in results:
                n5 = r.get("net_5d", 0)
                n20 = r.get("net_20d", 0)
                if n5 != 0 and n20 != 0 and abs(n5 - n20) < 0.1:
                    continue
                filtered.append(r)
            results = filtered
            print(f"    ✓ {query_desc}: {len(results)}只板块")
            return results
        except Exception as e:
            print(f"    ❌ {query_desc}: {e}")
            return []

    print("  🔍 [补充] 调用 neodata 获取5日/20日累计...")
    inflow_list = _call_neodata("当日流入TOP10(含5d/20d)", "今日A股行业板块和概念板块主力资金净流入TOP10，包含近5日和近20日累计净流入")
    outflow_list = _call_neodata("当日流出TOP10(含5d/20d)", "今日A股行业板块和概念板块主力资金净流出TOP10，包含近5日和近20日累计净流入")

    supplement = {}
    for item in inflow_list + outflow_list:
        name = item["name"]
        if name not in supplement or abs(item.get("net", 0)) > abs(supplement[name].get("net", 0)):
            supplement[name] = {
                "net_5d": item.get("net_5d", 0),
                "net_20d": item.get("net_20d", 0),
            }
    matched = sum(1 for n in sector_names if n in supplement)
    print(f"  ✅ neodata 补充: 匹配到 {matched}/{len(sector_names)} 个板块的5d/20d数据")
    return supplement


def fetch_akshare_ths_5d20d_backup(sector_names):
    """neodata 不可用时的备用方案：同花顺行业指数历史(涨跌幅) + 东财当日资金流估算（标注 source）"""
    import akshare as ak_mod
    result = {}
    try:
        industry_list = None
        concept_list = None
        for retry in range(3):
            try:
                industry_list = ak_mod.stock_board_industry_name_ths()
                break
            except Exception:
                if retry < 2:
                    time.sleep(3)
                else:
                    raise
        for retry in range(3):
            try:
                concept_list = ak_mod.stock_board_concept_name_ths()
                break
            except Exception:
                if retry < 2:
                    time.sleep(3)
                else:
                    concept_list = None
        ths_data = {}
        count = 0
        max_ind = min(25, len(industry_list) if industry_list is not None else 0)
        for idx, row in (industry_list.head(max_ind) if industry_list is not None else []).iterrows():
            name = str(row.get("name", "")).strip()
            if name not in sector_names:
                continue
            try:
                df = ak_mod.stock_board_industry_index_ths(
                    symbol=name,
                    start_date=(datetime.now() - timedelta(days=70)).strftime("%Y%m%d"),
                    end_date=datetime.now().strftime("%Y%m%d")
                )
                if len(df) >= 5:
                    ths_data[name] = df
                    count += 1
            except Exception:
                pass
        max_con = min(25, len(concept_list) if concept_list is not None else 0)
        for idx, row in (concept_list.head(max_con) if concept_list is not None else []).iterrows():
            name = str(row.get("name", "")).strip()
            if name not in sector_names or name in ths_data:
                continue
            try:
                df = ak_mod.stock_board_concept_index_ths(
                    symbol=name,
                    start_date=(datetime.now() - timedelta(days=70)).strftime("%Y%m%d"),
                    end_date=datetime.now().strftime("%Y%m%d")
                )
                if len(df) >= 5:
                    ths_data[name] = df
                    count += 1
            except Exception:
                pass
        print(f"  ✅ [备用] 同花顺: 获取到 {count} 个板块历史数据(行业+概念)")
        for name, df in ths_data.items():
            if len(df) < 3:
                continue
            df = df.sort_values("日期")
            if len(df) >= 5:
                recent_5 = df.tail(5)
                vol_5_yi = recent_5["成交额"].sum() / 1e8
                pct_5 = (recent_5.iloc[-1]["收盘价"] / recent_5.iloc[0]["开盘价"] - 1) * 100
                net_5d_est = round(vol_5_yi * pct_5 / 100, 2)
            else:
                net_5d_est = 0
            if len(df) >= 10:
                recent_10 = df.tail(10)
                vol_10_yi = recent_10["成交额"].sum() / 1e8
                pct_10 = (recent_10.iloc[-1]["收盘价"] / recent_10.iloc[0]["开盘价"] - 1) * 100
                net_10d_est = round(vol_10_yi * pct_10 / 100, 2)
            else:
                net_10d_est = 0
            if len(df) >= 20:
                recent_20 = df.tail(20)
                vol_20_yi = recent_20["成交额"].sum() / 1e8
                pct_20 = (recent_20.iloc[-1]["收盘价"] / recent_20.iloc[0]["开盘价"] - 1) * 100
                net_20d_est = round(vol_20_yi * pct_20 / 100, 2)
            else:
                net_20d_est = 0
            # 🛡 2026-08-19 主人令一劳永逸修复：net_60d 用尽同花顺历史窗口（最多约 50 交易日），
            #   不足 60 也出数并标注实N天，避免 60日 列永远「暂无数据」。
            recent_60 = df.tail(60) if len(df) >= 60 else df
            vol_60_yi = recent_60["成交额"].sum() / 1e8
            pct_60 = (recent_60.iloc[-1]["收盘价"] / recent_60.iloc[0]["开盘价"] - 1) * 100
            net_60d_est = round(vol_60_yi * pct_60 / 100, 2) if len(df) >= 10 else None
            net_10d_days = len(recent_10) if len(df) >= 10 else len(df)
            net_60d_days = len(recent_60)
            MAX_REASONABLE = 5000.0
            # 🛡 2026-08-27 主人令（资金验证60日夸张根因）：估算公式 vol×pct/100 对
            #   大成交额板块（如电力）严重失真——60日成交额巨大，即使小涨跌也得出上千亿。
            #   增加「量级」单重闸门（放宽版）：只杀 >20 倍的极端异常值；
            #   方向不再限制（60日与20日反向属正常市场行为，不应置0导致全空）。
            _mag_ok = (net_60d_est is None or net_60d_est == 0 or net_20d_est == 0
                       or abs(net_60d_est) <= abs(net_20d_est) * 20)
            if net_60d_est is not None and not _mag_ok:
                print(f"    ⚠️ {name}: 60日估算失真({net_60d_est}亿 vs 20日{net_20d_est}亿) → 置0")
                net_60d_est = 0
            if net_5d_est and abs(net_5d_est) > MAX_REASONABLE:
                net_5d_est = 0
            if net_10d_est and abs(net_10d_est) > MAX_REASONABLE:
                net_10d_est = 0
            if net_20d_est and abs(net_20d_est) > MAX_REASONABLE:
                net_20d_est = 0
            if net_60d_est is not None and abs(net_60d_est) > MAX_REASONABLE:
                net_60d_est = 0
            result[name] = {
                "net_5d": net_5d_est,
                "net_10d": net_10d_est,
                "net_20d": net_20d_est,
                "net_60d": net_60d_est,
                "net_10d_days": net_10d_days if net_10d_est != 0 else None,
                "net_60d_days": net_60d_days if net_60d_est is not None else None,
                "source": "同花顺估算"
            }
        matched = sum(1 for n in sector_names if n in result)
        print(f"  ✅ [备用] 同花顺估算: 匹配到 {matched}/{len(sector_names)} 个板块")
    except Exception as e:
        print(f"  ⚠️ [备用] 同花顺方案也失败: {e}")
    return result


def _fetch_akshare_real_5d20d(top_list):
    """用akshare真实历史资金流接口获取5日/10日/20日/60日精确累计（快速失败模式）"""
    import akshare as ak_mod
    result = {}
    start_20d = (datetime.now() - timedelta(days=90)).strftime("%Y%m%d")
    end_d = datetime.now().strftime("%Y%m%d")
    # 2026-08-20 扩容: 从 top10 扩到 top30，提高真实数据源覆盖率
    sorted_items = sorted(top_list, key=lambda x: abs(x.get("net", 0)), reverse=True)[:30]
    total_ok = 0
    server_down = False
    for idx, item in enumerate(sorted_items):
        if server_down:
            continue
        name = item["name"]
        stype = item.get("type", "概念")
        func = (ak_mod.stock_board_industry_hist_em if stype == "行业"
                else ak_mod.stock_board_concept_hist_em)
        try:
            df = func(symbol=name, start_date=start_20d, end_date=end_d)
            if df is not None and len(df) >= 2:
                net_col = None
                for c in ["净额", "主力净流入"]:
                    if c in df.columns:
                        net_col = c
                        break
                if net_col and len(df) >= 2:
                    nets = [float(x) / 1e8 for x in df[net_col].astype(float).tolist()]
                    if len(nets) >= 5:
                        net_5d = round(sum(nets[-5:]), 2)
                        net_10d = round(sum(nets[-10:]), 2) if len(nets) >= 10 else None
                        net_20d = round(sum(nets[-20:]), 2) if len(nets) >= 20 else None
                        net_60d = round(sum(nets[-60:]), 2) if len(nets) >= 60 else None
                        result[name] = {"net_5d": net_5d, "net_10d": net_10d,
                                        "net_20d": net_20d, "net_60d": net_60d}
                        total_ok += 1
                        print(f"    ✓ [{idx+1}/{len(sorted_items)}] {name}: 5d={net_5d}亿 10d={net_10d}亿 20d={net_20d}亿 60d={net_60d}亿")
        except Exception as e:
            err_name = type(e).__name__
            if "Connection" in err_name or "Timeout" in err_name or "Remote" in str(e):
                server_down = True
                print(f"    ✗ [{idx+1}] {name}: {err_name}(服务器不可用，跳过剩余)")
            else:
                print(f"    ✗ [{idx+1}] {name}: {err_name}")
        time.sleep(0.2)
    print(f"    ══ akshare真实历史: 成功{total_ok}/查询{min(10,len(sorted_items))}" + (" [服务器不可用]" if server_down else ""))
    return result


# ═══ 2026-09-29 一劳永逸（主人令·「资金净额趋势卡 之前几千亿/现在几十亿，还与真值方向相反」）═══
# 根因（实测实锤）：P0 本地累加把「最近 N 条稀疏记录」硬标成「N日」——
#   history 只记「板块上榜日」（main 里仅 top_list 板块 append），猪肉 5 条记录横跨 40 天被标「5日」；
#   汽车整车 20 条稀疏记录求和 +65.21 硬标「20日」，而东财官方真值 20日 = -13.74（方向相反）。
# 根治：以东财官方 per-board 资金流日K（push2his fflow/daykline）为唯一真源，
#   严格按「最后 N 个交易日」求和，*_days 写真实窗口天数；稀疏记录从此无权出数（见 P0 连续性闸门）。
EM_FFLOW_HOSTS = ["http://push2his.eastmoney.com", "https://push2his.eastmoney.com"]
# 🟢 2026-09-29：板块名→BK 代码映射改用 searchapi suggest（clist 的 push2/push2delay 在本机/代理环境
#   被 RemoteDisconnected 彻底阻断；searchapi 经实测可达，返回 Classify=BK 的板块 Code）。
EM_SEARCH_HOSTS = ["https://searchapi.eastmoney.com", "http://searchapi.eastmoney.com"]
# 🟢 2026-12-16：板块实时主力净额（push2delay clist 通道）多 host 轮换池。
#   云端/代理环境下单 host 常被重置 ⇒ 与 _em_get_json（trust_env=False 直连）配套轮询。
EM_REALTIME_HOSTS = ["https://push2delay.eastmoney.com", "https://push2.eastmoney.com",
                     "https://82.push2.eastmoney.com"]
EM_SEARCH_TOKEN = "D43BF722C8E5ADC0ACEED19C09C0610F"
# 🟢 2026-09-29：本仓内部板块名 ↔ 东财标准板块名 别名（东财无完全同名，需映射才能取真源日K）。
#   中船系等为派生板块，东财无对应 → 显式 None，直接回退本地闸门（宁空勿假）。
EM_BK_NAME_ALIAS = {
    "石油加工贸易": "石油石化",
    "煤炭开采加工": "煤炭",
    "证券": "证券Ⅱ",
    "中船系": None,
    # 🟢 2026-09-29 二修：让「资金净额趋势卡」被诟病的 6 个板块取到东财官方日K真源
    #   （内部名与东财标准名不一致 → searchapi 精确匹配失败 → 全走本地稀疏累加 → 假天文数）。
    #   下方 BK 码经 searchapi 实测确认。
    "数据中心(AIDC)": "数据中心",          # BK0922
    "5G": "5G概念",                        # BK0714
    "共封装光学(CPO)": "CPO概念",           # BK1128
    "人民币贬值受益": "贬值受益",           # BK0812
    "汽车电子": "汽车电子电气系统",         # BK1529
    "新能源汽车": "新能源车",               # BK0900
}
_BK_CODE_CACHE_FILE = os.path.join(ROOT, "raw_data", "sector_bk_codes.json")


def _em_get_json(url, timeout=15, tries=2):
    last = None
    # 🟢 2026-09-29：trust_env=False 强制直连——本机/部分环境系统代理(127.0.0.1:xxxx)会把
    #   push2/push2his 劫持成 ProxyError 或返回假 200 空 data，urllib 直连则正常（实测）。
    _s = requests.Session()
    _s.trust_env = False
    for _i in range(tries):
        try:
            rq = _s.get(url, timeout=timeout, headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                "Referer": "https://data.eastmoney.com/",
            })
            return rq.json()
        except Exception as _e:
            last = _e
            time.sleep(1)
    raise last


def _load_bk_code_map():
    try:
        with open(_BK_CODE_CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save_bk_code_map(m):
    try:
        with open(_BK_CODE_CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(m, f, ensure_ascii=False)
    except Exception:
        pass


def _em_bk_code(name):
    """板块名 → 东财 BK 代码。clist(push2) 在代理环境被 RemoteDisconnected 阻断，
    改用 searchapi suggest（已实测可达）取 Classify=BK 的板块 Code；结果缓存到
    raw_data/sector_bk_codes.json（跨运行零重复拉取）。失败返回 None → 该板块回退本地闸门累加。"""
    m = _load_bk_code_map()
    if name in m:
        return m[name]
    # 别名：本仓内部名 → 东财标准名（None 表示东财无对应，直接回退）
    alias = EM_BK_NAME_ALIAS.get(name, name)
    if alias is None:
        return None
    got = False
    for host in EM_SEARCH_HOSTS:
        try:
            u = (f"{host}/api/suggest/get?input={requests.utils.quote(alias)}"
                 f"&type=14&token={EM_SEARCH_TOKEN}&count=10&refer=web")
            j = _em_get_json(u, timeout=15, tries=2)
            arr = ((j.get("QuotationCodeTable") or {}).get("Data") or [])
            for it in arr:
                if (str(it.get("Classify")) == "BK" or str(it.get("SecurityType")) == "9") \
                        and str(it.get("Name", "")).strip() == alias:
                    code = str(it.get("Code", "")).strip()
                    if code:
                        m[name] = code
                        got = True
                        break
            if got:
                break
        except Exception:
            continue
    if got:
        _save_bk_code_map(m)
        return m.get(name)
    print(f"  ⚠️ [BK映射] 未找到东财代码: {name}（回退本地闸门累加）")
    return None


def fetch_em_fflow_windows(top_list, max_n=60):
    """东财官方日K真源：严格按「最后 N 个交易日」求和 5/10/20/60 日窗口。
    返回 {name: {net_5d, net_5d_days, net_10d, ..., net_60d_days, source}}；失败的板块不进结果。
    截止口径：CST 15:00 前视为未收盘 → 排除当日盘中行；15:00 后含当日收盘行。"""
    result = {}
    now_cst = datetime.utcnow() + timedelta(hours=8)  # runner 是 UTC，显式 +8（铁律5）
    today_str = now_cst.strftime("%Y-%m-%d")
    include_today = now_cst.hour >= 15
    items = sorted(top_list, key=lambda x: abs(x.get("net", 0)), reverse=True)[:max_n]
    ok_cnt = 0
    for item in items:
        name = item.get("name")
        if not is_valid_sector_name(name):
            continue
        bk = _em_bk_code(name)
        if not bk:
            continue
        rows = None
        for host in EM_FFLOW_HOSTS:
            try:
                u = (f"{host}/api/qt/stock/fflow/daykline/get?lmt=0&klt=101"
                     f"&fields1=f1,f2,f3,f7"
                     f"&fields2=f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61,f62,f63,f64,f65"
                     f"&secid=90.{bk}")
                kl = (_em_get_json(u).get("data") or {}).get("klines") or []
                rows = [(k.split(",")[0], float(k.split(",")[1]) / 1e8) for k in kl]
                break
            except Exception:
                continue
        if not rows:
            continue
        while rows and rows[-1][0] == today_str and not include_today:
            rows = rows[:-1]  # 盘中/盘前运行：当日行未收盘，剔除，窗口止于上一收盘日
        if len(rows) < 5:
            continue
        ent = {}
        for n in (5, 10, 20, 60):
            if len(rows) >= n:
                ent[f"net_{n}d"] = round(sum(v for _, v in rows[-n:]), 2)
                ent[f"net_{n}d_days"] = n
        if not ent:
            continue
        ent["source"] = "东财日K"
        result[name] = ent
        ok_cnt += 1
        time.sleep(0.15)
    print(f"  🟢 [EM日K真源] 严格窗口累计: 成功 {ok_cnt}/{len(items)} 板块")
    return result



def _load_intraday_snapshot(max_age_days=2):
    """🛡 2026-10-20 一劳永逸（主人令「没修好啊」）：intraday 盘中快照回落源。

    raw_data/sector_fund_flow_intraday.json 由 cloud_fetch 链（中国 IP）产出，是真数据
    （10-19 当日 17 个快照、末次 14:56、主力净额真实）。算法链在云端跑时东财实时源全挂，
    旧逻辑直接 data_type=empty、主区全空 ⇒ 卡面「暂无」而趋势区有真数据。
    返回 (date, time, in_list, out_list)；无文件/太旧/无快照 ⇒ None（宁空勿假）。
    """
    p = os.path.join(ROOT, "raw_data", "sector_fund_flow_intraday.json")
    try:
        with open(p, "r", encoding="utf-8") as f:
            d = json.load(f)
        snaps = d.get("snapshots") or []
        if not snaps:
            return None
        idate = str(d.get("date") or "")
        try:
            dd = datetime.strptime(idate, "%Y-%m-%d")
            if abs((datetime.now() - dd).days) > max_age_days:
                print(f"  ⚠️ [回落] intraday 快照过旧({idate})，弃用")
                return None
        except Exception:
            return None
        # 🛡 2026-11-16 主人令「标注真实交易日」：intraday_snapshot.py 用运行日打 date，
        #   周末/节假日误跑时把周五真实盘中数据打成周六戳（实证 11-14 周六 09:29）。
        #   这里按 UTC+8 日历把周六/周日归属日回退到紧邻周五——只改展示用 date，
        #   快照数值(sectors_in/out)、时刻(time) 一律不动，绝不伪造数据。
        if dd.weekday() >= 5:  # 5=周六 6=周日
            _fri = dd - timedelta(days=(dd.weekday() - 4))
            _fair = _fri.strftime("%Y-%m-%d")
            print(f"  🗓 [回落] 快照 date={idate}({['周一','周二','周三','周四','周五','周六','周日'][dd.weekday()]})"
                  f" 系周末运行日戳 ⇒ 归属交易日规范为 {_fair}（数值不变）")
            idate = _fair
        last = snaps[-1]
        return (idate, last.get("time") or "", last.get("sectors_in") or [], last.get("sectors_out") or [])
    except Exception:
        return None

def fetch_from_neodata():
    """使用 NeoData 接口获取板块资金流向（备选数据源）"""
    import requests as req
    import re
    import time as tm

    token = None
    alt_paths = [
        os.path.join(BASE_DIR, ".neodata_token"),
        "E:/WorkBuddy/resources/app.asar.unpacked/resources/builtin-skills/.neodata_token",
        os.path.expanduser("~/.workbuddy/.neodata_token"),
    ]
    for tp in alt_paths:
        if os.path.exists(tp):
            try:
                with open(tp, "r") as f:
                    cache = json.load(f)
                    t = cache.get("token")
                    if t:
                        token = t
                        break
            except Exception:
                continue

    if not token:
        print("  ℹ️ neodata token 文件缺失或格式错误，已跳过")
        return []

    def _parse_neodata_response(api_recall):
        results = []
        seen_local = set()
        for item in api_recall:
            if item.get("type") != "板块当日资金主力统计":
                continue
            content = item.get("content", "")
            for line in content.strip().split("\n"):
                cols = [c.strip() for c in line.split("|")]
                if len(cols) < 15:
                    continue
                hdr_keywords = ["近N天数据", "板块名称", "板块代码", ":---:"]
                if any(k in cols[2] for k in hdr_keywords):
                    continue
                pt_type = cols[1]
                name = cols[5]
                if not is_valid_sector_name(name):
                    continue
                try:
                    net_wan = float(cols[12])
                    net5_wan = float(cols[13]) if cols[13] else 0
                    net20_wan = float(cols[14]) if cols[14] else 0
                except (ValueError, TypeError):
                    continue
                net_yi = round(net_wan / 10000, 2)
                net5_yi = round(net5_wan / 10000, 2)
                net20_yi = round(net20_wan / 10000, 2)
                if net5_yi != 0 and net20_yi != 0 and abs(net5_yi - net20_yi) < 0.1:
                    continue
                if name and net_yi != 0 and name not in seen_local:
                    seen_local.add(name)
                    results.append({
                        "name": name,
                        "net": net_yi,
                        "net_5d": net5_yi,
                        "net_20d": net20_yi,
                        "type": "行业" if "行业" in pt_type else "概念"
                    })
        return results

    def _call_neodata(query_desc, query_text):
        try:
            resp = req.post(
                "https://copilot.tencent.com/agenttool/v1/neodata",
                json={"query": query_text, "channel": "neodata", "sub_channel": "workbuddy"},
                headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
                timeout=30
            )
            if resp.status_code != 200:
                return []
            data = resp.json()
            if not data.get("suc"):
                return []
            api_recall = data.get("data", {}).get("apiData", {}).get("apiRecall", [])
            return _parse_neodata_response(api_recall)
        except Exception:
            return []

    inflow_list = _call_neodata("当日流入TOP10", "今日A股行业板块和概念板块主力资金净流入TOP10，按净流入降序")
    outflow_list = _call_neodata("当日流出TOP10", "今日A股行业板块和概念板块主力资金净流出TOP10，按净流出降序")
    trend20_list = _call_neodata("近20日净流入TOP10", "近20个交易日A股行业板块和概念板块主力资金净流入TOP10，按净流入降序")
    trend20_out = _call_neodata("近20日净流出TOP10", "近20个交易日A股行业板块和概念板块主力资金净流出TOP10，按净流出降序")

    seen = set()
    top_list = []
    for item in inflow_list + outflow_list + trend20_list + trend20_out:
        if item["name"] not in seen:
            seen.add(item["name"])
            top_list.append(item)
    if top_list:
        top_list.sort(key=lambda x: x["net"], reverse=True)
        in_cnt = sum(1 for x in top_list if x["net"] > 0)
        out_cnt = sum(1 for x in top_list if x["net"] < 0)
        print(f"  ✅ neodata 汇总: {len(top_list)}只板块（流入{in_cnt} 流出{out_cnt}）")
        return top_list
    return []


# 🛡 2026-12-07 主人令：申万一级 31 行业白名单（与 gen_market_brief._SW_LV1_NAMES 同源，
#   两处改必同步）。用途：从全量板块池里筛出一级行业，供「行业资金·净额(31)」直接求和。
SW31_NAMES = {
    "农林牧渔", "基础化工", "钢铁", "有色金属", "电子", "家用电器", "食品饮料", "纺织服饰",
    "轻工制造", "医药生物", "公用事业", "交通运输", "房地产", "商贸零售", "社会服务", "综合",
    "建筑材料", "建筑装饰", "电力设备", "机械设备", "国防军工", "汽车", "美容护理", "石油石化",
    "煤炭", "环保", "传媒", "计算机", "通信", "银行", "非银金融",
}


def fetch_eastmoney_realtime_fund_flow():
    """🛡 2026-09-20 主人令「一劳永逸」：东财 push2delay 实时主力净额（权威真源，含净流出）。

    旧链路（akshare 当日仅~40板块 + 本地稀疏 history 累加 nets[-5:] 跨 13+ 交易日却硬编码标
    net_5d_days=5 + 已停用同花顺估算 vol×pct/100）产出虚高/反向且 sectors_out 恒空的数据。
    东财 clist 一次覆盖全市场概念+行业共 999 板块，字段为官方主力净额窗口值：
      f62=今日  f164=5日  f166=10日  f170=20日  f172=60日（单位：元，÷1e8 得亿）。
    方向真实（含净流出），彻底根治「流入有数、流出暂无」与净值虚高/反向。
    返回 {name: {name, code, type, net, net_5d, net_10d, net_20d, net_60d,
                 net_5d_days, net_10d_days, net_20d_days, net_60d_days, source}}。
    """
    out = {}
    markets = [("概念", "m:90+t:3"), ("行业", "m:90+t:2")]
    PAGE = 100  # 🛡 push2delay 每页硬上限 100，必须逐页翻完才能覆盖全市场 999 板块
    for label, fs in markets:
        pn = 1
        while True:
            try:
                from urllib.parse import urlencode
                qs = urlencode({
                    "pn": pn, "pz": PAGE, "po": "1", "np": "1",
                    "fltt": "2", "invt": "2", "fid": "f3", "fs": fs,
                    "fields": "f12,f14,f62,f164,f166,f170,f172",
                    "ut": "b2884a393a59ad64002292a3e90d46a5",
                    "_": int(time.time() * 1000),
                })
                # 🛡 2026-12-16 一劳永逸：原用裸 requests.get（走系统代理、单 host push2delay、同 host 3 连重试）
                #   —— 与同文件 _em_get_json（trust_env=False 直连 + 多 host）口径不一致。
                #   12-16 18:36 线上实证：东财实时主源整段失败 ⇒ 回退 akshare 同花顺兜底链路 ⇒
                #   top_list 被截成「净额降序前 40 条」全正 ⇒ sectors_out=0、sw1_industry_coverage got=0/31。
                #   修法：改走 _em_get_json，多 host × 3 轮轮换重试（push2delay → push2 → 82.push2）。
                diff = None
                _last_err = None
                for _try in range(3):
                    for _host in EM_REALTIME_HOSTS:
                        try:
                            _j = _em_get_json(f"{_host}/api/qt/clist/get?{qs}", timeout=20, tries=1)
                            diff = (_j.get("data") or {}).get("diff") or []
                            if diff:
                                break
                        except Exception as _e2:
                            _last_err = _e2
                    if diff:
                        break
                    print(f"  ⚠️ 东财实时({label})第{pn}页第{_try+1}轮全host失败({_last_err})")
                    time.sleep(1.5 * (_try + 1))
                if not diff:
                    print(f"  ⚠️ 东财实时({label})第{pn}页3轮×{len(EM_REALTIME_HOSTS)}host 均空/失败({_last_err})，放弃剩余页")
                    break
                for it in diff:
                    name = (it.get("f14") or "").strip()
                    code = (it.get("f12") or "").strip()
                    if not is_valid_sector_name(name):
                        continue

                    def _y2yi(v):
                        if v is None:
                            return 0.0
                        try:
                            return round(float(v) / 1e8, 2)
                        except (ValueError, TypeError):
                            return 0.0

                    rec = {
                        "name": name,
                        "code": code,
                        "type": label,
                        "net": _y2yi(it.get("f62")),
                        "net_5d": _y2yi(it.get("f164")),
                        "net_10d": _y2yi(it.get("f166")),
                        "net_20d": _y2yi(it.get("f170")),
                        "net_60d": _y2yi(it.get("f172")),
                        # 🛡 东财字段即官方窗口，天数真实（非本地稀疏累加），前端满窗过滤必通过
                        "net_5d_days": 5,
                        "net_10d_days": 10,
                        "net_20d_days": 20,
                        "net_60d_days": 60,
                        "source": "东财实时",
                    }
                    out[name] = rec
                if len(diff) < PAGE:
                    break
                pn += 1
                time.sleep(0.5)
            except Exception as e:
                print(f"  ⚠️ 东财实时({label})第{pn}页失败: {e}")
                break
        time.sleep(0.8)
    print(f"  ✅ 东财实时主源：获取 {len(out)} 个板块（概念+行业）")
    return out


def fetch_sector_flow():
    """抓取板块资金流向（v8 原生版，路径适配 raw_data）"""
    today = datetime.now().strftime("%Y-%m-%d")
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    result = {
        "update_time": now_str,
        "data_type": "real",
        "summary": {},
        "sectors_in": [],
        "sectors_out": [],
        "top_list": [],
        "consecutive": {}
    }

    top_list = []
    use_mock = False
    em_primary = False
    intraday_mode = False  # 🛡 2026-10-20 一劳永逸：intraday 盘中快照回落标志
    # 🛡 2026-12-07：31 个申万一级行业的全量净额（从 em_all 全量池直接筛，不受榜单截断影响）
    sw1_industry_list = []

    # ===== 2026-09-20 主人令「一劳永逸」：东财 push2delay 实时主源（权威，含净流出） =====
    # 旧链路（akshare 当日仅~40板块 + 本地稀疏history累加跨13日却标5日 + 已停用同花顺估算）
    # 产出虚高/反向且 sectors_out 恒空的数据。东财 f62/f164/f166/f170/f172 一次覆盖全市场 999 板块，
    # 为主力净额今日/5日/10日/20日/60日（元），方向真实，彻底根治。
    try:
        em_all = fetch_eastmoney_realtime_fund_flow()
        # 🛡 2026-12-07 主人令（根治「行业资金永远显示流出」）：
        #   旧 AI速览「净额(行业31)」是从 sectors_in/out 榜单里捞一级行业再求和 —— 榜单被概念条目挤占，
        #   实测流入榜 100 条里一级行业命中 0 个、流出榜 180 条命中 12 个，求和必然恒 ≤0。
        #   改为：全量池 em_all（999 板块）里直接筛 31 个一级行业，落盘 sw1_industry_list 给下游求和。
        sw1_industry_list = [v for v in em_all.values()
                             if v.get("type") == "行业" and v.get("name") in SW31_NAMES]
        if len(em_all) >= 100:
            def _top_by(key, n):
                pos = sorted([s for s in em_all.values() if s.get(key, 0) > 0],
                             key=lambda s: s.get(key, 0), reverse=True)[:n]
                neg = sorted([s for s in em_all.values() if s.get(key, 0) < 0],
                             key=lambda s: s.get(key, 0))[:n]
                return pos + neg
            # 选池覆盖 5日/20日 双向最显著趋势 → 趋势卡流出列必有真实净流出
            sel = _top_by("net_5d", 30) + _top_by("net_20d", 30)
            _seen = set(); pool = []
            for s in sel:
                if s["name"] not in _seen:
                    _seen.add(s["name"]); pool.append(s)
            if pool:
                top_list = pool[:80]
                em_primary = True
                print(f"  🟢 东财实时主源生效：选池 {len(top_list)} 个板块（5日/20日双向最显著）")
    except Exception as e:
        print(f"  ⚠️ 东财实时主源失败，回退 akshare 链路: {e}")

    if ak is not None and not em_primary:
        print("📊 正在抓取板块资金流向（v8 原生）...")
        try:
            print("  📊 方法1: 行业板块资金流...")
            df = fetch_with_retry(lambda: _try_stock_fund_flow("industry"), max_retries=2)
            if df is not None and len(df) > 0:
                has_main_net_col = "主力净流入" in df.columns
                for _, row in df.iterrows():
                    name = str(row.get("行业", "")).strip()
                    if has_main_net_col:
                        net_val = float(row.get("主力净流入", 0)) / 100000000
                    else:
                        net_val = float(row.get("净额", 0) or 0)
                    if name and net_val != 0:
                        if not is_valid_sector_name(name):
                            continue
                        top_list.append({"name": name, "net": round(net_val, 2),
                                         "net_5d": 0, "net_20d": 0, "type": "行业"})
                print(f"    ✅ 获取到 {len(top_list)} 个行业板块")
        except Exception as e:
            print(f"    ⚠️ 方法1失败: {e}")

        try:
            print("  📊 方法2: 概念板块资金流...")
            df2 = fetch_with_retry(lambda: _try_stock_fund_flow("concept"), max_retries=2)
            if df2 is not None and len(df2) > 0:
                has_main_net_col_2 = "主力净流入" in df2.columns
                for _, row in df2.iterrows():
                    name = str(row.get("行业", "")).strip()
                    if has_main_net_col_2:
                        net_val = float(row.get("主力净流入", 0)) / 100000000
                    else:
                        net_val = float(row.get("净额", 0) or 0)
                    if name and net_val != 0:
                        if not is_valid_sector_name(name):
                            continue
                        if not any(x["name"] == name for x in top_list):
                            top_list.append({"name": name, "net": round(net_val, 2),
                                             "net_5d": 0, "net_20d": 0, "type": "概念"})
                print(f"    ✅ 获取到 {len(top_list)} 个板块（含概念）")
        except Exception as e:
            print(f"    ⚠️ 方法2失败: {e}")

    # 行业数据缺失检测+重试
    if ak is not None and not em_primary and not any(s.get("type") == "行业" for s in top_list):
        print("  🔄 未获取到任何行业板块数据，重试方法1(行业)...")
        try:
            df = fetch_with_retry(lambda: _try_stock_fund_flow("industry"), max_retries=2)
            if df is not None and len(df) > 0:
                has_main_net_col = "主力净流入" in df.columns
                added = 0
                for _, row in df.iterrows():
                    name = str(row.get("行业", "")).strip()
                    if has_main_net_col:
                        net_val = float(row.get("主力净流入", 0)) / 100000000
                    else:
                        net_val = float(row.get("净额", 0) or 0)
                    if name and net_val != 0 and is_valid_sector_name(name):
                        if not any(x["name"] == name for x in top_list):
                            top_list.append({"name": name, "net": round(net_val, 2),
                                             "net_5d": 0, "net_20d": 0, "type": "行业"})
                            added += 1
                print(f"    ✅ 重试方法1获取到 {added} 个行业板块")
        except Exception as e:
            print(f"    ⚠️ 重试方法1失败: {e}")

    # neodata 补充 5d/20d
    if top_list and ak is not None and not em_primary:
        sector_names = [item["name"] for item in top_list]
        supplement = fetch_neodata_5d20d_supplement(sector_names)
        if not supplement:
            print("  ℹ️ neodata 无数据，尝试同花顺备用方案...")
            supplement = fetch_akshare_ths_5d20d_backup(sector_names)
        for item in top_list:
            name = item["name"]
            if name in supplement:
                s = supplement[name]
                net_5d = s.get("net_5d", 0)
                net_10d = s.get("net_10d")
                net_20d = s.get("net_20d", 0)
                net_60d = s.get("net_60d")
                net_10d_days = s.get("net_10d_days")
                net_60d_days = s.get("net_60d_days")
                if net_5d != 0 and net_20d != 0 and abs(net_5d - net_20d) < 0.1:
                    continue
                if net_5d != 0:
                    item["net_5d"] = net_5d
                if net_10d is not None and net_10d != 0:
                    item["net_10d"] = net_10d
                    if net_10d_days:
                        item["net_10d_days"] = net_10d_days
                if net_20d != 0:
                    item["net_20d"] = net_20d
                # 🛡 2026-08-26 一劳永逸根因修复：原守卫 `net_60d != net_20d` 在板块历史不足60交易日时
                #   nets[-60:]==nets[-20:] → net_60d==net_20d → 整条 60日值被丢弃，导致"资金验证60日"恒空。
                #   去掉 !=net_20d：60日与20日同值属正常（历史不足），应保留。
                if net_60d is not None and net_60d != 0:
                    item["net_60d"] = net_60d
                    if net_60d_days:
                        item["net_60d_days"] = net_60d_days

        # === P0: 从本地history累加（最可靠，每天累积） ===
        # 2026-08-20 主人令「一劳永逸」: 20日/60日本地历史不足时，用真实可用天数出数并标注，
        # 避免外部源覆盖有限导致大片「暂无」。source 只在本地确实补到数据时才追加，不覆盖外部精确源标签。
        hist_5d_count = hist_20d_count = hist_60d_count = 0
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as hf:
                hist_data = json.load(hf)
            for item in top_list:
                name = item["name"]
                _h = hist_data.get(name)
                if _h and len(_h) >= 2:
                    # 🟢 2026-09-29 二修：4 个窗口统一走 _hist_window（含跨度闸门），
                    #   杜绝「守卫只加一半」——原实现 60 日分支与候选池块均裸奔。
                    for _n in (5, 10, 20, 60):
                        _k = "net_%dd" % _n
                        if item.get(_k) not in (None, 0):
                            continue
                        _v, _d = _hist_window(_h, _n)
                        if _v is None or _v == 0:
                            continue
                        item[_k] = _v
                        item[_k + "_days"] = _d
                        if _n == 5:
                            hist_5d_count += 1
                        elif _n == 20:
                            hist_20d_count += 1
                        elif _n == 60:
                            hist_60d_count += 1
                    if item.get("net_5d") not in (None, 0) and \
                            item.get("source") not in ("东财历史", "同花顺估算", "neodata", "东财日K"):
                        item["source"] = "本地累加"
            print(f"  📊 [P0本地累加] 5日={hist_5d_count} 20日={hist_20d_count} 60日={hist_60d_count} (来自{len(hist_data)}个板块history)")
        except Exception as e:
            print(f"  📊 [P0本地累加] 失败: {e}")

        # === P1: akshare东财历史接口（快速失败模式） ===
        print("  🔍 [P1东财历史] 尝试akshare接口获取5日/20日累计...")
        ak_hist = _fetch_akshare_real_5d20d(top_list)
        ak_matched = 0
        for item in top_list:
            name = item["name"]
            if name in ak_hist:
                h = ak_hist[name]
                item["net_5d"] = h["net_5d"]
                item["net_20d"] = h["net_20d"]
                # 🟢 2026-09-29：真实日序列的窗口天数如实标注（此前缺标 ⇒ 兜底乱写 len(real_all)）
                if h.get("net_5d") is not None:
                    item["net_5d_days"] = 5
                if h.get("net_10d") is not None:
                    item["net_10d_days"] = 10
                if h.get("net_20d") is not None:
                    item["net_20d_days"] = 20
                if h.get("net_60d") is not None:
                    item["net_60d_days"] = 60
                item["source"] = "东财历史"
                ak_matched += 1
        if ak_matched > 0:
            print(f"  ✅ [P1东财历史] {ak_matched} 个板块覆盖为东财精确值")

        final_has_5d = sum(1 for x in top_list if x.get("net_5d", 0) != 0)
        print(f"  📋 5日累计: {final_has_5d}/{len(top_list)} 有数据, {len(top_list)-final_has_5d} 显示'--'")

        # 腾讯自选股 westock 第三源回填
        wsk_items = load_westock_items()
        if wsk_items:
            wsk_map = {x.get("name", "").strip(): x for x in wsk_items if x.get("name")}
            bf_5d = bf_net = 0
            for item in top_list:
                nm = item.get("name", "").strip()
                w = wsk_map.get(nm)
                if not w:
                    continue
                if item.get("net_5d", 0) == 0 and w.get("net_5d", 0) != 0:
                    item["net_5d"] = w["net_5d"]
                    bf_5d += 1
                if item.get("net", 0) == 0 and w.get("net", 0) != 0:
                    item["net"] = w["net"]
                    bf_net += 1
                _ws = item.get("source", "")
                if "腾讯自选股" not in _ws:
                    item["source"] = (_ws + "+腾讯自选股").strip("+")
            if bf_5d or bf_net:
                print(f"  🟣 [P2 westock] 回填: 5日净额×{bf_5d}, 当日净额×{bf_net}")

    # 如果真实数据获取失败，尝试 neodata / westock 兜底
    if not top_list:
        print("akshare数据获取失败，尝试腾讯自选股(westock)兜底...")
        wsk_items = load_westock_items()
        if wsk_items:
            top_list = [dict(x) for x in wsk_items]
            for it in top_list:
                it.setdefault("source", "腾讯自选股")
            in_cnt = sum(1 for x in top_list if x.get("net", 0) > 0)
            out_cnt = sum(1 for x in top_list if x.get("net", 0) < 0)
            print("westock 兜底获取到 %d 个板块（流入%d 流出%d）" % (len(top_list), in_cnt, out_cnt))
            result["data_type"] = "westock"
        else:
            print("westock 无数据，尝试 neodata 备选...")
            top_list = fetch_from_neodata()
            if top_list:
                in_cnt = sum(1 for x in top_list if x["net"] > 0)
                out_cnt = sum(1 for x in top_list if x["net"] < 0)
                print("neodata 获取到 %d 个板块（流入%d 流出%d）" % (len(top_list), in_cnt, out_cnt))
                result["data_type"] = "neodata"
            else:
                print("所有数据源均失败，返回空数据（铁律：宁可空着也不用假数据）")
                top_list = []
                result["data_type"] = "empty"
                result["data_note"] = "所有数据源不可用"
                _carry_forward_history(today)

                # 🛡 2026-10-20 一劳永逸（主人令「没修好啊」·第一层回落）：intraday 盘中快照。
                #   cloud_fetch 链（中国 IP）产出的盘中快照是真数据；算法链在云端跑时东财
                #   实时源全挂，旧逻辑到此就 data_type=empty 全空收场。快照日距今天 ≤2 天
                #   才用（跨周末/节假日容忍），source 如实标注，绝不冒充收盘值。
                _intra = _load_intraday_snapshot()
                if _intra:
                    _idate, _itime, _iin, _iout = _intra
                    top_list = [dict(x) for x in (_iin + _iout) if x.get("name")]
                    for _it in top_list:
                        _it.setdefault("net_5d", 0)
                        _it.setdefault("net_20d", 0)
                        _it["source"] = "东财盘中快照"
                    result["data_type"] = "intraday_snapshot"
                    result["data_note"] = ("收盘实时资金源不可用；主区为 %s %s 盘中快照"
                                           "（真实盘中主力净额，非收盘值），5/10/20/60 日趋势按历史与东财日K呈现"
                                           % (_idate, _itime))
                    intraday_mode = True
                    print("  🟣 [回落] intraday 盘中快照生效：%s %s，%d 个板块（流入%d 流出%d）"
                          % (_idate, _itime, len(top_list), len(_iin), len(_iout)))

    # 去重并排序
    seen = {}
    for item in top_list:
        name = item["name"]
        if name not in seen or abs(item["net"]) > abs(seen[name]["net"]):
            seen[name] = item
    top_list = list(seen.values())
    top_list.sort(key=lambda x: x["net"], reverse=True)
    if em_primary:
        result["top_list"] = top_list
    else:
        # 🛡 2026-12-16 修复（对应盘后审计 P1-3）：原 `top_list[:40]` 取的是「净额降序前 40 条」
        #   ⇒ 非 em_primary 回退链（akshare 同花顺）下 40 条全为正 ⇒ sectors_out 恒空、
        #   资金榜「只进不出」。改为「流入前 20 + 流出前 20」双向保留（宁缺勿错，仍如实）。
        _in20 = [x for x in top_list if (x.get("net") or 0) > 0][:20]
        _out20 = sorted([x for x in top_list if (x.get("net") or 0) < 0],
                        key=lambda x: x.get("net") or 0)[:20]
        result["top_list"] = _in20 + _out20
    # 🛡 2026-12-07：31 一级行业全量净额落盘（下游 gen_market_brief 的「行业资金」直接对它求和，
    #   不再从榜单捞）。覆盖不足 31 时如实记录缺项，绝不补齐/编造。
    _sw1_sorted = sorted(sw1_industry_list, key=lambda x: x.get("net") or 0, reverse=True)
    result["sw1_industry_list"] = [
        {"name": s["name"], "type": s.get("type"), "code": s.get("code"),
         "net": s.get("net"), "net_5d": s.get("net_5d"), "net_10d": s.get("net_10d"),
         "net_20d": s.get("net_20d"), "net_60d": s.get("net_60d")}
        for s in _sw1_sorted
    ]
    result["sw1_industry_coverage"] = {"got": len(_sw1_sorted), "expect": len(SW31_NAMES),
                                       "missing": sorted(SW31_NAMES - {s["name"] for s in _sw1_sorted})}

    # 加载历史数据
    history = load_history()

    # 更新今日数据到历史
    for item in result["top_list"]:
        name = item["name"]
        net = item["net"]
        if not is_valid_sector_name(name):
            continue
        if name not in history:
            history[name] = []
        if history[name] and history[name][-1].get("date") == today:
            history[name][-1] = {"date": today, "net": net}
        else:
            history[name].append({"date": today, "net": net})
        history[name] = history[name][-60:]

    # 🟢 2026-09-29 一劳永逸：东财日K真源严格窗口累计，权威覆盖 top_list 的 5/10/20/60 日
    #   （真源成功 ⇒ 稀疏历史/估算值全部被覆盖；真源失败 ⇒ 回退下方 P0 连续性闸门，宁空勿假）
    _em_wins = {}
    try:
        _em_wins = fetch_em_fflow_windows(result["top_list"])
        for item in result["top_list"]:
            _w = _em_wins.get(item.get("name"))
            if _w:
                item.update(_w)
    except Exception as _e:
        print(f"  ⚠️ [EM日K真源] 异常（回退本地连续性闸门累加）: {_e}")

    # 计算连续天数
    for item in result["top_list"]:
        name = item["name"]
        days, trend = calc_consecutive_days(history.get(name, []))
        item["consecutive_days"] = days
        item["trend"] = trend
        result["consecutive"][name] = {"days": days, "trend": trend}

    # 候选列表：含历史-only板块（保留长期趋势）
    candidate_map = {}
    for item in result["top_list"]:
        candidate_map[item["name"]] = dict(item)
    for name, hist in history.items():
        if name in candidate_map:
            continue
        if len(hist) < 5:
            continue
        candidate_map[name] = {
            "name": name,
            "net": hist[-1]["net"] if hist else 0,
            "net_5d": 0, "net_20d": 0, "net_60d": None,
            "type": "行业" if "概念" not in name else "概念",
            "consecutive_days": 0, "trend": "neutral",
        }
        days, trend = calc_consecutive_days(hist)
        candidate_map[name]["consecutive_days"] = days
        candidate_map[name]["trend"] = trend
    candidate_list = list(candidate_map.values())

    # 🟢 2026-09-29 二修：候选板块补取东财日K真源（仅「有有效 BK 码」且活跃者）。
    #   被诟病的 6 个板块（数据中心(AIDC)/5G/CPO/人民币贬值受益/汽车电子/新能源汽车）此前
    #   因内部名≠东财标准名导致 BK 解析失败、拿不到权威日K，全走本地稀疏累加 → 假天文数。
    #   这里与 top_list 共用 fetch_em_fflow_windows 真源；按最近活跃度封顶 120，避免 1161 板块全量请求。
    #   真源成功 ⇒ 下方 _em_wins.get(nm) 覆盖本地闸门值（真值）；失败 ⇒ 回退 _hist_window（宁空勿假）。
    try:
        _cand_em = []
        for _c in candidate_list:
            _cn = _c.get("name")
            if not _cn or not is_valid_sector_name(_cn):
                continue
            _ch = history.get(_cn, [])
            if len(_ch) < 3:          # 非活跃候选不值得拉取
                continue
            if not _em_bk_code(_cn):  # 别名命中 → 东财 BK 码；否则跳过（宁空勿假）
                continue
            _cand_em.append({"name": _cn, "net": _ch[-1].get("net", 0)})
        if _cand_em:
            _cand_em.sort(key=lambda x: abs(x.get("net", 0)), reverse=True)
            _em_wins.update(fetch_em_fflow_windows(_cand_em, max_n=min(120, len(_cand_em))))
    except Exception as _e:
        print(f"  ⚠️ [候选EM日K真源] 异常（回退本地闸门累加）: {_e}")

    # 🛡 2026-08-20 主人令「一劳永逸」: candidate_list 同样放宽 20日/60日 阈值，
    # 用真实可用天数出数并标注，避免大片板块因历史不足而显示「暂无」。
    seen_names = set()
    for item in candidate_list:
        nm = item.get("name", "")
        if not nm or nm in seen_names:
            continue
        seen_names.add(nm)
        hist = history.get(nm, [])

        # 🟢 2026-09-29 二修：候选板块的 N 日累计**唯一**走 _hist_window（与 P0 块统一），
        #   强制自然日跨度闸门 —— 稀疏记录冒充 N 日累计、重复值双计，一律拒绝（宁空勿假）。
        net_5d_val, real_5 = _hist_window(hist, 5)
        net_10d_val, real_10 = _hist_window(hist, 10)
        net_20d_val, real_20 = _hist_window(hist, 20)
        net_60d_val, real_60 = _hist_window(hist, 60)
        if item.get("net_5d") in (None, 0) and net_5d_val not in (None, 0):
            item["net_5d"] = net_5d_val
            item["net_5d_days"] = real_5
        # 10日: 走 _hist_window（内部已校验 >=_DAYS_MIN[10]=8 且跨度达标）
        if item.get("net_10d") in (None, 0) and net_10d_val not in (None, 0):
            item["net_10d"] = net_10d_val
            item["net_10d_days"] = real_10
        # 20日: 同上
        if item.get("net_20d") in (None, 0) and net_20d_val not in (None, 0):
            item["net_20d"] = net_20d_val
            item["net_20d_days"] = real_20
        # 60日: 同上
        if item.get("net_60d") in (None, 0) and net_60d_val not in (None, 0):
            item["net_60d"] = net_60d_val
            item["net_60d_days"] = real_60
        # 兜底：写实 *_days 字段（仅当净额真实存在），供 sectors_in/out 同步，不再乱 fallback
        real_all = [h for h in hist if not h.get("carried")]
        for k in ("net_5d", "net_10d", "net_20d", "net_60d"):
            days_field = k + "_days"
            if item.get(days_field) is None and item.get(k) not in (None, 0):
                item[days_field] = len(real_all)
        # 🟢 2026-09-29 EM日K真源权威覆盖（history-only 候选板块同样享受真值）
        _w = _em_wins.get(nm)
        if _w:
            item.update(_w)


    trend_5d = sorted([x for x in candidate_list if x.get("net_5d") is not None and x["net_5d"] != 0],
                      key=lambda x: x.get("net_5d", 0), reverse=True)
    trend_20d = sorted([x for x in candidate_list if x.get("net_20d") is not None and x["net_20d"] != 0],
                       key=lambda x: x.get("net_20d", 0), reverse=True)
    trend_60d = sorted([x for x in candidate_list if x.get("net_60d") is not None and x["net_60d"] != 0],
                       key=lambda x: x.get("net_60d", 0), reverse=True)
    # trend_10d：从 sectors_in/out 去重（net_10d 已注入）
    seen_t10 = set()
    trend_10d = []
    for key in ("sectors_in", "sectors_out"):
        for s in result.get(key, []):
            nm = s.get("name")
            if nm and nm not in seen_t10 and s.get("net_10d") is not None and s["net_10d"] != 0:
                seen_t10.add(nm)
                trend_10d.append(s)
    # 兜底：若 sectors_in/out 无 net_10d（历史不足10天），从 candidate 派生
    if not trend_10d:
        trend_10d = sorted([x for x in candidate_list if x.get("net_10d") is not None and x["net_10d"] != 0],
                           key=lambda x: x.get("net_10d", 0), reverse=True)
    result["trend_5d"] = trend_5d[:12]
    result["trend_10d"] = trend_10d[:12]
    result["trend_20d"] = trend_20d[:12]
    result["trend_60d"] = trend_60d[:12]

    # 保存历史
    save_history(history)

    # 🛡 2026-08-19 主人令一劳永逸修复：先构造 sectors_in/out，再做 net_5/10/20/60d 累加。
    #   原代码累加发生在 sectors_in/out 构造之前，循环遍历空 list → 累加完全失效 → 全部"暂无"。
    # 生成汇总
    THRESHOLD = 1.0
    if em_primary:
        # 🛡 2026-09-20 一劳永逸：按 5日净额符号分流，保证趋势卡「流出」列出现真实净流出。
        #   卡片内部仍按列(net_5d/net_20d)重分类，故今日净额符号不影响各列流入/流出判定。
        for item in result["top_list"]:
            if (item.get("net_5d") or 0) >= 0:
                result["sectors_in"].append(item)
            else:
                result["sectors_out"].append(item)
    elif intraday_mode:
        # 🛡 2026-10-20 一劳永逸：intraday 快照回落——保留快照自身符号分类（盘中口径，不过 1 亿阈值）。
        for item in result["top_list"]:
            if (item.get("net") or 0) >= 0:
                result["sectors_in"].append(item)
            else:
                result["sectors_out"].append(item)
    else:
        for item in result["top_list"]:
            if item["net"] >= THRESHOLD:
                result["sectors_in"].append(item)
            elif item["net"] <= -THRESHOLD:
                result["sectors_out"].append(item)

    # 🛡 2026-08-19 主人令一劳永逸修复：从 candidate_list 按 name 同步 net_5d/10d/20d/60d
    #   到 sectors_in/out（top_list 引用，但 candidate_list 是 dict 浅拷贝，identity 不同，
    #   不能直接引用；只能按 name 显式复制）。
    # 🛡 2026-08-19 追加：同步 *_days 字段到 sectors_in/out，让 UI 资金验证卡片显示
    #   "10日(实9天)" 这类真实窗口标注，避免 10日/60日 因历史不足而数值完全相同、
    #   用户误以为数据写错。
    cand_map_sync = {c["name"]: c for c in candidate_list}
    for item in result["sectors_in"] + result["sectors_out"]:
        nm = item.get("name", "")
        c = cand_map_sync.get(nm)
        if not c:
            continue
        for k in ("net_5d", "net_10d", "net_20d", "net_60d"):
            if item.get(k) in (None, 0) and c.get(k) not in (None, 0):
                item[k] = c[k]
        for k in ("net_5d_days", "net_10d_days", "net_20d_days", "net_60d_days"):
            if k in c and k not in item:
                item[k] = c[k]

    # 🛡 2026-10-20 一劳永逸（第二层回落·趋势派生）：主区仍空（实时源/快照都不可得）但
    #   candidate_list 有真实 5 日趋势 ⇒ 按 5 日净额符号派生流入/流出（与 em_primary 同规则），
    #   「今日」列取最近真实数据日净额并如实标注。同时救活「板块共振」算法
    #   （gen_new_algo_tri.calc_rotation 只读 sectors_in/out，此前因此 0 信号）。
    if not result["sectors_in"] and not result["sectors_out"]:
        _fb = [c for c in candidate_list if (c.get("net_5d") or 0) != 0 and c.get("name")]
        if _fb:
            _latest = ""
            for _c in candidate_list:
                _real = [x for x in history.get(_c.get("name"), []) if not x.get("carried")]
                if _real and str(_real[-1].get("date", "")) > _latest:
                    _latest = str(_real[-1].get("date", ""))
            for _c in _fb:
                _cc = dict(_c)
                _cc["source"] = _cc.get("source") or "历史趋势派生"
                (result["sectors_in"] if (_cc.get("net_5d") or 0) > 0 else result["sectors_out"]).append(_cc)
            result["data_type"] = "trend_fallback"
            result["data_note"] = ("当日实时资金源不可用且无盘中快照；流入/流出按 5 日净额趋势派生，"
                                   "「今日」列为最近真实数据日（%s）净额，非当日实时值" % (_latest or "未知"))
            print("  🟣 [回落] 趋势派生生效：%d 个板块（最近真实数据日 %s）" % (len(_fb), _latest or "未知"))

    in_names = [f"{s['name']}({s['net']:.1f}亿)" for s in result["sectors_in"]]
    out_names = [f"{s['name']}({s['net']:.1f}亿)" for s in result["sectors_out"]]

    result["summary"] = {
        "in_count": len(result["sectors_in"]),
        "out_count": len(result["sectors_out"]),
        "in_text": "、".join(in_names[:5]) if in_names else "无",
        "out_text": "、".join(out_names[:5]) if out_names else "无",
        "alert": ""
    }

    alerts = []
    if len(result["sectors_in"]) >= 3:
        alerts.append(f"🔥 {len(result['sectors_in'])}个板块大幅流入")
    if len(result["sectors_out"]) >= 3:
        alerts.append(f"⚠️ {len(result['sectors_out'])}个板块大幅流出")
    in_details = []
    for s in result["sectors_in"][:3]:
        if s["net"] >= 10:
            detail = f"{s['name']}+{s['net']:.1f}亿"
            if s.get("consecutive_days", 0) > 1:
                detail += f"(连{s['consecutive_days']}天)"
            in_details.append(detail)
    if in_details:
        alerts.append("🚀 " + "、".join(in_details))
    out_details = []
    for s in result["sectors_out"][:3]:
        if s["net"] <= -10:
            detail = f"{s['name']}{s['net']:.1f}亿"
            if s.get("consecutive_days", 0) > 1:
                detail += f"(连{s['consecutive_days']}天)"
            out_details.append(detail)
    if out_details:
        alerts.append("💨 " + "、".join(out_details))
    result["summary"]["alert"] = "；".join(alerts) if alerts else "板块资金流向平稳"

    # 🛡 2026-10-20 一劳永逸（第三层·防覆写）：本次主区空（实时源/快照/趋势全不可得）但旧版
    #   主区有真数据 ⇒ 保留旧主区（标注旧数据时间），只更新趋势区。杜绝云端链把中国 IP
    #   产出的真数据覆写成空（10-19 18:14 的 0dd29d6128 即此类覆写）。
    if not result["sectors_in"] and not result["sectors_out"] and os.path.exists(OUTPUT_FILE):
        try:
            with open(OUTPUT_FILE, "r", encoding="utf-8") as _of:
                _old = json.load(_of)
            _oi = _old.get("sectors_in") or []
            _oo = _old.get("sectors_out") or []
            if _oi or _oo:
                result["sectors_in"] = _oi
                result["sectors_out"] = _oo
                result["data_type"] = "stale_main"
                result["data_note"] = ("今日实时资金源不可用；主区保留 %s 的真实数据（非今日），"
                                       "趋势区已按最新历史更新" % (_old.get("update_time") or "未知时间"))
                print("  🟣 [防覆写] 保留旧主区：流入%d 流出%d（来自 %s）"
                      % (len(_oi), len(_oo), _old.get("update_time")))
        except Exception as _e:
            print("  ⚠️ [防覆写] 读取旧版失败: %s" % _e)

    # 🆕 2026-11-27 主人令（图2/图3「我只要这种」）：半导体资金闸门
    #   判据：A 股「半导体」板块**连续 3 日主力资金净流出 ⇒ 减一档**（不采用「碰 20 日线减仓」那类均线规则）。
    #   口径：直接读本函数已在内存的 history（cloud_fetch_v8 每轮把当日 sectors_in/out 的 net 追加进去、
    #        同日去重）⇒ 不新增任何抓取、不新增任何文件，零额外成本。
    #   宁空勿假：历史不足 3 条或末条非今日时，hit 恒 false 并在 note 里写明，绝不编造连续天数。
    try:
        _semi_name = "半导体"
        _semi_recs = [r for r in (history.get(_semi_name) or []) if isinstance(r.get("net"), (int, float))][-10:]
        _semi_days, _semi_trend = calc_consecutive_days(_semi_recs)
        _semi_last = _semi_recs[-1] if _semi_recs else {}
        _semi_today_str = (datetime.utcnow() + timedelta(hours=8)).strftime("%Y-%m-%d")
        _semi_today = str(_semi_last.get("date") or "") == _semi_today_str
        result["semi_gate"] = {
            "name": _semi_name,
            "days": _semi_days,
            "trend": _semi_trend,
            "today_net": round(_semi_last["net"], 2) if _semi_recs else None,
            "last_date": _semi_last.get("date"),
            "is_today": _semi_today,
            "series": [{"date": r["date"], "net": round(r["net"], 2)} for r in _semi_recs[-5:]],
            "rule": "连续3日资金净流出 → 减一档",
            "hit": bool(_semi_trend == "out" and _semi_days >= 3 and _semi_today),
            "note": ("" if (_semi_recs and _semi_today)
                     else "历史缺今日记录，连续天数仅供参考（不计命中）"),
        }
        print(f"   🎯 半导体资金闸门: 连{_semi_days}日{'净流出' if _semi_trend=='out' else ('净流入' if _semi_trend=='in' else '中性')}"
              f" | 今日 {result['semi_gate']['today_net']} 亿 | 命中={result['semi_gate']['hit']}")
    except Exception as _se:
        print(f"  ⚠️ semi_gate 计算失败（不影响主数据）: {_se}")

    # 写文件
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 板块资金流向已保存: {OUTPUT_FILE}")
    dt = result.get("data_type", "unknown")
    dt_label = {"real": "真实数据", "neodata": "Neodata备选", "empty": "❌ 无数据", "mock": "⚠️ 模拟数据", "westock": "腾讯自选股兜底"}.get(dt, dt)
    print(f"   数据类型: {dt_label}")
    print(f"   大幅流入: {len(result['sectors_in'])} 个")
    print(f"   大幅流出: {len(result['sectors_out'])} 个")
    _sw1c = result.get("sw1_industry_coverage") or {}
    if _sw1c:
        print(f"   一级行业覆盖: {_sw1c.get('got')}/{_sw1c.get('expect')}"
              + (f"  缺: {'、'.join(_sw1c.get('missing') or [])}" if _sw1c.get("missing") else "  （全量）"))
    if result.get("summary", {}).get("alert"):
        print(f"   预警: {result['summary']['alert']}")
    return result


if __name__ == "__main__":
    try:
        fetch_sector_flow()
    except Exception as e:
        print(f"❌ 异常: {e}")
        raise
