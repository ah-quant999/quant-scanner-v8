window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-22 20:59:05",
  "crisis_score": 39.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 20,
  "top_n": 3,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-22 19:46:44",
    "degraded": false,
    "effective": {
      "jinzuan": -1.606,
      "chan": -0.13,
      "trend": -0.457,
      "jigou": 0.465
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
      "generated": "2026-12-22 19:46:44",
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
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-21） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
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
    "电机",
    "消费电子",
    "软件开发",
    "医疗服务",
    "计算机设备",
    "通信设备",
    "金属新材料",
    "通用设备",
    "半导体",
    "军工电子",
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
        "OLED",
        "MSCI中国",
        "存储芯片",
        "上证380",
        "中盘成长",
        "中芯概念",
        "百元股",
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
      "mix_pct": 92.0,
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 2.56,
          "relative_5d": 3.43,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 2.56,
          "relative_5d": 3.43,
          "strong": true
        }
      ],
      "final_score": 3.6,
      "mix_pct": 64.0,
      "buy_score": 3.6,
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "科技风格",
        "融资融券",
        "创业成份",
        "新材料",
        "基金重仓",
        "第三代半导体",
        "国产芯片",
        "中盘成长"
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
        "OLED",
        "MSCI中国",
        "存储芯片",
        "上证380",
        "中盘成长",
        "中芯概念",
        "百元股",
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 2.56,
          "relative_5d": 3.43,
          "strong": true
        }
      ],
      "enter_date": "2026-12-22",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "科技风格",
        "融资融券",
        "创业成份",
        "新材料",
        "基金重仓",
        "第三代半导体",
        "国产芯片",
        "中盘成长"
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
      "action_downgrade_reason": "榜单有效度降级（IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只））"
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
        "OLED",
        "MSCI中国",
        "存储芯片",
        "上证380",
        "中盘成长",
        "中芯概念",
        "百元股",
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
      "mix_pct": 92.0,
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
      "mix_pct": 64.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "科技风格",
        "融资融券",
        "创业成份",
        "新材料",
        "基金重仓",
        "第三代半导体",
        "国产芯片",
        "中盘成长"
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
      "mix_pct": 60.0,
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
        "AH股",
        "科技风格",
        "证金持股",
        "融资融券",
        "创业成份",
        "HS300",
        "新材料"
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
      "mix_pct": 52.0,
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
        "沪股通",
        "新材料",
        "MSCI中国",
        "新能源",
        "特斯拉概念",
        "光伏概念",
        "QFII重仓"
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
      "mix_pct": 48.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "AI手机",
        "MSCI中国",
        "AIPC",
        "一带一路",
        "DeepSeek概念",
        "MLOps概念",
        "AI智能体",
        "股权激励"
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
      "mix_pct": 44.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "机构重仓",
        "周期股",
        "MSCI中国",
        "互联网金融",
        "AH股",
        "券商概念",
        "证金持股",
        "深证100R"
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
      "mix_pct": 40.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "3D打印",
        "元宇宙概念",
        "融资融券",
        "沪股通",
        "机器视觉",
        "生物识别",
        "专精特新",
        "2025三季报扭亏"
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
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 527.98,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -4.54,
      "final_score": 2.9,
      "mix_pct": 36.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "科技风格",
        "光刻机(胶)",
        "融资融券",
        "HS300",
        "华为海思",
        "MSCI中国",
        "大盘成长",
        "电池技术"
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
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.67,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -0.85,
      "final_score": 2.8,
      "mix_pct": 32.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "AH股",
        "证金持股",
        "2026一季报预增",
        "锂矿概念",
        "融资融券",
        "HS300",
        "新材料",
        "MSCI中国"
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
      "code": "688332",
      "name": "中科蓝讯",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 55.39,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -4.91,
      "final_score": 2.8,
      "mix_pct": 32.0,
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
      "final_score": 2.6,
      "mix_pct": 24.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "其他金融业",
      "concepts": [
        "大数据",
        "科技风格",
        "证金持股",
        "长江三角",
        "融资融券",
        "创业成份",
        "HS300",
        "MSCI中国"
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
      "final_score": 2.5,
      "mix_pct": 20.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "TOPCon电池",
        "OLED",
        "存储芯片",
        "半导体概念",
        "BC电池",
        "中盘成长",
        "先进封装",
        "百元股"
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
      "code": "688372",
      "name": "伟测科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 86.0,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": -5.67,
      "final_score": 2.4,
      "mix_pct": 16.0,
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
        "算力概念",
        "半导体概念",
        "百元股",
        "小盘股",
        "QFII重仓",
        "专精特新",
        "汽车芯片"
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
      "mix_pct": 16.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "AH股",
        "价值股",
        "深圳特区",
        "融资融券",
        "金融地产风格",
        "沪股通",
        "上证180",
        "HS300"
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
      "code": "601088",
      "name": "中国神华",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 51.08,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.85,
      "final_score": 2.3,
      "mix_pct": 12.0,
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
        "红利股",
        "证金持股",
        "融资融券",
        "稀缺资源",
        "沪股通",
        "上证180",
        "HS300"
      ],
      "enter_date": "2026-12-22",
      "stop_loss": 45.97,
      "target_price": 53.0,
      "risk_reward": 0.38,
      "support": 48.71,
      "resistance": 53.0,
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
      "final_score": 2.1,
      "mix_pct": 4.0,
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
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 24.99,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.63,
      "final_score": 2.1,
      "mix_pct": 4.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "IGBT概念",
        "证金持股",
        "量子科技",
        "抽水蓄能",
        "特高压",
        "融资融券",
        "电网概念",
        "沪股通"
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
      "mix_pct": 4.0,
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
        "证金持股",
        "乳业",
        "融资融券",
        "沪股通",
        "上证180",
        "HS300",
        "MSCI中国"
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
      "code": "600000",
      "name": "浦发银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 10.64,
      "close_date": "2026-12-22",
      "close_verified": true,
      "pct_chg": 1.33,
      "final_score": 2.0,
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
        "长期破净",
        "证金持股",
        "长江三角",
        "蚂蚁概念",
        "融资融券",
        "金融地产风格",
        "沪股通",
        "上证180"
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
    "update_time": "2026-12-22 20:59:04",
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
    "status": "degraded",
    "reason": "IMA 强势跟踪源陈旧（读到 data_date=2026-12-17，滞后 5 天；本轮池内 0 只）",
    "ima_data_date": "2026-12-17",
    "ima_pool_total": 0,
    "board_status": "ok",
    "board_date": "2026-12-22",
    "board_expect_date": "2026-12-21",
    "board_update_time": "2026-12-22 19:56:33",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-22 20:59:05"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-22 19:56:33",
    "factor_into_pool_n": 20,
    "ima_pool_n": 0,
    "ima_data_date": "2026-12-17",
    "pool_total": 20,
    "price_snapshot_date": "2026-12-22"
  }
};