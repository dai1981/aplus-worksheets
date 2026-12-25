# -*- coding: utf-8 -*-
"""
Pictures from New Zealand classrooms for the guides (used by guide.py):
  !nzcoins 10c 20c 50c $1 $2 $5 $20 | c   coins with their real relative sizes; $5 $10 $20 $50 $100 are notes (there is no 1c, 2c or 5c)
  !sticks 34 / 7 | c                      ice-block sticks: bundles of ten with a rubber band, and single sticks; / = next pile
  !slav 37 | !slav 37+5 | c               Slavonic abacus: ten rows of ten, two colours that change after 5; +5 = the beads that come next (orange)
  !houses 3 4 6 / 4 0 5 | c               place value table with the Māori names rau, tekau, tahi (4 numbers: thousands first)
  !tuku b.b/.r./b.b | c                   tukutuku panel, one cross for each letter (b k r y g, . = empty); rows from the top
Numbers are written 4536 and 45 307 (guide_au.tidy)."""
import math
from guide_ca import T
INK, G, O = "#2b2b2b", "#006633", "#d98a1f"
COIN = {"10c": (20.5, "#d79a6c"), "20c": (21.75, "#dfe3e6"), "50c": (24.75, "#dfe3e6"), "$1": (23, "#f0d58a"), "$2": (26.5, "#f0d58a")}
NOTE = {"$5": "#f4c79a", "$10": "#b9d3ee", "$20": "#bfe0b8", "$50": "#d6c3ea", "$100": "#f1b7ae"}


def nzcoins(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        r = 0 if t in NOTE else COIN[t][0] * 1.1
        w = 96 if t in NOTE else 2 * r
        if x > 8 and x + w > 520: W = max(W, x); x = 8; y += 66
        if t in NOTE: s += "<rect x='%.1f' y='%d' width='96' height='46' rx='4' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y - 23, NOTE[t], INK) + T(x + 48, y + 7, t, 20)
        else:
            s += "<circle cx='%.1f' cy='%d' r='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, COIN[t][1], INK)
            if t == "20c":      # seven small notches ("Spanish flower")
                s += "".join("<circle cx='%.1f' cy='%.1f' r='2.6' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (x + r + r * math.sin(2 * math.pi * i / 7), y - r * math.cos(2 * math.pi * i / 7), INK) for i in range(7))
            s += T(x + r, y + 5, t, 15)
        x += w + 10
    return fig(s, int(max(W, x)), y + 34, "New Zealand money: " + ", ".join(a), cap)


def sticks(a, cap, fig):
    s, y, W = "", 6, 0; piles = " ".join(a).split(" / ")
    for p in piles:
        n = int(p); x = 8
        for t in range(n // 10):
            for i in range(10): s += "<rect x='%.1f' y='%d' width='5' height='84' rx='2.5' fill='#f0d3a2' stroke='#8a6233' stroke-width='1'/>" % (x + i * 4.4, y + (i * 7) % 5)
            s += "<rect x='%.1f' y='%d' width='49' height='9' rx='4' fill='#c93c37' stroke='%s' stroke-width='1.2'/>" % (x - 2, y + 40, INK); x += 62
        x += 10
        for i in range(n % 10): s += "<rect x='%.1f' y='%d' width='6.5' height='84' rx='3' fill='#f0d3a2' stroke='#8a6233' stroke-width='1.2'/>" % (x + i * 15, y + (i * 3) % 5)
        W = max(W, x + (n % 10) * 15 + 6); y += 104
    return fig(s, int(W), y - 6, "Ice-block sticks: " + ", ".join(piles), cap)


def slav(a, cap, fig):
    p = [int(z) for z in a[0].split("+")]; n, m = p[0], p[1] if len(p) > 1 else 0; s = ""; rows = max(1, min(10, max(3, -(-(n + m) // 10))))
    for r in range(rows):
        y = 18 + r * 25; k = max(0, min(10, n - r * 10)); j = max(0, min(10, n + m - r * 10))
        s += "<path d='M4 %d H436' stroke='#8a6233' stroke-width='4'/>" % y
        for i in range(10):
            on, nx = i < k, k <= i < j
            x = 22 + i * 24 if on or nx else 206 + (i - j) * 24 + (24 * j) - 0
            x = x if on or nx else 418 - (9 - i) * 17.5
            c = O if nx else ("#2f7fc4" if (i < 5) == (r < 5) else "#d8483f")
            s += "<circle cx='%.1f' cy='%d' r='%s' fill='%s' stroke='%s' stroke-width='1.6'%s/>" % (x, y, 11 if on or nx else 8, c, INK, "" if on or nx else " opacity='.28'")
    s += "<path d='M4 4V%d M436 4V%d' stroke='#8a6233' stroke-width='7' stroke-linecap='round'/>" % (rows * 25 + 6, rows * 25 + 6)
    return fig(s, 440, rows * 25 + 12, "Slavonic abacus with %d beads%s" % (n, " and %d more" % m if m else ""), cap)


def houses(a, cap, fig):
    R = [z.split() for z in " ".join(a).split(" / ")]; k = len(R[0]); N = [("thousands", "mano"), ("hundreds", "rau"), ("tens", "tekau"), ("ones", "tahi")][4 - k:]; C = ["#e9dcf3", "#dcebfa", "#fdecd2", "#dff1e2"][4 - k:]; s = ""
    for i in range(k):
        x = 6 + i * 104
        s += "<path d='M%d 40L%d 8L%d 40Z' fill='%s' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % (x, x + 48, x + 96, C[i], INK)
        s += "<rect x='%d' y='40' width='96' height='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (x, 40 + 40 * len(R), C[i], INK) + T(x + 48, 57, N[i][0], 14) + T(x + 48, 73, N[i][1], 13, G)
        for j, r in enumerate(R): s += T(x + 48, 108 + 40 * j, r[i], 28)
    return fig(s, 6 + k * 104, 86 + 40 * len(R), "Place value houses: " + ", ".join("".join(r) for r in R), cap)


def tuku(a, cap, fig):
    C = {"b": "#2b2b2b", "k": "#2b2b2b", "r": "#c93c37", "y": "#eab52c", "g": "#2f8f57", "w": "#ffffff"}
    R = "".join(a).split("/"); w = max(map(len, R)); u = min(30, 440 // w); s = "<rect x='1' y='1' width='%d' height='%d' rx='4' fill='#f3e4c6' stroke='#8a6233' stroke-width='2'/>" % (w * u + 14, len(R) * u + 14)
    for j, r in enumerate(R):
        for i, c in enumerate(r):
            if c == ".": continue
            x, y, d = 8 + i * u + 4, 8 + j * u + 4, u - 8
            s += "<path d='M%.1f %.1fl%.1f %.1fM%.1f %.1fl%.1f %.1f' stroke='%s' stroke-width='%.1f' stroke-linecap='round'/>" % (x, y, d, d, x + d, y, -d, d, C[c], u / 5.5)
    return fig(s, w * u + 16, len(R) * u + 16, "Tukutuku panel with cross stitches", cap)


FIG = {"nzcoins": nzcoins, "sticks": sticks, "slav": slav, "houses": houses, "tuku": tuku}
