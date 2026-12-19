# -*- coding: utf-8 -*-
"""
Philippine road signs for the LTO written exam practice (drv.py ph).
Shapes and colors follow the DPWH Highway Safety Design Standards, Part 2: Road Signs and Pavement Markings (simplified symbols):
regulatory signs are white discs with a red border (a red bar across the symbol forbids it), plus the STOP octagon and the GIVE WAY triangle;
warning signs are yellow diamonds with black symbols; guide signs are green (directions) and blue (services).
The Philippines drives on the RIGHT: roundabout traffic goes counterclockwise.
  SIGNS[key]: group (reg / warn / info).
"""
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, diamond, plate, wide, person, truck, car, bike, light, n, _turn_symbol, _curve, _round
from uk_drv_signs import ring, bar
from ca_drv_signs import crossbuck, digger

RED, BLU, GRN, BLK, WHT, YEL = "#c8102e", "#0b4ea2", "#00704a", "#111", "#fff", "#ffcc00"


def no(inner):
    """prohibitory: white disc with a red border and a red bar across the symbol"""
    return ring(inner + bar())


def speed(num):
    return ring(T(50, 62, str(num), 34 if num < 100 else 28))


def textplate(lines, border=RED, fill=WHT, col=BLK, size=10):
    g = rect(6, 14, 88, 72, fill, border, 4, 6)
    y0 = 50 - 7 * (len(lines) - 1)
    for i, t in enumerate(lines):
        g += T(50, y0 + 14 * i + 4, t, size, col)
    return g


def jeep(x, y, s=1.0, col=BLK):
    """a passenger jeepney seen from the side"""
    return (rect(x, y + 8 * s, 46 * s, 16 * s, col, r=3) + rect(x + 6 * s, y, 34 * s, 10 * s, col, r=2)
            + circ(x + 10 * s, y + 26 * s, 5 * s, col) + circ(x + 36 * s, y + 26 * s, 5 * s, col)
            + "".join(rect(x + (9 + 8 * i) * s, y + 2 * s, 5 * s, 5 * s, WHT, r=1) for i in range(4)))


def water():
    return (car(32, 26, 0.9) + path("M18 62Q26 56 34 62T50 62T66 62T82 62", BLK, 4) + path("M22 74Q30 68 38 74T54 74T70 74", BLK, 4))


def landslide():
    return poly([(24, 78), (24, 30), (40, 42), (52, 60), (66, 70), (78, 78)], BLK) + circ(64, 52, 5, BLK) + circ(74, 62, 4, BLK) + circ(56, 44, 3.5, BLK)


def hump():
    return path("M20 66H34Q50 40 66 66H80", BLK, 7)


def bluebox(inner):
    return rect(10, 10, 80, 80, BLU, WHT, 2, 6) + inner


def pump():
    return rect(30, 28, 26, 48, WHT, r=3) + rect(35, 34, 16, 12, BLU, r=1) + path("M56 40H64V68Q64 74 70 72", WHT, 4) + rect(26, 74, 34, 6, WHT, r=1)


def cutlery():
    return (path("M38 24V76M32 24V38Q32 44 38 44Q44 44 44 38V24", WHT, 4, cap="round")
            + path("M62 76V24Q72 34 70 50H62", WHT, 4, fill=WHT, cap="round"))


def bed():
    return rect(24, 52, 52, 10, WHT, r=2) + rect(24, 40, 8, 30, WHT, r=1) + rect(68, 52, 8, 18, WHT, r=1) + rect(34, 44, 14, 8, WHT, r=4)


def phone():
    return rect(38, 22, 24, 56, WHT, r=4) + rect(42, 28, 16, 36, BLU, r=1) + circ(50, 71, 3, BLU)


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- regulatory
S("stop", "reg", "Stop", "you must stop completely and go only when the way is clear",
  "Stop completely at the stop line, give way to traffic and pedestrians, then go when it is safe.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("give-way", "reg", "Give Way", "you must let traffic on the road you are entering go first",
  "Slow down, stop if you need to, and let traffic with the right of way go first.",
  lambda: poly([(2, 6), (98, 6), (50, 94)], RED, WHT, 1.5) + poly([(22, 17), (78, 17), (50, 66)], WHT) + T(50, 33, "GIVE", 10, BLK) + T(50, 45, "WAY", 10, BLK))
S("no-entry", "reg", "No Entry", "vehicles must not enter the road from this side",
  "Do not drive in; you would be going against traffic.", lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1))
S("no-left-turn", "reg", "No Left Turn", "you must not turn left", "Do not turn left; go straight or turn right.", lambda: no(_turn_symbol("left")))
S("no-right-turn", "reg", "No Right Turn", "you must not turn right", "Do not turn right; go straight or turn left.", lambda: no(_turn_symbol("right")))
S("no-u-turn", "reg", "No U-Turn", "you must not make a U-turn", "Do not turn around here; go on to a place where U-turns are allowed.",
  lambda: no(_turn_symbol("u")))
S("no-overtaking", "reg", "No Overtaking", "you must not overtake other vehicles",
  "Stay behind the vehicle in front until the no-overtaking zone ends.", lambda: no(car(18, 40, 0.55) + car(50, 40, 0.55, RED)))
S("no-horn", "reg", "No Blowing of Horn", "you must not sound your horn in this area", "Do not use your horn here; it is usually near a hospital or school.",
  lambda: no(poly([(28, 44), (40, 44), (60, 32), (60, 68), (40, 56), (28, 56)], BLK)))
S("no-parking", "reg", "No Parking", "you must not leave your vehicle parked here", "You may stop briefly to load or unload, but do not park.",
  lambda: no(T(50, 66, "P", 40)))
S("no-stopping", "reg", "No Stopping Anytime", "you must not stop your vehicle here at any time, even briefly",
  "Do not stop here, not even to pick up or drop off passengers.", lambda: textplate(["NO", "STOPPING", "ANYTIME"], size=11))
S("no-loading", "reg", "No Loading and Unloading", "vehicles must not stop here to pick up or drop off passengers or goods",
  "Do not stop here to let passengers on or off; use a loading zone.", lambda: textplate(["NO LOADING", "AND", "UNLOADING"], size=10))
S("speed-limit", "reg", "Speed Limit", "the maximum speed allowed is the number shown in km/h",
  "Keep at or below that speed, and drive slower when conditions are poor.", lambda: speed(40))
S("no-pedestrians", "reg", "Pedestrians Not Allowed", "people must not walk along or across this road",
  "If you are walking, use the footbridge or underpass instead.", lambda: no(person(52, 22, 1.0)))
S("no-bicycles", "reg", "No Bicycles", "bicycles must not use this road", "Do not ride a bicycle here.", lambda: no(bike(32, 64, 0.95)))
S("no-trucks", "reg", "No Trucks", "trucks must not use this road", "Drive a truck on another route.", lambda: no(truck(24, 40, 1.0)))
S("no-jeepneys", "reg", "No Jeepneys", "jeepneys must not use this road", "Jeepney drivers must use another route.", lambda: no(jeep(26, 36, 1.05)))
S("one-way", "reg", "One Way", "traffic on this road moves only in the direction of the arrow", "Drive or turn only in the direction the arrow points.",
  lambda: wide(BLK, 40, WHT) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], WHT) + T(43, 54.5, "ONE WAY", 10.5, BLK))
S("keep-right", "reg", "Keep Right", "you must pass the island or obstruction on its right side", "Keep to the right of the island.",
  lambda: plate() + rect(36, 46, 14, 34, BLK, r=7) + arrow("M38 32Q60 34 62 56V60", (62, 72), 90, 6, 12))
S("left-turner-give-way", "reg", "Left Turner Must Give Way", "a driver turning left must let oncoming traffic go first",
  "Wait for a safe gap in oncoming traffic before you turn left.", lambda: textplate(["LEFT TURNER", "MUST", "GIVE WAY"], size=10))
S("no-right-on-red", "reg", "No Right Turn on Red", "you must not turn right while the light is red",
  "Wait for the green light before you turn right.", lambda: textplate(["NO RIGHT TURN", "ON RED", "SIGNAL"], size=9.5))
S("right-anytime", "reg", "Turn Right Anytime with Care", "you may turn right at any time, even on a red light, but you must take care",
  "Turn right carefully, giving way to pedestrians and traffic.", lambda: textplate(["TURN RIGHT", "ANYTIME", "WITH CARE"], border=BLK, size=10))
S("height-limit", "reg", "Height Limit", "vehicles taller than the height shown must not go on", "Do not go on if your vehicle is taller than shown.",
  lambda: ring(T(50, 60, "4.0m", 22) + path("M50 22V30M50 70V78", BLK, 4)))
S("load-limit", "reg", "Load Limit", "vehicles heavier than the weight shown must not go on", "Do not go on if your vehicle weighs more than shown.",
  lambda: ring(T(50, 62, "10t", 26)))
S("do-not-block", "reg", "Do Not Block Intersection", "you must not stop inside the marked intersection or box", "Wait before the box until there is room to get through.",
  lambda: textplate(["DO NOT BLOCK", "INTER-", "SECTION"], size=10))

# ---------------------------------------------------------------- warning (yellow diamonds)
S("curve-right", "warn", "Curve to the Right", "the road ahead curves to the right", "Slow down before the curve and keep to your lane.",
  lambda: diamond() + _curve("right"))
S("curve-left", "warn", "Curve to the Left", "the road ahead curves to the left", "Slow down before the curve and keep to your lane.",
  lambda: diamond() + _curve("left"))
S("sharp-turn", "warn", "Sharp Turn", "the road makes a sharp turn ahead", "Slow down a lot before the turn.", lambda: diamond() + _curve("right", True))
S("winding", "warn", "Winding Road", "a series of curves is ahead", "Slow down and keep to your lane through the curves.",
  lambda: diamond() + arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12))
S("crossroad", "warn", "Crossroad", "another road crosses the road ahead", "Slow down and watch for traffic from both sides.",
  lambda: diamond() + path("M50 82V18M18 50H82", BLK, 9))
S("side-road", "warn", "Side Road", "a side road joins from the right ahead", "Watch for vehicles coming out of the side road.",
  lambda: diamond() + path("M44 82V18M44 46L76 30", BLK, 8))
S("t-junction", "warn", "T-Junction", "the road ends ahead and you must turn left or right", "Slow down and be ready to give way or stop.",
  lambda: diamond() + path("M50 82V36M20 36H80", BLK, 9))
S("roundabout", "warn", "Roundabout Ahead", "a roundabout is ahead, where traffic moves counterclockwise",
  "Slow down and give way to vehicles already in the roundabout.", lambda: diamond() + _round())
S("signal-ahead", "warn", "Traffic Lights Ahead", "traffic lights are ahead", "Be ready to stop at the lights.",
  lambda: diamond() + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("stop-ahead", "warn", "Stop Sign Ahead", "a STOP sign is ahead", "Slow down and be ready to stop.",
  lambda: diamond() + "<g transform='translate(36 20) scale(.28)'>%s</g>" % octagon() + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("two-way", "warn", "Two-Way Traffic", "traffic ahead moves in both directions on the same road", "Keep right; vehicles will come toward you.",
  lambda: diamond() + arrow("M60 80V36", (60, 24), 270, 6, 12) + arrow("M40 20V64", (40, 76), 90, 6, 12))
S("merge", "warn", "Merging Traffic", "traffic from another lane or road will join your lane ahead", "Watch for merging vehicles and adjust your speed.",
  lambda: diamond() + arrow("M44 84V34", (44, 22), 270, 8, 15) + path("M66 76Q60 64 46 58", BLK, 6))
S("road-narrows", "warn", "Road Narrows", "the road ahead becomes narrower", "Slow down and keep to the right.",
  lambda: diamond() + path("M34 84V62L44 44V16M66 84V62L56 44V16", BLK, 5))
S("narrow-bridge", "warn", "Narrow Bridge", "the bridge ahead is narrower than the road", "Slow down and cross only when the way is clear.",
  lambda: diamond() + path("M30 84Q40 74 40 60V40Q40 26 30 16M70 84Q60 74 60 60V40Q60 26 70 16", BLK, 6))
S("slippery", "warn", "Slippery When Wet", "the road may be slippery, especially when wet", "Slow down; avoid sudden braking, accelerating or steering.",
  lambda: diamond() + car(32, 24, 1.0) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4))
S("pedestrian-crossing", "warn", "Pedestrian Crossing Ahead", "a pedestrian crossing is ahead", "Slow down and be ready to stop for people crossing.",
  lambda: diamond() + person(54, 22, 1.05))
S("school-zone", "warn", "School Zone", "there is a school ahead and children may be crossing", "Slow down to the school zone speed and watch for children.",
  lambda: diamond() + person(40, 30, 0.85) + person(62, 38, 0.7))
S("men-working", "warn", "Men Working", "road work is going on ahead", "Slow down, follow the flagman and give the workers room.",
  lambda: diamond() + digger(40, 28))
S("railway-ahead", "warn", "Railway Crossing Ahead", "a railway crossing is ahead", "Slow down, look and listen, and be ready to stop for a train.",
  lambda: diamond() + path("M30 30L70 70M70 30L30 70", BLK, 8))
S("hump", "warn", "Road Hump", "there is a road hump (speed bump) ahead", "Slow down before the hump to keep control.", lambda: diamond() + hump())
S("flood", "warn", "Flood-Prone Area", "the road ahead may be flooded after heavy rain", "Slow down, and do not drive into deep or fast water.",
  lambda: diamond() + water())
S("landslide", "warn", "Landslide-Prone Area", "rocks and soil may slide onto the road", "Drive carefully, watch for fallen rocks and do not stop under the slope.",
  lambda: diamond() + landslide())
S("steep-descent", "warn", "Steep Descent", "a steep downhill slope is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: diamond() + poly([(22, 52), (74, 74), (26, 74)], BLK) + "<g transform='translate(27 37) rotate(23)'>%s</g>" % truck(0, 0, 0.66))
S("cattle", "warn", "Animal Crossing", "farm animals such as carabao or cattle may be on the road", "Slow down and be ready to stop for animals.",
  lambda: diamond() + rect(28, 40, 36, 18, BLK, r=6) + rect(60, 34, 14, 12, BLK, r=4) + "".join(rect(x, 56, 4, 16, BLK, r=1) for x in (30, 38, 52, 58)))
S("bicycle", "warn", "Bicycle Crossing", "cyclists may cross or ride on the road ahead", "Slow down and give cyclists room.",
  lambda: diamond() + bike(34, 62, 1.0))

# ---------------------------------------------------------------- guide and information (green, blue)
S("direction", "info", "Direction Sign", "the direction and distance to towns and cities", "Use it to plan your route and choose your lane early.",
  lambda: wide(GRN, 56, WHT) + T(44, 45, "Malolos", 12, WHT) + T(44, 64, "12 km", 11, WHT) + poly([(80, 46), (88, 54), (80, 62)], WHT))
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital; avoid using your horn near it.",
  lambda: bluebox(T(50, 72, "H", 54, WHT)))
S("gas", "info", "Gas Station", "a gas station is nearby", "Follow it if you need fuel.", lambda: bluebox(pump()))
S("food", "info", "Restaurant", "a place to eat is nearby", "Follow it if you want a meal.", lambda: bluebox(cutlery()))
S("lodging", "info", "Lodging", "a hotel or place to stay is nearby", "Follow it if you need a place to stay overnight.", lambda: bluebox(bed()))
S("telephone", "info", "Telephone", "a telephone is available nearby", "Follow it if you need to make a call.", lambda: bluebox(phone()))
S("parking", "info", "Parking Area", "you may park in this area", "Park here, following any time limits shown.", lambda: bluebox(T(50, 72, "P", 54, WHT)))
S("loading-zone", "info", "Loading and Unloading Zone", "vehicles may stop here briefly to pick up or drop off passengers",
  "Stop here only to let passengers on or off, then move on.", lambda: textplate(["LOADING AND", "UNLOADING", "ZONE"], border=BLK, size=9.5))
S("expressway", "info", "Expressway Entrance", "the road ahead is an expressway with special rules", "Check that your vehicle is allowed, and keep to the expressway speed limits.",
  lambda: wide(GRN, 56, WHT) + T(50, 48, "EXPRESSWAY", 12, WHT) + T(50, 66, "ENTRANCE", 10, WHT))

GROUP_NAMES = {"reg": "a regulatory sign: a rule you must obey", "warn": "a warning sign: a hazard ahead",
               "info": "a guide or information sign: directions or services"}


def keys(group=None):
    return [k for k, v in SIGNS.items() if group is None or v["group"] == group]


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='road sign'>%s</svg></div>" % (size, sign(key))


def board(ks):
    W = 110 * len(ks) - 10
    g = []
    for i, k in enumerate(ks):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='four road signs A to D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def speed_svg(num):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='speed limit sign'>%s</svg></div>" % speed(num)


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic lights'>%s</svg></div>" % light(states, flash)


# ---------- center lines (top view; we drive on the RIGHT, upwards in the right lane) ----------
CENTRE = {
    "broken-white": ("a single broken white line", ["Wb"], True),
    "solid-yellow": ("a single solid yellow line", ["Ys"], False),
    "double-yellow": ("two solid yellow lines", ["Ys", "Ys"], False),
    "solid-your-side": ("two lines: solid yellow on your side and broken white on the far side", ["Wb", "Ys"], False),
    "broken-your-side": ("two lines: broken white on your side and solid yellow on the far side", ["Ys", "Wb"], True),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [96, 104]
    for x, p in zip(xs, pat):
        col = YEL if p[0] == "Y" else WHT
        if p[1] == "s":
            g += path("M%d 0V160" % x, col, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, col)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3) + T(128, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with center lines'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


# ---------- license plates ----------
PLATES = [
    ("white", "black", "a private vehicle", "White plate, black characters: a private vehicle used by its owner, not for hire."),
    ("yellow", "black", "a public utility vehicle (for hire), such as a jeepney, taxi or bus", "Yellow plate, black characters: a vehicle for hire that carries paying passengers or goods."),
    ("white", "red", "a government vehicle", "White plate, red characters: a vehicle owned by a government office."),
]
PCOL = {"white": "#fff", "yellow": "#ffd200", "black": "#111", "red": "#c8102e"}


def plate_svg(bg, fg, txt="NBC 1234"):
    g = rect(4, 6, 192, 48, PCOL[bg], "#333", 2.5, 6) + T(100, 42, txt, 24, PCOL[fg], spacing=2)
    return "<div class='qfig'><svg viewBox='0 0 200 60' width='240' role='img' aria-label='vehicle license plate'>%s</svg></div>" % g
