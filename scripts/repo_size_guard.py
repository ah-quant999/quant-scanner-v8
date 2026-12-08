#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""九宝量化 v8 · 仓库体积守卫（防膨胀闸门）

主人令 2026-12-08「打上什么标签之类的，免除后患，别再变大」。
本脚本只做「体检 + 报警」，**绝不删除任何文件**（怕出错）。删除权只在主人手上。

三层判定：
  1) 禁入目录   —— ops/ _tmp/ node_modules/ .venv/ backup/ 等出现即 FAIL（整目录 1.2GB 级灾难的唯一入口）
  2) 单文件上限 —— 单文件 > 8MB 即 FAIL（历史血证：一个 lhb_history.json 5.3MB 已接近）
  3) 总量阶梯   —— HEAD 树总字节 > 760MB 记 WARN，> 900MB 记 FAIL；对基线 +5% 记 WARN

退出码：0 = 合格（可能有 WARN）；2 = 有 FAIL（CI 红叉、邮件/站内可见）
"""
import json
import os
import subprocess
import sys

# ── 阈值（改动请同步 docs/REPO_SIZE_GUARD.md）───────────────────────────────
WARN_TOTAL_MB = 760.0     # 2026-12-08 实测 621.0MB，留 22% 余量
FAIL_TOTAL_MB = 900.0
FAIL_SINGLE_MB = 8.0
WARN_DELTA_PCT = 5.0      # 相对 docs/repo_size_baseline.json 的涨幅告警线
TOP_N = 15

# 根级/任意层出现即死刑的目录（tracked 才算命中）
DENY_DIRS = (
    "ops",            # 2026-12-08 删掉的整仓嵌套旧拷贝，20370 文件 / 1.24GB
    "_tmp",
    "tmp",
    "node_modules",
    ".venv",
    "venv",
    "backup",         # 本地安全网（nolost 快照 181MB），绝不入仓
    "dist",
    "build",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
)

# 明确豁免的路径前缀（docs/ops/ 是正式交接文档，不是那个被删的 ops/）
DENY_EXEMPT_PREFIXES = ("docs/ops/",)

BASELINE_PATH = "docs/repo_size_baseline.json"


def tracked_files():
    """返回 [(path, size_bytes)]；git 不可用时返回空表。"""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z"],
            capture_output=True, check=True, timeout=180,
        ).stdout
    except Exception as exc:                                    # noqa: BLE001
        print(f"::warning::git ls-files 失败，跳过体检：{exc}")
        return []
    files = []
    for raw in out.split(b"\0"):
        if not raw:
            continue
        p = raw.decode("utf-8", "replace")
        try:
            files.append((p, os.path.getsize(p)))
        except OSError:
            files.append((p, 0))
    return files


def human(mb):
    return f"{mb:.1f} MB" if mb < 1024 else f"{mb / 1024:.2f} GB"


def main():
    files = tracked_files()
    if not files:
        print("⚠️ 未取到任何 tracked 文件（不是 git 仓库？），体检中止但不判红")
        return 0

    total = sum(s for _, s in files)
    total_mb = total / 1048576.0
    fails, warns = [], []

    # 1) 禁入目录
    hits = {}
    for p, size in files:
        if p.startswith(DENY_EXEMPT_PREFIXES):
            continue
        for seg in p.split("/")[:-1]:
            if seg in DENY_DIRS:
                hits.setdefault(seg, []).append((p, size))
                break
    for d, items in sorted(hits.items()):
        dsize = sum(s for _, s in items) / 1048576.0
        fails.append(f"禁入目录 `{d}/` 已被跟踪：{len(items)} 个文件 / {human(dsize)}")
        for p, s in sorted(items, key=lambda x: -x[1])[:5]:
            print(f"    · {p}  {human(s / 1048576.0)}")

    # 2) 单文件上限
    big = [(p, s) for p, s in files if s / 1048576.0 > FAIL_SINGLE_MB]
    for p, s in sorted(big, key=lambda x: -x[1]):
        fails.append(f"单文件超限：`{p}` = {human(s / 1048576.0)}（上限 {FAIL_SINGLE_MB}MB）")

    # 3) 总量阶梯
    if total_mb > FAIL_TOTAL_MB:
        fails.append(f"HEAD 树总量 {human(total_mb)} 超过硬上限 {FAIL_TOTAL_MB}MB")
    elif total_mb > WARN_TOTAL_MB:
        warns.append(f"HEAD 树总量 {human(total_mb)} 超过预警线 {WARN_TOTAL_MB}MB")

    # 4) 基线涨幅
    base_mb = None
    if os.path.isfile(BASELINE_PATH):
        try:
            with open(BASELINE_PATH, encoding="utf-8") as fh:
                base_mb = float(json.load(fh).get("head_total_mb") or 0) or None
        except Exception:                                       # noqa: BLE001
            base_mb = None
    if base_mb:
        delta = (total_mb - base_mb) / base_mb * 100.0
        if delta > WARN_DELTA_PCT:
            warns.append(
                f"相对基线 {human(base_mb)} 涨了 {delta:+.1f}%（>{WARN_DELTA_PCT}%），"
                f"确认新增内容是否必要")
        else:
            print(f"✅ 相对基线 {human(base_mb)}：{delta:+.1f}%")

    # ── 报告 ──────────────────────────────────────────────────────────
    top = sorted(files, key=lambda x: -x[1])[:TOP_N]
    lines = [
        "## 🛡 仓库体积守卫",
        "",
        f"- HEAD 树总量：**{human(total_mb)}**（{len(files)} 个文件）"
        f"，预警 {WARN_TOTAL_MB}MB / 硬上限 {FAIL_TOTAL_MB}MB",
        f"- 单文件上限 {FAIL_SINGLE_MB}MB；最大单文件 "
        f"{human(top[0][1] / 1048576.0)} `{top[0][0]}`" if top else "- 无文件",
        "",
        "### 体积榜 TOP " + str(TOP_N),
        "",
        "| MB | 文件 |",
        "|---|---|",
    ]
    for p, s in top:
        lines.append(f"| {s / 1048576.0:.2f} | `{p}` |")
    lines.append("")
    if fails:
        lines.append("### ❌ 不通过")
        lines += [f"- {x}" for x in fails]
    if warns:
        lines.append("### ⚠️ 预警")
        lines += [f"- {x}" for x in warns]
    if not fails and not warns:
        lines.append("### ✅ 全部通过")
    lines.append("")
    lines.append("> 本守卫只报警、不删除。处置办法见 `docs/REPO_SIZE_GUARD.md`。")

    report = "\n".join(lines)
    print(report)
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        try:
            with open(summary_path, "a", encoding="utf-8") as fh:
                fh.write(report + "\n")
        except OSError:
            pass

    if fails:
        for x in fails:
            print(f"::error::{x}")
        return 2
    for x in warns:
        print(f"::warning::{x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
