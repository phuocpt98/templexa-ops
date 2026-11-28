const TYPES = ['wedding', 'event', 'birthday'];
const KINDS = {
    wedding: ['wedding', 'dam-ngo', 'an-hoi'],
    birthday: ['birthday'],
    event: ['thoi-noi', 'day-thang', 'graduation', 'anniversary', 'reunion', 'gio-to', 'confession', 'holiday', 'other'],
};
const PRODUCTION = 'https://templexa.vn';

function typeForOccasion(occasion) {
    return TYPES.find(type => KINDS[type].includes(occasion));
}

function routeFor(job, card, options = {}) {
    const type = typeForOccasion(job.occasion);
    if (!type) throw new Error('Chưa xác định được dịp của đơn — cập nhật occasion trước.');
    if (options.type !== undefined && options.type !== type) {
        throw new Error(`Dịp "${job.occasion}" phải dùng /${type}/, không dùng /${options.type}/.`);
    }
    const slug = options.slug ?? card.shortlink?.slug ?? (job.slug + (card.key === 'main' ? '' : '-' + card.key));
    if (typeof slug !== 'string' || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)) throw new Error('Slug thiệp không hợp lệ.');
    if ((card.shortlink?.type || card.shortlink?.slug || card.shortlink?.url) &&
        (card.shortlink.type !== type || card.shortlink.slug !== slug)) {
        throw new Error(`Đường tắt đã lưu (${card.shortlink.url || card.shortlink.slug}) khác đường dẫn chuẩn /${type}/${slug}/. Giữ link cũ và xử lý chuyển hướng riêng, không tự đổi link đã gửi.`);
    }
    const pathname = `/${type}/${slug}/`;
    return { type, slug, pathname, url: PRODUCTION + pathname };
}

// Config dùng object JS, nhưng tại đây chỉ đọc entry, không chạy nội dung.
function findEntry(cfg, slug) {
    const key = new RegExp(`^([ \\t]*)['"]${slug}['"]\\s*:\\s*\\{`, 'm').exec(cfg);
    if (!key) return null;
    const start = key.index;
    const end = new RegExp(`^${key[1]}\\},?[ \\t]*$`, 'm').exec(cfg.slice(start + key[0].length));
    if (!end) throw new Error(`Không đọc được cấu hình đường tắt "${slug}".`);
    const stop = start + key[0].length + end.index + end[0].length;
    return { start, stop, src: /(?:^|\n)\s*src:\s*['"]([^'"]+)['"]/.exec(cfg.slice(start, stop))?.[1] };
}

function targetFor(card) {
    const folder = typeof card.folder === 'string' && card.folder.replace(/^\.\//, '');
    if (!folder || !/^products\/Invitation\/(Wedding|Other)\/khach_[^/]+\/$/.test(folder) ||
        !/^[\w-]+\.html$/.test(card.entry || '') || !/^[\w/.-]+$/.test(folder)) {
        throw new Error('Đích đường tắt phải là file HTML của một thiệp khách.');
    }
    return folder + card.entry;
}

module.exports = { TYPES, PRODUCTION, typeForOccasion, routeFor, findEntry, targetFor };
