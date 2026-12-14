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
// 最后更新：2026-12-14 14:11:14
// ═══════════════════════════════════════════════════════════════════════

window.SECTOR_CYCLE_ARCHIVE = {
  "update_time": "2026-12-14 14:11:14",
  "version": 1,
  "source": "raw_data/limit_up_heatmap.json",
  "params": {
    "hot_min": 3,
    "cycle_gap": 3,
    "min_len": 1
  },
  "range": [
    "11/03",
    "12/14"
  ],
  "columns": 30,
  "cycle_count": 18,
  "cycles": [
    {
      "sector": "AI算力",
      "start": "11/03",
      "end": "12/14",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 25,
      "peak": 35,
      "peak_date": "11/30",
      "total": 330,
      "ongoing": true
    },
    {
      "sector": "其他",
      "start": "11/03",
      "end": "12/14",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 30,
      "peak": 119,
      "peak_date": "12/14",
      "total": 1604,
      "ongoing": true
    },
    {
      "sector": "医药",
      "start": "11/03",
      "end": "11/19",
      "start_idx": 0,
      "end_idx": 12,
      "days": 13,
      "hot_days": 10,
      "peak": 17,
      "peak_date": "11/03",
      "total": 88,
      "ongoing": false
    },
    {
      "sector": "新能源车",
      "start": "11/03",
      "end": "12/14",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 27,
      "peak": 24,
      "peak_date": "11/30",
      "total": 262,
      "ongoing": true
    },
    {
      "sector": "机器人",
      "start": "11/03",
      "end": "12/14",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 28,
      "peak": 40,
      "peak_date": "11/30",
      "total": 469,
      "ongoing": true
    },
    {
      "sector": "消费电子",
      "start": "11/03",
      "end": "12/14",
      "start_idx": 0,
      "end_idx": 29,
      "days": 30,
      "hot_days": 29,
      "peak": 28,
      "peak_date": "11/30",
      "total": 366,
      "ongoing": true
    },
    {
      "sector": "电力",
      "start": "11/03",
      "end": "11/24",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 15,
      "peak": 18,
      "peak_date": "11/17",
      "total": 110,
      "ongoing": false
    },
    {
      "sector": "白酒消费",
      "start": "11/03",
      "end": "11/19",
      "start_idx": 0,
      "end_idx": 12,
      "days": 13,
      "hot_days": 12,
      "peak": 17,
      "peak_date": "11/03",
      "total": 88,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "11/03",
      "end": "11/03",
      "start_idx": 0,
      "end_idx": 0,
      "days": 1,
      "hot_days": 1,
      "peak": 3,
      "peak_date": "11/03",
      "total": 3,
      "ongoing": false
    },
    {
      "sector": "通信设备",
      "start": "11/11",
      "end": "11/23",
      "start_idx": 6,
      "end_idx": 14,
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
      "start_idx": 13,
      "end_idx": 13,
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
      "end": "12/14",
      "start_idx": 16,
      "end_idx": 29,
      "days": 14,
      "hot_days": 13,
      "peak": 28,
      "peak_date": "12/14",
      "total": 132,
      "ongoing": true
    },
    {
      "sector": "白酒消费",
      "start": "11/25",
      "end": "12/14",
      "start_idx": 16,
      "end_idx": 29,
      "days": 14,
      "hot_days": 13,
      "peak": 29,
      "peak_date": "12/14",
      "total": 188,
      "ongoing": true
    },
    {
      "sector": "半导体",
      "start": "11/26",
      "end": "12/10",
      "start_idx": 17,
      "end_idx": 27,
      "days": 11,
      "hot_days": 10,
      "peak": 32,
      "peak_date": "11/30",
      "total": 138,
      "ongoing": false
    },
    {
      "sector": "地产链",
      "start": "11/27",
      "end": "12/14",
      "start_idx": 18,
      "end_idx": 29,
      "days": 12,
      "hot_days": 12,
      "peak": 10,
      "peak_date": "12/11",
      "total": 69,
      "ongoing": true
    },
    {
      "sector": "通信设备",
      "start": "11/27",
      "end": "12/14",
      "start_idx": 18,
      "end_idx": 29,
      "days": 12,
      "hot_days": 11,
      "peak": 16,
      "peak_date": "11/30",
      "total": 84,
      "ongoing": true
    },
    {
      "sector": "军工",
      "start": "11/30",
      "end": "12/03",
      "start_idx": 19,
      "end_idx": 22,
      "days": 4,
      "hot_days": 4,
      "peak": 7,
      "peak_date": "12/02",
      "total": 21,
      "ongoing": false
    },
    {
      "sector": "电力",
      "start": "11/30",
      "end": "12/14",
      "start_idx": 19,
      "end_idx": 29,
      "days": 11,
      "hot_days": 11,
      "peak": 11,
      "peak_date": "12/14",
      "total": 54,
      "ongoing": true
    }
  ]
};
