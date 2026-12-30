# -*- coding: utf-8 -*-
"""
Pictures of the Swedish classroom (used by guide.py). In se/ write 4536 -> 4 536, 12 500, 2,5, 12 : 3, 17 : 5 = 3 rest 2, 3 × 4 (åk 1-6) or 3 · 4 (from åk 7), 3,50 kr, 25 %, 8.15, ”…”
  !hopp 38 +20 +4 | c             empty number line: start and jumps, the landing places are worked out
  !talhus 10 1+9 _+7 | c          talkompisar in a house;   !talsplit 8 + 5 > 2 3 | c = the number after the sign split in two
  !uppst 348 + 275 / 523 - 187 / 34 x 26 / 3,5 + 1,25 | c     uppställning (H T E on top, minnessiffror, växling)
  !kortdiv 864 6 | c              kort division: the small remainders in front of the next digit, 864/6 = 144
  !kronor 100kr 20kr 5kr 1kr | c  Swedish notes and coins;   !almanacka 3/2027 23 | c = page of the calendar with week numbers, Monday first
  !tiobas 234 | c                 hundreds, tens, ones;   !stickor 34 | c = bundles of ten sticks and single sticks
  !enhet mil km>m ... | c         stairs of units:  !enhet km hm dam m dm cm mm m>cm;   !remsa 45 / 20 ? | c = whole and parts;   !staplar Ida:8 Noa:13 | c = two bars and the difference
  !tallrikar star 3x4 | c         equal groups;  !avprick Djur Streck Antal / hund:5 katt:8 | c = tally table
  !piktogram 2 apple=äpple:4 star=…:3 | c = one picture = 2;  !prickdiagram 3 4 4 5 | c;  !balansvag kaffe > te | c
  !orterkarta 6x5 skola:B2 A1>C1>C3 | c = map with a route;  !lador 0 20 7 | c = boxes from 0 to 20
  !proptabell bullar 12 24 / mjöl_(dl) 5 ? / x2 | c = table of proportions with arrows;  !triangel s v t | c = formula triangle"""
import calendar, datetime, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_au as A, guide_nl as N, guide_pl as L
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln


def uppst(a, cap, fig):
    s = F.posee(a + (["cassage"] if " - " in " ".join(a) else []), cap, fig)
    return re.sub(r">([ucd])</text>", lambda m: ">%s</text>" % {"c": "H", "d": "T", "u": "E"}[m[1]], s)


def kortdiv(a, cap, fig):
    A0, b = a[0], int(a[1]); s = ""; q = 34; cur = 0; Q = ""; x = 26
    for i, z in enumerate(A0):
        if cur: s += T(x - 15, 26, str(cur), 14, O)
        s += T(x, 34, z, 25); cur = cur * 10 + int(z); k = cur // b; cur %= b
        if Q or k or i == len(A0) - 1: Q += str(k)
        x += q
    W = x - 8; s += ln(8, 46, W, 46, INK, 2.6) + T((8 + W) / 2, 76, str(b), 25) + T(W + 18, 54, "=", 24); X = W + 44
    for z in Q: s += T(X, 54, z, 25, G); X += 17
    if cur: s += T(X + 36, 54, "rest %d" % cur, 18, R); X += 72
    return fig(s, X + 6, 88, cap, cap)


NOTE = {20: "#d9b6d6", 50: "#ecc08d", 100: "#a9c6e4", 200: "#a8d3b4", 500: "#e8a7a0"}
COIN = {1: (18, "#d99a72"), 2: (20, "#d99a72"), 5: (21, "#e7cf8e"), 10: (19, "#e7cf8e")}
def kronor(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        v = int(re.match(r"\d+", t).group()); w = 96 if v in NOTE else 2 * COIN[v][0]
        if x > 8 and x + w > 460: W = max(W, x); x = 8; y += 60
        if v in NOTE: s += rc(x, y - 24, 96, 48, NOTE[v], INK, 2, 4) + rc(x + 6, y - 18, 16, 36, "#ffffff88", INK, 1, 2) + T(x + 57, y + 7, "%d kr" % v, 19)
        else: r, c = COIN[v]; s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, c, INK) + T(x + r, y + 2, str(v), 16) + T(x + r, y + 13, "kr", 10)
        x += w + 9
    return fig(s, int(max(W, x)), y + 32, cap, cap)


MAN = "januari februari mars april maj juni juli augusti september oktober november december".split()
def almanacka(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 44; s = rc(4, 4, 34 + 7 * w, 28, B, INK, 1.6) + T(21 + 3.5 * w, 24, "%s %d" % (MAN[m - 1], y), 16, "#fff") + rc(4, 32, 34, 24, "#dfe6ee", INK, 1.2) + T(21, 49, "v.", 13)
    s += "".join(rc(38 + i * w, 32, w, 24, "#f6e3df" if i == 6 else "#eef1ee", INK, 1.2) + T(38 + i * w + w / 2, 49, d, 13, R if i == 6 else INK) for i, d in enumerate("må ti on to fr lö sö".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        d0 = next(d for d in wk if d); s += rc(4, 56 + r * 28, 34, 28, "#dfe6ee", INK, 1.2) + T(21, 76 + r * 28, str(datetime.date(y, m, d0).isocalendar()[1]), 14, B)
        for i, d in enumerate(wk): s += rc(38 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(38 + i * w + w / 2, 76 + r * 28, str(d), 15, R if i == 6 else INK) if d else "")
    return fig(s, 42 + 7 * w, 60 + 28 * len(W), cap, cap)


def triangel(a, cap, fig):
    p, q, r = (t.replace("_", " ") for t in a[:3])
    s = "<path d='M130 12L240 172H20Z' fill='#eef5fb' stroke='%s' stroke-width='3' stroke-linejoin='round'/>" % INK + ln(68, 102, 192, 102, INK, 2.6) + ln(130, 102, 130, 172, INK, 2.6) + T(130, 84, p, 28, R) + T(92, 150, q, 28, B) + T(168, 150, r, 28, G)
    return fig(s, 260, 184, cap, cap)


_eu = N._eu
FIG = {"hopp": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "talhus": _eu("haus"), "talsplit": _eu("zerlege"), "uppst": uppst, "kortdiv": kortdiv, "kronor": kronor, "almanacka": almanacka, "stickor": L.patyczki, "triangel": triangel,
       "tiobas": A.mab, "enhet": S.escalera, "lador": S.tramos, "remsa": F.barres, "staplar": S.compara, "tallrikar": I.piatti, "avprick": _eu("strich"), "piktogram": D.gambar, "prickdiagram": V.nokta, "balansvag": D.timbang, "orterkarta": D.peta, "proptabell": N.vtab}
WORD = {"Yes": "Ja", "No": "Nej", "AND": "OCH", "OR": "ELLER", "NOT": "INTE", "hundreds": "H", "tens": "T", "ones": "E", "thousands": "Tu", "écart": "skillnad", "¿?": "skillnad", "selisih": "skillnad", "diferença": "skillnad", "diferencia": "skillnad", "differenza": "skillnad", "Differenz": "skillnad", "verschil": "skillnad", "różnica": "skillnad",
        "triangular prism": "tresidigt prisma", "half of the circumference": "halva omkretsen", "impossible": "omöjligt", "unlikely": "liten chans", "equal": "lika stor chans", "even chance": "lika stor chans", "likely": "stor chans", "certain": "säkert",
        "cube": "kub", "cuboid": "rätblock", "sphere": "klot", "cylinder": "cylinder", "cone": "kon", "pyramid": "pyramid", "prism": "prisma", "Key": "Förklaring", "Group": "Grupp", "Tally": "Streck", "Frequency": "Antal", "hour": "timme", "minute": "minut"}
