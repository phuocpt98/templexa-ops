---
name: yt-mp3
description: Lấy file MP3 nhạc từ link YouTube về thư viện nhạc thiệp của Templexa (products/shared/music/wedding/). Dùng khi user gửi link YouTube và muốn dùng làm nhạc nền thiệp. Chỉ dùng cho các bài user xác nhận được phép dùng (nhạc cá nhân).
---

# Skill YT-MP3 — lấy nhạc từ YouTube về thư viện thiệp

Quy trình 2 bước: **thử tải tự động bằng yt-dlp** → nếu YouTube chặn (bot-check / HTTP 429-403, hay gặp trên IP cloud) thì **tải thủ công bằng browser live**.

## 1. Chạy script

```bash
bash ~/workspace/templexa/ops/scripts/get-music.sh "<link-youtube>" "<Ten-File>"
```

- `<link-youtube>`: link user gửi (mọi dạng `youtube.com/watch?v=…`, `youtu.be/…`).
- `<Ten-File>`: tên file đặt theo quy ước thư viện — Title-Case nối gạch ngang, **không** đuôi `.mp3`.
  Ví dụ: `That-May-Man-Sau-Nay`, `Chemtrails-Over-The-Country-Club`.
- Script tự: tải bestaudio → đổi sang mp3 192k bằng ffmpeg → kiểm tra file hợp lệ (ffprobe, thời lượng > 0) → lưu vào
  `Templexa/products/shared/music/wedding/<Ten-File>.mp3`.
- Thành công → in đường dẫn tương đối để gắn vào thiệp: `../../../shared/music/wedding/<Ten-File>.mp3`.

## 2. Nếu script báo thất bại (YouTube chặn CLI)

Đây là trạng thái bình thường trên VM cloud (đã gặp ngày 2026-10-16: yt-dlp bị HTTP 429/403 + yêu cầu xác nhận bot):

1. Mở browser live, vào link YouTube.
2. Tải audio về (dùng công cụ tải của browser, chọn chất lượng cao nhất).
3. Đổi sang mp3 nếu cần: `ffmpeg -i "<file-tai-ve>" -codec:a libmp3lame -q:a 2 "<Ten-File>.mp3"`.
4. Copy vào `Templexa/products/shared/music/wedding/` với đúng tên `<Ten-File>.mp3`.

## 3. Gắn vào thiệp

Trong HTML thiệp, nhạc nền là đường dẫn trực tiếp — tìm chuỗi `../../../shared/music/wedding/<bài-cũ>.mp3` và thay bằng bài mới (xem job `build-bich-thuy.py` dòng 29–30 làm mẫu). Không sửa `products/shared/` ngoài việc thêm file nhạc mới.

## Lưu ý

- Chỉ xử lý các bài user nói rõ được phép dùng / nhạc cá nhân — không tự ý lấy nhạc có bản quyền khi user chưa xác nhận.
- File mp3 trong thư viện là tài sản dùng chung cho mọi thiệp sau này; đặt tên rõ ràng, tránh trùng.
