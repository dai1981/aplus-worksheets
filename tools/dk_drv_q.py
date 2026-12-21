# -*- coding: utf-8 -*-
"""Spørgsmål med billede til teoriprøven kategori B (drv.py dk): færdselstavler, lyskurve og afmærkning."""
from sci_common import item
import dk_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["advarselstavler", "vigepligtstavler", "forbudstavler", "påbudstavler", "oplysningstavler"]
SG = {"A": "en advarselstavle", "B": "en vigepligtstavle", "C": "en forbudstavle", "D": "en påbudstavle", "E": "en oplysningstavle"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    nr = S.SIGNS[k]["nr"]
    if nr:
        return "tavle %s «%s»" % (nr, S.SIGNS[k]["name"])
    return "tavlen «%s»" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Hvad betyder denne tavle?", "Hvad fortæller denne tavle?", "Hvilken betydning har denne tavle?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "Det er %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Du ser denne tavle. Hvad gør du?", "Hvordan skal du køre, når du ser denne tavle?", "Hvilken adfærd passer til denne tavle?"])
        return item(S.one(k) + q, a, w, "Ved %s gælder: %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Hvad hedder denne tavle?", "Hvilket navn har denne tavle?"]), a, w,
                    "Det er %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Hvilken gruppe hører denne tavle til?", cap(a), [cap(x) for x in w[:3]],
                    "%s er %s." % (cap(nm(k)), SG[S.SIGNS[k]["group"]]))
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
        it = item("Hvilken tavle betyder: «%s»?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Tavle %s er %s. De andre: %s." % (letter, nm(k), "; ".join("%s: %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Hvilken af disse tavler hører til gruppen %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Tavle %s (%s) er %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='to færdselstavler' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Hvad hedder tavle 1 og tavle 2?" + svg, ans, w,
                  "Tavle 1 er %s: %s. Tavle 2 er %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("trekant med hvid bund, rød kant og spidsen opad", "advarer om en fare"),
          ("rund tavle med hvid bund og rød kant", "forbyder noget"),
          ("rund blå tavle", "påbyder noget, for eksempel en kørselsretning"),
          ("ottekantet rød tavle", "betyder, at du skal standse helt og holde tilbage"),
          ("trekant med spidsen nedad", "betyder, at du har ubetinget vigepligt"),
          ("gul rombe med hvid kant", "betyder, at du kører på en hovedvej")]
OTHER = [("undertavle under en tavle", "forklarer eller begrænser det, tavlen over siger"),
         ("blå tavle med et hvidt P", "viser, at du må parkere"),
         ("række hvide trekanter på tværs af kørebanen", "betyder, at du har ubetinget vigepligt"),
         ("krydsmærke", "står ved en jernbaneoverkørsel uden bomme"),
         ("rødt kryds over en vognbane", "betyder, at vognbanen er spærret"),
         ("fuldt optrukket hvid linje midt på vejen", "betyder, at du ikke må overskride linjen")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        art = "Et" if s.startswith("ottekantet") else "En"
        return item("En færdselstavle har denne form: %s. Hvad siger sådan en tavle?" % s, cap(m), [cap(x) for x in w[:3]], "%s %s %s." % (art, s, m))
    s, m = R.choice(OTHER)
    art = "Et" if s.startswith(("krydsmærke", "rødt")) else "En"
    if R.random() < 0.5:
        w = [cap(x[1]) for x in OTHER if x[0] != s]
        R.shuffle(w)
        return item("Hvad betyder %s %s?" % (art.lower(), s), cap(m), w[:3], "%s %s %s." % (art, s, m))
    w = [cap(x[0]) for x in OTHER if x[0] != s]
    R.shuffle(w)
    return item("Hvad er det, som %s?" % m, cap(s), w[:3], "%s %s %s." % (art, s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Give gas for at nå over, før der bliver rødt."], act)
        return item(S.light_svg(st) + "Lyskurven viser %s. Hvad gør du?" % nmz, act, w,
                    "I Danmark skifter lyset fra grønt til gult, rødt, rødt og gult samtidig og derefter grønt. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Hvad viser denne lyskurv?", cap(nmz), [cap(x) for x in w[:3]], "Den viser %s. %s" % (nmz, act))


SEQ = ["grønt", "gult", "rødt", "rødt og gult", "grønt"]


def sequence(R, lv):
    i = R.randrange(4)
    a = cap(SEQ[i + 1]) + " lys"
    w = [cap(x) + " lys" for x in ["rødt", "gult", "grønt", "rødt og gult", "blinkende gult"] if cap(x) + " lys" != a]
    R.shuffle(w)
    return item("Hvilket lys kommer i en almindelig lyskurv lige efter %s lys?" % SEQ[i], a, w[:3],
                "Rækkefølgen er grønt, gult, rødt, rødt og gult samtidig og derefter grønt igen.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Ja, hvis det kan ske sikkert" if ok else "Nej, denne linje må du ikke overskride"
    w = ["Nej, denne linje må du ikke overskride", "Ja, hvis det kan ske sikkert",
         "Kun hvis traktorføreren vinker dig forbi", "Ja, men kun med havariblinket tændt"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Du kører den blå bil bag en langsom traktor. Midt på vejen er der en %s. "
                "Må du køre over linjen for at overhale?" % S.CENTRE[k][0], a, w,
                "En almindelig vognbanelinje og en varsellinje må du overskride, hvis det kan ske sikkert; varsellinjen betyder, at du skal være ekstra forsigtig. "
                "En spærrelinje må du ikke overskride. Når to linjer ligger ved siden af hinanden, gælder linjen i din side.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Du kører den blå bil opad. Hvilken linje ligger midt på vejen?", a, w[:3],
                "På billedet ligger en %s. %s" % (S.CENTRE[k][0], "Den må du overskride, hvis det kan ske sikkert." if S.may_cross(k) else "Den må du ikke overskride."))
