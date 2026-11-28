#!/usr/bin/env python3
"""Build thiệp Lê Bích Thuỷ & Trần Đại Vũ từ mẫu gen_198."""
import re

P = '/home/hatch/workspace/templexa/ops/Templexa/products/Invitation/Wedding/khach_dai-vu-bich-thuy/index.html'
h = open(P, encoding='utf-8').read()

# 1. Tên cô dâu chú rể
h = h.replace('Trọng Nghĩa & Thu Thuỷ', 'Trần Đại Vũ & Lê Bích Thuỷ')
h = h.replace('Trọng Nghĩa', 'Trần Đại Vũ')
h = h.replace('Thu Thuỷ', 'Lê Bích Thuỷ')
h = h.replace('Nguyễn Trọng Nghĩa', 'Trần Đại Vũ')
h = h.replace('Ngô Thu Thuỷ', 'Lê Bích Thuỷ')

# 2. Thông tin gia đình
h = h.replace('Ông: Nguyễn Trọng Hưng<br>Bà: Lê Thị Kim Dung',
              'Ông: Lê Anh Dũng<br>Bà: Đào Lan Anh')
h = h.replace('Ông: Ngô Ngọc Sơn<br>Bà: Nguyễn Thị Thu Hồng',
              'Bà: Hoàng Thị Kim Oanh')

# 3. Ngày tháng: 29.03.2026 -> 25.10.2026
h = h.replace('29.03.2026', '25.10.2026')
h = h.replace('29 . 03 . 2026', '25 . 10 . 2026')
h = h.replace('2026-03-29', '2026-10-25')
h = h.replace('(Tức ngày 11 tháng 02 năm Bính Ngọ)', '(Tức ngày 06 tháng 09 năm Bính Ngọ)')
h = h.replace('(Tức ngày 16 tháng 02 năm Bính Ngọ)', '(Tức ngày 06 tháng 09 năm Bính Ngọ)')

# 4. Nhạc
h = h.replace('../../../shared/music/wedding/Beautiful In White.mp3',
              '../../../shared/music/wedding/Chemtrails-Over-The-Country-Club.mp3')

# 5. Timeline: bỏ comment và thay nội dung
tl_old = """    <!-- S7: Timeline -->
<!--    <div class="section s-timeline">-->
<!--        <div class="tl-title anim">Timeline</div>-->
<!--        <div class="tl-items">-->
<!--            <div class="tl-item anim">-->
<!--                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-4.webp" alt=""></div>-->
<!--                <div class="tl-time">08:00</div>-->
<!--                <div class="tl-desc">Rước dâu</div>-->
<!--            </div>-->
<!--            <div class="tl-item anim">-->
<!--                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-2.webp" alt=""></div>-->
<!--                <div class="tl-time">10:30</div>-->
<!--                <div class="tl-desc">Đón khách tại Hội trường Hoa Ban</div>-->
<!--            </div>-->
<!--            <div class="tl-item anim">-->
<!--                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-1.webp" alt=""></div>-->
<!--                <div class="tl-time">11:00</div>-->
<!--                <div class="tl-desc">Lễ Thành Hôn</div>-->
<!--            </div>-->
<!--            <div class="tl-item anim">-->
<!--                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-3.webp" alt=""></div>-->
<!--                <div class="tl-time">11:30</div>-->
<!--                <div class="tl-desc">Khai tiệc</div>-->
<!--            </div>-->
<!--        </div>-->
<!--    </div>-->"""

tl_new = """    <!-- S7: Timeline -->
    <div class="section s-timeline">
        <div class="tl-title anim">Timeline</div>
        <div class="tl-subtitle anim">Hẹn gặp tại sân nhà</div>
        <div class="tl-items">
            <div class="tl-item anim">
                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-4.webp" alt=""></div>
                <div class="tl-time">17:00</div>
                <div class="tl-desc">Đón khách & chụp ảnh lưu niệm</div>
            </div>
            <div class="tl-item anim">
                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-1.webp" alt=""></div>
                <div class="tl-time">18:00</div>
                <div class="tl-desc">Lễ thành hôn</div>
            </div>
            <div class="tl-item anim">
                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-2.webp" alt=""></div>
                <div class="tl-time">18:30</div>
                <div class="tl-desc">Khai tiệc & chung vui</div>
            </div>
            <div class="tl-item anim">
                <div class="tl-icon"><img src="../../../shared/images/wedding-elements/timeline-3.webp" alt=""></div>
                <div class="tl-time">19:30</div>
                <div class="tl-desc">Tiệc sau cưới</div>
            </div>
        </div>
        <div class="tl-quote anim">Hãy đến cùng nụ cười và lời chúc - phần còn lại để chúng mình lo.</div>
    </div>"""

if tl_old in h:
    h = h.replace(tl_old, tl_new)
    print('✓ timeline đã thay')
else:
    print('✗ không tìm thấy timeline cũ')

# 6. Map: tìm và thay link map tiệc
# (sẽ xử lý riêng sau khi xem cấu trúc)

open(P, 'w', encoding='utf-8').write(h)
print('✓ build xong')
