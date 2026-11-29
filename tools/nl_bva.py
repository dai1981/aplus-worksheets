# -*- coding: utf-8 -*-
"""Nederland / wiskunde A bovenbouw havo/vwo: formules, telproblemen, lineaire en exponentiële verbanden,
machtsverbanden en logaritmen, veranderingen en afgeleide, centrum en spreiding, kansrekening,
binomiale verdeling en normale verdeling."""
from fractions import Fraction as F
import math
import statistics as ST
import nl_voc as V
from nl_voc import ri, ch, nz, unit, sn, sf, dd, mq, mcq, num, MIN, expr, lin

SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sup(n):
    return str(n).translate(SUP)


def d1(x):
    return dd(round(x, 1), 1)


def d2(x):
    return dd(round(x, 2), 2)


def d3(x):
    return dd(round(x, 3), 3)


def eur(x):
    return "€ " + dd(round(x, 2), 2)


def sample(xs, k):
    return V.R.sample(list(xs), k)


def lst(xs):
    return "; ".join(dd(x) for x in xs)


def C(n, k):
    return math.comb(n, k)


# ============================================================ 1. Formules
def formules(lv):
    CTX = [("De kosten K (in euro) van een taxirit van a kilometer", "K", "a", (2.0, 3.5), (3, 9), "km", "euro"),
           ("De prijs P (in euro) van een feest voor n personen", "P", "n", (12, 35), (50, 250), "personen", "euro"),
           ("De lengte L (in cm) van een kaars na t uur", "L", "t", (-2.5, -0.5), (18, 30), "uur", "cm"),
           ("Het loon W (in euro) voor u uur werken", "W", "u", (11, 16), (0, 25), "uur", "euro"),
           ("De temperatuur T (in °C) op h km hoogte", "T", "h", (-7, -5), (15, 22), "km", "°C"),
           ("De huur H (in euro) van een fiets voor d dagen", "H", "d", (6, 14), (5, 15), "dagen", "euro")]

    def coef(lo, hi):
        if isinstance(lo, int) and isinstance(hi, int):
            return ri(lo, hi)
        return ri(int(lo * 10), int(hi * 10)) / 10

    def invul():
        t, y, x, ar, br, ux, uy = ch(CTX)
        a, b = coef(*ar), ri(*br)
        xv = ri(2, 12) if ux != "km" else ri(2, 9)
        v = a * xv + b
        if t.startswith("De lengte") and v <= 0:
            return None
        f = "%s = %s" % (y, expr([(F(str(a)), x), (b, "")]))
        return mq("%s is %s. Bereken %s als %s = %d." % (t, f, y, x, xv), v, [a * (xv + b), a + b * xv, a * xv], "Vul %s = %d in: %s · %d %s %d = <b>%s</b>." % (
            x, xv, dd(a), xv, "+" if b >= 0 else MIN, abs(b), dd(v)), fmt=dd)

    def terug():
        t, y, x, ar, br, ux, uy = ch(CTX)
        a, b = coef(*ar), ri(*br)
        xv = ri(2, 15)
        v = round(a * xv + b, 2)
        if t.startswith("De lengte") and v <= 0:
            return None
        f = "%s = %s" % (y, expr([(F(str(a)), x), (b, "")]))
        return mq("%s is %s. Voor welke waarde van %s is %s = %s?" % (t, f, x, y, dd(v)), xv, [round((v + b) / a, 2), round(v / a, 2), round(v - b, 2)],
                  "%s %s %d = %s, dus %s · %s = %s en %s = <b>%d</b>." % (dd(a) + x, "+" if b >= 0 else MIN, abs(b), dd(v), dd(a), x, dd(round(v - b, 2)), x, xv), fmt=dd)

    def herleid():
        a, b = nz(2, 9), nz(-12, 12)
        y, x = ch([("y", "x"), ("K", "q"), ("N", "t"), ("A", "p")])
        bb = (MIN + " " if b > 0 else "+ ") + str(abs(b))
        bw = ("+ " if b > 0 else MIN + " ") + str(abs(b))
        good = "%s = (%s %s) : %d" % (x, y, bb, a)
        return mcq("Herleid %s = %s tot een formule van de vorm %s = …" % (y, lin(a, b, x), x), good,
                   ["%s = (%s %s) : %d" % (x, y, bw, a), "%s = %s : %d %s" % (x, y, a, bb), "%s = %d%s %s" % (x, a, y, bb)],
                   "Eerst %s aan beide kanten, dan delen door %d: <b>%s</b>." % ("min %d" % b if b > 0 else "plus %d" % -b, a, good))

    def omgekeerd():
        c = ch([12, 18, 24, 36, 48, 60, 72, 90, 120, 144, 180, 240, 360])
        xs = [d for d in range(2, 31) if c % d == 0]
        xv = ch(xs)
        w = ch([("Een hoeveelheid werk", "t", "p", "De tijd t (uur) om een klus te doen met p personen"),
                ("Bij een vaste afstand", "t", "v", "De reistijd t (uur) bij snelheid v (km/h)"),
                ("Bij een vast bedrag", "b", "n", "Het bedrag b (euro) per persoon als n mensen delen")])
        return mq("%s is t = %d : %s. Bereken t als %s = %d." % (w[3], c, w[2], w[2], xv) if w[1] == "t" else
                  "%s is b = %d : n. Bereken b als n = %d." % (w[3], c, xv), F(c, xv), [c * xv, c - xv, F(c, xv) * 2],
                  "%d : %d = <b>%s</b>. Dit is omgekeerd evenredig: twee keer zoveel geeft de helft." % (c, xv, sn(F(c, xv))))

    def tabel():
        a, b = nz(-6, 9), ri(-20, 40)
        x0 = ri(0, 4)
        st = ch([1, 2, 5])
        xs = [x0 + st * i for i in range(4)]
        ys = [a * x + b for x in xs]
        rows = "".join("<td>%d</td>" % x for x in xs)
        rws = "".join("<td>%s</td>" % sn(y) for y in ys)
        tb = "<div class='sn-tw'><table class='sn-table'><tbody><tr><th>x</th>%s</tr><tr><th>y</th>%s</tr></tbody></table></div>" % (rows, rws)
        good = "y = " + lin(a, b)
        return mcq("Welke formule hoort bij deze tabel?" + tb, good, ["y = " + lin(a * st, b), "y = " + lin(a, ys[0]), "y = " + lin(b, a), "y = " + lin(-a, b)],
                   "De toename per 1 is %s : %d = %s, dus a = %s. Bij x = 0 hoort y = %s: <b>%s</b>." % (sn(a * st), st, sn(a), sn(a), sn(b), good))

    sets = [("Invullen in een formule", [(invul, 20)]), ("Terugrekenen", [(terug, 20)]), ("Formules herleiden", [(herleid, 20)]),
            ("Formule bij een tabel", [(tabel, 20)]), ("Omgekeerd evenredig en door elkaar", [(omgekeerd, 10), (invul, 5), (terug, 5)])]
    return unit("formules-herleiden", "AT", "Formules invullen en herleiden", "Formules herleiden",
                "Formules met variabelen gebruiken: waarden invullen, terugrekenen, een formule herleiden, een formule opstellen bij een tabel en omgekeerd evenredige verbanden.",
                "Gratis wiskunde A-werkbladen havo/vwo: formules invullen, terugrekenen en herleiden. 100 opgaven met uitleg en antwoorden.",
                "Links en rechts hetzelfde doen", "Herleiden: eerst de losse term weg, dan delen.", sets,
                ["Bij invullen vervang je de variabele door het getal en reken je uit. Let op de volgorde: eerst vermenigvuldigen, dan optellen.",
                 "Bij terugrekenen of herleiden doe je aan beide kanten hetzelfde: eerst de losse term weghalen, dan delen.",
                 "Bij een lineaire tabel is de toename steeds even groot. Het hellingsgetal is de toename per stap van 1."],
                [("K = 2,5a + 4, a = 6", ["2,5 · 6 = 15.", "15 + 4 = 19."], "K = 19"),
                 ("y = 3x − 6 herleiden naar x", ["y + 6 = 3x.", "Delen door 3."], "x = (y + 6) : 3")],
                [["y = 3x − 6 geeft x = y : 3 − 6", "Eerst +6, dan delen: x = (y + 6) : 3"], ["Toename tussen x = 0 en x = 5 gelijk aan a", "Deel de toename door 5"]],
                [("Wat is het verschil tussen invullen en terugrekenen?", "Bij invullen ken je de invoer en zoek je de uitkomst. Bij terugrekenen ken je de uitkomst en zoek je de invoer."),
                 ("Wanneer is een verband omgekeerd evenredig?", "Als het product van de twee grootheden constant is: x · y = c, dus y = c : x.")])


# ============================================================ 2. Telproblemen
def tellen(lv):
    def product():
        a, b, c = ri(2, 8), ri(2, 9), ri(2, 6)
        what = ch([("voorgerechten", "hoofdgerechten", "nagerechten", "menu’s"), ("broeken", "shirts", "paar schoenen", "outfits"),
                   ("soorten brood", "soorten beleg", "drankjes", "lunchcombinaties"), ("kleuren", "maten", "modellen", "verschillende fietsen")])
        return mq("Je kiest uit %d %s, %d %s en %d %s. Hoeveel %s zijn er mogelijk?" % (a, what[0], b, what[1], c, what[2], what[3]), a * b * c,
                  [a + b + c, a * b + c, a * b * c * 2], "Vermenigvuldigingsregel: %d × %d × %d = <b>%d</b>." % (a, b, c, a * b * c))

    def code():
        k = ri(2, 6)
        r = ch(["cijfers", "letters", "cijfers-anders", "eigen"])
        if r == "eigen":
            m = ri(3, 9)
            her = ch([True, False])
            if not her and k > m:
                return None
            v = m ** k if her else math.perm(m, k)
            return mq("Een code bestaat uit %d tekens, gekozen uit de cijfers 1 t/m %d. Cijfers mogen %s. Hoeveel codes zijn er?" % (k, m, "vaker voorkomen" if her else "niet vaker voorkomen"), v,
                      [math.perm(m, k) if her else m ** k, m * k, C(m, k) if C(m, k) != v else v + m], "%s = <b>%s</b>." % ("%d%s" % (m, sup(k)) if her else " × ".join(str(m - i) for i in range(k)), num(v)))
        if r == "cijfers":
            return mq("Een pincode bestaat uit %d cijfers (0 t/m 9). Cijfers mogen vaker voorkomen. Hoeveel codes zijn er?" % k, 10 ** k,
                      [10 * k, math.perm(10, k), 9 ** k], "Elke plek heeft 10 mogelijkheden: 10%s = <b>%s</b>." % (sup(k), num(10 ** k)))
        if r == "letters":
            return mq("Een code bestaat uit %d letters (26 letters). Letters mogen vaker voorkomen. Hoeveel codes zijn er?" % k, 26 ** k,
                      [26 * k, math.perm(26, k), C(26, k)], "26%s = <b>%s</b>." % (sup(k), num(26 ** k)))
        return mq("Een code bestaat uit %d verschillende cijfers (0 t/m 9). Hoeveel codes zijn er?" % k, math.perm(10, k),
                  [10 ** k, C(10, k), 10 * k], "Zonder herhaling: %s = <b>%s</b>." % (" × ".join(str(10 - i) for i in range(k)), num(math.perm(10, k))))

    def volgorde():
        n = ri(4, 12)
        k = ri(2, min(5, n - 1))
        w = ch([("lopers", "op het podium (goud, zilver, brons)", 3), ("kandidaten", "als voorzitter, secretaris en penningmeester", 3),
                ("liedjes", "in een afspeellijst van %d plaatsen" % k, k), ("boeken", "naast elkaar op een plank, op %d plekken" % k, k)])
        k = w[2]
        if k >= n:
            return None
        v = math.perm(n, k)
        return mq("Er zijn %d %s. Op hoeveel manieren kunnen er %d %s komen?" % (n, w[0], k, w[1]), v, [C(n, k), n ** k, n * k],
                  "De volgorde telt: %s = <b>%s</b>." % (" × ".join(str(n - i) for i in range(k)), num(v)))

    def kiezen():
        n = ri(5, 20)
        k = ri(2, min(6, n - 2))
        w = ch(["leerlingen voor een commissie", "spelers voor een team", "vragen om te beantwoorden", "toppings op een pizza", "boeken om mee te nemen op vakantie"])
        v = C(n, k)
        return mq("Uit %d mogelijkheden kies je %d %s. De volgorde maakt niet uit. Hoeveel keuzes zijn er?" % (n, k, w), v, [math.perm(n, k), n * k, n ** k if n ** k < 10 ** 9 else v * 2],
                  "Combinatie: %d nCr %d = <b>%s</b>." % (n, k, num(v)))

    def faculteit():
        n = ri(3, 9)
        w = ch(["personen in een rij", "letters in een woord met allemaal verschillende letters", "auto’s op een parkeerrij", "kaarten op tafel"])
        return mq("Op hoeveel manieren kun je %d %s in een volgorde zetten?" % (n, w), math.factorial(n), [n * n, n * (n - 1), 2 ** n],
                  "%d! = %s = <b>%s</b>." % (n, " × ".join(str(i) for i in range(n, 0, -1)), num(math.factorial(n))))

    def rooster():
        a, b = ri(2, 7), ri(2, 7)
        v = C(a + b, a)
        return mq("In een rooster loop je %d stappen naar rechts en %d stappen omhoog. Hoeveel kortste routes zijn er?" % (a, b), v, [a * b, 2 ** (a + b), math.perm(a + b, a)],
                  "Je kiest welke %d van de %d stappen naar rechts gaan: %d nCr %d = <b>%d</b>." % (a, a + b, a + b, a, v))

    sets = [("De vermenigvuldigingsregel", [(product, 20)]), ("Codes met en zonder herhaling", [(code, 20)]), ("Permutaties: de volgorde telt", [(volgorde, 12), (faculteit, 8)]),
            ("Combinaties: de volgorde telt niet", [(kiezen, 20)]), ("Routes en door elkaar", [(rooster, 12), (kiezen, 4), (volgorde, 4)])]
    return unit("telproblemen", "AT", "Telproblemen: permutaties en combinaties", "Telproblemen",
                "Aantallen mogelijkheden tellen met boomdiagram, wegendiagram en de vermenigvuldigingsregel, met en zonder herhaling, met permutaties, faculteit en combinaties.",
                "Gratis wiskunde A-werkbladen havo/vwo: telproblemen. Vermenigvuldigingsregel, permutaties, faculteit en combinaties, 100 opgaven met uitleg en antwoorden.",
                "Telt de volgorde of niet?", "Volgorde telt: nPr. Niet: nCr. Met herhaling: nᵏ.", sets,
                ["Bij keuzes na elkaar vermenigvuldig je het aantal mogelijkheden per keuze (vermenigvuldigingsregel).",
                 "Telt de volgorde en mag iets niet vaker? Dan is het een permutatie: n × (n − 1) × … (nPr). Alles op volgorde zetten: n!.",
                 "Telt de volgorde niet? Dan is het een combinatie: n nCr k. Mag iets vaker voorkomen, dan krijg je nᵏ."],
                [("Podium uit 8 lopers", ["Volgorde telt.", "8 × 7 × 6."], "336"),
                 ("3 leerlingen uit 10 voor een commissie", ["Volgorde telt niet.", "10 nCr 3."], "120")],
                [["Bij een commissie nPr gebruiken", "Een commissie heeft geen volgorde: nCr"], ["Bij een pincode 10 × 9 × 8 × 7", "Cijfers mogen herhaald worden: 10⁴"]],
                [("Wat is het verschil tussen nPr en nCr?", "Bij nPr telt de volgorde (wie wint goud), bij nCr niet (wie zit in het team). nCr is nPr gedeeld door k!."),
                 ("Wat betekent 5!?", "5 faculteit: 5 × 4 × 3 × 2 × 1 = 120, het aantal volgordes van 5 dingen.")])


# ============================================================ 3. Lineaire en exponentiële verbanden
def groei(lv):
    def lijn():
        a, b = nz(-5, 6), ri(-10, 10)
        x1 = ri(-4, 3)
        x2 = x1 + ri(1, 5)
        y1, y2 = a * x1 + b, a * x2 + b
        good = "y = " + lin(a, b)
        return mcq("Een lijn gaat door (%s, %s) en (%s, %s). Welke formule hoort bij de lijn?" % (sn(x1), sn(y1), sn(x2), sn(y2)), good,
                   ["y = " + lin(F(x2 - x1, y2 - y1) if y2 != y1 else a + 1, b), "y = " + lin(a, y1), "y = " + lin(-a, b), "y = " + lin(a, b + a)],
                   "Hellingsgetal = (%s − %s) : (%s − %s) = %s. Invullen geeft b = %s: <b>%s</b>." % (sn(y2), V.par(y1), sn(x2), V.par(x1), sn(a), sn(b), good))

    def factor():
        p = ch([1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40])
        up = ch([True, False])
        g = 1 + p / 100 if up else 1 - p / 100
        if g <= 0:
            return None
        return mq("Een hoeveelheid %s elk jaar met %s%%. Wat is de groeifactor per jaar?" % ("groeit" if up else "neemt af", dd(p)), round(g, 3),
                  [round(1 - p / 100 if up else 1 + p / 100, 3), p / 100, p, round(1 + p / 10, 3)],
                  "%s%% erbij geeft 100%% %s %s%% = %s%%, dus g = <b>%s</b>." % (dd(p), "+" if up else MIN, dd(p), dd(100 + p if up else 100 - p), dd(round(g, 3))), fmt=dd)

    def waarde():
        b = ch([200, 500, 800, 1000, 1500, 2000, 2500, 5000, 12000, 20000])
        p = ch([2, 3, 4, 5, 6, 8, 10, 12, 15])
        up = ch([True, False])
        g = 1 + p / 100 if up else 1 - p / 100
        t = ri(2, 12)
        what = ch([("Een spaarbedrag van € %s groeit met %d%% per jaar." % (num(b), p), "euro") if up else
                   ("Een auto van € %s verliest elk jaar %d%% van zijn waarde." % (num(b), p), "euro"),
                   ("Een bevolking van %s dieren %s met %d%% per jaar." % (num(b), "groeit" if up else "krimpt", p), "dieren")])
        v = b * g ** t
        f = (lambda x: eur(x)) if what[1] == "euro" else (lambda x: num(int(round(x))))
        return mq("%s Hoeveel is het na %d jaar? Rond af." % (what[0], t), v, [b + b * p / 100 * t if up else b - b * p / 100 * t, b * g ** (t - 1), b * (1 + (p / 100 if not up else -p / 100)) ** t],
                  "N = %s · %s%s ≈ <b>%s</b>." % (num(b), dd(round(g, 2)), sup(t), f(v)), fmt=f)

    def periode():
        g = ch([1.05, 1.08, 1.10, 1.12, 1.15, 1.20, 1.25, 1.30, 0.80, 0.85, 0.90, 0.95, 1.50, 2.0])
        r = ch([("jaar", "maand", 12), ("week", "dag", 7), ("jaar", "kwartaal", 4), ("dag", "uur", 24), ("uur", "kwartier", 4)])
        up = ch([True, False])
        if up:
            v = g ** (1 / r[2])
            return mq("De groeifactor per %s is %s. Wat is de groeifactor per %s? Rond af op vier decimalen." % (r[0], dd(g), r[1], ), round(v, 4),
                      [round(g / r[2], 4), round(g ** r[2], 4) if g ** r[2] < 100 else round(v + 0.01, 4), round(1 + (g - 1) / r[2], 4) if abs(1 + (g - 1) / r[2] - v) > 0.00005 else round(v - 0.002, 4)],
                      "g per %s = %s^(1/%d) ≈ <b>%s</b>." % (r[1], dd(g), r[2], dd(round(v, 4), 4)), fmt=lambda x: dd(x, 4))
        v = g ** r[2]
        return mq("De groeifactor per %s is %s. Wat is de groeifactor per %s? Rond af op drie decimalen." % (r[1], dd(g), r[0]), round(v, 3),
                  [round(g * r[2], 3), round(1 + (g - 1) * r[2], 3) if abs(1 + (g - 1) * r[2] - v) > 0.0005 else round(v + 0.05, 3), round(g ** (1 / r[2]), 3)],
                  "g per %s = %s%s ≈ <b>%s</b>." % (r[0], dd(g), sup(r[2]), dd(round(v, 3), 3)), fmt=lambda x: dd(x, 3))

    def soort():
        b = ri(2, 30) * 10
        if ch([True, False]):
            d = nz(-15, 25)
            ys = [b + d * i for i in range(4)]
            good, why = "lineair, want er komt steeds %s bij" % sn(d), "De verschillen zijn steeds %s." % sn(d)
            wrong = ["exponentieel, want er komt steeds %s bij" % sn(d), "lineair, want de groeifactor is %s" % dd(round(ys[1] / ys[0], 2)) if ys[0] else "geen van beide",
                     "exponentieel, want de groeifactor is %s" % dd(round(ys[1] / ys[0], 2)) if ys[0] else "exponentieel"]
        else:
            g = ch([F(3, 2), F(2), F(1, 2), F(6, 5), F(5, 4), F(4, 5), F(3)])
            b = ch([16, 32, 64, 80, 160, 320, 625, 1250]) if g.denominator > 1 else b
            ys = [b * g ** i for i in range(4)]
            if any(y.denominator != 1 for y in ys):
                return None
            good, why = "exponentieel, want de groeifactor is %s" % dd(float(g)), "Elke waarde is %s keer de vorige." % dd(float(g))
            wrong = ["lineair, want de groeifactor is %s" % dd(float(g)), "lineair, want er komt steeds %s bij" % sn(ys[1] - ys[0]), "exponentieel, want er komt steeds %s bij" % sn(ys[1] - ys[0])]
        tb = "<div class='sn-tw'><table class='sn-table'><tbody><tr><th>t</th><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><th>N</th>%s</tr></tbody></table></div>" % "".join("<td>%s</td>" % sn(y) for y in ys)
        return mcq("Is het verband in de tabel lineair of exponentieel?" + tb, good, wrong, why + " Dus <b>%s</b>." % good)

    def verdubbel():
        p = ch([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 25])
        g = 1 + p / 100
        t = math.log(2) / math.log(g)
        unitw = ch(["jaar", "uur", "dagen", "weken"])
        return mq("Een hoeveelheid groeit met %d%% per %s. Wat is de verdubbelingstijd? Rond af op één decimaal." % (p, unitw if unitw in ("jaar", "uur") else unitw[:-2] if unitw == "dagen" else "week"),
                  round(t, 1), [round(100 / p, 1) if abs(100 / p - t) > 0.05 else round(t + 1, 1), round(2 / g, 1), round(t * 2, 1)],
                  "Los %s^t = 2 op: t = log(2) : log(%s) ≈ <b>%s %s</b>." % (dd(g), dd(g), d1(t), unitw), fmt=lambda x: d1(x) + " " + unitw)

    sets = [("Lijnen door twee punten", [(lijn, 20)]), ("Groeifactor en percentage", [(factor, 20)]), ("Exponentiële groei berekenen", [(waarde, 20)]),
            ("Groeifactor per periode", [(periode, 20)]), ("Lineair of exponentieel?", [(soort, 10), (verdubbel, 10)])]
    return unit("lineaire-en-exponentiele-verbanden", "VB", "Lineaire en exponentiële verbanden", "Lineair en exponentieel",
                "Lineaire verbanden (y = ax + b) en exponentiële verbanden (N = b · gᵗ) herkennen, opstellen en gebruiken, met groeifactor, groeipercentage, groeifactor per periode en verdubbelingstijd.",
                "Gratis wiskunde A-werkbladen havo/vwo: lineaire en exponentiële verbanden. Groeifactor, percentage en verdubbelingstijd, 100 opgaven met uitleg en antwoorden.",
                "Erbij optellen of keer een factor", "Lineair: steeds hetzelfde erbij. Exponentieel: steeds keer g.", sets,
                ["Lineair: y = ax + b. Elke stap komt er hetzelfde getal a bij.",
                 "Exponentieel: N = b · gᵗ. Elke stap vermenigvuldig je met de groeifactor g. Groei van p% geeft g = 1 + p/100, afname van p% geeft g = 1 − p/100.",
                 "Groeifactor per kleinere periode: neem de wortel (g^(1/n)). Per grotere periode: neem de macht (gⁿ)."],
                [("6% groei per jaar", ["100% + 6% = 106%."], "g = 1,06"),
                 ("g per jaar = 1,2, per maand?", ["1,2^(1/12)."], "≈ 1,0153")],
                [["6% groei geeft g = 0,06", "g = 1,06"], ["g per maand = g per jaar : 12", "Neem de twaalfdemachtswortel: g^(1/12)"]],
                [("Hoe herken je exponentiële groei in een tabel?", "Deel elke waarde door de vorige. Komt er steeds hetzelfde getal uit, dan is het exponentieel."),
                 ("Wat is een halveringstijd?", "De tijd waarin een afnemende hoeveelheid half zo groot wordt. Je lost gᵗ = 0,5 op.")])


# ============================================================ 4. Machtsverbanden en logaritmen
def machten(lv):
    def invul():
        a = ch([0.5, 1.5, 2, 2.5, 3, 4, 5, 0.2, 10])
        n = ch([2, 3, 0.5, 1.5, -1, -2])
        x = ch([4, 9, 16, 25, 36, 49, 64, 100]) if n in (0.5, 1.5) else ri(2, 10)
        v = a * x ** n
        ns = {0.5: "0,5", 1.5: "1,5"}.get(n, MIN + str(-n) if n < 0 else str(n))
        return mq("Gegeven is y = %s · x<sup>%s</sup>. Bereken y voor x = %d." % (dd(a), ns, x), round(v, 3), [round(a * x * n, 3), round((a * x) ** n, 3), round(a * x ** (n + 1), 3)],
                  "y = %s · %d<sup>%s</sup> = <b>%s</b>." % (dd(a), x, ns, dd(round(v, 3))), fmt=lambda z: dd(round(z, 3)))

    def keer():
        n = ch([2, 3, 4, 0.5, -1, -2, 1.5])
        k = ch([2, 3, 4, 10]) if n not in (0.5, 1.5) else ch([4, 9, 16, 100])
        v = k ** n
        ns = {0.5: "0,5", 1.5: "1,5"}.get(n, MIN + str(-n) if n < 0 else str(n))
        return mq("Bij y = c · x<sup>%s</sup> wordt x %d keer zo groot. Hoeveel keer zo groot wordt y?" % (ns, k), round(v, 4), [k * n, k, round(k ** (n + 1), 4) if k ** (n + 1) < 1e6 else k * 10],
                  "y wordt %d<sup>%s</sup> = <b>%s</b> keer zo groot." % (k, ns, dd(round(v, 4))), fmt=lambda z: dd(round(z, 4)))

    def log():
        g = ch([2, 3, 5, 10, 4])
        k = ri(-3, 6 if g <= 3 else 4)
        a = F(g) ** k
        if g == 10:
            s = "log(%s)" % sn(a) if k >= 0 else "log(%s)" % dd(float(a))
        else:
            s = "<sup>%d</sup>log(%s)" % (g, sn(a))
        return mq("Bereken %s." % s, k, [float(a) / g if k > 0 else k - 1, k + 1, -k if k else 1],
                  "%d%s = %s, dus %s = <b>%s</b>." % (g, sup(k), sn(a) if a.denominator == 1 or g != 10 else dd(float(a)), s, sn(k)), fmt=lambda z: sn(F(z).limit_denominator(1000)))

    def oplos():
        g = ch([1.02, 1.03, 1.04, 1.05, 1.06, 1.08, 1.1, 1.15, 1.2, 0.9, 0.8, 0.95])
        b = ch([100, 200, 500, 1000, 2500])
        f = ch([2, 3, 1.5, 0.5, 0.25, 4, 10])
        if (g > 1) != (f > 1):
            return None
        t = math.log(f) / math.log(g)
        return mq("Los op: %d · %s^t = %s. Rond af op één decimaal." % (b, dd(g), num(round(b * f)) if (b * f) == int(b * f) else dd(b * f)), round(t, 1),
                  [round(f / g, 1), round(math.log(b * f) / math.log(g), 1), round(t * 2, 1)],
                  "Deel door %d: %s^t = %s. Dan t = log(%s) : log(%s) ≈ <b>%s</b>." % (b, dd(g), dd(f), dd(f), dd(g), d1(t)), fmt=d1)

    def schaal():
        a = ri(1, 9)
        e1, e2 = ri(0, 3), ri(4, 7)
        d = e2 - e1
        v = 10 ** d
        return mq("Op een logaritmische schaal staat punt P bij %d · 10%s en punt Q bij %d · 10%s. Hoeveel keer zo groot is Q als P?" % (a, sup(e1), a, sup(e2)), v,
                  [d, 10 * d, 10 ** (d - 1)], "Elke stap van één macht van 10 betekent keer 10: 10%s = <b>%s</b>." % (sup(d), num(v)))

    sets = [("Machtsfuncties invullen", [(invul, 20)]), ("Hoeveel keer zo groot?", [(keer, 20)]), ("Logaritmen berekenen", [(log, 20)]),
            ("Exponentiële vergelijkingen oplossen", [(oplos, 20)]), ("Logaritmische schaal en door elkaar", [(schaal, 10), (log, 5), (keer, 5)])]
    return unit("machtsverbanden-en-logaritmen", "VB", "Machtsverbanden en logaritmen", "Machten en logaritmen",
                "Machtsverbanden (y = a · xⁿ) gebruiken, het effect van vermenigvuldigen van x bepalen, logaritmen berekenen, exponentiële vergelijkingen oplossen en een logaritmische schaal lezen.",
                "Gratis wiskunde A-werkbladen havo/vwo: machtsverbanden en logaritmen. 100 opgaven met uitleg en antwoorden.",
                "ᵍlog(a) = b betekent gᵇ = a", "Een logaritme is een exponent: welke macht van g geeft a?", sets,
                ["Bij een machtsverband y = a · xⁿ: wordt x k keer zo groot, dan wordt y kⁿ keer zo groot.",
                 "ᵍlog(a) is de exponent waarmee je g verheft om a te krijgen. log zonder grondtal is ¹⁰log.",
                 "gᵗ = c los je op met t = log(c) : log(g). Op een logaritmische schaal is elke stap keer 10."],
                [("²log(32)", ["2⁵ = 32."], "5"), ("1,05ᵗ = 2", ["t = log(2) : log(1,05)."], "t ≈ 14,2")],
                [["log(100) = 50", "10² = 100, dus log(100) = 2"], ["x twee keer zo groot bij y = x³ geeft y twee keer zo groot", "y wordt 2³ = 8 keer zo groot"]],
                [("Waarom gebruik je een logaritmische schaal?", "Om getallen die heel verschillend zijn (van 1 tot 1.000.000) in één grafiek te tonen."),
                 ("Wat is log(1)?", "0, want 10⁰ = 1.")])


# ============================================================ 5. Veranderingen en afgeleide
def poly(cs):
    """cs: {exp: coef} → expr"""
    return expr([(cs[e], ("x" + ("" if e == 1 else sup(e))) if e else "") for e in sorted(cs, reverse=True) if cs[e]])


def pval(cs, x):
    return sum(F(c) * F(x) ** e for e, c in cs.items())


def deriv(cs):
    return {e - 1: c * e for e, c in cs.items() if e}


def veranderingen(lv):
    def rnd_poly(deg):
        cs = {deg: nz(-3, 3)}
        for e in range(deg - 1, -1, -1):
            cs[e] = ri(-6, 8)
        return cs

    def diffq():
        cs = rnd_poly(ch([2, 2, 3]))
        a = ri(-3, 3)
        b = a + ri(1, 4)
        v = (pval(cs, b) - pval(cs, a)) / (b - a)
        return mq("Gegeven is f(x) = %s. Bereken het differentiequotiënt van f op het interval [%s, %s]." % (poly(cs), sn(a), sn(b)), v,
                  [pval(cs, b) - pval(cs, a), (pval(cs, b) + pval(cs, a)) / (b - a), pval(deriv(cs), a)],
                  "Δy : Δx = (f(%s) − f(%s)) : (%s − %s) = (%s − %s) : %d = <b>%s</b>." % (sn(b), sn(a), sn(b), V.par(a), sn(pval(cs, b)), V.par(pval(cs, a)), b - a, sn(v)))

    def afgeleide():
        cs = rnd_poly(ch([2, 3, 3, 4]))
        d = deriv(cs)
        good = "f′(x) = " + poly(d)
        w1 = {e: c for e, c in d.items()}
        w1[0] = w1.get(0, 0) + cs.get(0, 0) if cs.get(0, 0) else w1.get(0, 0) + 1
        w2 = {e - 1: c for e, c in cs.items() if e}
        w3 = {e: c * (e + 1) for e, c in cs.items() if e}
        return mcq("Wat is de afgeleide van f(x) = %s?" % poly(cs), good, ["f′(x) = " + poly(w) for w in (w1, w2, w3) if poly(w) != poly(d)],
                   "Gebruik (axⁿ)′ = n · a · xⁿ⁻¹ en een losse constante valt weg: <b>%s</b>." % good)

    def helling():
        cs = rnd_poly(ch([2, 3]))
        p = ri(-3, 4)
        v = pval(deriv(cs), p)
        return mq("Bereken de helling van de grafiek van f(x) = %s in het punt met x = %s." % (poly(cs), sn(p)), v, [pval(cs, p), v + 1, pval(deriv(cs), p + 1)],
                  "f′(x) = %s, dus f′(%s) = <b>%s</b>." % (poly(deriv(cs)), sn(p), sn(v)))

    def top():
        a = nz(-4, 4)
        p = ri(-6, 6)
        b, c = -2 * a * p, ri(-10, 10)
        cs = {2: a, 1: b, 0: c}
        y = pval(cs, p)
        if ch([True, False]):
            return mq("Voor welke x heeft de grafiek van f(x) = %s een top?" % poly(cs), p, [-p, F(-b, a) if a else p + 1, F(b, 2 * a) if b else p + 2],
                      "f′(x) = %s = 0 geeft x = <b>%s</b>." % (poly(deriv(cs)), sn(p)))
        return mq("Wat is de %s waarde van f(x) = %s?" % ("maximale" if a < 0 else "minimale", poly(cs)), y, [p, c, y + a, -y if y else 1],
                  "f′(x) = 0 geeft x = %s. f(%s) = <b>%s</b>." % (sn(p), sn(p), sn(y)))

    def snelheid():
        a = ri(1, 5)
        b = ri(0, 20)
        t = ri(1, 10)
        w = ch([("De afstand s (in meter) van een fietser na t seconden is s = %s.", "m/s"), ("Het aantal liters water in een vat na t minuten is V = %s.", "liter per minuut")])
        cs = {2: a, 1: b}
        v = 2 * a * t + b
        return mq((w[0] % poly(cs).replace("x", "t")) + " Hoe snel verandert dit op t = %d?" % t, v, [a * t * t + b * t, a * t + b, 2 * a + b],
                  "De afgeleide is %s. Op t = %d: <b>%d %s</b>." % (poly({1: 2 * a, 0: b}).replace("x", "t"), t, v, w[1]), fmt=lambda z: sn(z) + " " + w[1])

    sets = [("Differentiequotiënt", [(diffq, 20)]), ("De afgeleide", [(afgeleide, 20)]), ("Helling in een punt", [(helling, 20)]),
            ("Toppen en extreme waarden", [(top, 20)]), ("Snelheid van verandering", [(snelheid, 12), (helling, 8)])]
    return unit("veranderingen-en-afgeleide", "VA", "Veranderingen en de afgeleide", "Veranderingen en afgeleide",
                "Veranderingen beschrijven met het differentiequotiënt, de afgeleide van een polynoom bepalen, de helling in een punt berekenen en toppen en snelheden met de afgeleide vinden.",
                "Gratis wiskunde A-werkbladen havo/vwo: differentiequotiënt en afgeleide. Helling, toppen en snelheid, 100 opgaven met uitleg en antwoorden.",
                "f′(x) is de helling in een punt", "Gemiddeld: Δy : Δx. In één punt: de afgeleide f′(x).", sets,
                ["Het differentiequotiënt op [a, b] is (f(b) − f(a)) : (b − a): de gemiddelde verandering per eenheid.",
                 "De afgeleide f′(x) geeft de helling van de grafiek in één punt. Regel: (axⁿ)′ = n · a · xⁿ⁻¹, een constante wordt 0.",
                 "In een top is de helling 0: los f′(x) = 0 op."],
                [("f(x) = 3x² − 4x + 1", ["3 · 2x − 4."], "f′(x) = 6x − 4"), ("top van x² − 6x + 2", ["2x − 6 = 0."], "x = 3")],
                [["(3x²)′ = 3x", "(3x²)′ = 6x"], ["Differentiequotiënt zonder delen door Δx", "Deel de toename door de lengte van het interval"]],
                [("Wat is het verschil tussen differentiequotiënt en afgeleide?", "Het differentiequotiënt is de gemiddelde helling over een interval, de afgeleide de helling in één punt."),
                 ("Wat betekent een negatieve afgeleide?", "Dat de grafiek daar daalt.")])


# ============================================================ 6. Centrum en spreiding
def spreiding(lv):
    def data(n=None):
        n = n or ri(6, 11)
        base = ri(2, 60)
        return [base + ri(0, 25) for _ in range(n)]

    def gem():
        xs = data()
        w = ch(["cijfers van een toets (×10)", "lengtes in cm boven 150 cm", "aantallen bezoekers per uur", "temperaturen in °C", "aantallen punten in een spel"])
        m = F(sum(xs), len(xs))
        return mq("Gegeven: %s (%s). Bereken het gemiddelde. Rond af op één decimaal." % (lst(xs), w), round(float(m), 1),
                  [ST.median(xs), round(sum(xs) / (len(xs) + 1), 1), round(float(m) + 1, 1)], "Som %d gedeeld door %d ≈ <b>%s</b>." % (sum(xs), len(xs), d1(m)), fmt=d1)

    def med():
        xs = data()
        s = sorted(xs)
        v = ST.median(xs)
        return mq("Bepaal de mediaan van: %s." % lst(xs), v, [xs[len(xs) // 2], round(sum(xs) / len(xs), 1), s[len(s) // 2 - 1] if len(s) % 2 == 0 else s[len(s) // 2 + 1]],
                  "Op volgorde: %s. De middelste %s: <b>%s</b>." % (lst(s), "waarde" if len(s) % 2 else "twee gemiddeld", dd(v)), fmt=dd)

    def kwart():
        xs = data(ri(7, 12))
        s = sorted(xs)
        n = len(s)
        lo, hi = s[:n // 2], s[(n + 1) // 2:]
        q1, q3 = ST.median(lo), ST.median(hi)
        r = ch([0, 1, 2])
        if r == 0:
            return mq("Bepaal het eerste kwartiel Q₁ van: %s." % lst(xs), q1, [s[0], ST.median(s), q3], "Op volgorde: %s. Q₁ is de mediaan van de onderste helft: <b>%s</b>." % (lst(s), dd(q1)), fmt=dd)
        if r == 1:
            return mq("Bepaal de kwartielafstand van: %s." % lst(xs), q3 - q1, [s[-1] - s[0], q3, ST.median(s) - q1], "Q₁ = %s, Q₃ = %s. Q₃ − Q₁ = <b>%s</b>." % (dd(q1), dd(q3), dd(q3 - q1)), fmt=dd)
        return mq("Bepaal de spreidingsbreedte van: %s." % lst(xs), s[-1] - s[0], [q3 - q1, s[-1], s[-1] + s[0]], "Grootste − kleinste = %d − %d = <b>%d</b>." % (s[-1], s[0], s[-1] - s[0]), fmt=dd)

    def sd():
        xs = data(ri(5, 8))
        v = ST.pstdev(xs)
        return mq("Bereken met de rekenmachine de standaardafwijking van: %s. Rond af op één decimaal." % lst(xs), round(v, 1),
                  [round(ST.pvariance(xs), 1), round(max(xs) - min(xs), 1), round(v * 2, 1)], "Met de rekenmachine (σx) vind je ≈ <b>%s</b>." % d1(v), fmt=d1)

    def modus():
        xs = data(ri(7, 11))
        m = ch(xs)
        xs = xs + [m, m]
        V.R.shuffle(xs)
        if sorted(xs).count(m) != max(xs.count(x) for x in xs) or [x for x in set(xs) if xs.count(x) == xs.count(m)] != [m]:
            return None
        return mq("Wat is de modus van: %s?" % lst(xs), m, [ST.median(xs), max(xs), round(sum(xs) / len(xs))], "%d komt het vaakst voor (%d keer): <b>%d</b>." % (m, xs.count(m), m), fmt=dd)

    sets = [("Gemiddelde", [(gem, 20)]), ("Mediaan en modus", [(med, 12), (modus, 8)]), ("Kwartielen en spreidingsbreedte", [(kwart, 20)]),
            ("Standaardafwijking", [(sd, 20)]), ("Door elkaar", [(gem, 5), (med, 5), (kwart, 5), (sd, 5)])]
    return unit("centrum-en-spreiding", "ST", "Centrummaten en spreidingsmaten", "Centrum en spreiding",
                "Gegevens samenvatten met centrummaten (gemiddelde, mediaan, modus) en spreidingsmaten (spreidingsbreedte, kwartielen, kwartielafstand en standaardafwijking).",
                "Gratis wiskunde A-werkbladen havo/vwo: gemiddelde, mediaan, kwartielen en standaardafwijking. 100 opgaven met uitleg en antwoorden.",
                "Het midden en de breedte", "Centrum: gemiddelde, mediaan. Spreiding: Q₃ − Q₁ en σ.", sets,
                ["Gemiddelde: tel alles op en deel door het aantal. Mediaan: de middelste waarde na sorteren. Modus: de waarde die het vaakst voorkomt.",
                 "Q₁ is de mediaan van de onderste helft, Q₃ van de bovenste helft. Kwartielafstand = Q₃ − Q₁.",
                 "De standaardafwijking σ meet hoe ver de waarden gemiddeld van het gemiddelde af liggen. Gebruik de rekenmachine."],
                [("3; 8; 5; 10; 4", ["Sorteren: 3; 4; 5; 8; 10."], "mediaan 5"), ("Q₁ = 12, Q₃ = 20", ["20 − 12."], "kwartielafstand 8")],
                [["Mediaan zonder eerst te sorteren", "Zet de getallen eerst op volgorde"], ["Spreidingsbreedte = Q₃ − Q₁", "Spreidingsbreedte = grootste − kleinste"]],
                [("Wanneer is de mediaan beter dan het gemiddelde?", "Bij uitschieters, zoals inkomens. Eén heel grote waarde trekt het gemiddelde omhoog, de mediaan niet."),
                 ("Wat zegt een grote standaardafwijking?", "Dat de waarden ver uit elkaar liggen.")])


# ============================================================ 7. Kansrekening
def kansen(lv):
    def fq(x):
        return sf(F(x))

    def dobbel():
        r = ch(["som", "minstens", "even", "dubbel"])
        if r == "som":
            s = ri(2, 12)
            k = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
            return mq("Je gooit met twee dobbelstenen. Hoe groot is de kans dat de som %d is?" % s, F(k, 36), [F(1, 11), F(k, 12) if k < 12 else F(1, 6), F(s, 36)],
                      "Er zijn 36 uitkomsten, %d met som %d: <b>%s</b>." % (k, s, fq(F(k, 36))))
        if r == "minstens":
            n = ri(2, 8)
            f = ri(1, 6)
            v = 1 - F(5, 6) ** n
            return mq("Je gooit %d keer met een dobbelsteen. Hoe groot is de kans op minstens één %d? Rond af op drie decimalen." % (n, f), round(float(v), 3),
                      [round(n / 6, 3), round(float(F(1, 6) ** n), 3), round(float(F(5, 6) ** n), 3)], "P(minstens één) = 1 − (5/6)%s ≈ <b>%s</b>." % (sup(n), d3(v)), fmt=d3)
        if r == "even":
            n = ri(2, 6)
            return mq("Je gooit %d keer met een dobbelsteen. Hoe groot is de kans dat het %s keer een even getal is?" % (n, "elke"), F(1, 2 ** n), [F(n, 6), F(1, 2 * n), F(1, 2)],
                      "Elke keer 1/2: (1/2)%s = <b>%s</b>." % (sup(n), fq(F(1, 2 ** n))))
        n = ri(2, 5)
        g = ri(1, 5)
        p = F(6 - g, 6)
        return mq("Je gooit %d keer met een dobbelsteen. Hoe groot is de kans dat het elke keer meer dan %d ogen is?" % (n, g), p ** n, [p * n if p * n < 1 else p / 2, p, (1 - p) ** n],
                  "Per worp %s, dus (%s)%s = <b>%s</b>." % (fq(p), fq(p), sup(n), fq(p ** n)))

    def vaas():
        r, b = ri(2, 9), ri(2, 9)
        t = r + b
        terug = ch([True, False])
        if terug:
            v = F(r, t) * F(r, t)
            return mq("In een vaas zitten %d rode en %d blauwe knikkers. Je pakt twee keer een knikker mét terugleggen. Hoe groot is de kans op twee rode?" % (r, b), v,
                      [F(r, t) * F(r - 1, t - 1), F(2 * r, t), F(r, t)], "%d/%d · %d/%d = <b>%s</b>." % (r, t, r, t, fq(v)))
        v = F(r, t) * F(r - 1, t - 1)
        return mq("In een vaas zitten %d rode en %d blauwe knikkers. Je pakt twee knikkers zonder terugleggen. Hoe groot is de kans op twee rode?" % (r, b), v,
                  [F(r, t) ** 2, F(r - 1, t - 1), F(2, t)], "%d/%d · %d/%d = <b>%s</b>." % (r, t, r - 1, t - 1, fq(v)))

    def complement():
        p = ri(5, 95)
        w = ch(["een trein te laat is", "het morgen regent", "een lamp kapot is", "een leerling een fiets heeft", "een klant met pin betaalt"])
        return mq("De kans dat %s, is %s. Hoe groot is de kans dat dit niet zo is?" % (w, dd(p / 100)), (100 - p) / 100, [p / 100, 1 + p / 100, (100 - p) / 1000],
                  "P(niet) = 1 − %s = <b>%s</b>." % (dd(p / 100), dd((100 - p) / 100)), fmt=dd)

    def somregel():
        a, b = ri(5, 40), ri(5, 40)
        w = ch([("bus", "trein"), ("A", "B"), ("rood", "groen")])
        return mq("De kans op %s is %s en de kans op %s is %s. De gebeurtenissen kunnen niet tegelijk gebeuren. Hoe groot is P(%s of %s)?" % (w[0], dd(a / 100), w[1], dd(b / 100), w[0], w[1]),
                  (a + b) / 100, [a * b / 10000, abs(a - b) / 100 if a != b else (a + b) / 200, 1 - (a + b) / 100], "Somregel: %s + %s = <b>%s</b>." % (dd(a / 100), dd(b / 100), dd((a + b) / 100)), fmt=dd)

    def ev():
        prijs = ri(2, 10)
        n = ch([6, 10, 20, 36, 50, 100])
        k = ri(1, max(1, n // 5))
        win = ri(5, 60)
        e = F(k, n) * win - prijs
        return mq("Een spel kost € %d. Met kans %s win je € %d (anders niets). Wat is de verwachte winst per spel?" % (prijs, fq(F(k, n)), win), float(e),
                  [float(F(k, n) * win), float(e + prijs * 2), win - prijs], "E = %s · %d − %d = <b>%s</b>." % (fq(F(k, n)), win, prijs, eur(float(e))), fmt=eur)

    sets = [("Dobbelstenen", [(dobbel, 20)]), ("Trekken uit een vaas", [(vaas, 20)]), ("Complementregel en somregel", [(complement, 10), (somregel, 10)]),
            ("Verwachtingswaarde", [(ev, 20)]), ("Door elkaar", [(dobbel, 5), (vaas, 5), (somregel, 5), (ev, 5)])]
    return unit("kansrekening", "ST", "Kansrekening", "Kansrekening",
                "Kansen berekenen met de productregel, somregel en complementregel, met en zonder terugleggen, en de verwachtingswaarde van een kansexperiment bepalen.",
                "Gratis wiskunde A-werkbladen havo/vwo: kansrekening. Productregel, somregel, complementregel en verwachtingswaarde, 100 opgaven met uitleg en antwoorden.",
                "En → keer, of → plus, niet → 1 min", "Minstens één? Reken met 1 − P(geen enkele).", sets,
                ["Productregel: kansen na elkaar vermenigvuldig je. Zonder terugleggen verandert de kans bij de tweede trekking.",
                 "Somregel: bij gebeurtenissen die niet tegelijk kunnen gebeuren tel je de kansen op. Complementregel: P(niet A) = 1 − P(A).",
                 "Verwachtingswaarde: tel bij elke uitkomst waarde × kans op. Het is het gemiddelde op de lange duur."],
                [("Twee zessen met twee dobbelstenen", ["1/6 · 1/6."], "1/36"), ("Minstens één kop bij 3 worpen", ["1 − (1/2)³."], "7/8")],
                [["Minstens één zes in 3 worpen = 3/6", "1 − (5/6)³ ≈ 0,421"], ["Zonder terugleggen elke keer dezelfde kans", "Het aantal knikkers neemt af"]],
                [("Wat is een kansboom?", "Een tekening met takken voor elke uitkomst. Langs een route vermenigvuldig je, verschillende routes tel je op."),
                 ("Wanneer is een spel eerlijk?", "Als de verwachte winst 0 is.")])


# ============================================================ 8. Binomiale verdeling
def binomiaal(lv):
    CTX = [("Een vaccin werkt bij %s van de mensen. Je kiest %d mensen.", "het vaccin werkt"), ("Bij een multiplechoicetoets gok je %d vragen met kans %s op goed.", "goed"),
           ("Een zaadje kiemt met kans %s. Je plant %d zaadjes.", "een zaadje kiemt"), ("%s van de lampen is kapot. Je test %d lampen.", "een lamp is kapot")]

    def kans():
        n = ri(4, 15)
        p = ch([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.9])
        k = ri(0, n)
        v = C(n, k) * p ** k * (1 - p) ** (n - k)
        if v < 0.0005:
            return None
        return mq("X is binomiaal verdeeld met n = %d en p = %s. Bereken P(X = %d). Rond af op drie decimalen." % (n, dd(p), k), round(v, 3),
                  [round(p ** k * (1 - p) ** (n - k), 3), round(C(n, k) * p ** k, 3) if C(n, k) * p ** k < 1 else round(v + 0.05, 3), round(k / n, 3)],
                  "P(X = %d) = %d nCr %d · %s%s · %s%s ≈ <b>%s</b>." % (k, n, k, dd(p), sup(k), dd(round(1 - p, 2)), sup(n - k), d3(v)), fmt=d3)

    def cum():
        n = ri(5, 20)
        p = ch([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
        k = ri(1, min(4, n - 1))
        v = sum(C(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
        if ch([True, False]):
            return mq("X is binomiaal verdeeld met n = %d en p = %s. Bereken P(X ≤ %d). Rond af op drie decimalen." % (n, dd(p), k), round(v, 3),
                      [round(v - C(n, k) * p ** k * (1 - p) ** (n - k), 3), round(1 - v, 3), round(C(n, k) * p ** k * (1 - p) ** (n - k), 3)],
                      "Met binomcdf(%d, %s, %d) ≈ <b>%s</b>." % (n, dd(p), k, d3(v)), fmt=d3)
        w = 1 - v
        return mq("X is binomiaal verdeeld met n = %d en p = %s. Bereken P(X > %d). Rond af op drie decimalen." % (n, dd(p), k), round(w, 3),
                  [round(v, 3), round(1 - v + C(n, k) * p ** k * (1 - p) ** (n - k), 3), round(1 - C(n, k) * p ** k * (1 - p) ** (n - k), 3)],
                  "P(X > %d) = 1 − P(X ≤ %d) ≈ 1 − %s = <b>%s</b>." % (k, k, d3(v), d3(w)), fmt=d3)

    def verwacht():
        n = ch([10, 20, 25, 40, 50, 60, 80, 100, 120, 150, 200, 250, 400, 500])
        p = ch([0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.6, 0.75, 0.8])
        w = ch(["van de leerlingen komt met de fiets", "van de eieren is gebroken", "van de bezoekers koopt iets", "van de pakketjes komt te laat"])
        e = n * p
        if ch([True, False]) or e != int(e):
            return mq("%s%% %s. Je kiest er %d. Hoeveel verwacht je er?" % (dd(p * 100), w, n), e, [n * (1 - p), p, n + p * 100], "E(X) = n · p = %d · %s = <b>%s</b>." % (n, dd(p), dd(e)), fmt=dd)
        s = math.sqrt(n * p * (1 - p))
        return mq("%s%% %s. Je kiest er %d. Bereken de standaardafwijking van het aantal. Rond af op één decimaal." % (dd(p * 100), w, n), round(s, 1),
                  [round(n * p * (1 - p), 1), round(math.sqrt(n * p), 1), round(e, 1)], "σ = √(n · p · (1 − p)) = √(%d · %s · %s) ≈ <b>%s</b>." % (n, dd(p), dd(round(1 - p, 2)), d1(s)), fmt=d1)

    def herken():
        n = ri(5, 30)
        p = ch([(F(1, 6), "een zes", "een dobbelsteen %d keer gooien"), (F(1, 2), "kop", "een munt %d keer opgooien"), (F(1, 4), "goed", "%d vragen met vier keuzes gokken"),
                (F(1, 5), "goed", "%d vragen met vijf keuzes gokken"), (F(1, 10), "het juiste cijfer", "%d keer een cijfer van 0 t/m 9 raden")])
        good = "n = %d en p = %s" % (n, sf(p[0]))
        return mcq("X is het aantal keer %s bij %s. Welke parameters heeft X?" % (p[1], p[2] % n), good,
                   ["n = %d en p = %s" % (n, sf(1 - p[0])), "n = %s en p = %d" % (sf(p[0]), n), "n = %d en p = %s" % (n + 1, sf(p[0])), "n = %d en p = %s" % (n, sf(p[0] * 2))],
                   "Er zijn %d onafhankelijke herhalingen met elke keer kans %s op succes: <b>%s</b>." % (n, sf(p[0]), good))

    sets = [("P(X = k) berekenen", [(kans, 20)]), ("Cumulatieve kansen", [(cum, 20)]), ("Verwachtingswaarde en standaardafwijking", [(verwacht, 20)]),
            ("n en p herkennen", [(herken, 20)]), ("Door elkaar", [(kans, 7), (cum, 7), (verwacht, 6)])]
    return unit("binomiale-verdeling", "ST", "De binomiale verdeling", "Binomiale verdeling",
                "Kansexperimenten met n onafhankelijke herhalingen en succeskans p beschrijven met de binomiale verdeling: P(X = k), P(X ≤ k), verwachtingswaarde n · p en standaardafwijking.",
                "Gratis wiskunde A-werkbladen havo/vwo: de binomiale verdeling. binompdf, binomcdf en verwachtingswaarde, 100 opgaven met uitleg en antwoorden.",
                "n herhalingen, steeds kans p", "P(X = k) = (n nCr k) · pᵏ · (1 − p)ⁿ⁻ᵏ en E(X) = n · p.", sets,
                ["Een binomiaal experiment: n keer hetzelfde onafhankelijk herhalen, elke keer succes of mislukking met dezelfde kans p.",
                 "P(X = k) = (n nCr k) · pᵏ · (1 − p)ⁿ⁻ᵏ, op de rekenmachine binompdf. P(X ≤ k) is binomcdf. P(X > k) = 1 − P(X ≤ k).",
                 "Verwachtingswaarde E(X) = n · p, standaardafwijking σ = √(n · p · (1 − p))."],
                [("n = 10, p = 0,5, P(X = 5)", ["10 nCr 5 · 0,5¹⁰."], "≈ 0,246"), ("200 personen, p = 0,3", ["200 · 0,3."], "E(X) = 60")],
                [["P(X > 3) = 1 − P(X ≤ 4)", "P(X > 3) = 1 − P(X ≤ 3)"], ["Factor n nCr k vergeten", "Er zijn n nCr k volgordes met k successen"]],
                [("Wanneer mag je de binomiale verdeling gebruiken?", "Als de herhalingen onafhankelijk zijn en de kans op succes steeds gelijk is, bijvoorbeeld bij trekken mét terugleggen."),
                 ("Wat is het verschil tussen binompdf en binomcdf?", "binompdf geeft P(X = k), binomcdf geeft P(X ≤ k).")])


# ============================================================ 9. Normale verdeling
def normaal(lv):
    CTX = [("de lengte van volwassen vrouwen", "cm", (164, 172), (5, 8)), ("het gewicht van appels", "gram", (150, 220), (10, 25)),
           ("de inhoud van pakken melk", "ml", (995, 1010), (3, 8)), ("de reistijd naar school", "minuten", (20, 40), (3, 7)),
           ("de IQ-score", "punten", (100, 100), (15, 15)), ("de levensduur van een lamp", "uur", (900, 1200), (60, 120)),
           ("het geboortegewicht van baby’s", "gram", (3300, 3500), (400, 550)), ("de score op een toets", "punten", (60, 75), (8, 12))]

    def ctx():
        w, u, mr, sr = ch(CTX)
        return w, u, ri(*mr), ri(*sr)

    VUIST = [(-1, 1, 68), (-2, 2, 95), (1, None, 16), (2, None, 2.5), (None, -1, 16), (None, -2, 2.5), (0, None, 50), (-1, 0, 34), (0, 2, 47.5), (-2, -1, 13.5), (1, 2, 13.5)]

    def bereik(lo, hi, m, s):
        if lo is None:
            return "kleiner dan %s" % num(m + hi * s)
        if hi is None:
            return "groter dan %s" % num(m + lo * s)
        return "tussen %s en %s" % (num(m + lo * s), num(m + hi * s))

    def vuist():
        w, u, m, s = ctx()
        lo, hi, p = ch(VUIST)
        return mq("%s is normaal verdeeld met gemiddelde %s %s en standaardafwijking %s %s. Welk percentage is %s %s? Gebruik de vuistregels." % (
            w[0].upper() + w[1:], num(m), u, num(s), u, bereik(lo, hi, m, s), u), p, [x for x in (68, 95, 16, 2.5, 34, 47.5, 50, 13.5, 99.7) if x != p][:5],
            "Volgens de vuistregels: <b>%s%%</b>." % dd(p), fmt=lambda z: dd(z) + "%")

    def grens():
        w, u, m, s = ctx()
        k = ch([1, 2, 3])
        p = {1: 68, 2: 95, 3: 99.7}[k]
        good = "tussen %s en %s %s" % (num(m - k * s), num(m + k * s), u)
        return mcq("%s is normaal verdeeld met μ = %s en σ = %s %s. Tussen welke waarden ligt de middelste %s%%?" % (w[0].upper() + w[1:], num(m), num(s), u, dd(p)), good,
                   ["tussen %s en %s %s" % (num(m - j * s), num(m + j * s), u) for j in (1, 2, 3) if j != k] + ["tussen %s en %s %s" % (num(m - k), num(m + k), u)],
                   "μ ± %d · σ = %s ± %s: <b>%s</b>." % (k, num(m), num(k * s), good))

    def cdf():
        w, u, m, s = ctx()
        z = ri(-200, 200) / 100
        x = round(m + z * s)
        if x == m:
            return None
        zz = (x - m) / s
        v = 0.5 * (1 + math.erf(zz / math.sqrt(2)))
        up = ch([True, False])
        r = 1 - v if up else v
        return mq("%s is normaal verdeeld met μ = %s en σ = %s %s. Bereken met normalcdf de kans dat de waarde %s %s %s is. Rond af op drie decimalen." % (
            w[0].upper() + w[1:], num(m), num(s), u, "groter" if up else "kleiner", "dan", num(x)) + "", round(r, 3), [round(1 - r, 3), round(abs(zz) / 10, 3), round(r / 2, 3)],
            "normalcdf geeft ≈ <b>%s</b>." % d3(r), fmt=d3)

    def zscore():
        w, u, m, s = ctx()
        z = ch([-2.5, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5, 3])
        x = m + z * s
        if x != int(x):
            return None
        return mq("%s is normaal verdeeld met μ = %s en σ = %s %s. Hoeveel standaardafwijkingen ligt %s %s van het gemiddelde af (z-score)?" % (
            w[0].upper() + w[1:], num(m), num(s), u, num(int(x)), u), z, [-z, z * s, x - m], "z = (%s − %s) : %s = <b>%s</b>." % (num(int(x)), num(m), num(s), dd(z)), fmt=dd)

    sets = [("Vuistregels", [(vuist, 20)]), ("Het middelste deel", [(grens, 20)]), ("Kansen met normalcdf", [(cdf, 20)]),
            ("z-scores", [(zscore, 20)]), ("Door elkaar", [(vuist, 7), (cdf, 7), (zscore, 6)])]
    return unit("normale-verdeling", "ST", "De normale verdeling", "Normale verdeling",
                "Normaal verdeelde grootheden beschrijven met gemiddelde en standaardafwijking, de vuistregels gebruiken, kansen berekenen met normalcdf en z-scores bepalen.",
                "Gratis wiskunde A-werkbladen havo/vwo: de normale verdeling. Vuistregels, normalcdf en z-scores, 100 opgaven met uitleg en antwoorden.",
                "68% binnen μ ± σ, 95% binnen μ ± 2σ", "Een klokvorm, symmetrisch rond het gemiddelde μ.", sets,
                ["Een normale verdeling is klokvormig en symmetrisch rond het gemiddelde μ. De standaardafwijking σ bepaalt de breedte.",
                 "Vuistregels: 68% ligt tussen μ − σ en μ + σ, 95% tussen μ − 2σ en μ + 2σ, 99,7% tussen μ − 3σ en μ + 3σ.",
                 "Precieze kansen bereken je met normalcdf(ondergrens, bovengrens, μ, σ). De z-score is (x − μ) : σ."],
                [("μ = 170, σ = 6, groter dan 176", ["176 = μ + σ.", "(100 − 68) : 2."], "16%"),
                 ("μ = 50, σ = 4, x = 58", ["(58 − 50) : 4."], "z = 2")],
                [["95% binnen μ ± σ", "95% ligt binnen μ ± 2σ"], ["Boven μ + σ ligt 32%", "32% ligt buiten μ ± σ, aan één kant de helft: 16%"]],
                [("Waar zie je normale verdelingen?", "Bij lengtes, gewichten, meetfouten en inhoud van verpakkingen: veel waarden rond het gemiddelde, weinig ver ervan af."),
                 ("Wat betekent een z-score van −1,5?", "Dat de waarde 1,5 standaardafwijking onder het gemiddelde ligt.")])


UNITS = [formules, tellen, groei, machten, veranderingen, spreiding, kansen, binomiaal, normaal]
