# -*- coding: utf-8 -*-
"""Picture and scene question makers for the LTO written exam practice in the Philippines (signs, lights, lines, plates, hand signals). Used by ph_drv_d1.py-d3.py."""
import itertools
from sci_common import item
import ph_drv_signs as S
import us_dmv_signs as US
from us_dmv import near, dot, cap
from ca_drv_q import lanes_svg, LANE_KIND, ORDERED

KINDS = list(S.GROUP_NAMES.values())


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + "What does this sign mean?", dot(a), [dot(x) for x in w],
                    "This is the “%s” sign: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        return item(S.one(k) + "You see this sign. What should you do?", a, w,
                    "The “%s” sign means %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + "What is this sign called?", a, w, "It is the “%s” sign: %s." % (a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a] + ["a temporary sign: a rule for one day only"]
        R.shuffle(w)
        return item(S.one(k) + "What kind of sign is this?", a, w[:3],
                    "Its shape and color show it is %s. The “%s” sign means %s." % (a, S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Which sign means “%s”?%s" % (cap(S.SIGNS[k]["meaning"]), S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s is the “%s” sign. The others: %s." % (letter, S.SIGNS[k]["name"],
                                                               "; ".join("%s = %s" % ("ABCD"[i], S.SIGNS[x]["name"]) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Which of these is %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s (%s) is %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                             " ".join("%s is %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='two road signs' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Which names match signs 1 and 2?" + svg, ans, w,
                  "Sign 1 is “%s” (%s). Sign 2 is “%s” (%s)." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


# ---------- shapes and colors ----------
SHAPES = [("a red eight-sided shape (octagon)", "stop"), ("a triangle pointing down with a red border", "give way"),
          ("a white disc with a red border and a number inside", "a speed limit"),
          ("a white disc with a red border and a red bar across a symbol", "the action shown is not allowed"),
          ("a yellow diamond", "a warning of a hazard ahead"), ("a blue square", "a service such as a hospital, gas station or parking"),
          ("a green rectangle", "directions and distances to places")]
COLORS = [("red", "stop, give way, or an action that is not allowed"), ("yellow", "a warning of a hazard ahead"),
          ("green", "directions and distances"), ("blue", "services such as a hospital, gas station or parking")]


def shape(R, lv):
    if R.random() < 0.55:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [cap(x[1]) for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("A road sign has the shape of %s. What does it usually tell you?" % s, cap(m), w[:3],
                        "You can recognize a sign by its shape and color from far away, before you can read it. %s means %s." % (cap(s), m))
        w = [cap(x[0]) for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Which kind of sign is used for %s?" % m, cap(s), w[:3], "%s means %s." % (cap(s), m))
    c, m = R.choice(COLORS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLORS if x[0] != c]
        R.shuffle(w)
        return item("In the Philippines, what does the color %s usually show on a road sign?" % c, cap(m), w[:3], "%s is used for %s." % (cap(c), m))
    w = [cap(x[0]) for x in COLORS if x[0] != c] + ["Purple"]
    R.shuffle(w)
    return item("Which color is used on road signs for %s?" % m, cap(c), w[:3], "%s is used for %s." % (cap(c), m))


# ---------- speed signs ----------
VEH = ["car", "SUV", "pickup", "van", "motorcycle"]


def speed(R, lv):
    v = R.choice([20, 30, 40, 50, 60, 80, 100])
    form = R.randrange(3)
    if form == 0:
        return item(S.speed_svg(v) + "What does this sign mean?", "The maximum speed allowed is %d km/h." % v,
                    ["You must drive at exactly %d km/h at all times." % v, "The minimum speed allowed is %d km/h." % v,
                     "%d km/h is the distance to the next town." % v],
                    "A number inside a red-bordered disc is a speed limit: the highest speed you may drive. In rain or heavy traffic you should drive slower.")
    if form == 1:
        cond = R.choice(["heavy rain is falling", "there is thick fog", "the road is flooded at the edges", "the sun is low and in your eyes",
                         "a procession is walking near a church", "it is night and there are no street lights", "children are leaving a school"])
        return item(S.speed_svg(v) + "You pass this sign in a %s and %s. What should you do?" % (R.choice(VEH), cond),
                    "Drive slower than %d km/h, at a speed that suits the conditions." % v,
                    ["Drive at %d km/h, because it is the posted limit." % v, "Drive a little faster than %d km/h to get through quickly." % v,
                     "Stop in the middle of the road until conditions improve."],
                    "The speed limit is the maximum for good conditions. When you cannot see far ahead or the road is slippery, slow down.")
    over = R.choice([5, 10, 15, 20, 25, 30])
    return item(S.speed_svg(v) + "You are driving at %d km/h on this road. What is true?" % (v + over),
                "You are %d km/h over the limit and must slow down." % over,
                ["You are within the limit, because there is a %d km/h margin." % over, "You must speed up, because %d km/h is a minimum." % v,
                 "The limit applies only to trucks, so you are fine."],
                "%d − %d = %d km/h over the speed limit. Over-speeding is a traffic violation." % (v + over, v, over))


# ---------- traffic lights (Philippines: right turn on red after stopping, unless a sign or red arrow forbids it) ----------
LIGHTS = [
    ("a steady red light", ["on", None, None], False, "Stop behind the stop line and wait. You may turn right only after stopping, when it is safe and no sign forbids it."),
    ("a steady yellow light", [None, "on", None], False, "Stop before the stop line, unless you are so close that you cannot stop safely."),
    ("a flashing yellow light", [None, "on", None], True, "Slow down and go ahead with caution, giving way to traffic and pedestrians."),
    ("a flashing red light", ["on", None, None], True, "Stop completely, then go only when the way is clear, as at a STOP sign."),
    ("a steady green light", [None, None, "on"], False, "Go if the way is clear, giving way to pedestrians and, when turning left, to oncoming traffic."),
    ("a green left arrow", [None, None, "left"], False, "You may turn left in the direction of the arrow; oncoming traffic is stopped, but watch for pedestrians."),
    ("a green right arrow", [None, None, "right"], False, "You may turn right in the direction of the arrow if the way is clear."),
]


def signal_q(R, lv):
    nm, st, fl, act = R.choice(LIGHTS)
    svg = S.light_svg(st, fl)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in LIGHTS if x[0] != nm], act)
        return item(svg + "The traffic lights show %s. What should you do?" % nm, act, w, act)
    w = [cap(x[0]) for x in LIGHTS if x[0] != nm]
    R.shuffle(w)
    return item(svg + "What do these traffic lights show?", cap(nm), w[:3], "They show %s. %s" % (nm, act))


ANS = {"wait": "Stop behind the stop line and wait for green", "turn": "Stop, then turn right carefully when the way is clear",
       "turnped": "Stop, let the pedestrian cross, then turn right", "stopsafe": "Stop before the stop line if you can do so safely",
       "go": "Go ahead, watching for anything in your way", "gw": "Give way to the oncoming vehicle, then turn when it is clear",
       "ped": "Give way to the pedestrian, then turn", "room": "Wait before the intersection until there is room on the other side",
       "slow": "Slow down and go ahead with caution", "stopgo": "Stop completely, then go only when the way is clear",
       "rgt": "Give way to the vehicle on your right, then go"}
L2 = {"a steady red light": "red", "a steady yellow light": "yel", "a flashing yellow light": "fyel", "a steady green light": "green",
      "a flashing red light": "fred"}
OTHER = {"No one else is near.": "none", "The road is completely empty.": "none",
         "A pedestrian is crossing the road you want to turn into.": "ped", "A woman with a child is crossing the road you want to enter.": "ped",
         "Schoolchildren are crossing the road you want to turn into.": "ped",
         "An oncoming jeepney is about to go straight through.": "onc", "An oncoming bus is about to go straight through.": "onc",
         "An oncoming car is about to go straight through.": "onc",
         "A tricycle is coming on the cross street from your right.": "rgt", "A truck is approaching on the cross street from your right.": "rgt",
         "Traffic is jammed on the far side, with no room for your car.": "full", "A line of jeepneys blocks the road on the far side.": "full"}
SIGN2 = {"": "", " A sign at the corner says NO RIGHT TURN ON RED SIGNAL.": "nortor", " A sign at the corner says TURN RIGHT ANYTIME WITH CARE.": "any"}


def rule_ph(L, m, o, s):
    if s and (L != "red" or m != "r"):
        return None
    if L == "red":
        if m == "r":
            if s == "nortor":
                return "wait" if o in ("none", "onc") else None
            return {"none": "turn", "ped": "turnped", "onc": "turn"}.get(o)
        return "wait" if o in ("none", "onc") else None
    if L == "yel":
        return "stopsafe" if o in ("none", "onc") else None
    if L == "fred":
        return "stopgo" if o in ("none", "rgt") else None
    if o == "full":
        return "room"
    if L == "fyel":
        if o == "rgt":
            return "rgt"
        if o == "ped":
            return "ped" if m in ("l", "r") else None
        if o == "onc":
            return "gw" if m == "l" else None
        return "slow"
    if o == "rgt":
        return None
    if o == "ped":
        return "ped" if m in ("l", "r") else None
    if o == "onc" and m == "l":
        return "gw"
    return "go"


def why_ph(k, L):
    if L == "fyel" and k in ("rgt", "slow", "gw"):
        return ("A flashing yellow light means go ahead with caution, as at an intersection without signals: give way to a vehicle on your right, "
                "and when turning left, to oncoming traffic.")
    return {"wait": "You must not go on a steady red light. A right turn on red is allowed only after stopping, when it is safe, and never where a sign or red arrow forbids it.",
            "turn": "A right turn on red is allowed after you stop, if the way is clear and no sign forbids it.",
            "turnped": "Even when a right turn on red is allowed, you must stop and give way to pedestrians.",
            "stopsafe": "Yellow means the light is about to turn red. Stop if you can do it safely; if you are too close to stop, go through with care.",
            "go": "You may go, but still watch for anyone in your path.",
            "gw": "When you turn left at a green light you must give way to oncoming vehicles going straight or turning right.",
            "ped": "When you turn, give way to pedestrians crossing the road you are turning into.",
            "room": "Do not enter an intersection if you cannot get through it; you would block the cross traffic.",
            "slow": "Go through with caution, ready to stop.",
            "rgt": "At an intersection without a working signal, give way to a vehicle coming from your right.",
            "stopgo": "A flashing red light means stop completely, as at a STOP sign, then go only when it is safe."}[k]


def scene(R, lv):
    L = R.choice(list(L2))
    m = R.choice(["go straight", "turn right", "turn left"])
    o = R.choice(list(OTHER))
    s = R.choice(list(SIGN2)) if R.random() < 0.35 else ""
    k = rule_ph(L2[L], {"go straight": "s", "turn right": "r", "turn left": "l"}[m], OTHER[o], SIGN2[s])
    if not k:
        return None
    bad = {k}
    if L2[L] == "fyel":
        bad |= {"stopsafe", "go", "stopgo", "turn", "turnped"}
    if L2[L] == "fred":
        bad |= {"slow", "go", "turn", "turnped"}
    if k == "turn":
        bad |= {"turnped"}
    w = near(R, [v for x, v in ANS.items() if x not in bad], ANS[k])
    return item("You are at %s and want to %s. %s%s What should you do?" % (L, m, o, s), ANS[k], w, why_ph(k, L2[L]))


def light_next(R, lv):
    seq = [("a steady green light", "a steady yellow light"), ("a steady yellow light", "a steady red light"), ("a steady red light", "a steady green light")]
    a0, a1 = R.choice(seq)
    opts = ["A steady green light", "A steady yellow light", "A steady red light", "A flashing yellow light", "A flashing red light"]
    w = [x for x in opts if x.lower() != a1]
    R.shuffle(w)
    return item("At ordinary traffic lights, what normally comes right after %s?" % a0, cap(a1), w[:3],
                "The usual order is green, yellow, red, and then green again.")


# ---------- center lines ----------
def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    if R.random() < 0.5:
        a = "Yes, if it is safe and you can see far enough ahead" if ok else "No, you must not cross the line to overtake"
        w = [x for x in ["Yes, if it is safe and you can see far enough ahead", "No, you must not cross the line to overtake",
                         "Only if the truck driver waves you on", "Yes, but only with your hazard lights on"] if x != a]
        return item(S.centre_svg(k) + "You are in the blue car behind a slow truck. The middle of the road has %s. May you cross the line to overtake?" % S.CENTRE[k][0],
                    a, w, "Look at the line nearer to you. A broken white line may be crossed to overtake when it is safe. "
                    "A solid yellow line on your side means no overtaking: you must not cross it.")
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only if you sound the horn first", "Only at night when the road is empty"] if x != a]
    return item(S.centre_svg(k) + "The middle of the road has %s. Is overtaking allowed for you here?" % S.CENTRE[k][0], a, w,
                "A solid yellow center line on your side means overtaking is not allowed. A broken white line on your side allows it when it is safe.")


LANES = [("a broken white line", True, "Broken white lines separate lanes; you may change lanes after signaling, when it is safe."),
         ("a solid white line", False, "A solid white line between lanes means you should stay in your lane; do not change lanes here."),
         ("a solid yellow line", False, "A solid yellow line must not be crossed."),
         ("a broken line with a solid line on your side", False, "The solid line on your side means you must not cross it.")]


def lane_line(R, lv):
    txt, ok, why = R.choice(LANES)
    a = "Yes, after signaling, when it is safe" if ok else "No, you must stay in your lane"
    w = ["Yes, after signaling, when it is safe", "No, you must stay in your lane", "Only if you sound your horn first", "Only after stopping"]
    return item("Two lanes going the same way are separated by %s. May you move into the other lane?" % txt, a, [x for x in w if x != a], why)


def lane_pic(R, lv):
    n_ = R.choice([2, 3, 4])
    idx = sorted(R.sample(range(5), n_))
    lanes = [ORDERED[i] for i in idx]
    if lanes[0] not in ("left only", "left and straight") or lanes[-1] not in ("straight and right", "right only", "straight only"):
        return None
    want = R.choice(["l", "s", "r"])
    go = {"l": "turn left", "s": "go straight", "r": "turn right"}[want]
    if R.random() < 0.5:
        ok = [i + 1 for i, l in enumerate(lanes) if want in LANE_KIND[l]]
        if not ok:
            return None
        a = cap(" or ".join("lane %d" % i for i in ok))
        opts = [cap(" or ".join("lane %d" % i for i in c)) for k in (1, 2, 3) for c in itertools.combinations(range(1, n_ + 1), k)]
        w = [x for x in dict.fromkeys(opts) if x != a]
        R.shuffle(w)
        w.sort(key=lambda x: abs(x.count(" or ") - a.count(" or ")))
        if len(w) < 3:
            return None
        it = item(lanes_svg(lanes) + "These are the lanes on your side of the road, numbered from the left. You want to %s. Which lane may you use?" % go, a, w[:3],
                  "Pick a lane whose arrow shows your direction, and move into it well before the intersection.")
        it["key"] = ",".join(lanes)
        return it
    you = R.randrange(n_)
    ok = want in LANE_KIND[lanes[you]]
    a = "Yes" if ok else "No, I must use a lane whose arrow allows it"
    w = [x for x in ["Yes", "No, I must use a lane whose arrow allows it", "Only if no one is behind me", "Only if I sound my horn first"] if x != a]
    it = item(lanes_svg(lanes, you) + "You are the blue car in lane %d. May you %s from this lane at the intersection?" % (you + 1, go), a, w,
              "The arrows show what vehicles in each lane must do. Lane %d is marked %s." % (you + 1, lanes[you]))
    it["key"] = ",".join(lanes)
    return it


# ---------- hand signals (RA 4136, Section 44; left-hand-drive vehicles, so the driver uses the LEFT arm) ----------
HAND = [("turn left", "left hand and arm stretched out horizontally"), ("turn right", "left hand and arm stretched upward"),
        ("stop or slow down", "left hand and arm stretched downward")]


def hand(R, lv):
    act, how = R.choice(HAND)
    extra = ["Right hand waved out of the passenger window", "Both hands raised above the roof", "Left hand making a circle"]
    if R.random() < 0.5:
        w = [cap(x[1]) for x in HAND if x[0] != act] + [R.choice(extra)]
        return item("Your turn signal lights are not working and you want to %s. What hand signal should you give?" % act, cap(how), w[:3],
                    "Under RA 4136, the driver signals with the left arm: out horizontally to turn left, upward to turn right, and downward to stop or slow down.")
    w = [cap(x[0]) for x in HAND if x[0] != act] + ["Let the vehicle behind overtake"]
    return item("The driver of the car in front puts the %s out of the window. What does the driver mean to do?" % how, cap(act), w[:3],
                "That hand signal means the driver will %s." % act)


# ---------- license plates ----------
def plate(R, lv):
    bg, fg, who, why = R.choice(S.PLATES)
    txt = "%s %04d" % ("".join(R.choice("ABCDEFGHJKLMNPRSTUVWXYZ") for _ in range(3)), R.randint(1000, 9999))
    form = R.randrange(3)
    if form == 0:
        w = [x[2] for x in S.PLATES if x[2] != who] + ["a vehicle that has not been registered yet"]
        return item(S.plate_svg(bg, fg, txt) + "A vehicle has this license plate. What kind of vehicle is it?", cap(who), [cap(x) for x in w], why)
    if form == 1:
        a = "%s plate with %s characters" % (bg, fg)
        w = ["%s plate with %s characters" % (x[0], x[1]) for x in S.PLATES if x[2] != who] + ["Green plate with white characters", "Blue plate with yellow characters"]
        w = [x for x in w if x.lower() != a][:3]
        return item("What colors does the license plate of %s have?" % who, cap(a), [cap(x) for x in w], why)
    hire = bg == "yellow"
    tx = R.choice(["carry paying passengers for hire", "be used for the owner's private travel only"])
    ok = hire if tx.startswith("carry") else (bg == "white" and fg == "black")
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only on weekends", "Only inside its home province"] if x != a]
    return item(S.plate_svg(bg, fg, txt) + "Is this vehicle registered to %s?" % tx, a, w, why)


# ---------- direction signs with distances ----------
TOWNS = ["San Isidro", "Santa Rosa", "San Jose", "Malolos", "Tarlac", "Lucena", "Batangas", "Dagupan", "Baguio", "Naga", "Iloilo", "Tagbilaran",
         "Bacolod", "Dumaguete", "Cabanatuan", "Lipa"]


def dest_svg(rows):
    g = "<rect x='2' y='2' width='196' height='%d' rx='8' fill='%s' stroke='#fff' stroke-width='3'/>" % (24 + 24 * len(rows), S.GRN)
    for i, (t, d) in enumerate(rows):
        y = 30 + 24 * i
        g += S.T(14, y, t, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='start'") + S.T(186, y, "%d" % d, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='end'")
    h = 28 + 24 * len(rows)
    return "<div class='qfig'><svg viewBox='0 0 200 %d' width='260' role='img' aria-label='green direction sign with distances'>%s</svg></div>" % (h, g)


def distance(R, lv):
    t = R.sample(TOWNS, 3)
    d = sorted(R.sample(range(4, 260), 3))
    svg = dest_svg(list(zip(t, d)))
    form = R.randrange(3)
    if form == 0:
        i = R.randrange(3)
        a = d[i]
        w = sorted({x for x in (d[(i + 1) % 3], d[(i + 2) % 3], a + 10, abs(a - 10) or 3) if x != a})[:3]
        return item(svg + "The numbers on this green sign are distances in kilometers. How far is it to %s?" % t[i], "%d km" % a, ["%d km" % x for x in w],
                    "Green guide signs list places with their distances in kilometers. %s is %d km away." % (t[i], a))
    if form == 1:
        a = d[2] - d[0]
        w = [d[2] + d[0], d[2], d[1] - d[0]]
        if len({a, *w}) < 4:
            return None
        return item(svg + "How much farther is %s than %s?" % (t[2], t[0]), "%d km" % a, ["%d km" % x for x in w], "%d km − %d km = %d km." % (d[2], d[0], a))
    v = R.choice([40, 60, 80])
    i = R.randrange(3)
    if (d[i] * 60) % v:
        return None
    a = d[i] * 60 // v
    w = sorted({x for x in (d[i], a * 2, a // 2, a + 15) if x != a and x > 1})[:3]
    if len(w) < 3:
        return None
    return item(svg + "You drive at a steady %d km/h. About how many minutes will it take to reach %s?" % (v, t[i]), "%d minutes" % a,
                ["%d minutes" % x for x in w], "At %d km/h you cover %d km in 60 minutes: %d × 60 ÷ %d = %d minutes." % (v, v, d[i], v, a))


def km_post(R, lv):
    a0 = R.randrange(10, 600)
    dd = R.randrange(3, 90)
    a1 = a0 + dd
    if R.random() < 0.5:
        w = [a1 + a0, a1, dd + 10]
        if len({dd, *w}) < 4:
            return None
        return item("You pass kilometer post %d, and later kilometer post %d on the same highway. How far have you driven?" % (a0, a1),
                    "%d km" % dd, ["%d km" % x for x in w], "Kilometer posts count the distance along the road: %d − %d = %d km." % (a1, a0, dd))
    return item("Your car breaks down just after kilometer post %d. What is the most useful thing to tell emergency services about where you are?" % a0,
                "The road name, your direction and kilometer post %d" % a0,
                ["Only that you are on a highway somewhere", "The color of the last road sign you passed", "How long you have been driving today"],
                "Kilometer posts show the distance in kilometers along the road. Give the road, your direction and the nearest post so help can find you quickly.")


NEEDS = [("fuel for your car", "gas"), ("a hospital", "hospital"), ("a place to eat", "food"), ("a place to stay overnight", "lodging"),
         ("a place to park", "parking"), ("a telephone", "telephone")]


def need(R, lv):
    n_, k = R.choice(NEEDS)
    others = [x[1] for x in NEEDS if x[1] != k]
    order = [k] + R.sample(others, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("You are looking for %s. Which sign should you follow?%s" % (n_, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "Sign %s is the “%s” sign. Blue service signs show facilities like these." % (letter, S.SIGNS[k]["name"]))
    it["key"] = ",".join(order)
    return it
