# -*- coding: utf-8 -*-
"""
Malaysian road signs for the JPJ KPP theory test practice (drv.py my).
Regulatory signs: red ring = prohibitory, blue disc = mandatory, red octagon STOP (BERHENTI), triangle pointing down = give way (BERI LALUAN).
Warning signs are yellow diamonds with black symbols (drawn with the Australian sign helpers). Expressway direction signs are green,
other direction signs are blue, tourist signs are brown. Speed limits are in km/h; Malaysia drives on the left.
  SIGNS[key]: group (order / warn / info).  sign(key), one(key), board([keys]) as in uk_drv_signs.
"""
import uk_drv_signs as UK
import au_drv_signs as AU
from us_dmv_signs import octagon, diamond
from us_dmv_signs import T, poly, rect, circ, path, person, car, light, n

RED, BLU, GRN, BRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BRN, UK.BLK, UK.WHT, UK.YEL
ring, blue, tri, box = UK.ring, UK.blue, UK.tri, UK.box

SIGNS = {}


def S(key, group, name, meaning, action, draw=None):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw or UK.SIGNS[key]["draw"])


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def bus():
    return rect(26, 34, 48, 30, BLK, r=4) + rect(30, 38, 40, 11, WHT, r=1) + circ(36, 66, 5, BLK) + circ(64, 66, 5, BLK)


# ---------------------------------------------------------------- regulatory: prohibitory and mandatory
S("stop", "order", "Stop (BERHENTI)", "stop at the stop line and give way to traffic on the major road",
  "Stop completely at the white stop line, then move off only when it is safe.", lambda: octagon() + T(50, 58, "BERHENTI", 15, WHT))
S("give-way", "order", "Give way (BERI LALUAN)", "give way to traffic on the major road ahead",
  "Slow down, stop if you must at the broken white lines, and let traffic on the major road go first.",
  lambda: poly([(3, 8), (97, 8), (50, 94)], RED) + poly([(19, 17), (81, 17), (50, 75)], WHT) + T(50, 33, "BERI", 9.5) + T(50, 45, "LALUAN", 9.5))
S("no-entry", "order", "No entry", "vehicles may not go into the road from this direction", "Do not drive into the road; use another route.")
for v in (30, 50, 60, 70, 80, 90, 110):
    S("speed-%d" % v, "order", "Speed limit %d km/h" % v, "the maximum speed is %d km/h" % v,
      "Keep to %d km/h or less, and slower when conditions need it." % v, speed(v))
S("no-left-turn", "order", "No left turn", "you may not turn left", "Do not turn left here; go straight on or turn right.")
S("no-right-turn", "order", "No right turn", "you may not turn right", "Do not turn right here; go straight on or turn left.")
S("no-u-turn", "order", "No U-turn", "you may not make a U-turn", "Do not turn your vehicle round here.")
S("no-overtaking", "order", "No overtaking", "you may not overtake other vehicles", "Stay behind the vehicle in front until the restriction ends.")
S("no-vehicles", "order", "No vehicles", "no motor vehicles may use the road", "Do not drive into this road.")
S("no-pedestrians", "order", "No pedestrians", "pedestrians may not walk along or across the road here", "Do not walk on or across the road at this place.")
S("no-stopping", "order", "No stopping", "you may not stop your vehicle here at any time", "Do not stop, even to pick up or drop off a passenger.")
S("no-parking", "order", "No parking", "you may not park here", "Do not park; stop only briefly to pick up or drop off a passenger if no other rule forbids it.",
  lambda: circ(50, 50, 48, BLU, WHT, 1.5) + circ(50, 50, 38, BLU, RED, 7) + path("M24 24L76 76", RED, 7))
S("ahead-only", "order", "Ahead only", "you must go straight ahead", "Go straight on; do not turn.")
S("turn-left", "order", "Turn left", "you must turn left", "Turn left at this point.")
S("keep-left", "order", "Keep left", "you must pass on the left of the island or obstruction", "Keep to the left of the sign.")
S("bus-only", "order", "Buses only", "only buses may use this lane or road", "Do not drive into it in a car.",
  lambda: circ(50, 50, 48, BLU, WHT, 1.5) + rect(26, 34, 48, 30, WHT, r=4) + rect(30, 38, 40, 11, BLU, r=1) + circ(36, 66, 5, WHT) + circ(64, 66, 5, WHT))
S("no-horn", "order", "No horn", "you may not sound your horn", "Do not sound the horn except to avoid danger.",
  lambda: ring(poly([(32, 44), (44, 44), (62, 32), (62, 68), (44, 56), (32, 56)], BLK)) + path("M24 24L76 76", RED, 7))

# ---------------------------------------------------------------- warning signs (yellow diamonds)
for k, ak, nm, mean, act in [
    ("crossroads", "crossroad", "Crossroads ahead", "there is a crossroads ahead", "Slow down and look out for traffic from the side roads."),
    ("t-junction", "t-junction", "T-junction ahead", "the road ends at a T-junction ahead", "Slow down and be ready to give way or stop."),
    ("side-road", "side-road", "Side road ahead", "a side road joins from the left ahead", "Watch for vehicles coming out of the side road."),
    ("bend-right", "curve-right", "Bend to the right", "the road bends to the right ahead", "Slow down before the bend."),
    ("double-bend", "winding", "Winding road", "there is a series of bends ahead", "Slow down and keep to your lane through the bends."),
    ("roundabout-ahead", "roundabout", "Roundabout ahead", "there is a roundabout ahead", "Slow down and be ready to give way to traffic from your right."),
    ("road-narrows", "road-narrows", "Road narrows", "the road gets narrower ahead", "Slow down and watch for oncoming traffic."),
    ("traffic-signals", "signals-ahead", "Traffic lights ahead", "there are traffic lights ahead", "Be ready to stop at the lights."),
    ("slippery-road", "slippery", "Slippery road", "the road may be slippery, especially when wet", "Slow down and avoid harsh braking or steering."),
    ("steep-hill-down", "steep-descent", "Steep descent", "a steep downhill slope is ahead", "Slow down and use a lower gear before the slope."),
    ("children", "children", "Children crossing", "children may be crossing near a school ahead", "Slow down and look out for children."),
    ("pedestrian-crossing", "pedestrians", "Pedestrians ahead", "people may be walking on or across the road ahead", "Slow down and be ready to stop for people crossing."),
    ("narrow-bridge", "narrow-bridge", "Narrow bridge", "the bridge ahead is narrower than the road", "Slow down and make sure the bridge is clear before you cross."),
    ("uneven-road", "bump", "Uneven road", "the road surface ahead is uneven", "Slow down to keep control."),
    ("two-way", "two-way", "Two-way traffic", "traffic ahead moves in both directions on the same road", "Keep left; vehicles will come towards you."),
    ("railway-ahead", "railway-ahead", "Railway level crossing ahead", "a railway level crossing is ahead", "Slow down, look and listen for trains."),
]:
    S(k, "warn", nm, mean, act, AU.SIGNS[ak]["draw"])
S("road-works", "warn", "Road works ahead", "there are road works ahead", "Slow down, keep to any lower speed limit and watch for workers.",
  lambda: diamond() + AU.digger(40, 28))
S("animals", "warn", "Animals crossing", "cattle or other animals may be on the road ahead", "Slow down and be ready to stop for them.", AU.SIGNS["cattle"]["draw"])

# ---------------------------------------------------------------- information and direction signs
S("one-way-street", "info", "One-way street", "traffic in this road moves only in the direction of the arrow", "Drive only in the direction of the arrow.")
S("no-through-road", "info", "No through road", "the road is a dead end for vehicles", "Do not drive in unless you need to go there.")
S("parking", "info", "Parking place", "parking is allowed here", "You may park here, following any times or charges shown.")
S("hospital", "info", "Hospital ahead", "there is a hospital ahead", "Follow it if you need a hospital; drive quietly near it.")
S("tourist", "info", "Tourist attraction sign", "the way to a tourist attraction (brown background)", "Follow it if you want to visit the attraction.")
S("expressway-direction", "info", "Expressway direction sign", "directions on an expressway (green background)", "Use it to choose your lane and exit early.",
  lambda: rect(4, 14, 92, 72, GRN, WHT, 2, 6) + T(50, 42, "E1", 16, WHT) + T(50, 64, "Ipoh", 12, WHT) + path("M78 72V52", WHT, 4) + poly([(78, 44), (71, 54), (85, 54)], WHT))
S("direction", "info", "Direction sign on other roads", "directions to places on roads other than expressways (blue background)", "Use it to plan your route and lane.",
  lambda: rect(4, 14, 92, 72, BLU, WHT, 2, 6) + T(44, 42, "Klang", 12, WHT) + T(44, 64, "Shah Alam", 11, WHT) + path("M70 55H86", WHT, 4) + poly([(92, 55), (82, 48), (82, 62)], WHT))
S("toll", "info", "Toll plaza ahead", "a toll plaza is ahead where the toll is paid electronically",
  "Choose the right lane early and make sure your Touch 'n Go card, RFID tag or eWallet has enough balance.",
  lambda: rect(4, 14, 92, 72, BLU, WHT, 2, 6) + T(50, 52, "TOL", 26, WHT) + T(50, 74, "500 m", 11, WHT))


def ring_small(v):
    return circ(50, 68, 20, RED) + circ(50, 68, 15, WHT) + T(50, 75, str(v), 17)


GROUP_NAMES = {"order": "a regulatory sign (prohibitory or mandatory)", "warn": "a warning sign", "info": "an information or direction sign"}


def keys(group):
    return [k for k, v in SIGNS.items() if v["group"] == group]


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


# ---------- traffic lights (Malaysia: green, amber, red, then green; right-turn green arrow) ----------
LIGHTS = [
    ("red", ["on", None, None], "red", "Stop behind the white stop line and wait for green."),
    ("green", [None, None, "on"], "green", "Go if the junction is clear, giving way to pedestrians still crossing."),
    ("amber", [None, "on", None], "amber", "Stop at the stop line, unless you are so close that stopping suddenly would be unsafe."),
    ("green-arrow", ["on", None, "right"], "red with a green right-turn arrow", "You may turn right in the direction of the arrow if the way is clear."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic lights'>%s</svg></div>" % light(states, False)
