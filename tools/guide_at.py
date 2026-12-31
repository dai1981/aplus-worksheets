# -*- coding: utf-8 -*-
"""
Pictures of the Austrian classroom (used by guide.py). In at/ write 2,5, 4500, 12 500, 3 · 4, 12 : 3, 17 : 5 = 3 Rest 2, 3,50 €, 45 c, 8:15 Uhr, „…“, ß
  !riesenrad 12 5 | c = a wheel with 12 cabins, 5 of them coloured;   !riesenrad 12 1 2 3 4 | c = cabins with numbers (as many as you write)
  !ergaenze 523 268 | c = written subtraction by adding on (the small 1 goes to the lower number, as in most Austrian schools)
  !hoehen Tal,560 Hütte,1420 Gipfel,2210 | c = height profile;   !monatsblatt 5/2027 17 | c = a month (Jänner …)
  !fluss Passau,0 Linz,90 Krems,220 Wien,290 | c = places along a river with their kilometres
also in at/: !euro !rechenstrich !ihaus !teile !schriftlich !buendel !zehnersystem !einheiten !balken !vergleich !gruppen !bildzeichen !dreisatz !grad !wegweiser !fahrplan (guide_ch.py), !zwanzig !tafel !mauer !haus !karo !zerlege !stellen !feld !reihe !strich !rects (guide_eu.py)"""
import math, re
import guide_ch as H
from guide_ch import T, INK, R, B, G, O, rc, ln


def riesenrad(a, cap, fig):
    n = int(a[0]); L = a[1:] if len(a) > 2 else []; k = int(a[1]) if len(a) == 2 else len(L); C, r = 128, 92; s = ln(C, C, C - 58, 244, INK, 5) + ln(C, C, C + 58, 244, INK, 5)
    s += "<circle cx='128' cy='128' r='%d' fill='none' stroke='%s' stroke-width='3'/>" % (r, INK)
    P = [(C + r * math.sin(2 * math.pi * i / n), C - r * math.cos(2 * math.pi * i / n)) for i in range(n)]
    s += "".join(ln(C, C, x, y, "#b9c3cb", 1.6) for x, y in P) + "<circle cx='128' cy='128' r='8' fill='%s'/>" % INK; w = min(36, 480 / n)
    for i, (x, y) in enumerate(P): s += rc(round(x - w / 2, 1), round(y - 11, 1), round(w, 1), 23, "#d9534a" if i < k and not L else "#f7c9c4" if i < k else "#fff", INK, 2, 4) + (T(x, y + 6, L[i], 14) if i < len(L) else "")
    return fig(s + ln(40, 244, 216, 244, INK, 4), 256, 252, cap, cap)


def ergaenze(a, cap, fig):
    x, y = int(a[0]), int(a[1]); n = len(str(x)); p, q, d = str(x), str(y).rjust(n), str(x - y).rjust(n); c = 34; s = ""; u = 0; m = [0] * (n + 1)
    for i in range(n - 1, -1, -1): u = 1 if int(p[i]) < int(q[i].strip() or 0) + u else 0; m[i] = u      # m[i]: the column to the left of i gets a small 1
    X = lambda i: 44 + c * i + c / 2
    s += "".join("<path d='M%d 6V150' stroke='#d5e4f2' stroke-width='1'/>" % (44 + c * i) for i in range(n + 1))
    for i in range(n): s += T(X(i), 34, p[i], 25) + T(X(i), 76, q[i], 25) + (T(X(i) + 12, 90, "1", 13, R) if i + 1 < n and m[i + 1] else "") + T(X(i), 134, d[i], 25, G)
    return fig(s + T(24, 76, "−", 25) + ln(12, 100, 48 + c * n, 100, INK, 2.6), 58 + c * n, 150, cap, cap)


def hoehen(a, cap, fig): return re.sub(r">(\d{1,3})’(\d{3})<", lambda m: ">" + m[1] + ("\u00a0" if len(m[1]) > 1 else "") + m[2] + "<", H.profil(a, cap, fig))
def monatsblatt(a, cap, fig): return H.monat(a, cap, fig).replace("Januar", "Jänner")


def fluss(a, cap, fig):
    P = [(p.replace("_", " "), float(k)) for p, k in (t.split(",") for t in a)]; hi = P[-1][1]; W = 440; X = lambda k: 46 + k / hi * W
    s = "<path d='M20 62Q%d 40 %d 62T%d 62' fill='none' stroke='#7fb8de' stroke-width='13' stroke-linecap='round'/>" % (133, 266, 512)
    for i, (p, k) in enumerate(P): s += "<circle cx='%.1f' cy='62' r='7' fill='#fff' stroke='%s' stroke-width='3'/>" % (X(k), INK) + T(X(k), 34 if i % 2 == 0 else 98, p, 15, B) + T(X(k), 18 if i % 2 == 0 else 116, "%g km" % k, 14)
    return fig(s, 532, 124, cap, cap)


FIG = {"riesenrad": riesenrad, "ergaenze": ergaenze, "hoehen": hoehen, "monatsblatt": monatsblatt, "fluss": fluss}
WORD = dict(H.WORD)
