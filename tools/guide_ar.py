# -*- coding: utf-8 -*-
"""
Pictures of the Argentine classroom (used by guide.py). In ar/ write 4536, 12.000, 2,5, 12 : 3, $2.500, « … », ¿ ? ¡ !  (tidy and join: guide_eu)
  !casita 785 5 100 50 7 | c      division with partial quotients: dividend | divisor, what is taken away each time, the partial quotients added
  !billetes 10000 2000 1000 200 10 | c   billetes ($100 $200 $500 $1000 $2000 $10000 $20000) and coins (1 2 5 10)
  !truco 13 8 | c                 score of truco with matches, groups of five
  !rayuela 3 5 | c                hopscotch from Tierra to Cielo, numbers marked
  !guarda Rr Bt Rr Bt ? | c       woven pattern: colour R B G O P Y W + shape r rhombus, t triangle, c square, e stepped cross; ? = missing
  !bandejas 3 4 A | c             3 trays with 4 pieces each: A alfajor, E empanada, M medialuna, B bolita, T torta frita
  !salto 38 +2 38 | c ... use !line;  !cuenta (column sums), !mes, !tira, !lugar from guide_mx, !panel !regletas !escalera from guide_es"""
import guide_fr as F, guide_es as S
from guide_ca import T
INK, R, B, G, O = F.INK, F.R, F.B, F.G, F.O
rc, ln = F.rc, F.ln
dot = lambda n: "{:,}".format(int(n)).replace(",", "\x03")


def casita(a, cap, fig):
    A, b = int(a[0]), int(a[1]); Q = [int(x) for x in a[2:]]; w = 15 * len(str(A)); x0, y, s = 44 + w, 30, ""
    def num(v, y, c=INK): return T(x0, y, str(v), 22, c, a="end")
    X = x0 + 20; s += num(A, y) + "<path d='M%g 8V40H%g' stroke='%s' stroke-width='2.6' fill='none'/>" % (X - 6, X + 74, INK) + T(X + 8, y, str(b), 22, B, a="start"); r = A
    for i, q in enumerate(Q):
        y += 28; s += T(x0 - 15 * len(str(q * b)) - 8, y, "−", 22, R) + num(q * b, y, R) + ln(x0 - w - 14, y + 7, x0 + 4, y + 7, INK, 1.8); r -= q * b; y += 26
        s += num(r, y, G if i == len(Q) - 1 else INK) + T(X + 8, 64 + i * 26, ("+ " if i else "") + str(q), 20, O, a="start")
    if len(Q) > 1: yy = 64 + len(Q) * 26; s += ln(X + 2, yy - 18, X + 74, yy - 18, INK, 1.8) + T(X + 8, yy + 4, str(sum(Q)), 22, O, a="start"); y = max(y, yy + 4)
    return fig(s, X + 80, y + 14, cap, cap)


BILL = {"100": "#cdb9de", "200": "#eeb3b3", "500": "#bfdcae", "1000": "#f4c398", "2000": "#e9bdd6", "10000": "#b7c9e8", "20000": "#a9d5d9"}
COIN = {"1": 18, "2": 20, "5": 22, "10": 25}
def billetes(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t in BILL; w = 106 if n else 2 * COIN[t]
        if x > 6 and x + w > 470: W = max(W, x); x = 6; y += 64
        if n: s += rc(x, y - 24, 106, 48, BILL[t], INK, 2, 5) + "<circle cx='%g' cy='%g' r='15' fill='#fff' fill-opacity='.65'/>" % (x + 20, y) + "<path d='M%g %gv-13m-6 13q0-9 6-9t6 9' stroke='%s' stroke-width='1.6' fill='none'/>" % (x + 20, y + 8, INK) + T(x + 68, y + 7, "$" + dot(t), 19 if len(t) < 5 else 17)
        else: r = COIN[t]; s += "<circle cx='%g' cy='%g' r='%g' fill='#e3c77a' stroke='%s' stroke-width='2'/><circle cx='%g' cy='%g' r='%g' fill='#f0dca0'/>" % (x + r, y, r, INK, x + r, y, r - 5) + T(x + r, y + 6, "$" + t, 14)
        x += w + 9
    return fig(s, int(max(W, x)), y + 32, cap, cap)


def truco(a, cap, fig):
    N = [int(v) for v in a[:2]]; col = 3; H = 34 + max((n + 4) // 5 for n in N + [1]); rows = max(((n + 4) // 5 + col - 1) // col for n in N) or 1; W = 172; h = 40 + rows * 66; s = rc(2, 2, 2 * W + 6, h, "#2f7d57", INK, 2, 8) + ln(W + 5, 12, W + 5, h - 8, "#fff", 2.5)
    for k, n in enumerate(N):
        X0 = 12 + k * (W + 4); s += T(X0 + 76, 24, ("Nosotros", "Ellos")[k], 15, "#fff")
        for g in range((n + 4) // 5):
            x, y, m = X0 + g % col * 54, 42 + g // col * 66, min(5, n - g * 5)
            for i, (p, q, u, v) in enumerate(((0, 2, 0, 38), (3, -2, 37, -2), (40, 2, 40, 38), (3, 42, 37, 42), (4, 38, 36, 3))[:m]):
                s += "<path d='M%g %gL%g %g' stroke='%s' stroke-width='4.4' stroke-linecap='round'/><circle cx='%g' cy='%g' r='3.4' fill='#d8432f'/>" % (x + p, y + q, x + u, y + v, "#f0c46a" if i < 4 else "#f7e3ae", x + p, y + q)
    return fig(s, 2 * W + 10, h + 4, cap, cap)


def rayuela(a, cap, fig):
    M = {int(v) for v in a}; L = [[1], [2], [3], [4, 5], [6], [7, 8], [9]]; w = 40; x = 78; s = rc(4, 26, 70, 48, "#d9b98c", INK, 2, 8) + T(39, 56, "Tierra", 15)
    for g in L:
        for i, v in enumerate(g): y = 30 + (i * 42 - 21 if len(g) == 2 else 0); s += rc(x, y, w, 40, "#ffd98a" if v in M else "#fff", INK, 2, 3) + T(x + 20, y + 27, str(v), 19, R if v in M else INK)
        x += w + 2
    s += "<path d='M%g 24h28a27 27 0 0 1 0 54h-28Z' fill='%s' stroke='%s' stroke-width='2'/>" % (x, "#ffd98a" if 10 in M else "#bfe3f7", INK) + T(x + 27, 56, "Cielo", 15)
    return fig(s, x + 60, 102, cap, cap)


C = {"R": "#c8452f", "B": "#2f6fb4", "G": "#3f8f5a", "O": "#e08a2c", "P": "#7c5cc4", "Y": "#f2c230", "W": "#fff", "K": "#2b2b2b"}
def guarda(a, cap, fig):
    w = 44; p = min(len(a), 9); s = ""
    for i, t in enumerate(a):
        x, y = 6 + i % p * w, 6 + i // p * 66
        s += rc(x, y, w, 54, "#f6ead2", "#5b2f2a", 1.6) + rc(x, y, w, 6, "#5b2f2a", "none", 0) + rc(x, y + 48, w, 6, "#5b2f2a", "none", 0); cx, cy = x + w / 2, y + 27
        if t[0] == "?": s += T(cx, cy + 9, "?", 24); continue
        k = t[1:] or "r"; d = {"r": "M%g %gl13 18-13 18-13-18Z" % (cx, cy - 18), "t": "M%g %gl15 28h-30Z" % (cx, cy - 14), "c": "M%g %gh26v26h-26Z" % (cx - 13, cy - 13), "e": "M%g %gh10v10h10v10h-10v10h-10v-10h-10v-10h10Z" % (cx - 5, cy - 15)}[k]
        s += "<path d='%s' fill='%s' stroke='%s' stroke-width='1.8'/>" % (d, C[t[0]], INK)
    return fig(s, 12 + p * w, 8 + ((len(a) - 1) // p + 1) * 66, cap, cap)


def cosa(k, x, y):
    st = "stroke='%s' stroke-width='1.5'" % INK
    if k == "A": return "<rect x='%g' y='%g' width='20' height='6' rx='3' fill='#7a4a2a' %s/><rect x='%g' y='%g' width='18' height='4' fill='#d9a05a'/><rect x='%g' y='%g' width='20' height='6' rx='3' fill='#7a4a2a' %s/>" % (x - 10, y - 8, st, x - 9, y - 2, x - 10, y + 2, st)
    if k == "E": return "<path d='M%g %ga11 11 0 0 1 22 0q-11 5-22 0Z' fill='#e9b86a' %s/><path d='M%g %gl2-3 2 3 2-3 2 3 2-3 2 3' fill='none' stroke='#a56a24' stroke-width='1.3'/>" % (x - 11, y + 4, st, x - 6, y - 3)
    if k == "M": return "<path d='M%g %gq2-14 11-14t11 14q-5 1-6-4-5-4-10 0-1 5-6 4Z' fill='#e0a04a' %s/>" % (x - 11, y + 6, st)
    if k == "T": return "<circle cx='%g' cy='%g' r='10' fill='#e9b86a' %s/><circle cx='%g' cy='%g' r='2.6' fill='#fff' stroke='%s' stroke-width='1.2'/>" % (x, y, st, x, y, INK)
    return "<circle cx='%g' cy='%g' r='9' fill='#5fa8dc' %s/><path d='M%g %gq5-5 9 0' stroke='#fff' stroke-width='2' fill='none'/>" % (x, y, st, x - 5, y - 1)
def bandejas(a, cap, fig):
    n, k = int(a[0]), int(a[1]); c = a[2] if len(a) > 2 else "A"; per = k if k <= 3 else 2 if k == 4 else 3 if k <= 9 else 4; rows = (k + per - 1) // per; w, h = per * 27 + 14, rows * 25 + 14; p = max(1, min(n, 440 // (w + 8))); s = ""
    for i in range(n):
        x, y = 6 + i % p * (w + 8), 6 + i // p * (h + 8); s += rc(x, y, w, h, "#eef3f6", INK, 1.8, 10)
        for j in range(k): r = j // per; m = min(per, k - r * per); s += cosa(c, x + w / 2 + (j % per - (m - 1) / 2) * 27, y + 20 + r * 25)
    return fig(s, 4 + p * (w + 8), 4 + ((n - 1) // p + 1) * (h + 8), cap, cap)


FIG = {"casita": casita, "billetes": billetes, "truco": truco, "rayuela": rayuela, "guarda": guarda, "bandejas": bandejas}
WORD = dict(S.WORD); WORD.update({"thousands": "UM", "cuboid": "prisma"})
