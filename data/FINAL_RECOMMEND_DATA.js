window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-13 01:43:20",
  "crisis_score": 35.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-13 00:50:38",
    "degraded": false,
    "effective": {
      "jinzuan": -1.343,
      "chan": 0.061,
      "trend": -0.193,
      "jigou": 0.627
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
      "generated": "2026-12-13 00:50:38",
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
    "date": "2026-12-11",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3629.1,
    "ma20": 3598.44,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-11",
    "pool_total": 8,
    "new_selected": 8,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": null,
    "source": null,
    "covered": 0,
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
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 63.94,
      "target_price": 94.7,
      "risk_reward": 3.33,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.75,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 5.1
      },
      "resonance": 1,
      "strength": 5.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 5.1,
      "mix_pct": 100.0,
      "buy_score": 5.1,
      "enter_date": "2026-12-11",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "沪股通",
        "机器人概念",
        "机构重仓",
        "2026一季报预增",
        "融资融券",
        "工业母机",
        "专精特新",
        "2026中报预增"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.84,
      "target_price": 35.64,
      "risk_reward": 0.4,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 0.97,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.2
      },
      "resonance": 1,
      "strength": 4.2,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.2,
      "mix_pct": 66.7,
      "buy_score": 4.2,
      "enter_date": "2026-12-11",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "MSCI中国",
        "特斯拉概念",
        "充电桩",
        "新能源车",
        "融资融券",
        "先进制造风格",
        "中证500",
        "沪股通"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
      "rank": 3,
      "code": "300408",
      "name": "三环集团",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 60.48,
      "target_price": 139.5,
      "risk_reward": 10.76,
      "support": 61.58,
      "resistance": 85.5,
      "atr": 4.99,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.1
      },
      "resonance": 1,
      "strength": 4.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.1,
      "mix_pct": 63.0,
      "buy_score": 4.1,
      "enter_date": "2026-12-11",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "MSCI中国",
        "5G概念",
        "百元股",
        "MLCC",
        "深成500",
        "融资融券",
        "创业板综",
        "科技风格"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "000759",
      "name": "中百集团",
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
        "强势跟踪": 78.0
      },
      "resonance": 1,
      "strength": 78.0,
      "final_score": 5.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-11",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 78；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "零售业",
      "concepts": [
        "趋势股",
        "深股通",
        "新零售",
        "一带一路",
        "社区团购",
        "降解塑料",
        "央国企改革",
        "昨日高换手"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "stop_loss": 63.94,
      "target_price": 94.7,
      "risk_reward": 3.33,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.75,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 5.1
      },
      "resonance": 1,
      "strength": 5.1,
      "final_score": 5.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-11",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "沪股通",
        "机器人概念",
        "机构重仓",
        "2026一季报预增",
        "融资融券",
        "工业母机",
        "专精特新",
        "2026中报预增"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
      "rank": 3,
      "code": "000521",
      "name": "长虹美菱",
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
        "强势跟踪": 77.0
      },
      "resonance": 1,
      "strength": 77.0,
      "final_score": 4.71,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-11",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 77；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "医疗器械概念",
        "AB股",
        "电商概念",
        "垃圾分类",
        "人工智能",
        "华为海思",
        "百度概念",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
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
      "code": "000759",
      "name": "中百集团",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 5.1,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "零售业",
      "concepts": [
        "趋势股",
        "深股通",
        "新零售",
        "一带一路",
        "社区团购",
        "降解塑料",
        "央国企改革",
        "昨日高换手"
      ],
      "enter_date": "2026-12-11",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 5.1,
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
        "沪股通",
        "机器人概念",
        "机构重仓",
        "2026一季报预增",
        "融资融券",
        "工业母机",
        "专精特新",
        "2026中报预增"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 63.94,
      "target_price": 94.7,
      "risk_reward": 3.33,
      "support": 63.42,
      "resistance": 92.0,
      "factor_actions": []
    },
    {
      "code": "000521",
      "name": "长虹美菱",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.71,
      "mix_pct": 85.7,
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
        "医疗器械概念",
        "AB股",
        "电商概念",
        "垃圾分类",
        "人工智能",
        "华为海思",
        "百度概念",
        "融资融券"
      ],
      "enter_date": "2026-12-11",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.2,
      "mix_pct": 66.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "MSCI中国",
        "特斯拉概念",
        "充电桩",
        "新能源车",
        "融资融券",
        "先进制造风格",
        "中证500",
        "沪股通"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 30.84,
      "target_price": 35.64,
      "risk_reward": 0.4,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.1,
      "mix_pct": 63.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "MSCI中国",
        "5G概念",
        "百元股",
        "MLCC",
        "深成500",
        "融资融券",
        "创业板综",
        "科技风格"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 60.48,
      "target_price": 139.5,
      "risk_reward": 10.76,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.0,
      "mix_pct": 59.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "MSCI中国",
        "AH股",
        "金融地产风格",
        "深股通",
        "深成500",
        "证金持股",
        "富时罗素",
        "互联网金融"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 17.16,
      "target_price": 21.23,
      "risk_reward": 1.13,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "000978",
      "name": "桂林旅游",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.94,
      "mix_pct": 57.1,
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
        "QFII重仓",
        "央国企改革",
        "旅游酒店",
        "文娱消费",
        "旅游概念",
        "西部大开发"
      ],
      "enter_date": "2026-12-11",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.5,
      "mix_pct": 40.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "MSCI中国",
        "虚拟机器人",
        "百元股",
        "深成500",
        "人工智能",
        "长江三角",
        "鸿蒙概念",
        "融资融券"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 177.19,
      "target_price": 219.62,
      "risk_reward": 1.16,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.4,
      "mix_pct": 37.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "MSCI中国",
        "特斯拉概念",
        "大盘价值",
        "反内卷概念",
        "深成500",
        "2026一季报预增",
        "融资融券",
        "西部大开发"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 28.93,
      "target_price": 43.68,
      "risk_reward": 3.59,
      "support": 30.2,
      "resistance": 34.57,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.3,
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
        "MSCI中国",
        "茅指数",
        "大盘价值",
        "融资融券",
        "金融地产风格",
        "沪股通",
        "央视50",
        "深圳特区"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 38.26,
      "target_price": 44.16,
      "risk_reward": 0.39,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.0,
      "mix_pct": 22.2,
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
        "大盘股",
        "深股通",
        "深成500",
        "行业龙头",
        "HS300",
        "深证100R",
        "标准普尔"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 45.61,
      "target_price": 51.51,
      "risk_reward": 0.16,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.9,
      "mix_pct": 18.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "沪股通",
        "一带一路",
        "换电概念",
        "机器人概念",
        "2026一季报预增",
        "专精特新"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 6.15,
      "target_price": 7.8,
      "risk_reward": 1.42,
      "support": 6.1,
      "resistance": 7.66,
      "factor_actions": []
    },
    {
      "code": "688826",
      "name": "频准激光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.9,
      "mix_pct": 18.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-11",
      "stop_loss": 508.77,
      "target_price": 879.88,
      "risk_reward": 5.56,
      "support": 424.26,
      "resistance": 738.88,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.8,
      "mix_pct": 14.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "MSCI中国",
        "茅指数",
        "深成500",
        "充电桩",
        "新能源车",
        "低空经济",
        "宁组合",
        "消费电子概念"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 36.45,
      "target_price": 54.5,
      "risk_reward": 3.46,
      "support": 39.69,
      "resistance": 47.09,
      "factor_actions": []
    },
    {
      "code": "603696",
      "name": "安记食品",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.79,
      "mix_pct": 14.3,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "食品制造业",
      "concepts": [
        "调味品概念",
        "QFII重仓",
        "机构重仓",
        "味蕾经济",
        "融资融券"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300007",
      "name": "汉威科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 11.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "新能源车",
        "电子身份证",
        "消费电子概念",
        "融资融券",
        "创业板综",
        "智能家居",
        "节能环保",
        "人脑工程"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 34.96,
      "target_price": 45.42,
      "risk_reward": 1.69,
      "support": 29.12,
      "resistance": 45.42,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 11.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "融资融券",
        "中证500",
        "红利股",
        "沪股通",
        "跨境电商",
        "一带一路",
        "机构重仓",
        "统一大市场"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 6.49,
      "target_price": 7.49,
      "risk_reward": 0.39,
      "support": 6.82,
      "resistance": 7.49,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
      "mix_pct": 7.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "MSCI中国",
        "大盘价值",
        "长江三角",
        "融资融券",
        "金融地产风格",
        "沪股通",
        "证金持股",
        "机构重仓"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 9.34,
      "target_price": 10.89,
      "risk_reward": 0.49,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
      "mix_pct": 7.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "AH股",
        "绿色电力",
        "深股通",
        "大盘价值",
        "中特估",
        "深成500",
        "富时罗素",
        "核污染防治"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 4.38,
      "target_price": 4.98,
      "risk_reward": 0.23,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
      "mix_pct": 7.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "MSCI中国",
        "天然气",
        "沪股通",
        "新能源",
        "氢能源",
        "雄安新区",
        "行业龙头",
        "HS300"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 19.57,
      "target_price": 23.27,
      "risk_reward": 0.7,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
      "mix_pct": 7.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "MSCI中国",
        "大盘股",
        "沪股通",
        "中特估",
        "央国企改革",
        "行业龙头",
        "HS300",
        "机构重仓"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 4.78,
      "target_price": 5.38,
      "risk_reward": 0.13,
      "support": 5.11,
      "resistance": 5.38,
      "factor_actions": []
    },
    {
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.5,
      "mix_pct": 3.7,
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
        "半导体概念",
        "人工智能",
        "WiFi",
        "消费电子概念",
        "融资融券",
        "中证500",
        "智能家居"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 137.25,
      "target_price": 183.85,
      "risk_reward": 2.06,
      "support": 130.0,
      "resistance": 178.28,
      "factor_actions": []
    },
    {
      "code": "003025",
      "name": "思进智能",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.5,
      "mix_pct": 3.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "新型工业化",
        "工业母机",
        "专精特新",
        "军工"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 9.74,
      "target_price": 12.46,
      "risk_reward": 1.52,
      "support": 9.69,
      "resistance": 11.34,
      "factor_actions": []
    },
    {
      "code": "603191",
      "name": "望变电气",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.4,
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
        "西部大开发",
        "水利建设",
        "沪股通",
        "电网概念",
        "智能电网",
        "雅下水电概念",
        "充电桩",
        "一带一路"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300313",
      "name": "天山生物",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "畜牧业",
      "concepts": [
        "微盘股",
        "创业板综"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000812",
      "name": "陕西金叶",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "印刷和记录媒介复制业",
      "concepts": [
        "参股券商",
        "职业教育",
        "破增发价股",
        "包装材料",
        "创投",
        "融资融券",
        "在线教育",
        "西部大开发"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600724",
      "name": "宁波富达",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "沪股通",
        "破增发价股",
        "央国企改革",
        "长江三角",
        "红利股"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 3.98,
      "target_price": 5.18,
      "risk_reward": 1.72,
      "support": 3.95,
      "resistance": 4.44,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-13 01:43:19",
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
    "ima_data_date": "2026-12-11",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-13 01:43:20"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-11 00:54:04",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-11",
    "pool_total": 28,
    "price_snapshot_date": ""
  }
};