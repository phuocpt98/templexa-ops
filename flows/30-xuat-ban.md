# 30 · Xuất bản: ảnh share → link khách → QR → catalog → lên thật

Mỗi bước có `[--card <key>]` khi job có nhiều thiệp — làm lần lượt từng thiệp.

## 1. Ảnh khi share link (og-cover.jpg 1200×630)
```bash
node scripts/og-cover.js <job>                             # có og-cover.html (copy từ mẫu) thì chụp trang đó, không thì cắt ảnh bìa
node scripts/og-cover.js <job> --photo photos/anh_3.webp   # chọn ảnh khác
```
Mở xem `og-cover.jpg` — mặt người không bị cắt, chữ (nếu có) đúng tên.

## 2. Link gửi khách
```bash
node scripts/shortlink.js <job> --title "Lê Thuận Hưng — Lễ Tốt Nghiệp UEL 2026" --desc "Trân trọng kính mời … 24/10/2026, 11:00 …"
```
- Dịp cưới, dạm ngõ, ăn hỏi dùng `/wedding/`; sinh nhật dùng `/birthday/`; các dịp khác dùng `/event/`. `--slug` chỉ dùng để chọn lần đầu. Không tự đổi link đã được lưu; link cũ sai loại cần kế hoạch chuyển hướng riêng.
- Sửa tiêu đề/ảnh dùng cùng đường tắt. `--update` không được ghi đè một link trỏ tới thiệp khác.
- `--title` ≤ 60 ký tự, `--desc` 1–2 câu: ai mời, dịp gì, ngày giờ, ở đâu — đây là chữ hiện trên Zalo/Facebook.
- Có danh sách khách: link từng người = link + `?id=<mã khách>`.

## 3. QR mở thiệp (tuỳ chọn — khi khách in thiệp giấy)
```bash
node scripts/qr.js <job> [--guests] [--color "#7A1F2B"]
```

## 4. Đưa lên catalog (tuỳ chọn, chỉ khi có yêu cầu riêng)
```bash
node scripts/catalog.js add <job> --name "Thư Mời Tốt Nghiệp UEL — Bản Trang Trọng" --label "UEL · Phụ huynh"
```
- Theo mẫu → tự gắn vào mục "Thiệp đã làm từ mẫu này" dưới mẫu gốc (ẩn khỏi lưới, hiện trong popup mẫu gốc).
- Thiết kế mới → thành mẫu public riêng (thiệp cưới thêm `--style luxury|modern|…`).
- Chủ shop dặn ẩn → `--hide`.
- `--name` KHÔNG ghi tên riêng khách nếu là thiết kế mới (nó thành mẫu cho người khác chọn); với thiệp theo mẫu thì ghi được.

## 5. Gửi duyệt
1. Chạy `node scripts/delivery.js check <job>`, kiểm giao diện mobile và thử RSVP/Sheet nếu đơn dùng phản hồi. Không ghi phản hồi thử vào dữ liệu thật. Rồi commit đúng các file của đơn và chạy `npm run deploy` trên nhánh job.
2. Chạy `node scripts/delivery.js preview <job>` sau deploy. Chỉ gửi đường tắt do lệnh in ra, kèm ảnh `shots/open.webp` và nhãn **Link xem thử – chưa gửi khách**. Không gửi link `products/` hay link `templexa.vn` chưa xuất bản.
3. `node scripts/job.js status <job> cho-duyet "đã gửi link preview"`.
4. Có góp ý → ghi `feedback.md`, status `sua`, sửa, quay lại bước 5.

## 6. Lên templexa.vn

Chỉ thực hiện khi người vận hành có quyền yêu cầu rõ ràng **Xuất bản để gửi khách** cho đúng bản vừa xem. Nếu bản đã thay đổi, gửi lại bản mới để duyệt. “OK” sau khi xem không tự động là yêu cầu xuất bản.
```bash
cd Templexa
git switch main && git pull
git merge job-<slug>            # xung đột ở config.js/data.js: giữ CẢ HAI phía (2 entry khác nhau)
                                # xung đột CHỈ ở dòng `data.js?v=…` trong file .html: chọn bên nào cũng được
npm run deploy -- --prod        # tự pull → STAMP data.js + style.css ?v= → push main → deploy templexa.vn
cd ..
node scripts/delivery.js production <job>
```
Chỉ chạy `node scripts/job.js status <job> xong "đã bàn giao"` khi lệnh kiểm link thật thành công và các phần cần bàn giao của đơn đã đủ (Sheet, QR nếu có). Gửi một khối **Có thể chuyển tiếp cho khách** gồm link chính thức từng thiệp và link Sheet nếu có.

**Vì sao có bước STAMP:** Cloudflare giữ `assets/js/data.js` cũ tới 1 ngày → thiệp vừa `catalog.js add` không hiện trên catalog. `deploy -- --prod` tự chạy `npm run build:stamp` (gắn `data.js?v=<mã>` vào 19 trang HTML) và tự commit, khách thấy mẫu mới ngay. **Không** tự chạy `build:stamp` trên nhánh job (mỗi nhánh một mã → merge xung đột). Kiểm: mở `https://templexa.vn/thiep-online.html?pid=<id>` thấy popup thiệp mới là được.

## Thứ tự hiển thị trên catalog (chủ shop yêu cầu)
```bash
node scripts/catalog.js order --list --event graduation      # xem thứ tự hiện tại
node scripts/catalog.js order 299 top                         # ghim lên đầu
node scripts/catalog.js order 299 normal | bottom | fresh
```
Chỉ áp cho thiệp đang hiện trên lưới (không áp cho thiệp khách gắn dưới mẫu). Sau đó commit + deploy như trên.
