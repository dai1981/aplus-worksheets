# -*- coding: utf-8 -*-
"""Frågor med bild för körkortsteori B (drv.py se): vägmärken, trafiksignaler och linjer på vägen."""
from sci_common import item
import se_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["varningsmärken", "väjningspliktsmärken", "förbudsmärken", "påbudsmärken", "anvisningsmärken"]
SG = {"A": "ett varningsmärke", "B": "ett väjningspliktsmärke", "C": "ett förbudsmärke", "D": "ett påbudsmärke", "E": "ett anvisningsmärke"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    nr = S.SIGNS[k]["nr"]
    if nr:
        return "märket %s ”%s”" % (nr, S.SIGNS[k]["name"])
    return "märket ”%s”" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Vad betyder det här märket?", "Vad talar det här märket om?", "Vilken betydelse har det här märket?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "Det här är %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Du ser det här märket. Vad gör du?", "Hur ska du agera när du ser det här märket?", "Vilket beteende passar till det här märket?"])
        return item(S.one(k) + q, a, w, "Vid %s gäller: %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Vad heter det här märket?", "Vilket namn har det här märket?"]), a, w,
                    "Det här är %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Till vilken grupp hör det här märket?", cap(a), [cap(x) for x in w[:3]],
                    "%s är %s." % (cap(nm(k)), SG[S.SIGNS[k]["group"]]))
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
        it = item("Vilket märke betyder: ”%s”?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Märke %s är %s. De andra: %s." % (letter, nm(k), "; ".join("%s: %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Vilket av de här märkena hör till gruppen %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Märke %s (%s) är %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='två vägmärken' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Vad heter märkena 1 och 2?" + svg, ans, w,
                  "Märke 1 är %s: %s. Märke 2 är %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("triangel med gul botten, röd kant och spetsen uppåt", "varnar för en fara"),
          ("rund skylt med gul botten och röd kant", "förbjuder något"),
          ("rund blå skylt", "påbjuder något, till exempel en körriktning"),
          ("åttkantig röd skylt", "betyder att du måste stanna och lämna företräde"),
          ("triangel med spetsen nedåt", "betyder att du har väjningsplikt"),
          ("gul romb med vit kant", "betyder att du kör på en huvudled")]
OTHER = [("tilläggstavla under ett märke", "förklarar eller begränsar det som märket ovanför säger"),
         ("blå skylt med vita hus", "visar var ett tättbebyggt område börjar"),
         ("blå fyrkantig skylt med ett vitt P", "visar att du får parkera"),
         ("rad med vita trianglar på vägen", "betyder att du har väjningsplikt"),
         ("kryssmärke", "står vid en järnvägskorsning utan bommar"),
         ("rött kryss ovanför ett körfält", "betyder att körfältet är stängt")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Ett vägmärke har den här formen: %s. Vad säger ett sådant märke?" % s, cap(m), [cap(x) for x in w[:3]], "En %s %s." % (s, m))
    s, m = R.choice(OTHER)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in OTHER if x[0] != s]
        R.shuffle(w)
        return item("Vad betyder en %s?" % s, cap(m), w[:3], "En %s %s." % (s, m))
    w = [cap(x[0]) for x in OTHER if x[0] != s]
    R.shuffle(w)
    return item("Vad är det som %s?" % m, cap(s), w[:3], "En %s %s." % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Gasa för att hinna över innan det blir rött."], act)
        return item(S.light_svg(st) + "Trafiksignalen visar %s. Vad gör du?" % nmz, act, w,
                    "I Sverige går signalen från grönt till gult, rött, rött och gult samtidigt och sedan grönt. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Vad visar den här trafiksignalen?", cap(nmz), [cap(x) for x in w[:3]], "Den visar %s. %s" % (nmz, act))


SEQ = ["grönt", "gult", "rött", "rött och gult", "grönt"]


def sequence(R, lv):
    i = R.randrange(4)
    a = cap(SEQ[i + 1]) + " ljus"
    w = [cap(x) + " ljus" for x in ["rött", "gult", "grönt", "rött och gult", "blinkande gult"] if cap(x) + " ljus" != a]
    R.shuffle(w)
    return item("Vilket ljus kommer i en vanlig trafiksignal direkt efter %s ljus?" % SEQ[i], a, w[:3],
                "Ordningen är grönt, gult, rött, rött och gult samtidigt, och sedan grönt igen.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Ja, om det kan ske säkert" if ok else "Nej, den här linjen får du inte korsa"
    w = ["Nej, den här linjen får du inte korsa", "Ja, om det kan ske säkert",
         "Bara om traktorföraren vinkar fram dig", "Ja, men bara med varningsblinkers på"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Du kör den blå bilen bakom en långsam traktor. Mitt på vägen finns en %s. "
                "Får du köra över linjen för att köra om?" % S.CENTRE[k][0], a, w,
                "Mittlinje och varningslinje får du korsa om det kan ske säkert; varningslinjen betyder att du ska vara extra försiktig. "
                "En spärrlinje får du inte korsa. När två linjer ligger bredvid varandra gäller linjen på din sida.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Du kör den blå bilen uppåt. Vilken linje ligger mitt på vägen?", a, w[:3],
                "På bilden ligger en %s. %s" % (S.CENTRE[k][0], "Den får du korsa om det kan ske säkert." if S.may_cross(k) else "Den får du inte korsa."))
