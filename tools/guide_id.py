# -*- coding: utf-8 -*-
"""
Pictures of the Indonesian classroom (used by guide.py). In id/ write 4.536, 12.345, 2,5, 12 : 3, 17 : 5 = 3 sisa 2, Rp3.500, pukul 07.30, (3, 4), “ … ”
  !rupiah 5000 2000 500 200 | c      uang kertas (from 1000: 1000 is a coin, 1000k a note) and coins, notes in the first row
  !susun 348 + 275 / 52 - 18 / 34 x 26 | c      cara bersusun with menyimpan and meminjam
  !porogapit 96 4 | c                long division: divisor, bar, quotient on top, every step
  !congklak 5 3 0 7 2 4 6 | c        a row of holes of the congklak board with seeds (up to 9 in one hole); a second row after /
  !batik k p c k p ? | c             a strip of batik motifs: k kawung, p parang, c ceplok, t truntum, ? = still empty
  !kalender 8/2027 17 | c            one month, Minggu first, days marked
  !lidi 34 | c                       sticks: bundles of ten and loose sticks
  !kelereng 5+3 / 4 | c              marbles in colours; / = next group
  !anyam 4x6 | c                     a woven mat, 4 rows of 6 squares
  !gambar 5 apple=Ana:20 apple=Beni:15 | c      piktogram (first number = what one picture stands for; without it 1; half pictures work)
  !timbang batu > kapas | c          a balance: < = > between the two labels (> = the left side is heavier, it goes down)
  !peta 6x5 Sekolah:B2 A1>C1>C3 *D4 | c      map with letters below and numbers going up (options of !gmap)
  !nilai R P PU S / 4 5 3 6 | c = place-value table;  !turus Nama Turus Banyak / Apel:7 Jeruk:4 | c = tally table;  !petak 0 10 3 | c = number track
  !bagian 45 / 20 ? | c = whole and parts;  !banding Ana:12 Beni:30 | c = two bars to compare;  !piring apple 3x4 | c = equal groups on plates"""
import calendar, datetime, re
from math import cos, sin, pi
import guide_br, guide_kr, guide_in, guide_es, guide_it, guide_eu
from guide_ca import T
INK, G, O, R, B = "#2b2b2b", "#006633", "#d98a1f", "#d9483b", "#2f7fc4"
rc, ln = guide_kr.rc, guide_kr.ln
P = lambda v: "{:,}".format(v)
NOTE = {1000: "#cfd6c4", 2000: "#c9cdd2", 5000: "#e6b27c", 10000: "#c7a8d8", 20000: "#a9d39b", 50000: "#a4c4e6", 75000: "#e5b8a8", 100000: "#eda6a0"}


def circ(x, y, r, f, s=INK, w=2): return "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='%g'/>" % (x, y, r, f, s, w)


def rupiah(a, cap, fig):
    N, C = [], []
    for t in a:
        k = t.endswith("k"); v = int(t.rstrip("k").replace(".", "")); (N if k or v >= 2000 else C).append(v)
    s, W, y = "", 0, 4
    for i, v in enumerate(N):
        x, yy = 4 + i % 4 * 96, y + i // 4 * 50; W = max(W, x + 90)
        s += rc(x, yy, 88, 42, NOTE.get(v, "#ddd"), INK, 2, 4) + rc(x + 5, yy + 5, 78, 32, "none", "#fff", 1.4, 3) + T(x + 44, yy + 27, "Rp" + P(v), 13, INK)
    if N: y += (len(N) + 3) // 4 * 50
    for i, v in enumerate(C):
        r = {100: 17, 200: 19, 500: 21, 1000: 22}.get(v, 20); x, yy = 26 + i % 7 * 50, y + 22 + i // 7 * 50; W = max(W, x + 26)
        s += circ(x, yy, r, "#e8c65a" if v == 1000 else "#dfe3e6") + circ(x, yy, r - 4, "none", "#9aa3a0", 1) + T(x, yy + 5, P(v), 12 if v > 900 else 13, INK)
    if C: y += (len(C) + 6) // 7 * 50
    return fig(s, W, y, cap, cap)


def congklak(a, cap, fig):
    rows = " ".join(a).split(" / "); n = max(len(r.split()) for r in rows); W, H = 40 * n + 92, 46 * len(rows) + 34
    s = rc(3, 3, W - 6, H - 22, "#b97a45", INK, 2.5, 24) + circ(28, 3 + (H - 22) / 2, 17, "#7d4a24") + circ(W - 28, 3 + (H - 22) / 2, 17, "#7d4a24")
    for r, row in enumerate(rows):
        for i, v in enumerate(row.split()):
            x, y = 66 + 40 * i, 28 + 46 * r; s += circ(x, y, 17, "#7d4a24"); k = int(v) if v != "?" else 0
            if v == "?": s += T(x, y + 7, "?", 20, "#fff")
            for j in range(k):
                q = 0 if k == 1 else 6 if j < 6 else 0; t = j * 2 * pi / min(k, 6)
                if k > 6 and j >= 6: q, t = 0 if k == 7 else 4, (j - 6) * pi
                rr = 9 if k > 1 and j < 6 else q; s += circ(x + rr * cos(t), y + rr * sin(t), 3.6, "#f7ecd2", INK, 1)
            if len(rows) == 1: s += T(x, H - 4, v, 14, INK)
    return fig(s, W, H if len(rows) == 1 else H - 14, cap, cap)


def batik(a, cap, fig):
    q, s = 46, ""
    for i, c in enumerate(a):
        x = 3 + q * i; m, y = x + q / 2, 3 + q / 2
        s += rc(x, 3, q, q, {"k": "#f3e2c0", "p": "#5a3218", "c": "#e9d7f0", "t": "#23395b", "?": "#fff"}[c], INK, 2)
        if c == "k": s += "".join("<ellipse cx='%g' cy='%g' rx='6' ry='10' fill='#8a4b23' stroke='#5a3218' stroke-width='1.4' transform='rotate(%d %g %g)'/>" % (m, y - 11, 45 + 90 * j, m, y) for j in range(4)) + circ(m, y, 2.6, "#5a3218")
        elif c == "p": s += "".join("<path d='M%g %gq-5 10 2 16t0 18' fill='none' stroke='#f0c987' stroke-width='4.6' stroke-linecap='round'/>" % (x + 9 + j * 10, 9) for j in range(4))
        elif c == "c": s += "<path d='M%g %gl15 15-15 15-15-15Z' fill='#7a4fa3' stroke='#3f2560' stroke-width='1.6'/>" % (m, y - 15) + circ(m, y, 6, "#f7e7a8", "#3f2560", 1.4)
        elif c == "t": s += "".join("<path d='M%g %gL%g %g' stroke='#f4e3a1' stroke-width='2.4' stroke-linecap='round'/>" % (m + 5 * cos(j * pi / 4), y + 5 * sin(j * pi / 4), m + 15 * cos(j * pi / 4), y + 15 * sin(j * pi / 4)) for j in range(8)) + circ(m, y, 4, "#f4e3a1", "#23395b", 1)
        else: s += T(m, y + 9, "?", 26, R)
    return fig(s, q * len(a) + 6, q + 6, cap, cap)


BLN = "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()
def kalender(a, cap, fig):
    m, y = (int(z) for z in a[0].split("/")); mark = {int(z) for z in a[1:]}; off = (datetime.date(y, m, 1).weekday() + 1) % 7; n = calendar.monthrange(y, m)[1]; q = 40
    s = rc(2, 2, 7 * q + 8, 30, "#c8452f", INK, 2, 5) + T(3.5 * q + 6, 23, "%s %d" % (BLN[m - 1], y), 16, "#fff")
    for i, w in enumerate("Min Sen Sel Rab Kam Jum Sab".split()): s += T(6 + (i + .5) * q, 50, w, 12.5, R if i == 0 else INK)
    r = 0
    for d in range(1, n + 1):
        c = (d + off - 1) % 7; r = (d + off - 1) // 7; x, yy = 6 + (c + .5) * q, 74 + r * 27
        if d in mark: s += rc(x - 16, yy - 17, 32, 24, "#f6d58a", O, 1.8, 6)
        s += T(x, yy, str(d), 14.5, R if c == 0 else INK)
    return fig(s, 7 * q + 12, 88 + r * 27, cap, cap)


def kelereng(a, cap, fig):
    s, x, C = "", 6, ["#d9483b", "#2f7fc4", "#3f9a5f", "#e0a92e"]
    for g in " ".join(a).split(" / "):
        k = 0; x0 = x
        for c, v in enumerate(g.split("+")):
            for _ in range(int(v)): X, Y = x + k // 2 * 28 + 14, 18 + k % 2 * 28; s += circ(X, Y, 11, C[c % 4]) + "<path d='M%g %gq7-6 12 1' fill='none' stroke='#fff' stroke-width='2' stroke-linecap='round'/>" % (X - 6, Y - 1); k += 1
        x += (k + 1) // 2 * 28 + 30
    return fig(s, x - 24, 64, cap, cap)


def anyam(a, cap, fig):
    r, c = (int(z) for z in a[0].split("x")); q = 26; s = ""
    for i in range(r):
        for j in range(c):
            x, y = 26 + q * j, 24 + q * i; f = "#e5c27a" if (i + j) % 2 else "#4f9a6a"
            s += rc(x, y, q, q, f, INK, 1.3) + "".join(ln(x + 7 + 6 * k, y + 5, x + 7 + 6 * k, y + q - 5, "#0003", 1.4) if (i + j) % 2 else ln(x + 5, y + 7 + 6 * k, x + q - 5, y + 7 + 6 * k, "#0003", 1.4) for k in range(3))
    s += T(26 + q * c / 2, 16, str(c), 15, B) + T(12, 24 + q * r / 2 + 5, str(r), 15, O)
    return fig(s, 32 + q * c, 30 + q * r, cap, cap)


def gambar(a, cap, fig):
    import guide_sci
    k = int(a[0]) if a[0].isdigit() else 1; Q = [x.split("=", 1) for x in (a[1:] if a[0].isdigit() else a)]; s, W = "", 0
    for r, (ic, z) in enumerate(Q):
        n, v = z.rsplit(":", 1); v = float(v) / k; y = 24 + 46 * r; s += T(4, y + 5, n.replace("_", " "), 15, INK).replace("text-anchor='middle'", "text-anchor='start'")
        for i in range(int(v)): s += guide_sci.icon(ic, 104 + 38 * i, y, .38)
        if v % 1: s += "<svg x='%g' y='%g' width='19' height='38' viewBox='0 0 19 38'>%s</svg>" % (85 + 38 * int(v), y - 19, guide_sci.icon(ic, 19, 19, .38))
        s += ln(80, y + 22, 90 + 38 * max(1, -int(-v // 1)), y + 22, "#cfd8d2", 1.4); W = max(W, 92 + 38 * -int(-v // 1))
    return fig(s, W + 6, 46 * len(Q) + 4, cap, cap)


def peta(a, cap, fig):
    import guide_au
    w, h = map(int, a[0].split("x")); S = min(92, 470 // w); H = min(S, 62); fl = lambda t: re.sub(r"([A-Z])(\d+)", lambda m: m[1] + str(h + 1 - int(m[2])), t)
    q = [t.split(":")[0] + ":" + fl(t.split(":")[1]) if ":" in t else fl(t) for t in a[1:]]
    def f(s, W, Hh, alt, c):
        for i in range(h): s = s.replace(guide_au._t(16, 30 + H * i + H / 2 + 6, str(i + 1), 16, guide_au.G), T(16, 30 + H * i + H / 2 + 6, str(h - i), 16, G))
        for i in range(w): s = s.replace(guide_au._t(34 + S * i + S / 2, 20, chr(65 + i), 16, guide_au.G), T(34 + S * i + S / 2, 30 + H * h + 20, chr(65 + i), 16, G))
        return fig("<g transform='translate(0 -24)'>" + s + "</g>", W, Hh, cap, c)
    return guide_au.gmap([a[0]] + q, cap, f)


def timbang(a, cap, fig):
    d = {"<": 16, "=": 0, ">": -16}[a[1]]; L_, Q = a[0].replace("_", " "), a[2].replace("_", " "); s = "<path d='M130 128L160 60L190 128Z' fill='#cfd8d2' stroke='%s' stroke-width='2.5'/>" % INK + ln(60, 54 - d, 260, 54 + d, INK, 6) + circ(160, 54, 7, O)
    for x, y, t, c in ((60, 54 - d, L_, "#cfe8d9"), (260, 54 + d, Q, "#f6d9a8")): s += ln(x, y, x - 34, y + 38, INK, 1.8) + ln(x, y, x + 34, y + 38, INK, 1.8) + rc(x - 52, y + 38, 104, 28, c, INK, 2.2, 10) + T(x, y + 57, t, 14, INK)
    return fig(s, 320, 142, cap, cap)


def susun(a, cap, fig):
    h = guide_br.armada(a, cap, fig)
    for k, v in (("UM", "Rb"), ("DM", "PRb"), ("CM", "RRb"), ("C", "R"), ("D", "P"), ("U", "S")): h = h.replace(">%s</text>" % k, ">%s</text>" % v)
    return h


FIG = {"rupiah": rupiah, "congklak": congklak, "batik": batik, "kalender": kalender, "kelereng": kelereng, "anyam": anyam, "gambar": gambar, "timbang": timbang, "peta": peta, "susun": susun, "porogapit": guide_kr.nanum, "lidi": guide_in.FIG["tilli"],
       "nilai": guide_es.FIG["valor"], "turus": guide_eu.strich, "petak": guide_br.FIG["linha"], "bagian": guide_br.FIG["barrinhas"], "banding": guide_br.FIG["lado"], "piring": guide_it.FIG["piatti"]}
WORD = {"Yes": "Ya", "No": "Tidak", "AND": "DAN", "OR": "ATAU", "NOT": "BUKAN", "hundreds": "R", "tens": "P", "ones": "S", "thousands": "Rb", "écart": "selisih", "diferença": "selisih", "Differenz": "selisih", "differenza": "selisih", "diferencia": "selisih",
        "triangular prism": "prisma segitiga", "half of the circumference": "setengah keliling", "impossible": "mustahil", "unlikely": "kecil", "equal": "sama besar", "even chance": "sama besar", "likely": "besar", "certain": "pasti",
        "cube": "kubus", "cuboid": "balok", "sphere": "bola", "cylinder": "tabung", "cone": "kerucut", "pyramid": "limas", "prism": "prisma", "Key": "Keterangan", "Group": "Kelompok", "Tally": "Turus", "Frequency": "Banyak", "hour": "jam", "minute": "menit"}
