#!/usr/bin/env python3
"""
v8 自愈监控闭环（self_heal_monitor.py）

设计目标：不再依赖用户发现和催促。
每 10-20 分钟自动运行，检测以下异常并自动修复：

  P0-1: candidate.json 丢失「外资研投」源 → 自动拉取外资研投数据并入 + push
  P0-2: STOCK_MOMENTUM_STATE.js 新鲜度 → 源=PDF OCR 人工流程（主人盘后选股 PDF → OCR）；陈旧只记 WARN 免邮件，不升级 FAIL（与 v8_health_check.py 方针对齐，禁止某模块特立独行）
  P0-3: MOMENTUM_FILTER.js（动量共识筛选卡源）新鲜度确认：缺失/解析失败=FAIL（真异常）；V2 源比 filter 新=待重算 WARN 留痕（dispatcher 应已派发）；其余=OK。本机不 push（云端 cloud_dispatcher/算法链为修复方）
  P1-1: zsxq_token 缺失/失效 → 告警（需用户补 token）

退出码：
  0 = 一切正常（无需动作）
  1 = 已执行自愈修复
  2 = 发现问题但无法自动修复（需人工介入）

用法：
  python self_heal_monitor.py              # 检查 + 自动修复
  python self_heal_monitor.py --check-only # 仅检查，不执行修复
  python self_heal_monitor.py --json       # JSON 输出（供自动化消费）
"""

import json
import os
import re
import shutil
import sys
import subprocess
import argparse
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import Counter

# ── 配置 ──────────────────────────────────────────────
ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "raw_data"
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "out"
ALGO_DIR = ROOT / "algorithms"

CST = timezone(timedelta(hours=8))
# 2026-11-04 治本：不再硬编码他机绝对路径（旧值 C:/Users/Administrator/... 本机不存在，
# 曾致 P0-4 自愈分支 FileNotFoundError 崩溃）；动态取当前运行解释器，跨机可用。
PYTHON = sys.executable

# 外资研投 token 文件
ZSXQ_TOKEN_FILE = ROOT / "data" / "zsxq_token.json"

# 🔴 2026-09-11 主人令「怎么又异常了？也没人通知我」一劳永逸修复之二：
#   根因：token 只存在【仓库工作区】这一处，而本机并发会话/清理类操作会把工作区内
#   未跟踪的 data/*.json 当成"遗留文件"清掉（git 本身不会删 ignored 文件，
#   删除来自文件系统层直接操作）→ 文件消失且本地零副本，只能人工重补。
#   修复：外置权威副本（仓库之外，~/.workbuddy/ 不被仓库清理波及）。
#   - 仓库缺、外置在 → 自动回填（真自愈，无需人工）；
#   - 仓库在、外置缺 → 自动补写外置副本（双写保护，静默）；
#   - 两处皆无/格式非法 → 真异常，走 v8_send_alert.py 发邮件（状态翻转即发，6h 冷却去重）。
ZSXQ_TOKEN_BACKUP = Path.home() / ".workbuddy" / "v8_zsxq_token.json"
ALERT_STATE_FILE = Path.home() / ".workbuddy" / "v8_selfheal_alert_state.json"
TOKEN_ALERT_COOLDOWN_HOURS = 6

# --check-only 模式下禁止一切副作用（不写盘、不发信），保持只读语义
CHECK_ONLY = False

# 关键数据文件
CANDIDATE_FILE = RAW_DIR / "candidate.json"
MOMENTUM_FILE = DATA_DIR / "STOCK_MOMENTUM_STATE.js"
MOMENTUM_FILTER_FILE = DATA_DIR / "MOMENTUM_FILTER.js"
GUANLAN_WATCHLIST = OUT_DIR / "guanlan_watchlist.json"

# STOCK_MOMENTUM_STATE 最大允许陈旧天数（仅用于计龄与展示，不再作为 FAIL 升级阈值）
# 源为 PDF OCR 人工流程：主人盘后选股 PDF → OCR 后才刷新，自动巡检无法修复。
# 容忍 3 天日历间隔用于展示 age，但陈旧本身只记 WARN、不升级 FAIL（与 v8_health_check.py 对齐）。
MOMENTUM_MAX_STALE_DAYS = 3

# 🔴 2026-10-14 一劳永逸对齐：P0-2 源=PDF OCR 人工流程 → 陈旧只 WARN 免邮件，绝不升级 FAIL。
#   （此前误设为 False 并把陈旧判 FAIL/exit=2，与 v8_health_check.py L2297 的「MOMENTUM→warn」降级口径矛盾，
#    造成每轮 P0-2 陈旧都误报 exit=2。现改回 True，陈旧仅留痕、不阻断。）
MOMENTUM_MANUAL_DEPENDENCY = True

# 保留兼容占位（不再使用）
_MOMENTUM_KNOWN_QUIET_PREFIXES = ("last_day=",)


# 🔴 2026-10-29 一劳永逸（九宝令）：INVEST_AVOID 此前仅靠 v8_morning_plan.yml 07:50 单点触发，
#   漏跑即无人兜底 → 长期假红。自愈直接复用 v8_health_check 同一套红线函数，杜绝口径分裂。
try:
    sys.path.insert(0, str(ROOT))
    from v8_health_check import (
        parse_time as _hc_parse_time,
        _hard_cap_for_owner_rule as _hc_hard_cap,
        _next_trading_mark as _hc_next_mark,
        _legit_ceiling_cycle as _hc_cycle_cap,
        _REG_CYCLE_MARK as _hc_reg_mark,
    )
    _HC_AVAILABLE = True
except Exception as _hc_err:
    _HC_AVAILABLE = False
    _hc_err = _hc_err


def now_cst():
    return datetime.now(CST)


def log(msg, level="INFO"):
    ts = now_cst().strftime("%H:%M:%S")
    line = "[" + ts + "] [" + level + "] " + msg
    # --json 模式下 stdout 只留纯净 JSON，日志走 stderr（2026-08-19 修复）
    if getattr(log, "to_stderr", False):
        print(line, file=sys.stderr)
    else:
        print(line)


# ── P0-1: candidate.json 外资研投源检查 ─────────────────

def check_candidate_guanlan():
    # 🔴 2026-10-14 实测口径改造（主人授权，根治 28 天化石盲区）：
    #   旧口径只查 source_dist 是否含「外资研投」key —— 47 只 09-16 化石无缝通过 28 天。
    #   新口径: key 存在 **且** 外资研投股票 last_seen 最大值距今 ≤ 4 个日历日。
    #   （4 天 > 单个长周末，覆盖 10-01~10-08 国庆之外的常规假期；真断供第 5 天必炸）
    if not CANDIDATE_FILE.exists():
        return False, {}, 0, "FILE_MISSING"
    try:
        d = json.load(open(CANDIDATE_FILE, encoding="utf-8"))
        sd = d.get("source_dist") or {}
        has = "外资研投" in sd
        total = d.get("total", 0)
        det = "sources=" + str(list(sd.keys())) + ", total=" + str(total)
        if not has:
            return False, sd, total, det + "（缺外资研投源）"
        # 实测新鲜度：扫外资研投股票的 last_seen 最大值
        stocks = d.get("stocks") or {}
        if isinstance(stocks, list):
            stocks = {str(i): s for i, s in enumerate(stocks)}
        max_seen = ""
        n_gk = 0
        for s in stocks.values():
            try:
                if "外资研投" in (s.get("sources") or []):
                    n_gk += 1
                    ls = str(s.get("last_seen", "") or "")
                    if ls > max_seen:
                        max_seen = ls
            except Exception:
                continue
        if n_gk == 0 or not max_seen:
            return False, sd, total, det + "（外资研投 0 只/无 last_seen）"
        try:
            age_days = (datetime.now(CST).date()
                        - datetime.strptime(max_seen, "%Y-%m-%d").date()).days
        except ValueError:
            return False, sd, total, det + f"（last_seen 格式异常: {max_seen}）"
        if age_days > 4:
            return False, sd, total, (det + f"（陈旧: last_seen 最大值 {max_seen}"
                                      f"，距今 {age_days} 天 —— token/抓取链疑断供）")
        return True, sd, total, det + f"（外资研投 {n_gk} 只, last_seen={max_seen}, 新鲜）"
    except Exception as e:
        return False, {}, 0, "PARSE_ERROR: " + str(e)


def heal_candidate_guanlan(dry_run=False):
    # 1. 检查 token
    if not ZSXQ_TOKEN_FILE.exists():
        return False, "zsxq_token.json 不存在，无法拉取外资研投数据。需用户提供 token。"
    # 2. 检查/生成 watchlist —— 🔴 2026-10-14: 缺失 **或陈旧(非今日)** 都重跑 extractor
    #    （旧逻辑只在缺失时跑 → watchlist 停在旧日期也无人刷新，配合池子化石盲区 28 天）
    need_fetch = True
    gw_updated_day = ""
    if GUANLAN_WATCHLIST.exists():
        try:
            gw = json.load(open(GUANLAN_WATCHLIST, encoding="utf-8"))
            gw_updated_day = str(gw.get("updated", ""))[:10]
            need_fetch = (gw_updated_day != now_cst().strftime("%Y-%m-%d"))
        except Exception:
            need_fetch = True
    if need_fetch:
        log("外资研投 watchlist 缺失或陈旧(updated=" + str(gw_updated_day) + ")，运行 guanlan_extractor.py...", "RUN")
        r = subprocess.run(
            [PYTHON, str(ALGO_DIR / "guanlan_extractor.py")],
            capture_output=True, text=True, cwd=str(ROOT), timeout=300
        )
        if r.returncode != 0:
            reason = {42: "HTTP 401 凭据失效（token 过期/被注销）",
                      43: "API 持续返回空（限流/接口变化）",
                      44: "帖子解析出 0 研报（解析器疑似失效）"}.get(
                r.returncode, "rc=" + str(r.returncode))
            return False, "guanlan_extractor 硬失败: " + reason + " | " + (r.stdout or "")[-200:]
        log("guanlan_extractor 成功: " + (r.stdout or "")[:100], "OK")
    if not GUANLAN_WATCHLIST.exists():
        return False, "guanlan_extractor 跑完但 watchlist 仍不存在"
    try:
        gw = json.load(open(GUANLAN_WATCHLIST, encoding="utf-8"))
        gw_updated = gw.get("updated", "")
        gw_total = gw.get("total", 0)
        log("watchlist: updated=" + str(gw_updated) + ", total_stocks=" + str(gw_total), "INFO")
    except Exception as e:
        return False, "watchlist 解析失败: " + str(e)
    if dry_run:
        return True, "[DRY_RUN] 将并入外资研投数据并 push"
    # 3. 合并基座强制对齐远端真身（🔴 2026-12-22 审计修复：本地 raw_data/candidate.json 是
    #    stage_to_raw 从本地陈旧数据派生的镜像，直接在其上合并再推 = 整池回退炸弹。
    #    单文件 checkout origin/main，绝不 pull --rebase。刷新失败则 fail-closed 放弃本次修复。）
    log("合并基座对齐远端真身 (raw_data/candidate.json)...", "RUN")
    _fr = subprocess.run(["git", "fetch", "origin", "main"], capture_output=True,
                         text=True, cwd=str(ROOT), timeout=300)
    _co = subprocess.run(
        ["git", "checkout", "origin/main", "--",
         CANDIDATE_FILE.relative_to(ROOT).as_posix()],
        capture_output=True, text=True, cwd=str(ROOT), timeout=180
    )
    if _co.returncode != 0:
        return False, "合并基座刷新失败(fail-closed，绝不在陈旧镜像上合并): " + (_co.stderr or _fr.stderr or "")[-180:]
    log("基座已对齐远端 (update_time 见文件)", "OK")
    # 4. 执行合并
    log("开始增量并入外资研投到 candidate.json...", "RUN")
    merge_result = _merge_guanlan_to_candidate()
    if not merge_result["success"]:
        return False, merge_result["message"]
    # 4. git push
    push_result = _push_candidate(merge_result)
    return push_result["success"], push_result["message"]


def _merge_guanlan_to_candidate():
    sys.path.insert(0, str(ALGO_DIR))
    try:
        from build_candidate_pool import _norm, resolve_clean_name
    except ImportError as e:
        return {"success": False, "message": "无法导入 _norm: " + str(e)}
    try:
        pool = json.load(open(CANDIDATE_FILE, encoding="utf-8"))
        gw = json.load(open(GUANLAN_WATCHLIST, encoding="utf-8"))
    except Exception as e:
        return {"success": False, "message": "文件读取失败: " + str(e)}

    stocks = pool["stocks"]
    gw_stocks = gw.get("stocks", [])
    if isinstance(gw_stocks, dict):
        gw_stocks = list(gw_stocks.values())

    added = 0
    for s in gw_stocks:
        code_raw = str(s.get("code", "")).strip()
        name = s.get("name", "")
        market_raw = s.get("market", "")
        full_code = s.get("full_code", "")
        result = _norm(code_raw, name, market_raw, full_code)
        if result is None:
            continue
        padded_code, clean_name, mkt_key, board = result
        # 🛡 2026-09-23 一劳永逸（本函数是错名的传播口）：原直接写 clean_name，而 _norm 只做
        #   代码/市场格式化、不校名字 ⇒ 港股研报名被原样贴到 zfill(6) 后的 A 股码上
        #   （00807 上海实业环境 → 000807 顶掉 云铝股份；同理 000591/000703… 共 880 组同号）。
        #   改走全站唯一校入口 resolve_clean_name：
        #   东财 f58(云端权威) > stock_names.json(A股权威) > 干净原名 > 代码兜底。
        _auth = resolve_clean_name(padded_code, mkt_key, clean_name or name)
        key = mkt_key + "_" + padded_code
        if key not in stocks:
            stocks[key] = {
                "name": _auth or clean_name or name,
                "code": padded_code,
                "market": market_raw,
                "sources": ["外资研投"],
                "first_seen": s.get("added_date", ""),
            }
            added += 1
        else:
            if "外资研投" not in stocks[key].get("sources", []):
                stocks[key]["sources"].append("外资研投")
            # 存量条目名字若是错的（历史遗留）→ 用权威名就地纠正，不必等下一轮重建
            if _auth and stocks[key].get("name") != _auth:
                stocks[key]["name"] = _auth

    sd = Counter()
    for v in stocks.values():
        for src in v.get("sources", []):
            sd[src] += 1
    pool["source_dist"] = dict(sd)
    pool["total"] = len(stocks)
    pool["update_time"] = now_cst().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(CANDIDATE_FILE, "w", encoding="utf-8") as f:
            json.dump(pool, f, ensure_ascii=False, indent=2)
    except Exception as e:
        return {"success": False, "message": "写入失败: " + str(e)}

    return {
        "success": True,
        "message": "并入完成: +" + str(added) + "新, 总计" + str(len(stocks)) + "只",
        "stats": {"total": len(stocks), "added": added, "source_dist": dict(sd)},
    }


def _push_candidate(merge_result):
    """🔴 2026-12-22 重写（主人令审计「先查清楚，该修就修」）。
    旧流程 = git pull --rebase --autostash + 本地 commit + git push，在本机工作区有两颗雷：
      ① 本地 main 停在 12-10 且 shallow graft 截断历史（merge-base 为空、git 报 unrelated
        histories）⇒ pull --rebase 会把几十个本地提交当孤儿逐个重放 ⇒ 冲突地狱；实测 pull 60s 超时。
      ② 本地 raw_data/candidate.json 是 stage_to_raw 从本地陈旧数据派生的镜像（外资研投
        last_seen 停在 12-09，远端真身是 12-16）⇒ 在陈旧基座上合并再推 = 整池回退炸弹。
    新流程：
      ① 合并基座强制取远端真身（heal 主流程 step3 已先 git checkout origin/main 单文件刷新）；
      ② 推送走 Git Database API 单文件通道（blob→tree→commit→ref，基于远端 tip，与净室同款），
        绝不动本地 git 状态、绝不重放历史。"""
    stats = merge_result.get("stats", {})
    added_val = stats.get("added", 0)
    msg = "fix(candidate): 自愈并入外资研投(+" + str(added_val) + ") [self_heal_monitor]"
    try:
        content = CANDIDATE_FILE.read_bytes()
        rel = CANDIDATE_FILE.relative_to(ROOT).as_posix()
        return _api_push_file(rel, content, msg, ok_msg="已推送: " + merge_result["message"])
    except Exception as e:
        return {"success": False, "message": "API 推送异常: " + str(e)}


def _gh_token():
    for _env in ("V8_GH_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        _v = os.environ.get(_env)
        if _v and _v.strip():
            return _v.strip()
    try:
        return (Path.home() / ".workbuddy" / "v8_gh_token.txt").read_text(
            encoding="utf-8").strip()
    except Exception:
        return ""


def _api_push_file(repo_path, content_bytes, msg, ok_msg="", _retries=2):
    """Git Database API 单文件推送：blob → tree(base_tree=远端tip) → commit(parent=远端tip) → ref。
    tip 有竞态（数据 bot 连环推）时 409，重取 tip 重试。"""
    import base64 as _b64
    import urllib.request as _ur
    tok = _gh_token()
    if not tok:
        return {"success": False, "message": "无 GitHub token（V8_GH_TOKEN/GITHUB_TOKEN/~/.workbuddy/v8_gh_token.txt），无法 API 推送"}
    H = {"Authorization": "token " + tok, "Accept": "application/vnd.github+json",
         "User-Agent": "self-heal-bot"}
    API = "https://api.github.com/repos/ah-quant999/quant-scanner-v8/git/"

    def api(url, data=None):
        req = _ur.Request(url, headers=H,
                          data=json.dumps(data).encode("utf-8") if data is not None else None,
                          method="POST" if data is not None else "GET")
        return json.loads(_ur.urlopen(req, timeout=90).read())

    last_err = ""
    for attempt in range(_retries + 1):
        try:
            ref = api(API + "ref/heads/main")
            tip = ref["object"]["sha"]
            tip_c = api(API + "commits/" + tip)
            blob = api(API + "blobs", {"content": _b64.b64encode(content_bytes).decode("ascii"),
                                       "encoding": "base64"})
            tree = api(API + "trees", {"base_tree": tip_c["tree"]["sha"],
                                       "tree": [{"path": repo_path, "mode": "100644",
                                                 "type": "blob", "sha": blob["sha"]}]})
            new_c = api(API + "commits", {"message": msg, "tree": tree["sha"],
                                          "parents": [tip]})
            api(API + "refs/heads/main", {"sha": new_c["sha"], "force": False})
            log("API 单文件推送成功: %s commit=%s" % (repo_path, new_c["sha"][:10]), "OK")
            return {"success": True, "message": ok_msg or ("已推送(API commit %s)" % new_c["sha"][:10])}
        except Exception as e:
            last_err = str(e)
            if attempt < _retries:
                log("API 推送第 %d 次失败（%s），重取 tip 重试..." % (attempt + 1, last_err[:120]), "WARN")
    return {"success": False, "message": "API 推送失败(重试耗尽): " + last_err[-200:]}


# ── P0-2: STOCK_MOMENTUM_STATE.js 新鲜度 ────────────────

def check_momentum_state():
    if not MOMENTUM_FILE.exists():
        return False, None, 999, "FILE_MISSING"
    try:
        src = open(MOMENTUM_FILE, encoding="utf-8").read()
        # 兼容单/双引号：优先 meta.generated（文件生成时间），
        # 其次取 days 中最大 date（历史窗口最新日），两者取最新。
        candidates = []
        mg = re.search(r"['\"]generated['\"]\s*:\s*['\"](\d{4}-\d{2}-\d{2})", src)
        if mg:
            candidates.append(mg.group(1))
        md = re.findall(r"['\"]date['\"]\s*:\s*['\"](\d{4}-\d{2}-\d{2})['\"]", src)
        if md:
            candidates.append(max(md))
        if not candidates:
            return False, None, 999, "无法解析日期"
        last_day = max(candidates)
        last_dt = datetime.strptime(last_day, "%Y-%m-%d").replace(tzinfo=CST)
        age_days = (now_cst().date() - last_dt.date()).days
        is_fresh = age_days <= MOMENTUM_MAX_STALE_DAYS
        return is_fresh, last_day, age_days, "last_day=" + last_day + ", age=" + str(age_days) + "d"
    except Exception as e:
        return False, None, 999, "解析错误: " + str(e)


# ── P0-3: MOMENTUM_FILTER.js（动量共识筛选卡源）新鲜度 ──
# 2026-08-19 一劳永逸修复：该卡原被主人投诉「好几天没动静」。根因并非盘中刷新问题，而是：
#   ① 候选清单完全由 OCR 标签(超跌反弹/consec_before/stage)驱动，属【日频信号】，intraday 重算内容不变；
#   ② momentum_common_filter.py 此前不在任何自动链，OCR 输入更新后卡永不重算。
# 现修复：cloud_dispatcher.py 检测「新 OCR 输入」派发 v8_algo_intraday_lite.yml 即时重算 +
#   algorithms/emit_momentum_filter.py 随盘后算法链每晚 18:30 兜底重算（两路互补）。
# 本检查负责「跟踪确认」：缺失/解析失败=真异常(FAIL)；OCR 源比 filter 新=有新 PDF 待重算(WARN 留痕，
#   dispatcher 应已派发)；其余=OK（日频信号，陈旧本身非异常）。本机不直接 push（云端为修复方）。
def check_momentum_filter():
    if not MOMENTUM_FILTER_FILE.exists():
        return "fail", None, 99999, "FILE_MISSING"
    try:
        fsrc = open(MOMENTUM_FILTER_FILE, encoding="utf-8").read()
        mg = re.search(r'["\']generated["\']\s*:\s*["\'](\d{4}-\d{2}-\d{2})', fsrc)
        fg = mg.group(1) if mg else None
        if not fg:
            return "fail", None, 99999, "无法解析 generated"
        # OCR 源(STOCK_MOMENTUM_STATE_V2)最大 date 比 filter 生成日期新 → 有新 PDF 输入尚未重算
        s = MOMENTUM_FILTER_FILE.parent / "STOCK_MOMENTUM_STATE_V2.js"
        if s.exists():
            ssrc = open(s, encoding="utf-8").read()
            dates = re.findall(r'["\']date["\']\s*:\s*["\'](\d{4}-\d{2}-\d{2})', ssrc)
            sd = max(dates) if dates else None
            if sd and sd > fg:
                return "warn", fg, 0, "有新 OCR 输入(源%s>filter%s)待重算(dispatcher应已派发v8_algo_intraday_lite)"
        return "ok", fg, 0, "generated=%s (OCR驱动日频信号, 新PDF输入后自动重算)" % fg
    except Exception as e:
        return "fail", None, 99999, "解析错误: " + str(e)


# ── P1-1: zsxq_token 检查 ───────────────────────────────

def _token_valid(path):
    """校验单份 token 文件：返回 (True/False/None, detail)。None = 文件不存在。"""
    try:
        if not path.exists():
            return None, "TOKEN_FILE_MISSING"
        d = json.load(open(path, encoding="utf-8"))
        token = d.get("token", "")
        if not token or len(token) < 10:
            return False, "TOKEN_INVALID_FORMAT"
        return True, "OK (len=" + str(len(token)) + ")"
    except Exception as e:
        return False, "TOKEN_PARSE_ERROR: " + str(e)


def _read_alert_state():
    try:
        return json.load(open(ALERT_STATE_FILE, encoding="utf-8"))
    except Exception:
        return {}


def _write_alert_state(state):
    try:
        ALERT_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(ALERT_STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False)
    except Exception as e:
        log("告警状态写入失败(不影响主流程): " + str(e), "WARN")


def _alert_guanlan_down(heal_msg, check_det):
    """🔴 2026-10-14 新增（主人授权）：P0-1 实测口径失败且**无法自愈** → 邮件告警。
    这是外资研投断供的唯一邮件出口（云端无 SMTP，extractor 只出 exit 码）。
    状态翻转即发；同状态 6h 冷却去重（复用 _alert_token_lost 同款模式）。
    告警失败绝不阻断主流程。"""
    try:
        state = _read_alert_state()
        last_state = state.get("guanlan_state")
        last_alert = state.get("guanlan_last_alert", "")
        now = now_cst()
        cooled = False
        if last_state == "bad" and last_alert:
            try:
                last_dt = datetime.fromisoformat(last_alert)
                cooled = (now - last_dt) < timedelta(hours=TOKEN_ALERT_COOLDOWN_HOURS)
            except Exception:
                cooled = False
        state["guanlan_state"] = "bad"
        state["guanlan_last_seen_bad"] = now.isoformat()
        _write_alert_state(state)
        if cooled:
            log("P0-1 断供告警处于 6h 冷却内(上轮已发)，本轮不重复发信", "WARN")
            return
        from v8_send_alert import send_alert
        subject = "[v8自愈] 外资研投断供且无法自愈 —— token/抓取链需人工介入"
        body = (
            "自愈监控（self_heal_monitor.py，每 10 分钟一轮）检测到：\n\n"
            "  P0-1  外资研投源缺失或陈旧（实测口径: last_seen 距今 >4 天）\n"
            "    检查详情: " + str(check_det) + "\n"
            "    自愈结果: " + str(heal_msg) + "\n\n"
            "影响面：\n"
            "  · 候选池外资研投腿停更（last-good 旧料保留，不再被空数据洗掉）；\n"
            "  · maharo 出稿素材冻结；\n"
            "  · 云端 Secret ZSXQ_TOKEN 与本地 data/zsxq_token.json 需逐一排查换新。\n\n"
            "恢复步骤：\n"
            "  1. 浏览器登录 wx.zsxq.com 取新 zsxq_access_token；\n"
            "  2. 更新本地 data/zsxq_token.json + 云端 Secret ZSXQ_TOKEN（两处都要）；\n"
            "  3. 手动跑一次 guanlan_extractor.py 验证 exit=0。\n"
        )
        send_alert(subject, body, level="infra")
    except Exception as e:
        log("P0-1 告警邮件异常(不阻断): " + str(e), "WARN")


def _mark_guanlan_state_ok():
    """P0-1 恢复正常 → 状态翻回 ok（下次断供状态翻转即立即发信，不吃冷却）。"""
    try:
        state = _read_alert_state()
        if state.get("guanlan_state") not in (None, "ok"):
            log("P0-1 状态翻转: bad → ok（断供恢复）", "HEAL")
        state["guanlan_state"] = "ok"
        state["guanlan_last_ok"] = now_cst().isoformat()
        _write_alert_state(state)
    except Exception:
        pass


def _alert_token_lost(det_repo, det_backup):
    """真异常（两处皆无 token）→ 邮件告警。状态翻转即发；同状态 6h 内冷却去重。
    告警失败绝不阻断主流程（自愈脚本不能因为发不出邮件而崩）。"""
    state = _read_alert_state()
    last_state = state.get("zsxq_state")
    last_alert = state.get("zsxq_last_alert", "")
    now = now_cst()

    cooled = False
    if last_state == "bad" and last_alert:
        try:
            last_dt = datetime.fromisoformat(last_alert)
            cooled = (now - last_dt) < timedelta(hours=TOKEN_ALERT_COOLDOWN_HOURS)
        except Exception:
            cooled = False

    state["zsxq_state"] = "bad"
    state["zsxq_last_seen_bad"] = now.isoformat()

    if cooled:
        log("P1-1 真异常但处于 6h 告警冷却内(上轮已发)，本轮不重复发信", "WARN")
        _write_alert_state(state)
        return

    subject = "[v8自愈] zsxq_token 本地丢失 —— 观澜台本地抓取停摆，需补 token"
    body = (
        "自愈监控（self_heal_monitor.py，每 10 分钟一轮）检测到：\n\n"
        "  P1-1  zsxq_token 两处皆不可用 → 真异常（非例行计数）\n"
        "    仓库内 : " + str(ZSXQ_TOKEN_FILE) + "  → " + str(det_repo) + "\n"
        "    外置副本: " + str(ZSXQ_TOKEN_BACKUP) + "  → " + str(det_backup) + "\n\n"
        "影响面：\n"
        "  · 生产零影响 —— 云端 GitHub Secret ZSXQ_TOKEN 仍在兜底，主站外资研投数据正常；\n"
        "  · 本机侧 —— 观澜台(guanlan_extractor)本地抓取将失败，P0-1 自愈能力降级。\n\n"
        "恢复步骤（1 分钟）：\n"
        "  1. 浏览器登录 wx.zsxq.com；\n"
        "  2. F12 → Application → Cookies → https://wx.zsxq.com；\n"
        "  3. 复制 zsxq_access_token（UUID_哈希，约 53 字符；不是 xq_a_token）；\n"
        "  4. 交给小九写入 data/zsxq_token.json（会自动同步一份外置副本）。\n\n"
        "触发时间: " + now.strftime("%Y-%m-%d %H:%M:%S") + " (CST)\n"
        "来源: self_heal_monitor.py P1-1"
    )
    try:
        sys.path.insert(0, str(ROOT))
        from v8_send_alert import send_alert
        send_alert(subject, body, level="infra")
        state["zsxq_last_alert"] = now.isoformat()
        log("P1-1 真异常已发邮件告警(level=infra)", "ALERT")
    except Exception as e:
        log("P1-1 邮件告警发送失败: " + str(e), "WARN")
    _write_alert_state(state)


def check_zsxq_token():
    """返回 (ok, detail)。ok=True 时保证仓库内文件可用（必要时已自动回填）。"""
    ok, det = _token_valid(ZSXQ_TOKEN_FILE)
    if ok:
        # 仓库在、外置副本缺 → 静默补一份（双写保护，下次被清理即可自愈）
        if not ZSXQ_TOKEN_BACKUP.exists():
            try:
                ZSXQ_TOKEN_BACKUP.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ZSXQ_TOKEN_FILE, ZSXQ_TOKEN_BACKUP)
                log("P1-1 已补写外置副本: " + str(ZSXQ_TOKEN_BACKUP), "OK")
            except Exception as e:
                log("P1-1 外置副本补写失败(不影响本轮): " + str(e), "WARN")
        # 恢复干净态：状态翻转记录复位（下次再坏 = 立即告警）
        st = _read_alert_state()
        if st.get("zsxq_state") == "bad":
            st["zsxq_state"] = "ok"
            st["zsxq_last_recovered"] = now_cst().isoformat()
            _write_alert_state(st)
        return True, det + " [仓库]"

    bok, bdet = _token_valid(ZSXQ_TOKEN_BACKUP)
    if bok:
        if CHECK_ONLY:
            # 仅检查模式：不写盘、不发信，只如实报告（保持 --check-only 的只读语义）
            return True, bdet + " [外置副本可用(仅检查,未回填)]"
        try:
            ZSXQ_TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ZSXQ_TOKEN_BACKUP, ZSXQ_TOKEN_FILE)
            st = _read_alert_state()
            st["zsxq_state"] = "ok"
            st["zsxq_last_recovered"] = now_cst().isoformat()
            _write_alert_state(st)
            log("P1-1 仓库 token 缺失，已从外置副本自动回填（真自愈）", "HEAL")
            return True, bdet + " [已从外置副本回填]"
        except Exception as e:
            _alert_token_lost(det, "回填失败: " + str(e))
            return False, "仓库缺失且回填失败: " + str(e)

    if CHECK_ONLY:
        return False, det + " / 外置副本: " + bdet
    _alert_token_lost(det, bdet)
    return False, det + " / 外置副本: " + bdet


# ── P0-4: INVEST_AVOID.js 新鲜度（投资避雷针 consolidate 产物）────────────
# 2026-10-29 一劳永逸（九宝令）：此前仅靠盘前链 07:50 单点触发，漏跑即红且无人修。
#   现接入自愈：stale → 重跑 v8/gen_invest_avoid.py → 只推 data/INVEST_AVOID.js。
#   红线口径 100% 复用 v8_health_check.check_all_data_files 对全量数据页 all_* 文件的计算，
#   不重写、不另立标准（主人铁律：全站口径必须统一，禁止某模块特立独行）。
INVEST_AVOID_FILE = DATA_DIR / "INVEST_AVOID.js"


def _invest_avoid_cap_min(n=None):
    """复用 v8_health_check 对全量数据页 all_* 文件的同一红线（交易日 24h / 非交易日 T+1 18:30）。"""
    n = n or now_cst()
    if not _HC_AVAILABLE:
        # 兜底：import 失败时才用近似（交易日 24h / 非交易日 48h），正常路径绝不走这里
        return 24 * 60 if _is_trading_day(n.date()) else 48 * 60
    cap = _hc_hard_cap(page="全量数据", n=n)
    hh, mm = _hc_reg_mark.get("全量数据", (20, 30))
    if _hc_next_mark(n, hh, mm).date() == n.date():
        cap = max(cap, _hc_cycle_cap("全量数据", n=n))
    return cap


def _invest_avoid_remote_update_time():
    """云复核（2026-11-05 根因修复）：工作树不是权威源，本机 data/*.js 副本可能落后远端 main
    （实测：远端 15:15 已由 CI 推新版，本机副本仍停在昨日 ⇒ 本地误判陈旧 → 无效自愈循环：
    重产落盘被静默回退 → commit 无变更失败）。故本地判 stale 时先取远端 main 的 update_time；
    API 失败/无 token 返回 None（退回本地判定，行为与旧版一致）。token 只读入内存，禁打印/禁落盘。"""
    try:
        import base64 as _b64
        import urllib.request as _ur
        tok = ""
        for _name in ("v8_gh_pat", "v8_gh_token.txt"):
            _p = Path.home() / ".workbuddy" / _name
            if _p.exists():
                tok = _p.read_text(encoding="utf-8", errors="ignore").strip()
                if tok:
                    break
        if not tok:
            return None
        _req = _ur.Request(
            "https://api.github.com/repos/ah-quant999/quant-scanner-v8/contents/data/INVEST_AVOID.js?ref=main",
            headers={"Authorization": "token " + tok, "User-Agent": "self_heal_monitor",
                     "Accept": "application/vnd.github+json"})
        with _ur.urlopen(_req, timeout=20) as _r:
            _d = json.loads(_r.read().decode("utf-8"))
        _c = _b64.b64decode(_d.get("content", "")).decode("utf-8", errors="replace")
        _i, _j = _c.index("{"), _c.rindex("}") + 1
        return json.loads(_c[_i:_j]).get("update_time")
    except Exception:
        return None


def check_invest_avoid():
    if not INVEST_AVOID_FILE.exists():
        return False, None, 99999, "FILE_MISSING"
    try:
        src = open(INVEST_AVOID_FILE, encoding="utf-8").read()
        i, j = src.index("{"), src.rindex("}")
        d = json.loads(src[i:j + 1])
        ts = d.get("update_time") or d.get("data_date") or "--"
        dt = (_hc_parse_time(ts) if (_HC_AVAILABLE and isinstance(ts, str) and ts != "--") else None)
        if dt is None:
            return False, None, 99999, "无法解析时间戳(update_time/data_date)"
        age_min = (now_cst() - dt).total_seconds() / 60
        cap = _invest_avoid_cap_min(n=now_cst())
        stale = age_min > cap
        if stale:
            # 云复核：远端 main 已新鲜 ⇒ 本地副本陈旧属同步滞后，判 OK 且不触发自愈（防无效循环）
            rts = _invest_avoid_remote_update_time()
            if rts:
                rdt = (_hc_parse_time(rts) if (_HC_AVAILABLE and isinstance(rts, str)) else None)
                if rdt is not None:
                    rage = (now_cst() - rdt).total_seconds() / 60
                    if rage <= cap:
                        return True, rts, rage, (f"本地副本陈旧(update_time={ts})但云复核远端main已新鲜"
                                                 f"(update_time={rts}, age={rage:.0f}min<=cap{cap:.0f}min)，不触发自愈")
        return (not stale), ts, age_min, f"update_time={ts}, age={age_min:.0f}min, cap={cap:.0f}min"
    except Exception as e:
        return False, None, 99999, "解析错误: " + str(e)


def _git_push_file(fpath, msg):
    """通用：只提交并推送单个文件到 main（autostash 保护其它 WIP；与候选池自愈同款稳健路径）。"""
    try:
        check_r = subprocess.run(["git", "status", "--porcelain"],
                                 capture_output=True, text=True, cwd=str(ROOT), timeout=15)
        if "UU" in check_r.stdout or "AA" in check_r.stdout or "DU" in check_r.stdout:
            log("检测到未解决冲突，先 abort rebase...", "WARN")
            subprocess.run(["git", "rebase", "--abort"], capture_output=True, timeout=15, cwd=str(ROOT))
        pull_r = subprocess.run(["git", "pull", "--rebase", "--autostash", "origin", "main"],
                                capture_output=True, text=True, cwd=str(ROOT), timeout=60)
        status_r = subprocess.run(["git", "status", "--porcelain"],
                                  capture_output=True, text=True, cwd=str(ROOT), timeout=15)
        if "UU" in status_r.stdout or "AA" in status_r.stdout:
            log("rebase 后出现冲突，自动解决（取远端版本后重算当前文件）...", "WARN")
            for line in status_r.stdout.strip().splitlines():
                fpath_s = line[3:] if len(line) > 3 else ""
                if line.startswith("UU") and fpath_s and fpath_s not in str(fpath):
                    subprocess.run(["git", "checkout", "--theirs", fpath_s],
                                   capture_output=True, timeout=10, cwd=str(ROOT))
                    subprocess.run(["git", "add", fpath_s],
                                   capture_output=True, timeout=10, cwd=str(ROOT))
            subprocess.run([PYTHON, str(ROOT / "v8" / "gen_invest_avoid.py")],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=300)
            subprocess.run(["git", "add", str(fpath)],
                           capture_output=True, timeout=10, cwd=str(ROOT))
        r = subprocess.run(["git", "add", str(fpath)],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=30)
        r = subprocess.run(["git", "commit", "-m", msg, "--", str(fpath)],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=30)
        if r.returncode != 0 and "nothing to commit" not in (r.stdout + r.stderr):
            return False, "commit 失败: " + r.stderr[-200:]
        r = subprocess.run(["git", "push", "origin", "main"],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=60)
        if r.returncode != 0:
            subprocess.run(["git", "pull", "--rebase", "--autostash", "origin", "main"],
                          capture_output=True, text=True, cwd=str(ROOT), timeout=60)
            r2 = subprocess.run(["git", "push", "origin", "main"],
                               capture_output=True, text=True, cwd=str(ROOT), timeout=60)
            if r2.returncode != 0:
                return False, "push 失败(含重试): " + r2.stderr[-200:]
        return True, "已推送: " + str(fpath.name)
    except subprocess.TimeoutExpired as e:
        return False, "git 操作超时: " + str(e)
    except Exception as e:
        return False, "git 异常: " + str(e)


def heal_invest_avoid(dry_run=False):
    log("重算 INVEST_AVOID.js（跑 v8/gen_invest_avoid.py）...", "RUN")
    r = subprocess.run(
        [PYTHON, str(ROOT / "v8" / "gen_invest_avoid.py")],
        capture_output=True, text=True, cwd=str(ROOT), timeout=300
    )
    if r.returncode != 0:
        return False, "gen_invest_avoid.py 失败: " + (r.stdout or r.stderr or "")[-300:]
    log("gen_invest_avoid.py 成功: " + (r.stdout or "")[-120:], "OK")
    if dry_run:
        return True, "[DRY_RUN] 将推送 data/INVEST_AVOID.js"
    return _git_push_file(INVEST_AVOID_FILE,
                          "fix(invest-avoid): 自愈重算 data/INVEST_AVOID.js [self_heal_monitor]")


# ── 主流程 ──────────────────────────────────────────────

def run_check_only():
    global CHECK_ONLY
    CHECK_ONLY = True
    results = {}
    has, sd, total, det = check_candidate_guanlan()
    results["candidate_guanlan"] = {"ok": has, "detail": det, "source_dist": sd, "total": total}
    icon = "OK" if has else "FAIL"
    log("[" + icon + "] candidate.json 外资研投: " + det)

    fresh, last_day, age, det2 = check_momentum_state()
    results["momentum_state"] = {"ok": fresh, "detail": det2, "last_day": last_day, "age_days": age}
    if not fresh:
        if MOMENTUM_MANUAL_DEPENDENCY and det2.startswith(_MOMENTUM_KNOWN_QUIET_PREFIXES):
            log("[WARN] STOCK_MOMENTUM_STATE.js 陈旧(已知遗留/需PDF OCR, 免告警): " + det2, "WARN")
        else:
            log("[FAIL] STOCK_MOMENTUM_STATE.js: " + det2)
    else:
        log("[OK] STOCK_MOMENTUM_STATE.js: " + det2)

    tok_ok, tok_det = check_zsxq_token()
    results["zsxq_token"] = {"ok": tok_ok, "detail": tok_det}
    icon = "OK" if tok_ok else "FAIL"
    log("[" + icon + "] zsxq_token: " + tok_det)

    # P0-4: INVEST_AVOID.js 新鲜度（全量数据页，复用健康检查红线口径）
    ia_ok, ia_ts, ia_age, ia_det = check_invest_avoid()
    results["invest_avoid"] = {"ok": ia_ok, "detail": ia_det, "update_time": ia_ts, "age_min": ia_age}
    log("[" + ("OK" if ia_ok else "FAIL") + "] INVEST_AVOID.js: " + ia_det)

    # P0-3: 动量共识筛选卡源新鲜度（盘中窗口陈旧→WARN 留痕；缺失/解析失败→FAIL）
    mf_status, mf_gen, mf_age, mf_det = check_momentum_filter()
    results["momentum_filter"] = {"ok": mf_status != "fail", "status": mf_status,
                                   "detail": mf_det, "generated": mf_gen, "age_min": mf_age}
    if mf_status == "fail":
        log("[FAIL] MOMENTUM_FILTER.js: " + mf_det, "FAIL")
    elif mf_status == "warn":
        log("[WARN] MOMENTUM_FILTER.js: " + mf_det, "WARN")
    else:
        log("[OK] MOMENTUM_FILTER.js: " + mf_det, "OK")

    # momentum 陈旧属已知人工依赖、动量共识盘中陈旧属 WARN 留痕，均不计入整体 FAIL 判定
    all_ok = all(v["ok"] for k, v in results.items()
                 if k not in ("momentum_state", "momentum_filter"))
    if all_ok:
        log("=== 全部正常（含已知遗留 WARN）===", "PASS")
        return 0
    issues = [k for k, v in results.items() if not v["ok"] and k != "momentum_state"]
    log("=== 发现问题: " + ", ".join(issues) + " ===", "FAIL")
    return 2


def run_heal(json_output=False):
    actions_taken = []
    heal_results = {}
    exit_code = 0
    if json_output:
        log.to_stderr = True  # stdout 仅输出 JSON（供自动化机器解析），日志走 stderr

    # P0-1
    has, sd, total, det = check_candidate_guanlan()
    if not has:
        log("[FAIL] P0-1: candidate.json 外资研投源缺失或陈旧! " + det, "FAIL")
        success, msg = heal_candidate_guanlan()
        heal_results["candidate_guanlan"] = {"ok": success, "message": msg}
        if success:
            log("[HEAL] P0-1 已自愈: " + msg, "HEAL")
            actions_taken.append("并入外资研投: " + msg)
            _mark_guanlan_state_ok()
        else:
            log("[FAIL] P0-1 无法自愈: " + msg, "FAIL")
            _alert_guanlan_down(msg, det)
            exit_code = 2
    else:
        guanlan_count = sd.get("外资研投", 0)
        log("[OK] P0-1: candidate.json 含外资研投(" + str(guanlan_count) + "只) " + det, "OK")
        heal_results["candidate_guanlan"] = {"ok": True, "message": det}
        _mark_guanlan_state_ok()

    # P0-2: STOCK_MOMENTUM_STATE 新鲜度（源=PDF OCR 人工流程；陈旧只 WARN 免邮件，与 v8_health_check.py 对齐）
    fresh, last_day, age, det2 = check_momentum_state()
    if not fresh:
        # 🔴 2026-10-14 一劳永逸：陈旧=OCR 人工依赖预期态，只 WARN 留痕，不升级 FAIL、不阻断、不发邮件。
        log("[WARN] P0-2: STOCK_MOMENTUM_STATE.js 陈旧(需主人 PDF→OCR 刷新, 免邮件): " + det2, "WARN")
        heal_results["momentum_state"] = {"ok": True, "known_manual_dependency": True, "message": det2}
    else:
        log("[OK] P0-2: STOCK_MOMENTUM_STATE.js 新鲜 (" + det2 + ")", "OK")
        heal_results["momentum_state"] = {"ok": True, "message": det2}

    # P0-3: 动量共识筛选卡源新鲜度（云端盘中刷新为修复方，本机仅检测+留痕，不直接 push）
    mf_status, mf_gen, mf_age, mf_det = check_momentum_filter()
    if mf_status == "fail":
        log("[FAIL] P0-3: MOMENTUM_FILTER.js 真异常! " + mf_det, "FAIL")
        heal_results["momentum_filter"] = {"ok": False, "message": mf_det}
        actions_taken.append("MOMENTUM_FILTER 异常: " + mf_det)
        exit_code = max(exit_code, 2)
    elif mf_status == "warn":
        log("[WARN] P0-3: MOMENTUM_FILTER.js 有新 OCR 待重算(留痕): " + mf_det, "WARN")
        heal_results["momentum_filter"] = {"ok": True, "known_cloud_dependency": True, "message": mf_det}
        actions_taken.append("MOMENTUM_FILTER 新OCR待重算: " + mf_det)
    else:
        log("[OK] P0-3: MOMENTUM_FILTER.js 新鲜 (" + mf_det + ")", "OK")
        heal_results["momentum_filter"] = {"ok": True, "message": mf_det}

    # P1-1
    tok_ok, tok_det = check_zsxq_token()
    if not tok_ok:
        log("[WARN] P1-1: zsxq_token 异常! " + tok_det, "WARN")
        heal_results["zsxq_token"] = {"ok": False, "message": tok_det}
        actions_taken.append("zsxq_token: " + tok_det)
        exit_code = max(exit_code, 2)
    else:
        log("[OK] P1-1: zsxq_token 正常 (" + tok_det + ")", "OK")
        heal_results["zsxq_token"] = {"ok": True, "message": tok_det}

    # P0-4: INVEST_AVOID.js 新鲜度（盘前链漏跑兜底；stale → 重算 gen_invest_avoid.py → 只推该文件）
    ia_ok, ia_ts, ia_age, ia_det = check_invest_avoid()
    if not ia_ok:
        log("[FAIL] P0-4: INVEST_AVOID.js 陈旧(盘前链漏跑)! " + ia_det, "FAIL")
        success, msg = heal_invest_avoid()
        heal_results["invest_avoid"] = {"ok": success, "message": msg}
        if success:
            log("[HEAL] P0-4 已自愈: " + msg, "HEAL")
            actions_taken.append("INVEST_AVOID 重算: " + msg)
        else:
            log("[FAIL] P0-4 无法自愈: " + msg, "FAIL")
            exit_code = max(exit_code, 2)
    else:
        log("[OK] P0-4: INVEST_AVOID.js 新鲜 (" + ia_det + ")", "OK")
        heal_results["invest_avoid"] = {"ok": True, "message": ia_det}

    if json_output:
        print(json.dumps({
            "timestamp": now_cst().isoformat(),
            "exit_code": exit_code,
            "actions_taken": actions_taken,
            "checks": heal_results,
        }, ensure_ascii=False, indent=2))
    elif actions_taken:
        log("=== 自愈完成: " + str(len(actions_taken)) + "项动作 ===", "SUMMARY")
        for a in actions_taken:
            log("  -> " + a, "ACTION")
    else:
        log("=== 全部正常，无需动作 ===", "PASS")

    return exit_code


def main():
    parser = argparse.ArgumentParser(description="v8 自愈监控闭环")
    parser.add_argument("--check-only", action="store_true", help="仅检查不修复")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = parser.parse_args()
    if args.check_only:
        rc = run_check_only()
    else:
        rc = run_heal(json_output=args.json)
    sys.exit(rc)


if __name__ == "__main__":
    main()
