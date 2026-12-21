# -*- coding: utf-8 -*-
"""Spørsmål med bilde for teoriprøven klasse B (drv.py no): trafikkskilt, trafikklys og oppmerking."""
from sci_common import item
import no_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["fareskilt", "vikepliktskilt", "forbudsskilt", "påbudsskilt", "opplysningsskilt"]
SG = {"A": "et fareskilt", "B": "et vikepliktskilt", "C": "et forbudsskilt", "D": "et påbudsskilt", "E": "et opplysningsskilt"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    nr = S.SIGNS[k]["nr"]
    if nr:
        return "skilt %s «%s»" % (nr, S.SIGNS[k]["name"])
    return "skiltet «%s»" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Hva betyr dette skiltet?", "Hva forteller dette skiltet?", "Hvilken betydning har dette skiltet?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "Dette er %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Du ser dette skiltet. Hva gjør du?", "Hvordan skal du opptre når du ser dette skiltet?", "Hvilken atferd passer til dette skiltet?"])
        return item(S.one(k) + q, a, w, "Ved %s gjelder: %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Hva heter dette skiltet?", "Hvilket navn har dette skiltet?"]), a, w,
                    "Dette er %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Hvilken gruppe hører dette skiltet til?", cap(a), [cap(x) for x in w[:3]],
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
        it = item("Hvilket skilt betyr: «%s»?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Skilt %s er %s. De andre: %s." % (letter, nm(k), "; ".join("%s: %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Hvilket av disse skiltene hører til gruppen %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Skilt %s (%s) er %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='to trafikkskilt' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Hva heter skiltene 1 og 2?" + svg, ans, w,
                  "Skilt 1 er %s: %s. Skilt 2 er %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("trekant med hvit bunn, rød kant og spissen opp", "varsler om en fare"),
          ("rundt skilt med hvit bunn og rød kant", "forbyr noe"),
          ("rundt blått skilt", "påbyr noe, for eksempel en kjøreretning"),
          ("åttekantet rødt skilt", "betyr at du må stanse helt og vike"),
          ("trekant med spissen ned", "betyr at du har vikeplikt"),
          ("gul rombe med hvit kant", "betyr at du kjører på en forkjørsveg")]
OTHER = [("underskilt under et skilt", "forklarer eller begrenser det skiltet over sier"),
         ("blått rektangulært skilt med en hvit P", "viser at du får parkere"),
         ("rad med hvite trekanter i vegbanen", "betyr at du har vikeplikt"),
         ("kryssmerke", "står ved en planovergang uten bommer"),
         ("rødt kryss over et kjørefelt", "betyr at kjørefeltet er stengt"),
         ("gul heltrukken linje midt i vegen", "betyr at du ikke får krysse linjen")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Et trafikkskilt har denne formen: %s. Hva sier et slikt skilt?" % s, cap(m), [cap(x) for x in w[:3]], "Et %s %s." % (s, m) if s.startswith(("rundt", "åttekantet", "underskilt", "kryss", "rødt", "blått")) else "En %s %s." % (s, m))
    s, m = R.choice(OTHER)
    art = "Et" if s.startswith(("underskilt", "blått", "kryss", "rødt")) else "En"
    if R.random() < 0.5:
        w = [cap(x[1]) for x in OTHER if x[0] != s]
        R.shuffle(w)
        return item("Hva betyr %s %s?" % (art.lower(), s), cap(m), w[:3], "%s %s %s." % (art, s, m))
    w = [cap(x[0]) for x in OTHER if x[0] != s]
    R.shuffle(w)
    return item("Hva er det som %s?" % m, cap(s), w[:3], "%s %s %s." % (art, s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Gi gass for å rekke over før det blir rødt."], act)
        return item(S.light_svg(st) + "Trafikklyset viser %s. Hva gjør du?" % nmz, act, w,
                    "I Norge går lyset fra grønt til gult, rødt, rødt og gult samtidig og deretter grønt. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Hva viser dette trafikklyset?", cap(nmz), [cap(x) for x in w[:3]], "Det viser %s. %s" % (nmz, act))


SEQ = ["grønt", "gult", "rødt", "rødt og gult", "grønt"]


def sequence(R, lv):
    i = R.randrange(4)
    a = cap(SEQ[i + 1]) + " lys"
    w = [cap(x) + " lys" for x in ["rødt", "gult", "grønt", "rødt og gult", "blinkende gult"] if cap(x) + " lys" != a]
    R.shuffle(w)
    return item("Hvilket lys kommer i et vanlig trafikklys rett etter %s lys?" % SEQ[i], a, w[:3],
                "Rekkefølgen er grønt, gult, rødt, rødt og gult samtidig, og deretter grønt igjen.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Ja, hvis det kan skje trygt" if ok else "Nei, denne linjen får du ikke krysse"
    w = ["Nei, denne linjen får du ikke krysse", "Ja, hvis det kan skje trygt",
         "Bare hvis traktorføreren vinker deg forbi", "Ja, men bare med nødblinklyset på"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Du kjører den blå bilen bak en sakte traktor. Midt i vegen er det en %s. "
                "Får du kjøre over linjen for å kjøre forbi?" % S.CENTRE[k][0], a, w,
                "Vanlig midtlinje og varsellinje får du krysse hvis det kan skje trygt; varsellinjen betyr at du skal være ekstra forsiktig. "
                "En sperrelinje får du ikke krysse. Når to linjer ligger ved siden av hverandre, gjelder linjen på din side.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Du kjører den blå bilen oppover. Hvilken linje ligger midt i vegen?", a, w[:3],
                "På bildet ligger en %s. %s" % (S.CENTRE[k][0], "Den får du krysse hvis det kan skje trygt." if S.may_cross(k) else "Den får du ikke krysse."))
