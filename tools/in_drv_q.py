# -*- coding: utf-8 -*-
"""Picture question makers for the Indian learner's licence (LL) test practice (signs, plates, milestones, lights, lines, scenes). Used by in_drv_d1.py-d3.py."""
from sci_common import item
import in_drv_signs as S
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
SHAPES = [("an eight-sided red shape (octagon)", "stop"), ("a red-bordered triangle pointing down", "give way"),
          ("a red ring with a number inside", "a speed limit"), ("a red ring with a red slash across a symbol", "the action shown is prohibited"),
          ("a blue disc with a white symbol", "an action you must do (a compulsory sign)"), ("a red-bordered triangle pointing up", "a warning of a hazard ahead"),
          ("a blue rectangle", "information such as a hospital, petrol pump or parking")]
COLOURS = [("a red ring", "a prohibition, an order not to do something"), ("a blue disc", "a compulsory order, something you must do"),
           ("a red-bordered triangle", "a caution or warning"), ("a blue rectangle", "information about facilities and places"),
           ("a green rectangle", "directions and distances on national highways and expressways")]


def shape(R, lv):
    if R.random() < 0.55:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [cap(x[1]) for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("A road sign has the shape of %s. What does it usually tell you?" % s, cap(m), w[:3],
                        "Shapes can be recognised from far away, even before you can read the sign. %s means %s." % (cap(s), m))
        w = [cap(x[0]) for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Which kind of sign is used for %s?" % m, cap(s), w[:3], "%s means %s." % (cap(s), m))
    c, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != c]
        R.shuffle(w)
        return item("What does a sign with %s usually show in India?" % c, cap(m), w[:3], "%s shows %s." % (cap(c), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != c]
    R.shuffle(w)
    return item("Which kind of sign shows %s?" % m, cap(c), w[:3], "%s shows %s." % (cap(c), m))


# ---------- speed signs ----------
VEH = ["car", "motorcycle", "scooter", "jeep", "van"]


def speed(R, lv):
    v = R.choice([20, 25, 30, 40, 50, 60, 70, 80, 100])
    form = R.randrange(3)
    if form == 0:
        return item(S.speed_svg(v) + "What does this sign mean?", "The maximum speed allowed is %d km/h." % v,
                    ["You must drive at exactly %d km/h at all times." % v, "The minimum speed allowed is %d km/h." % v,
                     "%d km/h is the distance to the next town." % v],
                    "A red ring with a number is a speed limit sign: the highest speed you may drive. In rain, fog or heavy traffic you should drive slower.")
    if form == 1:
        cond = R.choice(["it is raining heavily", "there is thick fog", "the road is covered with loose gravel", "the sun is low and in your eyes",
                         "a crowd is walking near a temple", "it is night and the road has no street lights", "cattle are standing near the road"])
        return item(S.speed_svg(v) + "You pass this sign in a %s and %s. What should you do?" % (R.choice(VEH), cond),
                    "Drive slower than %d km/h, at a speed that suits the conditions." % v,
                    ["Drive at %d km/h, because it is the posted limit." % v, "Drive a little faster than %d km/h to get through quickly." % v,
                     "Stop in the middle of the road until conditions improve."],
                    "The speed limit is the maximum for good conditions. When you cannot see far ahead or the road is slippery, slow down.")
    over = R.choice([5, 10, 15, 20, 25, 30])
    return item(S.speed_svg(v) + "You are riding at %d km/h on this road. What is true?" % (v + over),
                "You are %d km/h over the limit and must slow down." % over,
                ["You are within the limit, because there is a %d km/h margin." % over, "You must speed up, because %d km/h is a minimum." % v,
                 "The limit applies only to trucks, so you are fine."],
                "%d − %d = %d km/h over the speed limit. Over-speeding is an offence under the Motor Vehicles Act." % (v + over, v, over))


# ---------- traffic lights (India: no left turn on red unless a FREE LEFT sign or green left arrow allows it) ----------
LIGHTS = [
    ("a steady red light", ["on", None, None], False, "Stop behind the stop line and wait until the light turns green."),
    ("a steady amber light", [None, "on", None], False, "Stop before the stop line, unless you are so close that you cannot stop safely."),
    ("a flashing amber light", [None, "on", None], True, "Slow down and go ahead with caution, giving way to traffic and pedestrians."),
    ("a flashing red light", ["on", None, None], True, "Stop completely, then go only when the road is clear, as at a STOP sign."),
    ("a steady green light", [None, None, "on"], False, "Go if the way is clear, giving way to pedestrians and, when turning right, to oncoming traffic."),
    ("a green right arrow", [None, None, "right"], False, "You may turn right in the direction of the arrow if the way is clear."),
    ("a green left arrow", [None, None, "left"], False, "You may turn left in the direction of the arrow, giving way to pedestrians."),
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


ANS = {"wait": "Stop behind the stop line and wait for green", "freeleft": "Turn left carefully, giving way to pedestrians and traffic",
       "stopsafe": "Stop before the stop line if you can do so safely", "go": "Go ahead, watching for anything in your way",
       "gw": "Give way to the other vehicle, then go when it is clear", "ped": "Give way to the pedestrian, then turn",
       "cyc": "Give way to the cyclist, then turn", "room": "Wait before the junction until there is room on the other side",
       "slow": "Slow down and go ahead with caution", "stopgo": "Stop completely, then go only when the way is clear"}
L2 = {"a steady red light": "red", "a steady amber light": "amb", "a flashing amber light": "famb", "a steady green light": "green",
      "a flashing red light": "fred", "traffic lights that are not working": "dark"}
OTHER = {"No one else is near.": "none", "The road is completely empty.": "none",
         "A pedestrian is crossing the road you want to turn into.": "ped", "An old man is walking across the road you want to enter.": "ped",
         "Schoolchildren are crossing the road you want to turn into.": "ped",
         "A cyclist is riding straight ahead on your left.": "cyc", "A motorcyclist is going straight ahead on your left.": "cyc",
         "An oncoming car is about to go straight through.": "onc", "An oncoming bus is about to go straight through.": "onc",
         "An oncoming auto-rickshaw is about to go straight through.": "onc",
         "A bus is approaching on the cross road from your right.": "rgt", "A truck is approaching on the cross road from your right.": "rgt",
         "Traffic is jammed on the far side, with no room for your vehicle.": "full", "A queue of buses blocks the road on the far side of the junction.": "full"}
SIGN2 = {"": "", " A sign at the junction says FREE LEFT.": "free"}


def rule_in(L, m, o, s):
    if s == "free" and (L != "red" or m != "l"):
        return None
    if L == "red":
        if m == "l" and s == "free":
            return {"none": "freeleft", "ped": "ped"}.get(o)
        return "wait" if o in ("none", "onc") else None
    if L == "amb":
        return "stopsafe" if o in ("none", "onc") else None
    if L == "fred":
        return "stopgo" if o in ("none", "rgt") else None
    if o == "full":
        return "room"
    if L in ("famb", "dark"):
        if o == "rgt":
            return "gw"
        if o == "ped":
            return "ped" if m in ("l", "r") else None
        if o == "onc":
            return "gw" if m == "r" else None
        if o == "cyc":
            return "cyc" if m == "l" else None
        return "slow"
    if o == "rgt":
        return None
    if o == "ped":
        return "ped" if m in ("l", "r") else None
    if o == "cyc":
        return "cyc" if m == "l" else None
    if o == "onc" and m == "r":
        return "gw"
    return "go"


def why_in(k, L):
    if L in ("famb", "dark") and k in ("gw", "slow"):
        return ("A flashing amber light, or lights that are not working, mean you must go with caution and give way as at a junction without signals: "
                "give way to traffic approaching from your right, and when turning right, to oncoming traffic.")
    return {"wait": "You must not go on a steady red light. You may turn left on red only where a FREE LEFT sign or a green left arrow allows it.",
            "freeleft": "Where a FREE LEFT sign is shown, you may turn left while the main light is red, but you must still give way to pedestrians and traffic.",
            "stopsafe": "Amber means the light is about to turn red. Stop if you can do it safely; if you are too close to stop, go through with care.",
            "go": "You may go, but still watch for anyone in your path.",
            "gw": "When you turn right at a green light you must give way to oncoming vehicles going straight or turning left.",
            "ped": "When you turn, you must give way to pedestrians crossing the road you are turning into.",
            "cyc": "When you turn left, give way to cyclists and riders going straight on your left.",
            "room": "Do not enter a junction if you cannot get through it; you would block the cross traffic.",
            "slow": "Go through with caution, ready to stop.",
            "stopgo": "A flashing red light means stop completely, as at a STOP sign, then go only when it is safe."}[k]


def scene(R, lv):
    L = R.choice(list(L2))
    m = R.choice(["go straight", "turn right", "turn left"])
    o = R.choice(list(OTHER))
    s = R.choice(list(SIGN2)) if R.random() < 0.3 else ""
    k = rule_in(L2[L], {"go straight": "s", "turn right": "r", "turn left": "l"}[m], OTHER[o], SIGN2[s])
    if not k:
        return None
    bad = {k}
    if L2[L] in ("famb", "dark"):
        bad |= {"freeleft", "stopsafe", "go", "stopgo"}
    if L2[L] == "fred":
        bad |= {"slow", "go", "freeleft"}
    w = near(R, [v for x, v in ANS.items() if x not in bad], ANS[k])
    return item("You are at %s and want to %s. %s%s What should you do?" % (L, m, o, s), ANS[k], w, why_in(k, L2[L]))


def light_next(R, lv):
    seq = [("a steady green light", "a steady amber light"), ("a steady amber light", "a steady red light"), ("a steady red light", "a steady green light")]
    a0, a1 = R.choice(seq)
    opts = ["A steady green light", "A steady amber light", "A steady red light", "A flashing amber light", "A flashing red light"]
    w = [x for x in opts if x.lower() != a1]
    R.shuffle(w)
    return item("At ordinary traffic lights in India, what normally comes right after %s?" % a0, cap(a1), w[:3],
                "The usual order is green, amber, red, and then green again.")


# ---------- centre lines ----------
def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    form = R.randrange(2)
    if form == 0:
        a = "Yes, if it is safe and you can see far enough ahead" if ok else "No, you must not cross the line to overtake"
        w = [x for x in ["Yes, if it is safe and you can see far enough ahead", "No, you must not cross the line to overtake",
                         "Only if the truck driver waves you on", "Yes, but only with your hazard lights on"] if x != a]
        return item(S.centre_svg(k) + "You are in the blue car behind a slow truck. The middle of the road has %s. May you cross the line to overtake?" % S.CENTRE[k][0],
                    a, w, "Look at the line nearer to you. A broken white line may be crossed to overtake when it is safe. "
                    "A continuous yellow line on your side means no overtaking: you must not cross it.")
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only if you sound the horn first", "Only at night when the road is empty"] if x != a]
    return item(S.centre_svg(k) + "The middle of the road has %s. Is overtaking allowed for you here?" % S.CENTRE[k][0], a, w,
                "A continuous (unbroken) yellow centre line on your side means overtaking is not allowed. A broken white line on your side allows it when it is safe.")


LANES = [("a broken white line", True, "Broken lines separate lanes; you may change lanes after giving an indicator signal, when it is safe."),
         ("a continuous white line", False, "A continuous line between lanes means you must stay in your lane; do not change lanes here."),
         ("a continuous yellow line", False, "A continuous yellow line must not be crossed."),
         ("a broken line with a continuous line on your side", False, "The continuous line on your side means you must not cross it.")]


def lane_line(R, lv):
    txt, ok, why = R.choice(LANES)
    a = "Yes, after signalling, when it is safe" if ok else "No, you must stay in your lane"
    w = ["Yes, after signalling, when it is safe", "No, you must stay in your lane", "Only if you sound your horn first", "Only after stopping"]
    return item("Two lanes going the same way are separated by %s. May you move into the other lane?" % txt, a, [x for x in w if x != a], why)


# ---------- number plates ----------
def plate(R, lv):
    bg, fg, who, why = R.choice(S.PLATES)
    st = R.choice(["MH", "DL", "KA", "TN", "UP", "WB", "GJ", "RJ", "KL", "TS", "PB", "HR", "MP", "BR", "OD", "AP"])
    txt = "%s %02d %s %04d" % (st, R.randint(1, 30), R.choice(["AB", "CD", "EF", "GH", "JK", "LM", "PQ", "RS", "TU", "XY"]), R.randint(1000, 9999))
    form = R.randrange(3)
    if form == 0:
        w = [x[2] for x in S.PLATES if x[2] != who]
        w = near(R, w, who)
        return item(S.plate_svg(bg, fg, txt) + "A vehicle has this number plate. What kind of vehicle is it?", cap(who), [cap(x) for x in w], why)
    if form == 1:
        a = "%s plate with %s letters" % (bg, fg)
        w = ["%s plate with %s letters" % (x[0], x[1]) for x in S.PLATES if x[2] != who]
        w = near(R, w, a)
        return item("What colour number plate does %s have in India?" % who, cap(a), [cap(x) for x in w], why)
    if bg in ("black", "blue"):
        return None
    hire = (bg, fg) in (("yellow", "black"), ("green", "yellow"))
    tx = R.choice(["carry paying passengers or goods for hire", "be used only for the owner's own private travel"])
    ok = hire if tx.startswith("carry") else not hire
    a = "Yes" if ok else "No"
    w = [x for x in ["Yes", "No", "Only at night", "Only within its home state"] if x != a]
    return item(S.plate_svg(bg, fg, txt) + "Is this vehicle registered to %s?" % tx, a, w, why)


def stone(R, lv):
    col, road = R.choice(S.STONES)
    town = R.choice(["Agra", "Pune", "Nashik", "Mysuru", "Udaipur", "Shimla", "Madurai", "Bhopal", "Indore", "Rajkot", "Patna", "Guntur"])
    km = R.randint(3, 180)
    form = R.randrange(3)
    if form == 0:
        w = near(R, [x[1] for x in S.STONES if x[0] != col], road)
        return item(S.stone_svg(col, town, km) + "You see this milestone by the road. Its top is %s. What kind of road are you most likely on?" % col, cap(road), [cap(x) for x in w],
                    "The colour on top of a milestone shows the type of road: yellow for National Highways, green for State Highways, black (or blue) for major district roads and orange for village roads.")
    if form == 1:
        w = [x[0] for x in S.STONES if x[0] != col] + ["red", "white"]
        w = [cap(x) for x in w if x != col][:4]
        R.shuffle(w)
        return item("What colour is the top of a milestone on %s?" % road, cap(col), w[:3],
                    "Yellow tops mark National Highways, green State Highways, black (or blue) major district roads and orange village roads.")
    a = "%d km" % km
    w = ["%d km" % x for x in sorted({km + 10, max(1, km - 10), km * 2, km + 1} - {km})]
    R.shuffle(w)
    return item(S.stone_svg(col, town, km) + "What does this milestone tell you?", "%s is %s away" % (town, a),
                ["%s is %s away" % (town, x) for x in w[:2]] + ["The speed limit is %d km/h" % km],
                "Milestones show the name of the next town and the distance to it in kilometres. This one says %s is %d km away." % (town, km))


# ---------- direction signs with distances ----------
TOWNS = ["Rampur", "Sitapur", "Chandpur", "Lakhanpur", "Devgarh", "Sonepur", "Hirapur", "Shantinagar", "Krishnagiri", "Malhar", "Bhimtal Road",
         "Sundarpur", "Gopalganj", "Ramnagar", "Kesarpur", "Navapur"]


def dest_svg(rows, colour):
    g = "<rect x='2' y='2' width='196' height='%d' rx='8' fill='%s' stroke='#fff' stroke-width='3'/>" % (24 + 24 * len(rows), colour)
    for i, (t, d) in enumerate(rows):
        y = 30 + 24 * i
        g += S.T(14, y, t, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='start'") + S.T(186, y, "%d" % d, 15, S.WHT).replace("text-anchor='middle'", "text-anchor='end'")
    h = 28 + 24 * len(rows)
    return ("<div class='qfig'><svg viewBox='0 0 200 %d' width='260' role='img' aria-label='direction sign with distances'>%s</svg></div>" % (h, g))


def distance(R, lv):
    t = R.sample(TOWNS, 3)
    d = sorted(R.sample(range(4, 260), 3))
    rows = list(zip(t, d))
    form = R.randrange(3)
    svg = dest_svg(rows, R.choice([S.GRN, S.BLU]))
    if form == 0:
        i = R.randrange(3)
        a = d[i]
        w = sorted({x for x in (d[(i + 1) % 3], d[(i + 2) % 3], a + 10, abs(a - 10) or 3) if x != a})[:3]
        return item(svg + "The numbers on this direction sign are distances in kilometres. How far is it to %s?" % t[i], "%d km" % a, ["%d km" % x for x in w],
                    "Direction signs list places with their distances in kilometres. %s is %d km away." % (t[i], a))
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


NEEDS = [("fuel for your vehicle", "petrol-pump"), ("a hospital", "hospital"), ("first aid for an injured person", "first-aid"),
         ("a place to have a meal", "eating-place"), ("a cup of tea and a snack", "light-refreshment"), ("a place to rest on a long drive", "resting-place"),
         ("a place to park", "parking"), ("a place to wait for a bus", "bus-stop")]


def need(R, lv):
    n_, k = R.choice(NEEDS)
    others = [x[1] for x in NEEDS if x[1] != k]
    order = [k] + R.sample(others, 3)
    R.shuffle(order)
    letter = "ABCD"[order.index(k)]
    it = item("You are looking for %s. Which sign should you follow?%s" % (n_, S.board(order)), letter, [x for x in "ABCD" if x != letter],
              "Sign %s is the “%s” sign. Informatory signs on a blue background show facilities like these." % (letter, S.SIGNS[k]["name"]))
    it["key"] = ",".join(order)
    return it
