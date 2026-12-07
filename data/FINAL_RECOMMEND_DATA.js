window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-07 19:40:10",
  "crisis_score": 34.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-07 18:25:56",
    "degraded": false,
    "effective": {
      "jinzuan": -1.318,
      "chan": 0.135,
      "trend": -0.4,
      "jigou": 0.692
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 590,
      "chan": 877,
      "trend": 280,
      "jigou": 603
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": true,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-07 18:25:56",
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
    "data_date": "2026-12-04",
    "pool_total": 8,
    "new_selected": 5,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-07",
    "source": "STOCK_QUOTE",
    "covered": 25,
    "total": 25,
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
      "code": "601939",
      "name": "建设银行",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.25,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.92,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 11.24,
      "target_price": 12.78,
      "risk_reward": 0.23,
      "support": 11.75,
      "resistance": 12.78,
      "atr": 0.35,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.6
      },
      "resonance": 1,
      "strength": 7.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.6,
      "mix_pct": 100.0,
      "buy_score": 7.6,
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "货币金融服务",
      "concepts": [
        "互联网金融",
        "红利股",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔",
        "红利破净股"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 12.25,
        "latest_price": 12.25,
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
      "code": "601988",
      "name": "中国银行",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.24,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.82,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 6.57,
      "target_price": 7.57,
      "risk_reward": 0.37,
      "support": 6.74,
      "resistance": 7.57,
      "atr": 0.2,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.2
      },
      "resonance": 1,
      "strength": 7.2,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.2,
      "mix_pct": 76.5,
      "buy_score": 7.2,
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "货币金融服务",
      "concepts": [
        "中字头",
        "互联网金融",
        "红利股",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 7.24,
        "latest_price": 7.24,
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
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.29,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -6.78,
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
        "强势跟踪": 73.0
      },
      "resonance": 1,
      "strength": 73.0,
      "final_score": 7.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 73；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "商务服务业",
      "concepts": [
        "深圳特区",
        "区块链",
        "光刻机(胶)",
        "特斯拉概念",
        "冷链物流",
        "大数据",
        "2026中报预增",
        "一带一路"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
        "entry_price": 14.29,
        "latest_price": 14.29,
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
      "code": "601939",
      "name": "建设银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.25,
      "close_date": "2026-12-07",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.92,
      "stop_loss": 11.24,
      "target_price": 12.78,
      "risk_reward": 0.23,
      "support": 11.75,
      "resistance": 12.78,
      "atr": 0.35,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.6
      },
      "resonance": 1,
      "strength": 7.6,
      "final_score": 7.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-07",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "货币金融服务",
      "concepts": [
        "互联网金融",
        "红利股",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔",
        "红利破净股"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": 12.25,
        "latest_price": 12.25,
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
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.29,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -6.78,
      "final_score": 7.6,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "商务服务业",
      "concepts": [
        "深圳特区",
        "区块链",
        "光刻机(胶)",
        "特斯拉概念",
        "冷链物流",
        "大数据",
        "2026中报预增",
        "一带一路"
      ],
      "enter_date": "2026-12-04",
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
      "close": 12.25,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -1.92,
      "final_score": 7.6,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "互联网金融",
        "红利股",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔",
        "红利破净股"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 11.24,
      "target_price": 12.78,
      "risk_reward": 0.23,
      "support": 11.75,
      "resistance": 12.78,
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
      "final_score": 7.2,
      "mix_pct": 76.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "中字头",
        "互联网金融",
        "红利股",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 6.57,
      "target_price": 7.57,
      "risk_reward": 0.37,
      "support": 6.74,
      "resistance": 7.57,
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
      "final_score": 7.2,
      "mix_pct": 76.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "中字头",
        "红利股",
        "周期股",
        "煤化工概念",
        "MSCI中国",
        "AH股",
        "权重股",
        "反内卷概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 44.69,
      "target_price": 53.0,
      "risk_reward": 0.67,
      "support": 47.9,
      "resistance": 53.0,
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
      "final_score": 7.2,
      "mix_pct": 76.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "在线教育",
        "网红经济",
        "华为概念",
        "虚拟数字人",
        "独角兽",
        "影视概念",
        "深股通",
        "MSCI中国"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 23.22,
      "target_price": 38.88,
      "risk_reward": 5.07,
      "support": 25.36,
      "resistance": 38.88,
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
      "final_score": 7.17,
      "mix_pct": 75.0,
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
        "央国企改革",
        "华为概念",
        "荣耀概念",
        "标准普尔",
        "柔性屏(折叠屏)",
        "显示技术",
        "深股通",
        "OLED"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "final_score": 7.1,
      "mix_pct": 70.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "股权激励",
        "智能家居",
        "中盘股",
        "百元股",
        "通信技术",
        "中证500",
        "消费电子概念",
        "融资融券"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 136.81,
      "target_price": 183.85,
      "risk_reward": 2.09,
      "support": 130.0,
      "resistance": 183.85,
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
      "mix_pct": 70.6,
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
        "HS300",
        "养老金",
        "AI智能体",
        "AI手机",
        "股权激励",
        "一带一路",
        "MLOps概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 50.06,
      "target_price": 67.29,
      "risk_reward": 2.1,
      "support": 55.26,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "603233",
      "name": "大参林",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 22.81,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 3.73,
      "final_score": 7.1,
      "mix_pct": 70.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "转债标的",
        "医药医疗风格",
        "内贸流通",
        "上证380",
        "标准普尔",
        "融资融券",
        "富时罗素",
        "中证500"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 19.79,
      "target_price": 22.16,
      "risk_reward": 0.08,
      "support": 19.76,
      "resistance": 22.16,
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
      "final_score": 7.0,
      "mix_pct": 64.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "互联网金融",
        "破净股",
        "MSCI中国",
        "AH股",
        "权重股",
        "标准普尔",
        "上证50",
        "金融地产风格"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 37.96,
      "target_price": 44.16,
      "risk_reward": 0.47,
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
      "close": 51.09,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 3.84,
      "final_score": 6.8,
      "mix_pct": 52.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "大盘股",
        "HS300",
        "标准普尔",
        "消费风格",
        "水产概念",
        "深成500",
        "富时罗素",
        "深股通"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 44.28,
      "target_price": 50.29,
      "risk_reward": 0.22,
      "support": 46.8,
      "resistance": 50.29,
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
      "final_score": 6.8,
      "mix_pct": 52.9,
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
        "光伏概念",
        "深成500",
        "融资融券",
        "新能源",
        "深股通",
        "工业母机",
        "小盘股"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 17.43,
      "target_price": 20.93,
      "risk_reward": 0.81,
      "support": 17.45,
      "resistance": 20.39,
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
      "final_score": 6.7,
      "mix_pct": 47.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "中字头",
        "红利股",
        "快递概念",
        "统一大市场",
        "中盘股",
        "AH股",
        "区块链",
        "标准普尔"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 6.54,
      "target_price": 7.49,
      "risk_reward": 0.3,
      "support": 6.82,
      "resistance": 7.49,
      "factor_actions": []
    },
    {
      "code": "603883",
      "name": "老百姓",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 15.87,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 6.51,
      "final_score": 6.7,
      "mix_pct": 47.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "中药概念",
        "内贸流通",
        "上证380",
        "标准普尔",
        "医疗器械概念",
        "机构重仓",
        "融资融券",
        "富时罗素"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 13.41,
      "target_price": 15.38,
      "risk_reward": 0.32,
      "support": 13.85,
      "resistance": 15.38,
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
      "final_score": 6.6,
      "mix_pct": 41.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "参股新三板",
        "网红经济",
        "网络游戏",
        "体育产业",
        "影视概念",
        "深股通",
        "DeepSeek概念",
        "ChatGPT概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 7.02,
      "target_price": 12.2,
      "risk_reward": 5.64,
      "support": 7.09,
      "resistance": 12.2,
      "factor_actions": []
    },
    {
      "code": "603766",
      "name": "隆鑫通用",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 16.89,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 4.84,
      "final_score": 6.5,
      "mix_pct": 35.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "上证380",
        "标准普尔",
        "交运设备",
        "2025三季报预增",
        "西部大开发",
        "富时罗素",
        "机构重仓",
        "充电桩"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 14.5,
      "target_price": 16.66,
      "risk_reward": 0.34,
      "support": 15.27,
      "resistance": 16.66,
      "factor_actions": []
    },
    {
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.95,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 4.67,
      "final_score": 6.4,
      "mix_pct": 29.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "婴童概念",
        "MSCI中国",
        "超级品牌",
        "标准普尔",
        "西部大开发",
        "味蕾经济",
        "上证50",
        "融资融券"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 30.05,
      "target_price": 33.78,
      "risk_reward": 0.12,
      "support": 30.5,
      "resistance": 33.78,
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
      "final_score": 6.3,
      "mix_pct": 23.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "稀土永磁",
        "新能源车",
        "创业板综",
        "人形机器人",
        "富时罗素",
        "新材料",
        "深股通",
        "磁悬浮概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 10.75,
      "target_price": 14.24,
      "risk_reward": 1.92,
      "support": 10.5,
      "resistance": 14.24,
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
      "final_score": 6.2,
      "mix_pct": 17.6,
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
        "HS300",
        "雄安新区",
        "氢能源",
        "融资融券",
        "富时罗素",
        "中盘价值",
        "燃料电池概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 19.24,
      "target_price": 23.27,
      "risk_reward": 0.88,
      "support": 20.16,
      "resistance": 23.27,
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
      "final_score": 6.2,
      "mix_pct": 17.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "参股银行",
        "红利股",
        "破净股",
        "周期股",
        "MSCI中国",
        "区块链",
        "反内卷概念",
        "特斯拉概念"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 5.48,
      "target_price": 6.35,
      "risk_reward": 0.43,
      "support": 5.92,
      "resistance": 6.35,
      "factor_actions": []
    },
    {
      "code": "301061",
      "name": "匠心家居",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 51.6,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 19.06,
      "final_score": 6.2,
      "mix_pct": 17.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "家具制造业",
      "concepts": [
        "创业板综",
        "智能家居",
        "深股通",
        "贬值受益",
        "小盘股",
        "融资融券"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 39.01,
      "target_price": 47.58,
      "risk_reward": 0.98,
      "support": 36.7,
      "resistance": 46.0,
      "factor_actions": []
    },
    {
      "code": "600571",
      "name": "信雅达",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 10.21,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": -4.49,
      "final_score": 5.9,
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
        "参股新三板",
        "互联网金融",
        "移动支付",
        "超跌股",
        "创投",
        "DeepSeek概念",
        "信创",
        "参股券商"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600120",
      "name": "浙江东方",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 4.76,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 3.48,
      "final_score": 5.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "其他金融业",
      "concepts": [
        "量子科技",
        "参股新三板",
        "创投",
        "参股券商",
        "标准普尔",
        "小盘股",
        "融资融券",
        "IPO受益"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.0,
      "close_date": "2026-12-07",
      "close_verified": true,
      "pct_chg": 1.17,
      "final_score": 5.9,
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
        "AH股",
        "HS300",
        "券商概念",
        "标准普尔",
        "互联网金融",
        "证金持股",
        "深成500",
        "富时罗素"
      ],
      "enter_date": "2026-12-07",
      "stop_loss": 16.9,
      "target_price": 22.39,
      "risk_reward": 1.92,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-07 19:40:10",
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
    "status": "degraded",
    "reason": "IMA 强势跟踪源陈旧（读到 data_date=2026-12-04，滞后 3 天；本轮池内 8 只）",
    "ima_data_date": "2026-12-04",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-07 19:40:10"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-07 18:35:38",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-04",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-07"
  }
};