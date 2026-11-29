# -*- coding: utf-8 -*-
"""Nederland / wiskunde klas 1 (brugklas): rekenvolgorde, negatieve getallen, breuken, procenten, verhoudingen en schaal,
assenstelsel, formules, hoeken, omtrek en oppervlakte, inhoud, gemiddelde, mediaan en modus."""
from fractions import Fraction as F
import nl_voc as V
from nl_voc import ri, ch, nz, unit, sn, sf, par, dd, mq, mcq, num, MIN, kosy, lin


def K():
    return V.K


# ============================================================ 1. Rekenvolgorde
def volgorde(lv):
    def plus_keer():
        a, b, c = ri(2, 20), ri(2, 9), ri(2, 9)
        if ch([0, 1]):
            return mq("Bereken: %d + %d × %d" % (a, b, c), a + b * c, [(a + b) * c, a * b + c, a + b + c],
                      "Eerst keer: %d × %d = %d. Dan %d + %d = <b>%d</b>." % (b, c, b * c, a, b * c, a + b * c))
        v = a * b - c
        return mq("Bereken: %d × %d − %d" % (a, b, c), v, [a * (b - c), a * b + c, a + b - c],
                  "Eerst keer: %d × %d = %d. Dan %d − %d = <b>%s</b>." % (a, b, a * b, a * b, c, sn(v)))

    def haakjes():
        a, b, c = ri(2, 15), ri(2, 9), ri(2, 9)
        r = ch([0, 1, 2])
        if r == 0:
            return mq("Bereken: (%d + %d) × %d" % (a, b, c), (a + b) * c, [a + b * c, a * b + c, (a + b) + c],
                      "Eerst haakjes: %d + %d = %d. Dan %d × %d = <b>%d</b>." % (a, b, a + b, a + b, c, (a + b) * c))
        if r == 1:
            if a <= b:
                return None
            return mq("Bereken: %d × (%d − %d)" % (c, a, b), c * (a - b), [c * a - b, c * a + b, a - b],
                      "Eerst haakjes: %d − %d = %d. Dan %d × %d = <b>%d</b>." % (a, b, a - b, c, a - b, c * (a - b)))
        d = b * c
        return mq("Bereken: %d − %d : %d" % (a + d, d, b), a + d - c, [(a + d - d) // b if (a) % b == 0 else a + d + c, a + d + c, a + d - d - b],
                  "Eerst delen: %d : %d = %d. Dan %d − %d = <b>%d</b>." % (d, b, c, a + d, c, a + d - c))

    def macht():
        a, b, c = ri(2, 6), ri(2, 9), ri(1, 9)
        r = ch([0, 1, 2])
        if r == 0:
            return mq("Bereken: %d + %d²" % (c, a), c + a * a, [(c + a) ** 2, c + 2 * a, c * a * a],
                      "Eerst het kwadraat: %d² = %d. Dan %d + %d = <b>%d</b>." % (a, a * a, c, a * a, c + a * a))
        if r == 1:
            return mq("Bereken: %d × %d²" % (b, a), b * a * a, [(b * a) ** 2, b * 2 * a, b + a * a],
                      "Eerst het kwadraat: %d² = %d. Dan %d × %d = <b>%d</b>." % (a, a * a, b, a * a, b * a * a))
        return mq("Bereken: (%d + %d)²" % (c, a), (c + a) ** 2, [c * c + a * a, c + a * a, 2 * (c + a)],
                  "Eerst haakjes: %d + %d = %d. Dan %d² = <b>%d</b>." % (c, a, c + a, c + a, (c + a) ** 2))

    def lang():
        a, b, c, d = ri(2, 9), ri(2, 9), ri(2, 9), ri(1, 20)
        v = a * b + c * d
        return mq("Bereken: %d × %d + %d × %d" % (a, b, c, d), v, [(a * b + c) * d, a * (b + c) * d, a + b + c + d],
                  "Eerst beide keersommen: %d en %d. Dan %d + %d = <b>%d</b>." % (a * b, c * d, a * b, c * d, v))

    def welke():
        a, b, c = ri(2, 9), ri(2, 9), ri(2, 9)
        t = a + b * c
        opts = ["%d + %d × %d" % (a, b, c), "(%d + %d) × %d" % (a, b, c), "%d × %d + %d" % (a, b, c), "%d × (%d + %d)" % (a, b, c)]
        vals = [a + b * c, (a + b) * c, a * b + c, a * (b + c)]
        tgt = ri(0, 3)
        if vals.count(vals[tgt]) > 1:
            return None
        return mcq("Welke som heeft als uitkomst %d?" % vals[tgt], opts[tgt], [o for i, o in enumerate(opts) if i != tgt],
                   "%s = <b>%d</b>." % (opts[tgt], vals[tgt]))

    sets = [("Keer gaat voor plus", [(plus_keer, 20)]), ("Haakjes eerst", [(haakjes, 20)]), ("Kwadraten", [(macht, 20)]),
            ("Langere sommen", [(lang, 20)]), ("Welke som klopt?", [(welke, 10), (haakjes, 5), (macht, 5)])]
    return unit("rekenvolgorde", "G", "Rekenvolgorde: haakjes, machten, keer en delen", "Rekenvolgorde",
                "De rekenvolgorde toepassen: eerst haakjes, dan machten, dan vermenigvuldigen en delen, dan optellen en aftrekken.",
                "Gratis wiskundewerkbladen klas 1: de rekenvolgorde. Haakjes, kwadraten, keer voor plus, 100 opgaven met uitleg en antwoorden.",
                "Haakjes eerst, dan machten, dan keer", "Keer en delen gaan voor plus en min.", sets,
                ["Reken in deze volgorde: eerst wat tussen haakjes staat, dan machten (zoals 3²), dan vermenigvuldigen en delen, als laatste optellen en aftrekken.",
                 "Staan keer en delen naast elkaar? Werk dan van links naar rechts. Dat geldt ook voor plus en min.",
                 "Een ezelsbruggetje: Hoe Moeten Wij Van De Onvoldoendes Afkomen (haakjes, machten, worteltrekken, vermenigvuldigen, delen, optellen, aftrekken)."],
                [("5 + 3 × 4", ["Eerst 3 × 4 = 12.", "Dan 5 + 12."], "17"),
                 ("(5 + 3) × 4", ["Eerst haakjes: 8.", "Dan 8 × 4."], "32"),
                 ("2 + 3²", ["Eerst 3² = 9.", "Dan 2 + 9."], "11")],
                [["5 + 3 × 4 = 32", "Keer gaat voor: 5 + 12 = 17"], ["3² = 6", "3² = 3 × 3 = 9"], ["(2 + 3)² = 4 + 9", "(2 + 3)² = 5² = 25"]],
                [("Waarom bestaat er een vaste rekenvolgorde?", "Zo krijgt iedereen bij dezelfde som hetzelfde antwoord. Ook rekenmachines en spreadsheets werken met deze volgorde."),
                 ("Wat als je de volgorde wilt veranderen?", "Zet haakjes om het deel dat eerst moet. (5 + 3) × 4 is iets anders dan 5 + 3 × 4.")])


# ============================================================ 2. Negatieve getallen
def negatief(lv):
    def plusmin():
        a, b = nz(-20, 20), nz(-20, 20)
        if ch([0, 1]):
            return mq("Bereken: %s + %s" % (sn(a), par(b)), a + b, [a - b, -a + b, -(a + b)],
                      "%s + %s = <b>%s</b>." % (sn(a), par(b), sn(a + b)))
        return mq("Bereken: %s − %s" % (sn(a), par(b)), a - b, [a + b, b - a, -a - b],
                  "Min een getal is plus het tegengestelde: %s + %s = <b>%s</b>." % (sn(a), par(-b), sn(a - b)))

    def keer():
        a, b = nz(-12, 12), nz(-12, 12)
        if a > 0 and b > 0:
            a = -a
        if ch([0, 1]):
            return mq("Bereken: %s × %s" % (par(a), par(b)), a * b, [-a * b, a + b, abs(a * b) + 1],
                      "%s × %s = %d. %s, dus <b>%s</b>." % (sn(abs(a)), sn(abs(b)), abs(a * b), "Twee minnen geven plus" if a * b > 0 else "Eén min geeft min", sn(a * b)))
        p = a * b
        return mq("Bereken: %s : %s" % (sn(p), par(b)), a, [-a, b, p + b],
                  "%d : %d = %d. %s, dus <b>%s</b>." % (abs(p), abs(b), abs(a), "Twee minnen geven plus" if a > 0 else "Eén min geeft min", sn(a)))

    def temp():
        a = ri(-15, 10)
        d = ri(3, 18)
        if ch([0, 1]):
            return mq("Het is %s °C. De temperatuur daalt %d graden. Hoe warm is het dan?" % (sn(a), d), a - d, [a + d, d - a, -(a + d)],
                      "%s − %d = <b>%s</b>." % (sn(a), d, sn(a - d)), fmt=lambda x: sn(x) + " °C")
        b = a + d
        return mq("'s Nachts is het %s °C, 's middags %s °C. Hoeveel graden is het verschil?" % (sn(a), sn(b)), d, [abs(a) + abs(b) if a * b < 0 else abs(a + b), b, abs(a)],
                  "%s − %s = <b>%d</b> graden." % (sn(b), par(a), d), fmt=lambda x: num(x) + (" graad" if x == 1 else " graden"))

    def hoogte():
        a = ri(-40, -2)
        b = ri(5, 60)
        if ch([0, 1]):
            up = ri(1, -a - 1) if a < -2 else None
            if up is None:
                return None
            return mq("Een duiker zit op %s meter. Hij zwemt %d meter omhoog. Op welke diepte zit hij nu?" % (sn(a), up), a + up, [a - up, -(a + up), up],
                      "%s + %d = <b>%s</b> meter." % (sn(a), up, sn(a + up)), fmt=lambda x: sn(x) + " m")
        return mq("Een lift gaat van verdieping %s naar verdieping %d. Hoeveel verdiepingen gaat hij omhoog?" % (sn(a // 10 - 1), b // 10), b // 10 - (a // 10 - 1),
                  [b // 10 + (a // 10 - 1), b // 10, abs(a // 10 - 1)], "%d − %s = <b>%d</b>." % (b // 10, par(a // 10 - 1), b // 10 - (a // 10 - 1)))

    def orde():
        xs = R_sample(range(-25, 20), 4)
        s = sorted(xs)
        f = lambda ys: ", ".join(sn(y) for y in ys)
        return mcq("Zet van klein naar groot: %s" % f(xs), f(s), [f(sorted(xs, key=abs)), f(s[::-1]), f(sorted(xs, key=lambda x: (x >= 0, -x)))],
                   "Hoe verder links op de getallenlijn, hoe kleiner: <b>%s</b>." % f(s))

    def lang():
        a, b, c = nz(-9, 9), nz(-9, 9), nz(-9, 9)
        v = a * b + c
        return mq("Bereken: %s × %s + %s" % (par(a), par(b), par(c)), v, [a * (b + c), -a * b + c, a * b - c],
                  "Eerst keer: %s. Dan %s + %s = <b>%s</b>." % (sn(a * b), sn(a * b), par(c), sn(v)))

    sets = [("Optellen en aftrekken", [(plusmin, 20)]), ("Vermenigvuldigen en delen", [(keer, 20)]), ("Temperatuur", [(temp, 20)]),
            ("Hoogte en diepte", [(hoogte, 10), (orde, 10)]), ("Gemengde sommen", [(lang, 14), (plusmin, 6)])]
    return unit("rekenen-met-negatieve-getallen", "G", "Rekenen met negatieve getallen", "Negatieve getallen",
                "Rekenen met negatieve getallen: optellen, aftrekken, vermenigvuldigen en delen, ordenen, en toepassingen bij temperatuur, hoogte en diepte.",
                "Gratis wiskundewerkbladen klas 1: rekenen met negatieve getallen. Plus, min, keer en delen met tekenregels, 100 opgaven met uitleg en antwoorden.",
                "Min min wordt plus", "Twee minnen bij keer of delen geven plus. Eén min geeft min.", sets,
                ["Optellen met een negatief getal is naar links gaan op de getallenlijn: 5 + (−8) = −3.",
                 "Aftrekken van een negatief getal is optellen: 5 − (−3) = 5 + 3 = 8.",
                 "Bij keer en delen: twee dezelfde tekens geven plus, twee verschillende tekens geven min."],
                [("−4 − 7", ["Je gaat 7 naar links vanaf −4."], "−11"),
                 ("−6 × −3", ["6 × 3 = 18.", "Twee minnen: plus."], "18"),
                 ("−20 : 4", ["20 : 4 = 5.", "Eén min: min."], "−5")],
                [["5 − (−3) = 2", "Min een negatief getal is plus: 5 + 3 = 8"], ["−3 × −4 = −12", "Twee minnen geven plus: 12"], ["−7 is groter dan −2", "−7 ligt verder links: −7 is kleiner"]],
                [("Waarom is min keer min plus?", "Kijk naar het patroon: −3 × 2 = −6, −3 × 1 = −3, −3 × 0 = 0. Elke stap wordt het 3 meer. Dan is −3 × −1 = 3."),
                 ("Waar kom je negatieve getallen tegen?", "Bij temperatuur, bij hoogte onder zeeniveau (veel van Nederland ligt onder NAP), bij een bankrekening die rood staat en bij verdiepingen onder de grond.")])


def R_sample(xs, k):
    return V.R.sample(list(xs), k)


# ============================================================ 3. Breuken
def breuken(lv):
    DEN = [2, 3, 4, 5, 6, 8, 9, 10, 12]

    def rb():
        d = ch(DEN)
        return F(ri(1, d - 1), d)

    def plus():
        a, b = rb(), rb()
        if a.denominator == b.denominator:
            return None
        if ch([0, 1]):
            v = a + b
            return mq("Bereken: %s + %s" % (sf(a), sf(b)), v, [F(a.numerator + b.numerator, a.denominator + b.denominator), a * b, v + F(1, v.denominator)],
                      "Maak de noemers gelijk: %s + %s = <b>%s</b>." % (sf(a), sf(b), sf(v)))
        if a < b:
            a, b = b, a
        v = a - b
        return mq("Bereken: %s − %s" % (sf(a), sf(b)), v, [F(abs(a.numerator - b.numerator), abs(a.denominator - b.denominator) or 1), a + b, v + F(1, v.denominator)],
                  "Maak de noemers gelijk: %s − %s = <b>%s</b>." % (sf(a), sf(b), sf(v)))

    def keer():
        a, b = rb(), rb()
        v = a * b
        return mq("Bereken: %s × %s" % (sf(a), sf(b)), v, [a + b, F(a.numerator * b.numerator, a.denominator + b.denominator), F(a.numerator * b.denominator, a.denominator * b.numerator)],
                  "Teller keer teller, noemer keer noemer: <b>%s</b>." % sf(v))

    def deel():
        a, b = rb(), rb()
        if a == b:
            return None
        v = a / b
        return mq("Bereken: %s : %s" % (sf(a), sf(b)), v, [a * b, b / a, F(a.numerator * b.numerator, a.denominator * b.denominator) + 1],
                  "Delen door een breuk is keer het omgekeerde: %s × %s = <b>%s</b>." % (sf(a), sf(1 / b), sf(v)))

    def van():
        d = ch([3, 4, 5, 6, 8, 10])
        t = ri(1, d - 1)
        n = d * ri(3, 30)
        v = n * t // d
        return mq("Hoeveel is %s van %d?" % (sf(F(t, d)), n), v, [n // d, n * d // t if (n * d) % t == 0 else v + d, n - v],
                  "%d : %d = %d, en dat keer %d: <b>%d</b>." % (n, d, n // d, t, v))

    def vereenv():
        d = ch([3, 4, 5, 6, 7, 8, 9])
        t = ri(1, d - 1)
        f = F(t, d)
        k = ri(2, 9)
        return mq("Schrijf zo eenvoudig mogelijk: %s" % V.fr(f.numerator * k, f.denominator * k), f, [F(f.numerator * k, f.denominator) if k * f.numerator < f.denominator else f + 1, F(f.numerator + 1, f.denominator + 1), F(1, f.denominator)],
                   "Deel teller en noemer door %d: <b>%s</b>." % (k, sf(f)))

    def gemengd():
        w = ri(1, 4)
        a = rb()
        if ch([0, 1]):
            k = ri(2, 5)
            v = k * (w + a)
            return mq("Bereken: %d × %d%s%s" % (k, w, V.NB, sf(a)), v, [k * w + a, w + k * a, v + 1],
                      "%d × %d = %d en %d × %s = %s. Samen <b>%s</b>." % (k, w, k * w, k, sf(a), sf(k * a), V.sf(v)))
        b = rb()
        v = w + a + b
        return mq("Bereken: %d + %s + %s" % (w, sf(a), sf(b)), v, [w + a + b - 1, F(w) + F(a.numerator + b.numerator, a.denominator + b.denominator), v + F(1, 2)],
                  "Tel de hele getallen en de breuken apart op: <b>%s</b>." % sf(v))

    sets = [("Optellen en aftrekken", [(plus, 20)]), ("Vermenigvuldigen", [(keer, 20)]), ("Delen door een breuk", [(deel, 20)]),
            ("Een deel van een hoeveelheid", [(van, 14), (vereenv, 6)]), ("Gemengd", [(gemengd, 10), (vereenv, 10)])]
    return unit("rekenen-met-breuken", "G", "Rekenen met breuken", "Rekenen met breuken",
                "Rekenen met breuken: gelijknamig maken, optellen en aftrekken, vermenigvuldigen, delen door een breuk, een deel van een hoeveelheid en vereenvoudigen.",
                "Gratis wiskundewerkbladen klas 1: rekenen met breuken. Gelijknamig maken, keer en delen, vereenvoudigen, 100 opgaven met uitleg en antwoorden.",
                "Eerst de noemers gelijk maken", "Bij plus en min moeten de noemers gelijk zijn. Bij keer niet.", sets,
                ["Optellen en aftrekken: maak eerst de noemers gelijk. ⅓ + ¼ = 4/12 + 3/12 = 7/12.",
                 "Vermenigvuldigen: teller keer teller en noemer keer noemer.",
                 "Delen door een breuk is vermenigvuldigen met het omgekeerde: ⅔ : ¼ = ⅔ × 4 = 8/3."],
                [("½ + ⅓", ["Noemer 6: 3/6 + 2/6."], "5/6"),
                 ("¾ × ⅖", ["3 × 2 = 6, 4 × 5 = 20.", "6/20 = 3/10."], "3/10"),
                 ("⅗ van 40", ["40 : 5 = 8.", "8 × 3 = 24."], "24")],
                [["½ + ⅓ = 2/5", "Eerst gelijknamig: 3/6 + 2/6 = 5/6"], ["½ : ¼ = ⅛", "Delen door ¼ is keer 4: ½ × 4 = 2"], ["6/8 is niet gelijk aan ¾", "Deel teller en noemer door 2: 6/8 = ¾"]],
                [("Hoe vind je een gemeenschappelijke noemer?", "Zoek een getal waar beide noemers in passen, liefst het kleinste: bij 4 en 6 is dat 12."),
                 ("Wanneer is een breuk vereenvoudigd?", "Als teller en noemer geen gemeenschappelijke deler meer hebben behalve 1. 9/12 wordt 3/4 als je beide door 3 deelt.")])


# ============================================================ 4. Procenten
def procenten(lv):
    def van():
        p = ch([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 12, 8])
        n = ch([40, 60, 80, 120, 150, 200, 240, 300, 360, 400, 500, 600, 800, 1200])
        v = F(p * n, 100)
        if v.denominator != 1:
            return None
        return mq("Hoeveel is %d%% van %s?" % (p, num(n)), int(v), [n * p // 10 if n * p % 10 == 0 else int(v) + 10, n - int(v), int(v) * 2],
                  "1%% van %s is %s. Keer %d: <b>%s</b>." % (num(n), dd(n / 100), p, num(int(v))))

    def korting():
        p = ch([10, 20, 25, 30, 40, 50, 15, 35])
        n = ri(2, 40) * 10
        v = n * (100 - p) / 100
        return mq("Een jas kost € %s. Je krijgt %d%% korting. Wat betaal je?" % (num(n), p), v, [n * p / 100, n - p, n * (100 + p) / 100],
                  "%d%% van € %s is € %s. Je betaalt € %s − € %s = <b>€ %s</b>." % (p, num(n), dd(n * p / 100, 2), num(n), dd(n * p / 100, 2), dd(v, 2)),
                  fmt=lambda x: "€ " + dd(x, 2))

    def btw():
        n = ri(5, 200) * 2
        v = n * 1.21
        return mq("Een product kost € %s zonder btw. De btw is 21%%. Wat kost het met btw?" % num(n), v, [n * 0.21, n + 21, n * 1.12],
                  "Met btw betaal je 121%%: € %s × 1,21 = <b>€ %s</b>." % (num(n), dd(v, 2)), fmt=lambda x: "€ " + dd(x, 2))

    def hoeveel():
        tot = ch([20, 25, 40, 50, 80, 200, 250, 400, 500])
        p = ch([5, 10, 20, 25, 30, 40, 60, 75, 80, 15])
        d = tot * p / 100
        if d != int(d):
            return None
        d = int(d)
        return mq("In een klas van %d leerlingen fietsen er %d naar school. Hoeveel procent is dat?" % (tot, d) if tot <= 40 else
                  "Van de %d bezoekers kwamen er %d met de trein. Hoeveel procent is dat?" % (tot, d), p, [d, 100 - p, F(tot, d) if tot % d == 0 else p + 5],
                  "%d van de %d = %d : %d = %s = <b>%d%%</b>." % (d, tot, d, tot, dd(d / tot), p), fmt=lambda x: num(x) + "%")

    def stijg():
        n = ri(2, 60) * 10
        p = ch([10, 20, 25, 50, 5, 15, 30])
        up = ch([0, 1])
        v = n * (100 + p) / 100 if up else n * (100 - p) / 100
        return mq("Een aantal van %s %s met %d%%. Wat is het nieuwe aantal?" % (num(n), "stijgt" if up else "daalt", p), v,
                  [n * p / 100, n * (100 - p) / 100 if up else n * (100 + p) / 100, n + p if up else n - p],
                  "%d%% van %s is %s. %s: <b>%s</b>." % (p, num(n), dd(n * p / 100), "Erbij" if up else "Eraf", dd(v)), fmt=dd)

    sets = [("Procent van een getal", [(van, 20)]), ("Korting", [(korting, 20)]), ("Btw", [(btw, 20)]),
            ("Hoeveel procent?", [(hoeveel, 20)]), ("Toename en afname", [(stijg, 20)])]
    return unit("procenten", "V", "Procenten: korting, btw en hoeveel procent", "Procenten",
                "Rekenen met procenten: een percentage van een hoeveelheid, korting, btw van 21%, uitrekenen hoeveel procent iets is en procentuele toename en afname.",
                "Gratis wiskundewerkbladen klas 1: procenten. Korting, btw, hoeveel procent en toename, 100 opgaven met uitleg en antwoorden.",
                "Procent is per honderd", "Reken via 1% of via 10%: 1% van 300 is 3.", sets,
                ["Procent betekent ‘per honderd’. 25% is 25 van de 100, dus een kwart.",
                 "Reken handig via 1% of 10%: 10% van 80 is 8, dus 30% is 24.",
                 "Hoeveel procent? Deel het deel door het geheel en maak er honderdsten van: 12 van 40 is 0,3 = 30%."],
                [("15% van 200", ["1% is 2.", "15% is 30."], "30"),
                 ("€ 60 met 25% korting", ["25% van 60 = 15.", "60 − 15."], "€ 45"),
                 ("9 van de 36", ["9 : 36 = 0,25."], "25%")],
                [["20% korting op € 50 is € 30", "20% van 50 is 10, je betaalt € 40"], ["12 van 40 is 12%", "12 : 40 = 0,3 = 30%"], ["Met btw is +21 euro", "Met btw is +21% van de prijs: × 1,21"]],
                [("Wat is btw?", "Belasting over wat je koopt. In Nederland is het hoge tarief 21% en het lage tarief 9% (bijvoorbeeld voor eten)."),
                 ("Waarom is 50% korting en dan nog 50% niet gratis?", "De tweede korting gaat over de nieuwe, lagere prijs. Je houdt 50% van 50% = 25% van de prijs over.")])


# ============================================================ 5. Verhoudingen en schaal
def verhouding(lv):
    def tabel():
        a, b = ri(2, 9), ri(2, 15)
        k = ri(2, 12)
        if a == b:
            return None
        return mq("Verhoudingstabel: %d pakken kosten € %d. Hoeveel kosten %d pakken?" % (a, a * b, a * k), a * k * b, [a * b + a * k, k * b * a // 2 if k % 2 == 0 else a * k * b + b, a * k + b],
                  "Eén pak kost € %d. %d × € %d = <b>€ %s</b>." % (b, a * k, b, num(a * k * b)), fmt=lambda x: "€ " + num(x))

    def recept():
        p = ch([2, 4, 6])
        q = ch([3, 8, 10, 12, 5])
        g = ch([150, 200, 250, 300, 400, 120, 180])
        if p == q:
            return None
        v = F(g * q, p)
        if v.denominator != 1:
            return None
        return mq("Een recept voor %d personen vraagt %d gram meel. Hoeveel gram is nodig voor %d personen?" % (p, g, q), int(v), [g + (q - p), g * q, g // p * (q - 1)],
                  "Per persoon %s gram. Keer %d: <b>%s gram</b>." % (dd(g / p), q, num(int(v))), fmt=lambda x: num(x) + " gram")

    def schaal():
        s = ch([1000, 2000, 5000, 10000, 20000, 25000, 50000, 100000])
        cm = ri(2, 15)
        m = cm * s / 100
        if m >= 1000:
            return mq("Op een kaart met schaal 1 : %s is een weg %d cm. Hoe lang is de weg echt?" % (num(s), cm), m / 1000, [m / 100, cm * s / 1000, m],
                      "%d cm × %s = %s cm = <b>%s km</b>." % (cm, num(s), num(cm * s), dd(m / 1000)), fmt=lambda x: dd(x) + " km")
        return mq("Op een kaart met schaal 1 : %s is een pad %d cm. Hoe lang is het pad echt?" % (num(s), cm), m, [m / 10, cm * s, m * 10],
                  "%d cm × %s = %s cm = <b>%s m</b>." % (cm, num(s), num(cm * s), num(int(m))), fmt=lambda x: dd(x) + " m")

    def snel():
        v = ch([12, 15, 18, 20, 30, 40, 45, 60, 80, 90, 100, 120])
        t = ch([F(1, 2), F(1, 4), F(3, 2), 2, 3, F(3, 4)])
        d = v * t
        if d.denominator != 1:
            return None
        tt = {F(1, 2): "een half uur", F(1, 4): "een kwartier", F(3, 2): "anderhalf uur", 2: "2 uur", 3: "3 uur", F(3, 4): "drie kwartier"}[F(t)]
        return mq("Je rijdt %d km per uur. Hoe ver kom je in %s?" % (v, tt), int(d), [v, int(v / t) if (F(v) / t).denominator == 1 else v + 10, v + int(t * 10)],
                  "%d km per uur × %s uur = <b>%d km</b>." % (v, dd(float(t)), int(d)), fmt=lambda x: num(x) + " km")

    def deel():
        a, b = ri(1, 5), ri(1, 5)
        if a == b:
            return None
        n = (a + b) * ri(2, 20)
        return mq("%s en %s verdelen %s knikkers in de verhouding %d : %d. Hoeveel krijgt %s?" % ("Noor", "Daan", num(n), a, b, "Noor"), n * a // (a + b),
                  [n * b // (a + b), n // 2, n // a if n % a == 0 else n * a // (a + b) + 1],
                  "Samen %d delen. Eén deel is %d : %d = %d. Noor krijgt %d × %d = <b>%d</b>." % (a + b, n, a + b, n // (a + b), a, n // (a + b), n * a // (a + b)))

    sets = [("Verhoudingstabel", [(tabel, 20)]), ("Recepten", [(recept, 20)]), ("Schaal", [(schaal, 20)]),
            ("Snelheid", [(snel, 20)]), ("Verdelen in een verhouding", [(deel, 20)])]
    return unit("verhoudingen-en-schaal", "V", "Verhoudingen, schaal en snelheid", "Verhoudingen en schaal",
                "Rekenen met verhoudingen: verhoudingstabellen, recepten omrekenen, schaal van een kaart, afstand bij een snelheid en verdelen in een verhouding.",
                "Gratis wiskundewerkbladen klas 1: verhoudingen, schaal en snelheid. Verhoudingstabel, kaart en recept, 100 opgaven met uitleg en antwoorden.",
                "Gebruik een verhoudingstabel", "Wat je boven doet, doe je ook onder.", sets,
                ["In een verhoudingstabel doe je boven en onder hetzelfde: keer 3 of gedeeld door 2.",
                 "Bij een schaal 1 : 50.000 is 1 cm op de kaart 50.000 cm in het echt, dat is 500 meter.",
                 "Verdelen in de verhouding 2 : 3: dat zijn samen 5 delen. Reken eerst uit hoeveel één deel is."],
                [("3 kilo kost € 12. Hoeveel kost 5 kilo?", ["1 kilo kost € 4.", "5 × € 4."], "€ 20"),
                 ("Schaal 1 : 25.000, 4 cm op de kaart", ["4 × 25.000 = 100.000 cm."], "1 km")],
                [["1 : 50.000 betekent 1 cm is 50.000 m", "Het is 50.000 cm, dat is 500 m"], ["Bij 2 : 3 krijgt de eerste de helft", "Er zijn 5 delen: de eerste krijgt 2/5"]],
                [("Waarom rekenen met een verhoudingstabel?", "Je houdt overzicht. Je kunt stap voor stap rekenen, bijvoorbeeld eerst naar 1 en dan naar het getal dat je zoekt."),
                 ("Hoe reken je cm om naar km?", "100 cm is 1 m en 1000 m is 1 km. Dus 100.000 cm is 1 km.")])


# ============================================================ 6. Assenstelsel
KWADRANT = {(1, 1): "het eerste kwadrant", (-1, 1): "het tweede kwadrant", (-1, -1): "het derde kwadrant", (1, -1): "het vierde kwadrant"}


def coord(x, y):
    return "(%s, %s)" % (sn(x), sn(y))


def assen(lv):
    def lees():
        x, y = nz(-5, 5), nz(-5, 5)
        g = kosy(pts=[(x, y, "P")], lo=-6, hi=6, label="assenstelsel met punt P")
        return mcq("Wat zijn de coördinaten van punt P?" + g, coord(x, y), [coord(y, x), coord(-x, y), coord(x, -y), coord(-x, -y)],
                   "Eerst x (naar rechts of links), dan y (omhoog of omlaag): <b>%s</b>." % coord(x, y))

    def kwadrant():
        x, y = nz(-30, 30), nz(-30, 30)
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        ans = KWADRANT[(sx, sy)]
        return mcq("In welk kwadrant ligt het punt %s?" % coord(x, y), ans, [v for v in KWADRANT.values() if v != ans],
                   "x is %s en y is %s: <b>%s</b>." % ("positief" if x > 0 else "negatief", "positief" if y > 0 else "negatief", ans))

    def schuif():
        x, y = ri(-6, 6), ri(-6, 6)
        dx, dy = nz(-5, 5), nz(-5, 5)
        rx = "%d naar %s" % (abs(dx), "rechts" if dx > 0 else "links")
        ry = "%d %s" % (abs(dy), "omhoog" if dy > 0 else "omlaag")
        return mcq("Je verschuift het punt %s %s en %s. Waar kom je uit?" % (coord(x, y), rx, ry), coord(x + dx, y + dy),
                   [coord(x + dy, y + dx), coord(x - dx, y - dy), coord(x + dx, y - dy)],
                   "x: %s, y: %s. Je komt uit op <b>%s</b>." % (sn(x + dx), sn(y + dy), coord(x + dx, y + dy)))

    def spiegel():
        x, y = nz(-9, 9), nz(-9, 9)
        if ch([0, 1]):
            return mcq("Je spiegelt het punt %s in de x-as. Wat is het nieuwe punt?" % coord(x, y), coord(x, -y), [coord(-x, y), coord(-x, -y), coord(y, x)],
                       "Bij spiegelen in de x-as wordt y tegengesteld: <b>%s</b>." % coord(x, -y))
        return mcq("Je spiegelt het punt %s in de y-as. Wat is het nieuwe punt?" % coord(x, y), coord(-x, y), [coord(x, -y), coord(-x, -y), coord(y, x)],
                   "Bij spiegelen in de y-as wordt x tegengesteld: <b>%s</b>." % coord(-x, y))

    def welk():
        pts = R_sample([(x, y) for x in range(-5, 6) for y in range(-5, 6) if x and y], 4)
        i = ri(0, 3)
        g = kosy(pts=[(x, y, "ABCD"[k]) for k, (x, y) in enumerate(pts)], lo=-6, hi=6, label="assenstelsel met punten A, B, C en D")
        return mcq("Welk punt heeft de coördinaten %s?" % coord(*pts[i]) + g, "punt " + "ABCD"[i], ["punt " + c for k, c in enumerate("ABCD") if k != i],
                   "Ga %s naar %s en %s %s: dat is <b>punt %s</b>." % (sn(abs(pts[i][0])), "rechts" if pts[i][0] > 0 else "links", sn(abs(pts[i][1])), "omhoog" if pts[i][1] > 0 else "omlaag", "ABCD"[i]))

    sets = [("Coördinaten aflezen", [(lees, 20)]), ("Welk punt?", [(welk, 20)]), ("Kwadranten", [(kwadrant, 20)]),
            ("Verschuiven", [(schuif, 20)]), ("Spiegelen", [(spiegel, 20)])]
    return unit("assenstelsel", "B", "Assenstelsel en coördinaten", "Assenstelsel",
                "Punten in een assenstelsel met vier kwadranten aflezen en tekenen, kwadranten benoemen, punten verschuiven en spiegelen in de x-as en de y-as.",
                "Gratis wiskundewerkbladen klas 1: assenstelsel en coördinaten. Punten aflezen, kwadranten, verschuiven en spiegelen, 100 opgaven met antwoorden.",
                "Eerst x, dan y", "(3, −2): 3 naar rechts, 2 omlaag.", sets,
                ["Een punt schrijf je als (x, y). De x-coördinaat zegt hoeveel naar rechts (+) of links (−), de y-coördinaat hoeveel omhoog (+) of omlaag (−).",
                 "Het assenstelsel heeft vier kwadranten. Rechtsboven is het eerste kwadrant; daarna ga je tegen de klok in.",
                 "Spiegelen in de x-as: y wordt tegengesteld. Spiegelen in de y-as: x wordt tegengesteld."],
                [("Punt 4 naar links en 3 omhoog", ["x = −4, y = 3."], "(−4, 3)"),
                 ("Spiegel (2, 5) in de x-as", ["y wordt −5."], "(2, −5)")],
                [["(3, −2) is 3 omhoog en 2 naar links", "Eerst x: 3 naar rechts, dan y: 2 omlaag"], ["Bij spiegelen in de x-as verandert x", "Bij de x-as verandert y van teken"]],
                [("Hoe onthoud je de volgorde x en y?", "Eerst lopen, dan klimmen: eerst langs de grond (x), dan omhoog of omlaag (y). Ook in het alfabet komt x voor y."),
                 ("Waar gebruik je een assenstelsel?", "Bij grafieken, plattegronden, computerspellen en navigatie. Ook GPS werkt met coördinaten.")])


# ============================================================ 7. Formules en grafieken
FORMULES = [("taxi", "K = 3 + 2 × a", "K is de prijs in euro en a het aantal kilometer", lambda a: 3 + 2 * a, "a", "€ "),
            ("fietsverhuur", "P = 5 + 4 × d", "P is de prijs in euro en d het aantal dagen", lambda d: 5 + 4 * d, "d", "€ "),
            ("kaars", "L = 30 − 2 × t", "L is de lengte in cm en t het aantal uur", lambda t: 30 - 2 * t, "t", ""),
            ("plant", "H = 12 + 3 × w", "H is de hoogte in cm en w het aantal weken", lambda w: 12 + 3 * w, "w", ""),
            ("zwembad", "W = 100 + 25 × u", "W is het aantal liter water en u het aantal uur", lambda u: 100 + 25 * u, "u", ""),
            ("bioscoop", "B = 9 × k + 4", "B is het bedrag in euro en k het aantal kaartjes", lambda k: 9 * k + 4, "k", "€ "),
            ("telefoon", "T = 15 + 0,5 × m", "T is het bedrag in euro en m het aantal minuten", lambda m: 15 + 0.5 * m, "m", "€ "),
            ("lucifers", "L = 3 × n + 1", "L is het aantal lucifers en n het aantal vierkantjes", lambda n: 3 * n + 1, "n", "")]


def formules(lv):
    def invul():
        nmn, f, uitleg, fn, var, pre = ch(FORMULES)
        x = ri(1, 14 if nmn != "zwembad" else 9)
        v = fn(x)
        if v < 0:
            return None
        return mq("Bij de %s hoort de formule %s. Daarbij geldt: %s. Bereken de uitkomst als %s = %d." % (nmn, f, uitleg, var, x), v,
                  [fn(x + 1), fn(x) - fn(0) if fn(0) else v + 5, fn(0) + x],
                  "Vul %s = %d in: <b>%s%s</b>." % (var, x, pre, dd(v, 2) if pre and v != int(v) else dd(v)), fmt=lambda z: pre + (dd(z, 2) if pre and z != int(z) else dd(z)))

    def terug():
        a, b = ri(2, 9), ri(1, 20)
        x = ri(2, 15)
        y = a * x + b
        return mq("De formule is y = %d × x + %d. Voor welke x is y = %d?" % (a, b, y), x, [y - b, (y + b) // a if (y + b) % a == 0 else x + 1, y // a],
                  "%d − %d = %d en %d : %d = <b>%d</b>." % (y, b, y - b, y - b, a, x))

    def tabel():
        a, b = nz(-5, 6), ri(-10, 10)
        xs = [0, 1, 2, 3]
        ys = [a * x + b for x in xs]
        k = ri(4, 8)
        return mq("In de tabel: x = 0, 1, 2, 3 en y = %s. Welke waarde hoort bij x = %d?" % (", ".join(sn(y) for y in ys), k), a * k + b,
                  [a * k, ys[-1] + a, b * k + a], "Elke stap komt er %s bij, begin %s: %s × %d + %s = <b>%s</b>." % (sn(a), sn(b), sn(a), k, par(b), sn(a * k + b)))

    def welke():
        a, b = ri(2, 9), ri(1, 12)
        xs = [1, 2, 3]
        ys = [a * x + b for x in xs]
        good = "y = %d × x + %d" % (a, b)
        return mcq("In de tabel: x = 1, 2, 3 en y = %s. Welke formule past?" % ", ".join(num(y) for y in ys), good,
                   ["y = %d × x + %d" % (b, a), "y = %d × x + %d" % (a, ys[0]), "y = %d × x" % ys[0]],
                   "Per stap %d erbij, en bij x = 0 is y = %d: <b>%s</b>." % (a, b, good))

    def grafiek():
        a, b = ch([1, 2, -1, 3, -2, F(1, 2)]), ri(-3, 3)
        x = ch([-4, -2, 0, 2, 4])
        y = a * x + b
        if not -6 <= y <= 6 or F(y).denominator != 1:
            return None
        g = kosy(lines=[(a, b, V.BLUE, "")], lo=-6, hi=6, label="grafiek van een rechte lijn")
        return mq("Lees af in de grafiek: welke y hoort bij x = %s?" % sn(x) + g, int(y), [int(y) + 1, -int(y) if y else 2, x],
                  "Ga bij x = %s recht omhoog of omlaag naar de lijn: y = <b>%s</b>." % (sn(x), sn(int(y))))

    sets = [("Formules invullen", [(invul, 20)]), ("Terugrekenen", [(terug, 20)]), ("Tabellen", [(tabel, 20)]),
            ("Welke formule?", [(welke, 20)]), ("Grafieken aflezen", [(grafiek, 20)])]
    return unit("formules-en-grafieken", "B", "Formules, tabellen en grafieken", "Formules en grafieken",
                "Werken met formules, tabellen en grafieken: een formule invullen, terugrekenen, een tabel voortzetten, de formule bij een tabel vinden en een grafiek aflezen.",
                "Gratis wiskundewerkbladen klas 1: formules, tabellen en grafieken. Invullen, terugrekenen en aflezen, 100 opgaven met uitleg en antwoorden.",
                "Vul in en reken uit", "K = 3 + 2 × a: bij 5 km is K = 3 + 10 = 13.", sets,
                ["Een formule zegt hoe je iets uitrekent. In K = 3 + 2 × a vul je voor a een getal in.",
                 "In een tabel zie je hoeveel er elke stap bij komt. Dat getal staat in de formule voor de x.",
                 "In een grafiek lees je af: zoek x op de horizontale as, ga naar de lijn en kijk naar de y."],
                [("K = 3 + 2 × a met a = 8", ["2 × 8 = 16.", "3 + 16."], "19"),
                 ("y = 4 × x + 1, y = 29", ["29 − 1 = 28.", "28 : 4."], "7")],
                [["Bij K = 3 + 2 × a eerst 3 + 2 doen", "Keer gaat voor plus"], ["Het startgetal is de eerste y in de tabel bij x = 1", "Het startgetal hoort bij x = 0"]],
                [("Wat is een woordformule?", "Een formule met woorden, zoals prijs = 3 + 2 × aantal kilometer. Later schrijf je kortere letters, zoals K en a."),
                 ("Wat betekent het startgetal?", "De waarde bij 0: bij een taxi wat je betaalt voordat je één kilometer hebt gereden.")])


# ============================================================ 8. Hoeken
def hoeken(lv):
    def driehoek():
        a, b = ri(20, 100), ri(20, 100)
        if a + b >= 170:
            return None
        return mq("In een driehoek is één hoek %d° en een andere hoek %d°. Hoe groot is de derde hoek?" % (a, b), 180 - a - b, [360 - a - b, 180 - a, 90 - (a + b) % 90],
                  "De hoeken van een driehoek zijn samen 180°: 180 − %d − %d = <b>%d°</b>." % (a, b, 180 - a - b), fmt=lambda x: num(x) + "°")

    def gestrekt():
        a = ri(15, 165)
        if a == 90:
            return None
        if ch([0, 1]):
            return mq("Twee hoeken liggen naast elkaar op een rechte lijn. De ene is %d°. Hoe groot is de andere?" % a, 180 - a, [360 - a, 90 - a if a < 90 else a - 90, a],
                      "Samen een gestrekte hoek van 180°: <b>%d°</b>." % (180 - a), fmt=lambda x: num(x) + "°")
        return mq("Twee lijnen snijden elkaar. Eén hoek is %d°. Hoe groot is de overstaande hoek?" % a, a, [180 - a, 360 - a, 90],
                  "Overstaande hoeken zijn even groot: <b>%d°</b>." % a, fmt=lambda x: num(x) + "°")

    def soort():
        a = ch(list(range(5, 360, 5)))
        if a == 90:
            ans = "recht"
        elif a < 90:
            ans = "scherp"
        elif a < 180:
            ans = "stomp"
        elif a == 180:
            ans = "gestrekt"
        else:
            ans = "groter dan gestrekt (een overstrekte hoek)"
        return mcq("Wat voor hoek is %d°?" % a, ans, [x for x in ["scherp", "recht", "stomp", "gestrekt", "groter dan gestrekt (een overstrekte hoek)"] if x != ans],
                   "Scherp is kleiner dan 90°, recht 90°, stomp tussen 90° en 180°, gestrekt 180°. %d° is <b>%s</b>." % (a, ans))

    def vierhoek():
        a, b, c = ri(50, 140), ri(50, 140), ri(50, 140)
        d = 360 - a - b - c
        if not 30 <= d <= 170:
            return None
        return mq("Een vierhoek heeft hoeken van %d°, %d° en %d°. Hoe groot is de vierde hoek?" % (a, b, c), d, [180 - (a + b + c) % 180, 360 - a - b, d + 10],
                  "De hoeken van een vierhoek zijn samen 360°: 360 − %d − %d − %d = <b>%d°</b>." % (a, b, c, d), fmt=lambda x: num(x) + "°")

    def gelijkbenig():
        t = ri(20, 140)
        if t % 2:
            return None
        if ch([0, 1]):
            return mq("Een gelijkbenige driehoek heeft een tophoek van %d°. Hoe groot is elke basishoek?" % t, (180 - t) // 2, [180 - t, t, (360 - t) // 2],
                      "180 − %d = %d, verdeeld over twee gelijke hoeken: <b>%d°</b>." % (t, 180 - t, (180 - t) // 2), fmt=lambda x: num(x) + "°")
        b = (180 - t) // 2
        return mq("Een gelijkbenige driehoek heeft twee basishoeken van %d°. Hoe groot is de tophoek?" % b, t, [180 - b, 90 - b, 2 * b],
                  "180 − %d − %d = <b>%d°</b>." % (b, b, t), fmt=lambda x: num(x) + "°")

    def klok():
        h = ri(1, 11)
        m = ch([0, 0, 30])
        a = abs(30 * h - 5.5 * m)
        a = min(a, 360 - a)
        if a != int(a):
            return None
        return mq("Hoe groot is de hoek tussen de wijzers van een klok om %d.%02d uur?" % (h, m), int(a), [h * 30 if h * 30 != a else 90, 360 - int(a), int(a) + 15],
                  "Elk uur op de klok is 30°. De hoek is <b>%d°</b>." % a, fmt=lambda x: num(x) + "°")

    sets = [("Hoeken in een driehoek", [(driehoek, 20)]), ("Gestrekte en overstaande hoeken", [(gestrekt, 20)]), ("Soorten hoeken", [(soort, 20)]),
            ("Hoeken in een vierhoek", [(vierhoek, 20)]), ("Gelijkbenig en de klok", [(gelijkbenig, 14), (klok, 6)])]
    return unit("hoeken", "M", "Hoeken berekenen", "Hoeken",
                "Hoeken benoemen en berekenen: scherp, recht, stomp en gestrekt, gestrekte en overstaande hoeken, de hoekensom van een driehoek (180°) en een vierhoek (360°).",
                "Gratis wiskundewerkbladen klas 1: hoeken berekenen. Driehoek 180°, vierhoek 360°, overstaande hoeken, 100 opgaven met uitleg en antwoorden.",
                "Driehoek samen 180°", "In een vierhoek zijn de hoeken samen 360°.", sets,
                ["Een rechte hoek is 90°. Kleiner is scherp, tussen 90° en 180° is stomp, 180° is gestrekt.",
                 "Hoeken op een rechte lijn zijn samen 180°. Overstaande hoeken (bij twee snijdende lijnen) zijn even groot.",
                 "De drie hoeken van een driehoek zijn samen 180°, de vier hoeken van een vierhoek samen 360°."],
                [("Driehoek met 50° en 70°", ["50 + 70 = 120.", "180 − 120."], "60°"),
                 ("Naast 130° op een rechte lijn", ["180 − 130."], "50°")],
                [["De hoeken van een driehoek zijn samen 360°", "Een driehoek: 180°. Een vierhoek: 360°"], ["Overstaande hoeken zijn samen 180°", "Overstaande hoeken zijn gelijk; naast elkaar liggende hoeken zijn samen 180°"]],
                [("Waarom is de hoekensom van een driehoek 180°?", "Scheur de drie hoeken van een papieren driehoek af en leg ze tegen elkaar. Samen vormen ze een rechte lijn: 180°."),
                 ("Hoe meet je een hoek?", "Met een geodriehoek. Leg het midden op het hoekpunt en de nullijn op één been. Lees af waar het andere been de schaal snijdt.")])


# ============================================================ 9. Omtrek en oppervlakte
def oppervlakte(lv):
    def rechthoek():
        l, b = ri(3, 25), ri(2, 20)
        if l <= b:
            return None
        if ch([0, 1]):
            return mq("Een rechthoek is %d cm lang en %d cm breed. Wat is de oppervlakte?" % (l, b), l * b, [2 * (l + b), l + b, l * b * 2],
                      "Lengte × breedte = %d × %d = <b>%d cm²</b>." % (l, b, l * b), fmt=lambda x: num(x) + " cm²")
        return mq("Een rechthoek is %d cm lang en %d cm breed. Wat is de omtrek?" % (l, b), 2 * (l + b), [l * b, l + b, 2 * l + b],
                  "Alle zijden samen: %d + %d + %d + %d = <b>%d cm</b>." % (l, b, l, b, 2 * (l + b)), fmt=lambda x: num(x) + " cm")

    def driehoek():
        a, h = ri(3, 24), ri(2, 20)
        if (a * h) % 2:
            return None
        return mq("Een driehoek heeft een basis van %d cm en een hoogte van %d cm. Wat is de oppervlakte?" % (a, h), a * h // 2, [a * h, a + h, a * h // 4 if a * h % 4 == 0 else a * h + 1],
                  "½ × basis × hoogte = ½ × %d × %d = <b>%d cm²</b>." % (a, h, a * h // 2), fmt=lambda x: num(x) + " cm²")

    def para():
        a, h, s = ri(4, 20), ri(3, 15), ri(4, 18)
        if s <= h:
            return None
        return mq("Een parallellogram heeft een basis van %d cm, een hoogte van %d cm en een schuine zijde van %d cm. Wat is de oppervlakte?" % (a, h, s), a * h,
                  [a * s, a * h // 2 if a * h % 2 == 0 else a * h + a, 2 * (a + s)], "Basis × hoogte = %d × %d = <b>%d cm²</b>. De schuine zijde heb je niet nodig." % (a, h, a * h),
                  fmt=lambda x: num(x) + " cm²")

    def samen():
        A, B = ri(6, 16), ri(6, 14)
        c, d = ri(2, A - 2), ri(2, B - 2)
        v = A * B - c * d
        return mq("Een L-vormige kamer is een rechthoek van %d m bij %d m waaruit een hoek van %d m bij %d m is weggehaald. Wat is de oppervlakte?" % (A, B, c, d), v,
                  [A * B, A * B + c * d, 2 * (A + B)], "%d × %d − %d × %d = %d − %d = <b>%d m²</b>." % (A, B, c, d, A * B, c * d, v), fmt=lambda x: num(x) + " m²")

    def omreken():
        r = ch([0, 1, 2])
        if r == 0:
            m = ri(2, 40)
            return mq("Hoeveel cm² is %d m²?" % m, m * 10000, [m * 100, m * 1000, m * 100000], "1 m² = 100 × 100 = 10.000 cm². Dus <b>%s cm²</b>." % num(m * 10000),
                      fmt=lambda x: num(x) + " cm²")
        if r == 1:
            c = ri(2, 90) * 100
            return mq("Hoeveel dm² is %s cm²?" % num(c), c // 100, [c // 10, c * 100, c // 1000 if c >= 1000 else c // 100 + 10], "1 dm² = 100 cm². Dus <b>%d dm²</b>." % (c // 100),
                      fmt=lambda x: num(x) + " dm²")
        h = ri(2, 30)
        return mq("Hoeveel m² is %d hectare?" % h, h * 10000, [h * 100, h * 1000, h * 100000], "1 hectare = 100 m × 100 m = 10.000 m². Dus <b>%s m²</b>." % num(h * 10000),
                  fmt=lambda x: num(x) + " m²")

    sets = [("Rechthoek", [(rechthoek, 20)]), ("Driehoek", [(driehoek, 20)]), ("Parallellogram", [(para, 20)]),
            ("Samengestelde figuren", [(samen, 20)]), ("Eenheden omrekenen", [(omreken, 20)])]
    return unit("omtrek-en-oppervlakte", "M", "Omtrek en oppervlakte", "Omtrek en oppervlakte",
                "Omtrek en oppervlakte van rechthoek, driehoek, parallellogram en samengestelde figuren berekenen en oppervlakte-eenheden omrekenen (cm², dm², m², hectare).",
                "Gratis wiskundewerkbladen klas 1: omtrek en oppervlakte. Rechthoek, driehoek en parallellogram, 100 opgaven met uitleg en antwoorden.",
                "Omtrek is de rand, oppervlakte het vlak", "Driehoek: ½ × basis × hoogte.", sets,
                ["De omtrek is de lengte van de rand: tel alle zijden op. De oppervlakte is hoeveel vierkantjes erin passen.",
                 "Rechthoek: lengte × breedte. Parallellogram: basis × hoogte. Driehoek: ½ × basis × hoogte.",
                 "De hoogte staat altijd loodrecht op de basis. Een schuine zijde is geen hoogte."],
                [("Rechthoek 8 bij 5 cm", ["Oppervlakte 8 × 5 = 40.", "Omtrek 8 + 5 + 8 + 5 = 26."], "40 cm² en 26 cm"),
                 ("Driehoek met basis 10 en hoogte 6", ["½ × 10 × 6."], "30 cm²")],
                [["Oppervlakte in cm", "Oppervlakte in cm², omtrek in cm"], ["Driehoek: basis × hoogte", "Vergeet de ½ niet"], ["1 m² = 100 cm²", "1 m² = 100 × 100 = 10.000 cm²"]],
                [("Waarom is een driehoek de helft van een rechthoek?", "Teken een rechthoek om de driehoek met dezelfde basis en hoogte. De driehoek beslaat precies de helft."),
                 ("Wat is een hectare?", "Een vierkant van 100 m bij 100 m: 10.000 m². Een voetbalveld is ongeveer 0,7 hectare.")])


# ============================================================ 10. Inhoud en ruimtefiguren
FIGUREN = {"kubus": (6, 12, 8), "balk": (6, 12, 8), "piramide met een vierkant grondvlak": (5, 8, 5), "driehoekig prisma": (5, 9, 6),
           "zeshoekig prisma": (8, 18, 12), "driehoekige piramide": (4, 6, 4), "vijfhoekig prisma": (7, 15, 10)}


def inhoud(lv):
    def balk():
        l, b, h = ri(2, 15), ri(2, 12), ri(2, 10)
        return mq("Een doos is %d cm lang, %d cm breed en %d cm hoog. Wat is de inhoud?" % (l, b, h), l * b * h, [l * b + h, 2 * (l * b + l * h + b * h), (l + b + h) * 2],
                  "Lengte × breedte × hoogte = %d × %d × %d = <b>%s cm³</b>." % (l, b, h, num(l * b * h)), fmt=lambda x: num(x) + " cm³")

    def kubus():
        r = ri(2, 15)
        return mq("Een kubus heeft ribben van %d cm. Wat is de inhoud?" % r, r ** 3, [r * r, 3 * r, 6 * r * r], "%d × %d × %d = <b>%s cm³</b>." % (r, r, r, num(r ** 3)),
                  fmt=lambda x: num(x) + " cm³")

    def liter():
        r = ch([0, 1, 2])
        if r == 0:
            l, b, h = ri(2, 10) * 10, ri(2, 8) * 10, ri(2, 6) * 10
            v = l * b * h // 1000
            return mq("Een aquarium is %d cm lang, %d cm breed en %d cm hoog. Hoeveel liter water past erin?" % (l, b, h), v, [v * 10, v * 100, l * b * h],
                      "%s cm³ = %s dm³ = <b>%s liter</b>." % (num(l * b * h), num(v), num(v)), fmt=lambda x: num(x) + " liter")
        if r == 1:
            c = ri(2, 99) * 50
            return mq("Hoeveel ml is %s cm³?" % num(c), c, [c * 10, c // 10 if c % 10 == 0 else c + 1, c * 1000], "1 cm³ = 1 ml. Dus <b>%s ml</b>." % num(c), fmt=lambda x: num(x) + " ml")
        m = ri(2, 40)
        return mq("Hoeveel liter is %d m³?" % m, m * 1000, [m * 100, m * 10, m * 1000000], "1 m³ = 1000 dm³ = 1000 liter. Dus <b>%s liter</b>." % num(m * 1000), fmt=lambda x: num(x) + " liter")

    def tel():
        f = ch(sorted(FIGUREN))
        v, r, h = FIGUREN[f]
        w = ch(["zijvlakken", "ribben", "hoekpunten"])
        ans = {"zijvlakken": v, "ribben": r, "hoekpunten": h}[w]
        return mq("Hoeveel %s heeft een %s?" % (w, f), ans, [v, r, h, ans + 2], "Een %s heeft %d zijvlakken, %d ribben en %d hoekpunten. Dus <b>%d</b>." % (f, v, r, h, ans))

    def hoogte():
        l, b = ri(2, 12), ri(2, 10)
        h = ri(2, 10)
        V_ = l * b * h
        return mq("Een balk heeft een inhoud van %s cm³. Hij is %d cm lang en %d cm breed. Hoe hoog is hij?" % (num(V_), l, b), h, [V_ // l if V_ % l == 0 else h + 1, V_ - l - b, l * b],
                  "%s : (%d × %d) = %s : %d = <b>%d cm</b>." % (num(V_), l, b, num(V_), l * b, h), fmt=lambda x: num(x) + " cm")

    sets = [("Inhoud van een balk", [(balk, 20)]), ("Inhoud van een kubus", [(kubus, 11), (hoogte, 9)]), ("Liters en kubieke centimeters", [(liter, 20)]),
            ("Vlakken, ribben en hoekpunten", [(tel, 14), (balk, 3), (hoogte, 3)]), ("Hoogte terugrekenen", [(hoogte, 9), (balk, 11)])]
    return unit("inhoud-en-ruimtefiguren", "M", "Inhoud en ruimtefiguren", "Inhoud en ruimtefiguren",
                "De inhoud van een balk en een kubus berekenen, inhoudsmaten omrekenen (cm³, ml, dm³, liter, m³) en zijvlakken, ribben en hoekpunten van ruimtefiguren tellen.",
                "Gratis wiskundewerkbladen klas 1: inhoud en ruimtefiguren. Balk, kubus, liters en ribben, 100 opgaven met uitleg en antwoorden.",
                "Inhoud = lengte × breedte × hoogte", "1 dm³ = 1 liter en 1 cm³ = 1 ml.", sets,
                ["De inhoud van een balk is lengte × breedte × hoogte. Het antwoord is in kubieke eenheden, zoals cm³.",
                 "1 dm³ is precies 1 liter. 1 cm³ is 1 ml. 1 m³ is 1000 liter.",
                 "Een kubus heeft 6 zijvlakken, 12 ribben en 8 hoekpunten."],
                [("Balk 10 × 5 × 4 cm", ["10 × 5 = 50.", "50 × 4 = 200."], "200 cm³"),
                 ("Aquarium 50 × 30 × 40 cm", ["60.000 cm³ = 60 dm³."], "60 liter")],
                [["Inhoud in cm²", "Inhoud is in cm³ (kubieke centimeter)"], ["1 m³ = 100 liter", "1 m³ = 1000 liter"], ["Een kubus heeft 8 ribben", "8 hoekpunten, maar 12 ribben"]],
                [("Waarom is 1 dm³ gelijk aan 1 liter?", "Een liter is afgesproken als de inhoud van een kubus van 10 bij 10 bij 10 cm. Dat is 1000 cm³ = 1 dm³."),
                 ("Wat is het verschil tussen een prisma en een piramide?", "Een prisma heeft een gelijk boven- en grondvlak met rechthoeken ertussen. Een piramide loopt naar één punt: de top.")])


# ============================================================ 11. Gemiddelde, mediaan en modus
def statistiek(lv):
    def gem():
        n = ri(4, 7)
        g = ri(5, 40)
        xs = [g + ri(-6, 6) for _ in range(n - 1)]
        last = g * n - sum(xs)
        if last <= 0:
            return None
        xs.append(last)
        V.R.shuffle(xs)
        return mq("Bereken het gemiddelde: %s" % ", ".join(map(str, xs)), g, [sorted(xs)[n // 2], sum(xs), g + 1],
                  "Samen %d, gedeeld door %d = <b>%d</b>." % (sum(xs), n, g))

    def med():
        n = ch([5, 7, 9])
        xs = R_sample(range(1, 60), n)
        s = sorted(xs)
        m = s[n // 2]
        return mq("Wat is de mediaan van: %s?" % ", ".join(map(str, xs)), m, [xs[n // 2], sum(xs) // n, s[n // 2 + 1]],
                  "Zet op volgorde: %s. Het middelste getal is <b>%d</b>." % (", ".join(map(str, s)), m))

    def med_even():
        xs = R_sample(range(1, 40), 6)
        s = sorted(xs)
        m = F(s[2] + s[3], 2)
        return mq("Wat is de mediaan van: %s?" % ", ".join(map(str, xs)), float(m), [s[2], s[3], sum(xs) / 6], "Op volgorde: %s. Twee middelste: %d en %d. Gemiddelde: <b>%s</b>." % (", ".join(map(str, s)), s[2], s[3], dd(float(m))),
                  fmt=lambda x: dd(round(x, 2)))

    def modus():
        base = R_sample(range(1, 30), 5)
        m = base[0]
        xs = base + [m, m] + [base[1]]
        V.R.shuffle(xs)
        return mq("Wat is de modus van: %s?" % ", ".join(map(str, xs)), m, [base[1], max(xs), sorted(xs)[len(xs) // 2]],
                  "De modus komt het vaakst voor: <b>%d</b> (%d keer)." % (m, xs.count(m)))

    def spreid():
        xs = R_sample(range(1, 90), 6)
        return mq("Wat is de spreidingsbreedte van: %s?" % ", ".join(map(str, xs)), max(xs) - min(xs), [max(xs), max(xs) + min(xs), sorted(xs)[3] - sorted(xs)[2]],
                  "Grootste min kleinste: %d − %d = <b>%d</b>." % (max(xs), min(xs), max(xs) - min(xs)))

    def cijfers():
        xs = [ch([5, 6, 7, 8, 9]) + ch([0, 0.5]) for _ in range(3)]
        t = ch([6, 6.5, 7, 7.5])
        need = round(t * 4 - sum(xs), 1)
        if not 1 <= need <= 10:
            return None
        return mq("Je hebt de cijfers %s. Welk cijfer moet je halen voor een gemiddelde van %s?" % (", ".join(dd(x) for x in xs), dd(t)), need, [t, round(t * 3 - sum(xs) + t, 1) + 0.5, 10 - need + 1],
                  "Vier cijfers met gemiddelde %s zijn samen %s. %s − %s = <b>%s</b>." % (dd(t), dd(t * 4), dd(t * 4), dd(sum(xs)), dd(need)), fmt=lambda x: dd(round(x, 1)))

    sets = [("Gemiddelde", [(gem, 20)]), ("Mediaan", [(med, 14), (med_even, 6)]), ("Modus", [(modus, 20)]),
            ("Spreidingsbreedte", [(spreid, 20)]), ("Cijfers en gemiddelde", [(cijfers, 12), (med_even, 8)])]
    return unit("gemiddelde-mediaan-en-modus", "D", "Gemiddelde, mediaan en modus", "Gemiddelde, mediaan, modus",
                "Centrummaten en spreiding berekenen: gemiddelde, mediaan (ook bij een even aantal), modus en spreidingsbreedte, en terugrekenen met een gemiddeld cijfer.",
                "Gratis wiskundewerkbladen klas 1: gemiddelde, mediaan en modus. Centrummaten en spreidingsbreedte, 100 opgaven met uitleg en antwoorden.",
                "Gemiddelde, mediaan, modus", "Mediaan: zet eerst op volgorde en neem het middelste getal.", sets,
                ["Het gemiddelde: tel alles op en deel door het aantal.",
                 "De mediaan: zet de getallen op volgorde en neem het middelste. Bij een even aantal neem je het gemiddelde van de twee middelste.",
                 "De modus komt het vaakst voor. De spreidingsbreedte is grootste min kleinste."],
                [("4, 7, 7, 10, 12", ["Gemiddelde: 40 : 5 = 8.", "Mediaan: 7.", "Modus: 7."], "8, 7 en 7"),
                 ("Mediaan van 3, 9, 5, 1", ["Op volgorde: 1, 3, 5, 9.", "(3 + 5) : 2."], "4")],
                [["Mediaan zonder eerst te ordenen", "Zet de getallen eerst op volgorde"], ["Modus is het grootste getal", "De modus komt het vaakst voor"]],
                [("Wanneer gebruik je de mediaan in plaats van het gemiddelde?", "Als er een uitschieter is. Eén heel hoog salaris maakt het gemiddelde veel hoger, maar de mediaan bijna niet."),
                 ("Hoe reken je uit welk cijfer je nodig hebt?", "Vermenigvuldig het gewenste gemiddelde met het aantal cijfers. Trek je cijfers ervan af: wat over is, moet je halen.")])


UNITS = [volgorde, negatief, breuken, procenten, verhouding, assen, formules, hoeken, oppervlakte, inhoud, statistiek]
