# 🛡 仓库体积守卫（防膨胀 · 2026-12-08 主人令）

> 主人令原文：「那打上什么标签之类的，免除后患，别再变大，可以？」
> 落地方式：**不靠记性，靠闸门**。四道闸 + 一份基线 + 一个 CI 红叉。

---

## 一、为什么需要（2026-12-08 实测）

| 指标 | 数值 | 说明 |
|---|---|---|
| Git 历史体积（仓库 API `size`） | **3,478 MB** | 含全部历史对象，删目录不减小 |
| HEAD 树（tracked，当前文件） | **621.0 MB** | 10303 个文件；每次 checkout 就是这么多 |
| └ `raw_data/` | 586.3 MB | 占 94%；kline_cache 入仓 46MB、div_quality 年报 CSV、lhb_history 等 |
| └ `data/` | 13.7 MB | 前端注入用 `*.js` |
| 最大单文件 | 5.30 MB | `raw_data/lhb_history.json` |
| 已删除的灾难 | +1,241 MB | `ops/` 嵌套整仓旧拷贝（20370 文件），2026-12-08 清掉并锚定忽略 |

结论：**真正会让仓库变大的只有三个入口** —— ① 有人又拷一整个目录进来；② 某个单文件慢慢长到几十 MB；③ raw_data 缓存无节制累积。守卫逐个卡死。

---

## 二、四道闸

| # | 闸 | 判据 | 后果 |
|---|---|---|---|
| 1 | **禁入目录** | `ops/` `_tmp/` `node_modules/` `.venv/` `backup/` `dist/` `build/` `__pycache__/` 任一被 tracked | 🔴 红（附文件清单与体积） |
| 2 | **单文件上限** | 任一 tracked 文件 > **8 MB** | 🔴 红 |
| 3 | **总量阶梯** | HEAD 树 > **760 MB** 黄；> **900 MB** 红 | 🟡 / 🔴 |
| 4 | **环比基线** | 相对 `docs/repo_size_baseline.json` 涨幅 > **5%** | 🟡 黄 |

配套两条前置拦截（在闸之前就挡住，不用等 CI）：

- `.gitignore` 已锚定 `/ops/`，并忽略 `*.zip *.7z *.tar *.tgz *.rar *.iso *.dmp *.mp4`、`/node_modules/`、`/.venv/`、`/backup/`、`__pycache__/` 等大件，防任何 `git add -A` 类工作流回灌。
- `docs/ops/NOLOST_IGNORE.json` 与 nolost 守卫只自愈 `algorithms/ docs/ .github/ tools/ scripts/` 五个前缀，`ops/` 不会被自愈复活（`scripts/` 于 2026-12-08 纳入，本守卫脚本因此也受零丢失保护）。

实现位置：

- 体检脚本：`scripts/repo_size_guard.py`（可本地跑：`python3 scripts/repo_size_guard.py`）
- CI 闸门：`.github/workflows/v8_repo_guard.yml`（每日 4 次：北京 00:10 / 06:10 / 12:10 / 18:10 + 手动）
- 基线：`docs/repo_size_baseline.json`

---

## 三、亮红叉了怎么办（处置手册）

1. 打开该次 run 的 **Summary**，看「体积榜 TOP 15」与「❌ 不通过」清单。
2. 判断性质：
   - **禁入目录** → 立即删（`git rm -r --cached <dir>` + 删工作树），这类增长 100% 是误操作。
   - **单文件超限** → 先问「这个文件必须进 git 吗？」多数行情/历史缓存都能在云端重生，改本地生成 + `.gitignore`。
   - **总量超线** → 看 TOP 榜哪一项涨的，优先动 `raw_data/` 里可重生的缓存。
3. **删除权只在主人手上**。本守卫 `permissions: contents: read`，物理上不能删你任何东西。
4. 处置完，若体积已回落到合理水平，把基线数字改成新值（`head_total_mb` / `tracked_files` / `head_commit`），否则会长期挂黄灯。

---

## 四、想临时放行一个大文件？

不要改阈值。按此顺序：

1. 先确认它不是缓存/可重生数据；是 → 加 `.gitignore` 条目，别进 git。
2. 确实必须入仓（如 kline_cache 这类「根治云端断更」的例外）→ 在 `.gitignore` 注释段写清**主人原话 + 日期 + 收益**，同时把基线数字同步上调，并在本文件追加一行登记。
3. 严禁为了让 CI 变绿而放松 `FAIL_SINGLE_MB` / `FAIL_TOTAL_MB`。

---

## 五、关于那 3.4 GB 历史（明确不动的理由）

删 `ops/` 只减 HEAD，历史对象一个不少。真瘦身必须 `git filter-repo` 改写**全部 commit sha**，后果：

- 双机（小九 / 阿狸咪）都要重新 clone，本地持久工作树（含 `raw_data/kline_cache` 等）需要重建；
- 所有 commit sha 引用失效 —— 文档、交接记录、回放脚本里写死的老 sha 全部指向空气；
- Pages / Actions 缓存的直觉失效，出错回滚没有退路。

主人当时说「别出错」，所以**没动**。这不影响日常：`checkout` 只按 HEAD 取 621MB，1.24GB 工作树已不再生成。要做的话另开窗口专项评估（先在 fork 上演练 `--dry-run`，确认双机同步方案后再执行）。
