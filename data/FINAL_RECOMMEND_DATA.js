window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-11 09:51:22",
  "crisis_score": 35.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 23,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-11 08:57:05",
    "degraded": false,
    "effective": {
      "jinzuan": -1.341,
      "chan": 0.08,
      "trend": -0.191,
      "jigou": 0.666
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 924,
      "trend": 301,
      "jigou": 667
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-11 08:57:05",
      "hit": 4,
      "n_snapshots": 128,
      "date_range": [
        "2026-06-06",
        "2026-12-10"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-10） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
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
    "date": "2026-12-11",
    "source": "CANDIDATE_QUOTES",
    "covered": 21,
    "total": 25,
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
      "close": 70.56,
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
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
        "因子榜": 4.3
      },
      "resonance": 1,
      "strength": 4.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.3,
      "mix_pct": 100.0,
      "buy_score": 4.3,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "沪股通",
        "专精特新",
        "机构重仓",
        "工业母机",
        "机器人概念",
        "2026一季报预增",
        "融资融券",
        "2026中报预增"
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
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 4.86,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 15.74,
      "target_price": 20.11,
      "risk_reward": 1.5,
      "support": null,
      "resistance": null,
      "atr": null,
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
      "mix_pct": 65.2,
      "buy_score": 3.5,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "光刻机(胶)",
        "中芯概念",
        "小盘成长",
        "小盘股",
        "半导体概念",
        "氟化工概念",
        "高带宽内存",
        "沪股通"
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
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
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
        "因子榜": 3.4
      },
      "resonance": 1,
      "strength": 3.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.4,
      "mix_pct": 60.9,
      "buy_score": 3.4,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "MSCI中国",
        "中证500",
        "新能源",
        "沪股通",
        "标准普尔",
        "数据中心",
        "新材料",
        "QFII重仓"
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
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -4.79,
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "atr": null,
      "sources": [
        "动量共识",
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 96.0,
        "动量共识": 1.0
      },
      "resonance": 2,
      "strength": 97.0,
      "final_score": 4.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振",
        "动量共识"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 96；高手强势股跟踪池共振（IMA 状态有效）；动量共识筛选共振（无未来函数版）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "工业互联",
        "小米概念",
        "物联网",
        "电商概念",
        "深股通",
        "华为海思",
        "医疗器械概念",
        "垃圾分类"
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
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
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
        "因子榜": 4.3
      },
      "resonance": 1,
      "strength": 4.3,
      "final_score": 4.3,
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
        "沪股通",
        "专精特新",
        "机构重仓",
        "工业母机",
        "机器人概念",
        "2026一季报预增",
        "融资融券",
        "2026中报预增"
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
      "close_date": "2026-12-11",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 4.86,
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "atr": null,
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
        "光刻机(胶)",
        "中芯概念",
        "小盘成长",
        "小盘股",
        "半导体概念",
        "氟化工概念",
        "高带宽内存",
        "沪股通"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -4.79,
      "final_score": 4.3,
      "mix_pct": 100.0,
      "resonance": 2,
      "sources": [
        "动量共识",
        "强势跟踪"
      ],
      "signals": [
        "动量共识",
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "工业互联",
        "小米概念",
        "物联网",
        "电商概念",
        "深股通",
        "华为海思",
        "医疗器械概念",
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
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 70.56,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -1.01,
      "final_score": 4.3,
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
        "专精特新",
        "机构重仓",
        "工业母机",
        "机器人概念",
        "2026一季报预增",
        "融资融券",
        "2026中报预增"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 4.86,
      "final_score": 3.5,
      "mix_pct": 65.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "光刻机(胶)",
        "中芯概念",
        "小盘成长",
        "小盘股",
        "半导体概念",
        "氟化工概念",
        "高带宽内存",
        "沪股通"
      ],
      "enter_date": "2026-12-10",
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
      "close": 33.79,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -0.65,
      "final_score": 3.4,
      "mix_pct": 60.9,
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
        "中证500",
        "新能源",
        "沪股通",
        "标准普尔",
        "数据中心",
        "新材料",
        "QFII重仓"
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
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 68.6,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 0.22,
      "final_score": 3.2,
      "mix_pct": 52.2,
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
        "创业成份",
        "电池技术",
        "小米概念",
        "深股通",
        "2026中报预增",
        "大盘股",
        "新材料"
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
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.38,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 1.25,
      "final_score": 3.1,
      "mix_pct": 47.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "深证100R",
        "MSCI中国",
        "证金持股",
        "富时罗素",
        "券商概念",
        "周期股",
        "机构重仓",
        "金融地产风格"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -2.46,
      "final_score": 3.0,
      "mix_pct": 43.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "股权激励",
        "MLOps概念",
        "MSCI中国",
        "大盘股",
        "一带一路",
        "AI智能体",
        "深圳特区",
        "DeepSeek概念"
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
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 553.49,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 4.24,
      "final_score": 2.9,
      "mix_pct": 39.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "中芯概念",
        "MSCI中国",
        "电池技术",
        "存储芯片",
        "锂电池概念",
        "半导体概念",
        "宁组合",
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
      "code": "688698",
      "name": "伟创电气",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 42.98,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -2.14,
      "final_score": 2.83,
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
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 110.01,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 3.32,
      "final_score": 2.8,
      "mix_pct": 34.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "2025三季报扭亏",
        "破增发价股",
        "中证500",
        "3D摄像头",
        "生物识别",
        "沪股通",
        "机器人概念",
        "传感器"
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
      "code": "300007",
      "name": "汉威科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 38.94,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 0.88,
      "final_score": 2.7,
      "mix_pct": 30.4,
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
        "工业互联",
        "小米概念",
        "物联网",
        "氢能源",
        "电子身份证",
        "机器人概念",
        "传感器"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 1.04,
      "final_score": 2.7,
      "mix_pct": 30.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "AI应用",
        "大数据",
        "MSCI中国",
        "创业成份",
        "ChatGPT概念",
        "深股通",
        "区块链",
        "2026中报预增"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -0.27,
      "final_score": 2.7,
      "mix_pct": 30.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "智慧城市",
        "创业板综",
        "转债标的",
        "超清视频",
        "股权激励",
        "国产芯片",
        "专精特新",
        "半导体概念"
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
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.41,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 0.9,
      "final_score": 2.7,
      "mix_pct": 30.4,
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
        "电池技术",
        "动力电池回收",
        "锂电池概念",
        "深股通",
        "大盘价值",
        "标准普尔",
        "2026中报预增"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.83,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 0.35,
      "final_score": 2.6,
      "mix_pct": 26.1,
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
        "小盘股",
        "新能源",
        "电网概念",
        "光伏概念",
        "工业母机",
        "深股通",
        "深成500"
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
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -0.21,
      "final_score": 2.4,
      "mix_pct": 17.4,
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
        "沪股通",
        "大盘价值",
        "跨境支付",
        "标准普尔",
        "大盘股",
        "价值股",
        "权重股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.91,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 2.66,
      "final_score": 2.3,
      "mix_pct": 13.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "汽车整车",
        "小盘价值",
        "价值股",
        "小盘股",
        "中证500",
        "富时罗素",
        "无人驾驶",
        "央国企改革"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 726.88,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": 1.47,
      "final_score": 2.2,
      "mix_pct": 8.7,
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
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.42,
      "close_date": "2026-12-11",
      "close_verified": true,
      "pct_chg": -0.94,
      "final_score": 2.2,
      "mix_pct": 8.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "稀缺资源",
        "MSCI中国",
        "沪股通",
        "大盘价值",
        "标准普尔",
        "大盘股",
        "权重股",
        "上证50"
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
      "code": "000631",
      "name": "顺发恒能",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.1,
      "mix_pct": 4.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "绿色电力",
        "低价股",
        "2026中报预减",
        "证金持股",
        "破增发价股",
        "风能",
        "深股通",
        "融资融券"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 2.29,
      "target_price": 3.29,
      "risk_reward": 2.9,
      "support": 2.47,
      "resistance": 3.03,
      "factor_actions": []
    },
    {
      "code": "600255",
      "name": "鑫科材料",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.0,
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
        "新材料",
        "铜缆高速连接",
        "低价股",
        "央国企改革",
        "沪股通",
        "2026一季报预增",
        "融资融券",
        "2026中报预增"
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
      "code": "600173",
      "name": "卧龙新能",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.0,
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
        "稀土永磁",
        "2026中报预减",
        "新能源",
        "风能",
        "储能概念",
        "氢能源",
        "长江三角",
        "沪股通"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 4.65,
      "target_price": 6.26,
      "risk_reward": 2.11,
      "support": 4.06,
      "resistance": 5.6,
      "factor_actions": []
    },
    {
      "code": "002729",
      "name": "好利科技",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.0,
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
        "2026中报预减",
        "QFII重仓",
        "充电桩",
        "储能概念",
        "风能",
        "机构重仓",
        "新能源车",
        "光伏概念"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 11.32,
      "target_price": 14.22,
      "risk_reward": 1.3,
      "support": 10.45,
      "resistance": 13.96,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-11 09:51:22",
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
    "assessed_at": "2026-12-11 09:51:22"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-10 09:04:12",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-09",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-11"
  }
};