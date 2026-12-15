window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-15 21:10:16",
  "crisis_score": 34.9,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 2,
  "data_degraded": true,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-15 20:06:53",
    "degraded": false,
    "effective": {
      "jinzuan": -1.377,
      "chan": 0.027,
      "trend": -0.227,
      "jigou": 0.609
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 595,
      "chan": 933,
      "trend": 301,
      "jigou": 680
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-15 20:06:53",
      "hit": 4,
      "n_snapshots": 130,
      "date_range": [
        "2026-06-06",
        "2026-12-14"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": "⚠️ 数据降级：因子实验室（FACTOR_LAB.js）未达数据日（实际 data_date=2026-12-14） ⇒ 方案B 因子融合整体跳过。本结果为「降级放行」产物 —— 排序与信号有效，但上述环节未达最新口径。请对照产物内 factor_chain / signal_edge 元数据判断适用范围。",
  "market_regime": {
    "date": "2026-12-15",
    "regime": "rebound_diverge",
    "open": false,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": true,
    "close": 11.91,
    "ma20": 12.17,
    "note": "上证收盘<MA20且MA20向下 → 防守模式：推票减半（2026-11-21 主人令·该状态历史回测推票 T+20 -23%~-27.7%）"
  },
  "ima_intake": {
    "data_date": "2026-12-15",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-12-15",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
    "note": "价格唯一权威来源（当日有效快照）；未覆盖的票 close/pct_chg 为 null，不伪造 0.00%"
  },
  "strong_sectors": [],
  "stocks": [
    {
      "rank": 1,
      "code": "688158",
      "name": "优刻得",
      "market": "sh",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.12,
      "close_date": "2026-12-15",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.62,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 23.2,
      "target_price": 31.87,
      "risk_reward": 2.36,
      "support": 22.33,
      "resistance": 29.39,
      "atr": 1.57,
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
      "mix_pct": 100.0,
      "buy_score": 6.5,
      "enter_date": "2026-12-15",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "融资融券",
        "液冷概念",
        "智谱AI概念",
        "云计算",
        "边缘计算",
        "股权激励",
        "破发股",
        "DeepSeek概念"
      ],
      "tracking": {
        "entry_date": "2026-12-15",
        "entry_price": 26.12,
        "latest_price": 26.12,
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
      "code": "600885",
      "name": "宏发股份",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.59,
      "close_date": "2026-12-15",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 0.76,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 32.17,
      "target_price": 38.22,
      "risk_reward": 1.5,
      "support": null,
      "resistance": null,
      "atr": null,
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
      "mix_pct": 100.0,
      "buy_score": 6.5,
      "enter_date": "2026-12-15",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "融资融券",
        "新能源",
        "新材料",
        "上证380",
        "中证500",
        "养老金",
        "先进制造风格",
        "充电桩"
      ],
      "tracking": {
        "entry_date": "2026-12-15",
        "entry_price": 34.59,
        "latest_price": 34.59,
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
      "code": "605488",
      "name": "福莱新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 55.35,
      "close_date": "2026-12-15",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 10.0,
      "stop_loss": 46.58,
      "target_price": 63.99,
      "risk_reward": 2.37,
      "support": 40.0,
      "resistance": 59.72,
      "atr": 5.24,
      "sources": [
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 78.0
      },
      "resonance": 1,
      "strength": 78.0,
      "final_score": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-15",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 78；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "橡胶和塑料制品业",
      "concepts": [
        "转债标的",
        "苹果概念",
        "机器人概念",
        "新材料",
        "一带一路",
        "昨日高振幅",
        "AI手机",
        "沪股通"
      ],
      "tracking": {
        "entry_date": "2026-12-15",
        "entry_price": 55.35,
        "latest_price": 55.35,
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
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.12,
      "close_date": "2026-12-15",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.62,
      "stop_loss": 23.2,
      "target_price": 31.87,
      "risk_reward": 2.36,
      "support": 22.33,
      "resistance": 29.39,
      "atr": 1.57,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 6.5
      },
      "resonance": 1,
      "strength": 6.5,
      "final_score": 6.5,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-15",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "互联网和相关服务",
      "concepts": [
        "融资融券",
        "液冷概念",
        "智谱AI概念",
        "云计算",
        "边缘计算",
        "股权激励",
        "破发股",
        "DeepSeek概念"
      ],
      "tracking": {
        "entry_date": "2026-12-15",
        "entry_price": 26.12,
        "latest_price": 26.12,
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
      "code": "605488",
      "name": "福莱新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 55.35,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 6.5,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "橡胶和塑料制品业",
      "concepts": [
        "转债标的",
        "苹果概念",
        "机器人概念",
        "新材料",
        "一带一路",
        "昨日高振幅",
        "AI手机",
        "沪股通"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 46.58,
      "target_price": 63.99,
      "risk_reward": 2.37,
      "support": 40.0,
      "resistance": 59.72,
      "factor_actions": []
    },
    {
      "code": "688158",
      "name": "优刻得",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 26.12,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -1.62,
      "final_score": 6.5,
      "mix_pct": 100.0,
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
        "液冷概念",
        "智谱AI概念",
        "云计算",
        "边缘计算",
        "股权激励",
        "破发股",
        "DeepSeek概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 23.2,
      "target_price": 31.87,
      "risk_reward": 2.36,
      "support": 22.33,
      "resistance": 29.39,
      "factor_actions": []
    },
    {
      "code": "600885",
      "name": "宏发股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 34.59,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.76,
      "final_score": 6.5,
      "mix_pct": 100.0,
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
        "新能源",
        "新材料",
        "上证380",
        "中证500",
        "养老金",
        "先进制造风格",
        "充电桩"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300408",
      "name": "三环集团",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 66.79,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.24,
      "final_score": 6.4,
      "mix_pct": 90.9,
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
        "MLCC",
        "AH股",
        "大盘成长",
        "光纤概念",
        "通信技术",
        "深成500"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688036",
      "name": "传音控股",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 57.58,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.96,
      "final_score": 6.3,
      "mix_pct": 81.8,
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
        "上证180",
        "AI智能体",
        "AI手机",
        "AIPC",
        "MSCI中国",
        "深圳特区",
        "MLOps概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 52.14,
      "target_price": 67.29,
      "risk_reward": 1.62,
      "support": 55.2,
      "resistance": 66.65,
      "factor_actions": []
    },
    {
      "code": "000776",
      "name": "广发证券",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 19.2,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.36,
      "final_score": 6.3,
      "mix_pct": 81.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "融资融券",
        "证金持股",
        "金融地产风格",
        "富时罗素",
        "大盘股",
        "MSCI中国",
        "深股通",
        "券商概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002031",
      "name": "巨轮智能",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 5.1,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 9.91,
      "final_score": 6.28,
      "mix_pct": 80.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "融资融券",
        "机器人概念",
        "冷链物流",
        "减速器",
        "人工智能",
        "工业母机",
        "核能核电",
        "深股通"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002364",
      "name": "中恒电气",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 26.0,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 9.98,
      "final_score": 6.28,
      "mix_pct": 80.0,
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
        "高压快充",
        "边缘计算",
        "电网概念",
        "碳交易",
        "人工智能",
        "充电桩"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300007",
      "name": "汉威科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.06,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 4.35,
      "final_score": 6.1,
      "mix_pct": 63.6,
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
        "机器人概念",
        "创投",
        "胎压监测",
        "区块链",
        "元宇宙概念",
        "数字货币",
        "国产芯片"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300613",
      "name": "富瀚微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 80.9,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 1.71,
      "final_score": 6.0,
      "mix_pct": 54.5,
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
        "转债标的",
        "人工智能",
        "创业板综",
        "深股通",
        "鸿蒙概念",
        "半导体概念",
        "安防概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002466",
      "name": "天齐锂业",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 32.54,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.31,
      "final_score": 6.0,
      "mix_pct": 54.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "锂矿概念",
        "融资融券",
        "新材料",
        "动力电池回收",
        "AH股",
        "锂电池概念",
        "2026一季报预增",
        "深成500"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000572",
      "name": "海马汽车",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 3.41,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 10.0,
      "final_score": 5.99,
      "mix_pct": 53.3,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "汽车制造业",
      "concepts": [
        "融资融券",
        "无人驾驶",
        "氢能源",
        "车联网(车路云)",
        "充电桩",
        "深股通",
        "破增发价股",
        "汽车整车"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 50.78,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.33,
      "final_score": 5.9,
      "mix_pct": 45.5,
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
        "富时罗素",
        "MSCI中国",
        "深股通",
        "水产概念",
        "猪肉概念",
        "标准普尔"
      ],
      "enter_date": "2026-12-15",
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
      "close": 19.67,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 2.02,
      "final_score": 5.8,
      "mix_pct": 36.4,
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
        "氢能源",
        "央国企改革",
        "富时罗素",
        "深股通",
        "中证500",
        "汽车整车"
      ],
      "enter_date": "2026-12-15",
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
      "close": 49.91,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.58,
      "final_score": 5.7,
      "mix_pct": 27.3,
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
        "行业龙头",
        "中字头",
        "AH股",
        "权重股",
        "煤化工概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 25.24,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.16,
      "final_score": 5.7,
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
        "新能源",
        "PPP模式",
        "中特估",
        "半导体概念",
        "电网概念",
        "行业龙头",
        "国产芯片"
      ],
      "enter_date": "2026-12-15",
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
      "close": 6.92,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 0.0,
      "final_score": 5.6,
      "mix_pct": 18.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "通用设备制造业",
      "concepts": [
        "机器人概念",
        "2026一季报预增",
        "一带一路",
        "沪股通",
        "换电概念",
        "专精特新"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 6.18,
      "target_price": 7.8,
      "risk_reward": 1.35,
      "support": 6.1,
      "resistance": 7.47,
      "factor_actions": []
    },
    {
      "code": "688233",
      "name": "神工股份",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 59.33,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 2.54,
      "final_score": 5.6,
      "mix_pct": 18.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "688826",
      "name": "频准激光",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": 575.58,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.78,
      "final_score": 5.6,
      "mix_pct": 18.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "",
      "concepts": [],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "002576",
      "name": "通达动力",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 14.67,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 9.97,
      "final_score": 5.55,
      "mix_pct": 13.3,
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
        "发电机概念",
        "破发股",
        "新能源车",
        "风能"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300133",
      "name": "华策影视",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 7.77,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.26,
      "final_score": 5.5,
      "mix_pct": 9.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "融资融券",
        "AIGC概念",
        "智谱AI概念",
        "大数据",
        "谷子经济",
        "体育产业",
        "元宇宙概念",
        "影视概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": 6.97,
      "target_price": 7.76,
      "risk_reward": 0.03,
      "support": 7.09,
      "resistance": 8.84,
      "factor_actions": []
    },
    {
      "code": "600999",
      "name": "招商证券",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 15.33,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.65,
      "final_score": 5.5,
      "mix_pct": 9.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "资本市场服务",
      "concepts": [
        "融资融券",
        "AH股",
        "科创板做市商",
        "券商概念",
        "沪股通",
        "HS300",
        "2026中报预增",
        "大盘股"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300014",
      "name": "亿纬锂能",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 40.92,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.12,
      "final_score": 5.5,
      "mix_pct": 9.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "锂矿概念",
        "融资融券",
        "机器人概念",
        "胎压监测",
        "破增发价股",
        "钠离子电池",
        "茅指数",
        "锂电池概念"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "603135",
      "name": "中重科技",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 8.93,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 9.97,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "专用设备制造业",
      "concepts": [
        "融资融券",
        "机器人概念",
        "新型工业化",
        "沪股通",
        "破发股",
        "2026中报预增"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "605555",
      "name": "德昌股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": 11.96,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 10.03,
      "final_score": 5.4,
      "mix_pct": 0.0,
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
        "无人驾驶",
        "特斯拉概念",
        "机器人概念",
        "2026中报预减",
        "新能源车",
        "人形机器人",
        "沪股通",
        "破发股"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "003816",
      "name": "中国广核",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.89,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": 1.88,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "融资融券",
        "转债标的",
        "央国企改革",
        "富时罗素",
        "大盘股",
        "中特估",
        "核能核电",
        "深股通"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600803",
      "name": "新奥股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 21.42,
      "close_date": "2026-12-15",
      "close_verified": true,
      "pct_chg": -0.05,
      "final_score": 5.4,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "燃气生产和供应业",
      "concepts": [
        "融资融券",
        "中盘价值",
        "氢能源",
        "新能源",
        "上证180",
        "富时罗素",
        "雄安新区",
        "MSCI中国"
      ],
      "enter_date": "2026-12-15",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-15 21:10:16",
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
    "reason": "候选源与因子榜正常",
    "ima_data_date": "2026-12-15",
    "ima_pool_total": 8,
    "board_status": "ok",
    "board_date": "2026-12-15",
    "board_expect_date": "2026-12-14",
    "board_update_time": "2026-12-15 20:15:22",
    "board_reason": "因子榜有效",
    "assessed_at": "2026-12-15 21:10:16"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-15 20:15:22",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-15",
    "pool_total": 27,
    "price_snapshot_date": "2026-12-15"
  }
};