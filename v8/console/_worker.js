/**
 * 九宝私有控制台 · 边缘口令闸门（Cloudflare Pages Functions · 高级模式）
 * 由 build.py 自动生成，请勿手改；加/删人请改 build.py 里的 GATE_USERS。
 *
 * 为什么不用 Cloudflare Access：Zero Trust 免费版激活需先绑信用卡，
 * 且未激活时 API 直接拒绝（access.api.error.not_enabled）。
 * 本闸门在 Cloudflare 边缘校验，未通过时静态文件不下发。
 *
 * ✅ 口令只以 SHA-256 摘要存在（文件无明文）；✅ 通过后种 30 天 HttpOnly Cookie
 * ✅ 多账号：每人独立摘要 + 独立会话，删人只失效他自己（2026-12-04 主人令「A」）
 */

const REALM = 'Jiubao Console';
const ACCOUNTS = [{"u":"__CONSOLE_USER__","h":"__SHA256_OF_USER_COLON_PASS__","s":"__SESSION_SECRET_32HEX__"}]; // 🔴 占位符：真值由小九机 build.py(GATE_USERS) 生成，严禁把真值入公开仓（见 RULES.md）
const COOKIE = 'jb_s';
const MAXAGE = 2592000;
const SESSIONS = ACCOUNTS.map(function(a){ return a.s; });

async function sha256hex(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}

function getCookie(req, name) {
  const c = req.headers.get('Cookie') || '';
  const m = c.match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
  return m ? m[1] : '';
}

function deny(msg) {
  return new Response(msg + '\n', {
    status: 401,
    headers: {
      'WWW-Authenticate': 'Basic realm="' + REALM + '", charset="UTF-8"',
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'no-store',
      'X-Robots-Tag': 'noindex, nofollow, noarchive',
      'Alt-Svc': 'clear',
    },
  });
}

function decorate(res, extra) {
  const h = new Headers(res.headers);
  // Cloudflare 对 *.pages.dev 强加 alt-svc: h3=":443"（全局行为，_headers 里的 clear 会被盖掉）。
  // 本机 CertHelper/SSLProxy 做 SSL 中间人，不认 QUIC ⇒ Chrome 报 ERR_CONNECTION_RESET / ERR_QUIC_PROTOCOL_ERROR。
  // 在 worker 出口把 h3 宣告改成 clear，浏览器据此清除 h3 缓存并回落 TCP。
  h.set('Alt-Svc', 'clear');
  h.set('X-Robots-Tag', 'noindex, nofollow, noarchive');
  h.set('Referrer-Policy', 'no-referrer');
  for (const k in extra) h.set(k, extra[k]);
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const isHtml = url.pathname === '/' || url.pathname.endsWith('.html');

    // ① 已持 30 天会话（任一账号的会话都算通过）
    const _ck = getCookie(request, COOKIE);
    if (_ck && SESSIONS.indexOf(_ck) >= 0) {
      return decorate(await env.ASSETS.fetch(request), {
        'Cache-Control': isHtml ? 'no-store' : 'private, max-age=600',
      });
    }

    // ② 首次带 Basic 口令：直接回内容并种 Cookie（不走 302，避免重定向环）
    const auth = request.headers.get('Authorization') || '';
    if (auth.startsWith('Basic ')) {
      let dec = '';
      try {
        dec = atob(auth.slice(6));
      } catch (e) {
        return deny('Bad credentials');
      }
      const _i = dec.indexOf(':');
      const _u = _i >= 0 ? dec.slice(0, _i) : '';
      const _h = await sha256hex(dec);
      let hit = null;
      for (const a of ACCOUNTS) {
        if (a.u === _u && a.h === _h) { hit = a; break; }
      }
      if (hit) {
        return decorate(await env.ASSETS.fetch(request), {
          'Cache-Control': isHtml ? 'no-store' : 'private, max-age=600',
          'Set-Cookie': COOKIE + '=' + hit.s + '; Path=/; Max-Age=' + MAXAGE + '; HttpOnly; Secure; SameSite=Lax',
        });
      }
      return deny('Wrong user or password');
    }

    // ③ 其余一律挡在门外
    return deny('Authentication required');
  },
};
