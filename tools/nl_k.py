# -*- coding: utf-8 -*-
"""Nederland / rekenen groep 1–2 (kleuters, 4–6 jaar): tellen tot 10 en 20, vergelijken, splitsen, erbij en eraf,
verdelen, vormen, posities, meten, patronen, sorteren, de dag. Heel korte zinnen, bijna elke vraag met een plaatje.
Elk onderwerp is een functie (lv wordt niet gebruikt) en geeft een dict terug zoals nl_rek. nl_run.py bouwt de JSON."""
import re
import k_pics as P
import f_common as FC
from ws_common import fig
from nl_common import mcq, woord

R = None


def setup(rnd):
    global R
    R = rnd


def ri(a, b):
    return R.randint(a, b)


def ch(xs):
    return R.choice(list(xs))


def unit(slug, dom, title, short, std, meta, kb, ks, sets, think, ex, mist, faq):
    return dict(slug=slug, dom=dom, title=title, short=short, std=std, meta=meta, kb=kb, ks=ks,
                sets=sets, think=think, ex=ex, mist=mist, faq=faq)


DING = {"apple": ("appel", "appels"), "star": ("ster", "sterren"), "ball": ("bal", "ballen"), "button": ("knoop", "knopen"),
        "fish": ("vis", "vissen"), "flower": ("bloem", "bloemen"), "heart": ("hart", "harten"), "duck": ("eend", "eenden"),
        "cup": ("beker", "bekers"), "bug": ("lieveheersbeestje", "lieveheersbeestjes"), "dot": ("stip", "stippen"),
        "cube": ("blokje", "blokjes")}
KINDS = ["apple", "star", "ball", "button", "fish", "flower", "heart", "duck", "cup", "bug"]
HET = {"heart", "bug", "cube"}       # het-woorden


def nm(k, n=2):
    return DING[k][0] if n == 1 else DING[k][1]


def de(k):
    return ("het " if k in HET else "de ") + DING[k][0]


def pic(svg, label, lg=False):
    svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label, svg, count=1)
    if lg:
        svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
    return fig(svg)


def nums(xs):
    return [str(x) for x in xs]


def near(v, lo=0, hi=20):
    out = [v + d for d in (1, -1, 2, -2, 3, -3) if lo <= v + d <= hi and v + d != v]
    R.shuffle(out)
    return nums(out)


VORM = {"circle": "cirkel", "square": "vierkant", "rectangle": "rechthoek", "triangle": "driehoek", "hexagon": "zeshoek"}
VORMEN = {"circle": "cirkels", "square": "vierkanten", "rectangle": "rechthoeken", "triangle": "driehoeken", "hexagon": "zeshoeken"}
KLEUR = {"red": "rood", "blue": "blauw", "yellow": "geel", "green": "groen"}
KLEURE = {"red": "rode", "blue": "blauwe", "yellow": "gele", "green": "groene"}
LICHAAM = {"sphere": "bol", "cube": "kubus", "cylinder": "cilinder", "cone": "kegel"}
DAGEN = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]


# ============================================================ 1. Tellen tot 10
def tellen(lv):
    def rij():
        n, k = ri(1, 10), ch(KINDS)
        return mcq("Hoeveel %s zie je?" % nm(k) + pic(P.row_svg(n, k), "%d %s op een rij" % (n, nm(k, n))), str(n), near(n, 1, 10),
                   "Wijs elk plaatje één keer aan en tel: <b>%d</b>." % n)

    def los():
        n, k = ri(2, 10), ch(KINDS)
        return mcq("Tel de %s. Hoeveel zijn het?" % nm(k) + pic(P.scatter_svg(n, k, ri(1, 999)), "%d %s door elkaar" % (n, nm(k, n))), str(n), near(n, 1, 10),
                   "Tel ze één voor één en zet in gedachten een streepje bij elk plaatje: <b>%d</b>." % n)

    def dobbel():
        v = ri(1, 6)
        w = ri(1, 6)
        if R.random() < 0.5:
            return mcq("Hoeveel stippen zie je?" + pic(P.dice_svg([v]), "dobbelsteen met %d stippen" % v), str(v), near(v, 1, 6),
                       "Op de dobbelsteen staan <b>%d</b> stippen." % v)
        if v + w > 10:
            return None
        return mcq("Hoeveel stippen zijn het samen?" + pic(P.dice_svg([v, w]), "twee dobbelstenen met %d en %d stippen" % (v, w)), str(v + w), near(v + w, 2, 10),
                   "%d en %d is samen <b>%d</b>." % (v, w, v + w))

    def rek():
        n, k = ri(1, 10), ch(KINDS + ["dot"])
        return mcq("Hoeveel vakjes zijn vol?" + pic(P.tenframe_svg(n, kind=k), "tienveld met %d %s" % (n, nm(k, n))), str(n), near(n, 1, 10),
                   "Een rij van het tienveld heeft 5 vakjes. Tel verder: <b>%d</b>." % n)

    def cijfer():
        n = ri(1, 10)
        r = R.random()
        if r < 0.4:
            return mcq("Welk getal is ‘%s’?" % woord(n), str(n), near(n, 1, 10), "‘%s’ schrijf je als <b>%d</b>." % (woord(n).capitalize(), n))
        if r < 0.7:
            if n == 10:
                return None
            return mcq("Welk getal komt na %d?" % n, str(n + 1), nums([n - 1, n + 2, n]), "Tel verder: %d, <b>%d</b>." % (n, n + 1))
        if n == 1:
            return None
        return mcq("Welk getal komt voor %d?" % n, str(n - 1), nums([n + 1, n - 2, n]), "Tel terug: %d, <b>%d</b>." % (n, n - 1))

    def mist():
        lo = ri(1, 7)
        xs = list(range(lo, lo + 4))
        i = ri(0, 3)
        a = xs[i]
        xs = [str(x) if j != i else "?" for j, x in enumerate(xs)]
        return mcq("Welk getal past op de plek van het vraagteken?" + pic(P.cards_svg(xs), "kaartjes " + ", ".join(xs)), str(a), near(a, 1, 10),
                   "Tel: %s. Op de plek van het vraagteken hoort <b>%d</b>." % (", ".join(x if x != "?" else str(a) for x in xs), a))

    sets = [("Tellen op een rij", [(rij, 20)]), ("Tellen door elkaar", [(los, 20)]), ("Dobbelsteen en tienveld", [(dobbel, 10), (rek, 10)]),
            ("Getallen", [(cijfer, 20)]), ("Welk getal mist?", [(mist, 12), (rek, 8)])]
    return unit("tellen-tot-10", "G", "Tellen tot 10", "Tellen tot 10",
                "Hoeveelheden tot 10 tellen en het getal herkennen: dingen op een rij en door elkaar tellen, dobbelsteenbeelden, het tienveld en de telrij.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): tellen tot 10. Tellen op een rij en door elkaar, dobbelsteen en tienveld, 100 vragen met antwoorden.",
                "Wijs aan en tel één keer", "Het laatste getal dat je zegt, is hoeveel het er zijn.", sets,
                ["Wijs elk ding één keer aan en zeg er één getal bij: één, twee, drie …",
                 "Het laatste getal dat je zegt, vertelt hoeveel het er zijn.",
                 "Bij een dobbelsteen hoef je soms niet te tellen: vijf stippen zie je meteen."],
                [("Er liggen 6 appels op een rij. Hoeveel zijn het?", ["Wijs aan: 1, 2, 3, 4, 5, 6."], "6"),
                 ("Welk getal komt na 7?", ["Tel: 6, 7, 8."], "8")],
                [["Een ding twee keer tellen", "Elk ding één keer aanwijzen"], ["Een ding overslaan", "Tellen in een vaste richting, van links naar rechts"],
                 ["Bij de laatste opnieuw beginnen", "Het laatste getal is het antwoord"]],
                [("Hoe oefen je tellen met een kleuter?", "Tel samen dingen in huis: trappen, knopen, borden op tafel. Laat het kind elk ding aanraken en hardop tellen."),
                 ("Wat is een tienveld?", "Een rekenrek of kaart met twee rijen van vijf vakjes. Zo zie je snel hoeveel er zijn, en hoeveel er nog ontbreken tot 10.")])


# ============================================================ 2. Getallen tot 20
def tot20(lv):
    def veld():
        n, k = ri(11, 20), ch(KINDS + ["dot"])
        return mcq("Hoeveel zijn het?" + pic(P.tenframe_svg(n, frames=2, kind=k), "twee tienvelden met %d %s" % (n, nm(k, n))), str(n), near(n, 10, 20),
                   "Het eerste tienveld is vol: 10. Tel verder: <b>%d</b>." % n)

    def staven():
        o = ri(0, 9)
        t = ri(1, 1) if R.random() < 0.8 else 2
        n = 10 * t + o
        if n > 20 or n < 11:
            return None
        return mcq("Een staaf is 10 blokjes. Hoeveel blokjes zijn het samen?" + pic(P.rods_svg(t, o), "%d staaf en %d losse blokjes" % (t, o)), str(n), nums([o, 10 + o + 1 if o < 9 else 19, t + o] + ([10 + o - 1] if o else [])),
                   "%d en %d is <b>%d</b>." % (10 * t, o, n))

    def lijn():
        lo = ri(8, 12)
        hi = lo + 8
        v = ri(lo + 1, hi - 1)
        marks = {x: str(x) for x in (lo, hi)}
        marks[v] = "?"
        return mcq("Welk getal hoort bij het vraagteken?" + pic(P.number_line_svg(lo, hi, marks), "getallenlijn van %d tot %d" % (lo, hi)), str(v), near(v, 0, 20),
                   "Tel vanaf %d verder: bij het vraagteken hoort <b>%d</b>." % (lo, v))

    def rij():
        a = ri(10, 17)
        xs = [a, a + 1, a + 2, a + 3]
        i = ri(0, 3)
        ans = xs[i]
        s = ", ".join("…" if j == i else str(x) for j, x in enumerate(xs))
        return mcq("Welk getal mist? %s" % s, str(ans), near(ans, 9, 20), "Tel: %s. Er mist <b>%d</b>." % (", ".join(map(str, xs)), ans))

    def groter():
        a, b = R.sample(range(5, 21), 2)
        if R.random() < 0.5:
            return mcq("Welk getal is groter: %d of %d?" % (a, b), str(max(a, b)), nums([min(a, b), max(a, b) + 1, min(a, b) - 1]),
                       "%d komt later in de telrij. <b>%d</b> is groter." % (max(a, b), max(a, b)))
        return mcq("Welk getal is kleiner: %d of %d?" % (a, b), str(min(a, b)), nums([max(a, b), min(a, b) + 1, max(a, b) + 1]),
                   "%d komt eerder in de telrij. <b>%d</b> is kleiner." % (min(a, b), min(a, b)))

    def woord_():
        n = ri(11, 20)
        return mcq("Welk getal is ‘%s’?" % woord(n), str(n), nums([n - 10 if n > 10 else n + 1, int(str(n)[::-1]) if n % 10 else n - 1, n + 1 if n < 20 else n - 2]),
                   "‘%s’ schrijf je als <b>%d</b>." % (woord(n).capitalize(), n))

    sets = [("Twee tienvelden", [(veld, 20)]), ("Staaf en blokjes", [(staven, 9), (veld, 11)]), ("Getallenlijn", [(lijn, 20)]),
            ("Groter en kleiner", [(groter, 20)]), ("Telrij en getallen", [(rij, 13), (woord_, 7)])]
    return unit("getallen-tot-20", "G", "Getallen tot 20", "Getallen tot 20",
                "Hoeveelheden en getallen tot 20: tellen met twee tienvelden, een tiental en losse eenheden, de getallenlijn, de telrij en groter en kleiner.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): getallen tot 20. Tienvelden, getallenlijn, telrij, groter en kleiner, 100 vragen met antwoorden.",
                "Eerst 10, dan verder tellen", "Een vol tienveld is 10. Tel daarna de losse.", sets,
                ["Bij getallen boven de 10 zie je eerst een volle 10.", "Daarna tel je de losse verder: 10, 11, 12, 13.",
                 "Hoe verder in de telrij, hoe groter het getal."],
                [("Een staaf van 10 en 4 losse blokjes. Hoeveel?", ["10, en dan verder: 11, 12, 13, 14."], "14"),
                 ("Wat is groter: 12 of 17?", ["17 komt later in de telrij."], "17")],
                [["Twaalf schrijven als 21", "Twaalf is 1 tiental en 2 eenheden: 12"], ["Bij 10 opnieuw beginnen met tellen", "Na 10 komt 11, 12, 13"],
                 ["Denken dat 19 kleiner is dan 9", "19 is een tiental en 9: veel meer"]],
                [("Waarom zijn de getallen 11 tot 20 lastig?", "In het Nederlands zeg je ‘veertien’: eerst de vier, dan de tien. Maar je schrijft eerst de 1 van de tien. Oefen met een tienveld."),
                 ("Wat moet een kleuter aan het eind van groep 2 kunnen?", "Tot 20 tellen, hoeveelheden tot ongeveer 10 snel zien en de getallen 1 tot 10 herkennen. Veel kinderen kunnen al meer.")])


# ============================================================ 3. Meer, minder, evenveel
def vergelijken(lv):
    def welke():
        ka, kb = R.sample(KINDS, 2)
        a = ri(1, 9)
        b = a if R.random() < 0.25 else ri(1, 9)
        g = pic(P.two_groups_svg(a, ka, b, kb, word=" "), "%d %s en %d %s" % (a, nm(ka, a), b, nm(kb, b)))
        if a == b:
            ans = "evenveel"
        else:
            ans = "meer %s" % nm(ka) if a > b else "meer %s" % nm(kb)
        opts = ["meer %s" % nm(ka), "meer %s" % nm(kb), "evenveel", "geen %s" % nm(ka)]
        return mcq("Zijn er meer %s of meer %s?" % (nm(ka), nm(kb)) + g, ans, [o for o in opts if o != ans],
                   "Er zijn %d %s en %d %s: <b>%s</b>." % (a, nm(ka, a), b, nm(kb, b), ans))

    def hoeveel():
        ka, kb = R.sample(KINDS, 2)
        a, b = R.sample(range(1, 10), 2)
        if a < b:
            return None
        g = pic(P.two_groups_svg(a, ka, b, kb, word=" "), "%d %s en %d %s" % (a, nm(ka, a), b, nm(kb, b)))
        return mcq("Hoeveel %s zijn er meer dan %s?" % (nm(ka), nm(kb)) + g, str(a - b), near(a - b, 1, 9),
                   "Leg ze naast elkaar: %d %s blijven over. Dat zijn er <b>%d</b> meer." % (a - b, nm(ka, a - b), a - b))

    def getal():
        a, b = R.sample(range(1, 11), 2)
        if R.random() < 0.5:
            return mcq("Wat is meer: %d of %d?" % (a, b), str(max(a, b)), nums([min(a, b), max(a, b) + 1 if max(a, b) < 10 else 0, abs(a - b)]),
                       "<b>%d</b> is meer dan %d." % (max(a, b), min(a, b)))
        return mcq("Wat is minder: %d of %d?" % (a, b), str(min(a, b)), nums([max(a, b), min(a, b) + 11, abs(a - b) + 10]),
                   "<b>%d</b> is minder dan %d." % (min(a, b), max(a, b)))

    def borden():
        k = ch(KINDS)
        ns = R.sample(range(1, 10), 4)
        big = R.random() < 0.5
        t = max(ns) if big else min(ns)
        L = "ABCD"[ns.index(t)]
        return mcq("In welk groepje zijn de %s?" % ("meeste " + nm(k) if big else "minste " + nm(k)) + pic(P.lettered_groups_svg([(n, k) for n in ns]), "vier groepjes %s: %s" % (nm(k), ", ".join(map(str, ns)))),
                   "groepje " + L, ["groepje " + x for x in "ABCD" if x != L],
                   "In groepje %s zitten er %d. Dat is het %s." % (L, t, "meest" if big else "minst"))

    def erbij():
        k = ch(KINDS)
        a = ri(1, 8)
        b = ri(a + 1, 9)
        g = pic(P.two_groups_svg(a, k, b, k, word=" "), "%d en %d %s" % (a, b, nm(k)))
        return mcq("Links moet evenveel worden als rechts. Hoeveel %s moeten er links bij?" % nm(k) + g, str(b - a), near(b - a, 1, 9),
                   "Links %d, rechts %d. Er %s er <b>%d</b> bij." % (a, b, "moet" if b - a == 1 else "moeten", b - a))

    sets = [("Meer of minder?", [(welke, 20)]), ("Hoeveel meer?", [(hoeveel, 20)]), ("Welk groepje?", [(borden, 20)]),
            ("Getallen vergelijken", [(getal, 20)]), ("Evenveel maken", [(erbij, 20)])]
    return unit("meer-minder-evenveel", "G", "Meer, minder of evenveel", "Meer, minder, evenveel",
                "Hoeveelheden vergelijken: meer, minder of evenveel, hoeveel meer, het groepje met de meeste of minste, getallen tot 10 vergelijken en evenveel maken.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): meer, minder of evenveel. Groepjes vergelijken en evenveel maken, 100 vragen met antwoorden.",
                "Leg ze naast elkaar", "Wat overblijft, is hoeveel er meer zijn.", sets,
                ["Wil je weten waar er meer zijn? Leg ze in gedachten naast elkaar, één tegenover één.",
                 "Blijven er aan één kant over? Daar zijn er meer.", "Blijft er niets over? Dan zijn het er evenveel."],
                [("5 bloemen en 3 eenden. Hoeveel bloemen meer?", ["Leg 3 naast 3.", "Er blijven 2 bloemen over."], "2"),
                 ("Wat is meer: 4 of 8?", ["8 komt later in de telrij."], "8")],
                [["Grote dingen zijn altijd ‘meer’", "Tel ze: 3 grote ballen is minder dan 5 kleine knopen"], ["Uit elkaar gelegd lijkt meer", "Uit elkaar of dicht bij elkaar: tel ze"],
                 ["Hoeveel meer = het grootste getal", "Hoeveel meer is wat er overblijft"]],
                [("Waarom lijken uit elkaar gelegde dingen meer?", "Kleuters kijken eerst hoe lang een rij is. Door te tellen of één op één te leggen leren ze dat het aantal niet verandert."),
                 ("Hoe oefen je dit thuis?", "Leg twee rijtjes snoepjes of knopen neer en vraag: waar zijn er meer? Hoeveel meer? Wat moet je doen om evenveel te maken?")])


# ============================================================ 4. Rangtelwoorden
RANG = ["eerste", "tweede", "derde", "vierde", "vijfde", "zesde"]


def rang(lv):
    def welk():
        n = ri(5, 6)
        ks = R.sample(KINDS, n)
        i = ri(0, n - 1)
        return mcq("Kijk van links naar rechts. Wat is het %s plaatje?" % RANG[i] + pic(P.kinds_row_svg(ks), "een rij: " + ", ".join(nm(k, 1) for k in ks)),
                   nm(ks[i], 1), [nm(k, 1) for j, k in enumerate(ks) if j != i],
                   "Tel van links: het %s plaatje is <b>%s</b>." % (RANG[i], de(ks[i])))

    def plek():
        n = ri(5, 6)
        ks = R.sample(KINDS, n)
        i = ri(0, n - 1)
        return mcq("Kijk van links naar rechts. Op welke plek staat %s?" % de(ks[i]) + pic(P.kinds_row_svg(ks), "een rij: " + ", ".join(nm(k, 1) for k in ks)),
                   "de " + RANG[i], ["de " + RANG[j] for j in range(n) if j != i],
                   "Tel van links: %s staat op de <b>%s</b> plek." % (de(ks[i]), RANG[i]))

    def plank():
        ks = R.sample(KINDS, 3)
        w = ri(0, 2)
        wo = ["bovenste", "middelste", "onderste"][w]
        return mcq("Wat ligt op de %s plank?" % wo + pic(P.shelf_svg(ks), "drie planken"),
                   nm(ks[w], 1), [nm(k, 1) for j, k in enumerate(ks) if j != w] + [nm(ch([k for k in KINDS if k not in ks]), 1)],
                   "Op de %s plank ligt <b>%s</b>." % (wo, de(ks[w])))

    def race():
        kids = R.sample(["Noor", "Daan", "Sem", "Tess", "Finn", "Lotte"], 4)
        i = ri(0, 3)
        return mcq("Bij de race komt %s als eerste over de streep, dan %s, dan %s en dan %s. Wie is %s?" % (kids[0], kids[1], kids[2], kids[3], RANG[i]),
                   kids[i], [k for j, k in enumerate(kids) if j != i], "<b>%s</b> is %s." % (kids[i], RANG[i]))

    def voor():
        kids = R.sample(["Noor", "Daan", "Sem", "Tess", "Finn", "Lotte", "Bram", "Yara"], 4)
        i = ri(1, 3)
        return mcq("In de rij staan %s, %s, %s en %s. %s is de eerste. Wie staat er vlak achter %s?" % (kids[0], kids[1], kids[2], kids[3], kids[0], kids[i - 1]),
                   kids[i], [k for j, k in enumerate(kids) if j != i], "Vlak achter %s staat <b>%s</b>." % (kids[i - 1], kids[i]))

    sets = [("Welk plaatje?", [(welk, 20)]), ("Op welke plek?", [(plek, 20)]), ("De planken", [(plank, 20)]),
            ("De race", [(race, 20)]), ("In de rij", [(voor, 12), (welk, 8)])]
    return unit("eerste-tweede-derde", "G", "Eerste, tweede, derde", "Eerste, tweede, derde",
                "Rangtelwoorden gebruiken: de eerste, tweede, derde … plek in een rij, bovenste, middelste en onderste, en de volgorde in een race en in een rij.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): eerste, tweede, derde. Plekken in een rij, planken en de race, 100 vragen met antwoorden.",
                "Tel de plekken vanaf het begin", "De eerste is het begin van de rij.", sets,
                ["Een rangtelwoord zegt op welke plek iets staat: de eerste, de tweede, de derde.",
                 "Spreek af waar je begint: van links naar rechts, of van voren naar achteren.",
                 "Bij planken zeg je bovenste, middelste en onderste."],
                [("Een rij: bal, vis, eend, ster. Wat is het derde plaatje?", ["Tel: bal (1), vis (2), eend (3)."], "eend"),
                 ("Wie wint de race?", ["Wie als eerste over de streep komt."], "de eerste")],
                [["Bij de verkeerde kant beginnen met tellen", "Eerst kijken waar de rij begint"], ["‘Drie’ zeggen in plaats van ‘derde’", "Eén, twee, drie is tellen; eerste, tweede, derde is de plek"]],
                [("Wat zijn rangtelwoorden?", "Woorden voor een plek in de volgorde: eerste, tweede, derde, vierde. Je gebruikt ze bij een rij, een race of de dagen van de week."),
                 ("Hoe oefen je dit?", "Zet knuffels op een rij en vraag: wie is de derde? Of laat het kind de vijfde kraal aanwijzen.")])


# ============================================================ 5. Splitsen tot 10
def splitsen(lv):
    def bond():
        w = ri(3, 10)
        a = ri(1, w - 1)
        if R.random() < 0.5:
            g = pic(P.bond_svg(w, a, "?"), "splitsing: %d is %d en ?" % (w, a))
        else:
            g = pic(P.bond_svg(w, "?", w - a), "splitsing: %d is ? en %d" % (w, w - a))
            a = w - a
        return mcq("Welk getal hoort op de plek van het vraagteken?" + g, str(w - a), near(w - a, 0, 10) + [str(w)],
                   "%d is %d en <b>%d</b>." % (w, a, w - a))

    def doos():
        k = ch(KINDS)
        w = ri(3, 10)
        s = ri(1, w - 1)
        return mcq("Er zijn %d %s. Je ziet er %d. Hoeveel zitten er in de doos?" % (w, nm(k), s) + pic(P.box_svg(s, k), "%d %s en een dichte doos" % (s, nm(k, s))),
                   str(w - s), near(w - s, 0, 10) + [str(w)], "%d is %d en <b>%d</b>. Er zitten er %d in de doos." % (w, s, w - s, w - s))

    def tien():
        n, k = ri(1, 9), ch(KINDS + ["dot"])
        return mcq("Hoeveel vakjes zijn nog leeg?" + pic(P.tenframe_svg(n, kind=k), "tienveld met %d %s" % (n, nm(k, n))), str(10 - n), near(10 - n, 1, 10),
                   "Er %s %d %s vol. %d en <b>%d</b> is 10." % ("is" if n == 1 else "zijn", n, "vakje" if n == 1 else "vakjes", n, 10 - n))

    def hand():
        w = ri(4, 10)
        a = ri(1, w - 1)
        return mcq("Je hebt %d knikkers. In je ene hand zitten er %d. Hoeveel zitten er in je andere hand?" % (w, a), str(w - a), near(w - a, 0, 10) + [str(w + a)],
                   "%d is %d en <b>%d</b>." % (w, a, w - a))

    def tekst():
        w = ri(4, 10)
        a = ri(1, w - 1)
        return mcq("%d is %d en …?" % (w, a), str(w - a), near(w - a, 0, 10) + [str(w)], "%d en <b>%d</b> is samen %d." % (a, w - a, w))

    sets = [("Splitshuisjes", [(bond, 20)]), ("Wat zit in de doos?", [(doos, 20)]), ("Op weg naar 10", [(tien, 20)]),
            ("Knikkers in je hand", [(hand, 20)]), ("Splitsen zonder plaatje", [(tekst, 20)])]
    return unit("splitsen-tot-10", "G", "Splitsen tot 10", "Splitsen tot 10",
                "Getallen tot 10 splitsen in twee delen: splitsingen aanvullen, een verstopt deel vinden, aanvullen tot 10 met het tienveld.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): splitsen tot 10. Splitshuisjes, de doos en het tienveld, 100 vragen met antwoorden.",
                "7 is 4 en 3", "Een getal kun je in twee stukken splitsen.", sets,
                ["Je kunt een getal in twee stukken splitsen: 5 is 2 en 3, maar ook 4 en 1.",
                 "Weet je het hele getal en één stuk? Tel dan verder tot het hele getal.",
                 "Op het tienveld zie je wat er nog mist tot 10."],
                [("8 is 5 en …?", ["Tel van 5 verder tot 8: 6, 7, 8."], "3"),
                 ("6 vakjes vol. Hoeveel nog tot 10?", ["7, 8, 9, 10: nog 4."], "4")],
                [["8 is 5 en 8", "Het hele getal is 8, het stuk is 3"], ["Het hele getal optellen bij het stuk", "Het stuk is kleiner dan het hele getal"]],
                [("Waarom is splitsen belangrijk?", "Splitsen is de basis voor plussommen en minsommen. Wie weet dat 7 is 5 en 2, rekent later makkelijk 5 + 2 en 7 − 2."),
                 ("Wat is een splitshuisje?", "Een plaatje met boven het hele getal en onder twee vakjes voor de stukken. Scholen gebruiken het vaak in groep 2 en 3.")])


# ============================================================ 6. Erbij en eraf
def erbij(lv):
    def samen():
        k = ch(KINDS)
        a, b = ri(1, 6), ri(1, 5)
        if a + b > 10:
            return None
        return mcq("Hoeveel %s zijn het samen?" % nm(k) + pic(P.two_groups_svg(a, k, b, k, word="+"), "%d en %d %s" % (a, b, nm(k))),
                   str(a + b), near(a + b, 1, 10), "%d en %d is samen <b>%d</b>." % (a, b, a + b))

    def weg():
        k = ch(KINDS)
        n = ri(3, 10)
        w = ri(1, n - 1)
        return mcq("Sommige %s zijn weggestreept. Hoeveel blijven er over?" % nm(k) + pic(P.crossed_row_svg(n, k, w), "%d %s, %d weggestreept" % (n, nm(k, n), w)),
                   str(n - w), near(n - w, 0, 10) + [str(n)], "Er waren %d, er gaan %d weg. Er blijven <b>%d</b> over." % (n, w, n - w))

    def sprong():
        s = ri(0, 8)
        h = ri(1, 4) * (1 if R.random() < 0.6 else -1)
        if not 0 <= s + h <= 10:
            return None
        return mcq("De kikker begint bij de rode stip en springt. Waar komt hij uit?" + pic(P.hop_line_svg(s, h), "getallenlijn van 0 tot 10 met sprongen van %d" % s),
                   str(s + h), near(s + h, 0, 10), "Vanaf %d %d %s naar %s: hij komt uit bij <b>%d</b>." % (s, abs(h), "sprong" if abs(h) == 1 else "sprongen", "rechts" if h > 0 else "links", s + h))

    def verhaal():
        k = ch(KINDS)
        a, b = ri(2, 7), ri(1, 3)
        if R.random() < 0.5:
            if a + b > 10:
                return None
            return mcq("Je hebt %d %s. Je krijgt er %d bij. Hoeveel heb je nu?" % (a, nm(k, a), b), str(a + b), near(a + b, 1, 10) + [str(a - b)],
                       "Erbij is meer: %d en %d is <b>%d</b>." % (a, b, a + b))
        return mcq("Je hebt %d %s. Je geeft er %d weg. Hoeveel heb je nog?" % (a, nm(k, a), b), str(a - b), near(a - b, 0, 10) + [str(a + b)],
                   "Eraf is minder: %d min %d is <b>%d</b>." % (a, b, a - b))

    def bord():
        k = ch(KINDS)
        n = ri(2, 8)
        b = ri(1, 3)
        if n + b > 10:
            return None
        return mcq("Op het bord liggen deze %s. Er komen er %d bij. Hoeveel zijn het dan?" % (nm(k), b) + pic(P.plate_svg(n, k), "een bord met %d %s" % (n, nm(k, n))),
                   str(n + b), near(n + b, 1, 10), "%d en %d erbij is <b>%d</b>." % (n, b, n + b))

    sets = [("Samen", [(samen, 20)]), ("Weggestreept", [(weg, 20)]), ("Springen op de getallenlijn", [(sprong, 20)]),
            ("Verhaaltjes", [(verhaal, 20)]), ("Op het bord", [(bord, 20)])]
    return unit("erbij-en-eraf", "G", "Erbij en eraf", "Erbij en eraf",
                "Eenvoudige erbij- en erafsituaties tot 10: twee groepjes samen, wegstrepen, springen op de getallenlijn en korte verhaaltjes.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): erbij en eraf tot 10. Samen tellen, wegstrepen en springen, 100 vragen met antwoorden.",
                "Erbij wordt meer, eraf wordt minder", "Tel verder bij erbij, tel terug bij eraf.", sets,
                ["Komt er iets bij? Dan wordt het meer. Tel verder.",
                 "Gaat er iets af? Dan wordt het minder. Tel wat overblijft.",
                 "Op de getallenlijn spring je naar rechts als er iets bij komt, en naar links als er iets af gaat."],
                [("4 ballen en er komen 2 bij.", ["Tel verder vanaf 4: 5, 6."], "6"),
                 ("7 eenden, 3 zwemmen weg.", ["Tel wat overblijft: 4."], "4")],
                [["Bij erbij opnieuw vanaf 1 tellen", "Verder tellen vanaf het eerste getal"], ["De weggestreepte meetellen", "Alleen tellen wat overblijft"],
                 ["De stip zelf als sprong tellen", "Tel alleen de boogjes"]],
                [("Leren kleuters al plussommen?", "Nog niet met + en − op papier. Ze leren wel wat erbij en eraf betekent, met echte dingen en plaatjes. De sommen komen in groep 3."),
                 ("Hoe oefen je erbij en eraf?", "Met spelletjes: een dobbelsteen gooien en zoveel stapjes zetten, of knikkers in een beker doen en weer weghalen.")])


# ============================================================ 7. Eerlijk verdelen
def verdelen(lv):
    def eerlijk():
        k = ch(KINDS)
        a = ri(1, 5)
        b = a if R.random() < 0.5 else ri(1, 5)
        g = pic(P.groups_svg([(a, k), (b, k)], gap=50), "%d %s links en %d %s rechts" % (a, nm(k, a), b, nm(k, b)))
        ans = "ja, ze krijgen evenveel" if a == b else ("nee, links krijgt meer" if a > b else "nee, rechts krijgt meer")
        opts = ["ja, ze krijgen evenveel", "nee, links krijgt meer", "nee, rechts krijgt meer", "nee, niemand krijgt iets"]
        return mcq("Twee kinderen krijgen %s. Is het eerlijk verdeeld?" % nm(k) + g, ans, [o for o in opts if o != ans],
                   "Links %d, rechts %d: %s." % (a, b, ans))

    def elk():
        k = ch(KINDS)
        n = ch([2, 3, 4])
        e = ri(1, 5)
        t = n * e
        if t > 12:
            return None
        return mcq("Verdeel deze %d %s eerlijk over %d kinderen. Hoeveel krijgt elk kind?" % (t, nm(k), n) + pic(P.row_svg(t, k), "%d %s" % (t, nm(k, t))),
                   str(e), near(e, 1, 12) + [str(t)], "Geef om de beurt één: elk kind krijgt <b>%d</b>." % e)

    def helft():
        n = ch([2, 4, 6, 8, 10])
        k = ch(KINDS)
        return mcq("Je deelt %d %s eerlijk met een vriend. Hoeveel krijg jij?" % (n, nm(k)) + pic(P.row_svg(n, k), "%d %s" % (n, nm(k, n))),
                   str(n // 2), near(n // 2, 1, 10) + [str(n)], "De helft van %d is <b>%d</b>." % (n, n // 2))

    def dubbel():
        n = ri(1, 5)
        k = ch(KINDS)
        return mcq("Je hebt %d %s. Je krijgt er nog eens evenveel bij. Hoeveel heb je dan?" % (n, nm(k, n)) + pic(P.two_groups_svg(n, k, n, k, word="+"), "twee keer %d %s" % (n, nm(k, n))),
                   str(2 * n), near(2 * n, 1, 10) + [str(n + 1)], "Dubbel %d is %d en %d: <b>%d</b>." % (n, n, n, 2 * n))

    def over():
        n = ri(5, 11)
        k = ch(KINDS)
        if n % 2 == 0:
            return None
        return mcq("Je verdeelt %d %s eerlijk over 2 kinderen. Hoeveel blijven er over?" % (n, nm(k)), "1", ["0", "2", str(n // 2)],
                   "Elk kind krijgt %d. Er blijft <b>1</b> over." % (n // 2))

    sets = [("Is het eerlijk?", [(eerlijk, 20)]), ("Elk kind evenveel", [(elk, 20)]), ("De helft", [(helft, 10), (over, 6), (elk, 4)]),
            ("Dubbel", [(dubbel, 20)]), ("Alles door elkaar", [(elk, 7), (dubbel, 7), (eerlijk, 6)])]
    return unit("eerlijk-verdelen", "V", "Eerlijk verdelen", "Eerlijk verdelen",
                "Eerlijk verdelen over twee, drie of vier kinderen, de helft, wat er overblijft en het dubbele van een kleine hoeveelheid.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): eerlijk verdelen. Evenveel geven, de helft en dubbel, 100 vragen met antwoorden.",
                "Eerlijk is: iedereen evenveel", "Geef om de beurt één, tot alles op is.", sets,
                ["Eerlijk verdelen betekent: iedereen krijgt evenveel.", "Geef om de beurt aan elk kind één ding, tot alles op is.",
                 "Dubbel is twee keer evenveel: dubbel 3 is 3 en 3."],
                [("6 koekjes voor 2 kinderen.", ["Om de beurt één: elk kind krijgt 3."], "3"),
                 ("Dubbel 4?", ["4 en 4."], "8")],
                [["Het eerste kind krijgt alles wat over is", "Om de beurt één geven"], ["Bij verdelen het totaal als antwoord geven", "Het antwoord is wat één kind krijgt"]],
                [("Kunnen kleuters al delen?", "Niet met het teken :, maar eerlijk verdelen kennen ze uit het dagelijks leven: snoepjes, kaarten, blokjes. Dat is de basis voor delen later."),
                 ("Wat als het niet precies uitkomt?", "Dan blijft er iets over. Dat is een goed gesprek: wat doe je met het laatste koekje?")])


# ============================================================ 8. Vormen
def vormen(lv):
    def welke():
        k = ch(list(VORM))
        c = ch(list(KLEUR))
        rot = ch([0, 0, 15, 30, 45]) if k in ("square", "triangle", "rectangle") else 0
        return mcq("Welke vorm is dit?" + pic(P.one_shape_svg(k, c, rot=rot), "een %s %s" % (KLEURE[c], VORM[k])),
                   VORM[k], [VORM[x] for x in VORM if x != k], "Dit is een <b>%s</b>." % VORM[k])

    def lichaam():
        k = ch(list(LICHAAM))
        c = ch(list(KLEUR))
        return mcq("Hoe heet deze vorm?" + pic(P.one_solid_svg(k, c), "een %s %s" % (KLEURE[c], LICHAAM[k])),
                   LICHAAM[k], [LICHAAM[x] for x in LICHAAM if x != k], "Dit is een <b>%s</b>." % LICHAAM[k])

    def tel():
        k = ch(list(VORM))
        n = ri(2, 6)
        others = [x for x in VORM if x != k]
        items = [(k, ch(list(KLEUR))) for _ in range(n)] + [(ch(others), ch(list(KLEUR))) for _ in range(ri(3, 7))]
        R.shuffle(items)
        return mcq("Hoeveel %s zie je?" % VORMEN[k] + pic(P.shapes_mix_svg(items, ri(1, 999)), "vormen door elkaar"), str(n), near(n, 1, 10),
                   "Er zijn <b>%d</b> %s." % (n, VORMEN[k] if n > 1 else VORM[k]))

    def hoeken():
        rows = [("driehoek", 3), ("vierkant", 4), ("rechthoek", 4), ("zeshoek", 6), ("cirkel", 0)]
        v, n = ch(rows)
        return mcq("Hoeveel hoeken heeft een %s?" % v, str(n), nums([x for x in (0, 3, 4, 5, 6) if x != n]),
                   "Een %s heeft <b>%d</b> hoeken." % (v, n) if n else "Een cirkel is rond: <b>0</b> hoeken.")

    def lijkt():
        rows = [("een bal", "bol"), ("een sinaasappel", "bol"), ("een dobbelsteen", "kubus"), ("een blik soep", "cilinder"),
                ("een feesthoed", "kegel"), ("een ijshoorntje", "kegel"), ("een wc-rol", "cilinder"), ("een knikker", "bol"),
                ("een suikerklontje", "kubus"), ("een kaars", "cilinder"), ("een pak melk op zijn kant", "balk"), ("een tennisbal", "bol"),
                ("een verkeerskegel", "kegel"), ("een regenpijp", "cilinder"), ("een cadeaudoos met zes gelijke vierkanten", "kubus"), ("een wereldbol", "bol"),
                ("een punt van een potlood", "kegel")]
        a, b = ch(rows)
        return mcq("Op welke vorm lijkt %s?" % a, b, [x for x in list(LICHAAM.values()) + ["balk"] if x != b], "%s lijkt op een <b>%s</b>." % (a[0].upper() + a[1:], b))

    def kleur():
        k = ch(list(VORM))
        c = ch(list(KLEUR))
        return mcq("Welke kleur heeft deze %s?" % VORM[k] + pic(P.one_shape_svg(k, c), "een %s" % VORM[k]),
                   KLEUR[c], [KLEUR[x] for x in KLEUR if x != c], "De %s is <b>%s</b>." % (VORM[k], KLEUR[c]))

    sets = [("Platte vormen", [(welke, 20)]), ("Ronde en hoekige blokken", [(lichaam, 11), (lijkt, 9)]), ("Tel de vormen", [(tel, 20)]),
            ("Hoeken en kleuren", [(hoeken, 4), (kleur, 16)]), ("Alles door elkaar", [(tel, 8), (welke, 8), (lijkt, 4)])]
    return unit("vormen-herkennen", "M", "Vormen herkennen", "Vormen herkennen",
                "Platte vormen (cirkel, vierkant, rechthoek, driehoek, zeshoek) en ruimtelijke vormen (bol, kubus, cilinder, kegel) herkennen, benoemen en tellen.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): vormen herkennen. Cirkel, vierkant, driehoek, bol en kubus, 100 vragen met antwoorden.",
                "Kijk naar hoeken en zijden", "Een driehoek heeft 3 hoeken, een cirkel geen.", sets,
                ["Een vorm herken je aan de hoeken en de zijden. Een driehoek heeft er 3, een vierkant 4.",
                 "Een cirkel is helemaal rond. Hij heeft geen hoeken.",
                 "Blokken die rollen zijn rond: een bol en een cilinder."],
                [("Hoeveel hoeken heeft een driehoek?", ["Tel de punten: 1, 2, 3."], "3"),
                 ("Op welke vorm lijkt een bal?", ["Een bal is overal rond."], "een bol")],
                [["Een scheve driehoek is geen driehoek", "Draai je een driehoek, dan blijft het een driehoek"], ["Een rechthoek is een vierkant", "Een vierkant heeft vier even lange zijden"]],
                [("Welke vormen leren kleuters?", "Cirkel, vierkant, driehoek en rechthoek, en blokken zoals een bol en een kubus. Ze leren ze ook in hun omgeving te zien."),
                 ("Is een vierkant ook een rechthoek?", "Ja, wiskundig wel. Voor kleuters is het genoeg dat een vierkant vier even lange zijden heeft.")])


# ============================================================ 9. Waar is het?
PLEK_T = {"above": "op de tafel", "below": "onder de tafel", "beside": "naast de tafel", "beside-left": "naast de tafel"}
PLEK_D = {"front": "voor de doos", "behind": "achter de doos", "beside": "naast de doos", "above": "op de doos"}


def posities(lv):
    def tafel():
        k = ch(KINDS)
        r = ch(list(PLEK_T))
        ans = PLEK_T[r]
        return mcq("Waar is %s?" % de(k) + pic(P.table_scene_svg(k, r), "een tafel en %s" % de(k)), ans,
                   [x for x in ["op de tafel", "onder de tafel", "naast de tafel", "in de tafel"] if x != ans], "%s is <b>%s</b>." % (de(k).capitalize(), ans))

    def doos():
        k = ch(KINDS)
        r = ch(list(PLEK_D))
        ans = PLEK_D[r]
        return mcq("Waar is %s?" % de(k) + pic(P.box_scene_svg(k, r), "een doos en %s" % de(k)), ans,
                   [x for x in PLEK_D.values() if x != ans], "%s is <b>%s</b>." % (de(k).capitalize(), ans))

    def plank():
        ks = R.sample(KINDS, 3)
        i = ri(0, 2)
        wo = ["helemaal boven", "in het midden", "helemaal onder"][i]
        return mcq("Wat ligt %s?" % wo + pic(P.shelf_svg(ks), "drie planken"), nm(ks[i], 1),
                   [nm(k, 1) for j, k in enumerate(ks) if j != i] + [nm(ch([k for k in KINDS if k not in ks]), 1)], "%s ligt <b>%s</b>." % (de(ks[i]).capitalize(), wo))

    def naast():
        ks = R.sample(KINDS, 4)
        i = ri(0, 2)
        return mcq("Wat staat rechts naast %s?" % de(ks[i]) + pic(P.kinds_row_svg(ks), "een rij: " + ", ".join(nm(k, 1) for k in ks)),
                   nm(ks[i + 1], 1), [nm(k, 1) for j, k in enumerate(ks) if j != i + 1], "Rechts naast %s staat <b>%s</b>." % (de(ks[i]), de(ks[i + 1])))

    def links():
        ks = R.sample(KINDS, 4)
        i = ri(1, 3)
        return mcq("Wat staat links naast %s?" % de(ks[i]) + pic(P.kinds_row_svg(ks), "een rij: " + ", ".join(nm(k, 1) for k in ks)),
                   nm(ks[i - 1], 1), [nm(k, 1) for j, k in enumerate(ks) if j != i - 1], "Links naast %s staat <b>%s</b>." % (de(ks[i]), de(ks[i - 1])))

    sets = [("Bij de tafel", [(tafel, 20)]), ("Bij de doos", [(doos, 20)]), ("Boven, midden, onder", [(plank, 20)]),
            ("Links en rechts", [(naast, 10), (links, 10)]), ("Alles door elkaar", [(tafel, 7), (doos, 7), (plank, 6)])]
    return unit("waar-is-het", "M", "Waar is het? Op, onder, naast", "Op, onder, naast",
                "Plaatsen beschrijven met woorden als op, onder, naast, voor, achter, boven, onder, links en rechts.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): op, onder, naast, voor en achter. Plaatsen beschrijven, 100 vragen met antwoorden.",
                "Op, onder, naast, voor, achter", "Kijk waar het ding is ten opzichte van de tafel of de doos.", sets,
                ["Met plaatswoorden zeg je waar iets is: op, onder, naast, voor, achter.",
                 "Achter de doos zie je maar een stukje van het ding. Voor de doos zie je het helemaal.",
                 "Links en rechts: kijk naar je eigen handen."],
                [("De bal ligt bovenop de tafel.", ["Hij ligt op het tafelblad."], "op de tafel"),
                 ("Je ziet maar een stukje van de bal achter de doos.", ["De doos staat ervoor."], "achter de doos")],
                [["Op en boven door elkaar halen", "Op: het raakt de tafel. Boven: het zweeft erboven"], ["Links en rechts omwisselen", "Kijk welke hand je gebruikt om te schrijven of te eten"]],
                [("Waarom horen plaatswoorden bij rekenen?", "Ze zijn het begin van meetkunde: weten waar iets is en de weg beschrijven. Later komen plattegronden en routes."),
                 ("Hoe oefen je dit?", "Speel ‘ik zie, ik zie’ met plaatswoorden: ik zie iets onder de stoel. Of verstop een knuffel en geef aanwijzingen.")])


# ============================================================ 10. Meten en vergelijken
def meten(lv):
    def potlood():
        ls = R.sample(range(2, 8), 4)
        lang = R.random() < 0.5
        t = max(ls) if lang else min(ls)
        L = "ABCD"[ls.index(t)]
        return mcq("Welk potlood is het %s?" % ("langst" if lang else "kortst") + pic(P.pencils_svg(ls), "vier potloden A tot D"),
                   "potlood " + L, ["potlood " + x for x in "ABCD" if x != L], "Potlood %s is het %s." % (L, "langst" if lang else "kortst"))

    def toren():
        hs = R.sample(range(1, 8), 4)
        hoog = R.random() < 0.5
        t = max(hs) if hoog else min(hs)
        L = "ABCD"[hs.index(t)]
        return mcq("Welke toren is het %s?" % ("hoogst" if hoog else "laagst") + pic(P.towers_svg(hs), "vier torens A tot D"),
                   "toren " + L, ["toren " + x for x in "ABCD" if x != L], "Toren %s heeft %d blokjes: hij is het %s." % (L, t, "hoogst" if hoog else "laagst"))

    def blokjes():
        hs = R.sample(range(1, 8), 4)
        i = ri(0, 3)
        L = "ABCD"[i]
        return mcq("Uit hoeveel blokjes bestaat toren %s?" % L + pic(P.towers_svg(hs), "vier torens A tot D"),
                   str(hs[i]), near(hs[i], 1, 9), "Tel de blokjes van toren %s: <b>%d</b>." % (L, hs[i]))

    def weegschaal():
        ka, kb = R.sample(KINDS, 2)
        tilt = ch(["left", "right", "equal"])
        a, b = ri(1, 3), ri(1, 3)
        g = pic(P.balance_svg((ka, a), (kb, b), tilt), "weegschaal met %s links en %s rechts" % (nm(ka), nm(kb)))
        ans = {"left": "links is zwaarder", "right": "rechts is zwaarder", "equal": "ze zijn even zwaar"}[tilt]
        return mcq("Wat zie je aan de weegschaal?" + g, ans, [x for x in ["links is zwaarder", "rechts is zwaarder", "ze zijn even zwaar", "de weegschaal is kapot"] if x != ans],
                   "De zware kant gaat naar beneden: <b>%s</b>." % ans)

    def glas():
        lv_ = R.sample([0.2, 0.35, 0.5, 0.65, 0.8, 0.95], 4)
        veel = R.random() < 0.5
        t = max(lv_) if veel else min(lv_)
        L = "ABCD"[lv_.index(t)]
        return mcq("In welk glas zit het %s water?" % ("meeste" if veel else "minste") + pic(FC.glasses_svg([(50, 90, x) for x in lv_]), "vier glazen A tot D"),
                   "glas " + L, ["glas " + x for x in "ABCD" if x != L], "De glazen zijn even groot. In glas %s staat het water het %s." % (L, "hoogst" if veel else "laagst"))

    sets = [("Lang en kort", [(potlood, 20)]), ("Hoog en laag", [(toren, 20)]), ("Blokjes tellen", [(blokjes, 20)]),
            ("Zwaar en licht", [(weegschaal, 20)]), ("Vol en leeg", [(glas, 20)])]
    return unit("meten-en-vergelijken", "M", "Meten en vergelijken", "Meten en vergelijken",
                "Lengte, hoogte, gewicht en inhoud vergelijken: langst en kortst, hoogst en laagst, zwaarder en lichter met de weegschaal, meest en minst water.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): meten en vergelijken. Lang en kort, hoog en laag, zwaar en licht, 100 vragen met antwoorden.",
                "Zet ze naast elkaar", "Beginnen op dezelfde plek, dan zie je wat langer is.", sets,
                ["Wil je weten wat langer is? Zet de dingen op dezelfde plek naast elkaar.",
                 "Met blokjes kun je meten: een toren van 6 blokjes is hoger dan een toren van 4.",
                 "Op een weegschaal gaat de zware kant naar beneden."],
                [("Een potlood van 6 en een van 3 blokjes.", ["6 is meer dan 3."], "Het eerste is langer."),
                 ("De weegschaal zakt links.", ["De zware kant gaat omlaag."], "Links is zwaarder.")],
                [["De dikste toren is de hoogste", "Kijk naar de hoogte, niet naar de breedte"], ["De kant die omhoog gaat is zwaarder", "De zware kant gaat omlaag"]],
                [("Leren kleuters al meten met een liniaal?", "Nog niet. Ze vergelijken eerst: langer, korter, even lang. Daarna meten ze met voetjes, blokjes of handen. De centimeter komt later."),
                 ("Hoe oefen je dit thuis?", "Vergelijk schoenen, knuffels of bekers. Wie is het langst in het gezin? Welke beker past er het meest in?")])


# ============================================================ 11. Patronen
def patronen(lv):
    def obj_pat():
        n = ch([2, 3])
        ks = R.sample(KINDS, n)
        L = ri(5, 7)
        seq = [ks[i % n] for i in range(L)]
        nxt = ks[L % n]
        g = pic(FC.pattern_svg([("obj", k) for k in seq], blanks=1), "een patroon: " + ", ".join(nm(k, 1) for k in seq) + ", ?")
        wrong = [nm(k, 1) for k in ks if k != nxt] + [nm(ch([k for k in KINDS if k not in ks]), 1)]
        return mcq("Wat komt er op de plek van het vraagteken?" + g, nm(nxt, 1), wrong,
                   "Het patroon is %s. Daarna komt <b>%s</b>." % (", ".join(nm(k, 1) for k in ks), de(nxt)))

    def vorm_pat():
        n = ch([2, 3])
        ks = R.sample(list(VORM), n)
        cs = R.sample(list(KLEUR), n)
        L = ri(5, 7)
        seq = [(ks[i % n], cs[i % n]) for i in range(L)]
        nk, nc = ks[L % n], cs[L % n]
        g = pic(FC.pattern_svg([("shape", k, c) for k, c in seq], blanks=1), "een patroon van vormen")
        ans = "een %s %s" % (KLEURE[nc], VORM[nk])
        wrong = ["een %s %s" % (KLEURE[c], VORM[k]) for k, c in zip(ks, cs) if k != nk] + ["een %s %s" % (KLEURE[ch([c for c in KLEUR if c != nc])], VORM[nk])]
        return mcq("Wat komt er daarna?" + g, ans, wrong + ["een %s %s" % (KLEURE[nc], VORM[ch([k for k in VORM if k != nk])])],
                   "Het patroon herhaalt zich. Daarna komt <b>%s</b>." % ans)

    def kleur_tekst():
        cs = R.sample(["rood", "blauw", "geel", "groen", "paars", "oranje"], ch([2, 3]))
        L = ri(5, 8)
        seq = [cs[i % len(cs)] for i in range(L)]
        nxt = cs[L % len(cs)]
        wrong = [c for c in cs if c != nxt] + [x for x in ["wit", "zwart", "roze"] if x not in cs]
        return mcq("Een ketting met kralen: %s, … Welke kleur komt daarna?" % ", ".join(seq), nxt, wrong,
                   "Het patroon is %s. Daarna komt <b>%s</b>." % (", ".join(cs), nxt))

    def klap():
        bits = [ch(["klap", "stamp", "spring"]) for _ in range(2)]
        if bits[0] == bits[1]:
            return None
        if R.random() < 0.5:
            bits.append(bits[1])
        L = ri(5, 8)
        seq = [bits[i % len(bits)] for i in range(L)]
        nxt = bits[L % len(bits)]
        wrong = [x for x in ["klap", "stamp", "spring", "zwaai"] if x != nxt]
        return mcq("Een dansje: %s, … Wat doe je daarna?" % ", ".join(seq), nxt, wrong,
                   "Het dansje is %s. Daarna komt <b>%s</b>." % (", ".join(bits), nxt))

    def getal_pat():
        st = ch([1, 2])
        a = ri(1, 10)
        seq = [a + st * i for i in range(4)]
        if seq[-1] + st > 20:
            return None
        if R.random() < 0.4:
            seq = seq[::-1]
            v = seq[-1] - st
            if v < 0:
                return None
            return mcq("Welk getal komt daarna? %s, …" % ", ".join(map(str, seq)), str(v), near(v, 0, 20),
                       "Elke keer %d terug: <b>%d</b>." % (st, v))
        return mcq("Welk getal komt daarna? %s, …" % ", ".join(map(str, seq)), str(seq[-1] + st), near(seq[-1] + st, 1, 20),
                   "Elke keer %d erbij: <b>%d</b>." % (st, seq[-1] + st))

    sets = [("Plaatjespatroon", [(obj_pat, 20)]), ("Vormen en kleuren", [(vorm_pat, 20)]), ("Kralenketting", [(kleur_tekst, 20)]),
            ("Dansjes", [(klap, 14), (obj_pat, 6)]), ("Getallenpatroon", [(getal_pat, 8), (vorm_pat, 6), (kleur_tekst, 6)])]
    return unit("patronen", "B", "Patronen", "Patronen",
                "Herhalende patronen herkennen en voortzetten: plaatjes, vormen en kleuren, kralenkettingen, bewegingen en eenvoudige getallenpatronen.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): patronen. Wat komt er daarna? Plaatjes, kralen en dansjes, 100 vragen met antwoorden.",
                "Zoek het stukje dat terugkomt", "Rood, blauw, rood, blauw: daarna komt rood.", sets,
                ["Een patroon is een stukje dat steeds terugkomt.", "Zoek eerst het stukje: rood, blauw. Zeg het hardop.",
                 "Zeg het patroon verder tot je bij het vraagteken bent."],
                [("ster, bal, ster, bal, ster, …", ["Het stukje is ster, bal."], "bal"),
                 ("klap, stamp, stamp, klap, stamp, stamp, klap, …", ["Het stukje is klap, stamp, stamp."], "stamp")],
                [["Alleen naar het laatste plaatje kijken", "Zoek het hele stukje dat terugkomt"], ["Het patroon opnieuw beginnen", "Ga verder waar je gebleven was"]],
                [("Waarom zijn patronen belangrijk?", "In patronen zie je regelmaat. Dat helpt later bij tellen met sprongen, tafels en het zoeken van regels."),
                 ("Hoe oefen je patronen?", "Rijg kralen, leg blokjes of klap een ritme. Laat het kind zelf een patroon bedenken.")])


# ============================================================ 12. Sorteren en tellen
GROEP = {"fruit": ["appel", "peer", "banaan", "druif", "aardbei", "kers", "sinaasappel"],
         "dieren": ["hond", "kat", "koe", "paard", "eend", "vis", "konijn"],
         "voertuigen": ["auto", "fiets", "bus", "trein", "boot", "vliegtuig", "tractor"],
         "kleding": ["jas", "broek", "trui", "sok", "muts", "rok", "sjaal"],
         "speelgoed": ["bal", "pop", "knuffel", "puzzel", "blokken", "vlieger", "step"]}


def sorteren(lv):
    def plaatje():
        rows = [(k, ri(1, 8)) for k in R.sample(KINDS, ch([3, 4]))]
        ns = [n for _, n in rows]
        if len(set(ns)) < len(ns):
            return None
        big = R.random() < 0.5
        t = (max if big else min)(rows, key=lambda r: r[1])
        return mcq("Waarvan zijn er het %s?" % ("meest" if big else "minst") + pic(FC.pictograph_svg(rows), "plaatjesgrafiek"),
                   nm(t[0]), [nm(k) for k, _ in rows if k != t[0]] + [nm(ch([k for k in KINDS if k not in [r[0] for r in rows]]))],
                   "In de rij met %s staan de %s plaatjes: %d." % (nm(t[0]), "meeste" if big else "minste", t[1]))

    def rijtel():
        rows = [(k, ri(1, 8)) for k in R.sample(KINDS, 3)]
        k, n = ch(rows)
        return mcq("Hoeveel %s zijn er?" % nm(k) + pic(FC.pictograph_svg(rows), "plaatjesgrafiek"), str(n), near(n, 1, 10),
                   "Tel de plaatjes in de rij met %s: <b>%d</b>." % (nm(k), n))

    def mix():
        ks = R.sample(KINDS, 3)
        cs = [(k, ri(1, 5)) for k in ks]
        k, n = ch(cs)
        return mcq("Hoeveel %s zie je?" % nm(k) + pic(P.mixed_svg(cs, ri(1, 999)), "verschillende dingen door elkaar"), str(n), near(n, 1, 10),
                   "Tel alleen de %s: <b>%d</b>." % (nm(k), n))

    def hoortniet():
        g, h = R.sample(sorted(GROEP), 2)
        xs = R.sample(GROEP[g], 3)
        y = ch(GROEP[h])
        return mcq("Welke hoort er niet bij: %s?" % ", ".join(R.sample(xs + [y], 4)), y, xs,
                   "%s hoort bij de %s. De andere drie horen bij de <b>%s</b>." % (y.capitalize(), h, g))

    def welkegroep():
        g = ch(sorted(GROEP))
        x = ch(GROEP[g])
        return mcq("Bij welke groep hoort ‘%s’?" % x, g, [h for h in sorted(GROEP) if h != g], "‘%s’ hoort bij de <b>%s</b>." % (x.capitalize(), g))

    sets = [("Plaatjesgrafiek: meest en minst", [(plaatje, 20)]), ("Plaatjesgrafiek: tellen", [(rijtel, 20)]), ("Tel wat bij elkaar hoort", [(mix, 20)]),
            ("Wat hoort er niet bij?", [(hoortniet, 20)]), ("Sorteren in groepen", [(welkegroep, 20)])]
    return unit("sorteren-en-tellen", "B", "Sorteren en tellen", "Sorteren en tellen",
                "Dingen sorteren in groepen, zeggen wat er niet bij hoort, tellen per soort en een eenvoudige plaatjesgrafiek lezen.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): sorteren en tellen. Groepjes maken en plaatjesgrafieken lezen, 100 vragen met antwoorden.",
                "Sorteer eerst, tel dan", "Zet wat bij elkaar hoort in één groep.", sets,
                ["Bij sorteren zet je dingen die bij elkaar horen in één groep: al het fruit, alle dieren.",
                 "In een plaatjesgrafiek staat elke soort in een eigen rij. De langste rij is het meest.",
                 "Wil je één soort tellen? Kijk alleen naar die soort."],
                [("appel, peer, fiets, banaan: wat hoort er niet bij?", ["Appel, peer en banaan zijn fruit."], "fiets"),
                 ("Rij met eenden: 5 plaatjes, rij met vissen: 3.", ["5 is meer dan 3."], "eenden")],
                [["Alle dingen tellen in plaats van één soort", "Alleen de soort tellen die gevraagd wordt"], ["De rij met de grootste plaatjes is het meest", "Tel de plaatjes in elke rij"]],
                [("Waarom hoort sorteren bij rekenen?", "Sorteren en tellen per groep is het begin van werken met gegevens. Later maken kinderen turflijsten, tabellen en grafieken."),
                 ("Hoe oefen je sorteren?", "Laat het kind de was of het speelgoed sorteren: op kleur, op soort of op grootte. Vraag hoe het gesorteerd heeft.")])


# ============================================================ 13. De dag en de week
DEEL = {"morning": "'s ochtends", "lunchtime": "'s middags", "afternoon": "aan het eind van de middag", "night": "'s nachts"}


def dag(lv):
    def lucht():
        w = ch(list(DEEL))
        ans = DEEL[w]
        return mcq("Wanneer is het?" + pic(FC.sky_svg(w), {"morning": "de zon komt op", "lunchtime": "de zon staat hoog", "afternoon": "de zon gaat onder", "night": "de maan en sterren"}[w]),
                   ans, [x for x in DEEL.values() if x != ans], "Het is <b>%s</b>." % ans)

    def doe():
        rows = [("Je ontbijt.", "'s ochtends"), ("Je staat op.", "'s ochtends"), ("Je poetst je tanden voor school.", "'s ochtends"),
                ("Je eet je lunch op school.", "'s middags"), ("Je speelt buiten na school.", "'s middags"), ("Je eet warm met het gezin.", "'s avonds"),
                ("Je gaat in bad en daarna naar bed.", "'s avonds"), ("Je slaapt in je bed.", "'s nachts"), ("De sterren staan aan de hemel.", "'s nachts"),
                ("De uil gaat op jacht.", "'s nachts"), ("De bakker bakt vers brood voor het ontbijt.", "'s ochtends"), ("Je leest een verhaaltje voor het slapen.", "'s avonds"),
                ("Je wordt wakker en de zon komt op.", "'s ochtends"), ("Je trekt je kleren aan voor school.", "'s ochtends"), ("Je drinkt thee met een koekje na school.", "'s middags"),
                ("Je doet een middagdutje.", "'s middags"), ("Je trekt je pyjama aan.", "'s avonds"), ("Het wordt donker en de lantaarns gaan aan.", "'s avonds"),
                ("Iedereen in huis slaapt.", "'s nachts"), ("De vleermuis vliegt rond.", "'s nachts"), ("Je zingt goedemorgen in de kring.", "'s ochtends"),
                ("Papa haalt je op uit school.", "'s middags"), ("Je dekt de tafel voor het avondeten.", "'s avonds"), ("De maan schijnt door het raam.", "'s nachts")]
        a, b = ch(rows)
        return mcq("%s Wanneer is dat meestal?" % a, b, [x for x in ["'s ochtends", "'s middags", "'s avonds", "'s nachts"] if x != b], "%s Dat is meestal <b>%s</b>." % (a, b))

    def morgen():
        i = ri(0, 6)
        if R.random() < 0.5:
            return mcq("Vandaag is het %s. Welke dag is het morgen?" % DAGEN[i], DAGEN[(i + 1) % 7], [DAGEN[(i - 1) % 7], DAGEN[i], DAGEN[(i + 2) % 7]],
                       "Morgen is de dag na vandaag: <b>%s</b>." % DAGEN[(i + 1) % 7])
        return mcq("Vandaag is het %s. Welke dag was het gisteren?" % DAGEN[i], DAGEN[(i - 1) % 7], [DAGEN[(i + 1) % 7], DAGEN[i], DAGEN[(i - 2) % 7]],
                   "Gisteren is de dag voor vandaag: <b>%s</b>." % DAGEN[(i - 1) % 7])

    def hoeveel():
        a, b = ch([("Hoeveel dagen heeft een week?", 7), ("Hoeveel dagen duurt het weekend?", 2), ("Hoeveel schooldagen heeft een week?", 5),
                   ("Hoeveel seizoenen heeft een jaar?", 4), ("Hoeveel dagdelen noem je: ochtend, middag, avond en nacht?", 4)])
        return mcq(a, str(b), nums([x for x in (2, 4, 5, 7, 10) if x != b]), "Het antwoord is <b>%d</b>." % b)

    def weekend():
        d = ch(DAGEN)
        ans = "een weekenddag" if d in ("zaterdag", "zondag") else "een schooldag"
        return mcq("Is %s een schooldag of een weekenddag?" % d, ans, [x for x in ["een schooldag", "een weekenddag", "een feestdag", "een nachtdag"] if x != ans],
                   "Op zaterdag en zondag is het weekend. %s is <b>%s</b>." % (d.capitalize(), ans))

    def seizoen():
        rows = [("Het sneeuwt en het vriest.", "winter"), ("De bomen krijgen nieuwe blaadjes.", "lente"), ("Je gaat naar het strand en het is warm.", "zomer"),
                ("De bladeren vallen van de bomen.", "herfst"), ("Je zoekt kastanjes in het bos.", "herfst"), ("Je schaatst op het ijs.", "winter"),
                ("De lammetjes worden geboren.", "lente"), ("Je eet een ijsje in de warme zon.", "zomer"), ("Het stormt en de bladeren waaien weg.", "herfst"),
                ("Je bouwt een sneeuwpop.", "winter"), ("De tulpen bloeien.", "lente"), ("De grote vakantie begint.", "zomer")]
        a, b = ch(rows)
        return mcq("%s In welk seizoen is dat?" % a, b, [x for x in ["lente", "zomer", "herfst", "winter"] if x != b], "%s Dat is in de <b>%s</b>." % (a, b))

    def na():
        i = ri(0, 6)
        if R.random() < 0.5:
            return mcq("Welke dag komt na %s?" % DAGEN[i], DAGEN[(i + 1) % 7], [DAGEN[(i - 1) % 7], DAGEN[(i + 2) % 7], DAGEN[(i + 3) % 7]],
                       "Na %s komt <b>%s</b>." % (DAGEN[i], DAGEN[(i + 1) % 7]))
        return mcq("Welke dag komt voor %s?" % DAGEN[i], DAGEN[(i - 1) % 7], [DAGEN[(i + 1) % 7], DAGEN[(i - 2) % 7], DAGEN[(i + 2) % 7]],
                   "Voor %s komt <b>%s</b>." % (DAGEN[i], DAGEN[(i - 1) % 7]))

    def kaart():
        i = ri(0, 3)
        ds = DAGEN[i:i + 4]
        h = ri(1, 3)
        return mcq("Welke dag ontbreekt?" + pic(FC.days_svg(ds, hide=h), "kaartjes met dagen"), ds[h],
                   [d for d in DAGEN if d not in ds],
                   "%s, <b>%s</b>, …" % (ds[h - 1], ds[h]))

    def volg():
        rows = [["opstaan", "ontbijten", "naar school", "lunchen"], ["aankleden", "naar school", "buiten spelen", "naar huis"],
                ["avondeten", "in bad", "pyjama aan", "slapen"], ["wakker worden", "tanden poetsen", "naar school", "spelen"],
                ["handen wassen", "aan tafel gaan", "eten", "tafel afruimen"], ["jas aan", "naar buiten", "op de schommel", "weer naar binnen"]]
        r = ch(rows)
        i = ri(0, 2)
        if R.random() < 0.5:
            return mcq("Wat doe je eerst: %s of %s?" % (r[i + 1], r[i]) if R.random() < 0.5 else "Wat doe je eerder: %s of %s?" % (r[i], r[i + 1]),
                       r[i], [r[i + 1]] + [x for x in ["slapen", "eten", "spelen", "zwemmen"] if x not in r][:2], "Eerst <b>%s</b>, daarna %s." % (r[i], r[i + 1]))
        return mcq("Wat komt na ‘%s’?" % r[i], r[i + 1], [x for j, x in enumerate(r) if j != i + 1], "Na %s komt <b>%s</b>." % (r[i], r[i + 1]))

    sets = [("Ochtend, middag, nacht", [(lucht, 3), (doe, 17)]), ("Wat doe je eerst?", [(volg, 20)]), ("Dagen van de week", [(na, 12), (kaart, 8)]),
            ("Gisteren, vandaag, morgen", [(morgen, 10), (weekend, 6), (hoeveel, 4)]), ("De seizoenen", [(seizoen, 10), (volg, 6), (morgen, 4)])]
    return unit("de-dag-en-de-week", "M", "De dag en de week", "De dag en de week",
                "Tijd in het dagelijks leven: ochtend, middag, avond en nacht, de volgorde van wat je op een dag doet, de dagen van de week en de seizoenen.",
                "Gratis rekenwerkbladen voor kleuters (groep 1–2): de dag en de week. Ochtend, middag en nacht en de dagen van de week, 100 vragen met antwoorden.",
                "Eerst, daarna, als laatste", "Een week heeft zeven dagen.", sets,
                ["Een dag heeft een ochtend, een middag, een avond en een nacht.",
                 "Wat je doet, gaat in een volgorde: eerst opstaan, daarna ontbijten.",
                 "De week: maandag, dinsdag, woensdag, donderdag, vrijdag, zaterdag, zondag."],
                [("Welke dag komt na woensdag?", ["maandag, dinsdag, woensdag, donderdag"], "donderdag"),
                 ("De maan en de sterren staan aan de hemel.", ["Dan is het donker."], "'s nachts")],
                [["Gisteren en morgen door elkaar halen", "Gisteren is voorbij, morgen komt nog"], ["De week begint bij zondag", "Op school begint de week meestal op maandag"]],
                [("Leren kleuters al klokkijken?", "Nog niet echt. Ze leren de dagdelen, de volgorde van de dag en de dagen van de week. Klokkijken met hele en halve uren komt in groep 3 en 4."),
                 ("Hoe oefen je de dagen?", "Met een weekkalender aan de muur: wat doen we vandaag? Wat gebeurt er morgen? Zing een liedje over de dagen van de week.")])
