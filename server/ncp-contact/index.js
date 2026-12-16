/**
 * 홈페이지 방명록(문의 폼) → 담당자 이메일 전송
 * 네이버클라우드 Cloud Functions(Node.js) 액션 + Cloud Outbound Mailer
 *
 * 액션의 기본 파라미터(Default Parameter)로 넣을 값:
 *   NCP_ACCESS_KEY   : 서브 계정 Access Key (Cloud Outbound Mailer 권한만)
 *   NCP_SECRET_KEY   : 위 키의 Secret Key
 *   SENDER_ADDRESS   : 보내는 주소. 인증(SPF/DKIM)을 마친 educloud.com 주소 예) no-reply@educloud.com
 *   TO_ADDRESS       : 받는 주소. 기본 world@educloud.com
 *   ALLOWED_ORIGIN   : 홈페이지 주소. 예) https://www.educloud.com  (여러 개면 쉼표로)
 *
 * API Gateway에 이 액션을 POST 메서드로 연결하고, 그 주소를 home.html 폼의 data-endpoint 에 넣습니다.
 * 자세한 순서: docs/contact-form.md
 */
'use strict';
const crypto = require('crypto');
const https = require('https');

const MAIL_HOST = 'mail.apigw.ntruss.com';
const MAIL_PATH = '/api/v1/mails';
const TOPICS = ['AI 음악 제작', '신청곡', '클라우드 컨설팅', '파트너스·제휴', '기타'];

function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
function clip(s, n) { return String(s == null ? '' : s).trim().slice(0, n); }

/** 네이버클라우드 API Gateway 서명(v2): HMAC-SHA256("METHOD URI\nTIMESTAMP\nACCESS_KEY") */
function sign(method, uri, timestamp, accessKey, secretKey) {
  const msg = `${method} ${uri}\n${timestamp}\n${accessKey}`;
  return crypto.createHmac('sha256', secretKey).update(msg).digest('base64');
}

/** 폼 값 검사. 문제가 있으면 오류 문구, 없으면 정리된 값을 돌려줍니다. */
function validate(p) {
  if (clip(p._gotcha, 10)) return { spam: true };
  const d = {
    topic: TOPICS.includes(p.topic) ? p.topic : '',
    name: clip(p.name, 40), company: clip(p.company, 60),
    email: clip(p.email, 100), phone: clip(p.phone, 30),
    message: clip(p.message, 3000), page: clip(p.page, 200),
  };
  if (!d.name || !d.message) return { error: '이름과 내용을 적어 주세요.' };
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) return { error: '이메일 주소를 확인해 주세요.' };
  return { data: d };
}

function mailBody(d) {
  const row = (k, v) => `<tr><th align="left" style="padding:6px 12px;background:#efe9ff">${k}</th><td style="padding:6px 12px">${esc(v || '-')}</td></tr>`;
  return `<div style="font-family:sans-serif;color:#2d1b5e">
<h2 style="margin:0 0 12px">홈페이지 방명록에 새 문의가 왔어요</h2>
<table style="border-collapse:collapse;border:2px solid #2d1b5e">
${row('문의 종류', d.topic)}${row('이름', d.name)}${row('회사·소속', d.company)}${row('이메일', d.email)}${row('연락처', d.phone)}
</table>
<p style="white-space:pre-wrap;border:2px solid #2d1b5e;padding:12px;margin-top:12px">${esc(d.message)}</p>
<p style="color:#6b5d9a;font-size:12px">보낸 페이지: ${esc(d.page)} · 답장은 위 이메일 주소로 보내 주세요.</p>
</div>`;
}

function sendMail(env, d) {
  const timestamp = String(Date.now());
  const payload = JSON.stringify({
    senderAddress: env.SENDER_ADDRESS,
    senderName: '에듀클라우드 홈페이지',
    title: `[홈페이지 문의] ${d.topic ? d.topic + ' · ' : ''}${d.name}`,
    body: mailBody(d),
    recipients: [{ address: env.TO_ADDRESS || 'world@educloud.com', name: '에듀클라우드 담당자', type: 'R' }],
    individual: true,
    advertising: false,
  });
  const headers = {
    'Content-Type': 'application/json',
    'Content-Length': Buffer.byteLength(payload),
    'x-ncp-apigw-timestamp': timestamp,
    'x-ncp-iam-access-key': env.NCP_ACCESS_KEY,
    'x-ncp-apigw-signature-v2': sign('POST', MAIL_PATH, timestamp, env.NCP_ACCESS_KEY, env.NCP_SECRET_KEY),
  };
  return new Promise((resolve, reject) => {
    const req = https.request({ host: MAIL_HOST, path: MAIL_PATH, method: 'POST', headers, timeout: 10000 }, res => {
      let body = '';
      res.on('data', c => { body += c; });
      res.on('end', () => (res.statusCode >= 200 && res.statusCode < 300 ? resolve(body) : reject(new Error(`mailer ${res.statusCode}: ${body.slice(0, 300)}`))));
    });
    req.on('timeout', () => req.destroy(new Error('mailer timeout')));
    req.on('error', reject);
    req.end(payload);
  });
}

/** API Gateway를 거쳐 들어온 요청 본문을 꺼냅니다(JSON 문자열, base64, 또는 이미 펼쳐진 파라미터). */
function readBody(params) {
  let b = params.__ow_body != null ? params.__ow_body : params.body;
  if (b == null) return params;
  if (typeof b === 'object') return b;
  try { return JSON.parse(b); } catch (e) { /* base64일 수 있음 */ }
  try { return JSON.parse(Buffer.from(b, 'base64').toString('utf8')); } catch (e) { return {}; }
}

function corsHeaders(params) {
  const allowed = String(params.ALLOWED_ORIGIN || '').split(',').map(s => s.trim()).filter(Boolean);
  const origin = (params.__ow_headers && params.__ow_headers.origin) || '';
  const allow = allowed.includes(origin) ? origin : (allowed[0] || '*');
  return { 'Access-Control-Allow-Origin': allow, 'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type, Accept', 'Content-Type': 'application/json; charset=utf-8' };
}

async function main(params) {
  const headers = corsHeaders(params);
  const reply = (statusCode, obj) => ({ statusCode, headers, body: JSON.stringify(obj) });
  if ((params.__ow_method || '').toLowerCase() === 'options') return reply(204, {});

  const v = validate(readBody(params));
  if (v.spam) return reply(200, { ok: true });
  if (v.error) return reply(400, { ok: false, error: v.error });
  if (!params.NCP_ACCESS_KEY || !params.NCP_SECRET_KEY || !params.SENDER_ADDRESS) {
    return reply(500, { ok: false, error: '서버 설정이 끝나지 않았어요.' });
  }
  try {
    await sendMail(params, v.data);
    return reply(200, { ok: true });
  } catch (e) {
    console.error(e.message);
    return reply(502, { ok: false, error: '메일 전송에 실패했어요.' });
  }
}

exports.main = main;
// 테스트용
exports._internal = { sign, validate, mailBody, readBody };
