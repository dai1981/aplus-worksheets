# -*- coding: utf-8 -*-
"""Picture question makers for the New Zealand learner licence theory test practice (signs, speed signs, lights, lines, scenes). Used by au_drv_d1.py and au_drv_d2.py."""
from sci_common import item
import nz_drv_signs as S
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
SHAPES = [("an eight-sided shape (octagon)", "stop"), ("a red-bordered triangle pointing down", "give way"),
          ("a red ring with a number inside", "a speed limit"), ("a red circle with a red line across a symbol", "the action shown is not allowed"),
          ("a yellow diamond", "a warning of a hazard ahead"), ("a white X-shaped cross (crossbuck)", "a railway level crossing"),
          ("a tall yellow and black striped board", "an obstruction at the edge of the road"),
          ("an orange diamond", "temporary road works ahead")]
COLOURS = [("blue", "services such as fuel, a hospital or a rest area"), ("brown", "tourist attractions and places of interest"),
           ("yellow", "a warning of a permanent hazard ahead"), ("orange", "temporary road works"), ("green", "directions and distances to places"),
           ("red", "stop, give way, no entry or an action that is not allowed")]


def shape(R, lv):
    if R.random() < 0.55:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [cap(x[1]) for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("A road sign has the shape of %s. What does it usually tell you?" % s, cap(m), w[:3],
                        "Learn the shapes: you can recognise them from far away, even before you can read them. %s means %s." % (cap(s), m))
        w = [cap(x[0]) for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Which kind of sign is used for %s?" % m, cap(s), w[:3], "%s means %s." % (cap(s), m))
    c, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != c]
        R.shuffle(w)
        return item("What does a %s background usually show on a New Zealand road sign?" % c, cap(m), w[:3], "%s signs are used for %s." % (cap(c), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != c]
    R.shuffle(w)
    return item("Which background colour is used for %s?" % m, cap(c), w[:3], "%s signs are used for %s." % (cap(c), m))


# ---------- speed signs ----------
def speed(R, lv):
    v = R.choice([40, 50, 60, 70, 80, 90, 100, 110])
    form = R.randrange(4)
    if form == 0:
        return item(S.speed_svg(v) + "What does this sign mean?", "The highest legal speed is %d km/h." % v,
                    ["You must drive at exactly %d km/h at all times." % v, "The lowest legal speed is %d km/h." % v,
                     "%d km/h is a suggested speed for the curve ahead." % v],
                    "A red ring with a number is a speed limit sign: the maximum legal speed. In rain, fog or heavy traffic you should drive slower.")
    if form == 1:
        cond = R.choice(["it is raining heavily", "there is thick fog", "the road is covered in gravel", "the sun is low and in your eyes",
                         "there is snow on the road", "it is night and the road is unlit"])
        return item(S.speed_svg(v) + "You pass this sign and %s. What should you do?" % cond,
                    "Drive slower than %d km/h, at a speed that suits the conditions." % v,
                    ["Drive at %d km/h, because it is the posted limit." % v, "Drive a little faster than %d km/h to get through quickly." % v,
                     "Stop in the traffic lane until conditions improve."],
                    "The speed limit is the maximum for good conditions. When you cannot see far ahead or the road is slippery, slow down.")
    if form == 2:
        over = R.choice([5, 10, 15, 20, 25, 30])
        return item(S.speed_svg(v) + "You are driving at %d km/h on this road. What is true?" % (v + over),
                    "You are %d km/h over the limit and must slow down." % over,
                    ["You are within the limit, because there is a %d km/h margin." % over, "You must speed up, because %d km/h is a minimum." % v,
                     "The limit applies only to trucks, so you are fine."],
                    "%d − %d = %d km/h over the speed limit. Even 1 km/h over is speeding." % (v + over, v, over))
    place = R.choice([("in a town with street lights and houses along the road", 50), ("on an open country road", 100)])
    a = place[1]
    w = [x for x in (50, 60, 70, 80, 90, 100, 110) if x != a]
    R.shuffle(w)
    if R.random() < 0.5:
        return item("You are driving %s and have not seen any speed limit sign. Unless a sign shows otherwise, what is the usual limit?" % place[0], "%d km/h" % a,
                    ["%d km/h" % x for x in w[:3]],
                    "In New Zealand the usual limit is 50 km/h in urban areas and 100 km/h on open roads, unless signs show a different limit. "
                    "Some expressways are signed 110 km/h, and many roads have lower posted limits.")
    over = R.choice([4, 8, 12, 15, 20])
    return item(S.speed_svg(v) + "You see this sign and your speedometer shows %d km/h. What should you do?" % (v + over),
                "Slow down to %d km/h or less." % v,
                ["Keep going, because small speeding is allowed.", "Speed up, because %d km/h is the minimum." % v, "Slow down only if a police car is near."],
                "The number in the red ring is the maximum. %d km/h is %d km/h over the limit." % (v + over, over))


# ---------- traffic lights (New Zealand rules: never turn left on a red light) ----------
LIGHTS = [
    ("a steady red light", ["on", None, None], False, "Stop behind the limit line and wait. In New Zealand you must not turn left on a red light."),
    ("a steady yellow light", [None, "on", None], False, "Stop, unless you are so close that you cannot stop safely."),
    ("a steady green light", [None, None, "on"], False, "Go if the way is clear, giving way to pedestrians and, when turning, to traffic that is not turning."),
    ("a green right arrow", [None, None, "right"], False, "You may turn right in the direction of the arrow; oncoming traffic has been stopped."),
    ("a red right arrow with a green light", ["right", None, "on"], False, "You must not turn right, but you may go straight or turn left if the way is clear."),
    ("a green left arrow", [None, None, "left"], False, "You may turn left in the direction of the arrow, giving way to pedestrians."),
    ("a yellow right arrow", [None, "right", None], False, "Stop before turning right if you can do so safely; the arrow is about to turn red."),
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


ANS = {"wait": "Stop and wait for a green light",
       "stopsafe": "Stop if you can do so safely", "go": "Go ahead, watching for anything in your way",
       "gw": "Give way to the other vehicle, then go when it is clear", "ped": "Give way to the pedestrian, then turn",
       "cyc": "Give way to the cyclist, then turn", "room": "Wait before the intersection until there is room on the other side",
       "slow": "Slow down and use the give way rules", "noturn": "Do not turn; wait until the red arrow goes off",
       "first": "Go first, because the other driver must give way to you"}
L2 = {"a steady red light": "red", "a steady yellow light": "yel", "a steady green light": "green",
      "a red right arrow with a green light": "rarrow", "traffic lights that are not working (blacked out)": "dark"}
OTHER = {"No one else is near.": "none", "A pedestrian is crossing the road you want to turn into.": "ped",
         "A cyclist is riding straight ahead in the cycle lane on your left.": "cyc", "An oncoming car is about to go straight through.": "onc",
         "An oncoming car is signalling to turn left into the same road.": "oncl",
         "Traffic is banked up on the far side, with no room for your car.": "full"}


def rule_nz(L, m, o):
    if L == "red":
        return "wait" if o in ("none", "onc", "oncl") else None
    if L == "yel":
        return "stopsafe" if o in ("none", "onc") else None
    if L == "rarrow" and m == "r":
        return "noturn" if o in ("none", "onc") else None
    if o == "full":
        return "room"
    if o == "ped":
        return "ped" if m in ("l", "r") else None
    if o == "cyc":
        return "cyc" if m == "l" else None
    if o == "onc":
        return "gw" if m == "r" else ("first" if m == "l" and L == "dark" else None)
    if o == "oncl":
        if m == "r":
            return "gw"
        return "first" if m == "s" and L == "dark" else None
    return "slow" if L == "dark" else "go"


def why_nz(k, L, m, o):
    if k == "gw" and o == "oncl":
        return "If you are turning right, you must give way to vehicles coming towards you that are turning left."
    if k == "gw":
        return "If you are turning, you must give way to all vehicles that are not turning, such as an oncoming car going straight."
    if k == "first":
        return ("With the lights out, the normal give way rules apply: turning traffic gives way to traffic that is not turning, "
                "and right-turning traffic gives way to oncoming left-turning traffic. Here the other driver must give way to you, but still drive with care.")
    return {"wait": "You must not go on a steady red light. In New Zealand you may never turn left on a red light.",
            "stopsafe": "Yellow means red is coming. Stop if you can do it safely; if you are too close, go through with care.",
            "go": "You may go, but still watch for anyone in your path.",
            "ped": "When you turn, you must give way to pedestrians crossing the road you are turning into.",
            "cyc": "When you turn left across a cycle lane, give way to cyclists going straight in that lane.",
            "room": "Do not enter an intersection if you cannot get through it; you would block cross traffic.",
            "slow": "When lights are not working, treat the intersection as uncontrolled and use the give way rules.",
            "noturn": "A red arrow means you must not turn in that direction, even if the main light is green."}[k]


def scene(R, lv):
    L = R.choice(list(L2))
    m = R.choice(["go straight", "turn right", "turn left"])
    o = R.choice(list(OTHER))
    k = rule_nz(L2[L], {"go straight": "s", "turn right": "r", "turn left": "l"}[m], OTHER[o])
    if not k:
        return None
    bad = {k}
    if L2[L] == "dark":
        bad |= {"stopsafe", "go", "wait"}
    w = near(R, [v for x, v in ANS.items() if x not in bad], ANS[k])
    return item("You are at %s and want to %s. %s What should you do?" % (L, m, o), ANS[k], w, why_nz(k, L2[L], m, OTHER[o]))


PED = [("a steady green walking figure", "Pedestrians may start to cross; drivers turning must give way to them."),
       ("a flashing red standing figure", "Pedestrians must not start to cross, but those already crossing may finish; drivers turning must still give way to them."),
       ("a steady red standing figure", "Pedestrians must not cross; drivers still watch for anyone left on the road.")]


def ped_light(R, lv):
    s, why = R.choice(PED)
    pos = R.choice([("A pedestrian is already halfway across the road in front of you.", True), ("A pedestrian is waiting on the footpath.", False),
                    ("A pedestrian has just stepped onto the road.", True)])
    m = R.choice(["turn left", "turn right"])
    if pos[1] or s.startswith("a steady green"):
        a = "Give way to the pedestrian, then turn"
    else:
        a = "Turn carefully, watching the pedestrian"
    w = near(R, [x for x in ["Give way to the pedestrian, then turn", "Turn carefully, watching the pedestrian", "Sound your horn so the pedestrian waits",
                             "Turn quickly before the pedestrian moves", "Wave the pedestrian across, then drive around them"] if x != a], a)
    return item("Your light is green and you want to %s. The pedestrian light for the road you are turning into shows %s. %s What should you do?" % (m, s, pos[0]),
                a, w, why + " Anyone already on the road has priority over turning vehicles.")


def light_next(R, lv):
    seq = [("a steady green light", "a steady yellow light"), ("a steady yellow light", "a steady red light"), ("a steady red light", "a steady green light"),
           ("a green right arrow", "a yellow right arrow"), ("a yellow right arrow", "a red right arrow")]
    a0, a1 = R.choice(seq)
    opts = ["A steady green light", "A steady yellow light", "A steady red light", "A yellow right arrow", "A red right arrow", "A flashing yellow light"]
    w = [x for x in opts if x.lower() != a1]
    R.shuffle(w)
    return item("At ordinary New Zealand traffic lights, what normally comes right after %s?" % a0, cap(a1), w[:3],
                "The order is green, yellow, red, then green again (there is no red-and-yellow stage). An arrow goes green, yellow, then red.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    form = R.randrange(2)
    if form == 0:
        a = "Yes, if it is safe and you can see far enough ahead" if ok else "No, you must not cross the centre line to pass"
        w = [x for x in ["Yes, if it is safe and you can see far enough ahead", "No, you must not cross the centre line to pass",
                         "Only if the truck driver signals you to pass", "Yes, but only with your hazard lights on"] if x != a]
        return item(S.centre_svg(k) + "You are in the blue car behind a slow truck. The road has %s. May you pass the truck?" % S.CENTRE[k][0],
                    a, w, "Look at your side of the centre line. A solid yellow no-passing line on your side means you must not cross it or drive to the right of it to pass. "
                    "A broken white line on your side lets you pass when it is safe and you can see far enough ahead.")
    a = "Yellow (a no-passing line)" if k != "broken" else "White (a broken centre line)"
    w = [x for x in ["Yellow (a no-passing line)", "White (a broken centre line)", "Blue (a parking line)", "Red (a bus line)"] if x != a]
    q = "solid yellow" if k != "broken" else "broken white"
    return item(S.centre_svg(k) + "The road has %s. Which line tells you whether you may pass on your side?" % S.CENTRE[k][0],
                "The line nearest to you" , ["The line nearest to the other lane's traffic", "The edge line on the left", "Any line, whichever is broken"],
                "Always look at the line on your side of the centre. A solid yellow line on your side means no passing; if your side has only the broken white line, you may pass when it is safe.")


LANES = [("a broken white lane line", True, "Broken lines separate lanes going the same way; you may change lanes after signalling, when it is safe."),
         ("a continuous white line", False, "A continuous line between lanes means you must stay in your lane; do not change lanes here."),
         ("a continuous line with a broken line on your side", True, "The broken line on your side allows the change when it is safe."),
         ("a broken line with a continuous line on your side", False, "The continuous line on your side means you must not change lanes.")]


def lane_line(R, lv):
    txt, ok, why = R.choice(LANES)
    a = "Yes, after signalling, when it is safe" if ok else "No, you must stay in your lane"
    w = ["Yes, after signalling, when it is safe", "No, you must stay in your lane", "Only if you sound your horn first", "Only after stopping"]
    return item("Two lanes going the same way are separated by %s. May you move into the other lane?" % txt, a, [x for x in w if x != a], why)


ARROWS = {"a left arrow": "l", "a straight arrow": "s", "a right arrow": "r", "a straight-and-right arrow": "sr", "a straight-and-left arrow": "sl"}
MOVES = {"go straight": "s", "turn right": "r", "turn left": "l"}


def lane_arrow(R, lv):
    t = R.choice(list(ARROWS))
    m = R.choice(list(MOVES))
    ok = MOVES[m] in ARROWS[t]
    a = "Yes" if ok else "No, you must move to a lane that allows it"
    w = ["Yes", "No, you must move to a lane that allows it", "Only if no one is behind you", "Only if you signal for five seconds"]
    return item("The road in your lane shows %s at the intersection. You want to %s. May you do it from this lane?" % (t, m), a, [x for x in w if x != a],
                "Lane arrows must be obeyed: vehicles in the lane must go in a direction the arrow shows. Change lanes well before the intersection.")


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


# ---------- direction signs with distances ----------
TOWNS = ["Kōwhai Bay", "Tōtara Flat", "Rimu Valley", "Pūriri Creek", "Kererū Hill", "Mānuka Downs", "Harakeke", "Matai Springs", "Rātā Point",
         "Pōhutukawa Beach", "Kahikatea", "Ponga Gully", "Tūī Ridge", "Raupō Plains", "Karaka Heights", "Nīkau Cove"]


def dest_svg(rows):
    g = "<rect x='2' y='2' width='196' height='%d' rx='8' fill='%s' stroke='#fff' stroke-width='3'/>" % (24 + 24 * len(rows), S.GRN)
    for i, (t, d) in enumerate(rows):
        y = 30 + 24 * i
        g += S.T(14, y, t, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='start'") + S.T(186, y, "%d" % d, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='end'")
    h = 28 + 24 * len(rows)
    return ("<div class='qfig'><svg viewBox='0 0 200 %d' width='260' role='img' aria-label='green distance sign'>%s</svg></div>" % (h, g))


def distance(R, lv):
    t = R.sample(TOWNS, 3)
    d = sorted(R.sample(range(4, 260), 3))
    rows = list(zip(t, d))
    form = R.randrange(3)
    svg = dest_svg(rows)
    if form == 0:
        i = R.randrange(3)
        a = d[i]
        w = sorted({x for x in (d[(i + 1) % 3], d[(i + 2) % 3], a + 10, abs(a - 10) or 3) if x != a})[:3]
        return item(svg + "The numbers on this green sign are distances in kilometres. How far is it to %s?" % t[i], "%d km" % a, ["%d km" % x for x in w],
                    "Green direction signs list places with their distances in kilometres. %s is %d km away." % (t[i], a))
    if form == 1:
        a = d[2] - d[0]
        w = [d[2] + d[0], d[2], d[1] - d[0]]
        if len({a, *w}) < 4:
            return None
        return item(svg + "How much farther is %s than %s?" % (t[2], t[0]), "%d km" % a, ["%d km" % x for x in w],
                    "%d km − %d km = %d km." % (d[2], d[0], a))
    v = R.choice([60, 90, 120])
    if v == 120:
        v = 100
    i = R.randrange(3)
    if (d[i] * 60) % v:
        return None
    a = d[i] * 60 // v
    w = sorted({x for x in (d[i], a * 2, a // 2, a + 15) if x != a and x > 1})[:3]
    if len(w) < 3:
        return None
    return item(svg + "You drive at a steady %d km/h. About how many minutes will it take to reach %s?" % (v, t[i]), "%d minutes" % a,
                ["%d minutes" % x for x in w], "At %d km/h you cover %d km in 60 minutes: %d × 60 ÷ %d = %d minutes." % (v, v, d[i], v, a))


NEEDS = [("fuel for your car", "blue"), ("a hospital", "blue"), ("a rest area", "blue"), ("a national park or walking track", "brown"),
         ("a winery or other tourist attraction", "brown"), ("a warning of a sharp curve", "yellow"), ("a warning of kiwi crossing the road", "yellow"),
         ("a warning of road works ahead", "orange")]


def need(R, lv):
    n_, c = R.choice(NEEDS)
    w = [x for x in ["blue", "brown", "yellow", "orange", "red"] if x != c]
    R.shuffle(w)
    return item("You are looking for a sign that shows %s. What colour will it most likely be?" % n_, cap(c), [cap(x) for x in w[:3]],
                "Blue = services, brown = tourist attractions, yellow = permanent hazards, orange = temporary road works.")


WORK = [("A worker holds up a STOP/GO paddle showing STOP.", "Stop and wait until the paddle is turned to GO"),
        ("A worker turns the paddle to GO.", "Drive slowly through, following any directions"),
        ("Cones close your lane 300 metres ahead.", "Signal and merge into the open lane early and smoothly"),
        ("You see a DETOUR sign with an arrow to the left.", "Follow the detour signs until you are back on your route"),
        ("A temporary speed limit sign shows 30, and no workers are in sight.", "Keep to 30 km/h until the sign that ends the limit"),
        ("Loose chip seal covers the road after resurfacing.", "Slow down and keep well back from the vehicle ahead"),
        ("A flashing arrow board shows an arrow pointing right.", "Move into the lane to the right when it is safe"),
        ("A PREPARE TO STOP sign is ahead.", "Slow down and be ready to stop for a worker or temporary lights")]


def work(R, lv):
    s, a = R.choice(WORK)
    w = near(R, [x[1] for x in WORK if x[1] != a] + ["Drive at the normal limit because the works are temporary", "Pass the queue on the shoulder"], a)
    return item("You are driving into road works. %s What should you do?" % s, a, w,
                "At road works, obey the temporary speed limit and any worker with a STOP/GO paddle, and watch for workers, machinery and loose chip seal.")
