#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8/console/build_console.py — 私有控制台（jiubao-console.pages.dev）唯一打包器

──────────────────────────────────────────────────────────────────────────────
这是什么 / 为什么存在
──────────────────────────────────────────────────────────────────────────────
控制台 ≠ 公开站。控制台首页 = 仓库根 `index.html`（公开站）+ **运维叠加片段**
`v8/console/v8_index_with_ops.html`（原 `src/v8_index_with_ops.html`，只存在于
小九那台机器）；密码墙来自控制台专属 `functions/_middleware.js`。

🔴 2026-12-13 生产事故（不可重演）：临时脚本只拷了 5 个页面 + data/，还拿公开站
   index.html 当控制台首页、用「只做缓存」中间件覆盖了 Basic Auth 密码墙 ⇒
   ① v8_main.css / v8_build.js / assets/echarts.min.js 缺席 → CF Pages 回落
      index.html（text/html）→ 浏览器 strict MIME 拒载 → 控制台裸奔；
   ② 运维 / 暂未上架 / 已下架 / 选股策略 / v8·v6 逻辑详解 整页消失；
   ③ 匿名 200 可读持仓（长线池）数据外泄。
   本脚本就是用**硬闸**把这三种翻车方式全部堵死。

──────────────────────────────────────────────────────────────────────────────
三种模式
──────────────────────────────────────────────────────────────────────────────
  --mode=check   只校验（不写盘、不联网）                    → 任意机器先自检
  --mode=build   产出 v8/console/dist_console/（默认目录）
  --mode=deploy  build 通过 → CF Pages Direct Upload 部署
                 （项目名读 CONSOLE_PROJECT，默认 jiubao-console；分支默认 main）
退出码：0 = 全绿；非 0 = 有失败项。
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import uuid

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # 仓库根
OVERLAY = os.path.join(HERE, "v8_index_with_ops.html")
MIDDLEWARE_SRC = os.path.join(HERE, "functions", "_middleware.js")
OUT = os.path.join(HERE, "dist_console")

# 控制台副页（线上 v6_memo.html 的文件名是 v6-memo.html）
PAGES = ["index.html", "logic.html", "today.html", "v6_memo.html", "robots.txt"]
RENAME = {"v6_memo.html": "v6-memo.html"}

STATIC_EXT = (".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".svg",
              ".ico", ".woff", ".woff2", ".ttf", ".map")
STATIC_DIRS = ["assets"]                 # 整目录递归（当前只有 echarts.min.js）
STATIC_EXTRA = ["v8_build.js"]           # JS 动态注入，正则抓不到

# 最终推荐链路硬性必查（缺一即失败；命名以 index.html 实际引用为准）
REQUIRED_DATA = [
    "data/V8_VERDICT.js",
    "data/FINAL_RECOMMEND_DATA.js",
    "data/LONGLINE_POOL.js",
    "data/TOP10_DAILY.js",
]

HEADERS = """/index.html
  Cache-Control: no-store, no-cache, must-revalidate, max-age=0
  Pragma: no-cache
  Expires: 0

/
  Cache-Control: no-store, no-cache, must-revalidate, max-age=0
  Pragma: no-cache
  Expires: 0

/data/*
  Cache-Control: no-store, no-cache, must-revalidate, max-age=0
  Pragma: no-cache
  Expires: 0

/v8_build.js
  Cache-Control: no-store, no-cache, must-revalidate, max-age=0
  Pragma: no-cache
  Expires: 0

/v8_main.css
  Cache-Control: public, max-age=300, must-revalidate

/assets/*
  Cache-Control: public, max-age=86400
"""

OVERLAY_FULL_MARK = "<!-- OVERLAY_IS_FULL_DOC -->"


# ────────────────────────────── 小工具 ──────────────────────────────
def _read(p):
    with open(p, encoding="utf-8", errors="ignore") as f:
        return f.read()


def _rel(p):
    """显示用相对路径；跨盘符（--out 指到别的盘）时退回绝对路径。"""
    try:
        return os.path.relpath(p, ROOT).replace("\\", "/")
    except ValueError:
        return os.path.abspath(p).replace("\\", "/")


def _fail(msg):
    raise SystemExit("\n" + "=" * 72 + "\n❌ " + msg + "\n" + "=" * 72 + "\n")


# ────────────────────────────── ① 运维叠加片段（硬前提）──────────────────────────────
def _overlay_text():
    """读运维叠加片段；缺失一律 SystemExit（check/build/deploy 同一闸）。

    🔴🔴 绝对禁令（2026-12-13 事故的直接原因）：
        任何时候、任何分支、任何环境变量，都**禁止**用公开站 index.html 顶替控制台首页。
        公开站自 2026-12-02 起已把 sec-op 整段下架（导航只剩 6 个 tab），
        拿它当控制台首页 ⇒ 运维/暂未上架/已下架/逻辑详解整页消失。
        缺片段只有一个正确处置：去小九那台机器把 src/v8_index_with_ops.html 拷过来。
        本函数**只读该文件**，没有任何「回退到 index.html」的分支 —— 请不要新增。
    """
    if not os.path.exists(OVERLAY):
        _fail(
            "缺少控制台运维叠加片段：%s\n"
            "   控制台首页 = 公开站 index.html + 该叠加片段；没有它就没有运维 / 暂未上架 /\n"
            "   已下架 / 选股策略 / v8·v6 逻辑详解 这几页。\n"
            "   ➜ 请从小九那台机器把 src/v8_index_with_ops.html 拷到\n"
            "     v8/console/v8_index_with_ops.html 再重跑。\n"
            "   ⛔ 严禁用公开站 index.html 顶替控制台首页（2026-12-13 事故根因）。"
            % _rel(OVERLAY))
    txt = _read(OVERLAY)
    if not txt.strip():
        _fail("运维叠加片段为空文件：%s（请重新拷贝）" % _rel(OVERLAY))
    return txt


def _overlay_is_full_doc(overlay):
    """探测叠加片段是「片段」还是「完整 HTML 文档」。

    判定顺序（任一命中即视为完整文档）：
      ① 含显式标记 <!-- OVERLAY_IS_FULL_DOC -->；
      ② 含 <html ...> 开标签（片段不会带根标签）。
    完整文档 ⇒ 以 overlay 为骨架，把 index.html 的 body 内容合进去；
    片段     ⇒ 把 overlay 整段插到 index.html 的 </body> 之前。
    返回 (bool, 原因文本)。
    """
    if OVERLAY_FULL_MARK in overlay:
        return True, "含标记 %s" % OVERLAY_FULL_MARK
    if re.search(r"<html[\s>]", overlay, re.I):
        return True, "含 <html> 根标签"
    return False, "无根标签 ⇒ 按片段处理"


def _body_inner(html):
    """取 <body ...> 与最后一个 </body> 之间的内容（取不到就返回原文）。"""
    m = re.search(r"<body[^>]*>", html, re.I)
    i = html.lower().rfind("</body>")
    if m and i > m.end():
        return html[m.end():i]
    return html


def compose_index(index_html, overlay):
    """合成控制台首页。

    片段模式：index.html 骨架 + overlay 插到 </body> 前。
    完整文档模式：overlay 骨架 + index.html 的 body 内容插到 overlay 的 </body> 前，
                 并补齐 overlay 缺失的 <head> 资源引用（css/head 脚本按需追加）。
    """
    full, why = _overlay_is_full_doc(overlay)
    print("   · 叠加片段形态：%s（%s）" % ("完整 HTML" if full else "片段", why))
    if not full:
        i = index_html.lower().rfind("</body>")
        if i < 0:
            _fail("公开站 index.html 里找不到 </body>，无法叠加运维片段")
        return (index_html[:i]
                + "\n<!-- ===== CONSOLE_OPS_OVERLAY BEGIN（来自 v8_index_with_ops.html）===== -->\n"
                + overlay
                + "\n<!-- ===== CONSOLE_OPS_OVERLAY END ===== -->\n"
                + index_html[i:])
    # 完整文档：以 overlay 为骨架
    i = overlay.lower().rfind("</body>")
    if i < 0:
        _fail("运维叠加片段是完整 HTML 但找不到 </body>，无法合入公开站 body")
    body = _body_inner(index_html)
    merged = (overlay[:i]
              + "\n<!-- ===== INDEX_BODY BEGIN（公开站 index.html 的 body）===== -->\n"
              + body
              + "\n<!-- ===== INDEX_BODY END ===== -->\n"
              + overlay[i:])
    # 骨架是 overlay 时，公开站的样式表/构建脚本可能在 overlay 的 <head> 里缺失 → 补引用
    need = []
    if "v8_main.css" not in merged:
        need.append('<link rel="stylesheet" href="v8_main.css">')
    if "echarts.min.js" not in merged and "assets/echarts.min.js" in index_html:
        need.append('<script src="assets/echarts.min.js"></script>')
    if need:
        j = merged.lower().rfind("</head>")
        if j > 0:
            merged = merged[:j] + "\n".join(need) + "\n" + merged[j:]
            print("   · overlay 为骨架，已补 head 引用：%s" % ", ".join(need))
    return merged


# ────────────────────────────── ② 静态资源 / 数据引用提取 ──────────────────────────────
def _scan_refs(html, base_dir):
    """从一段 HTML 里提取本地静态资源（排除 http(s)/协议相对/data:/锚点/data/）。"""
    found = {}
    for m in re.finditer(r"""(?:src|href)\s*=\s*["']([^"']+)["']""", html):
        u = m.group(1).split("?")[0].strip()
        if not u or u.startswith(("http", "//", "data:", "#", "javascript:", "mailto:")):
            continue
        if u.startswith("data/") or not u.lower().endswith(STATIC_EXT):
            continue
        found[u.replace("\\", "/")] = os.path.join(base_dir, u.replace("/", os.sep))
    return found


def collect_statics():
    """页面 + 运维片段引用的全部本地静态资源 → {相对路径: 绝对源路径}。

    叠加片段里的引用按「最终页面根目录」解析（它会并被控制台首页 = 仓库根），
    所以先找仓库根，找不到再退回片段自身目录（片段自带 css/js 同目录放置时可用）。
    """
    found = {}
    for name in PAGES:
        p = os.path.join(ROOT, name)
        if os.path.exists(p):
            found.update(_scan_refs(_read(p), ROOT))
    if os.path.exists(OVERLAY):
        for rel, p in _scan_refs(_read(OVERLAY), HERE).items():
            root_p = os.path.join(ROOT, rel.replace("/", os.sep))
            found[rel] = root_p if os.path.exists(root_p) else p
    for extra in STATIC_EXTRA:
        found.setdefault(extra, os.path.join(ROOT, extra))
    return found


def collect_data_refs():
    """index.html 里所有 data/XXX.js 引用（去 ?v= 缓存戳）。"""
    p = os.path.join(ROOT, "index.html")
    if not os.path.exists(p):
        _fail("仓库根缺 index.html")
    html = _read(p)
    refs = set()
    for m in re.finditer(r"""(?:src|href)\s*=\s*["'](data/[^"'?]+\.js)""", html):
        refs.add(m.group(1))
    return sorted(refs)


# ────────────────────────────── ③ 中间件（Basic Auth 密码墙）──────────────────────────────
_MIDDLEWARE_TPL = """// 控制台 Basic Auth 密码墙（由 build_console.py 按环境变量生成，不入库）
export async function onRequest(context) {
  const req = context.request;
  const auth = req.headers.get('Authorization') || '';
  const expected = 'Basic __BASIC_B64__';
  if (auth !== expected) {
    return new Response('Authentication required', {
      status: 401,
      headers: {
        'WWW-Authenticate': 'Basic realm="Jiubao Console", charset="UTF-8"',
        'Cache-Control': 'no-store',
      },
    });
  }
  const response = await context.next();
  response.headers.set('Cache-Control', 'public, s-maxage=120, max-age=0, must-revalidate');
  response.headers.set('CDN-Cache-Control', 'public, s-maxage=120');
  response.headers.set('Cloudflare-CDN-Cache-Control', 'public, s-maxage=120');
  return response;
}
"""


def write_middleware(dst_dir):
    """写产物中间件：优先用控制台自带的密码墙源文件，其次按环境变量现场生成。

    安全口径：仓库里**不放明文密码**。
      · v8/console/functions/_middleware.js（小九机器上的原版）存在 → 原样拷；
      · 否则用 CONSOLE_BASIC_USER / CONSOLE_BASIC_PASS 生成（只落在 dist_console，已 gitignore）。
    两者都不可用时不写文件，交给 _assert_console_guard() 报错。
    """
    fn = os.path.join(dst_dir, "functions")
    os.makedirs(fn, exist_ok=True)
    dst = os.path.join(fn, "_middleware.js")
    if os.path.exists(MIDDLEWARE_SRC):
        shutil.copy2(MIDDLEWARE_SRC, dst)
        print("   ✓ functions/_middleware.js（源文件拷贝：%s）" % _rel(MIDDLEWARE_SRC))
        return dst
    user = os.environ.get("CONSOLE_BASIC_USER", "").strip()
    pwd = os.environ.get("CONSOLE_BASIC_PASS", "")
    if user and pwd:
        b64 = base64.b64encode(("%s:%s" % (user, pwd)).encode("utf-8")).decode("ascii")
        with open(dst, "w", encoding="utf-8", newline="\n") as f:
            f.write(_MIDDLEWARE_TPL.replace("__BASIC_B64__", b64))
        print("   ✓ functions/_middleware.js（按 CONSOLE_BASIC_USER/PASS 生成）")
        return dst
    print("   ✗ functions/_middleware.js 无法生成：既无源文件，也没有 CONSOLE_BASIC_USER/PASS")
    return None


def _guard_middleware(dst_dir, stage):
    """🔴 生产事故护栏：产物必须带 Basic Auth 密码墙。

    12-13 事故就是把这里换成「只做缓存」的中间件，导致持仓数据匿名可读。
    部署前会**再校验一次**（防 build 后被人手改）。
    仅本地结构预览可设 CONSOLE_BUILD_ALLOW_UNSAFE=1 放行（会打印醒目警告）。
    """
    mw = os.path.join(dst_dir, "functions", "_middleware.js")
    txt = _read(mw) if os.path.exists(mw) else ""
    ok = ("WWW-Authenticate" in txt) or ("Basic " in txt)
    if ok:
        return True
    if os.environ.get("CONSOLE_BUILD_ALLOW_UNSAFE") == "1":
        print("\n⚠️⚠️ 警告：产物没有 Basic Auth 密码墙（%s 阶段），已因 "
              "CONSOLE_BUILD_ALLOW_UNSAFE=1 强行放行 —— 只能本地预览，绝不能上线！\n" % stage)
        return False
    _fail(
        "产物缺少 Basic Auth 密码墙（%s 阶段校验失败）：%s\n"
        "   12-13 事故就是用「只做缓存」中间件覆盖了密码墙 → 持仓数据匿名可读。\n"
        "   ➜ 放入 v8/console/functions/_middleware.js（含 WWW-Authenticate），"
        "或设 CONSOLE_BASIC_USER / CONSOLE_BASIC_PASS 让本脚本生成。\n"
        "   （仅本地预览可设 CONSOLE_BUILD_ALLOW_UNSAFE=1，禁止用于生产）" % (stage, _rel(mw)))


# ────────────────────────────── ④ build ──────────────────────────────
def build(out_dir=OUT):
    overlay = _overlay_text()                     # 缺片段直接 SystemExit（唯一入口）
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)

    # 1) 副页 + 首页（首页由 index.html + overlay 合成，绝不裸拷 index.html）
    for name in PAGES:
        src = os.path.join(ROOT, name)
        if not os.path.exists(src):
            _fail("缺少源文件：%s" % _rel(src))
        dst_name = RENAME.get(name, name)
        if name == "index.html":
            html = compose_index(_read(src), overlay)
            with open(os.path.join(out_dir, dst_name), "w", encoding="utf-8", newline="\n") as f:
                f.write(html)
        else:
            shutil.copy2(src, os.path.join(out_dir, dst_name))
        print("   ✓ %-16s -> %-12s (%.1f KB)"
              % (name, dst_name, os.path.getsize(os.path.join(out_dir, dst_name)) / 1024))

    # 2) 页面/片段引用的静态资源（缺一个就失败：CF Pages 回落 index.html → MIME 拒载）
    statics = collect_statics()
    miss = [r for r, p in sorted(statics.items()) if not os.path.exists(p)]
    if miss:
        _fail("静态资源源文件缺失，拒绝打包：\n   " + "\n   ".join(miss))
    for rel, src in sorted(statics.items()):
        dst = os.path.join(out_dir, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst) or out_dir, exist_ok=True)
        shutil.copy2(src, dst)
    print("   ✓ 静态资源 %d 个" % len(statics))

    # 3) 整目录静态目录
    for d in STATIC_DIRS:
        srcd = os.path.join(ROOT, d)
        if not os.path.isdir(srcd):
            _fail("静态目录缺失：%s（控制台会裸奔）" % _rel(srcd))
        shutil.copytree(srcd, os.path.join(out_dir, d), dirs_exist_ok=True)
        n = sum(len(fs) for _, _, fs in os.walk(srcd))
        print("   ✓ %s/ 全量 %d 个文件" % (d, n))

    # 4) data/ 全量（控制台数据 = 打包那一刻的产物）
    src_data = os.path.join(ROOT, "data")
    if not os.path.isdir(src_data):
        _fail("缺 data/ 目录")
    shutil.copytree(src_data, os.path.join(out_dir, "data"), dirs_exist_ok=True)
    print("   ✓ data/ 全量注入 %d 个文件" % len(os.listdir(os.path.join(out_dir, "data"))))

    # 5) 中间件 + _headers
    write_middleware(out_dir)
    with open(os.path.join(out_dir, "_headers"), "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADERS)
    print("   ✓ _headers")

    _guard_middleware(out_dir, "build")
    return out_dir


# ────────────────────────────── ⑤ check ──────────────────────────────
def check(out_dir=OUT):
    """全部校验，不写盘、不联网。返回失败项列表（空 = 全绿）。"""
    _overlay_text()                       # 片段缺失 → 直接给出明确中文错误
    ok, bad = [], []
    print("\n=== 控制台包校验（%s）===" % _rel(out_dir))

    # 页面（含合成后的 index.html）
    pages = [RENAME.get(n, n) for n in PAGES]
    miss_pages = [p for p in pages if not os.path.exists(os.path.join(out_dir, p))]
    if miss_pages:
        bad.append("页面缺失：%s" % ", ".join(miss_pages))
    print("  页面        : 通过 %d / 缺 %d" % (len(pages) - len(miss_pages), len(miss_pages)))
    for p in miss_pages:
        print("       ✗ %s" % p)

    # 首页必须含运维叠加内容（片段标记）
    idx = os.path.join(out_dir, "index.html")
    if os.path.exists(idx):
        html = _read(idx)
        if "CONSOLE_OPS_OVERLAY" not in html and "INDEX_BODY BEGIN" not in html:
            bad.append("index.html 未叠加运维片段（疑似被公开站 index.html 顶替）")
            print("      ✗ index.html 未见运维叠加标记")

    # 静态资源
    statics = collect_statics()
    miss_static = [r for r in sorted(statics)
                   if not os.path.exists(os.path.join(out_dir, r.replace("/", os.sep)))]
    print("  静态资源    : 通过 %d / 缺 %d" % (len(statics) - len(miss_static), len(miss_static)))
    for r in miss_static:
        print("       ✗ %s" % r)
    if miss_static:
        bad.append("静态资源缺 %d 个" % len(miss_static))

    # 数据文件：index.html 引用的全部 + 最终推荐链路四个硬清单
    refs = collect_data_refs()
    miss_data = [r for r in refs if not os.path.exists(os.path.join(out_dir, r.replace("/", os.sep)))]
    miss_req = [r for r in REQUIRED_DATA
                if not os.path.exists(os.path.join(out_dir, r.replace("/", os.sep)))]
    print("  数据文件    : 引用 %d / 通过 %d / 缺 %d（硬清单缺 %d）"
          % (len(refs), len(refs) - len(miss_data), len(miss_data), len(miss_req)))
    for r in miss_data:
        print("       ✗ %s" % r)
    for r in miss_req:
        print("       ✗（硬清单）%s" % r)
    if miss_data:
        bad.append("数据文件缺 %d 个" % len(miss_data))
    if miss_req:
        bad.append("硬清单数据缺：%s" % ", ".join(miss_req))

    # 中间件鉴权
    mw = os.path.join(out_dir, "functions", "_middleware.js")
    mw_txt = _read(mw) if os.path.exists(mw) else ""
    authed = ("WWW-Authenticate" in mw_txt) or ("Basic " in mw_txt)
    print("  中间件鉴权  : %s" % ("有（Basic Auth）" if authed else "无 ✗"))
    if not authed:
        if os.environ.get("CONSOLE_BUILD_ALLOW_UNSAFE") == "1":
            print("      ⚠️ CONSOLE_BUILD_ALLOW_UNSAFE=1，仅本地预览放行")
        else:
            bad.append("functions/_middleware.js 缺 Basic Auth 密码墙")

    # 小结表
    print("\n  ┌──────────────┬────────────────────────────┐")
    print("  │ 页面         │ %-26s│" % ("%d 个" % (len(pages) - len(miss_pages))))
    print("  │ 静态资源     │ 通过 %-3d 缺 %-3d            │"
          % (len(statics) - len(miss_static), len(miss_static)))
    print("  │ 数据文件     │ 通过 %-3d 缺 %-3d            │"
          % (len(refs) - len(miss_data), len(miss_data)))
    print("  │ 中间件鉴权   │ %-26s│" % ("有" if authed else "无"))
    print("  └──────────────┴────────────────────────────┘")

    if bad:
        print("\n❌ 校验未通过（%d 项）：" % len(bad))
        for b in bad:
            print("   · %s" % b)
    else:
        print("\n✅ 全部通过")
    return bad


# ────────────────────────────── ⑥ deploy（CF Pages Direct Upload）──────────────────────────────
def _read_token():
    tok = os.environ.get("CF_API_TOKEN", "").strip()
    if tok:
        return tok, "环境变量 CF_API_TOKEN"
    p = "E:/workspace/shared/cf_token.txt"
    if os.path.exists(p):
        t = _read(p).strip()
        if t:
            return t, p
    _fail("找不到 CF API token：请设环境变量 CF_API_TOKEN，或提供 E:/workspace/shared/cf_token.txt")


def _multipart(fields, files):
    """构造 multipart/form-data（fields={name:value}，files=[(hash, path)]）。"""
    boundary = "----v8console" + uuid.uuid4().hex
    crlf = b"\r\n"
    buf = []
    for k, v in fields.items():
        buf.append(("--" + boundary).encode() + crlf)
        buf.append(('Content-Disposition: form-data; name="%s"' % k).encode() + crlf + crlf)
        buf.append(v.encode("utf-8") + crlf)
    for h, path in files:
        buf.append(("--" + boundary).encode() + crlf)
        buf.append(('Content-Disposition: form-data; name="%s"; filename="%s"'
                    % (h, os.path.basename(path).replace('"', ""))).encode() + crlf)
        buf.append(b"Content-Type: application/octet-stream" + crlf + crlf)
        with open(path, "rb") as f:
            buf.append(f.read())
        buf.append(crlf)
    buf.append(("--" + boundary + "--").encode() + crlf)
    return b"".join(buf), "multipart/form-data; boundary=" + boundary


def deploy(out_dir=OUT):
    """build 通过后部署。项目名只认 CONSOLE_PROJECT（默认 jiubao-console），分支默认 main。"""
    project = os.environ.get("CONSOLE_PROJECT", "jiubao-console").strip() or "jiubao-console"
    branch = os.environ.get("CONSOLE_BRANCH", "main").strip() or "main"
    token, src = _read_token()
    print("\n=== 部署 ===\n  项目 %s · 分支 %s · token 来源 %s" % (project, branch, src))

    # build 后可能被手改 ⇒ 部署前再校验一次
    _guard_middleware(out_dir, "deploy")

    files, manifest = [], {}
    for dp, _, fs in os.walk(out_dir):
        for f in fs:
            p = os.path.join(dp, f)
            rel = "/" + os.path.relpath(p, out_dir).replace("\\", "/")
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            manifest[rel] = h
            files.append((h, p))

    account = os.environ.get("CF_ACCOUNT_ID", "").strip()
    if not account:
        _fail("Direct Upload 需要环境变量 CF_ACCOUNT_ID（Cloudflare 账户 ID）")
    url = ("https://api.cloudflare.com/client/v4/accounts/%s/pages/projects/%s/deployments"
           % (account, project))
    body, ctype = _multipart(
        {"branch": branch, "commit_dirty": "true",
         "manifest": json.dumps(manifest, ensure_ascii=False)},
        files,
    )
    req = urllib.request.Request(url, data=body, method="POST",
                                 headers={"Authorization": "Bearer " + token,
                                          "Content-Type": ctype})
    print("  上传 %d 个文件（%.1f MB）…" % (len(files),
          sum(os.path.getsize(p) for _, p in files) / 1024 / 1024))
    with urllib.request.urlopen(req, timeout=180) as r:
        resp = json.loads(r.read().decode("utf-8"))
    if not resp.get("success"):
        _fail("部署失败：%s" % json.dumps(resp.get("errors"), ensure_ascii=False))
    res = resp.get("result") or {}
    print("   ✅ 部署成功 id=%s url=%s" % (res.get("id"), res.get("url")))
    print("   ⚠️ 部署后请 curl 根路径确认 401 + WWW-Authenticate（密码墙在位）")
    return res


# ────────────────────────────── main ──────────────────────────────
def main(argv=None):
    ap = argparse.ArgumentParser(description="控制台唯一打包器（check/build/deploy）")
    ap.add_argument("--mode", choices=("check", "build", "deploy"), default="build",
                    help="check=只校验；build=产出 dist_console；deploy=build+部署")
    ap.add_argument("--out", default=OUT, help="产物目录（默认 v8/console/dist_console）")
    args = ap.parse_args(argv)
    out = os.path.abspath(args.out)

    if args.mode == "check":
        return 0 if not check(out) else 1

    print("=== 打包控制台（%s）→ %s" % (args.mode, _rel(out)))
    build(out)
    bad = check(out)
    if bad:
        return 1
    if args.mode == "deploy":
        deploy(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
