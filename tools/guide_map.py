# -*- coding: utf-8 -*-
"""
Maps and timelines for the social studies guides (used by guide.py). Shapes: tools/map_data (Natural Earth / us-atlas, public domain, made simpler).
  !usa TX,OK,NM=O=Southwest ; CO,WY=B=West ; ... | c           the 50 states; each part = states=colour=label in the key ("-" = no key). Extra items: see !map
  !map W,S,E,N [borders] ; item ; item ... | c                 any part of the world (degrees; west and south are minus). borders = thin lines between today's countries
      Egypt,Sudan=O=Key words        colour whole countries of today ("US" = all states, TX,NM = states)      _ = space in names
      a G lon,lat lon,lat ... "Key"  area (empire, region), see-through     r lon,lat lon,lat ... = river (blue)     - / ~ colour lon,lat ... = route, ~ dashed
      > colour lon,lat lon,lat ...   route with an arrow at the end         o lon,lat "City" R    dot with a name (R L T B side)
      t lon,lat "text" size colour   words on the map (W-blue names of seas: colour B)      * lon,lat "Name" R    star (capital, battle)
      k colour "Key"                 one more line in the key
  !time 1607=Jamestown ; 1620=The Mayflower | c                timeline from top to bottom
"""
import json, math, os, re, shlex
from guide_sci import COL, INK, col, esc, wrap

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_data")
_C = {}
SEA, LAND, EDGE = "#e3f0fa", "#ece7da", "#a59f90"
TINT = {"G": "#7fb58d", "O": "#f0b45e", "R": "#e58a80", "B": "#7fb0dc", "Y": "#f7da6d", "P": "#b9a2dc", "N": "#c79f74", "S": "#c3c8cc", "T": "#e8cfa0", "H": "#cfe7b8", "M": "#f3b7b0", "C": "#a8d8d8"}


def data(n):
    if n not in _C:
        _C[n] = json.load(open(os.path.join(D, n + ".json"), encoding="utf-8"))
    return _C[n]


def simp(p, e):
    if len(p) < 4:
        return p
    keep, st = {0, len(p) - 1}, [(0, len(p) - 1)]
    while st:
        a, b = st.pop(); (x1, y1), (x2, y2) = p[a], p[b]; d = math.hypot(x2 - x1, y2 - y1); m, k = e, None
        for i in range(a + 1, b):
            q = abs((x2 - x1) * (y1 - p[i][1]) - (x1 - p[i][0]) * (y2 - y1)) / d if d else math.hypot(p[i][0] - x1, p[i][1] - y1)
            if q > m: m, k = q, i
        if k: keep.add(k); st += [(a, k), (k, b)]
    return [p[i] for i in sorted(keep)]


def clip(p, W, H, m=6):
    for ax, lim, sg in ((0, -m, 1), (0, W + m, -1), (1, -m, 1), (1, H + m, -1)):
        out, n = [], len(p)
        for i in range(n):
            a, b = p[i - 1], p[i]; ia, ib = sg * (a[ax] - lim) >= 0, sg * (b[ax] - lim) >= 0
            if ia != ib:
                t = (lim - a[ax]) / (b[ax] - a[ax]); out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            if ib: out.append(b)
        p = out
        if not p: return p
    return p


def rings(rs, pr, W, H, e=.55):
    s, R = "", []
    for r in rs:   # shapes over the date line (Russia, Fiji): draw them on both edges
        if any(abs(a[0] - b[0]) > 180 for a, b in zip(r, r[1:])):
            r = [(x + 360 if x < 0 else x, y) for x, y in r]; R += [r, [(x - 360, y) for x, y in r]]
        else: R.append(r)
    for r in R:
        q = [pr(x, y) for x, y in r]; h = len(q) // 2
        q = clip(simp(q[:h + 1], e) + simp(q[h:], e)[1:], W, H)
        if len(q) < 3: continue
        xs, ys = [z[0] for z in q], [z[1] for z in q]
        if max(xs) - min(xs) < 1.6 and max(ys) - min(ys) < 1.6: continue
        s += "M" + "L".join("%.1f %.1f" % z for z in q) + "Z"
    return s


def label(x, y, s, size=13, c=INK, anchor="middle"):
    return ("<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%g' font-weight='700' fill='%s' stroke='#fff' stroke-width='3' stroke-linejoin='round' paint-order='stroke'>%s</text>"
            % (x, y, anchor, size, col(c), esc(s)))


def items(a):
    return [x.strip() for x in re.split(r"\s;\s", " ".join(a)) if x.strip()]


def pts(q, pr):
    return [pr(*map(float, z.split(","))) for z in q]


def smooth(p):
    s = "M%.1f %.1f" % p[0]
    for i in range(1, len(p) - 1):
        s += "Q%.1f %.1f %.1f %.1f" % (p[i][0], p[i][1], (p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2)
    return s + "L%.1f %.1f" % p[-1]


def head(p, q, c):
    d = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d; bx, by = q[0] - ux * 11, q[1] - uy * 11
    return "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='%s'/>" % (q[0], q[1], bx - uy * 6, by + ux * 6, bx + uy * 6, by - ux * 6, c)


def overlay(it, pr, W, H, key, said):
    lo = hi = ""
    for x in it:
        q = shlex.split(x); k = q[0]
        if k == "a":
            P = [z for z in q[2:] if re.match(r"^-?[\d.]+,", z)]; K = q[2 + len(P):]
            lo += "<path d='M%sZ' fill='%s' fill-opacity='.6' stroke='%s' stroke-width='1.4' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % z for z in pts(P, pr)), TINT.get(q[1], col(q[1])), col(q[1]))
            if K and K[0]: key.append((TINT.get(q[1], col(q[1])), K[0])); said.append(K[0])
        elif k == "r":
            lo += "<path d='%s' fill='none' stroke='#2f7fc1' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/>" % smooth(pts(q[1:], pr))
        elif k in ("-", "~", ">", "~>"):
            p = pts(q[2:], pr); c = col(q[1]); e = p[:]
            if ">" in k:
                d = math.hypot(p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]) or 1; t = max(0, 1 - 8 / d); e[-1] = (p[-2][0] + t * (p[-1][0] - p[-2][0]), p[-2][1] + t * (p[-1][1] - p[-2][1]))
            hi += "<path d='%s' fill='none' stroke='%s' stroke-width='2.8' stroke-linecap='round'%s/>" % (smooth(e), c, " stroke-dasharray='6 5'" if "~" in k else "")
            if ">" in k: hi += head(p[-2] if len(p) < 3 else ((p[-2][0] + p[-1][0]) / 2, (p[-2][1] + p[-1][1]) / 2), p[-1], c)
        elif k in ("o", "*"):
            X, Y = pr(*map(float, q[1].split(","))); s = q[3] if len(q) > 3 else "R"; c = col(q[4]) if len(q) > 4 else COL["R"]
            if k == "o": hi += "<circle cx='%.1f' cy='%.1f' r='3.6' fill='%s' stroke='#fff' stroke-width='1.2'/>" % (X, Y, c)
            else: hi += "<path d='M%sZ' fill='%s' stroke='#fff' stroke-width='1'/>" % ("L".join("%.1f %.1f" % (X + (7.5 if i % 2 == 0 else 3.2) * math.sin(i * math.pi / 5), Y - (7.5 if i % 2 == 0 else 3.2) * math.cos(i * math.pi / 5)) for i in range(10)), c)
            if len(q) > 2 and q[2]:
                dx, dy, an = {"R": (7, 4.5, "start"), "L": (-7, 4.5, "end"), "T": (0, -8, "middle"), "B": (0, 17, "middle")}[s]
                hi += label(X + dx, Y + dy, q[2].replace("_", " "), 13, INK, an); said.append(q[2].replace("_", " "))
        elif k == "t":
            X, Y = pr(*map(float, q[1].split(","))); c = q[4] if len(q) > 4 else "K"
            for i, l in enumerate(q[2].split("/")): hi += label(X, Y + 15 * i, l, float(q[3]) if len(q) > 3 else 13, c)
            said.append(q[2].replace("/", " "))
        elif k == "k":
            key.append((TINT.get(q[1], col(q[1])), q[2]))
        else:
            raise ValueError("!map item: " + x)
    return lo + hi


def legend(key, W, H):
    s, y, x = "", H + 8, 4
    for c, t in key:
        t = t.replace("_", " "); w = 26 + 7.6 * len(t)
        if x > 4 and x + w > W: x, y = 4, y + 22
        s += "<rect x='%d' y='%d' width='15' height='15' rx='3' fill='%s' stroke='%s'/><text x='%d' y='%d' font-size='13.5' font-weight='700' fill='%s'>%s</text>" % (x, y, c, EDGE, x + 20, y + 12.5, INK, esc(t)); x += w + 8
    return s, (y + 20 if key else H)


def fills(it, key, said):
    F, rest = {}, []
    for x in it:
        m = re.match(r"^([A-Za-z][^=\"]*)=([A-Z])(?:=(.*))?$", x)
        if m and " " not in m.group(1):
            for n in m.group(1).split(","): F[n.replace("_", " ")] = TINT[m.group(2)]
            if m.group(3): key.append((TINT[m.group(2)], m.group(3))); said.append(m.group(3).replace("_", " "))
        else: rest.append(x)
    return F, rest


def path(d, f, e, w=.9):
    return "<path d='%s' fill='%s' stroke='%s' stroke-width='%s' stroke-linejoin='round'/>" % (d, f, e, w) if d else ""


def usa(a, cap, fig):
    U, key, said = data("us"), [], []; F, rest = fills(items(a), key, said); W, H = 364, 236
    r = math.radians; f1, f2, f0, l0 = r(29.5), r(45.5), r(38), r(-96); n = (math.sin(f1) + math.sin(f2)) / 2; C = math.cos(f1) ** 2 + 2 * n * math.sin(f1); R0 = math.sqrt(C - 2 * n * math.sin(f0)) / n
    def alb(x, y):
        q = math.sqrt(C - 2 * n * math.sin(r(y))) / n; t = n * (r(x) - l0); return 186 + 466 * q * math.sin(t), 112 - 466 * (R0 - q * math.cos(t))
    ak = lambda x, y: (44 + (((x if x < 0 else x - 360) + 152) * math.cos(r(63))) * 1.55, 208 - (y - 63) * 1.75)
    hi = lambda x, y: (106 + (x + 157.5) * 6, 222 - (y - 20.6) * 6.4)
    s = ""
    for k, rs in sorted(U.items()):
        if k == "DC": continue
        p = ak if k == "AK" else hi if k == "HI" else alb
        s += path(rings([q for q in rs if k != "HI" or q[0][0] > -161], p, W, H, .4), F.get(k, "#f3efe4"), "#8b8678", .8)
    for k in F: assert k in U, k
    s += overlay(rest, alb, W, H, key, said); l, H2 = legend(key, W, H)
    return fig(s + l, W, H2, "map of the United States" + (": " + ", ".join(dict.fromkeys(said)) if said else ""), cap)


def world(a, cap, fig):
    I = items(a); z = I[0].split(); w, s_, e, n = map(float, z[0].split(",")); W = 364; key, said = [], []
    F, rest = fills(I[1:], key, said); C = data("world"); U = data("us")
    f = 1 if e - w > 180 else math.cos(math.radians((s_ + n) / 2)); sc = W / ((e - w) * f); H = min(420, (n - s_) * sc); pr = lambda x, y: ((x - w) * f * sc, (n - y) * sc)
    s = "<rect width='%d' height='%.0f' fill='%s'/>" % (W, H, SEA); st = any(k in U for k in F) or "states" in z; b = "borders" in z
    for k in F: assert k in C or k in U or k == "US", k
    for k, rs in sorted(C.items()):
        if k == "United States of America" and (st or "US" in F): continue
        d = rings(rs, pr, W, H)
        if d: c = F.get(k, LAND); s += path(d, c, EDGE if b else c, .7 if b else 1)
    if st or "US" in F:
        for k, rs in sorted(U.items()):
            c = F.get(k, F.get("US", LAND)); s += path(rings(rs, pr, W, H), c, "#8b8678" if st else c, .8)
    s = "<svg x='0' y='0' width='%d' height='%.0f'>%s</svg>" % (W, H, s + overlay(rest, pr, W, H, key, said)); l, H2 = legend(key, W, H)
    return fig(s + l, W, H2, "map" + (": " + ", ".join(dict.fromkeys(said)) if said else ""), cap)


def time(a, cap, fig):
    it = [x.split("=", 1) for x in items(a)]; W = 364; dw = max(len(d) for d, _ in it) * 8.4 + 10; dw = max(56, dw); y, s, d0 = 6, "", dw + 12; ys = []
    for d, t in it:
        L = wrap(t.strip(), int((W - d0 - 18) / 7.5)); h = 17 * len(L) + 15
        s += "<text x='%.0f' y='%d' text-anchor='end' font-size='15' font-weight='700' fill='%s'>%s</text>" % (dw, y + 17, COL["G"], esc(d.strip())); ys.append(y + 12)
        s += "".join("<text x='%.0f' y='%d' font-size='14' fill='%s'>%s</text>" % (d0 + 16, y + 17 + 17 * i, INK, esc(l)) for i, l in enumerate(L)); y += h
    bar = "<path d='M%.0f %dV%d' stroke='%s' stroke-width='3'/>" % (d0, ys[0], ys[-1], TINT["G"]) + "".join("<circle cx='%.0f' cy='%d' r='5.5' fill='%s' stroke='#fff' stroke-width='1.5'/>" % (d0, q, COL["O"]) for q in ys)
    return fig(bar + s, W, y, "timeline: " + "; ".join(d.strip() + " " + t.strip() for d, t in it), cap)


FIG = {"usa": usa, "map": world, "time": time}
