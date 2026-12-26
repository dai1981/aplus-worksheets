# -*- coding: utf-8 -*-
"""
Pictures from South African classrooms for the guides (used by guide.py). In za/ write 1 000 and 45 307 (space from 4 digits), decimals 2,5 and R12,50, points (3; 4):
  !rand 50n 20n 5 2 1 50c 10c | c          South African money: n = note (10 20 50 100 200), c = cents (10 20 50), else a rand coin (1 2 5)
  !flard 345 / 207 | c                     Flard cards: the cards next to each other and the same cards stacked on top of each other
  !io 3 5 8 ; ×4 ; +2 ; 14 22 34 | c       flow diagram: inputs ; rule(s) ; outputs (? = a box to fill in)
  !barg 10 walk:35 taxi:20 | c           bar graph, the first number is the step of the scale
  !ry goat 7 / hen 5-2 / hut 3+4 | c       rows of things; - = crossed out, + = a gap between the groups
  !kraal goat 3x4 | c                      equal groups: 3 kraals with 4 goats each
  !ubu r w b r w b ? | c                   a string of beads (r red, w white, b blue, y yellow, g green, k black, o orange, p pink), ? = which bead?
  !taxi 9/15 | c   !taxi 10+5 | c          seats of a minibus taxi: 9 of 15 taken, or 10 and 5 in two colours
  !frame 34 / 60 | c                       counting frame: 10 rods with 10 beads, 34 beads pushed to the left
  !pict 2 goat=Mon:6 goat=Tue:3 | c        pictograph (first number = what one picture stands for; without it 1)
  things: goat hen egg naartjie ball taxi pot hut mealie cup sock button protea shoe loaf star tree child"""
import math, re
INK, RD, GN, BL, YL = "#2b2b2b", "#c8323c", "#2f8f57", "#2f74b8", "#f0b02e"
S = "stroke='%s' stroke-width='1.8' stroke-linejoin='round' stroke-linecap='round'" % INK


def T(x, y, s, size=16, col=INK):
    return "<text x='%.1f' y='%.1f' text-anchor='middle' font-size='%s' font-weight='700' fill='%s'>%s</text>" % (x, y, size, col, s)


PIC = {   # 40 x 40
 "goat": "<ellipse cx='18' cy='22' rx='13' ry='8' fill='#f7f3ea' {s}/><ellipse cx='32' cy='14' rx='6' ry='5' fill='#f7f3ea' {s}/><path d='M31 9Q30 3 26 3M34 9Q35 4 32 2M29 13Q25 12 24 15' fill='none' {s}/><path d='M9 28V37M14 30V37M23 30V37M27 28V37M5 20L2 16' fill='none' {s}/><circle cx='34' cy='13' r='1.2'/>",
 "hen": "<path d='M4 14Q4 30 18 31Q31 31 32 18L30 10Q24 9 23 16Q14 20 4 14Z' fill='#b9653a' {s}/><path d='M24 10Q23 4 27 6Q28 2 31 5L32 10Z' fill='#c8323c'/><circle cx='28' cy='11' r='4.6' fill='#b9653a' {s}/><path d='M32 10L38 12L32 14Z' fill='#e79a2b'/><circle cx='29' cy='10' r='1.1'/><path d='M15 31V38M21 31V38' stroke='#e79a2b' stroke-width='2.4'/>",
 "egg": "<path d='M20 4C28 4 33 17 33 24A13 13 0 0 1 7 24C7 17 12 4 20 4Z' fill='#f3dfc4' {s}/>",
 "naartjie": "<circle cx='20' cy='22' r='14' fill='#f2902e' {s}/><path d='M20 9Q24 3 31 5Q28 11 20 9Z' fill='#4f9d4a' {s}/><g fill='#c96f16'><circle cx='14' cy='20' r='1.2'/><circle cx='20' cy='26' r='1.2'/><circle cx='26' cy='20' r='1.2'/><circle cx='15' cy='29' r='1.2'/></g>",
 "ball": "<circle cx='20' cy='20' r='15' fill='#fff' {s}/><path d='M20 13L27 18L24 26H16L13 18Z' fill='#2b2b2b'/><path d='M20 13V5M27 18L34 15M24 26L29 32M16 26L11 32M13 18L6 15' {s}/>",
 "taxi": "<path d='M2 28V14Q2 9 7 9H29L38 19V28Z' fill='#fff' {s}/><path d='M2 19H38V23H2Z' fill='#f0b02e'/><path d='M6 12H14V18H6ZM17 12H25V18H17ZM28 12L34 18H28Z' fill='#cfe5f3' stroke='#2b2b2b' stroke-width='1.2'/><circle cx='11' cy='29' r='5' fill='#555' {s}/><circle cx='30' cy='29' r='5' fill='#555' {s}/>",
 "pot": "<path d='M9 14Q3 30 12 33H28Q37 30 31 14Z' fill='#4a4a4a' {s}/><ellipse cx='20' cy='13' rx='13' ry='4' fill='#6c6c6c' {s}/><path d='M12 33L9 38M28 33L31 38M20 33V38M17 9Q20 5 23 9' fill='none' {s}/>",
 "hut": "<rect x='8' y='19' width='24' height='17' fill='#f3e0bd' {s}/><path d='M2 20L20 4L38 20Z' fill='#c79c4c' {s}/><rect x='16' y='25' width='8' height='11' fill='#7a4a24' {s}/>",
 "mealie": "<path d='M20 3Q29 8 28 22Q27 34 20 36Q13 34 12 22Q11 8 20 3Z' fill='#f7d64a' {s}/><path d='M15 10H25M13 16H27M13 22H27M20 4V24M16 8V24M24 8V24' stroke='#c79a1e' stroke-width='1.2'/><path d='M8 18Q9 34 20 38Q31 34 32 18Q26 22 20 38Q14 22 8 18Z' fill='#6bb05a' {s}/>",
 "cup": "<path d='M7 9H29L26 34H10Z' fill='#62a7d9' {s}/><path d='M28 14Q37 14 35 21Q33 27 27 26' fill='none' stroke='#2b2b2b' stroke-width='3'/>",
 "sock": "<path d='M12 3H25V20L35 27Q38 36 29 36Q22 36 12 26Z' fill='#d95757' {s}/><path d='M12 9H25M12 14H25' stroke='#fff' stroke-width='2.6'/>",
 "button": "<circle cx='20' cy='20' r='14' fill='#8f6cc0' {s}/><circle cx='20' cy='20' r='10' fill='none' stroke='#fff' stroke-width='1.3'/><g fill='#fff'><circle cx='16' cy='16' r='2'/><circle cx='24' cy='16' r='2'/><circle cx='16' cy='24' r='2'/><circle cx='24' cy='24' r='2'/></g>",
 "shoe": "<path d='M4 30V14H15Q17 22 27 23Q37 24 37 30Z' fill='#3b3b3b' {s}/><path d='M3 30H37V34H3Z' fill='#d8c6a5' {s}/><path d='M15 17L20 15M17 20L22 18' stroke='#fff' stroke-width='1.8'/>",
 "loaf": "<path d='M5 18Q3 9 12 9H28Q37 9 35 18V32H5Z' fill='#d79a55' {s}/><path d='M12 13V28M20 13V28M28 13V28' stroke='#8a5626' stroke-width='1.6'/>",
 "star": "<path d='M20 3L25 15L38 16L28 24L31 37L20 30L9 37L12 24L2 16L15 15Z' fill='#f7cb3b' {s}/>",
 "tree": "<path d='M17 38L18 22L10 16M20 24L29 15M22 38L21 22' fill='none' stroke='#7a4a24' stroke-width='3.4' stroke-linecap='round'/><path d='M3 14Q6 5 20 5Q34 5 37 14Q28 18 20 16Q10 19 3 14Z' fill='#5f9e4c' {s}/>",
 "child": "<path d='M9 38Q8 23 20 23Q32 23 31 38Z' fill='#3f86c6' {s}/><circle cx='20' cy='14' r='9' fill='#8a5836' {s}/><path d='M11 13Q11 4 20 4Q29 4 29 13Q20 8 11 13Z' fill='#1f1a18'/><circle cx='17' cy='15' r='1.2'/><circle cx='23' cy='15' r='1.2'/><path d='M17 19Q20 21 23 19' fill='none' stroke='#2b2b2b' stroke-width='1.3'/>",
 "protea": "<path d='M20 38V28' stroke='#4f8f45' stroke-width='3.4'/><path d='M5 14L13 30H27L35 14L28 19L27 7L20 17L13 7L12 19Z' fill='#e06a94' {s}/><path d='M13 30Q12 18 20 14Q28 18 27 30Z' fill='#f9d7e2' {s}/>",
}
PIC = {k: v.replace("{s}", S) for k, v in PIC.items()}
def pic(k, x, y, s=1.0): return "<g transform='translate(%.1f %.1f) scale(%.3f)'>%s</g>" % (x - 20 * s, y - 20 * s, s, PIC[k])
def pl(k, n): return "%d %s" % (n, k if n == 1 else {"loaf": "loaves", "child": "children"}.get(k, k + "s"))


COIN = {"10c": (19, "#cf9468"), "20c": (21, "#cf9468"), "50c": (24, "#cf9468"), "1": (22, "#dfe4e7"), "2": (25, "#dfe4e7"), "5": (28, "#e3c777")}
NOTE = {"10": "#b9dcbf", "20": "#dcc3a4", "50": "#efb3b0", "100": "#b9cfe8", "200": "#f3cf9b"}


def rand(a, cap, fig):
    s, x, W, y = "", 6, 0, 34
    for t in a:
        n = t.endswith("n"); v = t.rstrip("n"); w = 104 if n else 2 * COIN[v][0]
        if x > 6 and x + w > 480: W = max(W, x); x = 6; y += 66
        if n: s += "<rect x='%.1f' y='%d' width='104' height='52' rx='5' fill='%s' stroke='%s' stroke-width='2'/><rect x='%.1f' y='%d' width='94' height='42' rx='3' fill='none' stroke='#fff' stroke-width='2' stroke-opacity='.8'/>" % (x, y - 26, NOTE[v], INK, x + 5, y - 21) + T(x + 52, y + 8, "R" + v, 23)
        else: r, c = COIN[v]; s += "<circle cx='%.1f' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='2'/><circle cx='%.1f' cy='%d' r='%d' fill='none' stroke='#fff' stroke-width='1.2'/>" % (x + r, y, r, c, INK, x + r, y, r - 4) + T(x + r, y + 5.5, v if "c" in v else "R" + v, 14 if "c" in v else 17)
        x += w + 9
    return fig(s, int(max(W, x)), y + 34, "South African money: " + ", ".join((t if "c" in t else "R" + t.rstrip("n")) + (" note" if t.endswith("n") else " coin") for t in a), cap)


def sp(n): return "{:,}".format(int(n)).replace(",", "\u00a0")


def flard(a, cap, fig):
    P = " ".join(a).split(" / "); C = ["#fff3c9", "#cfe6f7", "#d9efd6", "#f7d6d6"]; s, y, W, w, h = "", 4, 0, 34, 46
    for p in P:
        d = str(int(p)); n = len(d); x = 4
        for i, c in enumerate(d):
            if c == "0" and n > 1: continue
            k = n - i; s += "<path d='M%d %dh%dl9 %dl-9 %dh-%dz' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y, k * w, h // 2, h // 2, k * w, C[k - 1], INK) + "".join(T(x + (j + .5) * w, y + 32, q, 25) for j, q in enumerate(c + "0" * (k - 1))); x += k * w + 18
        s += T(x + 8, y + 32, "→", 26, GN); x += 28
        for i, c in enumerate(d):
            if c == "0" and i: continue
            k = n - i; s += "<path d='M%d %dh%dl9 %dl-9 %dh-%dz' fill='%s' stroke='%s' stroke-width='2'/>" % (x + i * w, y, k * w, h // 2, h // 2, k * w, C[k - 1], INK) + "".join(T(x + (i + j + .5) * w, y + 32, q, 25) for j, q in enumerate(c + "0" * (k - 1)))
        W = max(W, x + n * w + 13); y += h + 14
    return fig(s, W, y - 8, "Flard cards for " + " and ".join(sp(p) for p in P), cap)


def io(a, cap, fig):
    P = [z.split() for z in " ".join(a).split(";")]; I, O, R = P[0], P[-1], [" ".join(z) for z in P[1:-1]]; n = len(I); H = max(n * 38, 70); s = ""
    L = lambda z: max(44, 12 + 10 * max(len(q) for q in z)); wi, wo = L(I), L(O); rw = [max(60, 16 + 12 * len(r)) for r in R]; x = 4 + wi + 46; my = 4 + H / 2.0; Y = lambda i: 4 + (H - n * 38) / 2.0 + 38 * i + 19
    B = lambda x, y, w, t: "<rect x='%.1f' y='%.1f' width='%.1f' height='30' rx='5' fill='%s' stroke='%s' stroke-width='2'%s/>" % (x, y - 15, w, "#fff", RD if t == "?" else INK, " stroke-dasharray='5 4'" if t == "?" else "") + T(x + w / 2, y + 6, t.replace("_", "\u00a0"), 17, RD if t == "?" else INK)
    s += "".join("<path d='M%.1f %.1fL%.1f %.1f' stroke='#8a9a90' stroke-width='2'/>" % (4 + wi, Y(i), x, my) + B(4, Y(i), wi, t) for i, t in enumerate(I))
    for j, r in enumerate(R):
        s += "<rect x='%.1f' y='%.1f' width='%d' height='44' rx='10' fill='#fdeccb' stroke='%s' stroke-width='2.4'/>" % (x, my - 22, rw[j], INK) + T(x + rw[j] / 2.0, my + 7, r, 20, "#8a4500"); x += rw[j]
        if j < len(R) - 1: s += "<path d='M%.1f %.1fh20m-7 -6l7 6l-7 6' fill='none' stroke='%s' stroke-width='2.4'/>" % (x + 3, my, INK); x += 28
    s += "".join("<path d='M%.1f %.1fL%.1f %.1f' stroke='#8a9a90' stroke-width='2'/>" % (x, my, x + 46, Y(i)) + B(x + 46, Y(i), wo, t) for i, t in enumerate(O))
    return fig(s, int(x + 50 + wo), int(H + 8), "Flow diagram: inputs %s; rule %s; outputs %s" % (", ".join(I), " then ".join(R), ", ".join(O)), cap)


def ry(a, cap, fig):
    s, y, W, lab = "", 24, 0, []
    for g in " ".join(a).split(" / "):
        k, z = g.split(); cr = 0; gap = []
        if "-" in z: n, cr = map(int, z.split("-"))
        else: v = [int(q) for q in z.split("+")]; n = sum(v); gap = [sum(v[:i]) for i in range(1, len(v))]
        x = 24; c = 0
        for i in range(n):
            if i in gap:
                x += 24; m = ([q for q in gap if q > i] or [n])[0] - i
                if x + 42 * (m - 1) > 480: y += 44; x = 24; c = 0
            elif c == 10: y += 44; x = 24; c = 0
            if x > 480: y += 44; x = 24; c = 0
            s += pic(k, x, y, .92); c += 1
            if i >= n - cr: s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='4' stroke-linecap='round'/>" % (x - 15, y + 15, x + 15, y - 15, RD)
            W = max(W, x + 24); x += 42
        lab.append(pl(k, n) + (", %d crossed out" % cr if cr else "")); y += 48
    return fig(s, int(W), y - 24, "; ".join(lab), cap)


def kraal(a, cap, fig):
    k = a[0]; g, n = map(int, a[1].split("x")); s = ""; per = 3 if g < 7 else 4; w = 124
    for i in range(g):
        cx = 62 + (i % per) * w; cy = 60 + (i // per) * w
        s += "<circle cx='%d' cy='%d' r='52' fill='#ecd9ab' stroke='#8a5a32' stroke-width='6' stroke-dasharray='9 5'/>" % (cx, cy)
        cols = 1 if n == 1 else 2 if n < 5 else 3; rows = -(-n // cols); z = .82 if n < 5 else .66 if n < 7 else .56; st = 40 * z + 2
        for j in range(n):
            r, c = divmod(j, cols); m = cols if r < rows - 1 or n % cols == 0 else n % cols
            s += pic(k, cx + (c - (m - 1) / 2.0) * st, cy + (r - (rows - 1) / 2.0) * st, z)
    return fig(s, min(g, per) * w, (g + per - 1) // per * w - 4, "%d kraals with %s in each" % (g, pl(k, n)), cap)


BEAD = {"r": ("#d23b3b", "red"), "w": ("#ffffff", "white"), "b": ("#2f74b8", "blue"), "y": ("#f4c430", "yellow"), "g": ("#3d9a55", "green"), "k": ("#2b2b2b", "black"), "o": ("#ef8a2c", "orange"), "p": ("#e77aa5", "pink")}
def ubu(a, cap, fig):
    s = "<path d='M2 24H%d' stroke='%s' stroke-width='2.4'/>" % (len(a) * 34 + 14, INK)
    for i, k in enumerate(a):
        x = 25 + i * 34
        s += "<circle cx='%d' cy='24' r='15' fill='#fff' stroke='%s' stroke-width='2.4' stroke-dasharray='5 4'/>" % (x, RD) + T(x, 31, "?", 20, RD) if k == "?" else "<ellipse cx='%d' cy='24' rx='15' ry='14' fill='%s' stroke='%s' stroke-width='2'/>" % (x, BEAD[k][0], INK) + ("<ellipse cx='%d' cy='18' rx='4' ry='2.6' fill='#fff' fill-opacity='.7'/>" % (x - 5) if k != "w" else "")
    return fig(s, len(a) * 34 + 16, 48, "A string of beads: " + ", ".join("which bead?" if k == "?" else BEAD[k][1] for k in a), cap)


def taxi(a, cap, fig):
    z = a[0]; two = "+" in z; p, q = map(int, re.split(r"[+/]", z)); n = p + q if two else q
    rows = -(-n // 5); s = "<path d='M6 %d V20 Q6 6 20 6 H214 Q236 6 236 28 V%d Z' fill='#fff' stroke='%s' stroke-width='3'/><path d='M7.5 %dH234.5V%dH7.5Z' fill='%s'/>" % (rows * 40 + 40, rows * 40 + 40, INK, rows * 40 + 18, rows * 40 + 28, YL)
    for i in range(n):
        x, y = 22 + i % 5 * 41, 16 + i // 5 * 40
        on = i < p; c = "#3f86c6" if on else "#e58a3a" if two else "#f1f1ee"
        s += "<rect x='%d' y='%d' width='34' height='34' rx='8' fill='%s' stroke='%s' stroke-width='1.8'/>" % (x, y, c, INK)
        if on or two: s += "<circle cx='%d' cy='%d' r='7' fill='#8a5836' stroke='%s' stroke-width='1.3'/><path d='M%d %dq9 -12 18 0z' fill='#fff' stroke='%s' stroke-width='1.3'/>" % (x + 17, y + 12, INK, x + 8, y + 30, INK)
    y = rows * 40 + 40; s += "".join("<circle cx='%d' cy='%d' r='13' fill='#555' stroke='%s' stroke-width='3'/>" % (x, y, INK) for x in (54, 190))
    return fig(s, 242, y + 18, "Minibus taxi with %d seats, %s" % (n, "%d and %d" % (p, q) if two else "%d taken" % p), cap)


def frame(a, cap, fig):
    s, x0 = "", 0; P = " ".join(a).split(" / ")
    for p in P:
        n = int(p); s += "<rect x='%d' y='3' width='292' height='206' rx='8' fill='#fdf7ea' stroke='#8a5a32' stroke-width='6'/>" % (x0 + 3)
        for r in range(10):
            y = 17 + r * 19.8; m = max(0, min(10, n - 10 * r)); s += "<path d='M%d %.1fH%d' stroke='#777' stroke-width='2'/>" % (x0 + 6, y, x0 + 292)
            s += "".join("<ellipse cx='%.1f' cy='%.1f' rx='8.6' ry='8.4' fill='%s' stroke='%s' stroke-width='1.2'/>" % (x0 + (17 + 17.5 * i if i < m else 281 - 17.5 * (9 - i)), y, ("#d23b3b" if i < 5 else "#f4c430"), INK) for i in range(10))
        x0 += 312
    return fig(s, x0 - 14, 212, "Counting frame, pushed to the left: " + ", ".join(P), cap)


def pict(a, cap, fig):
    key = 1
    if a[0].isdigit(): key = int(a[0]); a = a[1:]
    s, y, W = "", 6, 0
    for t in a:
        n, v = t.rsplit(":", 1); k, lab = n.split("="); q = float(v) / key; s += "<text x='4' y='%d' font-size='15' font-weight='700' fill='%s'>%s</text>" % (y + 25, INK, lab.replace("_", " ")) + "<path d='M96 %dV%d' stroke='%s' stroke-width='2.4'/>" % (y - 6, y + 40, INK)
        for i in range(math.ceil(q)):
            x = 120 + 38 * i; f = q - i
            s += pic(k, x, y + 18, .82) if f >= 1 else "<svg x='%d' y='%d' width='%.1f' height='34' viewBox='0 0 %.1f 40'>%s</svg>" % (x - 16, y + 1, 34 * f, 40 * f, PIC[k])
            W = max(W, x + 24)
        y += 44
    return fig(s, max(W, 230), y, "Pictograph: " + ", ".join(t.rsplit(":", 1)[0].split("=")[1].replace("_", " ") + " " + t.rsplit(":", 1)[1] for t in a), cap)


def barg(a, cap, fig):
    st = float(a[0].replace(",", ".")); V = [q.rsplit(":", 1) for q in a[1:]]; V = [(k.replace("_", " "), float(v.replace(",", "."))) for k, v in V]
    n = int(-(-max(v for _, v in V) // st)); H = 150.0; w = min(64, 330 / len(V)); W = 52 + w * len(V) + 8; s = ""
    for i in range(n + 1):
        y = 160 - H * i / n; s += "<path d='M46 %.1fH%.1f' stroke='#d5d5d5' stroke-width='1'/>" % (y, W) + T(38, y + 5, (("%g" % (st * i)).replace(".", ",") if "," in a[0] else "%g" % (st * i)), 13, INK).replace("text-anchor='middle'", "text-anchor='end'")
    for i, (k, v) in enumerate(V):
        h = H * v / (st * n); x = 52 + i * w; s += "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='#7fb99a' stroke='%s' stroke-width='1.6'/>" % (x + w * .16, 160 - h, w * .68, h, INK) + T(x + w / 2, 178, k, 13, INK)
    s += "<path d='M46 6V160H%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (W, INK)
    return fig(s, int(W + 6), 186, "Bar graph: " + "; ".join("%s %g" % x for x in V), cap)


FIG = {"barg": barg, "rand": rand, "flard": flard, "io": io, "ry": ry, "kraal": kraal, "ubu": ubu, "taxi": taxi, "frame": frame, "pict": pict}
_G = re.compile(r"(?<![\d,.])\d{1,3}(?: \d{3})+(?![\d])")


def join(src):
    """45 307 -> 45307 and 2,5 -> 2.5 (points use ; so a comma between digits is always a decimal comma), so that the sums can be checked"""
    j = lambda x: re.sub(r"(?<=\d),(?=\d)", ".", _G.sub(lambda m: m.group(0).replace(" ", ""), x))
    return re.sub(r"\bR(?=\d)", "", "\n".join(l[:l.index("|")] + j(l[l.index("|"):]) if l[:1] == "!" and "|" in l else j(l) for l in src.split("\n")))


def tidy(h):
    h = re.sub(r"(?<=>)[^<]+", lambda m: _G.sub(lambda k: k.group(0).replace(" ", "\u00a0"), m.group(0)), h).replace(">cuboid</text>", ">rectangular prism</text>")
    def f(t):
        t = re.sub(r"(?<![\d,.])\d{1,3}(?:,\d{3})+(?![\d,])", lambda m: m.group(0).replace(",", "\u00a0"), t); t = re.sub(r"(?<![\d.])\d{4,6}(?![\d.])", lambda m: m.group(0) if set(m.group(0)) <= set("01") and m.group(0) not in ("1000", "10000", "100000") else sp(m.group(0)), t)   # 0110 is binary
        t = re.sub(r"\((−?\d+(?:\.\d+)?), ?(−?\d+(?:\.\d+)?)\)", r"(\1; \2)", t); return re.sub(r"(?<![\d.])(\d+)\.(\d+)(?![\d.]*\.?\d)", r"\1,\2", t)   # not in 192.168.0.1
    h = re.sub(r"<svg.*?</svg>", lambda v: re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m.group(1) + f(m.group(2)), v.group(0)), h, flags=re.S)
    return re.sub(r"(?<=aria-label=')[^']*", lambda m: f(m.group(0)), h)
