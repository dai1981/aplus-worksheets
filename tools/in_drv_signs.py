# -*- coding: utf-8 -*-
"""
Indian road signs for the learner's licence (LL) test practice (drv.py in).
Shapes and colours follow IRC 67 (Code of Practice for Road Signs) and the First Schedule of the Motor Vehicles Act (simplified symbols):
mandatory signs are circles (a red ring forbids, a blue disc orders), plus the STOP octagon and the GIVE WAY triangle;
cautionary signs are red-bordered triangles pointing up; informatory signs are blue (or green) rectangles.
India drives on the LEFT: roundabout traffic goes clockwise and the keep-left arrow points down to the left.
  SIGNS[key]: group (mand / caut / info).
"""
import math
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, person, car, bike, truck, light, n
from uk_drv_signs import ring, blue, tri, bar, car_rear, circ_arrows, loco, gate, digger, band
from au_drv_signs import cow

RED, BLU, GRN, BLK, WHT, YEL, AMB, ORG = "#c8102e", "#0b4ea2", "#00704a", "#111", "#fff", "#ffd200", "#ffb000", "#f47b20"


def horn(x, y, col=BLK, s=1.0):
    """an old bulb horn seen from the side, bell at the right"""
    return (circ(x, y, 7 * s, col) + rect(x + 5 * s, y - 2.5 * s, 22 * s, 5 * s, col, r=1)
            + poly([(x + 25 * s, y - 2.5 * s), (x + 38 * s, y - 11 * s), (x + 38 * s, y + 11 * s), (x + 25 * s, y + 2.5 * s)], col))


def no(inner):
    """prohibitory: red ring on white with a red slash"""
    return ring(inner + bar())


def speed(num):
    return ring(T(50, 62, str(num), 34 if num < 100 else 28))


def blue_no(cross=False):
    """no parking (one slash) / no stopping or standing (cross): red ring on a blue disc"""
    g = circ(50, 50, 48, RED) + circ(50, 50, 37, BLU)
    return g + path("M24 24L76 76M76 24L24 76" if cross else "M24 24L76 76", RED, 8)


def rocks():
    return (poly([(62, 40), (78, 80), (40, 80)], BLK) + circ(36, 52, 4.5, BLK) + circ(44, 64, 3.5, BLK) + circ(30, 68, 3, BLK))


def gravel():
    return car(30, 40, 0.95, BLK, WHT) + "".join(circ(x, y, 2.2, BLK) for x, y in ((28, 68), (36, 74), (46, 70), (56, 76), (66, 70), (72, 76)))


def zebra_person():
    g = "".join(rect(26 + 10 * i, 72, 6, 9, BLK, r=0) for i in range(5))
    return g + person(52, 30, 0.85)


def hairpin():
    return path("M40 82V48Q40 32 54 32Q66 32 66 46V58", BLK, 8) + head(66, 70, 90, 12)


def bed():
    return rect(24, 52, 52, 10, WHT, r=2) + rect(24, 40, 8, 30, WHT, r=1) + rect(68, 52, 8, 18, WHT, r=1) + rect(34, 44, 14, 8, WHT, r=4)


def cutlery():
    return (path("M38 24V76M32 24V38Q32 44 38 44Q44 44 44 38V24", WHT, 4, cap="round")
            + path("M62 76V24Q72 34 70 50H62", WHT, 4, fill=WHT, cap="round"))


def cup():
    return (path("M30 40H64V54Q64 70 47 70Q30 70 30 54Z", WHT, 4, fill=WHT) + path("M64 46Q76 46 74 56Q72 62 64 62", WHT, 4)
            + path("M24 78H70", WHT, 4, cap="round") + path("M40 34Q36 28 40 22M50 34Q46 28 50 22", WHT, 3, cap="round"))


def pump():
    return (rect(30, 28, 26, 48, WHT, r=3) + rect(35, 34, 16, 12, BLU, r=1) + path("M56 40H64V68Q64 74 70 72", WHT, 4) + rect(26, 74, 34, 6, WHT, r=1))


def bus():
    return (rect(22, 28, 56, 36, WHT, r=6) + rect(28, 34, 12, 12, BLU, r=1) + rect(44, 34, 12, 12, BLU, r=1) + rect(60, 34, 12, 12, BLU, r=1)
            + circ(34, 66, 6, WHT) + circ(66, 66, 6, WHT))


def bluebox(inner, w=80, h=80):
    x, y = (100 - w) / 2.0, (100 - h) / 2.0
    return rect(x, y, w, h, BLU, WHT, 2, 6) + inner


def wide(fill, h=56):
    y = (100 - h) / 2.0
    return rect(4, y, 92, h, fill, WHT, 2.5, 6)


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- mandatory: stop, give way and prohibitory (red ring)
S("stop", "mand", "Stop", "you must stop completely and go only when the road is clear",
  "Stop completely at the stop line, then go only when it is safe.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("give-way", "mand", "Give Way", "you must give way to traffic on the road you are entering",
  "Slow down, stop if needed, and let traffic on the main road go first.",
  lambda: poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 72)], WHT) + T(50, 34, "GIVE", 11) + T(50, 47, "WAY", 11))
S("no-entry", "mand", "No Entry", "vehicles must not enter the road from this side",
  "Do not drive in; you would be going against the traffic.", lambda: circ(50, 50, 48, RED, WHT, 1.5) + rect(16, 41, 68, 18, WHT, r=1))
S("straight-prohibited", "mand", "Straight Prohibited", "you must not go straight ahead", "Do not go straight; turn left or right.",
  lambda: no(arrow("M50 80V40", (50, 24), 270, 8, 14)))
S("no-left-turn", "mand", "Left Turn Prohibited", "you must not turn left", "Do not turn left; go straight or turn right.",
  lambda: no(arrow("M58 74V50Q58 42 50 42H42", (31, 42), 180, 8, 14)))
S("no-right-turn", "mand", "Right Turn Prohibited", "you must not turn right", "Do not turn right; go straight or turn left.",
  lambda: no(arrow("M42 74V50Q42 42 50 42H58", (69, 42), 0, 8, 14)))
S("no-u-turn", "mand", "U-Turn Prohibited", "you must not make a U-turn", "Do not turn around here; go on to a place where U-turns are allowed.",
  lambda: no(arrow("M60 74V42Q60 30 49 30Q38 30 38 42V56", (38, 66), 90, 7, 13)))
S("no-overtaking", "mand", "Overtaking Prohibited", "you must not overtake other vehicles", "Stay behind the vehicle in front until the restriction ends.",
  lambda: ring(car_rear(25, 37, BLK) + car_rear(53, 37, RED)))
S("horn-prohibited", "mand", "Horn Prohibited", "you must not sound your horn here", "Do not use the horn; this is a silence zone.",
  lambda: no(horn(28, 50)))
S("no-parking", "mand", "No Parking", "you must not park here", "Do not leave your vehicle parked here.", lambda: blue_no(False))
S("no-stopping", "mand", "No Stopping or Standing", "you must not stop or stand your vehicle here, even for a short time",
  "Do not stop at all, not even to drop off or pick up someone.", lambda: blue_no(True))
S("speed-limit", "mand", "Speed Limit", "the maximum speed allowed is the number shown in km/h",
  "Keep at or below the speed shown, and slower when conditions are poor.", lambda: speed(50))
S("pedestrians-prohibited", "mand", "Pedestrians Prohibited", "people must not walk along or across this road", "Do not walk here; use another way.",
  lambda: no(person(54, 22, 1.1)))
S("cycles-prohibited", "mand", "Cycles Prohibited", "bicycles must not use this road", "Do not ride a bicycle here.", lambda: no(bike(32, 64, 0.95)))
S("trucks-prohibited", "mand", "Trucks Prohibited", "goods vehicles (trucks) must not use this road", "Take a truck on another route.",
  lambda: no(truck(24, 40, 1.0)))
S("width-limit", "mand", "Width Limit", "vehicles wider than the width shown must not go on", "Do not go on if your vehicle is wider than shown.",
  lambda: ring(T(50, 58, "2 m", 18) + head(22, 52, 180, 9) + head(78, 52, 0, 9)))
S("height-limit", "mand", "Height Limit", "vehicles taller than the height shown must not go on", "Do not go on if your vehicle is taller than shown.",
  lambda: ring(T(50, 58, "3.5 m", 16) + head(50, 22, 270, 9) + head(50, 80, 90, 9)))
S("load-limit", "mand", "Load Limit", "vehicles heavier than the weight shown must not go on", "Do not go on if your vehicle weighs more than shown.",
  lambda: ring(T(50, 60, "5 t", 24)))
S("restriction-ends", "mand", "Restriction Ends", "the restrictions shown on earlier signs end here",
  "Drive normally again, following the general rules of the road.", lambda: circ(50, 50, 48, WHT, BLK, 1.5) + band())

# ---------------------------------------------------------------- mandatory: compulsory (blue disc)
S("compulsory-ahead", "comp", "Compulsory Ahead Only", "you must go straight ahead", "Go straight; do not turn.",
  lambda: blue(arrow("M50 80V36", (50, 20), 270, 10, 18, WHT)))
S("compulsory-left", "comp", "Compulsory Turn Left", "you must turn left", "Turn left at this point.",
  lambda: blue(arrow("M62 78V52Q62 40 50 40H40", (24, 40), 180, 10, 18, WHT)))
S("compulsory-right", "comp", "Compulsory Turn Right", "you must turn right", "Turn right at this point.",
  lambda: blue(arrow("M38 78V52Q38 40 50 40H60", (76, 40), 0, 10, 18, WHT)))
S("compulsory-keep-left", "comp", "Compulsory Keep Left", "you must keep to the left of the island or obstruction", "Pass on the left side.",
  lambda: blue(arrow("M68 28L40 62", (30, 74), 130, 10, 18, WHT)))
S("ahead-or-right", "comp", "Compulsory Ahead or Turn Right", "you must go straight ahead or turn right", "Go straight or turn right; do not turn left.",
  lambda: blue(arrow("M44 82V30", (44, 16), 270, 9, 15, WHT) + arrow("M44 62Q44 50 58 50H64", (78, 50), 0, 9, 15, WHT)))
S("cycle-track", "comp", "Compulsory Cycle Track", "the track is for bicycles only, and cyclists must use it", "Do not drive a motor vehicle on it.",
  lambda: blue(bike(32, 64, 1.0, WHT)))
S("sound-horn", "comp", "Compulsory Sound Horn", "you must sound your horn here, usually before a blind bend",
  "Sound the horn to warn traffic you cannot see.", lambda: blue(horn(28, 50, WHT)))

# ---------------------------------------------------------------- cautionary (red triangles)
S("right-curve", "caut", "Right Hand Curve", "the road ahead curves to the right", "Slow down before the curve and keep to the left.",
  lambda: tri(path("M42 80V66Q42 50 62 42", BLK, 9)))
S("left-curve", "caut", "Left Hand Curve", "the road ahead curves to the left", "Slow down before the curve and keep to the left.",
  lambda: tri(path("M58 80V66Q58 50 38 42", BLK, 9)))
S("hairpin", "caut", "Right Hair Pin Bend", "the road ahead turns back very sharply to the right", "Slow down a lot and keep left; sound the horn on a blind bend.",
  lambda: tri(hairpin()))
S("reverse-bend", "caut", "Left Reverse Bend", "the road bends first to the left and then to the right", "Slow down and keep left through both bends.",
  lambda: tri(path("M58 80V72Q58 62 50 58Q42 54 42 46V36", BLK, 8)))
S("steep-ascent", "caut", "Steep Ascent", "a steep climb is ahead", "Change to a lower gear in good time.",
  lambda: tri(poly([(70, 60), (70, 78), (30, 78)], BLK) + T(42, 66, "10%", 10)))
S("steep-descent", "caut", "Steep Descent", "a steep downhill slope is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: tri(poly([(30, 60), (70, 78), (30, 78)], BLK) + T(58, 66, "10%", 10)))
S("narrow-road", "caut", "Narrow Road Ahead", "the road ahead becomes narrower", "Slow down and keep well to the left.",
  lambda: tri(path("M36 82V68L44 58V40M64 82V68L56 58V40", BLK, 6)))
S("road-widens", "caut", "Road Widens Ahead", "the road ahead becomes wider", "Keep to your lane and watch for vehicles moving across.",
  lambda: tri(path("M44 82V66L36 56V40M56 82V66L64 56V40", BLK, 6)))
S("narrow-bridge", "caut", "Narrow Bridge", "the bridge ahead is narrower than the road", "Slow down and cross only when the way is clear.",
  lambda: tri(path("M34 82Q42 74 42 64V48Q42 40 34 34M66 82Q58 74 58 64V48Q58 40 66 34", BLK, 6)))
S("slippery", "caut", "Slippery Road", "the road surface may be slippery", "Slow down and avoid sudden braking or steering.",
  lambda: tri(car(33, 44, 0.95, BLK, WHT) + path("M38 72C34 76 42 78 38 82M58 72C54 76 62 78 58 82", BLK, 3)))
S("loose-gravel", "caut", "Loose Gravel", "loose stones on the road may be thrown up and reduce grip", "Slow down and keep well back from the vehicle in front.",
  lambda: tri(gravel()))
S("cycle-crossing", "caut", "Cycle Crossing", "cyclists may cross the road ahead", "Slow down and watch for cyclists.", lambda: tri(bike(36, 72, 0.85)))
S("pedestrian-crossing", "caut", "Pedestrian Crossing", "there is a pedestrian crossing ahead", "Slow down and be ready to stop for people crossing.",
  lambda: tri(zebra_person()))
S("school-ahead", "caut", "School Ahead", "there is a school ahead and children may be crossing", "Slow down and watch for children.",
  lambda: tri(person(44, 40, 0.85) + person(60, 46, 0.7)))
S("men-at-work", "caut", "Men at Work", "road work is going on ahead", "Slow down and give the workers room.", lambda: tri(digger(40, 40)))
S("cattle", "caut", "Cattle", "cattle may be on or crossing the road", "Slow down and be ready to stop for animals.",
  lambda: tri("<g transform='translate(26 50) scale(.9)'>%s</g>" % cow(0, 0)))
S("falling-rocks", "caut", "Falling Rocks", "rocks may fall onto the road from the hillside", "Drive carefully, do not stop under the slope, and watch for rocks.",
  lambda: tri(rocks()))
S("dangerous-dip", "caut", "Dangerous Dip", "there is a dip in the road ahead", "Slow down; the dip may hide vehicles or water.",
  lambda: tri(path("M24 56H36Q50 82 64 56H76", BLK, 7)))
S("hump", "caut", "Hump or Rough Road", "there is a hump (speed breaker) or rough surface ahead", "Slow down to keep control.",
  lambda: tri(path("M24 78H34Q50 54 66 78H76", BLK, 7)))
S("barrier-ahead", "caut", "Barrier Ahead", "there is a barrier across the road ahead (for example a check post or toll)", "Slow down and be ready to stop.",
  lambda: tri(rect(24, 60, 52, 10, WHT, BLK, 2, 1) + rect(30, 60, 8, 10, BLK, r=0) + rect(46, 60, 8, 10, BLK, r=0) + rect(62, 60, 8, 10, BLK, r=0)
              + rect(22, 58, 4, 22, BLK, r=0)))
S("cross-road", "caut", "Cross Road", "another road crosses the road ahead", "Slow down and watch for traffic from both sides.",
  lambda: tri(path("M50 42V82M30 64H70", BLK, 8)))
S("side-road-left", "caut", "Side Road Left", "a side road joins from the left ahead", "Watch for vehicles coming out of the side road.",
  lambda: tri(path("M54 82V40M54 64L34 54", BLK, 8)))
S("y-intersection", "caut", "Y-Intersection", "the road ahead divides into two branches", "Slow down and choose your branch in good time.",
  lambda: tri(path("M50 82V62L34 42M50 62L66 42", BLK, 8)))
S("t-intersection", "caut", "T-Intersection", "the road ahead ends and joins a road going left and right", "Slow down and be ready to give way or stop.",
  lambda: tri(path("M50 82V54M28 54H72", BLK, 9)))
S("staggered", "caut", "Staggered Intersection", "side roads join first from one side and then from the other", "Slow down and watch for traffic from both side roads.",
  lambda: tri(path("M50 82V38M50 66H32M50 52H68", BLK, 7)))
S("roundabout", "caut", "Roundabout", "there is a roundabout ahead, where traffic goes clockwise", "Slow down and give way to traffic already on the roundabout.",
  lambda: tri(circ_arrows(BLK, 50, 60, 12, True, 4, 8)))
S("gap-in-median", "caut", "Gap in Median", "there is a gap in the divider (median) ahead, where vehicles may cross or turn", "Slow down and watch for vehicles crossing or turning.",
  lambda: tri(rect(46, 38, 8, 14, BLK, r=1) + rect(46, 68, 8, 14, BLK, r=1) + path("M30 60H40M60 60H70", BLK, 3)))
S("guarded-crossing", "caut", "Guarded Railway Crossing", "there is a railway level crossing ahead with gates or barriers", "Slow down and be ready to stop when the gates close.",
  lambda: tri(gate(32, 52)))
S("unguarded-crossing", "caut", "Unguarded Railway Crossing", "there is a railway level crossing ahead with no gates or barriers",
  "Stop, look and listen in both directions, and cross only when no train is coming.", lambda: tri(loco(32, 56)))
S("signal-ahead", "caut", "Traffic Signal Ahead", "there are traffic lights ahead", "Be ready to stop at the lights.",
  lambda: tri(rect(42, 36, 16, 42, BLK, r=3) + circ(50, 44, 4.5, RED) + circ(50, 57, 4.5, AMB) + circ(50, 70, 4.5, "#1aa64a")))

# ---------------------------------------------------------------- informatory (blue / green)
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital; avoid using the horn near it.", lambda: bluebox(T(50, 70, "H", 50, WHT)))
S("first-aid", "info", "First Aid Post", "a first aid post is nearby", "Follow it if someone needs first aid.",
  lambda: bluebox(rect(28, 28, 44, 44, WHT, r=2) + rect(44, 32, 12, 36, RED, r=0) + rect(32, 44, 36, 12, RED, r=0)))
S("petrol-pump", "info", "Petrol Pump", "a petrol pump (fuel station) is nearby", "Follow it if you need fuel.", lambda: bluebox(pump()))
S("eating-place", "info", "Eating Place", "a place to eat (a restaurant or dhaba) is nearby", "Follow it if you want a meal.", lambda: bluebox(cutlery()))
S("light-refreshment", "info", "Light Refreshment", "tea, coffee or snacks are available nearby", "Follow it if you want a short break and a drink.",
  lambda: bluebox(cup()))
S("resting-place", "info", "Resting Place", "a place to rest is nearby", "Use it to rest when you feel tired on a long drive.", lambda: bluebox(bed()))
S("parking", "info", "Parking", "parking is allowed here (a parking place)", "You may park here, following any time limits.",
  lambda: bluebox(T(50, 72, "P", 54, WHT)))
S("bus-stop", "info", "Bus Stop", "a bus stop is here", "Do not park in the bus bay; watch for passengers getting on and off.", lambda: bluebox(bus()))
S("no-through-road", "info", "No Through Road", "the road is closed at the far end and does not lead anywhere", "Do not drive in unless you plan to turn back.",
  lambda: bluebox(rect(43, 46, 14, 34, WHT, r=0) + rect(28, 26, 44, 14, RED, r=0)))
S("direction-highway", "info", "Direction Sign (Highway)", "the direction and distance to places on a national highway or expressway (green background)",
  "Use it to choose your route and lane early.",
  lambda: wide(GRN) + T(42, 44, "Jaipur", 13, WHT) + T(42, 63, "148 km", 12, WHT) + poly([(78, 44), (88, 52), (78, 60)], WHT))
S("direction-city", "info", "Direction Sign (City Road)", "the direction to places and roads on other roads and in towns (blue background)",
  "Use it to find your way in town.",
  lambda: wide(BLU) + T(42, 44, "Station Rd", 11, WHT) + T(42, 63, "City Centre", 10, WHT) + poly([(78, 44), (88, 52), (78, 60)], WHT))

GROUP_NAMES = {"mand": "a mandatory (prohibitory) sign: something you must not do or a limit you must obey",
               "comp": "a mandatory (compulsory) sign: something you must do", "caut": "a cautionary (warning) sign: a hazard ahead",
               "info": "an informatory sign: information or directions"}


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


# ---------- centre lines (top view; we drive on the LEFT, upwards in the left lane) ----------
CENTRE = {
    "broken-white": ("a single broken white line", ["Wb"], True),
    "solid-yellow": ("a single continuous yellow line", ["Ys"], False),
    "double-yellow": ("two continuous yellow lines", ["Ys", "Ys"], False),
    "solid-your-side": ("two lines: continuous yellow on your side and broken white on the far side", ["Wb", "Ys"], False),
    "broken-your-side": ("two lines: broken white on your side and continuous yellow on the far side", ["Ys", "Wb"], True),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        col = YEL if p[0] == "Y" else WHT
        if p[1] == "s":
            g += path("M%d 0V160" % x, col, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, col)
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#a0522d", r=3) + T(72, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with centre lines'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


# ---------- number plates ----------
PLATES = [
    ("white", "black", "a private (non-transport) vehicle", "White plate, black letters: a private car or two-wheeler used for personal travel."),
    ("yellow", "black", "a commercial (transport) vehicle, such as a taxi or truck", "Yellow plate, black letters: a transport vehicle used to carry passengers or goods for hire."),
    ("green", "white", "a private electric vehicle", "Green plate, white letters: a battery-electric vehicle for private use."),
    ("green", "yellow", "a commercial electric vehicle", "Green plate, yellow letters: a battery-electric vehicle used for hire (a transport vehicle)."),
    ("black", "yellow", "a self-drive rental vehicle", "Black plate, yellow letters: a vehicle rented out to be driven by the customer (self-drive rental)."),
    ("blue", "white", "a vehicle of a foreign embassy or consulate", "Blue plate, white letters: a vehicle used by foreign diplomats."),
]
PCOL = {"white": "#fff", "yellow": "#ffd200", "green": "#1f8a4c", "black": "#111", "blue": "#1f5fbf"}


def plate_svg(bg, fg, txt="KA 01 AB 2345"):
    g = rect(4, 6, 192, 48, PCOL[bg], "#333", 2.5, 6) + T(100, 40, txt, 22, PCOL[fg], spacing=1)
    return "<div class='qfig'><svg viewBox='0 0 200 60' width='240' role='img' aria-label='vehicle number plate'>%s</svg></div>" % g


# ---------- milestones ----------
STONES = [("yellow", "a National Highway"), ("green", "a State Highway"), ("black", "a major district road"),
          ("orange", "a village road (for example one built under the rural roads programme)")]
SCOL = {"yellow": "#ffd200", "green": "#1f8a4c", "black": "#111", "orange": "#f47b20"}


def stone_svg(col, town="Agra", km=24):
    g = (path("M20 110V40Q20 6 50 6Q80 6 80 40V110Z", "#555", 2, "#fff")
         + path("M20 40Q20 6 50 6Q80 6 80 40Z", "#555", 2, SCOL[col]) + T(50, 66, town, 13) + T(50, 88, str(km), 18))
    return "<div class='qfig'><svg viewBox='0 0 100 114' width='110' role='img' aria-label='milestone by the road'>%s</svg></div>" % g
