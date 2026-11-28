# Feedback / yêu cầu sửa

Mỗi yêu cầu là 1 dòng. Người sửa xong đổi `[ ]` thành `[x]` và ghi ngắn đã làm gì.
Nếu có ảnh chụp màn hình → bỏ vào `input/` rồi ghi tên file vào dòng.
Nếu dùng công cụ chọn chỗ sửa → dán nguyên đoạn đã copy (dạng `[#hero .name] "chữ đang hiện"`).

<!-- Ví dụ:
- [x] (16/10 · khách) Đổi lời mời ở phần hero thành: "..."   ← ảnh: input/sua-1.png
- [x] (16/10 · chủ shop) [#gallery .item:nth-child(3)] ảnh bị cắt mặt → đã chỉnh object-position 30%
-->


Sửa thiệp: https://templexa.vn/wedding/le-ngoc-yen-nhi-truong-hoang-tu-nha-gai/
File: products/Invitation/Wedding/khach_le-ngoc-yen-nhi-truong-hoang-tu-nha-gai/code
- [x] (16/10 · 1) [div.big-photo.reveal > img] · ảnh: photos/anh_14.webp → ảnh này đang chỉ hiện 1 tý ở đầu -> tôi muốn hiện dịch xuống dưới nội dung ảnh ấy đỡ khoảng trắng trên đầu
- [x] (16/10 · 2) [div.photo-strip.reveal > div.photo-strip-overlay (thứ 1/2)] "FOREVER AND EVER "You are my sunshine, my only sunshine. You make me happy when skies are …" → cái này thì lại hiện dưới quá mất đầu chú rể chỉnh lên trên chút
- [x] (16/10 · 3) [#gift "Hộp Quà Cưới" › #gift > div.gift-qr.reveal > img] · ảnh: photos/qr-mung-cuoi.webp → cái này thì tôi muốn ẩn qr -> dùng 1 icon hộp quà, mn bấm vào mới hiện popup qr mừng cưới
- [x] (16/10 · 4) [div.photo-strip.reveal > div.photo-strip-overlay (thứ 1/2)] "FOREVER AND EVER..." → ảnh strip đẩy cao quá, chỉ hiện đầu mất thân; chỉnh đầu cách lề trên 1 ít, hiện thêm thân
- [x] (16/10 · 5) [#envelope > h2.envelope-names] "Yến Nhi & Hoàng Tú" → tên trên điện thoại bị xuống dòng chữ "Tú"; hoặc xuống dòng cả 2 tên hoặc giảm cỡ chữ để vừa 1 dòng (cả 2 thiệp)
