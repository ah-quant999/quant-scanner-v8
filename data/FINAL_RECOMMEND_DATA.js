window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-09 09:16:10",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-09 08:23:18",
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
      "generated": "2026-12-09 08:23:18",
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
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-08） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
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
    "close": 12.19,
    "ma20": 12.17,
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
        "沪股通",
        "中芯概念",
        "氟化工概念",
        "半导体概念",
        "小盘股",
        "高带宽内存",
        "光刻机(胶)"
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
        "新材料",
        "特斯拉概念",
        "充电桩",
        "中盘股",
        "上证380",
        "QFII重仓",
        "中证500",
        "先进制造风格"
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
        "边缘计算",
        "QFII重仓",
        "算力概念",
        "数据中心",
        "液冷概念",
        "小盘股",
        "智谱AI概念",
        "融资融券"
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
        "新材料",
        "空气能热泵",
        "阿里概念",
        "破净股",
        "垃圾分类",
        "央国企改革",
        "净水概念",
        "智能家居"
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
        "沪股通",
        "中芯概念",
        "氟化工概念",
        "半导体概念",
        "小盘股",
        "高带宽内存",
        "光刻机(胶)"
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
        "新材料",
        "特斯拉概念",
        "充电桩",
        "中盘股",
        "上证380",
        "QFII重仓",
        "中证500",
        "先进制造风格"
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
        "新材料",
        "空气能热泵",
        "阿里概念",
        "破净股",
        "垃圾分类",
        "央国企改革",
        "净水概念",
        "智能家居"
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
        "沪股通",
        "中芯概念",
        "氟化工概念",
        "半导体概念",
        "小盘股",
        "高带宽内存",
        "光刻机(胶)"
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
        "新材料",
        "特斯拉概念",
        "充电桩",
        "中盘股",
        "上证380",
        "QFII重仓",
        "中证500",
        "先进制造风格"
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
        "边缘计算",
        "QFII重仓",
        "算力概念",
        "数据中心",
        "液冷概念",
        "小盘股",
        "智谱AI概念",
        "融资融券"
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
        "新材料",
        "铁路基建",
        "化工原料",
        "有机硅概念",
        "节能环保",
        "QFII重仓",
        "光伏概念",
        "BC电池"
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
        "央国企改革",
        "HS300",
        "锂电池概念",
        "高带宽内存",
        "科技风格",
        "光伏概念",
        "宁组合",
        "OLED"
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
        "券商概念",
        "证金持股",
        "深股通",
        "周期股",
        "机构重仓",
        "HS300",
        "深证100R",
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
        "沪股通",
        "上证180",
        "AI手机",
        "MLOps概念",
        "深圳特区",
        "股权激励",
        "AI智能体",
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
        "边缘计算",
        "机器人概念",
        "元宇宙概念",
        "中盘股",
        "机器视觉",
        "上证380",
        "中证500",
        "2025三季报扭亏"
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
        "新材料",
        "特斯拉概念",
        "锂矿概念",
        "HS300",
        "锂电池概念",
        "2026中报预增",
        "AH股",
        "大盘价值"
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
        "电网概念",
        "光伏概念",
        "深股通",
        "新能源",
        "小盘股",
        "工业母机",
        "小盘价值",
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
        "机器人概念",
        "汽车芯片",
        "中盘股",
        "机器视觉",
        "上证380",
        "中证500",
        "智能穿戴",
        "AI芯片"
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
        "上证180",
        "央国企改革",
        "HS300",
        "2026中报预增",
        "AH股",
        "券商概念",
        "大盘价值",
        "深圳特区"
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
        "中证500",
        "价值股",
        "无人驾驶",
        "氢能源",
        "深股通",
        "央国企改革",
        "标准普尔",
        "新能源车"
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
        "深股通",
        "昨日高振幅",
        "养老概念",
        "AI制药（医疗）",
        "长江三角",
        "医疗器械概念",
        "人脑工程",
        "华为昇腾"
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
        "绿色电力",
        "低价股",
        "证金持股",
        "深股通",
        "标准普尔",
        "2026中报预减",
        "融资融券",
        "风能"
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
        "氢能源",
        "沪股通",
        "网络游戏",
        "光伏概念",
        "新能源",
        "长江三角",
        "稀土永磁",
        "2026中报预减"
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
        "光伏概念",
        "数据中心",
        "机构重仓",
        "新能源车",
        "充电桩",
        "2026中报预减",
        "融资融券",
        "储能概念"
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
        "消费风格",
        "空气能热泵",
        "特斯拉概念",
        "机器人概念",
        "HS300",
        "汽车热管理",
        "AH股",
        "燃料电池概念"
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
        "在线教育",
        "职业教育",
        "电子车牌",
        "5G概念",
        "机构重仓",
        "创业板综",
        "通信技术",
        "大数据"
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
        "沪股通",
        "机器人概念",
        "换电概念",
        "2026一季报预增",
        "专精特新",
        "一带一路"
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
        "融资融券",
        "消费风格",
        "水产概念",
        "猪肉概念",
        "深股通",
        "深证100R",
        "标准普尔",
        "HS300"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 45.72,
      "target_price": 51.51,
      "risk_reward": 0.14,
      "support": 46.8,
      "resistance": 51.51,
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
      "final_score": 0.7,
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
        "机器人概念",
        "锂矿概念",
        "胎压监测",
        "HS300",
        "充电桩",
        "锂电池概念",
        "2026中报预增",
        "低空经济"
      ],
      "enter_date": "2026-12-08",
      "stop_loss": 36.91,
      "target_price": 54.5,
      "risk_reward": 3.29,
      "support": 40.08,
      "resistance": 48.35,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-09 09:16:10",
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
    "ima_data_date": "2026-12-07",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-09 09:16:10"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-08 08:30:49",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-07",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-09"
  }
};