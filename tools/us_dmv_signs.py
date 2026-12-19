# -*- coding: utf-8 -*-
"""
Road signs, traffic signals and pavement markings for the DMV permit test practice (us_dmv.py).
Every sign is drawn here in a 100 x 100 box (MUTCD shapes and colors, simplified symbols).
  sign(key) -> inner svg;  one(key, aria) -> svg for the question;  board([keys]) -> svg with A-D under 4 signs.
"""
import math

RED, YEL, ORG, GRN, BLU, BRN, FYG, BLK, WHT = "#c8102e", "#ffcc00", "#f47b20", "#00704a", "#0b4ea2", "#6b3e1e", "#c6e21b", "#111", "#fff"
FONT = "font-family='Arial,Helvetica,sans-serif' font-weight='bold'"


def n(v):
    v = round(v, 1)
    return str(int(v)) if v == int(v) else str(v)


def T(x, y, s, size=12, fill=BLK, rot=None, spacing=None):
    tr = " transform='rotate(%s %s %s)'" % (n(rot), n(x), n(y)) if rot else ""
    ls = " letter-spacing='%s'" % spacing if spacing else ""
    return "<text x='%s' y='%s' font-size='%s' fill='%s' text-anchor='middle' %s%s%s>%s</text>" % (n(x), n(y), n(size), fill, FONT, ls, tr, s)


def poly(pts, fill, stroke=None, sw=0, extra=""):
    p = " ".join("%s,%s" % (n(x), n(y)) for x, y in pts)
    st = " stroke='%s' stroke-width='%s' stroke-linejoin='round'" % (stroke, n(sw)) if stroke else ""
    return "<polygon points='%s' fill='%s'%s%s/>" % (p, fill, st, extra)


def rect(x, y, w, h, fill, stroke=None, sw=0, r=4):
    st = " stroke='%s' stroke-width='%s'" % (stroke, n(sw)) if stroke else ""
    return "<rect x='%s' y='%s' width='%s' height='%s' rx='%s' fill='%s'%s/>" % (n(x), n(y), n(w), n(h), n(r), fill, st)


def circ(x, y, r, fill, stroke=None, sw=0):
    st = " stroke='%s' stroke-width='%s'" % (stroke, n(sw)) if stroke else ""
    return "<circle cx='%s' cy='%s' r='%s' fill='%s'%s/>" % (n(x), n(y), n(r), fill, st)


def path(d, stroke=BLK, sw=6, fill="none", cap="butt"):
    return "<path d='%s' fill='%s' stroke='%s' stroke-width='%s' stroke-linecap='%s' stroke-linejoin='round'/>" % (d, fill, stroke, n(sw), cap)


def head(x, y, ang, size=11, fill=BLK):
    """arrowhead with its tip at (x, y) pointing at angle ang (degrees, 0 = right, 90 = down)"""
    a = math.radians(ang)
    bx, by = x - size * math.cos(a), y - size * math.sin(a)
    px, py = -math.sin(a) * size * 0.75, math.cos(a) * size * 0.75
    return poly([(x, y), (bx + px, by + py), (bx - px, by - py)], fill)


def arrow(d, tip, ang, sw=6, size=12, col=BLK):
    """stroke path d ending near tip, plus a head at tip"""
    return path(d, col, sw) + head(tip[0], tip[1], ang, size, col)


# ---------- shapes ----------
def octagon(fill=RED, ring=WHT):
    k = 50 * math.tan(math.pi / 8)
    o = [(50 - k, 2), (50 + k, 2), (98, 50 - k), (98, 50 + k), (50 + k, 98), (50 - k, 98), (2, 50 + k), (2, 50 - k)]
    k2 = 46 * math.tan(math.pi / 8)
    i = [(50 - k2, 6), (50 + k2, 6), (94, 50 - k2), (94, 50 + k2), (50 + k2, 94), (50 - k2, 94), (6, 50 + k2), (6, 50 - k2)]
    return poly(o, ring) + poly(i, fill)


def diamond(fill=YEL):
    return (poly([(50, 1), (99, 50), (50, 99), (1, 50)], fill, BLK, 1.2)
            + poly([(50, 5), (95, 50), (50, 95), (5, 50)], "none", BLK, 2.6))


def plate(fill=WHT, w=64, h=84, border=BLK):
    x, y = (100 - w) / 2.0, (100 - h) / 2.0
    return rect(x, y, w, h, fill, "#555", 1, 5) + rect(x + 3, y + 3, w - 6, h - 6, "none", border, 2.2, 4)


def wide(fill=WHT, h=50, border=BLK):
    y = (100 - h) / 2.0
    return rect(4, y, 92, h, fill, "#555", 1, 5) + rect(7, y + 3, 86, h - 6, "none", border, 2.2, 4)


def slash():
    return circ(50, 50, 30, "none", RED, 7) + path("M29 29L71 71", RED, 7)


def pentagon(fill=FYG):
    return (poly([(50, 2), (96, 34), (96, 98), (4, 98), (4, 34)], fill, BLK, 1.2)
            + poly([(50, 6.5), (92, 36), (92, 94), (8, 94), (8, 36)], "none", BLK, 2.4))


def person(x, y, s=1.0, col=BLK, walk=True):
    """simple walking figure, head at (x, y)"""
    g = circ(x, y, 5 * s, col)
    if walk:
        g += path("M%s %sL%s %s" % (n(x), n(y + 6 * s), n(x - 2 * s), n(y + 22 * s)), col, 5 * s, cap="round")
        g += path("M%s %sL%s %sL%s %s" % (n(x - 2 * s), n(y + 22 * s), n(x - 10 * s), n(y + 32 * s), n(x - 12 * s), n(y + 39 * s)), col, 4.5 * s, cap="round")
        g += path("M%s %sL%s %s" % (n(x - 2 * s), n(y + 22 * s), n(x + 6 * s), n(y + 38 * s)), col, 4.5 * s, cap="round")
        g += path("M%s %sL%s %sL%s %s" % (n(x - 10 * s), n(y + 19 * s), n(x - 1 * s), n(y + 9 * s), n(x + 9 * s), n(y + 17 * s)), col, 4 * s, cap="round")
    else:
        g += path("M%s %sL%s %s" % (n(x), n(y + 6 * s), n(x), n(y + 24 * s)), col, 5 * s, cap="round")
        g += path("M%s %sL%s %sL%s %s" % (n(x - 7 * s), n(y + 38 * s), n(x), n(y + 24 * s), n(x + 7 * s), n(y + 38 * s)), col, 4.5 * s, cap="round")
        g += path("M%s %sL%s %sL%s %s" % (n(x - 9 * s), n(y + 18 * s), n(x), n(y + 10 * s), n(x + 9 * s), n(y + 18 * s)), col, 4 * s, cap="round")
    return g


def truck(x, y, s=1.0, col=BLK):
    return (rect(x, y, 34 * s, 18 * s, col, r=1) + rect(x + 35 * s, y + 6 * s, 12 * s, 12 * s, col, r=2)
            + circ(x + 7 * s, y + 21 * s, 4 * s, col) + circ(x + 27 * s, y + 21 * s, 4 * s, col) + circ(x + 41 * s, y + 21 * s, 4 * s, col))


def car(x, y, s=1.0, col=BLK, bg=YEL):
    return (rect(x, y + 6 * s, 36 * s, 11 * s, col, r=3) + poly([(x + 7 * s, y + 7 * s), (x + 11 * s, y), (x + 25 * s, y), (x + 30 * s, y + 7 * s)], col)
            + circ(x + 8 * s, y + 18 * s, 4.5 * s, col, bg, 1.5) + circ(x + 28 * s, y + 18 * s, 4.5 * s, col, bg, 1.5))


def bike(x, y, s=1.0, col=BLK):
    w = 2.6 * s
    return (circ(x, y, 9 * s, "none", col, w) + circ(x + 28 * s, y, 9 * s, "none", col, w)
            + path("M%s %sL%s %sL%s %sL%s %sZM%s %sL%s %s" % (n(x), n(y), n(x + 10 * s), n(y - 13 * s), n(x + 24 * s), n(y - 13 * s), n(x + 14 * s), n(y),
                                                            n(x + 24 * s), n(y - 13 * s), n(x + 28 * s), n(y)), col, w)
            + path("M%s %sl-2 -6h6" % (n(x + 10 * s), n(y - 13 * s)), col, w) + circ(x + 18 * s, y - 27 * s, 4 * s, col)
            + path("M%s %sL%s %sL%s %s" % (n(x + 17 * s), n(y - 22 * s), n(x + 14 * s), n(y), n(x + 24 * s), n(y - 13 * s)), col, w))


def light(states, flash=False, x=36, y=8, w=28):
    """traffic signal head: states is a list of 3 items for red, yellow, green: None (off), 'on', 'left', 'right', 'up'"""
    cols = [RED, "#ffb000", "#1aa64a"]
    off = "#3a3a3a"
    g = rect(x, y, w, 84, "#222", r=6)
    for i, st in enumerate(states):
        cy = y + 14 + i * 28
        if not st:
            g += circ(x + w / 2.0, cy, 10, off)
            continue
        if st == "on":
            g += circ(x + w / 2.0, cy, 10, cols[i])
        else:
            g += circ(x + w / 2.0, cy, 10, "#1a1a1a")
            cx = x + w / 2.0
            if st == "left":
                g += arrow("M%s %sH%s" % (n(cx + 7), n(cy), n(cx - 2)), (cx - 8, cy), 180, 4, 9, cols[i])
            elif st == "right":
                g += arrow("M%s %sH%s" % (n(cx - 7), n(cy), n(cx + 2)), (cx + 8, cy), 0, 4, 9, cols[i])
            else:
                g += arrow("M%s %sV%s" % (n(cx), n(cy + 7), n(cy - 2)), (cx, cy - 8), 270, 4, 9, cols[i])
        if flash:
            cx = x + w / 2.0
            for a in (200, 230, 310, 340):
                r = math.radians(a)
                g += path("M%s %sL%s %s" % (n(cx + 14 * math.cos(r)), n(cy + 14 * math.sin(r)), n(cx + 20 * math.cos(r)), n(cy + 20 * math.sin(r))), cols[i], 2.2, cap="round")
    return g


def hand(x, y, col="#f58220"):
    return (rect(x, y + 10, 22, 22, col, r=6) + rect(x + 1, y, 4.5, 16, col, r=2) + rect(x + 6.5, y - 3, 4.5, 18, col, r=2)
            + rect(x + 12, y - 2, 4.5, 17, col, r=2) + rect(x + 17.5, y + 2, 4.5, 14, col, r=2) + rect(x - 5, y + 14, 8, 4.5, col, r=2))


# ---------- the signs ----------
def _speed(word1, word2, num):
    return plate() + T(50, 27, word1, 13) + T(50, 42, word2, 13) + T(50, 80, str(num), 34)


def _turn_symbol(kind):
    if kind == "left":
        return arrow("M58 72V48Q58 40 50 40H40", (31, 40), 180, 7, 13)
    if kind == "right":
        return arrow("M42 72V48Q42 40 50 40H60", (69, 40), 0, 7, 13)
    return arrow("M58 72V42Q58 30 47 30Q36 30 36 42V54", (36, 64), 90, 7, 13)


def _curve(direction, sharp=False):
    if sharp:
        d = "M44 76V40H62" if direction == "right" else "M56 76V40H38"
        return arrow(d, (74, 40) if direction == "right" else (26, 40), 0 if direction == "right" else 180, 8, 14)
    if direction == "right":
        return arrow("M42 78V58Q42 40 56 32", (62, 28), -38, 8, 14)
    return arrow("M58 78V58Q58 40 44 32", (38, 28), 218, 8, 14)


SIGNS = {}


def S(key, group, name, meaning, action, draw, tag=None):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw, tag=tag or group)


# Regulatory
S("stop", "reg", "Stop", "come to a complete stop", "Stop completely at the stop line, then go only when it is safe and you have the right of way.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT), "shape")
S("yield", "reg", "Yield", "slow down and let traffic and pedestrians go first",
  "Slow down, be ready to stop, and give the right of way to traffic and pedestrians.",
  lambda: poly([(2, 6), (98, 6), (50, 94)], RED, WHT, 1.5) + poly([(22, 17), (78, 17), (50, 66)], WHT) + T(50, 33, "YIELD", 12, RED), "shape")
S("do-not-enter", "reg", "Do Not Enter", "vehicles may not enter the road from this direction",
  "Do not drive onto the road; you would be going the wrong way.",
  lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1) + T(50, 33, "DO NOT", 11, WHT) + T(50, 77, "ENTER", 11, WHT))
S("wrong-way", "reg", "Wrong Way", "you are driving against the flow of traffic",
  "Stop as soon as it is safe, turn around and leave the road in the correct direction.",
  lambda: wide(RED, 46, WHT) + T(50, 46, "WRONG", 15, WHT) + T(50, 64, "WAY", 15, WHT))
S("one-way", "reg", "One Way", "traffic on this street moves only in the direction of the arrow",
  "Turn only in the direction the arrow points.",
  lambda: wide(BLK, 40, WHT) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], WHT) + T(43, 54.5, "ONE WAY", 10.5, BLK))
S("speed-limit", "reg", "Speed Limit", "the highest legal speed when conditions are good",
  "Keep at or below the posted speed, and slower when conditions are poor.", lambda: _speed("SPEED", "LIMIT", 45))
S("minimum-speed", "reg", "Minimum Speed", "you may not drive slower than this speed when conditions are good",
  "Keep at least this speed unless conditions make it unsafe.", lambda: _speed("MINIMUM", "SPEED", 40))
S("no-u-turn", "reg", "No U-Turn", "U-turns are not allowed here", "Do not turn around here; go on to a place where turning around is allowed.",
  lambda: plate(w=84, h=84) + _turn_symbol("u") + slash())
S("no-left-turn", "reg", "No Left Turn", "left turns are not allowed here", "Do not turn left; go straight or turn right.",
  lambda: plate(w=84, h=84) + _turn_symbol("left") + slash())
S("no-right-turn", "reg", "No Right Turn", "right turns are not allowed here", "Do not turn right; go straight or turn left.",
  lambda: plate(w=84, h=84) + _turn_symbol("right") + slash())
S("no-turn-on-red", "reg", "No Turn on Red", "you may not turn while the signal is red",
  "Wait for the green light before you turn, even after stopping.", lambda: plate() + T(50, 34, "NO", 15) + T(50, 52, "TURN", 15) + T(50, 70, "ON RED", 15))
S("keep-right", "reg", "Keep Right", "keep to the right of the island or obstruction ahead",
  "Drive on the right side of the median or island.",
  lambda: plate() + rect(36, 46, 14, 34, BLK, r=7) + arrow("M38 32Q60 34 62 56V60", (62, 72), 90, 6, 12))
S("do-not-pass", "reg", "Do Not Pass", "passing other vehicles is not allowed on this stretch of road",
  "Stay behind the vehicle ahead until a sign or marking allows passing.", lambda: plate() + T(50, 38, "DO", 16) + T(50, 57, "NOT", 16) + T(50, 76, "PASS", 16))
S("no-parking", "reg", "No Parking", "you may not park here", "Do not leave your vehicle parked here.",
  lambda: plate(w=84, h=84) + T(50, 64, "P", 40) + slash())
S("left-turn-only", "reg", "Left Turn Only", "vehicles in this lane must turn left",
  "Use this lane only if you are turning left.", lambda: plate() + arrow("M56 66V44Q56 36 48 36H40", (30, 36), 180, 7, 13) + T(50, 84, "ONLY", 14))
S("center-turn-lane", "reg", "Two-Way Left Turn Lane", "the center lane is shared by drivers turning left from both directions",
  "Enter the center lane only to make a left turn, and only just before the turn.",
  lambda: plate() + arrow("M38 70V50Q38 42 30 42", (24, 42), 180, 5, 10) + arrow("M62 16V36Q62 44 70 44", (76, 44), 0, 5, 10) + T(50, 85, "ONLY", 11))
S("no-trucks", "reg", "No Trucks", "trucks may not use this road", "Do not drive a truck on this road; use another route.",
  lambda: plate(w=84, h=84) + truck(26, 40, 1.0) + slash())
S("no-pedestrians", "reg", "No Pedestrian Crossing", "people may not walk across the road here", "Do not cross on foot here; use a marked crosswalk.",
  lambda: plate(w=84, h=84) + person(52, 22, 1.0) + slash())
S("railroad-crossbuck", "reg", "Railroad Crossing (crossbuck)", "a railroad crossing; treat it like a yield sign",
  "Slow down, look and listen both ways, and stop if a train is coming.",
  lambda: _crossbuck(True), "shape")
def _crossbuck(words):
    g = (rect(4, 42, 92, 16, WHT, BLK, 1.5, 2).replace("/>", " transform='rotate(35 50 50)'/>")
         + rect(4, 42, 92, 16, WHT, BLK, 1.5, 2).replace("/>", " transform='rotate(-35 50 50)'/>"))
    if words:
        c, s_ = math.cos(math.radians(35)), math.sin(math.radians(35))
        g += T(50 - 28 * c, 50 - 28 * s_ + 3.5, "CROSS", 9, BLK, 35) + T(50 + 28 * c, 50 + 28 * s_ + 3.5, "ING", 9, BLK, 35)
        g += rect(4, 42, 92, 16, WHT, BLK, 1.5, 2).replace("/>", " transform='rotate(-35 50 50)'/>") + T(50, 53.5, "RAILROAD", 9.5, BLK, -35)
    return g


S("slower-traffic", "reg", "Slower Traffic Keep Right", "drivers going slower than other traffic must use the right lane",
  "Move to the right lane if other traffic is faster than you.",
  lambda: plate() + T(50, 26, "SLOWER", 11) + T(50, 41, "TRAFFIC", 11) + T(50, 56, "KEEP", 11) + T(50, 71, "RIGHT", 11))
S("hov-lane", "reg", "HOV Lane", "the lane is only for vehicles with at least two people at the times shown",
  "Use the lane only if your vehicle carries the posted number of people.",
  lambda: plate() + poly([(50, 14), (64, 30), (50, 46), (36, 30)], "none", BLK, 3) + T(50, 64, "2+", 15) + T(50, 82, "ONLY", 12))

# Warning (yellow diamonds)
S("curve-right", "warn", "Curve to the Right", "the road ahead curves to the right", "Slow down before the curve and keep in your lane.",
  lambda: diamond() + _curve("right"))
S("curve-left", "warn", "Curve to the Left", "the road ahead curves to the left", "Slow down before the curve and keep in your lane.",
  lambda: diamond() + _curve("left"))
S("sharp-turn", "warn", "Sharp Turn to the Right", "the road makes a sharp right turn", "Slow down a lot before the turn.",
  lambda: diamond() + _curve("right", True))
S("winding-road", "warn", "Winding Road", "a series of curves is ahead", "Slow down and keep in your lane through the curves.",
  lambda: diamond() + arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12))
S("reverse-curve", "warn", "Reverse Curve", "the road curves one way and then the other", "Slow down for the two curves ahead.",
  lambda: diamond() + arrow("M40 80V64Q40 54 50 50Q60 46 60 36V32", (60, 22), 270, 7, 13))
S("merge", "warn", "Merge", "traffic from another lane will join your lane ahead", "Watch for merging traffic and be ready to let it in.",
  lambda: diamond() + arrow("M44 84V34", (44, 22), 270, 8, 15) + path("M66 76Q60 64 46 58", BLK, 6))
S("lane-ends", "warn", "Right Lane Ends", "the right lane ends ahead and drivers must merge left",
  "If you are in the right lane, signal and merge left when it is safe.",
  lambda: diamond() + path("M38 82V24", BLK, 6) + path("M64 82V58Q64 46 54 38V24", BLK, 6))
S("added-lane", "warn", "Added Lane", "another lane joins and continues beside you, so no merge is needed",
  "Keep in your lane and watch for vehicles in the new lane.",
  lambda: diamond() + arrow("M42 84V34", (42, 22), 270, 7, 13) + arrow("M70 80Q62 66 62 46V34", (62, 22), 270, 7, 13))
S("divided-highway", "warn", "Divided Highway Begins", "the road ahead is split by a median",
  "Keep to the right of the median.",
  lambda: diamond() + path("M44 84V62Q44 52 36 44V18M56 84V62Q56 52 64 44V18", BLK, 5) + rect(46, 18, 8, 34, BLK, r=4))
S("divided-highway-ends", "warn", "Divided Highway Ends", "the median ends and traffic will soon go both ways on the same road",
  "Keep right; traffic will come toward you without a median.",
  lambda: diamond() + path("M36 84V60Q36 50 44 42V18M64 84V60Q64 50 56 42V18", BLK, 5) + rect(46, 56, 8, 28, BLK, r=4))
S("two-way-traffic", "warn", "Two-Way Traffic", "traffic ahead moves in both directions on the same road",
  "Keep to the right; vehicles will be coming toward you.",
  lambda: diamond() + arrow("M40 80V36", (40, 24), 270, 6, 12) + arrow("M60 20V64", (60, 76), 90, 6, 12))
S("crossroad", "warn", "Crossroad", "another road crosses the road ahead", "Watch for cross traffic at the intersection.",
  lambda: diamond() + path("M50 82V18M18 50H82", BLK, 9))
S("side-road", "warn", "Side Road", "a side road joins from the right ahead", "Watch for vehicles entering from the side road.",
  lambda: diamond() + path("M44 82V18M44 46L76 30", BLK, 8))
S("t-intersection", "warn", "T-Intersection", "the road ends ahead and you must turn left or right",
  "Slow down and be ready to stop and turn.", lambda: diamond() + path("M50 82V36M20 36H80", BLK, 9))
S("y-intersection", "warn", "Y-Intersection", "the road divides into two roads ahead", "Slow down and choose your direction early.",
  lambda: diamond() + path("M50 84V56L28 28M50 56L72 28", BLK, 9))
S("roundabout", "warn", "Roundabout Ahead", "a circular intersection is ahead where traffic goes counterclockwise",
  "Slow down and yield to traffic already in the circle.",
  lambda: diamond() + _round())
def _round():
    g, cx, cy, r = "", 50, 52, 17
    for k in range(3):
        a0 = math.radians(90 + 120 * k + 18)
        a1 = math.radians(90 + 120 * k + 86)
        x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
        g += path("M%s %sA%d %d 0 0 0 %s %s" % (n(x0), n(y0), r, r, n(x1), n(y1)), BLK, 5)
        a2 = math.radians(90 + 120 * k + 100)
        tx, ty = cx + r * math.cos(a2), cy - r * math.sin(a2)
        ang = math.degrees(math.atan2(-math.cos(a2), -math.sin(a2)))
        g += head(tx, ty, ang, 10)
    return g


S("signal-ahead", "warn", "Signal Ahead", "a traffic light is ahead", "Be ready to stop at the traffic light.",
  lambda: diamond() + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("stop-ahead", "warn", "Stop Ahead", "a stop sign is ahead", "Slow down and be ready to stop.",
  lambda: diamond() + "<g transform='translate(36 20) scale(.28)'>%s</g>" % octagon() + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("yield-ahead", "warn", "Yield Ahead", "a yield sign is ahead", "Slow down and be ready to yield.",
  lambda: diamond() + poly([(36, 22), (64, 22), (50, 46)], RED) + poly([(42, 26), (58, 26), (50, 39)], WHT) + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("slippery", "warn", "Slippery When Wet", "the road can be slippery when it is wet",
  "Slow down in wet weather and avoid sudden braking or turning.",
  lambda: diamond() + car(32, 24, 1.0) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4))
S("pedestrian-crossing", "warn", "Pedestrian Crossing", "people may be walking across the road ahead", "Slow down and be ready to stop for pedestrians.",
  lambda: diamond() + person(54, 22, 1.05))
S("bicycle-crossing", "warn", "Bicycle Crossing", "bicyclists may cross or ride on the road ahead", "Slow down and watch for bicyclists.",
  lambda: diamond() + bike(34, 62, 1.0))
S("low-clearance", "warn", "Low Clearance", "a bridge or overpass ahead is only as high as the number shown",
  "Do not go under it if your vehicle is taller than the posted height.",
  lambda: diamond() + T(50, 56, "12&#8242;-6&#8243;", 16) + arrow("M50 32V26", (50, 20), 270, 3, 8) + arrow("M50 66V74", (50, 80), 90, 3, 8))
S("narrow-bridge", "warn", "Narrow Bridge", "the bridge ahead is narrower than the road", "Slow down and make sure there is room before you cross.",
  lambda: diamond() + path("M30 84Q40 74 40 60V40Q40 26 30 16M70 84Q60 74 60 60V40Q60 26 70 16", BLK, 6))
S("hill", "warn", "Hill (steep downgrade)", "a steep hill is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: diamond() + poly([(22, 52), (74, 74), (26, 74)], BLK) + "<g transform='translate(27 37) rotate(23)'>%s</g>" % truck(0, 0, 0.66))
S("no-passing-zone", "warn", "No Passing Zone", "the no-passing zone starts here", "Do not pass from this point on.",
  lambda: poly([(2, 18), (98, 50), (2, 82)], YEL, BLK, 1.2) + poly([(6, 23), (90, 50), (6, 77)], "none", BLK, 2.4) + T(30, 45, "NO", 11) + T(30, 57, "PASSING", 7.5) + T(30, 68, "ZONE", 7.5), "shape")
S("railroad-advance", "warn", "Railroad Crossing Ahead", "a railroad crossing is ahead",
  "Slow down, look and listen, and be ready to stop for a train.",
  lambda: circ(50, 50, 47, YEL, BLK, 1.5) + circ(50, 50, 43, "none", BLK, 2.4) + path("M24 24L76 76M76 24L24 76", BLK, 7) + T(30, 57, "R", 16) + T(70, 57, "R", 16), "shape")
S("dead-end", "warn", "Dead End", "the road ahead does not go through", "Do not drive in unless you plan to turn around.",
  lambda: diamond() + T(50, 47, "DEAD", 15) + T(50, 65, "END", 15))

# School, work zones, guide and service signs
S("school", "guide", "School Zone / School Crossing", "a school is near, and children may be crossing",
  "Slow down and watch for children; obey the school speed limit.",
  lambda: pentagon() + person(38, 34, 0.9) + person(62, 40, 0.75), "shape")
S("school-speed", "guide", "School Speed Limit", "the lower school speed limit applies while the lights flash or children are present",
  "Slow to the posted school speed when the lights are flashing.",
  lambda: plate() + rect(21, 11, 58, 18, FYG, r=2) + T(50, 25, "SCHOOL", 12) + T(50, 41, "SPEED LIMIT", 8.5) + T(50, 70, "20", 26) + T(50, 84, "WHEN FLASHING", 6.5))
S("road-work", "guide", "Road Work Ahead", "workers or equipment are on or near the road ahead",
  "Slow down, obey work-zone signs and flaggers, and watch for workers.",
  lambda: diamond(ORG) + T(50, 38, "ROAD", 14) + T(50, 55, "WORK", 14) + T(50, 72, "AHEAD", 12))
S("flagger", "guide", "Flagger Ahead", "a flagger is directing traffic ahead", "Slow down and follow the flagger’s signals.",
  lambda: diamond(ORG) + person(50, 22, 1.0, walk=False) + path("M59 28V12", BLK, 2.5) + poly([(59, 12), (72, 15), (59, 20)], BLK))
S("detour", "guide", "Detour", "the road is closed and drivers must follow a different route",
  "Follow the detour signs until you are back on your route.",
  lambda: wide(ORG, 46) + T(42, 56, "DETOUR", 15) + poly([(74, 44), (88, 50), (74, 56)], BLK))
S("be-prepared-to-stop", "guide", "Be Prepared to Stop", "traffic may be stopped ahead in the work zone", "Slow down and be ready to stop.",
  lambda: diamond(ORG) + T(50, 38, "BE", 11) + T(50, 52, "PREPARED", 10) + T(50, 66, "TO STOP", 11))
S("one-lane-road", "guide", "One Lane Road Ahead", "only one lane is open ahead, so traffic takes turns",
  "Slow down and follow the flagger or signal.", lambda: diamond(ORG) + T(50, 38, "ONE LANE", 10) + T(50, 52, "ROAD", 12) + T(50, 66, "AHEAD", 11))
S("smv-emblem", "guide", "Slow-Moving Vehicle Emblem", "the vehicle ahead travels at 25 mph or less",
  "Slow down early and pass only when it is safe and legal.",
  lambda: poly([(50, 6), (96, 88), (4, 88)], RED) + poly([(50, 24), (82, 80), (18, 80)], ORG), "shape")
S("interstate", "guide", "Interstate Route Marker", "you are on an Interstate highway", "Use it to follow your route.",
  lambda: (path("M8 20Q29 7 50 16Q71 7 92 20V36Q92 66 50 97Q8 66 8 36Z", WHT, 0, WHT) + path("M12 22Q30 11 50 20Q70 11 88 22V33H12Z", WHT, 0, RED)
           + path("M12 37H88Q88 64 50 92Q12 64 12 37Z", WHT, 0, BLU) + T(50, 30, "INTERSTATE", 7, WHT) + T(50, 72, "95", 26, WHT)), "shape")
S("us-route", "guide", "U.S. Route Marker", "you are on a U.S. highway", "Use it to follow your route.",
  lambda: rect(6, 6, 88, 88, BLK, r=8) + path("M22 18H78Q78 30 86 36Q78 70 50 90Q22 70 14 36Q22 30 22 18Z", BLK, 2, WHT) + T(50, 66, "66", 28))
S("hospital", "guide", "Hospital", "a hospital is nearby", "Follow it if you need a hospital.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 72, "H", 54, WHT))
S("gas", "guide", "Gas Station", "gas is available at the next exit or nearby", "Follow it if you need fuel.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + rect(30, 30, 26, 46, WHT, r=3) + rect(35, 36, 16, 12, BLU, r=1) + path("M56 40H64V66Q64 72 70 70", WHT, 4))
S("rest-area", "guide", "Rest Area", "a rest area is ahead", "Use it to stop and rest when you are tired.",
  lambda: wide(BLU, 54, WHT) + T(50, 46, "REST", 15, WHT) + T(50, 64, "AREA", 15, WHT))
S("mile-marker", "guide", "Mile Marker", "your location in miles along the highway", "Use it to tell others where you are, for example in an emergency.",
  lambda: rect(32, 8, 36, 84, GRN, WHT, 2, 4) + T(50, 34, "MILE", 10, WHT) + T(50, 66, "147", 15, WHT))
S("direction", "guide", "Destination Guide Sign", "the direction and distance to a city or exit", "Use it to plan your lane and exit early.",
  lambda: wide(GRN, 56, WHT) + T(44, 45, "Springfield", 12, WHT) + T(44, 64, "3 MILES", 11, WHT) + poly([(80, 46), (88, 54), (80, 62)], WHT))
S("recreation", "guide", "Recreation Area", "a park or recreation area is nearby", "Follow it to reach the park.",
  lambda: wide(BRN, 56, WHT) + T(50, 46, "STATE", 13, WHT) + T(50, 64, "PARK", 13, WHT))
S("accessible-parking", "guide", "Accessible Parking", "the space is only for vehicles with a disability placard or plate",
  "Park here only if you have a valid disability placard or plate.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + circ(48, 24, 5, WHT) + path("M48 32V52H62L68 70", WHT, 6, cap="round")
  + path("M38 46A16 16 0 1 0 62 66", WHT, 4) + path("M48 40H60", WHT, 5, cap="round"))

GROUP_NAMES = {"reg": "regulatory", "warn": "warning", "guide": "guide, school or work zone"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    s = SIGNS[key]
    return ("<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='road sign'>%s</svg></div>" % (size, sign(key)))


def board(keys):
    """four signs side by side with A-D under them"""
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='four road signs A to D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


# ---------- shapes and colors with no words ----------
SHAPES = {
    "octagon": ("stop", lambda: octagon(RED, WHT), "an eight-sided sign (octagon)"),
    "triangle": ("yield", lambda: poly([(2, 6), (98, 6), (50, 94)], RED, WHT, 1.5) + poly([(22, 17), (78, 17), (50, 66)], WHT), "a downward-pointing triangle"),
    "pennant": ("no passing zone", lambda: poly([(2, 18), (98, 50), (2, 82)], YEL, BLK, 1.2), "a sideways triangle (pennant)"),
    "round": ("railroad crossing ahead", lambda: circ(50, 50, 47, YEL, BLK, 1.5), "a round yellow sign"),
    "pentagon": ("school zone or school crossing", lambda: pentagon(), "a five-sided sign (pentagon)"),
    "diamond": ("warning of a hazard ahead", lambda: diamond(), "a diamond-shaped sign"),
    "vertical": ("a traffic law or rule (regulatory sign)", lambda: plate(), "a vertical rectangle"),
    "crossbuck": ("a railroad crossing (yield to trains)", lambda: _crossbuck(False), "an X-shaped sign (crossbuck)"),
}
COLORS = [("red", "stop, yield or a prohibited action"), ("yellow", "a general warning"), ("orange", "a work zone or road construction"),
          ("green", "directions and distances (guide information)"), ("blue", "motorist services such as gas, food or a hospital"),
          ("brown", "parks and recreation areas"), ("fluorescent yellow-green", "school zones, pedestrians and bicycles"),
          ("white", "a regulatory sign that states a law")]


def shape_svg(name):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='130' role='img' aria-label='blank sign shape'>%s</svg></div>" % SHAPES[name][1]()


# ---------- traffic signals ----------
SIGNALS = [
    ("solid-red", ["on", None, None], False, "a steady red light", "Stop at the stop line and wait. In most states you may then turn right (or left from a one-way street onto a one-way street) unless a sign forbids it."),
    ("flashing-red", ["on", None, None], True, "a flashing red light", "Treat it like a stop sign: stop completely, then go when it is safe."),
    ("solid-yellow", [None, "on", None], False, "a steady yellow light", "The light is about to turn red. Stop if you can do so safely; if you are too close to stop, go through carefully."),
    ("flashing-yellow", [None, "on", None], True, "a flashing yellow light", "Slow down and go through with caution."),
    ("solid-green", [None, None, "on"], False, "a steady green light", "Go if the intersection is clear, but yield to pedestrians and vehicles still in it."),
    ("green-arrow", [None, None, "left"], False, "a green left arrow", "You may turn left; oncoming traffic has a red light (a protected turn)."),
    ("red-arrow", ["left", None, None], False, "a red left arrow", "Do not turn left; stop and wait until the arrow turns green."),
    ("yellow-arrow", [None, "left", None], False, "a steady yellow left arrow", "The protected left turn is ending; stop if you can do so safely."),
    ("flashing-yellow-arrow", [None, "left", None], True, "a flashing yellow left arrow", "You may turn left, but you must yield to oncoming traffic and pedestrians."),
]


def signal_svg(states, flash):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic signal'>%s</svg></div>" % light(states, flash)


PED = [("walk", "the walking person", "Pedestrians may start crossing; drivers must yield to them."),
       ("flashing-hand", "a flashing raised hand", "Pedestrians should not start to cross; those already crossing should finish."),
       ("steady-hand", "a steady raised hand", "Pedestrians must not start crossing.")]


def ped_svg(kind):
    g = rect(18, 8, 64, 84, "#222", r=6)
    if kind == "walk":
        g += person(52, 22, 1.05, WHT)
    else:
        g += hand(38, 36)
        if kind == "flashing-hand":
            for x1, y1, x2, y2 in ((30, 26, 25, 21), (70, 26, 75, 21), (30, 72, 25, 77), (70, 72, 75, 77)):
                g += path("M%d %dL%d %d" % (x1, y1, x2, y2), "#f58220", 2.5, cap="round")
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='110' role='img' aria-label='pedestrian signal'>%s</svg></div>" % g


# ---------- pavement markings (top view of a two-lane road; you drive upward in the right lane) ----------
LINES = {
    "solid-yellow": ("a single solid yellow line", "S", "S"),
    "double-yellow": ("two solid yellow lines", "SS", "SS"),
    "broken-yellow": ("a broken yellow line", "B", "B"),
    "yellow-broken-your-side": ("a broken yellow line on your side next to a solid line", "SB", "SB"),
    "yellow-solid-your-side": ("a solid yellow line on your side next to a broken line", "BS", "BS"),
}


def road_svg(kind):
    """two-lane road, center lines at x 100; your car in the right lane going up"""
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = LINES[kind][1]
    xs = [100] if len(pat) == 1 else [96, 104]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, YEL, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='14 12'/>" % (x, YEL)
    # your car (right lane, going up) and a slow truck ahead
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    g += T(128, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with center lines'>%s</svg></div>" % g


def can_pass(kind):
    """the line nearer you (right side of the pair) decides"""
    pat = LINES[kind][1]
    return pat[-1] == "B"
