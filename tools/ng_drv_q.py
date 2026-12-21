# -*- coding: utf-8 -*-
"""Picture questions for the FRSC driver's licence test practice (drv.py ng): road signs, traffic lights and road markings."""
from sci_common import item
import ng_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["warning signs", "regulatory signs", "mandatory signs", "informatory signs"]
SG = {"W": "a warning sign", "R": "a regulatory sign", "M": "a mandatory sign", "I": "an informatory sign"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "the “%s” sign" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["What does this sign mean?", "What is this sign telling you?", "What is the meaning of this sign?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "This is %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["You see this sign. What should you do?", "How should you drive when you see this sign?", "Which action fits this sign?"])
        return item(S.one(k) + q, a, w, "At %s: %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["What is this sign called?", "What is the name of this sign?"]), a, w,
                    "This is %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "Which group of signs does this sign belong to?", cap(a), [cap(x) for x in w],
                    "%s is %s." % (cap(nm(k)), SG[S.SIGNS[k]["group"]]))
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
        it = item("Which sign means: “%s”?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s is %s. The others: %s." % (letter, nm(k), "; ".join("%s: %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Which of these signs is one of the %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s (%s) is %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
                                            " ".join("%s: %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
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
        ma, mb = cap(S.SIGNS[a]["name"]), cap(S.SIGNS[b]["name"])
        o1, o2 = R.sample([cap(S.SIGNS[x]["name"]) for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='two road signs' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("What are sign 1 and sign 2 called?" + svg, ans, w,
                  "Sign 1 is %s: %s. Sign 2 is %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("a triangle with a red border, pointing up", "warns you of a danger ahead"),
          ("a circle with a red border", "tells you something you must not do"),
          ("a blue circle", "tells you something you must do, such as the direction to go"),
          ("a red octagon", "tells you to stop completely and then give way"),
          ("a triangle pointing down", "tells you to give way to traffic on the road ahead"),
          ("a rectangle", "gives you information, such as directions or parking")]
OTHER = [("a plate under a sign", "explains or limits what the sign above it says"),
         ("a blue sign with a white P", "shows that you may park"),
         ("a broken line in the middle of the road", "may be crossed when it is safe"),
         ("a double solid line in the middle of the road", "must not be crossed"),
         ("a zebra crossing", "is a place where you must give way to pedestrians on the crossing"),
         ("a yellow box junction", "must not be entered unless your exit is clear")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("A road sign has this shape: %s. What does such a sign do?" % s, cap(m), [cap(x) for x in w[:3]], "A sign shaped as %s %s." % (s, m))
    s, m = R.choice(OTHER)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in OTHER if x[0] != s]
        R.shuffle(w)
        return item("What is true of %s?" % s, cap(m), w[:3], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in OTHER if x[0] != s]
    R.shuffle(w)
    return item("Which of these %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Speed up to get through before the light turns red.",
                                                                 "Hoot and drive through, because traffic must give way to you."], act)
        return item(S.light_svg(st) + "The traffic light shows %s. What should you do?" % nmz, act, w, act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "What does this traffic light show?", cap(nmz), w[:3], "It shows %s. %s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Yes, if it is safe" if ok else "No, you must not cross this line"
    w = ["No, you must not cross this line", "Yes, if it is safe", "Only if the truck driver waves you past", "Yes, but only with your hazard lights on"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "You are driving the blue car behind a slow truck. In the middle of the road there is a %s. "
                "May you cross the line to overtake?" % S.CENTRE[k][0], a, w,
                "You may cross a broken line or a warning line when it is safe; the warning line means extra care. "
                "You must not cross a solid line. When two lines are side by side, the line nearer to you applies to you.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "You are driving the blue car up the page. Which line is in the middle of the road?", a, w[:3],
                "The picture shows a %s. %s" % (S.CENTRE[k][0], "You may cross it when it is safe." if S.may_cross(k) else "You must not cross it."))
