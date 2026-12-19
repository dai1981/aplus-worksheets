# -*- coding: utf-8 -*-
"""
Canadian road signs for the knowledge test practice (drv.py ca-on / ca-bc).
Shapes and colours follow the Canadian manual of uniform traffic control devices (simplified symbols):
octagon stop, triangle yield, red circle and slash = not allowed, green circle = allowed, diamond = warning,
pentagon = school, orange = construction, green = direction, blue = services.
  SIGNS[key]: group (reg / warn / temp / info), prov (None = both, "on", "bc").
"""
import math
from us_dmv_signs import (T, poly, rect, circ, path, head, arrow, octagon, diamond, plate, wide, pentagon, person, truck, car, bike, n,
                          _turn_symbol, _curve, _round)

RED, YEL, ORG, GRN, BLU, BRN, FYG, BLK, WHT = "#c8102e", "#ffcc00", "#f47b20", "#00704a", "#0b4ea2", "#6b3e1e", "#c6e21b", "#111", "#fff"


def no(inner):
    """red circle with a slash over a white square sign"""
    return plate(w=84, h=84) + inner + circ(50, 50, 32, "none", RED, 7) + path("M27 27L73 73", RED, 7)


def yes(inner):
    """green circle: the activity is allowed"""
    return plate(w=84, h=84) + circ(50, 50, 32, "none", GRN, 7) + inner


def speed(num, top="MAXIMUM"):
    return plate() + T(50, 26, top, 10.5) + T(50, 66, str(num), 36) + T(50, 84, "km/h", 11)


def crossbuck():
    g = ""
    for a in (35, -35):
        g += rect(3, 41, 94, 18, WHT, RED, 3, 2).replace("/>", " transform='rotate(%d 50 50)'/>" % a)
    return g


def moose(x, y, col=BLK):
    """simple moose in profile (body, legs, neck, head and antlers)"""
    return (rect(x, y + 10, 34, 14, col, r=6) + rect(x + 3, y + 22, 4, 16, col, r=1) + rect(x + 11, y + 22, 4, 16, col, r=1)
            + rect(x + 22, y + 22, 4, 16, col, r=1) + rect(x + 29, y + 22, 4, 16, col, r=1)
            + poly([(x + 28, y + 12), (x + 38, y - 2), (x + 44, y + 2), (x + 36, y + 16)], col)
            + poly([(x + 40, y - 2), (x + 52, y + 4), (x + 50, y + 9), (x + 41, y + 6)], col)
            + path("M%s %sQ%s %s %s %sM%s %sL%s %sM%s %sL%s %s" % (n(x + 38), n(y - 2), n(x + 30), n(y - 10), n(x + 26), n(y - 6),
                                                              n(x + 31), n(y - 7), n(x + 31), n(y - 13), n(x + 28), n(y - 5), n(x + 23), n(y - 11)), col, 3))


def deer(x, y, col=BLK):
    """deer jumping to the right"""
    return (poly([(x, y + 14), (x + 8, y + 6), (x + 30, y + 6), (x + 38, y - 4), (x + 44, y - 2), (x + 38, y + 10), (x + 34, y + 18), (x + 8, y + 18)], col)
            + path("M%s %sL%s %sM%s %sL%s %sM%s %sL%s %sM%s %sL%s %s" % (
                n(x + 6), n(y + 16), n(x - 6), n(y + 30), n(x + 12), n(y + 16), n(x + 2), n(y + 32),
                n(x + 32), n(y + 16), n(x + 44), n(y + 28), n(x + 28), n(y + 16), n(x + 36), n(y + 32)), col, 3.5, cap="round")
            + path("M%s %sL%s %sM%s %sL%s %s" % (n(x + 40), n(y - 3), n(x + 38), n(y - 13), n(x + 42), n(y - 3), n(x + 47), n(y - 12)), col, 2.5))


def sled(x, y, col=BLK):
    """snowmobile with a rider"""
    return (poly([(x, y + 14), (x + 8, y + 4), (x + 32, y + 4), (x + 40, y + 12), (x + 40, y + 16), (x, y + 16)], col)
            + path("M%s %sH%s" % (n(x - 4), n(y + 24), n(x + 44)), col, 3, cap="round") + path("M%s %sL%s %sM%s %sL%s %s" % (
                n(x + 6), n(y + 16), n(x + 4), n(y + 24), n(x + 34), n(y + 16), n(x + 32), n(y + 24)), col, 3)
            + circ(x + 20, y - 10, 4.5, col) + path("M%s %sL%s %sL%s %s" % (n(x + 20), n(y - 5), n(x + 18), n(y + 4), n(x + 28), n(y + 4)), col, 4, cap="round"))


def child_ball(x, y, col=BLK):
    return person(x, y, 0.95, col) + circ(x + 18, y + 36, 6, col)


def digger(x, y):
    return (circ(x, y, 4.5, BLK) + path("M%s %sL%s %s" % (n(x), n(y + 5), n(x + 4), n(y + 20)), BLK, 5, cap="round")
            + path("M%s %sL%s %sL%s %s" % (n(x + 4), n(y + 20), n(x - 2), n(y + 28), n(x - 4), n(y + 34)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 4), n(y + 20), n(x + 10), n(y + 33)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 1), n(y + 10), n(x + 14), n(y + 18)), BLK, 3.5, cap="round")
            + path("M%s %sL%s %s" % (n(x + 8), n(y + 4), n(x + 18), n(y + 30)), BLK, 2.5) + poly([(x + 16, y + 34), (x + 30, y + 34), (x + 23, y + 24)], BLK))


def leaf(cx, cy, s, col):
    """simplified maple leaf"""
    pts = [(0, -20), (4, -11), (10, -14), (8, -4), (18, -8), (15, -1), (21, 2), (11, 6), (13, 12), (2, 9), (1, 20), (-1, 20), (-2, 9), (-13, 12),
           (-11, 6), (-21, 2), (-15, -1), (-18, -8), (-8, -4), (-10, -14), (-4, -11)]
    return poly([(cx + x * s, cy + y * s) for x, y in pts], col)


SIGNS = {}


def S(key, group, name, meaning, action, draw, prov=None):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw, prov=prov)


# ---------------------------------------------------------------- regulatory
S("stop", "reg", "Stop", "come to a complete stop", "Stop completely at the stop line, or before the crosswalk or intersection, then go when it is safe.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("yield", "reg", "Yield", "let traffic and pedestrians with the right-of-way go first",
  "Slow down, stop if you need to, and let traffic and pedestrians that have the right-of-way go first.",
  lambda: poly([(2, 6), (98, 6), (50, 94)], RED, WHT, 1.5) + poly([(22, 17), (78, 17), (50, 66)], WHT) + T(50, 33, "YIELD", 12, RED))
S("do-not-enter", "reg", "Do Not Enter", "vehicles must not enter the road from this direction",
  "Do not drive in; you would be going the wrong way.", lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1))
S("no-left-turn", "reg", "No Left Turn", "left turns are not allowed", "Do not turn left here; go straight or turn right.", lambda: no(_turn_symbol("left")))
S("no-right-turn", "reg", "No Right Turn", "right turns are not allowed", "Do not turn right here; go straight or turn left.", lambda: no(_turn_symbol("right")))
S("no-u-turn", "reg", "No U-Turn", "U-turns are not allowed", "Do not turn around here; find a place where turning is allowed.", lambda: no(_turn_symbol("u")))
S("no-straight", "reg", "No Straight Through", "you must not drive straight through the intersection",
  "Turn left or right; do not go straight ahead.", lambda: no(arrow("M50 76V40", (50, 26), 270, 8, 14)))
S("no-bicycles", "reg", "No Bicycles", "bicycles are not allowed on this road", "Do not ride a bicycle here.", lambda: no(bike(33, 62, 0.95)))
S("no-pedestrians", "reg", "No Pedestrians", "people may not walk on or across this road", "Do not walk here; use another route.", lambda: no(person(52, 22, 1.0)))
S("no-trucks", "reg", "No Heavy Trucks", "heavy trucks are not allowed on this road", "Drive a heavy truck on another route.", lambda: no(truck(26, 40, 1.0)))
S("no-parking", "reg", "No Parking", "you must not park in the area shown", "Do not leave your vehicle parked here.", lambda: no(T(50, 66, "P", 40)))
S("parking-ok", "reg", "Parking Permitted", "you may park in this area during the times shown", "Park here if you follow the times and limits on the sign.",
  lambda: yes(T(50, 66, "P", 40, GRN)))
S("no-passing", "reg", "Do Not Pass", "passing other vehicles is not allowed on this stretch of road",
  "Stay behind the vehicle in front until a sign or line allows passing.", lambda: no(car(22, 40, 0.55) + car(50, 40, 0.55, RED)))
S("speed-max", "reg", "Maximum Speed", "the highest legal speed in good conditions", "Keep at or below this speed, and slower when conditions are poor.",
  lambda: speed(50))
S("one-way", "reg", "One Way", "traffic on this road moves only in the direction of the arrow", "Drive or turn only in the direction the arrow points.",
  lambda: wide(BLK, 40, WHT) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], WHT) + T(43, 54.5, "ONE WAY", 10.5, BLK))
S("keep-right", "reg", "Keep Right", "keep to the right of the island or obstruction ahead", "Drive on the right side of the island or median.",
  lambda: plate() + rect(36, 46, 14, 34, BLK, r=7) + arrow("M38 32Q60 34 62 56V60", (62, 72), 90, 6, 12))
S("keep-right-except", "reg", "Keep Right Except to Pass", "drive in the right lane unless you are passing",
  "Use the right lane, and move left only to pass.", lambda: plate() + T(50, 30, "KEEP", 12) + T(50, 46, "RIGHT", 12) + T(50, 62, "EXCEPT", 11) + T(50, 78, "TO PASS", 11))
S("left-turn-only", "reg", "Left Turn Only", "vehicles in this lane must turn left", "Use this lane only if you are turning left.",
  lambda: plate() + arrow("M56 66V44Q56 36 48 36H40", (30, 36), 180, 7, 13) + T(50, 84, "ONLY", 14))
S("two-way-left", "reg", "Two-Way Left-Turn Lane", "the centre lane is shared by drivers turning left from both directions",
  "Enter the centre lane only to turn left, and only just before the turn.",
  lambda: plate() + arrow("M38 70V50Q38 42 30 42", (24, 42), 180, 5, 10) + arrow("M62 16V36Q62 44 70 44", (76, 44), 0, 5, 10) + T(50, 85, "ONLY", 11))
S("no-right-on-red", "reg", "No Right Turn on Red", "you must not turn right while the light is red", "Wait for the green light before turning right.",
  lambda: plate() + T(50, 28, "NO", 13) + _turn_symbol("right").replace("M42 72", "M42 64") + circ(50, 78, 7, RED))
S("reserved-lane", "reg", "Reserved Lane (HOV)", "the lane is reserved for certain vehicles, such as buses or cars with at least two people",
  "Use the lane only if your vehicle is one of those shown, during the times shown.",
  lambda: plate() + poly([(50, 12), (66, 30), (50, 48), (34, 30)], "none", BLK, 3) + T(50, 66, "2+", 16) + T(50, 84, "ONLY", 12))
S("railway-crossing", "reg", "Railway Crossing", "a railway crosses the road here", "Slow down, look and listen both ways, and stop if a train is coming.",
  lambda: crossbuck())
S("pxo", "reg", "Pedestrian Crossover", "pedestrians may cross here and drivers must stop for them",
  "Stop and wait until pedestrians have completely crossed the road.",
  lambda: plate() + T(50, 26, "STOP FOR", 9.5) + T(50, 39, "PEDESTRIANS", 7.5) + person(54, 48, 0.8), "on")
S("community-safety", "reg", "Community Safety Zone", "traffic fines are increased in this area", "Drive with extra care; fines are higher here.",
  lambda: plate() + T(50, 34, "COMMUNITY", 9) + T(50, 52, "SAFETY", 12) + T(50, 70, "ZONE", 12), "on")
S("school-speed", "reg", "School Zone Speed Limit", "the lower school zone speed limit applies at the times shown",
  "Slow to the posted school speed during the times shown.",
  lambda: plate() + rect(21, 11, 58, 16, FYG, r=2) + T(50, 24, "SCHOOL", 11) + T(50, 42, "MAXIMUM", 9) + T(50, 72, "30", 28) + T(50, 87, "km/h", 9))

# ---------------------------------------------------------------- warning (yellow diamonds)
S("curve-right", "warn", "Curve to the Right", "the road ahead curves to the right", "Slow down before the curve and stay in your lane.",
  lambda: diamond() + _curve("right"))
S("curve-left", "warn", "Curve to the Left", "the road ahead curves to the left", "Slow down before the curve and stay in your lane.",
  lambda: diamond() + _curve("left"))
S("sharp-turn", "warn", "Sharp Turn", "the road makes a sharp turn to the right", "Slow down a lot before the turn.", lambda: diamond() + _curve("right", True))
S("winding", "warn", "Winding Road", "a series of curves is ahead", "Slow down and stay in your lane through the curves.",
  lambda: diamond() + arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12))
S("chevron", "warn", "Chevron Alignment", "the road turns sharply in the direction of the arrows", "Slow down and follow the curve.",
  lambda: rect(14, 4, 72, 92, YEL, BLK, 1.5, 4) + poly([(30, 22), (52, 50), (30, 78), (44, 78), (66, 50), (44, 22)], BLK))
S("hazard-marker", "warn", "Hazard Marker", "an object is close to the edge of the road; pass on the side the stripes slope down to",
  "Keep to the side the stripes point down to and pass the object safely.",
  lambda: rect(30, 4, 40, 92, YEL, BLK, 1.5, 3) + "".join(poly([(30, 10 + 22 * i), (70, 30 + 22 * i), (70, 42 + 22 * i), (30, 22 + 22 * i)], BLK) for i in range(3)))
S("merge", "warn", "Merge", "traffic from another lane will join your lane ahead", "Watch for merging traffic and adjust your speed to let it in.",
  lambda: diamond() + arrow("M44 84V34", (44, 22), 270, 8, 15) + path("M66 76Q60 64 46 58", BLK, 6))
S("lane-ends", "warn", "Lane Ends", "the right lane ends ahead and drivers must merge left", "If you are in the right lane, signal and merge left when it is safe.",
  lambda: diamond() + path("M38 82V24", BLK, 6) + path("M64 82V58Q64 46 54 38V24", BLK, 6))
S("divided-begins", "warn", "Divided Highway Begins", "a median will separate the two directions of traffic", "Keep to the right of the median.",
  lambda: diamond() + path("M44 84V62Q44 52 36 44V18M56 84V62Q56 52 64 44V18", BLK, 5) + rect(46, 18, 8, 34, BLK, r=4))
S("divided-ends", "warn", "Divided Highway Ends", "the median ends and traffic will soon go both ways on the same road",
  "Keep right; oncoming traffic will have no median between you.",
  lambda: diamond() + path("M36 84V60Q36 50 44 42V18M64 84V60Q64 50 56 42V18", BLK, 5) + rect(46, 56, 8, 28, BLK, r=4))
S("two-way", "warn", "Two-Way Traffic", "traffic ahead moves in both directions on the same road", "Keep right; vehicles will come towards you.",
  lambda: diamond() + arrow("M40 80V36", (40, 24), 270, 6, 12) + arrow("M60 20V64", (60, 76), 90, 6, 12))
S("crossroad", "warn", "Intersection Ahead", "another road crosses the road ahead", "Slow down and watch for traffic crossing.",
  lambda: diamond() + path("M50 82V18M18 50H82", BLK, 9))
S("side-road", "warn", "Side Road", "a side road joins from the right ahead", "Watch for vehicles coming out of the side road.",
  lambda: diamond() + path("M44 82V18M44 46L76 30", BLK, 8))
S("t-int", "warn", "T-Intersection", "the road ends ahead and you must turn left or right", "Slow down and be ready to stop and turn.",
  lambda: diamond() + path("M50 82V36M20 36H80", BLK, 9))
S("roundabout", "warn", "Roundabout Ahead", "a roundabout is ahead, where traffic moves counterclockwise", "Slow down and yield to traffic already in the roundabout.",
  lambda: diamond() + _round())
S("signal-ahead", "warn", "Traffic Signal Ahead", "traffic lights are ahead", "Be ready to stop at the lights.",
  lambda: diamond() + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("stop-ahead", "warn", "Stop Ahead", "a stop sign is ahead", "Slow down and be ready to stop.",
  lambda: diamond() + "<g transform='translate(36 20) scale(.28)'>%s</g>" % octagon() + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("slippery", "warn", "Slippery When Wet", "the road is slippery when wet", "Slow down in wet weather; avoid sudden braking or steering.",
  lambda: diamond() + car(32, 24, 1.0) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4))
S("ped-ahead", "warn", "Pedestrian Crossing Ahead", "people may be crossing the road ahead", "Slow down and be ready to stop for pedestrians.",
  lambda: diamond() + person(54, 22, 1.05))
S("bike-ahead", "warn", "Bicycle Crossing", "cyclists may cross or ride on the road ahead", "Slow down and watch for cyclists.",
  lambda: diamond() + bike(34, 62, 1.0))
S("deer", "warn", "Deer Crossing", "deer often cross the road in this area", "Slow down and scan the sides of the road, especially at dawn and dusk.",
  lambda: diamond() + deer(26, 40))
S("moose", "warn", "Moose Crossing", "moose often cross the road in this area", "Slow down and watch the ditches and road edges, especially at night.",
  lambda: diamond() + moose(22, 40))
S("snowmobile", "warn", "Snowmobile Crossing", "snowmobiles may cross the road here", "Slow down and watch for snowmobiles.", lambda: diamond() + sled(30, 46), "on")
S("hill", "warn", "Steep Hill", "a steep downhill grade is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: diamond() + poly([(22, 52), (74, 74), (26, 74)], BLK) + "<g transform='translate(27 37) rotate(23)'>%s</g>" % truck(0, 0, 0.66))
S("narrow-bridge", "warn", "Narrow Bridge", "the bridge ahead is narrower than the road", "Slow down and make sure the way is clear before crossing.",
  lambda: diamond() + path("M30 84Q40 74 40 60V40Q40 26 30 16M70 84Q60 74 60 60V40Q60 26 70 16", BLK, 6))
S("low-clearance", "warn", "Low Clearance", "the bridge or overpass ahead is only as high as shown", "Do not go under it if your vehicle is taller than the height shown.",
  lambda: diamond() + T(50, 56, "3.8 m", 15) + arrow("M50 32V26", (50, 20), 270, 3, 8) + arrow("M50 66V74", (50, 80), 90, 3, 8))
S("railway-ahead", "warn", "Railway Crossing Ahead", "a railway crossing is ahead", "Slow down, look and listen, and be ready to stop for a train.",
  lambda: diamond() + path("M30 30L70 70M70 30L30 70", BLK, 8))
S("bump", "warn", "Bump", "there is a bump or uneven road ahead", "Slow down to keep control.",
  lambda: diamond() + path("M22 66H36Q50 40 64 66H78", BLK, 7))
S("falling-rock", "warn", "Falling Rock", "rocks may fall onto the road", "Slow down and watch for rocks on the road.",
  lambda: diamond() + poly([(28, 26), (58, 26), (76, 76), (28, 76)], "none", BLK, 0) + path("M30 24L30 80H72", BLK, 5)
  + circ(52, 40, 6, BLK) + circ(60, 58, 5, BLK) + circ(46, 66, 7, BLK))
S("school-zone", "warn", "School Zone", "you are near a school, where children may be crossing", "Slow down, watch for children and obey the school speed limit.",
  lambda: pentagon() + person(38, 34, 0.9) + person(62, 40, 0.75))
S("playground", "warn", "Playground Zone", "children may be playing nearby and the playground zone speed limit applies",
  "Slow to 30 km/h from dawn to dusk every day and watch for children.", lambda: diamond(FYG) + child_ball(42, 24), "bc")

# ---------------------------------------------------------------- temporary (orange)
S("road-work", "temp", "Construction Ahead", "road work is ahead, with workers or equipment on or near the road",
  "Slow down, obey the signs and traffic control persons, and watch for workers.", lambda: diamond(ORG) + digger(40, 28))
S("flagger", "temp", "Traffic Control Person Ahead", "a person is directing traffic ahead", "Slow down and follow the traffic control person's signals.",
  lambda: diamond(ORG) + person(50, 22, 1.0, walk=False) + path("M59 28V12", BLK, 2.5) + poly([(59, 12), (72, 15), (59, 20)], BLK))
S("detour", "temp", "Detour", "the road is closed ahead and traffic must take another route", "Follow the detour signs until you are back on your route.",
  lambda: wide(ORG, 46) + T(42, 56, "DETOUR", 15) + poly([(74, 44), (88, 50), (74, 56)], BLK))
S("lane-closed", "temp", "Lane Closed Ahead", "a lane is closed ahead for road work", "Move into the open lane early and smoothly, and merge in turn.",
  lambda: diamond(ORG) + T(50, 38, "LANE", 13) + T(50, 54, "CLOSED", 12) + T(50, 70, "AHEAD", 12))
S("paddle-stop", "temp", "Traffic Control Person's STOP Sign", "you must stop and wait at the work zone", "Stop and wait until the paddle is turned to SLOW.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("paddle-slow", "temp", "Traffic Control Person's SLOW Sign", "you may go ahead slowly through the work zone", "Drive slowly and carefully past the work area.",
  lambda: poly([(50, 1), (99, 50), (50, 99), (1, 50)], ORG, BLK, 1.5) + T(50, 57, "SLOW", 19))
S("smv", "temp", "Slow-Moving Vehicle", "the vehicle ahead travels at 40 km/h or less", "Slow down early, keep back and pass only when it is safe and legal.",
  lambda: poly([(50, 6), (96, 88), (4, 88)], RED) + poly([(50, 24), (82, 80), (18, 80)], ORG))

# ---------------------------------------------------------------- information (green, blue)
S("destination", "info", "Destination Sign", "the direction and distance to a place", "Use it to plan your route and lane.",
  lambda: wide(GRN, 56, WHT) + T(44, 45, "Kingsville", 12, WHT) + T(44, 64, "12 km", 11, WHT) + poly([(80, 46), (88, 54), (80, 62)], WHT))
S("trans-canada", "info", "Trans-Canada Highway Marker", "you are on the Trans-Canada Highway", "Use it to follow your route across the country.",
  lambda: rect(10, 6, 80, 88, GRN, WHT, 2, 6) + leaf(50, 40, 1.3, WHT) + T(50, 82, "1", 18, WHT))
S("route-marker", "info", "Provincial Highway Marker", "the number of the provincial highway you are on", "Use it to follow your route.",
  lambda: path("M14 16Q50 4 86 16V48Q86 78 50 96Q14 78 14 48Z", BLK, 2.5, WHT) + T(50, 66, "17", 30))
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital.", lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 72, "H", 54, WHT))
S("gas", "info", "Gas Station", "fuel is available nearby", "Follow it if you need fuel.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + rect(30, 30, 26, 46, WHT, r=3) + rect(35, 36, 16, 12, BLU, r=1) + path("M56 40H64V66Q64 72 70 70", WHT, 4))
S("rest-area", "info", "Rest Area", "a rest area is ahead", "Use it to stop and rest when you feel tired.",
  lambda: wide(BLU, 54, WHT) + T(50, 46, "REST", 15, WHT) + T(50, 64, "AREA", 15, WHT))
S("accessible", "info", "Accessible Parking", "the space is only for vehicles with a valid accessible parking permit",
  "Park here only if you have a valid accessible parking permit displayed.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + circ(48, 24, 5, WHT) + path("M48 32V52H62L68 70", WHT, 6, cap="round")
  + path("M38 46A16 16 0 1 0 62 66", WHT, 4) + path("M48 40H60", WHT, 5, cap="round"))
S("km-marker", "info", "Kilometre Marker", "your distance in kilometres along the highway", "Use it to tell emergency services where you are.",
  lambda: rect(32, 8, 36, 84, GRN, WHT, 2, 4) + T(50, 34, "km", 12, WHT) + T(50, 66, "245", 15, WHT))

GROUP_NAMES = {"reg": "a regulatory sign (a law you must obey)", "warn": "a warning sign (a hazard ahead)",
               "temp": "a temporary construction sign", "info": "an information or guide sign"}


def keys(prov, group=None):
    return [k for k, v in SIGNS.items() if (v["prov"] in (None, prov)) and (group is None or v["group"] == group)]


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


def speed_svg(num, top="MAXIMUM"):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='speed sign'>%s</svg></div>" % speed(num, top)
