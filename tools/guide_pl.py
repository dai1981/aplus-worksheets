# -*- coding: utf-8 -*-
"""
Pictures of the Polish classroom (used by guide.py). In pl/ write 4536, 12 500, 2,5, 12 : 3, 17 : 5 = 3 r. 2, 3 · 4, 3,50 zł, 25%, 8:15, „ … ”
  !liczydlo 10 7 | c              liczydło: 10 beads pushed on the first wire, 7 on the second (five red, five blue)
  !skoki 38 +20 +4 | c            empty number line: start and jumps, the landing places are worked out
  !domek 10 1+9 _+7 | c           domek liczbowy;   !rozbij 8 + 5 > 2 3 | c = the number after the sign split in two
  !pisemnie 348 + 275 / 523 - 187 / 34 x 26 / 3,5 + 1,25 | c     written calculation (S D J on top, carries, exchanges)
  !podziel 864 6 | c              Polish long division: the result above the line, 864 : 6
  !graf 7 +5 12 -3 9 | c          graf strzałkowy: numbers in circles, arrows with the operation (? = to find)
  !drzewko (12+8)*3 | c           drzewko obliczeń: every operation joins two numbers, down to the result
  !zlote 10zł 2zł 50gr 5gr | c    Polish notes and coins;   !kartka 3/2027 23 | c = page of the calendar, Monday first
  !patyczki 34 | c                bundles of ten sticks and single sticks
  !schody km m dm cm mm km>m | c  stairs of units;   !pasek 45 / 20 ? | c = whole and parts;   !roznica Ola:8 Staś:13 | c = two bars
  !talerze star 3x4 | c           equal groups;  !zapis Zwierzę Kreski Liczba / pies:5 kot:8 | c = tally table
  !obrazki 2 apple=jabłko:4 star=…:3 | c = pictogram (one picture = 2);  !kropki 3 4 4 5 | c = dot plot
  !szalka kawa > herbata | c;  !plan 6x5 szkoła:B2 A1>C1>C3 | c = map with a route;  !okienka 0 20 7 | c = boxes from 0 to 20
  !stosunek jajka 2 4 6 / mąka 100 200 ? / x2 x3 | c = table of proportions with arrows"""
import calendar, re
import guide_fr as F, guide_es as S, guide_it as I, guide_id as D, guide_tr as V, guide_au as A, guide_nl as N
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln


def liczydlo(a, cap, fig):
    n = len(a); s = rc(4, 6, 14, 40 * n + 12, "#d9a45c", INK, 2, 3) + rc(402, 6, 14, 40 * n + 12, "#d9a45c", INK, 2, 3) + rc(4, 6, 412, 8, "#d9a45c", INK, 2, 3) + rc(4, 40 * n + 10, 412, 8, "#d9a45c", INK, 2, 3)
    for r, t in enumerate(a):
        y = 34 + 40 * r; k = int(t); s += ln(18, y, 402, y, "#8a938f", 3)
        for i in range(10): s += "<ellipse cx='%g' cy='%g' rx='12' ry='15' fill='%s' stroke='%s' stroke-width='2'/>" % (34 + 25 * i if i < k else 386 - 25 * (9 - i), y, R if i < 5 else B, INK)
    return fig(s, 420, 40 * n + 24, cap, cap)


def pisemnie(a, cap, fig):
    s = F.posee(a + (["cassage"] if " - " in " ".join(a) else []), cap, fig)
    return re.sub(r">([ucd])</text>", lambda m: ">%s</text>" % {"c": "S", "d": "D", "u": "J"}[m[1]], s).replace(">×</text>", ">·</text>")


def podziel(a, cap, fig):
    A0, b = a[0], int(a[1]); q = 24; X = lambda i: 34 + q * i; s = ""; cur = 0; st = 0; y = 62; n = len(A0); Q = ""
    s += "".join(T(X(i), 62, z, 23) for i, z in enumerate(A0)) + ln(X(0) - 14, 40, X(n - 1) + 14, 40) + T(X(n - 1) + 26, 61, ":", 23) + T(X(n - 1) + 40 + 6.5 * len(str(b)), 62, str(b), 23)
    for i, z in enumerate(A0):
        cur = cur * 10 + int(z)
        if not st and cur < b: continue
        p = cur // b * b; k = cur // b; cur -= p; w = len(str(p)); s += T(X(i), 32, str(k), 23, O)
        y += 28; s += "".join(T(X(i - w + 1 + j), y, c, 21, B) for j, c in enumerate(str(p))) + T(X(i - w + 1) - 18, y - 1, "−", 20, INK) + ln(X(i - w + 1) - 12, y + 7, X(i) + 12, y + 7, INK, 2); y += 29
        t = str(cur) + (A0[i + 1] if i + 1 < n else ""); t = t if i + 1 < n else str(cur); e = i + (1 if i + 1 < n else 0)
        s += "".join(T(X(e - len(t) + 1 + j), y, c, 22, G if i + 1 == n else INK) for j, c in enumerate(t)); st = 1
    return fig(s, X(n - 1) + 54 + 13 * len(str(b)), y + 14, cap, cap)


def graf(a, cap, fig):
    s, x = "", 30; q = 118
    for i, t in enumerate(a):
        if i % 2: s += ln(x - q + 26, 48, x - 34, 48, B, 2.6) + "<path d='M%g 48l-10 -6v12Z' fill='%s'/>" % (x - 26, B) + T(x - q / 2, 36, t.replace("*", "· ").replace(":", ": ").replace("-", "− ").replace("+", "+ ").replace("_", " "), 17, B)
        else: s += "<circle cx='%g' cy='48' r='25' fill='%s' stroke='%s' stroke-width='2.4'/>" % (x, "#fff3d6" if t != "?" else "#fff", INK if t != "?" else O) + T(x, 55, t, 19, INK if t != "?" else O); x += q
    return fig(s, x - q + 32, 80, cap, cap)


def drzewko(a, cap, fig):
    import ast
    src = "".join(a).replace(":", "/"); src = src.replace(",", "."); t = ast.parse(src, mode="eval").body; W = []; out = []; f = lambda v: ("%.6g" % v)
    def go(n):
        if isinstance(n, ast.Constant): W.append(n.value); return (len(W) - 1), 0, n.value, None
        l, r = go(n.left), go(n.right); sg = {"Add": "+", "Sub": "−", "Mult": "·", "Div": ":"}[type(n.op).__name__]; v = {"+": l[2] + r[2], "−": l[2] - r[2], "·": l[2] * r[2]}[sg] if sg != ":" else l[2] / r[2]
        d = max(l[1], r[1]) + 1; x = (l[0] + r[0]) / 2; out.append((l, r, x, d, v, sg)); return x, d, v, None
    top = go(t); q = 78; X = lambda x: 40 + q * x; Y = lambda d: 26 + 66 * d; s = ""
    for l, r, x, d, v, sg in out:
        for c in (l, r): s += ln(X(c[0]), Y(c[1]) + 14, X(x), Y(d) - 14, "#8a938f", 2.4)
    for l, r, x, d, v, sg in out:
        last = d == top[1]; s += rc(X(x) - 27, Y(d) - 16, 54, 32, "#dff0e3" if last else "#e6f0fa", G if last else B, 2.2, 8) + T(X(x), Y(d) + 7, f(v), 18, INK) + "<circle cx='%g' cy='%g' r='11' fill='#fff' stroke='%s' stroke-width='1.8'/>" % (X(x), Y(d) - 28, INK) + T(X(x), Y(d) - 22, sg, 17, R)
    for i, v in enumerate(W): s += rc(X(i) - 22, Y(0) - 16, 44, 32, "#fff3d6", INK, 2, 6) + T(X(i), Y(0) + 7, f(v), 18, INK)
    return fig(s, X(len(W) - 1) + 40, Y(top[1]) + 24, cap, cap)


NOTE = {"10zł": "#cda98f", "20zł": "#e3b9c8", "50zł": "#a9c4de", "100zł": "#b9d6a8", "200zł": "#ecd589"}
COIN = {"1gr": (17, "#e2bd62"), "2gr": (18, "#e2bd62"), "5gr": (19, "#e2bd62"), "10gr": (18, "#dfe3e6"), "20gr": (19, "#dfe3e6"), "50gr": (20, "#dfe3e6"), "1zł": (22, "#dfe3e6"), "2zł": (21, "#e7cf8e"), "5zł": (24, "#dfe3e6")}
def zlote(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        v, u = re.match(r"(\d+)(zł|gr)", t).groups(); w = 96 if t in NOTE else 2 * COIN[t][0]
        if x > 8 and x + w > 460: W = max(W, x); x = 8; y += 62
        if t in NOTE: s += rc(x, y - 24, 96, 48, NOTE[t], INK, 2, 4) + rc(x + 6, y - 18, 16, 36, "#ffffff88", INK, 1, 2) + T(x + 57, y + 7, v + " zł", 19)
        else:
            r, c = COIN[t]; s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, "#dfe3e6" if t == "2zł" else "#e7cf8e" if t == "5zł" and 0 else c, INK)
            if t in ("2zł", "5zł"): s += "<circle cx='%g' cy='%g' r='%g' fill='#e7cf8e' stroke='%s' stroke-width='1'/>" % (x + r, y, r * .72, INK)
            s += T(x + r, y + 1, v, 15) + T(x + r, y + 12, u, 10)
        x += w + 9
    return fig(s, int(max(W, x)), y + 32, cap, cap)


MND = "styczeń luty marzec kwiecień maj czerwiec lipiec sierpień wrzesień październik listopad grudzień".split()
def kartka(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 46; s = rc(4, 4, 7 * w, 28, R, INK, 1.6) + T(4 + 3.5 * w, 24, "%s %d" % (MND[m - 1], y), 16, "#fff")
    s += "".join(rc(4 + i * w, 32, w, 24, "#f6e3df" if i == 6 else "#eef1ee", INK, 1.2) + T(4 + i * w + w / 2, 49, d, 13, R if i == 6 else INK) for i, d in enumerate("pn wt śr czw pt sob ndz".split())); W = calendar.Calendar(0).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk): s += rc(4 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(4 + i * w + w / 2, 76 + r * 28, str(d), 15, R if i == 6 else INK) if d else "")
    return fig(s, 8 + 7 * w, 60 + 28 * len(W), cap, cap)


def patyczki(a, cap, fig):
    n = int(a[0]); d, j = divmod(n, 10); s, x = "", 10
    for k in range(d):
        s += "".join(rc(x + 4.4 * i, 8 + (i % 2) * 3, 4, 74, "#e8c07a", "#a9772c", 1, 1) for i in range(10)) + rc(x - 3, 40, 50, 9, R, INK, 1.4, 3); x += 60
    if d and j: x += 8
    for i in range(j): s += rc(x + 13 * i, 8, 5, 76, "#e8c07a", "#a9772c", 1.2, 1)
    return fig(s, max(120, x + 13 * j + 6), 94, cap, cap)


_eu = N._eu
FIG = {"liczydlo": liczydlo, "skoki": lambda a, c, f: A.empty(a, c, f).replace(">-", ">−"), "domek": _eu("haus"), "rozbij": _eu("zerlege"), "pisemnie": pisemnie, "podziel": podziel, "graf": graf, "drzewko": drzewko, "zlote": zlote, "kartka": kartka, "patyczki": patyczki,
       "schody": lambda a, c, f: S.escalera(a, c, f).replace(">× ", ">· "), "okienka": S.tramos, "pasek": F.barres, "roznica": S.compara, "talerze": I.piatti, "zapis": _eu("strich"), "obrazki": D.gambar, "kropki": V.nokta, "szalka": D.timbang, "plan": D.peta, "stosunek": lambda a, c, f: N.vtab(a, c, f).replace(">× ", ">· ")}
WORD = {"Yes": "Tak", "No": "Nie", "hundreds": "S", "tens": "D", "ones": "J", "thousands": "T", "écart": "różnica", "¿?": "różnica", "selisih": "różnica", "diferença": "różnica", "diferencia": "różnica", "differenza": "różnica", "Differenz": "różnica", "verschil": "różnica",
        "triangular prism": "graniastosłup trójkątny", "half of the circumference": "połowa obwodu", "impossible": "niemożliwe", "unlikely": "mało prawdopodobne", "equal": "pół na pół", "even chance": "pół na pół", "likely": "bardzo prawdopodobne", "certain": "pewne",
        "cube": "sześcian", "cuboid": "prostopadłościan", "sphere": "kula", "cylinder": "walec", "cone": "stożek", "pyramid": "ostrosłup", "prism": "graniastosłup", "Key": "Legenda", "Group": "Grupa", "Tally": "Kreski", "Frequency": "Liczba", "hour": "godzina", "minute": "minuta", "AND": "I", "OR": "LUB", "NOT": "NIE"}
