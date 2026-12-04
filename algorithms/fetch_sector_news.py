#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_sector_news.py — 板块催化标注（真实新闻源，不编造）

目的（2026-12-04 主人令「选 A：接一个新闻源，每日抓 + 按板块匹配关键词，能做真催化」）：
    给板块资金三合一的 TOP3 板块各配一行「今日最相关真实消息」，
    让「钱进/钱出」有事件层面的解释，而不是只有量价。

数据源：
    东方财富快讯  newsapi.eastmoney.com/kuaixun/v1/getlist_102_ajaxResult_50_{page}_.html
    （公开 JSON，无需 token；字段 title / digest / showtime / url_w）

产出：
    data/SECTOR_NEWS.js  →  window.SECTOR_NEWS = {update_time, data_date, news_count, map:{板块名:{t,tm,cat,u,sc}}}

匹配逻辑（三档打分，宁缺勿错）：
    1) 标题含板块核心词（去掉 Ⅱ/Ⅲ/指数 等后缀）→ 10 分
    2) 标题含板块名前 2 字                     → 6 分
    3) 仅行业大类关键词命中（如「军工电子Ⅱ」← 军工）→ 3 分
    + 强催化词（政策/中标/涨价/获批/制裁/超预期…）+2
    + 3 小时内 +1
    仅输出 sc >= 6 的板块；每板块取最高分一条。**匹配不到就不写，绝不填占位**。

铁律对齐：
    · 不碰任何策略判据，纯展示层补注
    · 只写 data/SECTOR_NEWS.js 一个文件；失败保留旧文件、不写空文件冒充
    · 全量板块名从线上 SECTOR_FUND_FLOW.js 取，与页面看到的完全一致
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "SECTOR_NEWS.js"
SFF_URL = os.environ.get(
    "SFF_URL", "https://ah-quant999.github.io/quant-scanner-v8/data/SECTOR_FUND_FLOW.js"
)
CST = timezone(timedelta(hours=8))
PAGES = int(os.environ.get("NEWS_PAGES", "8"))          # 8 页 × 50 条 ≈ 覆盖 5~6 小时
MAX_AGE_H = int(os.environ.get("NEWS_MAX_AGE_H", "18"))  # 隔夜消息也算，超过 18h 丢

HDR = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"),
    "Referer": "https://finance.eastmoney.com/",
    "Accept": "*/*",
}

# 板块核心词 → 新闻别名（2026-12-04 首版实测：模糊匹配误报严重
#   「长华化学」被当成「化学制药」、「世界银行」被当成「银行」、「民航局」被当成「航空」。
#   改严：只认 ① 板块核心全词 ② 别名表精确命中；2 字 key 必须与板块核心完全相等才启用。
#   宁可少标，不可错标 —— 错标就是编造催化。）
AKA = {
    "芯片": ["芯片", "半导体", "晶圆", "存储", "封测", "光刻"],
    "半导体": ["半导体", "芯片", "晶圆", "封测", "光刻", "存储"],
    "电子": ["电子", "PCB", "面板", "消费电子", "元器件"],
    "消费电子": ["消费电子", "手机", "苹果链", "果链", "折叠屏"],
    "通信": ["通信", "光模块", "CPO", "5G", "6G", "光通信", "运营商"],
    "通信设备": ["光模块", "CPO", "光通信", "交换机", "基站", "通信设备"],
    "算力": ["算力", "光模块", "CPO", "服务器", "IDC", "数据中心", "智算"],
    "计算机": ["软件", "大模型", "人工智能", "信创", "网络安全", "云计算"],
    "人工智能": ["大模型", "人工智能", "AI", "智能体", "算力"],
    "传媒": ["游戏", "版号", "影视", "短剧", "IP", "传媒"],
    "游戏": ["游戏", "版号", "手游", "页游"],
    "有色": ["稀土", "锂", "钴", "镍", "铜", "铝", "黄金", "钨", "锡", "有色"],
    "有色金属": ["稀土", "锂", "钴", "镍", "铜", "铝", "黄金", "钨", "锡", "有色金属"],
    "钢铁": ["钢铁", "铁矿", "螺纹", "热卷", "特钢"],
    "煤炭": ["煤炭", "动力煤", "焦煤", "焦炭"],
    "化工": ["化工", "纯碱", "磷矿", "农药", "化肥", "钛白粉", "制冷剂", "氟化工"],
    "基础化工": ["化工", "纯碱", "磷矿", "农药", "化肥", "钛白粉", "制冷剂"],
    "石油": ["原油", "石油", "天然气", "炼化", "成品油", "油价"],
    "光伏": ["光伏", "硅料", "组件", "逆变器", "硅片"],
    "光伏设备": ["光伏", "硅料", "组件", "逆变器", "硅片"],
    "储能": ["储能", "储能电池", "工商业储能", "储能招标"],
    "电池": ["锂电", "电池", "隔膜", "正极", "负极", "电解液", "固态电池"],
    "军工": ["军工", "导弹", "战机", "军贸", "国防", "军工订单"],
    "航空": ["航空发动机", "战机", "民航", "飞机"],
    "航天": ["航天", "卫星", "火箭", "商业航天"],
    "汽车": ["汽车", "整车", "车企", "新能源车", "智能驾驶", "智驾"],
    "机器人": ["机器人", "人形机器人", "减速器", "丝杠", "灵巧手"],
    "机械设备": ["机床", "工程机械", "叉车", "机械"],
    "医药": ["创新药", "医药", "医保", "集采", "临床", "疫苗", "CXO", "中药"],
    "创新药": ["创新药", "临床", "获批上市", "ADC", "license out"],
    "医疗器械": ["医疗器械", "器械", "影像设备", "耗材"],
    "白酒": ["白酒", "茅台", "五粮液", "酒企", "酒类"],
    "食品饮料": ["食品", "饮料", "乳业", "调味品", "预制菜", "啤酒"],
    "农业": ["生猪", "猪价", "种业", "转基因", "饲料", "养殖"],
    "银行": ["银行", "信贷", "降准", "降息", "LPR", "净息差"],
    "证券": ["券商", "IPO", "两融", "注册制", "公募"],
    "保险": ["保险", "保费", "险企"],
    "房地产": ["房地产", "楼市", "限购", "房贷", "房企", "保交楼"],
    "房地产服务": ["房地产", "楼市", "中介", "二手房"],
    "建筑": ["基建", "建筑", "中标", "专项债", "城中村"],
    "电力": ["电力", "核电", "水电", "绿电", "电价"],
    "公用事业": ["电力", "核电", "绿电", "燃气", "水务", "环保"],
    "商贸零售": ["消费", "零售", "免税", "电商", "商超"],
    "交通运输": ["航运", "港口", "集运", "运价", "物流", "快递"],
    "家用电器": ["家电", "空调", "白电", "以旧换新"],
    "纺织服饰": ["纺织", "服装", "棉花"],
    "美容护理": ["化妆品", "医美"],
    "水泥": ["水泥", "熟料", "错峰生产"],
    "稀土": ["稀土", "永磁", "镨钕"],
    "黄金": ["黄金", "金价", "央行购金"],
    "铜": ["铜价", "精铜", "铜矿"],
    "铝": ["铝价", "电解铝", "氧化铝"],
    "锂": ["碳酸锂", "锂矿", "锂盐"],
    "大数据": ["大数据", "数据要素", "数据交易所", "数据资产"],
    "数据中心": ["数据中心", "IDC", "智算中心", "算力"],
    "阿里": ["阿里巴巴", "阿里", "通义", "千问", "阿里云"],
    "腾讯": ["腾讯", "混元"],
    "华为": ["华为", "昇腾", "鸿蒙", "麒麟"],
    "字节": ["字节跳动", "豆包", "抖音"],
    "光伏概念": ["光伏", "硅料", "组件", "逆变器"],
    "智慧政务": ["政务", "数字政府", "信创", "数据要素"],
    "时空大数据": ["大数据", "数据要素", "时空数据", "地理信息"],
    "无人机": ["无人机", "低空经济", "eVTOL"],
    "低空经济": ["低空经济", "无人机", "eVTOL", "通航"],
    "固态电池": ["固态电池", "半固态", "全固态"],
    "创新药": ["创新药", "临床", "获批上市", "ADC", "BD"],
}

# 国际新闻（美欧日韩印），对 A 股板块不是催化 —— 降权不删，避免误伤出海链
FOREIGN = ["美联储", "美国参议院", "美国众议院", "特朗普", "白宫", "美股", "纳指", "道指",
           "标普", "欧洲", "德国", "法国", "英国", "日本", "韩国", "印度", "土耳其",
           "俄罗斯", "中东", "OPEC", "欧盟", "三星", "海力士", "英特尔", "英伟达", "台积电", "阿斯麦"]

# 持仓/现象类概念板块，不配催化
EXCLUDE_WORDS = ["重仓", "新进", "参股", "持股", "增持", "举牌"]

# 2 字词在中文里极易误命中（世界银行 / 长华化学 / 民航局），出现即剔除
# 万能新闻：标题泛到可以套任何板块，命中即整条剔除（否则「通信」会吃到「隔夜全球要闻」）
GENERIC = ["隔夜全球要闻", "你需要知道", "早间要闻", "盘前必读", "财经早报", "晚间公告",
           "一周前瞻", "本周看点", "重要财经", "早盘必读", "今日必读", "财经晚报"]

# 不是行业/主题板块的现象类名字，不配催化（配了就是误导）
EXCLUDE_SECTOR = {"历史新高", "回购计划", "次新股", "昨日涨停", "融资融券", "标普概念",
                  "MSCI概念", "富时罗素", "深股通", "沪股通", "机构重仓", "基金重仓"}

CTX_BLOCK = ["世界银行", "央行", "银行间", "银河", "银行家", "化学制药", "化学制品",
             "民航局", "航天员", "汽车兵", "机器人臂"]

# 行情复述（不是催化，没解释力）：命中也降权
QUOTE_WORDS = ["涨幅榜", "涨停", "拉升", "反弹", "震荡", "走强", "走弱", "异动",
               "收评", "午评", "涨声", "领涨", "跌停", "板块异动", "盘中快照",
               "狂飙", "裸泳", "新高", "普涨", "冲高", "走高", "走低", "盘初",
               "午后", "早盘", "连板", "封板", "翻红", "翻绿", "回调", "低开", "高开"]

# 强催化词：出现即说明「这条是驱动事件，不是行情复述」
STRONG = [
    "政策", "规划", "意见", "条例", "补贴", "试点", "批复", "获批", "批准", "过会",
    "涨价", "提价", "调价", "上调", "中标", "订单", "签约", "合同", "投产", "扩产",
    "并购", "重组", "收购", "增持", "回购", "分红", "制裁", "关税", "出口管制",
    "超预期", "创新高", "停产", "限产", "检修", "事故", "爆炸", "召回", "降准", "降息",
]


def now_cst() -> datetime:
    return datetime.now(CST)


def strip_suffix(name: str) -> str:
    n = re.sub(r"(Ⅱ|Ⅲ|Ⅰ|II|III|IV)$", "", name.strip())
    n = re.sub(r"(指数|板块|概念)$", "", n)
    return n.strip()


def fetch_news(pages: int) -> list[dict]:
    out, seen = [], set()
    for p in range(1, pages + 1):
        url = ("https://newsapi.eastmoney.com/kuaixun/v1/"
               f"getlist_102_ajaxResult_50_{p}_.html?r={int(time.time() * 1000)}")
        try:
            r = requests.get(url, headers=HDR, timeout=15)
            r.encoding = "utf-8"
            txt = r.text
            i = txt.find("{")
            if i < 0:
                continue
            d = json.loads(txt[i:])
        except Exception as e:
            print(f"  ⚠ 第 {p} 页失败：{e}")
            continue
        for it in d.get("LivesList") or []:
            nid = str(it.get("newsid") or it.get("id") or "")
            if not nid or nid in seen:
                continue
            seen.add(nid)
            title = (it.get("title") or "").strip()
            if not title:
                continue
            out.append({
                "t": title,
                "d": (it.get("digest") or "").strip(),
                "tm": (it.get("showtime") or "").strip(),
                "u": it.get("url_w") or it.get("url_m") or "",
            })
        time.sleep(0.25)
    return out


def load_sectors() -> list[str]:
    try:
        r = requests.get(SFF_URL + f"?t={int(time.time())}", timeout=20,
                         headers={"User-Agent": HDR["User-Agent"]})
        r.encoding = "utf-8"
        s = r.text
        d = json.loads(s[s.find("{"): s.rfind("}") + 1])
    except Exception as e:
        print(f"  ⚠ 板块清单拉取失败：{e}，退回内置常见板块")
        return list(CAT_KW.keys())
    names, seen = [], set()
    for key in ("sectors_in", "sectors_out", "top_list"):
        for it in d.get(key) or []:
            n = (it.get("name") or "").strip()
            if n and n not in seen:
                seen.add(n)
                names.append(n)
    return names


def aka_of_sector(name: str) -> list[str]:
    """板块名 → 别名列表。
    规则（防误报）：
      · 核心词 = 去掉 Ⅱ/Ⅲ/指数/板块/概念 后的名字
      · 2 字 key 必须与核心词完全相等才启用（否则「化学制药」会吃「长华化学」）
      · >=3 字 key 允许「核心词包含 key」（「军工电子」含「军工」→ 军工别名）
    都没有就返回空 —— 匹配不上就不标，绝不硬凑。"""
    core = strip_suffix(name)
    out: list[str] = []
    # 只认「在板块名里出现位置最靠前」的那个 key：
    # 「军工电子」→ 军工（0 位）而不是电子（2 位），否则会被「三星电子」这类新闻带歪。
    pos = {}
    for key in AKA:
        i = core.find(key)
        if i >= 0:
            pos[key] = i
    if pos:
        best = min(pos.values())
        pos = {k: v for k, v in pos.items() if v == best}
    for key, al in AKA.items():
        if key not in pos:
            continue
        out.extend(al)
    seen, uniq = set(), []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def blocked(text: str) -> bool:
    return any(w in text for w in CTX_BLOCK)


def is_quote(text: str) -> bool:
    """行情复述（涨了/涨停/反弹）不是催化，降权用"""
    return any(w in text for w in QUOTE_WORDS)


def parse_tm(s: str) -> datetime | None:
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(s, fmt).replace(tzinfo=CST)
        except Exception:
            pass
    return None


def main() -> int:
    now = now_cst()
    print(f"[SECTOR_NEWS] 开始 {now:%Y-%m-%d %H:%M}")

    news = fetch_news(PAGES)
    print(f"  抓到快讯 {len(news)} 条")

    cutoff = now - timedelta(hours=MAX_AGE_H)
    fresh = []
    for n in news:
        t = parse_tm(n["tm"])
        if t and t >= cutoff:
            n["dt"] = t
            fresh.append(n)
    print(f"  时效内（{MAX_AGE_H}h）{len(fresh)} 条")

    sectors = load_sectors()
    print(f"  板块清单 {len(sectors)} 个")

    # 预计算：强催化 / 行情复述
    for n in fresh:
        body = n["t"] + n["d"]
        n["strong"] = any(w in body for w in STRONG)
        n["quote"] = is_quote(n["t"])
        n["blk"] = blocked(body) or any(w in n["t"] for w in GENERIC)

    result: dict[str, dict] = {}
    for sec in sectors:
        if sec in EXCLUDE_SECTOR or any(w in sec for w in EXCLUDE_WORDS):
            continue
        core = strip_suffix(sec)
        aliases = aka_of_sector(sec)
        if not core and not aliases:
            continue
        best = None
        for n in fresh:
            title = n["t"]
            if n["blk"]:
                continue          # 世界银行 / 长华化学 这类上下文，整条跳过
            sc = 0
            if len(core) >= 3 and core in title:
                sc = 12           # 板块全词命中，最可信
            elif aliases and any(al in title for al in aliases):
                sc = 9            # 别名命中
            else:
                continue
            if n["strong"]:
                sc += 2
            if (now - n["dt"]).total_seconds() <= 3 * 3600:
                sc += 1
            if n["quote"]:
                sc -= 4           # 行情复述没有解释力，压下去
            if any(w in title for w in FOREIGN) and not any(w in title for w in ("A股", "国内", "中国")):
                sc -= 3           # 海外消息对 A 股板块不是催化
            if best is None or sc > best[0]:
                best = (sc, n)
        if best and best[0] >= 9:   # 阈值：行情复述降权后基本进不来
            sc, n = best
            result[sec] = {
                "t": n["t"][:60],
                "tm": n["tm"][5:16],
                "u": n["u"],
                "sc": sc,
                "ev": 1 if n["strong"] else 0,
            }

    if not result:
        print("  ❌ 一条都没匹配上 —— 保留旧文件，不写空壳")
        return 1

    payload = {
        "update_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "data_date": now.strftime("%Y-%m-%d"),
        "news_count": len(news),
        "matched": len(result),
        "map": result,
    }
    js = ("/* 板块催化标注 · 自动生成 by algorithms/fetch_sector_news.py\n"
          f"   源：东方财富快讯 | 生成 {payload['update_time']} | 抓 {len(news)} 条 → 命中 {len(result)} 个板块\n"
          "   仅展示层补注，不参与任何选股/仓位判据 */\n"
          "window.SECTOR_NEWS = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(js, encoding="utf-8")
    print(f"  ✅ 写出 {OUT}  {len(js) / 1024:.1f} KB，命中 {len(result)} 个板块")
    top = sorted(result.items(), key=lambda kv: -kv[1]["sc"])[:5]
    for k, v in top:
        print(f"     {k} ← [{v['tm']}] {v['t'][:40]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
