# -*- coding: utf-8 -*-
"""Nederland / wiskunde B bovenbouw havo/vwo: functies en transformaties, vergelijkingen en ongelijkheden,
exponentiële functies en logaritmen, differentiëren, raaklijnen en extremen, integreren, goniometrische functies,
goniometrische vergelijkingen, vectoren en hoeken, lijnen en cirkels."""
from fractions import Fraction as F
import math
import nl_voc as V
from nl_voc import ri, ch, nz, unit, sn, sf, dd, mq, mcq, num, MIN, expr, lin
from nl_bva import sup, d1, d2, d3, poly, pval, deriv


def par(x):
    return V.par(x)


def sh(v, var="x"):
    """(x − 3) of (x + 2) of x"""
    if v == 0:
        return var
    return "(%s %s %s)" % (var, MIN if v > 0 else "+", sn(abs(v)))


def plusq(q):
    if q == 0:
        return ""
    return " %s %s" % ("+" if q > 0 else MIN, sn(abs(q)))


def pis(k):
    """Fraction k → k·π als tekst: π, 2π, ⅙π …"""
    k = F(k)
    if k == 0:
        return "0"
    s = MIN if k < 0 else ""
    k = abs(k)
    if k == 1:
        return s + "π"
    if k.denominator == 1:
        return s + "%dπ" % k.numerator
    if k.numerator == 1:
        return s + V.fr(1, k.denominator) + "π"
    return s + V.fr(k.numerator, k.denominator) + "π"


def setstr(xs):
    return "x = " + " ∨ x = ".join(xs)


# ============================================================ 1. Functies en transformaties
BASIS = [("x²", lambda h, v: "%s²" % sh(h)), ("√x", lambda h, v: "√%s" % (sh(h)[1:-1] if h else "x")), ("1/x", None), ("2ˣ", lambda h, v: "2<sup>%s</sup>" % (sh(h)[1:-1] if h else "x")),
         ("x³", lambda h, v: "%s³" % sh(h))]


def transf(lv):
    def schuif():
        name, f = ch([b for b in BASIS if b[1]])
        h, v = ri(-6, 6), ri(-6, 6)
        if not h and not v:
            return None
        good = "y = " + f(h, v) + plusq(v)
        txt = []
        if h:
            txt.append("%s naar %s" % (sn(abs(h)), "rechts" if h > 0 else "links"))
        if v:
            txt.append("%s %s" % (sn(abs(v)), "omhoog" if v > 0 else "omlaag"))
        return mcq("De grafiek van y = %s wordt %s geschoven. Welke formule hoort bij de nieuwe grafiek?" % (name, " en ".join(txt)), good,
                   ["y = " + f(-h, v) + plusq(v), "y = " + f(h, v) + plusq(-v), "y = " + f(v, h) + plusq(h)],
                   "Naar rechts: x vervangen door x − %s. Omhoog: er bij optellen. <b>%s</b>." % ("p", good))

    def top():
        a = nz(-3, 3)
        p, q = ri(-8, 8), ri(-9, 9)
        f = "y = %s%s²%s" % ("" if a == 1 else MIN if a == -1 else sn(a), sh(p), plusq(q))
        good = "(%s, %s)" % (sn(p), sn(q))
        return mcq("Wat zijn de coördinaten van de top van de parabool %s?" % f, good, ["(%s, %s)" % (sn(-p), sn(q)), "(%s, %s)" % (sn(q), sn(p)), "(%s, %s)" % (sn(p), sn(-q)) if q else "(%s, %s)" % (sn(p), sn(a))],
                   "Bij y = a(x − p)² + q is de top (p, q): <b>%s</b>." % good)

    def asym():
        a = nz(-6, 6)
        p, q = nz(-7, 7), ri(-7, 7)
        f = "f(x) = %s%d : (x %s %s)%s" % (MIN if a < 0 else "", abs(a), MIN if p > 0 else "+", abs(p), plusq(q))
        good = "x = %s en y = %s" % (sn(p), sn(q))
        return mcq("Wat zijn de asymptoten van de grafiek van %s?" % f, good, ["x = %s en y = %s" % (sn(-p), sn(q)), "x = %s en y = %s" % (sn(q), sn(p)), "x = %s en y = %s" % (sn(p), sn(a))],
                   "De noemer is 0 bij x = %s (verticale asymptoot). Voor grote x nadert f(x) %s (horizontale asymptoot): <b>%s</b>." % (sn(p), sn(q), good))

    def domein():
        a, b = ri(-9, 9), ri(-9, 9)
        r = ch([0, 1])
        if r == 0:
            good = "x ≥ %s" % sn(-a)
            return mcq("Wat is het domein van f(x) = √(x %s %s)%s?" % ("+" if a >= 0 else MIN, abs(a), plusq(b)), good, ["x ≥ %s" % sn(a), "x ≤ %s" % sn(-a), "x ≥ %s" % sn(b)] if a else ["x ≥ 1", "x ≤ 0", "alle x"],
                       "Onder het wortelteken mag niets negatiefs staan: x %s %s ≥ 0 geeft <b>%s</b>." % ("+" if a >= 0 else MIN, abs(a), good))
        good = "y ≥ %s" % sn(b)
        return mcq("Wat is het bereik van f(x) = √(x %s %s)%s?" % ("+" if a >= 0 else MIN, abs(a), plusq(b)), good, ["y ≥ %s" % sn(-a), "y ≤ %s" % sn(b), "y ≥ 0"] if b else ["y ≥ 1", "y ≤ 0", "alle y"],
                   "Een wortel is minstens 0, dus f(x) ≥ %s: <b>%s</b>." % (sn(b), good))

    def verm():
        name, f = ch([("x²", "x²"), ("√x", "√x"), ("2ˣ", "2<sup>x</sup>")])
        c = ch([2, 3, 4, 5, F(1, 2), F(1, 3)])
        good = "y = %s · %s" % (sn(c), f)
        aw = {"x²": "(%sx)²" % sn(c), "√x": "√(%sx)" % sn(c), "2ˣ": "2<sup>%sx</sup>" % sn(c)}[name]
        return mcq("De grafiek van y = %s wordt vermenigvuldigd ten opzichte van de x-as met factor %s. Welke formule krijg je?" % (name, sn(c)), good,
                   ["y = " + aw, "y = %s%s" % (f, plusq(c)), "y = %s · %s" % (sn(1 / F(c)), f)],
                   "Ten opzichte van de x-as: alle y-waarden keer %s. <b>%s</b>." % (sn(c), good))

    sets = [("Verschuiven", [(schuif, 20)]), ("Toppen van parabolen", [(top, 20)]), ("Asymptoten", [(asym, 20)]),
            ("Domein en bereik", [(domein, 20)]), ("Vermenigvuldigen en door elkaar", [(verm, 10), (schuif, 5), (top, 5)])]
    return unit("functies-en-transformaties", "FG", "Functies en transformaties", "Functies en transformaties",
                "Standaardfuncties (x², x³, √x, 1/x, 2ˣ) verschuiven en vermenigvuldigen, de top van een parabool, asymptoten van een gebroken functie en domein en bereik bepalen.",
                "Gratis wiskunde B-werkbladen havo/vwo: verschuiven, vermenigvuldigen, toppen, asymptoten, domein en bereik. 100 opgaven met uitleg en antwoorden.",
                "x − p schuift naar rechts", "y = a(x − p)² + q heeft top (p, q).", sets,
                ["Verschuiven p naar rechts: vervang x door (x − p). Verschuiven q omhoog: tel q op bij de formule.",
                 "Vermenigvuldigen ten opzichte van de x-as met factor c: vermenigvuldig de hele formule met c.",
                 "Bij f(x) = a : (x − p) + q is x = p de verticale en y = q de horizontale asymptoot. Bij een wortel moet wat onder het wortelteken staat ≥ 0 zijn."],
                [("x² 3 naar rechts en 2 omhoog", ["x → x − 3.", "+ 2."], "y = (x − 3)² + 2"), ("√(x − 4) + 1", ["x − 4 ≥ 0."], "domein x ≥ 4, bereik y ≥ 1")],
                [["3 naar rechts geeft (x + 3)²", "3 naar rechts geeft (x − 3)²"], ["Top van (x + 2)² − 5 is (2, −5)", "De top is (−2, −5)"]],
                [("Wat is een asymptoot?", "Een lijn waar de grafiek steeds dichter bij komt zonder hem te raken."),
                 ("Wat is het verschil tussen domein en bereik?", "Het domein zijn de x-waarden die je mag invullen, het bereik de y-waarden die eruit kunnen komen.")])


# ============================================================ 2. Vergelijkingen en ongelijkheden
def vergelijk(lv):
    def kwad():
        a = ch([1, 1, 2, 3, -1])
        r1, r2 = ri(-9, 9), ri(-9, 9)
        if r1 == r2:
            return None
        b, c = -a * (r1 + r2), a * r1 * r2
        lo, hi = sorted([r1, r2])
        good = setstr([sn(lo), sn(hi)])
        return mcq("Los op: %s = 0" % expr([(a, "x²"), (b, "x"), (c, "")]), good,
                   [setstr([sn(-hi), sn(-lo)]), setstr([sn(lo), sn(-hi)]) if lo != -hi else setstr([sn(lo + 1), sn(hi)]), setstr([sn(b), sn(c)]) if b != c else "geen oplossing"],
                   "Ontbinden of de abc-formule: %s(x %s %s)(x %s %s) = 0 geeft <b>%s</b>." % ("" if a == 1 else sn(a), MIN if lo > 0 else "+", abs(lo), MIN if hi > 0 else "+", abs(hi), good))

    def discr():
        a, b, c = nz(-4, 5), ri(-10, 10), ri(-10, 10)
        D = b * b - 4 * a * c
        n = 2 if D > 0 else 1 if D == 0 else 0
        good = {2: "twee oplossingen", 1: "één oplossing", 0: "geen oplossingen"}[n]
        return mcq("Hoeveel oplossingen heeft %s = 0?" % expr([(a, "x²"), (b, "x"), (c, "")]), good, [x for x in ["twee oplossingen", "één oplossing", "geen oplossingen", "oneindig veel oplossingen"] if x != good],
                   "D = b² − 4ac = %s² − 4 · %s · %s = %s. %s" % (par(b), par(a), par(c), sn(D), "D &gt; 0: <b>twee oplossingen</b>." if D > 0 else "D = 0: <b>één oplossing</b>." if D == 0 else "D &lt; 0: <b>geen oplossingen</b>."))

    def wortel():
        a = nz(-8, 12)
        b = ri(1, 9)
        k = ch([1, 2, 3])
        x = F(b * b - a, k)
        if x.denominator != 1:
            return None
        return mq("Los op: √(%s %s %s) = %d" % ("x" if k == 1 else "%dx" % k, "+" if a >= 0 else MIN, abs(a), b), x, [F(b - a, k), F(b * b + a, k), b * b],
                  "Kwadrateren: %s %s %s = %d, dus x = <b>%s</b>. Controleer: de wortel is %d." % ("x" if k == 1 else "%dx" % k, "+" if a >= 0 else MIN, abs(a), b * b, sn(x), b), fmt=lambda z: "x = " + sn(z))

    def ongelijk():
        r1, r2 = sorted(V.R.sample(range(-8, 9), 2))
        b, c = -(r1 + r2), r1 * r2
        kl = ch([True, False])
        f = expr([(1, "x²"), (b, "x"), (c, "")])
        good = ("%s &lt; x &lt; %s" % (sn(r1), sn(r2))) if kl else ("x &lt; %s ∨ x &gt; %s" % (sn(r1), sn(r2)))
        bad = ("x &lt; %s ∨ x &gt; %s" % (sn(r1), sn(r2))) if kl else ("%s &lt; x &lt; %s" % (sn(r1), sn(r2)))
        return mcq("Los op: %s %s 0" % (f, "&lt;" if kl else "&gt;"), good, [bad, "%s &lt; x &lt; %s" % (sn(-r2), sn(-r1)), "x &lt; %s" % sn(r1)],
                   "De nulpunten zijn %s en %s. De dalparabool ligt %s de x-as %s: <b>%s</b>." % (sn(r1), sn(r2), "onder" if kl else "boven", "tussen de nulpunten" if kl else "buiten de nulpunten", good))

    def abc():
        a, b, c = ch([1, 2, -1, 3]), ri(-9, 9), ri(-9, 9)
        D = b * b - 4 * a * c
        if D <= 0 or int(math.isqrt(D)) ** 2 == D:
            return None
        x1, x2 = sorted([(-b - math.sqrt(D)) / (2 * a), (-b + math.sqrt(D)) / (2 * a)])
        good = setstr([d2(x1), d2(x2)])
        return mcq("Los op met de abc-formule: %s = 0. Rond af op twee decimalen." % expr([(a, "x²"), (b, "x"), (c, "")]), good,
                   [setstr([d2(-x2), d2(-x1)]), setstr([d2((-b - D) / (2 * a)), d2((-b + D) / (2 * a))]), setstr([d2(x1 * 2), d2(x2 * 2)])],
                   "D = %s, x = (−b ± √D) : 2a geeft <b>%s</b>." % (sn(D), good))

    sets = [("Kwadratische vergelijkingen", [(kwad, 20)]), ("De discriminant", [(discr, 20)]), ("De abc-formule", [(abc, 20)]),
            ("Wortelvergelijkingen", [(wortel, 20)]), ("Kwadratische ongelijkheden", [(ongelijk, 20)])]
    return unit("vergelijkingen-en-ongelijkheden", "FG", "Vergelijkingen en ongelijkheden", "Vergelijkingen en ongelijkheden",
                "Kwadratische vergelijkingen oplossen met ontbinden en de abc-formule, het aantal oplossingen bepalen met de discriminant, wortelvergelijkingen en kwadratische ongelijkheden oplossen.",
                "Gratis wiskunde B-werkbladen havo/vwo: abc-formule, discriminant, wortelvergelijkingen en ongelijkheden. 100 opgaven met uitleg en antwoorden.",
                "D = b² − 4ac bepaalt het aantal", "Ongelijkheid: los eerst de vergelijking op, kijk dan naar de grafiek.", sets,
                ["ax² + bx + c = 0 los je op met ontbinden of met de abc-formule: x = (−b ± √D) : 2a met D = b² − 4ac.",
                 "D > 0: twee oplossingen, D = 0: één oplossing, D < 0: geen oplossingen.",
                 "Bij een wortelvergelijking kwadrateer je beide kanten en controleer je het antwoord. Bij een ongelijkheid zoek je eerst de snijpunten en kijk je dan naar de grafiek."],
                [("x² − 5x + 6 = 0", ["(x − 2)(x − 3) = 0."], "x = 2 ∨ x = 3"), ("x² − 4 < 0", ["Nulpunten −2 en 2.", "Onder de x-as tussen de nulpunten."], "−2 < x < 2")],
                [["x² = 9 geeft alleen x = 3", "Ook x = −3"], ["Bij x² − 4 > 0 het antwoord −2 < x < 2", "Boven de x-as: x < −2 ∨ x > 2"]],
                [("Waarom controleren bij een wortelvergelijking?", "Door te kwadrateren kan er een oplossing bij komen die niet klopt. Vul elke oplossing in de oorspronkelijke vergelijking in."),
                 ("Wat betekent het teken ∨?", "‘Of’: x = 2 ∨ x = 3 betekent dat x 2 of 3 is.")])


# ============================================================ 3. Exponentiële functies en logaritmen
def logaritmen(lv):
    def regels():
        g = ch([2, 3, 5, 10])
        a, b = ch([(g ** 2, g ** 3), (g, g ** 4), (g ** 3, g ** 2), (g ** 5, g), (g ** 2, g ** 2)]) if g < 10 else ch([(10, 100), (100, 1000), (1000, 10), (10000, 10)])
        if ch([True, False]):
            v = round(math.log(a * b, g))
            pre = "" if g == 10 else "<sup>%d</sup>" % g
            return mq("Bereken %slog(%s) + %slog(%s)." % (pre, num(a), pre, num(b)), v, [round(math.log(a + b, g), 2), v - 1, round(math.log(a, g)) * round(math.log(b, g))],
                      "%slog(a) + %slog(b) = %slog(a · b) = %slog(%s) = <b>%d</b>." % (pre, pre, pre, pre, num(a * b), v), fmt=lambda z: dd(z))
        if a < b:
            a, b = b, a
        v = round(math.log(a / b, g))
        pre = "" if g == 10 else "<sup>%d</sup>" % g
        return mq("Bereken %slog(%s) − %slog(%s)." % (pre, num(a), pre, num(b)), v, [v + 1, round(math.log(a, g)) * round(math.log(b, g)), round(math.log(a, g))],
                  "%slog(a) − %slog(b) = %slog(a : b) = %slog(%s) = <b>%d</b>." % (pre, pre, pre, pre, num(a // b), v), fmt=lambda z: dd(z))

    def expvgl():
        g = ch([2, 3, 5])
        k = ri(1, 5 if g == 2 else 4)
        c = nz(-3, 3)
        x = k - c
        return mq("Los op: %d<sup>x %s %d</sup> = %s" % (g, "+" if c > 0 else MIN, abs(c), num(g ** k)), x, [k + c, k, g ** k - c],
                  "%s = %d%s, dus x %s %d = %d en x = <b>%s</b>." % (num(g ** k), g, sup(k), "+" if c > 0 else MIN, abs(c), k, sn(x)), fmt=lambda z: "x = " + sn(z))

    def logvgl():
        g = ch([2, 3, 4, 5, 10])
        c = ri(1, 4)
        a = ri(-6, 6)
        x = g ** c - a
        pre = "" if g == 10 else "<sup>%d</sup>" % g
        return mq("Los op: %slog(x %s %d) = %d" % (pre, "+" if a >= 0 else MIN, abs(a), c), x, [g * c - a, g ** c + a, c ** g - a],
                  "x %s %d = %d%s = %s, dus x = <b>%s</b>." % ("+" if a >= 0 else MIN, abs(a), g, sup(c), num(g ** c), sn(x)), fmt=lambda z: "x = " + sn(z))

    def ln():
        r = ch([0, 1, 2, 3])
        k = ri(2, 9)
        if r == 0:
            return mq("Vereenvoudig ln(e<sup>%d</sup>)." % k, k, [round(math.e * k, 2), 1, k * k], "ln en e heffen elkaar op: <b>%d</b>." % k, fmt=lambda z: dd(z))
        if r == 1:
            return mq("Vereenvoudig e<sup>ln(%d)</sup>." % k, k, [round(math.log(k), 2), round(math.e ** k), 1], "e en ln heffen elkaar op: <b>%d</b>." % k, fmt=lambda z: dd(z))
        if r == 2:
            c = ri(2, 30)
            v = math.log(c) / k
            return mq("Los op: e<sup>%dx</sup> = %d. Rond af op drie decimalen." % (k, c), round(v, 3), [round(math.log(c) * k, 3), round(c / k / math.e, 3), round(math.log10(c) / k, 3)],
                      "%dx = ln(%d), dus x = ln(%d) : %d ≈ <b>%s</b>." % (k, c, c, k, d3(v)), fmt=lambda z: "x ≈ " + d3(z))
        c = ri(1, 4)
        v = math.e ** c / k
        return mq("Los op: ln(%dx) = %d. Rond af op twee decimalen." % (k, c), round(v, 2), [round(math.e ** (c / k), 2), round(c / k, 2), round(math.e ** c * k, 2)],
                  "%dx = e%s, dus x = e%s : %d ≈ <b>%s</b>." % (k, sup(c), sup(c), k, d2(v)), fmt=lambda z: "x ≈ " + d2(z))

    def macht():
        g = ch([2, 3, 5, 10])
        a, b = ri(2, 6), ri(-3, 5)
        r = ch([0, 1, 2])
        if r == 0:
            return mq("Vereenvoudig %d<sup>%s</sup> · %d<sup>%s</sup> tot één macht van %d. Wat is de exponent?" % (g, sn(a), g, sn(b), g), a + b, [a * b, a - b, a + b + 1],
                      "Bij vermenigvuldigen tel je de exponenten op: %s + %s = <b>%s</b>." % (sn(a), par(b), sn(a + b)))
        if r == 1:
            return mq("Vereenvoudig (%d<sup>%d</sup>)<sup>%s</sup> tot één macht van %d. Wat is de exponent?" % (g, a, sn(b), g), a * b, [a + b, a - b if a - b != a * b else a * b + 1, a * b * 2],
                      "Bij een macht van een macht vermenigvuldig je: %d · %s = <b>%s</b>." % (a, par(b), sn(a * b)))
        return mq("Vereenvoudig %d<sup>%d</sup> : %d<sup>%s</sup> tot één macht van %d. Wat is de exponent?" % (g, a, g, sn(b), g), a - b, [a + b, F(a, b) if b else a * 2, a * b],
                  "Bij delen trek je de exponenten af: %d − %s = <b>%s</b>." % (a, par(b), sn(a - b)))

    sets = [("Rekenregels voor logaritmen", [(regels, 20)]), ("Exponentiële vergelijkingen", [(expvgl, 20)]), ("Logaritmische vergelijkingen", [(logvgl, 20)]),
            ("e en ln", [(ln, 20)]), ("Rekenregels voor machten", [(macht, 20)])]
    return unit("exponentiele-functies-en-logaritmen", "FG", "Exponentiële functies en logaritmen", "Exponenten en logaritmen",
                "Rekenen met machten en logaritmen, exponentiële en logaritmische vergelijkingen exact oplossen en werken met het getal e en de natuurlijke logaritme ln.",
                "Gratis wiskunde B-werkbladen havo/vwo: rekenregels voor machten en logaritmen, e en ln. 100 opgaven met uitleg en antwoorden.",
                "log(a · b) = log(a) + log(b)", "ᵍlog(x) = c betekent x = gᶜ. ln is de logaritme met grondtal e.", sets,
                ["Machten: aᵖ · aᵠ = aᵖ⁺ᵠ, aᵖ : aᵠ = aᵖ⁻ᵠ, (aᵖ)ᵠ = aᵖᵠ.",
                 "Logaritmen: ᵍlog(a) + ᵍlog(b) = ᵍlog(ab), ᵍlog(a) − ᵍlog(b) = ᵍlog(a : b). ᵍlog(x) = c betekent x = gᶜ.",
                 "ln(x) is ᵉlog(x) met e ≈ 2,718. ln(eˣ) = x en e^ln(x) = x."],
                [("2ˣ⁺¹ = 16", ["16 = 2⁴.", "x + 1 = 4."], "x = 3"), ("³log(x − 1) = 2", ["x − 1 = 3² = 9."], "x = 10")],
                [["log(a + b) = log(a) + log(b)", "log(a · b) = log(a) + log(b)"], ["2³ · 2⁴ = 2¹²", "Exponenten optellen: 2⁷"]],
                [("Waarom heet ln de natuurlijke logaritme?", "Omdat het grondtal e vanzelf opduikt bij groei en verval: de afgeleide van eˣ is weer eˣ."),
                 ("Mag je log van een negatief getal nemen?", "Nee, ᵍlog(x) bestaat alleen voor x > 0.")])


# ============================================================ 4. Differentiëren
def differentieren(lv):
    def macht():
        a = nz(-6, 8)
        n = ch([-3, -2, -1, F(1, 2), F(3, 2), 4, 5, 6])
        good = "f′(x) = %s" % mono(a * n, n - 1)
        return mcq("Differentieer f(x) = %s." % mono(a, n), good, ["f′(x) = %s" % mono(a * n, n + 1), "f′(x) = %s" % mono(a, n - 1), "f′(x) = %s" % mono(a * (n - 1), n - 1)],
                   "(axⁿ)′ = n · a · xⁿ⁻¹: <b>%s</b>." % good)

    def wortel():
        a = nz(-6, 8)
        r = ch(["√x", "1/x", "1/x²"])
        if r == "√x":
            good = "f′(x) = %s" % frac_over(F(a, 2), "√x")
            return mcq("Differentieer f(x) = %s√x." % ("" if a == 1 else MIN if a == -1 else sn(a)), good,
                       ["f′(x) = %s√x" % coefs(F(a, 2)), "f′(x) = %s" % frac_over(F(a), "√x"), "f′(x) = %s" % frac_over(F(a, 2), "x")],
                       "√x = x^½, dus de afgeleide is ½ · x^(−½) = 1 : (2√x): <b>%s</b>." % good)
        if r == "1/x":
            good = "f′(x) = %s" % frac_over(F(-a), "x²")
            return mcq("Differentieer f(x) = %s." % frac_over(F(a), "x"), good, ["f′(x) = %s" % frac_over(F(a), "x²"), "f′(x) = %s" % frac_over(F(-a), "x"), "f′(x) = %s" % sn(-a)],
                       "%s = %s, dus f′(x) = %s: <b>%s</b>." % (frac_over(F(a), "x"), mono(a, -1), mono(-a, -2), good))
        good = "f′(x) = %s" % frac_over(F(-2 * a), "x³")
        return mcq("Differentieer f(x) = %s." % frac_over(F(a), "x²"), good, ["f′(x) = %s" % frac_over(F(2 * a), "x³"), "f′(x) = %s" % frac_over(F(-a), "x³"), "f′(x) = %s" % frac_over(F(-2 * a), "x")],
                   "%s = %s, dus f′(x) = %s: <b>%s</b>." % (frac_over(F(a), "x²"), mono(a, -2), mono(-2 * a, -3), good))

    def keten():
        a, b = nz(-5, 6), nz(-9, 9)
        n = ri(2, 6)
        k = nz(-3, 4)
        inner = lin(a, b)
        good = "f′(x) = %s(%s)%s" % (coefs(k * n * a), inner, sup(n - 1) if n > 2 else "")
        return mcq("Differentieer f(x) = %s(%s)%s met de kettingregel." % (coefs(k), inner, sup(n)), good,
                   ["f′(x) = %s(%s)%s" % (coefs(k * n), inner, sup(n - 1) if n > 2 else ""), "f′(x) = %s(%s)%s" % (coefs(k * n * a), inner, sup(n)),
                    "f′(x) = %s%s" % (coefs(k * n), "x" + sup(n - 1) if n > 2 else "x")],
                   "Buitenste afgeleide %s · (…)%s, keer de afgeleide van %s, dat is %s: <b>%s</b>." % (sn(n * k), sup(n - 1) if n > 2 else "", inner, sn(a), good))

    def product():
        a, b = nz(-5, 5), nz(-6, 6)
        c, d = nz(-5, 5), nz(-6, 6)
        # (ax + b)(cx + d) → afgeleide 2acx + (ad + bc)
        good = "f′(x) = %s" % expr([(2 * a * c, "x"), (a * d + b * c, "")])
        return mcq("Differentieer f(x) = (%s)(%s) met de productregel." % (lin(a, b), lin(c, d)), good,
                   ["f′(x) = %s" % sn(a * c), "f′(x) = %s" % expr([(a * c, "x"), (a * d + b * c, "")]), "f′(x) = %s" % expr([(2 * a * c, "x"), (b * d, "")])],
                   "f′ = %s · (%s) + (%s) · %s = <b>%s</b>." % (sn(a), lin(c, d), lin(a, b), par(c), good[8:]))

    def exp():
        k = nz(-5, 6)
        a = nz(-6, 6)
        r = ch(["e", "ln", "sin", "cos"])
        if r == "e":
            good = "f′(x) = %se<sup>%s</sup>" % (coefs(a * k), mono_str(k))
            return mcq("Differentieer f(x) = %se<sup>%s</sup>." % (coefs(a), mono_str(k)), good, ["f′(x) = %se<sup>%s</sup>" % (coefs(a), mono_str(k)), "f′(x) = %se<sup>%s</sup>" % (coefs(a * k), mono_str(k - 1) if k != 1 else "0"),
                                                                                                   "f′(x) = %se<sup>%s</sup>" % (coefs(a * k), mono_str(k) + MIN + "1")],
                       "(e<sup>kx</sup>)′ = k · e<sup>kx</sup>: <b>%s</b>." % good)
        if r == "ln":
            good = "f′(x) = %s" % frac_over(F(a), "x")
            return mcq("Differentieer f(x) = %sln(%sx)." % (coefs(a), "" if abs(k) == 1 and k > 0 else sn(abs(k))), good,
                       ["f′(x) = %s" % frac_over(F(a * abs(k)), "x"), "f′(x) = %sln(x)" % coefs(a), "f′(x) = %s" % frac_over(F(a), "%sx" % sn(abs(k))) if abs(k) != 1 else "f′(x) = %s" % sn(a)],
                       "ln(kx) = ln(k) + ln(x), dus de afgeleide is a : x: <b>%s</b>." % good)
        if r == "sin":
            good = "f′(x) = %scos(%s)" % (coefs(a * k), mono_str(k))
            return mcq("Differentieer f(x) = %ssin(%s)." % (coefs(a), mono_str(k)), good, ["f′(x) = %scos(%s)" % (coefs(a), mono_str(k)), "f′(x) = %ssin(%s)" % (coefs(-a * k), mono_str(k)),
                                                                                           "f′(x) = %scos(%s)" % (coefs(-a * k), mono_str(k))],
                       "(sin(kx))′ = k · cos(kx): <b>%s</b>." % good)
        good = "f′(x) = %ssin(%s)" % (coefs(-a * k), mono_str(k))
        return mcq("Differentieer f(x) = %scos(%s)." % (coefs(a), mono_str(k)), good, ["f′(x) = %ssin(%s)" % (coefs(a * k), mono_str(k)), "f′(x) = %scos(%s)" % (coefs(-a * k), mono_str(k)),
                                                                                       "f′(x) = %ssin(%s)" % (coefs(-a), mono_str(k))],
                   "(cos(kx))′ = −k · sin(kx): <b>%s</b>." % good)

    sets = [("Machten differentiëren", [(macht, 20)]), ("Wortels en breuken", [(wortel, 20)]), ("De kettingregel", [(keten, 20)]),
            ("De productregel", [(product, 20)]), ("e, ln, sin en cos", [(exp, 20)])]
    return unit("differentieren", "DI", "Differentiëren: rekenregels", "Differentiëren",
                "Functies differentiëren met de machtsregel, ook bij wortels en negatieve exponenten, met de kettingregel en de productregel, en de afgeleiden van eˣ, ln(x), sin(x) en cos(x) gebruiken.",
                "Gratis wiskunde B-werkbladen havo/vwo: differentiëren met machtsregel, kettingregel en productregel. 100 opgaven met uitleg en antwoorden.",
                "(axⁿ)′ = n · a · xⁿ⁻¹", "Kettingregel: buitenste afgeleide keer binnenste afgeleide.", sets,
                ["Machtsregel: (axⁿ)′ = n · a · xⁿ⁻¹. Schrijf wortels en breuken eerst als macht: √x = x^½, 1/x = x⁻¹.",
                 "Kettingregel: bij f(g(x)) is de afgeleide f′(g(x)) · g′(x). Productregel: (f · g)′ = f′ · g + f · g′.",
                 "(eˣ)′ = eˣ, (ln x)′ = 1 : x, (sin x)′ = cos x en (cos x)′ = −sin x."],
                [("(2x + 1)³", ["3(2x + 1)² · 2."], "6(2x + 1)²"), ("4√x", ["4 · ½ · x^(−½)."], "2 : √x")],
                [["((3x + 1)²)′ = 2(3x + 1)", "Keer de binnenste afgeleide: 6(3x + 1)"], ["(cos x)′ = sin x", "(cos x)′ = −sin x"]],
                [("Wanneer gebruik je de kettingregel?", "Als er een functie in een functie staat, zoals (2x + 1)⁵, √(x² + 1) of e^(3x)."),
                 ("Kun je ook eerst haakjes wegwerken?", "Ja, bij (x + 1)(x − 2) gaat dat snel. Bij (2x + 1)⁵ is de kettingregel veel handiger.")])


def mono_str(k):
    return "x" if k == 1 else MIN + "x" if k == -1 else sn(k) + "x"


def coefs(k):
    return "" if k == 1 else MIN if k == -1 else sn(k)


def mono(a, n):
    n = F(n)
    a = F(a)
    if n == 0:
        return sn(a)
    if n == 1:
        return coefs(a) + "x"
    if n.denominator == 1:
        return coefs(a) + "x" + sup(n.numerator).replace("-", MIN)
    return coefs(a) + "x<sup>%s</sup>" % (("%s%d/%d" % (MIN if n < 0 else "", abs(n.numerator), n.denominator)))


def frac_over(a, den):
    a = F(a)
    s = MIN if a < 0 else ""
    a = abs(a)
    return s + "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s%s</span></span>" % (num(a.numerator), "" if a.denominator == 1 else str(a.denominator), den)


# ============================================================ 5. Raaklijnen en extremen
def raaklijnen(lv):
    def rnd_poly(deg):
        cs = {deg: nz(-3, 3)}
        for e in range(deg - 1, -1, -1):
            cs[e] = ri(-6, 6)
        return cs

    def raak():
        cs = rnd_poly(ch([2, 3]))
        p = ri(-3, 3)
        a = pval(deriv(cs), p)
        b = pval(cs, p) - a * p
        good = "y = " + lin(a, b)
        return mcq("Stel de vergelijking op van de raaklijn aan de grafiek van f(x) = %s in het punt met x = %s." % (poly(cs), sn(p)), good,
                   ["y = " + lin(a, pval(cs, p)), "y = " + lin(pval(cs, p), b), "y = " + lin(-a, b + 2 * a * p) if a else "y = " + lin(1, b)],
                   "f′(%s) = %s en f(%s) = %s. Dan b = %s − %s · %s = %s: <b>%s</b>." % (sn(p), sn(a), sn(p), sn(pval(cs, p)), sn(pval(cs, p)), par(a), par(p), sn(b), good))

    def extr():
        a = ch([1, -1, 2, -2])
        r1, r2 = sorted(V.R.sample(range(-5, 6), 2))
        # f'(x) = 3a(x − r1)(x − r2) → f = a x³ − 3a/2 (r1 + r2) x² + 3a r1 r2 x + c
        b2 = F(-3 * a * (r1 + r2), 2)
        if b2.denominator != 1:
            return None
        c = ri(-8, 8)
        cs = {3: a, 2: b2, 1: 3 * a * r1 * r2, 0: c}
        good = "x = %s en x = %s" % (sn(r1), sn(r2))
        return mcq("Voor welke x heeft f(x) = %s een extreme waarde?" % poly(cs), good,
                   ["x = %s en x = %s" % (sn(-r2), sn(-r1)), "x = %s en x = %s" % (sn(r1 * 3), sn(r2 * 3)) if r1 or r2 else "x = 1 en x = 2", "x = 0 en x = %s" % sn(r1 + r2) if r1 + r2 else "x = 0"],
                   "f′(x) = %s = 0 geeft <b>%s</b>." % (poly(deriv(cs)), good))

    def waarde():
        a = ch([1, -1, 2, -2, 3])
        p = ri(-5, 5)
        q = ri(-12, 12)
        cs = {2: a, 1: -2 * a * p, 0: a * p * p + q}
        return mq("Bereken de %s van f(x) = %s." % ("minimale waarde" if a > 0 else "maximale waarde", poly(cs)), q, [p, a * p * p + q, -q if q else 1],
                  "f′(x) = %s = 0 geeft x = %s, en f(%s) = <b>%s</b>." % (poly(deriv(cs)), sn(p), sn(p), sn(q)))

    def snijhoek():
        cs = rnd_poly(2)
        p = ri(-3, 3)
        a = pval(deriv(cs), p)
        ang = math.degrees(math.atan(float(a)))
        if a == 0:
            return None
        return mq("Bereken de hoek (in graden) die de raaklijn aan y = %s in x = %s maakt met de positieve x-as. Rond af op één decimaal." % (poly(cs), sn(p)), round(ang, 1),
                  [round(90 - ang, 1), round(float(a), 1), round(-ang, 1)], "Helling f′(%s) = %s, hoek = tan⁻¹(%s) ≈ <b>%s°</b>." % (sn(p), sn(a), sn(a), d1(ang)), fmt=lambda z: d1(z) + "°")

    def opt():
        P = ri(10, 60) * 2
        good = P / 4
        return mq("Een rechthoek heeft een omtrek van %d cm. Bij welke breedte is de oppervlakte maximaal?" % P, good, [P / 2, P / 8, P / 3],
                  "A = b(%s − b) = %sb − b². A′ = %s − 2b = 0 geeft b = <b>%s cm</b> (een vierkant)." % (dd(P / 2), dd(P / 2), dd(P / 2), dd(good)), fmt=lambda z: dd(z) + " cm")

    sets = [("Raaklijnen opstellen", [(raak, 20)]), ("Extremen vinden", [(extr, 20)]), ("Maximale en minimale waarde", [(waarde, 20)]),
            ("Hellingshoek van een raaklijn", [(snijhoek, 20)]), ("Optimaliseren en door elkaar", [(opt, 8), (raak, 6), (extr, 6)])]
    return unit("raaklijnen-en-extremen", "DI", "Raaklijnen en extreme waarden", "Raaklijnen en extremen",
                "Met de afgeleide de vergelijking van een raaklijn opstellen, extreme waarden en toppen berekenen, de hellingshoek van een raaklijn bepalen en eenvoudige optimaliseringsproblemen oplossen.",
                "Gratis wiskunde B-werkbladen havo/vwo: raaklijnen, extremen en optimaliseren met de afgeleide. 100 opgaven met uitleg en antwoorden.",
                "Raaklijn: y = f′(p)(x − p) + f(p)", "Extreme waarde: los f′(x) = 0 op en vul in.", sets,
                ["De raaklijn in x = p heeft helling f′(p) en gaat door (p, f(p)). Vul dat in in y = ax + b en bereken b.",
                 "In een top (extreme waarde) is f′(x) = 0. Los die vergelijking op en bereken f(x) voor de waarde.",
                 "De hoek met de x-as vind je met tan⁻¹(helling)."],
                [("y = x² in x = 3", ["f′(3) = 6, f(3) = 9.", "9 = 6 · 3 + b."], "y = 6x − 9"), ("top van x² − 8x + 3", ["2x − 8 = 0."], "x = 4, f(4) = −13")],
                [["De helling van de raaklijn is f(p)", "De helling is f′(p)"], ["Bij f′(x) = 0 de x-waarde als extreme waarde geven", "De extreme waarde is f(x), niet x"]],
                [("Hoe weet je of het een maximum of minimum is?", "Kijk naar het teken van f′ links en rechts van het punt, of naar de grafiek."),
                 ("Wat is optimaliseren?", "Een grootheid (oppervlakte, kosten) zo groot of zo klein mogelijk maken met behulp van de afgeleide.")])


# ============================================================ 6. Integreren en oppervlakte
def integreren(lv):
    def prim_of(cs):
        return {e + 1: F(c, e + 1) for e, c in cs.items() if c}

    def primitief():
        cs = {ri(1, 4): nz(-6, 8), 0: ri(-9, 9)}
        e2 = ch([x for x in range(1, 4) if x not in cs])
        cs[e2] = nz(-5, 5)
        P = prim_of(cs)
        good = "F(x) = %s + c" % poly(P)
        w1 = {e: c * e for e, c in cs.items()}
        w2 = {e + 1: c for e, c in cs.items()}
        w3 = {e - 1: c * e for e, c in cs.items() if e}
        return mcq("Wat is een primitieve van f(x) = %s?" % poly(cs), good, ["F(x) = %s + c" % poly(w) for w in (w2, w3) if poly(w) != poly(P)] + ["F(x) = %s + c" % poly({e + 1: c * (e + 1) for e, c in cs.items()})],
                   "Bij primitiveren: exponent één hoger en delen door de nieuwe exponent: <b>%s</b>." % good)

    def bepaald():
        cs = {2: nz(-3, 3) * 3, 1: ri(-6, 6) * 2, 0: ri(-6, 6)}
        a = ri(-2, 1)
        b = a + ri(1, 3)
        P = prim_of(cs)
        v = pval(P, b) - pval(P, a)
        return mq("Bereken ∫ van %s tot %s van (%s) dx." % (sn(a), sn(b), poly(cs)), v, [pval(cs, b) - pval(cs, a), pval(P, b), v + 1],
                  "F(x) = %s. F(%s) − F(%s) = %s − %s = <b>%s</b>." % (poly(P), sn(b), sn(a), sn(pval(P, b)), par(pval(P, a)), sn(v)))

    def opp():
        r1, r2 = sorted(V.R.sample(range(-4, 6), 2))
        a = ch([-1, 1])
        cs = {2: -a, 1: a * (r1 + r2), 0: -a * r1 * r2}
        P = prim_of(cs)
        v = abs(pval(P, r2) - pval(P, r1))
        return mq("De grafiek van f(x) = %s sluit met de x-as een vlakdeel in. Bereken de oppervlakte daarvan." % poly(cs), v, [v * 2, pval(cs, F(r1 + r2, 2)), F(r2 - r1, 1) ** 2],
                  "Nulpunten %s en %s. ∫ van %s tot %s geeft <b>%s</b>." % (sn(r1), sn(r2), sn(r1), sn(r2), sn(v)))

    def andere():
        r = ch(["e", "1/x", "sin", "cos", "√"])
        a = nz(-5, 6)
        k = nz(-4, 5)
        if r == "e":
            good = "F(x) = %se<sup>%s</sup> + c" % (coefs(F(a, k)), mono_str(k))
            return mcq("Wat is een primitieve van f(x) = %se<sup>%s</sup>?" % (coefs(a), mono_str(k)), good, ["F(x) = %se<sup>%s</sup> + c" % (coefs(a * k), mono_str(k)),
                                                                                                                "F(x) = %se<sup>%s</sup> + c" % (coefs(a), mono_str(k)), "F(x) = %sx · e<sup>%s</sup> + c" % (coefs(a), mono_str(k))],
                       "Een primitieve van e<sup>kx</sup> is (1/k) · e<sup>kx</sup>: <b>%s</b>." % good)
        if r == "1/x":
            good = "F(x) = %sln|x| + c" % coefs(a)
            return mcq("Wat is een primitieve van f(x) = %s?" % frac_over(F(a), "x"), good, ["F(x) = %s + c" % frac_over(F(-a), "x²"), "F(x) = %sx² + c" % coefs(F(a, 2)), "F(x) = %se<sup>x</sup> + c" % coefs(a)],
                       "Een primitieve van 1/x is ln|x|: <b>%s</b>." % good)
        if r == "sin":
            good = "F(x) = %scos(%s) + c" % (coefs(F(-a, k)), mono_str(k))
            return mcq("Wat is een primitieve van f(x) = %ssin(%s)?" % (coefs(a), mono_str(k)), good, ["F(x) = %scos(%s) + c" % (coefs(F(a, k)), mono_str(k)),
                                                                                                         "F(x) = %scos(%s) + c" % (coefs(-a * k), mono_str(k)), "F(x) = %ssin(%s) + c" % (coefs(F(-a, k)), mono_str(k))],
                       "Een primitieve van sin(kx) is −(1/k) · cos(kx): <b>%s</b>." % good)
        if r == "cos":
            good = "F(x) = %ssin(%s) + c" % (coefs(F(a, k)), mono_str(k))
            return mcq("Wat is een primitieve van f(x) = %scos(%s)?" % (coefs(a), mono_str(k)), good, ["F(x) = %ssin(%s) + c" % (coefs(F(-a, k)), mono_str(k)),
                                                                                                         "F(x) = %ssin(%s) + c" % (coefs(a * k), mono_str(k)), "F(x) = %scos(%s) + c" % (coefs(F(a, k)), mono_str(k))],
                       "Een primitieve van cos(kx) is (1/k) · sin(kx): <b>%s</b>." % good)
        a = ri(1, 9) * 3
        good = "F(x) = %sx√x + c" % coefs(F(2 * a, 3))
        return mcq("Wat is een primitieve van f(x) = %s√x?" % coefs(a), good, ["F(x) = %s√x + c" % coefs(F(a, 2)), "F(x) = %s + c" % frac_over(F(a, 2), "√x"), "F(x) = %sx√x + c" % coefs(F(3 * a, 2))],
                   "√x = x^½, primitieve (2/3) · x^(3/2) = (2/3)x√x: <b>%s</b>." % good)

    sets = [("Primitieven van polynomen", [(primitief, 20)]), ("Bepaalde integralen", [(bepaald, 20)]), ("Oppervlakte onder een grafiek", [(opp, 20)]),
            ("Primitieven van e, 1/x, sin en cos", [(andere, 20)]), ("Door elkaar", [(primitief, 7), (bepaald, 7), (andere, 6)])]
    return unit("integreren-en-oppervlakte", "DI", "Integreren en oppervlakte", "Integreren",
                "Primitieven van polynomen, machten, eˣ, 1/x, sin en cos bepalen, bepaalde integralen berekenen met de hoofdstelling en de oppervlakte van een vlakdeel tussen grafiek en x-as berekenen.",
                "Gratis wiskunde B-werkbladen havo/vwo: primitiveren, bepaalde integralen en oppervlakte. 100 opgaven met uitleg en antwoorden.",
                "∫ f(x) dx = F(b) − F(a)", "Primitiveren is terugrekenen: F′(x) = f(x).", sets,
                ["Een primitieve F van f is een functie met F′ = f. Bij een macht: xⁿ wordt xⁿ⁺¹ : (n + 1). Tel er een constante c bij.",
                 "Een bepaalde integraal van a tot b bereken je met F(b) − F(a).",
                 "De oppervlakte tussen een grafiek en de x-as vind je met de integraal tussen de nulpunten. Ligt het vlakdeel onder de x-as, neem dan de absolute waarde."],
                [("f(x) = 6x² + 4x", ["2x³ + 2x²."], "F(x) = 2x³ + 2x² + c"), ("∫ van 0 tot 2 van 3x² dx", ["F(x) = x³.", "8 − 0."], "8")],
                [["Primitieve van x³ is 3x²", "Dat is de afgeleide; de primitieve is ¼x⁴"], ["F(a) − F(b)", "Altijd F(b) − F(a)"]],
                [("Waarom staat er + c?", "Constanten verdwijnen bij differentiëren. Daarom zijn er oneindig veel primitieven die alleen in c verschillen."),
                 ("Kan een integraal negatief zijn?", "Ja, als de grafiek onder de x-as ligt. Een oppervlakte is wel altijd positief.")])


# ============================================================ 7. Goniometrische functies
EX = {0: "0", 30: "½", 45: "½√2", 60: "½√3", 90: "1"}


def exact(deg, f):
    deg %= 360
    s = math.sin(math.radians(deg)) if f == "sin" else math.cos(math.radians(deg))
    ref = {0: 0, 30: 30, 45: 45, 60: 60, 90: 90}
    base = deg % 180
    b = base if base <= 90 else 180 - base
    v = EX[b] if b in EX else None
    if f == "cos":
        b2 = 90 - b
        v = EX[b2]
    if abs(s) < 1e-9:
        return "0"
    return (MIN if s < 0 else "") + v


def gonio(lv):
    HOEK = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]

    def rad():
        d = ch([x for x in HOEK if x] + [360, 75, 15, 105])
        if ch([True, False]):
            return mcq("Schrijf %d° in radialen." % d, pis(F(d, 180)), [pis(F(d, 360)), pis(F(d, 90)), "%s" % dd(round(d / 180, 2)), pis(F(180, d))],
                       "Deel door 180 en vermenigvuldig met π: %d° = <b>%s</b>." % (d, pis(F(d, 180))))
        return mq("Hoeveel graden is %s radialen?" % pis(F(d, 180)), d, [d * 2, d // 2 if d % 2 == 0 else d + 90, 180 - d if d != 90 else 45],
                  "π rad = 180°, dus %s = <b>%d°</b>." % (pis(F(d, 180)), d), fmt=lambda z: "%d°" % z)

    def waarde():
        d = ch(HOEK)
        f = ch(["sin", "cos"])
        good = exact(d, f)
        alle = ["0", "½", "½√2", "½√3", "1", MIN + "½", MIN + "½√2", MIN + "½√3", MIN + "1"]
        wrong = [exact(d, "cos" if f == "sin" else "sin"), (good[1:] if good.startswith(MIN) else MIN + good) if good != "0" else "1"] + [x for x in alle if x != good]
        return mcq("Bereken exact: %s(%s)" % (f, pis(F(d, 180))), good, [w for w in wrong if w != good],
                   "Op de eenheidscirkel bij %s (%d°): %s = <b>%s</b>." % (pis(F(d, 180)), d, f, good))

    def kenmerk():
        a = ch([1, 2, 3, 4, 5, F(1, 2)])
        b = ch([1, 2, 3, 4, F(1, 2), F(1, 3)])
        d = ri(-5, 5)
        c = ch([0, F(1, 2), F(1, 4), F(1, 3), 1])
        f = ch(["sin", "cos"])
        arg = ("%s(x %s %s)" % (coefs(b), MIN, pis(c)) if c else "%sx" % coefs(b)) if b != 1 else ("x %s %s" % (MIN, pis(c)) if c else "x")
        form = "y = %s%s%s(%s)" % (sn(d) + " + " if d else "", coefs(a), f, arg)
        form = form.replace("+ " + MIN, MIN + " ")
        r = ch(["amp", "per", "even"])
        if r == "amp":
            return mcq("Wat is de amplitude van %s?" % form, sn(a), [sn(b), sn(d) if d != a else sn(a * 2), sn(a * 2), sn(F(1, a))],
                       "De amplitude is het getal voor %s: <b>%s</b>." % (f, sn(a)))
        if r == "per":
            return mcq("Wat is de periode van %s?" % form, pis(2 / F(b)), [pis(F(b)), pis(F(b, 2)) if b != 2 else "4", pis(2 * F(b)) if b != 1 else "π"],
                       "Periode = 2π : %s = <b>%s</b>." % (sn(b), pis(2 / F(b))))
        return mcq("Wat is de evenwichtsstand van %s?" % form, "y = " + sn(d), ["y = " + sn(a), "y = " + sn(-d) if d else "y = 1", "y = " + sn(d + a)],
                   "Het getal dat erbij opgeteld wordt: <b>y = %s</b>." % sn(d))

    def maxmin():
        a = ri(1, 6)
        d = ri(-6, 8)
        f = ch(["sin", "cos"])
        b = ch([1, 2, 3])
        form = "y = %s%s%s(%sx)" % (sn(d) + " + " if d else "", coefs(a), f, coefs(b))
        if ch([True, False]):
            return mq("Wat is de maximale waarde van %s?" % form, d + a, [d - a, a, d + a * b], "Evenwichtsstand %s plus amplitude %d: <b>%s</b>." % (sn(d), a, sn(d + a)))
        return mq("Wat is de minimale waarde van %s?" % form, d - a, [d + a, -a, d - a * b if b > 1 else -d - a], "Evenwichtsstand %s min amplitude %d: <b>%s</b>." % (sn(d), a, sn(d - a)))

    sets = [("Graden en radialen", [(rad, 20)]), ("Exacte waarden op de eenheidscirkel", [(waarde, 20)]), ("Amplitude, periode en evenwichtsstand", [(kenmerk, 20)]),
            ("Maximum en minimum", [(maxmin, 20)]), ("Door elkaar", [(rad, 7), (waarde, 7), (kenmerk, 6)])]
    return unit("goniometrische-functies", "GF", "Goniometrische functies", "Goniometrische functies",
                "Werken met radialen en de eenheidscirkel, exacte waarden van sinus en cosinus bepalen en bij y = a + b · sin(c(x − d)) de amplitude, periode, evenwichtsstand en de uiterste waarden aflezen.",
                "Gratis wiskunde B-werkbladen havo/vwo: radialen, eenheidscirkel, amplitude en periode. 100 opgaven met uitleg en antwoorden.",
                "π rad = 180°", "Bij y = a + b sin(c(x − d)): amplitude b, periode 2π : c, evenwicht a.", sets,
                ["Een hoek in radialen is de booglengte op de eenheidscirkel: 180° = π rad. Deel graden door 180 en vermenigvuldig met π.",
                 "Op de eenheidscirkel is het punt bij hoek t gelijk aan (cos t, sin t). Exacte waarden: ½, ½√2, ½√3 en de tekens per kwadrant.",
                 "Bij y = a + b sin(c(x − d)) is a de evenwichtsstand, |b| de amplitude, 2π : c de periode en d het beginpunt."],
                [("sin(⅚π)", ["⅚π = 150°.", "sin 150° = sin 30°."], "½"), ("y = 3 + 2sin(4x)", ["Periode 2π : 4."], "amplitude 2, periode ½π")],
                [["cos(⅓π) = ½√3", "cos(⅓π) = ½; sin(⅓π) = ½√3"], ["Periode van sin(2x) is 4π", "De periode is 2π : 2 = π"]],
                [("Waarom radialen?", "Met radialen worden formules eenvoudiger, zoals (sin x)′ = cos x. Die regel klopt alleen in radialen."),
                 ("Wat is een sinusoïde?", "Een grafiek die eruitziet als een golf, beschreven door y = a + b sin(c(x − d)).")])


# ============================================================ 8. Goniometrische vergelijkingen
def gonvgl(lv):
    VAL = {"½": [30, 150], "½√2": [45, 135], "½√3": [60, 120], "1": [90], "0": [0, 180], MIN + "½": [210, 330], MIN + "½√2": [225, 315], MIN + "½√3": [240, 300], MIN + "1": [270]}
    VALC = {"½": [60, 300], "½√2": [45, 315], "½√3": [30, 330], "1": [0], "0": [90, 270], MIN + "½": [120, 240], MIN + "½√2": [135, 225], MIN + "½√3": [150, 210], MIN + "1": [180]}

    def sols(d):
        return setstr([pis(F(x, 180)) for x in d])

    def basis():
        f = ch(["sin", "cos"])
        tab = VAL if f == "sin" else VALC
        v = ch(list(tab))
        good = sols(tab[v])
        other = VALC if f == "sin" else VAL
        neg = (v[1:] if v.startswith(MIN) else MIN + v) if v != "0" else "1"
        return mcq("Los exact op op [0, 2π): %s(x) = %s" % (f, v), good, [sols(other[v]), sols(tab[neg]), sols(tab[v][:1]) if len(tab[v]) > 1 else sols([tab[v][0] + 180])],
                   "Kijk op de eenheidscirkel waar de %s %s is: <b>%s</b>." % ("y-coördinaat (sinus)" if f == "sin" else "x-coördinaat (cosinus)", v, good))

    def basis2():
        f = ch(["sin", "cos"])
        tab = VAL if f == "sin" else VALC
        v, form = ch([("½", "2%s(x) = 1"), ("½√2", "2%s(x) = √2"), ("½√3", "2%s(x) = √3"), (MIN + "½", "2%s(x) + 1 = 0"), (MIN + "½√2", "2%s(x) + √2 = 0"),
                      (MIN + "½√3", "2%s(x) + √3 = 0"), ("1", "3%s(x) − 3 = 0"), (MIN + "1", "%s(x) + 1 = 0")])
        good = sols(tab[v])
        other = VALC if f == "sin" else VAL
        return mcq("Los exact op op [0, 2π): %s" % (form % f), good, [sols(other[v]), sols(tab[v][:1]) if len(tab[v]) > 1 else sols([(tab[v][0] + 180) % 360]), sols([(x + 180) % 360 for x in tab[v]])],
                   "Herleid eerst: %s(x) = %s. Dan op de eenheidscirkel: <b>%s</b>." % (f, v, good))

    def algemeen():
        f = ch(["sin", "cos"])
        v = ch(["½", "½√2", "½√3", MIN + "½", MIN + "½√2", MIN + "½√3"])
        tab = VAL if f == "sin" else VALC
        x1, x2 = tab[v]
        if ch([True, False]):
            good = "x = %d° + k · 360° ∨ x = %d° + k · 360°" % (x1, x2)
            return mcq("Geef in graden alle oplossingen van %s(x) = %s." % (f, v), good,
                       ["x = %d° + k · 180° ∨ x = %d° + k · 180°" % (x1, x2), "x = %d° + k · 360°" % x1,
                        "x = %d° + k · 360° ∨ x = %d° + k · 360°" % (x1, (-x1 if f == "sin" else 180 - x1) % 360)],
                       "Twee oplossingen per 360°, daarna steeds + k · 360°: <b>%s</b>." % good)
        good = "x = %s + k · 2π ∨ x = %s + k · 2π" % (pis(F(x1, 180)), pis(F(x2, 180)))
        return mcq("Geef alle oplossingen van %s(x) = %s." % (f, v), good,
                   ["x = %s + k · π ∨ x = %s + k · π" % (pis(F(x1, 180)), pis(F(x2, 180))), "x = %s + k · 2π" % pis(F(x1, 180)),
                    "x = %s + k · 2π ∨ x = %s + k · 2π" % (pis(F(x1, 180)), pis(F(-x1 if f == "sin" else 180 - x1, 180)))],
                   "Twee oplossingen per periode, daarna steeds + k · 2π: <b>%s</b>." % good)

    def met_k():
        k = ch([2, 3, 4])
        f = ch(["sin", "cos"])
        tab = VAL if f == "sin" else VALC
        v = ch(["½", "½√2", "½√3", "1", "0"])
        xs = sorted(set(F(x + 360 * j, 180 * k) for x in tab[v] for j in range(k)))
        n = len([x for x in xs if x < 2])
        return mq("Hoeveel oplossingen heeft %s(%dx) = %s op [0, 2π)?" % (f, k, v), n, [len(tab[v]), n // 2 if n > 2 else n + 2, n * 2], "De periode is 2π : %d, dus %d keer zoveel oplossingen: <b>%d</b>." % (k, k, n))

    def rekenmachine():
        f = ch(["sin", "cos"])
        c = ri(10, 90) / 100 * ch([1, -1])
        x1 = math.asin(c) if f == "sin" else math.acos(c)
        if f == "sin":
            a, b = (x1 if x1 >= 0 else x1 + 2 * math.pi), math.pi - x1
        else:
            a, b = x1, 2 * math.pi - x1
        a, b = sorted([a % (2 * math.pi), b % (2 * math.pi)])
        good = setstr([d2(a), d2(b)])
        return mcq("Los op op [0, 2π): %s(x) = %s. Rond af op twee decimalen." % (f, dd(c)), good,
                   [setstr([d2(x1), d2(x1 + math.pi)]), setstr([d2(a)]), setstr([d2(math.degrees(a)), d2(math.degrees(b))])],
                   "%s⁻¹(%s) ≈ %s; de tweede oplossing vind je met de symmetrie van de eenheidscirkel: <b>%s</b>." % (f, dd(c), d2(x1), good))

    def tangens():
        v = ch(["1", MIN + "1", "√3", MIN + "√3", "⅓√3", MIN + "⅓√3", "0"])
        d = {"1": 45, MIN + "1": 135, "√3": 60, MIN + "√3": 120, "⅓√3": 30, MIN + "⅓√3": 150, "0": 0}[v]
        good = "x = %s + k · π" % pis(F(d, 180))
        return mcq("Geef alle oplossingen van tan(x) = %s." % v, good, ["x = %s + k · 2π" % pis(F(d, 180)), "x = %s + k · π" % pis(F(90 - d if d <= 90 else 270 - d, 180)),
                                                                     "x = %s + k · π" % pis(F(-d, 180)), "x = %s + k · π" % pis(F(d + 90, 180)), "x = %s + k · ½π" % pis(F(d, 180))],
                   "tan heeft periode π: <b>%s</b>." % good)

    sets = [("Basisvergelijkingen op [0, 2π)", [(basis, 12), (basis2, 8)]), ("Alle oplossingen", [(algemeen, 14), (tangens, 6)]), ("Meer oplossingen door een factor", [(met_k, 20)]),
            ("Met de rekenmachine", [(rekenmachine, 20)]), ("Door elkaar", [(basis2, 5), (algemeen, 5), (rekenmachine, 10)])]
    return unit("goniometrische-vergelijkingen", "GF", "Goniometrische vergelijkingen", "Goniometrische vergelijkingen",
                "Vergelijkingen met sinus, cosinus en tangens exact en met de rekenmachine oplossen, met behulp van de eenheidscirkel alle oplossingen geven en het aantal oplossingen op een interval bepalen.",
                "Gratis wiskunde B-werkbladen havo/vwo: goniometrische vergelijkingen exact oplossen op de eenheidscirkel. 100 opgaven met uitleg en antwoorden.",
                "Twee oplossingen per periode", "sin x = c: x = t of x = π − t. cos x = c: x = t of x = −t.", sets,
                ["Bij sin(x) = c zijn er per periode twee oplossingen: x = t en x = π − t. Bij cos(x) = c: x = t en x = −t (= 2π − t).",
                 "Alle oplossingen krijg je door er k · 2π bij op te tellen. Bij tan(x) is de periode π.",
                 "Staat er sin(kx), dan wordt de periode 2π : k en krijg je k keer zoveel oplossingen op [0, 2π)."],
                [("sin x = ½", ["x = ⅙π of x = π − ⅙π."], "x = ⅙π ∨ x = ⅚π"), ("cos x = 0", ["Waar de x-coördinaat 0 is."], "x = ½π ∨ x = 1½π")],
                [["Alleen x = ⅙π bij sin x = ½", "Ook x = ⅚π"], ["Bij sin(2x) de periode 2π laten staan", "De periode wordt π"]],
                [("Waarom zijn er twee oplossingen?", "Een horizontale lijn y = c snijdt de eenheidscirkel in twee punten, links en rechts van de y-as."),
                 ("Wanneer heeft sin x = c geen oplossing?", "Als c groter is dan 1 of kleiner dan −1.")])


# ============================================================ 9. Vectoren en hoeken
def vec(a, b):
    f = lambda z: z if isinstance(z, str) else sn(z)
    return "<span class='mx m1'><span>%s</span><span>%s</span></span>" % (f(a), f(b))


def vectoren(lv):
    def lengte():
        a, b = ch([(3, 4), (6, 8), (5, 12), (8, 15), (7, 24), (9, 12), (12, 16), (20, 21)])
        a *= ch([1, -1])
        b *= ch([1, -1])
        if ch([True, False]):
            a, b = b, a
        L = int(math.isqrt(a * a + b * b))
        return mq("Bereken de lengte van deze vector: %s" % vec(a, b), L, [abs(a) + abs(b), a * a + b * b, abs(a - b) if abs(a - b) != L else L + 1],
                  "|v| = √(%s² + %s²) = √%d = <b>%d</b>." % (par(a), par(b), a * a + b * b, L))

    def lengte2():
        a, b = nz(-9, 9), nz(-9, 9)
        L = math.sqrt(a * a + b * b)
        if L == int(L):
            return None
        return mq("Rond af op twee decimalen. Bereken de lengte van deze vector: %s" % vec(a, b), round(L, 2), [abs(a) + abs(b), round(L * 2, 2), a * a + b * b],
                  "√(%s² + %s²) = √%d ≈ <b>%s</b>." % (par(a), par(b), a * a + b * b, d2(L)), fmt=d2)

    def inprod():
        a, b, c, d = nz(-8, 8), nz(-8, 8), nz(-8, 8), nz(-8, 8)
        v = a * c + b * d
        return mq("Bereken het inproduct van de vectoren %s en %s" % (vec(a, b), vec(c, d)), v, [a * d + b * c, a * c - b * d, (a + c) * (b + d)],
                  "%s · %s + %s · %s = <b>%s</b>." % (sn(a), par(c), sn(b), par(d), sn(v)))

    def hoek():
        a, b, c, d = nz(-6, 6), nz(-6, 6), nz(-6, 6), nz(-6, 6)
        v = a * c + b * d
        cs = v / math.sqrt((a * a + b * b) * (c * c + d * d))
        ang = math.degrees(math.acos(max(-1, min(1, cs))))
        if ang < 1 or ang > 179 or abs(ang - 90) < 0.05:
            return None
        return mq("Rond af op één decimaal. Bereken de hoek tussen de vectoren %s en %s" % (vec(a, b), vec(c, d)), round(ang, 1), [round(180 - ang, 1), round(90 - ang, 1) if ang < 89 else round(ang - 45, 1), round(math.degrees(math.asin(min(1, abs(cs)))), 1)],
                  "cos φ = (a · b) : (|a| · |b|) = %s : (√%d · √%d), dus φ ≈ <b>%s°</b>." % (sn(v), a * a + b * b, c * c + d * d, d1(ang)), fmt=lambda z: d1(z) + "°")

    def loodrecht():
        a, b = nz(-6, 6), nz(-6, 6)
        k = nz(-4, 4)
        c = ri(-9, 9)
        # vind p zodat a*c + b*p = 0 → p = −a c / b
        p = F(-a * c, b)
        if p.denominator != 1:
            return None
        return mq("Voor welke p staan deze vectoren loodrecht op elkaar? %s en %s" % (vec(a, b), vec(c, "p")), p, [-p if p else 1, F(a * c, b) * 2 if p else 2, c],
                  "Loodrecht: inproduct 0. %s · %s + %s · p = 0 geeft p = <b>%s</b>." % (sn(a), par(c), sn(b), sn(p)), fmt=lambda z: "p = " + sn(z))

    sets = [("Lengte van een vector", [(lengte, 12), (lengte2, 8)]), ("Het inproduct", [(inprod, 20)]), ("De hoek tussen twee vectoren", [(hoek, 20)]),
            ("Loodrechte vectoren", [(loodrecht, 20)]), ("Door elkaar", [(lengte2, 6), (inprod, 7), (hoek, 7)])]
    return unit("vectoren-en-hoeken", "MC", "Vectoren, inproduct en hoeken", "Vectoren en hoeken",
                "Met vectoren in het vlak rekenen: de lengte van een vector, het inproduct, de hoek tussen twee vectoren en de voorwaarde voor loodrechte vectoren.",
                "Gratis wiskunde B-werkbladen havo/vwo: lengte van vectoren, inproduct en hoeken. 100 opgaven met uitleg en antwoorden.",
                "Loodrecht als het inproduct 0 is", "cos φ = (a · b) : (|a| · |b|).", sets,
                ["De lengte van de vector (a, b) is √(a² + b²).",
                 "Het inproduct van (a, b) en (c, d) is a · c + b · d. Is het inproduct 0, dan staan de vectoren loodrecht op elkaar.",
                 "De hoek φ tussen twee vectoren volgt uit cos φ = inproduct : (product van de lengtes)."],
                [("lengte van (3, −4)", ["√(9 + 16)."], "5"), ("(2, 1) en (1, −2)", ["2 · 1 + 1 · (−2) = 0."], "loodrecht")],
                [["Lengte van (3, 4) is 7", "√(3² + 4²) = 5"], ["Inproduct a · d + b · c", "Inproduct a · c + b · d"]],
                [("Wat is een vector?", "Een pijl met een richting en een lengte, geschreven met kentallen (x, y)."),
                 ("Waar gebruik je het inproduct voor?", "Om hoeken te berekenen en om te controleren of lijnen loodrecht op elkaar staan.")])


# ============================================================ 10. Lijnen en cirkels
def cirkels(lv):
    def middel():
        a, b, r = ri(-8, 8), ri(-8, 8), ri(1, 12)
        f = "%s² + %s² = %d" % (sh(a), sh(b, "y"), r * r)
        good = "M(%s, %s) en r = %d" % (sn(a), sn(b), r)
        return mcq("Wat zijn het middelpunt en de straal van de cirkel %s?" % f, good,
                   ["M(%s, %s) en r = %d" % (sn(-a), sn(-b), r), "M(%s, %s) en r = %d" % (sn(a), sn(b), r * r), "M(%s, %s) en r = %d" % (sn(b), sn(a), r) if a != b else "M(%s, %s) en r = %d" % (sn(a), sn(b), 2 * r)],
                   "(x − a)² + (y − b)² = r² heeft middelpunt (a, b) en straal r: <b>%s</b>." % good)

    def kwadr():
        a, b, r = nz(-7, 7), nz(-7, 7), ri(1, 9)
        c = a * a + b * b - r * r
        f = "%s = 0" % expr([(1, "x²"), (1, "y²"), (-2 * a, "x"), (-2 * b, "y"), (c, "")])
        good = "M(%s, %s) en r = %d" % (sn(a), sn(b), r)
        return mcq("Bepaal middelpunt en straal van de cirkel %s." % f, good,
                   ["M(%s, %s) en r = %d" % (sn(-a), sn(-b), r), "M(%s, %s) en r = %s" % (sn(2 * a), sn(2 * b), sn(abs(c)) if c else "1"), "M(%s, %s) en r = %d" % (sn(a), sn(b), r * r) if r > 1 else "M(%s, %s) en r = 2" % (sn(a), sn(b))],
                   "Kwadraat afsplitsen: (x %s %d)² + (y %s %d)² = %d, dus <b>%s</b>." % (MIN if a > 0 else "+", abs(a), MIN if b > 0 else "+", abs(b), r * r, good))

    def opstel():
        a, b = ri(-6, 6), ri(-6, 6)
        dx, dy = ch([(3, 4), (4, 3), (0, 5), (5, 0), (6, 8), (5, 12), (1, 2), (2, 3), (1, 1), (2, 2)])
        px, py = a + dx * ch([1, -1]), b + dy * ch([1, -1])
        r2 = dx * dx + dy * dy
        good = "%s² + %s² = %d" % (sh(a), sh(b, "y"), r2)
        return mcq("Een cirkel heeft middelpunt M(%s, %s) en gaat door P(%s, %s). Welke vergelijking heeft de cirkel?" % (sn(a), sn(b), sn(px), sn(py)), good,
                   ["%s² + %s² = %d" % (sh(-a), sh(-b, "y"), r2) if a or b else "x² + y² = %d" % (r2 * 2), "%s² + %s² = %s" % (sh(a), sh(b, "y"), V.dd(math.sqrt(r2), 2)) if math.isqrt(r2) ** 2 != r2 else "%s² + %s² = %d" % (sh(a), sh(b, "y"), math.isqrt(r2)),
                    "%s² + %s² = %d" % (sh(a), sh(b, "y"), dx + dy)],
                   "r² = (%s − %s)² + (%s − %s)² = %d: <b>%s</b>." % (sn(px), par(a), sn(py), par(b), r2, good))

    def afstand():
        x1, y1 = ri(-8, 8), ri(-8, 8)
        dx, dy = nz(-9, 9), nz(-9, 9)
        x2, y2 = x1 + dx, y1 + dy
        d = math.sqrt(dx * dx + dy * dy)
        return mq("Bereken de afstand tussen A(%s, %s) en B(%s, %s). Rond af op twee decimalen." % (sn(x1), sn(y1), sn(x2), sn(y2)), round(d, 2),
                  [abs(dx) + abs(dy), round(math.sqrt(abs(dx * dx - dy * dy)), 2), dx * dx + dy * dy], "AB = √(%d² + %d²) ≈ <b>%s</b>." % (abs(dx), abs(dy), d2(d)), fmt=d2)

    def lijn():
        a, b, c = nz(-6, 6), nz(-6, 6), ri(-12, 12)
        if math.gcd(math.gcd(abs(a), abs(b)), abs(c)) > 1:
            return None
        p, q = ri(-6, 6), ri(-6, 6)
        d = abs(a * p + b * q - c) / math.sqrt(a * a + b * b)
        if d == 0:
            return None
        f = "%s = %s" % (expr([(a, "x"), (b, "y")]), sn(c))
        return mq("Bereken de afstand van het punt P(%s, %s) tot de lijn %s. Rond af op twee decimalen." % (sn(p), sn(q), f), round(d, 2),
                  [abs(a * p + b * q - c), round(abs(a * p + b * q - c) / (abs(a) + abs(b)), 2), round(d * 2, 2)],
                  "d = |%s · %s + %s · %s − %s| : √(%d + %d) ≈ <b>%s</b>." % (sn(a), par(p), sn(b), par(q), par(c), a * a, b * b, d2(d)), fmt=d2)

    sets = [("Middelpunt en straal", [(middel, 20)]), ("Kwadraat afsplitsen", [(kwadr, 20)]), ("Een cirkelvergelijking opstellen", [(opstel, 20)]),
            ("Afstanden tussen punten", [(afstand, 20)]), ("Afstand van punt tot lijn", [(lijn, 20)])]
    return unit("lijnen-en-cirkels", "MC", "Lijnen en cirkels", "Lijnen en cirkels",
                "Met coördinaten rekenen aan cirkels en lijnen: middelpunt en straal aflezen, kwadraat afsplitsen, een cirkelvergelijking opstellen, afstanden tussen punten en van een punt tot een lijn berekenen.",
                "Gratis wiskunde B-werkbladen havo/vwo: cirkelvergelijkingen, kwadraat afsplitsen en afstanden. 100 opgaven met uitleg en antwoorden.",
                "(x − a)² + (y − b)² = r²", "Middelpunt (a, b) en straal r. Afstand: √(Δx² + Δy²).", sets,
                ["Een cirkel met middelpunt (a, b) en straal r heeft de vergelijking (x − a)² + (y − b)² = r².",
                 "Staat de vergelijking uitgewerkt, dan splits je kwadraten af: x² − 6x = (x − 3)² − 9.",
                 "De afstand tussen twee punten is √(Δx² + Δy²). De afstand van (p, q) tot ax + by = c is |ap + bq − c| : √(a² + b²)."],
                [("(x − 2)² + (y + 1)² = 9", ["a = 2, b = −1, r = 3."], "M(2, −1), r = 3"), ("x² − 4x + y² = 5", ["(x − 2)² − 4 + y² = 5."], "M(2, 0), r = 3")],
                [["Bij (x + 3)² het middelpunt x = 3", "Het middelpunt heeft x = −3"], ["Straal = getal rechts", "Rechts staat r²; neem de wortel"]],
                [("Hoe controleer je of een punt op een cirkel ligt?", "Vul de coördinaten in. Klopt de vergelijking, dan ligt het punt op de cirkel."),
                 ("Wat is kwadraat afsplitsen?", "x² + bx schrijven als (x + ½b)² − (½b)², zodat je het middelpunt kunt aflezen.")])


UNITS = [transf, vergelijk, logaritmen, differentieren, raaklijnen, integreren, gonio, gonvgl, vectoren, cirkels]
