window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-09 06:54:36",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-09 05:57:21",
    "degraded": false,
    "effective": {
      "jinzuan": -1.321,
      "chan": 0.079,
      "trend": -0.192,
      "jigou": 0.669
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 591,
      "chan": 893,
      "trend": 301,
      "jigou": 639
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-09 05:57:21",
      "hit": 4,
      "n_snapshots": 126,
      "date_range": [
        "2026-06-06",
        "2026-12-08"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-08",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3639.59,
    "ma20": 3601.14,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-07",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-09",
    "source": "CANDIDATE_QUOTES",
    "covered": 20,
    "total": 27,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "黑色家电",
    "白酒",
    "贵金属",
    "饮料制造",
    "食品加工制造",
    "旅游及酒店",
    "IT服务",
    "软件开发",
    "养殖业",
    "计算机设备",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688549",
      "name": "中巨芯",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 16.76,
      "close_date": "2026-12-09",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 6.08,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 15.08,
      "target_price": 25.27,
      "risk_reward": 5.08,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.43,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.6
      },
      "resonance": 1,
      "strength": 2.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 2.6,
      "mix_pct": 100.0,
      "buy_score": 2.6,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘成长",
        "小盘股",
        "半导体概念",
        "高带宽内存",
        "氟化工概念",
        "光刻机(胶)",
        "沪股通",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 16.76,
        "latest_price": 16.76,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.78,
      "close_date": "2026-12-09",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -1.46,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.4,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.02,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.5
      },
      "resonance": 1,
      "strength": 2.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 2.5,
      "mix_pct": 94.7,
      "buy_score": 2.5,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "充电桩",
        "数据中心",
        "华为汽车",
        "新能源车",
        "养老金",
        "新材料",
        "一带一路",
        "MSCI中国"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 33.78,
        "latest_price": 33.78,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 3,
      "code": "688158",
      "name": "优刻得",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.96,
      "close_date": "2026-12-09",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 4.13,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 24.26,
      "target_price": 31.87,
      "risk_reward": 1.82,
      "support": 22.33,
      "resistance": 30.41,
      "atr": 1.9,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.3
      },
      "resonance": 1,
      "strength": 2.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 2.3,
      "mix_pct": 84.2,
      "buy_score": 2.3,
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "人脑工程",
        "股权激励",
        "数据中心",
        "人工智能",
        "小盘成长",
        "智慧城市",
        "信创",
        "DeepSeek概念"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 26.96,
        "latest_price": 26.96,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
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
      "final_score": 2.6,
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
        "AB股",
        "深股通",
        "冷链物流",
        "垃圾分类",
        "人工智能",
        "物联网",
        "小米概念",
        "阿里概念"
      ],
      "tracking": {
        "entry_date": "2026-12-07",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 2,
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 16.76,
      "close_date": "2026-12-09",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": 6.08,
      "stop_loss": 15.08,
      "target_price": 25.27,
      "risk_reward": 5.08,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.43,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.6
      },
      "resonance": 1,
      "strength": 2.6,
      "final_score": 2.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘成长",
        "小盘股",
        "半导体概念",
        "高带宽内存",
        "氟化工概念",
        "光刻机(胶)",
        "沪股通",
        "融资融券"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 16.76,
        "latest_price": 16.76,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "grind"
    },
    {
      "rank": 3,
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.78,
      "close_date": "2026-12-09",
      "close_source": "CANDIDATE_QUOTES",
      "close_verified": true,
      "pct_chg": -1.46,
      "stop_loss": 30.4,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.02,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.5
      },
      "resonance": 1,
      "strength": 2.5,
      "final_score": 2.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-08",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "充电桩",
        "数据中心",
        "华为汽车",
        "新能源车",
        "养老金",
        "新材料",
        "一带一路",
        "MSCI中国"
      ],
      "tracking": {
        "entry_date": "2026-12-08",
        "entry_price": 33.78,
        "latest_price": 33.78,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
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
        "AB股",
        "深股通",
        "冷链物流",
        "垃圾分类",
        "人工智能",
        "物联网",
        "小米概念",
        "阿里概念"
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
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 16.76,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 6.08,
      "final_score": 2.6,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小盘成长",
        "小盘股",
        "半导体概念",
        "高带宽内存",
        "氟化工概念",
        "光刻机(胶)",
        "沪股通",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 15.08,
      "target_price": 25.27,
      "risk_reward": 5.08,
      "support": 13.54,
      "resistance": 20.5,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.78,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.46,
      "final_score": 2.5,
      "mix_pct": 94.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "充电桩",
        "数据中心",
        "华为汽车",
        "新能源车",
        "养老金",
        "新材料",
        "一带一路",
        "MSCI中国"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 30.4,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.96,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 4.13,
      "final_score": 2.3,
      "mix_pct": 84.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "人脑工程",
        "股权激励",
        "数据中心",
        "人工智能",
        "小盘成长",
        "智慧城市",
        "信创",
        "DeepSeek概念"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 24.26,
      "target_price": 31.87,
      "risk_reward": 1.82,
      "support": 22.33,
      "resistance": 30.41,
      "factor_actions": []
    },
    {
      "code": "001255",
      "name": "博菲电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.22,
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
        "化工原料",
        "有机硅概念",
        "2026中报预减",
        "军工",
        "新能源车",
        "破增发价股",
        "机构重仓",
        "专精特新"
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
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 538.16,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.78,
      "final_score": 2.2,
      "mix_pct": 78.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "电池技术",
        "深股通",
        "HS300",
        "锂电池概念",
        "东方财富热股",
        "深成500",
        "华为概念",
        "权重股"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 484.34,
      "target_price": 694.4,
      "risk_reward": 2.9,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.21,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.11,
      "final_score": 2.1,
      "mix_pct": 73.7,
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
        "周期股",
        "AH股",
        "深成500",
        "深股通",
        "标准普尔",
        "券商概念",
        "互联网金融"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 17.29,
      "target_price": 21.68,
      "risk_reward": 1.29,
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
      "close": 57.6,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 3.91,
      "final_score": 2.0,
      "mix_pct": 68.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AI智能体",
        "一带一路",
        "MSCI中国",
        "AIPC",
        "MLOps概念",
        "AI手机",
        "股权激励",
        "AI眼镜"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 51.84,
      "target_price": 67.29,
      "risk_reward": 1.68,
      "support": 55.2,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 108.28,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 14.36,
      "final_score": 1.8,
      "mix_pct": 57.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "人工智能",
        "数字孪生",
        "虚拟现实",
        "英伟达概念",
        "机器人概念",
        "破增发价股",
        "3D打印",
        "专精特新"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 97.45,
      "target_price": 122.88,
      "risk_reward": 1.35,
      "support": 82.29,
      "resistance": 122.88,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.48,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 2.3,
      "final_score": 1.7,
      "mix_pct": 52.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "电池技术",
        "深股通",
        "HS300",
        "无人机",
        "锂电池概念",
        "西部大开发",
        "2026一季报预增",
        "AH股"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 29.23,
      "target_price": 45.95,
      "risk_reward": 4.15,
      "support": 30.2,
      "resistance": 36.16,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.53,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.05,
      "final_score": 1.6,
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
        "小盘价值",
        "小盘股",
        "深成500",
        "工业母机",
        "深股通",
        "新能源",
        "电网概念",
        "特高压"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 17.58,
      "target_price": 20.93,
      "risk_reward": 0.72,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "688213",
      "name": "思特威",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 80.6,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 3.6,
      "final_score": 1.5,
      "mix_pct": 42.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "AI眼镜",
        "无人机",
        "人工智能",
        "汽车芯片",
        "2025三季报预增",
        "小米概念",
        "智能穿戴",
        "虚拟现实"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 72.54,
      "target_price": 114.28,
      "risk_reward": 4.18,
      "support": 76.51,
      "resistance": 110.56,
      "factor_actions": []
    },
    {
      "code": "600999",
      "name": "招商证券",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 15.49,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.78,
      "final_score": 1.3,
      "mix_pct": 31.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "蚂蚁概念",
        "HS300",
        "AH股",
        "大盘股",
        "大盘价值",
        "机构重仓",
        "深圳特区",
        "MSCI中国"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 13.94,
      "target_price": 18.12,
      "risk_reward": 1.7,
      "support": 15.02,
      "resistance": 16.21,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.68,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.11,
      "final_score": 1.3,
      "mix_pct": 31.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "小盘价值",
        "氢能源",
        "小盘股",
        "央国企改革",
        "中证500",
        "新能源车",
        "无人驾驶",
        "深成500"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 16.81,
      "target_price": 22.07,
      "risk_reward": 1.81,
      "support": 17.48,
      "resistance": 20.2,
      "factor_actions": []
    },
    {
      "code": "002173",
      "name": "创新医疗",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 1.21,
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
        "长江三角",
        "医疗器械概念",
        "人脑工程",
        "深股通",
        "华为昇腾",
        "养老概念",
        "昨日高振幅",
        "AI制药（医疗）"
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
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 739.22,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 5.45,
      "final_score": 1.1,
      "mix_pct": 21.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-08",
      "stop_loss": 665.3,
      "target_price": 877.0,
      "risk_reward": 1.86,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 1.1,
      "mix_pct": 21.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "2026中报预减",
        "绿色电力",
        "深股通",
        "标准普尔",
        "破增发价股",
        "证金持股",
        "风能",
        "融资融券"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 2.32,
      "target_price": 3.29,
      "risk_reward": 2.75,
      "support": 2.47,
      "resistance": 3.29,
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
      "final_score": 1.0,
      "mix_pct": 15.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "2026中报预减",
        "氢能源",
        "长江三角",
        "储能概念",
        "稀土永磁",
        "新能源",
        "网络游戏",
        "风能"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 4.37,
      "target_price": 6.36,
      "risk_reward": 3.09,
      "support": 4.06,
      "resistance": 5.39,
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
      "final_score": 1.0,
      "mix_pct": 15.8,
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
        "新能源车",
        "储能概念",
        "QFII重仓",
        "充电桩",
        "数据中心",
        "机构重仓",
        "风能"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 11.12,
      "target_price": 14.22,
      "risk_reward": 1.5,
      "support": 10.45,
      "resistance": 14.13,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 41.01,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.76,
      "final_score": 0.8,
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
        "电池技术",
        "深股通",
        "充电桩",
        "HS300",
        "锂电池概念",
        "电子烟",
        "创业板综",
        "钠离子电池"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 36.91,
      "target_price": 54.5,
      "risk_reward": 3.29,
      "support": 40.08,
      "resistance": 48.35,
      "factor_actions": []
    },
    {
      "code": "002050",
      "name": "三花智控",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.87,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 2.98,
      "final_score": 0.8,
      "mix_pct": 5.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "电池技术",
        "股权激励",
        "深股通",
        "冷链物流",
        "HS300",
        "华为汽车",
        "AH股",
        "深成500"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 29.58,
      "target_price": 37.13,
      "risk_reward": 1.3,
      "support": 30.6,
      "resistance": 36.7,
      "factor_actions": []
    },
    {
      "code": "300050",
      "name": "世纪鼎利",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 0.7,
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
        "创业板综",
        "5G概念",
        "职业教育",
        "苹果概念",
        "破发股",
        "UWB概念",
        "华为概念",
        "电子车牌"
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
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.64,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 3.59,
      "final_score": 0.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "一带一路",
        "2026一季报预增",
        "机器人概念",
        "换电概念",
        "沪股通",
        "专精特新"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 5.98,
      "target_price": 7.8,
      "risk_reward": 1.75,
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
      "close": 50.8,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.57,
      "final_score": 0.7,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "猪肉概念",
        "MSCI中国",
        "水产概念",
        "深成500",
        "深股通",
        "标准普尔",
        "大盘股",
        "HS300"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 45.72,
      "target_price": 51.51,
      "risk_reward": 0.14,
      "support": 46.8,
      "resistance": 51.51,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-09 06:54:35",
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
    "assessed_at": "2026-12-09 06:54:36"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-08 06:03:59",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-07",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-09"
  }
};