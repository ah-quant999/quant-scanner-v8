#!/usr/bin/env python3
"""
generate_top10.py — 多维共振评分 + 每日TOP10精选
- 从 gold_pool.json 读取所有金股池股票
- 结合多维度数据（板块资金/龙虎榜/主力/北向/投行/分析师）计算综合共振评分
- 输出 data/top10_daily.json（TOP20 + 评分明细）
"""
import json
import os
import re
import math
import statistics

try:
    _ = BASE
except NameError:
    BASE = os.path.dirname(os.path.abspath(__file__))
import sys
from datetime import datetime

from fundamental_helper import fq_key_of, quality_points, quality_veto
from stop_target_logic import compute_stop_target_from_closes, board_from_code
import regime_filter

# 🛡 2026-08-29 元模型升级：regime 驱动的行业风格微调
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import v8_date  # 统一交易日历：data_session_date 替代 datetime.now() 冒充今日（盘前自动回退到上一完成交易日）
try:
    import v8_meta_model as _meta_model
except Exception as _meta_err:
    print(f"  ⚠️ v8_meta_model 加载失败，跳过 regime 调整: {_meta_err}")
    _meta_model = None

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
# 🔴 2026-08-06 修复：历史快照目录从 out/history（gitignore，云端丢）→ raw_data/history（git 跟踪 + api_push 推送持久化）
DATA_DIR = os.path.join(WORKSPACE, "..", "raw_data")
OUTPUT = os.path.join(DATA_DIR, "top10_daily.json")

# 2026-10-26 主人令·行业上限（基石9补完）：加载 code→industry 映射，给每只 top 票补 industry 字段，
# 供前端执行卡做「同行业合计 ≤30%」仓位约束；并在产物附带 industry_exposure 透明度。
_INDUSTRY_MAP = None
def _load_industry_map():
    global _INDUSTRY_MAP
    if _INDUSTRY_MAP is not None:
        return _INDUSTRY_MAP
    p = os.path.join(BASE, "stock_industry_concepts.json")
    _INDUSTRY_MAP = {}
    try:
        with open(p, "r", encoding="utf-8") as _f:
            _INDUSTRY_MAP = json.load(_f) or {}
        print(f"  行业映射已加载：{len(_INDUSTRY_MAP)} 只")
    except Exception as _e:
        print(f"  行业映射加载失败（行业上限将跳过）: {_e}")
    return _INDUSTRY_MAP

def _industry_of(code):
    m = _load_industry_map()
    rec = m.get(str(code)) if m else None
    if isinstance(rec, dict):
        ind = rec.get("industry")
        if ind:
            return ind
    return ""

def _industry_exposure(top10):
    exp = {}
    for s in (top10 or []):
        ind = s.get("industry") or "未知"
        exp[ind] = exp.get(ind, 0) + 1
    n = len(top10) or 1
    return [{"industry": k, "count": v, "pct": round(v / n * 100, 1)} for k, v in
            sorted(exp.items(), key=lambda kv: -kv[1])]

# ── 归一化分母（2026-08-28 校准，勿改回 250）─────────────────────────────────
# 原值 250 是【理论上限】累加值，但实测 46 天 756 个信号的 raw_total 分布是
#   P50=69  P75=78  P90=88  P95=93  P99=100  MAX=106
# 用 250 作分母 → 历史最高分仅 42.4 分，≥80 分信号【数学上不可达】
# （近 15 日实测 ≥80 与 70~80 分信号均 0 个，回测阈值对实盘完全失效）。
# 本次同时修复了恒为 0 的 fund/inst/sector 三维度（+0~25 raw），
# 校准后分母取 130：P95≈110、MAX≈130，80 分线重新代表头部约 5% 的信号。
# ⚠️ 改此值必须同步重跑 renormalize_top10_history.py，否则历史口径断裂。
NORM_DIVISOR = 130
NORM_VERSION = 130          # 写入快照，供迁移函数识别是否已按本口径归一

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-10-01 根治「当日因子计分榜总这几只」（审计结论 + 回测验证后上线）
# 根因：质量分（ROE/营收增速/中报预告，季度级静态数据）独占 35~38 分，远超
#       动态因子（信号/形态/资金/板块 ±10 量级）→ 头部排名整个季度冻结。
# 三处根治（回测见 E:/_alimi_tools/audit_dsb/replay_backtest.py，41 交易日窗口）：
#   RC1 质量分权重再平衡：quality 贡献 ×0.5（原 1.0），让动态因子真正参与排序；
#       NEW(top10) 前向均值 -0.56% 胜率43.7% vs OLD -0.77% → 跑赢且 t 从显著负变不显著。
#   RC2 报告期时效衰减：财报越旧质量分越贬值（防止静态分永久霸榜）；
#       前向加固（历史快照无 period 字段，未参与回测，但同方向、只额外折扣旧质量分）。
#   RC3 当前无信号衰减：sig_count==0 的票靠老底子分数霸榜 → 质量分 ×0.35 下沉，
#       直接打沉无当前信号的「常驻票」，治体感上的「总这几只」。
QUALITY_WEIGHT = 0.5                 # RC1
QUALITY_REPORT_GRACE_DAYS = 60       # RC2：报告期后 60 天内不衰减
QUALITY_REPORT_DECAY_DAYS = 120      # RC2：其后 120 天内线性衰减到 FLOOR
QUALITY_REPORT_FLOOR = 0.5           # RC2：衰减下限（旧报告仍保留 50% 权重）
QUALITY_ACTIVITY_ZERO = 0.35         # RC3：sig_count==0 时质量分折扣系数

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-10-01 进一步根治「维度偏重 / 双重计数」（A+B；回测见 replay_ab.py，41 交易日）
# 审计发现：RC1 后质量分占比降到 ~30%，但形态(form)接棒成 44% 新最大项（动能集中日间歇性强）；
#   且金股池进池时已用 ROE/营收/中报筛过质量，评分阶段再给质量分 = 双重计数。
# A: 形态权重 FORM_WEIGHT=0.7（压制 form 在动能集中日的间歇性独大，释放权重给动态因子）
# B: 池内质量再降权 POOL_QUALITY_WEIGHT=0.5（金股池已筛质量 → 排序去双重计数，保留半数区分力）
#   最终质量排序分 = 原始质量 ×QUALITY_WEIGHT(0.5) ×POOL_QUALITY_WEIGHT(0.5) = ×0.25。
#   回测最优 (FW=0.7,PQW=0.5)：TOP5 前向 -0.32%/胜46.8%/t=-0.63  vs 基线 -0.85%/44.4%/-1.73；
#   TOP10 -0.29%/44.1%/-0.75 vs 基线 -0.81%/43.2%/-2.22；form%6.3/qual%10.4 无维度独大。
#   ⚠️ PQW 不可=0（回测 TOP10 反退化 t=-2.37 显著负），保留半数最优。
FORM_WEIGHT = 0.7
POOL_QUALITY_WEIGHT = 0.5

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-10-01 C 类：横截面中性化 + IC 加权（回测见 replay_neutral.py / replay_v2.py）
# IC 诊断(42日, top20 内 rank IC)：inst +0.116(ICIR 0.435, IC>0 76.5%) 最强但权重仅 2.3%；
#   form 齐分膨胀(趋势日全员 6 分) → rank 中性化零中心 ±4；quality IC≈0 证实去双重计数正确；
#   backtest 头部内 IC 负但去除反而显著变差(t-2.06) → 不动(防过拟合)。
# 回测：N4+I2 TOP5 前向 +0.23%/胜48.1%/t+0.43(唯一转正) vs 基线 -0.47%/46.7%/-0.92；
#   TOP10 -0.37% vs 基线 -0.31%(差 0.06pp 不显著)。
INST_WEIGHT = 3.0                     # 🔴 2026-10-23 主人令·P2：IC 最强因子(+0.116/ICIR0.435/IC>0 76.5%) 但原权重仅 2.3% → 按证据再平衡 ×3（回测 N4+I2 TOP5 唯一转正组合佐证）
FORM_NEUT_SCALE = 4.0                 # form rank 中性化零中心幅度

# ─────────────────────────────────────────────────────────────────────────────
# 🔴🔴 2026-10-25 主人令「好的留差的删，不要不确定的一直留着」：因子清账总开关
# 证据一：raw_data/backtest_expectancy.json by_factor（WF/OOS T+5 超额，2026-10-22）
#   fund −0.801%(n=69) / sector −0.415%(n=272) / quality 正向倾斜 −1.027%(n=679) → drop
# 证据二：raw_data/untested_factor_verdicts.json（2026-10-25，4.2年 846池票×38再平衡日，
#   信号组 vs 池基线前向10日期望差，scripts/verify_untested_factors.py 忠实复刻生产口径）
#   form: EMA≥5 −0.57%(t=−2.06,n=8574) DROP；EMA3-4/1-2、非涨停、RSI<68、20日涨幅<35% 全 NO_EDGE；
#         涨停−5 方向无证据（涨停组反而 +0.97%, t=0.52）
#   P3:   量能3档(vr≥2.5) −1.69%(t=−2.01) DROP；蛙streak5 −1.67%(t=−2.04) DROP；
#         1/2档、超跌反弹、上涨中继 全 NO_EDGE
#   5日突破: −0.29%(t=−0.68) NO_EDGE（旧「唯一 T+10 正期望」池内不成立）
# 证据三：raw_data/missing3_factor_verdicts.json（2026-10-25 补验，scripts/verify_missing3_factors.py，
#   全部用真实生产数据；此前曾误标 NO_DATA 未测，主人令纠偏「验证完再定去留」后补上）
#   连续共振天数: gold_pool 个股 history 真实金钻/缠论标记，846票×18日（09-07~10-10 窗口）：
#     streak≥1 −3.81%(t=−4.26,n=1440) / ≥2 −1.98%(t=−1.88) / ≥3 −2.83%(t=−2.19) 全 DROP；
#     分月稳健：9月 −3.66% / 10月 −4.99% 同向。窗口短（池重建后 history 仅 29 交易日）但效应大且一致。
#   分析师关注: git 53 个真实快照重建名单（07-31~10-23），按独立信号日去重 33 日 807 票次：
#     +0.99%(t=+0.90, win 55%) NO_EDGE；抓取链退役改为证据支撑（原「无数据」说法错误，文件一直在）。
#   52周新高: git 553 快照真实 top_gainers 名单——命中池的几乎全是次新股（688807/688808 等
#     上市<1年，K线<300根无法回测），3 个月仅 4 对可测样本（统计无用）；可测类比人群
#     （250日高点，verify_untested_factors）−0.05%(t=−0.02,n=65) NO_EDGE → 生产中实为
#     「次新股标记」且不可验证、类比无边际 → 删。
# 判读纪律与 skew60 先例一致：正向加分项命中组跑输基准 = 给跑输票加分 = 拖累收益 → 删。
# 回滚：把对应值改 False 即恢复原评分（代码不硬删）。
DELIST_DIMS = {
    "fund": True,          # 主力净流入 + 龙虎榜机构净买入（by_factor −0.801% drop）
    "sector": True,        # 板块资金共振（by_factor −0.415% drop）
    "quality_score": True, # 基本面质量分【正向倾斜】（by_factor −1.027% drop；质差否决保留）
    "form": True,          # 整个技术形态分（EMA结构/非涨停/RSI<68/20日涨幅/涨停−5/形态A）
    "research_p3": True,   # P3 研究四因子（量能突破/温水煮青蛙/超跌反弹/上涨中继）
    "consec_days": True,   # 连续共振天数（真实history标记回测：streak≥1 −3.81%,t=−4.26，分月同向 → DROP）
    "brk5": True,          # 5日突破加分（NO_EDGE）
    "inst": True,          # 机构/投行维度（52周新高=次新股标记不可测+类比NO_EDGE；分析师 +0.99%,t=+0.90 NO_EDGE）
    "rsi_ob": True,        # RSI<30 超卖加分（−0.33% drop；RSI>70 过热惩罚保留，方向获证）
    "mom_mild": True,      # 20日涨幅0~10% 温和上涨加分（−0.40% drop；≥20% 过热惩罚保留，方向获证）
}
# ⚠️ 上游管线处置（主人令「该删就删」，按消费图执行）：
#   analyst_ratings → 评分消费者 inst 已按真实快照回测 NO_EDGE 下架 → 抓取链退役（证据支撑）；
#   w52_high/capital_flow/lhb/sector_flow → 另有前端展示/市场简报消费 → 抓取保留，仅切评分；
#   fundamental → 质差一票否决仍依赖 → 保留。

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-10-23 主人令·嵌入因子榜：个股历史胜率/期望因子（gen_stock_winrate 产出）
# 把"历史上这只票信号后赚不赚钱 / 胜率高不高"做实为因子分，并入 total_score，
# 使因子榜自然把高胜率高期望的票顶上来（最终推荐=因子榜顺序，故高胜率票自动靠前）。
# 标定（基于实测 winrate_score 分布：中位 -5.8 / p90 +17 / 最大 +71 / 最小 -123）：
#   🔴 2026-10-23 晚主人令·终态：winrate 已改为「均益(avg)主导、胜率仅微修正」，
#   主人要"收益率最高的股票能选出来"——故放大夹紧上限到 ±WINRATE_TERM_MAX(55)，
#   使顶部高收益票的 term（约 +42 raw ≈ +32 分）真正拉开差距、压过其他因子的横截面 spread，
#   让"历史信号后平均涨得最多"的票在因子榜/主站脱颖而出。无历史记录→0（中性，不惩罚无史可查的票）。
# 🔴 2026-11-02 主人令：winrate 不再承担主排序，降级为「置信微调」权重（原 1.0 → 0.2）。
#   主排序改由预期前瞻收益率项 expected_return_term(±55) 承担（见 BT_BY_SIGNAL 后定义）。
WR_CONF_WEIGHT = 0.2
WINRATE_TERM_MAX = 55.0

# ── 🔴 2026-10-23 主人令「收益最高+胜率最高做实」·P0-a 胜率 rank-fusion + P1 强制降级 ──
#   P0-a：在 wr_term（绝对 winrate_score 加项）之外，再按【当日候选池内】胜率分横截面
#   名次百分位做 rank-fusion 加项——两榜（因子分 vs 胜率名次）分歧时由胜率名次拉动排序，
#   不再只靠 ±1 分 edge 微调。池内无胜率记录 → 中性 0.5（不加不减）。
#   WR_FUSION_SPAN=15 raw（≈±11.5 分 @NORM_DIVISOR=130），与 wr_term(±20 raw) 同量级。
#   🔴 2026-11-02 降级：winrate 已非主排序，fusion 跨度同步收窄到 5 raw（≈±3.8 分），仅作轻微名次微调。
#   回退：V8_WR_RANK_FUSION=0 关闭 fusion 加项（wr_term 不受影响）。
WR_FUSION_SPAN = 5.0
#   P1：因子分再高，只要个股历史 T+5 胜率 < WINRATE_DEMOTE_LINE%（样本 ≥ WINRATE_DEMOTE_MIN_N）
#   就强制降级（扣 WINRATE_DEMOTE_RAW raw ≈ −23 分），并在产物标 winrate_demote=true；
#   final_recommend 侧另有 Top3 硬闸（不因其他分高而回捞）。依据：佰维存储型事故
#   （因子榜 Top1 但历史信号 T+5 胜率极低）。回退：V8_WR_DEMOTE=0 关闭。
#   🔴 2026-11-02 降级：winrate 已非主排序，硬闸惩罚由 −30 收窄到 −10，仅作风险缓冲。
WINRATE_DEMOTE_LINE = 30.0
WINRATE_DEMOTE_MIN_N = 3
WINRATE_DEMOTE_RAW = 10.0

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-11-02 主人令·收益率提升核心因子：动量 / RPS（相对强度）【科学等级 S 级】
#   逻辑：动量/相对强度异象（Jegadeesh-Titman 学术证实），有经济/统计逻辑 → S 级主区分项。
#   回测佐证(backtest_all_algos 因子实验室「L1 最强分位」)：动量因子 T+20 +3.2% / T+90 +12% /
#   T+180 +26% / T+250 +46%（**仅作存在性佐证，不作为权重依据的 in-sample 数字**）；
#   原 expected_return_term 在 HC 高信念子集内(sig_tuple 全员=1,1,*,*)返回同值、不分高下
#   ⇒ 本 RPS 项作为 HC 子集内的【主导区分项】，让「金钻+缠论」共振票里动量最强的真正排到前排。
#   口径：个股 60/120 日区间收益率（**当下价格数据，非回测拟合参数**）→ 候选池内横截面分位(0~1) → 合成 RPS；
#   同源复用 _p5_percentile / _load_kline_full。
#   ⚠️ 权重依据 = 动量异象学术证据 + 样本外 IC；🚫 禁止取自 in-sample 回测收益数字（防 data snooping）。
#   回退：V8_RPS=0 关闭（仅保留 expected_return_term 跨组合区分）。
RPS_TERM_MAX = 55.0

# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-11-02 因子样本外验证 gate（铁律 IRON_RULE_SCIENTIFIC_SELECTION W2 自动执行）
#   启动时读 raw_data/factor_walkforward.json（algorithms/factor_walkforward.py 的 walk-forward OOS 证据：
#   调仓点前 60% IS / 后 40% OOS 切分，OOS 绝不参与选向），对每个启用的科学因子按
#   OOS IR / PSR / IC 衰减做分级，动态定权重：
#     S 级(ir_oos>0.3 且 psr_oos≥0.95 且 IC 不衰减) → 允许主权重(常量原值)
#     A 级(有证据但边缘/watch)                     → 降级 ≤ ±15
#     B 级(FAIL / ir_oos≤0 / IC 衰减 suggest=downgrade / 无证据) → 禁入(0)
#   铁律 W2：因子若无 OOS 证据默认关闭；有则按 IR/PSR 分级；IC 连续衰减自动降级。
#   回退：V8_OOS_GATE=0 关闭整道 gate（权重回退常量写死值，仅应急回滚）。
# ─────────────────────────────────────────────────────────────────────────────
FACTOR_OOS_GATE_ON = os.environ.get("V8_OOS_GATE", "1") != "0"
_FACTOR_WF_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "raw_data", "factor_walkforward.json")

# 评分项 → walk-forward 因子 key 家族映射（科学因子对应）
#   RPS 动量项(60/120 日区间收益横截面分位) 属动量家族：取家族里最严等级（从严）
_TERM_OOS_KEYS = {
    "rps": ["mom12_1", "resid_mom", "vamom"],   # 动量家族（12月动量 / 残差动量 / 量价动量）
    # exp_ret 项来自 in-sample backtest_expectancy，铁律已定 A 级 ±15（不依赖 OOS gate）
}

# 动态权重容器（main 启动时由 factor_oos_gate() 填充；评分循环读此而非写死常量）
EXP_RET_TERM_MAX = 15.0  # 前移：消除 import 期 NameError（原定义晚于下方 _DYN 初始化，致 11-02 起每夜崩溃）
_RPS_TERM_MAX_DYN = RPS_TERM_MAX
# 🔴 2026-11-18 主人令·新建个股级前瞻预测因子（algorithms/stock_forward_alpha.py）
#   真正「测算未来收益率最高的个股」：个股级 Alpha 分位，同信号组合内分高下。
#   PASS 才启用（铁律 W2：无 OOS 证据/FAIL 默认权重 0，绝不未验证就给分）。
ALPHA_TERM_MAX = 15.0
_ALPHA_TERM_MAX_DYN = 0.0   # 由 _alpha_gate() 填；默认 0=未验证禁入
_ALPHA_SCORES = {}          # code -> 0~1 预测分位（当日）
_ALPHA_META = {}
_STOCK_ALPHA_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "..", "raw_data", "stock_forward_alpha.json")
def _alpha_gate():
    """读 stock_forward_alpha.json；仅 verdict=PASS 且有个股分覆盖才启用，否则权重 0。"""
    global _ALPHA_TERM_MAX_DYN, _ALPHA_SCORES, _ALPHA_META
    _ALPHA_TERM_MAX_DYN = 0.0
    _ALPHA_SCORES, _ALPHA_META = {}, {}
    try:
        with open(_STOCK_ALPHA_JSON, encoding="utf-8") as _f:
            _d = json.load(_f)
        _v = _d.get("verdict")
        _sc = _d.get("latest_scores") or {}
        # 🛡 宁缺毋滥（2026-11-19 主人令）：仅当日新鲜（≤20h，容 UTC/CST 时区差）证据才采信，
        #   昨日陈旧 alpha 即使 PASS 也禁入 —— 防止旧分位污染今日排序。
        _age_ok = False
        try:
            from datetime import datetime as _dt2, timezone as _tz2, timedelta as _td2
            _ts2 = _dt2.strptime(str(_d.get("update_time"))[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=_tz2.utc)
            _age_ok = (_dt2.now(_tz2.utc) - _ts2) <= _td2(hours=20)
        except Exception:
            _age_ok = False
        if _v == "PASS" and not _age_ok:
            _v = "陈旧(>20h·禁入)"
        if _v == "PASS" and isinstance(_sc, dict) and len(_sc) >= 20:
            _ALPHA_TERM_MAX_DYN = ALPHA_TERM_MAX
            _ALPHA_SCORES = {str(k).replace(".", ""): float(v) for k, v in _sc.items()}
        _ALPHA_META = {"verdict": _v, "ir_oos": _d.get("ir_oos"),
                       "years": "%s/%s" % (_d.get("years_beat_gt55"), _d.get("years_total")),
                       "n_scores": len(_sc), "update_time": _d.get("update_time")}
    except Exception:
        _ALPHA_META = {"verdict": "无证据(默认关闭)"}
    return _ALPHA_META
_EXP_RET_TERM_MAX_DYN = EXP_RET_TERM_MAX
_OOS_GATE_REPORT = {}


def _load_factor_oos():
    """读 walk-forward OOS 证据；返回 {key: {verdict,ir_oos,psr_oos,ic_suggest}}；失败返回 {}。"""
    if not FACTOR_OOS_GATE_ON:
        return {}
    try:
        with open(_FACTOR_WF_JSON, encoding="utf-8") as _f:
            _d = json.load(_f)
        _fs = (_d.get("factors") or {})
        _out = {}
        for _k, _v in _fs.items():
            if not isinstance(_v, dict):
                continue
            _ic = _v.get("ic_st") or {}
            _out[_k] = {
                "verdict": _v.get("verdict"),
                "ir_oos": _v.get("ir_oos"),
                "psr_oos": _v.get("psr_oos"),
                "ic_suggest": (_ic.get("suggest") if isinstance(_ic, dict) else None),
            }
        return _out
    except Exception:
        return {}


def _oos_grade(ev):
    """对单因子证据定级 S/A/B；ev=None → B(无证据默认关闭)。"""
    if not ev:
        return "B", "无 OOS 证据(默认关闭)"
    _ir, _psr, _verd, _ics = ev["ir_oos"], ev["psr_oos"], ev["verdict"], ev["ic_suggest"]
    if (_ir is not None and _ir > 0.3) and (_psr is not None and _psr >= 0.95) \
            and _ics != "downgrade" and _verd != "FAIL":
        return "S", "OOS IR>0.3 & PSR≥0.95 & IC 不衰减"
    if _verd == "FAIL" or (_ir is not None and _ir <= 0) or _ics == "downgrade":
        return "B", "OOS FAIL / ir_oos≤0 / IC 衰减 ⇒ 自动禁入"
    return "A", "有证据但边缘(降级≤±15)"


def factor_oos_gate():
    """启动时对所有科学因子做 OOS 分级，写入动态权重容器。返回报告 dict。

    铁律 W2 自动执行：无证据默认关闭；按 IR/PSR 分级；IC 衰减自动降级。
    """
    global _RPS_TERM_MAX_DYN, _EXP_RET_TERM_MAX_DYN, _OOS_GATE_REPORT
    _oos = _load_factor_oos()
    _rep = {}
    # RPS 动量项：取动量家族里最严等级（从严）
    _rk = _TERM_OOS_KEYS.get("rps", [])
    _grade, _reason = "B", "无 OOS 证据(默认关闭)"
    if _rk:
        _gmap = {"S": 3, "A": 2, "B": 1}
        _worst = None
        # 🔴 2026-11-30 修复「一票否决」退化（主人令：按我宗旨科学靠谱真实执行）：
        #   原实现对本家族逐个取**最严等级**，只要有一个成员 FAIL 就把整族判死。
        #   实证 11-30 全量 OOS（6359 只）：动量族 mom12_1(IR_OOS=0.866,年率2/2,PASS)、
        #   resid_mom(IR_OOS=0.800,年率2/2,PASS) 都真通过，却被 vamom(IR_OOS=-0.649,FAIL)
        #   一个成员拖死 ⇒ RPS 动量项权重恒 0 ⇒ 榜单又退回「只剩质量/机构」的老路。
        #   现改为：**FAIL 成员不参与评级**（它们不提供方向，但也不该否决已获证的同族成员），
        #   只在「有证据的成员」里取最严；全族 FAIL 才保持关闭（不放宽任何阈值）。
        _passed, _failed = [], []
        for _k in _rk:
            _g, _r = _oos_grade(_oos.get(_k))
            if _g == "B":
                _failed.append(_k)
                continue
            _passed.append((_k, _g, _r))
            if _worst is None or _gmap[_g] < _gmap[_worst[0]]:
                _worst = (_g, "动量因子 %s: %s" % (_k, _r))
        if _worst:
            _grade, _reason = _worst
            if _failed:
                _reason += "（已剔除 OOS 未通过成员：%s）" % "、".join(_failed)
            print("  [oos-gate] 动量族启用：%s；剔除未通过：%s"
                  % (", ".join("%s=%s" % (k, g) for k, g, _ in _passed) or "-",
                     "、".join(_failed) or "-"))
    _rps_w = {"S": RPS_TERM_MAX, "A": 15.0, "B": 0.0}[_grade]
    _rep["rps"] = (_grade, _rps_w, _reason)
    # exp_ret 项：铁律已定 A 级 ±15（不依赖 OOS gate，仅记录）
    _rep["exp_ret"] = ("A", EXP_RET_TERM_MAX, "铁律定级 A 级(±15, in-sample 来源)")
    _RPS_TERM_MAX_DYN = _rps_w
    _EXP_RET_TERM_MAX_DYN = _rep["exp_ret"][1]
    _OOS_GATE_REPORT = _rep
    return _rep


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-10-01 质量分时效/活跃度衰减辅助函数（根治「总这几只」）
def report_age_factor(period):
    """RC2：依据财报报告期末日，越旧质量分越贬值。
    period: 'YYYYMMDD' 或 'YYYY-MM-DD'（报告期末，如 '2026-06-30'）；无则=1.0。"""
    if not period:
        return 1.0
    s = str(period).replace("-", "").replace("/", "")
    if len(s) != 8 or not s.isdigit():
        return 1.0
    try:
        from datetime import datetime as _dt
        end = _dt.strptime(s, "%Y%m%d")
        age = (datetime.now() - end).days
    except Exception:
        return 1.0
    if age <= QUALITY_REPORT_GRACE_DAYS:
        return 1.0
    over = age - QUALITY_REPORT_GRACE_DAYS
    if over >= QUALITY_REPORT_DECAY_DAYS:
        return QUALITY_REPORT_FLOOR
    frac = over / QUALITY_REPORT_DECAY_DAYS
    return 1.0 - (1.0 - QUALITY_REPORT_FLOOR) * frac


def activity_factor(sig_count):
    """RC3：当前无信号(sig_count==0)的票质量分打折下沉；有信号则满权。"""
    try:
        sc = int(sig_count)
    except Exception:
        sc = 0
    return 1.0 if sc >= 1 else QUALITY_ACTIVITY_ZERO


def rank_neutralize(vals, scale):
    """C 类：横截面 rank 中性化——并列取平均秩，线性映射到零中心 [-scale, +scale]。
    消除「趋势日全员齐高分」的量纲膨胀，只保留相对区分力（回测 N4+I2 TOP5 唯一转正）。"""
    n = len(vals)
    if n < 2:
        return [0.0] * n
    order = sorted(range(n), key=lambda i: vals[i])
    rk = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + j) / 2.0
        for t in range(i, j + 1):
            rk[order[t]] = avg
        i = j + 1
    return [(rk[i] / (n - 1) - 0.5) * 2 * scale for i in range(n)]


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 P2 信号边缘权重（2026-09-05 建立；🔴 2026-09-20 改「可实盘 T+5 超额」口径 = 改动15）
# 来源：raw_data/backtest_expectancy.json · by_factor · **excess5**
#   旧口径是 by_factor.edge10（T+10 绝对收益差）：长持有期档被大盘 β 撑高 ⇒ β 假象。
#   实证（2026-09-20 新口径重跑，46 交易日 2026-06-08~09-18）：
#     sig_jinzuan 线上 edge10=+8.676 → 实盘 T+5 超额仅 +0.532（旧折算 ×2.5 = +20 分，应 +1 分）
#     sig_chan    +4.647 → +0.759        sig_trend -7.593 → -1.532
#     sig_jigou   -9.457 → -0.660
# 现口径实测值：jinzuan +0.532 / chan +0.759 / trend -1.532 / jigou -0.660
# 运行期读取该 JSON 覆盖默认值，回测重跑后权重自动刷新；读取失败回退上方默认（同为超额口径）。
# P1 硬化：signal_confidence 按样本量 + **IS/OOS 分段超额同号**做收缩（跨期稳健性），
#   防过拟合（薄样本/矛盾证据 → 收缩）。
# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-09-20 口径改造（改动15）：默认值同步为「可实盘 T+5 超额 excess5」口径。
#   旧默认是 T+10 edge（β 假象），若沿用会在「回测文件读不到」时静默退回错口径。
# 🔴 2026-11-10 整改（主人令·一劳永逸）：回退默认值改为 canonical backtest_expectancy.json
#   真实 excess5 真值（金钻/缠论实测负、趋势/机构实测正），与 final_recommend.py 严格同值
#   （全站同口径铁律）。读不到回测文件时亦不再静默用「信念反转」错值。
SIGNAL_EDGE_DEFAULT = {
    "jinzuan": -0.522,
    "chan":    0.155,
    "trend":    0.339,
    "jigou":    0.449,
}
SIGNAL_EDGE_TO_SCORE = 2.5   # 每 1% edge ≈ 2.5 分
SIGNAL_SCORE_CAP, SIGNAL_SCORE_FLOOR = 30, -30

def _signal_score_from_edge(edge):
    return max(SIGNAL_SCORE_FLOOR, min(SIGNAL_SCORE_CAP, round(edge * SIGNAL_EDGE_TO_SCORE)))

def load_json(path, default=None):
    """安全加载JSON"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default if default is not None else {}


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-09-22 新增：当日行情闸门（数据真实性修复）
#   问题：TOP10 卡的 close/pct_chg 取自候选池 history 最后一根（= 上次算到该票那天的
#   快照），实测滞后 1~3 个交易日（西部矿业 close=35.45 实为 09-17 价，当日应为 36.77），
#   且部分票 close=0（德业股份/埃斯顿/国轩高科）⇒ 卡上显示 0、止损位/目标价算不出。
#   口径与 algorithms/final_recommend.py 的 _quote_snapshot() **完全一致**（全站单一真源）：
#     · 只认 update_time 日期 == 今日 的行情快照，否则整份作废（回退，**绝不伪造 0**）；
#     · 数据源优先级：STOCK_QUOTE.js → CANDIDATE_QUOTES.js；
#     · close/pct_chg **不参与任何评分**（仅展示 + 止损/目标价基准）⇒ 本改动不动评分口径。
# ─────────────────────────────────────────────────────────────────────────────
DATA_OUT = os.path.join(WORKSPACE, "..", "data")
_QUOTE_SNAP_CACHE = None
_STOP_SNAP_CACHE = None


def _load_js_obj(name):
    """读取 data/xxx.js（window.X = {...};）并返回 dict；任何失败返回 {}。"""
    path = os.path.join(DATA_OUT, name)
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S).strip()
        if text.startswith("window."):
            text = text.split("=", 1)[1]
        obj = json.loads(text.strip().rstrip(";").strip())
        return obj if isinstance(obj, dict) else {}
    except Exception:
        return {}


# ── 个股历史胜率/期望因子数据源（2026-10-23 主人令·嵌入因子榜）──
# 由 algorithms/gen_stock_winrate.py 产出 data/STOCK_WINRATE.js（window.STOCK_WINRATE）。
_WINRATE_MAP = {}


def _load_stock_winrate():
    """读取 data/STOCK_WINRATE.js → {6位code: rec}；任何失败返回空 dict（中性，不影响原候选）。"""
    obj = _load_js_obj("STOCK_WINRATE.js")
    m = {}
    if isinstance(obj, dict):
        for r in (obj.get("stocks") or []):
            c = r.get("code")
            if c:
                m[str(c)] = r
    return m


def _winrate_term(code6):
    """个股历史胜率因子贡献（raw 分）。无记录→0（中性）。夹紧到 ±WINRATE_TERM_MAX 防极端。"""
    rec = _WINRATE_MAP.get(str(code6))
    if not rec:
        return 0.0
    ws = rec.get("winrate_score") or 0.0
    # 🔴 2026-11-04 根因修复（主人令·一劳永逸）：原引用未定义常量 WINRATE_WEIGHT 致脚本崩溃、
    #   写不出终选输出。2026-11-02 主人令已把 winrate 降级为「置信微调」，权重常量即 WR_CONF_WEIGHT=0.2，
    #   此处改用之（与 L2250 主流程一致），消除 NameError。
    t = ws * WR_CONF_WEIGHT
    return max(-WINRATE_TERM_MAX, min(WINRATE_TERM_MAX, t))


def _num_or_none(x):
    """严格数值化：None / "" / 不可解析 → None。**绝不把缺失伪造成 0.0**。"""
    if x is None or x == "":
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _code6(raw):
    """从 sz301308 / sh_600000 / 301308 / hk00700 等取 6 位数字码。"""
    digits = "".join(ch for ch in str(raw) if ch.isdigit())
    return digits[-6:] if len(digits) >= 6 else ""


def _post_close_snapshot(ts, today):
    """快照时间戳须为 today 且已收盘（≥15:00:00）。

    🔴 2026-12-16 根因修复：原仅比 `update_time[:10] == today`。当日 22:29 generate_top10 先跑、
      22:32 gen_stock_stop 才产出终稿（STAGES["B"] 顺序倒挂）⇒ TOP10 取到早盘/盘中的同日旧快照
      （优刻得 close=25.78/stop=23.20，而收盘真值 26.12/23.51），且 宏发/广发 因不在该快照里回退
      到另一套 -7%/rr2 口径，同一张榜混用两种止损口径。现要求快照时间 ≥ 收盘，盘中快照一律拒用。
    """
    s = str(ts or "")
    if s[:10] != today:
        return False
    hm = s[11:19]
    return bool(hm) and hm >= "15:00:00"


def quote_snapshot():
    """当日有效行情快照 {6位code: {"price","pct"}}，带日期校验；非当日 → 空 map。"""
    global _QUOTE_SNAP_CACHE
    if _QUOTE_SNAP_CACHE is not None:
        return _QUOTE_SNAP_CACHE
    today = v8_date.data_session_date()
    snap = {"date": None, "source": None, "map": {}}

    _sq = _load_js_obj("STOCK_QUOTE.js")
    if _post_close_snapshot(_sq.get("update_time"), today):
        m = {}
        for k, v in (_sq.get("stocks") or {}).items():
            if not isinstance(v, dict):
                continue
            c = _code6(k)
            p = _num_or_none(v.get("price"))
            if c and p:
                m[c] = {"price": p, "pct": _num_or_none(v.get("pct"))}
        if m:
            snap = {"date": today, "source": "STOCK_QUOTE", "map": m}

    if not snap["map"]:
        _cq = _load_js_obj("CANDIDATE_QUOTES.js")
        if _post_close_snapshot(_cq.get("update_time"), today):
            m = {}
            for it in (_cq.get("items") or []):
                if not isinstance(it, dict):
                    continue
                c = _code6(it.get("code"))
                p = _num_or_none(it.get("price"))
                if c and p:
                    m[c] = {"price": p, "pct": _num_or_none(it.get("chg"))}
            if m:
                snap = {"date": today, "source": "CANDIDATE_QUOTES", "map": m}

    _QUOTE_SNAP_CACHE = snap
    if snap["map"]:
        print(f"  💹 当日行情闸门启用：{snap['source']} @ {snap['date']}，覆盖 {len(snap['map'])} 只")
    else:
        print("  ⚠️ 无当日行情快照（STOCK_QUOTE / CANDIDATE_QUOTES 缺失或非当日）→ "
              "close/pct_chg 回退候选池历史值（不伪造）")
    return snap


def stop_snapshot():
    """全站统一「精确止损」真源：data/STOCK_STOP_DATA.js（带当日校验）。

    由 gen_stock_stop.py 用 gtimg 真实 250 根日K + compute_stop_target(精确版) 产出，
    口径 = low20 / ATR / 前高 三口径取最严，与「今日可入手候选」卡**同一份数据**。

    🔴 2026-09-22 主人令「我要最真实算出来的」：TOP10 此前用 GOLD_POOL 的 history 自算
    止损，但那份 history 是「信号命中日」的**稀疏**序列（实测：恒逸石化只有 09-08 一根、
    江波龙跳过 09-16、西部矿业只有 2 根），且「外资研投」通道的 close 恒为 null
    （raw_data/gold_pool.json 356 只里 65 只，德业股份/国轩高科在列）
    ⇒ ① 德业/国轩 close·止损·目标价全 0；② low20「近20日最低」语义根本不成立。
    现改为直接引用全站单一真源，非当日则回退（**不伪造**）。

    返回 {6位code: {"close","stop_loss","target_price","stop_loss_method",
                     "target_price_method","risk_reward"}}；非当日 → 空 map。
    """
    global _STOP_SNAP_CACHE
    if _STOP_SNAP_CACHE is not None:
        return _STOP_SNAP_CACHE
    today = v8_date.data_session_date()
    snap = {"date": None, "map": {}}
    _sd = _load_js_obj("STOCK_STOP_DATA.js")
    if _post_close_snapshot(_sd.get("update_time"), today):
        m = {}
        for k, v in (_sd.get("stocks") or {}).items():
            if not isinstance(v, dict):
                continue
            c = _code6(k)
            if not c:
                continue
            cl = _num_or_none(v.get("close"))
            sl = _num_or_none(v.get("stop_loss"))
            tp = _num_or_none(v.get("target_price"))
            if cl and sl and tp:
                m[c] = {
                    "close": cl,
                    "stop_loss": sl,
                    "target_price": tp,
                    "stop_loss_method": v.get("stop_loss_method") or "",
                    "target_price_method": v.get("target_price_method") or "",
                    "risk_reward": _num_or_none(v.get("risk_reward")) or 0,
                }
        if m:
            snap = {"date": today, "map": m}
    _STOP_SNAP_CACHE = snap
    if snap["map"]:
        print(f"  🎯 精确止损闸门启用：STOCK_STOP_DATA @ {snap['date']}，覆盖 {len(snap['map'])} 只")
    else:
        print("  ⚠️ 无当日精确止损快照（STOCK_STOP_DATA 缺失或非当日）→ "
              "回退候选池序列计算（不伪造）")
    return snap



# ─────────────────────────────────────────────────────────────────────────────
# 🔴 P2 信号边缘权重（运行期加载）：必须在 load_json 定义之后执行
# ─────────────────────────────────────────────────────────────────────────────
SIGNAL_EDGE = dict(SIGNAL_EDGE_DEFAULT)
SIGNAL_N, SIGNAL_CONSISTENT = {}, {}
try:
    _bt = load_json(os.path.join(DATA_DIR, "backtest_expectancy.json"), {})
    for _k, _v in (_bt.get("by_factor") or {}).items():
        _name = {"sig_jinzuan": "jinzuan", "sig_chan": "chan",
                 "sig_trend": "trend", "sig_jigou": "jigou"}.get(_k)
        if not _name:
            continue
        # 🔴 2026-09-20 口径改造（改动15）：边权从 T+10 edge 改为「可实盘 T+5 超额 excess5」。
        #   理由见文件头注释（T+10 被大盘 β 撑高，sig_jinzuan 被高估 20 倍）。
        #   回退链：excess5 → edge5 → 保留默认（薄证据不猜）。
        _e = _v.get("excess5")
        if _e is None:
            _e = _v.get("edge5")
        if _e is not None:
            SIGNAL_EDGE[_name] = _e
        SIGNAL_N[_name] = _v.get("n_on5", 0)
        # 🔴 一致性判据同步换成「IS / OOS 分段超额同号」——衡量**跨期稳健性**。
        #   旧判据是 T+5/T+10 同号（同一批样本、持有期相邻，同号几乎是必然，几乎不触发收缩）。
        #   新判据能抓住「只在一段样本里有效」的过拟合信号（如 sig_jinzuan：
        #   IS ex5=+0.383 / OOS ex5=-0.072，符号翻转 ⇒ 收缩，但保留 0.5 下限不抹零）。
        _iso = _v.get("excess_is") or {}
        _oos = _v.get("excess_oos") or {}
        _a = _iso.get("5") if isinstance(_iso, dict) else None
        _b = _oos.get("5") if isinstance(_oos, dict) else None
        if _a is None or _b is None:
            SIGNAL_CONSISTENT[_name] = True      # 无分段数据 → 不收缩（不回退旧口径）
        else:
            SIGNAL_CONSISTENT[_name] = (_a > 0) == (_b > 0)
except Exception as _e:
    print(f"  ⚠️ 回测边缘权重加载失败，用硬编码默认: {_e}")
# 🔴 2026-11-10 整改（主人令·一劳永逸修复）：删除 2026-11-07 的「符号按铁律锚定」块。
#   原块把 jinzuan/chan 强制正、trend/jigou 强制负，覆盖 backtest_expectancy.json 真实 edge
#   （金钻/缠论实测负、趋势/机构实测正），使 composite 把亏钱信号排高、赚钱信号排低，
#   与「选最高收益率」宗旨彻底背道而驰，且违反修复铁律（用信念临时打补丁而非修根因）。
#   根因 = next_open 入场对买点型信号(jinzuan/chan)有「次日高开低走」偏差；正确修法是回测
#   改用无偏入场（见 algorithms/backtest_expectancy.py 长回测口径），而非硬编符号。
#   ⇒ 此处不再做任何符号翻转，SIGNAL_EDGE 完全由上方动态加载器按真实 excess5 驱动。
SIGNAL_SCORE = {k: _signal_score_from_edge(v) for k, v in SIGNAL_EDGE.items()}
# 🔴 2026-10-23 主人令（P0-b）：IS/OOS 异号信号弃用可见化（原 0.5 半权重 → 0 权重）
_inact_sig = sorted(k for k, v in SIGNAL_CONSISTENT.items() if not v)
if _inact_sig:
    print(f"  ⚠️ IS/OOS 分段超额异号 ⇒ 信号弃用(0权重，原半权重): {_inact_sig}")

def signal_confidence(name):
    """P1 证据置信度（0~1）：样本少或跨期不一致 → 收缩，避免薄证据主导排名。

    🔴 2026-09-20（改动15）两处调整：
      1. 收缩下限 0.5：原实现下「样本 <60 且跨期翻转」会乘到 0.25 甚至更低，
         把有效信号直接抹零（实测 sig_jinzuan 新口径 n_on5=128 → min(1,128/120)=1.0，
         但跨期翻转 ×0.5 = 0.5，若样本再薄就会 <0.25）。下限保证「有证据就仍有分量」。
      2. 一致性判据由 signal_confidence 外部（模块级 SIGNAL_CONSISTENT）提供，
         现为 IS/OOS 分段超额同号（跨期稳健性），不再是 T+5/T+10 同号。
    """
    n = SIGNAL_N.get(name, 0)
    if n <= 0:
        return 1.0
    conf = min(1.0, n / 120.0)
    if not SIGNAL_CONSISTENT.get(name, True):
        conf = max(0.5, conf * 0.5)
    else:
        conf = max(0.5, conf)
    return conf

def signal_edge_score(name, present):
    if not present:
        return 0
    # 🔴 2026-10-23 主人令（P0-b）：IS/OOS 分段超额异号 ⇒ 证据矛盾，**直接弃用（0 权重）**，
    #   不再保留 0.5 下限半权重。先例：P4 lowvol「T5/T10 异号 → 自动弃用」（_p4_effective_edge）。
    #   实证：sig_trend IS ex5=-1.520 / OOS ex5=+0.204 异号，旧口径仍占 -1 分 ⇒ 已按主人令清零。
    if not SIGNAL_CONSISTENT.get(name, True):
        return 0
    return int(round(SIGNAL_SCORE.get(name, 0) * signal_confidence(name)))

# P2 回测反哺：用 walk-forward by_signal **T+5 收益**直接修正排名
# （替代原 cockpit T+3 胜率恒50；🔴 2026-09-20 改动15 从 T+10 edge 换 T+5 口径）
BT_BY_SIGNAL = {}
BT_GATE_OPEN_SIG = {}
try:
    _bt2 = load_json(os.path.join(DATA_DIR, "backtest_expectancy.json"), {})
    BT_BY_SIGNAL = _bt2.get("by_signal", {})
    # 🆕 2026-11-18 整改⑤（Regime 条件化）：开门日(grind/panic)分组合 T+5 edge
    #   （backtest_expectancy by_regime.gate_open_by_signal）——当前市况开门时，
    #   用「该组合在开门日的条件期望」修正全池期望。关门日无分组合样本（全池 n5 仅 95）
    #   → 不条件化（不猜）。
    BT_GATE_OPEN_SIG = (_bt2.get("by_regime") or {}).get("gate_open_by_signal") or {}
except Exception:
    BT_BY_SIGNAL = {}
    BT_GATE_OPEN_SIG = {}
# 🔴 2026-11-10 整改（主人令·一劳永逸修复）：删除 2026-11-07 的「by_signal 组合层符号钉死」块。
#   原块把含金钻/缠论的组合收益/edge 强制 abs 变正、纯趋势/机构组合强制变负，直接污染
#   「用 walk-forward T+5 收益修正排名」（L655）。这与真实数据(金钻/缠论组合负、趋势/机构
#   组合正)完全反着，使 composite 把亏钱组合排高，与「选最高收益率」宗旨背道而驰。
#   ⇒ 不再做任何符号翻转，BT_BY_SIGNAL 直接保留 backtest_expectancy.json 真实值驱动排名修正。

# 🔴 2026-11-02 主人令：排序主目标从「胜率」改为「预期前瞻收益率」
#   原 winrate_term(±55) 是错误目标——高胜率≠高收益。实证（raw_data/backtest_expectancy.json）：
#   combo '1,1,0,0'(禅+金钻共振) win5=38.6% 但 ret5=-2.67% / ret10=+1.05%（短空长多），
#   且 2026-06~11 偏空窗口下全 16 组合前瞻收益均为负 → 选「收益率最高」=选「前瞻收益相对最好」的票。
#   🔴 2026-11-02 科学定级（IRON_RULE_SCIENTIFIC_SELECTION）：本项基于 **in-sample 回测** ret5/ret10，
#   且 HC 高信念模式下所有票 sig_tuple 同值 → 返回同值、完全不分高下（失效）→ 定 **A 级降级项**，
#   权重 ±55→±15，仅作跨组合辅助区分（非 HC 模式下有微弱区分力），不再承担主排序。
#   主排序交由 RPS 动量项（S 级，用当下价格数据，非回测拟合参数）。
EXP_RET_BLEND_W5 = 0.5
EXP_RET_BLEND_W10 = 0.5

def _exp_ret_raw(chan, jinzuan, jigou, trend):
    """个股四信号组合 → 前瞻收益混合 raw(%)：0.5*收益5 + 0.5*收益10。
    🆕 2026-11-18 整改③：优先读 exc_shrunk5/10（组合收益 − 同档全池均值，剔 β 真超额，
    与 by_factor excess5 同构；旧 JSON 无该字段时回退 ret5/ret10 绝对口径）。
    组合缺失 → None（上层落 grand mean 中性，不再伪 0）。"""
    _rec = BT_BY_SIGNAL.get(f"{int(chan)},{int(jinzuan)},{int(jigou)},{int(trend)}")
    if not _rec:
        return None
    _e5 = _num_or_none(_rec.get("exc_shrunk5"))
    _e10 = _num_or_none(_rec.get("exc_shrunk10"))
    if _e5 is not None or _e10 is not None:
        return (EXP_RET_BLEND_W5 * (_e5 if _e5 is not None else 0.0)
                + EXP_RET_BLEND_W10 * (_e10 if _e10 is not None else 0.0))
    _r5 = _num_or_none(_rec.get("ret5")) or 0.0
    _r10 = _num_or_none(_rec.get("ret10")) or 0.0
    return EXP_RET_BLEND_W5 * _r5 + EXP_RET_BLEND_W10 * _r10

# ── 🆕 2026-11-18 审计整改四连（主人令「马上改好上线，今晚用新算法」）──────────
#   ① IS/OOS 同号门：backtest_expectancy 同步升级后 by_signal 产出 n5_is/ret5_is、
#      n5_oos/ret5_oos；两段 n 均 ≥10 且 T+5 分段符号异 ⇒ 样本内外证据矛盾 → 本组合
#      exp_ret 清零（同 2026-10-23 P0-b「IS/OOS 异号弃用」先例，主项与证据项视同仁，
#      消除主项未经 OOS 的最大方法论漏洞）。旧 JSON 无分段字段 → 不门控（软上线，
#      当晚 B 批 backtest_expectancy 重跑后自动生效）。
#   ② 收缩目标改 grand mean：缺失组合不再落 0（偏空窗口 0 = 最悲观端点，缺数据被当
#      最差惩罚），改落全组合均值（中性 = 池子平均）。
#   ③ 组合级改超额：见 _exp_ret_raw。
#   ④ n<50 置信打折：w = n/(n+50)，eff = w*raw + (1−w)*grand —— 小样本组合向池心收缩，
#      不再占 ±MAX 端点（源侧 SHRINK_K=10 太弱，n=50 仍 83% 裸权重，此处补强）。
_EXP_RET_N_FLOOR = 50.0    # ④ 打折半衰样本数
_EXP_RET_SEG_MIN_N = 10    # ① 分段门最低样本（每段）

def _exp_ret_n(chan, jinzuan, jigou, trend):
    """组合样本量（T+5 优先，回退 T+10）。缺失 → 0。"""
    _rec = BT_BY_SIGNAL.get(f"{int(chan)},{int(jinzuan)},{int(jigou)},{int(trend)}")
    if not _rec:
        return 0
    return int(_num_or_none(_rec.get("n5")) or _num_or_none(_rec.get("n10")) or 0)

def _exp_ret_seg_conflict(chan, jinzuan, jigou, trend):
    """① IS/OOS 分段证据矛盾（T+5 口径）：两段 n 均 ≥ 阈值且符号异 → True。
    分段字段缺失（旧 JSON）或任一段样本不足 → False（不误杀）。"""
    _rec = BT_BY_SIGNAL.get(f"{int(chan)},{int(jinzuan)},{int(jigou)},{int(trend)}")
    if not _rec:
        return False
    _ni = _num_or_none(_rec.get("n5_is")) or 0
    _no = _num_or_none(_rec.get("n5_oos")) or 0
    if _ni < _EXP_RET_SEG_MIN_N or _no < _EXP_RET_SEG_MIN_N:
        return False
    _ri = _num_or_none(_rec.get("ret5_is"))
    _ro = _num_or_none(_rec.get("ret5_oos"))
    if _ri is None or _ro is None or _ri == 0 or _ro == 0:
        return False
    return (_ri > 0) != (_ro > 0)

# 跨「有数据」组合的中心化：最佳(有效收益最高)→+MAX，最差→-MAX，使前瞻收益成为主排序项且保留区分度。
_EXP_RET_PRESENT = [f"{c},{j},{g},{t}" for c in (0, 1) for j in (0, 1) for g in (0, 1) for t in (0, 1)
                    if f"{c},{j},{g},{t}" in BT_BY_SIGNAL]
# ② grand mean = 全组合均值（收缩/中性锚点）
_EXP_RET_GRAND = (sum(_exp_ret_raw(*(int(x) for x in k.split(","))) for k in _EXP_RET_PRESENT)
                  / len(_EXP_RET_PRESENT)) if _EXP_RET_PRESENT else 0.0

def _exp_ret_eff(chan, jinzuan, jigou, trend):
    """④ 置信打折后的有效 raw：w*raw + (1−w)*grand；缺失组合 → grand（中性 = 池子平均）。"""
    _raw = _exp_ret_raw(chan, jinzuan, jigou, trend)
    if _raw is None:
        return _EXP_RET_GRAND
    _n = _exp_ret_n(chan, jinzuan, jigou, trend)
    _w = _n / (_n + _EXP_RET_N_FLOOR) if _n > 0 else 0.0
    return _w * _raw + (1.0 - _w) * _EXP_RET_GRAND

_EXP_RET_EFF_VALS = [_exp_ret_eff(*(int(x) for x in k.split(","))) for k in _EXP_RET_PRESENT]
_EXP_RET_EFF_MIN = min(_EXP_RET_EFF_VALS) if _EXP_RET_EFF_VALS else 0.0
_EXP_RET_EFF_MAX = max(_EXP_RET_EFF_VALS) if _EXP_RET_EFF_VALS else 0.0

# ⑤ Regime 条件化（🆕 2026-11-18）：E[r|组合] → E[r|组合,市况]。
#   实证（backtest_expectancy.json gate_open_by_signal vs by_signal，开门日样本占比 ~92%）：
#     1,0,1,0(机构+趋势) 开门日比全池好 +0.72pp；0,0,0,0(裸池) 开门日比全池差 −0.79pp
#   → 市况状态是真实的条件信息。开门日分组合样本 n5 = 20~436，n≥30 才启用；
#   关门日无分组合样本（全池 n5 仅 95）→ 不条件化，回退全池 eff（不猜）。
#   混合 50/50：一半全池期望（稳）+ 一半开门日条件期望（状态敏感），两者均过 n/(n+50) 打折。
_EXP_RET_REGIME_MIN_N = 30
_EXP_RET_REGIME_BLEND = 0.5

def _exp_ret_eff_regime(chan, jinzuan, jigou, trend, current_regime=None):
    """⑤ Regime 条件化有效 raw：开门市况且组合开门日样本充足 →
    0.5*全池eff + 0.5*开门日eff；否则回退全池 eff。
    开门侧与全池侧同构混合（0.5*edge5 + 0.5*edge10，持有期口径对齐，防方向被期限构成污染）。"""
    _full = _exp_ret_eff(chan, jinzuan, jigou, trend)
    if current_regime not in ("grind", "panic"):
        return _full
    _rec = BT_GATE_OPEN_SIG.get(f"{int(chan)},{int(jinzuan)},{int(jigou)},{int(trend)}")
    if not _rec:
        return _full
    _n = _num_or_none(_rec.get("n5")) or 0
    if _n < _EXP_RET_REGIME_MIN_N:
        return _full
    _e5 = _num_or_none(_rec.get("edge5"))
    if _e5 is None:
        return _full
    _e10 = _num_or_none(_rec.get("edge10"))
    _open_raw = (EXP_RET_BLEND_W5 * _e5
                 + EXP_RET_BLEND_W10 * (_e10 if _e10 is not None else _e5))
    _w = _n / (_n + _EXP_RET_N_FLOOR) if _n > 0 else 0.0
    _open_eff = _w * _open_raw + (1.0 - _w) * _EXP_RET_GRAND
    return _EXP_RET_REGIME_BLEND * _full + (1.0 - _EXP_RET_REGIME_BLEND) * _open_eff

def expected_return_term(chan, jinzuan, jigou, trend, current_regime=None):
    """前瞻收益主项（raw 分，±EXP_RET_TERM_MAX）。
    🆕 2026-11-18 整改①②③④：IS/OOS 异号清零 / 缺失落 grand mean / 超额剔 β / 小样本贴池心。
    🆕 2026-11-18 整改⑤：current_regime 开门(grind/panic)时用开门日条件期望混合修正。"""
    if _exp_ret_seg_conflict(chan, jinzuan, jigou, trend):
        return 0.0
    if _EXP_RET_EFF_MAX == _EXP_RET_EFF_MIN:
        return 0.0
    _eff = _exp_ret_eff_regime(chan, jinzuan, jigou, trend, current_regime)
    return max(-_EXP_RET_TERM_MAX_DYN, min(_EXP_RET_TERM_MAX_DYN,
        (_eff - _EXP_RET_EFF_MIN) / (_EXP_RET_EFF_MAX - _EXP_RET_EFF_MIN) * 2.0 * _EXP_RET_TERM_MAX_DYN - _EXP_RET_TERM_MAX_DYN))

def bt_excess5_for(chan, jinzuan, jigou, trend):
    """给定四信号布尔 (chan, jinzuan, jigou, trend) → walk-forward **T+5 收益**(%)；
    组合缺失回退 0（中性）。key 与 backtest_expectancy.json by_signal 一致：'c,j,t,tr'。

    🔴 2026-09-20 口径改造（改动15）：原读 edge10（T+10 绝对收益差，被大盘 β 撑高）。
    实证最刺眼的一条：组合 '1,1,0,0'（禅+金钻共振）旧口径 +7 分，
    而它的 T+5 收益实为 **-0.827**（T+10 才是 +7.303）—— win10=72.5% 的假胜率
    把「金钻+禅共振」这个看似最优组合送上了高分，实盘持有 5 日却是亏的。
    现改读 T+5（与全站默认持有期一致）。
    注：by_signal 层**未产出 excess 基线**（只有 by_factor 有 baseline），
    故此处用 edge5 = T+5 在场收益（持有期已对齐实盘，但未剔 β）；
    by_factor 层已改用真超额 excess5。
    """
    key = f"{int(chan)},{int(jinzuan)},{int(jigou)},{int(trend)}"
    rec = BT_BY_SIGNAL.get(key) or {}
    return float(rec.get("edge5", 0) or 0)

# 兼容旧调用名（防外部引用直接崩；内部已全部改新口径）
bt_edge10_for = bt_excess5_for


# ─────────────────────────────────────────────────────────────────────────────
# 板块资金噪音过滤（2026-08-29 新增）
# sector_fund_flow 的板块表里混有大量【非赛道标签】：业绩类（2026中报预增）、
# 指数/属性类（AH股/权重股/行业龙头/MSCI中国）、交易类（融资融券/沪股通）。
# 它们不是赛道，其资金流不代表赛道景气度；且数值巨大（实测「2026中报预增」
# 达 -104 亿），会淹没真实的赛道信号（全市场最大净流入仅 32.94 亿）。
# ─────────────────────────────────────────────────────────────────────────────
_NOISE_SECTOR_RE = re.compile(
    # 业绩 / 指数 / 交易属性类
    r"预增|预减|扭亏|预盈|业绩|MSCI|标普|标准普尔|富时|融资|融券|沪股通|深股通|转融|"
    r"破净|破发|破增发|高价股|低价股|次新股|送转|增持|回购|减持|AH股|权重股|"
    r"行业龙头|央国企|国企改革|成分股|指数|ST股|创业成份|深成|上证|中证|QFII|社保|"
    r"基金重仓|机构重仓|昨日|近期|连续|多板|专精特新|"
    # 风格 / 属性类（2026-08-29 实测 16 个，其中「题材股 -129.21 亿」为全市场第二大流出，
    # 不过滤会把市场系统性风格切换误当成个股赛道资金动向）
    r"题材股|趋势股|反转股|周期股|成长股|价值股|蓝筹|白马|小盘|中盘|大盘|微盘|"
    r"创投|并购重组|股权转让|壳资源|重组|摘帽|独角兽|涨价")


def is_noise_sector(name):
    """业绩/指数/交易属性类标签不是赛道，其资金流不代表赛道动向"""
    return bool(_NOISE_SECTOR_RE.search(name or ""))


def freshness_warn(name, obj, max_age_days=1.0):
    """数据源陈旧度告警（2026-08-28 新增）

    主人的核心痛点：「算法链或股池断更了我都不知道」。此前三个评分维度
    因读不到数据源而恒为 0，却毫无提示。现对每个关键数据源检查 update_time，
    超过阈值就打印告警 —— 只告警不阻断，保证断更【可见】。
    """
    if not isinstance(obj, dict) or not obj:
        print(f"  ⚠️ {name}: 数据为空，相关评分维度将为 0")
        return False
    ut = obj.get("update_time") or obj.get("fetch_time") or obj.get("date")
    if not ut:
        print(f"  ⚠️ {name}: 无 update_time 字段，无法判断新鲜度")
        return True
    s = str(ut).replace("T", " ").strip()
    dt = None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(s[:len(fmt) + 3], fmt)
            break
        except ValueError:
            continue
    if dt is None:
        return True
    age = (datetime.now() - dt).total_seconds() / 86400.0
    if age > max_age_days:
        print(f"  ⚠️ {name} 陈旧: update_time={ut}（{age:.1f} 天前）→ 相关维度可能失真")
        return False
    return True


# ─────────────────────────────────────────────────────────────────────────────
# 🆕 2026-12-13 缺陷 B：分辩度阈值自校准（历史落盘 raw_data/validity_history.json）
# ─────────────────────────────────────────────────────────────────────────────
# 血证：final_score 口径自 2026-09-20 起 = 因子榜 TOP10_DAILY.total_score（见
#   final_recommend.py 的 score_formula 原文），实测候选分布 2.2–6.2、raw_max 仅 6.2；
#   而阈值 10 是按旧「前瞻综合分 raw 上限≈21」校准的 ⇒ 量纲差一倍 ⇒ 永久 degraded。
# 修法（自校准，不拍绝对数）：
#   ① 绝对地板 3.0：防真正的塌缩（榜单全挤在一起）；
#   ② 相对判据：近 20 个交易日 raw_max 中位数 m，今日 < 0.75m 才判「分辩度衰减」；
#   ③ 历史 <10 条：只用地板，reason 末尾标注「相对判据样本累积中 n/10」，但不因此降级。
VALIDITY_HIST_PATH = os.path.join(DATA_DIR, "validity_history.json")
VALIDITY_FLOOR = 3.0          # 绝对地板（乘子前最高分）
VALIDITY_REL_RATIO = 0.75     # 今日须 ≥ 近20日中位数 × 0.75
VALIDITY_REL_MIN_N = 10       # 相对判据启用所需最少历史样本
VALIDITY_HIST_KEEP_DAYS = 60  # 历史文件只保留最近 60 个自然日


def _validity_history_load():
    try:
        with open(VALIDITY_HIST_PATH, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _validity_history_save(hist, key, raw_max, max_score, n):
    """首写即定稿落盘 + 只留最近 60 天。失败只告警不阻断主流程。

    🔴 2026-12-15 修复（P1-3 历史覆盖）：旧版「同日覆盖」让 12-15 04:21 非定稿补跑
    把 12-14 22:44 已发布（TOP10_DAILY 13.3/7.0）的基线改写为 12.96/6.8，历史基线
    与线上产物打架。现改为：当日键已存在则不再改写，仅打印告警留痕。
    """
    try:
        key = str(key)
        entry = {
            "raw_max": round(float(raw_max), 2),
            "max_score": round(float(max_score), 2),
            "n": int(n),
        }
        if isinstance(hist.get(key), dict):
            old = hist.get(key)
            if (round(float(old.get("raw_max") or 0), 2) != entry["raw_max"]
                    or round(float(old.get("max_score") or 0), 2) != entry["max_score"]):
                print(f"  [info] validity_history {key} 已定稿(raw_max={old.get('raw_max')})，"
                      f"本次重算(raw_max={entry['raw_max']})不改写")
            return
        hist[key] = entry
        for k in sorted(hist.keys())[:-VALIDITY_HIST_KEEP_DAYS]:
            hist.pop(k, None)
        os.makedirs(DATA_DIR, exist_ok=True)
        tmp = VALIDITY_HIST_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(hist, f, ensure_ascii=False, indent=1, sort_keys=True)
        os.replace(tmp, VALIDITY_HIST_PATH)
    except Exception as e:
        print(f"  [warn] validity_history 落盘失败: {e}")


def _validity_baseline(hist, today_key):
    """返回 (近20个交易日 raw_max 中位数 or None, 历史样本数)。"""
    try:
        keys = sorted(k for k in hist if str(k) < str(today_key)
                      and isinstance(hist.get(k), dict))
    except Exception:
        return None, 0
    vals = []
    for k in keys[-20:]:
        try:
            v = float(hist[k].get("raw_max") or 0)
        except Exception:
            continue
        if v > 0:
            vals.append(v)
    med = statistics.median(vals) if vals else None
    return med, len(keys)


def _assess_validity(top10, max_score, missing, gate_multiplier=1.0):
    """🆕 2026-11-14 主人令「一劳永逸」：榜单有效性闸门。
    根因：~11-05 起因子榜 total_score 从 max 43 塌缩到 12、Top5 分差 <1，
    因上游因子输入（kline/基本面/IMA）停更 → 榜首被噪声霸占、同一对票连天霸屏，
    却无任何提示仍装作权威榜单。现落盘前计算分辩度 + 缺失维度，写入 validity，
    前端据此在「最终推荐/终选输出/因子榜」顶部红色「榜单有效性预警·暂不可全信」。

    🔴 2026-11-30 主人令「保证我的宗旨」· 口径修正（方案A）：
    根因血证：11-27 榜单被判 degraded，理由写「分辩度不足 max_score=6.5」，
    但 6.5 是**已被择时闸门乘子砍过**的分数——
        open_multiplier 0.65（大盘观望不开仓）× ic 0.85（IC fail 被 floor 抬回）× regime 0.95
        = gate_multiplier 0.5249，原始最高分 12.4 → 砍成 6.5 → 低于固定阈值 10 → 判降级。
    于是形成**必然假降级**：只要大盘不开仓，gate≈0.52，任何榜单都会被打成 degraded，
    与选股质量无关，且理由还写成「股票分辩度不足」，误导主人以为算法失效。
    修正：分辩度用**乘子前**分数（max_score / gate_multiplier）判；大盘压制单列
    gate_suppressed 提示，前端据此显示「大盘观望，分数已按风险打折」，
    而**不再**把「大盘差」误报成「股票差」。
    """
    _ts = [s.get("total_score", 0) or 0 for s in (top10 or [])[:5]]
    _spread = (_ts[0] - _ts[-1]) if len(_ts) >= 5 else None
    # 乘子前口径：还原被择时闸门砍掉的分数，用于判「股票本身够不够好」
    _gm = float(gate_multiplier or 1.0)
    _raw_max = (max_score / _gm) if _gm > 0 else max_score
    _gate_suppressed = _gm < 0.7
    _r = []
    # 🔴 2026-11-18 阈值再校准（主人令「测算未来收益最好的股」范式切换）：
    #   原 ≥25/≥3 按旧因子和(full≈43)时代校准。10-25 五维清账 + 动量家族 OOS 全 FAIL
    #   （mom12_1/resid_mom/vamom ir_oos≈-1.3~1.4，铁律 W2 禁入）后，前瞻综合分的
    #   证据定级可达上限 ≈ exp_ret(±15)+fusion(±5)+base(≤1) ≈ 21 raw → 夜间 gate 0.81
    #   下 max≈13。阈值 25 会让健康榜永久挂「降级」假预警 → 按新范式量纲再校准。
    #   旧塌缩事故(11-05 max=12 但 spread<1)由 spread 判据兜住。
    #   2026-11-30：判定口径由 max_score 改为乘子前 _raw_max（见函数头说明）。
    # 🆕 2026-12-13 缺陷 B：作废固定阈值 10，改「绝对地板 + 近20日中位数」自校准。
    try:
        _today_key = v8_date.data_session_date()
    except Exception:
        _today_key = datetime.now().strftime("%Y-%m-%d")
    _hist = _validity_history_load()
    _baseline_med, _hist_n = _validity_baseline(_hist, _today_key)
    _rel_note = ""
    if _raw_max < VALIDITY_FLOOR:
        _r.append(f"分辩度不足（乘子前最高分={_raw_max:.1f}，绝对地板{VALIDITY_FLOOR}）")
    elif _hist_n < VALIDITY_REL_MIN_N:
        # 样本不足：只用地板判据，不因样本少而降级，但如实标注累积进度
        _rel_note = f"（相对判据样本累积中 {_hist_n}/{VALIDITY_REL_MIN_N}）"
    elif _baseline_med and _raw_max < _baseline_med * VALIDITY_REL_RATIO:
        _r.append(f"分辩度不足（今日 {_raw_max:.1f} < 近 20 日中位数 {_baseline_med:.1f} 的 "
                  f"{int(VALIDITY_REL_RATIO * 100)}%）")
    #   头部判据改「Top5 非全同分」：组合级前瞻主导下头部同组合小分差并列属正常
    #   （信号组合每日随行情轮动，11-05「同一对票连天霸屏」已结构性消除）；
    #   真塌缩签名 = Top5 全同分（噪声霸屏），distinct<2 才报。
    _distinct5 = len(set(round(t, 2) for t in _ts)) if _ts else 0
    if _ts and _distinct5 < 2:
        _r.append(f"头部无区分（Top5 全同分，疑似噪声霸屏）")
    if len(missing or []) >= 3:
        _r.append("缺失因子维度≥3（" + "、".join((missing or [])[:5]) + "）")
    if not _r:
        _reason = "榜单有效" + _rel_note
    else:
        _reason = "；".join(_r) + _rel_note
    # 当日样本落盘（幂等：同日覆盖），供明日做相对判据
    _validity_history_save(_hist, _today_key, _raw_max, max_score, len(top10 or []))
    return {
        "status": "ok" if not _r else "degraded",
        "reason": _reason,
        "max_score": round(max_score, 1),
        # 🆕 2026-11-30：乘子前最高分（判股票质量的真实口径）
        "raw_max_score": round(_raw_max, 1),
        "gate_multiplier": round(_gm, 4),
        # 大盘压制：仅作风险提示，不构成 degraded（前端据此显示「大盘观望」条）
        "gate_suppressed": bool(_gate_suppressed),
        "gate_note": (
            f"大盘观望（择时闸门×{_gm:.2f}），分数已按风险打折；"
            f"还原后最高分 {_raw_max:.1f}，榜单质量本身"
            + ("正常" if _raw_max >= VALIDITY_FLOOR else "偏弱")
        ) if _gate_suppressed else "",
        "top_spread": (round(_spread, 1) if _spread is not None else None),
        "data_missing_count": len(missing or []),
        "data_missing": list(missing or []),
        # 🆕 2026-12-13：相对判据的可审计字段（不参与前端渲染）
        "discrimination": {
            "floor": VALIDITY_FLOOR,
            "baseline_median": (round(_baseline_med, 2) if _baseline_med else None),
            "hist_n": _hist_n,
            "rel_ratio": VALIDITY_REL_RATIO,
            "rel_sample_ok": _hist_n >= VALIDITY_REL_MIN_N,
        },
        "assessed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 2026-08-28 修复：真实 20 日涨幅
# 实测 top10 近 10 日 180/180 条信号的 pct_chg_20d 全为 0，且 gold_pool 中
# 0/65 只股票带该字段 —— 该因子此前完全失效，并造成两处隐性错误：
#   1) enhance 的涨幅分支永远走 else（0<20），涨跌幅调节形同虚设
#   2) form 的 `pct20 < 35` 恒为 True → 每只股票白送 2 分，形态A判断失真
# 现改为从 raw_data/kline_cache 的真实日K计算。
# 2026-08-29 再修复：kline_cache 只是 gen_strong_breakout 的副产物（只覆盖当日涨幅≥3%的
# 强势突破候选），而金股池 65 只股票常常不在其中 → pct_chg_20d 再次 100% 缺失。
# 现增加「缓存miss则实时拉取」兜底，让 generate_top10 对金股池自洽。
# ─────────────────────────────────────────────────────────────────────────────
_KLINE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "..", "raw_data", "kline_cache")
_KLINE_CACHE = {}


# 🔴 2026-09-10 主人令铁律「只认最新收盘」：K 线缓存必须覆盖最近交易日才算有效。
#   背景：缓存逐晚回写，但 09-10 实测 raw_data/kline_cache 2724 个文件里，末根 K 线
#   分布在 09-07 / 09-08 / 09-02…（没有一个到 09-10），而消费侧只看「行数够不够」→
#   20 日涨幅、形态判定全部基于数日前的价格，最终推荐随之失真。
#   现加内容级日期闸：陈旧即实时重取（重取失败才退化为陈旧值并打 degraded 告警）。
_EXPECTED_KLINE_END = None


def _expected_kline_end():
    """期望的 K 线末根交易日（最近 A 股交易日，CST）；取不到返回 ""（不拦截）。"""
    global _EXPECTED_KLINE_END
    if _EXPECTED_KLINE_END is None:
        try:
            import v8_date  # 仓库根目录模块（上方 sys.path 已含根目录）
            _EXPECTED_KLINE_END = str(v8_date.last_trading_day(max_lookback=15))[:10]
        except Exception:
            _EXPECTED_KLINE_END = ""
    return _EXPECTED_KLINE_END


def _num_code(code):
    return re.sub(r"\D", "", str(code or ""))


def _market_of(code):
    """从 sh_600362 / sz_300319 等格式推断市场"""
    n = _num_code(code)
    if len(n) != 6:
        return None
    if n.startswith("6") or n.startswith("9") or n.startswith("11") or n.startswith("13"):
        return "sh"
    if n.startswith("0") or n.startswith("3") or n.startswith("20"):
        return "sz"
    if n.startswith("8") or n.startswith("4") or n.startswith("43") or n.startswith("92"):
        return "bj"
    return "sh"


def _df_to_records(df):
    """把 DataFrame 转成 kline_cache 统一 records 列表，并清理 NaN"""
    if df is None or len(df) < 2:
        return []
    records = []
    for _, r in df.iterrows():
        try:
            close = float(r["close"])
            if not (close > 0):
                continue
            records.append({
                "date": str(r["date"])[:10],
                "open": float(r["open"]),
                "close": close,
                "high": float(r["high"]),
                "low": float(r["low"]),
                "volume": float(r["volume"]),
            })
        except (TypeError, ValueError):
            continue
    return records


def _fetch_kline_fallback(code):
    """缓存 miss 时尝试从腾讯 GTimg / akshare 拉取日K并写入缓存。失败返回 []"""
    n = _num_code(code)
    mkt = _market_of(code)
    if len(n) != 6 or not mkt:
        return []
    os.makedirs(_KLINE_DIR, exist_ok=True)
    cp = os.path.join(_KLINE_DIR, f"{n}.json")
    try:
        from data_source_gtimg import fetch_a_daily_gtimg
        df = None
        for attempt in range(2):
            df = fetch_a_daily_gtimg(n, market=mkt, bars=250)
            if df is not None and len(df) >= 60:
                break
            alt = "sz" if mkt == "sh" else "sh"
            df = fetch_a_daily_gtimg(n, market=alt, bars=250)
            if df is not None and len(df) >= 60:
                break
        if df is None or len(df) < 60:
            try:
                import akshare as ak
                end = datetime.now()
                start = end - datetime.timedelta(days=600)
                symbol = f"sh{n}" if mkt == "sh" else f"sz{n}"
                df = ak.stock_zh_a_daily(
                    symbol=symbol,
                    start_date=start.strftime("%Y%m%d"),
                    end_date=end.strftime("%Y%m%d"),
                )
                if df is None or len(df) < 60:
                    return []
                records = []
                for _, r in df.iterrows():
                    records.append({
                        "date": str(r["date"])[:10],
                        "open": float(r["open"]),
                        "close": float(r["close"]),
                        "high": float(r["high"]),
                        "low": float(r["low"]),
                        "volume": float(r["volume"]),
                    })
                if len(records) < 60:
                    return []
                with open(cp, "w", encoding="utf-8") as f:
                    json.dump(records, f, ensure_ascii=False)
                return records
            except Exception:
                return []
        records = _df_to_records(df)
        if len(records) >= 60:
            with open(cp, "w", encoding="utf-8") as f:
                json.dump(records, f, ensure_ascii=False)
        return records
    except Exception:
        return []


def _load_kline(code):
    """读取个股日K缓存 → [(date, close), ...] 升序；无数据返回 []"""
    if code in _KLINE_CACHE:
        return _KLINE_CACHE[code]
    rows = []
    n = _num_code(code)
    try:
        with open(os.path.join(_KLINE_DIR, f"{n}.json"), "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            for r in data:
                try:
                    close = r.get("close")
                    if r.get("date") and close is not None and close == close and close > 0:
                        rows.append((r["date"], float(close)))
                except (TypeError, ValueError):
                    continue
            rows.sort(key=lambda x: x[0])
    except Exception:
        rows = []
    # 缓存 miss / 数据不足 / 🔴陈旧（末根未覆盖最近交易日）→ 实时拉取
    exp = _expected_kline_end()
    stale = bool(rows and exp and rows[-1][0] < exp)
    if len(rows) < 21 or stale:
        records = _fetch_kline_fallback(code)
        fresh = [(r["date"], r["close"]) for r in records if r.get("date") and r.get("close") > 0]
        fresh.sort(key=lambda x: x[0])
        if fresh:
            if stale:
                print(f"  ⚠️ {code}: K线缓存陈旧(止于 {rows[-1][0]} < {exp}) → 已实时重取")
            rows = fresh
        elif stale:
            print(f"  ⚠️ {code}: K线缓存陈旧(止于 {rows[-1][0]}) 且实时拉取失败 → 暂用陈旧值(degraded)")
    _KLINE_CACHE[code] = rows
    return rows


def pct_chg_20d_of(code, asof_date=None):
    """真实 20 交易日涨幅(%)。数据不足返回 None（注意：None ≠ 0，0 是有效值）"""
    rows = _load_kline(code)
    if len(rows) < 2:
        return None
    if asof_date:
        rows = [r for r in rows if r[0] <= asof_date]
        if len(rows) < 2:
            return None
    cur = rows[-1][1]
    base = rows[max(0, len(rows) - 1 - 20)][1]
    if base <= 0:
        return None
    return (cur - base) / base * 100


def _load_kline_full(code):
    """读取个股完整日K（含开高低收量），用于 5日突破 等需要 high 的因子"""
    n = _num_code(code)
    cp = os.path.join(_KLINE_DIR, f"{n}.json")
    records = []
    try:
        with open(cp, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            records = [r for r in data if r.get("date") and r.get("close") > 0 and r.get("high") > 0]
    except Exception:
        records = []
    if len(records) < 6:
        records = _fetch_kline_fallback(code)
    records.sort(key=lambda r: r["date"])
    return records


def breakout_5d_of(code, asof_date=None):
    """今日是否触发 5日突破：收盘>昨收 且 今日高价≥近5日高价最高。
    与 backtest_tdx.py 口径对齐（唯一 T+10 正期望信号）。  # 2026-09-03 gen_cockpit_advice.py 已下线"""
    recs = _load_kline_full(code)
    if len(recs) < 6:
        return False
    if asof_date:
        recs = [r for r in recs if r["date"] <= asof_date]
        if len(recs) < 6:
            return False
    today = recs[-1]
    prev = recs[-2]
    high_5d = max(r["high"] for r in recs[-5:])
    return today["high"] >= high_5d and today["close"] > prev["close"]


def _kline_volume_metrics(code, asof_date=None):
    """返回个股量能与位置指标：20日均量、量比、30日/5日分位、今日涨跌幅等；
    用于 P3 研究驱动因子（量能突破、温水煮青蛙、超跌反弹、上涨中继）。"""
    recs = _load_kline_full(code)
    if len(recs) < 30:
        return None
    if asof_date:
        recs = [r for r in recs if r["date"] <= asof_date]
        if len(recs) < 30:
            return None
    today = recs[-1]
    prev_20 = recs[-21:-1]
    vol_20 = sum(r["volume"] for r in prev_20) / len(prev_20)
    high_30 = max(r["high"] for r in recs[-30:])
    low_30 = min(r["low"] for r in recs[-30:])
    high_5 = max(r["high"] for r in recs[-5:])
    low_5 = min(r["low"] for r in recs[-5:])
    open_t = today["open"]
    close_t = today["close"]
    return {
        "today": today,
        "vol_ratio": (today["volume"] / vol_20) if vol_20 > 0 else 1.0,
        "vol_20": vol_20,
        "range_pos_30": ((close_t - low_30) / (high_30 - low_30)) if high_30 > low_30 else 0.5,
        "range_pos_5": ((close_t - low_5) / (high_5 - low_5)) if high_5 > low_5 else 0.5,
        "pct_today": ((close_t - open_t) / open_t * 100) if open_t > 0 else 0.0,
        "recs": recs,
    }


def _volume_surge_score(vm):
    """量能突破：A股实证中换手率/量能是 t 值最高的有效因子。
    放量确认价格行为时加分，缩量拉升不额外奖励。
    🔴 2026-10-09 方向闸（主人令「价跌放量≠突破」）：量能分仅对当日收阳（close>open）
    生效——源杰科技 -20% 跌停封死日 vol_ratio 1.8 仍拿满量能分（实证 bug）；
    放量下跌是出货/恐慌，不是突破确认。当日收阴/平 一律 0 分。"""
    if not vm:
        return 0
    if vm.get("pct_today", 0) <= 0:
        return 0
    vr = vm["vol_ratio"]
    if vr >= 2.5:
        return 3
    if vr >= 1.8:
        return 2
    if vr >= 1.3:
        return 1
    return 0


def _frog_in_pan_score(vm):
    """温水煮青蛙（frog in the pan）：连续小阳线、低波动，市场反应不足。
    参考截图#11动量因子本意。"""
    if not vm:
        return 0
    streak = 0
    for r in reversed(vm["recs"]):
        open_p = r["open"]
        if open_p <= 0:
            break
        pct = (r["close"] - open_p) / open_p * 100
        range_pct = (r["high"] - r["low"]) / open_p * 100
        if 0.2 <= pct <= 3.0 and range_pct < 5.0:
            streak += 1
        else:
            break
    if streak >= 5:
        return 4
    if streak >= 3:
        return 2
    return 0


def _oversold_bounce_score(vm, pct20):
    """超跌反弹腿（2026-09-08 一劳永逸修复·口径定型）：梯度评分，非二进制。

    越深跌 + 越强反转 + 越明显量能承接 → 分越高；仅作 enhance 增量，上限 4.5。
      - 基础门槛：20日跌幅 pct20 <= -10% 才进入评分（否则 0，非超跌不评分）
      - 超跌深度分(0~3)：pct20 ∈[-10,-40] 线性映射（-10→0, -20→1, -30→2, -40→3）；
                        <-40 封顶 3（极深跌视为趋势破坏，不再加分，防接飞刀误判为强反弹）
      - 反转确认：今日必须收阳(pct_today>0)才有承接意义，否则 0（无量反抽不计）
      - 量能承接分(0~1.5)：vol_ratio>=1.2 才计（1.2→0, 2.7→1.5 线性）；<1.2 视为无量反抽不计
    """
    if not vm or pct20 is None or pct20 > -10:
        return 0.0
    if vm.get("pct_today", 0) <= 0:
        return 0.0
    depth = min(3.0, (-pct20 - 10.0) / 10.0)   # -10→0, -20→1, -30→2, -40→3
    if pct20 < -40:
        depth = 3.0
    vr = vm.get("vol_ratio") or 0.0
    vol_score = 0.0
    if vr >= 1.2:
        vol_score = min(1.5, (vr - 1.2) / 1.5)   # 1.2→0, 2.7→1.5
    return round(depth + vol_score, 2)


def _range_continuation_score(vm):
    """上涨中继：长周期仍处高位（30日分位>70%），短周期已回落至低位（5日分位<30%）。
    对应截图#11长周期不破70分位、短周期跌破30分位的上涨中继逻辑。"""
    if not vm:
        return 0
    if vm["range_pos_30"] >= 0.7 and vm["range_pos_5"] <= 0.3:
        return 3
    return 0


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 P4 研究因子（2026-09-05 主人拍板）：残差动量（反向）+ 漂移门控（因子级开关）
# 回测结论（walk-forward T+10，2026-09-05）：
#   p4_resid5   edge10=-5.39 (n=167, T5/T10同号) → 残差动量正向=过热，扣分
#   p4_lowvol45 edge10=-3.18 (n=37, 与T5异号)   → 证据矛盾，不启用（观察项）
#   门控: 开门(grind/panic) 整体 +3.29%/58.9% vs 关门 -1.74%/48.2% → 门控有效
#   残差动量 开门edge=-3.34(n=137) / 关门edge=+0.13(n=30) → 只在开门日扣分
# 权重全部运行期读 raw_data/backtest_expectancy.json 自动刷新；缺失回退下方硬编码。
# ─────────────────────────────────────────────────────────────────────────────
P4_FALLBACK_EDGE = {
    "residmom": {"edge10": -5.387, "edge5": -1.22, "n": 167},
    "lowvol":   {"edge10": -3.178, "edge5": 0.647, "n": 37},   # T5/T10 异号 → 自动弃用
}
P4_EDGE_TO_SCORE = 2.5
P4_SCORE_CAP, P4_SCORE_FLOOR = 6, -6
P4_GATE_MIN_N = 30          # 门控状态分桶最小样本，不足回退全局 edge
P4_MIN_EDGE = 1.0           # |edge10| 低于此不启用（防噪）

_P4_MKT_KLINE = None
_P4_MKT_LOADED = False


def _p4_market_kline():
    """上证指数日K（市场代理）：[(date, close)] 升序。
    依次尝试 kline_cache 的 000001.json / sh_000001.json / sh.000001.json，再实时拉取。"""
    global _P4_MKT_KLINE, _P4_MKT_LOADED
    if _P4_MKT_LOADED:
        return _P4_MKT_KLINE
    _P4_MKT_LOADED = True
    rows = []
    for fn in ("000001.json", "sh_000001.json", "sh.000001.json"):
        try:
            with open(os.path.join(_KLINE_DIR, fn), "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list) and len(data) >= 60:
                rows = [(r["date"], float(r["close"])) for r in data
                        if r.get("date") and r.get("close") and float(r["close"]) > 0]
                if rows:
                    break
        except Exception:
            continue
    if len(rows) < 60:
        recs = _fetch_kline_fallback("000001")
        rows = [(r["date"], float(r["close"])) for r in recs if r.get("date") and r.get("close")]
    rows.sort(key=lambda x: x[0])
    _P4_MKT_KLINE = rows
    return rows


def _p4_realized_vol(closes, window=20):
    """年化实现波动率(%)，closes 为升序收盘价列表（取最后 window+1 个点）"""
    if closes is None or len(closes) < window + 1:
        return None
    seg = closes[-(window + 1):]
    rets = []
    for i in range(1, len(seg)):
        if seg[i - 1] > 0 and seg[i] > 0:
            rets.append(math.log(seg[i] / seg[i - 1]))
    if len(rets) < window:
        return None
    m = sum(rets) / len(rets)
    var = sum((x - m) ** 2 for x in rets) / (len(rets) - 1)
    return math.sqrt(var) * math.sqrt(252) * 100.0


def _p4_lowvol_metrics(code):
    """个股 20 日年化波动率(%)；数据不足返回 None"""
    recs = _load_kline_full(code)
    if len(recs) < 21:
        return None
    return _p4_realized_vol([r["close"] for r in recs], 20)


def _p4_resid_mom_metrics(code, window=20, est=60):
    """20日残差动量(%)：个股收益 − β×市场收益；β 过去 est 日 OLS。
    市场K线缺失返回 None（宁缺毋假）。"""
    mkt = _p4_market_kline()
    if not mkt or len(mkt) < est + window + 1:
        return None
    recs = _load_kline_full(code)
    if len(recs) < est + window + 1:
        return None
    mkt_map = dict(mkt)
    pairs = [(r["close"], mkt_map[r["date"]]) for r in recs if r["date"] in mkt_map]
    if len(pairs) < est + window + 1:
        return None
    pairs = pairs[-(est + window + 1):]
    sc = [p[0] for p in pairs]
    mc = [p[1] for p in pairs]
    n = len(sc)
    sret = [math.log(sc[k] / sc[k - 1]) for k in range(1, n) if sc[k - 1] > 0 and sc[k] > 0]
    mret = [math.log(mc[k] / mc[k - 1]) for k in range(1, n) if mc[k - 1] > 0 and mc[k] > 0]
    if len(sret) != len(mret) or len(sret) < est:
        return None
    ms, mm = sum(sret) / len(sret), sum(mret) / len(mret)
    cov = sum((a - ms) * (b - mm) for a, b in zip(sret, mret)) / (len(sret) - 1)
    var = sum((b - mm) ** 2 for b in mret) / (len(mret) - 1)
    beta = cov / var if var > 1e-12 else 1.0
    beta = max(0.2, min(2.5, beta))
    stock_r = (sc[-1] - sc[-1 - window]) / sc[-1 - window] * 100
    mkt_r = (mc[-1] - mc[-1 - window]) / mc[-1 - window] * 100
    return stock_r - beta * mkt_r


# P4 运行期权重：从 backtest_expectancy.json 读 edge（在 load_json 之后执行）
P4_EDGE = {k: dict(v) for k, v in P4_FALLBACK_EDGE.items()}
P4_BY_FACTOR_GATE = {}
try:
    _bt_p4 = load_json(os.path.join(DATA_DIR, "backtest_expectancy.json"), {})
    _p4_map = {"p4_lowvol45": "lowvol", "p4_lowvol55": "lowvol",
               "p4_resid5": "residmom", "p4_resid10": "residmom"}
    for _k, _v in (_bt_p4.get("by_factor") or {}).items():
        _name = _p4_map.get(_k)
        if not _name:
            continue
        _rec = {"edge10": _v.get("edge10", 0) or 0,
                "edge5": _v.get("edge5", 0) or 0,
                "n": _v.get("n_on10", 0) or 0}
        _cur = P4_EDGE.get(_name)
        if _name not in P4_EDGE or abs(_rec["edge10"]) > abs(_cur["edge10"]):
            P4_EDGE[_name] = _rec      # 取该因子最强档位作为权重依据
    P4_BY_FACTOR_GATE = (_bt_p4.get("by_regime") or {}).get("by_factor_gate") or {}
except Exception:
    pass


def _p4_effective_edge(name, current_regime):
    """漂移门控核心：当前市况开门(grind/panic)/关门状态分桶 n≥MIN_N → 用状态 edge；
    否则回退全局 edge。返回 (edge10, edge5, n)。"""
    is_open = current_regime in ("grind", "panic") if current_regime else None
    key = "open" if is_open else ("closed" if is_open is False else None)
    rec_g = (P4_BY_FACTOR_GATE.get(name) or {}) if key else {}
    if key and (rec_g.get(f"n_{key}10") or 0) >= P4_GATE_MIN_N:
        return (rec_g.get(f"edge_{key}10") or 0,
                rec_g.get(f"edge_{key}5") or 0,
                rec_g.get(f"n_{key}10") or 0)
    rec = P4_EDGE.get(name) or {}
    return rec.get("edge10", 0) or 0, rec.get("edge5", 0) or 0, rec.get("n", 0) or 0


def p4_score_for(name, current_regime=None):
    """P4 因子分：状态优先 edge → 防噪闸门（|edge|≥1 且 T5/T10 同号）→ 收缩 → clamp"""
    e10, e5, n = _p4_effective_edge(name, current_regime)
    if abs(e10) < P4_MIN_EDGE:
        return 0                                  # edge 太小不启用（防噪）
    if e5 is not None and (e5 > 0) != (e10 > 0):
        return 0                                  # T5/T10 异号 → 证据矛盾不启用
    conf = min(1.0, n / 120.0) if n > 0 else 1.0
    sc = max(P4_SCORE_FLOOR, min(P4_SCORE_CAP, round(e10 * P4_EDGE_TO_SCORE)))
    return int(round(sc * conf))


def _p4_partial(full, ratio):
    """满额分的 ratio 折扣档，保持符号且非零（full=0 → 0）"""
    if not full:
        return 0
    v = round(full * ratio)
    return v if v else (1 if full > 0 else -1)


# ─────────────────────────────────────────────────────────────────────────────
# 🔴 P5 walk-forward 达标因子（2026-09-16 主人令）
#   原话：「这些马上回测，不好的不要的就删除，留下可用的优质因子，全部接入。
#          不要整个版面都在等待，一直也解决不了！」
#
# 真源：raw_data/factor_walkforward.json（algorithms/factor_walkforward.py 跑出，2026-09-16 首跑）
#   判据：IR_OOS > 0.3 且 ≥4/5 年 Top 层「跑赢同期全池等权基准」占比 > 55%
#   首跑 8 个 K 线因子 → 达标 2 / 删除 6：
#     ✅ amt60     60 日成交额中位数（低流动性溢价） hold=10  IR_OOS 0.877
#                  利差 +0.947%/10日 · OOS 利差 +0.745% · Top 跑赢基准率 64.7% · 7/8 年 >55%
#     ✅ turntrend 换手率趋势（20日均量/240日均量 取负 = 缩量=强势） hold=5  IR_OOS 0.872
#                  利差 +0.392%/5 日 · OOS 利差 +0.432% · Top 跑赢基准率 60.2% · 7/8 年 >55%
#     ✅ ivol60    特质波动率（近60日 个股−上证 残差收益标准差，取低波） hold=10  IR_OOS 0.702
#                  利差 +0.740%/10日 · Top 跑赢基准率 60.8% · 171 样本 · 2026-10-23 复跑新晋达标
#                  残差基准用上证指数日收益（CAPM 式去系统化，比等权池均值更稳）
#     ❌ skew60    收益偏度（近60日个股日收益偏度）；2026-10-23 复跑曾新晋达标，但 2026-10-24
#                  真实期望排行榜（strategy_expectancy_scan.py）证明：扣费后跑输全截面基准
#                  （T+20 超额 −0.53%/笔、超额胜率 44.6%、均净仅 +0.41%）⇒ 负期望纯噪声，证据否决，
#                  从因子榜 P5 消费链移除（walk-forward PASS ≠ 实战正期望）。
#     ❌ 删除（不进评分）：mom12_1 / resid_mom / max20 / overnight20 / vol60
#
#   🆕 2026-10-23 复跑（factor_walkforward.py 候选因子扩军至 18）：新晋 PASS = ivol60 / skew60。
#      原「❌ ivol60」作废 → 重新接入评分（残差基准由等权池均值改为上证指数代理，更稳）。
#      skew60 同日达标一并接入。两因子接入口径与 amt60/turntrend 完全一致：
#      候选池内分位前 20%/40% 两档 +6/+3，只加分不扣分，且仅当 walk-forward verdict=PASS 才启用。
#   🗑 2026-10-24 主人令「发现不好的就删除」：skew60 真实期望为负（见上方 ❌ 行），已从 P5 消费链移除；
#      ivol60 保留（真实期望为正，属可信任核心）。
#
# 权重口径（与 P4 同构，禁特立独行）：
#   · 分层：walk-forward 用全市场五分位(L1 最强)；本处取【候选池内分位】前 20% / 20~40% 两档。
#     理由：本因子只用于「池内排序」，池内分位才是落地口径；walk-forward 验证的是方向与强度。
#     ✅ 口径偏离已关闭（2026-10-25 主人令「今晚全完成」）：factor_walkforward.py 新增
#     --universe gold_pool 子集口径并已实跑（764 池票 × 9 年 K线，产物
#     raw_data/factor_walkforward_goldpool.json，不覆盖生产闸门文件）——
#     子集 verdict 与全市场一致：PASS 仅 amt60(hold5, IR_OOS 0.578) / turntrend(hold5, IR_OOS 0.718)，
#     其余 15 项（含 rev5 IR_OOS 0.811 但年率 1/8 不稳）全 FAIL ⇒ 生产 P5 闸门在真实作用域内正确，零改动。
#   · 满额档 +6 / 次档 +3：6 与 P4 单因子上限 ±6 对齐（同为 K 线可得单因子的权限），
#     两因子合计上限 +12 < P3 四因子合计 +13，远小于单信号上限 ±30。
#   · 闸门：仅当 factor_walkforward.json 里 verdict=PASS 才启用（未来复跑不达标 ⇒ 自动失效）；
#     edge 只用于方向与启用判定，**不做放大系数** —— walk-forward edge 的单位（%/持有期）
#     与 P2 信号 edge（事件频率口径）不同，直接乘 2.5 会把 0.95% 压成 +2 分，
#     反而低于尚未回测的 P3 因子（≤+13），属口径倒挂。
#   · 只加分不扣分：反向档位在 walk-forward 里无显著负 edge，不给凭空的惩罚。
#   · amt60 附加流动性下限：60 日均成交额 < 3000 万元 ⇒ 不给分（过滤仙股 / 容量不可用）。
#     ⚠️ 这是对原始回测口径的**保守偏离**：原始回测用全市场五分位 + 平坦 0.20% 往返成本，
#     未计入极低流动性个股的真实冲击成本 ⇒ 本处只减不增，方向安全。
#     ⚠️ 量纲铁证：kline_cache.volume 单位为「手」（实测 000039 2026-09-11 缓存 322622
#        对 新浪 32,262,172 股，恰好 ×100）⇒ 成交额 = vol × 100 × close。
#        兜底源 akshare.stock_zh_a_daily 的 volume 为「股」⇒ 量纲不一致。
#        本处用「量纲哨兵」识别（池内中位成交额须落在 A 股常识区间），哨兵报警时
#        **自动放弃绝对下限过滤**，绝不因量纲问题静默把整列因子清零（首版实测踩过）。
#   · 候选池 < 20 只 ⇒ 全 0（分位无意义，不硬造）。
# ─────────────────────────────────────────────────────────────────────────────
P5_FALLBACK = {
    "amt60":     {"hold": 10, "edge10": 0.947, "n": 170},
    "turntrend": {"hold": 5,  "edge10": 0.392, "n": 171},
    "ivol60":    {"hold": 10, "edge10": 0.740, "n": 171},
}
P5_TIER_FULL, P5_TIER_HALF = 6, 3
P5_TOP_Q, P5_MID_Q = 0.20, 0.40
P5_MIN_POOL = 20
P5_MIN_EDGE = 0.30                              # |利差| 低于此不启用（防噪）
P5_AMT60_FLOOR_YUAN = 3000.0 * 10000.0          # 60 日均成交额下限 3000 万元
P5_AMT_MEDIAN_LO, P5_AMT_MEDIAN_HI = 1.0e8, 2.0e10   # 量纲哨兵：池内中位应落在 1 亿~200 亿

P5_ON, P5_EDGE, P5_META = {}, {}, {}
_P5_PCT = {}                                    # 候选池内分位缓存（main 入口一次预扫）
try:
    _fw5 = load_json(os.path.join(DATA_DIR, "factor_walkforward.json"), {})
    for _k5, _r5 in (_fw5.get("factors") or {}).items():
        if _k5 not in P5_FALLBACK:
            continue
        _sp5 = _r5.get("spread_avg_pct")
        if _r5.get("verdict") != "PASS" or _sp5 is None or abs(float(_sp5)) < P5_MIN_EDGE:
            P5_ON[_k5] = False                  # 未达标/证据不足 ⇒ 自动失效
            continue
        P5_ON[_k5] = True
        P5_EDGE[_k5] = {"hold": int(_r5.get("hold") or 10), "edge10": float(_sp5),
                        "n": int(_r5.get("n_points") or 0)}
        P5_META[_k5] = {"ir_oos": _r5.get("ir_oos"), "beat_base": _r5.get("beat_base_rate"),
                        "years": _r5.get("years_beat_gt55"), "years_total": _r5.get("years_total"),
                        "run_at": _fw5.get("update_time")}
except Exception as _e5:
    print(f"  ⚠️ P5 walk-forward 权重加载失败，回退硬编码默认: {_e5}")
# 🔴 2026-09-18 审计修复（阿狸咪的工程师）：原 `P5_ON.setdefault(_k5, True)` 在
#   factor_walkforward.json **缺失 / 解析失败**时会**默认启用**两个因子 ⇒ 绕过上方
#   「仅当 verdict=PASS 才启用」的闸门，等于未验证就给分（静默假成功）。
#   改为安全默认 **False**（宁缺毋假）：证据不到 ⇒ 不加分，绝不静默给分。
#   P5_EDGE 仍保留兜底值 —— 它只在 P5_ON=True 时才被读取，不影响判据。
for _k5, _v5 in P5_FALLBACK.items():
    P5_EDGE.setdefault(_k5, dict(_v5))
    P5_ON.setdefault(_k5, False)


def _p5_turntrend_metrics(code):
    """换手率趋势原始比 = mean(vol[-20:]) / mean(vol[-240:])；越小越强（缩量）。
    数据不足 240 根返回 None（宁缺毋假）。"""
    recs = _load_kline_full(code)
    if len(recs) < 240:
        return None
    v = [float(r.get("volume") or 0) for r in recs]
    base = sum(v[-240:]) / 240.0
    if base <= 0:
        return None
    return (sum(v[-20:]) / 20.0) / base


def _p5_amt60_metrics(code):
    """60 日均成交额（元）= mean(vol[-60:]) × 100 × mean(close[-60:])；越小越强。
    ⚠️ ×100 的理由见上方 P5 段头注「量纲铁证」（kline_cache.volume 单位为「手」）。
    数据不足 60 根返回 None。"""
    recs = _load_kline_full(code)
    if len(recs) < 60:
        return None
    seg = recs[-60:]
    v = sum(float(r.get("volume") or 0) for r in seg) / 60.0
    c = sum(float(r.get("close") or 0) for r in seg) / 60.0
    return v * 100.0 * c


def _p5_daily_rets(recs):
    """[{date,close}...] 升序 → {date: 日收益率}。"""
    out = {}
    for i in range(1, len(recs)):
        c0 = recs[i - 1].get("close")
        c1 = recs[i].get("close")
        if c0 and c1 and c0 > 0:
            out[recs[i]["date"]] = (c1 - c0) / c0
    return out


def _p5_ivol60_metrics(code):
    """近 60 日特质波动率 = 残差(个股日收益 − 上证指数日收益)标准差；越小越强(低波异象)。
    残差基准用上证指数(_p4_market_kline)，CAPM 式去系统化，比等权池均值更稳。
    对齐交易日不足 60 个返回 None（宁缺毋假）。"""
    recs = _load_kline_full(code)
    if len(recs) < 61:
        return None
    mkt = _p4_market_kline()
    if len(mkt) < 61:
        return None
    sr = _p5_daily_rets(recs)
    mr = {}
    for i in range(1, len(mkt)):
        c0, c1 = mkt[i - 1][1], mkt[i][1]
        if c0 > 0:
            mr[mkt[i][0]] = (c1 - c0) / c0
    resid = [sr[d] - mr[d] for d in sr if d in mr]
    if len(resid) < 60:
        return None
    seg = resid[-60:]
    n = len(seg)
    mean = sum(seg) / n
    var = sum((x - mean) ** 2 for x in seg) / (n - 1)
    return var ** 0.5 if var > 0 else None


def _p5_percentile(values):
    """{code: value} → {code: 分位(0~1，1=值最大)}；缺失值不参与分位；样本不足返回 {}。"""
    ok = {c: v for c, v in values.items() if v is not None}
    n = len(ok)
    if n < P5_MIN_POOL:
        return {}
    out = {}
    for i, (c, _v) in enumerate(sorted(ok.items(), key=lambda kv: kv[1])):
        out[c] = (i + 0.5) / n
    return out


def _p5_tier_score(pct):
    """分位 → 分档分。本处三个因子(amt60/turntrend/ivol60)的原始量都是「越小越强」⇒ strength = 1 − pct。"""
    if pct is None:
        return 0
    strength = 1.0 - pct
    if strength >= 1.0 - P5_TOP_Q:
        return P5_TIER_FULL
    if strength >= 1.0 - P5_MID_Q:
        return P5_TIER_HALF
    return 0


def p5_prepass(codes):
    """候选池一次预扫：算 turntrend / amt60 / ivol60 原始值 → 池内分位 → 全局缓存 _P5_PCT。"""
    global _P5_PCT
    raw_t, raw_a, raw_i = {}, {}, {}
    for c in codes:
        try:
            if P5_ON.get("turntrend"):
                raw_t[c] = _p5_turntrend_metrics(c)
            if P5_ON.get("amt60"):
                raw_a[c] = _p5_amt60_metrics(c)
            if P5_ON.get("ivol60"):
                raw_i[c] = _p5_ivol60_metrics(c)
        except Exception:
            continue
    # ── amt60 流动性下限 + 量纲哨兵 ──
    #   量纲哨兵：池内中位 60 日成交额必须落在 A 股常识区间（1 亿~200 亿）。
    #   落在区间外 ⇒ 兜底源量纲与 kline_cache 不一致（akshare volume 为「股」）
    #   ⇒ **放弃绝对下限过滤**，只保留分位加分（绝不静默清零整列因子）。
    _av = sorted(v for v in raw_a.values() if v)
    _amed = _av[len(_av) // 2] if _av else 0
    _floor_on = bool(_av) and (P5_AMT_MEDIAN_LO <= _amed <= P5_AMT_MEDIAN_HI)
    if _av and not _floor_on:
        print(f"  ⚠️ P5 amt60 量纲哨兵报警：池内中位 60 日成交额 {_amed / 1e8:.3f} 亿 "
              f"不在常识区间 {P5_AMT_MEDIAN_LO / 1e8:.1f}~{P5_AMT_MEDIAN_HI / 1e8:.0f} 亿 "
              f"⇒ 本轮放弃绝对下限过滤（仅保留分位加分）")
    pt, pa = _p5_percentile(raw_t), _p5_percentile(raw_a)
    pi = _p5_percentile(raw_i)
    out = {}
    for c in codes:
        rec = {}
        if c in pt:
            rec["turntrend"] = pt[c]
        if c in pa:
            _amtc = raw_a.get(c)
            if (not _floor_on) or (_amtc is not None and _amtc >= P5_AMT60_FLOOR_YUAN):
                rec["amt60"] = pa[c]
        if c in pi:
            rec["ivol60"] = pi[c]
        if rec:
            out[c] = rec
    _P5_PCT = out
    print(f"     P5 分位覆盖：turntrend {len(pt)}/{len(codes)} · amt60 {len(pa)}/{len(codes)}"
          f" · ivol60 {len(pi)}/{len(codes)}"
          f" · 下限过滤={'开' if _floor_on else '关'} · 池内中位成交额 {_amed / 1e8:.2f} 亿")
    return out


# ── 🔴 2026-11-02 主人令·收益率提升：RPS 动量预扫（与 p5_prepass 同源，复用 _load_kline_full / _p5_percentile）──
_RPS_PCT = {}   # 候选池内分位缓存（main 入口一次预扫）


def _rps_prepass(codes):
    """候选池一次预扫：算个股 60/120 日动量(区间收益率) → 池内横截面分位 → 合成 RPS。
    动量/RPS 是回测证明能提升收益率的核心因子（因子实验室 L1 最强分位 T+90 +12% / T+250 +46%）。
    缺失/数据不足 121 根 K 线 ⇒ 该票记中性 0.5（不加不减，不硬造）。"""
    global _RPS_PCT
    raw60, raw120 = {}, {}
    for c in codes:
        try:
            recs = _load_kline_full(c)
            if len(recs) >= 121:
                cl = [float(r["close"]) for r in recs]
                if cl[-61] > 0:
                    raw60[c] = cl[-1] / cl[-61] - 1.0
                if cl[-121] > 0:
                    raw120[c] = cl[-1] / cl[-121] - 1.0
        except Exception:
            continue
    p60 = _p5_percentile(raw60)
    p120 = _p5_percentile(raw120)
    out = {}
    for c in codes:
        if c in p60 or c in p120:
            s60 = p60.get(c, 0.5)
            s120 = p120.get(c, 0.5)
            out[c] = {"mom60": round(s60, 4), "mom120": round(s120, 4),
                      "rps": round(0.5 * s60 + 0.5 * s120, 4)}
    _RPS_PCT = out
    print(f"  🚀 RPS 动量预扫：覆盖 {len(out)}/{len(codes)} 只（60d {len(p60)} · 120d {len(p120)}）")
    return out


def _migrate_old_top10_scores(hist_dir):
    """将历史 top10_daily_YYYYMMDD.json 中旧 raw 评分（>100）统一归一化到 0~100，
    保证回测与阈值口径一致。

    2026-08-28 升级：分母 250 → NORM_DIVISOR(130)，并写入 norm_version 标记。
    ⚠️ 若无版本标记，同一文件会被不同口径反复归一化 —— 那正是「回测结论对
       实盘失效」的根因（7/17–7/30 比值 1.00，8/01 起 0.40）。
    """
    if not os.path.isdir(hist_dir):
        return
    changed = 0
    for fn in os.listdir(hist_dir):
        if not fn.startswith("top10_daily_") or not fn.endswith(".json"):
            continue
        path = os.path.join(hist_dir, fn)
        try:
            data = load_json(path, {})
            if not isinstance(data, dict):
                continue
            if data.get("norm_version") == NORM_VERSION:
                continue                      # 已是本口径，跳过
            need_norm = data.get("max_score", 0) > 100   # >100 → 仍是旧 raw 分
            top10 = data.get("top10", [])
            count_80 = 0
            max_s = 0
            for item in top10:
                if need_norm:
                    raw = item.get("total_score", 0)
                    item["total_score"] = round(min(100, max(0, raw / NORM_DIVISOR * 100)), 1)
                s = item.get("total_score", 0) or 0
                max_s = max(max_s, s)
                if s >= 80:
                    count_80 += 1
            data["max_score"] = max_s
            data["count_80plus"] = count_80
            data["norm_version"] = NORM_VERSION
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            changed += 1
        except Exception:
            pass
    if changed:
        print(f"  🔄 历史快照已统一到 NORM_DIVISOR={NORM_DIVISOR} 口径：{changed} 个文件")


def main():
    print("=" * 60)
    print(f"  多维共振评分 · 每日TOP20精选  —  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    # 🛡 2026-08-20 主人令·一劳永逸：TOP10 精选属于盘后选股策略，必须 18:00 后跑。
    from utils.time_gate import check_stock_picking_ready
    check_stock_picking_ready(by='generate_top10')

    # ── 1. 加载金股池 ──
    # 🔴 2026-08-11 修复顺序缺陷：本轮 fresh gold_pool 由 scanner.py 直产到 out/，
    #    raw_data/gold_pool.json 要等 stage_to_raw（run_algorithms step2）才刷新；
    #    本脚本在 step1 运行，直接读 raw_data 会拿到上一轮的旧/空文件 → "金股池为空"跳过。
    #    故优先读 out/gold_pool.json（本轮），回退 raw_data。
    _out_gp = os.path.join(WORKSPACE, "..", "out", "gold_pool.json")
    _raw_gp = os.path.join(DATA_DIR, "gold_pool.json")
    gold_pool = load_json(_out_gp, {})
    # 🛡 2026-10-01 一劳永逸（陈旧 out/ 遮蔽新鲜 raw_data）：out/ 是工作区持久文件，
    #   假期/补跑跳过 scanner 重产时会读到 09-23 名字修复之前的陈旧污染池
    #   （10-01 实锤：000039 中国北大荒 / 000725、000100 名=码 直上 TOP10 前排）。
    #   update_time 对比，陈旧 out/ 一律弃用改读 raw_data（tracked、恒新鲜入库）。
    try:
        _out_ut = str((gold_pool or {}).get("update_time") or "")
        _raw_ut = ""
        if os.path.exists(_raw_gp):
            with open(_raw_gp, encoding="utf-8") as _f:
                _raw_ut = str((json.load(_f) or {}).get("update_time") or "")
        if _out_ut and _raw_ut and _out_ut < _raw_ut:
            print(f"  🛡 out/gold_pool.json 陈旧({_out_ut}) < raw_data({_raw_ut}) → 弃用 out/ 改读 raw_data")
            gold_pool = {}
    except Exception:
        pass
    if not (isinstance(gold_pool, dict) and gold_pool.get("stocks")):
        gold_pool = load_json(_raw_gp, {"stocks": {}})
    gp_stocks = gold_pool.get("stocks", {})
    # 🛡 2026-10-01 一劳永逸（消费点唯一校入口）：无论池来自 out/ 还是 raw_data，
    #   名字统一过 name_utils.resolve_authoritative_name（只拦 名=码/港股碰撞名
    #   两类确定性错误），存量错名就地纠正，正常简称零触碰（防名称膨胀回归）。
    try:
        from name_utils import resolve_authoritative_name as _ran
        for _k, _s in gp_stocks.items():
            if isinstance(_s, dict) and _s.get("name"):
                _s["name"] = _ran(_s.get("code") or _k, _s.get("name"), _s.get("market", ""))
    except Exception as _e:
        print(f"  ⚠️ 名字收口跳过: {_e}")
    if not gp_stocks:
        print("  ⚠️  金股池为空，跳过")
        print(f"\n  结果: 跳过 (金股池为空)")
        return
    print(f"  📊 金股池: {len(gp_stocks)} 只")

    # 🔴 2026-11-30 主人令「保证我的宗旨」（宗旨 ⓪：大盘走势 + 未来收益率最高股）· 原料洁净双闸
    # ── 闸① K 线时效闸 ────────────────────────────────────────────────────
    #   血证（11-30 排查 11-27 榜单）：125 只票 history 最后一根 K 线停在 10-27/10-28
    #   （其中 119 只 history 只有 1 条），却全量参与评分：
    #     · 第 1 名 09626 哔哩哔哩-W → K 线 2026-10-27（34 天前）
    #     · 第 2 名 300083 创世纪     → K 线 2026-10-28（1 条 K 线）
    #   等于拿 34 天前的缠论买信号给今天排名 —— 选出来的不是「未来收益率最高」，
    #   而是「旧信号残留霸榜」，直接违反宗旨。故按「最后一根 K 线距数据日 >
    #   V8_KLINE_MAX_STALE_DAYS 自然日」剔除出评分（默认 7 天，覆盖周末+短停牌）。
    #   兜底：若剔除后剩余不足 V8_KLINE_MIN_KEEP 只 ⇒ 判 K 线源整体异常，
    #   放弃本闸只告警（防某天数据源全挂导致空榜）。
    # ── 闸② 港股评分口径闸 ────────────────────────────────────────────────
    #   港股 quality 恒为中性 0 分（"港股暂无基本面数据源"），且 exp_ret_term/
    #   by_signal 用的是 A 股信号组合统计 —— 拿 A 股回测期望给港股排名无依据。
    #   默认不参与 A 股排名（V8_INCLUDE_HK=1 可恢复，届时须先补港股独立基本面源）。
    _kline_max_stale = int(os.environ.get("V8_KLINE_MAX_STALE_DAYS", "7") or 7)
    _kline_min_keep = int(os.environ.get("V8_KLINE_MIN_KEEP", "100") or 100)
    _include_hk = os.environ.get("V8_INCLUDE_HK", "0").strip() == "1"
    _base_dt = None
    try:
        _base_dt = datetime.strptime(str(gold_pool.get("update_time") or "")[:10], "%Y-%m-%d").date()
    except Exception:
        _base_dt = datetime.now().date()
    _gate_kept, _gate_drop_stale, _gate_drop_hk, _gate_nodate = {}, [], [], []
    for _gk, _gv in gp_stocks.items():
        _gh = (_gv or {}).get("history") or []
        _gl = _gh[-1] if _gh else {}
        _gmkt = str((_gv or {}).get("market") or "").lower()
        _gk_is_hk = _gmkt == "hk" or str(_gk).startswith("hk_") or "港" in str((_gv or {}).get("board_label") or "")
        if _gk_is_hk and not _include_hk:
            _gate_drop_hk.append(_gk)
            continue
        _gd = str((_gl or {}).get("date") or "")[:10]
        if not _gd:
            _gate_nodate.append(_gk)
            continue
        try:
            _gage = (_base_dt - datetime.strptime(_gd, "%Y-%m-%d").date()).days
        except Exception:
            _gate_nodate.append(_gk)
            continue
        if _gage > _kline_max_stale:
            _gate_drop_stale.append((_gk, _gd, _gage))
            continue
        _gate_kept[_gk] = _gv
    if len(_gate_kept) >= _kline_min_keep:
        print(f"  🧹 K线时效闸: 数据日={_base_dt} 红线={_kline_max_stale}天 → "
              f"保留 {len(_gate_kept)} 只 | 剔除陈旧K线 {len(_gate_drop_stale)} 只 | "
              f"剔除港股 {len(_gate_drop_hk)} 只 | 无K线 {len(_gate_nodate)} 只")
        if _gate_drop_stale:
            _sp = sorted(_gate_drop_stale, key=lambda x: -x[2])[:5]
            print("     陈旧样例: " + "、".join(f"{k}({d},{g}天)" for k, d, g in _sp))
        gp_stocks = _gate_kept
    else:
        print(f"  ⚠️ K线时效闸已跳过：剔除后仅剩 {len(_gate_kept)} 只 < 兜底阈值 "
              f"{_kline_min_keep} ⇒ 判 K 线源整体异常，本轮不闸只告警")
    _KLINE_GATE_INFO = {
        "base_date": str(_base_dt),
        "max_stale_days": _kline_max_stale,
        "kept": len(gp_stocks),
        "dropped_stale": len(_gate_drop_stale),
        "dropped_hk": len(_gate_drop_hk),
        "dropped_nodate": len(_gate_nodate),
        "include_hk": _include_hk,
    }

    # 🔴 2026-10-23 主人令·嵌入因子榜：加载个股历史胜率榜（gen_stock_winrate 产出），
    # 供下方聚合把"高胜率高期望"做实进 total_score。
    global _WINRATE_MAP
    _WINRATE_MAP = _load_stock_winrate()
    print(f"  📈 个股胜率榜: {len(_WINRATE_MAP)} 只（嵌入因子榜 total_score）")

    # ── 2. 加载辅助数据 ──
    # 🔴 2026-08-28 修复：以下 6 处此前读的是【不存在的文件/键】，导致
    #    score_fund / score_inst / score_sector 三个维度恒为 0（实测近 7 日
    #    140/140 条信号这三项全为 0），评分体系丢掉约 25 分 raw 的区分度。
    #    真实文件名以 stage_to_raw.py 的 V6_TO_V8 映射表与 raw_data 实际产物为准。
    #    ┌ 旧（读不到）              → 新（实际存在）
    #    ├ main_stock.json          → capital_flow_data.json  (.top_inflow/.top_outflow，单位【亿元】)
    #    ├ lhb_result.json          → lhb_data.json           (.stocks)   ← V6_TO_V8 已映射
    #    ├ mahoro_signals.json      → mahoro.json             (.gold_pool_matches) ← V6_TO_V8 已映射
    #    ├ 52w_high.json            → w52_high.json           (.top_gainers)
    #    ├ analyst_ratings[upgrades]→ analyst_ratings (.hot_stocks/.new_coverage)  ← upgrades 恒为空
    #    └ industry_map.json        → candidate.json          (.stocks[].industry/.concepts)
    sector_flow = load_json(os.path.join(DATA_DIR, "sector_fund_flow.json"), {})
    lhb_data = load_json(os.path.join(DATA_DIR, "lhb_data.json"), {})
    capital_flow = load_json(os.path.join(DATA_DIR, "capital_flow_data.json"), {})
    north_fund = load_json(os.path.join(DATA_DIR, "north_fund.json"), {})
    # 2026-08-28 主人令：mahoro 数据源不再跟踪，相关评分项已移除
    # 🔴 2026-10-25 主人令·因子清账：inst 维度下架（DELIST_DIMS）→ w52_high/analyst 不再进评分。
    #   w52_high 抓取链保留（前端市场宽度卡消费）；analyst 抓取链退役（本文件为其唯一消费者）。
    if DELIST_DIMS.get("inst"):
        w52_high = {}
        analyst = {}
    else:
        w52_high = load_json(os.path.join(DATA_DIR, "w52_high.json"), {})
        analyst = load_json(os.path.join(DATA_DIR, "analyst_ratings.json"), {})
    # 2026-07-21: 基本面质量分(A=+40, B=+5, D=-10, C=0) —— 2026-10-25 起仅供质差否决，不进评分
    fundamental = load_json(os.path.join(DATA_DIR, "fundamental_quality.json"), {})
    fundamental_stocks = fundamental.get("stocks", {}) if isinstance(fundamental, dict) else {}
    # 行业/概念映射：与 gold_pool 同构的时序坑 —— 本轮产物在 out/candidate_pool.json，
    # 要等 stage_to_raw 才搬运到 raw_data。直接读 raw_data 可能拿到上一轮（实测曾陈旧 2 天）。
    _out_cand = os.path.join(WORKSPACE, "..", "out", "candidate_pool.json")
    industry_map = load_json(_out_cand, {})
    if not (isinstance(industry_map, dict) and industry_map.get("stocks")):
        industry_map = load_json(os.path.join(DATA_DIR, "candidate.json"), {})

    # ── 2.2 数据源新鲜度巡检（断更可见化，不阻断）──
    print("  ── 数据源新鲜度 ──")
    freshness_warn("板块资金流", sector_flow)
    freshness_warn("龙虎榜", lhb_data, max_age_days=2.0)
    freshness_warn("主力资金", capital_flow)
    # 🔴 2026-10-25 因子清账：inst 维度下架，52周新高/分析师评级不再巡检（抓取链已退役/仅供展示）
    freshness_warn("基本面质量", fundamental)
    freshness_warn("行业概念映射", industry_map, max_age_days=2.0)
    print("  ────────────────")

    # ── 2.5 回测反哺数据源（P2）：walk-forward by_signal T+5 收益（改动15 换口径） ──
    # 已在模块级 BT_BY_SIGNAL / bt_excess5_for() 加载（来自 raw_data/backtest_expectancy.json）。
    # 原 cockpit_backtest.json 已下线，旧的 T+3 胜率反哺恒为 50，已整体替换。

    # ── 2.6 P0-1 择时门控（2026-08-30）：与前端 v8MarketGate() 对齐 ──
    # 唯一权威 = regime_filter（grind/panic 才开仓）。非开仓状态整体降权，
    # 避免 stabilize/rebound 阶段把负期望信号推进 TOP10。
    # ic_gate / strategy_regime_gate 仍读取并打印，但不再让 T+3 低胜率
    # 把默认 T+10 持有策略打到无法出信号（给 ic_weight / regime_weight 设 0.85  floor）。
    _ic_gate = load_json(os.path.join(DATA_DIR, "ic_gate.json"), {})
    _regime_gate = load_json(os.path.join(DATA_DIR, "strategy_regime_gate.json"), {})
    ic_weight = float((_ic_gate.get("factors") or {}).get("ge3", {}).get("ic_weight") or 1.0)
    ic_action = (_ic_gate.get("overall_action") or "ok")
    # 🔴 2026-11-27：门禁所用样本必须一路披露到日志，避免"样本内判 ok"冒充"策略有效"
    ic_sample = ((_ic_gate.get("factors") or {}).get("ge3", {}).get("sample_used") or "unknown")
    _strat = (_regime_gate.get("strategies") or {}).get("ge3", {})
    regime_weight = float(_strat.get("weight") or 1.0)
    regime_action = (_regime_gate.get("overall_action") or "ok")
    # 🔴 2026-09-11 A 类修复（统一失败语义）：原实现在取数失败时把 current_regime 写成
    #   "stabilize" —— 一个**并不存在**的结论，并被写进产物（TOP10_DAILY / FINAL_RECOMMEND
    #   的 current_regime 字段），消费方与前端据此认为「已判定为企稳」。
    #   现统一走 get_current_regime_safe()：ok=False → current_regime=None（未知），
    #   开仓判定与 final_recommend / export_optimized_strategy 完全一致（未知 ⇒ 不开仓）。
    _regime_ok = False
    _regime_reason = "unknown"
    try:
        _regime_info, _regime_ok, _regime_reason = regime_filter.get_current_regime_safe()
        current_regime = (_regime_info or {}).get("regime") if _regime_ok else None
    except Exception as _e:
        _regime_reason = f"exception:{_e}"
        current_regime = None
    # ⚠️ 计分哨兵：P4 因子 edge 分桶需要一个「开门/关门」布尔；未知时按**关门**处理（保守，
    #    与修复前行为一致）。它只用于内部计分，绝不上报为真实 regime。
    _regime_for_score = current_regime if current_regime else "stabilize"
    regime_open = bool(_regime_ok and regime_filter.is_open_regime(current_regime))
    open_multiplier = 1.0 if regime_open else 0.65   # 非开仓状态显著降权
    ic_weight_adj = max(0.85, min(1.0, ic_weight))
    regime_weight_adj = max(0.85, min(1.0, regime_weight))
    gate_multiplier = max(0.3, min(1.05, open_multiplier * ic_weight_adj * regime_weight_adj))
    print(f"  🚦 择时门控: regime={current_regime or '未知'}({'开仓' if regime_open else '观望'}) "
          f"ok={_regime_ok}{'' if _regime_ok else ' reason=' + _regime_reason} "
          f"× ic={ic_weight:.2f}→{ic_weight_adj:.2f}({ic_action}/{ic_sample}) "
          f"× regime_w={regime_weight:.2f}→{regime_weight_adj:.2f}({regime_action}) "
          f"→ 乘子={gate_multiplier:.3f}")

    # P2：T+3 胜率反哺已替换为模块级 bt_excess5_for()（walk-forward T+5 收益），见下方 score_backtest。

    # ── 3. 构建辅助查询映射 ──
    # 板块资金：板块名→净流入(亿)
    # 🔴 2026-08-29 修复三处（主人问「板块的资金验证是否有错」后实测确认）：
    #   ① 原只读 sectors_in（净流入榜，200 个全为正数）→ sectors_out（净流出榜，
    #      178 个全为负）从未被读取，导致下方 `best_sector_flow < -5` 的【扣分分支
    #      永远不可能触发】——板块失血从来不扣分。
    #   ② 改用 top_list（378 个 = 流入 200 + 流出 178，正负齐全）；实测覆盖率
    #      从 28.8% 提升到 56.5%。
    #   ③ 过滤非赛道噪音标签（业绩/指数/属性类），详见 is_noise_sector()。
    _src = sector_flow.get("top_list")
    if not _src:
        _src = (sector_flow.get("sectors_in") or []) + (sector_flow.get("sectors_out") or [])
    sector_flow_in = {}
    for s in _src:
        nm = s.get("name", "")
        if nm and not is_noise_sector(nm):
            sector_flow_in[nm] = s.get("net", 0)

    # 龙虎榜：code→inst_net_万
    lhb_map = {}
    for s in lhb_data.get("stocks", []):
        code = s.get("code", "")
        if code:
            lhb_map[code] = {
                "inst_net": s.get("inst_net_万", 0),
                "category": s.get("category", ""),
            }

    # 主力：code→净流入【亿元】（capital_flow_data 口径与旧 main_stock 的万元不同，阈值已换算）
    main_map = {}
    for s in capital_flow.get("top_inflow", []):
        code = s.get("code", "")
        if code:
            main_map[code] = s.get("net", 0)
    for s in capital_flow.get("top_outflow", []):
        code = s.get("code", "")
        if code and code not in main_map:
            main_map[code] = s.get("net", 0)

    # 52周新高：优先按 code 精确匹配，回退 name（旧代码只读 name，易误命中同名股）
    w52_codes, w52_names = set(), set()
    for s in w52_high.get("top_gainers", []):
        if s.get("code"):
            w52_codes.add(s.get("code", ""))
        if s.get("name"):
            w52_names.add(s.get("name", ""))

    # 分析师关注：hot_stocks（TOP分析师推荐）+ new_coverage（新覆盖）
    # 旧代码只读 upgrades，而该键实测恒为空 list，导致此项永久加分失败
    analyst_codes, analyst_names = set(), set()
    for key in ("hot_stocks", "new_coverage", "upgrades"):
        for a in analyst.get(key, []) or []:
            if a.get("code"):
                analyst_codes.add(a.get("code", ""))
            if a.get("name"):
                analyst_names.add(a.get("name", ""))

    # 行业/概念映射：code→[板块名]
    # 数据源由不存在的 industry_map.json 换成 candidate.json（含 industry + concepts）
    ind_map = {}
    im_stocks = industry_map.get("stocks", {})
    if isinstance(im_stocks, dict):
        for code_key, info in im_stocks.items():
            if not isinstance(info, dict):
                continue
            clean = (info.get("code") or code_key.replace("sh_", "").replace("sz_", "")
                     .replace("hk_", "").replace("bj_", ""))
            tags = []
            if info.get("industry"):
                tags.append(info["industry"])
            for c in (info.get("concepts") or []):
                if c:
                    tags.append(c)
            if tags:
                ind_map[clean] = tags

    # 🔴 2026-10-17 算法审计修复（P0·缺数据可见性）：fund/inst/sector 维度上游缺失时，
    #   各股该维度静默记 0 分 ⇒「数据缺失」与「数据差」在产物上不可区分（0 分既可能是
    #   「主力净流出」也可能是「主力资金源整个挂了」）。此处按各消费映射是否为空
    #   判定可用性；缺失时明细显式写「无数据」、产物顶层落 data_missing 清单。
    #   ⚠️ 刻意**不改打分数学**：缺数据暂按 0 计是既有保守口径（宁少给分、不凭空给分），
    #   改成「维度不参与分母」会全站变分，属未验证行为变更，留待真实流样本验证后再议。
    # 🔴 2026-11-30 修复（主人问「缺是算不出来还是真的缺失」）：按令下架的维度不算「上游缺失」。
    #   原实现只判集合是否为空 ⇒ 10-25 因子清账（DELIST_DIMS）**主动置空**的 inst_w52/analyst
    #   被误报成 data_missing，连带 validity 理由与 verdict 文案谎报「缺维度」。
    #   实测反证：raw_data/w52_high.json 当日 01:10 刚更新（156 只新高 / top_gainers 15 条），
    #   数据齐全，只是按令不参与打分 —— 「下线」与「缺数据」必须区分，否则假预警会持续误导。
    #   判据：维度已下架（不消费）⇒ 空集是设计结果，不构成缺失。
    _dim_consumed = lambda _k: not DELIST_DIMS.get(_k)
    _dim_src_empty = {
        "fund_main": _dim_consumed("fund") and not main_map,
        "fund_lhb": _dim_consumed("fund") and not lhb_map,
        "sector": _dim_consumed("sector") and not ind_map,
        "inst_w52": _dim_consumed("inst") and not w52_codes and not w52_names,
        "inst_analyst": _dim_consumed("inst") and not analyst_codes and not analyst_names,
    }
    if any(_dim_src_empty.values()):
        print("  ⚠️ 维度上游缺失（该维度各股记 0 分并显式标注无数据）: "
              + ", ".join(k for k, v in _dim_src_empty.items() if v))

    # ── 3.5 P5 预扫（2026-09-16）：候选池内分位一次算好，供循环内 O(1) 取用 ──
    _p5_codes = []
    for _k5, _s5 in gp_stocks.items():
        _c5 = _s5.get("code", "") or _k5.replace("sz_", "").replace("sh_", "").replace("hk_", "")
        if _c5:
            _p5_codes.append(_c5)
    _p5_codes = sorted(set(_p5_codes))
    _p5_map = p5_prepass(_p5_codes)
    print(f"  🧪 P5 walk-forward 因子：池内分位覆盖 {len(_p5_map)}/{len(_p5_codes)} 只 · "
          f"启用 {[k for k, v in P5_ON.items() if v]}")
    # 🔴 2026-11-02 主人令·收益率提升：RPS 动量预扫（同候选池）
    _env_rps = os.environ.get("V8_RPS", "1").strip() != "0"
    _rps_map = _rps_prepass(_p5_codes) if _env_rps else {}
    print(f"  🚀 RPS 动量因子：{'启用' if _env_rps else '关闭(V8_RPS=0)'} · 覆盖 {len(_rps_map)}/{len(_p5_codes)} 只")
    # 🔴 2026-11-18 个股级前瞻 Alpha 闸门（PASS 才启用，FAIL/无证据权重 0）
    _am = _alpha_gate()
    print(f"  🎯 个股级前瞻Alpha：verdict={_am.get('verdict')} 权重=±{_ALPHA_TERM_MAX_DYN:.1f} "
          f"IR_OOS={_am.get('ir_oos')} 个股分覆盖={_am.get('n_scores')}")
    # 🔴 2026-11-02 因子样本外验证 gate（铁律 W2 自动执行）：启动即校验各科学因子 OOS 证据并动态定权重
    _gate_rep = factor_oos_gate()
    print(f"  🔬 因子样本外验证 gate（铁律 W2）：{'开' if FACTOR_OOS_GATE_ON else '关(V8_OOS_GATE=0)'}")
    for _term, (_g, _w, _r) in _gate_rep.items():
        print(f"     · {_term:8s} 等级={_g} 动态权重=±{_w:.1f}  ({_r})")
    for _k5 in P5_FALLBACK:
        _m5 = P5_META.get(_k5) or {}
        if P5_ON.get(_k5):
            print(f"     ✅ {_k5}：hold={P5_EDGE[_k5]['hold']}d 利差={P5_EDGE[_k5]['edge10']:.3f}% "
                  f"IR_OOS={_m5.get('ir_oos')} 跑赢基准率={_m5.get('beat_base')}% "
                  f"({_m5.get('years')}/{_m5.get('years_total')} 年)")

    # ── 4. 计算多维共振评分 ──
    scored = []
    VETO_COUNT = 0  # 质差一票否决计数（2026-09-07 主人令）
    for key, s in gp_stocks.items():
        hist = s.get("history", [])
        latest = hist[-1] if hist else {}
        if isinstance(latest, dict) and "latest" in latest:
            nested = latest["latest"]
            # 嵌套latest必须有close/pct_chg才使用，否则保留外层完整数据
            if isinstance(nested, dict) and nested.get("close") and nested.get("pct_chg") is not None:
                latest = nested
            # 否则保持latest=hist[-1]（外层已有close/pct_chg等字段）

        name = s.get("name", "")
        code = s.get("code", "")
        raw_code = code or key.replace("sz_", "").replace("sh_", "").replace("hk_", "")

        # 基础信号（P2 重写 2026-09-05）：权重 = walk-forward T+10 edge × 置信度收缩
        #   金钻 +20 / 缠论 +9 / 机构变红 −26 / 上涨趋势 −19
        #   旧代码三信号各 +25，把两个反向因子（机构变红/上涨趋势）当正向用，与回测相反。
        has_chan = bool(latest.get("缠论买_日K"))
        has_qizhang = bool(latest.get("金钻_起涨"))
        has_huangzhu = bool(latest.get("金钻_黄柱"))
        has_jigou = bool(latest.get("四量图_机构变红"))
        has_trend = bool(latest.get("上涨趋势"))
        sig_jinzuan = has_qizhang or has_huangzhu
        sig_count = sum([sig_jinzuan, has_chan, has_jigou, has_trend])

        base = (signal_edge_score("jinzuan", sig_jinzuan)
                + signal_edge_score("chan", has_chan)
                + signal_edge_score("jigou", has_jigou)
                + signal_edge_score("trend", has_trend))

        # 增强因子 (-10 ~ +13)
        enhance = 0
        pct20 = latest.get("pct_chg_20d") or s.get("pct_chg_20d") or 0
        if not pct20:
            # 字段缺失（实测 100% 缺失）→ 用真实日K补齐
            _v = pct_chg_20d_of(raw_code)
            if _v is not None:
                pct20 = _v
        # 🔴 方向修正（2026-08-28）：可信回测显示 pct_chg_20d 与未来收益
        #    【负相关】——T5 IC 7月 -0.109 / 8月 -0.228，T10 -0.293、T20 -0.392，
        #    两个月同号率 100%。原代码却给 20~50% 涨幅【加分】，方向相反。
        #    现改为：涨幅越大越扣分（A股短期反转效应），温和小涨给正分。
        if pct20 >= 50:
            enhance -= 6
        elif pct20 >= 35:
            enhance -= 3          # 原 +5 → -3
        elif pct20 >= 20:
            enhance -= 1          # 原 +3 → -1
        elif 0 < pct20 < 10 and not DELIST_DIMS.get("mom_mild"):
            enhance += 2          # 🔴 2026-10-25 清账：温和上涨组实测 −0.40%(t=−1.27) DROP → 下架
                                  #   （过热惩罚段 ≥20% 组实测 −0.60% 跑输 → 惩罚方向获证，保留）

        rsi = latest.get("rsi_14") or s.get("rsi_14") or 50
        if rsi > 70:
            enhance -= 5                      # RSI>70 过热惩罚：实测过热组 −1.21% → 方向获证，保留
        elif rsi < 30 and not DELIST_DIMS.get("rsi_ob"):
            enhance += 3                      # 🔴 2026-10-25 清账：超卖组 −0.33%(t=−0.85) → 下架

        # 连续共振天数（P2：仅统计正向因子 金钻/缠论 的连续出现；反向因子不计入）
        # 🔴 2026-10-25 主人令·因子清账：无历史信号数据无法回测（NO_DATA）→ 按「不留不确定」下架。
        consecutive = 0
        if not DELIST_DIMS.get("consec_days"):
            sorted_hist = sorted(hist, key=lambda h: h.get("date", ""), reverse=True)
            for h in sorted_hist:
                h_sig = sum([
                    bool(h.get("金钻_起涨") or h.get("金钻_黄柱")),
                    bool(h.get("缠论买_日K")),
                ])
                if h_sig >= 1:
                    consecutive += 1
                else:
                    break
            enhance += min(consecutive * 2, 8)

        # 5日突破（唯一 T+10 正期望信号，2026-08-30 P0 加权）
        # 🔴 2026-10-25 因子清账：池内实泘 −0.29%(t=−0.68) NO_EDGE（旧结论不成立）→ 加分下架，仅留展示。
        breakout_5d = breakout_5d_of(raw_code)
        if breakout_5d and not DELIST_DIMS.get("brk5"):
            enhance += 5

        # ── P3 研究驱动量能/行为因子（2026-09-05）──
        # 🔴 2026-10-25 主人令·因子清账：整个 P3 维度下架（DELIST_DIMS.research_p3）。
        #   实泘：量能3档(vr≥2.5) −1.69%(t=−2.01) DROP；蛙streak5 −1.67%(t=−2.04) DROP；
        #   量能1/2档、超跌反弹、上涨中继 全 NO_EDGE。反证：此前「换手率/量能 t 值最高」
        #   的全市场结论，在金股池内宇宙不成立（池已过滤量能极端票）。
        research_score = 0
        research_detail = []
        if not DELIST_DIMS.get("research_p3"):
            vm = _kline_volume_metrics(raw_code)
            rs = _volume_surge_score(vm)
            if rs:
                research_score += rs
                research_detail.append(f"量能突破x{vm['vol_ratio']:.1f}+{rs}")
            rs = _frog_in_pan_score(vm)
            if rs:
                research_score += rs
                research_detail.append(f"温水煮青蛙+{rs}")
            rs = _oversold_bounce_score(vm, pct20)
            if rs:
                research_score += rs
                research_detail.append(f"超跌反弹+{rs}")
            rs = _range_continuation_score(vm)
            if rs:
                research_score += rs
                research_detail.append(f"上涨中继+{rs}")
        enhance += research_score

        # ── P4 研究因子（2026-09-05）：残差动量（反向），漂移门控做状态优先定权 ──
        # 分数 = 状态分桶 edge（开门/关门 n≥30 优先，回退全局）× 防噪闸门 × 收缩；
        # 当前回测：residmom 开门 −6 分/关门 0 分（关门 edge≈0 自动失效），lowvol 弃用观察。
        p4_score = 0
        p4_detail = []
        _lv = _p4_lowvol_metrics(raw_code)
        if _lv is not None:
            _s_lv = 0
            if _lv <= 45:
                _s_lv = p4_score_for("lowvol", _regime_for_score)
            elif _lv <= 55:
                _s_lv = _p4_partial(p4_score_for("lowvol", _regime_for_score), 0.5)
            if _s_lv:
                p4_score += _s_lv
                p4_detail.append(f"低波动{_lv:.0f}%{_s_lv:+d}")
        _rm = _p4_resid_mom_metrics(raw_code)
        if _rm is not None:
            _s_rm = 0
            if _rm >= 10:
                _s_rm = p4_score_for("residmom", _regime_for_score)          # 强正残差满额罚
            elif _rm >= 5:
                _s_rm = _p4_partial(p4_score_for("residmom", _regime_for_score), 0.6)
            # 负残差不罚：超跌机会由 P3 超跌反弹因子判定（避免反转/动量逻辑互斥）
            if _s_rm:
                p4_score += _s_rm
                p4_detail.append(f"残差动量{_rm:+.1f}%{_s_rm:+d}")
        enhance += p4_score

        # ── P5 walk-forward 达标因子（2026-09-16 主人令「全部接入」）──
        # amt60 60日成交额中位数 @10日档 + turntrend 换手率趋势 @5日档
        # ivol60 低特质波动 @10日档（均「越小越强」，同 strength=1−pct）
        # 口径/权重/闸门依据见模块顶部 P5 段头注（含已知口径偏离留痕）。
        # 🗑 2026-10-24 主人令：skew60 真实期望为负（strategy_expectancy_scan 证据），已从消费链移除。
        p5_score = 0
        p5_detail = []
        _p5rec = _P5_PCT.get(raw_code) or {}
        for _p5n, _p5lab in (("amt60", "低成交额"), ("turntrend", "换手率趋势"),
                             ("ivol60", "低特质波动")):
            if not P5_ON.get(_p5n):
                continue
            _p5pct = _p5rec.get(_p5n)
            if _p5pct is None:
                continue
            _s5 = _p5_tier_score(_p5pct)
            if _s5:
                p5_score += _s5
                p5_detail.append(f"{_p5lab}池内前{int(round((1 - _p5pct) * 100))}%{_s5:+d}")
        enhance += p5_score

        # ── 技术形态分 (2026-07-26): 把驾驶舱 A 档条件合并进主站打分 ──
        # 🔴 2026-10-25 主人令·因子清账：整个 form 维度下架（DELIST_DIMS.form）。
        #   实泘（846池票×38再平衡日）：EMA≥5 −0.57%(t=−2.06, n=8574) 实锤拖累（池内结构
        #   完美=已涨过头）；EMA3-4/1-2、非涨停、RSI<68、20日涨幅<35% 全 NO_EDGE；
        #   涨停−5 惩罚方向无证据（涨停组反而 +0.97%）。form 置零后中性化 rank 全同列
        #   → 零中心贡献自然归零，无需改后处理。
        ema_up = s.get("ema_up") or latest.get("ema_up") or 0
        limit_up = bool(s.get("当日涨停") or latest.get("当日涨停") or False)
        form_score = 0
        form_detail = []
        if DELIST_DIMS.get("form"):
            form_detail = []
        else:
            if ema_up >= 5:
                form_score += 5
                form_detail.append(f"EMA结构={ema_up}")
            elif ema_up >= 3:
                form_score += 3
                form_detail.append(f"EMA结构={ema_up}")
            elif ema_up >= 1:
                form_score += 1
                form_detail.append(f"EMA结构={ema_up}")
            if not limit_up:
                form_score += 2
                form_detail.append("非涨停")
            if pct20 < 35:
                form_score += 2
            if rsi < 68:
                form_score += 2
            if sig_jinzuan and has_chan and ema_up >= 5 and rsi < 68 and pct20 < 35 and not limit_up:
                form_score += 5
                form_detail.append("形态A(金钻+缠论)")
            # 涨停过热直接惩罚（与形态A条件对齐）
            if limit_up:
                form_score -= 5

        # 资金动力 (0 ~ +10)
        # 🔴 2026-10-25 主人令·因子清账：fund 维度下架（DELIST_DIMS.fund）。
        #   by_factor 实泘：主力净流入+龙虎榜命中组 T+5 超额 −0.801%(n=69) drop
        #   = 正向加分却给跑输票加分 → 拖累。仅留展示，不进 raw_total。
        fund = 0
        fund_detail = []
        if DELIST_DIMS.get("fund"):
            fund_detail = []
        else:
            # 主力（capital_flow_data 单位为【亿元】，非旧 main_stock 的万元）
            main_net = main_map.get(raw_code, 0)
            if main_net >= 1:
                fund += 5
                fund_detail.append(f"主力净流入+{main_net:.2f}亿")
            elif main_net > 0:
                fund += 2
                fund_detail.append(f"主力净流入+{main_net:.2f}亿")
            elif main_net <= -1:
                fund -= 2
                fund_detail.append(f"主力净流出{main_net:.2f}亿")

            # 龙虎榜：仅保留「机构净买入」正期望分支；机游共振已剔除（2026-08-30 P0）
            lhb_info = lhb_map.get(raw_code)
            if lhb_info and lhb_info["inst_net"] > 0:
                fund += 3
                fund_detail.append(f"龙虎榜+{lhb_info['inst_net']:.0f}万")

            # 北向资金：2024年5月起港交所不再披露明细，仅data_date空壳，不再加分
            # 铁律：宁可空着也不用假数据

            # 🔴 2026-10-17 审计修复：主力/龙虎榜两源全空时显式标注「无数据」，
            #   不与「数据差」混同（0 分 + 空明细会被前端读成「无主力关注」）。
            if not fund_detail and _dim_src_empty["fund_main"] and _dim_src_empty["fund_lhb"]:
                fund_detail.append("无数据（主力资金/龙虎榜上游缺失，非零流入）")

        # 板块共振 (0 ~ +10)
        # 🔴 2026-10-25 主人令·因子清账：sector 维度下架（DELIST_DIMS.sector）。
        #   by_factor 实泘：板块资金共振命中组 T+5 超额 −0.415%(n=272) drop。仅留展示。
        sector_score = 0
        sector_detail = ""
        stock_sectors = ind_map.get(raw_code, []) or s.get("sectors", [])
        if isinstance(stock_sectors, dict):
            # industry_map 格式可能是 {sector_name: ...}
            stock_sectors = list(stock_sectors.keys()) if isinstance(stock_sectors, dict) else []
        elif isinstance(stock_sectors, str):
            stock_sectors = [stock_sectors]

        sector = s.get("sector", "")
        if sector and sector not in stock_sectors:
            stock_sectors = [sector] + stock_sectors

        # 取【最强流入】的单个赛道板块，而非求和 —— 概念板块高度重叠，求和会
        # 重复计数：实测亨通光电 19 个概念求和达 -1338.91 亿，而全市场最大净流入
        # 板块仅 32.94 亿，数量级完全失真（同一笔资金被重复计了 N 次）。
        # 🔴 初值用 None 而非 0：原写法下若所有板块均为负（弱势市况），
        #    `flow > 0` 恒不成立 → best 保持 0 → 既不加也不扣，
        #    板块失血被当成「无数据」放过。
        best_sector_flow = None
        best_sector_name = ""
        for sec_name in stock_sectors:
            flow = sector_flow_in.get(sec_name)
            if flow is None:
                continue
            if best_sector_flow is None or flow > best_sector_flow:
                best_sector_flow = flow
                best_sector_name = sec_name

        # 🔴 2026-10-17 审计修复：行业映射整表缺失时显式标注，不与「无热门板块」混同。
        # 🔴 2026-10-25 因子清账：sector 已下架 → 不再计分，仅保留 best_sector 展示。
        if not DELIST_DIMS.get("sector"):
            if best_sector_flow is None:
                sector_detail = ""                      # 无板块资金数据，不编造
            elif best_sector_flow > 5:
                sector_score += 5
                sector_detail = f"{best_sector_name}+{best_sector_flow:.1f}亿"
            elif best_sector_flow > 1:
                sector_score += 2
                sector_detail = f"{best_sector_name}+{best_sector_flow:.1f}亿"
            elif best_sector_flow < -5:
                sector_score -= 3                       # 修复后此处才真正可能触发
                sector_detail = f"{best_sector_name}{best_sector_flow:.1f}亿"
            else:
                sector_detail = f"{best_sector_name}{best_sector_flow:+.1f}亿"
        else:
            sector_detail = "" if best_sector_flow is not None else ""
        if not sector_detail and _dim_src_empty["sector"]:
            sector_detail = "无数据（板块资金/行业映射上游缺失）"

        # 机构/投行 (0 ~ +7)  2026-08-28：mahoro 已移除，只剩 52周新高 + 分析师关注
        # 🔴 2026-10-25 主人令·因子清账：inst 维度下架（DELIST_DIMS.inst）。
        #   实泘：52周新高池内 −0.05%(t=−0.02, n=65) NO_EDGE；分析师关注无历史数据 NO_DATA。
        #   （旧「IC 最强 +0.116」为候选池内自相关诊断，非前向期望证据。）
        inst = 0
        inst_detail = []
        if DELIST_DIMS.get("inst"):
            inst_detail = []
        else:
            if raw_code in w52_codes or name in w52_names:
                inst += 4
                inst_detail.append("52周新高")

            if raw_code in analyst_codes or name in analyst_names:
                inst += 3
                inst_detail.append("分析师关注")

            # 🔴 2026-10-17 审计修复：两源全空时显式标注，不与「未入选」混同。
            if not inst_detail and _dim_src_empty["inst_w52"] and _dim_src_empty["inst_analyst"]:
                inst_detail.append("无数据（52周新高/分析师上游缺失，非未入选）")

        # ── 止损位 / 目标价 ──
        close_price = latest.get("close") or s.get("close") or 0
        # 🔴 2026-09-22：当日行情优先（候选池 history 的 close 滞后 1~3 日、甚至为 0）
        _qcode = raw_code
        _q = quote_snapshot()["map"].get(str(_qcode))
        _q_price = _q.get("price") if _q else None
        if _q_price:
            close_price = _q_price
        # 近5日最低/最高收盘价（用于辅助计算）
        recent_closes = []
        sorted_hist_all = sorted(hist, key=lambda h: h.get("date", ""), reverse=False)
        for h in sorted_hist_all:
            hc = h.get("close", 0)
            if hc and hc > 0:
                recent_closes.append(hc)
        recent5 = recent_closes[-5:] if len(recent_closes) >= 5 else recent_closes
        recent20 = recent_closes[-20:] if len(recent_closes) >= 20 else recent_closes

        # 方案三统一口径（此处只有收盘价序列，用降级版：固定10%止损 + R:R=1.5止盈）
        stop_loss, target_price = 0, 0
        stop_loss_method, target_price_method, risk_reward = "", "", 0
        # 🔴 2026-09-22 主人令「我要最真实算出来的」：止损三件套优先取**全站单一真源**
        #    data/STOCK_STOP_DATA.js（gtimg 真实 250 根日K 精确口径，与候选卡同源）。
        #    命中时 close 一并采用，确保「展示价 / 止损基准 / 目标价基准」同源同口径。
        #    未命中（非当日 / 不在 509 只覆盖内）才回退下面的序列降级口径 —— 不伪造。
        _ss = stop_snapshot()["map"].get(str(raw_code))
        _close_src = None
        if _ss:
            close_price = _ss["close"]
            stop_loss = _ss["stop_loss"]
            target_price = _ss["target_price"]
            stop_loss_method = _ss["stop_loss_method"]
            target_price_method = _ss["target_price_method"]
            risk_reward = _ss["risk_reward"]
            _close_src = "STOCK_STOP_DATA"
        elif close_price and close_price > 0:
            _board = s.get("board_label", "") or board_from_code(raw_code)
            # 🔴 2026-09-22：止损/目标价基准须含当日收盘（历史序列最后一根滞后）
            _stop_seq = list(recent_closes)
            if _q_price and (not _stop_seq or _stop_seq[-1] != _q_price):
                _stop_seq.append(_q_price)
            _st = compute_stop_target_from_closes(_stop_seq or [close_price], board=_board, strategy="general")
            if _st:
                stop_loss = _st["stop_loss"]
                target_price = _st["target_price"]
                stop_loss_method = _st["stop_loss_method"]
                target_price_method = _st["target_price_method"]
                risk_reward = _st["risk_reward"]
            _close_src = quote_snapshot()["source"] if (_q and _q_price) else "history"

        # ── 基本面质量分（复用 fundamental_helper，与驾驶舱口径一致；
        #     含港股中性兜底：旧数据 hk 误标 D 自动修正为中性；含消息面加减分）──
        # 格式: fundamental_stocks["hk_00005"] = {grade, score, roe, revenue_growth, reason, news}
        mkt = s.get("market", "")
        raw_code = s.get("code", "")
        fq_key = fq_key_of(mkt, raw_code)
        fq = fundamental_stocks.get(fq_key, {})
        quality_score, quality_grade, quality_detail = quality_points(fq)

        # 🔴 2026-10-01 质量分时效+活跃度衰减（根治「总这几只」）：
        #   RC2 报告期时效（fq.period，无则=1.0） / RC3 当前无信号打折。
        #   quality_effective 同时作为 raw_total 的「质量」项与卡片展示的 score_quality，
        #   保证前端展示与排序口径一致（不再展示虚高的 38 分静态质量）。
        # 🔴 2026-10-25 主人令·因子清账：quality 正向倾斜下架（DELIST_DIMS.quality_score）——
        #   by_factor 实泘命中组 T+5 超额 −1.027%(n=679 最大样本) drop；质差一票否决保留。
        _q_period = (fq or {}).get("statDate")
        if DELIST_DIMS.get("quality_score"):
            quality_effective = 0.0
        else:
            quality_effective = (quality_score
                                 * QUALITY_WEIGHT
                                 * POOL_QUALITY_WEIGHT
                                 * report_age_factor(_q_period)
                                 * activity_factor(sig_count))

        # ── 质差股一票否决（2026-09-07 主人令·贝塔派审计缺口补齐）──
        # 共振链此前只做加分没有垃圾票出清。ST/当期亏损/营收崩塌直接出局，
        # 不进 TOP10 → 三重共识 → 最终推荐任何下游环节。缺数据一律中性放行。
        # ⚠️ 刻意不用 D 档否决：银行/券商低 ROE 全被标 D（行业歧视非质差），实证后收窄。
        _veto_reason = quality_veto(name, fq)
        if _veto_reason:
            print(f"  ⛔ 质差一票否决 {name}({raw_code}): {_veto_reason}")
            VETO_COUNT += 1
            continue

        # ── 跌停日一票否决（2026-10-09 主人令·源杰科技 -20%/-东山精密 -10% 跌停封死仍被推 Top3 实证）──
        # 口径：信号日涨跌幅触及/逼近跌停（10cm 板 ≤-9.7%，20cm 板 ≤-19.7%）⇒ 禁入。
        # 依据：①79 档 top10_daily 账本回测，跌停日入选 T+5 胜率 28.6%(n=7) vs 普通日 38.2%；
        #      ②跌停收盘次日常低开、真实不可成交（盘后推荐无意义）；③支撑/止损位全建立在
        #        错误价格结构上（实证 support 1439 > close 1290）。20cm 板=300/301/688/689。
        _pct_day = latest.get("pct_chg")
        if not isinstance(_pct_day, (int, float)):
            _pct_day = s.get("pct_chg")
        if (isinstance(_pct_day, (int, float))
                and raw_code.isdigit() and len(raw_code) == 6):
            _lim = 20.0 if raw_code[:3] in ("300", "301", "688", "689") else 10.0
            if _pct_day <= -(_lim - 0.3):
                print(f"  ⛔ 跌停日一票否决 {name}({raw_code}): 信号日 {_pct_day}% 触及 {_lim}cm 跌停阈 ⇒ 禁入")
                VETO_COUNT += 1
                continue

        # ── 原始总分（各维度绝对加分之和）──
        # 🔴 2026-10-01 C 类：inst 为 IC 最强因子(+0.116/ICIR0.435) → 加权 ×3（🔴 2026-10-23 主人令·P2 再平衡，原 ×2）
        #   form 改走横截面中性化（循环后统一 rank 零中心 ±4），raw_total 拆出 noform 便于重算。
        inst_effective = inst * INST_WEIGHT
        _raw_noform = base + enhance + fund + sector_score + inst_effective + quality_effective
        raw_total = _raw_noform + form_score * FORM_WEIGHT

        # ── 个股历史胜率/期望因子（2026-10-23 主人令·嵌入因子榜）──
        # 复用 gen_stock_winrate 的收缩胜率分，把"高胜率高期望"做实进因子榜。
        # 必须同步进 _raw_noform：横截面中性化后 1903 行用它重建 total_score（raw_total 此处仅为过程量），
        # 与回测反哺(1804)同处理，确保"实现=意图"。无记录→0（中性，不影响原候选）。
        # 🔴 P0-a/P1 同步捕获原始 winrate_score / T+5 胜率明细，供终排序段做
        #    rank-fusion 与强制降级（跨截面名次需全池样本，只能在循环后算）。
        _wr_code6 = _code6(raw_code)
        wr_term = _winrate_term(_wr_code6)
        _wr_rec = _WINRATE_MAP.get(str(_wr_code6)) or {}
        _wr_score_raw = _num_or_none(_wr_rec.get("winrate_score"))
        _h5 = (_wr_rec.get("horizons") or {}).get("5") or {}
        _wr_win5 = _num_or_none(_h5.get("win"))
        _wr_n5 = _num_or_none(_h5.get("n"))
        # 🔴 2026-11-02 主人令：winrate 降级为置信微调（原 ±55 主项 → ×WR_CONF_WEIGHT=0.2 ≈ ±11 修正），
        #   不再承担主排序。主排序交由下方预期前瞻收益项 expected_return_term。
        _raw_noform += wr_term * WR_CONF_WEIGHT
        raw_total += wr_term * WR_CONF_WEIGHT

        # ── 🔴 2026-11-02 预期前瞻收益率主项（替代原 winrate 主项，亦覆盖原 backtest T+5 edge 角色）──
        #   用 by_signal 的 ret5/ret10 前瞻收益混合，跨「有数据」组合中心化到 ±EXP_RET_TERM_MAX(55)，
        #   使「预期前瞻收益最高」的票真正排到前排。此即原 backtest 项的升级版（forward-return 信号仍在
        #   _raw_noform 内，满足 C 类「收益信号不可漏」铁律），故下方不再单独累加 score_backtest，避免同信号重复计入。
        sig_tuple = (has_chan, sig_jinzuan, has_jigou, has_trend)
        bt_ex5 = bt_excess5_for(*sig_tuple)          # 保留作展示（T+5 超额），不进 raw_total
        score_backtest = max(-10, min(10, round(bt_ex5)))
        # 🆕 2026-11-18 整改⑤：传入当前市况，开门时用开门日条件期望修正组合前瞻收益
        exp_ret_term = expected_return_term(*sig_tuple, current_regime=current_regime)
        _raw_noform += exp_ret_term
        raw_total += exp_ret_term
        # 🔴 2026-11-02 主人令·收益率提升核心：RPS 动量主导项（HC 子集内真正分高下）
        #   回测证明动量因子 T+90 +12% / T+250 +46% 是当前能提升收益率的因子；
        #   原 expected_return_term 在 HC 子集(sig_tuple 全员 1,1,*,* 同值)内失效 → 本项补位作主区分。
        _rps_pct = (_RPS_PCT.get(raw_code) or {}).get("rps", 0.5)
        rps_term = (_rps_pct - 0.5) * 2.0 * _RPS_TERM_MAX_DYN
        _raw_noform += rps_term
        raw_total += rps_term
        # 🔴 2026-11-18 个股级前瞻 Alpha（同信号组合内真正分高下）；FAIL 时 _ALPHA_TERM_MAX_DYN=0 → 零影响
        _alpha_pct = _ALPHA_SCORES.get(raw_code, 0.5)
        alpha_term = (_alpha_pct - 0.5) * 2.0 * _ALPHA_TERM_MAX_DYN
        _raw_noform += alpha_term
        raw_total += alpha_term
        # T+5 胜率（用于前端展示；改动15 从 win10 改 win5 —— T+10 胜率同样被 β 撑高：
        #   by_signal "1,1,0,0" win10=72.5% 但 win5 仅 48.1%，展示 T+10 会误导主人）
        _wr_rec = BT_BY_SIGNAL.get(f"{int(has_chan)},{int(sig_jinzuan)},{int(has_jigou)},{int(has_trend)}")
        win_rate = float((_wr_rec or {}).get("win5", 50.0)) if _wr_rec else 50.0

        # 🚦 P0-1 门禁乘子：IC × Regime 联合微调（早于归一化，确保 max_score 口径一致）
        raw_total = raw_total * gate_multiplier

        # ── 归一化到 0~100 ──
        # 分母见模块顶部 NORM_DIVISOR 注释：250 已使 ≥80 分不可达，现校准为 130
        # 🔴 2026-11-18 主人令「我不是要历史收益好，我是要测算推荐未来收益最好的股」·范式切换（覆盖 11-14 实绩榜）：
        #   废除「_perf_raw=winrate_score 历史实绩覆盖」特例，全票统一走前瞻综合分 raw_total：
        #     预期前瞻收益 exp_ret_term(±15, backtest_expectancy walk-forward T+5/T+10)
        #     + RPS 动量(≤±55, OOS 证据门控自动定级，今日 B 级=0 禁入)
        #     + 信号 edge(base) + 资金/板块/机构 + form 横截面中性化
        #     + winrate 仅 ×0.2 置信微调 + winrate_fusion ±5 微调 + demote −10 风险闸。
        #   历史实绩 winrate_score 降为纯展示字段（win5/avg5 照常透出），不再参与主排序。
        #   FINAL_RECOMMEND(final_score:=total_score) 与跨产物一致性链闸口径自动一致。
        total = round(min(100, max(0, raw_total / NORM_DIVISOR * 100)), 1)
        _fusion_score = total

        # ── Regime 驱动的行业风格微调（2026-08-29 元模型升级）──
        #   根据 market_regime 推荐/规避板块，给个股 ±8% 的分数乘数。
        #   当前为保守微调，后续结合 v8_factor_ic.py 滚动 IC 再进一步校准。
        regime_adj = 1.0
        if _meta_model is not None:
            try:
                regime_adj = _meta_model.sector_multiplier(stock_sectors, stock_sectors)
                if regime_adj != 1.0:
                    total = round(min(100, max(0, total * regime_adj)), 1)
            except Exception as _e:
                print(f"  ⚠️ {name}({raw_code}) regime 调整失败: {_e}")

        scored.append({
            "code": raw_code,
            "full_code": key,
            "name": name,
            "market": s.get("market", ""),
            "board": s.get("board_label", ""),
            "sig_count": sig_count,
            # 🔴 2026-09-22：展示价用当日行情（与止损基准同口径），无当日快照则回退历史值
            "close": close_price or latest.get("close") or s.get("close") or 0,
            "pct_chg": (_q["pct"] if (_q and _q.get("pct") is not None)
                        else (latest.get("pct_chg") or s.get("pct_chg") or 0)),
            "close_source": (_close_src or "history"),
            "pct_chg_20d": pct20 or 0,
            "breakout_5d": breakout_5d,
            "total_score": total,
            "fusion_score": _fusion_score,
            "winrate_score": (_wr_score_raw if _wr_score_raw is not None else None),
            "win5": (_wr_win5 if _wr_win5 is not None else None),
            "avg5": ((_h5.get("avg") if _h5 else None)),
            "win_rate": win_rate,
            "current_regime": current_regime,
            "regime_ok": _regime_ok,
            "regime_reason": _regime_reason,
            "regime_open": regime_open,
            "regime_adjust": regime_adj,
            "quality_grade": quality_grade,
            "quality_score": round(quality_effective, 1),
            "sectors": stock_sectors[:8] if isinstance(stock_sectors, list) else [],
            "stop_loss": stop_loss,
            "target_price": target_price,
            "stop_loss_method": stop_loss_method,
            "target_price_method": target_price_method,
            "risk_reward": risk_reward,
            "stop_precise": False,
            # C 类中性化暂存：循环后统一 rank 中性化重算 total（键名下划线=不进 JSON 产物）
            "_form_raw": form_score,
            "_raw_noform": _raw_noform,
            "_gate": gate_multiplier,
            # 🔴 P0-a/P1：胜率 rank-fusion 与强制降级的原始证据（下划线=不进产物）
            "_wr_score_raw": _wr_score_raw,
            "_wr_win5": _wr_win5,
            "_wr_n5": _wr_n5,
            "breakdown": {
                "base": base,
                "enhance": enhance,
                "form": form_score,
                "fund": fund,
                "sector": sector_score,
                "inst": round(inst_effective, 1),
                "quality": round(quality_effective, 1),
                "backtest": score_backtest,
                "winrate": round(wr_term, 1),
                "rps": round(rps_term, 1),
                "alpha": round(alpha_term, 1),
                "alpha_oos": _ALPHA_META.get("verdict"),
                "oos_grade": _OOS_GATE_REPORT.get("rps", ("?", 0, ""))[0],
                "oos_rps_weight": round(_RPS_TERM_MAX_DYN, 1),
                "breakout": 5 if breakout_5d else 0,
                "research": research_score,
                "p4": p4_score,
                "p5": p5_score,
                "signals": {
                    "chan": has_chan,
                    "jinzuan": has_qizhang or has_huangzhu,
                    "jigou": has_jigou,
                    "trend": has_trend,
                    "form_A": sig_jinzuan and has_chan and ema_up >= 5 and rsi < 68 and pct20 < 35 and not limit_up,
                },
            },
            "win_rate": round(win_rate, 1),
            "details": {
                "consecutive_days": consecutive,
                "form": " | ".join(form_detail) if form_detail else "",
                "fund": " | ".join(fund_detail) if fund_detail else "",
                "sector": sector_detail,
                "inst": " | ".join(inst_detail) if inst_detail else "",
                "quality": quality_detail,
                "research": " | ".join(research_detail) if research_detail else "",
                "p4": " | ".join(p4_detail) if p4_detail else "",
                "p5": " | ".join(p5_detail) if p5_detail else "",
            },
        })

    # ── 5. 排序取TOP20 ──
    # 🔴🔴 2026-10-23 主人令「收益最高+胜率最高做实」P0-a/P1（在 form 中性化前入账，走同一归一口径）：
    #   P0-a 胜率 rank-fusion：按当日候选池内 winrate_score 横截面名次百分位，
    #     给 (pct−0.5)×2×WR_FUSION_SPAN 的 raw 加项——因子分与胜率名次两榜分歧时，
    #     由胜率名次实质拉动排序（不再只靠 ±1 分 edge 微调）。无记录→0.5 中性。
    #     回退：V8_WR_RANK_FUSION=0 关闭。
    #   P1 强制降级：T+5 胜率 < 30%（样本≥3）⇒ 扣 WINRATE_DEMOTE_RAW raw（≈−23 分），
    #     产物标 winrate_demote=true；final_recommend Top3 另有硬闸双保险。
    #     回退：V8_WR_DEMOTE=0 关闭。
    _env_fusion = os.environ.get("V8_WR_RANK_FUSION", "1").strip() != "0"
    _env_demote = os.environ.get("V8_WR_DEMOTE", "1").strip() != "0"
    _demote_count = 0
    if scored:
        # 胜率分横截面名次百分位（有记录者参与排名，无记录者中性 0.5）
        _wr_idx = [i for i, s in enumerate(scored) if s.get("_wr_score_raw") is not None]
        _wr_sorted = sorted(_wr_idx, key=lambda i: scored[i]["_wr_score_raw"])
        _n_wr = len(_wr_sorted)
        _pct_of = {}
        for _rk, _i in enumerate(_wr_sorted):
            _pct_of[_i] = (_rk + 0.5) / _n_wr if _n_wr > 1 else 0.5
        for _i, s in enumerate(scored):
            if _env_fusion:
                _pct = _pct_of.get(_i, 0.5)
                _fus = (_pct - 0.5) * 2.0 * WR_FUSION_SPAN
                s["_raw_noform"] += _fus
                s["breakdown"]["winrate_fusion"] = round(_fus, 1)
            else:
                s["breakdown"]["winrate_fusion"] = 0.0
            if _env_demote:
                _w5, _n5 = s.get("_wr_win5"), s.get("_wr_n5")
                if (_w5 is not None and _n5 is not None
                        and _n5 >= WINRATE_DEMOTE_MIN_N and _w5 < WINRATE_DEMOTE_LINE):
                    s["_raw_noform"] -= WINRATE_DEMOTE_RAW
                    s["breakdown"]["winrate_demote"] = True
                    _demote_count += 1
                else:
                    s["breakdown"]["winrate_demote"] = False
            else:
                s["breakdown"]["winrate_demote"] = False
        if _env_fusion:
            print(f"  ⚖️ 胜率 rank-fusion：池内有胜率记录 {_n_wr}/{len(scored)} 只，"
                  f"跨度 ±{WR_FUSION_SPAN:g} raw（V8_WR_RANK_FUSION=1）")
        if _demote_count:
            print(f"  🔻 T+5 胜率<{WINRATE_DEMOTE_LINE:g}%（n≥{WINRATE_DEMOTE_MIN_N}）强制降级：{_demote_count} 只"
                  f"（-{WINRATE_DEMOTE_RAW:g} raw，V8_WR_DEMOTE=1）")
    # 🔴 2026-10-01 C 类：form 横截面中性化（全候选 rank 零中心 ±FORM_NEUT_SCALE，
    #    消除「趋势日全员齐 6 分」的量纲膨胀；与 gate/regime 口径一致地重算 total）
    if scored:
        _neut = rank_neutralize([s["_form_raw"] for s in scored], FORM_NEUT_SCALE)
        for s, fn in zip(scored, _neut):
            # 🔴 2026-11-18 范式切换：废除 11-14「实绩票跳过中性化」特例，全票统一重建
            #   （前瞻综合分 + form 横截面中性化，同一归一口径；历史实绩不再参与主排序）。
            raw_eff = (s["_raw_noform"] + fn) * s["_gate"]
            s["total_score"] = round(min(100, max(0, raw_eff / NORM_DIVISOR * 100)) * s.get("regime_adjust", 1.0), 1)
            s["breakdown"]["form"] = round(fn, 2)   # 展示与排序口径一致（有效 form）
    scored.sort(key=lambda x: -x["total_score"])
    if VETO_COUNT:
        print(f"  ⛔ 质差一票否决合计: {VETO_COUNT} 只（ST/当期亏损/营收崩塌，未进评分）")

    # 🔴 2026-10-26 主人令·高信念输出（仅金钻+缠论共振，不凑数、且全量吐出）：
    #   诊断(by_signal 1,1,0,0) 实证全市场唯一正 edge 组合：T+10 +4.64% / 胜率 61.9%（n=171）；
    #   jinzuan / jigou / trend 单维或负组合均负期望，旧逻辑却把它们顶进 TOP10 前排。
    # 🔴 2026-11-04 主人令「不强制双共振」：V8_HIGH_CONVICTION 默认改关（"0"）。
    #   终选输出 = 金股池按「预期前瞻收益」综合分（exp_ret walk-forward + 证据门控动量 + winrate 置信微调）降序 top20
    #     （2026-11-18 主人令「测算未来收益最好的股」范式；历史实绩降为展示字段），不再强制「chan & jinzuan」共振。
    #   设 V8_HIGH_CONVICTION=1 可回退高信念双共振模式（金钻+缠论，全量输出）。
    # 🔴 2026-10-30 根因修复：HC 重赋值前捕获真实金股池规模（非双共振子集），
    #   避免 total_scored 被误报为 54（双共振子集）而掩盖真实 800 池 → 主人误判「池子掉到45/冻住」。
    _pool_total = len(scored)
    # 🔴 2026-11-30 主人令「这种会误导的都删除干净」：原此处有一段 chan_src 透明度透出，
    #   读取 data/chan_buy_point_signals.json（ima「缠论买点每日推荐」的旧信号账本）并写入
    #   产物 chan_source 字段（stale / stale_days / signal_dates）。
    #   删除根因（三重重罪）：
    #     ① 源已迁走：该 ima 目录 2026-09-30 已被高手改名「短线情绪选股」并换 folder_id，
    #        旧账本自 09-28 后再无更新，账面永远停在 9 月；
    #     ② 无人消费：前端 index.html 全站零处读取 chan_source（grep 实证），纯死负载；
    #     ③ 严重误导：产物里 stale_days=68 的字段让每次审计都判「缠论信号停更 68 天」，
    #        而真正参与评分的 has_chan 来自日 K 线每日实时计算（gp_stocks[key].history[-1]），
    #        完全新鲜 —— 曾导致我误判要「停用过期缠论信号」，差点杀掉真实信号。
    #   结论：整段删除，不再生成 chan_source，也不保留「假透明度」字段。
    _hc = os.environ.get("V8_HIGH_CONVICTION", "0").strip() == "1"
    _hc_cap = int(os.environ.get("V8_HC_CAP", "0"))
    _hc_limit = _hc_cap if _hc_cap > 0 else None  # None=全量
    _SELECTION_MODE = "top_by_expected_return"
    if _hc:
        _reso = [s for s in scored
                 if (s.get("breakdown", {}).get("signals", {}) or {}).get("jinzuan")
                 and (s.get("breakdown", {}).get("signals", {}) or {}).get("chan")]
        # 🔴 2026-10-30 根因修复：双共振集内 total_score 几乎不可分(max 43.3/130、0只过80)，
        #   纯按总分排序导致 top-10 看似卡死。加次级键：优先新触发的高信念形态(form_A=金钻+缠论A形)，
        #   其次连续共振天数，让新冒头的高信念票自然轮动到前排；不引入非双共振票（HC 高信念模式专属逻辑，V8_HIGH_CONVICTION=1 时生效）。
        _reso.sort(key=lambda x: (
            -x["total_score"],
            -int(bool((x.get("breakdown", {}).get("signals", {}) or {}).get("form_A", False))),
            -x.get("details", {}).get("consecutive_days", 0),
        ))
        scored = _reso if _hc_limit is None else _reso[:_hc_limit]
        _SELECTION_MODE = "high_conviction_resonance"
        _cap_txt = f"前 {_hc_limit} 只" if _hc_limit else "全量"
        print(f"  🎯 高信念模式（V8_HIGH_CONVICTION=1 启用）：金钻+缠论共振 {len(_reso)} 只 → 输出{_cap_txt}（不凑数，0 只即空仓）")

    # 格式化为简洁输出（含完整评分明细）
    # 🔴 2026-10-23 晚主人令撤销「金池排除港股」：港股照常进因子榜，不排除。
    top10 = []
    # 🔴 2026-10-26 主人令：HC 模式全量吐出共振票；传统模式仍取前 20
    _out_list = scored if _hc else scored[:20]
    for i, s in enumerate(_out_list):
        bd = s["breakdown"]
        dt = s["details"]
        top10.append({
            "rank": i + 1,
            "code": s["code"],
            "name": s["name"],
            "market": s["market"],
            "board": s["board"],
            "sig_count": s["sig_count"],
            "close": s["close"],
            "pct_chg": s["pct_chg"],
            "close_source": s.get("close_source", "history"),
            "pct_chg_20d": s["pct_chg_20d"],
            "breakout_5d": s.get("breakout_5d", False),
            "total_score": s["total_score"],
            "current_regime": s.get("current_regime", ""),
            "regime_open": s.get("regime_open", False),
            "regime_adjust": s.get("regime_adjust", 1.0),
            "sectors": s["sectors"],
            "industry": _industry_of(s["code"]),
            "stop_loss": s["stop_loss"],
            "target_price": s["target_price"],
            "stop_loss_method": s.get("stop_loss_method", ""),
            "target_price_method": s.get("target_price_method", ""),
            "risk_reward": s.get("risk_reward", 0),
            "stop_precise": s.get("stop_precise", False),
            "score_base": bd["base"],
            "score_enhance": bd["enhance"],
            "score_form": bd.get("form", 0),
            "score_fund": bd["fund"],
            "score_sector": bd["sector"],
            "score_inst": bd["inst"],
            "score_quality": bd.get("quality", 0),
            "score_backtest": bd.get("backtest", 0),
            "score_breakout": bd.get("breakout", 0),
            "score_research": bd.get("research", 0),
            "score_p4": bd.get("p4", 0),
        "score_p5": bd.get("p5", 0),
            "score_winrate": bd.get("winrate", 0),
            "score_winrate_fusion": bd.get("winrate_fusion", 0),
            "winrate_demote": bd.get("winrate_demote", False),
            "wr_win5": s.get("_wr_win5"),
            "wr_n5": s.get("_wr_n5"),
            "winrate_score": s.get("winrate_score"),
            "win5": s.get("win5"),
            "avg5": s.get("avg5"),
            "wr_score_raw": s.get("_wr_score_raw"),
            "win_rate": s.get("win_rate", None),
            "quality_grade": s.get("quality_grade", ""),
            "signals": bd["signals"],
            "consecutive_days": dt["consecutive_days"],
            "form_detail": dt.get("form", ""),
            "fund_detail": dt["fund"],
            "sector_detail": dt["sector"],
            "inst_detail": dt["inst"],
            "quality_detail": dt.get("quality", ""),
            "research_detail": dt.get("research", ""),
            "p4_detail": dt.get("p4", ""),
        "p5_detail": dt.get("p5", ""),
        })

    count_80plus = sum(1 for s in scored if s.get("total_score", 0) >= 80)
    max_score = max((s.get("total_score", 0) for s in scored), default=0)
    regime_summary = _meta_model.regime_summary() if _meta_model is not None else {}
    result = {
        "update_time": v8_date.data_session_date() + " " + datetime.now().strftime("%H:%M:%S"),
        "selection_mode": _SELECTION_MODE,
        "hc_cap": _hc_limit if _hc else None,
        "hc_count": len(scored) if _hc else None,
        "total_scored": _pool_total,
        "pool_total": _pool_total,
        "count_80plus": count_80plus,
        "max_score": max_score,
        "norm_version": NORM_VERSION,
        "norm_divisor": NORM_DIVISOR,
        # 🔴 2026-08-28：可信回测（入场=次日开盘、扣往返 0.20%、基准=上证指数）
        #    显示持有期与超额收益强相关：
        #      T1 −0.58% / T3 −1.96% / T5 −1.87%  ← 短期跑输大盘
        #      T10 +6.05%(胜率64.5%) / T20 +5.92%(胜率75.1%)  ← 中长持有才有 alpha
        #    故全站默认建议持有 10 个交易日，前端可直接展示。
        "suggested_hold_days": 10,
        "regime_summary": regime_summary,
        # 🚦 P0-1 门禁信号透出（前端可直接展示 ic/regime/乘子，便于主人审核）
        "gate_info": {
            "current_regime": current_regime,
            "regime_ok": _regime_ok,
            "regime_reason": _regime_reason,
            "regime_open": regime_open,
            "ic_weight": ic_weight,
            "ic_action": ic_action,
            "regime_weight": regime_weight,
            "regime_action": regime_action,
            "gate_multiplier": round(gate_multiplier, 4),
            "applied_to": "ge3 (generate_top10)",
        },
        "top10": top10,
        # 2026-10-26 主人令·行业上限：top 行业集中度透明度（前端执行卡据此做 ≤30% 约束）
        "industry_exposure": _industry_exposure(top10),
        # 🔴 2026-10-17 审计修复：本轮评分维度上游缺失清单（空=全源正常）。
        #   消费者（前端「每日因子计算」/最终推荐页）可据此把该维度显示为「无数据」，
        #   杜绝「数据缺失」被读成「数据差」。打分数学未变（见 _dim_src_empty 处注释）。
        "data_missing": [k for k, v in _dim_src_empty.items() if v],
        # 🆕 2026-11-14 主人令「一劳永逸」：榜单有效性闸门（分辩度/缺失维度），
        # 前端「最终推荐/终选输出/因子榜」据此显示红色「榜单有效性预警·暂不可全信」。
        # 🔴 2026-11-30：传入 gate_multiplier，分辩度改用乘子前口径判（避免大盘观望时必然假降级）。
        "validity": _assess_validity(top10, max_score, [k for k, v in _dim_src_empty.items() if v], gate_multiplier),
        # 🆕 2026-11-30 原料洁净双闸透明化（K线时效 / 港股口径），供运维页与自愈链核对
        "kline_gate": _KLINE_GATE_INFO,
    }

    # 保存当日文件
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    # 保存历史：当日快照 + 历史汇总（供历史追踪）
    try:
        hist_dir = os.path.join(DATA_DIR, "history")
        os.makedirs(hist_dir, exist_ok=True)
        today_str = v8_date.data_session_date()
        daily_file = os.path.join(hist_dir, f"top10_daily_{today_str.replace('-', '')}.json")
        with open(daily_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        hist_file = os.path.join(hist_dir, "top10_daily_history.json")
        hist = load_json(hist_file, {})
        if not isinstance(hist, dict):
            hist = {}
        hist[today_str] = {
            "count_80plus": count_80plus,
            "total_scored": _pool_total,
            "max_score": max_score,
            "update_time": result["update_time"],
        }
        with open(hist_file, "w", encoding="utf-8") as f:
            json.dump(hist, f, ensure_ascii=False, indent=2)

        # 归一化历史快照（一次性过渡，保证旧 raw 分不影响回测口径）
        _migrate_old_top10_scores(hist_dir)
    except Exception as e:
        print(f"  [warn] 保存历史记录失败: {e}")

    gate_note = ""
    if abs(gate_multiplier - 1.0) > 0.01:
        gate_note = f" [门禁×{gate_multiplier:.2f} ic={ic_weight:.2f}({ic_action}/{ic_sample}) regime={regime_weight:.2f}({regime_action})]"
    print(f"  ✅ TOP10 已生成: {len(top10)} 只{gate_note}")
    for t in top10:
        print(f"     #{t['rank']} {t['name']}({t['code']}) 评分{t['total_score']} "
              f"基础{t['score_base']}+形态{t.get('score_form',0)}+增强{t['score_enhance']}+资金{t['score_fund']}+"
              f"板块{t['score_sector']}+机构{t['score_inst']}+"
              f"质量{t.get('score_quality',0)}{t.get('quality_grade','')}")
    print(f"  总评分: {len(scored)} 只")
    print(f"\n  输出: {OUTPUT}")
    print(f"\n  结果: ✓ 成功 ({datetime.now().strftime('%H:%M:%S')})")


if __name__ == "__main__":
    main()
