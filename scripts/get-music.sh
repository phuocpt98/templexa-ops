#!/usr/bin/env bash
# get-music.sh — Tải MP3 từ link YouTube vào thư viện nhạc thiệp Templexa.
#
#   bash get-music.sh "<link-youtube>" "<Ten-File>"
#
# Ví dụ: bash get-music.sh "https://www.youtube.com/watch?v=EDvS-lPPBGs" "Chemtrails-Over-The-Country-Club"
#
# Chỉ dùng cho các bài user xác nhận được phép dùng (nhạc cá nhân).
# Thử yt-dlp trước; nếu YouTube chặn CLI (bot-check / HTTP 429-403 — hay gặp trên IP cloud)
# thì in hướng dẫn tải bằng browser live và thoát mã 2.
set -u

usage() {
  echo "Dùng: bash get-music.sh \"<link-youtube>\" \"<Ten-File>\"" >&2
  echo "  <Ten-File>: Title-Case nối gạch ngang, không đuôi .mp3 (vd: That-May-Man-Sau-Nay)" >&2
  exit 1
}

[ "${1:-}" ] && [ "${2:-}" ] || usage
URL="$1"
NAME="$2"

LIB="$(cd "$(dirname "$0")/../Templexa/products/shared/music/wedding" && pwd)"
OUT="$LIB/${NAME}.mp3"
[ -e "$OUT" ] && { echo "ĐÃ TỒN TẠI: $OUT (xóa tay nếu muốn ghi đè)" >&2; exit 3; }

for bin in yt-dlp ffmpeg ffprobe; do
  command -v "$bin" >/dev/null 2>&1 || { echo "Thiếu công cụ: $bin" >&2; exit 1; }
done

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "→ Đang thử tải bằng yt-dlp..." >&2
if yt-dlp --no-playlist --socket-timeout 25 --retries 1 \
    -x --audio-format mp3 --audio-quality 192K \
    --extractor-args "youtube:player_client=android" \
    -o "$TMP/audio.%(ext)s" "$URL" >/dev/null 2>"$TMP/err.log"; then
  SRC="$(ls "$TMP"/audio.mp3 2>/dev/null | head -1)"
  [ -n "${SRC:-}" ] || { echo "Không tìm thấy file mp3 sau khi tải." >&2; exit 1; }
else
  echo "" >&2
  echo "✗ yt-dlp thất bại — YouTube đang chặn IP này (bot-check / HTTP 429-403)." >&2
  echo "  Làm thủ công bằng browser live (xem skill yt-mp3 bước 2):" >&2
  echo "  1. Mở browser live → vào: $URL" >&2
  echo "  2. Tải audio chất lượng cao nhất, đổi sang mp3 nếu cần:" >&2
  echo "     ffmpeg -i \"<file-tai-ve>\" -codec:a libmp3lame -q:a 2 \"$OUT\"" >&2
  echo "  3. Copy file vào: $LIB/" >&2
  exit 2
fi

DUR="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC" 2>/dev/null || echo 0)"
if ! awk "BEGIN{exit !($DUR > 0)}"; then
  echo "File tải về không hợp lệ (thời lượng = $DUR)." >&2
  exit 1
fi

mv "$SRC" "$OUT"
chmod 644 "$OUT"
SIZE="$(du -h "$OUT" | cut -f1)"

echo "" >&2
echo "✓ XONG: $OUT ($SIZE, $(printf '%.0f' "$DUR")s)" >&2
echo "  Gắn vào thiệp: ../../../shared/music/wedding/${NAME}.mp3" >&2
