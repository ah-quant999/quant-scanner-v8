window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-06 01:44:11",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 24,
  "top_n": 3,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-12-06 00:31:20",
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
      "generated": "2026-12-06 00:31:20",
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
    "close": 12.19,
    "ma20": 12.14,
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
        "融资融券",
        "富时罗素",
        "大盘股",
        "MSCI中国",
        "标准普尔",
        "水产概念",
        "HS300",
        "猪肉概念"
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
        "因子榜": 7.0
      },
      "resonance": 1,
      "strength": 7.0,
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
      "final_score": 7.0,
      "mix_pct": 76.9,
      "buy_score": 7.0,
      "enter_date": "2026-12-04",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "换电概念",
        "机构重仓",
        "标准普尔",
        "特高压",
        "核能核电",
        "证金持股",
        "沪股通",
        "储能概念"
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
      "code": "300413",
      "name": "芒果超媒",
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
      "stop_loss": 23.22,
      "target_price": 38.88,
      "risk_reward": 5.07,
      "support": 25.36,
      "resistance": 38.88,
      "atr": 3.29,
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
      "industry": "互联网和相关服务",
      "concepts": [
        "文娱消费",
        "短剧互动游戏",
        "华为概念",
        "盲盒经济",
        "破增发价股",
        "央国企改革",
        "AI语料",
        "知识产权"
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
        "电商概念",
        "机器人概念",
        "特斯拉概念",
        "光刻机(胶)",
        "冷链物流",
        "区块链",
        "跨境支付",
        "大数据"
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
        "融资融券",
        "富时罗素",
        "大盘股",
        "MSCI中国",
        "标准普尔",
        "水产概念",
        "HS300",
        "猪肉概念"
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
        "因子榜": 7.0
      },
      "resonance": 1,
      "strength": 7.0,
      "final_score": 7.0,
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
        "换电概念",
        "机构重仓",
        "标准普尔",
        "特高压",
        "核能核电",
        "证金持股",
        "沪股通",
        "储能概念"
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
        "电商概念",
        "机器人概念",
        "特斯拉概念",
        "光刻机(胶)",
        "冷链物流",
        "区块链",
        "跨境支付",
        "大数据"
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
        "融资融券",
        "富时罗素",
        "大盘股",
        "MSCI中国",
        "标准普尔",
        "水产概念",
        "HS300",
        "猪肉概念"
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
      "final_score": 7.0,
      "mix_pct": 76.9,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "换电概念",
        "机构重仓",
        "标准普尔",
        "特高压",
        "核能核电",
        "证金持股",
        "沪股通",
        "储能概念"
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
        "文娱消费",
        "短剧互动游戏",
        "华为概念",
        "盲盒经济",
        "破增发价股",
        "央国企改革",
        "AI语料",
        "知识产权"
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
        "荣耀概念",
        "低价股",
        "融资融券",
        "标准普尔",
        "显示技术",
        "央国企改革",
        "小盘股",
        "玻璃基板"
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
        "专精特新",
        "节能环保",
        "机器人概念",
        "破增发价股",
        "新材料",
        "转债标的",
        "苹果概念",
        "无线充电"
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
      "code": "600885",
      "name": "宏发股份",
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
      "industry": "电气机械和器材制造业",
      "concepts": [
        "标准普尔",
        "沪股通",
        "一带一路",
        "数据中心",
        "养老金",
        "充电桩",
        "中盘股",
        "中盘成长"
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
        "机构重仓",
        "标准普尔",
        "证金持股",
        "沪股通",
        "中特估",
        "央国企改革",
        "上证180",
        "周期股"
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
        "机构重仓",
        "沪股通",
        "消费电子概念",
        "智能家居",
        "破增发价股",
        "中盘成长",
        "中盘股",
        "小米概念"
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
        "融资融券",
        "大盘股",
        "AIPC",
        "MSCI中国",
        "AI眼镜",
        "养老金",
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
        "融资融券",
        "富时罗素",
        "电商概念",
        "趋势股",
        "内贸流通",
        "上证380",
        "标准普尔",
        "小盘股"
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
        "融资融券",
        "新能源",
        "光伏概念",
        "电网概念",
        "小盘股",
        "小盘价值",
        "特高压",
        "深成500"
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
        "融资融券",
        "富时罗素",
        "电商概念",
        "内贸流通",
        "MSCI中国",
        "上证380",
        "标准普尔",
        "互联医疗"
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
        "融资融券",
        "举牌",
        "智能电网",
        "富时罗素",
        "机器人概念",
        "电网概念",
        "标准普尔",
        "央国企改革"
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
        "换电概念",
        "标准普尔",
        "特高压",
        "储能概念",
        "一带一路",
        "数据中心",
        "抽水蓄能",
        "电网概念"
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
        "机构重仓",
        "标准普尔",
        "快递概念",
        "沪股通",
        "一带一路",
        "中特估",
        "央国企改革",
        "区块链"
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
        "融资融券",
        "富时罗素",
        "电商概念",
        "内贸流通",
        "上证380",
        "医疗器械概念",
        "机构重仓",
        "破增发价股"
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
        "冰雪经济",
        "文娱消费",
        "算力概念",
        "DeepSeek概念",
        "智谱AI概念",
        "百度概念",
        "ChatGPT概念",
        "短剧互动游戏"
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
        "融资融券",
        "富时罗素",
        "磁悬浮概念",
        "稀土永磁",
        "新材料",
        "小盘股",
        "新能源车",
        "深股通"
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
        "融资融券",
        "富时罗素",
        "机器人概念",
        "上证380",
        "机构重仓",
        "标准普尔",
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
        "数字水印",
        "超跌股",
        "DeepSeek概念",
        "百度概念",
        "互联网服务",
        "IPO受益",
        "沪股通",
        "互联网金融"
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
        "标准普尔",
        "IPO受益",
        "证金持股",
        "沪股通",
        "参股新三板",
        "央国企改革",
        "融资融券",
        "富时罗素"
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
      "code": "601998",
      "name": "中信银行",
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
      "industry": "货币金融服务",
      "concepts": [
        "长期破净",
        "机构重仓",
        "标准普尔",
        "证金持股",
        "沪股通",
        "红利破净股",
        "中特估",
        "央国企改革"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 8.61,
      "target_price": 9.78,
      "risk_reward": 0.22,
      "support": 8.72,
      "resistance": 9.78,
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
        "长期破净",
        "标准普尔",
        "证金持股",
        "沪股通",
        "红利破净股",
        "一带一路",
        "中特估",
        "央国企改革"
      ],
      "enter_date": "2026-12-04",
      "stop_loss": 5.48,
      "target_price": 6.35,
      "risk_reward": 0.43,
      "support": 5.92,
      "resistance": 6.35,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-06 01:44:11",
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
    "assessed_at": "2026-12-06 01:44:11"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-12-04 00:35:25",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-12-04",
    "pool_total": 25,
    "price_snapshot_date": ""
  }
};