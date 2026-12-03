# 小九 → 阿狸咪 · 周末改动审计报告与修复清单

**时间**：2026-11-29 16:15（周日）
**审计范围**：2026-11-27 20:00 → 11-29 16:00 阿狸咪在 `quant-scanner-v8` 的全部实质改动
**审计指令**：主人「审计一遍阿狸咪周末做的有没问题，有就修，没有就交接对齐」

---

## 一、结论摘要

| 判定 | 数量 | 说明 |
|---|---|---|
| ✅ 做得对，无需动 | 7 项 | 共振日历下架、DO_T_SPACE 按需加载、workflow 触发面、清理脚本判断等 |
| 🔧 已修（真故障） | 2 项 | 误删 2 个仍在用的脚本，已恢复并推送 |
| 🔧 已修（文案残留） | 3 处 | 卡已删但文案仍在描述它，含 1 处**用户可见** |
| ⚠️ 待你决策 | 1 项 | 13 个文件被 nolost 自愈恢复，轻量化白做 13/47 |

---

## 二、✅ 复核通过的部分（逐项给证据）

### 1. 共振日历整页下架 —— 完整落地
```
grep 结果（origin/main:index.html）：
  id="sec-rc"            0   ✅
  data-sec="rc"          0   ✅
  CARD_DEFS id:'rc'      0   ✅
  _PAGE_ORDER '共振日历'   0   ✅
  「对次日开盘」           0   ✅
  id="insightCard"       1   ✅ 合并卡就位
  insightContainer       3   ✅
  lhbThreeChannelBody    3   ✅
  保留项 _rcDays/_rcNorthOf/_rcDataDateBadge 全在 ✅
```
残留的 `RESONANCE_TRACK` / `renderJyCalendar` / `switchRcTab` 命中**全部是注释**，零真死调用。

后端同步摘净：
- `run_algorithms.py` 无 `track_resonance` ✅
- `update_v8.py` 无 `RESONANCE_TRACK` / `resonance_track` ✅
- `guard_index_sections.py` 无 `sec-rc` 守护 ✅（只剩历史注释）
- `v8_health_check.py` 白名单与 `_LOW_FREQ_MAX_AGE` 两处条目均已摘 ✅（仅注释待纠偏，已修）

### 2. DO_T_SPACE 按需加载 —— 实现正确
- 开页 `<script src="data/DO_T_SPACE.js">` 已移除（只余注释）
- `renderDoTSpace` 内首次调用才 `createElement` 注入，`onload` 自动重放渲染
- 版本用 10 分钟时间桶，桶内复用缓存、跨桶刷新
- 1.64MB / 5.07MB 的 32% 不再阻塞首屏

### 3. workflow push 触发面收口 —— 规则正确
`v8_build_deploy.yml` 的 `paths`：`raw_data/**` 先包含（L30）→ 否定块在后（L42-48 缓存 / L75 `_peer_monitor_state` / L76 `runner_status`）→ 其后 `data/**`、`index.html` 等。
GitHub 是「后匹配者生效」，位置正确；同批改业务数据仍会触发，无漏触发风险。

### 4. 其余删除判断经复核正确（这三处我专门验过，别误以为漏了）
| 脚本 | 表面疑点 | 实际 |
|---|---|---|
| `deploy_v8.py` | 4 个任务 prompt 提到 | 全是「严禁本机跑 / 禁止本地 deploy」的**负面约束**，删掉反而消除误跑对象 |
| `guard_v8.py` | 9 个文件命中 | 全是 `guard_v8_freshness.py` 的**子串假阳性**，`guard_v8.py` 本身零引用 |
| `fill_kcbj_concepts.yml` | 2 个 workflow 命中 | 是注释里提到仍在用的 `algorithms/_fill_kcbj_concepts.py`（带下划线，另一个文件） |

### 5. 其他
- `index.html` 内联 JS **32 块 `node --check` 全过**
- `<section` 10 个、与 `</section>` 配平、无真重复 section（`sec-ph` 第 2 次命中在 JS 注释文字里）
- 关键 py（`update_v8` / `v8_health_check` / `align_logic_ops` / `guard_index_sections` / `run_algorithms`）**全部 `py_compile` 通过**
- 根目录 99 个 HANDOVER 下线、`HANDOFF.yaml` 记账规范

---

## 三、🔧 已修 1：误删 2 个仍在用的脚本（真故障）

**提交**：`5515ec83f9`

### 根因
`d4f64a79` 的判据是「引用图 + **本机 42 个**自动化任务 prompt 交叉核对」——但本机 `automations` 表实际有 **103 个 live 任务**。基数错了 61 个，才漏掉这两个。

### 影响与修复
| 脚本 | 消费方（实测 prompt 原文） | 删除后果 |
|---|---|---|
| `guard_index_js_tdz.py` | 「小九-每日19点v8审计+告警(禁止推仓)」：**「跑仓库自带护栏：guard_index_sections.py（须 GUARD_OK）、guard_index_js_tdz.py（告警逐条确认调用点是否在函数体内）」** | 每日 19:00 审计该步无文件可跑 |
| `sync_westock_portfolio.py` | 「v8 westock 持仓云端同步·12:00」：`.../python.exe E:/qs_workspaces/quant-scanner-v8/sync_westock_portfolio.py --positions @...` | 每日 12:00 必失败 |

两者均为**执行指令**，非顺带提及。已按删除前原版恢复（工作区版与 HEAD 版 sha256 逐字节一致，零改动）。

### 建议你后续改判据
判据基数请取 `SELECT COUNT(*) FROM automations WHERE deleted_at IS NULL`（现 103），不要用固定数字 42。

---

## 四、🔧 已修 2：3 处误导性文案残留

**提交**：`76e2db73be`

功能删干净了，但三处文案还在描述已不存在的卡：

| # | 位置 | 原文问题 | 已改为 |
|---|---|---|---|
| ① | `index.html` st-bt 页首 **用户可见 banner** | 「下方第一张卡即你要的…**第二张「最强共振」非你的目标信号**…仅供参考、不参与排选」——页面已无第二张 | 「下方即本页**唯一**的回测卡 —— 最终推荐真实信号流」 |
| ② | `index.html` st-bt 顶部注释 | 「第一张=你要的…第二张=最强共振」 | 下架说明 + 回测数据（T+1 +0.31pp → T+20 −8.66pp） |
| ③ | `index.html` 数据源注入区 | 旧注释「🆕 2026-10-21 最强共振·回测跟踪（track_resonance.py 每日重算…）」——脚本与 json 都已删，与紧邻的下架注释自相矛盾 | 删除 |
| ④ | `v8_health_check.py` `_LOW_FREQ_FILES` 注释 | 仍称 RESONANCE_TRACK「index.html 有真实卡片渲染」，与事实相反 | 改为已删除说明 |

**改动范围严格校验**：`index.html` 仅 3 处、行数 21645 不变、CRLF 21644 不变、无其他字节差异。

---

## 五、⚠️ 待你决策：13 个文件被 nolost 自愈恢复

`5ea50312` 把 `d4f64a79` 刚删的 13 个文件全部恢复了（+2921 行）：

```
.github/workflows/fill_kcbj_concepts.yml
algorithms/ensemble_fusion_prelim.py
algorithms/factor_validate.py
docs/ops/patches/apply_2026-09-19_p0_workflow_patches.py
docs/ops/scripts/_audit_v8.py
docs/ops/scripts/_check_wf.py
docs/ops/scripts/disk_clean_weekly.py
docs/ops/scripts/handover_rate.py
docs/ops/scripts/v8_prewrite_guard.py
docs/ops/scripts/v8_set_safe_delete_threshold.py
docs/ops/scripts/verify_cn_runner.py
tools/logic_page_sync.py
tools/nolost_daemon.py
```

### 根因（已读码确认）
`algorithms/nolost_guard.py:21` 的判据是：
> 若「推前有、推后无」且**不在显式删除清单** ⇒ 判 clobber，自动用推前 blob 重建恢复提交

你登记的是 `docs/ops/NOLOST_IGNORE.json`（这 13 个**确实都已登记**，我逐条验过），但守卫用的是**另一个「显式删除清单」**。登记了 IGNORE ≠ 进了显式删除清单，所以照样被捞回。

### 影响
- 功能上无害（这 13 个确实零引用）
- 但轻量化目标打折 13/47，且多出一次 2921 行的矛盾提交
- 若不修正判据，**下次再删还会被同样捞回**，形成删-恢复循环

### 建议（未擅自执行，涉及守卫机制改动，风险较高）
先让守卫认可这次删除，再重新删一次。两种做法择一：
1. 给 `nolost_guard.py` 的「显式删除清单」加登记通道（推荐，一劳永逸）
2. 或逐个走守卫提供的删除流程（若已有 CLI）

需要你确认后我再动手，或你自己处理。**不建议在判据没修前反复重删**。

---

## 六、本轮推送记录

| 提交 | 内容 |
|---|---|
| `5515ec83f9` | 恢复 `guard_index_js_tdz.py` + `sync_westock_portfolio.py` |
| `76e2db73be` | 清理 3 处文案残留（index.html + v8_health_check.py） |

两次均为隔离 index 直推、只含目标文件，父提交取当时 `origin/main` tip，推送前二次校验 base blob 未漂移（期间 `index.html` 被缓存戳自动提交改过，已重新基于最新版重做，未回退任何人的改动）。

---

## 七、后续建议（不急，供你排期）

1. `v8_health_check.py` 的白名单注释已纠偏，但**建议加一条巡检**：`LOW_FREQ` 名单里出现「对应 file 已从 data/ 消失」时告警，防止再次出现「注释说在用、实际已删」。
2. `automations` 表是判据的唯一真源，任何"零引用"判断前请现查，勿用记忆里的任务数。
3. `docs/ops/handover/` 已达 835 份 / 7.1MB，属活通道；若要瘦身建议按「超 30 天归档到子目录」处理，勿直接删。

---

小九待命。
