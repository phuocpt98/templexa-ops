#!/usr/bin/env node
/**
 * shortlink.js — Tạo đường dẫn gửi khách: templexa.vn/<wedding|event|birthday>/<slug>/
 *
 *   node scripts/shortlink.js <job> --title "Tiêu đề khi share" --desc "Mô tả khi share"
 *                            [--card <key>] [--type wedding|event|birthday] [--slug <slug>] [--update]
 *
 * Làm 2 việc:
 *   1. Thêm entry vào <type>/config.js (slug → thiệp trong products/ + OG meta)
 *   2. Tạo <type>/<slug>/index.html (iframe loader) với OG tĩnh cho Zalo/Facebook.
 * Trang luôn có noindex; _headers đã chặn index /wedding/* /event/* /birthday/*.
 * --update: slug đã có → ghi đè entry + meta (dùng khi đổi tiêu đề/ảnh share).
 * Ảnh share dùng og-cover.jpg của thiệp → chạy og-cover.js trước hoặc sau đều được.
 */
const fs = require('fs');
const path = require('path');
const { createHash } = require('crypto');
const { Script } = require('vm');
const C = require('./lib/core');
const { routeFor, targetFor, findEntry, PRODUCTION } = require('./lib/card-links');

const { pos, opt } = C.parseArgs();
const j = C.loadJob(pos[0]);
const card = C.getCard(j, opt.card);
let route, target;
try {
    route = routeFor(j, card, { type: opt.type, slug: opt.slug === undefined ? undefined : C.slugify(opt.slug === true ? '' : opt.slug) });
    target = targetFor(card);
} catch (err) { C.die(err.message); }
const { type, slug, url } = route;
if (!fs.existsSync(C.abs(target))) C.die('Không tìm thấy file thiệp: ' + target);
const title = opt.title || card.share?.title, desc = opt.desc || card.share?.description;
if (typeof title !== 'string' || !title.trim() || typeof desc !== 'string' || !desc.trim()) C.die('Thiếu --title và --desc (chữ hiện khi gửi link qua Zalo/Facebook).');

const typeDir = path.join(C.TPX, type);
const cfgPath = path.join(typeDir, 'config.js');
let cfg = fs.readFileSync(cfgPath, 'utf8');
let existing;
try { existing = findEntry(cfg, slug); } catch (err) { C.die(err.message); }
const dir = path.join(typeDir, slug);
const loader = path.join(dir, 'index.html');
const src = '../../' + target;
if (existing && existing.src !== src) C.die(`Slug "${slug}" đã trỏ tới thiệp khác. Không được ghi đè, kể cả với --update.`);
if (!existing && fs.existsSync(dir)) C.die(`Thư mục ${type}/${slug}/ đã tồn tại nhưng không có cấu hình tương ứng. Kiểm tra trước khi sửa.`);
if (existing && !opt.update && card.shortlink?.slug !== slug) C.die(`Slug "${slug}" đã tồn tại. Dùng --update chỉ khi đã xác nhận đây là cùng thiệp.`);

const q = s => JSON.stringify(s);
const img = '../../' + path.posix.dirname(target) + '/og-cover.jpg';
const block = `    '${slug}': {\n        src: '${src}',\n        title: ${q(title)},\n        description: ${q(desc)},\n        image: '${img}',\n    },`;
if (existing) {
    cfg = cfg.slice(0, existing.start) + block + cfg.slice(existing.stop);
} else {
    const end = cfg.lastIndexOf('};');
    if (end < 0) C.die('Không đọc được cấu trúc ' + type + '/config.js');
    cfg = cfg.slice(0, end).replace(/\s*$/, '\n\n') + block + '\n' + cfg.slice(end);
}
try { new Script(cfg, { filename: cfgPath }); } catch (err) { C.die('Config đường tắt không hợp lệ: ' + err.message); }

// Giữ loader cũ khi sửa một link đã tồn tại. Với link mới dùng cùng một cấu trúc.
let html = fs.existsSync(loader) ? fs.readFileSync(loader, 'utf8') : `<!doctype html>
<html lang="vi">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="robots" content="noindex, nofollow">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Templexa">
    <meta name="twitter:card" content="summary_large_image">
    <title>Thiệp online Templexa</title>
    <style>
        html, body { width: 100%; height: 100%; margin: 0; overflow: hidden; }
        iframe { display: block; width: 100%; height: 100%; border: 0; }
    </style>
</head>
<body>
    <iframe id="f" title="Thiệp online" allowfullscreen allow="autoplay"></iframe>
    <script src="../config.js"></script>
    <script>
        (() => {
            const entry = ${type.toUpperCase()}[${JSON.stringify(slug)}];
            if (!entry || !entry.src) {
                document.body.textContent = 'Không tìm thấy thiệp. Vui lòng kiểm tra lại đường dẫn.';
                return;
            }
            const src = new URL(entry.src, new URL(${JSON.stringify(route.pathname)}, location.origin));
            src.search = location.search;
            src.hash = location.hash;
            document.getElementById('f').src = src.href;
        })();
    </script>
</body>
</html>
`;
const esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
const cover = path.posix.dirname(target) + '/og-cover.jpg';
const version = file => createHash('sha256').update(file).digest('hex').slice(0, 12);
const imgAbs = PRODUCTION + '/' + cover + (fs.existsSync(C.abs(cover)) ? '?v=' + version(fs.readFileSync(C.abs(cover))) : '');
const setMeta = (attr, k, v) => {
    const re = new RegExp(`(<meta\\s+${attr}="${k}"\\s+content=")[^"]*(")`);
    html = re.test(html) ? html.replace(re, (_, before, after) => before + esc(v) + after) : html.replace('</head>', () => `    <meta ${attr}="${k}" content="${esc(v)}">\n</head>`);
};
html = html.replace(/<title>[\s\S]*?<\/title>/, () => `<title>${esc(title)}</title>`);
setMeta('name', 'description', desc);
setMeta('property', 'og:title', title); setMeta('property', 'og:description', desc);
setMeta('property', 'og:image', imgAbs); setMeta('property', 'og:url', url);
setMeta('name', 'twitter:title', title); setMeta('name', 'twitter:description', desc); setMeta('name', 'twitter:image', imgAbs);
if (!/name="robots"/.test(html)) html = html.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">');
html = html.replace(/(\.\.\/config\.js)(\?v=[\w-]+)?/, (_, src) => src + '?v=' + version(cfg));
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(loader, html);
fs.writeFileSync(cfgPath, cfg);

card.share = { title, description: desc };
card.shortlink = { type, slug, url };
C.stepDone(j, 'shortlink:' + card.key, url);
C.ok(`${existing ? 'Cập nhật' : 'Tạo'} đường tắt: ${route.pathname} (chưa xác nhận đã xuất bản)`);
if (!fs.existsSync(C.abs(card.folder + 'og-cover.jpg'))) console.log('! Chưa có og-cover.jpg — chạy: node scripts/og-cover.js ' + j.id + (j.cards.length > 1 ? ' --card ' + card.key : ''));
