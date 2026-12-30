# -*- coding: utf-8 -*-
"""
Pictures of the Swiss classroom (used by guide.py). In ch/ write 2.5, 4500 (the page shows 4’500), 3 × 4 (Gymnasium: 3 · 4), 12 : 3, 17 : 5 = 3 Rest 2, 3.50 Fr., 45 Rp., 8:15 Uhr, «…», ss instead of ß
  !franken 50Fr 20Fr 5Fr 2Fr 50Rp 20Rp | c     Swiss notes (10 … 1000) and coins (5, 10, 20, 50 Rp., 1, 2, 5 Fr.)
  !gondeln 4x6 | c = 4 gondolas with 6 people each;   !gondeln 4x6 -1 | c = the last gondola is empty (dashed)
  !wegweiser Säntis=3_h_15_min Ebenalp=1_h_30_min | c      yellow signpost with walking times
  !profil Tal,500 Hütte,1400 Gipfel,2100 | c    height profile (metres above sea level)
  !fahrplan Bern,8:04 Olten,8:31 Zürich,9:02 | c     a railway line with stops and times
  !kreuz | c = Swiss cross on squared paper;   !kreuz achse | c = with its lines of symmetry
  !jass 9 3 | c = the 36 cards as a 4 × 9 field, 9 = one suit coloured, 3 of them ringed
  !rechenstrich 38 +20 +4 | c;   !ihaus 10 1+9 _+7 | c;   !teile 8 + 5 > 2 3 | c;   !schriftlich 348 + 275 | c;   !buendel 34 | c;   !zehnersystem 234 | c;   !monat 5/2027 17 | c
  !einheiten km m cm mm m>cm | c;   !balken 45 / 20 ? | c;   !vergleich Ida:8 Noah:13 | c;   !gruppen star 3x4 | c;   !bildzeichen 2 apple=Apfel:4 | c;   !dreisatz Brötli 12 24 / Mehl_(g) 500 ? / x2 | c;   !grad -8 5 | c"""
import calendar, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_au as A, guide_nl as N, guide_pl as L, guide_se as Q, guide_no as O_, guide_dk as K
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln

NOTE = {10: "#f3df8a", 20: "#efb3b0", 50: "#bfe0b4", 100: "#b5cbe6", 200: "#dcc3a4", 1000: "#d3c3e6"}
COIN = {5: (13, "#e8cc80"), 10: (14, "#d5dade"), 20: (15.5, "#d5dade"), 50: (14, "#d5dade"), 100: (17, "#d5dade"), 200: (20, "#d5dade"), 500: (23, "#d5dade")}
def franken(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        m = re.match(r"(\d+)(Fr|Rp)", t); v = int(m[1]); note = m[2] == "Fr" and v in NOTE; r = 0 if note else COIN[v * (100 if m[2] == "Fr" else 1)][0]; w = 92 if note else 2 * r
        if x > 8 and x + w > 460: W = max(W, x); x = 8; y += 66
        if note: s += rc(x, y - 23, 92, 46, NOTE[v], INK, 2, 3) + "<circle cx='%g' cy='%g' r='14' fill='#ffffff88'/>" % (x + 74, y) + T(x + 36, y + 6, str(v), 22) + T(x + 74, y + 5, "Fr.", 13)
        else: s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y - 4, r, COIN[v * (100 if m[2] == "Fr" else 1)][1], INK) + T(x + r, y + 1, str(v), 14) + T(x + r, y + r + 12, m[2] + ".", 12)
        x += w + 15
    return fig(s, int(max(W, x)), y + 38, cap, cap)


def gondeln(a, cap, fig):
    n, k = map(int, a[0].lower().split("x")); e = -int(a[1]) if len(a) > 1 else 0; c = min(k, 5 if k > 4 else 2 if k == 4 else k); z = -(-k // c); w = max(46, c * 15 + 16); h = z * 15 + 30; per = min(n, max(1, 470 // (w + 14))); s = ""; rows = -(-n // per)
    for i in range(n):
        q, r = i % per, i // per; x, y = 8 + q * (w + 14), 14 + r * (h + 40); off = i >= n - e
        if q == 0: s += ln(0, y, 16 + min(n - r * per, per) * (w + 14), y, INK, 2.4)
        s += ln(x + w / 2, y, x + w / 2, y + 16, INK, 2.4) + "<rect x='%g' y='%g' width='%g' height='%g' rx='9' fill='%s' stroke='%s' stroke-width='2.2'%s/>" % (x, y + 16, w, h, "#fff" if off else "#f6d56b", INK, " stroke-dasharray='5 4'" if off else "")
        if not off: s += "".join("<circle cx='%g' cy='%g' r='5.6' fill='%s' stroke='%s' stroke-width='1.3'/>" % (x + w / 2 + (j % c - (min(c, k - j // c * c) - 1) / 2) * 15, y + 32 + j // c * 15, B, INK) for j in range(k))
    return fig(s, 16 + per * (w + 14), 10 + rows * (h + 40), cap, cap)


def wegweiser(a, cap, fig):
    P = [t.replace("_", " ").split("=") for t in a]; w = max(max(len(p) + len(z) for p, z in P) * 9.4 + 76, 210); s = rc(24, 6, 12, 40 * len(P) + 34, "#8a9299", INK, 2)
    for i, (p, z) in enumerate(P):
        y = 14 + 40 * i; s += "<path d='M14 %gH%gL%g %gL%g %gH14Z' fill='#f6cf3a' stroke='%s' stroke-width='2.2'/>" % (y, w - 18, w, y + 16, w - 18, y + 32, INK) + T(24, y + 22, p, 16, a="start") + T(w - 26, y + 22, z, 16, a="end")
    return fig(s, int(w + 8), 40 * len(P) + 44, cap, cap)


def profil(a, cap, fig):
    P = [(p.replace("_", " "), float(h)) for p, h in (t.split(",") for t in a)]; lo, hi = min(h for _, h in P), max(h for _, h in P); W, n = 420, len(P); Y = lambda h: 166 - (h - lo) / ((hi - lo) or 1) * 118; X = lambda i: 46 + i * (W - 60) / (n - 1)
    pt = " ".join("%.1f,%.1f" % (X(i), Y(h)) for i, (_, h) in enumerate(P)); s = "<polygon points='%.1f,190 %s %.1f,190' fill='#cfe3c4'/><polyline points='%s' fill='none' stroke='%s' stroke-width='3.4' stroke-linejoin='round'/>" % (X(0), pt, X(n - 1), pt, G)
    for i, (p, h) in enumerate(P): s += "<circle cx='%.1f' cy='%.1f' r='5' fill='%s' stroke='%s' stroke-width='1.6'/>" % (X(i), Y(h), O, INK) + T(X(i), Y(h) - 12, "{:,.0f}".format(h).replace(",", "’"), 14) + T(X(i), 207 if i % 2 == 0 or n < 5 else 224, p, 14, B)
    return fig(s + ln(X(0), 190, X(n - 1), 190, INK, 2), W + 24, 230 if n > 4 else 214, cap, cap)


def fahrplan(a, cap, fig):
    P = [t.replace("_", " ").split(",") for t in a]; g = max(84, max(len(p) for p, _ in P) * 9 + 14); s = ln(40, 44, 40 + g * (len(P) - 1), 44, R, 5)
    for i, (p, z) in enumerate(P): x = 40 + g * i; s += "<circle cx='%g' cy='44' r='8' fill='#fff' stroke='%s' stroke-width='3'/>" % (x, INK) + T(x, 26, z, 16) + T(x, 74, p, 15, B)
    return fig(s, 80 + g * (len(P) - 1), 84, cap, cap)


def kreuz(a, cap, fig):
    """the cross on a field of 32 x 32: arms 6 wide and 7 long (the shape fixed by law is one sixth longer than wide)"""
    q = 6.5; s = rc(6, 6, 32 * q, 32 * q, "#d8322a", INK, 2) + rc(6 + 13 * q, 6 + 6 * q, 6 * q, 20 * q, "#fff", "#fff", 0) + rc(6 + 6 * q, 6 + 13 * q, 20 * q, 6 * q, "#fff", "#fff", 0); m = 6 + 16 * q; e = 6 + 32 * q
    if a and a[0] == "achse":
        for x, y, X, Y in ((m, 0, m, e + 6), (0, m, e + 6, m), (0, 0, e + 6, e + 6), (e + 6, 0, 0, e + 6)): s += "<path d='M%g %gL%g %g' stroke='%s' stroke-width='2.6' stroke-dasharray='7 5'/>" % (x, y, X, Y, B)
    return fig(s, int(e + 6), int(e + 6), cap, cap)


def jass(a, cap, fig):
    n = int(a[0]) if a else 9; k = int(a[1]) if len(a) > 1 else 0; C = "6 7 8 9 10 U O K A".split(); s = ""
    for i in range(36):
        r, c = divmod(i, 9); x, y = 6 + c * 38, 6 + r * 46; s += rc(x, y, 32, 40, "#ffe08a" if i < n else "#fff", INK, 1.8, 4) + T(x + 16, y + 26, C[c], 15, R if i < n else INK)
        if i < k: s += "<circle cx='%g' cy='%g' r='15' fill='none' stroke='%s' stroke-width='2.6'/>" % (x + 16, y + 20, B)
    return fig(s, 348, 190, cap, cap)


def monat(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 44; MN = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
    s = rc(4, 2, 7 * w, 30, "#d8322a", INK, 1.6) + T(4 + 3.5 * w, 23, "%s %d" % (MN[m - 1], y), 17, "#fff") + "".join(T(4 + i * w + w / 2, 50, d, 14, R if i == 6 else INK) for i, d in enumerate("Mo Di Mi Do Fr Sa So".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk):
            if d: s += ("<circle cx='%g' cy='%g' r='14' fill='#ffd98a'/>" % (4 + i * w + w / 2, 73 + r * 30) if d in M else "") + T(4 + i * w + w / 2, 78 + r * 30, str(d), 15, R if i == 6 else INK)
    return fig(s, 8 + 7 * w, 64 + 30 * len(W), cap, cap)


_eu = N._eu
FIG = {"franken": franken, "gondeln": gondeln, "wegweiser": wegweiser, "profil": profil, "fahrplan": fahrplan, "kreuz": kreuz, "jass": jass, "monat": monat,
       "rechenstrich": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "ihaus": _eu("haus"), "teile": _eu("zerlege"), "schriftlich": lambda a, c, f: Q.uppst(a, c, f).replace(">T<", ">Z<").replace(">Tu<", ">T<"), "buendel": L.patyczki, "grad": O_.gradestokk, "zehnersystem": A.mab, "einheiten": S.escalera, "balken": F.barres, "vergleich": S.compara,
       "gruppen": I.piatti, "bildzeichen": D.gambar, "dreisatz": N.vtab}
WORD = {"Yes": "Ja", "No": "Nein", "End": "Ende", "AND": "UND", "OR": "ODER", "NOT": "NICHT", "hundreds": "H", "tens": "Z", "ones": "E", "thousands": "T", "écart": "Unterschied", "¿?": "Unterschied", "selisih": "Unterschied", "diferença": "Unterschied", "diferencia": "Unterschied", "differenza": "Unterschied", "Differenz": "Unterschied", "verschil": "Unterschied",
        "triangular prism": "Dreiecksprisma", "half of the circumference": "halber Umfang", "impossible": "unmöglich", "unlikely": "selten", "equal": "halb/halb", "even chance": "halb/halb", "likely": "oft", "certain": "sicher",
        "cube": "Würfel", "cuboid": "Quader", "sphere": "Kugel", "cylinder": "Zylinder", "cone": "Kegel", "pyramid": "Pyramide", "prism": "Prisma", "Key": "Legende", "Group": "Gruppe", "Tally": "Striche", "Frequency": "Anzahl", "hour": "Stunde", "minute": "Minute"}
