window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-19 05:01:32",
  "crisis_score": 30.9,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 25,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-19 04:01:00",
    "degraded": false,
    "effective": {
      "jinzuan": -1.562,
      "chan": -0.087,
      "trend": -0.395,
      "jigou": 0.517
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
      "generated": "2026-12-19 04:01:00",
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
  "degrade_note": null,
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
    "source": "CANDIDATE_QUOTES",
    "covered": 22,
    "total": 27,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "电机",
    "消费电子",
    "自动化设备",
    "煤炭开采加工",
    "金属新材料",
    "汽车零部件",
    "燃气",
    "汽车整车",
    "能源金属",
    "贵金属",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "600887",
      "name": "伊利股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.9,
      "close_date": "2026-12-18",
      "close_source": "CANDIDATE_QUOTES",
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
      "mix_pct": 100.0,
      "buy_score": 6.7,
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "食品制造业",
      "concepts": [
        "超级品牌",
        "西部大开发",
        "央视50",
        "消费风格",
        "MSCI中国",
        "味蕾经济",
        "HS300",
        "趋势股"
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
    },
    {
      "rank": 2,
      "code": "601088",
      "name": "中国神华",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.99,
      "close_date": "2026-12-18",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 1.57,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 45.89,
      "target_price": 53.0,
      "risk_reward": 0.39,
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
      "mix_pct": 68.4,
      "buy_score": 6.1,
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "AH股",
        "稀缺资源",
        "央视50",
        "MSCI中国",
        "煤化工概念",
        "HS300",
        "趋势股",
        "沪股通"
      ],
      "tracking": {
        "entry_date": "2026-12-18",
        "entry_price": 50.99,
        "latest_price": 50.99,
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
      "close_source": "CANDIDATE_QUOTES",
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
      "final_score": 6.7,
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
        "AH股",
        "移动支付",
        "区块链",
        "深成500",
        "车联网(车路云)",
        "深圳特区",
        "机器人概念",
        "专精特新"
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
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.9,
      "close_date": "2026-12-18",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 1.56,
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
      "final_score": 6.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-18",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "食品制造业",
      "concepts": [
        "超级品牌",
        "西部大开发",
        "央视50",
        "消费风格",
        "MSCI中国",
        "味蕾经济",
        "HS300",
        "趋势股"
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
      "final_score": 6.7,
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
        "AH股",
        "移动支付",
        "区块链",
        "深成500",
        "车联网(车路云)",
        "深圳特区",
        "机器人概念",
        "专精特新"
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
        "超级品牌",
        "西部大开发",
        "央视50",
        "消费风格",
        "MSCI中国",
        "味蕾经济",
        "HS300",
        "趋势股"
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
      "mix_pct": 68.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "AH股",
        "稀缺资源",
        "央视50",
        "MSCI中国",
        "煤化工概念",
        "HS300",
        "趋势股",
        "沪股通"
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
      "final_score": 5.9,
      "mix_pct": 57.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "物联网",
        "机构重仓",
        "核能核电",
        "AB股",
        "大数据",
        "融资融券",
        "汽车热管理",
        "边缘计算"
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
      "mix_pct": 47.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "参股银行",
        "AH股",
        "超级品牌",
        "空气能热泵",
        "央视50",
        "医疗器械概念",
        "新能源车",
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
      "final_score": 5.6,
      "mix_pct": 42.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "雄安新区",
        "HS300",
        "沪股通",
        "上证180",
        "行业龙头",
        "MSCI中国",
        "油气资源",
        "中盘价值"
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
      "mix_pct": 42.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "中证500",
        "统一大市场",
        "AH股",
        "中盘价值",
        "区块链",
        "中盘股",
        "一带一路",
        "上证380"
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
      "mix_pct": 36.8,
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
        "一带一路",
        "PPP模式",
        "先进制造风格",
        "富时罗素",
        "车联网(车路云)",
        "半导体概念",
        "核能核电"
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
      "mix_pct": 31.6,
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
        "跨境支付",
        "金融地产风格",
        "长期破净",
        "MSCI中国",
        "长江三角",
        "HS300",
        "沪股通"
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
      "mix_pct": 31.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路运输业",
      "concepts": [
        "HS300",
        "央国企改革",
        "沪股通",
        "机构重仓",
        "上证180",
        "大盘股",
        "行业龙头",
        "MSCI中国"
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
      "mix_pct": 26.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "土木工程建筑业",
      "concepts": [
        "破净股",
        "一带一路",
        "PPP模式",
        "长期破净",
        "工程建设",
        "MSCI中国",
        "HS300",
        "沪股通"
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
      "mix_pct": 26.3,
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
        "跨境支付",
        "AH股",
        "央视50",
        "金融地产风格",
        "深圳特区",
        "MSCI中国",
        "HS300"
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
      "mix_pct": 21.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "基因测序",
        "中证500",
        "房屋检测",
        "CRO",
        "创业成份",
        "深成500",
        "消费风格",
        "深圳特区"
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
      "code": "301210",
      "name": "金杨精密",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 5.18,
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
        "人形机器人",
        "转债标的",
        "深股通",
        "创业板综",
        "锂电池概念",
        "电池技术",
        "专精特新",
        "融资融券"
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
      "mix_pct": 15.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "深成500",
        "消费风格",
        "中证500",
        "小盘价值",
        "深股通",
        "创业板综",
        "小盘股",
        "破增发价股"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 5.1,
      "mix_pct": 15.8,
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
        "创业板综",
        "消费电子概念",
        "融资融券",
        "智能穿戴",
        "AI眼镜"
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
      "code": "601857",
      "name": "中国石油",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.33,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 1.9,
      "final_score": 5.0,
      "mix_pct": 10.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "石油和天然气开采业",
      "concepts": [
        "AH股",
        "一带一路",
        "MSCI中国",
        "HS300",
        "沪股通",
        "机构重仓",
        "大盘价值",
        "行业龙头"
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
      "mix_pct": 10.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "HS300",
        "核污染防治",
        "央国企改革",
        "深成500",
        "转债标的",
        "机构重仓",
        "深圳特区",
        "核能核电"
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
      "code": "601156",
      "name": "东航物流",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 20.98,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.19,
      "final_score": 5.0,
      "mix_pct": 10.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "航空运输业",
      "concepts": [
        "央国企改革",
        "价值股",
        "机构重仓",
        "中证500",
        "沪股通",
        "快递概念",
        "中盘价值",
        "上证380"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 18.88,
      "target_price": 21.86,
      "risk_reward": 0.42,
      "support": 17.86,
      "resistance": 21.86,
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
      "mix_pct": 5.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "中证500",
        "中盘价值",
        "氢能源",
        "中盘股",
        "储能概念",
        "一带一路",
        "无线充电",
        "换电概念"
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
      "pct_chg": 1.34,
      "final_score": 4.9,
      "mix_pct": 5.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "破净股",
        "雄安新区",
        "AH股",
        "氢能源",
        "储能概念",
        "一带一路",
        "PPP模式",
        "新能源车"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 6.15,
      "target_price": 6.97,
      "risk_reward": 0.2,
      "support": 6.52,
      "resistance": 6.97,
      "factor_actions": []
    },
    {
      "code": "000573",
      "name": "粤宏远A",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.8,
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
        "2026中报预减",
        "并购重组概念",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.8,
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
        "商业航天",
        "人形机器人",
        "央国企改革",
        "机构重仓",
        "雅下水电概念",
        "军工",
        "机器人概念",
        "深股通"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.8,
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
        "融资融券",
        "沪股通",
        "充电桩",
        "QFII重仓"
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
      "code": "600025",
      "name": "华能水电",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 11.57,
      "close_date": "2026-12-18",
      "close_verified": true,
      "pct_chg": 0.0,
      "final_score": 4.8,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "HS300",
        "央国企改革",
        "沪股通",
        "趋势股",
        "上证180",
        "大盘股",
        "中特估",
        "风能"
      ],
      "enter_date": "2026-12-18",
      "stop_loss": 10.41,
      "target_price": 11.94,
      "risk_reward": 0.32,
      "support": 11.28,
      "resistance": 11.94,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-19 05:01:32",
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
    "status": "ok",
    "reason": "候选源与因子榜正常",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-18",
    "board_expect_date": "2026-12-18",
    "board_update_time": "2026-12-18 04:06:55",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-19 05:01:32"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-18 04:06:55",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-17",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-18"
  }
};