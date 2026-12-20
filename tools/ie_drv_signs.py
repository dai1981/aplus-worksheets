# -*- coding: utf-8 -*-
"""
Irish road signs for the Driver Theory Test practice (drv.py ie).
Shapes and colours follow the Rules of the Road and the Traffic Signs Manual (simplified symbols):
red octagon stop, red-bordered triangle pointing down = Yield / Géill Slí, red ring = speed limit or restriction,
red ring and slash = not allowed, blue disc = mandatory, yellow diamond = warning, orange diamond = road works,
blue = motorway, green = national road, white = regional and local roads, brown = tourist.
Ireland drives on the left: roundabout arrows go clockwise and keep-left signs point down to the left.
  SIGNS[key]: group (reg / warn / temp / info).
"""
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, diamond, plate, wide, person, truck, car, bike, n, _turn_symbol, _curve, light
from nz_drv_signs import round_cw, words, cow, digger, crossbuck

RED, YEL, ORG, GRN, BLU, BRN, BLK, WHT = "#c8102e", "#ffcc00", "#f47b20", "#00704a", "#0b4ea2", "#6b3e1e", "#111", "#fff"
MBLU = "#1f4e9c"


def ring(inner, fill=WHT):
    """white disc with a red border"""
    return circ(50, 50, 46, fill, RED, 8) + inner


def no(inner):
    """red ring with a red slash over a symbol"""
    return circ(50, 50, 46, WHT, RED, 8) + inner + path("M20 20L80 80", RED, 8)


def blue(inner):
    """blue mandatory disc with a white border"""
    return circ(50, 50, 47, BLU, WHT, 3) + inner


def speed(num):
    """Irish speed limit sign: white disc, red ring, black number and km/h"""
    return circ(50, 50, 46, WHT, RED, 9) + T(50, 57, str(num), 30 if num < 100 else 25) + T(50, 76, "km/h", 10)


def rural():
    """Rural speed limit sign: white disc with five black diagonal lines (the speed limit for that type of road)"""
    g = circ(50, 50, 46, WHT, BLK, 2)
    for o in (-16, -8, 0, 8, 16):
        h = (40 ** 2 - 2 * o * o) ** 0.5 / 2 ** 0.5
        g += path("M%s %sL%s %s" % (n(50 + o - h), n(50 + o + h), n(50 + o + h), n(50 + o - h)), BLK, 3.2)
    return g


def yield_tri():
    return poly([(2, 8), (98, 8), (50, 94)], RED, WHT, 1.5) + poly([(20, 17), (80, 17), (50, 70)], WHT)


def deer(x, y, col=BLK):
    """leaping deer facing right (x, y = front of the head)"""
    return (poly([(x - 34, y + 18), (x - 10, y + 10), (x - 2, y + 2), (x + 6, y + 4), (x - 4, y + 14), (x - 14, y + 26), (x - 36, y + 28)], col)
            + path("M%s %sL%s %sL%s %s" % (n(x - 1), n(y + 3), n(x - 6), n(y - 10), n(x - 12), n(y - 16)), col, 2.5)
            + path("M%s %sL%s %s" % (n(x - 6), n(y - 10), n(x + 2), n(y - 16)), col, 2.5)
            + path("M%s %sL%s %s" % (n(x - 14), n(y + 24), n(x + 4), n(y + 38)), col, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x - 32), n(y + 26), n(x - 46), n(y + 40)), col, 4, cap="round"))


def sheep(x, y, col=BLK):
    return ("<ellipse cx='%s' cy='%s' rx='20' ry='12' fill='%s'/>" % (n(x), n(y + 12), col)
            + "<ellipse cx='%s' cy='%s' rx='7' ry='5' fill='%s'/>" % (n(x + 22), n(y + 6), col)
            + rect(x - 14, y + 20, 4, 12, col, r=1) + rect(x - 4, y + 20, 4, 12, col, r=1)
            + rect(x + 6, y + 20, 4, 12, col, r=1) + rect(x + 14, y + 20, 4, 12, col, r=1))


def quay():
    """unprotected quay, canal or river: car falling off an edge into water"""
    return (path("M18 50H52V74", BLK, 5) + "<g transform='rotate(35 64 46)'>%s</g>" % car(48, 32, 0.7)
            + path("M52 78Q58 72 64 78T76 78T88 78", BLK, 3) + path("M52 86Q58 80 64 86T76 86T88 86", BLK, 3))


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- regulatory (must be obeyed)
S("stop", "reg", "Stop", "stop at the stop line and yield to traffic on the major road",
  "Stop completely at the stop line, then yield to traffic and pedestrians on the major road before you go.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("yield", "reg", "Yield (Géill Slí)", "yield the right of way to traffic on the major road",
  "Slow down, stop if you need to, and let traffic on the major road go first.",
  lambda: yield_tri() + T(50, 29, "YIELD", 10, RED) + T(50, 39, "GÉILL SLÍ", 6.5, RED))
S("no-entry", "reg", "No Entry", "vehicles must not enter the road from this direction",
  "Do not drive in; you would be going the wrong way.", lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1))
S("no-left-turn", "reg", "No Left Turn", "left turns are not allowed", "Do not turn left here; go straight or turn right.", lambda: no(_turn_symbol("left")))
S("no-right-turn", "reg", "No Right Turn", "right turns are not allowed", "Do not turn right here; go straight or turn left.", lambda: no(_turn_symbol("right")))
S("no-u-turn", "reg", "No U-Turn", "U-turns are not allowed", "Do not turn around here; find a place where a U-turn is allowed and safe.", lambda: no(_turn_symbol("u")))
S("no-parking", "reg", "No Parking", "parking is not allowed at the times shown on the plate below the sign",
  "Do not park here during the times shown; you may stop briefly to set down or pick up passengers.",
  lambda: no(T(50, 63, "P", 38)))
S("no-trucks", "reg", "No Entry for Goods Vehicles", "heavy goods vehicles must not enter the road", "Drive a truck on another route.",
  lambda: no(truck(26, 40, 1.0)))
S("speed-limit", "reg", "Speed Limit", "the highest legal speed in good conditions", "Keep at or below this speed, and slower when conditions are poor.",
  lambda: speed(80))
S("rural-limit", "reg", "Rural Speed Limit", "the default speed limit for that type of road applies; on a rural local road this is now 60 km/h",
  "Keep at or below the default limit for the road (60 km/h on rural local roads), and drive much slower on narrow, bendy roads.",
  lambda: rural())
S("keep-left", "reg", "Keep Left", "pass to the left of the island or obstruction", "Drive on the left side of the island.",
  lambda: blue(arrow("M66 28L40 62", (32, 72), 128, 8, 16, WHT)))
S("turn-left", "reg", "Turn Left", "traffic must turn left", "Turn left at this point.",
  lambda: blue(arrow("M62 74V52Q62 40 50 40H40", (28, 40), 180, 8, 16, WHT)))
S("straight-ahead", "reg", "Straight Ahead Only", "traffic must go straight ahead", "Go straight on; do not turn.",
  lambda: blue(arrow("M50 80V38", (50, 24), 270, 9, 18, WHT)))
S("mini-roundabout", "reg", "Mini-Roundabout", "you are at a mini-roundabout; yield to traffic coming from your right",
  "Slow down, yield to traffic from your right and go around the central marking clockwise.",
  lambda: blue(round_cw(50, 52, 20, 5, 11).replace(BLK, WHT).replace("#111", WHT)))
S("one-way", "reg", "One-Way Street", "traffic on this road moves only in the direction of the arrow", "Drive or turn only in the direction the arrow points.",
  lambda: wide(BLU, 40, WHT) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], WHT))
S("bus-lane", "reg", "With-Flow Bus Lane", "the lane is reserved for buses, taxis and cyclists during the times shown",
  "Do not drive a car in the lane during its hours, except to cross it to turn into or out of a side road or entrance.",
  lambda: plate() + rect(24, 16, 52, 30, "none", BLK, 3, 4) + T(50, 38, "BUS", 14) + T(50, 62, "LANE", 13) + T(50, 80, "07.00-10.00", 8))
S("clearway", "reg", "Clearway", "you must not stop or park on the road during the times shown",
  "Do not stop at all during the times shown, except in a traffic queue.",
  lambda: circ(50, 50, 46, BLU, RED, 8) + path("M22 22L78 78M78 22L22 78", RED, 8))
S("school-warden", "reg", "School Warden Stop Sign", "a school warden is stopping traffic so that children can cross",
  "Stop and stay stopped until the warden lowers the sign and the children are off the road.",
  lambda: circ(50, 50, 46, WHT, RED, 6) + T(50, 46, "STOP", 18, RED) + T(50, 62, "Children", 9) + T(50, 73, "crossing", 9))
S("level-crossing-stop", "reg", "Level Crossing Stop Sign", "stop at the level crossing and look and listen for trains before you cross",
  "Stop at the stop line, open the gates if there are any, look and listen both ways, and cross only when no train is coming.",
  lambda: octagon() + T(50, 50, "STOP", 20, WHT) + T(50, 66, "LEVEL CROSSING", 6.5, WHT))
S("roundabout-yield", "reg", "Yield at Roundabout", "you are coming to a roundabout and must yield to traffic already on it",
  "Slow down and yield to traffic coming from your right on the roundabout.",
  lambda: yield_tri() + round_cw(50, 36, 11, 3.5, 7))

# ---------------------------------------------------------------- warning (yellow diamonds)
S("bend-left", "warn", "Dangerous Bend to the Left", "the road ahead bends to the left", "Slow down before the bend and keep left in your lane.",
  lambda: diamond() + _curve("left"))
S("bend-right", "warn", "Dangerous Bend to the Right", "the road ahead bends to the right", "Slow down before the bend and keep left in your lane.",
  lambda: diamond() + _curve("right"))
S("sharp-bend", "warn", "Sharp Bend", "the road makes a sharp turn ahead", "Slow down a lot before the bend.", lambda: diamond() + _curve("right", True))
S("series-of-bends", "warn", "Series of Dangerous Bends", "a series of bends is ahead", "Slow down and keep left in your lane through the bends.",
  lambda: diamond() + arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12))
S("crossroads", "warn", "Crossroads", "another road crosses the road ahead", "Slow down and watch for traffic from both sides.",
  lambda: diamond() + path("M50 82V18M18 50H82", BLK, 9))
S("side-road", "warn", "Side Road", "a side road joins from the left ahead", "Watch for vehicles coming out of the side road.",
  lambda: diamond() + path("M56 82V18", BLK, 10) + path("M56 46L24 46", BLK, 5))
S("t-junction", "warn", "T-Junction", "the road ends ahead at a T-junction", "Slow down and be ready to yield or stop.",
  lambda: diamond() + path("M50 82V36", BLK, 6) + path("M20 36H80", BLK, 10))
S("roundabout", "warn", "Roundabout Ahead", "a roundabout is ahead, where traffic moves clockwise", "Slow down and be ready to yield to traffic from your right.",
  lambda: diamond() + round_cw(50, 50, 18, 5, 11))
S("signals-ahead", "warn", "Traffic Signals Ahead", "traffic lights are ahead", "Be ready to stop at the lights.",
  lambda: diamond() + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("stop-ahead", "warn", "Stop Ahead", "a stop sign is ahead", "Slow down and be ready to stop.",
  lambda: diamond() + "<g transform='translate(36 20) scale(.28)'>%s</g>" % octagon() + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("yield-ahead", "warn", "Yield Ahead", "a yield sign is ahead", "Slow down and be ready to yield.",
  lambda: diamond() + poly([(36, 22), (64, 22), (50, 46)], RED) + poly([(42, 26), (58, 26), (50, 39)], WHT) + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("pedestrian-crossing", "warn", "Pedestrian Crossing Ahead", "a pedestrian crossing is ahead", "Slow down and be ready to stop for pedestrians.",
  lambda: diamond() + person(54, 22, 1.05))
S("school-children", "warn", "School Children Ahead", "children may be on or near the road near a school", "Slow down and watch for children.",
  lambda: diamond() + person(42, 28, 0.85) + person(62, 34, 0.7))
S("cyclists", "warn", "Cyclists", "cyclists may be on the road ahead", "Slow down and give cyclists plenty of room.",
  lambda: diamond() + bike(34, 62, 1.0))
S("cattle", "warn", "Cattle and Farm Animals", "cattle or other farm animals may be on the road", "Slow down and be ready to stop for animals.",
  lambda: diamond() + cow(24, 34))
S("deer", "warn", "Deer or Wild Animals", "deer may cross the road in this area, especially at dawn and dusk", "Slow down, especially at dawn and dusk, and watch the verges.",
  lambda: diamond() + deer(68, 34))
S("sheep", "warn", "Sheep", "sheep may be on the road ahead", "Slow down and be ready to stop for sheep.",
  lambda: diamond() + sheep(48, 36))
S("slippery", "warn", "Slippery Road", "the road can be slippery, especially when wet", "Slow down; avoid sudden braking or steering.",
  lambda: diamond() + car(32, 24, 1.0) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4))
S("steep-descent", "warn", "Steep Descent", "a steep downhill slope is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: diamond() + poly([(22, 52), (74, 74), (26, 74)], BLK) + "<g transform='translate(27 37) rotate(23)'>%s</g>" % truck(0, 0, 0.66))
S("road-narrows", "warn", "Road Narrows", "the road ahead gets narrower", "Slow down and keep well to the left.",
  lambda: diamond() + path("M34 84V62L42 46V18M66 84V62L58 46V18", BLK, 6))
S("dual-ends", "warn", "Dual Carriageway Ends", "the dual carriageway ends and oncoming traffic will soon be on the same road",
  "Keep left; there will be no central reservation between you and oncoming traffic.",
  lambda: diamond() + path("M36 84V60Q36 50 44 42V18M64 84V60Q64 50 56 42V18", BLK, 5) + rect(46, 56, 8, 28, BLK, r=4))
S("two-way", "warn", "Two-Way Traffic", "traffic ahead moves in both directions on the same road", "Keep left; vehicles will come towards you.",
  lambda: diamond() + arrow("M60 80V36", (60, 24), 270, 6, 12) + arrow("M40 20V64", (40, 76), 90, 6, 12))
S("flooding", "warn", "Road Liable to Flooding", "the road ahead may be covered by water after heavy rain", "If water covers the road, do not drive through unless you know it is shallow and safe.",
  lambda: diamond() + path("M24 56Q31 49 38 56T52 56T66 56T78 56M24 68Q31 61 38 68T52 68T66 68T78 68", BLK, 4) + rect(30, 34, 40, 8, BLK, r=2))
S("quay", "warn", "Unprotected Quay, Canal or River", "the road runs beside open water with no barrier", "Slow down and keep well away from the edge.",
  lambda: diamond() + quay())
S("low-bridge", "warn", "Low Bridge", "the bridge ahead is only as high as shown", "Do not go under it if your vehicle is taller than the height shown.",
  lambda: diamond() + T(50, 56, "4.0 m", 15) + arrow("M50 32V26", (50, 20), 270, 3, 8) + arrow("M50 66V74", (50, 80), 90, 3, 8))
S("level-crossing", "warn", "Level Crossing Ahead", "a railway level crossing is ahead", "Slow down, look and listen, and be ready to stop for a train.",
  lambda: diamond() + rect(24, 46, 52, 10, BLK, r=1) + path("M30 56V74M70 56V74", BLK, 4))
S("ramps", "warn", "Ramps on Road", "there are speed ramps on the road ahead", "Slow down to cross the ramps smoothly.",
  lambda: diamond() + path("M22 66H34Q42 46 50 66Q58 46 66 66H78", BLK, 6))
S("merge", "warn", "Merging Traffic", "traffic from another road joins your road ahead from the left", "Watch for vehicles merging and let them in safely.",
  lambda: diamond() + path("M58 84V18", BLK, 8) + path("M30 82Q34 60 54 50", BLK, 6))
S("crosswinds", "warn", "Crosswinds", "strong side winds may blow across the road", "Slow down and hold the steering wheel firmly.",
  lambda: diamond() + poly([(30, 36), (62, 26), (62, 74), (30, 64)], "none", BLK, 3) + path("M62 30H78M62 50H80M62 70H76", BLK, 3))

# ---------------------------------------------------------------- road works (temporary, orange)
S("roadworks", "temp", "Roadworks Ahead", "roadworks are ahead, with workers or machinery on or near the road",
  "Slow down, obey the temporary speed limit and any flagman, and watch for workers.", lambda: diamond(ORG) + digger(40, 28))
S("lane-closed", "temp", "Lane Closed Ahead", "a lane is closed ahead for roadworks", "Move into the open lane early and smoothly, and merge in turn.",
  lambda: diamond(ORG) + words("LANE", "CLOSED", "AHEAD", size=11.5))
S("flagman", "temp", "Flagman Ahead", "a worker with a STOP / GO sign is directing traffic ahead", "Slow down and follow the flagman's directions.",
  lambda: diamond(ORG) + person(50, 22, 1.0, walk=False) + path("M59 28V12", BLK, 2.5) + circ(60, 10, 6, BLK))
S("stop-go-stop", "temp", "STOP / GO Sign Showing STOP", "you must stop and wait at the roadworks", "Stop and wait until the sign is turned to GO.",
  lambda: circ(50, 50, 46, RED, WHT, 2) + T(50, 58, "STOP", 22, WHT))
S("stop-go-go", "temp", "STOP / GO Sign Showing GO", "you may go ahead slowly through the roadworks", "Drive slowly and carefully past the work area.",
  lambda: circ(50, 50, 46, "#1aa64a", WHT, 2) + T(50, 59, "GO", 26, WHT))
S("diversion", "temp", "Diversion", "the road is closed ahead and traffic must take another route", "Follow the diversion signs until you are back on your route.",
  lambda: wide(ORG, 46) + T(41, 55, "DIVERSION", 10.5) + poly([(76, 44), (90, 50), (76, 56)], BLK))
S("temp-lights", "temp", "Temporary Traffic Lights Ahead", "temporary traffic lights control one-way traffic through the roadworks ahead",
  "Slow down and obey the temporary lights.", lambda: diamond(ORG) + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("end-roadworks", "temp", "End of Roadworks", "the roadworks are finished and the temporary limits end", "Return to the normal speed limit when it is safe.",
  lambda: wide(ORG, 46) + T(50, 49, "END OF", 10) + T(50, 63, "ROADWORKS", 10))

# ---------------------------------------------------------------- information
S("motorway-ahead", "info", "Motorway Ahead", "the motorway starts ahead and motorway rules apply",
  "Learners, slow vehicles and pedestrians must not use the road beyond this point; follow motorway rules.",
  lambda: wide(MBLU, 60, WHT) + path("M34 72L42 30M66 72L58 30M50 66V58M50 50V42M50 36V30", WHT, 4) + rect(16, 28, 10, 10, WHT, r=1))
S("motorway-direction", "info", "Motorway Direction Sign", "the direction and distance to places on the motorway", "Use it to choose your exit and lane early.",
  lambda: wide(MBLU, 56, WHT) + T(46, 45, "Dublin  M7", 11, WHT) + T(46, 64, "62 km", 11, WHT))
S("national-direction", "info", "National Road Direction Sign", "the direction and distance to places on a national road",
  "Use it to plan your route and lane.",
  lambda: wide(GRN, 56, WHT) + T(40, 45, "Galway", 12, WHT) + rect(62, 35, 22, 14, YEL, r=2) + T(73, 46, "N6", 10) + T(44, 64, "48 km", 11, WHT))
S("regional-direction", "info", "Regional or Local Road Sign", "the direction to places on regional and local roads", "Use it to find your way on smaller roads.",
  lambda: wide(WHT, 56) + T(44, 45, "Kilmore", 12) + T(44, 64, "R702  9 km", 10))
S("tourist", "info", "Tourist Sign", "the way to a tourist attraction or place of interest", "Follow it if you want to visit the attraction.",
  lambda: wide(BRN, 56, WHT) + T(46, 47, "Heritage", 9.5, WHT) + T(46, 64, "Centre", 10, WHT) + poly([(82, 46), (90, 54), (82, 62)], WHT))
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital.", lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 72, "H", 54, WHT))
S("services", "info", "Motorway Service Area", "a service area with fuel, food and toilets is ahead", "Use it to rest and refuel on long journeys.",
  lambda: wide(MBLU, 56, WHT) + T(50, 46, "SERVICES", 12, WHT) + T(50, 64, "2 km", 11, WHT))
S("disabled-parking", "info", "Disabled Parking Bay", "the space is only for vehicles displaying a valid disabled parking permit",
  "Park here only if you have a valid disabled parking permit displayed.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + circ(48, 24, 5, WHT) + path("M48 32V52H62L68 70", WHT, 6, cap="round")
  + path("M38 46A16 16 0 1 0 62 66", WHT, 4) + path("M48 40H60", WHT, 5, cap="round"))
S("cul-de-sac", "info", "Cul-de-Sac", "the road is a dead end for vehicles", "Do not drive in unless you plan to turn around.",
  lambda: plate() + rect(36, 54, 28, 26, BLK, r=1) + path("M50 54V22", BLK, 9) + rect(30, 16, 40, 10, RED, r=1))
S("toll", "info", "Toll Plaza Ahead", "a toll plaza where you must pay is ahead", "Slow down and choose the right lane for how you will pay.",
  lambda: wide(MBLU, 56, WHT) + T(50, 46, "TOLL", 15, WHT) + T(50, 64, "1 km", 11, WHT))

GROUP_NAMES = {"reg": "a regulatory sign (a rule you must obey)", "warn": "a warning sign (a hazard ahead)",
               "temp": "a temporary roadworks sign", "info": "an information sign"}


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


# ---------- centre lines (top view; we drive on the LEFT, upwards in the left lane). Ireland: white lines ----------
CENTRE = {
    "broken": ("a single broken white centre line", "", True),
    "continuous": ("a single continuous white centre line", "C", False),
    "double-solid": ("double continuous white lines", "CF", False),
    "solid-your-side": ("double white lines with the continuous line on your side", "Y", False),
    "broken-your-side": ("double white lines with the broken line on your side", "F", True),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", YEL, 3)
    pat = CENTRE[kind][1]
    if pat == "":
        g += "<path d='M100 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % WHT
    elif pat == "C":
        g += path("M100 0V160", WHT, 3)
    else:
        your = "M96 0V160"
        far = "M104 0V160"
        dash = "<path d='%s' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>"
        if "Y" in pat:
            g += path(your, WHT, 3) + dash % (far, WHT)
        elif pat == "F":
            g += dash % (your, WHT) + path(far, WHT, 3)
        else:
            g += path(your, WHT, 3) + path(far, WHT, 3)
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#a0522d", r=3) + T(72, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with centre lines'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
