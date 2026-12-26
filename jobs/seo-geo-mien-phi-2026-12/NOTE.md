# SEO/GEO khung "miễn phí" mềm mà thật — 26/12/2026

## Hướng user duyệt
Lái nội dung web theo cách AI/Google đang ưu tiên, dùng khung "miễn phí" mềm mà thật:
mô hình Templexa là tạo/thiết kế theo yêu cầu miễn phí (tư vấn + bản xem thử),
khách chỉ thanh toán khi chốt dùng thiệp chính thức. Không treo đầu dê:
không hứa "miễn phí toàn bộ", mọi chỗ nhắc miễn phí kèm điều kiện rõ ngay cạnh.

## Dữ liệu Google thật (extension Chrome của user, 26/12/2026 14:52, vị trí Hà Nội)
- "thiệp thôi nôi online": AI Overview trích canva/thiepmung/invitepro/ivyinvi/remember;
  Templexa organic #5, trang duy nhất nêu giá "từ 150.000đ" trong top 5.
  AI chia 2 nhóm: tự thiết kế miễn phí (Canva) vs tạo thiệp link/QR (InvitePro/Ivy).
- "thiệp thôi nôi online miễn phí": AI không nhắc Templexa; ivyinvi quảng cáo
  "Tư vấn thiết kế miễn phí"; chungdoi "Miễn phí dùng thử"; invitepro "xem thử miễn phí".
- "làm thiệp thôi nôi online ở đâu đẹp": AI CÓ nhắc Templexa (duy nhất trong 6 truy vấn),
  định vị "website/link cao cấp, giao 24h, từ 150.000đ", organic #2.
- "thiệp cưới online miễn phí" + "tạo thiệp cưới online": AI trích
  thiepmung/canva/chungdoi/biihappy, không nhắc Templexa; mọi title đều có "miễn phí".
- "thiệp đầy tháng online": không AI Overview; Templexa #6.
- Mẫu câu đối thủ: "Thiết kế thiệp ... online miễn phí", "Tạo thiệp ... miễn phí
  trong 5/10 phút", "Tư vấn thiết kế miễn phí", "xem thử miễn phí", "Miễn phí dùng thử".

## Phát hiện thêm khi làm
- `/thiep-cuoi-online-mien-phi` trước đây KHÔNG có file riêng: rơi về trang chủ qua
  SPA fallback (title trang chủ) dù GSC ghi 22 nhấp/28 ngày. Đợt này tạo landing thật
  cho URL đó (cờ `noMap` để không ghi đè canonical `thiep-cuoi` trong LANDING_MAP;
  trang chủ tự thêm link vào khối collections; sitemap 53 → 54 URL).

## Đã sửa (nhánh web `job-seo-geo-mien-phi`, commit `0a502d23`, CHỈ preview)
Preview: https://job-seo-geo-mien-phi.templexa.pages.dev
1. Landing thôi nôi `/thiep-thoi-noi-day-thang`: meta description thêm
   "Tư vấn, tạo bản xem thử miễn phí — ưng mới thanh toán từ 150.000đ";
   khối H2 "Tạo thiệp thôi nôi theo yêu cầu miễn phí — xem thử trước, ưng mới
   thanh toán" + 4 bước đánh số trước bảng giá; FAQ thêm câu đầu
   "Có làm thiệp thôi nôi online miễn phí không?" (12 câu, schema khớp).
   Title chính GIỮ NGUYÊN (đang #5/#2, tránh rủi ro tụt hạng — xem điểm chờ chốt).
2. Landing cưới `/thiep-cuoi`: meta description cùng khung; khối 4 bước +
   link sang trang miễn phí; thêm FAQ riêng 5 câu (trước không có FAQ landing)
   mở đầu "Thiệp cưới online có miễn phí không, miễn phí phần nào?".
3. Landing MỚI `/thiep-cuoi-online-mien-phi`: title/H1 chứa "Miễn Phí Xem Thử —
   Tạo Theo Yêu Cầu", khối "Miễn phí ở đây là miễn phí phần nào?" phân biệt
   tự thiết kế vs có người làm giúp, 4 bước, bảng giá Basic/Premium/Custom,
   FAQ 5 câu. Lưới 75 mẫu cưới như thiep-cuoi.
4. Blog `/blogs/gia-thiep-thoi-noi-online`: thêm mục
   "“Miễn phí” trên mạng thường là miễn phí phần nào?" — 3 kiểu miễn phí
   (tự làm tải ảnh / dùng thử trên công cụ / tạo theo yêu cầu ưng mới trả phí)
   + internal link landing thôi nôi.
5. Hạ tầng nhỏ: build-landing hỗ trợ block `ol` (bước đánh số) + cờ `noMap`;
   CSS `.landing-copy-steps`. Không sửa catalog/data.js, không đụng thiệp khách.

## Kiểm chứng
- Build landing 14 trang sạch cảnh báo; sitemap 54 URL.
- Screenshot 390/1280: landing thôi nôi, cưới, cưới-miễn-phí, blog giá —
  dấu tiếng Việt đúng, không tràn ngang, bước đánh số hiển thị đúng.
- Curl preview: title/meta 4 trang đúng, canonical trang mới đúng,
  FAQ thôi nôi 12 câu có trong HTML + schema.

## Chờ user chốt
- Có thêm "miễn phí" vào title landing thôi nôi không? Đề xuất: CHƯA đổi title
  chính (đang organic #5 "thiệp thôi nôi online", #2 truy vấn "ở đâu đẹp",
  AI đã trích định vị giá rõ) — khung miễn phí đã vào meta description + H2 + FAQ
  để bắt ý định miễn phí mà không đánh cược hạng hiện tại. Nếu sau 2–4 tuần
  GSC cho thấy truy vấn miễn phí không nhúc nhích, cân nhắc title phụ dạng
  "… — Xem Thử Miễn Phí | Templexa" hoặc tạo landing thôi-nôi-miễn-phí riêng
  như đã làm cho cưới.
- Deploy production: chờ lệnh "deploy" của user (chưa merge main).
