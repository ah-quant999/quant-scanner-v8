window.STOCK_MOMENTUM_STATE = (function() {
  var data = {
 "update_time": "2026-12-18 20:42",
 "generated": "2026-12-18 20:42",
 "meta": {
  "generated": "2026-12-18 20:42",
  "source": "h_reverse_upgraded_breakout(脱离PDF OCR)",
  "total_days": 1,
  "days_with_consensus": 0,
  "total_consensus_stocks": 0
 },
 "days": [
  {
   "date": "2026-12-18",
   "categories": {
    "突破": [
     {
      "code": "002467",
      "name": "二六三",
      "change_pct": 10.044,
      "price": 7.45,
      "category": "突破"
     },
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.024,
      "price": 4.61,
      "category": "突破"
     },
     {
      "code": "000586",
      "name": "汇源通信",
      "change_pct": 9.961,
      "price": 11.26,
      "category": "突破"
     },
     {
      "code": "603400",
      "name": "华之杰",
      "change_pct": 10.003,
      "price": 39.26,
      "category": "突破"
     },
     {
      "code": "002368",
      "name": "太极股份",
      "change_pct": 9.966,
      "price": 13.02,
      "category": "突破"
     },
     {
      "code": "603335",
      "name": "迪生力",
      "change_pct": 10.021,
      "price": 5.27,
      "category": "突破"
     }
    ],
    "加速": [
     {
      "code": "002467",
      "name": "二六三",
      "change_pct": 10.044,
      "price": 7.45,
      "category": "加速"
     },
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.024,
      "price": 4.61,
      "category": "加速"
     },
     {
      "code": "000586",
      "name": "汇源通信",
      "change_pct": 9.961,
      "price": 11.26,
      "category": "加速"
     },
     {
      "code": "603400",
      "name": "华之杰",
      "change_pct": 10.003,
      "price": 39.26,
      "category": "加速"
     },
     {
      "code": "002368",
      "name": "太极股份",
      "change_pct": 9.966,
      "price": 13.02,
      "category": "加速"
     },
     {
      "code": "603335",
      "name": "迪生力",
      "change_pct": 10.021,
      "price": 5.27,
      "category": "加速"
     }
    ],
    "短线选股": [
     {
      "code": "002467",
      "name": "二六三",
      "change_pct": 10.044,
      "price": 7.45,
      "category": "短线选股"
     },
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.024,
      "price": 4.61,
      "category": "短线选股"
     },
     {
      "code": "000586",
      "name": "汇源通信",
      "change_pct": 9.961,
      "price": 11.26,
      "category": "短线选股"
     },
     {
      "code": "603400",
      "name": "华之杰",
      "change_pct": 10.003,
      "price": 39.26,
      "category": "短线选股"
     },
     {
      "code": "002368",
      "name": "太极股份",
      "change_pct": 9.966,
      "price": 13.02,
      "category": "短线选股"
     },
     {
      "code": "603335",
      "name": "迪生力",
      "change_pct": 10.021,
      "price": 5.27,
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
