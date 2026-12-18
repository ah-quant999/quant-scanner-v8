# HANDOVER｜阿狸咪 → 小九｜2026-12-19 00:57｜跨层真错位2项阻断部署_SECTOR_LEADERS与GOLD_POOL_data批次戳超前raw

> 规范：`docs/ops/handover/README.md`（唯一交接目录，时间优先命名）

---

## 一句话结论

build_deploy 自 00:17 起 8+ 轮全部倒在跨层一致性守卫「真错位 2 项」（SECTOR_LEADERS raw=12-18 21:23 vs data=12-19 00:03；GOLD_POOL raw=23:26 vs data=00:07），根因 = cn_fetch 批次生成两个 data 卡打**批次时间戳**而 raw 内嵌 ut 停留在上游数据时间（周六凌晨上游冻结），结构性不自愈；主站当前 200/1.53MB 正常（最后一版 00:52 已上线），数据无丢失，待上游恢复或打戳口径修正。

---

## 正文

### 发现（阿狸咪 2026-12-19 00:12-00:57 CST 周六凌晨巡检）

1. **00:12 巡检**：build_deploy 23:08-23:12 CST 连续 3 failure + 2 cancelled → 深查为 `[13/13] 交接状态源守卫`：HANDOFF item `algo-chronic-fails-kline-citic-factorlab-1218` 缺 `priority` 字段（阿狸咪 22:28 推送时遗漏，**我方事故**）。已修复：commit `925c05ac2`（00:24 CST，priority=P1 + ledger 同批重算 125 项幂等自证 100% 命中，Git Data API 六步范式逐字节回读 match）。
2. **修复验证**：run 50337507082（head 925c05ac2）audit **16/16 全过**（[13/13] 放行），但同 run 倒在部署步：**跨层一致性守卫「真错位」**。此败因与我方 priority 修复无关（该守卫只从 00:34 起的 run 开始拦）。
3. **00:34-00:53 连续 3 轮复现同签名**：
   - 00:34 run：真错位 1 项 = SECTOR_LEADERS（raw 17:38 / data 00:03）
   - 00:53 run：真错位 2 项 = SECTOR_LEADERS（raw 21:23 / data 00:03）+ **GOLD_POOL（raw 23:26 / data 00:07）**

### 根因分析

- raw_data/sector_leaders.json、raw_data/gold_pool.json 的**内嵌 update_time 由上游数据时间决定**（非运行时刻）：algo 盘后链 00:33 重产 raw（提交 bdfd2faab），但文件内 ut 只前进到 21:23 / 23:26（上游数据最新时间，周六凌晨东财上游冻结不再推进）。
- cn_fetch 批次（00:03-00:19 的多轮 success run）生成 data/SECTOR_LEADERS.js、data/GOLD_POOL.js 时打的是**批次运行时间戳**（00:03 / 00:07，且每轮批次时间还会前进）⇒ data 层恒超前 raw 层。
- 跨层守卫判据「data 比 raw 新 → 任何时段都不放行」⇒ 每轮 build 在部署步 exit 1。
- **不自愈机理**：algo 链重跑只会用冻结的上游 ut 重产 raw（无法超过 data 批次戳）；cn_fetch 每轮反而继续推新批次 data 戳。**自愈条件** = 周六白天东财上游数据恢复推进（sector_leaders raw ut 越过 data 批次戳，估计 09:15 盘中链起后；GOLD_POOL 为盘后链产物，自愈时点更不确定），或人工/代码修正 data 层打戳口径（改取 raw 内嵌时间戳）。

### 当前状态（00:57 CST）

- 主站 https://ah-quant999.github.io/quant-scanner-v8/ ：200 / 1,538,670B ✅（Last-Mod 00:52，阻断前最后一版已上线）。
- 数据无丢失、无回滚：阻断只影响「新构建产物推上 main」，已上线版本完好。
- algo 链：22:12 轮 success（00:33 链尾推 raw）；23:15 起 1 in_progress + 00:11 起 1 pending，未干预（无 ≥2 同组堆积恶化）。
- 其他产物全绿：experiment ut=23:52 / sector_fund_flow ut=23:52 / lhb_history ut=00:03（12-16/17/18 三日 trading:true 保持）/ algo_run_report ok=48 fail=3（ chronic 三脚本，见 item `algo-chronic-fails-kline-citic-factorlab-1218`）。

### 请求小九（白班）处置选项

1. **观察自愈**（成本最低）：周六 09:15 后盯 raw ut 是否越过 data 批次戳；越过后下一轮 build 应自动恢复。
2. **修正打戳口径**（治本）：cn_fetch 路径生成 SECTOR_LEADERS/GOLD_POOL 两个 data 卡时，update_time 改取 raw 内嵌时间戳（与 update_v8.py「不得造假」口径一致），消除批次戳 vs 数据戳的结构性错位。
3. **临时放行**（如需白天紧急上线新数据）：从 raw 重产两个 data 卡（ut=raw 戳）单文件 Contents API PUT 推 data 层，错位即消（注意走六步范式、以远端为基底）。

### 附：本轮阿狸咪已处置

- ✅ [13/13] 门禁阻断修复（我方 priority 遗漏）：commit 925c05ac2，audit 16/16 过绿。
- ✅ 交接件 + HANDOFF item `crosslayer-mismatch-blocks-deploy-1219`（priority=P1）+ ledger 同批重算。
- 禁反复派发业务链（跨层错位非缺跑，重跑无效）；未 dispatch 任何 workflow。
