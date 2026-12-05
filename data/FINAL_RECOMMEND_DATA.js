window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-05 20:01:45",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-05 18:52:46",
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
      "generated": "2026-12-05 18:52:46",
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
    "close": 3653.22,
    "ma20": 3609.09,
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
    "通信设备",
    "金属新材料",
    "通用设备",
    "自动化设备",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "300418",
      "name": "昆仑万维",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 34.23,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -4.06,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.81,
      "target_price": 47.88,
      "risk_reward": 3.99,
      "support": 30.86,
      "resistance": 43.83,
      "atr": 2.17,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.6
      },
      "resonance": 1,
      "strength": 7.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.6,
      "mix_pct": 100.0,
      "buy_score": 7.6,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "深证100R",
        "创业成份",
        "人工智能",
        "AIGC概念",
        "AI智能体",
        "短剧互动游戏",
        "网络游戏",
        "AI语料"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 34.23,
        "latest_price": 34.23,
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
      "code": "301171",
      "name": "易点天下",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 28.51,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -5.56,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 25.66,
      "target_price": 41.34,
      "risk_reward": 4.5,
      "support": 25.03,
      "resistance": 38.72,
      "atr": 2.12,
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
      "mix_pct": 85.5,
      "buy_score": 6.5,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "腾讯云",
        "QFII重仓",
        "人工智能",
        "AIGC概念",
        "小盘成长",
        "虚拟机器人",
        "Kimi概念",
        "跨境电商"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 28.51,
        "latest_price": 28.51,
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
      "code": "000708",
      "name": "中信特钢",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.38,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -0.16,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 11.51,
      "target_price": 13.68,
      "risk_reward": 1.5,
      "support": null,
      "resistance": null,
      "atr": null,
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
      "mix_pct": 51.3,
      "buy_score": 3.9,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "深证100R",
        "央国企改革",
        "融资融券",
        "商业航天",
        "地下管网",
        "富时罗素",
        "深成500",
        "大盘股"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 12.38,
        "latest_price": 12.38,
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
      "final_score": 7.6,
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
        "2026中报预增",
        "海南自贸",
        "光刻机(胶)",
        "深股通",
        "人工智能",
        "机器人概念",
        "深圳特区",
        "区块链"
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
      "code": "300418",
      "name": "昆仑万维",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 34.23,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -4.06,
      "stop_loss": 30.81,
      "target_price": 47.88,
      "risk_reward": 3.99,
      "support": 30.86,
      "resistance": 43.83,
      "atr": 2.17,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.6
      },
      "resonance": 1,
      "strength": 7.6,
      "final_score": 7.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "深证100R",
        "创业成份",
        "人工智能",
        "AIGC概念",
        "AI智能体",
        "短剧互动游戏",
        "网络游戏",
        "AI语料"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 34.23,
        "latest_price": 34.23,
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
      "code": "301171",
      "name": "易点天下",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 28.51,
      "close_date": "2026-12-05",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -5.56,
      "stop_loss": 25.66,
      "target_price": 41.34,
      "risk_reward": 4.5,
      "support": 25.03,
      "resistance": 38.72,
      "atr": 2.12,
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
      "reason": "因子积分榜入选（第2名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "腾讯云",
        "QFII重仓",
        "人工智能",
        "AIGC概念",
        "小盘成长",
        "虚拟机器人",
        "Kimi概念",
        "跨境电商"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 28.51,
        "latest_price": 28.51,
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
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 7.6,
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
        "2026中报预增",
        "海南自贸",
        "光刻机(胶)",
        "深股通",
        "人工智能",
        "机器人概念",
        "深圳特区",
        "区块链"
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
      "code": "300418",
      "name": "昆仑万维",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 34.23,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -4.06,
      "final_score": 7.6,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "深证100R",
        "创业成份",
        "人工智能",
        "AIGC概念",
        "AI智能体",
        "短剧互动游戏",
        "网络游戏",
        "AI语料"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 30.81,
      "target_price": 47.88,
      "risk_reward": 3.99,
      "support": 30.86,
      "resistance": 43.83,
      "factor_actions": []
    },
    {
      "code": "301171",
      "name": "易点天下",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 28.51,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.56,
      "final_score": 6.5,
      "mix_pct": 85.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "腾讯云",
        "QFII重仓",
        "人工智能",
        "AIGC概念",
        "小盘成长",
        "虚拟机器人",
        "Kimi概念",
        "跨境电商"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 25.66,
      "target_price": 41.34,
      "risk_reward": 4.5,
      "support": 25.03,
      "resistance": 38.72,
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
      "final_score": 5.7,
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
        "华为概念",
        "融资融券",
        "深股通",
        "荣耀概念",
        "低价股",
        "显示技术",
        "玻璃基板",
        "3D玻璃"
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
      "code": "000708",
      "name": "中信特钢",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.38,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -0.16,
      "final_score": 3.9,
      "mix_pct": 51.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "深证100R",
        "央国企改革",
        "融资融券",
        "商业航天",
        "地下管网",
        "富时罗素",
        "深成500",
        "大盘股"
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
      "final_score": 3.3,
      "mix_pct": 43.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "HS300",
        "融资融券",
        "深证100R",
        "深股通",
        "QFII重仓",
        "证金持股",
        "互联网金融",
        "破净股"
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
      "code": "600150",
      "name": "中国船舶",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 35.45,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": 0.8,
      "final_score": 3.1,
      "mix_pct": 40.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "2026中报预增",
        "上证50",
        "IPO受益",
        "中特估",
        "一带一路",
        "并购重组概念",
        "央国企改革",
        "军工"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 31.91,
      "target_price": 40.97,
      "risk_reward": 1.56,
      "support": 33.38,
      "resistance": 35.87,
      "factor_actions": []
    },
    {
      "code": "300661",
      "name": "圣邦股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 78.05,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -5.13,
      "final_score": 2.5,
      "mix_pct": 32.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "创业成份",
        "人工智能",
        "科技风格",
        "基金重仓",
        "融资融券",
        "AH股",
        "富时罗素",
        "深成500"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 70.25,
      "target_price": 127.47,
      "risk_reward": 6.33,
      "support": 69.8,
      "resistance": 88.76,
      "factor_actions": []
    },
    {
      "code": "600186",
      "name": "莲花控股",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.22,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -7.59,
      "final_score": 1.8,
      "mix_pct": 23.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "2026中报预增",
        "味蕾经济",
        "融资融券",
        "机构重仓",
        "算力概念",
        "AI智能体",
        "小盘成长",
        "消费风格"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 9.2,
      "target_price": 14.18,
      "risk_reward": 3.88,
      "support": 7.89,
      "resistance": 11.68,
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
      "mix_pct": 21.1,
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
      "code": "002164",
      "name": "宁波东力",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 23.51,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": 1.29,
      "final_score": 1.0,
      "mix_pct": 13.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "2026中报预增",
        "融资融券",
        "机器人执行器",
        "减速器",
        "深股通",
        "机器人概念",
        "风能",
        "长江三角"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 21.16,
      "target_price": 27.32,
      "risk_reward": 1.62,
      "support": 16.31,
      "resistance": 27.32,
      "factor_actions": []
    },
    {
      "code": "300803",
      "name": "指南针",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 43.9,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": -3.52,
      "final_score": 1.0,
      "mix_pct": 13.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "HS300",
        "融资融券",
        "鸿蒙概念",
        "创业成份",
        "创业板综",
        "深股通",
        "人工智能",
        "互联网金融"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 39.51,
      "target_price": 62.46,
      "risk_reward": 4.23,
      "support": 38.6,
      "resistance": 47.83,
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
      "mix_pct": 10.5,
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
      "mix_pct": 10.5,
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
      "mix_pct": 5.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "2026中报预增",
        "HS300",
        "融资融券",
        "深证100R",
        "深股通",
        "机构重仓",
        "AH股",
        "证金持股"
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
      "mix_pct": 3.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AI眼镜",
        "AIPC",
        "HS300",
        "MLOps概念",
        "融资融券",
        "AI手机",
        "AI智能体",
        "深圳特区"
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
      "code": "000034",
      "name": "神州数码",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 28.71,
      "close_date": "2026-12-05",
      "close_verified": true,
      "pct_chg": 1.34,
      "final_score": 0.2,
      "mix_pct": 2.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "批发业",
      "concepts": [
        "腾讯云",
        "人工智能",
        "机器人概念",
        "DeepSeek概念",
        "数字经济",
        "液冷概念",
        "融资融券",
        "昨日炸板"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 25.84,
      "target_price": 29.79,
      "risk_reward": 0.38,
      "support": 17.86,
      "resistance": 29.79,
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
      "mix_pct": 1.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "人脑工程",
        "QFII重仓",
        "人工智能",
        "小盘成长",
        "DeepSeek概念",
        "液冷概念",
        "融资融券",
        "商业航天"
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
        "IPO受益",
        "数字水印",
        "人工智能",
        "AI智能体",
        "DeepSeek概念",
        "数据安全",
        "长江三角",
        "融资融券"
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
        "2026中报预增",
        "中芯概念",
        "IPO受益",
        "小盘成长",
        "参股保险",
        "央国企改革",
        "长江三角",
        "融资融券"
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
        "2026中报预增",
        "创业成份",
        "人工智能",
        "AIGC概念",
        "科技风格",
        "AI智能体",
        "人形机器人",
        "网络游戏"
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
        "光通信模块",
        "融资融券",
        "CPO概念",
        "深股通",
        "创业板综",
        "专精特新",
        "小盘成长",
        "深成500"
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
        "央视50",
        "创业成份",
        "机器人概念",
        "科技风格",
        "苹果概念",
        "WiFi",
        "特斯拉概念",
        "电子烟"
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
        "2026中报预增",
        "创业成份",
        "人工智能",
        "机器人概念",
        "科技风格",
        "基金重仓",
        "MiniLED",
        "融资融券"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 86.09,
      "target_price": 151.0,
      "risk_reward": 5.79,
      "support": 79.65,
      "resistance": 120.18,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-05 20:01:45",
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
    "assessed_at": "2026-12-05 20:01:45"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-04 19:00:31",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-04",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-05"
  }
};