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
  !col 367 + 258 / 563 - 128 / 47 x 3 / 124 x 26 | c     written methods, exchanged digits red (under the line, as in the English curriculum)
  !fline 0 2 10 7/10 1_3/10 | c   number line in equal parts (parts in each whole), marks as fractions
  !bus 98 7 | c     short division   !romanclock 3:23 | c   !compass | !compass 8 | c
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
    """tens number chart: 5000 300 40 2, or with decimals 7 0.8 0.03"""
    from decimal import Decimal as D
    on = {D(v) for v in a}; s = ""; hi, lo = max(0, max(v.adjusted() for v in on)), min(0, min(v.adjusted() for v in on)); top = [D(10) ** k for k in range(max(hi, 1 if lo == 0 else 0), lo - 1, -1)]
    w = 44 if hi < 4 else 62
    for r, m in enumerate(top):
        for i in range(1, 10):
            v = i * m; x, y = 4 + w * (i - 1), 4 + 36 * r; c = "#f3b765" if v in on else "#fff"
            s += "<rect x='%d' y='%d' width='%d' height='36' fill='%s' stroke='#8a9097' stroke-width='1.2'/>" % (x, y, w, c) + T(x + w / 2, y + 24, "{:,f}".format(v), 16 if v < 1000 else 14, INK, v in on)
    return fig(s, 9 * w + 8, 36 * len(top) + 8, "Gattegno chart with %s tapped" % " and ".join(a), cap)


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
        x = 14 + 120 * k; c = x + 46; nm = t; t = {"kub": "cube", "rätblock": "cuboid", "klot": "sphere", "kon": "cone", "prisma": "prism"}.get(t, t)
        if t == "cube": s += bx(x + 12, 36, 52, 52, 18)
        elif t == "cuboid": s += bx(x, 52, 78, 34, 16)
        elif t == "sphere": s += "<circle cx='%d' cy='56' r='34' fill='%s'%s/><ellipse cx='%d' cy='56' rx='34' ry='10' fill='none' stroke='%s' stroke-width='1.3' stroke-dasharray='4 3'/>" % (c, F1, st, c, INK)
        elif t == "cylinder": s += "<path d='M%d 28V80A26 9 0 0 0 %d 80V28' fill='%s'%s/><ellipse cx='%d' cy='28' rx='26' ry='9' fill='%s'%s/>" % (c - 26, c + 26, F1, st, c, F2, st)
        elif t == "cone": s += "<path d='M%d 78L%d 18L%d 78A32 11 0 0 1 %d 78' fill='%s'%s/>" % (c - 32, c, c + 32, c - 32, F1, st)
        elif t == "pyramid": s += "<path d='M%d 20L%d 78L%d 90Z' fill='%s'%s/><path d='M%d 20L%d 90L%d 68Z' fill='%s'%s/>" % (c, c - 38, c + 10, F1, st, c, c + 10, c + 38, F3, st)
        elif t == "prism": s += "<path d='M%d 88L%d 42L%d 88Z' fill='%s'%s/><path d='M%d 42L%d 24L%d 70L%d 88Z' fill='%s'%s/>" % (x, x + 26, x + 52, F1, st, x + 26, x + 62, x + 88, x + 52, F3, st)
        s += T(c, 114, nm if nm != t else "triangular prism" if t == "prism" else t, 15)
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



def _row(ds, x1, y, size=24, col=INK, b=False):
    """digits right-aligned: the last one is centred at x1"""
    return "".join(T(x1 - 30 * (len(ds) - 1 - i), y, d, size, col, b) for i, d in enumerate(ds) if d != " ")


def _col1(a, op, b):
    """one written method, returns (svg, width, height); decimals keep their point"""
    dp = max(len(z.partition(".")[2]) for z in (a, b)) if op in "+-" else 0
    A, B = [int((z.partition(".")[0] + z.partition(".")[2].ljust(dp, "0")) if op in "+-" else z) for z in (a, b)]
    s = ""; sm = 15
    if op in "+-":
        C = A + B if op == "+" else A - B; n = max(len(str(A)), len(str(B)), len(str(C)), dp + 1); x1 = 24 + 30 * n
        da, db, dc = [str(z).rjust(n) if not dp else str(z).zfill(dp + 1).rjust(n) for z in (A, B, C)]
        X = lambda i: x1 - 30 * (n - 1 - i)
        if op == "-":
            w = [int(d) if d != " " else 0 for d in da]; bw = [int(d) if d != " " else 0 for d in db]; note = {}
            for i in range(n - 1, -1, -1):
                if w[i] < bw[i]:
                    j = i - 1
                    while w[j] == 0: j -= 1
                    w[j] -= 1; note[j] = str(w[j])
                    for k in range(j + 1, i):
                        w[k] = 9; note[k] = "9"
                    w[i] += 10; note[i] = str(w[i])
            for i, t in note.items():
                s += "<path d='M%.1f 50L%.1f 32' stroke='%s' stroke-width='2'/>" % (X(i) - 8, X(i) + 8, R) + T(X(i), 20, t, sm, R)
        s += _row(da, x1, 50) + _row(db, x1, 82) + T(14, 82, "+" if op == "+" else "−", 24, INK, False) + "<path d='M4 92H%dM4 124H%d' stroke='%s' stroke-width='2'/>" % (x1 + 16, x1 + 16, INK) + _row(dc, x1, 117, 24, G, True)
        if dp:
            s += "".join("<circle cx='%.1f' cy='%d' r='2.6' fill='%s'/>" % (x1 - 30 * dp + 15, y, INK) for y in (49, 81, 116))
        if op == "+":
            c = 0
            for i in range(n - 1, 0, -1):
                c = (sum(int(d) for d in (da[i], db[i]) if d != " ") + c) // 10
                if c: s += T(X(i - 1), 140, c, sm, R)
        return s, x1 + 20, 146
    if B < 10:
        C = A * B; n = max(len(str(C)), len(str(A))); x1 = 24 + 30 * n; c = 0
        s += _row(str(A), x1, 32) + _row(str(B), x1, 64) + T(14, 64, "×", 24, INK, False) + "<path d='M4 74H%dM4 106H%d' stroke='%s' stroke-width='2'/>" % (x1 + 16, x1 + 16, INK) + _row(str(C), x1, 99, 24, G, True)
        for k, d in enumerate(reversed(str(A))):
            c = (int(d) * B + c) // 10
            if c: s += T(x1 - 30 * (k + 1), 122, c, sm, R)
        return s, x1 + 20, 128
    P = [A * (B % 10), A * (B - B % 10)] if B < 100 else [A * (B % 10), A * (B // 10 % 10 * 10), A * (B // 100 * 100)]
    C = A * B; n = len(str(C)); x1 = 24 + 30 * n; y = 64
    s += _row(str(A), x1, 32) + _row(str(B), x1, 64) + T(14, 64, "×", 24, INK, False) + "<path d='M4 74H%d' stroke='%s' stroke-width='2'/>" % (x1 + 16, INK)
    for q in P:
        y += 34; s += _row(str(q), x1, y)
    s += "<path d='M4 %dH%dM4 %dH%d' stroke='%s' stroke-width='2'/>" % (y + 9, x1 + 16, y + 42, x1 + 16, INK) + _row(str(C), x1, y + 35, 24, G, True)
    return s, x1 + 20, y + 48


def col(a, cap, fig):
    """written methods in columns, British layout: 367 + 258 / 563 - 128 / 47 x 3 / 124 x 26 (exchanged digits are red)"""
    M = [m.split() for m in " ".join(a).replace("−", "-").replace("×", "x").split("/")]; s, x, H = "", 6, 0
    for p, o, q in M:
        g, w, h = _col1(p, {"x": "*"}.get(o, o), q); s += "<g transform='translate(%d 4)'>%s</g>" % (x, g); x += w + 34; H = max(H, h)
    return fig(s, x - 26, H + 8, "written method: " + ", ".join(" ".join(m).replace("-", "−").replace("x", "×") for m in M), cap)


def bus(a, cap, fig):
    """short division ("bus stop"): 98 7 or 432 5 (remainder shown as r); decimals 3.000 8; more than one: 738 6 / 9.20 8"""
    S, X, names = "", 0, []
    for g in " ".join(a).split("/"):
        n, dv = g.split(); d = int(dv); s = ""; x0 = 16 + 14 * len(dv) + 12; r = 0; dig = n.replace(".", ""); pt = n.find(".")
        s += T(12 + 7 * len(dv), 66, d, 24, INK, False) + "<path d='M%d 74V38H%d' fill='none' stroke='%s' stroke-width='2.2'/>" % (x0, x0 + 42 * len(dig) + 8, INK); lead = True; quo = ""
        for i, c in enumerate(dig):
            x = x0 + 26 + 42 * i; v = 10 * r + int(c); q, r2 = divmod(v, d)
            s += T(x, 66, c, 24, INK, False) + (T(x - 14, 54, r, 14, R) if r else "")
            if q or not lead or i == (pt - 1 if pt > 0 else len(dig) - 1): s += T(x, 30, q, 24, G); lead = False; quo += str(q)
            if i == pt - 1:
                s += T(x + 14, 66, ".", 24, INK, False) + T(x + 14, 30, ".", 24, G); quo += "."
            r = r2
        W = x0 + 42 * len(dig) + 14
        if r: s += T(W + 14, 30, "r %d" % r, 22, G); W += 40
        S += "<g transform='translate(%d 0)'>%s</g>" % (X, s) if X else s
        X += W + 34; names.append("%s divided by %d is %s%s" % (n, d, quo, " remainder %d" % r if r else ""))
    return fig(S, X - 34, 82, "short division: " + "; ".join(names), cap)


ROM = "XII I II III IV V VI VII VIII IX X XI".split()


def romanclock(a, cap, fig):
    s = ""
    for k, t in enumerate(a):
        h, m = map(int, t.split(":")); cx, cy = 90 + 190 * k, 90
        pt = lambda d, r: (cx + r * math.sin(math.radians(d)), cy - r * math.cos(math.radians(d)))
        s += "<circle cx='%d' cy='%d' r='84' fill='#fff' stroke='%s' stroke-width='3'/>" % (cx, cy, INK)
        for i in range(60):
            (x1, y1), (x2, y2) = pt(6 * i, 82), pt(6 * i, 73 if i % 5 == 0 else 77)
            s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='%s'/>" % (x1, y1, x2, y2, INK, 2 if i % 5 == 0 else 1)
        for i in range(12):
            x, y = pt(30 * i, 61); s += T(x, y + 5, ROM[i], 13)
        x, y = pt(30 * (h % 12) + m / 2, 34); s += "<path d='M%d %dL%.1f %.1f' stroke='%s' stroke-width='6' stroke-linecap='round'/>" % (cx, cy, x, y, INK)
        x, y = pt(6 * m, 50); s += "<path d='M%d %dL%.1f %.1f' stroke='%s' stroke-width='3.5' stroke-linecap='round'/><circle cx='%d' cy='%d' r='5' fill='%s'/>" % (cx, cy, x, y, R, cx, cy, INK)
    return fig(s, 190 * len(a) - 10, 180, "clocks with Roman numerals showing " + ", ".join(a), cap)


def compass(a, cap, fig):
    P = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"] if a and a[0] == "8" else ["N", "E", "S", "W"]; st = 360 / len(P); c = 100; s = ""
    for i, p in enumerate(P):
        d = math.radians(st * i); x, y = math.sin(d), -math.cos(d); r = 58 if len(p) == 1 else 44
        s += "<path d='M%d %dL%.1f %.1f' stroke='%s' stroke-width='%s'/>" % (c, c, c + r * x, c + r * y, G if p == "N" else INK, 4 if len(p) == 1 else 2) + T(c + (r + 20) * x, c + (r + 20) * y + 6, p, 19 if len(p) == 1 else 15, G if p == "N" else INK)
    return fig(s + "<path d='M100 34l8 14h-16z' fill='%s'/>" % G, 200, 196, "compass: " + ", ".join(P), cap)



def fline(a, cap, fig):
    """number line cut into equal parts: 0 1 5 2/5 4/5 (from, to, parts in each whole, marked numbers; 1_3/10 is a mixed number, a trailing ? hides the name)"""
    from fractions import Fraction as F
    val = lambda t: F(t) if "_" not in t else F(t.split("_")[0]) + F(t.split("_")[1])
    lo, hi, n = val(a[0]), val(a[1]), int(a[2]); W = 460; X = lambda v: 26 + float((v - lo) / (hi - lo)) * W; s = "<path d='M26 62H%d' stroke='%s' stroke-width='2.4'/>" % (26 + W, INK)
    for i in range(int((hi - lo) * n) + 1):
        v = lo + F(i, n); w = v.denominator == 1
        s += "<path d='M%.1f %dV%d' stroke='%s' stroke-width='%s'/>" % (X(v), 50 if w else 55, 74 if w else 69, INK, 2.4 if w else 1.6) + (T(X(v), 94, v, 17) if w else "")
    for t in a[3:]:
        q = t.endswith("?"); t = t.rstrip("?"); v = val(t); x = X(v); s += "<circle cx='%.1f' cy='62' r='6' fill='%s'/>" % (x, G)
        if q: s += T(x, 42, "?", 20, G); continue
        wh, _, fr = t.rpartition("_")
        if "/" in fr:
            u, d = fr.split("/"); w = 9 * max(len(u), len(d)); x2 = x + (7 if wh else 0)
            s += T(x2, 18, u, 15, G) + "<path d='M%.1f 23H%.1f' stroke='%s' stroke-width='1.8'/>" % (x2 - w / 2 - 2, x2 + w / 2 + 2, G) + T(x2, 38, d, 15, G) + (T(x2 - w / 2 - 9, 29, wh, 18, G) if wh else "")
        else: s += T(x, 42, t, 17, G)
    return fig(s, W + 52, 100, "number line from %s to %s, each whole in %d equal parts" % (a[0], a[1], n), cap)


FIG = dict(ukcoins=ukcoins, pw=pw, square=square, gattegno=gattegno, beads=beads, turns=turns, balance=balance, jugs=jugs, solids=solids, track=track, col=col, bus=bus, romanclock=romanclock, compass=compass, fline=fline)
