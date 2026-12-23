# -*- coding: utf-8 -*-
"""
Pictures from British primary classrooms for the guides (used by guide.py):
  !ukcoins 10p 5p £1 £5 | c           coins with their real relative sizes; £5 £10 £20 £50 are notes
  !pw 10 7 3 / 9 ? 4 | c              part-whole models (whole, part, part ...), / = next model
  !square 1 50 5s 7,12 | c            piece of a 100 square: from, to, multiples to shade (5s), single numbers (orange)
  !gattegno 30 4 | c                  Gattegno chart (tens and ones); the tapped numbers are coloured
  !beads 8 6 | c                      bead string, groups pushed apart (two colours, change every 5)
  !turns quarter:right half | c       a figure looking up, and where it looks after the turn
  !balance big_ball stone R | c       seesaw balance, which side goes down (L, R or =)
  !jugs full half quarter empty | c
  !solids cube cuboid sphere cylinder cone pyramid prism | c
  !track 1 12 5 +3 | c                number track, start, jump (+ or −)
"""
import math

G, O, R, INK, L = "#006633", "#d98a1f", "#c93c37", "#2b2b2b", "#cfe8d8"


def T(x, y, s, size=16, col=INK, b=True, a="middle"):
    return "<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%s'%s fill='%s'>%s</text>" % (x, y, a, size, " font-weight='700'" if b else "", col, str(s).replace("_", " "))


COIN = {"1p": (20, "#d79a6c", 0), "2p": (26, "#d79a6c", 0), "5p": (18, "#dfe3e6", 0), "10p": (25, "#dfe3e6", 0), "20p": (21, "#dfe3e6", 7), "50p": (27, "#dfe3e6", 7),
        "£1": (23, "#f0d58a", 12), "£2": (28, "#f0d58a", 0)}
NOTE = {"£5": "#bfe0dc", "£10": "#f3d2ae", "£20": "#d9c9ec", "£50": "#f1bdb8"}


def ukcoins(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        w = 96 if t in NOTE else 2 * COIN[t][0]
        if t != a[0] and x + w > 540:
            W = max(W, x); x = 8; y += 66
        if t in NOTE:
            s += "<rect x='%d' y='%d' width='96' height='48' rx='4' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y - 24, NOTE[t], INK) + T(x + 48, y + 7, t, 20)
        else:
            r, c, n = COIN[t]; cx = x + r
            if n:
                P = [(cx + r * math.sin(2 * math.pi * i / n), y - r * math.cos(2 * math.pi * i / n)) for i in range(n)]
                s += "<path d='M%sZ' fill='%s' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % p for p in P), c, INK)
            else:
                s += "<circle cx='%d' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, y, r, c, INK)
            if t in ("£1", "£2"):
                s += "<circle cx='%d' cy='%d' r='%d' fill='#eceff1' stroke='%s' stroke-width='1'/>" % (cx, y, r - 7, INK)
            s += T(cx, y + 5, t, 15)
        x += w + 9
    return fig(s, max(W, x), y + 34, "money: " + ", ".join(a), cap)


def pw(a, cap, fig):
    M = [m.split() for m in " ".join(a).split("/")]; s, x0 = "", 0
    for m in M:
        n = len(m) - 1; w = max(2, n) * 78; cx = x0 + w / 2 + 6; X = [cx + (i - (n - 1) / 2) * 78 for i in range(n)]
        for x in X:
            s += "<path d='M%.1f 34L%.1f 112' stroke='%s' stroke-width='2.5'/>" % (cx, x, INK)
        for k, (x, y, t) in enumerate([(cx, 34, m[0])] + [(x, 112, t) for x, t in zip(X, m[1:])]):
            s += "<circle cx='%.1f' cy='%d' r='28' fill='%s' stroke='%s' stroke-width='2.5'/>" % (x, y, "#fff" if t == "?" else "#f6d9a8" if not k else L, INK) + T(x, y + (7 if len(t) < 4 else 5), t, 21 if len(t) < 4 else 15)
        x0 += w + 24
    return fig(s, x0 - 12, 146, "part-whole models: " + "; ".join("whole %s, parts %s" % (m[0], " and ".join(m[1:])) for m in M).replace("?", "missing"), cap)


def square(a, cap, fig):
    lo, hi = int(a[0]), int(a[1]); mult = [int(t[:-1]) for t in a[2:] if t.endswith("s")]; one = [int(v) for t in a[2:] if not t.endswith("s") for v in t.split(",")]
    s = ""; r0 = (lo - 1) // 10
    for v in range(lo, hi + 1):
        x, y = 4 + 36 * ((v - 1) % 10), 4 + 34 * ((v - 1) // 10 - r0)
        c = "#f3b765" if v in one else L if any(v % m == 0 for m in mult) else "#fff"
        s += "<rect x='%d' y='%d' width='36' height='34' fill='%s' stroke='#8a9097' stroke-width='1.2'/>" % (x, y, c) + T(x + 18, y + 23, v, 15, INK, c != "#fff")
    return fig(s, 368, 34 * ((hi - 1) // 10 - r0 + 1) + 8, "number square from %d to %d, coloured: %s" % (lo, hi, ", ".join(a[2:])), cap)


def gattegno(a, cap, fig):
    on = {int(v) for v in a}; s = ""
    top = [100, 10, 1] if max(on) >= 100 else [10, 1]
    for r, m in enumerate(top):
        for i in range(1, 10):
            v = i * m; x, y = 4 + 44 * (i - 1), 4 + 36 * r; c = "#f3b765" if v in on else "#fff"
            s += "<rect x='%d' y='%d' width='44' height='36' fill='%s' stroke='#8a9097' stroke-width='1.2'/>" % (x, y, c) + T(x + 22, y + 24, v, 16, INK, v in on)
    return fig(s, 404, 36 * len(top) + 8, "Gattegno chart with %s tapped" % " and ".join(a), cap)


def beads(a, cap, fig):
    N = [int(v) for v in a]; s, x, k = "", 20, 0
    for g in N:
        x0 = x
        for _ in range(g):
            s += "<circle cx='%.1f' cy='30' r='10' fill='%s' stroke='%s' stroke-width='1.4'/>" % (x, R if (k // 5) % 2 == 0 else "#fff", INK); x += 21; k += 1
        s += T((x0 + x - 21) / 2, 64, g, 17, G); x += 24
    W = x - 14
    return fig("<path d='M2 30H%d' stroke='#9aa0a6' stroke-width='3'/>" % W + s, W + 4, 72, "bead string: " + " and ".join(a) + " beads", cap)


def turns(a, cap, fig):
    D = {"start": 0, "quarter": 90, "half": 180, "three-quarter": 270, "whole": 360}; s = ""; n = len(a)
    for k, t in enumerate(a):
        name, _, side = t.partition(":"); left = side in ("left", "anticlockwise"); d = D[name]; cx, cy = 74 + 142 * k, 76; sg = -1 if left else 1
        s += "<circle cx='%d' cy='%d' r='52' fill='#fff' stroke='#c5cacf' stroke-width='1.5'/>" % (cx, cy)
        pt = lambda ang, r: (cx + r * math.sin(math.radians(ang)), cy - r * math.cos(math.radians(ang)))
        s += "<path d='M%d %dV%d' stroke='#9aa0a6' stroke-width='3' stroke-dasharray='5 4'/>" % (cx, cy, cy - 46)
        e = min(d, 352)
        if d:
            (x1, y1), (x2, y2) = pt(0, 30), pt(sg * (e - 12), 30)
            s += "<path d='M%.1f %.1fA30 30 0 %d %d %.1f %.1f' fill='none' stroke='%s' stroke-width='4'/>" % (x1, y1, e - 12 > 180, 0 if left else 1, x2, y2, O)
            p, q, r = pt(sg * e, 30), pt(sg * (e - 16), 38), pt(sg * (e - 16), 22)
            s += "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='%s'/>" % (*p, *q, *r, O)
        x, y = pt(sg * d, 46); p, q, r = pt(sg * d, 54), pt(sg * d - 13, 40), pt(sg * d + 13, 40)
        s += "<path d='M%d %dL%.1f %.1f' stroke='%s' stroke-width='6'/><path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='%s'/>" % (cx, cy, x, y, G, *p, *q, *r, G)
        s += "<circle cx='%d' cy='%d' r='7' fill='%s'/>" % (cx, cy, INK) + T(cx, 150, "start" if name == "start" else name + " turn", 15) + (T(cx, 168, side, 14, INK, False) if side else "")
    return fig(s, 142 * n + 6, 174 if any(":" in t for t in a) else 158, "turns: " + ", ".join(t.replace(":", " turn, ") for t in a), cap)


def balance(a, cap, fig):
    l, r, dn = a[0], a[1], a[2]; t = {"L": 16, "R": -16, "=": 0}[dn]; s = ""
    s += "<path d='M160 34L138 132H182Z' fill='%s' stroke='%s' stroke-width='2'/><path d='M56 %dL264 %d' stroke='%s' stroke-width='6' stroke-linecap='round'/><circle cx='160' cy='36' r='7' fill='%s'/>" % (L, INK, 36 + t, 36 - t, INK, INK)
    for x, y, n in ((56, 36 + t, l), (264, 36 - t, r)):
        w = max(66, 9 * len(n) + 12)
        s += "<path d='M%d %dL%.1f %dM%d %dL%.1f %d' stroke='%s' stroke-width='1.6'/>" % (x, y, x - w / 2 + 6, y + 40, x, y, x + w / 2 - 6, y + 40, INK)
        s += "<rect x='%.1f' y='%d' width='%.1f' height='26' rx='6' fill='#f6d9a8' stroke='%s' stroke-width='2'/>" % (x - w / 2, y + 40, w, INK) + T(x, y + 58, n, 15)
    return fig(s, 326, 140, "balance: %s and %s, %s" % (l.replace("_", " "), r.replace("_", " "), {"L": "the first side is down", "R": "the second side is down", "=": "level"}[dn]), cap)


def jugs(a, cap, fig):
    D = {"full": 1, "three-quarters": .75, "half": .5, "quarter": .25, "empty": 0, "nearly": .88}; N = {"half": "half full", "quarter": "a quarter full", "three-quarters": "three quarters full", "nearly": "nearly full"}; s = ""
    for k, t in enumerate(a):
        x = 26 + 128 * k; h = 88 * D[t]
        s += "<rect x='%d' y='%.1f' width='66' height='%.1f' fill='#9fd0ee'/>" % (x, 104 - h, h)
        s += "<path d='M%d 10V104H%dV10M%d 30h16q10 0 10 10v28q0 10 -10 10h-16' fill='none' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (x, x + 66, x + 66, INK)
        s += T(x + 38, 128, N.get(t, t), 14)
    return fig(s, 128 * len(a) + 4, 138, "jugs: " + ", ".join(N.get(t, t) for t in a), cap)


def solids(a, cap, fig):
    s = ""; F1, F2, F3 = "#9fd0b4", "#cfe8d8", "#7db894"
    st = " stroke='%s' stroke-width='2' stroke-linejoin='round'" % INK
    def bx(x, y, w, h, d):
        return ("<path d='M%d %dh%dv%dh%dZ' fill='%s'%s/>" % (x, y, w, h, -w, F1, st) + "<path d='M%d %dl%d %dh%dl%d %dZ' fill='%s'%s/>" % (x, y, d, -d, w, -d, d, F2, st)
                + "<path d='M%d %dl%d %dv%dl%d %dZ' fill='%s'%s/>" % (x + w, y, d, -d, h, -d, d, F3, st))
    for k, t in enumerate(a):
        x = 14 + 120 * k; c = x + 46
        if t == "cube": s += bx(x + 12, 36, 52, 52, 18)
        elif t == "cuboid": s += bx(x, 52, 78, 34, 16)
        elif t == "sphere": s += "<circle cx='%d' cy='56' r='34' fill='%s'%s/><ellipse cx='%d' cy='56' rx='34' ry='10' fill='none' stroke='%s' stroke-width='1.3' stroke-dasharray='4 3'/>" % (c, F1, st, c, INK)
        elif t == "cylinder": s += "<path d='M%d 28V80A26 9 0 0 0 %d 80V28' fill='%s'%s/><ellipse cx='%d' cy='28' rx='26' ry='9' fill='%s'%s/>" % (c - 26, c + 26, F1, st, c, F2, st)
        elif t == "cone": s += "<path d='M%d 78L%d 18L%d 78A32 11 0 0 1 %d 78' fill='%s'%s/>" % (c - 32, c, c + 32, c - 32, F1, st)
        elif t == "pyramid": s += "<path d='M%d 20L%d 78L%d 90Z' fill='%s'%s/><path d='M%d 20L%d 90L%d 68Z' fill='%s'%s/>" % (c, c - 38, c + 10, F1, st, c, c + 10, c + 38, F3, st)
        elif t == "prism": s += "<path d='M%d 88L%d 42L%d 88Z' fill='%s'%s/><path d='M%d 42L%d 24L%d 70L%d 88Z' fill='%s'%s/>" % (x, x + 26, x + 52, F1, st, x + 26, x + 62, x + 88, x + 52, F3, st)
        s += T(c, 114, "triangular prism" if t == "prism" else t, 15)
    return fig(s, 120 * len(a), 122, "3-D shapes: " + ", ".join(a), cap)


def track(a, cap, fig):
    lo, hi, st = map(int, a[:3]); j = int(a[3].replace("−", "-")); e = st + j; U = min(38, 540 / (hi - lo + 1)); X = lambda v: 4 + U * (v - lo) + U / 2; s = ""
    d = 1 if j > 0 else -1
    for i in range(abs(j)):
        p, q = X(st + d * i), X(st + d * (i + 1))
        s += "<path d='M%.1f 40Q%.1f 6 %.1f 38' fill='none' stroke='%s' stroke-width='2.4'/>" % (p, (p + q) / 2, q, O) + T((p + q) / 2, 14, i + 1, 13, O)
    for v in range(lo, hi + 1):
        s += "<rect x='%.1f' y='44' width='%.1f' height='36' fill='%s' stroke='%s' stroke-width='1.6'/>" % (4 + U * (v - lo), U, L if v == st else "#f3b765" if v == e else "#fff", INK) + T(X(v), 68, v, 16)
    return fig(s, U * (hi - lo + 1) + 8, 86, "number track from %d to %d, start on %d, %d jumps %s to %d" % (lo, hi, st, abs(j), "on" if j > 0 else "back", e), cap)


FIG = dict(ukcoins=ukcoins, pw=pw, square=square, gattegno=gattegno, beads=beads, turns=turns, balance=balance, jugs=jugs, solids=solids, track=track)
