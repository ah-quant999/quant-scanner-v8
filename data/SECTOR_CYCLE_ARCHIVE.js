// ═══════════════════════════════════════════════════════════════════════
// 🔴🔴 重要档案文件 · 禁止删除 · 禁止 git rm · 禁止加入清理白名单 🔴🔴
//
// 板块周期档案（SECTOR_CYCLE_ARCHIVE）
//   —— 由 raw_data/limit_up_heatmap.json 的累积长表派生，记录每个板块的
//      「启动 → 退潮」周期区间（几几年几月启动、几月结束），可逐年回查。
//
// ⚠️ 本文件是**长期累积数据**，价值随年月增长，一旦删除无法恢复
//    （涨停数据源只保留最近 1 个月，历史无法重新拉取）。
//    已登记于 PROTECTED_FILES.json，由 guard_protected_files.py 守卫。
//
// 生成器：build_sector_cycle_archive.py
// 最后更新：2026-12-23 09:56:59
// ═══════════════════════════════════════════════════════════════════════

window.SECTOR_CYCLE_ARCHIVE = {
  "update_time": "2026-12-23 09:56:59",
  "version": 1,
  "source": "raw_data/limit_up_heatmap.json",
  "params": {
    "hot_min": 3,
    "cycle_gap": 3,
    "min_len": 1
  },
  "range": [
    "12/02",
    "12/23"
  ],
  "columns": 16,
  "cycle_count": 13,
  "cycles": [
    {
      "sector": "AI算力",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 36,
      "peak_date": "12/02",
      "total": 255,
      "ongoing": true
    },
    {
      "sector": "其他",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 120,
      "peak_date": "12/14",
      "total": 754,
      "ongoing": true
    },
    {
      "sector": "医药",
      "start": "12/02",
      "end": "12/22",
      "start_idx": 0,
      "end_idx": 14,
      "days": 15,
      "hot_days": 13,
      "peak": 28,
      "peak_date": "12/14",
      "total": 146,
      "ongoing": true
    },
    {
      "sector": "半导体",
      "start": "12/02",
      "end": "12/22",
      "start_idx": 0,
      "end_idx": 14,
      "days": 15,
      "hot_days": 13,
      "peak": 27,
      "peak_date": "12/02",
      "total": 112,
      "ongoing": true
    },
    {
      "sector": "地产链",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 8,
      "peak_date": "12/08",
      "total": 85,
      "ongoing": true
    },
    {
      "sector": "新能源车",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 21,
      "peak_date": "12/22",
      "total": 150,
      "ongoing": true
    },
    {
      "sector": "机器人",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 33,
      "peak_date": "12/02",
      "total": 310,
      "ongoing": true
    },
    {
      "sector": "消费电子",
      "start": "12/02",
      "end": "12/23",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 20,
      "peak_date": "12/02",
      "total": 196,
      "ongoing": true
    },
    {
      "sector": "电力",
      "start": "12/02",
      "end": "12/18",
      "start_idx": 0,
      "end_idx": 12,
      "days": 13,
      "hot_days": 13,
      "peak": 12,
      "peak_date": "12/14",
      "total": 71,
      "ongoing": false
    },
    {
      "sector": "白酒消费",
      "start": "12/02",
      "end": "12/16",
      "start_idx": 0,
      "end_idx": 10,
      "days": 11,
      "hot_days": 11,
      "peak": 29,
      "peak_date": "12/14",
      "total": 177,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "12/02",
      "end": "12/04",
      "start_idx": 0,
      "end_idx": 2,
      "days": 3,
      "hot_days": 3,
      "peak": 15,
      "peak_date": "12/02",
      "total": 29,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "12/10",
      "end": "12/23",
      "start_idx": 6,
      "end_idx": 15,
      "days": 10,
      "hot_days": 10,
      "peak": 6,
      "peak_date": "12/23",
      "total": 42,
      "ongoing": true
    },
    {
      "sector": "白酒消费",
      "start": "12/23",
      "end": "12/23",
      "start_idx": 15,
      "end_idx": 15,
      "days": 1,
      "hot_days": 1,
      "peak": 4,
      "peak_date": "12/23",
      "total": 4,
      "ongoing": true
    }
  ]
};
