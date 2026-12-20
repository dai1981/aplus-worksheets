# -*- coding: utf-8 -*-
"""
South African road signs for the K53 learner's licence test practice (drv.py za).
Shapes and colours follow the SADC Road Traffic Signs Manual used in South Africa (simplified symbols):
red octagon = stop, red-bordered triangle pointing down = yield, red ring = command or restriction (speed limit, keep left),
red ring and slash = prohibited, red-bordered triangle pointing up = warning, yellow background = temporary sign,
blue = freeway direction signs, green = other main routes, white with a blue border = local directions, brown = tourism.
South Africa drives on the left: traffic circles go clockwise and keep-left signs point down to the left.
  SIGNS[key]: group (reg / warn / temp / info).
"""
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, plate, wide, person, truck, car, bike, n, _turn_symbol, _curve, light
from nz_drv_signs import round_cw, words, cow, digger
from ie_drv_signs import deer

RED, YEL, GRN, BLU, BRN, BLK, WHT = "#c8102e", "#ffcc00", "#00704a", "#0b4ea2", "#6b3e1e", "#111", "#fff"


def ring(inner, fill=WHT):
    """white (or yellow) disc with a red border: a command or a restriction"""
    return circ(50, 50, 46, fill, RED, 8) + inner


def no(inner, fill=WHT):
    """red ring with a red slash over a symbol: prohibited"""
    return circ(50, 50, 46, fill, RED, 8) + inner + path("M20 20L80 80", RED, 8)


def tri(inner, fill=WHT):
    """warning sign: red-bordered triangle pointing up; the symbol is drawn for a 100 x 100 box and moved down into the triangle"""
    return (poly([(50, 5), (96, 89), (4, 89)], fill, RED, 9)
            + "<g transform='translate(14 24) scale(.72)'>%s</g>" % inner)


def speed(num, fill=WHT):
    return circ(50, 50, 46, fill, RED, 9) + T(50, 61, str(num), 34 if num < 100 else 28)


def yield_tri():
    return poly([(2, 8), (98, 8), (50, 94)], RED, WHT, 1.5) + poly([(20, 17), (80, 17), (50, 70)], WHT)


def hump():
    return path("M10 70H34Q50 40 66 70H90", BLK, 7)


def kudu(x, y):
    return deer(x, y)


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- regulatory: control signs
S("stop", "reg", "Stop", "stop completely at the stop line and go only when it is safe",
  "Stop at the stop line, check all around, yield to traffic that has right of way and go when it is safe.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("four-way-stop", "reg", "4-Way Stop", "every approach to the intersection has a stop sign; vehicles go in the order in which they stopped",
  "Stop at the line, then go in turn: the first vehicle to stop is the first to go.",
  lambda: octagon() + T(50, 50, "STOP", 21, WHT) + T(50, 70, "4-WAY", 12, WHT))
S("yield", "reg", "Yield", "yield the right of way to traffic and pedestrians on the road you are entering",
  "Slow down, stop if you need to, and let traffic on the other road go first.", lambda: yield_tri())
S("yield-pedestrians", "reg", "Yield to Pedestrians", "yield to pedestrians crossing the road", "Slow down and let pedestrians cross first.",
  lambda: yield_tri() + "<g transform='translate(31 12) scale(.42)'>%s</g>" % person(45, 20, 1.0))
S("no-entry", "reg", "No Entry", "vehicles must not enter the road from this direction",
  "Do not drive in; you would be going against the traffic.", lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1))
S("one-way", "reg", "One-Way Roadway", "traffic on this road moves only in the direction of the arrow", "Drive or turn only in the direction the arrow points.",
  lambda: wide(WHT, 40) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], BLK))
# ---------------------------------------------------------------- regulatory: command signs
S("keep-left", "reg", "Keep Left", "pass to the left of the island or obstruction", "Drive on the left side of the island.",
  lambda: ring(arrow("M66 28L40 62", (32, 72), 128, 8, 16)))
S("turn-left", "reg", "Turn Left", "traffic must turn left at this point", "Turn left; do not go straight or turn right.",
  lambda: ring(arrow("M62 74V52Q62 40 50 40H40", (28, 40), 180, 8, 16)))
S("straight-only", "reg", "Proceed Straight Only", "traffic must go straight ahead at the next intersection", "Go straight on; do not turn.",
  lambda: ring(arrow("M50 80V38", (50, 24), 270, 9, 18)))
S("pedestrians-only", "reg", "Pedestrians Only", "the road or path is only for pedestrians", "Do not drive a vehicle on it.",
  lambda: ring(person(52, 22, 1.1)))
# ---------------------------------------------------------------- regulatory: prohibition and restriction signs
S("speed-limit", "reg", "Speed Limit", "the highest legal speed on this road in good conditions", "Keep at or below this speed, and slower when conditions are poor.",
  lambda: speed(80))
S("no-left-turn", "reg", "Left Turn Prohibited", "left turns are not allowed", "Do not turn left here; go straight or turn right.", lambda: no(_turn_symbol("left")))
S("no-right-turn", "reg", "Right Turn Prohibited", "right turns are not allowed", "Do not turn right here; go straight or turn left.", lambda: no(_turn_symbol("right")))
S("no-u-turn", "reg", "U-Turn Prohibited", "U-turns are not allowed", "Do not turn around here; find a place where a U-turn is allowed and safe.", lambda: no(_turn_symbol("u")))
S("no-overtaking", "reg", "No Overtaking", "you must not overtake other motor vehicles", "Stay behind the vehicle in front until the restriction ends.",
  lambda: ring(car(14, 38, 0.8, BLK, WHT) + car(52, 38, 0.8, RED, WHT)))
S("no-parking", "reg", "Parking Prohibited", "you must not park here", "Do not park; you may stop briefly to pick up or set down passengers.",
  lambda: no(T(50, 63, "P", 38)))
S("no-trucks", "reg", "Goods Vehicles Prohibited", "goods vehicles must not use this road", "Drive a truck on another route.", lambda: no(truck(26, 40, 1.0)))
S("no-pedestrians", "reg", "Pedestrians Prohibited", "pedestrians must not use this road", "Pedestrians must use another route.", lambda: no(person(52, 22, 1.0)))
S("bus-lane", "reg", "Reserved Lane: Buses and Minibus Taxis", "the lane is reserved for buses and minibus taxis during the times shown",
  "Do not drive a car in the lane during its hours, except to cross it when turning.",
  lambda: plate() + circ(50, 36, 18, WHT, RED, 4) + rect(38, 28, 24, 14, BLK, r=2) + T(50, 70, "06:00-09:00", 8.5) + T(50, 82, "MON-FRI", 8.5))
S("stop-go-stop", "reg", "Stop/Go Control (STOP side)", "a flagman is stopping traffic at roadworks", "Stop and wait until the sign is turned to GO.",
  lambda: circ(50, 50, 46, RED, WHT, 2) + T(50, 58, "STOP", 22, WHT))

# ---------------------------------------------------------------- warning (red-bordered triangles)
S("bend-left", "warn", "Curve to the Left", "the road ahead curves to the left", "Slow down before the curve and keep left in your lane.",
  lambda: tri(_curve("left")))
S("bend-right", "warn", "Curve to the Right", "the road ahead curves to the right", "Slow down before the curve and keep left in your lane.",
  lambda: tri(_curve("right")))
S("winding", "warn", "Winding Road", "a series of curves is ahead", "Slow down and keep left in your lane through the curves.",
  lambda: tri(arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12)))
S("crossroad", "warn", "Crossroad Ahead", "another road crosses the road ahead", "Slow down and watch for traffic from both sides.",
  lambda: tri(path("M50 82V18M18 50H82", BLK, 9)))
S("side-road", "warn", "Side Road Junction", "a side road joins from the left ahead", "Watch for vehicles coming out of the side road.",
  lambda: tri(path("M56 82V18", BLK, 10) + path("M56 46L24 46", BLK, 5)))
S("t-junction", "warn", "T-Junction Ahead", "the road ends ahead at a T-junction", "Slow down and be ready to yield or stop.",
  lambda: tri(path("M50 82V36", BLK, 6) + path("M20 36H80", BLK, 10)))
S("traffic-circle", "warn", "Traffic Circle Ahead", "a traffic circle is ahead, where traffic moves clockwise", "Slow down and be ready to yield to traffic from your right.",
  lambda: tri(round_cw(50, 50, 18, 5, 11)))
S("signal-ahead", "warn", "Traffic Signal Ahead", "a robot (traffic signal) is ahead", "Be ready to stop at the robot.",
  lambda: tri(rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a")))
S("stop-ahead", "warn", "Stop Control Ahead", "a stop sign is ahead", "Slow down and be ready to stop.",
  lambda: tri("<g transform='translate(30 20) scale(.4)'>%s</g>" % octagon()))
S("yield-ahead", "warn", "Yield Control Ahead", "a yield sign is ahead", "Slow down and be ready to yield.",
  lambda: tri(poly([(30, 26), (70, 26), (50, 62)], RED) + poly([(39, 31), (61, 31), (50, 51)], WHT)))
S("pedestrian-crossing", "warn", "Pedestrian Crossing Ahead", "a pedestrian crossing is ahead", "Slow down and be ready to stop for pedestrians.",
  lambda: tri(person(54, 22, 1.05)))
S("children", "warn", "Children Ahead", "children may be on or near the road, for example near a school", "Slow down and watch for children.",
  lambda: tri(person(42, 28, 0.85) + person(62, 34, 0.7)))
S("cyclists", "warn", "Cyclists Ahead", "cyclists may be on the road ahead", "Slow down and give cyclists plenty of room.", lambda: tri(bike(34, 62, 1.0)))
S("cattle", "warn", "Cattle Ahead", "cattle may be on the road", "Slow down and be ready to stop for animals.", lambda: tri(cow(24, 34)))
S("wild-animals", "warn", "Wild Animals Ahead", "wild animals such as kudu may cross the road, especially at dawn and dusk", "Slow down, especially at dawn, dusk and night, and watch the verges.",
  lambda: tri(kudu(68, 34)))
S("slippery", "warn", "Slippery Road", "the road can be slippery, especially when wet", "Slow down; avoid sudden braking or steering.",
  lambda: tri(car(32, 24, 1.0, BLK, WHT) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4)))
S("steep-descent", "warn", "Steep Descent", "a steep downhill slope is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: tri(poly([(22, 52), (74, 74), (26, 74)], BLK)))
S("road-narrows", "warn", "Road Narrows", "the road ahead gets narrower", "Slow down and keep well to the left.",
  lambda: tri(path("M34 84V62L42 46V18M66 84V62L58 46V18", BLK, 6)))
S("two-way", "warn", "Two-Way Traffic Ahead", "traffic ahead moves in both directions on the same roadway", "Keep left; vehicles will come towards you.",
  lambda: tri(arrow("M60 80V36", (60, 24), 270, 6, 12) + arrow("M40 20V64", (40, 76), 90, 6, 12)))
S("level-crossing", "warn", "Railway Crossing Ahead", "a railway level crossing is ahead", "Slow down, look and listen, and be ready to stop for a train.",
  lambda: tri(rect(24, 46, 52, 10, BLK, r=1) + path("M30 56V74M70 56V74", BLK, 4)))
S("speed-humps", "warn", "Speed Humps Ahead", "there are speed humps on the road ahead", "Slow down to cross the humps smoothly.", lambda: tri(hump()))
S("merge", "warn", "Merging Traffic", "traffic from another road joins your road ahead from the left", "Watch for vehicles merging and let them in safely.",
  lambda: tri(path("M58 84V18", BLK, 8) + path("M30 82Q34 60 54 50", BLK, 6)))
S("dual-ends", "warn", "End of Dual Roadway", "the dual roadway ends and oncoming traffic will soon be on the same road", "Keep left; there will be no median between you and oncoming traffic.",
  lambda: tri(path("M36 84V60Q36 50 44 42V18M64 84V60Q64 50 56 42V18", BLK, 5) + rect(46, 56, 8, 28, BLK, r=4)))

# ---------------------------------------------------------------- temporary (yellow background)
S("roadworks", "temp", "Roadworks Ahead", "roadworks are ahead, with workers or machinery on or near the road",
  "Slow down, obey the temporary speed limit and any flagman, and watch for workers.", lambda: tri(digger(40, 28), YEL))
S("temp-speed", "temp", "Temporary Speed Limit", "a temporary speed limit applies, usually at roadworks", "Keep at or below the speed shown until the end of the works.",
  lambda: speed(60, YEL))
S("temp-signal", "temp", "Temporary Traffic Signal Ahead", "a temporary robot controls one-way traffic through the roadworks ahead", "Slow down and obey the temporary robot.",
  lambda: tri(rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"), YEL))
S("flagman", "temp", "Flagman Ahead", "a worker with a STOP/GO sign or a flag is directing traffic ahead", "Slow down and follow the flagman's directions.",
  lambda: tri(person(50, 22, 1.0, walk=False) + path("M59 28V12", BLK, 2.5) + rect(58, 6, 14, 10, RED, r=1), YEL))
S("detour", "temp", "Detour", "the road is closed ahead and traffic must take another route", "Follow the detour signs until you are back on your route.",
  lambda: wide(YEL, 46) + T(41, 55, "DETOUR", 13) + poly([(72, 44), (86, 50), (72, 56)], BLK))
S("temp-no-overtaking", "temp", "Temporary No Overtaking", "you must not overtake through the roadworks", "Stay behind the vehicle in front until the end of the works.",
  lambda: ring(car(14, 38, 0.8, BLK, YEL) + car(52, 38, 0.8, RED, YEL), YEL))
S("end-roadworks", "temp", "End of Roadworks", "the roadworks are finished and the temporary restrictions end", "Return to the normal speed limit when it is safe.",
  lambda: wide(YEL, 46) + T(50, 49, "END OF", 10) + T(50, 63, "ROADWORKS", 10))

# ---------------------------------------------------------------- guidance and information
S("freeway-begins", "info", "Freeway Begins", "the road ahead is a freeway, where freeway rules apply",
  "Pedestrians, cyclists, animal-drawn vehicles and small motorcycles must not use the road beyond this point.",
  lambda: wide(BLU, 60, WHT) + path("M34 72L42 30M66 72L58 30M50 66V58M50 50V42M50 36V30", WHT, 4))
S("freeway-ends", "info", "Freeway Ends", "the freeway ends ahead and freeway rules no longer apply", "Watch for slower vehicles, pedestrians and junctions ahead.",
  lambda: wide(BLU, 60, WHT) + path("M34 72L42 30M66 72L58 30M50 66V58M50 50V42M50 36V30", WHT, 4) + path("M18 26L82 74", RED, 6))
S("freeway-direction", "info", "Freeway Direction Sign", "the direction and distance to places on a freeway", "Use it to choose your exit and lane early.",
  lambda: wide(BLU, 56, WHT) + T(46, 45, "Pretoria  N1", 11, WHT) + T(46, 64, "62 km", 11, WHT))
S("main-direction", "info", "Main Route Direction Sign", "the direction and distance to places on a main route that is not a freeway",
  "Use it to plan your route and lane.",
  lambda: wide(GRN, 56, WHT) + T(44, 45, "Kimberley", 12, WHT) + T(44, 64, "R64  48 km", 10, WHT))
S("local-direction", "info", "Local Direction Sign", "the direction to local places such as suburbs and facilities", "Use it to find your way on local roads.",
  lambda: rect(4, 22, 92, 56, WHT, BLU, 5, 5) + T(50, 46, "Sunnyside", 12) + T(50, 64, "Town Centre", 10))
S("tourism", "info", "Tourism Direction Sign", "the way to a tourist attraction, game reserve or place of interest", "Follow it if you want to visit the attraction.",
  lambda: wide(BRN, 56, WHT) + T(46, 47, "Game", 10, WHT) + T(46, 64, "Reserve", 10, WHT) + poly([(82, 46), (90, 54), (82, 62)], WHT))
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital.", lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 72, "H", 54, WHT))
S("toll", "info", "Toll Plaza Ahead", "a toll plaza where you must pay a toll is ahead", "Slow down and choose the right lane for how you will pay.",
  lambda: wide(BLU, 56, WHT) + T(50, 46, "TOLL", 15, WHT) + T(50, 64, "2 km", 11, WHT))
S("dead-end", "info", "No Through Road", "the road is a dead end for vehicles", "Do not drive in unless you plan to turn around.",
  lambda: plate() + rect(36, 54, 28, 26, BLK, r=1) + path("M50 54V22", BLK, 9) + rect(30, 16, 40, 10, RED, r=1))
S("parking", "info", "Parking", "parking is allowed in the area shown", "You may park here, keeping to any time limits shown.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 74, "P", 58, WHT))

GROUP_NAMES = {"reg": "a regulatory sign (a rule you must obey)", "warn": "a warning sign (a hazard ahead)",
               "temp": "a temporary sign (roadworks or changed conditions)", "info": "a guidance or information sign"}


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


def speed_svg(num, temp=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='speed limit sign'>%s</svg></div>" % speed(num, YEL if temp else WHT)


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic signal (robot)'>%s</svg></div>" % light(states, flash)


# ---------- centre lines (top view; we drive on the LEFT, upwards in the left lane). South Africa: no-overtaking lines are solid white ----------
CENTRE = {
    "broken": ("a single broken white centre line", "", True),
    "continuous": ("a single continuous white line (a no-overtaking line)", "C", False),
    "double-solid": ("double continuous white lines", "CF", False),
    "solid-your-side": ("a continuous white line on your side and a broken line on the other side", "Y", False),
    "broken-your-side": ("a broken line on your side and a continuous white line on the other side", "F", True),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", YEL, 3)
    pat = CENTRE[kind][1]
    dash = "<path d='%s' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>"
    if pat == "":
        g += dash % ("M100 0V160", WHT)
    elif pat == "C":
        g += path("M100 0V160", WHT, 3)
    elif "Y" in pat:
        g += path("M96 0V160", WHT, 3) + dash % ("M104 0V160", WHT)
    elif pat == "F":
        g += dash % ("M96 0V160", WHT) + path("M104 0V160", WHT, 3)
    else:
        g += path("M96 0V160", WHT, 3) + path("M104 0V160", WHT, 3)
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#a0522d", r=3) + T(72, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with centre lines'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
