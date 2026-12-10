#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""主升/启动板块 · 龙头股抓取器（2026-09-17 主人令建；2026-09-18 主人令扩档 主升+启动；
2026-09-18 晚 阿狸咪的工程师 二修）：
  修①（系统性丢板块，实锤复现：skip(no-same-name) 电子化学品/其他电子）
     同花顺行业名 vs 东财板块名精确匹配必丢 —— 东财这两个板块叫「电子化学品Ⅱ/Ⅲ」「其他电子Ⅱ/Ⅲ」。
     改为：精确匹配 → 失败则去 Ⅰ/Ⅱ/Ⅲ 级后缀归一匹配；同级碰撞时优先 Ⅱ 级（行业标准中层层级）。
  修②（瞬时丢板块无痕）：个股行情抓取失败（东财反爬/限流）时旧版 continue 静默丢弃整板块，
     ⇒ 前端「启动 · N 个板块」与「板块资金趋势」卡口径对不上且无任何提示。
     改为：双轮重试（3 重试/轮 × 2 轮，轮间 2.5s）；仍失败则保留板块（leaders=[] + leaders_error=1），
     前端按「抓取失败待补抓」明示，阶段判定口径不受影响。
  修③：汇总日志输出 主升(x/y) 启动(z/w)（x=有龙头 y=应输出），一眼可审。"""
import io
import json
import os
import sys
import time
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
SRC_RS = os.path.join(ROOT, "data", "SECTOR_RS.js")
OUT_RAW = os.path.join(ROOT, "raw_data", "sector_leaders.json")
OUT_JS = os.path.join(ROOT, "data", "SECTOR_LEADERS.js")

# 🛡 2026-09-30 小九（主人令「暂未上架这卡这里为什么没有？一劳永逸修复」）：
#   东财 push2 对云端 runner 全 host RemoteDisconnected（run#36691760288 实测，
#   algo_run_report fail=2 记账在案）⇒ 本脚本 09-29 19:28 后断供 2 天 ⇒
#   「主升/启动·龙头股」卡今日 2 个启动板块（小金属/风电设备）龙头股位全空。
#   修法 = 三层兜底（只加降级路径，不动任何取数口径）：
#     ① 板块名→BK 映射缓存  raw_data/em_boards_cache.json  （成功轮全量回写，随 git 跨 run/跨日累积）
#     ② 板块成员名单缓存    raw_data/em_members_cache.json  （fetch_cons 成功轮回写）
#     ③ 行情腾讯兜底        qt.gtimg.cn 批量报价（fetch_us_hk_map 同源，云端已验证可达）
#   ⇒ 东财全断日：板块清单走缓存、行情走腾讯；缓存也缺时板块结构仍照写照推（明示
#     no_match/leaders_error），dict **每日刷新绝不中断**，不再整脚本崩退出 1。
CACHE_BOARDS = os.path.join(ROOT, "raw_data", "em_boards_cache.json")
CACHE_MEMBERS = os.path.join(ROOT, "raw_data", "em_members_cache.json")
# 🛡 2026-10-19 小九（龙头股「全部没数据」根治 · 一劳永逸）：同花顺行业成分兜底缓存。
#   fr 强势板块名本身是**同花顺行业名**，可精确对应同花顺行业代码，无需 MANUAL_ALIAS。
#   同花顺 thshy 详情页(免 cookie、服务端按涨幅降序)给出成分股名单；行情走腾讯兜底。
#   本缓存仅记录 同花顺行业名→代码 的映射（成功轮回写，随 git 跨 run 累积）。
THS_INDUSTRY_CACHE = os.path.join(ROOT, "raw_data", "ths_industry_cache.json")
THS_LIST_URL = "https://q.10jqka.com.cn/thshy/"

# 本轮板块名→BK 映射的来源审计（live=东财在线 / cache=本地缓存兜底 / unavailable=缓存也缺）
EM_BOARDS_SOURCE = "live"

TOP_N = 5
PHASE_RULE_VER = 2
PHASES = ("主升", "启动")
LEVEL_SUFFIX = ("Ⅲ", "Ⅱ", "Ⅰ")   # 东财板块级后缀（同花顺名不带）

# 人工别名表（2026-09-19 阿狸咪的工程师·主人令「两卡对应清楚」配套）：
#   实测 42 个主升/启动板块里「塑料制品 / 橡胶制品 / 汽车服务及其他」三个，精确名与去级后缀归一都匹配不上；
#   旧版 `continue` 直接静默丢弃该板块 ⇒ 前端「启动 · N 个板块」与「板块资金趋势」卡计数对不上且无任何提示。
#   ⚠️ 只放两侧语义等价、已人工确认的映射；新增前必须核对两侧成分股范围，防张冠李戴。
#   命中别名时产物标记 match="alias:*"，便于审计追溯。
MANUAL_ALIAS = {
    "塑料制品": "塑料",           # 申万二级「塑料制品」↔ 东财「塑料」
    "橡胶制品": "橡胶",           # ↔ 东财「橡胶」
    "汽车服务及其他": "汽车服务",   # ↔ 东财「汽车服务」
    # 📊 2026-10-19 小九（最终推荐·强势板块龙头股 扩展配套）：最终推荐 strong_sectors
    #   常见同花顺名与东财板块名的已核对等价映射（沿用「语义等价才放行」纪律）。
    "公路铁路运输": "铁路公路",     # 同花顺「公路铁路运输」↔ 东财「铁路公路」（两侧均含铁路+公路运输）
    "军工装备": "国防军工",         # 同花顺「军工装备」↔ 东财「国防军工」
    "文化传媒": "传媒",             # 同花顺「文化传媒」↔ 东财「传媒」（东财无「文化传媒」独立板块）
    "机场航运": "航空机场",         # 同花顺「机场航运」↔ 东财「航空机场」（⚠️ 主体=机场+航空；东财航运在「航运港口」不在本映射内，龙头以机场/航空为主）
    # 📊 2026-10-20 小九（主人令「这个坏了？一劳永逸修复」· 图3「油气开采及服务」no_match）：
    #   同花顺「油气开采及服务」(881107) ↔ 东财无同名板块；norm 剥级后缀后命中
    #   「油气开采」→ BK1276 油气开采Ⅱ（Ⅱ 级优先规则，实测 5 成分：中国海油/海南矿业/
    #   新潮能源/蓝焰控股/ST洲际；Ⅲ BK1574 同为 5 成分）。THS 侧另含油服工程，龙头以开采主体为主。
    "油气开采及服务": "油气开采",
}

UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Referer": "https://quote.eastmoney.com/",
}
EM = "https://push2delay.eastmoney.com"

# 🔴 2026-09-24 阿狸咪的工程师（主人令「一劳永逸」· 按特征扫全仓收口）：
#   小九今日已在 cloud_fetch_v8.py 用对照实验证伪「同 host 重试」，本脚本却仍是单 host。
#   铁证（v8_cn_fetch_cloud run 35997809909 step22）：
#     `_get_json` line 62 urlopen → `urllib.error.HTTPError: HTTP Error 502: Bad Gateway`
#     ⇒ 脚本 exit 1 ⇒ SECTOR_LEADERS 卡自 2026-09-22 18:15 停更（HEALTH_CHECK 连判 3 次 fail、
#       自愈派发 2 次皆无效，因为下一次仍打同一个 502 的 host）。
#   对照结论（cloud_fetch_v8.py _EM_HOSTS 注释，小九 2026-09-24 实测）：
#     同 host 重试 3 次 成功 1/17；**失败换 host 重试 成功 15/17** ⇒ 换 host 才是解药。
#   故此处与 cloud_fetch_v8.py 同源同语义地加 host 池；只改建连策略，不动任何取数口径。
EM_HOSTS = ("https://push2delay.eastmoney.com", "https://push2.eastmoney.com") + tuple(
    "https://%d.push2.eastmoney.com" % _i for _i in range(1, 13))


def log(msg):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print("[%s] %s" % (time.strftime("%H:%M:%S"), msg), flush=True)


def _get_json(url, timeout=20, retry=3, hosts=None):
    """东财 push2 请求（含重试）。

    🔴 2026-09-24 阿狸咪的工程师：**改为「换 host 重试」**（对照实验见 EM_HOSTS 注释）。
       · 未给 hosts 时行为**与旧版完全一致**（单 host + 退避 1.2s），向后兼容；
       · 给了 hosts 时，第 k 次尝试改用 hosts[k]，**保留原 path/query 只换域名**；
       · 退避同步调短为 0.6/1.1s（实测换 host 远胜空等，也给同轮其它任务让出预算）；
       · 解析失败 ⇒ 退回旧行为，绝不因此抛错。
    """
    last = None
    _path = ""
    if hosts:
        try:
            from urllib.parse import urlsplit, urlunsplit
            _sp = urlsplit(url)
            _path = urlunsplit(("", "", _sp.path, _sp.query, ""))
        except Exception:
            hosts = None
    delays = [0.6, 1.1]
    for i in range(retry):
        _u = url
        if hosts:
            _u = hosts[i % len(hosts)].rstrip("/") + _path
        try:
            req = urllib.request.Request(_u, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8", "replace"))
        except Exception as e:
            last = e
            if i < retry - 1:
                _d = delays[i] if i < len(delays) else delays[-1]
                if hosts:
                    print("  ⚠️ 东财 push2 抖动(%s) 尝试%d/%d: %s → %.1fs 后换 host 重试"
                          % (_u.split("/")[2], i + 1, retry, str(e)[:60], _d), flush=True)
                time.sleep(_d)
    raise last


def _read_window_js(path):
    if not os.path.exists(path):
        return None
    txt = io.open(path, encoding="utf-8", errors="ignore").read()
    i = txt.find("{")
    j = txt.rfind("}")
    if i < 0 or j <= i:
        return None
    try:
        return json.loads(txt[i:j + 1])
    except Exception:
        return None


def _cache_load(path):
    """读 JSON 缓存；任何异常返回 None（兜底路径绝不抛错）。"""
    try:
        with open(path, "rb") as f:
            return json.loads(f.read().decode("utf-8"))
    except Exception:
        return None


def _cache_save(path, obj):
    """原子写 JSON 缓存；失败仅记日志，不阻塞主流程。"""
    try:
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(json.dumps(obj, ensure_ascii=False).encode("utf-8"))
        os.replace(tmp, path)
    except Exception as e:
        log("cache save fail %s: %s" % (os.path.basename(path), str(e)[:60]))


# 🛡 2026-10-01 阿狸咪的工程师（第四层兜底·NeoData）：东财 push2 全家族 09-30 起对本机+云端
#   runner 全 HTTP 层 RemoteDisconnected（TCP/TLS 可建连、HTTP 请求即被掐），而 ①②③ 三层
#   兜底缓存需一次成功抓取才建立 ⇒ 东财断日缓存也缺 ⇒ 全板块 no_match/leaders 空（10-01
#   实测 4 板块 leaders 全 0、卡面龙头股位整段空白，主人令根治）。
#   NeoData「板块成分明细」（copilot.tencent.com/agenttool/v1/neodata）与 fetch_sector_rs.py
#   同源同 token 通道、实测可达；**仅在前三层全失效时启用**，任何失败 return None 不抛错。
#   节假日「今日」= 最近交易日（2026-10-01 与腾讯 qt.gtimg.cn 逐股核验 8/8 一致）。
NEODATA_URL = "https://copilot.tencent.com/agenttool/v1/neodata"
NEO_TOKEN_PATHS = (
    os.path.join(ROOT, "algorithms", ".neodata_token"),
    "E:/.workbuddy/skills/.neodata_token",
    os.path.expanduser("~/.workbuddy/.neodata_token"),
    os.path.expanduser("~/.workbuddy/skills/.neodata_token"),
)


def _neo_token():
    """NeoData token：环境变量 NEODATA_TOKEN 最优先（云端 secret 接线口，2026-10-05）；
    其次 algorithms/.neodata_token（视为权威不查时效），其余 JSON 缓存
    路径要求 saved_at 12h 内。全缺返回 None（调用方按无兜底降级，行为与旧版一致）。"""
    _env = os.environ.get("NEODATA_TOKEN")
    if _env:
        return _env
    for i, p in enumerate(NEO_TOKEN_PATHS):
        try:
            if not os.path.exists(p):
                continue
            with open(p) as f:
                cache = json.load(f)
            tok = cache.get("token") if isinstance(cache, dict) else None
            saved = cache.get("saved_at", 0) if isinstance(cache, dict) else 0
            if tok and (i == 0 or (time.time() - saved < 43200)):
                return tok
        except Exception:
            continue
    return None


def _neo_cons(name):
    """NeoData 板块成分兜底：返回与 fetch_cons 同构 rows（涨幅降序；调用方截 TOP_N）。
    仅前三层（东财在线/名单缓存/腾讯行情）全失效时调用；任何失败 return None 不抛错。
    表格行首带 '|' ⇒ split 空首元素：[1]=代码 [2]=名称 [4]=最新价 [6]=涨跌幅 [15]=主力净流入。"""
    import re as _re
    tok = _neo_token()
    if not tok:
        return None
    try:
        body = json.dumps({"query": "%s板块成分股今日涨幅前5" % name,
                           "channel": "neodata", "sub_channel": "workbuddy"}).encode("utf-8")
        req = urllib.request.Request(NEODATA_URL, data=body, method="POST", headers={
            "Authorization": "Bearer " + tok, "Content-Type": "application/json",
            "User-Agent": UA["User-Agent"]})
        with urllib.request.urlopen(req, timeout=40) as resp:
            d = json.loads(resp.read().decode("utf-8"))
        if not d.get("suc"):
            log("neo fail %s: %s" % (name, str(d)[:80]))
            return None
        rows = []
        for item in (d.get("data", {}).get("apiData", {}).get("apiRecall") or []):
            if item.get("type") != "板块成分明细":
                continue
            for line in (item.get("content") or "").split("\n"):
                cols = [x.strip() for x in line.split("|")]
                if len(cols) < 8 or ":" in cols[0]:
                    continue
                m = _re.match(r"^(\d{6})\.(SZ|SH|BJ)$", cols[1])
                if not m:
                    continue

                def _f(idx):
                    try:
                        return float(cols[idx].replace(",", ""))
                    except Exception:
                        return None
                chg = _f(6)
                if chg is None:
                    continue
                rows.append({"code": m.group(1), "name": cols[2], "price": _f(4),
                             "chg": chg, "main_net": _f(15)})
        rows.sort(key=lambda r: r["chg"], reverse=True)
        return rows or None
    except Exception as e:
        log("neo cons fail %s: %s" % (name, str(e)[:60]))
        return None


def _phase_of(s):
    d5 = s.get("pct_5d") or 0
    d20 = s.get("pct_20d") or 0
    if d5 > 3 and d20 > 5:
        return "主升"
    if d5 > 1.5 and d20 > -8:
        return "启动"
    if d5 < -1.5:
        return "退潮"
    if d20 < -8:
        return "底部"
    return "震荡"


# ═══ 🐢 2026-12-10 主人令：坡度型主线识别（与 index.html::__isSlopeSec、
#     algorithms/fetch_sector_rs.py::_is_slope 三处逐字一致）═══
# 起因：银行是全市场 60 日涨幅第一，却因 5 日 +0.02% 被 _phase_of 判「震荡」，
#   永远进不了主升/启动卡 ⇒ 慢牛在速度阈值下结构性隐形。本判据补「坡度」维度。
SLOPE_RULE_VER = 1


def _is_slope(s):
    """坡度型慢牛：60/90/180 日全为正 + 20 日与 5 日未破坏 + 日均斜率 ≤0.25%。"""
    d5 = s.get("pct_5d") or 0
    d20 = s.get("pct_20d") or 0
    d60 = s.get("pct_60d") or 0
    d90 = s.get("pct_90d") or 0
    d180 = s.get("pct_180d") or 0
    if not (d60 > 0 and d90 > 0 and d180 > 0):
        return False
    if d20 <= -3 or d5 <= -3:
        return False
    slope = d60 / 60.0
    return 0 < slope <= 0.25


def _norm(nm):
    for suf in LEVEL_SUFFIX:
        if nm.endswith(suf):
            return nm[:-1]
    return nm


def _resolve_bk(nm, exact, norm):
    """三档匹配板块代码：① 东财精确名 ② 去 Ⅰ/Ⅱ/Ⅲ 级后缀归一 ③ 人工别名表。
    返回 (bk, how)；how ∈ {exact, norm, alias:exact, alias:norm, ""}；全失败 (None, "")。"""
    if nm in exact:
        return exact[nm], "exact"
    k = _norm(nm)
    if k in norm:
        return norm[k], "norm"
    al = MANUAL_ALIAS.get(nm)
    if al:
        if al in exact:
            return exact[al], "alias:exact"
        ka = _norm(al)
        if ka in norm:
            return norm[ka], "alias:norm"
    return None, ""


def fetch_em_boards():
    """返回 (精确名映射, 归一名映射)。归一碰撞时优先 Ⅱ 级，其次先到先得。
    🛡 2026-09-30 小九：**本函数永不 raise**——东财全 host 断连（RemoteDisconnected）
    时回退 raw_data/em_boards_cache.json（成功轮全量回写、随 git 跨日累积）；
    缓存也没有则返回空映射（build 层按 no_match=1 明示保留板块），dict 断供根除。"""
    exact, norm = {}, {}
    global EM_BOARDS_SOURCE
    try:
        for pn in range(1, 9):
            url = ("%s/api/qt/clist/get?pn=%d&pz=100&po=1&np=1&fltt=2&invt=2"
                   "&fid=f3&fs=m:90+t:2&fields=f12,f14,f3" % (EM, pn))
            d = _get_json(url, hosts=EM_HOSTS)
            diff = ((d.get("data") or {}).get("diff")) or []
            if not diff:
                break
            for x in diff:
                nm, bk = x.get("f14"), x.get("f12")
                if nm and bk:
                    exact[nm] = bk
                    k = _norm(nm)
                    if k not in norm or nm.endswith("Ⅱ"):
                        norm[k] = bk
            total = (d.get("data") or {}).get("total") or 0
            if len(exact) >= total:
                break
            time.sleep(0.25)
    except Exception as e:
        log("⚠️ em boards 东财全 host 失败(%s) → 回退本地缓存" % str(e)[:70])
        cached = _cache_load(CACHE_BOARDS)
        if cached and cached.get("boards"):
            _boards = cached["boards"]
            exact.update(_boards)
            # 归一重建：Ⅱ 级优先（与在线逻辑同规则），其余先到先得
            for _pass in ("Ⅱ", None):
                for nm2, bk2 in _boards.items():
                    if _pass == "Ⅱ" and not nm2.endswith("Ⅱ"):
                        continue
                    if _pass != "Ⅱ" and nm2.endswith("Ⅱ"):
                        continue
                    k2 = _norm(nm2)
                    if k2 not in norm:
                        norm[k2] = bk2
            log("em boards cache: %d 条（updated=%s）" % (len(exact), cached.get("_updated", "?")))
            EM_BOARDS_SOURCE = "cache"
            return exact, norm
        log("em boards cache 无 ⇒ 本轮全部板块按 no_match 明示（结构不断供）")
        EM_BOARDS_SOURCE = "unavailable"
        return {}, {}
    if exact:
        _cache_save(CACHE_BOARDS, {"_updated": time.strftime("%Y-%m-%d %H:%M:%S"), "boards": exact})
        EM_BOARDS_SOURCE = "live"
    return exact, norm


def fetch_cons(bk):
    url = ("%s/api/qt/clist/get?pn=1&pz=400&po=1&np=1&fltt=2&invt=2"
           "&fid=f3&fs=b:%s&fields=f12,f14,f2,f3,f62" % (EM, bk))
    d = _get_json(url, hosts=EM_HOSTS)
    diff = ((d.get("data") or {}).get("diff")) or []
    # 🛡 2026-09-30 小九：成功轮全量回写成员名单缓存（code+name），供东财断连日
    #   腾讯行情兜底使用；随 git 跨 run/跨日累积。失败仅记日志不阻塞。
    _members = []
    for x in diff:
        _c, _n = x.get("f12"), x.get("f14")
        if _c and _n:
            _members.append({"code": str(_c), "name": str(_n)})
    if _members:
        _mc = _cache_load(CACHE_MEMBERS) or {}
        _mem_all = _mc.get("members") or {}
        _mem_all[bk] = _members
        _cache_save(CACHE_MEMBERS, {"_updated": time.strftime("%Y-%m-%d %H:%M:%S"), "members": _mem_all})
    rows = []
    for x in diff:
        code = x.get("f12")
        if not code:
            continue
        chg = x.get("f3")
        price = x.get("f2")
        if chg in (None, "-") or price in (None, "-", 0):
            continue
        try:
            chg = float(chg)
            price = float(price)
            mnet = float(x.get("f62")) if x.get("f62") not in (None, "-") else None
        except (TypeError, ValueError):
            continue
        rows.append({"code": code, "name": x.get("f14") or "",
                     "price": round(price, 2), "chg": round(chg, 2), "main_net": mnet})
    rows.sort(key=lambda r: r["chg"], reverse=True)
    return rows


def _tx_cons(members):
    """腾讯 qt.gtimg.cn 批量行情兜底（2026-09-30 小九；源与 fetch_us_hk_map 同，
    云端已验证可达）。members=[{code,name}]（东财 6 位代码）→ 与 fetch_cons 同结构 rows。
    腾讯行情无主力净额 ⇒ main_net=None（前端龙头股位只展示涨幅，不受影响）。"""
    def _txkey(c):
        c = str(c)
        if c.startswith(("sh", "sz")):
            return c
        return ("sh" if c[:1] in ("6", "9") else "sz") + c

    out = []
    keys = [_txkey(m["code"]) for m in members]
    tx_headers = {"User-Agent": UA["User-Agent"], "Referer": "https://gu.qq.com/"}
    for i in range(0, len(keys), 30):
        url = "https://qt.gtimg.cn/q=" + ",".join(keys[i:i + 30])
        req = urllib.request.Request(url, headers=tx_headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            txt = resp.read().decode("gbk", "replace")
        for line in txt.split(";"):
            line = line.strip()
            if '="' not in line:
                continue
            f = line.split('="', 1)[1].rstrip('";').split("~")
            if len(f) <= 3 or not f[3]:
                continue
            try:
                price = float(f[3])
                pct = float(f[32]) if len(f) > 32 and f[32] not in ("", "-") else 0.0
            except (ValueError, IndexError):
                continue
            if price <= 0:
                continue
            out.append({"code": f[2], "name": f[1], "price": round(price, 2),
                        "chg": round(pct, 2), "main_net": None})
        time.sleep(0.2)
    out.sort(key=lambda r: r["chg"], reverse=True)
    return out


# 🛡 2026-10-19 小九（龙头股「全部没数据」根治 · 一劳永逸）：
#   fr 强势板块名 = 同花顺行业名，可直接去同花顺取成分股名单（按涨幅降序），
#   彻底摆脱对东财 clist（云 runner 海外 IP 被封）的依赖。名单→腾讯行情取涨幅，
#   与现有缓存兜底同源同规则。任何失败 return None 不抛错（走后续 leaders_error 明示）。
def _ths_name_to_code(force=False):
    """同花顺行业名→代码映射（缓存轮回写）。返回 dict。"""
    import re as _re
    cache = _cache_load(THS_INDUSTRY_CACHE) or {}
    if not force and cache.get("map"):
        return cache["map"]
    try:
        t = _get_url_text(THS_LIST_URL)
        m = _re.findall(r'code/(\d{6})/?"[^>]*>([^<]{2,12})</a>', t)
        mp = {n: c for c, n in m}
        if mp:
            _cache_save(THS_INDUSTRY_CACHE, {"_updated": time.strftime("%Y-%m-%d %H:%M:%S"), "map": mp})
            return mp
    except Exception as e:
        log("ths industry list fail: %s" % str(e)[:50])
    return cache.get("map") or {}


def _ths_members_by_name(name):
    """同花顺行业名→成分股名单(按涨幅降序前20)，返回 [{code,name}] 或 None。"""
    import re as _re
    mp = _ths_name_to_code()
    code = mp.get(name)
    if not code:
        return None
    try:
        t = _get_url_text("https://q.10jqka.com.cn/thshy/detail/code/%s/order/desc/" % code)
        rows = _re.findall(r"<tr[^>]*>(.*?)</tr>", t, _re.S)
        out = []
        for tr in rows[1:]:
            # 真实结构：每行两只独立 <a>（代码链接带尾斜杠文本=代码；名字链接无尾斜杠
            # 且夹 target="_blank" 文本=中文名）。故取所有 stockpage href 拿代码，
            # 名字取锚文本里非纯数字那条。
            hrefs = _re.findall(r'stockpage\.10jqka\.com\.cn/(\d{6})', tr)
            if not hrefs:
                continue
            code6 = hrefs[0]
            names = _re.findall(r'stockpage\.10jqka\.com\.cn/\d+"?[^>]*>([^<]{2,8})</a>', tr)
            nm = next((n for n in names if not n.isdigit()), None)
            if nm:
                out.append({"code": code6, "name": nm})
        return out or None
    except Exception as e:
        log("ths members fail %s: %s" % (name, str(e)[:50]))
        return None


def _get_url_text(url, timeout=15, retry=3, sleep=2.0):
    last = None
    for i in range(retry):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("gbk", "replace")
        except Exception as e:
            last = e
            time.sleep(sleep + i)
    raise last


def fetch_cons_safe(bk):
    """双轮重试（东财）：每轮内部 _get_json 已带 3 重试；轮间 2.5s 缓冲防东财限流。
    🛡 2026-09-30 小九：东财两轮全断（RemoteDisconnected/502）时改走**腾讯成员缓存兜底**
    （名单来自 fetch_cons 成功轮回写的 raw_data/em_members_cache.json）；腾讯也失败才
    raise（走 leaders_error 明示保留路径）。绝不因东财单源断连而丢龙头股。"""
    last = None
    for rnd in range(2):
        try:
            return fetch_cons(bk)
        except Exception as e:
            last = e
            if rnd == 0:
                time.sleep(2.5)
    cached = _cache_load(CACHE_MEMBERS)
    ml = ((cached or {}).get("members") or {}).get(bk) or []
    if ml:
        try:
            rows = _tx_cons(ml)
            log("cons fallback(tencent) %s: %d rows（东财断连，名单缓存 updated=%s）"
                % (bk, len(rows), (cached or {}).get("_updated", "?")))
            return rows
        except Exception as e2:
            log("cons tencent fallback fail %s: %s" % (bk, str(e2)[:60]))
    raise last


def _compute_fr_sectors(fr_names, boards_exact, boards_norm, src_date):
    # ═══ 📊 2026-10-19 主人令：最终推荐 · 强势板块龙头股（同一管线扩展）═══
    #   需求原话：「把最终推荐这里显示的板块对应的龙头股写进去，跟着最终推荐日更」。
    #   板块清单 = data/FINAL_RECOMMEND_DATA.js 的 strong_sectors（相对强度 TOP，同花顺名空间，
    #   与 SECTOR_RS 同名空间 ⇒ _resolve_bk / MANUAL_ALIAS 直接复用）；个股 = 东财对应板块
    #   成分股当日涨幅前 5（与主升/启动卡同口径）。产物键 fr_sectors（与 sectors 平级）。
    #   兜底全复用：em_boards 双缓存 / 腾讯行情 / NeoData / 同款「同日保底锁」防云端洗回。
    #   🆕 2026-10-29 抽离为独立函数：build() 与 rebuild_fr_only(--fr-only) 共用同一份逻辑，
    #   保证 fr_sectors 永远跟随最新 FINAL_RECOMMEND_DATA.strong_sectors（一劳永逸根治时序 race）。
    fr_out = []
    if not fr_names:
        return fr_out
    if boards_exact is None:
        boards_exact, boards_norm = fetch_em_boards()
        log("fr em boards: exact=%d norm=%d" % (len(boards_exact), len(boards_norm)))
    # 同日保底锁底稿：上一版 fr_sectors（同 data_date 才有效，防跨日冒充）
    _prev_fr = {}
    if src_date:
        _prev_raw = _cache_load(OUT_RAW)
        if isinstance(_prev_raw, dict) and str(_prev_raw.get("data_date") or "")[:10] == src_date:
            for _p in (_prev_raw.get("fr_sectors") or []):
                if isinstance(_p, dict) and _p.get("name"):
                    _prev_fr[_p["name"]] = _p
    for nm in fr_names:
        bk, how = _resolve_bk(nm, boards_exact, boards_norm)
        if not bk:
            # 🛡 2026-10-20 小九（与主升/启动路径同款·code 行为一致）：东财无对应板块 ≠ 无龙头，
            #   fr 名即同花顺行业名 ⇒ 直取同花顺成分股 → 腾讯行情；仅同花顺也失败才 no_match。
            _thsm = _ths_members_by_name(nm)
            if _thsm:
                try:
                    _rows = _tx_cons(_thsm)
                    fr_out.append({"name": nm, "bk": None, "cons_count": len(_thsm),
                                   "leaders": _rows[:TOP_N], "match": "ths"})
                    time.sleep(0.3)
                    continue
                except Exception as _te:
                    log("fr ths quote fail %s: %s（回退 NeoData）" % (nm, str(_te)[:50]))
            _neo = _neo_cons(nm)
            if _neo:
                fr_out.append({"name": nm, "bk": None, "cons_count": len(_neo),
                               "leaders": _neo[:TOP_N], "match": "neodata"})
                continue
            fr_out.append({"name": nm, "bk": None, "cons_count": 0, "leaders": [],
                           "no_match": 1, "match": ""})
            log("fr no-match: %s（东财无对应板块；已保留 + no_match=1，请补 MANUAL_ALIAS）" % nm)
            continue
        try:
            cons = fetch_cons_safe(bk)
            if not cons:
                # 🛡 2026-10-29 小九（主人令「一劳永逸」配套）：东财 push2 被封时 fetch_cons_safe
                #   返回空列表却不抛异常 ⇒ 命中东财板的板块被洗成 0 龙头。空结果与异常同判，
                #   强制走同花顺/腾讯/NeoData 兜底，与「东财失败→同花顺兜底」哲学一致。
                raise RuntimeError("empty cons for %s" % str(bk))
            fr_out.append({"name": nm, "bk": bk, "cons_count": len(cons),
                           "leaders": cons[:TOP_N], "match": how})
        except Exception as e:
            # 🛡 2026-10-19 小九（龙头股「全部没数据」根治）：fetch_cons_safe 三层
            #   （东财在线/成员缓存/腾讯行情）全失效时，改用**同花顺行业名直取**成分股
            #   （fr 名即同花顺行业名，精确对应），名单→腾讯行情取涨幅。彻底摆脱对
            #   东财 clist（云 runner 海外 IP 被封）的依赖，新板块自动解析免 MANUAL_ALIAS。
            _thsm = _ths_members_by_name(nm)
            if _thsm:
                try:
                    _rows = _tx_cons(_thsm)
                    fr_out.append({"name": nm, "bk": bk, "cons_count": len(_thsm),
                                   "leaders": _rows[:TOP_N], "match": "ths"})
                    time.sleep(0.3)
                    continue
                except Exception as _te:
                    log("fr ths quote fail %s: %s（回退 NeoData）" % (nm, str(_te)[:50]))
            _neo = _neo_cons(nm)
            if _neo:
                fr_out.append({"name": nm, "bk": bk, "cons_count": len(_neo),
                               "leaders": _neo[:TOP_N], "match": "neodata"})
            else:
                fr_out.append({"name": nm, "bk": bk, "cons_count": 0, "leaders": [],
                               "leaders_error": 1, "match": how})
                log("fr cons fail %s(%s): %s —— 保留板块，个股留空待下轮补抓" % (nm, bk, str(e)[:60]))
        time.sleep(0.3)
    # 同日保底锁（与主升/启动同规则）：本轮空 + 上一版同日有 ⇒ 过继，防云端无 token 跑批洗回
    for x in fr_out:
        if x.get("leaders"):
            continue
        _pl = (_prev_fr.get(x["name"]) or {}).get("leaders") or []
        if _pl:
            x["leaders"] = _pl
            x["bk"] = (_prev_fr[x["name"]].get("bk"))
            x["cons_count"] = (_prev_fr[x["name"]].get("cons_count")) or len(_pl)
            x["match"] = "retained:" + (x.get("match") or "")
            log("fr retained %s: %d leaders（同 data_date=%s 自上一版过继，防洗回）"
                % (x["name"], len(_pl), src_date))
    return fr_out


# ═══ 🌡️ 2026-11-26 主人令：涨停热力 · 板块龙头股（个股类，置于「主升/启动板块·龙头股」上方）═══
#   需求原话（截图标注）：「涨停热力矩阵这卡我也想要［类似］最终推荐·强势板块龙头股这样的卡，
#   做好放暂未上架个股类 tab 的『主升/启动板块·龙头股』这卡上方」。
#   口径：板块清单 = data/LIMIT_UP_HEATMAP.js 当日涨停家数 TOP（剔除「其他」汇总桶，矩阵同源同序）；
#        个股 = 该规范板块对应东财行业板块**成分股并集**的当日涨幅前 5（与主升/启动、最终推荐两卡同口径）。
#   为什么必须展开：涨停矩阵的规范板块名（半导体/机器人/AI算力/白酒消费…）是它自己按关键词
#        归并出来的聚合名，东财与同花顺都**没有同名板块**（实测直接 _resolve_bk 必 no_match）⇒
#        先用 LU_BOARD_KW 展开成子板块关键词（与 fetch_limit_up_heatmap_v8.SECTOR_MAP 同一套归类），
#        再逐个子板块取成分股、按代码并集去重、统一按涨幅排序取前 5。
SRC_LU = os.path.join(ROOT, "data", "LIMIT_UP_HEATMAP.js")
LU_TOP_SECTORS = 6          # 当日涨停家数 TOP6（剔除「其他」）
# ⚠️ 这里写的是东财**板块基名**（去掉 Ⅰ/Ⅱ/Ⅲ 级后缀后精确相等才算命中），不是含词匹配：
#   实测含词匹配会把三级细分板块一起扫进来（关键词「自动化设」命中「电网自动化设备」、
#   「专用设备」命中「锂电专用设备」、「工程机械」命中「工程机械整机」）⇒ 一个板块被算 3 遍
#   且混入无关成分股。故一律精确基名匹配，多子板块合并只发生在同一规范板块内部。
LU_BOARD_KW = {
    "半导体":   ["半导体", "电子化学品", "元件", "其他电子"],
    "新能源车": ["汽车整车", "汽车零部件", "摩托车", "汽车服务"],
    "机器人":   ["通用设备", "专用设备", "自动化设备", "工程机械", "电机", "轨交设备"],
    "光伏":     ["光伏设备", "风电设备"],
    "军工":     ["航天装备", "航空装备", "地面兵装", "军工电子"],
    "消费电子": ["消费电子", "光学光电子", "家电零部件", "白色家电", "黑色家电", "照明设备",
                 "厨卫电器", "小家电"],
    "通信设备": ["通信设备", "通信服务"],
    "AI算力":   ["软件开发", "计算机设备", "IT服务", "互联网电商"],
    "医药":     ["化学制药", "中药", "生物制品", "医疗器械", "医疗服务", "医药商业", "动物保健"],
    "电力":     ["电力", "电网设备", "其他电源设备"],
    "地产链":   ["房地产开发", "装修装饰", "装修建材"],
    "白酒消费": ["白酒", "非白酒", "饮料乳品", "食品加工", "农产品加工", "调味发酵品",
                 "休闲食品", "烘焙食品", "软饮料"],
    "券商":     ["证券", "保险", "期货", "多元金融"],
    "固态电池": ["电池", "能源金属"],
}


def _lu_bks(name, exact, norm):
    """规范板块名 → 东财行业板块 BK 列表（多子板块合并）；展开不到再退回逐名解析。
    匹配口径：板块名去掉 Ⅰ/Ⅱ/Ⅲ 级后缀后与基名**精确相等**；同一基名的多级条目只取一条
    （Ⅱ 级优先，与 _resolve_bk 的同级碰撞规则一致）。"""
    bases = LU_BOARD_KW.get(name) or []
    picked = {}          # 基名 -> (bk, 是否Ⅱ级)
    for nm, bk in (exact or {}).items():
        base = _norm(nm)
        if base not in bases:
            continue
        lvl2 = nm.endswith("Ⅱ")
        cur = picked.get(base)
        if cur is None or (lvl2 and not cur[1]):
            picked[base] = (bk, lvl2)
    bks = [v[0] for v in picked.values()]
    if not bks:
        bk, how = _resolve_bk(name, exact or {}, norm or {})
        if bk:
            bks = [bk]
            log("lu 名直解: %s → %s(%s)" % (name, bk, how))
    return bks


def _compute_lu_sectors(boards_exact, boards_norm, src_date=""):
    #   与 _compute_fr_sectors 同范式：保留板块（失败也写明原因），同日保底锁防洗回。
    lu = _read_window_js(SRC_LU) or {}
    secs = lu.get("sectors") or []
    if not secs:
        log("lu: LIMIT_UP_HEATMAP 无 sectors ⇒ 本轮跳过涨停热力龙头节")
        return []
    rows = []
    for x in secs:
        nm = str(x.get("name") or "")
        if not nm or nm == "其他":       # 「其他」= 汇总桶（非单一主线），不进本卡
            continue
        data = x.get("data") or []
        today = int(data[-1] or 0) if data else 0
        s5 = int(sum([v or 0 for v in data[-5:]]) or 0) if data else 0
        rows.append({"name": nm, "today": today, "sum5": s5})
    rows.sort(key=lambda r: (-r["today"], -r["sum5"], r["name"]))
    rows = [r for r in rows if r["today"] > 0 or r["sum5"] > 0][:LU_TOP_SECTORS]
    if not rows:
        log("lu: 涨停矩阵全板块当日/近5日均为 0 ⇒ 本轮不产卡")
        return []
    if boards_exact is None:
        boards_exact, boards_norm = fetch_em_boards()
    # 同日保底锁底稿（同 data_date 才有效）
    _prev = {}
    if src_date:
        _pr = _cache_load(OUT_RAW)
        if isinstance(_pr, dict) and str(_pr.get("data_date") or "")[:10] == src_date:
            for _p in (_pr.get("lu_sectors") or []):
                if isinstance(_p, dict) and _p.get("name"):
                    _prev[_p["name"]] = _p
    out = []
    _fail_run = 0        # 连续失败计数（熔断用）
    # 🛡 2026-11-26（实测 17:16 东财断连时本节空转 165s）：板块列表都不在线（cache/unavailable）
    #   ⇒ 东财 clist 必然同断 ⇒ 直接熔断，后面子板块只走「成员缓存 → 腾讯行情」，不再每次干等 6 次重试。
    _degraded = (EM_BOARDS_SOURCE != "live")
    if _degraded:
        log("lu: em_boards_source=%s ⇒ 预熔断，子板块走成员缓存+腾讯行情" % EM_BOARDS_SOURCE)
    _mem_all = ((_cache_load(CACHE_MEMBERS) or {}).get("members") or {})

    def _cons_of(bk):
        nonlocal _fail_run, _degraded
        if not _degraded:
            try:
                cons = fetch_cons_safe(bk)
                if cons:
                    _fail_run = 0
                    return cons
                _fail_run += 1
            except Exception as e:
                _fail_run += 1
                log("lu cons fail %s: %s" % (bk, str(e)[:50]))
            if _fail_run >= 2 and not _degraded:
                _degraded = True
                log("lu 东财连续 %d 个子板块断连 ⇒ 熔断：后续子板块直接走成员缓存+腾讯行情" % _fail_run)
            if not _degraded:
                return []
        ml = _mem_all.get(bk) or []
        if not ml:
            return []
        try:
            return _tx_cons(ml)
        except Exception as e2:
            log("lu 腾讯兜底失败 %s: %s" % (bk, str(e2)[:50]))
            return []

    for r in rows:
        nm = r["name"]
        bks = _lu_bks(nm, boards_exact, boards_norm)
        merged, got = {}, False
        for bk in bks:
            cons = _cons_of(bk)
            if cons:
                got = True
            for c in cons:
                _c = str(c.get("code") or "")
                if not _c:
                    continue
                if _c not in merged or (c.get("chg") or 0) > (merged[_c].get("chg") or 0):
                    merged[_c] = c
            time.sleep(0.12)
        leaders = sorted(merged.values(), key=lambda z: z.get("chg") or -999, reverse=True)[:TOP_N]
        item = {"name": nm, "today": r["today"], "sum5": r["sum5"],
                "cons_count": len(merged), "leaders": leaders, "board_count": len(bks),
                "bk": (bks[0] if bks else None)}
        if not leaders:
            item["leaders_error" if got else "no_match"] = 1
            _pl = (_prev.get(nm) or {}).get("leaders") or []
            if _pl:
                item["leaders"] = _pl
                item["cons_count"] = (_prev[nm].get("cons_count") or len(_pl))
                item["match"] = "retained"
                item.pop("leaders_error", None)
                log("lu retained %s: %d leaders（同 data_date=%s 过继）" % (nm, len(_pl), src_date))
        if not item.get("leaders"):
            log("lu 空龙头: %s（子板块 %d 个；东财断连或该聚合名无对应板块）" % (nm, len(bks)))
        out.append(item)
    log("lu sectors: %s" % "、".join("%s(%d涨停/%d只)" % (x["name"], x["today"], x["cons_count"]) for x in out))
    return out


def build():
    rs = _read_window_js(SRC_RS)
    if not rs or not rs.get("sectors"):
        log("no SECTOR_RS sectors")
        return None
    _dd = rs.get("data_date")
    src_date = str(_dd)[:10] if _dd else ""
    # 审计追溯：本产物完全派生自 SECTOR_RS，记录其版本戳，便于判断是否与前端同源同批
    log("source SECTOR_RS: update_time=%s data_date=%s sectors=%d"
        % (rs.get("update_time"), rs.get("data_date"), len(rs.get("sectors") or [])))
    leaders_all = []
    for s in rs["sectors"]:
        nm = s.get("name")
        if not nm:
            continue
        ph = _phase_of(s)
        if ph not in PHASES:
            continue
        leaders_all.append({"name": nm, "phase": ph, "pct_5d": s.get("pct_5d"), "pct_20d": s.get("pct_20d")})
    _po = {"主升": 0, "启动": 1}
    leaders_all.sort(key=lambda x: (_po.get(x["phase"], 9), -(x.get("pct_5d") or 0)))
    log("phases: %s" % "、".join("%s(%s)" % (x["name"], x["phase"]) for x in leaders_all))
    # 🐢 坡度型慢牛清单（2026-12-10）：只做登记与展示，不参与 leaders 抓取，
    #   避免给「慢牛」硬塞龙头股（它的核心特征恰恰是没有个股爆点）。
    slope_out = []
    for s in rs["sectors"]:
        if not s.get("name") or not _is_slope(s):
            continue
        slope_out.append({
            "name": s["name"], "phase": _phase_of(s),
            "pct_5d": s.get("pct_5d"), "pct_20d": s.get("pct_20d"),
            "pct_60d": s.get("pct_60d"), "pct_90d": s.get("pct_90d"),
            "pct_180d": s.get("pct_180d"),
            "slope_per_day": round((s.get("pct_60d") or 0) / 60.0, 3),
        })
    slope_out.sort(key=lambda x: -(x.get("pct_60d") or 0))
    log("slope(坡度型): %s" % ("、".join(x["name"] for x in slope_out) or "无"))
    sectors_out = []
    n_fail = 0
    n_nomatch = 0
    n_neo = 0
    boards_exact = boards_norm = None   # 📊 2026-10-19：提升到外层，主升/启动与最终推荐两个 loop 共用一次板块列表抓取
    if leaders_all:
        boards_exact, boards_norm = fetch_em_boards()
        log("em boards: exact=%d norm=%d" % (len(boards_exact), len(boards_norm)))
        for x in leaders_all:
            nm = x["name"]
            bk, how = _resolve_bk(nm, boards_exact, boards_norm)
            if not bk:
                # 🛡 2026-10-20 小九（主人令「一劳永逸」）：东财无对应板块 ≠ 无龙头 ——
                #   SECTOR_RS 板块名即同花顺行业名，直取同花顺成分股 → 腾讯行情取涨幅，
                #   免 MANUAL_ALIAS 也能出龙头；仅当同花顺也取不到才判 no_match
                #   （前端明示「需人工别名表补」，两卡计数对齐）。
                _thsm = _ths_members_by_name(nm)
                if _thsm:
                    try:
                        _rows = _tx_cons(_thsm)
                        sectors_out.append({
                            "name": nm, "bk": None, "phase": x.get("phase", "主升"),
                            "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                            "cons_count": len(_thsm), "leaders": _rows[:TOP_N], "match": "ths",
                        })
                        time.sleep(0.3)
                        continue
                    except Exception as _te:
                        log("ths quote fail %s: %s（回退 NeoData）" % (nm, str(_te)[:50]))
                _neo = _neo_cons(nm)
                if _neo:
                    n_neo += 1
                    log("neo fallback %s: %d rows（东财板块映射缺失，NeoData 兜底）" % (nm, len(_neo)))
                    sectors_out.append({
                        "name": nm, "bk": None, "phase": x.get("phase", "主升"),
                        "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                        "cons_count": len(_neo), "leaders": _neo[:TOP_N], "match": "neodata",
                    })
                    continue
                # 🎯 2026-09-19 主人令·两卡对应：不再静默丢板块！保留 + no_match=1，
                #   前端明示「该板块在东财无对应行业板块，需人工别名表补」⇒ 两卡计数因此对齐。
                n_nomatch += 1
                log("no-match: %s（东财无对应板块；已保留 + no_match=1，请补 MANUAL_ALIAS）" % nm)
                sectors_out.append({
                    "name": nm, "bk": None, "phase": x.get("phase", "主升"),
                    "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                    "cons_count": 0, "leaders": [], "no_match": 1, "match": "",
                })
                continue
            try:
                cons = fetch_cons_safe(bk)
                if not cons:
                    # 🛡 2026-10-29 小九（主人令「一劳永逸」配套）：东财 push2 被封时
                    #   fetch_cons_safe 返回空列表却不抛异常 ⇒ 命中东财板的板块被洗成 0 龙头。
                    #   空结果与异常同判，强制走同花顺/腾讯/NeoData 兜底（与 fr 循环一致）。
                    raise RuntimeError("empty cons for %s" % str(bk))
            except Exception as e:
                # 🛡 2026-10-20 小九（主人令「还是没对应好，没备用方案么？」· 兜底对齐 fr 路径）：
                #   东财成分股断连（云 runner 海外 IP 对 push2 系列被封）时，改用**同花顺行业名
                #   直取**成分股（主升/启动名与 fr 同为同花顺名空间）→ 腾讯行情取涨幅，
                #   彻底摆脱对东财 clist 的依赖，新板块自动解析免 MANUAL_ALIAS；失败再走 NeoData。
                _thsm = _ths_members_by_name(nm)
                if _thsm:
                    try:
                        _rows = _tx_cons(_thsm)
                        sectors_out.append({
                            "name": nm, "bk": bk, "phase": x.get("phase", "主升"),
                            "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                            "cons_count": len(_thsm), "leaders": _rows[:TOP_N], "match": "ths",
                        })
                        time.sleep(0.3)
                        continue
                    except Exception as _te:
                        log("ths quote fail %s: %s（回退 NeoData）" % (nm, str(_te)[:50]))
                _neo = _neo_cons(nm)
                if _neo:
                    n_neo += 1
                    log("neo fallback %s(%s): %d rows（东财个股断连，NeoData 兜底）" % (nm, bk, len(_neo)))
                    sectors_out.append({
                        "name": nm, "bk": bk, "phase": x.get("phase", "主升"),
                        "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                        "cons_count": len(_neo), "leaders": _neo[:TOP_N], "match": "neodata",
                    })
                    continue
                n_fail += 1
                log("cons fail2 %s(%s): %s —— 保留板块，个股留空待下轮补抓" % (nm, bk, str(e)[:60]))
                sectors_out.append({
                    "name": nm, "bk": bk, "phase": x.get("phase", "主升"),
                    "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                    "cons_count": 0, "leaders": [], "leaders_error": 1, "match": how,
                })
                continue
            sectors_out.append({
                "name": nm, "bk": bk, "phase": x.get("phase", "主升"),
                "pct_5d": x.get("pct_5d"), "pct_20d": x.get("pct_20d"),
                "cons_count": len(cons), "leaders": cons[:TOP_N], "match": how,
            })
            time.sleep(0.3)
    # 🛡 2026-10-05 阿狸咪的工程师（主人令「不是都修好了吗？是被覆盖回去了吗？」· 跑批洗回第三次根治）：
    #   实证链：10-02 18:39 NeoData 兜底 4 板块×5 龙头全复活（f875d7dff2）→ 当晚 22:11/23:58
    #   云端 cn fetch（github-actions[bot]）用同款脚本重跑：云端无 NeoData token
    #   （E:/.workbuddy/skills/.neodata_token 仅本机；凭证禁入库）⇒ _neo_token()=None ⇒
    #   兜底静默跳过 ⇒ 空名单照常落仓把好数据洗回（neo_fallback_count 4→0、龙头 20→0）。
    #   修法（同日保底锁）：data_date 与上一版相同 ⇒ 该交易日龙头快照仍有效 ⇒ 本轮名单为空、
    #   上一版同名板块有名单的板块**过继** leaders（bk/cons_count 同步、match 前缀 retained:），
    #   记 retained_count 审计字段；**跨日不过继**（昨日涨幅榜不得冒充今日，防造假）。
    #   ⇒ 云端无 token 的跑批从此只能「保住已有的」，再也洗不回空的。
    n_retained = 0
    if src_date:
        _prev = _cache_load(OUT_RAW)
        _prev_secs = {}
        if isinstance(_prev, dict) and str(_prev.get("data_date") or "")[:10] == src_date:
            for _p in (_prev.get("sectors") or []):
                if isinstance(_p, dict) and _p.get("name"):
                    _prev_secs[_p["name"]] = _p
        for x in sectors_out:
            if x.get("leaders"):
                continue
            _pl = (_prev_secs.get(x["name"]) or {}).get("leaders") or []
            if not _pl:
                continue
            _pv = _prev_secs[x["name"]]
            x["leaders"] = _pl
            x["bk"] = _pv.get("bk")
            x["cons_count"] = _pv.get("cons_count") or len(_pl)
            x["match"] = "retained:" + (x.get("match") or _pv.get("match") or "")
            if x.pop("no_match", None):
                n_nomatch = max(0, n_nomatch - 1)
            if x.pop("leaders_error", None):
                n_fail = max(0, n_fail - 1)
            n_retained += 1
            log("retained %s: %d leaders（同 data_date=%s 自上一版过继，防洗回）"
                % (x["name"], len(_pl), src_date))

    # ═══ 📊 2026-10-19 主人令：最终推荐 · 强势板块龙头股（同一管线扩展）═══
    #   需求原话：「把最终推荐这里显示的板块对应的龙头股写进去，跟着最终推荐日更」。
    #   板块清单 = data/FINAL_RECOMMEND_DATA.js 的 strong_sectors（相对强度 TOP，同花顺名空间，
    #   与 SECTOR_RS 同名空间 ⇒ _resolve_bk / MANUAL_ALIAS 直接复用）；个股 = 东财对应板块
    #   成分股当日涨幅前 5（与主升/启动卡同口径）。产物键 fr_sectors（与 sectors 平级）。
    #   兜底全复用：em_boards 双缓存 / 腾讯行情 / NeoData / 同款「同日保底锁」防云端洗回。
    fr_out = []
    fr_names = []
    try:
        _fr = _read_window_js(os.path.join(ROOT, "data", "FINAL_RECOMMEND_DATA.js"))
        fr_names = [str(x) for x in ((_fr or {}).get("strong_sectors") or []) if x]
    except Exception as _fe:
        log("FINAL_RECOMMEND 读取失败（强势板块龙头节跳过）: %s" % str(_fe)[:60])
    # 📊 2026-10-19/10-29：fr_sectors 生成抽离至 _compute_fr_sectors（与 --fr-only 共用，
    #   保证 fr_sectors 永远跟随最新 FINAL_RECOMMEND_DATA.strong_sectors，消除 A批/D批 时序 race）
    fr_out = _compute_fr_sectors(fr_names, boards_exact, boards_norm, src_date)
    # 🌡️ 2026-11-26 主人令：涨停热力 · 板块龙头股（同管线扩展，产物键 lu_sectors）
    lu_out = _compute_lu_sectors(boards_exact, boards_norm, src_date)

    # 🛡 2026-09-25 阿狸咪的工程师（主人令「改好直接上线」· 卡面假刷新根治）：
    #   原口径 `"update_time": time.strftime(...)` = **本脚本落盘时刻**，与数据日期无关。
    #   实测后果：卡面「更新于」永远显示成今晚上次构建时间，而内容可能仍是 T-1
    #   （09-25 19:44 那轮SECTOR_LEADERS.js 的 update_time=09-25 19:44 但 data_date=09-24），
    #   主人据此判定「数据已刷新」⇒ 正是「今天有 t+1 数据、怎么全部没更新」的直接成因。
    #   修法（不造假原则）：update_time 一律取**源数据时间**（SECTOR_RS 的 update_time，
    #   与「板块资金趋势」卡同源同规则）；源缺失时才退回构建时刻，并显式写入
    #   `republish_time` 供排障。数据日期仍取 src_date，两者语义分离、不再混淆。
    _src_ut = ""
    try:
        if isinstance(rs, dict):
            _src_ut = rs.get("update_time") or ""
    except Exception:
        _src_ut = ""
    _built_ut = time.strftime("%Y-%m-%d %H:%M:%S")
    payload = {
        "update_time": _src_ut or _built_ut,
        "republish_time": _built_ut,
        "data_date": src_date, "rule_ver": PHASE_RULE_VER, "top_n": TOP_N,
        "source": ("东方财富(push2delay) 板块成分股 + 同花顺 SECTOR_RS 板块周期"
                   + (" + 腾讯NeoData 板块成分明细（东财 push2 封禁兜底 %d 板块）" % n_neo if n_neo else "")),
        "phase": "主升+启动", "sector_count": len(sectors_out), "sectors": sectors_out,
        "fr_count": len(fr_out), "fr_sectors": fr_out,
        "lu_count": len(lu_out), "lu_sectors": lu_out,
        # 🐢 2026-12-10 坡度型慢牛（与 _is_slope 同规则）：只登记、不改 phase 语义，
        #   银行这类「5 日几乎不动但 60/90/180 日全为正」的慢牛由此可被看见。
        "slope_rule_ver": SLOPE_RULE_VER,
        "slope_count": len(slope_out), "slope_sectors": slope_out,
        "nomatch_count": n_nomatch, "leaders_fail_count": n_fail,
        "neo_fallback_count": n_neo,
        "retained_count": n_retained,
        "em_boards_source": EM_BOARDS_SOURCE,
        "note": "板块清单与 phase/pct_5d/pct_20d 直接取自 SECTOR_RS（与前端「板块资金趋势」卡同源同规则）；"
                "个股涨幅/价格为东方财富实时口径；leaders_error=1=个股行情本轮抓取失败待补抓；"
                "no_match=1=该板块在东财无对应行业板块（需补 MANUAL_ALIAS）；match 记录匹配方式(exact/norm/alias:*)",
    }
    with open(OUT_RAW, "wb") as f:
        f.write(json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"))
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with open(OUT_JS, "wb") as f:
        f.write(b"window.SECTOR_LEADERS = " + body + b";\n")
    _cnt = {}
    for x in sectors_out:
        p = x.get("phase", "主升")
        _cnt.setdefault(p, [0, 0])
        _cnt[p][0] += 1 if x.get("leaders") else 0
        _cnt[p][1] += 1
    log("OK %s js_bytes=%d leaders_fail=%d no_match=%d neo_fallback=%d retained=%d" % (
        " ".join("%s(%d/%d)" % (p, v[0], v[1]) for p, v in sorted(_cnt.items(), key=lambda kv: _po.get(kv[0], 9))),
        len(body), n_fail, n_nomatch, n_neo, n_retained))
    return payload


def rebuild_fr_only():
    # 🆕 2026-10-29 主人令「一劳永逸」：仅重算 fr_sectors（强势板块龙头股），
    #   不碰 sectors 部分、不复跑全量网络。读取磁盘现有 SECTOR_LEADERS.js，
    #   用**最新** FINAL_RECOMMEND_DATA.strong_sectors 刷新 fr_sectors 后原地回写。
    #   用途：final_recommend.py 落盘 FINAL 后挂链调用，彻底消除
    #   「SECTOR_LEADERS 在 A 批读上一轮 FINAL / FINAL 在 D 批末；早盘 FINAL 重算未触发
    #   SECTOR_LEADERS 重算 ⇒ 新晋强板块次日仍显示『上游字典尚未收录』」的时序 race。
    #   若磁盘无现有 SECTOR_LEADERS.js（首次/被删），退回全量 build() 兜底。
    _existing = _read_window_js(OUT_JS)
    if not isinstance(_existing, dict) or not _existing.get("sectors"):
        log("rebuild_fr_only: 无现有 SECTOR_LEADERS.js ⇒ 退回全量 build()")
        return build()
    src_date = str(_existing.get("data_date") or "")[:10]
    # 最新 FINAL strong_sectors（fr 板块清单的唯一权威来源）
    fr_names = []
    try:
        _fr = _read_window_js(os.path.join(ROOT, "data", "FINAL_RECOMMEND_DATA.js"))
        fr_names = [str(x) for x in ((_fr or {}).get("strong_sectors") or []) if x]
    except Exception as _fe:
        log("rebuild_fr_only: FINAL 读取失败（保持原 fr_sectors）: %s" % str(_fe)[:60])
        return _existing
    if not fr_names:
        log("rebuild_fr_only: FINAL 无 strong_sectors（保持原 fr_sectors）")
        return _existing
    boards_exact, boards_norm = fetch_em_boards()
    log("rebuild_fr_only: fr strong_sectors=%d（来自最新 FINAL_RECOMMEND）" % len(fr_names))
    fr_out = _compute_fr_sectors(fr_names, boards_exact, boards_norm, src_date)
    _existing["fr_sectors"] = fr_out
    _existing["fr_count"] = len(fr_out)
    _existing["republish_time"] = time.strftime("%Y-%m-%d %H:%M:%S")
    _existing["note"] = ((_existing.get("note") or "")
                         + " | fr_sectors 已于 %s 跟随 FINAL 重算(一劳永逸)" % _existing["republish_time"])
    _raw_txt = json.dumps(_existing, ensure_ascii=False, indent=2).encode("utf-8")
    with open(OUT_RAW, "wb") as f:
        f.write(_raw_txt)
    _body = json.dumps(_existing, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with open(OUT_JS, "wb") as f:
        f.write(b"window.SECTOR_LEADERS = " + _body + b";\n")
    log("rebuild_fr_only OK js_bytes=%d fr_count=%d" % (len(_body), len(fr_out)))
    return _existing


if __name__ == "__main__":
    # 🆕 2026-10-29 主人令「一劳永逸」：--fr-only 仅重算 fr_sectors（见 rebuild_fr_only），
    #   供 final_recommend.py 落盘 FINAL 后挂链调用，消除 A批/D批 时序 race。
    if "--fr-only" in sys.argv:
        _res = rebuild_fr_only()
        if not isinstance(_res, dict):
            print("::error title=v8-sector-leaders-fr-only::rebuild_fr_only 未产出 payload"
                  "（全量 build 兜底也失败）—— 本轮 fr_sectors 未更新；请检查上游。")
            raise SystemExit(1)
        print("OK fr-only done fr_count=%d" % len(_res.get("fr_sectors") or []))
        raise SystemExit(0)
    # 🛡 2026-09-24 阿狸咪的工程师（主人令「一劳永逸」· 红卡停更根治）：
    #   原为裸 `build()`：build() 内部在「SECTOR_RS 无 sectors」时 return None，
    #   而进程**仍以 0 退出** ⇒ 上层 run_algorithms 视为成功、failed_scripts 不记
    #   ⇒ 与产卡侧 save() 的静默跳过叠加，表现为「SECTOR_LEADERS 卡永久停在旧日期
    #   而整条算法链全绿」。实测铁证：raw_data/sector_leaders.json 停在
    #   2026-09-22 18:15（data_date 09-21），同轮 algo_run_report.json 却是 ok=1/fail=0。
    #   修法：空返回时显式打 ::error:: 并**非零退出**，让失败计入账本、Actions 标红。
    #   仅在「不写盘」路径上新增可见性，不改口径、不动任何好数据。
    _res = build()
    if not _res:
        print("::error title=v8-sector-leaders-no-data::SECTOR_LEADERS 构建返回空"
              "（SECTOR_RS 无 sectors 或全部板块均未产出）——本轮不写盘，"
              "卡片保持上一次成功日期；请检查上游 fetch_sector_rs 是否正常产出。")
        raise SystemExit(1)
