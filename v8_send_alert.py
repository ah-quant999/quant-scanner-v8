#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
v8 告警邮件发送器（QQ邮箱 SMTP）—— 全站邮件告警的 **统一出口 / 统一闸门**
==========================================================================
2026-08-30 23:1x 一劳永逸升级（主人令「邮件怎么还在报警，赶紧查改一劳永逸式修复」）：

背景：全站告警脚本（v8_cloud_watchdog.py / v8_health_check.py / v8_bloat_check.py）
都 `from v8_send_alert import send_alert`，即本文件是**唯一出口**。但原实现是个
「无脑透传」：谁调都发、不知道是谁发的、周末数据陈旧也照发 →
主人收件箱长期被"看不出来源、周末结构性误报"的邮件淹没，且无法从主题判断该修哪里。

本次把「透传管道」升级为「统一闸门」，一次性解决三件事：
  1. **告警溯源**：主题统一加 `[v8·<机器名>]` 前缀，正文末尾加发送方 trace。
     今后再收到邮件，一眼就能看出是哪台机器发的，不用再全仓排查。
     机器名取 V8_ALERT_HOST 环境变量，未设则取本机 hostname
     （可在 .workbuddy/v8_smtp_config.json 里写 "host_label": "小九单位机"）。
  2. **分级告警（level）**：
       infra —— 基础设施真故障（runner 离线 / 站点 5xx / workflow 显式 failure）
                任何时间都发（周末/夜间同样告警，绝不静默）
       stale —— 数据陈旧类（周末/非交易日无新数据源属设计预期）
                默认**仅交易日发**，周末与节假日静默
                （可用 V8_ALERT_STALE_WEEKEND=1 打开）
       info  —— 知会类（已自愈确认等）默认不发（V8_ALERT_INFO=1 打开）
     调用方不传 level 时按 infra 处理（保持历史行为，不漏报真故障）。
  3. **总开关**：V8_ALERT_DISABLE=1 全局停发（仍写 .workbuddy/v8_alert_trace.log 留痕）。

配置仍在 .workbuddy/v8_smtp_config.json（gitignored，不落仓库），可加：
    {"host_label": "小九单位机", "disable": false, "stale_on_weekend": false}

- 命令行：python v8_send_alert.py "主题" "正文" [level]
- 自检：  python v8_send_alert.py --selftest   （不发信，只打印闸门判定与主题预览）
"""
import json
import os
import smtplib
import socket
import sys
from datetime import datetime
from email.header import Header
from email.mime.text import MIMEText
from pathlib import Path

CONFIG_PATHS = [
    Path(".workbuddy/v8_smtp_config.json"),
    Path.home() / ".workbuddy" / "v8_smtp_config.json",
]

TRACE_LOG = Path(".workbuddy/v8_alert_trace.log")

# ── 分级 ─────────────────────────────────────────────────────────────────
LEVEL_INFRA = "infra"   # 基础设施真故障 —— 永远发
LEVEL_STALE = "stale"   # 数据陈旧类   —— 默认仅交易日发
LEVEL_INFO = "info"     # 知会类       —— 默认不发
_VALID_LEVELS = (LEVEL_INFRA, LEVEL_STALE, LEVEL_INFO)

# 2026 年中国法定节假日（MM-DD）——与 v8_health_check.py 口径保持一致
_HOLIDAYS_2026 = {
    "01-01", "01-02", "01-03",            # 元旦
    "02-15", "02-16", "02-17", "02-18", "02-19", "02-20", "02-21",  # 春节
    "04-04", "04-05", "04-06",            # 清明
    "05-01", "05-02", "05-03",            # 劳动节
    "06-19", "06-20", "06-21",            # 端午
    "09-25", "09-26", "09-27",            # 中秋
    "10-01", "10-02", "10-03", "10-04", "10-05", "10-06", "10-07",  # 国庆
}

# ── 2026-10-08 一劳永逸止血（主人令「解决不了的才发」）──────────────────
# 问题根因：统一闸门只有分级（infra/stale/info），但没有
#   ①「知会类自动降级」——"✅已上线/已完成/已恢复/自检/空转" 等成功/知会邮件
#      仍以默认 infra 发出，刷屏；
#   ②「同源去重」——同一告警反复发（如 zsxq_token 丢失 11 次、小九失联 9 次）。
# 修复：在 gate 放行后、实际发信前加两道闸：
#   · 知会词命中 → 默认按 info 处理（不发），除非 V8_ALERT_FORCE=1 强制；
#   · 同指纹（去时间戳）12h 内只发一次。
_NOTICE_KEYWORDS = (
    "已上线", "已完成", "已恢复", "✅", "自检", "空转", "巡检",
    "自愈", "无需人工", "不需人工", "正常产出", "合规", "无异常", "无失败",
    "全绿", "无缺失", "已修复", "已修", "已解决", "闭环", "已上线且",
)
DEDUP_FILE = Path(".workbuddy/v8_alert_dedup.json")
DEDUP_WINDOW_SEC = 12 * 3600

# 2026-12-10 一劳永逸（假绿灯根因）：
#   心跳 scripts/alimi_heartbeat.py 的 _mail_channel_status() 原判据是「配置文件存在 ⇒ ok」，
#   配置在但授权码失效（QQ 535）时心跳照样报绿。本文件改为「最近一次真实发信成功」的证据源：
#   send_alert 成功即写 state=ok + last_success_at，失败即写 state=down + reason/last_error。
CHANNEL_FLAG = Path(".workbuddy/v8_mail_channel_status.json")


def _env_flag(name, default=False):
    """读布尔型环境变量（空串→default）。模块级，gate/send_alert 共用。"""
    v = os.environ.get(name, "")
    if v == "":
        return default
    return v.strip().lower() in ("1", "true", "yes", "on")


def _is_notice(subject, body):
    s = f"{subject or ''}\n{body or ''}"
    return any(k in s for k in _NOTICE_KEYWORDS)


def _dedup_key(subject, level):
    import hashlib
    import re
    norm = re.sub(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", "", subject or "")
    norm = re.sub(r"\d{2}-\d{2} \d{2}:\d{2}", "", norm)
    norm = re.sub(r"\(?\d{1,4} ?分钟\)?", "N分钟", norm)
    norm = re.sub(r"\d+ ?项", "N项", norm)
    fp = hashlib.md5(f"{norm}|{level or ''}".encode("utf-8")).hexdigest()
    return fp


def _dedup_allowed(fp):
    try:
        if DEDUP_FILE.exists():
            d = json.loads(DEDUP_FILE.read_text(encoding="utf-8"))
            last = d.get(fp)
            if last and (datetime.now().timestamp() - float(last) < DEDUP_WINDOW_SEC):
                return False, float(last)
    except Exception:
        pass
    return True, 0.0


def _dedup_mark(fp):
    try:
        d = {}
        if DEDUP_FILE.exists():
            try:
                d = json.loads(DEDUP_FILE.read_text(encoding="utf-8"))
            except Exception:
                d = {}
        d[fp] = datetime.now().timestamp()
        DEDUP_FILE.parent.mkdir(parents=True, exist_ok=True)
        DEDUP_FILE.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def _mark_channel(ok, subject="", err=""):
    """落盘「邮件通道真实状态」（心跳 _mail_channel_status 只认这个文件）。

    ok=True  ⇒ state=ok  + last_success_at（login+sendmail 都通过才算，这是唯一证据）
    ok=False ⇒ state=down + reason/last_error + first_down_at/down_streak（连续故障计数）
    任一步失败静默（告警链路本身不能因为写旗标失败而中断）。
    """
    try:
        prev = {}
        if CHANNEL_FLAG.exists():
            try:
                prev = json.loads(CHANNEL_FLAG.read_text(encoding="utf-8")) or {}
            except Exception:
                prev = {}
        now = datetime.now().isoformat(timespec="seconds")
        if ok:
            d = {
                "state": "ok",
                "reason": "send_success",
                "last_success_at": now,
                "last_subject": (subject or "")[:160],
                "host": socket.gethostname(),
                "detail": "最近一次真实发信成功（SMTP login + sendmail 均通过）",
            }
        else:
            prev_down = str(prev.get("state") or "").lower() == "down"
            d = {
                "state": "down",
                "reason": "smtp_send_failed",
                "last_error": str(err)[:200],
                "last_attempt_at": now,
                "last_subject": (subject or "")[:160],
                "first_down_at": prev.get("first_down_at") if prev_down else now,
                "down_streak": (int(prev.get("down_streak") or 0) + 1) if prev_down else 1,
                "host": socket.gethostname(),
            }
        CHANNEL_FLAG.parent.mkdir(parents=True, exist_ok=True)
        CHANNEL_FLAG.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n",
                                encoding="utf-8")
    except Exception:
        pass


def load_config():
    for p in CONFIG_PATHS:
        if p.exists():
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:
                print(f"[{datetime.now()}] [WARN] SMTP 配置解析失败 {p}: {e}")
                return None
    return None


def host_label(cfg=None):
    """告警溯源用的机器标识（环境变量 > 配置文件 > hostname）。

    🛡 2026-09-10 修复：原来 cfg=None 时只做 `cfg or {}`、
    不会去读配置文件，导致 `_trace()` 里的 host= 恒退化成裸主机名
    （实测 host=Cat），与主题行的「[v8·阿狸咪]」不一致，双机告警溯源时无法分辨。
    现改为 cfg=None 时主动 load_config()。
    """
    lab = os.environ.get("V8_ALERT_HOST", "").strip()
    if lab:
        return lab
    if cfg is None:
        cfg = load_config() or {}
    lab = str(cfg.get("host_label", "") or "").strip()
    if lab:
        return lab
    try:
        return socket.gethostname()
    except Exception:
        return "unknown-host"


def _trace(subject, body, level, decision, reason=""):
    """无论发不发都留痕，便于事后审计（本机运行态，不进仓库）。"""
    try:
        TRACE_LOG.parent.mkdir(parents=True, exist_ok=True)
        with TRACE_LOG.open("a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')}\t"
                    f"host={host_label()}\tlevel={level}\tdecision={decision}\t"
                    f"reason={reason}\tsubject={subject}\n")
    except Exception:
        pass
    print(f"[{datetime.now()}] [GATE] {decision}（level={level}"
          f"{'，' + reason if reason else ''}）: {subject}")


def gate(level, cfg=None):
    """统一闸门：返回 (是否放行, 原因)。

    infra 永远放行 —— 主人明确要求「开盘前必须知道所有错误」，真故障绝不静默。
    stale 周末/节假日静默 —— 非交易日没有新数据源，"陈旧"是设计预期而非故障。
    info  默认不放行 —— 避免"已自愈"类知会邮件刷屏。
    """
    cfg = cfg or {}
    level = (level or LEVEL_INFRA).lower()
    if level not in _VALID_LEVELS:
        level = LEVEL_INFRA

    if _env_flag("V8_ALERT_DISABLE", bool(cfg.get("disable", False))):
        return False, "全局停发 V8_ALERT_DISABLE"
    if level == LEVEL_INFO and not _env_flag("V8_ALERT_INFO", False):
        return False, "info 级默认不发"
    if level == LEVEL_STALE:
        now = datetime.now()
        weekend = now.weekday() >= 5
        holiday = now.strftime("%m-%d") in _HOLIDAYS_2026
        if (weekend or holiday) and not _env_flag(
                "V8_ALERT_STALE_WEEKEND", bool(cfg.get("stale_on_weekend", False))):
            return False, f"非交易日({now.strftime('%m-%d')})数据陈旧属预期，静默"
    return True, ""


def send_alert(subject, body, config=None, level=None):
    """发送告警邮件（经统一闸门）。level 见模块 docstring 的分级说明。"""
    cfg = config or load_config()
    level = (level or LEVEL_INFRA).lower()
    if level not in _VALID_LEVELS:
        level = LEVEL_INFRA

    ok, reason = gate(level, cfg)
    if not ok:
        _trace(subject, body, level, "SKIP", reason)
        return False

    if not cfg:
        print(f"[{datetime.now()}] [WARN] 找不到 SMTP 配置，跳过邮件告警")
        _trace(subject, body, level, "SKIP", "无 SMTP 配置")
        return False

    # ── 2026-10-08 止血闸①：知会类降级（默认不发）──
    if _is_notice(subject, body) and not _env_flag("V8_ALERT_FORCE", False):
        _trace(subject, body, level, "SKIP", "知会类(已上线/已恢复/自检/全绿等)默认不发")
        return False

    # ── 2026-10-08 止血闸②：同源去重（同指纹 12h 内只发一次）──
    fp = _dedup_key(subject, level)
    ok_d, last_d = _dedup_allowed(fp)
    if not ok_d:
        ago = int((datetime.now().timestamp() - last_d) // 60)
        _trace(subject, body, level, "SKIP", f"同源去重(12h内已发, 上次{ago}分钟前)")
        return False

    sender = cfg.get("sender", "")
    receiver = cfg.get("receiver", sender)
    host = cfg.get("smtp_host", "smtp.qq.com")
    port = int(cfg.get("smtp_port", 465))
    ssl = cfg.get("smtp_ssl", True)
    auth_code = cfg.get("auth_code", "")

    # ── 溯源：主题加机器前缀，正文加 trace 尾巴 ──────────────────────────
    tag = f"[v8·{host_label(cfg)}]"
    subject_tagged = subject if subject.startswith(tag) else f"{tag} {subject}"
    body_tagged = (
        f"{body}\n\n"
        f"————————————\n"
        f"发送主机: {host_label(cfg)}\n"
        f"告警级别: {level}（infra=基础设施故障 / stale=数据陈旧 / info=知会）\n"
        f"发送时间: {datetime.now().isoformat(timespec='seconds')}\n"
        f"闸门说明: 非交易日仅发 infra 级（数据陈旧属预期不骚扰）；\n"
        f"          如需临时停发，设环境变量 V8_ALERT_DISABLE=1。\n"
    )

    msg = MIMEText(body_tagged, "plain", "utf-8")
    msg["Subject"] = Header(subject_tagged, "utf-8")
    msg["From"] = sender
    msg["To"] = receiver

    try:
        if ssl:
            server = smtplib.SMTP_SSL(host, port, timeout=15)
        else:
            server = smtplib.SMTP(host, port, timeout=15)
            server.starttls()
        server.login(sender, auth_code)
        server.sendmail(sender, [receiver], msg.as_string())
        server.quit()
        print(f"[{datetime.now()}] [INFO] 告警邮件已发送: {subject_tagged}")
        _trace(subject_tagged, body, level, "SENT")
        # 🔴 2026-11-05 主人令·一劳永逸修复（图1 重复邮件根因）：
        #   `_dedup_mark()` 自 2026-10-08 定义后**从未被调用** ⇒ `.workbuddy/v8_alert_dedup.json`
        #   永不落盘 ⇒ `_dedup_allowed()` 恒返回 True ⇒ 同源去重形同虚设，同一未达标事件每轮都发新邮件。
        #   此处补调用：发信成功后立即落盘去重指纹，确保 12h 内同源告警只发一次。
        try:
            _dedup_mark(fp)
        except Exception:
            pass
        # 2026-12-10：真实发信成功 = 通道健康的唯一证据（心跳据此报 mail_channel）
        _mark_channel(True, subject_tagged)
        return True
    except Exception as e:
        print(f"[{datetime.now()}] [ERROR] 邮件发送失败: {e}")
        _trace(subject_tagged, body, level, "SEND_FAIL", str(e)[:80])
        _mark_channel(False, subject_tagged, e)
        return False


def selftest():
    """不发信，只验证闸门判定与主题渲染（供人工核对分级是否符合预期）。"""
    cfg = load_config()
    print(f"SMTP 配置: {'已加载' if cfg else '未找到（将跳过发送）'}")
    print(f"机器标识 : {host_label(cfg)}")
    print("闸门判定:")
    for lv in _VALID_LEVELS:
        ok, why = gate(lv, cfg)
        print(f"  level={lv:6s} -> {'放行' if ok else '静默'}  {why}")
    tag = f"[v8·{host_label(cfg)}]"
    print(f"  主题预览: {tag} 【v8看门狗告警】3项异常 @ 2026-08-30 23:15:00")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    # ── 2026-10-21 一劳永逸修（实证 bug）──────────────────────────────────
    # 有调用方按 SMTP 风格传参 `v8_send_alert.py --to 2814546@qq.com ...`，
    # 旧 CLI 把 argv[1] 当主题 → 发出主题为「--to」、正文为邮箱地址的垃圾告警。
    # 修复：CLI 兼容两种形式，杜绝再犯：
    #   A) 位置参数（历史形式）：v8_send_alert.py "主题" "正文" [level]
    #   B) flag 形式：v8_send_alert.py --subject "主题" --body "正文" [--level lv] [--to 邮箱]
    # flag 的 --to 仅当与配置 receiver 一致时放行（防误发他人），否则拒发留痕。
    argv = sys.argv[1:]
    if argv and argv[0] == "--selftest":
        selftest()
        sys.exit(0)
    if any(str(a).startswith("-") for a in argv):
        import argparse
        ap = argparse.ArgumentParser(
            prog="v8_send_alert.py",
            description="v8 统一告警邮件出口（位置参数或 flag 两种形式均可）")
        ap.add_argument("--subject", default="")
        ap.add_argument("--body", default="")
        ap.add_argument("--level", default=None)
        ap.add_argument("--to", default=None,
                        help="可选收件覆盖；仅当与配置 receiver 一致时放行")
        ap.add_argument("positional", nargs="*",
                        help='旧形式位置参数："主题" "正文" [level]')
        args = ap.parse_args(argv)
        if args.positional:
            subject = args.positional[0]
            body = args.positional[1] if len(args.positional) >= 2 else args.body
            level = args.positional[2] if len(args.positional) >= 3 else args.level
        else:
            subject, body, level = args.subject, args.body, args.level
        cfg_probe = load_config() or {}
        receiver = str(cfg_probe.get("receiver", "")
                       or cfg_probe.get("sender", "")).strip()
        if args.to and receiver and args.to.strip() != receiver:
            _trace(subject, body, level or LEVEL_INFRA, "SKIP",
                   f"--to={args.to} 与配置 receiver 不一致，拒发（防误发）")
            print(f"[{datetime.now()}] [GATE] SKIP: --to 与配置 receiver 不一致，拒发")
            sys.exit(2)
        send_alert(subject, body, level=level)
        sys.exit(0)
    # 纯位置参数（历史形式）：保持原行为
    if len(argv) >= 2:
        send_alert(argv[0], argv[1], level=(argv[2] if len(argv) >= 3 else None))
    else:
        send_alert("九宝量化 v8 自检邮件", "v8 邮件告警通道测试成功。", level=LEVEL_INFRA)
