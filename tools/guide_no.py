# -*- coding: utf-8 -*-
"""
Pictures of the Norwegian classroom (used by guide.py). In no/ write 4536 -> 4 536, 12 500, 2,5, 3 · 4, 12 : 3, 17 : 5 = 3 rest 2, 3,50 kr, 25 %, 8.15, «…»
  !tallhopp 38 +20 +4 | c          empty number line: start and jumps;   !tallvenn 10 1+9 _+7 | c = tiervenner in a house;   !splitt 8 + 5 > 2 3 | c = the number after the sign split in two
  !oppstill 348 + 275 / 523 - 187 / 34 x 26 | c      oppstilling (H T E on top, mente, veksling);   !deling 864 6 | c = Norwegian long division, 864 : 6 = 144 with the steps under it
  !kroner 200kr 50kr 20kr 5kr 1kr | c   Norwegian notes and coins;   !kalenderark 5/2027 17 | c = page of the calendar with week numbers, Monday first
  !tier 234 | c = hundreds, tens, ones;   !bunter 34 | c = bundles of ten and single sticks;   !gradestokk -8 5 | c = thermometer with one or two marks
  !strikk rhhr/hrrh/hrrh | c = knitting pattern (r red, h white, b blue, g grey, s black);   !enhetstrapp km m cm mm m>cm | c
  !remse 45 / 20 ? | c = whole and parts;   !sammenlikn Ida:8 Noah:13 | c = two bars and the difference;   !like star 3x4 | c = equal groups;   !tellestrek Dyr Strek Antall / hund:5 katt:8 | c
  !pikto 2 apple=eple:4 star=...:3 | c = one picture = 2;   !prikkdiagram 3 4 4 5 | c;   !skaalvekt kaffe > te | c;   !turkart 6x5 hytte:B2 A1>C1>C3 | c = map with a route;   !tallruter 0 20 7 | c
  !forholdstabell boller 12 24 / mel_(dl) 5 ? / x2 | c = table of proportions with arrows;   !formeltrekant s v t | c"""
import calendar, datetime, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_au as A, guide_nl as N, guide_pl as L, guide_se as Q
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln


def deling(a, cap, fig):
    """864 : 6 = 144, each product written under with a minus sign and the next digit brought down"""
    n, d = a[0], int(a[1]); q, x0, y = 19, 34, 32; s = ""; cur = ""; Qt = ""; rows = []
    for i, z in enumerate(n):
        cur = str(int(cur + z)) if cur else z; v = int(cur); k = v // d
        if Qt or k or i == len(n) - 1:
            Qt += str(k)
            rows.append((i, cur, k * d, v - k * d)); cur = str(v - k * d) if v - k * d else ""
    for i, z in enumerate(n): s += T(x0 + i * q, y, z, 23)
    xe = x0 + len(n) * q + 8; s += T(xe, y, ":", 23); xe += 14
    for z in str(d): s += T(xe + 8, y, z, 23, B); xe += q
    s += T(xe + 12, y, "=", 23); xe += 32
    for z in Qt: s += T(xe, y, z, 23, G); xe += q
    rest = rows[-1][3]
    if rest: s += T(xe + 32, y, "rest %d" % rest, 18, R); xe += 72
    yy = y
    for j, (i, c, p, r) in enumerate(rows):
        yy += 26; P = str(p); w = max(len(P), len(c))
        s += "".join(T(x0 + (i - len(P) + 1 + t) * q, yy, z, 22, B) for t, z in enumerate(P)) + T(x0 + (i - len(P)) * q - 1, yy, "−", 20, B)
        s += ln(x0 + (i - w + .5) * q, yy + 7, x0 + (i + .5) * q, yy + 7, INK, 2)
        yy += 28; t = str(r); s += "".join(T(x0 + (i - len(t) + 1 + u) * q, yy, z, 22) for u, z in enumerate(t))
        if j + 1 < len(rows): s += T(x0 + (i + 1) * q, yy, n[i + 1], 22, O)
    return fig(s, int(xe + 8), int(yy + 12), cap, cap)


NOTE = {50: "#a9d3b0", 100: "#eba8a8", 200: "#a6c4e6", 500: "#f2bd86", 1000: "#c3b2dd"}
COIN = {1: (15, "#cfd5d9", 1), 5: (18, "#cfd5d9", 1), 10: (17, "#e8cc80", 0), 20: (20, "#e8cc80", 0)}
def kroner(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        v = int(re.match(r"\d+", t).group()); w = 96 if v in NOTE else 2 * COIN[v][0]
        if x > 8 and x + w > 460: W = max(W, x); x = 8; y += 62
        if v in NOTE: s += rc(x, y - 23, 96, 46, NOTE[v], INK, 2, 3) + "<path d='M%g %gq12 -12 24 0t24 0t24 0t24 0v12h-96Z' fill='#ffffff77'/>" % (x, y + 11) + T(x + 48, y + 5, "%d kr" % v, 19)
        else:
            r, c, h = COIN[v]; s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y - 4, r, c, INK)
            if h: s += "<circle cx='%g' cy='%g' r='4' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (x + r, y - 4, INK) + T(x + r, y + r + 12, "%d kr" % v, 13)
            else: s += T(x + r, y + 1, str(v), 15) + T(x + r, y + r + 12, "kr", 13)
        x += w + 11
    return fig(s, int(max(W, x)), y + 36, cap, cap)


MAN = "januar februar mars april mai juni juli august september oktober november desember".split()
def kalender(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 44
    s = T(8, 24, "%s %d" % (MAN[m - 1], y), 18, R, a="start") + T(40 + 7 * w, 24, "uke til venstre", 11, "#6b7680", a="end") + ln(4, 32, 40 + 7 * w, 32, INK, 2)
    s += "".join(T(40 + i * w + w / 2, 50, d, 13, R if i == 6 else INK) for i, d in enumerate("ma ti on to fr lø sø".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        d0 = next(d for d in wk if d); s += T(18, 78 + r * 30, str(datetime.date(y, m, d0).isocalendar()[1]), 13, B) + ln(36, 58 + r * 30, 36, 88 + r * 30, "#b8c2ca", 1.4)
        for i, d in enumerate(wk):
            if d: s += ("<circle cx='%g' cy='%g' r='13' fill='#ffd98a'/>" % (40 + i * w + w / 2, 73 + r * 30) if d in M else "") + T(40 + i * w + w / 2, 78 + r * 30, str(d), 15, R if i == 6 else INK)
    return fig(s, 46 + 7 * w, 64 + 30 * len(W), cap, cap)


def gradestokk(a, cap, fig):
    v = [int(t) for t in a]; lo = min(-10, min(v) - 2); hi = max(10, max(v) + 2); u = 190 / (hi - lo); Y = lambda t: 14 + (hi - t) * u
    s = rc(52, 6, 20, 204, "#fff", INK, 2.4, 10) + "<circle cx='62' cy='220' r='15' fill='%s' stroke='%s' stroke-width='2.4'/>" % (R, INK) + rc(57, Y(v[-1]), 10, 214 - Y(v[-1]), R, R, 0, 3)
    for t in range(lo, hi + 1):
        s += ln(74, Y(t), 86 if t % 5 == 0 else 80, Y(t), INK, 1.8 if t % 5 == 0 else 1)
        if t % 5 == 0: s += T(94, Y(t) + 5, ("−%d" % -t) if t < 0 else str(t), 13, B if t < 0 else INK, a="start")
    for t in v: s += "<path d='M46 %gl-14 -7v14Z' fill='%s'/>" % (Y(t), O) + T(28, Y(t) + 5, ("−%d°" % -t) if t < 0 else "%d°" % t, 14, O, a="end")
    if len(v) == 2:
        y1, y2 = Y(v[0]), Y(v[1]); s += "<path d='M130 %gq26 %g 0 %g' fill='none' stroke='%s' stroke-width='3'/>" % (y1, (y2 - y1) / 2, y2 - y1, G) + "<path d='M130 %gl%s' fill='%s'/>" % (y2, "10 2l-4 8Z" if y2 < y1 else "10 -2l-4 -8Z", G) + T(150, (y1 + y2) / 2 + 5, ("+%d" % (v[1] - v[0])) if v[1] > v[0] else "−%d" % (v[0] - v[1]), 17, G, a="start")
    return fig(s, 190, 240, cap, cap)


YARN = {"r": "#c0392b", "h": "#fbf7ee", "b": "#2f5f96", "g": "#9aa5ad", "s": "#2b3238"}
def strikk(a, cap, fig):
    P = a[0].split("/"); q = 22; s = ""
    for r, row in enumerate(P):
        for c, z in enumerate(row):
            if z in YARN: s += rc(6 + c * q, 6 + r * q, q, q, YARN[z], "#7a868f", 1) + "<path d='M%g %gl5 9l5 -9' fill='none' stroke='#00000033' stroke-width='2'/>" % (12 + c * q, 12 + r * q)
            else: s += rc(6 + c * q, 6 + r * q, q, q, "#fff", INK, 1.4) + T(6 + c * q + q / 2, 6 + r * q + 17, "?", 15, O)
    return fig(s, 12 + q * max(map(len, P)), 12 + q * len(P), cap, cap)


_eu = N._eu
FIG = {"tallhopp": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "tallvenn": _eu("haus"), "splitt": _eu("zerlege"), "oppstill": Q.uppst, "deling": deling, "kroner": kroner, "kalenderark": kalender, "bunter": L.patyczki, "formeltrekant": Q.triangel, "gradestokk": gradestokk, "strikk": strikk,
       "tier": A.mab, "enhetstrapp": S.escalera, "tallruter": S.tramos, "remse": F.barres, "sammenlikn": S.compara, "like": I.piatti, "tellestrek": _eu("strich"), "pikto": D.gambar, "prikkdiagram": V.nokta, "skaalvekt": D.timbang, "turkart": D.peta, "forholdstabell": N.vtab}
WORD = {"Yes": "Ja", "No": "Nei", "End": "Slutt", "hundreds": "H", "tens": "T", "ones": "E", "thousands": "Tu", "écart": "forskjell", "¿?": "forskjell", "selisih": "forskjell", "diferença": "forskjell", "diferencia": "forskjell", "differenza": "forskjell", "Differenz": "forskjell", "verschil": "forskjell", "różnica": "forskjell",
        "triangular prism": "trekantet prisme", "half of the circumference": "halve omkretsen", "impossible": "umulig", "unlikely": "liten sjanse", "equal": "like stor sjanse", "even chance": "like stor sjanse", "likely": "stor sjanse", "certain": "sikkert",
        "cube": "kube", "cuboid": "rett prisme", "sphere": "kule", "cylinder": "sylinder", "cone": "kjegle", "pyramid": "pyramide", "prism": "prisme", "Key": "Forklaring", "Group": "Gruppe", "Tally": "Strek", "Frequency": "Antall", "hour": "time", "minute": "minutt"}
