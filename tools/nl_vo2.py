# -*- coding: utf-8 -*-
"""Nederland / wiskunde klas 2: machten en wortels, letterrekenen, lineaire vergelijkingen, lineaire verbanden, Pythagoras,
cirkels, kansen, procentuele verandering, inhoud van prisma en cilinder, evenredigheid."""
from fractions import Fraction as F
import math
import nl_voc as V
from nl_voc import ri, ch, nz, unit, sn, sf, par, dd, mq, mcq, num, MIN, kosy, lin, expr, eq, rdriehoek


def sample(xs, k):
    return V.R.sample(list(xs), k)


def cm(x, u="cm"):
    return dd(x) + " " + u


# ============================================================ 1. Machten en wortels
def machten(lv):
    def macht():
        a, n = ri(2, 12), ri(2, 5)
        if a ** n > 100000:
            return None
        return mq("Bereken: %d<sup>%d</sup>" % (a, n), a ** n, [a * n, a ** (n - 1), n ** a if n ** a < 100000 else a ** n + a],
                  "%s = <b>%s</b>." % (" × ".join([str(a)] * n), num(a ** n)))

    def neg():
        a, n = ri(2, 9), ri(2, 4)
        if (-a) ** n > 10000 or (-a) ** n < -10000:
            return None
        if ch([0, 1]):
            v = (-a) ** n
            return mq("Bereken: (−%d)<sup>%d</sup>" % (a, n), v, [-v, a * n, -a * n],
                      "%s = <b>%s</b>. %s" % (" × ".join(["(−%d)" % a] * n), sn(v), "Even exponent: plus." if n % 2 == 0 else "Oneven exponent: min."))
        v = -(a ** 2)
        return mq("Bereken: −%d²" % a, v, [a * a, -2 * a, 2 * a], "Het kwadraat hoort alleen bij %d: −(%d × %d) = <b>%s</b>." % (a, a, a, sn(v)))

    def wortel():
        a = ri(2, 20)
        r = ch([0, 1, 2])
        if r == 0:
            return mq("Bereken: √%d" % (a * a), a, [a * a // 2, a + 1, 2 * a], "%d × %d = %d, dus √%d = <b>%d</b>." % (a, a, a * a, a * a, a))
        if r == 1:
            b = ri(2, 12)
            return mq("Bereken: √%d + √%d" % (a * a, b * b), a + b, [int(math.isqrt(a * a + b * b)) if math.isqrt(a * a + b * b) ** 2 == a * a + b * b else a + b + 1, a * b, a + b - 1],
                      "√%d = %d en √%d = %d. Samen <b>%d</b>." % (a * a, a, b * b, b, a + b))
        b = ri(2, 6)
        return mq("Bereken: %d × √%d" % (b, a * a), a * b, [b + a, b * a * a, a * a], "√%d = %d. Dan %d × %d = <b>%d</b>." % (a * a, a, b, a, a * b))

    def schat():
        n = ri(5, 400)
        r = math.isqrt(n)
        if r * r == n:
            return None
        ans = "tussen %d en %d" % (r, r + 1)
        return mcq("Tussen welke twee hele getallen ligt √%d?" % n, ans, ["tussen %d en %d" % (r - 1, r), "tussen %d en %d" % (r + 1, r + 2), "tussen %d en %d" % (n // 2, n // 2 + 1)],
                   "%d² = %d en %d² = %d. %d ligt ertussen: <b>%s</b>." % (r, r * r, r + 1, (r + 1) ** 2, n, ans))

    def volg():
        a, b, c = ri(2, 5), ri(2, 9), ri(1, 9)
        if ch([0, 1]):
            v = c + b * a ** 2
            return mq("Bereken: %d + %d × %d²" % (c, b, a), v, [(c + b) * a * a, c + (b * a) ** 2, c + b * 2 * a],
                      "Eerst %d² = %d, dan × %d = %d, dan + %d = <b>%d</b>." % (a, a * a, b, b * a * a, c, v))
        v = (c + a) ** 2 - b
        return mq("Bereken: (%d + %d)² − %d" % (c, a, b), v, [c * c + a * a - b, (c + a) ** 2 + b, 2 * (c + a) - b],
                  "Eerst haakjes: %d² = %d. Dan − %d = <b>%d</b>." % (c + a, (c + a) ** 2, b, v))

    sets = [("Machten", [(macht, 20)]), ("Negatieve grondtallen", [(neg, 20)]), ("Wortels", [(wortel, 20)]),
            ("Wortels schatten", [(schat, 20)]), ("Rekenvolgorde met machten", [(volg, 20)])]
    return unit("machten-en-wortels", "G", "Machten en wortels", "Machten en wortels",
                "Rekenen met machten en wortels: machten met positieve en negatieve grondtallen, kwadraten en wortels, wortels schatten en de rekenvolgorde met machten.",
                "Gratis wiskundewerkbladen klas 2: machten en wortels. Kwadraten, (−3)², wortels schatten, 100 opgaven met uitleg en antwoorden.",
                "Een macht is herhaald vermenigvuldigen", "2⁴ = 2 × 2 × 2 × 2 = 16, en √49 = 7 want 7² = 49.", sets,
                ["Een macht is herhaald vermenigvuldigen: 3⁴ = 3 × 3 × 3 × 3 = 81. Het kleine getal is de exponent.",
                 "Let op haakjes: (−3)² = 9, maar −3² = −9. Bij −3² hoort het kwadraat alleen bij de 3.",
                 "De wortel is het omgekeerde van kwadrateren: √64 = 8, want 8² = 64."],
                [("2⁵", ["2 × 2 × 2 × 2 × 2."], "32"),
                 ("(−2)³", ["(−2) × (−2) × (−2)."], "−8"),
                 ("√50", ["7² = 49 en 8² = 64."], "tussen 7 en 8")],
                [["3⁴ = 12", "3⁴ = 3 × 3 × 3 × 3 = 81"], ["−5² = 25", "−5² = −25; (−5)² = 25"], ["√9 + √16 = √25", "√9 + √16 = 3 + 4 = 7"]],
                [("Wat is het verschil tussen een kwadraat en een wortel?", "Kwadrateren is een getal met zichzelf vermenigvuldigen. Worteltrekken gaat terug: welk getal geeft dit kwadraat?"),
                 ("Bestaat de wortel van een negatief getal?", "Niet bij de gewone getallen, want elk getal in het kwadraat is 0 of positief. Daarom bestaat √−9 in klas 2 niet.")])


# ============================================================ 2. Letterrekenen
LET = ["a", "b", "x", "p", "t"]


def letters(lv):
    def samen():
        v = ch(LET)
        a, b, c = nz(-9, 9), nz(-9, 9), nz(-9, 9)
        if a + b + c == 0:
            return None
        s = expr([(a, v), (b, v), (c, v)]).replace(" + −", " − ")
        return mq("Herleid: %s" % s, a + b + c, [a - b + c, abs(a) + abs(b) + abs(c), a * b * c if abs(a * b * c) < 200 else a + b], "Tel de getallen voor de %s op: <b>%s</b>." % (v, expr([(a + b + c, v)])),
                  fmt=lambda k: expr([(k, v)]))

    def twee():
        a, b, c, d = nz(-9, 9), nz(-9, 9), nz(-9, 9), nz(-9, 9)
        x, y = sample(LET, 2)
        s = "%s%s%s%s" % (expr([(a, x)]), V.term(b, y, False), V.term(c, x, False), V.term(d, y, False))
        good = expr([(a + c, x), (b + d, y)])
        return mcq("Herleid: %s" % s, good, [expr([(a + c, x), (b - d, y)]), expr([(a + b, x), (c + d, y)]), expr([(a + b + c + d, x + y)]), expr([(a - c, x), (b + d, y)])],
                   "Neem de %s-termen en de %s-termen apart samen: <b>%s</b>." % (x, y, good))

    def keer():
        a, b = nz(-9, 9), nz(-9, 9)
        x, y = sample(LET, 2)
        if ch([0, 1]):
            good = expr([(a * b, x + y)])
            return mcq("Herleid: %s · %s" % (expr([(a, x)]), expr([(b, y)])), good, [expr([(a + b, x + y)]), expr([(a * b, x)]) + V.term(1, y, False), expr([(a * b, x + "²")])],
                       "Getallen keer elkaar en letters achter elkaar: <b>%s</b>." % good)
        good = expr([(a * b, x + "²")])
        return mcq("Herleid: %s · %s" % (expr([(a, x)]), expr([(b, x)])), good, [expr([(a * b, x)]), expr([(a + b, x + "²")]), expr([(a * b, "2" + x)])],
                   "%s · %s = %s · %s = <b>%s</b>." % (x, x, sn(a * b), x + "²", good))

    def haakjes():
        k, a, b = nz(-9, 9), nz(-6, 6), nz(-12, 12)
        x = ch(LET)
        good = expr([(k * a, x), (k * b, "")])
        inner = expr([(a, x), (b, "")])
        return mcq("Werk de haakjes weg: %s(%s)" % (sn(k) if k not in (1, -1) else ("" if k == 1 else MIN), inner), good,
                   [expr([(k * a, x), (b, "")]), expr([(k * a, x), (-k * b, "")]), expr([(k + a, x), (k + b, "")])],
                   "Vermenigvuldig %s met elk deel tussen de haakjes: <b>%s</b>." % (sn(k), good))

    def invul():
        a, b = nz(-8, 8), nz(-15, 15)
        x = ch(LET)
        w = nz(-6, 6)
        v = a * w + b
        return mq("Bereken %s als %s = %s." % (expr([(a, x), (b, "")]), x, sn(w)), v, [a + w + b, -a * w + b, a * w - b],
                  "%s · %s %s = <b>%s</b>." % (sn(a), par(w), ("+ %s" % sn(b)) if b > 0 else "− %s" % sn(-b), sn(v)))

    sets = [("Gelijksoortige termen", [(samen, 20)]), ("Twee letters", [(twee, 20)]), ("Vermenigvuldigen", [(keer, 20)]),
            ("Haakjes wegwerken", [(haakjes, 20)]), ("Invullen", [(invul, 20)])]
    return unit("letterrekenen", "A", "Letterrekenen: herleiden en haakjes wegwerken", "Letterrekenen",
                "Rekenen met letters: gelijksoortige termen samennemen, termen vermenigvuldigen, haakjes wegwerken en een getal invullen in een uitdrukking.",
                "Gratis wiskundewerkbladen klas 2: letterrekenen. Herleiden, haakjes wegwerken en invullen, 100 opgaven met uitleg en antwoorden.",
                "Alleen gelijksoortige termen samennemen", "3a + 5a = 8a, maar 3a + 5b blijft 3a + 5b.", sets,
                ["Gelijksoortige termen hebben dezelfde letter: 4x en −2x. Die kun je samennemen: 4x − 2x = 2x.",
                 "Bij vermenigvuldigen vermenigvuldig je de getallen en zet je de letters achter elkaar: 3a · 2b = 6ab, en x · x = x².",
                 "Haakjes wegwerken: vermenigvuldig het getal voor de haakjes met elk deel. 3(x + 4) = 3x + 12."],
                [("5a − 2b + 3a + 6b", ["a-termen: 5a + 3a = 8a.", "b-termen: −2b + 6b = 4b."], "8a + 4b"),
                 ("−2(x − 5)", ["−2 · x = −2x.", "−2 · −5 = 10."], "−2x + 10")],
                [["3a + 4b = 7ab", "3a en 4b zijn niet gelijksoortig: 3a + 4b blijft staan"], ["3(x + 4) = 3x + 4", "Ook de 4 keer 3: 3x + 12"], ["x · x = 2x", "x · x = x²"]],
                [("Waarom rekenen met letters?", "Een letter staat voor een getal dat je (nog) niet weet of dat kan veranderen. Zo kun je een regel opschrijven die voor alle getallen geldt."),
                 ("Wat is herleiden?", "Een uitdrukking zo kort mogelijk opschrijven, zonder dat de waarde verandert.")])


# ============================================================ 3. Lineaire vergelijkingen
def vergelijkingen(lv):
    def een():
        a = nz(-9, 9)
        x = nz(-12, 12)
        b = ri(-20, 20)
        c = a * x + b
        if a == 1:
            return None
        return mq("Los op: %s = %s" % (lin(a, b), sn(c)), x, [F(c + b, a), F(c, a) - b, c - b], "%s = %s, dus x = %s : %s = <b>%s</b>." % (lin(a, 0), sn(c - b), sn(c - b), par(a), sn(x)),
                  fmt=lambda v: "x = " + sn(v))

    def beide():
        a, c = nz(-9, 9), nz(-9, 9)
        if a == c:
            return None
        x = nz(-10, 10)
        b = ri(-15, 15)
        d = a * x + b - c * x
        return mq("Los op: %s = %s" % (lin(a, b), lin(c, d)), x, [F(d - b, a + c) if a + c else x + 1, F(d + b, a - c), -x],
                  "Breng de x-en naar links en de getallen naar rechts: %s = %s, dus x = <b>%s</b>." % (lin(a - c, 0), sn(d - b), sn(x)), fmt=lambda v: "x = " + sn(v))

    def haak():
        k = nz(-6, 6)
        if k in (1, -1):
            return None
        a = nz(-5, 5)
        x = nz(-8, 8)
        b = ri(-9, 9)
        c = k * (a * x + b)
        return mq("Los op: %s(%s) = %s" % (sn(k), lin(a, b), sn(c)), x, [F(c - b, k * a) if (c - b) % (k * a) == 0 else x + 2, F(c, a) - b, -x],
                  "Haakjes weg: %s = %s. Dan x = <b>%s</b>." % (lin(k * a, k * b), sn(c), sn(x)), fmt=lambda v: "x = " + sn(v))

    def balans():
        x = ri(2, 15)
        a = ri(2, 6)
        b = ri(1, 20)
        return mq("Op een balans liggen links %d zakjes knikkers en %d losse knikkers. Rechts liggen %d losse knikkers. De balans is in evenwicht. Hoeveel knikkers zitten er in één zakje?" % (a, b, a * x + b),
                  x, [a * x, x + b, F(a * x + b, a)], "%d zakjes = %d − %d = %d knikkers. Eén zakje: %d : %d = <b>%d</b>." % (a, a * x + b, b, a * x, a * x, a, x))

    def verhaal():
        x = ri(3, 40)
        a = ri(2, 9)
        b = ri(5, 60)
        n = ch(["Noor", "Daan", "Sem", "Tess"])
        return mq("%s denkt aan een getal. Ze vermenigvuldigt het met %d en telt er %d bij op. Ze krijgt %d. Aan welk getal dacht ze?" % (n, a, b, a * x + b),
                  x, [a * x + b - a, (a * x + b) // a, x + b], "%dx + %d = %d, dus %dx = %d en x = <b>%d</b>." % (a, b, a * x + b, a, a * x, x))

    sets = [("Vergelijkingen in één stap", [(een, 20)]), ("x aan beide kanten", [(beide, 20)]), ("Met haakjes", [(haak, 20)]),
            ("De balansmethode", [(balans, 20)]), ("Puzzels met getallen", [(verhaal, 20)])]
    return unit("lineaire-vergelijkingen", "A", "Lineaire vergelijkingen oplossen", "Lineaire vergelijkingen",
                "Lineaire vergelijkingen oplossen met de balansmethode: ax + b = c, x aan beide kanten, met haakjes, en vergelijkingen opstellen bij een getallenpuzzel.",
                "Gratis wiskundewerkbladen klas 2: lineaire vergelijkingen oplossen. Balansmethode, x aan beide kanten en haakjes, 100 opgaven met antwoorden.",
                "Links en rechts hetzelfde doen", "Wat je links doet, doe je ook rechts. Zo blijft het in evenwicht.", sets,
                ["Een vergelijking is een balans in evenwicht. Doe links en rechts steeds hetzelfde.",
                 "Breng eerst alle termen met x naar één kant en de getallen naar de andere kant.",
                 "Deel tot slot door het getal voor de x. Controleer je antwoord door het in te vullen."],
                [("3x + 7 = 22", ["3x = 15.", "x = 5."], "x = 5"),
                 ("5x − 4 = 2x + 11", ["3x − 4 = 11.", "3x = 15.", "x = 5."], "x = 5")],
                [["3x = 12, dus x = 12 − 3", "Delen: x = 12 : 3 = 4"], ["Bij overbrengen het teken niet omdraaien", "Trek aan beide kanten hetzelfde af: +7 wordt −7 aan de andere kant"],
                 ["−2x = 8, dus x = 4", "Deel door −2: x = −4"]],
                [("Hoe controleer je een oplossing?", "Vul het getal in voor x. Komt er links en rechts hetzelfde uit? Dan klopt het."),
                 ("Wat is een lineaire vergelijking?", "Een vergelijking waarin x niet in het kwadraat staat, zoals 4x − 3 = 9. De grafiek van zo’n verband is een rechte lijn.")])


# ============================================================ 4. Lineaire verbanden
def verbanden(lv):
    def rc():
        a, b = nz(-5, 5), ri(-8, 8)
        x1 = ri(-4, 2)
        x2 = x1 + ri(1, 4)
        y1, y2 = a * x1 + b, a * x2 + b
        return mq("Een lijn gaat door (%s, %s) en (%s, %s). Wat is de richtingscoëfficiënt?" % (sn(x1), sn(y1), sn(x2), sn(y2)), a,
                  [F(x2 - x1, y2 - y1), y2 - y1, -a], "rc = (%s − %s) : (%s − %s) = %s : %d = <b>%s</b>." % (sn(y2), par(y1), sn(x2), par(x1), sn(y2 - y1), x2 - x1, sn(a)))

    def start():
        a, b = nz(-6, 6), ri(-10, 10)
        r = ch([0, 1])
        if r:
            return mcq("Bij de formule %s: wat is de richtingscoëfficiënt en wat is het startgetal?" % eq(a, b), "rc = %s, startgetal = %s" % (sn(a), sn(b)),
                       ["rc = %s, startgetal = %s" % (sn(b), sn(a)), "rc = %s, startgetal = %s" % (sn(a), sn(-b)), "rc = %s, startgetal = %s" % (sn(-a), sn(b))],
                       "In y = ax + b is a de richtingscoëfficiënt en b het startgetal: <b>rc = %s, startgetal = %s</b>." % (sn(a), sn(b)))
        x = nz(-6, 6)
        return mq("Gegeven %s. Bereken y als x = %s." % (eq(a, b), sn(x)), a * x + b, [a + x + b, -a * x + b, a * x - b], "y = %s · %s + %s = <b>%s</b>." % (sn(a), par(x), par(b), sn(a * x + b)))

    def tabel():
        a, b = nz(-6, 6), ri(-10, 10)
        xs = [0, 1, 2, 3]
        good = eq(a, b)
        return mcq("Welke formule hoort bij de tabel x = 0, 1, 2, 3 en y = %s?" % ", ".join(sn(a * x + b) for x in xs), good,
                   [eq(b, a) if b else eq(a, a), eq(a, a + b), eq(-a, b), eq(a, -b) if b else eq(a, 1)], "Startgetal %s (bij x = 0), elke stap %s: <b>%s</b>." % (sn(b), sn(a), good))

    def grafiek():
        a = ch([1, 2, 3, -1, -2, F(1, 2), F(-1, 2)])
        b = ri(-3, 3)
        good = eq(a, b)
        g = kosy(lines=[(a, b, V.BLUE, "")], lo=-6, hi=6, label="grafiek van een lijn")
        wrong = [eq(-a, b), eq(a, -b) if b else eq(a, 2), eq(1 / F(a), b) if a not in (1, -1) else eq(a, b + 1), eq(b if b else 3, a)]
        return mcq("Welke formule hoort bij de lijn?" + g, good, wrong,
                   "De lijn snijdt de y-as bij %s en gaat per stap naar rechts %s %s: <b>%s</b>." % (sn(b), sn(abs(F(a))), "omhoog" if a > 0 else "omlaag", good))

    def snijpunt():
        a, b = nz(-5, 5), nz(-12, 12)
        if b % a:
            return None
        x0 = F(-b, a)
        if ch([0, 1]):
            return mcq("Waar snijdt de lijn %s de y-as?" % eq(a, b), "(0, %s)" % sn(b), ["(%s, 0)" % sn(b), "(0, %s)" % sn(a), "(%s, 0)" % sn(x0)],
                       "Bij de y-as is x = 0, dus y = %s: <b>(0, %s)</b>." % (sn(b), sn(b)))
        return mcq("Waar snijdt de lijn %s de x-as?" % eq(a, b), "(%s, 0)" % sn(x0), ["(0, %s)" % sn(b), "(%s, 0)" % sn(-x0) if x0 else "(1, 0)", "(%s, 0)" % sn(b)],
                   "Bij de x-as is y = 0: %s = 0, dus x = <b>%s</b>." % (lin(a, b), sn(x0)))

    sets = [("Richtingscoëfficiënt", [(rc, 20)]), ("Startgetal en invullen", [(start, 20)]), ("Formule bij een tabel", [(tabel, 20)]),
            ("Formule bij een grafiek", [(grafiek, 20)]), ("Snijpunten met de assen", [(snijpunt, 20)])]
    return unit("lineaire-verbanden", "B", "Lineaire verbanden: y = ax + b", "Lineaire verbanden",
                "Lineaire verbanden met formules van de vorm y = ax + b: richtingscoëfficiënt en startgetal, formule bij een tabel of grafiek en snijpunten met de assen.",
                "Gratis wiskundewerkbladen klas 2: lineaire verbanden. Richtingscoëfficiënt, startgetal en grafieken, 100 opgaven met uitleg en antwoorden.",
                "y = ax + b: a is de helling, b het begin", "Het startgetal b lees je af op de y-as.", sets,
                ["Bij een lineair verband hoort een rechte lijn en een formule y = ax + b.",
                 "a is de richtingscoëfficiënt: hoeveel y verandert als x 1 groter wordt. b is het startgetal: de y bij x = 0.",
                 "rc uit twee punten: (verschil in y) : (verschil in x)."],
                [("Lijn door (1, 5) en (3, 11)", ["Verschil y: 6, verschil x: 2.", "rc = 3."], "rc = 3"),
                 ("y = −2x + 6, snijpunt x-as", ["−2x + 6 = 0.", "x = 3."], "(3, 0)")],
                [["rc = (verschil x) : (verschil y)", "rc = (verschil y) : (verschil x)"], ["Startgetal is de eerste y in de tabel", "Het startgetal hoort bij x = 0"],
                 ["Een dalende lijn heeft een positieve rc", "Bij een dalende lijn is a negatief"]],
                [("Wat betekent de richtingscoëfficiënt in het echt?", "Hoeveel er per stap bij komt: per kilometer, per uur of per stuk. Bij een taxi is dat de prijs per kilometer."),
                 ("Hoe teken je de lijn bij y = 2x − 1?", "Begin bij (0, −1) op de y-as. Ga 1 naar rechts en 2 omhoog, zet een punt, en trek de lijn.")])


# ============================================================ 5. Stelling van Pythagoras
TRIPELS = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20), (15, 20, 25), (20, 21, 29), (9, 40, 41), (10, 24, 26), (12, 35, 37)]


def pythagoras(lv):
    def schuin():
        a, b, c = ch(TRIPELS)
        k = ch([1, 1, 2, 3])
        a, b, c = a * k, b * k, c * k
        if c > 80:
            return None
        g = rdriehoek("%d cm" % a, "%d cm" % b, "?", w=b, h=a, label="rechthoekige driehoek met rechthoekszijden %d en %d" % (a, b))
        return mq("Bereken de schuine zijde." + g, c, [a + b, a * a + b * b, math.isqrt(abs(b * b - a * a)) if b != a else c + 1], "%d² + %d² = %d + %d = %d. √%d = <b>%d cm</b>." % (a, b, a * a, b * b, c * c, c * c, c),
                  fmt=lambda x: num(x) + " cm")

    def recht():
        a, b, c = ch(TRIPELS)
        k = ch([1, 2])
        a, b, c = a * k, b * k, c * k
        if c > 80:
            return None
        g = rdriehoek("?", "%d cm" % b, "%d cm" % c, w=b, h=a, label="rechthoekige driehoek met schuine zijde %d en zijde %d" % (c, b))
        return mq("Bereken de ontbrekende rechthoekszijde." + g, a, [c - b, math.isqrt(c * c + b * b), c + b], "%d² − %d² = %d − %d = %d. √%d = <b>%d cm</b>." % (c, b, c * c, b * b, a * a, a * a, a),
                  fmt=lambda x: num(x) + " cm")

    def decimaal():
        a, b = ri(2, 15), ri(2, 15)
        c = math.sqrt(a * a + b * b)
        if c == int(c):
            return None
        return mq("De rechthoekszijden van een driehoek zijn %d cm en %d cm. Bereken de schuine zijde. Rond af op één decimaal." % (a, b), round(c, 1), [a + b, round(math.sqrt(abs(a * a - b * b)), 1) if a != b else round(c, 1) + 1, round(c, 1) + 0.1],
                  "√(%d² + %d²) = √%d ≈ <b>%s cm</b>." % (a, b, a * a + b * b, dd(round(c, 1), 1)), fmt=lambda x: dd(x, 1) + " cm")

    def isrecht():
        if ch([0, 1]):
            a, b, c = ch(TRIPELS)
            ok = True
        else:
            a, b = ri(3, 15), ri(3, 15)
            c = math.isqrt(a * a + b * b) + ri(0, 1)
            ok = a * a + b * b == c * c
            if a > b:
                a, b = b, a
            if c <= b:
                return None
        ans = "ja, want %d² + %d² = %d²" % (a, b, c) if ok else "nee, want %d² + %d² ≠ %d²" % (a, b, c)
        return mcq("Een driehoek heeft zijden van %d cm, %d cm en %d cm. Is de driehoek rechthoekig?" % (a, b, c), ans,
                   ["nee, want %d² + %d² ≠ %d²" % (a, b, c) if ok else "ja, want %d² + %d² = %d²" % (a, b, c), "ja, want %d + %d > %d" % (a, b, c), "dat kun je niet weten zonder tekening"],
                   "%d + %d = %d en %d² = %d: <b>%s</b>." % (a * a, b * b, a * a + b * b, c, c * c, ans))

    def ladder():
        a, b, c = ch(TRIPELS[:9])
        k = ch([F(1, 10), F(1, 5), F(1, 2)])
        A, B, C = a * k, b * k, c * k
        if ch([0, 1]):
            return mq("Een ladder van %s m staat tegen een muur. De voet staat %s m van de muur. Hoe hoog komt de ladder?" % (dd(float(C)), dd(float(A))), float(B),
                      [float(C - A), float(C + A), float(A * A + C * C)], "%s² − %s² = %s. √%s = <b>%s m</b>." % (dd(float(C)), dd(float(A)), dd(float(B * B)), dd(float(B * B)), dd(float(B))),
                      fmt=lambda x: dd(x) + " m")
        return mq("Een rechthoekig grasveld is %s m bij %s m. Hoe lang is het pad schuin over het veld?" % (dd(float(A * 10)), dd(float(B * 10))), float(C * 10),
                  [float((A + B) * 10), float(C * 10 + 1), float(A * B * 100)], "√(%s² + %s²) = <b>%s m</b>." % (dd(float(A * 10)), dd(float(B * 10)), dd(float(C * 10))),
                  fmt=lambda x: dd(x) + " m")

    sets = [("Schuine zijde berekenen", [(schuin, 14), (decimaal, 6)]), ("Rechthoekszijde berekenen", [(recht, 13), (decimaal, 7)]), ("Afronden", [(decimaal, 20)]),
            ("Is de driehoek rechthoekig?", [(isrecht, 20)]), ("Toepassingen", [(ladder, 14), (isrecht, 6)])]
    return unit("stelling-van-pythagoras", "M", "De stelling van Pythagoras", "Stelling van Pythagoras",
                "De stelling van Pythagoras gebruiken: de schuine zijde en een rechthoekszijde berekenen, afronden, nagaan of een driehoek rechthoekig is en toepassingen.",
                "Gratis wiskundewerkbladen klas 2: de stelling van Pythagoras. Schuine zijde, rechthoekszijde en toepassingen, 100 opgaven met uitleg en antwoorden.",
                "a² + b² = c²", "c is de schuine zijde: de zijde tegenover de rechte hoek.", sets,
                ["In een rechthoekige driehoek geldt: a² + b² = c². De schuine zijde c ligt tegenover de rechte hoek en is de langste zijde.",
                 "Schuine zijde zoeken: tel de kwadraten op en neem de wortel.",
                 "Rechthoekszijde zoeken: kwadraat van de schuine zijde min het kwadraat van de andere zijde, dan de wortel."],
                [("Rechthoekszijden 6 en 8", ["36 + 64 = 100.", "√100 = 10."], "10"),
                 ("Schuine zijde 13, zijde 5", ["169 − 25 = 144.", "√144 = 12."], "12")],
                [["3 + 4 = 5 dus de schuine zijde is 7", "Kwadrateer eerst: 9 + 16 = 25, √25 = 5"], ["Bij een rechthoekszijde de kwadraten optellen", "Bij een rechthoekszijde: aftrekken"],
                 ["De wortel vergeten", "c² = 25 betekent c = 5"]],
                [("Werkt Pythagoras in elke driehoek?", "Nee, alleen in een rechthoekige driehoek. Je kunt de stelling wel gebruiken om te controleren of een driehoek rechthoekig is."),
                 ("Wat is een Pythagoreïsch drietal?", "Drie hele getallen die passen in a² + b² = c², zoals 3, 4, 5 en 5, 12, 13. Bouwers gebruikten touwen met 3, 4 en 5 knopen om een rechte hoek te maken.")])


# ============================================================ 6. Cirkels
def cirkels(lv):
    def omtrek():
        r = ri(2, 40)
        d = ch([0, 1])
        if d:
            return mq("Een cirkel heeft een diameter van %d cm. Bereken de omtrek. Gebruik π ≈ 3,14 en rond af op één decimaal." % (2 * r), round(3.14 * 2 * r, 1),
                      [round(3.14 * r, 1), round(3.14 * r * r, 1), round(3.14 * 4 * r, 1)], "Omtrek = π × d = 3,14 × %d = <b>%s cm</b>." % (2 * r, dd(round(3.14 * 2 * r, 1), 1)),
                      fmt=lambda x: dd(x, 1) + " cm")
        return mq("Een cirkel heeft een straal van %d cm. Bereken de omtrek. Gebruik π ≈ 3,14 en rond af op één decimaal." % r, round(3.14 * 2 * r, 1),
                  [round(3.14 * r, 1), round(3.14 * r * r, 1), round(2 * r + 3.14, 1)], "Omtrek = 2 × π × r = 2 × 3,14 × %d = <b>%s cm</b>." % (r, dd(round(6.28 * r, 1), 1)),
                  fmt=lambda x: dd(x, 1) + " cm")

    def opp():
        r = ri(2, 30)
        if ch([0, 1]):
            return mq("Een cirkel heeft een straal van %d cm. Bereken de oppervlakte. Gebruik π ≈ 3,14 en rond af op één decimaal." % r, round(3.14 * r * r, 1),
                      [round(3.14 * 2 * r, 1), round(3.14 * 4 * r * r, 1), round(3.14 * r, 1)], "Oppervlakte = π × r² = 3,14 × %d = <b>%s cm²</b>." % (r * r, dd(round(3.14 * r * r, 1), 1)),
                      fmt=lambda x: dd(x, 1) + " cm²")
        return mq("Een cirkel heeft een diameter van %d cm. Bereken de oppervlakte. Gebruik π ≈ 3,14 en rond af op één decimaal." % (2 * r), round(3.14 * r * r, 1),
                  [round(3.14 * 4 * r * r, 1), round(3.14 * 2 * r, 1), round(3.14 * r * r * 2, 1)], "De straal is %d cm. π × r² = 3,14 × %d = <b>%s cm²</b>." % (r, r * r, dd(round(3.14 * r * r, 1), 1)),
                  fmt=lambda x: dd(x, 1) + " cm²")

    def terug():
        d = ri(3, 60)
        o = round(3.14 * d, 2)
        return mq("De omtrek van een cirkel is %s cm. Hoe groot is de diameter? Gebruik π ≈ 3,14." % dd(o, 2) if o != round(o, 1) else
                  "De omtrek van een cirkel is %s cm. Hoe groot is de diameter? Gebruik π ≈ 3,14." % dd(o, 1), d, [d / 2, round(o - 3.14, 1), d * 2],
                  "Diameter = omtrek : π = %s : 3,14 = <b>%d cm</b>." % (dd(o, 2) if o != round(o, 1) else dd(o, 1), d), fmt=lambda x: dd(x) + " cm")

    def wiel():
        d = ch([50, 60, 65, 70, 40, 30, 45, 55])
        n = ch([10, 20, 50, 100, 200, 500, 1000])
        m = 3.14 * d * n / 100
        return mq("Een fietswiel heeft een diameter van %d cm. Hoeveel meter leg je af als het wiel %s keer rond gaat? Gebruik π ≈ 3,14." % (d, num(n)), round(m, 1),
                  [round(m / 2, 1), round(d * n / 100, 1), round(m * 10, 1)], "Eén rondje is 3,14 × %d = %s cm. Keer %s = %s cm = <b>%s m</b>." % (d, dd(3.14 * d), num(n), dd(round(3.14 * d * n, 1)), dd(round(m, 1))),
                  fmt=lambda x: dd(x) + " m")

    def half():
        r = ri(2, 45)
        return mq("Bereken de oppervlakte van een halve cirkel met straal %d cm. Gebruik π ≈ 3,14 en rond af op één decimaal." % r, round(3.14 * r * r / 2, 1),
                  [round(3.14 * r * r, 1), round(3.14 * r, 1), round(3.14 * r * r / 4, 1)], "π × r² : 2 = 3,14 × %d : 2 = <b>%s cm²</b>." % (r * r, dd(round(1.57 * r * r, 1), 1)),
                  fmt=lambda x: dd(x, 1) + " cm²")

    sets = [("Omtrek", [(omtrek, 20)]), ("Oppervlakte", [(opp, 20)]), ("Terugrekenen", [(terug, 20)]),
            ("Wielen en sporen", [(wiel, 20)]), ("Halve cirkels", [(half, 20)])]
    return unit("cirkels", "M", "Omtrek en oppervlakte van een cirkel", "Cirkels",
                "Omtrek en oppervlakte van een cirkel berekenen met straal en diameter, met π ≈ 3,14, terugrekenen naar de diameter en toepassingen met wielen en halve cirkels.",
                "Gratis wiskundewerkbladen klas 2: omtrek en oppervlakte van een cirkel. π, straal en diameter, 100 opgaven met uitleg en antwoorden.",
                "Omtrek = π × d, oppervlakte = π × r²", "De diameter is twee keer de straal.", sets,
                ["De straal r gaat van het middelpunt naar de rand. De diameter d is twee keer de straal.",
                 "Omtrek = π × diameter = 2 × π × straal. Oppervlakte = π × straal².",
                 "π is ongeveer 3,14. Op de rekenmachine gebruik je de π-knop."],
                [("Straal 5 cm, omtrek", ["2 × 3,14 × 5."], "31,4 cm"),
                 ("Straal 5 cm, oppervlakte", ["3,14 × 25."], "78,5 cm²")],
                [["Oppervlakte met de diameter: π × d²", "Gebruik de straal: π × r²"], ["π × r² = π × 2r", "r² is r × r, niet 2 × r"], ["Omtrek in cm²", "Omtrek is een lengte: cm"]],
                [("Waarom is π ongeveer 3,14?", "Bij elke cirkel is de omtrek ruim drie keer de diameter. Die verhouding heet π en is 3,14159…; de cijfers houden nooit op."),
                 ("Wanneer gebruik je de omtrek en wanneer de oppervlakte?", "De omtrek bij een rand, zoals een hek om een rond perk. De oppervlakte bij wat erin past, zoals gras of tegels.")])


# ============================================================ 7. Kansen
KLEUREN = ["rode", "blauwe", "groene", "gele", "witte", "zwarte"]
KL_PRED = {"rode": "rood", "blauwe": "blauw", "groene": "groen", "gele": "geel", "witte": "wit", "zwarte": "zwart"}


def kansen(lv):
    def zak():
        ks = sample(KLEUREN, 3)
        ns = [ri(1, 9) for _ in ks]
        i = ri(0, 2)
        t = sum(ns)
        v = F(ns[i], t)
        return mq("In een zak zitten %d %s, %d %s en %d %s knikkers. Je pakt zonder te kijken één knikker. Hoe groot is de kans op een %s knikker?" % (ns[0], ks[0], ns[1], ks[1], ns[2], ks[2], ks[i]),
                  v, [F(ns[i], t - ns[i]) if t - ns[i] else v + F(1, t), F(1, 3), F(ns[i], 10) if ns[i] < 10 else v / 2], "%d van de %d knikkers zijn %s: <b>%s</b>." % (ns[i], t, KL_PRED[ks[i]], sf(v)))

    def dob():
        rows = [("een 6", 1), ("een even getal", 3), ("meer dan 4", 2), ("minder dan 3", 2), ("een 1 of een 2", 2), ("een getal kleiner dan 7", 6), ("een 7", 0),
                ("een oneven getal", 3), ("een veelvoud van 3", 2), ("minstens 2", 5), ("een priemgetal", 3), ("hoogstens 4", 4)]
        a, n = ch(rows)
        v = F(n, 6)
        return mq("Je gooit met een gewone dobbelsteen. Hoe groot is de kans op %s?" % a, v, [F(1, 6) if n != 1 else F(1, 2), F(n, 12) if n else F(1, 12), F(6 - n, 6)],
                  "%d van de 6 uitkomsten zijn gunstig: <b>%s</b>." % (n, sf(v)) if n else "Een 7 kan niet: de kans is <b>0</b>.")

    def munt():
        n = ri(2, 4)
        k = ri(0, n)
        tot = 2 ** n
        g = math.comb(n, k)
        v = F(g, tot)
        word = {0: "geen enkele keer kop", 1: "precies één keer kop", 2: "precies twee keer kop", 3: "precies drie keer kop", 4: "vier keer kop"}[k]
        return mq("Je gooit %d keer met een munt. Hoe groot is de kans op %s?" % (n, word), v, [F(1, n + 1), F(k, n) if k else F(1, n), F(1, tot) if g != 1 else F(2, tot)],
                  "Er zijn %d uitkomsten, waarvan %d gunstig: <b>%s</b>." % (tot, g, sf(v)))

    def twee():
        a = ri(2, 12)
        g = 6 - abs(7 - a)
        v = F(g, 36)
        return mq("Je gooit met twee dobbelstenen en telt de ogen op. Hoe groot is de kans op %d?" % a, v, [F(1, 11), F(1, 12), F(g, 12) if g < 12 else F(1, 6)],
                  "Er zijn 36 uitkomsten. %d daarvan geven samen %d: <b>%s</b>." % (g, a, sf(v)))

    def lot():
        N = ch([10, 12, 20, 24, 30, 36, 40, 50, 60, 100])
        if ch([0, 1]):
            k = ch([2, 3, 4, 5, 6, 10])
            g = N // k
            what = "een veelvoud van %d" % k
        else:
            m = ri(2, N - 2)
            g = N - m
            what = "een nummer groter dan %d" % m
        v = F(g, N)
        return mq("In een bak zitten %d lootjes met de nummers 1 tot en met %d. Je trekt er één. Hoe groot is de kans op %s?" % (N, N, what), v, [F(1, N), F(g, N - g) if N - g else v / 2, 1 - v if 1 - v != v else F(1, 3)],
                  "%d van de %d nummers zijn gunstig: <b>%s</b>." % (g, N, sf(v)))

    def verwacht():
        p = ch([F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 6), F(2, 3), F(3, 4), F(1, 10)])
        n = ch([60, 120, 300, 600, 1200, 240, 180])
        v = p * n
        if v.denominator != 1:
            return None
        return mq("De kans op winst is %s. Je speelt %s keer. Hoe vaak verwacht je te winnen?" % (sf(p), num(n)), int(v), [n - int(v), int(v) // 2, int(v) + p.denominator],
                  "%s × %s = <b>%s</b>." % (sf(p), num(n), num(int(v))))

    sets = [("Knikkers uit een zak", [(zak, 20)]), ("De dobbelsteen", [(dob, 10), (lot, 10)]), ("Munten gooien", [(munt, 9), (verwacht, 11)]),
            ("Twee dobbelstenen", [(twee, 10), (lot, 10)]), ("Verwachting", [(verwacht, 7), (zak, 7), (lot, 6)])]
    return unit("kansen", "D", "Kansen berekenen", "Kansen",
                "Kansen berekenen als breuk: gunstige uitkomsten gedeeld door alle uitkomsten, met knikkers, dobbelstenen en munten, en het verwachte aantal keer.",
                "Gratis wiskundewerkbladen klas 2: kansen berekenen. Knikkers, dobbelstenen en munten, 100 opgaven met uitleg en antwoorden.",
                "Kans = gunstig : alle uitkomsten", "Bij een dobbelsteen is de kans op een 6 gelijk aan 1/6.", sets,
                ["Een kans reken je uit als: aantal gunstige uitkomsten gedeeld door het aantal mogelijke uitkomsten.",
                 "Een kans ligt altijd tussen 0 (kan niet) en 1 (zeker).",
                 "Bij twee dobbelstenen zijn er 6 × 6 = 36 uitkomsten. Een rooster helpt om ze te tellen."],
                [("Zak met 3 rode en 5 blauwe knikkers, kans op rood", ["3 van de 8."], "3/8"),
                 ("Kans op een even getal met een dobbelsteen", ["2, 4 en 6: 3 van de 6."], "1/2")],
                [["Kans op rood = rood : blauw", "Deel door het totaal: rood : alle knikkers"], ["Bij twee dobbelstenen zijn er 12 uitkomsten", "Er zijn 6 × 6 = 36 uitkomsten"]],
                [("Waarom komt bij 60 worpen niet precies 10 keer een 6?", "Een kans voorspelt wat er gemiddeld gebeurt. Bij weinig worpen wijkt het vaak af; bij heel veel worpen kom je steeds dichter bij 1/6."),
                 ("Wat is het verschil tussen kans en percentage?", "Hetzelfde getal, anders geschreven: een kans van 1/4 is 0,25 of 25%.")])


# ============================================================ 8. Procentuele verandering
def groeifactor(lv):
    def factor():
        p = ch([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 35, 40, 50, 60, 75])
        up = ch([0, 1])
        v = (100 + p) / 100 if up else (100 - p) / 100
        return mq("Bij welke groeifactor hoort %s van %d%%?" % ("een toename" if up else "een afname", p), v, [p / 100, (100 - p) / 100 if up else (100 + p) / 100, 1 + p / 10 if up else 1 - p / 1000],
                  "%s: %d %s %d = %d%%, dus groeifactor <b>%s</b>." % ("Toename" if up else "Afname", 100, "+" if up else "−", p, 100 + p if up else 100 - p, dd(v)), fmt=dd)

    def terugp():
        g = ch([1.02, 1.05, 1.1, 1.15, 1.2, 1.25, 1.4, 1.5, 0.95, 0.9, 0.85, 0.8, 0.75, 0.6, 0.5, 1.08, 0.97, 1.03,
                1.04, 1.06, 1.12, 1.3, 1.35, 1.6, 0.98, 0.92, 0.88, 0.7, 0.65, 0.4, 0.3, 1.75, 2.0])
        p = round(abs(g - 1) * 100)
        ans = "een %s van %d%%" % ("toename" if g > 1 else "afname", p)
        return mcq("Bij welke procentuele verandering hoort de groeifactor %s?" % dd(g), ans,
                   ["een %s van %d%%" % ("afname" if g > 1 else "toename", p), "een %s van %s%%" % ("toename" if g > 1 else "afname", dd(g * 100)), "een %s van %d%%" % ("toename" if g > 1 else "afname", round(g * 10))],
                   "%s = %s%%, dus <b>%s</b>." % (dd(g), dd(g * 100), ans))

    def nieuw():
        n = ri(2, 90) * 10
        p = ch([5, 10, 15, 20, 25, 30, 40, 12, 8])
        up = ch([0, 1])
        g = (100 + p) / 100 if up else (100 - p) / 100
        return mq("Een prijs van € %s %s met %d%%. Wat is de nieuwe prijs?" % (num(n), "stijgt" if up else "daalt", p), n * g, [n * p / 100, n + p if up else n - p, n * (2 - g)],
                  "€ %s × %s = <b>€ %s</b>." % (num(n), dd(g), dd(n * g, 2)), fmt=lambda x: "€ " + dd(x, 2))

    def oud():
        o = ri(4, 80) * 5
        p = ch([10, 20, 25, 50])
        g = (100 + p) / 100
        n = o * g
        if n != int(n):
            return None
        return mq("Na een prijsstijging van %d%% kost een fiets € %s. Wat was de oude prijs?" % (p, num(int(n))), o, [n * (100 - p) / 100, n - p, n / (1 + p)],
                  "Nieuw = oud × %s, dus oud = € %s : %s = <b>€ %s</b>." % (dd(g), num(int(n)), dd(g), num(o)), fmt=lambda x: "€ " + dd(x, 2))

    def procent():
        o = ri(4, 60) * 10
        p = ch([10, 20, 25, 30, 40, 50, 60, 75, 5, 15])
        up = ch([0, 1])
        n = o * (100 + p) // 100 if up else o * (100 - p) // 100
        if (o * p) % 100:
            return None
        return mq("Het aantal leden van een club ging van %s naar %s. Met hoeveel procent %s het aantal?" % (num(o), num(n), "steeg" if up else "daalde"), p,
                  [abs(n - o), round(100 * abs(n - o) / n), 100 - p], "Verschil %d. %d : %d = %s = <b>%d%%</b>." % (abs(n - o), abs(n - o), o, dd(abs(n - o) / o), p), fmt=lambda x: num(x) + "%")

    sets = [("Groeifactor bij een percentage", [(factor, 20)]), ("Percentage bij een groeifactor", [(terugp, 20)]), ("Nieuwe waarde", [(nieuw, 20)]),
            ("Oude waarde terugrekenen", [(oud, 20)]), ("Hoeveel procent verandering?", [(procent, 20)])]
    return unit("procentuele-verandering", "V", "Procentuele verandering en groeifactor", "Procentuele verandering",
                "Procentuele toename en afname met de groeifactor: groeifactor bij een percentage en andersom, de nieuwe waarde, de oude waarde terugrekenen en het percentage verandering.",
                "Gratis wiskundewerkbladen klas 2: procentuele verandering en groeifactor. Toename, afname en terugrekenen, 100 opgaven met uitleg en antwoorden.",
                "Nieuw = oud × groeifactor", "+15% hoort bij groeifactor 1,15 en −15% bij 0,85.", sets,
                ["Bij een toename van 15% wordt het 115% van het oude: groeifactor 1,15. Bij een afname van 15% wordt het 85%: groeifactor 0,85.",
                 "Nieuwe waarde = oude waarde × groeifactor. Oude waarde = nieuwe waarde : groeifactor.",
                 "Percentage verandering: deel het verschil door de óúde waarde."],
                [("€ 80 wordt 25% duurder", ["80 × 1,25."], "€ 100"),
                 ("Na 20% stijging € 60", ["60 : 1,2."], "€ 50")],
                [["Oude prijs = nieuwe prijs − 20%", "Deel door de groeifactor: 60 : 1,2 = 50"], ["Groeifactor bij 5% stijging is 1,5", "5% stijging hoort bij 1,05"],
                 ["Percentage verandering delen door de nieuwe waarde", "Deel door de oude waarde"]],
                [("Waarom is 20% erbij en dan 20% eraf niet hetzelfde als eerst?", "De tweede keer reken je 20% van een groter bedrag. 100 × 1,2 × 0,8 = 96: je komt lager uit."),
                 ("Waar gebruik je de groeifactor?", "Bij prijzen, rente, inflatie en groei van een bevolking. Je kunt er ook meerdere stappen achter elkaar mee doen.")])


# ============================================================ 9. Inhoud van prisma en cilinder
def prisma(lv):
    def driehoekig():
        a, h, l = ri(2, 16), ri(2, 14), ri(3, 30)
        if (a * h) % 2:
            return None
        G = a * h // 2
        return mq("Een driehoekig prisma heeft een grondvlak (driehoek) met basis %d cm en hoogte %d cm. Het prisma is %d cm lang. Wat is de inhoud?" % (a, h, l), G * l, [a * h * l, G + l, (a + h) * l],
                  "Grondvlak: ½ × %d × %d = %d cm². Inhoud: %d × %d = <b>%s cm³</b>." % (a, h, G, G, l, num(G * l)), fmt=lambda x: num(x) + " cm³")

    def cilinder():
        r, h = ri(2, 20), ri(2, 30)
        v = 3.14 * r * r * h
        return mq("Een cilinder heeft een straal van %d cm en een hoogte van %d cm. Bereken de inhoud. Gebruik π ≈ 3,14 en rond af op een heel getal." % (r, h), round(v),
                  [round(3.14 * 2 * r * h), round(3.14 * r * h), round(3.14 * 4 * r * r * h)], "π × r² × h = 3,14 × %d × %d ≈ <b>%s cm³</b>." % (r * r, h, num(round(v))), fmt=lambda x: num(x) + " cm³")

    def grond():
        G, h = ri(5, 80), ri(2, 25)
        return mq("Een prisma heeft een grondvlak van %d cm² en een hoogte van %d cm. Wat is de inhoud?" % (G, h), G * h, [G + h, G * h // 2 if G * h % 2 == 0 else G * h + h, G * h * 3],
                  "Inhoud prisma = grondvlak × hoogte = %d × %d = <b>%s cm³</b>." % (G, h, num(G * h)), fmt=lambda x: num(x) + " cm³")

    def blik():
        r = ch([3, 3.5, 4, 5, 6, 7, 8, 10])
        h = ch([8, 10, 11, 12, 15, 20, 25])
        v = 3.14 * r * r * h
        return mq("Een blik is een cilinder met een diameter van %s cm en een hoogte van %d cm. Hoeveel ml past erin? Gebruik π ≈ 3,14 en rond af op een heel getal." % (dd(2 * r), h), round(v),
                  [round(3.14 * 4 * r * r * h), round(3.14 * 2 * r * h), round(v / 10)], "Straal %s cm. 3,14 × %s × %d ≈ %s cm³ = <b>%s ml</b>." % (dd(r), dd(r * r), h, num(round(v)), num(round(v))),
                  fmt=lambda x: num(x) + " ml")

    def hoogte():
        G = ri(4, 60)
        h = ri(2, 20)
        return mq("Een prisma heeft een inhoud van %s cm³ en een grondvlak van %d cm². Hoe hoog is het prisma?" % (num(G * h), G), h, [G * h - G, G, h * 2], "%s : %d = <b>%d cm</b>." % (num(G * h), G, h),
                  fmt=lambda x: num(x) + " cm")

    sets = [("Driehoekig prisma", [(driehoekig, 20)]), ("Inhoud van een cilinder", [(cilinder, 20)]), ("Grondvlak × hoogte", [(grond, 20)]),
            ("Blikken en flessen", [(blik, 20)]), ("Hoogte terugrekenen", [(hoogte, 20)])]
    return unit("inhoud-van-prisma-en-cilinder", "M", "Inhoud van prisma en cilinder", "Prisma en cilinder",
                "De inhoud van een prisma en een cilinder berekenen met grondvlak × hoogte, ook met π ≈ 3,14, omrekenen naar ml en de hoogte terugrekenen.",
                "Gratis wiskundewerkbladen klas 2: inhoud van prisma en cilinder. Grondvlak × hoogte en π, 100 opgaven met uitleg en antwoorden.",
                "Inhoud = grondvlak × hoogte", "Bij een cilinder is het grondvlak een cirkel: π × r².", sets,
                ["Bij een prisma en een cilinder geldt: inhoud = oppervlakte grondvlak × hoogte.",
                 "Bij een driehoekig prisma is het grondvlak een driehoek: ½ × basis × hoogte van de driehoek.",
                 "Bij een cilinder is het grondvlak een cirkel: π × r². Inhoud = π × r² × h."],
                [("Cilinder r = 5 cm, h = 10 cm", ["Grondvlak 3,14 × 25 = 78,5.", "× 10."], "785 cm³"),
                 ("Driehoekig prisma, driehoek 6 bij 4, lengte 10", ["Grondvlak ½ × 6 × 4 = 12.", "× 10."], "120 cm³")],
                [["Bij een cilinder de diameter in het kwadraat", "Gebruik de straal: π × r²"], ["Driehoekig prisma: basis × hoogte × lengte", "Vergeet de ½ van de driehoek niet"]],
                [("Wat is het grondvlak?", "Het vlak waarop het prisma of de cilinder staat. Het boven- en grondvlak zijn even groot."),
                 ("Hoe reken je cm³ om naar liter?", "1000 cm³ is 1 liter. Een blik van 330 cm³ heeft dus 330 ml.")])


# ============================================================ 10. Evenredigheid
def evenredig(lv):
    def recht():
        a = ri(2, 12)
        x1, x2 = ri(2, 9), ri(10, 40)
        return mq("y is recht evenredig met x. Bij x = %d is y = %d. Wat is y bij x = %d?" % (x1, a * x1, x2), a * x2, [a * x1 + x2 - x1, x2 * x1, a * x2 // x1 if (a * x2) % x1 == 0 else a * x2 + 1],
                  "y = %d × x. Bij x = %d: y = <b>%s</b>." % (a, x2, num(a * x2)))

    def omgekeerd():
        k = ch([24, 36, 48, 60, 72, 120, 90, 144, 180, 240])
        d = [x for x in range(2, 31) if k % x == 0]
        x1, x2 = sample(d, 2)
        return mq("x en y zijn omgekeerd evenredig: x × y = constant. Bij x = %d is y = %d. Wat is y bij x = %d?" % (x1, k // x1, x2), k // x2,
                  [k // x1 * x2 // x1 if (k // x1 * x2) % x1 == 0 else k // x1 + x2, k // x1 + x2 - x1, k // x2 + 2, k // x2 * 2],
                  "x × y = %d × %d = %d. Dan y = %d : %d = <b>%d</b>." % (x1, k // x1, k, k, x2, k // x2))

    def schilders():
        p, d = ch([(2, 12), (3, 8), (4, 6), (6, 4), (2, 18), (3, 12), (4, 9), (5, 12), (6, 10), (4, 15)])
        q = ch([x for x in (2, 3, 4, 5, 6, 8, 10, 12) if (p * d) % x == 0 and x != p])
        return mq("%d schilders doen %d dagen over een klus. Hoeveel dagen doen %d schilders erover, als ze even snel werken?" % (p, d, q), p * d // q,
                  [d * q // p if (d * q) % p == 0 else d + 1, d + p - q if d + p - q > 0 else d + 2, d], "Samen %d schildersdagen. %d : %d = <b>%d dagen</b>." % (p * d, p * d, q, p * d // q),
                  fmt=lambda x: num(x) + (" dag" if x == 1 else " dagen"))

    def welk():
        r = ch([0, 1, 2])
        if r == 0:
            a = ri(2, 9)
            xs = [1, 2, 3, 4]
            t = ", ".join("(%d, %d)" % (x, a * x) for x in xs)
            ans = "recht evenredig"
        elif r == 1:
            k = ch([12, 24, 36, 60])
            xs = [x for x in (1, 2, 3, 4, 6, 12) if k % x == 0][:4]
            t = ", ".join("(%d, %d)" % (x, k // x) for x in xs)
            ans = "omgekeerd evenredig"
        else:
            a, b = ri(2, 6), ri(1, 9)
            t = ", ".join("(%d, %d)" % (x, a * x + b) for x in (1, 2, 3, 4))
            ans = "geen van beide"
        return mcq("Bij de tabel horen de paren %s. Wat voor verband is dit?" % t, ans,
                   [x for x in ["recht evenredig", "omgekeerd evenredig", "geen van beide", "kwadratisch"] if x != ans],
                   "Recht evenredig: y : x is steeds hetzelfde. Omgekeerd evenredig: x × y is steeds hetzelfde. Hier: <b>%s</b>." % ans)

    def snel():
        v1, t1 = ch([(60, 2), (80, 3), (100, 1.5), (90, 2), (120, 2), (50, 3), (40, 3), (75, 4)])
        v2 = ch([x for x in (30, 40, 50, 60, 75, 80, 90, 100, 120, 150) if x != v1 and (v1 * t1 / x * 4) == int(v1 * t1 / x * 4)])
        t2 = v1 * t1 / v2
        return mq("Met %d km per uur doe je %s uur over een rit. Hoe lang doe je erover met %d km per uur?" % (v1, dd(t1), v2), t2, [t1 * v2 / v1, t1 + abs(v1 - v2) / 10, t2 + 1, t2 * 2],
                  "De afstand is %d × %s = %s km. %s : %d = <b>%s uur</b>." % (v1, dd(t1), dd(v1 * t1), dd(v1 * t1), v2, dd(t2)), fmt=lambda x: dd(round(x, 2)) + " uur")

    sets = [("Recht evenredig", [(recht, 20)]), ("Omgekeerd evenredig", [(omgekeerd, 20)]), ("Werken en verdelen", [(schilders, 20)]),
            ("Welk verband?", [(welk, 14), (recht, 6)]), ("Snelheid en tijd", [(snel, 14), (omgekeerd, 6)])]
    return unit("evenredigheid", "V", "Recht en omgekeerd evenredig", "Evenredigheid",
                "Recht evenredige en omgekeerd evenredige verbanden herkennen en gebruiken: ontbrekende waarden berekenen, werk verdelen en snelheid en tijd.",
                "Gratis wiskundewerkbladen klas 2: recht en omgekeerd evenredig. Tabellen, verdelen en snelheid, 100 opgaven met uitleg en antwoorden.",
                "Recht: y : x vast. Omgekeerd: x × y vast", "Twee keer zoveel schilders: half zo lang werk.", sets,
                ["Recht evenredig: als x twee keer zo groot wordt, wordt y ook twee keer zo groot. y = a × x.",
                 "Omgekeerd evenredig: als x twee keer zo groot wordt, wordt y half zo groot. x × y blijft hetzelfde.",
                 "Controleer in een tabel: is y : x steeds gelijk, of x × y?"],
                [("3 schilders, 8 dagen; 6 schilders?", ["3 × 8 = 24 dagen werk.", "24 : 6."], "4 dagen"),
                 ("y recht evenredig, x = 4 → y = 10; x = 6?", ["y = 2,5x."], "15")],
                [["Meer schilders, meer dagen", "Meer schilders, minder dagen: omgekeerd evenredig"], ["Elk stijgend verband is recht evenredig", "Alleen als y : x vast is en de grafiek door (0, 0) gaat"]],
                [("Hoe zie je recht evenredig in een grafiek?", "Een rechte lijn door de oorsprong (0, 0)."),
                 ("Hoe ziet omgekeerd evenredig eruit in een grafiek?", "Een kromme lijn die steeds dichter bij de assen komt maar ze nooit raakt: een hyperbool.")])


UNITS = [machten, letters, vergelijkingen, verbanden, pythagoras, cirkels, kansen, groeifactor, prisma, evenredig]
