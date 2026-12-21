# 交接档：AI速览平均股价官方胶囊搬入今日操作指南（2026-12-21 11:18 小九机）

## 改动内容
- `today.html`（+3,763B）：① boot 取数 KEYS 加 `AVG_PRICE_DATA`；② 判定位卡 `#heroPills` 下方新增 `#heroAvg` 容器（margin-top:14px 与「不买」三行拉开距离，三行保持靠上）；③ 新增 `renderAvg()`——字段口径与主站 AI速览完全一致（均价/等权涨跌幅红涨绿跌/MA30偏离/KDJ K 官方源优先），数据日≥3天金色明标，数据缺失整段不渲染不产空壳；④ run() 挂调用。
- `index.html`（+1/-1 行）：内嵌 build 号 bump `b2612031950`→`b2612211125`（today.html 改动必须 +1，否则内嵌 iframe/srcdoc 吃旧页）。
- console 同步（铁律⑭）：`public/index.html` + 快照 `src/v8_index_with_ops.html` 同款 build bump（两文件 build 行为旧号 b2612010952，同升新号）；`public/today.html` 自 12-04 起为纯跳转壳（恒指主站真身+参数透传），无需补丁。node --check 门禁全过。wrangler 部署 deployment `08463b36`。

## 可验事实（2026-12-21 11:18 实测）
- 主站 commit `52391977a514`（today+index 双文件，expect-base 断言一次拦截缓存戳 churn 后重推成功，回读逐字节一致）。
- build_deploy run `50720132653`（head=52391977）completed success。
- Pages 终验：today.html 83,905B，heroAvg 容器/renderAvg/KEYS 三 token 各=1；index.html 新 build 号=1、加仓门限表仍在=1。
- 前情：本次 index 基线在推送中曾被缓存戳链刷新（921ade832b12），v8_push_files 基线断言正确拦截，重取真身重套成功——旧底稿不可复用（勿拿陈旧底稿覆盖）。

## 复核命令
- `curl -s "https://ah-quant999.github.io/quant-scanner-v8/today.html?cb=$(date +%s)" | grep -c "renderAvg"`（应=1）
- 数据侧无改动：AVG_PRICE_DATA.js 与其生成链未触碰。

## 四方对齐
- 云端 workflow：无改动 ✓｜双机时窗：无 cron 改动 ✓｜运维页（console）：build bump 已同步 ✓｜logic.html：口径未变无需改 ✓。

本档仅供研究参考，不构成个人投资建议。
