window.FINAL_RECOMMEND_DATA = {
  "update_time": "2026-12-01 00:42:13",
  "crisis_score": 34.5,
  "crisis_high": false,
  "crisis_note": "逆势龙头已于 2026-10-11 下架，不再并入最终推荐",
  "total_candidates": 27,
  "top_n": 2,
  "data_degraded": false,
  "signal_edge": {
    "source": "backtest_expectancy@2026-11-30 23:41:50",
    "degraded": false,
    "effective": {
      "jinzuan": -0.451,
      "chan": 0.291,
      "trend": 0.484,
      "jigou": 0.561
    },
    "hardcoded_default": {
      "jinzuan": -0.522,
      "chan": 0.155,
      "trend": 0.339,
      "jigou": 0.449
    },
    "n_on10": {
      "jinzuan": 589,
      "chan": 824,
      "trend": 279,
      "jigou": 550
    },
    "consistent": {
      "jinzuan": false,
      "chan": true,
      "trend": false,
      "jigou": false
    },
    "loaded": {
      "generated": "2026-11-30 23:41:50",
      "hit": 4,
      "n_snapshots": 119,
      "date_range": [
        "2026-06-06",
        "2026-11-27"
      ]
    },
    "alpha_select": {
      "enabled": true,
      "skipped_no_positive_edge": 0
    }
  },
  "degrade_note": null,
  "market_regime": {
    "date": "2026-11-30",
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
    "data_date": "2026-11-30",
    "pool_total": 8,
    "new_selected": 7,
    "rule": "first_selected==data_date（当日新入选）⇒ 入池独立源（展示+候选池）；2026-11-21 主人令：参与 Top3 竞位——高手票按同量纲映射分与因子榜统一排序（V8_IMA_COMPETE=1），进最终推荐仍须先入因子榜池",
    "note": "09-18 walk-forward 曾测「高手跟踪」作四量加分项边际 −1.76pp（n=13、回放口径、四量池上下文）——与本处「IMA 自身信号真实流」非同口径同场景，如实并列不隐瞒；回退开关 V8_IMA_INTAKE=0"
  },
  "price_source": {
    "date": "2026-11-30",
    "source": "STOCK_QUOTE",
    "covered": 27,
    "total": 27,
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
      "code": "600036",
      "name": "招商银行",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 41.99,
      "close_date": "2026-11-30",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": -1.39,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 37.79,
      "target_price": 44.16,
      "risk_reward": 0.52,
      "support": 41.73,
      "resistance": 44.16,
      "atr": 0.83,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.8
      },
      "resonance": 1,
      "strength": 4.8,
      "sector_score": 0.0,
      "sector_hits": [],
      "sector_fund": [],
      "final_score": 4.8,
      "mix_pct": 100.0,
      "buy_score": 4.8,
      "enter_date": "2026-11-30",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第1名）",
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "上证50",
        "茅指数",
        "大盘股",
        "标准普尔",
        "AH股",
        "HS300",
        "上证180"
      ],
      "tracking": {
        "entry_date": "2026-11-30",
        "entry_price": 41.99,
        "latest_price": 41.99,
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
      "code": "603799",
      "name": "华友钴业",
      "market": "sh",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.14,
      "close_date": "2026-11-30",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 1.41,
      "limit_up": false,
      "limit_up_note": null,
      "stop_loss": 29.83,
      "target_price": 39.93,
      "risk_reward": 2.05,
      "support": 28.28,
      "resistance": 34.26,
      "atr": 1.56,
      "sources": [
        "因子榜"
      ],
      "source_scores": {
        "因子榜": 4.5
      },
      "resonance": 1,
      "strength": 4.5,
      "sector_score": 1.0,
      "sector_hits": [
        {
          "name": "小金属",
          "pct_5d": 5.42,
          "relative_5d": 5.42,
          "strong": true
        }
      ],
      "sector_fund": [
        {
          "name": "小金属",
          "pct_5d": 5.42,
          "relative_5d": 5.42,
          "strong": true
        }
      ],
      "final_score": 4.5,
      "mix_pct": 86.4,
      "buy_score": 4.5,
      "enter_date": "2026-11-30",
      "signals": [
        "因子榜入选"
      ],
      "_60m_resonance": false,
      "reason": "因子积分榜入选（第2名）",
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "新能源车",
        "QFII重仓",
        "锂矿概念",
        "融资融券",
        "动力电池回收",
        "MSCI中国",
        "固态电池",
        "富时罗素"
      ],
      "tracking": {
        "entry_date": "2026-11-30",
        "entry_price": 33.14,
        "latest_price": 33.14,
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
      "code": "300339",
      "name": "润和软件",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 41.63,
      "close_date": "2026-11-30",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 20.01,
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "atr": null,
      "sources": [
        "动量共识",
        "强势跟踪"
      ],
      "source_scores": {
        "强势跟踪": 80.0,
        "动量共识": 0.3
      },
      "resonance": 2,
      "strength": 80.3,
      "final_score": 3.04,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-11-30",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振",
        "动量共识"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 80；高手强势股跟踪池共振（IMA 状态有效）；动量共识筛选共振（无未来函数版）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电网概念",
        "物联网",
        "创投",
        "边缘计算",
        "AI智能体",
        "深股通",
        "华为欧拉",
        "阿里概念"
      ],
      "tracking": {
        "entry_date": "2026-11-30",
        "entry_price": 41.63,
        "latest_price": 41.63,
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
      "code": "300556",
      "name": "丝路视觉",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 25.16,
      "close_date": "2026-11-30",
      "close_source": "STOCK_QUOTE",
      "close_verified": true,
      "pct_chg": 19.98,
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
      "final_score": 4.8,
      "sector_score": 0.0,
      "sector_hits": [],
      "enter_date": "2026-11-30",
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "_60m_resonance": false,
      "reason": "强势跟踪（短线情绪选股）当日新入选·强度分 88；高手强势股跟踪池共振（IMA 状态有效）；高手短线新入选·纳入Top3竞位（2026-11-21 主人令，映射分与因子榜同量纲）",
      "industry": "软件和信息技术服务业",
      "concepts": [
        "影视概念",
        "数字孪生",
        "全息技术",
        "苹果概念",
        "虚拟数字人",
        "深圳特区",
        "QFII重仓",
        "转债标的"
      ],
      "tracking": {
        "entry_date": "2026-11-30",
        "entry_price": 25.16,
        "latest_price": 25.16,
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
      "code": "300556",
      "name": "丝路视觉",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 25.16,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 19.98,
      "final_score": 4.8,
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
        "影视概念",
        "数字孪生",
        "全息技术",
        "苹果概念",
        "虚拟数字人",
        "深圳特区",
        "QFII重仓",
        "转债标的"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600036",
      "name": "招商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 41.99,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -1.39,
      "final_score": 4.8,
      "mix_pct": 100.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "上证50",
        "茅指数",
        "大盘股",
        "标准普尔",
        "AH股",
        "HS300",
        "上证180"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 37.79,
      "target_price": 44.16,
      "risk_reward": 0.52,
      "support": 41.73,
      "resistance": 44.16,
      "factor_actions": []
    },
    {
      "code": "603799",
      "name": "华友钴业",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 33.14,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 1.41,
      "final_score": 4.5,
      "mix_pct": 86.4,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "有色金属冶炼和压延加工业",
      "concepts": [
        "新能源车",
        "QFII重仓",
        "锂矿概念",
        "融资融券",
        "动力电池回收",
        "MSCI中国",
        "固态电池",
        "富时罗素"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 29.83,
      "target_price": 39.93,
      "risk_reward": 2.05,
      "support": 28.28,
      "resistance": 34.26,
      "factor_actions": []
    },
    {
      "code": "300663",
      "name": "科蓝软件",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 7.97,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 20.03,
      "final_score": 4.36,
      "mix_pct": 80.0,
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
        "化债(AMC)概念",
        "创投",
        "昨日高换手",
        "边缘计算",
        "深股通",
        "移动支付",
        "百度概念",
        "阿里概念"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "601398",
      "name": "工商银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 9.0,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -1.1,
      "final_score": 4.1,
      "mix_pct": 68.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "参股银行",
        "大盘价值",
        "上证50",
        "大盘股",
        "参股保险",
        "标准普尔",
        "行业龙头",
        "AH股"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 8.1,
      "target_price": 9.49,
      "risk_reward": 0.54,
      "support": 8.17,
      "resistance": 9.49,
      "factor_actions": []
    },
    {
      "code": "300613",
      "name": "富瀚微",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 85.7,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 2.01,
      "final_score": 3.9,
      "mix_pct": 59.1,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电子后视镜",
        "超清视频",
        "转债标的",
        "创业板综",
        "融资融券",
        "智慧城市",
        "小盘股",
        "鸿蒙概念"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 77.13,
      "target_price": 89.88,
      "risk_reward": 0.49,
      "support": 60.15,
      "resistance": 88.48,
      "factor_actions": []
    },
    {
      "code": "000823",
      "name": "超声电子",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 22.04,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -2.31,
      "final_score": 3.8,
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
        "参股银行",
        "裸眼3D",
        "数据中心",
        "贬值受益",
        "证金持股",
        "PCB",
        "融资融券",
        "富时罗素"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 19.84,
      "target_price": 27.74,
      "risk_reward": 2.59,
      "support": 15.85,
      "resistance": 23.85,
      "factor_actions": []
    },
    {
      "code": "601318",
      "name": "中国平安",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 55.8,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 1.44,
      "final_score": 3.6,
      "mix_pct": 45.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "保险业",
      "concepts": [
        "参股银行",
        "大盘价值",
        "上证50",
        "互联医疗",
        "大盘股",
        "独角兽",
        "标准普尔",
        "AH股"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 50.22,
      "target_price": 58.01,
      "risk_reward": 0.4,
      "support": 52.66,
      "resistance": 56.57,
      "factor_actions": []
    },
    {
      "code": "600519",
      "name": "贵州茅台",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 1465.5,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -0.47,
      "final_score": 3.6,
      "mix_pct": 45.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "酒、饮料和精制茶制造业",
      "concepts": [
        "白酒",
        "上证50",
        "茅指数",
        "大盘股",
        "百元股",
        "标准普尔",
        "行业龙头",
        "消费风格"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 1318.95,
      "target_price": 1490.0,
      "risk_reward": 0.17,
      "support": 1388.11,
      "resistance": 1490.0,
      "factor_actions": []
    },
    {
      "code": "300607",
      "name": "拓斯达",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 33.18,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 20.0,
      "final_score": 3.48,
      "mix_pct": 40.0,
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
        "华为概念",
        "低空经济",
        "机器视觉",
        "创业板综",
        "融资融券",
        "工业母机",
        "物联网",
        "飞行汽车(eVTOL)"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 29.86,
      "target_price": 41.94,
      "risk_reward": 2.64,
      "support": 22.97,
      "resistance": 34.24,
      "factor_actions": []
    },
    {
      "code": "601988",
      "name": "中国银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.29,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -0.55,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "上证50",
        "大盘股",
        "标准普尔",
        "AH股",
        "中特估",
        "HS300",
        "上证180",
        "央国企改革"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 6.56,
      "target_price": 7.57,
      "risk_reward": 0.38,
      "support": 6.66,
      "resistance": 7.57,
      "factor_actions": []
    },
    {
      "code": "601328",
      "name": "交通银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 8.77,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -2.77,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "上证50",
        "大盘股",
        "破增发价股",
        "标准普尔",
        "AH股",
        "中特估",
        "HS300"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 7.89,
      "target_price": 9.34,
      "risk_reward": 0.65,
      "support": 8.06,
      "resistance": 9.34,
      "factor_actions": []
    },
    {
      "code": "601288",
      "name": "农业银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 7.69,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -2.16,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "上证50",
        "大盘股",
        "标准普尔",
        "AH股",
        "中特估",
        "HS300",
        "上证180"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 6.92,
      "target_price": 8.06,
      "risk_reward": 0.48,
      "support": 7.12,
      "resistance": 8.06,
      "factor_actions": []
    },
    {
      "code": "601939",
      "name": "建设银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.33,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -0.65,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "大盘股",
        "标准普尔",
        "AH股",
        "中特估",
        "HS300",
        "上证180",
        "央国企改革"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 11.1,
      "target_price": 12.78,
      "risk_reward": 0.36,
      "support": 11.45,
      "resistance": 12.78,
      "factor_actions": []
    },
    {
      "code": "601985",
      "name": "中国核电",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 9.69,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -1.92,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电力、热力生产和供应业",
      "concepts": [
        "储能概念",
        "大盘股",
        "绿色电力",
        "标准普尔",
        "中特估",
        "HS300",
        "上证180",
        "央国企改革"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 8.72,
      "target_price": 10.06,
      "risk_reward": 0.38,
      "support": 9.41,
      "resistance": 10.06,
      "factor_actions": []
    },
    {
      "code": "000001",
      "name": "平安银行",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 12.22,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -0.08,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "大盘价值",
        "深股通",
        "大盘股",
        "标准普尔",
        "深证100R",
        "HS300",
        "深圳特区",
        "深成500"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 11.0,
      "target_price": 12.51,
      "risk_reward": 0.24,
      "support": 11.42,
      "resistance": 12.51,
      "factor_actions": []
    },
    {
      "code": "601169",
      "name": "北京银行",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 6.1,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": -1.61,
      "final_score": 3.3,
      "mix_pct": 31.8,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "货币金融服务",
      "concepts": [
        "小米概念",
        "金融地产风格",
        "融资融券",
        "参股保险",
        "破净股",
        "MSCI中国",
        "互联网金融",
        "富时罗素"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 5.49,
      "target_price": 6.34,
      "risk_reward": 0.39,
      "support": 5.7,
      "resistance": 6.34,
      "factor_actions": []
    },
    {
      "code": "300825",
      "name": "阿尔特",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 13.17,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 4.44,
      "final_score": 3.2,
      "mix_pct": 27.3,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "专业技术服务业",
      "concepts": [
        "飞行汽车(eVTOL)",
        "新型工业化",
        "深股通",
        "数字孪生",
        "充电桩",
        "减速器",
        "算力概念",
        "新能源车"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 11.85,
      "target_price": 15.91,
      "risk_reward": 2.08,
      "support": 9.62,
      "resistance": 15.91,
      "factor_actions": []
    },
    {
      "code": "300339",
      "name": "润和软件",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 41.63,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 20.01,
      "final_score": 3.04,
      "mix_pct": 20.0,
      "resonance": 2,
      "sources": [
        "动量共识",
        "强势跟踪"
      ],
      "signals": [
        "动量共识",
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "软件和信息技术服务业",
      "concepts": [
        "电网概念",
        "物联网",
        "创投",
        "边缘计算",
        "AI智能体",
        "深股通",
        "华为欧拉",
        "阿里概念"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "600103",
      "name": "青山纸业",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 4.19,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 3.2,
      "final_score": 3.0,
      "mix_pct": 18.2,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "造纸和纸制品业",
      "concepts": [
        "低价股",
        "中药概念",
        "通信技术",
        "5G概念",
        "节能环保",
        "央国企改革",
        "造纸印刷",
        "沪股通"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 3.77,
      "target_price": 4.37,
      "risk_reward": 0.43,
      "support": 2.78,
      "resistance": 4.37,
      "factor_actions": []
    },
    {
      "code": "000333",
      "name": "美的集团",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 92.58,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 0.08,
      "final_score": 2.9,
      "mix_pct": 13.6,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "电气机械和器材制造业",
      "concepts": [
        "参股银行",
        "空气能热泵",
        "物联网",
        "医疗器械概念",
        "深股通",
        "茅指数",
        "趋势股",
        "大盘股"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 83.32,
      "target_price": 95.5,
      "risk_reward": 0.32,
      "support": 85.88,
      "resistance": 95.5,
      "factor_actions": []
    },
    {
      "code": "603236",
      "name": "移远通信",
      "market": "沪市",
      "board": "主板",
      "horizon": "中长线",
      "close": 94.22,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 10.01,
      "final_score": 2.7,
      "mix_pct": 4.5,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "计算机、通信和其他电子设备制造业",
      "concepts": [
        "电网概念",
        "物联网",
        "边缘计算",
        "小盘股",
        "卫星互联网",
        "移动支付",
        "破增发价股",
        "机器视觉"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 84.8,
      "target_price": 113.06,
      "risk_reward": 2.0,
      "support": 64.1,
      "resistance": 94.22,
      "factor_actions": []
    },
    {
      "code": "002164",
      "name": "宁波东力",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 25.49,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 10.01,
      "final_score": 2.6,
      "mix_pct": 0.0,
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
        "2026中报预增",
        "融资融券",
        "机器人执行器",
        "机器人概念",
        "深股通",
        "长江三角",
        "风能",
        "减速器"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 22.94,
      "target_price": 25.54,
      "risk_reward": 0.02,
      "support": 16.31,
      "resistance": 25.54,
      "factor_actions": []
    },
    {
      "code": "002565",
      "name": "顺灏股份",
      "market": "深市",
      "board": "主板",
      "horizon": "短线",
      "close": 10.2,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 10.03,
      "final_score": 2.6,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "强势跟踪"
      ],
      "signals": [
        "强势跟踪·当日新入选",
        "高手共振"
      ],
      "industry": "造纸和纸制品业",
      "concepts": [
        "算力概念",
        "小盘成长",
        "包装材料",
        "融资融券",
        "生态农业",
        "土壤修复",
        "小盘股",
        "商业航天"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "300652",
      "name": "雷迪克",
      "market": "深市",
      "board": "创业板",
      "horizon": "短线",
      "close": 36.47,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 20.01,
      "final_score": 2.6,
      "mix_pct": 0.0,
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
        "新能源车",
        "创业板综",
        "人脑工程",
        "超跌股",
        "深股通",
        "人形机器人",
        "专精特新"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": null,
      "target_price": null,
      "risk_reward": null,
      "support": null,
      "resistance": null,
      "factor_actions": []
    },
    {
      "code": "000657",
      "name": "中钨高新",
      "market": "深市",
      "board": "主板",
      "horizon": "中长线",
      "close": 39.04,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 7.31,
      "final_score": 2.6,
      "mix_pct": 0.0,
      "resonance": 1,
      "sources": [
        "因子榜"
      ],
      "signals": [
        "因子榜入选"
      ],
      "industry": "金属制品业",
      "concepts": [
        "PCB",
        "医疗器械概念",
        "创投",
        "深股通",
        "大盘股",
        "深证100R",
        "新材料",
        "HS300"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 35.14,
      "target_price": 65.98,
      "risk_reward": 6.9,
      "support": 32.06,
      "resistance": 43.16,
      "factor_actions": []
    },
    {
      "code": "301132",
      "name": "满坤科技",
      "market": "深市",
      "board": "创业板",
      "horizon": "中长线",
      "close": 61.3,
      "close_date": "2026-11-30",
      "close_verified": true,
      "pct_chg": 4.29,
      "final_score": 2.6,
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
        "新能源车",
        "创业板综",
        "融资融券",
        "PCB",
        "车联网(车路云)",
        "机器人概念",
        "无人驾驶",
        "深股通"
      ],
      "enter_date": "2026-11-30",
      "stop_loss": 55.17,
      "target_price": 79.38,
      "risk_reward": 2.95,
      "support": 41.16,
      "resistance": 62.9,
      "factor_actions": []
    }
  ],
  "factor_chain": {
    "update_time": "2026-12-01 00:42:13",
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
    "ima_data_date": "2026-11-30",
    "ima_pool_total": 8,
    "assessed_at": "2026-12-01 00:42:13"
  },
  "intake_diag": {
    "factor_top10_n": 20,
    "factor_top10_update": "2026-11-30 23:45:26",
    "factor_into_pool_n": 20,
    "ima_pool_n": 8,
    "ima_data_date": "2026-11-30",
    "pool_total": 27,
    "price_snapshot_date": "2026-11-30"
  }
};