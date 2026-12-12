# -*- coding: utf-8 -*-
"""Pictures for 11+ Non-verbal Reasoning: shapes as primitives in a 100 x 100 cell, exact transforms
(turn, flip), a tolerant 'same picture' test, and compact SVG boards (rows of cells with labels)."""
import math

FILL = {"w": "#fff", "b": "#222", "g": "#aaa", "l": "#e2e2e2"}
NAME = {"circ": "circle", "tri": "triangle", "sq": "square", "pent": "pentagon", "hex": "hexagon", "oct": "octagon",
        "dia": "diamond", "rect": "rectangle", "star": "star", "plus": "cross", "arrow": "arrow", "rtri": "right-angled triangle",
        "para": "parallelogram", "trap": "trapezium", "L": "L-shape", "flag": "flag", "half": "semicircle", "pac": "pie shape"}
SIDES = {"tri": 3, "sq": 4, "pent": 5, "hex": 6, "oct": 8, "dia": 4, "rect": 4, "rtri": 3, "para": 4, "trap": 4}
CONVEX = {"circ", "tri", "sq", "pent", "hex", "oct", "dia", "rect", "rtri", "para", "trap", "half"}
INNER_OK = {"circ", "tri", "sq", "pent", "hex", "oct", "dia", "rect", "trap"}
ASYM = ["arrow", "flag", "L", "rtri", "para", "pac", "half", "trap"]     # turning them shows


def reg(n, start=-90.0, r=1.0):
    return [(r * math.cos(math.radians(start + 360.0 * k / n)), r * math.sin(math.radians(start + 360.0 * k / n))) for k in range(n)]


def _star():
    return [((1.0 if k % 2 == 0 else 0.42) * math.cos(math.radians(-90 + 36 * k)),
             (1.0 if k % 2 == 0 else 0.42) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]


def _half():
    return [(math.cos(math.radians(a)), 0.35 + math.sin(math.radians(a))) for a in range(180, 361, 20)]


def _pac():
    return [(0.0, 0.0)] + [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(35, 326, 29)]


BASE = {
    "tri": reg(3), "sq": reg(4, -45, 0.92), "pent": reg(5), "hex": reg(6, 0), "oct": reg(8, -67.5),
    "dia": [(0, -1), (0.62, 0), (0, 1), (-0.62, 0)],
    "rect": [(-0.95, -0.58), (0.95, -0.58), (0.95, 0.58), (-0.95, 0.58)],
    "star": _star(),
    "plus": [(-0.2, -0.95), (0.2, -0.95), (0.2, -0.2), (0.95, -0.2), (0.95, 0.2), (0.2, 0.2), (0.2, 0.95), (-0.2, 0.95),
             (-0.2, 0.2), (-0.95, 0.2), (-0.95, -0.2), (-0.2, -0.2)],
    "arrow": [(0, -1), (0.62, -0.22), (0.24, -0.22), (0.24, 1), (-0.24, 1), (-0.24, -0.22), (-0.62, -0.22)],
    "rtri": [(-0.7, 0.75), (0.75, 0.75), (-0.7, -0.95)],
    "para": [(-0.98, 0.55), (0.42, 0.55), (0.98, -0.55), (-0.42, -0.55)],
    "trap": [(-1, 0.58), (1, 0.58), (0.48, -0.58), (-0.48, -0.58)],
    "L": [(-0.62, -1), (-0.16, -1), (-0.16, 0.45), (0.72, 0.45), (0.72, 0.92), (-0.62, 0.92)],
    "flag": [(-0.5, 1), (-0.5, -1), (0.75, -0.62), (-0.3, -0.22), (-0.3, 1)],
    "half": _half(), "pac": _pac(),
}


def shape(kind, cx, cy, r, rot=0, fill="w"):
    """one primitive: ('C', x, y, r, fill) or ('P', ((x, y), ...), fill). fill: w b g or a hatch angle (int)."""
    if kind == "circ":
        return ("C", cx, cy, r, fill)
    if not isinstance(fill, str):
        assert kind in CONVEX, kind
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return ("P", tuple((cx + r * (x * c - y * s), cy + r * (x * s + y * c)) for x, y in BASE[kind]), fill)


# ------------------------------------------------------------ transforms (on whole pictures)
def tmap(prims, f, fa):
    out = []
    for p in prims:
        t = p[0]
        if t == "C":
            x, y = f(p[1], p[2])
            fl = p[4] if isinstance(p[4], str) else fa(p[4]) % 180
            out.append(("C", x, y, p[3], fl))
        elif t == "P":
            fl = p[2] if isinstance(p[2], str) else fa(p[2]) % 180
            out.append(("P", tuple(f(x, y) for x, y in p[1]), fl))
        else:
            out.append((t,) + f(p[1], p[2]) + f(p[3], p[4]) + tuple(p[5:]))
    return out


def turn(prims, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return tmap(prims, lambda x, y: (50 + (x - 50) * c - (y - 50) * s, 50 + (x - 50) * s + (y - 50) * c), lambda a: a + deg)


def flip(prims, axis="v"):
    """v: mirror in a vertical line (left <-> right), h: in a horizontal line, d: in the diagonal y = x"""
    if axis == "v":
        return tmap(prims, lambda x, y: (100 - x, y), lambda a: 180 - a)
    if axis == "h":
        return tmap(prims, lambda x, y: (x, 100 - y), lambda a: -a)
    return tmap(prims, lambda x, y: (y, x), lambda a: 90 - a)


# ------------------------------------------------------------ 'same picture' with a tolerance
def _close(a, b, tol=0.8):
    return abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def _pmatch(p, q):
    if p[0] != q[0]:
        return False
    if p[0] == "C":
        return _close(p[1:3], q[1:3]) and abs(p[3] - q[3]) < 0.8 and _fsame(p[4], q[4])
    if p[0] == "P":
        if len(p[1]) != len(q[1]) or not _fsame(p[2], q[2]):
            return False
        return all(any(_close(a, b) for b in q[1]) for a in p[1])
    a, b = (p[1], p[2]), (p[3], p[4])
    c, d = (q[1], q[2]), (q[3], q[4])
    return (_close(a, c) and _close(b, d)) or (_close(a, d) and _close(b, c))


def _fsame(f, g):
    if isinstance(f, str) or isinstance(g, str):
        return f == g
    d = abs(f - g) % 180
    return min(d, 180 - d) < 1


def same(A, B):
    if len(A) != len(B):
        return False
    used = set()
    for p in A:
        for j, q in enumerate(B):
            if j not in used and _pmatch(p, q):
                used.add(j)
                break
        else:
            return False
    return True


def distinct(figs):
    return all(not same(figs[i], figs[j]) for i in range(len(figs)) for j in range(i))


def key(prims):
    """a short text for duplicate checks between questions"""
    out = []
    for p in prims:
        if p[0] == "C":
            out.append("C%d,%d,%d%s" % (round(p[1]), round(p[2]), round(p[3]), p[4]))
        elif p[0] == "P":
            out.append("P%s:%s" % (p[2], ";".join(sorted("%d,%d" % (round(x), round(y)) for x, y in p[1]))))
        else:
            out.append("%s%d,%d,%d,%d" % (p[0], round(p[1]), round(p[2]), round(p[3]), round(p[4])))
    return "|".join(sorted(out))


# ------------------------------------------------------------ SVG
def n(v):
    return "%d" % round(v)


def pathd(pts):
    """a closed polygon as a short path: M x y, then relative steps (h, v or l), z"""
    q = [(int(round(x)), int(round(y))) for x, y in pts]
    d = ["M%d %d" % q[0]]
    last = None
    for (x0, y0), (x1, y1) in zip(q, q[1:]):
        dx, dy = x1 - x0, y1 - y0
        if dx == 0 and dy == 0:
            continue
        if dy == 0:
            d.append("h%d" % dx)
            last = "h"
        elif dx == 0:
            d.append("v%d" % dy)
            last = "v"
        else:
            s = ("%d" % dx) + ("%d" % dy if dy < 0 else " %d" % dy)
            d.append((" " if last == "l" and dx >= 0 else "") + s if last == "l" else "l" + s)
            last = "l"
    return "".join(d) + "z"


def _hatch_poly(pts, ang, sp=7.5):
    a = math.radians(ang)
    d = (math.cos(a), math.sin(a))
    nn = (-d[1], d[0])
    cx = sum(x for x, _ in pts) / len(pts)
    cy = sum(y for _, y in pts) / len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    sg = 1 if area > 0 else -1
    R = max(math.hypot(x - cx, y - cy) for x, y in pts)
    segs = []
    k = -int(R / sp)
    while k * sp <= R:
        ox, oy = cx + nn[0] * k * sp, cy + nn[1] * k * sp
        lo, hi = -R - 1, R + 1
        ok = True
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            ex, ey = x2 - x1, y2 - y1
            # inside: cross(e, p - p1) * sg >= 0 ; p = o + d t
            a0 = (ex * (oy - y1) - ey * (ox - x1)) * sg
            a1 = (ex * d[1] - ey * d[0]) * sg
            if abs(a1) < 1e-9:
                if a0 < 0:
                    ok = False
                    break
                continue
            t = -a0 / a1
            if a1 > 0:
                lo = max(lo, t)
            else:
                hi = min(hi, t)
        if ok and hi - lo > 2.5:
            lo, hi = lo + 1.2, hi - 1.2
            segs.append((ox + d[0] * lo, oy + d[1] * lo, ox + d[0] * hi, oy + d[1] * hi))
        k += 1
    return segs


def _hatch_circ(cx, cy, r, ang, sp=7.5):
    a = math.radians(ang)
    d = (math.cos(a), math.sin(a))
    nn = (-d[1], d[0])
    segs = []
    k = -int(r / sp)
    while k * sp < r:
        off = k * sp
        h = math.sqrt(max(r * r - off * off, 0)) - 1.2
        if h > 1.5:
            ox, oy = cx + nn[0] * off, cy + nn[1] * off
            segs.append((ox - d[0] * h, oy - d[1] * h, ox + d[0] * h, oy + d[1] * h))
        k += 1
    return segs


def draw(prims, ox=0, oy=0, sc=1.0):
    """prims in a 100 x 100 cell -> svg (inside a group that already sets stroke and fill)"""
    out = []
    for p in prims:
        t = p[0]
        if t == "C":
            x, y, r, fl = ox + p[1] * sc, oy + p[2] * sc, p[3] * sc, p[4]
            f = FILL[fl] if isinstance(fl, str) else "#fff"
            out.append("<circle cx='%s' cy='%s' r='%s'%s/>" % (n(x), n(y), n(r), "" if f == "#fff" else " fill='%s'" % f))
            if not isinstance(fl, str):
                out.append("@H")
        elif t == "P":
            pts = [(ox + x * sc, oy + y * sc) for x, y in p[1]]
            fl = p[2]
            f = FILL[fl] if isinstance(fl, str) else "#fff"
            out.append("<path d='%s'%s/>" % (pathd(pts), "" if f == "#fff" else " fill='%s'" % f))
            if not isinstance(fl, str):
                out.append("@H")
        elif t == "L":
            out.append("<path d='M%s %sL%s %s'/>" % (n(ox + p[1] * sc), n(oy + p[2] * sc), n(ox + p[3] * sc), n(oy + p[4] * sc)))
        elif t == "D":
            out.append("<path d='M%s %sL%s %s' stroke-dasharray='5 4'/>" % (n(ox + p[1] * sc), n(oy + p[2] * sc), n(ox + p[3] * sc), n(oy + p[4] * sc)))
    # hatch lines go right after their shape, so a later shape on top still covers them
    res, hat_by = [], []
    for p in prims:
        if p[0] in ("C", "P") and not isinstance(p[-1], str):
            if p[0] == "C":
                hat_by.append(_hatch_circ(ox + p[1] * sc, oy + p[2] * sc, p[3] * sc, p[4]))
            else:
                hat_by.append(_hatch_poly([(ox + x * sc, oy + y * sc) for x, y in p[1]], p[2]))
    hs = iter(hat_by)
    for s in out:
        if s == "@H":
            segs = next(hs)
            if segs:
                res.append("<path stroke-width='1.3' d='%s'/>" % "".join("M%s %sL%s %s" % tuple(n(v) for v in g) for g in segs))
        else:
            res.append(s)
    return "".join(res)


def text(x, y, s, size=17, bold=True, col="#333"):
    """inside the board's text group (17px bold #333 centred is the default)"""
    a = ""
    if size != 17:
        a += " font-size='%d'" % size
    if not bold:
        a += " font-weight='400'"
    if col != "#333":
        a += " fill='%s'" % col
    return "<text x='%s' y='%s'%s>%s</text>" % (n(x), n(y), a, s)


CW, GAP, TW, LH = 100, 12, 34, 26


def board(rows, aria, frame=True):
    """rows: list of rows; a cell is ('f', prims|None, label) a picture, ('s', svg, label) ready svg in 100 x 100,
    ('?', label) a question mark, ('t', text) a narrow word or arrow.  -> one svg (labels under the cells)."""
    widths = []
    for row in rows:
        w = sum(TW if c[0] == "t" else CW for c in row) + GAP * (len(row) - 1)
        widths.append(w)
    W = max(widths) + 8
    y = 4
    frames, figs, texts = [], [], []
    for row, w in zip(rows, widths):
        x = (W - w) / 2.0
        lab = any(c[0] != "t" and len(c) > 2 and c[2] for c in row) or any(c[0] == "?" and len(c) > 1 and c[1] for c in row)
        for c in row:
            if c[0] == "t":
                texts.append(text(x + TW / 2.0, y + CW / 2.0 + 8, c[1], 24, False, "#555"))
                x += TW + GAP
                continue
            if frame:
                frames.append("M%s %sh100v100h-100z" % (n(x), n(y)))
            if c[0] == "f" and c[1]:
                figs.append(draw(c[1], x, y))
            elif c[0] == "s":
                figs.append(c[1].replace("@X", n(x)).replace("@Y", n(y)) if "@X" in c[1] else
                            "<g transform='translate(%s %s)'>%s</g>" % (n(x), n(y), c[1]))
            elif c[0] == "?":
                texts.append(text(x + 50, y + 64, "?", 46, True, "#888"))
            lb = c[2] if c[0] != "?" else (c[1] if len(c) > 1 else "")
            if lb:
                texts.append(text(x + 50, y + CW + 20, lb, 17))
            x += CW + GAP
        y += CW + (LH if lab else 0) + 12
    H = y - 6
    s = "<svg viewBox='0 0 %s %s' class='nv' role='img' aria-label='%s' data-pf='xl'>" % (n(W), n(H), aria)
    if frames:
        s += "<path d='%s' fill='#fff' stroke='#9aa' stroke-width='1.5'/>" % "".join(frames)
    s += "<g fill='#fff' stroke='#222' stroke-width='2'>%s</g>" % "".join(figs)
    s += "<g font-family='sans-serif' font-size='17' font-weight='700' fill='#333' text-anchor='middle'>%s</g>" % "".join(texts)
    return "<div class='qfig'>" + s + "</svg></div>"


LET = "ABCD"


def options(figs, kind="f"):
    return [(kind, f, LET[i]) for i, f in enumerate(figs)]
