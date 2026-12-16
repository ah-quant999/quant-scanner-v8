#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
板块相对强度 & 领涨/抗跌追踪
用法：python fetch_sector_rs.py
输出：raw_data/sector_rs.json（→ 由 update_v8.py 生成 data/SECTOR_RS.js 上线）

v2 (2026-06-26): 新增相对强度计算（板块vs大盘指数）
   - 拉取上证指数/沪深300的5日/20日涨跌
   - relative_5d = 板块5日涨跌 - 指数5日涨跌
   - relative_20d = 板块20日涨跌 - 指数20日涨跌
   - 新增 strong_relative_5d / strong_relative_20d / anti_drop 排名
"""
import json, os, sys, re, datetime, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
try:
    import requests as req
except Exception:  # 本地/精简环境可不装 requests；新直连源只用标准库
    req = None
from collections import Counter
from fetch_logger import record_success, record_failure
try:
    import pandas as pd
except Exception:
    pd = None

BASE = os.path.dirname(os.path.abspath(__file__))   # 迁移守卫漏注入（合并 import 行未匹配），此处补上
# 🔴 2026-09-19（阿狸咪的工程师）：`OUT` 由 `out/sector_rs.json`（**中间态**）改为
#   **直写 `raw_data/sector_rs.json`** —— 与同一次运行写出的 `raw_data/sector_phase_history.json`
#   同目录、同待遇，彻底消除「中间态搬运是否发生」这一不确定环节。
#   线上实证的危害：`raw_data/sector_rs.json` 自 09-19 00:41 起冻结在旧产物
#   （`data_date`=**生成日**、无 `data_date_source`），而同一时段快照文件已被新代码清污 ——
#   即「快照侧生效、RS 侧未生效」。前端板块周期卡以 `SECTOR_RS.data_date` 为「今日」
#   锚点串头部取「上一个不同日期的快照」做基线与迁移比对；`data_date` 是生成日时
#   （周六/节假日）会取到与今日行情同日的快照 ⇒ **自比自 ⇒ 阶段迁移恒 0**，
#   静默压掉真实迁移（该卡核心结论被清零）。
#   消费位核对（本轮全仓扫描）：`update_v8.py` L17 `RAW_DIR = ROOT / "raw_data"`、
#   L700 `sp = RAW_DIR / fname` ⇒ 它本就从 raw_data 读；`_make_lite` 无 SECTOR_RS 分支
#   （全透传）⇒ 新字段可直达 `data/SECTOR_RS.js`。
#   同步：`algorithms/stage_to_raw.py::SKIP_STAGE` 已登记 `sector_rs.json`（禁再搬 + 防
#   REF_DATE 回填覆盖真 K 线日），`guard_raw_freshness.py` 复用 SKIP_STAGE ⇒ 自动跳过。
OUT = os.path.join(BASE, "..", "raw_data", "sector_rs.json")
NEODATA_URL = "https://copilot.tencent.com/agenttool/v1/neodata"

# 2026-08-17 主人令：阶段快照存 raw_data/ 供前端"今日 vs 上次"对比
# 每次盘后跑成功时，把今日 phases append 到 sector_phase_history.json（云端持久化）
RAW_DIR = os.path.join(BASE, "..", "raw_data")
PHASE_HISTORY_PATH = os.path.join(RAW_DIR, "sector_phase_history.json")
PHASE_BUCKETS = ['主升', '启动', '震荡', '退潮', '底部']

# 2026-08-31 一劳永逸修复：阶段判定规则 v2
#   【v1 缺陷】退潮要求 d5<-1.5 且 d20<-5、底部要求 d5<-3 且 d20<-10（双负 AND）。
#     实测 90 个申万二级板块 min(pct_20d) = -5.12 → 退潮/底部两桶结构性永远为 0，
#     五桶退化成三桶；且"5日 -3.93% / 20日 +15.67%"这种教科书级【高位退潮】
#     被错分成【震荡】，会误导择时判断。
#   【v2 规则】短期 d5 决定"当下强弱"，中期 d20 决定"位置高低"，互斥且穷尽：
#     主升 = 短中期共振向上；启动 = 短期转强且中期未深跌（含低位启动）；
#     退潮 = 短期走弱（d20>0 高位退潮 / d20<0 持续退潮）；
#     底部 = 中期深跌且短期不再急跌（筑底钝化）；其余 = 震荡。
#   【防假迁移】规则变更会让"昨日快照(v1) vs 今日(v2)"产生大量伪迁移，
#     故快照写入 rule_ver，前端只在 rule_ver 相同时才做迁移对比。
#   ⚠️ 本函数必须与 index.html「板块资金趋势」卡阶段判定逐字一致，改一处必改两处。
PHASE_RULE_VER = 2


def _phase_of(s):
    """阶段判定 v2（与 index.html 板块资金趋势卡完全一致）。"""
    d5 = s.get('pct_5d') or 0
    d20 = s.get('pct_20d') or 0
    if d5 > 3 and d20 > 5:
        return '主升'
    if d5 > 1.5 and d20 > -8:
        return '启动'
    if d5 < -1.5:
        return '退潮'
    if d20 < -8:
        return '底部'
    return '震荡'


# ═══ 🐢 2026-12-10 主人令：坡度型主线识别（与 index.html::__isSlopeSec 逐字一致）═══
# 起因（主人原话「消费明年有可能成为类似银行的走势…我们为什么没发现这个主线走势？」）：
#   _phase_of 只测**速度**（5日 >3% 或 >1.5%），银行 5日 +0.02%、20日 +1.0% ⇒ 恒判「震荡」，
#   永远进不了主升/启动。而银行恰恰是全市场 60 日涨幅第一（+4.22%，90 个板块仅 3 个为正）。
#   ⇒ 慢牛在速度阈值下是**结构性隐形**的，不是阈值没调好，是判据维度缺一维。
# 本判据补的就是「坡度」这一维：长期为正 + 中期为正 + 近期未破坏 + 日均斜率温和。
#   实测 2026-12-10：命中 2 个（银行 斜率0.070%/日、黑色家电 0.061%/日），
#   白酒/贵金属/旅游（深坑启动）被正确排除 —— 因为它们 180 日仍为负，不是慢牛是反弹。
SLOPE_RULE_VER = 1


def _is_slope(s):
    """坡度型慢牛：60/90/180 日全为正 + 20 日与 5 日未破坏 + 日均斜率 ≤0.25%。

    与 _phase_of 并行、互不覆盖：主升/启动仍按速度判，本函数只补「慢而稳」这一类。
    """
    d5 = s.get('pct_5d') or 0
    d20 = s.get('pct_20d') or 0
    d60 = s.get('pct_60d') or 0
    d90 = s.get('pct_90d') or 0
    d180 = s.get('pct_180d') or 0
    if not (d60 > 0 and d90 > 0 and d180 > 0):
        return False
    if d20 <= -3 or d5 <= -3:
        return False
    slope = d60 / 60.0          # 日均涨幅（%）
    return 0 < slope <= 0.25    # 上限排除暴涨型（那归「主升」）


def _is_weekend_date(dstr):
    """字符串日期是否落在周末（A 股周末必无行情 ⇒ 该日快照必是前一交易日的重复）。"""
    try:
        return datetime.date.fromisoformat(str(dstr)[:10]).weekday() >= 5
    except Exception:
        return False


def _save_phase_snapshot(sectors, update_time_str, data_date_str):
    """把【数据日】的 phase 快照写入 raw_data/sector_phase_history.json（累积历史）。

    格式：{"version":1, "snaps":[{"date","update_time","phases":{name→phase}}]}
    同一数据日重复跑 → 覆盖当日；新一日 → append；**永久保留**（2026-09-16 主人令改）。

    🔴🔴 2026-09-19 一劳永逸（数据日口径，阿狸咪的工程师）：
      第三个参数原传 `now_str[:10]`（**生成日**）而非数据日。周末/节假日/盘中预跑都会
      写出与前一交易日**内容重复**的幻影快照。线上铁证（2026-09-19 07:5x 硬抓 Pages）：
        · `data/SECTOR_RS.js` → data_date=2026-09-19（**周六**，A 股无该日行情）
        · 快照 28 条内含 2026-09-19(周六) 与 2026-09-12(周六)
        · 09-19 与 09-18 逐板块 phase **90/90 完全一致**
        ⇒ 前端 `_prevSnap` 取到 09-18 ⇒ 板块周期卡「阶段迁移」恒 0，
          **压掉了 09-17→09-18 真实的 66 处迁移**（该卡的核心结论被静默清零）。
      现值改为传入「真 K 线日」（同花顺路径 = 各板块最后一根 K 线日期的众数），并顺带清污：
        ① 晚于数据日的快照：无未来数据日的快照 ⇒ 必为生成日误标，剔除；
        ② 周末日期的快照：周末无行情 ⇒ 必为前一交易日重复，剔除。
      合法快照**永久保留、不截断**（主人 2026-09-16 令不变）。
    """
    dd = str(data_date_str)[:10]
    phases = {s['name']: _phase_of(s) for s in sectors if s.get('name')}
    if not phases:
        log("  [phase_history] sectors 为空，跳过快照")
        return

    # 读现有
    history = {"version": 1, "snaps": []}
    if os.path.exists(PHASE_HISTORY_PATH):
        try:
            with open(PHASE_HISTORY_PATH, 'r', encoding='utf-8') as f:
                history = json.load(f)
        except Exception as e:
            log(f"  [phase_history] 读历史失败: {e}，重建")

    snaps = history.get("snaps", [])
    # 清污（先剔除非法项，再覆盖同一数据日）
    _kept, _dropped = [], []
    for _s in snaps:
        _sd = str(_s.get("date", ""))[:10]
        if (not _sd) or (_sd > dd) or _is_weekend_date(_sd):
            _dropped.append(_sd or "?")
            continue
        _kept.append(_s)
    if _dropped:
        log(f"  [phase_history] 剔除 {len(_dropped)} 条非法快照"
            f"（晚于数据日 {dd} / 周末重复）: {sorted(set(_dropped))}")
    snaps = _kept
    # 覆盖同一数据日
    snaps = [s for s in snaps if s.get("date") != dd]
    snaps.append({
        "date": dd,
        "update_time": update_time_str,
        "rule_ver": PHASE_RULE_VER,   # 2026-08-31：规则版本，前端只对比同版本快照防假迁移
        "phases": phases,
    })
    # 🔴 2026-09-16 主人令「放宽，用于累积」：取消 30 天截断，永久保留。
    #   原 `snaps = snaps[-30:]` 会把板块周期快照永久砍到 30 天，
    #   而板块周期（启动→退潮）往往跨数月 ⇒ 30 天根本看不出一个完整周期。
    #   ⚠️ 本文件是**累积型重要档案**，禁止再加任何 `[-N:]` 截断。
    #   # 永久保留（原为 snaps = snaps[-30:]）

    history["version"] = 1
    history["rule_ver"] = PHASE_RULE_VER
    history["snaps"] = snaps
    # 🛡 2026-11-25 小九的工程师（治本 crosslayer-deploy-block-1125，与
    #   v8/gen_sector_phase_history.py 同步修，杜绝同型 bug 二次出现）：
    #   本函数原本从不刷新顶层 update_time / republish_time ⇒ raw 顶层标签冻在
    #   最后一次全量写入（线上实证停 2026-11-23 01:22）⇒ v8_verify_layer_parity.py
    #   判「data 比 raw 新 = 真错位」永久阻断 build_deploy「部署到 main」。
    #   现同步刷新：沿用快照语义时刻 update_time_str（本链在 ubuntu UTC 与 cn Windows
    #   CST 双机轮流跑，故意不引入新的 now() 免时区漂移），data 重建取同一戳 ⇒ 恒对齐。
    history["update_time"] = update_time_str
    history["republish_time"] = update_time_str if len(update_time_str) > 16 else update_time_str + ":00"
    try:
        # 🔴🔴 2026-09-19（阿狸咪的工程师）：**必须显式 newline='\n'**。
        #   本文件由两条链在**两台不同 OS** 的机器上轮流写：
        #     · cn_fetch 主表 soft_6（runs-on: ubuntu-latest，写 LF）
        #     · 算法 A 批 v8_algo_cloud（runs-on: [self-hosted, cn] = Windows，写 CRLF）
        #   Windows 文本模式下 open(..., 'w') 默认把 \n 翻译成 os.linesep=\r\n ⇒
        #   每次换机器写就翻转行尾 ⇒ **整份文件逐行全变**（线上实测：每轮 4840 行
        #   无谓 diff，字节差恰 = 行数 2420 × 1，而内容其实只改了 1 行 update_time）。
        #   stage_to_raw.py L116 早已确立同一规范（「统一用 LF（newline='\n'），避免
        #   Windows 下 CRLF 与仓库原格式不一致产生巨量 diff」），本文件是漏网点。
        with open(PHASE_HISTORY_PATH, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
        log(f"  [phase_history] 已存数据日 {dd} 快照 ({len(phases)} 板块 phase)，共 {len(snaps)} 天")
    except Exception as e:
        log(f"  [phase_history] 写历史失败: {e}")

# 读取neodata token：环境变量 NEODATA_TOKEN 最优先（云端 secret 接线口，2026-12-16 补齐；
#   与 scripts/fetch_sector_leaders.py::_neo_token 同口径），其次仓库内 .neodata_token，再本地 12h 缓存
TOKEN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".neodata_token")
token = os.environ.get("NEODATA_TOKEN") or None
import time as _time
if not token and not os.path.exists(TOKEN_FILE):
    alt_paths = [
        "E:/workbuddy/resources/app.asar.unpacked/resources/builtin-skills/.neodata_token",
        os.path.expanduser("~/.workbuddy/.neodata_token"),
        os.path.expanduser("~/.workbuddy/skills/.neodata_token"),
    ]
    for p in alt_paths:
        if os.path.exists(p):
            try:
                with open(p) as f:
                    cache = json.load(f)
                    token = cache.get("token")
                    saved = cache.get("saved_at", 0)
                    if _time.time() - saved < 43200:
                        break
                    else:
                        token = None
            except:
                continue
elif not token:
    try:
        with open(TOKEN_FILE) as f:
            cache = json.load(f)
            token = cache.get("token")
    except:
        with open(TOKEN_FILE) as f:
            token = f.read().strip()

def log(msg):
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {msg}")

def query_neodata(query_text):
    try:
        body = {"query": query_text, "channel": "neodata", "sub_channel": "workbuddy"}
        hdrs = {"Authorization": f"Bearer {token}", "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0"}
        if req is not None:
            resp = req.post(NEODATA_URL, json=body, headers=hdrs, timeout=30)
            if resp.status_code != 200:
                return []
            data = resp.json()
        else:
            rq = urllib.request.Request(NEODATA_URL, data=json.dumps(body).encode("utf-8"),
                                        headers=hdrs, method="POST")
            op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            with op.open(rq, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
        if not data.get("suc"): return []
        return data.get("data", {}).get("apiData", {}).get("apiRecall", [])
    except: return []

def _find_col(headers, *patterns):
    """根据表头关键字找列索引，返回第一个匹配，未找到返回None"""
    for i, h in enumerate(headers):
        h = str(h).replace("涨跌幅", "").replace("涨幅", "").strip()
        for p in patterns:
            if p in h:
                return i
    return None

def parse_ranking(api_recall):
    """解析行业涨跌幅排行表格，基于表头识别列（兼容 5/20/52 和 5/20/30/60/90/180/52w 两种格式）"""
    results = []
    seen = set()
    for item in api_recall:
        if "排行" not in item.get("type", ""): continue
        content = item.get("content", "")
        lines = content.strip().split("\n")
        col_idx = None
        for line in lines:
            cols = [c.strip() for c in line.split("|")]
            if ":---:" in line:
                # 上一行是表头
                break
            if any(k in line for k in ["名称", "板块", "行业"]):
                # 当前行是表头，记录下来
                col_idx = {key: _find_col(cols, *patterns) for key, patterns in {
                    "name": ["名称", "板块", "行业"],
                    "pct_day": ["当日", "当天", "今日"],
                    "pct_5d": ["5日", "5天"],
                    "pct_20d": ["20日", "20天"],
                    "pct_30d": ["30日", "30天"],
                    "pct_60d": ["60日", "60天"],
                    "pct_90d": ["90日", "90天"],
                    "pct_180d": ["180日", "180天", "半年"],
                    "pct_52w": ["52周", "一年", "近一年", "年初至今"],
                }.items()}
        if not col_idx or col_idx.get("name") is None:
            continue
        name_i = col_idx["name"]
        for line in lines:
            cols = [c.strip() for c in line.split("|")]
            if len(cols) <= name_i: continue
            if ":---:" in line: continue
            if "名称" in cols[name_i] or "板块" in cols[name_i] or "行业" in cols[name_i]: continue
            name = cols[name_i]
            if not name or name in seen: continue
            seen.add(name)
            row = {"name": name}
            for key, i in col_idx.items():
                if key == "name" or i is None: continue
                v = cols[i] if i < len(cols) else ""
                try:
                    row[key] = float(v) if v and v != '-' else None
                except:
                    row[key] = None
            # 至少有一个周期字段才保留
            if any(k.startswith("pct_") and row.get(k) is not None for k in row):
                results.append(row)
    return results

def get_index_pct(api_recall):
    """从neodata OHLCV表格提取指数各周期涨跌（累加最近N日涨跌幅）。需要至少252个交易日才能算52周。"""
    idx = {"sh": None, "hs300": None}

    for item in api_recall:
        content = item.get("content", "")
        name = ""
        if "股票名称：上证指数" in content:
            name = "sh"
        elif "股票名称：沪深300" in content:
            name = "hs300"
        else:
            continue

        # 解析OHLCV表格：分隔线后 col[4] 是单日涨跌幅
        daily_pcts = []
        last_date = None
        past_sep = False
        for line in content.split("\n"):
            line = line.strip()
            if ":---:" in line:
                past_sep = True
                continue
            if not past_sep:
                continue
            if "省略" in line or "未开盘" in line:
                continue
            cols = [c.strip() for c in line.split("|")]
            if len(cols) < 5:
                continue
            # 🔴 2026-09-19：机会性提取该行的日期（前 3 列里找 YYYY-MM-DD）。
            #   找到就用作数据日；找不到保持 None ⇒ 上游标 fetch_fallback，**不猜**。
            for _c in cols[:3]:
                _dm = re.search(r"(\d{4})[-/](\d{1,2})[-/](\d{1,2})", _c)
                if _dm:
                    last_date = "%s-%02d-%02d" % (_dm.group(1), int(_dm.group(2)), int(_dm.group(3)))
                    break
            try:
                pct_str = cols[4]
                if pct_str and pct_str not in ('-', '--', ''):
                    pct = float(pct_str)
                    daily_pcts.append(pct)
            except:
                continue

        if daily_pcts:
            n = len(daily_pcts)
            def sum_pct(offset):
                return round(sum(daily_pcts[-offset:]), 2) if n >= offset else round(sum(daily_pcts), 2)
            idx.setdefault("_date", {})[name] = last_date
            idx[name] = {
                "5d": sum_pct(5), "20d": sum_pct(20), "30d": sum_pct(30),
                "60d": sum_pct(60), "90d": sum_pct(90), "180d": sum_pct(180), "52w": sum_pct(252),
                "name": "上证指数" if name == "sh" else "沪深300"
            }

    return idx

def main():
    log("板块相对强度抓取...")
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # ===== 主方案: neodata API =====
    if token:
        # 查涨幅（请求全周期列）
        up_data = query_neodata("今日A股行业板块涨幅排名TOP15，显示5日、20日、30日、60日、90日、180日、52周涨跌幅")
        # 查跌幅
        down_data = query_neodata("今日A股行业板块跌幅排名TOP15，显示5日、20日、30日、60日、90日、180日、52周涨跌幅")
        # 查指数全周期涨跌（至少252个交易日才能算52周；请求近一年）
        sh_data = query_neodata("上证指数近一年每个交易日单日涨跌幅数据")
        hs300_data = query_neodata("沪深300指数近一年每个交易日单日涨跌幅数据")
        index_data = sh_data + hs300_data

        sectors = parse_ranking(up_data + down_data)
        log(f"✓ neodata 获取到 {len(sectors)} 个行业板块")

        # 解析指数基准
        idx = get_index_pct(index_data)
        benchmark = idx.get("hs300") or idx.get("sh")
        if not benchmark:
            log("⚠️ 无法获取指数基准数据，相对强度不可用")
            benchmark = {"5d": 0, "20d": 0, "30d": 0, "60d": 0, "90d": 0, "180d": 0, "52w": 0, "name": "未知"}

        # 检查是否拿到全周期字段（至少要有30/60/90/180才认为满足本次需求）
        has_long_windows = sectors and all(
            any(s.get(f"pct_{k}") is not None for s in sectors[:3])
            for k in ["30d", "60d", "90d", "180d", "52w"]
        )

        if len(sectors) >= 10 and has_long_windows:
            log(f"✓ 基准指数: {benchmark['name']} 5日{benchmark['5d']:.2f}% 20日{benchmark['20d']:.2f}% 52周{benchmark['52w']:.2f}%")
            _neo_dd = (idx.get("_date") or {}).get("hs300") or (idx.get("_date") or {}).get("sh")
            result = _build_result(sectors, benchmark, now_str, source="neodata", data_date=_neo_dd)
            # 同快照：OUT 现为多行产物（直写 raw_data/sector_rs.json），行尾同样必须锁 LF。
            with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            log(f"✅ 已保存 (来源: neodata, {len(sectors)}板块, 数据日 {result.get('data_date')}"
                f" [{result.get('data_date_source')}])")
            _save_phase_snapshot(sectors, now_str, result.get("data_date") or now_str[:10])
            record_success(__file__)
            return
        else:
            if len(sectors) < 10:
                log(f"⚠️ neodata 只返回 {len(sectors)} 个板块，切换到备用方案...")
            else:
                log("⚠️ neodata 未返回全周期字段（30/60/90/180/52w），切换到备用方案...")

    # ===== 备用方案1: 同花顺行业板块直连（2026-12-16 新增；不依赖 akshare/东财/token） =====
    log("⚠️ 使用备用方案: 同花顺行业板块(直连)...")
    try:
        result = _fetch_via_ths_direct(now_str)
        if result:
            with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            log(f"✅ 已保存 (来源: {result.get('source')}, {len(result.get('sectors',[]))}板块, "
                f"数据日 {result.get('data_date')} [{result.get('data_date_source')}])")
            _save_phase_snapshot(result.get("sectors", []), now_str,
                                 result.get("data_date") or now_str[:10])
            record_success(__file__)
            return
        log("❌ 同花顺直连返回空，继续尝试 akshare 备用")
    except Exception as e:
        log(f"❌ 同花顺直连失败: {type(e).__name__}: {e}")

    # ===== 备用方案2: 同花顺(akshare) =====
    log("⚠️ 使用备用方案: 同花顺行业板块(akshare)...")
    try:
        import akshare as ak
        result = _fetch_via_ths(now_str)
        # 🔴 2026-09-19：`_build_result` 在 sectors 全空时返回 None，其注释明写「拒绝写盘、
        #   保留上一版」—— 但原调用方直接 json.dump(None) ⇒ 把产物写成字面量 `null`，
        #   正好**覆盖**了它声称要保留的上一版（自相矛盾）。此处按注释语义落地。
        if not result:
            log("❌ 同花顺返回空：按 _build_result 声明语义**保留上一版**（不写盘、不留快照）")
            record_failure(__file__, "同花顺返回 0 个板块，按语义保留上一版")
            return
        with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        log(f"✅ 已保存 (来源: 同花顺, {len(result.get('sectors',[]))}板块, "
            f"数据日 {result.get('data_date')} [{result.get('data_date_source')}])")
        _save_phase_snapshot(result.get("sectors", []), now_str,
                             result.get("data_date") or now_str[:10])
        record_success(__file__)
        return
    except Exception as e:
        log(f"❌ 备用方案也失败: {e}")

    # ===== 全部失败：保留上一版（不写空结构！）=====
    # 🔴 2026-12-16 修复：旧版此处把 data_available=false / sectors=[] 的**空结构直接覆盖** OUT，
    #   12-10 23:47 起连续 5 天把原本完好的板块相对强度洗成空 → SECTOR_LEADERS 停在 12-09、
    #   前端板块资金趋势/龙头股/裁决卡全部退化。失败时应保留上一版（数据日变旧由新鲜度闸门识别），
    #   仅在 OUT 根本不存在时才写空结构占位。
    log("⚠️ 所有数据源均失败，保留上一版（不覆盖有效产物）")
    record_failure(__file__, "所有数据源均失败，保留上一版")
    if not os.path.exists(OUT):
        empty_lists = {f"strong_{k}": [] for k, _ in WINDOWS}
        empty_lists.update({f"strong_relative_{k}": [] for k, _ in WINDOWS})
        result = {"update_time": now_str, "data_date": now_str[:10], "data_available": False, "sectors": [], "weak_5d": [], "anti_drop": [],
                  "index": {}, **empty_lists}
        with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        log("  （OUT 不存在，写入占位空结构）")


WINDOWS = [
    ("5d", 5), ("20d", 20), ("30d", 30), ("60d", 60),
    ("90d", 90), ("180d", 180), ("52w", 252)
]

def _build_result(sectors, benchmark, now_str, source="unknown", data_date=None):
    """构建最终结果 JSON（支持 5/20/30/60/90/180日及52周）

    data_date：**数据自身日**（真 K 线日）。取不到时回退 `now_str[:10]`（生成日）并把
      data_date_source 标成 fetch_fallback —— 让下游一眼区分「真值 / 推断值」，
      而不是把生成日冒充数据日（2026-09-19 阿狸咪修的就是这条）。
    """
    for s in sectors:
        for key, _ in WINDOWS:
            pct_f = f"pct_{key}"
            rel_f = f"relative_{key}"
            if s.get(pct_f) is not None:
                s[rel_f] = round(s[pct_f] - benchmark.get(key, 0), 2)
            else:
                s[rel_f] = None
        # 🐢 2026-12-10：坡度型标记（慢牛）——与 phase 并行、互不覆盖，见 _is_slope()
        s["slope"] = _is_slope(s)

    # 🔴 2026-09-08 一劳永逸「禁止假绿灯」：原实现无条件 data_available=True，
    #    同花顺源不可达时（云端美国 IP 常态）sectors 全空仍宣称有数据 → 板块卡空白
    #    但健康面板判新鲜。现：取数为空即标记不可用并拒绝写盘（保留上一版）。
    if not sectors:
        log(f"❌ 板块数据全空（来源 {source} 返回 0 个板块），拒绝写盘："
            f"不产出空 SECTOR_RS 污染前端（保留上一版）")
        return None
    _dd = str(data_date)[:10] if data_date else now_str[:10]
    result = {
        "update_time": now_str,
        # 2026-08-18 补：板块周期卡比对锚点；2026-09-19 修为**真 K 线日**（原为生成日）
        "data_date": _dd,
        # kline=真值（来自 K 线最后日期）｜fetch_fallback=推断值（只知生成日，下游勿当事实）
        "data_date_source": "kline" if data_date else "fetch_fallback",
        # 抓取日（事实）——与数据日**分开命名**，避免下游把两者混用
        "fetch_date": now_str[:10],
        "data_available": True,
        "source": source,
        "sectors": sectors,
    }

    # 各周期涨幅榜 / 相对强度榜
    for key, _ in WINDOWS:
        pct_f = f"pct_{key}"
        rel_f = f"relative_{key}"
        result[f"strong_{key}"] = sorted(
            [s for s in sectors if s.get(pct_f) is not None],
            key=lambda x: x[pct_f], reverse=True
        )[:10]
        result[f"strong_relative_{key}"] = sorted(
            [s for s in sectors if s.get(rel_f) is not None],
            key=lambda x: x[rel_f], reverse=True
        )[:10]

    # 5日跌幅榜
    result["weak_5d"] = sorted(
        [s for s in sectors if s.get("pct_5d") is not None],
        key=lambda x: x["pct_5d"]
    )[:10]

    # 抗跌榜（20日跌幅但相对强度最高）
    anti_drop_candidates = [s for s in sectors if s.get("pct_20d") is not None and s.get("relative_20d") is not None and s["pct_20d"] < 0]
    result["anti_drop"] = sorted(anti_drop_candidates, key=lambda x: x["relative_20d"], reverse=True)[:10]

    result["index"] = {"name": benchmark.get("name", "未知")}
    for key, _ in WINDOWS:
        result["index"][f"pct_{key}"] = benchmark.get(key, 0)

    # 🐢 2026-12-10 坡度型慢牛清单（与 index.html::__isSlopeSec 同规则、同数据）
    #   直接落盘供健康检查/运维页/文档读取，避免各自重算一套（历史教训：同一规则三副本漂移）
    result["slope_rule_ver"] = SLOPE_RULE_VER
    result["slope_sectors"] = [
        {"name": s.get("name"),
         "pct_5d": s.get("pct_5d"), "pct_20d": s.get("pct_20d"),
         "pct_60d": s.get("pct_60d"), "pct_90d": s.get("pct_90d"),
         "pct_180d": s.get("pct_180d"),
         "slope_per_day": round((s.get("pct_60d") or 0) / 60.0, 3)}
        for s in sectors if s.get("slope")
    ]
    result["slope_sectors"].sort(key=lambda x: -(x.get("pct_60d") or 0))

    return result


# ═══ 🆕 2026-12-16 同花顺行业板块「直连」源（不依赖 akshare / 东财 push2 / token）═══
# 断供根因：fetch_sector_rs 自 2026-12-10 23:47 起连续写空结构（data_available=false, sectors=[]）——
#   ① 主源 neodata 无 token（仓库内无 .neodata_token，workflow soft_6 也未注入 NEODATA_TOKEN env）；
#   ② 备源 akshare(同花顺) 云端跑失败（q.10jqka 对无 UA 请求 403 等）；③ 失败分支把空结构覆盖旧产物，
#   导致 data/SECTOR_RS.js 全空 → SECTOR_LEADERS 停在 12-09，下游「板块资金趋势」「龙头股」「裁决卡」全空/陈旧。
# 修法：直接用标准库抓同花顺行业列表 + 行业指数日 K（d.10jqka.com.cn/v6/line/bk_<code>/01/<year>.js，
#   2026-12-16 本机实测 200，q.10jqka 带 UA/Referer 亦 200）；自算 5/20/30/60/90/180/52w 涨跌，
#   基准用新浪指数日 K（sh000001 / sh000300，本机+云端均可达）。无 token、无 pandas/requests 依赖。
THS_LIST_URL = "https://q.10jqka.com.cn/thshy/"
THS_LINE_URL = "https://d.10jqka.com.cn/v6/line/bk_%s/01/%d.js"
THS_LIST_CACHE = os.path.join(RAW_DIR, "ths_industry_list.json")
SINA_KLINE_URL = ("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/"
                  "CN_MarketData.getKLineData?symbol=%s&scale=240&ma=no&datalen=320")
_HTTP_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_HTTP_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

# 列表页抓不到时的兜底（2026-12-16 从 q.10jqka.com.cn/thshy/ 实测 90 个行业，名称=同花顺行业名，
#   与旧 akshare 源 name 空间完全一致，保证下游 SECTOR_LEADERS/前端匹配不漂移）
THS_INDUSTRY_FALLBACK = {
    "881101": "种植业与林业", "881102": "养殖业", "881103": "农产品加工", "881105": "煤炭开采加工",
    "881107": "油气开采及服务", "881108": "化学原料", "881109": "化学制品", "881112": "钢铁",
    "881114": "金属新材料", "881115": "建筑材料", "881116": "建筑装饰", "881117": "通用设备",
    "881118": "专用设备", "881121": "半导体", "881122": "光学光电子", "881123": "其他电子",
    "881124": "消费电子", "881125": "汽车整车", "881126": "汽车零部件", "881128": "汽车服务及其他",
    "881129": "通信设备", "881130": "计算机设备", "881131": "白色家电", "881132": "黑色家电",
    "881133": "饮料制造", "881134": "食品加工制造", "881135": "纺织制造", "881136": "服装家纺",
    "881137": "造纸", "881138": "包装印刷", "881139": "家居用品", "881140": "化学制药",
    "881141": "中药", "881142": "生物制品", "881143": "医药商业", "881144": "医疗器械",
    "881145": "电力", "881146": "燃气", "881148": "港口航运", "881149": "公路铁路运输",
    "881151": "机场航运", "881152": "物流", "881153": "房地产", "881155": "银行",
    "881156": "保险", "881157": "证券", "881158": "零售", "881159": "贸易",
    "881160": "旅游及酒店", "881162": "通信服务", "881164": "文化传媒", "881165": "综合",
    "881166": "军工装备", "881167": "非金属材料", "881168": "工业金属", "881169": "贵金属",
    "881170": "小金属", "881171": "自动化设备", "881172": "电子化学品", "881173": "小家电",
    "881174": "厨卫电器", "881175": "医疗服务", "881177": "互联网电商", "881178": "教育",
    "881179": "其他社会服务", "881180": "石油加工贸易", "881181": "环境治理", "881182": "美容护理",
    "881263": "农化制品", "881264": "化学纤维", "881265": "塑料制品", "881266": "橡胶制品",
    "881267": "能源金属", "881268": "工程机械", "881269": "轨交设备", "881270": "元件",
    "881271": "IT服务", "881272": "软件开发", "881273": "白酒", "881274": "影视院线",
    "881275": "游戏", "881276": "军工电子", "881277": "电机", "881278": "电网设备",
    "881279": "光伏设备", "881280": "风电设备", "881281": "电池", "881282": "其他电源设备",
    "881283": "多元金融", "881284": "环保设备",
}


def _http_get_bytes(url, referer="https://q.10jqka.com.cn/", timeout=15, retry=3):
    last = None
    for i in range(retry):
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": _HTTP_UA, "Referer": referer})
            with _HTTP_OPENER.open(rq, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e
            time.sleep(0.3 * (i + 1))
    raise last


def _jsonp_obj(txt):
    i = txt.find("(")
    j = txt.rfind(")")
    if i < 0 or j <= i:
        raise ValueError("bad jsonp")
    return json.loads(txt[i + 1:j])


def _ths_industry_list():
    """返回 {代码: 行业名}；优先实时抓列表页，失败读缓存，再失败用内置 90 行业兜底。"""
    try:
        s = _http_get_bytes(THS_LIST_URL).decode("gbk", "replace")
        out = {}
        for code, name in re.findall(r'detail/code/(\d{6})/"[^>]*>([^<]{1,20})<', s):
            name = name.strip()
            if name and any("\u4e00" <= ch <= "\u9fff" for ch in name):
                out.setdefault(code.strip(), name)
        if len(out) >= 50:
            try:
                with open(THS_LIST_CACHE, "w", encoding="utf-8", newline="\n") as f:
                    json.dump(out, f, ensure_ascii=False, indent=1)
            except Exception:
                pass
            log(f"  同花顺行业列表(在线) {len(out)} 个")
            return out
        log(f"  ⚠️ 同花顺行业列表解析仅 {len(out)} 个，转兜底")
    except Exception as e:
        log(f"  ⚠️ 同花顺行业列表在线抓取失败: {type(e).__name__}: {str(e)[:60]}")
    try:
        with open(THS_LIST_CACHE, encoding="utf-8") as f:
            d = json.load(f)
        if isinstance(d, dict) and len(d) >= 50:
            log(f"  同花顺行业列表(缓存) {len(d)} 个")
            return d
    except Exception:
        pass
    log(f"  同花顺行业列表(内置兜底) {len(THS_INDUSTRY_FALLBACK)} 个")
    return dict(THS_INDUSTRY_FALLBACK)


def _ths_year_rows(code, year):
    txt = _http_get_bytes(THS_LINE_URL % (code, year)).decode("utf-8", "replace")
    j = _jsonp_obj(txt)
    out = []
    for line in (j.get("data") or "").split(";"):
        p = line.split(",")
        if len(p) >= 5 and len(p[0]) == 8 and p[0].isdigit():
            try:
                out.append((p[0], float(p[4])))   # 日期, 收盘
            except Exception:
                pass
    return out


def _ths_board_stat(code, name, now_dt):
    """同花顺行业指数各周期涨跌幅（收盘价口径，与旧 akshare THS 源一致）。"""
    rows = {}
    y = now_dt.year
    while y >= now_dt.year - 3 and len(rows) < 280:
        try:
            for d, c in _ths_year_rows(code, y):
                rows[d] = c
        except Exception:
            pass
        y -= 1
    if len(rows) < 2:
        return None
    ds = sorted(rows)
    closes = [rows[d] for d in ds]
    n = len(closes)

    def pct(off):
        return round((closes[-1] - closes[-off - 1]) / closes[-off - 1] * 100, 2) if n >= off + 1 else None

    return {
        "name": name, "_date": ds[-1],
        "pct_day": pct(1), "pct_5d": pct(5), "pct_20d": pct(20), "pct_30d": pct(30),
        "pct_60d": pct(60), "pct_90d": pct(90), "pct_180d": pct(180), "pct_52w": pct(252),
    }


def _sina_index_benchmark():
    """新浪指数日 K（sh000300 沪深300 优先，sh000001 兜底）→ benchmark 各周期涨跌幅。"""
    for sym, nm in (("sh000300", "沪深300"), ("sh000001", "上证指数")):
        try:
            raw = _http_get_bytes(SINA_KLINE_URL % sym, referer="https://finance.sina.com.cn/").decode("utf-8", "replace")
            rows = json.loads(raw)
            if not isinstance(rows, list) or len(rows) < 2:
                continue
            closes = [float(r["close"]) for r in rows if r.get("close") is not None]
            n = len(closes)
            def pct(off):
                return round((closes[-1] - closes[-off - 1]) / closes[-off - 1] * 100, 2) if n >= off + 1 else None
            b = {"name": nm}
            for off in (5, 20, 30, 60, 90, 180, 252):
                v = pct(off)
                b[f"{off}d" if off != 252 else "52w"] = v if v is not None else 0
            return b
        except Exception as e:
            log(f"  ⚠️ 新浪指数 {sym} 基准失败: {type(e).__name__}: {str(e)[:60]}")
    return {"name": "指数基准缺失", "5d": 0, "20d": 0, "30d": 0, "60d": 0, "90d": 0, "180d": 0, "52w": 0}


def _fetch_via_ths_direct(now_str):
    """同花顺行业板块直连（90 行业 × 近两年日 K，ThreadPool 并发 8）。"""
    now_dt = datetime.datetime.strptime(now_str, "%Y-%m-%d %H:%M") if now_str else datetime.datetime.now()
    boards = _ths_industry_list()
    sectors = []
    kdates = []
    fails = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(_ths_board_stat, code, name, now_dt): (code, name) for code, name in boards.items()}
        for fu in as_completed(futs):
            code, name = futs[fu]
            try:
                row = fu.result()
            except Exception as e:
                row = None
                fails.append((code, name, str(e)[:40]))
            if not row:
                continue
            kdates.append(row.pop("_date"))
            sectors.append(row)
    log(f"  同花顺直连: 成功 {len(sectors)}/{len(boards)} 板块" + (f"，失败 {len(fails)} 例: {fails[:2]}" if fails else ""))
    if not sectors:
        return None
    kdate = None
    if kdates:
        kdate = Counter(kdates).most_common(1)[0][0]
        kdate = f"{kdate[:4]}-{kdate[4:6]}-{kdate[6:8]}"
        log(f"  真 K 线日(众数) = {kdate}（样本 {len(kdates)} 板块，日期集合 {len(set(kdates))} 个）")
    benchmark = _sina_index_benchmark()
    log(f"  基准指数: {benchmark.get('name')} 5日{benchmark.get('5d')}% 20日{benchmark.get('20d')}% 52周{benchmark.get('52w')}%")
    return _build_result(sectors, benchmark, now_str, source="同花顺(直连)", data_date=kdate)


def _fetch_via_ths(now_str):
    """备用方案：通过同花顺获取行业板块数据（400日历史，覆盖30/60/90/180日及52周）"""
    import akshare as ak
    from datetime import timedelta

    end_d = datetime.datetime.now().strftime("%Y%m%d")
    start_d_400 = (datetime.datetime.now() - timedelta(days=400)).strftime("%Y%m%d")

    # 1. 获取行业板块列表
    board_list = ak.stock_board_industry_name_ths()
    board_names = board_list['name'].tolist()
    total = len(board_names)
    log(f"  同花顺行业列表: {total} 个板块")

    # 2. 逐个获取历史数据计算涨跌幅
    sectors = []
    _kdates = []      # 🔴 2026-09-19：各板块**最后一根 K 线日期**，用于求真数据日
    for i, name in enumerate(board_names):
        try:
            df = ak.stock_board_industry_index_ths(symbol=name, start_date=start_d_400, end_date=end_d)
            if df is None or len(df) < 2:
                continue
            df['日期'] = pd.to_datetime(df['日期']) if '日期' in df.columns else pd.to_datetime(df.index)
            try:
                _kdates.append(df['日期'].iloc[-1].strftime("%Y-%m-%d"))
            except Exception:
                pass

            closes = df['收盘价'].values
            n = len(closes)
            def pct(offset):
                return round((closes[-1] - closes[-offset-1]) / closes[-offset-1] * 100, 2) if n >= offset + 1 else None

            pct_day = pct(1) if n >= 2 else None
            sectors.append({
                "name": name,
                "pct_day": pct_day,
                "pct_5d": pct(5),
                "pct_20d": pct(20),
                "pct_30d": pct(30),
                "pct_60d": pct(60),
                "pct_90d": pct(90),
                "pct_180d": pct(180),
                "pct_52w": pct(252)
            })

            if (i+1) % 20 == 0 or i == total - 1:
                log(f"  进度 {i+1}/{total} ({name})")
        # 🔴 2026-09-08：原裸 `except: continue` 让失败完全静默（同花顺不可达时
        #    全灭也只打印「成功获取 0 个」）。改为显式记录，失败可见。
        except Exception as _e:
            log(f"  ⚠️ {name} 取数失败: {type(_e).__name__}: {str(_e)[:60]}")
            continue

    log(f"  ✓ 成功获取 {len(sectors)} 个板块数据")

    # 🔴 2026-09-19：真数据日 = 各板块最后一根 K 线日期的**众数**。
    #   用众数而非 max：个别板块停牌/缺档时 max 会把离群日误当全局数据日。
    _kdate = None
    if _kdates:
        _kdate = Counter(_kdates).most_common(1)[0][0]
        _uq = sorted(set(_kdates))
        log(f"  真 K 线日(众数) = {_kdate}（样本 {len(_kdates)} 板块，日期集合 {len(_uq)} 个，"
            f"尾部 {_uq[-3:]}）")
    else:
        log("  ⚠️ 未取到任何 K 线日期 ⇒ data_date 回退生成日并标 fetch_fallback")

    # 3. 获取指数基准（用上证指数）
    try:
        sh_df = ak.stock_board_industry_index_ths(symbol='上证指数', start_date=start_d_400, end_date=end_d)
        closes = sh_df['收盘价'].values
        n = len(closes)
        def bench_pct(offset):
            return round((closes[-1] - closes[-offset-1]) / closes[-offset-1] * 100, 2) if n >= offset + 1 else 0
        benchmark = {
            "name": "上证指数",
            "5d": bench_pct(5), "20d": bench_pct(20), "30d": bench_pct(30),
            "60d": bench_pct(60), "90d": bench_pct(90), "180d": bench_pct(180),
            "52w": bench_pct(252)
        }
    except:
        benchmark = {"name": "上证指数(近似)", "5d": 0, "20d": 0, "30d": 0, "60d": 0, "90d": 0, "180d": 0, "52w": 0}

    return _build_result(sectors, benchmark, now_str, source="同花顺", data_date=_kdate)

if __name__ == "__main__":
    main()
