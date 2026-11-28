# -*- coding: utf-8 -*-
import json, os
J = os.path.expanduser('~/workspace/templexa/ops/jobs/2026-10-19_mau-be-dot-2/job.json')
d = json.load(open(J))
# Giữ card #306 (mẫu bonus con giáp), thay 12 templates con-giáp bằng 12 cung hoàng đạo 307-318
T = [
 (307,'gen_307_thoi-noi-bach-duong-ngon-lua-nho','Thôi Nôi Bạch Dương — Ngọn Lửa Nhỏ','♈','Lửa',
  'Bé Lửa','Nguyễn Gia Huy','10.04.2026','Thứ Sáu','nhằm ngày 19 tháng 2 năm Bính Ngọ','10.04.2027','Thứ Bảy','nhằm ngày 30 tháng 2 năm Đinh Mùi','16:00 – 18:30',
  'Ông Nguyễn Văn Hùng','Bà Phạm Thị Lan','Sân vườn Hoàng Hôn, 78 Võ Văn Tần, Quận 3, TP.HCM','Sân vườn Hoàng Hôn 78 Võ Văn Tần Quận 3','nhac-vui','cừu đực con với cặp sừng cong, tia lửa bay','#E8632B'),
 (308,'gen_308_thoi-noi-kim-nguu-dong-co-xanh','Thôi Nôi Kim Ngưu — Đồng Cỏ Xanh','♉','Đất',
  'Bé Cỏ','Trần An Nhiên','05.05.2026','Thứ Ba','nhằm ngày 15 tháng 3 năm Bính Ngọ','05.05.2027','Thứ Tư','nhằm ngày 25 tháng 3 năm Đinh Mùi','09:30 – 11:30',
  'Ông Trần Minh Đức','Bà Lê Ngọc Ánh','Trang trại Đồng Cỏ Xanh, Củ Chi, TP.HCM','Trang trại Đồng Cỏ Xanh Củ Chi','nhac-ru-em','bê con dễ thương giữa đồng cỏ, bướm bay','#5B8C4A'),
 (309,'gen_309_thoi-noi-song-tu-cap-sao-sinh-doi','Thôi Nôi Song Tử — Cặp Sao Sinh Đôi','♊','Khí',
  'Bé Sam','Lê Gia Hân','08.06.2026','Thứ Hai','nhằm ngày 19 tháng 4 năm Bính Ngọ','08.06.2027','Thứ Ba','nhằm ngày 30 tháng 4 năm Đinh Mùi','10:00 – 12:00',
  'Ông Lê Hoàng Phúc','Bà Đỗ Thu Trang','Tư gia: 24 Nguyễn Đình Chiểu, Hải Châu, Đà Nẵng','24 Nguyễn Đình Chiểu Hải Châu Đà Nẵng','nhac-vui','hai ngôi sao bé song sinh vui vẻ, hiệu ứng gương','#4A90D9'),
 (310,'gen_310_thoi-noi-cu-giai-vo-oc-bien-xanh','Thôi Nôi Cự Giải — Vỏ Ốc Biển Xanh','♋','Nước',
  'Bé Ốc','Phạm Hải Đăng','12.07.2026','Chủ Nhật','nhằm ngày 24 tháng 5 năm Bính Ngọ','12.07.2027','Thứ Hai','nhằm ngày 05 tháng 6 năm Đinh Mùi','16:30 – 19:00',
  'Ông Phạm Quốc Bảo','Bà Nguyễn Thanh Tâm','Nhà hàng Biển Xanh, 12 Trần Phú, Nha Trang','Nhà hàng Biển Xanh 12 Trần Phú Nha Trang','nhac-ru-em','cua con dễ thương trên bãi biển, bong bóng nước','#2A9DB8'),
 (311,'gen_311_thoi-noi-su-tu-vua-rung-con','Thôi Nôi Sư Tử — Vua Rừng Con','♌','Lửa',
  'Bé Sim','Hoàng Bảo Long','15.08.2026','Thứ Bảy','nhằm ngày 28 tháng 6 năm Bính Ngọ','15.08.2027','Chủ Nhật','nhằm ngày 09 tháng 7 năm Đinh Mùi','10:00 – 12:00',
  'Ông Hoàng Văn Thắng','Bà Vũ Thị Mai','Thảo cầm viên Sài Gòn, Quận 1, TP.HCM','Thảo cầm viên Sài Gòn','nhac-vui','sư tử con với bờm vàng, tia nắng mặt trời','#D9A02B'),
 (312,'gen_312_thoi-noi-xu-nu-vuon-hoa-tinh-khoi','Thôi Nôi Xử Nữ — Vườn Hoa Tinh Khôi','♍','Đất',
  'Bé Hoa','Đỗ Ngọc Diệp','10.09.2026','Thứ Năm','nhằm ngày 25 tháng 7 năm Bính Ngọ','10.09.2027','Thứ Sáu','nhằm ngày 06 tháng 8 năm Đinh Mùi','09:00 – 11:00',
  'Ông Đỗ Mạnh Hùng','Bà Lê Thị Hồng','Vườn hoa Đà Lạt, 12 Trần Hưng Đạo, Đà Lạt','Vườn hoa Đà Lạt 12 Trần Hưng Đạo','nhac-ru-em','cô bé ôm bó lúa mì và hoa, cánh hoa rơi','#7BA05B'),
 (313,'gen_313_thoi-noi-thien-binh-can-cong-ly-nhi','Thôi Nôi Thiên Bình — Cán Cân Nhí','♎','Khí',
  'Bé Cân','Vũ Thiên An','12.10.2026','Thứ Hai','nhằm ngày 27 tháng 8 năm Bính Ngọ','12.10.2027','Thứ Ba','nhằm ngày 08 tháng 9 năm Đinh Mùi','10:30 – 12:30',
  'Ông Vũ Đình Phúc','Bà Trần Ngọc Diệp','Cafe sân vườn Cân Bằng, 36 Hồ Tùng Mậu, Hà Nội','36 Hồ Tùng Mậu Hà Nội','nhac-ru-em','cán cân vàng thăng bằng, lông vũ bay','#8E7CC3'),
 (314,'gen_314_thoi-noi-bo-cap-dem-huyen-bi','Thôi Nôi Bọ Cạp — Đêm Huyền Bí','♏','Nước',
  'Bé Sao','Trần Đăng Khoa','05.11.2026','Thứ Năm','nhằm ngày 22 tháng 9 năm Bính Ngọ','05.11.2027','Thứ Sáu','nhằm ngày 03 tháng 10 năm Đinh Mùi','17:00 – 19:30',
  'Ông Trần Văn Dũng','Bà Phạm Thu Hằng','Rooftop Ngắm Sao, 88 Lý Thường Kiệt, Huế','88 Lý Thường Kiệt Huế','nhac-vui','bọ cạp con dễ thương giữa dải ngân hà, sao băng','#5B2A86'),
 (315,'gen_315_thoi-noi-nhan-ma-mui-ten-cau-vong','Thôi Nôi Nhân Mã — Mũi Tên Cầu Vồng','♐','Lửa',
  'Bé Tít','Lê Minh Khang','10.12.2026','Thứ Năm','nhằm ngày 27 tháng 10 năm Bính Ngọ','10.12.2027','Thứ Sáu','nhằm ngày 08 tháng 11 năm Đinh Mùi','09:00 – 11:30',
  'Ông Lê Quốc Tuấn','Bà Đinh Lý Hoài Thu','Khu dã ngoại Đồi Thông, Tam Đảo, Vĩnh Phúc','Đồi Thông Tam Đảo Vĩnh Phúc','nhac-vui','nhân mã bé bắn cung, mũi tên vẽ cầu vồng','#C1502E'),
 (316,'gen_316_thoi-noi-ma-ket-dinh-nui-tuyet','Thôi Nôi Ma Kết — Đỉnh Núi Tuyết','♑','Đất',
  'Bé Tuyết','Nguyễn Hà My','08.01.2026','Thứ Năm','nhằm ngày 16 tháng 11 năm Ất Tỵ','08.01.2027','Thứ Sáu','nhằm ngày 27 tháng 11 năm Bính Ngọ','10:00 – 12:00',
  'Ông Nguyễn Văn Sơn','Bà Hoàng Thu Trang','Fansipan Legend, Sa Pa, Lào Cai','Fansipan Sa Pa','nhac-ru-em','dê núi con giữa tuyết rơi, đỉnh núi','#5B7FA6'),
 (317,'gen_317_thoi-noi-bao-binh-dong-nuoc-mat','Thôi Nôi Bảo Bình — Dòng Nước Mát','♒','Khí',
  'Bé Suối','Phạm Đức Anh','02.02.2026','Thứ Hai','nhằm ngày 11 tháng 12 năm Ất Tỵ','02.02.2027','Thứ Ba','nhằm ngày 22 tháng 12 năm Bính Ngọ','10:00 – 12:00',
  'Ông Phạm Đức Long','Bà Nguyễn Lan Phương','Suối nước nóng Bình Châu, Xuyên Mộc, Bà Rịa-Vũng Tàu','Suối nước nóng Bình Châu','nhac-ru-em','bé ôm bình nước đổ dòng suối, gợn sóng','#3AA7A3'),
 (318,'gen_318_thoi-noi-song-ngu-dai-duong-xanh','Thôi Nôi Song Ngư — Đại Dương Xanh','♓','Nước',
  'Bé Cá','Võ Ngọc Hân','08.03.2026','Chủ Nhật','nhằm ngày 16 tháng 1 năm Bính Ngọ','08.03.2027','Thứ Hai','nhằm ngày 27 tháng 1 năm Đinh Mùi','16:00 – 18:30',
  'Ông Võ Thành Đạt','Bà Đặng Thu Hà','Thủy cung Vinpearl, Nha Trang','Thủy cung Vinpearl Nha Trang','nhac-vui','hai chú cá heo bé bơi vòng tròn, bong bóng','#2E86AB'),
]
keys = ['id','slug','tenHienThi','kyHieu','nguyenTo','nickname','hoten','ngaySinh','thuSinh','amSinh','ngayTiec','thuTiec','amTiec','gio','bo','me','noiToChuc','mapsQ','nhac','mascot','mauChinh']
d['info']['templates'] = [dict(zip(keys, t)) for t in T]
# cards: giữ card #306 đầu, thêm 12 cards mới
cards306 = [c for c in d['cards'] if 'gen_306' in c['key']]
newcards = [{'key': t[1], 'folder': './products/Invitation/Other/%s/' % t[1], 'entry': 'index.html',
             'photoDir': 'assets', 'from': None, 'share': {}, 'shortlink': {}, 'label': t[2]} for t in T]
d['cards'] = cards306 + newcards
json.dump(d, open(J,'w'), ensure_ascii=False, indent=2)
print('OK:', len(d['cards']), 'cards;', len(d['info']['templates']), 'templates')
