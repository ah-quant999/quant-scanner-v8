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
// 最后更新：2026-11-30 16:17:46
// ═══════════════════════════════════════════════════════════════════════

window.SECTOR_CYCLE_ARCHIVE = {
  "update_time": "2026-11-30 16:17:46",
  "version": 1,
  "source": "raw_data/limit_up_heatmap.json",
  "params": {
    "hot_min": 3,
    "cycle_gap": 3,
    "min_len": 1
  },
  "range": [
    "10/20",
    "11/30"
  ],
  "columns": 30,
  "cycle_count": 18,
  "cycles": [
    {
      "sector": "AI算力",
      "start": "10/20",
      "end": "11/30",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 24,
      "peak": 56,
      "peak_date": "11/30",
      "total": 239,
      "ongoing": true
    },
    {
      "sector": "其他",
      "start": "10/20",
      "end": "11/30",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 30,
      "peak": 83,
      "peak_date": "11/04",
      "total": 1477,
      "ongoing": true
    },
    {
      "sector": "新能源车",
      "start": "10/20",
      "end": "11/30",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 27,
      "peak": 32,
      "peak_date": "11/30",
      "total": 326,
      "ongoing": true
    },
    {
      "sector": "机器人",
      "start": "10/20",
      "end": "11/30",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 28,
      "peak": 74,
      "peak_date": "11/30",
      "total": 534,
      "ongoing": true
    },
    {
      "sector": "消费电子",
      "start": "10/20",
      "end": "11/30",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 29,
      "peak": 32,
      "peak_date": "11/30",
      "total": 306,
      "ongoing": true
    },
    {
      "sector": "白酒消费",
      "start": "10/20",
      "end": "11/19",
      "start_idx": 0,
      "end_idx": 22,
      "days": 23,
      "hot_days": 22,
      "peak": 17,
      "peak_date": "11/02",
      "total": 161,
      "ongoing": false
    },
    {
      "sector": "医药",
      "start": "10/21",
      "end": "11/19",
      "start_idx": 1,
      "end_idx": 22,
      "days": 22,
      "hot_days": 19,
      "peak": 17,
      "peak_date": "11/02",
      "total": 160,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "10/21",
      "end": "11/03",
      "start_idx": 1,
      "end_idx": 10,
      "days": 10,
      "hot_days": 8,
      "peak": 4,
      "peak_date": "10/26",
      "total": 28,
      "ongoing": false
    },
    {
      "sector": "电力",
      "start": "10/27",
      "end": "11/24",
      "start_idx": 5,
      "end_idx": 25,
      "days": 21,
      "hot_days": 19,
      "peak": 18,
      "peak_date": "11/17",
      "total": 126,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "11/11",
      "end": "11/23",
      "start_idx": 16,
      "end_idx": 24,
      "days": 9,
      "hot_days": 5,
      "peak": 6,
      "peak_date": "11/12",
      "total": 26,
      "ongoing": false
    },
    {
      "sector": "半导体",
      "start": "11/20",
      "end": "11/20",
      "start_idx": 23,
      "end_idx": 23,
      "days": 1,
      "hot_days": 1,
      "peak": 4,
      "peak_date": "11/20",
      "total": 4,
      "ongoing": false
    },
    {
      "sector": "医药",
      "start": "11/25",
      "end": "11/30",
      "start_idx": 26,
      "end_idx": 29,
      "days": 4,
      "hot_days": 3,
      "peak": 9,
      "peak_date": "11/30",
      "total": 18,
      "ongoing": true
    },
    {
      "sector": "白酒消费",
      "start": "11/25",
      "end": "11/30",
      "start_idx": 26,
      "end_idx": 29,
      "days": 4,
      "hot_days": 3,
      "peak": 6,
      "peak_date": "11/25",
      "total": 17,
      "ongoing": true
    },
    {
      "sector": "半导体",
      "start": "11/26",
      "end": "11/30",
      "start_idx": 27,
      "end_idx": 29,
      "days": 3,
      "hot_days": 3,
      "peak": 51,
      "peak_date": "11/30",
      "total": 61,
      "ongoing": true
    },
    {
      "sector": "地产链",
      "start": "11/27",
      "end": "11/30",
      "start_idx": 28,
      "end_idx": 29,
      "days": 2,
      "hot_days": 2,
      "peak": 13,
      "peak_date": "11/30",
      "total": 16,
      "ongoing": true
    },
    {
      "sector": "通信设备",
      "start": "11/27",
      "end": "11/30",
      "start_idx": 28,
      "end_idx": 29,
      "days": 2,
      "hot_days": 2,
      "peak": 27,
      "peak_date": "11/30",
      "total": 33,
      "ongoing": true
    },
    {
      "sector": "军工",
      "start": "11/30",
      "end": "11/30",
      "start_idx": 29,
      "end_idx": 29,
      "days": 1,
      "hot_days": 1,
      "peak": 8,
      "peak_date": "11/30",
      "total": 8,
      "ongoing": true
    },
    {
      "sector": "电力",
      "start": "11/30",
      "end": "11/30",
      "start_idx": 29,
      "end_idx": 29,
      "days": 1,
      "hot_days": 1,
      "peak": 9,
      "peak_date": "11/30",
      "total": 9,
      "ongoing": true
    }
  ]
};
