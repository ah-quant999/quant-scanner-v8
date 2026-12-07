# 九宝量化 v8.0 - 禁止删除清单

**最后更新**: 2026-12-07（小九补登 `data/maharo_wm.js` 活件禁删 + 周清理判孤儿双条件：无映射引用 且 无活跃生产者；同步 `PROTECTED_DATA` 补 MAHARO_WM / STOCK_WINRATE / FRACTAL_CONFLUENCE）
**上一版**: 2026-10-07（CN runner2号机·防误删重要文件专项审计：补标 HANDOFF.yaml/HANDOFF.ledger.json/index_protected_markers.txt/PROTECTED_FILES.json 四项运维真源 + 私有目录补标 guard_logic_full.py/open_logic_detail.bat + 修正 data/*.js 数量漂移(48→111) + 降级 v6 历史备份段为可清理（有出）；私有逻辑目录禁删另见 E:/Nutstore/v8_logic_private/DO_NOT_DELETE.md） + v6逻辑详解页永久保护再确认（澄清可清理段不含仓库内 v6_memo.html，与主人令一致）
**维护人**: HH + AI助手
**用途**: 防止误删核心资产，每次项目瘦身/清理前必须核对此清单
**继承自**: v6 DO_NOT_DELETE.md（已验证 v6 2026-07-25 版本）

---

## 🔴 核心页面

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `index.html` | 主站单页面（全站 UI + 数据注入 + 逻辑详解） | 唯一入口，432KB，全站核心 |
| `calendar.html` | 共振日历月历视图 | index.html 内链跳转目标 |
| `v6_memo.html` | v6 遗留参考页 / 独立归档页（2026-10-04 方案B 起已从 logic.html 彻底解耦，站点无入口，仅作历史归档保留） | 迁移过渡期保留 + 主人 2026-08-15 令：永久防覆盖 |
| `v6_memo.golden.html` | `v6_memo.html` 的**黄金备份**（guard_v6_memo.py 自愈源） | 防覆盖二道防线，禁止删除，否则自愈失效 |
| `guard_v6_memo.py` | v6备忘录 防覆盖护栏（本体完整性自检 + 正文标识校验 + git/黄金备份自愈；2026-10-04 方案B 起不再校验 logic.html 入口） | 部署闸门，禁止删除 |

## 🔴 v6备忘录 防覆盖铁律（2026-08-15 主人令）

> ★ **2026-08-15 主人二次确认：永久禁止删除** — `v6_memo.html` / `v6_memo.golden.html` / `guard_v6_memo.py` 为 v8 逻辑详解页核心资产，**任何清理 / 重构 / 瘦身 / AI 自动化操作均不得删除或覆盖**；pre-commit hook 已拦截其 git 删除，违者阻断提交与部署。

> **`v6_memo.html` 是 v6→v8 迁移保留的算法逻辑详解参考页；2026-10-04 主人令（方案B）已将其从 `logic.html` 彻底迁出 —— 站点无任何入口，仅作独立归档页 / 直链保留。**
> 历史上曾因"V6 覆盖 v8" + CDN 按完整 URL 缓存旧/截断副本，导致它看似"没了"。
> 永久防护（2026-10-04 方案B 修订）：
> 1. **本体完整性自愈**：`guard_v6_memo.py` 每次部署前运行，若 `v6_memo.html` 缺失/截断（<60KB），自动从 git HEAD → `v6_memo.golden.html` 还原。
> 2. **正文标识校验**：`v6_memo.html` 必须含正文标记「九宝量化 V6.0」且以 `</html>` 收尾；被换成占位空页 / 半截文件即 FAIL 部署（旧版无此校验，70KB 占位页可蒙混过关）。
> 3. ~~入口守护~~（2026-10-04 方案B 废除）：旧版要求 `logic.html` 保留 `data-lg="v6"` 子tab + `id="lg-v6"` 面板 + v6 渲染入口；方案B 下 `logic.html` 已与该资产解耦，不再校验。
>
> **任何清理/重构/瘦身任务（含 v8_cleanup / cloud_weekly_cleanup / 手动）均不得删除 `v6_memo.html` / `v6_memo.golden.html` / `guard_v6_memo.py`。`v6_memo.html` 现已站点无入口（2026-10-04 方案B），勿以"无引用"为由当孤儿误删。**

## ⚪ v6 历史备份（本地 · 限制已过期 · 可清理）

> ⚠️ **限制已过期（2026-10-07 审计裁定）**：原 2026-08-07 主人令「v8 稳定满一周前禁止删」的条件早已满足——v8 已连续稳定运行数月，v6 于 2026 年即彻底弃用。本段由 🔴 禁止删除 **降级为 ⚪ 可清理**，即**撤销硬保护标签**（落实「有进有出」制度）。
> 涉及文件位于 `/e/workspace`（不在本仓库内），且 2026-10-07 核查时该路径下已无对应 tar.gz。如日后确需释放磁盘，可清理；若仍想保留追溯，请移到非同步区自行保管。
>
> 🔴 **重要区分（2026-10-07 主人令澄清）**：本「⚪ 可清理」段 **仅** 覆盖 `/e/workspace` 下的 v6 整仓 tar.gz 与外部 `shared/` 副本。**仓库内 `v6_memo.html`（v6 逻辑详解页真身）+ `v6_memo.golden.html`（黄金备份）+ `guard_v6_memo.py` 属 🔴 永久禁止删除核心资产（见上「v6备忘录 防覆盖铁律」段），不在此段范围，任何清理 / 瘦身 / AI 自动化操作均不得波及。**

| 文件路径/模式 | 内容描述 | 处置 |
|---------|---------|------------|
| `九宝量化v6.0_*.tar.gz` | v6 完整仓库归档备份 | 可清理（v6 已弃用） |
| `shared/九宝量化v6.0_*` | v6 历史追踪页/交接总览（**外部冗余副本，非仓库内逻辑详解页**） | 可清理（v6 已弃用） |
| `/e/workspace/stock-scanner/backup_2026*` | v6 时代每日增量备份 | 可清理（v6 已弃用） |

**注意**：上述文件为 v6 时代遗留，v8 运行时已不依赖，且硬保护标签已于 2026-10-07 撤销。清理前如需追溯 v6 算法，请先确认 `v6_memo.html`（仍受 🔴 保护）已含所需逻辑。

## 🔴 核心数据文件 (data/)

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `data/*.js` (全部，实盘 111 个) | 前端数据注入层（window.X = {...}） | 全部由 update_v8.py 从 raw_data 构建，index.html 动态引用 |
| `data/STOCK_LIST.js` | 5202 只股票代码+名称+拼音首字母 | 个股查询唯一数据源，含 py 字段（_gen_pinyin.py 生成） |
| `data/LHB_HISTORY.js` | 龙虎榜历史数据（最大文件 1.3MB） | 共振日历数据源 |

**注意**: `data/` 下所有 `.js` 文件都是前端运行时依赖，**禁止批量删除**。`data/freshness_status.json` 由体检 workflow 自动生成。
| `data/DO_NOT_DELETE.js` | 禁止删除清单的视图（window.DO_NOT_DELETE_HTML + UPDATED 注入）；由 `scripts/gen_do_not_delete_js.py` 从 `DO_NOT_DELETE.md` 解析；sha10 缓存戳已回写 index.html | 逻辑详解页「🛡️ 防删」子页 100% 依赖；删除即子页回到「加载中…」 |

> 🟢 **豁免清单（DO_NOT_DELETE.md 为唯一裁判，pre-commit hook 读取本区块内含「豁免」二字的行、放行其中反引号包裹的路径删除）**：
> 🟢 🔴 **中信 PE 双卡保护段（2026-09-08 主人令，勿当孤儿误删）**：`v8/fetch_citic_pe.py` + `v8/gen_citic_pe.py` + `raw_data/citic_pe_history.json` + `raw_data/citic_pe_history.meta.json` + `data/CITIC_PE_THERMO.js` + `data/CITIC_PE_BACKTEST.js` 为完整活链（E 段算法链 21:00 每日调度 → 前端「暂未上架实验区最下方」双卡直读）。回测结论：PE<10 买入持有 250 日胜率 97.6%/均收益 +19.6%（4051 交易日样本）。当前 PE≈10.9（低估边缘）。**严禁删除任何一环**——删 fetcher 则断更，删 raw 则卡空，删 data/*.js 则卡片空白。
> 🟢 豁免 `data/POTENTIAL_PICKS.js` + `raw_data/potential_picks.json` + `raw_data/history/potential_*.json` + `algorithms/calc_potential_picks.py`：已于 2026-09-06 主人令全链删除（卡下线、考核取消），云端残留允许清理，勿复活。
> 🟢 豁免 `data/BLOAT_CHECK.js`：v8_bloat_check.py 已停生成（产物迁 .workbuddy/v8_bloat_report.json），全站0引用，允许删除（2026-08-29 轻量化收尾）。
> 🟢 豁免 `data/DELISTED.js` + `raw_data/delisted_stocks.json` + `scripts/build_delisted.py`：已于 2026-09-09 主人令整链下线（前端「已下架股票目录」卡从 index.html/logic.html 删除 + data/DELISTED.js 删除 + build_delisted.py 停用 + v8_health_check CARD_DEFS 移除 + v8_rollback_guard 受保护列表移除），允许物理删除、勿复活。注：run_algorithms.py 实际从未挂此链（grep 0 命中），所谓「已挂回 ORDER/STAGES」为文档漂移误判。
> 🔴 **maharo 机构研究卡活链保护（2026-10-03 CN runner2号机更正）**：`data/maharo_insights.js`（window.MAHORO_INSIGHTS）是「机构研究 · AI 解析建议」卡的唯一数据源，由**家机 WorkBuddy 自动化**每日产出（非脚本，LLM 型直写 data/*.js），**严禁删除**（删则卡恒空）。旧本行称「maharo 全链路已移除、允许物理删除」系 **2026-08-29 文档漂移**——实际 `maharo_refresh.yml` / `monitor_maharo_refresh.py` / `fetch_maharo_signals.py` / `data/MAHORO.js` **均不存在**（真 probe 是 `v8_maharo_probe.yml` 仅推 `maharo_probe_result.txt`，不动 data/*.js）。
> 🟢 豁免 `data/maharo_macro.js`：**已退役孤儿**（前端 2026-09-13 起零引用，window.MAHORO_MACRO 恒 `{}`；家机 maharo 自动化仍顺带产出，属死数据）。已登记 `v8_health_check._RETIRED_FILES` + `api_push_raw._RETIRED_ARTIFACTS` 防再生回推。**允许物理删除、勿复活**；生产者须停用其 macro 产出（保留 insights 产出）。
>
> 🔴 **`data/maharo_wm.js` 活件禁删（2026-12-07 小九补登）**：机构研究侧栏（WM 口径）的数据源，由 `update_v8.py` 每次构建自 `raw_data` 同源重建，属**活跃活件**。此前本清单 0 处收录，导致 2026-12-06 05:08 `cloud_weekly_cleanup` 按「不在映射、不被 `data/XXX.js` 正则引用」判孤儿物理删除 —— 而每次构建又把它重建回来，形成「删了又复活」的每周抖动。已于 `cloud_weekly_cleanup.yml` 的 `PROTECTED_DATA` 同步补入 `MAHARO_WM` / `STOCK_WINRATE` / `FRACTAL_CONFLUENCE` 三项。**判定孤儿必须同时满足「无映射引用」且「无活跃生产者」，两者缺一不可。**
> 🟢 豁免 `raw_data/kline_cache/*` + `raw_data/backtest_kline_cache/*` + `raw_data/_rps_cache/*` + `raw_data/_tdx_cache/*`：算法运行时行情缓存（RPS / K线 / TDX / 回测K线），纯本地加速用、可随时重建，`.gitignore` 已忽略（严禁入库）。2026-08-29 仓库瘦身：`git rm --cached` 移出版本跟踪，**本地文件全部保留**，仅删除库内副本，不删本地缓存、不影响任何算法运行。本条为通配符豁免，避免「raw_data 下的 json 通配保护规则」（其 `*` 跨 `/`）误伤缓存子目录。
> 🔴 2026-09-10 CN runner2号机修复本文件一处**静默漏洞**（主人令「全面审计瘦身·千万别删错」）：钩子 `git_hooks/pre-commit` 的豁免解析是「取含『豁免』二字行内**全部**反引号内容」，因此上一行原先在**说明文字**里写了反引号包裹的 raw_data 通配保护规则本身 → 该规则被当成豁免路径抓走，**raw_data 全部 json 的保护实际长期失效**。已改为中文引号表述，保护恢复生效。**后续在本文件写豁免说明时，说明文字里不要用反引号包住想保护的通配符。**
> 🟢 豁免 `algorithms/__pycache__/*` + `algorithms/_opt_kline_cache/*` + `algorithms/.scanner.lock`：Python 字节码缓存与算法运行时候选池缓存、进程互斥锁，全部为运行时可再生文件，`.gitignore` 已忽略。2026-09-10 仓库瘦身：`git rm --cached` 移出版本跟踪（**本地文件全部保留**），并同步修复 `git add -A` 与 `api_push_raw.py::walk_raw()` 两条回潮路径，防止再次入库。

---

## 🔴 核心原始数据 (raw_data/)

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `raw_data/*.json` (全部 45 个) | 数据抓取原始 JSON | data/*.js 的上游源，update_v8.py 构建输入 |

**注意**: `raw_data/` 由 cn runner 的 cloud_fetch_v8.py / algorithms/run_algorithms.py 产出，经 api_push_raw.py 推送。云端 weekly_cleanup 会清理 orphan，但不会删有映射的文件。

**2026-08-29 Tier 1/2 升级新增 raw_data 产物**（下游消费 + freshness_sla 监控）：
| `raw_data/ic_gate.json` | IC 门禁 MVP 每日产物（策略 gate 信号 + ic_weight） | algorithms/generate_top10.py:614 下游消费；也供 gen_triple_consensus/calc_crds 准出门禁 |
| `raw_data/strategy_regime_gate.json` | regime 每日门禁（按主人在 2026-08-19 利率上行期框架给各策略 weight） | 下游选股脚本 compute × weight |
| `raw_data/avg_price.json` | 平均股价（通达信 880003）每日最新值 + 5 日历史 | 由 `scripts/fetch_avg_price.py` 产出；UI 评估后再接驾驶舱/暂未上架页 |
| ~~`raw_data/etf_subscription_em.json`~~ | ETF 申购赎回东方财富分类聚合（5 类 + 亿元） | ❌ **已于 2026-09-11 整链删除**（死链：fetcher 从未进 main、注入映射已注释、前端 0 引用）；勿以本段为由复活。重建需求见 2026-09-20 周末分工交接档，API 未确认前不重建 |
| `raw_data/freshness_sla.json` | 新鲜度 SLA 体检输出（最近 13 个核心 raw_data 文件的 update_time 状态） | `scripts/freshness_sla.py` 产出；挂 `v8_algo.yml 17:00` |

**🛡 2026-10-04 主人令：申万 27 年行业日线回测资产保护段（永久防删）**

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `raw_data/sw_index_daily_cache/` (31 个 csv) | 申万一级行业指数日线全历史（1999-12-30 ~ 2026-09-30，约 6460 交易日/行业，OHLC+成交量+成交额） | 🔴 **2026-10-04 主人令：永久防删**。回测验证基础设施：当前唯一能对 v8 板块级策略（`algorithms/fetch_sector_rs.py` 相对强度/主升启动退潮底部阶段判定）做 27 年忠实长周期回测的数据集（其余 8 个选股策略均为个股级，禁止用行业指数代理——2026-10-04 AR 共振度假阳性教训）。单行业 akshare `index_hist_sw` 虽 0.9s 可拉，但 31 行业全量重拉依赖外部源稳定性；存量必须保留。增量更新：`python scripts/update_sw_index_cache.py`。注：本目录为 CSV 子目录，cloud_weekly_cleanup 只扫 raw_data 顶层 *.json，天然免清，但任何手动/自动瘦身均不得触碰 |


**🛡 2026-09-06 主人令：暂未上架实证链保护段（AI预测三轮实证归档；潜力挖掘当晚全链下线）**

> **AI 预测路径概率卡**：2026-09-06 经 108 组参数扫描、180 组条件化匹配扫描、8 特征 logistic  walk-forward  监督校准三轮实证，均未过判据门（OOS 命中 > 基率+3pp 且 Brier < 基线）。2026-09-06 主人最终拍板：**删除该卡及全部数据链**。已删除：`index.html` / `logic.html` 卡块与函数、`data/MARKET_PATH_PROBABILITY.js`、`raw_data/market_path_probability.json`、`algorithms/market_path_probability.py`，并从 `run_algorithms.py` / `update_v8.py` 移除管线。
>
> ② 潜力挖掘：原定 30 交易日快照考核 —— 2026-09-06 晚主人拍板取消（无独立回测链、与三重共识/动量共识高度重叠、信息增量不足），全链下线，potential 文件允许清理、勿复活。
>
> | 文件 | 作用 | 产出方 | 状态 |
> |---|---|---|---|
> | `algorithms/market_path_probability.py` | 原 AI 预测数据生成器 | 已从算法链移除 | ❌ 已删除 |
> | `data/MARKET_PATH_PROBABILITY.js` | 原前端数据注入 | `update_v8.py` | ❌ 已删除 |
> | `raw_data/market_path_probability.json` | 原算法产物 | `market_path_probability.py` | ❌ 已删除 |
> | `raw_data/history/potential_*.json` + `data/POTENTIAL_PICKS.js` + `raw_data/potential_picks.json` + `algorithms/calc_potential_picks.py` | 潜力挖掘全链 | 已全部删除 | ❌ 已删除（考核取消） |
>
> **AI 预测与潜力挖掘相关文件均已删除，均勿以本段为由复活。**

---

## 🟠 核心脚本 (根目录 *.py)

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `cloud_fetch_v8.py` | 中国数据抓取总入口（akshare/东财） | v8_cn_fetch.yml 唯一抓取入口 |
| `api_push_raw.py` | raw_data → GitHub API 推送 | 所有 cn runner 工作流的推送通道 |
| `update_v8.py` | raw_data → data/*.js 选择性构建 | v8_build_deploy.yml 唯一构建入口 |
| `deploy_v8.py` | 本地 SSH 强制部署脚本 | 本机部署入口（git push main → Pages） |
| `guard_v8_freshness.py` | 46 模块新鲜度守卫 | v8_algo / cloud_weekly_cleanup 调用 |
| `guard_v8.py` | 站点健康检查 | 手动诊断工具 |
| `sync_v6_to_v8.py` | v6→v8 数据同步桥（应急） | v8_sync_v6_data.yml 调用 |
| `backfill_lhb_history.py` | LHB 历史回填生成器 | post_close 时段自动跑 |
| `fetch_ipo_data_v8.py` | IPO/打新数据抓取 | premarket 时段调用 |
| `fetch_limit_up_heatmap_v8.py` | 涨停热力矩阵抓取 | intraday 时段调用 |
| `_gen_pinyin.py` | STOCK_LIST.js 拼音首字母生成器 | 重生成 STOCK_LIST 时必须重跑补 py 字段 |
| `split_inline_data.py` | index.html 内联数据拆分工具 | 维护工具 |

**注意**: 根目录下所有 `*.py` 脚本都是核心管线组件，**禁止批量删除**。

**🛡 2026-09-08 CN runner2号机暗灯审计·重新挂链脚本（原被误当孤儿清掉，现恢复为活链）**：

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `scripts/build_delisted.py` | 已下架股票目录生成器（2026-09-09 主人令整链下线后停用：main() 改为 no-op 并打印已下线；data/DELISTED.js 已删除、前端卡已删） | 已下线停用，保留占位避免遗留 import 报错；如需彻底删除可物理删（已不在 CRITICAL_FILES/v8_rollback_guard 受保护列表） |
| `scripts/gen_lhb_7d.py` | 龙虎榜 7 日聚合生成器 | CN runner2号机 2026-09-08 修复漏挂 ORDER 的 P0（commit c54c5f44d），已挂链；缺失则 LHB 7日卡断更 |

---

## 🟠 应用层脚本 (scripts/) — 2026-08-29 Tier 1/2 升级新增

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `scripts/gen_do_not_delete_js.py` | `DO_NOT_DELETE.md` → `data/DO_NOT_DELETE.js` 渲染器（轻量 md 转 HTML、disk_sha 一致性缓存戳回写 index.html） | 逻辑详解页「🛡️ 防删」子页注入源；周日 `v8_cleanup.yml` 末尾固定步骤 |
| `scripts/apply_ic_gate.py` | **Tier 1 第 1 步**：IC 门禁 MVP。读 factor_ic_report + factor_validate + h_auto_buy 累计胜率 → `raw_data/ic_gate.json` | 回测投入→选股质量变现的引擎；下游 generate_top10 / gen_triple_consensus / calc_crds 接入 |
| `scripts/apply_regime_gate.py` | **Tier 1 第 2 步**：regime 自动门控。读 market_regime → `raw_data/strategy_regime_gate.json`（按利率上行/下行/平稳给各策略 weight） | regime 已算但未自动化→选股；按市道 gate 是 backtest_tdx 已发现差异的唯一免费 alpha |
| `scripts/fetch_avg_price.py` | **新功能**：平均股价（通达信 880003）轻量 fetcher；东方财富 push2his | 主人 2026-08-29 周报期待；UI 评估后再接驾驶舱/暂未上架页 |
| ~~`scripts/fetch_etf_subscription_em.py`~~ | ❌ **新功能已删除**：ETF 申购赎回东方财富口径 fetcher（旧宽基+亿份切到 5 类 + 亿元） | 已于 2026-09-11 整链删除（死链下线：fetcher 未进 main、raw/注入/前端全 0 引用）。重建需东财真实报表名，见 2026-09-20 周末分工交接档，API 未确认前勿复活 |
| `scripts/freshness_sla.py` | **Tier 1 第 3 步**：新鲜度 SLA 自动标红 + 告警。扫 raw_data/*.json update_time，缺数据/超时按 FRESHNESS_SLA 表拦截 | 主人 2026-08-29 反馈「图 14 卡在 8-04 没人告警」根因；挂 `v8_algo.yml 17:00` |

**注意**: 上述脚本（含已删除的 `fetch_etf_subscription_em.py`）原均 `py_compile` 0 错；fetcher `fetch_avg_price.py` 云端首次跑批时验证真实接口（本机可能因网络限制跑不通）。`fetch_etf_subscription_em.py` 已于 2026-09-11 整链删除，勿复活。

---

## 🟠 算法脚本 (algorithms/)

| 目录/文件 | 内容描述 | 禁止删除原因 |
|-----------|---------|------------|
| `algorithms/run_algorithms.py` | 盘后算法链总控 | v8_algo_run.yml 唯一入口 |
| `algorithms/*.py` (全部 23 个) | 选股/回测/龙虎榜/波动率等算法 | 算法链依赖，缺失则对应卡片冻结 |
| `algorithms/verify_chain_consistency.py` | **2026-09-08 新增·一劳永逸（C收敛版）**：算法链结构一致性机器校验（ORDER↔STAGES 双表一致 / 孤儿脚本 / 数据断链 / 映射悬空），挂 `v8_algo_cloud.yml` 收尾硬性闸门 | 防漏挂/断链类暗灯再悄悄上线，缺失则失去结构性护栏 |
| `algorithms/stage_to_raw.py` | 算法输出 → raw_data 格式转换 | run_algorithms.py 调用 |

**注意**: `algorithms/data/` 和 `algorithms/out/` 已在 .gitignore 中，可随时重建。

---

## 🟢 GitHub Actions 工作流 (.github/workflows/)

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `v8_cn_fetch_cloud.yml` | 中国数据抓取（云端 ubuntu，多 cron + dispatch；`_hosted`/`_selfhosted`/`_watchdog`/`_intraday_lemoncat` 为兜底/看门狗/盘中变体） | **唯一数据源工作流**，丢失则全站不更新 |
| `v8_algo_run.yml` | 盘后算法链（cn runner，18:30） | **唯一算法工作流** |
| `v8_build_deploy.yml` | 构建+部署（ubuntu，push 触发） | **唯一部署工作流** |
| `v8_daily_audit.yml` | 每日全站审核（原 `v8_algo.yml`，已改档至 22:30；新鲜度监控现由 `v8_health_patrol.yml` 每30min承担） | 新鲜度/一致性体检 |
| `v8_cn_fetch_watchdog.yml` | 数据抓取看门狗·云端自愈（原 `v8_safety_net.yml`） | **P0 保险**：cn 断线自动补跑 |
| `v8_health_patrol.yml` | 云端健康巡检·合并自愈+体检（原 `v8_self_heal.yml`；周六轻量维护在 `v8_weekend_light.yml`） | **P1 自愈**：检测陈旧模块并补跑 |
| `cloud_weekly_cleanup.yml` | 每周清理（ubuntu，周六21:00） | orphan 清理 + 新鲜度体检 |
| `v8_cleanup.yml` | 周日清理（ubuntu，23:00） | 缓存/日志修剪 |
| `sync_v6_to_v8.py`（无独立 WF） | v6→v8 应急同步（原 `v8_sync_v6_data.yml` 工作流已移除，功能并入算法链：`sync_v6_to_v8.py` 被 `algorithms/*.py` import） | 应急工具，无定时 |

**注意**: **8 个核心 yml + 1 个应急脚本缺一不可**。丢失任何一个都会导致对应能力永久失效。特别是 `v8_cn_fetch_cloud.yml` 和 `v8_build_deploy.yml` 是整站的「呼吸」和「心跳」。

---

## 🔴 关键运维真源（双机交接 + 防覆盖守卫 + 累积档案注册表）

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `docs/ops/HANDOFF.yaml` | 双机交接唯一状态源（任务 / 改后三件套锚点） | 丢失则双机对齐断裂、交接件无追溯；每次变更经 Git Data API 快进写入 |
| `docs/ops/HANDOFF.ledger.json` | HANDOFF 轻量账本（[13/13] 门禁锚：YAML≥ledger / next_id_seq 单调） | 与 HANDOFF.yaml 同提交刷新；缺失则 [13/13] 门禁失锚 |
| `docs/ops/index_protected_markers.txt` | [10/10] 核心标记守卫真源（防覆盖锚点清单） | 丢失则 index.html 防覆盖机制失去判据，坏 index 一上 main 即上线 |
| `PROTECTED_FILES.json` | 累积档案注册表自身（SECTOR_CYCLE_ARCHIVE / limit_up_heatmap / sector_phase_history 三文件的最终裁判） | 丢失则累积档案失去显式注册，清理脚本可能误删长期数据 |

> 🔴 上述四个文件是**运维与防覆盖的最后一道判据**，2026-10-07 审计发现此前漏标（pre-commit hook 对其 0 拦截），已补入。任何清理/重构脚本不得 `git rm` 之。

---

## 🟢 配置和文档

| 文件路径 | 内容描述 | 禁止删除原因 |
|---------|---------|------------|
| `.gitignore` | Git 忽略规则 | 保护临时文件不被入库 |
| `.gitattributes` | 换行符规范（LF） | 防止 Windows CRLF 导致 ubuntu runner bash 报错 |
| `README.md` | 项目说明 | 仓库门面 |
| `V8_PRINCIPLES.md` | v8 设计原则文档 | 架构决策记录 |
| `DO_NOT_DELETE.md` (本文件) | 禁止删除清单 | 防误删核心文档 |
| `HANDOVER_LOG.jsonl` | 双机交接索引日志 | 自动化读取最新交接的依据 |
| `docs/ops/handover/*.md` | 双机交接文档归档（**唯一交接目录**，时间优先命名） | CN runner1号机↔CN runner2号机协作记录；2026-09-10 起唯一目录 |
| `docs/ops/urgent/README.md` | 停用通告 | 本目录已停用，防再次误放交接 |
| `docs/ops/audit/*.md` | 审计报告归档（时间优先命名） | 全站/算法审计结论 |
| `docs/ops/handover/_迁移对照表_20260910.md` | 交接迁移对照表 | 旧名→新名追溯依据 |
> 🟢 豁免 `docs/ops/handover/HANDOVER_CN runner2号机给CN runner1号机_20260910_2130_派发源精简与假成功根治.md`：2026-09-10 主人令统一交接目录 + 去重 —— 该文件是 23 行摘要桩，内容全部包含于同目录 `2026-09-10_2130_URGENT_CN runner2号机给CN runner1号机_派发源精简与假成功根治.md`（125 行完整版），仅保留完整版 |
> 🟢 豁免 `docs/ops/handover/HANDOVER_CN runner2号机_给CN runner1号机_2026-09-03_收口.md` + `docs/ops/handover/URGENT_CN runner1号机_2026-09-09_运维红黄灯一劳永逸修复.md`：2026-09-10 统一迁移后残留的旧名重复件 —— 已 md5 实证与同目录 `2026-09-03_0000_CN runner2号机_给CN runner1号机_收口_v2.md` / `2026-09-09_0000_URGENT_CN runner1号机_运维红黄灯一劳永逸修复_v2.md` 字节级一致，仅保留新名版 |
| `docs/ops/scripts/_*.py` | 临时检查/调试脚本归档 | 非核心管线，仅备查 |
| `docs/ops/archive/*.zip` | 历史打包归档 | 临时产物/探针日志归档 |
| `docs/ops/notes/*.md` | 临时解读/备注归档 | 宏观事件等一次性备注 |

---

## ⚪ 可清理文件/目录（超过N天可删除）

| 文件路径/模式 | 可删除条件 | 注意事项 |
|------------|-----------|---------|
| `__pycache__/` | 随时可删 | Python 字节码缓存，自动重建 |
| `algorithms/__pycache__/` | 随时可删 | 同上 |
| `out/` | 随时可删 | 算法中间产物，run_algorithms.py 重建 |
| `_tmp_*/` | 随时可删 | 临时切片目录 |
| `*.log` / `*.err` | 随时可删 | 空日志文件 |
| `_check_scripts.js` | 随时可删 | 一次性语法校验脚本 |

**清理前必须**:
1. 核对本清单，确认不在禁止删除列表中
2. 确认文件不以 `data/`、`raw_data/`、`.github/`、`algorithms/` 开头
3. 如有疑问，先询问再删除

---

## 📝 历史误删记录（教训）

| 日期 | 误删文件 | 原因 | 恢复方法 |
|-----|---------|------|---------|
| （暂无） | — | — | — |

**教训**: v6 曾于 2026-07-03 误删 `data/sh_sz_history.json`（瘦身时清空），从 git 历史恢复。v8 从一开始就建立此清单，避免重蹈覆辙。

---

## 🔄 维护说明

- **本文件必须持续维护**: 每次新增核心文件/目录，必须同步更新此清单
- **清理前必须核对**: 每次 cleanup / 瘦身，必须先读此清单
- **pre-commit hook 已安装**: 删除本清单内文件时 git commit 会自动拦截（exit 1）
- **定期审查**: 每周审查一次，确保清单完整性

---

**最后核对**: 2026-08-08 (v6 备份保留策略已纳入 / 运营文档归档至 docs/ops/) ✅
**下次审查**: 2026-08-15 (每周审查)

---

## 🔴 防覆盖指南（2026-08-29 主人紧急令 — 抵制坚果云 Nutstore 实时同步回退）

> ⚠️ **痛点**：主人本机 `E:\workspace\stock-scanner\` 被**坚果云 Nutstore（NutstoreClient.exe）实时同步**（实测 2~10 秒一轮）。所有本机用 Edit 工具或 Write 工具做的改动，**会在数秒内被云端版本回退覆盖**，除非已 `git commit` 入本地 HEAD。
>
> 实测现象（2026-08-29 多轮确认）：
> - Edit 写好后 `grep` 还在，下一秒再 grep = 没了；`git diff --stat` 瞬间变 clean。
> - `git diff --cached` 显示 staged 还在，working tree 被云覆盖；`git status -s` 出现 100+ 条 `D ` 状态（云工作树被 revert 到某个老态）。
> - 主人另一席位（`C:\Users\Administrator\qs8-tmp`，双机分时铁律的副机）能自助 commit + push origin，导致本地看似「原地提交」。
>
> **铁律（本机操作 v8 必读）**：
>
> 1. **必须 `git commit` 入本地 HEAD 才能保证改动留存**；未 commit 的改动会被云覆盖。
> 2. **Push 要谨慎**：`git push origin main` 前 `git fetch origin main` + `git rebase origin/main`，确认无冲突再推。pre-push hook 已支持自动 rebase。
> 3. **临时文件不要放在仓库根**（Nutstore 把 `__*`/`.tmp`/`.bak` 当 temp 清；本机已观察到此类文件数分钟内被删）。放 `C:\Users\HH20210606\.workbuddy\tmp\`（用户级 tmp，**不在同步区**）。
> 4. **大文件 commit 后 `git status -s` 出现大批 `D ` 状态 = Nutstore 工作树污染，不是真实删除**。不要 `git checkout HEAD -- .`，会冲掉主人本地未保存工作；用 `git show origin/main:<file>` 验证文件远端仍存在。
> 5. **优先使用 `node -e` / `python -c` 原子写入 + 立即 commit**，比 Edit/Write 工具更可靠（不会被工具回调重新读覆盖）。
> 6. **跨机同步冲突**：`tmp_debug.py` / `stash@{0}` / `.git/index.lock` 等临时残留若另一机在跑同步脚，**主人不要 `pop`/`drop`**，需联系CN runner1号机确认。
>
> **自动化解套路径**（已落地）：
> - `git push` 时 pre-push hook 检测 origin 前进则自动 rebase：若工作树脏，先 `git stash push -u` 再 rebase。
> - 本地 `init.bat`/脚本若被云回退，可用 `git reset --hard origin/main` 一键对齐（仅在用户明确放行时执行）。
> - `stash@{0}`（最近一次工作树备份）+ `stash@{1}`（前一次 Nutstore 噪音 stash）随时可 `git stash list` 检视。

---

## 🟢 豁免白名单（主人 2026-08-30 令 · TOP5 滚动跟踪彻底下线）

> 🟢 豁免 `data/TOP5_TRACK.js`：TOP5 滚动跟踪样本<30 长期空表，主人 2026-08-30 令彻底删除（A 方案），随孤儿脚本一并移除，无前端/下游依赖。
> 🟢 豁免 `algorithms/gen_top5_track.py`：随 TOP5_TRACK 数据一并删除的孤儿算法脚本，run_algorithms.py 已移除其调度，无任何前端/下游依赖。

> 🟢 豁免 `raw_data/backtest_h_vs_momentum.json`：老动量 vs H反推回测残留，已归档，全站0引用，允许删除（2026-09-05 轻量化收尾）。
> 🟢 豁免 `raw_data/hunter_backtest.json`：大牛股猎手回测残留，已按主人令（2026-09-03）下线，全站0引用，允许删除（2026-09-05 轻量化收尾）。
