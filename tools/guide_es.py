# -*- coding: utf-8 -*-
"""
Pictures of the Spanish classroom (used by guide.py). In es/ write 4536, 12 345, 2,5, 12 : 3, 3,50 €, « … », ¿ ? ¡ !
  !suma 367 + 258 | c               column addition, C D U on top, the llevadas in red circles; also 12,5 + 3,75
  !resta 503 - 178 | c              «me llevo una»: small 1 above, +1 below;   !resta 503 - 178 cambio = one ten is changed for ten ones
  !por 34 x 6 / 34 x 26 | c         multiplication with the partial products
  !caja 7845 6 | c                  Spanish division: divisor in the box, only the remainders are written;  !caja 87 5 2 = two decimals
  !panel 34 24 44 33 35 | c         panel numérico 0–99 (0 1 2 … 9 in the first row): marked numbers;  a-b = a run;  !panel 4 …  first number <= 9 = rows shown
  !regletas 10 / 7 3 / 6 4 | c      Cuisenaire rods, one train in each row (colours of the Spanish box)
  !escalera km hm dam m dm cm mm km>m | c    staircase of units, the walk from>to with × or : ;  squares: km² … (100 at each step)
  !tramos 0 10 3 | c                number track of boxes from 0 to 10; more numbers = coloured
  !valor UM C D U / 4 5 3 6 | c     place-value table, coloured heads
  also !barras !compara (= !barres !compar of guide_fr), !cent !cases !doseur from guide_fr"""
import re
import guide_fr as F
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln
UP = lambda s: re.sub(r">([udc])</text>", lambda m: ">%s</text>" % m[1].upper(), s)


def suma(a, cap, fig): return UP(F.posee(a, cap, fig))
def resta(a, cap, fig):
    b = [x for x in a if x != "cambio"]
    return UP(F.posee(b + ["cassage" if len(b) < len(a) else "compensation"], cap, fig))
def por(a, cap, fig): return F.posee(a, cap, fig)


def caja(a, cap, fig):
    A, b, d = a[0], int(a[1]), int(a[2]) if len(a) > 2 else 0; q, s = 26, ""; dig = A + "0" * d; n = len(A)
    X = lambda i: 20 + q * i + (12 if d and i >= n else 0)
    s = "".join(T(X(i), 34, z, 25) for i, z in enumerate(A)); cur, Q, y, st = 0, "", 34, 0
    if d: s += T(X(n) - 18, 36, ",", 25, O) + "".join(T(X(n + i), 34, "0", 25, "#a9a197") for i in range(d))
    for i, z in enumerate(dig):
        cur = cur * 10 + int(z)
        if not st and cur < b and i < n - 1: continue
        if not st: s += "<path d='M%g 12q%g -9 %g 0' stroke='%s' stroke-width='2.4' fill='none'/>" % (X(0) - 9, (X(i) - X(0)) / 2 + 9, X(i) - X(0) + 18, R)
        k = cur // b; Q += str(k); cur -= k * b; y += 31; t = str(cur) if cur or i == len(dig) - 1 or 1 else "0"
        s += "".join(T(X(i - len(t) + 1 + j), y, u, 24, G if i == len(dig) - 1 else INK) for j, u in enumerate(t))
        if i < len(dig) - 1: s += T(X(i + 1), y, dig[i + 1], 24, B)
        if i == n - 1 and d: Q += ","
        st = 1
    x0 = X(len(dig) - 1) + 26; w = max(len(Q), len(str(b))) * 16 + 26
    s += ln(x0, 10, x0, 46) + ln(x0, 46, x0 + w, 46) + T(x0 + w / 2, 36, str(b), 25) + T(x0 + w / 2, 76, Q, 25, O)
    return fig(s, x0 + w + 8, max(y, 78) + 12, cap, cap)


def panel(a, cap, fig):
    rows, K = 10, set()
    if "-" not in a[0] and int(a[0]) <= 9 and len(a) > 1: rows = int(a[0]); a = a[1:]
    for t in a:
        p = [int(x) for x in t.split("-")]; K |= set(range(p[0], p[-1] + 1))
    s = ""
    for v in range(rows * 10):
        x, y = 4 + v % 10 * 34, 4 + v // 10 * 28
        s += rc(x, y, 34, 28, "#ffd98a" if v in K else "#fbf7ec" if v % 10 else "#e3eef8", "#8d97a1", 1.2) + T(x + 17, y + 20, str(v), 14, R if v in K else INK)
    return fig(s, 348, 8 + rows * 28, cap, cap)


ROD = {1: "#ffffff", 2: "#d9483b", 3: "#a9d66a", 4: "#f3a3c0", 5: "#f4d03f", 6: "#2f8f57", 7: "#33363b", 8: "#8a5a32", 9: "#2f6fb4", 10: "#e8892b"}
def regletas(a, cap, fig):
    s, y, m = "", 6, 1
    for tr in " ".join(a).split(" / "):
        x = 6; V = [int(v) for v in tr.split()]; m = max(m, sum(V))
        for v in V:
            s += rc(x, y, v * 24, 26, ROD[v], INK, 1.8, 3) + T(x + v * 12, y + 19, str(v), 15, "#fff" if v in (2, 6, 7, 8, 9) else INK); x += v * 24
        y += 32
    return fig(s, 12 + m * 24, y, cap, cap)


def stp(u, v, f):      # the factor of one step (km to m is 1000, m to cm is 100)
    E = {"km": 3, "m": 0, "dm": -1, "cm": -2, "mm": -3, "l": 0, "dl": -1, "cl": -2, "ml": -3, "kg": 3, "hg": 2, "dag": 1, "g": 0, "dg": -1, "cg": -2, "mg": -3, "hm": 2, "dam": 1}
    k = 2 if u[-1] == "²" else 3 if u[-1] == "³" else 1; u, v = u.rstrip("²³"), v.rstrip("²³")
    return 10 ** (k * (E[u] - E[v])) if u in E and v in E and E[u] > E[v] else f


def escalera(a, cap, fig):
    U = [u for u in a if ">" not in u]; W = [u.split(">") for u in a if ">" in u]; n = len(U); w, h = 48, 21; f = 100 if U[0][-1] == "²" else 1000 if U[0][-1] == "³" else 10; top = 40; s = ""
    for i, u in enumerate(U):
        x, y = 6 + i * w, top + i * h
        s += rc(x, y, w, (n - i) * h + 12, "#e3eef8" if i % 2 else "#f7e8cf", INK, 1.8) + T(x + w / 2, y + 22, u, 16)
    for p, q in W:
        i, j = U.index(p), U.index(q); d = 1 if j > i else -1
        for k in range(i, j, d):
            l = min(k, k + d); x1, x2 = 6 + l * w + w * .62, 6 + l * w + w * 1.42; yy = top + l * h - 5; c = G if d > 0 else R
            s += "<path d='M%g %gQ%g %g %g %g' stroke='%s' stroke-width='2.4' fill='none'/>" % (x1, yy, (x1 + x2) / 2 + 8, yy - 20, x2, yy + h, c)
            ex, ey, sg = (x2, yy + h, 1) if d > 0 else (x1, yy, -1)
            s += "<path d='M%g %gl-7 -6l9 -3Z' fill='%s'/>" % (ex, ey + 2, c) if d > 0 else "<path d='M%g %gl4 -10l5 8Z' fill='%s'/>" % (ex - 2, ey + 1, c)
            s += T((x1 + x2) / 2 + 20, yy - 6, "%s %d" % ("×" if d > 0 else ":", stp(U[l], U[l + 1], f)), 13, c)
    return fig(s, 12 + n * w + (24 if W else 0), top + n * h + 16, cap, cap)


def tramos(a, cap, fig):
    lo, hi = int(a[0]), int(a[1]); C = {int(x) for x in a[2:]}; s = ""; w, p = (31, 11) if hi < 1000 else (43, 8)
    for i, v in enumerate(range(lo, hi + 1)):
        x, y = 4 + i % p * w, 4 + i // p * 40; s += rc(x, y, w, 32, "#ffd98a" if v in C else "#eef4ea", INK, 1.6, 4) + T(x + w / 2, y + 22, str(v), 15, R if v in C else INK)
    n = hi - lo; return fig(s, 8 + min(n + 1, p) * w, 4 + (n // p + 1) * 40, cap, cap)


HEAD = {"UMM": "#d9c9ee", "CM": "#cfe9d6", "DM": "#fbd9d1", "UM": "#cfe0f4", "C": "#cfe9d6", "D": "#fbd9d1", "U": "#cfe0f4", "d": "#fbe6b0", "c": "#efd3ea", "m": "#d9e2e6"}
def valor(a, cap, fig):
    L = [r.split() for r in " ".join(a).split(" / ")]; n = max(map(len, L)); w = 46; s = ""
    for r, row in enumerate(L):
        for i, t in enumerate(row):
            s += rc(4 + i * w, 4 + r * 34, w, 34, HEAD.get(t, "#eee") if r == 0 else "#fff", INK, 1.8) + T(4 + i * w + w / 2, 28 + r * 34, "" if t == "_" else t.replace("_", " "), 18 if r else 16, INK)
    return fig(s, 8 + n * w, 8 + len(L) * 34, cap, cap)


def compara(a, cap, fig):
    h = F.compar(a, cap, fig); m = re.search(r"<text x='([\d.]+)'[^>]*>écart<", h)
    return h.replace(">écart<", ">¿?<") if m and 338 - float(m[1]) < 40 else h


FIG = {"suma": suma, "resta": resta, "por": por, "caja": caja, "panel": panel, "regletas": regletas, "escalera": escalera, "tramos": tramos, "valor": valor, "barras": F.barres, "compara": compara}
WORD = {"Yes": "Sí", "No": "No", "AND": "Y", "OR": "O", "NOT": "NO", "hundreds": "C", "tens": "D", "ones": "U", "thousands": "UM", "écart": "diferencia", "triangular prism": "prisma", "half of the circumference": "media circunferencia", "impossible": "imposible", "unlikely": "poco probable", "equal": "igual", "likely": "probable", "certain": "seguro",
        "cube": "cubo", "cuboid": "ortoedro", "sphere": "esfera", "cylinder": "cilindro", "cone": "cono", "pyramid": "pirámide", "prism": "prisma", "Key": "Clave", "Group": "Grupo", "Tally": "Marcas", "Frequency": "Total", "hour": "horas", "minute": "minutos"}
