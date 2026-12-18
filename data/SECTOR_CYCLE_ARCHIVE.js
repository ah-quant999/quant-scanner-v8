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
// 最后更新：2026-12-18 09:52:25
// ═══════════════════════════════════════════════════════════════════════

window.SECTOR_CYCLE_ARCHIVE = {
  "update_time": "2026-12-18 09:52:25",
  "version": 1,
  "source": "raw_data/limit_up_heatmap.json",
  "params": {
    "hot_min": 3,
    "cycle_gap": 3,
    "min_len": 1
  },
  "range": [
    "11/26",
    "12/18"
  ],
  "columns": 17,
  "cycle_count": 11,
  "cycles": [
    {
      "sector": "AI算力",
      "start": "11/26",
      "end": "12/17",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 35,
      "peak_date": "11/30",
      "total": 277,
      "ongoing": true
    },
    {
      "sector": "其他",
      "start": "11/26",
      "end": "12/18",
      "start_idx": 0,
      "end_idx": 16,
      "days": 17,
      "hot_days": 17,
      "peak": 120,
      "peak_date": "12/14",
      "total": 842,
      "ongoing": true
    },
    {
      "sector": "半导体",
      "start": "11/26",
      "end": "12/17",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 13,
      "peak": 32,
      "peak_date": "11/30",
      "total": 156,
      "ongoing": true
    },
    {
      "sector": "新能源车",
      "start": "11/26",
      "end": "12/17",
      "start_idx": 0,
      "end_idx": 15,
      "days": 16,
      "hot_days": 16,
      "peak": 24,
      "peak_date": "11/30",
      "total": 158,
      "ongoing": true
    },
    {
      "sector": "机器人",
      "start": "11/26",
      "end": "12/18",
      "start_idx": 0,
      "end_idx": 16,
      "days": 17,
      "hot_days": 17,
      "peak": 41,
      "peak_date": "11/30",
      "total": 334,
      "ongoing": true
    },
    {
      "sector": "消费电子",
      "start": "11/26",
      "end": "12/18",
      "start_idx": 0,
      "end_idx": 16,
      "days": 17,
      "hot_days": 17,
      "peak": 27,
      "peak_date": "11/30",
      "total": 222,
      "ongoing": true
    },
    {
      "sector": "白酒消费",
      "start": "11/26",
      "end": "12/16",
      "start_idx": 0,
      "end_idx": 14,
      "days": 15,
      "hot_days": 14,
      "peak": 29,
      "peak_date": "12/14",
      "total": 194,
      "ongoing": false
    },
    {
      "sector": "医药",
      "start": "11/27",
      "end": "12/17",
      "start_idx": 1,
      "end_idx": 15,
      "days": 15,
      "hot_days": 15,
      "peak": 28,
      "peak_date": "12/14",
      "total": 154,
      "ongoing": true
    },
    {
      "sector": "地产链",
      "start": "11/27",
      "end": "12/18",
      "start_idx": 1,
      "end_idx": 16,
      "days": 16,
      "hot_days": 16,
      "peak": 9,
      "peak_date": "12/11",
      "total": 92,
      "ongoing": true
    },
    {
      "sector": "通信设备",
      "start": "11/27",
      "end": "12/18",
      "start_idx": 1,
      "end_idx": 16,
      "days": 16,
      "hot_days": 15,
      "peak": 16,
      "peak_date": "11/30",
      "total": 101,
      "ongoing": true
    },
    {
      "sector": "电力",
      "start": "11/30",
      "end": "12/17",
      "start_idx": 2,
      "end_idx": 15,
      "days": 14,
      "hot_days": 14,
      "peak": 11,
      "peak_date": "12/14",
      "total": 73,
      "ongoing": true
    }
  ]
};
