# -*- coding: utf-8 -*-
"""Question makers for road signs (used by us_dmv_d1.py)."""
from sci_common import item
import us_dmv_signs as S
from us_dmv import near, dot, cap

GN = {"reg": "a regulatory sign (a traffic law)", "warn": "a warning sign (a hazard ahead)", "guide": "a guide or service sign (information)"}
GROUP_OF = {"guide": "guide"}
WORK = {"road-work", "flagger", "detour", "be-prepared-to-stop", "one-lane-road"}
SCHOOL = {"school", "school-speed"}


def kind(k):
    if k in WORK:
        return "a temporary work zone sign"
    if k in SCHOOL:
        return "a school zone sign"
    return GN[S.SIGNS[k]["group"]]


KINDS = ["a regulatory sign (a traffic law)", "a warning sign (a hazard ahead)", "a guide or service sign (information)",
         "a temporary work zone sign", "a school zone sign"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + "What does this sign mean?", dot(a), [dot(x) for x in w],
                    "This is the %s sign: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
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
                    "The %s sign means %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + "What is this sign called?", a, w, "It is the %s sign: %s." % (a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "What kind of sign is this?", a, w[:3],
                    "The %s sign is %s. Its shape and color tell you: %s." % (S.SIGNS[k]["name"], a, S.SIGNS[k]["meaning"]))
    return f


def pick(keys, pool, per=4):
    """Which sign means ...? four signs A-D"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        d = R.sample(others, 3)
        order = [k] + d
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Which sign means “%s”?%s" % (cap(S.SIGNS[k]["meaning"]), S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s is the %s sign. The others: %s." % (letter, S.SIGNS[k]["name"],
                                                             "; ".join("%s = %s" % ("ABCD"[i], S.SIGNS[x]["name"]) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    """Which of these is a warning sign? (one of the asked kind among others)"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        d = R.sample(others, 3)
        order = [k] + d
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Which of these is %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Sign %s (%s) is %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                             " ".join("%s is %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


# ---------- speed signs with any number ----------
def speed_svg(word1, word2, num):
    return ("<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='road sign'>%s</svg></div>"
            % (S.plate() + S.T(50, 27, word1, 13) + S.T(50, 42, word2, 13) + S.T(50, 80, str(num), 34)))


def advisory_svg(num, curve="right"):
    g = ("<g transform='translate(15 0) scale(.7)'>%s</g>" % (S.diamond() + S._curve(curve))
         + S.rect(27, 72, 46, 26, S.YEL, S.BLK, 2, 3) + S.T(50, 85, str(num), 13) + S.T(50, 95, "MPH", 7))
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='150' role='img' aria-label='curve warning sign with speed plaque'>%s</svg></div>" % g


def speed(R, lv):
    v = R.choice(range(15, 80, 5))
    form = R.randrange(4)
    if form == 0:
        return item(speed_svg("SPEED", "LIMIT", v) + "What does this sign mean?", "The highest legal speed is %d mph in good conditions." % v,
                    ["You must drive exactly %d mph at all times." % v, "The lowest legal speed is %d mph in good conditions." % v,
                     "%d mph is a suggested speed for curves ahead." % v],
                    "A white SPEED LIMIT sign gives the maximum legal speed when conditions are good. In rain, fog or heavy traffic you must drive slower.")
    if form == 1:
        m = R.choice([x for x in range(30, 50, 5) if x < v]) if v > 35 else None
        if not m:
            return None
        return item(speed_svg("MINIMUM", "SPEED", m) + "On this road the speed limit is %d mph. What does this sign tell you?" % v,
                    "Do not drive slower than %d mph when conditions are good." % m,
                    ["Do not drive faster than %d mph at any time." % m, "Drive %d mph only in the right lane." % m,
                     "Drive %d mph only when the road is wet." % m],
                    "A MINIMUM SPEED sign sets the lowest legal speed in good conditions; the speed limit (%d mph) is still the highest." % v)
    if form == 2:
        a = R.choice(range(15, 50, 5))
        lim = a + R.choice([10, 15, 20, 25])
        return item(advisory_svg(a, R.choice(["right", "left"])) + "The speed limit is %d mph. What does the yellow %d MPH plaque under the curve sign mean?" % (lim, a),
                    "%d mph is the safe suggested speed for the curve." % a,
                    ["%d mph is the new speed limit for the rest of the road." % a, "You must stop and then drive %d mph." % a,
                     "Trucks only must slow to %d mph." % a],
                    "A yellow advisory speed plaque gives a safe speed for the curve in good conditions. It is a warning, not the legal limit, but driving faster can be unsafe.")
    s = R.choice([15, 20, 25])
    sv = S.one("school-speed").replace(">20<", ">%d<" % s)
    return item(sv + "When does the lower school zone speed usually apply?",
                "When children are present or the yellow lights are flashing.",
                ["Only on weekends and school holidays.", "Only when a police car is parked nearby.", "Only between midnight and six in the morning."],
                "School zone limits (often 15–25 mph) apply when children are present, during posted hours, or while the beacons flash. Check your state handbook for the exact rule.")


def shape(R, lv):
    nm = R.choice(list(S.SHAPES))
    a = S.SHAPES[nm][0]
    if R.random() < 0.5:
        w = [S.SHAPES[x][0] for x in S.SHAPES if x != nm]
        R.shuffle(w)
        return item(S.shape_svg(nm) + "Even without any words, what does a sign with this shape usually mean?", cap(a), [cap(x) for x in w[:3]],
                    "%s is used for %s. Learn the shapes, because you can recognize them from far away or when snow covers the words." % (cap(S.SHAPES[nm][2]), a))
    w = [S.SHAPES[x][2] for x in S.SHAPES if x != nm]
    R.shuffle(w)
    return item("Which sign shape is used for %s?" % a, S.SHAPES[nm][2], w[:3], "%s means %s." % (cap(S.SHAPES[nm][2]), a))


def color(R, lv):
    c, m = R.choice(S.COLORS)
    if R.random() < 0.5:
        w = [x[1] for x in S.COLORS if x[0] != c]
        R.shuffle(w)
        return item("What does a %s background usually mean on a road sign?" % c, cap(m), [cap(x) for x in w[:3]],
                    "%s signs are used for %s." % (cap(c), m))
    w = [x[0] for x in S.COLORS if x[0] != c]
    R.shuffle(w)
    return item("Which background color is used for %s?" % m, cap(c), [cap(x) for x in w[:3]], "%s signs are used for %s." % (cap(c), m))


def pair(keys, per=6):
    """two signs: which pair of meanings is right?"""
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        others = [S.SIGNS[x]["name"] for x in keys if x not in (a, b)]
        o1, o2 = R.sample(others, 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='two road signs' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Which names match signs 1 and 2?" + svg, ans, w,
                  "Sign 1 is the %s sign (%s). Sign 2 is the %s sign (%s)." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f
