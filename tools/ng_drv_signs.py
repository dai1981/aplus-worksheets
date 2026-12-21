# -*- coding: utf-8 -*-
"""
Road signs for the FRSC driver's licence test practice (drv.py ng), drawn in a 100 x 100 box.
Groups as in the Nigeria Highway Code: warning signs (red triangle), regulatory signs (red ring or STOP and GIVE WAY),
mandatory signs (blue circle) and informatory signs (rectangles). Traffic keeps to the right; roundabouts run anticlockwise.
  SIGNS[key]: group, nr, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import dk_drv_signs as DK
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, car, light, n

RED, BLU, GRN, BLK, WHT, YEL = DK.RED, DK.BLU, DK.GRN, DK.BLK, DK.WHT, DK.YEL
GRY = DK.GRY

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr="", name=name, meaning=meaning, action=action, draw=draw)


def dk(k):
    return DK.SIGNS[k]["draw"]


def stop_sign():
    return octagon() + T(50, 59, "STOP", 25, WHT)


def give_way():
    return DK.give_way() + T(50, 40, "GIVE", 10, BLK) + T(50, 51, "WAY", 10, BLK)


def speed(v):
    return lambda: DK.yring(T(50, 63, str(v), 34 if v < 100 else 27))


def hump():
    return DK.ytri(path("M22 74Q50 50 78 74", BLK, 6))


# ---------------------------------------------------------------- warning signs (W)
S("bend", "W", "bend to the right", "there is a bend to the right ahead", "Slow down before the bend and keep to your side of the road.", dk("kurve"))
S("double-bend", "W", "double bend", "there is a double bend ahead, first to the left", "Slow down in good time and do not overtake.", dk("kurver"))
S("crossroads", "W", "crossroads", "there is a crossroads ahead", "Slow down and be ready to give way.", dk("kryds"))
S("roundabout-ahead", "W", "roundabout ahead", "there is a roundabout ahead", "Slow down and be ready to give way to traffic already on the roundabout.", dk("rundkorsel-a"))
S("gated-crossing", "W", "level crossing with gates", "there is a railway level crossing with gates or barriers ahead", "Slow down and watch for flashing lights and closing gates.", dk("bomme"))
S("ungated-crossing", "W", "level crossing without gates", "there is a railway level crossing without gates ahead", "Slow down, look both ways and listen for trains.", dk("uden-bomme"))
S("road-narrows", "W", "road narrows", "the road ahead becomes narrower on both sides", "Slow down and watch for oncoming vehicles.", dk("indsnaevring"))
S("roadworks", "W", "road works", "there are road works ahead", "Slow down and watch for workers, machines and changes to the lanes.", dk("vejarbejde"))
S("slippery", "W", "slippery road", "the road ahead may be slippery", "Drive gently and avoid harsh braking, steering and acceleration.", dk("glat"))
S("pedestrians", "W", "pedestrian crossing ahead", "there is a pedestrian crossing ahead", "Slow down and be ready to stop for pedestrians.", dk("fodgaengere-a"))
S("children", "W", "children", "children may cross, for example near a school or playground", "Drive slowly and be ready to stop.", dk("born"))
S("cattle", "W", "cattle crossing", "cattle and other animals may be on or crossing the road", "Slow down, do not hoot at the animals and be ready to stop.", dk("kvaeg"))
S("steep-hill", "W", "steep hill downwards", "there is a steep hill going down ahead", "Change to a lower gear in good time and use the engine to help you brake.", dk("bakke"))
S("bumpy", "W", "uneven road", "the road surface ahead is uneven", "Slow down.", dk("ujaevn"))
S("hump", "W", "speed bump", "there is a speed bump ahead", "Slow down before the bump.", hump)
S("cyclists", "W", "cyclists", "cyclists may cross or ride on the road ahead", "Look out for cyclists and give them plenty of room.", dk("cyklister"))
S("signals-ahead", "W", "traffic lights ahead", "there are traffic lights ahead", "Be ready to stop if the lights show red.", dk("lys-a"))
S("danger", "W", "other danger", "there is a danger ahead that has no sign of its own", "Slow down; a plate below the sign may say what the danger is.", dk("fare"))

# ---------------------------------------------------------------- regulatory signs (R)
S("give-way", "R", "give way", "you must give way to traffic on the road you are entering", "Slow down, stop if you need to, and let traffic on the main road go first.", give_way)
S("stop", "R", "stop", "you must stop completely and then give way", "Always stop at the stop line, then go only when it is safe.", stop_sign)
for v in (30, 40, 50, 60, 80, 100):
    S("speed-%d" % v, "R", "speed limit %d km/h" % v, "you must not drive faster than %d km/h" % v,
      "Keep to %d km/h or less, and slower when conditions require it." % v, speed(v))
S("no-vehicles", "R", "no motor vehicles", "no vehicles may use the road in either direction", "Do not drive in; find another route.", dk("lukket"))
S("no-entry", "R", "no entry", "you must not drive into the road from this direction", "Do not drive in; it is a one-way road coming towards you.", dk("indkorsel"))
S("no-cycling", "R", "no cycling", "cyclists must not ride here", "As a cyclist, get off and push your bicycle.", dk("cykel-forbud"))
S("no-left", "R", "no left turn", "you must not turn left at the next junction", "Do not turn left; go straight on or turn right.", dk("venstre-forbud"))
S("no-right", "R", "no right turn", "you must not turn right at the next junction", "Do not turn right; go straight on or turn left.", dk("hojre-forbud"))
S("no-u-turn", "R", "no U-turn", "you must not make a U-turn here", "Do not turn round at this place.", dk("u-vending"))
S("no-overtaking", "R", "no overtaking", "you must not overtake other motor vehicles", "Stay behind the vehicle in front until the restriction ends.", dk("overhaling"))
S("no-parking", "R", "no parking", "you must not park here, but you may stop briefly to pick up or set down passengers", "Do not park; stop only briefly to pick up or set down.", dk("parkering-forbudt"))
S("no-stopping", "R", "no stopping", "you must not stop or park here at all", "Do not stop, not even to drop someone off.", dk("standsning-forbudt"))

# ---------------------------------------------------------------- mandatory signs (M)
S("roundabout", "M", "roundabout", "traffic goes round the central island in the direction of the arrows", "Drive anticlockwise round the island.", dk("rundkorsel"))
S("keep-right", "M", "keep right", "you must pass on the right of the sign", "Pass the sign on its right-hand side.", dk("hojre-om"))
S("ahead-only", "M", "ahead only", "you must go straight on", "Go straight ahead; do not turn.", dk("ligeud"))

# ---------------------------------------------------------------- informatory signs (I)
S("parking", "I", "parking", "you may park here", "Park here; read any plate below the sign for times and limits.", dk("parkering"))
S("zebra", "I", "pedestrian crossing", "this is a pedestrian crossing (zebra crossing)", "Give way to pedestrians who are on or stepping onto the crossing.", dk("fodgaengerfelt"))
S("dead-end", "I", "no through road", "the road is a dead end for vehicles", "Drive in only if you need to go there or want to turn round.", dk("blind-vej"))
S("one-way", "I", "one-way road", "traffic may only go in the direction of the arrow", "Drive only in the direction of the arrow.", dk("ensrettet"))

GROUP_NAMES = {"W": "warning signs", "R": "regulatory signs", "M": "mandatory signs", "I": "informatory signs"}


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
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='four road signs A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


LIGHTS = [
    ("red", ["on", None, None], "a red light", "Stop behind the stop line and wait."),
    ("green", [None, None, "on"], "a green light", "Go if the way is clear; when turning, give way to pedestrians crossing."),
    ("amber", [None, "on", None], "an amber light", "Stop, unless you are so close that you cannot stop safely."),
    ("amber-flash", [None, "flash", None], "a flashing amber light", "Go on with great care and give way as the signs and rules require."),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='traffic light'>%s</svg></div>" % light(st, fl)


CENTRE = {
    "solid": ("single solid line", "S", False),
    "double": ("double solid line", "SS", False),
    "broken": ("short broken line", "B", True),
    "warning": ("warning line (long dashes, short gaps)", "V", True),
    "broken-near": ("solid line with a broken line on your side", "BS", True),
    "solid-near": ("broken line with a solid line on your side", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        elif p == "V":
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='30 8'/>" % (x, WHT)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='10 22'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='road seen from above'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
