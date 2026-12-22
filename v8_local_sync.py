#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v8_local_sync.py — 本地 runner 脚本同步 origin_main（零模型脚本版）
====================================================================
2026-12-21 下沉（主人令「不可以空烧和浪费token」）：原 automation ce2b84c3
（LLM 每天 1 次，纯 git 脚本活）⇒ Windows 计划任务。逻辑逐条对齐原 prompt：
- 只同步「本机本地执行」的白名单脚本；绝不碰算法 WIP、绝不提交/推送。
- skip-if-WIP：git status --porcelain 非空的文件跳过。
- 同步：git fetch origin main 后 git checkout origin/main -- <file>。
"""
import subprocess
import os
import sys

REPO = 'E:/qs_workspaces/quant-scanner-v8'
WHITELIST = ['v8_runner_guard.py', 'v8_health_check.py', 'self_heal_monitor.py',
             'v8_ws_sync_guard.py', 'update_v8.py', 'v8_cloud_watchdog.py']
# 🔴 2026-12-22 新增「数据镜像档」（主人令审计）：本地仅是远端真身的镜像，**永远以远端为准**，
#   不适用脚本档的 skip-if-WIP（本地 main 停在 12-10，任何从 origin 同步过的文件都会被
#   git status 误判成 WIP 而永久跳过）。源：远端云端链每日重算，本地 stage_to_raw 派生版更陈旧。
#   首个成员 raw_data/candidate.json：self_heal_monitor P0-1 检查的数据基座。
DATA_MIRRORS = ['raw_data/candidate.json']
LOG = os.path.join(REPO, 'raw_data', '.local_sync_log.txt')


def run(args, **kw):
    return subprocess.run(args, cwd=REPO, capture_output=True, text=True,
                          encoding='utf-8', errors='replace', timeout=180, **kw)


def main():
    lines = ['[%s]' % __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')]
    fe = run(['git', 'fetch', 'origin', 'main'])
    if fe.returncode != 0:
        lines.append('  fetch FAIL: %s' % (fe.stderr or fe.stdout).strip()[:200])
        _log(lines)
        sys.exit(0)  # 任何失败不中断、不重试
    for f in WHITELIST:
        st = run(['git', 'status', '--porcelain', '--', f])
        if (st.stdout or '').strip():
            lines.append('  跳过(WIP): %s' % f)
            continue
        co = run(['git', 'checkout', 'origin/main', '--', f])
        if co.returncode == 0:
            lines.append('  已同步: %s' % f)
        else:
            lines.append('  同步FAIL: %s (%s)' % (f, (co.stderr or '').strip()[:120]))
    # 数据镜像档：只认「本地内容 != 远端内容」，不同即对齐远端（远端是唯一真源）
    for f in DATA_MIRRORS:
        try:
            df = run(['git', 'fetch', 'origin', 'main'])
            same = subprocess.run(['git', 'diff', '--quiet', 'origin/main', '--', f],
                                  cwd=REPO, capture_output=True, timeout=120)
            if same.returncode == 0:
                lines.append('  镜像已是远端版: %s' % f)
                continue
            co = run(['git', 'checkout', 'origin/main', '--', f])
            if co.returncode == 0:
                lines.append('  镜像已对齐远端: %s' % f)
            else:
                lines.append('  镜像同步FAIL: %s (%s)' % (f, (co.stderr or '').strip()[:120]))
        except Exception as e:
            lines.append('  镜像同步异常: %s (%s)' % (f, str(e)[:120]))
    _log(lines)


def _log(lines):
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, 'a', encoding='utf-8') as fh:
            fh.write('\n'.join(lines) + '\n')
        # 只保留最近 200 行
        with open(LOG, encoding='utf-8') as fh:
            tail = fh.readlines()[-200:]
        with open(LOG, 'w', encoding='utf-8') as fh:
            fh.writelines(tail)
    except Exception:
        pass


if __name__ == '__main__':
    main()
