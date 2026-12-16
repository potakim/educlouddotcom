/* EDUCLOUD 도트 미니홈 동작
 * - BGM: 실제 AI 음악 샘플이 오기 전까지 Web Audio로 만든 임시 칩튠을 재생합니다.
 *   샘플이 오면 각 [data-track]의 data-src에 음원 경로를 넣으면 그 파일을 재생합니다.
 * - 미니홈 탭(#home, #music ...), 사진첩 크게 보기, 방명록 문의 폼 전송
 */
(function () {
  'use strict';
  document.documentElement.classList.add('js');

  /* ---------- 토스트 ---------- */
  var toastEl;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      toastEl.setAttribute('role', 'status');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove('show'); }, 2800);
  }

  /* ---------- 임시 칩튠 BGM (120 BPM) ---------- */
  var Chip = (function () {
    var ctx, master, timer, step = 0, nextTime = 0, playing = false;
    var BPM = 120, STEP = 60 / BPM / 4; // 16분음표
    // 음 이름 → 주파수
    function f(n) {
      if (!n) return 0;
      var m = /^([A-G])(#?)(\d)$/.exec(n);
      var idx = { C: -9, D: -7, E: -5, F: -4, G: -2, A: 0, B: 2 }[m[1]] + (m[2] ? 1 : 0);
      return 440 * Math.pow(2, (idx + (parseInt(m[3], 10) - 4) * 12) / 12);
    }
    // 4마디 루프 (16분음표 64칸) · 직접 만든 멜로디
    var lead = ('E5 . G5 . A5 . . B5 A5 . G5 . E5 . D5 . ' +
                'E5 . . . G5 . E5 . D5 . C5 . D5 . . . ' +
                'C5 . E5 . G5 . . A5 G5 . E5 . C5 . D5 . ' +
                'E5 . D5 . C5 . . . A4 . C5 . D5 . . .').split(' ');
    var bass = ['C3', 'C3', 'A2', 'A2', 'F2', 'F2', 'G2', 'G2'];
    function tone(type, freq, t, dur, vol) {
      var o = ctx.createOscillator(), g = ctx.createGain();
      o.type = type; o.frequency.value = freq;
      g.gain.setValueAtTime(vol, t);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g); g.connect(master);
      o.start(t); o.stop(t + dur + 0.02);
    }
    var noiseBuf;
    function hat(t, vol) {
      if (!noiseBuf) {
        noiseBuf = ctx.createBuffer(1, ctx.sampleRate * 0.05, ctx.sampleRate);
        var d = noiseBuf.getChannelData(0);
        for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      }
      var s = ctx.createBufferSource(), g = ctx.createGain(), hp = ctx.createBiquadFilter();
      hp.type = 'highpass'; hp.frequency.value = 6000;
      s.buffer = noiseBuf; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.04);
      s.connect(hp); hp.connect(g); g.connect(master); s.start(t);
    }
    function schedule() {
      while (nextTime < ctx.currentTime + 0.12) {
        var i = step % 64, n = lead[i];
        if (n && n !== '.') tone('square', f(n), nextTime, STEP * 1.8, 0.05);
        if (i % 8 === 0) tone('triangle', f(bass[(i / 8) | 0]), nextTime, STEP * 7, 0.16);
        if (i % 8 === 4) tone('triangle', f(bass[(i / 8) | 0]) * 2, nextTime, STEP * 3, 0.1);
        if (i % 2 === 0) hat(nextTime, i % 4 === 2 ? 0.05 : 0.025);
        nextTime += STEP; step++;
      }
    }
    return {
      start: function () {
        var AC = window.AudioContext || window.webkitAudioContext;
        if (!AC) { toast('이 브라우저는 소리 재생을 지원하지 않아요.'); return false; }
        if (!ctx) { ctx = new AC(); master = ctx.createGain(); master.gain.value = 0.7; master.connect(ctx.destination); }
        ctx.resume();
        nextTime = ctx.currentTime + 0.05; step = 0; playing = true;
        timer = setInterval(schedule, 25);
        return true;
      },
      stop: function () { playing = false; clearInterval(timer); },
      get playing() { return playing; }
    };
  })();

  /* ---------- 플레이어: 칩튠 또는 실제 음원 ---------- */
  var audio = null, current = null;
  function setUI(on, trackEl) {
    document.querySelectorAll('[data-bgm-toggle]').forEach(function (b) { b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    document.body.classList.toggle('playing', on);
    document.querySelectorAll('[data-track]').forEach(function (li) {
      var active = on && li === trackEl;
      li.classList.toggle('on', active);
      var b = li.querySelector('.play'); if (b) b.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
  }
  function stopAll() {
    Chip.stop();
    if (audio) { audio.pause(); }
    current = null; setUI(false);
  }
  function playTrack(trackEl) {
    var src = trackEl && trackEl.getAttribute('data-src');
    stopAll();
    if (src) {
      audio = audio || new Audio();
      audio.src = src; audio.play();
      audio.onended = stopAll;
    } else {
      if (!Chip.start()) return;
      if (trackEl) toast('샘플 곡을 준비하고 있어요. 지금은 임시 BGM이 나와요.');
    }
    current = trackEl || 'bgm';
    setUI(true, trackEl);
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-bgm-toggle]');
    if (t) { if (current) stopAll(); else playTrack(null); return; }
    var p = e.target.closest('[data-track] .play');
    if (p) {
      var li = p.closest('[data-track]');
      if (current === li) stopAll(); else playTrack(li);
    }
  });

  /* ---------- 대문: Enter 키로 입장 ---------- */
  var gate = document.querySelector('[data-gate]');
  if (gate) {
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && !e.target.closest('a,button,input,textarea')) {
        location.href = gate.getAttribute('data-gate');
      }
    });
    // 월드 양옆 하늘을 월드 그림과 같은 축척으로 이어 붙임
    var main = document.querySelector('.gate-main'), world = document.querySelector('.world');
    if (main && world) {
      var fit = function () {
        var a = world.getBoundingClientRect(), b = main.getBoundingClientRect();
        var h = a.height, w = h * 36 / 102;
        main.style.setProperty('--sky-size', w + 'px ' + h + 'px');
        main.style.setProperty('--sky-pos', ((a.left - b.left) % w) + 'px ' + (a.top - b.top) + 'px');
        main.classList.add('fit');
      };
      fit();
      window.addEventListener('resize', fit);
    }
    // 이름표에 마우스를 올리면 해당 섬이 들썩
    document.querySelectorAll('.hit').forEach(function (h) {
      var spot = document.getElementById(h.getAttribute('data-spot'));
      if (!spot) return;
      h.addEventListener('mouseenter', function () { spot.classList.add('lit'); });
      h.addEventListener('mouseleave', function () { spot.classList.remove('lit'); });
    });
  }

  /* ---------- 미니홈 탭 ---------- */
  var panels = document.querySelectorAll('[data-panel]');
  if (panels.length) {
    var ids = Array.prototype.map.call(panels, function (p) { return p.getAttribute('data-panel'); });
    var show = function (id, scroll) {
      if (id === 'guestbook') id = 'contact'; // 예전 주소
      if (ids.indexOf(id) < 0) id = ids[0];
      panels.forEach(function (p) { p.classList.toggle('on', p.getAttribute('data-panel') === id); });
      document.querySelectorAll('.tabs a').forEach(function (a) {
        if (a.getAttribute('href') === '#' + id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
      });
      var title = document.querySelector('[data-panel="' + id + '"] [data-title]');
      document.title = (title ? title.getAttribute('data-title') + ' · ' : '') + 'EDUCLOUD 미니홈';
      // 탭이 화면 밖에 있으면(모바일에서 프로필 아래) 탭 위치로 올려 줌
      var tabs = document.querySelector('.tabs');
      if (scroll && tabs) {
        var top = tabs.getBoundingClientRect().top;
        if (top < 0 || top > window.innerHeight * 0.5) tabs.scrollIntoView({ block: 'start' });
      }
    };
    window.addEventListener('hashchange', function () { show(location.hash.slice(1), true); });
    show(location.hash.slice(1), !!location.hash);
  }

  /* ---------- 사진첩 크게 보기 ---------- */
  var album = document.querySelectorAll('[data-photo]');
  if (album.length) {
    var lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', '사진 크게 보기');
    lb.innerHTML = '<figure><img alt=""><figcaption><span class="cap"></span><span class="ctrl">' +
      '<button type="button" data-lb="prev">◀ 이전</button><button type="button" data-lb="next">다음 ▶</button>' +
      '<button type="button" data-lb="close">닫기 ✕</button></span></figcaption></figure>';
    document.body.appendChild(lb);
    var idx = 0, lastFocus;
    function open(i) {
      idx = (i + album.length) % album.length;
      var b = album[idx];
      lb.querySelector('img').src = b.getAttribute('data-photo');
      lb.querySelector('img').alt = b.querySelector('img').alt;
      lb.querySelector('.cap').textContent = (idx + 1) + ' / ' + album.length + ' · ' + b.querySelector('img').alt;
      if (!lb.classList.contains('open')) { lastFocus = document.activeElement; lb.classList.add('open'); lb.querySelector('[data-lb="close"]').focus(); }
    }
    function close() { lb.classList.remove('open'); if (lastFocus) lastFocus.focus(); }
    album.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
    lb.addEventListener('click', function (e) {
      var a = e.target.getAttribute('data-lb');
      if (a === 'prev') open(idx - 1); else if (a === 'next') open(idx + 1); else if (a === 'close' || e.target === lb) close();
    });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') open(idx - 1);
      if (e.key === 'ArrowRight') open(idx + 1);
    });
  }

  /* ---------- 방명록 문의 폼 ----------
   * data-endpoint 가 있으면 그 주소로 JSON POST (Formspree, 네이버클라우드 함수 등)
   * 없으면 메일 프로그램을 열어 data-mailto 주소로 보낼 내용을 채움
   */
  var form = document.querySelector('[data-contact]');
  if (form) {
    var status = form.querySelector('.status');
    var btn = form.querySelector('button[type="submit"]');
    var card = document.createElement('div');
    card.className = 'sent-card';
    card.innerHTML = '<b>THANK YOU!</b><span>편지가 잘 도착했어요. 확인하고 남겨 주신 이메일로 답장드릴게요.</span>' +
      '<button type="button" class="btn">새 편지 쓰기</button>';
    form.querySelector('.send').after(card);
    card.querySelector('button').addEventListener('click', function () {
      form.reset(); form.classList.remove('sent'); say(''); form.querySelector('[name="name"]').focus();
    });

    var say = function (msg, kind) { status.textContent = msg; status.className = 'status' + (kind ? ' ' + kind : ''); };
    var val = function (n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; };
    var topic = function () { var c = form.querySelector('[name="topic"]:checked'); return c ? c.value : ''; };
    var mark = function (el, bad) { el.setAttribute('aria-invalid', bad ? 'true' : 'false'); };

    form.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') mark(e.target, false); });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      // 검사
      var first = null;
      ['name', 'email', 'message'].forEach(function (n) {
        var el = form.elements[n], bad = !el.value.trim() || (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));
        mark(el, bad); if (bad && !first) first = el;
      });
      var agree = form.elements.agree.checked;
      form.querySelector('.consent').classList.toggle('bad', !agree);
      if (first) { say('* 표시한 칸을 확인해 주세요.', 'err'); first.focus(); return; }
      if (!agree) { say('개인정보 수집·이용에 동의해 주셔야 보낼 수 있어요.', 'err'); form.elements.agree.focus(); return; }
      if (val('_gotcha')) { form.classList.add('sent'); return; } // 스팸 봇

      var data = { topic: topic(), name: val('name'), company: val('company'), email: val('email'), phone: val('phone'), message: val('message'),
        page: location.href.split('#')[0], _subject: '[홈페이지 문의] ' + (topic() ? topic() + ' · ' : '') + val('name') };
      var endpoint = form.getAttribute('data-endpoint');
      var to = form.getAttribute('data-mailto');

      var mailto = function () {
        var body = (data.topic ? ['문의 종류: ' + data.topic] : []).concat(['이름: ' + data.name, '회사·소속: ' + (data.company || '-'), '이메일: ' + data.email]);
        if (data.phone) body.push('연락처: ' + data.phone);
        body = body.concat(['', data.message]).join('\n');
        location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(data._subject) + '&body=' + encodeURIComponent(body);
        say('메일 프로그램이 열리면 [보내기]를 눌러 주세요. 열리지 않으면 ' + to + ' 로 직접 보내 주세요.', 'ok');
      };

      if (!endpoint) { mailto(); return; }

      btn.disabled = true; say('편지를 보내는 중이에요…');
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); form.classList.add('sent'); say(''); card.querySelector('button').focus(); })
        .catch(function () { say('전송에 실패했어요. 잠시 뒤 다시 시도하거나 ' + to + ' 로 메일을 보내 주세요.', 'err'); })
        .then(function () { btn.disabled = false; });
    });
  }
})();
