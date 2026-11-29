# -*- coding: utf-8 -*-
"""Nederland / rekenen-wiskunde groep 3–8: breuken, kommagetallen, procenten, verhoudingen, geld, klok, meten,
omtrek en oppervlakte, vormen, tabellen en grafieken, schatten en afronden, negatieve getallen."""
from fractions import Fraction as F
from math import gcd
from nl_common import (num, dec, eur, u, mcq, NB, Kids, zij, Zij, haar, klok, klok_woord, hm, staaf, wrap, text, line, table,
                       getallenlijn, INK, GREEN, FILL, RED, BLUE, GRAY)
import nl_rek as A

R = None
K = None


def setup(rnd):
    global R, K
    R = rnd
    K = Kids(rnd)


def ri(a, b):
    return R.randint(a, b)


def ch(xs):
    return R.choice(list(xs))


unit = A.unit
nums = A.nums


def fr(a, b):
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (a, b)


def ff(x):
    """Fraction → HTML (gemengd getal als > 1)"""
    x = F(x)
    if x.denominator == 1:
        return num(x.numerator)
    w, r = divmod(x.numerator, x.denominator)
    return (num(w) + NB if w else "") + fr(r, x.denominator)


def ffi(x):
    """Fraction → HTML, onechte breuk blijft onecht"""
    x = F(x)
    return num(x.numerator) if x.denominator == 1 else fr(x.numerator, x.denominator)


def dz(x, p=None):
    return dec(float(x), p)


# ============================================================ Breuken
def breuken(lv):
    DEN = {5: [2, 3, 4, 5, 6, 8, 10], 6: [2, 3, 4, 5, 6, 8, 10, 12], 7: [2, 3, 4, 5, 6, 8, 9, 10, 12], 8: [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]}[lv]

    def deel_svg(a, b):
        w = 300.0 / b
        s = "".join("<rect x='%.1f' y='8' width='%.1f' height='40' fill='%s' stroke='%s' stroke-width='1.5'/>" % (10 + i * w, w, GREEN if i < a else "#fff", INK) for i in range(b))
        return wrap(320, 56, s, "strook verdeeld in %d gelijke delen, %d gekleurd" % (b, a))

    def plaatje():
        b = ch(DEN)
        a = ri(1, b - 1)
        return mcq("Welk deel van de strook is gekleurd?" + deel_svg(a, b), fr(a, b), [fr(b - a, b), fr(a, b - a), fr(1, b), fr(b, a)],
                   "De strook is in %d gelijke delen verdeeld en %d delen zijn gekleurd: <b>%s</b>." % (b, a, fr(a, b)))

    def van():
        b = ch(DEN)
        a = ri(1, b - 1)
        n = b * ri(2, 12)
        v = n // b * a
        return mcq("Hoeveel is %s van %s?" % (fr(a, b), num(n)), num(v), nums([n // b, n * a, n - v if n - v != v else v + a]),
                   "Eerst %s : %d = %s, dan keer %d: <b>%s</b>." % (num(n), b, num(n // b), a, num(v)))

    def groter():
        b1, b2 = R.sample(DEN, 2)
        if lv == 5:
            a1 = a2 = ri(1, min(b1, b2) - 1)
        else:
            a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
        x, y = F(a1, b1), F(a2, b2)
        if x == y:
            return None
        hb, hs = ((a1, b1), (a2, b2)) if x > y else ((a2, b2), (a1, b1))
        if lv == 5:
            e = "Bij dezelfde teller is de breuk met de kleinste noemer het grootst: de stukken zijn groter. Dus <b>%s</b>." % fr(*hb)
        else:
            n = hb[1] * hs[1] // gcd(hb[1], hs[1])
            e = "Maak de noemers gelijk: %s en %s. De grootste is <b>%s</b>." % (fr(hb[0] * n // hb[1], n), fr(hs[0] * n // hs[1], n), fr(*hb))
        return mcq("Welke breuk is groter: %s of %s?" % (fr(a1, b1), fr(a2, b2)), fr(*hb), [fr(*hs), "Ze zijn even groot", fr(1, hb[1] * 2)], e)

    def gelijk():
        b = ch(DEN)
        a = ri(1, b - 1)
        if gcd(a, b) > 1:
            return None
        k = ri(2, 6)
        return mcq("Welke breuk is gelijk aan %s en heeft %d als noemer?" % (fr(a, b), b * k), fr(a * k, b * k), [fr(a + b * k - b, b * k), fr(a, b * k), fr(a * k + 1, b * k)],
                   "Teller en noemer allebei keer %d: <b>%s</b>." % (k, fr(a * k, b * k)))

    def vereenvoudig():
        b = ch(DEN)
        a = ri(1, b - 1)
        if gcd(a, b) > 1:
            return None
        k = ri(2, 6)
        A_, B_ = a * k, b * k
        return mcq("Schrijf %s zo eenvoudig mogelijk." % fr(A_, B_), fr(a, b), [fr(A_ // 2, B_ // 2) if A_ % 2 == 0 and B_ % 2 == 0 and k != 2 else fr(a + 1, b), fr(A_ - k, B_ - k) if A_ > k else fr(a, b + 1), fr(b, a) if a > 1 else fr(a, b * 2)],
                   "Deel teller en noemer door %d: <b>%s</b>." % (k, fr(a, b)))

    def opt(same):
        b1 = ch(DEN)
        b2 = b1 if same else ch([d for d in DEN if d != b1])
        a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
        x, y = F(a1, b1), F(a2, b2)
        if R.random() < 0.5 or x <= y:
            v = x + y
            w = fr(a1 + a2, b1 + b2) if not same else fr(a1 + a2, 2 * b1)
            return mcq("%s + %s = ?" % (fr(a1, b1), fr(a2, b2)), ff(v), [w, ff(v + F(1, b1 * b2 // gcd(b1, b2))), ffi(v) if ffi(v) != ff(v) else ff(x * y + 1)],
                       "%s<b>%s</b>." % ("" if same else "Maak de noemers gelijk. ", ff(v)))
        v = x - y
        return mcq("%s − %s = ?" % (fr(a1, b1), fr(a2, b2)), ff(v), [fr(abs(a1 - a2), abs(b1 - b2)) if not same and a1 != a2 and b1 != b2 else fr(a1 - a2, 2 * b1), ff(v + F(1, b1 * b2 // gcd(b1, b2))), ff(x + y)],
                   "%s<b>%s</b>." % ("" if same else "Maak de noemers gelijk. ", ff(v)))

    def gemengd():
        b = ch(DEN[:7])
        w, a = ri(1, 5), ri(1, b - 1)
        n = w * b + a
        if R.random() < 0.5:
            return mcq("Schrijf %s als gemengd getal." % fr(n, b), ff(F(n, b)), [num(w) + NB + fr(a + 1, b), num(w + 1) + NB + fr(a, b), num(a) + NB + fr(w, b)],
                       "%d : %d = %d rest %d: <b>%s</b>." % (n, b, w, a, ff(F(n, b))))
        return mcq("Schrijf %s als breuk." % ff(F(n, b)), fr(n, b), [fr(w + a, b), fr(w * a, b), fr(n, w)],
                   "%d × %d + %d = %d: <b>%s</b>." % (w, b, a, n, fr(n, b)))

    def maal():
        b1, b2 = ch(DEN), ch(DEN)
        a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
        if R.random() < 0.4:
            n = ri(2, 9)
            v = F(a1 * n, b1)
            return mcq("%d × %s = ?" % (n, fr(a1, b1)), ff(v), [fr(a1 * n, b1 * n), fr(a1, b1 * n), ff(v + 1)],
                       "%d keer %d is %d %s: <b>%s</b>." % (n, a1, a1 * n, "delen" if a1 * n > 1 else "deel", ff(v)))
        v = F(a1, b1) * F(a2, b2)
        return mcq("%s × %s = ?" % (fr(a1, b1), fr(a2, b2)), ff(v), [ff(F(a1 + a2, b1 * b2)), ff(F(a1 * a2, b1 + b2)), ff(F(a1, b1) + F(a2, b2))],
                   "Teller keer teller en noemer keer noemer: %s = <b>%s</b>." % (fr(a1 * a2, b1 * b2), ff(v)))

    def naar_dec():
        b = ch([2, 4, 5, 10, 20, 25] if lv == 8 else [2, 4, 5, 10])
        a = ri(1, b - 1)
        v = F(a, b)
        return mcq("Welk kommagetal is gelijk aan %s?" % fr(a, b), dz(v), [dz(F(a, 10)) if b != 10 else dz(F(a, 100)), "%d,%d" % (a, b), dz(v + F(1, 10))],
                   "%s = %s : %d = <b>%s</b>." % (fr(a, b), a, b, dz(v)))

    def verhaal():
        nm, g = K.next()
        k = ri(0, 2)
        if k == 0:
            b = ch([3, 4, 5, 6, 8])
            a = ri(1, b - 1)
            n = b * ri(3, 8)
            v = n // b * a
            return mcq("%s heeft %d euro. %s geeft %s ervan uit aan een boek. Hoeveel euro kost het boek?" % (nm, n, Zij(g), fr(a, b)), num(v), nums([n // b, n - v, v + n // b]),
                       "%d : %d × %d = <b>%d euro</b>." % (n, b, a, v))
        if k == 1:
            b = ch([4, 6, 8, 10, 12])
            a = ri(1, b - 2)
            return mcq("Een pizza is in %d gelijke stukken gesneden. %s eet er %d. Welk deel van de pizza is over?" % (b, nm, a), ff(F(b - a, b)), [fr(a, b), fr(b - a, a), fr(1, b - a)],
                       "Er zijn %d van de %d stukken over: <b>%s</b>." % (b - a, b, ff(F(b - a, b))))
        b1, b2 = R.sample([2, 3, 4, 6, 8], 2)
        x, y = F(1, b1), F(1, b2)
        if x + y >= 1:
            return None
        v = 1 - x - y
        return mcq("%s leest op maandag %s van een boek en op dinsdag %s. Welk deel moet %s nog lezen?" % (nm, fr(1, b1), fr(1, b2), zij(g)), ff(v), [ff(x + y), fr(2, b1 + b2), ff(1 - x)],
                   "Samen %s gelezen. Over: 1 − %s = <b>%s</b>." % (ff(x + y), ff(x + y), ff(v)))

    if lv == 5:
        sets = [("Breuken herkennen", [(plaatje, 20)]), ("Deel van een hoeveelheid", [(van, 20)]), ("Breuken vergelijken", [(groter, 20)]),
                ("Gelijkwaardige breuken", [(gelijk, 20)]), ("Verhaaltjessommen", [(verhaal, 14), (van, 6)])]
        T = ("Breuken", "Breuken", "Breuken als deel van een geheel en van een hoeveelheid, breuken vergelijken en gelijkwaardige breuken.")
    elif lv == 6:
        sets = [("Gelijkwaardige breuken", [(gelijk, 20)]), ("Vereenvoudigen", [(vereenvoudig, 20)]), ("Breuken vergelijken", [(groter, 20)]),
                ("Optellen en aftrekken", [(lambda: opt(True), 20)]), ("Verhaaltjessommen", [(verhaal, 12), (van, 8)])]
        T = ("Breuken vereenvoudigen en optellen", "Breuken optellen", "Gelijkwaardige breuken, vereenvoudigen, vergelijken en optellen en aftrekken met gelijke noemers.")
    elif lv == 7:
        sets = [("Gemengde getallen", [(gemengd, 20)]), ("Gelijknamig maken", [(groter, 10), (vereenvoudig, 10)]), ("Optellen", [(lambda: opt(False), 20)]),
                ("Aftrekken en optellen", [(lambda: opt(False), 10), (lambda: opt(True), 10)]), ("Verhaaltjessommen", [(verhaal, 14), (van, 6)])]
        T = ("Breuken met verschillende noemers", "Breuken optellen en aftrekken", "Gemengde getallen, gelijknamig maken en optellen en aftrekken van breuken met verschillende noemers.")
    else:
        sets = [("Breuk van een getal", [(van, 20)]), ("Breuken vermenigvuldigen", [(maal, 20)]), ("Breuken en kommagetallen", [(naar_dec, 20)]),
                ("Optellen en aftrekken", [(lambda: opt(False), 14), (gemengd, 6)]), ("Verhaaltjessommen", [(verhaal, 14), (vereenvoudig, 6)])]
        T = ("Rekenen met breuken", "Rekenen met breuken", "Breuk van een getal, breuken vermenigvuldigen, breuken als kommagetal en optellen en aftrekken van breuken.")
    return unit("breuken", "V", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. Uitleg, 100 oefenvragen en antwoorden om te printen." % (lv, T[0].lower()),
                "De noemer zegt in hoeveel stukken", "De teller zegt hoeveel stukken je hebt", sets,
                ["Een breuk is een deel van een geheel. Bij %s is het geheel in 4 gelijke stukken verdeeld en heb je er 3." % fr(3, 4),
                 "Teller en noemer met hetzelfde getal vermenigvuldigen of delen geeft een gelijkwaardige breuk: %s = %s." % (fr(1, 2), fr(2, 4)),
                 "Om breuken op te tellen of te vergelijken maak je eerst de noemers gelijk."],
                [("%s van 20 = ?" % fr(3, 4), ["20 : 4 = 5", "5 × 3 = 15"], "15"),
                 ("%s + %s = ?" % (fr(1, 2), fr(1, 3)), ["%s = %s en %s = %s" % (fr(1, 2), fr(3, 6), fr(1, 3), fr(2, 6)), "%s + %s = %s" % (fr(3, 6), fr(2, 6), fr(5, 6))], fr(5, 6))],
                [["%s + %s = %s" % (fr(1, 2), fr(1, 3), fr(2, 5)), "Eerst gelijknamig maken: %s" % fr(5, 6)],
                 ["%s is groter dan %s, want 8 is groter" % (fr(1, 8), fr(1, 4)), "%s is groter: vier stukken zijn groter dan acht stukken" % fr(1, 4)],
                 ["%s van 20 = 5" % fr(3, 4), "%s van 20 = 5, dus %s = 15" % (fr(1, 4), fr(3, 4))]],
                [("Wat is het verschil tussen teller en noemer?", "De noemer (onder de streep) zegt in hoeveel gelijke delen het geheel is verdeeld. De teller (boven de streep) zegt hoeveel van die delen je neemt."),
                 ("Wat is gelijknamig maken?", "Breuken dezelfde noemer geven, zonder hun waarde te veranderen. Dan kun je ze makkelijk vergelijken, optellen en aftrekken.")])


# ============================================================ Kommagetallen
def kommagetallen(lv):
    P = {6: 2, 7: 3, 8: 3}[lv]

    def rd(p=None):
        p = p or ri(1, P)
        return F(ri(10 ** p + 1, 30 * 10 ** p), 10 ** p)

    def waarde():
        x = rd(P)
        s = dz(x, P)
        ip, fp = s.split(",")
        i = ri(0, P - 1)
        d = int(fp[i])
        if d == 0 or fp.count(fp[i]) > 1 or fp[i] in ip:
            return None
        names = ["tienden", "honderdsten", "duizendsten"]
        return mcq("Wat is de waarde van de <b>%d</b> in %s?" % (d, s), "%d %s" % (d, names[i]), ["%d %s" % (d, n) for n in names if n != names[i]][:2] + ["%d eenheden" % d],
                   "De %d staat op de %de plaats na de komma: <b>%d %s</b>." % (d, i + 1, d, names[i]))

    def vergelijk():
        a = F(ri(11, 99), 10)
        b = F(ri(101, 999), 100)
        if a == b or int(a) != int(b):
            b = F(int(a) * 100 + ri(1, 99), 100)
        if a == b:
            return None
        big = max(a, b)
        sm = min(a, b)
        return mcq("Welk getal is groter: %s of %s?" % (dz(a), dz(b)), dz(big), [dz(sm), "Ze zijn even groot", dz(big + F(1, 10))],
                   "Zet er nullen achter zodat beide getallen even veel cijfers na de komma hebben. Dan zie je: <b>%s</b> is groter." % dz(big))

    def opt():
        a, b = rd(), rd()
        if R.random() < 0.5:
            v = a + b
            w = F(int(a * 10) + int(b * 100), 100) if a.denominator != b.denominator else v + F(1, 10)
            return mcq("%s + %s = ?" % (dz(a), dz(b)), dz(v), [dz(w), dz(v + 1), dz(v - F(1, 10)) if v > 1 else dz(v * 10)],
                       "Zet de komma's onder elkaar: <b>%s</b>." % dz(v))
        if a < b:
            a, b = b, a
        v = a - b
        if v == 0:
            return None
        return mcq("%s − %s = ?" % (dz(a), dz(b)), dz(v), [dz(v + F(1, 10)), dz(v + 1), dz(a + b)],
                   "Zet de komma's onder elkaar en vul aan met nullen: <b>%s</b>." % dz(v))

    def tien():
        x = rd()
        f = ch([10, 100, 1000][:P])
        if R.random() < 0.5:
            v = x * f
            return mcq("%s × %s = ?" % (dz(x), num(f)), dz(v), [dz(x * f / 10) if f > 10 else dz(x * 100), dz(x * f * 10), dz(x + f)],
                       "Bij keer %s schuift de komma %d plaats%s naar rechts: <b>%s</b>." % (num(f), len(str(f)) - 1, "" if f == 10 else "en", dz(v)))
        v = x / f
        return mcq("%s : %s = ?" % (dz(x), num(f)), dz(v), [dz(x / f * 10) if f > 10 else dz(x / 100), dz(x * f), dz(v / 10)],
                   "Bij gedeeld door %s schuift de komma %d plaats%s naar links: <b>%s</b>." % (num(f), len(str(f)) - 1, "" if f == 10 else "en", dz(v)))

    def maal():
        x = F(ri(11, 99), 10)
        n = ri(2, 9)
        if lv == 8 and R.random() < 0.5:
            y = F(ri(2, 9), 10)
            v = x * y
            return mcq("%s × %s = ?" % (dz(x), dz(y)), dz(v), [dz(v * 10), dz(v / 10), dz(x + y)],
                       "Reken eerst %d × %d = %d. Er staan samen 2 cijfers achter de komma: <b>%s</b>." % (x * 10, y * 10, x * y * 100, dz(v)))
        v = x * n
        return mcq("%d × %s = ?" % (n, dz(x)), dz(v), [dz(v * 10), dz(F(int(x) * n, 1) + (x - int(x))), dz(v + 1)],
                   "%d × %d = %d, dan één cijfer achter de komma: <b>%s</b>." % (n, x * 10, x * 10 * n, dz(v)))

    def afronden():
        x = F(ri(1001, 9999), 100) if P == 2 else F(ri(10001, 99999), 1000)
        p = ch([0, 1]) if P == 2 else ch([0, 1, 2])
        v = round(float(x), p) if True else 0
        v = F(int(x * 10 ** p + F(1, 2)), 10 ** p)
        tr = F(int(x * 10 ** p), 10 ** p)
        if v == tr:
            tr = v + F(1, 10 ** p)
        lab = ["een heel getal", "één cijfer achter de komma", "twee cijfers achter de komma"][p]
        return mcq("Rond %s af op %s." % (dz(x), lab), dz(v, p) if p else num(int(v)), [dz(tr, p) if p else num(int(tr)), dz(x, P - 1) if P - 1 != p and P > 1 else dz(v + F(2, 10 ** p), p) if p else num(int(v) + 2), dz(v + F(1, 10 ** p), p) if p else num(int(v) + 1)],
                   "Kijk naar het cijfer erna: 5 of meer, dan naar boven, anders naar beneden: <b>%s</b>." % (dz(v, p) if p else num(int(v))))

    def geld():
        a, b = ri(120, 2500), ri(80, 1500)
        nm, g = K.next()
        k = ri(0, 1)
        if k == 0:
            return mcq("%s koopt een boek van %s en een pen van %s. Hoeveel betaalt %s samen?" % (nm, eur(a), eur(b), zij(g)), eur(a + b), [eur(a + b + 100), eur(a + b - 10), eur(a + b + 1000)],
                       "%s + %s = <b>%s</b>." % (eur(a), eur(b), eur(a + b)))
        p = ch([1000, 2000, 5000])
        if a >= p:
            return None
        return mcq("%s betaalt %s met een briefje van %s. Hoeveel krijgt %s terug?" % (nm, eur(a), eur(p), zij(g)), eur(p - a), [eur(p - a + 100), eur(p - a - 10), eur(a)],
                   "%s − %s = <b>%s</b>." % (eur(p), eur(a), eur(p - a)))

    def lijn():
        lo = ri(0, 9)
        k = ri(1, 9)
        if k == 5:
            return None
        v = F(lo * 10 + k, 10)
        pic = getallenlijn(lo * 10, lo * 10 + 10, 1, marks=[(lo * 10 + k, "?")], labels=[lo * 10, lo * 10 + 10]).replace(">%d<" % (lo * 10), ">%d<" % lo, 1).replace(">%d<" % (lo * 10 + 10), ">%d<" % (lo + 1), 1)
        return mcq("Welk kommagetal hoort bij de pijl?" + pic, dz(v), [dz(F(lo * 100 + k, 100)), dz(v + F(1, 10)), "%d,%d" % (lo, 10 - k)],
                   "Tussen %d en %d zijn 10 stapjes van 0,1. De pijl staat %d stapjes na %d: <b>%s</b>." % (lo, lo + 1, k, lo, dz(v)))

    if lv == 6:
        sets = [("Tienden en honderdsten", [(waarde, 12), (lijn, 8)]), ("Vergelijken", [(vergelijk, 20)]), ("Optellen en aftrekken", [(opt, 20)]),
                ("Keer en gedeeld door 10 en 100", [(tien, 20)]), ("Rekenen met geld", [(geld, 20)])]
        T = ("Kommagetallen: tienden en honderdsten", "Kommagetallen", "Kommagetallen met tienden en honderdsten lezen, vergelijken, op de getallenlijn plaatsen, optellen en aftrekken.")
    else:
        sets = [("Plaatswaarde", [(waarde, 20)]), ("Afronden", [(afronden, 20)]), ("Optellen en aftrekken", [(opt, 20)]),
                ("Keer en gedeeld door 10, 100 en 1000", [(tien, 20)]), ("Vermenigvuldigen", [(maal, 20)])]
        T = ("Kommagetallen tot duizendsten", "Kommagetallen", "Kommagetallen tot duizendsten: plaatswaarde, afronden, optellen en aftrekken, keer en gedeeld door 10, 100 en 1000.") if lv == 7 else \
            ("Rekenen met kommagetallen", "Rekenen met kommagetallen", "Rekenen met kommagetallen: afronden, optellen, aftrekken, vermenigvuldigen en de komma verschuiven.")
    return unit("kommagetallen", "V", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. 100 oefenvragen met uitleg en antwoorden." % (lv, T[0].lower()),
                "Komma onder komma", "0,5 = 5 tienden = 50 honderdsten", sets,
                ["Na de komma komen tienden, dan honderdsten en dan duizendsten. 3,47 is 3 eenheden, 4 tienden en 7 honderdsten.",
                 "Bij optellen en aftrekken zet je de komma's onder elkaar. Ontbreekt er een cijfer, zet dan een 0.",
                 "Keer 10 schuift de komma één plaats naar rechts, gedeeld door 10 één plaats naar links."],
                [("2,5 + 1,25 = ?", ["2,50 + 1,25", "komma onder komma"], "3,75"),
                 ("0,6 of 0,45: welke is groter?", ["0,60 en 0,45", "60 honderdsten is meer dan 45 honderdsten"], "0,6")],
                [["0,45 is groter dan 0,6", "0,6 = 0,60 en dat is groter dan 0,45"],
                 ["2,5 + 1,25 = 3,30", "Komma onder komma: 2,50 + 1,25 = 3,75"],
                 ["3,4 × 10 = 3,40", "3,4 × 10 = 34: de komma schuift"]],
                [("Waar kom je kommagetallen tegen?", "Bij geld (€ 2,49), lengte (1,35 m), gewicht (0,5 kg) en tijden bij sport."),
                 ("Waarom zet je er nullen achter?", "Een 0 aan het eind na de komma verandert de waarde niet: 0,6 = 0,60. Zo kun je makkelijker vergelijken en rekenen.")])


# ============================================================ Procenten
def procenten(lv):
    PC = [10, 20, 25, 50, 75] if lv == 7 else [1, 5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80]

    def van():
        p = ch(PC)
        n = ch([20, 40, 60, 80, 100, 120, 200, 240, 300, 400, 500, 800])
        if n * p % 100:
            return None
        v = n * p // 100
        return mcq("Hoeveel is %d%% van %s?" % (p, num(n)), num(v), nums([n - v if n - v != v else v + 10, p, n // p if n // p != v else v * 2]),
                   "%d%% = %s. %s van %s = <b>%s</b>." % (p, ff(F(p, 100)), ff(F(p, 100)), num(n), num(v)))

    def breuk():
        p = ch([5, 10, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90])
        f = F(p, 100)
        if R.random() < 0.5:
            return mcq("Welke breuk is gelijk aan %d%%?" % p, ff(f), [fr(1, p) if p > 1 else fr(1, 2), fr(p, 10) if p < 10 else ff(F(p, 1000)), ff(F(100 - p, 100))],
                       "%d%% = %s = <b>%s</b>." % (p, fr(p, 100), ff(f)))
        return mcq("Hoeveel procent is %s?" % ff(f), "%d%%" % p, ["%d%%" % (100 - p), "%d%%" % (f.numerator * 10 if f.numerator * 10 != p else p + 5), "%d%%" % f.denominator if f.denominator != p else "%d%%" % (p * 2)],
                   "%s = %s = <b>%d%%</b>." % (ff(f), fr(p, 100), p))

    def deel():
        n = ch([20, 25, 40, 50, 200, 400])
        p = ch(PC)
        if n * p % 100:
            return None
        k = n * p // 100
        q = ("In een klas van %d kinderen fietsen er %d naar school. Hoeveel procent is dat?" % (n, k) if n <= 50 else
             "Van de %d leerlingen van een school fietsen er %d naar school. Hoeveel procent is dat?" % (n, k))
        return mcq(q, "%d%%" % p, ["%d%%" % k if k != p else "%d%%" % (p + 10), "%d%%" % (100 - p) if p != 50 else "25%", "%d%%" % (p * 2 if p * 2 <= 100 and p != 50 else p // 2)],
                   "%d van de %d = %s = <b>%d%%</b>." % (k, n, ff(F(k, n)), p))

    def korting():
        p = ch([10, 20, 25, 30, 40, 50] if lv == 8 else [10, 25, 50])
        pr = ri(2, 30) * 1000 if lv == 8 else ri(2, 20) * 400
        d = pr * p // 100
        if R.random() < 0.6 or lv == 7:
            return mcq("Een jas kost %s. Je krijgt %d%% korting. Wat betaal je?" % (eur(pr), p), eur(pr - d), [eur(d), eur(pr - p * 100), eur(pr + d)],
                       "Korting: %d%% van %s = %s. Je betaalt %s − %s = <b>%s</b>." % (p, eur(pr), eur(d), eur(pr), eur(d), eur(pr - d)))
        return mcq("Een fiets kost %s. De prijs gaat %d%% omhoog. Wat is de nieuwe prijs?" % (eur(pr), p), eur(pr + d), [eur(pr - d), eur(pr + p * 100), eur(d)],
                   "%d%% van %s = %s. Nieuwe prijs: %s + %s = <b>%s</b>." % (p, eur(pr), eur(d), eur(pr), eur(d), eur(pr + d)))

    def een():
        n = ch([300, 450, 600, 800, 1200, 1500, 2400])
        p = ch([1, 2, 3, 6, 12, 15, 35]) if lv == 8 else ch([10, 20, 30, 40, 60, 70, 90])
        if n * p % 100:
            return None
        v = n * p // 100
        return mcq("Bereken %d%% van %s. Tip: begin met 1%% of 10%%." % (p, num(n)), num(v), nums([v * 10, n // p if n // p != v else v + 1, v + n // 100]),
                   "%s van %s is %s. Dus %d%% = %d × %s = <b>%s</b>." % ("1%" if p % 10 else "10%", num(n), num(n // 100 if p % 10 else n // 10), p, p if p % 10 else p // 10, num(n // 100 if p % 10 else n // 10), num(v)))

    sets = [("Procenten en breuken", [(breuk, 20)]), ("Procent van een getal", [(van, 20)]), ("Hoeveel procent?", [(deel, 20)]),
            ("Handig rekenen met procenten", [(een, 20)]), ("Korting en prijzen", [(korting, 20)])]
    T = ("Procenten", "Procenten", "Procenten als deel van honderd, procent en breuk, procent van een getal en korting.") if lv == 7 else \
        ("Rekenen met procenten", "Rekenen met procenten", "Procenten berekenen via 1% en 10%, hoeveel procent iets is, korting en prijsverhoging.")
    return unit("procenten", "V", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. Procent van een getal, korting en procenten als breuk, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Procent betekent per honderd", "50% = de helft, 25% = een kwart, 10% = een tiende", sets,
                ["Procent betekent “van de honderd”. 30% is 30 van elke 100.",
                 "Handige procenten: 50% is de helft, 25% is een kwart, 10% is een tiende en 1% is een honderdste.",
                 "Andere procenten maak je met deze stappen: 15% = 10% + 5%."],
                [("15% van 80 = ?", ["10% van 80 = 8", "5% van 80 = 4", "8 + 4 = 12"], "12"),
                 ("Een spel kost € 40,00 met 25% korting. Wat betaal je?", ["25% van € 40,00 = € 10,00", "€ 40,00 − € 10,00"], "€ 30,00")],
                [["25% van 80 = 25", "25% is een kwart: 80 : 4 = 20"],
                 ["Bij korting het kortingsbedrag als prijs nemen", "Prijs min korting = wat je betaalt"],
                 ["10% van 450 = 4,5", "10% van 450 = 45 (delen door 10)"]],
                [("Waarom rekenen met 10% en 1%?", "Die zijn makkelijk: delen door 10 of door 100. Daarmee kun je elk ander percentage opbouwen."),
                 ("Waar zie je procenten?", "Bij korting in winkels, bij de batterij van een telefoon, bij weerberichten en bij uitslagen van onderzoeken.")])


# ============================================================ Verhoudingen
def verhoudingen(lv):
    def tabel():
        a, b = ri(2, 6), ri(3, 12)
        k = ri(2, 6)
        rows = "<table class='sn-table' style='width:auto'><tbody><tr><th>Pakken</th><td>%d</td><td>%d</td></tr><tr><th>Prijs (euro)</th><td>%d</td><td>?</td></tr></tbody></table>" % (a, a * k, a * b)
        v = a * b * k
        return mcq("Vul de verhoudingstabel aan." + rows, num(v), nums([a * b + a * k - a, a * b * k + a * b, a * b + k]),
                   "Het aantal pakken gaat keer %d, dus de prijs ook: %d × %d = <b>%s</b>." % (k, a * b, k, num(v)))

    def recept():
        p1 = ch([2, 4, 3])
        p2 = p1 * ch([2, 3, 4]) if R.random() < 0.6 else p1 * 3 // 2 if p1 % 2 == 0 else p1 * 2
        nm, amts = ch([("gram bloem", [100, 150, 200, 250, 300]), ("ml melk", [200, 250, 300, 400, 500]), ("eieren", [1, 2, 3]), ("gram suiker", [50, 75, 100, 150])])
        amt = ch(amts)
        if amt * p2 % p1:
            return None
        v = amt * p2 // p1
        return mcq("Voor pannenkoeken voor %d personen heb je %d %s nodig. Hoeveel heb je nodig voor %d personen?" % (p1, amt, nm, p2), num(v),
                   nums([amt + p2 - p1, amt * p2, v + amt]),
                   "%d personen is %s keer zoveel als %d. %d × %s = <b>%s</b>." % (p2, dz(F(p2, p1)), p1, amt, dz(F(p2, p1)), num(v)))

    def per():
        k = ri(3, 9)
        p = ri(2, 9) * 10 if R.random() < 0.5 else ri(12, 45)
        n = k * p
        q, un, wh = ch([("Een auto rijdt %s km in %d uur. Hoeveel km is dat per uur?", "km", "per uur"),
                        ("%s euro voor %d kaartjes. Hoeveel euro is dat per kaartje?", "euro", "per kaartje"),
                        ("Een kraan geeft %s liter water in %d minuten. Hoeveel liter is dat per minuut?", "liter", "per minuut")])
        return mcq(q % (num(n), k), "%s %s" % (num(p), un), ["%s %s" % (num(n - k), un), "%s %s" % (num(p * 2), un), "%s %s" % (num(n * k), un)],
                   "%s : %d = <b>%s %s</b> %s." % (num(n), k, num(p), un, wh))

    def schaal():
        s = ch([100, 1000, 10000, 25000, 50000, 100000] if lv == 8 else [100, 200, 500, 1000])
        c = ri(2, 12)
        cm = c * s
        if cm >= 100000:
            v, unitn = dz(F(cm, 100000)), "km"
        elif cm >= 100:
            v, unitn = dz(F(cm, 100)), "m"
        else:
            v, unitn = num(cm), "cm"
        wrong_u = "m" if unitn == "km" else "km" if unitn == "m" else "m"
        return mcq("Op een kaart met schaal 1 : %s is een weg %d cm lang. Hoe lang is de weg in het echt?" % (num(s), c), "%s %s" % (v, unitn),
                   ["%s %s" % (v, wrong_u), "%s cm" % num(c + s) if c + s < 1000 else "%s %s" % (num(c * 10), unitn), "%s %s" % (dz(F(cm, 1000)) if unitn == "km" else num(c), unitn)],
                   "%d cm × %s = %s cm = <b>%s %s</b>." % (c, num(s), num(cm), v, unitn))

    def vergelijk():
        a, b = ri(2, 5), ri(2, 5)
        if a == b:
            return None
        pa, pb = ri(2, 8) * a * 10, ri(2, 8) * b * 10
        if pa * b == pb * a:
            return None
        x, y = pa / a, pb / b
        good = "%d stuks voor %s" % (a, eur(pa)) if x < y else "%d stuks voor %s" % (b, eur(pb))
        bad = "%d stuks voor %s" % (b, eur(pb)) if x < y else "%d stuks voor %s" % (a, eur(pa))
        return mcq("Welke aanbieding is het voordeligst per stuk: %d stuks voor %s of %d stuks voor %s?" % (a, eur(pa), b, eur(pb)), good, [bad, "Ze zijn even voordelig", "Dat kun je niet uitrekenen"],
                   "Per stuk: %s en %s. Het goedkoopst per stuk is <b>%s</b>." % (eur(pa // a), eur(pb // b), good))

    sets = [("Verhoudingstabellen", [(tabel, 20)]), ("Recepten", [(recept, 20)]), ("Per stuk en per uur", [(per, 20)]),
            ("Wat is voordeliger?", [(vergelijk, 20)]), ("Schaal en kaart", [(schaal, 20)])]
    T = {6: ("Verhoudingen en verhoudingstabellen", "Verhoudingen"), 7: ("Verhoudingen in het dagelijks leven", "Verhoudingen"), 8: ("Verhoudingen en schaal", "Verhoudingen en schaal")}[lv]
    return unit("verhoudingen", "V", T[0], T[1], "Verhoudingen met de verhoudingstabel: recepten, prijs per stuk, snelheid, aanbiedingen vergelijken en schaal op een kaart.",
                "Gratis rekenwerkbladen groep %d: %s. Verhoudingstabellen, recepten, prijs per stuk en schaal, met antwoorden." % (lv, T[0].lower()),
                "Wat je boven doet, doe je ook onder", "Gebruik een verhoudingstabel", sets,
                ["In een verhoudingstabel horen de getallen boven en onder bij elkaar. Vermenigvuldig of deel je boven, dan doe je onder hetzelfde.",
                 "Wil je weten wat voordeliger is, reken dan uit wat één stuk kost.",
                 "Bij schaal 1 : 1000 is 1 cm op de kaart 1000 cm in het echt."],
                [("3 pakken kosten € 6,00. Wat kosten 9 pakken?", ["3 keer zoveel pakken", "€ 6,00 × 3"], "€ 18,00"),
                 ("Schaal 1 : 1000, 5 cm op de kaart. Hoe lang in het echt?", ["5 × 1000 = 5000 cm", "5000 cm = 50 m"], "50 m")],
                [["Voor 4 in plaats van 2 personen er 2 bij doen", "Twee keer zoveel personen: alles keer 2"],
                 ["5 cm op schaal 1 : 1000 is 5000 m", "5000 cm = 50 m"],
                 ["De grootste verpakking is altijd het voordeligst", "Reken de prijs per stuk uit"]],
                [("Wat is een verhoudingstabel?", "Een tabel met twee rijen waarin getallen die bij elkaar horen onder elkaar staan. Je mag elke kolom keer of gedeeld door hetzelfde getal doen."),
                 ("Wat betekent schaal 1 : 50.000?", "Eén centimeter op de kaart is 50.000 centimeter in het echt, dat is 500 meter.")])
