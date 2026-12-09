window.STOCK_MOMENTUM_STATE = (function() {
  var data = {
 "update_time": "2026-12-09 20:11",
 "generated": "2026-12-09 20:11",
 "meta": {
  "generated": "2026-12-09 20:11",
  "source": "h_reverse_upgraded_breakout(脱离PDF OCR)",
  "total_days": 1,
  "days_with_consensus": 0,
  "total_consensus_stocks": 0
 },
 "days": [
  {
   "date": "2026-12-09",
   "categories": {
    "突破": [
     {
      "code": "000521",
      "name": "长虹美菱",
      "change_pct": 9.964,
      "price": 6.07,
      "category": "突破"
     },
     {
      "code": "002268",
      "name": "电科网安",
      "change_pct": 10.0,
      "price": 20.46,
      "category": "突破"
     },
     {
      "code": "000555",
      "name": "神州信息",
      "change_pct": 3.39,
      "price": 13.42,
      "category": "突破"
     },
     {
      "code": "688729",
      "name": "屹唐股份",
      "change_pct": 6.879,
      "price": 25.48,
      "category": "突破"
     },
     {
      "code": "300686",
      "name": "智动力",
      "change_pct": 12.924,
      "price": 17.3,
      "category": "突破"
     },
     {
      "code": "002557",
      "name": "洽洽食品",
      "change_pct": 3.387,
      "price": 21.67,
      "category": "突破"
     }
    ],
    "加速": [
     {
      "code": "000521",
      "name": "长虹美菱",
      "change_pct": 9.964,
      "price": 6.07,
      "category": "加速"
     },
     {
      "code": "002268",
      "name": "电科网安",
      "change_pct": 10.0,
      "price": 20.46,
      "category": "加速"
     },
     {
      "code": "000555",
      "name": "神州信息",
      "change_pct": 3.39,
      "price": 13.42,
      "category": "加速"
     },
     {
      "code": "688729",
      "name": "屹唐股份",
      "change_pct": 6.879,
      "price": 25.48,
      "category": "加速"
     }
    ],
    "短线选股": [
     {
      "code": "000521",
      "name": "长虹美菱",
      "change_pct": 9.964,
      "price": 6.07,
      "category": "短线选股"
     },
     {
      "code": "002268",
      "name": "电科网安",
      "change_pct": 10.0,
      "price": 20.46,
      "category": "短线选股"
     },
     {
      "code": "000555",
      "name": "神州信息",
      "change_pct": 3.39,
      "price": 13.42,
      "category": "短线选股"
     },
     {
      "code": "688729",
      "name": "屹唐股份",
      "change_pct": 6.879,
      "price": 25.48,
      "category": "短线选股"
     },
     {
      "code": "300686",
      "name": "智动力",
      "change_pct": 12.924,
      "price": 17.3,
      "category": "短线选股"
     },
     {
      "code": "002557",
      "name": "洽洽食品",
      "change_pct": 3.387,
      "price": 21.67,
      "category": "短线选股"
     }
    ],
    "强势股": [
     {
      "code": "300686",
      "name": "智动力",
      "change_pct": 12.924,
      "price": 17.3,
      "category": "强势股"
     },
     {
      "code": "002557",
      "name": "洽洽食品",
      "change_pct": 3.387,
      "price": 21.67,
      "category": "强势股"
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
