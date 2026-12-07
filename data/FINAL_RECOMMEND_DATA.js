window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-07 22:55:37",
  "crisis_score": 34.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 26,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-07 21:33:02",
    "degraded": false,
    "effective": {
      "jinzuan": -1.309,
      "chan": 0.132,
      "trend": -0.395,
      "jigou": 0.679
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 591,
      "chan": 878,
      "trend": 282,
      "jigou": 605
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": true,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-07 21:33:02",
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
    "date": "2026-12-07",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": true,
    "close": 3600.62,
    "ma20": 3602.34,
    "note": "上证收盘<MA20且MA20向下 → 防守模式：推票减半（2026-11-21 主人令·该状态历史回测推票 T+20 -23%~-27.7%）"
  },
  "ima_intake": {
    "data_date": "2026-12-07",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-07",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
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
      "code": "002311",
      "name": "海大集团",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 51.09,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 3.84,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 45.98,
      "target_price": 51.29,
      "risk_reward": 0.04,
      "support": 46.8,
      "resistance": 51.29,
      "atr": 1.34,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.0
      },
      "resonance": 1,
      "strength": 8.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 8.0,
      "mix_pct": 100.0,
      "buy_score": 8.0,
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "深成500",
        "标准普尔",
        "MSCI中国",
        "HS300",
        "深证100R",
        "大盘股",
        "融资融券",
        "消费风格"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 51.09,
        "latest_price": 51.09,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（指数趋势防守：该状态历史回测推票大幅负期望）",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "601088",
      "name": "中国神华",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.9,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.48,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 44.91,
      "target_price": 53.0,
      "risk_reward": 0.62,
      "support": 48.38,
      "resistance": 53.0,
      "atr": 1.32,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.5
      },
      "resonance": 1,
      "strength": 7.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.5,
      "mix_pct": 78.3,
      "buy_score": 7.5,
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "大盘股",
        "融资融券",
        "AH股",
        "央视50",
        "反内卷概念",
        "上证50",
        "周期股",
        "铁路基建"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 49.9,
        "latest_price": 49.9,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（指数趋势防守：该状态历史回测推票大幅负期望）",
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
      "close": 5.52,
      "close_date": "2026-12-07",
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
      "final_score": 8.0,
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
        "百度概念",
        "融资融券",
        "小米概念",
        "AB股",
        "电商概念",
        "净水概念",
        "华为概念",
        "冷链物流"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 5.52,
        "latest_price": 5.52,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（指数趋势防守：该状态历史回测推票大幅负期望）",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 51.09,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 3.84,
      "stop_loss": 45.98,
      "target_price": 51.29,
      "risk_reward": 0.04,
      "support": 46.8,
      "resistance": 51.29,
      "atr": 1.34,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.0
      },
      "resonance": 1,
      "strength": 8.0,
      "final_score": 8.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "深成500",
        "标准普尔",
        "MSCI中国",
        "HS300",
        "深证100R",
        "大盘股",
        "融资融券",
        "消费风格"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 51.09,
        "latest_price": 51.09,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（指数趋势防守：该状态历史回测推票大幅负期望）",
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
      "close": 5.52,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 9.96,
      "final_score": 8.0,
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
        "百度概念",
        "融资融券",
        "小米概念",
        "AB股",
        "电商概念",
        "净水概念",
        "华为概念",
        "冷链物流"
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
      "close": 51.09,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 3.84,
      "final_score": 8.0,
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
        "深成500",
        "标准普尔",
        "MSCI中国",
        "HS300",
        "深证100R",
        "大盘股",
        "融资融券",
        "消费风格"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 45.98,
      "target_price": 51.29,
      "risk_reward": 0.04,
      "support": 46.8,
      "resistance": 51.29,
      "factor_actions": []
    },
    {
      "code": "001255",
      "name": "博菲电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 28.06,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 7.54,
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
        "有机硅概念",
        "IGBT概念",
        "军工",
        "铁路基建",
        "机构重仓",
        "长江三角",
        "专精特新",
        "节能环保"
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
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 49.9,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.48,
      "final_score": 7.5,
      "mix_pct": 78.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "大盘股",
        "融资融券",
        "AH股",
        "央视50",
        "反内卷概念",
        "上证50",
        "周期股",
        "铁路基建"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 44.91,
      "target_price": 53.0,
      "risk_reward": 0.62,
      "support": 48.38,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "601939",
      "name": "建设银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.25,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -1.92,
      "final_score": 7.4,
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
        "大盘股",
        "金融地产风格",
        "融资融券",
        "AH股",
        "央视50",
        "红利破净股",
        "跨境支付",
        "机构重仓"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 11.03,
      "target_price": 12.78,
      "risk_reward": 0.43,
      "support": 11.8,
      "resistance": 12.78,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.52,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.77,
      "final_score": 7.4,
      "mix_pct": 73.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "深成500",
        "特高压",
        "光伏概念",
        "融资融券",
        "深股通",
        "小盘股",
        "电网概念",
        "小盘价值"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 17.57,
      "target_price": 20.93,
      "risk_reward": 0.72,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 150.0,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -1.32,
      "final_score": 7.3,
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
        "国产芯片",
        "中盘股",
        "融资融券",
        "小米概念",
        "半导体概念",
        "百元股",
        "机构重仓",
        "WiFi"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 135.0,
      "target_price": 183.85,
      "risk_reward": 2.26,
      "support": 130.0,
      "resistance": 183.85,
      "factor_actions": []
    },
    {
      "code": "300413",
      "name": "芒果超媒",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 23.9,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -7.36,
      "final_score": 7.3,
      "mix_pct": 69.6,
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
        "中盘股",
        "虚拟数字人",
        "AIGC概念",
        "文娱消费",
        "融资融券",
        "创业板综",
        "深成500"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 21.51,
      "target_price": 38.88,
      "risk_reward": 6.27,
      "support": 23.75,
      "resistance": 38.88,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.44,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.62,
      "final_score": 7.2,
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
        "大盘股",
        "金融地产风格",
        "融资融券",
        "AH股",
        "央视50",
        "上证50",
        "跨境支付",
        "茅指数"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 38.2,
      "target_price": 44.16,
      "risk_reward": 0.41,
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
      "close": 7.24,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -0.82,
      "final_score": 7.1,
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
        "大盘股",
        "金融地产风格",
        "融资融券",
        "AH股",
        "央视50",
        "红利破净股",
        "上证50",
        "跨境支付"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 6.52,
      "target_price": 7.57,
      "risk_reward": 0.46,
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
      "close": 55.43,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -0.34,
      "final_score": 7.1,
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
        "AIPC",
        "沪股通",
        "AI手机",
        "MSCI中国",
        "股权激励",
        "养老金",
        "HS300",
        "MLOps概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 49.89,
      "target_price": 67.29,
      "risk_reward": 2.14,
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
      "close": 7.34,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.96,
      "final_score": 6.8,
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
        "中盘股",
        "融资融券",
        "跨境电商",
        "AH股",
        "中盘价值",
        "价值股",
        "冷链物流",
        "机构重仓"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 6.61,
      "target_price": 7.49,
      "risk_reward": 0.2,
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
      "close": 21.8,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 1.96,
      "final_score": 6.6,
      "mix_pct": 39.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "沪股通",
        "油气资源",
        "天然气",
        "MSCI中国",
        "碳交易",
        "中盘股",
        "HS300",
        "富时罗素"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 19.62,
      "target_price": 23.27,
      "risk_reward": 0.67,
      "support": 20.16,
      "resistance": 23.27,
      "factor_actions": []
    },
    {
      "code": "300224",
      "name": "正海磁材",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 11.55,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -3.35,
      "final_score": 6.4,
      "mix_pct": 30.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "人形机器人",
        "新能源车",
        "磁悬浮概念",
        "融资融券",
        "新材料",
        "小盘股",
        "创业板综",
        "稀土永磁"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 10.4,
      "target_price": 14.24,
      "risk_reward": 2.33,
      "support": 10.5,
      "resistance": 14.24,
      "factor_actions": []
    },
    {
      "code": "002173",
      "name": "创新医疗",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 17.25,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 10.01,
      "final_score": 6.31,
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
        "人脑工程",
        "婴童概念",
        "华为昇腾",
        "昨日高振幅",
        "AI制药（医疗）",
        "融资融券",
        "医疗器械概念",
        "长江三角"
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
      "close": 12.98,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 6.31,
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
        "量子科技",
        "虚拟数字人",
        "AIGC概念",
        "融资融券",
        "财税数字化",
        "跨境支付",
        "深成500"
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
      "code": "600019",
      "name": "宝钢股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.14,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.82,
      "final_score": 6.3,
      "mix_pct": 26.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "大盘股",
        "低碳冶金",
        "融资融券",
        "反内卷概念",
        "特斯拉概念",
        "红利破净股",
        "周期股",
        "价值股"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 5.53,
      "target_price": 6.35,
      "risk_reward": 0.34,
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
      "close": 4.87,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 3.4,
      "final_score": 6.1,
      "mix_pct": 17.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "绿色电力",
        "深成500",
        "中特估",
        "HS300",
        "深证100R",
        "中字头",
        "大盘股",
        "融资融券"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 4.38,
      "target_price": 4.9,
      "risk_reward": 0.06,
      "support": 4.54,
      "resistance": 4.9,
      "factor_actions": []
    },
    {
      "code": "300133",
      "name": "华策影视",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 7.42,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -4.87,
      "final_score": 5.9,
      "mix_pct": 8.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "ChatGPT概念",
        "AI语料",
        "百度概念",
        "AIGC概念",
        "文娱消费",
        "融资融券",
        "创业板综",
        "网络游戏"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 6.68,
      "target_price": 12.2,
      "risk_reward": 6.44,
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
      "close": 10.42,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.1,
      "final_score": 5.9,
      "mix_pct": 8.7,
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
        "金融地产风格",
        "融资融券",
        "蚂蚁概念",
        "跨境支付",
        "机构重仓",
        "长江三角",
        "破净股"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 9.38,
      "target_price": 10.89,
      "risk_reward": 0.45,
      "support": 10.0,
      "resistance": 10.89,
      "factor_actions": []
    },
    {
      "code": "600150",
      "name": "中国船舶",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 35.65,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.56,
      "final_score": 5.9,
      "mix_pct": 8.7,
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
        "大盘股",
        "融资融券",
        "先进制造风格",
        "海洋经济",
        "上证50",
        "大盘成长",
        "军工"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 32.09,
      "target_price": 40.97,
      "risk_reward": 1.49,
      "support": 33.38,
      "resistance": 35.87,
      "factor_actions": []
    },
    {
      "code": "601328",
      "name": "交通银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.98,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 0.22,
      "final_score": 5.8,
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
        "大盘股",
        "金融地产风格",
        "融资融券",
        "AH股",
        "红利破净股",
        "上证50",
        "跨境支付",
        "机构重仓"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 8.08,
      "target_price": 9.34,
      "risk_reward": 0.4,
      "support": 8.33,
      "resistance": 9.34,
      "factor_actions": []
    },
    {
      "code": "300050",
      "name": "世纪鼎利",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 5.83,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 19.96,
      "final_score": 5.7,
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
        "低空经济",
        "苹果概念",
        "华为概念",
        "5G概念",
        "工业互联",
        "大数据",
        "破发股",
        "机构重仓"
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
      "code": "000536",
      "name": "华映科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 4.37,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 10.08,
      "final_score": 5.7,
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
        "显示技术",
        "标准普尔",
        "华为概念",
        "3D玻璃",
        "OLED",
        "融资融券",
        "深股通",
        "小盘股"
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
      "close": 109.53,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -4.81,
      "final_score": 5.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-07",
      "stop_loss": 98.58,
      "target_price": 141.6,
      "risk_reward": 2.93,
      "support": 97.51,
      "resistance": 141.6,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.34,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 2.1,
      "final_score": 5.7,
      "mix_pct": 0.0,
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
        "MSCI中国",
        "中特估",
        "HS300",
        "大盘股",
        "铁路基建",
        "融资融券",
        "机构重仓"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 4.81,
      "target_price": 5.37,
      "risk_reward": 0.06,
      "support": 5.07,
      "resistance": 5.37,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-07 22:55:37",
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
    "ima_data_date": "2026-12-07",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-07 22:55:37"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-07 21:42:27",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-07",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-07"
  }
};