# -*- coding: utf-8 -*-
"""Question makers with pictures for the Singapore Basic Theory Test practice: signs, traffic lights and road markings (sg_drv_d1.py)."""
from sci_common import item
import sg_drv_signs as S
import uk_drv_signs as UKS
from us_dmv import near, dot, cap

KINDS = list(S.GROUP_NAMES.values()) + ["a temporary sign for road works"]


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
                    "Circles regulate, triangles warn and rectangles give information. The “%s” sign is %s." % (S.SIGNS[k]["name"], a))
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


SHAPES = [("a circle", "it regulates traffic: it tells you what you must or must not do"), ("a triangle", "it gives a warning"),
          ("a rectangle", "it gives information or directions"),
          ("an eight-sided shape (octagon)", "stop and give way"), ("an upside-down triangle", "give way to traffic on the major road")]
COLOURS = [("a red ring", "tells you what you must not do"), ("a blue circle with no red ring", "tells you what you must do"),
           ("a green rectangular direction sign", "gives directions on an expressway"), ("a blue rectangular direction sign", "gives directions on roads other than expressways"),
           ("a brown sign", "shows the way to a tourist attraction"), ("a yellow sign with a red ring and a speed", "marks a school zone with a lower speed limit"),
           ("a sign with an orange or yellow background at work zones", "warns of temporary road works")]


def shape(R, lv):
    if R.random() < 0.4:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("What does a road sign in the shape of %s usually tell you?" % s, cap(m), [cap(x) for x in w[:3]],
                    "In Singapore, circles regulate, triangles warn and rectangles inform. %s: %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = ["It " + x[1] for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("What does a sign with %s usually do?" % s, "It " + m, w[:3], "A sign with %s %s." % (s, m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Which kind of sign usually %s?" % m, cap(s), w[:3], "A sign with %s %s." % (s, m))


# ---------- traffic lights ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key], act)
        return item(S.light_svg(st) + "The traffic lights show %s. What should you do?" % nm, act, w,
                    "In Singapore the lights change from green to amber to red, then back to green. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "What do these traffic lights show?", cap(nm), [cap(x) for x in w[:3]], "They show %s. %s" % (nm, act))


SEQ = ["green", "amber", "red", "green"]


def sequence(R, lv):
    i = R.randrange(3)
    a = SEQ[i + 1]
    w = [x for x in ["red", "red and amber", "green", "amber", "flashing amber"] if x != a]
    R.shuffle(w)
    return item("At ordinary traffic lights in Singapore, which light comes straight after %s?" % SEQ[i], cap(a), [cap(x) for x in w[:3]],
                "The sequence is green, amber, red, and back to green. There is no red-and-amber phase.")


CENTRE = {"double-solid": False, "lane": True}


def centre(R, lv):
    k = R.choice(list(CENTRE))
    ok = CENTRE[k]
    a = "Yes, if it is safe and the road ahead is clear" if ok else "No, you must not cross or straddle them"
    w = ["No, you must not cross or straddle them", "Yes, if it is safe and the road ahead is clear",
         "Only if the lorry driver waves you past", "Yes, but only with your hazard lights on"]
    w = [x for x in w if x != a]
    nm = "double continuous white lines" if k == "double-solid" else "a single broken white line"
    return item(UKS.centre_svg(k) + "You are in the blue car behind a slow lorry. The centre of the road has %s. May you cross it to overtake?" % nm, a, w,
                "A broken white line may be crossed to overtake when it is safe. Double continuous white lines must not be crossed or straddled.")
