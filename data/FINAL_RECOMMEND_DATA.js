window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-22 01:31:19",
  "crisis_score": 29.1,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 20,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-22 00:22:43",
    "degraded": false,
    "effective": {
      "jinzuan": -1.568,
      "chan": -0.093,
      "trend": -0.419,
      "jigou": 0.502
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
      "trend": 303,
      "jigou": 696
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-22 00:22:43",
      "hit": 4,
      "n_snapshots": 135,
      "date_range": [
        "2026-06-06",
        "2026-12-21"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-21",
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
    "pool_total": 0,
    "new_selected": 0,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-21",
    "source": "STOCK_QUOTE",
    "covered": 20,
    "total": 20,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "电机",
    "软件开发",
    "消费电子",
    "医疗服务",
    "自动化设备",
    "计算机设备",
    "通信设备",
    "金属新材料",
    "汽车零部件",
    "通用设备",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "600887",
      "name": "伊利股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.69,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.62,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.32,
      "target_price": 35.01,
      "risk_reward": 0.39,
      "support": 31.55,
      "resistance": 35.01,
      "atr": 0.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.6
      },
      "resonance": 1,
      "strength": 6.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.6,
      "mix_pct": 100.0,
      "buy_score": 6.6,
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "食品制造业",
      "concepts": [
        "乳业",
        "标准普尔",
        "富时罗素",
        "上证180",
        "沪股通",
        "大盘股",
        "消费风格",
        "行业龙头"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 33.69,
        "latest_price": 33.69,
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
      "code": "000530",
      "name": "冰山冷热",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.59,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 2.22,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 9.53,
      "target_price": 16.88,
      "risk_reward": 5.94,
      "support": 10.02,
      "resistance": 16.88,
      "atr": 1.27,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.0
      },
      "resonance": 1,
      "strength": 6.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.0,
      "mix_pct": 66.7,
      "buy_score": 6.0,
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "通用设备制造业",
      "concepts": [
        "AB股",
        "体育产业",
        "储能概念",
        "机构重仓",
        "IPO受益",
        "物联网",
        "边缘计算",
        "汽车热管理"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 10.59,
        "latest_price": 10.59,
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
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.69,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.62,
      "stop_loss": 30.32,
      "target_price": 35.01,
      "risk_reward": 0.39,
      "support": 31.55,
      "resistance": 35.01,
      "atr": 0.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.6
      },
      "resonance": 1,
      "strength": 6.6,
      "final_score": 6.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "食品制造业",
      "concepts": [
        "乳业",
        "标准普尔",
        "富时罗素",
        "上证180",
        "沪股通",
        "大盘股",
        "消费风格",
        "行业龙头"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 33.69,
        "latest_price": 33.69,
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
      "code": "000530",
      "name": "冰山冷热",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.59,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 2.22,
      "stop_loss": 9.53,
      "target_price": 16.88,
      "risk_reward": 5.94,
      "support": 10.02,
      "resistance": 16.88,
      "atr": 1.27,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.0
      },
      "resonance": 1,
      "strength": 6.0,
      "final_score": 6.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "通用设备制造业",
      "concepts": [
        "AB股",
        "体育产业",
        "储能概念",
        "机构重仓",
        "IPO受益",
        "物联网",
        "边缘计算",
        "汽车热管理"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 10.59,
        "latest_price": 10.59,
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
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.69,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -0.62,
      "final_score": 6.6,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "乳业",
        "标准普尔",
        "富时罗素",
        "上证180",
        "沪股通",
        "大盘股",
        "消费风格",
        "行业龙头"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 30.32,
      "target_price": 35.01,
      "risk_reward": 0.39,
      "support": 31.55,
      "resistance": 35.01,
      "factor_actions": []
    },
    {
      "code": "000530",
      "name": "冰山冷热",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.59,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 2.22,
      "final_score": 6.0,
      "mix_pct": 66.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "AB股",
        "体育产业",
        "储能概念",
        "机构重仓",
        "IPO受益",
        "物联网",
        "边缘计算",
        "汽车热管理"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 9.53,
      "target_price": 16.88,
      "risk_reward": 5.94,
      "support": 10.02,
      "resistance": 16.88,
      "factor_actions": []
    },
    {
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.15,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.65,
      "final_score": 6.0,
      "mix_pct": 66.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "权重股",
        "标准普尔",
        "富时罗素",
        "上证180",
        "沪股通",
        "大盘股",
        "行业龙头",
        "证金持股"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 45.13,
      "target_price": 53.0,
      "risk_reward": 0.57,
      "support": 48.71,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.1,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.29,
      "final_score": 5.6,
      "mix_pct": 44.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "权重股",
        "标准普尔",
        "价值股",
        "鸿蒙概念",
        "消费风格",
        "股权激励",
        "行业龙头",
        "净水概念"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 82.89,
      "target_price": 96.6,
      "risk_reward": 0.49,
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
      "close": 21.51,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.28,
      "final_score": 5.5,
      "mix_pct": 38.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "富时罗素",
        "油气资源",
        "新能源",
        "上证180",
        "中盘价值",
        "中盘股",
        "氢能源",
        "沪股通"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 19.36,
      "target_price": 23.27,
      "risk_reward": 0.82,
      "support": 20.16,
      "resistance": 22.28,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.1,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -2.07,
      "final_score": 5.5,
      "mix_pct": 38.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "区块链",
        "标准普尔",
        "富时罗素",
        "价值股",
        "沪股通",
        "冷链物流",
        "跨境电商",
        "中盘价值"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 6.39,
      "target_price": 7.49,
      "risk_reward": 0.55,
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
      "close": 24.59,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.99,
      "final_score": 5.3,
      "mix_pct": 27.8,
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
        "富时罗素",
        "新能源",
        "上证180",
        "换电概念",
        "沪股通",
        "特高压",
        "行业龙头"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 22.13,
      "target_price": 25.38,
      "risk_reward": 0.32,
      "support": 24.08,
      "resistance": 25.38,
      "factor_actions": []
    },
    {
      "code": "601816",
      "name": "京沪高铁",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 5.3,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -0.38,
      "final_score": 5.3,
      "mix_pct": 27.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "机构重仓",
        "富时罗素",
        "上证180",
        "中特估",
        "沪股通",
        "央国企改革",
        "融资融券",
        "MSCI中国"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 4.77,
      "target_price": 5.45,
      "risk_reward": 0.28,
      "support": 5.11,
      "resistance": 5.45,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.52,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -0.61,
      "final_score": 5.3,
      "mix_pct": 27.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "权重股",
        "标准普尔",
        "富时罗素",
        "深圳特区",
        "价值股",
        "上证180",
        "沪股通",
        "互联网金融"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 38.27,
      "target_price": 44.16,
      "risk_reward": 0.39,
      "support": 41.43,
      "resistance": 43.64,
      "factor_actions": []
    },
    {
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.5,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 0.86,
      "final_score": 5.2,
      "mix_pct": 22.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "权重股",
        "标准普尔",
        "富时罗素",
        "长期破净",
        "上证180",
        "沪股通",
        "互联网金融",
        "金融地产风格"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 9.45,
      "target_price": 10.89,
      "risk_reward": 0.37,
      "support": 10.03,
      "resistance": 10.79,
      "factor_actions": []
    },
    {
      "code": "601668",
      "name": "中国建筑",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.67,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.68,
      "final_score": 5.2,
      "mix_pct": 22.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "土木工程建筑业",
      "concepts": [
        "标准普尔",
        "富时罗素",
        "长期破净",
        "上证180",
        "沪股通",
        "大盘股",
        "行业龙头",
        "证金持股"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 4.2,
      "target_price": 4.9,
      "risk_reward": 0.49,
      "support": 4.5,
      "resistance": 4.9,
      "factor_actions": []
    },
    {
      "code": "300146",
      "name": "汤臣倍健",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 10.69,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 2.2,
      "final_score": 5.1,
      "mix_pct": 16.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "深股通",
        "中证500",
        "富时罗素",
        "小盘股",
        "小盘价值",
        "融资融券",
        "破增发价股",
        "深成500"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 9.62,
      "target_price": 12.1,
      "risk_reward": 1.32,
      "support": 9.65,
      "resistance": 12.1,
      "factor_actions": []
    },
    {
      "code": "300012",
      "name": "华测检测",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 16.47,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 0.12,
      "final_score": 5.1,
      "mix_pct": 16.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "低空经济",
        "深圳特区",
        "CRO",
        "基因测序",
        "小盘股",
        "土壤修复",
        "消费风格",
        "养老金"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 14.82,
      "target_price": 16.89,
      "risk_reward": 0.26,
      "support": 14.9,
      "resistance": 16.89,
      "factor_actions": []
    },
    {
      "code": "301101",
      "name": "明月镜片",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 37.85,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 3.42,
      "final_score": 5.0,
      "mix_pct": 11.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "深股通",
        "智能穿戴",
        "融资融券",
        "消费电子概念",
        "AI眼镜",
        "创业板综"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 34.07,
      "target_price": 42.21,
      "risk_reward": 1.15,
      "support": 35.16,
      "resistance": 42.21,
      "factor_actions": []
    },
    {
      "code": "601857",
      "name": "中国石油",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.29,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -0.32,
      "final_score": 4.9,
      "mix_pct": 5.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "石油和天然气开采业",
      "concepts": [
        "权重股",
        "标准普尔",
        "上证180",
        "沪股通",
        "大盘股",
        "行业龙头",
        "证金持股",
        "参股保险"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 11.06,
      "target_price": 14.07,
      "risk_reward": 1.45,
      "support": 11.67,
      "resistance": 12.9,
      "factor_actions": []
    },
    {
      "code": "601766",
      "name": "中国中车",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.72,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.61,
      "final_score": 4.9,
      "mix_pct": 5.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "标准普尔",
        "富时罗素",
        "价值股",
        "上证180",
        "沪股通",
        "雄安新区",
        "行业龙头",
        "IGBT概念"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 6.05,
      "target_price": 6.97,
      "risk_reward": 0.37,
      "support": 6.52,
      "resistance": 6.97,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.51,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -3.43,
      "final_score": 4.9,
      "mix_pct": 5.6,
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
        "核污染防治",
        "大盘价值",
        "机构重仓",
        "富时罗素",
        "转债标的",
        "深圳特区",
        "中字头"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 4.06,
      "target_price": 4.98,
      "risk_reward": 1.04,
      "support": 4.5,
      "resistance": 4.98,
      "factor_actions": []
    },
    {
      "code": "600025",
      "name": "华能水电",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 11.31,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -2.25,
      "final_score": 4.9,
      "mix_pct": 5.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "趋势股",
        "标准普尔",
        "光伏概念",
        "新能源",
        "上证180",
        "中特估",
        "沪股通",
        "风能"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 10.18,
      "target_price": 11.94,
      "risk_reward": 0.56,
      "support": 11.28,
      "resistance": 11.94,
      "factor_actions": []
    },
    {
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 173.0,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 2.07,
      "final_score": 4.8,
      "mix_pct": 0.0,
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
        "沪股通",
        "股权激励",
        "智能穿戴",
        "中盘股",
        "通信技术",
        "中盘成长",
        "人工智能"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 155.7,
      "target_price": 183.85,
      "risk_reward": 0.63,
      "support": 137.18,
      "resistance": 181.26,
      "factor_actions": []
    },
    {
      "code": "000400",
      "name": "许继电气",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.66,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -2.06,
      "final_score": 4.8,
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
        "标准普尔",
        "富时罗素",
        "换电概念",
        "特高压",
        "智能电网",
        "储能概念",
        "中盘价值",
        "中盘股"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 23.09,
      "target_price": 27.61,
      "risk_reward": 0.76,
      "support": 25.18,
      "resistance": 27.61,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-22 01:31:19",
    "score_formula": "final_score = 因子榜 TOP10_DAILY.total_score（2026-09-20 唯一口径：第二套 final_score 公式已整段清除）",
    "where": "algorithms/final_recommend.py :: 方案B 因子融合 + scored 计分",
    "gate": {
      "V8_FUSION_NOISE_FILTER": 1,
      "regime_open": false,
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
    "status": "degraded",
    "reason": "IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只）",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 0,
    "board_status": "ok",
    "board_date": "2026-12-21",
    "board_expect_date": "2026-12-21",
    "board_update_time": "2026-12-21 00:29:17",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-22 01:31:19"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-21 00:29:17",
    "factor_into_pool_n": 20,
    "ima_pool_n": 0,
    "ima_data_date": "2026-12-17",
    "pool_total": 20,
    "price_snapshot_date": "2026-12-21"
  }
};