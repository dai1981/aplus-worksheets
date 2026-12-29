# -*- coding: utf-8 -*-
"""
Pictures for the science guides (used by guide.py):
  !pics ball=rolls rock=stays_still | c              small pictures with words below (icons of sci_kids.py, au_pics.py and nz_pics.py), _ = space, more than 4 go on a second row
  !flow sun=Sun ; plant=Grass ; rabbit=Rabbit | c    boxes joined by arrows (2 to 4 in a row, icon optional)
  !cycle Egg ; Caterpillar ; Chrysalis ; Butterfly | c     boxes around a circle, clockwise (icon optional)
  !draw 360 190 sky ground ; ball 80 130 .8 ; > 100,130 180,130 R "push" ; t 180 20 "words" 15 | c     free picture
      icon x y size          > x,y x,y colour "label"  arrow (<> both ends)     - x,y x,y colour width (~ dashed)
      t x y "text" size colour (middle)     o x y r fill     e x y rx ry fill rotation     r x y w h fill corner     p fill x,y x,y ...  polygon
      c colour width "M0 0Q..."  curved line      f fill "M..."  filled path        (o e r p f: fill+line, H+G = light green with a green edge, W- no edge)
"""
import math, re, shlex
import sci_kids as K
import au_pics as AP
import nz_pics as NP

COL = {"G": "#006633", "O": "#d98a1f", "K": "#2b2b2b", "R": "#c93c37", "B": "#2f7fc1", "Y": "#f6c431", "W": "#ffffff", "S": "#9aa0a6", "N": "#8a5a2b",
       "L": "#cfe8fb", "P": "#8e6bbf", "H": "#cfe7b8", "T": "#e8cfa0", "I": "#eceff2", "D": "#5f5a52", "M": "#f3b7b0", "V": "#1d3557", "C": "#7fb8e6", "F": "#fbe3b5"}
INK = COL["K"]


CS = "monitor laptop keyboard mouse printer speaker headphones microphone webcam tablet phone usb smartwatch games-controller padlock bug globe list router speech binary".split()


def icon(k, x, y, s):   # the worm is drawn to the right of its centre
    k2 = {"ladybug": "bug"}.get(k, k)
    if k == "computerbug" or k in CS and k != "bug":   # computer pictures of cs_pics.py
        import cs_pics
        return "<g transform='translate(%.1f %.1f) scale(%.3f)'>%s</g>" % (x - 43 * s, y - 43 * s, .86 * s, cs_pics.draw("bug" if k == "computerbug" else k))
    k = k2
    if k in NP.PIC:   # New Zealand
        return NP.icon(k, x, y, s)
    if k in AP.PIC:   # Australian animals and plants
        return AP.icon(k, x, y, s)
    if k not in K.NAMES:   # Ireland, and the icons of the figures
        import guide_ie
        z = guide_ie.icon(k, x, y, s)
        if z: return z
    return K.icon(k, x - 15 * s if k == "worm" else x, y, s)


def col(c):
    return COL.get(c, c)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "’")


def txt(x, y, s, size=14, c=INK, bold=True, anchor="middle"):
    return "<text x='%.1f' y='%.1f' text-anchor='%s' font-size='%g'%s fill='%s'>%s</text>" % (x, y, anchor, size, " font-weight='700'" if bold else "", col(c), esc(s))


MARK = re.compile("[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]")      # Thai marks above and below take no room


def wrap(s, n):
    """on several lines: at spaces, and at ¦ (Thai: a place between two words, no space is shown)"""
    if "¦" in s:
        L = lambda t: len(MARK.sub("", t)); out = [""]
        for w in s.replace("_", " ").split():
            for i, k in enumerate(w.split("¦")):
                g = " " if i == 0 and out[-1] else ""
                if out[-1] and L(out[-1] + g + k) > n: out.append(k)
                else: out[-1] += g + k
        return out
    out = [""]
    for w in s.replace("_", " ").split():
        if out[-1] and len(out[-1]) + 1 + len(w) > n:
            out.append(w)
        else:
            out[-1] = (out[-1] + " " + w).strip()
    return out


def arrow(x1, y1, x2, y2, c, w=4, both=False, dash=False):
    d = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / d, (y2 - y1) / d; h = 6 + 2 * w
    def head(x, y, ux, uy):
        bx, by = x - ux * h, y - uy * h; k = 3 + w * 1.1
        return "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='%s'/>" % (x, y, bx - uy * k, by + ux * k, bx + uy * k, by - ux * k, c)
    a, b = (x1 + ux * h * .8, y1 + uy * h * .8) if both else (x1, y1), (x2 - ux * h * .8, y2 - uy * h * .8)
    return ("<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='%g'%s/>" % (a[0], a[1], b[0], b[1], c, w, " stroke-dasharray='7 5'" if dash else "")
            + head(x2, y2, ux, uy) + (head(x1, y1, -ux, -uy) if both else ""))


def part(s):
    k, _, w = s.strip().partition("=")
    return (k.strip(), w.strip()) if _ else ("", k.strip())


def pics(a, cap, fig):
    it = [part(x) for x in a]; n = min(4, len(it)) if len(it) != 6 else 3; cw = 92 if n == 4 else 112
    L = [wrap(w, 12 if n == 4 else 14) for k, w in it]; s, y = "", 0
    y = 8 if any(k == "rabbit" for k, w in it) else 0
    for r in range(0, len(it), n):
        row = range(r, min(r + n, len(it))); h = 84 + 17 * max(len(L[i]) for i in row)
        off = (n - len(row)) * cw / 2
        for j, i in enumerate(row):
            x = off + cw * j + cw / 2; s += icon(it[i][0], x, y + 40, .82)
            s += "".join(txt(x, y + 94 + 17 * q, t, 14) for q, t in enumerate(L[i]))
        y += h + 8
    return fig(s, cw * n, y, "pictures: " + ", ".join(K.name(k) + (", " + w.replace("_", " ") if w else "") for k, w in it), cap)


def boxed(x, y, w, h, k, lines, size=14):
    s = "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='8' fill='#f2f8f4' stroke='%s' stroke-width='1.8'/>" % (x - w / 2, y - h / 2, w, h, COL["G"])
    t = y - h / 2 + 8
    if k:
        s += icon(k, x, t + 26, .58); t += 54
    else:
        t = y - 8.5 * len(lines)
    return s + "".join(txt(x, t + 13 + 17 * i, l, size) for i, l in enumerate(lines))


def flow(a, cap, fig):
    it = [part(x) for x in " ".join(a).split(";")]; n = len(it); w = {2: 150, 3: 104, 4: 80}[n]; g = 32 if n < 4 else 24
    if n == 4 and max(len(MARK.sub("", z)) for k, t in it for z in t.replace("_", " ").replace("¦", " ").split()) > 9: return cycle(a, cap, fig, False)      # long words: two rows
    L = [wrap(t, int(w / 8.2)) for k, t in it]; ic = any(k for k, t in it)
    h = 17 * max(map(len, L)) + (72 if ic else 22); s = ""
    for i, (k, t) in enumerate(it):
        x = 3 + w / 2 + i * (w + g); s += boxed(x, h / 2 + 3, w, h, k, L[i], 14 if n < 4 else 13)
        if i:
            s += arrow(x - w / 2 - g + 3, h / 2 + 3, x - w / 2 - 3, h / 2 + 3, COL["O"], 3.5)
    return fig(s, n * w + (n - 1) * g + 6, h + 6, "steps: " + ", then ".join(t.replace("_", " ") for k, t in it), cap)


def cycle(a, cap, fig, close=True):
    """3 to 8 boxes that go around clockwise (4: 2 x 2, 5 and 6: 3 on top, 7 and 8: around a square)"""
    it = [part(x) for x in " ".join(a).split(";")]; n = len(it); W = 366
    c = 2 if n in (3, 4) else 3; w = 142 if c == 2 else 98; g = (W - 6 - c * w) / (c - 1)
    L = [wrap(t, int(w / 8.1)) for k, t in it]; h = 17 * max(map(len, L)) + (68 if any(k for k, t in it) else 22); v = 40
    X, Y = (lambda i: 3 + w / 2 + i * (w + g)), (lambda j: 3 + h / 2 + j * (h + v))
    P = {3: [(.5, 0), (1, 1), (0, 1)], 4: [(0, 0), (1, 0), (1, 1), (0, 1)], 5: [(0, 0), (1, 0), (2, 0), (2, 1), (0, 1)], 6: [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1)],
         7: [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (0, 2), (0, 1)], 8: [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]}[n]
    P = [(X(i), Y(j)) for i, j in P]; s = ""
    for i in range(n if close else n - 1):   # arrows between the boxes: from edge to edge
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        if abs(y1 - y2) < 1:
            q = 1 if x2 > x1 else -1; s += arrow(x1 + q * (w / 2 + 4), y1, x2 - q * (w / 2 + 4), y2, COL["O"], 4)
        else:
            q = 1 if y2 > y1 else -1; s += arrow(x1 + (x2 - x1) * .4, y1 + q * (h / 2 + 4), x2 - (x2 - x1) * .25, y2 - q * (h / 2 + 4), COL["O"], 4)
    for (x, y), (k, t), l in zip(P, it, L):
        s += boxed(x, y, w, h, k, l, 14 if c == 2 else 13)
    return fig(s, W, max(y for x, y in P) + h / 2 + 3, ("cycle: " if close else "steps: ") + ", then ".join(t.replace("_", " ") for k, t in it) + (", then again " + it[0][1].replace("_", " ") if close else ""), cap)


def draw(a, cap, fig):
    cmds = " ".join(a).split(" ; "); z = cmds[0].split(); W, H = int(z[0]), int(z[1]); s, said = "", []
    if "sky" in z: s += "<rect width='%d' height='%d' fill='#e6f3fc'/>" % (W, H)
    if "night" in z: s += "<rect width='%d' height='%d' fill='#1c2440'/>" % (W, H)
    if "water" in z: s += "<rect width='%d' height='%d' fill='#cfe8fb'/>" % (W, H)
    if "ground" in z: s += "<rect y='%d' width='%d' height='34' fill='#cfe7b8'/>" % (H - 34, W)
    if "floor" in z: s += "<rect y='%d' width='%d' height='22' fill='#e2d3bb'/>" % (H - 22, W)
    pt = lambda q: tuple(map(float, q.split(",")))
    def paint(c):
        f, _, e = c.partition("+"); edge = "none" if c.endswith("-") else col(e) if e else INK
        return "fill='%s' stroke='%s' stroke-width='1.8'" % (col(f.rstrip("-")), edge)
    for c in cmds[1:]:
        q = shlex.split(c); k = q[0]
        if k in (">", "<>", "~>"):
            (x1, y1), (x2, y2) = pt(q[1]), pt(q[2]); cc = col(q[3]) if len(q) > 3 else COL["R"]
            s += arrow(x1, y1, x2, y2, cc, float(q[5]) if len(q) > 5 else 4, k == "<>", k == "~>")
            if len(q) > 4 and q[4]:
                d = math.hypot(x2 - x1, y2 - y1); nx, ny = (y2 - y1) / d, -(x2 - x1) / d   # above the arrow, beside a steep one
                if ny > 0 or (abs(ny) < .01 and nx < 0): nx, ny = -nx, -ny
                z_ = 9 + len(q[4]) * 3.9 * abs(nx); s += txt((x1 + x2) / 2 + nx * z_, (y1 + y2) / 2 + ny * z_ + 5 * abs(nx), q[4], 14, cc); said.append(q[4])
        elif k in ("-", "~"):
            n = 1   # "- x,y x,y [x,y …] colour width": two or more points
            while n < len(q) and re.match(r"-?[\d.]+,-?[\d.]+$", q[n]): n += 1
            P, z_ = [pt(v) for v in q[1:n]], q[n:]
            s += "<path d='M%s' %sstroke='%s' stroke-width='%s' stroke-linecap='round'%s/>" % ("L".join("%g %g" % v for v in P), "fill='none' " if len(P) > 2 else "", col(z_[0]) if z_ else INK, z_[1] if len(z_) > 1 else 2, " stroke-dasharray='6 5'" if k == "~" else "")
        elif k == "t":
            s += txt(float(q[1]), float(q[2]), q[3], float(q[4]) if len(q) > 4 else 14, q[5] if len(q) > 5 else "K"); said.append(q[3])
        elif k == "o":
            s += "<circle cx='%s' cy='%s' r='%s' %s/>" % (q[1], q[2], q[3], paint(q[4]))
        elif k == "e":
            s += "<ellipse cx='%s' cy='%s' rx='%s' ry='%s' %s%s/>" % (q[1], q[2], q[3], q[4], paint(q[5]), " transform='rotate(%s %s %s)'" % (q[6], q[1], q[2]) if len(q) > 6 else "")
        elif k == "r":
            s += "<rect x='%s' y='%s' width='%s' height='%s' %s%s/>" % (q[1], q[2], q[3], q[4], paint(q[5]), " rx='%s'" % q[6] if len(q) > 6 else "")
        elif k == "p":
            s += "<polygon points='%s' %s/>" % (" ".join(q[2:]), paint(q[1]))
        elif k == "c":
            s += "<path d='%s' fill='none' stroke='%s' stroke-width='%s' stroke-linecap='round'/>" % (q[3], col(q[1]), q[2])
        elif k == "f":
            s += "<path d='%s' %s/>" % (q[2], paint(q[1]))
        else:
            s += icon(k, float(q[1]), float(q[2]), float(q[3]) if len(q) > 3 else .8); said.append(K.name(k))
    return fig(s, W, H, "picture: " + ", ".join(dict.fromkeys(said)) if said else re.sub(r"[*{}^_]", "", cap), cap)


FIG = {"pics": pics, "flow": flow, "cycle": cycle, "draw": draw}
