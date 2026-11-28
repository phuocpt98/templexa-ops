#!/usr/bin/env node
/**
 * node scripts/delivery.js check <job>        # trước khi deploy, kiểm tất cả thiệp trong đơn
 * node scripts/delivery.js preview <job>      # sau deploy nhánh job, chỉ in link xem thử
 * node scripts/delivery.js production <job>   # sau deploy main, chỉ in link chính thức khi đúng bản
 *
 * Kiểm tra đường tắt, cấu hình trỏ đúng thiệp và ảnh share. Không thay thế kiểm tra giao diện/RSVP/Sheet.
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const C = require('./lib/core');
const { routeFor, targetFor, findEntry, PRODUCTION } = require('./lib/card-links');

function read(file) {
    const abs = C.abs(file);
    if (!fs.existsSync(abs) || !fs.statSync(abs).isFile()) throw new Error('Thiếu file: ' + file);
    return fs.readFileSync(abs);
}

function inspect(job) {
    const cards = job.cards || [];
    if (!cards.length) throw new Error('Đơn chưa có thiệp.');
    if (job.sides === 'rieng-2-nha' && !['nha-trai', 'nha-gai'].every(key => cards.some(card => card.key === key))) {
        throw new Error('Thiệp kép phải có cả thiệp nha-trai và nha-gai.');
    }
    const seen = new Set();
    return cards.map(card => {
        const route = routeFor(job, card);
        const target = targetFor(card);
        const cover = path.posix.dirname(target) + '/og-cover.jpg';
        if (card.shortlink?.url !== route.url) throw new Error('Chưa tạo đường tắt cho ' + card.key + '. Chạy shortlink.js.');
        if (seen.has(route.pathname)) throw new Error('Hai thiệp dùng chung đường tắt: ' + route.pathname);
        seen.add(route.pathname);
        const config = route.type + '/config.js';
        const cfg = read(config).toString();
        const entry = findEntry(cfg, route.slug);
        if (entry?.src !== '../../' + target) throw new Error('Đường tắt không trỏ đúng thiệp: ' + route.pathname);
        const loader = read(route.pathname + 'index.html');
        const version = /src="\.\.\/config\.js(\?v=[\w-]+)?"/.exec(loader.toString());
        if (!version || !loader.includes('content="noindex') || !loader.includes('<iframe')) {
            throw new Error('Loader thiếu config.js, noindex hoặc iframe: ' + route.pathname);
        }
        return {
            label: card.label || (card.key === 'main' ? 'Thiệp chung' : card.key),
            route, target, config, configQuery: version[1] || '',
            entry: cfg.slice(entry.start, entry.stop), loader, html: read(target), cover, image: read(cover),
        };
    });
}

async function get(origin, pathname) {
    const res = await fetch(origin + pathname, { cache: 'no-store', signal: AbortSignal.timeout(12000) });
    if (!res.ok || new URL(res.url).origin !== origin) {
        throw new Error(`Không mở được đúng môi trường: ${pathname} (HTTP ${res.status})`);
    }
    return Buffer.from(await res.arrayBuffer());
}

async function verify(origin, card) {
    const { route, target, config, configQuery, cover } = card;
    const [loader, html, cfgBuf, image] = await Promise.all([
        get(origin, route.pathname), get(origin, '/' + target),
        get(origin, '/' + config + configQuery), get(origin, '/' + cover),
    ]);
    const cfg = cfgBuf.toString();
    const entry = findEntry(cfg, route.slug);
    if (!loader.equals(card.loader) || !html.equals(card.html) || !image.equals(card.image) ||
        !entry || cfg.slice(entry.start, entry.stop) !== card.entry) {
        throw new Error('Bản đang chạy chưa khớp bản trong thư mục làm việc: ' + route.pathname);
    }
}

async function main() {
    const [phase, id] = process.argv.slice(2);
    if (!['check', 'preview', 'production'].includes(phase) || !id) {
        throw new Error('Cách dùng: node scripts/delivery.js <check|preview|production> <job>');
    }
    const cards = inspect(C.loadJob(id));
    if (phase === 'check') return C.ok('Đã kiểm tra đường tắt và ảnh share của ' + cards.length + ' thiệp. Chưa xuất bản.');
    const branch = execFileSync('git', ['branch', '--show-current'], { cwd: C.TPX, encoding: 'utf8' }).trim();
    if (phase === 'production' && branch !== 'main') throw new Error('Chỉ kiểm tra bàn giao trên nhánh main.');
    if (phase === 'preview' && !/^job-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(branch)) {
        throw new Error('Bản xem thử phải chạy trên nhánh job-<slug>.');
    }
    const origin = phase === 'production' ? PRODUCTION : 'https://' + branch + '.templexa.pages.dev';
    await Promise.all(cards.map(card => verify(origin, card)));
    console.log(phase === 'production' ? 'LINK CHÍNH THỨC — CÓ THỂ GỬI KHÁCH' : 'LINK XEM THỬ — CHƯA GỬI KHÁCH');
    for (const card of cards) console.log(card.label + ' — ' + origin + card.route.pathname);
}

main().catch(err => C.die(err.message));
