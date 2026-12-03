window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-03 19:44:44",
  "crisis_score": 33.6,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 25,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-03 18:36:09",
    "degraded": false,
    "effective": {
      "jinzuan": -0.834,
      "chan": 0.201,
      "trend": 0.101,
      "jigou": 0.599
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 589,
      "chan": 845,
      "trend": 279,
      "jigou": 571
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-03 18:36:09",
      "hit": 4,
      "n_snapshots": 122,
      "date_range": [
        "2026-06-06",
        "2026-12-02"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-02） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-03",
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
    "data_date": "2026-12-03",
    "pool_total": 8,
    "new_selected": 8,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-03",
    "source": "STOCK_QUOTE",
    "covered": 28,
    "total": 28,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "元件",
    "电子化学品",
    "半导体",
    "通信设备",
    "其他电子",
    "金属新材料",
    "IT服务",
    "软件开发",
    "自动化设备",
    "军工电子",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688411",
      "name": "海博思创",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 154.5,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -2.21,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 139.05,
      "target_price": 192.4,
      "risk_reward": 2.45,
      "support": 126.3,
      "resistance": 187.78,
      "atr": 12.58,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.7
      },
      "resonance": 1,
      "strength": 3.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.7,
      "mix_pct": 100.0,
      "buy_score": 3.7,
      "enter_date": "2026-12-03",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "电气机械和器材制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 154.5,
        "latest_price": 154.5,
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
      "code": "688036",
      "name": "传音控股",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.82,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.38,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 52.94,
      "target_price": 67.29,
      "risk_reward": 1.44,
      "support": 55.3,
      "resistance": 67.29,
      "atr": 3.44,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.3
      },
      "resonance": 1,
      "strength": 3.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.3,
      "mix_pct": 81.0,
      "buy_score": 3.3,
      "enter_date": "2026-12-03",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AIPC",
        "MLOps概念",
        "养老金",
        "HS300",
        "融资融券",
        "一带一路",
        "大盘股",
        "股权激励"
      ],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 58.82,
        "latest_price": 58.82,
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
      "code": "000776",
      "name": "广发证券",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.05,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.88,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 17.14,
      "target_price": 22.39,
      "risk_reward": 1.75,
      "support": 17.89,
      "resistance": 19.96,
      "atr": 0.5,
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
      "mix_pct": 66.7,
      "buy_score": 3.0,
      "enter_date": "2026-12-03",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "资本市场服务",
      "concepts": [
        "深证100R",
        "标准普尔",
        "互联网金融",
        "HS300",
        "周期股",
        "融资融券",
        "深成500",
        "证金持股"
      ],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 19.05,
        "latest_price": 19.05,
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
      "code": "003007",
      "name": "直真科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 40.7,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 10.0,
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
        "强势跟踪": 90.0
      },
      "resonance": 1,
      "strength": 90.0,
      "final_score": 3.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-03",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 90；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "QFII重仓",
        "智慧政务",
        "5G概念",
        "破增发价股",
        "物联网",
        "数字孪生",
        "车联网(车路云)",
        "通信技术"
      ],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 40.7,
        "latest_price": 40.7,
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
      "code": "688411",
      "name": "海博思创",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 154.5,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -2.21,
      "stop_loss": 139.05,
      "target_price": 192.4,
      "risk_reward": 2.45,
      "support": 126.3,
      "resistance": 187.78,
      "atr": 12.58,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.7
      },
      "resonance": 1,
      "strength": 3.7,
      "final_score": 3.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-03",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "电气机械和器材制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 154.5,
        "latest_price": 154.5,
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
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.82,
      "close_date": "2026-12-03",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.38,
      "stop_loss": 52.94,
      "target_price": 67.29,
      "risk_reward": 1.44,
      "support": 55.3,
      "resistance": 67.29,
      "atr": 3.44,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.3
      },
      "resonance": 1,
      "strength": 3.3,
      "final_score": 3.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-03",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AIPC",
        "MLOps概念",
        "养老金",
        "HS300",
        "融资融券",
        "一带一路",
        "大盘股",
        "股权激励"
      ],
      "tracking": {
        "entry_date": "2026-12-03",
        "entry_price": 58.82,
        "latest_price": 58.82,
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
      "code": "003007",
      "name": "直真科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 40.7,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 3.7,
      "mix_pct": 100.0,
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
        "QFII重仓",
        "智慧政务",
        "5G概念",
        "破增发价股",
        "物联网",
        "数字孪生",
        "车联网(车路云)",
        "通信技术"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688411",
      "name": "海博思创",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 154.5,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -2.21,
      "final_score": 3.7,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [],
      "enter_date": "2026-12-03",
      "stop_loss": 139.05,
      "target_price": 192.4,
      "risk_reward": 2.45,
      "support": 126.3,
      "resistance": 187.78,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.82,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 0.38,
      "final_score": 3.3,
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
        "AIPC",
        "MLOps概念",
        "养老金",
        "HS300",
        "融资融券",
        "一带一路",
        "大盘股",
        "股权激励"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 52.94,
      "target_price": 67.29,
      "risk_reward": 1.44,
      "support": 55.3,
      "resistance": 67.29,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.05,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.88,
      "final_score": 3.0,
      "mix_pct": 66.7,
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
        "标准普尔",
        "互联网金融",
        "HS300",
        "周期股",
        "融资融券",
        "深成500",
        "证金持股"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 17.14,
      "target_price": 22.39,
      "risk_reward": 1.75,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.97,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 0.86,
      "final_score": 2.9,
      "mix_pct": 61.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "标准普尔",
        "2026一季报预增",
        "反内卷概念",
        "固态电池",
        "MSCI中国",
        "新材料",
        "深股通",
        "锂电池概念"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 30.57,
      "target_price": 47.98,
      "risk_reward": 4.12,
      "support": 30.2,
      "resistance": 38.38,
      "factor_actions": []
    },
    {
      "code": "688213",
      "name": "思特威",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 84.79,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.48,
      "final_score": 2.8,
      "mix_pct": 57.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "AI芯片",
        "安防概念",
        "MSCI中国",
        "机器视觉",
        "无人驾驶",
        "沪股通",
        "AI眼镜",
        "消费电子概念"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 76.31,
      "target_price": 114.42,
      "risk_reward": 3.49,
      "support": 76.78,
      "resistance": 112.83,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.75,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.3,
      "final_score": 2.5,
      "mix_pct": 42.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "特高压",
        "融资融券",
        "深成500",
        "光伏概念",
        "电网概念",
        "新能源",
        "小盘股",
        "深股通"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 17.78,
      "target_price": 20.93,
      "risk_reward": 0.6,
      "support": 17.45,
      "resistance": 20.93,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.17,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.77,
      "final_score": 2.4,
      "mix_pct": 38.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "标准普尔",
        "汽车整车",
        "融资融券",
        "新能源车",
        "深成500",
        "小盘价值",
        "富时罗素",
        "价值股"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 16.35,
      "target_price": 22.07,
      "risk_reward": 2.15,
      "support": 17.48,
      "resistance": 20.2,
      "factor_actions": []
    },
    {
      "code": "000062",
      "name": "深圳华强",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 26.09,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 9.99,
      "final_score": 2.3,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "批发业",
      "concepts": [
        "标准普尔",
        "2026一季报预增",
        "MLCC",
        "创投",
        "深股通",
        "第三代半导体",
        "新能源车",
        "深成500"
      ],
      "enter_date": "2026-12-03",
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
      "close": 745.0,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -2.15,
      "final_score": 2.3,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-03",
      "stop_loss": 670.5,
      "target_price": 877.0,
      "risk_reward": 1.77,
      "support": 577.0,
      "resistance": 877.0,
      "factor_actions": []
    },
    {
      "code": "000631",
      "name": "顺发恒能",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 2.6,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 0.0,
      "final_score": 2.3,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "标准普尔",
        "破增发价股",
        "融资融券",
        "2026中报预减",
        "绿色电力",
        "证金持股",
        "深股通",
        "风能"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 2.34,
      "target_price": 3.29,
      "risk_reward": 2.65,
      "support": 2.47,
      "resistance": 3.29,
      "factor_actions": []
    },
    {
      "code": "002729",
      "name": "好利科技",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.65,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.47,
      "final_score": 2.2,
      "mix_pct": 28.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "QFII重仓",
        "充电桩",
        "融资融券",
        "新能源车",
        "光伏概念",
        "机构重仓",
        "数据中心",
        "风能"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 11.38,
      "target_price": 14.58,
      "risk_reward": 1.53,
      "support": 10.45,
      "resistance": 14.13,
      "factor_actions": []
    },
    {
      "code": "600173",
      "name": "卧龙新能",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.61,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.43,
      "final_score": 2.1,
      "mix_pct": 23.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "长江三角",
        "光伏概念",
        "新能源",
        "氢能源",
        "沪股通",
        "风能",
        "稀土永磁",
        "网络游戏"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 4.15,
      "target_price": 6.36,
      "risk_reward": 3.8,
      "support": 4.06,
      "resistance": 5.39,
      "factor_actions": []
    },
    {
      "code": "300972",
      "name": "万辰集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 146.54,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 1.15,
      "final_score": 2.1,
      "mix_pct": 23.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "消费风格",
        "融资融券",
        "深成500",
        "中盘成长",
        "新零售",
        "百元股",
        "中盘股",
        "中证500"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 131.89,
      "target_price": 188.36,
      "risk_reward": 2.85,
      "support": 127.9,
      "resistance": 151.94,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 24.47,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 0.87,
      "final_score": 2.0,
      "mix_pct": 19.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "标准普尔",
        "IGBT概念",
        "虚拟电厂",
        "MSCI中国",
        "中特估",
        "沪股通",
        "量子科技",
        "PPP模式"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 22.02,
      "target_price": 25.09,
      "risk_reward": 0.25,
      "support": 22.82,
      "resistance": 25.09,
      "factor_actions": []
    },
    {
      "code": "002050",
      "name": "三花智控",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.09,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -2.35,
      "final_score": 1.9,
      "mix_pct": 14.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "标准普尔",
        "华为汽车",
        "MSCI中国",
        "智能家居",
        "液冷概念",
        "深股通",
        "冷链物流",
        "特斯拉概念"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 30.68,
      "target_price": 37.13,
      "risk_reward": 0.89,
      "support": 30.6,
      "resistance": 36.7,
      "factor_actions": []
    },
    {
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.76,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 1.5,
      "final_score": 1.8,
      "mix_pct": 9.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "2026一季报预增",
        "一带一路",
        "换电概念",
        "沪股通",
        "专精特新",
        "机器人概念"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 6.08,
      "target_price": 7.8,
      "risk_reward": 1.54,
      "support": 6.1,
      "resistance": 7.66,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 48.12,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.41,
      "final_score": 1.8,
      "mix_pct": 9.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "深证100R",
        "标准普尔",
        "消费风格",
        "HS300",
        "融资融券",
        "深成500",
        "大盘股",
        "水产概念"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 43.31,
      "target_price": 50.29,
      "risk_reward": 0.45,
      "support": 46.8,
      "resistance": 50.29,
      "factor_actions": []
    },
    {
      "code": "603829",
      "name": "洛凯股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.0,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 3.45,
      "final_score": 1.7,
      "mix_pct": 4.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "机构重仓",
        "智能电网",
        "专精特新",
        "电网概念",
        "2026中报预减"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 10.8,
      "target_price": 16.23,
      "risk_reward": 3.53,
      "support": 10.11,
      "resistance": 13.55,
      "factor_actions": []
    },
    {
      "code": "300447",
      "name": "全信股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 12.23,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 1.49,
      "final_score": 1.7,
      "mix_pct": 4.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "国产芯片",
        "航母概念",
        "军工",
        "北斗导航",
        "大飞机",
        "破增发价股",
        "商业航天",
        "一带一路"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 11.01,
      "target_price": 14.59,
      "risk_reward": 1.93,
      "support": 10.32,
      "resistance": 13.85,
      "factor_actions": []
    },
    {
      "code": "301311",
      "name": "昆船智能",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 18.48,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 1.6,
      "mix_pct": 0.0,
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
        "西部大开发",
        "军工",
        "融资融券",
        "破发股",
        "人工智能",
        "华为概念",
        "深股通",
        "专精特新"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002549",
      "name": "凯美特气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 12.6,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 10.04,
      "final_score": 1.6,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "生态保护和环境治理业",
      "concepts": [
        "工业气体",
        "节能环保",
        "尾气治理",
        "碳交易",
        "融资融券",
        "小盘成长",
        "氦气概念",
        "小盘股"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002971",
      "name": "和远气体",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 37.27,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": 10.01,
      "final_score": 1.6,
      "mix_pct": 0.0,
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
        "工业气体",
        "燃料电池概念",
        "节能环保",
        "尾气治理",
        "油气资源",
        "新能源车",
        "机构重仓",
        "湖北自贸"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600999",
      "name": "招商证券",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 15.57,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.83,
      "final_score": 1.6,
      "mix_pct": 0.0,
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
        "MSCI中国",
        "沪股通",
        "HS300",
        "科创板做市商",
        "融资融券",
        "大盘股",
        "机构重仓"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 14.01,
      "target_price": 18.66,
      "risk_reward": 1.99,
      "support": 15.02,
      "resistance": 16.36,
      "factor_actions": []
    },
    {
      "code": "600026",
      "name": "中远海能",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 17.3,
      "close_date": "2026-12-03",
      "close_verified": true,
      "pct_chg": -0.69,
      "final_score": 1.6,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "水上运输业",
      "concepts": [
        "标准普尔",
        "海洋经济",
        "HS300",
        "融资融券",
        "一带一路",
        "证金持股",
        "富时罗素",
        "MSCI中国"
      ],
      "enter_date": "2026-12-03",
      "stop_loss": 15.57,
      "target_price": 23.34,
      "risk_reward": 3.49,
      "support": 16.0,
      "resistance": 17.98,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-03 19:44:44",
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
    "ima_data_date": "2026-12-03",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-03 19:44:44"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-03 18:43:26",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-03",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-03"
  }
};