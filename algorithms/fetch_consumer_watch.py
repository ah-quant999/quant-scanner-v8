#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""消费观测池数据层（2026-12-10 新建 · 主人令「按 C 办」）

产出 data/CONSUMER_WATCH.js，供前端「消费观测」卡读取。

=====================================================================
口径说明（重要，禁止随意改）
=====================================================================
1. 股息率 dy
   口径 = 近 12 个月【已实施】现金分红合计（每股，税前）÷ 当前价。
   数据源 = raw_data/div_quality/fhps_{报告期}.csv 的「现金分红-现金分红比例」(每10股派息，元)
            → /10 得每股派息，按「除权除息日」落在近 370 天内累加。
   为什么不直接用 csv 里的「现金分红-股息率」列：
      那一列是按【方案公告时股价】算的，放半年就失真；本文件用当期价重算，与
      gen_longline_pool.py 的 dy 口径一致（那边是 dps_ttm / px）。

2. 估值 pe / pb
   数据源 = 腾讯行情 qt.gtimg.cn 单批多股快照。
   字段位：f[39] = 市盈率(TTM)，f[46] = 市净率，f[3] = 现价，f[32] = 涨跌%，
          f[38] = 换手率，f[43] = 振幅，f[44] = 流通市值(亿)。
   实测交叉核对（2026-12-10 收盘）：茅台 f[39]=23.21、f[43]=1.46%、
          f[44]=19070.24 亿，与公开数据一致 ⇒ 字段位正确。

3. 估值分位 pe_pct / pb_pct —— **本文件不伪造**
   A股【个股】历史 PE/PB 序列目前无可用数据源：
     · akshare 1.18.64 只有指数版（stock_index_pe_lg / stock_index_pb_lg），
       没有 stock_a_indicator_lg（个股版已在当前版本移除）。
     · 东财 push2 / clist 在本机被代理拦截（ProxyError / RemoteDisconnected）。
   因此本文件改为【自建快照累积】：每次运行把当日 pe/pb 追加进
   raw_data/consumer_val_history.json，快照数达到 MIN_HIST 天后才开始输出分位。
   快照不足时 pe_pct/pb_pct 一律为 null，并在 hist_days 里如实给出已累积天数。
   ⇒ 前端必须把 null 渲染成「累积中 n/N」，**不允许**用价格分位或池内排名冒充。

4. 不做什么
   · 不做飞天批价：全仓无数据源，硬加只能填假数据（主人明确否决）。
   · 不做买卖信号：本卡是观测卡，不是策略卡。
=====================================================================
"""

import csv
import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw_data"
DATA = ROOT / "data"
DIVDIR = RAW / "div_quality"
HIST = RAW / "consumer_val_history.json"
OUT = DATA / "CONSUMER_WATCH.js"

MIN_HIST = 60          # 分位最少快照天数（约 3 个自然月）
TTM_DAYS = 370         # 股息率回看窗口

# 消费观测池：白酒 8 + 食品饮料 6 + 家电 6 = 20
# 选股原则：各细分行业市值/营收前列，且为 A 股（不含港股）。
POOL = [
    ("600519", "贵州茅台", "白酒"),
    ("000858", "五粮液", "白酒"),
    ("000568", "泸州老窖", "白酒"),
    ("600809", "山西汾酒", "白酒"),
    ("002304", "洋河股份", "白酒"),
    ("000596", "古井贡酒", "白酒"),
    ("603369", "今世缘", "白酒"),
    ("600779", "水井坊", "白酒"),
    ("603288", "海天味业", "食品饮料"),
    ("600887", "伊利股份", "食品饮料"),
    ("000895", "双汇发展", "食品饮料"),
    ("002507", "涪陵榨菜", "食品饮料"),
    ("603517", "绝味食品", "食品饮料"),
    ("600872", "中炬高新", "食品饮料"),
    ("000651", "格力电器", "家电"),
    ("000333", "美的集团", "家电"),
    ("600690", "海尔智家", "家电"),
    ("600060", "海信视像", "家电"),
    ("002508", "老板电器", "家电"),
    ("002032", "苏泊尔", "家电"),
]


def mkt(code: str) -> str:
    """6 位代码 → 腾讯前缀。沪市 6 开头，其余深市。"""
    return ("sh" if code.startswith("6") else "sz") + code


# ------------------------------------------------------------------ 股息率
def _parse_date(s: str):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d")
    except Exception:
        return None


def build_dps_ttm(codes, today):
    """返回 ({code: dps_impl}, {code: dps_ann})，单位元/股（税前）。

    dps_impl = 除权除息日落在近 370 天内的【已实施】方案累加 → 严格 TTM 口径
    dps_ann  = 除权除息日为空或晚于今日的【已公告未实施】方案累加 → 前瞻增量

    为什么要拆两列（2026-12-10 实测教训）：
      茅台 2025 年度 280.2423 元/10股（除权 2026-06-26）已实施 ⇒ dy = 1.84%；
      而 2026 中期 320.02 亿预案（约 25.5 元/股）在 fhps_20260630.csv 里
      方案进度仍是「预披露」、现金分红比例为空 ⇒ 抓不到金额。
      团队基本面报告用的 3.41% 是【含该中期预案】的前瞻口径。
      两个数都对，但含义不同 —— 混成一列会让人以为谁算错了。
      ⇒ 分列输出，前端各标各的口径，绝不合并。
    """
    lo = today - timedelta(days=TTM_DAYS)
    impl, ann = {}, {}
    files = sorted(DIVDIR.glob("fhps_*.csv"))
    if not files:
        print("[WARN] 未找到 fhps_*.csv，股息率将全部为 null")
        return impl, ann
    for p in files:
        try:
            with open(p, "r", encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    code = (row.get("代码") or "").strip().zfill(6)
                    if code not in codes:
                        continue
                    prog = row.get("方案进度") or ""
                    try:
                        per10 = float(row.get("现金分红-现金分红比例") or 0)
                    except Exception:
                        continue
                    if per10 <= 0:
                        continue
                    ex = _parse_date(row.get("除权除息日") or "")
                    if "实施" in prog:
                        if ex and lo <= ex <= today:
                            impl[code] = impl.get(code, 0.0) + per10 / 10.0
                    elif ("预案" in prog) or ("预披露" in prog) or ("董事会" in prog):
                        # 未实施：除权日为空，或尚未到除权日
                        if (not ex) or ex > today:
                            ann[code] = ann.get(code, 0.0) + per10 / 10.0
        except Exception as e:
            print(f"[WARN] 读取 {p.name} 失败: {e}")
    return impl, ann


# ------------------------------------------------------------------ 行情
def fetch_quotes(codes):
    """腾讯批量快照。返回 {code: {...}}。"""
    out = {}
    q = ",".join(mkt(c) for c in codes)
    url = "https://qt.gtimg.cn/q=" + q
    try:
        r = requests.get(url, timeout=15,
                         headers={"User-Agent": "Mozilla/5.0", "Referer": "https://gu.qq.com/"})
        r.encoding = "gbk"
    except Exception as e:
        print(f"[ERROR] 腾讯行情请求失败: {e}")
        return out

    for line in r.text.split(";"):
        if "~" not in line:
            continue
        f = line.split("~")
        if len(f) < 47:
            continue
        code = (f[2] or "").strip()
        if not code:
            continue

        def num(i):
            try:
                v = float(f[i])
                return v
            except Exception:
                return None

        out[code] = {
            "name": (f[1] or "").strip().replace(" ", ""),
            "px": num(3),
            "chg": num(32),
            "pe": num(39),
            "pb": num(46),
            "turnover": num(38),
            "amplitude": num(43),
            "float_mv_yi": num(44),
            "quote_time": (f[30] or "").strip(),
        }
    return out


# ------------------------------------------------------------------ 快照累积
def load_hist():
    if HIST.exists():
        try:
            return json.loads(HIST.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_hist(h):
    HIST.parent.mkdir(parents=True, exist_ok=True)
    # 只保留近 800 个交易日快照，避免无限膨胀
    keys = sorted(h.keys())
    if len(keys) > 800:
        for k in keys[:-800]:
            h.pop(k, None)
    HIST.write_text(json.dumps(h, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def pct_of(series, value):
    """value 在 series 中的历史分位（0~1）。样本不足返回 None。"""
    vals = [x for x in series if x is not None]
    if len(vals) < MIN_HIST or value is None:
        return None
    less = sum(1 for x in vals if x < value)
    eq = sum(1 for x in vals if x == value)
    return round((less + 0.5 * eq) / len(vals), 4)


def main():
    today = datetime.now()
    date_key = today.strftime("%Y-%m-%d")
    codes = [c for c, _, _ in POOL]
    code_set = set(codes)

    quotes = fetch_quotes(codes)
    if not quotes:
        print("[FATAL] 行情全空，放弃本次更新（保留旧产物）")
        return 1

    dps_impl, dps_ann = build_dps_ttm(code_set, today)

    # 累积快照
    hist = load_hist()
    snap = hist.get(date_key) or {}
    for c, q in quotes.items():
        if q.get("pe") is not None or q.get("pb") is not None:
            snap[c] = {"pe": q.get("pe"), "pb": q.get("pb")}
    if snap:
        hist[date_key] = snap
        save_hist(hist)

    # 组装
    items = []
    for code, name, ind in POOL:
        q = quotes.get(code) or {}
        px = q.get("px")
        d_impl = dps_impl.get(code)
        d_ann = dps_ann.get(code)
        dy = round(d_impl / px * 100, 2) if (d_impl and px and px > 0) else None
        # 前瞻口径：已实施 + 已公告未实施。无预案增量时给 null，不复制 dy 冒充
        dy_ann = (round((d_impl + d_ann) / px * 100, 2)
                  if (d_impl and d_ann and px and px > 0) else None)

        pe_series = [hist[k].get(code, {}).get("pe") for k in sorted(hist) if code in hist.get(k, {})]
        pb_series = [hist[k].get(code, {}).get("pb") for k in sorted(hist) if code in hist.get(k, {})]

        pe, pb = q.get("pe"), q.get("pb")
        # PE 失真拦截（2026-12-10 实测）：
        #   绝味食品 PE=-20.18（亏损，PE 无意义）
        #   洋河股份 PE=946.58（净利接近零，PE 被极小分母放大）
        #   ⇒ 这两种值禁止进分位计算，也不要在卡面当「便宜/贵」读，标 flag 交给前端降级展示。
        flag = None
        if pe is not None and pe <= 0:
            flag = "亏损·PE无意义"
        elif pe is not None and pe > 200:
            flag = "PE失真·分母过小"
        pe_ok = pe if (flag is None) else None

        items.append({
            "code": code,
            "name": q.get("name") or name,
            "ind": ind,
            "px": px,
            "chg": q.get("chg"),
            "dy": dy,
            "dy_ann": dy_ann,
            "dps_ttm": round(d_impl, 4) if d_impl else None,
            "dps_ann": round(d_ann, 4) if d_ann else None,
            "pe": pe,
            "pb": pb,
            "pe_flag": flag,
            "pe_pct": pct_of(pe_series, pe_ok),
            "pb_pct": pct_of(pb_series, pb),
            "turnover": q.get("turnover"),
            "float_mv_yi": q.get("float_mv_yi"),
        })

    hist_days = len([k for k in hist if any(c in hist[k] for c in code_set)])

    # 行业聚合（等权中位，供卡面副标题用）
    by_ind = {}
    for it in items:
        by_ind.setdefault(it["ind"], []).append(it)

    def _med(vals):
        vals = sorted(v for v in vals if v is not None)
        if not vals:
            return None
        n = len(vals)
        return round(vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2, 2)

    inds = []
    for k, arr in by_ind.items():
        inds.append({
            "ind": k,
            "n": len(arr),
            "dy_med": _med([x["dy"] for x in arr]),
            "pe_med": _med([x["pe"] for x in arr]),
            "pb_med": _med([x["pb"] for x in arr]),
            "chg_med": _med([x["chg"] for x in arr]),
        })
    inds.sort(key=lambda x: -(x["chg_med"] or -999))

    payload = {
        "update_time": today.strftime("%Y-%m-%d %H:%M:%S"),
        "data_date": date_key,
        "source": "腾讯行情(pe/pb/px) + 巨潮分红(fhps_ttm) + 自建快照分位",
        "pool_size": len(POOL),
        "hist_days": hist_days,
        "min_hist": MIN_HIST,
        "pct_ready": hist_days >= MIN_HIST,
        "rule_ver": 1,
        "items": items,
        "industries": inds,
        "note": (
            "dy = 近12个月【已实施】现金分红(税前)÷现价，与长线池同口径；"
            "dy_ann = 已实施+【已公告未实施】预案÷现价，为前瞻口径（无预案增量时为 null）。"
            "两者含义不同不可混用——茅台 dy 约1.8%、含2026中期320亿预案的前瞻约3.4%，"
            "团队报告用的 3.41% 属后者。"
            "pe/pb 为腾讯实时快照（pe 为 TTM）。"
            + ("估值分位已可用。" if hist_days >= MIN_HIST
               else f"估值分位累积中（{hist_days}/{MIN_HIST} 个交易日），未达阈值前一律 null，不用价格分位或池内排名替代。")
            + "不含飞天批价——无数据源，不填假数据。"
        ),
    }

    DATA.mkdir(parents=True, exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=1)
    OUT.write_text("window.CONSUMER_WATCH = " + body + ";\n", encoding="utf-8")

    ok_dy = sum(1 for i in items if i["dy"] is not None)
    ok_pe = sum(1 for i in items if i["pe"] is not None)
    print(f"[OK] CONSUMER_WATCH 写入 {OUT.relative_to(ROOT)}")
    print(f"     池 {len(POOL)} 只 | 股息率有效 {ok_dy} | PE 有效 {ok_pe} | 分位快照 {hist_days}/{MIN_HIST}")
    for it in items[:5]:
        print(f"     {it['code']} {it['name']:<6} 价{it['px']} 股息率{it['dy']}% PE{it['pe']} PB{it['pb']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
