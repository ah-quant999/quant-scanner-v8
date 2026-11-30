# -*- coding: utf-8 -*-
"""v8_dispatch_guard — fetch 三链并发组统一让位守卫（2026-11-23 死亡旋转根治）

【病理实证】11-23 14:43-15:00：hosted 兜底轮占住 v8-cn-fetch-cloud-intraday 组 →
  selfhosted 各档 dispatch 全变 pending → GitHub 并发组机制「cancel-in-progress:false
  只保护**运行中** run，组内排队 run 会被新 dispatch **顶杀**」→ 看门狗/调度器多源
  派发互相顶杀排队轮 = 死亡旋转（14:02/14:14/14:27/14:39/14:55 五轮实证全被顶杀）。
【盲区根因】三链（hosted/selfhosted/lemoncat）共用 `v8-cn-fetch-cloud-<category>` 组，
  而各派发源只查**自己 workflow** 的 run ⇒ 跨链盲区：本链无 run ≠ 组空闲。
【修法】任何派发源 dispatch fetch 三链前，必须查**全组**：三条链任一存在
  「近期（<=40min）启动的 in_progress / queued」run ⇒ 让位不派（返回 busy）。
  · 40min 新鲜窗防死锁：>40min 仍 queued = runner 死亡/僵尸，此时派发顶掉它反而是清理；
  · 探测 API 失败 ⇒ 按 busy 处理（宁少派一档，不冒顶杀风险；下一档会重试）；
  · 本模块只读，不写不 cancel。
"""
import json
import urllib.request

FETCH_TRIO = (
    "v8_cn_fetch_cloud.yml",
    "v8_cn_fetch_cloud_selfhosted.yml",
    "v8_cn_fetch_intraday_lemoncat.yml",
)
RECENT_SEC = 40 * 60   # 活跃 run 新鲜窗
# 🔴🔴 2026-11-30 主人令「假活跃」根治（当天血证）：
#   15:00 起 4 条 run 在 GitHub 侧恒显示 in_progress，但两台真 runner 全 busy=False、
#   本机 worker 日志停在 15:02:40、job 挂在幽灵名 `GitHub Actions 1000xxxxxx` 下 ——
#   run 实际已死，GitHub 仍当活的。本模块原先只按 run_started_at 判 40 分钟窗，
#   于是一条「启动 20 分钟、已 20 分钟无任何推进」的僵尸被当成 busy ⇒ 所有派发源
#   集体让位 ⇒ 群里以为什么都在跑，实际零产出，数据停在 14:48。
#   修法：in_progress 的活性以 **updated_at（最后一次推进）** 为准，超过 IDLE_SEC
#   无推进即判僵尸，**不再计入 busy**（queued 仍按 created_at + RECENT_SEC 判）。
#   僵尸的取消由调用方（需要 actions:write 的一方）负责，本模块保持只读。
IDLE_SEC = 15 * 60     # in_progress 无推进超 15 分钟 ⇒ 判僵尸


def local_tick_fresh(token, repo, fresh_min=20, timeout=20):
    """小九机本地盘中 tick 是否在接管（2026-11-26 起）。

    raw_data/local_tick.json 每轮由本机 v8/intraday_tick_local.py 刷新。
    新鲜（<=fresh_min 分钟）⇒ 云端 fetch 三链让位：本机一档 2-4 分钟、原子单提交，
    云同一档 26-73 分钟且经并发组，双源同时写 main 只会互踢。
    本机离线/守护挂掉 ⇒ 标记变陈旧 ⇒ 云端自动接管（无需人工）。
    任何异常一律返回 False（fail-open：宁可云端接手，不可整条链停摆）。
    """
    import base64
    import datetime as _dt
    bj = _dt.timezone(_dt.timedelta(hours=8))
    try:
        url = ("https://api.github.com/repos/" + repo +
               "/contents/raw_data/local_tick.json?ref=main")
        rq = urllib.request.Request(url, headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github.raw",
            "User-Agent": "v8-dispatch-guard"})
        with urllib.request.urlopen(rq, timeout=timeout) as resp:
            body = resp.read()
        d = json.loads(body.decode("utf-8", "ignore"))
        ts = _dt.datetime.strptime(d["update_time"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=bj)
        age = (_dt.datetime.now(bj) - ts).total_seconds() / 60
        if 0 <= age <= fresh_min:
            return True
    except Exception:
        return False
    return False


def _parse_utc(s):
    """GitHub 时间串 → naive UTC datetime。失败返回 None。"""
    import datetime as _d
    try:
        return _d.datetime.strptime(str(s or "").replace("Z", "")[:19], "%Y-%m-%dT%H:%M:%S")
    except Exception:
        return None


def run_is_zombie(r, now=None, idle_sec=IDLE_SEC):
    """in_progress 但已 idle_sec 无推进 ⇒ 僵尸（GitHub 当活的、实际已死）。

    2026-11-30 血证：4 条 run 卡在 in_progress、两台 runner 全空闲、本机 worker 日志
    停更 —— 全部派发源据此集体让位，数据空窗。判据换成 updated_at 即能识破。
    返回 (is_zombie, idle_minutes)。
    """
    import datetime as _d
    if r.get("status") != "in_progress":
        return False, 0.0
    now = now or _d.datetime.utcnow()
    upd = _parse_utc(r.get("updated_at"))
    if upd is None:
        return False, 0.0          # 拿不到时间就不判僵尸（保守）
    idle = (now - upd).total_seconds()
    return (idle > idle_sec), idle / 60.0


def fetch_trio_busy(token, repo, per_page=12, timeout=20, log=print):
    """True = fetch 三链任一有近期「真在推进」的 run ⇒ 派发源让位。"""
    api = "https://api.github.com/repos/" + repo + "/actions/workflows/"
    now = __import__("datetime").datetime.utcnow()
    detail = []
    for wf in FETCH_TRIO:
        try:
            rq = urllib.request.Request(
                api + wf + "/runs?per_page=%d" % per_page,
                headers={"Authorization": "Bearer " + token,
                         "Accept": "application/vnd.github+json",
                         "User-Agent": "v8-dispatch-guard"})
            with urllib.request.urlopen(rq, timeout=timeout) as resp:
                runs = json.loads(resp.read()).get("workflow_runs", [])
        except Exception as e:
            # fail-closed：探测失败按忙碌处理（少派一档无害，顶杀排队轮有害）
            detail.append("%s probe_err(%s)" % (wf, type(e).__name__))
            continue
        for r in runs:
            if r.get("status") not in ("in_progress", "queued"):
                continue
            # 🔴 2026-11-30：in_progress 先验僵尸，僵尸不算 busy（否则全组集体让位 = 空窗）
            _z, _idle_min = run_is_zombie(r, now)
            if _z:
                log("  ⚠️ dispatch-guard: %s#%s in_progress 但已 %.0f 分钟无推进 ⇒ 判僵尸，不计入忙碌"
                    % (wf[:26], r.get("id"), _idle_min))
                continue
            started = r.get("run_started_at") or r.get("created_at") or ""
            try:
                ts = __import__("datetime").datetime.strptime(
                    started.replace("Z", ""), "%Y-%m-%dT%H:%M:%S")
                age = (now - ts).total_seconds()
            except Exception:
                age = 0.0
            if age > RECENT_SEC:
                continue  # 远古 queued = 僵尸，不阻断（派发顶掉它是清理）
            detail.append("%s#%s %s (%.0fmin)" % (wf.split("_")[3][:6], r.get("id"),
                                                  r.get("status"), age / 60))
            break
    busy = bool(detail)
    if busy:
        log("  🛡 dispatch-guard: fetch 组忙碌，让位不派 → " + "; ".join(detail))
    return busy
