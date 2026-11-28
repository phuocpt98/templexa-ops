# -*- coding: utf-8 -*-
"""Sinh 4 file index.html cho #312-315, mỗi mẫu một style riêng."""
import os

OPS = os.path.expanduser('~/workspace/templexa/ops')

SHARED_JS = """
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  __EFFECT__
  var env = document.getElementById('envelope');
  var audio = document.getElementById('bgMusic');
  var musicBtn = document.getElementById('musicBtn');
  var opened = false;
  function setMusic(on) {
    musicBtn.classList.toggle('off', !on);
    musicBtn.classList.toggle('playing', on);
    if (on) { audio.play().catch(function () {}); } else { audio.pause(); }
  }
  function openCard() {
    if (opened) return; opened = true;
    env.classList.add('hide');
    document.body.classList.remove('locked');
    setTimeout(function () { env.style.display = 'none'; }, 1000);
    setMusic(true);
    observeReveals();
  }
  env.addEventListener('click', openCard);
  musicBtn.addEventListener('click', function (e) { e.stopPropagation(); setMusic(musicBtn.classList.contains('off')); });
  var io;
  function observeReveals() {
    var els = document.querySelectorAll('.reveal:not(.in)');
    if (reduceMotion || !('IntersectionObserver' in window)) {
      els.forEach(function (el) { el.classList.add('in'); }); return;
    }
    io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: .12, rootMargin: '0px 0px -6% 0px' });
    els.forEach(function (el) { io.observe(el); });
  }
  var target = new Date('__COUNTDOWN__').getTime();
  function tick() {
    var d = Math.max(0, target - Date.now());
    var days = Math.floor(d / 864e5), h = Math.floor(d / 36e5) % 24,
        m = Math.floor(d / 6e4) % 60, s = Math.floor(d / 1e3) % 60;
    document.getElementById('cd-d').textContent = days;
    document.getElementById('cd-h').textContent = String(h).padStart(2, '0');
    document.getElementById('cd-m').textContent = String(m).padStart(2, '0');
    document.getElementById('cd-s').textContent = String(s).padStart(2, '0');
  }
  tick(); setInterval(tick, 1000);
  document.getElementById('addCalBtn').addEventListener('click', function () {
    var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'BEGIN:VEVENT',
      'DTSTART:__ICS_START__', 'DTEND:__ICS_END__',
      'SUMMARY:__ICS_SUMMARY__',
      'LOCATION:__ICS_LOC__',
      'END:VEVENT', 'END:VCALENDAR'].join('\\r\\n');
    var a = document.createElement('a');
    a.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(ics);
    a.download = '__ICS_FILE__'; a.click();
  });
  var KEY = '__WISH_KEY__';
  var seed = __WISH_SEED__;
  function loadWishes() {
    try { return JSON.parse(localStorage.getItem(KEY)) || seed.slice(); }
    catch (e) { return seed.slice(); }
  }
  function renderWishes() {
    var list = document.getElementById('wishList');
    list.innerHTML = '';
    loadWishes().forEach(function (w) {
      var div = document.createElement('div');
      div.className = 'wish';
      var n = document.createElement('div'); n.className = 'w-name'; n.textContent = w.name;
      var t = document.createElement('div'); t.className = 'w-text'; t.textContent = w.wish;
      div.appendChild(n); div.appendChild(t); list.appendChild(div);
    });
  }
  renderWishes();
  document.getElementById('rsvpForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var name = document.getElementById('f-name').value.trim();
    var wish = document.getElementById('f-wish').value.trim();
    if (!name) return;
    var all = loadWishes();
    all.unshift({ name: name, wish: wish || '__WISH_DEFAULT__' });
    try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (err) {}
    renderWishes();
    document.getElementById('rsvpForm').style.display = 'none';
    document.getElementById('rsvpOk').classList.add('show');
  });
"""

BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; overflow-x: hidden; }
body { font-family: var(--font-body); font-size: 17px; color: var(--ink); background: var(--bg); line-height: 1.65; -webkit-font-smoothing: antialiased; overflow-x: hidden; }
body.locked { overflow: hidden; height: 100vh; }
img { display: block; max-width: 100%; }
.wrap { max-width: 480px; margin: 0 auto; padding: 0 20px; position: relative; }
#fxCanvas { position: fixed; inset: 0; z-index: 1; pointer-events: none; }
#envelope { position: fixed; inset: 0; z-index: 100; display: flex; flex-direction: column; align-items: center; justify-content: center; background: var(--env-bg); cursor: pointer; text-align: center; padding: 24px; transition: opacity .9s var(--ease), visibility .9s; }
#envelope.hide { opacity: 0; visibility: hidden; pointer-events: none; }
.glyph-emblem { width: 132px; height: 132px; margin-bottom: 8px; }
.glyph-emblem path { fill: none; stroke: var(--accent); stroke-width: 8; stroke-linecap: round; stroke-dasharray: 700; stroke-dashoffset: 700; animation: drawSign 2.6s var(--ease) .3s forwards; }
@keyframes drawSign { to { stroke-dashoffset: 0; } }
.env-kicker { font-family: var(--font-hand); font-size: 1.35rem; color: var(--accent-d); letter-spacing: .5px; margin-top: 8px; }
.env-title { font-family: var(--font-head); font-weight: 800; font-size: clamp(1.9rem, 8.6vw, 2.6rem); color: var(--ink); margin: 8px 0 4px; white-space: nowrap; }
.env-sub { color: var(--ink-l); font-size: 1.02rem; }
.env-sign-row { display: flex; align-items: center; gap: 12px; margin-top: 14px; color: var(--accent-d); font-size: .95rem; letter-spacing: 2px; text-transform: uppercase; }
.env-sign-row::before, .env-sign-row::after { content: ""; width: 52px; height: 1px; background: linear-gradient(90deg, transparent, var(--accent)); }
.env-sign-row::after { background: linear-gradient(90deg, var(--accent), transparent); }
#openBtn { margin-top: 28px; font-family: var(--font-head); font-weight: 700; font-size: 1.15rem; letter-spacing: .5px; color: #fff; background: var(--btn-bg); border: none; border-radius: 999px; padding: 16px 48px; cursor: pointer; box-shadow: var(--btn-shadow); transition: transform .25s var(--ease); }
#openBtn:active { transform: scale(.96); }
#hero { position: relative; z-index: 2; padding: 0 0 8px; }
.hero-photo { position: relative; margin: 0 -20px; }
.hero-photo img { width: 100%; height: 62vh; min-height: 420px; object-fit: cover; }
.hero-photo::after { content: ""; position: absolute; inset: 0; background: var(--hero-fade); }
.hero-frame { position: relative; margin: -92px 26px 0; z-index: 3; text-align: center; background: var(--frame-bg); border: 1px solid var(--frame-border); border-radius: 22px; padding: 26px 18px 22px; box-shadow: var(--shadow); }
.hero-sign { font-size: 2rem; color: var(--accent-d); }
.hero-kicker { font-family: var(--font-hand); font-size: 1.35rem; color: var(--accent-d); margin-top: 2px; }
.hero-name { font-family: var(--font-head); font-weight: 800; font-size: clamp(1.8rem, 9vw, 2.6rem); color: var(--ink); margin: 4px 0 2px; white-space: nowrap; }
.hero-nick { font-family: var(--font-hand); font-size: 1.4rem; color: var(--accent2); }
.hero-age { display: inline-block; margin-top: 12px; font-family: var(--font-head); font-weight: 700; font-size: 1.02rem; letter-spacing: 1px; color: #fff; background: var(--btn-bg); border-radius: 999px; padding: 7px 26px; box-shadow: var(--btn-shadow); }
.hero-dates { margin-top: 14px; color: var(--ink-l); font-size: 1rem; }
.hero-dates b { color: var(--ink); font-weight: 800; }
.hero-lunar { margin-top: 4px; font-size: .92rem; color: var(--ink-l); opacity: .9; }
section.block { position: relative; z-index: 2; padding: 54px 0 8px; }
.sec-label { text-align: center; font-family: var(--font-hand); font-size: 1.3rem; color: var(--accent-d); margin-bottom: 6px; }
.sec-title { text-align: center; font-family: var(--font-head); font-weight: 800; font-size: clamp(1.5rem, 7.4vw, 2rem); color: var(--ink); margin-bottom: 8px; }
.sec-div { display: flex; align-items: center; justify-content: center; gap: 10px; margin-bottom: 22px; color: var(--accent); }
.sec-div::before, .sec-div::after { content: ""; width: 64px; height: 1px; background: linear-gradient(90deg, transparent, var(--accent)); }
.sec-div::after { background: linear-gradient(90deg, var(--accent), transparent); }
.card { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 22px; padding: 26px 22px; box-shadow: var(--shadow); }
.reveal { opacity: 0; transform: translateY(34px); transition: opacity .8s var(--ease), transform .8s var(--ease); }
.reveal.in { opacity: 1; transform: none; }
.reveal.d1 { transition-delay: .12s; } .reveal.d2 { transition-delay: .24s; } .reveal.d3 { transition-delay: .36s; }
.countdown { display: flex; justify-content: center; gap: 10px; margin-top: 20px; }
.cd-cell { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 16px; min-width: 70px; padding: 12px 6px; text-align: center; box-shadow: var(--shadow); }
.cd-num { font-family: var(--font-head); font-weight: 800; font-size: 1.7rem; color: var(--accent2); line-height: 1.1; }
.cd-lab { font-size: .78rem; color: var(--ink-l); margin-top: 2px; letter-spacing: 1px; text-transform: uppercase; }
.info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.info-item { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 16px; padding: 16px 10px; text-align: center; box-shadow: var(--shadow); }
.info-item .row-label { font-size: .78rem; color: var(--ink-l); display: block; margin-bottom: 2px; letter-spacing: 1px; text-transform: uppercase; }
.info-item .row-val { font-family: var(--font-head); font-weight: 700; font-size: .95rem; color: var(--ink); display: block; white-space: nowrap; }
.info-item .sign { font-size: 1.7rem; display: block; color: var(--accent-d); }
.constel { text-align: center; }
.constel svg { width: 100%; max-width: 340px; height: auto; margin: 0 auto; display: block; }
.constel .cstar { animation: tw 2.8s ease-in-out infinite; }
@keyframes tw { 0%,100% { opacity: .4;} 50% { opacity: 1;} }
.constel-note { font-family: var(--font-hand); font-size: 1.3rem; color: var(--accent2); margin-top: 10px; }
.constel-sub { color: var(--ink-l); font-size: .95rem; margin-top: 4px; }
.invite-text { font-size: 1.05rem; text-align: center; color: var(--ink); }
.invite-text .hand { font-family: var(--font-hand); font-size: 1.4rem; color: var(--accent2); display: block; margin-bottom: 10px; }
.parents { display: flex; gap: 12px; margin-top: 18px; }
.parent { flex: 1; text-align: center; background: var(--parent-bg); border: 1px solid var(--card-border); border-radius: 16px; padding: 14px 8px; }
.parent .row-label { font-size: .78rem; color: var(--ink-l); display: block; letter-spacing: 1px; text-transform: uppercase; }
.parent .row-val { font-weight: 800; font-size: .95rem; color: var(--ink); display: block; margin-top: 2px; white-space: nowrap; }
.party-rows { display: grid; gap: 12px; }
.party-row { display: flex; gap: 14px; align-items: flex-start; background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 16px; padding: 14px 16px; box-shadow: var(--shadow); }
.party-ico { font-size: 1.5rem; line-height: 1.3; flex: 0 0 34px; text-align: center; }
.party-row .row-label { font-size: .78rem; color: var(--ink-l); display: block; letter-spacing: 1px; text-transform: uppercase; }
.party-row .row-val { font-weight: 700; font-size: 1.05rem; color: var(--ink); display: block; }
.map-frame { border-radius: 18px; overflow: hidden; margin-top: 14px; border: 1px solid var(--card-border); box-shadow: var(--shadow); }
.map-frame iframe { width: 100%; height: 240px; border: 0; display: block; }
.btn-row { display: flex; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
.btn { flex: 1 1 0; display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-family: var(--font-head); font-weight: 700; font-size: 1.05rem; text-decoration: none; border-radius: 999px; padding: 15px 18px; cursor: pointer; border: none; text-align: center; transition: transform .2s var(--ease); }
.btn:active { transform: scale(.97); }
.btn-a { color: #fff; background: var(--btn-bg); box-shadow: var(--btn-shadow); }
.btn-b { color: #fff; background: var(--btn2-bg); box-shadow: var(--btn2-shadow); }
.album { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.album figure { border-radius: 18px; overflow: hidden; border: 1px solid var(--card-border); box-shadow: var(--shadow); background: var(--card-bg); padding: 8px 8px 0; }
.album figure:nth-child(odd) { transform: rotate(-1.6deg); }
.album figure:nth-child(even) { transform: rotate(1.6deg); }
.album img { width: 100%; height: 180px; object-fit: cover; border-radius: 12px; }
.album figcaption { text-align: center; font-family: var(--font-hand); font-size: 1.15rem; color: var(--accent-d); padding: 8px 6px 12px; }
.field { margin-bottom: 14px; }
.field label { display: block; font-weight: 700; font-size: .98rem; margin-bottom: 6px; color: var(--ink); }
.field input, .field textarea, .field select { width: 100%; font-family: var(--font-body); font-size: 1.05rem; color: var(--ink); background: #fff; border: 2px solid var(--input-border); border-radius: 14px; padding: 14px 16px; }
.field input:focus, .field textarea:focus, .field select:focus { outline: none; border-color: var(--accent); }
.field-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.field textarea { min-height: 96px; resize: vertical; }
.rsvp-ok { display: none; text-align: center; padding: 26px 10px; }
.rsvp-ok.show { display: block; }
.rsvp-ok .big { font-size: 2.6rem; }
.rsvp-ok p { font-family: var(--font-hand); font-size: 1.4rem; color: var(--accent2); margin-top: 8px; }
.wish-list { display: grid; gap: 12px; margin-top: 4px; }
.wish { background: var(--card-bg); border: 1px solid var(--card-border); border-left: 4px solid var(--accent); border-radius: 0 14px 14px 0; padding: 12px 16px; box-shadow: var(--shadow); }
.wish .w-name { font-weight: 800; color: var(--accent-d); font-size: .98rem; }
.wish .w-text { color: var(--ink); font-size: 1rem; margin-top: 2px; }
#thanks { text-align: center; padding: 64px 0 30px; position: relative; z-index: 2; }
#thanks .emblem-sm { width: 84px; margin: 0 auto 12px; }
.thanks-title { font-family: var(--font-head); font-weight: 800; font-size: 1.7rem; color: var(--ink); }
.thanks-text { color: var(--ink-l); margin-top: 8px; }
.closing-brand { display: inline-block; margin-top: 26px; font-size: .88rem; color: var(--ink-l); opacity: .8; text-decoration: none; }
.closing-brand b { color: var(--accent-d); }
#musicBtn { position: fixed; right: 16px; bottom: 16px; z-index: 90; width: 54px; height: 54px; border-radius: 50%; border: 1.5px solid var(--card-border); background: var(--music-bg); color: var(--accent-d); font-size: 1.4rem; cursor: pointer; display: flex; align-items: center; justify-content: center; box-shadow: var(--shadow); }
#musicBtn.off { opacity: .55; }
#musicBtn .eq { display: none; }
#musicBtn.playing .note { display: none; }
#musicBtn.playing .eq { display: inline; animation: eqb 1s ease-in-out infinite; }
@keyframes eqb { 0%,100% { transform: scaleY(.6);} 50% { transform: scaleY(1.2);} }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; }
  #fxCanvas { display: none; }
  .reveal { opacity: 1; transform: none; }
  .glyph-emblem path { stroke-dashoffset: 0; }
}
__EXTRA_CSS__
"""
