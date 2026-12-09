window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-09 18:58:11",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 26,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-09 17:53:44",
    "degraded": false,
    "effective": {
      "jinzuan": -1.339,
      "chan": 0.076,
      "trend": -0.194,
      "jigou": 0.679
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
      "trend": 300,
      "jigou": 651
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-09 17:53:44",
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
  "degrade_note": null,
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
    "close": 12.08,
    "ma20": 12.19,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-08",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-09",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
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
        "因子榜": 9.4
      },
      "resonance": 1,
      "strength": 9.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 9.4,
      "mix_pct": 100.0,
      "buy_score": 9.4,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "消费电子概念",
        "机构重仓",
        "半导体概念",
        "人工智能",
        "股权激励",
        "破增发价股",
        "智能家居",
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
      "code": "000333",
      "name": "美的集团",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.6,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.13,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 83.34,
      "target_price": 95.5,
      "risk_reward": 0.31,
      "support": 86.38,
      "resistance": 95.5,
      "atr": 2.23,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 9.4
      },
      "resonance": 1,
      "strength": 9.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 9.4,
      "mix_pct": 100.0,
      "buy_score": 9.4,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "大盘股",
        "深成500",
        "机构重仓",
        "参股银行",
        "深股通",
        "人形机器人",
        "股权激励",
        "鸿蒙概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 92.6,
        "latest_price": 92.6,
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
        "因子榜": 9.3
      },
      "resonance": 1,
      "strength": 9.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 9.3,
      "mix_pct": 95.0,
      "buy_score": 9.3,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AI手机",
        "AI智能体",
        "股权激励",
        "大盘股",
        "AI眼镜",
        "上证180",
        "MSCI中国",
        "AIPC"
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
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "300809",
      "name": "华辰装备",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 21.8,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 2.11,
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
        "强势跟踪": 78.0
      },
      "resonance": 1,
      "strength": 78.0,
      "final_score": 9.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-08",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 78；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "通用设备制造业",
      "concepts": [
        "深股通",
        "创投",
        "新型工业化",
        "专精特新",
        "创业板综",
        "一带一路",
        "工业母机"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 21.8,
        "latest_price": 21.8,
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
        "因子榜": 9.4
      },
      "resonance": 1,
      "strength": 9.4,
      "final_score": 9.4,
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
        "消费电子概念",
        "机构重仓",
        "半导体概念",
        "人工智能",
        "股权激励",
        "破增发价股",
        "智能家居",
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
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.6,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.13,
      "stop_loss": 83.34,
      "target_price": 95.5,
      "risk_reward": 0.31,
      "support": 86.38,
      "resistance": 95.5,
      "atr": 2.23,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 9.4
      },
      "resonance": 1,
      "strength": 9.4,
      "final_score": 9.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "大盘股",
        "深成500",
        "机构重仓",
        "参股银行",
        "深股通",
        "人形机器人",
        "股权激励",
        "鸿蒙概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 92.6,
        "latest_price": 92.6,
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
      "code": "300809",
      "name": "华辰装备",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 21.8,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 2.11,
      "final_score": 9.4,
      "mix_pct": 100.0,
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
        "深股通",
        "创投",
        "新型工业化",
        "专精特新",
        "创业板综",
        "一带一路",
        "工业母机"
      ],
      "enter_date": "2026-12-08",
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
      "final_score": 9.4,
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
        "消费电子概念",
        "机构重仓",
        "半导体概念",
        "人工智能",
        "股权激励",
        "破增发价股",
        "智能家居",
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
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.6,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.13,
      "final_score": 9.4,
      "mix_pct": 100.0,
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
        "深成500",
        "机构重仓",
        "参股银行",
        "深股通",
        "人形机器人",
        "股权激励",
        "鸿蒙概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 83.34,
      "target_price": 95.5,
      "risk_reward": 0.31,
      "support": 86.38,
      "resistance": 95.5,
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
      "final_score": 9.3,
      "mix_pct": 95.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AI手机",
        "AI智能体",
        "股权激励",
        "大盘股",
        "AI眼镜",
        "上证180",
        "MSCI中国",
        "AIPC"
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
      "final_score": 8.9,
      "mix_pct": 75.0,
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
        "大盘股",
        "深成500",
        "猪肉概念",
        "MSCI中国",
        "行业龙头",
        "融资融券",
        "富时罗素"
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
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.26,
      "final_score": 8.9,
      "mix_pct": 75.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "雄安新区",
        "中盘价值",
        "氢能源",
        "新能源",
        "上证180",
        "天然气",
        "MSCI中国",
        "油气资源"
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
      "code": "601328",
      "name": "交通银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.69,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.8,
      "final_score": 8.8,
      "mix_pct": 70.0,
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
        "机构重仓",
        "跨境支付",
        "长期破净",
        "红利破净股",
        "QFII重仓",
        "中特估",
        "破增发价股"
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
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.01,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.68,
      "final_score": 8.4,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "QFII重仓",
        "充电桩",
        "华为汽车",
        "先进制造风格",
        "富时罗素",
        "新能源车",
        "上证380",
        "一带一路"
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
      "code": "603038",
      "name": "华立股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 15.23,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -3.67,
      "final_score": 8.32,
      "mix_pct": 46.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "其他制造业",
      "concepts": [
        "2026中报预增",
        "大数据",
        "鸿蒙概念"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.88,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.41,
      "final_score": 8.3,
      "mix_pct": 45.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "深股通",
        "深证100R",
        "绿色电力",
        "大盘股",
        "深成500",
        "转债标的",
        "机构重仓",
        "核污染防治"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 4.39,
      "target_price": 4.98,
      "risk_reward": 0.2,
      "support": 4.54,
      "resistance": 4.98,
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
      "final_score": 8.2,
      "mix_pct": 40.0,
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
      "code": "688235",
      "name": "百济神州",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 297.9,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -2.3,
      "final_score": 8.1,
      "mix_pct": 35.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-09",
      "stop_loss": 268.11,
      "target_price": 311.0,
      "risk_reward": 0.44,
      "support": 260.0,
      "resistance": 311.0,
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
      "final_score": 8.1,
      "mix_pct": 35.0,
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
        "机构重仓",
        "跨境支付",
        "长期破净",
        "上证180",
        "蚂蚁概念",
        "互联网金融",
        "富时罗素"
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
      "final_score": 8.1,
      "mix_pct": 35.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "铁路基建",
        "大盘股",
        "上证180",
        "MSCI中国",
        "机构重仓",
        "行业龙头",
        "融资融券",
        "富时罗素"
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
      "final_score": 8.0,
      "mix_pct": 30.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "机构重仓",
        "快递概念",
        "统一大市场",
        "中特估",
        "跨境电商",
        "富时罗素",
        "上证380",
        "一带一路"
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
      "code": "601988",
      "name": "中国银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.12,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.28,
      "final_score": 7.9,
      "mix_pct": 25.0,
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
        "机构重仓",
        "跨境支付",
        "长期破净",
        "红利破净股",
        "中特估",
        "上证180",
        "互联网金融"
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
      "code": "601919",
      "name": "中远海控",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 17.82,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.71,
      "final_score": 7.9,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "水上运输业",
      "concepts": [
        "大盘股",
        "中特估",
        "近期新高",
        "海洋经济",
        "上证180",
        "周期股",
        "富时罗素",
        "一带一路"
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
      "code": "601000",
      "name": "唐山港",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -2.84,
      "final_score": 7.9,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "水上运输业",
      "concepts": [
        "雄安新区",
        "中证500",
        "价值股",
        "标准普尔",
        "小盘股",
        "融资融券",
        "小盘价值",
        "富时罗素"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 4.63,
      "target_price": 5.36,
      "risk_reward": 0.43,
      "support": 4.79,
      "resistance": 5.36,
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
      "final_score": 7.8,
      "mix_pct": 20.0,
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
        "机构重仓",
        "跨境支付",
        "长期破净",
        "红利破净股",
        "参股保险",
        "参股银行",
        "中特估"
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
      "code": "600377",
      "name": "宁沪高速",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 14.1,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.74,
      "final_score": 7.8,
      "mix_pct": 20.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "道路运输业",
      "concepts": [
        "中证500",
        "大盘股",
        "机构重仓",
        "标准普尔",
        "AH股",
        "融资融券",
        "富时罗素",
        "红利股"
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
      "code": "002456",
      "name": "欧菲光",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.36,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 10.04,
      "final_score": 7.71,
      "mix_pct": 15.4,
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
        "深成500",
        "传感器",
        "车联网(车路云)",
        "华为概念",
        "半导体概念",
        "OLED",
        "深圳特区",
        "深股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "final_score": 7.6,
      "mix_pct": 10.0,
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
        "机构重仓",
        "跨境支付",
        "长期破净",
        "红利破净股",
        "中特估",
        "上证180",
        "互联网金融"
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
      "code": "688787",
      "name": "海天瑞声",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 113.6,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.86,
      "final_score": 7.55,
      "mix_pct": 7.7,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [],
      "enter_date": "2026-12-08",
      "stop_loss": 102.24,
      "target_price": 155.5,
      "risk_reward": 3.69,
      "support": 82.02,
      "resistance": 142.68,
      "factor_actions": []
    },
    {
      "code": "002069",
      "name": "獐子岛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 4.0,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -6.1,
      "final_score": 7.55,
      "mix_pct": 7.7,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "渔业",
      "concepts": [
        "预制菜概念",
        "电商概念",
        "海洋经济",
        "冷链物流",
        "低价股",
        "破发股",
        "央国企改革",
        "水产概念"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002855",
      "name": "捷荣技术",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.94,
      "final_score": 7.4,
      "mix_pct": 0.0,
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
        "消费电子概念",
        "华为概念",
        "智能穿戴",
        "无线耳机",
        "虚拟现实",
        "光伏概念",
        "超跌股"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "final_score": 7.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "航空运输业",
      "concepts": [
        "中盘价值",
        "中证500",
        "冷链物流",
        "机构重仓",
        "快递概念",
        "跨境电商",
        "融资融券",
        "中盘股"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 18.44,
      "target_price": 20.77,
      "risk_reward": 0.14,
      "support": 17.86,
      "resistance": 20.77,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-09 18:58:11",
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
    "ima_data_date": "2026-12-08",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-09 18:58:11"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-09 18:00:59",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-08",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-09"
  }
};