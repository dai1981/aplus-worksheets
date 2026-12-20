# -*- coding: utf-8 -*-
"""Vragen met een tekening voor het CBR theorie-examen auto (drv.py nl): borden, verkeerslichten, strepen en matrixborden."""
from sci_common import item
import nl_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["waarschuwingsborden", "voorrangsborden", "verbodsborden", "gebodsborden", "informatieborden"]
SG = {"J": "een waarschuwingsbord", "B": "een voorrangsbord", "C": "een verbodsbord", "D": "een gebodsbord", "H": "een informatiebord"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    nr = S.SIGNS[k]["nr"]
    if nr and any(c.isdigit() for c in nr):
        return "bord %s „%s”" % (nr, S.SIGNS[k]["name"])
    return "het bord „%s”" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Wat betekent dit bord?", "Wat vertelt dit bord je?", "Wat is de betekenis van dit bord?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "Dit is %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Je ziet dit bord. Wat doe je?", "Wat moet je doen als je dit bord ziet?", "Welk gedrag past bij dit bord?"])
        return item(S.one(k) + q, a, w, "Bij %s geldt: %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Hoe heet dit bord?", "Welke naam heeft dit bord?"]), a, w, "Dit is %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Tot welke groep hoort dit bord?", cap(a), [cap(x) for x in w[:3]],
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
        it = item("Welk bord betekent: „%s”?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Bord %s is %s. De andere: %s." % (letter, nm(k), "; ".join("%s: %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Welk van deze borden hoort bij de %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Bord %s (%s) is %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='twee verkeersborden' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Hoe heten de borden 1 en 2?" + svg, ans, w,
                  "Bord 1 is %s: %s. Bord 2 is %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("witte driehoek met rode rand en de punt naar boven", "waarschuwt voor gevaar"),
          ("witte ronde schijf met rode rand", "verbiedt iets"),
          ("blauwe ronde schijf", "gebiedt iets, bijvoorbeeld een rijrichting"),
          ("achthoek", "zegt dat je moet stoppen en voorrang verlenen"),
          ("driehoek met de punt naar beneden", "zegt dat je voorrang moet verlenen"),
          ("oranjegele ruit met witte rand", "zegt dat je op een voorrangsweg rijdt")]
COLOURS = [("onderbord onder een bord", "vult de betekenis van het bord erboven aan of beperkt die"),
           ("blauw bord met de naam van een plaats", "geeft het begin van de bebouwde kom aan"),
           ("blauw vierkant bord met een witte P", "geeft aan dat je mag parkeren"),
           ("rij witte driehoeken op het wegdek", "betekent dat je voorrang moet verlenen"),
           ("andreaskruis", "staat vlak voor een overweg zonder slagbomen"),
           ("rood kruis boven een rijstrook", "betekent dat de rijstrook dicht is")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Een verkeersbord heeft deze vorm: %s. Wat zegt zo’n bord?" % s, cap(m), [cap(x) for x in w[:3]], "Een %s %s." % (s, m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("Wat betekent een %s?" % s, cap(m), w[:3], "Een %s %s." % (s, m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Wat %s?" % m, cap(s), w[:3], "Een %s %s." % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Gas geven om nog snel door te rijden."], act)
        return item(S.light_svg(st) + "Het verkeerslicht geeft %s. Wat doe je?" % nmz, act, w,
                    "In Nederland gaat het licht van groen naar geel naar rood en dan weer naar groen; er is geen rood en geel samen. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key] + ["rood en geel tegelijk"]
    R.shuffle(w)
    return item(S.light_svg(st) + "Wat geeft dit verkeerslicht?", cap(nmz), [cap(x) for x in w[:3]], "Het geeft %s. %s" % (nmz, act))


SEQ = ["groen", "geel", "rood", "groen"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[i + 1]) + " licht"
    w = [cap(x) + " licht" for x in ["rood", "geel", "groen", "knipperend geel"] if cap(x) + " licht" != a] + ["Rood en geel tegelijk"]
    R.shuffle(w)
    return item("Welk licht komt bij een gewoon verkeerslicht direct na %s licht?" % SEQ[i], a, w[:3],
                "De volgorde is groen, geel, rood en dan weer groen. Rood en geel samen bestaat in Nederland niet.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Ja, als dat veilig kan" if ok else "Nee, deze streep mag je niet overschrijden"
    w = ["Nee, deze streep mag je niet overschrijden", "Ja, als dat veilig kan",
         "Alleen als de trekker je met zijn hand wenkt", "Ja, maar alleen met de alarmlichten aan"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Je rijdt in de blauwe auto achter een langzame trekker. In het midden van de weg staat een %s. "
                "Mag je over deze streep rijden om in te halen?" % S.CENTRE[k][0], a, w,
                "Een onderbroken streep mag je overschrijden als dat veilig kan. Over een doorgetrokken streep mag je niet rijden; "
                "bij twee strepen naast elkaar telt de streep aan jouw kant.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Je rijdt in de blauwe auto naar boven. Welke streep ligt in het midden van de weg?", a, w[:3],
                "Op de tekening ligt een %s. %s" % (S.CENTRE[k][0], "Die mag je overschrijden als dat veilig kan." if S.may_cross(k) else "Die mag je niet overschrijden."))


def matrix(R, lv):
    k = R.choice(list(S.MATRIX))
    nmz, mean, act = S.MATRIX[k]
    if R.random() < 0.5:
        w = near(R, [S.MATRIX[x][1] for x in S.MATRIX if S.MATRIX[x][1] != mean], mean)
        return item(S.matrix_svg(k) + "Boven jouw rijstrook op de autosnelweg zie je dit matrixbord (%s). Wat betekent het?" % nmz, mean, w,
                    "Een %s boven de rijstrook betekent: %s" % (nmz, mean[0].lower() + mean[1:]))
    w = near(R, [S.MATRIX[x][2] for x in S.MATRIX if S.MATRIX[x][2] != act] + ["Direct op de vluchtstrook gaan staan."], act)
    return item(S.matrix_svg(k) + "Boven jouw rijstrook op de autosnelweg zie je dit matrixbord (%s). Wat doe je?" % nmz, act, w,
                "%s %s" % (mean, act))
