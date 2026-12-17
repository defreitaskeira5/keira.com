// Language helper, shared by every part of this file
var KDF_ES = (document.documentElement.getAttribute('lang') || '').slice(0, 2) === 'es';
function T(en, es) { return KDF_ES ? es : en; }

// Small enhancements only. The site works fully without this file.
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');

  // --- Motion toggle (remembers choice; OS setting is respected by default)
  var KEY = 'kdf-motion';
  var osReduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  function apply(reduced) {
    root.classList.toggle('reduce-motion', reduced);
    root.classList.toggle('force-motion', !reduced && osReduce);
    document.querySelectorAll('.motion-toggle').forEach(function (btn) {
      btn.setAttribute('aria-pressed', reduced ? 'true' : 'false');
      btn.querySelector('.label').textContent = reduced ? T('Animations off', 'Animaciones desactivadas') : T('Animations on', 'Animaciones activadas');
    });
    document.querySelectorAll('.motion-link').forEach(function (l) {
      l.setAttribute('aria-pressed', reduced ? 'true' : 'false');
      l.querySelector('.label').textContent = reduced ? T('Turn animations on', 'Activar animaciones') : T('Turn animations off', 'Desactivar animaciones');
    });
  }
  var reduced = saved ? saved === 'off' : osReduce;
  apply(reduced);
  document.querySelectorAll('.motion-toggle, .motion-link').forEach(function (toggle) {
    toggle.addEventListener('click', function () {
      reduced = !reduced;
      apply(reduced);
      try { localStorage.setItem(KEY, reduced ? 'off' : 'on'); } catch (e) {}
    });
  });

  // --- Phone menu (menu.exe) with blurred, darkened page behind it
  var nav = document.querySelector('.nav');
  var menuBtn = document.querySelector('.menu-btn');
  function setMenu(open) {
    if (!nav || !menuBtn) return;
    nav.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  if (nav && menuBtn) {
    menuBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      setMenu(!nav.classList.contains('is-open'));
      if (nav.classList.contains('is-open')) {
        var first = nav.querySelector('.nav-links a');
        if (first) first.focus();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('is-open') && !nav.querySelector('.nav-panel').contains(e.target)) setMenu(false);
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 720) setMenu(false); });
  }

  // --- Welcome: "Hi, I'm Keira." types itself out, then the rest fades in
  var typed = document.querySelector('.typed');
  if (typed) {
    var h = typed.closest('.type-h1');
    var full = typed.getAttribute('data-text');
    var finish = function () {
      typed.textContent = full; typed.classList.add('started'); h.classList.add('done');
      var grid = document.querySelector('.home-grid');
      if (grid) setTimeout(function () { grid.classList.add('show-side'); }, 900);
      setTimeout(function () { h.classList.add('caret-off'); }, 3500);
    };
    if (root.classList.contains('reduce-motion')) { finish(); h.classList.add('caret-off'); }
    else {
      typed.textContent = ''; typed.classList.add('started');
      var i = 0;
      setTimeout(function step() {
        if (root.classList.contains('reduce-motion')) { finish(); return; }
        i++; typed.textContent = full.slice(0, i);
        if (i < full.length) setTimeout(step, 75); else setTimeout(finish, 250);
      }, 500);
    }
  }

  // safety net: never leave the side windows hidden
  setTimeout(function () { var g = document.querySelector('.home-grid'); if (g) g.classList.add('show-side'); }, 5000);

  // --- Gentle reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('is-in'); });
  }
})();

/* pink media player */
document.querySelectorAll('[data-player]').forEach(function (box) {
  var v = box.querySelector('video'), bar = box.querySelector('.wmp-bar');
  var play = box.querySelector('.wmp-play'), mute = box.querySelector('.wmp-mute'), full = box.querySelector('.wmp-full');
  var seek = box.querySelector('.wmp-seek'), time = box.querySelector('.wmp-time');
  v.controls = false; bar.hidden = false;
  function fmt(s) { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function sync() {
    var d = v.duration || 0, p = d ? (v.currentTime / d) * 100 : 0;
    seek.value = p; seek.style.setProperty('--p', p + '%');
    seek.setAttribute('aria-valuetext', fmt(v.currentTime) + ' of ' + fmt(d));
    time.textContent = fmt(v.currentTime) + ' / ' + fmt(d);
  }
  function toggle() { if (v.paused || v.ended) { v.play(); } else { v.pause(); } }
  play.addEventListener('click', toggle);
  v.addEventListener('click', toggle);
  v.addEventListener('play', function () { box.classList.add('is-playing'); play.setAttribute('aria-label', T('Pause video', 'Pausar vídeo')); });
  v.addEventListener('pause', function () { box.classList.remove('is-playing'); play.setAttribute('aria-label', T('Play video', 'Reproducir vídeo')); });
  v.addEventListener('ended', function () { box.classList.remove('is-playing'); play.setAttribute('aria-label', T('Play video again', 'Volver a reproducir el vídeo')); });
  v.addEventListener('timeupdate', sync);
  v.addEventListener('loadedmetadata', sync);
  seek.addEventListener('input', function () { if (v.duration) { v.currentTime = (seek.value / 100) * v.duration; sync(); } });
  mute.addEventListener('click', function () {
    v.muted = !v.muted; box.classList.toggle('is-muted', v.muted);
    mute.setAttribute('aria-label', v.muted ? T('Unmute', 'Activar sonido') : T('Mute', 'Silenciar'));
  });
  if (full) full.addEventListener('click', function () {
    var el = v; (el.requestFullscreen || el.webkitRequestFullscreen || el.webkitEnterFullscreen || function () {}).call(el);
  });
  sync();
});

/* About photo: doll <-> real, pixel transition, plays by itself */
(function () {
  var btn = document.querySelector('.flip'); if (!btn) return;
  var win = btn.closest('.win'), title = win.querySelector('.win-title'), cv = btn.querySelector('.flip-cv'), ctx = cv.getContext('2d');
  var doll = btn.querySelector('.flip-base'), real = new Image(); real.src = btn.dataset.real;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('reduce-motion');
  var isDoll = true, shown = doll, anim = null, busy = false, timer = null, visible = false, hovering = false;
  var off = document.createElement('canvas'), octx = off.getContext('2d');
  function fy(img) { return img === real ? 0.15 : 0; }
  function cover(c, img, W, H) {
    var s2 = Math.max(W / img.naturalWidth, H / img.naturalHeight), w2 = img.naturalWidth * s2, h2 = img.naturalHeight * s2; c.drawImage(img, (W - w2) / 2, (H - h2) * fy(img), w2, h2);
  }
  function draw(img, px) {
    var W = cv.width, H = cv.height; if (!img.complete || !img.naturalWidth || !W) return;
    if (px <= 1) { ctx.imageSmoothingEnabled = true; ctx.clearRect(0, 0, W, H); cover(ctx, img, W, H); return; }
    var w = Math.max(1, Math.round(W / px)), h = Math.max(1, Math.round(H / px)); off.width = w; off.height = h;
    octx.imageSmoothingEnabled = true; cover(octx, img, w, h); ctx.imageSmoothingEnabled = false; ctx.drawImage(off, 0, 0, w, h, 0, 0, W, H);
  }
  function size() { var r = btn.getBoundingClientRect(), d = window.devicePixelRatio || 1; cv.width = Math.round(r.width * d); cv.height = Math.round(r.height * d); draw(shown, 1); }
  function steps(from, to) {
    var d = window.devicePixelRatio || 1, S = [1, 2, 4, 8, 14, 22, 32].map(function (x) { return x * d; }), i = 0, up = true;
    clearInterval(anim); busy = true;
    anim = setInterval(function () {
      if (up) { draw(from, S[i]); i++; if (i >= S.length) { up = false; i = S.length - 1; } }
      else { draw(to, S[i]); i--; if (i < 0) { clearInterval(anim); draw(to, 1); busy = false; } }
    }, 45);
  }
  function go(toDoll) {
    if (toDoll === isDoll || (!toDoll && !real.complete)) return;
    isDoll = toDoll; var from = shown, to = toDoll ? doll : real; shown = to;
    win.classList.toggle('is-doll', toDoll); if (title) title.textContent = toDoll ? T('keira_doll.png', 'keira_muñeca.png') : 'keira_irl.jpg';
    btn.setAttribute('aria-pressed', String(!toDoll));
    btn.setAttribute('aria-label', toDoll ? T('Doll version of Keira. Press to see the real photo', 'Versión muñeca de Keira. Pulsa para ver la foto real') : T('Photo of Keira smiling, with curly hair. Press to see the doll version', 'Foto de Keira sonriendo, con el pelo rizado. Pulsa para ver la versión muñeca'));
    if (reduce) { draw(to, 1); } else { steps(from, to); }
  }
  function schedule() {
    clearTimeout(timer); return;
    timer = setTimeout(function () { if (!busy) go(!isDoll); schedule(); }, isDoll ? 5000 : 2000);
  }
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; schedule(); }, { threshold: 0.4 }).observe(btn);
  var hoverable = window.matchMedia('(hover: hover)').matches;
  if (hoverable) {
    btn.addEventListener('mouseenter', function () { hovering = true; clearTimeout(timer); go(false); });
    btn.addEventListener('mouseleave', function () { hovering = false; go(true); schedule(); });
  }
  btn.addEventListener('click', function () { if (!hoverable) { go(!isDoll); schedule(); } });
  btn.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(!isDoll); schedule(); } });
  function start() { btn.classList.add('flip-ready'); size(); window.addEventListener('resize', size); schedule(); }
  if (doll.complete) start(); else doll.addEventListener('load', start);
})();

/* Copy email button */
document.querySelectorAll('.copy-email').forEach(function (btn) {
  var label = btn.innerHTML, status = document.querySelector('.copy-status'), t;
  btn.addEventListener('click', function () {
    var email = btn.dataset.email;
    function done() {
      btn.textContent = T('Copied!', '¡Copiado!'); btn.classList.add('is-copied'); if (status) status.textContent = T('Email address copied: ', 'Email copiado: ') + email;
      clearTimeout(t); t = setTimeout(function () { btn.innerHTML = label; btn.classList.remove('is-copied'); }, 1800);
    }
    if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(email).then(done, fallback); } else { fallback(); }
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = email; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) { window.prompt(T('Copy my email:', 'Copia mi email:'), email); } document.body.removeChild(ta);
    }
  });
});

// --- Working window buttons: close (leaves a desktop icon to reopen) and maximise
(function () {
  var root = document.documentElement;
  var backdrop = null, maxWin = null, ghost = null;
  function restore() {
    if (!maxWin) return;
    var btn = maxWin.querySelector('.wc-max');
    maxWin.classList.remove('is-max');
    if (btn) { btn.setAttribute('aria-pressed', 'false'); btn.setAttribute('aria-label', btn.getAttribute('aria-label').replace(/^(Restore|Restaurar)/, T('Maximise', 'Maximizar'))); }
    if (backdrop) backdrop.hidden = true;
    if (ghost && ghost.parentNode) ghost.parentNode.removeChild(ghost);
    ghost = null;
    root.classList.remove('has-max');
    maxWin = null;
  }
  function maximise(win) {
    restore();
    if (!backdrop) {
      backdrop = document.createElement('div');
      backdrop.className = 'win-backdrop';
      backdrop.addEventListener('click', restore);
      document.body.appendChild(backdrop);
    }
    backdrop.hidden = false;
    // keep the window's space on the page so nothing behind it jumps
    ghost = document.createElement('div');
    ghost.className = 'win-ghost ' + Array.prototype.filter.call(win.classList, function (c) { return /^w-/.test(c); }).join(' ');
    ghost.setAttribute('aria-hidden', 'true');
    ghost.style.height = win.offsetHeight + 'px';
    win.parentNode.insertBefore(ghost, win);
    win.classList.add('is-max');
    root.classList.add('has-max');
    var btn = win.querySelector('.wc-max');
    btn.setAttribute('aria-pressed', 'true');
    btn.setAttribute('aria-label', btn.getAttribute('aria-label').replace(/^(Maximise|Maximizar)/, T('Restore', 'Restaurar')));
    maxWin = win;
  }
  document.querySelectorAll('.wc-max').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var win = btn.closest('.win');
      if (win.classList.contains('is-max')) { restore(); btn.focus(); } else { maximise(win); btn.focus(); }
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && maxWin) { var b = maxWin.querySelector('.wc-max'); restore(); if (b) b.focus(); }
  });
  document.querySelectorAll('.wc-close').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var win = btn.closest('.win');
      if (win === maxWin) restore();
      var icon = document.querySelector('.desk-icon[data-opens="' + win.getAttribute('data-win') + '"]');
      win.hidden = true;
      if (icon) { icon.hidden = false; icon.focus(); }
    });
  });
  document.querySelectorAll('.desk-icon').forEach(function (icon) {
    icon.addEventListener('click', function () {
      var win = document.querySelector('.win[data-win="' + icon.getAttribute('data-opens') + '"]');
      if (!win) return;
      win.classList.add('reopened');
      win.hidden = false;
      icon.hidden = true;
      var c = win.querySelector('.wc-close');
      if (c) c.focus();
    });
  });
})();
