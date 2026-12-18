# 🔴 控制台 overlay 真源登记（RULES · 2026-12-18 主人令「修」）

## 一、主人新铁律（2026-12-17 明令，双机登记正本）
**console 同步**：主站 index.html 结构改动上线后，必须立即同款补丁对应到 jiubao-console 并重发。
（主人原话「主站改好的要马上对应过来」。控制台页面内无此原文，本文件即登记正本。）

## 二、双机读取协议（怎么读才不出错）
1. **一律取 origin/main 真身**：`git show origin/main:v8/console/<path>` 或
   `raw.githubusercontent.com/ah-quant999/quant-scanner-v8/main/v8/console/<path>`；
   禁止用本地副本/旧克隆判真伪（小九机浅克隆落后铁律）。
2. **入仓清单（2026-12-18）**：`v8_index_with_ops.html`（运维叠加片段）、`_worker.js`
   （密码墙真身·ACCOUNTS 占位符化）、本 RULES.md、（打包器/README 见同目录）。
3. **唯一仍不入仓**：`build.py` / `gen_*.py`（含 CF Token 与口令生成逻辑 GATE_USERS）——
   只在小九机 `E:/v8_console_private/`（该目录自身铁律：严禁整目录进公开仓，build.py:12）。
   部署仍由小九机 build.py 打包直传 CF Pages，仓库只当真源与双机可读层。

## 三、凭据纪律（比口令更严的一条）
- 入仓版 `_worker.js` 的 `ACCOUNTS` 为占位符模板，真值只在 build.py 生成物与 CF Pages 部署产物。
- **会话值 `s` 即 30 天有效 Cookie 凭证，拿到可绕过密码墙——与明文口令同级别保密，严禁入仓/入档/入聊天。**

## 四、2026-12-18 阿狸咪审计修复登记
1. ✅ overlay 入仓：「overlay 不入库、任何门禁看不到」根因关闭。
2. ✅ `align_logic_ops.py` 三死路径修复：本机缺失时净室拉 origin/main 真身，不再恒 WARN 跳过。
3. ✅ 文件名勘误：密码墙真身是 `_worker.js`（CF Pages 高级模式单 Worker），
   `functions/_middleware.js` 不存在于真身（build_console.py 兼容产物路径保留）。
4. ⏳ 「.gitignore 白名单必须 git add -f 否则静默忽略」失效条款：在 HANDOFF.yaml /
   DO_NOT_DELETE.md / v8/console/README 均未找到原文；12-13 实测 29 个 v8/*.py 已跟踪、
   check-ignore 不命中。**待阿狸咪指出出处后修订，暂不动 5338 行 HANDOFF.yaml。**
