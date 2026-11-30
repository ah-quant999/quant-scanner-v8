#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8 盘中调度器漏触发兜底探针（2026-11-19 最高优先级主人令「实时数据怎么还没更新」根治）
背景：盘中准点档调度器 v8_cn_fetch_intraday_lemoncat.yml 的 schedule 再次被 GitHub
整段漏触发（2026-11-19 实测 09:30/09:40 档 0 run，最近一班停在凌晨 00:04）⇒ 实时卡
全停在盘前/昨收，开盘即断粮。morning_plan 兜底同款思路：随看门狗 15 分班自检自愈。
逻辑（幂等，只读+有条件 dispatch）：
  交易日（周一~五）盘中窗 CST 09:25-11:35 / 12:55-15:05 内：
  · 查 lemoncat 最近 1 班（任何 event）；
  · 最近班距今 > 25 分钟（该链最大档间隔 20min + 调度余量）且无 in_progress 班
    ⇒ 判定漏触发，dispatch lemoncat（ref=main）；
  · 其余情况零动作零输出，退出。
2026-11-19 主人令降频风控：本探针只在漏触发时才 dispatch，正常班次零 API 写操作。
"""
import datetime
import json
import os
import re
import urllib.request

REPO = 'ah-quant999/quant-scanner-v8'
WF = 'v8_cn_fetch_intraday_lemoncat.yml'

now = datetime.datetime.utcnow() + datetime.timedelta(hours=8)  # CST
if now.weekday() >= 5:
    raise SystemExit(0)  # 周末
_t = now.hour * 60 + now.minute
if not ((9 * 60 + 25) <= _t <= (11 * 60 + 35) or (12 * 60 + 55) <= _t <= (15 * 60 + 5)):
    raise SystemExit(0)  # 非盘中窗
tok = os.environ.get('GH_TOKEN', '')
hdr = {'Authorization': 'token ' + tok, 'Accept': 'application/vnd.github+json'}

try:
    req = urllib.request.Request(
        f'https://api.github.com/repos/{REPO}/actions/workflows/{WF}/runs?per_page=3',
        headers=hdr)
    runs = json.loads(urllib.request.urlopen(req, timeout=20).read()).get('workflow_runs', [])
except Exception:
    raise SystemExit(0)
if not runs:
    raise SystemExit(0)

def _cst(r):
    try:
        return datetime.datetime.strptime(
            (r.get('run_started_at') or '').replace('Z', ''), '%Y-%m-%dT%H:%M:%S')
    except Exception:
        return None

# 🔴🔴 2026-11-30 主人令「假活跃」根治（当天血证：收盘将近半小时数据仍停 14:48）：
#   原判据 = 只要有 status in_progress/queued 就 exit(0) 让位。
#   而 15:00 起 4 条 run 恒为 in_progress、实际已死（两台 runner 全 busy=False、
#   本机 worker 日志停在 15:02:40、job 挂在幽灵名 `GitHub Actions 1000xxxxxx` 下）
#   ⇒ 本探针每 15 分钟看一次，每次都以为「有班在跑」直接退出 ⇒ 永不补派 ⇒ 数据空窗。
#   修法：活性以 **updated_at（最后一次推进）** 为准；in_progress 但 >15 分钟无推进
#   判僵尸 —— 不计入「在跑」，并顺手取消它（把队列腾出来，否则新派发也抢不到槽）。
ZOMBIE_IDLE_SEC = 18 * 60

def _utc(s):
    try:
        return datetime.datetime.strptime(str(s or '').replace('Z', '')[:19], '%Y-%m-%dT%H:%M:%S')
    except Exception:
        return None

_now_utc = datetime.datetime.utcnow()
_live, _zombies = [], []
for r in runs:
    st = r.get('status')
    if st not in ('in_progress', 'queued'):
        continue
    if st == 'in_progress':
        upd = _utc(r.get('updated_at'))
        idle = (_now_utc - upd).total_seconds() if upd else 0.0
        if upd and idle > ZOMBIE_IDLE_SEC:
            _zombies.append((r.get('id'), idle / 60.0))
            continue
        _live.append(r)
        continue
    # queued：按 created_at 40 分钟失效（远古 queued = 幽灵，顶掉反而是清理）
    crt = _utc(r.get('created_at'))
    if crt and (_now_utc - crt).total_seconds() > 40 * 60:
        _zombies.append((r.get('id'), (_now_utc - crt).total_seconds() / 60.0))
        continue
    _live.append(r)

if _zombies:
    for _rid, _idle_min in _zombies:
        print(f"[intraday-sched-fallback] ⚠️ 判僵尸 run {_rid}（{_idle_min:.0f} 分钟无推进）⇒ 取消并腾槽")
        try:
            _rq = urllib.request.Request(
                f'https://api.github.com/repos/{REPO}/actions/runs/{_rid}/cancel',
                method='POST', headers=hdr)
            urllib.request.urlopen(_rq, timeout=20).read()
        except Exception as _e:
            print(f"[intraday-sched-fallback]   取消失败（继续补派即可）：{type(_e).__name__}")

if _live:
    raise SystemExit(0)  # 确有班在真推进/排队，不重复派发
latest = _cst(runs[0])
if latest is None:
    raise SystemExit(0)
age_min = (datetime.datetime.utcnow() - latest).total_seconds() / 60.0
if age_min <= 25:
    raise SystemExit(0)  # 最近班够新鲜，调度器活着

# 🛡 2026-11-23 死亡旋转根治：fetch 三链共用并发组，组内排队 run 会被新 dispatch 顶杀。
#   补派前查全组（hosted/selfhosted 任一近期在跑/排队）⇒ 让位不派（15min 后再评估）。
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v8_dispatch_guard import fetch_trio_busy
if fetch_trio_busy(tok, REPO, log=lambda m: print(f"[intraday-sched-fallback]{m}")):
    raise SystemExit(0)  # 组忙碌：让位（本轮放弃，下轮看门狗再评估）

# 漏触发实锤 → 补派
try:
    req = urllib.request.Request(
        f'https://api.github.com/repos/{REPO}/actions/workflows/{WF}/dispatches',
        method='POST',
        headers={**hdr, 'Content-Type': 'application/json', 'Content-Length': '13'},
        data=json.dumps({"ref": "main"}).encode())
    urllib.request.urlopen(req, timeout=20)
    print(f"[intraday-sched-fallback] 调度器最近班距今 {age_min:.0f}min(>25) → 已补派 lemoncat")
except Exception as e:
    print(f"[intraday-sched-fallback] dispatch 失败: {e}")
    raise SystemExit(1)
