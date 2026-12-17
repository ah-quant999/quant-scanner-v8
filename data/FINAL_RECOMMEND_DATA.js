window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-17 18:58:59",
  "crisis_score": 41.7,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 26,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-17 17:55:59",
    "degraded": false,
    "effective": {
      "jinzuan": -1.46,
      "chan": -0.047,
      "trend": -0.306,
      "jigou": 0.542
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
      "generated": "2026-12-17 17:55:59",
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
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-17",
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
    "new_selected": 6,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-17",
    "source": "STOCK_QUOTE",
    "covered": 26,
    "total": 26,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "电机",
    "电池",
    "汽车整车",
    "汽车服务及其他",
    "煤炭开采加工",
    "自动化设备",
    "汽车零部件",
    "消费电子",
    "小家电",
    "造纸",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "300666",
      "name": "江丰电子",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 221.55,
      "close_date": "2026-12-17",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.08,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 199.4,
      "target_price": 262.7,
      "risk_reward": 1.86,
      "support": 170.18,
      "resistance": 256.88,
      "atr": 17.6,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.9
      },
      "resonance": 1,
      "strength": 6.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.9,
      "mix_pct": 100.0,
      "buy_score": 6.9,
      "enter_date": "2026-12-17",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "富时罗素",
        "华为概念",
        "国产芯片",
        "存储芯片",
        "创业板综",
        "百元股"
      ],
      "tracking": {
        "entry_date": "2026-12-17",
        "entry_price": 221.55,
        "latest_price": 221.55,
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
      "close": 33.16,
      "close_date": "2026-12-17",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.71,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 29.84,
      "target_price": 35.64,
      "risk_reward": 0.75,
      "support": 32.9,
      "resistance": 35.64,
      "atr": 0.86,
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
      "mix_pct": 91.7,
      "buy_score": 6.8,
      "enter_date": "2026-12-17",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "数据中心",
        "上证380",
        "富时罗素",
        "沪股通",
        "MSCI中国",
        "QFII重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-17",
        "entry_price": 33.16,
        "latest_price": 33.16,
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
      "close": 17.46,
      "close_date": "2026-12-17",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.23,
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
      "final_score": 6.9,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 1.16,
          "relative_5d": 1.77,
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
        "融资融券",
        "动力电池回收",
        "车联网(车路云)",
        "垃圾分类",
        "人形机器人",
        "电池技术",
        "QFII重仓",
        "光伏概念"
      ],
      "tracking": {
        "entry_date": "2026-12-16",
        "entry_price": 17.46,
        "latest_price": 17.46,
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
      "code": "300666",
      "name": "江丰电子",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 221.55,
      "close_date": "2026-12-17",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.08,
      "stop_loss": 199.4,
      "target_price": 262.7,
      "risk_reward": 1.86,
      "support": 170.18,
      "resistance": 256.88,
      "atr": 17.6,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.9
      },
      "resonance": 1,
      "strength": 6.9,
      "final_score": 6.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-17",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "富时罗素",
        "华为概念",
        "国产芯片",
        "存储芯片",
        "创业板综",
        "百元股"
      ],
      "tracking": {
        "entry_date": "2026-12-17",
        "entry_price": 221.55,
        "latest_price": 221.55,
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
      "close": 17.46,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 0.23,
      "final_score": 6.9,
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
        "融资融券",
        "动力电池回收",
        "车联网(车路云)",
        "垃圾分类",
        "人形机器人",
        "电池技术",
        "QFII重仓",
        "光伏概念"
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
      "code": "300666",
      "name": "江丰电子",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 221.55,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -3.08,
      "final_score": 6.9,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "富时罗素",
        "华为概念",
        "国产芯片",
        "存储芯片",
        "创业板综",
        "百元股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 199.4,
      "target_price": 262.7,
      "risk_reward": 1.86,
      "support": 170.18,
      "resistance": 256.88,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.16,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -4.71,
      "final_score": 6.8,
      "mix_pct": 91.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "数据中心",
        "上证380",
        "富时罗素",
        "沪股通",
        "MSCI中国",
        "QFII重仓"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 29.84,
      "target_price": 35.64,
      "risk_reward": 0.75,
      "support": 32.9,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.65,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 0.72,
      "final_score": 6.7,
      "mix_pct": 83.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "融资融券",
        "数据中心",
        "人工智能",
        "DeepSeek概念",
        "智慧城市",
        "边缘计算",
        "云计算",
        "股权激励"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 23.98,
      "target_price": 31.87,
      "risk_reward": 1.96,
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
      "close": 69.59,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 2.94,
      "final_score": 6.7,
      "mix_pct": 83.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "新材料",
        "富时罗素",
        "华为概念",
        "创业板综",
        "周期股",
        "百元股",
        "证金持股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 62.63,
      "target_price": 70.72,
      "risk_reward": 0.16,
      "support": 61.58,
      "resistance": 85.5,
      "factor_actions": []
    },
    {
      "code": "300508",
      "name": "维宏股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 57.1,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 3.89,
      "final_score": 6.69,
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
        "工业母机",
        "互联网服务",
        "工业互联",
        "专精特新",
        "机器人概念",
        "创业板综",
        "3D玻璃"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 51.39,
      "target_price": 59.78,
      "risk_reward": 0.47,
      "support": 31.4,
      "resistance": 59.78,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.97,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -0.68,
      "final_score": 6.6,
      "mix_pct": 75.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "融资融券",
        "证金持股",
        "标准普尔",
        "AH股",
        "2026中报预增",
        "机构重仓",
        "深股通",
        "深成500"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 17.07,
      "target_price": 20.88,
      "risk_reward": 1.01,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "002979",
      "name": "雷赛智能",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 56.92,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.84,
      "final_score": 6.48,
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
        "PLC概念",
        "人形机器人",
        "2026中报预增",
        "小盘成长",
        "深圳特区",
        "深股通",
        "人工智能",
        "专精特新"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 51.23,
      "target_price": 60.35,
      "risk_reward": 0.6,
      "support": 40.41,
      "resistance": 59.19,
      "factor_actions": []
    },
    {
      "code": "600592",
      "name": "龙溪股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 17.12,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 1.48,
      "final_score": 6.48,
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
        "参股券商",
        "融资融券",
        "商业航天",
        "人形机器人",
        "央国企改革",
        "沪股通",
        "铁路基建",
        "军工"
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
      "code": "688332",
      "name": "中科蓝讯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 59.09,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 7.73,
      "final_score": 6.4,
      "mix_pct": 58.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-17",
      "stop_loss": 53.18,
      "target_price": 70.91,
      "risk_reward": 2.0,
      "support": 48.05,
      "resistance": 62.3,
      "factor_actions": []
    },
    {
      "code": "300033",
      "name": "同花顺",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 193.79,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.02,
      "final_score": 6.3,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "融资融券",
        "人工智能",
        "AI应用",
        "AIGC概念",
        "富时罗素",
        "创业板综",
        "虚拟机器人",
        "百元股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 174.41,
      "target_price": 219.62,
      "risk_reward": 1.33,
      "support": 188.5,
      "resistance": 212.1,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.91,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -0.45,
      "final_score": 6.2,
      "mix_pct": 41.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "融资融券",
        "新材料",
        "大盘价值",
        "反内卷概念",
        "富时罗素",
        "锂矿概念",
        "固态电池",
        "周期股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 29.62,
      "target_price": 43.57,
      "risk_reward": 3.24,
      "support": 30.2,
      "resistance": 34.57,
      "factor_actions": []
    },
    {
      "code": "300608",
      "name": "思特奇",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 12.9,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 6.12,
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
        "数据中心",
        "人工智能",
        "AI应用",
        "DeepSeek概念",
        "职业教育",
        "华为概念",
        "创业板综",
        "低空经济"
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
      "code": "300133",
      "name": "华策影视",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 7.66,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.29,
      "final_score": 6.1,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "旅游概念",
        "融资融券",
        "AI语料",
        "文娱消费",
        "AI应用",
        "短剧互动游戏",
        "AIGC概念",
        "富时罗素"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 6.89,
      "target_price": 7.76,
      "risk_reward": 0.13,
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
      "close": 94.13,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -2.15,
      "final_score": 6.1,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "融资融券",
        "百元股",
        "汽车芯片",
        "小盘成长",
        "QFII重仓",
        "沪股通",
        "专精特新",
        "算力概念"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 84.72,
      "target_price": 124.12,
      "risk_reward": 3.19,
      "support": 73.8,
      "resistance": 115.0,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.24,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 0.31,
      "final_score": 6.1,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "融资融券",
        "大盘价值",
        "央视50",
        "富时罗素",
        "上证50",
        "沪股通",
        "破净股",
        "金融地产风格"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 38.02,
      "target_price": 44.16,
      "risk_reward": 0.45,
      "support": 41.43,
      "resistance": 44.16,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 48.52,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.76,
      "final_score": 6.0,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "融资融券",
        "标准普尔",
        "深股通",
        "消费风格",
        "深成500",
        "大盘股",
        "富时罗素",
        "行业龙头"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 43.67,
      "target_price": 51.7,
      "risk_reward": 0.66,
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
      "close": 19.44,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.47,
      "final_score": 6.0,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "融资融券",
        "无人驾驶",
        "标准普尔",
        "央国企改革",
        "氢能源",
        "价值股",
        "小盘价值",
        "深股通"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 17.5,
      "target_price": 20.4,
      "risk_reward": 0.49,
      "support": 17.57,
      "resistance": 19.97,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.2,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -0.32,
      "final_score": 5.9,
      "mix_pct": 16.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "融资融券",
        "大盘价值",
        "反内卷概念",
        "央视50",
        "铁路基建",
        "富时罗素",
        "周期股",
        "证金持股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 45.18,
      "target_price": 53.0,
      "risk_reward": 0.56,
      "support": 48.71,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.53,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -0.1,
      "final_score": 5.9,
      "mix_pct": 16.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "数据中心",
        "净水概念",
        "央视50",
        "参股银行",
        "国产芯片",
        "证金持股",
        "空气能热泵"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 83.28,
      "target_price": 96.6,
      "risk_reward": 0.44,
      "support": 90.08,
      "resistance": 96.6,
      "factor_actions": []
    },
    {
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.82,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": 0.59,
      "final_score": 5.8,
      "mix_pct": 8.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "机器人概念",
        "2026一季报预增",
        "换电概念",
        "沪股通",
        "专精特新",
        "一带一路"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 6.14,
      "target_price": 7.8,
      "risk_reward": 1.44,
      "support": 6.1,
      "resistance": 6.96,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.05,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -0.59,
      "final_score": 5.8,
      "mix_pct": 8.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "融资融券",
        "数据中心",
        "虚拟电厂",
        "PPP模式",
        "抽水蓄能",
        "富时罗素",
        "国产芯片",
        "证金持股"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 22.55,
      "target_price": 25.38,
      "risk_reward": 0.13,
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
      "close": 59.08,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -2.19,
      "final_score": 5.8,
      "mix_pct": 8.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-17",
      "stop_loss": 53.17,
      "target_price": 70.9,
      "risk_reward": 2.0,
      "support": 46.62,
      "resistance": 68.49,
      "factor_actions": []
    },
    {
      "code": "603728",
      "name": "鸣志电器",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 66.5,
      "close_date": "2026-12-17",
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
        "融资融券",
        "上证380",
        "专精特新",
        "华为概念",
        "LED概念",
        "5G概念",
        "沪股通",
        "通信技术"
      ],
      "enter_date": "2026-12-16",
      "stop_loss": 59.85,
      "target_price": 79.8,
      "risk_reward": 2.0,
      "support": 43.43,
      "resistance": 66.5,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.44,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.1,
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
        "融资融券",
        "钠离子电池",
        "富时罗素",
        "消费电子概念",
        "锂矿概念",
        "固态电池",
        "创业板综",
        "低空经济"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 36.4,
      "target_price": 54.5,
      "risk_reward": 3.48,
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
      "close": 16.41,
      "close_date": "2026-12-17",
      "close_verified": true,
      "pct_chg": -1.26,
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
        "融资融券",
        "创新药",
        "土壤修复",
        "创业板综",
        "低空经济",
        "食品安全",
        "味蕾经济",
        "消费风格"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 14.77,
      "target_price": 16.89,
      "risk_reward": 0.29,
      "support": 14.9,
      "resistance": 16.89,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-17 18:58:59",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合 + scored 计分",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": false,
      "regime_coef_note": "非开仓期(_open_regime=False) 因子权重 ×0.3（仅对真计分的因子生效）"
    },
    "integrated": [
      {
        "key": "weak",
        "name": "放量弱势",
        "role": "仅标注",
        "scored": false,
        "adj": 0.0,
        "where": "2026-09-20 已随第二套 final_score 公式清除；仅写 signals 展示",
        "n_hit": 0,
        "evidence": "未回测",
        "why": "FACTOR_LAB 异常换手率 **bottom 档**（放量=弱势）命中池内票即扣分　⚠️ 三重问题（2026-09-18 实测取证）：① **无依据** —— 本档从未纳入 walk-forward 回测（−2.21pp 是 **top 档**的实测值，bottom 档无同类证据），属「凭空的惩罚」，与 P5 明文原则「反向档位无显著负 edge 不给惩罚」冲突；② **设计上不相交** —— bottom 榜 = 极端放量股（abn 最大，弱势特征），而候选池由选股策略产出、天然偏缩量强势，两集合语义相反；实测 bottom ∩ pool = **0** ⇒ 本条几乎恒为 0 分；③ **代码失配（已修）** —— _weak 集合原缺 .lstrip('.') 导致恒不匹配，29 轮 / 1333 条候选命中 0 次"
      },
      {
        "key": "abn",
        "name": "异常换手率",
        "role": "仅展示",
        "scored": false,
        "adj": 0.0,
        "where": "写 tags（V8_FUSION_NOISE_FILTER=1），不写 sources/source_scores",
        "n_hit": 0,
        "evidence": "薄样本(9 信号日 / 85 命中)",
        "why": "实测边际 −2.21pp（负 alpha，命中 85 条）⇒ 整源剔除，不计共振/strength"
      },
      {
        "key": "roe",
        "name": "ROE_TTM",
        "role": "仅展示",
        "scored": false,
        "adj": 0.0,
        "where": "写 signals「高ROE」+ reasons，不写 sources/source_scores",
        "n_hit": 0,
        "evidence": "薄样本(9 信号日 / 89 命中)",
        "why": "实测边际 +0.68pp（弱正，命中 89 条 ≈ 43.9% 覆盖率，无选择性）⇒ 不足与强源同权"
      }
    ],
    "evidence_note": "计分依据分级：①「未回测」= 无任何样本外证据（放量弱势）；②「薄样本」= 9 信号日实测边际，样本不足以定权重，故不计分（异常换手率/ROE_TTM/高手跟踪）；③「walk-forward」= ≥4/5 年 OOS 检验通过才给分（候选池层 P5 的 amt60/turntrend，+6/+3）。本层当前**没有任何因子持有第③级证据** ⇒ 除放量弱势外全部为 0 分，属**有意的保守**。　🔴 结论（2026-09-18 主人问「扣分标准科学吗？别一开始就犯错」）：本层唯一记分的「放量弱势 −0.5」有**三重问题** —— ①无回测依据（bottom 榜从未回测）；②设计上不相交（bottom=极端放量股 vs 候选池=缩量强势，实测交集 0 ⇒ 几乎恒不触发）；③上游 _weak 集合曾因 norm_code 未剥点而恒失配（29 轮命中 0 次，本补丁已修）。⇒ **因子在本层的实际计分影响 = 0**，现状等于「全部只做标注」；要让它真正成为加减分项，须先补 walk-forward 回测（流程见下方 ③ 待接入队列 / 明细见本页 🧪 因子审计卡）。",
    "dedup_note": "因子只对**池内已有票**动作（_factor_in_pool 只查不建）⇒ 不产池、不决定谁能进榜"
  },
  "factor_trace": [],
  "validity": {
    "status": "ok",
    "reason": "候选源与因子榜正常",
    "ima_data_date": "2026-12-16",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-17",
    "board_expect_date": "2026-12-16",
    "board_update_time": "2026-12-17 18:03:26",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-17 18:58:59"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-17 18:03:26",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-16",
    "pool_total": 26,
    "price_snapshot_date": "2026-12-17"
  }
};