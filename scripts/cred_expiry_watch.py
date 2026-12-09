#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cred_expiry_watch.py — 凭证到期巡检（2026-12-02 改造：15 天喊换 + 每日真探活）

【为什么改（2026-12-02 主人令「肯定要修，15 天就喊我换」）】
旧版两个结构性问题，导致它对 12-02 这次 zsxq token 失效**完全无感**（今早 08:50 仍打 ALL_OK）：
  ① 周期高估：写死 cycle=30。但实测寿命 ≈23 天（换新史 09-14 → 10-14 → 11-09 → 12-02 失效），
     按 30 天倒计时永远显示「还剩 7 天以上」→ 预警永远迟到，等喊的时候 token 已经死了。
  ② 日期失真：真源 data/zsxq_token.json 被 .gitignore 挡在云端之外，runner 读不到 ⇒
     级联落到 DEFAULTS 死值（2026-11-14），日志实测打出 `[zsxq] updated=2026-11-14`，
     与真实换新日 11-09 不符 —— 云端巡检算的是个「假生日」。

【现方案（三道闸）】
  1. 真台账：data/CRED_ROTATION.json（只含日期+周期，**非敏感**，随仓提交）→ 云端也能读到真日期；
     级联优先级 = token json（本机）> CRED_ROTATION.json > 上次 CRED_LEDGER 快照 > DEFAULTS。
  2. 按「用满 N 天」喊：ROTATE_AFTER=15，用满 15 天即预警（cycle=23 天寿命，留 8 天缓冲）。
  3. 每日真探活：拿 ZSXQ_TOKEN（云端 Secret）或本地 token 直打观澜台 API，
     401 立刻判红并邮件 —— 不再靠日期猜死活（服务端也可能提前吊销）。

【兼容】data/CRED_LEDGER.js 结构保持 {key: {updated, cycle}} 不变，前端台账无需改动。

【用法】
  python scripts/cred_expiry_watch.py            # 本地/云端均可
  python scripts/cred_expiry_watch.py --no-probe # 跳过联网探活（离线排障用）
  退出：0 = 全部有效（静默）；10 = 有预警（触发邮件）
"""
import os
import sys
import json
import datetime
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ── 口径常量（2026-12-02 实测校准）──────────────────────────────
ROTATE_AFTER = 15      # 用满 15 天即喊「该换了」（主人令）
ZSXQ_LIFE = 23         # 实测寿命 ≈23 天（09-14→10-14→11-09→12-02）
WARN_LEFT = 3          # 剩余 ≤3 天：加急
PROBE_GROUP = "28882555515111"   # 观澜台·外资研投

# key -> (真源文件路径, 周期)
TOKEN_FILES = {
    "zsxq": ("data/zsxq_token.json", ZSXQ_LIFE),
}
# qqmail 无 token json（配置在 .workbuddy/v8_smtp_config.json，且无 updated 字段），用兜底值
QQMAIL_DEFAULT = ("2026-09-11", 90)

# 最后兜底（真源与台账全线缺失时）
DEFAULTS = {
    "zsxq": ("2026-12-02", ZSXQ_LIFE),
}

# 🗑 2026-12-02 已摘除 maharo 条目（此处为首版措辞的更正，别再按「整链下线」理解）：
#    ① 旧源确已停用 —— data.maharo.cn（mahoro 拼写）2026-08-28 停跟；raw_data/mahoro.json 内容停在
#       2026-08-26（当日已删）；data/maharo_macro.js 2026-10-03 已删；MAHORO_COOKIE 全仓零消费方。
#    ② 新链照常在用 —— data/maharo_insights.js（家机自动化每日直推 main）与 data/maharo_wm.js
#       （update_v8.py 从 insights 同源同步）供「机构研究·AI解析建议」卡，**不使用任何凭证**，
#       因此本来就不该出现在凭证轮换表里。
#    ③ 旧条目的 token 文件 data/maharo_token.json 从未存在（文件名还拼错成 maharo）⇒ 永远读 DEFAULTS，
#       既不会预警、也发现不了真问题（幽灵条目）。


def _pd(s):
    try:
        return datetime.datetime.strptime(str(s), "%Y-%m-%d").date()
    except Exception:
        return None


def _read_json_obj(fp):
    try:
        d = json.load(open(fp, encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _rotation_ledger():
    """data/CRED_ROTATION.json —— 轮换台账（非敏感，随仓提交，云端可读）。"""
    return _read_json_obj(os.path.join(ROOT, "data", "CRED_ROTATION.json"))


def _prev_ledger():
    """上次巡检产出的 data/CRED_LEDGER.js 快照（三级级联的第三级）。"""
    fp = os.path.join(ROOT, "data", "CRED_LEDGER.js")
    try:
        txt = open(fp, encoding="utf-8").read()
        i, j = txt.find("{"), txt.rfind("}")
        if i < 0 or j <= i:
            return {}
        d = json.loads(txt[i:j + 1])
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _probe_zsxq():
    """真探活：401 = token 已死。返回 (state, detail)，state ∈ ok / dead / skip。"""
    tok = (os.environ.get("ZSXQ_TOKEN") or "").strip()
    src = "env"
    if not tok:
        d = _read_json_obj(os.path.join(ROOT, "data", "zsxq_token.json"))
        tok = (d.get("token") or "").strip()
        src = "token_json"
    if not tok:
        return "skip", "无凭据可探活（env 与 token json 皆空）"
    url = "https://api.zsxq.com/v2/groups/%s/topics?count=1" % PROBE_GROUP
    req = urllib.request.Request(url, headers={
        "cookie": "zsxq_access_token=" + tok,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode("utf-8", "ignore")
        try:
            d = json.loads(body)
        except Exception:
            return "ok", "探活 HTTP 200（%s，响应非 JSON，按可用处理）" % src
        if d.get("succeeded"):
            return "ok", "探活通过（%s，API succeeded=true）" % src
        code = d.get("code")
        info = (d.get("info") or "") + " " + (d.get("error") or "")
        # ⚠️ 2026-12-02 云端实测：从 GitHub runner（境外 IP）打观澜台会返回
        #    code=1059「不支持非官方工具访问」—— 这是风控拦截，**不代表 token 失效**
        #    （本机同一 token 打同一接口 succeeded=true）。此类一律判 skip，绝不发假告警。
        if code == 1059 or "非官方" in info or "不支持" in info:
            return "skip", "风控拦截 code=%s（非 token 失效，不判死活）" % code
        if code in (401, 403) or "Unauthorized" in info:
            return "dead", "鉴权失败 code=%s（%s）%s" % (code, src, info.strip()[:80])
        return "skip", "业务码 code=%s（非鉴权问题，不判死活）%s" % (code, info.strip()[:60])
    except urllib.error.HTTPError as e:
        code = e.code
        head = e.read()[:120].decode("utf-8", "ignore")
        if code in (401, 403):
            return "dead", "HTTP %d 凭据已失效（%s）%s" % (code, src, head)
        return "skip", "HTTP %d（非鉴权问题，不判死活）%s" % (code, head)
    except Exception as e:
        return "skip", "探活异常（%s: %s），不判死活" % (type(e).__name__, e)


def main():
    today = datetime.date.today()
    do_probe = "--no-probe" not in sys.argv
    rot = _rotation_ledger()
    prev = _prev_ledger()
    ledger = {}
    alerts = []

    for key, (rel, cyc) in TOKEN_FILES.items():
        updated, cycle = None, cyc
        # 级联 1：token json（本机真源）
        d = _read_json_obj(os.path.join(ROOT, rel))
        if d.get("updated"):
            updated = d["updated"]
        if d.get("cycle"):
            cycle = d["cycle"]
        # 级联 2：轮换台账（云端也读得到）
        if not updated and isinstance(rot.get(key), dict) and rot[key].get("updated"):
            updated = rot[key]["updated"]
            if rot[key].get("cycle"):
                cycle = rot[key]["cycle"]
        # 级联 3：上次巡检快照
        if not updated and isinstance(prev.get(key), dict) and prev[key].get("updated"):
            updated = prev[key]["updated"]
            if prev[key].get("cycle"):
                cycle = prev[key]["cycle"]
        # 级联 4：兜底
        if not updated:
            updated, cycle = DEFAULTS.get(key, (None, cyc))

        ud = _pd(updated)
        age = None if ud is None else (today - ud).days
        left = None if ud is None else cycle - age
        ledger[key] = {"updated": updated, "cycle": cycle}

        marks = []
        if age is not None and age >= ROTATE_AFTER:
            marks.append("⚠️ 该换了（已用 %d 天）" % age)
            alerts.append((key, "已用 %d 天 ≥ %d 天阈值" % (age, ROTATE_AFTER)))
        if left is not None and left <= 0:
            marks.append("🔴 已超期 %d 天" % (-left))
            alerts.append((key, "已超期 %d 天" % (-left)))
        elif left is not None and left <= WARN_LEFT:
            marks.append("⚠️ 剩 %d 天" % left)
            alerts.append((key, "剩 %d 天" % left))
        print("[%s] updated=%s cycle=%s age=%s left=%s %s"
              % (key, updated, cycle, age, left, "，".join(marks) if marks else "✅"))

    # ── 每日真探活（401 立即红，不看日期）──
    if do_probe:
        state, detail = _probe_zsxq()
        icon = {"ok": "✅", "dead": "🔴", "skip": "⏭️"}[state]
        print("[zsxq-probe] %s %s" % (icon, detail))
        if state == "dead":
            alerts.append(("zsxq-probe", detail))
    else:
        print("[zsxq-probe] ⏭️ 本轮跳过（--no-probe）")

    # 🔴 2026-12-09 主人令「一劳永逸修复」（截图：CRED_LEDGER 黄灯 · qqmail 剩1天）：
    #   qqmail 是 **QQ 邮箱 SMTP 授权码**，不随时间失效（只有改密/取消授权才失效），
    #   旧实现却把写死的 QQMAIL_DEFAULT=("2026-09-11", 90) 当生日做倒计时 ⇒
    #   2026-12-10 必然归零转负、此后**永久 fail**（每天一封假告警邮件）。
    #   这与 12-02 那次 zsxq 假生日（DEFAULTS 死值）是同族错误：拿常数冒充真源。
    #   现口径：① 若本机/云端有 .workbuddy/v8_smtp_config.json，用它的 mtime 当"最近一次配置变更"，
    #           只做**软提醒**（>180 天提示轮换），不参与到期 fail；
    #          ② 没有配置文件 → 只登记"未纳入到期判定"，绝不编造日期。
    #   真失效由发信当场暴露（v8_send_alert / watchdog 发送失败），比日期倒计时准。
    _smtp_cfg = None
    for _p in (os.path.join(ROOT, ".workbuddy", "v8_smtp_config.json"),
               os.path.join(os.path.expanduser("~"), ".workbuddy", "v8_smtp_config.json")):
        if os.path.exists(_p):
            _smtp_cfg = _p
            break
    if _smtp_cfg:
        _cfg_date = datetime.date.fromtimestamp(os.path.getmtime(_smtp_cfg))
        _cfg_days = (today - _cfg_date).days
        ledger["qqmail"] = {"updated": _cfg_date.isoformat(), "cycle": 180,
                            "note": "SMTP 授权码无固定有效期；此日期=配置文件最近变更日，仅作轮换软提醒"}
        print("[qqmail] 最近配置变更=%s（%d 天前）· 授权码无固定有效期，不参与到期判定"
              % (_cfg_date.isoformat(), _cfg_days))
        if _cfg_days > 180:
            print("[qqmail] ⚠️ 配置已 %d 天未变，建议顺手轮换一次授权码（不影响当前发信）" % _cfg_days)
    else:
        ledger["qqmail"] = {"cycle": 90,
                            "note": "SMTP 授权码无固定有效期；本机无 v8_smtp_config.json，不登记轮换日"}
        print("[qqmail] 本机无 SMTP 配置 → 不登记轮换日（授权码不随时间失效，失效时发信会当场报错）")

    # 写部署镜像（前端台账直接读；结构保持 {updated, cycle} 不变）
    out = os.path.join(ROOT, "data", "CRED_LEDGER.js")
    body = ("// AUTO-GENERATED by scripts/cred_expiry_watch.py — 勿手动改；"
            "换新后改 data/CRED_ROTATION.json 的 updated\n"
            "window.CRED_LEDGER = " + json.dumps(ledger, ensure_ascii=False, indent=2) + ";\n")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)
        print("✅ wrote %s" % out)
    except Exception as e:
        print("⚠️ 写台账失败（不致命）: %s" % e)

    if alerts:
        print("ALERT: " + "; ".join("%s %s" % (k, d) for k, d in alerts))
        return 10
    print("ALL_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
