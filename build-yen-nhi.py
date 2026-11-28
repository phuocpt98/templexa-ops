#!/usr/bin/env python3
"""Thay nội dung thiệp Yến Nhi & Hoàng Tú (2 bên) từ mẫu #184."""
import re, sys

BASE = '/home/hatch/workspace/templexa/ops/Templexa/products/Invitation/Wedding'

PHOTOS = {
    '../../../shared/images/wedding/modern-romantic/couple_1.webp': 'photos/anh_14.webp',
    '../../../shared/images/wedding/modern-romantic/couple_2.webp': 'photos/anh_15.webp',
    '../../../shared/images/wedding/modern-romantic/couple_3.webp': 'photos/anh_10.webp',
    '../../../shared/images/wedding/modern-romantic/couple_4.webp': 'photos/anh_6.webp',
    '../../../shared/images/wedding/modern-romantic/couple_5.webp': 'photos/anh_5.webp',
    '../../../shared/images/wedding/modern-romantic/couple_6.webp': 'photos/anh_1.webp',
    '../../../shared/images/wedding/modern-romantic/couple_7.webp': 'photos/anh_8.webp',
    '../../../shared/images/wedding/modern-romantic/couple_8.webp': 'photos/anh_24.webp',
    '../../../shared/images/wedding/modern-romantic/couple_9.webp': 'photos/anh_28.webp',
    '../../../shared/images/wedding/modern-romantic/couple_10.webp': 'photos/anh_22.webp',
    '../../../shared/images/wedding/modern-romantic/couple_11.webp': 'photos/anh_13.webp',
    '../../../shared/images/wedding/modern-romantic/couple_12.webp': 'photos/anh_27.webp',
    '../../../shared/images/wedding/modern-romantic/couple_13.webp': 'photos/anh_29.webp',
}

SIDES = {
    'nha-gai': dict(
        folder='khach_le-ngoc-yen-nhi-truong-hoang-tu-nha-gai',
        names_amp='Yến Nhi <span class="amp">&amp;</span> Hoàng Tú',
        names_env='Yến Nhi <span style="font-family:var(--font-serif);font-size:0.5em;font-style:italic;color:var(--pink);">&amp;</span> Hoàng Tú',
        names_plain='Yến Nhi & Hoàng Tú',
        invite_hero='Nhà Gái Trân Trọng Kính Mời',
        invite_env='Nhà gái trân trọng kính mời',
        date_dot='2026 . 11 . 27',
        countdown='2026-11-27T09:00:00+07:00',
        cal_month=11, cal_year=2026, cal_day=27,
        cal_event='09:00 — Lễ Vu Quy · 18:00 — Tiệc Cưới',
        section_title='Lễ Vu Quy',
        parents=(('Nhà Gái', 'Ông Lê Quốc Tuấn · Bà Đinh Lý Hoài Thu'),
                 ('Nhà Trai', 'Ông Lương Quốc Thống · Bà Trương Thị Bích Hoa')),
        ceremony=dict(type='Lễ Vu Quy', venue='Tư Gia Nhà Gái',
                      address='1/2/1 Sơn Kỳ, Phường Tân Sơn Nhì, Tp Hồ Chí Minh',
                      dt='09:00 &nbsp;·&nbsp; Thứ Sáu, 27/11/2026 (19/10 Bính Ngọ)',
                      map='https://www.google.com/maps?q=' + '1/2/1+Sơn+Kỳ,+Phường+Tân+Sơn+Nhì,+Tp+Hồ+Chí+Minh'),
        party=dict(type='Tiệc Cưới', venue='Nhà Hàng Diamond Place — Sảnh Sapphire (Tầng Trệt)',
                   address='15A Hồ Văn Huê, Phường Đức Nhuận, Tp Hồ Chí Minh',
                   dt='18:00 &nbsp;·&nbsp; Thứ Sáu, 27/11/2026',
                   map='https://maps.app.goo.gl/WfiJDB199q62uSXh8'),
    ),
    'nha-trai': dict(
        folder='khach_le-ngoc-yen-nhi-truong-hoang-tu-nha-trai',
        names_amp='Hoàng Tú <span class="amp">&amp;</span> Yến Nhi',
        names_env='Hoàng Tú <span style="font-family:var(--font-serif);font-size:0.5em;font-style:italic;color:var(--pink);">&amp;</span> Yến Nhi',
        names_plain='Hoàng Tú & Yến Nhi',
        invite_hero='Nhà Trai Trân Trọng Kính Mời',
        invite_env='Nhà trai trân trọng kính mời',
        date_dot='2026 . 11 . 29',
        countdown='2026-11-29T09:30:00+07:00',
        cal_month=11, cal_year=2026, cal_day=29,
        cal_event='09:30 — Lễ Thành Hôn · 18:00 — Tiệc Cưới',
        section_title='Lễ Thành Hôn',
        parents=(('Nhà Trai', 'Ông Lương Quốc Thống · Bà Trương Thị Bích Hoa'),
                 ('Nhà Gái', 'Ông Lê Quốc Tuấn · Bà Đinh Lý Hoài Thu')),
        ceremony=dict(type='Lễ Thành Hôn', venue='Tư Gia Nhà Trai',
                      address='Kề 118/17 Minh Mạng, Phường Đô Vinh, Tp Khánh Hoà',
                      dt='09:30 &nbsp;·&nbsp; Chủ Nhật, 29/11/2026 (21/10 Bính Ngọ)',
                      map='https://www.google.com/maps?q=' + '118/17+Minh+Mạng,+Phường+Đô+Vinh,+Tp+Phan+Rang+Tháp+Chàm'),
        party=dict(type='Tiệc Cưới', venue='Nhà Hàng Hera Palace — Sảnh Golden',
                   address='304 Hoàng Diệu, Phường Phủ Hà, Tp Khánh Hoà',
                   dt='18:00 &nbsp;·&nbsp; Chủ Nhật, 29/11/2026',
                   map='https://www.google.com/maps?q=' + '304+Hoàng+Diệu,+Phường+Phủ+Hà,+Tp+Phan+Rang+Tháp+Chàm'),
    ),
}

EVENT_CARD = '''
        <div class="event-card reveal d2">
            <i data-lucide="heart" class="event-icon"></i>
            <p class="event-type">%(type)s</p>
            <p class="event-venue font-serif">%(venue)s</p>
            <p class="event-address">%(address)s</p>
            <p class="event-datetime">%(dt)s</p>
            <a href="%(map)s" target="_blank" rel="noopener" class="btn-map">
                <i data-lucide="map-pin"></i> Xem đường đi
            </a>
        </div>'''

PARENTS_BLOCK = '''
    <!-- ===== PARENTS ===== -->
    <div class="parents-block reveal">
        <p class="parents-row"><span class="parents-side">%(s1)s:</span> %(p1)s</p>
        <p class="parents-row"><span class="parents-side">%(s2)s:</span> %(p2)s</p>
    </div>'''

PARENTS_CSS = '''
        /* ========== PARENTS ========== */
        .parents-block { text-align: center; padding: 1.2rem 1.5rem 0.4rem; }
        .parents-row { font-family: var(--font-serif); font-size: 1.02rem; color: var(--text); margin: 0.25rem 0; }
        .parents-side { color: var(--pink); font-size: 0.82rem; letter-spacing: 0.12em; text-transform: uppercase; font-family: var(--font-body); margin-right: 0.4rem; }
        /* ========== GIFT QR ========== */
        .gift-qr img { width: 210px; margin: 0 auto; border-radius: 12px; box-shadow: 0 6px 24px var(--shadow-med); background: #fff; padding: 8px; }
        .gift-bank { font-family: var(--font-body); font-weight: 600; font-size: 0.95rem; margin-top: 0.7rem; color: var(--text); }
        .gift-holder { font-size: 0.8rem; letter-spacing: 0.08em; color: var(--text-light); margin-top: 0.15rem; }'''

def build(side):
    s = SIDES[side]
    p = f'{BASE}/{s["folder"]}/code.html'
    h = open(p, encoding='utf-8').read()
    n0 = len(h)

    # --- head ---
    h = h.replace('<title>Wedding Invitation - Minh &amp; Ngọc</title>',
                  f'<title>Thiệp Cưới {s["names_plain"]}</title>')
    h = h.replace('<meta name="description" content="Thiệp mời đám cưới Minh & Ngọc - Modern Romantic">',
                  f'<meta name="description" content="Thiệp cưới online {s["names_plain"]} — {s["date_dot"]}">')
    h = h.replace('<meta name="viewport" content="width=device-width, initial-scale=1.0">',
                  '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <meta name="robots" content="noindex, nofollow">')

    # --- photos ---
    for old, new in PHOTOS.items():
        h = h.replace(old, new)
    # thankyou-bg dùng couple_12 đã map sang anh_27; đổi riêng sang anh_31
    h = h.replace('<div class="thankyou-bg"><img src="photos/anh_27.webp"',
                  '<div class="thankyou-bg"><img src="photos/anh_31.webp"')
    # cal-bg dùng couple_1 -> anh_14 giữ nguyên (đẹp)

    # --- names / dates ---
    h = h.replace('Minh <span class="amp">&amp;</span> Ngọc', s['names_amp'])
    h = h.replace('Minh <span style="font-family:var(--font-serif);font-size:0.5em;font-style:italic;color:var(--pink);">&amp;</span> Ngọc', s['names_env'])
    h = h.replace('Minh &amp; Ngọc', s['names_plain'].replace('&', '&amp;'))
    h = h.replace('alt="Minh & Ngọc"', f'alt="{s["names_plain"]}"')
    h = h.replace('2025 . 05 . 20', s['date_dot'])
    h = h.replace('Nhà Trai Trân Trọng Kính Mời', s['invite_hero'])
    h = h.replace('Nhà trai trân trọng kính mời', s['invite_env'])

    # --- parents block + css ---
    h = h.replace('/* ========== RESET ========== */', PARENTS_CSS + '\n\n        /* ========== RESET ========== */')
    pb = PARENTS_BLOCK % dict(s1=s['parents'][0][0], p1=s['parents'][0][1],
                              s2=s['parents'][1][0], p2=s['parents'][1][1])
    h = h.replace('<!-- ===== INVITATION MESSAGE ===== -->', pb + '\n\n    <!-- ===== INVITATION MESSAGE ===== -->')

    # --- event: 2 cards ---
    h = h.replace('<h2 class="section-title reveal" style="font-style: normal;">Lễ Thành Hôn</h2>',
                  f'<h2 class="section-title reveal" style="font-style: normal;">{s["section_title"]}</h2>')
    old_card = '''<div class="event-card reveal d2">
            <i data-lucide="heart" class="event-icon"></i>
            <p class="event-type">Tiệc cưới</p>
            <p class="event-venue font-serif">Trung Tâm Tiệc Cưới Cinelove</p>
            <p class="event-address">123 Đường Nguyễn Huệ, Quận 1, TP. HCM</p>
            <p class="event-datetime">12:00 PM &nbsp;·&nbsp; Thứ Bảy, 20/05/2025</p>
            <a href="https://maps.google.com/?q=123+Nguyen+Hue+Quan+1+TPHCM" target="_blank" rel="noopener" class="btn-map">
                <i data-lucide="map-pin"></i> Xem đường đi
            </a>
        </div>'''
    new_cards = EVENT_CARD % s['ceremony'] + '\n' + EVENT_CARD % s['party']
    assert old_card in h, 'event card template not found'
    h = h.replace(old_card, new_cards)

    # --- countdown / calendar ---
    h = h.replace("var wd = new Date('2025-05-20T12:00:00').getTime();",
                  f"var wd = new Date('{s['countdown']}').getTime();")
    h = h.replace('var month = 5, year = 2025, wDay = 20;',
                  f'var month = {s["cal_month"]}, year = {s["cal_year"]}, wDay = {s["cal_day"]};')
    h = h.replace("ev.textContent='12:00 PM — Lễ Thành Hôn';",
                  f"ev.textContent='{s['cal_event']}';")

    # --- gift: QR ---
    old_gift_icons = '''<div class="gift-icons reveal d2">
            <div class="gift-icon-wrap"><img src="../../../shared/images/wedding/icons/happiness-1.webp" alt="" loading="lazy"></div>
            <div class="gift-icon-wrap"><img src="../../../shared/images/wedding/icons/happiness-2.webp" alt="" loading="lazy"></div>
        </div>'''
    new_gift = '''<div class="gift-qr reveal d2">
            <img src="photos/qr-mung-cuoi.webp" alt="QR mừng cưới" loading="lazy">
            <p class="gift-bank">Techcombank · 1903 4857 7330 13</p>
            <p class="gift-holder">LE NGOC YEN NHI</p>
        </div>'''
    assert old_gift_icons in h, 'gift icons not found'
    h = h.replace(old_gift_icons, new_gift)

    # --- footer brand ---
    h = h.replace('<div class="footer-credit">Made with ♥ by Templexa</div>',
                  '<div class="footer-credit"><a class="closing-brand" href="https://templexa.vn" target="_blank" rel="noopener">Thiệp online · <b>templexa.vn</b></a></div>')

    # --- RSVP + wishes -> sheet khach_38 ---
    h = h.replace('<!-- ===== SCRIPTS ===== -->',
                  '<script src="../../../shared/wedding/wishes-api.js"></script>\n\n    <!-- ===== SCRIPTS ===== -->')
    h = h.replace('        // === RSVP ===\n        function submitRSVP(e) {',
                  "        var SHEET = 'khach_38';\n\n        // === RSVP ===\n        function submitRSVP(e) {")
    old_rsvp = '''        function submitRSVP(e) {
            e.preventDefault();
            document.getElementById('rsvpForm').style.display='none';
            document.getElementById('rsvpOk').classList.add('show');
            lucide.createIcons();
            return false;
        }'''
    new_rsvp = '''        function submitRSVP(e) {
            e.preventDefault();
            var f = document.getElementById('rsvpForm');
            var name = f.name.value.trim();
            var attend = f.attend.value === 'yes' ? 'Tham dự' : 'Không tham dự';
            var guests = f.guests.value;
            var msg = f.message.value.trim();
            var btn = f.querySelector('.btn-submit');
            btn.disabled = true;
            sheetsAPI.post(SHEET, { A: name, B: '', C: attend, D: guests, E: msg,
                F: new Date().toLocaleString('vi-VN') })
            .then(function() {
                f.style.display='none';
                document.getElementById('rsvpOk').classList.add('show');
                lucide.createIcons();
                if (msg) { wishData.unshift({name:name, msg:msg}); renderWishes(); }
            })
            .catch(function() { alert('Gửi chưa được, bạn thử lại nhé'); btn.disabled = false; });
            return false;
        }'''
    assert old_rsvp in h, 'rsvp fn not found'
    h = h.replace(old_rsvp, new_rsvp)

    old_render = '''        function renderWishes() {
            var l = document.getElementById('wishesList');
            var all = wishData.length > 0 ? wishData : defWishes;
            l.innerHTML='';
            all.forEach(function(w) {
                var d = document.createElement('div'); d.className='wish-item';
                d.innerHTML='<p class="wish-name">'+w.name+'</p><p class="wish-msg">'+w.msg+'</p>';
                l.appendChild(d);
            });
        }'''
    new_render = '''        function renderWishes() {
            var l = document.getElementById('wishesList');
            var draw = function(all) {
                l.innerHTML='';
                all.forEach(function(w) {
                    var d = document.createElement('div'); d.className='wish-item';
                    d.innerHTML='<p class="wish-name">'+w.name+'</p><p class="wish-msg">'+w.msg+'</p>';
                    l.appendChild(d);
                });
            };
            draw(wishData.length > 0 ? wishData : defWishes);
            if (window.sheetsAPI) sheetsAPI.get(SHEET).then(function(rows) {
                var ws = rows.map(function(r){ return {name: r.A || 'Khách', msg: r.E || ''}; })
                             .filter(function(w){ return w.msg; });
                if (ws.length) { wishData = ws; draw(ws); }
            }).catch(function(){});
        }'''
    assert old_render in h, 'renderWishes not found'
    h = h.replace(old_render, new_render)

    old_wish = '''        function submitWish() {
            var n = document.getElementById('wishName').value.trim();
            var m = document.getElementById('wishMsg').value.trim();
            if (!n||!m) return;
            wishData.push({name:n,msg:m});
            document.getElementById('wishName').value='';
            document.getElementById('wishMsg').value='';
            renderWishes();
        }'''
    new_wish = '''        function submitWish() {
            var n = document.getElementById('wishName').value.trim();
            var m = document.getElementById('wishMsg').value.trim();
            if (!n||!m) return;
            sheetsAPI.post(SHEET, { A: n, B: '', C: '', D: '', E: m,
                F: new Date().toLocaleString('vi-VN') })
            .then(function() {
                wishData.unshift({name:n,msg:m});
                document.getElementById('wishName').value='';
                document.getElementById('wishMsg').value='';
                renderWishes();
            })
            .catch(function() { alert('Gửi chưa được, bạn thử lại nhé'); });
        }'''
    assert old_wish in h, 'submitWish not found'
    h = h.replace(old_wish, new_wish)

    # --- kiểm tra không sót nội dung mẫu ---
    for bad in ['Minh &amp; Ngọc', 'Minh & Ngọc', '2025 . 05 . 20', '2025-05-20',
                'Cinelove', '123 Đường Nguyễn Huệ', 'couple_1.webp', 'couple_5.webp',
                '20/05/2025', 'Made with ♥ by Templexa']:
        assert bad not in h, f'SÓT NỘI DUNG MẪU: {bad}'

    open(p, 'w', encoding='utf-8').write(h)
    print(f'✓ {side}: {n0} → {len(h)} chars')

for side in sys.argv[1:] or ['nha-gai', 'nha-trai']:
    build(side)
