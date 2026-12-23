window.STOCK_MOMENTUM_STATE = (function() {
  var data = {
 "update_time": "2026-12-23 15:41",
 "generated": "2026-12-23 15:41",
 "meta": {
  "generated": "2026-12-23 15:41",
  "source": "h_reverse_upgraded_breakout(脱离PDF OCR)",
  "total_days": 1,
  "days_with_consensus": 0,
  "total_consensus_stocks": 0
 },
 "days": [
  {
   "date": "2026-12-23",
   "categories": {
    "突破": [
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.036,
      "price": 6.14,
      "category": "突破"
     },
     {
      "code": "688203",
      "name": "海正生材",
      "change_pct": 3.663,
      "price": 22.64,
      "category": "突破"
     },
     {
      "code": "002338",
      "name": "奥普光电",
      "change_pct": 9.988,
      "price": 44.71,
      "category": "突破"
     },
     {
      "code": "603021",
      "name": "*ST华鹏",
      "change_pct": 4.115,
      "price": 5.06,
      "category": "突破"
     },
     {
      "code": "603699",
      "name": "纽威股份",
      "change_pct": 3.04,
      "price": 45.76,
      "category": "突破"
     }
    ],
    "加速": [
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.036,
      "price": 6.14,
      "category": "加速"
     },
     {
      "code": "688203",
      "name": "海正生材",
      "change_pct": 3.663,
      "price": 22.64,
      "category": "加速"
     },
     {
      "code": "002338",
      "name": "奥普光电",
      "change_pct": 9.988,
      "price": 44.71,
      "category": "加速"
     },
     {
      "code": "603021",
      "name": "*ST华鹏",
      "change_pct": 4.115,
      "price": 5.06,
      "category": "加速"
     },
     {
      "code": "603699",
      "name": "纽威股份",
      "change_pct": 3.04,
      "price": 45.76,
      "category": "加速"
     }
    ],
    "短线选股": [
     {
      "code": "000573",
      "name": "粤宏远Ａ",
      "change_pct": 10.036,
      "price": 6.14,
      "category": "短线选股"
     },
     {
      "code": "688203",
      "name": "海正生材",
      "change_pct": 3.663,
      "price": 22.64,
      "category": "短线选股"
     },
     {
      "code": "002338",
      "name": "奥普光电",
      "change_pct": 9.988,
      "price": 44.71,
      "category": "短线选股"
     },
     {
      "code": "603021",
      "name": "*ST华鹏",
      "change_pct": 4.115,
      "price": 5.06,
      "category": "短线选股"
     },
     {
      "code": "603699",
      "name": "纽威股份",
      "change_pct": 3.04,
      "price": 45.76,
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
