window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-21 22:00:10",
  "crisis_score": 29.1,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 20,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-21 20:51:30",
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
      "generated": "2026-12-21 20:51:30",
      "hit": 4,
      "n_snapshots": 134,
      "date_range": [
        "2026-06-06",
        "2026-12-18"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-18） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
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
    "消费电子",
    "电机",
    "自动化设备",
    "通信设备",
    "金属新材料",
    "军工装备",
    "小金属",
    "煤炭开采加工",
    "能源金属",
    "汽车零部件",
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
        "茅指数",
        "机构重仓",
        "消费风格",
        "味蕾经济",
        "HS300",
        "趋势股",
        "破增发价股",
        "富时罗素"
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
      "code": "601088",
      "name": "中国神华",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.15,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.65,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 45.13,
      "target_price": 53.0,
      "risk_reward": 0.57,
      "support": 48.71,
      "resistance": 53.0,
      "atr": 1.02,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.1
      },
      "resonance": 1,
      "strength": 6.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.1,
      "mix_pct": 72.2,
      "buy_score": 6.1,
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "机构重仓",
        "HS300",
        "趋势股",
        "央国企改革",
        "富时罗素",
        "稀缺资源",
        "中特估",
        "上证180"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 50.15,
        "latest_price": 50.15,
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
        "茅指数",
        "机构重仓",
        "消费风格",
        "味蕾经济",
        "HS300",
        "趋势股",
        "破增发价股",
        "富时罗素"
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
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.15,
      "close_date": "2026-12-21",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.65,
      "stop_loss": 45.13,
      "target_price": 53.0,
      "risk_reward": 0.57,
      "support": 48.71,
      "resistance": 53.0,
      "atr": 1.02,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.1
      },
      "resonance": 1,
      "strength": 6.1,
      "final_score": 6.1,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-21",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "机构重仓",
        "HS300",
        "趋势股",
        "央国企改革",
        "富时罗素",
        "稀缺资源",
        "中特估",
        "上证180"
      ],
      "tracking": {
        "entry_date": "2026-12-21",
        "entry_price": 50.15,
        "latest_price": 50.15,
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
        "茅指数",
        "机构重仓",
        "消费风格",
        "味蕾经济",
        "HS300",
        "趋势股",
        "破增发价股",
        "富时罗素"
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
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.15,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -1.65,
      "final_score": 6.1,
      "mix_pct": 72.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "机构重仓",
        "HS300",
        "趋势股",
        "央国企改革",
        "富时罗素",
        "稀缺资源",
        "中特估",
        "上证180"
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
      "code": "000530",
      "name": "冰山冷热",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.59,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 2.22,
      "final_score": 5.9,
      "mix_pct": 61.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "海洋经济",
        "机构重仓",
        "冷链物流",
        "空气能热泵",
        "储能概念",
        "体育产业",
        "汽车热管理",
        "AB股"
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
        "鸿蒙概念",
        "茅指数",
        "机构重仓",
        "数据中心",
        "消费风格",
        "人形机器人",
        "价值股",
        "医疗器械概念"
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
        "中盘股",
        "富时罗素",
        "沪股通",
        "行业龙头",
        "MSCI中国",
        "雄安新区",
        "氢能源",
        "新能源"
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
        "机构重仓",
        "价值股",
        "中证500",
        "区块链",
        "央国企改革",
        "富时罗素",
        "冷链物流",
        "中特估"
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
      "final_score": 5.4,
      "mix_pct": 33.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "机构重仓",
        "数据中心",
        "储能概念",
        "HS300",
        "智能电网",
        "先进制造风格",
        "充电桩",
        "量子科技"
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
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.5,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 0.86,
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
        "机构重仓",
        "破净股",
        "HS300",
        "富时罗素",
        "长期破净",
        "金融地产风格",
        "上证180",
        "蚂蚁概念"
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
      "final_score": 5.3,
      "mix_pct": 27.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "土木工程建筑业",
      "concepts": [
        "机构重仓",
        "破净股",
        "HS300",
        "央国企改革",
        "富时罗素",
        "中特估",
        "一带一路",
        "长期破净"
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
        "央国企改革",
        "机构重仓",
        "富时罗素",
        "沪股通",
        "行业龙头",
        "大盘股",
        "MSCI中国",
        "中特估"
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
        "茅指数",
        "价值股",
        "破净股",
        "HS300",
        "富时罗素",
        "金融地产风格",
        "上证180",
        "大盘价值"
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
      "code": "300146",
      "name": "汤臣倍健",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 10.69,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": 2.2,
      "final_score": 5.2,
      "mix_pct": 22.2,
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
        "富时罗素",
        "创业板综",
        "消费风格",
        "DeepSeek概念",
        "中证500",
        "小盘价值",
        "婴童概念"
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
        "创业成份",
        "宠物经济",
        "消费风格",
        "中证500",
        "味蕾经济",
        "CRO",
        "食品安全",
        "碳交易"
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
      "final_score": 5.1,
      "mix_pct": 16.7,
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
        "消费电子概念",
        "创业板综",
        "智能穿戴",
        "融资融券",
        "AI眼镜"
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
        "机构重仓",
        "HS300",
        "央国企改革",
        "中特估",
        "一带一路",
        "上证180",
        "页岩气",
        "天然气"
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
      "code": "000400",
      "name": "许继电气",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.66,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -2.06,
      "final_score": 4.9,
      "mix_pct": 5.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "数据中心",
        "储能概念",
        "中证500",
        "智能电网",
        "充电桩",
        "深股通",
        "央国企改革",
        "富时罗素"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 23.09,
      "target_price": 27.61,
      "risk_reward": 0.76,
      "support": 25.18,
      "resistance": 27.61,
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
        "机构重仓",
        "磁悬浮概念",
        "储能概念",
        "价值股",
        "破净股",
        "HS300",
        "新能源车",
        "破增发价股"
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
        "央国企改革",
        "机构重仓",
        "核污染防治",
        "绿色电力",
        "富时罗素",
        "大盘股",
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
        "央国企改革",
        "绿色电力",
        "沪股通",
        "大盘股",
        "西部大开发",
        "中特估",
        "新能源",
        "水利建设"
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
      "code": "601156",
      "name": "东航物流",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 20.9,
      "close_date": "2026-12-21",
      "close_verified": true,
      "pct_chg": -0.38,
      "final_score": 4.8,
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
        "中盘股",
        "央国企改革",
        "机构重仓",
        "冷链物流",
        "跨境电商",
        "沪股通",
        "一带一路",
        "中证500"
      ],
      "enter_date": "2026-12-21",
      "stop_loss": 18.81,
      "target_price": 21.86,
      "risk_reward": 0.46,
      "support": 17.86,
      "resistance": 21.86,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-21 22:00:10",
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
    "status": "degraded",
    "reason": "IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 4 天；本轮池内 0 只）",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 0,
    "board_status": "ok",
    "board_date": "2026-12-21",
    "board_expect_date": "2026-12-18",
    "board_update_time": "2026-12-21 20:57:43",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-21 22:00:10"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-21 20:57:43",
    "factor_into_pool_n": 20,
    "ima_pool_n": 0,
    "ima_data_date": "2026-12-17",
    "pool_total": 20,
    "price_snapshot_date": "2026-12-21"
  }
};