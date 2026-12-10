window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-10 20:19:27",
  "crisis_score": 34.2,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 23,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-10 19:15:11",
    "degraded": false,
    "effective": {
      "jinzuan": -1.344,
      "chan": 0.078,
      "trend": -0.194,
      "jigou": 0.684
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 911,
      "trend": 301,
      "jigou": 653
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-10 19:15:11",
      "hit": 4,
      "n_snapshots": 127,
      "date_range": [
        "2026-06-06",
        "2026-12-09"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-10",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 12.09,
    "ma20": 12.21,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-09",
    "pool_total": 8,
    "new_selected": 5,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-10",
    "source": "STOCK_QUOTE",
    "covered": 25,
    "total": 25,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "贵金属",
    "旅游及酒店",
    "白酒",
    "黑色家电",
    "饮料制造",
    "多元金融",
    "机场航运",
    "养殖业",
    "港口航运",
    "医药商业",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688059",
      "name": "华锐精密",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 70.56,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.01,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.9
      },
      "resonance": 1,
      "strength": 3.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.9,
      "mix_pct": 100.0,
      "buy_score": 3.9,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "融资融券",
        "2026中报预增",
        "工业母机",
        "2026一季报预增",
        "沪股通",
        "专精特新",
        "机器人概念",
        "机构重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": 70.56,
        "latest_price": 70.56,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "688549",
      "name": "中巨芯",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 17.49,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 4.86,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 15.74,
      "target_price": 25.27,
      "risk_reward": 4.45,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.47,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.5
      },
      "resonance": 1,
      "strength": 3.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.5,
      "mix_pct": 81.0,
      "buy_score": 3.5,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "高带宽内存",
        "小盘股",
        "小盘成长",
        "光刻机(胶)",
        "半导体概念",
        "沪股通",
        "氟化工概念"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": 17.49,
        "latest_price": 17.49,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.79,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.65,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.41,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.0,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.0
      },
      "resonance": 1,
      "strength": 3.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.0,
      "mix_pct": 57.1,
      "buy_score": 3.0,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "富时罗素",
        "光伏概念",
        "中盘股",
        "华为汽车",
        "标准普尔",
        "新能源",
        "融资融券",
        "新材料"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": 33.79,
        "latest_price": 33.79,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "000521",
      "name": "长虹美菱",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.36,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.79,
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
        "强势跟踪": 96.0
      },
      "resonance": 1,
      "strength": 96.0,
      "final_score": 3.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 96；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "净水概念",
        "小米概念",
        "深股通",
        "空气能热泵",
        "垃圾分类",
        "电商概念",
        "融资融券",
        "新材料"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 6.36,
        "latest_price": 6.36,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 70.56,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.01,
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.9
      },
      "resonance": 1,
      "strength": 3.9,
      "final_score": 3.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "融资融券",
        "2026中报预增",
        "工业母机",
        "2026一季报预增",
        "沪股通",
        "专精特新",
        "机器人概念",
        "机构重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": 70.56,
        "latest_price": 70.56,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 17.49,
      "close_date": "2026-12-10",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 4.86,
      "stop_loss": 15.74,
      "target_price": 25.27,
      "risk_reward": 4.45,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.47,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.5
      },
      "resonance": 1,
      "strength": 3.5,
      "final_score": 3.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "高带宽内存",
        "小盘股",
        "小盘成长",
        "光刻机(胶)",
        "半导体概念",
        "沪股通",
        "氟化工概念"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": 17.49,
        "latest_price": 17.49,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    }
  ],
  "all_candidates": [
    {
      "code": "000521",
      "name": "长虹美菱",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.36,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -4.79,
      "final_score": 3.9,
      "mix_pct": 100.0,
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
        "净水概念",
        "小米概念",
        "深股通",
        "空气能热泵",
        "垃圾分类",
        "电商概念",
        "融资融券",
        "新材料"
      ],
      "enter_date": "2026-12-09",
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
      "close": 70.56,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -1.01,
      "final_score": 3.9,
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
        "2026中报预增",
        "工业母机",
        "2026一季报预增",
        "沪股通",
        "专精特新",
        "机器人概念",
        "机构重仓"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
      "support": 63.42,
      "resistance": 92.0,
      "factor_actions": []
    },
    {
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 17.49,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 4.86,
      "final_score": 3.5,
      "mix_pct": 81.0,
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
        "高带宽内存",
        "小盘股",
        "小盘成长",
        "光刻机(胶)",
        "半导体概念",
        "沪股通",
        "氟化工概念"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 15.74,
      "target_price": 25.27,
      "risk_reward": 4.45,
      "support": 13.54,
      "resistance": 20.5,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.79,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -0.65,
      "final_score": 3.0,
      "mix_pct": 57.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "富时罗素",
        "光伏概念",
        "中盘股",
        "华为汽车",
        "标准普尔",
        "新能源",
        "融资融券",
        "新材料"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 30.41,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 553.49,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 4.24,
      "final_score": 2.9,
      "mix_pct": 52.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "氮化镓",
        "富时罗素",
        "权重股",
        "深证100R",
        "光刻机(胶)",
        "深成500",
        "光伏概念",
        "深股通"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 498.14,
      "target_price": 694.4,
      "risk_reward": 2.55,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 68.6,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 0.22,
      "final_score": 2.9,
      "mix_pct": 52.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "光纤概念",
        "富时罗素",
        "深证100R",
        "深成500",
        "小米概念",
        "深股通",
        "百元股",
        "创业成份"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 61.74,
      "target_price": 139.5,
      "risk_reward": 10.34,
      "support": 61.58,
      "resistance": 85.5,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 110.01,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 3.33,
      "final_score": 2.8,
      "mix_pct": 47.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中盘股",
        "英伟达概念",
        "生物识别",
        "元宇宙概念",
        "融资融券",
        "人形机器人",
        "中盘成长",
        "数字孪生"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 99.01,
      "target_price": 122.88,
      "risk_reward": 1.17,
      "support": 82.29,
      "resistance": 119.04,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.38,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 1.25,
      "final_score": 2.8,
      "mix_pct": 47.6,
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
        "融资融券",
        "富时罗素",
        "金融地产风格",
        "2026中报预增",
        "深成500",
        "证金持股",
        "深证100R"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 17.44,
      "target_price": 21.56,
      "risk_reward": 1.12,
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
      "close": 56.77,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -2.46,
      "final_score": 2.7,
      "mix_pct": 42.9,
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
        "养老金",
        "一带一路",
        "AI眼镜",
        "深圳特区",
        "DeepSeek概念",
        "股权激励",
        "沪股通"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 51.09,
      "target_price": 67.29,
      "risk_reward": 1.85,
      "support": 55.2,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "300007",
      "name": "汉威科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 38.94,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 0.88,
      "final_score": 2.7,
      "mix_pct": 42.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小米概念",
        "电子身份证",
        "深股通",
        "无线耳机",
        "元宇宙概念",
        "融资融券",
        "人形机器人",
        "小盘成长"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 35.05,
      "target_price": 45.42,
      "risk_reward": 1.66,
      "support": 29.12,
      "resistance": 45.42,
      "factor_actions": []
    },
    {
      "code": "300033",
      "name": "同花顺",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 202.32,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 1.04,
      "final_score": 2.7,
      "mix_pct": 42.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "富时罗素",
        "深证100R",
        "深成500",
        "深股通",
        "互联网金融",
        "百元股",
        "AIGC概念",
        "创业成份"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 182.09,
      "target_price": 219.62,
      "risk_reward": 0.86,
      "support": 188.5,
      "resistance": 212.1,
      "factor_actions": []
    },
    {
      "code": "300613",
      "name": "富瀚微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 82.73,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -0.27,
      "final_score": 2.7,
      "mix_pct": 42.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "创业板综",
        "融资融券",
        "安防概念",
        "小盘股",
        "电子后视镜",
        "QFII重仓",
        "AI眼镜",
        "股权激励"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 74.46,
      "target_price": 97.77,
      "risk_reward": 1.82,
      "support": 63.03,
      "resistance": 97.77,
      "factor_actions": []
    },
    {
      "code": "688698",
      "name": "伟创电气",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 42.98,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -2.14,
      "final_score": 2.56,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "仪器仪表制造业",
      "concepts": [],
      "enter_date": "2026-12-09",
      "stop_loss": 38.68,
      "target_price": 50.99,
      "risk_reward": 1.86,
      "support": 31.0,
      "resistance": 45.49,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.41,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 0.9,
      "final_score": 2.3,
      "mix_pct": 23.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "富时罗素",
        "深证100R",
        "深成500",
        "深股通",
        "固态电池",
        "标准普尔",
        "AH股",
        "融资融券"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 29.17,
      "target_price": 45.3,
      "risk_reward": 3.98,
      "support": 30.2,
      "resistance": 36.16,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 726.88,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 1.47,
      "final_score": 2.2,
      "mix_pct": 19.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-10",
      "stop_loss": 654.19,
      "target_price": 877.0,
      "risk_reward": 2.07,
      "support": 577.0,
      "resistance": 877.0,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.83,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 0.35,
      "final_score": 2.2,
      "mix_pct": 19.0,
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
        "特高压",
        "小盘股",
        "小盘价值",
        "工业母机",
        "深成500",
        "光伏概念",
        "深股通"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 17.85,
      "target_price": 20.93,
      "risk_reward": 0.55,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.47,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -0.21,
      "final_score": 2.1,
      "mix_pct": 14.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "价值股",
        "富时罗素",
        "权重股",
        "深圳特区",
        "央视50",
        "互联网金融",
        "跨境支付",
        "标准普尔"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 38.22,
      "target_price": 44.16,
      "risk_reward": 0.4,
      "support": 41.43,
      "resistance": 44.16,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.91,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 2.66,
      "final_score": 2.0,
      "mix_pct": 9.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "无人驾驶",
        "融资融券",
        "富时罗素",
        "小盘股",
        "小盘价值",
        "价值股",
        "深成500",
        "标准普尔"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 17.02,
      "target_price": 22.06,
      "risk_reward": 1.67,
      "support": 17.48,
      "resistance": 20.2,
      "factor_actions": []
    },
    {
      "code": "688019",
      "name": "安集科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 246.62,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 1.41,
      "final_score": 1.9,
      "mix_pct": 4.8,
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
        "富时罗素",
        "上证380",
        "新材料",
        "中盘成长",
        "光刻机(胶)",
        "LED概念",
        "股权激励"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 221.96,
      "target_price": 272.0,
      "risk_reward": 1.03,
      "support": 187.2,
      "resistance": 272.0,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.42,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -0.94,
      "final_score": 1.9,
      "mix_pct": 4.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "富时罗素",
        "权重股",
        "中字头",
        "央视50",
        "稀缺资源",
        "标准普尔",
        "AH股",
        "融资融券"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 44.48,
      "target_price": 53.0,
      "risk_reward": 0.72,
      "support": 48.66,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "301583",
      "name": "托伦斯",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 120.0,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 14.08,
      "final_score": 1.9,
      "mix_pct": 4.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "创业板综",
        "融资融券",
        "昨日涨停",
        "东方财富热股",
        "昨日涨停_含一字",
        "昨日连板",
        "半导体概念",
        "存储芯片"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 108.0,
      "target_price": 150.0,
      "risk_reward": 2.5,
      "support": 98.32,
      "resistance": 130.0,
      "factor_actions": []
    },
    {
      "code": "600255",
      "name": "鑫科材料",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 3.01,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": -3.53,
      "final_score": 1.8,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "融资融券",
        "新材料",
        "2026中报预增",
        "2026一季报预增",
        "沪股通",
        "低价股",
        "铜缆高速连接",
        "央国企改革"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000631",
      "name": "顺发恒能",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 2.55,
      "close_date": "2026-12-10",
      "close_verified": true,
      "pct_chg": 0.39,
      "final_score": 1.8,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "融资融券",
        "证金持股",
        "深股通",
        "低价股",
        "2026中报预减",
        "风能",
        "标准普尔",
        "破增发价股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 2.29,
      "target_price": 3.29,
      "risk_reward": 2.9,
      "support": 2.47,
      "resistance": 3.03,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-10 20:19:27",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合 + scored 计分",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": true,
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
    "ima_data_date": "2026-12-09",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-10 20:19:27"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-10 19:23:43",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-09",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-10"
  }
};