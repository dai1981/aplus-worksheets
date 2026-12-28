# -*- coding: utf-8 -*-
"""
Pictures of the Vietnamese classroom (used by guide.py). In vn/ write 4536, 12 345, 2,5, 12 : 3, 17 : 5 = 3 (dư 2), 5000 đồng, 8 giờ 15 phút, (3; 4), “ … ”
  !tien 50000 20000 5000 | c         banknotes (1000 … 500000)
  !dattinh 348 + 275 | c      đặt tính rồi tính, with the numbers to remember
  !chia 672 21 | c                   chia cột dọc the Vietnamese way: only the remainders are written; !chia 75 4 2 = two decimals
  !sodo An:4=36 / Bình:4,~1.5=12 / =? | c         sơ đồ đoạn thẳng: rows Tên:đoạn,đoạn; đoạn = length[*number of equal parts][=label], ~ = dashed (nhiều hơn / ít hơn); a last row "=label" = the brace for the whole
  !oanquan 5 5 5 5 5 / 5 3 0 7 5 | c              the ô ăn quan board: 2 rows of 5 squares (? = unknown), two quan
  !gachbong l s l ? | c              cement tiles: l leaf, s star, h flower, x cross, ? = still empty
  !lich 9/2027 5 | c                 one month of the calendar, Thứ Hai first
  !thuoc 6 0 2,5 | c                 ruler with millimetres, a strip from 0 to 2,5 cm
  !quetinh 34 | c                    sticks: bundles of ten and loose sticks;  !bi 5+3 / 4 | c = marbles
  !luoi 4x6 | c                      a mat of 4 rows of 6 squares;  !tranh 5 apple=An:20 apple=Bình:15 | c = biểu đồ tranh
  !canthang bông > sắt | c           a balance (> = the left side is heavier);  !bando 6x5 Trường:B2 A1>C1 | c = map
  !hang N Tr Ch ĐV / 4 5 3 6 | c = place-value table;  !kiemdem Loại Vạch Số / Táo:7 | c = tally table;  !daso 0 10 3 | c = number track
  !tachgop 45 / 20 ? | c = whole and parts;  !sosanh An:12 Bình:30 | c = two bars;  !dia apple 3x4 | c = equal groups on plates"""
import calendar, datetime, re
from math import cos, sin, pi
import guide_br, guide_kr, guide_in, guide_es, guide_it, guide_eu, guide_id, guide_fr
from guide_ca import T
INK, G, O, R, B = "#2b2b2b", "#006633", "#d98a1f", "#d9483b", "#2f7fc4"
rc, ln, circ = guide_kr.rc, guide_kr.ln, guide_id.circ
NOTE = {1000: "#d9c6d9", 2000: "#d9c3a5", 5000: "#a9c9e8", 10000: "#d8cf9a", 20000: "#9ec5e4", 50000: "#f0b3c0", 100000: "#a9d6ae", 200000: "#e8b79c", 500000: "#9ed5dc"}
sp = lambda v: "{:,}".format(v).replace(",", "\u00a0") if v > 9999 else str(v)


def tien(a, cap, fig):
    s, W = "", 0
    for i, t in enumerate(a):
        v = int(t); x, y = 4 + i % 4 * 104, 4 + i // 4 * 54; W = max(W, x + 98)
        s += rc(x, y, 96, 46, NOTE.get(v, "#ddd"), INK, 2, 4) + rc(x + 5, y + 5, 86, 36, "none", "#fff", 1.4, 3) + T(x + 48, y + 24, sp(v), 15, INK) + T(x + 48, y + 38, "ĐỒNG", 9.5, INK)
    return fig(s, W + 2, 6 + (len(a) + 3) // 4 * 54, cap, cap)


def chia(a, cap, fig):
    A, b, d = a[0], int(a[1]), int(a[2]) if len(a) > 2 else 0; q, s = 24, ""; n = len(A); dig = A + "0" * d; X = lambda i: 20 + q * i; cur, Q, y, st = "", "", 32, 0
    s = "".join(T(X(i), y, z, 24) for i, z in enumerate(A)); last = len(dig) - 1
    for i, z in enumerate(dig):
        cur += z
        if not st and int(cur) < b and i < n - 1: continue
        if i == n: Q += ","
        k = int(cur) // b; Q += str(k); cur = r = str(int(cur) - k * b).rjust(len(str(b)), "0"); y += 30; st = 1
        s += "".join(T(X(i - len(r) + 1 + j), y, u, 24, G if i == last else INK) for j, u in enumerate(r))
        if i < last: s += T(X(i + 1), y, dig[i + 1], 24, B)
    x0 = X(max(n - 1, last)) + 24; w = max(len(Q), len(str(b))) * 15 + 26
    s += ln(x0, 10, x0, max(y + 6, 76)) + ln(x0, 42, x0 + w, 42) + T(x0 + w / 2, 32, str(b), 24) + T(x0 + w / 2, 72, Q, 24, O)
    return fig(s, x0 + w + 6, max(y, 76) + 12, cap, cap)


def sodo(a, cap, fig):
    rows = " ".join(a).split(" / "); tot = None
    if rows[-1][0] == "=": tot = rows.pop()[1:].replace("_", " ")
    P = []
    for r in rows:
        n, _, z = r.partition(":"); S = []
        for t in z.split(","):
            l, _, lab = t.partition("="); dash = l[0] == "~"; l, _, k = l.lstrip("~").partition("*"); S.append((float(l), int(k or 1), lab.replace("_", " "), dash))
        P.append((n.replace("_", " "), S))
    x0 = 14 + 8.6 * max(len(n) for n, _ in P); u = (330 - x0) / max(sum(l for l, *_ in S) for _, S in P); s = ""
    for i, (n, S) in enumerate(P):
        y, x = 36 + 58 * i, x0; s += T(4, y + 6, n, 15, INK).replace("text-anchor='middle'", "text-anchor='start'")
        for j, (l, k, lab, dash) in enumerate(S):
            w = l * u; c = [B, O, G, "#7c5cc4"][j % 4]; e = ln(x, y, x + w, y, c, 4 if not dash else 3); s += e.replace("/>", " stroke-dasharray='6 5'/>") if dash else e
            s += "".join(ln(x + w * m / k, y - 7, x + w * m / k, y + 7, INK, 2.4) for m in range(k + 1))
            if lab: s += "<path d='M%g %gq%g -14 %g 0' fill='none' stroke='%s' stroke-width='1.6'/>" % (x, y - 9, w / 2, w, c) + T(x + w / 2, y - 18, lab, 14, R if "?" in lab else INK)
            x += w
    H = 58 * len(P) + 10; W = 340
    if tot is not None:
        t, m = 22, 58 * len(P) - 8; s += "<path d='M338 %gq10 0 10 10V%gq0 8 8 8q-8 0 -8 8V%gq0 10 -10 10' fill='none' stroke='%s' stroke-width='2.2'/>" % (t, (t + m) / 2 - 8, m - 10, R) + T(364 + 4.2 * len(tot), (t + m) / 2 + 5, tot, 15, R); W = 372 + 8.4 * len(tot)
    return fig(s, W, H, cap, cap)


def oanquan(a, cap, fig):
    rows = [r.split() for r in " ".join(a).split(" / ")]; q = 54; n = len(rows[0]); x0 = 52; s = "<path d='M%g 8H%gV%gH%gA%g %g 0 0 1 %g 8Z' fill='#f3e7cf' stroke='%s' stroke-width='2.6'/>" % (x0, x0 + q * n, 8 + 2 * q, x0, q - 6, q, x0, INK)
    s = "<path d='M%g 8A48 %g 0 0 0 %g %gZ' fill='#e7d2a6' stroke='%s' stroke-width='2.6'/>" % (x0, q, x0, 8 + 2 * q, INK) + "<path d='M%g 8A48 %g 0 0 1 %g %gZ' fill='#e7d2a6' stroke='%s' stroke-width='2.6'/>" % (x0 + q * n, q, x0 + q * n, 8 + 2 * q, INK)
    for z in (x0 - 24, x0 + q * n + 24): s += "<ellipse cx='%g' cy='%g' rx='11' ry='17' fill='#8a5a32' stroke='%s' stroke-width='2'/>" % (z, 8 + q, INK)
    for r, row in enumerate(rows):
        for i, v in enumerate(row):
            x, y = x0 + q * i, 8 + q * r; s += rc(x, y, q, q, "#fbf3df", INK, 2.2); m, c = x + q / 2, y + q / 2
            if v == "?": s += T(m, c + 8, "?", 24, R); continue
            k = int(v)
            for j in range(k):
                ro = 0 if k == 1 else 14 if j < 7 else 0; t = j * 2 * pi / min(k, 7) - pi / 2; s += circ(m + ro * cos(t), c + ro * sin(t), 4.8, ["#5f7f8f", "#c9824a"][r % 2], INK, 1.2)
    return fig(s, 2 * x0 + q * n, 2 * q + 16, cap, cap)


def gachbong(a, cap, fig):
    q, s = 48, ""
    for i, c in enumerate(a):
        x = 3 + q * i; m, y = x + q / 2, 3 + q / 2; s += rc(x, 3, q, q, {"l": "#dfeee4", "s": "#f7e8c4", "h": "#dfe8f5", "x": "#f3ddd2", "?": "#fff"}[c], INK, 2)
        if c == "l": s += "".join("<path d='M%g %gQ%g %g %g %gQ%g %g %g %gZ' fill='#3f8f62' stroke='%s' stroke-width='1.3'/>" % (m, y, m + 19 * dx, y + 3 * dy, m + 20 * dx, y + 20 * dy, m + 3 * dx, y + 19 * dy, m, y, INK) for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)))
        elif c == "s": s += "<path d='M%sZ' fill='#d9483b' stroke='%s' stroke-width='1.5' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % (m + (20 if j % 2 == 0 else 9) * sin(j * pi / 5), y + 1 - (20 if j % 2 == 0 else 9) * cos(j * pi / 5)) for j in range(10)), INK)
        elif c == "h": s += "".join("<ellipse cx='%.1f' cy='%.1f' rx='6.5' ry='6.5' fill='#5b86c4' stroke='%s' stroke-width='1.3'/>" % (m + 12 * cos(j * pi / 3), y + 12 * sin(j * pi / 3), INK) for j in range(6)) + circ(m, y, 6, "#f4c95d", INK, 1.4)
        elif c == "x": s += "<path d='M%g %gl15 15-15 15-15-15Z' fill='#c9693f' stroke='%s' stroke-width='1.5'/>" % (m, y - 15, INK) + "<path d='M%g %gl6 6-6 6-6-6Z' fill='#fbe6d8'/>" % (m, y - 6)
        else: s += T(m, y + 9, "?", 26, R)
    return fig(s, q * len(a) + 6, q + 6, cap, cap)


def lich(a, cap, fig):
    m, y = (int(z) for z in a[0].split("/")); mark = {int(z) for z in a[1:]}; off = datetime.date(y, m, 1).weekday(); n = calendar.monthrange(y, m)[1]; q = 40
    s = rc(2, 2, 7 * q + 8, 30, "#c8452f", INK, 2, 5) + T(3.5 * q + 6, 23, "Tháng %d năm %d" % (m, y), 16, "#fff"); r = 0
    for i, w in enumerate("T2 T3 T4 T5 T6 T7 CN".split()): s += T(6 + (i + .5) * q, 50, w, 13, R if i == 6 else INK)
    for d in range(1, n + 1):
        c = (d + off - 1) % 7; r = (d + off - 1) // 7; x, yy = 6 + (c + .5) * q, 74 + r * 27
        if d in mark: s += rc(x - 16, yy - 17, 32, 24, "#f6d58a", O, 1.8, 6)
        s += T(x, yy, str(d), 14.5, R if c == 6 else INK)
    return fig(s, 7 * q + 12, 88 + r * 27, cap, cap)


def dattinh(a, cap, fig):
    h = guide_br.S.UP(guide_fr.posee(a + (["compensation"] if "-" in a else []), cap, fig))      # nhớ 1: the ten is added to the lower number, nothing is crossed out
    for k, v in (("UM", "N"), ("DM", "CN"), ("CM", "TN"), ("C", "Tr"), ("D", "Ch"), ("U", "ĐV")): h = h.replace(">%s</text>" % k, ">\x02%s</text>" % v)
    h = re.sub(r"<text[^>]*#a9a197[^>]*>0</text>", "", h)      # the second product is written one place to the left, without a 0
    return h.replace("\x02", "")


def hang(a, cap, fig):
    """!hang N Tr Ch ĐV / 4 5 3 6 / 4 0 7 _ : place-value table (_ = empty), widths follow the headers"""
    R = [r.split() for r in " ".join(a).split("/")] if " / " not in " ".join(a) else [r.split() for r in " ".join(a).split(" / ")]
    n = len(R[0]); W = [max(46, max(10 * len(r[i]) + 16 for r in R if i < len(r))) for i in range(n)]; s, y = "", 4
    for k, r in enumerate(R):
        x = 4
        for i in range(n):
            t = r[i].replace("_", " ").strip() if i < len(r) else ""
            s += rc(x, y, W[i], 34, "#ededed" if k == 0 else "#fff", INK, 2, 0) + (T(x + W[i] / 2, y + 23, t, 16 if k == 0 else 18, INK) if t else ""); x += W[i]
        y += 34
    return fig(s, sum(W) + 8, y + 4, cap, cap)


def thuoc(a, cap, fig):
    """!thuoc 6 0 2,5 : a ruler of 6 cm with millimetres, a strip from 0 to 2,5"""
    n = int(a[0]); u = min(56, 330 // n); f = [float(x.replace(",", ".")) for x in a[1:]]; X = lambda v: 12 + u * v
    s = rc(X(f[0]), 6, u * (f[1] - f[0]), 14, O, INK, 1.6, 2) + rc(2, 24, u * n + 20, 50, "#fdf0cd", INK, 2.2, 4)
    for i in range(10 * n + 1): s += ln(X(i / 10), 25, X(i / 10), 25 + (20 if i % 10 == 0 else 14 if i % 5 == 0 else 8), INK, 1.6 if i % 10 == 0 else 1)
    return fig(s + "".join(T(X(i), 65, str(i), 14, INK) for i in range(n + 1)), u * n + 24, 78, cap, cap)


FIG = {"thuoc": thuoc, "tien": tien, "chia": chia, "sodo": sodo, "oanquan": oanquan, "gachbong": gachbong, "lich": lich, "dattinh": dattinh, "quetinh": guide_in.FIG["tilli"], "bi": guide_id.kelereng, "luoi": guide_id.anyam, "tranh": guide_id.gambar, "canthang": guide_id.timbang, "bando": guide_id.peta,
       "hang": hang, "kiemdem": guide_eu.strich, "daso": guide_br.FIG["linha"], "tachgop": guide_br.FIG["barrinhas"], "sosanh": guide_br.FIG["lado"], "dia": guide_it.FIG["piatti"]}
WORD = {"Yes": "Có", "No": "Không", "AND": "AND", "hundreds": "Tr", "tens": "Ch", "ones": "ĐV", "thousands": "N", "écart": "hiệu", "diferença": "hiệu", "Differenz": "hiệu", "differenza": "hiệu", "diferencia": "hiệu", "selisih": "hiệu",
        "triangular prism": "lăng trụ tam giác", "half of the circumference": "nửa chu vi", "impossible": "không thể", "unlikely": "khó xảy ra", "equal": "như nhau", "even chance": "như nhau", "likely": "dễ xảy ra", "certain": "chắc chắn",
        "cube": "khối lập phương", "cuboid": "khối hộp chữ nhật", "sphere": "khối cầu", "cylinder": "khối trụ", "cone": "hình nón", "pyramid": "hình chóp", "prism": "lăng trụ", "Key": "Chú thích", "Group": "Nhóm", "Tally": "Vạch đếm", "Frequency": "Số lượng", "hour": "giờ", "minute": "phút"}
