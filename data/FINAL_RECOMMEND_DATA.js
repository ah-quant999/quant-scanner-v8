window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-11 04:07:04",
  "crisis_score": 34.2,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 23,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-11 03:05:35",
    "degraded": false,
    "effective": {
      "jinzuan": -1.335,
      "chan": 0.076,
      "trend": -0.185,
      "jigou": 0.661
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 921,
      "trend": 301,
      "jigou": 664
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-11 03:05:35",
      "hit": 4,
      "n_snapshots": 128,
      "date_range": [
        "2026-06-06",
        "2026-12-10"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-10",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 12.09,
    "ma20": 12.21,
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
    "date": null,
    "source": null,
    "covered": 0,
    "total": 25,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [],
  "stocks": [
    {
      "rank": 1,
      "code": "688059",
      "name": "华锐精密",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.3
      },
      "resonance": 1,
      "strength": 4.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.3,
      "mix_pct": 100.0,
      "buy_score": 4.3,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "2026一季报预增",
        "融资融券",
        "机器人概念",
        "沪股通",
        "2026中报预增",
        "专精特新",
        "机构重仓",
        "工业母机"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "688549",
      "name": "中巨芯",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "atr": null,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.5
      },
      "resonance": 1,
      "strength": 3.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.5,
      "mix_pct": 63.6,
      "buy_score": 3.5,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "高带宽内存",
        "半导体概念",
        "中芯概念",
        "沪股通",
        "光刻机(胶)",
        "氟化工概念",
        "小盘成长"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 30.41,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.0,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.4
      },
      "resonance": 1,
      "strength": 3.4,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 3.4,
      "mix_pct": 59.1,
      "buy_score": 3.4,
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "新能源车",
        "QFII重仓",
        "新材料",
        "华为汽车",
        "一带一路",
        "数据中心",
        "沪股通"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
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
        "强势跟踪": 96.0
      },
      "resonance": 1,
      "strength": 96.0,
      "final_score": 4.3,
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
        "净水概念",
        "物联网",
        "百度概念",
        "垃圾分类",
        "新材料",
        "破净股",
        "华为海思"
      ],
      "tracking": {
        "entry_date": "2026-12-09",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "688059",
      "name": "华锐精密",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
      "support": 63.42,
      "resistance": 92.0,
      "atr": 6.86,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.3
      },
      "resonance": 1,
      "strength": 4.3,
      "final_score": 4.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "金属制品业",
      "concepts": [
        "2026一季报预增",
        "融资融券",
        "机器人概念",
        "沪股通",
        "2026中报预增",
        "专精特新",
        "机构重仓",
        "工业母机"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "688549",
      "name": "中巨芯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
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
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.5
      },
      "resonance": 1,
      "strength": 3.5,
      "final_score": 3.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-10",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "融资融券",
        "高带宽内存",
        "半导体概念",
        "中芯概念",
        "沪股通",
        "光刻机(胶)",
        "氟化工概念",
        "小盘成长"
      ],
      "tracking": {
        "entry_date": "2026-12-10",
        "entry_price": null,
        "latest_price": null,
        "return_pct": null,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "等待行情数据开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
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
      "final_score": 4.3,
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
        "净水概念",
        "物联网",
        "百度概念",
        "垃圾分类",
        "新材料",
        "破净股",
        "华为海思"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 4.3,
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
        "2026一季报预增",
        "融资融券",
        "机器人概念",
        "沪股通",
        "2026中报预增",
        "专精特新",
        "机构重仓",
        "工业母机"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 63.5,
      "target_price": 94.7,
      "risk_reward": 3.42,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.5,
      "mix_pct": 63.6,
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
        "高带宽内存",
        "半导体概念",
        "中芯概念",
        "沪股通",
        "光刻机(胶)",
        "氟化工概念",
        "小盘成长"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.4,
      "mix_pct": 59.1,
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
        "新能源车",
        "QFII重仓",
        "新材料",
        "华为汽车",
        "一带一路",
        "数据中心",
        "沪股通"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 30.41,
      "target_price": 35.64,
      "risk_reward": 0.55,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.3,
      "mix_pct": 54.5,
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
        "科技风格",
        "基金重仓",
        "百元股",
        "HS300",
        "新材料",
        "AH股",
        "周期股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 61.74,
      "target_price": 139.5,
      "risk_reward": 10.34,
      "support": 61.58,
      "resistance": 85.5,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.2,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "证金持股",
        "融资融券",
        "周期股",
        "AH股",
        "富时罗素",
        "深成500",
        "大盘股",
        "券商概念"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 17.44,
      "target_price": 21.56,
      "risk_reward": 1.12,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 3.1,
      "mix_pct": 45.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "DeepSeek概念",
        "融资融券",
        "AIPC",
        "AI眼镜",
        "MLOps概念",
        "AI手机",
        "大盘股",
        "一带一路"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 51.09,
      "target_price": 67.29,
      "risk_reward": 1.85,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.9,
      "mix_pct": 36.4,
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
        "氮化镓",
        "科技风格",
        "权重股",
        "基金重仓",
        "百元股",
        "HS300",
        "电池技术"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 498.14,
      "target_price": 694.4,
      "risk_reward": 2.55,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "688698",
      "name": "伟创电气",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.89,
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
      "stop_loss": 38.68,
      "target_price": 50.99,
      "risk_reward": 1.86,
      "support": 31.0,
      "resistance": 45.49,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.8,
      "mix_pct": 31.8,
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
        "传感器",
        "3D摄像头",
        "机器人概念",
        "3D打印",
        "沪股通",
        "2025三季报扭亏",
        "人形机器人"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 99.01,
      "target_price": 122.88,
      "risk_reward": 1.17,
      "support": 82.29,
      "resistance": 119.04,
      "factor_actions": []
    },
    {
      "code": "300007",
      "name": "汉威科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 27.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "融资融券",
        "传感器",
        "机器人概念",
        "新能源车",
        "区块链",
        "互联医疗",
        "胎压监测",
        "物联网"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 35.05,
      "target_price": 45.42,
      "risk_reward": 1.66,
      "support": 29.12,
      "resistance": 45.42,
      "factor_actions": []
    },
    {
      "code": "300033",
      "name": "同花顺",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 27.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "融资融券",
        "AIGC概念",
        "区块链",
        "虚拟机器人",
        "国产软件",
        "科技风格",
        "百元股",
        "行业龙头"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 182.09,
      "target_price": 219.62,
      "risk_reward": 0.86,
      "support": 188.5,
      "resistance": 212.1,
      "factor_actions": []
    },
    {
      "code": "300613",
      "name": "富瀚微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 27.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "鸿蒙概念",
        "机构重仓",
        "融资融券",
        "QFII重仓",
        "AI眼镜",
        "创业板综",
        "国产芯片",
        "半导体概念"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 74.46,
      "target_price": 97.77,
      "risk_reward": 1.82,
      "support": 63.03,
      "resistance": 97.77,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.7,
      "mix_pct": 27.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "2026一季报预增",
        "融资融券",
        "反内卷概念",
        "HS300",
        "电池技术",
        "固态电池",
        "新材料",
        "AH股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002270",
      "name": "华明装备",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.6,
      "mix_pct": 22.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "深股通",
        "小盘价值",
        "融资融券",
        "新能源",
        "特高压",
        "深成500",
        "电网概念",
        "小盘股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 17.85,
      "target_price": 20.93,
      "risk_reward": 0.55,
      "support": 17.45,
      "resistance": 20.16,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.5,
      "mix_pct": 18.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "融资融券",
        "央视50",
        "金融地产风格",
        "上证180",
        "权重股",
        "HS300",
        "跨境支付",
        "AH股"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000951",
      "name": "中国重汽",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.4,
      "mix_pct": 13.6,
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
        "融资融券",
        "氢能源",
        "深成500",
        "中证500",
        "新能源车",
        "中字头",
        "标准普尔"
      ],
      "enter_date": "2026-12-10",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.3,
      "mix_pct": 9.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "融资融券",
        "中特估",
        "央视50",
        "上证180",
        "权重股",
        "反内卷概念",
        "行业龙头",
        "HS300"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 44.48,
      "target_price": 53.0,
      "risk_reward": 0.72,
      "support": 48.66,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.2,
      "mix_pct": 4.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-10",
      "stop_loss": 654.19,
      "target_price": 877.0,
      "risk_reward": 2.07,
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
      "final_score": 2.2,
      "mix_pct": 4.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "风能",
        "深股通",
        "融资融券",
        "低价股",
        "标准普尔",
        "破增发价股",
        "证金持股",
        "2026中报预减"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 2.29,
      "target_price": 3.29,
      "risk_reward": 2.9,
      "support": 2.47,
      "resistance": 3.03,
      "factor_actions": []
    },
    {
      "code": "600255",
      "name": "鑫科材料",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.1,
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
        "2026一季报预增",
        "融资融券",
        "新材料",
        "低价股",
        "沪股通",
        "2026中报预增",
        "央国企改革",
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
      "code": "600173",
      "name": "卧龙新能",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 2.1,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "房地产业",
      "concepts": [
        "风能",
        "新能源",
        "氢能源",
        "长江三角",
        "沪股通",
        "稀土永磁",
        "2026中报预减",
        "储能概念"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 4.65,
      "target_price": 6.26,
      "risk_reward": 2.11,
      "support": 4.06,
      "resistance": 5.6,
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
      "final_score": 2.1,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "风能",
        "融资融券",
        "QFII重仓",
        "数据中心",
        "充电桩",
        "新能源车",
        "机构重仓",
        "2026中报预减"
      ],
      "enter_date": "2026-12-10",
      "stop_loss": 11.32,
      "target_price": 14.22,
      "risk_reward": 1.3,
      "support": 10.45,
      "resistance": 13.96,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-11 04:07:03",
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
    "assessed_at": "2026-12-11 04:07:04"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-10 03:12:52",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-09",
    "pool_total": 25,
    "price_snapshot_date": ""
  }
};