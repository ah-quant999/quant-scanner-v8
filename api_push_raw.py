#!/usr/bin/env python3
# api_push_raw.py — 经 GitHub REST API 把 raw_data/ 推送到 main
# 绕过 git：本机(cn runner, NETWORK SERVICE)无法直连 github.com 的 git/HTTPS 协议，
# 但 api.github.com 可达。故用 Git Database API 以「单次 commit」方式提交 raw_data。
import os, sys, json, base64, hashlib, datetime, re
import urllib.request, urllib.error
import urllib.parse
from urllib.parse import quote
import http.client
import time as _time
import subprocess
import threading
from zoneinfo import ZoneInfo

CST = ZoneInfo("Asia/Shanghai")

def now_cst():
    """返回中国标准时间（Asia/Shanghai）的当前 datetime。"""
    return datetime.datetime.now(CST)

# 2026-08-03 修复：Windows cn runner 默认 stdout/stderr 为 GBK，打印 ℹ️/❌ 等 emoji
# 会触发 UnicodeEncodeError 崩溃（exit 1 但无可见错误）。强制 UTF-8 输出。
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

API = "https://api.github.com"
REPO = os.environ.get("GITHUB_REPO", "ah-quant999/quant-scanner-v8")
# 🔴 2026-11-06 一劳永逸（主人令·紧急修复·选股池卡旧根治）：
#   原只认 GITHUB_TOKEN（installation 级 1500/h 共享配额）—— 全仓 schedule 延迟导致十几个 run
#   连环跑、每个上传数百文件，配额被榨干 ⇒ api_push_raw 整批 HTTP 403（实测 373 文件上传失败、
#   raw_data/top10_daily.json 传不上去 ⇒ 选股池新鲜数据生成了却落不了地、线上一直卡 11-04/11-05 旧值）。
#   改为【优先 V8_GH_TOKEN（用户级 PAT，5000/h 独立配额）】，回退 GITHUB_TOKEN / GH_TOKEN。
#   与 2026-11-05 deploy-pages 同款 403 根因同源，同一 PAT 解决。
TOKEN = os.environ.get("V8_GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
if not TOKEN:
    print("❌ 缺少 V8_GH_TOKEN / GITHUB_TOKEN"); sys.exit(1)


# ═══════════════════════════════════════════════════════════════════════════
# 🛡 2026-09-17 一劳永逸加固（阿狸咪的工程师）
#   【症状】2026-09-16 20:25 派发的算法链 run #1883 在「📤 唯一推送」步**僵死 3h55m**
#     （job 日志端点返回 BlobNotFound ⇒ 进程已死但状态未上报），
#     占死 v8-algo-cloud 并发组 ⇒ #1884 cancelled / #1885 排队 1h21m
#     ⇒ 回测批（E）与因子实验室整夜没落盘，前端「因子」卡停在 2 天前。
#   【机制·源码实测】本脚本主循环对**每个变更的 .json** 都会
#     api("GET", /git/blobs/{远端sha}) 取时间戳做防倒退比对，而 api() 的 GET
#     有 3 次重试、每次 timeout=300s ⇒ 单请求最坏 906s；
#     blob 上传循环更是 BLOB_MAX_TRY=8 × 300s。网络劣化时总时长**无上限**，
#     只有 job 级 timeout-minutes=360 兜底 ⇒ 最坏堵满 6 小时。
#   【加固】① 心跳式看门狗：连续 PUSH_IDLE_LIMIT_SEC 秒**无任何进展**才判挂死强退
#            （正常慢速推送每处理完一个文件就 _beat()，不会误杀）；
#          ② 小请求不再吃 300s 超时（防倒退 blob 查询 45s / index.html 90s）。
#   【为何强退而非静默跳过】退出码非 0 才会让 run 失败并**释放并发组**，
#     下轮派发自动续推；静默 exit 0 = 假成功，正是主人明令禁止的。
# ═══════════════════════════════════════════════════════════════════════════
_PUSH_HEART = [_time.time()]
_IDLE_LIMIT = int(os.environ.get("PUSH_IDLE_LIMIT_SEC", "480"))


def _beat(what=""):
    """标记「本轮有进展」。任何一次成功的网络往返 / 文件处理都应调用。"""
    _PUSH_HEART[0] = _time.time()
    if what:
        print("      ⏱ 心跳 " + str(what), flush=True)


def _sleep_beat(sec, what=""):
    """🛡 2026-11-16 一劳永逸（主人令「越错越多！一劳永逸修复」· run#3074 铁证）：
    重试等待 ≠ 挂死——分片 sleep 并持续喂心跳。
    【病灶】tree 创建 422 "timed out" 后旧逻辑 sleep(2^attempt) 退避且全程不喂心跳
      ⇒ 480s 无进展看门狗把整个退避重试窗口判为「跨境挂死」os._exit(1)
      ⇒ run#3074 实证：1071 个 blob 全推成功却在 tree 阶段被强杀、零 commit
      （孤儿 blob）⇒ 当夜 9 张全量数据卡连锁假红 + 最终推荐链停更。
    【铁律】任何「退避重试窗口」必须走本函数，看门狗在等待期间永不误杀。"""
    _end = _time.time() + max(0.0, float(sec))
    while True:
        _remain = _end - _time.time()
        if _remain <= 0:
            return
        _time.sleep(min(5.0, _remain))
        _beat("retry-wait " + what)


def _start_watchdog():
    def _wd():
        while True:
            _time.sleep(10)
            idle = _time.time() - _PUSH_HEART[0]
            if idle > _IDLE_LIMIT:
                print("=" * 78, flush=True)
                print("⏱ 推送已 %d 秒无任何进展（> 上限 %d 秒）⇒ 判定跨境网络挂死。"
                      % (int(idle), _IDLE_LIMIT), flush=True)
                print("   本进程立即退出（exit 1）：让 v8-algo-cloud 并发组释放，"
                      "避免整条算法链被单步堵死 6 小时。", flush=True)
                print("   已上传成功的 blob 仍在 GitHub 侧（未提交 tree/commit 不影响 main），"
                      "下轮派发会自动续推。", flush=True)
                print("   若确认只是「很慢」而非挂死，把环境变量 PUSH_IDLE_LIMIT_SEC 调大即可。",
                      flush=True)
                print("=" * 78, flush=True)
                try:
                    sys.stdout.flush()
                except Exception:
                    pass
                os._exit(1)
    threading.Thread(target=_wd, daemon=True).start()


def _start_hard_deadline(t0):
    """🔴 2026-11-23 死亡旋转根治（主人令「盘后根治清单」①）：总时长**硬截止**线程。

    【软闸盲区实证】_SOFT_DEADLINE 检查在主线程 as_completed 循环里——
      只有「某个 future 完成」时才轮到它跑。当全部 worker 同时卡在单请求
      300s 超时 × BLOB_MAX_TRY=8 重试里（最坏单文件 906s×N），as_completed
      长时间不返回 ⇒ 软闸永不触发 ⇒ 推送步一直占用并发组（11-23 13:54 卡 17min+
      占死 intraday 组，后续 dispatch 把排队轮连环顶杀 = 死亡旋转，数据停 13:20）。
    【修法】独立线程按挂钟硬判：超 PUSH_HARD_DEADLINE_SEC（默认 900s）⇒ os._exit(2)。
      退出码非 0 → run 失败 → 并发组立即释放，下轮派发自动续推（幂等，与 9-17 设计一致）。
      软闸 720s 仍先于硬闸生效（正常情况部分落地提交优先于硬杀）。
    """
    _hard = float(os.environ.get("PUSH_HARD_DEADLINE_SEC", "900"))
    def _hd():
        while True:
            _time.sleep(15)
            _el = _time.time() - t0
            if _el > _hard:
                print("=" * 78, flush=True)
                print("⏱ 推送总耗时 %.0fs > 硬闸 %.0fs（软闸因全部 worker 卡在请求重试中未能生效）"
                      % (_el, _hard))
                print("   本进程立即退出（exit 2）：释放并发组，终结排队连环顶杀的死亡旋转。")
                print("   已完成 blob 仍在 GitHub 侧；tree/commit 未建不影响 main，下轮续推。")
                print("=" * 78, flush=True)
                try:
                    sys.stdout.flush()
                except Exception:
                    pass
                os._exit(2)
    threading.Thread(target=_hd, daemon=True).start()


def api(method, path, data=None, timeout=300):
    url = API + path
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
    }
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    # 2026-08-05 修复：timeout 90s 对候选池等大文件 blob 上传太紧，cn runner 网络抖动时
    # 触发 TimeoutError 且未被捕获 → 整个推送进程崩溃（exit 1），54 个文件全部不落地。
    # 1) 超时放宽到 300s；2) 捕获网络类异常（TimeoutError/URLError/OSError）返回错误 dict，
    #    让调用方（blob 上传循环的 3 次重试 + 跳过）逻辑真正生效，而不是整体崩溃。
    # 2026-08-11 修复（157 轮看门狗）：上一版只捕获 (TimeoutError, URLError, OSError)，
    # 但 http.client.IncompleteRead 继承自 HTTPException 而 **不是 OSError 子类**，
    # 因此响应体被中途截断时异常逃逸 → 整个推送进程崩溃(exit 1) → 57 个文件全部不落地
    # （实测 run 31452057629：读 blob 时 IncompleteRead(491873 read, 24313 more expected)，
    #   ETF_DAILY_MONITOR 等盘中数据整批丢失，cn fetch 判 failure）。
    # 修法：1) 异常元组补 http.client.HTTPException；
    #      2) 幂等请求(GET)内建 3 次退避重读，抵御 cn runner 网络抖动，不再靠调用方兜底。
    # 🛡 2026-11-08（小九 · 主人出差兜底令 · algoraw-mass403 一劳永逸）：
    #   非 GET 旧为 1（不重试）。共享 PAT 被多链并发榨干配额返回 403 时，blob 上传循环
    #   把 403 当不可重试直接放弃 ⇒ 整批文件 403。故非 GET 也允许 4 次重试，由下方
    #   「限流判定」在 403/429 上退避到配额重置再重试（限流=请求未被处理，重试安全）。
    attempts = 3 if method.upper() == "GET" else 4
    last_msg = ""
    for i in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                txt = r.read().decode("utf-8")
                return json.loads(txt) if txt else {}
        except urllib.error.HTTPError as e:
            _h = e.headers or {}
            body = e.read().decode("utf-8", "replace")
            print(f"  ⚠️ API {method} {path} -> HTTP {e.code}")
            msg = ""
            try:
                err = json.loads(body)
                msg = err.get("message") or ""
                print(f"     message: {msg}")
                print(f"     doc: {err.get('documentation_url')}")
            except Exception:
                print(f"     body: {body[:500]}")
            # 🔴 2026-11-08 修复（小九 · 主人出差兜底令 · algoraw-mass403 一劳永逸）：
            #   根因：共享 PAT 被多链并发榨干配额 → 返回 403，而旧实现对非 GET 不重试、
            #   blob 循环把 403 当不可重试直接放弃 ⇒ 每个文件重试 8 次全 403 后放弃
            #   （实测 11-05/11-07 算法链 373~485 文件整批 403）。
            #   修法：403/429 判定为「限流」→ 读 x-ratelimit-reset / Retry-After 退避到
            #   配额重置再重试（非 GET 也安全：限流=请求未被处理，不会重复写入）；
            #   权限类等真 403（remaining 非空且非 0、message 不涉限流）仍快速失败，不误重试。
            _rem = _h.get("x-ratelimit-remaining")
            _reset = _h.get("x-ratelimit-reset")
            _ra = _h.get("retry-after")
            _is_rl = (e.code in (403, 429)) and (
                _rem is None or str(_rem) == "0"
                or "rate limit" in msg.lower()
                or "secondary rate" in msg.lower()
                or "abuse" in msg.lower()
                or _ra is not None)
            if _is_rl and i < attempts - 1:
                _wait = 2 ** i
                try:
                    if _reset:
                        _wait = max(_wait, int(float(_reset)) - int(_time.time()) + 2)
                    elif _ra:
                        _wait = max(_wait, int(float(_ra)))
                except Exception:
                    pass
                _wait = min(_wait, 90)
                print(f"     ↻ HTTP {e.code} 属限流，休眠 {_wait}s 至配额重置后重试 {i + 1}/{attempts - 1}")
                _time.sleep(_wait)
                last_msg = f"HTTP {e.code} ratelimit"
                continue
            if method.upper() == "GET" and e.code >= 500 and i < attempts - 1:
                wait = 2 ** i
                print(f"     ↻ HTTP {e.code} 属可重试瞬时故障，{wait}s 后重试 {i + 1}/{attempts - 1}")
                _time.sleep(wait)
                last_msg = f"HTTP {e.code}"
                continue
            return {"__error__": e.code, "__msg__": body}
        except (TimeoutError, urllib.error.URLError, OSError,
                http.client.HTTPException, json.JSONDecodeError) as e:
            last_msg = f"{type(e).__name__}: {e}"
            print(f"  ⚠️ API {method} {path} -> 网络异常 {last_msg}")
            if i < attempts - 1:
                wait = 2 ** i
                print(f"     ↻ 幂等重试 {i + 1}/{attempts - 1}（{wait}s 后）")
                _time.sleep(wait)
    return {"__error__": "network", "__msg__": last_msg}


def _api_get_raw(path, timeout=120, max_bytes=None):
    """GET 取「正文」而非 JSON（raw 通道）。

    🔴 为什么必须存在：`GET /git/blobs/<sha>` 返回 base64 JSON，GitHub 对**大响应**
       的传输在中途断流时，urllib 抛 IncompleteRead 且**无法续传**；
       而 `GET /contents/<path>?ref=<sha>` 配 `Accept: application/vnd.github.raw`
       是**直出正文**、命中 max_bytes 即停（只读头部），单次成功率远高于 git/blobs。

    🔴🔴 2026-09-17 关键实测（阿狸咪的工程师）——**`Accept` 与 `X-GitHub-Api-Version`
       两者不能同用**！同一 URL、同一 token，仅差请求头：
         Accept: application/vnd.github.raw + X-GitHub-Api-Version: 2022-11-28 → IncompleteRead（必失败）
         Accept: application/vnd.github.raw（**不带版本头**）→ OK 逐字节全量（必成功）
       ⇒ 本函数**刻意不发** `X-GitHub-Api-Version`。
    🔴🔴🔴 同夜更深一层的真根因：Windows+OpenSSL 在 ~1.2MB 处把 TLS 连接被中段
       误标为 `FileNotFoundError(2)`，http.client 则抛 `IncompleteRead`。已读到的
       **部分字节对「取头部时间戳」仍可用**（v8 所有 raw_data JSON 的 update_time
       都在文件头部）。故 max_bytes 模式下：达到上限或已攒够头部即返回部分字节
       （best-effort），不再把断流当失败 —— 这正是 E 批守卫 488s 超时的根因解法。
    返回 (bytes, err_str)；成功时 err_str 为空串。
    """
    url = API + path
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github.raw",
    }
    last = ""
    buf = bytearray()
    _HEAD_MIN = 65536  # 头部时间戳足够用的下限
    for i in range(4):  # 4 次（含首试），每次新建连接
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                buf = bytearray()
                while True:
                    chunk = r.read(262144)
                    if not chunk:
                        return bytes(buf), ""
                    buf.extend(chunk)
                    if max_bytes and len(buf) >= max_bytes:
                        return bytes(buf[:max_bytes]), ""
        except urllib.error.HTTPError as e:
            body = ""
            try:
                body = e.read().decode("utf-8", "replace")[:300]
            except Exception:
                pass
            print(f"  ⚠️ RAW GET {path} -> HTTP {e.code}")
            if e.code in (500, 502, 503, 504, 429) and i < 3:
                _time.sleep(2 ** i)
                last = f"HTTP {e.code}"
                continue
            return b"", f"HTTP {e.code} {body}"
        except (TimeoutError, urllib.error.URLError, OSError,
                http.client.HTTPException) as e:
            last = f"{type(e).__name__}: {e}"
            print(f"  ⚠️ RAW GET {path} -> 网络异常 {last}")
            # best-effort：已达上限或已攒够头部 → 部分字节即可取时间戳，直接返回
            if max_bytes and len(buf) >= min(max_bytes, _HEAD_MIN):
                return bytes(buf), ""
            if i < 3:
                _time.sleep(2 ** i)
    # 重试耗尽：若已攒够头部仍返回部分字节；否则报错
    if max_bytes and len(buf) >= _HEAD_MIN:
        return bytes(buf), ""
    return b"", last


def _blob_text(commit_ref, path, blob_sha=None, max_bytes=None, local_size=None,
               require_full=False):
    """取远端某路径在指定 commit 上的**正文文本**（优先 raw 通道，退 base64 JSON）。

    🔴 通道选择依据（2026-09-17 本机 + 云端 E 批双实测）：
       · `contents/<path>?ref=<commit_ref>` + `Accept: application/vnd.github.raw`
         （**不带** X-GitHub-Api-Version）：1.2MB 级一次成功率远高于 git/blobs；
         配合 max_bytes 只读头部，几乎不撞 ~1.2MB 传输墙。
       · `git/blobs/<blob_sha>`：返回 base64 JSON，1.2MB 级必现 IncompleteRead，
         99MB 级超时/挂死 —— 是 E 批 13 个产物零推送的元凶。
    🔴🔴 关键（已实测抓出）：`contents?ref=` 只认 commit/branch/tag **ref**，
          **绝不认 blob sha**；而 `git/blobs` 才认 blob sha。两通道必须分别传
          commit_ref 与 blob_sha，否则会出现「404 → 回落 git/blobs 又截断」的假成功。
    返回 (text_or_None, 通道名)。
    """
    if path and commit_ref:
        cap = max_bytes if max_bytes else 3 * 1024 * 1024
        # 🔴🔴🔴 2026-09-22 22:20 / 23:03 两次「index.html 尾部被截断」事故的真根因修复（阿狸咪的工程师）：
        #   _api_get_raw 在**只读表头**场景下把「断流后已攒够 _HEAD_MIN(64KB) 的部分字节」
        #   当作**成功**返回（err=""），这对「读 update_time」是正确的（时间戳在文件头部），
        #   但本函数在 _stamp_remote_index_v 里是**取全文做改写再上传**：
        #   网络一断 ⇒ 拿到「截断的前缀」且 err 为空 ⇒ 重戳 ?v ⇒ 原样上传 ⇒ **main 上的
        #   index.html 被写成一个截断前缀**（实测两次：1,338,018 B / 1,310,161 B，
        #   末尾未闭合、尾部 183~568 行丢失、站点尾部功能块消失，而全部 v8 门禁仍全绿）。
        #   修法：require_full=True 时**必须**满足「字节数 == 远端 size」+「.html 末尾闭合」，
        #   否则**重试；重试仍不完整就返回 None**（调用方跳过 → ?v 交 reconcile 自愈），
        #   绝不把半截字节当正文交出去。默认 False ⇒ 既有调用者行为不变。
        if require_full:
            exp = None
            try:
                _m = api("GET",
                         f"/repos/{REPO}/contents/{quote(path, safe='')}?ref={commit_ref}",
                         timeout=45)
                if "__error__" not in _m:
                    exp = int(_m.get("size") or 0) or None
            except Exception as _e:
                print(f"  ⚠️ 取 {path} 期望字节数失败（{type(_e).__name__}）→ 仅用尾部闭合校验")
            for _try in range(4):
                _b, _err = _api_get_raw(
                    f"/repos/{REPO}/contents/{quote(path, safe='')}?ref={commit_ref}",
                    timeout=120, max_bytes=(exp + 1) if exp else cap)
                _ok = bool(_b) and not _err
                if _ok and exp and len(_b) != exp:
                    _ok = False
                    print(f"  ⚠️ {path} 正文不完整：{len(_b)} / {exp} 字节（第 {_try + 1} 次）")
                if _ok and path.lower().endswith((".html", ".htm")) \
                        and not _b.rstrip().endswith(b"</html>"):
                    _ok = False
                    print(f"  ⚠️ {path} 正文尾部未闭合（第 {_try + 1} 次），判为截断")
                if _ok:
                    return _b.decode("utf-8", "replace"), "contents-raw-full"
                _time.sleep(1 + _try)
            print(f"  🚨 {path} 连续 4 次均未取到完整正文 → **拒绝使用**（宁可不改，也不写坏线上）")
            return None, "truncated"
        b, err = _api_get_raw(
            f"/repos/{REPO}/contents/{quote(path, safe='')}?ref={commit_ref}",
            timeout=120, max_bytes=cap)
        if not err and b:
            return b.decode("utf-8", "replace"), "contents-raw"
        if err:
            print(f"  ⚠️ raw 通道失败（{path} @ {str(commit_ref)[:10]}）: {err[:120]}")
    # 退路：base64 JSON（用 blob_sha；仅小文件；大文件此处必失败 → 交给调用方兜底）
    if blob_sha:
        rb = api("GET", f"/repos/{REPO}/git/blobs/{blob_sha}", timeout=45)
        if "__error__" not in rb and rb.get("encoding") == "base64":
            try:
                return base64.b64decode(rb["content"]).decode("utf-8", "replace"), "blobs-b64"
            except Exception:
                return None, "blobs-b64-decode-fail"
    return None, "none"

# 🛡 2026-09-08 审计产物保护（主人令）：审计轨迹只由本机审计脚本经 git 推送（audit_history.json / audit_nightly.log），
#   绝不走 api_push_raw 裸推。否则 cn runner 工作区里的旧审计文件会经 Git Database API 覆盖 main 上的新版，
#   吞掉历史审计轨迹（实测 09-08 多轮审计记录丢失）。此处 + main() PUSH_FILES 分支双重跳过。
# 🛡🛡 2026-09-20 防覆盖护栏（阿狸咪的工程师，家机 alimi-cn 三查实证后落码）：
#   **index.html 绝不从本地推。** 三条铁证（均于 2026-09-20 08:5x 复跑过）：
#     ① 本脚本 PUSH_FILES 分支是从**本地磁盘**读文件（open(_rel, "rb")），而云端 job
#        从 checkout 到推送有数分钟窗口 ⇒ 读-改-写竞态，与 2026-08-09 数据回退事故同一根因；
#     ② 本脚本两道守卫对它**双双失效**：守卫基线 existing 只收 raw_data/ + data/
#        （_GUARD_PREFIXES）⇒ remote_sha=None ⇒「内容一致」与「防倒退」两条都不生效；
#     ③ 数据类即便守卫失效也还有 path.endswith(".json") 兜底，而 index.html 是 .html
#        ⇒ 连这层兜底都没有（双重豁免）。
#   已在案的真实风险面：v8_cn_fetch_experiments.yml（cron 30 8 * * 1-5 = 每日 16:30 CST）
#     把 index.html 放进 PUSH_FILES，且**全程没有任何 git fetch / reset** ⇒ 会把 checkout
#     时刻的 index.html 以「最新 main」为 base_tree 提交回去 = 静默覆盖他人前端改动
#     （无冲突、无告警、无 422）。
#   夹具对照已证（docs/ops/handover/2026-09-20_*_api_push_raw防覆盖.md）：
#     同一夹具下旧版把本地陈旧 index.html 推上去（True），新版不入提交（False）且其余文件照常推。
#   ⇒ 正解：index.html 的 ?v 一律「**取远端最新正文**（raw 通道，绕开 Contents API 的
#     1MB 截断）+ 就地重算单调令牌」后再随本提交原子落地，见 _stamp_remote_index_v；
#     本地副本永不入队。
_SKIP_LOCAL_PUSH = {"index.html"}
_PROTECTED_RAW = {
    "raw_data/audit_history.json",
    "raw_data/audit_nightly.log",
}

# ═══════════════════════════════════════════════════════════════════════════
# 🐘 2026-11-26 主人令「全面科学修复·别再膨胀」—— **重缓存目录 · 推送闸门**
#
#   【病灶 · 实测归因】
#     kline_cache（6244 文件 / 208MB）与 _wf_cache（603 文件 / 125MB）属「云端算法数据源」，
#     前端一个字节都不读，但本推送器**每次运行都全量 os.walk 读进内存**再逐个算 blob sha：
#       · v8_algo_cloud 每天唤醒 6 次（16:40/18:10/20:00/21:00/22:30/00:30），每次末尾都跑
#         本推送器 ⇒ 每天 6 轮 × 208MB 读盘 + 6244 次 sha1 计算；
#       · 实测单日有 682 个 kline_cache 文件被无谓重写（内容不变、仅 mtime 变），
#         682 × 88KB ≈ 60MB/轮 白推到 main。
#   【修法】把重缓存从「默认推送面」摘出：**只有显式设置 V8_ALLOW_CACHE_PUSH=1 的批次才推**。
#     默认（未设）= 完全不进队列，walk 阶段就地剪枝（顺带省掉整棵子树的遍历与读盘）。
#     ⚠️ 与 2026-09-08 主人令「kline_cache 入仓、云端零网络取数」**不冲突**：
#        文件仍然入仓、仍然被推，只是**不再每天推 6 次**，改由唯一指定批次推一次。
#     ⚠️ 与 _SKIP_DIR_NAMES 的区别：那批是「永不该进仓库的运行时垃圾」；
#        本表是「该进仓库、但不该高频推的业务数据源」——语义不同，勿合并。
# ═══════════════════════════════════════════════════════════════════════════
_CACHE_DIRS = ("raw_data/kline_cache", "raw_data/_wf_cache")


def _cache_push_allowed():
    """重缓存目录是否允许在本次推送。

    优先级：显式环境变量 > 北京时间窗口自动判定。
      V8_ALLOW_CACHE_PUSH=1 → 强制放行（单次补推 / 人工补救用）
      V8_ALLOW_CACHE_PUSH=0 → 强制关闭
      未设置（默认）        → 盘后窗口放行：北京时间 16:00–23:59 与 00:00–03:59
    【为什么按窗口】：日 K 在收盘 15:00 后才定型，盘后批次推才有意义；
      盘中 09:00–15:00 一律不推 —— 这正是「每轮 208MB 读盘 + 6244 次 sha1」被浪费的时段。
      而「内容没变就不写盘」的守卫（fetch_multiyear_kline.py）保证同一交易日内缓存只变一次，
      ⇒ 盘后的多个批次里只有第一批会真的产生变更，其余推的是空集，成本≈0。
    铁律⑤：一切时间逻辑用北京时间，不得用 UTC 直接判。
    """
    v = os.environ.get("V8_ALLOW_CACHE_PUSH", "").strip()
    if v == "1":
        return True
    if v == "0":
        return False
    try:
        h = now_cst().hour
        return (16 <= h <= 23) or (h <= 3)
    except Exception:
        return False


def _is_cache_path(rel):
    """判定相对路径是否落在重缓存目录内（含目录本身）。"""
    rel = rel.replace("\\", "/")
    for d in _CACHE_DIRS:
        if rel == d or rel.startswith(d + "/"):
            return True
    return False

# ═══════════════════════════════════════════════════════════════════════════
# 🗑 2026-09-21 一劳永逸（小九）：**已退役产物 · 拒绝回推表**
#
#   【问题 · 实测根因】
#     2026-09-19 主人令「强势突破全站删除」(07d9690eb4) 已在 main 上生效，
#     但**次日 8bc8275fdc（2026-09-20T13:13:05Z）把它整批推了回来**：
#         algorithms/strong_breakout.py       added +265
#         data/STRONG_BREAKOUT.js             added +2
#         data/STRONG_BREAKOUT_BACKTEST.js    added +1
#         raw_data/strong_breakout*.json      added ×15（含 _backtest 与 11 个逐日留档）
#         scripts/algo_backtest_compare.py    added +189  ← 同日刚摘链的脚本，也被推回
#
#     机制：本脚本两条收集路径都**只看「本地磁盘有没有这个文件」，不看「它是否已被主人令退役」**：
#       ① PUSH_FILES 分支 —— workflow 用
#            `git status --porcelain raw_data/ data/ | awk '{print $2}'`
#          收集变更清单；工作树里那份被删文件对 git 而言仍是「已删除的追踪文件」，
#          照样出现在 porcelain 输出里 ⇒ 入队 ⇒ 复活；
#       ② 无 PUSH_FILES 时回退 walk_raw() —— os.walk 全量遍历 raw_data/，仅按算法词根前缀
#          + 后缀过滤，退役产物名不在排除表 ⇒ 全量推回。
#     ⇒ 结果：「删了又被推回」的僵尸循环，且前端健康巡检按通用 24h 红线判 fail
#       （实测 09-21 看板 all_STRONG_BREAKOUT = fail，红灯 3974 分钟 = 主人截图所指）。
#
#   【修法】与 index.html 的 _SKIP_LOCAL_PUSH 同一范式：**本地副本永不入队**。
#     区别：_SKIP_LOCAL_PUSH 是「另有远端正文来源」，本表是「该产物已无生产方 ⇒ 永不该再出现」。
#     ⚠️ 本表只拦「回推」，绝不删除远端已有文件（base_tree 继承语义天然保留）；
#        远端清理由一次性删除提交完成，二者职责分离、互不干扰。
#
#   【维护约定】
#     · 仅登记**经主人令退役**且**已从生产链摘除**的产物；不确定的一律不登记
#       （宁可漏拦，不可误伤 —— 误登记会让真产物永久推不上去，是更严重的故障）；
#     · 登记项须附「退役依据」注释，供后人复核；
#     · 与 v8_health_check.py 的 _RETIRED_FILES 同源维护（两处口径须一致）。
# ═══════════════════════════════════════════════════════════════════════════
_RETIRED_ARTIFACTS = {
    # 🗑 2026-11-26 主人令：SECTOR_YEAR_FLOW 整链退役（产物停更 11-23 01:39、前端零引用、
    #   生产 workflow 已删除）。与 v8_health_check._RETIRED_FILES 同源维护；
    #   NOLOST_IGNORE 同步登记，防 nolost_guard 从基线把删掉的产物复活。
    "data/SECTOR_YEAR_FLOW.js",
    "raw_data/sector_year_flow.json",
    # 🗑 2026-12-06 主人令「一劳永逸修复」：RESONANCE_TRACK 孤儿产物拒绝回推。
    #   「最强共振·回测跟踪」卡 2026-11-27 已下架（前端注入摘除、track_resonance.py 删除），
    #   但产物在 2026-12-04 21:34 被 algo 链以 new file 复活成死数据（内容仍 11-28）。
    #   本表拒回推 + v8_health_check._RETIRED_FILES 放行说真话，双端闭环。
    "data/RESONANCE_TRACK.js",
    "raw_data/resonance_track.json",
    # 🗑 2026-12-07 小九：CASHFLOW_QUALITY 全链退役后的最后一块漏口（同一退役只做了半场）。
    #   依据：2026-11-30 主人令「删除干净」——前端卡已删（零注入）、生成器 gen_cashflow_quality*.py
    #   已删、红线已摘、v8_health_check._RETIRED_FILES 已登记说真话。
    #   漏口：本脚本 walk_extra + _EXTRA_FILES 两处仍把产物登记为「该推」⇒ 线上副本停在 11-23
    #   的旧内容、?v 还被重写，体检却报 ok ⇒ 假新鲜。此处补进拒回推，与 health 侧同源闭环。
    "data/CASHFLOW_QUALITY.js",
    "data/CASHFLOW_QUALITY_BACKTEST.js",
    # 🗑 2026-12-07 小九：MORNING_PLAN 退役封回推（「退役只做一半」第三例）。
    #   依据：index.html 第 1398 行原文「2026-11-08 主人令：盘前预案卡整卡下线，对应数据注入一并移除」，
    #   前端实测 window.MORNING_PLAN 零引用。但 WorkBuddy 自动化「v8盘前预案派发·08:40」一直 ACTIVE，
    #   每日生成并推 main（实证 2026-12-07 08:55 又一次 added）。
    #   同批：① 自动化已 PAUSED（保留可回滚）② 本表封回推 ③ v8_health_check._RETIRED_FILES 登记。
    "data/MORNING_PLAN.js",
    # 🗑 2026-09-19 主人令「强势突破全站删除」(commit 07d9690eb4，理由：胜率 14.4% 破红线)。
    #   生产方 algorithms/strong_breakout.py 已从 run_algorithms.py 的 ORDER/STAGES 摘除；
    #   前端 index.html 对 window.STRONG_BREAKOUT / STRONG_BREAKOUT_BACKTEST **0 引用**（实测）。
    "data/STRONG_BREAKOUT.js",
    "data/STRONG_BREAKOUT_BACKTEST.js",
    "raw_data/strong_breakout.json",
    "raw_data/strong_breakout_backtest.json",
    # 🗑 2026-09-21 18:45 小九（同族第三例）：ALGO_BACKTEST_COMPARE —— 与上面强势突破同一次回推
    #   （8bc8275fdc 里它 added +1）。退役依据：产物 update_time 停在 09-18 16:25:31、
    #   生成方（run_algorithms.py E 批）与上传登记均已摘除、两页 <script src> 引用实测 0/0。
    #   远端产物已由本批一次性删除提交清除；本行只拦「本地残留副本回推复活」。
    "data/ALGO_BACKTEST_COMPARE.js",
    # 🗑 2026-09-22 主人令（阿狸咪的工程师）：「🌐 新周期判定 · 海外宏观 + AI 大周期」卡
    #   整卡下线 ⇒ 产物与生产者脚本同批退役。远端已由本次退役提交一次性删除；
    #   本段只拦「本地残留副本回推复活」（同强势突破 / ALGO_BACKTEST_COMPARE 范式）。
    "data/BAIHECHOU_MACRO.js",
    "data/BAIHECHOU_ANALYSIS.js",
    "raw_data/baihechou_posts.json",
    # 🗑 2026-09-30 主人令（阿狸咪的工程师）：「宏观景气背景 · K 型分层」整卡退役 ——
    #   生产者「沧海一土狗文章巡检自动化（每日 21:00）」已不存在（本机 automations 无此任务 /
    #   workflow 无 / 全仓无生成脚本）⇒ data/MACRO_KSHAPE.js 停在 2026-09-23 21:15 永为死数据。
    #   前端引用/渲染/派发/V8_PAGE_SCHEDULE/_PAGE_CARD_ORDER/v8_health_check 登记同批清理；
    #   远端产物由本次退役提交一次性删除；本行只拦「本地残留副本回推复活」。
    "data/MACRO_KSHAPE.js",
    # 🗑 2026-10-03 阿狸咪（同族第四例）：机构研究·maharo 聚合旧文件 data/maharo_macro.js ——
    #   前端 2026-09-13 起零引用（renderMahoroCard 改读 MAHORO_INSIGHTS），window.MAHORO_MACRO 恒{}；
    #   唯生产者是家机 WorkBuddy 自动化（LLM 型，直写 data/*.js，每日 08:20 提交）仍产出 → 孤儿死数据。
    #   远端产物由本次退役提交一次性删除；本行只拦「本地残留副本/自动化回推复活」（与 v8_health_check._RETIRED_FILES 同源维护）。
    #   ⚠️ 注意：data/maharo_insights.js（window.MAHORO_INSIGHTS）是活链，勿误伤。
    "data/maharo_macro.js",
    # 🗑 2026-10-18 主人令「完全下架」（同族第五例）：四量终极整链下架 + H 反推摘链。
    #   生产者已从 run_algorithms.py ORDER/STAGES 成对摘除并真删 .py；update_v8 映射、
    #   v8_health_check CARD_DEFS/监视名单、v8_stage_gate READY_SPEC、dedup _ALWAYS_PUSH、
    #   verify_chain_outputs CRITICAL、v8_deploy_guard 基线、v8_ws_sync_guard 白名单同批清理；
    #   前端 index.html 注入/渲染同批摘除。远端产物由本次下架提交一次性删除；
    #   本段只拦「本地残留副本/他机同步层回推复活」（与 v8_health_check._RETIRED_FILES 同源维护）。
    #   ⚠️ raw_data/four_volume*.json 按主人裁决**保留为下架取证档案**（不再刷新不再发布），
    #     故不在此拦截清单内；data/*.js 产物已全删，拦的是回推复活。
    "data/FOUR_VOLUME.js",
    "data/FOUR_VOLUME_60M.js",
    "data/FOUR_VOLUME_BACKTEST.js",
    "data/FOUR_VOLUME_HISTORY.js",
    "data/FOUR_VOLUME_TRACK.js",
    "data/ALGO_TRACK.js",
    "data/H_AUTO_BUY.js",
    "data/H_AUTO_BUY_TRACK.js",
    # 🗑 2026-10-21 主人令「该清就清，该删就删」（同族第六例 · 09-14 裁决的漏网收尾）：
    #   09-14 主人令「金股池和候选股池是算法的上游水源，不是策略，不需要回测！」
    #   当批删了生成器 backtest_pools.py + 前端引用，但 data/raw_data 四份产物漏删，
    #   残留至今（bloat 体检实测「未引用」）。产物 update_time 停在 09-14 前永为死数据；
    #   前端 index.html/logic.html 0 实引（仅注释提及）。远端产物由本次退役提交一次性删除；
    #   本段拦「本地残留副本回推复活」（与 v8_health_check:2126 护栏登记同源维护）。
    "data/CANDIDATE_BACKTEST.js",
    "data/GOLD_POOL_BACKTEST.js",
    "raw_data/candidate_backtest.json",
    "raw_data/gold_pool_backtest.json",
    # 🗑 2026-10-28 主人令「一劳永逸」：BACKTEST_COMPREHENSIVE 全退役 + BACKTEST_TDX 前端孤儿退役。
    #   · backtest_comprehensive.py 生成器已随本轮摘除并删除；对应三重共识综合代理早已下架（孤儿死数据）。
    #   · backtest_tdx.py 生成器保留（它是 OPTIMIZED_STRATEGY 全站择时唯一源的上游），但停止推送 76MB 的
    #     raw_data/backtest_tdx.json（GitHub blob 超 100MB → HTTP 422 卡死 E 批，连带 OPTIMIZED_STRATEGY 陈旧）
    #     + 已无前端引用的 data/BACKTEST_TDX.js 孤儿产物。本地仍写 raw 供 OPTIMIZED_STRATEGY 消费，仅不推送。
    #   · data/BACKTEST_COMPREHENSIVE.js 同步停止推送（前端卡片已退役摘除引用）。
    "raw_data/backtest_tdx.json",
    "data/BACKTEST_TDX.js",
    "raw_data/backtest_comprehensive.json",
    "data/BACKTEST_COMPREHENSIVE.js",
}
# 按前缀兜底：raw_data/strong_breakout_YYYYMMDD.json（逐日留档）
_RETIRED_PREFIXES = (
    "raw_data/strong_breakout_20",   # 逐日留档 strong_breakout_20260903.json 等
)
# 白名单：即便命中前缀也放行
_RETIRED_KEEP = {
    # ⚠️ raw_data/strong_breakout_history.json 是「滚动账本」，
    #   scripts/gen_strong_breakout.py（**仍在跑**，产出 STOCK_MOMENTUM_STATE/_V2）持续写入，
    #   供回溯/研究取用。拦它会导致账本断供 —— 属误伤，故明确排除。
    "raw_data/strong_breakout_history.json",
}


def _is_retired(rel):
    """判定相对路径是否为「已退役产物」（拒绝回推）。"""
    p = rel.replace("\\", "/")
    if p in _RETIRED_KEEP:
        return False
    if p in _RETIRED_ARTIFACTS:
        return True
    return any(p.startswith(_pfx) for _pfx in _RETIRED_PREFIXES)


# ═══════════════════════════════════════════════════════════════════════════
# 🛡 2026-09-20 一劳永逸（小九）：**推边界行尾收口（EOL fold）**
#
#   【根因 · 三层实测】
#     ① 本机(Windows)算法/生成脚本普遍以
#            open(path, "w", encoding="utf-8")            # newline 未指定
#        落盘，Python 在 Windows 下 newline=None ⇒ "\n" 被写成 os.linesep = "\r\n"。
#        本机复现（同一份 json.dump(..., indent=1)）：
#            open(...,"w",encoding="utf-8")               → CRLF=6   LF=6
#            open(...,"w",encoding="utf-8",newline="\n")  → CRLF=0   LF=6
#     ② 本脚本以**二进制**读本地文件（open(..., "rb")），再走 GitHub Git Data API
#        (blobs/trees/commits) 直推 ⇒ **完整绕过 .gitattributes 的 `text eol=lf` 归一化**
#        ⇒ 本地 CRLF 原样进 blob。（git add 提交那条路不会，它是 API 直推独有的坑。）
#     ③ 根 .gitattributes 把 raw_data/*.json、data/*.js 等声明为 `text eol=lf`；
#        CI(Linux) checkout 后工作树与属性要求冲突 ⇒ `git status` **恒脏** ⇒
#        **任何 git rebase 在启动前即被拒**：
#            warning: in the working copy of 'raw_data/top10_daily.json',
#                     CRLF will be replaced by LF the next time Git touches it
#            error: cannot rebase: You have unstaged changes.
#            error: Please commit or stash them.
#            fatal: no rebase in progress
#            ##[error]Process completed with exit code 128.
#        ⇒ v8 实时风险温度计 / 缓存戳对齐 / 备份 / 盘中快照 / 周清理 等
#          9 条带 rebase 的推链会周期性假失败（现象是「3 次重试全空转后 exit 1」）。
#        实证：workflow run #513（🌍 v8 实时风险温度计）failure，日志逐行如上。
#
#   【修法】在**推边界替 git 补上它本该做的归一化**：
#     只对「.gitattributes 明确要求 eol=lf」的路径做 CRLF→LF；
#     logic.html 属**有意 CRLF**（属性 `-text -eol`）⇒ 判定为 unset ⇒ 自动跳过，绝不触碰。
#     归一化在 `content` 进入 sha 计算 / 防倒退守卫**之前**完成，
#     否则 blob sha 与守卫用的时间戳口径会与实际推送内容不一致。
#
#   【真源】scripts/normalize_eol.py —— 判定走 `git check-attr`（与 .gitattributes
#     同源，杜绝「另写一套规则必漂移」的历史教训）；该模块缺失时退内联规则表。
# ═══════════════════════════════════════════════════════════════════════════

# 内联降级规则（与根 .gitattributes 同粒度；仅当 scripts/normalize_eol.py 不可用时启用）
# 🔴 2026-09-20 补漏（阿狸咪 2313 档 §六-②）：远端 .gitattributes 新增
#    `data/*.json` 与 `raw_data/history/*.json` 两条 eol=lf，本内联表须同步，
#    否则真源模块缺失时会漏判这两族行尾。两条均不跨 `/`、不递归。
_EOL_NEVER = {"logic.html"}
_EOL_SUFFIX = (".yml", ".yaml", ".sh", ".py")
_EOL_EXACT = {".gitattributes", "v6_memo.html", "v6_memo.golden.html"}


def _eol_expected_inline(rel: str) -> bool:
    p = rel.replace("\\", "/")
    if p in _EOL_NEVER:
        return False
    if p in _EOL_EXACT or p.endswith(_EOL_SUFFIX):
        return True
    parts = p.split("/")
    if len(parts) == 1 and parts[0].endswith(".html"):
        return True
    if len(parts) == 2 and parts[0] == "data" and (
            parts[1].endswith(".js") or parts[1].endswith(".json")):
        return True
    if len(parts) == 2 and parts[0] == "raw_data" and parts[1].endswith(".json"):
        return True
    if (len(parts) == 3 and parts[0] == "raw_data" and parts[1] == "history"
            and parts[2].endswith(".json")):
        return True
    return False


def _eol_load_module():
    """加载 scripts/normalize_eol.py（单一真源）；失败返回 None → 退内联规则。"""
    import importlib.util
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "scripts", "normalize_eol.py")
    if not os.path.isfile(p):
        print("  ℹ️ scripts/normalize_eol.py 不存在 → 行尾收口走内联规则")
        return None
    try:
        spec = importlib.util.spec_from_file_location("v8_normalize_eol", p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception as e:      # noqa: BLE001
        print(f"  ⚠️ 行尾收口模块加载失败（{type(e).__name__}: {e}）→ 走内联规则")
        return None


_EOL_MOD = _eol_load_module()


def fold_eol(files: dict, note: str = "") -> int:
    """就地把 files 中「应属 LF」的内容做 CRLF→LF（幂等）。返回实际归一化个数。

    🔴 必须在 `_blob_sha()` / 防倒退守卫**之前**调用 —— 否则 sha 会与推送内容不符。
    ⚠️ 只改 "\r\n"；孤立 "\r"（后不跟 "\n"）不动，避免误伤特殊格式。
    """
    if not files:
        return 0
    exp = {}
    if _EOL_MOD is not None:
        try:
            exp, _how = _EOL_MOD.expected_lf(os.getcwd(), list(files))
        except Exception:       # noqa: BLE001
            exp = {}
    n = 0
    hit = []
    for k in list(files):
        want = exp.get(k)
        if want is None:
            want = _eol_expected_inline(k)
        if not want:
            continue
        c = files[k]
        if b"\r\n" in c:
            files[k] = c.replace(b"\r\n", b"\n")
            n += 1
            hit.append(k)
    if n:
        print(f"🔧 行尾收口（.gitattributes text eol=lf）：{n} 个文件 CRLF→LF{note}")
        for k in hit[:12]:
            print(f"     · {k}")
        if len(hit) > 12:
            print(f"     · …另有 {len(hit) - 12} 个")
    return n


def walk_raw():
    out = {}
    if not os.path.isdir("raw_data"):
        return out
    # 🛡️ 2026-08-14 防覆盖（主人令"防覆盖了？"）：算法产物只在家庭机 17:20 run_algorithms 跑，
    #    cloud_fetch 不产出它们。但云端 runner 工作区里常有旧版副本，walk_raw 全量推
    #    会覆盖 main 上的新版（实测 05:40 fetch 把 backtest_tdx.json 从 08-13 新版
    #    142061 行覆盖回 08-04 旧版，策略回测页数据倒退）。
    #    故此处排除算法产物，仅由 run_algorithms/本地推链维护。
    #    2026-08-14 升级：由写死集合改为「词根前缀」自动匹配，新增算法脚本产物
    #    （如 backtest_xxx / top3_track_xxx / cockpit_backtest_xxx / optimized_strategy_xxx）
    #    自动纳入排除，根除「漏把新算法产物加进排除表导致再被覆盖」的根因。
    # 🔴 2026-08-20 根因修复：v8_algo_cloud 自己就是 run_algorithms 的 runner，必须
    #    把算法产物推上去；否则 backtest_*/cockpit_backtest* 等
    #    永远停在本地旧版，策略回测/驾驶舱卡片长期 stale。通过环境变量
    #    PUSH_ALGO_RAW=1 显式开启（仅 v8_algo_cloud.yml 设置），cloud_fetch 不设置
    #    保持原有防覆盖行为。
    _ALGO_RAW_PREFIXES = (
        "backtest",          # backtest_tdx.py / backtest_comprehensive.py 等
        # 2026-09-18 主人令：cockpit_backtest 前缀随驾驶舱下线彻底删除
        "optimized_strategy",# export_optimized_strategy.py
        # 🔴 2026-10-18 主人令「完全下架」：gen_algo_track.py 随四量终极整体下架整链拆除
        #   （唯一信号源=四量，前端注入 10-06 已判死）⇒ 前缀移除。
        # "algo_track",         # gen_algo_track.py（2026-08-15 三算法追踪）
        "commodity_prices_cache",  # calc_commodity_elasticity.py westock 价格缓存（MCP 预抓取）
    )
    push_algo_raw = os.environ.get("PUSH_ALGO_RAW") == "1"
    # 🔴 2026-09-10 阿狸咪根因修复（主人令「全面审计瘦身·千万别删错」）：
    #   原实现 os.walk("raw_data") 全量遍历，只排除「算法产物词根」+ _PROTECTED_RAW，
    #   对【运行时缓存 / 写前备份 / 临时件】零排除。而本函数走 GitHub Git Data API
    #   （blobs/trees/commits）创建提交 —— **完全绕开 .gitignore**。
    #   实测后果（09-01→09-10 仓库 +111MB 的主要来源）：
    #     · raw_data/_rps_cache/* 461 个 / 28.5MB 回潮（08-29 已 git rm --cached 过一次）
    #     · raw_data/*.bak 15 个 / 5.3MB（fetcher 写前备份，scripts/raw_retention.py 已在归档）
    #   实证：raw_data/stock_names.json.bak 由 `v8 cn fetch: 2026-09-05 20:54` 引入本函数。
    #   此处按「目录名剪枝 + 后缀过滤」双重排除，与 .gitignore / DO_NOT_DELETE.md L63 同口径。
    #   ⚠️ 有意不排除 kline_cache：2026-09-08 主人令明确入仓（云端零网络取数，根治静默断更）。
    _SKIP_DIR_NAMES = ("__pycache__", "_rps_cache", "_tdx_cache", "_archive")
    _SKIP_SUFFIXES = (".bak", ".tmp", ".pyc", ".pyo")
    # 🐘 2026-11-26：重缓存目录默认剪枝（见 _CACHE_DIRS 段头）。剪枝发生在 walk 阶段，
    #   ⇒ 不仅「不推送」，连读盘和 sha1 计算一并省掉（208MB/轮 × 每天 6 轮）。
    _allow_cache = _cache_push_allowed()
    for root, _dirs, files in os.walk("raw_data"):
        # 就地剪枝：不进入被排除的目录（os.walk 原生支持，顺带省一遍遍历）
        _dirs[:] = [d for d in _dirs if d not in _SKIP_DIR_NAMES]
        if not _allow_cache:
            _dirs[:] = [
                d for d in _dirs
                if not _is_cache_path(
                    os.path.relpath(os.path.join(root, d), ".").replace("\\", "/"))
            ]
        for f in files:
            if f.startswith(_ALGO_RAW_PREFIXES) and not push_algo_raw:
                continue
            if f.endswith(_SKIP_SUFFIXES):
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, ".").replace("\\", "/")
            if rel in _PROTECTED_RAW:  # 🛡 审计产物保护：跳过，不进裸推队列
                continue
            with open(full, "rb") as fh:
                out[rel] = fh.read()
    return out


# 🔴 2026-12-06 主人令「一劳永逸修复」：**新鲜的字段名认不全 ⇒ 防倒退守卫失效 ⇒ 旧版盖新版**。
#   实证（raw_data/pullback_track.json）：
#     12-06 04:10 algo 链推 last_update=12-06 03:43（新鲜）
#     12-06 08:01 cn fetch 推 last_update=12-03 04:53（**倒退 3 天被放行**，因为本元组不含该字段）
#     后果：data/PULLBACK_TRACK.js 转出旧版 → 健康检查报「停滞」→ 红灯看似是红线问题，
#           实际是**数据被旧副本回滚**。同族：v8_health_check 早已在判龄时特判 last_update
#           （注释「PULLBACK_TRACK 的 update_time 陈旧、真值在 last_update」），
#           但推送侧守卫没同步 —— 两处口径不一致本身就是 bug。
#   故补 last_update / lastUpdated / generated 三个字段（均为生产者语义的「数据时刻」，
#   单调前进，不会因构建重戳误触发）。
_TS_KEYS = ("update_time", "gen_time", "calc_time", "run_time",
            "fetch_time", "snapshot_time", "last_time", "fetched_at",
            "last_update", "lastUpdated", "generated")


def _blob_sha(content: bytes) -> str:
    """按 git 规则计算 blob sha1，用于和远端 tree 里的 sha 直接比对。"""
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(content))
    h.update(content)
    return h.hexdigest()


# 🔴 2026-09-17 加固：传输层断流时远端读取是**截断**的，完整 JSON 解析必失败。
#   故用正则扫描头部字节兜底，仍能命中顶层时间戳（v8 所有 raw_data JSON 的
#   update_time 均在文件头部，截断不影响）。
_TS_RE = re.compile(
    rb'"(?:update_time|gen_time|calc_time|run_time|fetch_time|snapshot_time|last_time|fetched_at'
    rb'|last_update|lastUpdated|generated)"'
    rb'\s*:\s*"(\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2})')

def _content_ts(content: bytes):
    """从 JSON 内容里取顶层时间戳（归一为「YYYY-MM-DD HH:MM」分钟级字符串），取不到返回 None。

    🔴 2026-09-17 加固：远端守卫读取可能因传输层断流而**截断**（见 _api_get_raw）。
       完整 JSON 解析会失败，故先试 json.loads；失败再用正则扫描头部字节，
       仍能命中顶层时间戳（v8 所有 raw_data JSON 的 update_time 均在文件头部）。
    🔴 两种路径**必须归一为同一格式**（分钟级、无尾冒号），否则 guards 的
       `lts < rts` 字符串比较会因精度不一致而误判。
    """
    if not content:
        return None
    best = None
    try:
        obj = json.loads(content.decode("utf-8"))
        if isinstance(obj, dict):
            for k in _TS_KEYS:
                v = obj.get(k)
                if isinstance(v, str) and len(v) >= 16 and v[4] == "-":
                    s = v[:16].replace("T", " ").rstrip(":")  # → YYYY-MM-DD HH:MM
                    if len(s) >= 15 and s[4] == "-" and s[10] == " ":
                        if best is None or s > best:
                            best = s
    except Exception:
        pass
    if best:
        return best
    # 兜底：正则扫描（兼容截断）—— 仅扫前 1MB 字节足矣
    m = _TS_RE.search(content[:1 << 20])
    if m:
        s = m.group(1).decode("ascii").replace("T", " ")
        return s  # 已是 YYYY-MM-DD HH:MM（15 字符）
    return None


# ═══════════════════════════════════════════════════════════════════════════
# 🛡🛡 2026-12-13 事故修复（guard-fix）：防倒退守卫的两处盲区
#
#   【事故】`v8 cn fetch: 2026-12-13 09:29`（commit 54bf1eb480）用**旧版内容**覆盖 main 新版：
#     · raw_data/stock_names.json：update_time 2026-12-13 05:19:10 → 2026-12-12 03:04:44
#       （两版**字节数完全相同 2,094,450** ⇒ 推的是「同一份内容的旧时间戳版本」，本地陈旧 checkout）
#     · raw_data/gold_pool.json  ：2026-12-13 04:32:55 → 2026-12-12 10:47:32
#   旧守卫本该拦住，却有两处漏：
#   【盲区一】stock_names.json 是单行 JSON，"update_time" 在**字节 2,094,414（文件尾）**，
#     而守卫取远端只读头部 256KB ⇒ rts=None ⇒ 落到「通道通了但没读到时间戳 ⇒ 正常放行」⇒ 旧版过关。
#   【盲区二】gold_pool*.json 在 _NO_REGRESSION_GUARD 里被**整条豁免**，一个字节都不比对。
#   【修法】
#     ① 头部读不到时间戳 ⇒ **放开到 8MB 重取一次全文**再判；重取仍无戳才放行，且必须
#        记日志 + 计数（不让盲区重新变静默）；重取失败 / 重取后仍是截断前缀 ⇒ 按 guard_miss
#        （宁可不推，绝不倒退）。
#     ② 池类不再整条跳过：改用**成员集合超集判定**（远端 ⊆ 本地 ⇒ 放行；本地 ⊊ 远端 ⇒
#        倒退），集合不可比时回落 data_date（YYYY-MM-DD）—— 见 _regression_verdict。
# ═══════════════════════════════════════════════════════════════════════════
_DATE_KEYS = ("data_date", "trade_date", "dataDate")
_DATE_RE = re.compile(
    rb'"(?:data_date|trade_date|dataDate)"\s*:\s*"(\d{4})[-/](\d{1,2})[-/](\d{1,2})')


def _norm_date(v):
    """把日期归一成 YYYY-MM-DD（补零、T/斜杠统一成连字符）；无法识别返回 None。"""
    if not isinstance(v, str):
        return None
    s = v.strip().replace("T", " ").replace("/", "-")
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if not m:
        return None
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if not (1 <= mo <= 12 and 1 <= d <= 31):
        return None
    return "%04d-%02d-%02d" % (y, mo, d)


def _content_date(content: bytes):
    """从 JSON 顶层取「数据日期」data_date，归一为 YYYY-MM-DD；取不到返回 None。

    池类产物（gold_pool*.json）专用，理由见 _regression_verdict 的 12-13 事故注释。
    ⚠️ 与 _content_ts 的精度不同（本函数**日级**、_content_ts **分钟级**）——
       两者**绝不互相比较**；同一判定内只用一种口径（见 _regression_verdict）。
    """
    if not content:
        return None
    try:
        obj = json.loads(content.decode("utf-8"))
        if isinstance(obj, dict):
            for k in _DATE_KEYS:
                d = _norm_date(obj.get(k))
                if d:
                    return d
    except Exception:
        pass
    # 兜底：正则扫描头部（兼容截断；data_date 在 v8 池类产物中位于文件头部）
    m = _DATE_RE.search(content[:1 << 20])
    if m:
        return _norm_date("%s-%s-%s" % (m.group(1).decode("ascii"),
                                        m.group(2).decode("ascii"),
                                        m.group(3).decode("ascii")))
    return None


def _looks_truncated(text, expect_len=None):
    """粗判远端正文是否只是被截断的**前缀**（_blob_text(require_full=False) 断流时会返回部分字节）。

    判据：去掉尾部空白后不像 JSON/JS 收尾（`}` `]` `;`），**且**字节数比本地待推内容还短。
    用于「重取全文后仍取不到时间戳」的兜底：那种情况不能当「远端本来没时间戳」静默放行。
    """
    if not text:
        return False
    if text.rstrip().endswith(("}", "]", ";")):
        return False
    if expect_len and len(text.encode("utf-8", "replace")) >= expect_len:
        return False
    return True


_POOL_LIST_KEYS = ("stocks", "data", "members")
_POOL_ID_KEYS = ("code", "symbol", "ts_code", "stock_code")


def _pool_index(content):
    """池类产物 → {成员标识: 成员体 dict}；解析不出成员返回 None。

    取列表优先级：顶层 `stocks` → `data` → `members`。该列表可能是
      · **dict**（键=成员标识、值=成员体 —— 实测 raw_data/gold_pool.json 的
        `stocks` 就是 `{"sz_301487": {...}}`），此时 dict 键本身也当标识用；
      · **list**（每项一个成员体）。
    成员标识键优先级：`code` → `symbol` → `ts_code` → `stock_code`；都取不到则
      dict 键兜底，仍取不到就跳过该元素（按约定）。
    ⚠️ 两侧结构若不同（一侧只给键、一侧带 code），标识会互不相交 ⇒ 判定自动回落到
       data_date 比对，绝不因口径不一致而误判倒退。
    """
    if not content:
        return None
    try:
        obj = json.loads(content.decode("utf-8"))
    except Exception:
        return None
    if not isinstance(obj, dict):
        return None
    seq = None
    for k in _POOL_LIST_KEYS:
        v = obj.get(k)
        if isinstance(v, dict) and v:
            seq = list(v.items())
            break
        if isinstance(v, list) and v:
            seq = [(None, it) for it in v]
            break
    if not seq:
        return None
    idx = {}
    for key, item in seq:
        mid = None
        if isinstance(item, dict):
            for ik in _POOL_ID_KEYS:
                v = item.get(ik)
                if isinstance(v, (str, int)) and str(v).strip():
                    mid = str(v).strip()
                    break
        elif isinstance(item, str) and item.strip():
            mid = item.strip()
        if not mid and isinstance(key, str) and key.strip():
            mid = key.strip()
        if mid:
            idx[mid] = item if isinstance(item, dict) else {}
    return idx or None


def _pool_members(content):
    """池类产物 → 成员标识集合（set[str]）；解析不出成员返回 None（_pool_index 的键集）。"""
    idx = _pool_index(content)
    return set(idx) if idx else None


def _pool_last_dates(idx):
    """{成员标识: 该成员「最近一次信号日期」YYYY-MM-DD}（history 里的 max(date)，无则 first_date）。

    🔴 为什么只看**最近一次**、而不是 history 的全量日期集合：实测 gold_pool 的 history 是
       **滚动窗口**（最长 31 条、104 只恰为 30 条、全局仅 36 个交易日）⇒ 合法的新版本会裁掉
       最老的一天。若用「本地日期集合 ⊇ 远端」，正常前进也会被判倒退 ⇒ **永久自锁**。
       最新日期只增不减，滚动裁剪永远不动它，故用它做退化信号。
    """
    out = {}
    for mid, body in (idx or {}).items():
        if not isinstance(body, dict):
            continue
        best = None
        for h in (body.get("history") or []):
            if isinstance(h, dict):
                d = _norm_date(h.get("date"))
                if d and (best is None or d > best):
                    best = d
        if not best:
            best = _norm_date(body.get("first_date"))
        if best:
            out[mid] = best
    return out



def _regression_verdict(path, content, remote_sha, base_sha, pool_paths=frozenset()):
    """🛡 防倒退判定**唯一入口**（抽成模块级函数便于夹具单测：monkeypatch _blob_text 即可跑）。

    返回 (status, extra)：
      ("pass", None)                  允许推送
      ("regressed", (本地值, 远端值))  本地更旧 ⇒ 绝不覆盖远端
      ("guard_miss", None)            远端通道失败 / 重取后仍是截断前缀 ⇒ 无法核验（累计计数，超阈值中止整轮）
      ("noverify", (本地值, 原因))     远端**确实**没有可识别时间戳（已重取全文）⇒ 放行，但必须打日志计数

    🔴 池类（pool_paths）为何用「成员集合」而不是 update_time / 光看 data_date
       （2026-09-13 自锁 vs 2026-12-13 事故，两轮修订后的结论）：
       · 09-13 的豁免理由：scanner.py 侧落盘**不设顶层 update_time**，产出继承 prev 旧值 ⇒
         用 update_time 比 ⇒ 本地永远 < 远端 ⇒ 永久拒推自锁。
       · 「整条豁免」又放行了 12-13 的倒退（gold_pool update_time 12-13 04:32:55 被
         12-12 10:47:32 顶掉）。
       · 第一版改成 data_date：能拦「跨日倒退」，但 12-13 那对真实性两侧 data_date 都是
         2026-12-11 ⇒ **仍然拦不住**（日级精度不够）。
       · 现版：比对**成员集合** + 每只的**最近信号日**（池类「只增不减」是设计前提）。
         远端成员本地缺 ⇒ regressed；成员齐但某只最近信号日本地更早 ⇒ regressed（12-13 实测
         3 只：远端 2026-12-11 / 本地停在 12-04 等）；远端 ⊆ 本地且都不落后 ⇒ 放行
         （覆盖 09-13 的合法合并场景，不自锁）。data_date 只在成员解析不出时兜底。
    """
    if not remote_sha or not path.endswith((".json", ".js")):
        return ("pass", None)

    # ── 池类：**成员集合 + 每只「最近信号日」判定**（核心）→ 回落 data_date ──────
    #   🔴 2026-12-13 事故第二轮（team-lead 令）：data_date 只有日级精度，12-13 那对
    #      gold_pool 两侧 data_date 都是 2026-12-11 ⇒ 日级比对**拦不住真事故**。
    #      池类的本质约束是「只增不减」，故按成员判定（三层，从严到宽）：
    #        ① 远端成员 ∉ 本地（local 真子集 / 缺成员）⇒ **regressed**：推上去就是丢信号。
    #        ② 成员齐了，但某只的**最近信号日** 本地 < 远端 ⇒ **regressed**：说明远端已有更新
    #           的信号记录，本地是陈旧副本（12-13 实测：3 只 远端 2026-12-11 / 本地停在 12-04 等）。
    #        ③ 远端 ⊆ 本地且每只都不落后 ⇒ **pass**：这正是 2026-09-13 那条豁免要保护的正经
    #           合并场景（scanner 不写 update_time ⇒ update_time 继承旧值 ⇒ 比 update_time 会自锁）。
    #      ⚠️ 只比「最近信号日」而不比 history 全量日期集合：history 是滚动窗口（实测最长 31 条
    #         / 104 只恰为 30 条），合法新版本会裁掉最老一天 ⇒ 全量集合判据会永久自锁。
    #      成员/日期都解析不出 ⇒ 回落 data_date；再不行 ⇒ 放行但记 noverify（不静默）。
    if path in pool_paths:
        lidx = _pool_index(content)
        # 远端必须**拿全**（池类 3MB 级）：一次 8MB 上限读；截断 ⇒ guard_miss，不许当「无法解析」放行
        rtext, _chan = _blob_text(base_sha, path, remote_sha, max_bytes=8 * 1024 * 1024,
                                  local_size=len(content))
        if not rtext:
            return ("guard_miss", None)          # 读不到 ≠ 无法解析（沿用既有语义：宁可不推）
        if _looks_truncated(rtext, None):        # 池类 JSON 必然以 } 收尾 ⇒ 不闭合即截断
            return ("guard_miss", None)
        ridx = _pool_index(rtext.encode("utf-8"))
        if lidx and ridx:
            lset, rset = set(lidx), set(ridx)
            missing = rset - lset                # ① 远端有、本地没有 ⇒ 丢成员
            if missing:
                return ("regressed", ("成员%d只" % len(lset),
                                      "成员%d只（缺 %d 只）" % (len(rset), len(missing))))
            llast, rlast = _pool_last_dates(lidx), _pool_last_dates(ridx)
            stale = sorted(c for c, d in rlast.items() if llast.get(c) and llast[c] < d)   # ②
            if stale:
                return ("regressed",
                        ("最新信号日 %s" % max(llast[c] for c in stale),
                         "最新信号日 %s（%d 只更靠后）" % (max(rlast[c] for c in stale),
                                                          len(stale))))
            if lset == rset:
                # 集合完全相等（无缺、无落后）⇒ 再借 data_date 兜一层（捕捉跨日倒退而不动成员）
                ldd = _content_date(content)
                rdd = _content_date(rtext.encode("utf-8"))
                if ldd and rdd and ldd < rdd:
                    return ("regressed", (ldd, rdd))
            return ("pass", None)                # ③ 超集且不落后 ⇒ 合法合并，放行
        # 成员解析不出 ⇒ 回落 data_date
        ldd = _content_date(content)
        rdd = _content_date(rtext.encode("utf-8"))
        if ldd and rdd:
            if ldd < rdd:
                return ("regressed", (ldd, rdd))
            return ("pass", None)
        # 成员与日期都核不出 ⇒ 可用性优先放行，但必须留痕（不静默）
        return ("noverify", (ldd or "-", "池类成员集合/日期均无法核验"))

    # ── 普通产物：update_time / last_update 等分钟级时间戳 ────────────────────
    lts = _content_ts(content)
    if not lts:
        return ("pass", None)
    # 🛡 2026-09-17：取远端时间戳走 contents?ref= raw 通道，只读头部 256KB
    #   （绕开 ~1.2MB 传输墙）。旧实现 GET /git/blobs/{sha} 在 1.2MB 级必现
    #   IncompleteRead ⇒ 488s 无进展 ⇒ 看门狗强退 ⇒ 整批零推送。
    rtext, _chan = _blob_text(base_sha, path, remote_sha, max_bytes=256 * 1024)
    if not rtext:
        # 🔴🔴 通道**本身**失败（raw + base64 双通道皆不可用）≠「本地更新」。
        #   此时若静默放行，等于用 checkout 时刻的旧内容覆盖远端新版 ——
        #   正是 08-09 大范围数据回退故障的成因。故累计计数，超阈值中止整轮。
        return ("guard_miss", None)
    rts = _content_ts(rtext.encode("utf-8"))
    if not rts:
        # 🛡🛡 2026-12-13 事故修复：时间戳可能在**文件尾部**（stock_names.json 在字节 2,094,414，
        #   头部 256KB 里只有 data 数组）⇒ 必须放开到 8MB **重取一次全文**再判，
        #   绝不因为「头部没读到」就当「远端没有时间戳」放行。
        #   不传 require_full=True：那是给「取全文改写再上传」用的严格模式，这里只需覆盖到尾部。
        rtext2, _chan2 = _blob_text(base_sha, path, remote_sha,
                                    max_bytes=8 * 1024 * 1024,
                                    local_size=len(content))
        if not rtext2:
            return ("guard_miss", None)      # 网络失败 ≠ 远端无时间戳（同上述 08-09 成因）
        rts = _content_ts(rtext2.encode("utf-8"))
        if not rts:
            if _looks_truncated(rtext2, len(content)):
                # 重取后仍是截断前缀（没吃到文件尾）⇒ 不敢放行
                return ("guard_miss", None)
            # 全文已取到、确实没有可识别时间戳 ⇒ 保持原语义放行，但**必须记日志计数**
            return ("noverify", (lts, "远端无时间戳，已重取全文"))
    if lts < rts:
        return ("regressed", (lts, rts))
    return ("pass", None)



def walk_extra():
    """额外推送文件（不在 raw_data/，但由算法脚本直接写 data/）。

    2026-08-10 补入：final_recommend / strategy_four_volume_60m /
    export_optimized_strategy 等脚本直接写 data/*.js 或 raw_data/*.json，
    需在此注册才能被 api_push 推送到 main。
    """
    out = {}
    extra = [
        # 🔴 2026-10-18 主人令「完全下架」：四量终极两产物随策略下架删除，登记移除。
        # "data/FOUR_VOLUME.js",          # 四量终极日线版（2026-10-18 移除）
        # "data/FOUR_VOLUME_60M.js",      # 四量终极60min版（2026-10-18 移除）
        "data/STOCK_STOP_DATA.js",      # ATR止损止盈（gen_stock_stop 产出）
        # ── 2026-08-10 补入：之前缺失导致这些文件永远不刷新 ──
        "data/FINAL_RECOMMEND_DATA.js", # 跨策略共振 Top3（final_recommend.py 产出）
        # ── 2026-08-17 补入：商品涨价弹性榜（calc_commodity_elasticity.py 产出）──
        # 之前未注册，导致国内期货 LC/SA 数据永远不显示；现加入云端自动跑 + 推送
        "data/COMMODITY_ELASTICITY.js",
        # ── 2026-08-19 补入：H 反推短线买点 + 跟踪（auto_run_dn_algorithm / track_h_auto_buy） ──
        # 之前仅手动 commit，未注册到 api_push 队列 → 每天盘后算法链跑完也不上传。
        # 🔴 2026-10-18 主人令：H 反推两条已摘链（ORDER/STAGES 成对，前端零消费仍日产=纯浪费）
        #   ⇒ 当日候选产物登记一并移除（auto_run_dn_algorithm.py 已删）。
        # "data/H_AUTO_BUY.js",           # 反推算法当日候选（脱离 PDF OCR）
        # ── 🆕 2026-09-11 补入：全算法回测汇总（gen_backtest_all_algos.py 产出）──
        #   本文件不在 update_v8.py 的 raw→js 映射表内（由脚本自己直接写 data/），
        #   按本函数约定「需在此注册才能被 api_push 推到 main」。
        "data/BACKTEST_ALL_ALGOS.js",
        # 🗑 2026-09-20 摘除登记（阿狸咪的工程师）：原登记项 "data/ALGO_BACKTEST_COMPARE.js"。
        #   该产物由 scripts/algo_backtest_compare.py 直写 data/，2026-09-13 因「强势突破」回测源
        #   而登记上传；现随该模块**全站删除**一并退役，理由（已实证）：
        #     ① 其唯一消费卡「两套算法回测对比」属主人 2026-09-02 明令删除的模块；
        #     ② CDP 真浏览器实测（2026-09-20）：切到「暂未上架」后 ul-pane 数 = 0，
        #        ulPaneStrong 非元素 ⇒ 该卡**全站零生效路径**，产物无人可见；
        #     ③ 生成脚本已同步从算法链 E 批摘除（algorithms/run_algorithms.py ORDER + STAGES）。
        #   ⚠️ 不得再登记回本表；如日后恢复该卡，须先恢复前端渲染（主人令）再一并恢复生产与上传。
        # 🔴 2026-10-18 主人令：H 反推两条摘链 ⇒ 累计胜率产物登记移除（track_h_auto_buy.py 已删）。
        # "data/H_AUTO_BUY_TRACK.js",     # 反推算法累计胜率（每日跟踪 T+1/T+3/T+5/T+10）
        # 🧹 2026-09-15：data/LHB_7D.js 已随「无生产者 + 前端零引用」一并退役删除，
        #   故此处不再登记（原 2026-08-20 登记项作废）。
        # 🆕 2026-09-13 主人令「PE/PB 方案 A 落地」：中信 PE 极值温度计双卡产物。
        #   gen_citic_pe.py 直写 data/（不经 update_v8 的 raw→js 映射表）⇒ 必须在此登记。
        #   🔴 不登记 = **降级路径半边修复**：PUSH_FILES 模式（workflow 用 git status 收集
        #      变更）能推到它们，但「清单不可得」时的全量回退
        #      （walk_raw + walk_extra）推不到 ⇒ CITIC 永不刷新。
        "data/CITIC_PE_THERMO.js",      # 中信证券 PE 极值温度计（含分位/极值判定）
        "data/CITIC_PE_BACKTEST.js",    # 中信证券 PE 分位分层历史回测
        # 🗑 2026-12-07 小九：data/CASHFLOW_QUALITY.js 摘除本清单。
        #   该榜随 2026-11-30 主人令退役（v8_health_check._RETIRED_FILES 已放行），
        #   但本文件两处（walk_extra + _EXTRA_FILES）仍登记它 ⇒ 旧副本能被回推、
        #   且 ?v 继续重写 ⇒ 线上出现「11-23 的旧内容 + 体检报 ok」的假新鲜。
        #   退役产物应在 _RETIRED_ARTIFACTS 里被拒回推，而非留在推送白名单里。
        # "data/CASHFLOW_QUALITY.js",
        # optimized_strategy.json 在 raw_data/，由 walk_raw() 按算法产物前缀自动排除（不推送，免覆盖）
    ]
    for rel in extra:
        if os.path.isfile(rel):
            with open(rel, "rb") as fh:
                out[rel] = fh.read()
    return out


# ── 2026-08-15 根治「cn 单独推送 5 个 extra 文件后 ?v 失配」────────────────
# 根因：api_push_raw 经 Git Database API 推送 data/FOUR_VOLUME.js 等 5 个
# extra 文件，但从不更新 index.html 的 ?v；新内容上线后，直到 reconcile
# workflow 跑（最多 ~15min 窗口）?v 一直指向旧哈希 → CDN/浏览器吐旧副本。
# 修复：cn 推送这 5 个文件的同时，在本提交内原子更新 index.html 对应 ?v，
# 使 ?v 与本次推送内容严格一致，彻底消除该窗口。
# 说明：无论 build / cn / 盘后算法链谁推送 data，reconcile workflow 仍是
# 全局自愈兜底；此处只是把「最高频的 cn extra 推送」做成零窗口。
_EXTRA_FILES = (
    # 🔴 2026-10-18 主人令「完全下架」：四量两产物 + H 反推两产物随摘链删除，?v 重写集同步摘除。
    # "data/FOUR_VOLUME.js",
    # "data/FOUR_VOLUME_60M.js",
    # "data/H_AUTO_BUY.js",
    # "data/H_AUTO_BUY_TRACK.js",
    "data/STOCK_STOP_DATA.js",
    "data/FINAL_RECOMMEND_DATA.js",
    # 🧹 2026-09-15：data/LHB_7D.js 已退役删除（同上方 extra 段说明），?v 重写集一并摘除。
    # 2026-08-19：路径概率预测卡（艾略特+江恩+缠论+形态匹配）注册到 ?v 重写集
    "data/INDEX_HISTORY.js",
    # 2026-08-19：板块推荐框架（宏观+板块RS+资金流+周期融合）注册到 ?v 重写集
    "data/MARKET_REGIME.js",
    "data/SECTOR_RECOMMENDATION.js",
    # 🆕 2026-09-13 主人令（PE/PB 方案 A）：中信 PE 双卡注册进 ?v 重写集。
    #   不登记 ⇒ api_push 推了新内容但 index.html 的 ?v 仍指旧哈希 ⇒ CDN/浏览器
    #   吐旧副本，最长撑到 reconcile workflow 跑（~15min 窗口）。
    "data/CITIC_PE_THERMO.js",
    "data/CITIC_PE_BACKTEST.js",
    # 🗑 2026-12-07 小九：现金流质量榜已退役，从 ?v 重写集摘除（同 walk_extra 同批）。
    #   留在本清单 ⇒ 推旧内容时仍改 index.html 的 ?v，制造「看着新其实旧」的错觉。
    # "data/CASHFLOW_QUALITY.js",
    # 🛡 2026-08-19 阿狸咪根治孤儿：data/MACRO.js 删除（前端 render 0 处引用 window.MACRO）—节省空间+Actions分钟
)
_RE_V = re.compile(r'([\'"])(data/[A-Za-z0-9_]+\.js)(?:\?[^"\'>\s]+)?([\'"])')


# ✅✅ 2026-09-24 17:4x 小九**恢复为权威口径**（原 2026-09-10「已废除」标记作废）
#   —— 主人报「主站转半天打不开」（可用性 P0），根因即「?v 用 unix 秒令牌 ⇒ 每次构建全站 URL 翻新
#      ⇒ 浏览器缓存命中率恒为 0 ⇒ 每次访问跨境全量重下 10MB+」（实测首页 TTFB 16s / 总计 33s，
#      带 --compressed 仅 2.8s）。详细论证见 update_v8._data_file_update_time 顶部注释。
#   现口径 = **中性化内容哈希**（剔除 republish_time 后 sha1[:10]），内容不变则 URL 不变。
#   🔴 同族矩阵（改本口径必须三处同改，禁只改一处）：
#     ① update_v8._data_file_update_time / _neutral_content_sha1  —— 构建期生成
#     ② 本文件的 _stamp_remote_index_v（下方）                      —— 推送期生成
#     ③ v8_build_deploy.yml「提交前核验」步                          —— 门禁判据
def _neutral_sha(content: bytes) -> str:
    """与 update_v8._rewrite / reconcile_cache_busters 完全一致的中性化哈希：
    先剔除 republish_time 的构建时间戳（非数据本体），再取 sha1 前 10 位。"""
    try:
        text = content.decode("utf-8")
    except Exception:
        text = content.decode("utf-8", "replace")
    neutral = re.sub(r'"republish_time"\s*:\s*"[^"]*"', '"republish_time":""', text)
    return hashlib.sha1(neutral.encode("utf-8")).hexdigest()[:10]


def _stamp_index_v(index_text: str, changed: dict) -> tuple:
    """对 index.html 文本，为 changed 中每个 data/X.js 用其新内容重算 ?v 并替换。
    changed: { "data/FOUR_VOLUME.js": b"..." }。
    返回 (new_text, changed_bool)。空内容(未就绪)不写空 ?v，保留原 ?v 等下次对齐。
    """
    def repl(m):
        q1, src, q2 = m.group(1), m.group(2), m.group(3)
        if src in changed:
            data = changed[src]
            if not data.strip():
                return m.group(0)
            return f"{q1}{src}?v={_neutral_sha(data)}{q2}"
        return m.group(0)
    new = _RE_V.sub(repl, index_text)
    return new, new != index_text

def _stamp_remote_index_v(changed: dict, commit_ref: str):
    """取**远端** index.html 正文（raw 通道，绕开 Contents API 的 1MB 截断），
    对 changed 中每个 data/*.js 写入**单调部署令牌**（unix 秒）后就地提交；
    返回新 blob sha（无需改动返回 None）。

    🔴 基准必须是**远端正文**（commit_ref），绝不允许使用本地副本：本地是 checkout 快照，
       直接上传会以「最新 main」为 base_tree 静默覆盖他人的前端改动（见 _SKIP_LOCAL_PUSH）。

    🔴 ?v 口径 = **中性化内容哈希**（`_neutral_sha`，sha1 前 10 位），与
       update_v8._neutral_content_sha1 逐字节同源。口径于 2026-09-24 17:4x 恢复
       （原 2026-09-10 的「unix 秒令牌」口径因造成「全站 URL 每轮翻新 ⇒ 浏览器缓存全失效
       ⇒ 主站转半天打不开」而被推翻，论证见 update_v8._data_file_update_time 顶部注释）。
       ⇒ 只有**本次真正变更**的文件其 ?v 才变；未变更文件保持原 ?v，浏览器缓存命中。
       ⚠️ 不要再按「十六进制形态 = 回潮」判断 —— build_deploy 的门禁已同步改为**真比对**，
          因为 unix 秒令牌本身也全由 [0-9] 组成、与 hex 形态不可区分。

    🔴 旧实现为何必须换掉（2026-09-20 实测）：旧代码走 `GET /contents/index.html` 取正文，
       而 index.html 现为 1.36MB > Contents API 的 1MB 上限 ⇒ 返回 encoding="none" +
       content=""（**键存在、值为空串**）⇒ base64 解出空串 ⇒ _stamp_index_v("") 恒无改动
       ⇒ 打印「ℹ️ index.html ?v 已一致，无需改动」。**这是假成功**：既没对齐，也没说明
       取不到正文。新实现改走 _blob_text（contents?ref= + raw，与守卫时间戳同一通道），
       取不到正文时**显式告警**，绝不谎报「已一致」。
    """
    # 🔴 2026-09-22：取全文必须走 require_full（字节数对齐 + 尾部闭合），
    #   否则「截断读当成功」会把 main 上的 index.html 写成截断前缀（两次事故根因）。
    idx_text, _chan = _blob_text(commit_ref, "index.html", None,
                                 max_bytes=8 * 1024 * 1024, require_full=True)
    if not idx_text:
        print("  ⚠️ 取远端 index.html 完整正文失败（截断/双通道皆不可用）→ ?v 交由 reconcile 自愈")
        return None
    if not idx_text.rstrip().endswith("</html>"):
        print("  🚨 取到的远端 index.html 末尾未闭合（截断件）→ **拒绝改写**，?v 交由 reconcile 自愈")
        return None
    # 🔴 2026-09-24：按**每个文件自己的新内容**算 ?v（不再是一枚全站共享的 unix 令牌）。
    #   仅当该文件在 changed 内才改写 ⇒ 未变更文件的 URL 保持不变 ⇒ 缓存命中。
    # 🛡 纵深防御：空内容（未就绪）不写空 ?v，保留原值等下一步对齐（原 _stamp_index_v 同纪律）。
    # 🔴 2026-09-24：正则含小写 —— 线上实测 index.html 有 2 个真实引用的**小写**文件名
    #   （data/maharo_insights.js / data/maharo_macro.js），旧 `[A-Z0-9_]+` 漏掉它们
    #   ⇒ 其 ?v 永不重写 ⇒ 内容更新而 URL 恒定 ⇒ 前端永久吐旧副本。
    #   （详见 update_v8 同族注释；四处同改：本处 · _RE_V · update_v8.pat · build_deploy 核验步。）
    _pat = re.compile(r'([\'"])(data/[A-Za-z0-9_]+\.js)(?:\?v=[0-9A-Za-z]+)?([\'"])')

    def _repl(m):
        src = m.group(2)
        if src in changed:
            data = changed[src]
            if not data or not data.strip():
                return m.group(0)
            return f"{m.group(1)}{src}?v={_neutral_sha(data)}{m.group(3)}"
        return m.group(0)

    new_idx = _pat.sub(_repl, idx_text)
    if new_idx == idx_text:
        print("  ℹ️ index.html 无需改动（本次变更文件不在 ?v 重写集内）")
        return None
    # 🛡 纵深防御：上传前最后一道 —— 改写不得破坏尾部闭合，且字节数不得缩水
    if not new_idx.rstrip().endswith("</html>") or len(new_idx) < len(idx_text):
        print("  🚨 改写后 index.html 尾部未闭合或字节数缩水 → **拒绝上传**，?v 交由 reconcile 自愈")
        return None
    ib = api("POST", f"/repos/{REPO}/git/blobs",
             {"content": base64.b64encode(new_idx.encode("utf-8")).decode(),
              "encoding": "base64"})
    if "__error__" in ib or "sha" not in ib:
        print("  ⚠️ index.html blob 上传失败，?v 将交由 reconcile 自愈")
        return None
    print(f"  🔄 index.html ?v 已按内容哈希重写（{len(changed)} 个文件，未变更文件 URL 保持不变）")
    return ib["sha"]
def _local_tree_paths(base_sha, want_prefixes):
    """用本地 git ls-tree 直接取「受管路径 → blob sha」，**零网络请求**。

    🔴 2026-09-12 一劳永逸修复（P0·小九机链推不出去）——这是最终方案，理由：

      原实现：单次 `GET /git/trees/{sha}?recursive=1`（全仓 3913 文件 ≈1.24MB）→
              跨境必 IncompleteRead ×3 → 拒绝推送 → 整夜白跑（小九机 #1772/#1773 实证）。

      我曾试「分层 BFS + 剪枝」：单次响应降到 41KB，但实测**必须把
      raw_data/kline_cache 排除**才能降下来，而该目录有 3119 个文件、742.6KB
      单层响应（扁平目录、GitHub tree API 不支持分页）。一旦排除它，
      existing 就缺 3119 条 ⇒ 防倒退守卫对 K 线缓存完全失效
      （正是 08-09 大范围数据回退的老路，比崩溃更危险）。

      **真正的事实**：本脚本运行在 runner / 小九机的工作区里，那里本来就有一份
      完整 git 仓库，`git ls-tree -r <sha> -- raw_data/ data/` 一条本地命令就能拿到
      全部 3474 条受管路径的 sha —— 零网络、零截断、零重试、毫秒级。
      用 Git API 去枚举「本地已有的东西」从一开始就是错误路线。

    返回 (mapping, ok)；ok=False 表示本地也拿不到（调用方须拒绝裸推）。
    """
    # 仓库目录解析：环境变量 > 脚本所在目录 > cwd > 逐级向上找 .git
    # （加固原因：不能假定脚本一定就在仓库根，实测在仓库外跑会静默返回空）
    cands = []
    _env = os.environ.get("V8_REPO_DIR", "").strip()
    if _env:
        cands.append(_env)
    cands.append(os.path.dirname(os.path.abspath(__file__)))
    cands.append(os.getcwd())
    repo_dir = None
    for c in cands:
        if c and os.path.isdir(os.path.join(c, ".git")):
            repo_dir = c
            break
    if repo_dir is None:
        print(f"  ⚠️ 未找到 git 仓库根（候选: {cands}），本地 ls-tree 不可用")
        return {}, False
    out = {}
    for pre in want_prefixes:
        args = ["git", "ls-tree", "-r", base_sha]
        if pre:
            args += ["--", pre]
        try:
            r = subprocess.run(args, cwd=repo_dir, capture_output=True,
                               text=True, timeout=180)
        except Exception as e:
            print(f"  ⚠️ git ls-tree {pre or '*'} 异常: {e}")
            continue
        if r.returncode != 0:
            print(f"  ⚠️ git ls-tree {pre or '*'} 失败: {r.stderr.strip()[:200]}")
            continue
        for ln in r.stdout.splitlines():
            try:
                meta, path = ln.split("\t", 1)
                mode, typ, sha = meta.split()
            except ValueError:
                continue
            if typ == "blob":
                out[path] = sha
    return out, bool(out)


def _remote_tree_paths(base_tree, want_prefixes):
    """兜底：本地 git 不可用时，分层 BFS 枚举远端 tree（单次响应 ≤41KB）。

    ⚠️ 已知局限：为避免 742.6KB 的 raw_data/kline_cache 单层响应触发截断，
       本函数会把 kline_cache 等重目录剪掉 ⇒ 返回的基线**不含**这些路径。
       因此它只是本地 ls-tree 的降级预案；调用方应优先走 _local_tree_paths，
       并在本函数结果不完整时继续降级（绝不拿残缺基线当守卫）。

    ⚠️ 关键坑：tree 条目里的目录名**不带尾斜杠**（"raw_data/kline_cache" 而非
       "raw_data/kline_cache/"），因此必须用 `p == K or p.startswith(K + "/")` 判定，
       直接 startswith("xxx/") 会永远匹不中（在 algo_cloud.yml 里先踩过一次）。
    """
    SKIP = ("backup", "docs", "raw_data/kline_cache", "legacy_v6", "out",
            "tdx_formulas", ".git")

    def _skip(p):
        return any(p == k or p.startswith(k + "/") for k in SKIP)

    out = {}
    queue = [("", base_tree)]
    seen = 0
    while queue:
        prefix, sha = queue.pop(0)
        seen += 1
        if seen > 80:
            print("  ⚠️ tree 遍历层数超限（>80），判定枚举不完整")
            return out, False
        d = api("GET", f"/repos/{REPO}/git/trees/{sha}")
        if "__error__" in d or "tree" not in d:
            print(f"  ⚠️ 分层枚举中断于「{prefix or '/'}」: {d.get('__msg__') or d}")
            return out, False
        if d.get("truncated"):
            print(f"  ⚠️ 分层枚举「{prefix or '/'}」被 GitHub 截断")
            return out, False
        for e in d["tree"]:
            p = prefix + e["path"]
            if e["type"] == "tree":
                if _skip(p):
                    continue
                # 只在「该子树可能含有受管路径」时才下钻，避免无谓请求
                if not any((p + "/").startswith(k) or k.startswith(p + "/")
                           for k in want_prefixes):
                    continue
                queue.append((p + "/", e["sha"]))
            elif e["type"] == "blob":
                if not _skip(p) and p.startswith(want_prefixes):
                    out[p] = e["sha"]
    return out, True


def _local_tree_fallback(base_sha):
    """GitHub tree API 不可用（5xx/截断）时，用本地 git ls-tree 生成等价守卫基线。

    🔴 2026-09-11 补：调用点在下方 main() 里（原 P0 修复注释声明"见 _local_tree_fallback"），
      但本函数**从未被定义** —— 一旦 GitHub tree 接口抽风，此处会 NameError 直接把
      整夜算出的成果全丢掉（正是那次 P0 想避免的后果）。
      返回 {"tree": [{"path","mode","type","sha"}...]}；拿不到返回 None（调用方会拒绝裸推）。
    """
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    for cmd in (["git", "ls-tree", "-r", base_sha],):
        try:
            r = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True, timeout=180)
        except Exception:
            continue
        if r.returncode != 0 or not r.stdout.strip():
            continue
        tree = []
        for ln in r.stdout.splitlines():
            try:
                meta, path = ln.split("\t", 1)
                mode, typ, sha = meta.split()
            except ValueError:
                continue
            tree.append({"path": path, "mode": mode, "type": typ, "sha": sha})
        if tree:
            return {"tree": tree}
    return None


def main():
    # 🛡 2026-09-17：心跳看门狗。无进展超 PUSH_IDLE_LIMIT_SEC 即强退，
    #   绝不让「唯一推送」单步堵死整条算法链（#1883 僵尸事件根治）。
    _start_watchdog()

    # 2026-08-22 来源驱动增量推送（主人令升级）：支持 PUSH_FILES 环境变量（逗号分隔相对路径）。
    #   - 有 PUSH_FILES：只处理清单内文件（workflow 用 git status 收集"本次 changed"，聚焦且不漏）；
    #   - 无 PUSH_FILES：回退全量 walk_raw + walk_extra（兼容旧调用/本地手动跑）。
    # 两种模式都只把「变更集」提交进 tree（base_tree 增量），单次请求大小与仓库规模解耦，
    # 彻底绕开 Git Trees API 的 "input too large" 422。
    # 🛡 累计数据守卫（主人令）：history/ 与 *_history.json 等时间序列为「只增不改」数据——
    #   ① 任何模式都不从 tree 中删除（base_tree 继承未列出路径，天然保留）；
    #   ② 防倒退时间戳守卫（下方 existing 比对）保证绝不覆盖远端更新版本。
    push_files_env = os.environ.get("PUSH_FILES", "").strip()
    if push_files_env:
        files = {}
        _missing = []
        for _rel in [p.strip() for p in push_files_env.split(",") if p.strip()]:
            if _rel in _PROTECTED_RAW:  # 🛡 审计产物保护：绝不裸推
                print(f"  🛡 跳过审计产物（不进 api_push 队列）: {_rel}")
            if _rel in _SKIP_LOCAL_PUSH:
                # 🛡 防覆盖：index.html 只从远端正文重算 ?v，绝不推本地字节（见 _SKIP_LOCAL_PUSH 取证）
                print(f"  🛡 防覆盖：{_rel} 不从本地推（其 ?v 由远端正文就地重算）")
                continue
            if _is_cache_path(_rel) and not _cache_push_allowed():
                # 🐘 2026-11-26：清单通道同样拦住重缓存（workflow 用 git status 收集 changed 时
                #    会把 kline_cache 的 682 个「仅 mtime 变」文件带进来）
                print(f"  🐘 缓存闸门：{_rel} 不在本批推送面（需 V8_ALLOW_CACHE_PUSH=1）")
                continue
            if _is_retired(_rel):
                # 🗑 2026-09-21 防回推：该产物已随主人令退役，本地残留副本不得复活它
                print(f"  🗑 防回推：{_rel} 属已退役产物，跳过（本地副本不复活）")
                continue
            if os.path.isfile(_rel):
                with open(_rel, "rb") as _fh:
                    files[_rel] = _fh.read()
            else:
                _missing.append(_rel)
        if _missing:
            print(f"⚠️ 清单中 {len(_missing)} 个文件不存在（跳过）: {_missing[:10]}")
    else:
        files = walk_raw()
        files.update(walk_extra())
        # 🛡 防覆盖：全量收集路径同样绝不让本地 index.html 入队（与 PUSH_FILES 分支同一道护栏）
        for _p in list(files):
            if _p in _SKIP_LOCAL_PUSH:
                print(f"  🛡 防覆盖：{_p} 不从本地推（其 ?v 由远端正文就地重算）")
                files.pop(_p)
        # 🗑 2026-09-21 防回推：全量路径同样剔除已退役产物（与 PUSH_FILES 分支同一道护栏）
        _retired_hit = [_p for _p in list(files) if _is_retired(_p)]
        for _p in _retired_hit:
            files.pop(_p)
        if _retired_hit:
            print(f"  🗑 防回推：剔除 {len(_retired_hit)} 个已退役产物，不复活：{sorted(_retired_hit)[:5]} ...")
    # 🛡 2026-09-20 推边界行尾收口（见上方 fold_eol 注释）：必须在 _blob_sha/守卫之前
    fold_eol(files)

    if not files:
        print("ℹ️ 无文件可推送，跳过"); sys.exit(0)
    print(f"待推送文件: 收集 {len(files)} 个 -> {sorted(files)[:5]} ...")

    # 现有 main 树里的 raw_data 子树（及额外文件）的 blob sha，用于变更检测
    ref = api("GET", f"/repos/{REPO}/git/refs/heads/main")
    if "__error__" in ref:
        print("❌ 获取 main ref 失败:", ref.get("__msg__")); sys.exit(1)
    base_sha = ref["object"]["sha"]
    cmt = api("GET", f"/repos/{REPO}/git/commits/{base_sha}")
    # 2026-08-11 修复（159 轮看门狗）：原来直接 cmt["tree"]["sha"]，网络异常时 api()
    # 返回 {"__error__":...} → KeyError 未捕获 → traceback 崩溃，整批文件全丢
    # （与 157 轮 IncompleteRead 同类：单点网络抖动毁掉全批推送）。
    if "__error__" in cmt or "tree" not in cmt:
        print("❌ 获取 base commit 失败:", cmt.get("__msg__")); sys.exit(1)
    base_tree = cmt["tree"]["sha"]
    existing = {}
    # 🔴 2026-09-12 一劳永逸修复（P0·小九机链推不出去）：
    #   原实现单次 `?recursive=1`（全仓 3913 文件 ≈1.24MB）→ 跨境必 IncompleteRead
    #   ×3 → 走兜底或直接拒绝 → 每跑一轮盘后就在这白跑一次。
    #   现改为「本地 git ls-tree 优先（零网络，3474 条一次拿全，含 kline_cache 3119 条）
    #          → 本地不可用才退分层 API 枚举（41KB）」，语义与原实现完全等价。
    _GUARD_PREFIXES = ("raw_data/", "data/")
    existing, _ok = _local_tree_paths(base_sha, _GUARD_PREFIXES)
    if _ok:
        print(f"🛡 守卫基线（本地 git ls-tree，零网络）：{len(existing)} 个受管路径")
    else:
        print("⚠️ 本地 ls-tree 不可用 → 退分层 API 枚举作守卫基线")
        existing, _ok2 = _remote_tree_paths(base_tree, _GUARD_PREFIXES)
        if not _ok2 or not existing:
            print("⚠️ 分层 API 枚举亦未完整 → 退本地全量 ls-tree（不带前缀）")
            existing, _ok3 = _local_tree_paths(base_sha, ())
            if not _ok3:
                print("❌ 守卫基线三种取法全失败，拒绝裸推")
                sys.exit(1)
    # 2026-08-11 修复（159 轮看门狗）·数据回退隐患根治：
    # existing 是「防倒退守卫」的唯一基线。原代码用 tfull.get("tree", []) 兜底，
    # 一旦这次 GET 失败或被 GitHub 截断，existing 会静默变成空/残缺 →
    # 所有本地文件都被判为「远端没有」→ 守卫完全失效 → 用 checkout 时刻的旧内容
    # 覆盖远端更新版本，正是 08-09 大范围数据回退故障的成因。
    # 守卫基线不完整时必须中止，绝不能「无守卫裸推」。
    if not existing:
        print("❌ 守卫基线为空，拒绝裸推")
        sys.exit(1)

    # 上传 blobs（幂等：内容相同则 sha 相同）
    # 2026-08-04：GitHub blob API 对较大文件偶发 HTTP 400 "malformed request"（08-03 stock_names.json
    # 325KB 命中，导致整次推送 sys.exit(1)、全部数据不落地）。加 3 次指数退避重试；仍失败则跳过该文件
    # 而不是整体退出——保证其余数十个数据文件能正常上线。
    import time as _t
    # ═══════════════════════════════════════════════════════════════════════
    # 🛡🛡 2026-09-23 一劳永逸（阿狸咪的工程师 · 主人令「今晚算法链你盯」）
    #   【症状】run #35847153922（09-23 18:09 CST）step14「唯一推送」卡满 20 分钟
    #     被 job 级 timeout-minutes 硬杀 ⇒ tree/commit 从未创建 ⇒ **整拨
    #     data/raw_data 零推送**（step15 推 index.html / step16 机器校验双双
    #     skipped）。同段日志里候选池行情 6 个批次全 RemoteDisconnected
    #     ⇒ 同一时刻 runner 跨境网络劣化。
    #   【根因·源码实测】本步是**串行**推送：每个文件 2 次网络往返
    #     （GET contents?ref= 取远端时间戳做防倒退比对 + POST /git/blobs），
    #     变更面 = data/*.js + raw_data（本仓 173 个）里的数十个文件；
    #     跨境慢网下单请求 30-60s ⇒ 总时长 O(n) 线性膨胀、无上限，
    #     而 n 与网络延迟相乘必然撞穿 20 分钟。
    #   【为何 480s 心跳看门狗没拦住】旧实现每个文件处理完都调 _beat()
    #     ⇒ 「文件级有进展」永远成立 ⇒ 看门狗只在**单文件**卡 >480s 时才触发；
    #     本次是「总量问题」而非「单点挂死」，故形同虚设。
    #   【修法·两件】
    #     ① **并发化**：per-file 处理（防倒退比对 + blob 上传）放进线程池
    #        （PUSH_CONCURRENCY，默认 6），O(n) → O(n/并发)，把 60 分钟压到
    #        个位数分钟；tree/commit/PATCH ref 仍严格串行（有前后依赖）。
    #     ② **总时长软闸**：耗时超 PUSH_SOFT_DEADLINE_SEC（默认 720s）即停止
    #        接收剩余文件、用**已完成部分**提交 —— 「部分落地 + 明确报失败」
    #        远优于「被硬杀 ⇒ 零落地 + 假绿」。退出码 9 让 run 失败并释放并发组，
    #        下轮派发自动续推（与既有设计一致，绝不静默 exit 0）。
    #   【线程安全】_push_one() 只做网络 I/O 并**返回结果**，绝不写共享状态；
    #     所有 new_entries / regressed / failed_paths / _guard_miss 累加都在主线程的
    #     as_completed 循环里做 ⇒ 无需锁。_beat() 同样只在主线程调用，
    #     使「全部线程都卡住」时主线程不再刷新心跳 ⇒ 看门狗恢复应有作用。
    # ═══════════════════════════════════════════════════════════════════════
    # 🛡 2026-09-13 一劳永逸：**累积继承型池类产物**豁免防倒退守卫。
    #   金股池由两条链写同一份 out/gold_pool.json，其 scanner.py 侧落盘
    #   从不设置顶层 update_time ⇒ 产出继承 prev 旧值 ⇒ 守卫判 lts < rts ⇒
    #   永久拒推自锁（远端越新越推不动）。
    #   ⚠️ 只豁免「成员单调累积、以磁盘 prev 为输入、覆盖不丢信号」的池类产物；
    #      lhb_history.json 等 **append 型不在豁免内**（本地更短时覆盖会真丢数据）。
    _NO_REGRESSION_GUARD = {
        "raw_data/gold_pool.json",
        "raw_data/gold_pool_stocks.json",
    }
    _PUSH_CONC = max(1, int(os.environ.get("PUSH_CONCURRENCY", "6")))
    _SOFT_DEADLINE = float(os.environ.get("PUSH_SOFT_DEADLINE_SEC", "720"))
    _BLOB_MAX_TRY = 8
    _t0_push = _t.time()
    _start_hard_deadline(_t0_push)   # 🔴 2026-11-23 死亡旋转根治：挂钟硬闸兜底软闸盲区
    new_entries = {}
    failed_paths = []
    unchanged = 0
    regressed = []
    _guard_miss = []
    # 🛡 2026-12-13：防倒退「无法核验」清单（远端确实无时间戳 / 池类 data_date 缺一侧）。
    #   放行但绝不静默 —— 收工统计里必须看得见（见下方「未核验」）。
    _guard_noverify = []

    def _push_one(path, content):
        """单文件：防倒退守卫 + blob 上传。只读全局、只返回结果（线程安全）。

        返回 (status, path, extra)：
          unchanged / guard_miss / uploaded     -> extra = None / None / new_sha
          regressed -> extra = (local_ts, remote_ts)
          uploaded_noverify -> extra = (new_sha, (local_ts, 原因))  # 远端无时间戳、重取全文后放行并计数
          failed    -> extra = 错误码
        """
        local_sha = _blob_sha(content)
        remote_sha = existing.get(path)
        # (1) 内容完全一致：直接复用远端 sha，省一次 blob 上传
        if remote_sha and local_sha == remote_sha:
            return ("unchanged", path, None)
        # (2) 内容不同：防倒退判定，本地更旧则保留远端版本，绝不覆盖
        # 🛡🛡 2026-09-22 扩展（阿狸咪的工程师，家机实证）：`.js` 同样纳入防倒退闸。
        #   【铁证】23:03:34 `v8 cn fetch`（旧树 checkout）一笔提交改写 19 个 data/*.js，
        #     内嵌时间戳比对 22:55 版 -> 23:03 版：倒退 11 / 前进 7 / 丢戳 1
        #     （STOCK_MOMENTUM_STATE 22:55->22:23、HEALTH_CHECK 时间戳整段丢失…）。
        #     旧闸条件写死 `path.endswith(".json")` ⇒ `.js` 全被豁免 ⇒ 静默回退。
        #   【为何安全】_content_ts 只认 update_time/gen_time/calc_time/run_time/
        #     fetch_time/snapshot_time/last_time/fetched_at（不含 republish_time，故构建重戳不触发）；
        #     取不到时间戳 ⇒ 直接放行；本地更新则天然 lts>rts 放行。
        # 🛡🛡 2026-12-13 事故修复：判定逻辑整体移到模块级 _regression_verdict（可单测），
        #   两处盲区（尾部时间戳读不到 / 池类整条豁免）的修复见那里的注释。
        #   ⚠️ noverify = 「放行但没能核验」：**必须继续上传**（否则等于把该文件静默丢掉），
        #      只是把「未核验」事实随结果带出去计数、打日志。
        _noverify = None
        if remote_sha and path.endswith((".json", ".js")):
            _verdict, _vx = _regression_verdict(path, content, remote_sha, base_sha,
                                               _NO_REGRESSION_GUARD)
            if _verdict in ("regressed", "guard_miss"):
                return (_verdict, path, _vx)
            if _verdict == "noverify":
                _noverify = _vx
        # (3) blob 上传（幂等：内容相同则 sha 相同）
        # 🔴 2026-09-02 根治令（涨停热力连续多轮静默丢数据事故）：重试 3 -> 8 次，
        #   退避封顶 30s（1/2/4/8/16/30/30，总约 91s），足以跨过 GitHub 服务端 5xx
        #   抖动窗口；仅对「可重试错误」重试（5xx/429/网络类），4xx 快速失败不拖慢整轮。
        payload = {"content": base64.b64encode(content).decode(), "encoding": "base64"}
        b = None
        for attempt in range(_BLOB_MAX_TRY):
            b = api("POST", f"/repos/{REPO}/git/blobs", payload)
            if "__error__" not in b:
                break
            code = b.get("__error__")
            # 🛡 2026-11-08：403 加入可重试（限流型）—— api() 已在错误内按配额重置退避，
            #   此处兜底继续退避，确保持久限流窗口内整批文件最终落地而非整批丢。
            retryable = (code == "network"
                         or (isinstance(code, int) and (code >= 500 or code in (429, 403))))
            if not retryable:
                return ("failed", path, code)
            if attempt < _BLOB_MAX_TRY - 1:
                wait = min(2 ** attempt, 30)
                print(f"  ↻ blob 重试 {attempt + 1}/{_BLOB_MAX_TRY - 1}"
                      f"（{path}，HTTP {code}，{wait}s 后）")
                _t.sleep(wait)
        if b is None or "__error__" in b:
            return ("failed", path, (b or {}).get("__error__"))
        if _noverify is not None:
            return ("uploaded_noverify", path, (b["sha"], _noverify))
        return ("uploaded", path, b["sha"])

    from concurrent.futures import ThreadPoolExecutor, as_completed
    # 🛡 2026-11-08 全局配额守卫（小九 · mass403 一劳永逸·根因治理）：
    #   批上传前探一次 /rate_limit，若核心配额剩余低于阈值，休眠到 reset 再开工，
    #   从源头不再「连环跑榨干配额」（即 11-05/11-07 算法链整批 403 的真因）。
    try:
        _rl = api("GET", "/rate_limit")
        if isinstance(_rl, dict) and _rl.get("resources"):
            _core = _rl["resources"].get("core", {})
            _rem = _core.get("remaining")
            _reset = _core.get("reset")
            if isinstance(_rem, int) and _rem < 200 and _reset:
                _wg = max(0, int(_reset) - int(_time.time()) + 2)
                if _wg > 0:
                    _wg = min(_wg, 600)
                    print(f"⏳ 核心配额剩余 {_rem} < 200，休眠 {_wg}s 至重置后再批量上传（防 mass403）")
                    _time.sleep(_wg)
    except Exception as _ge:
        print(f"  ⚠️ 配额探测异常（忽略，继续）：{_ge}")

    print(f"🚀 并发推送启动：{len(files)} 个文件 / 并发 {_PUSH_CONC} / 软闸 {_SOFT_DEADLINE:.0f}s")
    _ex = ThreadPoolExecutor(max_workers=_PUSH_CONC)
    _futs = {_ex.submit(_push_one, _p, _c): _p for _p, _c in files.items()}
    _deadline_hit = False
    for _fut in as_completed(_futs):
        if not _deadline_hit and (_t.time() - _t0_push) > _SOFT_DEADLINE:
            _deadline_hit = True
            print("⏱ 推送已耗时 %.0fs > 软闸 %.0fs ⇒ 停止接收剩余文件、"
                  "用已完成部分提交（部分落地优于被硬杀致零落地）"
                  % (_t.time() - _t0_push, _SOFT_DEADLINE))
            _ex.shutdown(wait=False, cancel_futures=True)
            break
        try:
            _st, _p, _extra = _fut.result()
        except Exception as _e:
            failed_paths.append(_futs[_fut])
            print(f"  ⚠️ {_futs[_fut]} 处理异常：{type(_e).__name__}: {_e}")
            _beat()
            continue
        if _st == "unchanged":
            unchanged += 1
        elif _st == "regressed":
            regressed.append((_p, _extra[0], _extra[1]))
        elif _st == "guard_miss":
            _guard_miss.append(_p)
        elif _st == "uploaded_noverify":
            # 已上传，只是「没核验成」——两者都要记，别让盲区静默
            new_entries[_p] = _extra[0]
            _guard_noverify.append((_p, _extra[1]))
        elif _st == "failed":
            failed_paths.append(_p)
            print(f"  ⚠️ 跳过（{_BLOB_MAX_TRY} 次均失败，HTTP {_extra}）: {_p}")
        elif _st == "uploaded":
            new_entries[_p] = _extra
        _beat()
    if not _deadline_hit:
        _ex.shutdown(wait=False)
    # 🛡🛡 2026-12-22 配对原子性 v2（主人令「一劳永逸」治本升级；初版 08:40 只硬编码 gold_pool 一对）：
    #   背景：派生 data/*.js 由 update_v8 从同一份本地 raw 转换而来——若 raw 被防倒退
    #   拦下（或上传失败）而 data 照推 ⇒ 两层劈叉（data 比 raw 新）⇒ 次日跨层一致性闸门
    #   （v8_verify_layer_parity）判「真错位」拦全部云端构建部署（12-22 GOLD_POOL 实证连拦 4 次）。
    #   v2 治本两点：
    #     ① 映射不再硬编码：import update_v8.DATA_SOURCES 生成全量 raw→data 对
    #        （gold_pool / sector_leaders / candidate / … 未来 update_v8 新增映射自动纳入；
    #        导入失败回落 gold_pool 单对，绝不因导入炸掉整轮推送）。
    #     ② 触发条件扩展：raw regressed **或 failed**（网络/HTTP 失败同样造成 raw 旧 data 新）
    #        都同批剔除派生 data js（blob 即使已传也不进提交，孤儿 blob 无害）。
    #   等价不变式：任何映射对的两层要么同版、要么都不动。
    try:
        _here = os.path.dirname(os.path.abspath(__file__))
        if _here not in sys.path:
            sys.path.insert(0, _here)
        from update_v8 import DATA_SOURCES as _V8_DS
        _RAW_DATA_PAIRS = {"raw_data/" + str(k): "data/" + str(v) + ".js"
                           for k, v in _V8_DS.items() if k and v}
        print(f"  🛡️ 配对原子性 v2：映射 {len(_RAW_DATA_PAIRS)} 对（来自 update_v8.DATA_SOURCES）")
    except Exception as _impe:
        print(f"  ⚠️ 配对原子性：DATA_SOURCES 导入失败（{type(_impe).__name__}: {_impe}），回落 gold_pool 单对")
        _RAW_DATA_PAIRS = {"raw_data/gold_pool.json": "data/GOLD_POOL.js"}
    _broken_raws = ({p for p, _, _ in regressed if p in _RAW_DATA_PAIRS}
                    | {p for p in failed_paths if p in _RAW_DATA_PAIRS})
    for _rp in sorted(_broken_raws):
        _dp = _RAW_DATA_PAIRS[_rp]
        if _dp in new_entries:
            del new_entries[_dp]
            print(f"  🛡️ 配对原子性：{_rp} 本批未落库（防倒退/失败）⇒ 派生 {_dp} 同批剔除（防两层劈叉）")
    print(f"📊 并发推送收工：耗时 %.0fs / 未变化 %d / 防倒退 %d / 未核验 %d / 待更新 %d / 失败 %d"
          % (_t.time() - _t0_push, unchanged, len(regressed), len(_guard_noverify),
             len(new_entries), len(failed_paths)))

    # ── 2026-08-15 根治「cn 单独推送 5 个 extra 文件后 ?v 失配」────────────
    # 仅当本次确实推送了 5 个 extra 文件中的一个，才原子更新 index.html 对应 ?v，
    # 使 ?v 与本次落库内容严格一致，消除「新数据上线 ~ reconcile 跑之前」的失配窗口。
    # 若 index.html 拉取/改写/上传任一步失败，则跳过（交由 reconcile workflow 自愈），
    # 绝不因此阻断整批 raw_data 推送。

    # 🔴 2026-09-17 守卫通道失效闸门（阿狸咪的工程师）：若远端时间戳通道本身
    #   大面积失败（raw + base64 双通道皆不可用），说明是通道故障而非「本地更新」；
    #   此时静默放行 = 用本地旧内容覆盖远端（08-09 数据回退事故根因）。
    #   超阈值即**中止整轮**（宁可不推，绝不倒退）。默认阈值 3，可用 GUARD_MISS_ABORT 调。
    _gm_limit = int(os.environ.get("GUARD_MISS_ABORT", "3"))
    if _guard_miss and len(_guard_miss) >= _gm_limit:
        print("❌ 守卫通道失效闸门触发：%d 个文件通道失败 ≥ 阈值 %d，中止整轮（宁可不推）"
              % (len(_guard_miss), _gm_limit))
        sys.exit(7)
    if _guard_miss:
        print("⚠️ 守卫通道部分失败（%d 个，未达阈值，照常推送）：%s"
              % (len(_guard_miss), ", ".join(_guard_miss[:10])))

    extra_changed = {p: files[p] for p in _EXTRA_FILES if p in new_entries}
    # 🛡🛡 2026-09-20 防覆盖（阿狸咪的工程师）：index.html 的 ?v 以**远端最新正文**为基准就地重算，
    #   本地副本永不进提交（见 _SKIP_LOCAL_PUSH 取证）。同时换掉旧 contents 取正文的实现，
    #   根治「>1MB ⇒ 取到空串 ⇒ 谎报『已一致』」的假成功。失败绝不阻断本批数据推送。
    def _ix_sha_for(_base):
        """🛡🛡 2026-09-23 防覆盖根治（阿狸咪的工程师）：index.html 的 ?v 必须**基于与本次提交
        相同的那棵基线树**重算 —— 取正文的 commit_ref 就是本次提交的 parent。

        【为何必须】原实现只在提交循环**外**按 `base_sha`（本轮开头读到的那一次 main）算一枚 blob；
          而提交重试循环会**重读最新 main** 作 parent（`base_sha2`）。若这期间 main 前进
          （他人 / 其他 workflow 的推送落地），那枚 index.html blob 仍是**旧基线正文**改出来的，
          它作为 `tree_items` 之一提交 ⇒ 把新基线里的新版正文整份顶掉：
          **快进提交、无冲突、无 422、无告警**（`force: False` 拦不住，因为新提交是当前 tip 的后代）。
        【铁证】2026-09-23 23:32:54 本机推 `01a24e8e3`（+前端空态块 `_nSmpAll`，1371924B）后 40 秒，
          23:33:34 `v8 cn fetch` 提交 `57a2aea8a`（**父正是 `01a24e8e3`**）把 index.html
          换成 1370167B、`_nSmpAll` 命中 2 → 0 ⇒ 卡片空态兜底被静默删除。
        【修法】每次提交前只要基点与当前 main 不一致，就**按新基线重算**；重算无果则本批不提交
          index.html（?v 交由 reconcile workflow 自愈）—— 绝不把旧基线 blob 塞进新基线提交。
        """
        if not extra_changed:
            return None
        try:
            return _stamp_remote_index_v(extra_changed, _base)
        except Exception as _e:
            print(f"  ⚠️ index.html ?v 对齐异常（不影响本批数据推送）：{type(_e).__name__}: {_e}")
            return None

    _ix_sha = _ix_sha_for(base_sha)
    if _ix_sha:
        new_entries["index.html"] = _ix_sha
        print("✅ index.html ?v 已随本批 extra 文件原子更新（基准=远端最新正文）")
    else:
        new_entries.pop("index.html", None)
    # 记录「当前 index.html blob 是按哪棵基线算的」；提交循环里基线前进即重算（见 _ix_sha_for）
    _aligned_base = base_sha
    # 🔴 2026-09-24 一劳永逸（小九的工程师）：记录「new_entries 是通过哪棵基线的防倒退守卫的」。
    #   提交循环里一旦发现基线前进，必须按**新基线**对全部变更文件复验（见下方同名修复块）——
    #   此前只重算 index.html，data/raw_data 沿用旧基线结论，正是 09-24 旧版回灌的成因。
    _guarded_base = base_sha

    print(f"📊 未变化 {unchanged} / 防倒退跳过 {len(regressed)} / 未核验 {len(_guard_noverify)}"
          f" / 待更新 {len(new_entries)}")
    # 🛡 2026-08-22 规模巡检（主人令）：单次提交过大 = 全量重建/仓库膨胀信号，告警便于及时发现
    if len(new_entries) > 300:
        print(f"⚠️ 单次提交 {len(new_entries)} 个文件（>300）——推送规模偏大，"
              f"疑似全量重建或仓库膨胀，请核查来源驱动清单是否生效")
    if regressed:
        for p, lts, rts in regressed:
            # 池类是按 data_date 比的（日级），其余是 update_time 等（分钟级）—— 标注口径便于排查
            _kind = "池类成员" if p in _NO_REGRESSION_GUARD else "时间戳"
            print(f"  🛡️ 防倒退跳过 {p}: 本地({lts}) < 远端({rts}) [{_kind}]")
    if _guard_noverify:
        # 🛡 2026-12-13 事故修复：盲区不得再静默 —— 无法核验的文件名逐条打出
        for _p, _nv in _guard_noverify:
            _lv, _why = (_nv if isinstance(_nv, (tuple, list)) and len(_nv) == 2
                         else (_nv, "远端无时间戳，已重取全文"))
            print(f"  🛡️ 防倒退无法核验（{_why}）: {_p} 本地({_lv})")
    if failed_paths:
        print(f"⚠️ 共 {len(failed_paths)} 个文件上传失败，将保留远程旧版本: {failed_paths}")
        # 🔴 2026-09-02 根治令：原逻辑只 print 一行 ⚠️，workflow 依旧报 success（假绿），
        #    数据静默丢失无人知晓（涨停热力连续多轮卡 08:45 未被发现，主人自己看出来的）。
        #    现同时写入 ::error:: 注解 + $GITHUB_STEP_SUMMARY，
        #    使失败在 Actions 步骤详情标红、在 Job Summary 顶部以表格呈现，一眼可见。
        for _p in failed_paths:
            print(f"::error title=数据未上线::{_p} 本轮上传失败，线上保留旧版本（update_time 不刷新）")
        try:
            import os as _os
            _sf = _os.environ.get("GITHUB_STEP_SUMMARY")
            if _sf:
                with open(_sf, "a", encoding="utf-8") as _fh:
                    _fh.write("\n## ⚠️ 本轮有数据文件未上线\n\n")
                    _fh.write("| 文件 | 状态 |\n| --- | --- |\n")
                    for _p in failed_paths:
                        _fh.write(f"| `{_p}` | ❌ 上传失败，线上保留旧版本 |\n")
                    _fh.write("\n> 这些文件的 `update_time` **不会刷新**，前端将持续显示陈旧数据。"
                              "下轮 fetch 会重试；若连续多轮失败请排查 GitHub API 状态。\n")
        except Exception:
            pass
    if not new_entries:
        if failed_paths:
            # 🔴 2026-08-18 主人根治令：全部 blob 上传失败 ≠ 错误。保留远程旧版本
            #   正常退出（exit 0），避免看门狗/云端 workflow 因「无新数据可推」误判为失败
            #   而派发兜底、烧小九 token。数据基础仍由云端下次 fetch 尝试。
            print("ℹ️ 本地 blob 全部上传失败，保留远程旧版本（不算错误）"); sys.exit(0)
        print("ℹ️ raw_data 无需更新（内容一致或均被防倒退守卫拦截），跳过提交"); sys.exit(0)

    # 合并策略：保留远程已有的其他 raw_data 文件，只覆盖本次确实更新的文件。
    # 这样 cloud_fetch --category 只更新当次类别，不会删掉盘前/盘后类别的文件。
    # 🛡 2026-08-21 一劳永逸根治「tree 创建超时 input too large」：
    #   根因：把全量 merged_entries（existing 数百文件 + 本次变更）塞进单个 POST /git/trees，
    #   GitHub Git Trees API 请求体超限 → 超时失败 → 下午 15:35 等盘中快照抓到本地但推不上
    #   main → 前端「主力净额分时累计曲线」下午无数据（主人 8/21 22:51 报告）。
    #   修复①：tree_items 只含「本次变更文件」——base_tree 参数会保留远端其余路径，语义等价。
    #   🛡 2026-09-23：tree_items 改为**在提交循环内**构造 —— 基线前进时
    #     `new_entries["index.html"]` 会被按新基线重算（见 _ix_sha_for），必须同步刷新。

    # 🔴 2026-10-30 主人令「选2·可观测性」：盘后算法链产物用独立 [algo] 前缀，
    #   与盘中 cn fetch 区分，git log 一眼识别「哪些是算法链落盘、哪些是盘中抓取」。
    #   判定依据：v8_algo_cloud.yml 跑算法链时设 PUSH_ALGO_RAW=1（仅该 workflow 设置），
    #   cloud_fetch 默认不设 ⇒ 走原 "v8 cn fetch:" 文案，向后兼容。
    _is_algo_push = os.environ.get("PUSH_ALGO_RAW") == "1"
    msg = ("v8 algo: " if _is_algo_push else "v8 cn fetch: ") + now_cst().strftime("%Y-%m-%d %H:%M")
    if _is_algo_push:
        msg += " [algo·盘后算法链产物]"
    # 2026-08-11 修复（159 轮看门狗）：提交环节的三类「单点致命」问题一并根治——
    #   ① r2/cmt2 直接下标取值，网络异常时 KeyError 崩溃（blob 已全部上传完却前功尽弃）；
    #   ② 创建 tree / commit 失败即 sys.exit(1)，明明外层就是 3 次重试循环却不复用，
    #      一次瞬时网络抖动 = 整批 raw_data 不落地（与 157 轮同一失败家族）。
    # 改为：本轮任一步失败 → 记录原因 → continue 进入下一次重试；3 次耗尽才退出。
    # 🔴 2026-10-30 分布式推送锁（一劳永逸根治「多写者抢 main」竞态）
    #   经专用锁分支 v8-push-lock 的 Git Data API 原子 CAS，串行所有写者
    #   （云端 cn_fetch / algo / stock_quote / market_thermo … + 本机 + git-CLI 工作流）。
    #   锁为 best-effort：获取失败 / 异常一律放行（现有 base 断言已防静默覆盖），
    #   绝不以「抢不到锁」为由阻断数据推送。锁在提交循环期间持有，覆盖 tree/commit/PATCH main。
    try:
        import v8_push_lock as _plk
        _plk_holder = "api_push_raw:" + os.environ.get("GITHUB_RUN_ID", "local")
        _plk.acquire(_plk_holder, ttl=1200, max_wait=600)
        import atexit as _atexit
        _atexit.register(lambda: _plk.release(_plk_holder))
    except Exception as _e:
        print(f"  ⚠️ 推送锁接入异常（已忽略，照常推送）: {type(_e).__name__}: {_e}")

    last_err = ""
    for attempt in range(1, 4):
        # 重新读取最新 main（与 build_deploy 并发安全）
        r2 = api("GET", f"/repos/{REPO}/git/refs/heads/main")
        if "__error__" in r2 or "object" not in r2:
            last_err = f"读取 main ref 失败: {r2.get('__msg__')}"
            print(f"⚠️ {last_err}，重试 ({attempt}/3)"); _sleep_beat(2 ** attempt, "外层attempt退避"); continue
        base_sha2 = r2["object"]["sha"]
        cmt2 = api("GET", f"/repos/{REPO}/git/commits/{base_sha2}")
        if "__error__" in cmt2 or "tree" not in cmt2:
            last_err = f"读取 base commit 失败: {cmt2.get('__msg__')}"
            print(f"⚠️ {last_err}，重试 ({attempt}/3)"); _sleep_beat(2 ** attempt, "外层attempt退避"); continue
        base_tree2 = cmt2["tree"]["sha"]
        # 🛡🛡 2026-09-23 基线前进即重算 index.html（防「旧基线 blob 顶掉新正文」，见 _ix_sha_for）
        if extra_changed and base_sha2 != _aligned_base:
            _ix2 = _ix_sha_for(base_sha2)
            _aligned_base = base_sha2
            if _ix2:
                new_entries["index.html"] = _ix2
                print(f"  🛡 基线已前进 → index.html ?v 已按新基线重算（parent {base_sha2[:8]}）")
            else:
                new_entries.pop("index.html", None)
                print("  🛡 基线已前进且重算无果 → 本批不提交 index.html（?v 交由 reconcile 自愈）")
        # 🔴🔴 2026-09-24 一劳永逸（小九的工程师 · 主人令「主站还是13点多的数据」根因修复之三）
        #   【病灶·本仓实证】`base_sha`（L997 读到的 main）与**本处创建 commit** 之间要跑完
        #     「20~30 个文件 × 2 次网络往返」；基线若在此期间前进，new_entries 里
        #     data/raw_data 的 blob 仍是**按旧基线**通过防倒退守卫的 ⇒ 旧内容随新基线提交落地，
        #     且因 parent 就是当前 tip、**快进提交、无冲突、无 422、无告警**。
        #   【铁证·09-24】某轮 15:08 读到 base，15:13:04 才提交（commit `78883d7a`）；
        #     期间 15:09:23 的 `f166a3e8` 已把 main 推进（brief 15:09:14 / stale=True / picks=3）。
        #     结果 78883d7a 用 **14:59:18 / stale=False / picks=0** 的旧 brief 把它整份顶掉
        #     ⇒ 主人拍到的「🎯 推荐关注」依旧空白（修了又被回灌，表象与「没修」无异）。
        #   【与 09-23 index.html 修复同构】那一处已按新基线重算 index.html；
        #     但 data/raw_data **仍沿用旧基线守卫结论** ⇒ 本块把复验扩展到全部变更文件。
        #   【修法】基线前进时，用**新基线**逐个复验：
        #     · 本地更新（lts ≥ rts）／新基线无此文件（新文件）→ 放行；
        #     · 本地更旧（lts < rts）            → **剔除**，绝不提交旧版；
        #     · 远端时间戳通道失败               → **剔除**（宁缺勿错，绝不用旧内容覆盖新版）。
        if base_sha2 != _guarded_base:
            print(f"  🛡 基线已前进（{_guarded_base[:8]} → {base_sha2[:8]}）"
                  f"→ 对本批 {len(new_entries)} 个文件按**新基线**复验防倒退")
            _existing2, _ok4 = _remote_tree_paths(base_tree2, _GUARD_PREFIXES)
            if not _ok4 or not _existing2:
                last_err = "基线前进后新守卫基线不可得"
                print(f"⚠️ {last_err}，重试 ({attempt}/3)"); _sleep_beat(2 ** attempt, "外层attempt退避"); continue
            _kept, _dropped = {}, 0
            for _p, _sha in new_entries.items():
                if _p not in files:
                    # index.html 等「非本地字节」项：已在上面按新基线重算，直接保留
                    _kept[_p] = _sha; continue
                _rsha = _existing2.get(_p)
                if not _rsha:
                    _kept[_p] = _sha; continue          # 新基线里没有 ⇒ 新文件，放行
                # 🛡 2026-12-13：复验必须走与首轮**同一个**判定函数（_regression_verdict）——
                #   否则首轮刚修掉的盲区会在这里重开：旧代码只读头部 256KB ⇒ stock_names.json
                #   （时间戳在字节 2,094,414）在这里同样取不到 _rt ⇒ 静默保留 ⇒ 旧版照样落地。
                _v, _vx = _regression_verdict(_p, files[_p], _rsha, base_sha2,
                                              _NO_REGRESSION_GUARD)
                if _v == "regressed":
                    _dropped += 1
                    regressed.append((_p, _vx[0], _vx[1]))
                    _kind = "池类成员" if _p in _NO_REGRESSION_GUARD else "时间戳"
                    print(f"  🛡️ 防倒退跳过（新基线复验） {_p}: 本地({_vx[0]}) < 远端({_vx[1]}) [{_kind}]")
                    continue
                if _v == "guard_miss":
                    _dropped += 1
                    print(f"  🛡️ 新基线复验通道失败 → 保守剔除 {_p}（宁缺勿错）")
                    continue
                if _v == "noverify":
                    _guard_noverify.append((_p, _vx))
                _kept[_p] = _sha
            new_entries = _kept
            _guarded_base = base_sha2
            print(f"  🛡 新基线复验完成：保留 {len(new_entries)} / 剔除 {_dropped}")
        tree_items = [{"path": p, "mode": "100644", "type": "blob", "sha": s}
                      for p, s in new_entries.items()]
        # 修复②：变更文件 >100 时分批链式创建 tree（base_tree 逐批叠加），杜绝单请求超时。
        # 🛡 2026-11-16 三重加固（主人令「越错越多！一劳永逸修复」· run#3074 铁证）：
        #   【病灶】分批1（100 entry + 巨型根 tree 作 base_tree）遭 GitHub 422
        #     "request timed out / input too large" 后，旧逻辑只 sleep(2^attempt) 秒
        #     即 break 回外层 attempt 全套重来（重拉基线+全量防倒退复验，耗时分钟级），
        #     且**重试等待期间不喂心跳** ⇒ 480s 看门狗把重试窗口掐死（run#3074：
        #     tree 卡 482s 被 os._exit，1071 blob 全推成功却零 commit ⇒ 9 卡连锁假红）。
        #   【修法·三件】
        #     ① 批内顽固重试：单批失败**原地**指数退避（10/30/60s，共 4 次尝试），
        #        不再 break 回外层——422 是服务端瞬时过载，退避后重试同批成功率高，
        #        且免去外层全套基线复验的时间成本。
        #     ② 所有等待走 _sleep_beat()：分片 sleep + 持续喂 _beat()，看门狗不误杀。
        #     ③ _BATCH 100→60：进一步压低单请求体（422 "input too large" 直指请求规模）。
        _BATCH = 60
        _cur_base = base_tree2
        _tree_ok = True
        for _bi in range(0, len(tree_items), _BATCH):
            _batch = tree_items[_bi:_bi + _BATCH]
            _nt = None
            for _ttry in range(4):        # 批内顽固重试：1 首发 + 3 退避（10/30/60s）
                if _ttry:
                    _sleep_beat((10, 30, 60)[_ttry - 1],
                                f"tree分批{_bi // _BATCH + 1}第{_ttry + 1}次尝试前退避")
                _nt = api("POST", f"/repos/{REPO}/git/trees",
                          {"base_tree": _cur_base, "tree": _batch})
                _beat(f"tree分批{_bi // _BATCH + 1}尝试{_ttry + 1}完成")
                if "__error__" not in _nt and "sha" in _nt:
                    break
                last_err = f"创建 tree 分批{_bi // _BATCH + 1}失败: {_nt.get('__msg__')}"
                print(f"⚠️ {last_err}（批内重试 {_ttry + 1}/4）", flush=True)
                _nt = None
            if _nt and "sha" in _nt:
                _cur_base = _nt["sha"]
            else:
                _tree_ok = False
                break
        if not _tree_ok:
            continue
        new_tree = {"sha": _cur_base}
        commit = api("POST", f"/repos/{REPO}/git/commits",
                     {"message": msg, "tree": new_tree["sha"], "parents": [base_sha2]})
        if "__error__" in commit or "sha" not in commit:
            last_err = f"创建 commit 失败: {commit.get('__msg__')}"
            print(f"⚠️ {last_err}，重试 ({attempt}/3)"); _sleep_beat(2 ** attempt, "外层attempt退避"); continue
        # 2026-08-03 修复：改用 force=False，避免触发分支保护"Block force pushes"。
        # parent 始终为最新 main，重试逻辑已保证不会丢失他人提交。
        upd = api("PATCH", f"/repos/{REPO}/git/refs/heads/main",
                  {"sha": commit["sha"], "force": False})
        if "__error__" in upd:
            code = upd.get('__error__')
            print(f"⚠️ ref 更新失败 ({code})，重试 ({attempt}/3)")
            if code == 422:
                print("   可能原因：分支保护禁止 force push 或要求 status check / PR review。")
                print("   若 3 次重试仍 422，请检查 Settings > Branches > main 保护规则。")
            continue
        print(f"✅ raw_data 已推送（第 {attempt} 次）commit {commit['sha'][:8]}")
        # 🛡 2026-09-23 软闸收口：触发总时长软闸时本次只提交了**已完成部分**，
        #   必须以退出码 9 上报（非假成功），让 run 失败并释放并发组、下轮续推。
        #   os._exit 越过残留上传线程的 join（它们只是孤儿 blob，无害）。
        if _deadline_hit:
            print("⚠️ 本轮触发总时长软闸：仅提交已完成部分（%d 个文件），退出码 9 —— "
                  "非假成功，下轮派发自动续推" % len(new_entries))
            try:
                sys.stdout.flush()
            except Exception:
                pass
            os._exit(9)
        sys.exit(0)
    print(f"❌ 3 次重试后仍失败{('：' + last_err) if last_err else ''}"); sys.exit(1)


if __name__ == "__main__":
    main()
