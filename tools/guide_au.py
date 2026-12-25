# -*- coding: utf-8 -*-
"""
Pictures from Australian classrooms for the guides (used by guide.py):
  !aucoins 5c 20c 50c $1 $2 $10 | c     coins with their real relative sizes; $5 $10 $20 $50 $100 are notes
  !mab 1406 / 2030 | c                  MAB: big cubes, flats, longs, minis; one row for each number
  !empty 58 +2 +5 | c                   empty number line: start and jumps (+ or -), the landing places are worked out
  !gmap 5x4 Gate:A4 Oval:C1-D2 *A4 A4>A2>D2 | c   grid map (letters across, numbers down from the top): places, a dot, a dashed route
  !spin r r r b / 3r 1b | c             spinners: equal sections, or sections with a size (r b y g w)
  !bag 5r 1b / 2g 2y | c                bags of counters
  !scale Snow_in_Darwin:0 Heads:50 | c  chance scale from impossible (0) to certain (100)
  !tally AFL:8 Netball:7 | c            tally marks with a frequency column
  !picto 2 AFL:8 Netball:7 | c          pictograph, one circle = 2 (half circles are drawn)
  !trend 0 5 30 6_am:14 8_am:16 / Perth 10 12 | c   line graph: lowest, step, greatest, points; / name and values = second line (then name the first: 6_am:14 … =Hobart)
  !prot 50 | !prot 130 L | c            protractor with an angle (L = the other arm points left); the two readings are coloured
  !cnet .A../BCDE/.F.. ##/## | c        patterns of squares (nets): rows from the top, . = empty, # = no letter
  !thermo -10 30 10 5 -2 18 | c         thermometers: lowest, greatest, labels go up by, spaces between labels, then one reading for each
  !dial 1000 200 4 650 g | c            kitchen scales: greatest, labels go up by, spaces between labels, reading, unit
  !mgrid ##:oo/#.:.o/.#:o. | c          squares with a mirror line (:); # green, o orange, . empty; rows from the top; - as a row = mirror line across
  !ptree R:3/8 B:5/8 ; R:2/7 B:5/7 ; R:3/7 B:4/7 | c   probability tree, two stages: first branches ; second branches of each one in turn (the ends show the path and its probability)
Numbers in the Australian guides are written 4536 and 45 307 (a space, never a comma): tidy() puts a fixed space in, and changes 45,307 inside pictures."""
import math
import re

INK, G, O = "#2b2b2b", "#006633", "#d98a1f"
COIN = {"5c": (18, 0), "10c": (22, 0), "20c": (27, 0), "50c": (30, 12), "$1": (24, -1), "$2": (19, -1)}
NOTE = {"$5": "#e6c3dc", "$10": "#bcd3ec", "$20": "#f3bfae", "$50": "#f5e2a4", "$100": "#c5dfc0"}


def T(x, y, s, size=16, col=INK, b=True):
    return "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='%s'%s fill='%s'>%s</text>" % (x, y, size, " font-weight='700'" if b else "", col, s)


def aucoins(a, cap, fig):
    s, x, W, y = "", 6, 0, 36
    for t in a:
        w = 92 if t in NOTE else 2 * COIN[t][0]
        if x > 6 and x + w > 500:
            W = max(W, x); x = 6; y += 70
        if t in NOTE:
            s += "<rect x='%d' y='%d' width='92' height='46' rx='4' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y - 23, NOTE[t], INK) + T(x + 46, y + 7, t, 20)
        else:
            r, n = COIN[t]; cx = x + r
            if n > 0:
                p = "L".join("%.1f %.1f" % (cx + r * math.sin(2 * math.pi * i / n), y - r * math.cos(2 * math.pi * i / n)) for i in range(n))
                s += "<path d='M%sZ' fill='#dfe3e6' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % (p, INK)
            else:
                s += "<circle cx='%d' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, y, r, "#efd07a" if n else "#dfe3e6", INK)
            s += T(cx, y + 5, t, 13 if t == "5c" else 15)
        x += w + 9
    return fig(s, max(W, x), y + 36, "money: " + ", ".join(a), cap)


def empty(a, cap, fig):
    num = lambda v: "{:,}".format(v)
    nv = lambda t: float(t.replace("−", "-")) if "." in t else int(t.replace("−", "-"))
    v = nv(a[0]); J = [nv(t) for t in a[1:]]; P = [v]
    for j in J:
        P.append(P[-1] + j if isinstance(P[-1] + j, int) else (lambda z: int(z) if z == int(z) else z)(round(P[-1] + j, 4)))
    lo, hi = min(P), max(P); n = len(J)
    # small jumps still need room for their label: mix the true length with equal steps
    order = sorted(set(P)); w = {}
    x = 40.0
    for i, p in enumerate(order):
        if i:
            x += 46 + 330 * ((p - order[i - 1]) / (hi - lo)) * (0.75 if n > 1 else 1)
        w[p] = x
    W = x + 40
    s = "<path d='M12 74H%.1f' stroke='%s' stroke-width='2.4'/>" % (W - 12, INK)
    for p, q, j in zip(P, P[1:], J):
        a1, a2 = w[p], w[q]; h = 74 - min(46, 24 + abs(a2 - a1) * .16)
        s += "<path d='M%.1f 72Q%.1f %.1f %.1f 70' fill='none' stroke='%s' stroke-width='2.6'/>" % (a1, (a1 + a2) / 2, 2 * h - 74, a2, O)
        d = 1 if a2 > a1 else -1
        s += "<path d='M%.1f 72l%d -9l%d 1Z' fill='%s'/>" % (a2, -9 * d, 6 * d, O)
        s += T((a1 + a2) / 2, h - 6, ("+" if j > 0 else "−") + num(abs(j)), 15, O)
    for i, p in enumerate(order):
        s += "<path d='M%.1f 68V80' stroke='%s' stroke-width='2.4'/>" % (w[p], INK) + T(w[p], 98, num(p), 16, G if p == P[-1] else INK)
    return fig(s, W, 106, "empty number line starting at %s with jumps of %s, ending at %s" % (num(v), ", ".join(("+" if j > 0 else "minus ") + num(abs(j)) for j in J), num(P[-1])), cap)


def mab(a, cap, fig):
    """!mab 1406 / 2030: big cubes (1000), flats (100), longs (10), minis (1)"""
    s, y, W = "", 6, 0; st = " stroke='%s' stroke-width='1.4' stroke-linejoin='round'" % G
    N = [t for t in a if t != "/"]
    for t in N:
        d = [int(c) for c in t.zfill(4)]; x = 6; hh = 74 if d[0] else 62; b = y + hh
        for _ in range(d[0]):
            s += "<path d='M%d %dh52v52h-52z' fill='#cfe8d8'%s/><path d='M%d %dl14 -14h52l-14 14z' fill='#e6f4ec'%s/><path d='M%d %dl14 -14v52l-14 14z' fill='#9fd0b4'%s/>" % (x, b - 52, st, x, b - 52, st, x + 52, b - 52, st)
            x += 74
        x += 8 if d[0] else 0
        for _ in range(d[1]):
            s += "<path d='M%d %dh50v50h-50z' fill='#dcefe3'%s/><path d='M%s' stroke='%s' stroke-width='.6' fill='none'/>" % (x, b - 50, st, "M".join("%d %dv50M%d %dh50" % (x + 5 * i, b - 50, x, b - 50 + 5 * i) for i in range(1, 10)), G)
            x += 56
        x += 8 if d[1] else 0
        for _ in range(d[2]):
            s += "<path d='M%d %dh7v50h-7z' fill='#f3cf97' stroke='%s' stroke-width='1.2'/><path d='M%s' stroke='%s' stroke-width='.6'/>" % (x, b - 50, O, "M".join("%d %dh7" % (x, b - 50 + 5 * i) for i in range(1, 10)), O)
            x += 12
        x += 8 if d[2] else 0
        for i in range(d[3]):
            s += "<path d='M%d %dh8v8h-8z' fill='#fff'%s/>" % (x + 12 * (i // 5), b - 8 - 10 * (i % 5), st)
        x += 12 * ((d[3] + 4) // 5)
        W = max(W, x); y = b + 18
    return fig(s, W + 6, y - 10, "MAB blocks: " + ", ".join("{:,}".format(int(t)) for t in N), cap)


COL = dict(r=("#d9534f", "red"), b=("#4a7fc1", "blue"), y=("#f2cf4a", "yellow"), g=("#4f9d69", "green"), w=("#ffffff", "white"), o=("#e8923a", "orange"), p=("#9a76b8", "purple"))


def _t(x, y, s, size=15, col=INK, a="middle", b=True):
    return "<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%s'%s fill='%s'>%s</text>" % (x, y, a, size, " font-weight='700'" if b else "", col, s.replace("_", " "))


def gmap(a, cap, fig):
    w, h = map(int, a[0].split("x")); S = min(92, 470 // w); H = min(S, 62); X = lambda c: 34 + S * c; Y = lambda r: 30 + H * r
    cell = lambda k: (ord(k[0]) - 65, int(k[1:]) - 1)
    s = "".join("<path d='M%d 30V%dM34 %dH%d'/>" % (X(min(i, w)), Y(h), Y(min(i, h)), X(w)) for i in range(max(w, h) + 1))
    s = "<g stroke='#b9c4bd' stroke-width='1.3'>" + s + "</g>"
    s += "".join(_t(X(i) + S / 2, 20, chr(65 + i), 16, G) for i in range(w)) + "".join(_t(16, Y(i) + H / 2 + 6, str(i + 1), 16, G) for i in range(h))
    said, late = [], ""
    for t in a[1:]:
        if t[0] == "*":
            c, r = cell(t[1:]); late += "<circle cx='%.1f' cy='%.1f' r='8' fill='#c93c37'/>" % (X(c) + S / 2, Y(r) + H / 2); said.append("a red dot at " + t[1:])
        elif ">" in t:
            P = [(X(c) + S / 2, Y(r) + H / 2) for c, r in map(cell, t.split(">"))]; 
            cut = lambda p, q, k: (p[0] + (q[0] > p[0]) * k - (q[0] < p[0]) * k, p[1] + (q[1] > p[1]) * k * H / S - (q[1] < p[1]) * k * H / S)
            P[0], P[-1] = cut(P[0], P[1], S * .4), cut(P[-1], P[-2], S * .42); (x1, y1), (x2, y2) = P[-2:]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
            late += "<path d='M%s' fill='none' stroke='%s' stroke-width='3' stroke-dasharray='7 5'/><path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='%s'/>" % ("L".join("%.1f %.1f" % q for q in P), O, x2 + 6 * ux, y2 + 6 * uy, x2 - 9 * ux - 7 * uy, y2 - 9 * uy + 7 * ux, x2 - 9 * ux + 7 * uy, y2 - 9 * uy - 7 * ux, O); said.append("a route " + t.replace(">", " to "))
        else:
            n, k = t.split(":"); k = k.split("-"); (c, r), (c2, r2) = cell(k[0]), cell(k[-1])
            s += "<rect x='%d' y='%d' width='%d' height='%d' rx='6' fill='#dcefe3' stroke='%s' stroke-width='1.6'/>" % (X(c) + 4, Y(r) + 4, S * (c2 - c + 1) - 8, H * (r2 - r + 1) - 8, G)
            L = n.split("/"); m = len(L); said.append(n.replace("/", " ") + " at " + "-".join(k))
            s += "".join(_t(X(c) + S * (c2 - c + 1) / 2, Y(r) + H * (r2 - r + 1) / 2 + 5 + 16 * (i - (m - 1) / 2), v, 13) for i, v in enumerate(L))
    return fig(s + late, X(w) + 6, Y(h) + 6, ("grid map: " + ", ".join(said)).replace("_", " "), cap)


def spin(a, cap, fig):
    M = [m.split() for m in " ".join(a).split("/")]; s, said, x = "", [], 72
    for m in M:
        V = [(float(re.sub(r"[a-z]", "", t) or 1), t[-1]) for t in m]; tot = sum(v for v, c in V); z = 0
        for v, c in V:
            a1, a2 = 2 * math.pi * z / tot, 2 * math.pi * (z + v) / tot; z += v
            if len(V) == 1:
                s += "<circle cx='%d' cy='70' r='60' fill='%s' stroke='%s' stroke-width='2'/>" % (x, COL[c][0], INK); continue
            s += "<path d='M%d 70L%.1f %.1fA60 60 0 %d 1 %.1f %.1fZ' fill='%s' stroke='%s' stroke-width='2'/>" % (x, x + 60 * math.sin(a1), 70 - 60 * math.cos(a1), a2 - a1 > math.pi, x + 60 * math.sin(a2), 70 - 60 * math.cos(a2), COL[c][0], INK)
        s += "<path d='M%d 70l22 -30' stroke='%s' stroke-width='4'/><path d='M%d 31l-13 6l9 7z' fill='%s'/><circle cx='%d' cy='70' r='5' fill='%s'/>" % (x, INK, x + 28, INK, x, INK)
        said.append(", ".join(("%g " % v if v != 1 else "") + COL[c][1] for v, c in V)); x += 150
    return fig(s, x - 78, 140, "spinner: " + " / spinner: ".join(said), cap)


def bag(a, cap, fig):
    M = [m.split() for m in " ".join(a).split("/")]; s, said, x = "", [], 10
    for m in M:
        L = [c for t in m for c in t[-1] * int(t[:-1])]; n = 4 if len(L) > 6 else 3; rows = -(-len(L) // n); W = n * 30 + 26; hh = rows * 30 + 22
        s += "<path d='M%d 34q-14 %d 6 %dh%dq20 0 6 -%dz' fill='#f7efe0' stroke='%s' stroke-width='2.2'/><path d='M%d 34q%d -14 %d 0' fill='#ead9b8' stroke='%s' stroke-width='2.2'/>" % (x + 6, hh // 2, hh, W - 12, hh, INK, x + 6, W // 2 - 3, W, INK)
        mix = sorted(range(len(L)), key=lambda i: (i * 7) % (len(L) if len(L) % 7 else len(L) + 1))
        for i, k in enumerate(mix):
            s += "<circle cx='%d' cy='%d' r='11' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x + 27 + 30 * (i % n), 58 + 30 * (i // n), COL[L[k]][0], INK)
        said.append(", ".join("%s %s" % (t[:-1], COL[t[-1]][1]) for t in m)); x += W + 34
    H = max(-(-sum(int(t[:-1]) for t in m) // (4 if sum(int(t[:-1]) for t in m) > 6 else 3)) for m in M) * 30 + 66
    return fig(s, x - 16, H, "bag of counters: " + " / bag: ".join(said), cap)


def scale(a, cap, fig):
    W = 500; X = lambda v: 40 + 4.2 * v
    s = "<defs></defs><rect x='40' y='60' width='420' height='12' rx='6' fill='#dcefe3' stroke='%s' stroke-width='1.6'/>" % G
    for v, n in ((0, "impossible"), (25, "unlikely"), (50, "equal"), (75, "likely"), (100, "certain")):
        s += "<path d='M%.1f 56v20' stroke='%s' stroke-width='2'/>" % (X(v), INK) + _t(X(v), 96, n, 14)
    for t in a:
        n, v = t.rsplit(":", 1); v = float(v); L = n.split("/")
        s += "<path d='M%.1f 58l-7 -12h14z' fill='%s'/>" % (X(v), O) + "".join(_t(min(max(X(v), 44), 456), 40 - 15 * (len(L) - 1 - i), q, 13, O) for i, q in enumerate(L))
    return fig(s.replace("<defs></defs>", ""), W, 104, "chance scale: " + ", ".join(t.rsplit(":", 1)[0].replace("_", " ").replace("/", " ") + " at %s out of 100" % t.rsplit(":", 1)[1] for t in a), cap)


def tally(a, cap, fig):
    s, y = _t(8, 20, "Group", 14, G, "start") + _t(130, 20, "Tally", 14, G, "start") + _t(420, 20, "Frequency", 14, G), 30
    for t in a:
        n, v = t.rsplit(":", 1); x = 132
        s += "<path d='M4 %dH470' stroke='#b9c4bd' stroke-width='1.2'/>" % y + _t(8, y + 25, n, 15, INK, "start") + _t(420, y + 25, v, 16)
        for i in range(int(v)):
            if i % 5 == 4:
                s += "<path d='M%d %dl38 -16' stroke='%s' stroke-width='2.4'/>" % (x - 40, y + 28, O); x += 12
            else:
                s += "<path d='M%d %dv22' stroke='%s' stroke-width='2.4'/>" % (x, y + 8, INK); x += 9
        y += 38
    return fig(s, 476, y + 2, "tally table: " + ", ".join(t.replace("_", " ").replace(":", " ") for t in a), cap)


def picto(a, cap, fig):
    k = int(a[0]); s, y, W = "", 6, 0
    for t in a[1:]:
        n, v = t.rsplit(":", 1); v = float(v) / k; x = 124
        s += _t(8, y + 23, n, 15, INK, "start")
        while v > 0.01:
            s += "<circle cx='%d' cy='%d' r='12' fill='%s'/>" % (x + 12, y + 18, G) if v > 0.99 else "<path d='M%d %da12 12 0 0 0 0 24z' fill='%s'/>" % (x + 12, y + 6, G)
            x += 30; v -= 1
        W = max(W, x); y += 36
        s += "<path d='M4 %dH%d' stroke='#b9c4bd' stroke-width='1'/>" % (y, 440)
    s += "<circle cx='136' cy='%d' r='10' fill='%s'/>" % (y + 22, G) + _t(154, y + 27, "= %d" % k, 15, INK, "start") + _t(8, y + 27, "Key", 15, G, "start")
    return fig(s, max(W, 446), y + 40, "pictograph, one circle = %d: " % k + ", ".join(t.replace("_", " ").replace(":", " ") for t in a[1:]), cap)


def trend(a, cap, fig):
    lo, st, hi = [float(v) for v in a[:3]]; rest = " ".join(a[3:]).split(" / ")
    one = rest[0].split(); nm = ""
    if one[-1][0] == "=":
        nm = one.pop()[1:]
    labs = [p.rsplit(":", 1)[0].replace("_", " ") for p in one]; S = [(nm, [float(p.rsplit(":", 1)[1]) for p in one])]
    for r in rest[1:]:
        q = r.split(); S.append((q[0], [float(v) for v in q[1:]]))
    n = len(labs); H = 190; dx = 360 / max(1, n - 1); X = lambda i: 62 + dx * i; Y = lambda v: 24 + H - H * (v - lo) / (hi - lo)
    s = ""
    v = lo
    while v <= hi + 1e-9:
        s += "<path d='M56 %.1fH%d' stroke='%s' stroke-width='1'/>" % (Y(v), 430, "#d5ddd8") + _t(48, Y(v) + 5, ("%g" % v if v < 1e4 else "{:,}".format(int(v))), 13, INK, "end")
        v += st
    s += "<path d='M56 16V%dH434' fill='none' stroke='%s' stroke-width='2'/>" % (24 + H, INK)
    for i, l in enumerate(labs):
        s += "<path d='M%.1f %dv5' stroke='%s' stroke-width='1.6'/>" % (X(i), 24 + H, INK) + T(X(i), 46 + H, l, 13)
    for k, (m, V) in enumerate(S):
        c = (G, O)[k]
        assert len(V) == n, (m, len(V), n)
        s += "<path d='M%s' fill='none' stroke='%s' stroke-width='3' stroke-linejoin='round'%s/>" % ("L".join("%.1f %.1f" % (X(i), Y(v)) for i, v in enumerate(V)), c, " stroke-dasharray='7 5'" if k else "")
        s += "".join("<circle cx='%.1f' cy='%.1f' r='4.5' fill='%s'/>" % (X(i), Y(v), c) for i, v in enumerate(V))
        if m:
            x = 90 + 170 * k
            s += "<path d='M%d %dh34' stroke='%s' stroke-width='3'%s/>" % (x, 68 + H, c, " stroke-dasharray='7 5'" if k else "") + _t(x + 42, 73 + H, m.replace("_", " "), 14, INK, "start")
    d = "; ".join((m.replace("_", " ") + ": " if m else "") + ", ".join("%s %g" % (l, v) for l, v in zip(labs, V)) for m, V in S)
    return fig(s, 446, (84 if S[0][0] else 58) + H, "line graph: " + d, cap)


def prot(a, cap, fig):
    d = int(a[0]); left = "L" in a; ang = 180 - d if left else d      # ang: from the right, anticlockwise
    cx, cy, r = 190, 178, 150; P = lambda g, q: (cx + q * math.cos(math.radians(g)), cy - q * math.sin(math.radians(g)))
    s = "<path d='M%d %dA%d %d 0 0 1 %d %dZ' fill='#eef6f1' stroke='%s' stroke-width='2'/>" % (cx - r, cy, r, r, cx + r, cy, INK)
    for g in range(0, 181, 5):
        x, y = P(g, r); u, w = P(g, r - (10 if g % 10 == 0 else 6))
        s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='1.2'/>" % (x, y, u, w, INK)
    z = ""
    for g in range(0, 181, 10):
        for q, v, inner in ((r - 20, 180 - g, 0), (r - 42, g, 1)):
            x, y = P(g, q); good = (inner == 0) == left; on = g == ang
            h = T(x, y + 4 - (8 if g in (0, 180) else 0), v, 15 if on else 10, ("#c93c37" if not good else G) if on else (INK if good else "#8a948e"), on)
            z += h.replace("<text", "<text stroke='#fff' stroke-width='5' stroke-linejoin='round' paint-order='stroke'") if on else h
    x, y = P(ang, r + 26)
    s += "<path d='M%.1f %.1fL%d %dH%d' fill='none' stroke='%s' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/>" % (x, y, cx, cy, cx + (-r - 24 if left else r + 24), O) + z
    s += "<circle cx='%d' cy='%d' r='5' fill='%s'/>" % (cx, cy, INK)
    return fig(s, 380, 192, "protractor measuring an angle of %d degrees" % d, cap)


def cnet(a, cap, fig):
    s, x, H, q = "", 6, 0, 34; C = "#cfe8d8"
    for net in a:
        rows = net.split("/"); w = max(len(r) for r in rows); H = max(H, len(rows))
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != ".":
                    s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (x + i * q, 6 + j * q, q, q, C, INK)
                    if c != "#":
                        s += T(x + i * q + q / 2, 6 + j * q + q / 2 + 6, c, 17)
        x += w * q + 28
    return fig(s, x - 22, H * q + 12, "%d pattern%s of squares" % (len(a), "" if len(a) == 1 else "s"), cap)


def thermo(a, cap, fig):
    lo, hi, st, n = [int(v) for v in a[:4]]; s = ""; H = 190; Y = lambda v: 18 + H - H * (v - lo) / (hi - lo)
    for k, r in enumerate(a[4:]):
        x = 62 + 118 * k; v = float(r.replace("−", "-"))
        s += "<rect x='%d' y='8' width='16' height='%d' rx='8' fill='#fff' stroke='%s' stroke-width='2'/><circle cx='%d' cy='%d' r='15' fill='#c93c37' stroke='%s' stroke-width='2'/>" % (x - 8, H + 26, INK, x, H + 42, INK)
        s += "<rect x='%d' y='%.1f' width='8' height='%.1f' fill='#c93c37'/>" % (x - 4, Y(v), H + 36 - Y(v))
        for i in range((hi - lo) // st * n + 1):
            u = lo + i * st / n; big = i % n == 0
            s += "<path d='M%d %.1fh%d' stroke='%s' stroke-width='%s'/>" % (x + 10, Y(u), 12 if big else 7, INK, 2 if big else 1.3)
            if big:
                s += _t(x - 14, Y(u) + 5, ("%d" % u).replace("-", "−"), 13, INK, "end")
    return fig(s, 118 * len(a[4:]) + 6, H + 62, "thermometers from %d to %d degrees showing %s" % (lo, hi, ", ".join(a[4:])), cap)


def dial(a, cap, fig):
    hi, st, n, v = float(a[0]), float(a[1]), int(a[2]), float(a[3]); cx, cy, r = 130, 130, 118
    P = lambda u, q: (cx + q * math.sin(2 * math.pi * u / hi), cy - q * math.cos(2 * math.pi * u / hi))
    s = "<circle cx='%d' cy='%d' r='%d' fill='#eef6f1' stroke='%s' stroke-width='3'/>" % (cx, cy, r, INK)
    for i in range(int(round(hi / st)) * n):
        u = i * st / n; big = i % n == 0; x, y = P(u, r - 2); z, w = P(u, r - (16 if big else 10))
        s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='%s'/>" % (x, y, z, w, INK, 2.5 if big else 1.5)
        if big:
            z, w = P(u, r - 32); s += T(z, w + 5, "%g" % u, 14)
    x, y = P(v, r - 20)
    s += T(cx, cy + 40, a[4], 16) + "<path d='M%d %dL%.1f %.1f' stroke='#c93c37' stroke-width='4' stroke-linecap='round'/><circle cx='%d' cy='%d' r='7' fill='%s'/>" % (cx, cy, x, y, cx, cy, INK)
    return fig(s, 260, 260, "kitchen scales: the needle shows %s %s" % (a[3], a[4]), cap)


def mgrid(a, cap, fig):
    q = 26; s, x, H, ln = "", 8, 0, ""
    for g in a:
        y = 10; w = 0; R = g.split("/"); up = [None, None]
        for r in R:
            if r == "-":
                ln += "<path d='M%d %dh%d' stroke='#c93c37' stroke-width='3' stroke-dasharray='7 5'/>" % (x - 6, y, len(R[0].replace(":", "")) * q + 12); continue
            c = r.replace(":", ""); w = max(w, len(c))
            for i, k in enumerate(c):
                s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#9fb3a8'/>" % (x + i * q, y, q, q, {"#": G, "o": O}.get(k, "#fff"))
            y += q
        if ":" in g:
            m = x + R[0].index(":") * q
            ln += "<path d='M%d 4V%d' stroke='#c93c37' stroke-width='3' stroke-dasharray='7 5'/>" % (m, y + 6)
        H = max(H, y); x += w * q + 34
    return fig(s + ln.replace("stroke='#c93c37' stroke-width='3' stroke-dasharray='7 5'", "stroke='#fff' stroke-width='5'") + ln, x - 26, H + 8, "squares on a grid with a mirror line", cap)


def ptree(a, cap, fig):
    from fractions import Fraction as F
    P = [[b.rsplit(":", 1) for b in g.split()] for g in " ".join(a).split(";")]
    P = [[(n.replace("_", " "), v) for n, v in g] for g in P]
    assert len(P) == len(P[0]) + 1, "ptree: one group of second branches for each first branch"
    s = ""; y = 26; ys = []; lab = lambda v: v
    fv = lambda v: F(v)
    for g in P:
        assert sum(fv(v) for _, v in g) == 1, "ptree: the branches must add up to 1"
    def frac(x, yy, v):
        if "/" not in v:
            return "<rect x='%.1f' y='%.1f' width='34' height='20' fill='#fff'/>" % (x - 17, yy - 10) + T(x, yy + 5, v, 15, O)
        n, d = v.split("/")
        return "<rect x='%.1f' y='%.1f' width='%d' height='36' fill='#fff'/>" % (x - 12, yy - 18, 24) + T(x, yy - 4, n, 15, O) + "<path d='M%.1f %.1fh18' stroke='%s' stroke-width='1.8'/>" % (x - 9, yy, O) + T(x, yy + 14, d, 15, O)
    for (n1, v1), g in zip(P[0], P[1:]):
        E = []
        for n2, v2 in g:
            E.append(y); y += 76
        m = sum(E) / len(E); ys.append(m)
        for e, (n2, v2) in zip(E, g):
            s += "<path d='M176 %.1fL300 %.1f' stroke='%s' stroke-width='2.2'/>" % (m, e, INK)
            s += frac(248, m + (e - m) * .62, v2) + T(316, e + 6, n2, 17)
            r = fv(v1) * fv(v2); d = (int(v1.split("/")[1]) * int(v2.split("/")[1])) if "/" in v1 and "/" in v2 else 0
            s += T(400, e + 6, "%s, %s: " % (n1, n2) + ("%d/%d" % (r * d, d) if d else ("%g" % float(r))), 16, G)
        y += 10
    mid = sum(ys) / len(ys)
    for (n1, v1), m in zip(P[0], ys):
        s = "<path d='M14 %.1fL144 %.1f' stroke='%s' stroke-width='2.2'/>" % (mid, m, INK) + frac(82, mid + (m - mid) * .55, v1) + T(160, m + 6, n1, 17) + s
    return fig(s, 470, y - 48, "probability tree with two stages", cap)


FIG = dict(ptree=ptree, thermo=thermo, dial=dial, mgrid=mgrid, trend=trend, prot=prot, cnet=cnet, mab=mab, aucoins=aucoins, empty=empty, gmap=gmap, spin=spin, bag=bag, scale=scale, tally=tally, picto=picto)

_SP = re.compile(r"(?<![\d.,\u00a0])(?<!\d )(\d{1,3})((?: \d{3})+)(?![\d])")


def join(src):
    """45 307 -> 45307, so that the sums can be checked"""
    j = lambda x: _SP.sub(lambda m: m.group(0).replace(" ", ""), x)
    # in a picture line only the caption is text (!draw 340 150 is a width and a height)
    return "\n".join(l[:l.index("|")] + j(l[l.index("|"):]) if l[:1] == "!" and "|" in l else j(l) for l in src.split("\n"))


def _com(m):
    n = m.group(0).replace(",", "")
    return n if len(n) < 5 else "{:,}".format(int(n)).replace(",", "\u00a0")


def tidy(h, cc=""):
    if cc == "sg":   # Singapore: times with a dot, place value heads T and O, short names on the queue picture
        import re as _re
        def _s(m):
            s = m.group(0)
            if "clocks showing" in s[:400] or "with jumps" in s[:400]: s = _re.sub(r"(?<!\d)(\d{1,2}):([0-5]\d)(?!\d)", r"\1.\2", s)
            if "Written method" in s[:400]: s = _re.sub(r">(tth|th|h|t|u)</text>", lambda k: ">%s</text>" % {"u": "O", "t": "T", "h": "H", "th": "Th", "tth": "TTh"}[k.group(1)], s)
            return _re.sub(r">the (\w+) person in the queue<", r">\1<", s)
        h = _re.sub(r"<svg.*?</svg>", _s, h, flags=_re.S)
    if cc != "sg": h = h.replace(">cuboid</text>", ">rectangular prism</text>").replace("solids: cube, cuboid", "solids: cube, rectangular prism")
    h = re.sub(r"(?<=>)[^<]+", lambda m: _SP.sub(lambda k: k.group(0).replace(" ", "\u00a0"), m.group(0)), h)
    c = re.compile(r"(?<![\d,])\d{1,3}(?:,\d{3})+(?![\d,])")
    h = re.sub(r"(?<=aria-label=')[^']*", lambda m: c.sub(_com, m.group(0)), h)
    return re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + c.sub(_com, m.group(2)), h)
