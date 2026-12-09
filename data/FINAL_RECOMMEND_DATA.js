window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-09 21:58:45",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 23,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-09 20:43:35",
    "degraded": false,
    "effective": {
      "jinzuan": -1.339,
      "chan": 0.076,
      "trend": -0.189,
      "jigou": 0.68
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 910,
      "trend": 301,
      "jigou": 652
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-09 20:43:35",
      "hit": 4,
      "n_snapshots": 126,
      "date_range": [
        "2026-06-06",
        "2026-12-08"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-08） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-09",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3635.07,
    "ma20": 3598.86,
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
    "date": "2026-12-09",
    "source": "STOCK_QUOTE",
    "covered": 25,
    "total": 25,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "黑色家电",
    "白酒",
    "贵金属",
    "饮料制造",
    "食品加工制造",
    "旅游及酒店",
    "IT服务",
    "软件开发",
    "养殖业",
    "计算机设备",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688018",
      "name": "乐鑫科技",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 152.65,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.09,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 137.39,
      "target_price": 183.85,
      "risk_reward": 2.04,
      "support": 130.0,
      "resistance": 178.28,
      "atr": 13.28,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.5
      },
      "resonance": 1,
      "strength": 10.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 10.5,
      "mix_pct": 100.0,
      "buy_score": 10.5,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小米概念",
        "智能家居",
        "融资融券",
        "消费电子概念",
        "破增发价股",
        "股权激励",
        "中证500",
        "国产芯片"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 152.65,
        "latest_price": 152.65,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "688036",
      "name": "传音控股",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.2,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.04,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 52.38,
      "target_price": 67.29,
      "risk_reward": 1.56,
      "support": 55.2,
      "resistance": 66.7,
      "atr": 3.26,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.4
      },
      "resonance": 1,
      "strength": 10.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 10.4,
      "mix_pct": 96.0,
      "buy_score": 10.4,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "养老金",
        "沪股通",
        "MLOps概念",
        "融资融券",
        "AI眼镜",
        "股权激励",
        "MSCI中国",
        "DeepSeek概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 58.2,
        "latest_price": 58.2,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 3,
      "code": "002311",
      "name": "海大集团",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.29,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.0,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 45.26,
      "target_price": 51.51,
      "risk_reward": 0.24,
      "support": 46.8,
      "resistance": 51.51,
      "atr": 1.34,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.0
      },
      "resonance": 1,
      "strength": 10.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 10.0,
      "mix_pct": 80.0,
      "buy_score": 10.0,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "农副食品加工业",
      "concepts": [
        "水产概念",
        "融资融券",
        "猪肉概念",
        "深股通",
        "消费风格",
        "MSCI中国",
        "大盘股",
        "行业龙头"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 50.29,
        "latest_price": 50.29,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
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
      "close": 6.68,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 10.05,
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
      "final_score": 10.5,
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
        "小米概念",
        "智能家居",
        "医疗器械概念",
        "融资融券",
        "阿里概念",
        "新材料",
        "AB股",
        "垃圾分类"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 6.68,
        "latest_price": 6.68,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 152.65,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.09,
      "stop_loss": 137.39,
      "target_price": 183.85,
      "risk_reward": 2.04,
      "support": 130.0,
      "resistance": 178.28,
      "atr": 13.28,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.5
      },
      "resonance": 1,
      "strength": 10.5,
      "final_score": 10.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小米概念",
        "智能家居",
        "融资融券",
        "消费电子概念",
        "破增发价股",
        "股权激励",
        "中证500",
        "国产芯片"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 152.65,
        "latest_price": 152.65,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 3,
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.2,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.04,
      "stop_loss": 52.38,
      "target_price": 67.29,
      "risk_reward": 1.56,
      "support": 55.2,
      "resistance": 66.7,
      "atr": 3.26,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.4
      },
      "resonance": 1,
      "strength": 10.4,
      "final_score": 10.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "养老金",
        "沪股通",
        "MLOps概念",
        "融资融券",
        "AI眼镜",
        "股权激励",
        "MSCI中国",
        "DeepSeek概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 58.2,
        "latest_price": 58.2,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    }
  ],
  "all_candidates": [
    {
      "code": "000521",
      "name": "长虹美菱",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.68,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 10.05,
      "final_score": 10.5,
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
        "小米概念",
        "智能家居",
        "医疗器械概念",
        "融资融券",
        "阿里概念",
        "新材料",
        "AB股",
        "垃圾分类"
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
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 152.65,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -4.09,
      "final_score": 10.5,
      "mix_pct": 100.0,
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
        "智能家居",
        "融资融券",
        "消费电子概念",
        "破增发价股",
        "股权激励",
        "中证500",
        "国产芯片"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 137.39,
      "target_price": 183.85,
      "risk_reward": 2.04,
      "support": 130.0,
      "resistance": 178.28,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.2,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.04,
      "final_score": 10.4,
      "mix_pct": 96.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "养老金",
        "沪股通",
        "MLOps概念",
        "融资融券",
        "AI眼镜",
        "股权激励",
        "MSCI中国",
        "DeepSeek概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 52.38,
      "target_price": 67.29,
      "risk_reward": 1.56,
      "support": 55.2,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.29,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.0,
      "final_score": 10.0,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "水产概念",
        "融资融券",
        "猪肉概念",
        "深股通",
        "消费风格",
        "MSCI中国",
        "大盘股",
        "行业龙头"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 45.26,
      "target_price": 51.51,
      "risk_reward": 0.24,
      "support": 46.8,
      "resistance": 51.51,
      "factor_actions": []
    },
    {
      "code": "601328",
      "name": "交通银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.69,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.8,
      "final_score": 9.9,
      "mix_pct": 76.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "AH股",
        "大盘价值",
        "融资融券",
        "互联网金融",
        "证金持股",
        "QFII重仓",
        "破增发价股",
        "MSCI中国"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 7.82,
      "target_price": 9.34,
      "risk_reward": 0.75,
      "support": 8.33,
      "resistance": 9.34,
      "factor_actions": []
    },
    {
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.26,
      "final_score": 9.9,
      "mix_pct": 76.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "中盘股",
        "沪股通",
        "碳交易",
        "融资融券",
        "MSCI中国",
        "燃料电池概念",
        "行业龙头",
        "上证180"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 19.03,
      "target_price": 23.27,
      "risk_reward": 1.01,
      "support": 20.16,
      "resistance": 23.27,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.01,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.68,
      "final_score": 9.6,
      "mix_pct": 64.0,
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
        "先进制造风格",
        "新材料",
        "QFII重仓",
        "充电桩",
        "MSCI中国",
        "中证500",
        "上证380"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 30.61,
      "target_price": 35.64,
      "risk_reward": 0.48,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "688608",
      "name": "恒玄科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 114.95,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -3.98,
      "final_score": 9.3,
      "mix_pct": 52.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-09",
      "stop_loss": 103.45,
      "target_price": 141.6,
      "risk_reward": 2.32,
      "support": 97.51,
      "resistance": 133.8,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.32,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.49,
      "final_score": 9.2,
      "mix_pct": 48.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "融资融券",
        "互联网金融",
        "证金持股",
        "MSCI中国",
        "金融地产风格",
        "长期破净",
        "HS300"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 9.29,
      "target_price": 10.89,
      "risk_reward": 0.55,
      "support": 10.03,
      "resistance": 10.89,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.25,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.13,
      "final_score": 9.2,
      "mix_pct": 48.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "沪股通",
        "融资融券",
        "MSCI中国",
        "中特估",
        "央国企改革",
        "大盘股",
        "行业龙头",
        "上证180"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 4.73,
      "target_price": 5.38,
      "risk_reward": 0.25,
      "support": 5.07,
      "resistance": 5.38,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.25,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.36,
      "final_score": 9.1,
      "mix_pct": 44.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "AH股",
        "价值股",
        "融资融券",
        "快递概念",
        "中证500",
        "区块链",
        "红利股",
        "统一大市场"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 6.53,
      "target_price": 7.49,
      "risk_reward": 0.33,
      "support": 6.82,
      "resistance": 7.49,
      "factor_actions": []
    },
    {
      "code": "688698",
      "name": "伟创电气",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 43.92,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 8.9,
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
      "stop_loss": 39.53,
      "target_price": 50.99,
      "risk_reward": 1.61,
      "support": 31.0,
      "resistance": 47.54,
      "factor_actions": []
    },
    {
      "code": "601988",
      "name": "中国银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.12,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.28,
      "final_score": 8.9,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "AH股",
        "融资融券",
        "互联网金融",
        "证金持股",
        "MSCI中国",
        "红利股",
        "金融地产风格",
        "长期破净"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 6.41,
      "target_price": 7.57,
      "risk_reward": 0.63,
      "support": 6.88,
      "resistance": 7.57,
      "factor_actions": []
    },
    {
      "code": "601398",
      "name": "工商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.81,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.01,
      "final_score": 8.9,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "AH股",
        "大盘价值",
        "融资融券",
        "互联网金融",
        "证金持股",
        "参股保险",
        "MSCI中国",
        "区块链"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 7.93,
      "target_price": 9.49,
      "risk_reward": 0.77,
      "support": 8.47,
      "resistance": 9.49,
      "factor_actions": []
    },
    {
      "code": "601919",
      "name": "中远海控",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 17.82,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.71,
      "final_score": 8.9,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "水上运输业",
      "concepts": [
        "AH股",
        "大盘价值",
        "融资融券",
        "海洋经济",
        "MSCI中国",
        "近期新高",
        "行业龙头",
        "HS300"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 16.04,
      "target_price": 18.34,
      "risk_reward": 0.29,
      "support": 16.82,
      "resistance": 18.34,
      "factor_actions": []
    },
    {
      "code": "600377",
      "name": "宁沪高速",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 14.1,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.74,
      "final_score": 8.9,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "道路运输业",
      "concepts": [
        "AH股",
        "沪股通",
        "融资融券",
        "中证500",
        "央国企改革",
        "红利股",
        "长江三角",
        "大盘股"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 12.69,
      "target_price": 14.6,
      "risk_reward": 0.35,
      "support": 13.4,
      "resistance": 14.6,
      "factor_actions": []
    },
    {
      "code": "301101",
      "name": "明月镜片",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 35.57,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -5.53,
      "final_score": 8.8,
      "mix_pct": 32.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "融资融券",
        "AI眼镜",
        "深股通",
        "消费电子概念",
        "智能穿戴",
        "创业板综"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 32.01,
      "target_price": 42.21,
      "risk_reward": 1.87,
      "support": 32.68,
      "resistance": 42.21,
      "factor_actions": []
    },
    {
      "code": "601939",
      "name": "建设银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 11.85,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.58,
      "final_score": 8.7,
      "mix_pct": 28.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "AH股",
        "大盘价值",
        "融资融券",
        "互联网金融",
        "证金持股",
        "MSCI中国",
        "红利股",
        "金融地产风格"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 10.66,
      "target_price": 12.78,
      "risk_reward": 0.78,
      "support": 11.74,
      "resistance": 12.78,
      "factor_actions": []
    },
    {
      "code": "601156",
      "name": "东航物流",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 20.49,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.53,
      "final_score": 8.5,
      "mix_pct": 20.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "航空运输业",
      "concepts": [
        "中盘股",
        "沪股通",
        "价值股",
        "融资融券",
        "央国企改革",
        "中证500",
        "跨境电商",
        "快递概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 18.44,
      "target_price": 20.77,
      "risk_reward": 0.14,
      "support": 17.86,
      "resistance": 20.77,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.76,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.18,
      "final_score": 8.4,
      "mix_pct": 16.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "小盘价值",
        "光伏概念",
        "融资融券",
        "特高压",
        "深股通",
        "工业母机",
        "小盘股",
        "深成500"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 17.78,
      "target_price": 20.93,
      "risk_reward": 0.59,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "600018",
      "name": "上港集团",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.93,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.5,
      "final_score": 8.4,
      "mix_pct": 16.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "水上运输业",
      "concepts": [
        "免税概念",
        "大盘价值",
        "融资融券",
        "证金持股",
        "沪企改革",
        "体育产业",
        "F5G概念",
        "长期破净"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 5.34,
      "target_price": 6.07,
      "risk_reward": 0.24,
      "support": 5.6,
      "resistance": 6.07,
      "factor_actions": []
    },
    {
      "code": "600255",
      "name": "鑫科材料",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 3.12,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 9.86,
      "final_score": 8.0,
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
        "2026中报预增",
        "沪股通",
        "融资融券",
        "铜缆高速连接",
        "央国企改革",
        "低价股",
        "新材料",
        "2026一季报预增"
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
      "code": "601998",
      "name": "中信银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 9.2,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.54,
      "final_score": 8.0,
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
        "AH股",
        "大盘价值",
        "融资融券",
        "证金持股",
        "MSCI中国",
        "红利股",
        "金融地产风格",
        "长期破净"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 8.28,
      "target_price": 9.78,
      "risk_reward": 0.63,
      "support": 8.79,
      "resistance": 9.78,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-09 21:58:44",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": true
    },
    "integrated": [],
    "skipped": true,
    "skip_reason": "本轮 FACTOR_LAB.js 缺失/内容陈旧 ⇒ 方案B 因子融合整体跳过（数据降级）"
  },
  "factor_trace": [],
  "validity": {
    "status": "ok",
    "reason": "候选源正常",
    "ima_data_date": "2026-12-09",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-09 21:58:45"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-09 20:52:03",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-09",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-09"
  }
};