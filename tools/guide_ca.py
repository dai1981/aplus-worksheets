# -*- coding: utf-8 -*-
"""
Pictures from Ontario classrooms for the guides (used by guide.py):
  !cacoins 5c 10c 25c $1 $2 $20 | c      coins with their real relative sizes, the name under each; $5 $10 $20 $50 $100 are bills
  !rack 5+3 7+4 | c                      rekenrek (math rack): beads pushed to the left on the top + bottom rod, 5 red and 5 white on each rod
  !rods 8 5+3 6+2 | c                    relational rods, trains of the same or different lengths under one another
  !pan 4+3 5+2 = | c                     pan balance with cubes: left, right, which side goes down (L, R or =)
  !cal July_2027 1=Canada_Day 9 | c      a calendar page (Sunday first), marked days, with a name if there is one
Numbers in the Canadian guides are written 4536 and 45 307 (guide_au.join and tidy)."""
import calendar
import math

INK, G, O, R = "#2b2b2b", "#006633", "#d98a1f", "#c93c37"
COIN = {"5c": (21.2, "nickel"), "10c": (18.0, "dime"), "25c": (23.9, "quarter"), "$1": (26.5, "loonie"), "$2": (28.0, "toonie")}
BILL = {"$5": "#bcd3ec", "$10": "#d9c9ec", "$20": "#c5dfc0", "$50": "#f3bfae", "$100": "#ead3b0"}
ROD = {1: "#ffffff", 2: "#e4573d", 3: "#a8d873", 4: "#c58be0", 5: "#f2d34e", 6: "#3f9d58", 7: "#4a4a4a", 8: "#9a6a42", 9: "#6aa7e0", 10: "#f08a24"}


def T(x, y, s, size=16, col=INK, b=True, a="middle"):
    return "<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%s'%s fill='%s'>%s</text>" % (x, y, a, size, " font-weight='700'" if b else "", col, str(s).replace("_", " "))


def cacoins(a, cap, fig):
    s, x, W, y = "", 10, 0, 40
    names = len(a) <= 7 or len(set(a)) == len(a)
    step = 92 if names else 74
    for t in a:
        r = 24 if t in BILL else COIN[t][0] * 1.05
        w = 100 if t in BILL else max(2 * r, 58 if names else 0)
        if x > 10 and x + w > 540:
            W = max(W, x); x = 10; y += step
        cx = x + w / 2
        if t in BILL:
            s += "<rect x='%.1f' y='%.1f' width='100' height='46' rx='4' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y - 23, BILL[t], INK) + T(cx, y + 7, t, 20)
        elif t == "$1":
            P = ["%.1f %.1f" % (cx + r * math.sin(2 * math.pi * i / 11), y - r * math.cos(2 * math.pi * i / 11)) for i in range(11)]
            s += "<path d='M%sZ' fill='#efcf6d' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % ("L".join(P), INK) + T(cx, y + 7, t, 18)
        else:
            s += "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#dfe3e6' stroke='%s' stroke-width='2'/>" % (cx, y, r, INK)
            if t == "$2":
                s += "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#efcf6d' stroke='%s' stroke-width='1.2'/>" % (cx, y, r * .6, INK)
            s += T(cx, y + 6, t.replace("c", "¢"), 16)
        if names and t in COIN:
            s += T(cx, y + 48, COIN[t][1], 15, G)
        x += w + 12
    return fig(s, max(W, x) - 2, y + (56 if names and any(t in COIN for t in a) else 34), "Canadian money: " + ", ".join(t.replace("c", " cents") for t in a), cap)


def rack(a, cap, fig):
    s, x0 = "", 8
    for t in a:
        top, bot = (int(v) for v in (t + "+0").split("+")[:2])
        s += "<path d='M%d 8v92M%d 8v92' stroke='#9a6a42' stroke-width='7' stroke-linecap='round'/>" % (x0, x0 + 262)
        for y, n in ((32, top), (76, bot)):
            s += "<path d='M%d %dh262' stroke='%s' stroke-width='3'/>" % (x0, y, INK)
            for i in range(10):
                x = x0 + 15 + i * 20 if i < n else x0 + 262 - 15 - (9 - i) * 20
                s += "<circle cx='%d' cy='%d' r='9.5' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x, y, "#e4573d" if i < 5 else "#fff", INK)
        s += T(x0 + 131, 124, "%d + %d" % (top, bot) if bot else str(top), 18, G)
        x0 += 296
    return fig(s, x0 - 26, 132, "math rack: " + ", ".join(a), cap)


def rods(a, cap, fig):
    U, s, y, W = 34, "", 6, 0
    for t in a:
        x = 6
        for v in t.split("+"):
            v = int(v)
            s += "<rect x='%d' y='%d' width='%d' height='32' rx='3' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y, v * U, ROD[v], INK) + T(x + v * U / 2, y + 22, v, 17, "#fff" if v in (2, 6, 7, 8) else INK)
            x += v * U
        W = max(W, x); y += 38
    return fig(s, W + 6, y + 2, "relational rods: " + " / ".join(a), cap)


def pan(a, cap, fig):
    l, r, d = a
    t = {"L": 14, "R": -14, "=": 0}[d]
    s = "<path d='M180 34V168M140 170h80' stroke='%s' stroke-width='6' stroke-linecap='round'/>" % INK
    s += "<path d='M70 %dL290 %d' stroke='%s' stroke-width='5' stroke-linecap='round'/><circle cx='180' cy='34' r='6' fill='%s'/>" % (34 + t, 34 - t, INK, O)
    for cx, dy, w in ((70, t, l), (290, -t, r)):
        y = 126 + dy
        s += "<path d='M%d %dL%d %dM%d %dL%d %d' stroke='%s' stroke-width='1.6'/>" % (cx, 34 + dy, cx - 56, y, cx, 34 + dy, cx + 56, y, INK)
        s += "<path d='M%d %dh124q-12 22 -62 22t-62 -22Z' fill='#cfe8d8' stroke='%s' stroke-width='2'/>" % (cx - 62, y, INK)
        V = w.split("+")
        if all(z.isdigit() for z in V) and sum(map(int, V)) > 12:   # big numbers: one box for each part
            bw = min(38, 104 // len(V))
            for i, v in enumerate(V):
                s += "<rect x='%.1f' y='%d' width='%d' height='34' rx='4' fill='#cfe0f5' stroke='%s' stroke-width='1.6'/>" % (cx - bw * len(V) / 2 + i * bw, y - 35, bw, INK) + T(cx - bw * len(V) / 2 + i * bw + bw / 2, y - 12, v, 16)
        elif all(z.isdigit() for z in V):
            C = [c for v, c in zip(w.split("+"), ("#e4573d", "#6aa7e0", "#f2d34e")) for _ in range(int(v))]
            assert len(C) <= 12, "pan: at most 12 cubes on one side"
            for i, c in enumerate(C):
                n = min(4, len(C) - i // 4 * 4)
                s += "<rect x='%.1f' y='%.1f' width='16' height='16' fill='%s' stroke='%s' stroke-width='1.4'/>" % (cx - n * 8 + i % 4 * 16, y - 17 - i // 4 * 16, c, INK)
            s += T(cx, y + 42, w.replace("+", " + "), 18, G)
        else:
            s += T(cx, y - 8, w, 16)
    return fig(s, 360, 190, "pan balance: %s and %s, %s" % (l.replace("_", " "), r.replace("_", " "), {"=": "level", "L": "the left side is lower", "R": "the right side is lower"}[d]), cap)


def cal(a, cap, fig):
    m, y = a[0].split("_"); m = list(calendar.month_name).index(m); y = int(y)
    M = {int(z.split("=")[0]): (z.split("=") + [""])[1] for z in a[1:]}
    s, C, H = "", 62, 40
    s += "<rect x='4' y='4' width='%d' height='34' fill='%s'/>" % (C * 7, G) + T(4 + C * 3.5, 28, "%s %d" % (a[0].split("_")[0], y), 19, "#fff")
    for i, d in enumerate(("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")):
        s += T(4 + C * i + C / 2, 56, d, 15, G)
    rows = calendar.Calendar(6).monthdayscalendar(y, m)
    for j, w in enumerate(rows):
        for i, d in enumerate(w):
            on = d in M and d
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#9bb8a5' stroke-width='1.4'/>" % (4 + C * i, 64 + H * j, C, H, "#ffe1b0" if on else "#fff" if d else "#f1f4f1")
            if d:
                s += T(4 + C * i + C / 2, 64 + H * j + 27, d, 17)
    y1 = 64 + H * len(rows) + 6
    for d, n in M.items():
        if n:
            y1 += 20; s += T(8, y1, "%d: %s" % (d, n), 16, INK, True, "start")
    return fig(s, C * 7 + 8, y1 + 6, "calendar page for " + a[0].replace("_", " "), cap)


FIG = dict(cacoins=cacoins, rack=rack, rods=rods, pan=pan, cal=cal)
