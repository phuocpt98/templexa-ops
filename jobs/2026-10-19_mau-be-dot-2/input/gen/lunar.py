# -*- coding: utf-8 -*-
# Lịch âm dương Việt Nam (UTC+7), thuật toán Hồ Ngọc Đức (new moon Meeus)
import math
from datetime import date

PI = math.pi
def jdFromDate(dd, mm, yy):
    a = (14 - mm) // 12
    y = yy + 4800 - a
    m = mm + 12 * a - 3
    jdn = dd + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
    return jdn - 32044 if jdn < 2299161 else jdn - 32045

def jdToDate(jd):
    if jd > 2299160:
        a = jd + 32044
        b = (4 * a + 3) // 146097
        c = a - (b * 146097) // 4
    else:
        b = 0; c = jd + 32082
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = b * 100 + d - 4800 + m // 10
    return day, month, year

def getSunLongitude(jdn, tz):
    T = (jdn - 2451545.5 - tz / 24) / 36525
    T2 = T * T
    dr = PI / 180
    M = 357.52910 + 35999.05030 * T - 0.0001559 * T2 - 0.00000048 * T * T2
    L0 = 280.46645 + 36000.76983 * T + 0.0003032 * T2
    DL = (1.914600 - 0.004817 * T - 0.000014 * T2) * math.sin(dr * M)
    DL += (0.019993 - 0.000101 * T) * math.sin(dr * 2 * M) + 0.000290 * math.sin(dr * 3 * M)
    L = L0 + DL
    L = L * dr
    L = L - PI * 2 * (int(L / (PI * 2)))
    return int(L / PI * 6)

def getNewMoonDay(k, tz):
    T = k / 1236.85
    T2 = T * T; T3 = T2 * T; dr = PI / 180
    Jd1 = 2415020.75933 + 29.53058868 * k + 0.0001178 * T2 - 0.000000155 * T3
    Jd1 += 0.00033 * math.sin((166.56 + 132.87 * T - 0.009173 * T2) * dr)
    M = 359.2242 + 29.10535608 * k - 0.0000333 * T2 - 0.00000347 * T3
    Mpr = 306.0253 + 385.81691806 * k + 0.0107306 * T2 + 0.00001236 * T3
    F = 21.2964 + 390.67050646 * k - 0.0016528 * T2 - 0.00000239 * T3
    C1 = (0.1734 - 0.000393 * T) * math.sin(M * dr) + 0.0021 * math.sin(2 * dr * M)
    C1 -= 0.4068 * math.sin(Mpr * dr) + 0.0161 * math.sin(dr * 2 * Mpr) - 0.0004 * math.sin(dr * 3 * Mpr)
    C1 += 0.0104 * math.sin(dr * 2 * F) - 0.0051 * math.sin(dr * (M + Mpr))
    C1 -= 0.0074 * math.sin(dr * (M - Mpr)) + 0.0004 * math.sin(dr * (2 * F + M))
    C1 -= 0.0004 * math.sin(dr * (2 * F - M)) - 0.0006 * math.sin(dr * (2 * F + Mpr))
    C1 += 0.0010 * math.sin(dr * (2 * F - Mpr)) + 0.0005 * math.sin(dr * (2 * Mpr + M))
    delt = C1 if abs(C1) < 0.001 else (0.000001 if C1 > 0 else -0.000001)
    JdNew = Jd1 + delt
    return int(JdNew + 0.5 + tz / 24)

def getLunarMonth11(yy, tz):
    off = jdFromDate(31, 12, yy) - 2415021
    k = int(off / 29.530588853)
    nm = getNewMoonDay(k, tz)
    sunLong = getSunLongitude(nm, tz)
    if sunLong >= 9: nm = getNewMoonDay(k - 1, tz)
    return nm

def getLeapMonthOffset(a11, tz):
    k = int((a11 - 2415021.076998695) / 29.530588853 + 0.5)
    last = 0; i = 1
    arc = getSunLongitude(getNewMoonDay(k + i, tz), tz)
    while True:
        last = arc; i += 1
        arc = getSunLongitude(getNewMoonDay(k + i, tz), tz)
        if not (arc != last and i < 14): break
    return i - 1

def convertSolar2Lunar(dd, mm, yy, tz=7.0):
    dayNumber = jdFromDate(dd, mm, yy)
    k = int((dayNumber - 2415021.076998695) / 29.530588853)
    monthStart = getNewMoonDay(k + 1, tz)
    if monthStart > dayNumber: monthStart = getNewMoonDay(k, tz)
    a11 = getLunarMonth11(yy, tz)
    b11 = a11
    if a11 >= monthStart:
        lunarYear = yy; a11 = getLunarMonth11(yy - 1, tz)
    else:
        lunarYear = yy + 1; b11 = getLunarMonth11(yy + 1, tz)
    lunarDay = dayNumber - monthStart + 1
    diff = (monthStart - a11) // 29
    lunarLeap = 0; lunarMonth = diff + 11
    if b11 - a11 > 365:
        leapMonthDiff = getLeapMonthOffset(a11, tz)
        if diff >= leapMonthDiff:
            lunarMonth = diff + 10
            if diff == leapMonthDiff: lunarLeap = 1
    if lunarMonth > 12: lunarMonth -= 12
    if lunarMonth >= 11 and diff < 4: lunarYear -= 1
    return lunarDay, lunarMonth, lunarYear, lunarLeap

CAN = ['Canh','Tân','Nhâm','Quý','Giáp','Ất','Bính','Đinh','Mậu','Kỷ']
CHI = ['Thân','Dậu','Tuất','Hợi','Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi']
def namAm(ly): return CAN[ly % 10] + ' ' + CHI[ly % 12]

plans = [
    (306, date(2025,12,14), date(2026,12,13)),
    (307, date(2025,12,20), date(2026,12,20)),
    (308, date(2026,11,22), date(2026,12,21)),
    (309, date(2026,12,5),  date(2027,1,3)),
    (310, date(2026,1,10),  date(2027,1,10)),
    (311, date(2025,12,28), date(2026,12,27)),
    (312, date(2025,12,6),  date(2026,12,6)),
    (313, date(2026,11,28), date(2026,12,27)),
    (314, date(2026,1,16),  date(2027,1,16)),
    (315, date(2026,1,24),  date(2027,1,24)),
    (316, date(2026,12,15), date(2027,1,16)),
    (317, date(2026,1,9),   date(2027,1,9)),
]
THU = ['Thứ Hai','Thứ Ba','Thứ Tư','Thứ Năm','Thứ Sáu','Thứ Bảy','Chủ Nhật']
for pid, bd, pd in plans:
    b = convertSolar2Lunar(bd.day, bd.month, bd.year)
    p = convertSolar2Lunar(pd.day, pd.month, pd.year)
    print(pid, 'sinh', bd.isoformat(), THU[bd.weekday()], '-> âm', '%d/%d%s'%(b[0],b[1],' nhuận' if b[3] else ''), namAm(b[2]),
          '| tiệc', pd.isoformat(), THU[pd.weekday()], '-> âm', '%d/%d%s'%(p[0],p[1],' nhuận' if p[3] else ''), namAm(p[2]))
