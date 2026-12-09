window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-10 00:44:11",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 23,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-09 23:38:36",
    "degraded": false,
    "effective": {
      "jinzuan": -1.339,
      "chan": 0.076,
      "trend": -0.189,
      "jigou": 0.68
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 910,
      "trend": 301,
      "jigou": 652
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-09 23:38:36",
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
    "date": "2026-12-09",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3635.07,
    "ma20": 3598.86,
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
    "date": "2026-12-09",
    "source": "STOCK_QUOTE",
    "covered": 25,
    "total": 25,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "贵金属",
    "旅游及酒店",
    "白酒",
    "黑色家电",
    "饮料制造",
    "多元金融",
    "机场航运",
    "养殖业",
    "港口航运",
    "医药商业",
    "小金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688059",
      "name": "华锐精密",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 71.28,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -6.15,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 64.15,
      "target_price": 94.7,
      "risk_reward": 3.29,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.6
      },
      "resonance": 1,
      "strength": 3.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.6,
      "mix_pct": 100.0,
      "buy_score": 3.6,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "工业母机",
        "融资融券",
        "机构重仓",
        "2026中报预增",
        "专精特新",
        "2026一季报预增",
        "沪股通",
        "机器人概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 71.28,
        "latest_price": 71.28,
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
      "code": "688549",
      "name": "中巨芯",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 16.68,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.48,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 15.01,
      "target_price": 25.27,
      "risk_reward": 5.15,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.43,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.9
      },
      "resonance": 1,
      "strength": 2.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 2.9,
      "mix_pct": 74.1,
      "buy_score": 2.9,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "小盘成长",
        "中芯概念",
        "沪股通",
        "高带宽内存",
        "小盘股",
        "氟化工概念",
        "光刻机(胶)"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 16.68,
        "latest_price": 16.68,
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
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.01,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.68,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.61,
      "target_price": 35.64,
      "risk_reward": 0.48,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.03,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.7
      },
      "resonance": 1,
      "strength": 2.7,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 2.7,
      "mix_pct": 66.7,
      "buy_score": 2.7,
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "富时罗素",
        "新能源",
        "新材料",
        "先进制造风格",
        "养老金",
        "MSCI中国",
        "QFII重仓"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 34.01,
        "latest_price": 34.01,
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
      "close": 6.68,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 10.05,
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
        "强势跟踪": 96.0
      },
      "resonance": 1,
      "strength": 96.0,
      "final_score": 3.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 96；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "阿里概念",
        "新材料",
        "破净股",
        "智能家居",
        "电商概念",
        "冷链物流",
        "2026中报预减"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 6.68,
        "latest_price": 6.68,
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
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 71.28,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -6.15,
      "stop_loss": 64.15,
      "target_price": 94.7,
      "risk_reward": 3.29,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.6
      },
      "resonance": 1,
      "strength": 3.6,
      "final_score": 3.6,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "工业母机",
        "融资融券",
        "机构重仓",
        "2026中报预增",
        "专精特新",
        "2026一季报预增",
        "沪股通",
        "机器人概念"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 71.28,
        "latest_price": 71.28,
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
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 16.68,
      "close_date": "2026-12-09",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -0.48,
      "stop_loss": 15.01,
      "target_price": 25.27,
      "risk_reward": 5.15,
      "support": 13.54,
      "resistance": 20.5,
      "atr": 1.43,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.9
      },
      "resonance": 1,
      "strength": 2.9,
      "final_score": 2.9,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-09",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "小盘成长",
        "中芯概念",
        "沪股通",
        "高带宽内存",
        "小盘股",
        "氟化工概念",
        "光刻机(胶)"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": 16.68,
        "latest_price": 16.68,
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
      "close": 6.68,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 10.05,
      "final_score": 3.6,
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
        "融资融券",
        "阿里概念",
        "新材料",
        "破净股",
        "智能家居",
        "电商概念",
        "冷链物流",
        "2026中报预减"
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
      "close": 71.28,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -6.15,
      "final_score": 3.6,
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
        "工业母机",
        "融资融券",
        "机构重仓",
        "2026中报预增",
        "专精特新",
        "2026一季报预增",
        "沪股通",
        "机器人概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 64.15,
      "target_price": 94.7,
      "risk_reward": 3.29,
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
      "close": 16.68,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.48,
      "final_score": 2.9,
      "mix_pct": 74.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "小盘成长",
        "中芯概念",
        "沪股通",
        "高带宽内存",
        "小盘股",
        "氟化工概念",
        "光刻机(胶)"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 15.01,
      "target_price": 25.27,
      "risk_reward": 5.15,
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
      "close": 34.01,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.68,
      "final_score": 2.7,
      "mix_pct": 66.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "富时罗素",
        "新能源",
        "新材料",
        "先进制造风格",
        "养老金",
        "MSCI中国",
        "QFII重仓"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 30.61,
      "target_price": 35.64,
      "risk_reward": 0.48,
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
      "close": 26.7,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.96,
      "final_score": 2.6,
      "mix_pct": 63.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "融资融券",
        "破发股",
        "云计算",
        "小盘股",
        "东数西算",
        "人脑工程",
        "QFII重仓",
        "小盘成长"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 24.03,
      "target_price": 31.87,
      "risk_reward": 1.94,
      "support": 22.33,
      "resistance": 30.41,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -0.36,
      "final_score": 2.4,
      "mix_pct": 55.6,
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
        "融资融券",
        "深证100R",
        "机构重仓",
        "MSCI中国",
        "富时罗素",
        "大盘股",
        "2026中报预增"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 17.23,
      "target_price": 21.56,
      "risk_reward": 1.26,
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
      "close": 58.2,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.04,
      "final_score": 2.3,
      "mix_pct": 51.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "养老金",
        "AI眼镜",
        "MSCI中国",
        "AI智能体",
        "股权激励",
        "大盘股",
        "AI手机"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 52.38,
      "target_price": 67.29,
      "risk_reward": 1.56,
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
      "close": 530.98,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.33,
      "final_score": 2.2,
      "mix_pct": 48.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "融资融券",
        "富时罗素",
        "大盘股",
        "高带宽内存",
        "百元股",
        "锂电池概念",
        "东方财富热股",
        "MSCI中国"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 477.88,
      "target_price": 694.4,
      "risk_reward": 3.08,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 106.47,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.67,
      "final_score": 2.1,
      "mix_pct": 44.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "数字孪生",
        "英伟达概念",
        "元宇宙概念",
        "机器视觉",
        "2025三季报扭亏",
        "破增发价股",
        "3D打印"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 95.82,
      "target_price": 122.88,
      "risk_reward": 1.54,
      "support": 82.29,
      "resistance": 119.8,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.12,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.11,
      "final_score": 2.0,
      "mix_pct": 40.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "融资融券",
        "反内卷概念",
        "锂矿概念",
        "富时罗素",
        "大盘股",
        "新材料",
        "周期股",
        "动力电池回收"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 28.91,
      "target_price": 45.79,
      "risk_reward": 4.26,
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
      "close": 19.76,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 1.18,
      "final_score": 1.9,
      "mix_pct": 37.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "工业母机",
        "融资融券",
        "新能源",
        "电网概念",
        "特高压",
        "光伏概念",
        "深股通",
        "小盘价值"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 17.78,
      "target_price": 20.93,
      "risk_reward": 0.59,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "688698",
      "name": "伟创电气",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 43.92,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 1.87,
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
      "stop_loss": 39.53,
      "target_price": 50.99,
      "risk_reward": 1.61,
      "support": 31.0,
      "resistance": 47.54,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.42,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.39,
      "final_score": 1.6,
      "mix_pct": 25.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "融资融券",
        "无人驾驶",
        "富时罗素",
        "汽车整车",
        "氢能源",
        "深成500",
        "中证500",
        "价值股"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 16.58,
      "target_price": 22.07,
      "risk_reward": 1.98,
      "support": 17.48,
      "resistance": 20.2,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 716.33,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -3.1,
      "final_score": 1.5,
      "mix_pct": 22.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-09",
      "stop_loss": 644.7,
      "target_price": 877.0,
      "risk_reward": 2.24,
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
      "close": 2.54,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.55,
      "final_score": 1.4,
      "mix_pct": 18.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "融资融券",
        "低价股",
        "2026中报预减",
        "绿色电力",
        "风能",
        "深股通",
        "证金持股",
        "破增发价股"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 2.29,
      "target_price": 3.29,
      "risk_reward": 2.95,
      "support": 2.47,
      "resistance": 3.29,
      "factor_actions": []
    },
    {
      "code": "688826",
      "name": "频准激光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 599.06,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 4.62,
      "final_score": 1.4,
      "mix_pct": 18.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-09",
      "stop_loss": 539.15,
      "target_price": 879.88,
      "risk_reward": 4.69,
      "support": 424.26,
      "resistance": 738.88,
      "factor_actions": []
    },
    {
      "code": "002729",
      "name": "好利科技",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.65,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 2.35,
      "final_score": 1.3,
      "mix_pct": 14.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "机构重仓",
        "2026中报预减",
        "储能概念",
        "QFII重仓",
        "数据中心",
        "风能",
        "光伏概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 11.38,
      "target_price": 14.22,
      "risk_reward": 1.24,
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
      "close": 33.59,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 2.19,
      "final_score": 1.2,
      "mix_pct": 11.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "融资融券",
        "富时罗素",
        "大盘股",
        "消费风格",
        "智能家居",
        "MSCI中国",
        "冷链物流",
        "行业龙头"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 30.23,
      "target_price": 37.13,
      "risk_reward": 1.05,
      "support": 30.6,
      "resistance": 36.63,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.32,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.68,
      "final_score": 1.1,
      "mix_pct": 7.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "锂矿概念",
        "无线耳机",
        "富时罗素",
        "电子烟",
        "大盘股",
        "安防概念",
        "破增发价股"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 36.29,
      "target_price": 54.5,
      "risk_reward": 3.52,
      "support": 40.08,
      "resistance": 48.2,
      "factor_actions": []
    },
    {
      "code": "603966",
      "name": "法兰泰克",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.68,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 0.6,
      "final_score": 1.0,
      "mix_pct": 3.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "换电概念",
        "一带一路",
        "专精特新",
        "2026一季报预增",
        "沪股通",
        "机器人概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 6.01,
      "target_price": 7.8,
      "risk_reward": 1.68,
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
      "close": 50.29,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -1.0,
      "final_score": 1.0,
      "mix_pct": 3.7,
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
        "深证100R",
        "MSCI中国",
        "富时罗素",
        "大盘股",
        "行业龙头",
        "消费风格",
        "猪肉概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 45.26,
      "target_price": 51.51,
      "risk_reward": 0.24,
      "support": 46.8,
      "resistance": 51.51,
      "factor_actions": []
    },
    {
      "code": "600255",
      "name": "鑫科材料",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 3.12,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": 9.86,
      "final_score": 0.9,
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
        "融资融券",
        "央国企改革",
        "低价股",
        "2026中报预增",
        "新材料",
        "2026一季报预增",
        "沪股通",
        "铜缆高速连接"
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
      "code": "603829",
      "name": "洛凯股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 11.14,
      "close_date": "2026-12-09",
      "close_verified": true,
      "pct_chg": -2.11,
      "final_score": 0.9,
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
        "机构重仓",
        "2026中报预减",
        "专精特新",
        "智能电网",
        "电网概念"
      ],
      "enter_date": "2026-12-09",
      "stop_loss": 10.03,
      "target_price": 16.23,
      "risk_reward": 4.57,
      "support": 10.11,
      "resistance": 13.55,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-10 00:44:11",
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
    "ima_data_date": "2026-12-09",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-10 00:44:11"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-09 23:42:19",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-09",
    "pool_total": 25,
    "price_snapshot_date": "2026-12-09"
  }
};