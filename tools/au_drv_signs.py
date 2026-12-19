# -*- coding: utf-8 -*-
"""
Australian road signs for the Driver Knowledge Test practice (drv.py au).
Shapes and colours follow the Australian Road Rules and AS 1742 (simplified symbols):
octagon stop, red-bordered triangle give way, red circle = speed limit, red circle and slash = not allowed,
yellow diamond = warning, rectangles = regulatory words or information, green / blue = directions, blue = services, brown = tourist.
Australians drive on the left: roundabout arrows go clockwise and keep-left signs point to the left.
  SIGNS[key]: group (reg / warn / temp / info).
"""
import math
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, diamond, plate, wide, person, truck, car, bike, n, _turn_symbol, _curve, light

RED, YEL, ORG, GRN, BLU, BRN, BLK, WHT = "#c8102e", "#ffcc00", "#f47b20", "#00704a", "#0b4ea2", "#6b3e1e", "#111", "#fff"


def no(inner):
    """red circle with a slash over a white square sign"""
    return plate(w=84, h=84) + inner + circ(50, 50, 32, "none", RED, 7) + path("M27 27L73 73", RED, 7)


def speed(num):
    """Australian speed limit sign: white rectangle with a red ring and black number"""
    return plate(w=78, h=92) + circ(50, 50, 33, WHT, RED, 8) + T(50, 61, str(num), 30 if num < 100 else 25)


def roo(x, y, col=BLK):
    """kangaroo standing upright, facing right (x, y = top of the head)"""
    return ("<ellipse cx='%s' cy='%s' rx='11' ry='17' fill='%s' transform='rotate(-25 %s %s)'/>" % (n(x - 4), n(y + 26), col, n(x - 4), n(y + 26))
            + "<ellipse cx='%s' cy='%s' rx='6' ry='4.5' fill='%s'/>" % (n(x + 4), n(y + 4), col)
            + poly([(x + 1, y + 1), (x + 3, y - 9), (x + 6, y)], col)
            + path("M%s %sL%s %s" % (n(x + 2), n(y + 6), n(x - 2), n(y + 14)), col, 6, cap="round")
            + path("M%s %sL%s %s" % (n(x), n(y + 20), n(x + 8), n(y + 24)), col, 3, cap="round")
            + path("M%s %sQ%s %s %s %sH%s" % (n(x - 8), n(y + 38), n(x - 2), n(y + 46), n(x - 4), n(y + 50), n(x + 10)), col, 5, cap="round")
            + path("M%s %sQ%s %s %s %s" % (n(x - 14), n(y + 38), n(x - 26), n(y + 46), n(x - 34), n(y + 46)), col, 5, cap="round"))


def cow(x, y, col=BLK):
    return (rect(x, y + 8, 38, 18, col, r=5) + rect(x + 3, y + 24, 5, 14, col, r=1) + rect(x + 11, y + 24, 5, 14, col, r=1)
            + rect(x + 24, y + 24, 5, 14, col, r=1) + rect(x + 31, y + 24, 5, 14, col, r=1)
            + poly([(x + 34, y + 8), (x + 48, y + 4), (x + 52, y + 14), (x + 40, y + 20)], col)
            + path("M%s %sL%s %sM%s %sL%s %s" % (n(x + 46), n(y + 5), n(x + 50), n(y - 2), n(x + 42), n(y + 6), n(x + 42), n(y - 1)), col, 2.5))


def wombat(x, y, col=BLK):
    return (path("M%s %sQ%s %s %s %sQ%s %s %s %sZ" % (n(x), n(y + 22), n(x + 4), n(y), n(x + 28), n(y + 2), n(x + 46), n(y + 6), n(x + 46), n(y + 22)), col, 1, col)
            + rect(x + 4, y + 20, 7, 10, col, r=2) + rect(x + 34, y + 20, 7, 10, col, r=2) + circ(x + 44, y + 8, 3, col))


def digger(x, y):
    """road worker with a shovel"""
    return (circ(x, y, 4.5, BLK) + path("M%s %sL%s %s" % (n(x), n(y + 5), n(x + 4), n(y + 20)), BLK, 5, cap="round")
            + path("M%s %sL%s %sL%s %s" % (n(x + 4), n(y + 20), n(x - 2), n(y + 28), n(x - 4), n(y + 34)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 4), n(y + 20), n(x + 10), n(y + 33)), BLK, 4, cap="round")
            + path("M%s %sL%s %s" % (n(x + 1), n(y + 10), n(x + 14), n(y + 18)), BLK, 3.5, cap="round")
            + path("M%s %sL%s %s" % (n(x + 8), n(y + 4), n(x + 18), n(y + 30)), BLK, 2.5) + poly([(x + 16, y + 34), (x + 30, y + 34), (x + 23, y + 24)], BLK))


def round_cw(cx=50, cy=52, r=18, sw=5, hs=10):
    """three arrows going clockwise around a circle (as on Australian roundabouts)"""
    g = ""
    for k in range(3):
        a0 = math.radians(90 - 120 * k - 18)
        a1 = math.radians(90 - 120 * k - 86)
        x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
        g += path("M%s %sA%d %d 0 0 1 %s %s" % (n(x0), n(y0), r, r, n(x1), n(y1)), BLK, sw)
        a2 = math.radians(90 - 120 * k - 100)
        tx, ty = cx + r * math.cos(a2), cy - r * math.sin(a2)
        ang = math.degrees(math.atan2(math.cos(a2), math.sin(a2)))
        g += head(tx, ty, ang, hs)
    return g


def give_way_tri():
    return poly([(2, 8), (98, 8), (50, 94)], RED, WHT, 1.5) + poly([(22, 18), (78, 18), (50, 68)], WHT)


def crossbuck():
    g = ""
    for a in (35, -35):
        g += rect(3, 41, 94, 18, WHT, RED, 3, 2).replace("/>", " transform='rotate(%d 50 50)'/>" % a)
    return g


def words(*lines, size=11, top=None, fill=BLK):
    k = len(lines)
    y0 = top if top is not None else 50 - (k - 1) * size * 0.7 + size * 0.35
    return "".join(T(50, y0 + i * size * 1.4, s, size, fill) for i, s in enumerate(lines))


SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


# ---------------------------------------------------------------- regulatory
S("stop", "reg", "Stop", "come to a complete stop and give way",
  "Stop completely at the stop line (or just before the intersection), then give way to all traffic before you go.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("give-way", "reg", "Give Way", "give way to traffic and pedestrians on the road you are entering",
  "Slow down, stop if you need to, and give way to vehicles and pedestrians on the road you are entering.",
  lambda: give_way_tri() + T(50, 35, "GIVE", 11, RED) + T(50, 49, "WAY", 11, RED))
S("no-entry", "reg", "No Entry", "vehicles must not enter the road from this direction",
  "Do not drive in; you would be going the wrong way.", lambda: circ(50, 50, 47, RED, WHT, 2) + rect(14, 42, 72, 16, WHT, r=1))
S("wrong-way", "reg", "Wrong Way Go Back", "you are going against the flow of traffic",
  "Stop when it is safe, turn around and leave in the correct direction.",
  lambda: wide(RED, 54, WHT) + T(50, 46, "WRONG WAY", 12.5, WHT) + T(50, 64, "GO BACK", 12.5, WHT))
S("no-left-turn", "reg", "No Left Turn", "left turns are not allowed", "Do not turn left here; go straight or turn right.", lambda: no(_turn_symbol("left")))
S("no-right-turn", "reg", "No Right Turn", "right turns are not allowed", "Do not turn right here; go straight or turn left.", lambda: no(_turn_symbol("right")))
S("no-u-turn", "reg", "No U-Turn", "U-turns are not allowed", "Do not turn around here; find a place where U-turns are allowed.", lambda: no(_turn_symbol("u")))
S("no-bicycles", "reg", "Bicycles Prohibited", "bicycles must not use this road", "Do not ride a bicycle here.", lambda: no(bike(33, 62, 0.95)))
S("no-pedestrians", "reg", "Pedestrians Prohibited", "pedestrians must not walk on or across this road", "Do not walk here; use another route.",
  lambda: no(person(52, 22, 1.0)))
S("no-trucks", "reg", "Trucks Prohibited", "trucks must not use this road", "Drive a truck on another route.", lambda: no(truck(26, 40, 1.0)))
S("no-parking", "reg", "No Parking", "you may stop briefly to drop off or pick up people or goods, but must not leave the vehicle for more than 2 minutes",
  "Do not leave the car; you may stop for up to 2 minutes and stay within 3 metres of it.",
  lambda: no(T(50, 66, "P", 40)))
S("no-stopping", "reg", "No Stopping", "you must not stop here at any time, not even to drop someone off",
  "Do not stop your vehicle here at all, unless you must stop to avoid a crash or because of traffic.",
  lambda: no(T(50, 66, "S", 40)))
S("clearway", "reg", "Clearway", "you must not stop or park in this lane during the times shown",
  "Do not stop at all during the times shown; vehicles left there may be towed away.",
  lambda: plate() + T(50, 30, "CLEAR", 13) + T(50, 46, "WAY", 13) + T(50, 66, "6-10 am", 10) + T(50, 80, "MON-FRI", 10))
S("speed-limit", "reg", "Speed Limit", "the highest legal speed in good conditions", "Keep at or below this speed, and slower when conditions are poor.",
  lambda: speed(60))
S("school-zone", "reg", "School Zone", "the school zone speed limit applies during the times shown on school days",
  "Slow to 40 km/h during the times shown on school days and watch for children.",
  lambda: plate(w=78, h=92) + T(50, 17, "SCHOOL", 9.5) + T(50, 28, "ZONE", 9.5) + circ(50, 50, 17, WHT, RED, 5) + T(50, 57, "40", 16)
  + T(50, 79, "8-9:30 am", 7.5) + T(50, 89, "2:30-4 pm", 7.5))
S("shared-zone", "reg", "Shared Zone", "you are entering a shared zone with a 10 km/h limit, where you must give way to pedestrians",
  "Drive at no more than 10 km/h and give way to any pedestrian.",
  lambda: plate(w=78, h=92) + T(50, 20, "SHARED", 10) + T(50, 32, "ZONE", 10) + circ(50, 60, 22, WHT, RED, 5) + T(50, 68, "10", 20))
S("keep-left", "reg", "Keep Left", "keep to the left of the island or obstruction", "Drive on the left side of the island or median.",
  lambda: plate() + rect(50, 46, 14, 34, BLK, r=7) + arrow("M62 32Q40 34 38 56V60", (38, 72), 90, 6, 12))
S("keep-left-unless", "reg", "Keep Left Unless Overtaking", "drive in the left lane unless you are overtaking",
  "Use the left lane, and move right only to overtake, turn right or make a U-turn.",
  lambda: plate() + words("KEEP", "LEFT", "UNLESS", "OVERTAKING", size=8.5))
S("one-way", "reg", "One Way", "traffic on this road moves only in the direction of the arrow", "Drive or turn only in the direction the arrow points.",
  lambda: wide(BLK, 40, WHT) + poly([(14, 43), (70, 43), (70, 36), (88, 50), (70, 64), (70, 57), (14, 57)], WHT) + T(43, 54.5, "ONE WAY", 10.5, BLK))
S("left-lane-must-turn-left", "reg", "Left Lane Must Turn Left", "vehicles in the left lane must turn left", "Use the left lane only if you are turning left.",
  lambda: plate() + words("LEFT LANE", "MUST", "TURN LEFT", size=10))
S("turn-left-any-time", "reg", "Left Turn on Red Permitted After Stopping", "you may turn left on a red light, after stopping, if the way is clear",
  "Stop at the red light, give way to pedestrians and other vehicles, then turn left when it is safe.",
  lambda: plate() + words("LEFT TURN", "ON RED", "PERMITTED", "AFTER", "STOPPING", size=8.2))
S("bus-lane", "reg", "Bus Lane", "the lane is for buses (and some other vehicles shown on the sign) during the times shown",
  "Drive in the lane only for up to 100 metres to enter or leave the road, or to turn.",
  lambda: plate() + rect(24, 18, 52, 30, "none", BLK, 3, 4) + T(50, 40, "BUS", 14) + T(50, 66, "LANE", 13) + T(50, 82, "7-9 am", 9))
S("transit-lane", "reg", "Transit Lane (T2)", "only vehicles carrying at least the number of people shown may use the lane during the times shown",
  "Use the lane only if at least two people are in your car, or for up to 100 metres to turn or enter the road.",
  lambda: plate() + T(50, 30, "TRANSIT", 10) + T(50, 44, "LANE", 10) + rect(32, 50, 36, 24, "none", BLK, 3, 3) + T(50, 68, "T2", 16) + T(50, 86, "4-7 pm", 9))
S("no-overtaking-turning", "reg", "Do Not Overtake Turning Vehicle", "the long vehicle ahead may use more than one lane to turn, so do not overtake it while it is turning",
  "Stay behind the long vehicle until it has finished turning.",
  lambda: wide(WHT, 54, BLK) + T(50, 45, "DO NOT OVERTAKE", 8) + T(50, 60, "TURNING VEHICLE", 8))
S("railway-crossing", "reg", "Railway Crossing", "a railway crosses the road here", "Slow down, look and listen both ways, and stop if a train is coming.",
  lambda: crossbuck())
S("hook-turn", "reg", "Right Turn from Left Only", "to turn right here you must make a hook turn from the left lane",
  "Move to the far left, go into the intersection and wait, then turn right when the lights on the road you are entering turn green.",
  lambda: plate() + words("RIGHT", "TURN", "FROM", "LEFT ONLY", size=10))
S("roundabout-give-way", "reg", "Roundabout (Give Way)", "you are coming to a roundabout and must give way to vehicles already on it",
  "Slow down and give way to every vehicle already on the roundabout.",
  lambda: give_way_tri() + round_cw(50, 38, 11, 3.5, 7))

# ---------------------------------------------------------------- warning (yellow diamonds)
S("curve-left", "warn", "Curve to the Left", "the road ahead curves to the left", "Slow down before the curve and keep left in your lane.",
  lambda: diamond() + _curve("left"))
S("curve-right", "warn", "Curve to the Right", "the road ahead curves to the right", "Slow down before the curve and keep left in your lane.",
  lambda: diamond() + _curve("right"))
S("sharp-turn", "warn", "Sharp Turn", "the road makes a sharp turn to the right", "Slow down a lot before the turn.", lambda: diamond() + _curve("right", True))
S("winding", "warn", "Winding Road", "a series of curves is ahead", "Slow down and keep left in your lane through the curves.",
  lambda: diamond() + arrow("M44 82C32 72 62 66 50 54S36 38 52 30", (56, 24), -60, 6, 12))
S("advisory-speed", "warn", "Advisory Speed", "the safe speed for the curve or hazard above it, in good conditions",
  "Slow to about the speed shown before you reach the curve.",
  lambda: rect(14, 22, 72, 56, YEL, BLK, 2, 4) + T(50, 54, "45", 24) + T(50, 70, "km/h", 10))
S("chevron", "warn", "Chevron Alignment", "the road turns sharply in the direction of the arrows", "Slow down and follow the curve.",
  lambda: rect(14, 4, 72, 92, YEL, BLK, 1.5, 4) + poly([(30, 22), (52, 50), (30, 78), (44, 78), (66, 50), (44, 22)], BLK))
S("crossroad", "warn", "Crossroad Ahead", "another road crosses the road ahead", "Slow down and watch for traffic from both sides.",
  lambda: diamond() + path("M50 82V18M18 50H82", BLK, 9))
S("side-road", "warn", "Side Road", "a side road joins from the left ahead", "Watch for vehicles coming out of the side road.",
  lambda: diamond() + path("M56 82V18M56 46L24 30", BLK, 8))
S("t-junction", "warn", "T-Intersection", "the road ends ahead and you must turn left or right", "Slow down and be ready to give way or stop.",
  lambda: diamond() + path("M50 82V36M20 36H80", BLK, 9))
S("roundabout", "warn", "Roundabout Ahead", "a roundabout is ahead, where traffic moves clockwise", "Slow down and be ready to give way to vehicles already on it.",
  lambda: diamond() + round_cw(50, 50, 18, 5, 11))
S("signals-ahead", "warn", "Traffic Signals Ahead", "traffic lights are ahead", "Be ready to stop at the lights.",
  lambda: diamond() + rect(40, 22, 20, 56, BLK, r=4) + circ(50, 32, 6, RED) + circ(50, 50, 6, YEL) + circ(50, 68, 6, "#1aa64a"))
S("stop-ahead", "warn", "Stop Sign Ahead", "a stop sign is ahead", "Slow down and be ready to stop.",
  lambda: diamond() + "<g transform='translate(36 20) scale(.28)'>%s</g>" % octagon() + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("give-way-ahead", "warn", "Give Way Sign Ahead", "a give way sign is ahead", "Slow down and be ready to give way.",
  lambda: diamond() + poly([(36, 22), (64, 22), (50, 46)], RED) + poly([(42, 26), (58, 26), (50, 39)], WHT) + arrow("M50 84V60", (50, 54), 270, 7, 12))
S("pedestrians", "warn", "Pedestrians", "people may be walking on or across the road ahead", "Slow down and be ready to stop for pedestrians.",
  lambda: diamond() + person(54, 22, 1.05))
S("children", "warn", "Children Crossing", "children may be crossing near a school or playground", "Slow down and watch for children.",
  lambda: diamond() + person(42, 28, 0.85) + person(62, 34, 0.7))
S("cyclists", "warn", "Cyclists", "bicycle riders may be on the road ahead", "Slow down and give cyclists enough room.",
  lambda: diamond() + bike(34, 62, 1.0))
S("kangaroos", "warn", "Kangaroos", "kangaroos often cross the road in this area", "Slow down, especially at dawn, dusk and at night, and do not swerve.",
  lambda: diamond() + roo(54, 24))
S("wombats", "warn", "Wombats", "wombats often cross the road in this area", "Slow down and watch the road edges, especially at night.",
  lambda: diamond() + wombat(27, 42))
S("cattle", "warn", "Stock (Cattle)", "cattle or other stock may be on the road", "Slow down and be ready to stop for animals on the road.",
  lambda: diamond() + cow(24, 34))
S("slippery", "warn", "Slippery When Wet", "the road is slippery when wet", "Slow down in wet weather; avoid sudden braking or steering.",
  lambda: diamond() + car(32, 24, 1.0) + path("M36 58C30 66 46 70 40 80M60 58C54 66 70 70 64 80", BLK, 4))
S("steep-descent", "warn", "Steep Descent", "a steep downhill grade is ahead", "Slow down and use a lower gear to control your speed.",
  lambda: diamond() + poly([(22, 52), (74, 74), (26, 74)], BLK) + "<g transform='translate(27 37) rotate(23)'>%s</g>" % truck(0, 0, 0.66))
S("narrow-bridge", "warn", "Narrow Bridge", "the bridge ahead is narrower than the road", "Slow down and make sure the way is clear before crossing.",
  lambda: diamond() + path("M30 84Q40 74 40 60V40Q40 26 30 16M70 84Q60 74 60 60V40Q60 26 70 16", BLK, 6))
S("road-narrows", "warn", "Road Narrows", "the road ahead gets narrower", "Slow down and keep well to the left.",
  lambda: diamond() + path("M34 84V62L42 46V18M66 84V62L58 46V18", BLK, 6))
S("form-one-lane", "warn", "Form One Lane", "two lanes ahead merge into one lane", "Merge smoothly; give way to the vehicle that is ahead of you.",
  lambda: diamond() + words("FORM", "ONE", "LANE", size=12))
S("divided-ends", "warn", "Divided Road Ends", "the median ends and traffic will soon go both ways on the same road",
  "Keep left; oncoming traffic will have no median between you.",
  lambda: diamond() + path("M36 84V60Q36 50 44 42V18M64 84V60Q64 50 56 42V18", BLK, 5) + rect(46, 56, 8, 28, BLK, r=4))
S("two-way", "warn", "Two-Way Traffic", "traffic ahead moves in both directions on the same road", "Keep left; vehicles will come towards you.",
  lambda: diamond() + arrow("M60 80V36", (60, 24), 270, 6, 12) + arrow("M40 20V64", (40, 76), 90, 6, 12))
S("dip", "warn", "Dip", "there is a dip in the road ahead that may hide vehicles or water", "Slow down; you may not see what is in the dip.",
  lambda: diamond() + T(50, 58, "DIP", 20))
S("floodway", "warn", "Floodway", "the road ahead may be covered by water after rain", "Check the depth indicator; if the road is flooded, do not drive through.",
  lambda: diamond() + T(50, 56, "FLOODWAY", 10.5))
S("low-clearance", "warn", "Low Clearance", "the bridge or structure ahead is only as high as shown", "Do not go under it if your vehicle is taller than the height shown.",
  lambda: diamond() + T(50, 56, "3.8 m", 15) + arrow("M50 32V26", (50, 20), 270, 3, 8) + arrow("M50 66V74", (50, 80), 90, 3, 8))
S("railway-ahead", "warn", "Railway Level Crossing Ahead", "a railway level crossing is ahead", "Slow down, look and listen, and be ready to stop for a train.",
  lambda: diamond() + path("M30 30L70 70M70 30L30 70", BLK, 8))
S("hazard-marker", "warn", "Hazard Marker", "an obstruction is at the edge of the road; pass on the side the stripes slope down to",
  "Keep to the side the stripes point down to and pass the object safely.",
  lambda: rect(30, 4, 40, 92, YEL, BLK, 1.5, 3) + "".join(poly([(30, 10 + 22 * i), (70, 30 + 22 * i), (70, 42 + 22 * i), (30, 22 + 22 * i)], BLK) for i in range(3)))
S("bump", "warn", "Bump", "there is a bump or uneven road ahead", "Slow down to keep control.", lambda: diamond() + path("M22 66H36Q50 40 64 66H78", BLK, 7))

# ---------------------------------------------------------------- roadwork (temporary)
S("roadwork", "temp", "Roadwork Ahead", "road works are ahead, with workers or machinery on or near the road",
  "Slow down, obey the roadwork speed limit and any traffic controller, and watch for workers.", lambda: diamond(ORG) + digger(40, 28))
S("worker", "temp", "Workers Ahead", "workers are on or beside the road ahead", "Slow down and give the workers room.",
  lambda: diamond(ORG) + words("WORKERS", "AHEAD", size=11))
S("prepare-to-stop", "temp", "Prepare to Stop", "a traffic controller or temporary signals ahead may stop you", "Slow down and be ready to stop.",
  lambda: diamond(ORG) + words("PREPARE", "TO", "STOP", size=11))
S("traffic-controller", "temp", "Traffic Controller Ahead", "a person with a STOP/SLOW bat is directing traffic ahead",
  "Slow down and follow the traffic controller's directions.",
  lambda: diamond(ORG) + person(50, 22, 1.0, walk=False) + path("M59 28V12", BLK, 2.5) + circ(60, 10, 6, BLK))
S("bat-stop", "temp", "Traffic Controller's STOP Bat", "you must stop and wait at the work zone", "Stop and wait until the bat is turned to SLOW.",
  lambda: circ(50, 50, 46, RED, WHT, 2) + T(50, 58, "STOP", 22, WHT))
S("bat-slow", "temp", "Traffic Controller's SLOW Bat", "you may go ahead slowly through the work zone", "Drive slowly and carefully past the work area.",
  lambda: circ(50, 50, 46, YEL, BLK, 2) + T(50, 58, "SLOW", 21))
S("detour", "temp", "Detour", "the road is closed ahead and traffic must take another route", "Follow the detour signs until you are back on your route.",
  lambda: wide(ORG, 46) + T(42, 56, "DETOUR", 15) + poly([(74, 44), (88, 50), (74, 56)], BLK))
S("lane-closed", "temp", "Lane Closed Ahead", "a lane is closed ahead for road works", "Move into the open lane early and smoothly, and merge in turn.",
  lambda: diamond(ORG) + words("LANE", "CLOSED", "AHEAD", size=11.5))
S("end-roadwork", "temp", "End Roadwork", "the road works are finished and the temporary limits end", "Return to the normal speed limit when it is safe.",
  lambda: wide(ORG, 46) + T(50, 55, "END ROADWORK", 9.5))

# ---------------------------------------------------------------- information
S("direction-green", "info", "Direction Sign (Green)", "the direction and distance to places, usually on rural roads and freeways",
  "Use it to plan your route and lane.",
  lambda: wide(GRN, 56, WHT) + T(44, 45, "Wagga", 12, WHT) + T(44, 64, "84 km", 11, WHT) + poly([(80, 46), (88, 54), (80, 62)], WHT))
S("direction-blue", "info", "Direction Sign (Blue)", "the direction to places and roads in a city or town",
  "Use it to find your way in town.",
  lambda: wide(BLU, 56, WHT) + T(44, 45, "City Centre", 11, WHT) + T(44, 64, "Parramatta Rd", 9.5, WHT) + poly([(80, 46), (88, 54), (80, 62)], WHT))
S("tourist", "info", "Tourist Sign", "the way to a tourist attraction or place of interest", "Follow it if you want to visit the attraction.",
  lambda: wide(BRN, 56, WHT) + T(46, 47, "Blue Mountains", 9.5, WHT) + T(46, 64, "Lookout", 10, WHT) + poly([(82, 46), (90, 54), (82, 62)], WHT))
S("hospital", "info", "Hospital", "a hospital is nearby", "Follow it if you need a hospital.", lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + T(50, 72, "H", 54, WHT))
S("fuel", "info", "Fuel", "fuel is available nearby", "Follow it if you need petrol or diesel.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + rect(30, 30, 26, 46, WHT, r=3) + rect(35, 36, 16, 12, BLU, r=1) + path("M56 40H64V66Q64 72 70 70", WHT, 4))
S("rest-area", "info", "Rest Area", "a rest area is ahead", "Use it to stop and rest when you feel tired.",
  lambda: wide(BLU, 54, WHT) + T(50, 46, "REST", 15, WHT) + T(50, 64, "AREA", 15, WHT))
S("disabled-parking", "info", "Parking for People with Disability", "the space is only for vehicles displaying a valid mobility parking permit",
  "Park here only if you have a valid mobility parking permit displayed.",
  lambda: rect(10, 10, 80, 80, BLU, WHT, 2, 6) + circ(48, 24, 5, WHT) + path("M48 32V52H62L68 70", WHT, 6, cap="round")
  + path("M38 46A16 16 0 1 0 62 66", WHT, 4) + path("M48 40H60", WHT, 5, cap="round"))
S("route-marker", "info", "Route Marker", "the number of the route you are on", "Use it to follow your route.",
  lambda: path("M14 16Q50 4 86 16V48Q86 78 50 96Q14 78 14 48Z", BLK, 2.5, GRN) + T(50, 54, "A", 18, YEL) + T(50, 76, "32", 20, YEL))
S("no-through-road", "info", "No Through Road", "the road is a dead end for vehicles", "Do not drive in unless you plan to turn around.",
  lambda: plate() + rect(36, 54, 28, 26, BLK, r=1) + path("M50 54V22", BLK, 9) + rect(30, 16, 40, 10, RED, r=1))

GROUP_NAMES = {"reg": "a regulatory sign (a rule you must obey)", "warn": "a warning sign (a hazard ahead)",
               "temp": "a temporary roadwork sign", "info": "a guide or information sign"}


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
    "broken": ("a single broken white line", "B", True),
    "single-solid": ("a single continuous white line", "S", False),
    "double-solid": ("two continuous white lines", "SS", False),
    "solid-your-side": ("two lines: continuous on your side and broken on the far side", "BS", False),
    "broken-your-side": ("two lines: broken on your side and continuous on the far side", "SB", True),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#a0522d", r=3) + T(72, 157, "YOU", 8, WHT)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road from above with centre lines'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
