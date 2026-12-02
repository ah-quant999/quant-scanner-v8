window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-03 01:28:18",
  "crisis_score": 33.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-03 00:01:58",
    "degraded": false,
    "effective": {
      "jinzuan": -0.707,
      "chan": 0.245,
      "trend": 0.228,
      "jigou": 0.606
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 589,
      "chan": 841,
      "trend": 279,
      "jigou": 567
    },
    "consistent": {
      "jinzuan": false,
      "chan": true,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-03 00:01:58",
      "hit": 4,
      "n_snapshots": 121,
      "date_range": [
        "2026-06-06",
        "2026-12-01"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-02",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3653.22,
    "ma20": 3609.09,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-02",
    "pool_total": 8,
    "new_selected": 8,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-02",
    "source": "STOCK_QUOTE",
    "covered": 28,
    "total": 28,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [
    "元件",
    "电子化学品",
    "半导体",
    "通信设备",
    "其他电子",
    "金属新材料",
    "IT服务",
    "软件开发",
    "自动化设备",
    "军工电子",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "300433",
      "name": "蓝思科技",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 25.27,
      "close_date": "2026-12-02",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.6,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 22.74,
      "target_price": 37.72,
      "risk_reward": 4.93,
      "support": 21.69,
      "resistance": 29.59,
      "atr": 1.52,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.0
      },
      "resonance": 1,
      "strength": 4.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.0,
      "mix_pct": 100.0,
      "buy_score": 4.0,
      "enter_date": "2026-12-02",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "电子烟",
        "智能穿戴",
        "深证100R",
        "OLED",
        "智能家居",
        "柔性屏(折叠屏)",
        "苹果概念",
        "减速器"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 25.27,
        "latest_price": 25.27,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "300223",
      "name": "君正股份",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": 101.82,
      "close_date": "2026-12-02",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.46,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 91.64,
      "target_price": 151.0,
      "risk_reward": 4.83,
      "support": 79.65,
      "resistance": 120.18,
      "atr": 7.5,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 3.2
      },
      "resonance": 1,
      "strength": 3.2,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        }
      ],
      "final_score": 3.2,
      "mix_pct": 80.0,
      "buy_score": 3.2,
      "enter_date": "2026-12-02",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中盘股",
        "中证500",
        "智能穿戴",
        "存储芯片",
        "汽车芯片",
        "OLED",
        "机器视觉",
        "深成500"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 101.82,
        "latest_price": 101.82,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "002428",
      "name": "云南锗业",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": 75.55,
      "close_date": "2026-12-02",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 2.9,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 68.0,
      "target_price": 97.88,
      "risk_reward": 2.96,
      "support": 60.68,
      "resistance": 82.66,
      "atr": 4.69,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 2.8
      },
      "resonance": 1,
      "strength": 2.8,
      "sector_score": 2.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 15.64,
          "relative_5d": 15.64,
          "strong": true
        },
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "小金属",
          "pct_5d": 15.64,
          "relative_5d": 15.64,
          "strong": true
        },
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        }
      ],
      "final_score": 2.8,
      "mix_pct": 70.0,
      "buy_score": 2.8,
      "enter_date": "2026-12-02",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "中盘股",
        "第三代半导体",
        "通信技术",
        "深成500",
        "小金属概念",
        "昨日高振幅",
        "稀缺资源",
        "光伏概念"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 75.55,
        "latest_price": 75.55,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    }
  ],
  "consensus_stocks": [
    {
      "rank": 1,
      "code": "002261",
      "name": "拓维信息",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 30.7,
      "close_date": "2026-12-02",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 10.0,
      "stop_loss": 27.63,
      "target_price": 36.84,
      "risk_reward": 2.0,
      "support": 18.54,
      "resistance": 30.7,
      "atr": 1.98,
      "sources": [
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 90.0
      },
      "resonance": 1,
      "strength": 90.0,
      "final_score": 4.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-02",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 90；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "中盘股",
        "中证500",
        "网络游戏",
        "边缘计算",
        "深成500",
        "人工智能",
        "MSCI中国",
        "在线教育"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 30.7,
        "latest_price": 30.7,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 2,
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 25.27,
      "close_date": "2026-12-02",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.6,
      "stop_loss": 22.74,
      "target_price": 37.72,
      "risk_reward": 4.93,
      "support": 21.69,
      "resistance": 29.59,
      "atr": 1.52,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.0
      },
      "resonance": 1,
      "strength": 4.0,
      "final_score": 4.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-02",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "电子烟",
        "智能穿戴",
        "深证100R",
        "OLED",
        "智能家居",
        "柔性屏(折叠屏)",
        "苹果概念",
        "减速器"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 25.27,
        "latest_price": 25.27,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    },
    {
      "rank": 3,
      "code": "300287",
      "name": "飞利信",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 4.74,
      "close_date": "2026-12-02",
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
        "强势跟踪": 88.0
      },
      "resonance": 1,
      "strength": 88.0,
      "final_score": 3.33,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        }
      ],
      "enter_date": "2026-12-02",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 88；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "破增发价股",
        "边缘计算",
        "5G概念",
        "通信技术",
        "人工智能",
        "超清视频",
        "网络安全",
        "时空大数据"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
        "entry_price": 4.74,
        "latest_price": 4.74,
        "return_pct": 0.0,
        "hold_days": 1,
        "exit_type": "hold",
        "note": "今日新入选，自动开始跟踪"
      },
      "action": "买入",
      "market_regime": "panic"
    }
  ],
  "all_candidates": [
    {
      "code": "002261",
      "name": "拓维信息",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 30.7,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 4.0,
      "mix_pct": 100.0,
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
        "中盘股",
        "中证500",
        "网络游戏",
        "边缘计算",
        "深成500",
        "人工智能",
        "MSCI中国",
        "在线教育"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 27.63,
      "target_price": 36.84,
      "risk_reward": 2.0,
      "support": 18.54,
      "resistance": 30.7,
      "factor_actions": []
    },
    {
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 25.27,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 0.6,
      "final_score": 4.0,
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
        "电子烟",
        "智能穿戴",
        "深证100R",
        "OLED",
        "智能家居",
        "柔性屏(折叠屏)",
        "苹果概念",
        "减速器"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 22.74,
      "target_price": 37.72,
      "risk_reward": 4.93,
      "support": 21.69,
      "resistance": 29.59,
      "factor_actions": []
    },
    {
      "code": "300287",
      "name": "飞利信",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 4.74,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 3.33,
      "mix_pct": 83.3,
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
        "破增发价股",
        "边缘计算",
        "5G概念",
        "通信技术",
        "人工智能",
        "超清视频",
        "网络安全",
        "时空大数据"
      ],
      "enter_date": "2026-12-02",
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
      "close": 101.82,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 1.46,
      "final_score": 3.2,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中盘股",
        "中证500",
        "智能穿戴",
        "存储芯片",
        "汽车芯片",
        "OLED",
        "机器视觉",
        "深成500"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 91.64,
      "target_price": 151.0,
      "risk_reward": 4.83,
      "support": 79.65,
      "resistance": 120.18,
      "factor_actions": []
    },
    {
      "code": "002428",
      "name": "云南锗业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 75.55,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 2.9,
      "final_score": 2.8,
      "mix_pct": 70.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "中盘股",
        "第三代半导体",
        "通信技术",
        "深成500",
        "小金属概念",
        "昨日高振幅",
        "稀缺资源",
        "光伏概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 68.0,
      "target_price": 97.88,
      "risk_reward": 2.96,
      "support": 60.68,
      "resistance": 82.66,
      "factor_actions": []
    },
    {
      "code": "300115",
      "name": "长盈精密",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 28.1,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 0.72,
      "final_score": 2.8,
      "mix_pct": 70.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "电子烟",
        "中盘股",
        "中证500",
        "智能穿戴",
        "燃料电池概念",
        "柔性屏(折叠屏)",
        "苹果概念",
        "5G概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 25.29,
      "target_price": 32.08,
      "risk_reward": 1.42,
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
      "close": 27.25,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 0.33,
      "final_score": 2.8,
      "mix_pct": 70.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-02",
      "stop_loss": 24.53,
      "target_price": 36.59,
      "risk_reward": 3.43,
      "support": 24.09,
      "resistance": 31.72,
      "factor_actions": []
    },
    {
      "code": "605376",
      "name": "博迁新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 79.28,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 6.53,
      "final_score": 2.8,
      "mix_pct": 70.0,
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
        "小盘股",
        "超级电容",
        "百元股",
        "3D打印",
        "锂电池概念",
        "昨日高振幅",
        "MLCC"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 71.35,
      "target_price": 148.45,
      "risk_reward": 8.72,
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
      "close": 31.09,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": -3.0,
      "final_score": 2.8,
      "mix_pct": 70.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [],
      "enter_date": "2026-12-02",
      "stop_loss": 27.98,
      "target_price": 42.86,
      "risk_reward": 3.79,
      "support": 25.79,
      "resistance": 35.9,
      "factor_actions": []
    },
    {
      "code": "300224",
      "name": "正海磁材",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 12.82,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": -4.68,
      "final_score": 2.8,
      "mix_pct": 70.0,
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
        "小盘股",
        "深股通",
        "富时罗素",
        "磁悬浮概念",
        "人形机器人",
        "新能源车",
        "新材料"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 11.54,
      "target_price": 14.24,
      "risk_reward": 1.11,
      "support": 10.5,
      "resistance": 14.24,
      "factor_actions": []
    },
    {
      "code": "301666",
      "name": "大普微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 290.84,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 2.48,
      "final_score": 2.3,
      "mix_pct": 57.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "存储芯片",
        "专精特新",
        "大盘股",
        "次新股",
        "2026中报扭亏",
        "数据中心",
        "百元股",
        "抖音概念(字节概念)"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 261.76,
      "target_price": 434.53,
      "risk_reward": 4.94,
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
      "close": 566.4,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 0.41,
      "final_score": 2.1,
      "mix_pct": 52.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "深证100R",
        "存储芯片",
        "锂电池概念",
        "第三代半导体",
        "OLED",
        "深成500",
        "权重股",
        "东方财富热股"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 509.76,
      "target_price": 694.4,
      "risk_reward": 2.26,
      "support": 472.0,
      "resistance": 606.0,
      "factor_actions": []
    },
    {
      "code": "300666",
      "name": "江丰电子",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 228.55,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 1.83,
      "final_score": 2.0,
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
        "中盘股",
        "中证500",
        "存储芯片",
        "第三代半导体",
        "OLED",
        "深成500",
        "机构重仓",
        "新材料"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 205.7,
      "target_price": 262.7,
      "risk_reward": 1.49,
      "support": 170.18,
      "resistance": 236.34,
      "factor_actions": []
    },
    {
      "code": "300568",
      "name": "星源材质",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 13.18,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 5.95,
      "final_score": 1.8,
      "mix_pct": 45.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "小盘股",
        "破增发价股",
        "锂电池概念",
        "深成500",
        "电池技术",
        "新材料",
        "富时罗素",
        "AH股"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 11.86,
      "target_price": 17.7,
      "risk_reward": 3.43,
      "support": 9.39,
      "resistance": 14.1,
      "factor_actions": []
    },
    {
      "code": "001309",
      "name": "德明利",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 195.06,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 1.53,
      "final_score": 1.1,
      "mix_pct": 27.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "中证500",
        "存储芯片",
        "5G概念",
        "通信技术",
        "深成500",
        "东方财富热股",
        "大盘股",
        "MSCI中国"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 175.55,
      "target_price": 306.19,
      "risk_reward": 5.7,
      "support": 153.9,
      "resistance": 216.08,
      "factor_actions": []
    },
    {
      "code": "600887",
      "name": "伊利股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.03,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 0.55,
      "final_score": 1.1,
      "mix_pct": 27.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "食品制造业",
      "concepts": [
        "行业龙头",
        "破增发价股",
        "消费风格",
        "机构重仓",
        "大盘股",
        "MSCI中国",
        "超级品牌",
        "富时罗素"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 29.73,
      "target_price": 33.78,
      "risk_reward": 0.23,
      "support": 30.5,
      "resistance": 33.78,
      "factor_actions": []
    },
    {
      "code": "000716",
      "name": "黑芝麻",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 6.66,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 10.08,
      "final_score": 1.0,
      "mix_pct": 25.0,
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
        "储能概念",
        "西部大开发",
        "深股通",
        "融资融券",
        "电商概念",
        "网红经济",
        "央国企改革"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002026",
      "name": "山东威达",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.2,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 9.99,
      "final_score": 0.67,
      "mix_pct": 16.7,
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
        "工业母机",
        "储能概念",
        "创投",
        "深股通",
        "换电概念",
        "新能源车",
        "独角兽",
        "融资融券"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "601208",
      "name": "东材科技",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.07,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 2.57,
      "final_score": 0.2,
      "mix_pct": 5.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "中盘股",
        "燃料电池概念",
        "OLED",
        "苹果概念",
        "特高压",
        "5G概念",
        "通信技术",
        "6G概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 29.76,
      "target_price": 56.78,
      "risk_reward": 7.17,
      "support": 25.11,
      "resistance": 36.7,
      "factor_actions": []
    },
    {
      "code": "000938",
      "name": "紫光股份",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 26.67,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 5.83,
      "final_score": 0.1,
      "mix_pct": 2.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "行业龙头",
        "创投",
        "深证100R",
        "近期新高",
        "5G概念",
        "通信技术",
        "深成500",
        "题材股"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 24.0,
      "target_price": 39.35,
      "risk_reward": 4.75,
      "support": 20.93,
      "resistance": 27.1,
      "factor_actions": []
    },
    {
      "code": "600206",
      "name": "有研新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 44.93,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": -0.69,
      "final_score": 0.1,
      "mix_pct": 2.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "稀土永磁",
        "小盘股",
        "存储芯片",
        "新能源",
        "OLED",
        "尾气治理",
        "5G概念",
        "通信技术"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 40.44,
      "target_price": 54.25,
      "risk_reward": 2.07,
      "support": 35.29,
      "resistance": 48.0,
      "factor_actions": []
    },
    {
      "code": "300541",
      "name": "先进数通",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 11.34,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 0.0,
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
        "跨境支付",
        "数字货币",
        "ETC",
        "股权激励",
        "快手概念",
        "数据中心",
        "数据要素",
        "信创"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688636",
      "name": "智明达",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 27.0,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-02",
      "stop_loss": 24.3,
      "target_price": 32.4,
      "risk_reward": 2.0,
      "support": 14.62,
      "resistance": 27.0,
      "factor_actions": []
    },
    {
      "code": "688386",
      "name": "泛亚微透",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": 61.66,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 20.01,
      "final_score": 0.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "橡胶和塑料制品业",
      "concepts": [],
      "enter_date": "2026-12-02",
      "stop_loss": 55.49,
      "target_price": 66.5,
      "risk_reward": 0.78,
      "support": 36.2,
      "resistance": 66.5,
      "factor_actions": []
    },
    {
      "code": "300857",
      "name": "协创数据",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 149.86,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 4.05,
      "final_score": 0.0,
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
        "中证500",
        "存储芯片",
        "网络游戏",
        "通信技术",
        "深成500",
        "大盘股",
        "人工智能",
        "MSCI中国"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 134.87,
      "target_price": 278.6,
      "risk_reward": 8.59,
      "support": 115.0,
      "resistance": 168.39,
      "factor_actions": []
    },
    {
      "code": "301205",
      "name": "联特科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 146.7,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 1.88,
      "final_score": 0.0,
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
        "光通信模块",
        "小盘股",
        "深股通",
        "百元股",
        "通信技术",
        "创业板综",
        "深成500",
        "CPO概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 132.03,
      "target_price": 335.12,
      "risk_reward": 12.84,
      "support": 108.35,
      "resistance": 172.0,
      "factor_actions": []
    },
    {
      "code": "300136",
      "name": "信维通信",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 48.85,
      "close_date": "2026-12-02",
      "close_verified": true,
      "pct_chg": 8.56,
      "final_score": 0.0,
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
        "电子烟",
        "中盘股",
        "中证500",
        "智能穿戴",
        "无线充电",
        "柔性屏(折叠屏)",
        "苹果概念",
        "5G概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 43.97,
      "target_price": 62.42,
      "risk_reward": 2.78,
      "support": 34.33,
      "resistance": 52.3,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-03 01:28:18",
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
    "ima_data_date": "2026-12-02",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-03 01:28:18"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-02 00:09:14",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-02",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-02"
  }
};