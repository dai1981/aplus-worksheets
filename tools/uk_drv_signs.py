# -*- coding: utf-8 -*-
"""
UK road signs, traffic lights and road markings for the driving theory test practice (drv.py uk).
Every sign is drawn here in a 100 x 100 box: circles give orders, triangles warn, rectangles inform (The Highway Code).
  sign(key) -> inner svg;  one(key) -> svg for a question;  board([keys]) -> svg with A-D under the signs.
"""
import math
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, person, car, bike, light, n

RED, BLU, GRN, BRN, BLK, WHT, YEL, AMB = "#c8102e", "#0055a5", "#00703c", "#6b3e1e", "#111", "#fff", "#ffd200", "#ffb000"


# ---------- shapes ----------
def ring(inner=""):
    return circ(50, 50, 48, RED) + circ(50, 50, 37, WHT) + inner


def blue(inner=""):
    return circ(50, 50, 48, BLU, WHT, 1.5) + inner


def tri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 22), (83, 81), (17, 81)], WHT) + inner


def bar():
    return path("M25 25L75 75", RED, 8)


def box(fill, border=WHT, h=70, w=92):
    x, y = (100 - w) / 2.0, (100 - h) / 2.0
    return rect(x, y, w, h, fill, "#555", 1, 4) + rect(x + 3, y + 3, w - 6, h - 6, "none", border, 2, 3)


def band(col=BLK, d=8, R=46):
    """diagonal band '/' across a circle of radius R"""
    s2 = math.sqrt(2)
    u, p = (1 / s2, -1 / s2), (1 / s2, 1 / s2)
    t = math.sqrt(R * R - d * d)

    def pt(dd, tt):
        return 50 + dd * p[0] + tt * u[0], 50 + dd * p[1] + tt * u[1]
    a, b, c, e = pt(d, t), pt(d, -t), pt(-d, -t), pt(-d, t)
    return "<path d='M%s %sL%s %sA%s %s 0 0 1 %s %sL%s %sA%s %s 0 0 1 %s %sZ' fill='%s'/>" % (
        n(a[0]), n(a[1]), n(b[0]), n(b[1]), R, R, n(c[0]), n(c[1]), n(e[0]), n(e[1]), R, R, n(a[0]), n(a[1]), col)


def car_rear(x, y, col):
    return rect(x, y + 9, 22, 13, col, r=3) + rect(x + 4, y, 14, 11, col, r=3) + rect(x + 2, y + 21, 5, 5, BLK, r=1) + rect(x + 15, y + 21, 5, 5, BLK, r=1)


def circ_arrows(col, cx=50, cy=52, r=16, clockwise=True, sw=5, hs=10):
    """three arrows around a circle (clockwise as used in the UK)"""
    g = ""
    for k in range(3):
        a0 = math.radians(90 + 120 * k + 18)
        a1 = math.radians(90 + 120 * k + 86)
        x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
        g += path("M%s %sA%d %d 0 0 0 %s %s" % (n(x0), n(y0), r, r, n(x1), n(y1)), col, sw)
        a2 = math.radians(90 + 120 * k + 100)
        tx, ty = cx + r * math.cos(a2), cy - r * math.sin(a2)
        ang = math.degrees(math.atan2(-math.cos(a2), -math.sin(a2)))
        g += head(tx, ty, ang, hs, col)
    if clockwise:
        return "<g transform='translate(%s 0) scale(-1 1)'>%s</g>" % (n(2 * cx), g)
    return g


def loco(x, y, col=BLK):
    return (rect(x, y + 6, 26, 12, col, r=2) + rect(x + 22, y - 4, 12, 22, col, r=1) + rect(x + 4, y - 2, 5, 8, col, r=1)
            + circ(x + 6, y + 21, 4, col) + circ(x + 16, y + 21, 4, col) + circ(x + 28, y + 21, 4, col) + poly([(x - 4, y + 18), (x, y + 10), (x, y + 18)], col))


def gate(x, y, col=BLK):
    return (rect(x, y, 4, 24, col, r=0) + rect(x + 32, y, 4, 24, col, r=0) + rect(x, y + 3, 36, 4, col, r=0) + rect(x, y + 14, 36, 4, col, r=0)
            + path("M%s %sL%s %sM%s %sL%s %s" % (n(x + 4), n(y + 18), n(x + 32), n(y + 3), n(x + 4), n(y + 7), n(x + 32), n(y + 14)), col, 3))


def flake(cx, cy, r, col=BLK):
    g = ""
    for a in (90, 30, 150):
        t = math.radians(a)
        g += path("M%s %sL%s %s" % (n(cx - r * math.cos(t)), n(cy - r * math.sin(t)), n(cx + r * math.cos(t)), n(cy + r * math.sin(t))), col, 3.5, cap="round")
    return g


def digger(x, y):
    """road works: a person digging into a heap"""
    return (circ(x, y, 4.5, BLK) + path("M%s %sL%s %s" % (n(x), n(y + 5), n(x + 4), n(y + 20)), BLK, 5, cap="round")
            + path("M%s %sL%s %sL%s %s" % (n(x + 4), n(y + 20), n(x - 2), n(y + 28), n(x - 4), n(y + 34)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 4), n(y + 20), n(x + 10), n(y + 33)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 1), n(y + 10), n(x + 14), n(y + 18)), BLK, 3.5, cap="round")
            + path("M%s %sL%s %s" % (n(x + 8), n(y + 4), n(x + 18), n(y + 30)), BLK, 2.5) + poly([(x + 16, y + 34), (x + 30, y + 34), (x + 23, y + 24)], BLK))


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- signs giving orders
S("stop", "order", "Stop and give way", "stop at the line and give way to traffic on the major road",
  "Stop completely at the solid white line, then go only when the road is clear.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("give-way", "order", "Give way to traffic on the major road", "give way to traffic on the major road ahead",
  "Slow down, be ready to stop at the broken white line, and give way to traffic on the major road.",
  lambda: poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 72)], WHT) + T(50, 34, "GIVE", 11) + T(50, 47, "WAY", 11))
S("no-entry", "order", "No entry for vehicular traffic", "vehicles may not go into the road from this direction",
  "Do not drive into the road; find another way.", lambda: circ(50, 50, 48, RED, WHT, 1.5) + rect(16, 41, 68, 18, WHT, r=1))
S("speed-30", "order", "Maximum speed 30 mph", "the maximum speed is 30 mph", "Keep to 30 mph or less, and slower if conditions call for it.",
  lambda: ring(T(50, 63, "30", 36)))
S("national-speed-limit", "order", "National speed limit applies", "the national speed limit for this type of road and vehicle applies",
  "Keep to the national limit for your vehicle on this road (for a car 60 mph on a single carriageway, 70 mph on a dual carriageway).",
  lambda: circ(50, 50, 48, WHT, BLK, 1.5) + band())
S("no-left-turn", "order", "No left turn", "you may not turn left", "Do not turn left; go ahead or turn right.",
  lambda: ring(arrow("M58 74V50Q58 42 50 42H42", (31, 42), 180, 8, 14) + bar()))
S("no-right-turn", "order", "No right turn", "you may not turn right", "Do not turn right; go ahead or turn left.",
  lambda: ring(arrow("M42 74V50Q42 42 50 42H58", (69, 42), 0, 8, 14) + bar()))
S("no-u-turn", "order", "No U-turns", "you may not make a U-turn", "Do not turn round in the road here.",
  lambda: ring(arrow("M60 74V42Q60 30 49 30Q38 30 38 42V56", (38, 66), 90, 7, 13) + bar()))
S("no-overtaking", "order", "No overtaking", "you may not overtake moving vehicles", "Stay behind the vehicle in front until the restriction ends.",
  lambda: ring(car_rear(25, 37, BLK) + car_rear(53, 37, RED)))
S("no-vehicles", "order", "No vehicles", "no vehicles may use the road, except bicycles being pushed", "Do not drive into the road; it is closed to all vehicles.",
  lambda: ring())
S("no-cycling", "order", "No cycling", "cycling is not allowed", "Do not ride a bicycle here; you may push it.",
  lambda: ring(bike(32, 64, 0.95)))
S("no-pedestrians", "order", "No pedestrians", "pedestrians may not walk along or across the road", "Do not walk here.",
  lambda: ring(person(54, 20, 1.15)))
S("no-stopping", "order", "No stopping (clearway)", "you may not stop on the main carriageway, even to pick up or set down passengers",
  "Do not stop on the carriageway during the times shown.",
  lambda: circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76M76 24L24 76", RED, 8))
S("no-waiting", "order", "No waiting", "you may not wait or park here during the times shown", "Do not park; you may stop briefly to load or let people out unless a plate says otherwise.",
  lambda: circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76", RED, 8))
S("ahead-only", "order", "Ahead only", "you must go straight ahead", "Go straight on; do not turn.",
  lambda: blue(arrow("M50 80V36", (50, 20), 270, 10, 18, WHT)))
S("turn-left", "order", "Turn left", "you must turn left", "Turn left at this point.",
  lambda: blue(arrow("M62 78V52Q62 40 50 40H40", (24, 40), 180, 10, 18, WHT)))
S("keep-left", "order", "Keep left", "you must pass on the left of the island or obstruction", "Keep to the left of the sign.",
  lambda: blue(arrow("M68 28L40 62", (30, 74), 130, 10, 18, WHT)))
S("mini-roundabout", "order", "Mini-roundabout", "you are at a mini-roundabout; give way to traffic from your right", "Give way to traffic from the right and go round clockwise.",
  lambda: blue(circ_arrows(WHT, 50, 50, 19, True, 6, 12)))
S("cycles-only", "order", "Route for pedal cycles only", "only pedal cycles may use this route", "Do not drive along it; it is for cyclists.",
  lambda: blue(bike(30, 64, 1.0, WHT)))
S("minimum-speed", "order", "Minimum speed", "you must not go slower than the speed shown unless it is unsafe", "Keep at or above the speed shown when it is safe.",
  lambda: blue(T(50, 63, "30", 36, WHT)))

# ---------------------------------------------------------------- warning signs
S("crossroads", "warn", "Crossroads", "there are crossroads ahead", "Slow down and watch for traffic from both sides.",
  lambda: tri(path("M50 42V80M30 64H70", BLK, 8)))
S("t-junction", "warn", "T-junction", "the road ends at a T-junction ahead", "Slow down and be ready to give way or stop.",
  lambda: tri(path("M50 80V54M28 54H72", BLK, 9)))
S("side-road", "warn", "Side road", "a side road joins from the right ahead", "Watch for vehicles coming out of the side road.",
  lambda: tri(path("M46 80V40M46 64L66 54", BLK, 8)))
S("staggered-junction", "warn", "Staggered junction", "side roads join from the left and then the right, a short distance apart", "Slow down and watch for traffic from both side roads.",
  lambda: tri(path("M50 80V38M50 66H32M50 52H68", BLK, 7)))
S("bend-right", "warn", "Bend to the right", "the road bends to the right ahead", "Slow down before the bend.",
  lambda: tri(path("M44 80V66Q44 50 62 42", BLK, 9)))
S("double-bend", "warn", "Double bend, first to the left", "there are two bends ahead, the first to the left", "Slow down for the two bends.",
  lambda: tri(path("M58 80V72Q58 62 50 58Q42 54 42 46V36", BLK, 8)))
S("roundabout-ahead", "warn", "Roundabout", "there is a roundabout ahead", "Slow down and be ready to give way to traffic from your right.",
  lambda: tri(circ_arrows(BLK, 50, 60, 12, True, 4, 8)))
S("road-narrows", "warn", "Road narrows on both sides", "the road ahead gets narrower on both sides", "Slow down and watch for oncoming traffic.",
  lambda: tri(path("M36 80V68L44 58V40M64 80V68L56 58V40", BLK, 6)))
S("traffic-signals", "warn", "Traffic signals", "there are traffic lights ahead", "Be ready to stop at the lights.",
  lambda: tri(rect(42, 36, 16, 42, BLK, r=3) + circ(50, 44, 4.5, RED) + circ(50, 57, 4.5, AMB) + circ(50, 70, 4.5, "#1aa64a")))
S("slippery-road", "warn", "Slippery road", "the road may be slippery", "Slow down and avoid harsh braking, steering or acceleration.",
  lambda: tri(car(33, 44, 0.95, BLK, WHT) + path("M38 72C34 76 42 78 38 82M58 72C54 76 62 78 58 82", BLK, 3)))
S("steep-hill-down", "warn", "Steep hill downwards", "a steep downhill gradient is ahead", "Use a lower gear and slow down before the hill.",
  lambda: tri(poly([(30, 60), (70, 78), (30, 78)], BLK) + T(58, 66, "10%", 10)))
S("steep-hill-up", "warn", "Steep hill upwards", "a steep uphill gradient is ahead", "Be ready to change to a lower gear.",
  lambda: tri(poly([(70, 60), (70, 78), (30, 78)], BLK) + T(42, 66, "10%", 10)))
S("children", "warn", "Children going to or from school", "children may be crossing near a school ahead", "Slow down and watch for children.",
  lambda: tri(person(44, 40, 0.85) + person(60, 46, 0.7)))
S("pedestrians", "warn", "Pedestrians in road ahead", "there may be people walking in the road ahead (no footway)", "Slow down and be ready to pass them with plenty of room.",
  lambda: tri(person(52, 37, 0.95)))
S("cycle-route", "warn", "Cycle route ahead", "a cycle route crosses or joins the road ahead", "Watch for cyclists.",
  lambda: tri(bike(36, 72, 0.85)))
S("level-crossing-barrier", "warn", "Level crossing with barrier or gate ahead", "there is a level crossing with a barrier or gate ahead",
  "Slow down and be ready to stop if the lights show or the barriers come down.", lambda: tri(gate(32, 52)))
S("level-crossing-no-barrier", "warn", "Level crossing without barrier or gate ahead", "there is a level crossing without a barrier or gate ahead",
  "Slow down, look both ways and be ready to stop for a train.", lambda: tri(loco(32, 56)))
S("uneven-road", "warn", "Uneven road", "the road surface ahead is uneven", "Slow down to keep control.",
  lambda: tri(path("M26 74Q34 58 42 74Q50 58 58 74Q66 58 74 74", BLK, 6)))
S("ice", "warn", "Risk of ice", "there may be ice on the road", "Slow down and drive gently in cold weather.",
  lambda: tri(flake(50, 60, 15)))
S("road-works", "warn", "Road works", "there are road works ahead", "Slow down, keep to any lower speed limit and watch for workers.",
  lambda: tri(digger(40, 40)))
S("hump-bridge", "warn", "Hump bridge", "there is a hump-back bridge ahead", "Slow down; you may not be able to see over the bridge.",
  lambda: tri(path("M24 78H34Q50 54 66 78H76", BLK, 7)))
S("other-danger", "warn", "Other danger", "there is a danger ahead; a plate below says what it is", "Slow down and look out for the danger shown on the plate.",
  lambda: tri(rect(46, 36, 8, 26, BLK, r=3) + circ(50, 71, 4.5, BLK)))

# ---------------------------------------------------------------- direction and information signs
S("motorway-direction", "info", "Motorway direction sign", "the direction and route on a motorway (blue background)", "Use it to choose your lane and exit early.",
  lambda: box(BLU) + T(50, 46, "M6", 20, WHT) + T(50, 66, "Birmingham", 12, WHT))
S("primary-route", "info", "Primary route direction sign", "the direction on a primary route (green background, yellow route number)", "Use it to plan your route and lane.",
  lambda: box(GRN) + T(50, 46, "A34", 20, YEL) + T(50, 66, "Oxford", 13, WHT))
S("local-route", "info", "Non-primary route direction sign", "the direction on a non-primary or local route (white background, black border)", "Use it to find local places.",
  lambda: box(WHT, BLK) + T(50, 46, "B4009", 17) + T(50, 66, "Watlington", 12))
S("tourist", "info", "Tourist attraction sign", "the way to a tourist attraction (brown background)", "Follow it if you want to visit the attraction.",
  lambda: box(BRN) + T(50, 56, "Castle", 17, WHT))
S("one-way-street", "info", "One-way traffic", "traffic in this road goes only one way, in the direction of the arrow", "Go only in the direction of the arrow.",
  lambda: rect(28, 6, 44, 88, BLU, WHT, 2, 4) + arrow("M50 84V34", (50, 16), 270, 10, 18, WHT))
S("no-through-road", "info", "No through road", "the road is a dead end for vehicles", "Do not drive in unless you plan to turn round.",
  lambda: rect(18, 8, 64, 84, BLU, WHT, 2, 4) + rect(43, 34, 14, 50, WHT, r=0) + rect(28, 18, 44, 14, RED, r=0))
S("parking", "info", "Parking place", "parking is allowed here", "You may park here, keeping to any time limits shown.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 76, "P", 62, WHT))
S("hospital", "info", "Hospital ahead", "there is a hospital ahead", "Follow it if you need a hospital.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 74, "H", 56, WHT))
S("countdown", "info", "Countdown markers", "the distance to the next motorway exit: each bar is about 100 yards", "Move into the left lane in good time if you are leaving.",
  lambda: "".join(rect(12 + 28 * i, 6, 20, 88, BLU, WHT, 1.5, 2) + "".join(path("M%d %dL%d %d" % (14 + 28 * i, 64 - 22 * j, 30 + 28 * i, 52 - 22 * j), WHT, 4) for j in range(3 - i)) for i in range(3)))
S("start-motorway", "info", "Start of motorway", "motorway rules begin here", "Only motorway traffic may go on; learner riders, cyclists and slow vehicles may not.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + rect(18, 22, 64, 6, WHT, r=0) + path("M44 34L36 82M56 34L64 82", WHT, 6) + path("M50 40V48M50 58V66M50 76V82", WHT, 3))
S("end-motorway", "info", "End of motorway", "motorway rules end here", "Be ready for the speed limit and rules of the road ahead.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + rect(18, 22, 64, 6, WHT, r=0) + path("M44 34L36 82M56 34L64 82", WHT, 6) + path("M18 18L82 82", RED, 8))

GROUP_NAMES = {"order": "a sign giving an order", "warn": "a warning sign", "info": "a direction or information sign"}
SHAPE_OF = {"order": "a circle", "warn": "a triangle", "info": "a rectangle"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='road sign'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='four road signs A to D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


# ---------- traffic lights (UK sequence) ----------
LIGHTS = [
    ("red", ["on", None, None], "red", "Stop and wait behind the white stop line."),
    ("red-amber", ["on", "on", None], "red and amber together", "Stop; do not go until green shows."),
    ("green", [None, None, "on"], "green", "Go if the way is clear, giving way to pedestrians who are crossing."),
    ("amber", [None, "on", None], "amber on its own", "Stop at the stop line, unless you have crossed it or are so close that stopping might cause a collision."),
    ("green-arrow", ["on", None, "left"], "red with a green filter arrow", "You may go in the direction of the arrow if the way is clear, even though the main light is red."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic lights'>%s</svg></div>" % light(states, False)


# ---------- road markings (top view; we drive on the left, upwards in the left lane) ----------
CENTRE = {
    "double-solid": ("double solid white lines", "SS", False),
    "solid-your-side": ("double white lines, solid on your side and broken on the other side", "BS", False),
    "broken-your-side": ("double white lines, broken on your side and solid on the other side", "SB", True),
    "hazard": ("a long broken white line with short gaps (a hazard warning line)", "H", True),
    "lane": ("a short broken white line with long gaps (a lane line)", "B", True),
}


def centre_svg(kind):
    """two-lane road; we drive upwards on the LEFT; the centre marking at x 100 (pattern from right to left: index 0 = right line)"""
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        elif p == "H":
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='26 8'/>" % (x, WHT)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#a0522d", r=3) + T(72, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with centre lines'>%s</svg></div>" % g


def may_cross(kind):
    """may you cross or straddle the marking to overtake when it is safe?"""
    return CENTRE[kind][2]
