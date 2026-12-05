window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-05 17:07:21",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-05 15:59:01",
    "degraded": false,
    "effective": {
      "jinzuan": -0.996,
      "chan": 0.22,
      "trend": -0.064,
      "jigou": 0.689
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 590,
      "chan": 864,
      "trend": 279,
      "jigou": 589
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-05 15:59:01",
      "hit": 4,
      "n_snapshots": 124,
      "date_range": [
        "2026-06-06",
        "2026-12-04"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-04",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 12.19,
    "ma20": 12.14,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-04",
    "pool_total": 8,
    "new_selected": 5,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-05",
    "source": "CANDIDATE_QUOTES",
    "covered": 21,
    "total": 25,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "软件开发",
    "白酒",
    "黑色家电",
    "计算机设备",
    "IT服务",
    "军工电子",
    "其他电子",
    "半导体",
    "通信设备",
    "电子化学品",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "002142",
      "name": "宁波银行",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 35.11,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 1.3,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 31.6,
      "target_price": 36.09,
      "risk_reward": 0.28,
      "support": 33.16,
      "resistance": 35.8,
      "atr": 0.76,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.5
      },
      "resonance": 1,
      "strength": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.5,
      "mix_pct": 100.0,
      "buy_score": 6.5,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "货币金融服务",
      "concepts": [
        "金融地产风格",
        "融资融券",
        "深股通",
        "深证100R",
        "大盘股",
        "富时罗素",
        "HS300",
        "深成500"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 35.11,
        "latest_price": 35.11,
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
      "code": "000823",
      "name": "超声电子",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 20.07,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -7.81,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 18.06,
      "target_price": 27.74,
      "risk_reward": 3.82,
      "support": 16.29,
      "resistance": 24.46,
      "atr": 1.94,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.0
      },
      "resonance": 1,
      "strength": 4.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.0,
      "mix_pct": 61.5,
      "buy_score": 4.0,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "5G概念",
        "苹果概念",
        "裸眼3D",
        "PCB",
        "贬值受益",
        "参股银行",
        "融资融券",
        "深股通"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 20.07,
        "latest_price": 20.07,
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
      "code": "300613",
      "name": "富瀚微",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 84.88,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -2.89,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 76.39,
      "target_price": 97.77,
      "risk_reward": 1.52,
      "support": 63.03,
      "resistance": 97.77,
      "atr": 7.4,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.7
      },
      "resonance": 1,
      "strength": 3.7,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 3.74,
          "relative_5d": 3.74,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 3.74,
          "relative_5d": 3.74,
          "strong": true
        }
      ],
      "final_score": 3.7,
      "mix_pct": 56.9,
      "buy_score": 3.7,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小盘股",
        "股权激励",
        "融资融券",
        "深股通",
        "智慧城市",
        "安防概念",
        "创业板综",
        "AI眼镜"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 84.88,
        "latest_price": 84.88,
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
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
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
        "强势跟踪": 73.0
      },
      "resonance": 1,
      "strength": 73.0,
      "final_score": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 73；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "商务服务业",
      "concepts": [
        "跨境支付",
        "深股通",
        "2026中报预增",
        "跨境电商",
        "机器人概念",
        "深圳特区",
        "生物疫苗",
        "数字经济"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "002142",
      "name": "宁波银行",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 35.11,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 1.3,
      "stop_loss": 31.6,
      "target_price": 36.09,
      "risk_reward": 0.28,
      "support": 33.16,
      "resistance": 35.8,
      "atr": 0.76,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.5
      },
      "resonance": 1,
      "strength": 6.5,
      "final_score": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "货币金融服务",
      "concepts": [
        "金融地产风格",
        "融资融券",
        "深股通",
        "深证100R",
        "大盘股",
        "富时罗素",
        "HS300",
        "深成500"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 35.11,
        "latest_price": 35.11,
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
      "code": "000536",
      "name": "华映科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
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
        "强势跟踪": 71.0
      },
      "resonance": 1,
      "strength": 71.0,
      "final_score": 4.88,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 71；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘股",
        "融资融券",
        "深股通",
        "央国企改革",
        "荣耀概念",
        "3D玻璃",
        "OLED",
        "华为概念"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    }
  ],
  "all_candidates": [
    {
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.5,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "商务服务业",
      "concepts": [
        "跨境支付",
        "深股通",
        "2026中报预增",
        "跨境电商",
        "机器人概念",
        "深圳特区",
        "生物疫苗",
        "数字经济"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002142",
      "name": "宁波银行",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 35.11,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": 1.3,
      "final_score": 6.5,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "金融地产风格",
        "融资融券",
        "深股通",
        "深证100R",
        "大盘股",
        "富时罗素",
        "HS300",
        "深成500"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 31.6,
      "target_price": 36.09,
      "risk_reward": 0.28,
      "support": 33.16,
      "resistance": 35.8,
      "factor_actions": []
    },
    {
      "code": "000536",
      "name": "华映科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.88,
      "mix_pct": 75.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘股",
        "融资融券",
        "深股通",
        "央国企改革",
        "荣耀概念",
        "3D玻璃",
        "OLED",
        "华为概念"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000823",
      "name": "超声电子",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 20.07,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -7.81,
      "final_score": 4.0,
      "mix_pct": 61.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "5G概念",
        "苹果概念",
        "裸眼3D",
        "PCB",
        "贬值受益",
        "参股银行",
        "融资融券",
        "深股通"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 18.06,
      "target_price": 27.74,
      "risk_reward": 3.82,
      "support": 16.29,
      "resistance": 24.46,
      "factor_actions": []
    },
    {
      "code": "300613",
      "name": "富瀚微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 84.88,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -2.89,
      "final_score": 3.7,
      "mix_pct": 56.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小盘股",
        "股权激励",
        "融资融券",
        "深股通",
        "智慧城市",
        "安防概念",
        "创业板综",
        "AI眼镜"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 76.39,
      "target_price": 97.77,
      "risk_reward": 1.52,
      "support": 63.03,
      "resistance": 97.77,
      "factor_actions": []
    },
    {
      "code": "688336",
      "name": "三生国健",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 32.38,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -7.75,
      "final_score": 1.6,
      "mix_pct": 24.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-04",
      "stop_loss": 29.14,
      "target_price": 42.86,
      "risk_reward": 3.24,
      "support": 25.79,
      "resistance": 37.31,
      "factor_actions": []
    },
    {
      "code": "000708",
      "name": "中信特钢",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.38,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -0.16,
      "final_score": 1.4,
      "mix_pct": 21.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "地下管网",
        "HS300",
        "央国企改革",
        "商业航天",
        "大盘价值",
        "油气资源",
        "大盘股",
        "行业龙头"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 11.14,
      "target_price": 13.58,
      "risk_reward": 0.97,
      "support": 12.24,
      "resistance": 13.22,
      "factor_actions": []
    },
    {
      "code": "688411",
      "name": "海博思创",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 145.51,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.82,
      "final_score": 0.8,
      "mix_pct": 12.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [],
      "enter_date": "2026-12-04",
      "stop_loss": 130.96,
      "target_price": 192.4,
      "risk_reward": 3.22,
      "support": 126.3,
      "resistance": 185.58,
      "factor_actions": []
    },
    {
      "code": "688797",
      "name": "臻宝科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 179.76,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.11,
      "final_score": 0.8,
      "mix_pct": 12.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-04",
      "stop_loss": 161.78,
      "target_price": 302.88,
      "risk_reward": 6.85,
      "support": 140.36,
      "resistance": 217.88,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.78,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -1.42,
      "final_score": 0.4,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "金融地产风格",
        "2026中报预增",
        "融资融券",
        "AH股",
        "深证100R",
        "深股通",
        "富时罗素",
        "HS300"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 16.9,
      "target_price": 22.39,
      "risk_reward": 1.92,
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
      "close": 55.62,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.44,
      "final_score": 0.3,
      "mix_pct": 4.6,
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
        "股权激励",
        "融资融券",
        "大盘股",
        "养老金",
        "MLOps概念",
        "AIPC",
        "HS300"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 50.06,
      "target_price": 67.29,
      "risk_reward": 2.1,
      "support": 55.26,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "000831",
      "name": "中国稀土",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 41.65,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -4.67,
      "final_score": 0.2,
      "mix_pct": 3.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "小金属概念",
        "融资融券",
        "深股通",
        "富时罗素",
        "央国企改革",
        "深成500",
        "中字头",
        "中盘股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 37.48,
      "target_price": 62.5,
      "risk_reward": 5.01,
      "support": 35.6,
      "resistance": 52.35,
      "factor_actions": []
    },
    {
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.99,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -4.36,
      "final_score": 0.1,
      "mix_pct": 1.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "小盘股",
        "小盘成长",
        "边缘计算",
        "破发股",
        "商业航天",
        "人脑工程",
        "数据中心",
        "DeepSeek概念"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 24.29,
      "target_price": 31.87,
      "risk_reward": 1.81,
      "support": 22.33,
      "resistance": 31.12,
      "factor_actions": []
    },
    {
      "code": "600571",
      "name": "信雅达",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 0.0,
      "mix_pct": 0.0,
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
        "超跌股",
        "长江三角",
        "国产软件",
        "数字货币",
        "参股券商",
        "创投",
        "DeepSeek概念",
        "跨境支付"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600120",
      "name": "浙江东方",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "其他金融业",
      "concepts": [
        "小盘股",
        "小盘成长",
        "长江三角",
        "央国企改革",
        "参股券商",
        "创投",
        "标准普尔",
        "沪股通"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300857",
      "name": "协创数据",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 137.0,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -7.97,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "CPO概念",
        "存储芯片",
        "通信技术",
        "小米概念",
        "阿里概念",
        "网络游戏",
        "半导体概念",
        "创业成份"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 123.3,
      "target_price": 278.6,
      "risk_reward": 10.34,
      "support": 115.0,
      "resistance": 167.88,
      "factor_actions": []
    },
    {
      "code": "301205",
      "name": "联特科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 132.83,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -11.57,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘股",
        "CPO概念",
        "融资融券",
        "小盘成长",
        "深股通",
        "最近多板",
        "通信技术",
        "百元股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 119.55,
      "target_price": 335.12,
      "risk_reward": 15.23,
      "support": 108.35,
      "resistance": 172.0,
      "factor_actions": []
    },
    {
      "code": "300136",
      "name": "信维通信",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 44.3,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -7.05,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "苹果概念",
        "通信技术",
        "无线耳机",
        "商业航天",
        "被动元件概念",
        "创业成份",
        "毫米波概念",
        "智能穿戴"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 39.87,
      "target_price": 62.42,
      "risk_reward": 4.09,
      "support": 34.33,
      "resistance": 52.3,
      "factor_actions": []
    },
    {
      "code": "300223",
      "name": "君正股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 95.66,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.17,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "存储芯片",
        "基金重仓",
        "机器视觉",
        "半导体概念",
        "创业成份",
        "百元股",
        "人工智能",
        "MiniLED"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 86.09,
      "target_price": 151.0,
      "risk_reward": 5.79,
      "support": 79.65,
      "resistance": 120.18,
      "factor_actions": []
    },
    {
      "code": "300054",
      "name": "鼎龙股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 64.9,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -4.14,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "存储芯片",
        "半导体概念",
        "创业成份",
        "行业龙头",
        "显示技术",
        "国产芯片",
        "玻璃基板",
        "科技风格"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 58.41,
      "target_price": 73.93,
      "risk_reward": 1.39,
      "support": 51.12,
      "resistance": 70.88,
      "factor_actions": []
    },
    {
      "code": "301396",
      "name": "宏景科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 112.47,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -8.96,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "腾讯云",
        "小盘股",
        "小盘成长",
        "空间计算",
        "财税数字化",
        "ChatGPT概念",
        "互联网服务",
        "百元股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 101.22,
      "target_price": 199.9,
      "risk_reward": 7.77,
      "support": 92.83,
      "resistance": 129.61,
      "factor_actions": []
    },
    {
      "code": "300475",
      "name": "香农芯创",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 101.4,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": 3.51,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "批发业",
      "concepts": [
        "高带宽内存",
        "2026中报预增",
        "深股通",
        "存储芯片",
        "融资融券",
        "大盘成长",
        "基金重仓",
        "大盘股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 91.26,
      "target_price": 189.92,
      "risk_reward": 8.73,
      "support": 72.5,
      "resistance": 112.4,
      "factor_actions": []
    },
    {
      "code": "301308",
      "name": "江波龙",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 206.6,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.25,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "存储芯片",
        "HS300",
        "半导体概念",
        "大盘价值",
        "创业成份",
        "大盘股",
        "AIPC",
        "百元股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 185.94,
      "target_price": 365.83,
      "risk_reward": 7.71,
      "support": 175.02,
      "resistance": 241.33,
      "factor_actions": []
    },
    {
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 23.45,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -6.2,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "苹果概念",
        "HS300",
        "小米概念",
        "无线耳机",
        "荣耀概念",
        "商业航天",
        "光伏概念",
        "减速器"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 21.11,
      "target_price": 36.73,
      "risk_reward": 5.66,
      "support": 21.69,
      "resistance": 29.59,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-05 17:07:21",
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
    "ima_data_date": "2026-12-04",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-05 17:07:21"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-04 16:06:00",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-04",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-05"
  }
};