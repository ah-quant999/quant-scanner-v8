window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-18 21:11:22",
  "crisis_score": 30.9,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 25,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-18 19:53:34",
    "degraded": false,
    "effective": {
      "jinzuan": -1.56,
      "chan": -0.085,
      "trend": -0.393,
      "jigou": 0.519
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 947,
      "trend": 302,
      "jigou": 695
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-18 19:53:34",
      "hit": 4,
      "n_snapshots": 133,
      "date_range": [
        "2026-06-06",
        "2026-12-17"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-17） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-18",
    "regime": "stabilize",
    "open": false,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3619.74,
    "ma20": 3610.03,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-17",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-18",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "电机",
    "汽车零部件",
    "消费电子",
    "小家电",
    "汽车服务及其他",
    "煤炭开采加工",
    "汽车整车",
    "自动化设备",
    "燃气",
    "金属新材料",
    "贵金属",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "300832",
      "name": "新产业",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 60.81,
      "close_date": "2026-12-18",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.11,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 54.73,
      "target_price": 63.2,
      "risk_reward": 0.39,
      "support": 54.35,
      "resistance": 63.2,
      "atr": 2.2,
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
      "mix_pct": 100.0,
      "buy_score": 7.5,
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "医药制造业",
      "concepts": [
        "精准诊断",
        "创业板综",
        "病原体防治",
        "HS300",
        "深圳特区",
        "体外诊断概念",
        "MSCI中国",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-18",
        "entry_price": 60.81,
        "latest_price": 60.81,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    },
    {
      "rank": 2,
      "code": "600887",
      "name": "伊利股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.9,
      "close_date": "2026-12-18",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.56,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.51,
      "target_price": 35.01,
      "risk_reward": 0.33,
      "support": 31.55,
      "resistance": 35.01,
      "atr": 0.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.7
      },
      "resonance": 1,
      "strength": 6.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.7,
      "mix_pct": 69.2,
      "buy_score": 6.7,
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "食品制造业",
      "concepts": [
        "茅指数",
        "味蕾经济",
        "大盘价值",
        "MSCI中国",
        "标准普尔",
        "新零售",
        "机构重仓",
        "证金持股"
      ],
      "tracking": {
        "entry_date": "2026-12-18",
        "entry_price": 33.9,
        "latest_price": 33.9,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "300638",
      "name": "广和通",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 19.57,
      "close_date": "2026-12-18",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -7.91,
      "stop_loss": 17.61,
      "target_price": 22.15,
      "risk_reward": 1.32,
      "support": 15.6,
      "resistance": 22.15,
      "atr": 1.23,
      "sources": [
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 90.0
      },
      "resonance": 1,
      "strength": 90.0,
      "final_score": 7.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-17",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 90；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "专精特新",
        "深成500",
        "移动支付",
        "机器人概念",
        "智能电网",
        "车联网(车路云)",
        "深股通",
        "小盘成长"
      ],
      "tracking": {
        "entry_date": "2026-12-17",
        "entry_price": 19.57,
        "latest_price": 19.57,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    },
    {
      "rank": 2,
      "code": "300832",
      "name": "新产业",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 60.81,
      "close_date": "2026-12-18",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.11,
      "stop_loss": 54.73,
      "target_price": 63.2,
      "risk_reward": 0.39,
      "support": 54.35,
      "resistance": 63.2,
      "atr": 2.2,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.5
      },
      "resonance": 1,
      "strength": 7.5,
      "final_score": 7.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "医药制造业",
      "concepts": [
        "精准诊断",
        "创业板综",
        "病原体防治",
        "HS300",
        "深圳特区",
        "体外诊断概念",
        "MSCI中国",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-18",
        "entry_price": 60.81,
        "latest_price": 60.81,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "stabilize"
    }
  ],
  "all_candidates": [
    {
      "code": "300638",
      "name": "广和通",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 19.57,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -7.91,
      "final_score": 7.5,
      "mix_pct": 100.0,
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
        "专精特新",
        "深成500",
        "移动支付",
        "机器人概念",
        "智能电网",
        "车联网(车路云)",
        "深股通",
        "小盘成长"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": 17.61,
      "target_price": 22.15,
      "risk_reward": 1.32,
      "support": 15.6,
      "resistance": 22.15,
      "factor_actions": []
    },
    {
      "code": "300832",
      "name": "新产业",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 60.81,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.11,
      "final_score": 7.5,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [
        "精准诊断",
        "创业板综",
        "病原体防治",
        "HS300",
        "深圳特区",
        "体外诊断概念",
        "MSCI中国",
        "融资融券"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 54.73,
      "target_price": 63.2,
      "risk_reward": 0.39,
      "support": 54.35,
      "resistance": 63.2,
      "factor_actions": []
    },
    {
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.9,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.56,
      "final_score": 6.7,
      "mix_pct": 69.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "茅指数",
        "味蕾经济",
        "大盘价值",
        "MSCI中国",
        "标准普尔",
        "新零售",
        "机构重仓",
        "证金持股"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 30.51,
      "target_price": 35.01,
      "risk_reward": 0.33,
      "support": 31.55,
      "resistance": 35.01,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.99,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.57,
      "final_score": 6.1,
      "mix_pct": 46.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "中特估",
        "大盘价值",
        "MSCI中国",
        "央国企改革",
        "中字头",
        "标准普尔",
        "红利股",
        "机构重仓"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 45.89,
      "target_price": 53.0,
      "risk_reward": 0.39,
      "support": 48.71,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "000530",
      "name": "冰山冷热",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.36,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.57,
      "final_score": 6.0,
      "mix_pct": 42.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "储能概念",
        "机构重仓",
        "物联网",
        "AB股",
        "核能核电",
        "边缘计算",
        "大数据",
        "冰雪经济"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 9.32,
      "target_price": 16.88,
      "risk_reward": 6.29,
      "support": 10.02,
      "resistance": 16.88,
      "factor_actions": []
    },
    {
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 93.3,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.83,
      "final_score": 5.7,
      "mix_pct": 30.8,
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
        "人形机器人",
        "MSCI中国",
        "液冷概念",
        "深证100R",
        "参股银行",
        "标准普尔",
        "深成500"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 83.97,
      "target_price": 96.6,
      "risk_reward": 0.35,
      "support": 90.08,
      "resistance": 96.6,
      "factor_actions": []
    },
    {
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.79,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.69,
      "final_score": 5.7,
      "mix_pct": 30.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "上证180",
        "燃料电池概念",
        "HS300",
        "新能源",
        "天然气",
        "富时罗素",
        "中盘价值",
        "MSCI中国"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 19.61,
      "target_price": 23.27,
      "risk_reward": 0.68,
      "support": 20.16,
      "resistance": 23.27,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.25,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.83,
      "final_score": 5.6,
      "mix_pct": 26.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "中特估",
        "快递概念",
        "央国企改革",
        "中字头",
        "标准普尔",
        "中盘股",
        "红利股",
        "机构重仓"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 6.53,
      "target_price": 7.49,
      "risk_reward": 0.33,
      "support": 6.82,
      "resistance": 7.48,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.09,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.16,
      "final_score": 5.5,
      "mix_pct": 23.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "储能概念",
        "中特估",
        "光伏概念",
        "节能环保",
        "MSCI中国",
        "央国企改革",
        "标准普尔",
        "PPP模式"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 22.58,
      "target_price": 25.38,
      "risk_reward": 0.12,
      "support": 24.08,
      "resistance": 25.38,
      "factor_actions": []
    },
    {
      "code": "301210",
      "name": "金杨精密",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 30.53,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -12.17,
      "final_score": 5.42,
      "mix_pct": 20.0,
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
        "储能概念",
        "人形机器人",
        "创业板综",
        "破发股",
        "2026中报预增",
        "电池技术",
        "专精特新",
        "锂电池概念"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.41,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -0.95,
      "final_score": 5.4,
      "mix_pct": 19.2,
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
        "MSCI中国",
        "标准普尔",
        "机构重仓",
        "证金持股",
        "HS300",
        "权重股",
        "长江三角"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 9.37,
      "target_price": 10.89,
      "risk_reward": 0.46,
      "support": 10.03,
      "resistance": 10.86,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.32,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.53,
      "final_score": 5.4,
      "mix_pct": 19.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "上证180",
        "机构重仓",
        "大盘股",
        "HS300",
        "中特估",
        "铁路基建",
        "富时罗素",
        "央国企改革"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 4.79,
      "target_price": 5.45,
      "risk_reward": 0.24,
      "support": 5.11,
      "resistance": 5.45,
      "factor_actions": []
    },
    {
      "code": "601668",
      "name": "中国建筑",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.75,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.0,
      "final_score": 5.3,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "土木工程建筑业",
      "concepts": [
        "中特估",
        "大盘价值",
        "MSCI中国",
        "央国企改革",
        "中字头",
        "标准普尔",
        "PPP模式",
        "机构重仓"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 4.28,
      "target_price": 4.9,
      "risk_reward": 0.32,
      "support": 4.5,
      "resistance": 4.9,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.78,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.28,
      "final_score": 5.3,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "茅指数",
        "大盘价值",
        "MSCI中国",
        "标准普尔",
        "HS300",
        "权重股",
        "跨境支付",
        "沪股通"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 38.5,
      "target_price": 44.16,
      "risk_reward": 0.32,
      "support": 41.43,
      "resistance": 44.0,
      "factor_actions": []
    },
    {
      "code": "300224",
      "name": "正海磁材",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 14.69,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -1.61,
      "final_score": 5.3,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "新材料",
        "人形机器人",
        "创业板综",
        "新能源车",
        "富时罗素",
        "小盘股",
        "稀土永磁",
        "磁悬浮概念"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 13.22,
      "target_price": 15.9,
      "risk_reward": 0.82,
      "support": 10.5,
      "resistance": 15.9,
      "factor_actions": []
    },
    {
      "code": "300012",
      "name": "华测检测",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 16.45,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.24,
      "final_score": 5.2,
      "mix_pct": 11.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "味蕾经济",
        "MSCI中国",
        "低空经济",
        "电商概念",
        "创业成份",
        "养老金",
        "深成500",
        "宠物经济"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 14.8,
      "target_price": 16.89,
      "risk_reward": 0.27,
      "support": 14.9,
      "resistance": 16.89,
      "factor_actions": []
    },
    {
      "code": "300146",
      "name": "汤臣倍健",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 10.46,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.0,
      "final_score": 5.1,
      "mix_pct": 7.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "DeepSeek概念",
        "创业板综",
        "消费风格",
        "中证500",
        "破增发价股",
        "富时罗素",
        "小盘股",
        "婴童概念"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 9.41,
      "target_price": 12.1,
      "risk_reward": 1.57,
      "support": 9.65,
      "resistance": 12.1,
      "factor_actions": []
    },
    {
      "code": "301101",
      "name": "明月镜片",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 36.6,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -2.06,
      "final_score": 5.1,
      "mix_pct": 7.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "智能穿戴",
        "创业板综",
        "消费电子概念",
        "AI眼镜",
        "深股通",
        "融资融券"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 32.94,
      "target_price": 42.21,
      "risk_reward": 1.53,
      "support": 32.68,
      "resistance": 42.21,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.67,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": -0.43,
      "final_score": 5.0,
      "mix_pct": 3.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "机构重仓",
        "绿色电力",
        "大盘股",
        "深圳特区",
        "HS300",
        "中特估",
        "核能核电",
        "核污染防治"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 4.2,
      "target_price": 4.98,
      "risk_reward": 0.66,
      "support": 4.54,
      "resistance": 4.98,
      "factor_actions": []
    },
    {
      "code": "000573",
      "name": "粤宏远A",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 5.07,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 9.98,
      "final_score": 4.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "废弃资源综合利用业",
      "concepts": [
        "并购重组概念",
        "2026中报预减",
        "创投"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "001208",
      "name": "华菱线缆",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 12.96,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 4.85,
      "final_score": 4.9,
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
        "机构重仓",
        "人形机器人",
        "卫星互联网",
        "充电桩",
        "空间站概念",
        "特高压",
        "可控核聚变",
        "央国企改革"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "603400",
      "name": "华之杰",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 41.73,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 6.29,
      "final_score": 4.9,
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
        "QFII重仓",
        "融资融券",
        "沪股通",
        "充电桩"
      ],
      "enter_date": "2026-12-17",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "601857",
      "name": "中国石油",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.33,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.9,
      "final_score": 4.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "石油和天然气开采业",
      "concepts": [
        "中特估",
        "大盘价值",
        "MSCI中国",
        "央国企改革",
        "参股保险",
        "中字头",
        "标准普尔",
        "红利股"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 11.1,
      "target_price": 14.07,
      "risk_reward": 1.41,
      "support": 11.67,
      "resistance": 13.15,
      "factor_actions": []
    },
    {
      "code": "000400",
      "name": "许继电气",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 26.2,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.31,
      "final_score": 4.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "储能概念",
        "无线充电",
        "光伏概念",
        "可控核聚变",
        "MSCI中国",
        "央国企改革",
        "标准普尔",
        "中盘股"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 23.58,
      "target_price": 27.61,
      "risk_reward": 0.54,
      "support": 25.1,
      "resistance": 27.61,
      "factor_actions": []
    },
    {
      "code": "601766",
      "name": "中国中车",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.83,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.33,
      "final_score": 4.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "储能概念",
        "中特估",
        "大盘价值",
        "MSCI中国",
        "央国企改革",
        "参股保险",
        "风能",
        "中字头"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 6.15,
      "target_price": 6.97,
      "risk_reward": 0.2,
      "support": 6.52,
      "resistance": 6.97,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-18 21:11:22",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": false
    },
    "integrated": [],
    "skipped": true,
    "skip_reason": "本轮 FACTOR_LAB.js 缺失/内容陈旧 ⇒ 方案B 因子融合整体跳过（数据降级）"
  },
  "factor_trace": [],
  "validity": {
    "status": "ok",
    "reason": "候选源与因子榜正常",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-18",
    "board_expect_date": "2026-12-17",
    "board_update_time": "2026-12-18 20:00:57",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-18 21:11:22"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-18 20:00:57",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-17",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-18"
  }
};