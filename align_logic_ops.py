#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8 逻辑详解页 / 运维页 与 实际 workflow 调度对齐校验。

调用方：
  · .github/scripts/pre_deploy_audit.py 第 [4/4] 项 —— **CI 门禁，EXIT != 0 会阻断 deploy**
  · v8_backup.yml 每晚（该处 continue-on-error，仅记录不阻断）

校验四项：
  1. 抽取 .github/workflows 全部 cron 调度；
  2. MUST_HAVE_CRON 的 workflow 必须 (a) 真有 cron、(b) 已在文档源出现；
  3. 兜底：任何有 cron 的 workflow 都必须落在 MUST/ALLOW 名单内且已文档化；
  4. 名单自净：名单里的 workflow 文件必须真实存在于 .github/workflows/（防名单积灰误导）。

发现漂移 → 写 HANDOVER_LOG.jsonl + 打印告警，退出码 2（全部通过 → 0）。

🔴 2026-09-10 阿狸咪修正（原版逻辑缺陷）
   原版 `section(html,"lg")` 只在 **index.html** 里找 `id="sec-lg"`，但逻辑详解页自
   2026-08-31 已拆为独立文件 logic.html —— index.html **没有** `id="sec-lg"`。
   后果：`lg` 恒为空串，**逻辑详解页从未被纳入校验**，两页可长期互相漂移而无任何告警。
   现改为三源合并（见 DOC_SOURCES），并在输出里打印各源字符数，防止再次「失明」。

不依赖 PyYAML（纯正则解析，避免云端环境缺包）。
"""
import os
import re
import sys
import json
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
WF_DIR = os.path.join(ROOT, ".github", "workflows")
INDEX = os.path.join(ROOT, "index.html")
LOGIC = os.path.join(ROOT, "logic.html")

# 文档源（2026-09-10 起三源合并；任一缺失只记录不报错）
# 🔻 2026-12-02 主人令：运维面板已从公开主站彻底下架（迁私有控制台 jiubao-console.pages.dev），
#    index.html 不再有 sec-op ⇒ 运维侧文档源改为**运行时探测**（见 main 里的 _ops 候选），
#    CI 上无该文件 ⇒ 该侧跳过，仅「未文档化」类判定降级为 WARN（不再阻断 deploy）。
DOC_SOURCES = [
    (INDEX, "lg", "index.html#sec-lg"),
    (LOGIC, "lg", "logic.html#sec-lg"),
]

# ── 必须有 cron 且必须文档化的 workflow ──────────────────────────
# 🔴 新增带 cron 的 workflow 必须双登记：(1) 本名单 (2) 文档源。
#    漏登记 → Pre-deploy audit 失败 → v8_build_deploy 全链阻断（数据推了不部署）。
MUST_HAVE_CRON = {
    "v8_cn_fetch_cloud": "中国数据抓取(云端主链)",
    "v8_cn_fetch_cloud_hosted": "中国数据抓取(hosted 备援)",
    "v8_cn_fetch_watchdog": "抓取看门狗(唯一状态型兜底)",
    "v8_algo_cloud": "盘后算法链(云端主链)",
    "v8_algo_intraday_lite": "盘中轻量算法链",
    "v8_lhb_fetch": "龙虎榜抓取",
    "v8_ima_strong_stock": "高手 ima 强势股",
    "v8_stock_quote_refresh": "盘中行情刷新",
    "v8_risk_gauge": "危机雷达/风险温度计",
    "v8_health_patrol": "健康巡检+自愈",
    "v8_cache_buster_reconcile": "?v 缓存戳对齐",
    "v8_daily_audit": "每晚全站审核",
    "v8_backup": "每日自动备份",
    "v8_cleanup": "缓存清理(周日)",
    "cloud_weekly_cleanup": "周度清理",
    "runner_health_alert": "Runner 健康监控",
    # 2026-11-08 阿狸咪的工程师补登记：小九 5ee4037 新增盘中链路存活监控（防静默断更，
    #   工作日 09:00-15:30 每30分；intraday_slot+cn_fetch_cloud 近90分无 success 开 issue、
    #   恢复自动关闭）。当晚推 HANDOFF 未同批刷新 ledger + 漏双登记 ⇒ [13/13]/[4/8] 连拦 build。
    "v8_intraday_liveness_guard": "盘中链路存活监控(工作日09:00-15:30每30分·停滞开issue)",
    "v8_t1_guard": "周六 T+1 兜底",
    "v8_weekend_light": "周末轻量维护(周六/日)",
    # 2026-09-10 阿狸咪补登记：板块资金日内快照（独立高频·根治上午空白）
    "v8_intraday_snapshot": "板块资金日内快照(盘中每20分钟)",
    # 2026-09-10 阿狸咪归类纠正：准点档调度器**事实持有 14 条 cron**（9:40–15:00 每 20 分），
    #   旧版把它归入 ALLOW_NO_CRON 属分类错误（当时 cron 一度被注释，现早已恢复）。
    # 🔴 2026-11-19 小九再归类：GitHub schedule 日间系统性失灵（11-16~11-19 实测盘中 cron
    #   白天零投递），14 条日间 cron 全部拆除，触发权移交 v8_intraday_precise_sched（下），
    #   本链只留 workflow_dispatch → 归 ALLOW_NO_CRON。
    "v8_intraday_precise_sched": "盘中精准调度器(低峰5entry启动+内部时钟逐档dispatch·唯一主线)",

    # 2026-11-20 阿狸咪的工程师补登记（[4/8] 自 11-19 20:47 连拦未收敛 · 交接 item eqbond-intraday-docregress-block-1119）：
    #   股债性价比云端真数据链（小九 20:47 上线；cron 交易日 19:20 CST = 11:20 UTC；workflow_run 挂主抓取链兜底）。
    #   22:44 thermo 修复以陈旧本地基底重写 index.html，一次性抹掉该链文档行 + 11-18/11-19 傍晚多项主人令改动
    #   （亮灯口径重构 / ETF_FLOW_OBS 观测卡 / 股债卡四修 UI / precise_sched 双登记行 / 多项一劳永逸修复）；
    #   本批同 commit 以 22:43 最后完好版为基底选择性还原（三保：缓存戳 / thermo 沪深合计动态实算 / candpool horizon 映射）。
    "v8_eqbond_attraction": "⚖️ 股债性价比温度计(云端真数据链·交易日19:20)",
    # 2026-10-09 阿狸咪的工程师：selfhosted 兜底链升格为常规档（装 cron）——
    #   W52_HIGH/AVG_PRICE_880003 等 cn-IP 硬约束源在境外托管主力链上结构性不可达
    #   （10-08 实证 W52 冻结 22h），本链装盘前 08:25 / 盘后 17:20 两档常规兜底。
    "v8_cn_fetch_cloud_selfhosted": "中国数据抓取(cn-IP 硬约束主力·盘中每20分+盘前08:25/盘后17:20)",
    # 2026-09-10 阿狸咪升格：实验卡抓取链有 16:30 CST cron 且已文档化 → ALLOW → MUST
    "v8_cn_fetch_experiments": "暂未上架·实验卡抓取(16:30)",
    # 2026-09-23 补登记（本机·小九）：大基金（国家集成电路产业投资基金一/二/三期）增减持监控。
    #   数据源＝东财数据中心 RPT_SHARE_HOLDER_INCREASE（法定披露·按季报股东名单，准实时）；
    #   产物 data/DAJIJIN_REDUCTION.js，供「🔒 暂未上架」页卡片读取（只减不增＝利空前瞻信号）。
    #   跑小九 cn（[self-hosted, cn]，东财域境外不可达）；已挂 logic.html 补充表。
    "v8_dajijin_fetch": "大基金增减持监控(工作日20:30)",
    # 2026-11-08 补登记（门禁前移 [4/8] 拦截补漏）：股东增减持·结构化监控抓取链（全市场
    #   法定披露增减持明细，产 data/SHAREHOLDER_CHANGE.js，供盘后数据页「📊 股东增减持·结构化监控」卡）。
    #   工作日 20:30 CST 跑 cn runner；入库时漏双登记 ⇒ 门禁前移 [4/8] 恒红。本项即收口。
    "v8_shareholder_change_fetch": "股东增减持结构化监控抓取(工作日20:30)",
    # 2026-10-05 阿狸咪的工程师补登记（门禁 [4/8] 拦截补漏）：未来预测子TAB数据链
    #   （v8/gen_market_thermo.py，交易日 16:10 CST 盘后，[self-hosted, cn]）——
    #   10-05 建链时漏双登记，Pre-deploy audit [4/8] 连续红灯阻断 deploy；
    #   已同步在运维页卡片调度表（index.html#sec-op）挂文档行。
    "v8_market_thermo": "未来预测数据fetcher(交易日16:10)",
    # 2026-11-23 主人令：康波周期观测卡月度刷新（每月10日18:00 CST）
    #   algorithms/gen_kondratiev.py → data/KONDRATIEV.js + ?v 同步；三处同批登记防 [4/8] 门禁红。
    "v8_kondratiev_monthly": "康波周期月度刷新(每月10日18:00)",
    # 🔴 2026-09-23 当日撤销登记并删除文件（小九；主人拍板「删」）。
    #   原意：自托管 runner 掉线时 job 级 timeout 失效 ⇒ run 永生占槽 ⇒ 后续抓取全 pending。
    #   删因（两处设计级缺陷，均已实测）：
    #     ① **判据不可靠**：以 run.updated_at 判「冻结」，但长跑 run 的该字段**长时间不刷新**
    #        （实测：某 run 16:38:22 启动、已推进 19/32 步，updated_at 仍停 16:38:22，
    #         冻结 23min > 15min 阈值）⇒ 一旦生效会把**正在正常抓取/部署**的 run 当僵尸
    #         cancel（build_deploy 第13步常卡 30~38min、cn fetch 全链 ~50min，全是猎杀对象）。
    #     ② **cron 零触发**：state=active、YAML 语法正确、全仓其他 cron 正常，唯它 82 分钟内
    #        schedule 触发 0 次（应跑 ~16 次）⇒ 挂名摆设。
    #   删除不留真空（兜底仍在）：本机哨兵 v8_night_postclose_watch.py「①.5 排队僵尸救援」
    #     —— 判据「无 in_progress 且最老 pending 排队 ≥40min ⇒ cancel 后重派」，比本链更合理；
    #     另有 v8_cn_fetch_watchdog（状态型兜底）。
    #   ⚠️ 若将来重做，判据须改看 `jobs[].steps[]` 的最后推进时刻，并对长跑链白名单豁免；
    #      **严禁**再用 run.updated_at 单指标判僵尸。
    # 注：v8_freshness_watch / v8_slot_scheduler 已于 2026-09-10 删除（派发源精简），
    #     从本名单彻底移除，勿再登记。
    # 2026-10-20 补登记（本机门禁 [4/8] 拦截补漏）：隔夜美股强势映射 fetcher——
    #   f_us_hk_map 原挂 v8_cn_fetch_cloud（境外 IP，东财/新浪美股双不可达 ⇒ mom 全 null
    #   ⇒ strong_count=0），摘出为 cn runner 专链：工作日 05:35 CST 收盘后首抓 +
    #   08:15 CST 盘前兜底；已同步在运维页调度表挂文档行。
    # 2026-12-17 补记（调度器晨档收编·盘前档核查回执）：专链 cron 05:35/08:15 受 GitHub
    #   schedule 延迟（当日 05:35 零投递、08:15 延迟 1h37m）⇒ 盘中精准调度器加晨档
    #   08:26/08:41/08:56 兜底派发（v8_intraday_precise_sched.py TARGETS 同批登记）。
    "v8_us_hk_map": "隔夜美股强势映射fetcher(工作日05:35/08:15 cron+调度器晨档兜底·cn runner专链)",
    # 2026-10-22 小九补登记（门禁前移 [4/8] 拦截补漏）：暂未上架三张新卡的定时生成链。
    #   07:44 同批入库时只做了文档登记（index.html sec-op / logic.html sec-lg），漏了本名单
    #   ⇒ 门禁连红；且 morning_plan 07:50 首触发还撞上 schedule 注册延迟（首日踩空）。
    #   本次三链齐补：名单登记 + run 块 ASCII 化（WindowsPS 5.1 GBK 解码坑）+ 手动补跑验证。
    "v8_morning_plan": "盘前预案生成器(工作日07:50·cn runner)",
    "v8_national_team": "国家队活跃度生成器(工作日20:50·云端ubuntu)",
    # 2026-10-26 阿狸咪补登记（门禁 [4/8] 拦截补漏）：小九 08:59 落地的双机零丢失
    #   协议 v2 守卫链（*/20 cron），入库时漏本名单 ⇒ build_deploy 午间档起连红。
    "v8_nolost_guard": "双机零丢失协议v2守卫(*/20·双机轮值)",
    # 2026-10-28 小九补登记（门禁 [4/8] 拦截补漏）：E批回测根治同批新建的最终推荐历史
    #   每日归档链（22:00 CST 盘后落库后聚合回写 FINAL_RECOMMEND_HISTORY.js），
    #   入库时漏双登记 ⇒ 本机离线审计 [4/8] 红灯。
    "v8_final_recommend_history": "最终推荐历史归档(每日22:00·夜班自愈)",
    # 2026-10-28 小九补登记（门禁 [4/8] 拦截补漏）：10-28 新建的阿狸咪心跳 GitHub 派发链
    #   （cron 23 */2，alimi-cn 专属路由 label=cn-cn，Contents API 直推 hb_alimi.json，
    #   根治家机本地调度停摆 ⇒ HB_ALIMI 冻结 33h 假红灯）；入库时漏双登记 ⇒ [4/8] 红灯。
    "v8_alimi_heartbeat": "阿狸咪心跳GitHub派发(每2h·alimi-cn专属)",
    # 2026-11-04 补登记（门禁 [4/8] 拦截补漏）：投资避雷针 consolidate 云端链。
    #   原 INVEST_AVOID 由 v8_morning_plan 在 [self-hosted, cn] 跑，cn 自托管机 11-02 起宕机
    #   ⇒ 卡冻 11-02；本链拆出到云端 ubuntu-latest（gen_invest_avoid.py 纯本地读、不抓网），
    #   与 cn 解耦，每日 07:55 北京可靠刷新。建链时漏双登记 ⇒ build_deploy [4/8] 红灯阻断 deploy。
    "v8_invest_avoid": "投资避雷针consolidate(云端ubuntu·每日07:55·解耦cn宕机)",
    # 2026-11-05 小九补登记（主人令「一劳永逸」）：强板块龙头股覆盖自愈链——
    #   FINAL（云端产出连不上东财）换板块后 --fr-only 在云端必败，本链在 cn runner
    #   四检查点覆盖检查+就地重算+推送（详见 .github/workflows/v8_fr_leaders_followup.yml 头注）。
    "v8_fr_leaders_followup": "强板块龙头股覆盖自愈(工作日08:10/09:05/09:25+周六08:10·cn runner)",
    # 2026-11-05 阿狸咪的工程师补登记（门禁 [4/8] 拦截补漏）：小九 5bcb3f5fd「Pages 部署与
    #   推送者解耦·定时保底部署」给 deploy-v8-site 挂 cron（交易日 09:00-16:59 每15分 +
    #   盘外每小时保底）漏双登记 ⇒ build_deploy [4/8] 15:05 起连红阻断 deploy。
    "deploy-v8-site": "Pages 定时保底部署(交易日09:00-16:59每15分+盘外每小时)",
    # 🗑 2026-11-15 金钻跟踪卡整支退役：该卡回测实证「无稳定盈利边缘·非买卖建议」，
    #   主人令「不能给建议就删除」⇒ 前端 st-jztrack 已删、workflow 每日 18:00 cron 已停。
    #   v8_jinzuan_track 从 MUST_HAVE_CRON 移出至下方 ALLOW_NO_CRON（保留文件/workflow_dispatch
    #   供回滚手动复用，无 cron）。若仍留 MUST 则门禁方向1判「期望有cron但实际无」红。
    # 2026-11-09 补登记（门禁 [4/8] 连红收口）：期指主力实时链（cron 交易时段每 30 分，
    #   产 data/FUTURES_REALTIME.js）—— 11-09 早建链漏双登记 ⇒ 门禁自 6e3c452b 起连红
    #   （含后续 watchdog 修复提交被连坐）。本轮与 watchdog 盲区修复同批收口。
    "v8_futures_realtime": "期指主力实时(新浪vip+东财现货·cn runner盘中每30分)",
    # 2026-11-11 阿狸咪的工程师补登记（门禁 [4/8] 拦截补漏）：🌊 艾略特波浪日频 refresh 云端链
    #   （cron '15 11 * * 1-5' = 交易日北京 19:15，云端 ubuntu-latest 产 data/WAVE_ELLIOTT.js，
    #   主人令「运维/看板失败·一劳永逸修复」将波浪卡生产自小九机 HTTPS 直推迁云端，
    #   见 .github/workflows/v8_wave_elliott.yml 头注）—— ab04d17993 建链漏双登记 ⇒
    #   build_deploy [4/8] 自 11-10 23:13 CST 连红阻断 deploy（4 轮 gate 绿/build 红）。本项收口。
    "v8_wave_elliott": "艾略特波浪日频refresh(云端ubuntu·交易日19:15)",
    # 2026-11-17 小九补登记（双登记铁律）：🔑 凭证到期巡检每日链（cron '10 1 * * *' = 每日
    #   09:10 CST 全周，[self-hosted, cn]，跑 scripts/cred_expiry_watch.py 读 data/*_token.json
    #   真源产 data/CRED_LEDGER.js；内容变才推 + 临近/超期邮件预警 2814546@qq.com）——
    #   根因修复 2026-11-15 建链时漏挂调度（43 workflow 零引用）致 all_CRED_LEDGER 永久假红。
    #   本轮建链时又漏本名单 ⇒ build_deploy [4/8] 恒红阻断 deploy（同族第 N 次教训），本项收口。
    "v8_cred_expiry_watch": "凭证到期巡检(每日09:10·cn runner·真源json级联+邮件预警)",

    # 2026-11-17 主人令「TL 接入 / 板块技术研判卡」双登记（建链漏挂 ⇒ build_deploy [4/8] 连红阻断 deploy）：
    #   · v8_bond_futures（cron 交易日 09:00-16:30 每30分，cn runner，产 data/BOND_FUTURES.js）
    #   · v8_sector_tech（cron 交易日 16:00，cn runner，产 data/SECTOR_TECH_JUDG.js）
    "v8_bond_futures": "国债期货利率罗盘(TL30Y·cn盘中30分)",
    "v8_sector_tech": "板块技术研判(申万一级31·L4分级·cn盘后16:00)",
    # 2026-11-25 小九补登记（三天停更事故一劳永逸②·建链当轮双登记教训再犯即收口）：
    #   🔁 回测产物周度再生链（cron 每周六 09:00 CST = UTC 01:00，[self-hosted, cn]，
    #   持久化浅克隆跑 gen_cashflow_quality_backtest.py + gen_shareholder_increase_backtest.py，
    #   产 data/CASHFLOW_QUALITY_BACKTEST.js / SHAREHOLDER_INCREASE_BACKTEST.js）。
    #   此前两生成器孤儿化 ⇒ index 引用线上 404 ⇒ pre_deploy_audit [6/8] 连红
    #   11-24 12:53 起 58 笔、全站部署冻结约 20h（含 11-25 全部早盘）。
    "v8_backtest_weekly": "回测产物周度再生(现金流质量+股东增持·cn每周六09:00)",
    # 2026-11-27 小九补登记（建链当轮双登记教训·第 N 次收口）：
    #   🧭 板块共振度日频链（cron '40 10 * * 1-5' = 交易日 18:40 CST，[ubuntu-latest]，
    #   跑 v8/gen_sector_resonance.py：申万一级 31 行业日收益矩阵 → 协方差 → 第一主成分
    #   解释占比 PC1 + 60 日均 z 分位，产 data/SECTOR_RESONANCE.js，并进「市场宽度」卡）。
    #   建链时漏本名单 ⇒ build_deploy [4/8] 判「有 cron 但未登记」红。
    "v8_sector_resonance": "板块共振度(申万一级31·PC1吸收率+z分位·云端18:40)",
    # 2026-11-28 小九补登记：按铃上云（主人令「双机能省 TOKEN 就省」）。
    #   每小时 :30 云端跑 scripts/alimi_bell.py（纯标准库 + GitHub API，判定/阈值/去重全在脚本内）。
    #   建链时漏本名单 ⇒ build_deploy [4/8] 判「有 cron 但未登记」红 ⇒ 云端 deploy 被阻断。
    "v8_bell_cloud": "双机分时按铃(云端·每小时:30·数据缺口派发)",

    # 🔴 2026-12-03 阿狸咪的工程师补登记（建链当轮漏双登记·自 18:34 起 build_deploy [4/8] 连红 8 轮）：
    #   ⚠️ 2026-12-07 小九：v8_longline_pool **已移出本名单 → 下方 ALLOW_NO_CRON**。
    #   原因：2026-12-06 起该链 cron 已停用（改小九机本地计划任务 16:30），yml 里 cron 行被注释；
    #   而 MUST_HAVE_CRON 的规则是「必须真有未被注释的 cron」，留着必然判「期望有 cron 但实际无」
    #   ⇒ Pre-deploy audit 方向1 红 ⇒ 20:28 之后 22:01/22:12/22:17/22:52/23:12/07:12 六轮 build_deploy 全红。
    #   停 cron 而未同步本名单＝周末自己制造的门禁漂移，此处按「文件在、无 cron」正确归档。
    #   📈 超额跟踪周更（cron '40 8 * * 5' = 每周五 16:40 CST，[self-hosted, cn]，
    #   跑 algorithms/track_alpha.py → data/ALPHA_TRACK.js + raw_data/alpha_track/*）。
    #   主人令「我要的就是超额」→ 可证伪跟踪：组合 vs 上证红利指数，价格口径，事前定判定档位。
    "v8_alpha_track": "📈 超额跟踪周更(组合vs红利指数·可证伪·每周五16:40)",
    #   📰 板块催化新闻（cron '20 7 * * 1-5' = 15:20 CST、'10 4 * * 1-5' = 12:10 CST，
    #   ubuntu-latest，跑 algorithms/fetch_sector_news.py → data/SECTOR_NEWS.js）。
    #   2026-12-04 建链时漏登记本名单 ⇒ 2026-12-06 Pre-deploy audit 方向2 判红、云端 deploy 全链阻断。
    "v8_sector_news": "📰 板块催化新闻(东财快讯·板块别名匹配·每日两次)",
    # 🌡 波动率温度计（2026-12-18 小九 · 主人令「这个很好，就这么做」：上交所官方平值IV+沪深PCR，
    #   ubuntu-latest，每交易日 16:45 CST 盘后，跑 algorithms/fetch_option_vol.py → data/OPTION_VOL.js；
    #   前端=「盘后观测·风险与位置」第4子标签 + IF会员持仓卡解读联动行）。
    "v8_option_vol": "🌡 波动率温度计(官方平值IV+沪深PCR·每交易日16:45CST盘后)",
    # 🛡 仓库体积守卫（cron '10 16/22/4/10 * * *' = 北京 00:10 / 06:10 / 12:10 / 18:10 四班，
    #   ubuntu-latest，跑 scripts/repo_size_guard.py 四道闸判仓库膨胀）。
    #   2026-12-08 建链「🛡 仓库体积守卫：四道闸防膨胀」当轮漏双登记 ⇒ 同族第 5 次复发：
    #   · 2026-12-08T07:52 9245450dab「🛡 仓库体积守卫」门禁前移红
    #   · 2026-12-09T13:41 ebba7d3c9d（本轮七告警根治）门禁前移连红
    #   ⇒ Pre-deploy [4/8] 方向2 判「有 cron 但既未登记、也未文档化」exit 2
    #   ⇒ ☁️ v8 构建部署(云端ubuntu) 长期红（只剩 self-hosted Deploy 兜底）。
    #   登记后方向1 的「未文档化」按运维源缺失降级 WARN（不阻断），门禁转绿。
    "v8_repo_guard": "🛡 仓库体积守卫(四道闸防膨胀·每日四班)",
}

# ── 刻意无 cron（仅 workflow_dispatch 应急 / 事件驱动）──────────
# 2026-09-10 清理死登记：原列的 v8_cn_fetch / v8_algo / v8_sync_v6_data / v8_sync_legacy
#   四个 workflow 文件**早已不存在于仓库**，留着只会误导后来人（第 4 项校验会拦住复活）。
ALLOW_NO_CRON = {
    "v8_algo_run": "盘后算法链应急回退（主链已迁 v8_algo_cloud）",
    "v8_build_deploy": "由 push / workflow_run 触发，无 cron",
    # 🔴 2026-09-23 阿狸咪的工程师：门禁「前移」链 —— 新增/改 cron 的 workflow 实例化后，
    #   由它在 workflow/logic.html 变更的那一次 push 上立即验证双登记（不等下一次 data push）。
    #   刻意无 cron（纯 push 事件驱动），故归 ALLOW_NO_CRON 而非 MUST_HAVE_CRON。
    "v8_align_gate": "门禁前移·双登记校验(push 触发,无 cron)",
    # 🗑 2026-11-15 金钻跟踪卡整支退役后停每日 cron，仅留 workflow_dispatch 手动复用；
    #   文件保留供回滚，故归 ALLOW_NO_CRON（文件在、无 cron，方向3自净校验通过）。
    "v8_jinzuan_track": "💎 金钻跟踪monitor(已退役·停cron·仅dispatch)",
    # 2026-11-19 小九：盘中数据链 lemoncat 拆除全部 14 条日间 cron（GitHub schedule 日间失灵
    #   根治），触发权移交 v8_intraday_precise_sched，本链仅 workflow_dispatch + 手动兜底。
    "v8_cn_fetch_intraday_lemoncat": "盘中调度壳(2026-11-27 已退出自动派发·仅手动兜底)",
    # 🎯 2026-12-07 小九：长线池每日更新从 MUST_HAVE_CRON 迁来本名单。
    #   2026-12-06 起 cron（原 '20 14 * * *' = 22:20 CST）停用，改由小九机本地计划任务 V8_Longline_Daily
    #   每日 16:30 跑 algorithms/gen_longline_pool.py → data/LONGLINE_POOL.js + raw_data/longline/state.json。
    #   血证：停 cron 未同步 MUST_HAVE_CRON ⇒ 门禁方向1 必红（22:01 起六轮 build_deploy 连挂）。
    #   铁律「闸门双向登记」：改 cron 的一方必须同一天同改本文件，改谁登记谁。
    "v8_longline_pool": "🎯 长线池每日更新(3ETF+2股·已迁本地任务16:30·停cron·仅dispatch)",
}


def _read(path):
    try:
        return open(path, encoding="utf-8").read()
    except Exception:
        return ""


def extract_crons():
    """返回 [(stem, cst_comment, raw_cron)]，跳过被注释掉的 cron 行。"""
    facts = []
    if not os.path.isdir(WF_DIR):
        return facts
    for fn in sorted(os.listdir(WF_DIR)):
        if not fn.endswith(".yml"):
            continue
        stem = fn[:-4]
        txt = _read(os.path.join(WF_DIR, fn))
        for pat in (r"^\s*-\s*cron:\s*'([^']+)'\s*(?:#\s*(.*))?$",
                    r'^\s*-\s*cron:\s*"([^"]+)"\s*(?:#\s*(.*))?$'):
            for m in re.finditer(pat, txt, re.M):
                facts.append((stem, (m.group(2) or "").strip(), m.group(1)))
    return facts


def section(html, tag):
    """取 id="sec-<tag>" 起的正文（到文件末；宽松匹配面，避免误报）。"""
    i = html.find('id="sec-%s"' % tag)
    return html[i:] if i >= 0 else ""


def load_doc():
    """三源合并 → (doc_text, [(源名, 字符数)])。"""
    parts, srcs = [], []
    for path, tag, label in DOC_SOURCES:
        if not os.path.exists(path):
            srcs.append((label, -1))   # -1 = 文件不存在
            continue
        seg = section(_read(path), tag)
        srcs.append((label, len(seg)))
        if seg:
            parts.append(seg)
    return "\n".join(parts), srcs


def main():
    # 2026-10-04 主人令：三件套对齐优先用本地完整版逻辑详解（参数层），公开 logic.html 已下架。
    # 🔴 2026-10-04 策略（主人选定）：双机各存本机真源，坚果云(同步盘)只做「临时搬运」——
    #    搬运完成后即删云端副本 ⇒ 候选顺序坚持「本机真源优先」，坚果云候选仅在中转窗口
    #    内存在时才会命中，非常驻兜底。环境变量 V8_LOGIC_FULL 可显式指定路径；
    #    都不存在（如云端 CI）则跳过，退化为对齐 index.html 源。
    _lf = os.environ.get("V8_LOGIC_FULL")
    if not _lf:
        for _c in (os.path.join(ROOT, "..", "v8_logic_private", "logic.full.html"),
                   "E:/v8_logic_private/logic.full.html",
                   "E:/Nutstore/v8_logic_private/logic.full.html",
                   "C:/Users/HH20210606/Nutstore/v8_logic_private/logic.full.html",
                   "D:/Nutstore/v8_logic_private/logic.full.html"):
            if os.path.isfile(_c):
                _lf = _c
                break
    if _lf and os.path.isfile(_lf):
        DOC_SOURCES.insert(0, (_lf, "lg", "logic.full.html#sec-lg"))

    # 运维侧文档源：主站已下架 sec-op（2026-12-02），改为探测私有控制台的同一份运维页。
    #   · 本机有 → 照旧严格比对（运维页与真 workflow 一致）
    #   · CI 无 → 跳过该侧，且把「未文档化」类降级 WARN（见下方 add）
    _ops = os.environ.get("V8_OPS_PAGE")
    if _ops == "-":
        _ops = None          # 显式禁用（用于复现云端 CI 场景：无运维页快照）
    elif not (_ops and os.path.isfile(_ops)):
        _ops = None
        for _c in ("E:/v8_console_private/public/index.html",
                   "E:/v8_console_private/src/v8_index_with_ops.html",
                   os.path.join(ROOT, "..", "v8_console_private", "public", "index.html"),
                   os.path.join(ROOT, "v8", "console", "v8_index_with_ops.html")):
            if os.path.isfile(_c):
                _ops = _c
                break
        if _ops is None:
            # 🛠 2026-12-18 主人令「修」（阿狸咪审计 Issue 1）：三候选只在小九机存在，
            #   他机/CI 恒 None ⇒ 检验永远降级 WARN 跳过。overlay 已入仓 ⇒ 净室拉 origin/main 真身。
            import tempfile as _tf
            import urllib.request as _ur
            try:
                _cache = os.path.join(_tf.gettempdir(), "v8_console_ops_page.origin_main.html")
                _ur.urlretrieve("https://raw.githubusercontent.com/ah-quant999/quant-scanner-v8/main/"
                                "v8/console/v8_index_with_ops.html", _cache)
                if os.path.isfile(_cache) and os.path.getsize(_cache) > 10000:
                    _ops = _cache
            except Exception:
                _ops = None
    if _ops:
        DOC_SOURCES.append((_ops, "op", "私有控制台运维页#sec-op"))
    if not os.path.exists(INDEX):
        print("❌ index.html 不存在，无法校验")
        sys.exit(1)

    doc, srcs = load_doc()
    print("📚 文档源（2026-09-10 起三源合并，修复「逻辑详解页从未被校验」缺陷）：")
    for label, n in srcs:
        print("   · %-22s %s" % (label, "文件不存在（跳过）" if n < 0 else "%d 字符" % n))
    if not doc.strip():
        print("⚠️ 文档源全部为空 → 无法判定文档化，按漂移处理")
    print()

    facts = extract_crons()
    stems_with_cron = {s for s, _, _ in facts}
    print("🔧 实际有 cron 的 workflow：%d 个；名单：MUST=%d / ALLOW=%d"
          % (len(stems_with_cron), len(MUST_HAVE_CRON), len(ALLOW_NO_CRON)))
    print()

    drift = []
    warn = []
    has_ops = any("运维" in lb for lb, _ in srcs)

    def add(msg, needs_ops=False):
        """needs_ops=True 且运维源缺失（如云端 CI）⇒ 降级 WARN，不再阻断部署。"""
        (warn if (needs_ops and not has_ops) else drift).append(msg)

    # 方向1：MUST_HAVE_CRON 必须 (a) 有 cron (b) 文档化
    for stem, desc in MUST_HAVE_CRON.items():
        if stem not in stems_with_cron:
            add("%s（%s）：期望有 cron 但实际 workflow 无 cron 调度" % (desc, stem))
            continue
        if stem not in doc:
            add("%s（%s）：实际有 cron 调度，但文档源（逻辑详解页/运维页）未文档化"
                % (desc, stem), needs_ops=True)

    # 方向2：兜底 —— 任何有 cron 的 workflow 都要登记且文档化
    for stem in sorted(stems_with_cron):
        if stem in MUST_HAVE_CRON or stem in ALLOW_NO_CRON:
            continue
        if stem not in doc:
            drift.append("workflow %s 有 cron 调度，但既未登记 MUST/ALLOW 名单、也未文档化" % stem)
        else:
            drift.append("workflow %s 已文档化但未登记 MUST_HAVE_CRON 名单（漏登记 → 未来改名/删 cron 时无人察觉）"
                         % stem)

    # 方向3：名单自净 —— 登记了但文件不存在 = 死登记（2026-09-10 新增）
    if os.path.isdir(WF_DIR):
        for group, mapping in (("MUST_HAVE_CRON", MUST_HAVE_CRON), ("ALLOW_NO_CRON", ALLOW_NO_CRON)):
            for stem in sorted(mapping):
                if not os.path.exists(os.path.join(WF_DIR, stem + ".yml")):
                    drift.append("死登记：%s 里的 %s 在 .github/workflows/ 下已无对应文件，请清理名单"
                                 % (group, stem))

    if warn:
        print("⚠️ 运维页文档源缺失（主站已下架 sec-op），以下「未文档化」项降级为 WARN（不阻断）：")
        for d in warn:
            print("  ~ " + d)
        print()

    if drift:
        print("⚠️ 逻辑详解页/运维页 与 实际 workflow 存在未对齐项：")
        for d in drift:
            print("  - " + d)
        try:
            ts = subprocess.check_output(["date", "+%Y-%m-%d %H:%M:%S"]).decode().strip()
        except Exception:
            ts = "unknown"
        rec = {"time": ts, "mode": "align_logic_ops", "drift": drift}
        try:
            with open(os.path.join(ROOT, "HANDOVER_LOG.jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print("📝 已写入 HANDOVER_LOG.jsonl")
        except Exception as e:
            print("⚠️ 写日志失败：%s" % e)
        sys.exit(2)

    if warn:
        print("✅ 对齐校验通过（含 %d 项因运维页下架而降级的 WARN，不阻断部署）。" % len(warn))
    else:
        print("✅ 对齐校验通过：关键 workflow 均已文档化，无过期引用，名单无死登记。")
    sys.exit(0)


if __name__ == "__main__":
    main()
