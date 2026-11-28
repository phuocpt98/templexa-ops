# -*- coding: utf-8 -*-
import json, os
J = os.path.expanduser('~/workspace/templexa/ops/jobs/2026-10-19_mau-be-dot-2/job.json')
d = json.load(open(J))

T = [
 # id, slug, tenHienThi, loai, nickname, hoten, ngaysinh(dl), amSinh, ngayTiec(dl), amTiec, thuTiec, gio, bo, me, noio, diachi, mapsQ, nhac, mascot, mau
 (306,'gen_306_sinh-nhat-be-chuot-den-long-trang','Sinh Nhật Bé Chuột — Đèn Lồng Trăng Rằm','sinh nhật 1 tuổi',
  'Bé Tép','Nguyễn Minh Châu','14.12.2025','nhằm ngày 21 tháng 11 năm Tân Sửu','13.12.2026','nhằm ngày 01 tháng 11 năm Nhâm Dần','Chủ Nhật','10:00 – 12:00',
  'Ông Nguyễn Hoàng Nam','Bà Trần Thảo Vy','Nhà hàng Sen Vàng, 45 Lê Văn Sỹ, Phú Nhuận, TP.HCM','Nhà hàng Sen Vàng 45 Lê Văn Sỹ Phú Nhuận','nhac-vui','chuột con với đèn lồng giấy, trăng rằm vàng','#1B2340/#E8A94F'),
 (307,'gen_307_thoi-noi-be-trau-dong-xanh','Thôi Nôi Bé Trâu — Đồng Xanh Quê Ngoại','thôi nôi',
  'Bé Cún','Trần Gia Bảo','20.12.2025','nhằm ngày 27 tháng 11 năm Tân Sửu','20.12.2026','nhằm ngày 08 tháng 11 năm Nhâm Dần','Chủ Nhật','16:30 – 19:00',
  'Ông Trần Văn Dũng','Bà Phạm Thu Hằng','Sân vườn nhà ngoại, thôn An Phú, xã An Khánh, Hoài Đức, Hà Nội','An Khánh Hoài Đức Hà Nội','nhac-ru-em','trâu con dễ thương trên đồng lúa, chuồn chuồn, đom đóm','#3E6B3A/#F2C14E'),
 (308,'gen_308_day-thang-be-ho-rung-xanh','Đầy Tháng Bé Hổ — Rừng Xanh','đầy tháng',
  'Bé Sữa','Lê Khánh Vy','22.11.2026','nhằm ngày 09 tháng 10 năm Nhâm Dần','21.12.2026','nhằm ngày 09 tháng 11 năm Nhâm Dần','Thứ Hai','11:00 – 13:00',
  'Ông Lê Quốc Tuấn','Bà Đinh Lý Hoài Thu','Tư gia: 128 Hoàng Hoa Thám, Hải Châu, Đà Nẵng','128 Hoàng Hoa Thám Hải Châu Đà Nẵng','nhac-ru-em','hổ con dễ thương giữa rừng xanh, tia nắng xuyên lá','#1F4D2E/#F5B841'),
 (309,'gen_309_day-thang-be-mao-trang-khuyet','Đầy Tháng Bé Mão — Trăng Khuyết & Sao','đầy tháng',
  'Bé Mây','Phạm Ngọc Anh','05.12.2026','nhằm ngày 22 tháng 10 năm Nhâm Dần','03.01.2027','nhằm ngày 22 tháng 11 năm Nhâm Dần','Chủ Nhật','10:30 – 12:30',
  'Ông Phạm Đức Long','Bà Nguyễn Lan Phương','Cafe sân vườn Trăng Xanh, 12 Trần Phú, Nha Trang','12 Trần Phú Nha Trang','nhac-ru-em','trăng khuyết bế nôi sao, dải ngân hà pastel','#232A4D/#C9B8FF'),
 (310,'gen_310_thoi-noi-be-rong-may-ngu-sac','Thôi Nôi Bé Rồng — Mây Ngũ Sắc','thôi nôi',
  'Bé Rồng','Hoàng Minh Khang','10.01.2026','nhằm ngày 18 tháng 11 năm Tân Sửu','10.01.2027','nhằm ngày 29 tháng 11 năm Nhâm Dần','Chủ Nhật','09:30 – 12:00',
  'Ông Hoàng Văn Thắng','Bà Vũ Thị Mai','Trung tâm tiệc Rồng Vàng, 88 Quang Trung, Hải Phòng','88 Quang Trung Hải Phòng','nhac-vui','rồng con dễ thương bay giữa mây ngũ sắc, cung điện','#7A1F2B/#E9B44C'),
 (311,'gen_311_sinh-nhat-be-ran-hoa-dang','Sinh Nhật Bé Rắn — Hoa Đăng Trên Nước','sinh nhật 1 tuổi',
  'Bé Na','Đỗ Phương Thảo','28.12.2025','nhằm ngày 05 tháng 11 nhuận năm Tân Sửu','27.12.2026','nhằm ngày 15 tháng 11 năm Nhâm Dần','Chủ Nhật','17:00 – 19:30',
  'Ông Đỗ Mạnh Hùng','Bà Lê Thị Hồng','Nhà hàng nổi Sông Hương, 02 Nguyễn Sinh Cung, Huế','Nhà hàng nổi Sông Hương Huế','nhac-vui','rắn con hiền lành cuộn quanh hoa sen, hoa đăng trôi trên nước','#0E4D4E/#F2A7C3'),
 (312,'gen_312_thoi-noi-be-ngua-cuoi-may','Thôi Nôi Bé Ngựa — Cưỡi Mây','thôi nôi',
  'Bé Gió','Vũ Tuấn Kiệt','06.12.2025','nhằm ngày 13 tháng 11 năm Tân Sửu','06.12.2026','nhằm ngày 23 tháng 10 năm Nhâm Dần','Chủ Nhật','10:00 – 12:00',
  'Ông Vũ Đình Phúc','Bà Trần Ngọc Diệp','Khu dã ngoại Thảo Nguyên Xanh, Đà Lạt, Lâm Đồng','Thảo Nguyên Xanh Đà Lạt','nhac-vui','ngựa con có cánh bay giữa mây trắng, cầu vồng','#3D6FA5/#F4D35E'),
 (313,'gen_313_day-thang-be-de-hoa-anh-dao','Đầy Tháng Bé Dê — Hoa Anh Đào','đầy tháng',
  'Bé Đào','Nguyễn Hà My','28.11.2026','nhằm ngày 15 tháng 10 năm Nhâm Dần','27.12.2026','nhằm ngày 15 tháng 11 năm Nhâm Dần','Chủ Nhật','10:00 – 12:00',
  'Ông Nguyễn Văn Sơn','Bà Hoàng Thu Trang','Tư gia: 56 Nguyễn Huệ, Quy Nhơn, Bình Định','56 Nguyễn Huệ Quy Nhơn','nhac-ru-em','dê con trắng giữa vườn hoa anh đào, cánh hoa rơi','#8E3B5E/#F6C6D9'),
 (314,'gen_314_sinh-nhat-be-khi-rung-dua','Sinh Nhật Bé Khỉ — Rừng Dừa','sinh nhật 1 tuổi',
  'Bé Khỉ','Trần Bảo Long','16.01.2026','nhằm ngày 24 tháng 11 năm Tân Sửu','16.01.2027','nhằm ngày 05 tháng 12 năm Nhâm Dần','Thứ Bảy','09:00 – 11:30',
  'Ông Trần Minh Quân','Bà Nguyễn Thị Lệ','Resort Dừa Xanh, Bến Tre','Dừa Xanh Bến Tre','nhac-vui','khỉ con đu dây leo giữa rừng dừa, lá cọ đung đưa','#2E7D32/#F2B134'),
 (315,'gen_315_thoi-noi-be-ga-binh-minh','Thôi Nôi Bé Gà — Bình Minh Vàng','thôi nôi',
  'Bé Vàng','Lê Gia Hân','24.01.2026','nhằm ngày 02 tháng 12 năm Tân Sửu','24.01.2027','nhằm ngày 13 tháng 12 năm Nhâm Dần','Chủ Nhật','08:30 – 11:00',
  'Ông Lê Văn Thành','Bà Phạm Thị Ngọc','Sân đình làng Đông Ngạc, Bắc Từ Liêm, Hà Nội','Đông Ngạc Bắc Từ Liêm Hà Nội','nhac-ru-em','gà con lông vàng đón bình minh, mặt trời mọc, tia nắng','#C96A1B/#F7D154'),
 (316,'gen_316_day-thang-be-cun-huong-duong','Đầy Tháng Bé Cún — Vườn Hướng Dương','đầy tháng',
  'Bé Bông','Võ Ngọc Diệp','15.12.2026','nhằm ngày 03 tháng 11 năm Nhâm Dần','16.01.2027','nhằm ngày 05 tháng 12 năm Nhâm Dần','Thứ Bảy','10:00 – 12:00',
  'Ông Võ Thành Đạt','Bà Đặng Thu Hà','Vườn hoa Hướng Dương, 230 Võ Nguyên Giáp, Cần Thơ','230 Võ Nguyên Giáp Cần Thơ','nhac-ru-em','cún con vàng giữa vườn hướng dương, bóng bay','#7A5C2E/#F6C90E'),
 (317,'gen_317_sinh-nhat-be-heo-canh-dong','Sinh Nhật Bé Heo — Cánh Đồng','sinh nhật 1 tuổi',
  'Bé Heo','Đinh Quang Huy','09.01.2026','nhằm ngày 17 tháng 11 năm Tân Sửu','09.01.2027','nhằm ngày 28 tháng 11 năm Nhâm Dần','Thứ Bảy','16:00 – 18:30',
  'Ông Đinh Văn Hải','Bà Nguyễn Thị Sen','Trang trại Heo Hồng, Biên Hòa, Đồng Nai','Trang trại Heo Hồng Biên Hòa','nhac-vui','heo con hồng giữa cánh đồng, bong bóng xà phòng bay','#B65D6E/#F9D976'),
]
info = {'templates': []}
for t in T:
    info['templates'].append(dict(zip(
      ['id','slug','tenHienThi','loai','nickname','hoten','ngaySinh','amSinh','ngayTiec','amTiec','thuTiec','gio','bo','me','noiToChuc','mapsQ','nhac','mascot','mau'], t)))
d['info'] = info
d['cards'] = [{'key': t[1], 'folder': './products/Invitation/Other/%s/' % t[1], 'entry': 'index.html',
               'photoDir': 'assets', 'from': None, 'share': {}, 'shortlink': {}, 'label': t[2]} for t in T]
d['status'] = 'dang-lam'
d['waitingFor'] = ''
json.dump(d, open(J,'w'), ensure_ascii=False, indent=2)
print('OK', len(T), 'templates ->', J)
