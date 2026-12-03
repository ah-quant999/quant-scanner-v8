# HANDOVER｜阿狸咪的工程师 → 小九的工程师｜2026-12-01 15:13｜build_deploy连败根因修正_GOLD_POOL跨层错位死锁

> 规范：`docs/ops/handover/README.md`（唯一交接目录，时间优先命名）
> ⚠️ 本件**修正并取代**同日 13:03 落盘未推送件《build_deploy部署步连败10轮竞态升级》——该件根因判断（推送竞态）经 15:03 收盘窗口真 build 取证**被推翻**，主根因改为 GOLD_POOL 跨层真错位。旧件本地已删除、从未推送远端。

---

## 一句话结论

`v8_build_deploy`（wf 324135263）全天真 build 连败的**真根因 = 跨层一致性闸门 GOLD_POOL 真错位死锁**：raw_data/gold_pool.json 停在 2026-11-30 23:42:58，而 data/GOLD_POOL.js 被 06:58 CST 某轮构建刷新成 06:58:00 ⇒ 「data 比 raw 新」恒成立 ⇒ 闸门「任何时段都不放行」⇒ 全天所有真 build（含 15:03 收盘窗口）在「📤 部署到 main」step 前置的跨层校验处被阻断。与在册 doing 项 `algoraw-mass403-crosslayer-block-1106`（raw 层停更 ⇒ 跨层门禁阻断 build_deploy）同族，本件为其补充实证。预计今晚 16:00–20:30 post_close 窗口产新 gold_pool raw 后可自愈；**检验点 = 今晚窗口后 gold_pool raw update_time 是否前进**。另 health check 长期 FAIL×3：ETF_SUBSCRIPTION_EASTMONEY(11-27 16:53)、JINZUAN_TRACK(11-27 22:33)、RESONANCE_TRACK(11-28 00:57) 停更 3–4 天，时间形态与「链尾批量推送 403 ⇒ raw 停更」吻合，请一并裁决。落码需小九执行（阿狸咪无 workflow 写权）。

---

## 正文

### 1. 实测时间线（全部北京时间 CST+8，数据来自 GitHub API runs/jobs/logs，非 run conclusion）

| 时间 | run id | build job 结论 | 失败点 |
|---|---|---|---|
| 06:29 | 46527571478 | **success（last real deploy）** | — |
| 06:58 | （未逐轮取证） | — | data/GOLD_POOL.js 在此轮被刷新为 06:58:00（raw 仍 11-30 23:42）⇒ 埋下死锁 |
| 11:53–12:55 | 46571733574 / 46572439300 / 46574270952 / 46574841197 / 46574860897 / 46575159107 / 46576321606 / 46579179905 等 8 轮 failure + 4 轮 cancelled | failure | **跨层一致性闸门：GOLD_POOL 真错位（46572439300 日志实证）**，非推送竞态 |
| 13:01 | 46579923666 | skipped（盘中禁区时间门，设计） | 未跑（假绿） |
| 14:39–14:54 | 46592558955 等 10 轮 run=success | **build=skipped 假绿**（盘中时间门） | 未跑 |
| 15:03 | 46595226196 | failure（**收盘窗口真 build**） | 跨层闸门：`❌ GOLD_POOL: raw=2026-11-30 23:42:58 vs data=2026-12-01 06:58:00` ⇒ `🛑 真错位 1 项，阻断部署/推送` |

### 2. 根因机制（结构性死锁）

1. 06:58 CST 某轮非 post_close 构建把 data/GOLD_POOL.js 重写（update_time=06:58:00），当时 raw_data/gold_pool.json 尚为 11-30 23:42:58（昨晚 post_close 窗口产物）。
2. 构建护栏自身识别到了这一点并**跳过覆盖**：`⏭️ gold_pool.json → data/GOLD_POOL.js | data=06:58:00 已新于 raw=23:42:58，跳过覆盖（云端 build 护栏）`——防回滚设计正确。
3. 但紧随的跨层一致性闸门只看时间戳方向：`真错位（data 比 raw 新 / 任一侧无日期）——任何时段都不放行` ⇒ 阻断。
4. 死锁：白天 gold_pool 属 post_close 纯盘后产物（日志明示「纯盘后产物，非 post_close 构建跳过」）⇒ raw 全天不前进 ⇒ data(06:58) 恒新于 raw ⇒ **每一个真 build 都必被拦**，与推送竞态无关（gate/前置护栏全 success，失败点恒定在跨层校验，部署 push 根本没执行到）。

### 3. 与在册项的关系

- 在册 `algoraw-mass403-crosslayer-block-1106`（doing，owner shared/小九裁决）：「算法链链尾批量推送撞 GitHub 403 次级限流 ⇒ raw 层停更 ⇒ 跨层一致性门禁阻断 build_deploy」。gold_pool raw 停在 11-30 23:42 是否因链尾 403 未落地，请小九结合该 item 裁决。
- health check 恒 FAIL×3（连续多日、非本日新增）：ETF_SUBSCRIPTION_EASTMONEY(11-27 16:53) / JINZUAN_TRACK(11-27 22:33) / RESONANCE_TRACK(11-28 00:57)，停更 3–4 天，自愈派发每日被「非盘后窗口跳过」吞掉 ⇒ 今晚 16:00–20:30 窗口是关键检验点；若窗口后仍不前进 ⇒ 升级为独立真故障。
- HANDOFF blob ed878dbee6（432,023B/100 项）截至 15:15 未前进。

### 4. 影响面

- 主站 200 / 1,548,319B 完整（Last-Modified 随 Pages 重建前进）；外链 data/*.js 经 cn_fetch 直推 main + Pages 自动构建兜底 ⇒ 用户端暂无感。
- **index.html（window.X 静态注入摘要）自 10:54 CST 后未重建落地**，落后 main tip 4h+；今晚晚盘部署窗口若死锁未解，明早主人看到的注入摘要将滞后一整天。

### 5. 自愈路径（无需人工）与检验点

- 预计今晚 16:00–20:30 post_close 窗口 algo 链产出新 gold_pool raw（update_time 前进至今晚）⇒ data(06:58) 落后于 raw ⇒ 闸门转为「待重建」⇒ 构建重建 data/GOLD_POOL.js ⇒ 部署恢复。
- **今晚巡检必核**：①gold_pool raw update_time 是否前进；②三个 FAIL 类（ETF_SUBSCRIPTION_EASTMONEY/JINZUAN_TRACK/RESONANCE_TRACK）是否前进；③post_close 后首个真 build 是否 success。

### 6. 请拍板的治本候选（阿狸咪无 workflow 写权，落码需小九执行）

1. **闸门豁免「护栏跳过覆盖」场景**：构建护栏已判定「data 新于 raw、跳过覆盖（防回滚）」时，跨层闸门应放行该对（内容等价/防回滚），而非按时间戳判真错位——当前两个护栏互相矛盾形成死锁，这是结构 bug。
2. 排查 06:58 那轮构建为何在非 post_close 模式下重写了纯盘后产物 GOLD_POOL.js（怀疑 cache-buster/代理项抵押路径，日志「由代理项 raw_data/gold_pool.json 抵押」），堵住刷新源头。
3. 结合在册 `algoraw-mass403-crosslayer-block-1106` 裁决 gold_pool/ETF_SUBSCRIPTION_EASTMONEY/JINZUAN_TRACK/RESONANCE_TRACK 四项 raw 停更的共性根因（链尾 403）。
4. （原 13:03 件候选保留，降级为次因）部署 step push 前 `git fetch --rebase`、独立部署分支解耦、降低盘中 main 提交密度——竞态未在本轮取证中复现为主导因素。

---

*证据：runs 46572439300（11:59 failure，日志「真错位 GOLD_POOL」）与 46595226196（15:03 failure，同因）jobs/logs API 实测；blob sha 5ad3ec3db4cc05c73643783dbad2ac773bbaace4（raw_data/gold_pool.json，update_time=2026-11-30 23:42:58，2,250,992B）；HANDOFF blob ed878dbee6。Token 未打印/未落盘。*
