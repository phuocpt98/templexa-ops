const assert = require('node:assert/strict');
const { test } = require('node:test');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const vm = require('node:vm');
const { spawnSync } = require('node:child_process');
const { routeFor, typeForOccasion, targetFor } = require('../scripts/lib/card-links');

test('routes follow occasion rather than source template or stored kind', () => {
    assert.equal(typeForOccasion('dam-ngo'), 'wedding');
    assert.equal(typeForOccasion('an-hoi'), 'wedding');
    assert.equal(typeForOccasion('birthday'), 'birthday');
    assert.equal(typeForOccasion('thoi-noi'), 'event');
    assert.equal(typeForOccasion('day-thang'), 'event');
    const job = { occasion: 'wedding', slug: 'don-thu', kind: 'event' };
    assert.equal(routeFor(job, { key: 'nha-gai', shortlink: {} }).pathname, '/wedding/don-thu-nha-gai/');
    assert.throws(() => routeFor(job, { key: 'main' }, { type: 'event' }), /phải dùng \/wedding\//);
    assert.throws(() => routeFor(job, { key: 'main', shortlink: { type: 'event', slug: 'don-thu' } }), /Giữ link cũ/);
    assert.throws(() => routeFor(job, { key: 'main' }, { slug: '../test' }), /không hợp lệ/);
    assert.throws(() => targetFor({ folder: './products/Invitation/Wedding/gen_original/', entry: 'index.html' }), /thiệp khách/);
});

test('double wedding generates stable routes, forwards guest query and detects incomplete handoff', t => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), 'tpx-test-'));
    t.after(() => fs.rmSync(root, { recursive: true, force: true }));
    const ops = path.join(root, 'ops');
    const site = path.join(root, 'Templexa');
    fs.mkdirSync(ops);
    fs.cpSync(path.join(__dirname, '../scripts'), path.join(ops, 'scripts'), { recursive: true });
    const write = (file, body) => {
        fs.mkdirSync(path.dirname(file), { recursive: true });
        fs.writeFileSync(file, body);
    };
    const job = {
        id: '2026-11-28_don-thu', slug: 'don-thu', customer: 'Đơn thử', kind: 'wedding',
        occasion: 'wedding', sides: 'rieng-2-nha', status: 'dang-lam',
        cards: ['nha-trai', 'nha-gai'].map(key => ({
            key, folder: './products/Invitation/Wedding/khach_don-thu-' + key + '/',
            entry: 'index.html', shortlink: {},
        })),
    };
    write(path.join(site, 'package.json'), '{}');
    write(path.join(site, 'assets/js/data.js'), '');
    const cfgPath = path.join(site, 'wedding/config.js');
    write(cfgPath, 'var WEDDING = {\n};\n');
    const manifest = path.join(ops, 'jobs', job.id, 'job.json');
    write(manifest, JSON.stringify(job));
    for (const card of job.cards) {
        write(path.join(site, card.folder, 'index.html'), '<html lang="vi"><title>Thiệp thử</title></html>');
        write(path.join(site, card.folder, 'og-cover.jpg'), 'fixture-image');
    }
    const run = (script, ...args) => spawnSync(process.execPath, [path.join(ops, 'scripts', script + '.js'), ...args],
        { encoding: 'utf8', env: { ...process.env, TEMPLEXA_DIR: site } });
    const make = (key, ...extra) => run('shortlink', job.id, '--card', key, '--title', 'Mừng cưới $&', '--desc', 'Trân trọng mời bạn', ...extra);

    assert.equal(make('nha-trai').status, 0);
    const incomplete = run('delivery', 'check', job.id);
    assert.equal(incomplete.status, 1);
    assert.match(incomplete.stderr, /Chưa tạo đường tắt cho nha-gai/);
    assert.equal(make('nha-gai').status, 0);
    const cfg = fs.readFileSync(cfgPath, 'utf8');
    const loaderPath = path.join(site, 'wedding/don-thu-nha-gai/index.html');
    const loader = fs.readFileSync(loaderPath, 'utf8');
    assert.match(loader, /<title>Mừng cưới \$&amp;<\/title>/);
    assert.equal(make('nha-gai').status, 0);
    assert.equal(fs.readFileSync(cfgPath, 'utf8'), cfg);
    assert.equal(fs.readFileSync(loaderPath, 'utf8'), loader);
    assert.equal(make('nha-gai', '--slug', 'doi-link').status, 1);

    const iframe = {};
    const origin = 'https://job-don-thu.templexa.pages.dev';
    const context = vm.createContext({
        URL, location: { origin, search: '?id=123', hash: '#rsvp' },
        document: { getElementById: () => iframe },
    });
    vm.runInContext(cfg, context);
    vm.runInContext(loader.match(/<script>([\s\S]*?)<\/script>/)[1], context);
    assert.equal(iframe.src, origin + '/products/Invitation/Wedding/khach_don-thu-nha-gai/index.html?id=123#rsvp');
    assert.equal(run('job', 'find', origin + '/wedding/don-thu-nha-gai/?id=123').stdout.trim(), job.id);

    const checked = run('delivery', 'check', job.id);
    assert.equal(checked.status, 0, checked.stderr);
    const git = (...args) => spawnSync('git', args, { cwd: site, encoding: 'utf8' });
    assert.equal(git('init', '-q', '-b', 'job-don-thu').status, 0);
    const mockFetch = path.join(root, 'mock-fetch.js');
    write(mockFetch, `
        const fs = require('node:fs');
        const path = require('node:path');
        global.fetch = async url => {
            const u = new URL(url);
            const rel = u.pathname.replace(/^\\//, '') + (u.pathname.endsWith('/') ? 'index.html' : '');
            const body = fs.readFileSync(path.join(process.env.TEMPLEXA_DIR, rel));
            const ok = !process.env.BAD_DEPLOY || !rel.includes('nha-gai');
            return { ok, status: ok ? 200 : 404, url, arrayBuffer: async () => body };
        };
    `);
    const live = (phase, bad = '') => spawnSync(process.execPath,
        ['--require', mockFetch, path.join(ops, 'scripts/delivery.js'), phase, job.id],
        { encoding: 'utf8', env: { ...process.env, TEMPLEXA_DIR: site, BAD_DEPLOY: bad } });
    const preview = live('preview');
    assert.equal(preview.status, 0, preview.stderr);
    assert.match(preview.stdout, /CHƯA GỬI KHÁCH/);
    assert.match(preview.stdout, /job-don-thu\.templexa\.pages\.dev\/wedding\/don-thu-nha-gai\//);
    assert.doesNotMatch(preview.stdout, /https:\/\/templexa\.vn/);
    const broken = live('preview', 'yes');
    assert.equal(broken.status, 1);
    assert.equal(broken.stdout, '');
    assert.equal(live('production').status, 1);
    assert.equal(git('symbolic-ref', 'HEAD', 'refs/heads/main').status, 0);
    const prod = live('production');
    assert.equal(prod.status, 0, prod.stderr);
    assert.match(prod.stdout, /CÓ THỂ GỬI KHÁCH/);
    assert.match(prod.stdout, /https:\/\/templexa\.vn\/wedding\/don-thu-nha-gai\//);

    const wrongConfig = cfg.replace('khach_don-thu-nha-gai/index.html', 'khach_don-thu-nha-trai/index.html');
    write(cfgPath, wrongConfig);
    assert.match(make('nha-gai', '--update').stderr, /đã trỏ tới thiệp khác/);
    assert.equal(fs.readFileSync(cfgPath, 'utf8'), wrongConfig);
    assert.equal(run('delivery', 'check', job.id).status, 1);
});
