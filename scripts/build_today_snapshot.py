#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重建 today.html（今日操作指南）里的离线快照块。

为什么需要它
------------
today.html 是单文件页，正常走「同域 → GitHub Pages → raw」三条通道取实时数据。
但当网络全断（内网 / 预览器无外网 / DNS 被卡）时，需要一份快照兜底，
且必须在页面上明确标注「离线快照 · 非实时」，绝不冒充当天数据。

用法
----
    python scripts/build_today_snapshot.py            # 从远端抓最新 → 重建快照
    python scripts/build_today_snapshot.py --local    # 用本地 data/*.js（离线时）

快照块在 today.html 中以两条标记包围，可反复覆盖重建：
    /* ==OFFLINE SNAPSHOT BEGIN== */ ... /* ==OFFLINE SNAPSHOT END== */
"""
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "today.html")
RAW = "https://raw.githubusercontent.com/ah-quant999/quant-scanner-v8/main/data/%s.js"
KEYS = ["V8_VERDICT", "NATIONAL_TEAM", "ETF_PACE", "ETF_DAILY_MONITOR", "CFFEX_POSITION"]

BEGIN = "/* ==OFFLINE SNAPSHOT BEGIN== */"
END = "/* ==OFFLINE SNAPSHOT END== */"


def _json_from(text):
    i, j = text.find("{"), text.rfind("}")
    if i < 0 or j <= i:
        raise ValueError("no json body")
    return json.loads(text[i:j + 1])


def fetch(key, local=False):
    if local:
        p = os.path.join(ROOT, "data", key + ".js")
        with open(p, "rb") as f:
            return _json_from(f.read().decode("utf-8", "replace")), "local"
    last = None
    for _ in range(4):
        try:
            req = urllib.request.Request(RAW % key, headers={"User-Agent": "v8-today-snap"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return _json_from(r.read().decode("utf-8", "replace")), "remote"
        except Exception as e:      # noqa: BLE001
            last = e
            time.sleep(1)
    raise SystemExit("抓取 %s 失败：%s（可加 --local 用本地文件）" % (key, last))


def main():
    local = "--local" in sys.argv
    snap, srcs = {}, set()
    for k in KEYS:
        d, src = fetch(k, local)
        snap[k] = d
        srcs.add(src)
        stamp = d.get("update_time") or d.get("data_date") or "—"
        print("  %-18s %-7s %s" % (k, src, stamp))

    built = time.strftime("%Y-%m-%d %H:%M", time.localtime())
    payload = json.dumps(snap, ensure_ascii=False, separators=(",", ":"))

    # inner：标记之间的「内容」（重建时用它替换旧内容，不能再带 <script> 标签，
    #        否则会嵌成 <script><script>…</script></script>）
    inner = (
        "%s\n"
        "/* 离线快照（构建于 %s CST，源 %s）\n"
        "   仅当「同域 / GitHub Pages / raw」三条通道全部失败时启用；\n"
        "   启用时顶栏强制显示金色「离线快照 · 非实时」，绝不冒充当天。\n"
        "   重建：python scripts/build_today_snapshot.py  */\n"
        "window.__V8_SNAP = %s;\n"
        "%s" % (BEGIN, built, "本地 data/" if local else "线上 data/", payload, END)
    )
    # block：首次插入时的完整块（含标签）
    block = "<script>\n" + inner + "\n</script>\n"

    with open(PAGE, encoding="utf-8") as f:
        html = f.read()

    if BEGIN in html and END in html:
        # 只替换标记之间的内容，保留外层 <script>…</script>
        html = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: inner, html, flags=re.S)
    else:
        anchor = "<script>\n(function(){\n'use strict';"
        if anchor not in html:
            raise SystemExit("找不到插入锚点 <script>(function(){ …，请检查 today.html")
        html = html.replace(anchor, block + "\n" + anchor, 1)

    with open(PAGE, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

    print("✅ 快照已重建：%s（payload %.1f KB，页面 %.1f KB，构建 %s）"
          % (os.path.basename(PAGE), len(payload) / 1024, len(html.encode("utf-8")) / 1024, built))


if __name__ == "__main__":
    main()
