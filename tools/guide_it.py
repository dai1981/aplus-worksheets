# -*- coding: utf-8 -*-
"""
Pictures of the Italian classroom (used by guide.py). In it/ write 4536, 12 000, 2,5, 12 : 3, 23 : 5 = 4 con resto 3, 3,50 €, P(3; 5), « … »
  !colonna 367 + 258 / 52 - 18 / 34 x 26 / 3,5 + 1,25 | c     operazione in colonna: h da u on top, riporti in circles, the cambio crossed out
  !divisione 785 6 | c            long division with the divisor on the right (only the remainders);   !divisione 87 5 2 = two decimals
  !abaco 2 3 5 | c                abacus with rods: beads on u, da, h, uk, dak (the last number is u);   !abaco 2 3 , 4 = with tenths
  !scala km hm dam m dm cm mm km>m | c     staircase of the units with × 10 and : 10
  !regoli 10 / 7 3 / 6 4 | c      regoli (numeri in colore), one train in each row
  !linea 0 20 7 | c               linea dei numeri made of boxes; more numbers = coloured
  !tabella h da u / 4 5 3 | c     place-value table with coloured heads
  !mese 3/2027 21 | c             calendar page, Monday first, days marked
  !piatti star 3x4 | c            equal groups: 3 plates with 4 things (icons of guide_sci)
  !barre 34:pere / 20:mature ?:acerbe | c     the whole and the parts      !confronta Ada:8 Leo:11 | c     two bars and the difference"""
import re
import guide_fr as F, guide_es as S
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln
NM = {"c": "h", "d": "da", "u": "u"}


def colonna(a, cap, fig):
    s = F.posee(a + (["cassage"] if "-" in a else []), cap, fig)
    return re.sub(r">([ucd])</text>", lambda m: ">%s</text>" % NM[m[1]], s)


COL = ["#d9483b", "#2f6fb4", "#2f8f57", "#c9791a", "#7c5cc4", "#8a5a32"]
def abaco(a, cap, fig):
    t = " ".join(a).split(" , "); L, D = t[0].split(), t[1].split() if len(t) > 1 else []
    P = ["dak", "uk", "h", "da", "u"][-len(L):] + ["d", "c", "m"][:len(D)]; V = [int(x) for x in L + D]; w, H = 52, 9 * 14 + 14; s = ""
    for i, (p, v) in enumerate(zip(P, V)):
        x = 34 + i * w; c = {"dak": COL[4], "uk": COL[3], "h": COL[2], "da": COL[1], "u": COL[0], "d": COL[5], "c": "#5f8f8f", "m": "#8f5f7f"}[p]
        s += ln(x, 10, x, 10 + H, "#8a5a32", 4) + "".join("<rect x='%g' y='%g' width='34' height='12' rx='6' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x - 17, H - 4 - 14 * k, c, INK) for k in range(v))
        s += T(x, H + 42, p, 16, c) + T(x, H + 66, str(v), 20, INK)
    s += rc(6, 8 + H, len(V) * w + 4, 14, "#c79a62", INK, 2, 4)
    if D: s += T(34 + len(L) * w - w / 2, H + 66, ",", 24, INK)
    return fig(s, len(V) * w + 16, H + 76, cap, cap)


HEAD = {"dak": "#d9c9ee", "uk": "#fbe6b0", "h": "#cfe9d6", "da": "#cfe0f4", "u": "#fbd9d1", "d": "#ead9c4", "c": "#d3e6e6", "m": "#ead3e0"}
def tabella(a, cap, fig):
    L = [r.split() for r in " ".join(a).split(" / ")]; n = max(map(len, L)); w = 48; s = ""
    for r, row in enumerate(L):
        for i, t in enumerate(row):
            s += rc(4 + i * w, 4 + r * 34, w, 34, HEAD.get(t, "#eee") if r == 0 else "#fff", INK, 1.8) + T(4 + i * w + w / 2, 28 + r * 34, "" if t == "_" else t.replace("_", " "), 18 if r else 16, INK)
    return fig(s, 8 + n * w, 8 + len(L) * 34, cap, cap)


MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
def mese(a, cap, fig):
    import calendar
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 46; s = rc(4, 4, 7 * w, 28, "#2f8f57", INK, 1.6) + T(4 + 3.5 * w, 24, "%s %d" % (MESI[m - 1], y), 16, "#fff")
    s += "".join(rc(4 + i * w, 32, w, 24, "#e3f0e6", INK, 1.2) + T(4 + i * w + w / 2, 49, d, 12.5, R if i == 6 else INK) for i, d in enumerate("lun mar mer gio ven sab dom".split()))
    W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk): s += rc(4 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(4 + i * w + w / 2, 76 + r * 28, str(d), 15, R if i == 6 and d not in M else INK) if d else "")
    return fig(s, 8 + 7 * w, 60 + 28 * len(W), cap, cap)


def piatti(a, cap, fig):
    import guide_sci
    g, n = map(int, a[1].split("x")); per = min(g, 3 if g < 7 else 4); w = 108; s = ""; c = 1 if n == 1 else 2 if n < 5 else 3; r = -(-n // c); z = .36 if n < 5 else .27; st = 100 * z
    for i in range(g):
        cx, cy = 54 + i % per * w, 54 + i // per * w
        s += "<circle cx='%d' cy='%d' r='49' fill='#fdf6e6' stroke='#c79a62' stroke-width='3'/><circle cx='%d' cy='%d' r='42' fill='#fff' stroke='#e2cda6' stroke-width='1.4'/>" % (cx, cy, cx, cy)
        for j in range(n):
            k = c if j // c < r - 1 or n % c == 0 else n % c
            s += guide_sci.icon(a[0], cx + (j % c - (k - 1) / 2) * st, cy + (j // c - (r - 1) / 2) * st, z)
    return fig(s, per * w, (g - 1) // per * w + w, cap, cap)


FIG = {"mese": mese, "piatti": piatti, "colonna": colonna, "divisione": S.caja, "abaco": abaco, "scala": S.escalera, "regoli": S.regletas, "linea": S.tramos, "tabella": tabella, "barre": F.barres, "confronta": S.compara}
WORD = {"Yes": "Sì", "No": "No", "AND": "E", "OR": "O", "NOT": "NON", "hundreds": "h", "tens": "da", "ones": "u", "thousands": "uk", "écart": "differenza", "triangular prism": "prisma", "half of the circumference": "metà circonferenza", "impossible": "impossibile", "unlikely": "poco probabile", "equal": "uguale", "likely": "molto probabile", "certain": "certo",
        "cube": "cubo", "cuboid": "parallelepipedo", "sphere": "sfera", "cylinder": "cilindro", "cone": "cono", "pyramid": "piramide", "prism": "prisma", "Key": "Legenda", "Group": "Gruppo", "Tally": "Crocette", "Frequency": "Totale", "hour": "ore", "minute": "minuti"}
