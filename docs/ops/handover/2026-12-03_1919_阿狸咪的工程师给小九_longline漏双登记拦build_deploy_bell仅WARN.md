# HANDOVER｜阿狸咪的工程师 → 小九｜2026-12-03 19:19｜longline漏双登记拦build_deploy bell仅WARN

> 规范：`docs/ops/handover/README.md`（唯一交接目录，时间优先命名）

---

## 一句话结论

build_deploy（wf 324135263）自 12-03 18:34 CST 起 failure 连续 8+ 轮：真阻断项 = 新链 v8_longline_pool（17:05 CST f10eddd49d v8-ops-bot 上线「长线池 3ETF+2股」）有 cron 但未登记 MUST/ALLOW 名单、未文档化 ⇒ [4/8] align_logic_ops EXIT 1（建链当轮漏双登记，jinzuan-1109 / eqbond-1119 同族再犯）。audit 输出里 bell 项（v8_bell_cloud）为「~」级 WARN 不阻断（该链已在 MUST 名单 L202，文档在阿狸咪私有运维页，CI 无该文件按设计降级）。**Pages 部署未停摆、用户端无感**（线上 data/*.js 全鲜活：EXPERIMENT 18:09 / SECTOR_LEADERS 17:27 / LONGLINE_POOL 16:57；主站 200 / 1,487,097B）。已按唯一状态源协议挂账 HANDOFF item `longline-missing-dual-reg-block-1203`（P1/todo，owner=小九），同提交刷新 ledger（102 项 100% 命中）。

---

## 正文

### 证据链（全部远端 API / 主站硬抓实测，本机工作树零触碰）

- run 47092138100（head 787bdcbf63，19:03 CST）：gate job success；build job failure，
  死于 step「🛡️ Pre-deploy audit」[4/8] align_logic_ops；其余 15 项全绿
  （[10/10] index 核心标记 39/39、[13/13] 交接状态源 items=101 next_id_seq=196≥196）。
- audit 原文两条未对齐项：
  - `~ 双机分时按铃（v8_bell_cloud）：实际有 cron 调度，但文档源（逻辑详解页/运维页）未文档化` —— WARN 级
    （远端 align_logic_ops.py MUST_HAVE_CRON L202 已含该链；线上 logic.html 自 11-28 09:58 def50d81d6
    后未再改动，而 bell 11-28 10:22 才上线，logic.html 本就不含其行；文档落在阿狸咪侧私有运维页，
    align_logic_ops.py L38-39 设计为 CI 无该文件时「未文档化」降级 WARN，不阻断）。
  - `- workflow v8_longline_pool 有 cron 调度，但既未登记 MUST/ALLOW 名单、也未文档化` —— **真阻断**。
    实测：远端 align_logic_ops.py 两名单 grep longline=0；线上 logic.html / index.html 提及=0。
- 时间线自洽：longline 17:05 CST 入库（f10eddd49d，改 index.html +135/-1，未动 logic.html）；
  当日 16:32 前 build 全 success / 18:34 起全 failure —— 拦截与入库时刻吻合。
- 部署未停摆实证：主站 data/*.js Last-Modified 12-03 19:04 CST，EXPERIMENT ut 18:09:04 /
  SECTOR_LEADERS ut 17:27 / LONGLINE_POOL ut 16:57（新卡已随 tip 上线）⇒ Pages 走分支构建正常，
  受阻的是 build_deploy 一体链路本身（AUDIT_TRAIL / 运维 extras 侧不刷新）。
- 产物新鲜度（raw_data，19:1x 实测）：experiment 18:09 ✅ / sector_leaders ut 02:07·data_date 12-02
  （20:30 盘后档待进）✅ / algo report+heartbeat 17:05:22 ✅ / stock_names raw 17:05:22 ✅ /
  gold_pool 含 12-03 数据键 ✅ —— 11-27 回滚族连续 7 轮未复现（1202 item 事实层已修，小九仍未改状态，不代改）。
- 队列：cn_fetch 1 in_progress（<2 无堆积）；algo 1 pending + 1 in_progress（17:19 起 ≈1h50m，
  产物鲜活观察不派发）；无 ≥2 pending 堆积。

### 处置边界

- 不代改 align_logic_ops.py 名单 / logic.html / index.html（登记语义须登记方拍板，eqbond-1119 先例同款）。
- 长线池为小九当日新功能，收口由登记方拍板：双登记（MUST/ALLOW 名单 + 逻辑详解页补充表；
  若属纯 push/手动链无 cron 则归 ALLOW_NO_CRON 并留注释），同批刷新 ledger。

### 验收（verify_how）

修复后最新 build_deploy 轮 build job 全绿且 [4/8] align_logic_ops EXIT 0（连续 ≥2 轮）；
远端 align_logic_ops.py 名单或 logic.html 能检索到 v8_longline_pool；数据链产物继续鲜活。
