# -*- coding: utf-8 -*-
"""
Pictures from Singapore classrooms for the guides (used by guide.py):
  !sgd 5c 10c 20c 50c $1 $2 $5 $10 $50 | c    Singapore coins (real relative sizes) and notes
  !nb 13 8 5 / 10 ? 4 | c                      number bonds: whole, then its parts (? = missing); / = next one
  !discs 342 / 1205 | c                        number discs in a place value chart; 3.42 also works; "3,12,5" = that many discs in each column
  !model Ali : 45 / Siti : 45 12:12_more > ? | c   bar model: name : parts; a part is width or width:label; "> text" = brace over the row
         "u3" = 3 equal units, "u3:8" = with 8 in each; a row without a name starts with ":"; "|| text" at the end = brace for all rows
         part width: numbers are only relative; "~20" is a dashed (taken away) part
  (working in columns with renaming: !sum, see guide_ie.py)"""
import math
from guide_ca import T
INK, RD, BL, GN, GR = "#2b2b2b", "#c8323c", "#2f6fb3", "#2f8f57", "#8a939b"
COIN = {"5c": (16.75, "#dcc27a"), "10c": (18.5, "#dfe4e7"), "20c": (21, "#dfe4e7"), "50c": (23, "#dfe4e7"), "$1": (24.65, "#e3c777")}
NOTE = {"$2": "#cbb9dc", "$5": "#bfdcb6", "$10": "#eeb3a8", "$50": "#b7cfe8", "$100": "#ecc98b"}


def sgd(a, cap, fig):
    s, x, W, y = "", 8, 0, 34
    for t in a:
        r = 0 if t in NOTE else COIN[t][0] * 1.12
        w = 100 if t in NOTE else 2 * r
        if x > 8 and x + w > 520: W = max(W, x); x = 8; y += 64
        if t in NOTE: s += "<rect x='%.1f' y='%d' width='100' height='48' rx='4' fill='%s' stroke='%s' stroke-width='2'/><circle cx='%.1f' cy='%d' r='14' fill='#fff' fill-opacity='.55'/>" % (x, y - 24, NOTE[t], INK, x + 80, y) + T(x + 36, y + 7, t, 20)
        else: s += "<circle cx='%.1f' cy='%d' r='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (x + r, y, r, COIN[t][1], INK) + T(x + r, y + 5, t.replace("c", "¢"), 14)
        x += w + 10
    return fig(s, int(max(W, x)), y + 34, "Singapore money: " + ", ".join(t.replace("c", "¢") for t in a), cap)


def nb(a, cap, fig):
    s, x, n, H = "", 8, [], 118
    for g in " ".join(a).split(" / "):
        v = g.split(); p = v[1:]; w = max(110, 58 * len(p)); cx = x + w / 2
        for i, t in enumerate(p):
            px = cx + (i - (len(p) - 1) / 2) * 58
            s += "<path d='M%.1f 28L%.1f 90' stroke='%s' stroke-width='2.5'/><circle cx='%.1f' cy='90' r='21' fill='%s' stroke='%s' stroke-width='2.2'/>" % (cx, px, INK, px, "#fff" if t == "?" else "#fdeccb", RD if t == "?" else INK) + T(px, 97, t, 19 if len(t) < 3 else 15, RD if t == "?" else INK)
        s += "<circle cx='%.1f' cy='28' r='22' fill='%s' stroke='%s' stroke-width='2.4'/>" % (cx, "#fff" if v[0] == "?" else "#d8e8f6", RD if v[0] == "?" else INK) + T(cx, 35, v[0], 20 if len(v[0]) < 3 else 16, RD if v[0] == "?" else INK)
        n.append("%s is made of %s" % (v[0], " and ".join(p))); x += w + 26
    return fig(s, int(x - 18), H, "Number bond: " + "; ".join(n), cap)


PL = ["ten thousands", "thousands", "hundreds", "tens", "ones"]; DC = {"tenths": "#c9a4d8", "hundredths": "#9fd3cf", "thousandths": "#e6b3c4", "ones": "#f3d66b", "tens": "#8fbbe6", "hundreds": "#ef9a8b", "thousands": "#9ccf8f", "ten thousands": "#e8b26c"}
LB = {"ones": "1", "tens": "10", "hundreds": "100", "thousands": "1000", "ten thousands": "10 000", "tenths": "0.1", "hundredths": "0.01", "thousandths": "0.001"}


def discs(a, cap, fig):
    gs = [g.replace(" ", "") for g in " ".join(a).split(" / ")]; rows = []; dp = 0; ip = 0
    for g in gs:
        if "," in g: v = [int(z) for z in g.split(",")]; rows.append((v, 0, g))
        else: i, _, d = g.partition("."); rows.append(([int(z) for z in i + d], len(d), g))
        dp = max(dp, rows[-1][1]); ip = max(ip, len(rows[-1][0]) - rows[-1][1])
    cols = PL[-ip:] + ["tenths", "hundredths", "thousandths"][:dp]; cw = 92 if len(cols) < 5 else 80; W = cw * len(cols) + 8; y = 32; s = ""; names = []
    for i, c in enumerate(cols): s += T(4 + cw * (i + .5), 21, c, 12.5, "#4a5560")
    for v, d, g in rows:
        v = [0] * (ip - len(v) + d) + v + [0] * (dp - d); m = max(max(v), 1); h = 14 + 25 * math.ceil(m / 3)
        for i, (c, n) in enumerate(zip(cols, v)):
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='#fff' stroke='%s' stroke-width='1.6'/>" % (4 + cw * i, y, cw, h, GR)
            for k in range(n):
                r = min(3, n - 3 * (k // 3)); px = 4 + cw * (i + .5) + (k % 3 - (r - 1) / 2) * 25
                s += "<circle cx='%.1f' cy='%d' r='11.5' fill='%s' stroke='%s' stroke-width='1.3'/>" % (px, y + 19 + 25 * (k // 3), DC[c], INK) + T(px, y + 23 + 25 * (k // 3), LB[c], {1: 13, 2: 11, 3: 9}.get(len(LB[c]), 7))
        names.append(", ".join("%d %s" % (n, c) for c, n in zip(cols, v) if n)); y += h + 8
    return fig(s, W, y, "Number discs: " + "; ".join(names), cap)


FILL = ["#cfe2f5", "#fbe0b0", "#d5ecd2", "#f3cfd4", "#e0d5ee", "#d3ecea"]


def model(a, cap, fig):
    t = " ".join(a); t, _, allb = t.partition(" || "); rows = []
    for g in t.split(" / "):
        nm, _, r = (" " + g).partition(" :"); r, _, br = r.partition(" > "); ps = []
        for z in r.split():
            w, _, l = z.partition(":"); dash = w[0] == "~"; w = w.lstrip("~"); l = l.replace("_", " ")
            if w[0] == "u": n = int(w[1:]); ps += [("u", 1.0, l, dash)] * n
            else: ps.append(("n", float(w), l.strip(), dash))
        rows.append((nm.strip().replace("_", " "), ps, br.strip().replace("_", " ")))
    tot = max(sum(p[1] for p in r[1]) for r in rows); L = max([0] + [len(r[0]) * 8.6 for r in rows]) + 14; R = 46 + 8 * max(0, len(allb) - 2) if allb else 10; BW = 400.0
    s = ""; y = 8; y0 = None; cols = {}; desc = []
    for nm, ps, br in rows:
        if br: y += 28
        x = L; h = 34
        if y0 is None: y0 = y
        if nm: s += T(L - 10, y + 23, nm, 15, INK, True, "end")
        for i, (k, w, l, dash) in enumerate(ps):
            pw = w / tot * BW; f = "#fff" if dash or l == "?" else FILL[0] if k == "u" else cols.setdefault(l if l and not l.replace(".", "").isdigit() else ("w", w) if w else (i, 0), FILL[len(cols) % 6])
            s += "<rect x='%.1f' y='%d' width='%.1f' height='%d' fill='%s' stroke='%s' stroke-width='2' %s/>" % (x, y, pw, h, f, RD if l == "?" else INK, "stroke-dasharray='6 5'" if dash else "")
            if l: s += T(x + pw / 2, y + 23, l, 16 if len(l) * 9 < pw else max(9, pw / len(l) * 1.7), RD if "?" in l else INK)
            x += pw
        if br:
            m = (L + x) / 2
            s += "<path d='M%.1f %dq0 -9 9 -9H%.1fq7 0 7 -6q0 6 7 6H%.1fq9 0 9 9' fill='none' stroke='%s' stroke-width='1.8'/>" % (L, y - 3, m - 7, x - 9, INK) + T(m, y - 20 + 0, br, 15, RD if "?" in br else INK)
        desc.append("%s%s%s" % (nm + ": " if nm else "", ", ".join(p[2] or ("1 unit" if p[0] == "u" else "the same part") for p in ps), ", " + br + " in all" if br else "")); y += h + 12
    y -= 12
    if allb:
        x = L + BW + 6; m = (y0 + y) / 2
        s += "<path d='M%.1f %dq9 0 9 9V%.1fq0 7 6 7q-6 0 -6 7V%.1fq0 9 -9 9' fill='none' stroke='%s' stroke-width='1.8'/>" % (x, y0, m - 7, y - 9, INK) + T(x + 20 + len(allb) * 4.2, m + 6, allb, 16, RD if "?" in allb else INK)
    return fig(s, int(L + BW + R), int(y + 8), "Bar model. " + "; ".join(desc) + ("; total " + allb if allb else ""), cap)


def _sec(cx, cy, r, a0, a1, f):   # a sector, clockwise from the top, angles in turns
    if a1 - a0 > .9999: return "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, r, f, INK)
    q = lambda a: "%.1f %.1f" % (cx + r * math.sin(2 * math.pi * a), cy - r * math.cos(2 * math.pi * a))
    return "<path d='M%.1f %.1fL%sA%.1f %.1f 0 %d 1 %sZ' fill='%s' stroke='%s' stroke-width='2' stroke-linejoin='round'/>" % (cx, cy, q(a0), r, r, a1 - a0 > .5, q(a1), f, INK)


def pie(a, cap, fig):
    """!pie Bus:4 Walk:2 Car:1:12% | caption : a pie chart (name:size[:label written in the sector])"""
    it = [x.split(":") for x in a]; tot = sum(float(x[1]) for x in it); s = ""; at = 0.0; d = []
    for i, x in enumerate(it):
        w = float(x[1]) / tot; m = 2 * math.pi * (at + w / 2); s += _sec(180, 110, 86, at, at + w, FILL[i % 6]); nm = x[0].replace("_", " ")
        if len(x) > 2: s += T(180 + 54 * math.sin(m), 115 - 54 * math.cos(m), x[2].replace("_", " "), 14, RD if "?" in x[2] else INK)
        h = "start" if math.sin(m) > .12 else "end" if math.sin(m) < -.12 else "middle"
        s += T(180 + 98 * math.sin(m), 115 - 100 * math.cos(m), nm, 14, INK, True, h); at += w; d.append(nm + (" " + x[2] if len(x) > 2 else ""))
    return fig(s, 360, 222, "Pie chart: " + ", ".join(d), cap)


def fcirc(a, cap, fig):
    """!fcirc 4/4 3/4 | caption : circles cut into equal parts, some shaded"""
    s = ""
    for i, x in enumerate(a):
        n, d = map(int, x.split("/")); cx = 48 + 100 * i
        s += "".join(_sec(cx, 48, 42, k / d, (k + 1) / d, FILL[1] if k < n else "#fff") for k in range(d))
    return fig(s, 100 * len(a) - 4, 96, "Circles in equal parts, shaded: " + ", ".join(a), cap)


def long(a, cap, fig):
    """!long 34 x 26 | caption : long multiplication with its two rows"""
    p, q = int(a[0]), int(a[2]); r1, r2 = p * (q % 10), p * (q // 10 * 10); n = len(str(p * q)); X = lambda k: 40 + (n - k) * 30; s = ""
    def row(v, y, f): return "".join(T(X(k), y, c, 24, f) for k, c in enumerate(reversed(str(v))))
    s += row(p, 30, INK) + T(18, 62, "×", 24, INK) + row(q, 62, INK) + "<path d='M6 72H%dM6 142H%d' stroke='%s' stroke-width='2.4'/>" % (X(0) + 16, X(0) + 16, INK)
    s += row(r1, 100, BL) + row(r2, 132, RD) + row(p * q, 170, GN)
    x = X(0) + 34
    for y, l, f in ((100, "%d × %d" % (p, q % 10), BL), (132, "%d × %d" % (p, q // 10 * 10), RD)): s += T(x, y - 2, l, 15, f, True, "start")
    return fig(s, x + 100, 182, "Long multiplication: %d × %d = %d + %d = %d" % (p, q, r1, r2, p * q), cap)


FIG = {"long": long, "pie": pie, "fcirc": fcirc, "sgd": sgd, "nb": nb, "discs": discs, "model": model}
