window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-03 05:12:32",
  "crisis_score": 33.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-03 04:15:04",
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
      "generated": "2026-12-03 04:15:04",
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
    "date": null,
    "source": null,
    "covered": 0,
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
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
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
        "蓝宝石",
        "创业板综",
        "小米概念",
        "消费电子概念",
        "小米汽车",
        "减速器",
        "深成500",
        "充电桩"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "300223",
      "name": "君正股份",
      "market": "sz",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 90.32,
      "target_price": 151.0,
      "risk_reward": 5.05,
      "support": 79.65,
      "resistance": 120.18,
      "atr": 7.75,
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
        "创业板综",
        "中盘股",
        "消费电子概念",
        "深成500",
        "机器人概念",
        "超清视频",
        "国产芯片",
        "存储芯片"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "002428",
      "name": "云南锗业",
      "market": "sz",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 66.08,
      "target_price": 100.99,
      "risk_reward": 3.76,
      "support": 60.68,
      "resistance": 82.66,
      "atr": 4.74,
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
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        },
        {
          "name": "小金属",
          "pct_5d": 15.64,
          "relative_5d": 15.64,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 23.36,
          "relative_5d": 23.36,
          "strong": true
        },
        {
          "name": "小金属",
          "pct_5d": 15.64,
          "relative_5d": 15.64,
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
        "光通信模块",
        "昨日高振幅",
        "中盘股",
        "第三代半导体",
        "深成500",
        "商业航天",
        "融资融券",
        "光纤概念"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "002261",
      "name": "拓维信息",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "stop_loss": 25.12,
      "target_price": 33.49,
      "risk_reward": 2.0,
      "support": 18.54,
      "resistance": 27.91,
      "atr": 1.83,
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
        "昨日高振幅",
        "中盘股",
        "深成500",
        "机器人概念",
        "边缘计算",
        "车联网(车路云)",
        "液冷概念",
        "网络游戏"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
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
        "蓝宝石",
        "创业板综",
        "小米概念",
        "消费电子概念",
        "小米汽车",
        "减速器",
        "深成500",
        "充电桩"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "300287",
      "name": "飞利信",
      "market": "深市",
      "board": "创业板",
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
        "食品安全",
        "创业板综",
        "超清视频",
        "国产芯片",
        "边缘计算",
        "数据中心",
        "军工",
        "数据要素"
      ],
      "tracking": {
        "entry_date": "2026-12-02",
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
      "code": "002261",
      "name": "拓维信息",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "昨日高振幅",
        "中盘股",
        "深成500",
        "机器人概念",
        "边缘计算",
        "车联网(车路云)",
        "液冷概念",
        "网络游戏"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 25.12,
      "target_price": 33.49,
      "risk_reward": 2.0,
      "support": 18.54,
      "resistance": 27.91,
      "factor_actions": []
    },
    {
      "code": "300433",
      "name": "蓝思科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "蓝宝石",
        "创业板综",
        "小米概念",
        "消费电子概念",
        "小米汽车",
        "减速器",
        "深成500",
        "充电桩"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 22.61,
      "target_price": 38.8,
      "risk_reward": 5.45,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "食品安全",
        "创业板综",
        "超清视频",
        "国产芯片",
        "边缘计算",
        "数据中心",
        "军工",
        "数据要素"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "中盘股",
        "消费电子概念",
        "深成500",
        "机器人概念",
        "超清视频",
        "国产芯片",
        "存储芯片"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 90.32,
      "target_price": 151.0,
      "risk_reward": 5.05,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "光通信模块",
        "昨日高振幅",
        "中盘股",
        "第三代半导体",
        "深成500",
        "商业航天",
        "融资融券",
        "光纤概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 66.08,
      "target_price": 100.99,
      "risk_reward": 3.76,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "小米概念",
        "中盘股",
        "储能概念",
        "消费电子概念",
        "减速器",
        "燃料电池概念",
        "深成500"
      ],
      "enter_date": "2026-12-02",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
      "stop_loss": 24.44,
      "target_price": 36.59,
      "risk_reward": 3.47,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "小盘成长",
        "昨日高振幅",
        "小盘股",
        "超级电容",
        "融资融券",
        "小金属概念",
        "新材料",
        "MLCC"
      ],
      "enter_date": "2026-12-02",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
      "stop_loss": 28.84,
      "target_price": 42.86,
      "risk_reward": 3.37,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "小盘股",
        "融资融券",
        "新材料",
        "新能源车",
        "富时罗素",
        "人形机器人",
        "磁悬浮概念"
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
      "code": "301666",
      "name": "大普微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "抖音概念(字节概念)",
        "创业板综",
        "国产芯片",
        "存储芯片",
        "数据中心",
        "科技风格",
        "2026一季报扭亏",
        "融资融券"
      ],
      "enter_date": "2026-12-02",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "标准普尔",
        "昨日高振幅",
        "第三代半导体",
        "深成500",
        "最近多板",
        "国产芯片",
        "存储芯片",
        "权重股"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 507.67,
      "target_price": 698.0,
      "risk_reward": 2.37,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "中盘股",
        "第三代半导体",
        "深成500",
        "国产芯片",
        "存储芯片",
        "科技风格",
        "机构重仓"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 202.0,
      "target_price": 262.7,
      "risk_reward": 1.7,
      "support": 154.08,
      "resistance": 236.34,
      "factor_actions": []
    },
    {
      "code": "300568",
      "name": "星源材质",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "深成500",
        "机器人概念",
        "股权激励",
        "深圳特区",
        "小盘股",
        "融资融券",
        "DeepSeek概念"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 11.2,
      "target_price": 17.7,
      "risk_reward": 4.23,
      "support": 9.39,
      "resistance": 13.76,
      "factor_actions": []
    },
    {
      "code": "600206",
      "name": "有研新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 1.3,
      "mix_pct": 32.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "标准普尔",
        "昨日高振幅",
        "最近多板",
        "国产芯片",
        "2025三季报预增",
        "存储芯片",
        "尾气治理",
        "OLED"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 40.72,
      "target_price": 54.25,
      "risk_reward": 1.99,
      "support": 31.77,
      "resistance": 48.0,
      "factor_actions": []
    },
    {
      "code": "001309",
      "name": "德明利",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "深成500",
        "国产芯片",
        "存储芯片",
        "科技风格",
        "2026一季报扭亏",
        "昨日高换手",
        "AIPC",
        "融资融券"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 172.91,
      "target_price": 312.03,
      "risk_reward": 6.24,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "标准普尔",
        "趋势股",
        "新零售",
        "婴童概念",
        "大盘价值",
        "央视50",
        "机构重仓",
        "HS300"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 29.57,
      "target_price": 33.78,
      "risk_reward": 0.28,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "储能概念",
        "融资融券",
        "网红经济",
        "乡村振兴",
        "西部大开发",
        "电商概念",
        "央国企改革",
        "粮食概念"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "小米概念",
        "储能概念",
        "换电概念",
        "融资融券",
        "新能源车",
        "充电桩",
        "机器人概念",
        "创投"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "昨日高振幅",
        "中盘股",
        "燃料电池概念",
        "股权激励",
        "PCB",
        "苹果概念",
        "OLED",
        "融资融券"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 29.02,
      "target_price": 56.78,
      "risk_reward": 7.61,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "标准普尔",
        "昨日高振幅",
        "趋势股",
        "深成500",
        "昨日炸板",
        "最近多板",
        "题材股",
        "国产芯片"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 22.68,
      "target_price": 39.55,
      "risk_reward": 5.69,
      "support": 20.93,
      "resistance": 26.44,
      "factor_actions": []
    },
    {
      "code": "300541",
      "name": "先进数通",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "抖音概念(字节概念)",
        "数据安全",
        "无人驾驶",
        "创业板综",
        "ETC",
        "蚂蚁概念",
        "股权激励",
        "数据中心"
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
      "stop_loss": 20.25,
      "target_price": 23.77,
      "risk_reward": 0.56,
      "support": 14.62,
      "resistance": 23.77,
      "factor_actions": []
    },
    {
      "code": "688386",
      "name": "泛亚微透",
      "market": "沪市",
      "board": "科创板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
      "stop_loss": 46.24,
      "target_price": 66.5,
      "risk_reward": 2.94,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "昨日高振幅",
        "小米概念",
        "AI智能体",
        "深成500",
        "EDR概念",
        "AI应用"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 129.62,
      "target_price": 278.6,
      "risk_reward": 9.34,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "小盘成长",
        "通信技术",
        "创业板综",
        "小盘股",
        "融资融券",
        "深成500",
        "最近多板"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 129.6,
      "target_price": 335.12,
      "risk_reward": 13.27,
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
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
        "创业板综",
        "中盘股",
        "消费电子概念",
        "深成500",
        "机器人概念",
        "特斯拉概念",
        "卫星互联网",
        "无线充电"
      ],
      "enter_date": "2026-12-02",
      "stop_loss": 40.5,
      "target_price": 62.42,
      "risk_reward": 3.87,
      "support": 34.33,
      "resistance": 52.3,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-03 05:12:32",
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
    "assessed_at": "2026-12-03 05:12:32"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-02 04:22:31",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-02",
    "pool_total": 28,
    "price_snapshot_date": ""
  }
};