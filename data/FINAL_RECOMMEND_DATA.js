window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-08 23:42:47",
  "crisis_score": 34.9,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 25,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-08 22:10:43",
    "degraded": false,
    "effective": {
      "jinzuan": -1.312,
      "chan": 0.125,
      "trend": -0.374,
      "jigou": 0.675
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 591,
      "chan": 882,
      "trend": 284,
      "jigou": 611
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-08 22:10:43",
      "hit": 4,
      "n_snapshots": 125,
      "date_range": [
        "2026-06-06",
        "2026-12-07"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-07） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-08",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 12.19,
    "ma20": 12.17,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-07",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-08",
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
      "code": "002311",
      "name": "海大集团",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.8,
      "close_date": "2026-12-08",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.57,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 45.72,
      "target_price": 51.51,
      "risk_reward": 0.14,
      "support": 46.8,
      "resistance": 51.51,
      "atr": 1.32,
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
      "mix_pct": 100.0,
      "buy_score": 10.0,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "富时罗素",
        "水产概念",
        "MSCI中国",
        "猪肉概念",
        "HS300",
        "大盘股",
        "深成500",
        "消费风格"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 50.8,
        "latest_price": 50.8,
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
      "code": "601939",
      "name": "建设银行",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.04,
      "close_date": "2026-12-08",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.71,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 10.84,
      "target_price": 12.78,
      "risk_reward": 0.61,
      "support": 11.8,
      "resistance": 12.78,
      "atr": 0.36,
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
      "mix_pct": 73.9,
      "buy_score": 9.4,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "货币金融服务",
      "concepts": [
        "破净股",
        "金融地产风格",
        "机构重仓",
        "央国企改革",
        "大盘价值",
        "中特估",
        "HS300",
        "央视50"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 12.04,
        "latest_price": 12.04,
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
      "code": "688018",
      "name": "乐鑫科技",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 159.16,
      "close_date": "2026-12-08",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 6.11,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 143.24,
      "target_price": 183.85,
      "risk_reward": 1.55,
      "support": 130.0,
      "resistance": 178.28,
      "atr": 13.11,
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
      "mix_pct": 69.6,
      "buy_score": 9.3,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "百元股",
        "通信技术",
        "机构重仓",
        "中盘股",
        "国产芯片",
        "股权激励",
        "物联网",
        "沪股通"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 159.16,
        "latest_price": 159.16,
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
      "close": 6.07,
      "close_date": "2026-12-08",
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
        "强势跟踪": 78.0
      },
      "resonance": 1,
      "strength": 78.0,
      "final_score": 10.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-07",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 78；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "新材料",
        "破净股",
        "华为海思",
        "央国企改革",
        "冷链物流",
        "AB股",
        "物联网",
        "净水概念"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 6.07,
        "latest_price": 6.07,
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
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.8,
      "close_date": "2026-12-08",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.57,
      "stop_loss": 45.72,
      "target_price": 51.51,
      "risk_reward": 0.14,
      "support": 46.8,
      "resistance": 51.51,
      "atr": 1.32,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 10.0
      },
      "resonance": 1,
      "strength": 10.0,
      "final_score": 10.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "富时罗素",
        "水产概念",
        "MSCI中国",
        "猪肉概念",
        "HS300",
        "大盘股",
        "深成500",
        "消费风格"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 50.8,
        "latest_price": 50.8,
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
      "code": "001255",
      "name": "博菲电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 27.9,
      "close_date": "2026-12-08",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.57,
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
        "强势跟踪": 75.0
      },
      "resonance": 1,
      "strength": 75.0,
      "final_score": 9.54,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-07",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 75；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "新材料",
        "QFII重仓",
        "有机硅概念",
        "新能源车",
        "微盘股",
        "机构重仓",
        "IGBT概念",
        "核能核电"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 27.9,
        "latest_price": 27.9,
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
      "close": 6.07,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 9.96,
      "final_score": 10.0,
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
        "新材料",
        "破净股",
        "华为海思",
        "央国企改革",
        "冷链物流",
        "AB股",
        "物联网",
        "净水概念"
      ],
      "enter_date": "2026-12-07",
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
      "close": 50.8,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.57,
      "final_score": 10.0,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "富时罗素",
        "水产概念",
        "MSCI中国",
        "猪肉概念",
        "HS300",
        "大盘股",
        "深成500",
        "消费风格"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 45.72,
      "target_price": 51.51,
      "risk_reward": 0.14,
      "support": 46.8,
      "resistance": 51.51,
      "factor_actions": []
    },
    {
      "code": "001255",
      "name": "博菲电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 27.9,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.57,
      "final_score": 9.54,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "新材料",
        "QFII重仓",
        "有机硅概念",
        "新能源车",
        "微盘股",
        "机构重仓",
        "IGBT概念",
        "核能核电"
      ],
      "enter_date": "2026-12-07",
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
      "close": 12.04,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -1.71,
      "final_score": 9.4,
      "mix_pct": 73.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "破净股",
        "金融地产风格",
        "机构重仓",
        "央国企改革",
        "大盘价值",
        "中特估",
        "HS300",
        "央视50"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 10.84,
      "target_price": 12.78,
      "risk_reward": 0.61,
      "support": 11.8,
      "resistance": 12.78,
      "factor_actions": []
    },
    {
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 159.16,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 6.11,
      "final_score": 9.3,
      "mix_pct": 69.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "百元股",
        "通信技术",
        "机构重仓",
        "中盘股",
        "国产芯片",
        "股权激励",
        "物联网",
        "沪股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 143.24,
      "target_price": 183.85,
      "risk_reward": 1.55,
      "support": 130.0,
      "resistance": 178.28,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.5,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.8,
      "final_score": 9.3,
      "mix_pct": 69.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "周期股",
        "行业龙头",
        "机构重仓",
        "央国企改革",
        "大盘价值",
        "煤化工概念",
        "HS300",
        "趋势股"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 44.55,
      "target_price": 53.0,
      "risk_reward": 0.71,
      "support": 48.38,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.53,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 0.05,
      "final_score": 9.2,
      "mix_pct": 65.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "新能源",
        "特高压",
        "深成500",
        "工业母机",
        "光伏概念",
        "电网概念",
        "融资融券",
        "小盘价值"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 17.58,
      "target_price": 20.93,
      "risk_reward": 0.72,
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
      "close": 42.27,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.4,
      "final_score": 9.2,
      "mix_pct": 65.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "破净股",
        "金融地产风格",
        "大盘价值",
        "HS300",
        "央视50",
        "沪股通",
        "标准普尔",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 38.04,
      "target_price": 44.16,
      "risk_reward": 0.45,
      "support": 41.43,
      "resistance": 44.16,
      "factor_actions": []
    },
    {
      "code": "601988",
      "name": "中国银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.14,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -1.38,
      "final_score": 9.1,
      "mix_pct": 60.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "破净股",
        "金融地产风格",
        "机构重仓",
        "央国企改革",
        "中特估",
        "HS300",
        "央视50",
        "沪股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 6.43,
      "target_price": 7.57,
      "risk_reward": 0.6,
      "support": 6.88,
      "resistance": 7.57,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 57.6,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 3.92,
      "final_score": 9.1,
      "mix_pct": 60.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "深圳特区",
        "MLOps概念",
        "养老金",
        "AIPC",
        "MSCI中国",
        "大盘股",
        "HS300",
        "沪股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 51.84,
      "target_price": 67.29,
      "risk_reward": 1.68,
      "support": 55.2,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.35,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 0.14,
      "final_score": 8.8,
      "mix_pct": 47.8,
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
        "央国企改革",
        "中盘股",
        "冷链物流",
        "沪股通",
        "标准普尔",
        "中字头",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 6.62,
      "target_price": 7.49,
      "risk_reward": 0.19,
      "support": 6.82,
      "resistance": 7.49,
      "factor_actions": []
    },
    {
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.41,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -1.79,
      "final_score": 8.5,
      "mix_pct": 34.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "燃料电池概念",
        "富时罗素",
        "新能源",
        "雄安新区",
        "MSCI中国",
        "中盘股",
        "HS300",
        "氢能源"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 19.27,
      "target_price": 23.27,
      "risk_reward": 0.87,
      "support": 20.16,
      "resistance": 23.27,
      "factor_actions": []
    },
    {
      "code": "300413",
      "name": "芒果超媒",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 24.5,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 2.51,
      "final_score": 8.5,
      "mix_pct": 34.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "AI语料",
        "知识产权",
        "文娱消费",
        "央国企改革",
        "中盘股",
        "独角兽",
        "多模态AI",
        "元宇宙概念"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 22.05,
      "target_price": 38.88,
      "risk_reward": 5.87,
      "support": 23.68,
      "resistance": 38.88,
      "factor_actions": []
    },
    {
      "code": "002173",
      "name": "创新医疗",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 16.06,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -6.9,
      "final_score": 8.31,
      "mix_pct": 26.7,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "卫生",
      "concepts": [
        "长江三角",
        "养老概念",
        "婴童概念",
        "华为昇腾",
        "昨日高振幅",
        "医疗器械概念",
        "AI制药（医疗）",
        "融资融券"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000555",
      "name": "神州信息",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 13.42,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 3.39,
      "final_score": 8.31,
      "mix_pct": 26.7,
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
        "智慧城市",
        "鸿蒙概念",
        "机构重仓",
        "独角兽",
        "小盘价值",
        "信创",
        "云计算",
        "数字货币"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688608",
      "name": "恒玄科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 119.71,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 9.29,
      "final_score": 8.3,
      "mix_pct": 26.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-08",
      "stop_loss": 107.74,
      "target_price": 141.6,
      "risk_reward": 1.83,
      "support": 97.51,
      "resistance": 137.96,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 108.28,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 14.36,
      "final_score": 8.2,
      "mix_pct": 21.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "机器视觉",
        "中证500",
        "中盘股",
        "国产芯片",
        "3D摄像头",
        "元宇宙概念",
        "机器人概念",
        "沪股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 97.45,
      "target_price": 122.88,
      "risk_reward": 1.35,
      "support": 82.29,
      "resistance": 122.88,
      "factor_actions": []
    },
    {
      "code": "600019",
      "name": "宝钢股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.08,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.98,
      "final_score": 8.1,
      "mix_pct": 17.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "破净股",
        "周期股",
        "行业龙头",
        "长期破净",
        "低碳冶金",
        "央国企改革",
        "大盘价值",
        "特斯拉概念"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 5.47,
      "target_price": 6.35,
      "risk_reward": 0.44,
      "support": 5.92,
      "resistance": 6.35,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.86,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -0.2,
      "final_score": 8.0,
      "mix_pct": 13.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "深圳特区",
        "转债标的",
        "富时罗素",
        "核能核电",
        "大盘股",
        "HS300",
        "融资融券",
        "深证100R"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 4.37,
      "target_price": 4.98,
      "risk_reward": 0.25,
      "support": 4.54,
      "resistance": 4.98,
      "factor_actions": []
    },
    {
      "code": "002223",
      "name": "鱼跃医疗",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 29.06,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 0.8,
      "final_score": 7.9,
      "mix_pct": 8.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "养老概念",
        "医药医疗风格",
        "中盘股",
        "幽门螺杆菌概念",
        "标准普尔",
        "融资融券",
        "中盘价值",
        "养老金"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 26.15,
      "target_price": 29.6,
      "risk_reward": 0.19,
      "support": 26.72,
      "resistance": 29.16,
      "factor_actions": []
    },
    {
      "code": "601328",
      "name": "交通银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.76,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -2.45,
      "final_score": 7.8,
      "mix_pct": 4.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "破净股",
        "QFII重仓",
        "长期破净",
        "金融地产风格",
        "机构重仓",
        "大盘价值",
        "HS300",
        "沪股通"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 7.88,
      "target_price": 9.34,
      "risk_reward": 0.66,
      "support": 8.33,
      "resistance": 9.34,
      "factor_actions": []
    },
    {
      "code": "300012",
      "name": "华测检测",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 16.28,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 1.62,
      "final_score": 7.8,
      "mix_pct": 4.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "房屋检测",
        "CRO",
        "创新药",
        "土壤修复",
        "创业板综",
        "消费风格",
        "创新医疗服务",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 14.65,
      "target_price": 16.44,
      "risk_reward": 0.1,
      "support": 14.9,
      "resistance": 16.44,
      "factor_actions": []
    },
    {
      "code": "300050",
      "name": "世纪鼎利",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 5.62,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -3.6,
      "final_score": 7.7,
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
        "工业互联",
        "QFII重仓",
        "低空经济",
        "华为概念",
        "大数据",
        "创业板综",
        "电子车牌",
        "5G概念"
      ],
      "enter_date": "2026-12-07",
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
      "close": 7.78,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": 4.85,
      "final_score": 7.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "AI语料",
        "知识产权",
        "文娱消费",
        "算力概念",
        "元宇宙概念",
        "大数据",
        "影视概念",
        "创业板综"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 7.0,
      "target_price": 12.2,
      "risk_reward": 5.68,
      "support": 7.09,
      "resistance": 12.2,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.27,
      "close_date": "2026-12-08",
      "close_verified": true,
      "pct_chg": -1.44,
      "final_score": 7.7,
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
        "破净股",
        "金融地产风格",
        "机构重仓",
        "大盘价值",
        "HS300",
        "沪股通",
        "标准普尔",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 9.24,
      "target_price": 10.89,
      "risk_reward": 0.6,
      "support": 10.03,
      "resistance": 10.89,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-08 23:42:47",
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
    "ima_data_date": "2026-12-07",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-08 23:42:47"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-08 22:20:19",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-07",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-08"
  }
};