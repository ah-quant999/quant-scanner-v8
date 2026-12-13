window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-13 09:16:01",
  "crisis_score": 35.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-13 04:30:24",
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
      "generated": "2026-12-13 04:30:24",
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
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日 ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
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
    "date": "2026-12-13",
    "source": "CANDIDATE_QUOTES",
    "covered": 21,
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
      "close": 71.04,
      "close_date": "2026-12-13",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 0.68,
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
        "2026中报预增",
        "工业母机",
        "专精特新",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
        "entry_price": 71.04,
        "latest_price": 71.04,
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
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.27,
      "close_date": "2026-12-13",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 1.42,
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
        "新能源",
        "新能源车",
        "养老金",
        "充电桩",
        "光伏概念",
        "融资融券",
        "中盘成长",
        "中盘股"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
        "entry_price": 34.27,
        "latest_price": 34.27,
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
      "code": "300408",
      "name": "三环集团",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 67.2,
      "close_date": "2026-12-13",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -2.04,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 60.48,
      "target_price": 70.72,
      "risk_reward": 0.52,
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
        "深股通",
        "创业板综",
        "融资融券",
        "深证100R",
        "基金重仓",
        "光纤概念",
        "机构重仓",
        "被动元件概念"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
        "entry_price": 67.2,
        "latest_price": 67.2,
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
        "内贸流通",
        "央国企改革",
        "一带一路",
        "湖北自贸",
        "趋势股",
        "新零售",
        "社区团购",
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
      "close": 71.04,
      "close_date": "2026-12-13",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 0.68,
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
        "2026中报预增",
        "工业母机",
        "专精特新",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
        "entry_price": 71.04,
        "latest_price": 71.04,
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
      "code": "000521",
      "name": "长虹美菱",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 7.0,
      "close_date": "2026-12-13",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 10.06,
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
        "深股通",
        "融资融券",
        "智能家居",
        "空气能热泵",
        "百度概念",
        "阿里概念",
        "冷链物流"
      ],
      "tracking": {
        "entry_date": "2026-12-11",
        "entry_price": 7.0,
        "latest_price": 7.0,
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
        "内贸流通",
        "央国企改革",
        "一带一路",
        "湖北自贸",
        "趋势股",
        "新零售",
        "社区团购",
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
      "close": 71.04,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 0.68,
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
        "2026中报预增",
        "工业母机",
        "专精特新",
        "融资融券"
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
      "close": 7.0,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 10.06,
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
        "深股通",
        "融资融券",
        "智能家居",
        "空气能热泵",
        "百度概念",
        "阿里概念",
        "冷链物流"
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
      "close": 34.27,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 1.42,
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
        "新能源",
        "新能源车",
        "养老金",
        "充电桩",
        "光伏概念",
        "融资融券",
        "中盘成长",
        "中盘股"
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
      "close": 67.2,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -2.04,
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
        "深股通",
        "创业板综",
        "融资融券",
        "深证100R",
        "基金重仓",
        "光纤概念",
        "机构重仓",
        "被动元件概念"
      ],
      "enter_date": "2026-12-11",
      "stop_loss": 60.48,
      "target_price": 70.72,
      "risk_reward": 0.52,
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
      "close": 19.07,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -1.6,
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
        "标准普尔",
        "互联网金融",
        "AH股",
        "机构重仓",
        "券商概念",
        "2026中报预增",
        "MSCI中国",
        "深股通"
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
        "央国企改革",
        "QFII重仓",
        "西部大开发",
        "旅游酒店",
        "文娱消费",
        "旅游概念"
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
      "close": 196.88,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -2.69,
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
        "ChatGPT概念",
        "虚拟机器人",
        "深股通",
        "数据要素",
        "融资融券",
        "深证100R",
        "创业板综",
        "机构重仓"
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
      "close": 32.15,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -0.8,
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
        "固态电池",
        "2026一季报预增",
        "深股通",
        "融资融券",
        "深证100R",
        "反内卷概念",
        "标准普尔",
        "机构重仓"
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
      "close": 42.51,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 0.09,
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
        "上证50",
        "茅指数",
        "央视50",
        "权重股",
        "融资融券",
        "标准普尔",
        "破净股",
        "跨境支付"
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
      "close": 50.68,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -0.43,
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
        "标准普尔",
        "大盘股",
        "水产概念",
        "MSCI中国",
        "行业龙头",
        "深股通",
        "融资融券",
        "猪肉概念"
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
      "close": 6.83,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 1.04,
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
        "机器人概念",
        "换电概念",
        "2026一季报预增",
        "一带一路",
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
      "close": 565.3,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -4.02,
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
      "close": 40.5,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -1.12,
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
        "茅指数",
        "固态电池",
        "消费电子概念",
        "胎压监测",
        "新能源车",
        "充电桩",
        "深股通",
        "创业板综"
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
        "味蕾经济",
        "机构重仓",
        "QFII重仓",
        "融资融券",
        "调味品概念"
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
      "close": 38.84,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -0.26,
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
        "小盘成长",
        "胎压监测",
        "新能源车",
        "深股通",
        "创业板综",
        "融资融券",
        "无线耳机",
        "智能家居"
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
      "close": 7.21,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 0.0,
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
        "统一大市场",
        "快递概念",
        "融资融券",
        "中盘股",
        "标准普尔",
        "中证500",
        "冷链物流",
        "机构重仓"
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
      "close": 10.38,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 1.07,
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
        "蚂蚁概念",
        "权重股",
        "融资融券",
        "标准普尔",
        "机构重仓",
        "破净股",
        "长江三角",
        "跨境支付"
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
      "close": 4.87,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 0.41,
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
        "转债标的",
        "央国企改革",
        "AH股",
        "深圳特区",
        "机构重仓",
        "中字头",
        "核污染防治",
        "绿色电力"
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
      "close": 21.74,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 2.89,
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
        "天然气",
        "氢能源",
        "油气资源",
        "新能源",
        "雄安新区",
        "沪股通",
        "中盘价值",
        "碳交易"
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
      "close": 5.31,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": -0.19,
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
        "沪股通",
        "央国企改革",
        "机构重仓",
        "MSCI中国",
        "铁路基建",
        "上证180",
        "行业龙头",
        "融资融券"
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
      "close": 152.5,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 1.03,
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
        "融资融券",
        "智能家居",
        "中盘成长",
        "中盘股",
        "中证500",
        "机构重仓",
        "破增发价股",
        "半导体概念"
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
      "close": 10.82,
      "close_date": "2026-12-13",
      "close_verified": true,
      "pct_chg": 1.12,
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
        "工业母机",
        "军工",
        "新型工业化",
        "专精特新"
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
        "沪股通",
        "电网概念",
        "智能电网",
        "数据中心",
        "雅下水电概念",
        "2026中报预减",
        "铁路基建",
        "充电桩"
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
        "破增发价股",
        "包装材料",
        "创投",
        "西部大开发",
        "职业教育",
        "融资融券",
        "在线教育"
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
        "央国企改革",
        "破增发价股",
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
    "update_time": "2026-12-13 09:16:01",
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
    "ima_data_date": "2026-12-11",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-13 09:16:01"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-11 09:15:27",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-11",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-13"
  }
};