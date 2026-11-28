#!/usr/bin/env python3
"""Sửa 3 góp ý cho 2 thiệp Yến Nhi & Hoàng Tú (feedback 16/10)."""
import sys

BASE = '/home/hatch/workspace/templexa/ops/Templexa/products/Invitation/Wedding'
CARDS = ['khach_le-ngoc-yen-nhi-truong-hoang-tu-nha-gai',
         'khach_le-ngoc-yen-nhi-truong-hoang-tu-nha-trai']

# (1) big-photo: dịch nội dung ảnh xuống để hiện phần mặt, bớt khoảng trắng trên
FIX1_OLD = """        .big-photo img {
            width: 100%; height: 100%;
            object-fit: cover; min-height: 300px;
        }"""
FIX1_NEW = """        .big-photo img {
            width: 100%; height: 100%;
            object-fit: cover; min-height: 300px;
            object-position: center 22%;
        }"""

# (2) photo-strip overlay: đẩy chữ lên trên, khỏi che mặt
FIX2_OLD = """        .photo-strip-overlay {
            position: absolute; inset: 0;
            background: rgba(0,0,0,0.4);
            display: flex; flex-direction: column;
            align-items: center; justify-content: center;
            color: var(--white); text-align: center;
            padding: 1.5rem;
        }"""
FIX2_NEW = """        .photo-strip-overlay {
            position: absolute; inset: 0;
            background: rgba(0,0,0,0.4);
            display: flex; flex-direction: column;
            align-items: center; justify-content: flex-start;
            color: var(--white); text-align: center;
            padding: 12% 1.5rem 1.5rem;
        }"""

# (3) gift: ẩn QR, bấm icon hộp quà mới hiện popup
FIX3_CSS = """        /* ========== GIFT POPUP ========== */
        .gift-btn {
            background: var(--pink); color: #fff; border: none; cursor: pointer;
            width: 84px; height: 84px; border-radius: 50%;
            display: inline-flex; flex-direction: column; align-items: center; justify-content: center;
            box-shadow: 0 8px 24px rgba(255,73,105,0.35); transition: transform 0.2s;
            font-family: var(--font-body);
        }
        .gift-btn:hover { transform: scale(1.06); }
        .gift-btn svg { width: 34px; height: 34px; }
        .gift-btn span { font-size: 0.62rem; letter-spacing: 0.08em; margin-top: 2px; }
        .gift-popup {
            position: fixed; inset: 0; z-index: 9999;
            background: rgba(0,0,0,0.65);
            display: flex; align-items: center; justify-content: center; padding: 1.5rem;
            opacity: 0; pointer-events: none; transition: opacity 0.25s;
        }
        .gift-popup.show { opacity: 1; pointer-events: auto; }
        .gift-popup-card {
            background: #fff; border-radius: 18px; padding: 1.6rem 1.4rem 1.4rem;
            max-width: 320px; width: 100%; text-align: center; position: relative;
            transform: translateY(12px); transition: transform 0.25s;
        }
        .gift-popup.show .gift-popup-card { transform: translateY(0); }
        .gift-popup-card img { width: 200px; margin: 0 auto; border-radius: 10px; }
        .gift-popup-close {
            position: absolute; top: 8px; right: 12px; border: none; background: none;
            font-size: 1.6rem; color: var(--text-faint); cursor: pointer; line-height: 1;
        }"""

FIX3_OLD = """        <div class="gift-qr reveal d2">
            <img src="photos/qr-mung-cuoi.webp" alt="QR mừng cưới" loading="lazy">
            <p class="gift-bank">Techcombank · 1903 4857 7330 13</p>
            <p class="gift-holder">LE NGOC YEN NHI</p>
        </div>"""
FIX3_NEW = """        <div class="gift-qr reveal d2">
            <button type="button" class="gift-btn" onclick="openGiftPopup()" aria-label="Mở QR mừng cưới">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/></svg>
                <span>MỪNG CƯỚI</span>
            </button>
        </div>
        <div class="gift-popup" id="giftPopup" onclick="if(event.target===this)closeGiftPopup()">
            <div class="gift-popup-card">
                <button type="button" class="gift-popup-close" onclick="closeGiftPopup()" aria-label="Đóng">×</button>
                <img src="photos/qr-mung-cuoi.webp" alt="QR mừng cưới" loading="lazy">
                <p class="gift-bank">Techcombank · 1903 4857 7330 13</p>
                <p class="gift-holder">LE NGOC YEN NHI</p>
            </div>
        </div>"""

FIX3_JS = """        // === GIFT POPUP ===
        function openGiftPopup() {
            document.getElementById('giftPopup').classList.add('show');
            document.body.style.overflow = 'hidden';
        }
        function closeGiftPopup() {
            document.getElementById('giftPopup').classList.remove('show');
            document.body.style.overflow = '';
        }

        // === COUNTDOWN ==="""

for card in CARDS:
    p = f'{BASE}/{card}/code.html'
    h = open(p, encoding='utf-8').read()
    for name, old, new in [('fix1', FIX1_OLD, FIX1_NEW),
                           ('fix2', FIX2_OLD, FIX2_NEW),
                           ('fix3-html', FIX3_OLD, FIX3_NEW)]:
        assert old in h, f'{card}: {name} not found'
        h = h.replace(old, new)
    # thêm CSS popup (sau block .gift-qr cũ)
    anchor = '        .gift-holder { font-size: 0.8rem; letter-spacing: 0.08em; color: var(--text-light); margin-top: 0.15rem; }'
    assert anchor in h, f'{card}: css anchor not found'
    h = h.replace(anchor, anchor + '\n' + FIX3_CSS)
    # thêm JS popup (trước countdown)
    assert '        // === COUNTDOWN ===' in h, f'{card}: js anchor not found'
    h = h.replace('        // === COUNTDOWN ===', FIX3_JS)
    open(p, 'w', encoding='utf-8').write(h)
    print('✓', card)
