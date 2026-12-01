window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-02 01:59:44",
  "crisis_score": 34.3,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 28,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-02 01:04:03",
    "degraded": false,
    "effective": {
      "jinzuan": -0.629,
      "chan": 0.285,
      "trend": 0.306,
      "jigou": 0.631
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 589,
      "chan": 836,
      "trend": 279,
      "jigou": 562
    },
    "consistent": {
      "jinzuan": false,
      "chan": true,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-02 01:04:03",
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
  "degrade_note": null,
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
    "close": 3674.49,
    "ma20": 3606.84,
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
    "金属新材料",
    "电子化学品",
    "半导体",
    "小金属",
    "IT服务",
    "其他电子",
    "软件开发",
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
      "stop_loss": 79.2,
      "target_price": 114.42,
      "risk_reward": 3.0,
      "support": 76.78,
      "resistance": 113.5,
      "atr": 6.1,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.1
      },
      "resonance": 1,
      "strength": 8.1,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 10.31,
          "relative_5d": 10.31,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 10.31,
          "relative_5d": 10.31,
          "strong": true
        }
      ],
      "final_score": 8.1,
      "mix_pct": 100.0,
      "buy_score": 8.1,
      "enter_date": "2026-12-01",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "无人驾驶",
        "机器视觉",
        "上证380",
        "虚拟现实",
        "汽车芯片",
        "MSCI中国",
        "消费电子概念",
        "安防概念"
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
      "stop_loss": 23.44,
      "target_price": 39.0,
      "risk_reward": 4.98,
      "support": 21.69,
      "resistance": 29.59,
      "atr": 1.53,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.5
      },
      "resonance": 1,
      "strength": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 6.5,
      "mix_pct": 50.0,
      "buy_score": 6.5,
      "enter_date": "2026-12-01",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "柔性屏(折叠屏)",
        "蓝宝石",
        "减速器",
        "特斯拉概念",
        "充电桩",
        "虚拟现实",
        "智能家居",
        "小米汽车"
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
      "final_score": 8.1,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 10.22,
          "relative_5d": 10.22,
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
        "融资融券",
        "超跌股",
        "专精特新",
        "机器人概念",
        "创业板综",
        "稀土永磁",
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
      "stop_loss": 79.2,
      "target_price": 114.42,
      "risk_reward": 3.0,
      "support": 76.78,
      "resistance": 113.5,
      "atr": 6.1,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 8.1
      },
      "resonance": 1,
      "strength": 8.1,
      "final_score": 8.1,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 10.31,
          "relative_5d": 10.31,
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
        "无人驾驶",
        "机器视觉",
        "上证380",
        "虚拟现实",
        "汽车芯片",
        "MSCI中国",
        "消费电子概念",
        "安防概念"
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
      "final_score": 8.1,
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
        "融资融券",
        "超跌股",
        "专精特新",
        "机器人概念",
        "创业板综",
        "稀土永磁",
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
      "final_score": 8.1,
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
        "无人驾驶",
        "机器视觉",
        "上证380",
        "虚拟现实",
        "汽车芯片",
        "MSCI中国",
        "消费电子概念",
        "安防概念"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 79.2,
      "target_price": 114.42,
      "risk_reward": 3.0,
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
      "final_score": 7.3,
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
        "创业板综",
        "破增发价股",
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
      "final_score": 6.5,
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
        "柔性屏(折叠屏)",
        "蓝宝石",
        "减速器",
        "特斯拉概念",
        "充电桩",
        "虚拟现实",
        "智能家居",
        "小米汽车"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 23.44,
      "target_price": 39.0,
      "risk_reward": 4.98,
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
      "final_score": 6.1,
      "mix_pct": 37.5,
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
        "小盘股",
        "最近多板",
        "OLED",
        "毫米波概念",
        "2026中报预增",
        "昨日涨停_含一字",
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
      "final_score": 5.9,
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
        "融资融券",
        "PPP模式",
        "光伏概念",
        "破净股",
        "央国企改革",
        "节能环保",
        "海南自贸",
        "富时罗素"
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
      "final_score": 5.7,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "光通信模块",
        "第三代半导体",
        "光伏概念",
        "昨日高振幅",
        "西部大开发",
        "富时罗素",
        "2026中报预增",
        "商业航天"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 67.63,
      "target_price": 101.75,
      "risk_reward": 3.54,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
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
      "stop_loss": 235.82,
      "target_price": 397.7,
      "risk_reward": 5.18,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "柔性屏(折叠屏)",
        "储能概念",
        "5G概念",
        "减速器",
        "特斯拉概念",
        "虚拟现实",
        "养老金",
        "铜缆高速连接"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 26.3,
      "target_price": 32.08,
      "risk_reward": 0.98,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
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
      "stop_loss": 24.32,
      "target_price": 36.59,
      "risk_reward": 3.54,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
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
      "stop_loss": 468.0,
      "target_price": 879.88,
      "risk_reward": 6.92,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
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
        "新材料",
        "超级电容",
        "专精特新",
        "基金重仓",
        "3D打印",
        "锂电池概念",
        "沪股通"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 64.04,
      "target_price": 150.02,
      "risk_reward": 11.09,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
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
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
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
      "final_score": 5.7,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "批发业",
      "concepts": [
        "内贸流通",
        "互联网金融",
        "创投",
        "标准普尔",
        "第三代半导体",
        "新能源车",
        "深圳特区",
        "华为昇腾"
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
      "code": "300255",
      "name": "常山药业",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 18.58,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 4.38,
      "final_score": 5.7,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "医药制造业",
      "concepts": [
        "融资融券",
        "化妆品概念",
        "特色药",
        "肝素概念",
        "深成500",
        "MSCI中国",
        "新消费",
        "雄安新区"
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
      "final_score": 5.7,
      "mix_pct": 25.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "融资融券",
        "新材料",
        "新能源车",
        "创业板综",
        "磁悬浮概念",
        "稀土永磁",
        "小盘股",
        "富时罗素"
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
      "final_score": 5.6,
      "mix_pct": 21.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "基金重仓",
        "机器视觉",
        "存储芯片",
        "汽车芯片",
        "MSCI中国",
        "OLED",
        "创业板综",
        "消费电子概念"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 92.94,
      "target_price": 151.0,
      "risk_reward": 4.62,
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
      "final_score": 5.5,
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
        "融资融券",
        "风能",
        "绿色电力",
        "2026中报预减",
        "光伏概念",
        "化债(AMC)概念",
        "央国企改革",
        "破发股"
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
      "final_score": 5.4,
      "mix_pct": 15.6,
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
        "数据中心",
        "存储芯片",
        "创业板综",
        "2026一季报扭亏",
        "次新股",
        "百度概念",
        "抖音概念(字节概念)"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 258.21,
      "target_price": 479.0,
      "risk_reward": 6.7,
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
      "final_score": 5.3,
      "mix_pct": 12.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "基金重仓",
        "高带宽内存",
        "最近多板",
        "光刻机(胶)",
        "权重股",
        "标准普尔",
        "第三代半导体",
        "存储芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 522.11,
      "target_price": 699.79,
      "risk_reward": 2.06,
      "support": 472.0,
      "resistance": 606.0,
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
      "final_score": 5.1,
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
        "稀土永磁",
        "小盘股",
        "创投",
        "标准普尔",
        "新能源车",
        "消费电子概念",
        "富时罗素",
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
      "code": "300563",
      "name": "神宇股份",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 24.6,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 5.1,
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
        "融资融券",
        "专精特新",
        "医疗器械概念",
        "军工",
        "创业板综",
        "WiFi",
        "通信技术",
        "数字经济"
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
      "final_score": 5.1,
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
        "融资融券",
        "电商概念",
        "储能概念",
        "养老概念",
        "央国企改革",
        "网红经济",
        "西部大开发",
        "农业种植"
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
      "code": "300568",
      "name": "星源材质",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 12.44,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 11.17,
      "final_score": 5.1,
      "mix_pct": 6.2,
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
        "新能源车",
        "刀片电池",
        "深圳特区",
        "锂电池概念",
        "创业板综",
        "富时罗素",
        "破增发价股"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 10.07,
      "target_price": 17.7,
      "risk_reward": 5.82,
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
      "final_score": 5.0,
      "mix_pct": 3.1,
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
        "半导体概念",
        "沪股通",
        "小盘股",
        "中芯概念",
        "存储芯片"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 32.4,
      "target_price": 60.59,
      "risk_reward": 6.83,
      "support": 25.75,
      "resistance": 36.67,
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
      "final_score": 4.9,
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
      "code": "300285",
      "name": "国瓷材料",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 41.16,
      "close_date": "2026-12-01",
      "close_verified": true,
      "pct_chg": 0.41,
      "final_score": 4.9,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "化学原料和化学制品制造业",
      "concepts": [
        "蓝宝石",
        "节能环保",
        "最近多板",
        "新能源车",
        "创业板综",
        "富时罗素",
        "商业航天",
        "QFII重仓"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 36.89,
      "target_price": 75.4,
      "risk_reward": 8.39,
      "support": 31.81,
      "resistance": 44.15,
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
      "final_score": 4.9,
      "mix_pct": 0.0,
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
        "专精特新",
        "光伏概念",
        "TOPCon电池",
        "半导体概念",
        "OLED",
        "沪股通",
        "最近多板"
      ],
      "enter_date": "2026-12-01",
      "stop_loss": 56.34,
      "target_price": 126.5,
      "risk_reward": 10.21,
      "support": 43.22,
      "resistance": 67.5,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-02 01:59:44",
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
    "reason": "候选源正常",
    "ima_data_date": "2026-12-01",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-02 01:59:44"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-01 01:10:07",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-01",
    "pool_total": 28,
    "price_snapshot_date": "2026-12-01"
  }
};