/**
 * quay.js — Quay video giới thiệu mẫu thiệp theo kịch bản.
 *
 *   node video-mau-thiep/quay.js <id-mau> [--hd [N]] [--giay N] [--fps N] [--doan N] [--lam-lai] [--tai-font]
 *     <id-mau>    tên file kich-ban/<id-mau>.json (vd gen-269-dusty-rose)
 *     --hd [N]    vẽ ở N× (mặc định 2; máy ít RAM dùng 1.5) rồi thu về 1080×1920 — nét hơn
 *     --giay N    chỉ quay N giây đầu (thử nhanh)
 *     --fps N     số khung/giây (mặc định 30)
 *     --doan N    mỗi đoạn quay N giây trong 1 Chrome mới (mặc định: "doan" trong kịch bản, không có thì 5).
 *                 Đổi được giữa chừng — lần chạy tiếp dùng độ dài mới, phần đã quay giữ nguyên.
 *     --lam-lai   bỏ tiến độ cũ, quay lại từ đầu
 *     --tai-font  chỉ tải font Google của thiệp này vào font-cache/ rồi thoát (cả catalog: tai-font.js)
 *
 * QUAY THEO ĐOẠN + CHẠY TIẾP ĐƯỢC: video chia đoạn N giây, mỗi đoạn mở Chrome mới, quay xong đóng ngay
 * (RAM luôn thấp). Ảnh từng khung + tiến độ lưu ở video/.job-<id>/ (state.json, log.txt, frames/).
 * Máy khởi động lại / Chrome sập → chạy LẠI ĐÚNG LỆNH CŨ là quay tiếp từ đoạn dở.
 * Đoạn sau mở thiệp rồi TUA LẠI kịch bản không chụp (bấm, cuộn, hiệu ứng) tới đúng khung ngắt —
 * đúng toạ độ cuộn và trạng thái. Hoa rơi/ngẫu nhiên và giờ đồng hồ được cố định nên mối nối liền mạch.
 * Đủ mọi đoạn mới ghép video + nhạc 1 lần (nhạc bắt đầu đúng lúc bấm có "nhac": true).
 *
 * Font: Google Fonts luôn đọc từ font-cache/ (lưu trong git), không ra mạng — máy Muse không vào được
 * fonts.googleapis.com. Thiếu font → script báo và DỪNG, không quay ra video sai chữ.
 *
 * Cách quay: KHÔNG ghi màn hình theo thời gian thật. Script đóng băng đồng hồ của trang
 * (setTimeout, requestAnimationFrame, Date, animation CSS) rồi tự đẩy thời gian từng 1/FPS giây,
 * chụp đúng 1 ảnh mỗi khung. Máy chậm hay nhanh thì video vẫn đủ khung đều nhau, cuộn và hiệu ứng
 * đều tăm tắp — không cần bồi khung (minterpolate) nên không nhoè.
 */
const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const FOLDER = __dirname;
const OPS_ROOT = path.join(FOLDER, '..');
// Muse: Templexa nằm trong ops/ · máy chủ shop: Templexa nằm cạnh templexa-ops/
// TEMPLEXA_DIR: trỏ thẳng tới checkout web muốn quay (vd worktree main hiện hành khi ops/Templexa đang ở nhánh job cũ).
const TEMPLEXA = [process.env.TEMPLEXA_DIR, path.join(OPS_ROOT, 'Templexa'), path.join(OPS_ROOT, '..', 'Templexa')]
  .filter(Boolean).find((p) => fs.existsSync(p));
if (!TEMPLEXA) { console.error('LOI: không thấy thư mục Templexa/'); process.exit(1); }
const puppeteer = require(path.join(TEMPLEXA, 'node_modules/puppeteer'));

const args = process.argv.slice(2);
const ID = args.find((a) => !a.startsWith('--') && !/^[\d.]+$/.test(a));
const opt = (k) => (args.includes(k) ? +args[args.indexOf(k) + 1] : 0);
const HD = args.includes('--hd') ? (opt('--hd') || 2) : 1;
const GIAY = opt('--giay');
const TAI_FONT = args.includes('--tai-font');
const LAM_LAI = args.includes('--lam-lai');

const dbg = (...m) => process.env.DEBUG && console.log('[dbg]', ...m);
const FONT_DIR = path.join(FOLDER, 'font-cache');
if (!ID) { console.error('Dùng: node quay.js <id-mau> [--hd [N]] [--giay N] [--doan N] [--lam-lai]'); process.exit(1); }
const CFG = JSON.parse(fs.readFileSync(path.join(FOLDER, 'kich-ban', ID + '.json'), 'utf8'));
// Độ dài 1 đoạn (giây): --doan N > "doan" trong kịch bản > 5. Đổi lúc nào cũng được, kể cả khi đang quay dở.
const DOAN = opt('--doan') || CFG.doan || 5;

const FPS = opt('--fps') || 30, DT = 1000 / FPS;
const PORT = 8791;
const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp',
  '.mp3': 'audio/mpeg', '.svg': 'image/svg+xml', '.json': 'application/json',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.gif': 'image/gif', '.ico': 'image/x-icon',
};

// /Templexa/... → thư mục Templexa, còn lại → templexa-ops/
function resolveFile(urlPath) {
  if (urlPath.startsWith('/Templexa/')) return path.join(TEMPLEXA, urlPath.slice('/Templexa/'.length));
  return path.join(OPS_ROOT, urlPath);
}

function startServer() {
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      try {
        const urlPath = decodeURIComponent(req.url.split('?')[0]);
        const file = urlPath.startsWith('/__anim/')
          ? path.join(ANIM_DIR, urlPath.slice('/__anim/'.length))
          : resolveFile(urlPath);
        if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end('not found'); return; }
        const ext = path.extname(file).toLowerCase();
        const headers = { 'Content-Type': MIME[ext] || 'application/octet-stream' };
        if (ext !== '.html') headers['Cache-Control'] = 'public, max-age=3600';
        res.writeHead(200, headers);
        fs.createReadStream(file).pipe(res);
      } catch (e) { res.writeHead(500); res.end('err'); }
    });
    srv.listen(PORT, '127.0.0.1', () => resolve(srv));
  });
}


// ===== Anh dong GIF/WebP: dong bang/step theo dong ho ao (sua 27/12/2026) =====
// Anh dong khong nam trong document.getAnimations(), dong ho ao khong pause duoc:
// no chay theo thoi gian THAT trong luc chup snapshot (0,1-0,8s that/khung) nen len
// video nhanh gap 7,5-24 lan (may/khinh khi cau gen_370 dao dong nhu tua).
// Fix o tang pipeline: quet anh .gif/.webp dong trong thu muc thiep, trich san tung
// khung tinh + duration bang ffmpeg/ffprobe, luc quay advance() doi src cua <img>
// (va backgroundImage cua phan tu dung anh dong lam CSS background, vd trai tim
// gen_320/gen_321 — bo sung 28/12/2026) sang khung tinh dung thoi gian ao hien
// tai (step theo duration goc).
const ANIM_DIR = path.join(FOLDER, 'video', '.anim-cache');
function probeAnimFrames(file) {
  try {
    const out = execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0',
      '-show_entries', 'frame=duration_time', '-of', 'csv=p=0', file], { encoding: 'utf8' });
    const durs = out.trim().split('\n').map((x) => Math.round(parseFloat(x) * 1000)).filter((x) => x > 0);
    return durs.length > 1 ? durs : null;
  } catch (e) { return null; }
}
function scanAnimatedImages() {
  const map = {}; // urlPath -> {hash, durs:[ms], total}
  const thiepFile = path.join(OPS_ROOT, CFG.thiep).replace(path.join(OPS_ROOT, 'Templexa'), TEMPLEXA);
  const thiepDir = path.dirname(thiepFile);
  const candidates = new Set();
  const walk = (d) => {
    let ents = [];
    try { ents = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
    for (const e of ents) {
      const f = path.join(d, e.name);
      if (e.isDirectory()) walk(f);
      else if (/\.(gif|webp)$/i.test(e.name)) candidates.add(f);
    }
  };
  walk(thiepDir);
  // Anh dong tham chieu ngoai thu muc thiep (vd ../shared/...): quet src/url trong index.html
  try {
    const html = fs.readFileSync(thiepFile, 'utf8');
    for (const m of html.matchAll(/["'(]([^"')\s]+\.(?:gif|webp))(?:\?[^"')\s]*)?["')]/gi)) {
      if (/^https?:/i.test(m[1])) continue;
      candidates.add(path.resolve(thiepDir, decodeURIComponent(m[1])));
    }
  } catch (e) {}
  for (const file of candidates) {
    if (!fs.existsSync(file)) continue;
    const durs = probeAnimFrames(file);
    if (!durs) continue;
    const st = fs.statSync(file);
    const hash = require('crypto').createHash('sha1')
      .update(file + '|' + st.size + '|' + Math.round(st.mtimeMs)).digest('hex').slice(0, 12);
    const dir = path.join(ANIM_DIR, hash);
    const doneMark = path.join(dir, 'done.json');
    // Cache cu co the sai so khung: ffmpeg mac dinh nhan ban khung theo r_frame_rate
    // (vd webp 4 khung/170ms bi trich thanh 20 file, f001-f004 giong het nhau ->
    // anh dong dung cung 1 khung, gen_321 28/12/2026). Trich bang passthrough de
    // moi khung goc ra dung 1 file; cache lech so khung thi trich lai.
    const soFileCache = fs.existsSync(dir)
      ? fs.readdirSync(dir).filter((n) => /^f\d+\.png$/.test(n)).length : 0;
    if (!fs.existsSync(doneMark) || soFileCache !== durs.length) {
      fs.rmSync(dir, { recursive: true, force: true });
      fs.mkdirSync(dir, { recursive: true });
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', file, '-fps_mode', 'passthrough',
        path.join(dir, 'f%03d.png')], { stdio: 'pipe' });
      fs.writeFileSync(doneMark, JSON.stringify({ file, durs }));
    }
    // Khoa khop theo duong dan URL ma trinh duyet se thay (/Templexa/... hoac /video-mau-thiep/...)
    let urlPath = null;
    if (file.startsWith(TEMPLEXA)) urlPath = '/Templexa/' + path.relative(TEMPLEXA, file).split(path.sep).join('/');
    else if (file.startsWith(OPS_ROOT)) urlPath = '/' + path.relative(OPS_ROOT, file).split(path.sep).join('/');
    if (urlPath) map[urlPath] = { hash, durs, total: durs.reduce((a, b) => a + b, 0) };
  }
  return map;
}
let ANIM_MAP = {};
try { ANIM_MAP = scanAnimatedImages(); } catch (e) { console.error('Quet anh dong loi (quay tiep khong dong bang):', e.message); }
if (Object.keys(ANIM_MAP).length) {
  console.log('Anh dong se dong bang theo dong ho ao: ' +
    Object.entries(ANIM_MAP).map(([k, v]) => `${path.basename(k)} (${v.durs.length} khung/${v.total}ms)`).join(', '));
}

// Đồng hồ ảo — chạy trong MỌI khung (sân khấu + iframe thiệp) trước script của trang.
// base: "giờ thật" cố định cho cả lượt quay (mọi đoạn giống nhau → đếm ngược không nhảy ở mối nối).
// Math.random cố định hạt giống → hoa rơi/ngẫu nhiên lặp lại y hệt khi tua lại ở đoạn sau.
const virtualTime = (base) => `(() => {
  const ANIM = ${JSON.stringify(ANIM_MAP)};
  if (window.__vt) return;
  let now = 0, tid = 1, rid = 1, rafs = [], seed = 20261020;
  const timers = new Map(), base = ${base}, ODate = Date, RT = window.setTimeout.bind(window);
  const RAF = window.requestAnimationFrame.bind(window);
  Math.random = () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  function VDate(...a) {
    if (!(this instanceof VDate)) return new ODate(base + now).toString();
    return a.length ? new ODate(...a) : new ODate(base + now);
  }
  VDate.prototype = ODate.prototype; VDate.now = () => base + now; VDate.parse = ODate.parse; VDate.UTC = ODate.UTC;
  window.Date = VDate;
  performance.now = () => now;
  window.setTimeout = (fn, ms, ...a) => { const id = tid++; timers.set(id, { fn, at: now + Math.max(0, +ms || 0), a }); return id; };
  window.setInterval = (fn, ms, ...a) => { const id = tid++, iv = Math.max(4, +ms || 0); timers.set(id, { fn, at: now + iv, iv, a }); return id; };
  window.clearTimeout = window.clearInterval = (id) => timers.delete(id);
  window.requestAnimationFrame = (fn) => { const id = rid++; rafs.push({ id, fn }); return id; };
  window.cancelAnimationFrame = (id) => { rafs = rafs.filter((r) => r.id !== id); };
  const start = new WeakMap();
  const finished = new WeakSet(); // animation WAAPI đã gọi finish() (chỉ 1 lần — xem advance())
  let bgEls = null, bgScan = 0; // phan tu co anh dong lam CSS background (vd trai tim 320/321)
  window.__vt = {
    animUrls: Object.values(ANIM).flatMap((a) => a.durs.map((_, i) => '/__anim/' + a.hash + '/f' + String(i + 1).padStart(3, '0') + '.png')),
    sleep: (ms) => new Promise((r) => RT(r, ms)), // chờ theo đồng hồ THẬT (dùng cho script quay)
    paint: () => new Promise((r) => { RAF(() => r()); RT(r, 120); }), // đợi trình duyệt vẽ 1 lần (lúc tua không chụp)
    advance(ms) {
      const target = now + ms;
      for (let g = 0; g < 5000; g++) {
        let pick = null;
        for (const [id, t] of timers) if (t.at <= target && (!pick || t.at < pick[1].at)) pick = [id, t];
        if (!pick) break;
        const [id, t] = pick;
        now = Math.max(now, t.at);
        if (t.iv) t.at += t.iv; else timers.delete(id);
        try { typeof t.fn === 'function' ? t.fn(...t.a) : (0, eval)(t.fn); } catch (e) {}
      }
      now = target;
      // Step anh dong GIF/WebP theo thoi gian ao: doi src sang khung tinh tuong ung.
      if (Object.keys(ANIM).length && document.images) {
        for (const img of document.images) {
          let key = img.dataset.animKey;
          if (!key) {
            let pn = '';
            try { pn = new URL(img.currentSrc || img.src, location.href).pathname; } catch (e) {}
            key = Object.keys(ANIM).find((k) => pn === k || pn.endsWith(k)) || '';
            img.dataset.animKey = key;
          }
          if (!key) continue;
          const a = ANIM[key];
          let t = a.total > 0 ? now % a.total : 0, idx = 0;
          while (idx < a.durs.length - 1 && t >= a.durs[idx]) { t -= a.durs[idx]; idx++; }
          if (img.dataset.animIdx !== String(idx)) {
            img.dataset.animIdx = String(idx);
            img.src = '/__anim/' + a.hash + '/f' + String(idx + 1).padStart(3, '0') + '.png';
          }
        }
      }
      // Step anh dong lam CSS background (khong phai <img>): quet 1 lan cac phan tu
      // co backgroundImage chua duong dan anh dong, roi doi backgroundImage sang
      // khung tinh theo thoi gian ao (giu nguyen background-size/position/repeat
      // tu CSS goc vi chi ghi de longhand background-image).
      if (Object.keys(ANIM).length && document.querySelectorAll) {
        if (!bgEls || (bgEls.length === 0 && (++bgScan % 60 === 0))) {
          bgEls = [];
          for (const el of document.querySelectorAll('*')) {
            let bg = '';
            try { bg = getComputedStyle(el).backgroundImage || ''; } catch (e) {}
            if (!bg || bg === 'none') continue;
            const key = Object.keys(ANIM).find((k) => bg.includes(k));
            if (key) bgEls.push({ el, key });
          }
        }
        for (const { el, key } of bgEls) {
          const a = ANIM[key];
          let t = a.total > 0 ? now % a.total : 0, idx = 0;
          while (idx < a.durs.length - 1 && t >= a.durs[idx]) { t -= a.durs[idx]; idx++; }
          if (el.dataset.animBgIdx !== String(idx)) {
            el.dataset.animBgIdx = String(idx);
            el.style.backgroundImage = 'url("/__anim/' + a.hash + '/f' + String(idx + 1).padStart(3, '0') + '.png")';
          }
        }
      }
      const list = rafs; rafs = [];
      list.forEach((r) => { try { r.fn(now); } catch (e) {} });
      document.getAnimations().forEach((an) => {
        if (!start.has(an)) { start.set(an, now); an.pause(); }
        an.currentTime = now - start.get(an);
        // Animation WAAPI (element.animate + onfinish — vd gen_313 thả tim mở thiệp):
        // tua bằng pause + đặt currentTime qua hết thời lượng KHÔNG kích hoạt onfinish trong
        // Chrome (đã kiểm chứng) — gọi finish() 1 lần khi vừa chạm mốc kết thúc để callback
        // chạy đúng lúc. Animation lặp vô hạn (endTime = Infinity) không bao giờ chạm mốc.
        try {
          const end = an.effect ? an.effect.getComputedTiming().endTime : null;
          if (!finished.has(an) && an.currentTime !== null && end !== null && an.currentTime >= end) {
            finished.add(an); an.finish();
          }
        } catch (e) {}
      });
    },
  };
})();`;

// ===== Số khung của kịch bản — tính trước, không cần mở trình duyệt
function framePlan() {
  let n = 0;
  for (const st of CFG.timeline) {
    if (st.sleep) n += Math.ceil(st.sleep / DT - 1e-9);
    else if (st.scroll || st.scrollText) n += Math.round(st.ms / DT);
    else if (st.top) n += Math.round(st.top / DT);
  }
  return GIAY ? Math.min(n, Math.round(GIAY * FPS)) : n;
}

// Khung hero: giữa đoạn dừng ngắm ảnh hero sau khi mở thiệp (sleep ngay sau click mở đầu tiên).
// quay.js tự chụp khung này (ẩn nút nhạc nổi + dấu templexa.vn lúc chụp) làm ảnh bìa + 1 giây đầu video.
// Thiệp không có click mở (không có phong bì) thì không có ảnh bìa — giữ hành vi cũ.
let HERO_FRAME = null;
{
  let n = 0, opened = false;
  for (const st of CFG.timeline) {
    if (st.sleep) {
      const k = Math.ceil(st.sleep / DT - 1e-9);
      if (opened && HERO_FRAME === null) HERO_FRAME = n + Math.floor(k / 2);
      n += k;
    } else if (st.scroll || st.scrollText) n += Math.round(st.ms / DT);
    else if (st.top) n += Math.round(st.top / DT);
    if (st.click) opened = true;
  }
  if (GIAY && HERO_FRAME !== null && HERO_FRAME >= Math.round(GIAY * FPS)) HERO_FRAME = null;
}

// ===== Tiến độ (chạy tiếp được sau khi máy khởi động lại)
const JOB = path.join(FOLDER, 'video', '.job-' + ID);
const FRAMES = path.join(JOB, 'frames');
const STATE = path.join(JOB, 'state.json');
const log = (m) => {
  const line = `[${new Date().toISOString().replace('T', ' ').slice(0, 19)}] ${m}`;
  console.log(line); fs.appendFileSync(path.join(JOB, 'log.txt'), line + '\n');
};
const saveState = (st) => fs.writeFileSync(STATE, JSON.stringify(st, null, 2));
const KEY = require('crypto').createHash('sha1').update(JSON.stringify({ CFG, FPS, HD, GIAY, v: 4 })).digest('hex').slice(0, 12);
const frameFile = (i) => path.join(FRAMES, `f${String(i).padStart(5, '0')}.jpg`);

const isFont = (u) => u.startsWith('https://fonts.googleapis.com/') || u.startsWith('https://fonts.gstatic.com/');
const fontFile = (u) => path.join(FONT_DIR, require('crypto').createHash('sha1').update(u).digest('hex').slice(0, 16)
  + (u.includes('fonts.googleapis.com') ? '.css' : '.woff2'));

// Ảnh bản đồ đại diện cố định (vendor/map-placeholder.jpg — bản đồ Q.1, TP.HCM, có ghim).
// Lúc quay chặn hết mạng ngoài nên iframe Google Maps không tải được → trả trang HTML này vào iframe
// để khung bản đồ hiện ảnh đại diện thay vì vỡ. Thiệp thật ngoài đời vẫn giữ bản đồ sống.
// Không có file ảnh thì MAP_HTML = null, giữ hành vi cũ (chặn request).
let MAP_HTML = null;
try {
  MAP_HTML = '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;height:100%;overflow:hidden;background:#e8e8e8}img{width:100%;height:100%;object-fit:cover;display:block}</style></head><body><img src="data:image/jpeg;base64,'
    + fs.readFileSync(path.join(FOLDER, 'vendor', 'map-placeholder.jpg')).toString('base64') + '"></body></html>';
} catch (e) { /* không có ảnh đại diện — giữ hành vi cũ */ }
const isMap = (u) => u.includes('google.com/maps') || u.includes('maps.google.com');

// ===== Một lượt Chrome: mở sân khấu, (khởi động), tua tới khung `from`, chụp tới khung `to`, đóng Chrome.
async function runSegment(state, from, to) {
  const browser = await puppeteer.launch({
    headless: true, protocolTimeout: 600000, // mau nang hd=2 captureScreenshot hay qua 180s mac dinh (191/190/372, 26/12/2026)
    userDataDir: path.join(JOB, 'profile'), // cache ảnh/font giữ lại giữa các đoạn và sau khi máy khởi động lại
    args: ['--no-sandbox', '--no-proxy-server', '--autoplay-policy=no-user-gesture-required', '--hide-scrollbars', '--mute-audio',
      // tiết kiệm RAM trên máy ảo: không dùng /dev/shm, không GPU, gộp tiến trình, tắt dịch vụ nền
      '--disable-dev-shm-usage', '--disable-gpu', '--renderer-process-limit=1', '--disable-site-isolation-trials',
      '--disable-extensions', '--disable-background-networking', '--disable-component-update', '--disable-sync',
      '--disable-default-apps', '--no-first-run', '--disable-features=Translate,MediaRouter,OptimizationHints'],
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: HD });
    await page.evaluateOnNewDocument(virtualTime(state.base));

    // Chỉ cho nạp file local. Google Fonts trả từ font-cache/ (--tai-font: tải thật rồi lưu vào đó).
    // Thư viện JS từ CDN (vd lucide trên unpkg — 14 mẫu catalog dùng) trả từ vendor/ để script khỏi chết vì thiếu lib.
    const missing = new Set();
    const VENDOR_JS = { 'https://unpkg.com/lucide@': path.join(FOLDER, 'vendor', 'lucide.min.js'),
      // gen_212 nạp lucide từ jsdelivr (không phải unpkg) — thiếu là lucide.createIcons() nổ,
      // cả DOMContentLoaded chết theo, phong bì không mở được (phát hiện đêm 12/11).
      'https://cdn.jsdelivr.net/npm/lucide@': path.join(FOLDER, 'vendor', 'lucide-0.344.0.min.js'),
      // gen_229 (khach_2) nap animejs tu jsdelivr — thieu la ca IIFE chet, bia khong mo (26/12/2026).
      'https://cdn.jsdelivr.net/npm/animejs@': path.join(FOLDER, 'vendor', 'anime.iife.min.js') };
    await page.setRequestInterception(true);
    page.on('request', (r) => {
      const u = r.url();
      const vendorKey = Object.keys(VENDOR_JS).find((k) => u.startsWith(k));
      if (vendorKey) {
        return r.respond({ status: 200, body: fs.readFileSync(VENDOR_JS[vendorKey]),
          contentType: 'text/javascript; charset=utf-8' }).catch(() => {});
      }
      if (isFont(u)) {
        const f = fontFile(u);
        // CSS: lược các @font-face có file chữ chưa tải (bộ ký tự ngoài tiếng Việt) — Chrome sẽ không đòi file đó
        const body = !fs.existsSync(f) ? null : f.endsWith('.css')
          ? fs.readFileSync(f, 'utf8').replace(/(\/\*[^*]*\*\/\s*)?@font-face\s*{[^}]*}/g, (blk) => {
            const m = blk.match(/url\((https:\/\/fonts\.gstatic\.com\/[^)]+)\)/);
            return !m || fs.existsSync(fontFile(m[1])) ? blk : '';
          })
          : fs.readFileSync(f);
        if (body) return r.respond({ status: 200, body,
          contentType: f.endsWith('.css') ? 'text/css; charset=utf-8' : 'font/woff2',
          headers: { 'Access-Control-Allow-Origin': '*' } }).catch(() => {});
        if (TAI_FONT) return r.continue().catch(() => {});
        missing.add(u); return r.abort().catch(() => {});
      }
      if (MAP_HTML && isMap(u)) {
        return r.respond({ status: 200, body: MAP_HTML,
          contentType: 'text/html; charset=utf-8' }).catch(() => {});
      }
      const ok = u.startsWith('http://127.0.0.1') || u.startsWith('data:') || u.startsWith('blob:') || u === 'about:blank';
      ok ? r.continue().catch(() => {}) : r.abort().catch(() => {});
    });
    let saved = 0;
    if (TAI_FONT) page.on('response', async (res) => {
      const u = res.url();
      if (!isFont(u) || res.status() !== 200 || fs.existsSync(fontFile(u))) return;
      try { fs.writeFileSync(fontFile(u), await res.buffer()); saved++; } catch (e) {}
    });

    const qs = new URLSearchParams({
      nen: '/video-mau-thiep/' + CFG.nen, thiep: '/' + CFG.thiep, 'tieu-de': CFG.tieuDe,
      'gioi-thieu': CFG.gioiThieu, 'vi-tri': CFG.viTriWeb, rong: String(CFG.rong || 414),
    });
    const STAGE = `http://127.0.0.1:${PORT}/video-mau-thiep/san-khau.html?${qs}`;
    const thiepMark = '/' + CFG.thiep.split('/').slice(-2, -1)[0] + '/';

    const advance = async (ms) => {
      // chỉ khung của trang local — khung trống/bị chặn (vd iframe bản đồ) gọi vào sẽ treo mãi
      for (const f of page.frames()) {
        if (f.url().startsWith('http://127.0.0.1')) await f.evaluate((m) => window.__vt && window.__vt.advance(m), ms).catch(() => {});
      }
    };
    const openStage = async () => {
      // Không dùng networkidle0: thiệp có <audio preload="auto"> (vd gen_182) giữ request mp3 mở
      // mãi khi bật request interception → networkidle0 không bao giờ dứt (đã dính đêm 08/11).
      // domcontentloaded + vòng poll bên dưới (chờ iframe + phần tử "cho" + document.fonts.ready) đủ chắc.
      dbg('goto'); await page.goto(STAGE, { waitUntil: 'domcontentloaded', timeout: 90000 }); dbg('loaded');
      for (let i = 0; i < 60; i++) {
        const f = page.frames().find((fr) => fr.url().includes(thiepMark));
        if (f && await f.evaluate((s) => !!document.querySelector(s), CFG.cho || 'body').catch(() => false)) {
          await f.evaluate(() => document.fonts.ready);
          if (CFG.css) await f.evaluate((css) => { const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st); }, CFG.css).catch(() => {});
          // Nap san khung tinh anh dong de doi src khong bi cham/nhay khung trang
          await f.evaluate(() => Promise.race([
            Promise.all((window.__vt.animUrls || []).map((u) => new Promise((r) => { const im = new Image(); im.onload = im.onerror = r; im.src = u; }))),
            window.__vt.sleep(8000)])).catch(() => {});
          for (let k = 0; k < 30; k++) await advance(DT); // 1 giây ảo cho trang ổn định
          return f;
        }
        await new Promise((r) => setTimeout(r, 500));
      }
      throw new Error('Không thấy iframe thiệp ' + thiepMark);
    };
    const waitImages = (f) => f.evaluate(() => Promise.race([ // ảnh lazy chưa nạp thì decode() chờ mãi — giới hạn 8 giây
      Promise.all([...document.images].map((im) => im.decode().catch(() => {}))), window.__vt.sleep(8000)])).catch(() => {});

    let frame = await openStage();
    // Vòng khởi động (1 lần cho cả lượt quay — cache nằm trong profile/): mở thiệp, cuộn hết để ảnh/font nạp.
    if (!state.warm || TAI_FONT) {
      log('Vong khoi dong: nap san anh/font...');
      const firstClick = CFG.timeline.find((s) => s.click);
      if (firstClick) await frame.evaluate((s) => { const el = document.querySelector(s); if (el) { const r = el.getBoundingClientRect(); const o = { bubbles: true, cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2, pointerId: 1, pointerType: 'touch', isPrimary: true }; el.dispatchEvent(new PointerEvent('pointerdown', o)); el.dispatchEvent(new MouseEvent('mousedown', o)); el.dispatchEvent(new PointerEvent('pointerup', o)); el.dispatchEvent(new MouseEvent('mouseup', o)); el.click(); } }, firstClick.click).catch(() => {});
      for (let k = 0; k < 60; k++) await advance(DT);
      const H = await frame.evaluate(() => document.documentElement.scrollHeight);
      for (let y = 0; y <= H; y += 400) { await frame.evaluate((v) => window.scrollTo(0, v), y); await advance(DT); }
      await waitImages(frame);
      if (TAI_FONT) { await new Promise((r) => setTimeout(r, 1500)); console.log(`Da luu ${saved} file font moi vao font-cache/ — nho commit.`); return; }
      if (missing.size) {
        throw Object.assign(new Error(`Thiếu ${missing.size} file font trong font-cache/ (vd ${[...missing][0]}).\n`
          + `Nhờ chủ shop chạy trên máy có mạng: node video-mau-thiep/tai-font.js  rồi commit font-cache/.`), { fatal: true });
      }
      state.warm = true; saveState(state);
      frame = await openStage();
    }

    // ===== Chạy kịch bản: khung < from → TUA (không chụp, chỉ đợi trình duyệt vẽ để hiệu ứng cuộn kích hoạt đúng);
    // from ≤ khung < to → CHỤP ra frames/; tới `to` thì dừng.
    const cdp = await page.createCDPSession();
    const HERO_RAW = path.join(JOB, 'hero-raw.jpg');
    let heroDone = fs.existsSync(HERO_RAW); // chạy tiếp đoạn sau: ảnh hero đã chụp ở đoạn 1 thì thôi
    const STOP = Symbol('stop');
    let n = 0, nhacMs = null, imagesReady = from === 0;
    const t0 = Date.now();
    const step = async () => {
      if (n >= to) throw STOP;
      await advance(DT);
      if (n < from) await frame.evaluate(() => window.__vt.paint()).catch(() => {});
      else {
        if (!imagesReady) { await waitImages(frame); imagesReady = true; }
        const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 90, optimizeForSpeed: true,
          clip: { x: 0, y: 0, width: 1080, height: 1920, scale: HD } }); // phải ghi scale thì Chrome mới chụp đúng độ phân giải --hd
        fs.writeFileSync(frameFile(n), Buffer.from(data, 'base64'));
        // Ảnh hero sạch làm bìa + 1 giây đầu: ẩn nút nhạc nổi (position:fixed) trong iframe
        // và dấu templexa.vn trên sân khấu, chụp xong khôi phục ngay — khung video không ảnh hưởng.
        if (!heroDone && HERO_FRAME !== null && n >= HERO_FRAME) {
          heroDone = true;
          try {
            await page.evaluate(() => { const d = document.getElementById('dau-an'); if (d) d.style.visibility = 'hidden'; }).catch(() => {});
            await frame.evaluate(() => {
              const an = [];
              document.querySelectorAll('body *').forEach((el) => {
                if (getComputedStyle(el).position === 'fixed') { an.push(el); el.style.visibility = 'hidden'; }
              });
              window.__heroAn = an;
            }).catch(() => {});
            await frame.evaluate(() => window.__vt.paint()).catch(() => {});
            const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92,
              clip: { x: 0, y: 0, width: 1080, height: 1920, scale: HD } });
            fs.writeFileSync(HERO_RAW, Buffer.from(shot.data, 'base64'));
            log(`Anh hero chup o ${(n / FPS).toFixed(1)}s`);
          } catch (e) { log('Chup anh hero loi (bo qua, dung bia cu): ' + e.message); }
          await frame.evaluate(() => { (window.__heroAn || []).forEach((el) => { el.style.visibility = ''; }); }).catch(() => {});
          await page.evaluate(() => { const d = document.getElementById('dau-an'); if (d) d.style.visibility = ''; }).catch(() => {});
        }
      }
      n++;
    };
    const ease = (p) => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
    // cham=true: cuộn chậm tuyến tính (tốc độ đều, không ease) — kiểu auto-scroll cho video mới:
    // mỗi bước nhảy chỉ vài px/khung, người xem kịp đọc theo. Dùng với ms dài (8000–15000ms/đoạn).
    const scrollTo = async (findSrc, ms, cham) => {
      const [y0, y1] = await frame.evaluate((src) => {
        // Mẫu cuộn bằng body (vd gen_198) thì window.scrollTo vô hiệu — tự chọn phần tử cuộn thật.
        // Mẫu cuộn trong khung chứa riêng (vd gen_369: trang cao đúng 1 màn, nội dung cuộn trong div)
        // thì tìm tổ tiên cuộn được của phần tử đích.
        const de = document.documentElement, bd = document.body;
        let sc = (bd && bd.scrollHeight - bd.clientHeight > de.scrollHeight - de.clientHeight) ? bd : de;
        const el = src ? (0, eval)(src)() : null;
        if (el && sc.scrollHeight - sc.clientHeight < 50) {
          for (let a = el.parentElement; a && a !== bd; a = a.parentElement) {
            const oy = getComputedStyle(a).overflowY;
            if ((oy === 'auto' || oy === 'scroll') && a.scrollHeight - a.clientHeight > 50) { sc = a; break; }
          }
        }
        window.__scroller = sc;
        const cur = sc.scrollTop;
        const max = sc.scrollHeight - sc.clientHeight;
        if (!src) return [cur, 0]; // null = về đầu trang
        const to = !el ? cur : (sc === de || sc === bd)
          ? el.getBoundingClientRect().top + cur - 40
          : el.getBoundingClientRect().top - sc.getBoundingClientRect().top + cur - 40;
        return [cur, Math.max(0, Math.min(max, to))];
      }, findSrc);
      const steps = Math.round(ms / DT);
      for (let i = 1; i <= steps; i++) {
        if (n >= to) throw STOP;
        const p = i / steps;
        await frame.evaluate((y) => { const sc = window.__scroller || document.documentElement; sc.scrollTo({ top: y, behavior: 'instant' }); }, y0 + (y1 - y0) * (cham ? p : ease(p)));
        await step();
      }
    };
    try {
      for (const st of CFG.timeline) {
        if (st.sleep) { for (let k = Math.ceil(st.sleep / DT - 1e-9); k > 0; k--) await step(); }
        else if (st.click) {
          await frame.evaluate((s) => { const el = document.querySelector(s); if (el) { const r = el.getBoundingClientRect(); const o = { bubbles: true, cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2, pointerId: 1, pointerType: 'touch', isPrimary: true }; el.dispatchEvent(new PointerEvent('pointerdown', o)); el.dispatchEvent(new MouseEvent('mousedown', o)); el.dispatchEvent(new PointerEvent('pointerup', o)); el.dispatchEvent(new MouseEvent('mouseup', o)); el.click(); } }, st.click).catch(() => {});
          if (st.nhac && nhacMs === null) nhacMs = Math.round(n * DT);
        } else if (st.type) {
          // Go ma vao o input (vd khoa ngay sinh gen_231): dien tung o + ban input/change.
          await frame.evaluate((sel, text) => { const els = [...document.querySelectorAll(sel)];
            els.forEach((el, i) => { el.focus(); el.value = text[i] || '';
              el.dispatchEvent(new Event('input', { bubbles: true }));
              el.dispatchEvent(new Event('change', { bubbles: true })); }); }, st.type, st.text || '').catch(() => {});
        } else if (st.scroll) await scrollTo(`() => document.querySelector(${JSON.stringify(st.scroll)})`, st.ms, st.cham);
        else if (st.scrollText) await scrollTo(`() => [...document.querySelectorAll(${JSON.stringify(st.scrollText[0])})].find((h) => h.textContent.includes(${JSON.stringify(st.scrollText[1])}))`, st.ms, st.cham);
        else if (st.top) await scrollTo(null, st.top);
        else if (st.endcard) await page.evaluate(() => window.hienManKet());
      }
    } catch (e) { if (e !== STOP) throw e; }
    if (nhacMs !== null) state.nhacMs = nhacMs;
    return { ms: Math.round((Date.now() - t0) / Math.max(1, to - from)) };
  } finally {
    await browser.close().catch(() => {});
  }
}

(async () => {
  const srv = await startServer();
  const T_START = Date.now();
  try {
    fs.mkdirSync(FONT_DIR, { recursive: true });
    if (LAM_LAI) fs.rmSync(JOB, { recursive: true, force: true });
    fs.mkdirSync(FRAMES, { recursive: true });
    let state = fs.existsSync(STATE) ? JSON.parse(fs.readFileSync(STATE, 'utf8')) : null;
    if (state && state.key !== KEY) {
      console.log('Kich ban / tuy chon da doi so voi luot quay do — quay lai tu dau.');
      fs.rmSync(JOB, { recursive: true, force: true }); fs.mkdirSync(FRAMES, { recursive: true }); state = null;
    }
    const total = framePlan();
    if (!state) { state = { key: KEY, base: Date.now(), total, done: 0, warm: false, nhacMs: null }; saveState(state); }
    if (TAI_FONT) { await runSegment(state, 0, 0); fs.rmSync(JOB, { recursive: true, force: true }); return; }

    const per = Math.round(DOAN * FPS);
    if (state.done > 0) log(`Chay tiep: da xong ${state.done}/${total} khung (${(state.done / FPS).toFixed(1)}s)`);
    else log(`Bat dau: ${total} khung = ${(total / FPS).toFixed(1)}s, moi doan ${DOAN}s, hd=${HD}`);
    while (state.done < total) {
      const from = state.done;
      const to = total - (from + per) < per / 2 ? total : from + per; // phần thừa ngắn gộp vào đoạn cuối
      for (let lan = 1; ; lan++) {
        try {
          const r = await runSegment(state, from, to);
          state.done = to; saveState(state);
          log(`Doan ${(from / FPS).toFixed(1)}–${(to / FPS).toFixed(1)}s xong (${r.ms} ms/khung) — ${state.done}/${total}`);
          break;
        } catch (e) {
          log(`Doan ${(from / FPS).toFixed(1)}s loi lan ${lan}: ${e.message}`);
          if (e.fatal || lan >= 3) throw new Error(e.fatal ? e.message : 'Doan loi 3 lan — chay lai dung lenh cu de quay tiep tu doan nay.');
        }
      }
    }

    // ===== Đủ mọi đoạn → ghép video + nhạc 1 lần (Chrome đã đóng, chỉ còn ffmpeg; -threads 2 cho nhẹ RAM)
    const dur = total / FPS;
    const out = path.join(FOLDER, 'video', ID + '.mp4');
    const delay = state.nhacMs || 0;
    const ff = ['-y', '-framerate', String(FPS), '-i', path.join(FRAMES, 'f%05d.jpg')];
    // Nhạc thương hiệu (quy trình mới từ lô đêm 12/11): "nhacVideo" thay nhạc của thiệp,
    // "nhacTu" = giây bắt đầu điệp khúc — cắt trước rồi lặp cho đủ độ dài video.
    // Không có nhacVideo thì dùng "nhac" của thiệp như cũ.
    // Nhạc ngắn hơn video (vd nhạc riêng của mẫu chỉ ~12 giây) thì -shortest cắt video — lặp nhạc cho đủ độ dài video.
    const nhacSrc = CFG.nhacVideo || CFG.nhac;
    let nhacPath = nhacSrc ? path.join(OPS_ROOT, nhacSrc).replace(path.join(OPS_ROOT, 'Templexa'), TEMPLEXA) : null;
    if (nhacPath && CFG.nhacVideo && CFG.nhacTu) {
      const trim = path.join(JOB, 'nhac-trim.mp3');
      execFileSync('ffmpeg', ['-y', '-ss', String(CFG.nhacTu), '-i', nhacPath, '-c:a', 'libmp3lame', '-q:a', '2', trim], { stdio: 'pipe' });
      nhacPath = trim;
      log(`Nhac thuong hieu: ${CFG.nhacVideo} — cat tu ${CFG.nhacTu}s (diep khuc)`);
    }
    if (nhacPath) ff.push('-stream_loop', '-1', '-i', nhacPath,
      '-af', `adelay=${delay}|${delay},volume=0.5,afade=t=out:st=${Math.max(0, dur - 2.5).toFixed(2)}:d=2.5`,
      '-c:a', 'aac', '-b:a', '160k', '-shortest');
    ff.push('-vf', 'scale=1080:1920:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M',
      '-profile:v', 'high', '-threads', '2', '-r', String(FPS), '-movflags', '+faststart', out);
    log('Ghep video + nhac...');
    execFileSync('ffmpeg', ff, { stdio: 'pipe' });
    log(`XONG: ${out} (${dur.toFixed(1)}s, tong ${Math.round((Date.now() - T_START) / 1000)}s lan chay nay)`);

    // Ảnh bìa hero + 1 giây đầu (quy trình mới từ lô đêm 12/11): ảnh hero sạch + chữ TEMPLEXA to.
    // Cover dùng làm ảnh bìa IG/Threads; 1 giây đầu mờ dần để Facebook tự chọn đúng khung hero làm thumbnail
    // (không đảm bảo 100%). Lỗi ở bước này thì giữ nguyên video đã ghép, không hỏng cả lượt quay.
    try {
      const HERO_RAW2 = path.join(JOB, 'hero-raw.jpg');
      const COVER = path.join(FOLDER, 'video', ID + '-cover.jpg');
      if (fs.existsSync(HERO_RAW2)) {
        const FONT = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf']
          .find((f) => fs.existsSync(f));
        if (!FONT) throw new Error('khong thay font Bold tren may');
        execFileSync('ffmpeg', ['-y', '-i', HERO_RAW2, '-vf',
          `scale=1080:1920:flags=lanczos,drawbox=x=0:y=1690:w=1080:h=230:color=black@0.45:t=fill,drawtext=fontfile=${FONT}:text='TEMPLEXA':fontsize=110:fontcolor=white:borderw=3:bordercolor=black@0.6:shadowcolor=black@0.8:shadowx=4:shadowy=4:x=(w-text_w)/2:y=1705,drawtext=fontfile=${FONT}:text='templexa.vn':fontsize=50:fontcolor=white:borderw=2:bordercolor=black@0.6:shadowcolor=black@0.8:shadowx=3:shadowy=3:x=(w-text_w)/2:y=1835`,
          '-frames:v', '1', '-q:v', '2', COVER], { stdio: 'pipe' });
        log(`Anh bia: ${COVER}`);
        const tmp = path.join(FOLDER, 'video', ID + '.tmp.mp4');
        execFileSync('ffmpeg', ['-y', '-i', out, '-loop', '1', '-t', '1', '-i', COVER, '-filter_complex',
          '[1:v]format=rgba,fade=t=out:st=0.5:d=0.5,format=yuva420p[ov];[0:v][ov]overlay=0:0:eof_action=pass[v]',
          '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M',
          '-profile:v', 'high', '-threads', '2', '-r', String(FPS), '-movflags', '+faststart', '-c:a', 'copy', tmp], { stdio: 'pipe' });
        fs.renameSync(tmp, out);
        log('Da chen 1 giay dau (anh hero + TEMPLEXA, mo dan 0,5s)');
      } else log('Khong co anh hero — giu video khong co 1 giay dau (kiem tra kich ban co click mo khong)');
    } catch (e) { log('Anh bia / 1 giay dau loi (giu video goc): ' + e.message); }
    fs.rmSync(JOB, { recursive: true, force: true }); // xong hẳn mới xoá ảnh tạm + tiến độ
  } finally {
    srv.close();
  }
})().catch((e) => { console.error('LOI:', e.message); process.exit(1); });
