# 告警通道自救手册（v8 邮件出口）

> **生效**：2026-12-10（起因：阿狸咪机授权码失效，17:52→19:50 两个半小时内被误判为「配置缺失」）。
> **定位**：`v8_send_alert.py` 是全站**唯一**邮件出口（`v8_cloud_watchdog.py` / `v8_health_check.py` /
> `v8_bloat_check.py` 全部 `from v8_send_alert import send_alert`）。本文件是它断掉之后的**唯一自救路径**，
> 目标是**不再靠人翻 trace log 猜**。
> **上位文件**：`docs/ops/DUAL_MACHINE_PROTOCOL.md`（邮件纪律：只报阻塞/待拍板/风险，不自愈类不发）。

---

## 0. 三十秒判定：先跑这一条，不要先猜

```bash
python v8_send_alert.py --doctor
```

它按链路顺序体检 6 段，直接给结论和下一步动作，**只读 + 一次真实 AUTH（不发信）**，
退出码 `0=通道可用` / `1=有故障待修`。输出形如：

```
[1/6] 配置        ✓ C:\Users\...\.workbuddy\v8_smtp_config.json
      sender=2814546@qq.com  host=smtp.qq.com:465  ssl=True  机器标识=阿狸咪
[2/6] 通道旗标    ✓ state=ok  最后一次真实发信=2026-12-10T19:52:32（0.0 天前）
[3/6] DNS         ✓ smtp.qq.com -> 120.241.140.18
[4/6] 连接        ✓ smtp.qq.com:465 已建立（TLS 握手成功）
[5/6] 认证        ✓ 235 Authentication successful
[6/6] trace       ✓ 最近 40 行：{'SKIP': 35, 'SEND_FAIL': 3, 'SENT': 2}
结论：✓ 通道可用（配置/连接/认证/证据链均通过）
```

**判定读到哪一行就停在哪一行**：第 N 段红了，就只修第 N 段，不要往下猜。

---

## 1. 链路全貌（断了要断在哪一节，先认结构）

```
调用方（watchdog / health_check / bloat_check）
        │  send_alert(subject, body, level)
        ▼
   v8_send_alert.py ── 闸门 gate()  ← level / 周末 / 去重 / 总开关
        │
        ├── 配置  ~/.workbuddy/v8_smtp_config.json（或 <repo>/.workbuddy/…，两处任一）
        ├── 发信  smtp.qq.com:465 SSL  → login(sender, auth_code) → sendmail
        ├── 留痕  .workbuddy/v8_alert_trace.log         （decision=SENT/SEND_FAIL/SKIP）
        ├── 证据  .workbuddy/v8_mail_channel_status.json（state=ok/down + last_success_at）
        └── 去重  .workbuddy/v8_alert_dedup.json        （12h 内同源只发一次）

心跳 scripts/alimi_heartbeat.py 读「证据」→ raw_data/hb_alimi.json
   → 云端 build 全量 update_v8 → data/HB_ALIMI.js（mail_channel / mail_channel_detail）
```

**两个关键认知**：

- **`trace` 里的 `SKIP` 不等于故障**。闸门/去重/知会类都会写 `SKIP`。今天 trace 里 35 条 `SKIP` 全是正常的。
- **配置存在 ≠ 通道可用**。2026-12-10 之前的判据就是「配置文件在 ⇒ ok」，导致 535 时心跳仍报绿（假绿灯），
  已在当天改为「只认真实发信证据」（见第 5 节）。

---

## 2. 故障分型表（现象 → 判据 → 动作）

| # | 现象 | `--doctor` 停在哪 | 真根因 | 动作 |
|---|---|---|---|---|
| A | 收不到任何告警邮件 | `[5/6]` 认证 ✗ | **授权码被拒**（最常见）。QQ 有两种表现：`535 Login fail` 或**直接掐断**`Connection unexpectedly closed` | 重新生成授权码 → 换码 → 重跑 doctor |
| B | 同上，但 `[3/6]` 就红 | `[3/6]` DNS ✗ | 本机 DNS 抽风（12-10 实测过一次，git fetch 同时失败） | 重试；换 DNS；**不是授权码问题** |
| C | 同上，`[4/6]` 红 | `[4/6]` 连接 ✗ | 网络/防火墙/端口被封 | 换网络；确认 465 出站；与授权码无关 |
| D | 发了但没收到 | 全绿 | 收件侧：垃圾箱 / QQ 反垃圾 / 收件规则 | 查垃圾箱；把发件人加白；看 trace 是否 `SENT` |
| E | 该发的时候没发 | 全绿 + trace 全 `SKIP` | **被闸门挡住**：`level=info` 默认不发 / 周末 `stale` 静默 / `V8_ALERT_DISABLE=1` / 知会类关键词 | 看 trace 的 `reason=` 列；必要时 `V8_ALERT_FORCE=1` 单发 |
| F | 明明有问题却只收到一封 | 全绿 | 12h 同源去重 | 删 `.workbuddy/v8_alert_dedup.json` 对应指纹，或换主题 |
| G | 心跳报 `mail_channel=ok` 但实际发不出 | `[2/6]` 旗标 ok 但 `[5/6]` ✗ | 旧版「配置在即绿」 | 已根治；若仍复现说明本机跑的是旧脚本 |

---

## 3. 逐型自救（照抄即可）

### A. 授权码被拒（最高频，12-10 就是这个）

```bash
# 1) 确认是不是认证问题（不是网络）
python v8_send_alert.py --doctor        # 看 [4/6] 绿、[5/6] 红 ⇒ 就是它

# 2) 去 mail.qq.com → 设置 → 账号 → POP3/IMAP/SMTP 服务
#    · 确认服务「已开启」
#    · 「生成授权码」→ 得到 16 位字符串（不是登录密码）

# 3) 换码（改 ~/.workbuddy/v8_smtp_config.json 的 auth_code）
python v8_send_alert.py --doctor        # 期望 [5/6] 235 Authentication successful

# 4) 真实发一封（doctor 只做 AUTH 不发信，必须再验一次投递）
V8_ALERT_FORCE=1 python v8_send_alert.py \
  "[通道实测] $(hostname) 换码验证 @ $(date '+%H:%M')" \
  "收到即代表本机告警出口恢复；本条非数据异常。" infra

# 5) 确认证据落地（这一步不能省，否则心跳仍是旧状态）
cat .workbuddy/v8_mail_channel_status.json     # 期望 state=ok + last_success_at

# 6) 立刻刷心跳，别等下一个整点
python scripts/alimi_heartbeat.py --force
```

> **为什么必须做第 5、6 步**：心跳只认 `.workbuddy/v8_mail_channel_status.json`。
> 只换码不发信 ⇒ 旗标还是 `down` ⇒ 面板/心跳继续报断线，看起来像"白修了"。

### B/C. DNS 或连接失败

```bash
python -c "import socket;print(socket.gethostbyname('smtp.qq.com'))"
# 失败 ⇒ DNS 问题（换 8.8.8.8/223.5.5.5，或稍后重试）
# 成功但 [4/6] 红 ⇒ 出站 465 被封（公司网/代理）
```
**判据**：`[3/6]`+`[4/6]` 都绿而 `[5/6]` 红 ⇒ 一定是授权码，不是网络。反之亦然。

### D. 发了没收到

```bash
tail -20 .workbuddy/v8_alert_trace.log | grep SENT    # 有 SENT ⇒ 已交给 QQ，问题在收件侧
```
查 QQ 邮箱垃圾箱 / 反垃圾设置；确认收件人不是把 `[v8·…]` 前缀设了过滤规则。

### E. 被闸门挡住

| 闸门 | 触发条件 | 放行方式 |
|---|---|---|
| `level=info` | 知会类（已自愈/已上线/全绿）默认不发 | `V8_ALERT_INFO=1` |
| `level=stale` | 周末/节假日数据陈旧属预期 | `V8_ALERT_STALE_WEEKEND=1` |
| `V8_ALERT_DISABLE=1` | 全局停发 | 取消该环境变量 |
| 知会关键词 | 主题/正文含「已修复/无需人工/全绿」等 | `V8_ALERT_FORCE=1` 强发 |
| 12h 同源去重 | 同指纹 12h 内已发 | 删 dedup 指纹或换主题 |

`python v8_send_alert.py --selftest` 可看当前闸门判定（不发信）。

---

## 4. 日常巡检（可选，30 秒）

```bash
python v8_send_alert.py --doctor            # 通道体检
python scripts/alimi_heartbeat.py --check   # 心跳与远端对齐情况
```

**建议节奏**：每次改完告警相关代码、或换过授权码后各跑一次；其余时间不必盯。

---

## 5. 判据变更记录（2026-12-10 根治假绿灯）

| 项 | 旧 | 新 |
|---|---|---|
| 心跳 `_mail_channel_status()` | 配置文件存在 ⇒ `ok` | 只认旗标 `state`：`ok` 回显 `last_success_at`；`down` 带 `reason`/`down_streak`；旧旗标无 `state` ⇒ 按 `down`（保守） |
| 证据写入 | 无 | `v8_send_alert.py::_mark_channel()`：`sendmail` 成功写 `state=ok`，失败写 `state=down + last_error` |
| `mail_channel_detail` | 只在 `down` 时写 | 恒写（绿时也带「最后一次真实发信时点」） |

**含义**：今后通道断掉，心跳会**自己**报 `down`，不需要人盯着 trace log 才发现。

---

## 6. 铁律

1. **修完不发「我修好了」的邮件**——只有阻塞/待拍板/风险三类才发（见双机协议 §1）。
2. **不改不删 `.workbuddy/v8_alert_trace.log`**：它是唯一的事后审计凭据，删了下次无法回溯。
3. **配置与旗标永不入仓**：`.workbuddy/` 已 gitignore；授权码只存在本机。
4. **换码后必须真实发一封**，不能只靠 `--selftest`（自检不发信，验不出投递）。
5. **两台机各自独立配置**：小九机 `host_label=小九单位机`、阿狸咪机 `host_label=阿狸咪`，
   主题前缀 `[v8·<label>]` 是排查时唯一的来源标识，**不要留空**。

---

## 7. 已知缺口（待补，不阻断）

| 缺口 | 影响 | 补法 |
|---|---|---|
| 运维面板不展示 `mail_channel` | `index.html` 里 grep `mail_channel` = 0 处，通道状态只能读数据文件或跑 doctor | 在运维面板加一枚状态灯，读 `HB_ALIMI.js` / `HB_XIAOJIU.js` |
| 无定时巡检项 | 通道断了只有心跳字段变化，没有独立告警项 | 在 `v8_health_check.py` 加 `all_MAIL_CHANNEL`（读旗标 `state` + `last_success_at` 超 N 天判 warn） |
