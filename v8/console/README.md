# 私有控制台打包器（jiubao-console.pages.dev）

**这是什么**：把仓库的公开站 `index.html` + 运维叠加片段 + `data/` + 静态资源 + 密码墙
中间件，打成一份自包含目录，并可选择部署到 Cloudflare Pages 项目 `jiubao-console`。

**为什么存在**：2026-12-13 上午用临时脚本重打控制台，漏了静态资源（浏览器 strict MIME
拒载 → 裸奔）、拿公开站 `index.html` 顶替控制台首页（运维/暂未上架/已下架/逻辑详解全消失）、
用「只做缓存」中间件覆盖了 Basic Auth 密码墙（持仓数据匿名可读）。本打包器把这三条全部设成硬闸。

## 前置条件（缺一条就跑不通，这是设计如此）

1. **运维叠加片段必须就位**：`v8/console/v8_index_with_ops.html`
   —— ✅ 2026-12-18 主人令「修」起已入仓本路径（`git show origin/main:v8/console/v8_index_with_ops.html` 取真身；生成源=小九机 `E:/v8_console_private/src/`）。
   没有它，`check/build/deploy` 一律直接失败（并提示去拷）。**不会**回退用 `index.html` 顶替。
   片段可以是「纯片段」（插到 `index.html` 的 `</body>` 前），也可以是「完整 HTML」
   （以它为骨架把 `index.html` 的 body 合进来），由文件里是否含 `<html>` 或
   `<!-- OVERLAY_IS_FULL_DOC -->` 自动探测。
2. **密码墙中间件**：真身是 `v8/console/_worker.js`（CF Pages 高级模式单 Worker，含 `WWW-Authenticate` / `Basic realm="Jiubao Console"`；2026-12-18 已入仓、ACCOUNTS 占位符化）。本打包器的 `functions/_middleware.js` 为兼容产物路径——缺失时按环境变量现场生成，与真身功能等价。
   没有该文件时，可用环境变量 `CONSOLE_BASIC_USER` + `CONSOLE_BASIC_PASS` 现场生成（只落在
   `dist_console/`，不入库）。**密码只存在于中间件/部署产物里，不要写进本 README 或任何入库文件。**
3. 部署需要 CF token：环境变量 `CF_API_TOKEN`，或 `E:/workspace/shared/cf_token.txt`；
   Direct Upload 还需 `CF_ACCOUNT_ID`。部署项目名读 `CONSOLE_PROJECT`（默认 `jiubao-console`），
   分支读 `CONSOLE_BRANCH`（默认 `main`）。

## 三条命令

```bash
# ① 只校验（不写盘、不联网）——任何机器上先自检
python v8/console/build_console.py --mode=check

# ② 打包到 v8/console/dist_console/（不部署）
python v8/console/build_console.py --mode=build

# ③ 打包 + 部署（build 通过才会部署；部署前会再校验一次密码墙）
CONSOLE_PROJECT=jiubao-console CF_ACCOUNT_ID=xxxx \
  python v8/console/build_console.py --mode=deploy
```

退出码：`0` = 全绿；非 0 = 有失败项。末尾会打印中文小结表
（页面数 / 静态资源 通过 N 缺 M / 数据文件 通过 N 缺 M / 中间件鉴权 有·无）。

硬性必查数据（缺一个即失败）：`data/V8_VERDICT.js`、`data/FINAL_RECOMMEND_DATA.js`、
`data/LONGLINE_POOL.js`、`data/TOP10_DAILY.js`，另加 `index.html` 里引用的全部 `data/*.js`。

## 禁止事项

- ⛔ **禁止用公开站 `index.html` 顶替控制台首页**（12-13 事故根因；公开站已下架 sec-op）。
- ⛔ **禁止删/改写 `_worker.js`（真身密码墙 · 2026-12-18 已入仓）与 `functions/_middleware.js`（打包器兼容产物）**：删了就是密码墙倒塌、持仓数据裸奔。
  本地仅预览可设 `CONSOLE_BUILD_ALLOW_UNSAFE=1`，**上线绝不允许**。
- ⛔ **禁止把 `dist_console/` 提交进 git**（产物体积大且含密码墙凭据；`.gitignore` 已忽略）。
- ⛔ 不要把 Basic Auth 的用户名/密码写进本文件、代码或任何入库文件。
