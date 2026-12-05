window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-06 04:04:51",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-06 03:07:28",
    "degraded": false,
    "effective": {
      "jinzuan": -1.323,
      "chan": 0.13,
      "trend": -0.391,
      "jigou": 0.695
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 590,
      "chan": 877,
      "trend": 279,
      "jigou": 602
    },
    "consistent": {
      "jinzuan": false,
      "chan": false,
      "trend": true,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-12-06 03:07:28",
      "hit": 4,
      "n_snapshots": 124,
      "date_range": [
        "2026-06-06",
        "2026-12-04"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-12-04",
    "regime": "panic",
    "open": true,
    "ok": true,
    "reason": "ok",
    "note": "grind/panic=可开仓(正常推)；stabilize/rebound=历史回测≥3共振负期望，应观察/少推；ok=false 表示 regime 取数失败已按保守处置（regime=null、不推满仓）"
  },
  "index_trend_gate": {
    "triggered": false,
    "close": 3618.69,
    "ma20": 3605.35,
    "note": "指数趋势正常"
  },
  "ima_intake": {
    "data_date": "2026-12-04",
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
  "strong_sectors": [
    "软件开发",
    "白酒",
    "黑色家电",
    "计算机设备",
    "IT服务",
    "军工电子",
    "其他电子",
    "半导体",
    "通信设备",
    "电子化学品",
    "小金属",
    "贵金属"
  ],
  "stocks": [
    {
      "rank": 1,
      "code": "002311",
      "name": "海大集团",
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
      "stop_loss": 44.28,
      "target_price": 50.29,
      "risk_reward": 0.22,
      "support": 46.8,
      "resistance": 50.29,
      "atr": 1.22,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.3
      },
      "resonance": 1,
      "strength": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.3,
      "mix_pct": 100.0,
      "buy_score": 7.3,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "深成500",
        "MSCI中国",
        "大盘股",
        "深证100R",
        "HS300",
        "富时罗素",
        "融资融券",
        "深股通"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "code": "600406",
      "name": "国电南瑞",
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
      "stop_loss": 22.16,
      "target_price": 25.09,
      "risk_reward": 0.19,
      "support": 22.82,
      "resistance": 25.09,
      "atr": 0.48,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.1
      },
      "resonance": 1,
      "strength": 7.1,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 3.74,
          "relative_5d": 3.74,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "半导体",
          "pct_5d": 3.74,
          "relative_5d": 3.74,
          "strong": true
        }
      ],
      "final_score": 7.1,
      "mix_pct": 84.6,
      "buy_score": 7.1,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电网概念",
        "上证180",
        "国产芯片",
        "换电概念",
        "特高压",
        "行业龙头",
        "大盘股",
        "先进制造风格"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "stop_loss": 30.65,
      "target_price": 36.49,
      "risk_reward": 0.71,
      "support": 32.32,
      "resistance": 35.64,
      "atr": 1.06,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.0
      },
      "resonance": 1,
      "strength": 7.0,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 7.0,
      "mix_pct": 76.9,
      "buy_score": 7.0,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第3名）",
      "industry": "电气机械和器材制造业",
      "concepts": [
        "中盘成长",
        "特斯拉概念",
        "新能源车",
        "先进制造风格",
        "一带一路",
        "新材料",
        "QFII重仓",
        "上证380"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "code": "002889",
      "name": "东方嘉盛",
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
        "强势跟踪": 73.0
      },
      "resonance": 1,
      "strength": 73.0,
      "final_score": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 73；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "商务服务业",
      "concepts": [
        "人工智能",
        "电商概念",
        "光刻机(胶)",
        "海南自贸",
        "深圳特区",
        "冷链物流",
        "特斯拉概念",
        "一带一路"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "code": "002311",
      "name": "海大集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "stop_loss": 44.28,
      "target_price": 50.29,
      "risk_reward": 0.22,
      "support": 46.8,
      "resistance": 50.29,
      "atr": 1.22,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.3
      },
      "resonance": 1,
      "strength": 7.3,
      "final_score": 7.3,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "农副食品加工业",
      "concepts": [
        "深成500",
        "MSCI中国",
        "大盘股",
        "深证100R",
        "HS300",
        "富时罗素",
        "融资融券",
        "深股通"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_source": null,
      "close_verified": false,
      "pct_chg": null,
      "stop_loss": 22.16,
      "target_price": 25.09,
      "risk_reward": 0.19,
      "support": 22.82,
      "resistance": 25.09,
      "atr": 0.48,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 7.1
      },
      "resonance": 1,
      "strength": 7.1,
      "final_score": 7.1,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "半导体",
          "pct_5d": 3.74,
          "relative_5d": 3.74,
          "strong": true
        }
      ],
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电网概念",
        "上证180",
        "国产芯片",
        "换电概念",
        "特高压",
        "行业龙头",
        "大盘股",
        "先进制造风格"
      ],
      "tracking": {
        "entry_date": "2026-12-04",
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
      "code": "002889",
      "name": "东方嘉盛",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 7.3,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "商务服务业",
      "concepts": [
        "人工智能",
        "电商概念",
        "光刻机(胶)",
        "海南自贸",
        "深圳特区",
        "冷链物流",
        "特斯拉概念",
        "一带一路"
      ],
      "enter_date": "2026-12-04",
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
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 7.3,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "农副食品加工业",
      "concepts": [
        "深成500",
        "MSCI中国",
        "大盘股",
        "深证100R",
        "HS300",
        "富时罗素",
        "融资融券",
        "深股通"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 44.28,
      "target_price": 50.29,
      "risk_reward": 0.22,
      "support": 46.8,
      "resistance": 50.29,
      "factor_actions": []
    },
    {
      "code": "600406",
      "name": "国电南瑞",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 7.1,
      "mix_pct": 84.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电网概念",
        "上证180",
        "国产芯片",
        "换电概念",
        "特高压",
        "行业龙头",
        "大盘股",
        "先进制造风格"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 22.16,
      "target_price": 25.09,
      "risk_reward": 0.19,
      "support": 22.82,
      "resistance": 25.09,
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
      "final_score": 7.0,
      "mix_pct": 76.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "中盘成长",
        "特斯拉概念",
        "新能源车",
        "先进制造风格",
        "一带一路",
        "新材料",
        "QFII重仓",
        "上证380"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 30.65,
      "target_price": 36.49,
      "risk_reward": 0.71,
      "support": 32.32,
      "resistance": 35.64,
      "factor_actions": []
    },
    {
      "code": "300413",
      "name": "芒果超媒",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 7.0,
      "mix_pct": 76.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "互联网和相关服务",
      "concepts": [
        "在线教育",
        "华为概念",
        "AI语料",
        "独角兽",
        "多模态AI",
        "元宇宙概念",
        "人工智能",
        "央国企改革"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 23.22,
      "target_price": 38.88,
      "risk_reward": 5.07,
      "support": 25.36,
      "resistance": 38.88,
      "factor_actions": []
    },
    {
      "code": "000536",
      "name": "华映科技",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.97,
      "mix_pct": 75.0,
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
        "3D玻璃",
        "低价股",
        "华为概念",
        "荣耀概念",
        "小盘股",
        "显示技术",
        "玻璃基板",
        "柔性屏(折叠屏)"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "605488",
      "name": "福莱新材",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.9,
      "mix_pct": 69.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "橡胶和塑料制品业",
      "concepts": [
        "人形机器人",
        "华为概念",
        "节能环保",
        "转债标的",
        "降解塑料",
        "专精特新",
        "苹果概念",
        "一带一路"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 40.95,
      "target_price": 63.99,
      "risk_reward": 4.06,
      "support": 40.0,
      "resistance": 63.99,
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
      "final_score": 6.9,
      "mix_pct": 69.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "煤炭开采和洗选业",
      "concepts": [
        "中字头",
        "红利股",
        "上证180",
        "行业龙头",
        "大盘股",
        "央视50",
        "周期股",
        "上证50"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 44.69,
      "target_price": 53.0,
      "risk_reward": 0.67,
      "support": 47.9,
      "resistance": 53.0,
      "factor_actions": []
    },
    {
      "code": "688018",
      "name": "乐鑫科技",
      "market": "沪市",
      "board": "科创板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.8,
      "mix_pct": 61.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小米概念",
        "中盘成长",
        "国产芯片",
        "智能家居",
        "智能穿戴",
        "人工智能",
        "融资融券",
        "WiFi"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 136.81,
      "target_price": 183.85,
      "risk_reward": 2.09,
      "support": 130.0,
      "resistance": 183.85,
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
      "final_score": 6.8,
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
        "MLOps概念",
        "AI智能体",
        "一带一路",
        "深圳特区",
        "养老金",
        "MSCI中国",
        "DeepSeek概念",
        "上证180"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 50.06,
      "target_price": 67.29,
      "risk_reward": 2.1,
      "support": 55.26,
      "resistance": 66.7,
      "factor_actions": []
    },
    {
      "code": "603233",
      "name": "大参林",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.8,
      "mix_pct": 61.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "中证500",
        "电商概念",
        "转债标的",
        "上证380",
        "医药医疗风格",
        "小盘价值",
        "小盘股",
        "趋势股"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 19.79,
      "target_price": 22.16,
      "risk_reward": 0.08,
      "support": 19.76,
      "resistance": 22.16,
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
      "final_score": 6.6,
      "mix_pct": 46.2,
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
        "小盘价值",
        "深成500",
        "小盘股",
        "工业母机",
        "新能源",
        "融资融券",
        "特高压"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 17.43,
      "target_price": 20.93,
      "risk_reward": 0.81,
      "support": 17.45,
      "resistance": 20.39,
      "factor_actions": []
    },
    {
      "code": "603939",
      "name": "益丰药房",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.5,
      "mix_pct": 38.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "中证500",
        "电商概念",
        "转债标的",
        "医药医疗风格",
        "上证380",
        "MSCI中国",
        "互联医疗",
        "富时罗素"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 24.02,
      "target_price": 27.68,
      "risk_reward": 0.37,
      "support": 23.85,
      "resistance": 27.07,
      "factor_actions": []
    },
    {
      "code": "600312",
      "name": "平高电气",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.4,
      "mix_pct": 30.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "中证500",
        "电网概念",
        "充电桩",
        "一带一路",
        "小盘股",
        "举牌",
        "智能电网",
        "富时罗素"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 20.45,
      "target_price": 23.9,
      "risk_reward": 0.52,
      "support": 20.37,
      "resistance": 23.9,
      "factor_actions": []
    },
    {
      "code": "000400",
      "name": "许继电气",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.4,
      "mix_pct": 30.8,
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
        "换电概念",
        "深股通",
        "特高压",
        "氢能源",
        "一带一路",
        "无线充电",
        "智能电网"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 23.3,
      "target_price": 27.61,
      "risk_reward": 0.66,
      "support": 23.8,
      "resistance": 27.61,
      "factor_actions": []
    },
    {
      "code": "601598",
      "name": "中国外运",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.4,
      "mix_pct": 30.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "多式联运和运输代理业",
      "concepts": [
        "冷链物流",
        "中字头",
        "价值股",
        "红利股",
        "统一大市场",
        "中盘股",
        "一带一路",
        "融资融券"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 6.54,
      "target_price": 7.49,
      "risk_reward": 0.3,
      "support": 6.82,
      "resistance": 7.49,
      "factor_actions": []
    },
    {
      "code": "603883",
      "name": "老百姓",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.4,
      "mix_pct": 30.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "零售业",
      "concepts": [
        "电商概念",
        "上证380",
        "中药概念",
        "小盘价值",
        "小盘股",
        "医疗器械概念",
        "破增发价股",
        "富时罗素"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 13.41,
      "target_price": 15.38,
      "risk_reward": 0.32,
      "support": 13.85,
      "resistance": 15.38,
      "factor_actions": []
    },
    {
      "code": "300133",
      "name": "华策影视",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.3,
      "mix_pct": 23.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "广播、电视、电影和录音制作业",
      "concepts": [
        "DeepSeek概念",
        "AI语料",
        "谷子经济",
        "元宇宙概念",
        "冰雪经济",
        "短剧互动游戏",
        "创业板综",
        "AIGC概念"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 7.02,
      "target_price": 12.2,
      "risk_reward": 5.64,
      "support": 7.09,
      "resistance": 12.2,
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
      "final_score": 6.3,
      "mix_pct": 23.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "非金属矿物制品业",
      "concepts": [
        "人形机器人",
        "小盘股",
        "新材料",
        "创业板综",
        "富时罗素",
        "融资融券",
        "磁悬浮概念",
        "稀土永磁"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 10.75,
      "target_price": 14.24,
      "risk_reward": 1.92,
      "support": 10.5,
      "resistance": 14.24,
      "factor_actions": []
    },
    {
      "code": "603766",
      "name": "隆鑫通用",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.2,
      "mix_pct": 15.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "铁路、船舶、航空航天和其他运输设备制造业",
      "concepts": [
        "中证500",
        "上证380",
        "充电桩",
        "西部大开发",
        "机器人概念",
        "户外露营",
        "2025三季报预增",
        "地摊经济"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 14.5,
      "target_price": 16.66,
      "risk_reward": 0.34,
      "support": 15.27,
      "resistance": 16.66,
      "factor_actions": []
    },
    {
      "code": "600571",
      "name": "信雅达",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.0,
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
        "互联网服务",
        "数字货币",
        "DeepSeek概念",
        "超跌股",
        "人工智能",
        "数据安全",
        "移动支付",
        "长江三角"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600120",
      "name": "浙江东方",
      "market": "沪市",
      "board": "主板",
      "horizon": "短线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "其他金融业",
      "concepts": [
        "参股期货",
        "参股券商",
        "长江三角",
        "2026中报预增",
        "创投",
        "中芯概念",
        "小盘成长",
        "融资融券"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600019",
      "name": "宝钢股份",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": null,
      "close_date": null,
      "close_verified": false,
      "pct_chg": null,
      "final_score": 6.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "黑色金属冶炼和压延加工业",
      "concepts": [
        "特斯拉概念",
        "价值股",
        "红利股",
        "上证180",
        "行业龙头",
        "红利破净股",
        "大盘股",
        "参股银行"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 5.48,
      "target_price": 6.35,
      "risk_reward": 0.43,
      "support": 5.92,
      "resistance": 6.35,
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
      "final_score": 6.0,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "小米概念",
        "华为概念",
        "数字货币",
        "专精特新",
        "国产芯片",
        "智能家居",
        "智能穿戴",
        "胎压监测"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 33.15,
      "target_price": 45.42,
      "risk_reward": 2.33,
      "support": 29.12,
      "resistance": 45.42,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-06 04:04:51",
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
    "ima_data_date": "2026-12-04",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-06 04:04:51"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-04 03:10:41",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-04",
    "pool_total": 25,
    "price_snapshot_date": ""
  }
};