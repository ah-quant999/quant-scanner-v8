window.STOCK_MOMENTUM_STATE = (function() {
  var data = {
 "update_time": "2026-12-22 01:00",
 "generated": "2026-12-22 01:00",
 "meta": {
  "generated": "2026-12-22 01:00",
  "source": "h_reverse_upgraded_breakout(脱离PDF OCR)",
  "total_days": 1,
  "days_with_consensus": 0,
  "total_consensus_stocks": 0
 },
 "days": [
  {
   "date": "2026-12-21",
   "categories": {
    "突破": [
     {
      "code": "002045",
      "name": "国光电器",
      "change_pct": 9.967,
      "price": 13.46,
      "category": "突破"
     },
     {
      "code": "603360",
      "name": "百傲化学",
      "change_pct": 10.046,
      "price": 11.94,
      "category": "突破"
     },
     {
      "code": "688435",
      "name": "英方软件",
      "change_pct": 8.943,
      "price": 26.8,
      "category": "突破"
     },
     {
      "code": "301125",
      "name": "腾亚精工",
      "change_pct": 3.904,
      "price": 17.3,
      "category": "突破"
     },
     {
      "code": "605336",
      "name": "*ST帅电",
      "change_pct": 4.545,
      "price": 9.43,
      "category": "突破"
     },
     {
      "code": "002724",
      "name": "海洋王",
      "change_pct": 9.962,
      "price": 11.59,
      "category": "突破"
     },
     {
      "code": "300056",
      "name": "中创环保",
      "change_pct": 20.026,
      "price": 9.29,
      "category": "突破"
     },
     {
      "code": "002139",
      "name": "拓邦股份",
      "change_pct": 7.44,
      "price": 10.83,
      "category": "突破"
     }
    ],
    "加速": [
     {
      "code": "002045",
      "name": "国光电器",
      "change_pct": 9.967,
      "price": 13.46,
      "category": "加速"
     },
     {
      "code": "603360",
      "name": "百傲化学",
      "change_pct": 10.046,
      "price": 11.94,
      "category": "加速"
     },
     {
      "code": "688435",
      "name": "英方软件",
      "change_pct": 8.943,
      "price": 26.8,
      "category": "加速"
     },
     {
      "code": "301125",
      "name": "腾亚精工",
      "change_pct": 3.904,
      "price": 17.3,
      "category": "加速"
     },
     {
      "code": "605336",
      "name": "*ST帅电",
      "change_pct": 4.545,
      "price": 9.43,
      "category": "加速"
     },
     {
      "code": "002724",
      "name": "海洋王",
      "change_pct": 9.962,
      "price": 11.59,
      "category": "加速"
     },
     {
      "code": "300056",
      "name": "中创环保",
      "change_pct": 20.026,
      "price": 9.29,
      "category": "加速"
     },
     {
      "code": "002139",
      "name": "拓邦股份",
      "change_pct": 7.44,
      "price": 10.83,
      "category": "加速"
     }
    ],
    "短线选股": [
     {
      "code": "002045",
      "name": "国光电器",
      "change_pct": 9.967,
      "price": 13.46,
      "category": "短线选股"
     },
     {
      "code": "603360",
      "name": "百傲化学",
      "change_pct": 10.046,
      "price": 11.94,
      "category": "短线选股"
     },
     {
      "code": "688435",
      "name": "英方软件",
      "change_pct": 8.943,
      "price": 26.8,
      "category": "短线选股"
     },
     {
      "code": "301125",
      "name": "腾亚精工",
      "change_pct": 3.904,
      "price": 17.3,
      "category": "短线选股"
     },
     {
      "code": "605336",
      "name": "*ST帅电",
      "change_pct": 4.545,
      "price": 9.43,
      "category": "短线选股"
     },
     {
      "code": "002724",
      "name": "海洋王",
      "change_pct": 9.962,
      "price": 11.59,
      "category": "短线选股"
     },
     {
      "code": "300056",
      "name": "中创环保",
      "change_pct": 20.026,
      "price": 9.29,
      "category": "短线选股"
     },
     {
      "code": "002139",
      "name": "拓邦股份",
      "change_pct": 7.44,
      "price": 10.83,
      "category": "短线选股"
     }
    ]
   },
   "consensus": []
  }
 ]
};
  return {
    getDays: function() { return data.days; },
    getConsensus: function(date) {
      for (var i=0;i<data.days.length;i++) { if(data.days[i].date===date) return data.days[i].consensus; }
      return [];
    },
    getTopConsensus: function(n) { return []; },
    getSummary: function() { return data.meta; },
    getAll: function() { return data; }
  };
})();
