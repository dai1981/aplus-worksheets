# -*- coding: utf-8 -*-
"""
Pictures of the Danish classroom (used by guide.py). In dk/ write 4.536, 12.500, 2,5, 3 · 4, 12 : 3, 17 : 5 = 3 rest 2, 3,50 kr., 25 %, 8.15, »…«
  !talhop 38 +20 +4 | c          empty number line: start and jumps;   !tiervenhus 10 1+9 _+7 | c = tiervenner in a house;   !opdel 8 + 5 > 2 3 | c = the number after the sign split in two
  !opstil 348 + 275 ; !opstil 523 - 187 ; !opstil 34 x 26 | c      opstilling (H T E on top, mente, låne);   !trappe 864 6 | c = division as a staircase, 864 : 6 = 144
  !kontanter 200kr 50kr 20kr 2kr 50øre | c   Danish notes and coins (50 øre, 1, 2, 5, 10, 20; 50, 100, 200, 500);   !maaned 5/2027 17 | c = page of the calendar with week numbers, Monday first
  !tiere 234 | c = hundreds, tens, ones;   !bundter 34 | c = bundles of ten and single sticks;   !termo -8 5 | c = thermometer with one or two marks
  !klodser 3x4 | c = building bricks: rows of studs, one colour for each row (3 · 4);   !perler rhhr/hrrh/hr?h | c = bead plate (r red, h white, b blue, g green, y yellow, s black, . empty)
  !enhedstrappe km m cm mm m>cm | c;   !bjaelke 45 / 20 ? | c = whole and parts;   !forskel Ida:8 Noah:13 | c = two bars and the difference;   !ens star 3x4 | c = equal groups;   !taelle Dyr Streg Antal / hund:5 kat:8 | c
  !piktog 2 apple=æble:4 star=...:3 | c = one picture = 2;   !prikker 3 4 4 5 | c;   !skaal kaffe > te | c;   !skattekort 6x5 hus:B2 A1>C1>C3 | c = map with a route;   !tallinje 0 20 7 | c
  !forhold boller 12 24 / mel_(dl) 5 ? / x2 | c = table of proportions with arrows;   !trekant s v t | c"""
import calendar, datetime, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_au as A, guide_nl as N, guide_pl as L, guide_se as Q, guide_no as O_
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln

NOTE = {50: "#c9b1d9", 100: "#e8cf8e", 200: "#a9d3b0", 500: "#a6c4e6"}
COIN = {.5: (13, "#d79a63", 0), 1: (13, "#cfd5d9", 1), 2: (15, "#cfd5d9", 1), 5: (18, "#cfd5d9", 1), 10: (16, "#e8cc80", 0), 20: (19, "#e8cc80", 0)}
def kontanter(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        v = .5 if "øre" in t else int(re.match(r"\d+", t).group()); w = 96 if v in NOTE else 2 * COIN[v][0]
        if x > 8 and x + w > 460: W = max(W, x); x = 8; y += 62
        if v in NOTE: s += rc(x, y - 23, 96, 46, NOTE[v], INK, 2, 3) + "<path d='M%g %gq22 -20 44 0t44 0' fill='none' stroke='#ffffffcc' stroke-width='4'/>" % (x + 4, y + 12) + T(x + 48, y + 5, "%d kr." % v, 19)
        else:
            r, c, h = COIN[v]; s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y - 4, r, c, INK); n = "50 øre" if v == .5 else "%d kr." % v
            if h: s += "<circle cx='%g' cy='%g' r='4' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (x + r, y - 4, INK)
            else: s += T(x + r, y + 1, "50" if v == .5 else str(v), 13)
            s += T(x + r, y + r + 12, n, 12)
        x += w + 15
    return fig(s, int(max(W, x)), y + 36, cap, cap)


MAN = "januar februar marts april maj juni juli august september oktober november december".split()
def maaned(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 44
    s = T(8, 24, "%s %d" % (MAN[m - 1], y), 18, R, a="start") + T(40 + 7 * w, 24, "ugenummer til venstre", 11, "#6b7680", a="end") + ln(4, 32, 40 + 7 * w, 32, INK, 2)
    s += "".join(T(40 + i * w + w / 2, 50, d, 13, R if i == 6 else INK) for i, d in enumerate("ma ti on to fr lø sø".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        d0 = next(d for d in wk if d); s += T(18, 78 + r * 30, str(datetime.date(y, m, d0).isocalendar()[1]), 13, B) + ln(36, 58 + r * 30, 36, 88 + r * 30, "#b8c2ca", 1.4)
        for i, d in enumerate(wk):
            if d: s += ("<circle cx='%g' cy='%g' r='13' fill='#ffd98a'/>" % (40 + i * w + w / 2, 73 + r * 30) if d in M else "") + T(40 + i * w + w / 2, 78 + r * 30, str(d), 15, R if i == 6 else INK)
    return fig(s, 46 + 7 * w, 64 + 30 * len(W), cap, cap)


BR = ["#e25b4c", "#3f7fc4", "#f3c33c", "#4fa35a", "#ef8a3a", "#8a63b0"]
def klodser(a, cap, fig):
    """3x4 = three rows of four studs, each row its own brick; several: 3x4 2x4"""
    s, x, H = "", 8, 0
    for t in a:
        r, c = map(int, t.lower().split("x")); q = min(26, 220 / c)
        for i in range(r):
            y = 8 + i * (q + 5); s += rc(x, y, c * q, q, BR[i % 6], INK, 2, 3)
            s += "".join("<circle cx='%g' cy='%g' r='%g' fill='#ffffff55' stroke='%s' stroke-width='1.5'/>" % (x + j * q + q / 2, y + q / 2, q * .3, INK) for j in range(c))
        s += T(x + c * q / 2, 8 + r * (q + 5) + 16, "%d · %d" % (r, c) if r > 1 else str(c), 15); H = max(H, 8 + r * (q + 5) + 26); x += c * q + 28
    return fig(s, int(x - 18), int(H), cap, cap)


BEAD = {"r": "#d1352f", "h": "#fdfdf8", "b": "#2f6fb0", "g": "#3f9a55", "y": "#f3c33c", "s": "#2b3238"}
def perler(a, cap, fig):
    P = a[0].split("/"); q = 23; s = rc(3, 3, q * max(map(len, P)) + 6, q * len(P) + 6, "#eef2f5", "#9aa5ad", 1.6, 4)
    for r, row in enumerate(P):
        for c, z in enumerate(row):
            X, Y = 6 + c * q + q / 2, 6 + r * q + q / 2
            if z in BEAD: s += "<circle cx='%g' cy='%g' r='10' fill='%s' stroke='%s' stroke-width='1.4'/><circle cx='%g' cy='%g' r='3.4' fill='#eef2f5' stroke='%s' stroke-width='1'/>" % (X, Y, BEAD[z], INK, X, Y, INK)
            elif z == "?": s += T(X, Y + 6, "?", 16, O)
            else: s += "<circle cx='%g' cy='%g' r='2.4' fill='#9aa5ad'/>" % (X, Y)
    return fig(s, 12 + q * max(map(len, P)), 12 + q * len(P), cap, cap)


_eu = N._eu
FIG = {"talhop": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "tiervenhus": _eu("haus"), "opdel": _eu("zerlege"), "opstil": Q.uppst, "trappe": O_.deling, "kontanter": kontanter, "maaned": maaned, "bundter": L.patyczki, "trekant": Q.triangel, "termo": O_.gradestokk,
       "klodser": klodser, "perler": perler, "tiere": A.mab, "enhedstrappe": S.escalera, "tallinje": S.tramos, "bjaelke": F.barres, "forskel": S.compara, "ens": I.piatti, "taelle": _eu("strich"), "piktog": D.gambar, "prikker": V.nokta, "skaal": D.timbang, "skattekort": D.peta, "forhold": N.vtab}
WORD = {"Yes": "Ja", "No": "Nej", "End": "Slut", "hundreds": "H", "tens": "T", "ones": "E", "thousands": "Tu", "écart": "forskel", "¿?": "forskel", "selisih": "forskel", "diferença": "forskel", "diferencia": "forskel", "differenza": "forskel", "Differenz": "forskel", "verschil": "forskel", "różnica": "forskel",
        "triangular prism": "trekantet prisme", "half of the circumference": "halv omkreds", "impossible": "umuligt", "unlikely": "usandsynligt", "equal": "lige stor chance", "even chance": "lige stor chance", "likely": "sandsynligt", "certain": "sikkert",
        "cube": "terning", "cuboid": "kasse", "sphere": "kugle", "cylinder": "cylinder", "cone": "kegle", "pyramid": "pyramide", "prism": "prisme", "Key": "Forklaring", "Group": "Gruppe", "Tally": "Streger", "Frequency": "Antal", "hour": "time", "minute": "minut"}
