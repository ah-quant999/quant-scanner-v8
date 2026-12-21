# 交接档：综合研判卡加仓门限逐条命中表上线（2026-12-21 11:05 小九机）

## 改动内容
- **范围**：仅 `index.html` 渲染层（renderVerdict 判定位后新增一段）；零新卡、零新页、零新数据源、零 workflow/cron 改动。
- **内容**：综合研判卡头原「加仓条件 5/7」纯计数徽标下方，新增「加仓门限逐条核对」明细——消费 `V8_VERDICT.triggers.add.items`（gen_verdict.py build_triggers 既有产出，`name/need/now/met` 四元组），逐条渲染 ✓/✗ + 条件 + 现值；`items` 缺失时整段不渲染（回退原计数，不产空壳）。
- **背景**：2026-12-21 主人令「都按你建议修改吧」——对齐「研判基调判定门限化、每日结论附命中条目、事后可审计」。改造①（动态仓位系数）经线上核销（铁律㊽）确认**已存在且更完整**（三闸门 min(攻防档位,情绪闸门,风控系数) + 情绪-宽度背离否决），本轮未动。

## 可验事实（截至 2026-12-21 11:08 实测）
- 主站 commit：`aef01755956b`（v8_push_files 推送，+24/-0 行，推后 API 回读逐字节一致）。
- build_deploy run `50718697869`（head=aef01755）：**completed success**（11:05:39 UTC 起）。
- Pages 终验：`GET https://ah-quant999.github.io/quant-scanner-v8/index.html?cb=<时间戳>` 返回 1,547,320 字节，token「加仓门限逐条核对」=1、「_gItems」=3，与补丁产物一致。
- console 同步（铁律⑭）：`E:/v8_console_private/public/index.html`（md5-12 eadd81a2d6b8）与快照 `src/v8_index_with_ops.html`（md5-12 2b847da31822）**成对**同款补丁，node --check 语法门禁通过，wrangler 部署成功（deployment `bd088f0a`）。console 域名 401 = 口令闸门正常（内容无法公开 HTTP 终验，属设计）。

## 复核命令（给接手机）
- 主站：`curl -s "https://ah-quant999.github.io/quant-scanner-v8/index.html?cb=$(date +%s)" | grep -c "加仓门限逐条核对"`（应 =1）
- console 产物核验：读本地 `E:/v8_console_private/public/index.html` grep 同 token（应 =1；下次整链重打时快照已含补丁，不会丢）。
- 数据侧无改动：`data/V8_VERDICT.js`、`algorithms/gen_verdict.py` 均未触碰。

## 四方对齐
- 云端 workflow：无改动 ✓｜双机时窗：无 cron 改动 ✓｜运维页（console index.html）：已同步 ✓｜逻辑详解页 logic.html：gen_verdict 口径未变，无需改 ✓。

本档仅供研究参考，不构成个人投资建议。
