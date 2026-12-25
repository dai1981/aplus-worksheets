# -*- coding: utf-8 -*-
"""
Pictures from Indian classrooms for the guides (used by guide.py):
  !rupees 50n 20n 10 5 2 1 | c            Indian money: n = note, without n = coin (₹1 ₹2 ₹5 ₹10 ₹20)
  !mala 34 / 34 20 | c                    ganitmala: beads in tens (two colours); a second number puts the clip after that bead
  !tilli 34 / 21 | c                      sticks: bundles of ten and loose sticks
  !cheez mango 7 / laddoo 5-2 / kite 3+4 | c    rows of things; - = crossed out, + = a gap between two groups
  !thali laddoo 3x4 | c                   equal groups: 3 thalis with 4 each
  !toran leaf flower leaf flower ? | c    things on a string (patterns)
  !kolam 7 1,4-4,1 4,1-4,4 | c            dot grid 7 x 7 with lines x,y-x,y; first word "4" after the size mirrors every line four ways, "2" left-right
  !lakh 345678 / 12045678 | c             Indian place value chart (crores, lakhs, thousands, ones)
  !sau 15 25 35 | c  hundred square with marked numbers
  !dice 3 5 | c     !chitra ball:6 top:4 | !chitra 5 mango=Rampur:20 mango=Bela:15 | c    picture graph (first number = what one picture stands for)
  things: ball top doll car mango laddoo diya kite brinjal matka flower leaf bead roti banana cat chilli bangle"""
import math
INK, RD, GN, OR = "#2b2b2b", "#c8323c", "#2f8f57", "#e08a1e"


def T(x, y, s, size=16, col=INK):
    return "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='%s' font-weight='700' fill='%s'>%s</text>" % (x, y, size, col, str(s).replace("_", " "))


S = "stroke='%s' stroke-width='1.8' stroke-linejoin='round' stroke-linecap='round'" % INK
PIC = {   # drawn in a box of 40 x 40
 "mango": "<path d='M20 7C30 5 37 14 35 24C33 34 22 38 14 33C5 28 5 17 11 12C14 9 17 8 20 7Z' fill='#f7b733' %s/><path d='M20 7C21 3 27 1 32 3C29 7 25 8 20 7Z' fill='#5aa04a' %s/>" % (S, S),
 "laddoo": "<circle cx='20' cy='21' r='14' fill='#f2a63b' %s/><g fill='#fbd58a'><circle cx='14' cy='17' r='2'/><circle cx='21' cy='13' r='2'/><circle cx='26' cy='20' r='2'/><circle cx='18' cy='24' r='2'/><circle cx='25' cy='28' r='2'/><circle cx='12' cy='25' r='2'/></g>" % S,
 "diya": "<path d='M20 4C25 10 25 15 20 18C15 15 15 10 20 4Z' fill='#ffc93c' stroke='#d9791a' stroke-width='1.6'/><path d='M4 19Q20 26 36 19Q34 35 20 35Q6 35 4 19Z' fill='#c2673a' %s/>" % S,
 "kite": "<path d='M20 3L34 17L20 31L6 17Z' fill='#e2574c' %s/><path d='M20 3V31M6 17Q20 8 34 17' fill='none' %s/><path d='M20 31L15 38H25Z' fill='#f6c431' %s/>" % (S, S, S),
 "brinjal": "<path d='M21 11C32 12 35 24 29 32C23 39 11 37 10 28C9 21 15 19 16 13Z' fill='#6b4aa0' %s/><path d='M13 12Q20 5 27 13Q20 16 13 12ZM20 8V2' fill='#5aa04a' %s/>" % (S, S),
 "matka": "<path d='M13 9H27L25 14Q36 18 35 26Q33 37 20 37Q7 37 5 26Q4 18 15 14Z' fill='#c97a45' %s/><path d='M7 24Q20 29 33 24' fill='none' stroke='#fff' stroke-width='2'/>" % S,
 "flower": "<g fill='#f39a1f' stroke='#b8660c' stroke-width='1.2'>" + "".join("<circle cx='%.1f' cy='%.1f' r='6.5'/>" % (20 + 10 * math.cos(i * math.pi / 4), 20 + 10 * math.sin(i * math.pi / 4)) for i in range(8)) + "</g><circle cx='20' cy='20' r='7' fill='#ffd24a' stroke='#b8660c' stroke-width='1.2'/>",
 "leaf": "<path d='M20 2Q32 20 20 38Q8 20 20 2Z' fill='#5fae57' %s/><path d='M20 6V34' stroke='#fff' stroke-width='1.6'/>" % S,
 "bead": "<circle cx='20' cy='20' r='12' fill='#3b82c4' %s/><circle cx='16' cy='16' r='3' fill='#cfe5f8'/>" % S,
 "roti": "<circle cx='20' cy='20' r='16' fill='#f0d9ac' %s/><g fill='#c79a5b'><circle cx='14' cy='15' r='2.4'/><circle cx='25' cy='17' r='1.8'/><circle cx='19' cy='26' r='2.2'/><circle cx='28' cy='26' r='1.5'/></g>" % S,
 "banana": "<path d='M8 8Q9 30 33 33Q37 30 33 27Q17 24 14 7Q11 4 8 8Z' fill='#f9d648' %s/>" % S,
 "cat": "<path d='M8 16L9 5L16 10H24L31 5L32 16Q35 34 20 35Q5 34 8 16Z' fill='#e8a35c' %s/><circle cx='15' cy='20' r='2' fill='%s'/><circle cx='25' cy='20' r='2' fill='%s'/><path d='M18 25H22L20 27ZM8 25L2 23M8 28L2 29M32 25L38 23M32 28L38 29' fill='#c0504d' stroke='%s' stroke-width='1.2'/>" % (S, INK, INK, INK),
 "chilli": "<path d='M13 9Q26 12 28 36Q8 28 10 11Z' fill='#d9342b' %s/><path d='M9 11Q12 5 16 9M12 8Q12 4 15 2' fill='none' stroke='#3f8a3a' stroke-width='3'/>" % S,
 "ball": "<circle cx='20' cy='20' r='14' fill='#3b82c4' %s/><path d='M6 20Q20 12 34 20M20 6Q12 20 20 34' fill='none' stroke='#fff' stroke-width='3'/><circle cx='20' cy='20' r='14' fill='none' %s/>" % (S, S),
 "top": "<path d='M6 14Q20 4 34 14Q34 24 20 36Q6 24 6 14Z' fill='#d9534f' %s/><path d='M7 18Q20 26 33 18' fill='none' stroke='#f6c431' stroke-width='3.5'/><path d='M20 9V2M20 36V39' %s/>" % (S, S),
 "doll": "<path d='M20 18L31 36H9Z' fill='#d6589b' %s/><circle cx='20' cy='12' r='8' fill='#c98d5e' %s/><path d='M12 12Q12 3 20 3Q28 3 28 12Q20 7 12 12Z' fill='#2b2b2b'/><circle cx='17' cy='13' r='1.2'/><circle cx='23' cy='13' r='1.2'/>" % (S, S),
 "car": "<path d='M3 26V19L9 17L14 9H27L32 17L37 20V26Z' fill='#f0b429' %s/><path d='M13 17L16 12H20V17ZM23 12H26L29 17H23Z' fill='#dff0fa' stroke='#2b2b2b' stroke-width='1.2'/><circle cx='11' cy='28' r='5' fill='#555' %s/><circle cx='29' cy='28' r='5' fill='#555' %s/>" % (S, S, S),
 "bangle": "<circle cx='20' cy='20' r='14' fill='none' stroke='#c2387a' stroke-width='5'/><circle cx='20' cy='20' r='14' fill='none' stroke='#f7c6dd' stroke-width='1.4' stroke-dasharray='3 5'/>"}


def pic(k, x, y, s=1.0):
    return "<g transform='translate(%.1f %.1f) scale(%.3f)'>%s</g>" % (x - 20 * s, y - 20 * s, s, PIC[k])


COIN = {"1": (22, "#dfe4e7"), "2": (25, "#dfe4e7"), "5": (23, "#e3c777"), "10": (27, "#e3c777"), "20": (27, "#dcc98a")}
NOTE = {"10": "#d8b48f", "20": "#d6e59a", "50": "#a9dff0", "100": "#cdbfe6", "200": "#f7d774", "500": "#cfd3cf"}


def rupees(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t.endswith("n"); v = t.rstrip("n"); w = 104 if n else 2 * COIN[v][0]
        if x > 6 and x + w > 480: W = max(W, x); x = 6; y += 66
        if n: s += "<rect x='%.1f' y='%d' width='104' height='50' rx='4' fill='%s' stroke='%s' stroke-width='2'/><circle cx='%.1f' cy='%d' r='14' fill='#fff' fill-opacity='.6'/>" % (x, y - 25, NOTE[v], INK, x + 82, y) + T(x + 36, y + 7, "₹" + v, 20)
        else:
            r, c = COIN[v]; s += "<circle cx='%.1f' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, c, INK) + T(x + r, y + 6, "₹" + v, 16)
        x += w + 10
    return fig(s, int(max(W, x)), y + 34, "Indian money: " + ", ".join("₹%s %s" % (t.rstrip("n"), "note" if t.endswith("n") else "coin") for t in a), cap)


def mala(a, cap, fig):
    s, y, W = "", 22, 0
    for g in " ".join(a).split(" / "):
        v = [int(z) for z in g.split()]; n = v[0]; clip = v[1] if len(v) > 1 else None
        for r in range(-(-n // 20)):
            m = min(20, n - 20 * r); x1 = 16 + m * 18 + (6 if m > 10 else 0)
            s += "<path d='M6 %dH%d' stroke='%s' stroke-width='2'/>" % (y, x1 + 2, INK)
            for i in range(m):
                k = 20 * r + i; x = 22 + i * 18 + (6 if i > 9 else 0)
                s += "<circle cx='%d' cy='%d' r='8' fill='%s' stroke='%s' stroke-width='1.3'/>" % (x, y, "#e2574c" if k // 10 % 2 == 0 else "#f3cf57", INK)
                if clip == k + 1: s += "<path d='M%d %dV%d' stroke='%s' stroke-width='4'/>" % (x + 9, y - 15, y + 15, "#1d5fa8") + T(x + 9, y + 29, clip, 15, "#1d5fa8")
            W = max(W, x1 + 14); y += 34 + (14 if clip and 20 * r < clip <= 20 * r + m else 0)
        y += 6
    return fig(s, W, y - 14, "Ganitmala, beads in tens: " + " ".join(a), cap)


def tilli(a, cap, fig):
    s, y, W = "", 6, 0; P = " ".join(a).split(" / ")
    for p in P:
        n = int(p); x = 8
        for t in range(n // 10):
            for i in range(10): s += "<rect x='%.1f' y='%d' width='5' height='72' rx='2' fill='#d9a869' stroke='#7a5227' stroke-width='1'/>" % (x + i * 4, y + (i * 7) % 5)
            s += "<rect x='%.1f' y='%d' width='45' height='8' rx='4' fill='#2f8f57' stroke='%s' stroke-width='1.2'/>" % (x - 2, y + 34, INK); x += 54
        x += 8
        for i in range(n % 10): s += "<rect x='%.1f' y='%d' width='6' height='72' rx='2.5' fill='#d9a869' stroke='#7a5227' stroke-width='1.2'/>" % (x + i * 13, y + (i * 3) % 5)
        W = max(W, x + (n % 10) * 13 + 6); y += 90
    return fig(s, int(W), y - 6, "Sticks in bundles of ten and loose sticks: " + ", ".join(P), cap)


def cheez(a, cap, fig):
    s, y, W, lab = "", 24, 0, []
    for g in " ".join(a).split(" / "):
        k, z = g.split(); cr = 0; gap = None
        if "-" in z: n, cr = map(int, z.split("-"))
        elif z.count("+") > 1: gap = [sum(map(int, z.split("+")[:i])) for i in range(1, z.count("+") + 1)]; n = sum(map(int, z.split("+")))
        elif "+" in z: p, q = map(int, z.split("+")); n, gap = p + q, p
        else: n = int(z)
        x = 24; x0 = 24; row = 0
        for i in range(n):
            if isinstance(gap, list):
                if i in gap: x, y = (x0, y + 42) if x > 440 else (x + 26, y)
            elif gap is not None and i == gap: x += 26
            elif i and i % 10 == 0: y += 42; x = x0
            s += pic(k, x, y, .92)
            if i >= n - cr: s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='4' stroke-linecap='round'/>" % (x - 15, y + 15, x + 15, y - 15, RD)
            W = max(W, x + 24); x += 42
        lab.append("%d x %s%s" % (n, k, ", %d crossed out" % cr if cr else "")); y += 46
    return fig(s, int(W), y - 22, "; ".join(lab), cap)


def thali(a, cap, fig):
    k = a[0]; g, n = map(int, a[1].split("x")); s = ""; per = 3 if g < 7 else 4; R = 46
    for i in range(g):
        cx = 52 + (i % per) * 104; cy = 52 + (i // per) * 104
        s += "<circle cx='%d' cy='%d' r='%d' fill='#eef1f3' stroke='%s' stroke-width='2'/><circle cx='%d' cy='%d' r='%d' fill='none' stroke='#b9c1c6' stroke-width='1.5'/>" % (cx, cy, R, INK, cx, cy, R - 6)
        r = 0 if n == 1 else (13 if n == 2 else 19 if n < 5 else 23)
        for j in range(n):
            m = n - 1 if n > 5 else n
            if n > 5 and j == n - 1: px, py = cx, cy
            else: t = 2 * math.pi * j / m - math.pi / 2 + (math.pi / 2 if n == 2 else 0); px, py = cx + r * math.cos(t), cy + r * math.sin(t)
            s += pic(k, px, py, .62 if n < 5 else .5)
    return fig(s, min(g, per) * 104, (g + per - 1) // per * 104, "%d plates with %d %ss each" % (g, n, k), cap)


def toran(a, cap, fig):
    n = len(a); W = max(60, n * 44 + 12)
    s = "<path d='M0 10Q%d 22 %d 10' fill='none' stroke='#b3262b' stroke-width='3'/>" % (W / 2, W)
    for i, k in enumerate(a):
        x = 28 + i * 44; t = x / W; yy = 10 + 24 * t * (1 - t)
        s += "<path d='M%d %.1fV%.1f' stroke='%s' stroke-width='1.5'/>" % (x, yy, yy + 10, INK)
        s += "<rect x='%d' y='%.1f' width='36' height='36' rx='8' fill='#fff' stroke='%s' stroke-width='2.4' stroke-dasharray='5 4'/>" % (x - 18, yy + 11, RD) + T(x, yy + 36, "?", 22, RD) if k == "?" else pic(k, x, yy + 28, .9)
    return fig(s, W, 66, "Toran: " + ", ".join("what comes here?" if k == "?" else k for k in a), cap)


def kolam(a, cap, fig):
    n = int(a[0]); sym = a[1] if a[1:] and a[1] in "24" else "1"; L = a[2 if sym != "1" else 1:]; u = 30; p = lambda x, y: (x * u - 12, y * u - 12)
    s = ""; done = set()
    for z in L:
        q = [tuple(float(v) for v in e.split(",")) for e in z.split("-")]
        for fx in ((0, 1) if sym in "24" else (0,)):
            for fy in ((0, 1) if sym == "4" else (0,)):
                r = [(n + 1 - x if fx else x, n + 1 - y if fy else y) for x, y in q]; k = tuple(sorted(r))
                if k in done: continue
                done.add(k); s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='3.4' stroke-linecap='round'/>" % (*p(*r[0]), *p(*r[-1]), "#b3262b")
    for i in range(1, n + 1):
        for j in range(1, n + 1): s += "<circle cx='%.1f' cy='%.1f' r='3.6' fill='%s'/>" % (*p(i, j), INK)
    return fig(s, n * u + 6, n * u + 6, "Kolam on a grid of %d by %d dots" % (n, n), cap)


def comma(v):
    t = str(v); h, r = t[:-3], t[-3:]; o = []
    while len(h) > 2: o.insert(0, h[-2:]); h = h[:-2]
    if h: o.insert(0, h)
    return ",".join(o + [r]) if o else r


def lakh(a, cap, fig):
    V = [z.replace(",", "") for z in " ".join(a).split(" / ")]; m = max(len(v) for v in V)
    H = [("Crores", ["TC", "C"], "#f6d9d5"), ("Lakhs", ["TL", "L"], "#fdeccb"), ("Thousands", ["TTh", "Th"], "#d8e8f6"), ("Ones", ["H", "T", "O"], "#dcefe0")]
    H = [h for h, k in zip(H, (7, 5, 3, 0)) if m > k]; w = 46; s = ""; x = 2; N = sum(len(h[1]) for h in H)
    for name, cols, c in H:
        s += "<rect x='%d' y='2' width='%d' height='26' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x, w * len(cols), c, INK) + T(x + w * len(cols) / 2, 20, name, 14)
        for i, k in enumerate(cols):
            s += "<rect x='%d' y='28' width='%d' height='26' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x + i * w, w, c, INK) + T(x + i * w + w / 2, 46, k, 14)
        x += w * len(cols)
    y = 54
    for v in V:
        d = v.rjust(N)
        for i, ch in enumerate(d): s += "<rect x='%d' y='%d' width='%d' height='34' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (2 + i * w, y, w, INK) + (T(2 + i * w + w / 2, y + 24, ch, 20) if ch != " " else "")
        y += 34
    return fig(s, N * w + 4, y + 2, "Place value chart: " + "; ".join(comma(v) for v in V), cap)


def dice(a, cap, fig):
    P = {1: ["11"], 2: ["00", "22"], 3: ["00", "11", "22"], 4: ["00", "02", "20", "22"], 5: ["00", "02", "11", "20", "22"], 6: ["00", "01", "02", "20", "21", "22"]}
    s = ""
    for i, v in enumerate(a):
        x = 4 + i * 78; s += "<rect x='%d' y='4' width='64' height='64' rx='12' fill='#fff' stroke='%s' stroke-width='2.4'/>" % (x, INK)
        for q in P[int(v)]: s += "<circle cx='%d' cy='%d' r='6' fill='%s'/>" % (x + 14 + 18 * int(q[0]), 18 + 18 * int(q[1]), INK)
    return fig(s, len(a) * 78, 72, "Dice: " + ", ".join(a), cap)


def sau(a, cap, fig):
    on = {int(v) for v in a}; s = ""
    for n in range(1, 101):
        x, y = (n - 1) % 10 * 32 + 2, (n - 1) // 10 * 28 + 2
        s += "<rect x='%d' y='%d' width='32' height='28' fill='%s' stroke='#9bb0a3'/><text x='%d' y='%d' font-size='14' font-weight='%d' text-anchor='middle' fill='%s'>%d</text>" % (x, y, "#f6c26b" if n in on else "#fff", x + 16, y + 19, 800 if n in on else 500, INK, n)
    return fig(s, 324, 284, "Hundred square, marked: " + ", ".join(a), cap)


def chitra(a, cap, fig):
    key = 1
    if a[0].isdigit(): key = int(a[0]); a = a[1:]
    s, y, W = "", 6, 0
    for t in a:
        n, v = t.rsplit(":", 1); k, lab = n.split("=") if "=" in n else (n, n + "s"); q = float(v) / key
        s += "<text x='8' y='%d' font-size='15' font-weight='700' fill='%s'>%s</text><path d='M4 %dH470' stroke='#c9d2cc' stroke-width='1.2'/>" % (y + 26, INK, lab.replace("_", " "), y + 42)
        for i in range(int(q)): s += pic(k, 122 + i * 40, y + 20, .86)
        if q % 1: s += "<svg x='%.1f' y='%.1f' width='17.2' height='34.4' viewBox='0 0 20 40'>%s</svg>" % (122 + int(q) * 40 - 17.2, y + 2.8, PIC[k])
        W = max(W, 122 + math.ceil(q) * 40); y += 44
    if key > 1: s += "<text x='8' y='%d' font-size='14' font-weight='700' fill='#006633'>1 picture = %d</text>" % (y + 18, key); y += 24
    return fig(s.replace("H470", "H%d" % W), W + 4, y + 4, "Picture graph: " + ", ".join(a), cap)


FIG = {"dice": dice, "sau": sau, "chitra": chitra, "rupees": rupees, "mala": mala, "tilli": tilli, "cheez": cheez, "thali": thali, "toran": toran, "kolam": kolam, "lakh": lakh}
