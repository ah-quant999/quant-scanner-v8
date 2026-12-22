window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-23 01:10:11",
  "crisis_score": 39.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 20,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-23 00:19:48",
    "degraded": false,
    "effective": {
      "jinzuan": -1.615,
      "chan": -0.139,
      "trend": -0.466,
      "jigou": 0.456
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 948,
      "trend": 303,
      "jigou": 697
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-23 00:19:48",
      "hit": 4,
      "n_snapshots": 136,
      "date_range": [
        "2026-06-06",
        "2026-12-22"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-22",
    "regime": "grind",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3603.06,
    "ma20": 3617.03,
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
    "date": "2026-12-22",
    "source": "STOCK_QUOTE",
    "covered": 20,
    "total": 20,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "软件开发",
    "医疗服务",
    "金属新材料",
    "计算机设备",
    "消费电子",
    "电机",
    "军工电子",
    "军工装备",
    "汽车零部件",
    "游戏",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688019",
      "name": "安集科技",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 225.43,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -5.27,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 202.89,
      "target_price": 272.0,
      "risk_reward": 2.07,
      "support": 187.2,
      "resistance": 272.0,
      "atr": 12.64,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.5
      },
      "resonance": 1,
      "strength": 4.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.5,
      "mix_pct": 100.0,
      "buy_score": 4.5,
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中芯概念",
        "股权激励",
        "中证500",
        "富时罗素",
        "百元股",
        "沪股通",
        "光刻机(胶)",
        "专精特新"
      ],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 225.43,
        "latest_price": 225.43,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    },
    {
      "rank": 2,
      "code": "688347",
      "name": "华虹宏力",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 170.8,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -5.59,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 153.72,
      "target_price": 240.44,
      "risk_reward": 4.08,
      "support": 170.6,
      "resistance": 234.75,
      "atr": 13.47,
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
      "mix_pct": 92.3,
      "buy_score": 4.3,
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 170.8,
        "latest_price": 170.8,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    },
    {
      "rank": 3,
      "code": "300666",
      "name": "江丰电子",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 205.88,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -6.23,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 185.29,
      "target_price": 262.5,
      "risk_reward": 2.75,
      "support": 170.18,
      "resistance": 256.88,
      "atr": 16.68,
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
      "mix_pct": 65.4,
      "buy_score": 3.6,
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "第三代半导体",
        "融资融券",
        "创业板综",
        "华为概念",
        "存储芯片",
        "中证500",
        "深股通",
        "OLED"
      ],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 205.88,
        "latest_price": 205.88,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "688019",
      "name": "安集科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 225.43,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -5.27,
      "stop_loss": 202.89,
      "target_price": 272.0,
      "risk_reward": 2.07,
      "support": 187.2,
      "resistance": 272.0,
      "atr": 12.64,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.5
      },
      "resonance": 1,
      "strength": 4.5,
      "final_score": 4.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中芯概念",
        "股权激励",
        "中证500",
        "富时罗素",
        "百元股",
        "沪股通",
        "光刻机(胶)",
        "专精特新"
      ],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 225.43,
        "latest_price": 225.43,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    },
    {
      "rank": 2,
      "code": "688347",
      "name": "华虹宏力",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 170.8,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -5.59,
      "stop_loss": 153.72,
      "target_price": 240.44,
      "risk_reward": 4.08,
      "support": 170.6,
      "resistance": 234.75,
      "atr": 13.47,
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
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 170.8,
        "latest_price": 170.8,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    },
    {
      "rank": 3,
      "code": "300666",
      "name": "江丰电子",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 205.88,
      "close_date": "2026-12-22",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -6.23,
      "stop_loss": 185.29,
      "target_price": 262.5,
      "risk_reward": 2.75,
      "support": 170.18,
      "resistance": 256.88,
      "atr": 16.68,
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
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "第三代半导体",
        "融资融券",
        "创业板综",
        "华为概念",
        "存储芯片",
        "中证500",
        "深股通",
        "OLED"
      ],
      "tracking": {
        "entry_date": "2026-12-22",
        "entry_price": 205.88,
        "latest_price": 205.88,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（榜单无效/降级，不构成买入信号）",
      "market_regime": "grind",
      "action_downgraded": true,
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只））"
    }
  ],
  "all_candidates": [
    {
      "code": "688019",
      "name": "安集科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 225.43,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -5.27,
      "final_score": 4.5,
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
        "中芯概念",
        "股权激励",
        "中证500",
        "富时罗素",
        "百元股",
        "沪股通",
        "光刻机(胶)",
        "专精特新"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 202.89,
      "target_price": 272.0,
      "risk_reward": 2.07,
      "support": 187.2,
      "resistance": 272.0,
      "factor_actions": []
    },
    {
      "code": "688347",
      "name": "华虹宏力",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 170.8,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -5.59,
      "final_score": 4.3,
      "mix_pct": 92.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-22",
      "stop_loss": 153.72,
      "target_price": 240.44,
      "risk_reward": 4.08,
      "support": 170.6,
      "resistance": 234.75,
      "factor_actions": []
    },
    {
      "code": "300666",
      "name": "江丰电子",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 205.88,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -6.23,
      "final_score": 3.6,
      "mix_pct": 65.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "第三代半导体",
        "融资融券",
        "创业板综",
        "华为概念",
        "存储芯片",
        "中证500",
        "深股通",
        "OLED"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 185.29,
      "target_price": 262.5,
      "risk_reward": 2.75,
      "support": 170.18,
      "resistance": 256.88,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 62.86,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -8.31,
      "final_score": 3.5,
      "mix_pct": 61.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小米概念",
        "MLCC",
        "电池技术",
        "融资融券",
        "创业板综",
        "华为概念",
        "大盘股",
        "证金持股"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 56.57,
      "target_price": 70.99,
      "risk_reward": 1.29,
      "support": 62.02,
      "resistance": 85.5,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.31,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -0.03,
      "final_score": 3.3,
      "mix_pct": 53.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "光伏概念",
        "标准普尔",
        "数据中心",
        "融资融券",
        "上证380",
        "中证500",
        "特斯拉概念",
        "华为汽车"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 30.88,
      "target_price": 35.64,
      "risk_reward": 0.39,
      "support": 32.9,
      "resistance": 35.59,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 59.63,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 0.56,
      "final_score": 3.2,
      "mix_pct": 50.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "股权激励",
        "AI手机",
        "上证180",
        "AI眼镜",
        "沪股通",
        "DeepSeek概念",
        "深圳特区",
        "养老金"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 53.67,
      "target_price": 67.29,
      "risk_reward": 1.28,
      "support": 55.2,
      "resistance": 62.49,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 18.86,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -1.15,
      "final_score": 3.1,
      "mix_pct": 46.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "2026中报预增",
        "AH股",
        "富时罗素",
        "金融地产风格",
        "券商概念",
        "互联网金融",
        "深股通",
        "标准普尔"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 16.97,
      "target_price": 20.88,
      "risk_reward": 1.07,
      "support": 17.89,
      "resistance": 19.96,
      "factor_actions": []
    },
    {
      "code": "688322",
      "name": "奥比中光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 107.4,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -3.72,
      "final_score": 3.0,
      "mix_pct": 42.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "专精特新",
        "融资融券",
        "上证380",
        "生物识别",
        "3D打印",
        "中证500",
        "边缘计算",
        "3D摄像头"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 96.66,
      "target_price": 122.88,
      "risk_reward": 1.44,
      "support": 88.2,
      "resistance": 119.38,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.67,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -0.85,
      "final_score": 2.9,
      "mix_pct": 38.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "无人机",
        "标准普尔",
        "电池技术",
        "融资融券",
        "大盘股",
        "证金持股",
        "锂矿概念",
        "特斯拉概念"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 29.4,
      "target_price": 43.57,
      "risk_reward": 3.34,
      "support": 30.2,
      "resistance": 34.57,
      "factor_actions": []
    },
    {
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 527.98,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -4.54,
      "final_score": 2.8,
      "mix_pct": 34.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "光伏概念",
        "第三代半导体",
        "标准普尔",
        "电池技术",
        "融资融券",
        "大盘股",
        "华为概念",
        "华为海思"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 475.18,
      "target_price": 690.0,
      "risk_reward": 3.07,
      "support": 472.0,
      "resistance": 584.08,
      "factor_actions": []
    },
    {
      "code": "688332",
      "name": "中科蓝讯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 55.39,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -4.91,
      "final_score": 2.7,
      "mix_pct": 30.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-22",
      "stop_loss": 49.85,
      "target_price": 66.47,
      "risk_reward": 2.0,
      "support": 48.05,
      "resistance": 62.3,
      "factor_actions": []
    },
    {
      "code": "300033",
      "name": "同花顺",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 195.2,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -1.29,
      "final_score": 2.5,
      "mix_pct": 23.1,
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
        "创业板综",
        "大盘股",
        "证金持股",
        "ChatGPT概念",
        "行业龙头",
        "深股通",
        "券商概念"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 175.68,
      "target_price": 219.62,
      "risk_reward": 1.25,
      "support": 188.5,
      "resistance": 212.1,
      "factor_actions": []
    },
    {
      "code": "688147",
      "name": "微导纳米",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 54.6,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -10.23,
      "final_score": 2.4,
      "mix_pct": 19.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "光伏概念",
        "百元股",
        "先进封装",
        "沪股通",
        "OLED",
        "专精特新",
        "转债标的",
        "BC电池"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 49.14,
      "target_price": 55.36,
      "risk_reward": 0.14,
      "support": 43.22,
      "resistance": 75.0,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 42.93,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 0.96,
      "final_score": 2.4,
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
        "上证180",
        "标准普尔",
        "融资融券",
        "大盘股",
        "破净股",
        "HS300",
        "跨境支付",
        "茅指数"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 38.64,
      "target_price": 44.16,
      "risk_reward": 0.29,
      "support": 41.43,
      "resistance": 43.62,
      "factor_actions": []
    },
    {
      "code": "688372",
      "name": "伟测科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 86.0,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -5.67,
      "final_score": 2.3,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "小盘成长",
        "百元股",
        "小盘股",
        "算力概念",
        "沪股通",
        "专精特新",
        "QFII重仓",
        "融资融券"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 77.4,
      "target_price": 120.86,
      "risk_reward": 4.05,
      "support": 77.1,
      "resistance": 115.0,
      "factor_actions": []
    },
    {
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.97,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 0.83,
      "final_score": 2.1,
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
        "超级品牌",
        "上证180",
        "标准普尔",
        "消费风格",
        "融资融券",
        "大盘股",
        "证金持股",
        "乳业"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 30.57,
      "target_price": 35.01,
      "risk_reward": 0.31,
      "support": 31.55,
      "resistance": 35.01,
      "factor_actions": []
    },
    {
      "code": "688836",
      "name": "宇树科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 698.0,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -2.65,
      "final_score": 2.0,
      "mix_pct": 3.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-22",
      "stop_loss": 628.2,
      "target_price": 877.0,
      "risk_reward": 2.56,
      "support": 653.0,
      "resistance": 877.0,
      "factor_actions": []
    },
    {
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 93.7,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.74,
      "final_score": 2.0,
      "mix_pct": 3.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "股权激励",
        "超级品牌",
        "标准普尔",
        "数据中心",
        "消费风格",
        "液冷概念",
        "融资融券",
        "大盘股"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 84.33,
      "target_price": 96.6,
      "risk_reward": 0.31,
      "support": 90.08,
      "resistance": 96.6,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 24.99,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.63,
      "final_score": 2.0,
      "mix_pct": 3.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "光伏概念",
        "中特估",
        "标准普尔",
        "上证180",
        "车联网(车路云)",
        "数据中心",
        "大盘股",
        "融资融券"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 22.49,
      "target_price": 25.38,
      "risk_reward": 0.16,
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
      "close": 10.64,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.33,
      "final_score": 1.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "蚂蚁概念",
        "上证180",
        "标准普尔",
        "融资融券",
        "大盘股",
        "证金持股",
        "破净股",
        "HS300"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 9.58,
      "target_price": 10.89,
      "risk_reward": 0.23,
      "support": 10.03,
      "resistance": 10.79,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-23 01:10:11",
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
    "reason": "IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 6 天；本轮池内 0 只）",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 0,
    "board_status": "ok",
    "board_date": "2026-12-22",
    "board_expect_date": "2026-12-22",
    "board_update_time": "2026-12-22 00:26:48",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-23 01:10:11"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-22 00:26:48",
    "factor_into_pool_n": 20,
    "ima_pool_n": 0,
    "ima_data_date": "2026-12-17",
    "pool_total": 20,
    "price_snapshot_date": "2026-12-22"
  }
};