# -*- coding: utf-8 -*-
"""盘中本机 tick（小九机 · 零 Actions 依赖 · 一劳永逸）

为什么存在（2026-11-26 实测诊断）：
  GitHub Actions 侧盘中链路的三个硬伤，靠打补丁修不掉：
  ① schedule 在 746 run/日 的高压下基本不投递（11-26：86 条 cron → 仅 14 次 schedule run）；
  ② 每档 job 实测 26-73 分钟（push 步单个就 21.7 分钟，api_push_raw 逐文件下载远端 blob
     比对 + 逐文件 PUT，一个文件一个 commit），而档间隔 20 分钟 ⇒ 结构性重叠 ⇒
     并发组互杀（11-26：lemoncat 50 run 中 33 个 cancelled）⇒ 断更；
  ③ 接力式调度（20 分钟一实例，退出前 dispatch 下一班）是单点：11-26 11:53 实例到期后
     下一班没派出去，全链真空到 13:32（100 分钟），只能靠人工救。

本脚本在同机（LEMONCAT=CN 数据机，交易日 7:45-17:45 在线）直接执行：
  抓取（并发 6）→ 一次原子提交（Git Trees API，全站 1 个 commit）→ 推送 main。
实测一档 2-4 分钟（云端 26-73 分钟），10 分钟节拍不再重叠，且不经过任何并发组。

用法：
  python intraday_tick_local.py --once            # 正常 tick（窗口外静默退出）
  python intraday_tick_local.py --once --force    # 忽略交易时段窗口（补数据/验证）
  python intraday_tick_local.py --once --dry-run  # 只抓取与比对，不写远端
"""
import os, re, sys, json, time, hashlib, base64, ssl, subprocess, argparse, datetime
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

# 🔴 2026-12-15 修复（指数快览 10:00 起冻住·静默沿用旧值）：宿主环境注入了
#   HTTP(S)_PROXY=127.0.0.1:xxxxx，requests 走该代理连东财 push2delay 被 RemoteDisconnected
#   ⇒ f_index_quotes 返回空 ⇒ 沿用上一版产物（update_time 停 10:00:52），tick 仍计成功。
#   旧代码 setdefault 无效（NO_PROXY 已被宿主设为 127.0.0.1,...）。现强制清代理 + NO_PROXY=*，
#   本机直连东财实测 200 / 0.4s。
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "*"
os.environ["no_proxy"] = "*"

REPO_DIR = r"E:/qs_workspaces/quant-scanner-v8"
REPO = "ah-quant999/quant-scanner-v8"
TOKEN_FILE = r"C:/Users/Administrator/.workbuddy/v8_gh_token.txt"
PYLIBS = r"E:/v8data/qs8-tmp/pylibs"

# 🔴 2026-12-01 血证「盘中构建每档都 rc=1」根因（本机中文 Windows）：
#   子进程 stdout 被重定向到**管道或文件**时，Python 不再认为是控制台，改用系统 locale 编码（GBK），
#   而 update_v8 / intraday_snapshot 的输出里有 emoji（🔍 ⏭️ ✅）⇒
#   UnicodeEncodeError: 'gbk' codec can't encode character '\U0001f50d' ⇒ 整个构建在第 1552 行就崩。
#   后果：09:29 / 09:43 两档实测 rc=1，只推了 raw_data 的 13 个文件，data/*.js 从未重建；
#        「今日操作指南」等一切读 data/*.js 的卡在本地 tick 里等于没更新。
#   修法：给所有子进程强制 UTF-8 输出（PYTHONUTF8 + PYTHONIOENCODING），与父进程解析口径一致。
CHILD_ENV = {**os.environ, "PYTHONPATH": PYLIBS,
             "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
LOG_DIR = r"E:/v8data/v8_live"
LOG = os.path.join(LOG_DIR, "tick.log")
STATE = os.path.join(LOG_DIR, "tick_state.json")
CST = datetime.timezone(datetime.timedelta(hours=8))

# 盘中要刷的模块（cloud_fetch_v8.py --only 的变量名，与 data/<VAR>.js 同名）
VARS = [
    "INDEX_QUOTES", "SECTOR_FUND_FLOW", "CAPITAL_FLOW_DATA",
    "ETF_PULSE", "ETF_INTRADAY_HEAT", "CONCEPT_RANKING",
    "LIMIT_UP_HEATMAP", "LIMIT_UP_BROKEN", "SEVERE_SWING",
    "MARKET_ALERTS", "OVERSEAS_MARKETS", "SH_SZ_HISTORY",
    "AVG_PRICE_DATA", "MARKET_FUND_FLOW_DATA", "CANDIDATE_QUOTES",
]
MARKER = "raw_data/local_tick.json"   # 心跳标记，供云端链判断「本机已接管」
# 2026-12-03 主人令（A 方案）：目标「盘中固定 15 分钟一档」。
#   单档实测 2-3 分钟（fetch 快时 27s，慢时 130s），故节流取 12 ⇒ 12+2~3 ≈ 14-15 分钟一档。
#   旧值 11 时实测周期漂到 17-23 分钟，且夹着 34-45 分钟空档，页面永远落后一档。
MIN_GAP_MIN = 12
FETCH_TIMEOUT = 260  # 单模块超时（秒）
MAX_WORKERS = 6
GEN_TIMEOUT = 150    # update_v8 生成上限（秒）；超时即推已完成部分，不许拖住节拍


# ---------------------------------------------------------------- 基础工具
def now():
    return datetime.datetime.now(CST)


def log(msg):
    line = f"[{now().strftime('%m-%d %H:%M:%S')}] {msg}"
    print(line, flush=True)
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        if os.path.exists(LOG) and os.path.getsize(LOG) > 2_000_000:
            os.replace(LOG, LOG + ".1")
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


# 2026-12-03 主人令（A 方案「盘中固定一档、午休停、开盘补档」）：窗口拆两段
AM_START, AM_END = "09:25", "11:30"   # 上午盘（09:25 起，含开盘前预热首档）
PM_START, PM_END = "13:00", "16:15"   # 下午盘（15:00 后 20min 一档定稿，跑到 16:15 覆盖港股 16:10 收盘）
CLOSE_SETTLE_GAP = 20                 # 收盘后（>15:00）放宽节流：A股收盘后数据源定稿慢；港股 16:10 才收，窗口延到 16:15
OPEN_CATCHUP_MIN = 6                  # 开盘锚点：开盘后 N 分钟内强制补一档


def in_window(dt):
    """交易日 09:25-11:30 / 13:00-16:15（CST）。周末直接跳过；法定节假日靠内容不变自动跳过推送。

    🔴 2026-12-15 主人令「港股16点10分才结束，15点后可以放宽到20分钟一次，所以要跑到16点15分」：
       原 PM_END=15:35 在港股收盘（16:10）前就停跑，港股/含港股的海外行情永远缺最后一档定稿。
       现延到 16:15：15:00 后按 CLOSE_SETTLE_GAP(20min) 跑 15:25 / 15:45 / 16:05 档，
       最后一档覆盖港股 16:10 收盘定稿。

    🔴 2026-12-10 主人令「其他大部分都在14点左右，搞什么！」补收盘定稿档：
       原窗口 13:00-15:05，15:05 一到整段停跑。但收盘价/成交额/资金流要 15:00 之后
       才逐源定稿，15:03 那档抓到的往往还是 14:5x 的中间值 ⇒ 收盘后打开页面，
       看到的时间戳仍停在 14 点档。现延到 16:15（含港股 16:10 收盘），收盘后按
       CLOSE_SETTLE_GAP(20min) 稀疏跑数档，把定稿值补上。

    🔴 2026-12-03 主人令「A 方案」改法：
       旧实现是一整段 09:25-15:05 —— **午休 11:30-13:00 照跑**。那 90 分钟行情冻结，
       每轮抓回来的是同一批数，但 gen_time 一路刷新 ⇒ 卡片看着「在更新」，实为假新鲜，
       还白烧 6-8 轮抓取配额。改为两段窗口，午休整段不跑。
    """
    if dt.weekday() >= 5:
        return False
    hm = dt.strftime("%H:%M")
    return (AM_START <= hm <= AM_END) or (PM_START <= hm <= PM_END)


def open_anchor_hit(dt, last_ok):
    """开盘锚点：处于开盘后 OPEN_CATCHUP_MIN 分钟内、且上一档早于开盘 ⇒ 忽略节流强补一档。

    2026-12-03 主人令配套：午休停跑后，13:00 复牌时线上还是 11:2x 的稿；旧逻辑要等满
    MIN_GAP_MIN 才动，今日实测 12:27→13:01 空了 34 分钟，开盘头 6 分钟是午间死数。
    语义与前端 index.html 的 _sessionOpenEpochMs（9:30 / 13:00 开盘立即硬刷）对齐：
    后端先出新档，前端那次开盘刷新才不落空。
    """
    if not last_ok:
        return True
    try:
        lo = datetime.datetime.strptime(last_ok, "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST)
    except Exception:
        return True
    for o in ("09:30", "13:00"):
        oh, om = int(o[:2]), int(o[3:])
        o_dt = dt.replace(hour=oh, minute=om, second=0, microsecond=0)
        if o_dt <= dt <= o_dt + datetime.timedelta(minutes=OPEN_CATCHUP_MIN):
            return lo < o_dt
    return False


def load_token():
    with open(TOKEN_FILE, encoding="utf-8") as f:
        t = f.read().strip()
    if len(t) < 20:
        raise RuntimeError("token 文件异常")
    return t


TOK = None
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def api(method, path, payload=None, tries=4, timeout=60):
    url = "https://api.github.com" + path
    body = json.dumps(payload).encode() if payload is not None else None
    last = None
    for i in range(tries):
        try:
            r = urllib.request.Request(url, method=method, data=body, headers={
                "Authorization": "Bearer " + TOK,
                "Accept": "application/vnd.github+json",
                "User-Agent": "v8-local-tick",
                "Content-Type": "application/json",
            })
            with urllib.request.urlopen(r, timeout=timeout, context=CTX) as resp:
                raw = resp.read()
                return resp.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code} {e.read()[:200]!r}"
            if e.code in (409, 422):      # 并发写冲突 → 重读 tip 后重试
                time.sleep(1.5 + i * 2)
                continue
            if e.code == 401:
                raise RuntimeError("token 失效：" + last)
            time.sleep(1.5 + i * 2)
        except Exception as e:
            last = repr(e)[:160]
            time.sleep(1.5 + i * 2)
    raise RuntimeError(f"{method} {path} 失败 {tries} 次：{last}")


def blob_sha(data: bytes):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def ut_of(data: bytes):
    m = re.findall(rb'"update_time"\s*:\s*"([^"]+)"', data[:200000])
    return m[0].decode() if m else ""


# ---------------------------------------------------------------- 抓取
def run_one(var):
    env = dict(CHILD_ENV)
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, "cloud_fetch_v8.py", "--only", var],
                           cwd=REPO_DIR, capture_output=True, text=True, env=env,
                           timeout=FETCH_TIMEOUT, encoding="utf-8", errors="ignore")
        out = (p.stdout or "") + (p.stderr or "")
        # 2026-12-15：把「返回空/沿用上一版」也算失败（原先静默计 ok ⇒ 停更 40 分钟无人知）
        bad = [l for l in out.splitlines() if "❌" in l or "Traceback" in l or "返回空" in l or "沿用" in l]
        return var, time.time() - t0, (bad[-1][:120] if bad else "ok")
    except subprocess.TimeoutExpired:
        return var, time.time() - t0, "TIMEOUT"
    except Exception as e:
        return var, time.time() - t0, repr(e)[:120]


def fetch_round():
    t0 = time.time()
    ok, fail = [], []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(run_one, v): v for v in VARS}
        for f in as_completed(futs):
            v, dt, msg = f.result()
            (ok if msg == "ok" else fail).append((v, round(dt), msg))
    log(f"抓取完成 {time.time()-t0:.0f}s  成功{len(ok)} 失败{len(fail)}"
        + (f"  失败项={[x[0] for x in fail]}" if fail else ""))
    # 板块资金日内快照（主力净额分时卡的直接来源）
    try:
        p = subprocess.run([sys.executable, "intraday_snapshot.py"], cwd=REPO_DIR,
                           capture_output=True, text=True, timeout=120, env=CHILD_ENV,
                           encoding="utf-8", errors="ignore")
        if p.returncode == 0:
            log("日内快照 ok")
        else:
            log(f"日内快照 rc={p.returncode} {(p.stderr or '')[:100]}")
    except Exception as e:
        log(f"日内快照异常 {repr(e)[:80]}")
    return time.time() - t0


# ---------------------------------------------------------------- 原子推送
def valid_js(fp):
    """半截文件绝不推上线：必须是完整 window.X = {...}; 且带 update_time"""
    try:
        with open(fp, "rb") as f:
            head = f.read(80)
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - 40))
            tail = f.read()
        if b"window." not in head:
            return False
        if not tail.rstrip().endswith(b"};"):
            return False
        with open(fp, "rb") as f:
            mid = f.read()
        return b'"update_time"' in mid
    except Exception:
        return False


def collect_candidates(since_ts, wide=False):
    """本轮抓取写过的文件。
    常规 tick：只推盘中核心卡（15 个模块 data/*.js + 日内快照 + 新鲜度）——
      实测全量 136 文件推送 4.5 分钟，会把 10 分钟节拍吃掉；核心卡 ~18 个文件 <60s。
    wide=True：本次补数据用，data/ 下所有本轮重写过的文件都推。
    """
    out = []
    if wide:
        for fn in os.listdir(os.path.join(REPO_DIR, "data")):
            if not fn.endswith(".js"):
                continue
            fp = os.path.join(REPO_DIR, "data", fn)
            try:
                if (os.path.getmtime(fp) >= since_ts and 200 < os.path.getsize(fp) <= 1_500_000
                        and valid_js(fp)):
                    out.append("data/" + fn)
            except OSError:
                pass
    else:
        for fn in [v + ".js" for v in VARS] + ["SECTOR_FUND_FLOW_INTRADAY.js", "FRESHNESS_STATUS.js"]:
            fp = os.path.join(REPO_DIR, "data", fn)
            try:
                if os.path.getmtime(fp) >= since_ts and valid_js(fp):
                    out.append("data/" + fn)
            except OSError:
                pass
    # raw_data：只推本次抓取模块对应的那批（避免 376MB 大块被扫进来）
    want = {v.lower() for v in VARS} | {"sector_fund_flow"}
    rawdir = os.path.join(REPO_DIR, "raw_data")
    if os.path.isdir(rawdir):
        for fn in os.listdir(rawdir):
            if not fn.endswith(".json") or fn[:-5] not in want:
                continue
            fp = os.path.join(rawdir, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            if st.st_mtime >= since_ts and st.st_size <= 1_500_000:
                out.append("raw_data/" + fn)
    return sorted(set(out))


def remote_blobs(base_tree):
    """取远端当前各文件 sha，用于「内容没变就不推」的比对。

    🔴 2026-12-10 一劳永逸（主人令「其他大部分都在14点左右，搞什么！」）：
    原实现用 `git/trees/{sha}?recursive=1` 拉**整棵仓库树**，响应 1.1–2.6MB。
    本机（家用宽带）经常读到一半就断 —— tick.log 里 14:25 / 14:42 两次
    `IncompleteRead(1102240 bytes read)` / `IncompleteRead(2673634 bytes read)`，
    api() 重试 4 次全失败 → RuntimeError → **整档数据一个文件都没推上去**，
    前端就停在上一档（14:00 那档）。14:31 还有一次 ref 更新网络超时(10060) 同样丢档。

    改法：分层取、**不带 recursive**。先取根树（只有几个条目），再逐个取一层子目录树
    （data/、raw_data/ 各几十个条目，响应几 KB）。候选文件只在 data/ 与 raw_data/ 一层，
    二级子目录（raw_data/history/）不展开——不在 remote 里的文件视为「有变化」照推，无害。
    """
    remote = {}
    try:
        st, root = api("GET", f"/repos/{REPO}/git/trees/{base_tree}")
    except Exception as e:
        log(f"取根树失败（按全量推送处理）：{repr(e)[:100]}")
        return remote
    subs = []
    for e in (root or {}).get("tree", []):
        if e.get("type") == "blob":
            remote[e["path"]] = e["sha"]
        elif e.get("type") == "tree":
            subs.append((e["path"], e["sha"]))
    for dpath, dsha in subs:
        if dpath not in ("data", "raw_data"):
            continue
        try:
            st, sub = api("GET", f"/repos/{REPO}/git/trees/{dsha}")
            for e in (sub or {}).get("tree", []):
                if e.get("type") == "blob":
                    remote[dpath + "/" + e["path"]] = e["sha"]
        except Exception as e:
            log(f"取 {dpath}/ 树失败（该目录按全量推送）：{repr(e)[:80]}")
    return remote


def push_atomic(paths, dry=False, note=""):
    """一次原子提交推 main。父提交被抢跑（422 not fast-forward）时重新取 tip 重建，
    已上传的 blob 由 GitHub 按 sha 去重，重试代价极小。"""
    ts = now().strftime("%H:%M")
    for attempt in range(4):
        st, ref = api("GET", f"/repos/{REPO}/git/refs/heads/main")
        tip = ref["object"]["sha"]
        st, commit = api("GET", f"/repos/{REPO}/git/commits/{tip}")
        base_tree = commit["tree"]["sha"]
        remote = remote_blobs(base_tree)

        changed = []
        for p in paths:
            fp = os.path.join(REPO_DIR, p.replace("/", os.sep))
            try:
                data = open(fp, "rb").read()
            except OSError:
                continue
            if len(data) < 80:
                continue
            sha = blob_sha(data)
            if remote.get(p) == sha:
                continue
            changed.append((p, data, sha))
        if not changed:
            log("无内容变化，跳过推送（重试轮/节假日自然空转）")
            return 0
        if dry:
            log(f"[dry-run] 待推 {len(changed)} 个文件：" + ", ".join(c[0] for c in changed[:8])
                + (" …" if len(changed) > 8 else ""))
            return len(changed)

        def put_blob(item):
            p, data, sha = item
            st, r = api("POST", f"/repos/{REPO}/git/blobs",
                        {"content": base64.b64encode(data).decode(), "encoding": "base64"})
            return p, r["sha"]

        entries = []
        with ThreadPoolExecutor(max_workers=8) as ex:
            for p, sha in ex.map(put_blob, changed):
                entries.append({"path": p, "mode": "100644", "type": "blob", "sha": sha})

        st, newtree = api("POST", f"/repos/{REPO}/git/trees", {"base_tree": base_tree, "tree": entries})
        msg = f"v8 盘中 tick {ts}：{len(entries)} 文件原子提交{note}"
        st, newc = api("POST", f"/repos/{REPO}/git/commits",
                       {"message": msg, "tree": newtree["sha"], "parents": [tip]})
        try:
            api("PATCH", f"/repos/{REPO}/git/refs/heads/main",
                {"sha": newc["sha"], "force": False}, tries=1)
        except RuntimeError as e:
            if "422" in str(e) and attempt < 3:
                log(f"main 被抢跑，{2*(attempt+1)}s 后基于新 tip 重建（attempt {attempt+1}/4）")
                time.sleep(2 * (attempt + 1))
                continue
            log(f"ref 更新失败：{e}")
            return 0
        log(f"✅ 已推 main {newc['sha'][:10]}  {len(entries)} 文件  {msg}")
        return len(entries)
    return 0


def write_marker(reason):
    """心跳：告诉云端调度器「本机已接管盘中」，避免双源互踢。
    注意：本文件必须与本轮数据在**同一个 commit** 落地——推送失败时线上标记保持陈旧，
    云端 20 分钟后自动接管。绝不能推送前单独写（那会让云端误以为本机正常）。"""
    fp = os.path.join(REPO_DIR, MARKER.replace("/", os.sep))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        json.dump({"host": "lemoncat", "update_time": now().strftime("%Y-%m-%d %H:%M:%S"),
                   "reason": reason}, f, ensure_ascii=False)


LOCK = os.path.join(LOG_DIR, "tick.lock")


def single_instance():
    """防多实例并发（schtasks/守护/人工同时拉起）"""
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        if os.path.exists(LOCK):
            age = time.time() - os.path.getmtime(LOCK)
            if age < 900:
                return False
        open(LOCK, "w").write(str(os.getpid()))
        return True
    except Exception:
        return True


def read_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def write_state(d):
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(d, f)


# 🔴 2026-12-15 小九 · 盘中 tick 裁决输入防陈旧（血证：09:27/09:32 tick 用本机 12-10 旧工作区的
#   TOP10_DAILY(12-09 degraded) + 12-10 alpha 重算 V8_VERDICT，把 09:18 云端正确裁决卡覆盖成
#   「榜单陈旧12-09、validity=degraded、乘子前最高分4.5」，与线上 TOP10_DAILY(12-14/ok/13.3) 打架）。
#   根因：本机工作区停在 12-10，兜底云 build 在交易时段被 gate 跳过 ⇒ tick 的 gen_verdict 独占写入，
#   却读的是本机旧 data/*.js。修法：gen_verdict 前先把「裁决输入 + gen_verdict.py」按 origin/main
#   最新已上线版本同步到本机（gen_verdict 本就只读已上线产物）；任一失败只记日志不阻断 tick。
VERDICT_INPUT_PATHS = [
    "algorithms/gen_verdict.py",
    "data/MARKET_TACTIC.js", "data/MARKET_VERDICT.js", "data/SENTIMENT_CYCLE.js",
    "data/INDEX_QUOTES.js", "data/SECTOR_FUND_FLOW.js", "data/SECTOR_FUND_FLOW_TREND.js",
    "data/CRISIS_DATA.js", "data/RISK_GUARD.js", "data/TOP10_DAILY.js",
    "data/SECTOR_LEADERS.js", "data/CONCEPT_ETF_MAP.js", "data/LIMIT_UP_HEATMAP.js",
    "raw_data/stock_forward_alpha.json",
]


def sync_verdict_inputs():
    """把裁决输入从 origin/main 同步到本机（仅内容不同才写，返回写入文件数）。"""
    import base64
    n = 0
    for p in VERDICT_INPUT_PATHS:
        st, d = api("GET", f"/repos/{REPO}/contents/{p}?ref=main")
        if st != 200 or not isinstance(d, dict) or d.get("encoding") != "base64":
            continue
        raw = base64.b64decode(d.get("content") or "")
        if not raw:
            continue
        fp = os.path.join(REPO_DIR, p.replace("/", os.sep))
        try:
            with open(fp, "rb") as f:
                if f.read() == raw:
                    continue
        except OSError:
            pass
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "wb") as f:
            f.write(raw)
        n += 1
    return n


# ---------------------------------------------------------------- main
def run_tick(a, dt0=None):
    """一个完整 tick：抓取 → 生成 → 原子推送。返回实际耗时秒数。"""
    global TOK
    dt = dt0 or now()
    if not a.force and not in_window(dt):
        return -1
    st = read_state()
    last_ok = st.get("last_ok", "")
    if not a.force and last_ok:
        try:
            gap = (dt - datetime.datetime.strptime(last_ok, "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST)).total_seconds() / 60
            gap_need = CLOSE_SETTLE_GAP if dt.strftime("%H:%M") > "15:00" else MIN_GAP_MIN
            if gap < gap_need and not open_anchor_hit(dt, last_ok):
                return -1
        except Exception:
            pass
    if not single_instance():
        log("已有实例在跑，跳过本轮")
        return -1

    TOK = load_token()
    t_start = time.time() - 5 - a.since_min * 60   # 允许 5s 时钟抖动
    log(f"tick start{' [force]' if a.force else ''}{' [push-only]' if a.push_only else ''}")
    spent = 0
    if not a.push_only:
        spent = fetch_round()
        try:
            # V8_SKIP_WS_GUARD=1：跳过 update_v8 开头的「工作区 vs 远端一致性守卫」——该守卫会
            #   跑 git fetch，本机 DNS 间歇性解析失败时会挂 5-10 分钟（16:12 实测卡死 7 分钟），
            #   盘中 tick 不能有这个不确定性；本机工作区就是数据源，一致性由推送比对兜底。
            env = {**CHILD_ENV,
                   "V8_SKIP_EXPERIMENT_CARDS": "1", "V8_SKIP_WS_GUARD": "1"}
            # 🔴 绝不 capture_output：update_v8 会再派生子进程，子进程继承管道 ⇒ 超时 kill 后
            #   communicate() 仍会阻塞（16:28 实测卡死）。改为落日志文件 + 轮询 poll，超时不等它。
            gfp = open(os.path.join(LOG_DIR, "gen.log"), "a", encoding="utf-8")
            gfp.write(f"\n===== {now():%m-%d %H:%M:%S} update_v8 --category intraday =====\n")
            gfp.flush()
            proc = subprocess.Popen([sys.executable, "v8/intraday_build.py"],
                                    cwd=REPO_DIR, env=env, stdout=gfp, stderr=subprocess.STDOUT)
            t_end = time.time() + GEN_TIMEOUT
            while time.time() < t_end and proc.poll() is None:
                time.sleep(2)
            if proc.poll() is None:
                log(f"生成未在 {GEN_TIMEOUT}s 内完成 → 先推已完整写出的卡（子进程继续跑，下轮再推它的产出）")
            else:
                log(f"生成 data/*.js rc={proc.returncode}")
        except Exception as e:
            log(f"生成异常 {repr(e)[:100]}")
        except Exception as e:
            log(f"生成异常 {repr(e)[:100]}")

    # 🔴 2026-12-01 主人令「开盘了，高频更新跟上！特别是今日操作指南」：
    #   血证：当日 09:30 盘中 tick 只推了 13 个 raw_data 文件，data/V8_VERDICT.js 卡在 09:04，
    #        到 09:50 仍未变 —— 「今日操作指南」整段盘中是死的。
    #   根因：gen_verdict 排在 update_v8.build() 的**最后一步**，而本函数对 build 有 GEN_TIMEOUT
    #        硬上限；盘中数据量大时 build 根本走不到最后一步 ⇒ 裁决卡永不重建。
    #   修法：build 之后**单独直跑** gen_verdict（纯合成器，只读已上线产物，秒级），
    #        不依赖 build 是否走完；产出写 raw_data/verdict.json + data/V8_VERDICT.js，随本轮原子提交。
    if not a.push_only:
        try:
            _ns = sync_verdict_inputs()
            log(f"裁决输入同步 remote main：写入 {_ns}/{len(VERDICT_INPUT_PATHS)} 文件")
        except Exception as e:
            log(f"裁决输入同步异常（忽略，用本机副本）{repr(e)[:120]}")
        try:
            _env = CHILD_ENV
            _t0 = time.time()
            _vg = subprocess.run([sys.executable, "algorithms/gen_verdict.py"],
                                 cwd=REPO_DIR, env=_env, timeout=90,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            _tail = (_vg.stdout or b"").decode("utf-8", "replace").strip().splitlines()[-1:] or [""]
            log(f"裁决重算 gen_verdict rc={_vg.returncode} ({time.time()-_t0:.1f}s) {_tail[0][:90]}")
        except Exception as e:
            log(f"裁决重算异常 {repr(e)[:120]}")

    # 🧠 2026-12-10 主人令「马上收盘了……其他大部分都在14点左右，搞什么！」：
    #   血证：AI市场速览 raw 冻在 11:37、data 冻在 12:55，盘中 2 小时不更新，
    #        而卡面仍写「更新于今日 12:55」⇒ 用户看到的情绪/涨跌家数全是两小时前的。
    #        （12:55 版报「情绪偏冷·涨1206跌3972」，14:57 实际「情绪高涨·涨4283跌868」，结论完全相反）
    #   根因：本脚本调了 cloud_fetch / intraday_snapshot / intraday_build / gen_verdict，
    #        唯独漏了 algorithms/gen_market_brief.py ⇒ 速览只能靠云端完整 intraday run 生成，
    #        而云端 cron 只到 14:40、且常被并发挤压取消在最后一步（历史 11:33 同样断档）。
    #   修法：与 gen_verdict 同款「build 后单独直跑」，并自行把 raw 转成 data/*.js
    #        （build 已在本函数早段跑完，此处不能指望它再转一次）。
    if not a.push_only:
        try:
            _t0 = time.time()
            _mb = subprocess.run([sys.executable, "algorithms/gen_market_brief.py"],
                                 cwd=REPO_DIR, env=CHILD_ENV, timeout=90,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            _tail = (_mb.stdout or b"").decode("utf-8", "replace").strip().splitlines()[-1:] or [""]
            log(f"AI速览重算 gen_market_brief rc={_mb.returncode} ({time.time()-_t0:.1f}s) {_tail[0][:90]}")
            _rp = os.path.join(REPO_DIR, "raw_data", "ai_market_brief.json")
            _dp = os.path.join(REPO_DIR, "data", "AI_MARKET_BRIEF.js")
            if os.path.exists(_rp):
                with open(_rp, "r", encoding="utf-8") as _f:
                    _obj = json.load(_f)
                _js = "window.AI_MARKET_BRIEF = " + json.dumps(
                    _obj, ensure_ascii=False, separators=(",", ":")) + ";\n"
                with open(_dp, "w", encoding="utf-8", newline="\n") as _f:
                    _f.write(_js)
                log(f"AI速览 raw→data 同步 {len(_js.encode('utf-8'))}B")
        except Exception as e:
            log(f"AI速览重算异常 {repr(e)[:120]}")

    paths = collect_candidates(t_start, wide=a.wide)
    # 裁决卡必推：V8_VERDICT 不在 VARS 白名单里（它是合成物，不走常规 data/*.js 重建路径），
    # 漏了它前端就永远是上一档的裁决。
    for _f in ("data/V8_VERDICT.js", "raw_data/verdict.json",
               "data/AI_MARKET_BRIEF.js", "raw_data/ai_market_brief.json"):
        if _f in paths:
            continue
        _fp = os.path.join(REPO_DIR, _f)
        try:
            if os.path.getmtime(_fp) >= t_start and os.path.getsize(_fp) > 200:
                paths.append(_f)
        except OSError:
            pass
    write_marker("intraday tick")          # 只随本轮数据一起提交；推失败则线上标记保持陈旧
    n = push_atomic(paths + [MARKER], dry=a.dry_run)
    log(f"候选 {len(paths)} 个 → 推送 {n} 个")
    if n or a.dry_run:
        write_state({"last_ok": now().strftime("%Y-%m-%d %H:%M:%S"), "files": n, "cost_s": round(spent)})
    cost = time.time() - t_start
    log(f"tick done {cost:.0f}s")
    return cost


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true", help="跑一个 tick")
    ap.add_argument("--loop", action="store_true", help="常驻守护（登录自启，交易时段自行节拍）")
    ap.add_argument("--force", action="store_true", help="忽略交易时段窗口")
    ap.add_argument("--dry-run", action="store_true", help="只抓取与比对，不写远端")
    ap.add_argument("--push-only", action="store_true", help="跳过抓取/生成，只把已落盘的数据推上去")
    ap.add_argument("--since-min", type=int, default=0, help="候选文件 mtime 回看分钟数（默认 0=仅本轮）")
    ap.add_argument("--wide", action="store_true", help="补数据模式：data/ 下本轮重写的文件全推")
    a = ap.parse_args()

    if a.loop:
        log("=" * 20 + " 盘中 tick 守护启动（交易日 09:25-11:30 / 13:00-16:15 自行节拍，午休停跑，15:00 后 20min 一档至 16:15 含港股 16:10 收盘）")
        while True:
            try:
                run_tick(a)
            except Exception as e:
                log(f"tick 异常 {repr(e)[:160]}")
            try:
                os.remove(LOCK)
            except OSError:
                pass
            time.sleep(60)
    run_tick(a)
    try:
        os.remove(LOCK)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
