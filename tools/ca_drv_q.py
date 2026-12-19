# -*- coding: utf-8 -*-
"""Picture question makers for the Canadian knowledge test practice (signs, speed signs, signals, lines). Used by ca_drv_d1.py."""
from sci_common import item
import ca_drv_signs as S
import us_dmv_signs as US
from us_dmv import near, dot, cap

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
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "What kind of sign is this?", a, w[:3],
                    "Its shape and colour show it is %s. The “%s” sign means %s." % (a, S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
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


# ---------- shapes and colours ----------
SHAPES = [("an eight-sided shape (octagon)", "stop"), ("a triangle pointing down", "yield the right-of-way"),
          ("a red circle with a red line across it", "the action shown is not allowed"), ("a green circle", "the action shown is allowed"),
          ("a diamond", "a warning of a hazard ahead"), ("a five-sided shape (pentagon)", "a school zone"),
          ("an X (crossbuck)", "a railway crossing"), ("an orange and red triangle", "a slow-moving vehicle")]
COLOURS = [("orange", "temporary road construction or maintenance"), ("green", "directions and distances"),
           ("blue", "services such as fuel, food or a hospital"), ("yellow", "a general warning of a hazard"),
           ("fluorescent yellow-green", "school zones and pedestrian areas"), ("red", "stop, yield or an action that is not allowed")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [cap(x[1]) for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("A road sign has the shape of %s. What does it usually tell you?" % s, cap(m), w[:3],
                        "Learn the shapes: you can recognize them from far away, or when snow covers the words. %s means %s." % (cap(s), m))
        w = [cap(x[0]) for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Which sign shape is used for %s?" % m, cap(s), w[:3], "%s means %s." % (cap(s), m))
    c, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != c]
        R.shuffle(w)
        return item("What does a %s background usually show on a road sign?" % c, cap(m), w[:3], "%s signs are used for %s." % (cap(c), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != c]
    R.shuffle(w)
    return item("Which background colour is used for %s?" % m, cap(c), w[:3], "%s signs are used for %s." % (cap(c), m))


# ---------- speed signs ----------
def speed(R, lv):
    v = R.choice(range(30, 115, 10) if R.random() < 0.6 else range(40, 105, 20))
    form = R.randrange(3)
    if form == 0:
        return item(S.speed_svg(v) + "What does this sign mean?", "The highest legal speed is %d km/h in good conditions." % v,
                    ["You must drive exactly %d km/h at all times." % v, "The lowest legal speed is %d km/h in good conditions." % v,
                     "%d km/h is a suggested speed for the curve ahead." % v],
                    "A white MAXIMUM sign gives the speed limit for good conditions. In rain, snow, fog or heavy traffic you must drive slower.")
    if form == 1:
        cond = R.choice(["it is snowing heavily", "there is thick fog", "the road is covered in ice", "heavy rain is falling"])
        return item(S.speed_svg(v) + "You pass this sign and %s. What should you do?" % cond,
                    "Drive slower than %d km/h, at a speed that suits the conditions." % v,
                    ["Drive at %d km/h, because it is the posted limit." % v, "Drive a little faster than %d km/h to get home sooner." % v,
                     "Stop on the shoulder until the weather is perfect."],
                    "The posted limit is the maximum for good conditions. When the road is slippery or you cannot see far ahead, slow down.")
    over = R.choice([10, 20, 30])
    return item(S.speed_svg(v) + "You are driving at %d km/h on this road. What is true?" % (v + over),
                "You are %d km/h over the limit and must slow down." % over,
                ["You are within the limit, since signs allow a %d km/h margin." % over, "You must speed up, because %d km/h is a minimum." % v,
                 "The limit only applies to trucks, so you are fine."],
                "%d − %d = %d km/h over the posted maximum." % (v + over, v, over))


# ---------- traffic signals (US-style heads, Canadian rules) ----------
def signals(P):
    flash = ("you may turn left, go straight or turn right, because oncoming traffic still has a red light (an advance green)"
             if P["id"] == "on" else
             "the light is pedestrian-controlled: go through with caution, ready to stop if a pedestrian has pressed the button")
    return [
        ("a steady red light", ["on", None, None], False,
         "Stop at the stop line and wait. You may turn right after a full stop if it is safe and no sign forbids it."),
        ("a flashing red light", ["on", None, None], True, "Treat it like a stop sign: stop completely, then go when it is safe."),
        ("a steady yellow (amber) light", [None, "on", None], False,
         "The light is about to turn red. Stop if you can do so safely; if you cannot stop safely, go through with caution."),
        ("a flashing yellow (amber) light", [None, "on", None], True, "Slow down and drive through with caution."),
        ("a steady green light", [None, None, "on"], False, "Go if the way is clear, after yielding to pedestrians and vehicles still in the intersection."),
        ("a flashing green light", [None, None, "on"], True, cap(flash) + "."),
        ("a green left arrow", [None, None, "left"], False, "You may turn left; oncoming traffic is stopped, but check for pedestrians first."),
        ("a red light with a green right arrow", ["on", None, "right"], False, "You may turn right in the direction of the arrow if the way is clear."),
    ]


def signal_q(P):
    L = signals(P)

    def f(R, lv):
        nm, st, fl, act = R.choice(L)
        svg = US.signal_svg(st, fl)
        if R.random() < 0.6:
            w = near(R, [x[3] for x in L if x[0] != nm], act)
            return item(svg + "The traffic light shows %s. What should you do?" % nm, act, w, act)
        w = [cap(x[0]) for x in L if x[0] != nm]
        R.shuffle(w)
        return item(svg + "What does this traffic light show?", cap(nm), w[:3], "It shows %s. %s" % (nm, act))
    return f


def ped_q(R, lv):
    k, nm, act = R.choice(US.PED)
    w = [x[2] for x in US.PED if x[0] != k] + ["Drivers may go through without looking for people."]
    return item(US.ped_svg(k) + "What does this pedestrian signal mean?", act, w[:3], "The signal shows %s. %s" % (nm, act))


def passing_line(R, lv):
    k = R.choice(list(US.LINES))
    ok = US.can_pass(k)
    a = "Yes, if it is safe and the way ahead is clear" if ok else "No, passing is not allowed from your side"
    w = [x for x in ["Yes, if it is safe and the way ahead is clear", "No, passing is not allowed from your side",
                     "Only if the truck driver waves you on", "Yes, but only with your hazard lights on"] if x != a]
    return item(US.road_svg(k) + "You are in the blue car behind a slow truck. The centre of the road has %s. May you pass?" % US.LINES[k][0], a, w,
                "Yellow lines divide traffic going in opposite directions. Look at the line on your side: a broken line means you may pass when it is safe; "
                "a solid line on your side means you must not.")


# ---------- signal scenes ----------
ACT = {"wait": "Stop and wait until the light changes", "turn": "Stop completely, then turn right when it is safe",
       "stopgo": "Stop completely, then go when it is safe", "go": "Go ahead, watching for anything in your way",
       "yield": "Yield to anyone in your way, then go when it is clear", "stopsafe": "Stop if you can do so safely",
       "slow": "Slow down and go through with caution", "ped": "Wait for the pedestrian to finish crossing, then go"}
LIGHTS = {"a steady red light": "red", "a flashing red light": "fred", "a steady yellow light": "yel", "a flashing yellow light": "fyel",
          "a steady green light": "green", "a green left arrow": "garrow", "a dark signal (the power is out)": "dark"}
MOVES = {"go straight": "s", "turn right": "r", "turn left": "l"}
SITS = {"No one else is near.": "clear", "A pedestrian is crossing the street you want to enter.": "ped",
        "An oncoming car is about to go straight through.": "onc", "A car from the cross street is still in the intersection.": "stuck"}


def light_rule(L, m, s):
    if L in ("fred", "dark"):
        return "stopgo"
    if L == "red":
        return "turn" if m == "r" else "wait"
    if L == "yel":
        return "stopsafe"
    if L == "garrow" and m != "l":
        return None
    if s == "ped" and m in ("r", "l"):
        return "ped"
    if s == "stuck":
        return "yield"
    if L == "fyel":
        return "slow" if s == "clear" else "yield"
    if L == "garrow":
        return "go"
    if s == "onc" and m == "l":
        return "yield"
    return "go"


WHY = {"stopgo": "A flashing red light, or traffic lights that are not working, means you treat the intersection like a stop sign (an all-way stop).",
       "wait": "You may not go straight or turn left on a steady red light.",
       "turn": "In Canada you may turn right on a red light after a full stop, unless a sign forbids it, yielding to pedestrians and traffic.",
       "stopsafe": "Yellow means red is coming. Stop if you can do it safely; if you are too close to stop, go through carefully.",
       "go": "You have the right-of-way, but still watch for anyone in your path.",
       "slow": "A flashing yellow light means slow down and drive through with caution.",
       "yield": "You must yield to oncoming traffic, or to anyone already in the intersection, before you go.",
       "ped": "Pedestrians crossing the road you are turning into have the right-of-way."}


def signal_scene(R, lv):
    L = R.choice(list(LIGHTS))
    m = R.choice(list(MOVES))
    s = R.choice(list(SITS))
    k = light_rule(LIGHTS[L], MOVES[m], SITS[s])
    if not k:
        return None
    w = [v for x, v in ACT.items() if x != k]
    R.shuffle(w)
    return item("You are at %s and want to %s. %s What should you do?" % (L, m, s), ACT[k], w[:3], WHY[k])


LANES = [("a broken white line", True, "Broken white lines separate lanes going the same way; you may change lanes when it is safe."),
         ("a solid white line", False, "A solid white line means you should stay in your lane; do not change lanes here."),
         ("a solid white line next to a broken white line on your side", True, "The broken line on your side allows the change when it is safe."),
         ("a broken white line next to a solid white line on your side", False, "The solid line on your side means you must not change lanes.")]


def lane_line(R, lv):
    txt, ok, why = R.choice(LANES)
    a = "Yes, when it is safe" if ok else "No, you should stay in your lane"
    w = ["Yes, when it is safe", "No, you should stay in your lane", "Only if you sound your horn first", "Only after stopping"]
    return item("Two lanes going the same way are separated by %s. May you move into the other lane?" % txt, a, [x for x in w if x != a], why)


def yellow_turn(R, lv):
    k = R.choice(list(US.LINES))
    act = R.choice(["pass a slow car", "turn left into a driveway"])
    if act == "turn left into a driveway":
        a = "Yes, when it is safe"
        why = "You may cross yellow centre lines, even solid ones, to turn left into or out of a driveway or side road when it is safe, but not to pass."
    else:
        a = "Yes, when it is safe" if US.can_pass(k) else "No"
        why = "To pass, the yellow line on your side must be broken, and the way ahead must be clear."
    w = ["Yes, when it is safe", "No", "Only at night", "Only on a motorcycle"]
    return item("The centre of a two-lane road has %s. May you cross it to %s?" % (US.LINES[k][0], act), a, [x for x in w if x != a], why)


ARROWS = {"a left arrow": "l", "a straight arrow": "s", "a right arrow": "r", "a straight-and-right arrow": "sr", "a straight-and-left arrow": "sl"}


def lane_arrow(R, lv):
    t = R.choice(list(ARROWS))
    m = R.choice(list(MOVES))
    ok = MOVES[m] in ARROWS[t]
    a = "Yes" if ok else "No, you must move to a lane that allows it"
    w = ["Yes", "No, you must move to a lane that allows it", "Only if no one is behind you", "Only if you signal first"]
    return item("The pavement in your lane shows %s at the intersection. You want to %s. May you do it from this lane?" % (t, m), a, [x for x in w if x != a],
                "Lane arrows must be obeyed. Vehicles in the lane must go in a direction the arrow shows. Change lanes well before the intersection.")


# ---------- bigger intersection scenes (light x move x other road user x sign) ----------
ANS = {"wait": "Stop and wait for a green light", "turn": "Stop completely, then turn when it is safe",
       "stopgo": "Stop completely, then go when it is safe", "go": "Go ahead, watching for anything in your way",
       "yield": "Yield to the other traffic, then go when it is clear", "stopsafe": "Stop if you can do so safely",
       "slow": "Slow down and go through with caution", "ped": "Let the pedestrian finish crossing, then turn",
       "cyc": "Let the cyclist go by first, then turn", "room": "Wait before the intersection until there is room on the other side",
       "turnped": "Stop completely, let the pedestrian cross, then turn"}
L2 = {"a steady red light": "red", "a flashing red light": "fred", "a steady yellow light": "yel", "a flashing yellow light": "fyel",
      "a steady green light": "green", "a flashing green light": "fgreen", "a dark signal (the power is out)": "dark"}
OTHER = {"No one else is near.": "none", "A pedestrian is crossing the road you want to turn into.": "ped",
         "A cyclist is riding straight ahead in the bicycle lane on your right.": "cyc", "An oncoming car is about to go straight through.": "onc",
         "A car from the cross street is still in the intersection.": "stuck",
         "Traffic is backed up on the far side, with no room for your car.": "full"}
SIGN2 = {"": "", " A sign at the corner says NO RIGHT TURN ON RED.": "nortor", " Both roads are one-way streets going your way.": "oneway"}


def rule2(pid, L, m, o, s):
    if s == "nortor" and m != "r":
        return None
    if s == "oneway" and (m != "l" or o == "onc"):
        return None
    if o == "onc" and m == "s" and L not in ("green",):
        pass
    if L in ("fred", "dark"):
        return "stopgo" if o in ("none", "onc") else None
    if L == "red":
        if m == "r":
            if s == "nortor":
                return "wait"
            return {"none": "turn", "ped": "turnped", "onc": "turn"}.get(o)
        if m == "l" and s == "oneway":
            return {"none": "turn", "ped": "turnped"}.get(o)
        return "wait" if o in ("none", "onc") else None
    if L == "yel":
        return "stopsafe" if o in ("none", "onc") else None
    # green, flashing yellow, flashing green
    if o == "full":
        return "room"
    if o == "stuck":
        return "yield"
    if o == "ped":
        return "ped" if m in ("r", "l") else None
    if o == "cyc":
        return "cyc" if m == "r" else None
    if L == "fyel":
        return "slow" if o == "none" else ("yield" if (o == "onc" and m == "l") else "slow")
    if L == "fgreen" and pid == "on":
        return "go"            # advance green: oncoming traffic is held on red
    if L == "fgreen":
        return "yield" if (o == "onc" and m == "l") else "slow"
    if o == "onc" and m == "l":
        return "yield"
    return "go"


def why2(pid, k, L):
    if L == "fgreen" and pid == "on" and k == "go":
        return "In Ontario a flashing green light is an advance green: oncoming traffic still has a red light, so you may turn left."
    if L == "fgreen" and pid == "bc":
        return "In B.C. a flashing green light is pedestrian-controlled: go with caution, and yield to oncoming traffic when you turn left."
    return {"wait": "You may not go on a steady red light (except a right turn after a full stop, where no sign forbids it).",
            "turn": "After a full stop you may turn right on red (or left from a one-way street onto a one-way street) when it is safe and no sign forbids it.",
            "turnped": "You may turn on red only after a full stop, and you must yield to pedestrians crossing.",
            "stopgo": "A flashing red light, or signals that are not working, means you stop and then go as at an all-way stop.",
            "stopsafe": "Yellow means red is coming. Stop if you can do it safely; if you are too close, go through carefully.",
            "go": "You have the right-of-way, but still watch for anyone in your path.",
            "slow": "Go through with caution, ready to stop.",
            "yield": "You must yield to oncoming traffic, or to anyone still in the intersection, before you go.",
            "ped": "Pedestrians crossing the road you turn into have the right-of-way.",
            "cyc": "When you turn right across a bicycle lane, let cyclists going straight go first.",
            "room": "Do not enter an intersection if you cannot get all the way through it; you would block cross traffic."}[k]


def scene2(P):
    pid = P["id"]

    def f(R, lv):
        L = R.choice(list(L2))
        m = R.choice(["go straight", "turn right", "turn left"])
        o = R.choice(list(OTHER))
        s = R.choice(list(SIGN2)) if R.random() < 0.35 else ""
        k = rule2(pid, L2[L], {"go straight": "s", "turn right": "r", "turn left": "l"}[m], OTHER[o], SIGN2[s])
        if not k:
            return None
        w = near(R, [v for x, v in ANS.items() if x != k], ANS[k])
        return item("You are at %s and want to %s. %s%s What should you do?" % (L, m, o, s), ANS[k], w, why2(pid, k, L2[L]))
    return f


# ---------- guide signs with distances ----------
TOWNS = ["Maple Ridge", "Cedarvale", "Pine Lake", "Riverton", "Elm Grove", "Silver Creek", "Bayfield", "Fox Hollow", "Granite Falls", "Willow Bend",
         "Clearwater", "Stony Point", "Oak Bluff", "Birch Bay", "Spruce Hill", "Eagle Rock"]


def dest_svg(rows):
    g = "<rect x='2' y='2' width='196' height='%d' rx='8' fill='%s' stroke='#fff' stroke-width='3'/>" % (24 + 24 * len(rows), S.GRN)
    for i, (t, d) in enumerate(rows):
        y = 30 + 24 * i
        g += S.T(14, y, t, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='start'") + S.T(186, y, "%d" % d, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='end'")
    h = 28 + 24 * len(rows)
    return ("<div class='qfig'><svg viewBox='0 0 200 %d' width='260' role='img' aria-label='green distance sign'>%s</svg></div>" % (h, g))


def distance(R, lv):
    t = R.sample(TOWNS, 3)
    d = sorted(R.sample(range(4, 160), 3))
    rows = list(zip(t, d))
    form = R.randrange(3)
    svg = dest_svg(rows)
    if form == 0:
        i = R.randrange(3)
        a = d[i]
        w = sorted({x for x in (d[(i + 1) % 3], d[(i + 2) % 3], a + 10, abs(a - 10) or 3) if x != a})[:3]
        return item(svg + "The numbers on this green sign are distances in kilometres. How far is it to %s?" % t[i], "%d km" % a, ["%d km" % x for x in w],
                    "Green guide signs list places with their distances in kilometres. %s is %d km away." % (t[i], a))
    if form == 1:
        a = d[2] - d[0]
        w = [d[2] + d[0], d[2], d[1] - d[0]]
        if len({a, *w}) < 4:
            return None
        return item(svg + "How much farther is %s than %s?" % (t[2], t[0]), "%d km" % a, ["%d km" % x for x in w],
                    "%d km − %d km = %d km." % (d[2], d[0], a))
    v = R.choice([60, 90, 120])
    i = R.randrange(3)
    if (d[i] * 60) % v:
        return None
    a = d[i] * 60 // v
    w = sorted({x for x in (d[i], a * 2, a // 2, a + 15) if x != a and x > 1})[:3]
    if len(w) < 3:
        return None
    return item(svg + "You drive at a steady %d km/h. About how many minutes will it take to reach %s?" % (v, t[i]), "%d minutes" % a,
                ["%d minutes" % x for x in w], "At %d km/h you cover %s km a minute: %d ÷ %s = %d minutes." % (v, {60: "1", 90: "1.5", 120: "2"}[v], d[i], {60: "1", 90: "1.5", 120: "2"}[v], a))


def km_marker(R, lv):
    a0 = R.randrange(10, 600)
    dd = R.randrange(3, 90)
    a1 = a0 + dd
    if R.random() < 0.5:
        w = [a1 + a0, a1, dd + 10]
        return item("You pass kilometre marker %d, and later kilometre marker %d on the same highway. How far have you driven?" % (a0, a1),
                    "%d km" % dd, ["%d km" % x for x in w], "Kilometre markers count the distance along the highway: %d − %d = %d km." % (a1, a0, dd))
    return item("Your car breaks down just after kilometre marker %d. What is the most useful thing to tell emergency services about where you are?" % a0,
                "The highway number, your direction and kilometre marker %d" % a0,
                ["Only that you are on a highway somewhere", "The colour of the last road sign you passed", "How long you have been driving today"],
                "Kilometre markers let emergency services find you quickly. Give the highway number, your direction of travel and the nearest marker.")


NEEDS = [("fuel for your car", "blue"), ("a hospital", "blue"), ("a place to eat", "blue"), ("a place to stay overnight", "blue"),
         ("the distance to the next town", "green"), ("the exit for a city", "green"), ("a warning of road work", "orange"),
         ("a warning of a curve ahead", "yellow"), ("the speed limit", "white"), ("a school zone", "fluorescent yellow-green")]


def need(R, lv):
    n_, c = R.choice(NEEDS)
    w = [x for x in ["blue", "green", "orange", "yellow", "white", "fluorescent yellow-green"] if x != c]
    R.shuffle(w)
    return item("You are looking for a sign that shows %s. What colour will it most likely be?" % n_, cap(c), [cap(x) for x in w[:3]],
                "Blue = services, green = directions and distances, orange = construction, yellow = warnings, white = laws, fluorescent yellow-green = school zones.")


WORK = [("A traffic control person shows a STOP paddle.", "Stop and wait until the paddle is turned to SLOW"),
        ("A traffic control person turns the paddle to SLOW.", "Drive slowly through, following any directions"),
        ("Orange cones close your lane 300 m ahead.", "Signal and merge into the open lane early and smoothly"),
        ("You see a DETOUR sign with an arrow to the right.", "Follow the detour arrows until you are back on your route"),
        ("Workers are beside the road but your lane is open.", "Slow down, obey the posted speed and give the workers room"),
        ("A pilot vehicle with a FOLLOW ME sign stops in front of you.", "Wait, then follow the pilot vehicle through the work zone"),
        ("The road surface ahead is grooved and uneven.", "Slow down and keep a firm grip on the steering wheel"),
        ("A flashing arrow board shows an arrow pointing left.", "Move into the lane to the left when it is safe")]


def work(R, lv):
    s, a = R.choice(WORK)
    w = near(R, [x[1] for x in WORK if x[1] != a] + ["Drive at the normal speed because it is only temporary"], a)
    return item("You are driving into a construction zone. %s What should you do?" % s, a, w,
                "In construction zones, slow down, obey signs and traffic control persons, and watch for workers and equipment.")


SMV = [("on a straight road with a broken yellow line on your side and no oncoming traffic", True),
       ("on a curve where you cannot see oncoming traffic", False), ("near the top of a hill", False),
       ("with a solid yellow line on your side", False), ("at an intersection", False),
       ("on a long straight road with a passing lane", True)]


def smv(R, lv):
    w_, ok = R.choice(SMV)
    a = "Yes, if it is safe and you can see far enough ahead" if ok else "No, wait until it is safe and legal to pass"
    w = [x for x in ["Yes, if it is safe and you can see far enough ahead", "No, wait until it is safe and legal to pass",
                     "Yes, as long as you sound your horn first", "Yes, because slow vehicles must always be passed"] if x != a]
    return item(S.one("smv", 110) + "A farm tractor with this sign is going 30 km/h. You are %s. May you pass?" % w_, a, w,
                "Vehicles with the slow-moving vehicle sign travel at 40 km/h or less. Slow down early, and pass only where it is safe and legal.")


PSIG = {"shows the walking person": "walk", "shows a flashing raised hand": "flash", "shows a steady raised hand": "hand"}
PPOS = {"A pedestrian is already in the crosswalk in front of you.": "in", "A pedestrian is waiting at the curb to cross.": "wait",
        "A pedestrian has just stepped off the curb into the crosswalk.": "step"}


def ped_turn(R, lv):
    s = R.choice(list(PSIG))
    pos = R.choice(list(PPOS))
    m = R.choice(["turn right", "turn left"])
    k = PSIG[s]
    p = PPOS[pos]
    if p in ("in", "step") or k == "walk":
        a = "Wait for the pedestrian to cross, then turn"
        why = "Pedestrians in the crosswalk, or starting to cross on a walk signal, have the right-of-way."
    else:
        a = "Turn carefully, watching the pedestrian"
        why = "With a raised hand the pedestrian should not start to cross, but you must still watch and be ready to stop."
    w = near(R, [x for x in ["Wait for the pedestrian to cross, then turn", "Turn carefully, watching the pedestrian", "Sound your horn so the pedestrian waits",
                             "Turn quickly before the pedestrian moves", "Stop and wave the pedestrian across the road"] if x != a], a)
    return item("Your light is green and you want to %s. The pedestrian signal for the road you are turning into %s. %s What should you do?" % (m, s, pos), a, w, why)


# ---------- lane arrows seen from above ----------
LANE_KIND = {"left only": {"l"}, "left and straight": {"l", "s"}, "straight only": {"s"}, "straight and right": {"s", "r"}, "right only": {"r"}}
ORDERED = ["left only", "left and straight", "straight only", "straight and right", "right only"]


def _lane_arrow(cx, kinds):
    g = ""
    if "s" in kinds:
        g += US.arrow("M%s 92V58" % US.n(cx), (cx, 44), 270, 5, 11, "#fff")
    if "l" in kinds:
        g += US.arrow("M%s 92V70Q%s 60 %s 60" % (US.n(cx), US.n(cx), US.n(cx - 8)), (cx - 18, 60), 180, 5, 10, "#fff")
    if "r" in kinds:
        g += US.arrow("M%s 92V70Q%s 60 %s 60" % (US.n(cx), US.n(cx), US.n(cx + 8)), (cx + 18, 60), 0, 5, 10, "#fff")
    return g


def lanes_svg(lanes, you=None):
    W = 50 * len(lanes)
    g = "<rect x='0' y='0' width='%d' height='130' fill='#5b5f63'/>" % W
    g += "<path d='M0 0V130M%d 0V130' stroke='#fff' stroke-width='3'/>" % W
    for i in range(1, len(lanes)):
        g += "<path d='M%d 0V130' stroke='#fff' stroke-width='2.5' stroke-dasharray='12 10'/>" % (50 * i)
    g += "<path d='M0 30H%d' stroke='#fff' stroke-width='4'/>" % W
    for i, l in enumerate(lanes):
        g += _lane_arrow(50 * i + 25, LANE_KIND[l])
        g += S.T(50 * i + 25, 124, str(i + 1), 11, "#fff")
    if you is not None:
        g += "<rect x='%d' y='98' width='20' height='16' rx='4' fill='#2b6cb0' stroke='#fff' stroke-width='1.5'/>" % (50 * you + 15)
    return ("<div class='qfig'><svg viewBox='0 0 %d 130' width='%d' role='img' aria-label='lanes with arrows painted on the road' data-pf='lg'>%s</svg></div>"
            % (W, min(60 * len(lanes), 240), g))


def lane_pic(R, lv):
    import itertools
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
    w = [x for x in ["Yes", "No, I must use a lane whose arrow allows it", "Only if no one is behind me", "Only if I signal for five seconds"] if x != a]
    it = item(lanes_svg(lanes, you) + "You are the blue car in lane %d. May you %s from this lane at the intersection?" % (you + 1, go), a, w,
              "The arrows show what vehicles in each lane must do. Lane %d is marked %s." % (you + 1, lanes[you]))
    it["key"] = ",".join(lanes)
    return it


def light_next(R, lv):
    seq = [("a steady green light", "a steady yellow light"), ("a steady yellow light", "a steady red light"), ("a steady red light", "a steady green light"),
           ("a green left arrow", "a yellow left arrow")]
    a0, a1 = R.choice(seq)
    opts = ["A steady green light", "A steady yellow light", "A steady red light", "A yellow left arrow", "A flashing red light"]
    w = [x for x in opts if x.lower() != a1]
    R.shuffle(w)
    return item("At ordinary traffic lights, what normally comes right after %s?" % a0, cap(a1), w[:3],
                "The usual order is green, yellow (amber), red, then green again. A green arrow is followed by a yellow arrow.")
