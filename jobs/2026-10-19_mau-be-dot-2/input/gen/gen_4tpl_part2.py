# -*- coding: utf-8 -*-
"""Phần 2: định nghĩa 4 mẫu + ráp HTML."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_4tpl import BASE_CSS, SHARED_JS, OPS

HTML = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<meta property="og:title" content="__OG_TITLE__">
<meta property="og:description" content="__OG_DESC__">
<meta property="og:image" content="./shots/open.webp">
<meta property="og:type" content="website">
<meta name="theme-color" content="__THEME__">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="__FONTS__" rel="stylesheet">
<style>
:root {
__ROOT_VARS__
  --font-head: __FONT_HEAD__;
  --font-body: 'Nunito', system-ui, sans-serif;
  --font-hand: 'Patrick Hand', 'Nunito', cursive;
  --ease: cubic-bezier(.16, 1, .3, 1);
}
__BASE_CSS__
</style>
</head>
<body class="locked">
<canvas id="fxCanvas"></canvas>
<div id="envelope" role="button" aria-label="Mở thiệp">
  <svg class="glyph-emblem" viewBox="0 0 200 200" aria-hidden="true">__GLYPH__</svg>
  <p class="env-kicker">__ENV_KICKER__</p>
  <h1 class="env-title">__ENV_TITLE__</h1>
  <p class="env-sub">__ENV_SUB__</p>
  <div class="env-sign-row">__ENV_SIGN__</div>
  <button id="openBtn">Mở thiệp</button>
</div>
<div class="wrap">
  <header id="hero">
    <div class="hero-photo"><img src="assets/bia-be.webp" alt="__HERO_ALT__"></div>
    <div class="hero-frame">
      <div class="hero-sign">__SIGN__</div>
      <p class="hero-kicker reveal">__HERO_KICKER__</p>
      <h1 class="hero-name reveal d1">__HOTEN__</h1>
      <p class="hero-nick reveal d2">__HERO_NICK__</p>
      <div class="reveal d3"><span class="hero-age">TRÒN 1 TUỔI</span></div>
      <div class="hero-dates reveal d3"><b>__THU_TIEC__ · __NGAYTIEC__</b><br>__GIO__<br><span class="hero-lunar">__AM_TIEC__</span></div>
      <div class="countdown reveal d3"><div class="cd-cell"><div class="cd-num" id="cd-d">0</div><div class="cd-lab">Ngày</div></div><div class="cd-cell"><div class="cd-num" id="cd-h">0</div><div class="cd-lab">Giờ</div></div><div class="cd-cell"><div class="cd-num" id="cd-m">0</div><div class="cd-lab">Phút</div></div><div class="cd-cell"><div class="cd-num" id="cd-s">0</div><div class="cd-lab">Giây</div></div></div>
    </div>
  </header>
  <section class="block" id="be-la-ai">
    <p class="sec-label reveal">Chào cả nhà, con là</p>
    <h2 class="sec-title reveal d1">__NICKNAME_CAP__ đây ạ</h2>
    <div class="sec-div reveal d1">__SIGN__</div>
    <div class="info-grid">
      <div class="info-item reveal"><span class="row-label">Tên khai sinh</span><span class="row-val">__HOTEN__</span></div>
      <div class="info-item reveal d1"><span class="row-label">Tên ở nhà</span><span class="row-val">__NICKNAME__</span></div>
      <div class="info-item reveal d1"><span class="row-label">Ngày sinh</span><span class="row-val">__NGAYSINH__</span></div>
      <div class="info-item reveal d2"><span class="row-label">Âm lịch</span><span class="row-val">__AM_SINH__</span></div>
      <div class="info-item reveal d2"><span class="sign">__SIGN__</span><span class="row-label">Cung hoàng đạo</span><span class="row-val">__CUNG__</span></div>
      <div class="info-item reveal d3"><span class="row-label">Nguyên tố</span><span class="row-val">__NGUYENTO__</span></div>
    </div>
  </section>
  <section class="block" id="chom-sao">
    <p class="sec-label reveal">Trên bầu trời đêm sinh con</p>
    <h2 class="sec-title reveal d1">Chòm sao __CUNG__</h2>
    <div class="sec-div reveal d1">✦</div>
    <div class="constel card reveal d2">
      <svg viewBox="0 0 340 210" role="img" aria-label="Chòm sao __CUNG__">__CONSTEL__</svg>
      <p class="constel-note">__CONSTEL_NOTE__</p>
      <p class="constel-sub">__CUNG__ (__RANGE__) · __TINH_CACH__</p>
    </div>
  </section>
  <section class="block" id="loi-moi">
    <p class="sec-label reveal">Lời mời</p>
    <h2 class="sec-title reveal d1">Từ bố mẹ __NICKNAME__</h2>
    <div class="sec-div reveal d1">__SIGN__</div>
    <div class="card reveal d2">
      <p class="invite-text"><span class="hand">__INVITE_HAND__</span>__INVITE_TEXT__</p>
      <div class="parents">
        <div class="parent"><span class="row-label">Bố</span><span class="row-val">__BO__</span></div>
        <div class="parent"><span class="row-label">Mẹ</span><span class="row-val">__ME__</span></div>
      </div>
    </div>
  </section>
  <section class="block" id="tiec">
    <p class="sec-label reveal">Hẹn gặp cả nhà</p>
    <h2 class="sec-title reveal d1">Thông tin buổi tiệc</h2>
    <div class="sec-div reveal d1">✦</div>
    <div class="party-rows">
      <div class="party-row reveal"><div class="party-ico">🕙</div><div><span class="row-label">Thời gian</span><span class="row-val">__GIO__ · __THU_TIEC__ __NGAYTIEC__</span></div></div>
      <div class="party-row reveal d1"><div class="party-ico">📍</div><div><span class="row-label">Địa điểm</span><span class="row-val">__NOITC__</span></div></div>
      <div class="party-row reveal d2"><div class="party-ico">👗</div><div><span class="row-label">Trang phục gợi ý</span><span class="row-val">__DRESS__</span></div></div>
    </div>
    <div class="map-frame reveal d2"><iframe title="Bản đồ địa điểm tiệc" loading="lazy" src="https://www.google.com/maps?q=__MAPS_Q__&output=embed"></iframe></div>
    <div class="btn-row reveal d3">
      <a class="btn btn-a" href="https://www.google.com/maps/search/?api=1&query=__MAPS_Q__" target="_blank" rel="noopener">Chỉ đường</a>
      <button class="btn btn-b" id="addCalBtn" type="button">Thêm vào lịch</button>
    </div>
  </section>
  <section class="block" id="album">
    <p class="sec-label reveal">Khoảnh khắc</p>
    <h2 class="sec-title reveal d1">Album của __NICKNAME__</h2>
    <div class="sec-div reveal d1">__SIGN__</div>
    <div class="album __ALBUM_CLASS__">__ALBUM__</div>
  </section>
  <section class="block" id="rsvp">
    <p class="sec-label reveal">Xác nhận tham dự</p>
    <h2 class="sec-title reveal d1">Gửi lời chúc cho bé</h2>
    <div class="sec-div reveal d1">✦</div>
    <div class="card reveal d2">
      <form id="rsvpForm">
        <div class="field"><label for="f-name">Tên của ông/bà/cô/chú</label><input id="f-name" name="name" type="text" placeholder="VD: Cô Lan" required></div>
        <div class="field-row">
          <div class="field"><label for="f-adult">Số người lớn</label><input id="f-adult" name="adults" type="number" min="0" max="20" value="1" required></div>
          <div class="field"><label for="f-kid">Số trẻ em</label><input id="f-kid" name="kids" type="number" min="0" max="20" value="0"></div>
        </div>
        <div class="field"><label for="f-attend">Tham dự</label><select id="f-attend" name="attend"><option value="Có mặt">Vui lòng có mặt</option><option value="Vắng mặt">Tiếc là vắng mặt</option></select></div>
        <div class="field"><label for="f-wish">Lời chúc cho __NICKNAME__</label><textarea id="f-wish" name="wish" placeholder="Chúc con hay ăn chóng lớn…"></textarea></div>
        <button class="btn btn-a" type="submit" style="width:100%">Gửi lời chúc &amp; xác nhận</button>
      </form>
      <div class="rsvp-ok" id="rsvpOk"><div class="big">__SIGN__</div><p>__RSVP_OK__</p></div>
    </div>
  </section>
  <section class="block" id="loi-chuc">
    <p class="sec-label reveal">Sổ vàng</p>
    <h2 class="sec-title reveal d1">Lời chúc cho __NICKNAME__</h2>
    <div class="sec-div reveal d1">✦</div>
    <div class="wish-list" id="wishList"></div>
  </section>
  <footer id="thanks">
    <svg class="emblem-sm reveal" viewBox="0 0 200 200" aria-hidden="true">__GLYPH_SM__</svg>
    <h2 class="thanks-title reveal d1">Cảm ơn cả nhà!</h2>
    <p class="thanks-text reveal d2">__THANKS__</p>
    <br>
    <a class="closing-brand" href="https://templexa.vn" target="_blank" rel="noopener">Thiệp online · <b>templexa.vn</b></a>
  </footer>
</div>
<button id="musicBtn" class="off" aria-label="Bật/tắt nhạc"><span class="note">🎵</span><span class="eq">🎶</span></button>
<audio id="bgMusic" src="assets/nhac-nen.mp3" loop preload="none"></audio>
<script>
(function () {
  "use strict";
__SHARED_JS__
})();
</script>
</body>
</html>
"""

EFFECT_PETAL = """(function petals() {
    if (reduceMotion) return;
    var cv = document.getElementById('fxCanvas'), ctx = cv.getContext('2d');
    var W, H, items = [];
    function resize() { W = cv.width = innerWidth; H = cv.height = innerHeight; }
    resize(); addEventListener('resize', resize);
    var cols = ['#F3C6D3', '#FFFFFF', '#E8A9BC', '#F9E2EA'];
    function spawn(init) {
      return { x: Math.random() * W, y: init ? Math.random() * H : -20,
        r: 4 + Math.random() * 7, v: .5 + Math.random() * 1.1,
        sway: Math.random() * 6.28, swayV: .01 + Math.random() * .02,
        rot: Math.random() * 6.28, rotV: (Math.random() - .5) * .05,
        c: cols[(Math.random() * cols.length) | 0] };
    }
    for (var i = 0; i < 26; i++) items.push(spawn(true));
    (function loop() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        it.y += it.v; it.sway += it.swayV; it.rot += it.rotV;
        if (it.y > H + 24) { items[i] = spawn(false); continue; }
        var x = it.x + Math.sin(it.sway) * 34;
        ctx.save(); ctx.translate(x, it.y); ctx.rotate(it.rot);
        ctx.fillStyle = it.c; ctx.globalAlpha = .85;
        ctx.beginPath(); ctx.ellipse(0, 0, it.r, it.r * .62, 0, 0, 7); ctx.fill();
        ctx.restore(); ctx.globalAlpha = 1;
      }
      requestAnimationFrame(loop);
    })();
  })();"""

EFFECT_FEATHER = """(function feathers() {
    if (reduceMotion) return;
    var cv = document.getElementById('fxCanvas'), ctx = cv.getContext('2d');
    var W, H, items = [];
    function resize() { W = cv.width = innerWidth; H = cv.height = innerHeight; }
    resize(); addEventListener('resize', resize);
    function spawn(init) {
      return { x: Math.random() * W, y: init ? Math.random() * H : -30,
        s: 10 + Math.random() * 14, v: .3 + Math.random() * .6,
        sway: Math.random() * 6.28, swayV: .008 + Math.random() * .014,
        rot: Math.random() * 6.28, rotV: (Math.random() - .5) * .02, a: .35 + Math.random() * .4 };
    }
    for (var i = 0; i < 14; i++) items.push(spawn(true));
    (function loop() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        it.y += it.v; it.sway += it.swayV; it.rot += it.rotV;
        if (it.y > H + 34) { items[i] = spawn(false); continue; }
        var x = it.x + Math.sin(it.sway) * 44;
        ctx.save(); ctx.translate(x, it.y); ctx.rotate(it.rot); ctx.globalAlpha = it.a;
        ctx.strokeStyle = '#C98A7D'; ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.moveTo(0, -it.s); ctx.quadraticCurveTo(it.s * .5, 0, 0, it.s); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, -it.s);
        for (var k = 0; k <= 6; k++) { var t = -it.s + (k / 6) * 2 * it.s; ctx.moveTo(0, t); ctx.lineTo(it.s * .42 * Math.sin(k), t); }
        ctx.stroke(); ctx.restore(); ctx.globalAlpha = 1;
      }
      requestAnimationFrame(loop);
    })();
  })();"""

EFFECT_METEOR = """(function meteors() {
    if (reduceMotion) return;
    var cv = document.getElementById('fxCanvas'), ctx = cv.getContext('2d');
    var W, H, stars = [], shots = [];
    function resize() { W = cv.width = innerWidth; H = cv.height = innerHeight; }
    resize(); addEventListener('resize', resize);
    for (var i = 0; i < 90; i++) stars.push({ x: Math.random() * W, y: Math.random() * H * .8, r: Math.random() * 1.6 + .4, tw: Math.random() * 6.28 });
    function fire() {
      shots.push({ x: Math.random() * W * .8 + W * .1, y: -20, vx: -(4 + Math.random() * 4), vy: 3 + Math.random() * 3, life: 1 });
      setTimeout(fire, 2200 + Math.random() * 4200);
    }
    setTimeout(fire, 1200);
    (function loop() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < stars.length; i++) {
        var s = stars[i]; s.tw += .04;
        ctx.fillStyle = 'rgba(234,217,168,' + (.35 + .35 * Math.sin(s.tw)).toFixed(3) + ')';
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 7); ctx.fill();
      }
      for (var j = shots.length - 1; j >= 0; j--) {
        var m = shots[j];
        m.x += m.vx; m.y += m.vy; m.life -= .012;
        if (m.life <= 0 || m.y > H + 60) { shots.splice(j, 1); continue; }
        var g = ctx.createLinearGradient(m.x, m.y, m.x - m.vx * 12, m.y - m.vy * 12);
        g.addColorStop(0, 'rgba(255,246,232,' + (m.life * .95).toFixed(3) + ')');
        g.addColorStop(1, 'rgba(201,162,75,0)');
        ctx.strokeStyle = g; ctx.lineWidth = 2.2; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(m.x, m.y); ctx.lineTo(m.x - m.vx * 12, m.y - m.vy * 12); ctx.stroke();
      }
      requestAnimationFrame(loop);
    })();
  })();"""

EFFECT_ARROW = """(function arrows() {
    if (reduceMotion) return;
    var cv = document.getElementById('fxCanvas'), ctx = cv.getContext('2d');
    var W, H, items = [];
    function resize() { W = cv.width = innerWidth; H = cv.height = innerHeight; }
    resize(); addEventListener('resize', resize);
    function spawn() {
      var y = Math.random() * H * .7 + H * .05;
      return { x: -60, y: y, ex: W + 60, ey: y - 120 - Math.random() * 160,
        t: 0, v: .006 + Math.random() * .008, trail: [] };
    }
    items.push(spawn()); setTimeout(function () { items.push(spawn()); }, 1800);
    (function loop() {
      ctx.clearRect(0, 0, W, H);
      for (var i = items.length - 1; i >= 0; i--) {
        var it = items[i];
        it.t += it.v;
        if (it.t >= 1) { items[i] = spawn(); continue; }
        var x = it.x + (it.ex - it.x) * it.t, y = it.y + (it.ey - it.y) * it.t - Math.sin(it.t * 3.14) * 60;
        it.trail.push({ x: x, y: y }); if (it.trail.length > 22) it.trail.shift();
        for (var k = 1; k < it.trail.length; k++) {
          var a = it.trail[k - 1], b = it.trail[k];
          ctx.strokeStyle = 'rgba(217,164,65,' + (k / it.trail.length * .7).toFixed(3) + ')';
          ctx.lineWidth = 2.4; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
        var ang = Math.atan2(it.ey - it.y, it.ex - it.x);
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
        ctx.fillStyle = '#C1502E';
        ctx.beginPath(); ctx.moveTo(14, 0); ctx.lineTo(-4, -7); ctx.lineTo(-4, 7); ctx.closePath(); ctx.fill();
        ctx.restore();
      }
      requestAnimationFrame(loop);
    })();
  })();"""

def star_svg(points, lines, accent, text_dark):
    s = ""
    for a, b in lines:
        x1, y1, _, _, _ = points[a]; x2, y2, _, _, _ = points[b]
        s += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5" opacity=".8"/>' % (x1, y1, x2, y2, accent)
    for i, (x, y, r, d, label) in enumerate(points):
        s += '<circle class="cstar" cx="%d" cy="%d" r="%s" fill="%s" style="animation-delay:%ss"/>' % (x, y, r, accent if i % 2 == 0 else '#E8632B' if accent == '#C9A24B' else accent, d)
        if label:
            s += '<text x="%d" y="%d" fill="%s" font-size="13" font-family="Nunito,sans-serif">%s</text>' % (x + 6, y - 10, text_dark, label)
    return s

T312 = dict(
    id=312, slug='gen_312_thoi-noi-xu-nu-vuon-hoa-tinh-khoi',
    title='Thôi Nôi Bé Hoa — Cung Xử Nữ',
    desc='Thiệp mời thôi nôi online cung Xử Nữ phong cách vườn hoa: cánh hoa rơi, khung lá sage và biểu tượng ♍ trừu tượng.',
    og_title='Bé Hoa tròn 1 tuổi — Thiệp mời thôi nôi cung Xử Nữ',
    og_desc='Thứ Sáu 10.09.2027 · Mời cả nhà đến chung vui thôi nôi của bé Hoa.',
    theme='#FAF7EF',
    fonts='https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Nunito:wght@400;600;700;800&family=Patrick+Hand&display=swap',
    font_head="'Playfair Display', Georgia, serif",
    root_vars="""
  --bg: #FAF7EF;
  --ink: #33402A; --ink-l: #7A8A6D;
  --accent: #7BA05B; --accent-d: #4A6B3A; --accent2: #C9A24B;
  --card-bg: #FFFFFF; --card-border: rgba(123,160,91,.35);
  --frame-bg: rgba(255,255,255,.94); --frame-border: rgba(123,160,91,.45);
  --hero-fade: linear-gradient(180deg, rgba(250,247,239,.1) 0%, rgba(250,247,239,0) 30%, rgba(250,247,239,.4) 70%, #FAF7EF 100%);
  --env-bg: radial-gradient(ellipse at 50% 30%, rgba(123,160,91,.18) 0%, rgba(123,160,91,0) 55%), linear-gradient(180deg, #FDFCF7 0%, #FAF7EF 60%, #EFF3E4 100%);
  --btn-bg: linear-gradient(135deg, #7BA05B, #4A6B3A); --btn-shadow: 0 10px 26px rgba(123,160,91,.45);
  --btn2-bg: linear-gradient(135deg, #C9A24B, #A8822F); --btn2-shadow: 0 10px 26px rgba(201,162,75,.45);
  --parent-bg: linear-gradient(180deg, #FFFFFF, #F2F6EA);
  --input-border: rgba(123,160,91,.35);
  --music-bg: rgba(255,255,255,.95);
  --shadow: 0 14px 30px rgba(90,120,70,.14), 0 2px 8px rgba(90,120,70,.08);""",
    extra_css="""
.hero-photo img { object-position: center 28%; }
.leaf-corner { position: absolute; width: 74px; opacity: .5; }
.album-strip { display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; padding: 6px 4px 16px; margin: 0 -20px; padding-left: 20px; padding-right: 20px; }
.album-strip figure { flex: 0 0 72%; scroll-snap-align: center; border-radius: 18px; overflow: hidden; border: 1px solid var(--card-border); box-shadow: var(--shadow); background: #fff; padding: 8px 8px 0; }
.album-strip img { width: 100%; height: 220px; object-fit: cover; border-radius: 12px; }
.album-strip figcaption { text-align: center; font-family: var(--font-hand); font-size: 1.2rem; color: var(--accent-d); padding: 10px 6px 14px; }""",
    glyph=["M50 82 C60 56, 86 50, 96 70 L96 152",
           "M96 70 C106 50, 132 50, 142 70 L142 152",
           "M142 70 C152 58, 167 63, 164 82 C161 102, 134 114, 121 134"],
    glyph_sm=True,
    effect=EFFECT_PETAL,
    sign='♍', cung='Xử Nữ', nguyento='Đất · Tỉ mỉ',
    nickname='Bé Hoa', nickname_cap='Bé Hoa',
    hoten='Đỗ Ngọc Diệp', ngaysinh='10.09.2026', am_sinh='25/7 Bính Ngọ',
    thu_tiec='Thứ Sáu', ngaytiec='10.09.2027', am_tiec='Nhằm ngày 06 tháng 8 năm Đinh Mùi', gio='09:00 – 11:00',
    bo='Đỗ Mạnh Hùng', me='Lê Thị Hồng',
    noitc='Vườn hoa Đà Lạt — 12 Trần Hưng Đạo, Đà Lạt',
    maps_q='V%C6%B0%E1%BB%9Dn%20hoa%20%C4%90%C3%A0%20L%E1%BA%A1t%2012%20Tr%E1%BA%A7n%20H%C6%B0ng%20%C4%90%E1%BA%A1o',
    dress='Tông xanh lá / trắng nhẹ nhàng',
    hero_alt='Bé Hoa giữa vườn hoa', hero_kicker='Thiệp mời thôi nôi', hero_nick='ở nhà gọi là Bé Hoa',
    env_kicker='Cung Xử Nữ · Nguyên tố Đất', env_title='Bé Hoa tròn 1 tuổi', env_sub='Mời cả nhà dạo vườn hoa cùng con', env_sign='♍ Virgo ♍',
    constel=star_svg([(70,150,4,0,'Spica'),(130,108,6,.5,''),(200,118,4.5,1,''),(258,66,7,1.5,''),(286,122,3.5,2,'')],
                     [(0,1),(1,2),(2,3),(3,4)], '#7BA05B', '#7A8A6D'),
    constel_note='Ngôi sao Spica sáng nhất — như đôi mắt trong veo của con',
    range='23/8 – 22/9', tinh_cach='Tỉ mỉ, dịu dàng, yêu thiên nhiên',
    invite_hand='Một năm con nở rộ như đóa hoa trong vườn,',
    invite_text='Cả nhà mình trân trọng kính mời ông bà, cô chú, anh chị đến dự tiệc thôi nôi tròn 1 tuổi của bé Hoa. Sự hiện diện của cả nhà là nắng ấm cho khu vườn nhỏ của con.',
    album_class='album-strip',
    album=[('assets/bia-be.webp','center 25%','Vườn hoa của con'),('assets/bia-be.webp','center 55%','Nụ cười tinh khôi'),('assets/bia-be.webp','center 12%','Sớm mai trong vườn'),('assets/bia-be.webp','center 80%','Hương hoa tuổi mới')],
    countdown='2027-09-10T09:00:00+07:00',
    ics_start='20270910T020000Z', ics_end='20270910T040000Z',
    ics_summary='Thôi nôi 1 tuổi bé Hoa (Xử Nữ)',
    ics_loc='Vườn hoa Đà Lạt\\\\, 12 Trần Hưng Đạo\\\\, Đà Lạt',
    ics_file='thoi-noi-be-hoa.ics',
    wish_key='wish_312', wish_default='Chúc mừng thôi nôi bé Hoa!',
    wish_seed='[{ name: \'Bà ngoại\', wish: \'Chúc Hoa hay ăn chóng lớn, ngoan ngoãn nghe lời bố mẹ!\' }, { name: \'Cô Lan\', wish: \'Chúc mừng bé Hoa tròn 1 tuổi, tuổi mới rực rỡ như vườn hoa!\' }, { name: \'Chú Minh\', wish: \'Chúc con một đời an yên, mau ăn chóng lớn nhé!\' }]',
    rsvp_ok='Cảm ơn cả nhà! Hẹn gặp giữa vườn hoa thơm nhé!',
    thanks='Gia đình bé Hoa hẹn gặp ông bà, cô chú<br>giữa vườn hoa tinh khôi đầy nắng.',
    catalog_name='Thôi Nôi Xử Nữ — Khu Vườn Tinh Khôi',
    catalog_desc='Mẫu thiệp thôi nôi cung Xử Nữ: vườn hoa sage, cánh hoa rơi, biểu tượng ♍ trừu tượng, chòm sao, đếm ngược, bản đồ, RSVP và sổ lời chúc.',
)

T313 = dict(
    id=313, slug='gen_313_thoi-noi-thien-binh-nhip-can-bang',
    title='Thôi Nôi Bé Cân — Cung Thiên Bình',
    desc='Thiệp mời thôi nôi online cung Thiên Bình phong cách tối giản: lông vũ bay, khung viền mảnh và biểu tượng ♎ trừu tượng.',
    og_title='Bé Cân tròn 1 tuổi — Thiệp mời thôi nôi cung Thiên Bình',
    og_desc='Thứ Ba 12.10.2027 · Mời cả nhà đến chung vui thôi nôi của bé Cân.',
    theme='#F7EDE8',
    fonts='https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Nunito:wght@400;600;700;800&family=Patrick+Hand&display=swap',
    font_head="'Cormorant Garamond', Georgia, serif",
    root_vars="""
  --bg: #F7EDE8;
  --ink: #4A3F36; --ink-l: #9A8A7C;
  --accent: #C98A7D; --accent-d: #A9685C; --accent2: #C9A24B;
  --card-bg: #FFFDFB; --card-border: rgba(201,138,125,.35);
  --frame-bg: rgba(255,253,251,.94); --frame-border: rgba(201,138,125,.5);
  --hero-fade: linear-gradient(180deg, rgba(247,237,232,.1) 0%, rgba(247,237,232,0) 30%, rgba(247,237,232,.4) 70%, #F7EDE8 100%);
  --env-bg: radial-gradient(ellipse at 50% 30%, rgba(201,138,125,.16) 0%, rgba(201,138,125,0) 55%), linear-gradient(180deg, #FDF8F4 0%, #F7EDE8 60%, #F3E2DA 100%);
  --btn-bg: linear-gradient(135deg, #C98A7D, #A9685C); --btn-shadow: 0 10px 26px rgba(201,138,125,.45);
  --btn2-bg: linear-gradient(135deg, #C9A24B, #A8822F); --btn2-shadow: 0 10px 26px rgba(201,162,75,.45);
  --parent-bg: linear-gradient(180deg, #FFFDFB, #F9ECE6);
  --input-border: rgba(201,138,125,.35);
  --music-bg: rgba(255,253,251,.95);
  --shadow: 0 14px 30px rgba(170,120,105,.14), 0 2px 8px rgba(170,120,105,.08);""",
    extra_css="""
.hero-frame { border-width: 1px; outline: 1px solid var(--card-border); outline-offset: 6px; }
.card { outline: 1px solid var(--card-border); outline-offset: 5px; }
.scale-anim { width: 120px; margin: 6px auto 0; transform-origin: top center; animation: tilt 5s ease-in-out infinite; }
@keyframes tilt { 0%,100% { transform: rotate(-4deg);} 50% { transform: rotate(4deg);} }
.hero-photo img { object-position: center 30%; }""",
    glyph=["M62 78 A38 38 0 0 1 138 78",
           "M100 78 L100 112",
           "M56 112 H144",
           "M56 146 H144"],
    glyph_sm=True,
    effect=EFFECT_FEATHER,
    sign='♎', cung='Thiên Bình', nguyento='Khí · Hài hòa',
    nickname='Bé Cân', nickname_cap='Bé Cân',
    hoten='Vũ Thiên An', ngaysinh='12.10.2026', am_sinh='27/8 Bính Ngọ',
    thu_tiec='Thứ Ba', ngaytiec='12.10.2027', am_tiec='Nhằm ngày 08 tháng 9 năm Đinh Mùi', gio='10:30 – 12:30',
    bo='Vũ Đình Phúc', me='Trần Ngọc Diệp',
    noitc='Cafe sân vườn Cân Bằng — 36 Hồ Tùng Mậu, Hà Nội',
    maps_q='36%20H%E1%BB%93%20T%C3%B9ng%20M%E1%BA%ADu%20H%C3%A0%20N%E1%BB%99i',
    dress='Tông pastel nhẹ nhàng',
    hero_alt='Bé Cân an nhiên', hero_kicker='Thiệp mời thôi nôi', hero_nick='ở nhà gọi là Bé Cân',
    env_kicker='Cung Thiên Bình · Nguyên tố Khí', env_title='Bé Cân tròn 1 tuổi', env_sub='Mời cả nhà cùng giữ nhịp cân bằng', env_sign='♎ Libra ♎',
    constel=star_svg([(80,140,4,0,'Zubenelgenubi'),(140,100,6,.5,''),(210,110,4.5,1,''),(262,64,7,1.5,''),(288,120,3.5,2,'')],
                     [(0,1),(1,2),(2,3),(3,4)], '#C98A7D', '#9A8A7C'),
    constel_note='Ngôi sao Zubenelgenubi — cán cân vàng của bầu trời',
    range='23/9 – 22/10', tinh_cach='Hài hòa, dịu dàng, yêu cái đẹp',
    invite_hand='Một năm con giữ cho nhà mình luôn cân bằng,',
    invite_text='Cả nhà mình trân trọng kính mời ông bà, cô chú, anh chị đến dự tiệc thôi nôi tròn 1 tuổi của bé Cân. Sự hiện diện của cả nhà làm niềm vui thêm trọn vẹn.',
    album_class='',
    album=[('assets/bia-be.webp','center 25%','An nhiên tuổi mới'),('assets/bia-be.webp','center 55%','Nụ cười hiền hòa'),('assets/bia-be.webp','center 12%','Sớm mai dịu dàng'),('assets/bia-be.webp','center 80%','Cân bằng yêu thương')],
    countdown='2027-10-12T10:30:00+07:00',
    ics_start='20271012T033000Z', ics_end='20271012T053000Z',
    ics_summary='Thôi nôi 1 tuổi bé Cân (Thiên Bình)',
    ics_loc='Cafe sân vườn Cân Bằng\\\\, 36 Hồ Tùng Mậu\\\\, Hà Nội',
    ics_file='thoi-noi-be-can.ics',
    wish_key='wish_313', wish_default='Chúc mừng thôi nôi bé Cân!',
    wish_seed='[{ name: \'Bà ngoại\', wish: \'Chúc Cân hay ăn chóng lớn, ngoan ngoãn nghe lời bố mẹ!\' }, { name: \'Cô Lan\', wish: \'Chúc mừng bé Cân tròn 1 tuổi, tuổi mới thật an yên!\' }, { name: \'Chú Minh\', wish: \'Chúc con một đời an yên, mau ăn chóng lớn nhé!\' }]',
    rsvp_ok='Cảm ơn cả nhà! Hẹn gặp trong không gian an yên nhé!',
    thanks='Gia đình bé Cân hẹn gặp ông bà, cô chú<br>trong buổi tiệc đầy ắp yêu thương.',
    catalog_name='Thôi Nôi Thiên Bình — Nhịp Cân Bằng',
    catalog_desc='Mẫu thiệp thôi nôi cung Thiên Bình: tối giản blush, lông vũ bay, biểu tượng ♎ trừu tượng, chòm sao, đếm ngược, bản đồ, RSVP và sổ lời chúc.',
)

T314 = dict(
    id=314, slug='gen_314_thoi-noi-bo-cap-huyen-bi',
    title='Thôi Nôi Bé Sao — Cung Bọ Cạp',
    desc='Thiệp mời thôi nôi online cung Bọ Cạp: trời sao huyền bí, sao băng và biểu tượng ♏ trừu tượng phát sáng.',
    og_title='Bé Sao tròn 1 tuổi — Thiệp mời thôi nôi cung Bọ Cạp',
    og_desc='Thứ Sáu 05.11.2027 · Mời cả nhà đến chung vui thôi nôi của bé Sao.',
    theme='#0E2E33',
    fonts='https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Nunito:wght@400;600;700;800&family=Patrick+Hand&display=swap',
    font_head="'Playfair Display', Georgia, serif",
    root_vars="""
  --bg: linear-gradient(180deg, #123A41 0%, #0E2E33 45%, #0A2226 100%);
  --ink: #F5EEDC; --ink-l: #B9C4B4;
  --accent: #C9A24B; --accent-d: #EAD9A8; --accent2: #E8632B;
  --card-bg: rgba(245,238,220,.06); --card-border: rgba(201,162,75,.4);
  --frame-bg: rgba(18,58,65,.88); --frame-border: rgba(201,162,75,.55);
  --hero-fade: linear-gradient(180deg, rgba(14,46,51,.25) 0%, rgba(14,46,51,0) 30%, rgba(14,46,51,.45) 70%, #0E2E33 100%);
  --env-bg: radial-gradient(ellipse at 50% 28%, rgba(201,162,75,.25) 0%, rgba(201,162,75,0) 55%), linear-gradient(180deg, #16444B 0%, #0E2E33 65%);
  --btn-bg: linear-gradient(135deg, #C9A24B, #A8822F); --btn-shadow: 0 10px 26px rgba(201,162,75,.5);
  --btn2-bg: linear-gradient(135deg, #E8632B, #B84A1F); --btn2-shadow: 0 10px 26px rgba(232,99,43,.5);
  --parent-bg: rgba(201,162,75,.08);
  --input-border: rgba(201,162,75,.4);
  --music-bg: rgba(18,58,65,.92);
  --shadow: 0 14px 34px rgba(0,0,0,.4), 0 2px 8px rgba(0,0,0,.3);""",
    extra_css="""
.env-title, .hero-name, .sec-title, .thanks-title { color: #FFF6E3; text-shadow: 0 2px 18px rgba(201,162,75,.35); }
.glyph-emblem path { filter: drop-shadow(0 0 10px rgba(201,162,75,.8)); }
.hero-photo img { object-position: center 30%; }""",
    glyph=["M50 82 C60 56, 86 50, 96 70 L96 152",
           "M96 70 C106 50, 132 50, 142 70 L142 140",
           "M142 140 C148 156, 163 158, 169 148 L182 130",
           "M182 130 l-15 3 M182 130 l-5 14"],
    glyph_sm=True,
    effect=EFFECT_METEOR,
    sign='♏', cung='Bọ Cạp', nguyento='Nước · Sâu sắc',
    nickname='Bé Sao', nickname_cap='Bé Sao',
    hoten='Trần Đăng Khoa', ngaysinh='05.11.2026', am_sinh='22/9 Bính Ngọ',
    thu_tiec='Thứ Sáu', ngaytiec='05.11.2027', am_tiec='Nhằm ngày 03 tháng 10 năm Đinh Mùi', gio='17:00 – 19:30',
    bo='Trần Văn Dũng', me='Phạm Thu Hằng',
    noitc='Rooftop Ngắm Sao — 88 Lý Thường Kiệt, Huế',
    maps_q='88%20L%C3%BD%20Th%C6%B0%E1%BB%9Dng%20Ki%E1%BB%87t%20Hu%E1%BA%BF',
    dress='Tông tối sang trọng, điểm xuyết vàng',
    hero_alt='Bé Sao ngắm trời sao', hero_kicker='Thiệp mời thôi nôi', hero_nick='ở nhà gọi là Bé Sao',
    env_kicker='Cung Bọ Cạp · Nguyên tố Nước', env_title='Bé Sao tròn 1 tuổi', env_sub='Mời cả nhà cùng ngắm sao băng', env_sign='♏ Scorpio ♏',
    constel=star_svg([(70,150,4,0,'Antares'),(128,106,6,.5,''),(198,116,4.5,1,''),(256,64,8,1.5,''),(288,124,3.5,2,'')],
                     [(0,1),(1,2),(2,3),(3,4)], '#C9A24B', '#B9C4B4'),
    constel_note='Ngôi sao Antares đỏ rực — trái tim của Bọ Cạp',
    range='23/10 – 21/11', tinh_cach='Sâu sắc, mạnh mẽ, đầy cuốn hút',
    invite_hand='Một năm con như ngôi sao sáng giữa trời đêm,',
    invite_text='Cả nhà mình trân trọng kính mời ông bà, cô chú, anh chị đến dự tiệc thôi nôi tròn 1 tuổi của bé Sao. Cùng nhau ngắm sao băng và gửi điều ước cho con nhé.',
    album_class='',
    album=[('assets/bia-be.webp','center 25%','Đêm sao của con'),('assets/bia-be.webp','center 55%','Ánh mắt lấp lánh'),('assets/bia-be.webp','center 12%','Ước nguyện tuổi mới'),('assets/bia-be.webp','center 80%','Sao băng may mắn')],
    countdown='2027-11-05T17:00:00+07:00',
    ics_start='20271105T100000Z', ics_end='20271105T123000Z',
    ics_summary='Thôi nôi 1 tuổi bé Sao (Bọ Cạp)',
    ics_loc='Rooftop Ngắm Sao\\\\, 88 Lý Thường Kiệt\\\\, Huế',
    ics_file='thoi-noi-be-sao.ics',
    wish_key='wish_314', wish_default='Chúc mừng thôi nôi bé Sao!',
    wish_seed='[{ name: \'Bà ngoại\', wish: \'Chúc Sao hay ăn chóng lớn, ngoan ngoãn nghe lời bố mẹ!\' }, { name: \'Cô Lan\', wish: \'Chúc mừng bé Sao tròn 1 tuổi, tuổi mới tỏa sáng như sao!\' }, { name: \'Chú Minh\', wish: \'Chúc con một đời an yên, mau ăn chóng lớn nhé!\' }]',
    rsvp_ok='Cảm ơn cả nhà! Hẹn gặp dưới bầu trời đầy sao nhé!',
    thanks='Gia đình bé Sao hẹn gặp ông bà, cô chú<br>dưới bầu trời sao huyền bí.',
    catalog_name='Thôi Nôi Bọ Cạp — Huyền Bí',
    catalog_desc='Mẫu thiệp thôi nôi cung Bọ Cạp: trời sao teal huyền bí, sao băng, biểu tượng ♏ phát sáng, chòm sao Antares, đếm ngược, bản đồ, RSVP và sổ lời chúc.',
)

T315 = dict(
    id=315, slug='gen_315_thoi-noi-nhan-ma-mui-ten-bay',
    title='Thôi Nôi Bé Tít — Cung Nhân Mã',
    desc='Thiệp mời thôi nôi online cung Nhân Mã: mũi tên vàng bay, đường chéo năng động và biểu tượng ♐ trừu tượng.',
    og_title='Bé Tít tròn 1 tuổi — Thiệp mời thôi nôi cung Nhân Mã',
    og_desc='Thứ Sáu 10.12.2027 · Mời cả nhà đến chung vui thôi nôi của bé Tít.',
    theme='#EAF4FB',
    fonts='https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Nunito:wght@400;600;700;800&family=Patrick+Hand&display=swap',
    font_head="'Playfair Display', Georgia, serif",
    root_vars="""
  --bg: linear-gradient(180deg, #EAF4FB 0%, #F4F9FE 50%, #EAF4FB 100%);
  --ink: #2E3A44; --ink-l: #7A8A96;
  --accent: #D9A441; --accent-d: #B07E22; --accent2: #C1502E;
  --card-bg: #FFFFFF; --card-border: rgba(217,164,65,.4);
  --frame-bg: rgba(255,255,255,.95); --frame-border: rgba(217,164,65,.5);
  --hero-fade: linear-gradient(180deg, rgba(234,244,251,.1) 0%, rgba(234,244,251,0) 30%, rgba(234,244,251,.4) 70%, #EAF4FB 100%);
  --env-bg: radial-gradient(ellipse at 50% 30%, rgba(217,164,65,.2) 0%, rgba(217,164,65,0) 55%), linear-gradient(180deg, #FDFEFF 0%, #EAF4FB 60%, #DCEBF7 100%);
  --btn-bg: linear-gradient(135deg, #C1502E, #9E3B1F); --btn-shadow: 0 10px 26px rgba(193,80,46,.45);
  --btn2-bg: linear-gradient(135deg, #D9A441, #B07E22); --btn2-shadow: 0 10px 26px rgba(217,164,65,.45);
  --parent-bg: linear-gradient(180deg, #FFFFFF, #FDF3E3);
  --input-border: rgba(217,164,65,.4);
  --music-bg: rgba(255,255,255,.95);
  --shadow: 0 14px 30px rgba(90,130,170,.16), 0 2px 8px rgba(90,130,170,.1);""",
    extra_css="""
section.block { padding-top: 60px; }
.sec-div { transform: skewX(-12deg); }
.sec-div::before, .sec-div::after { width: 84px; }
.card { transform: rotate(-.6deg); }
.card:nth-of-type(even) { transform: rotate(.6deg); }
.party-row:nth-child(odd) { transform: rotate(-.5deg); }
.party-row:nth-child(even) { transform: rotate(.5deg); }
.hero-photo img { object-position: center 32%; }
.arrow-div { display: flex; align-items: center; gap: 0; margin: 0 auto 22px; max-width: 300px; }
.arrow-div .line { flex: 1; height: 2px; background: linear-gradient(90deg, transparent, var(--accent)); }
.arrow-div .head { width: 0; height: 0; border-left: 12px solid var(--accent2); border-top: 7px solid transparent; border-bottom: 7px solid transparent; animation: nudge 1.8s ease-in-out infinite; }
@keyframes nudge { 0%,100% { transform: translateX(0);} 50% { transform: translateX(10px);} }""",
    glyph=["M62 142 L142 62",
           "M142 62 L116 66 M142 62 L138 88",
           "M94 110 L124 140"],
    glyph_sm=True,
    effect=EFFECT_ARROW,
    sign='♐', cung='Nhân Mã', nguyento='Lửa · Tự do',
    nickname='Bé Tít', nickname_cap='Bé Tít',
    hoten='Lê Minh Khang', ngaysinh='10.12.2026', am_sinh='27/10 Bính Ngọ',
    thu_tiec='Thứ Sáu', ngaytiec='10.12.2027', am_tiec='Nhằm ngày 08 tháng 11 năm Đinh Mùi', gio='09:00 – 11:30',
    bo='Lê Quốc Tuấn', me='Đinh Lý Hoài Thu',
    noitc='Khu dã ngoại Đồi Thông — Tam Đảo, Vĩnh Phúc',
    maps_q='%C4%90%E1%BB%93i%20Th%C3%B4ng%20Tam%20%C4%90%E1%BA%A3o%20V%C4%A9nh%20Ph%C3%BAc',
    dress='Thoải mái, sẵn sàng khám phá',
    hero_alt='Bé Tít trên đồi thông', hero_kicker='Thiệp mời thôi nôi', hero_nick='ở nhà gọi là Bé Tít',
    env_kicker='Cung Nhân Mã · Nguyên tố Lửa', env_title='Bé Tít tròn 1 tuổi', env_sub='Mời cả nhà cùng bắn mũi tên ước nguyện', env_sign='♐ Sagittarius ♐',
    constel=star_svg([(80,140,4,0,'Kaus Australis'),(142,98,6,.5,''),(212,108,4.5,1,''),(264,60,7,1.5,''),(290,118,3.5,2,'')],
                     [(0,1),(1,2),(2,3),(3,4)], '#D9A441', '#7A8A96'),
    constel_note='Mũi tên Kaus Australis — luôn hướng về phía trước',
    range='22/11 – 21/12', tinh_cach='Tự do, lạc quan, thích khám phá',
    invite_hand='Một năm con như mũi tên lao về phía chân trời,',
    invite_text='Cả nhà mình trân trọng kính mời ông bà, cô chú, anh chị đến dự tiệc thôi nôi tròn 1 tuổi của bé Tít. Cùng con ngắm nhìn chân trời mới đầy hứa hẹn nhé.',
    album_class='',
    album=[('assets/bia-be.webp','center 30%','Chân trời tuổi mới'),('assets/bia-be.webp','center 55%','Nụ cười rạng rỡ'),('assets/bia-be.webp','center 12%','Mũi tên ước nguyện'),('assets/bia-be.webp','center 78%','Đồi thông gió lộng')],
    countdown='2027-12-10T09:00:00+07:00',
    ics_start='20271210T020000Z', ics_end='20271210T043000Z',
    ics_summary='Thôi nôi 1 tuổi bé Tít (Nhân Mã)',
    ics_loc='Khu dã ngoại Đồi Thông\\\\, Tam Đảo\\\\, Vĩnh Phúc',
    ics_file='thoi-noi-be-tit.ics',
    wish_key='wish_315', wish_default='Chúc mừng thôi nôi bé Tít!',
    wish_seed='[{ name: \'Bà ngoại\', wish: \'Chúc Tít hay ăn chóng lớn, ngoan ngoãn nghe lời bố mẹ!\' }, { name: \'Cô Lan\', wish: \'Chúc mừng bé Tít tròn 1 tuổi, tuổi mới bay cao bay xa!\' }, { name: \'Chú Minh\', wish: \'Chúc con một đời an yên, mau ăn chóng lớn nhé!\' }]',
    rsvp_ok='Cảm ơn cả nhà! Hẹn gặp trên đồi thông lộng gió nhé!',
    thanks='Gia đình bé Tít hẹn gặp ông bà, cô chú<br>trên đồi thông đầy nắng và gió.',
    catalog_name='Thôi Nôi Nhân Mã — Mũi Tên Bay',
    catalog_desc='Mẫu thiệp thôi nôi cung Nhân Mã: mũi tên vàng bay, bố cục chéo năng động, biểu tượng ♐ trừu tượng, chòm sao, đếm ngược, bản đồ, RSVP và sổ lời chúc.',
)

TEMPLATES = [T312, T313, T314, T315]

def glyph_svg(paths, stroke):
    return ''.join('<path d="%s"/>' % p for p in paths)

def glyph_sm_svg(paths, color):
    return ''.join('<path d="%s" fill="none" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (p, color) for p in paths)

def build_album(items):
    figs = []
    for i, (src, pos, cap) in enumerate(items):
        d = 'd%d' % (i % 3) if i else ''
        figs.append('<figure class="reveal %s"><img src="%s" alt="%s" style="object-position:%s"><figcaption>%s</figcaption></figure>' % (d, src, cap, pos, cap))
    return '\n    '.join(figs)

def render(t):
    h = HTML
    rep = {
        '__TITLE__': t['title'], '__DESC__': t['desc'],
        '__OG_TITLE__': t['og_title'], '__OG_DESC__': t['og_desc'],
        '__THEME__': t['theme'], '__FONTS__': t['fonts'],
        '__FONT_HEAD__': t['font_head'],
        '__ROOT_VARS__': t['root_vars'],
        '__BASE_CSS__': BASE_CSS.replace('__EXTRA_CSS__', t['extra_css']),
        '__GLYPH__': glyph_svg(t['glyph'], None),
        '__GLYPH_SM__': glyph_sm_svg(t['glyph'], '#C9A24B'),
        '__ENV_KICKER__': t['env_kicker'], '__ENV_TITLE__': t['env_title'],
        '__ENV_SUB__': t['env_sub'], '__ENV_SIGN__': t['env_sign'],
        '__HERO_ALT__': t['hero_alt'], '__SIGN__': t['sign'],
        '__HERO_KICKER__': t['hero_kicker'], '__HOTEN__': t['hoten'],
        '__HERO_NICK__': t['hero_nick'], '__NICKNAME__': t['nickname'],
        '__NICKNAME_CAP__': t['nickname_cap'],
        '__THU_TIEC__': t['thu_tiec'], '__NGAYTIEC__': t['ngaytiec'],
        '__GIO__': t['gio'], '__AM_TIEC__': t['am_tiec'],
        '__NGAYSINH__': t['ngaysinh'], '__AM_SINH__': t['am_sinh'],
        '__CUNG__': t['cung'], '__NGUYENTO__': t['nguyento'],
        '__CONSTEL__': t['constel'], '__CONSTEL_NOTE__': t['constel_note'],
        '__RANGE__': t['range'], '__TINH_CACH__': t['tinh_cach'],
        '__INVITE_HAND__': t['invite_hand'], '__INVITE_TEXT__': t['invite_text'],
        '__BO__': t['bo'], '__ME__': t['me'],
        '__NOITC__': t['noitc'], '__MAPS_Q__': t['maps_q'], '__DRESS__': t['dress'],
        '__ALBUM_CLASS__': t['album_class'], '__ALBUM__': build_album(t['album']),
        '__RSVP_OK__': t['rsvp_ok'], '__THANKS__': t['thanks'],
        '__SHARED_JS__': SHARED_JS.replace('__EFFECT__', t['effect'])
            .replace('__COUNTDOWN__', t['countdown'])
            .replace('__ICS_START__', t['ics_start']).replace('__ICS_END__', t['ics_end'])
            .replace('__ICS_SUMMARY__', t['ics_summary']).replace('__ICS_LOC__', t['ics_loc'])
            .replace('__ICS_FILE__', t['ics_file'])
            .replace('__WISH_KEY__', t['wish_key']).replace('__WISH_SEED__', t['wish_seed'])
            .replace('__WISH_DEFAULT__', t['wish_default']),
    }
    for k, v in rep.items():
        h = h.replace(k, v)
    return h

for t in TEMPLATES:
    out = os.path.join(OPS, 'Templexa/products/Invitation/Other', t['slug'], 'index.html')
    open(out, 'w', encoding='utf-8').write(render(t))
    print('wrote', t['slug'], len(render(t)) // 1024, 'KB')
