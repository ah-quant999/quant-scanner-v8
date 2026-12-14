window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-14 23:43:33",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 28,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-14 22:34:24",
    "degraded": false,
    "effective": {
      "jinzuan": -1.353,
      "chan": 0.051,
      "trend": -0.203,
      "jigou": 0.617
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 933,
      "trend": 301,
      "jigou": 677
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-14 22:34:24",
      "hit": 4,
      "n_snapshots": 129,
      "date_range": [
        "2026-06-06",
        "2026-12-11"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-14",
    "regime": "rebound_diverge",
    "open": false,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": true,
    "close": 11.96,
    "ma20": 12.19,
    "note": "上证收盘<MA20且MA20向下 → 防守模式：推票减半（2026-11-21 主人令·该状态历史回测推票 T+20 -23%~-27.7%）"
  },
  "ima_intake": {
    "data_date": "2026-12-14",
    "pool_total": 8,
    "new_selected": 8,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-14",
    "source": "STOCK_QUOTE",
    "covered": 28,
    "total": 28,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [],
  "stocks": [
    {
      "rank": 1,
      "code": "688059",
      "name": "华锐精密",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 68.69,
      "close_date": "2026-12-14",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.31,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 61.82,
      "target_price": 94.7,
      "risk_reward": 3.79,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.79,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.0
      },
      "resonance": 1,
      "strength": 7.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.0,
      "mix_pct": 100.0,
      "buy_score": 7.0,
      "enter_date": "2026-12-14",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "融资融券",
        "沪股通",
        "专精特新",
        "2026一季报预增",
        "2026中报预增",
        "工业母机",
        "机器人概念",
        "机构重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-14",
        "entry_price": 68.69,
        "latest_price": 68.69,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    },
    {
      "rank": 2,
      "code": "688797",
      "name": "臻宝科技",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 192.59,
      "close_date": "2026-12-14",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.18,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 173.33,
      "target_price": 231.11,
      "risk_reward": 2.0,
      "support": 140.36,
      "resistance": 215.59,
      "atr": 15.07,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.7
      },
      "resonance": 1,
      "strength": 6.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.7,
      "mix_pct": 81.3,
      "buy_score": 6.7,
      "enter_date": "2026-12-14",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-14",
        "entry_price": 192.59,
        "latest_price": 192.59,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "000721",
      "name": "西安饮食",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 10.05,
      "close_date": "2026-12-14",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 9.96,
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
        "强势跟踪": 81.0
      },
      "resonance": 1,
      "strength": 81.0,
      "final_score": 7.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-14",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 81；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "餐饮业",
      "concepts": [
        "内贸流通",
        "地摊经济",
        "预制菜概念",
        "旅游酒店",
        "西部大开发",
        "社区团购",
        "央国企改革",
        "职业教育"
      ],
      "tracking": {
        "entry_date": "2026-12-14",
        "entry_price": 10.05,
        "latest_price": 10.05,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    },
    {
      "rank": 2,
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 68.69,
      "close_date": "2026-12-14",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.31,
      "stop_loss": 61.82,
      "target_price": 94.7,
      "risk_reward": 3.79,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.79,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.0
      },
      "resonance": 1,
      "strength": 7.0,
      "final_score": 7.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-14",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "融资融券",
        "沪股通",
        "专精特新",
        "2026一季报预增",
        "2026中报预增",
        "工业母机",
        "机器人概念",
        "机构重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-14",
        "entry_price": 68.69,
        "latest_price": 68.69,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    }
  ],
  "all_candidates": [
    {
      "code": "000721",
      "name": "西安饮食",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 10.05,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 9.96,
      "final_score": 7.0,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "餐饮业",
      "concepts": [
        "内贸流通",
        "地摊经济",
        "预制菜概念",
        "旅游酒店",
        "西部大开发",
        "社区团购",
        "央国企改革",
        "职业教育"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 68.69,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -3.31,
      "final_score": 7.0,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "金属制品业",
      "concepts": [
        "融资融券",
        "沪股通",
        "专精特新",
        "2026一季报预增",
        "2026中报预增",
        "工业母机",
        "机器人概念",
        "机构重仓"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 61.82,
      "target_price": 94.7,
      "risk_reward": 3.79,
      "support": 63.42,
      "resistance": 92.0,
      "factor_actions": []
    },
    {
      "code": "688797",
      "name": "臻宝科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 192.59,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -4.18,
      "final_score": 6.7,
      "mix_pct": 81.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-14",
      "stop_loss": 173.33,
      "target_price": 231.11,
      "risk_reward": 2.0,
      "support": 140.36,
      "resistance": 215.59,
      "factor_actions": []
    },
    {
      "code": "603448",
      "name": "天博智能",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 49.67,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 10.01,
      "final_score": 6.5,
      "mix_pct": 68.8,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-14",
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
      "close": 34.33,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 0.17,
      "final_score": 6.5,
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
        "中盘成长",
        "充电桩",
        "新能源车",
        "上证380",
        "沪股通",
        "标准普尔",
        "中证500",
        "QFII重仓"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 30.9,
      "target_price": 35.64,
      "risk_reward": 0.38,
      "support": 33.02,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "001230",
      "name": "劲旅环境",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 16.21,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 9.97,
      "final_score": 6.4,
      "mix_pct": 62.5,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "公共设施管理业",
      "concepts": [
        "垃圾分类",
        "PPP模式",
        "昨日高振幅",
        "专精特新",
        "新型城镇化",
        "智慧城市",
        "无人驾驶",
        "人工智能"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 66.63,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -0.85,
      "final_score": 6.4,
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
        "小米概念",
        "大盘股",
        "电池技术",
        "深证100R",
        "2026中报预增",
        "证金持股",
        "创业板综",
        "HS300"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 59.97,
      "target_price": 70.72,
      "risk_reward": 0.61,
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
      "close": 19.27,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 1.05,
      "final_score": 6.3,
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
        "券商概念",
        "深股通",
        "融资融券",
        "大盘股",
        "标准普尔",
        "周期股",
        "深证100R",
        "互联网金融"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 17.34,
      "target_price": 20.88,
      "risk_reward": 0.84,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "002467",
      "name": "二六三",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 5.79,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 10.08,
      "final_score": 6.2,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "小米概念",
        "VPN",
        "云计算",
        "2026中报首亏",
        "网红经济",
        "网络安全",
        "虚拟现实",
        "AI智能体"
      ],
      "enter_date": "2026-12-14",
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
      "close": 57.03,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -3.26,
      "final_score": 6.2,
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
        "MLOps概念",
        "AI手机",
        "沪股通",
        "上证180",
        "融资融券",
        "AIPC",
        "大盘股",
        "深圳特区"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 51.33,
      "target_price": 67.29,
      "risk_reward": 1.8,
      "support": 55.2,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "001232",
      "name": "嘉立创",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 188.5,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 6.1,
      "mix_pct": 43.8,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 517.01,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -0.95,
      "final_score": 6.1,
      "mix_pct": 43.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "大盘股",
        "昨日高振幅",
        "电池技术",
        "深证100R",
        "央国企改革",
        "第三代半导体",
        "半导体概念",
        "宁组合"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 465.31,
      "target_price": 694.4,
      "risk_reward": 3.43,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "603191",
      "name": "望变电气",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 13.53,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 6.0,
      "mix_pct": 37.5,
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
        "水利建设",
        "融资融券",
        "沪股通",
        "专精特新",
        "2026中报预减",
        "工业互联",
        "雅下水电概念",
        "充电桩"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300033",
      "name": "同花顺",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 198.33,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 0.74,
      "final_score": 6.0,
      "mix_pct": 37.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "大盘股",
        "云计算",
        "深证100R",
        "鸿蒙概念",
        "数据要素",
        "2026中报预增",
        "证金持股",
        "大数据"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.85,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 0.8,
      "final_score": 5.9,
      "mix_pct": 31.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘股",
        "价值股",
        "深圳特区",
        "央视50",
        "金融地产风格",
        "沪股通",
        "上证50",
        "标准普尔"
      ],
      "enter_date": "2026-12-14",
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
      "close": 32.64,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 1.52,
      "final_score": 5.9,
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
        "大盘股",
        "电池技术",
        "深证100R",
        "2026中报预增",
        "证金持股",
        "锂矿概念",
        "标准普尔",
        "大盘价值"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.95,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 0.53,
      "final_score": 5.7,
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
        "深股通",
        "融资融券",
        "行业龙头",
        "大盘股",
        "标准普尔",
        "深证100R",
        "水产概念",
        "猪肉概念"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 45.86,
      "target_price": 51.51,
      "risk_reward": 0.11,
      "support": 46.8,
      "resistance": 51.51,
      "factor_actions": []
    },
    {
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.92,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 1.32,
      "final_score": 5.6,
      "mix_pct": 12.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "换电概念",
        "沪股通",
        "专精特新",
        "2026一季报预增",
        "机器人概念",
        "一带一路"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 6.23,
      "target_price": 7.8,
      "risk_reward": 1.27,
      "support": 6.1,
      "resistance": 7.66,
      "factor_actions": []
    },
    {
      "code": "688233",
      "name": "神工股份",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 57.86,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -5.19,
      "final_score": 5.6,
      "mix_pct": 12.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-14",
      "stop_loss": 52.07,
      "target_price": 69.43,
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
      "close": 580.12,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 2.62,
      "final_score": 5.6,
      "mix_pct": 12.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000409",
      "name": "云鼎科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 11.13,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 9.98,
      "final_score": 5.5,
      "mix_pct": 6.2,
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
        "物联网",
        "网络安全",
        "互联网服务",
        "工业互联",
        "多模态AI",
        "人工智能",
        "华为概念",
        "参股新三板"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 10.02,
      "target_price": 11.35,
      "risk_reward": 0.2,
      "support": 7.29,
      "resistance": 11.35,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 726.3,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -1.32,
      "final_score": 5.5,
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
      "enter_date": "2026-12-14",
      "stop_loss": 653.67,
      "target_price": 877.0,
      "risk_reward": 2.07,
      "support": 577.0,
      "resistance": 877.0,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.97,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 1.16,
      "final_score": 5.5,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "大盘股",
        "电池技术",
        "深证100R",
        "充电桩",
        "2026中报预增",
        "机器人概念",
        "新能源车",
        "锂矿概念"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600576",
      "name": "祥源文旅",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 5.63,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 9.96,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "公共设施管理业",
      "concepts": [
        "影视概念",
        "沪股通",
        "旅游酒店",
        "低空经济",
        "元宇宙概念",
        "文娱消费",
        "长江三角",
        "网红经济"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.18,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -1.93,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "蚂蚁概念",
        "大盘股",
        "长期破净",
        "金融地产风格",
        "证金持股",
        "沪股通",
        "标准普尔",
        "互联网金融"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 9.16,
      "target_price": 10.89,
      "risk_reward": 0.7,
      "support": 10.03,
      "resistance": 10.89,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.8,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -1.44,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "中字头",
        "深股通",
        "融资融券",
        "转债标的",
        "核能核电",
        "大盘股",
        "深证100R",
        "深圳特区"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 4.32,
      "target_price": 4.98,
      "risk_reward": 0.38,
      "support": 4.54,
      "resistance": 4.98,
      "factor_actions": []
    },
    {
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.43,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": -1.43,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "上证180",
        "行业龙头",
        "融资融券",
        "新能源",
        "油气资源",
        "燃料电池概念",
        "中盘价值",
        "沪股通"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 19.29,
      "target_price": 23.27,
      "risk_reward": 0.86,
      "support": 20.16,
      "resistance": 23.27,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.33,
      "close_date": "2026-12-14",
      "close_verified": true,
      "pct_chg": 0.38,
      "final_score": 5.4,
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
        "上证180",
        "行业龙头",
        "融资融券",
        "沪股通",
        "大盘股",
        "富时罗素",
        "央国企改革",
        "中特估"
      ],
      "enter_date": "2026-12-14",
      "stop_loss": 4.8,
      "target_price": 5.39,
      "risk_reward": 0.11,
      "support": 5.11,
      "resistance": 5.39,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-14 23:43:33",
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
    "reason": "候选源正常",
    "ima_data_date": "2026-12-14",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-14 23:43:33"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-14 22:44:24",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-14",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-14"
  }
};