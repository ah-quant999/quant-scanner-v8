window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-17 01:07:02",
  "crisis_score": 34.6,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 26,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-16 23:55:34",
    "degraded": false,
    "effective": {
      "jinzuan": -1.456,
      "chan": -0.043,
      "trend": -0.302,
      "jigou": 0.546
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
      "generated": "2026-12-16 23:55:34",
      "hit": 4,
      "n_snapshots": 132,
      "date_range": [
        "2026-06-06",
        "2026-12-16"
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
    "data_date": "2026-12-16",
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
    "汽车整车",
    "汽车服务及其他",
    "小家电",
    "煤炭开采加工",
    "汽车零部件",
    "教育",
    "造纸",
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
        "因子榜": 7.4
      },
      "resonance": 1,
      "strength": 7.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.4,
      "mix_pct": 100.0,
      "buy_score": 7.4,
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
      "mix_pct": 64.7,
      "buy_score": 6.8,
      "enter_date": "2026-12-16",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "华为汽车",
        "数据中心",
        "QFII重仓",
        "一带一路",
        "新能源",
        "标准普尔",
        "融资融券",
        "上证380"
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
      "code": "002009",
      "name": "天奇股份",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 17.42,
      "close_date": "2026-12-16",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 9.97,
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "atr": null,
      "sources": [
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 86.0
      },
      "resonance": 1,
      "strength": 86.0,
      "final_score": 7.4,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 1.16,
          "relative_5d": 1.18,
          "strong": true
        }
      ],
      "enter_date": "2026-12-16",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 86；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "专用设备制造业",
      "concepts": [
        "华为汽车",
        "QFII重仓",
        "车联网(车路云)",
        "长江三角",
        "小金属概念",
        "融资融券",
        "风能",
        "节能环保"
      ],
      "tracking": {
        "entry_date": "2026-12-16",
        "entry_price": 17.42,
        "latest_price": 17.42,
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
        "因子榜": 7.4
      },
      "resonance": 1,
      "strength": 7.4,
      "final_score": 7.4,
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
      "code": "002009",
      "name": "天奇股份",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 17.42,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 9.97,
      "final_score": 7.4,
      "mix_pct": 100.0,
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
        "华为汽车",
        "QFII重仓",
        "车联网(车路云)",
        "长江三角",
        "小金属概念",
        "融资融券",
        "风能",
        "节能环保"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "final_score": 7.4,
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
      "code": "300508",
      "name": "维宏股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 54.96,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 7.1,
      "mix_pct": 82.6,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "仪器仪表制造业",
      "concepts": [
        "专精特新",
        "机器人概念",
        "工业互联",
        "3D玻璃",
        "工业母机",
        "互联网服务",
        "创业板综"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002979",
      "name": "雷赛智能",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 57.99,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 6.81,
      "mix_pct": 65.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "仪器仪表制造业",
      "concepts": [
        "机器人执行器",
        "专精特新",
        "深圳特区",
        "PLC概念",
        "华为概念",
        "深股通",
        "人工智能",
        "2026中报预增"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 52.19,
      "target_price": 60.35,
      "risk_reward": 0.41,
      "support": 40.41,
      "resistance": 57.99,
      "factor_actions": []
    },
    {
      "code": "600592",
      "name": "龙溪股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 16.87,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 9.97,
      "final_score": 6.81,
      "mix_pct": 65.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "沪股通",
        "军工",
        "铁路基建",
        "融资融券",
        "大飞机",
        "军民融合",
        "新能源车",
        "商业航天"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "mix_pct": 64.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "华为汽车",
        "数据中心",
        "QFII重仓",
        "一带一路",
        "新能源",
        "标准普尔",
        "融资融券",
        "上证380"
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
      "mix_pct": 58.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "边缘计算",
        "智谱AI概念",
        "DeepSeek概念",
        "数据中心",
        "QFII重仓",
        "股权激励",
        "算力概念",
        "小盘股"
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
      "mix_pct": 58.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "HS300",
        "深证100R",
        "MLCC",
        "基金重仓",
        "大盘成长",
        "科技风格",
        "融资融券",
        "深成500"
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
      "mix_pct": 52.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "AH股",
        "互联网金融",
        "MSCI中国",
        "HS300",
        "券商概念",
        "融资融券",
        "深证100R",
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
      "mix_pct": 47.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "沪股通",
        "养老金",
        "上证180",
        "MSCI中国",
        "HS300",
        "DeepSeek概念",
        "融资融券",
        "深圳特区"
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
      "mix_pct": 41.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "尾气治理",
        "传感器",
        "存储芯片",
        "小盘股",
        "新能源",
        "医疗器械概念",
        "小金属概念",
        "半导体概念"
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
      "mix_pct": 41.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "DeepSeek概念",
        "医药医疗风格",
        "小盘价值",
        "互联医疗",
        "小盘股",
        "体外诊断概念",
        "东方财富热股",
        "创投"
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
      "code": "300608",
      "name": "思特奇",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 10.75,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 19.98,
      "final_score": 6.29,
      "mix_pct": 34.8,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "边缘计算",
        "DeepSeek概念",
        "国产软件",
        "数据中心",
        "大数据",
        "区块链",
        "算力概念",
        "多模态AI"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "mix_pct": 29.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "西部大开发",
        "HS300",
        "反内卷概念",
        "深证100R",
        "固态电池",
        "标准普尔",
        "融资融券",
        "深成500"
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
      "mix_pct": 23.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "智谱AI概念",
        "DeepSeek概念",
        "体育产业",
        "大数据",
        "ChatGPT概念",
        "旅游概念",
        "网络游戏",
        "影视概念"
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
      "mix_pct": 23.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "沪股通",
        "专精特新",
        "半导体概念",
        "百元股",
        "融资融券",
        "QFII重仓",
        "算力概念",
        "小盘股"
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
      "mix_pct": 17.6,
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
        "行业龙头",
        "猪肉概念",
        "HS300",
        "融资融券",
        "深证100R",
        "深成500",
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
      "pct_chg": 0.3,
      "final_score": 6.0,
      "mix_pct": 17.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "氢能源",
        "价值股",
        "融资融券",
        "标准普尔",
        "深成500",
        "汽车整车",
        "小盘价值",
        "无人驾驶"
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
      "mix_pct": 11.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "上证180",
        "HS300",
        "反内卷概念",
        "中字头",
        "权重股",
        "稀缺资源",
        "趋势股",
        "标准普尔"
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
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.2,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -0.16,
      "final_score": 5.9,
      "mix_pct": 11.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "换电概念",
        "上证180",
        "HS300",
        "数据中心",
        "核能核电",
        "车联网(车路云)",
        "一带一路",
        "电网概念"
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
      "mix_pct": 5.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "2026一季报预增",
        "专精特新",
        "沪股通",
        "换电概念",
        "一带一路",
        "机器人概念"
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
      "mix_pct": 5.9,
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
      "mix_pct": 5.9,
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
      "code": "603728",
      "name": "鸣志电器",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 60.45,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": 10.01,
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
        "减速器",
        "机器人执行器",
        "专精特新",
        "安防概念",
        "标准普尔",
        "融资融券",
        "参股新三板",
        "无人驾驶"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 54.41,
      "target_price": 61.68,
      "risk_reward": 0.2,
      "support": 43.43,
      "resistance": 60.45,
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
        "宁组合",
        "HS300",
        "深证100R",
        "安防概念",
        "固态电池",
        "融资融券",
        "深成500",
        "电子烟"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 36.8,
      "target_price": 54.5,
      "risk_reward": 3.33,
      "support": 39.69,
      "resistance": 46.41,
      "factor_actions": []
    },
    {
      "code": "300012",
      "name": "华测检测",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 16.62,
      "close_date": "2026-12-16",
      "close_verified": true,
      "pct_chg": -1.07,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "深圳特区",
        "碳交易",
        "食品安全",
        "小盘股",
        "味蕾经济",
        "创新药",
        "融资融券",
        "创新医疗服务"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 14.96,
      "target_price": 16.89,
      "risk_reward": 0.16,
      "support": 14.9,
      "resistance": 16.89,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-17 01:07:02",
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
    "ima_data_date": "2026-12-16",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-16",
    "board_expect_date": "2026-12-16",
    "board_update_time": "2026-12-16 00:02:44",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-17 01:07:02"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-16 00:02:44",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-16",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-16"
  }
};