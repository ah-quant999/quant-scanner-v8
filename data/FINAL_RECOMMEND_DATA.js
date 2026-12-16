window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-16 19:04:08",
  "crisis_score": 39.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-16 17:51:20",
    "degraded": false,
    "effective": {
      "jinzuan": -1.449,
      "chan": -0.036,
      "trend": -0.295,
      "jigou": 0.553
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 938,
      "trend": 301,
      "jigou": 686
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-16 17:51:20",
      "hit": 4,
      "n_snapshots": 131,
      "date_range": [
        "2026-06-06",
        "2026-12-15"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-15） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-16",
    "regime": "stabilize",
    "open": false,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3622.14,
    "ma20": 3603.81,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-15",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-16",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "电机",
    "自动化设备",
    "电池",
    "汽车服务及其他",
    "煤炭开采加工",
    "汽车整车",
    "汽车零部件",
    "教育",
    "小家电",
    "电网设备",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688347",
      "name": "华虹宏力",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 184.95,
      "close_date": "2026-12-16",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.65,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 166.45,
      "target_price": 240.46,
      "risk_reward": 3.0,
      "support": 172.67,
      "resistance": 234.75,
      "atr": 16.16,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.3
      },
      "resonance": 1,
      "strength": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.3,
      "mix_pct": 100.0,
      "buy_score": 7.3,
      "enter_date": "2026-12-16",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-16",
        "entry_price": 184.95,
        "latest_price": 184.95,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    },
    {
      "rank": 2,
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.8,
      "close_date": "2026-12-16",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.61,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 31.32,
      "target_price": 35.64,
      "risk_reward": 0.24,
      "support": 33.02,
      "resistance": 35.64,
      "atr": 0.9,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.8
      },
      "resonance": 1,
      "strength": 6.8,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.8,
      "mix_pct": 68.7,
      "buy_score": 6.8,
      "enter_date": "2026-12-16",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "数据中心",
        "中证500",
        "QFII重仓",
        "上证380",
        "先进制造风格",
        "一带一路",
        "中盘股",
        "中盘成长"
      ],
      "tracking": {
        "entry_date": "2026-12-16",
        "entry_price": 34.8,
        "latest_price": 34.8,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "605488",
      "name": "福莱新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 53.05,
      "close_date": "2026-12-16",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.16,
      "stop_loss": 47.74,
      "target_price": 63.99,
      "risk_reward": 2.06,
      "support": 40.0,
      "resistance": 59.72,
      "atr": 5.56,
      "sources": [
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 78.0
      },
      "resonance": 1,
      "strength": 78.0,
      "final_score": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-15",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 78；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "橡胶和塑料制品业",
      "concepts": [
        "节能环保",
        "苹果概念",
        "消费电子概念",
        "转债标的",
        "专精特新",
        "AI手机",
        "华为概念",
        "破增发价股"
      ],
      "tracking": {
        "entry_date": "2026-12-15",
        "entry_price": 53.05,
        "latest_price": 53.05,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    },
    {
      "rank": 2,
      "code": "688347",
      "name": "华虹宏力",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 184.95,
      "close_date": "2026-12-16",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.65,
      "stop_loss": 166.45,
      "target_price": 240.46,
      "risk_reward": 3.0,
      "support": 172.67,
      "resistance": 234.75,
      "atr": 16.16,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.3
      },
      "resonance": 1,
      "strength": 7.3,
      "final_score": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-16",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-16",
        "entry_price": 184.95,
        "latest_price": 184.95,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    }
  ],
  "all_candidates": [
    {
      "code": "605488",
      "name": "福莱新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 53.05,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -4.16,
      "final_score": 7.3,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "橡胶和塑料制品业",
      "concepts": [
        "节能环保",
        "苹果概念",
        "消费电子概念",
        "转债标的",
        "专精特新",
        "AI手机",
        "华为概念",
        "破增发价股"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 47.74,
      "target_price": 63.99,
      "risk_reward": 2.06,
      "support": 40.0,
      "resistance": 59.72,
      "factor_actions": []
    },
    {
      "code": "688347",
      "name": "华虹宏力",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 184.95,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -3.65,
      "final_score": 7.3,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-16",
      "stop_loss": 166.45,
      "target_price": 240.46,
      "risk_reward": 3.0,
      "support": 172.67,
      "resistance": 234.75,
      "factor_actions": []
    },
    {
      "code": "002031",
      "name": "巨轮智能",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 5.19,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.76,
      "final_score": 6.98,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "冷链物流",
        "工业母机",
        "机器人概念",
        "深股通",
        "小盘股",
        "核能核电",
        "人工智能",
        "减速器"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002364",
      "name": "中恒电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 25.73,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -1.04,
      "final_score": 6.98,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "数据中心",
        "长江三角",
        "昨日高振幅",
        "阿里概念",
        "特高压",
        "第三代半导体",
        "虚拟电厂",
        "氮化镓"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 23.16,
      "target_price": 30.88,
      "risk_reward": 2.0,
      "support": 19.05,
      "resistance": 26.12,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.8,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 0.61,
      "final_score": 6.8,
      "mix_pct": 68.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "数据中心",
        "中证500",
        "QFII重仓",
        "上证380",
        "先进制造风格",
        "一带一路",
        "中盘股",
        "中盘成长"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 31.32,
      "target_price": 35.64,
      "risk_reward": 0.24,
      "support": 33.02,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.46,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.3,
      "final_score": 6.7,
      "mix_pct": 62.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "智谱AI概念",
        "数据中心",
        "液冷概念",
        "东数西算",
        "信创",
        "QFII重仓",
        "算力概念",
        "破发股"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 23.81,
      "target_price": 31.87,
      "risk_reward": 2.04,
      "support": 22.33,
      "resistance": 28.99,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 67.6,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.21,
      "final_score": 6.7,
      "mix_pct": 62.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "机构重仓",
        "光纤概念",
        "深成500",
        "证金持股",
        "百元股",
        "大盘成长",
        "电池技术",
        "智能穿戴"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 60.84,
      "target_price": 70.72,
      "risk_reward": 0.46,
      "support": 61.58,
      "resistance": 85.5,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.1,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.52,
      "final_score": 6.6,
      "mix_pct": 56.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "周期股",
        "MSCI中国",
        "机构重仓",
        "深证100R",
        "金融地产风格",
        "标准普尔",
        "AH股",
        "深成500"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 17.19,
      "target_price": 20.88,
      "risk_reward": 0.93,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "000572",
      "name": "海马汽车",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 3.22,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -5.57,
      "final_score": 6.55,
      "mix_pct": 53.3,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "参股银行",
        "氢能源",
        "共享经济",
        "充电桩",
        "深股通",
        "新能源车",
        "婴童概念",
        "车联网(车路云)"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.18,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.04,
      "final_score": 6.5,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "一带一路",
        "MSCI中国",
        "AI手机",
        "上证180",
        "深圳特区",
        "MLOps概念",
        "AI智能体",
        "AIPC"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 52.36,
      "target_price": 67.29,
      "risk_reward": 1.57,
      "support": 55.2,
      "resistance": 65.4,
      "factor_actions": []
    },
    {
      "code": "600206",
      "name": "有研新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 41.62,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.83,
      "final_score": 6.4,
      "mix_pct": 43.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "昨日高振幅",
        "中芯概念",
        "半导体概念",
        "OLED",
        "尾气治理",
        "央国企改革",
        "医疗器械概念",
        "最近多板"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 37.46,
      "target_price": 54.25,
      "risk_reward": 3.03,
      "support": 36.2,
      "resistance": 48.0,
      "factor_actions": []
    },
    {
      "code": "002432",
      "name": "九安医疗",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 56.91,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.12,
      "final_score": 6.4,
      "mix_pct": 43.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "多模态AI",
        "深成500",
        "创新医疗服务",
        "昨日高振幅",
        "中证500",
        "消费电子概念",
        "昨日高换手",
        "新零售"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 51.22,
      "target_price": 65.77,
      "risk_reward": 1.56,
      "support": 44.82,
      "resistance": 60.51,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.06,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.6,
      "final_score": 6.2,
      "mix_pct": 31.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "机构重仓",
        "深成500",
        "锂电池概念",
        "证金持股",
        "无人机",
        "固态电池",
        "电池技术",
        "周期股"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 29.75,
      "target_price": 43.57,
      "risk_reward": 3.18,
      "support": 30.2,
      "resistance": 34.57,
      "factor_actions": []
    },
    {
      "code": "300133",
      "name": "华策影视",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 7.76,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.13,
      "final_score": 6.1,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "网络游戏",
        "智谱AI概念",
        "大数据",
        "知识产权",
        "旅游概念",
        "AI应用",
        "AI语料",
        "文娱消费"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 6.98,
      "target_price": 9.31,
      "risk_reward": 2.0,
      "support": 7.09,
      "resistance": 8.84,
      "factor_actions": []
    },
    {
      "code": "688372",
      "name": "伟测科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 96.2,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -2.54,
      "final_score": 6.1,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "半导体概念",
        "百元股",
        "专精特新",
        "汽车芯片",
        "小盘股",
        "算力概念",
        "小盘成长",
        "沪股通"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 86.58,
      "target_price": 124.12,
      "risk_reward": 2.9,
      "support": 73.8,
      "resistance": 115.0,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.39,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -2.74,
      "final_score": 6.0,
      "mix_pct": 18.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "MSCI中国",
        "深证100R",
        "猪肉概念",
        "标准普尔",
        "深成500",
        "深股通",
        "消费风格",
        "水产概念"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 44.45,
      "target_price": 51.7,
      "risk_reward": 0.47,
      "support": 46.8,
      "resistance": 51.7,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.73,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 0.31,
      "final_score": 6.0,
      "mix_pct": 18.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "标准普尔",
        "氢能源",
        "深成500",
        "央国企改革",
        "中字头",
        "深股通",
        "新能源车",
        "小盘股"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 17.76,
      "target_price": 20.71,
      "risk_reward": 0.5,
      "support": 17.57,
      "resistance": 19.88,
      "factor_actions": []
    },
    {
      "code": "002576",
      "name": "通达动力",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.42,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -1.7,
      "final_score": 5.91,
      "mix_pct": 13.3,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "风能",
        "发电机概念",
        "破发股",
        "新能源车"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 12.98,
      "target_price": 16.14,
      "risk_reward": 1.19,
      "support": 11.6,
      "resistance": 16.14,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.36,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 0.9,
      "final_score": 5.9,
      "mix_pct": 12.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "机构重仓",
        "证金持股",
        "稀缺资源",
        "中字头",
        "央国企改革",
        "中特估",
        "煤化工概念",
        "趋势股"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 45.32,
      "target_price": 53.0,
      "risk_reward": 0.52,
      "support": 48.71,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.78,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -2.02,
      "final_score": 5.8,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "专精特新",
        "机器人概念",
        "换电概念",
        "2026一季报预增",
        "沪股通",
        "一带一路"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 6.1,
      "target_price": 7.8,
      "risk_reward": 1.5,
      "support": 6.1,
      "resistance": 7.2,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.2,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.16,
      "final_score": 5.8,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "机构重仓",
        "数据中心",
        "PPP模式",
        "特高压",
        "证金持股",
        "虚拟电厂",
        "先进制造风格",
        "一带一路"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 22.68,
      "target_price": 25.38,
      "risk_reward": 0.07,
      "support": 24.08,
      "resistance": 25.38,
      "factor_actions": []
    },
    {
      "code": "688233",
      "name": "神工股份",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 60.4,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.8,
      "final_score": 5.8,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-16",
      "stop_loss": 54.36,
      "target_price": 72.48,
      "risk_reward": 2.0,
      "support": 46.62,
      "resistance": 68.49,
      "factor_actions": []
    },
    {
      "code": "688826",
      "name": "频准激光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 574.59,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.17,
      "final_score": 5.8,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-16",
      "stop_loss": 517.13,
      "target_price": 879.88,
      "risk_reward": 5.31,
      "support": 424.26,
      "resistance": 738.88,
      "factor_actions": []
    },
    {
      "code": "603135",
      "name": "中重科技",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 8.81,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -1.34,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "新型工业化",
        "机器人概念",
        "沪股通",
        "2026中报预增",
        "破发股",
        "融资融券"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "605555",
      "name": "德昌股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 12.1,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 1.17,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "贬值受益",
        "特斯拉概念",
        "机器人概念",
        "新能源车",
        "2026中报预减",
        "沪股通",
        "无人驾驶",
        "人形机器人"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.3,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -2.03,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "机构重仓",
        "MSCI中国",
        "铁路基建",
        "上证180",
        "央国企改革",
        "中特估",
        "大盘股",
        "行业龙头"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 4.77,
      "target_price": 5.45,
      "risk_reward": 0.28,
      "support": 5.11,
      "resistance": 5.45,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.89,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.07,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "钠离子电池",
        "电子烟",
        "深成500",
        "无线耳机",
        "锂电池概念",
        "胎压监测",
        "安防概念",
        "先进制造风格"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 36.8,
      "target_price": 54.5,
      "risk_reward": 3.33,
      "support": 39.69,
      "resistance": 46.41,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-16 19:04:08",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": false
    },
    "integrated": [],
    "skipped": true,
    "skip_reason": "本轮 FACTOR_LAB.js 缺失/内容陈旧 ⇒ 方案B 因子融合整体跳过（数据降级）"
  },
  "factor_trace": [],
  "validity": {
    "status": "ok",
    "reason": "候选源与因子榜正常",
    "ima_data_date": "2026-12-15",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-16",
    "board_expect_date": "2026-12-15",
    "board_update_time": "2026-12-16 18:00:12",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-16 19:04:08"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-16 18:00:12",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-15",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-16"
  }
};