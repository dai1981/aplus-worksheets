# -*- coding: utf-8 -*-
"""Nederland / wiskunde klas 3 (havo/vwo): wetenschappelijke notatie, merkwaardige producten, ontbinden in factoren,
kwadratische vergelijkingen, parabolen, stelsels, ongelijkheden, sinus/cosinus/tangens, gelijkvormigheid, exponentiële groei, boxplots."""
from fractions import Fraction as F
import math
import nl_voc as V
from nl_voc import ri, ch, nz, unit, sn, sf, par, dd, mq, mcq, num, MIN, kosy, lin, expr, eq, rdriehoek

SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sample(xs, k):
    return V.R.sample(list(xs), k)


def sup(n):
    return str(n).translate(SUP).replace("⁻", "⁻")


def wn(m, e):
    """3,2 · 10⁵"""
    return "%s · 10%s" % (dd(m), sup(e))


def sq(a, x="x"):
    return "(%s)²" % lin(1, a, x)


# ============================================================ 1. Wetenschappelijke notatie
def wetnot(lv):
    def schrijf():
        m = ri(11, 99) / 10
        e = ri(3, 9)
        n = round(m * 10 ** e)
        return mcq("Schrijf in wetenschappelijke notatie: %s" % num(n), wn(m, e), [wn(m, e - 1), wn(m * 10, e - 1), wn(m, e + 1)],
                   "Zet de komma na het eerste cijfer: %s. De komma schuift %d plaatsen: <b>%s</b>." % (dd(m), e, wn(m, e)))

    def klein():
        m = ri(11, 99) / 10
        e = ri(2, 7)
        s = "0," + "0" * (e - 1) + str(int(m * 10)).rstrip("0")
        return mcq("Schrijf in wetenschappelijke notatie: %s" % s, wn(m, -e), [wn(m, e), wn(m, -e + 1), wn(m, -e - 1)],
                   "De komma schuift %d plaatsen naar rechts tot na het eerste cijfer dat geen nul is: <b>%s</b>." % (e, wn(m, -e)))

    def terug():
        m = ri(11, 99) / 10
        e = ri(3, 8)
        n = round(m * 10 ** e)
        return mq("Schrijf als gewoon getal: %s" % wn(m, e), n, [n * 10, n // 10, round(m * 10 ** (e - 2))], "%s × %s = <b>%s</b>." % (dd(m), num(10 ** e), num(n)))

    def keer():
        a, b = ri(11, 50) / 10, ri(11, 50) / 10
        e1, e2 = ri(2, 9), ri(2, 9)
        p = a * b
        e = e1 + e2
        if p >= 10:
            p /= 10
            e += 1
        p = round(p, 2)
        return mcq("Bereken: (%s) × (%s)" % (wn(a, e1), wn(b, e2)), wn(p, e), [wn(p, e1 * e2) if e1 * e2 != e else wn(p, e + 1), wn(round(a + b, 2), e), wn(p, e - 1)],
                   "%s × %s = %s en 10%s × 10%s = 10%s. Samen <b>%s</b>." % (dd(a), dd(b), dd(round(a * b, 3)), sup(e1), sup(e2), sup(e1 + e2), wn(p, e)))

    def ver():
        rows = [("de afstand van de aarde tot de zon", 1.5, 8, "km"), ("de afstand van de aarde tot de maan", 3.8, 5, "km"),
                ("het aantal mensen op aarde", 8.1, 9, ""), ("de doorsnede van een rode bloedcel", 7.0, -6, "m"),
                ("de massa van de aarde", 6.0, 24, "kg"), ("de lichtsnelheid", 3.0, 8, "m/s"), ("de dikte van een haar", 7.0, -5, "m"),
                ("het aantal inwoners van Nederland", 1.8, 7, ""), ("de grootte van een bacterie", 2.0, -6, "m"), ("de leeftijd van het heelal", 1.4, 10, "jaar"),
                ("de massa van een zandkorrel", 1.0, -6, "kg"), ("de afstand van de aarde tot Mars op zijn dichtst", 5.5, 7, "km"),
                ("het aantal cellen in het menselijk lichaam", 3.7, 13, ""), ("de doorsnede van een atoom", 1.0, -10, "m")]
        a, m, e, u = ch(rows)
        return mcq("Welke waarde past het best bij %s%s?" % (a, " (in %s)" % u if u else ""), wn(m, e), [wn(m, e + 3), wn(m, e - 3), wn(m, -e)],
                   "%s is ongeveer <b>%s%s</b>." % (a[0].upper() + a[1:], wn(m, e), " " + u if u else ""))

    sets = [("Grote getallen", [(schrijf, 20)]), ("Kleine getallen", [(klein, 20)]), ("Terug naar een gewoon getal", [(terug, 20)]),
            ("Vermenigvuldigen", [(keer, 20)]), ("Hoe groot is het?", [(ver, 8), (schrijf, 6), (klein, 6)])]
    return unit("wetenschappelijke-notatie", "G", "Wetenschappelijke notatie", "Wetenschappelijke notatie",
                "Heel grote en heel kleine getallen schrijven in wetenschappelijke notatie (a · 10ⁿ), terugschrijven als gewoon getal en ermee vermenigvuldigen.",
                "Gratis wiskundewerkbladen klas 3: wetenschappelijke notatie. Grote en kleine getallen met machten van 10, 100 opgaven met uitleg en antwoorden.",
                "a · 10ⁿ met a tussen 1 en 10", "35.000 = 3,5 · 10⁴ en 0,0062 = 6,2 · 10⁻³.", sets,
                ["In wetenschappelijke notatie schrijf je een getal als a · 10ⁿ, met a tussen 1 en 10.",
                 "Grote getallen: de komma schuift naar links, de exponent is positief. Kleine getallen: de komma schuift naar rechts, de exponent is negatief.",
                 "Vermenigvuldigen: vermenigvuldig de getallen voor de machten en tel de exponenten op."],
                [("4.200.000", ["De komma 6 plaatsen naar links: 4,2."], "4,2 · 10⁶"),
                 ("0,00035", ["De komma 4 plaatsen naar rechts: 3,5."], "3,5 · 10⁻⁴")],
                [["35.000 = 35 · 10³", "a moet tussen 1 en 10 liggen: 3,5 · 10⁴"], ["Bij kleine getallen een positieve exponent", "0,004 = 4 · 10⁻³"], ["10² × 10³ = 10⁶", "Exponenten optellen: 10⁵"]],
                [("Waarom gebruik je wetenschappelijke notatie?", "Om heel grote en heel kleine getallen kort en overzichtelijk te schrijven, zoals afstanden in het heelal of de grootte van cellen."),
                 ("Hoe toont een rekenmachine dit?", "Vaak als 3.5E4 of 3.5×10⁴. De E betekent ‘keer 10 tot de macht’.")])


# ============================================================ 2. Merkwaardige producten
def merkwaardig(lv):
    def plus():
        a = nz(-12, 12)
        x = ch(["x", "a", "p"])
        good = expr([(1, x + "²"), (2 * a, x), (a * a, "")])
        return mcq("Werk de haakjes weg: %s" % sq(a, x), good, [expr([(1, x + "²"), (a * a, "")]), expr([(1, x + "²"), (a, x), (a * a, "")]), expr([(1, x + "²"), (2 * a, x), (2 * a, "")])],
                   "(a + b)² = a² + 2ab + b²: <b>%s</b>." % good)

    def verschil():
        a = ri(1, 12)
        x = ch(["x", "a", "t"])
        good = expr([(1, x + "²"), (-a * a, "")])
        return mcq("Werk de haakjes weg: (%s)(%s)" % (lin(1, a, x), lin(1, -a, x)), good,
                   [expr([(1, x + "²"), (a * a, "")]), expr([(1, x + "²"), (-2 * a, x), (-a * a, "")]), expr([(1, x + "²"), (-2 * a, "")])],
                   "(a + b)(a − b) = a² − b²: <b>%s</b>." % good)

    def twee():
        a, b = nz(-9, 9), nz(-9, 9)
        if a == b or a == -b:
            return None
        good = expr([(1, "x²"), (a + b, "x"), (a * b, "")])
        return mcq("Werk de haakjes weg: (%s)(%s)" % (lin(1, a), lin(1, b)), good,
                   [expr([(1, "x²"), (a * b, "x"), (a + b, "")]), expr([(1, "x²"), (a * b, "")]), expr([(1, "x²"), (a + b, "x"), (-a * b, "")])],
                   "x · x = x², %s · x + %s · x = %s en %s · %s = %s: <b>%s</b>." % (sn(a), sn(b), expr([(a + b, "x")]), sn(a), par(b), sn(a * b), good))

    def kx():
        k = ri(2, 5)
        a = nz(-6, 6)
        good = expr([(k * k, "x²"), (2 * k * a, "x"), (a * a, "")])
        return mcq("Werk de haakjes weg: (%s)²" % lin(k, a), good, [expr([(k * k, "x²"), (a * a, "")]), expr([(k, "x²"), (2 * k * a, "x"), (a * a, "")]), expr([(k * k, "x²"), (k * a, "x"), (a * a, "")])],
                   "(%dx)² = %dx², 2 · %dx · %s = %s, %s² = %d: <b>%s</b>." % (k, k * k, k, par(a), expr([(2 * k * a, "x")]), par(a), a * a, good))

    def reken():
        a = ch([21, 31, 41, 49, 51, 59, 61, 69, 71, 79, 81, 89, 91, 99, 101, 102, 98, 103, 97])
        b = 10 * round(a / 10) if a < 100 else 100
        d = a - b
        return mq("Bereken handig met een merkwaardig product: %d²" % a, a * a, [b * b + d * d, b * b + d, a * 2],
                  "(%d %s %d)² = %s %s %s + %d = <b>%s</b>." % (b, "+" if d > 0 else "−", abs(d), num(b * b), "+" if d > 0 else "−", num(abs(2 * b * d)), d * d, num(a * a)))

    sets = [("(a + b)²", [(plus, 20)]), ("(a + b)(a − b)", [(verschil, 12), (reken, 8)]), ("(x + a)(x + b)", [(twee, 20)]),
            ("Met een getal voor x", [(kx, 20)]), ("Handig rekenen", [(reken, 6), (plus, 7), (twee, 7)])]
    return unit("merkwaardige-producten", "A", "Merkwaardige producten en haakjes wegwerken", "Merkwaardige producten",
                "Haakjes wegwerken met de merkwaardige producten (a + b)², (a − b)² en (a + b)(a − b), het product (x + a)(x + b) en handig rekenen met kwadraten.",
                "Gratis wiskundewerkbladen klas 3: merkwaardige producten. (a + b)², (a + b)(a − b) en (x + a)(x + b), 100 opgaven met uitleg en antwoorden.",
                "(a + b)² = a² + 2ab + b²", "(a + b)(a − b) = a² − b².", sets,
                ["(a + b)² is niet a² + b². Je vergeet dan het middenstuk 2ab.",
                 "(a + b)(a − b) = a² − b²: de middelste termen vallen tegen elkaar weg.",
                 "(x + a)(x + b) = x² + (a + b)x + ab: tel a en b op voor de x en vermenigvuldig ze voor het getal."],
                [("(x + 5)²", ["x² + 2 · 5 · x + 25."], "x² + 10x + 25"),
                 ("(x + 3)(x − 7)", ["3 + −7 = −4 en 3 · −7 = −21."], "x² − 4x − 21")],
                [["(x + 5)² = x² + 25", "Vergeet 2 · 5 · x niet: x² + 10x + 25"], ["(x − 4)² = x² − 16", "(x − 4)² = x² − 8x + 16"], ["(2x)² = 2x²", "(2x)² = 4x²"]],
                [("Waarom heten ze ‘merkwaardig’?", "Ze komen zo vaak voor dat het handig is ze uit je hoofd te kennen. Met de regels kun je ook snel kwadraten uitrekenen: 51² = 2500 + 100 + 1."),
                 ("Hoe controleer je je antwoord?", "Vul een getal in voor x, bijvoorbeeld 1, in de opgave en in je antwoord. Beide moeten hetzelfde opleveren.")])


# ============================================================ 3. Ontbinden in factoren
def ontbinden(lv):
    def buiten():
        k = ri(2, 9)
        a, b = nz(-9, 9), nz(-12, 12)
        if math.gcd(math.gcd(abs(a), abs(b)), k) != 1 and False:
            return None
        g = math.gcd(abs(a), abs(b))
        a2, b2 = a // g, b // g
        K_ = k * g
        good = "%d(%s)" % (K_, lin(a2, b2))
        return mcq("Haal de grootste gemeenschappelijke factor buiten haakjes: %s" % lin(K_ * a2, K_ * b2), good, ["%d(%s)" % (k, lin(a2 * g, b2 * g)) if g > 1 else "%d(%s)" % (K_, lin(a2, -b2)), "%d(%s)" % (K_, lin(a2, b2 * K_)), "%d(%s)" % (K_ * a2 if K_ * a2 > 0 else K_, lin(1, b2))],
                   "De grootste gemeenschappelijke factor is %d: <b>%s</b>." % (K_, good))

    def xbuiten():
        a, b = nz(-9, 9), nz(-12, 12)
        good = "x(%s)" % lin(a, b)
        return mcq("Haal x buiten haakjes: %s" % expr([(a, "x²"), (b, "x")]), good, ["x²(%s)" % lin(a, b), "x(%s)" % lin(a, -b), "%s(x + 1)" % expr([(a + b, "x")]) if a + b else "2x(%s)" % lin(a, b)],
                   "Beide termen hebben een x: <b>%s</b>." % good)

    def som():
        p, q = nz(-9, 9), nz(-9, 9)
        if p > q:
            p, q = q, p
        b, c = p + q, p * q
        good = "(%s)(%s)" % (lin(1, p), lin(1, q))
        return mcq("Ontbind in factoren: %s" % expr([(1, "x²"), (b, "x"), (c, "")]), good,
                   ["(%s)(%s)" % (lin(1, -p), lin(1, -q)), "(%s)(%s)" % (lin(1, b), lin(1, c)) if b and c != b else "(%s)(%s)" % (lin(1, p + 1), lin(1, q - 1)), "(%s)(%s)" % (lin(1, -p), lin(1, q))],
                   "Zoek twee getallen met product %s en som %s: %s en %s. <b>%s</b>." % (sn(c), sn(b), sn(p), sn(q), good))

    def kwadraat():
        a = ri(1, 12)
        x = ch(["x", "a", "p"])
        good = "(%s)(%s)" % (lin(1, a, x), lin(1, -a, x))
        return mcq("Ontbind in factoren: %s" % expr([(1, x + "²"), (-a * a, "")]), good, ["(%s)²" % lin(1, -a, x), "(%s)²" % lin(1, a, x), "(%s)(%s)" % (lin(1, a * a, x), lin(1, -1, x))],
                   "Een verschil van twee kwadraten: a² − b² = (a + b)(a − b). <b>%s</b>." % good)

    def welk():
        p, q = nz(-9, 9), nz(-9, 9)
        b, c = p + q, p * q
        ex = expr([(1, "x²"), (b, "x"), (c, "")])
        good = "%s en %s" % (sn(min(p, q)), sn(max(p, q)))
        return mcq("Welke twee getallen heb je nodig om %s te ontbinden? (product %s, som %s)" % (ex, sn(c), sn(b)), good,
                   ["%s en %s" % (sn(-max(p, q)), sn(-min(p, q))), "%s en %s" % (sn(b), sn(c)) if b != c else "1 en %s" % sn(c), "%s en %s" % (sn(min(p, q) - 1), sn(max(p, q) + 1))],
                   "%s · %s = %s en %s + %s = %s: <b>%s</b>." % (sn(p), par(q), sn(c), sn(p), par(q), sn(b), good))

    sets = [("Een getal buiten haakjes", [(buiten, 20)]), ("x buiten haakjes", [(xbuiten, 20)]), ("Som-productmethode", [(som, 20)]),
            ("Verschil van twee kwadraten", [(kwadraat, 12), (welk, 8)]), ("Welke getallen?", [(welk, 10), (som, 10)])]
    return unit("ontbinden-in-factoren", "A", "Ontbinden in factoren", "Ontbinden in factoren",
                "Uitdrukkingen ontbinden in factoren: een gemeenschappelijke factor buiten haakjes halen, de som-productmethode voor x² + bx + c en het verschil van twee kwadraten.",
                "Gratis wiskundewerkbladen klas 3: ontbinden in factoren. Buiten haakjes, som-productmethode en a² − b², 100 opgaven met uitleg en antwoorden.",
                "Zoek twee getallen: product c, som b", "x² + 7x + 12 = (x + 3)(x + 4), want 3 · 4 = 12 en 3 + 4 = 7.", sets,
                ["Ontbinden is het omgekeerde van haakjes wegwerken: je schrijft een som als een product.",
                 "Haal eerst een gemeenschappelijke factor buiten haakjes: 6x + 9 = 3(2x + 3).",
                 "Bij x² + bx + c zoek je twee getallen met product c en som b."],
                [("x² + 5x + 6", ["2 · 3 = 6 en 2 + 3 = 5."], "(x + 2)(x + 3)"),
                 ("x² − 49", ["Verschil van twee kwadraten."], "(x + 7)(x − 7)")],
                [["x² − 9 = (x − 3)²", "x² − 9 = (x + 3)(x − 3)"], ["Bij som-product de som en het product verwisselen", "Het product is het losse getal, de som staat voor de x"]],
                [("Waarom ontbinden in factoren?", "Een product is nul als één van de factoren nul is. Zo kun je kwadratische vergelijkingen oplossen."),
                 ("Lukt ontbinden altijd?", "Niet met hele getallen. Bij x² + x + 1 bestaan er geen twee hele getallen. Dan gebruik je later de abc-formule.")])


# ============================================================ 4. Kwadratische vergelijkingen
def kwadvgl(lv):
    def opl(xs):
        xs = sorted(set(xs))
        return "x = " + " of x = ".join(sn(x) for x in xs)

    def kwadraat():
        a = ri(1, 15)
        c = ri(0, 20)
        if ch([0, 1]):
            return mcq("Los op: x² = %d" % (a * a), opl([a, -a]), [opl([a]), opl([a * a // 2]) if a > 1 else opl([1, 0]), opl([-a])],
                       "√%d = %d, maar ook (−%d)² = %d: <b>%s</b>." % (a * a, a, a, a * a, opl([a, -a])))
        return mcq("Los op: x² + %d = %d" % (c, a * a + c), opl([a, -a]), [opl([a]), opl([F(a * a + c, 1)]) if False else opl([a * a]), opl([a + c, -a - c])],
                   "x² = %d, dus <b>%s</b>." % (a * a, opl([a, -a])))

    def product():
        p, q = nz(-9, 9), nz(-9, 9)
        if p == q:
            return None
        return mcq("Los op: (%s)(%s) = 0" % (lin(1, -p), lin(1, -q)), opl([p, q]), [opl([-p, -q]), opl([p * q]), opl([p, -q])],
                   "Een product is 0 als één van de factoren 0 is: <b>%s</b>." % opl([p, q]))

    def ontb():
        p, q = nz(-9, 9), nz(-9, 9)
        if p == q:
            return None
        b, c = -(p + q), p * q
        return mcq("Los op: %s = 0" % expr([(1, "x²"), (b, "x"), (c, "")]), opl([p, q]), [opl([-p, -q]), opl([b, c]) if b != c else opl([1, c]), opl([p + q])],
                   "Ontbinden: (%s)(%s) = 0, dus <b>%s</b>." % (lin(1, -p), lin(1, -q), opl([p, q])))

    def xbuiten():
        a = nz(-12, 12)
        k = ri(1, 4)
        return mcq("Los op: %s = 0" % expr([(k, "x²"), (-k * a, "x")]), opl([0, a]), [opl([a]), opl([-a, 0]), opl([k * a, 0]) if k > 1 else opl([a, -a])],
                   "%sx(%s) = 0, dus x = 0 of x = %s: <b>%s</b>." % (sn(k) if k > 1 else "", lin(1, -a), sn(a), opl([0, a])))

    def abc():
        a = ch([1, 2, 3])
        p, q = nz(-6, 6), nz(-6, 6)
        b, c = -a * (p + q), a * p * q
        D = b * b - 4 * a * c
        if D <= 0:
            return None
        return mq("Bereken de discriminant D = b² − 4ac van %s = 0." % expr([(a, "x²"), (b, "x"), (c, "")]), D, [b * b + 4 * a * c, b - 4 * a * c, b * b - 4 * c],
                  "D = %s² − 4 · %d · %s = %d − %s = <b>%d</b>. D &gt; 0: twee oplossingen." % (par(b), a, par(c), b * b, par(4 * a * c), D))

    sets = [("x² = getal", [(kwadraat, 20)]), ("Product is nul", [(product, 20)]), ("Ontbinden en oplossen", [(ontb, 20)]),
            ("x buiten haakjes", [(xbuiten, 20)]), ("De discriminant", [(abc, 14), (xbuiten, 6)])]
    return unit("kwadratische-vergelijkingen", "A", "Kwadratische vergelijkingen oplossen", "Kwadratische vergelijkingen",
                "Kwadratische vergelijkingen oplossen: x² = c, de regel ‘product is nul’, ontbinden in factoren, x buiten haakjes halen en de discriminant berekenen.",
                "Gratis wiskundewerkbladen klas 3: kwadratische vergelijkingen. x² = c, ontbinden en de discriminant, 100 opgaven met uitleg en antwoorden.",
                "Een product is 0 als een factor 0 is", "x² = 25 heeft twee oplossingen: 5 en −5.", sets,
                ["Bij x² = 25 zijn er twee oplossingen: x = 5 of x = −5.",
                 "Breng alles naar één kant zodat er = 0 staat. Ontbind dan in factoren.",
                 "A · B = 0 betekent A = 0 of B = 0. Zo vind je de oplossingen."],
                [("x² − 5x + 6 = 0", ["(x − 2)(x − 3) = 0."], "x = 2 of x = 3"),
                 ("x² = 7x", ["x² − 7x = 0, x(x − 7) = 0."], "x = 0 of x = 7")],
                [["x² = 16 geeft alleen x = 4", "Ook x = −4"], ["Bij x² = 7x delen door x", "Dan verlies je x = 0: zet alles links en haal x buiten haakjes"],
                 ["(x − 3)(x + 2) = 0 geeft x = −3 of x = 2", "x − 3 = 0 geeft x = 3, x + 2 = 0 geeft x = −2"]],
                [("Hoeveel oplossingen heeft een kwadratische vergelijking?", "Twee, één of geen. De discriminant D = b² − 4ac vertelt het: D > 0 twee, D = 0 één, D < 0 geen."),
                 ("Wat is de abc-formule?", "Een formule voor de oplossingen van ax² + bx + c = 0: x = (−b ± √D) : 2a. Die gebruik je als ontbinden niet lukt.")])


# ============================================================ 5. Kwadratische verbanden (parabolen)
def parabolen(lv):
    def waarde():
        a, b, c = nz(-3, 3), ri(-6, 6), ri(-9, 9)
        x = nz(-5, 5)
        v = a * x * x + b * x + c
        return mq("Gegeven y = %s. Bereken y voor x = %s." % (expr([(a, "x²"), (b, "x"), (c, "")]), sn(x)), v, [a * 2 * x + b * x + c, -a * x * x + b * x + c, a * x * x - b * x + c],
                  "y = %s · %d%s%s = <b>%s</b>. Let op: %s² = %d." % (sn(a), x * x, (" %s %s · %s" % ("+" if b > 0 else "−", abs(b), par(x))) if b else "", (" %s %d" % ("+" if c > 0 else "−", abs(c))) if c else "", sn(v), par(x), x * x))

    def top():
        a = nz(-3, 3)
        p, q = ri(-6, 6), ri(-9, 9)
        f = "y = %s(x %s %d)²" % (sn(a) if a not in (1, -1) else ("" if a == 1 else MIN), "−" if p >= 0 else "+", abs(p))
        if q:
            f += " %s %d" % ("+" if q > 0 else "−", abs(q))
        f = f.replace("(x − 0)²", "x²")
        good = "(%s, %s)" % (sn(p), sn(q))
        return mcq("Wat is de top van de parabool %s?" % f, good, ["(%s, %s)" % (sn(-p), sn(q)) if p else "(%s, %s)" % (sn(q), sn(p)), "(%s, %s)" % (sn(p), sn(-q)) if q else "(%s, 1)" % sn(p), "(%s, %s)" % (sn(q), sn(p)) if p != q else "(0, 0)"],
                   "Bij y = a(x − p)² + q is de top (p, q): <b>%s</b>." % good)

    def dal():
        a = nz(-5, 5)
        b, c = ri(-8, 8), ri(-10, 10)
        ans = "een dalparabool (opening naar boven)" if a > 0 else "een bergparabool (opening naar beneden)"
        return mcq("Is de grafiek van y = %s een dalparabool of een bergparabool?" % expr([(a, "x²"), (b, "x"), (c, "")]), ans,
                   [x for x in ["een dalparabool (opening naar boven)", "een bergparabool (opening naar beneden)", "een rechte lijn", "dat hangt af van c"] if x != ans],
                   "Kijk naar het getal voor x²: %s is %s. Dus <b>%s</b>." % (sn(a), "positief" if a > 0 else "negatief", ans))

    def as_():
        p = ri(-6, 6)
        q = nz(-6, 6)
        x1 = p - q
        x2 = p + q
        good = "x = %s" % sn(p)
        return mcq("Een parabool snijdt de x-as in (%s, 0) en (%s, 0). Wat is de symmetrieas?" % (sn(min(x1, x2)), sn(max(x1, x2))), good,
                   ["x = %s" % sn(x1 + x2) if x1 + x2 != p else "x = %s" % sn(p + 1), "y = %s" % sn(p), "x = %s" % sn(max(x1, x2) - min(x1, x2))],
                   "De symmetrieas ligt midden tussen de nulpunten: (%s + %s) : 2 = <b>%s</b>." % (sn(x1), par(x2), sn(p)))

    def lees():
        a = ch([1, -1, F(1, 2), F(-1, 2)])
        p, q = ri(-3, 3), ri(-4, 4)
        x = ch([p - 2, p - 1, p + 1, p + 2])
        y = a * (x - p) ** 2 + q
        if not -6 <= y <= 6 or F(y).denominator != 1:
            return None
        import de_k9
        g = de_k9.parabel(curves=[(a, p, q, V.BLUE, "")], lo=-6, hi=6, label="parabool in een assenstelsel")
        return mq("Lees af in de grafiek: welke y hoort bij x = %s?" % sn(x) + g, int(y), [int(y) + 1, -int(y) if y else 1, q], "Bij x = %s is y = <b>%s</b>." % (sn(x), sn(int(y))))

    sets = [("Waarden berekenen", [(waarde, 20)]), ("De top", [(top, 20)]), ("Dal of berg?", [(dal, 20)]),
            ("De symmetrieas", [(as_, 20)]), ("Aflezen in de grafiek", [(lees, 20)])]
    return unit("parabolen", "B", "Kwadratische verbanden en parabolen", "Parabolen",
                "Kwadratische verbanden y = ax² + bx + c: waarden berekenen, de top bij y = a(x − p)² + q, dalparabool of bergparabool, de symmetrieas en een grafiek aflezen.",
                "Gratis wiskundewerkbladen klas 3: parabolen. De top, dal- en bergparabool, symmetrieas en grafieken, 100 opgaven met uitleg en antwoorden.",
                "a positief: dal, a negatief: berg", "Bij y = a(x − p)² + q is de top (p, q).", sets,
                ["De grafiek van een kwadratisch verband heet een parabool. Is het getal voor x² positief, dan is het een dalparabool; negatief geeft een bergparabool.",
                 "Bij y = a(x − p)² + q ligt de top in (p, q). Let op het teken: bij (x − 3)² is p = 3.",
                 "De parabool is symmetrisch. De symmetrieas gaat door de top en ligt midden tussen de twee nulpunten."],
                [("y = 2(x − 3)² + 1", ["p = 3, q = 1."], "top (3, 1)"),
                 ("Nulpunten −2 en 6", ["(−2 + 6) : 2 = 2."], "symmetrieas x = 2")],
                [["(x + 3)² geeft top bij x = 3", "(x + 3)² = (x − −3)²: top bij x = −3"], ["(−2)² = −4", "(−2)² = 4"], ["De symmetrieas is y = …", "De symmetrieas is een verticale lijn: x = …"]],
                [("Waar kom je parabolen tegen?", "Bij een bal die je gooit, bij de straal van een fontein en bij de vorm van een schotelantenne."),
                 ("Wat is het verschil tussen een lineair en een kwadratisch verband?", "Bij een lineair verband komt er per stap steeds hetzelfde bij en is de grafiek recht. Bij een kwadratisch verband verandert die toename en is de grafiek krom.")])


# ============================================================ 6. Stelsels van vergelijkingen
def stelsels(lv):
    def sys(a1, b1, c1, a2, b2, c2):
        return "<span class='sys'>%s = %s<br>%s = %s</span>" % (expr([(a1, "x"), (b1, "y")]), sn(c1), expr([(a2, "x"), (b2, "y")]), sn(c2))

    def opl(x, y):
        return "x = %s en y = %s" % (sn(x), sn(y))

    def optel():
        x, y = nz(-8, 8), nz(-8, 8)
        a, b = nz(-5, 5), nz(-5, 5)
        c = nz(-5, 5)
        a1, b1, a2, b2 = a, b, c, -b
        if a1 + a2 == 0:
            return None
        return mcq("Los op:" + sys(a1, b1, a1 * x + b1 * y, a2, b2, a2 * x + b2 * y), opl(x, y), [opl(y, x) if x != y else opl(x, -y), opl(-x, y), opl(x, -y)],
                   "Tel de vergelijkingen op: de y valt weg. %s = %s, dus x = %s en dan y = %s: <b>%s</b>." % (expr([(a1 + a2, "x")]), sn((a1 + a2) * x), sn(x), sn(y), opl(x, y)))

    def subst():
        x, y = nz(-6, 6), nz(-9, 9)
        a, b = nz(-4, 4), ri(-8, 8)
        y = a * x + b
        c, d = nz(-5, 5), nz(-5, 5)
        if c + d * a == 0:
            return None
        return mcq("Los op: y = %s en %s = %s" % (lin(a, b), expr([(c, "x"), (d, "y")]), sn(c * x + d * y)), opl(x, y), [opl(y, x) if x != y else opl(x, y + 1), opl(-x, -y), opl(x, b)],
                   "Vul y = %s in de tweede vergelijking in en los x op: x = %s. Dan y = %s: <b>%s</b>." % (lin(a, b), sn(x), sn(y), opl(x, y)))

    def snij():
        a1, a2 = nz(-4, 4), nz(-4, 4)
        if a1 == a2:
            return None
        x = nz(-5, 5)
        b1 = ri(-8, 8)
        y = a1 * x + b1
        b2 = y - a2 * x
        good = "(%s, %s)" % (sn(x), sn(y))
        return mcq("Bereken het snijpunt van de lijnen y = %s en y = %s." % (lin(a1, b1), lin(a2, b2)), good, ["(%s, %s)" % (sn(y), sn(x)) if x != y else "(%s, %s)" % (sn(x), sn(y + 1)), "(%s, %s)" % (sn(-x), sn(y)), "(0, %s)" % sn(b1)],
                   "%s = %s geeft x = %s. Invullen: y = %s. Snijpunt <b>%s</b>." % (lin(a1, b1), lin(a2, b2), sn(x), sn(y), good))

    def verhaal():
        p, q = ri(2, 9), ri(2, 9)
        n1, n2 = ri(1, 6), ri(1, 6)
        m1, m2 = ri(1, 6), ri(1, 6)
        if n1 * m2 == n2 * m1 or p == q:
            return None
        kr = lambda n: "%d %s" % (n, "kroket" if n == 1 else "kroketten")
        fr_ = lambda n: "%d %s" % (n, "frikandel" if n == 1 else "frikandellen")
        return mcq("%s en %s kosten samen € %d. %s en %s kosten samen € %d. Wat kost één kroket en wat kost één frikandel?" % (kr(n1), fr_(m1), n1 * p + m1 * q, kr(n2), fr_(m2), n2 * p + m2 * q),
                   "kroket € %d, frikandel € %d" % (p, q), ["kroket € %d, frikandel € %d" % (q, p), "kroket € %d, frikandel € %d" % (p + 1, q - 1), "kroket € %d, frikandel € %d" % (p - 1, q + 1)],
                   "Stel x = kroket en y = frikandel en los het stelsel op: <b>kroket € %d, frikandel € %d</b>." % (p, q))

    def klopt():
        x, y = nz(-6, 6), nz(-6, 6)
        a1, b1, a2, b2 = nz(-4, 4), nz(-4, 4), nz(-4, 4), nz(-4, 4)
        if a1 * b2 == a2 * b1:
            return None
        c1, c2 = a1 * x + b1 * y, a2 * x + b2 * y
        cands = [(x, y), (y, x), (-x, y), (x, -y), (x + 1, y), (x, y + 1)]
        good = "(%s, %s)" % (sn(x), sn(y))
        wrong = []
        for u, v in cands[1:]:
            if (u, v) != (x, y) and not (a1 * u + b1 * v == c1 and a2 * u + b2 * v == c2):
                wrong.append("(%s, %s)" % (sn(u), sn(v)))
        return mcq("Welk punt (x, y) is de oplossing van het stelsel?" + sys(a1, b1, c1, a2, b2, c2), good, wrong,
                   "Vul %s in: beide vergelijkingen kloppen. <b>%s</b>." % (good, good))

    sets = [("Optelmethode", [(optel, 20)]), ("Substitutie", [(subst, 20)]), ("Snijpunt van twee lijnen", [(snij, 20)]),
            ("Prijzen uitrekenen", [(verhaal, 20)]), ("Controleren door invullen", [(klopt, 20)])]
    return unit("stelsels-van-vergelijkingen", "A", "Stelsels van twee vergelijkingen", "Stelsels van vergelijkingen",
                "Stelsels van twee lineaire vergelijkingen oplossen met de optelmethode en met substitutie, het snijpunt van twee lijnen berekenen en prijzen uitrekenen.",
                "Gratis wiskundewerkbladen klas 3: stelsels van vergelijkingen. Optelmethode, substitutie en snijpunten, 100 opgaven met uitleg en antwoorden.",
                "Laat één letter verdwijnen", "Tel op, trek af of vul in, zodat je één letter overhoudt.", sets,
                ["Een stelsel is een paar vergelijkingen met twee onbekenden. De oplossing is het paar x en y dat in beide klopt.",
                 "Optelmethode: tel de vergelijkingen op (of trek ze af) zodat x of y wegvalt.",
                 "Substitutie: schrijf één vergelijking als y = … en vul die in de andere in."],
                [("x + y = 10 en x − y = 4", ["Optellen: 2x = 14, x = 7.", "Dan y = 3."], "x = 7 en y = 3"),
                 ("y = 2x en x + y = 9", ["x + 2x = 9, x = 3.", "y = 6."], "x = 3 en y = 6")],
                [["Alleen x uitrekenen", "Vul x in om ook y te vinden"], ["Bij aftrekken het teken van de tweede vergelijking vergeten", "Trek elke term af: −(−2y) = +2y"]],
                [("Hoe controleer je de oplossing?", "Vul x en y in beide vergelijkingen in. Klopt het allebei, dan is het goed."),
                 ("Wat betekent het als een stelsel geen oplossing heeft?", "De twee lijnen lopen evenwijdig en snijden elkaar nooit.")])


# ============================================================ 7. Ongelijkheden
def ongelijk(lv):
    def los():
        a = nz(-7, 7)
        if a in (1, -1):
            return None
        x = nz(-10, 10)
        b = ri(-15, 15)
        c = a * x + b
        sym = ch(["&lt;", "&gt;", "≤", "≥"])
        flip = {"&lt;": "&gt;", "&gt;": "&lt;", "≤": "≥", "≥": "≤"}
        res = sym if a > 0 else flip[sym]
        good = "x %s %s" % (res, sn(x))
        return mcq("Los op: %s %s %s" % (lin(a, b), sym, sn(c)), good, ["x %s %s" % (flip[res], sn(x)), "x %s %s" % (res, sn(-x)), "x %s %s" % (res, sn(c - b))],
                   "%s %s %s, deel door %s%s: <b>%s</b>." % (lin(a, 0), sym, sn(c - b), sn(a), " (negatief: het teken draait om)" if a < 0 else "", good))

    def geheel():
        a = ri(2, 6)
        x = ri(1, 12)
        b = ri(-10, 10)
        c = a * x + b
        n = ri(1, 3)
        return mq("Wat is het grootste gehele getal x waarvoor geldt: %s &lt; %s?" % (lin(a, b), sn(c + n)), x if n <= a else x + (n - 1) // a, [x + 1, c, x - 1],
                  "%s &lt; %s geeft x &lt; %s. Het grootste gehele getal is <b>%s</b>." % (lin(a, 0), sn(c + n - b), sf(F(c + n - b, a)), sn(x if n <= a else x + (n - 1) // a)))

    def lijn():
        v = nz(-6, 6)
        sym = ch(["&lt;", "&gt;", "≤", "≥"])
        txt = {"&lt;": "een open bolletje bij %s en een pijl naar links", "&gt;": "een open bolletje bij %s en een pijl naar rechts",
               "≤": "een dicht bolletje bij %s en een pijl naar links", "≥": "een dicht bolletje bij %s en een pijl naar rechts"}
        good = txt[sym] % sn(v)
        return mcq("Hoe teken je x %s %s op de getallenlijn?" % (sym, sn(v)), good, [txt[s] % sn(v) for s in txt if s != sym],
                   "Bij &lt; en &gt; hoort een open bolletje, bij ≤ en ≥ een dicht bolletje. <b>%s</b>." % (good[0].upper() + good[1:]))

    def keer():
        a = nz(-9, 9)
        b, c = nz(-9, 9), nz(-9, 9)
        if b == c:
            return None
        ok = (b < c) == (a * b < a * c)
        good = "%s · %s %s %s · %s" % (sn(a), par(b), "&lt;" if a * b < a * c else "&gt;", sn(a), par(c))
        return mcq("Het is waar dat %s %s %s. Wat is waar als je beide kanten met %s vermenigvuldigt?" % (sn(b), "&lt;" if b < c else "&gt;", sn(c), sn(a)), good,
                   ["%s · %s %s %s · %s" % (sn(a), par(b), "&gt;" if a * b < a * c else "&lt;", sn(a), par(c)), "%s · %s = %s · %s" % (sn(a), par(b), sn(a), par(c)), "dat kun je niet weten"],
                   "%s en %s: <b>%s</b>. %s" % (sn(a * b), sn(a * c), good, "" if ok else "Bij een negatief getal draait het teken om."))

    def verhaal():
        p = ch([3, 4, 5, 6, 8, 12, 15])
        s = ch([20, 25, 30, 40, 50, 60, 75])
        bud = ri(80, 300)
        n = (bud - s) // p
        if n < 1:
            return None
        return mq("Een abonnement kost € %d per maand plus € %d per keer. Je wilt niet meer dan € %d uitgeven. Hoe vaak kun je hoogstens gaan?" % (s, p, bud), n, [n + 1, bud // p, (bud + s) // p],
                  "%d + %dn ≤ %d geeft %dn ≤ %d, dus n ≤ %s. Hoogstens <b>%d keer</b>." % (s, p, bud, p, bud - s, dd(round((bud - s) / p, 2)), n), fmt=lambda x: num(x) + " keer")

    sets = [("Ongelijkheden oplossen", [(los, 20)]), ("Gehele oplossingen", [(geheel, 20)]), ("Op de getallenlijn", [(lijn, 8), (los, 12)]),
            ("Vermenigvuldigen met een negatief getal", [(keer, 20)]), ("Toepassingen", [(verhaal, 20)])]
    return unit("ongelijkheden", "A", "Lineaire ongelijkheden oplossen", "Ongelijkheden",
                "Lineaire ongelijkheden oplossen, het teken omdraaien bij delen of vermenigvuldigen met een negatief getal, gehele oplossingen vinden en tekenen op de getallenlijn.",
                "Gratis wiskundewerkbladen klas 3: ongelijkheden oplossen. Het teken omdraaien en de getallenlijn, 100 opgaven met uitleg en antwoorden.",
                "Negatief delen? Teken omdraaien", "−2x > 6 geeft x < −3.", sets,
                ["Een ongelijkheid los je op zoals een vergelijking: links en rechts hetzelfde doen.",
                 "Vermenigvuldig of deel je door een negatief getal, dan draait het teken om: &lt; wordt &gt;.",
                 "Op de getallenlijn: open bolletje bij &lt; en &gt;, dicht bolletje bij ≤ en ≥."],
                [("3x + 2 &lt; 17", ["3x &lt; 15.", "x &lt; 5."], "x &lt; 5"),
                 ("−4x ≥ 12", ["Delen door −4: het teken draait om."], "x ≤ −3")],
                [["−2x &lt; 8 geeft x &lt; −4", "Delen door −2: x &gt; −4"], ["Bij ≤ een open bolletje", "Bij ≤ hoort een dicht bolletje: het getal doet mee"]],
                [("Waarom draait het teken om bij een negatief getal?", "3 < 5, maar −3 > −5: op de getallenlijn ligt −3 rechts van −5. Vermenigvuldigen met −1 spiegelt de getallen."),
                 ("Wat is het verschil tussen < en ≤?", "Bij x < 5 hoort 5 er niet bij. Bij x ≤ 5 wel.")])


# ============================================================ 8. Sinus, cosinus en tangens
def gonio(lv):
    def zijde():
        hoek = ri(15, 75)
        c = ri(5, 30)
        r = ch([0, 1, 2])
        if r == 0:
            v = c * math.sin(math.radians(hoek))
            g = rdriehoek("?", "", "%d cm" % c, ang="A", ang_txt="%d°" % hoek, w=4, h=3, label="rechthoekige driehoek ABC met hoek A en schuine zijde")
            return mq("In driehoek ABC is ∠C = 90°, ∠A = %d° en de schuine zijde AB = %d cm. Bereken BC, tegenover ∠A. Rond af op één decimaal." % (hoek, c) + g, round(v, 1),
                      [round(c * math.cos(math.radians(hoek)), 1), round(c * math.tan(math.radians(hoek)), 1), round(c / math.sin(math.radians(hoek)), 1)],
                      "sin(%d°) = overstaande : schuine, dus BC = %d · sin(%d°) ≈ <b>%s cm</b>." % (hoek, c, hoek, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + " cm")
        if r == 1:
            v = c * math.cos(math.radians(hoek))
            return mq("In driehoek ABC is ∠C = 90°, ∠A = %d° en de schuine zijde AB = %d cm. Bereken AC, naast ∠A. Rond af op één decimaal." % (hoek, c), round(v, 1),
                      [round(c * math.sin(math.radians(hoek)), 1), round(c * math.tan(math.radians(hoek)), 1), round(c / math.cos(math.radians(hoek)), 1)],
                      "cos(%d°) = aanliggende : schuine, dus AC = %d · cos(%d°) ≈ <b>%s cm</b>." % (hoek, c, hoek, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + " cm")
        v = c * math.tan(math.radians(hoek))
        return mq("In driehoek ABC is ∠C = 90°, ∠A = %d° en AC = %d cm (naast ∠A). Bereken BC, tegenover ∠A. Rond af op één decimaal." % (hoek, c), round(v, 1),
                  [round(c * math.sin(math.radians(hoek)), 1), round(c / math.tan(math.radians(hoek)), 1), round(c * math.cos(math.radians(hoek)), 1)],
                  "tan(%d°) = overstaande : aanliggende, dus BC = %d · tan(%d°) ≈ <b>%s cm</b>." % (hoek, c, hoek, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + " cm")

    def hoek():
        a, b = ri(3, 20), ri(3, 20)
        if a == b:
            return None
        r = ch([0, 1])
        if r == 0:
            v = math.degrees(math.atan(a / b))
            return mq("In driehoek ABC is ∠C = 90°, BC = %d cm en AC = %d cm. Bereken ∠A in graden. Rond af op één decimaal." % (a, b), round(v, 1),
                      [round(90 - v, 1), round(math.degrees(math.atan(b / a)) + 1, 1), round(a / b * 100, 1) if a < b else round(v + 10, 1)],
                      "tan(∠A) = %d : %d, dus ∠A ≈ <b>%s°</b>." % (a, b, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + "°")
        c = max(a, b) + ri(1, 10)
        v = math.degrees(math.asin(a / c))
        return mq("In driehoek ABC is ∠C = 90°, BC = %d cm en de schuine zijde AB = %d cm. Bereken ∠A. Rond af op één decimaal." % (a, c), round(v, 1),
                  [round(math.degrees(math.acos(a / c)), 1), round(math.degrees(math.atan(a / c)), 1), round(90 - v + 5, 1)],
                  "sin(∠A) = %d : %d, dus ∠A ≈ <b>%s°</b>." % (a, c, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + "°")

    def welke():
        rows = [("de overstaande zijde en de schuine zijde", "sinus"), ("de aanliggende zijde en de schuine zijde", "cosinus"), ("de overstaande en de aanliggende zijde", "tangens")]
        ang = ri(10, 80)
        a, b = ch(rows)
        return mcq("Bij ∠A = %d° ken je %s. Welke verhouding gebruik je?" % (ang, a), b, [x for x in ["sinus", "cosinus", "tangens", "de stelling van Pythagoras"] if x != b],
                   "SOS CAS TOA: <b>%s</b>." % b)

    def helling():
        h = ri(2, 40)
        d = ri(20, 400)
        v = math.degrees(math.atan(h / d))
        if v < 1:
            return None
        return mq("Een weg stijgt %d meter over een horizontale afstand van %d meter. Hoe groot is de hellingshoek? Rond af op één decimaal." % (h, d), round(v, 1),
                  [round(h / d * 100, 1), round(90 - v, 1), round(math.degrees(math.asin(min(h / d, 1))) + 0.5, 1)],
                  "tan(α) = %d : %d, dus α ≈ <b>%s°</b>." % (h, d, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + "°")

    def ladder():
        L = ri(3, 12)
        a = ri(55, 80)
        v = L * math.sin(math.radians(a))
        return mq("Een ladder van %d m staat schuin tegen een muur en maakt een hoek van %d° met de grond. Hoe hoog komt de ladder? Rond af op één decimaal." % (L, a), round(v, 1),
                  [round(L * math.cos(math.radians(a)), 1), round(L * math.tan(math.radians(a)), 1), round(L - 0.5, 1)],
                  "hoogte = %d · sin(%d°) ≈ <b>%s m</b>." % (L, a, dd(round(v, 1), 1)), fmt=lambda x: dd(x, 1) + " m")

    sets = [("Zijden berekenen", [(zijde, 20)]), ("Hoeken berekenen", [(hoek, 20)]), ("Sinus, cosinus of tangens?", [(welke, 3), (zijde, 17)]),
            ("Hellingshoek", [(helling, 20)]), ("Ladders en toepassingen", [(ladder, 20)])]
    return unit("sinus-cosinus-en-tangens", "M", "Sinus, cosinus en tangens", "Sinus, cosinus, tangens",
                "Sinus, cosinus en tangens in een rechthoekige driehoek gebruiken om zijden en hoeken te berekenen, kiezen welke verhouding past en hellingshoeken berekenen.",
                "Gratis wiskundewerkbladen klas 3: sinus, cosinus en tangens. Zijden en hoeken berekenen met SOS CAS TOA, 100 opgaven met uitleg en antwoorden.",
                "SOS CAS TOA", "sin = O : S, cos = A : S, tan = O : A.", sets,
                ["In een rechthoekige driehoek hoort bij een hoek een overstaande zijde, een aanliggende zijde en de schuine zijde.",
                 "SOS CAS TOA: sin = overstaande : schuine, cos = aanliggende : schuine, tan = overstaande : aanliggende.",
                 "Een hoek berekenen doe je met sin⁻¹, cos⁻¹ of tan⁻¹ op de rekenmachine. Zet de rekenmachine op graden (DEG)."],
                [("∠A = 30°, schuine zijde 10, overstaande?", ["sin(30°) = 0,5.", "10 × 0,5."], "5"),
                 ("Overstaande 4, aanliggende 4, ∠A?", ["tan(∠A) = 1."], "45°")],
                [["sin(∠A) = aanliggende : schuine", "Dat is de cosinus; sinus gebruikt de overstaande zijde"], ["Rekenmachine op radialen", "Zet hem op DEG (graden)"]],
                [("Wat betekent SOS CAS TOA?", "Sinus = Overstaande : Schuine, Cosinus = Aanliggende : Schuine, Tangens = Overstaande : Aanliggende."),
                 ("Wanneer gebruik je Pythagoras en wanneer goniometrie?", "Pythagoras als je twee zijden kent en de derde zoekt. Goniometrie als er een hoek bij betrokken is.")])


# ============================================================ 9. Gelijkvormigheid
def gelijkvormig(lv):
    def factor():
        a = ri(2, 15)
        k = ch([F(3, 2), 2, F(5, 2), 3, 4, F(1, 2), F(3, 4), 5, F(4, 3)])
        b = a * k
        if F(b).denominator != 1:
            return None
        return mq("Twee driehoeken zijn gelijkvormig. Een zijde van %d cm hoort bij een zijde van %s cm. Wat is de vergrotingsfactor?" % (a, sn(b)), k, [b - a, 1 / F(k), F(a, 2)],
                  "Factor = %s : %d = <b>%s</b>." % (sn(b), a, sn(k)))

    def zijde():
        a, b = ri(2, 12), ri(2, 12)
        k = ch([2, 3, F(3, 2), F(5, 2), 4])
        A = a * k
        if F(A).denominator != 1 or F(b * k).denominator != 1:
            return None
        return mq("Driehoek PQR is een vergroting van driehoek ABC. AB = %d cm en PQ = %s cm. BC = %d cm. Hoe lang is QR?" % (a, sn(A), b), b * k, [b + A - a, b, F(b * a, 1) / A if A else b],
                  "Factor %s : %d = %s. QR = %d × %s = <b>%s cm</b>." % (sn(A), a, sn(k), b, sn(k), sn(b * k)), fmt=lambda x: sn(x) + " cm")

    def opp():
        k = ri(2, 5)
        A = ri(3, 40)
        if ch([0, 1]):
            return mq("Een figuur wordt %d keer zo groot vergroot (alle lengtes × %d). De oppervlakte was %d cm². Wat is de nieuwe oppervlakte?" % (k, k, A), A * k * k, [A * k, A * 2 * k, A + k * k],
                      "Oppervlakte gaat keer %d² = %d: <b>%s cm²</b>." % (k, k * k, num(A * k * k)), fmt=lambda x: num(x) + " cm²")
        return mq("Een doos wordt vergroot met factor %d. De inhoud was %d cm³. Wat is de nieuwe inhoud?" % (k, A), A * k ** 3, [A * k, A * k * k, A * 3 * k],
                  "Inhoud gaat keer %d³ = %d: <b>%s cm³</b>." % (k, k ** 3, num(A * k ** 3)), fmt=lambda x: num(x) + " cm³")

    def schaduw():
        p = ch([150, 160, 170, 180, 120, 140])
        s = ch([1, 2, 3, 4, 5, 6])
        S = ri(4, 30)
        h = p / 100 * S / s
        return mq("Een persoon van %s m heeft een schaduw van %d m. Op hetzelfde moment heeft een boom een schaduw van %d m. Hoe hoog is de boom?" % (dd(p / 100), s, S), round(h, 2),
                  [round(S - s + p / 100, 2), round(S * s / (p / 100), 2), round(p / 100 * S, 2)], "Factor %d : %d. Hoogte = %s × %d : %d = <b>%s m</b>." % (S, s, dd(p / 100), S, s, dd(round(h, 2))),
                  fmt=lambda x: dd(x) + " m")

    def welk():
        a, b, c = ch([(3, 4, 5), (5, 12, 13), (6, 8, 10), (2, 3, 4), (4, 5, 6), (5, 6, 8), (7, 8, 9)])
        k = ch([2, 3, F(3, 2), F(5, 2)])
        good = "%s, %s en %s cm" % (sn(a * k), sn(b * k), sn(c * k))
        return mcq("Een driehoek heeft zijden van %d, %d en %d cm. Een gelijkvormige driehoek heeft als kortste zijde %s cm. Welke zijden heeft die driehoek?" % (a, b, c, sn(a * k)), good,
                   ["%s, %s en %s cm" % (sn(a * k), sn(b * k), sn(c * k + 1)), "%s, %s en %s cm" % (sn(a + k), sn(b + k), sn(c + k)), "%s, %s en %s cm" % (sn(a * k), sn(b), sn(c * k))],
                   "Alle zijden zijn keer %s: <b>%s</b>." % (sn(k), good))

    sets = [("Vergrotingsfactor", [(factor, 20)]), ("Zijden berekenen", [(zijde, 20)]), ("Oppervlakte en inhoud", [(opp, 20)]),
            ("Schaduwen", [(schaduw, 20)]), ("Welke is gelijkvormig?", [(welk, 14), (factor, 6)])]
    return unit("gelijkvormigheid", "M", "Gelijkvormige figuren", "Gelijkvormigheid",
                "Gelijkvormige figuren herkennen en gebruiken: de vergrotingsfactor, ontbrekende zijden berekenen, oppervlakte (k²) en inhoud (k³) bij vergroten, en schaduwen.",
                "Gratis wiskundewerkbladen klas 3: gelijkvormigheid. Vergrotingsfactor, zijden, oppervlakte en schaduwen, 100 opgaven met uitleg en antwoorden.",
                "Alle lengtes keer dezelfde factor", "Oppervlakte gaat keer k², inhoud keer k³.", sets,
                ["Twee figuren zijn gelijkvormig als de ene een vergroting of verkleining van de andere is: alle lengtes keer dezelfde factor k en de hoeken gelijk.",
                 "Factor = lengte nieuw : lengte oud. Met die factor reken je andere zijden uit.",
                 "Bij vergroten met factor k wordt de oppervlakte k² zo groot en de inhoud k³ zo groot."],
                [("AB = 4, PQ = 10, BC = 6, QR = ?", ["Factor 10 : 4 = 2,5.", "6 × 2,5."], "15"),
                 ("Factor 3, oppervlakte 5 cm²", ["5 × 9."], "45 cm²")],
                [["Bij gelijkvormig komt er overal hetzelfde bij", "Er gaat overal keer hetzelfde"], ["Bij factor 2 wordt de oppervlakte 2 keer zo groot", "Oppervlakte keer 2² = 4"]],
                [("Waarom zijn alle vierkanten gelijkvormig?", "Je kunt elk vierkant vergroten tot elk ander vierkant: alle hoeken zijn 90° en alle zijden gaan keer hetzelfde."),
                 ("Hoe werkt meten met een schaduw?", "Zonlicht valt overal onder dezelfde hoek. Daardoor vormen jij en je schaduw een driehoek die gelijkvormig is met die van een boom.")])


# ============================================================ 10. Exponentiële groei
def exponentieel(lv):
    def na():
        b = ch([100, 200, 500, 1000, 1500, 2000, 50, 800])
        g = ch([2, 3, 1.5, 1.1, 1.2, 0.5, 0.8, 0.9])
        t = ri(2, 6)
        v = b * g ** t
        return mq("Een hoeveelheid is %s en wordt elk uur %s zo groot. Hoeveel is het na %d uur?" % (num(b), dd(g) + " keer" if g >= 1 else dd(g) + " keer", t), round(v, 1),
                  [round(b * g * t, 1), round(b + b * (g - 1) * t, 1) if g != 2 else round(b * 2 * t, 1), round(b * g ** (t - 1), 1)],
                  "%s × %s<sup>%d</sup> = <b>%s</b>." % (num(b), dd(g), t, dd(round(v, 1))), fmt=lambda x: dd(round(x, 1)))

    def factor():
        p = ch([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 20, 25, 30, 35, 40, 45, 50])
        up = ch([0, 1])
        g = 1 + p / 100 if up else 1 - p / 100
        return mq("Iets %s elk jaar met %d%%. Wat is de groeifactor per jaar?" % ("groeit" if up else "neemt af", p), g, [p / 100, 1 - p / 100 if up else 1 + p / 100, p],
                  "%s%% %s: <b>%s</b>." % (100 + p if up else 100 - p, "van het oude", dd(g)), fmt=dd)

    def rente():
        K = ch([500, 1000, 2000, 2500, 5000, 800, 1200])
        r = ch([1, 2, 3, 4, 5])
        t = ri(2, 10)
        v = K * (1 + r / 100) ** t
        return mq("Je zet € %s op een spaarrekening met %d%% rente per jaar. Hoeveel staat er na %d jaar op? Rond af op centen." % (num(K), r, t), round(v, 2),
                  [round(K * (1 + r * t / 100), 2), round(K * (1 + r / 100) * t, 2), round(K * (1 + r / 100) ** (t - 1), 2)],
                  "€ %s × %s<sup>%d</sup> ≈ <b>€ %s</b>." % (num(K), dd(1 + r / 100), t, dd(round(v, 2), 2)), fmt=lambda x: "€ " + dd(x, 2))

    def halveer():
        b = ch([80, 160, 320, 640, 400, 1000, 1200, 256])
        h = ch([2, 3, 5, 8, 10, 30])
        n = ri(1, 4)
        v = b / 2 ** n
        return mq("Van een stof is %s mg. De halveringstijd is %d dagen. Hoeveel is er over na %d dagen?" % (num(b), h, h * n), v, [b - b / 2 * n if b - b / 2 * n > 0 else v * 3, b / (2 * n), v * 2],
                  "%d dagen is %d keer de halveringstijd: %s : 2<sup>%d</sup> = <b>%s mg</b>." % (h * n, n, num(b), n, dd(v)), fmt=lambda x: dd(x) + " mg")

    def soort():
        rows = []
        a = ri(2, 9)
        b = ri(1, 9)
        r = ch([0, 1])
        if r:
            xs = [b * a ** i for i in range(4)]
            ans = "exponentieel: steeds keer %d" % a
        else:
            xs = [b + a * i for i in range(4)]
            ans = "lineair: steeds %d erbij" % a
        return mcq("Een tabel heeft de waarden %s. Wat voor groei is dit?" % ", ".join(num(x) for x in xs), ans,
                   ["lineair: steeds %d erbij" % a if r else "exponentieel: steeds keer %d" % a, "lineair: steeds %d erbij" % (xs[1] - xs[0] + 1), "exponentieel: steeds keer %d" % (a + 1)],
                   "Kijk of er steeds hetzelfde bij komt (lineair) of steeds keer hetzelfde gaat (exponentieel): <b>%s</b>." % ans)

    sets = [("Groeien met een factor", [(na, 20)]), ("Groeifactor bij een percentage", [(factor, 20)]), ("Rente op rente", [(rente, 20)]),
            ("Halveringstijd", [(halveer, 20)]), ("Lineair of exponentieel?", [(soort, 14), (factor, 6)])]
    return unit("exponentiele-groei", "B", "Exponentiële groei en afname", "Exponentiële groei",
                "Exponentiële groei en afname: rekenen met een groeifactor per tijdseenheid, groeifactor bij een percentage, rente op rente, halveringstijd en lineaire en exponentiële groei onderscheiden.",
                "Gratis wiskundewerkbladen klas 3: exponentiële groei. Groeifactor, rente op rente en halveringstijd, 100 opgaven met uitleg en antwoorden.",
                "Elke stap keer dezelfde factor", "Na t stappen: begin × groeifactor tot de macht t.", sets,
                ["Bij exponentiële groei gaat de hoeveelheid elke tijdseenheid keer hetzelfde getal: de groeifactor.",
                 "Hoeveelheid na t stappen = begin × groeifactor<sup>t</sup>.",
                 "Is de groeifactor kleiner dan 1, dan neemt de hoeveelheid af. Bij halveren is de groeifactor 0,5."],
                [("€ 1000 met 5% rente, 3 jaar", ["1000 × 1,05³."], "€ 1157,63"),
                 ("400 mg, halveringstijd 2 dagen, na 6 dagen", ["3 keer halveren.", "400 : 8."], "50 mg")],
                [["5% rente per jaar is na 3 jaar 15%", "Rente op rente: 1,05³ = 1,1576, dus 15,76%"], ["Groeifactor bij 20% afname is 0,2", "100% − 20% = 80%: groeifactor 0,8"]],
                [("Wat is het verschil tussen lineair en exponentieel?", "Lineair komt er elke stap hetzelfde bij. Exponentieel gaat het elke stap keer hetzelfde, zodat het steeds sneller groeit."),
                 ("Waar kom je exponentiële groei tegen?", "Bij rente op een spaarrekening, groei van bacteriën, verspreiding van een virus en radioactief verval.")])


# ============================================================ 11. Kwartielen en boxplots
def boxplot(lv):
    def kw(xs):
        s = sorted(xs)
        n = len(s)
        def med(a):
            m = len(a)
            return F(a[m // 2]) if m % 2 else F(a[m // 2 - 1] + a[m // 2], 2)
        lo = s[:n // 2]
        hi = s[(n + 1) // 2:]
        return med(lo), med(s), med(hi)

    def lijst():
        n = ch([7, 8, 9, 10, 11, 12])
        return sorted(sample(range(1, 80), n)), n

    def med():
        xs, n = lijst()
        q1, m, q3 = kw(xs)
        V.R.shuffle(xs)
        return mq("Wat is de mediaan van: %s?" % ", ".join(map(str, xs)), float(m), [float(q1), float(q3), sum(xs) / n], "Zet op volgorde en neem het midden: <b>%s</b>." % dd(float(m)),
                  fmt=lambda x: dd(round(x, 2)))

    def q1():
        xs, n = lijst()
        a, m, b = kw(xs)
        s = ", ".join(map(str, xs))
        if ch([0, 1]):
            return mq("De getallen staan op volgorde: %s. Wat is het eerste kwartiel Q₁?" % s, float(a), [float(m), float(b), xs[0]],
                      "Q₁ is de mediaan van de onderste helft: <b>%s</b>." % dd(float(a)), fmt=lambda x: dd(round(x, 2)))
        return mq("De getallen staan op volgorde: %s. Wat is het derde kwartiel Q₃?" % s, float(b), [float(m), float(a), xs[-1]],
                  "Q₃ is de mediaan van de bovenste helft: <b>%s</b>." % dd(float(b)), fmt=lambda x: dd(round(x, 2)))

    def iqr():
        xs, n = lijst()
        a, m, b = kw(xs)
        return mq("De getallen staan op volgorde: %s. Wat is de kwartielafstand Q₃ − Q₁?" % ", ".join(map(str, xs)), float(b - a), [xs[-1] - xs[0], float(b), float(m - a)],
                  "Q₁ = %s en Q₃ = %s: %s − %s = <b>%s</b>." % (dd(float(a)), dd(float(b)), dd(float(b)), dd(float(a)), dd(float(b - a))), fmt=lambda x: dd(round(x, 2)))

    def lees():
        mn, a, m, b, mx = sorted(sample(range(5, 95, 5), 5))
        what = ch([("de mediaan", m), ("het eerste kwartiel", a), ("het derde kwartiel", b), ("de spreidingsbreedte", mx - mn), ("de kwartielafstand", b - a)])
        return mq("Bij een boxplot is het minimum %d, Q₁ = %d, de mediaan %d, Q₃ = %d en het maximum %d. Wat is %s?" % (mn, a, m, b, mx, what[0]), what[1],
                  [m if what[1] != m else a, b - a if what[1] != b - a else mx - mn, mx - mn if what[1] != mx - mn else m],
                  "%s is <b>%d</b>." % (what[0][0].upper() + what[0][1:], what[1]))

    def procent():
        rows = [("onder Q₁", 25), ("boven de mediaan", 50), ("tussen Q₁ en Q₃", 50), ("onder Q₃", 75), ("boven Q₁", 75), ("boven Q₃", 25), ("tussen de mediaan en Q₃", 25), ("onder de mediaan", 50)]
        a, p = ch(rows)
        n = ch([40, 80, 120, 200, 400, 60, 100, 240])
        return mq("Een boxplot hoort bij %d leerlingen. Ongeveer hoeveel leerlingen zitten %s?" % (n, a), n * p // 100, [n * (100 - p) // 100 if p != 50 else n // 4, n // 2 if p != 50 else n * 3 // 4, p],
                  "%s zit ongeveer %d%%: %d%% van %d = <b>%d</b>." % (a[0].upper() + a[1:], p, p, n, n * p // 100))

    sets = [("Mediaan", [(med, 20)]), ("Kwartielen", [(q1, 20)]), ("Kwartielafstand", [(iqr, 20)]),
            ("Boxplot aflezen", [(lees, 20)]), ("Hoeveel procent?", [(procent, 14), (lees, 6)])]
    return unit("kwartielen-en-boxplots", "D", "Kwartielen en boxplots", "Kwartielen en boxplots",
                "Gegevens samenvatten met mediaan, eerste en derde kwartiel, kwartielafstand en spreidingsbreedte, een boxplot aflezen en weten welk deel van de gegevens waar ligt.",
                "Gratis wiskundewerkbladen klas 3: kwartielen en boxplots. Mediaan, Q₁, Q₃ en kwartielafstand, 100 opgaven met uitleg en antwoorden.",
                "Vier delen van elk 25%", "Q₁ is de mediaan van de onderste helft, Q₃ van de bovenste.", sets,
                ["Zet de getallen op volgorde. De mediaan verdeelt ze in twee helften.",
                 "Q₁ is de mediaan van de onderste helft, Q₃ de mediaan van de bovenste helft. Bij een oneven aantal tel je de mediaan zelf niet mee.",
                 "Een boxplot toont minimum, Q₁, mediaan, Q₃ en maximum. In elk van de vier delen zit ongeveer 25% van de gegevens."],
                [("2, 4, 5, 7, 8, 10, 12, 15", ["Mediaan: (7 + 8) : 2 = 7,5.", "Q₁ = (4 + 5) : 2 = 4,5.", "Q₃ = (10 + 12) : 2 = 11."], "7,5; 4,5 en 11"),
                 ("Kwartielafstand bij Q₁ = 12 en Q₃ = 30", ["30 − 12."], "18")],
                [["Kwartielafstand = maximum − minimum", "Dat is de spreidingsbreedte; kwartielafstand = Q₃ − Q₁"], ["Een lange box betekent veel gegevens", "In elke box-helft zit evenveel; lang betekent meer spreiding"]],
                [("Waarom gebruik je een boxplot?", "Je ziet in één oogopslag waar het midden ligt en hoe de gegevens gespreid zijn. Handig om twee groepen te vergelijken."),
                 ("Wat zegt een kleine kwartielafstand?", "De middelste helft van de gegevens ligt dicht bij elkaar: weinig spreiding.")])


UNITS = [wetnot, merkwaardig, ontbinden, kwadvgl, parabolen, stelsels, ongelijk, gonio, gelijkvormig, exponentieel, boxplot]
