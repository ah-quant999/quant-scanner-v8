window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-01 21:42:59",
  "crisis_score": 34.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 28,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-01 20:37:29",
    "degraded": false,
    "effective": {
      "jinzuan": -0.56,
      "chan": 0.231,
      "trend": 0.375,
      "jigou": 0.523
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 589,
      "chan": 828,
      "trend": 279,
      "jigou": 554
    },
    "consistent": {
      "jinzuan": false,
      "chan": true,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-01 20:37:29",
      "hit": 4,
      "n_snapshots": 120,
      "date_range": [
        "2026-06-06",
        "2026-11-30"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-11-30） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-01",
    "regime": "rebound_diverge",
    "open": false,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 12.16,
    "ma20": 12.08,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-01",
    "pool_total": 8,
    "new_selected": 8,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-01",
    "source": "STOCK_QUOTE",
    "covered": 28,
    "total": 28,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "元件",
    "通信设备",
    "半导体",
    "电子化学品",
    "IT服务",
    "自动化设备",
    "消费电子",
    "通用设备",
    "其他电子",
    "军工电子",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "688213",
      "name": "思特威",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 84.36,
      "close_date": "2026-12-01",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.14,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 75.92,
      "target_price": 114.42,
      "risk_reward": 3.56,
      "support": 76.78,
      "resistance": 113.5,
      "atr": 6.17,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.2
      },
      "resonance": 1,
      "strength": 8.2,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 14.21,
          "relative_5d": 14.21,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 14.21,
          "relative_5d": 14.21,
          "strong": true
        }
      ],
      "final_score": 8.2,
      "mix_pct": 100.0,
      "buy_score": 8.2,
      "enter_date": "2026-12-01",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "半导体概念",
        "医疗器械概念",
        "机器人概念",
        "中证500",
        "AI芯片",
        "中盘股",
        "无人机",
        "汽车芯片"
      ],
      "tracking": {
        "entry_date": "2026-12-01",
        "entry_price": 84.36,
        "latest_price": 84.36,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    },
    {
      "rank": 2,
      "code": "300433",
      "name": "蓝思科技",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 25.12,
      "close_date": "2026-12-01",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -3.53,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 22.61,
      "target_price": 38.8,
      "risk_reward": 5.45,
      "support": 21.69,
      "resistance": 29.59,
      "atr": 1.55,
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
      "mix_pct": 46.2,
      "buy_score": 6.1,
      "enter_date": "2026-12-01",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "深成500",
        "创业成份",
        "荣耀概念",
        "3D玻璃",
        "人形机器人",
        "机器人概念",
        "柔性屏(折叠屏)",
        "玻璃基板"
      ],
      "tracking": {
        "entry_date": "2026-12-01",
        "entry_price": 25.12,
        "latest_price": 25.12,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "301141",
      "name": "中科磁业",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 38.1,
      "close_date": "2026-12-01",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 20.0,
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
        "强势跟踪": 86.0
      },
      "resonance": 1,
      "strength": 86.0,
      "final_score": 8.2,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 5.42,
          "relative_5d": 5.42,
          "strong": true
        }
      ],
      "enter_date": "2026-12-01",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 86；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "专精特新",
        "稀土永磁",
        "机器人概念",
        "融资融券",
        "创业板综",
        "超跌股",
        "深股通"
      ],
      "tracking": {
        "entry_date": "2026-12-01",
        "entry_price": 38.1,
        "latest_price": 38.1,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    },
    {
      "rank": 2,
      "code": "688213",
      "name": "思特威",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 84.36,
      "close_date": "2026-12-01",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -4.14,
      "stop_loss": 75.92,
      "target_price": 114.42,
      "risk_reward": 3.56,
      "support": 76.78,
      "resistance": 113.5,
      "atr": 6.17,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.2
      },
      "resonance": 1,
      "strength": 8.2,
      "final_score": 8.2,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 14.21,
          "relative_5d": 14.21,
          "strong": true
        }
      ],
      "enter_date": "2026-12-01",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "半导体概念",
        "医疗器械概念",
        "机器人概念",
        "中证500",
        "AI芯片",
        "中盘股",
        "无人机",
        "汽车芯片"
      ],
      "tracking": {
        "entry_date": "2026-12-01",
        "entry_price": 84.36,
        "latest_price": 84.36,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "观察（市场企稳/反弹，历史回测负期望）",
      "market_regime": "rebound_diverge"
    }
  ],
  "all_candidates": [
    {
      "code": "301141",
      "name": "中科磁业",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 38.1,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 8.2,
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
        "专精特新",
        "稀土永磁",
        "机器人概念",
        "融资融券",
        "创业板综",
        "超跌股",
        "深股通"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688213",
      "name": "思特威",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 84.36,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -4.14,
      "final_score": 8.2,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "半导体概念",
        "医疗器械概念",
        "机器人概念",
        "中证500",
        "AI芯片",
        "中盘股",
        "无人机",
        "汽车芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 75.92,
      "target_price": 114.42,
      "risk_reward": 3.56,
      "support": 76.78,
      "resistance": 113.5,
      "factor_actions": []
    },
    {
      "code": "300984",
      "name": "金沃股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 37.52,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 19.99,
      "final_score": 7.22,
      "mix_pct": 75.0,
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
        "破增发价股",
        "创业板综",
        "深股通"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 25.12,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -3.53,
      "final_score": 6.1,
      "mix_pct": 46.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "深成500",
        "创业成份",
        "荣耀概念",
        "3D玻璃",
        "人形机器人",
        "机器人概念",
        "柔性屏(折叠屏)",
        "玻璃基板"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 22.61,
      "target_price": 38.8,
      "risk_reward": 5.45,
      "support": 21.69,
      "resistance": 29.59,
      "factor_actions": []
    },
    {
      "code": "603629",
      "name": "利通电子",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 68.89,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 0.44,
      "final_score": 5.7,
      "mix_pct": 35.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "金属制品业",
      "concepts": [
        "昨日连板_含一字",
        "云计算",
        "东方财富热股",
        "2026中报预增",
        "百元股",
        "昨日涨停",
        "国产芯片",
        "昨日连板"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000544",
      "name": "中原环保",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 7.29,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 9.96,
      "final_score": 5.52,
      "mix_pct": 31.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "水的生产和供应业",
      "concepts": [
        "富时罗素",
        "垃圾分类",
        "破净股",
        "参股银行",
        "融资融券",
        "海南自贸",
        "深股通",
        "PPP模式"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002428",
      "name": "云南锗业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 73.42,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -2.29,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "深成500",
        "通信技术",
        "西部大开发",
        "半导体概念",
        "光通信模块",
        "2026中报预增",
        "中盘股",
        "小金属概念"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 66.08,
      "target_price": 100.99,
      "risk_reward": 3.76,
      "support": 60.68,
      "resistance": 82.66,
      "factor_actions": []
    },
    {
      "code": "688835",
      "name": "高凯技术",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 291.0,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 11.06,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-01",
      "stop_loss": 261.9,
      "target_price": 397.7,
      "risk_reward": 3.67,
      "support": 204.0,
      "resistance": 318.8,
      "factor_actions": []
    },
    {
      "code": "300115",
      "name": "长盈精密",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 27.9,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -4.52,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "深成500",
        "通信技术",
        "创业成份",
        "养老金",
        "人形机器人",
        "机器人概念",
        "柔性屏(折叠屏)",
        "中证500"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 25.11,
      "target_price": 32.08,
      "risk_reward": 1.5,
      "support": 20.92,
      "resistance": 32.08,
      "factor_actions": []
    },
    {
      "code": "688180",
      "name": "君实生物",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 27.16,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 0.52,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-01",
      "stop_loss": 24.44,
      "target_price": 36.59,
      "risk_reward": 3.47,
      "support": 24.09,
      "resistance": 31.72,
      "factor_actions": []
    },
    {
      "code": "688826",
      "name": "频准激光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 566.01,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 8.85,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-01",
      "stop_loss": 509.41,
      "target_price": 879.88,
      "risk_reward": 5.55,
      "support": 424.26,
      "resistance": 698.88,
      "factor_actions": []
    },
    {
      "code": "605376",
      "name": "博迁新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 74.42,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 4.6,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "小金属概念",
        "专精特新",
        "新材料",
        "基金重仓",
        "小盘成长",
        "沪股通",
        "MLCC",
        "百元股"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 66.98,
      "target_price": 149.22,
      "risk_reward": 10.05,
      "support": 57.4,
      "resistance": 85.23,
      "factor_actions": []
    },
    {
      "code": "688336",
      "name": "三生国健",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 32.05,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 7.12,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-01",
      "stop_loss": 28.84,
      "target_price": 42.86,
      "risk_reward": 3.37,
      "support": 25.79,
      "resistance": 35.9,
      "factor_actions": []
    },
    {
      "code": "000062",
      "name": "深圳华强",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.56,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 6.52,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "批发业",
      "concepts": [
        "深成500",
        "标准普尔",
        "半导体概念",
        "华为海思",
        "2026中报预增",
        "中证500",
        "电商概念",
        "中盘股"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300224",
      "name": "正海磁材",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 13.45,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 2.2,
      "final_score": 5.3,
      "mix_pct": 25.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "新材料",
        "稀土永磁",
        "人形机器人",
        "新能源车",
        "创业板综",
        "融资融券",
        "深股通",
        "磁悬浮概念"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300223",
      "name": "君正股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 100.36,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -2.82,
      "final_score": 5.2,
      "mix_pct": 23.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "深成500",
        "创业成份",
        "半导体概念",
        "机器人概念",
        "2026中报预增",
        "中证500",
        "中盘股",
        "汽车芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 90.32,
      "target_price": 151.0,
      "risk_reward": 5.05,
      "support": 79.65,
      "resistance": 120.18,
      "factor_actions": []
    },
    {
      "code": "000993",
      "name": "闽东电力",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 12.67,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 9.98,
      "final_score": 5.03,
      "mix_pct": 18.8,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "绿色电力",
        "破发股",
        "啤酒概念",
        "化债(AMC)概念",
        "2026中报预减",
        "新能源",
        "风能",
        "融资融券"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "301666",
      "name": "大普微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 283.8,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -1.08,
      "final_score": 4.9,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "半导体概念",
        "DeepSeek概念",
        "数据中心",
        "次新股",
        "百度概念",
        "百元股",
        "创业板综",
        "国产芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 255.42,
      "target_price": 470.0,
      "risk_reward": 6.56,
      "support": 221.0,
      "resistance": 346.1,
      "factor_actions": []
    },
    {
      "code": "002371",
      "name": "北方华创",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 564.08,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -2.77,
      "final_score": 4.8,
      "mix_pct": 12.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "深成500",
        "标准普尔",
        "宁组合",
        "半导体概念",
        "华为海思",
        "东方财富热股",
        "高带宽内存",
        "茅指数"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 507.67,
      "target_price": 698.0,
      "risk_reward": 2.37,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "300568",
      "name": "星源材质",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 12.44,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 11.17,
      "final_score": 4.7,
      "mix_pct": 10.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "深成500",
        "半导体概念",
        "DeepSeek概念",
        "机器人概念",
        "电池技术",
        "股权激励",
        "新材料",
        "新能源车"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 11.2,
      "target_price": 17.7,
      "risk_reward": 4.23,
      "support": 9.39,
      "resistance": 13.76,
      "factor_actions": []
    },
    {
      "code": "688432",
      "name": "有研硅",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 35.31,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -1.92,
      "final_score": 4.6,
      "mix_pct": 7.7,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "半导体概念",
        "沪股通",
        "中芯概念",
        "融资融券",
        "小盘股",
        "存储芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 31.78,
      "target_price": 60.59,
      "risk_reward": 7.16,
      "support": 25.75,
      "resistance": 36.75,
      "factor_actions": []
    },
    {
      "code": "600366",
      "name": "宁波韵升",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 10.23,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 4.54,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "标准普尔",
        "人形机器人",
        "机器人概念",
        "2026中报预增",
        "低空经济",
        "小金属概念",
        "股权激励",
        "新材料"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300563",
      "name": "神宇股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 24.6,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 4.54,
      "mix_pct": 6.2,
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
        "专精特新",
        "通信技术",
        "医疗器械概念",
        "军工",
        "WiFi",
        "融资融券",
        "虚拟现实",
        "创业板综"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000716",
      "name": "黑芝麻",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.05,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 4.54,
      "mix_pct": 6.2,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "食品制造业",
      "concepts": [
        "粮食概念",
        "西部大开发",
        "储能概念",
        "网红经济",
        "乡村振兴",
        "养老概念",
        "农业种植",
        "2026中报预增"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300285",
      "name": "国瓷材料",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 41.16,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 0.41,
      "final_score": 4.5,
      "mix_pct": 5.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "深成500",
        "创业成份",
        "中证500",
        "中盘股",
        "电池技术",
        "新材料",
        "新能源车",
        "中盘成长"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 37.04,
      "target_price": 75.4,
      "risk_reward": 8.32,
      "support": 31.81,
      "resistance": 44.44,
      "factor_actions": []
    },
    {
      "code": "688147",
      "name": "微导纳米",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 58.94,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": -5.85,
      "final_score": 4.5,
      "mix_pct": 5.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "专精特新",
        "TOPCon电池",
        "先进封装",
        "半导体概念",
        "沪股通",
        "百元股",
        "OLED",
        "中盘成长"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 53.05,
      "target_price": 125.0,
      "risk_reward": 11.21,
      "support": 43.22,
      "resistance": 67.5,
      "factor_actions": []
    },
    {
      "code": "920505",
      "name": "九菱科技",
      "market": "北交所",
      "board": "北交所",
      "horizon": "短线",
      "close": 28.28,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 29.96,
      "final_score": 4.3,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-01",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.85,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 1.26,
      "final_score": 4.3,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "标准普尔",
        "西部大开发",
        "趋势股",
        "消费风格",
        "茅指数",
        "味蕾经济",
        "HS300",
        "机构重仓"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 29.57,
      "target_price": 33.78,
      "risk_reward": 0.28,
      "support": 30.5,
      "resistance": 33.78,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-01 21:42:58",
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
    "status": "ok",
    "reason": "候选源正常",
    "ima_data_date": "2026-12-01",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-01 21:42:59"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-01 20:46:05",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-01",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-01"
  }
};