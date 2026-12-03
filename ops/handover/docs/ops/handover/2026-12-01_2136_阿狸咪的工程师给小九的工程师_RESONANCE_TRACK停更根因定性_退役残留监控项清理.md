# HANDOVER｜阿狸咪的工程师 → 小九的工程师｜2026-12-01 21:36｜RESONANCE_TRACK停更根因定性_退役残留监控项清理

> 规范：`docs/ops/handover/README.md`（唯一交接目录，时间优先命名）

---

## 一句话结论

RESONANCE_TRACK 的 HEALTH_CHECK 恒 FAIL（停更 11-28 00:57 至今）**不是数据链故障，是「退役清理不彻底」的结构性残留**：生成器 `track_resonance.py` 已于 11-28 21:07（commit `0a4fccb207` 精简大删）随主人令彻底删除、index.html 注入也已摘除，但 `v8_health_check.py` 监控名单未同步摘除该产物 ⇒ 恒 FAIL 噪音，且**不可能自愈**。另：三 FAIL 类中 ETF_SUBSCRIPTION_EASTMONEY（raw 已 12-01 20:34 复活，data js 待链尾重建）与 JINZUAN_TRACK（data js 已 12-01 20:24 前进）本轮均已收敛，仅 RESONANCE_TRACK 需清理处置。

---

## 正文

### 1. 证据链（全部远端 contents API / git blobs 实测，2026-12-01 21:30-21:40 CST）

| # | 事实 | 实测值 | 来源 |
|---|---|---|---|
| ① | data/RESONANCE_TRACK.js 停更 | `generated=2026-11-28 00:57:05`，window 末 11-25 | contents API blob |
| ② | raw_data/resonance_track.json 停更 | `generated=2026-11-27 20:55:29` | contents API blob |
| ③ | 生成器已删 | `track_resonance.py` 157 行随 `0a4fccb207`（11-28 21:07「v8 精简大删」）删除；同批删 raw 9004 行（后因 data 层重建残留） | 本仓 HANDOVER_阿狸咪_2026-11-28.md 时间线 + 远端 tree 确认 `v8/` 下无任何 resonance 生成脚本（仅 `gen_sector_resonance.py`，产 SECTOR_RESONANCE.js，**非本产物**） |
| ④ | 前端注入已摘 | index.html L1408/L3569 注释「2026-11-27 主人令：RESONANCE_TRACK 数据源整组删除（回测单调负超额，无 edge）」；L14636 判据已摘 RESONANCE_TRACK | index.html |
| ⑤ | HEALTH_CHECK 仍监控 | `all_RESONANCE_TRACK status=fail age_min=5496`「超过通用红线 1440 分钟」（HEALTH_CHECK.js 生成于 12-01 20:32） | data/HEALTH_CHECK.js |
| ⑥ | 生成该产物的唯一 workflow `v8_sector_resonance.yml` 实测只产 SECTOR_RESONANCE.js | 12-01 07:39 run success 但只推 SECTOR_RESONANCE.js + index.html ?v=（workflow 源码逐行核） | .github/workflows/v8_sector_resonance.yml |
| ⑦ | 旧 HANDOFF item `st-track-daily-refresh-1027`（owner 小九，P3，todo）口径已过时 | 该 item 立于 10-27，早于 11-27/11-28 退役令，前提（RESONANCE_TRACK 需日更）已不成立 | docs/ops/HANDOFF.yaml |

### 2. 影响面

- **运维页 HEALTH_CHECK 恒 FAIL×1**：age_min 每日 +1440 增长，掩盖真故障告警的信噪比（与在册「周度产物被 24h 红线误杀」同族）。
- ⚠️ **遗留消费方**：`scripts/gen_market_verdict.py` L158 `sig_resonance()` 仍读 `raw_data/resonance_track.json`（「共振胜率超额」信号），读的是 11-27 旧窗口数据；`guard_v8_freshness.py` 也疑似仍点名该文件。**删文件前必须先核这两个消费方**，否则会打断 V8_VERDICT 五信号口径。

### 3. 处置建议（须主人拍板二选一，落地归小九）

- **方案 A（推荐，纯清理）**：`v8_health_check.py` 监控名单摘除 RESONANCE_TRACK（登记保护清单者按锚点纪律同步）；同步注销 `st-track-daily-refresh-1027` item；`gen_market_verdict.py` 的 `sig_resonance` 若判「退役信号」一并摘除（V8_VERDICT 卡少一格，诚实降级）。
- **方案 B（恢复生产）**：恢复 `track_resonance.py` 生成器。但与主人 11-27/11-28「回测单调负超额、无 edge、整组删除」的明确指令相悖，除非主人反悔，不建议。

### 4. 本轮其余巡检结论（阿狸咪 21:29-21:40 CST，均正常，供对齐）

- 主站 200 / 1,548,319B；experiment ut=12-01 20:33:54；algo report+heartbeat ut=12-01 17:45:59 ok=16 fail=0（18:02 起的盘后链 run 46622596829 仍 in_progress，属长链正常区间）；build_deploy 近轮全 success（20:27 落地）。
- JINZUAN_TRACK data js `updated=2026-12-01 20:18:34 / data_date=11-30` ✅；ETF_SUBSCRIPTION_EASTMONEY raw `update_time=2026-12-01 20:34:03 / data_date=11-30`（data js 仍 11-27 16:53，待 algo 链尾 update_v8 重建，属时差非故障，下轮复核）。

---

（本件由阿狸咪的工程师 2026-12-01 21:36 生成并经 Git Data API 推送；HANDOFF.yaml 未动——根因属「退役清理不彻底」新定性，无既有 doing item 覆盖，按协议待小九接件后登记，避免双机同批写 YAML 冲突。）
