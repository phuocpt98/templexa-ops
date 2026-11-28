# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/hatch/workspace/templexa/ops/jobs/2026-10-19_mau-be-dot-2/input/gen')
from lunar import convertSolar2Lunar, namAm
from datetime import date
THU = ['Thứ Hai','Thứ Ba','Thứ Tư','Thứ Năm','Thứ Sáu','Thứ Bảy','Chủ Nhật']
plans = [
    (307, date(2026,4,10),  date(2027,4,10)),
    (308, date(2026,5,5),   date(2027,5,5)),
    (309, date(2026,6,8),   date(2027,6,8)),
    (310, date(2026,7,12),  date(2027,7,12)),
    (311, date(2026,8,15),  date(2027,8,15)),
    (312, date(2026,9,10),  date(2027,9,10)),
    (313, date(2026,10,12), date(2027,10,12)),
    (314, date(2026,11,5),  date(2027,11,5)),
    (315, date(2026,12,10), date(2027,12,10)),
    (316, date(2026,1,8),   date(2027,1,8)),
    (317, date(2026,2,2),   date(2027,2,2)),
    (318, date(2026,3,8),   date(2027,3,8)),
]
for pid, bd, pd in plans:
    b = convertSolar2Lunar(bd.day, bd.month, bd.year)
    p = convertSolar2Lunar(pd.day, pd.month, pd.year)
    bs = '%d/%d%s năm %s' % (b[0], b[1], ' nhuận' if b[3] else '', namAm(b[2]))
    ps = '%d/%d%s năm %s' % (p[0], p[1], ' nhuận' if p[3] else '', namAm(p[2]))
    print('%d|%s|%s|%s|%s|%s|%s' % (pid, bd.strftime('%d.%m.%Y'), THU[bd.weekday()], bs,
          pd.strftime('%d.%m.%Y'), THU[pd.weekday()], ps))
