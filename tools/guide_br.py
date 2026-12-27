# -*- coding: utf-8 -*-
"""
Pictures of the Brazilian classroom (used by guide.py). In br/ write 4.536, 12.345, 2,5, 12 ÷ 3, R$ 3,50, 25%, « … », 7h30 (thousands with a point from four digits on)
  !armada 367 + 258 / 52 - 18 / 34 x 26 / 3,5 + 1,25 | c     conta armada: vai um in circles, trocas crossed out, the partial products
  !chave 785 6 | c              division with the key, every product written (processo longo);   !chave 87 5 2 = two decimals
  !dourado 234 / 1052 | c       material dourado: cubão 1000, placa 100, barra 10, cubinho 1
  !qvl CDU / 345 / 72 | c       quadro valor de lugar: letters of the orders (M = unidade de milhar, a blank class line for  DM UM | C D U: write "DM UM C D U")
  !reais 20 5 1 0,50 | c        cédulas and moedas (first row notes, then coins)
  !folhinha 10/2027 12 15 | c   one month, Sunday first, days marked
  !malha 6 5 A1 D1 D4 bola=B3 | c    malha quadriculada: columns A B C, rows 1 2 3 from the bottom, a path through the cells, things in cells
  !linha 0 10 3 | c             number track of boxes;   !barrinhas 45 / 20 ? | c    whole and parts;   !lado Ana:12 Bia:30 | c   two bars to compare"""
import calendar, datetime, re
import guide_fr as F, guide_es as S, guide_au as A
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln
K = lambda v: "{:,}".format(v)


def armada(a, cap, fig): return S.UP(F.posee(a + (["cassage"] if "-" in a else []), cap, fig))


def chave(a, cap, fig):
    A0, b, d = a[0], int(a[1]), int(a[2]) if len(a) > 2 else 0; q, s = 26, ""; dig = A0 + "0" * d; n = len(A0)
    X = lambda i: 34 + q * i + (12 if d and i >= n else 0)
    s = "".join(T(X(i), 34, z, 25) for i, z in enumerate(A0)); cur, Q, y, st = 0, "", 34, 0
    if d: s += T(X(n) - 18, 36, ",", 25, O)
    for i, z in enumerate(dig):
        cur = cur * 10 + int(z)
        if not st and cur < b and i < n - 1: continue
        k = cur // b; Q += str(k); p = str(k * b); c0 = str(cur)
        if st and k:
            y += 31; s += "".join(T(X(i - len(c0) + 1 + j), y, u, 24, B if j == len(c0) - 1 else INK) for j, u in enumerate(c0))
        elif i and not st: s += "<path d='M%g 11q%g -9 %g 0' stroke='%s' stroke-width='2.4' fill='none'/>" % (X(0) - 9, (X(i) - X(0)) / 2 + 9, X(i) - X(0) + 18, R)
        if k:
            y += 29; s += "".join(T(X(i - len(p) + 1 + j), y, u, 23, "#8a6d3b") for j, u in enumerate(p)) + T(X(i - len(p) + 1) - 20, y - 1, "−", 20, "#8a6d3b") + ln(X(i - len(c0) + 1) - 12, y + 9, X(i) + 12, y + 9)
            y += 4
        cur -= k * b; st = 1
        if i == n - 1 and d: Q += ","
    y += 31; s += T(X(len(dig) - 1), y, str(cur), 24, G) if cur < 10 else "".join(T(X(len(dig) - len(str(cur)) + j), y, u, 24, G) for j, u in enumerate(str(cur)))
    x0 = X(len(dig) - 1) + 26; w = max(len(Q), len(str(b))) * 16 + 26
    s += ln(x0, 10, x0, 46) + ln(x0, 46, x0 + w, 46) + T(x0 + w / 2, 36, str(b), 25) + T(x0 + w / 2, 76, Q, 25, O)
    return fig(s, x0 + w + 8, max(y, 78) + 12, cap, cap)


def dourado(a, cap, fig):
    h = A.mab(a, cap, fig)
    for x, y in (("#cfe8d8", "#eec071"), ("#e6f4ec", "#f8dba4"), ("#9fd0b4", "#d99f45"), ("#dcefe3", "#f3cd85"), ("#f3cf97", "#f3cd85"), ("fill='#fff'", "fill='#f8dba4'")): h = h.replace(x, y)
    return h.replace("stroke='%s'" % A.G, "stroke='#8a5a1f'").replace("stroke='%s'" % A.O, "stroke='#8a5a1f'")


HEAD = {"C": "#cfe9d6", "D": "#fbe3b8", "U": "#cfe0f4", "M": "#cfe0f4", "UM": "#cfe0f4", "DM": "#fbe3b8", "CM": "#cfe9d6", "UMi": "#cfe0f4", "d": "#f8d8d0", "c": "#e6d6f2", "m": "#d9e2e6"}
def qvl(a, cap, fig):
    L = [r.split() for r in " ".join(a).split(" / ")]; H = L[0] if len(L[0]) > 1 else list(L[0][0]); n = len(H); dec = next((i for i, h in enumerate(H) if h in "dcm" and i), 0); w = 46; s = ""
    X = lambda i: 4 + i * w + (12 if dec and i >= dec else 0); W = X(n - 1) + w + 4
    for i, h in enumerate(H): s += rc(X(i), 4, w, 32, HEAD.get(h, "#eee"), INK, 1.8) + T(X(i) + w / 2, 26, h, 16)
    for r, row in enumerate(L[1:]):
        y = 36 + r * 36; t = row[0] if len(row) == 1 else "".join(row); z, _, f = t.partition(","); u = dec or n
        for i in range(n):
            c = (z.rjust(u)[i] if i < u else (f[i - u] if i - u < len(f) else " ")); s += rc(X(i), y, w, 36, "#fff", INK, 1.8) + T(X(i) + w / 2, y + 26, "" if c in " _" else c, 21)
        if dec and f: s += T(X(dec) - 6, y + 28, ",", 24, O)
    return fig(s, W, 40 + 36 * (len(L) - 1), cap, cap)


NOTE = {2: "#a9c6e6", 5: "#d3bfe4", 10: "#efb3ae", 20: "#f3d27a", 50: "#eec092", 100: "#a5d5de", 200: "#cfcfc7"}
COIN = {"1": ("#e6cf8a", 21), "0,50": ("#dfe3e6", 18), "0,25": ("#e8c766", 19), "0,10": ("#e8c766", 15.5), "0,05": ("#d39a6e", 17)}
def reais(a, cap, fig):
    s, x, y, W = "", 6, 6, 0; N = [t for t in a if t not in COIN]; C = [t for t in a if t in COIN]
    for t in N:
        if x > 270: x = 6; y += 50
        s += rc(x, y, 80, 42, NOTE[int(t)], "#5b6b62", 2, 4) + "<circle cx='%g' cy='%g' r='11' fill='#fff' opacity='.55'/>" % (x + 18, y + 21) + T(x + 50, y + 27, "R$ " + t, 15); x += 86; W = max(W, x)
    if N and C: x = 6; y += 52
    for t in C:
        f, r = COIN[t]
        if x > 310: x = 6; y += 50
        s += "<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='#6b5a45' stroke-width='2'/>" % (x + 21, y + 21, r, "#dfe3e6" if t == "1" else f) + ("<circle cx='%g' cy='%g' r='13.5' fill='#e6cf8a' stroke='#6b5a45' stroke-width='1'/>" % (x + 21, y + 21) if 0 else "") + T(x + 21, y + 26, "1 real" if t == "1" else t[2:], 11 if t == "1" else 15); x += 46; W = max(W, x)
    return fig(s, W + 2, y + 48, cap, cap)


MES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
def folhinha(a, cap, fig):
    m, y = map(int, a[0].split("/")); M = {int(t) for t in a[1:]}; w = 46; s = rc(4, 4, 7 * w, 28, "#2f8f57", INK, 1.6) + T(4 + 3.5 * w, 24, "%s de %d" % (MES[m - 1], y), 16, "#fff")
    s += "".join(rc(4 + i * w, 32, w, 24, "#e3f0e6", INK, 1.2) + T(4 + i * w + w / 2, 49, d, 12.5, R if i == 0 else INK) for i, d in enumerate("dom. seg. ter. qua. qui. sex. sáb.".split()))
    W = calendar.Calendar(6).monthdayscalendar(y, m)
    for r, wk in enumerate(W):
        for i, d in enumerate(wk): s += rc(4 + i * w, 56 + r * 28, w, 28, "#ffd98a" if d in M else "#fff" if d else "#f1efe9", INK, 1.2) + (T(4 + i * w + w / 2, 76 + r * 28, str(d), 15, R if i == 0 and d not in M else INK) if d else "")
    return fig(s, 8 + 7 * w, 60 + 28 * len(W), cap, cap)


def malha(a, cap, fig):
    w, h = int(a[0]), int(a[1]); q = min(44, 320 // w); s = ""; C = lambda t: (26 + (ord(t[0]) - 65 + .5) * q, 6 + (h - int(t[1:]) + .5) * q)
    s += "".join(rc(26 + i * q, 6 + j * q, q, q, "#fffdf6" if (i + j) % 2 else "#f1f6ea", "#8d97a1", 1.2) for i in range(w) for j in range(h))
    s += "".join(T(26 + (i + .5) * q, 24 + h * q, chr(65 + i), 14) for i in range(w)) + "".join(T(13, 11 + (h - j - .5) * q, str(j + 1), 14) for j in range(h))
    P = [C(t) for t in a[2:] if "=" not in t]
    if P:
        s += "<path d='M%s' stroke='%s' stroke-width='4' fill='none' stroke-linejoin='round'/>" % ("L".join("%g %g" % p for p in P), R) + "<circle cx='%g' cy='%g' r='8' fill='%s'/>" % (P[0] + (G,))
        if len(P) > 1:
            (x0, y0), (x, y) = P[-2:]; dx, dy = (x > x0) - (x < x0), (y > y0) - (y < y0)
            s += "<path d='M%g %gL%g %gL%g %gZ' fill='%s'/>" % (x + dx * 11, y + dy * 11, x - dx * 4 - dy * 8, y - dy * 4 - dx * 8, x - dx * 4 + dy * 8, y - dy * 4 + dx * 8, R)
    for t in a[2:]:
        if "=" in t: n, c = t.split("="); x, y = C(c); s += T(x, y + 5, n.replace("_", " "), min(14, q * 1.7 / max(3, len(n))), B)
    return fig(s, 32 + w * q, 32 + h * q, cap, cap)


def lado(a, cap, fig): return S.compara(a, cap, fig).replace(">¿?<", ">?<")
def linha(a, cap, fig): return re.sub(r">(\d)(\d{3})</text>", ">\\1.\u2060\\2</text>", S.tramos(a, cap, fig))      # places on the line are numbers, not years
FIG = {"armada": armada, "chave": chave, "dourado": dourado, "qvl": qvl, "reais": reais, "folhinha": folhinha, "malha": malha, "linha": linha, "barrinhas": F.barres, "lado": lado}
WORD = {"Yes": "Sim", "No": "Não", "AND": "E", "OR": "OU", "NOT": "NÃO", "hundreds": "C", "tens": "D", "ones": "U", "thousands": "UM", "écart": "diferença", "triangular prism": "prisma", "half of the circumference": "metade da circunferência", "impossible": "impossível", "unlikely": "pouco provável", "equal": "igual", "likely": "provável", "certain": "certo",
        "cube": "cubo", "cuboid": "bloco", "sphere": "esfera", "cylinder": "cilindro", "cone": "cone", "pyramid": "pirâmide", "prism": "prisma", "Key": "Legenda", "Group": "Grupo", "Tally": "Marcas", "Frequency": "Total", "hour": "horas", "minute": "minutos"}
def join(s): return re.sub(r"(?<![\d.,])\d{1,3}(?:\.\d{3})+(?![\d.]*\d)", lambda m: m.group(0).replace(".", ""), s)
