#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nolost_guard.py — 双机「零丢失」常驻守卫（协议机件，非一次性脚本）
================================================================================
主人令（2026-10-26）：「定个以后双机改动都不会丢失的、可以一直运行的协议，不要每次都问我。」

本文件是那份协议的**执行机件**。协议原文见 docs/ops/DUAL_MACHINE_PROTOCOL.md §5。

解决的实证事故族（同一根因，已复发多次）：
  · 2026-09-20 10:53：一侧用**落后基线**建树推送 → 另一侧 10:43 刚推的改动被静默覆盖；
  · 2026-10-26 00:2x：本机 API 推送 index.html 时 base_tree 取自**更早的 HEAD**
    → 同一批刚推上去的 data/RISK_GUARD.js 等 3 个文件从 main 树上消失
    （git log --diff-filter=D 查不到删除提交 = 从未进入历史 = 典型「旧树覆盖」）。
  · HANDOFF 挂账 `api-push-stale-base-index-clobber`（pending-verify）。

三道锁（缺一不可）：
  锁① 快照：受保护路径的每次内容，按 sha1 落地到 backup/nolost/<path>/<sha12>.gz（只增不删）
        ⇒ 即使工作区被 reset、远端被覆盖，内容永远可以从本地取回。
  锁② 推前推后路径集校验：推前记录远端 full manifest（path→blob sha），推后重取比对；
        若「推前有、推后无」且不在显式删除清单 ⇒ 判 clobber，**自动用推前 blob 重建恢复提交**。
  锁③ 推树基线强制刷新：建树前**当场**重取 HEAD 与 tree（不用任何缓存/传入 sha），
        并以 base_tree 合并 ⇒ 从机制上消灭「陈旧基线」。

判定表（不问主人，按表执行）：
  · 远端缺受保护路径            → 自动 heal（补回），记 NOLOST_LOG
  · 本地受保护路径有未提交改动  → 快照落盘 + 记 UNPUBLISHED（不自动提交，避免带出 bot 脏数据）
  · 推前推后路径集不一致        → 自动回滚式恢复，记 NOLOST_LOG(severity=high)
  · 同一路径连续 3 次出现改动冲突 → 写一封汇总（docs/ops/handover/），不再逐次询问

用法：
  python3 algorithms/nolost_guard.py check      # 只体检，输出 JSON
  python3 algorithms/nolost_guard.py snapshot   # 本地快照 + 未发布清单
  python3 algorithms/nolost_guard.py heal       # 自愈：补回远端缺失的受保护路径
  python3 algorithms/nolost_guard.py cycle      # 常驻循环单步（check→snapshot→heal）
  python3 algorithms/nolost_guard.py push --msg "..." --files a,b,c   # 零丢失推送
  python3 algorithms/nolost_guard.py ignore <a,b> --reason "..."      # 登记「有意删除」（删除前必做）
  python3 algorithms/nolost_guard.py unignore <a,b>                   # 撤销登记（误登记/文件复活）
  python3 algorithms/nolost_guard.py audit      # 体检：登记册 × 禁删清单 冲突（只读）

判据口径（2026-11-30 定稿，覆盖「改判据」提议）：
  删除受保护文件 = 有意行为，**必须先 ignore 登记**，否则守卫按覆盖自动捞回。
  这**不是漏洞，是设计目的**（见 DUAL_MACHINE_PROTOCOL §5.5：覆盖事故与「顺手删功能」
  在机器看来同一件事；放宽判据 = 拆掉「无命令回滚」的唯一机器防线）。
  真正要治的是「登记=永久免疫」的副作用：
    · 远端仍存在的登记路径 ⇒ check/ save_baseline 自动清出豁免（误登记不产生盲区）；
    · 撤销通道 = unignore；登记件带 deleted_at / owner / reason 逐条留痕；
    · audit 交叉禁删清单，冲突当场报（如仍活的守卫脚本被误登记）。
"""
import base64
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

CST = timezone(timedelta(hours=8))
REPO = os.environ.get("NOLOST_REPO", "ah-quant999/quant-scanner-v8")
BRANCH = os.environ.get("NOLOST_BRANCH", "main")
API = "https://api.github.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKUP_DIR = os.path.join(ROOT, "backup", "nolost")
LOG_PATH = os.path.join(ROOT, "docs", "ops", "NOLOST_LOG.jsonl")
UNPUB_PATH = os.path.join(ROOT, "docs", "ops", "UNPUBLISHED.json")
STATE_PATH = os.path.join(ROOT, ".nolost_state.json")
# 远端受保护路径的「上次已知良好」基线（path→blob sha）。
# 判据只能靠它：本地文件未必推过，不能拿本地当参照（否则 252 个本机私有文件全被误判"丢失"）。
BASELINE_PATH = os.path.join(ROOT, ".nolost_remote_baseline.json")
IGNORE_PATH = os.path.join(ROOT, "docs", "ops", "NOLOST_IGNORE.json")
# 🛡 2026-11-26 主人令「回滚没我的命令就是错误，一劳永逸修复」：功能锚点登记册。
#   既有 nolost_guard 只按「路径」保护（index.html 整体在册），无法识别「基于最新 tip 的
#   合法新提交里夹带的功能删除」（如 e147 整卡退役）——路径没丢，守卫不报警，形成盲区。
#   本册登记主人明确要过的功能标记（DOM/JS needle），每轮巡检拉远端 index.html 逐条核对，
#   任一 needle 消失即判「无命令回滚」→ high 告警写入 NOLOST_LOG，让删除无法静默发生。
#   合法删除必须先从本册移除该锚点并写明 owner 命令来源，否则守卫持续告警。
ANCHORS_PATH = os.path.join(ROOT, "docs", "ops", "FEATURE_ANCHORS.json")

# ── 受保护范围 ────────────────────────────────────────────────────────────────
# 只保护「人手写、bot 不重算」的源文件。data/raw_data 是构建产物，天然每日重算，不在保护范围
# （保护它们反而会把陈旧数据强塞回线上）。
PROTECTED_PREFIXES = (
    "algorithms/",
    "docs/",
    ".github/",
    "tools/",
    # 🔓 2026-12-08 主人令「确定是不是真的需要保护，是的话就纳入」→ 纳入 scripts/
    #   ① 属性相符：61 个文件 / 0.6MB，全是「人写、bot 不重算」的源（构建、守卫、体检脚本），
    #      正是本元组注释所写的设计对象；data/raw_data 那种每日重算的产物才该排除。
    #   ② 风险是**静默**的：旧树覆盖（stale base_tree）一次性砸掉一批刚推的文件，且
    #      git 历史里连删除提交都没有（2026-10-26 实证 api-push-stale-base-index-clobber）。
    #      scripts/ 平时无人盯，被砸了不会像数据卡那样当场暴露 —— 恰是零丢失该管的对象。
    #      （CI 唯一调用点 scripts/repo_size_guard.py 缺失会 fail loud，但它只是 61 个里的 1 个。）
    #   ③ 成本可忽略：基线 +61 条（≈+8KB）、快照 ≤0.6MB（gz 后更小）、每轮多扫 61 个文件。
    #   ④ 副作用受控：今后删 scripts/ 下任何脚本须先 `ignore` 登记，否则按协议自动捞回；
    #      `unignore` 可撤销，远端仍在册时豁免自动失效（无误登记盲区）。
    "scripts/",
)
PROTECTED_ROOT_FILES = (
    "index.html",
    "logic.html",
    "v6_memo.html",
    "v6_memo.golden.html",
    "AGENTS.md",
    "DO_NOT_DELETE.md",
    "requirements.txt",
    "update_v8.py",
    "guard_index_sections.py",
    "guard_v6_memo.py",
    "v8_verify_layer_parity.py",
)
# 这些目录/文件名属于「人改」但不需要守护（临时/缓存），以及**绝不可外泄的凭证**
EXCLUDE_SUBSTR = ("/__pycache__/", ".pyc", "/.merge_tmp", "/backup/nolost/",
                  ".neodata_token", ".git-credentials", "token_cache", ".mahoro_cookies",
                  ".env", "id_rsa", ".pem", ".key", "/.git/")
SECRET_NAME_HINTS = ("token", "secret", "credential", "cookie", "password")
MAX_SNAPSHOT_BYTES = 8 * 1024 * 1024


def now_cst():
    return datetime.now(CST)


def ts():
    return now_cst().strftime("%Y-%m-%d %H:%M:%S")


# ── 网络层（带退避重试，专治代理 502/503）────────────────────────────────────
def _token():
    for k in ("NOLOST_TOKEN", "V8_GITHUB_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        v = os.environ.get(k)
        if v and len(v) > 20:
            return v.strip()
    try:
        creds = open(os.path.expanduser("~/.git-credentials"), encoding="utf-8").read()
        m = re.search(r"(gh[pousr]_[A-Za-z0-9]{20,})", creds)
        if m:
            return m.group(1)
    except Exception:
        pass
    raise RuntimeError("找不到 GitHub token（环境变量或 ~/.git-credentials）")


def _req(method, path, payload=None, retries=5):
    url = path if path.startswith("http") else API + path
    data = json.dumps(payload).encode() if payload is not None else None
    last = None
    for i in range(retries):
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", "token " + _token())
        req.add_header("Accept", "application/vnd.github.v3+json")
        req.add_header("Content-Type", "application/json")
        req.add_header("User-Agent", "v8-nolost-guard")
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                body = r.read()
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 422:
                raise
            last = e
            if e.code in (403, 429, 500, 502, 503, 504):
                time.sleep(min(2 * (i + 1), 8))
                continue
            raise
        except Exception as e:  # URLError / SSL / timeout
            last = e
            time.sleep(min(2 * (i + 1), 8))
    raise RuntimeError(f"网络失败 {method} {path}: {last}")


# ── 远端 manifest ─────────────────────────────────────────────────────────────
def head_sha():
    r = _req("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
    return r["object"]["sha"]


def remote_manifest(sha=None):
    """返回 {path: blob_sha}（全仓，含 data/raw_data）。tree 被截断时按顶层目录下钻。"""
    sha = sha or head_sha()
    commit = _req("GET", f"/repos/{REPO}/git/commits/{sha}")
    tree = _req("GET", f"/repos/{REPO}/git/trees/{commit['tree']['sha']}?recursive=1")
    out, dirs = {}, []
    for e in tree.get("tree", []):
        if e["type"] == "blob":
            out[e["path"]] = e["sha"]
        elif e["type"] == "tree" and e["path"] != "":
            dirs.append(e)
    if tree.get("truncated"):
        # 下钻每个顶层目录，拿全量
        for e in tree.get("tree", []):
            if e["type"] != "tree":
                continue
            sub = _req("GET", f"/repos/{REPO}/git/trees/{e['sha']}?recursive=1")
            for x in sub.get("tree", []):
                if x["type"] == "blob":
                    out[x["path"]] = x["sha"]
    return out


def is_protected(path):
    if any(s in "/" + path for s in EXCLUDE_SUBSTR):
        return False
    low = path.lower()
    if any(h in low for h in SECRET_NAME_HINTS):
        return False  # 凭证类一律不纳入守护/快照/推送
    if path in PROTECTED_ROOT_FILES:
        return True
    return any(path.startswith(p) for p in PROTECTED_PREFIXES)


def protected_missing(manifest):
    """受保护清单里「远端没有」的路径。"""
    return sorted(p for p in PROTECTED_ROOT_FILES if p not in manifest)


def blob_text(sha):
    r = _req("GET", f"/repos/{REPO}/git/blobs/{sha}")
    return base64.b64decode(r["content"])


# ── 锁① 本地快照 ──────────────────────────────────────────────────────────────
def snapshot_local():
    """把受保护路径的**当前工作区内容**按内容哈希存档；返回本次新增/更新条数。"""
    added = 0
    scan = []
    for f in PROTECTED_ROOT_FILES:
        scan.append(f)
    for pref in PROTECTED_PREFIXES:
        base = os.path.join(ROOT, pref)
        if not os.path.isdir(base):
            continue
        for dp, dn, fn in os.walk(base):
            dn[:] = [d for d in dn if d not in ("__pycache__", ".git")]
            for n in fn:
                scan.append(os.path.relpath(os.path.join(dp, n), ROOT).replace("\\", "/"))
    for rel in scan:
        if not is_protected(rel):
            continue
        ap = os.path.join(ROOT, rel)
        try:
            if not os.path.isfile(ap) or os.path.getsize(ap) > MAX_SNAPSHOT_BYTES:
                continue
            raw = open(ap, "rb").read()
        except Exception:
            continue
        h = hashlib.sha1(raw).hexdigest()[:12]
        d = os.path.join(BACKUP_DIR, os.path.dirname(rel))
        p = os.path.join(d, f"{os.path.basename(rel)}.{h}.gz")
        if os.path.exists(p):
            continue
        os.makedirs(d, exist_ok=True)
        with gzip.open(p, "wb") as fh:
            fh.write(raw)
        added += 1
    return added


def restore_from_backup(rel, sha12):
    p = os.path.join(BACKUP_DIR, os.path.dirname(rel), f"{os.path.basename(rel)}.{sha12}.gz")
    if not os.path.exists(p):
        return False
    with gzip.open(p, "rb") as fh:
        raw = fh.read()
    ap = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(ap), exist_ok=True)
    open(ap, "wb").write(raw)
    return True


# ── 锁③ 零丢失推送 ────────────────────────────────────────────────────────────
def safe_push(changes, message, force_paths=()):
    """changes: {path: bytes|None}；None 表示删除。返回 (ok, detail)。

    机制：建树前当场重取 HEAD（消灭陈旧基线），base_tree=当前 HEAD 树，
    commit parent=当前 HEAD，ref 用 force:false 更新（非快进即失败并重试）。
    推后**强制** path 集校验：推前存在而推后消失且不在 changes 里 ⇒ 立即恢复。
    """
    before = remote_manifest()
    allow_delete = {p for p, v in changes.items() if v is None}
    for attempt in range(4):
        try:
            cur = head_sha()
            tree_entries = []
            for path, content in changes.items():
                if content is None:
                    tree_entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
                    continue
                b = _req("POST", f"/repos/{REPO}/git/blobs",
                         {"content": base64.b64encode(content).decode(), "encoding": "base64"})
                tree_entries.append({"path": path, "mode": "100644", "type": "blob", "sha": b["sha"]})
            commit_cur = _req("GET", f"/repos/{REPO}/git/commits/{cur}")
            tree = _req("POST", f"/repos/{REPO}/git/trees",
                        {"base_tree": commit_cur["tree"]["sha"], "tree": tree_entries})
            nc = _req("POST", f"/repos/{REPO}/git/commits",
                      {"message": message, "tree": tree["sha"], "parents": [cur]})
            _req("PATCH", f"/repos/{REPO}/git/refs/heads/{BRANCH}",
                 {"sha": nc["sha"], "force": False})
            after = remote_manifest(nc["sha"])
            ign = load_ignore()
            lost = [p for p in before
                    if p not in after and p not in allow_delete
                    and is_protected(p) and p not in ign]
            if lost:
                _heal_paths(lost, before, note=f"safe_push 后发现 {len(lost)} 路径丢失")
                return False, {"commit": nc["sha"], "lost": lost, "healed": True}
            return True, {"commit": nc["sha"], "lost": []}
        except urllib.error.HTTPError as e:
            if e.code in (409, 422) or "not a fast forward" in str(e):
                time.sleep(2 * (attempt + 1))
                continue
            raise
        except Exception:
            time.sleep(2 * (attempt + 1))
            continue
    return False, {"error": "4 次重试仍失败"}


def _heal_paths(paths, manifest, note=""):
    """用 with 的 manifest 里的 blob 重建丢失路径（单次恢复提交）。"""
    entries = []
    for p in paths:
        sha = manifest.get(p)
        if sha:
            entries.append({"path": p, "mode": "100644", "type": "blob", "sha": sha})
    if not entries:
        return False
    cur = head_sha()
    commit_cur = _req("GET", f"/repos/{REPO}/git/commits/{cur}")
    tree = _req("POST", f"/repos/{REPO}/git/trees",
                {"base_tree": commit_cur["tree"]["sha"], "tree": entries})
    nc = _req("POST", f"/repos/{REPO}/git/commits",
              {"message": f"fix(nolost): 自愈恢复 {len(entries)} 个被静默覆盖的文件（nolost_guard）",
               "tree": tree["sha"], "parents": [cur]})
    _req("PATCH", f"/repos/{REPO}/git/refs/heads/{BRANCH}", {"sha": nc["sha"], "force": False})
    log_event({"kind": "heal", "severity": "high", "paths": entries and [e["path"] for e in entries],
               "commit": nc["sha"], "note": note})
    return True


# ── 基线（判「丢失」的唯一参照）──────────────────────────────────────────────
def load_baseline():
    try:
        return json.load(open(BASELINE_PATH, encoding="utf-8"))
    except Exception:
        return {}


def save_baseline(man):
    """🛡 2026-11-30：豁免只对「远端确实不存在」的路径生效。
    远端仍在册的登记路径必须留在基线里，否则它一旦被真覆盖就永远查不出来（盲区）。"""
    ign = effective_ignore(man)
    b = {p: s for p, s in man.items() if is_protected(p) and p not in ign}
    json.dump(b, open(BASELINE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(b)


def load_ignore():
    try:
        return set(json.load(open(IGNORE_PATH, encoding="utf-8")).get("paths", []))
    except Exception:
        return set()


def effective_ignore(manifest):
    """登记册里真正需要豁免的路径 = 登记过 且 远端当前不存在。

    远端仍存在 ⇒ 豁免无意义（它没被删），自动失效并记日志，
    避免「误登记一次、从此不再受守护」的永久盲区（实证：guard_index_js_tdz.py /
    sync_westock_portfolio.py 被 2026-11-29 批量退役误登记，文件却仍在仓里）。
    """
    ign = load_ignore()
    stale = sorted(p for p in ign if p in manifest)
    if stale:
        log_event({"kind": "ignore_auto_cleared", "severity": "low", "paths": stale,
                   "note": "登记为已删除但远端仍存在 ⇒ 自动恢复守护（无需人工改 JSON）"})
        return ign - set(stale)
    return ign


def add_ignore(paths, reason="", owner=""):
    """登记「有意删除」。旧格式（paths 数组）保持兼容，另加 entries 逐条留痕。"""
    cur = load_ignore() | set(paths)
    try:
        old = json.load(open(IGNORE_PATH, encoding="utf-8"))
    except Exception:
        old = {}
    entries = old.get("entries") or {}
    for p in paths:
        entries.setdefault(p, {"deleted_at": ts(), "owner": owner or os.environ.get("COMPUTERNAME", "unknown"),
                               "reason": reason or "未写原因"})
    os.makedirs(os.path.dirname(IGNORE_PATH), exist_ok=True)
    # 🔴 2026-11-30 修 bug：原实现第 391 行 `"reason": reason` **直接覆盖**顶层原因说明，
    #   于是每次新登记的 reason 都会把历年退役理由（FF3 / SECTOR_YEAR_FLOW / v6_memo / 274py
    #   审计）整段冲掉，只留最新一条 —— 已实测把 11-05~11-29 的完整退役史洗成一句话。
    #   修法：改为**只追加不覆盖**（带日期前缀），同一句不重复追加。
    _prev = str(old.get("reason") or "").strip()
    _new = (reason or "").strip()
    if _new and _new not in _prev:
        _reason_final = (_prev + "\n" + f"[{ts()}] {_new}").strip() if _prev else f"[{ts()}] {_new}"
    else:
        _reason_final = _prev or _new
    json.dump({"_readme": "有意删除、不参与自愈的受保护路径（NOLOST_IGNORE）。删受保护文件前必须先登记，否则守卫会补回。"
                          "远端若重新出现该路径，豁免自动失效并恢复守护。",
               "reason": _reason_final, "updated": ts(), "paths": sorted(cur), "entries": entries},
              open(IGNORE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return cur


def remove_ignore(paths, reason="撤销登记"):
    """撤销登记（误登记 / 文件已复活）。撤销后该路径重新受零丢失守护。"""
    cur = load_ignore() - set(paths)
    try:
        old = json.load(open(IGNORE_PATH, encoding="utf-8"))
    except Exception:
        old = {}
    entries = old.get("entries") or {}
    removed = []
    for p in paths:
        if p in cur:
            continue
        removed.append(p)
        entries.pop(p, None)
    os.makedirs(os.path.dirname(IGNORE_PATH), exist_ok=True)
    json.dump({"_readme": old.get("_readme") or "有意删除、不参与自愈的受保护路径（NOLOST_IGNORE）。",
               "reason": reason, "updated": ts(), "paths": sorted(cur), "entries": entries},
              open(IGNORE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if removed:
        log_event({"kind": "ignore_revoked", "severity": "low", "paths": removed, "note": reason})
    return cur, removed


def audit_ignore():
    """只读体检：登记册 × 实况 × 禁删清单。

    输出三类：
      · registered_but_present : 登记说「已删」，远端却还在 ⇒ 登记失真（豁免已自动失效，不漏防，但清单需收口）
      · conflicts              : 既在禁删清单、又在登记册，且**远端确实已不存在** ⇒ 真冲突（被删了但清单说禁删）
      · ok                     : 登记册与实况一致
    """
    ign = load_ignore()
    try:
        man = remote_manifest()
    except Exception as e:
        man = None
        net_err = str(e)[:160]
    dnd = os.path.join(ROOT, "DO_NOT_DELETE.md")
    rules = set()
    try:
        text = open(dnd, encoding="utf-8", errors="replace").read()
        for m in re.finditer(r"`([^`\n]+)`", text):
            raw = m.group(1).strip()
            if raw and ("/" in raw or raw.endswith((".py", ".html", ".js", ".yml", ".yaml", ".md"))):
                rules.add(raw)
    except Exception as e:
        return {"error": f"读 DO_NOT_DELETE.md 失败: {e}", "ignore_count": len(ign)}

    present = sorted(p for p in ign if man is not None and p in man) if man is not None else []
    gone = [p for p in ign if man is None or p not in man]

    def hit(p):
        base = os.path.basename(p)
        for q in rules:
            if p == q or base == q or (q.endswith(base) and "/" not in q and len(q) > 4):
                return q
        return None

    conflicts = []
    for p in sorted(gone):
        q = hit(p)
        if q:
            conflicts.append({"path": p, "rule": q, "remote_exists": False})
    out = {"at": ts(), "ignore_count": len(ign), "protected_rules": len(rules),
           "registered_but_present": present,
           "conflicts": conflicts}
    if man is None:
        out["net_error"] = net_err
    out["hint"] = ("registered_but_present 非空 ⇒ 清单失真（代码已自动恢复其守护；建议择期 unignore 收口）。"
                   "conflicts 非空 ⇒ 文件确实已删但禁删清单仍保护它，需人判断是「删错了」还是「清单过期」。")
    return out



# ── 体检 ─────────────────────────────────────────────────────────────────────
def check(update_baseline=False):
    """判据：只认「基线里有过、现在远端没了、且未登记有意删除」= 静默覆盖。
    本地存在但远端没有 = 未发布改动（进 UNPUBLISHED 账本），不算丢失、不触发自愈。"""
    man = remote_manifest()
    base = load_baseline()
    ign = effective_ignore(man)
    if not base:
        # 首次运行：以当前远端为基线播种
        save_baseline(man)
        base = load_baseline()
    lost = sorted(p for p in base if p not in man and p not in ign)
    local_only = sorted(p for p in _local_protected_files() if p not in man)
    out = {
        "at": ts(),
        "head": head_sha()[:12],
        "remote_files": len(man),
        "baseline_files": len(base),
        "silently_clobbered": lost,
        "local_unpublished_count": len(local_only),
        "local_unpublished_sample": local_only[:8],
        # 🛡 登记册诊断：registered=全册；active=真正生效的豁免（远端确实不存在）
        "ignore_registered": len(load_ignore()),
        "ignore_active": len(ign),
    }
    if update_baseline and not lost:
        save_baseline(man)
    return out


def _local_protected_files():
    out = []
    for f in PROTECTED_ROOT_FILES:
        if os.path.isfile(os.path.join(ROOT, f)):
            out.append(f)
    for pref in PROTECTED_PREFIXES:
        base = os.path.join(ROOT, pref)
        if not os.path.isdir(base):
            continue
        for dp, dn, fn in os.walk(base):
            dn[:] = [d for d in dn if d not in ("__pycache__", ".git")]
            for n in fn:
                rel = os.path.relpath(os.path.join(dp, n), ROOT).replace("\\", "/")
                if is_protected(rel):
                    out.append(rel)
    return out


def _local_dirty_protected():
    try:
        r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                           cwd=ROOT, capture_output=True, text=True, timeout=60)
        dirty = []
        for line in r.stdout.splitlines():
            p = line[3:].strip().strip('"')
            if " -> " in p:
                p = p.split(" -> ")[-1]
            if is_protected(p):
                dirty.append({"path": p, "state": line[:2].strip()})
        return dirty
    except Exception:
        return []


# ── 日志 ─────────────────────────────────────────────────────────────────────
def log_event(ev):
    ev.setdefault("at", ts())
    try:
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    except Exception:
        pass


def write_unpublished():
    d = _local_dirty_protected()
    payload = {
        "_readme": "双机未发布改动账本（nolost_guard 自动生成）。对方推前必读：这些路径的线上版本可能落后于某人工作区。",
        "machine": os.environ.get("COMPUTERNAME", "unknown"),
        "updated": ts(),
        "count": len(d),
        "items": d,
    }
    os.makedirs(os.path.dirname(UNPUB_PATH), exist_ok=True)
    open(UNPUB_PATH, "w", encoding="utf-8").write(json.dumps(payload, ensure_ascii=False, indent=2))
    return payload


def _heal_from_baseline(lost, base, note=""):
    """用基线里的 blob sha 直接重建（最快、逐字节等价）；blob 被 GC 则回落到本机快照内容。"""
    ok = False
    cand = {p: base[p] for p in lost if p in base}
    if cand:
        try:
            ok = _heal_paths(list(cand), cand, note=note)
        except Exception as e:
            log_event({"kind": "heal_blob_fail", "err": str(e)[:200], "paths": list(cand)})
            ok = False
    if ok:
        return list(cand), True
    # 回落：本机 backup/nolost 快照
    changes, ver = {}, base.get("__ver__", 0)
    for p in lost:
        d = os.path.join(BACKUP_DIR, os.path.dirname(p))
        if not os.path.isdir(d):
            continue
        pref = os.path.basename(p) + "."
        files = [f for f in os.listdir(d) if f.startswith(pref) and f.endswith(".gz")]
        if not files:
            continue
        files.sort(reverse=True)  # 取最新
        with gzip.open(os.path.join(d, files[0]), "rb") as fh:
            changes[p] = fh.read()
    if changes:
        ok, _det = safe_push(changes, "fix(nolost): 从本机快照恢复远端被覆盖文件（nolost_guard）")
        return list(changes), ok
    return [], False


def check_feature_anchors(manifest=None):
    """🛡 主人令 2026-11-26：核对远端 index.html 的功能锚点是否还在。

    返回 {"checked": n, "missing": [{id,label,needle,owner}], "error": str|None}。
    - 只读远端 blob，不改任何文件、不自动回滚（避免误伤有令迭代）。
    - 锚点缺失只写 high 告警日志，供双机/巡检/主人核对命令来源。
    - 登记册不存在或解析失败 → 返回 error，不阻断既有路径守卫。
    """
    out = {"checked": 0, "missing": [], "error": None}
    try:
        with open(ANCHORS_PATH, encoding="utf-8") as f:
            cfg = json.load(f)
        anchors = cfg.get("anchors") or []
        target = cfg.get("target") or "index.html"
        if not anchors:
            out["error"] = "anchors empty"
            return out
        man = manifest or remote_manifest()
        sha = man.get(target)
        if not sha:
            out["error"] = f"target {target} not in remote manifest"
            return out
        html = blob_text(sha).decode("utf-8", errors="replace")
        out["checked"] = len(anchors)
        for a in anchors:
            needle = a.get("needle") or ""
            if needle and needle not in html:
                out["missing"].append({
                    "id": a.get("id"), "label": a.get("label"),
                    "needle": needle, "owner": a.get("owner"),
                })
        return out
    except Exception as e:
        out["error"] = f"{e.__class__.__name__}: {e}"
        return out


def cycle():
    real_machine = os.environ.get("NOLOST_CI") != "1"
    snap = snapshot_local() if real_machine else 0
    ck = check()
    lost = ck["silently_clobbered"]
    # 🛡 功能锚点巡检（与路径守卫并行，互不干扰）
    fa = check_feature_anchors()
    if fa["error"]:
        log_event({"kind": "feature_anchor_error", "severity": "low", "error": fa["error"]})
    elif fa["missing"]:
        log_event({"kind": "feature_anchor_missing", "severity": "high",
                   "checked": fa["checked"], "missing": fa["missing"],
                   "hint": "线上 index.html 主人功能标记消失；若为有令删除请更新 FEATURE_ANCHORS.json 移除该锚点并写明 owner，否则视为无命令回滚"})
    healed = []
    if lost:
        base = load_baseline()
        healed, ok = _heal_from_baseline(lost, base, note="cycle 检出静默覆盖")
        log_event({"kind": "clobber_detected", "severity": "high", "lost": lost,
                   "healed": healed, "ok": ok})
    # 自愈后重取远端，刷新基线（基线只进不退：新出现的受保护路径也纳入）
    if healed:
        man = remote_manifest()
        save_baseline(man)
    # 云端 CI 不写 UNPUBLISHED（它 checkout 是干净的，写了会冲掉真机的未发布账本）
    unp_count = write_unpublished()["count"] if real_machine else -1
    out = {"at": ts(), "snapshot_new": snap, "clobbered": lost,
           "healed": healed, "unpublished": unp_count,
           "feature_anchors": {"checked": fa["checked"], "missing_n": len(fa["missing"])}}
    log_event({"kind": "cycle", **out})
    return out


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "check":
        print(json.dumps(check(), ensure_ascii=False, indent=2))
    elif cmd == "anchors":
        print(json.dumps(check_feature_anchors(), ensure_ascii=False, indent=2))
    elif cmd == "seed":
        n = save_baseline(remote_manifest())
        print(json.dumps({"ok": True, "baseline_files": n, "path": BASELINE_PATH}, ensure_ascii=False))
    elif cmd == "snapshot":
        n = snapshot_local()
        print(json.dumps({"new_snapshots": n, "dir": BACKUP_DIR}, ensure_ascii=False))
    elif cmd == "cycle":
        print(json.dumps(cycle(), ensure_ascii=False, indent=2))
    elif cmd == "heal":
        ck = check()
        if not ck["silently_clobbered"]:
            print(json.dumps({"ok": True, "msg": "无静默覆盖"}, ensure_ascii=False))
            return 0
        healed, ok = _heal_from_baseline(ck["silently_clobbered"], load_baseline(), note="手动 heal")
        if ok:
            save_baseline(remote_manifest())
        print(json.dumps({"healed": healed, "ok": ok}, ensure_ascii=False))
    elif cmd == "ignore":
        # 🔴 2026-11-30 修 CLI bug：原实现只过滤以 `--` 开头的参数，`--reason` 的**值**
        #   （普通文本，不以 -- 开头）会被并进 rest ⇒ 当场被登记成一条「路径」。
        #   实证：登记 6 个现金流路径时，reason 全文成了第 7 条路径（含中文与标点），
        #   既污染 paths 又污染 entries，`audit`/`check` 会一直报一条不存在的路径。
        #   修法：先把 `--reason <v>` 成对摘除，再做路径切分。
        _args = argv[2:]
        reason = ""
        _clean = []
        _i = 0
        while _i < len(_args):
            _a = _args[_i]
            if _a == "--reason":
                if _i + 1 < len(_args):
                    reason = _args[_i + 1]
                    _i += 2
                    continue
                _i += 1
                continue
            if _a.startswith("--reason="):
                reason = _a.split("=", 1)[1]
                _i += 1
                continue
            if not _a.startswith("--"):
                _clean.append(_a)
            _i += 1
        paths = [p for p in ",".join(_clean).split(",") if p]
        cur = add_ignore(paths, reason=reason or "命令行登记")
        print(json.dumps({"ok": True, "ignore_count": len(cur), "registered": paths}, ensure_ascii=False))
    elif cmd == "unignore":
        paths = [p for p in ",".join([a for a in argv[2:] if not a.startswith("--")]).split(",") if p]
        cur, removed = remove_ignore(paths)
        print(json.dumps({"ok": True, "ignore_count": len(cur), "revoked": removed}, ensure_ascii=False))
    elif cmd == "audit":
        print(json.dumps(audit_ignore(), ensure_ascii=False, indent=2))
    elif cmd == "push":
        msg, files = "chore(nolost): 推送", []
        for i, a in enumerate(argv):
            if a == "--msg":
                msg = argv[i + 1]
            if a == "--files":
                files = argv[i + 1].split(",")
        changes = {f: open(os.path.join(ROOT, f), "rb").read() for f in files if os.path.isfile(os.path.join(ROOT, f))}
        ok, det = safe_push(changes, msg)
        print(json.dumps({"ok": ok, **det}, ensure_ascii=False, indent=2))
        return 0 if ok else 1
    else:
        print("用法: check|snapshot|cycle|heal|push|ignore|unignore|audit|seed|anchors", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
