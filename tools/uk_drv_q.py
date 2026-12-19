# -*- coding: utf-8 -*-
"""Question makers with pictures for the UK theory test practice: signs, traffic lights and road markings (uk_drv_d1.py)."""
from sci_common import item
import uk_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["a sign giving an order", "a warning sign", "a direction or information sign", "a temporary sign for road works"]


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
                    "Circles give orders, triangles warn and rectangles give information. The “%s” sign is %s." % (S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    """Which sign means ...? four signs A-D"""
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


SHAPES = [("a circle", "it gives an order"), ("a triangle", "it gives a warning"), ("a rectangle", "it gives information"),
          ("an eight-sided shape (octagon)", "stop and give way"), ("an upside-down triangle", "give way to traffic on the major road")]
COLOURS = [("a sign with a red ring", "tells you what you must not do"), ("a blue circle with no red ring", "tells you what you must do"),
           ("a blue rectangular sign on a motorway", "gives motorway directions"), ("a green sign with yellow route numbers", "gives directions on a primary route"),
           ("a white sign with a black border", "gives directions on a non-primary or local route"), ("a brown sign", "shows the way to a tourist attraction"),
           ("a yellow sign with black writing", "is a temporary sign, for example for road works or a diversion")]


def shape(R, lv):
    if R.random() < 0.4:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("What does a road sign in the shape of %s usually tell you?" % s, cap(m), [cap(x) for x in w[:3]],
                    "In the UK, circles give orders, triangles warn and rectangles inform. %s: %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = ["It " + x[1] for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("What does %s usually do?" % s, "It " + m, w[:3], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Which sign usually %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- traffic lights ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key], act)
        return item(S.light_svg(st) + "The traffic lights show %s. What should you do?" % nm, act, w,
                    "The UK sequence is red, red and amber, green, amber, then red. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "What do these traffic lights show?", cap(nm), [cap(x) for x in w[:3]], "They show %s. %s" % (nm, act))


SEQ = ["red", "red and amber", "green", "amber", "red"]


def sequence(R, lv):
    i = R.randrange(4)
    a = SEQ[i + 1]
    w = [x for x in ["red", "red and amber", "green", "amber", "green and amber", "flashing amber"] if x != a]
    R.shuffle(w)
    return item("At ordinary traffic lights, which light comes straight after %s?" % SEQ[i], cap(a), [cap(x) for x in w[:3]],
                "The sequence is red, red and amber, green, amber, and back to red.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Yes, if it is safe and you can finish before a solid line on your side" if ok else "No, not to overtake a moving vehicle"
    w = ["No, not to overtake a moving vehicle", "Yes, if it is safe and you can finish before a solid line on your side",
         "Only if the lorry flashes its headlights at you", "Yes, but only with your hazard lights on"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "You are in the blue car behind a slow lorry. The centre of the road has %s. May you cross the line to overtake?" % S.CENTRE[k][0], a, w,
                "Look at the line nearer to you. A solid line on your side means do not cross or straddle it, except to pass a stationary vehicle "
                "or to overtake a cyclist, horse or road maintenance vehicle going at 10 mph or less. A broken line on your side may be crossed when it is safe.")
