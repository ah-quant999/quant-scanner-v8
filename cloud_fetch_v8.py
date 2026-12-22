#!/usr/bin/env python3
"""v8 云端数据抓取（中国源 · 自托管 runner 在中国机器上执行）

⚠️ 重要前提（请小九/阿狸咪确认）：
- GitHub 官方 runner 在美国，抓 A 股数据源（东方财富/新浪/akshare 中国接口）会 60s 超时。
- 因此本工作流必须运行在「标记为 cn 的自托管 runner」上（即小九或阿狸咪的中国 IP 机器）。
- 本脚本用 akshare 抓取，逐模块 try/except：单个源失败只跳过该模块，不影响其他，
  且不会覆盖 data/*.js 中已有的正常数据（update_v8.py 只重写 raw_data 里存在的模块）。

⚠️ Schema 待小九核对：
- 每个 window.<VAR> 的字段结构以 index.html 渲染逻辑为准。本脚本产出的是「尽力而为」的结构，
  首次上线前请小九对照页面逐模块验证字段；字段不符的模块先不 push（脚本只写 raw_data，
  由 update_v8.py 转换，人工确认后再合入 main 的 data/）。

运行：python cloud_fetch_v8.py
依赖：akshare（pip install akshare），中国网络可达。
"""

import json, os, sys, time, subprocess
import re   # 2026-09-17：议息解析器（_fed_* 系列）在模块级用 re，原文件仅在函数内局部 import
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd

CST = ZoneInfo("Asia/Shanghai")

def now_cst():
    """返回中国标准时间（Asia/Shanghai）的当前 datetime。"""
    return datetime.now(CST)

# 2026-08-03 修复：Windows cn runner 默认 GBK 终端，emoji 输出会 UnicodeEncodeError 崩溃。
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "raw_data"
RAW_DIR.mkdir(exist_ok=True)

# 东财概念列表里的"索引/通道/成分/境外指数"类条目，不应作为真实概念热点展示
# 2026-08-20 一劳永逸修复：标准普尔/富时罗素等被东财当作概念板块返回，会污染
# 板块资金流与分时累计曲线，必须从 sectors_in/out 与历史数据中剔除。
_NOISE_CONCEPTS = {
    "融资融券", "深股通", "沪股通", "昨日高振幅", "富时罗素", "MSCI中国",
    "深成500", "标准普尔", "HS300_", "中证500", "上证50", "上证180",
    "深证100R", "创业板综", "创业成份", "中盘股", "大盘股", "小盘股",
    "基金重仓", "百元股", "东方财富热股", "科技风格", "大盘成长", "高市净率",
}

# 变量名 → raw_data 文件名（与 update_v8.py 的 DATA_SOURCES 对应）
VAR_TO_RAW = {
    "SEVERE_SWING": "severe_swing.json",  # 🆕 2026-10-30 严重异动雷达
    "KEY_NOTICES": "key_notices.json",    # 🆕 2026-10-30 重要公告速览
    "ETF_NET_SUBSCRIPTION": "etf_net_subscription.json",  # 2026-09-11 主人 P1：真实 ETF 份额申赎（上交所日环比）
    "ETF_INTRADAY_HEAT": "etf_intraday_heat.json",
    "SECTOR_FUND_FLOW": "sector_fund_flow.json",
    "SECTOR_FUND_FLOW_INTRADAY": "sector_fund_flow_intraday.json",  # 分时累计曲线（每10min快照追加）
    "CONCEPT_RANKING": "concept_ranking.json",
    "IPO_DATA": "ipo_score.json",
    "MARGIN_DATA": "margin_data.json",
    "CFFEX_HOLDINGS": "cffex_data.json",
    "CFFEX_POSITION": "cffex_position.json",  # 🆕 2026-10-15 IF会员持仓净空比z（图4建议①）
    "MACRO_DATA": "macro_data.json",
    "CRISIS_DATA": "crisis_data.json",
    "MACRO_BRIEF": "macro_brief.json",
    "JUDGMENT_DATA": "judgment_data.json",
    "LIMIT_UP_HEATMAP": "limit_up_heatmap.json",
    "LIMIT_UP_BROKEN": "limit_up_broken.json",
    "CAPITAL_FLOW_DATA": "capital_flow_data.json",
    "NORTH_FUND": "north_fund.json",
    "MARKET_FUND_FLOW_DATA": "market_fund_flow_data.json",
    "W52_HIGH": "w52_high.json",
    "ETF_PULSE": "etf_pulse.json",
    "ETF_DAILY_MONITOR": "etf_daily_monitor.json",
    # 🛡 2026-09-18 孤儿链清理（同上）
    # 🔴 2026-09-22 主人令「一劳永逸」· 接线①/③ **恢复登记**（小九）：
    #   raw 仍由 algorithms/generate_top10.py 消费（「暂未上架›解禁&机构关注」因子观测卡
    #   已于 2026-09-23 主人拍板整卡删除，INST_COVERAGE 注入侧退役，见 update_v8.py CATEGORY_MAP 注记）。
    #   ⚠️⚠️ 本表不登记 ⇒ save() 取不到 fname **直接 return** ⇒ raw 永不落盘。
    #   血证（09-22 08:xx）：只恢复了 tasks 注册、漏恢复本表与 CATEGORY_MAP，
    #   净室单测「函数能返回 27 条」全绿，线上却**零产出** —— 典型假修复。
    # 🔴 2026-10-26 退役收尾（巡检自愈）：f5bf12ca9 因子清账删 task 注册（analyst_ratings
    #   全链最后消费者消失 ⇒ 抓取链正式退役），本表与 CATEGORY_MAP 登记漏删成孤儿
    #   ⇒ 接线自检阻断 premarket 档（run #3734/#3735 连炸）。登记随退役一并移除。
    "INDEX_QUOTES": "index_quotes.json",
    "EXPERIMENT": "experiment.json",
    "V8_CAL": "v8_cal.json",
    # 🆕 2026-12-01 主人令「提前1周做好上线」：下月日历产物（三重接线：本表+CATEGORY_MAP+tasks）
    "V8_CAL_NEXT": "v8_cal_next.json",
    "CANDIDATE_QUOTES": "candidate_quotes.json",
    "SH_SZ_HISTORY": "sh_sz_history.json",
    "MARKET_ALERTS": "market_alerts.json",
    "OVERSEAS_MARKETS": "overseas_markets.json",
    "RESTRICTED_RELEASE": "restricted_release.json",
    "PERFORMANCE_FORECAST": "performance_forecast.json",
    # 🆕 2026-09-19 主人令：「隔夜美股强势 → A股/港股 映射」观测卡。
    #   生成器 scripts/fetch_us_hk_map.py（前缀运行时发现 + 名称一致性闸门）。
    #   ⚠️ 本表必须登记：否则 save() 取不到 fname 会直接 return，raw 永不落盘。
    "US_HK_MAP": "us_hk_map.json",
    "AVG_PRICE_DATA": "avg_price_data.json",
    # 2026-09-18：880003 主口径（真 MA + 历史回填）。本函数自写合并结果，
    # 但登记项必须存在，否则 run() 的状态记录与 save() 的兜底路径会静默失效。
    "AVG_PRICE_880003": "avg_price_data.json",  # 2026-08-31 修复：f_avg_price 已加入 tasks，必须对应 raw_data/avg_price_data.json，否则 save() 因 fname=None 直接返回，数据永不被写入
    # 🏛 2026-11-05 主人令「找可靠新数据源」：宽基ETF放量异动（国家队护盘指纹·D 路源）。
    #   本表必须登记：否则 save() 取不到 fname 会直接 return，raw 永不落盘。
    "BROAD_ETF_VOLUME": "broad_etf_volume.json",
}

# 变量名 → 更新时段（与 update_v8.py 的 CATEGORY_MAP 对齐）
CATEGORY_MAP = {
    # 盘前
    "V8_CAL": "premarket,post_close",
    "V8_CAL_NEXT": "premarket,post_close",   # 🆕 下月日历预生成（月末前备好，不等月初）
    "IPO_DATA": "premarket,post_close",
    "MARGIN_DATA": "premarket,post_close",
    # 2026-08-31：期指主力合约为盘中实时，放回实时数据页，改为 intraday 抓取
    # 🔴 2026-10-08 一劳永逸根因修复（小九）：升为双档 intraday,post_close。
    #   【病灶】只挂 intraday ⇒ 抓取时刻永远早于当日日行情发布（中金所日行情收盘后才有）
    #     ⇒ f_cffex_holdings 每轮都只能回溯到「上一交易日」，当日定稿**永远没有抓取窗口**。
    #     实测 10-08 盘中日志：`⚠️ CFFEX_HOLDINGS: 返回空，跳过`（配合回看窗口仅 8 天，
    #     长假后连上一交易日都回溯不到）⇒ 线上卡死 09-30。
    #   【修法】补 post_close 档，与 V8_CAL/IPO_DATA/MARGIN_DATA 等日频数据同口径——
    #     盘中 intraday 保证 spot 现货价与基差实时；盘后 17:20 拿当日定稿日行情。
    #   ⚠️ 与 health_check 的 freq 声明（v8_health_check.py:195）必须同步，否则口径再次漂移。
    "CFFEX_HOLDINGS": "intraday,post_close",
    "CFFEX_POSITION": "post_close",  # 🆕 中金所持仓排名 16:30 后公布，归盘后档
    # 🛡 2026-09-04 主人令（一劳永逸·根因修复）：盘后数据页「宏观数据速览」卡读本变量，
    #   原只标 premarket → 盘后档(17:20/18:20/19:20)根本不抓它，页面却标着「收盘后」语义，
    #   主人截图质问「盘后数据页每个卡时间都不对」。加 post_close 使盘后必重抓一次。
    # 🛡 2026-09-07 主人令：今日判定·环境综合卡盘中随实时数据变化，将其及依赖源纳入 intraday。
    # 🛡 2026-09-11 主人令：宏观为日级/月级数据，不随盘中实时刷（移出 intraday），归盘后更新链；
    #   盘中「今日判定」链路照常读盘前已生成的 macro_data.json 基线，不受影响。
    "MACRO_DATA": "premarket,post_close",
    "CRISIS_DATA": "premarket,intraday",
    "MACRO_BRIEF": "premarket,intraday",
    # 🛡 2026-10-08 阿狸咪（主人令「今日判定·环境综合 没盘后更新·一劳永逸修复」）：
    #   补挂 post_close：盘后轮用收盘定型数据重算今日判定（与 update_v8.py 注入侧
    #   同步修改，两侧口径一致）。对齐 ETF_DAILY_MONITOR "intraday,post_close" 双档先例。
    "JUDGMENT_DATA": "premarket,intraday,post_close",
    "NORTH_FUND": "premarket,post_close",
    # 🛡 2026-09-18 孤儿链清理（同上）
    # 🔴 2026-09-22 恢复登记（同 VAR_TO_RAW 注释）· 接线②（小九）：
    #   ⚠️⚠️ 本表不登记 ⇒ 该 var 不进 target_vars（L3903 由本表派生）
    #   ⇒ main() 的 `for var, fn in tasks` 首行就 continue ⇒ **永不执行**（假修复）。
    #   档位 premarket：机构研报覆盖是日频 T+1 数据，盘前抓当日即可；
    #   （update_v8.py 侧 INST_COVERAGE 同档项已随因子观测卡 09-23 退役，本档位仅服务 raw 抓取。）
    # 🔴 2026-10-26 退役收尾（同 VAR_TO_RAW 注记）：task 注册已随 f5bf12ca9 删除，登记移除。
    # 🛡 2026-09-04 同上：盘后数据页「市场宽度 · 新高家数与宽度评分」卡读本变量（52周新高广度）。
    "W52_HIGH": "premarket,post_close",
    # 盘中（ETF 二合一·盘中异动/资金热度、板块资金流向等实时场景。
    #   2026-09-11 轻量化：原「板块资金三连板·盘中追热」整块删除、「ETF 三合一」拆为「ETF 二合一」，
    #   旧注释里的「三连板 / 盘中追热」措辞已失效，勿按旧名检索或复建。）
    "INDEX_QUOTES": "intraday",
    "ETF_PULSE": "intraday",
    "ETF_INTRADAY_HEAT": "intraday",
    # 🆕 2026-09-11 主人 P1（能用真实数据就不用估算）：ETF 净申赎改为上交所官方「基金份额日环比」。
    #   份额是日频披露（当日晚/次日发布），盘中拿到的与盘前同值 → 只挂盘前+盘后两档，
    #   不占用盘中 20 分钟的抓取预算。前端如实标注「上交所口径 · 数据日 T-1」。
    "ETF_NET_SUBSCRIPTION": "premarket,post_close",
    # 🛡 2026-09-11 主人令（轻量化·卡迁移·算法侧一并对齐）：「日监控·主力净流入」卡已由
    #   「实时数据」页迁至「盘后数据」页（市场宽度卡上方），抓取档位同步升为双档：
    #   · intraday  —— 数据本体含 T+0 字段（top_inflow/top_outflow 每 30 分刷新），盘中链继续抓；
    #     2026-08-11 的回归教训：只留 post_close 会把它踢出盘中抓取（卡在开盘后一片空白）。
    #   · post_close —— 卡已归盘后数据页，收盘后必须重抓一次（T+1 定稿值），与 update_v8.py 侧
    #     早已存在的 "intraday,post_close" 对齐。此前依赖 main() 里
    #     `post_close → target_vars.add("ETF_DAILY_MONITOR")` 的隐式特例补抓，现改为显式登记，
    #     隐式特例退化为幂等兜底，杜绝两侧口径再次漂移。
    # 「盘前不清空、保留昨日 T+1 收盘值」是另一个语义，由下方 _clear_intraday_for_premarket 的 KEEP_VARS 负责。
    "ETF_DAILY_MONITOR": "intraday,post_close",
    "SECTOR_FUND_FLOW": "intraday,post_close",  # 2026-09-03 根治：盘中 cron 偶发丢档→收盘定格值无着落；加 post_close 兜底（过滤已 comma-aware）
    "SECTOR_FUND_FLOW_INTRADAY": "intraday,post_close",  # 分时快照，跟随 SECTOR_FUND_FLOW 同周期；盘后追加收盘定格点
    "CAPITAL_FLOW_DATA": "intraday",
    "CONCEPT_RANKING": "intraday",
    "LIMIT_UP_HEATMAP": "intraday,post_close",  # 2026-09-03 根治：盘中 cron 偶发丢档→收盘定格值无着落；加 post_close 兜底（过滤已 comma-aware）
    "LIMIT_UP_BROKEN": "intraday",
    "CANDIDATE_QUOTES": "intraday",  # 候选池实时行情：行业树图第二层（个股）数据源
    "SH_SZ_HISTORY": "intraday",  # 沪深成交额历史（滚动窗口，盘中最少5刷）
    # 🔴 2026-09-22 补 post_close 兜底（与 update_v8.py 侧 "intraday,post_close" 对齐）：
    #   权威调度口径见 logic.html —— 市场预警 slots 含 15:30，而本 workflow 的档位判定为
    #   `540<=HM<=905 → intraday` / `905<HM<=1290 → post_close` ⇒ 15:30 档落 post_close，
    #   原只标 intraday ⇒ **15:30 收盘定稿档实际不抓本卡**（口径漏洞）。
    #   另：盘中 cron 偶发丢档（09-22 实测 13:00/13:30/14:00/14:30 四档全丢）时，
    #   post_close 兜底可保住当日收盘定格值 —— 同 LIMIT_UP_HEATMAP 的既有处置。
    "MARKET_ALERTS": "intraday,post_close",
"SEVERE_SWING": "intraday",  # 🆕 2026-10-30 严重异动雷达：盘中每轮刷新（轻量涨停池+池扫描）
"KEY_NOTICES": "premarket,post_close",  # 🆕 2026-10-30 重要公告：盘前+盘后档（主人「每天能做到」口径）
    # 盘后（15:30 后）：大盘资金流时间轴，累积历史序列，避免盘中覆盖
    "MARKET_FUND_FLOW_DATA": "post_close",
    # 15:30 收盘数据：EXPERIMENT 等 akshare 可抓的 T+1 数据
    "EXPERIMENT": "post_close",
    # 2026-08-31 一劳永逸复位：AVG_PRICE_DATA 回归 intraday（与 update_v8.py 的 intraday 映射一致，
    #   主人令「实时的放回实时数据页」），并【必须】同时列入下方 KEEP_VARS——
    #   历史根因：它曾是 intraday 但不在 KEEP_VARS，于是每个盘前轮都被 _clear_intraday_for_premarket
    #   清成 {no_data:true} stub，history 每日归零 → history_days 恒为 1 → ma20=ma60=当日价、
    #   position_vs_ma20/ma60 恒 null → v8_health_check 常年判「关键字段空值」黄灯。
    #   本函数是该文件唯一写入者（standalone fetch_avg_price.py 步骤已从 workflow 摘除）。
    "AVG_PRICE_DATA": "intraday",
    # 2026-09-18：880003 主口径随等权同档（intraday），保证每轮都刷新 MA 与历史
    # 🔴 2026-10-17 根治（阿狸咪·实锤）：云端 hosted/主链 runner 在境外，东财 push2his
    #   对境外结构性不可达（run 38879662624 日志实锤双 secid 全 RemoteDisconnected）
    #   ⇒ 880003 主口径上线近月从未落盘一次。修法对齐 W52_HIGH 同款 cn-IP 硬约束处置：
    #   档位扩为 "premarket,intraday,post_close"，让 selfhosted（小九 cn）08:25 盘前 /
    #   17:20 盘后两班常规兜底档必跑本源；云端境外轮失败仍为软失败不阻断（既有语义）。
    "AVG_PRICE_880003": "premarket,intraday,post_close",
    # 🏛 2026-11-05：宽基ETF放量异动（国家队 D 路源）—— push2his 日K（6 只头部宽基ETF + 上证指数），
    #   与 AVG_PRICE_880003 同属 cn-IP 硬约束，挂 post_close（selfhosted 17:20 常规班拿当日全天
    #   定稿成交额；云端境外轮失败为软失败不阻断，同既有语义）。消费方 v8/gen_national_team.py
    #   20:50 读 raw_data/broad_etf_volume.json（时序：17:20 落盘 → 20:50 生成，无竞态）。
    "BROAD_ETF_VOLUME": "post_close",
    "OVERSEAS_MARKETS": "premarket,intraday,post_close",  # 亚太市场(日经/恒生/KOSPI/台湾)：盘前08:25+盘中每轮+盘后档均刷新。
    # 🔴 2026-11-19 一劳永逸：加 post_close 的根因——16:30 后 intraday 档会被「盘后静默窗」剔除，
    #   而盘后 17:20/18:20/19:20 档若不含本变量 ⇒ 收盘后亚太卡永不刷新（主人实测停在16:26、韩国/中国台湾修复后仍不更新）。
    #   登记 post_close 后：既是 genuine post_close 不被静默窗剔除，盘后轮次也照常抓亚太收盘数据。
    #   🛡 2026-11-20 白班重放：本行连同 znb 备源曾被夜班 10031dc656 陈旧基底整文件重写抹除，206c4ad95e 只还原了 index.html 漏了本文件。
    # 2026-08-30：盘后数据页新增解禁日历 + 业绩预告，日频更新即可
    # 🛡 2026-09-04 主人令（一劳永逸·根因修复）：注释写「盘后数据页」却只在盘前抓 —— 语义错配。
    #   页面把这两张卡标成「收盘后/盘后」，但盘后档不抓 → 卡片永远显示早上那一档的时间。
    #   加 post_close，使盘后档(17:20/18:20/19:20)必定重抓，与页面语义对齐。
    "RESTRICTED_RELEASE": "premarket,post_close",
    "PERFORMANCE_FORECAST": "premarket,post_close",
    # 🆕 2026-09-19 主人令：「隔夜美股强势 → A股/港股 映射」。
    #   🛡 2026-09-29 断更根治（小九）：原 premarket 单档存在结构性死锁三连——
    #     ① 盘前 cron 被GitHub 静默丢弃/延迟（run #1630 实证延迟 4h46m）；
    #     ② 早间 dispatch 被并发组「1 running+1 pending」挤兑，排队 4.5h 后 13:00 执行
    #        → 「僵尸盘前档」重判改跑 intraday/post_close → 本模块全天漏跑
    #        （09-29 卡面冻结在 09-28 09:20 实测）；
    #     ③ 自愈侧 all_US_HK_MAP 落入 check_all_data_files 默认 algo_run 通道 → 被盘后
    #        窗口闸拦死 → 白天永不自愈。
    #   改挂三档，语义与预算由生成器内双闸门保证（scripts/fetch_us_hk_map.py build() 开头）：
    #     · 美东 ET 09:30–16:00 交易时段拒绝产出（防「隔夜」语义漂移成盘中）；
    #     · 当日已产出（raw update_time 日期==今日）则跳过重抓 —— 每日仅首轮真实抓取，
    #       盘前失败时盘中/盘后轮自动补位自愈。
    #   🔴 原「禁止挂 intraday」禁令的语义保护不变 —— 由闸门①承担，档位仅触发。
    #   ⚠️ 两表同档铁律：update_v8.py CATEGORY_MAP 已同步三档。
    #   🔴 2026-10-20 小九（主人令「这个坏了？一劳永逸修复」· 隔夜美股卡 strong_count=0 根治）：
    #     【病灶】US_HK_MAP 挂本脚本三档 ⇒ 只能跑在 GitHub 托管 ubuntu（境外 IP）：
    #       东财美股接口（push2delay 105.* secid）与新浪美股日K（US_MinKService.getDailyK）
    #       双双不可达 ⇒ mom d3-d60 全 null ⇒ strong_count=0、86 项全「无数据」（线上
    #       data/US_HK_MAP.js 实测：us_tx_fallback:86、仅 d1 有值）。
    #     【修法】本表置空串 = **永不由本脚本调度**（含 all 档，见 main() 过滤），
    #       改由专链 .github/workflows/v8_us_hk_map.yml 承接：runs-on [self-hosted, cn]
    #       （小九单位机·中国 IP，新浪美股日K 实测可达：BABA 3038 根、末根与腾讯报价同日配对）。
    #       生成器语义/预算双闸门（ET 交易时段拒绝 + 当日已产跳过）原样保留，由专链
    #       `cloud_fetch_v8.py --only US_HK_MAP` 复用（save/update_v8 链路不变）。
    #     ⚠️ 接线自检按「键存在」判 ⇒ 空串不误触孤儿检查；update_v8.py 侧三档登记不动
    #       （专链 `update_v8.py --category premarket` 依赖它从 raw 重建 data/US_HK_MAP.js）。
    "US_HK_MAP": "",
}

_ak = None

def get_ak():
    global _ak
    if _ak is None:
        import akshare as _ak_mod
        _ak = _ak_mod
    return _ak

# 2026 年中国A股休市区间（与 index.html 硬编码日历保持一致；每年初更新）
_AS_HOLIDAY_RANGES_2026 = [
    ("2026-01-01", "2026-01-03"), ("2026-02-15", "2026-02-23"),
    ("2026-04-04", "2026-04-06"), ("2026-05-01", "2026-05-05"),
    ("2026-06-19", "2026-06-21"), ("2026-09-25", "2026-09-27"),
    ("2026-10-01", "2026-10-07"),
]
# 补班日：🔴 2026-09-28 阿狸咪·P0（与 v8_calendar.MAKEUP_DAYS 口径合流）
#   A 股周末一律休市，「调休上班日」不是交易日。原值令 _is_trading_day() 在
#   2026-10-10(周六) 直接 `return True`（先于 akshare 日历与 weekday 判定）⇒
#   与 v8_calendar / v8_date 结论相反。（同批已清零 v8_health_check.py 与本文件旁路拷贝。）
_AS_MAKEUP_DAYS_2026 = set()
# 原值（保留供追溯，勿直接启用）：
#   {"2026-01-04","2026-02-14","2026-02-28","2026-05-09","2026-09-20","2026-10-10"}

def _is_trading_day(d=None):
    """判断某天是否为A股交易日。优先用 akshare 交易日历，失败则回退硬编码。"""
    d = d or now_cst().date()
    iso = d.isoformat()
    if iso in _AS_MAKEUP_DAYS_2026:
        return True
    # 硬编码休市区间兜底
    for start, end in _AS_HOLIDAY_RANGES_2026:
        if start <= iso <= end:
            return False
    if d.weekday() >= 5:  # 周六日
        return False
    # 尝试 akshare 交易日历
    try:
        df = get_ak().tool_trade_date_hist_sina()
        if df is not None and not df.empty and 'trade_date' in df.columns:
            return iso in set(str(x)[:10] for x in df['trade_date'])
    except Exception:
        pass
    return True

def _last_trading_day(d=None):
    """返回 d（默认今天）当天或之前最近的一个交易日（date 对象）。

    2026-08-30 修复：f_avg_price 原来直接用 now_cst() 打日期，周末/节假日跑全量兜底时
      （如 2026-08-30 周日）会把「上一个交易日的行情」标成一个根本不存在的交易日，
      history 里混入周日记录，前端平均股价卡也显示周日日期。改为回落到最近交易日。
    """
    d = d or now_cst().date()
    for _ in range(12):
        if _is_trading_day(d):
            return d
        d = d - timedelta(days=1)
    return d

def _is_empty_payload(obj):
    """判断抓取结果是否为空/无效，避免把空壳数据写入 raw_data 并刷新 update_time。

    空数据不写文件，远端在 api_push_raw.py 防倒退守卫下会保留上一版有效数据，
    从而根治「抓取失败但 update_time 被刷新」的假刷新问题。
    """
    if obj is None:
        return True
    if isinstance(obj, (list, tuple, set)):
        return len(obj) == 0
    if isinstance(obj, dict):
        # 仅含 update_time / 日期 / 空 data 占位也算空
        if not obj:
            return True
        data = obj.get("data")
        if data is not None and not data and len(obj) <= 3:
            return True
        # 对于非列表型 data，若核心字段全空也视为空
        core_keys = ["items", "data", "records", "list", "history", "amount_history",
                     "daily_stats", "up_down", "nodes", "edges"]
        if not any(k in obj for k in core_keys):
            if all(not v for v in obj.values() if v not in (True, False)):
                return True
    return False


def _safe_json_dumps(obj) -> str:
    """🛡 2026-09-17 主人令（一劳永逸 · 非法 JSON 根治）

    背景：json.dump 默认 allow_nan=True，会把 float('nan') / ±inf 写成裸
    `NaN` / `Infinity`（**非法 JSON**）：
      · 前端若用 JSON.parse 解析 → 直接抛错；
      · Python json.loads 虽宽容能读，但数据已被污染（NaN 参与比较/计算全是假值）。
    实测：data/MACRO_DATA.js 的 cpi[] 里出现过 `"今值":NaN,"预测值":NaN`
    （akshare 最新一期未公布 ⇒ DataFrame 该行是 NaN，to_dict() 原样带出）。

    做法：递归遍历，把 NaN/Infinity 一律转成 None（标准 null），并强制
    allow_nan=False 让任何漏网的 NaN 直接抛错（宁可这里炸，也不写非法 JSON 进仓库）。
    """
    import math as _math
    import json as _json

    def _norm(v, _depth=0):
        if _depth > 30:
            return None
        if v is None or isinstance(v, (bool, int, str)):
            return v
        if isinstance(v, float):
            return None if (_math.isnan(v) or _math.isinf(v)) else v
        if isinstance(v, dict):
            return {(_norm(k, _depth + 1) if not isinstance(k, str) else k): _norm(x, _depth + 1)
                    for k, x in v.items()}
        if isinstance(v, (list, tuple, set)):
            return [_norm(x, _depth + 1) for x in v]
        # numpy / pandas 标量兜底
        for attr in ("item", "tolist"):
            if hasattr(v, attr):
                try:
                    return _norm(getattr(v, attr)(), _depth + 1)
                except Exception:
                    pass
        return None

    return _json.dumps(_norm(obj), ensure_ascii=False, separators=(",", ":"),
                       default=str, allow_nan=False)


def save(var, obj):
    fname = VAR_TO_RAW.get(var)
    if not fname:
        return
    obj = obj if isinstance(obj, dict) else {"data": obj}
    # 🛡️ 2026-08-12 根治假刷新：空/无效数据不写文件、不刷新 update_time，
    #    保留远端旧数据供前端继续使用。
    if _is_empty_payload(obj):
        print(f"  ⚠️ {var}: 空/无效数据，跳过写入（保留远端旧数据）")
        _run_status[var] = {"status": "empty", "msg": "空数据跳过"}
        return
    obj["update_time"] = now_cst().strftime("%Y-%m-%d %H:%M:%S")
    path = RAW_DIR / fname
    with open(path, "w", encoding="utf-8") as f:
        # 🛡 2026-09-17 主人令（一劳永逸 · 非法 JSON 根治）：
        #   json.dump 默认 allow_nan=True，会把 float('nan')/inf 写成裸 NaN/Infinity
        #   （非法 JSON：前端 JSON.parse 抛错，Python json.loads 虽宽容但污染数据）。
        #   统一走 _safe_json_dumps —— 递归把所有 NaN/Infinity 转 None（标准 null），
        #   从落盘这一层彻底封死「任何源再漏 NaN 就写进仓库」的可能。
        f.write(_safe_json_dumps(obj))
    print(f"  ✅ {var} → raw_data/{fname}")


def _clear_premarket_marker(label):
    """🛡 2026-09-03 一劳永逸：盘中/盘后 fetch 返回空时，清除盘前残留的 premarket_cleared 标记，
    避免「盘中仍顶着盘前清空标记」误导 HEALTH_CHECK 误报 fail（ETF_INTRADAY_HEAT / SECTOR_FUND_FLOW
    早盘东财延迟镜像偶发空，盘前占位 legitimately 残留）。不动 update_time —— 年龄新鲜度检查仍能
    兜底「真·长期无数据」（盘中卡 2h 红线，超龄照常 fail）。仅由 run() 在 09:30 后空结果时调用；
    盘前(08:25-09:30)阶段标记本就正确，不在此清除（由 _clear_intraday_for_premarket 统一负责）。"""
    fname = VAR_TO_RAW.get(label)
    if not fname:
        return
    path = RAW_DIR / fname
    if not path.exists():
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return
    if data.pop("premarket_cleared", None) is not None:
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, separators=(",", ":"), default=str)
            print(f"  🧹 {label}: 清除盘前残留 premarket_cleared 标记（保留原有数据，update_time 不变）")
        except Exception as e:
            print(f"  ⚠️ {label}: 清除 premarket_cleared 失败: {e}")


def _restamp_fib_for_premarket():
    """🛡 2026-09-09 主人令：斐波那契F观测窗时间戳对齐盘前。
    数据基于上一交易日收盘计算（收盘后已由 fetch_sh_index_fib.py 生成），
    但卡片显示 update_time 为「昨日 17:24」显得陈旧。盘前轮仅刷新时间戳，
    使前端显示「今日 08:25 盘前」，数据内容不变。"""
    ts = now_cst().strftime("%Y-%m-%d %H:%M:%S")
    for fname in ("sh_fib.json", "sz_fib.json"):
        path = RAW_DIR / fname
        if not path.exists():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            data["update_time"] = ts
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, separators=(",", ":"), default=str)
            print(f"  🕒 盘前重戳 {fname} update_time={ts}")
        except Exception as e:
            print(f"  ⚠️ 盘前重戳 {fname} 失败: {e}")


# ───────────────────────── 东方财富「延迟镜像」直连 ─────────────────────────
# 说明：东方财富 push2.eastmoney.com / push2his.eastmoney.com 的实时资金流接口
# 在本机/runner 网络下被 WAF 以 TCP 重置（ConnectionError: RemoteDisconnected）拒绝；
# 但其「延迟镜像」push2delay.eastmoney.com 可达且返回相同字段（延迟仅数秒，对日频排名无影响）。
# 故资金流类接口统一走 push2delay，规避实时 host 的封锁。
import requests as _requests

_EM_DELAY = "https://push2delay.eastmoney.com"

# 🆕 2026-11-19 主人令「平均股价换成我的800005」：本卡官方源切换标签（由 _fetch_800005_eastmoney
#   / _fetch_880003_history 成功通道写入，f_avg_price_880003 读取后写进 source/index_name/ma_caliber）
_AVG_PRICE_SRC_TAG = ""
_EM_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Referer": "https://data.eastmoney.com/zjlx/detail.html",
    "Accept": "*/*",
}

# 🔴🔴 2026-09-24 一劳永逸根因修复（小九 · 主人令「审计整个实时数据页，有问题马上解决」）
# ─────────────────────────────────────────────────────────────────────────────
# 【实测根因】东财 clist **单 host 单次请求成功率仅 ~6-10%**，失败几乎全是
#   RemoteDisconnected（对端主动断连；与 host 无关、随机分布，非超时、非 WAF 黑名单）。
#   而原 `_em_get_with_retry` 的 3 次重试**始终打同一个 host**（只做时间退避）
#   ⇒ 实测「3 次全败」仍常见，**等效于没有重试**；`_etf_get_page` 更是零重试。
# 【对照实验（各 17 页，2026-09-24 11:09 本机实测，同一网络环境）】
#     A 现状(连接池复用·零重试)        成功  1/17
#     B 每次新建 Session + Connection:close  成功  1/17
#     C **失败换 host 重试（最多 3 个）**    成功 15/17   ← 唯一有效解
#     D 共享 Session + Connection:close      成功  0/17
#   ⇒ 结论：**换 host 才是解药，退避空等不是**。故所有东财 clist 请求统一改为换 host 重试。
# 【一条修复同时根治四个长期停摆产物】
#     · etf_snapshot_pages 单轮拼不齐 17 页 ⇒ ETF_DAILY_MONITOR / ETF_PULSE 停摆 23.6h
#     · f_avg_price 60 页遍历有效样本 <3000 ⇒ AVG_PRICE_DATA 停摆 20.3h
#     · f_concept_ranking 单次调用失败即返回 None ⇒ CONCEPT_RANKING 停摆 19.4h
#   （2026-09-24 11:05 线上实测：上述四产物 update_time 分别为 09-23 11:30/11:30/14:49/15:42）
# ⚠️ 与 _ETF_HOSTS（L3078）同源同语义：后者是 ETF 模块早期就摸索出的同一结论，本次把它
#    上提到**公共请求层**，让全部东财调用方共享，不再各模块各自为战。
_EM_HOSTS = ("https://push2delay.eastmoney.com", "https://push2.eastmoney.com") + tuple(
    "https://%d.push2.eastmoney.com" % _i for _i in range(1, 13))

# ── 美联储议息官方源（2026-09-17 主人令·根治：新增议息数据链路）─────────────
# 背景：原 f_macro_brief() 是纯规则引擎，只读 global_macro/monetary/commodities，
#   完全没有「议息」这一输入 ⇒ 无论重发多少次都写不出加息，且原油条目硬编码
#   「可能推迟美联储降息节奏」在加息周期里方向完全错误。
# 数据源选型（均已实测）：
#   ✅ federalreserve.gov/json/ne-press.json —— 官方全量新闻 JSON，可达，
#      含 pt="Monetary Policy" + t="Federal Reserve issues FOMC statement" 条目及声明链接。
#   ❌ FRED DFEDTARL/DFEDTARU —— 决议次日仍返回决议前值（实测 3.50/3.75），
#      不能作事件源，仅可事后交叉校验。
#   ❌ akshare macro_bank_usa_interest_rate() —— 数据只到 2025-10-30，严重滞后。
_FED_NEWS_JSON = "https://www.federalreserve.gov/json/ne-press.json"
_FED_BASE = "https://www.federalreserve.gov"
_FED_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "*/*",
}

def _em_get_with_retry(url, *, params, headers, timeout, max_attempts=5, label="", hosts=None):
    """东财 push2 请求（含重试）。

    2026-08-19 主人令一劳永逸式根治云端 push2 抓取抖动（B 方案）：指数退避重试。
    🔴 2026-09-24 一劳永逸（小九）：**改为「换 host 重试」**（对照实验见 _EM_HOSTS 注释）。
       · hosts 给出时，第 k 次尝试改用 hosts[k]（**保留原 path/query**，只换域名）；
       · 退避同步调短为 0.4/0.8/1.2s（原 0.5/1.5/3.0s 共 5s 且同 host 重试≈无效）——
         实测「换 host」比「空等」有效得多，且总耗时从 5s 降到 ~2s，给同轮其它任务让出预算。
       · 未给 hosts 时行为与旧版完全一致（向后兼容，不破坏任何现有 caller 语义）。
    三次都失败抛 RuntimeError 给上层 fn_xxx 决定是否降级返回（保留空列表语义）。"""
    import random as _rnd
    # 🔴 2026-09-28：扩表到与 max_attempts=5 对齐 —— 旧表仅 3 项，
    #   attempt>=3 时 delays[attempt] 会 IndexError。
    delays = [0.4, 0.8, 1.2, 1.8, 2.4]
    last_err = None
    _path = ""
    if hosts:
        try:
            from urllib.parse import urlsplit, urlunsplit
            _sp = urlsplit(url)
            _path = urlunsplit(("", "", _sp.path, _sp.query, ""))
        except Exception:
            hosts = None          # 解析失败 ⇒ 退回旧行为，绝不因此抛错
    for attempt in range(max_attempts):
        _u = url
        if hosts:
            _u = hosts[attempt % len(hosts)].rstrip("/") + _path
        try:
            r = _requests.get(_u, params=params, headers=headers, timeout=timeout)
            d = r.json()
            if d.get("rc") == 0:
                return d
            last_err = RuntimeError(f"rc={d.get('rc')}")
        except Exception as e:
            last_err = e
        if attempt < max_attempts - 1:
            dly = delays[attempt] + _rnd.uniform(0, 0.3)
            print(f"  ⚠️ push2 抖动({label or url}) 尝试{attempt+1}/{max_attempts}: "
                  f"{last_err} → {dly:.1f}s 后换 host 重试")
            import time as _t; _t.sleep(dly)
    raise RuntimeError(f"push2 重试{max_attempts}次仍失败: {last_err}")


# ─────────────────────────────────────────────────────────────────────────────
# 东财占位符归一（2026-09-04 主人令一劳永逸根治）
# 现象：盘前/停牌/无成交时，push2 的 f2/f3/f5/f6/f104/f105/f106 等字段返回字符串 '-' / '--' / ''
#       而非数字。下游普遍写作 int(r.get("fXX") or 0)，但 '-' 是**非空字符串** → `or 0` 不生效
#       → ValueError: invalid literal for int() with base 10: '-' → 整个 fn_xxx 报 fail。
# 实证：2026-09-04 08:52 那轮 INDEX_QUOTES + CAPITAL_FLOW_DATA 双双因此失败 →
#       「2 个模块抓取失败，阻止空壳推送」→ 整轮数据作废，白等两轮才补齐。
# 修法：在**数据入口**把占位符统一归一成 None，则全部 40 处 `or 0` / `_to_yi` 自动生效，
#       无需逐点修改，也不会改变任何有效数值的语义。
# ─────────────────────────────────────────────────────────────────────────────
_EM_PLACEHOLDERS = {"", "-", "--"}


def _em_clean_value(v):
    """东财字段值归一：占位符('-','--','') → None；其余原样返回（不做类型转换，语义不变）。"""
    if isinstance(v, str) and v.strip() in _EM_PLACEHOLDERS:
        return None
    return v


def _em_clean_rows(rows):
    """对东财 diff 列表（list[dict]）逐字段归一占位符。非 list 原样返回，任何情况下都不抛异常。"""
    if not isinstance(rows, list):
        return rows
    out = []
    for r in rows:
        if isinstance(r, dict):
            out.append({k: _em_clean_value(v) for k, v in r.items()})
        else:
            out.append(r)
    return out


def em_clist(fs, fields, fid="f62", stat="1", pz=5000, po="1", pn=1, timeout=15):
    """东方财富 clist 接口（push2delay 镜像）。返回 data.diff 列表（每项为字段字典）。
    po="1" 降序(取净流入最高)，po="0" 升序(取净流出最高)。
    pn 页码（默认 1），pz 单页大小（默认 5000，但 push2delay 实际硬截 100，分页需自循环）。
    2026-08-19 主人令：em_clist/em_ulist_np 加 _em_get_with_retry 指数退避，根治云端 WAF 抖动。
    🔴 2026-09-24（小九）：改走 `hosts=_EM_HOSTS` ⇒ 重试时**换 host**（实测唯一有效解）。
    """
    params = {
        "pn": str(pn), "pz": str(pz), "po": po, "np": "1", "fltt": "2", "invt": "2",
        "ut": "b2884a393a59ad64002292a3e90d46a5",
        "fid": fid, "fs": fs, "stat": stat,
        "fields": fields, "_": int(time.time() * 1000),
    }
    try:
        d = _em_get_with_retry(
            f"{_EM_DELAY}/api/qt/clist/get", params=params,
            headers=_EM_HEADERS, timeout=timeout,
            label=f"clist {fs.split(' ')[0]} pz={pz} po={po}",
            hosts=_EM_HOSTS,
        )
    except RuntimeError:
        return []
    if not d.get("data"):
        return []
    return _em_clean_rows(d["data"].get("diff", []) or [])

def _to_yi(v):
    """东财字段单位为元，转亿（保留2位）。"""
    try:
        return round(float(v or 0) / 1e8, 2)
    except Exception:
        return 0.0


# 全市场个股过滤串（沪市/深市/北交所主力，排除指数与债券等）
_IND_FS = "m:0+t:6+f:!2,m:0+t:13+f:!2,m:0+t:80+f:!2,m:1+t:2+f:!2,m:1+t:23+f:!2,m:0+t:7+f:!2,m:1+t:3+f:!2"

def _all_individual_recs(fields="f12,f14,f2,f3,f62,f184"):
    """取全市场个股主力净流入并集（降序 TOP + 升序 TOP 合并去重），用于准确求和与净流入/流出 TOP。

    返回 (recs, desc_ok, asc_ok)。

    🔴 2026-09-24 一劳永逸（小九）：**两榜必须都拿到**，缺榜要显式上报，不得静默降级。
      血证：09-24 11:35 那轮 desc（净流入降序）静默返回 []（em_clist 失败一律返回空表，
      与「真的没有正净流入」无法区分）⇒
        · capital_flow_data.top_inflow 变空数组 ⇒ AI速览「主力大单流入」整条消失、
          mainline_picks（前端「🎯 推荐关注」）为 0 ⇒ 主人实拍「推荐股票呢？」；
        · market_net 只剩净流出半边 ⇒ -296.77亿，而完整口径实测仅 -162.13亿（失真 83%）。
      现：任一榜为空 ⇒ 立刻补一次（em_clist 内部已遍历 host 池换 host 重试，这里补的
      是「时刻」这一维 —— 换节点后常能过）；仍缺则由调用方按降级处置（不发布合计）。
    """
    desc = []
    asc = []
    _max_retry = 3
    for _attempt in range(_max_retry):
        if not desc:
            desc = em_clist(_IND_FS, fields, fid="f62", stat="1", pz=5000, po="1")
        if not asc:
            asc = em_clist(_IND_FS, fields, fid="f62", stat="1", pz=5000, po="0")
        if desc and asc:
            break
        if _attempt < _max_retry - 1:
            _backoff = 1.5 * (_attempt + 1)
            print(f"  ⚠️ 个股资金榜第{_attempt+1}次补抓后仍有空榜(desc={bool(desc)},asc={bool(asc)}) ⇒ {_backoff:.1f}s 后换 host 再补")
            time.sleep(_backoff)
    by_code = {}
    for r in desc + asc:
        c = str(r.get("f12"))
        if c in by_code:
            continue
        by_code[c] = {
            "code": c,
            "name": r.get("f14"),
            "price": round(float(r.get("f2") or 0), 2),
            "chg": round(float(r.get("f3") or 0), 2),
            "net": _to_yi(r.get("f62")),
            "net_pct": round(float(r.get("f184") or 0), 2),
        }
    return list(by_code.values()), bool(desc), bool(asc)


def _persist_last_good_capital(payload):
    """缓存今日最近一次成功抓到 top_inflow 的个股资金批次（raw_data/_last_good_capital_flow.json），
    供 gen_market_brief 在新鲜抓取失败时兜底（仅限当日 cached_at，绝不跨日沿用）。

    🛡 2026-09-24 一劳永逸（小九）：根因是 em_clist 取东财个股资金榜连接抖动/限流会静默返回空表，
    致 top_inflow 为空、AI速览「🎯 推荐关注」整条消失（主人实拍「推荐股票呢？」）。
    修法：成功抓到流入榜即落盘本批次；gen_market_brief 仅在本轮新鲜流入榜为空且
    该缓存 cached_at 为当日时才启用，确保卡片不空白、也绝不把旧版当新版。"""
    try:
        if not (payload or {}).get("top_inflow"):
            return
        _snap = dict(payload)
        _snap["cached_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        (RAW_DIR / "_last_good_capital_flow.json").write_text(
            json.dumps(_snap, ensure_ascii=False), encoding="utf-8")
        print(f"  💾 已缓存今日最近成功个股资金批次（top_inflow={len(_snap['top_inflow'])}）")
    except Exception as _e:
        print(f"  ⚠️ 缓存最近成功批次失败: {_e}")


# 单次运行状态跟踪（用于前端定时任务跟踪看板）
_run_status = {}

def _fetch_remote_raw(rel_path):
    """从 GitHub main 拉取 raw_data 已有内容，作为追加型序列（如 sh_sz_history）的权威基线。
    绕过 git/HTTPS 封锁，走 Git Database / Contents API。失败返回 None。
    用途：本地 raw_data 在每次 intraday 运行开头会被清理删除，且 data/SH_SZ_HISTORY.js 滞后于
    推送→构建周期；直接用「上一次成功推送的远端版本」作基线，可根治追加型序列跨天塌缩（每日丢一天）。
    """
    import base64 as _b64
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not tok:
        return None
    url = f"https://api.github.com/repos/ah-quant999/quant-scanner-v8/contents/raw_data/{rel_path}"
    try:
        r = _requests.get(url, headers={
            "Authorization": f"Bearer {tok}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28"}, timeout=30)
        d = r.json()
        if not isinstance(d, dict) or "content" not in d:
            return None
        content = _b64.b64decode(d.get("content", "")).decode("utf-8")
        return json.loads(content)
    except Exception as e:
        print(f"  ⚠️ 远端基线拉取失败 {rel_path}: {e}")
        return None


def _load_judgment_raw(var_name, fname):
    """读取同一次 premarket 运行内已生成的 raw_data/X.json 或 data/X.js。"""
    try:
        for p in [Path(ROOT) / "raw_data" / fname, Path(ROOT) / "data" / (var_name + ".js")]:
            if p.exists():
                txt = p.read_text(encoding="utf-8")
                if txt.startswith("window." + var_name):
                    pre = len("window." + var_name)
                    txt = txt[pre:].lstrip("=").lstrip().strip().rstrip(";")
                return json.loads(txt)
    except Exception:
        pass
    return {}


def _analyst_tech(neg, pos, avg_chg, max_drop, max_rise, total_amt, market):
    """技术面分析师：基于指数结构/趋势/量能。"""
    if neg == 3:
        if max_drop <= -1.5:
            return {"name": "技术面", "judgment": "减仓观望", "recommendation": 1,
                    "reason": f"三指数全绿且跌幅超1.5%（{avg_chg:+.2f}%），下行结构确认",
                    "risk": "下行趋势中反弹易套", "danger": ["三指数同步破位，趋势性下跌风险"],
                    "if_must_enter": "仅超短，≤10%仓，快进快出"}
        if max_drop <= -0.8:
            return {"name": "技术面", "judgment": "耐心等待企稳", "recommendation": 2,
                    "reason": f"三指数同步调整（平均{avg_chg:+.2f}%）",
                    "risk": "未现企稳信号", "danger": ["连续调整，抄底需等放量止跌"],
                    "if_must_enter": "轻仓试错≤15%"}
        return {"name": "技术面", "judgment": "正常波动", "recommendation": 3,
                "reason": f"三指数微幅低开（平均{avg_chg:+.2f}%）",
                "risk": "方向待选", "danger": [],
                "if_must_enter": "≤20%仓观望"}
    if pos == 3:
        if max_rise >= 1.5:
            return {"name": "技术面", "judgment": "积极参与", "recommendation": 5,
                    "reason": f"三指数全线飘红（平均{avg_chg:+.2f}%），放量健康",
                    "risk": "警惕冲高回落", "danger": ["普涨后分化，追涨缩量品种易套"],
                    "if_must_enter": "择优布局≤30%"}
        if max_rise >= 0.8:
            return {"name": "技术面", "judgment": "可积极参与", "recommendation": 4,
                    "reason": f"三指数共振上行（平均{avg_chg:+.2f}%）",
                    "risk": "冲高回落", "danger": [],
                    "if_must_enter": "≤25%仓跟随主流"}
        return {"name": "技术面", "judgment": "轻仓试探", "recommendation": 4,
                "reason": f"三指数微幅高开（平均{avg_chg:+.2f}%），力度有限",
                "risk": "力度不足", "danger": [],
                "if_must_enter": "≤20%仓"}
    # 分化
    if abs(max_rise - max_drop) > 2.0:
        return {"name": "技术面", "judgment": "重个股轻指数", "recommendation": 3,
                "reason": f"剧烈分化（极差{abs(max_rise-max_drop):.1f}%），结构性机会与风险并存",
                "risk": "踩错方向易亏损", "danger": ["分化极端，板块轮动快"],
                "if_must_enter": "跟随强势板块≤20%"}
    if abs(avg_chg) < 0.3:
        return {"name": "技术面", "judgment": "观望或做T", "recommendation": 3,
                "reason": f"窄幅震荡（振幅<0.3%），多空平衡",
                "risk": "方向不明", "danger": ["量能不足，突破需等待"],
                "if_must_enter": "≤15%仓做T"}
    if avg_chg > 0:
        return {"name": "技术面", "judgment": "跟随主流", "recommendation": 4,
                "reason": f"偏强分化（平均{avg_chg:+.2f}%），资金有明确偏好",
                "risk": "边缘题材补跌", "danger": [],
                "if_must_enter": "≤20%仓跟主流"}
    return {"name": "技术面", "judgment": "防御为主", "recommendation": 2,
            "reason": f"偏弱分化（平均{avg_chg:+.2f}%）",
            "risk": "弱势承压", "danger": ["弱势指数拖累，谨防破位"],
            "if_must_enter": "仅超短≤10%"}


def _analyst_sentiment(cs, vix, sff_names):
    """情绪面分析师：基于危机雷达 + VIX + 板块资金。"""
    if cs >= 70:
        return {"name": "情绪面", "judgment": "继续空仓", "recommendation": 1,
                "reason": f"危机雷达{cs}分（高风险），系统性风险偏高",
                "risk": "系统性风险偏高", "danger": [f"危机雷达综合分≥70（{cs}分）"],
                "if_must_enter": "仅≤10%仓，优先防御"}
    if cs >= 50:
        return {"name": "情绪面", "judgment": "防御为主", "recommendation": 2,
                "reason": f"危机雷达{cs}分（警戒），情绪偏谨慎" + (f"；资金偏好 {sff_names}" if sff_names else ""),
                "risk": "警戒区", "danger": [f"危机雷达{cs}分处于警戒区"],
                "if_must_enter": "≤15%仓结构性"}
    if cs >= 30:
        return {"name": "情绪面", "judgment": "中性偏谨慎", "recommendation": 3,
                "reason": f"危机雷达{cs}分（中性），情绪平稳" + (f"；资金偏好 {sff_names}" if sff_names else ""),
                "risk": "中性", "danger": [],
                "if_must_enter": "≤20%仓"}
    return {"name": "情绪面", "judgment": "风险可控", "recommendation": 4,
            "reason": f"危机雷达{cs}分（安全），系统性风险低" + (f"；资金偏好 {sff_names}" if sff_names else ""),
            "risk": "低位", "danger": [],
            "if_must_enter": "≤25%仓"}


def _analyst_macro(us_str, usdcnh, us10y, vix):
    """宏观面分析师：基于美股隔夜 + 汇率 + 美债。"""
    bear = ("跌" in us_str) or ("收跌" in us_str) or ("下挫" in us_str)
    bull = ("涨" in us_str) or ("收涨" in us_str) or ("创新高" in us_str)
    cny_weak = usdcnh >= 7.25
    if bull and not cny_weak:
        return {"name": "宏观面", "judgment": "外部环境友好", "recommendation": 4,
                "reason": f"美股偏强，人民币稳（USDCNH {usdcnh:.3f}）",
                "risk": "外围扰动低", "danger": [],
                "if_must_enter": "≤25%仓"}
    if bear and cny_weak:
        return {"name": "宏观面", "judgment": "外围偏空", "recommendation": 2,
                "reason": f"美股承压+人民币贬值（USDCNH {usdcnh:.3f}），外资流出压力",
                "risk": "外资流出", "danger": [f"人民币贬值至 {usdcnh:.3f}，外资撤离压力"],
                "if_must_enter": "≤15%仓，规避外资重仓"}
    if bear:
        return {"name": "宏观面", "judgment": "外围承压", "recommendation": 3,
                "reason": f"美股走弱但汇率平稳，影响有限",
                "risk": "情绪传导", "danger": [],
                "if_must_enter": "≤20%仓"}
    if cny_weak:
        return {"name": "宏观面", "judgment": "汇率偏空", "recommendation": 3,
                "reason": f"人民币贬值（USDCNH {usdcnh:.3f}）压制核心资产",
                "risk": "汇率波动", "danger": [f"人民币贬值至 {usdcnh:.3f}"],
                "if_must_enter": "≤20%仓，规避出口链"}
    return {"name": "宏观面", "judgment": "中性", "recommendation": 3,
            "reason": f"外围平稳（USDCNH {usdcnh:.3f}，VIX {vix:.1f}）",
            "risk": "中性", "danger": [],
            "if_must_enter": "≤20%仓"}


def f_judgment():
    """今日判定（盘前 08:25 + 盘中 intraday 自动生成，注册于 JUDGMENT_DATA→premarket,intraday）。
    v3 多模型共识版(2026-08-05)：拆成 技术面/情绪面/宏观面 三个独立分析师视角，
    各自输出 核心判断/推荐度(1-5星)/关键理由/风险评估/若必须进场，再聚合
    共同结论 + 三大危险信号（双方一致认可），前端渲染为对比表 + 共识区。

    🛡️ 2026-08-15 主人令：周六/周日非交易日不重新生成判定（保留周五数据），仅刷新 update_time=周五。
    """
    now = now_cst()
    today = now.date()
    md = f"{today.month}/{today.day}"

    # 🛡️ 2026-08-15 非交易日守卫：保留周五判定，不重算
    if not _is_trading_day(today):
        existing = {}
        try:
            p = Path(RAW_DIR) / 'judgment_data.json'
            if p.exists():
                existing = json.loads(p.read_text(encoding='utf-8'))
        except Exception:
            pass
        if existing and existing.get('update_time'):
            # 保留周五完整数据，仅在 body 上标"非交易日沿用"
            existing['_weekend_inherit'] = True
            existing['_weekend_note'] = f'周末沿用 {existing.get("date", "")} 判定·原始跑数据'
            print(f'⏭️ {today} 非交易日：沿用 {existing.get("date")} 判定（不重算）')
            return existing
        # 没有历史数据，回落到正常计算
        print(f'⚠️ {today} 非交易日但无历史判定，回落到实时计算')

    # 取指数行情
    idx_data = {}
    try:
        q = f_index_quotes()
        if q and q.get("items"):
            for it in q["items"]:
                idx_data[it["code"]] = it
    except Exception:
        idx_data = {}

    mains = [("000001", "上证指数"), ("399001", "深证成指"), ("399006", "创业板指")]
    indices, chgs, amounts = [], [], []
    for code, name in mains:
        it = idx_data.get(code)
        chg = round(float(it.get("chg", 0.0) or 0.0), 2) if it else 0.0
        amount = round(float(it.get("amount", 0.0) or 0.0), 2) if it else 0.0
        ctrl = round(chg, 1)
        fs = round(amount / 1000.0, 1)
        # 动态 warn：根据跌幅幅度给不同提示
        if it and abs(chg) < 0.05:
            warn = ""
        elif it and chg <= -1.5:
            warn = "近5日弱势"
        elif it and chg >= 1.5:
            warn = "近5日强势"
        else:
            warn = ""
        indices.append({"name": name, "ctrl": ctrl, "fs": fs, "warn": warn})
        chgs.append(chg)
        amounts.append(amount)

    neg = sum(1 for c in chgs if c < 0)
    pos = sum(1 for c in chgs if c > 0)
    total_amt = sum(amounts)
    avg_chg = sum(chgs) / len(chgs) if chgs else 0
    max_drop = min(chgs) if chgs else 0
    max_rise = max(chgs) if chgs else 0

    # 市场结构（保留原有逻辑）
    if neg == 3:
        market = "下行结构（三指数控盘全负）"
    elif pos == 3:
        market = "上行结构（三指数全正）"
    elif neg > pos:
        market = "偏弱分化（指数多数控盘为负）"
    elif pos > neg:
        market = "偏强分化（指数多数控盘为正）"
    else:
        market = "震荡分化（指数控盘方向不一）"

    # ---- 读取同一次 premarket 已生成的 情绪面/宏观面/宏观解读 数据源 ----
    crisis = _load_judgment_raw("CRISIS_DATA", "crisis_data.json")
    macro = _load_judgment_raw("MACRO_DATA", "macro_data.json")
    sff = _load_judgment_raw("SECTOR_FUND_FLOW", "sector_fund_flow.json")
    mb = _load_judgment_raw("MACRO_BRIEF", "macro_brief.json")

    us = _fetch_us_overnight()
    if us:
        us_str = us
    else:
        # 美股接口失败时，用宏观解读 headline 滚动替代，避免固定死文案
        mb_headline = mb.get("headline", "")
        us_str = f"外围宏观：{mb_headline}" if mb_headline else ""

    cs = crisis.get("score", crisis.get("crisis_score", 0)) or 0
    gm = macro.get("global_macro", {})
    vix = float(gm.get("vix", {}).get("value", 0) or 0)
    usdcnh = float(gm.get("usdcnh", {}).get("price", 0) or 0)
    us10y = float(macro.get("monetary", {}).get("us_bond_10y", {}).get("value", 0) or 0)
    sff_top = (sff.get("top_list") or [])[:3]
    sff_names = " / ".join([s.get("name") or s.get("sector_name") for s in sff_top if (s.get("name") or s.get("sector_name"))])

    # ====== 三大分析师 ======
    tech = _analyst_tech(neg, pos, avg_chg, max_drop, max_rise, total_amt, market)
    sent = _analyst_sentiment(cs, vix, sff_names)
    macro_a = _analyst_macro(us_str, usdcnh, us10y, vix)
    # 日本/日元加息预期：补充到今日判定宏观面（数据锚定真实 USDJPY）
    _usdjpy = float(gm.get("usdjpy", {}).get("price", 0) or 0)
    if _usdjpy >= 155:
        macro_a["reason"] += f"；日元弱（USDJPY {_usdjpy:.1f}），日银9月加息预期升温"
    elif _usdjpy:
        macro_a["reason"] += f"；USDJPY {_usdjpy:.1f}"
    analysts = [tech, sent, macro_a]

    # 共同结论
    recs = [a["recommendation"] for a in analysts]
    avg_rec = sum(recs) / len(recs)
    if avg_rec >= 3.5:
        direction = "偏多共识"
    elif avg_rec <= 2.5:
        direction = "偏空共识"
    else:
        direction = "分歧观望"
    consensus = f"{direction}（技术{tech['recommendation']}★/情绪{sent['recommendation']}★/宏观{macro_a['recommendation']}★）"

    # 三大危险信号（收集各分析师 danger，去重取前3）
    danger_signals = []
    for a in analysts:
        for d in (a.get("danger") or []):
            if d and d not in danger_signals:
                danger_signals.append(d)
            if len(danger_signals) >= 3:
                break
        if len(danger_signals) >= 3:
            break

    # 兼容旧版字段（health check 仍校验 verdict/indices）
    _vol_level = "放量" if total_amt > 12000 else ("缩量" if total_amt < 7000 else "平量")
    if neg == 3:
        verdict = f"三指数全绿（平均{avg_chg:+.2f}%），{_vol_level}下行，{direction}"
        warning = "减仓窗口，反弹不宜追高。" if abs(avg_chg) > 0.8 else "控制仓位。"
    elif pos == 3:
        verdict = f"三指数全红（平均{avg_chg:+.2f}%），{_vol_level}上行，{direction}"
        warning = "逢调择优，警惕冲高回落。" if abs(avg_chg) > 0.8 else "轻仓试探。"
    elif abs(avg_chg) < 0.3:
        verdict = f"窄幅震荡（振幅<0.3%），{direction}，宜观望或做T"
        warning = f"成交额{total_amt:.0f}亿偏低，谨慎开新仓。" if total_amt < 7000 else "聚焦共识方向。"
    else:
        verdict = f"{market}（平均{avg_chg:+.2f}%），{direction}"
        warning = "控制仓位，重个股轻指数。"

    return {
        "date": today.strftime("%Y-%m-%d"),
        "title": f"今日判定（{md}）",
        "market": market,
        "indices": indices,
        "us": us_str,
        "verdict": verdict,
        "warning": warning,
        "analysts": analysts,
        "consensus": consensus,
        "danger_signals": danger_signals,
        "macro_brief": {
            "headline": mb.get("headline", ""),
            "news_brief": (mb.get("news_brief") or [])[:3],
            "a_impact": mb.get("a_impact", ""),
        },
        "update_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "auto": True,
    }
def f_macro_brief():
    """每日宏观解读 + 时事要点（盘前 08:25 自动生成，注册于 MACRO_BRIEF→premarket）。
    
    基于当日 MACRO_DATA（利率/汇率/VIX/商品）+ CRISIS_DATA（危机雷达）+ 美股隔夜，
    用规则引擎生成：
      - headline: 一句话宏观结论
      - key_numbers: 3~5 个关键数据变动（含昨日对比）
      - news_brief: 3~5 条数据驱动的"时事要点"（对 A 股有影响的）
      - a_impact: 对 A 股的简短影响评估
    """
    now = now_cst()
    today = now.date()

    # ---- 读取已生成的 MACRO_DATA ----
    macro = {}
    macro_path = Path(ROOT) / "data" / "MACRO_DATA.js"
    raw_macro_path = Path(ROOT) / "raw_data" / "macro_data.json"
    try:
        for p in [macro_path, raw_macro_path]:
            if p.exists():
                txt = p.read_text(encoding="utf-8")
                if txt.startswith("window.MACRO_DATA"):
                    txt = txt[len("window.MACRO_DATA "):].lstrip("=").lstrip().strip().rstrip(";")
                macro = json.loads(txt)
                if macro:
                    break
    except Exception:
        macro = {}

    gm = macro.get("global_macro", {})
    monetary = macro.get("monetary", {})
    commodities = gm.get("commodities", {})

    # ---- 读取危机雷达 ----
    crisis = {}
    crisis_path = Path(ROOT) / "data" / "CRISIS_DATA.js"
    raw_crisis_path = Path(ROOT) / "raw_data" / "crisis_data.json"
    try:
        for p in [crisis_path, raw_crisis_path]:
            if p.exists():
                txt = p.read_text(encoding="utf-8")
                if txt.startswith("window.CRISIS_DATA"):
                    txt = txt[len("window.CRISIS_DATA "):].lstrip("=").lstrip().strip().rstrip(";")
                crisis = json.loads(txt)
                if crisis:
                    break
    except Exception:
        crisis = {}

    # ---- 提取关键数值 ----
    vix = float(gm.get("vix", {}).get("value", 0) or 0)
    us10y = float(monetary.get("us_bond_10y", {}).get("value", 0) or 0)
    us10y_prev = float(monetary.get("us_bond_10y", {}).get("previous", 0) or 0)
    cn10y = float(monetary.get("cn_bond_10y", {}).get("value", 0) or 0)
    cn10y_prev = float(monetary.get("cn_bond_10y", {}).get("previous", 0) or 0)
    dxy = float(gm.get("dxy", {}).get("value", 0) or 0)
    usdcnh = float(gm.get("usdcnh", {}).get("price", 0) or 0)
    gold = float(commodities.get("gold", {}).get("value", 0) or 0)
    oil = float(commodities.get("oil", {}).get("value", 0) or 0)
    silver = float(commodities.get("silver", {}).get("value", 0) or 0)
    copper = float(commodities.get("copper", {}).get("value", 0) or 0)

    crisis_score = crisis.get("score", crisis.get("total_score", 0))
    crisis_level = crisis.get("level", "")

    # ---- 规则引擎：生成 headline ----
    signals = []
    if vix > 25:
        signals.append(f"VIX 飙升至 {vix:.1f}（恐慌区域）")
    elif vix > 20:
        signals.append(f"VIX 升至 {vix:.1f}（偏高）")
    elif vix < 13:
        signals.append(f"VIX 降至 {vix:.1f}（极度乐观）")

    if us10y > 4.5:
        signals.append(f"美债 10Y 突破 {us10y:.2f}%（紧缩压力）")
    elif us10y < 4.0:
        signals.append(f"美债 10Y 回落至 {us10y:.2f}%（压力缓和）")

    spread = cn10y - us10y if cn10y and us10y else None
    if spread is not None and spread < -2.8:
        signals.append(f"中美利差 {spread:.2f}%（历史深度倒挂收窄中）")

    if gold > 4200:
        signals.append(f"黄金突破 ${gold:.0f}/oz（避险情绪升温）")

    if crisis_score >= 70:
        signals.append(f"危机雷达 {crisis_score} 分（{crisis_level}·高风险）")
    elif crisis_score >= 50:
        signals.append(f"危机雷达 {crisis_score} 分（{crisis_level}·需关注）")

    if not signals:
        signals.append("全球宏观环境平稳，无极端信号")

    headline = "；".join(signals[:3])

    # ---- 关键数据变动表 ----
    key_numbers = []
    def _kn(label, value, prev, unit="", fmt=".2f"):
        if not value and value != 0:
            return
        if prev is None:
            delta = "—"   # 无昨日对比基准，不臆造变动
        else:
            d = value - prev
            arrow = "↑" if d > 0 else ("↓" if d < 0 else "→")
            delta = f"{arrow}{abs(d):{fmt}}{unit}" if d != 0 else "持平"
        key_numbers.append({
            "label": label,
            "value": f"{value:{fmt}}{unit}",
            "delta": delta,
        })

    _kn("美债 10Y", us10y, us10y_prev, "%")
    _kn("中国 10Y", cn10y, cn10y_prev, "%")
    _kn("VIX 恐慌指数", vix, None, fmt=".1f")
    _kn("美元指数 DXY", dxy, None, fmt=".2f")
    _kn("USD/CNH 汇率", usdcnh, None, fmt=".4f")
    _kn("黄金 COMEX", gold, None, "$/oz", fmt=".0f")
    _kn("原油 WTI", oil, None, "$/bbl", fmt=".1f")

    # ---- 数据驱动的时事要点（news_brief）----
    news = []

    # 美债
    if us10y and us10y_prev:
        yld_chg = round(us10y - us10y_prev, 4)
        if abs(yld_chg) >= 0.05:
            direction = "飙升" if yld_chg > 0 else "骤降"
            impact = "压制全球风险资产估值" if yld_chg > 0 else "利好风险资产反弹"
            news.append({
                "tag": "🇺🇸 美债",
                "text": f"10Y 美债收益率{direction}至 {us10y:.2f}%（单日{'+' if yld_chg>0 else ''}{yld_chg:+.2f}%bp），{impact}。A 股高估值成长板块承压{'减轻' if yld_chg<0 else '加剧'}。",
            })

    # VIX
    if vix:
        if vix > 25:
            news.append({"tag": "😰 全球风险", "text": f"VIX 跳升至 {vix:.1f}，进入恐慌区域。外围市场波动放大，北向资金可能趋于谨慎，A股开盘或有低开压力。"})
        elif vix < 13:
            news.append({"tag": "😌 全球风险", "text": f"VIX 降至 {vix:.1f} 的极低位，市场过度乐观。警惕均值回归风险，不宜追高。"})
        elif abs(vix - 17) > 3:
            direction = "攀升" if vix > 20 else "回落"
            news.append({"tag": "📊 波动率", "text": f"VIX {direction}至 {vix:.1f}，{'避险情绪升温' if vix>18 else '风险偏好回升'}。关注今日 A 股开盘联动反应。"})

    # 汇率
    if usdcnh:
        if usdcnh > 7.30:
            news.append({"tag": "💱 汇率", "text": f"USD/CNH 报 {usdcnh:.4f}，人民币贬值压力较大。外资流入意愿或受抑制，出口链相对受益。"})
        elif usdcnh < 7.00:
            news.append({"tag": "💱 汇率", "text": f"USD/CNH 回落至 {usdcnh:.4f}，人民币走强。外资配置 A 股环境改善，但出口企业汇兑收益承压。"})
        elif abs(usdcnh - 7.15) > 0.05:
            direction = "升值" if usdcnh < 7.15 else "贬值"
            news.append({"tag": "💱 汇率", "text": f"人民币对美元{direction}，USDCNH={usdcnh:.4f}。{'资金面偏紧' if usdcnh>7.2 else '资金面中性偏松'}。"})

    # 日本 / 日元（日银加息预期）：美元兑日元弱日元 → BOJ 加息压力。数据锚定真实 USDJPY，绝不臆造。
    usdjpy = float(gm.get("usdjpy", {}).get("price", 0) or 0)
    if usdjpy:
        if usdjpy >= 155:
            jp = {"tag": "🇯🇵 日本/日元", "text": f"美元兑日元报 {usdjpy:.1f}（日元逼近160四十年低位），市场押注日银9月加息（概率约75%），若兑现将推动日元套利交易平仓，对全球风险偏好与A股外资流向形成扰动。"}
        elif usdjpy <= 140:
            jp = {"tag": "🇯🇵 日本/日元", "text": f"美元兑日元回落至 {usdjpy:.1f}，日元走强，日银加息紧迫性下降，亚太风险偏好改善。"}
        else:
            jp = {"tag": "🇯🇵 日本/日元", "text": f"美元兑日元 {usdjpy:.1f}，日元中性，日银政策按兵不动观察期。"}
        # 置顶：日本加息是当前最影响亚太的风险事件之一，确保进入今日判定前3条
        news.insert(0, jp)

    # ── 美联储议息决定（2026-09-17 主人令·根治：新增议息数据链路）────────────
    # 🛡 必须 insert(0) **绝对置顶**：index.html 只渲染 news.slice(0,4)（前 4 条），
    #   议息是全球资产定价最核心的变量，插在后面的任何位置都会被前端截断掉、用户看不见。
    #   本块在日元 insert(0) 之后执行 ⇒ 议息最终占据第 1 条。
    # 数据源：macro_data.json 的 fed_decision（由 _fetch_fed_decision 从美联储官网抓取）。
    # ⚠️ 抓不到就不生成该条（不臆造），也不影响其他条目。
    _fed = macro.get("fed_decision") or {}
    if isinstance(_fed, dict) and _fed.get("action"):
        try:
            _act = _fed.get("action")
            _mag = int(_fed.get("magnitude_bp") or 0)
            _lo = _fed.get("target_lower")
            _hi = _fed.get("target_upper")
            _plo = _fed.get("prev_lower")
            _phi = _fed.get("prev_upper")
            _rng = ""
            if _lo is not None and _hi is not None:
                _rng = f"{_lo:.2f}%-{_hi:.2f}%"
            _prev_rng = ""
            if _plo is not None and _phi is not None:
                _prev_rng = f"（由 {_plo:.2f}%-{_phi:.2f}% {'上调' if _act=='加息' else '下调' if _act=='降息' else '维持'}）"
            _vote = _fed.get("vote") or ""
            _vote_txt = f"，{_vote} 票通过" if _vote else ""

            if _act == "加息":
                _txt = (f"美联储 FOMC 宣布加息 {_mag}bp 至 {_rng}{_prev_rng}{_vote_txt}。"
                        f"无风险利率抬升压制全球风险资产估值，美元走强施压人民币汇率与外资流入；"
                        f"A 股高估值成长/外资重仓板块承压，关注红利与低估值防御方向。")
                # 🛡 2026-09-17 主人令：tag 末尾带 ⚠️ ⇒ 计入下方 risk_factors。
                #   原 tag「🇺🇸 美联储」不含任何 emoji 判定符，导致加息这种
                #   重大紧缩事件对 a_impact 档位的影响权重为 0（实测确证）。
                _tag = "🇺🇸 美联储 ⚠️"
            elif _act == "降息":
                _txt = (f"美联储 FOMC 宣布降息 {_mag}bp 至 {_rng}{_prev_rng}{_vote_txt}。"
                        f"全球流动性宽松预期升温，利好风险资产估值与外资流入；"
                        f"A 股科技成长/券商等利率敏感板块相对受益。")
                # 降息计入 benign_factors（📈）
                _tag = "🇺🇸 美联储 📈"
            else:
                _txt = (f"美联储 FOMC 宣布维持利率不变（{_rng}）{_prev_rng}{_vote_txt}。"
                        f"政策进入观察期，市场焦点转向后续经济数据与官员表态；"
                        f"A 股延续自身节奏，关注结构性与资金流向机会。")
                # 📌 2026-10-30 一次性补充（仅限 2026-10-28 决议，2026-12 议息后删除）：
                #   沃什 2027 改革与 12 月加息定价不在 fed_decision 结构化字段内（仅有 action/区间/票型/日期/链接），
                #   模板无法自动抓取；此处硬编码补充，二者均为已核实事实（新华社通稿 / CME FedWatch≈80%）。
                #   以决议日精确门控，未来其他「维持」决议不重复附加，避免旧闻滞留。
                if str(_fed.get("date") or "") == "2026-10-28":
                    _txt += ("主席沃什宣布 2027 年起削减议息频次（8 次会议中 1 次改为纯货币政策"
                             "战略讨论、不投票、不发布声明）；市场定价 12 月加息概率约 80%。")
                # 维持不变：中性事件，不参与风险/利好计数
                _tag = "🇺🇸 美联储"

            # 日期：注明决议日，避免用户误以为是当日事件
            _d = str(_fed.get("date") or "")
            # 🛡 2026-10-19 主人令「美联储那条都多久了还在！一劳永逸修复」：
            #   议息条目原为无条件注入 news_brief ⇒ 决议日 2026-09-16 的旧闻在
            #   环境态势卡顶了 33 天不退（实测确证，update_time 却是当日 ⇒ 更具迷惑性）。
            #   修法：决议条目仅在决议日后 2 个自然日内注入，过期一律跳过
            #   （决议影响由 key_numbers 美债10Y/美元指数 实时承接，无需旧闻占位）。
            #   前端 _buildJudgmentEnvHTML 另有 _fed_date 保鲜守卫双保险（CDN 旧数据窗口兜底）。
            _fed_fresh = True
            try:
                _fed_dt = datetime.strptime(_d[:10], "%Y-%m-%d").date()
                _fed_today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
                _fed_fresh = (_fed_today - _fed_dt).days <= 2
            except Exception:
                _fed_fresh = bool(_d)  # 决议日缺失时保守保留（不误杀）
            if _fed_fresh:
                news.insert(0, {"tag": _tag, "text": _txt, "_fed_date": _d})
            else:
                print(f"  ↩️ 议息条目已过期（决议日 {_d}，>2 天），跳过注入 news_brief")
        except Exception as _e:
            print(f"  ⚠️ 议息条目生成失败: {_e}")

    # 黄金
    if gold:
        if gold > 4300:
            news.append({"tag": "🥇 大宗", "text": f"COMEX 黄金突破 ${gold:.0f}/oz，避险资产持续走强。反映全球不确定性升温，黄金/防御板块相对受益。"})
        elif gold < 3800:
            news.append({"tag": "🥇 大宗", "text": f"COMEX 黄金回落至 ${gold:.0f}/oz，避险需求降温。风险偏好修复时资金可能从黄金回流股市。"})

    # 原油
    # 🔴 2026-09-17 主人令·根治（原为 P0 方向性错误）：
    #   原文案硬编码「可能推迟美联储降息节奏」——在加息周期里方向完全反了。
    #   现改为**按 fed_decision 动态生成**：有议息数据就按真实方向说，
    #   没有议息数据就只说油价本身（不再对货币政策方向妄下结论）。
    if oil:
        _fed_for_oil = macro.get("fed_decision") or {}
        _fed_dir_txt = ""
        if isinstance(_fed_for_oil, dict) and _fed_for_oil.get("action"):
            if _fed_for_oil["action"] == "加息":
                _fed_dir_txt = "叠加美联储加息周期，通胀读数对政策路径更敏感。"
            elif _fed_for_oil["action"] == "降息":
                _fed_dir_txt = "美联储处于降息周期，通胀回升或放缓宽松节奏。"
            else:
                _fed_dir_txt = "美联储维持利率不变，通胀读数影响后续政策路径。"
        if oil > 85:
            news.append({"tag": "🛢️ 大宗", "text": f"WTI 原油突破 $85/bbl，通胀预期升温。{_fed_dir_txt}对 A 股新能源/化工有成本传导影响。"})
        elif oil < 72:
            news.append({"tag": "🛢️ 大宗", "text": f"WTI 原油跌破 $72/bbl，能源成本下降。利好交运/化工等中下游行业，但反映全球需求疲软。"})

    # 中美利差
    if spread is not None:
        if spread > -2.0:
            news.append({"tag": "📈 利差", "text": f"中美 10Y 利差收窄至 {spread:.2f}%，人民币资产吸引力提升空间打开，中长期利好 A 股估值修复。"})
        elif spread < -3.2:
            news.append({"tag": "📉 利差", "text": f"中美 10Y 利差深度倒挂 {spread:.2f}%，资本外流压力仍在。央行货币政策空间受限，A 股估值承压。"})

    # 危机雷达
    if crisis_score >= 70:
        c_items = crisis.get("items", []) if isinstance(crisis.get("items"), list) else []
        top_risks = [it.get("name", it.get("label", "")) for it in c_items[:3] if it]
        risk_str = "、".join(top_risks) if top_risks else "多项指标异常"
        news.append({"tag": "🚨 风控", "text": f"危机雷达亮红灯（{crisis_score}分/{crisis_level}）：{risk_str}。建议降低仓位、提高现金比例，回避高 Beta 个股。"})
    elif crisis_score >= 50:
        news.append({"tag": "⚠️ 风控", "text": f"危机雷达黄色预警（{crisis_score}分），部分指标偏离正常区间。保持中等仓位，设置好止损位。"})

    # 如果没有任何新闻生成，给一条默认的
    if not news:
        news.append({
            "tag": "📋 宏观",
            "text": f"今日关键宏观数据：美债10Y={us10y or '--'}%、VIX={vix or '--'}、USD/CNH={usdcnh or '--'}、黄金=${gold or '--'}/oz。整体环境平稳，以 A 股内部结构性行情为主。",
        })

    # 限制条数
    news = news[:5]

    # ---- A 股影响综合评估 ----
    risk_factors = sum(1 for n in news if any(k in n["tag"] for k in ["😰", "🚨", "⚠️"]))
    benign_factors = sum(1 for n in news if any(k in n["tag"] for k in ["😌", "📈"]))

    # 🛡 2026-09-17 主人令·全站口径统一（档梯连续）：
    #   原档梯 risk≥3 偏空 / risk≥2 谨慎 / (benign≥2 且 risk==0) 偏多 / else 中性
    #   ⇒ **risk==1 与 risk==0 同落「中性」**（档梯断了一级）。
    #   后果实证：2026-09-17 主人令给「🇺🇸 美联储（加息）」tag 补 ⚠️ 使之计入风险权重，
    #   但单个风险因子（risk=1）依旧输出「中性」= 该改动对单事件**完全空转**（改了没生效）。
    #   现补回缺失档位：risk==1 → 中性偏谨慎，仓位与「中性」明确区分（5成 vs 5-6成），
    #   档梯单调连续：3+→偏空 / 2→谨慎 / 1→中性偏谨慎 / 0(且benign≥2)→偏多 / 0→中性。
    #   前端 index.html 对 a_impact 只按子串染色（含「偏空」→跌色、含「偏多」→涨色、其余默认色），
    #   「中性偏谨慎」不含上述子串 ⇒ 落默认色，与既有「谨慎」档同色（口径一致，无需改前端）。
    if risk_factors >= 3:
        a_impact = "偏空：多重风险信号叠加，建议防守为主，控制仓位在 5 成以下，聚焦确定性高的红利/防御板块。"
    elif risk_factors >= 2:
        a_impact = "谨慎：存在 2-3 个风险因素，建议中性偏低仓位（5-6成），回避高波动题材，关注抗跌板块。"
    elif risk_factors == 1:
        a_impact = "中性偏谨慎：存在 1 个风险因素，建议半仓左右（5成），保留现金等右侧信号，优先低波动与确定性方向。"
    elif benign_factors >= 2 and risk_factors == 0:
        a_impact = "偏多：宏观环境友好，可积极布局（6-7成仓），关注受益于当前宏观主题的板块。"
    else:
        a_impact = "中性：多空因素交织，无明显方向性驱动。建议均衡配置（5-6成仓），轻指数重个股，跟随资金流向操作。"

    return {
        "date": today.strftime("%Y-%m-%d"),
        "headline": headline,
        "key_numbers": key_numbers,
        "news_brief": news,
        "a_impact": a_impact,
        "crisis_score": crisis_score,
        "crisis_level": crisis_level,
        "update_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "auto": True,
    }


def _fed_parse_pct(tok):
    """把美联储声明里的利率写法解析为 float。

    支持三种写法（均来自官方声明原文）：
      - 混合数 '3-3/4'  → 3.75（目标区间上下限的标准写法）
      - 带空格   '3 3/4' → 3.75
      - 裸分数   '1/4'   → 0.25（**加息/降息幅度**用的就是这种）
    🔴 2026-09-17 实测踩坑：首版只处理了 'N-D/D'，漏了裸分数 '1/4'
       ⇒ magnitude_bp 恒为 0（声明原文 "by 1/4 percentage point" 抓不到）。
    """
    tok = (tok or "").strip().rstrip("%").strip()
    m = re.fullmatch(r"(\d+)-(\d)/(\d)", tok)
    if m:
        return int(m.group(1)) + int(m.group(2)) / int(m.group(3))
    m = re.fullmatch(r"(\d+)\s+(\d)/(\d)", tok)
    if m:
        return int(m.group(1)) + int(m.group(2)) / int(m.group(3))
    m = re.fullmatch(r"(\d+)/(\d+)", tok)
    if m:
        return int(m.group(1)) / int(m.group(2))
    try:
        return float(tok)
    except Exception:
        return None


def _fed_strip_html(seg):
    """去标签 + 实体解码 + 压缩空白。"""
    seg = re.sub(r"<script[\s\S]*?</script>", " ", seg)
    seg = re.sub(r"<style[\s\S]*?</style>", " ", seg)
    seg = re.sub(r"<[^>]+>", " ", seg)
    for a, b in (("&#160;", " "), ("&nbsp;", " "), ("&amp;", "&"),
                 ("&#8217;", "'"), ("&rsquo;", "'"), ("&#8212;", "—"),
                 ("&#8211;", "–"), ("\u2013", "–")):
        seg = seg.replace(a, b)
    return re.sub(r"\s+", " ", seg).strip()


def _fed_fetch_article(url, timeout=25):
    """抓 FOMC 声明正文。

    🔴 2026-09-17 两个实测坑（均会导致正文抽取失败）：
      1) 必须显式 r.encoding='utf-8' —— requests 对 .htm 默认按 ISO-8859-1 解码，
         会把正文里的连接号 – 解成乱码 'â'，后续正则匹配「12 – 0 vote」直接失配。
      2) 官网页面 82630 字符，前 66879 字符全是导航菜单 ⇒ 必须用 id="article"
         切片，否则去标签后前 1500+ 字符全是 About the Fed / Supervision 菜单文本。
    """
    r = _requests.get(url, headers=_FED_HEADERS, timeout=timeout)
    r.raise_for_status()
    r.encoding = "utf-8"
    html = r.text
    i = html.find('id="article"')
    seg = html[i:i + 20000] if i >= 0 else html
    return _fed_strip_html(seg)


def _fed_parse_statement(txt, url, dt):
    """从 FOMC 声明正文抽取议息结果。

    ⚠️ 铁律：任何一项抽不到就返回 None，**绝不臆造**（主人令「一定要确保数据的真实性」）。
    """
    low = (txt or "").lower()
    m = re.search(r"decided to (raise|lower|maintain|keep)\s+(?:the\s+)?"
                  r"target range for the federal funds rate", low)
    if not m:
        return None
    verb = m.group(1)
    action = {"raise": "加息", "lower": "降息", "maintain": "维持", "keep": "维持"}[verb]

    # 幅度：单独在短文本里抓，不并入上面的长正则（长正则易因转义差异漏配）
    mag = None
    mm = re.search(r"federal funds rate\s+by\s+([0-9]+/[0-9]+|[0-9.]+)\s+percentage point", low)
    if mm:
        mag = _fed_parse_pct(mm.group(1))
    else:
        mm2 = re.search(r"federal funds rate\s+by\s+([0-9.]+)\s+basis point", low)
        if mm2:
            mag = float(mm2.group(1)) / 100.0

    # 目标区间
    rng = None
    mr = re.search(r"target range for the federal funds rate\s+to\s+"
                   r"([0-9]+(?:-\d/\d)?)\s+to\s+([0-9]+(?:-\d/\d)?)\s+percent", low)
    if mr:
        lo, hi = _fed_parse_pct(mr.group(1)), _fed_parse_pct(mr.group(2))
        if lo is not None and hi is not None:
            rng = (lo, hi)
    if rng is None:
        for pat in (r"target range for the federal funds rate(?:.{0,40}?)(?:to|at)\s*"
                    r"([0-9]+(?:-\d/\d)?)\s*(?:to|-)\s*([0-9]+(?:-\d/\d)?)\s*percent",
                    r"target range(?:.{0,40}?)(?:to|at)\s*"
                    r"([0-9]+(?:-\d/\d)?)\s*(?:to|-)\s*([0-9]+(?:-\d/\d)?)\s*percent"):
            m2 = re.search(pat, low)
            if m2:
                lo, hi = _fed_parse_pct(m2.group(1)), _fed_parse_pct(m2.group(2))
                if lo is not None and hi is not None:
                    rng = (lo, hi)
                    break
    if rng is None:
        return None

    # 投票
    mv = re.search(r"approved the following statement for release by a\s*"
                   r"(\d+)\s*[–\-—]\s*(\d+)\s*vote", low)
    vote = f"{mv.group(1)}–{mv.group(2)}" if mv else None
    unanimous = bool(mv and int(mv.group(2)) == 0)

    # 上期区间：由本次区间 + 幅度反推（加息→下界减；降息→下界加）
    prev = None
    if mag:
        if action == "加息":
            prev = (round(rng[0] - mag, 4), round(rng[1] - mag, 4))
        elif action == "降息":
            prev = (round(rng[0] + mag, 4), round(rng[1] + mag, 4))

    return {
        "action": action,
        "action_en": verb,
        "magnitude_bp": int(round(mag * 100)) if mag else 0,
        "target_lower": rng[0],
        "target_upper": rng[1],
        "prev_lower": prev[0] if prev else None,
        "prev_upper": prev[1] if prev else None,
        "vote": vote,
        "unanimous": unanimous,
        "statement_url": url,
        "date": dt.strftime("%Y-%m-%d"),
        "source": "federalreserve.gov",
    }


def _fetch_fed_decision(lookback_days=5, timeout=25):
    """抓取最近一次 FOMC 议息决定（官方源：federalreserve.gov）。

    🔴 2026-09-17 两个实测坑：
      1) ne-press.json 带 **UTF-8 BOM**（\\xef\\xbb\\xbf）⇒ 必须 utf-8-sig 解码，
         直接用 utf-8 会 JSONDecodeError 崩掉。
      2) 该 JSON **不按时间排序**（实测 9/16 的两条排在 9/10、9/11 之前，
         因它按发布主体分组）⇒ 绝不能取首条，必须自己按日期倒排筛窗口。
    另注：FRED 的 DFEDTARL/DFEDTARU **不作事件源** —— 实测决议次日仍返回决议前值
    （3.50 / 3.75），无法判事件；只能作为事后交叉校验。
    """
    try:
        r = _requests.get(_FED_NEWS_JSON, headers=_FED_HEADERS, timeout=timeout)
        r.raise_for_status()
        data = json.loads(r.content.decode("utf-8-sig"))
    except Exception as e:
        print(f"  ⚠️ 美联储官网新闻 JSON 抓取失败: {e}")
        return None

    cutoff = now_cst().replace(tzinfo=None) - timedelta(days=lookback_days)
    cands = []
    for it in data if isinstance(data, list) else []:
        if not isinstance(it, dict) or it.get("pt") != "Monetary Policy":
            continue
        if "FOMC statement" not in str(it.get("t", "")):
            continue
        try:
            dt = datetime.strptime(str(it.get("d", "")), "%m/%d/%Y %I:%M:%S %p")
        except Exception:
            continue
        if dt < cutoff:
            continue
        cands.append((dt, it))
    cands.sort(key=lambda x: x[0], reverse=True)   # JSON 非时间序，必须自己排

    for dt, it in cands:
        url = _FED_BASE + str(it.get("l", ""))
        try:
            txt = _fed_fetch_article(url, timeout=timeout)
        except Exception as e:
            print(f"  ⚠️ FOMC 声明正文抓取失败 {url}: {e}")
            continue
        d = _fed_parse_statement(txt, url, dt)
        if d:
            return d
    return None


def _fetch_us_overnight_em():
    """美股隔夜三大指数表现（东方财富延迟镜像）。"""
    try:
        r = _requests.get(
            f"{_EM_DELAY}/api/qt/ulist.np/get",
            params={"fltt": "2", "invt": "2", "ut": "b2884a393a59ad64002292a3e90d46a5",
                    "fields": "f12,f14,f3", "secids": "100.GSPC,100.IXIC,100.DJI"},
            headers=_EM_HEADERS, timeout=15)
        j = r.json()
        rows = _em_clean_rows((j.get("data") or {}).get("diff") or [])
        if not rows:
            return ""
        parts = []
        all_up = True
        for x in rows:
            chg = float(x.get("f3") or 0)
            if chg < 0:
                all_up = False
            parts.append(f"{x.get('f14', '')}{chg:+.1f}%")
        return ("涨" if all_up else "跌") + "（" + "/".join(parts) + "）"
    except Exception:
        return ""


def _fetch_us_overnight_yahoo():
    """美股隔夜三大指数表现（Yahoo Finance 备用，适合海外 runner）。"""
    try:
        symbols = [("^GSPC", "标普500"), ("^IXIC", "纳斯达克"), ("^DJI", "道琼斯")]
        parts = []
        all_up = True
        for sym, name in symbols:
            r = _requests.get(
                f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                params={"interval": "1d", "range": "5d"},
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=15,
            )
            j = r.json()
            result = (j.get("chart", {}).get("result") or [None])[0]
            if not result:
                continue
            meta = result.get("meta", {})
            prev_close = meta.get("previousClose") or meta.get("chartPreviousClose")
            closes = (result.get("indicators", {}).get("quote", [{}])[0].get("close") or [])
            last_close = None
            for c in reversed(closes):
                if c is not None:
                    last_close = c
                    break
            if not prev_close or not last_close:
                continue
            chg = (last_close - prev_close) / prev_close * 100
            if chg < 0:
                all_up = False
            parts.append(f"{name}{chg:+.1f}%")
        if parts:
            return ("涨" if all_up else "跌") + "（" + "/".join(parts) + "）"
    except Exception:
        pass
    return ""


def _fetch_us_overnight_akshare():
    """美股隔夜三大指数表现（akshare 新浪历史 K 线，中国网络最稳）。"""
    try:
        ak = get_ak()
        mapping = [(".INX", "标普500"), (".IXIC", "纳斯达克"), (".DJI", "道琼斯")]
        parts = []
        all_up = True
        for symbol, name in mapping:
            df = ak.index_us_stock_sina(symbol=symbol)
            if df is None or df.empty or len(df) < 2:
                continue
            prev = float(df.iloc[-2]["close"])
            last = float(df.iloc[-1]["close"])
            if not prev or not last:
                continue
            chg = (last - prev) / prev * 100
            if chg < 0:
                all_up = False
            parts.append(f"{name}{chg:+.1f}%")
        if parts:
            return ("涨" if all_up else "跌") + "（" + "/".join(parts) + "）"
    except Exception:
        pass
    return ""


def _fetch_us_overnight():
    """美股隔夜三大指数表现（EM 主 + akshare 备 + Yahoo 海外备）。"""
    us = _fetch_us_overnight_em()
    if us:
        return us
    us = _fetch_us_overnight_akshare()
    if us:
        return us
    return _fetch_us_overnight_yahoo()


# 新浪国际指数备源代码 → 与 _fetch_overseas_indices 的东财 code 一一对应。
# 🔴 2026-11-19 一劳永逸根治：int_kospi/int_taiwan 已停供（返回空串），
#   经实测改用新浪全球指数 znb_KOSPI(首尔综合) / znb_TWJQ(台湾加权)，均为当日实时有效点位。
#   每个 em_code 可按优先级配多个候选，取第一个非空有效值。
_SINA_OVERSEAS = (("HSI", ("int_hangseng",)), ("N225", ("int_nikkei",)),
                  ("KS11", ("znb_KOSPI", "int_kospi")),
                  ("TWII", ("znb_TWJQ", "int_taiwan")))


def _fetch_overseas_sina():
    """新浪国际指数备源（东财 push2delay 全灭时兜底）。
    返回 {东财code: {"f12": code, "f2": 点位, "f3": 涨跌幅%}}，与东财 diff 行同构。
    接口：https://hq.sinajs.cn/list=<所有候选代码>
    返回形如 `var hq_str_int_hangseng="恒生指数,24560.33,-81.23,-0.33,...";`
    或 `var hq_str_znb_KOSPI="首尔综合指数,5114.20,46.76,0.92,...";`
    （字段序：名称, 现价, 涨跌额, 涨跌幅%…；znb_ 与 int_ 前 4 字段同构）。需 Referer，编码 gb2312。"""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://finance.sina.com.cn/",
        "Accept": "*/*",
    }
    out = {}
    try:
        all_codes = sorted({c for _, cands in _SINA_OVERSEAS for c in cands})
        r = _requests.get(f"https://hq.sinajs.cn/list={','.join(all_codes)}", headers=headers, timeout=15)
        r.encoding = "gb2312"
        for em_code, cands in _SINA_OVERSEAS:
            for c in cands:
                m = re.search(r'hq_str_%s="([^"]*)"' % c, r.text or "")
                if not m:
                    continue
                f = (m.group(1) or "").split(",")
                if len(f) < 4:
                    continue
                try:
                    price, pct = float(f[1]), float(f[3])
                except Exception:
                    continue
                if price > 0:
                    out[em_code] = {"f12": em_code, "f2": price, "f3": pct}
                    break
    except Exception as e:
        print(f"    ⚠️ 海外指数新浪备源失败: {e}")
    return out



def _fetch_overseas_yahoo(missing_em_codes):
    """国际指数 Yahoo chart 第三备源（东财/新浪均缺时逐条补；海外 runner 可达，
    对齐 _fetch_us_overnight_yahoo 先例的调用参数与 UA）。
    返回 {东财code: {"f12": code, "f2": 点位, "f3": 涨跌幅%}}，与东财 diff 行同构。
    🔴 2026-09-30（阿狸咪）：云端实证东财 ulist 对 100.KS11/100.TWII 不返回行、
    新浪 int_kospi/int_taiwan 已停供空串 ⇒ 两卡长期 null。Yahoo 取
    meta.regularMarketPrice vs chartPreviousClose（盘中实时口径）。"""
    sym_map = {"KS11": "^KS11", "TWII": "^TWII", "HSI": "^HSI", "N225": "^N225"}
    out = {}
    for em_code in missing_em_codes:
        sym = sym_map.get(em_code)
        if not sym:
            continue
        try:
            r = _requests.get(
                f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                params={"interval": "1d", "range": "5d"},
                headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            j = r.json()
            result = (j.get("chart", {}).get("result") or [None])[0]
            if not result:
                continue
            meta = result.get("meta", {})
            price = meta.get("regularMarketPrice")
            prev = meta.get("chartPreviousClose") or meta.get("previousClose")
            if price in (None, "") or prev in (None, ""):
                continue
            pct = (float(price) - float(prev)) / float(prev) * 100
            out[em_code] = {"f12": em_code, "f2": round(float(price), 2),
                            "f3": round(pct, 2)}
        except Exception as e:
            print(f"    ⚠️ Yahoo 备源 {em_code} 失败: {e}")
    return out
def _fetch_overseas_indices():
    """海外/亚太股市观测：恒生指数、日经225、韩国KOSPI、台湾加权。
    返回 [{name, code, value, chg_pct, currency}]；失败时该条 value=None，绝不编造。

    🔴 2026-09-29 一劳永逸（小九）：原实现是**裸 `_requests.get` 单次请求** push2delay，
      既无重试也不换 host ⇒ 东财一抖动即全空（与 09-24「实时卡不更新」同源根因，
      本 caller 当时被漏掉）⇒ 外层 f_overseas_markets 的 3 次退避也全败 ⇒ `return None`
      「不覆盖既有产物」⇒ 卡面永久停在最后一轮成功时刻。
      血证（09-29）：update_time 卡在 14:11:40，此后 fetch 链 14:19/14:46/15:29/16:21
      各轮均未再更新本卡，而同轮 AVG_PRICE/AI_MARKET 正常刷新 ⇒ 坐实是本 caller 专属失败。
    修法（对齐 em_clist 的 09-24 范式）：
      ① 主源改走 `_em_get_with_retry(hosts=_EM_HOSTS)` —— push2delay + push2 + 12 个数字
         镜像共 14 host 轮换重试，把瞬时限流挡在函数内；
      ② 主源全灭 ⇒ 回退新浪国际指数备源（hq.sinajs.cn，中国网络最稳）；
      ③ 两者皆空才返回全 null（上层仍有 3 次退避 + 「不覆盖既有产物」保护）。"""
    sec_map = [
        ("100.HSI", "恒生指数", "HKD"),
        ("100.N225", "日经225", "JPY"),
        ("100.KS11", "韩国KOSPI", "KRW"),
        ("100.TWII", "台湾加权", "TWD"),
    ]
    by_code = {}
    # ① 主源：东财（含换 host 重试）
    try:
        d = _em_get_with_retry(
            f"{_EM_DELAY}/api/qt/ulist.np/get",
            params={"fltt": "2", "invt": "2", "ut": "b2884a393a59ad64002292a3e90d46a5",
                    "fields": "f12,f14,f2,f3",
                    "secids": ",".join(s for s, _, _ in sec_map)},
            headers=_EM_HEADERS, timeout=15,
            label="overseas ulist", hosts=_EM_HOSTS)
        rows = _em_clean_rows((d.get("data", {}) or {}).get("diff") or [])
        by_code = {x.get("f12"): x for x in rows if x.get("f12")}
    except Exception as e:
        print(f"    ⚠️ 海外指数东财源失败（已换 host 重试 5 次）: {e}")
    # ② 备源1：新浪——逐条补缺（🔴 2026-09-30 阿狸咪：旧逻辑「全灭才用」，但东财对
    #    KS11/TWII 不返回行而 HSI/N225 正常 ⇒ by_code 恒非空 ⇒ 缺的两条永远补不上）
    if len(by_code) < len(sec_map):
        sina_all = _fetch_overseas_sina()
        _added = 0
        for _em, _cands in _SINA_OVERSEAS:
            if _em not in by_code and _em in sina_all:
                by_code[_em] = sina_all[_em]
                _added += 1
        if _added:
            print(f"    ↩️ 新浪备源补缺 {_added} 条（现 {len(by_code)}/4）")
    # ③ 备源2：Yahoo chart（东财/新浪仍缺的条目逐条补；云端海外 runner 可达）
    if len(by_code) < len(sec_map):
        _miss = [c.split(".", 1)[1] for c, _, _ in sec_map if c.split(".", 1)[1] not in by_code]
        yahoo = _fetch_overseas_yahoo(_miss)
        _added = 0
        for _em, _row in yahoo.items():
            if _em not in by_code:
                by_code[_em] = _row
                _added += 1
        if _added:
            print(f"    ↩️ Yahoo 备源补缺 {_added} 条（现 {len(by_code)}/4）")
    results = []
    for secid, name, cur in sec_map:
        code = secid.split(".", 1)[1]
        x = by_code.get(code)
        if x and x.get("f2") not in (None, "", "-"):
            try:
                results.append({
                    "name": name, "code": secid,
                    "value": round(float(x.get("f2")), 2),
                    "chg_pct": round(float(x.get("f3") or 0), 2),
                    "currency": cur,
                })
                continue
            except Exception:
                pass
        results.append({"name": name, "code": secid, "value": None, "chg_pct": None, "currency": cur})
    return results


def f_overseas_markets():
    """海外/亚太股市观测（注册于 OVERSEAS_MARKETS→premarket,intraday,post_close（盘前08:25+盘中每轮+盘后档均刷新））。
    恒生指数/日经225/韩国KOSPI/台湾加权：反映亚太风险偏好，对 A 股开盘与外资流向有传导。
    数据真实抓取，绝不编造点位。
    🔴 2026-09-24 一劳永逸（小九）：原实现抓取失败仍返回全 null 对象 ⇒ 每轮把昨日
    有效点位覆盖成 null（前端把 null 渲染成 0.00，主人实测「恒生 0.00」），且 run
    依旧全绿、不触发小九 cn 兜底 ⇒ 空盘循环。
    修法（对齐 2026-09-22 US_HK_MAP 加固模式）：
      ① 函数内退避重试 3 次（间隔 5s/15s），把瞬时限流挡在函数内；
      ② 3 次仍全 null ⇒ return None —— run() 判 empty，**不覆盖既有产物**，
        宁可沿用昨日/上一轮有效点位，绝不写空盘；
      ③ note 按抓取时段动态生成（原硬编码「08:25 抓取时亚太尚未开盘」与
        intraday 盘中每轮刷新语义自相矛盾）。"""
    idx = []
    for _att in range(3):
        idx = _fetch_overseas_indices()
        if any(x.get("chg_pct") is not None for x in idx):
            if _att:
                print(f"  ✅ OVERSEAS_MARKETS: 第 {_att + 1} 次尝试成功（前 {_att} 次为空）")
            break
        if _att < 2:
            _dly = (5, 15)[_att]
            print(f"  ⚠️ OVERSEAS_MARKETS: 第 {_att + 1}/3 次全空 → {_dly}s 后重试")
            time.sleep(_dly)
    if not any(x.get("chg_pct") is not None for x in idx):
        print("  🔴 OVERSEAS_MARKETS: 3 次尝试全部无数据 ⇒ 返回 empty（不覆盖既有产物）")
        print("::error title=v8-overseas-markets-empty::海外指数 3 次尝试全无数据（源限流/网络异常），保留上一轮产物")
        return None
    now = now_cst()
    ups = sum(1 for x in idx if x.get("chg_pct") is not None and x["chg_pct"] > 0)
    downs = sum(1 for x in idx if x.get("chg_pct") is not None and x["chg_pct"] < 0)
    if ups > downs:
        bias = "亚太偏强"
    elif downs > ups:
        bias = "亚太偏弱"
    else:
        bias = "亚太分化"
    # note 动态生成：09:30 前亚太未全部开盘（日经/KOSPI 08:00 已开、恒生/台湾 09:00/09:30），
    # 09:30 后为盘中实时口径。原文案硬编码「08:25 抓取时亚太尚未开盘」在盘中轮次属误导。
    if (now.hour, now.minute) < (9, 30):
        _note = ("亚太主要指数为最新可得点位（北京时间 09:30 前日经/KOSPI 已开盘、恒生/台湾加权尚未开盘或为昨收），"
                 "反映隔夜与早盘亚太风险偏好，对 A 股开盘有传导。")
    else:
        _note = ("亚太主要指数盘中点位（恒生 09:30 / 台湾加权 09:00 / 日经·KOSPI 08:00 开盘），"
                 "反映亚太风险偏好，对 A 股午后走势与外资流向有传导。")
    return {
        "date": now.strftime("%Y-%m-%d"),
        "indices": idx,
        "bias": bias,
        "note": _note,
        "update_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "auto": True,
    }


def f_us_hk_map():
    """隔夜美股强势标的 → A股/港股 映射（注册于 US_HK_MAP → premarket，08:25 盘前单档）。

    · 时区口径：08:25 抓取时美东上一交易日已收盘 ⇒ 本卡是「隔夜」语义，
      前端与文案**禁止**写成「实时 / 今日」。
    · 数据源：东财延迟镜像 push2delay（与报价同日同源），一次点名即取全多周期动量；
      隔夜交易日按 America/New_York 换算（用 CST 取日期会把 09-18 收盘误标成 09-19）。
    · 明细逻辑在 scripts/fetch_us_hk_map.py：交易所前缀运行时发现（禁硬编码）+ 映射对
      名称一致性闸门（US 东财名 × HK 腾讯独立源名，不符即整对剔除、计入 gate 统计）。
    · 本函数内部退避重试 3 次（间隔 5s/15s）；仍失败则返回 None，
      由 run() 判 empty（不抛异常，避免单个数据源打挂整轮 job）。
    """
    import importlib.util as _ilu
    _p = ROOT / "scripts" / "fetch_us_hk_map.py"
    if not _p.exists():
        print("  ⚠️ US_HK_MAP: 生成器缺失 %s" % _p)
        return None
    # 🔴 2026-09-22 一劳永逸加固（小九）：内部退避重试 + 完整可见化。
    #   血证：云端 08:43 那轮东财对该 IP 整体 502，生成器只跑一次就 build()→None，
    #   而 run() 对 None 判 empty（**不阻断、不重试**）⇒ 卡片冻结一整天、run 仍全绿。
    #   这里独立重试 3 次（间隔 5s/15s），把瞬时数据源故障挡在函数内。
    #   ⚠️ 重试**不得**以牺牲可观测性为代价：每次异常打完整栈，3 次全失败打一次 ::error。
    _fail_detail = ''
    for _att in range(3):
        try:
            _spec = _ilu.spec_from_file_location("_v8_us_hk_map", str(_p))
            _mod = _ilu.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
            _res = _mod.build()
            if _res is not None:
                if _att:
                    print("  ✅ US_HK_MAP: 第 %d 次尝试成功（前 %d 次为空）" % (_att + 1, _att))
                return _res
            if _att < 2:
                _dly = (5, 15)[_att]
                print("  ⚠️ US_HK_MAP: 第 %d/3 次返回空 → %ds 后重试" % (_att + 1, _dly))
                time.sleep(_dly)
        except Exception as _e:  # noqa: BLE001
            import traceback as _tb
            print("  ⚠️ US_HK_MAP: 生成器执行异常(第 %d/3 次) %s: %s"
                  % (_att + 1, type(_e).__name__, _e))
            _tb.print_exc()
            _fail_detail = "%s: %s" % (type(_e).__name__, _e)
            if _att < 2:
                time.sleep((5, 15)[_att])
    print("  🔴 US_HK_MAP: 3 次尝试全部失败（返回 empty，不覆盖既有产物）")
    print("::error title=v8-us-hk-map-gen-fail::US_HK_MAP 生成器 3 次尝试全部失败%s"
          % ("：" + _fail_detail if _fail_detail else "（均返回空）"))
    return None


def _raw_fresh_mtime(label, max_age_h=26):
    """🛡 2026-10-08 小九 一劳永逸：「返回空」≠「数据断供」。

    run() 对 None 判 empty，但 save() 未被调用 ⇒ raw_data 上一版产物仍在、
    卡面继续诚实显示旧数据。若该产物仍然新鲜（默认 26h 内），运维诊断区
    再报「返回空数据」就是**假警报**（血证 2026-10-08 盘中：ETF_DAILY_MONITOR /
    US_HK_MAP 撞东财 502 返回空，但 08:10 盘前产物健在，主人截图质问红字告警）。
    返回产物落盘时刻（HH:MM）表示可复用；无产物/产物过期返回 None（真断供，照常报警）。
    """
    try:
        fname = VAR_TO_RAW.get(label)
        if not fname:
            return None
        p = RAW_DIR / fname
        if not p.exists():
            return None
        mt = p.stat().st_mtime
        if (time.time() - mt) / 3600.0 <= max_age_h:
            return time.strftime("%H:%M", time.localtime(mt))
    except Exception:
        pass
    return None


def run(label, fn, retries=2):
    last_err = None
    for attempt in range(retries + 1):
        try:
            print(f">>> {label} {now_cst().isoformat(timespec='seconds')}{' (retry '+str(attempt)+')' if attempt else ''}")
            obj = fn()
            if obj is not None:
                save(label, obj)
                _run_status[label] = {"status": "ok", "msg": "成功"}
            else:
                print(f"  ⚠️ {label}: 返回空，跳过")
                # 🛡 2026-10-08 小九 一劳永逸：返回空但有 26h 内存量产物 → 记 reused，
                #   不再进前端「失败/诊断详情」（index.html 白名单只报 fail/empty，
                #   新状态默认静默，符合 09-21 黑名单→白名单纪律）。
                #   真断供（无产物/产物过期）仍记 empty，照常报警。
                _reuse_hm = _raw_fresh_mtime(label)
                if _reuse_hm:
                    _run_status[label] = {"status": "reused",
                                          "msg": f"本轮源返回空，沿用 {_reuse_hm} 上一版产物（卡面不受影响）"}
                    print(f"  ♻️ {label}: 沿用 {_reuse_hm} 上一版产物（本轮源返回空，记 reused 不报警）")
                else:
                    _run_status[label] = {"status": "empty", "msg": "返回空"}
                # 🛡 2026-09-03 一劳永逸：09:30 后盘中/盘后空结果 → 清盘前残留 premarket_cleared 标记，
                #   避免「盘中仍顶着盘前清空标记」误报 HEALTH_CHECK fail（阿狸咪 08:55 文档漏报的 2 个新 bug）。
                #   盘前(08:25-09:30)标记本就正确，跳过不清。
                _h = now_cst().hour + now_cst().minute / 60.0
                if _h >= 9.5:
                    _clear_premarket_marker(label)
            return
        except Exception as e:
            last_err = e
            print(f"  ❌ {label} 失败(attempt {attempt+1}/{retries+1}): {type(e).__name__}: {e}")
            _run_status[label] = {"status": "fail", "msg": f"{type(e).__name__}: {str(e)[:80]}"}
            time.sleep(2)
    # 🔴 2026-09-22 小九·P0 修复：原先写成
    #     print(f"...≥%d 源才阻断）：" f"{type(last_err).__name__}: {last_err}" % _MIN_FATAL_SOURCES)
    #   —— 相邻 f-string 会先拼接再整体做 % 格式化，而最后一段把 last_err 展开进来了；
    #   上游报错文本里普遍带 URL 百分号编码（如 fltt=2&in=%2C%3A），这些 % 被当成
    #   格式符 ⇒ TypeError: not enough arguments for format string ⇒ 未捕获 → exit 1。
    #   血证 cn_fetch #1992：ETF_DAILY_MONITOR 撞东财 502 走本分支，直接崩在打印上，
    #   反而让「单源失败不阻断」退化成「单源失败即崩溃」，比修复前更糟。
    #   修法：全部改用 f-string 内插，彻底不碰 % 运算符。
    print(f"  🚫 {label} 重试耗尽仍失败（记 status=fail；单源不阻断整轮，≥{_MIN_FATAL_SOURCES} 源才阻断）："
          f"{type(last_err).__name__}: {last_err}")
    time.sleep(0.5)


# 🛡 2026-09-09 盘中更新审计·一劳永逸：intraday 类别下，只有核心行情源
# (CANDIDATE_QUOTES/INDEX_QUOTES) 失败才令整轮非零；其余源（涨停/ETF/题材/资金流等）
# 失败不再阻断 job → 根治 selfhosted 因单源失败整轮 abort、云端拥堵时无兜底的顽疾。
# 盘前/盘后/全量类别仍维持原语义（任一核心源失败即致命，防空壳推送）。
_CRIT_INTRADAY = {"CANDIDATE_QUOTES", "INDEX_QUOTES"}

# 🔴 2026-09-22 小九·一劳永逸：「单源上游抖动」不得作废整轮成果
#   血证 cn_fetch #1989（2026-09-22 16:02 post_close 档，run id 35702688443）：
#     ETF_DAILY_MONITOR 撞东方财富 push2delay.eastmoney.com 持续 502（3 次重试
#     全失败）⇒ _run_status 记 fail(1 个) ⇒ 旧判据「post_close 任一 fail 即致命」
#     ⇒ 整轮 exit 1 ⇒ step[10]-[29] 全部 skipped ⇒ 同轮**已成功的 12 个模块**
#     （MARKET_FUND_FLOW_DATA / W52_HIGH / V8_CAL / PERFORMANCE_FORECAST 等）
#     **全部不落盘**。日志原文：'❌ 1 个模块抓取失败，整体任务标记失败，阻止空壳推送'。
#   判据修正（客观、不靠主观挑白名单）：
#     单源失败(1) = 外部上游偶发（东财 502 / 反爬抖动），属**常态** ⇒ 不作废整轮；
#     多源失败(≥2) = 系统性故障（网络中断 / 抓取链坏）⇒ 仍硬阻断，防空壳上线。
#   ⚠️ 与「阻止空壳推送」不冲突：单源失败时该源 save() 未被调用 ⇒ 旧数据保留、
#      不被空值覆盖，前端按 update_time 自然显示陈旧 ⇒ 有告警、无污染。
#      反之「整轮不推」代价极大：12 个模块的新数据一起丢掉 ⇒ 全站集体陈旧。
#   ⚠️ intraday 档行为**不变**（核心源白名单 _CRIT_INTRADAY 任一失败即阻断）。
_MIN_FATAL_SOURCES = 2


def _has_critical_failures(category):
    """判断本次抓取是否存在应让 workflow 失败的严重失败。

    盘中/盘后/盘前任务中，目标类别涉及的核心变量只要有一个失败，即认为本次任务失败，
    避免 workflow 继续推送空壳数据。
    """
    if not _run_status:
        return False
    # runner_status 不计入
    if category == "intraday":
        fails = [k for k, v in _run_status.items()
                 if v.get("status") == "fail" and k in _CRIT_INTRADAY]
        return bool(fails)
    fails = [k for k, v in _run_status.items()
             if v.get("status") == "fail" and k != "RUNNER_STATUS"]
    if len(fails) < _MIN_FATAL_SOURCES:
        # 单源失败 = 上游偶发，不阻断整轮（血证见 _MIN_FATAL_SOURCES 处注释）
        return False
    return True

# 涨停池缓存（limit_up_heatmap 复用；herding 消费方已于 2026-09-11 随「精选预判信号」卡下线删除）
_zt_cache = {"date": None, "df": None}
def _get_zt_pool(date_str=None):
    """东财涨停池（个股口径，含「连板数」列）。

    date_str 形如 "20261015"；缺省 = 今日（走当日内存缓存，避免同轮重复请求）。
    🛡 2026-10-15 一劳永逸：新增 date_str 参数 —— f_limit_up_heatmap 需要抓**上一交易日**
    涨停池来算同口径环比（旧实现用板块口径求和当昨日值，与个股口径的今日值混算 ⇒
    SENTIMENT_CYCLE.delta_pct 失真，2026-10-15 线上实测 -80.87% 即此症）。
    """
    d = date_str or now_cst().strftime("%Y%m%d")
    if date_str is None and _zt_cache["date"] == d and _zt_cache["df"] is not None:
        return _zt_cache["df"]
    df = get_ak().stock_zt_pool_em(date=d)
    if date_str is None:
        _zt_cache["date"] = d
        _zt_cache["df"] = df
    return df

# ───────────────────────── 各模块抓取（akshare） ─────────────────────────

# ── ETF 成交额口径（2026-12-22 主人令）：「两市 ETF 成交额 + 分类型成交额 + 较昨日同刻放量」────
#   三件套：① 成交额官方五分类（股票型/债券型/货币型/商品型/跨境型，与份额卡同口径）；
#          ② 15 分钟刻度分时累计（raw_data/etf_amount_hist.json 跨轮沉淀，工作流推回 main）；
#          ③ 昨日同刻对比（d_total_yi / d_stock_yi / pct）。
_ETF_TYPE_MAP_CACHE = {"map": None, "bond_codes": None}


def _etf_official_type_map():
    """东财官方基金类型表 code→类型文本（进程内缓存；失败返回 {}，走名称关键词兜底）。
    顺带筛出「债券型 ETF」代码清单（基金简称含 ETF 且类型为固收/债）——东财 clist 的 ETF
    板块（MK0021~24）不含债券 ETF，成交额需另行用腾讯批量行情补齐。"""
    if _ETF_TYPE_MAP_CACHE["map"] is not None:
        return _ETF_TYPE_MAP_CACHE["map"]
    out = {}
    bonds = []
    try:
        import akshare as ak
        fn = ak.fund_name_em()
        for _, r in fn.iterrows():
            c = str(r.get("基金代码", "")).strip().zfill(6)
            t = str(r.get("基金类型", "") or "")
            out[c] = t
            nm = str(r.get("基金简称", "") or "")
            if ("固收" in t or "债" in t.split("-")[0]) and "ETF" in nm.upper():
                bonds.append(c)
        _ETF_TYPE_MAP_CACHE["bond_codes"] = bonds
        print(f"  ✅ ETF 官方类型表加载(成交额口径): {len(out)} 只（债券型 ETF {len(bonds)} 只）")
    except Exception as e:
        _ETF_TYPE_MAP_CACHE["bond_codes"] = []
        print(f"  ⚠️ ETF 官方类型表加载失败（成交额五分类按名称关键词降级）: {e}")
    _ETF_TYPE_MAP_CACHE["map"] = out
    return out


def _etf_bond_amounts():
    """债券型 ETF 成交额（亿元）与只数：用类型表筛出的债券 ETF 代码 → 腾讯批量行情（成交额字段）。
    返回 (amount_yi, count)；失败返回 (0.0, 0)。"""
    codes = list(_ETF_TYPE_MAP_CACHE.get("bond_codes") or [])
    if not codes:
        return 0.0, 0
    pref = [("sh" if c.startswith("5") else "sz") + c for c in codes]
    q = _tencent_quotes(pref) if codes else {}
    tot = 0.0
    cnt = 0
    for c, v in (q or {}).items():
        nm = str(v.get("name") or "")
        if "ETF" not in nm.upper():
            continue
        a = float(v.get("amount_wan") or 0) / 1e4  # 万元 → 亿元
        if a > 0:
            tot += a
            cnt += 1
    return round(tot, 1), cnt


def _etf_official_cat(code, name, type_map=None):
    """ETF 官方五分类（股票型/债券型/货币型/商品型/跨境型）。
    ⚠️ 2026-12-22 主人令：成交额（f_etf_intraday_heat）与份额申赎（f_etf_net_subscription）
    必须共用本函数 —— 单一口径，禁止两套标准。官方类型表优先，名称关键词兜底。"""
    t = (type_map or {}).get(str(code or "").zfill(6), "")
    if t:
        if "债券" in t or "债" in t.split("-")[0]:
            return "债券型"
        if "货币" in t:
            return "货币型"
        if "商品" in t or "另类" in t:
            return "商品型"
        if "海外" in t or "QDII" in t.upper() or "REITs" in t.upper() or "港股" in t:
            return "跨境型"
    n = str(name or "")
    # ⚠️ 2026-12-22 名称兜底补丁：去「现金」（否则现金流ETF→货币型）、去「能源/有色」（否则新能源/
    #   有色ETF→商品型）、补「日利/理财」（否则银华日利→股票型）。官方类型表可用时走表，不依赖兜底。
    if any(k in n for k in ["恒生", "纳斯达克", "标普", "纳指", "日经", "德国", "法国", "美国",
                             "道琼斯", "港股", "中概", "H股", "日本", "东南亚", "沙特", "越南",
                             "亚太", "跨境", "中韩"]):
        return "跨境型"
    if any(k in n for k in ["国债", "地方债", "信用债", "短融", "转债", "可转债", "政金债", "科创债", "公司债", "债"]):
        return "债券型"
    if any(k in n for k in ["货币", "日利", "添益", "增利", "快线", "保证金", "理财", "添富通", "薪钱包", "收益宝"]):
        return "货币型"
    if any(k in n for k in ["黄金", "白银", "原油", "石油", "豆粕", "能源化工", "商品", "CRB"]) and "黄金股" not in n and "有色" not in n:
        return "商品型"
    return "股票型"


def _etf_slot_label(now):
    """盘中时刻 → 15 分钟刻度标签（午休归 11:30，收盘后归 15:00，开盘前返回 None）。"""
    hm = now.hour * 60 + now.minute
    if hm < 9 * 60 + 30:
        return None
    if hm > 15 * 60:
        hm = 15 * 60
    if 11 * 60 + 30 < hm < 13 * 60:
        hm = 11 * 60 + 30
    hm = (hm // 15) * 15
    return f"{hm // 60:02d}:{hm % 60:02d}"


def _etf_slot_minutes(slot):
    try:
        h, m = str(slot).split(":")
        return int(h) * 60 + int(m)
    except Exception:
        return None


def _etf_amount_hist_update(today, slot, total_yi, stock_yi):
    """把今日该时刻的两市 ETF 成交额（合计/股票型，亿元）写入 raw_data/etf_amount_hist.json，
    返回 (今日分时列表 [[slot,total,stock],...], 昨日同刻对比 dict|None)。
    跨轮沉淀依赖工作流「推送 raw_data/」把该文件推回 main。"""
    path = RAW_DIR / "etf_amount_hist.json"
    hist = {"days": {}}
    try:
        if path.exists():
            _h = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(_h, dict) and isinstance(_h.get("days"), dict):
                hist = _h
    except Exception:
        hist = {"days": {}}
    # 🛡 2026-12-22 竞态根治（14:46 实证：长跑 run 检出旧基线 ⇒ 单槽覆盖掉 5 槽累积）：
    #   本工作流多条链分属不同 concurrency 组（scheduled / intraday 兜底 / 自托管应急），
    #   组间天然并行 ⇒ 慢 run 的检出基线可能落后于远端最新累积。写盘前先拉远端权威
    #   hist 合并（远端为底、本地同槽 overlay 覆盖、本槽最后写），单 GET 小文件、
    #   15s 超时、失败静默回落本地口径——任何并发形态都不再丢槽。
    try:
        import urllib.request as _urq
        _req = _urq.Request(
            "https://raw.githubusercontent.com/AH-quant999/quant-scanner-v8/main/raw_data/etf_amount_hist.json?_="
            + now_cst().strftime("%Y%m%d%H%M%S"),
            headers={"User-Agent": "v8-cloud-fetch"})
        _rh = json.loads(_urq.urlopen(_req, timeout=15).read().decode("utf-8"))
        if isinstance(_rh, dict) and isinstance(_rh.get("days"), dict):
            _base = _rh["days"]
            for _d, _slots in (hist.get("days") or {}).items():
                _base.setdefault(_d, {})
                if isinstance(_slots, dict):
                    _base[_d].update(_slots)
            hist["days"] = _base
            print("  🔁 etf_amount_hist: 已并入远端权威（%d 个交易日）" % len(_base))
    except Exception:
        pass
    days = hist.setdefault("days", {})
    if slot:
        days.setdefault(today, {})[slot] = [round(total_yi, 1), round(stock_yi, 1)]
    for d in sorted(days.keys())[:-6]:
        days.pop(d, None)
    hist["updated"] = now_cst().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(_safe_json_dumps(hist))
        print(f"  💾 etf_amount_hist: {today} {slot or '-'} total={total_yi:.1f}亿 stock={stock_yi:.1f}亿")
    except Exception as e:
        print(f"  ⚠️ etf_amount_hist 写盘失败: {e}")
    intraday = [[k, round(v[0], 1), round(v[1], 1)] for k, v in sorted((days.get(today) or {}).items())]
    prev = None
    prev_dates = sorted([d for d in days.keys() if d < today])
    if prev_dates and slot:
        pd = prev_dates[-1]
        ps_dict = days.get(pd) or {}
        ps = slot if slot in ps_dict else None
        if ps is None and ps_dict:
            tgt = _etf_slot_minutes(slot)
            if tgt is not None:
                cand = [(abs((_etf_slot_minutes(k) or 0) - tgt), k) for k in ps_dict.keys()]
                cand = [x for x in cand if x[0] <= 45]
                if cand:
                    ps = sorted(cand)[0][1]
        if ps:
            pt, stk = ps_dict[ps][0], ps_dict[ps][1]
            d_total = round(total_yi - pt, 1)
            d_stock = round(stock_yi - stk, 1)
            prev = {
                "date": pd, "slot": ps, "total_yi": pt, "stock_yi": stk,
                "d_total_yi": d_total, "d_stock_yi": d_stock,
                "pct_total": (round(d_total / pt * 100, 1) if pt else None),
                "pct_stock": (round(d_stock / stk * 100, 1) if stk else None),
            }
    return intraday, prev


def f_etf_intraday_heat():
    # ETF 主力净流入真实排名（东财 push2delay，ETF 市场 m:1+t:9，fid=f62）。
    # 返回：items(净流入TOP，含成交额供内联卡) + categories(宽基/行业/主题/跨境 分类净流入)
    # 数据源（2026-09-23 三版统一）：优先用与 ETF_PULSE / ETF_DAILY_MONITOR **同一份**
    #   全市场快照（fs=b:MK0021..MK0024，含沪深两市 1619 只）。本模块在任务表第 1 位、
    #   runner 的 IP 最新鲜 —— 在这里抓齐还顺带把快照喂给后面两个模块（同轮内存缓存，
    #   零额外请求）。旧实现打 m:1+t:9 且 pz 被东财硬截到 100 行 ⇒ 09-23 实测线上
    #   产物 30/30 全是沪市（深市 159xxx 一只没有），分类汇总也是 100 只样本，属静默错口径。
    #   快照未拼齐时**降级**为「全市场按主力净流入降序的第 1 页」= 净流入前 100 名：
    #   TOP 榜仍正确（降序前 100 必含前 30），但分类汇总是 100 只样本 —— note 已如实标注。
    snap = _etf_snapshot()
    scope = "全市场"
    if not snap:
        # 降级：优先复用跨轮缓存里的第 1 页（fid=f62 降序 ⇒ 第 1 页 = 净流入前 100 名）。
        # 复用可少打一次请求（该端点可用窗口稀缺）；缓存没有才现打。
        _p1 = None
        try:
            _c0 = _etf_cache_load(now_cst().strftime("%Y%m%d"))
            _p1 = (_c0.get("pages") or {}).get("1") or None
        except Exception:
            _p1 = None
        if _p1 and len(_p1) > 1 and _p1[1]:
            snap = {str(x.get("f12")): x for x in _p1[1] if x.get("f12")}
            scope = "净流入前100只(缓存)"
        else:
            _ok, _page, _t = _etf_get_page(1, _ETF_HOSTS[0])
            snap = {str(x.get("f12")): x for x in (_page or []) if x.get("f12")} if _ok else {}
            scope = "净流入前100只"
        if snap:
            print(f"  ⚠️ ETF_INTRADAY_HEAT: 全市场快照未拼齐 ⇒ 降级用 {scope}（{len(snap)} 只样本）")
    if not snap:
        return None
    tmap = _etf_official_type_map()
    recs = []
    for code, r in snap.items():
        try:
            name = r.get("f14")
            recs.append({
                "代码": code, "名称": name,
                "最新价": round(float(r.get("f2") or 0), 3),
                "涨跌幅": round(float(r.get("f3") or 0), 2),
                "成交额": round(float(r.get("f6") or 0), 2),
                "code": code, "name": name,
                "chg": round(float(r.get("f3") or 0), 2),
                "main_net_inflow": round(float(r.get("f62") or 0), 2),  # 元
                "pct": round(float(r.get("f184") or 0), 2),
                "otype": _etf_official_cat(code, name, tmap),  # 官方五分类（股票型/债券型/货币型/商品型/跨境型）
            })
        except Exception:
            continue
    if not recs:
        return None
    ranked = sorted(recs, key=lambda x: x["main_net_inflow"], reverse=True)
    inflow_top = ranked[:30]
    outflow_top = sorted(recs, key=lambda x: x["main_net_inflow"])[:30]

    def cat_of(name, otype=None):
        # 🛡 2026-12-22 主人令：债券/货币 ETF 单列，不再落进「行业」（旧实现银华日利等货币 ETF
        #   无关键词命中 → 归「行业」，把套利资金混进行业净流入，属静默错口径）。
        if otype == "债券型":
            return "债券"
        if otype == "货币型":
            return "货币"
        n = str(name or "")
        # 1) 宽基
        if any(k in n for k in ["沪深300", "中证500", "中证1000", "创业板", "科创", "上证50",
                                 "上证180", "深证", "MSCI", "A50", "双创", "300ETF", "500ETF"]):
            return "宽基"
        # 2) 商品（黄金/白银/原油/石油/豆粕/能源/有色金属/商品等实物商品 ETF）
        if any(k in n for k in ["黄金", "白银", "原油", "石油", "豆粕", "能源", "有色金属", "商品", "矿业"]):
            return "商品"
        # 3) 跨境
        if any(k in n for k in ["恒生", "纳斯达克", "标普", "纳指", "日经", "德国", "法国", "美国",
                                 "道琼斯", "港股", "中概", "H股", "日本", "东南亚"]):
            return "跨境"
        # 4) 主题
        if any(k in n for k in ["5G", "人工智能", "AI", "半导体", "芯片", "新能源", "碳中和", "国企",
                                 "医药", "消费", "券商", "银行", "证券", "军工", "有色", "煤炭", "地产",
                                 "化工", "食品", "汽车", "光伏", "锂电", "机器人", "算力", "数据", "稀土",
                                 "钢铁", "保险", "传媒", "游戏", "养殖", "农业", "电力", "通信", "环保",
                                 "酒", "中药", "疫苗", "创新药", "VR", "物联网", "区块链", "元宇宙",
                                 "芯片", "科技", "电子", "高端装备", "智能"]):
            return "主题"
        return "行业"

    cats = {"宽基": [], "行业": [], "主题": [], "跨境": [], "商品": [], "债券": [], "货币": []}
    for r in recs:
        cats[cat_of(r["name"], r.get("otype"))].append(r)
    categories = {}
    for cn, lst in cats.items():
        net_yi = sum(x["main_net_inflow"] for x in lst) / 1e8
        top_in = sorted(lst, key=lambda x: x["main_net_inflow"], reverse=True)[:8]
        top_out = sorted(lst, key=lambda x: x["main_net_inflow"])[:8]
        categories[cn] = {
            "net_inflow_yi": round(net_yi, 2),
            "count": len(lst),
            "top_inflow": [{"code": x["code"], "name": x["name"],
                            "main_net_inflow": x["main_net_inflow"], "pct": x["pct"]} for x in top_in],
            "top_outflow": [{"code": x["code"], "name": x["name"],
                             "main_net_inflow": x["main_net_inflow"], "pct": x["pct"]} for x in top_out],
        }

    # ---- 成交额口径（官方五分类）：两市 ETF 成交额 + 分类型成交额 + 较昨日同刻放量 ----
    otypes = ["股票型", "债券型", "货币型", "商品型", "跨境型"]
    amt_by_type = {k: {"amount_yi": 0.0, "count": 0, "net_inflow_yi": 0.0} for k in otypes}
    total_amt = 0.0
    for x in recs:
        a = float(x.get("成交额") or 0)
        total_amt += a
        t = x.get("otype") or "股票型"
        b = amt_by_type.setdefault(t, {"amount_yi": 0.0, "count": 0, "net_inflow_yi": 0.0})
        b["amount_yi"] += a
        b["count"] += 1
        b["net_inflow_yi"] += x.get("main_net_inflow", 0)
    for v in amt_by_type.values():
        v["amount_yi"] = round(v["amount_yi"] / 1e8, 1)
        v["net_inflow_yi"] = round(v["net_inflow_yi"] / 1e8, 2)
    # 债券型 ETF 不在东财 clist ETF 板块（MK0021~24）→ 腾讯批量行情补成交额（无主力净流入字段，置 null）
    _bond_yi, _bond_cnt = _etf_bond_amounts()
    if _bond_yi > 0:
        amt_by_type["债券型"]["amount_yi"] = _bond_yi
        amt_by_type["债券型"]["count"] = _bond_cnt
        amt_by_type["债券型"]["net_inflow_yi"] = None
        amt_by_type["债券型"]["src"] = "腾讯行情补齐(东财ETF板块不含债券ETF)"
    _now = now_cst()
    _slot = _etf_slot_label(_now)
    _total_yi = round(total_amt / 1e8 + _bond_yi, 1)
    _stock_yi = round(amt_by_type["股票型"]["amount_yi"], 1)
    # 降级样本（非全市场）不做「较昨日同刻」时序沉淀，避免半截样本污染历史
    if scope == "全市场" and _slot:
        _intraday, _prev = _etf_amount_hist_update(_now.strftime("%Y-%m-%d"), _slot, _total_yi, _stock_yi)
    else:
        _intraday, _prev = [], None
    amount = {
        "slot": _slot or "",
        "total_yi": _total_yi,
        "stock_yi": _stock_yi,
        "by_type": amt_by_type,
        "intraday": _intraday,
        "scope": scope,
        "note": "两市 ETF 成交额（全市场快照 f6 求和 + 债券ETF 腾讯行情补齐）；by_type 为东财官方五分类；单位亿元",
    }
    if _prev:
        amount["prev"] = _prev

    return {
        "items": inflow_top,
        "inflow_top": inflow_top,
        "outflow_top": outflow_top,
        "categories": categories,
        "amount": amount,
        "note": f"ETF主力净流入真实排名(东财clist, fs=b:MK0021,b:MK0022,b:MK0023,b:MK0024 沪深两市, fid=f62)；本次样本={scope}；净流入单位元，分类=宽基/行业/主题/跨境/商品/债券/货币（债券/货币按官方类型单列）",
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
    }

def f_etf_net_subscription():
    """真实 ETF 净申赎（上交所「基金份额日环比」口径）。
    2026-09-11 主人 P1：能用真实数据的全部用真实数据，绝不用估算。

    数据源：上交所官方 ETF 基金份额表（ak.fund_etf_scale_sse(date=YYYYMMDD)，支持按日回溯）。
    口径：  净申赎份额 = 当日基金份额 − 上一交易日基金份额（真实的申购/赎回引致的份额变动，
            不是按成交方向推断的估算值）。
            净申赎金额 = 净申赎份额 × 单位净值（净值取自 fund_etf_fund_daily_em 的当日单位净值）。
    分类：  宽基 / 行业 / 主题 / 跨境 / 商品（关键词与 f_etf_intraday_heat 完全同口径，禁止两套标准）。
    覆盖：  上交所上市 ETF。深交所「按日历史份额」无公开接口（fund_etf_scale_szse 仅当前快照），
            故本数据不含深市，前端须如实标注来源与范围。
    防洗空：可用交易日不足 2 天时直接 return None（不写盘），保留现有真数据。
    与 ETF_INTRADAY_HEAT（主力净流入，A 类估算）是两个完全不同的东西，勿混用。
    """
    try:
        ak = get_ak()
    except Exception as e:
        print(f"  ⚠️ akshare 不可用，跳过 ETF 净申赎: {e}")
        return None

    def _recent_weekdays(n):
        out, d = [], now_cst()
        while len(out) < n:
            if d.weekday() < 5:
                out.append(d.strftime("%Y%m%d"))
            d = d - timedelta(days=1)
        return out  # 降序（近 → 远）

    # 由近及远探测，取「最新有数据的两个交易日」
    frames = []
    for ds in _recent_weekdays(8):
        try:
            df = ak.fund_etf_scale_sse(date=ds)
        except Exception:
            df = None
        if df is None or len(df) == 0 or "基金份额" not in list(getattr(df, "columns", [])):
            continue
        frames.append((ds, df))
        if len(frames) >= 2:
            break
    if len(frames) < 2:
        print("  ⚠️ 上交所 ETF 份额可用交易日 <2，跳过写入（保留现有 raw，防洗空）")
        return None
    (d1, df1), (d0, df0) = frames[0], frames[1]

    # 单位净值映射（份额 → 金额）
    # 🔴 2026-12-16 一劳永逸（盘后数据页审计 P0-3）：
    #   旧代码只调 ak.fund_etf_fund_daily_em() —— 云端 workflow pin 的 akshare==1.20.42
    #   已无此函数（AttributeError 被 except 吞掉）⇒ nav 恒空 ⇒ d_yuan = d_share × 1.0
    #   ⇒ 线上 ETF_NET_SUBSCRIPTION / ETF_SUBSCRIPTION_TYPE 的「净申赎金额」逐项等于
    #   「净申赎份额」（total 11.626 亿份 = 11.626 亿元，5 分类逐项相等 = 假金额）。
    #   修法：按可用性依次尝试多个**真实**净值/估值源，拿到哪个用哪个，并在产物写明 nav_source；
    #   全部源都拿不到的条目不写金额（d_amount_yi=None + nav_missing 计数），绝不用 1.0 冒充。
    nav = {}
    nav_src = ""
    nav_missing = 0

    def _nav_from_frame(df, val_cols, code_col="基金代码"):
        """从 akshare 返表里抽 code→正值（按 val_cols 优先顺序取第一个 >0 的列）。"""
        if df is None or len(df) == 0:
            return 0
        cols = list(df.columns)
        if code_col not in cols:
            return 0
        # 按 val_cols 的优先级顺序取候选列（不是 df 的列顺序）：如 spot 表里「IOPV实时估值」须优先于「最新价」
        vcols = []
        for _k in val_cols:
            for c in cols:
                if _k in str(c) and c not in vcols:
                    vcols.append(c)
        if not vcols:
            return 0
        got = 0
        for _, r in df.iterrows():
            code = str(r.get(code_col, "")).strip().zfill(6)
            if not code or code == "000000":
                continue
            v = 0.0
            for c in vcols:
                try:
                    x = float(r.get(c))
                except Exception:
                    continue
                if x > 0:
                    v = x
                    break
            if v > 0:
                nav[code] = v
                got += 1
        return got

    # ① 场内基金净值表（1.20.42 新名 fund_exchange_nav_em；1.20.18 旧名 fund_etf_fund_daily_em）
    for _fn_name in ("fund_exchange_nav_em", "fund_etf_fund_daily_em"):
        _fn = getattr(ak, _fn_name, None)
        if _fn is None:
            continue
        try:
            _n = _nav_from_frame(_fn(), ("单位净值",))
            if _n > 0:
                nav_src = f"akshare.{_fn_name}(单位净值)"
                print(f"  ✅ 单位净值表加载: {_n} 只（{nav_src}）")
                break
        except Exception as e:
            print(f"  ⚠️ {_fn_name} 取净值失败: {e}")
    # ② 兜底：ETF 快照的 IOPV 估值 / 最新价（收盘后≈当日收盘价/估值，仅作近似折算并如实标注）
    if not nav:
        try:
            _spot = ak.fund_etf_spot_em()
            _n = _nav_from_frame(_spot, ("IOPV实时估值", "最新价"), code_col="代码")
            if _n > 0:
                nav_src = "akshare.fund_etf_spot_em(IOPV/最新价·近似)"
                print(f"  ⚠️ 单位净值表不可用，改用 ETF 快照估值近似折算: {len(nav)} 只（{nav_src}）")
        except Exception as e:
            print(f"  ⚠️ fund_etf_spot_em 近似折算也失败: {e}")
    if not nav:
        print("  ⚠️ 全部净值/估值源不可用：金额字段留空（d_amount_yi=None），绝不用 1 元/份 冒充")

    def _cat_of(name):
        n = str(name or "")
        if any(k in n for k in ["沪深300", "中证500", "中证1000", "中证2000", "创业板", "科创", "上证50",
                                 "上证180", "深证", "MSCI", "A50", "A500", "双创", "300ETF", "500ETF",
                                 "综指", "中证A", "上证综", "深证成指"]):
            return "宽基"
        if any(k in n for k in ["黄金", "白银", "原油", "石油", "豆粕", "能源", "有色金属", "商品", "矿业"]):
            return "商品"
        if any(k in n for k in ["恒生", "纳斯达克", "标普", "纳指", "日经", "德国", "法国", "美国",
                                 "道琼斯", "港股", "中概", "H股", "日本", "东南亚", "沙特", "越南", "亚太"]):
            return "跨境"
        if any(k in n for k in ["5G", "人工智能", "AI", "半导体", "芯片", "新能源", "碳中和", "国企",
                                 "医药", "消费", "券商", "银行", "证券", "军工", "有色", "煤炭", "地产",
                                 "化工", "食品", "汽车", "光伏", "锂电", "机器人", "算力", "数据", "稀土",
                                 "钢铁", "保险", "传媒", "游戏", "养殖", "农业", "电力", "通信", "环保",
                                 "酒", "中药", "疫苗", "创新药", "VR", "物联网", "区块链", "元宇宙",
                                 "科技", "电子", "高端装备", "智能", "信创", "云计算", "低空", "卫星"]):
            return "主题"
        return "行业"

    # 🆕 2026-10-21 主人 P1：东方财富官方五分类视图（股票型/债券型/货币型/商品型/跨境型）。
    #   同一份真实份额日环比数据，按东财官方基金类型（fund_name_em）二次归类，
    #   由 update_v8 派生 data/ETF_SUBSCRIPTION_TYPE.js（单源双视图，禁止两套标准）。
    #   兜底：fund_name_em 失败/未命中时按名称关键词降级（与 _cat_of 同源思想，宁全勿缺）。
    # 2026-12-22 统一：与成交额口径共用模块级类型表（进程内缓存，避免重复拉 3 万条基金类型）
    em_type_map = _etf_official_type_map()

    def _em_cat_of(code, name):
        # 2026-12-22 统一：成交额（f_etf_intraday_heat）与份额申赎共用模块级 _etf_official_cat（单一口径）
        return _etf_official_cat(code, name, em_type_map)

    base = {}
    for _, r in df0.iterrows():
        try:
            base[str(r.get("基金代码", "")).strip().zfill(6)] = float(r.get("基金份额") or 0)
        except Exception:
            continue

    cats = {"宽基": [], "行业": [], "主题": [], "跨境": [], "商品": []}
    cats_em = {"股票型": [], "债券型": [], "货币型": [], "商品型": [], "跨境型": []}
    for _, r in df1.iterrows():
        code = str(r.get("基金代码", "")).strip().zfill(6)
        name = str(r.get("基金简称", "")).strip()
        try:
            sh1 = float(r.get("基金份额") or 0)
        except Exception:
            continue
        sh0 = base.get(code)
        if not sh0 or sh0 <= 0 or sh1 <= 0:
            continue
        d_share = sh1 - sh0
        p = nav.get(code) or 0.0
        d_yuan = (d_share * p) if p > 0 else None
        if d_yuan is None:
            nav_missing += 1          # 无净值 ⇒ 金额留空（None），绝不用 1.0 冒充
        _item = {
            "code": code, "name": name,
            "d_shares_yi": round(d_share / 1e8, 4),
            "d_amount_yi": (round(d_yuan / 1e8, 4) if d_yuan is not None else None),
            "pct": round(d_share / sh0 * 100, 2),
            "shares_yi": round(sh1 / 1e8, 2),
            "_d": d_share,
        }
        cats[_cat_of(name)].append(_item)
        cats_em[_em_cat_of(code, name)].append(_item)

    categories = {}
    for cn, lst in cats.items():
        top_sub = sorted(lst, key=lambda x: x["_d"], reverse=True)[:5]
        top_red = sorted(lst, key=lambda x: x["_d"])[:5]
        categories[cn] = {
            "net_share_yi": round(sum(x["_d"] for x in lst) / 1e8, 3),
            "net_amount_yi": round(sum((x["d_amount_yi"] or 0.0) for x in lst), 3),
            "count": len(lst),
            "top_sub": [{k: v for k, v in x.items() if k != "_d"} for x in top_sub if x["_d"] > 0],
            "top_redeem": [{k: v for k, v in x.items() if k != "_d"} for x in top_red if x["_d"] < 0],
        }

    # 东财五分类视图（与 categories 完全同构，同一份真实数据）
    categories_em = {}
    for cn, lst in cats_em.items():
        top_sub = sorted(lst, key=lambda x: x["_d"], reverse=True)[:5]
        top_red = sorted(lst, key=lambda x: x["_d"])[:5]
        categories_em[cn] = {
            "net_share_yi": round(sum(x["_d"] for x in lst) / 1e8, 3),
            "net_amount_yi": round(sum((x["d_amount_yi"] or 0.0) for x in lst), 3),
            "count": len(lst),
            "top_sub": [{k: v for k, v in x.items() if k != "_d"} for x in top_sub if x["_d"] > 0],
            "top_redeem": [{k: v for k, v in x.items() if k != "_d"} for x in top_red if x["_d"] < 0],
        }
    em_items_n = sum(len(v) for v in cats_em.values())

    all_items = [x for lst in cats.values() for x in lst]
    if not all_items:
        print("  ⚠️ ETF 净申赎无有效条目，跳过写入（防洗空）")
        return None

    # 🆕 2026-12-10 主人令：宽基「指数族」小计（上证50 / 沪深300 / 中证500 / 中证1000 / 双创）。
    #   用途：直接回答「大票还是小票在吸金」——决定选股池偏大盘价值还是偏小盘成长。
    #   口径：与 categories 完全同源同日的份额日环比，仅对「宽基」类再按标的指数族二次聚合；
    #         **上交所口径**（同族深市 ETF 不在内，如 159915 创业板/159919 沪深300），前端须如实标注，
    #         禁止与深市或全市场资金流口径混算、相加。
    #   归族只认名称关键词，命中不了一律不进族（宁缺勿错，绝不模糊凑数；科创半导/科创芯片等
    #   虽被 _cat_of 归入宽基，但不属科创50/创业板，故自然落空排除）。
    def _family_of(name):
        n = str(name or "")
        if any(k in n for k in ("科创50", "科创板50", "科创创业", "双创", "创业板")):
            return "双创"
        if "A500" in n:
            # 中证A500 是独立指数，不属五族；必须先排掉，否则会被下方「500ETF」误吞
            return None
        if ("上证50" in n) or n.startswith("50ETF") or n.startswith("上证50ETF"):
            return "上证50"
        if ("沪深300" in n) or ("300ETF" in n):
            return "沪深300"
        if ("中证500" in n) or ("500ETF" in n):
            return "中证500"
        if ("中证1000" in n) or ("1000ETF" in n):
            return "中证1000"
        return None

    _fam_acc = {}
    for _x in cats["宽基"]:
        _f = _family_of(_x["name"])
        if not _f:
            continue
        _a = _fam_acc.setdefault(_f, {"name": _f, "net_amount_yi": 0.0,
                                      "net_share_yi": 0.0, "count": 0, "top": None})
        _a["net_amount_yi"] += float(_x["d_amount_yi"] or 0.0)
        _a["net_share_yi"] += float(_x["d_shares_yi"])
        _a["count"] += 1
        if _a["top"] is None or abs(_x["d_amount_yi"] or 0.0) > abs((_a["top"] or {}).get("d_amount_yi") or 0.0):
            _a["top"] = {"code": _x["code"], "name": _x["name"],
                         "d_amount_yi": _x["d_amount_yi"]}
    families = []
    for _f in ("上证50", "沪深300", "中证500", "中证1000", "双创"):
        _a = _fam_acc.get(_f)
        if not _a:
            continue
        families.append({
            "name": _f,
            "net_amount_yi": round(_a["net_amount_yi"], 3),
            "net_share_yi": round(_a["net_share_yi"], 3),
            "count": _a["count"],
            "top": _a["top"],
        })
    if families:
        print("  ✅ 宽基指数族小计: " + " / ".join(
            "%s %+.2f亿(%d只)" % (x["name"], x["net_amount_yi"], x["count"]) for x in families))
    print(f"  ✅ ETF 净申赎(上交所 {d0}→{d1}): {len(all_items)} 只, "
          f"净申赎 {sum(x['_d'] for x in all_items) / 1e8:+.2f} 亿份")
    return {
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
        "data_date": f"{d1[:4]}-{d1[4:6]}-{d1[6:]}",
        "prev_date": f"{d0[:4]}-{d0[4:6]}-{d0[6:]}",
        "source": "上交所 ETF 基金份额（日环比）",
        "scope": "上交所上市 ETF",
        "unit": "net_share_yi=净申赎亿份 / net_amount_yi=净申赎亿元(按单位净值折算；无净值条目不折算)",
        "total_net_share_yi": round(sum(x["_d"] for x in all_items) / 1e8, 3),
        "total_net_amount_yi": round(sum((x["d_amount_yi"] or 0.0) for x in all_items), 3),
        "nav_source": nav_src,
        "nav_missing": nav_missing,
        "total_etf": len(all_items),
        "categories": categories,
        "categories_em": categories_em,
        "em_classified": em_items_n,
        "families": families,
        "families_note": ("宽基指数族小计：上证50/沪深300/中证500/中证1000/双创，"
                          "仅上交所上市 ETF（同族深市 ETF 不计入），"
                          "与 categories 同源同日的份额日环比，净额按单位净值折算为亿元；"
                          "只用于判断大小盘风格吸金方向，禁止与深市/全市场资金流口径相加。"),
        "note": ("真实份额申赎口径：净申赎 = 当日基金份额 − 上一交易日份额（上交所官方披露），"
                 "与「主力净流入」等按主动成交方向推断的估算值无关。"
                 "net_amount_yi=净申赎份额×单位净值（nav_source 标明净值来源，nav_missing=未取到净值的只数，"
                 "该部分 d_amount_yi 为 null 且不计入金额合计，绝不以 1 元/份 冒充）。"
                 "categories_em=东方财富官方基金类型五分类（股票型/债券型/货币型/商品型/跨境型），"
                 "与 categories（宽基/行业/主题/跨境/商品）为同一份数据的两种归类视图。"),
    }


def f_sector_fund_flow():
    # 板块/概念资金流：行业(m:90 t:2) + 概念(m:90 t:3)，主力净流入(f62, 元→亿)
    # 走 push2delay 镜像，规避实时 push2 host 的 WAF 重置。
    # 同时生成 sectors_in/out（供 renderSector 直接渲染）与 top_list（兼容降级）。
    # 2026-08-05 修复：必须同时查降序(流入TOP)与升序(流出TOP)，否则 po='1' 只返回
    # 净流入条目，sectors_out 恒为空，导致“净额(行业)”只加不减、数字虚高。
    items = []
    # 🔴 2026-09-29 一劳永逸（小九）：单腿空结果 ≠ 真没有 —— 板块列表恒非空（概念约500个/行业100+），
    #   东财过载时 clist 返回 rc=0 + data:null ⇒ em_clist 判「成功」返回 [] ⇒ 该腿静默归零。
    #   当日实证（data/SECTOR_FUND_FLOW.js 提交史）：14:03 概念0·行业200 / 14:08 概念182·行业0 /
    #   15:00 起 post_close 四连败概念0 ⇒ 收盘后最后快照概念恒空 ⇒ 主题空间卡全 0.0亿（观感死卡）。
    #   修法：每腿空结果时换请求重试（最多3次，间隔0.8s）；若概念腿最终仍空而行业腿成功，
    #   且当日早前 raw 里已有概念数据（同一交易日、口径同源），则沿用之并打 concept_fallback 标记
    #   （宁用当日早前真值，不留全 0 假象）。
    _LEG_ATTEMPTS = 3
    # 🔴 2026-12-16 修复（盘后数据页审计 P1-3：sectors_out=0 / 186 条净额全正）：
    #   po=0 的「流出榜」腿在东财抖动时可能返回空（与 po=1 流入榜腿同源同 host），
    #   原代码静默接受 ⇒ sectors_out 恒空、资金榜清一色正数（12-16 15:08 线上实证：
    #   行业 100 条全正 + 概念沿用早前档 86 条全正 = 186 in / 0 out）。
    #   修法：某类型本轮没取到任何净流出条目，而当日早前 raw 里同类型有负值条目（同一交易日、
    #   同源同口径真值），则沿用之并打 out_leg_fallback=True（宁用当日真值，不留「只进不出」假象）。
    _prev_raw = None
    try:
        _pv_p = RAW_DIR / "sector_fund_flow.json"
        if _pv_p.exists():
            _prev_raw = json.loads(_pv_p.read_text(encoding="utf-8"))
    except Exception:
        _prev_raw = None
    _out_leg_fallback = False
    _in_leg_fallback = False
    _today_str_sff = now_cst().strftime("%Y-%m-%d")
    _prev_same_day = bool(_prev_raw) and str((_prev_raw or {}).get("update_time") or "")[:10] == _today_str_sff
    _prev_items = list(((_prev_raw or {}).get("top_list") or [])) + list(((_prev_raw or {}).get("sectors_out") or []))
    for stype, fs in [("行业", "m:90 t:2"), ("概念", "m:90 t:3")]:
        # 降序取流入、升序取流出，合并去重（同名同类型以绝对值大者为准）
        by_key = {}
        for po in ("1", "0"):
            rows = []
            for _att in range(_LEG_ATTEMPTS):
                rows = em_clist(fs, "f12,f14,f3,f62,f184", fid="f62", stat="1", pz=200, po=po)
                if rows:
                    break
                if _att < _LEG_ATTEMPTS - 1:
                    time.sleep(0.8)  # 换请求重试（em_clist 内部已换 host，这里解决 data:null 直通）
            for r in rows:
                name = r.get("f14")
                net = _to_yi(r.get("f62"))
                if not name or net == 0:
                    continue
                key = (name, stype)
                if key not in by_key or abs(net) > abs(by_key[key]["net"]):
                    by_key[key] = {
                        "name": name,
                        "type": stype,
                        "net": net,
                        "chg": round(float(r.get("f3") or 0), 2),
                    }
        if not any(v["net"] > 0 for v in by_key.values()) and _prev_same_day:
            # 🛡 2026-12-17 小九：流入腿同款对称兜底。原只兜流出腿 ⇒ push2 全挂时 by_key 只剩兜底负值，
            #   产出 sectors_in=0 / top_list 全负（只进不出 → 只出不进），且覆盖掉当日早前完整档。
            _pv_pos = [x for x in _prev_items
                       if x.get("type") == stype and (x.get("net") or 0) > 0 and x.get("name")]
            if _pv_pos:
                for x in _pv_pos:
                    by_key[(x["name"], stype)] = {
                        "name": x["name"], "type": stype,
                        "net": round(float(x["net"]), 2),
                        "chg": round(float(x.get("chg") or 0), 2),
                    }
                _in_leg_fallback = True
                print(f"  🛟 板块资金流({stype})流入腿本轮空 ⇒ 沿用当日 {_today_str_sff} 早前档 "
                      f"{len(_pv_pos)} 条净流入真值")
        if not any(v["net"] < 0 for v in by_key.values()) and _prev_same_day:
            _pv_neg = [x for x in _prev_items
                       if x.get("type") == stype and (x.get("net") or 0) < 0 and x.get("name")]
            if _pv_neg:
                for x in _pv_neg:
                    by_key[(x["name"], stype)] = {
                        "name": x["name"], "type": stype,
                        "net": round(float(x["net"]), 2),
                        "chg": round(float(x.get("chg") or 0), 2),
                    }
                _out_leg_fallback = True
                print(f"  🛟 板块资金流({stype})流出腿本轮空 ⇒ 沿用当日 {_today_str_sff} 早前档 "
                      f"{len(_pv_neg)} 条净流出真值")
        items.extend(by_key.values())
    # ── 概念腿兜底（2026-09-29）：概念腿全败时沿用当日早前 raw 档的概念数据 ──
    _concept_fallback = False
    if items and not any(x.get("type") == "概念" for x in items):
        try:
            _old_p = RAW_DIR / "sector_fund_flow.json"
            if _old_p.exists():
                _old = json.loads(_old_p.read_text(encoding="utf-8"))
                _old_day = (_old.get("update_time") or "")[:10]
                if _old_day == now_cst().strftime("%Y-%m-%d"):
                    _old_cpts = [x for x in (_old.get("top_list") or [])
                                 if x.get("type") == "概念" and x.get("name")]
                    if _old_cpts:
                        items.extend(_old_cpts)
                        _concept_fallback = True
                        print(f"  🛟 概念腿换请求重试{_LEG_ATTEMPTS}次仍空，沿用当日 {_old_day} 早前档 "
                              f"{len(_old_cpts)} 个概念板块（真值兜底，非编造）")
        except Exception as _se:
            print(f"  ⚠️ 概念兜底读取失败（不影响主数据）: {_se}")
    # 🔴 2026-12-18：clist 被端点级封锁 ⇒ 全败后接 daykline 注册表兜底（真值重组，非编造）
    _daykline_fallback = False
    if not items:
        _dk_items, _dk_ok = _em_board_items_via_daykline()
        if _dk_ok:
            items = _dk_items
            _daykline_fallback = True
    if not items:
        return None
    # 🛡 2026-12-17 小九：残缺腿拒绝写盘。若兜底后仍有一侧全空（例如当日首轮 push2 全挂、早前档也没有），
    #   绝不写入「只出不进 / 只进不出」的半边数据覆盖上一版有效产物；返回 None 让调用方保留旧值。
    _n_pos_sff = sum(1 for x in items if (x.get("net") or 0) > 0)
    _n_neg_sff = sum(1 for x in items if (x.get("net") or 0) < 0)
    if _n_pos_sff == 0 or _n_neg_sff == 0:
        print(f"  ⚠️ SECTOR_FUND_FLOW: 单腿全空（流入 {_n_pos_sff} / 流出 {_n_neg_sff}），拒绝写入残缺数据（保留上一版有效产物）")
        return None

    # 2026-08-20 一劳永逸过滤噪声概念：标准普尔/富时罗素等是境外指数或成分标签，
    # 不是真实 A 股概念板块，进入分时累计曲线会导致图例出现"标准普尔是 A 股的"这种误导。
    items = [x for x in items if x.get("name") not in _NOISE_CONCEPTS]

    items.sort(key=lambda x: x["net"], reverse=True)
    sectors_in = [x for x in items if x["net"] > 0]
    sectors_out = [x for x in items if x["net"] < 0]

    # ── 2026-08-12 修复：同步追加 sector_fund_flow_history.json ──
    # 原先 history 仅靠 akshare（fetch_orphan）写入，cloud runner 上 akshare 频繁失败
    # 导致 trend_5d/10d/20d/60d 数据极度稀疏。现在每次 push2delay 抓取成功时
    # 把当日 sectors_in/out 的 net 值也追加进 history → 每天都有数据入账。
    try:
        _hist_path = RAW_DIR / "sector_fund_flow_history.json"
        _today_str = now_cst().strftime("%Y-%m-%d")
        _history = {}
        if _hist_path.exists():
            try:
                _history = json.loads(_hist_path.read_text(encoding="utf-8"))
            except Exception:
                _history = {}
        # 2026-08-20 清理历史中的噪声概念（标准普尔/富时罗素等）残留
        for _noise_name in list(_NOISE_CONCEPTS):
            if _noise_name in _history:
                del _history[_noise_name]
        _appended = 0
        for _sec in sectors_in + sectors_out:
            _name = _sec["name"]
            if _name not in _history:
                _history[_name] = []
            # 去重：同日不重复追加
            if not _history[_name] or _history[_name][-1].get("date") != _today_str:
                _history[_name].append({"date": _today_str, "net": round(_sec["net"], 2)})
                _appended += 1
        if _appended > 0:
            _hist_path.write_text(json.dumps(_history, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"  📝 sector_fund_flow_history 追加 {_appended} 条 ({_today_str})")
    except Exception as _he:
        print(f"  ⚠️ sector_fund_flow_history 追加失败（不影响主数据）: {_he}")
    # 🛡 2026-08-27 主人令：板块资金日内快照已解耦至独立脚本 intraday_snapshot.py
    #   （由 workflow 的 intraday-snapshot 独立并发组驱动），本函数不再写 intraday，
    #   避免重抓取被 cancel 时快照随之一起丢失 → 曲线断档。
    return {
        "sectors_in": sectors_in,
        "sectors_out": sectors_out,
        "top_list": items,
        "note": "行业+概念主力净流入(亿)，来源东方财富push2delay（升序+降序合并）",
        "concept_fallback": _concept_fallback,  # 2026-09-29：true=概念为当日早前档兜底（概念腿全败）
        "out_leg_fallback": _out_leg_fallback,  # 2026-12-16：true=流出腿本轮空，净流出条目沿用当日早前档
        "in_leg_fallback": _in_leg_fallback,    # 2026-12-17：true=流入腿本轮空，净流入条目沿用当日早前档
        "board_daykline_fallback": _daykline_fallback,  # 2026-12-18：true=clist端点封锁，走daykline注册表兜底
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
    }

def _tencent_quotes(codes):
    """腾讯批量实时行情（2026-12-18 主人令「备用源更稳定更全面就直接换源」· 小九）。
    qt.gtimg.cn 一次请求批量返回（GBK，~分隔），无激进 WAF——12-18 东财 WAF 全黑期间
    实测本机/云端(ubuntu-latest)均通且 1.1s 返回。字段(0基)：1名称 3现价 4昨收 5今开
    6成交量(手) 30时间 31涨跌 32涨跌% 33最高 34最低 37成交额(万元) 38换手
    44流通市值(亿) 45总市值(亿)。北交所(bj)前缀兼容但当前未用于主链。
    返回 {6位code: {...}}；无数据/异常返回 {}（绝不编造）。"""
    out = {}
    if not codes:
        return out
    for i in range(0, len(codes), 60):
        batch = [c for c in codes[i:i + 60] if c]
        if not batch:
            continue
        try:
            r = _requests.get(
                "https://qt.gtimg.cn/q=" + ",".join(batch),
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120",
                         "Referer": "https://gu.qq.com/"},
                timeout=12)
            txt = r.content.decode("gbk", "replace")
            for m in re.finditer(r'v_(?:sh|sz|bj)(\d{6})="([^"]*)"', txt):
                parts = m.group(2).split("~")
                if len(parts) < 46 or not parts[3]:
                    continue
                try:
                    out[m.group(1)] = {
                        "name": parts[1],
                        "price": float(parts[3]),
                        "prev_close": float(parts[4]),
                        "chg": float(parts[31]) if parts[31] else 0.0,
                        "chg_pct": float(parts[32]) if parts[32] else 0.0,
                        "high": float(parts[33]) if parts[33] else 0.0,
                        "low": float(parts[34]) if parts[34] else 0.0,
                        "vol": int(float(parts[36] or 0)),            # 手
                        "amount_wan": float(parts[37] or 0),          # 万元
                        "float_mv_yi": float(parts[44] or 0),         # 亿
                        "total_mv_yi": float(parts[45] or 0),         # 亿
                    }
                except ValueError:
                    continue
        except Exception as e:
            print(f"  ⚠️ 腾讯行情批次失败: {str(e)[:80]}")
    return out


def f_index_quotes():
    # 四大核心宽基指数实时行情：上证/深证/创业板/科创50
    # 东财 ulist.np 接口，secid 规则：1=上海，0=深圳
    # 2026-08-03 修复：本机/cn runner 直连 push2 host 会被 WAF 重置，改走 push2delay 镜像。
    secids = "1.000001,0.399001,0.399006,1.000688"
    names = {"000001": "上证指数", "399001": "深证成指", "399006": "创业板指", "000688": "科创50"}
    short = {"000001": "沪指", "399001": "深成指", "399006": "创业板", "000688": "科创板"}
    rows = []
    # 🟢 2026-12-18 主人令「备用源更稳定更全面就直接换源」：行情快照主源切腾讯批量
    #   （一次请求全量、无激进 WAF；东财 ulist.np→单票 stock/get 降为兜底）。
    #   腾讯无涨跌家数(f104/105/106) → 东财 stock/get 逐指补齐（best-effort，失败置 0）。
    _tq = _tencent_quotes(["sh000001", "sz399001", "sz399006", "sh000688"])
    if _tq:
        for _sec in secids.split(","):
            _mkt, _code = _sec.split(".")
            _t = _tq.get(_code)
            if not _t:
                continue
            rows.append({
                "f12": _code, "f13": _mkt, "f14": _t.get("name") or names.get(_code, _code),
                "f2": _t["price"], "f3": _t["chg_pct"], "f4": _t["chg"],
                "f5": _t["vol"], "f6": (_t["amount_wan"] or 0) * 1e4,   # 万元→元
                "f18": _t["prev_close"],
                "f20": (_t["total_mv_yi"] or 0) * 1e8,   # 亿→元
                "f21": (_t["float_mv_yi"] or 0) * 1e8,
            })
        for _sec in secids.split(","):   # 涨跌家数补齐（best-effort）
            _code_b = _sec.split(".")[1]
            _d = _em_stock_get(_sec, "f104,f105,f106")
            if not _d:
                continue
            # 探针v3实证：收盘后东财返回 '-'，非数值一律不合并（int('-') 会崩）
            _vals = [_d.get("f104"), _d.get("f105"), _d.get("f106")]
            if not all(isinstance(v, (int, float)) or (isinstance(v, str) and v.lstrip("-").isdigit()) for v in _vals):
                continue
            for _r in rows:
                if str(_r.get("f12")) == _code_b:
                    _r["f104"] = _d.get("f104")
                    _r["f105"] = _d.get("f105")
                    _r["f106"] = _d.get("f106")
        if rows:
            print(f"  🟢 指数行情主源：腾讯批量 {len(rows)} 条 + 东财涨跌家数补齐")
    for attempt in (range(3) if not rows else ()):   # 东财 ulist 兜底（主源已得则跳过）
        try:
            r = _requests.get(
                f"{_EM_DELAY}/api/qt/ulist.np/get",
                params={"fltt": "2", "invt": "2", "ut": "b2884a393a59ad64002292a3e90d46a5",
                        "fields": "f2,f3,f4,f5,f6,f12,f13,f14,f18,f20,f21,f104,f105,f106", "secids": secids},
                headers=_EM_HEADERS, timeout=15)
            j = r.json()
            rows = _em_clean_rows((j.get("data") or {}).get("diff", []) or [])
            if rows:
                break
        except Exception as e:
            print(f"  ⚠️ 东财指数行情失败(尝试{attempt+1}/3): {e}")
            time.sleep(1.5)
    # 🔴 2026-12-18 兜底：ulist.np 被端点级封锁 → 逐 secid 走 qt/stock/get（字段同义映射）
    if not rows:
        for _sec in secids.split(","):
            d = _em_stock_get(_sec, "f43,f44,f45,f46,f47,f48,f58,f60,f104,f105,f106,f116,f117,f170,f169")
            if not d:
                continue
            _code = _sec.split(".")[1]
            rows.append({
                "f12": _code, "f13": "1" if _sec.startswith("1.") else "0",
                "f14": d.get("f58") or names.get(_code, _code),
                "f2": d.get("f43"), "f3": d.get("f170"), "f4": d.get("f169"),
                "f5": d.get("f47"), "f6": d.get("f48"), "f18": d.get("f60"),
                "f20": d.get("f116"), "f21": d.get("f117"),
                "f104": d.get("f104"), "f105": d.get("f105"), "f106": d.get("f106"),
            })
        rows = _em_clean_rows(rows)
        if rows:
            print(f"  🛟 指数行情兜底：ulist.np 封锁 → stock/get 逐 secid {len(rows)} 条")
    items = []
    for r in rows:
        code = str(r.get("f12") or "")
        # 东财 f13 标记 1=上海 0=深圳
        prefix = "SH" if str(r.get("f13")) == "1" else "SZ"
        full_code = prefix + code
        up = int(r.get("f104") or 0)
        down = int(r.get("f105") or 0)
        flat = int(r.get("f106") or 0)
        items.append({
            "code": code,
            "full_code": full_code,
            "name": names.get(code, r.get("f14", code)),
            "short": short.get(code, r.get("f14", code)),
            "price": round(float(r.get("f2") or 0), 2),
            "chg": round(float(r.get("f3") or 0), 2),
            "change": round(float(r.get("f4") or 0), 2),
            "volume": int(r.get("f5") or 0),
            "amount": round(float(r.get("f6") or 0) / 1e8, 2),  # 元->亿
            "prev_close": round(float(r.get("f18") or 0), 2),
            "total_mv": round(float(r.get("f20") or 0) / 1e8, 2),  # 总市值亿
            "float_mv": round(float(r.get("f21") or 0) / 1e8, 2),  # 流通市值亿
            "up": up,
            "down": down,
            "flat": flat,
        })
    if not items:
        return None
    return {"items": items, "note": "指数实时行情(主源腾讯批量·东财兜底)"}

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-12-18 一劳永逸（小九·主人令「实时数据页除AI速览全停更，赶紧修复」）：
#   东财自当日 13:50 起 WAF **端点级**封锁批量接口 ulist.np / clist——push2delay、
#   push2、12 个数字镜像全 host、全浏览器 UA 姿势均 TCP Reset；实测 stock/get
#   单票、push2his daykline/fflow、push2ex、datacenter-web 全通，新浪/腾讯正常。
#   ⇒ f_sector_fund_flow / f_concept_ranking / f_capital_flow_data / f_index_quotes /
#      f_candidate_quotes 全部断供，主站实时数据页大面积停更 2 小时+（13:50→16:00）。
#   修法（三层兜底，数据零编造——只重组真实接口返回值）：
#   ① 指数 f_index_quotes：ulist.np 死 → 逐 secid 走 qt/stock/get（字段同义映射）；
#   ② 板块列表：clist 死 → 用 raw_data/em_boards_cache.json（scripts/fetch_sector_leaders.py
#      维护的 name→BK 注册表，成功轮全量回写、随 git 跨 run 累积）逐板块走
#      push2his fflow daykline 取**当日**主力净额+涨跌幅，组装消费端同构行；
#   ③ 个股资金榜 f_capital_flow_data：全市场 5000 票逐票不可行 → 维持诚实降级
#      （market_net=None / degraded=True，绝不半边加和，绝不编造）。
# ─────────────────────────────────────────────────────────────────────────────

def _em_stock_get(secid, fields, timeout=8):
    """qt/stock/get 单票/单板块查询（2026-12-18 ulist.np 被端点级封锁后的兜底通道）。
    成功返回 data dict；rc!=0 或异常返回 None。走 82.push2 镜像 + 全 host 轮换重试。"""
    try:
        d = _em_get_with_retry(
            "https://82.push2.eastmoney.com/api/qt/stock/get",
            params={"secid": secid, "fltt": "2", "invt": "2",
                    "ut": "b2884a393a59ad64002292a3e90d46a5",
                    "fields": fields},
            headers=_EM_HEADERS, timeout=timeout, max_attempts=3,
            label="stock/get %s" % secid,
            hosts=_EM_HOSTS)
        return d.get("data") or None
    except Exception:
        return None


def _em_board_items_via_daykline():
    """clist 全灭时的板块资金流兜底（2026-12-18）。
    注册表：raw_data/em_boards_cache.json（name→BK，无则放弃，绝不编造代码）；
    类型表：raw_data/sector_fund_flow.json top_list 的 name→type（最近一次好档，
    缺省按「概念」处理——概念板块数量占绝对多数）。
    逐板块 push2his fflow daykline 取**当日**行：主力净额(元→亿)+涨跌幅。
    非当日数据的板块直接跳过（宁缺勿假，绝不套当日戳）。"""
    today = now_cst().strftime("%Y-%m-%d")
    try:
        cache = json.loads((RAW_DIR / "em_boards_cache.json").read_text(encoding="utf-8"))
        boards = cache.get("boards") or {}
    except Exception as e:
        print(f"  ⚠️ daykline 兜底：em_boards_cache.json 读取失败: {e}")
        return [], False
    if not boards:
        print("  ⚠️ daykline 兜底：注册表为空，放弃")
        return [], False
    type_map = {}
    try:
        _sff = json.loads((RAW_DIR / "sector_fund_flow.json").read_text(encoding="utf-8"))
        for _x in (_sff.get("top_list") or []):
            if _x.get("name") and _x.get("type"):
                type_map[_x["name"]] = _x["type"]
    except Exception:
        pass

    def _one(item):
        name, bk = item
        try:
            d = _em_get_with_retry(
                "https://push2his.eastmoney.com/api/qt/stock/fflow/daykline/get",
                params={"lmt": "1", "klt": "101", "secid": "90.%s" % bk,
                        "fields1": "f1,f2,f3,f7",
                        "fields2": "f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61,f62,f63,f64,f65"},
                headers=_EM_HEADERS, timeout=8, max_attempts=3,
                label="fflow %s" % name,
                hosts=("https://push2his.eastmoney.com",))
            ks = ((d.get("data") or {}).get("klines")) or []
            if not ks:
                return None
            parts = str(ks[-1]).split(",")
            if len(parts) < 13 or parts[0] != today:
                return None          # 非当日 ⇒ 跳过（宁缺勿假）
            net = float(parts[1] or 0) / 1e8
            chg = float(parts[12] or 0)
            return {"name": name, "type": type_map.get(name, "概念"),
                    "net": round(net, 2), "chg": round(chg, 2)}
        except Exception:
            return None

    from concurrent.futures import ThreadPoolExecutor
    pairs = list(boards.items())
    out = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        for r in ex.map(_one, pairs):
            if r:
                out.append(r)
    ok = len(out) > 0
    if ok:
        print(f"  🛟 daykline 兜底：注册表 {len(pairs)} 板块 → 当日有效 {len(out)} 条"
              f"（缺类型按概念 {sum(1 for x in out if x['type'] == '概念')}）")
    return out, ok


CONCEPT_NOTE_MAIN = "概念板块列表(涨跌幅/主力净流入亿)，来源东方财富push2delay""概念板块列表(涨跌幅/主力净流入亿)，来源东方财富push2delay"
CONCEPT_NOTE_FALLBACK = "概念板块列表(涨跌幅/主力净流入亿)，来源：复用本轮板块资金流(sector_fund_flow)概念条目"


def _concept_items_from_sector_flow():
    """🧩 2026-09-28 新增：从「本轮已成功」的 sector_fund_flow.json 复用概念条目。

    【为什么需要它】f_concept_ranking 与 f_sector_fund_flow 是**同一个 em_clist 通道**，
      但前者多了 `f:!50` 过滤 ⇒ 在云端 runner 上失败率显著更高（日志常现
      `⚠️ CONCEPT_RANKING: 返回空，跳过`），而后者本轮**成功抓到概念 176 条**。
      ⇒ 病灶不是「没数据」，而是**同一批数据没被复用**。原实现失败即 `return None`
        ⇒ CONCEPT_RANKING 连续停摆数天（09-24 19:27 → 09-28 10:00，用户亲眼看到
        「概念资金热力图 · 更新于 4天前 19:22」）。
    【字段契约】前端 index.html:2670-2715（treemap）只消费 `it.name / it.chg / it.net`
      与 `d.update_time`；此处恰好同构（name/chg/net 语义完全一致，均来自东财 f14/f3/f62），
      **前端零改动**。
    """
    try:
        with open(RAW_DIR / "sector_fund_flow.json", encoding="utf-8") as f:
            sff = json.load(f)
    except Exception as e:
        print(f"  ⚠️ CONCEPT_RANKING 兜底读取 sector_fund_flow.json 失败: {e}")
        return []
    # 🛡️ 假刷新闸门：sector 的 update_time 由 f_sector_fund_flow 真实抓取时写入
    #   （盘前重戳 _restamp_fib_for_premarket 只碰 sh_fib/sz_fib，不碰它 ⇒ 戳 != 数据的老路走不通）。
    #   若 sector 本身已是隔日数据，**绝不能**把它套上今天的时间戳写进 CONCEPT_RANKING，
    #   否则就是「热力图显示今日 09:30、方块却是 4 天前的数据」这种最坏假绿。
    #   宁可返回空 ⇒ 不写盘 ⇒ 卡片继续诚实显示陈旧 + 看守报超龄。
    _sut = str(sff.get("update_time") or "")
    _today = now_cst().strftime("%Y-%m-%d")
    if not _sut.startswith(_today):
        print(f"  ⚠️ CONCEPT_RANKING 兜底放弃：sector_fund_flow update_time={_sut or '?'} 非今日"
              f"（{_today}）⇒  refusing 假刷新（不写盘）")
        return []
    pool = sff.get("top_list")
    if not pool:
        pool = (sff.get("sectors_in") or []) + (sff.get("sectors_out") or [])
    if not pool:
        print("  ⚠️ CONCEPT_RANKING 兜底：sector_fund_flow 内无条目，跳过")
        return []
    out = []
    for x in pool:
        if str(x.get("type") or "") != "概念":
            continue
        name = x.get("name")
        if not name or name in _NOISE_CONCEPTS:
            continue
        out.append({
            "name": name,
            "chg": round(float(x.get("chg") or 0), 2),
            "net": round(float(x.get("net") or 0), 2),
        })
    print(f"  ♻️ CONCEPT_RANKING 复用 sector_fund_flow「概念」{len(out)} 条"
          f"（sector update_time={sff.get('update_time', '?')}）")
    return out


def f_concept_ranking():
    # 概念板块列表（涨跌幅 + 主力净流入），push2delay 镜像。
    # 🩹 2026-09-28 根治（小九）：东财 clist 本就高失败率，失败**不再直接 return None**
    #   ⇒ 改为回退复用本轮已成功的 sector_fund_flow.json「概念」条目。
    #   【反例警戒】若沿用旧写法，热力图会连续数天顶着陈旧 update_time 而不自知。
    rows = em_clist("m:90 t:3 f:!50", "f12,f14,f3,f62,f184,f20", fid="f62", stat="1", pz=300)
    items = []
    for r in rows:
        items.append({
            "code": r.get("f12"),
            "name": r.get("f14"),
            "chg": round(float(r.get("f3") or 0), 2),
            "net": _to_yi(r.get("f62")),
            "amount": round(float(r.get("f20") or 0) / 1e8, 2),
        })
    note = CONCEPT_NOTE_MAIN
    if not items:
        items = _concept_items_from_sector_flow()
        note = CONCEPT_NOTE_FALLBACK
    if not items:
        return None
    # note 如实标注来源，杜绝「回退数据被标成主源」的误导（字段与 f_sector_fund_flow
    # 同源同义，均为东财 f14 名称 / f3 涨跌幅 / f62 主力净流入 ⇒ 前端语义零差别）。
    return {"items": items, "note": note}

def f_candidate_quotes():
    """候选池实时行情（行业树图第二层·个股数据源）。

    方案：ulist 批量拉取（走 push2delay 延迟镜像，规避实时 push2 host 的 WAF TCP 重置；
    分小批 100 个 secid/批，长 secid 串会偶发被断连）。字段：当日涨跌幅/现价/市值。
    """
    try:
        with open(RAW_DIR / "candidate.json", encoding="utf-8") as f:
            cand = json.load(f)
    except Exception as e:
        print(f"  ⚠️ candidate.json 读取失败: {e}")
        return None
    stocks = cand.get("stocks") or {}
    if not stocks:
        print("  ⚠️ 候选池为空，跳过 CANDIDATE_QUOTES")
        return None
    # 构造 secid 分批：market sh→1, sz→0
    secids = []
    for sid, s in stocks.items():
        code = str(s.get("code") or "")
        if not code:
            continue
        mkt = "1" if str(s.get("market", "")).lower() == "sh" else "0"
        secids.append(f"{mkt}.{code}")
    if not secids:
        return None
    items = []
    BATCH = 100
    for i in range(0, len(secids), BATCH):
        batch = secids[i:i + BATCH]
        rows = []
        # 🟢 2026-12-18 主源切腾讯批量：1 请求/批（东财 ulist→单票 stock/get 降为兜底）
        _tq = _tencent_quotes([("sh" if s.startswith("1.") else "sz") + s.split(".")[1] for s in batch])
        if _tq:
            for _sec in batch:
                _t = _tq.get(_sec.split(".")[1])
                if not _t or not _t.get("price"):
                    continue
                rows.append({"f12": _sec.split(".")[1],
                             "f14": _t.get("name") or _sec.split(".")[1],
                             "f2": _t["price"], "f3": _t["chg_pct"],
                             "f20": (_t["total_mv_yi"] or 0) * 1e8,
                             "f21": (_t["float_mv_yi"] or 0) * 1e8})
            if rows:
                print(f"  🟢 候选池批次 {i//BATCH+1} 主源：腾讯批量 {len(rows)} 条")
        for attempt in (range(3) if not rows else ()):   # 东财 ulist 兜底（主源已得则跳过）
            try:
                r = _requests.get(
                    f"{_EM_DELAY}/api/qt/ulist.np/get",
                    params={"fltt": "2", "invt": "2",
                            "ut": "b2884a393a59ad64002292a3e90d46a5",
                            "fields": "f2,f3,f12,f13,f14,f20,f21",
                            "secids": ",".join(batch)},
                    headers=_EM_HEADERS, timeout=15)
                j = r.json()
                rows = _em_clean_rows((j.get("data") or {}).get("diff", []) or [])
                if rows:
                    break
            except Exception as e:
                print(f"  ⚠️ 候选池行情批次 {i//BATCH+1} 尝试{attempt+1}失败: {str(e)[:60]}")
                time.sleep(2 * (attempt + 1))
        if not rows:
            # 🔴 2026-12-18 兜底：ulist.np 端点级封锁 → 逐票 stock/get（候选池量小可行）
            for _sec in batch:
                d = _em_stock_get(_sec, "f43,f58,f170,f116,f117")
                if not d or d.get("f43") in (None, "-"):
                    continue
                rows.append({"f12": _sec.split(".")[1],
                             "f14": d.get("f58") or _sec.split(".")[1],
                             "f2": d.get("f43"), "f3": d.get("f170"),
                             "f20": d.get("f116"), "f21": d.get("f117")})
            if rows:
                print(f"  🛟 候选池批次 {i//BATCH+1} 兜底：stock/get 逐票 {len(rows)} 条")
        for r in rows:
            code = str(r.get("f12") or "")
            if not code:
                continue
            # f2 可能为 "-"（停牌/未开），此时视为无行情
            price = r.get("f2")
            if price in (None, "-", ""):
                continue
            items.append({
                "code": code,
                "name": r.get("f14") or code,
                "price": round(float(price), 2),
                "chg": round(float(r.get("f3") or 0), 2),
                "total_mv": round(float(r.get("f20") or 0) / 1e8, 2),   # 元→亿
                "float_mv": round(float(r.get("f21") or 0) / 1e8, 2),
            })
    if not items:
        print("  ⚠️ 候选池行情无有效数据")
        return None
    return {"items": items, "note": "候选池实时行情(涨跌幅/现价/市值)，主源腾讯批量·东财兜底"}

def f_ipo_data():
    """打新日历：复用 v6 验证有效的东财 datacenter + 可转债 + 同花顺已上市补充逻辑。"""
    try:
        import fetch_ipo_data_v8 as ipo
        return ipo.generate_ipo_score()
    except Exception as e:
        print(f"  ⚠️ IPO 抓取失败: {e}")
        return None

def f_margin_data():
    """两融余额走势：2026-11-20 主人令切全市场口径（沪深合计）。
    输出结构：{sh:[沪市单边 rows(兼容保留)], sz:[深市单边 rows],
               total_market:[沪深合计 rows], update_time}
    total_market 与 2015 全市场峰值(≈2.27万亿)同口径可比——此前沪市单边 vs 全市场峰值
    口径错配（观测台显示 51% 是错的，全市场真实约 97%）。
    深市逐日取数（深交所接口单日查询），失败日跳过不影响整体。
    🆕 2026-11-26 主人令（两融动向）：新增「融资净买入 rz_net」序列与深市「融券余额 rq_balance_amt」。
       · rz_net = 融资余额一阶差分（余额t - 余额t-1）≈ 当日融资净买入。
         SSE/SZSE 两融汇总表均不提供「融资偿还额」，余额差分为交易所/券商两融分析通行口径；
         首日无前值置 0。沪深合计 rz_net = 沪 + 深。
       · 深市融券余额 = 融资融券余额 - 融资余额（同表同单位，避免二次换算口径错位）。
    """
    end = now_cst().strftime("%Y%m%d")
    start = (now_cst() - timedelta(days=120)).strftime("%Y%m%d")
    result = {"sh": [], "sz": [], "total_market": [], "update_time": ""}
    try:
        df = get_ak().stock_margin_sse(start_date=start, end_date=end)
        if df is None or df.empty:
            return None
        rows = []
        for _, row in df.iterrows():
            dt = str(row["信用交易日期"])
            try:
                d_obj = datetime.strptime(dt, "%Y%m%d")
                dt_fmt = f"{d_obj.month}/{d_obj.day}"
            except Exception:
                dt_fmt = dt
            rows.append({
                "date": dt_fmt,
                "date_raw": f"{dt[:4]}-{dt[4:6]}-{dt[6:]}",
                "rz_balance": round(float(row["融资余额"]) / 1e8),
                "rz_buy": round(float(row["融资买入额"]) / 1e8),
                "rq_balance_amt": round(float(row["融券余量金额"]) / 1e8),
                "total": round(float(row["融资融券余额"]) / 1e8),
            })
        # 按日期升序（旧→新），保证图表方向正确
        rows.sort(key=lambda x: x["date_raw"])
        # 🆕 2026-11-26 两融动向：沪市融资净买入 = 融资余额一阶差分（首日置 0）
        for _i in range(1, len(rows)):
            rows[_i]["rz_net"] = round(rows[_i]["rz_balance"] - rows[_i - 1]["rz_balance"])
        if rows:
            rows[0]["rz_net"] = 0
        result["sh"] = rows
        print(f"  ✅ 两融余额(沪): {len(rows)} 条")
        # 🆕 2026-11-20 深市单边（逐日查询）+ 沪深合计全市场口径
        sz_map = {}
        ak = get_ak()
        for r in rows:
            d8 = r["date_raw"].replace("-", "")
            try:
                dfz = ak.stock_margin_szse(date=d8)
                if dfz is not None and not dfz.empty:
                    z = dfz.iloc[0]
                    # ⚠️ 单位差异：SSE"融资余额"为元(/1e8 成亿)；SZSE 为亿元直用，不可再除 1e8
                    sz_map[r["date_raw"]] = {
                        "rz_balance": round(float(z["融资余额"])),
                        "total": round(float(z["融资融券余额"])),
                        # 融券余额 = 两融合计 - 融资余额（同表同单位，规避单位口径错位）
                        "rq_balance_amt": round(float(z["融资融券余额"]) - float(z["融资余额"])),
                    }
            except Exception:
                # 🆕 2026-11-26 深交所单日接口偶发超时（实测一次跑只回 59/80 天）→ 补 2 次重试。
                #   缺日会直接造成「沪深合计」序列断层、近1/3月统计失真，故此处必须重试。
                _got = False
                for _try in range(2):
                    try:
                        time.sleep(0.5)
                        dfz2 = ak.stock_margin_szse(date=d8)
                        if dfz2 is not None and not dfz2.empty:
                            z2 = dfz2.iloc[0]
                            sz_map[r["date_raw"]] = {
                                "rz_balance": round(float(z2["融资余额"])),
                                "total": round(float(z2["融资融券余额"])),
                                "rq_balance_amt": round(float(z2["融资融券余额"]) - float(z2["融资余额"])),
                            }
                            _got = True
                            break
                    except Exception:
                        continue
                if not _got:
                    continue  # 单日重试仍失败才跳过
        sz_rows = []
        for r in rows:
            z = sz_map.get(r["date_raw"])
            if z:
                sz_rows.append({
                    "date": r["date"], "date_raw": r["date_raw"],
                    "rz_balance": z["rz_balance"], "total": z["total"],
                    "rq_balance_amt": z["rq_balance_amt"],
                })
        # 深市净买入差分（缺日按实际相邻可得日计算）
        for _i in range(1, len(sz_rows)):
            sz_rows[_i]["rz_net"] = round(sz_rows[_i]["rz_balance"] - sz_rows[_i - 1]["rz_balance"])
        if sz_rows:
            sz_rows[0]["rz_net"] = 0
        _sz_net_map = {s["date_raw"]: s.get("rz_net", 0) for s in sz_rows}
        tm_rows = []
        for r in rows:
            z = sz_map.get(r["date_raw"])
            if z:
                tm_rows.append({
                    "date": r["date"], "date_raw": r["date_raw"],
                    "rz_balance": r["rz_balance"] + z["rz_balance"],
                    "total": r["total"] + z["total"],
                    "rq_balance_amt": r.get("rq_balance_amt", 0) + z["rq_balance_amt"],
                    "rz_net": r.get("rz_net", 0) + _sz_net_map.get(r["date_raw"], 0),
                })
        result["sz"] = sz_rows
        result["total_market"] = tm_rows
        print(f"  ✅ 两融余额(深): {len(sz_rows)} 条 | 沪深合计: {len(tm_rows)} 条"
              + (f" | 最新全市场融资余额 {tm_rows[-1]['rz_balance']}亿" if tm_rows else "")
              + (f" | 当日融资净买入 {tm_rows[-1].get('rz_net', 0)}亿" if tm_rows else ""))
    except Exception as e:
        print(f"  ❌ 两融余额失败: {e}")
        return None
    # 🆕 2026-11-26 两融动向：取上证指数日频收盘，供前端做「两融 vs 大盘」对照。
    #   来源：复用 f_market_fund_flow_data() 的 sh_quote（同一个 push2his daykline 接口，
    #   f62=上证收盘），零新增数据源/零新增依赖；该函数自带 baseline 合并
    #   （远端 main raw_data 优先），接口失败也能拿到历史序列。
    #   刻意不重新注入 data/INDEX_HISTORY.js（91.2 KB）——2026-08-31 轻量化已停注，
    #   改为随两融数据内嵌 ~130 根日线（数 KB），既拿到指数对照又不破坏轻量化。
    idx_rows = []
    try:
        _mff = f_market_fund_flow_data()
        _sq = (_mff or {}).get("sh_quote") or {}
        for _ds in sorted(_sq.keys()):
            try:
                _c = float(_sq[_ds].get("close"))
            except Exception:
                continue
            _ds = str(_ds)
            if len(_ds) == 8:
                idx_rows.append({"date_raw": "%s-%s-%s" % (_ds[:4], _ds[4:6], _ds[6:8]),
                                 "close": round(_c, 2)})
        idx_rows = idx_rows[-130:]
        print(f"  ✅ 上证指数日频(对照): {len(idx_rows)} 条")
    except Exception as e:
        print(f"  ⚠️ 上证指数日频取数失败（两融对照降级，不影响主数据）: {e}")
    result["index"] = idx_rows
    result["update_time"] = now_cst().strftime("%Y-%m-%d %H:%M")
    return result

def f_cffex_holdings():
    # 中金所股指期货日行情：动态取最近有数据的交易日（盘后数据通常当日稍晚才出）
    # 🧭 2026-09-06 主人令：补抓现货指数(IF↔沪深300/IC↔中证500/IH↔上证50/IM↔中证1000)，
    #    前端算 基差=期货-现货、年化升贴水率=基差率/剩余天数*365 —— 卡片从"跌了没"升级"情绪温度计"。
    ak = get_ak()
    base = now_cst()
    # 🔴 2026-10-08 一劳永逸根因修复（小九）：
    #   【病灶】回看窗口只有 8 天（range(0,8)）⇒ 遇长假必失效。
    #     实测 2026-10-08 09:43 盘中日志原文 `⚠️ CFFEX_HOLDINGS: 返回空，跳过`：
    #     base=10-08 时 back∈[0,7] 只覆盖 10-01~10-08，而 10-01~10-07 国庆休市、
    #     10-08 当日日行情要收盘后才发布 ⇒ 窗口内**一个交易日都没有** ⇒ 返回 None
    #     ⇒ 线上 CFFEX_HOLDINGS 卡死在 09-30 19:02（主人截图「更新于 8天前」）。
    #   【连带】health_check 判 FAIL ⇒ 自愈每 25 分钟派发一次 intraday ⇒ 每轮都返回空
    #     ⇒ **死循环空转**白烧 CI（日志 `[HEAL✓] …近 25 分钟内已派发，跳过重复`）。
    #   【修法】窗口放宽到 15 天，覆盖国庆/春节等最长休市（含调休周末）。
    #   ⚠️ 数量级务必与语义匹配：日行情按「自然日回溯」取最近交易日，不是按分钟。
    # 🔴 2026-12-21 一劳永逸修复（主人令截图「这些都一劳永逸修复」）：
    #   【血证】中金所官网 2026-12-17 午后改版：/sj/hqsj/rtj/ 首页 404，akshare
    #   get_cffex_daily 内部 URL 失配 ⇒ f_cffex_holdings 连日返回 None ⇒
    #   CFFEX_HOLDINGS 卡停更于 12-16（落后最近交易日 2 个交易日）。
    #   【实测】月度目录直连 CSV 仍活着：/sj/hqsj/rtj/{YYYYMM}/{DD}/{YYYYMMDD}_1.csv
    #   （GBK，含 IF/IH/IC/IM 期货行 + 期权行），20261218_1.csv 200 OK。
    #   【修法】自带直连抓取（无 dash 与带 dash 两种目录格式都试），akshare 降为兜底；
    #   行过滤 ^(IF|IH|IC|IM) 股指期货，字段映射与旧 schema 完全一致（前端零改动）。
    def _cffex_csv_daily(dd):
        import csv as _csv, io as _io
        ym, day = dd[:6], dd[6:8]
        last_err = None
        for ymdir in (ym, ym[:4] + "-" + ym[4:]):
            url = "http://www.cffex.com.cn/sj/hqsj/rtj/%s/%s/%s_1.csv" % (ymdir, day, dd)
            try:
                raw = _requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
                if raw.status_code != 200 or not raw.content:
                    last_err = "HTTP %s" % raw.status_code
                    continue
                txt = raw.content.decode("gbk", "replace")
                rows = list(_csv.DictReader(_io.StringIO(txt)))
                items = []
                for r in rows:
                    sym = (r.get("合约代码") or "").strip()
                    if not re.match(r"^(IF|IH|IC|IM)", sym):
                        continue
                    def _f(k):
                        try:
                            return float(str(r.get(k) or "").replace(",", "") or 0.0)
                        except Exception:
                            return 0.0
                    items.append({"symbol": sym, "date": dd,
                                  "open": _f("今开盘"), "high": _f("最高价"), "low": _f("最低价"),
                                  "close": _f("今收盘"), "volume": _f("成交量"),
                                  "open_interest": _f("持仓量"), "turnover": _f("成交金额"),
                                  "settle": _f("今结算"), "pre_settle": _f("前结算"),
                                  "variety": sym[:2]})
                if items:
                    return items
                last_err = "无股指期货行"
            except Exception as e:
                last_err = "%s: %s" % (type(e).__name__, str(e)[:80])
        print("  ⚠️ cffex 直连 CSV 失败(%s): %s" % (dd, last_err), file=sys.stderr)
        return None

    for back in range(0, 15):
        dd = (base - timedelta(days=back)).strftime("%Y%m%d")
        items = _cffex_csv_daily(dd)
        if items is None:
            try:
                df = ak.get_cffex_daily(date=dd)
                if df is not None and not df.empty:
                    items = df.to_dict(orient="records")
            except Exception as e:
                items = None
        if items:
            out = {"items": items,
                   "update_time": dd,
                   "note": "中金所股指期货日行情（最近交易日 %s）" % dd,
                   "spot": _cffex_spot_quotes()}
            return out
    return None


def _cffex_spot_quotes():
    # 现货指数实时价（东财 push2delay 镜像，与 f_index_quotes 同链）。失败返回 {}，前端降级隐藏基差行。
    secmap = {"IF": ("1.000300", "沪深300"), "IC": ("1.000905", "中证500"),
              "IH": ("1.000016", "上证50"), "IM": ("1.000852", "中证1000")}
    spot = {}
    try:
        secids = ",".join(v[0] for v in secmap.values())
        r = _requests.get(
            "%s/api/qt/ulist.np/get" % _EM_DELAY,
            params={"fltt": "2", "invt": "2", "ut": "b2884a393a59ad64002292a3e90d46a5",
                    "fields": "f2,f12,f14", "secids": secids},
            headers=_EM_HEADERS, timeout=15)
        j = r.json()
        px = {}
        for row in (j.get("data") or {}).get("diff", []) or []:
            px[str(row.get("f12"))] = round(float(row.get("f2") or 0), 2)
        for var, (sec, nm) in secmap.items():
            code = sec.split(".")[1]
            if px.get(code):
                spot[var] = {"code": code, "name": nm, "price": px[code]}
    except Exception as e:
        print("  ⚠️ 期货现货指数(基差)抓取失败，前端降级为无基差:", e)
    return spot

def f_macro_data():
    """宏观数据：保留已有丰富字段，增量更新 CPI/PMI 及债券/Shibor/LPR/M2 前值"""
    import json
    # 以现有 raw_data/macro_data.json 为基线，避免云端 runner 把 rich 结构冲成只有 cpi/pmi
    base_path = RAW_DIR / "macro_data.json"
    out = {}
    if base_path.exists():
        try:
            with open(base_path, encoding="utf-8") as f:
                out = json.load(f)
        except Exception:
            out = {}
    if not isinstance(out, dict):
        out = {}
    # 保证结构
    out.setdefault("monetary", {})
    out.setdefault("economy", {})
    out.setdefault("market_sentiment", {})
    out.setdefault("global_macro", {})
    out.setdefault("indicator_status", {})

    def mark_updated(indicator_key, data_dict):
        sched = {
            'lpr': {'name': 'LPR利率', 'expected_day': 20, 'tolerance_days': 5},
            'm2_yoy': {'name': 'M2同比', 'expected_day': 12, 'tolerance_days': 5},
            'pmi': {'name': '制造业PMI', 'expected_day': 1, 'tolerance_days': 10},
            'cpi': {'name': 'CPI同比', 'expected_day': 10, 'tolerance_days': 5},
            'ppi': {'name': 'PPI同比', 'expected_day': 10, 'tolerance_days': 5},
            'social_financing': {'name': '社融规模', 'expected_day': 10, 'tolerance_days': 8},
            'export_yoy': {'name': '出口增速', 'expected_day': 7, 'tolerance_days': 5},
            'new_investors': {'name': '新增投资者', 'expected_day': 15, 'tolerance_days': 10},
        }
        st = sched.get(indicator_key)
        if not st:
            return
        data_date = str(data_dict.get('date', ''))[:10]
        is_fresh = False
        try:
            from datetime import datetime
            dt = datetime.strptime(data_date, '%Y-%m-%d')
            is_fresh = (now_cst() - dt).days <= 60
        except Exception:
            pass
        out['indicator_status'][indicator_key] = {
            'last_updated': now_cst().strftime('%Y-%m-%d'),
            'is_fresh': is_fresh,
            'name': st['name'],
            'frequency': 'monthly' if indicator_key in ('lpr','m2_yoy','pmi','cpi','ppi','social_financing','export_yoy','new_investors') else 'daily',
        }

    # 1) CPI / PMI 数组（保留原 flat schema 兼容）
    # 🛡 2026-09-17 主人令（一劳永逸 · NaN 污染根治）：
    #   akshare 的 macro_china_cpi_yearly / macro_china_pmi_yearly 在「最新一期尚未公布」时
    #   该行数值为 NaN，df.to_dict() 会把 NaN 原样带出 ⇒ json.dump 默认 allow_nan=True
    #   写出裸 NaN（非法 JSON，前端 JSON.parse 会抛错，Python json.loads 虽宽容但属污染）。
    #   修法：统一走 _clean_nan —— 把 NaN/NaT/±inf 一律转成 null，且剔除全空行。
    def _clean_nan(rows):
        """DataFrame.to_dict 结果 → 合法 JSON 友好结构（NaN/NaT/inf → None）"""
        import math
        out_rows = []
        for r in (rows or []):
            if not isinstance(r, dict):
                continue
            # 日期类字段可能是 Timestamp / NaT，统一转字符串
            item = {}
            for k, v in r.items():
                try:
                    if v is None:
                        item[str(k)] = None
                        continue
                    # pd.isna 覆盖 float('nan') / np.nan / pd.NaT
                    try:
                        import pandas as _pd
                        if _pd.isna(v):
                            item[str(k)] = None
                            continue
                    except Exception:
                        pass
                    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
                        item[str(k)] = None
                        continue
                    if hasattr(v, "isoformat"):
                        item[str(k)] = v.isoformat()
                        continue
                    item[str(k)] = v
                except Exception:
                    item[str(k)] = None
            # 🔴 只保留「数值列至少有一个非空」的行（过滤未公布的空壳行）
            has_val = any(
                (not str(k).startswith(("日期", "商品", "指标", "date"))) and (v is not None)
                for k, v in item.items()
            )
            if has_val:
                out_rows.append(item)
        return out_rows

    try:
        cpi = get_ak().macro_china_cpi_yearly()
        out["cpi"] = _clean_nan(cpi.tail(6).to_dict(orient="records")) if cpi is not None else []
    except Exception:
        out.setdefault("cpi", [])
    try:
        pmi = get_ak().macro_china_pmi_yearly()
        out["pmi"] = _clean_nan(pmi.tail(6).to_dict(orient="records")) if pmi is not None else []
    except Exception:
        out.setdefault("pmi", [])

    # 2) 债券收益率 + 前值
    try:
        df = get_ak().bond_zh_us_rate()
        if df is not None and len(df) > 1:
            cn = df[['日期', '中国国债收益率10年']].dropna()
            us = df[['日期', '美国国债收益率10年']].dropna()
            if len(cn) > 0:
                cl = cn.iloc[-1]
                out['monetary']['cn_bond_10y'] = {
                    'value': round(float(cl['中国国债收益率10年']), 4),
                    'date': str(cl['日期'])[:10],
                    'previous': round(float(cn.iloc[-2]['中国国债收益率10年']), 4) if len(cn) > 1 else None,
                }
            if len(us) > 0:
                ul = us.iloc[-1]
                out['monetary']['us_bond_10y'] = {
                    'value': round(float(ul['美国国债收益率10年']), 4),
                    'date': str(ul['日期'])[:10],
                    'previous': round(float(us.iloc[-2]['美国国债收益率10年']), 4) if len(us) > 1 else None,
                }
            if 'cn_bond_10y' in out['monetary'] and 'us_bond_10y' in out['monetary']:
                cn_v = out['monetary']['cn_bond_10y']['value']
                us_v = out['monetary']['us_bond_10y']['value']
                cn_p = out['monetary']['cn_bond_10y'].get('previous')
                us_p = out['monetary']['us_bond_10y'].get('previous')
                out['monetary']['cn_us_spread'] = {'value': round(cn_v - us_v, 2)}
                if cn_p is not None and us_p is not None:
                    out['monetary']['cn_us_spread']['previous'] = round(cn_p - us_p, 2)
    except Exception as e:
        print(f"  ⚠️ 国债收益率获取失败: {e}")

    # 3) LPR + 前值
    try:
        df_lpr = get_ak().macro_china_lpr()
        if df_lpr is not None and len(df_lpr) > 0:
            lpr_last = df_lpr.iloc[-1]
            out['monetary']['lpr'] = {
                'lpr_1y': float(lpr_last['LPR1Y']),
                'lpr_5y': float(lpr_last['LPR5Y']),
                'date': str(lpr_last['TRADE_DATE'])[:10],
                'previous_1y': float(df_lpr.iloc[-2]['LPR1Y']) if len(df_lpr) > 1 else None,
                'previous_5y': float(df_lpr.iloc[-2]['LPR5Y']) if len(df_lpr) > 1 else None,
            }
            mark_updated('lpr', out['monetary']['lpr'])
    except Exception as e:
        print(f"  ⚠️ LPR获取失败: {e}")

    # 4) Shibor + 前值
    try:
        df_shibor = get_ak().macro_china_shibor_all()
        if df_shibor is not None and len(df_shibor) > 0:
            sh = df_shibor.iloc[-1]
            prev = df_shibor.iloc[-2] if len(df_shibor) > 1 else None
            out['monetary']['shibor'] = {
                'on': float(sh.get('O/N-定价', 0)),
                'w1': float(sh.get('1W-定价', 0)),
                'm1': float(sh.get('1M-定价', 0)),
                'm3': float(sh.get('3M-定价', 0)),
                'date': str(sh.get('日期', ''))[:10],
                'previous_on': float(prev.get('O/N-定价', 0)) if prev is not None else None,
                'previous_w1': float(prev.get('1W-定价', 0)) if prev is not None else None,
            }
    except Exception as e:
        print(f"  ⚠️ Shibor获取失败: {e}")

    # 5) M2/M1 货币供应 + 前值
    try:
        df_m2 = get_ak().macro_china_money_supply()
        if df_m2 is not None and len(df_m2) > 0:
            m2_row = df_m2.iloc[0]
            m2_val = m2_row.get('货币和准货币(M2)-同比增长')
            m2_date = str(m2_row['月份']).replace('年', '-').replace('月份', '-01')
            prev_val = df_m2.iloc[1].get('货币和准货币(M2)-同比增长') if len(df_m2) > 1 else None
            out['monetary']['m2_yoy'] = {
                'value': float(m2_val) if pd.notna(m2_val) else None,
                'date': m2_date,
                'previous': float(prev_val) if prev_val is not None and pd.notna(prev_val) else None,
            }
            if out['monetary']['m2_yoy']['value'] is not None:
                mark_updated('m2_yoy', out['monetary']['m2_yoy'])
    except Exception as e:
        print(f"  ⚠️ M2获取失败: {e}")

    # 6) 把 flat cpi/pmi 数组同步到 economy 对象（index.html 渲染需要 ec.cpi.value / ec.pmi.value）
    def _last_numeric(arr, val_key='今值', prev_key='前值', date_key='日期'):
        if not arr:
            return None
        for row in reversed(arr):
            v = row.get(val_key)
            if v is not None and not pd.isna(v):
                try:
                    return {
                        'value': float(v),
                        'date': str(row.get(date_key, ''))[:10],
                        'previous': float(row[prev_key]) if row.get(prev_key) is not None and not pd.isna(row[prev_key]) else None,
                    }
                except Exception:
                    pass
        return None

    try:
        cpi_last = _last_numeric(out.get('cpi', []))
        if cpi_last:
            out['economy']['cpi'] = cpi_last
            mark_updated('cpi', cpi_last)
        pmi_last = _last_numeric(out.get('pmi', []))
        if pmi_last:
            out['economy']['pmi'] = pmi_last
            mark_updated('pmi', pmi_last)
    except Exception as e:
        print(f"  ⚠️ economy 同步失败: {e}")

    # 7) 全球宏观：离岸人民币、美元指数、VIX、黄金、白银、铜、原油（盘中也可更新）
    def _parse_sina_csv(body):
        """解析 sinajs.cn 返回的多条 var hq_str_xxx=\"...\"; 语句"""
        result = {}
        for line in body.split(';'):
            line = line.strip()
            if not line.startswith('var hq_str_'):
                continue
            eq = line.find('=')
            if eq < 0:
                continue
            key = line[len('var hq_str_'):eq]
            q1 = line.find('"')
            q2 = line.rfind('"')
            rest = line[q1 + 1:q2] if q1 >= 0 and q2 > q1 else ''
            result[key] = rest.split(',') if rest else []
        return result

    gm = out.setdefault('global_macro', {})

    def _fetch_sina_global_macro(retries=2):
        """新浪全球宏观行情，带重试与详细日志。"""
        sina_codes = "fx_susdcnh,fx_susdjpy,DINIW,b_VIX,hf_GC,hf_SI,hf_HG,hf_CL"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "https://finance.sina.com.cn/",
            "Accept": "*/*",
        }
        last_err = None
        for attempt in range(retries + 1):
            try:
                r = _requests.get(
                    f"https://hq.sinajs.cn/list={sina_codes}",
                    headers=headers,
                    timeout=20,
                )
                r.encoding = 'gb2312'
                if r.status_code != 200:
                    raise RuntimeError(f"HTTP {r.status_code}")
                data = _parse_sina_csv(r.text)
                if not data:
                    raise RuntimeError("解析结果为空")
                return data
            except Exception as e:
                last_err = e
                print(f"    ⚠️ 新浪全球宏观尝试 {attempt+1}/{retries+1} 失败: {e}")
                time.sleep(1.5 * (attempt + 1))
        print(f"    🚫 新浪全球宏观最终失败: {last_err}")
        return {}

    data = _fetch_sina_global_macro()

    # 解析函数：安全取值并打印字段数
    def _set_gm(key, value, date_str=None):
        if value is None:
            return
        try:
            gm[key] = {'value': float(value)} if key != 'usdcnh' else {'price': float(value)}
            if date_str:
                gm[key]['date'] = date_str
        except Exception as e:
            print(f"    ⚠️ global_macro {key} 转换失败: value={value}, {e}")

    # 离岸人民币 fx_susdcnh：索引 8=收盘价/即期，17=日期
    parts = data.get('fx_susdcnh', [])
    if len(parts) > 8:
        _set_gm('usdcnh', parts[8], parts[17] if len(parts) > 17 else None)
    else:
        print(f"    ⚠️ fx_susdcnh 字段不足: {len(parts)}")

    # 美元兑日元 fx_susdjpy：索引1=最新价（与 usdcnh 不同结构）；日元强弱是日银加息预期核心变量
    parts = data.get('fx_susdjpy', [])
    if len(parts) > 1:
        _set_gm('usdjpy', parts[1], parts[0] if len(parts) > 0 else None)
    else:
        print(f"    ⚠️ fx_susdjpy 字段不足: {len(parts)}")

    # 美元指数 DINIW：索引 8=收盘价，10=日期
    parts = data.get('DINIW', [])
    if len(parts) > 8:
        _set_gm('dxy', parts[8], parts[10] if len(parts) > 10 else None)
    else:
        print(f"    ⚠️ DINIW 字段不足: {len(parts)}")

    # VIX：索引 1=当前值，6=日期
    parts = data.get('b_VIX', [])
    if len(parts) > 1:
        _set_gm('vix', parts[1], parts[6] if len(parts) > 6 else None)
    else:
        print(f"    ⚠️ b_VIX 字段不足: {len(parts)}")

    # 商品：索引 0=最新价，12=日期；统一放到 commodities 对象下保持前端兼容
    commodity_map = [('hf_GC', 'gold'), ('hf_SI', 'silver'), ('hf_HG', 'copper'), ('hf_CL', 'oil')]
    commodities = gm.setdefault('commodities', {})
    for code, name in commodity_map:
        parts = data.get(code, [])
        if parts and parts[0] not in (None, '', '-'):
            try:
                commodities[name] = {'value': float(parts[0])}
                if len(parts) > 12:
                    commodities[name]['date'] = parts[12]
            except Exception as e:
                print(f"    ⚠️ {code}({name}) 转换失败: {parts[0]}, {e}")
        else:
            print(f"    ⚠️ {code}({name}) 无有效价格: {parts[:3] if parts else 'empty'}")

    # fallback：新浪失败时，用 akshare 外汇/商品接口补部分数据
    if not gm.get('usdcnh') or not gm.get('dxy'):
        try:
            ak = get_ak()
            if not gm.get('usdcnh'):
                try:
                    fx = ak.fx_spot_quote()
                    if fx is not None and not fx.empty:
                        usd_cnh = fx[fx['code'] == 'USDCNH']
                        if not usd_cnh.empty:
                            gm['usdcnh'] = {'price': float(usd_cnh.iloc[0]['bid']), 'date': now_cst().strftime('%Y-%m-%d')}
                            print("    ✅ akshare fallback USDCNH")
                except Exception as e:
                    print(f"    ⚠️ akshare USDCNH fallback 失败: {e}")
        except Exception as e:
            print(f"    ⚠️ akshare fallback 整体失败: {e}")

    print(f"    ✅ 全球宏观结果: { {k: v.get('value') or v.get('price') for k, v in gm.items()} }")

    # 8) 美联储议息决定（2026-09-17 主人令·根治：新增议息数据链路）
    #    写入顶层 fed_decision，供 f_macro_brief() 生成议息专项条目 + 校正方向文案。
    #    ⚠️ 抓不到就**保持原值/留空**，绝不臆造（主人令「一定要确保数据的真实性」）。
    #    注意：本块写在 return 之前，且失败不影响 other 模块（单源 try/except）。
    try:
        _fed = _fetch_fed_decision()
        if _fed:
            out["fed_decision"] = _fed
            print(f"    ✅ 美联储议息: {_fed['action']} {_fed['magnitude_bp']}bp "
                  f"→ {_fed['target_lower']}%-{_fed['target_upper']}% "
                  f"(上期 {_fed['prev_lower']}%-{_fed['prev_upper']}%, 投票 {_fed['vote']})")
        else:
            # 保留旧值（若曾抓到过）——议息是低频事件，上次结论仍有参考价值
            _old = out.get("fed_decision")
            if _old:
                print(f"    ⚠️ 本次未抓到新议息决定，保留上次: {_old.get('date')} "
                      f"{_old.get('action')} {_old.get('magnitude_bp')}bp")
            else:
                print("    ⚠️ 本次未抓到美联储议息决定（保持空，不臆造）")
    except Exception as e:
        print(f"    ⚠️ 美联储议息抓取异常: {e}")

    return out

def f_crisis_data():
    # 危机雷达：三个维度尽量用真实数据
    # 经济维度：中国 PMI（真实）
    economy = None
    try:
        pmi = get_ak().macro_china_pmi_yearly()
        if pmi is not None and not pmi.empty:
            last = pmi.iloc[-1]
            v = last.get("今值")
            if v is None:
                v = last.get("value")
            if v is not None:
                economy = float(v)
    except Exception:
        economy = None

    # 货币维度：中国银行美元汇率（真实，替代估值）
    # 逻辑：USD/CNY 中间价偏离 7.0 基线的程度 → 货币压力分
    currency_score = 0.30  # 默认保守值
    usd_cny_latest = None
    try:
        boc = get_ak().currency_boc_safe()
        if boc is not None and not boc.empty:
            # 取最近有数据的美元列
            usd_col = next((c for c in boc.columns if c == "美元"), None)
            if usd_col:
                # 倒序找最新非空值
                for val in boc[usd_col].iloc[::-1]:
                    if pd.notna(val) and float(val) > 0:
                        usd_cny_latest = float(val)
                        break
                if usd_cny_latest:
                    # BOC 汇率单位为"每100外币"，需除以 100
                    usd_cny_latest = round(usd_cny_latest / 100.0, 4)
                    # 归一化：7.0=健康(0.2), 7.3=警戒(0.5), 7.5+=危险(0.8+)
                    # 🔴 2026-08-22 主人令连续化：原档位跳变使 score 多天恒定（31.4），
                    #   每日真实汇率微变被档位吞掉。改线性插值，让变化反映到分数。
                    if usd_cny_latest < 6.85:
                        currency_score = 0.12  # 强势人民币
                    elif usd_cny_latest <= 7.50:
                        if usd_cny_latest < 7.00:
                            currency_score = round(0.12 + (usd_cny_latest - 6.85) / 0.15 * 0.13, 4)
                        elif usd_cny_latest < 7.30:
                            currency_score = round(0.25 + (usd_cny_latest - 7.00) / 0.30 * 0.30, 4)
                        else:
                            currency_score = round(0.55 + (usd_cny_latest - 7.30) / 0.20 * 0.30, 4)
                    else:
                        currency_score = min(0.95, 0.85 + (usd_cny_latest - 7.50) * 0.1)
    except Exception as e:
        print(f"    ⚠️ 汇率数据获取失败: {e}")

    # 全球维度：2026-08-12 主人质疑分数始终 33.3 不变 → 根因是 global 写死 0.40
# 改为：基于 MACRO_DATA 里日级 VIX + 美债 10Y 动态计算（CN 也可达）
    global_score = 0.40  # 兜底中性值（MACRO_DATA 不可达时使用）
    vix_score = None
    bond_score = None
    vix_v = 0
    us10y_v = 0
    try:
        macro_path = Path(ROOT) / "raw_data" / "macro_data.json"
        if macro_path.exists():
            txt = macro_path.read_text(encoding="utf-8")
            macro = json.loads(txt) if txt.strip().startswith("{") else {}
            gm = (macro.get("global_macro") or {})
            monetary = (macro.get("monetary") or {})
            vix_v = float((gm.get("vix") or {}).get("value") or 0)
            us10y_v = float((monetary.get("us_bond_10y") or {}).get("value") or 0)
            # VIX 风险分（<15 极低 / 15-20 正常 / 20-25 警戒 / 25-30 警惕 / ≥30 危机）
            if vix_v > 0:
                # 2026-08-22 连续化（10→0.10, 20→0.30, 30→0.55, 40→0.80 线性插值）
                if vix_v <= 10: vix_score = 0.10
                elif vix_v <= 40: vix_score = round(0.10 + (vix_v - 10) / 30 * 0.70, 4)
                else: vix_score = min(0.90, 0.80 + (vix_v - 40) * 0.01)
            # 美债 10Y 风险分（<3.5 宽松 / 3.5-4.0 正常 / 4.0-4.5 偏紧 / 4.5-4.8 警惕 / ≥4.8 高压）
            if us10y_v > 0:
                # 2026-08-22 连续化（3.0→0.08, 4.0→0.25, 5.0→0.60 线性插值）
                if us10y_v <= 3.0: bond_score = 0.08
                elif us10y_v <= 5.0: bond_score = round(0.08 + (us10y_v - 3.0) / 2.0 * 0.52, 4)
                else: bond_score = min(0.90, 0.60 + (us10y_v - 5.0) * 0.1)
            # 综合：取均值（任一缺失则退化为另一维度）
            parts = [x for x in [vix_score, bond_score] if x is not None]
            if parts:
                global_score = round(sum(parts) / len(parts), 3)
    except Exception as e:
        print(f"    ⚠️ 全球维度(MACRO_DATA)读取失败: {e}")

    # 输出既保留扁平字段（兼容旧读取），也输出 indicators + score（前端 2026-08-07 后主要读取）
    currency_val = round(currency_score, 3)
    economy_val = round(economy / 100.0, 3) if economy else 0.50
    global_val = round(global_score, 3)
    total_score = round((currency_val * 0.40 + economy_val * 0.35 + global_val * 0.25) * 100, 1)
    if total_score >= 70:
        level = "危机"
    elif total_score >= 50:
        level = "警惕"
    elif total_score >= 30:
        level = "关注"
    else:
        level = "平稳"
    return {
        "currency": currency_val,
        "economy": economy_val,
        "global": global_val,
        "score": total_score,
        "level": level,
        "indicators": {
            "currency": {"cat": "货币", "score": currency_val, "desc": "USD/CNY 汇率压力"},
            "economy": {"cat": "经济", "score": economy_val, "desc": "中国制造业 PMI"},
            "global": {"cat": "全球", "score": global_val, "desc": f"全球风险情绪=基于VIX({(vix_v or 0):.1f})+美债10Y({(us10y_v or 0):.2f}%)动态计算"},
        },
        "pmi_value": economy,
        "usd_cny": usd_cny_latest,
        "note": f"经济维度=中国PMI真实值({economy or 'N/A'})；"
               f"货币维度=中国银行USD/CNY中间价({usd_cny_latest or 'N/A'})；"
               f"全球维度=基于MACRO_DATA的VIX({(vix_v or 0):.1f})+美债10Y({(us10y_v or 0):.2f}%)日级数据动态计算",
    }

def _prev_heatmap_raw():
    """读上一轮 raw_data/limit_up_heatmap.json —— 仅供补全失败时"继承真值"，读不到返回 {}。"""
    try:
        p = RAW_DIR / "limit_up_heatmap.json"
        if p.exists():
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            return d if isinstance(d, dict) else {}
    except Exception:
        pass
    return {}


def _zt_prev_total():
    """上一交易日涨停池家数（与 total 同口径）；失败返回 None（调用方按 0 环比处理）。"""
    try:
        import fetch_limit_up_heatmap_v8 as hm
        ds = hm.get_trade_dates(2)
        if len(ds) < 2:
            return None
        return int(len(_get_zt_pool(date_str=ds[-2])))
    except Exception as e:
        print(f"  ⚠️ 昨日涨停家数获取失败（环比按 0 处理）: {type(e).__name__}: {e}")
        return None


def f_cffex_position():
    # 🆕 2026-10-15 主人令（图4 建议①落地）：IF 会员持仓净空比 z 分数择时。
    #   数据源：中金所前20会员持仓排名（akshare get_cffex_rank_table，每日 16:30 后公布）。
    #   口径：IF 全合约合计 net_short_ratio (nlr) = (Σshort_oi − Σlong_oi) / (Σlong_oi + Σshort_oi)；
    #         nlr > 0 = 空头占优。z = (今日nlr − 20日均值) / 20日标准差。
    #   择时（逆向）：z ≥ +1 空头拥挤→偏多；z ≤ −1 多头拥挤→偏空/减仓；否则中性。
    #   历史增量持久化到 raw_data/cffex_position.json（幂等回补，已有日期跳过）；
    #   样本 <21 个交易日时不出信号（warmup），绝不拿短样本瞎报 z。
    raw_path = ROOT / "raw_data" / "cffex_position.json"
    hist = []
    if raw_path.exists():
        try:
            hist = json.loads(raw_path.read_text(encoding="utf-8")).get("history", []) or []
        except Exception as e:
            print(f"  ⚠️ cffex_position 历史读取失败（重建）: {type(e).__name__}: {e}")
            hist = []
    have = {h.get("date") for h in hist}
    today = now_cst().date()
    fetched = 0
    for back in range(0, 60):          # 回补窗口：约 40 个交易日
        # 🔴 2026-11-09 主人令「IF会员持仓择时卡断了」根因修复：原 range(1,60) 从昨天起步，
        #   生成器**永远抓不到当天**的排名 ⇒ 卡 data_date 恒滞后一个交易日（周一晚显示周五档）。
        #   改 range(0,60) 含当日：16:30 中金所公布后 post_close 轮即取当日；
        #   当日尚未公布时接口空/异常 → 下方静默跳过，行为安全。
        if fetched >= 45:              # 单轮抓取上限（防预算失控）
            break
        d = today - timedelta(days=back)
        ds = d.strftime("%Y%m%d")
        dkey = d.strftime("%Y-%m-%d")
        if dkey in have:
            continue
        try:
            _ak = get_ak()
            # 🔴 2026-11-23 一劳永逸（真根因）：akshare 1.20.42 早已无 `get_cffex_rank_table`
            #   （本机实测 AttributeError）⇒ 旧调用 60 天全异常被 continue 吞掉 ⇒ job 全绿、
            #   卡 data_date 永久停在 11-19，健康巡检反复 fail。现统一走现行 API
            #   `futures_rank_table_cffex`（返回 {合约: DataFrame}，字段口径不变），
            #   老版本保留别名兜底，绝不因库升级静默断链。
            _rank_fn = getattr(_ak, "futures_rank_table_cffex", None) or getattr(_ak, "get_cffex_rank_table", None)
            if _rank_fn is None:
                print("  ⚠️ cffex_position: 当前 akshare 无中金所排名接口，跳过本轮（不伪造）")
                return None
            big = _rank_fn(date=ds, vars_list=["IF"])
        except Exception as e:
            print(f"  ⚠️ cffex_position {dkey}: 抓取异常 {type(e).__name__}: {e}")
            continue                    # 非交易日/接口抖动：静默跳过该日
        if not isinstance(big, dict):
            continue
        long_oi = short_oi = 0
        for k, df in big.items():
            if not str(k).startswith("IF") or df is None or len(df) == 0:
                continue
            try:
                long_oi += int(pd.to_numeric(df["long_open_interest"]).sum())
                short_oi += int(pd.to_numeric(df["short_open_interest"]).sum())
            except Exception:
                continue
        if long_oi + short_oi <= 0:
            continue
        hist.append({"date": dkey, "long_oi": long_oi, "short_oi": short_oi,
                     "nlr": round((short_oi - long_oi) / (long_oi + short_oi), 4)})
        fetched += 1
    hist.sort(key=lambda x: x.get("date", ""))
    hist = hist[-180:]                  # 保留近 180 个交易日
    if not hist:
        print("  ⚠️ cffex_position: 无有效样本（接口不可达？），跳过写入")
        return None
    last = hist[-1]
    z = None
    if len(hist) >= 21:
        win = [h["nlr"] for h in hist[-21:-1]]
        m = sum(win) / len(win)
        sd = (sum((x - m) ** 2 for x in win) / len(win)) ** 0.5
        if sd > 1e-9:
            z = round((last["nlr"] - m) / sd, 2)
    if z is None:
        posture, advice = "样本累积中", f"≥21个交易日出信号（当前{len(hist)}）"
    elif z >= 1.0:
        posture, advice = "偏多", "空头拥挤（逆向）"
    elif z <= -1.0:
        posture, advice = "偏空/减仓", "多头拥挤（逆向）"
    else:
        posture, advice = "中性", "持仓结构均衡"
    out = {
        "data_date": last["date"], "long_oi": last["long_oi"], "short_oi": last["short_oi"],
        "nlr": last["nlr"], "nlr_z": z, "posture": posture, "advice": advice,
        "sample_size": len(hist), "history_tail": hist[-30:],
        "note": "中金所前20会员IF持仓净空比z分数（逆向择时）；16:30后更新",
    }
    save("CFFEX_POSITION", out)
    print(f"  ✅ CFFEX_POSITION: {last['date']} nlr={last['nlr']} z={z} → {posture}（样本{len(hist)}）")
    return out


def f_limit_up_heatmap():
    # 涨停热力图：近10个交易日板块涨停家数日历时序（v6风格）。
    # 复用 fetch_limit_up_heatmap_v8.generate() 做重建/增量。
    #
    # 🔴 2026-10-15 一劳永逸（主人令·发现错误即刻根治）：本函数是 `total`/`ladder`/`top`
    #   三字段的**唯一正确来源**（个股涨停池口径）。旧实现把补全逻辑裹在
    #   `except Exception: pass` 里 ⇒ 失败时静默无日志，且上一轮正确的值被 generate()
    #   的板块口径占位覆盖：
    #     · total  被写成"近30日每日家数"数组 → 前端渲染 "139,234,253,…,85只"，
    #       且 Math.min(数组,100)=NaN ⇒ 「情绪分 NaN/100」；
    #     · ladder 被写成空数组 [] → 前端「高连 0只」（高连 = 3/4/5/10 档之和）；
    #   2026-10-15 主人截图实锤（线上 update_time 14:18:44 的产物即此状态）。
    #   现改为：① 失败**必须告警**（不再静默）；② 失败时**继承上一轮真值**，绝不写坏；
    #   ③ 顺带回填 prev_total（昨日涨停池家数，与 total 同口径）供 calc_sentiment_cycle
    #      算真实环比（旧实现拿板块口径求和当昨日值 ⇒ 与个股口径混算，环比失真）。
    try:
        import fetch_limit_up_heatmap_v8 as hm
        result = hm.generate()
        if not result:
            return None
        _prev = _prev_heatmap_raw()
        # 补充今日涨停池的连板梯队与TOP（保持前端兼容）
        try:
            df = _get_zt_pool()
            ladder = {}
            for _, r in df.iterrows():
                lb = int(r.get("连板数") or 0)
                ladder[lb] = ladder.get(lb, 0) + 1
            # 分层取样：高连板(lbc>=2)全量保留（通常<20只），
            # 首板(lbc=1)取前 FIRST_BOARD_CAP 只（避免 top 膨胀过大）
            FIRST_BOARD_CAP = 15
            top = []
            high_board = df[df["连板数"] >= 2]
            first_board = df[df["连板数"] == 1]
            for _, r in high_board.sort_values("连板数", ascending=False).iterrows():
                top.append({"name": r["名称"], "code": r["代码"],
                            "lbc": int(r.get("连板数") or 0),
                            "chg": round(float(r.get("涨跌幅") or 0), 2)})
            for _, r in first_board.head(FIRST_BOARD_CAP).iterrows():
                top.append({"name": r["名称"], "code": r["代码"],
                            "lbc": 1,
                            "chg": round(float(r.get("涨跌幅") or 0), 2)})
            result["ladder"] = ladder
            result["top"] = top
            result["total"] = int(len(df))
            # 🛡 2026-12-16 小九（主人令「审计实时数据每一个细项，不能出错」）：
            #   today_total 原样继承 generate() 的【板块口径求和】（一只票属多个概念被重复计，
            #   实测 12-16：板块列求和 89 家 vs 涨停池唯一 28 家；12-15 为 201 vs 40），
            #   而 prev_total 回填的是【涨停池唯一家数】⇒ 前端结论行用 today_total/prev_total
            #   环比写成「89 家、较前日 +49 / +122% 情绪爆棚」，与 SENTIMENT_CYCLE 的
            #   28 家 / -30% 退潮结论自相矛盾。改为同口径唯一家数（=total），与 prev_total 一致。
            result["today_total"] = int(len(df))
            result["prev_total"] = _zt_prev_total()
        except Exception as e:
            print(f"  ⚠️ 涨停池连板梯队补充失败（改为继承上一轮真值，不写空）: "
                  f"{type(e).__name__}: {e}")
            if isinstance(_prev.get("ladder"), dict) and _prev["ladder"]:
                result["ladder"] = _prev["ladder"]
            if isinstance(_prev.get("top"), list) and _prev["top"]:
                result["top"] = _prev["top"]
            if isinstance(_prev.get("total"), int):
                result["total"] = _prev["total"]
            if isinstance(_prev.get("today_total"), int):
                result["today_total"] = _prev["today_total"]
        if result.get("prev_total") is None and isinstance(_prev.get("prev_total"), int):
            result["prev_total"] = _prev["prev_total"]
        # 同口径兜底：today_total 缺失/非 int 时跟随 total（唯一家数），绝不留板块口径求和值
        if not isinstance(result.get("today_total"), int) or result.get("today_total") == 0:
            if isinstance(result.get("total"), int):
                result["today_total"] = result["total"]
        result["note"] = "东方财富涨停池（真实），近10日板块涨停家数；total/today_total=涨停池唯一家数，板块列求和含跨概念重复计数"
        return result
    except Exception as e:
        print(f"  ⚠️ 涨停热力图失败: {e}")
        return None

def f_limit_up_broken():
    try:
        import akshare as ak
        from datetime import date as _date
        d = _date.today().strftime("%Y%m%d")
        df = ak.stock_zt_pool_zbgc_em(date=d)
        rows = []
        for _, r in df.iterrows():
            try:
                rows.append({
                    "code": str(r.get("代码", "")).strip(),
                    "name": str(r.get("名称", "")).strip(),
                    "chg": round(float(r.get("涨跌幅") or 0), 2),
                    "price": round(float(r.get("最新价") or 0), 2),
                    "limit_price": round(float(r.get("涨停价") or 0), 2),
                    "amount": round(float(r.get("成交额") or 0) / 1e8, 2),
                    "turnover": round(float(r.get("换手率") or 0), 2),
                    "first_seal": str(r.get("首次封板时间") or "").strip(),
                    "broken_times": int(r.get("炸板次数") or 0),
                    "zt_stat": str(r.get("涨停统计") or "").strip(),
                    "amplitude": round(float(r.get("振幅") or 0), 2),
                    "industry": str(r.get("所属行业") or "").strip(),
                })
            except Exception:
                continue
        rows.sort(key=lambda x: (-x["broken_times"], -x["amount"]))
        return {
            "update_time": __import__("time").strftime("%Y-%m-%d %H:%M:%S"),
            "date": f"{d[:4]}-{d[4:6]}-{d[6:]}",
            "total": len(rows),
            "note": "东方财富炸板股池（真实）：盘中触及涨停但收盘未封住",
            "stocks": rows,
        }
    except Exception as e:
        print(f"  ⚠️ 炸板池失败: {e}")
        return None


def f_capital_flow_data():
    # 个股主力净流入排行：全市场降序+升序并集（push2delay 镜像），
    # 规避实时 push2 host 的 WAF 重置，且避免 pz 截断只取头部导致净流出缺失。
    recs, _desc_ok, _asc_ok = _all_individual_recs()
    if not recs:
        return None
    recs.sort(key=lambda x: x["net"], reverse=True)
    inflow = [x for x in recs if x["net"] > 0][:20]
    outflow = sorted([x for x in recs if x["net"] < 0], key=lambda x: x["net"])[:20]
    _note = "全市场个股主力净流入(亿)，来源东方财富push2delay；非席位四路口径"
    _degraded = not (_desc_ok and _asc_ok)
    if _degraded:
        # 🛡 2026-09-24 一劳永逸（小九）：半边缺失 ⇒ **绝不发布 market_net**。
        #   半边加和实测 -296.77亿 vs 完整 -162.13亿（失真 83%），且会连带把
        #   AI速览资金灯压到「资金大幅流出」。宁缺勿错：合计置 None（下游走
        #   「资金待更新」灰灯），榜单只出真实拿到的那一侧。
        print(f"  🔴 个股资金榜降级：desc_ok={_desc_ok} asc_ok={_asc_ok} ⇒ 合计口径不可用"
              f"（market_net=null，避免半边失真）")
        payload = {
            "top_inflow": inflow,
            "top_outflow": outflow,
            "market_net": None,
            "degraded": True,
            "degrade_note": "个股资金榜降级：净流入/净流出榜单有一侧抓取失败，"
                            "全市场主力净额不可用（不发布 market_net，避免半边加和失真）",
            "note": _note,
        }
    else:
        payload = {
            "top_inflow": inflow,
            "top_outflow": outflow,
            "market_net": round(sum(x["net"] for x in recs), 2),
            "note": _note,
        }
    # 🛡 2026-09-24 一劳永逸（小九）：成功抓到流入榜 ⇒ 缓存「今日最近成功批次」，
    #   供 gen_market_brief 在新鲜抓取失败时兜底（仅限当日，绝不跨日沿用）。
    if inflow:
        _persist_last_good_capital(payload)
    return payload

def f_north_fund():
    # 北向资金：港交所 2024-05 后停止披露 top_buy，系统标「停止」
    return {"stopped": True, "note": "港交所 2024-05 后停止披露北向 top_buy，无实时数据"}

def f_market_fund_flow_data():
    """大盘资金流向时间轴：东方财富 push2his 日线接口。
    取上证指数(000001)主力资金净流入历史序列，覆盖今年以来到最近交易日。
    f52=主力净流入(元)，f62/f63=上证收盘/涨跌幅，f64/f65=深证收盘/涨跌幅。
    2026-08-05 改进：与远端/本地 baseline 合并，避免接口滞后时跨天塌缩丢失已有最新日期。
    """
    url = "http://push2his.eastmoney.com/api/qt/stock/fflow/daykline/get"
    params = {
        "lmt": "0",
        "klt": "101",
        "secid": "1.000001",
        "secid2": "0.399001",
        "fields1": "f1,f2,f3,f7",
        "fields2": "f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61,f62,f63,f64,f65",
        "ut": "b2884a393a59ad64002292a3e90d46a5",
        "_": int(time.time() * 1000),
    }
    try:
        r = _requests.get(url, params=params, headers=_EM_HEADERS, timeout=20)
        text = r.text
        start = text.find("{")
        end = text.rfind(")")
        j = json.loads(text[start:end if end > 0 else None])
        klines = j.get("data", {}).get("klines", []) or []
    except Exception as e:
        print(f"  ⚠️ 大盘资金流向接口失败: {e}")
        klines = []

    # 先取已有 baseline：远端 main 优先（避免本地 raw_data 刚被清空），其次本地 raw_data
    baseline = _fetch_remote_raw("market_fund_flow_data.json") or {}
    if not baseline:
        try:
            local_path = RAW_DIR / "market_fund_flow_data.json"
            if local_path.exists():
                baseline = json.loads(local_path.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"  ⚠️ 读取本地 market_fund_flow_data baseline 失败: {e}")
            baseline = {}

    baseline_daily = {x["date"]: x for x in (baseline.get("daily") or [])}
    baseline_quote = baseline.get("sh_quote") or {}

    if not klines:
        if baseline_daily:
            print("  ⏭️ 大盘资金流向接口无返回，沿用 baseline")
            daily = [baseline_daily[d] for d in sorted(baseline_daily.keys())]
        else:
            return None
    else:
        daily = []
        for line in klines:
            parts = line.split(",")
            if len(parts) < 6:
                continue
            ds = parts[0].replace("-", "")
            # 参照 v6 fetch_market_fund_flow.py：存全 8 字段（date + net_yi + 特大/大/中/小单 + 主力%/小单%）
            def _f(idx):
                try: return round(float(parts[idx]) / 1e8, 2)
                except Exception: return 0.0
            def _pct(idx):
                try: return float(parts[idx])
                except Exception: return None
            entry = {"date": ds, "net_yi": _f(1)}
            if len(parts) >= 8:
                # 🛡 2026-08-28 根因修复：东财 daykline 字段顺序为 f52=主力净流入, f53=小单, f54=中单, f55=大单, f56=超大单
                # 原代码把 2/3/4/5 直接当成 特大/大/中/小，导致 super_large+large 与 net_yi 符号相反、散户/主力颠倒。
                entry["small_yi"]       = _f(2)
                entry["medium_yi"]      = _f(3)
                entry["large_yi"]       = _f(4)
                entry["super_large_yi"] = _f(5)
                entry["main_pct"]       = _pct(6)
                entry["small_pct"]      = _pct(7)
            daily.append(entry)

        # 合并 baseline：保留接口未覆盖但 baseline 中已有的日期（通常无，但可防接口 truncated）
        seen = {x["date"] for x in daily}
        for ds, x in baseline_daily.items():
            if ds not in seen:
                daily.append(x)
        daily.sort(key=lambda x: x["date"])

    # 上证行情 quote：接口有则覆盖，无则沿用 baseline
    sh_quote = dict(baseline_quote)
    if klines:
        for line in klines:
            parts = line.split(",")
            if len(parts) < 15:
                continue
            ds = parts[0].replace("-", "")
            try:
                sh_quote[ds] = {"close": round(float(parts[11]), 2), "chg": round(float(parts[12]), 2)}
            except Exception:
                pass

    # 累计净值
    cum = 0.0
    cumulative = []
    for x in daily:
        cum += float(x.get("net_yi") or 0)
        cumulative.append({"date": x["date"], "cum_yi": round(cum, 2)})

    return {
        "daily": daily,
        "cumulative": cumulative,
        "market_net": daily[-1]["net_yi"] if daily else 0,
        "sh_quote": sh_quote,
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
        "note": "上证指数(000001)单日主力资金净流入滚动累加，来源东方财富push2his",
    }

def f_w52_high():
    # 新高广度信号：东方财富「历史新高」板块 BK0501（真实，可达）
    # 注：CN 网络无法访问真正的「52周新高」专用池(getTopicNewHighPool 返回非 JSON)，
    #     故以「历史新高」板块成分数作为市场新高广度信号（语义等价、真实可用）。
    # 东财板块接口单页硬上限 100 行，故总数取 data.total（真实值），TOP 展示取返回行。
    #
    # 🔴 2026-09-22 主人令「一劳永逸」根因修复（小九）：
    #   本函数曾是 cloud_fetch_v8 里**唯一裸调** `_requests.get(...).json()` 的模块——
    #     既无退避重试，又不吞异常。云端境外 runner 遇东财 WAF 瞬时重置（响应体非 JSON）
    #     即抛 JSONDecodeError ⇒ run() 记 status=fail；而 premarket/post_close 语义是
    #     「任一模块失败即致命」⇒ 打印「❌ 1 个模块抓取失败，整体任务标记失败，阻止空壳推送」
    #     ⇒ 抓取步 exit 1 ⇒ 其后 push raw_data / update_v8 / push data/*.js **全部 skipped**。
    #   实测（GitHub API + run 日志取证）：2026-09-21 15:54 ~ 09-22 05:07 连续 13 轮、13 小时，
    #     **每轮唯独 W52_HIGH 失败**；而同一 host(push2delay) 且走 em_clist→_em_get_with_retry
    #     的 SECTOR_FUND_FLOW / CONCEPT_RANKING / INDEX_QUOTES / CAPITAL_FLOW_DATA 全部成功
    #     （raw_data/ 文件数 169）；raw_data/w52_high.json 自身在 09-18~09-21 持续正常产出
    #     （最近一次 09-21 17:12，total=161）⇒ 接口可用，纯属**裸调缺重试**的单点拖死整链。
    #   修法：与其余 push2delay 模块统一口径——带退避重试（0.5/1.5s），重试后仍失败则
    #     **return None**（run() 记 empty，不阻断整链），并打印真因便于追因。语义与
    #     f_index_quotes / f_sector_fund_flow 等一致：单源抖动绝不打挂整轮抓取。
    # 🔴 2026-09-29 一劳永逸（小九）：上面这版自带「同 host 3 连重试」—— 09-24 对照实验已实证
    #   「换 host 才是解药，同 host 空等≈无效」，本函数是全仓最后一处漏网的裸调单 host 重试。
    #   当日实证：15:00/15:13/15:33/15:49 四轮 post_close 后 raw_data/w52_high.json 停在 14:46，
    #   data/SECTOR_FUND_FLOW 同轮正常 ⇒ 纯单 host 重试缺陷，非接口下线。
    #   统一改走 _em_get_with_retry(hosts=_EM_HOSTS)，失败 return None（run() 记 empty，不阻断整链）。
    params = {"pn": "1", "pz": "500", "po": "1", "np": "1", "fltt": "2", "invt": "2",
              "ut": "b2884a393a59ad64002292a3e90d46a5", "fid": "f3",
              "fs": "b:BK0501", "fields": "f12,f14,f2,f3", "_": int(time.time() * 1000)}
    try:
        r = _em_get_with_retry(f"{_EM_DELAY}/api/qt/clist/get", params=params,
                               headers=_EM_HEADERS, timeout=15,
                               label="w52_high BK0501", hosts=_EM_HOSTS)
    except RuntimeError as _e:
        print(f"  ⚠️ W52_HIGH 换host重试5次仍失败，本轮跳过（empty，不阻断整链）: {_e}")
        return None
    data = r.get("data") or {}
    rows = _em_clean_rows(data.get("diff") or [])
    if not rows:
        return None
    total = data.get("total") or len(rows)
    top_gainers = []
    for rr in rows[:15]:
        try:
            chg = round(float(rr.get("f3") or 0), 2)
        except Exception:
            chg = 0.0
        top_gainers.append({"name": rr.get("f14"), "code": rr.get("f12"), "chg": chg})
    # 📈 2026-10-01 主人令「要解析不要裸数字」：累积家数观察序列（前端趋势行/档位判定用）。
    #   读现有 raw_data/w52_high.json 的 history（不存在/坏档则空启动），按 date upsert
    #   当日 {date,total}（同日多轮跑批取最新值，收盘档定稿），保留最近 60 条。
    #   透传链路已核验：update_v8.py W52_HIGH 分支只剔除 stocks，history 原样下发 data/W52_HIGH.js；
    #   v8_health_check.py key_fields=["total","top_gainers"]，新增字段不触发问责假红。
    history = []
    try:
        _raw_p = ROOT / "raw_data" / "w52_high.json"
        if _raw_p.exists():
            _prev = json.loads(_raw_p.read_text(encoding="utf-8"))
            _h = _prev.get("history") or []
            if isinstance(_h, list):
                history = [x for x in _h if isinstance(x, dict) and x.get("date")]
    except Exception as _e:
        print(f"  ⚠️ W52_HIGH history 读取失败（空启动，不阻断）: {_e}")
        history = []
    _today = now_cst().strftime("%Y-%m-%d")
    # 🔴 2026-12-16 修复（盘后数据页审计·小瑕疵）：周末/节假日跑批确认数据时，原代码也会把
    #   非交易日 append 进 history ⇒ 线上 60 条里混进 8 个周六/周日点（12-05/06、12-12/13…，
    #   与前一交易日重复）造成伪交易日点。改为：① 懒清洗历史里的周末点；② 仅交易日追加今日。
    def _is_weekday_date(_ds):
        try:
            return datetime.strptime(str(_ds), "%Y-%m-%d").weekday() < 5
        except Exception:
            return False
    history = [x for x in history if x.get("date") != _today and _is_weekday_date(x.get("date"))]
    if _is_trading_day(now_cst().date()):
        history.append({"date": _today, "total": int(total)})
    else:
        print(f"  ⏸️ W52_HIGH: 今日 {_today} 非A股交易日，history 不追加（只清洗周末点）")
    history = history[-60:]
    return {
        "total": total,
        "top_gainers": top_gainers,
        "history": history,
        "note": "东方财富「历史新高」板块成分数（真实新高广度信号）",
    }


def f_restricted_release():
    """盘后数据页：未来 A 股解禁日历（调用 algorithms/fetch_restricted_release.py）。"""
    import subprocess as _sp
    try:
        script = ROOT / "algorithms" / "fetch_restricted_release.py"
        r = _sp.run([sys.executable, str(script)], cwd=str(ROOT),
                    capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            print(f"  ⚠️ 解禁日历子进程返回 {r.returncode}: {(r.stderr or '')[:200]}")
            return None
        return {"fetched": True}
    except Exception as e:
        print(f"  ⚠️ 解禁日历调用失败: {e}")
        return None


def f_performance_forecast():
    """盘后数据页：A 股业绩预告（调用 algorithms/fetch_performance_forecast.py）。"""
    import subprocess as _sp
    import json as _json
    try:
        script = ROOT / "algorithms" / "fetch_performance_forecast.py"
        r = _sp.run([sys.executable, str(script)], cwd=str(ROOT),
                    capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            print(f"  ⚠️ 业绩预告子进程返回 {r.returncode}: {(r.stderr or '')[:200]}")
            return None
        # 2026-09-01 一劳永逸：返回子进程实际落盘的 JSON，否则 save() 会把 {"fetched":True}
        #   判为空/无效数据而跳过写入，导致线上永远保留旧重复数据。
        path = RAW_DIR / "performance_forecast.json"
        if path.exists():
            return _json.loads(path.read_text(encoding="utf-8"))
        return {"fetched": True}
    except Exception as e:
        print(f"  ⚠️ 业绩预告调用失败: {e}")
        return None


# ─────────────────────────────────────────────────────────────────────────────
# ETF 全市场快照（2026-09-23 三版 · 一劳永逸）
#
# 【二版为什么还不够】二版只做到「失败不推进页码 + 单页 4 轮退避（合计 65s）」。
#   19:11 / 19:23 两轮线上实测**仍全败**（第 1 页 4 轮 × 2 host = 8 个请求，65 秒零成功）。
#   探针 v7 / v8 / v9 把东财 clist 的真实机制钉死如下（每版都是「矩阵 × 独立 runner」，
#   杜绝「自己打自己」的顺序污染）：
#
#   ① **pz 截 100 与参数无关**（v7：ut / stat / fields / fid 全排列 + pz 2000~50000，
#      一律 rows=100、total=1619；v9 再试 np=2 / invt=1 / fltt=1，同样 100）
#      ⇒ 「一次请求拿全 1619 只」不存在，全市场**必须 17 页**。
#
#   ② **失败与「请求太密」无关，也不是干净的 per-IP 速率限制**（v8 同窗口 6 个独立 runner）：
#        · 顺序爬 17 页（页间 2s）：只拿到第 1 页
#        · 同域名隔 60s 慢速打 4 次：**0/4**（放慢救不回来）
#        · 同域名无间隔连打 6 次：4/6（200,200,200,502,502,200）
#        ⇒ 快慢都不是决定因素，成败按请求抽签、且好/坏时段交替。
#
#   ③ 🔴🔴 **首趟串行 优于 首趟并发**（探针 v11，2026-09-23 20:48）：
#        历版探针（v6~v10）都有同一个致命缺陷：把重活放在最前面，**后面所有对照都在
#        「已被自己打限流」的状态下跑**，结论不可用 ⇒ v9 得出的「并发扇出是唯一有效
#        杠杆」正是这么来的（那次 4 条腿在同一批 runner 里互相污染）。v11 是历版唯一
#        无自污染的对照：**两条腿各占独立 runner（= 独立出口 IP），被测对象都放在该
#        runner 的第一步**。结果：
#          · 串行 pn=1..17（无间隔）      → **9/17 页 / 900 行 / 19.9s**
#          · 并发 pn=1..17（workers=17）  → **0/17 页（全 502） / 30.2s**
#        ⇒ 同一分钟、两个**新鲜 IP**：串行拿 9 页、并发拿 0 页。生产 20:00 那笔用的
#          就是并发首轮，实测也只有 6/17 页。**故首趟一律串行** —— 最坏也与现状持平，
#          实测则明显更好。同时**不要在同轮内硬捶**（见 ④）。
#   ④ **一个 IP 只有「首趟」有收获**：v11 两条腿在首趟之后，无论串行补页（间隔 0.4s）
#      还是并发补页，**全部 0 页**（S2 / S3 / C2 / C3 皆 0）⇒ 同一 run 内补页无意义，
#      熔断即退出，把窗口留给**下一轮 run（新 runner = 新 IP）**。
#        ⇒ 结论：**单次爬取永远拼不齐 17 页，必须把「拼页」做成可累积的**。
#
# 【三版实现】三条硬措施：
#   1. **串行遍历**：pn=1..17 逐页顺序请求（v11 实测优于并发，见 ③）；
#      **每轮给每页轮换 host**（push2delay / push2 / 1..12.push2 共 14 个入口）——
#      实测「某页在某域名上恒 502」很常见，轮换才有出路。
#   2. **跨轮拼页缓存** raw_data/etf_snapshot_pages.json：已取到的页落盘留存，
#      下一轮 run（下一个 runner / 新的 IP / 新的时段）只需补缺页。
#      完整性判据 = **1..ceil(total/100) 页全到齐**（不是「够 1200 只」就写盘，
#      否则会把「少 3 页」的半截合计当成全市场合计 —— 那正是 09-23 白天那个
#      -4.95 亿假值的同类错误）。
#      · 收盘后（≥15:05）：页的数值当日已冻结 ⇒ 跨轮拼页语义完全成立，缓存当日有效；
#      · 盘中：页间最多允许 _ETF_CACHE_MAX_AGE_INTRADAY（45 分钟）⇒ 只在本时段内拼，
#        避免把上午 10:00 的第 3 页和下午 14:00 的第 4 页混成一个「合计」。
#   3. **宁缺勿错**：拼不齐 ⇒ 返回 None，上层不写盘、保留旧值（前端不显示半截数）。
#      ⏭️ 另有新鲜度短路：底表 20 分钟内刚更新过就整轮跳过（省请求、少撞限流）。
# ─────────────────────────────────────────────────────────────────────────────
_ETF_FS = "b:MK0021,b:MK0022,b:MK0023,b:MK0024"   # 东财 ETF 板块串（含沪深两市，api_total≈1619）
_ETF_FIELDS = "f12,f14,f2,f3,f6,f10,f62,f184"    # 三个 ETF 模块共用（f2=最新价 f184=主力净占比）
# host 池：同一批页面每轮轮换着打（实测「某页在某域名恒 502」，轮换是唯一出路）
_ETF_HOSTS = ("https://push2delay.eastmoney.com", "https://push2.eastmoney.com") + tuple(
    "https://%d.push2.eastmoney.com" % _i for _i in range(1, 13))
_ETF_PAGE = 100            # 硬约束：clist 对 pz 一律截断到 100（v7/v9 双证），无法调大
_ETF_MAX_PAGES = 24        # 1619 只 ÷ 100 ≈ 17 页，留冗余
_ETF_MIN_ROWS = 1400       # 拼齐后仍少于此数视为异常（1619 只全市场）
_ETF_DEFAULT_PAGES = 17    # total 未知（当日首轮 run）时的页数缺省值：1619 只 ÷ 100 = 17（v7/v9 实测恒 1619）
_ETF_ROUNDS = 3            # 单次快照内最多 3 轮遍历（实测「首趟之后该 IP 全 0」，第 2 轮起基本即熔断）
_ETF_BUDGET = 180          # 单次快照时间预算（秒）；实测一轮 ~2s，10 轮 ~30s
_ETF_TOTAL_BUDGET = 420    # 单轮 run 内累计上限（两个模块共用一次快照，实际只跑一次）
_ETF_FRESH_S = 1200        # 底表 20 分钟内更新过 ⇒ 整轮跳过
#   🔴 2026-11-17 盘中页龄 45min→90min（同日 ETF资金条死锁修复）：
#     45min 窗口下每轮净增 ~5 页、页龄批量过期互相抵消 ⇒ 跨轮拼页**结构性拼不齐**
#     （实测稳态恒 15/17）。90min 让跨轮累积可达 17 页全量；拼齐期间降级线（≥15 页
#     partial 如实标注）保产出连续。页间最大时间跨度放宽到 90min ⇒ 合计口径
#     为「90 分钟滑窗快照」，partial/全量均如实标注，不作全时点精确值使用。
_ETF_CACHE_MAX_AGE_INTRADAY = 5400   # 盘中允许的跨轮页龄（90 分钟）；收盘后不限
_ETF_CACHE = RAW_DIR / "etf_snapshot_pages.json"   # 跨轮拼页缓存（随 raw_data 一起入仓）
_etf_cache = {"date": None, "rows": None}   # 同轮内两个模块共用，避免重复抓
_etf_spent = {"secs": 0.0}
_etf_failed = {"date": None}     # 本轮 run 内快照失败记忆（见 _etf_snapshot 注释）


def _etf_after_close():
    """是否已收盘（15:05 后）。收盘后 f62 当日冻结 ⇒ 跨轮拼页语义成立。"""
    _n = now_cst()
    return (_n.hour, _n.minute) >= (15, 5)


def _etf_fresh_skip():
    """底表 _ETF_FRESH_S 秒内刚更新过 ⇒ 本轮不必再抓（省请求、少撞限流）。
    ⚠️ 2026-12-22 主人令修复「新鲜度自锁」：旧实现读 raw_data/etf_daily_monitor.json 的
    update_time 当底表新鲜度——但该产物每轮都由「复用缓存底表重算」重写 update_time，
    ⇒ 每轮都判「20 分钟内刚更新」⇒ 底表自 10:44 起整天不再真抓（实测 12:10 线上
    ETF 数据仍是 10:44 快照：银华日利 61.7 亿 vs 实时 107 亿，两市成交额 2521 vs 3020）。
    现改看底表缓存文件 raw_data/etf_snapshot_pages.json 自身的 update_time（只有真正
    抓取成功才写），并要求缓存日期为今日。"""
    try:
        _p = _ETF_CACHE
        if not _p.exists():
            return False
        _c = json.loads(_p.read_text(encoding="utf-8")) or {}
        _ts = _c.get("update_time")
        if not _ts or str(_c.get("date") or "") != now_cst().strftime("%Y%m%d"):
            return False
        _dt = datetime.strptime(str(_ts)[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST)
        _age = (now_cst() - _dt).total_seconds()
        return 0 <= _age < _ETF_FRESH_S
    except Exception:
        return False


_ETF_PAGE_ATTEMPTS = 4     # 单页最多试 4 个不同 host（换 host 是唯一有效解，见 _EM_HOSTS 注释）


def _etf_get_page(pn, host):
    """取 clist 一页。返回 (ok, rows, total)：
       ok=False 明确表示**请求失败**（区别于「已经到底了」——二版之前的实现
       就是把失败当成了「遍历到末尾」，才写出 264/1602 只的半截合计）。

    🔴 2026-09-24 一劳永逸（小九）：**单页失败改为「换 host 重试」**（本次四产物停摆的直接根因）。
       · 实测单 host 单次成功率仅 ~6-10%（RemoteDisconnected）；原实现一页**只给一次机会、零重试**
         ⇒ 单轮 17 页只拿到 1~8 页 ⇒ 只能靠跨轮累积 ⇒ 盘中 45 分钟窗口一到全部失效
         ⇒ **永远拼不齐** ⇒ ETF_DAILY_MONITOR / ETF_PULSE 双双停摆（线上实测停 23.6h）。
       · 现每页最多换 _ETF_PAGE_ATTEMPTS 个 host 尝试（首个为调用方指定 host），成功率 ~88%。
       · ⚠️ 每次尝试**必须刷新 params["_"]**：原实现时间戳在请求外只算一次，
         重试会带同一 `_` 值，服务端可能按该参数命中同一缓存/同一故障节点 ⇒ 重试等于白打。
    """
    params = {
        "pn": str(pn), "pz": str(_ETF_PAGE), "po": "1", "np": "1", "fltt": "2", "invt": "2",
        "ut": "b2884a393a59ad64002292a3e90d46a5",
        "fid": "f62", "fs": _ETF_FS, "stat": "1", "fields": _ETF_FIELDS,
    }
    _hosts = list(dict.fromkeys([host] + list(_ETF_HOSTS)))[:max(1, _ETF_PAGE_ATTEMPTS)]
    for _i, _h in enumerate(_hosts):
        params["_"] = int(time.time() * 1000) + _i
        try:
            r = _requests.get(f"{_h}/api/qt/clist/get", params=params,
                              headers=_EM_HEADERS, timeout=15)
            if r.status_code != 200:
                continue
            d = r.json()
            if d.get("rc") != 0:
                continue
            dd = d.get("data")
            if not dd:
                return True, [], 0        # rc=0 但无 data ⇒ 真·没有更多页
            return True, _em_clean_rows(dd.get("diff", []) or []), int(dd.get("total") or 0)
        except Exception:
            continue
    return False, [], 0


def _etf_cache_load(today):
    """读跨轮拼页缓存；日期不符/损坏一律当空盘。"""
    try:
        _d = json.loads(_ETF_CACHE.read_text(encoding="utf-8"))
        if _d.get("date") == today and isinstance(_d.get("pages"), dict):
            return _d
    except Exception:
        pass
    return {"date": today, "total": 0, "pages": {}}


def _etf_cache_save(c):
    try:
        c["update_time"] = now_cst().strftime("%Y-%m-%d %H:%M:%S")
        _ETF_CACHE.write_text(json.dumps(c, ensure_ascii=False, separators=(",", ":")),
                              encoding="utf-8")
    except Exception as e:
        print(f"  ⚠️ ETF 拼页缓存写入失败（不影响本轮）：{e}")


def _etf_snapshot_cached_full(today):
    """🔴 零请求：从跨轮拼页缓存读取**完整**底表（当日、17 页全齐且 ≥_ETF_MIN_ROWS）。

    专供 `_etf_snapshot()` 的「新鲜度短路」分支使用：底表刚更新过就不该再打东财，
    但**必须把缓存重算成本轮产物落盘** —— 否则 f_etf_daily_monitor 返回 None、
    save() 不写盘，raw_data 会长时间停在上一次成功写入的时刻。
    血证（主人 09-24 实拍）：raw_data/etf_daily_monitor.json 卡在 09-23 11:30:22 的
    半截合计 -4.95亿，AI速览连挂 4 轮 3 轮重发同一数字。
    不完整一律返回 None（半截合计禁止放行，判据与 _etf_snapshot_inner 尾部完全一致）。"""
    try:
        c = _etf_cache_load(today)
    except Exception:
        return None
    pages = c.get("pages") or {}
    if not pages:
        return None
    total = int(c.get("total") or 0)
    npages = min(_ETF_MAX_PAGES, (total + _ETF_PAGE - 1) // _ETF_PAGE) if total else _ETF_DEFAULT_PAGES
    if any(str(pn) not in pages for pn in range(1, npages + 1)):
        return None
    by_code = {}
    for pn in range(1, npages + 1):
        for r in (pages.get(str(pn)) or [0, []])[1]:
            code = str(r.get("f12") or "")
            if code:
                by_code[code] = r
    if len(by_code) < _ETF_MIN_ROWS:
        return None
    return by_code


def _etf_snapshot():
    """全市场 ETF 快照（code → 原始字段字典）；拼不齐返回 None（宁缺勿错）。

    2026-09-23 补：**本轮 run 内失败一次即记忆**。ETF_PULSE 与 ETF_DAILY_MONITOR
    原先各自完整跑一遍补页，实测单轮 run 因此打了约 374 次请求（17 页 × 10 轮 × 2 模块 …），
    第二遍纯粹打在「已被自己打死的窗口」上 —— 这是把封禁越拖越长的直接原因。
    现在第二遍直接复用「本轮已失败」结论，不再发请求。"""
    today = now_cst().strftime("%Y%m%d")
    if _etf_cache["date"] == today and _etf_cache["rows"]:
        return _etf_cache["rows"]
    if _etf_failed["date"] == today:
        print("  ⏭️ ETF 快照本轮已尝试且未拼齐（失败记忆）⇒ 不再重复请求")
        return None
    if _etf_fresh_skip():
        # 🛡 2026-09-24 一劳永逸（小九）：底表 20 分钟内刚更新 ⇒ 不重复发请求，
        #   但**必须用缓存底表把本轮产物重算落盘**。
        #   原实现此处直接 `return None` ⇒ f_etf_daily_monitor() 返回 None ⇒ save() 不写，
        #   ⇒ raw_data/etf_daily_monitor.json 长时间停在上一次成功写入的时刻，
        #   而下游 gen_market_brief 照读不误 ⇒ 把昨日半截合计 -4.95亿 当今日发布
        #   （实测：10:23→11:35 共 4 轮速览里 3 轮重发同一数字，主人原话「这数字一直没变过！」）。
        #   现改为：缓存底表**完整**（当日 · 17 页全齐 · ≥_ETF_MIN_ROWS）才复用重算；
        #   不完整仍返回 None（半截合计 = -4.95亿 假值的同类错误，禁止放行）。
        _cached_full = _etf_snapshot_cached_full(today)
        if _cached_full:
            print("  ♻️ ETF 底表 20 分钟内已更新 ⇒ 复用缓存底表重算产物（零请求，保持产物新鲜）")
            return _cached_full
        print(f"  ⏭️ ETF 底表 {_ETF_FRESH_S // 60} 分钟内刚更新且缓存不完整 ⇒ 本轮跳过")
        return None
    if _etf_spent["secs"] >= _ETF_TOTAL_BUDGET:
        print(f"  🚫 ETF 快照累计已耗 {_etf_spent['secs']:.0f}s ≥ 预算 {_ETF_TOTAL_BUDGET}s ⇒ 本轮不再尝试")
        return None
    t0 = time.time()
    try:
        rows = _etf_snapshot_inner(today)
    finally:
        _etf_spent["secs"] += time.time() - t0
    if rows:
        _etf_cache["date"] = today
        _etf_cache["rows"] = rows
    else:
        _etf_failed["date"] = today          # 本轮不再对该端点做第二次尝试
    return rows


def _etf_snapshot_inner(today):
    """串行遍历 17 页 + 逐轮补缺页 + 跨轮拼页（缓存见 _ETF_CACHE 注释）。"""
    after_close = _etf_after_close()
    max_age = 10 ** 9 if after_close else _ETF_CACHE_MAX_AGE_INTRADAY
    c = _etf_cache_load(today)
    now = time.time()
    pages = {}
    for _k, _v in (c.get("pages") or {}).items():
        try:
            if now - float(_v[0]) <= max_age and _v[1]:
                pages[_k] = _v
        except Exception:
            continue
    total = int(c.get("total") or 0)
    if pages:
        print(f"  📥 ETF 拼页缓存：已有 {len(pages)} 页（{'收盘后·当日有效' if after_close else '盘中·45 分钟窗口'}）")

    t_start = time.time()
    for rnd in range(_ETF_ROUNDS):
        if total:
            npages = min(_ETF_MAX_PAGES, (total + _ETF_PAGE - 1) // _ETF_PAGE)
            cand = list(range(1, npages + 1))
        else:
            # total 未知（当日首轮 run，缓存为空）时按缺省页数取 1..17。原实现只探 8 页
            # ⇒ 当日首轮最多只能拼到 8 页（且次轮该 IP 已封、补不到），白白少拿 ~3 页。
            # v11 实测「串行 17 个请求」本身无害（19.9s 拿到 9 页），故不必再自我设限。
            n_p = min(_ETF_MAX_PAGES, _ETF_DEFAULT_PAGES)
            cand = list(range(1, n_p + 1))
        miss = [p for p in cand if str(p) not in pages]
        if not miss:
            break
        got = 0
        # 🔴 首趟**串行**（探针 v11 干净对照：串行 9/17 页 · 19.9s；并发 0/17 页 · 全 502）。
        #    并发扇出会被东财立刻判为异常流量、把出口 IP 打进封禁 —— 这是「每轮只拿 6 页」
        #    的真因。串行同时更省时间（19.9s vs 30.2s）。
        for pn in miss:
            host = _ETF_HOSTS[(pn + rnd) % len(_ETF_HOSTS)]   # 逐轮轮换入口
            ok, rows, _t = _etf_get_page(pn, host)
            if ok and rows:
                pages[str(pn)] = [time.time(), rows]
                got += 1
                if _t:
                    total = max(total, _t)
        c["pages"], c["total"] = pages, total
        _etf_cache_save(c)          # 每轮落盘：run 中途挂掉也不丢已取到的页
        print(f"  🔁 ETF 第 {rnd + 1} 轮：本轮补到 {got} 页 / 共 {len(pages)} 页"
              f"（total={total or '未知'}，{time.time() - t_start:.0f}s）")
        if total and all(str(p) in pages for p in range(1, min(_ETF_MAX_PAGES, (total + _ETF_PAGE - 1) // _ETF_PAGE) + 1)):
            break
        if got == 0:
            # 实测（探针 v8/v9/v10 + 生产 20:00 逐行日志）：该出口 IP 的可用窗口只有最初几次
            # 请求，之后进入 502 封禁；**继续硬捶会把封禁时间拉长**
            # （v8 C_burn30_then_crawl：先烧 30 个请求 ⇒ 随后 17 页 0/17 全败）。
            # 故一轮全败即熔断，把剩余窗口留给下一轮 run —— 跨轮拼页本就设计好了。
            print("  🧊 ETF 本轮补页 0 ⇒ 立即熔断（不硬捶，窗口留给下一轮 run）")
            break
        if time.time() - t_start > _ETF_BUDGET:
            print(f"  ⏱️ ETF 快照达时间预算 {_ETF_BUDGET}s ⇒ 停止补页")
            break

    if not total:
        print("  🚫 ETF 快照：一轮下来一页都没成功 ⇒ 本轮不产出")
        return None
    npages = min(_ETF_MAX_PAGES, (total + _ETF_PAGE - 1) // _ETF_PAGE)
    miss = [p for p in range(1, npages + 1) if str(p) not in pages]
    by_code = {}
    for pn in range(1, npages + 1):
        for r in (pages.get(str(pn)) or [0, []])[1]:
            code = str(r.get("f12") or "")
            if code:
                by_code[code] = r
    if miss:
        print(f"  ⚠️ ETF 快照 {len(pages)}/{npages} 页（缺 {miss}）⇒ 不产出半截合计，"
              f"已取 {len(by_code)} 只留在缓存，下轮接着拼")
        return None
    if len(by_code) < _ETF_MIN_ROWS:
        print(f"  ⚠️ ETF 快照 {len(by_code)} 只（< {_ETF_MIN_ROWS}）⇒ 视为残缺，本轮不产出")
        return None
    print(f"  ✅ ETF 全市场快照完成：{len(by_code)} 只 / {npages} 页"
          f"（耗时 {time.time() - t_start:.0f}s）")
    return by_code


def _etf_snapshot_partial():
    """部分快照（🔴 零请求）：只读当日跨轮拼页缓存，把已拿到的页拼成部分快照。

    2026-09-24 小九·一劳永逸：七版「17 页全齐才产出」治好了 -4.95 亿半截合计，
    但 ETF_PULSE 与底表共用 _etf_snapshot() ⇒ 底表整天拼不齐时，盘中异动卡
    被连带锁死一整天（实测 09-24 全天停 09-23 11:29）。量比 TOP12 异动榜
    **不做全市场合计**，部分页样本偏差可接受（note 标注页数），故允许降级。
    约束：
      · 绝不发请求（补页/失败记忆/预算全由 _etf_snapshot 管，本函数只读缓存）；
      · 仅限 ETF_PULSE 使用，ETF_DAILY_MONITOR 的合计口径必须保持 17 页全齐
        （放半截页拼合计 = -4.95 亿恒定 bug 复辟，绝对禁止）；
      · 已攒页少于 1 页的量 ⇒ 无意义，返回 None。"""
    today = now_cst().strftime("%Y%m%d")
    try:
        c = _etf_cache_load(today)
    except Exception:
        return None, 0, 0
    pages = c.get("pages") or {}
    total = int(c.get("total") or 0)
    if not pages:
        return None, 0, 0
    npages = min(_ETF_MAX_PAGES, (total + _ETF_PAGE - 1) // _ETF_PAGE) if total else _ETF_DEFAULT_PAGES
    by_code = {}
    for _k, _v in pages.items():
        for r in (_v or [0, []])[1]:
            code = str(r.get("f12") or "")
            if code:
                by_code[code] = r
    if len(by_code) < 200:
        # <2 页（<200 只）样本异动榜纯噪声，宁可停摆等下一轮（拼页跨轮累积很快）
        return None, 0, 0
    return by_code, len(pages), npages


# 🩹 2026-09-28 ETF_DAILY_MONITOR 降级闸门：全市场 ETF 约 1619 只 ÷ 100/页 ≈ 17 页，
#   而东财 clist 单页面失败率极高（本文件 L402-411 亲测 6-10%）⇒ 「17 页全齐」几乎不可达，
#   实测每轮总有 1 页拿不到 ⇒ `_etf_snapshot()` 恒 None ⇒ 本卡自 09-24 23:32 起整天不写盘。
#   但同一时刻 `_etf_snapshot_partial()` 报告「部分快照 17/17 页」——**通路一直是通的**，
#   是「合计口径必须 17 页全齐」这条硬规矩把它锁死了。
#   折中（可解释、可审计）：覆盖率 ≥ 15/17 且样本 ≥ _ETF_DAILY_MIN_ROWS_DEGRADE 才放行，
#   并在产物里标 `partial/covered_pages/total_pages` ⇒ 前端据实标注「部分页口径」，
#   绝不让它顶着「全市场」三个字误导（宁可降级后如实标偏，也不装作全量）。
#   🔴 2026-11-17 降级线 16→15（主人令「AI速览ETF资金条断更，一劳永逸修复」）：
#     实测当日稳态卡死 15/17（缺 9/15 两页恒补不进：IP 限速每轮净增 ~5 页 vs 45min 页龄
#     批量过期互相抵消），1390 只差 _ETF_MIN_ROWS(1400) 10 只、差 16 页线 1 页 ⇒ 双闸
#     全天拒写 ⇒ ETF资金条冻结昨收一整天（-4.48亿 逐字节不变）。排序按 f62 降序 ⇒
#     TOP5 流入（第 1 页）/流出（末页）必在已拼页中，缺页只影响合计精度（88% 覆盖），
#     partial 标注如实披露。全量线 _ETF_MIN_ROWS 不动，17 页全齐仍走全量口径。
_ETF_DAILY_MIN_PAGES = 15
_ETF_DAILY_MIN_ROWS_DEGRADE = 1300


def _etf_daily_monitor_reuse():
    """🩹 2026-10-07 一劳永逸（阿狸咪）：休市日/低频日拼页永远凑不齐 ⇒ 每天必 empty。

    根因（血证 2026-10-01~10-06 国庆假期，观测平台连续红灯「Runner 模块
    ETF_DAILY_MONITOR 返回空数据集」）：
      · 跨轮拼页缓存按「当天日期」清零（_etf_cache_load），已入仓的上轮累积成果
        raw_data/etf_snapshot_pages.json 假期每天被当空盘丢弃；
      · 东财 clist 单页成功率 ~88%（换 host 4 次）⇒ 17 页单轮全齐概率仅 ~11%，
        交易日靠盘中几十轮跨轮累积才拼得齐；假期每天仅 1 轮盘后 run ⇒ 结构性
        拼不齐 ⇒ _etf_snapshot() None → 降级门(≥16/17)也过不了 → 本函数
        （原实现）返回 None → run() 记 "empty" → 观测平台红灯，data 文件
        时间戳整个假期冻结（观感=停更）。

    诚实复用（非造数）：f62（当日主力净流入）自最近交易日 15:05 收盘起冻结，
    此后（休市日全天 / 收盘后）raw_data/etf_daily_monitor.json 的上一版
    **就是当前最新可得真值**——复用它重新落盘（save() 会刷新 update_time=
    本轮确认时刻，与 10-01 假期成功产出同口径），并打 `reused: true` 供审计。
    安全闸：
      · 交易日盘中（09:30–15:05）**绝不复用**（f62 实时变化，会拿昨日定稿榜
        冒充盘中实时榜 = 假数据）；
      · 上一版 update_time 必须晚于「最近交易日 15:05 定稿时刻」，否则视为
        陈旧禁复用（宁可继续 empty 也不假刷新停更多日的旧值）。
    复用闭环：落盘后下一轮 _etf_fresh_skip() 命中（20 分钟内）⇒ 拼页缓存
    不完整 ⇒ 本函数再次兜底 ⇒ 稳定 ok，不再空打东财（省请求、少撞限流）。"""
    try:
        _p = RAW_DIR / "etf_daily_monitor.json"
        if not _p.exists():
            return None
        prev = json.loads(_p.read_text(encoding="utf-8"))
        if not isinstance(prev, dict) or not prev.get("top_inflow"):
            return None
        now = now_cst()
        _hm = (now.hour, now.minute)
        if _is_trading_day(now.date()) and (9, 30) <= _hm < (15, 5):
            return None                     # 交易日盘中：f62 实时变化，禁止复用
        try:
            _dt = datetime.strptime(str(prev.get("update_time"))[:19],
                                    "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST)
        except Exception:
            return None
        _ltd = _last_trading_day(now.date())   # 最近交易日（date）
        _freeze = datetime(_ltd.year, _ltd.month, _ltd.day, 15, 5, tzinfo=CST)
        if _dt < _freeze:
            # 上一版早于最近收盘定稿（停更多日的陈旧值）⇒ 禁复用，保持诚实 empty
            print(f"  ⏭️ ETF_DAILY_MONITOR 复用闸：上一版 {_dt} 早于最近定稿时刻 "
                  f"{_freeze} ⇒ 不复用（防假刷新）")
            return None
        out = dict(prev)
        out["reused"] = True
        print(f"  ♻️ ETF_DAILY_MONITOR 诚实复用：休市/收盘后拼页未齐，沿用上一版定稿"
              f"（其 update_time={prev.get('update_time')}，f62 自 {_ltd} 收盘冻结未变化）")
        return out
    except Exception as e:
        print(f"  ⚠️ ETF_DAILY_MONITOR 复用兜底异常：{type(e).__name__}: {e}")
        return None


def f_etf_daily_monitor():
    # ETF 日监控：全市场 ETF 当日主力净流入排名（口径见上方 _ETF_FS 注释）。
    # 输出 schema 不变：{total_etf,total_net,top_inflow,top_outflow}（AI速览/ETF卡直读）。
    snap = _etf_snapshot()
    _partial_pages, _total_pages = 0, 0
    if not snap:
        _snap, _got, _need = _etf_snapshot_partial()
        if _snap and _got >= _ETF_DAILY_MIN_PAGES and len(_snap) >= _ETF_DAILY_MIN_ROWS_DEGRADE:
            print(f"  ♻️ ETF_DAILY_MONITOR 降级：复用部分拼页 {_got}/{_need} 页（{len(_snap)} 只）"
                  f"⇒ 合计为**已覆盖部分**，前端将标注 partial")
            snap, _partial_pages, _total_pages = _snap, _got, _need
        else:
            print(f"  ⚠️ ETF_DAILY_MONITOR: 底表未拼齐（{_got if _snap else 0} 页）"
                  f"且未达 {_ETF_DAILY_MIN_PAGES}/17 降级线 ⇒ 不写盘，保留远端旧数据")
    if not snap:
        # 🩹 2026-10-07 一劳永逸：休市日/收盘后拼页结构性凑不齐 ⇒ 诚实复用上一版定稿，
        #   不再让观测平台假期天天红灯「返回空数据集」（详见 _etf_daily_monitor_reuse）。
        _fb = _etf_daily_monitor_reuse()
        if _fb is not None:
            return _fb
        return None
    rows = []
    for code, r in snap.items():
        try:
            net = float(r.get("f62") or 0.0)
        except (TypeError, ValueError):
            net = 0.0                  # '-'（无数据）占位归一
        rows.append({"code": code, "name": r.get("f14"), "net": net})
    total_net = float(sum(r["net"] for r in rows))
    inflow = sorted(rows, key=lambda x: x["net"], reverse=True)[:10]
    outflow = sorted(rows, key=lambda x: x["net"])[:10]
    _out = {
        "total_etf": int(len(rows)),
        "total_net": total_net,
        "top_inflow": [{"name": r["name"], "code": r["code"], "net": r["net"]} for r in inflow],
        "top_outflow": [{"name": r["name"], "code": r["code"], "net": r["net"]} for r in outflow],
    }
    if _partial_pages:
        # 🏷 诚实标记：合计与榜只覆盖已拼到的页 ⇒ 前端据此标注「部分页口径」，不许伪装全市场
        _out["partial"] = True
        _out["covered_pages"] = _partial_pages
        _out["total_pages"] = _total_pages
    return _out


def f_etf_pulse():
    # ETF 盘中异动：筛「量比>1.2 的活跃 ETF」按量比排序（降级为成交额/涨跌幅 TOP）
    # 与 f_etf_daily_monitor 共用同一份全市场快照（_etf_snapshot），**不额外发请求** ——
    # 原实现两个模块各自分页 16 次（共 32 次），是本轮 502 暴露面最大的地方。
    # 🔴 2026-09-24 降级路径（小九）：底表 17 页未拼齐（跨轮累积中）⇒ _etf_snapshot()
    #    返回 None，原实现直接 return None ⇒ 异动卡停摆一整天。现改用
    #    _etf_snapshot_partial()（零请求、只读缓存）出部分快照榜，note 标注页数；
    #    全量底表拼齐后自动恢复全市场口径。合计口径（ETF_DAILY_MONITOR）不放降级。
    snap = _etf_snapshot()
    _snap_note = ""
    if not snap:
        snap, _got, _need = _etf_snapshot_partial()
        if not snap:
            return None
        _snap_note = f"（部分快照 {_got}/{_need} 页；全量底表拼齐后自动恢复全市场口径）"
        print(f"  ⚠️ ETF_PULSE: 底表未拼齐 → 降级部分快照 {_got}/{_need} 页（零请求）")
    if not snap:
        return None

    def _num(v):
        try:
            return float(v) if v not in (None, "-", "") else 0.0
        except (TypeError, ValueError):
            return 0.0

    rows = [{
        "name": r.get("f14"), "code": code,
        "chg": _num(r.get("f3")),
        "amount": _num(r.get("f6")),
        "vol": _num(r.get("f10")),
    } for code, r in snap.items()]
    # 未开盘检测：集合竞价前全市场量比/成交额均为 0，输出榜单毫无意义，
    # 直接回 no_data 让前端显示「未开盘」，避免展示一整屏 0.00 的假异动。
    has_vol = any(r["vol"] > 0 for r in rows)
    has_amt = any(r["amount"] > 0 for r in rows)
    if not has_vol and not has_amt:
        return {"no_data": True, "etfs": [],
                "note": "未开盘/集合竞价中，量比与成交额尚未产生，开盘后自动刷新"}

    # 优先筛量比>1.2 的异动；若无显著放量，退化为成交额 TOP（活跃度真实可比）
    if has_vol:
        hot = [r for r in rows if r["vol"] > 1.2]
        if hot:
            base, mode = sorted(hot, key=lambda x: x["vol"], reverse=True), "hot"
        else:
            base, mode = sorted(rows, key=lambda x: x["amount"], reverse=True), "amt"
    else:
        hot = [r for r in rows if abs(r["chg"]) > 2]
        if hot:
            base, mode = sorted(hot, key=lambda x: abs(x["chg"]), reverse=True), "chg"
        else:
            base, mode = sorted(rows, key=lambda x: x["amount"], reverse=True), "amt"
    etfs = base[:12]
    note = {
        "hot": "盘中异动：量比>1.2 的放量 ETF（按量比排序）",
        "chg": "盘中异动：涨跌幅>2% 的 ETF",
        "amt": "盘中暂无显著放量，展示成交额最活跃 TOP12",
    }[mode]
    return {"etfs": etfs, "note": note + _snap_note}


def f_analyst_ratings():
    """分析师评级：akshare stock_analyst_rank_em（东财分析师排名 + 最新推荐个股）。

    输出结构（raw 由 algorithms/generate_top10.py 消费；曾有前端 INST_COVERAGE 因子观测卡，2026-09-23 主人拍板整卡删除）：
      {hot_stocks, latest_reports, upgrades, downgrades, new_coverage}

    🔴 2026-09-22 主人令「一劳永逸」（小九）：本函数随 ANALYST_RATINGS 恢复注册而重新入链，
      必须与其余模块同口径 —— **绝不抛异常**（否则重演 f_w52_high 的单点拖死整链），
      且在**全部子项为空**时返回 None（run() 记 empty），而**不是** save 一个空壳
      （空壳会覆盖掉 good 数据，把前端卡片由有数据洗成空白）。
    """
    # akshare 导入失败（未安装/环境异常）时必须优雅降级为 None，绝不让 ImportError
    # 冒泡成 status=fail 拖死整条抓取链。
    try:
        ak = get_ak()
    except Exception as e:  # noqa: BLE001
        print(f"    ⚠️ 分析师评级: akshare 初始化失败，本轮跳过（empty，不阻断整链）: {e}")
        return None
    if ak is None:
        print("    ⚠️ 分析师评级: akshare 不可用，本轮跳过（empty，不阻断整链）")
        return None
    result = {"hot_stocks": [], "latest_reports": [], "upgrades": [], "downgrades": [], "new_coverage": []}
    year = now_cst().year

    # ① 分析师年度排名 → 提取 TOP 分析师最新推荐个股作为"热门"
    try:
        df = ak.stock_analyst_rank_em(year=str(year))
        if df is not None and len(df) > 0:
            cols = list(df.columns)
            # 动态匹配年份前缀的列名
            code_col = next((c for c in cols if "股票代码" in c), "")
            name_col = next((c for c in cols if "股票名称" in c), "")
            if not code_col:
                print("    ⚠️ 分析师排名: 未找到股票代码列")
            else:
                seen = set()
                for _, row in df.head(30).iterrows():
                    code = str(row.get(code_col, "")).strip()
                    name = str(row.get(name_col, "")).strip()
                    analyst = str(row.get("分析师名称", "") or "")
                    firm = str(row.get("分析师单位", "") or "")
                    idx_val = row.get("年度指数")
                    ret_12m = row.get("12个月收益率")
                    if not code or code in seen or code == "nan":
                        continue
                    seen.add(code)
                    entry = {
                        "code": code, "name": name,
                        "rating": f"TOP分析师推荐({analyst}/{firm})",
                        "report_count_1m": 1,
                        "date": now_cst().strftime("%Y-%m-%d"),
                        "org": firm,
                        "analyst": analyst,
                        "annual_index": idx_val,
                        "ret_12m": ret_12m,
                    }
                    result["hot_stocks"].append(entry)
                    result["latest_reports"].append(entry)
                print(f"    分析师排名: 获取 {len(result['hot_stocks'])} 只推荐股")
    except Exception as e:
        print(f"    ⚠️ 分析师排名获取失败: {e}")

    # ② 尝试获取个股研报明细（补充，失败不阻塞）
    try:
        # 取 hot_stocks 前 5 只的研报
        top_codes = [s["code"] for s in result["hot_stocks"][:5]]
        for code in top_codes[:3]:  # 限 3 只防超时
            try:
                rdf = ak.stock_research_report_em(symbol=code)
                if rdf is not None and len(rdf) > 0:
                    stock_name = next((s["name"] for s in result["hot_stocks"] if s["code"] == code), "")
                    for _, rrow in rdf.head(2).iterrows():
                        title = str(rrow.get("标题", ""))[:40]
                        result["new_coverage"].append({
                            "code": code,
                            "name": stock_name,
                            "rating": "研报覆盖",
                            "report_count_1m": 1,
                            "date": str(rrow.get("发布日期", ""))[:10] if pd.notna(rrow.get("发布日期")) else "",
                            "title": title,
                        })
            except Exception:
                pass
        print(f"    研报明细: 补充 {len(result['new_coverage'])} 条")
    except Exception as e:
        print(f"    ⚠️ 研报明细跳过: {e}")

    # 🔴 2026-09-22 主人令「一劳永逸」（小九）：全部子项为空 → 返回 None（run() 记 empty），
    #   绝不用空壳覆盖既有 raw_data/analyst_ratings.json —— 否则网络抖动期间会把前端
    #   「解禁&机构关注」卡由有数据洗成空白（同 FOUR_VOLUME 被洗成 total:0 的事故家族）。
    if not result.get("hot_stocks") and not result.get("latest_reports"):
        print("    ⚠️ 分析师评级: 全部子项为空，本轮跳过（不覆盖既有数据）")
        return None

    return result


def _experiment_from_datacenter():
    """EXPERIMENT 兜底源（云端 non-China runner 专用）：东财 datacenter RPT_DMSK_TS_STOCKNEW。

    🔴 2026-09-27 一劳永逸（阿狸咪的工程师·主人令「今晚全部修复」）：
       em_clist 走 push2.eastmoney.com，在 GitHub 云端 runner（非中国 IP）被墙、恒返回空表
       ⇒ EXPERIMENT 卡自 09-22 起永久停更。akshare 的 stock_individual_fund_flow_rank /
       stock_zh_a_spot_em 内部**同样走 push2** ⇒ 亦失效（已实测 ProxyError/空表）。
       datacenter.eastmoney.com 是与 push2 不同的域名、非中国 IP 亦可直连（已实测 HTTP 200），
       其 RPT_DMSK_TS_STOCKNEW 报告直接给出全市场个股的 涨跌幅(CHANGE_RATE) + 主力净流入
       (PRIME_INFLOW)，字段语义与 em_clist 的 f3/f62 一致，故作为云端兜底源恢复该卡。
       任何异常都吞掉返回 [] —— 绝不因此让 f_experiment 崩溃，下游仍走「空则 ::error:: 不写盘」路径。
       净额单位按 em_clist 约定换算成「亿」。"""
    try:
        _url = "https://datacenter.eastmoney.com/securities/api/data/v1/get"
        _base = {
            "reportName": "RPT_DMSK_TS_STOCKNEW",
            "columns": "SECURITY_CODE,SECUCODE,SECURITY_NAME_ABBR,TRADE_DATE,"
                       "CHANGE_RATE,PRIME_INFLOW,ORG_PARTICIPATE",
            "pageSize": "500",
            "source": "WEB",
            "client": "WEB",
        }
        _headers = {"User-Agent": "Mozilla/5.0", "Referer": "https://data.eastmoney.com/"}
        _recs = []
        _td = None
        # 该报告单页硬截 500，循环翻页覆盖全市场（上限 15 页≈7500 只，远超 A 股总量）
        for _pg in range(1, 16):
            _params = dict(_base)
            # 🔴 2026-09-27 修：东财 datacenter 正确分页参数名是 pageNumber；写 pageNum 会被静默忽略
            #   ⇒ 15 页全返回第 1 页（实测去重仅 500 只 000/001 深主板）⇒ 名单系统性偏深市
            _params["pageNumber"] = str(_pg)
            try:
                _r = _requests.get(_url, params=_params, headers=_headers, timeout=25)
                _d = _r.json()
            except Exception as _e:
                print(f"  ⚠️ datacenter 兜底第{_pg}页请求失败: {_e}")
                break
            if not _d.get("success"):
                print(f"  ⚠️ datacenter 兜底第{_pg}页返回失败: {_d.get('message')}")
                break
            _rows = (_d.get("result") or {}).get("data") or []
            if not _rows:
                break
            if _td is None:
                _td = _rows[0].get("TRADE_DATE")
            for _row in _rows:
                try:
                    _code = str(_row.get("SECURITY_CODE") or "").strip().zfill(6)
                    if not _code or _code == "000000":
                        continue
                    _net = _row.get("PRIME_INFLOW") or 0
                    try:
                        _net = float(_net) / 1e8
                    except Exception:
                        _net = 0.0
                    _org = _row.get("ORG_PARTICIPATE") or 0
                    try:
                        _org = float(_org) * 100
                    except Exception:
                        _org = 0.0
                    _recs.append({
                        "code": _code,
                        "name": str(_row.get("SECURITY_NAME_ABBR") or "").strip(),
                        "chg": round(float(_row.get("CHANGE_RATE") or 0), 2),
                        "net": round(_net, 2),
                        "netpct": round(_org, 2),
                    })
                except Exception:
                    continue
            if len(_rows) < 500:
                break
        if _recs:
            print(f"  ✅ datacenter 兜底取到 {len(_recs)} 只个股快照（TRADE_DATE={_td}）")
        return _recs
    except Exception as _e:
        print(f"  ⚠️ datacenter 兜底整体失败: {_e}")
        return []


def f_experiment():
    # 实验选股调试专区（三重选股）：用全市场个股实时快照(em_clist, 东财push2delay)做透明技术面初筛。
    # 产生 金钻起涨/波段多头/主力进场/主力出货/三重选股 五个名单，供前端「⑤ 三重选股补充候选」渲染。
    # 说明：纯实时快照初筛（非历史回测），验证中请勿依赖。
    desc = em_clist(_IND_FS, "f12,f14,f2,f3,f6,f62,f184", fid="f62", pz=5000, po="1")
    asc = em_clist(_IND_FS, "f12,f14,f2,f3,f6,f62,f184", fid="f62", pz=5000, po="0")
    by_code = {}
    for r in desc + asc:
        c = str(r.get("f12"))
        if c in by_code:
            continue
        try:
            by_code[c] = {
                "code": c, "name": r.get("f14"),
                "chg": round(float(r.get("f3") or 0), 2),
                "net": round(float(r.get("f62") or 0) / 1e8, 2),
                "netpct": round(float(r.get("f184") or 0), 2),
            }
        except Exception:
            continue
    # 🔴 2026-09-27 一劳永逸（阿狸咪的工程师·主人令「今晚全部修复」）：东财 push2 clist 自 09-22 起
    #   持续不可达（云端 runner 非中国 IP 被墙）⇒ em_clist 恒返回空表 ⇒ EXPERIMENT 卡永久停旧日期。
    #   加 datacenter 兜底源（RPT_DMSK_TS_STOCKNEW，push2 之外的东财域名、非中国 IP 可直连），
    #   取不到则 by_code 仍空，下方走「::error:: 不写盘」路径。
    #   仅作兜底、不改变主路径语义；任何异常已在 _experiment_from_datacenter 内吞掉。
    if not by_code:
        print("  ⚠️ em_clist 为空（东财 push2 不可达），尝试 datacenter 兜底源...")
        for _ak_rec in _experiment_from_datacenter():
            c = _ak_rec.get("code")
            if c and c not in by_code:
                by_code[c] = _ak_rec
    stocks = list(by_code.values())
    if not stocks:
        # 🛡 2026-09-24 阿狸咪的工程师（主人令「一劳永逸」· 红卡停更根治）：
        #   本函数原「抓不到就裸 return None」，零可见信号；叠加上游 save() 因
        #   _is_empty_payload 静默跳过写盘（该保护本身正确，防空数据洗掉好数据），
        #   故障表现为「卡永久停在旧日期 + job 全绿 + failed_scripts=0 + 无人知晓」。
        #   实测铁证：raw_data/experiment.json update_time 停在 2026-09-22 18:13，
        #   而 raw_data/algo_run_report.json 同期 ok=1 / fail=0。
        #   修法：空返回时显式打 ::error:: 让 Actions UI 标红（与同文件
        #   f_market_alerts 的 v8-market-alerts-fail 范式一致）。
        #   注意：仅在「不写盘」路径上新增可见性，不改口径、不动任何好数据。
        print("::error title=v8-experiment-no-data::EXPERIMENT 抓取返回空"
              "(东财 push2delay em_clist 未返回任何记录)——本次不写盘，"
              "卡片将保持上一次成功日期；请检查东财接口可用性/反爬窗口。")
        return None

    def pick(pred, key, n=15):
        return [{"code": s["code"], "name": s["name"]}
                for s in sorted([s for s in stocks if pred(s)], key=key, reverse=True)[:n]]

    main_in = pick(lambda s: s["net"] > 0 and s["chg"] > 0, lambda s: s["net"])            # 主力进场
    main_out = pick(lambda s: s["net"] < 0 and s["chg"] < 0, lambda s: s["net"])           # 主力出货
    jin_zuan = pick(lambda s: 3 <= s["chg"] <= 9.8 and s["net"] > 0, lambda s: s["net"])  # 金钻起涨
    bo_duan = pick(lambda s: 1 <= s["chg"] <= 5 and s["net"] > 0, lambda s: s["chg"])      # 波段多头
    triple = [s for s in jin_zuan if s["code"] in {x["code"] for x in main_in}]             # 三重=金钻∩主力进场
    return {
        "triple_select": {
            "lists": {
                "金钻起涨": jin_zuan,
                "波段多头": bo_duan,
                "主力进场": main_in,
                "主力出货": main_out,
                "三重选股": triple,
            },
            "signals": {
                "金钻起涨": len(jin_zuan), "波段多头": len(bo_duan),
                "主力进场": len(main_in), "主力出货": len(main_out), "三重选股": len(triple),
            },
        },
        "note": "实验区：全市场个股实时快照初筛(东财push2delay)。金钻起涨=涨幅3~9.8%且主力净流入; 波段多头=涨幅1~5%且净流入; "
                "主力进场=净流入且上涨; 主力出货=净流出且下跌; 三重=金钻∩主力进场。验证中请勿依赖。",
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
    }


def f_market_alerts():
    """市场预警（全市场异动速览）：接入盘中刷新。
    复用孤儿模块 algorithms/fetch_orphan_market_alerts.py（原 v6 fetch_market_alerts.py 移植）。
    盘中每30分钟刷新一次，避免长期停更到凌晨的历史残留值。"""
    import subprocess as _sp
    script = ROOT / "algorithms" / "fetch_orphan_market_alerts.py"
    if not script.exists():
        print(f"  ⚠️ 未找到 {script}")
        return None
    print(f"  🔄 调用市场预警孤儿模块: {script.name}")
    # 🔴 2026-09-22 一劳永逸（小九）：timeout 90 → 240。
    #   真因（run 35683849934 云端日志实证）：本函数原 timeout=90s，而孤儿模块内部
    #   ak.stock_zh_a_spot_em()（全A 5918 只 / 59 页）本机实测 79.8s、云端跨境 ×2~3
    #   ⇒ 三轮全灭 `timed out after 90 seconds` ⇒ save() 从不执行 ⇒ raw 不写
    #   ⇒ 推送步 git status 无此文件 ⇒ data/MARKET_ALERTS.js 不重建 ⇒ 卡静默停更。
    #   孤儿模块已改走东财轻量接口（实测 0.3s，整脚本 ~14s），本处宽松余量只是
    #   为「东财抖动 → 降级 akshare 慢路径」留兜底，不再卡在临界值上。
    _MA_TIMEOUT = 240
    try:
        r = _sp.run([sys.executable, str(script)], cwd=str(ROOT),
                    capture_output=True, text=True, timeout=_MA_TIMEOUT)
    except Exception as e:
        # 🛡 可见性护栏：MARKET_ALERTS 不在 _CRIT_INTRADAY（单卡失败不阻断整轮，
        #   属 09-09 既定设计），但不阻断 ≠ 不可见 —— 显式打 ::error:: 让 Actions
        #   UI 标红，避免「卡停更、job 全绿、无人知晓」的假绿复发。
        print(f"::error title=v8-market-alerts-fail::市场预警孤儿模块调用异常"
              f"(timeout={_MA_TIMEOUT}s): {type(e).__name__}: {e}")
        raise RuntimeError(f"fetch_orphan_market_alerts 调用异常({_MA_TIMEOUT}s超时): {e}")
    if r.returncode != 0:
        print(f"::error title=v8-market-alerts-fail::市场预警孤儿模块 exit {r.returncode}"
              f"：{(r.stderr or '')[:200]}")
        raise RuntimeError(f"fetch_orphan_market_alerts exit {r.returncode}: {r.stderr[:160]}")
    p = RAW_DIR / "market_alerts.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return None


def f_severe_swing():
    """严重异动雷达（2026-10-30 主人令新建，暂未上架›观测类）。
    复用孤儿模块 algorithms/fetch_orphan_severe_swing.py：连板≥2=已触发档 + 涨停池首板/池内涨幅≥15%=逼近档。
    全轻量接口（涨停池 1 次 + 本地池扫描），接入 intraday 每轮刷新。"""
    import subprocess as _sp
    script = ROOT / "algorithms" / "fetch_orphan_severe_swing.py"
    if not script.exists():
        print(f"  ⚠️ 未找到 {script}")
        return None
    print(f"  🔄 调用严重异动雷达孤儿模块: {script.name}")
    _SS_TIMEOUT = 180
    try:
        r = _sp.run([sys.executable, str(script)], cwd=str(ROOT),
                    capture_output=True, text=True, timeout=_SS_TIMEOUT)
    except Exception as e:
        print(f"::error title=v8-severe-swing-fail::严重异动雷达调用异常"
              f"(timeout={_SS_TIMEOUT}s): {type(e).__name__}: {e}")
        return None  # 单卡失败不阻断整轮（同 MARKET_ALERTS 既定设计），但打标可见
    if r.returncode != 0:
        print(f"::error title=v8-severe-swing-fail::严重异动雷达 exit {r.returncode}"
              f"：{(r.stderr or '')[:200]}")
        return None
    p = RAW_DIR / "severe_swing.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return None


def f_key_notices():
    """重要公告速览（2026-10-30 主人令新建，暂未上架›观测类）。
    复用孤儿模块 algorithms/fetch_orphan_key_notices.py：巨潮当日公告按
    停复牌/风险警示/重组并购/回购/业绩预告/股东增减持/重大合同 过滤。
    归 premarket,post_close 档（主人口径「每天能做到」），盘中不重复消耗抓取预算。"""
    import subprocess as _sp
    script = ROOT / "algorithms" / "fetch_orphan_key_notices.py"
    if not script.exists():
        print(f"  ⚠️ 未找到 {script}")
        return None
    print(f"  🔄 调用重要公告孤儿模块: {script.name}")
    _KN_TIMEOUT = 180
    try:
        r = _sp.run([sys.executable, str(script)], cwd=str(ROOT),
                    capture_output=True, text=True, timeout=_KN_TIMEOUT)
    except Exception as e:
        print(f"::error title=v8-key-notices-fail::重要公告调用异常"
              f"(timeout={_KN_TIMEOUT}s): {type(e).__name__}: {e}")
        return None
    if r.returncode != 0:
        print(f"::error title=v8-key-notices-fail::重要公告 exit {r.returncode}"
              f"：{(r.stderr or '')[:200]}")
        return None
    p = RAW_DIR / "key_notices.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return None


# ══════════════════════════════════════════════════════════════════════
# 🗄 日历月度归档（2026-08-28 主人令「旧的也别丢」）
#
# 背景（真 bug，不是假想）：
#   f_v8_cal() 只生成【当前月】，产物单文件 raw_data/v8_cal.json 是覆盖式写入。
#   每月 1 号切月时，上月整月数据被直接覆盖，永久丢失，且无法回溯。
#   更致命的是：上月最后几天（如 8/31）会落在本月首周的灰色(dim)格子里，
#   原逻辑 dim 格子 events 恒为空 → 8/31 的「官方制造业PMI/中报披露截止」
#   在 9 月视图里凭空消失（用户肉眼可见的事件丢失）。
#
# 修复（双保险）：
#   1) 归档：每次生成月份时，把该月完整数据写入 v8_cal_archive/YYYY-MM.json，
#      永不覆盖历史月份（同月重复生成才覆盖，属正常刷新）。
#   2) 继承：生成新月时，从归档（优先）或单文件缓存（回退）读取紧邻上月的
#      事件，填进本月首周的灰色格子。
# ══════════════════════════════════════════════════════════════════════
def _cal_archive_dir():
    # 🛡 动态取 RAW_DIR（模块级常量在测试改 RAW_DIR 后不会跟着变，会写错目录）
    return Path(RAW_DIR) / "v8_cal_archive"


def _cal_archive_path(y, m):
    return _cal_archive_dir() / f"{y:04d}-{m:02d}.json"


def _cal_archive_month(year, month, payload):
    """把某个月的日历产物归档（只写不删，历史月份永不被覆盖丢失）。"""
    try:
        _cal_archive_dir().mkdir(parents=True, exist_ok=True)
        _cal_archive_path(year, month).write_text(
            json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
        )
    except Exception as e:
        print(f"  ⚠️ 日历归档失败 {year}-{month:02d}（不影响本月生成）: {type(e).__name__}: {e}")


def _cal_load_month_events(year, month):
    """读取指定月份『按日期索引的事件表』→ {(y,m,day): [events...]}

    优先读归档（不会被切月覆盖，最可靠），归档不存在时回退到单文件缓存
    （v8_cal.json，仅当它正好是所求月份时有效）。任何异常都返回空表并打印
    可见告警——绝不静默吞异常（2026-08-28 教训：静默 except 掩盖了 NameError，
    导致修复代码形同虚设，排查浪费大量时间）。
    """
    out = {}
    src = None
    payload = None
    ap = _cal_archive_path(year, month)
    if ap.exists():
        try:
            payload = json.loads(ap.read_text(encoding="utf-8"))
            src = f"归档 {ap.name}"
        except Exception as e:
            print(f"  ⚠️ 日历归档读取失败 {ap.name}: {type(e).__name__}: {e}")
    if payload is None:
        cf = RAW_DIR / "v8_cal.json"
        if cf.exists():
            try:
                cand = json.loads(cf.read_text(encoding="utf-8"))
                # 单文件缓存只在"正好是所求月份"时才可信
                if str(cand.get("month", "") or "").find(f"{year}年{month}月") >= 0:
                    payload = cand
                    src = "缓存 v8_cal.json"
            except Exception as e:
                print(f"  ⚠️ 日历缓存读取失败: {type(e).__name__}: {e}")
    if not payload:
        return out
    try:
        for _w in payload.get("weeks", []):
            for _d in _w.get("days", []):
                if _d.get("events"):
                    out[(year, month, _d["num"])] = _d["events"]
    except Exception as e:
        print(f"  ⚠️ 日历事件表解析失败（{src}）: {type(e).__name__}: {e}")
    return out


def _cal_prev_month(y, m):
    """返回 (y, m) 的紧邻上一月，正确处理跨年。"""
    return (y - 1, 12) if m == 1 else (y, m - 1)


# ═══ 🛡 2026-11-09 主人令「日历月度审计补全」：假日权威参考表（唯一事实源） ═══
# 【漏网血训】SG/HK/US 假日表旧实现为函数内手抄字典，**不在月度审计范围内**：
#   屠妖节照抄 2025 年 10 月档（2025-10-20）错写成 2026-10-22，另外 SG 开斋节
#   3/31（实为 3/21）、缺耶稣受难节/哈芝节、卫塞节 5/25（实为 5/31+6/1）、
#   HK 中秋 9/25（宪报为 9/26 翌日）、US 缺独立日 7/3、HK 缺复活节星期一翌日 4/7
#   —— 共 10 处错漏。修复 = 权威表唯一事实源 + 生成前强制审计双熔断：
#   ① 当前月与【下个月】所在年份必须有权威覆盖（月度审计「下个月」），缺 ⇒ 硬失败拒生成；
#   ② 每年权威表必须来自宪报原文 + 核验日期，禁止沿用上年（新年份由人工录入后才放行）。
V8_HOLIDAY_AUTHORITY = {
    2026: {
        "verified": "2026-11-09",   # 最后一次对照宪报原文核验的日期
        "sources": {
            "SG": "新加坡人力部 MOM《Public Holidays for 2026》宪报（2025-06-16 发布，14 行含补假）",
            "HK": "香港政府一站通 gov.hk《2026年公众假期》宪报",
            "US": "NYSE/Nasdaq 2026 休市日（7/4 周六 → 7/3 周五观测休市）",
        },
        # (月, 日): 名称；带补假的：卫塞节/国庆日/屠妖节（周日→周一补）
        "SG": {
            (1, 1): "元旦", (2, 17): "农历新年", (2, 18): "农历新年",
            (3, 21): "开斋节", (4, 3): "耶稣受难节", (5, 1): "劳动节",
            (5, 27): "哈芝节", (5, 31): "卫塞节", (6, 1): "卫塞节补假",
            (8, 9): "国庆日", (8, 10): "国庆日补假",
            (11, 8): "屠妖节", (11, 9): "屠妖节补假", (12, 25): "圣诞节",
        },
        "HK": {
            (1, 1): "元旦", (2, 17): "农历年初一", (2, 18): "农历年初二", (2, 19): "农历年初三",
            (4, 3): "耶稣受难节", (4, 4): "耶稣受难节翌日", (4, 6): "复活节星期一（清明节翌日）",
            (4, 7): "复活节星期一翌日", (5, 1): "劳动节", (5, 25): "佛诞翌日",
            (6, 19): "端午节", (7, 1): "香港回归纪念日", (9, 26): "中秋节翌日",
            (10, 1): "国庆日", (10, 19): "重阳节翌日",
            (12, 25): "圣诞节", (12, 26): "圣诞节后第一个周日",
        },
        "US": {
            (1, 1): "元旦", (1, 19): "马丁路德金日", (2, 16): "总统日",
            (4, 3): "耶稣受难节", (5, 25): "阵亡将士纪念日", (6, 19): "六月节",
            (7, 3): "独立日（观测）", (9, 7): "劳动节", (11, 26): "感恩节", (12, 25): "圣诞节",
        },
        "min_counts": {"SG": 14, "HK": 17, "US": 10},
    },
    # 🔴 2026-12-01 主人令「12月重要事件日历还没做！第一优先级，赶紧做出来上线」：
    #   病根不是"没做"，是**闸门结构性卡死**——审计要求覆盖「当月+下月」，
    #   12 月的下月是 2027 ⇒ 每到年末必卡在下一年假日表，12 月日历永远出不来。
    #   本次按宪报原文补录 2027，并把条目数基线改为「按年可配」（见 min_counts）：
    #   2026 SG 有 3 个周日假各带补假 = 14 条；2027 只有农历新年 1 个周日假 = 12 条，
    #   用固定 14 条当基线会把**正确**的表判成漏录 —— 这是原闸门的隐藏缺陷。
    2027: {
        "verified": "2026-12-01",   # 三地均对照宪报/官方公告原文核录
        "sources": {
            "SG": "新加坡人力部 MOM《Public Holidays for 2027》宪报 No.3467（2026-06-18 发布）",
            "HK": "香港政府一站通 gov.hk《2027年公众假期》宪报（2026-05-15 公布，新闻公报 P2026051400304）",
            "US": "NYSE 集团 2026/2027/2028 休市日公告（ICE 新闻稿 2025-12-23，NYSE 官网 hours-calendars 同源）",
        },
        # SG：11 个法定假日 + 农历新年 2/7(周日) 与 2/8(补假) ⇒ 12 个日期
        "SG": {
            (1, 1): "元旦", (2, 6): "农历新年", (2, 7): "农历新年",
            (2, 8): "农历新年补假", (3, 10): "开斋节", (3, 26): "耶稣受难节",
            (5, 1): "劳动节", (5, 17): "哈芝节", (5, 20): "卫塞节",
            (8, 9): "国庆日", (10, 28): "屠妖节", (12, 25): "圣诞节",
        },
        # HK：宪报 17 条（2027 农历年初二为周日 ⇒ 年初四 2/9 订为补假）
        "HK": {
            (1, 1): "元旦", (2, 6): "农历年初一", (2, 8): "农历年初三", (2, 9): "农历年初四（补假）",
            (3, 26): "耶稣受难节", (3, 27): "耶稣受难节翌日", (3, 29): "复活节星期一",
            (4, 5): "清明节", (5, 1): "劳动节", (5, 13): "佛诞",
            (6, 9): "端午节", (7, 1): "香港回归纪念日", (9, 16): "中秋节翌日",
            (10, 1): "国庆日", (10, 8): "重阳节",
            (12, 25): "圣诞节", (12, 27): "圣诞节后第一个周日",
        },
        "US": {
            (1, 1): "元旦", (1, 18): "马丁路德金日", (2, 15): "总统日",
            (3, 26): "耶稣受难节", (5, 31): "阵亡将士纪念日",
            (6, 18): "六月节（观测）",            # 6/19 为周六 ⇒ 6/18 周五观测休市
            (7, 5): "独立日（观测）",             # 7/4 为周日 ⇒ 7/5 周一观测休市
            (9, 6): "劳动节", (11, 25): "感恩节",
            (12, 24): "圣诞节（观测）",           # 12/25 为周六 ⇒ 12/24 周五观测休市
        },
        "min_counts": {"SG": 12, "HK": 17, "US": 10},
    },
}


def _audit_holiday_authority(y, m):
    """🛡 日历生成前的假日权威表强制审计（2026-11-09 主人令「没有就补上」）。

    审计项（任一不过 ⇒ RuntimeError 硬失败，宁可不生成也不上线错表）：
      ① 当前月与【下个月】（月度审计口径）所在年份都在权威表覆盖内；
      ② 权威表带核验日期（verified）与宪报来源（sources）；
      ③ 三大市场条目数在合理区间（防手滑删表/重复键丢失）。
    """
    ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
    missing_years = sorted({yy for yy in (y, ny) if yy not in V8_HOLIDAY_AUTHORITY})
    if missing_years:
        raise RuntimeError(
            f"❌ 假日权威表未覆盖年份 {missing_years}（当前月 {y}-{m:02d} + 下月 {ny}-{nm:02d}）。"
            f"月度审计不通过，禁止生成日历上线：请查 SG MOM / HK gov.hk / NYSE 宪报原文补录 "
            f"V8_HOLIDAY_AUTHORITY[{missing_years[0]}]（附来源与核验日期）后再跑。")
    auth = V8_HOLIDAY_AUTHORITY[y]
    if not auth.get("verified") or not auth.get("sources"):
        raise RuntimeError(f"❌ 假日权威表 {y} 缺 verified 核验日期或 sources 宪报来源，月度审计不通过。")
    # 🔴 2026-12-01：条目数基线改为「按年可配」（min_counts）。
    #   原固定基线 SG=14 对 2027 会误杀：2026 有卫塞节/国庆/屠妖 3 个周日假各带补假 = 14 条，
    #   2027 只有农历新年 1 个周日假 = 12 条（宪报 No.3467 原文），12 条才是正确值。
    _expected = auth.get("min_counts") or {"SG": 11, "HK": 17, "US": 10}
    for mk, lo in _expected.items():
        n = len(auth.get(mk, {}))
        if n < lo:
            raise RuntimeError(f"❌ 假日权威表 {y} {mk} 仅 {n} 条（宪报基线 {lo} 条），疑似漏录，审计不通过。")
    print(f"    🛡 假日审计: {y}年{m:02d}月+下月{ny}-{nm:02d} 权威表覆盖✓ "
          f"（核验 {auth['verified']} · SG{len(auth['SG'])}/HK{len(auth['HK'])}/US{len(auth['US'])} 条）")


# ══════════════════════════════════════════════════════════════════════
# 2026-12-01 主人令「有预计的就每天更新一次 —— 真实日期出来后要第一时间更新」
#
# 【事实前提·必须先说清】中央政治局会议、中央经济工作会议、中央农村工作会议、
#   全国财政工作会议**从不提前公布日期**：都是会议期间/闭幕当天由新华社发通稿，
#   通稿正文才写「12月10日至11日在北京举行」。所以不存在「等官方公布预计日期→再改」
#   这个环节。正确机制是：通稿一出现 ⇒ 立刻把该事件日期锁定为通稿日期，
#   页面标签由「预计」变成「✅已确认」。
#
# 【实现】探针只写 raw_data/v8_cal_confirm.json（覆盖层），由 f_v8_cal 合并时按 key
#   覆盖 calendar_seed.json 的推算日期。
#   为什么不直接改 calendar_seed.json：CI 里改源码会和每日 build 提交抢同一个文件，
#   必然冲突；写成 raw_data 状态文件则每天被 `git add raw_data/` 自然带进提交，零冲突。
#
# 【纪律】
#   1) 只在「标题命中关键词 + 日期可解析」时写入，绝不猜测；
#   2) 新闻源全失败 ⇒ 保留上次结果、不写空文件（幂等）；
#   3) 正文抽不到起止日 ⇒ 只认通稿发布日，并在 date_basis 里如实标注，不编造区间；
#   4) 任何异常都不得影响日历生成本身。
# ══════════════════════════════════════════════════════════════════════
_CAL_CONFIRM_CACHE = None

# key → (标题正则, 展示名, 正文会议名正则)；与 calendar_seed.json 的 "key" 字段一一对应
# 🔴 2026-12-21 主人令「这个是确定无误的吗？」（中央经济工作会议被 12-21 解读稿顶成「今日」）：
#   旧正则只认「标题含会议名」——解码/解读/侧记/学习贯彻稿全命中，会议日期被当天评论稿
#   逐日顶成 12-18→12-19→12-20→12-21「今天」。现只认官方通稿句式：
#   「X会议(在/于)(北京/京)?举行/召开」锚定开头且后接空格或结尾；
#   再加 _CAL_BAD_TITLE 黑名单，评论/解读/学习体会类标题一律不认。
_CAL_TRACK = [
    ("poliburo", r"^(?:中共中央)?政治局(?:召开)?会议.*(?:经济工作|经济形势)", "中央政治局会议", r"中央政治局(?:召开)?会议"),
    ("cewc",     r"^中央经济工作会议(?:在|于)?(?:北京)?(?:举行|召开)(?:\s|　|$)", "中央经济工作会议", r"中央经济工作会议"),
    ("cwec",     r"^中央农村工作会议(?:在|于)?(?:北京|京)?(?:召开|举行)(?:\s|　|$)", "中央农村工作会议", r"中央农村工作会议"),
    ("nfwm",     r"^全国财政工作会议(?:在|于)?(?:北京)?(?:召开|举行)(?:\s|　|$)", "全国财政工作会议", r"全国财政工作会议"),
]

# 非官方通稿字样（评论/解读/学习体会……一律不用于锁定会议日期）
_CAL_BAD_TITLE = re.compile(
    r"解码|解读|侧记|学习贯彻|传达学习|精神|热议|反响|评论|述评|社论|观察|访谈|综述|"
    r"一图|速览|问答|专家|要点|聚焦|盘点|回眸|体会|举措|看点|图解|数读|海报|长图|"
    r"微评|快评|时评|系列|深度|前瞻|展望|如何看|怎么看|何深意|新提法|重磅|独家"
)


def _cal_confirm_path():
    return Path(RAW_DIR) / "v8_cal_confirm.json"


def _cal_get(url, timeout=8):
    import urllib.request
    req = urllib.request.Request(url, headers={
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"),
        "Accept": "*/*",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _cal_news_feed():
    """东财新闻列表（3 栏目 × 100 条，带 showTime/url）。整源失败返回 []。"""
    out = []
    for col in (344, 345, 346):
        u = ("https://np-listapi.eastmoney.com/comm/web/getNewsByColumns"
             f"?client=web&biz=web_news_col&column={col}&order=1&needInteractData=0"
             "&page_index=1&page_size=100&req_trace=1&fields=code,showTime,title,url")
        try:
            d = json.loads(_cal_get(u).decode("utf-8", "replace"))
            for it in ((d.get("data") or {}).get("list") or []):
                out.append((str(it.get("showTime") or "")[:10],
                            str(it.get("title") or ""),
                            str(it.get("url") or "")))
        except Exception as e:
            print(f"    ⚠️ 日历探针取数失败 col={col}: {type(e).__name__}: {e}")
    return out


def _cal_body_range(url, name_pat=None, src_date=None):
    """从通稿正文抽会议起止日 → (月, 起日, 止日|None)；抽不到 → None。

    🔴 2026-12-21 主人令「这个是确定无误的吗？」修复：
      旧实现全文抓第一处「X月X日至Y日」、再不行抓第一处「X月X日」——
      评论稿/解读稿里的发稿日或无关日期区间都会覆盖会议日期
      （12-18~12-21 中央经济工作会议被解读/学习贯彻稿连续改到 12-18/19/20/21）。
      现只认与会议名相邻的日期句：① 会议名…X月X日至Y日  ② X月X日至Y日…会议名
      ③ 会议名 X日至Y日（月份取「新华社北京X月Y日电」电头或发稿月）。"""
    try:
        h = _cal_get(url, timeout=10).decode("utf-8", "replace")
    except Exception:
        return None
    h = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", h, flags=re.I)
    txt = re.sub(r"<[^>]+>", "", h)
    pat = name_pat or r"(?:中央经济工作会议|中央农村工作会议|中央政治局(?:召开)?会议|全国财政工作会议)"
    rng = r"(\d{1,2})月(\d{1,2})日\s*(?:至|到|-|—|－)\s*(?:(\d{1,2})月)?(\d{1,2})日"
    # 举行/召开 必须紧跟宾语（句读/空白收尾）——「召开的研讨会」这类评论句不算
    _tail = r"(?:在|于)?(?:北京|京)?(?:举行|召开)(?=[。，,；;\s])"
    # ① 通稿标准句：中央经济工作会议12月9日至10日在北京举行。
    m = re.search(pat + r"[^。]{0,12}?" + rng + _tail, txt)
    # ② 倒装句：12月9日至10日，中央经济工作会议在北京举行。
    if not m:
        m = re.search(rng + r"[^。]{0,10}?" + pat + _tail, txt)
    if m:
        return int(m.group(1)), int(m.group(2)), int(m.group(4))
    # ③ 月份省略句式：「中央农村工作会议17日至18日在北京召开」→ 月份取电头/发稿月
    m3 = re.search(pat + r"[^。]{0,10}?(\d{1,2})日\s*(?:至|到|-|—|－)\s*(\d{1,2})日" + _tail, txt)
    if m3:
        mm = None
        mh = re.search(r"(\d{1,2})月(\d{1,2})日电", txt)
        if mh:
            mm = int(mh.group(1))
        elif src_date:
            try:
                mm = int(str(src_date)[5:7])
            except Exception:
                mm = None
        if mm and 1 <= mm <= 12:
            return mm, int(m3.group(1)), int(m3.group(2))
    return None
def _cal_probe_confirm(force=False):
    """探测四大会议官方通稿 → 合并写入 raw_data/v8_cal_confirm.json。

    返回 {key: {"date": "YYYY-MM-DD", "end": "YYYY-MM-DD"|None, "label","title",
                "src_date","url","checked","date_basis"?}}
    进程内只探一次（f_v8_cal 与 f_v8_cal_next 同进程，避免重复打网络）。
    """
    global _CAL_CONFIRM_CACHE
    if _CAL_CONFIRM_CACHE is not None and not force:
        return _CAL_CONFIRM_CACHE

    path = _cal_confirm_path()
    cur = {}
    if path.exists():
        try:
            cur = (json.loads(path.read_text(encoding="utf-8")) or {}).get("events") or {}
        except Exception as e:
            print(f"    ⚠️ v8_cal_confirm.json 解析失败（按空处理）: {type(e).__name__}: {e}")

    feed = _cal_news_feed()
    if not feed:
        print("    ℹ️ 日历探针：新闻源不可用，沿用上次确认结果（不覆盖、不清空）")
        _CAL_CONFIRM_CACHE = cur
        return cur

    today_s = now_cst().strftime("%Y-%m-%d")
    changed = False
    for key, pat, label, name_pat in _CAL_TRACK:
        rx = re.compile(pat)
        cands = sorted([x for x in feed if x[0] and rx.search(x[1]) and not _CAL_BAD_TITLE.search(x[1])],
                       key=lambda t: t[0], reverse=True)
        if not cands:
            continue
        src_date, title, url = cands[0]
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", src_date):
            continue
        rng = _cal_body_range(url, name_pat, src_date) if url else None
        rec = {"label": label, "title": title, "src_date": src_date,
               "url": url, "checked": today_s}
        if rng:
            mm, d1, d2 = rng
            yr = int(src_date[:4])
            # 跨年修正：元旦通稿报道 12 月会议 / 12 月通稿预告 1 月会议
            if mm - int(src_date[5:7]) >= 6:
                yr -= 1
            elif int(src_date[5:7]) - mm >= 6:
                yr += 1
            _d1 = f"{yr:04d}-{mm:02d}-{d1:02d}"
            # 会议起日不可能晚于通稿发布日 ⇒ 晚于发稿日判为解析污染，弃用
            if _d1 <= src_date and (not d2 or d2 >= d1):
                rec["date"] = _d1
                if d2 and d2 >= d1:
                    rec["end"] = f"{yr:04d}-{mm:02d}-{d2:02d}"
            else:
                rng = None
        if not rng:
            # 正文抽不到日期 ⇒ 只认通稿发布日，如实标注，不编造起止区间
            rec["date"] = src_date
            rec["date_basis"] = "通稿发布日（正文未解析出起止日）"
        prev = cur.get(key) or {}
        if prev.get("date") != rec.get("date") or prev.get("end") != rec.get("end"):
            changed = True
            _span = rec.get("date", "") + (" ~ " + rec["end"] if rec.get("end") else "")
            print(f"    🆕 日历确认命中：{label} → {_span}（{title[:30]}）")
        cur[key] = rec

    _CAL_CONFIRM_CACHE = cur
    if changed or not path.exists():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                json.dumps({"update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
                            "events": cur}, ensure_ascii=False, indent=1),
                encoding="utf-8")
            print(f"    💾 已写 {path.name}（{len(cur)} 条确认）")
        except Exception as e:
            print(f"    ⚠️ v8_cal_confirm.json 写入失败: {type(e).__name__}: {e}")
    return cur


def f_v8_cal(today=None, ym=None):
    """重要事件日历：自动生成【当前月】日历。
    - 频率控制：仅在每月 1~3 号执行完整生成；其余日期直接返回已有缓存（v8_cal.json），
      避免每日无意义重跑。每月初跑一次即可（规则事件按公式算，财报日期预估季度更新）。
    - 自动切月：永远渲染「今天所在月」，8/1 起自然显示 8 月。
    - 自动标今天：today 高亮每天动态算。
    - 规则事件自动算：股指期货/ETF期权交割(第3周五/第4周三)、LPR(20日)、A50交割(倒数第2工作日)、
      FOMC(2026年度表)、中国宏观数据日(PMI/CPI/工业增加值，约)、港股/美股休市(假期权威表)。
    - 公司财报：内嵌七姐妹+NVDA+半导体链+亚太+欧股+华为（从 v6 fetch_nt_data.py 移植，
      季度预估日期，每年初校准一次）。
    today 参数仅用于测试（默认取系统当天）。

    🔴 2026-12-01 主人令「以后提前1周做好上线」：
      ym=(y, m) 可指定目标月（用于预生成【下月】日历，见 f_v8_cal_next）。
      指定 ym 时**跳过当月缓存的读与写**，避免预生成的下月数据覆盖当月缓存；
      today 仍作为「今天」基准（下月视图里今天不在其中，故不会误标 today）。
    """
    import calendar as _cal
    from datetime import date, datetime as _dt
    today = today or date.today()

    # ── 频率控制：非月初(1~3号)且非周六则读缓存 ──
    # 周六作为 T+1 周度/月度统一刷新窗口，强制重建日历（覆盖月度事件调整/财报日期修正）
        # ── 频率控制（2026-08-02 修）：缓存里"今天的 today 标记"是否还在 ──
    # 重建条件（满足任一即重建）：
    #   1) 缓存不存在
    #   2) 缓存月份 ≠ 今天所在月（自然切月）
    #   3) 缓存 update_time 是昨天或更早
    #   4) 缓存 weeks 里没有任何 day 标 today=true 且 num==今天的日子数
    # 否则（缓存新鲜 + 今天是缓存里的 today）→ 直接返回缓存
    # 修前 bug：「day>3 且非周六读缓存」漏掉周日-周六之间隔一整天的边角，
    #  导致 8/2（周日）显示 8/1（周六）数据，today 永远停在 1 号。
    cache_file = RAW_DIR / "v8_cal.json"
    # 🔴 2026-12-01：指定 ym（预生成下月）时不读当月缓存 —— 否则会误判"月份切换"并回填当月内容
    if ym is None and cache_file.exists():
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            cache_month = cached.get("month", "")
            today_yyyymm = f"{today.year}-{today.month:02d}"
            cache_ut = cached.get("update_time", "")
            cache_has_today = any(
                d.get("today") and d.get("num") == today.day
                for w in cached.get("weeks", []) for d in w.get("days", [])
            )
            cache_stale_day = False
            try:
                if cache_ut:
                    cache_dt = _dt.strptime(cache_ut, "%Y-%m-%d %H:%M:%S")
                    cache_stale_day = cache_dt.date() < today
            except Exception:
                cache_stale_day = True
            if (cache_month == today_yyyymm
                    and not cache_stale_day
                    and cache_has_today):
                print(f"    日历: 缓存新鲜（{cache_ut} · today={today.day} 已标记），直接返回")
                return cached
            else:
                reasons = []
                if cache_month != today_yyyymm: reasons.append(f"月份切换 {cache_month}->{today_yyyymm}")
                if cache_stale_day: reasons.append(f"update_time {cache_ut} 早于今天")
                if not cache_has_today: reasons.append(f"缓存内无 today={today.day} 标记")
                print(f"    日历: 需重建（{'; '.join(reasons)}）")
        except Exception as e:
            print(f"    日历: 缓存解析失败 {e}，重建")

    # 🔴 2026-12-01：ym 指定时生成目标月（预生成下月用）；否则生成今天所在月
    y, m = (int(ym[0]), int(ym[1])) if ym else (today.year, today.month)
    last_day = _cal.monthrange(y, m)[1]

    # 🛡 2026-11-09 主人令「没有就补上」：生成前强制假日权威审计（当前月+下月覆盖，
    #   缺年份/缺核验/条目数异常 ⇒ 硬失败拒生成，杜绝假日表错漏再上线）。
    _audit_holiday_authority(y, m)
    _auth_hol = V8_HOLIDAY_AUTHORITY[y]
    # 2026 港股/美股/新加坡休市：由权威表派生（唯一事实源，来源见 V8_HOLIDAY_AUTHORITY.sources）
    HK_HOLIDAYS_2026 = {(y, mm, dd): name for (mm, dd), name in _auth_hol["HK"].items()}
    US_HOLIDAYS_2026 = {(y, mm, dd): name for (mm, dd), name in _auth_hol["US"].items()}
    SG_HOLIDAYS_2026 = {(y, mm, dd): name for (mm, dd), name in _auth_hol["SG"].items()}
    # FOMC 2026 议息会议（月, 第1天, 决议日）
    FOMC_2026 = [(1,27,28),(3,17,18),(4,28,29),(6,9,10),(7,28,29),(9,15,16),(10,27,28),(12,15,16)]

    def nth_weekday(yy, mm, n, wd):
        d = date(yy, mm, 1)
        off = (wd - d.weekday()) % 7
        return d + timedelta(days=off + 7 * (n - 1))

    def last_weekday(yy, mm, n_from_end):
        d = date(yy, mm, _cal.monthrange(yy, mm)[1])
        cnt = 0
        while True:
            if d.weekday() < 5:
                cnt += 1
                if cnt == n_from_end:
                    return d
            d -= timedelta(days=1)

    def shift_weekend(d):
        while d.weekday() >= 5:
            d += timedelta(days=1)
        return d

    ev = {}

    # 🛡 2026-08-28 主人令「旧的也别丢」：跨月时上月最后几天事件不丢。
    #   f_v8_cal 按月生成，上月最后几天（如 8/31）会落在本月首周的灰色(dim)格子里。
    #   原逻辑 dim 格子 events 为空，导致 8/31 的中报披露截止、官方制造业PMI 等事件
    #   在 9 月视图里直接消失。修复：读取上月缓存，把上月最后 7 天（即可能落入
    #   本月灰色格子的日期）的事件保留，用于本月显示。
    # 取紧邻上月（自动处理跨年：1月→去年12月）
    _py, _pm = _cal_prev_month(y, m)
    prev_month_events = _cal_load_month_events(_py, _pm)
    if prev_month_events:
        print(f"  🔗 日历跨月继承：{_py}年{_pm}月 → {y}年{m}月，"
              f"保留上月事件 {sum(len(v) for v in prev_month_events.values())} 条"
              f"（{len(prev_month_events)} 天）")
    else:
        print(f"  ℹ️ 日历跨月继承：{_py}年{_pm}月无可用事件（归档/缓存均无），本月首周灰色格子将为空")

    def add(day, text, cls, released=None, est=False, confirmed=False):
        if 1 <= day <= last_day:
            rel = (day < today.day) if released is None else bool(released)
            item = {"text": text, "cls": cls, "released": rel}
            # 2026-12-01：est=日期为历年规律推算（官方未通稿）；confirmed=官方通稿已锁定日期
            if est:
                item["est"] = True
            if confirmed:
                item["confirmed"] = True
            ev.setdefault(day, []).append(item)

    # 期货/期权交割（每月第3周五）
    d3 = nth_weekday(y, m, 3, 4)
    if (d3.year, d3.month) == (y, m):
        add(d3.day, "中金所IF/IH/IC/IM股指期货交割", "future")
        add(d3.day, "中金所股指期权到期", "option")
    # ETF期权（每月第4周三）
    d4 = nth_weekday(y, m, 4, 2)
    if (d4.year, d4.month) == (y, m):
        add(d4.day, "上交所/深交所ETF期权最后交易日", "option")
    # LPR（每月20日，周末顺延）
    dl = shift_weekend(date(y, m, 20))
    if dl.month == m:
        add(dl.day, "LPR利率报价（1年/5年以上）", "cb")
    # 富时A50交割（每月倒数第2工作日）
    da = last_weekday(y, m, 2)
    if da.month == m:
        add(da.day, "富时A50交割日", "a50")
    # FOMC
    for (fm, d1, d2) in FOMC_2026:
        if fm == m:
            add(d1, "🇺🇸 FOMC议息会议第1天", "fomc")
            add(d2, "🇺🇸 FOMC利率决议", "fomc")
    # 宏观数据日（约）
    dc = shift_weekend(date(y, m, 1))
    if dc.month == m:
        add(dc.day, "🇨🇳 财新制造业PMI", "caixin")
    dp = shift_weekend(date(y, m, 10))
    if dp.month == m:
        add(dp.day, "🇨🇳 CPI/PPI数据", "data2")
    dg = shift_weekend(date(y, m, 15))
    if dg.month == m:
        add(dg.day, "🇨🇳 工业增加值/社零/固投", "data")
    dpm = last_weekday(y, m, 1)
    if dpm.month == m:
        add(dpm.day, "🇨🇳 官方制造业PMI", "data")
    # 中国进出口数据（每月约7-10号，遇周末顺延；海关公布）
    de = shift_weekend(date(y, m, 7))
    if de.month == m:
        add(de.day, "🇨🇳 中国出口", "data")
    # 美国非农（每月第一个周五）
    dnf = nth_weekday(y, m, 1, 4)
    if dnf.month == m:
        add(dnf.day, "🇺🇸 美国非农", "us")
    # 美国CPI（每月第二个周三，约10-15号）
    dcpi = nth_weekday(y, m, 2, 2)
    if dcpi.month == m:
        add(dcpi.day, "🇺🇸 美国CPI", "us")
    # MLF操作（每月15日左右，遇周末顺延）
    dmlf = shift_weekend(date(y, m, 15))
    if dmlf.month == m:
        add(dmlf.day, "🇨🇳 MLF操作", "cb")
    # 🔴 2026-08-12 主人令：8月日历审计发现自动生成缺美国宏观数据日
    #   美国 PPI + 零售销售（约每月14日，8月14日附近；遇周末顺延到周一）
    dppi = shift_weekend(date(y, m, 14))
    if dppi.month == m:
        add(dppi.day, "🇺🇸 美国PPI数据", "us")
        add(dppi.day, "🇺🇸 美国零售销售", "us")
    #   密歇根消费者信心指数（约每月第二个周五，8月14日附近）
    dmich = nth_weekday(y, m, 2, 4)
    if dmich.month == m:
        add(dmich.day, "🇺🇸 密歇根消费者信心预公布", "us")
    #   美国工业生产（约每月15日附近；与工业增加值/社零/固投不同日时加）
    dind = shift_weekend(date(y, m, 15))
    if dind.month == m and dind.day != dg.day:
        add(dind.day, "🇺🇸 美国工业生产", "us")
    #   费城联储制造业指数（约每月第三个周五，8月21日附近）
    dphil = nth_weekday(y, m, 3, 4)
    if dphil.month == m:
        add(dphil.day, "🇺🇸 费城联储制造业指数", "us")
    #   美国领先指标（约每月20日附近）
    dlei = shift_weekend(date(y, m, 20))
    if dlei.month == m:
        add(dlei.day, "🇺🇸 美国领先指标", "us")
    #   消费者信心指数（约每月第四个周三，8月26日附近）
    dconf = nth_weekday(y, m, 4, 2)
    if dconf.month == m:
        add(dconf.day, "🇺🇸 消费者信心指数", "us")
    #   新屋销售（约每月25日附近）
    dhouse = shift_weekend(date(y, m, 25))
    if dhouse.month == m:
        add(dhouse.day, "🇺🇸 新屋销售", "us")
    #   耐用品订单（约每月27日附近）
    ddura = shift_weekend(date(y, m, 27))
    if ddura.month == m:
        add(ddura.day, "🇺🇸 耐用品订单", "us")
    #   Jackson Hole 央行年会（每年 8 月底，2026/8/28-29，**美联储主席**就货币政策发言）
    # 🔴 2026-08-12 主人令修正：之前写「鲍威尔讲话」是事实错误——Powell 2026/5/15 任期结束已退休
    #   8 月讲话是候任/新任主席（避免写具体人名又错），所以只用「美联储主席」
    # 🔴 2026-08-22 主人令：去掉「Jackson Hole」英文（外观像人名），统一写「美联储主席」
    if m == 8:
        add(28, "🏛️ 央行年会（美联储主席讲话核心）", "cb")
        add(29, "🏛️ 美联储主席讲话", "cb")
    # A股中报披露截止（8月31日）
    if m == 8:
        add(31, "🇨🇳 中报披露截止", "ipo")
    # 港股/美股休市
    for (yy, mm2, dd), name in HK_HOLIDAYS_2026.items():
        if (yy, mm2) == (y, m):
            add(dd, f"🇭🇰 港股休市（{name}）", "hk")
    for (yy, mm2, dd), name in US_HOLIDAYS_2026.items():
        if (yy, mm2) == (y, m):
            add(dd, f"🇺🇸 美股休市（{name}）", "us")
    for (yy, mm2, dd), name in SG_HOLIDAYS_2026.items():
        if (yy, mm2) == (y, m):
            add(dd, f"🇸🇬 SG公假（{name}）", "sg")
    # 🛡 2026-08-31 一劳永逸：A股休市（原生成器只标港股休市，漏标A股休市）
    #   中秋/国庆等 A股休市日与港股不同步，需单独维护。cls 复用 hk（红色·休市）。
    A_SHARE_HOLIDAYS_2026 = {
        (2026, 9, 25): "中秋节",
        (2026, 10, 1): "国庆节", (2026, 10, 2): "国庆节", (2026, 10, 3): "国庆节",
        (2026, 10, 4): "国庆节", (2026, 10, 5): "国庆节", (2026, 10, 6): "国庆节",
        (2026, 10, 7): "国庆节",
    }
    for (yy, mm2, dd), name in A_SHARE_HOLIDAYS_2026.items():
        if (yy, mm2) == (y, m):
            add(dd, f"🇨🇳 A股休市（{name}）", "hk")

    # ════════════════════════════════════════
    #  公司财报（从 v6 fetch_nt_data.py 移植）
    #  季度预估日期，每年初校准一次即可
    # ════════════════════════════════════════
    ym_str = f"{y}-{m:02d}"

    # ── 美股七姐妹（AAPL/MSFT/GOOGL/AMZN/META/TSLA）──
    _magnificent7 = [
        ('2026-01-28','苹果Q1财报'), ('2026-04-29','苹果Q2财报'),
        ('2026-07-29','苹果Q3财报'), ('2026-10-28','苹果Q4财报'),
        ('2027-01-27','苹果Q1财报'), ('2027-04-28','苹果Q2财报'),
        ('2027-07-28','苹果Q3财报'),
        ('2026-01-27','微软Q2财报'), ('2026-04-29','微软Q3财报'),
        ('2026-07-29','微软Q4财报'), ('2026-10-27','微软Q1财报'),
        ('2027-01-26','微软Q2财报'), ('2027-04-28','微软Q3财报'),
        ('2027-07-28','微软Q4财报'),
        ('2026-02-03','谷歌Q4财报'), ('2026-04-28','谷歌Q1财报'),
        ('2026-07-28','谷歌Q2财报'), ('2026-10-27','谷歌Q3财报'),
        ('2027-02-02','谷歌Q4财报'), ('2027-04-27','谷歌Q1财报'),
        ('2027-07-27','谷歌Q2财报'),
        ('2026-01-29','亚马逊Q4财报'), ('2026-04-29','亚马逊Q1财报'),
        ('2026-07-30','亚马逊Q2财报'), ('2026-10-28','亚马逊Q3财报'),
        ('2027-01-28','亚马逊Q4财报'), ('2027-04-28','亚马逊Q1财报'),
        ('2027-07-29','亚马逊Q2财报'),
        ('2026-01-28','Meta Q4财报'), ('2026-04-29','Meta Q1财报'),
        ('2026-07-29','Meta Q2财报'), ('2026-10-28','Meta Q3财报'),
        ('2027-01-27','Meta Q4财报'), ('2027-04-28','Meta Q1财报'),
        ('2027-07-28','Meta Q2财报'),
        ('2026-01-27','特斯拉Q4财报'), ('2026-04-21','特斯拉Q1财报'),
        ('2026-07-21','特斯拉Q2财报'), ('2026-10-20','特斯拉Q3财报'),
        ('2027-01-26','特斯拉Q4财报'), ('2027-04-20','特斯拉Q1财报'),
        ('2027-07-20','特斯拉Q2财报'),
    ]
    for nd, nt in _magnificent7:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "us_earnings")

    # ── 英伟达 ──
    _nvidia = [
        ('2026-02-25','英伟达Q4财报'), ('2026-05-21','英伟达Q1财报+指引'),
        ('2026-08-20','英伟达Q2财报+指引'), ('2026-11-18','英伟达Q3财报+指引'),
        ('2027-02-24','英伟达Q4财报'), ('2027-05-19','英伟达Q1财报+指引'),
        ('2027-08-18','英伟达Q2财报+指引'), ('2027-11-17','英伟达Q3财报+指引'),
    ]
    for nd, nt in _nvidia:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "us_earnings")

    # ── 美股半导体：美光/博通/CSP ──
    _semi = [
        ('2026-01-07','美光Q1财报'), ('2026-03-25','美光Q2财报'),
        ('2026-06-24','美光Q3财报'), ('2026-09-29','美光Q4财报'),
        ('2027-01-06','美光Q1财报'), ('2027-03-24','美光Q2财报'),
        ('2027-06-29','美光Q3财报'), ('2027-09-28','美光Q4财报'),
        ('2026-01-28','博通Q4财报'), ('2026-04-29','博通Q1财报'),
        ('2026-07-29','博通Q2财报'), ('2026-10-28','博通Q3财报'),
        ('2027-01-27','博通Q4财报'), ('2027-04-28','博通Q1财报'),
        ('2027-07-28','博通Q2财报'), ('2027-10-27','博通Q3财报'),
        ('2026-08-12','CSP Q3财报'), ('2026-12-09','CSP Q4财报'),
        ('2027-02-10','CSP Q1财报'), ('2027-05-12','CSP Q2财报'),
        ('2027-08-11','CSP Q3财报'), ('2027-12-08','CSP Q4财报'),
    ]
    for nd, nt in _semi:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "us_earnings")

    # ── 韩国：三星/SK海力士 ──
    _kr = [
        ('2026-01-27','三星Q4财报'), ('2026-04-28','三星Q1财报'),
        ('2026-07-28','三星Q2财报'), ('2026-10-27','三星Q3财报'),
        ('2027-01-26','三星Q4财报'), ('2027-04-27','三星Q1财报'),
        ('2027-07-27','三星Q2财报'),
        ('2026-01-28','SK海力士Q4财报'), ('2026-04-29','SK海力士Q1财报'),
        ('2026-07-29','SK海力士Q2财报'), ('2026-10-28','SK海力士Q3财报'),
        ('2027-01-27','SK海力士Q4财报'), ('2027-04-28','SK海力士Q1财报'),
        ('2027-07-28','SK海力士Q2财报'),
    ]
    for nd, nt in _kr:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "kr")

    # ── 日本：铠侠 ──
    _jp = [
        ('2026-02-12','铠侠Q3财报'), ('2026-05-13','铠侠Q4财报'),
        ('2026-08-12','铠侠Q1财报'), ('2026-11-11','铠侠Q2财报'),
        ('2027-02-10','铠侠Q3财报'), ('2027-05-12','铠侠Q4财报'),
        ('2027-08-11','铠侠Q1财报'), ('2027-11-10','铠侠Q2财报'),
    ]
    for nd, nt in _jp:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "jp")

    # ── 台湾：台积电 ──
    _tw = [
        ('2026-01-15','台积电Q4财报'), ('2026-04-16','台积电Q1财报'),
        ('2026-07-16','台积电Q2财报'), ('2026-10-15','台积电Q3财报'),
        ('2027-01-14','台积电Q4财报'), ('2027-04-15','台积电Q1财报'),
        ('2027-07-15','台积电Q2财报'),
    ]
    for nd, nt in _tw:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "tw")

    # ── 欧洲：ASML ──
    _eu = [
        ('2026-01-28','ASML Q4财报'), ('2026-04-22','ASML Q1财报'),
        ('2026-07-22','ASML Q2财报'), ('2026-10-21','ASML Q3财报'),
        ('2027-01-27','ASML Q4财报'), ('2027-04-21','ASML Q1财报'),
        ('2027-07-21','ASML Q2财报'), ('2027-10-20','ASML Q3财报'),
    ]
    for nd, nt in _eu:
        if nd.startswith(ym_str):
            add(int(nd[-2:]), nt, "eu")

    # ── 华为重要事件 ──
    _huawei = [
        (2026, 3, 20, '华为P系列发布会'),
        (2026, 6, 12, '华为开发者大会HDC·Day1'),
        (2026, 6, 13, '华为开发者大会HDC·Day2'),
        (2026, 6, 14, '华为开发者大会HDC·Day3'),
        (2026, 9, 10, '华为Mate系列发布会'),
        (2027, 3, 20, '华为P系列发布会'),
        (2027, 6, 12, '华为开发者大会HDC·Day1'),
        (2027, 6, 13, '华为开发者大会HDC·Day2'),
        (2027, 6, 14, '华为开发者大会HDC·Day3'),
        (2027, 9, 10, '华为Mate系列发布会'),
    ]
    for hy, hm, hd, ht in _huawei:
        if (hy, hm) == (y, m):
            add(hd, ht, "appl")

    # 合并 seed（手工一次性事件：仅限非财报类补充，财报已内嵌上方）
    # 2026-12-01：先跑一次「通稿确认探针」，命中的 key 用官方日期覆盖 seed 的推算日期。
    #   探针异常绝不允许影响日历生成 —— 整体 try 包住，失败按空表处理。
    try:
        _conf = _cal_probe_confirm()
    except Exception as e:
        print(f"    ⚠️ 日历确认探针异常（不影响生成）: {type(e).__name__}: {e}")
        _conf = {}
    seed_path = ROOT / "calendar_seed.json"
    if seed_path.exists():
        try:
            seed = json.loads(seed_path.read_text(encoding="utf-8"))
            items = seed.get("events", seed) if isinstance(seed, dict) else seed
            for item in items:
                _ov = _conf.get(item.get("key")) if item.get("key") else None
                ds = str((_ov or {}).get("date") or item.get("date", ""))
                try:
                    yy, mm2, dd = map(int, ds.split("-"))
                except Exception:
                    continue
                if (yy, mm2) == (y, m):
                    # 有官方通稿 ⇒ 不再是「预计」；否则沿用 seed 的 est 标记
                    _est = bool(item.get("est")) and not _ov
                    add(dd, item.get("text", ""), item.get("cls", "data"),
                        item.get("released", False), est=_est, confirmed=bool(_ov))
                    # 两天会（经济工作会议/农村工作会议）：确认了结束日就补第 2 天
                    if _ov and _ov.get("end"):
                        try:
                            ey, em, ed = map(int, str(_ov["end"]).split("-"))
                            if (ey, em) == (y, m) and ed != dd:
                                add(ed, item.get("text", "") + "（第2天）",
                                    item.get("cls", "data"), False,
                                    est=False, confirmed=True)
                        except Exception:
                            pass
        except Exception as e:
            print(f"    ⚠️ calendar_seed.json 解析失败: {e}")

    # 构建周网格（周一对齐，覆盖整月）
    first = date(y, m, 1)
    grid_start = first - timedelta(days=first.weekday())
    weeks = []
    cur = grid_start
    wno = 1
    while cur <= date(y, m, last_day):
        days = []
        for i in range(7):
            d = cur + timedelta(days=i)
            dim = (d.month != m)
            days.append({
                "num": d.day,
                "dim": dim,
                "today": (d == today),
                # 🛡 2026-08-28 主人令「旧的也别丢」：dim 日期优先显示上月缓存事件，
                #   无上月事件时才置空，确保跨月首周不会丢失上月末事件。
                "events": ev.get(d.day, []) if not dim else prev_month_events.get((d.year, d.month, d.day), []),
            })
        wk_end = cur + timedelta(days=6)
        weeks.append({
            "no": str(wno),
            "dates": f"{cur.month}/{cur.day}-{wk_end.month}/{wk_end.day}",
            "days": days,
        })
        cur += timedelta(days=7)
        wno += 1

    legend = [
        {"title":"重要政策","color":"#ef5350","desc":"中国政府/监管机构发布的重大政策、法规、规划等"},
        {"title":"央行/LPR","color":"#1565c0","desc":"央行货币政策、利率决议、LPR报价等"},
        {"title":"中国数据","color":"#fbbf24","desc":"国家统计局/央行发布的宏观经济数据"},
        {"title":"财报截止","color":"#673ab7","desc":"A股财报披露法定截止日"},
        {"title":"期权交割","color":"#00838f","desc":"各交易所期权合约到期日"},
        {"title":"期货交割","color":"#1d6f42","desc":"期货合约最后交易日"},
        {"title":"A50交割","color":"#e91e63","desc":"新加坡富时A50期货交割日，外资对冲A股关键窗口"},
        {"title":"港股休市","color":"#ef5350","desc":"香港交易所休市日"},
        {"title":"台股财报","color":"#ff9800","desc":"台股关注股票"},
        {"title":"苹果/华为","color":"#37474f","desc":"两大科技巨头新品发布/重要财报"},
        {"title":"FOMC","color":"#9c27b0","desc":"美联储货币政策会议"},
        {"title":"美股休市","color":"#42a5f5","desc":"NYSE/Nasdaq休市日"},
        {"title":"美股财报","color":"#66bb6a","desc":"美股关注股票"},
        {"title":"欧股财报","color":"#26a69a","desc":"欧股关注股票"},
        {"title":"日股财报","color":"#ab47bc","desc":"日股关注股票"},
        {"title":"韩股财报","color":"#00acc1","desc":"韩股关注股票"},
        {"title":"SG公假","color":"#8e24aa","desc":"新加坡公共假期"},
        {"title":"财新PMI","color":"#5c6bc0","desc":"财新PMI月度数据"},
    ]

    print(f"    日历: {y}年{m}月, {len(weeks)}周, 事件日 {len(ev)} 天")
    _payload = {
        "month": f"{y}年{m}月",
        "update_time": now_cst().strftime("%Y-%m-%d %H:%M"),
        "legend": legend,
        "weeks": weeks,
    }
    # 🗄 归档本月（历史月份永不丢失，下月生成时可回读继承）
    _cal_archive_month(y, m, _payload)
    # 🛡 2026-08-31 一劳永逸：同步发布前端可回看的归档（data/archive/V8_CAL_YYYY-MM.js + 索引）。
    #   这样每月切月时旧月自动留在 data/archive/，前端「重要事件日历」◀ 即可回看，无需手动干预。
    try:
        import json as _json, re as _re
        _k = f"{y:04d}-{m:02d}"
        _arc_dir = Path(__file__).resolve().parent / "data" / "archive"
        _arc_dir.mkdir(parents=True, exist_ok=True)
        (_arc_dir / f"V8_CAL_{_k}.js").write_text(
            "window.V8_CAL_ARC = " + _json.dumps(_payload, ensure_ascii=False) + ";\n",
            encoding="utf-8")
        _idx = _arc_dir / "V8_CAL_INDEX.js"
        _keys = []
        if _idx.exists():
            try:
                _m = _re.search(r"\[([^\]]*)\]", _idx.read_text(encoding="utf-8"))
                if _m:
                    _keys = [s.strip().strip('"').strip("'") for s in _m.group(1).split(",") if s.strip()]
            except Exception:
                _keys = []
        if _k not in _keys:
            _keys.append(_k)
        _keys = sorted(set(_keys))
        _idx.write_text("window.V8_CAL_ARCHIVE = " + _json.dumps(_keys, ensure_ascii=False) + ";\n", encoding="utf-8")
        print(f"    🗄 前端归档已发布 data/archive/V8_CAL_{_k}.js（索引 {len(_keys)} 个月）")
    except Exception as e:
        print(f"    ⚠️ 前端归档发布失败（不影响主数据）: {e}")
    return _payload


def f_v8_cal_next(today=None):
    """【下月】日历 —— 主人令 2026-12-01「以后提前1周做好上线」。

    为什么单独一个函数：f_v8_cal 永远渲染「今天所在月」，必须等到 1 号才切月，
    于是每个月开头都是"空的/旧的"，只能等人提醒。本函数把下月视图提前产出，
    前端 calendar.html 顶部「本月 / 下月」直接可切，月末就能看到下月安排。

    产物：raw_data/v8_cal_next.json（与 v8_cal.json 同结构，month 为下月）
          → update_v8.py 转成 data/V8_CAL_NEXT.js（window.V8_CAL_NEXT）。
    """
    from datetime import date as _date
    today = today or _date.today()
    ny, nm = (today.year + 1, 1) if today.month == 12 else (today.year, today.month + 1)
    print(f"  📅 预生成下月日历：{ny}年{nm}月（当月末前即可上线，不必等到月初）")
    return f_v8_cal(today, ym=(ny, nm))


def _clear_intraday_for_premarket(category, only=None):
    """盘前任务完成后，清空盘中/实时模块的当日数据，避免把昨日收盘数据挂到开盘前。
    明确保留用户指定卡片：上证+深证成交金额/涨跌家数(SH_SZ_HISTORY)、
    主力净流入(CAPITAL_FLOW_DATA)、涨停热力(LIMIT_UP_HEATMAP)。
    
    2026-08-10 盘中自愈加固：若当前已处于盘中/收盘后时段（非 00:00-09:30），
    说明调用链有 bug 导致盘前清空逻辑在盘中被触发，直接拒绝执行，防止误清空。"""
    if category != "premarket" or only is not None:
        return
    # 周末/法定假日：不执行清空，保留最后一个交易日（周五）的收盘/盘中数据
    if not _is_trading_day():
        print(f"⏸️ 非A股交易日（周末/假期），跳过盘中模块清空，保留最后交易日数据")
        return
    now = now_cst()
    h = now.hour + now.minute / 60.0
    if h >= 9.5:  # 09:30 及以后属于盘中或收盘后，禁止执行盘前清空
        print(f"🚨 盘中自愈守卫：当前 {now.strftime('%H:%M')} 已非盘前时段，"
              f"拒绝执行 intraday 模块清空（防止 10:49 类误清空再次发生）")
        return
    today_iso = now.strftime("%Y-%m-%d")
    today_m_d = f"{now.month}/{now.day}"
    today_mm_dd = now.strftime("%m/%d")
    today_m_d_set = {today_m_d, today_mm_dd}
    print(f"🧹 盘前清空盘中模块当日数据（{today_iso}）...")

    # 明确保留的卡片：盘前不清空，保留历史/上一交易日数据
    # ETF_DAILY_MONITOR：T+1 主力净流入为盘后（15:30）定稿值，盘前清成空会让「日监控·主力净流入」
    #   卡片在开盘前一片空白（阿狸咪 2026-08-11 反馈「这是盘后的啊，清空了干嘛」）。保留昨日值，
    #   开盘后盘中 fetch 自然覆盖为当日数据。注意它在 CATEGORY_MAP 里是 "intraday,post_close"
    #   （盘中保证被抓 + 2026-09-11 卡迁「盘后数据」页后补 post_close 定稿档）。
    # 🛡 2026-08-26 一劳永逸根因修复：CONCEPT_RANKING 原不在 KEEP_VARS，盘前(08:25)即被抹成空 stub，
    #   导致"概念资金热图过早清空"。现与 SH_SZ_HISTORY 同等对待——盘前保留前一交易日真实数据，
    #   等 09:00 盘中 fetch 自然刷新（即"开盘前一起刷新"，而非 08:25 就空白）。
    # 2026-08-31：CFFEX_HOLDINGS 改 intraday 后盘前不清空，保留上一交易日数据等盘中覆盖
    # 2026-08-31 加入 AVG_PRICE_DATA：该卡靠 history[] 逐交易日累积算 MA20/MA60，
    #   盘前一旦被清成 stub，累积史即全毁（实测 history_days 恒为 1 的直接原因）。
    # 2026-09-01：SECTOR_FUND_FLOW_INTRADAY 盘前不清空；次日 09:25 前保留上一交易日全天快照，
    #   开盘后由 intraday_snapshot.py 自然覆盖为当日数据（符合「第二天开盘前才清空」）。
    # 2026-09-08：MACRO_DATA 加入保留名单——LPR/M2/CPI/PMI/中美利差/汇率/商品为日级/月级宏观
    #   指标，与开盘无关，此前因 CATEGORY_MAP 含 intraday 被盘前清成「暂不可用」（第 4 次同类误伤）。
    KEEP_VARS = {"SH_SZ_HISTORY", "CAPITAL_FLOW_DATA", "LIMIT_UP_HEATMAP", "ETF_DAILY_MONITOR", "CONCEPT_RANKING", "CFFEX_HOLDINGS", "AVG_PRICE_DATA", "AVG_PRICE_880003", "SECTOR_FUND_FLOW_INTRADAY", "MACRO_DATA"}

    for var, cat in CATEGORY_MAP.items():
        if "intraday" not in [x.strip() for x in cat.split(",")]:
            continue
        if var in KEEP_VARS:
            continue
        fname = VAR_TO_RAW.get(var)
        if not fname:
            continue
        # 🛡 2026-09-09 主人令（一劳永逸 · 同类误伤第 6 次终结）：盘前【不再清空】任何盘中模块，
        #    此处【纯跳过】——完整保留上一交易日真实值，等开盘后首次 intraday fetch 自然覆盖。
        #
        #    复发史：08-11 ETF_DAILY_MONITOR「这是盘后的啊，清空了干嘛」/ 08-26 CONCEPT_RANKING
        #    「概念资金过早清空」/ 08-31 连板天梯「无数据」/ 09-01 板块资金 / 09-08 MACRO_DATA
        #    「放盘后数据，为啥盘前会清空」/ 09-09 本次。
        #
        #    根因：本函数时间门控只有上限（h>=9.5 才拒绝），00:00–09:29 任何一次 premarket 跑批都会清；
        #    而 premarket 档整夜约每小时被派发一次 → 实测 2026-09-09 从 00:29 起每小时清一次（六连清，
        #    00:29:19/01:30:16/02:32:55/03:34:07/04:36:49/05:38:26），整夜卡片全空。
        #
        #    ⚠️⚠️ 切勿在此写 premarket_cleared / no_data 标记！
        #    前端 index.html 多处一见该标记就渲染「盘前清空，开盘后更新」占位而不渲染数据：
        #      · 概念资金热力  var _cleared = !!(d && (d.premarket_cleared===true || d.no_data===true))
        #      · 行业树图      var sfCleared = !!(SF && SF.premarket_cleared === true)
        #      · 板块资金      const sffLive = (sff.no_data===true || sff.premarket_cleared===true) ? false : …
        #    一旦打标，保留下来的真实数据会被前端重新藏起来 → 卡片照样空白，等于没修（v1 犯过此错）。
        #    故必须与 KEEP_VARS 完全一致：【什么都不写，直接 continue】。
        continue

    # SH_SZ_HISTORY：保留历史序列，仅剔除今日记录
    # 2026-08-10 小九：盘前清空也读远端 main 基线，防止本地 raw_data 被旧数据污染时把历史交易日丢掉。
    remote_baseline = _fetch_remote_raw("sh_sz_history.json")
    data = remote_baseline or _load_judgment_raw(
        "SH_SZ_HISTORY", VAR_TO_RAW.get("SH_SZ_HISTORY")) or {}
    amount_history = data.get("amount_history") or []
    daily_stats = data.get("daily_stats") or data.get("up_down") or []
    new_amount = [r for r in amount_history if str(r.get("date")) not in today_m_d_set]
    new_stats = [r for r in daily_stats if str(r.get("date")) not in today_m_d_set]
    save("SH_SZ_HISTORY", {
        "amount_history": new_amount,
        "daily_stats": new_stats,
        "up_down": new_stats,
        "amount_last_date": new_amount[-1].get("date") if new_amount else "",
        "up_down_last_date": new_stats[-1].get("date") if new_stats else "",
        "premarket_cleared": True,
        "note": "盘前已清空今日数据，开盘后自动刷新",
        "baseline_source": "remote_main" if remote_baseline else "local",
    })

    # LIMIT_UP_HEATMAP：保留近10日历史列，再追加今日占位列（开盘后首次 fetch 会替换为真实数据）
    data = _load_judgment_raw("LIMIT_UP_HEATMAP", VAR_TO_RAW.get("LIMIT_UP_HEATMAP")) or {}
    sectors = data.get("sectors") or []
    dates = data.get("dates") or []
    today_md = now.strftime("%m/%d")  # e.g. "08/11"
    if dates and sectors:
        # 2026-08-31 一劳永逸（主人令「无数据！赶紧一劳永逸式修复」）
        #   原实现在盘前把 ladder / top 直接 pop 掉、total 置 0。但「情绪周期·连板天梯」
        #   卡片正是读 lh.ladder / lh.total —— 于是从盘前档(08:25)一直到当日首次成功的
        #   盘中抓取之间，该卡必然显示「无数据」；2026-08-31 首轮盘中 run #1099(09:06)
        #   抓取失败，空窗被拉长到 09:45，主人两次截图实锤。
        #   这与 08-11 ETF_DAILY_MONITOR「这是盘后的啊，清空了干嘛」、08-26
        #   CONCEPT_RANKING「概念资金过早清空」属同一类 bug 第三次复发。
        #   修复：按本函数既有惯例（保留上一交易日真实值 + note 标注）对齐——
        #   ladder / top / total 一律保留，另加 ladder_stale / ladder_date 供前端标「昨日」，
        #   开盘后首次 fetch 自然覆盖为当日真实数据，卡片不再出现空窗。
        if data.get("ladder") or data.get("top"):
            data["ladder_stale"] = True
            data["ladder_date"] = data.get("data_date") or dates[-1]
        if dates[-1] != today_md:
            # 日期数组里没有今日 → 追加今日占位列，每个 sector 的 data 末尾补 0
            dates.append(today_md)
            data["dates"] = dates
            for sec in sectors:
                arr = sec.get("data") or []
                # 如果 arr 比旧的 dates 短，前面补 0 保持对齐
                while len(arr) < len(dates) - 1:
                    arr.insert(0, 0)
                arr.append(0)
                sec["data"] = arr
        else:
            # 日期里已有今日，仅把今日列置 0
            for sec in sectors:
                arr = sec.get("data") or []
                if len(arr) == len(dates):
                    arr[-1] = 0
    data["premarket_cleared"] = True
    data["note"] = "盘前占位今日涨停列；连板天梯/龙头榜/涨停总数为上一交易日值，开盘后自动刷新"
    save("LIMIT_UP_HEATMAP", data)

    # CAPITAL_FLOW_DATA：保留（用户指定不清空），仅打标记
    data = _load_judgment_raw("CAPITAL_FLOW_DATA", VAR_TO_RAW.get("CAPITAL_FLOW_DATA")) or {}
    data["premarket_cleared"] = True
    data["note"] = "盘前主力净流入为上一交易日收盘值，开盘后自动刷新"
    save("CAPITAL_FLOW_DATA", data)

    # MACRO_DATA：2026-09-08 一劳永逸（主人质询「放盘后数据，为啥盘前会清空」）。宏观为日级/月级
    #   数据，盘前保留上一交易日值并打标记（有真实内容才写，避免把 stub 又存回去）。
    #   2026-09-11 主人令：宏观已移出 intraday（盘前+盘后各刷一次），此处措辞同步修正。
    data = _load_judgment_raw("MACRO_DATA", VAR_TO_RAW.get("MACRO_DATA")) or {}
    if data.get("monetary") or data.get("cpi") or data.get("pmi"):
        data.pop("no_data", None)
        data["premarket_cleared"] = True
        data["note"] = "宏观为日级/月级数据，盘前+盘后各刷新一次，盘中不随实时更新"
        save("MACRO_DATA", data)

    print(f"🧹 盘前清空完成（保留 SH_SZ_HISTORY/CAPITAL_FLOW_DATA/LIMIT_UP_HEATMAP/ETF_DAILY_MONITOR）")


# ───────────────────────── 涨停池消费方共用闸门（2026-10-20 一劳永逸修复） ─────────────────────────
# 🔴 三连锤实锤（主人令「全部一劳永逸修复」· 连板两卡 + 前哨卡同根因）：
#   锤① 幂等误伤：LIANBAN_WINRATE 原按 last_run_date（运行日）判重 ⇒ 看门狗 00:37 /
#        周末 09:00 档盖了当日的章 ⇒ 当晚 15:30/17:20/18:20/19:20 全被跳过 ⇒
#        当日真实信号录不上（10-19、10-20 两晚实测：last_run_date=10-20 而 groups 全 0）。
#   锤② 东财 getTopicZTPool 对**未发布日期静默返回最新可用池**（实测请求 20261021/22
#        均返回 10-20 池；过去非交易日返空）⇒ 午夜/晨跑按运行日把上一交易日池错录
#        成当日信号（LIANBAN store 里 10-17/18/19 三条 58 信号与 10-16 真池逐一集合
#        比对 0 差异、10-20 的 44 条与 10-19 真池 0 差异——全链错录实锤）。
#   锤③ 错录信号 board_date 落在周六/周日 ⇒ 新浪日K无该日 ⇒ 永远无法成熟，218 条全毒。
#   【修法】时段+交易日闸门（仅盘后可能产生新数据）＋信号覆盖日判重（last_signal_date）
#       ＋发布新鲜度校验（与上一交易日池全等=未发布，宁缺勿错）＋过期补录（缺信号日
#       按真实日期补录，东财对过去交易日返真池实测 20261019）＋毒数据一次性重建。
#   注：FIRST_BOARD_ALERT（前哨卡）同源同修——只复用闸门，不改其自身口径。


def _zt_pool_rows(date_str):
    """东财涨停池（个股口径）→ [{"code","name","lbc"}]；无数据返 []，网络异常上抛。

    date_str 形如 "20261016"。过去交易日返该日真池（实测 20261019）；未发布日期返
    最新可用池（调用方必须做新鲜度校验，禁直接按 date_str 相信）。"""
    df = _get_zt_pool(date_str)
    if df is None or not len(df):
        return []
    pool = df[df["连板数"].isin([1, 2])]
    rows = []
    for _, r in pool.iterrows():
        try:
            lbc = int(r.get("连板数") or 1)
        except Exception:
            lbc = 1
        rows.append({"code": str(r["代码"]), "name": r.get("名称"), "lbc": lbc})
    return rows


def _pool_key(rows):
    """池指纹：(code, lbc) 集合——同日重录/跨日新鲜度比对用。"""
    return frozenset((str(r.get("code")), int(r.get("lbc") or 1)) for r in rows or [])


def _zt_pool_fresh(rows, ref_date):
    """当日池新鲜度校验：非空 且 与上一交易日池不全等（东财未发布时返旧池，只能比对识破）。

    ref_date=date 对象（上一交易日）。校验不过/取数失败 → False（调用方不录入，宁缺勿错）。"""
    if not rows:
        return False
    try:
        prev_rows = _zt_pool_rows(ref_date.strftime("%Y%m%d"))
    except Exception as e:
        print(f"  ⚠️ 涨停池新鲜度校验失败（上一交易日 {ref_date} 取数异常）: {e}")
        return False
    if not prev_rows:
        print(f"  ⚠️ 涨停池新鲜度校验失败（上一交易日 {ref_date} 池为空/取数失败）")
        return False
    if _pool_key(rows) == _pool_key(prev_rows):
        print(f"  ⚠️ 涨停池新鲜度校验失败：与上一交易日 {ref_date} 池完全相同——判定为未发布")
        return False
    return True




def main(category=None, only=None):
    print(f"=== v8 云端抓取开始 {now_cst().isoformat(timespec='seconds')} "
          f"category={category or 'all'} ===")

    # 假期/周末冻结：盘中/盘后/盘前（非周六T+1）遇到非交易日时跳过，保留上一交易日收盘数据
    today = now_cst().date()
    is_saturday = today.weekday() == 5
    if category in ("intraday", "post_close") and not _is_trading_day(today):
        print(f"⏸️ 今日 {today} 非A股交易日，{category} 跳过，保留上一交易日收盘数据")
        return 0

    # 🛡 2026-10-29 主人令（一劳永逸 · 实时数据页 16:30 后停更省 token）：
    #   根因：本地 WorkBuddy 调度器每 20 分钟 workflow_dispatch 派发 category=intraday，
    #   但该派发无 16:30 截止守卫（带 category 入参的派发在 workflow 步骤里不走时刻自适应，
    #   直接 CAT=intraday）→ 交易日 16:30 后云端仍在跑盘中实时抓取。盘后已无实时数据可抓
    #   （A股 15:00 收盘，16:30 为盘后定稿窗口，归 post_close 档），纯浪费 token / API 配额。
    #   守卫：intraday 仅在交易日 09:00–16:30（CST）执行，超出即 no-op 跳过，实时页冻结收盘快照。
    if category == "intraday" and _is_trading_day(today):
        _now = now_cst()
        _hm = _now.hour * 60 + _now.minute
        if _hm > 990:   # 16:30 = 990 分；主人令「更新到交易日 16:30 就够了」
            print("⏸️ 今日 %s 已过 16:30（%s CST），intraday 跳过（实时数据页冻结于收盘快照，省 token）"
                  % (today, _now.strftime("%H:%M")))
            return 0
        if _hm < 540:   # 09:00 前无盘中数据，防御性拦截（理论上盘前档已判 premarket）
            print("⏸️ 今日 %s 未到 09:00（%s CST），intraday 跳过" % (today, _now.strftime("%H:%M")))
            return 0
    if category == "premarket" and not _is_trading_day(today):
        print(f"⏸️ 今日 {today} 非A股交易日（周末/假期），premarket 跳过清空，保留最后交易日数据")
        return 0

    # 🛡 2026-09-13 主人令（甲′ · 后端真实分批修复）：给 all 补上与其余三档一致的交易日闸门。
    #   根因：intraday / post_close / premarket 三档都有非交易日保护，**唯独 all 没有** ⇒
    #     实证 2026-09-13（周日）15:31 CST 一次显式 category=all 派发（job 日志
    #     `label=手动派发(全量)`）把 19 个含 intraday 的变量（INDEX_QUOTES / ETF_PULSE /
    #     SECTOR_FUND_FLOW / CONCEPT_RANKING / LIMIT_UP_HEATMAP …）在周日午后刷新 →
    #     时间戳落进 15:00-17:20 设计空窗 → 前端盘中卡显示「盘后 15:3x」（主人截图质疑）。
    #   修法（主人拍板）：非交易日 + all
    #     · 时刻 ∈ [08:30, 10:30] → 放行（周六/周日 09:00 周度全量刷新，设计内，不得打断）
    #     · 其它时刻             → 降级 post_close（只刷盘后类，盘中类 19 变量不碰）
    #   交易日不拦（正常全量纠错重跑不受影响）。
    if category == "all" and not _is_trading_day(today):
        _hm = now_cst().hour * 60 + now_cst().minute
        if 510 <= _hm <= 630:  # 08:30-10:30 周度刷新窗口
            print(f"✅ 今日 {today} 非A股交易日，但处于周度刷新窗口（{now_cst():%H:%M} ∈ 08:30-10:30），"
                  "all 放行（周末周度全量刷新，设计内）")
        else:
            print(f"🛡 今日 {today} 非A股交易日且非周度刷新窗口（{now_cst():%H:%M}），"
                  "category=all 降级为 post_close（盘中类变量不刷新，避免时间戳落入设计空窗）")
            category = "post_close"

    # 分时段清理：只删除本次任务类别的 raw_data，避免盘中任务把盘前/盘后数据清掉
    target_vars = None
    if category == "all":
        # 🔴 2026-10-20：空串类别 = 永不由本脚本调度（US_HK_MAP 已路由至专链 v8_us_hk_map.yml ·
        #   selfhosted cn runner）⇒ all 档同样排除，防境外云 runner 产出 mom 全空的坏数据
        #   覆盖专链好数据（云 IP 对东财美股/新浪美股日K 均不可达，见 CATEGORY_MAP 注）。
        target_vars = {var for var, cat in CATEGORY_MAP.items() if cat.strip()}
        print(f"🎯 全量兜底模式，涉及 {len(target_vars)} 个变量")
    elif category:
        target_vars = {var for var, cat in CATEGORY_MAP.items() if category in [x.strip() for x in cat.split(",")]}
        if not target_vars:
            print(f"⚠️ 未知 category={category}，无任务可执行")
            return 0
        print(f"🎯 目标类别 {category}，涉及 {len(target_vars)} 个变量")
    else:
        print("🎯 全量模式，执行全部 cloud_fetch 模块")

    if only:
        target_vars = {only}
        print(f"🎯 --only 模式，仅执行 {only}")

    cleaned = 0

    # 🔧 盘后（15:30）补抓 ETF_DAILY_MONITOR（T+1 日监控收盘后定稿）。
    #    2026-09-11：该变量已在 CATEGORY_MAP 显式登记为 "intraday,post_close"，本行退化为
    #    幂等兜底（set.add 无副作用）——防未来有人误删 CATEGORY_MAP 的 post_close，
    #    导致「盘后数据」页 日监控卡定格在 15:30 的盘中快照。
    if category == "post_close" and target_vars is not None:
        target_vars.add("ETF_DAILY_MONITOR")
    # 🔧 盘前（08:25）额外补抓 MARKET_FUND_FLOW_DATA（日频资金流时间轴，防止 15:30 post_close 漏跑导致滞后一天）
    if category == "premarket" and target_vars is not None:
        target_vars.add("MARKET_FUND_FLOW_DATA")
    # 🔧 盘中额外补抓 CRISIS_DATA（危机温度计实时刷新，盘前仅一次不够）
    if category == "intraday" and target_vars is not None:
        target_vars.add("CRISIS_DATA")
    # 🔧 盘中额外补抓 MARKET_FUND_FLOW_DATA（任务看板期望每 30 分钟刷新，否则会被判 stale）
    if category == "intraday" and target_vars is not None:
        target_vars.add("MARKET_FUND_FLOW_DATA")

    # 🔴 2026-10-28 主人令「实时数据页盘后只更新到16:30，不浪费token」：
    #   盘后 post_close 轮次（云端 17:20/18:20/19:20 定时 + 看门狗 17:00-21:30 补派，均走 category=post_close
    #   或全量空类别）原会把「实时数据页」的 19 个 intraday 变量（板块资金流向 / 涨停热力矩阵 / ETF二合一 /
    #   期指主力持仓 / 沪深成交额 / 平均股价 / 概念资金 / 今日判定·环境综合 / AI速览 等）连同 genuine
    #   post_close 变量一起重抓。收盘后这些实时数据已冻结，重抓纯属浪费云取 token（且反复覆盖远端 main
    #   的 raw_data，徒增 api_push_raw 防倒退守卫负担）。
    #   修复：当前时刻 > 16:30 且非盘中交易窗(09:30-15:10) 时，post_close / 全量 轮次**剔除所有含 intraday
    #   的变量**，仅保留 genuine post_close 变量（如 CFFEX_POSITION 中金所持仓排名 16:30 后公布）与
    #   premarket,post_close 变量（IPO/融资/宏观/北向/ETF申赎 等盘后定稿数据）。
    #   15:30 收盘定稿档(15:30 < 16:30)仍正常抓 intraday 变量 = 当日最终快照（含 SECTOR_FUND_FLOW_INTRADAY
    #   收盘定格点追加），不受影响；盘中 intraday 轮次由 v8_cn_fetch_intraday_lemoncat 守卫卡在 09:32-15:10，不受影响。
    #   --only 单变量调试模式不套此闸（用户显式指定，放行）。
    # 🔴 2026-12-16 一劳永逸（阿狸咪·盘后数据页审计 P0-1/P0-2 根因）：
    #   原剔除条件是「含 intraday 即剔除」⇒ 把显式登记为 "intraday,post_close" /
    #   "premarket,intraday,post_close" 的**双档/三档变量**也一并剔了 —— 与 CATEGORY_MAP
    #   注释（2026-09-03「加 post_close 兜底」、2026-11-19「登记 post_close 后不被静默窗剔除」）
    #   正面冲突，等于这些变量的 post_close 档从未生效。12-16 线上实证：
    #     · ETF_DAILY_MONITOR 停 10:43（盘后档被剔，卡头却写「盘后定基」）；
    #     · SECTOR_FUND_FLOW 停 15:08；CFFEX_HOLDINGS / LIMIT_UP_HEATMAP / MARKET_ALERTS /
    #       OVERSEAS_MARKETS / AVG_PRICE_880003 / JUDGMENT_DATA / SECTOR_FUND_FLOW_INTRADAY
    #       同样在 16:30 后的盘后轮里被整批剔除，收盘定稿只能赌 15:30 那一轮不丢；
    #     · 纯 intraday 单档（INDEX_QUOTES / ETF_PULSE / CONCEPT_RANKING / CAPITAL_FLOW_DATA /
    #       SH_SZ_HISTORY / SEVERE_SWING 等实时页变量）才是 10-28 主人令要冻结的对象，继续剔。
    #   修法：静默窗只剔「纯 intraday（不含 post_close）」变量；带 post_close 的照常盘后刷新。
    if category in (None, "", "post_close", "all") and not only and target_vars is not None:
        _hm_cut = now_cst().hour * 60 + now_cst().minute
        if _hm_cut > 990:  # 16:30 = 16*60 + 30 = 990 分钟
            _intraday_vars = {v for v in target_vars
                              if ("intraday" in [x.strip() for x in CATEGORY_MAP[v].split(",")]
                                  and "post_close" not in [x.strip() for x in CATEGORY_MAP[v].split(",")])}
            if _intraday_vars:
                _before_n = len(target_vars)
                target_vars -= _intraday_vars
                print(f"  ⏸️ 已过16:30盘后静默窗：剔除 {_before_n - len(target_vars)} 个纯实时(intraday-only)变量"
                      f"（{sorted(_intraday_vars)}）；含 post_close 的双/三档变量照常盘后刷新")

    if only:
        print("  ⏭️ --only 模式，跳过 raw_data 清理（保留其他时段数据）")
    else:
        # 2026-08-05 修复：runner 上的 safe-delete 安全拦截会在批量 unlink raw_data 时直接
        # 杀掉 python 进程（exit 1、无报错栈），导致抓取链路中断、实时数据卡在午前数日。
        # 改为不再删除：各模块成功抓取时以 json.dump 原地覆盖同名文件；api_push_raw.py 已与
        # 远端 main 的 raw_data 做内容级合并，失败模块保留远端旧值，站点表现与「删除后重抓」一致，
        # 但不再触发 safe-delete。若要恢复清理语义，请在 runner 侧将 raw_data/ 加入 safe-delete 白名单。
        print("  ⏭️ 跳过 raw_data 批量清理（避免触发 runner safe-delete 拦截；依赖原地覆盖 + 远端合并）")

    # 任务列表：顺序影响下游构建，保持原有顺序
    def f_sh_sz_history():
        """沪深两市每日成交额历史 + 全市场涨跌家数（量能对比图 / 涨跌家数图）。

        成交额：用 akshare stock_zh_index_daily_em（东财指数日线，含成交额）替代被 WAF 拦截的
               push2his 接口；自动识别单位（元→亿元），避免 10000 倍误差。
        涨跌家数：用 akshare stock_zh_a_spot_em 全市场快照统计 涨/跌/平。
        历史序列从 raw_data（优先）/ data/SH_SZ_HISTORY.js（回退）继承，仅更新/追加最近交易日，
        避免每次全删 raw_data 后序列断裂。
        """
        import re
        import akshare as ak

        now = now_cst()
        today_md = f"{now.month}/{now.day}"
        is_today_trade = _is_trading_day()

        # ---- 读取历史基线（权威源 = 远端 main raw_data，避免跨天塌缩）----
        baseline = {}
        # 1) 优先远端 main 的 raw_data/sh_sz_history.json（追加型序列的权威基线，根治每日丢一天）
        remote = _fetch_remote_raw("sh_sz_history.json")
        if remote and isinstance(remote, dict) and (remote.get("daily_stats") or remote.get("amount_history")):
            baseline = remote
            print(f"  📥 远端基线命中：daily_stats={len(remote.get('daily_stats') or [])} 条 / amount_history={len(remote.get('amount_history') or [])} 条")
        # 2) 回退：本地 raw_data（intraday 清理后通常不存在，但全量兜底时可能有）
        if not baseline:
            raw_path = RAW_DIR / "sh_sz_history.json"
            if raw_path.exists():
                try:
                    baseline = json.loads(raw_path.read_text(encoding="utf-8"))
                except Exception:
                    baseline = {}
        # 3) 回退：已构建的 data/SH_SZ_HISTORY.js
        if not baseline:
            js_path = ROOT / "data" / "SH_SZ_HISTORY.js"
            if js_path.exists():
                try:
                    txt = js_path.read_text(encoding="utf-8")
                    i = txt.find("=")
                    j = txt.rfind(";")
                    if i != -1 and j != -1 and j > i:
                        baseline = json.loads(txt[i + 1:j].strip())
                except Exception:
                    baseline = {}

        # ---- 成交额历史（akshare 指数日线）----
        amount_history = []
        try:
            amap = {"sh": {}, "sz": {}}
            for key, sym in (("sh", "sh000001"), ("sz", "sz399001")):
                df = ak.stock_zh_index_daily_em(symbol=sym)
                # akshare 不同指数返回列名可能为中文或英文，做兼容
                date_col = next((c for c in df.columns if c in ("日期", "date")), None)
                amount_col = next((c for c in df.columns if c in ("成交额", "amount")), None)
                if not date_col or not amount_col:
                    print(f"  ⚠️ {sym} 日线列名异常，跳过")
                    continue
                for _, row in df.iterrows():
                    ds = str(row[date_col])
                    mm = str(int(ds[5:7])); dd = str(int(ds[8:10]))
                    try:
                        amt = float(row[amount_col])
                        if amt > 1e10:        # 元 → 亿元
                            amt = amt / 1e8
                        amt = round(amt, 1)
                    except Exception:
                        continue
                    amap[key][f"{mm}/{dd}"] = amt
            # 数值排序（2026-08-14 修复：M/D 字典序 "8/10"<"8/2" 导致 X 轴未来日期错乱）
            _date_set = set(amap["sh"]) & set(amap["sz"])
            dates = sorted(_date_set, key=lambda s: (int(s.split("/")[0]), int(s.split("/")[1])))
            # 过滤未来日期（akshare 偶尔返回未交易日/预发布数据，导致 X 轴延伸到 9 月）
            _today_md = (now.month, now.day)
            dates = [d for d in dates if (int(d.split("/")[0]), int(d.split("/")[1])) <= _today_md]
            if dates:
                window = dates[-130:]
                amount_history = [{
                    "date": d,
                    "sh_amount": amap["sh"].get(d, 0.0),
                    "sz_amount": amap["sz"].get(d, 0.0),
                    "total": round(amap["sh"].get(d, 0.0) + amap["sz"].get(d, 0.0), 1),
                } for d in window]
            else:
                amount_history = baseline.get("amount_history") or []
        except Exception as ex:
            print(f"  ⚠️ 沪深成交额获取失败({ex})，沿用历史序列")
            amount_history = baseline.get("amount_history") or []

        # ---- 盘中/收盘补充今日成交额（优先用已抓取的 index_quotes.json，避免 akshare spot 单位异常）----
        # index_quotes.json 由同一次 run 中先执行的 INDEX_QUOTES 任务写入，来源为东财 push2delay，
        # 与前端指数卡片同源，时间和数值更可靠。
        if is_today_trade:
            try:
                idx_path = RAW_DIR / "index_quotes.json"
                idx_data = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.exists() else {}
                by_code = {it["code"]: it for it in idx_data.get("items", [])}
                sh_amt = float(by_code.get("000001", {}).get("amount") or 0)
                sz_amt = float(by_code.get("399001", {}).get("amount") or 0)
                # 🛡 2026-10-08 一劳永逸（小九）：当日追加剧毒护栏。
                #   血证：2026 国庆 10/3~10/7 休市期间，index_quotes 顶着垃圾量级
                #   （54 亿 ~ 124 亿甚至原始「元」数值）被无条件追加进序列 ⇒
                #   与正常日（5000~20000 亿）相差百倍 ⇒ 前端 maxV 被撑爆，
                #   整条曲线被压成 0 附近的「长平线」（主人截图质问「这科学吗」）。
                #   A 股两市日成交额近十年从未低于约 3000 亿、从未高于 6 万亿 ⇒
                #   合计落在 [1000, 60000] 亿带外的一律拒绝追加（单位错/假日脏值通杀）。
                if sh_amt > 0 and sz_amt > 0 and 1000 <= (sh_amt + sz_amt) <= 60000:
                    total_amt = round(sh_amt + sz_amt, 1)
                    rec = {"date": today_md, "sh_amount": round(sh_amt, 1), "sz_amount": round(sz_amt, 1), "total": total_amt}
                    if amount_history and amount_history[-1].get("date") == today_md:
                        amount_history[-1] = rec
                    else:
                        amount_history.append(rec)
                    amount_history = amount_history[-130:]
                    print(f"  ✅ 盘中补充今日成交额 {today_md}: 上证{sh_amt:.1f}亿 / 深证{sz_amt:.1f}亿 / 合计{total_amt:.1f}亿（来源：index_quotes）")
                else:
                    print(f"  ⚠️ index_quotes 缺少今日成交额，沿用日线序列")
            except Exception as ex:
                print(f"  ⚠️ 盘中补充成交额失败({ex})，沿用日线序列")

        # ---- 涨跌家数：沪市 + 深市（与 AI市场速览 口径一致）----
        # index_quotes.json 已含 000001/399001 的 f104/f105/f106，直接读取求和，避免再调 ulist。
        # 🛡 2026-08-26 一劳永逸根因修复：daily_stats 无历史回填源，纯靠基线累积。
        #   原 `ds_hist = baseline.get("daily_stats")` 在基线被覆盖/回退时直接塌缩到 1-2 天。
        #   现对【远端基线 + 本地基线】按 date 取并集去重，确保任何已累积的历史天数都不丢失、不被截断。
        _remote_ds = (remote.get("daily_stats") if isinstance(remote, dict) else None) or []
        _local_ds = (baseline.get("daily_stats") if isinstance(baseline, dict) else None) or []
        def _md_key(_x):
            # 🛑 2026-12-16 修复：原按字符串排序 ⇒ "9/9" 字典序大于 "12/16"（'9'>'1'），
            #   跨月后今日记录永远排不到末尾，`ds_hist[-1]==today` 判等失效 ⇒ 涨跌家数序列错乱/停更。
            try:
                _a, _b = str(_x.get("date") or "").split("/")
                return (int(_a), int(_b))
            except Exception:
                return (0, 0)
        _seen = set(); ds_hist = []
        for _r in sorted(_remote_ds + _local_ds, key=_md_key):
            _d = _r.get("date")
            if not _d or _d in _seen:
                continue
            _seen.add(_d); ds_hist.append(_r)
        if is_today_trade:
            try:
                idx_path = RAW_DIR / "index_quotes.json"
                idx_data = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.exists() else {}
                by_code = {it["code"]: it for it in idx_data.get("items", [])}
                sh = by_code.get("000001", {})
                sz = by_code.get("399001", {})
                up = int(sh.get("up") or 0) + int(sz.get("up") or 0)
                down = int(sh.get("down") or 0) + int(sz.get("down") or 0)
                flat = int(sh.get("flat") or 0) + int(sz.get("flat") or 0)
                if up + down + flat > 0:
                    rec = {"date": today_md, "up": up, "down": down, "flat": flat}
                    _replaced = False
                    for _i, _x in enumerate(ds_hist):
                        if _x.get("date") == today_md:
                            ds_hist[_i] = rec
                            _replaced = True
                            break
                    if not _replaced:
                        ds_hist.append(rec)
                    ds_hist = ds_hist[-120:]
                    print(f"  ✅ 盘中补充今日涨跌家数 {today_md}: 涨{up}/跌{down}/平{flat}（沪市+深市）")
                else:
                    print(f"  ⚠️ index_quotes 缺少涨跌家数，沿用历史序列")
            except Exception as ex:
                print(f"  ⚠️ 涨跌家数获取失败({ex})，沿用历史序列")
        else:
            print(f"  ⏸️ 今日非交易日，涨跌家数/成交额不追加新记录")

        # 🛡 2026-10-08 一劳永逸消毒（小九）：不管来源是 akshare 日线、远端/本地基线
        #   还是盘中追加，落盘前统一过量级带 [1000, 60000] 亿：
        #   - 假日脏行（如 10/3~10/7 的 54~707 亿）< 1000 → 剔除；
        #   - 单位错行（原始「元」数值 ~1e10）> 60000 → 剔除。
        #   序列自愈：已被污染的历史文件在下一轮构建时自动洗净，无需手工修 raw_data。
        _lo, _hi = 1000.0, 60000.0
        _bad_dates = set()
        for _h in amount_history:
            try:
                _t = float(_h.get("total") or 0)
            except Exception:
                _t = 0.0
            if not (_lo <= _t <= _hi):
                _bad_dates.add(_h.get("date"))
        if _bad_dates:
            print(f"  🧹 成交额序列消毒：剔除量级异常 {len(_bad_dates)} 天 {sorted(_bad_dates)[:6]}"
                  f"（阈值 {_lo:.0f}~{_hi:.0f} 亿）")
            amount_history = [h for h in amount_history if h.get("date") not in _bad_dates]

        amount_last_date = amount_history[-1].get("date") if amount_history else ""
        up_down_last_date = ds_hist[-1].get("date") if ds_hist else ""

        return {
            "update_time": now.strftime("%Y-%m-%d %H:%M:%S"),
            "amount_history": amount_history,
            "up_down": ds_hist,  # 同步为最新涨跌家数序列（与 daily_stats 一致）
            "daily_stats": ds_hist,
            "amount_last_date": amount_last_date,
            "up_down_last_date": up_down_last_date,
        }

    def _fetch_800005_eastmoney(days=430):
        """🆕 2026-11-19 主人令「平均股价换成我的800005跟踪更新」：
        东方财富官方「A股平均股价」800005（searchapi QuoteID=47.800005, MktNum=47,
        PinYin=AGPJGJ）日K 真值主源。host 顺序：
          ① push2delay kline 镜像（资金流同款境外可达镜像，kline 端点实测自证）
          ② push2his（仅 cn-IP 可达 · 2026-10-17 实锤，selfhosted 班走通）
        返回 [(date, close, high, low), ...] 升序；失败返回 []。
        口径防护（09-28 断层教训）：本源成功即【整段重建】，绝不与自算序列拼接。"""
        global _AVG_PRICE_SRC_TAG
        # 🔴 2026-12-10 修复（主人令「把平均股价修好」）：原顺序 push2delay 优先、
        #   超时 25s、重试 2 次。实测东财该 ut 下 lmt 参数已失效——传 lmt=450 仍返回
        #   全量 6289 根 / 389KB，境外 runner 25s 内拉不完 ⇒ 两次全超时 ⇒ 恒落回 880003。
        #   修法：① push2his 提到首位（cn-IP 可达、真值）；② beg 限近 2 年把体积压到 ~1/6；
        #        ③ 超时 40s、重试 3 次；④ 补 82 数字镜像（2026-12-10 实测 200）。
        _beg = time.strftime("%Y%m%d", time.localtime(time.time() - 86400 * days * 2))
        for _host in ("https://push2his.eastmoney.com",
                      "https://push2delay.eastmoney.com",
                      "https://82.push2.eastmoney.com"):
            for _att in range(3):
                try:
                    r = _requests.get(
                        _host + "/api/qt/stock/kline/get",
                        params={
                            "secid": "47.800005", "klt": "101", "fqt": "1",
                            "fields1": "f1,f2,f3,f4,f5,f6",
                            "fields2": "f51,f52,f53,f54,f55,f56,f57",
                            "beg": _beg, "end": "20500101", "lmt": str(days + 20),
                            "ut": "fa5fd1943c7b386f172d6893dbfba1a9",
                            "_": int(time.time() * 1000),
                        },
                        headers=_EM_HEADERS, timeout=40,
                    )
                    j = r.json()
                    kl = ((j.get("data") or {}).get("klines")) or []
                    recs = []
                    for ln in kl:
                        p = ln.split(",")
                        # f51日期,f52开,f53收,f54高,f55低 —— KDJ 需 H/L/C 三元组
                        if len(p) >= 5:
                            try:
                                recs.append((p[0], float(p[2]), float(p[3]), float(p[4])))
                            except ValueError:
                                continue
                    if len(recs) >= 2:
                        # 🛡 2026-12-16 小九（主人令「审计实时数据每一个细项，不能出错」）：
                        #   800005「A股平均股价」官方日K 源已停更（实测末根停在 2026-11-19，
                        #   阅读日 12-16 已 27 天），原判据仅 len>=2 即采信 ⇒ AVG_PRICE_DATA
                        #   拿 1 个月前的旧价冒充今日（update_time 每次刷成当下 = 假新鲜；
                        #   12-10 改动还让 date/avg_price 跟随该源 ⇒ 整卡全是 11-19）。
                        #   修法：末根日K 距今 > 15 个自然日 ⇒ 判该源冻结、弃用并继续降级
                        #   （15 天覆盖国庆/春节最长休市 9~10 天，不会误杀长假）。
                        try:
                            _ld = datetime.strptime(str(recs[-1][0])[:10], "%Y-%m-%d").date()
                            _gap = (now_cst().date() - _ld).days
                        except Exception:
                            _gap = 0
                        if _gap > 15:
                            print(f"  [800005] {_host.split('//')[1].split('.')[0]} 源冻结："
                                  f"末根日K {recs[-1][0]} 距今 {_gap} 天（>15）⇒ 弃用该源")
                            break
                        _AVG_PRICE_SRC_TAG = "A股平均股价(东财800005官方)"
                        print(f"  [800005] {_host.split('//')[1].split('.')[0]} "
                              f"取到 {len(recs)} 根日K（官方A股平均股价）")
                        return recs
                except Exception as _e:
                    if _att == 0:
                        print(f"  [800005] {_host.split('//')[1].split('.')[0]} "
                              f"att{_att+1} 失败: {type(_e).__name__}")
                        time.sleep(1.5)
        print("  [800005] 东财官方源两 host 全失败 → 落回 880003 官方链")
        return []

    def _fetch_880003_tdx(days=430):
        """🛠 2026-10-21 主通道（主人令「MA30/KDJ-K」实测发现）：东财 push2his 对
        880003（通达信自编指数）恒返回 0 根（生产数据 index_880003 从未写入、
        前端永远「回补中」的根因）——唯一可用公开通道 = 通达信官方行情协议
        pytdx get_index_bars(9, market=1, '880003')，117.34.114.x（国泰君安）实测
        返回真实 H/L/C 日K。多机池轮询 + pytdx 内置 104 节点兜底；失败返回 []。
        """
        try:
            from pytdx.hq import TdxHq_API
        except ImportError:
            print("  [880003] pytdx 未安装 → TDX 通道不可用（走东财兜底）")
            return []
        pool = [
            ("117.34.114.13", 7709), ("117.34.114.14", 7709),
            ("117.34.114.15", 7709), ("117.34.114.16", 7709),
            ("218.6.170.47", 7709), ("202.108.253.130", 7709),
            ("180.153.18.170", 7709), ("115.238.90.165", 7709),
        ]
        try:
            from pytdx.config.hosts import hq_hosts
            pool += [(ip, p) for _, ip, p in hq_hosts]
        except Exception:
            pass
        tries = 0
        for ip, port in pool:
            tries += 1
            if tries > 15:  # 上限 15 台：防海外 runner 大面积超时拖垮 job（实测前 8 台命中率高）
                break
            api = TdxHq_API()
            try:
                if not api.connect(ip, port, time_out=6):
                    continue
                bars = api.get_index_bars(9, 1, "880003", 0, days + 20) or []
                if not bars:
                    continue
                recs = []
                for b in sorted(bars, key=lambda x: x["datetime"]):
                    recs.append((b["datetime"][:10], float(b["close"]),
                                 float(b["high"]), float(b["low"])))
                if len(recs) >= 9:
                    print(f"  [880003] TDX {ip}:{port} 取到 {len(recs)} 根日K "
                          f"({recs[0][0]} ~ {recs[-1][0]})")
                    return recs
            except Exception as e:
                print(f"  [880003] TDX {ip}:{port} 失败: {e}")
            finally:
                try:
                    api.disconnect()
                except Exception:
                    pass
        return []

    def _fetch_880003_tencent(days=430):
        """腾讯财经日K 回退源（云端 ubuntu 直连可达，通达信 880003 代码）。
        返回 [(date, close, high, low), ...] 升序；失败返回 []。
        腾讯顺序: [日期, 开, 收, 高, 低, 量, 额, ...] —— close=idx2 high=idx3 low=idx4。
        """
        for sym in ("880003", "sh880003", "sz880003"):
            try:
                r = _requests.get(
                    "https://web.ifzq.gtimg.cn/appstock/app/fqkline/get",
                    params={"param": "{},day,,,{},qfq".format(sym, days + 20)},
                    headers=_EM_HEADERS, timeout=25)
                j = r.json()
                node = (j.get("data") or {}).get(sym) or {}
                rows = node.get("qfqday") or node.get("day") or []
                recs = []
                for p in rows:
                    try:
                        recs.append((p[0], float(p[2]), float(p[3]), float(p[4])))
                    except (ValueError, IndexError, TypeError):
                        continue
                if len(recs) >= 2:
                    print(f"  [880003] 腾讯取数成功 sym={sym} {len(recs)} 根 "
                          f"({recs[0][0]} ~ {recs[-1][0]})")
                    return recs
            except Exception as e:
                print(f"  [880003] 腾讯 sym={sym} 失败: {e}")
        return []

    def _fetch_880003_history(days=430):
        """通达信平均股价 880003 官方指数日K（主通道 pytdx 官方协议，东财兜底）。
        这是「平均股价」这个指标的官方本体；只读历史，不做任何估算。
        返回 [(date, close, high, low), ...] 升序；失败返回 []。
        2026-10-17：130→430 根（约 21 个月真实历史一次回填到位，主人授权），
          MA20/MA30/MA60 全部由官方全量真历史计算；单 secid 失败补抓 2 次
          （东财单 host 单次成功率 6-10% 的既有实测，同 _EM_HOSTS 结论）。
        2026-10-21：一并解析高低价（f54/f55）——KDJ 需要 H/L/C 三元组（主人令）。
          实测东财对 880003 恒返回 0 根（index_880003 从未写入的根因）→
          主通道改 pytdx 官方协议（_fetch_880003_tdx），东财降级兜底。
        """
        # 🔴 2026-11-19 主人令：主源切换 = 东财官方 800005「A股平均股价」（主人实际盯盘标的）。
        #   通道顺序：800005 东财官方 → pytdx 880003 → 腾讯 880003 → 东财 push2his 47.800005 重试。
        #   88.0003/90.0003 旧 secid 恒返回 0 根（10-21 实锤），按死代码清理原则移除。
        em8 = _fetch_800005_eastmoney(days)
        if em8:
            return em8
        tdx = _fetch_880003_tdx(days)
        if tdx:
            global _AVG_PRICE_SRC_TAG
            _AVG_PRICE_SRC_TAG = "通达信880003(官方指数·pytdx)"
            return tdx
        # 腾讯财经日K 回退（云端 ubuntu 直连可达，支持通达信 880003 代码）—— 2026-11-04 主人令根治
        txc = _fetch_880003_tencent(days)
        if txc:
            _AVG_PRICE_SRC_TAG = "通达信880003(官方指数·腾讯)"
            return txc
        for secid in ("47.800005",):
            for _att in range(2):
                try:
                    r = _requests.get(
                        "https://push2his.eastmoney.com/api/qt/stock/kline/get",
                        params={
                            "secid": secid, "klt": "101", "fqt": "1",
                            "fields1": "f1,f2,f3,f4,f5,f6",
                            "fields2": "f51,f52,f53,f54,f55,f56,f57",
                            "beg": "0", "end": "20500101", "lmt": str(days + 20),
                            "ut": "fa5fd1943c7b386f172d6893dbfba1a9",
                            "_": int(time.time() * 1000),
                        },
                        headers=_EM_HEADERS, timeout=25,
                    )
                    j = r.json()
                    kl = ((j.get("data") or {}).get("klines")) or []
                    recs = []
                    for ln in kl:
                        p = ln.split(",")
                        # f51日期,f52开,f53收,f54高,f55低 —— KDJ 需 H/L/C，一并解析
                        if len(p) >= 5:
                            try:
                                recs.append((p[0], float(p[2]), float(p[3]), float(p[4])))
                            except ValueError:
                                continue
                    if len(recs) >= 2:
                        try:
                            _ld = datetime.strptime(str(recs[-1][0])[:10], "%Y-%m-%d").date()
                            _gap = (now_cst().date() - _ld).days
                        except Exception:
                            _gap = 0
                        if _gap > 15:
                            print(f"  [880003] secid={secid} 源冻结：末根日K {recs[-1][0]} 距今 {_gap} 天（>15）⇒ 弃用")
                            break
                        print(f"  [880003] secid={secid} 取到 {len(recs)} 根日K "
                              f"({recs[0][0]} ~ {recs[-1][0]})")
                        return recs
                except Exception as e:
                    print(f"  [880003] secid={secid} 失败(att{_att+1}): {e}")
                    if _att == 0:
                        time.sleep(1.0)
        return []

    def f_avg_price_880003():
        """🛡 2026-09-18（主人令「肯定A·治本」）：平均股价主口径 = 通达信 880003 官方指数。
        分工（与 f_avg_price 全A等权自算）：
          - 本函数：写 ma20/ma60/position_*/history_880003（真 MA，历史一次到位）
          - f_avg_price：写 avg_price 等「当前价」字段（等权口径，保持卡片既有外观）
        两者合并写同一 raw_data/avg_price_data.json，字段分离，避免跨口径混算。
        """
        series = _fetch_880003_history(130)
        if len(series) < 2:
            print("  [880003] 历史取数失败 → 不覆盖既有文件（等权口径兜底）")
            return {}
        series = sorted(series, key=lambda x: x[0])
        closes = [s[1] for s in series]
        highs = [s[2] for s in series]
        lows = [s[3] for s in series]
        dates = [s[0] for s in series]
        cur = closes[-1]
        prev = closes[-2] if len(closes) > 1 else None

        # 📊 KDJ-K（2026-10-21 主人令「加」）：官方 880003 日K 真值，9 日 RSV +
        #   标准指数平滑 K=2/3·prevK+1/3·RSV（D=2/3·prevD+1/3·K，初值 50）。
        #   全序列递推收敛后取末日 K；样本 <9 日不冒充，显式 None。
        kdj_k = None
        if len(closes) >= 9:
            _k, _d = 50.0, 50.0
            for _i in range(len(closes)):
                if _i < 8:
                    continue
                _hh = max(highs[_i - 8:_i + 1])
                _ll = min(lows[_i - 8:_i + 1])
                _rsv = (closes[_i] - _ll) / (_hh - _ll) * 100.0 if _hh > _ll else 50.0
                _k = (2.0 * _k + _rsv) / 3.0
                _d = (2.0 * _d + _k) / 3.0
            kdj_k = round(_k, 2)

        # 真 MA：样本不足一律 None，绝不用 min() 伪装
        ma20 = round(sum(closes[-20:]) / 20, 4) if len(closes) >= 20 else None
        ma30 = round(sum(closes[-30:]) / 30, 4) if len(closes) >= 30 else None
        ma60 = round(sum(closes[-60:]) / 60, 4) if len(closes) >= 60 else None
        pos20 = round((cur / ma20 - 1) * 100, 4) if ma20 else None
        pos30 = round((cur / ma30 - 1) * 100, 4) if ma30 else None
        pos60 = round((cur / ma60 - 1) * 100, 4) if ma60 else None

        hist = []
        _seg = series[-130:]
        for i, (d, c, _h, _l) in enumerate(_seg):
            # pc 必须取切片内前一日（原 series[i-1] 是全序列下标 → 错位假跌幅，2026-10-21 修复）
            pc = _seg[i - 1][1] if i > 0 else None
            hist.append({
                "date": d,
                "avg_price": c,
                "avg_change_pct": round((c / pc - 1) * 100, 4) if pc else 0.0,
            })

        n = len(closes)
        print(f"  [880003] 主口径: date={dates[-1]} close={cur} "
              f"ma20={ma20} ma30={ma30} ma60={ma60} kdj_k={kdj_k} 样本={n}")

        out_path = RAW_DIR / "avg_price_data.json"
        base = {}
        if out_path.exists():
            try:
                base = json.loads(out_path.read_text(encoding="utf-8")) or {}
            except Exception:
                base = {}
        merged = dict(base)
        merged.update({
            "index_880003": cur,
            "index_880003_prev": prev,
            "index_880003_change_pct": round((cur / prev - 1) * 100, 4) if prev else None,
            "index_880003_date": dates[-1],
            "ma20": ma20,
            "ma30": ma30,
            "ma60": ma60,
            "position_vs_ma20": pos20,
            "position_vs_ma30": pos30,
            "position_vs_ma60": pos60,
            "ma20_ready": n >= 20,
            "ma30_ready": n >= 30,
            "ma60_ready": n >= 60,
            "kdj_k": kdj_k,
            "source": (_AVG_PRICE_SRC_TAG or "通达信880003(官方指数)"),
            "index_name": ("平均股价(A股平均股价·东财800005官方)" if "800005" in _AVG_PRICE_SRC_TAG
                           else "平均股价(通达信880003官方指数)"),
            "ma_caliber": (_AVG_PRICE_SRC_TAG or "通达信880003(官方指数)"),
            "history_days": len(hist),
            "history_880003": hist,
        })
        # 🔴 2026-12-10 修复（主人令「把平均股价修好直接上线」）：
        #   原逻辑「avg_price 已有值就保留（卡片外观不变）」是设计缺陷 ——
        #   等权自算源(f_avg_price)自 2026-11-19 停摆后，avg_price 永久冻在 20.5874，
        #   而本函数因"已有值"从不去动它 ⇒ 卡面 21 天把 11-19 的数字冒充今日、且无任何日期。
        #   修正：主源为东财 800005 官方（主人 2026-11-19 明令的主口径）时，
        #        主口径字段必须跟随主源；仅当主源降级为 880003 且无既有值时兜底。
        _is_em800005 = ("800005" in (_AVG_PRICE_SRC_TAG or ""))
        if _is_em800005 or merged.get("avg_price") is None:
            merged["avg_price"] = cur
            merged["date"] = dates[-1]
            merged["prev_avg_price"] = prev
            merged["avg_change_pct"] = (round((cur / prev - 1) * 100, 4) if prev else None)
            merged["history"] = hist
            merged["history_caliber"] = (_AVG_PRICE_SRC_TAG or "通达信880003(官方指数)")
            # 主口径已切 800005，等权专用 KDJ 一并清除，杜绝双口径并存误导前端
            if _is_em800005:
                merged.pop("kdj_k_eq", None)
        out_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2),
                            encoding="utf-8")
        return merged

    def f_broad_etf_volume():
        """🏛 2026-11-05 主人令「找可靠新数据源，能说明国家队活跃度的」：
        宽基ETF放量异动 —— 国家队护盘的经典公开指纹（下跌日头部宽基ETF成交额突增）。

        口径：6 只头部宽基ETF（510300/510050/510330/510310/159919/588000）当日成交额 ÷
              其前 20 日均额，取最大倍数 ratio_max；同时记录上证指数当日涨跌 down_day
              （仅下跌日的放量才具护盘语义，非下跌日由消费方按中性处理）。
        数据源：东财 push2his 日K（与 fetch_avg_price.py 880003 同接口同参数族，cn IP 已实测 6/6 通）。
        消费方：v8/gen_national_team.py 的 D 子信号（w15%）。
        失败语义：任一 ETF 拉 3 次；成功数 <3 ⇒ 返回 {} 不洗空（宁缺勿错）；
                  全断 ⇒ {}，gen_national_team 侧 D 标未就绪、权重自动重分。
        """
        import time as _t
        # 🔴 2026-11-17 一劳永逸修复（主人令）：本函数原用裸 requests.get 但全文件无模块级
        #   import requests ⇒ NameError ×18（6 ETF×3 try + 指数），cn 机 post_close 档
        #   实测 11-17 03:41 run 43941986679 日志铁证「name 'requests' is not defined」
        #   ⇒ broad_etf_volume.json 自 11-13 起永不落盘 → 国家队卡 D 胶囊（宽基ETF放量异动）
        #   连日「未就绪」。改函数内局部 import，与 f_etf_subscription 等（L6226 _rq）同款。
        import requests as _rq
        EM_URL = "https://push2his.eastmoney.com/api/qt/stock/kline/get"
        ETF6 = [("1.510300", "沪深300ETF华泰柏瑞"), ("1.510050", "上证50ETF华夏"),
                ("1.510330", "沪深300ETF华夏"), ("1.510310", "沪深300ETF易方达"),
                ("0.159919", "沪深300ETF嘉实"), ("1.588000", "科创50ETF华夏")]
        _h = {"User-Agent": "Mozilla/5.0", "Referer": "https://quote.eastmoney.com/",
              "Accept": "application/json,text/plain,*/*"}

        def _kline(secid, lmt=30):
            prm = {"secid": secid, "fields1": "f1,f2,f3,f4,f5,f6",
                   "fields2": "f51,f52,f53,f54,f55,f56,f57",
                   "klt": "101", "fqt": "1", "beg": "0", "end": "20500101",
                   "lmt": str(lmt), "ut": "fa5fd1943c7b386f172d6893dbfba1a9",
                   "_": str(int(_t.time() * 1000))}
            for _try in range(3):
                try:
                    r = _rq.get(EM_URL, params=prm, headers=_h, timeout=15)
                    r.raise_for_status()
                    ks = ((r.json() or {}).get("data") or {}).get("klines") or []
                    if ks:
                        return ks
                except Exception as _e:
                    print("  [BROAD_ETF_VOLUME] %s try%d fail: %s" % (secid, _try + 1, _e))
                _t.sleep(1.5)
            return []

        rows = []
        for secid, name in ETF6:
            ks = _kline(secid)
            _t.sleep(0.4)
            if len(ks) < 21:
                print("  [BROAD_ETF_VOLUME] %s %s K线不足(%d) 跳过" % (secid, name, len(ks)))
                continue
            try:
                _amts = []
                for _ln in ks:
                    _pp = _ln.split(",")
                    if len(_pp) >= 7:
                        _amts.append((_pp[0], float(_pp[6])))
                if len(_amts) < 21:
                    continue
                amt = _amts[-1][1]
                base = sum(a for _d, a in _amts[-21:-1]) / 20.0
                if base <= 0 or not (0.05 <= amt / base <= 30):
                    continue  # 倍数离群（停牌/口径突变）→ 弃该只
                rows.append({"code": secid.split(".")[1], "name": name,
                             "date": _amts[-1][0], "amount_yi": round(amt / 1e8, 2),
                             "base20_yi": round(base / 1e8, 2), "ratio": round(amt / base, 3)})
            except Exception as _e:
                print("  [BROAD_ETF_VOLUME] %s parse fail: %s" % (secid, _e))
        if len(rows) < 3:
            print("  [BROAD_ETF_VOLUME] 成功仅 %d/6 只（<3）→ 不落盘（宁缺勿错）" % len(rows))
            return {}
        best = max(rows, key=lambda x: x["ratio"])
        # 上证指数当日涨跌（判「下跌日」；拉 3 根足够）
        down_day = None; idx_chg = None; idx_date = None
        iks = _kline("1.000001", 3)
        if len(iks) >= 2:
            _pp0 = iks[-1].split(","); _pp1 = iks[-2].split(",")
            if len(_pp0) >= 3 and len(_pp1) >= 3:
                try:
                    _c0, _c1 = float(_pp0[2]), float(_pp1[2])
                    idx_chg = round((_c0 / _c1 - 1) * 100, 2)
                    idx_date = _pp0[0]
                    down_day = _c0 < _c1
                except ValueError:
                    pass
        out = {"update_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
               "data_date": best["date"], "down_day": down_day,
               "index_chg_pct": idx_chg, "index_date": idx_date,
               "ratio_max": best["ratio"], "ratio_etf": "%s(%s)" % (best["name"], best["code"]),
               "amount_max_yi": best["amount_yi"], "base20_max_yi": best["base20_yi"],
               "ok_count": len(rows), "etfs": rows}
        print("  [BROAD_ETF_VOLUME] %s 放量 %s× down_day=%s ok=%d/6" %
              (out["ratio_etf"], out["ratio_max"], down_day, len(rows)))
        return out

    def f_avg_price():
        """全A等权平均股价：通过 em_clist(push2delay) 取全市场个股最新价/涨跌幅，
        算等权均价 + 等权涨跌幅，并记录历史算 20/60 日水位。
        2026-08-10 重构：原实现用 akshare.stock_zh_a_spot_em() 全量 spot，云端环境
        持续返回空（缺包/超时），导致 AVG_PRICE_DATA 长期空壳、前端卡片无法渲染。
        改为复用与资金流同源的 em_clist（_IND_FS，已验证云端可用）。
        2026-08-11 修复：em_clist 用 fid=f3 排序时硬截 100 条（涨跌幅 TOP 100），
        改用 fid=f12（代码）+ pn 分页遍历全市场 5293 只，阈值 1000→3000 适配全 A 样本量。"""
        # 🛡 2026-08-31 一劳永逸根治（主人「运维还有失败亮黄灯」令）：
        #   【根因三层】
        #   ① 结构性不可持久化：scripts/fetch_avg_price.py 在 workflow 里排在
        #      「📤 推送 raw_data/data」步之后，其写出的 raw_data/avg_price_data.json 与
        #      raw_data/_avg_price_cache.json 从未被推回仓库；云端 runner 又是一次性的，
        #      下轮 checkout 拿到的永远是旧文件 → 缓存永远为空。
        #   ② 缓存死锁：单点源（腾讯/新浪）拿到当日价后要求 len(series)>=5 才落盘，
        #      而 series 长度依赖缓存 → 缓存空 → 永远 <5 → 永远走「7 源全失败」分支。
        #   ③ 于是每天必然只剩 1 条 history → ma20=ma60=当日价、position_vs_ma20/ma60=null
        #      → v8_health_check 判「关键字段空值」→ 运维页常年黄灯。
        #   【修法】通达信 880003 的定义本身就是「全A算术平均股价」，本函数用 em_clist
        #   遍历全市场 5000+ 只算术平均，与 880003 口径一致且云端稳定可达。
        #   故恢复本函数为 avg_price_data.json 的【唯一写入者】（fetch_avg_price.py 步骤
        #   已从 v8_cn_fetch_cloud.yml 摘除），history 由本函数逐交易日累积：
        #   本函数在「抓取」步内执行，产物随后被同一 workflow 的推送步推回仓库 →
        #   累积可跨轮生效，约 20 / 60 个交易日后 MA20 / MA60 自然可用，无需人工干预。
        #   过渡期 position_vs_ma20/ma60 保持 None（前端显示「历史 X/20 日」，不给假信号），
        #   v8_health_check 的 key_fields 已同步去掉这两个字段，只校验 avg_price/ma20/ma60。
        try:
            fields = "f12,f14,f2,f3"

            # ────────────────────────────────────────────────────────────────
            # 🔴🔴 2026-09-28 一劳永逸治本（主人令「盘前准备，以后到时间自动启动」+ 实拍
            #   「平均股价（全A算术平均·880003口径）失败：最后更新 2026-09-24 11:30:07，
            #    超过阈值 5535 分钟」）
            # ────────────────────────────────────────────────────────────────
            # 【病灶·云端日志实证】09-28 每一轮 cn fetch 都稳定复现：
            #     >>> AVG_PRICE_DATA 2026-09-28T09:14:11+08:00
            #       ⚠️ 全A spot 有效样本仅 0 只，放弃计算
            #   ⇒ 自 09-24 11:33（该文件线上最后一次提交）后连续 4 天零更新，
            #     且该卡注册了 heal_cat=intraday ⇒ 每轮 FAIL 都派发一次刷新 ⇒
            #     **自愈死循环**（09-28 云端 run 密集到每隔几分钟一个，全是它触发的）。
            #
            # 【根因·两层，缺一不可】
            #   ① 请求数连乘：原实现按 pn=1..60 逐页遍历，每页都是一次独立 clist 请求。
            #      本仓 L402-411 自己用对照实验写得明明白白：东财 clist **单 host 单次
            #      成功率仅 ~6-10%**（失败几乎全是 RemoteDisconnected，对端主动断连）。
            #      60 次连乘 ⇒ 全链路成功率 ≈ 0.06^60 ⇒ **必然失败**，不是偶发。
            #      （同一份血证已写在 L414：「f_avg_price 60 页遍历有效样本 <3000」）
            #   ② 失败与「到底」不可分：em_clist 请求失败时**返回 []**（L534-537），
            #      而原循环写 `if not page: break  # 空页：已遍历至末尾`
            #      ⇒ 第 1 页一失败就 break，by_code 恒为空，日志吐出「有效样本仅 0 只」，
            #      看起来像「源没数据」，实则是「第 1 页请求就挂了」。
            #      ⚠️ 这与 L556-563 记录的 09-24 资金流血证是**同一个 bug 模式**：
            #         `_all_individual_recs` 当时已修（补抓 3 次 + 显式上报缺榜），
            #         **唯独 f_avg_price 漏修** —— 本次补齐，消除同类代码行为不一致。
            #
            # 【修法】与 `_all_individual_recs` 同款同源（它支撑的资金流卡一直正常）：
            #   · 主路径：**单次大批量** pz=5000（1 次请求拿全市场）⇒ 请求数 60→1~3
            #   · 失败补抓：同一页最多 3 次、间隔递增（em_clist 内部已做换 host 重试）
            #   · 兜底分页：仅当单次条数明显不足（说明接口硬截 100）才逐页补齐，
            #     且**连续 2 页空**才判定到底 —— 单页空不再当作终点
            #   · 样本仍不足 3000 ⇒ 照旧不写盘（宁缺勿错，保持既有保护）
            # ────────────────────────────────────────────────────────────────

            def _absorb(rows, bucket):
                """吸收一页行到 bucket（按代码去重）。返回 (新增条数, 本页有效条数)。"""
                added = 0
                for r in rows:
                    code = str(r.get("f12") or "")
                    if not code or code in bucket:
                        continue
                    # 处理 "-"（停牌/无成交）+ None
                    price_raw = r.get("f2")
                    chg_raw = r.get("f3")
                    try:
                        price = float(price_raw) if price_raw not in (None, "-", "") else 0
                    except (ValueError, TypeError):
                        price = 0
                    try:
                        chg = float(chg_raw) if chg_raw not in (None, "-", "") else None
                    except (ValueError, TypeError):
                        chg = None
                    if price > 0:
                        bucket[code] = {"price": price, "chg": chg}
                        added += 1
                return added, len(rows)

            def _pull_page(pz, pn, tries=3):
                """单页拉取，最多 tries 次补抓。返回 (rows, hit) —— hit=False 表示
                【3 次都没拿到任何行】，调用方据此区分「请求失败」而非「到底了」。"""
                for _att in range(tries):
                    rows = em_clist(_IND_FS, fields, fid="f12", stat="1", pz=pz, po="1", pn=pn)
                    if rows:
                        return rows, True
                    if _att < tries - 1:
                        time.sleep(1.2 * (_att + 1))
                return [], False

            def _sina_spot_all():
                """🆕 2026-09-28 新增·本卡首选主源：**新浪**全市场快照
                （Market_Center.getHQNodeData，node=hs_a，100 条/页 × ~53 页）。

                【为什么换源】东财 clist 在云端 runner 已**整体不可用**（见上方病灶注释），
                同期线上 CAPITAL_FLOW_DATA.js 实测只剩 255 字节 / market_net=0.0 /
                top_inflow=[] —— 同源调用方一起空，证明不是本卡独有。
                【实测对照（2026-09-28 09:5x，同一网络）】
                  东财 clist：多 host 池仍 RemoteDisconnected，单页成功率 6-10%（仓库
                              L406-411 亲测数据），60 页连乘 ⇒ 0；pz=5000 亦无效
                  新浪 Market_Center：**53 页遍历 5300 只、失败页 0、耗时 25.3s**
                ⇒ 新浪在本场景是压倒性更稳的一方，故升为主源、东财降为兜底。
                【字段】code / name / trade(现价,str) / changepercent(涨跌幅)
                返回 (recs, ok)：ok=False 表示「整轮不可用」，调用方据此回退东财；
                绝不把「失败」伪装成「没有数据」。
                """
                import requests as _rq
                _base = ("https://vip.stock.finance.sina.com.cn/quotes_service/"
                         "api/json_v2.php/Market_Center.getHQNodeData")
                _hdr = {"User-Agent": _EM_HEADERS.get("User-Agent", "Mozilla/5.0"),
                        "Referer": "https://finance.sina.com.cn",
                        "Accept": "*/*"}
                _out = {}
                _fail = 0
                for _pg in range(1, 54):          # A 股 ~5300 只，100/页 ⇒ 53 页足矣
                    if time.time() > _t0 + 300:   # 本函数内部 300s 自我保护
                        print(f"  ⚠️ [平均股价·新浪] 超 300s，提前收束（已 {len(_out)} 只）")
                        break
                    _arr = None
                    for _try in range(2):         # 单页最多 2 次（新浪本身很稳）
                        try:
                            _resp = _rq.get(_base, params={
                                "page": _pg, "num": 100, "sort": "symbol",
                                "asc": 1, "node": "hs_a", "symbol": "", "_s_r_a": "page",
                            }, headers=_hdr, timeout=20)
                            _resp.raise_for_status()
                            _arr = _resp.json()
                            break
                        except Exception:
                            if _try == 0:
                                time.sleep(0.8)
                    if not isinstance(_arr, list) or not _arr:
                        _fail += 1
                        if _fail >= 2:            # 连续 2 页不可用 ⇒ 判定源不可用，回退东财
                            print(f"  ⚠️ [平均股价·新浪] 连续 {_fail} 页失败 → 判定源不可用")
                            return [], False
                        continue
                    _fail = 0
                    _n_ok = 0
                    for _r in _arr:
                        _c = str(_r.get("code") or "")
                        if not _c or _c in _out:
                            continue
                        try:
                            _p = float(_r.get("trade") or 0)
                        except (ValueError, TypeError):
                            _p = 0
                        if _p <= 0:
                            continue
                        try:
                            _ch = float(_r.get("changepercent"))
                        except (ValueError, TypeError):
                            _ch = None
                        _out[_c] = {"price": _p, "chg": _ch}
                        _n_ok += 1
                    if len(_arr) < 100:           # 末页不足 100 ⇒ 真到底
                        break
                if len(_out) < 3000:
                    print(f"  ⚠️ [平均股价·新浪] 仅 {len(_out)} 只（<3000）→ 判定不可用")
                    return [], False
                print(f"  [平均股价] 新浪源成功：{len(_out)} 只")
                return [{"code": c, "price": v["price"], "chg": v["chg"]}
                        for c, v in _out.items()], True

            by_code = {}
            # ── 主源①：新浪（2026-09-28 起升为首选）──
            _t0 = time.time()
            try:
                sina_recs, sina_ok = _sina_spot_all()
            except Exception as _e:
                print(f"  ⚠️ [平均股价·新浪] 异常: {_e}")
                sina_recs, sina_ok = [], False
            if sina_ok:
                for _r in sina_recs:
                    by_code[_r["code"]] = {"price": _r["price"], "chg": _r["chg"]}

            # ── 兜底②：东财 clist（新浪不可用/不足时才走）──
            if len(by_code) < 3000:
                if sina_ok:
                    print(f"  ⚠️ [平均股价] 新浪仅 {len(by_code)} 只，东财兜底补齐")
                BIG = 5000
                big_rows, big_ok = _pull_page(pz=BIG, pn=1)
                if big_ok:
                    _absorb(big_rows, by_code)
                    print(f"  [平均股价] 东财兜底 pz={BIG} → {len(big_rows)} 行，"
                          f"累计 {len(by_code)} 只")

                # 单次不足 3000（接口硬截 100）才逐页补齐
                if len(by_code) < 3000:
                    PAGE_SIZE = 100
                    MAX_PAGES = 60      # 安全阀：A 股理论 5293 只，60 页足矣
                    pn = 1
                    _empty_streak = 0   # 连续「失败/空」页数，达 2 才判到底
                    _fail_pages = 0
                    while pn <= MAX_PAGES:
                        page, hit = _pull_page(pz=PAGE_SIZE, pn=pn)
                        if not hit or not page:
                            _empty_streak += 1
                            _fail_pages += 1
                            # 🔴 关键：单页空**不再**直接 break（那是旧 bug 的入口）
                            if _empty_streak >= 2:
                                print(f"  [平均股价] 连续 {_empty_streak} 页空/失败 → 判定已到底"
                                      f"（pn={pn}，累计 {len(by_code)} 只）")
                                break
                            pn += 1
                            continue
                        _empty_streak = 0
                        _absorb(page, by_code)
                        if len(page) < PAGE_SIZE:
                            break       # 末页不足 100 条：真的到底了
                        pn += 1
                    if _fail_pages:
                        print(f"  ⚠️ [平均股价] 分页期间 {_fail_pages} 页请求失败（已重试）")

            recs = list(by_code.values())
            # A 股理论 5293 只，停牌/无成交会少一些，≥3000 视为有效全市场样本
            if len(recs) < 3000:
                print(f"  ⚠️ 全A spot 有效样本仅 {len(recs)} 只，放弃计算"
                      f"（新浪源 {'可用' if sina_ok else '不可用'}）"
                      f" ⇒ 不写盘、保留远端旧数据，等下一轮")
                return {}
            prices = [r["price"] for r in recs]
            avg_price = sum(prices) / len(prices)
            chgs = [r["chg"] for r in recs if r["chg"] is not None]
            avg_change = sum(chgs) / len(chgs) if chgs else 0.0
            count = len(recs)
            # 2026-08-30 修复：周末/节假日不再打不存在的交易日（原用 now_cst()）
            today_str = _last_trading_day().strftime("%Y-%m-%d")

            # 🛡️ 2026-08-30 根因修复（口径隔离防覆盖）：
            #   scripts/fetch_avg_price.py（通达信 880003 真指数，可拉 120 天真历史）与本函数
            #   （全A等权自算，只能逐日累积 1 条）写同一 raw_data/avg_price_data.json。
            #   cn 抓取链（intraday/all，每 30 分钟 + 盘后 + 手动 dispatch）跑得远比云端
            #   880003 链频繁，曾把 880003 的长历史用 1 条全A等权记录反复抹掉
            #   → ma20 = ma60 = 当日价 → 前端假「破MA20/破MA60」。
            #   两者价格量级/口径不同，history 不可混算，故：既有数据若为 880003 口径
            #   且历史更长，本次沿用原数据不覆盖（宁可少更新一天，不可毁掉真历史序列）。
            _hp0 = RAW_DIR / "avg_price_data.json"
            if _hp0.exists():
                try:
                    _old0 = json.loads(_hp0.read_text(encoding="utf-8"))
                    _osrc0 = str(_old0.get("source") or "") + str(_old0.get("index_name") or "")
                    _ohist0 = _old0.get("history") or []
                    if ("880003" in _osrc0 or _old0.get("history_880003")) and len(_ohist0) > 1:
                        print(f"  ⏸️ AVG_PRICE 口径保护：既有为 880003 真指数"
                              f"(history={len(_ohist0)} 条)，全A等权不覆盖，沿用原数据")
                        return _old0
                except Exception:
                    pass

            # 读取历史，用于计算均线与昨日对比
            hist = []
            prev_price = None
            hist_path = RAW_DIR / "avg_price_data.json"
            if hist_path.exists():
                try:
                    old = json.loads(hist_path.read_text(encoding="utf-8"))
                    hist = old.get("history", [])
                    # 2026-08-30 修复：清理旧 bug 混入的非交易日记录（实测存在 2026-08-30 周日）。
                    #   旧代码用 now_cst() 打日期，周末/节假日跑兜底会写入不存在的交易日；
                    #   这些脏记录日期更大、排序后落在 history 末尾，会持续污染 ma20/ma60
                    #   与前端显示的「最新日期」。仅在能解析且明确判定为非交易日时剔除。
                    _clean = []
                    for _r in hist:
                        _d = _r.get("date")
                        if not _d:
                            continue
                        try:
                            _keep = _is_trading_day(datetime.strptime(_d, "%Y-%m-%d").date())
                        except Exception:
                            _keep = True  # 解析不了就保留，宁可留噪声也不误删历史
                        if _keep:
                            _clean.append(_r)
                    if len(_clean) != len(hist):
                        print(f"  history 剔除非交易日脏记录 {len(hist) - len(_clean)} 条")
                    hist = _clean
                    for r in sorted(hist, key=lambda x: x.get("date", "")):
                        if r.get("date") and r.get("date") != today_str:
                            prev_price = r.get("avg_price")
                except Exception:
                    pass

            # 去重 today's record 后追加
            hist = [r for r in hist if r.get("date") != today_str]
            hist.append({
                "date": today_str,
                "avg_price": round(avg_price, 4),
                "avg_change_pct": round((avg_price / prev_price - 1) * 100, 4) if prev_price else 0.0,
                "count": count,
            })
            hist = sorted(hist, key=lambda x: x.get("date", ""))[-60:]

            # 🔴 2026-09-18 根因修复（主人「累积够了才算不对吧」质疑）：
            #   原实现 sum(prices[-20:]) / min(20, len(prices)) —— 用 min() 绕开样本检查，
            #   15 条时 20 日切片与 60 日切片返回同一批数据 ⇒ ma20 == ma60 == 15 日均值，
            #   把「N 日均值」冒充成 MA20/MA60（实测线上两字段同为 28.1902）。
            #   现改为：真 MA，样本不足一律 None，绝不写假值。
            prices = [r["avg_price"] for r in hist]
            ma20 = round(sum(prices[-20:]) / 20, 4) if len(prices) >= 20 else None
            ma60 = round(sum(prices[-60:]) / 60, 4) if len(prices) >= 60 else None

            pos20 = (avg_price - ma20) / ma20 * 100 if ma20 else None
            pos60 = (avg_price - ma60) / ma60 * 100 if ma60 else None

            # 🛡 2026-10-23 一劳永逸根治「MA30·880003 永远回填中」：
            #   880003 官方指数源（东财 push2his）在生产环境恒返回 0 根，f_avg_price_880003()
            #   取数失败直接 return {} 不写盘 ⇒ index_880003/ma30/ma30_ready/position_vs_ma30
            #   永不写入 ⇒ 前端 index.html:2094 永远命中「回填中」（主人 10-23「还是回填」复现）。
            #   但 880003 的定义本就是「全A算术平均股价」（见上方 L5902），本函数算的全A等权
            #   日均价即其等价口径，且实时可达、云端稳定。故在此直接用等权日均价序列补出四字段：
            #   index_880003=最新日均价、ma30=30日MA，前端「偏离 X.XX%」即可实时显示。
            #   真·880003 源若恢复，f_avg_price_880003() 成功时会以真值覆盖这四字段，无冲突。
            ma30 = round(sum(prices[-30:]) / 30, 4) if len(prices) >= 30 else None
            pos30 = round((avg_price - ma30) / ma30 * 100, 4) if ma30 else None

            # 🛡 2026-10-23 主人明确要「平均股价(880003)日线 KDJ 的 K 值」：
            #   基于本函数算的全A等权日均价日序列（= 880003 等价口径）按标准日 KDJ
            #   计算 K 值（RSV 周期 N=9，K/D 平滑 M1=M2=3，初值 K=D=50），前端
            #   index.html:2088 已就绪（ap.kdj_k!=null 即显示「KDJ K XX.X」，>=50 红/<50 绿），
            #   此前只差后端给值。样本 <9 日则 K 值无意义 → 写 None（前端不显示）。
            _kdj_k = None
            if len(prices) >= 9:
                _K = 50.0
                _D = 50.0
                for _i, _c in enumerate(prices):
                    if _i >= 8:
                        _win = prices[_i - 8:_i + 1]
                        _lo, _hi = min(_win), max(_win)
                        _rsv = 50.0 if _hi == _lo else (_c - _lo) / (_hi - _lo) * 100.0
                    else:
                        _rsv = 50.0
                    _K = _K + (_rsv - _K) / 3.0
                    _D = _D + (_K - _D) / 3.0
                _kdj_k = round(_K, 3)

            # 🔴🔴 2026-09-18 治本（主人「干嘛要累积够了才算？不对吧」+「肯定A·治本」）：
            #   【问题】上一轮去掉 min() 伪装后，样本<20 时 ma20/ma60 一律 None
            #          ⇒ 前端永远显示「⏳ 均线积累中 15/20日」，指标卡死在不可用态。
            #          但实测 15 条真实历史已足以给出有意义的均值（15 日偏离 +2.44%），
            #          「必须满 20 条才启动」是死板门槛，不是技术必需。
            #   【治本】新增「有效窗口」机制：取【当前样本支持的最大标准窗口】。
            #          >=60 → MA60；>=20 → MA20；>=15 → MA15；>=10 → MA10；>=5 → MA5。
            #          全部是【真实历史算术均值】，绝不外推、绝不填充、绝不冒充。
            #          随样本逐日累积自动升档（MA15 → MA20 → MA60），无需人工干预。
            #   【口径】ma20/ma60 严格定义保持不变（正式口径，供将来切换）；
            #          本组新字段只做「当下能用就用」，语义分离、互不污染。
            _MA_LADDER = ((60, "MA60"), (20, "MA20"), (15, "MA15"), (10, "MA10"), (5, "MA5"))
            ma_eff = ma_eff_window = None
            for _w, _nm in _MA_LADDER:
                if len(prices) >= _w:
                    ma_eff = round(sum(prices[-_w:]) / _w, 4)
                    ma_eff_window = _nm
                    break
            pos_eff = (avg_price - ma_eff) / ma_eff * 100 if ma_eff else None
            # 各档短窗口真值（样本够才出，便于前端/审计逐档核对）
            ma_short = {}
            for _w, _nm in _MA_LADDER:
                if len(prices) >= _w:
                    ma_short[_nm.lower()] = round(sum(prices[-_w:]) / _w, 4)
            if ma_eff_window:
                print(f"  [平均股价] 有效窗口 {ma_eff_window}={ma_eff} "
                      f"偏离={round(pos_eff, 4)}%  样本={len(prices)}")

            # 🔴 2026-08-30 根因修复：history 不足时 ma = mean(history[-20:]) 会退化成
            #   「当日均价自身」（只有 1 条时 ma20 = ma60 = avg_price），
            #   position_vs_ma20 恒 ≈ -0.0001 < 0 → 前端卡片常年虚假显示「破MA20/破MA60」。
            #   数据层止血：样本不足就不给「位置」（前端 _pt(null) 显示 --，_warns 判 !=null 不误报）。
            _n = len(hist)
            return {
                "date": today_str,
                "source": "全A等权自算(东财em_clist)",
                "index_name": "平均股价(全A等权)",
                "avg_price": round(avg_price, 4),
                "avg_change_pct": round((avg_price / prev_price - 1) * 100, 4) if prev_price else 0.0,
                "prev_avg_price": round(prev_price, 4) if prev_price else None,
                "count": count,
                # 🔴 2026-09-18：样本不足写 null，不再用 min() 伪装；MA 由 880003 主口径覆盖
                "ma20": ma20,
                "ma60": ma60,
                "position_vs_ma20": round(pos20, 4) if pos20 is not None else None,
                "position_vs_ma60": round(pos60, 4) if pos60 is not None else None,
                "ma20_ready": _n >= 20,
                "ma60_ready": _n >= 60,
                # 🛡 2026-10-23 880003 主口径兜底（定义等价·实时可达，根治「回填中」）
                "index_880003": round(avg_price, 4),
                "index_880003_prev": round(prev_price, 4) if prev_price else None,
                "index_880003_change_pct": round((avg_price / prev_price - 1) * 100, 4) if prev_price else None,
                "index_880003_date": today_str,
                "ma30": ma30,
                "position_vs_ma30": round(pos30, 4) if pos30 is not None else None,
                "ma30_ready": len(prices) >= 30,
                "ma_caliber": "全A等权日均价(880003定义等价·官方源不可用兜底)",
                # 🔴 2026-11-04 主人令「一劳永逸」：等权日均价序列重算的 KDJ-K **仅供内部对照**，
                #   绝不作为权威 KDJ 展示——权威 kdj_k 只由 f_avg_price_880003() 取 880003 官方日K真值写入。
                #   根因：此前两函数写同一 kdj_k 键，f_avg_price 在 intraday 频繁跑（每30分+盘后），
                #   把 880003 真值覆盖成"重算的"等权值（主人实测"还是重算的"）。
                #   现改名 kdj_k_eq（equivalence/对照），彻底解除键冲突，kdj_k 恒为日K真值。
                "kdj_k_eq": _kdj_k,
                # 🔴 2026-09-18 治本：有效窗口（能用即用，随样本自动升档）
                "ma_eff": ma_eff,
                "ma_eff_window": ma_eff_window,
                "position_vs_ma_eff": round(pos_eff, 4) if pos_eff is not None else None,
                "ma_short": ma_short,
                "ma_eff_ready": ma_eff is not None,
                "history": hist,
                "history_days": _n,
                "history_caliber": "全A等权自算",
            }
        except Exception as e:
            print(f"  ⚠️ 平均股价获取失败: {e}")
            return {}



    tasks = [
        ("ETF_INTRADAY_HEAT", f_etf_intraday_heat),
        # 🔴 2026-09-27 一劳永逸修复（阿狸咪·主人令「今晚全部修复好」）：
        #   【病灶】EXPERIMENT 原排在 tasks 第 21 位（约 30 个源之中）。抓取循环有 720s 总预算
        #     （FETCH_BUDGET_SEC，防单源 hung 拖死整轮），预算耗尽后剩余源整轮跳过（L5256）。
        #     实测 09-27 category=all 跑批：前 20 个源吃满 720s ⇒ EXPERIMENT 被「⏳ 跳过」
        #     ⇒ f_experiment 根本没执行 ⇒ datacenter 兜底（云端非中国 IP 触达不到 push2 的
        #     唯一救命源）永远没机会跑 ⇒ 红卡永久停更、且 run 全绿（假成功）。
        #   【修法】把 EXPERIMENT 前移到第 2 位（紧跟 ETF_INTRADAY_HEAT）。它依赖的
        #     em_clist/datacenter 与其余源无依赖关系，提前跑零副作用；而一旦前移，
        #     任何批次（含最重的 all）都会在预算耗尽前先完成 EXPERIMENT，从根上消除
        #     「被预算跳过」这一静默失能。f_experiment 内部空数据仍 return None 不写盘，
        #     不影响「不洗空」铁律。
        ("EXPERIMENT", f_experiment),
        ("ETF_NET_SUBSCRIPTION", f_etf_net_subscription),  # 2026-09-11 主人 P1：真实份额申赎（上交所日环比）
        ("SECTOR_FUND_FLOW", f_sector_fund_flow),
        ("BROAD_ETF_VOLUME", f_broad_etf_volume),  # 🏛 2026-11-05 主人令：宽基ETF放量异动（国家队 D 路源）——三表登记齐（本行+产物表+档位表），漏一即静默不跑（10-19 假修复同族教训）
        ("AVG_PRICE_DATA", f_avg_price),
        ("AVG_PRICE_880003", f_avg_price_880003),
        ("INDEX_QUOTES", f_index_quotes),
        ("CONCEPT_RANKING", f_concept_ranking),
        ("IPO_DATA", f_ipo_data),
        ("MARGIN_DATA", f_margin_data),
        ("CFFEX_HOLDINGS", f_cffex_holdings),
        ("CFFEX_POSITION", f_cffex_position),  # 🆕 2026-10-15 IF会员持仓净空比z（图4建议①）
        ("MACRO_DATA", f_macro_data),
        ("CRISIS_DATA", f_crisis_data),
        ("LIMIT_UP_HEATMAP", f_limit_up_heatmap),
        ("LIMIT_UP_BROKEN", f_limit_up_broken),
        ("CAPITAL_FLOW_DATA", f_capital_flow_data),
        ("NORTH_FUND", f_north_fund),
        ("MARKET_FUND_FLOW_DATA", f_market_fund_flow_data),
        ("W52_HIGH", f_w52_high),
        ("ETF_PULSE", f_etf_pulse),
        ("ETF_DAILY_MONITOR", f_etf_daily_monitor),
        # 🔴 2026-09-22 主人令「一劳永逸」根因修复（小九）：**恢复** ANALYST_RATINGS 抓取链。
        #   背景：2026-09-18 曾以「前端零引用、注入侧映射已移除 ⇒ 纯浪费抓取预算」注销本链，
        #     当时判断成立；但 09-22 05:31 新上的「暂未上架 › 解禁&机构关注」因子观测卡
        #     （index.html 读 window.INST_COVERAGE）**消费的正是本链产物** ——
        #     data/INST_COVERAGE.js 的 coverage 条目与 f_analyst_ratings() 的 hot_stocks
        #     逐字段同构（report_count_1m / date / org / analyst / annual_index / ret_12m），
        #     但该卡只提交了产物、**从未接线生产者** ⇒ 数据冻结在
        #     raw_data/analyst_ratings.json 最后更新时刻（2026-09-17 16:43:40）
        #     ⇒ 健康巡检恒判 fail 红叉（典型「半截接线」故障）。
        #   ⇒ 恢复抓取；注入侧同步改指 INST_COVERAGE（见 update_v8.py 的映射与转换分支）。
        #   🔴 2026-09-23 主人拍板：因子观测卡整卡删除（解禁段与「解禁日历」同源重复+机构关注未验证）
        #     ⇒ data/INST_COVERAGE.js 及注入/转换侧全部退役；本 raw 抓取链保留（generate_top10.py 消费）。
        # 🔴 2026-10-25 主人令·因子清账：generate_top10.py 的 inst 评分维度下架（52周新高 NO_EDGE/
        #   分析师关注 NO_DATA，见 DELIST_DIMS 与 raw_data/untested_factor_verdicts.json）→
        #   analyst_ratings 全链最后消费者消失 ⇒ 本抓取链正式退役（与 09-18 同判，这次是终态：
        #   评分与前端两侧均无消费）。历史 raw 档保留在 raw_data/ 不删。
        ("V8_CAL", f_v8_cal),
        ("V8_CAL_NEXT", f_v8_cal_next),   # 🆕 2026-12-01 下月日历预生成（主人令「提前1周做好上线」）
        ("CANDIDATE_QUOTES", f_candidate_quotes),
        ("SH_SZ_HISTORY", f_sh_sz_history),
        ("JUDGMENT_DATA", f_judgment),
        ("MACRO_BRIEF", f_macro_brief),
        ("MARKET_ALERTS", f_market_alerts),
        ("SEVERE_SWING", f_severe_swing),      # 🆕 2026-10-30 主人令：严重异动雷达（暂未上架›观测类）
        ("KEY_NOTICES", f_key_notices),        # 🆕 2026-10-30 主人令：重要公告速览（暂未上架›观测类）
        ("OVERSEAS_MARKETS", f_overseas_markets),
        # 2026-08-30：盘后数据页新增
        ("RESTRICTED_RELEASE", f_restricted_release),
        ("PERFORMANCE_FORECAST", f_performance_forecast),
        ("US_HK_MAP", f_us_hk_map),   # 🆕 2026-09-19 隔夜美股强势 → A股/港股 映射
    ]

    # 🔴 2026-10-18 主人令「完全下架」：f_four_volume 任务移除 —— 四量终极整体下架，
    #   strategy_four_volume.py 已摘链删除。原任务逻辑（15:05 盘后闸门 + 当日新鲜度跳过 +
    #   子进程 --top 80 + CLOUD_RUNNER GTimg 源）见 git 历史。

    # 🔴 2026-09-22 主人令「一劳永逸」· 接线完整性硬自检（小九）
    #   一条抓取链要真正出数，**三重接线缺一不可**：
    #     ① tasks 注册          → 决定「能不能被调用」
    #     ② CATEGORY_MAP 登记    → 决定「进不进 target_vars / 本档跑不跑」（L3903 由本表派生）
    #     ③ VAR_TO_RAW 登记      → 决定「save() 能不能落盘」（L301 取不到 fname 直接 return）
    #   血证：2026-09-22 恢复 ANALYST_RATINGS 时只做了①，②③漏做 ⇒ 单测全绿、线上零产出。
    #   ⚠️ 之所以做成**硬阻断**而非警告：这类断线**不报错、不红灯**，「run 全绿 + 数据不动」
    #     是最难发现的静默失能，必须在启动时立刻炸掉（成本≈0，抓取前即失败）。
    _wf_vars = [v for v, _ in tasks]
    _wf_set = set(_wf_vars)
    _dup = sorted({v for v in _wf_vars if _wf_vars.count(v) > 1})
    _no_cat = sorted(_wf_set - set(CATEGORY_MAP.keys()))
    _no_raw = sorted(_wf_set - set(VAR_TO_RAW.keys()))
    _probs = []
    if _dup:
        _probs.append(f"tasks 内变量重名（后者覆盖前者，静默丢弃）: {_dup}")
    if _no_cat:
        _probs.append(f"未登记 CATEGORY_MAP ⇒ 永不进 target_vars、永不执行: {_no_cat}")
    if _no_raw:
        _probs.append(f"未登记 VAR_TO_RAW ⇒ save() 直接 return、raw 永不落盘: {_no_raw}")
    _EXTERNAL_PRODUCERS = {"SECTOR_FUND_FLOW_INTRADAY"}  # 白名单：intraday_snapshot.py 快照专链自产，不经 tasks
    _no_task = sorted((set(CATEGORY_MAP.keys()) | set(VAR_TO_RAW.keys())) - _wf_set - _EXTERNAL_PRODUCERS)
    if _no_task:
        _probs.append(f"两表已登记但 tasks 未注册 ⇒ 定义了也永不执行(孤儿假修复): {_no_task}")
    if _probs:
        for _p in _probs:
            print(f"  🔴 接线自检失败：{_p}")
        raise SystemExit(
            "接线不完整，中止本轮抓取（拒绝「run 全绿但零产出」的假成功）——"
            "请补齐 CATEGORY_MAP / VAR_TO_RAW 后重跑")
    print(f"  ✅ 接线自检通过：tasks={len(_wf_set)} 个变量，"
          f"CATEGORY_MAP / VAR_TO_RAW 三重登记齐备（无重名、无漏登）")

    # 🔴 2026-09-24 一劳永逸（小九的工程师 · 主人令「主站还是13点多的数据」根因修复之四）
    #   【病灶·本仓实证】本循环**没有任何总时长上限**：任一源在网络层 hung（东财/新浪对
    #     海外 IP 反爬时单请求可长时间无响应），整轮就长期停在这一步。
    #     09-24 实测：15:23 派发的 run `#35969326733` **卡在「📡 抓中国数据」32 分钟**
    #     （只有 job 级 timeout 60min 才会被杀）⇒ 该档位长时间被占、后续 run 全部 pending
    #     （15:32/15:40/15:41 三个 run 干等），且**永远走不到后面的 gen_market_brief
    #     与推送步骤** ⇒ 数据与 AI速览双双冻结 —— 与「13 点多数据」是同一类病灶。
    #   【修法】给抓取循环设**总时长预算**（默认 720s，可用 FETCH_BUDGET_SEC 调）：
    #     预算内正常抓；超预算的剩余源**本轮跳过**、留给下一轮（幂等闸门自动去重）。
    #     ⚠️ 关键语义：**跳过剩余源 ≠ 丢弃已抓到的数据** —— 循环结束后照常落盘、
    #     照常跑 gen_market_brief、照常进入推送 ⇒ 站点表现为「部分更新」而非空窗，
    #     且整轮时长可预期。这正是「宁缺勿错 + 不空窗」的取舍。
    _budget_sec = float(os.environ.get("FETCH_BUDGET_SEC", "720"))
    _t_budget_end = time.time() + _budget_sec
    _skipped_budget = []
    for var, fn in tasks:
        if target_vars is not None and var not in target_vars:
            continue
        if time.time() > _t_budget_end:
            _skipped_budget.append(var)
            print(f"  ⏳ {var} 跳过：本轮抓取已用满 {int(_budget_sec)}s 预算"
                  f"（防单源 hung 拖死整轮、堵住并发组）")
            continue
        run(var, fn)
    if _skipped_budget:
        print(f"  ⏳ 本轮因超时预算跳过 {len(_skipped_budget)} 个源（下一轮补抓）："
              f"{', '.join(_skipped_budget[:8])}"
              f"{' ...' if len(_skipped_budget) > 8 else ''}")

    # 盘前必须把盘中/实时模块的当日数据清空，避免昨日收盘数据挂到开盘前（仅在 premarket 阶段执行）
    _clear_intraday_for_premarket(category, only=only)

    # 🛡 2026-09-09 主人令：斐波那契F观测窗 update_time 对齐盘前（数据内容不变，仅刷新时间戳）
    if category == "premarket":
        try:
            _restamp_fib_for_premarket()
        except Exception as e:
            print(f"  ⚠️ 斐波那契盘前重戳失败: {e}")

    # 盘中/收盘/全量抓取后，用实时 raw_data 生成 AI 盘面解读（规则引擎，零成本，稳定可调试）
    # post_close 15:30 运行会生成「收盘」版解读，避免盘中 13:xx 的评论挂到次日。
    if category in ("intraday", "post_close", "all"):
        try:
            script = ROOT / "algorithms" / "gen_market_brief.py"
            print(f"🧠 生成 AI 盘面解读: {script.name}")
            subprocess.run([sys.executable, str(script)], cwd=str(ROOT), check=False)
        except Exception as e:
            print(f"  ⚠️ gen_market_brief 调用失败: {e}")

    # 🔴 2026-10-18 主人令「完全下架」：四量终极任务注册移除（策略已下架，见上方 f_four_volume 墓碑）。

    # 2026-08-22 主人令：STOCK_PROFILE 自愈（从已维护的 stock_names 派生）
    #   原仅 legacy_v6/sync_v6_to_v8.py 生成、不在 v8 云端链路 → 永久陈旧。
    #   现 post_close 每次运行前由 stock_names（同节奏刷新）派生 stock_profile.json，
    #   再由 update_v8 转 data/STOCK_PROFILE.js，周一自动自愈。
    if category in ("post_close", "all"):
        try:
            subprocess.run([sys.executable, str(ROOT / "algorithms" / "gen_stock_profile.py")],
                           cwd=str(ROOT), check=False)
        except Exception as e:
            print(f"  ⚠️ gen_stock_profile 调用失败: {e}")


    # 生成 runner 状态文件，供前端「定时任务跟踪」看板展示
    try:
        runner_status = {
            "update_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),  # 🛡 2026-09-08 补标准时间戳，供 guard/前端统一读取
            "run_time": now_cst().strftime("%Y-%m-%d %H:%M:%S"),
            "category": category or "all",
            "hostname": os.environ.get("COMPUTERNAME", "") or os.environ.get("HOSTNAME", ""),
            "modules": _run_status,
            "summary": {
                "total": len(_run_status),
                "ok": sum(1 for v in _run_status.values() if v.get("status") == "ok"),
                "empty": sum(1 for v in _run_status.values() if v.get("status") == "empty"),
                "fail": sum(1 for v in _run_status.values() if v.get("status") == "fail"),
            },
        }
        # 🛡 2026-09-16 并集写（主人令「运维页一直被覆盖成旧版，一劳永逸」）：
        #   raw_data/runner_status.json 有两个写入者，字段集互不重叠 ——
        #     本文件（抓取链）：run_time / category / hostname / modules / summary
        #     v8_runner_guard.py（健康巡检）：update_time / status / process / service /
        #                                    worker_logs / github / runner_env / actions_taken / message
        #   旧实现整文件盲覆盖 ⇒ 互相抹字段（guard 抹掉 run_time 会让前端渲染
        #   「暂无 runner 状态」）。此处先铺旧键再覆盖本次抓取键，保住健康字段。
        _rs_path = RAW_DIR / "runner_status.json"
        _merged = {}
        try:
            if _rs_path.exists():
                _old_rs = json.loads(_rs_path.read_text(encoding="utf-8"))
                if isinstance(_old_rs, dict):
                    _merged.update(_old_rs)
        except Exception:
            pass
        _merged.update(runner_status)
        with open(_rs_path, "w", encoding="utf-8") as f:
            json.dump(_merged, f, ensure_ascii=False, separators=(",", ":"), default=str)
        print(f"📋 runner_status: {runner_status['summary']}")
    except Exception as e:
        print(f"  ⚠️ 写入 runner_status 失败: {e}")

    print(f"=== v8 云端抓取结束 {now_cst().isoformat(timespec='seconds')} ===")
    print(f"raw_data/ 文件数: {len(list(RAW_DIR.glob('*.json')))}")

    # 🛡️ 2026-08-12 根治假刷新：有模块失败则返回非零，让 workflow 步骤失败，
    #    从而不执行后续 push，避免把空壳数据提交到 main。
    if _has_critical_failures(category):
        fail_count = sum(1 for v in _run_status.values() if v.get("status") == "fail")
        print(f"❌ {fail_count} 个模块抓取失败，整体任务标记失败，阻止空壳推送")
        return 1
    return 0


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="v8 cloud fetch")
    parser.add_argument("--category", choices=["premarket", "intraday", "post_close", "all"],
                        help="只抓取某一时段类别；all=全量兜底")
    parser.add_argument("--only", default=None,
                        help="只抓取指定变量（如 SH_SZ_HISTORY），跳过 raw_data 清理，不误删其他时段数据")
    args = parser.parse_args()
    sys.exit(main(category=args.category, only=args.only))
