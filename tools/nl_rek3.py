# -*- coding: utf-8 -*-
"""Nederland / rekenen-wiskunde: geld, klokkijken, meten, omtrek en oppervlakte, vormen, tabellen en grafieken,
schatten en afronden, negatieve getallen."""
from fractions import Fraction as F
from nl_common import (num, dec, eur, u, mcq, NB, Kids, zij, Zij, haar, klok, klok_woord, hm, staaf, wrap, text, line, table,
                       INK, GREEN, FILL, RED, BLUE, GRAY)
import nl_rek as A
import nl_rek2 as B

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
dz = B.dz


# ============================================================ Geld
MUNT = [5, 10, 20, 50, 100, 200]
BILJET = [500, 1000, 2000, 5000]


def geld(lv):
    MAX = {3: 1000, 4: 2000, 5: 5000, 6: 10000}[lv]

    def tel():
        k = ri(3, 5)
        pool = [c for c in MUNT + BILJET if c <= MAX // 2] if lv > 3 else [100, 200, 500, 1000, 10, 20, 50]
        xs = sorted([ch(pool) for _ in range(k)], reverse=True)
        v = sum(xs)
        if v > MAX or len(set(xs)) < 2:
            return None
        lst = ", ".join(eur(x) if x >= 100 else "%d cent" % x for x in xs)
        return mcq("Hoeveel geld is dit samen? %s" % lst, eur(v), [eur(v - xs[-1]), eur(v + xs[-1]), eur(v + 100)],
                   "Tel van groot naar klein: <b>%s</b>." % eur(v))

    def terug():
        p = ri(2, MAX // 100 - 1) * 100 + (ch([0, 50]) if lv == 3 else ch([0, 25, 45, 75, 90, 99]) if lv <= 4 else ri(1, 99))
        if p >= MAX:
            return None
        pay = next(b for b in [500, 1000, 2000, 5000, 10000] if b > p)
        v = pay - p
        nm, g = K.next()
        return mcq("%s koopt iets van %s en betaalt met %s. Hoeveel krijgt %s terug?" % (nm, eur(p), eur(pay), zij(g)), eur(v),
                   [eur(v + 100), eur(v - 10) if v > 10 else eur(v + 10), eur(p)],
                   "%s − %s = <b>%s</b>. Tip: tel aan vanaf %s." % (eur(pay), eur(p), eur(v), eur(p)))

    def samen():
        a = ri(1, MAX // 300) * 100 + (ch([0, 50]) if lv == 3 else ri(0, 19) * 5)
        b = ri(1, MAX // 300) * 100 + (ch([0, 50]) if lv == 3 else ri(0, 19) * 5)
        it = ch([("een ijsje", "een flesje water"), ("een schrift", "een gum"), ("een boek", "een tas"), ("een broodje", "een appel")])
        return mcq("%s kost %s en %s kost %s. Hoeveel kost dat samen?" % (it[0].capitalize(), eur(a), it[1], eur(b)), eur(a + b),
                   [eur(a + b + 100), eur(abs(a - b)), eur(a + b - 10) if (a + b) % 100 else eur(a + b + 10)],
                   "%s + %s = <b>%s</b>." % (eur(a), eur(b), eur(a + b)))

    def munten():
        v = ch([c for c in [30, 70, 80, 120, 150, 160, 250, 300, 350, 450, 700, 800, 1500, 2500] if c <= MAX])
        opts = {30: ["20 cent + 10 cent"], 70: ["50 cent + 20 cent"], 80: ["50 cent + 20 cent + 10 cent"], 120: ["€ 1 + 20 cent"],
                150: ["€ 1 + 50 cent"], 160: ["€ 1 + 50 cent + 10 cent"], 250: ["€ 2 + 50 cent"], 300: ["€ 2 + € 1"], 350: ["€ 2 + € 1 + 50 cent"],
                450: ["€ 2 + € 2 + 50 cent"], 700: ["€ 5 + € 2"], 800: ["€ 5 + € 2 + € 1"], 1500: ["€ 10 + € 5"], 2500: ["€ 20 + € 5"]}
        good = opts[v][0].replace("€ ", "€" + NB)
        wrong = [o[0].replace("€ ", "€" + NB) for k, o in opts.items() if k != v]
        R.shuffle(wrong)
        return mcq("Welke munten en briefjes zijn samen %s?" % eur(v), good, wrong,
                   "%s = <b>%s</b>." % (good, eur(v)))

    def meer():
        n = ri(2, 6)
        p = ri(1, 9) * 50 if lv <= 4 else ri(12, 99) * 5
        v = n * p
        if v > MAX:
            return None
        it = ch(["stroopwafels", "kaartjes", "potloden", "krentenbollen"])
        return mcq("Eén pakje %s kost %s. Hoeveel kosten %d pakjes?" % (it, eur(p), n), eur(v), [eur(v + p), eur(p + n * 100), eur(v - p)],
                   "%d × %s = <b>%s</b>." % (n, eur(p), eur(v)))

    sets = [("Geld tellen", [(tel, 20)]), ("Munten en briefjes", [(munten, 10), (tel, 10)]), ("Samen betalen", [(samen, 20)]),
            ("Terug krijgen", [(terug, 20)]), ("Boodschappen", [(meer, 12), (samen, 4), (terug, 4)])]
    T = {3: ("Geld tot 10 euro", "Geld tot € 10"), 4: ("Geld tot 20 euro", "Geld tot € 20"), 5: ("Rekenen met geld", "Rekenen met geld"), 6: ("Rekenen met geld en centen", "Geld en centen")}[lv]
    return unit("geld", "M", T[0], T[1], "Munten en briefjes herkennen, bedragen tellen, betalen, terug krijgen en boodschappensommen met euro's en centen.",
                "Gratis rekenwerkbladen groep %d: %s. Geld tellen, betalen en terug krijgen, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Tel van groot naar klein", "Bij terug krijgen tel je aan tot het betaalde bedrag", sets,
                ["Een euro is 100 cent. Er zijn munten van 5, 10, 20 en 50 cent en van € 1 en € 2. Briefjes zijn er van € 5, € 10, € 20 en € 50.",
                 "Tel geld van groot naar klein: eerst de briefjes, dan de grote munten en dan de kleine.",
                 "Wisselgeld bereken je door aan te vullen: van de prijs tot het bedrag waarmee je betaalt."],
                [("Een boek kost € 7,50. Je betaalt met € 10. Hoeveel krijg je terug?", ["€ 7,50 + € 0,50 = € 8", "€ 8 + € 2 = € 10"], "€ 2,50"),
                 ("€ 2 + € 1 + 50 cent = ?", ["€ 3 en nog 50 cent"], "€ 3,50")],
                [["€ 1 + 50 cent = € 51", "€ 1 + 50 cent = € 1,50"],
                 ["€ 10 − € 7,50 = € 3,50", "Vul aan: € 7,50 → € 8 → € 10 = € 2,50"],
                 ["€ 2,05 schrijven als € 2,5", "Vijf cent is € 0,05: € 2,05"]],
                [("Waarom zijn er geen munten van 1 en 2 cent in de winkel?", "In Nederland worden bedragen bij contant betalen afgerond op 5 cent. Daarom gebruik je bijna nooit munten van 1 en 2 cent."),
                 ("Hoe oefen je dit thuis?", "Laat uw kind bij boodschappen uitrekenen wat iets samen kost en hoeveel u terugkrijgt.")])


# ============================================================ Klokkijken en tijd
def tijd(lv):
    MIN = {3: [0, 30], 4: [0, 15, 30, 45, 5, 10, 20, 25, 35, 40, 50, 55], 5: list(range(0, 60, 5)), 6: list(range(0, 60, 5))}[lv]
    if lv == 3:
        MIN = [0, 30, 15, 45]

    def lees():
        h, m = ri(1, 12), ch(MIN)
        good = klok_woord(h, m)
        wrong = {klok_woord(h, (m + 30) % 60), klok_woord(h % 12 + 1, m), klok_woord(h, (60 - m) % 60), klok_woord((h + 10) % 12 + 1, m)}
        wrong.discard(good)
        return mcq("Hoe laat is het?" + klok(h, m), good, sorted(wrong),
                   "De kleine wijzer wijst de uren, de grote de minuten: <b>%s</b>." % good)

    def digi():
        pm = R.random() < 0.5 and lv >= 5
        h, m = (ri(1, 10) if pm else ri(7, 11)), ch(MIN)
        H = h + 12 if pm else h
        good = hm(H, m)
        wrong = [hm(H, (m + 30) % 60), hm(h + 12 if not pm and h != 12 else h, m), hm(H % 24 + 1 if H < 23 else 1, m)]
        dag = ("'s middags" if H < 18 else "'s avonds") if pm else ("'s ochtends" if h >= 6 else "'s nachts")
        return mcq("Het is %s %s. Hoe schrijf je dat %s?" % (klok_woord(h, m), dag, "met 24 uur" if lv >= 5 else "digitaal"), good, wrong,
                   "%s %s = <b>%s</b>." % (klok_woord(h, m).capitalize(), dag, good))

    def later():
        h, m = ri(7, 17), ch(MIN)
        d = ch([15, 30, 45, 60, 90] if lv <= 4 else [20, 35, 45, 75, 90, 105, 130])
        t = h * 60 + m + d
        good = hm(t // 60, t % 60)
        return mcq("Het is %s. Hoe laat is het %d minuten later?" % (hm(h, m), d), good,
                   [hm((t + 60) // 60, t % 60), hm(h, (m + d) % 100) if (m + d) % 100 < 60 and (m + d) // 60 == 0 else hm(t // 60, (t + 10) % 60), hm((t - 30) // 60, (t - 30) % 60)],
                   "%s + %d minuten = <b>%s</b>." % (hm(h, m), d, good))

    def duur():
        h, m = ri(8, 16), ch(MIN)
        d = ch([30, 45, 60, 75, 90, 105, 120, 150] if lv >= 5 else [30, 60, 90, 15, 45])
        t = h * 60 + m + d
        good = ("%d uur en %d minuten" % (d // 60, d % 60) if d % 60 and d >= 60 else "%d uur" % (d // 60) if d % 60 == 0 else "%d minuten" % d).replace("1 uur en", "1 uur en")
        alt = ["%d minuten" % (d + 30), "%d uur en %d minuten" % (d // 60 + 1, d % 60) if d % 60 else "%d uur" % (d // 60 + 1), "%d minuten" % (d - 15)]
        it = ch(["De film", "De voetbaltraining", "De schoolreis", "Het concert", "De les"])
        return mcq("%s begint om %s en is om %s afgelopen. Hoe lang duurt het?" % (it, hm(h, m), hm(t // 60, t % 60)), good, alt,
                   "Tel van %s tot %s: <b>%s</b>." % (hm(h, m), hm(t // 60, t % 60), good))

    def maten():
        rows = [("Hoeveel minuten zitten er in een uur?", "60", ["100", "30", "24"]), ("Hoeveel uur zitten er in een dag?", "24", ["12", "60", "7"]),
                ("Hoeveel dagen heeft een week?", "7", ["5", "10", "12"]), ("Hoeveel maanden heeft een jaar?", "12", ["10", "52", "365"]),
                ("Hoeveel minuten is een kwartier?", "15", ["25", "4", "30"]), ("Hoeveel minuten is een half uur?", "30", ["50", "15", "20"]),
                ("Hoeveel seconden zitten er in een minuut?", "60", ["100", "30", "10"]), ("Hoeveel minuten is anderhalf uur?", "90", ["150", "80", "60"]),
                ("Hoeveel dagen heeft een jaar (geen schrikkeljaar)?", "365", ["360", "366", "52"]), ("Hoeveel weken heeft een jaar ongeveer?", "52", ["12", "48", "100"]),
                ("Hoeveel minuten zijn 3 kwartier?", "45", ["35", "30", "75"]), ("Hoeveel uur is 120 minuten?", "2", ["1,2", "12", "20"]),
                ("Hoeveel dagen zijn 3 weken?", "21", ["18", "24", "30"]), ("Hoeveel minuten zijn 2 uur?", "120", ["200", "100", "60"]),
                ("Welke maand komt na april?", "mei", ["juni", "maart", "juli"]), ("Welke maand komt vóór september?", "augustus", ["oktober", "juli", "juni"]),
                ("Welke dag komt na woensdag?", "donderdag", ["dinsdag", "vrijdag", "zaterdag"]), ("Welke dag komt vóór maandag?", "zondag", ["dinsdag", "zaterdag", "vrijdag"]),
                ("Hoeveel dagen heeft februari in een schrikkeljaar?", "29", ["28", "30", "31"]), ("Hoeveel dagen heeft de maand juli?", "31", ["30", "28", "29"]),
                ("Hoeveel seconden zijn 2 minuten?", "120", ["200", "60", "100"]), ("Hoeveel uur zijn 2 dagen?", "48", ["24", "36", "12"]),
                ("Welke maand komt na december?", "januari", ["november", "februari", "maart"]), ("Welke dag komt na vrijdag?", "zaterdag", ["donderdag", "zondag", "maandag"]),
                ("Hoeveel dagen heeft de maand april?", "30", ["31", "28", "29"]), ("Hoeveel dagen zijn 2 weken?", "14", ["12", "20", "10"]),
                ("Welke dag komt twee dagen na maandag?", "woensdag", ["dinsdag", "donderdag", "zondag"]), ("Hoeveel minuten zijn 4 kwartier?", "60", ["40", "45", "100"]),
                ("Welke maand komt vóór juni?", "mei", ["juli", "april", "maart"]), ("In welke maand begint de zomer?", "juni", ["april", "augustus", "mei"]),
                ("Hoeveel dagen zijn er in een weekend?", "2", ["3", "5", "1"]), ("Hoeveel uur is een halve dag?", "12", ["6", "24", "10"]),
                ("Hoeveel maanden zijn een half jaar?", "6", ["5", "4", "12"]), ("Welke dag komt vóór donderdag?", "woensdag", ["vrijdag", "dinsdag", "zaterdag"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Het antwoord is <b>%s</b>." % a)

    if lv == 3:
        sets = [("Hele uren", [(lambda: (lambda h: mcq("Hoe laat is het?" + klok(h, 0), klok_woord(h, 0), [klok_woord(h % 12 + 1, 0), klok_woord((h + 5) % 12 + 1, 0), "half " + A.cap(klok_woord(h, 0)).split()[0].lower()], "De grote wijzer staat op de 12: <b>%s</b>." % klok_woord(h, 0)))(ri(1, 12)), 12), (digi, 8)]),
                ("Halve uren en kwartieren", [(lees, 20)]), ("Digitale tijd", [(digi, 12), (lees, 8)]), ("Dag, week en maand", [(maten, 20)]), ("Hoe lang duurt het?", [(later, 12), (duur, 8)])]
    else:
        sets = [("Klokkijken", [(lees, 20)]), ("Digitale tijd", [(digi, 20)]), ("Tijd later", [(later, 20)]),
                ("Hoe lang duurt het?", [(duur, 20)]), ("Tijdmaten", [(maten, 20)])]
    T = {3: ("Klokkijken: hele en halve uren", "Klokkijken"), 4: ("Klokkijken op vijf minuten", "Klokkijken"),
         5: ("Klok en tijd: 24 uur en tijdsduur", "Klok en tijd"), 6: ("Rekenen met tijd", "Rekenen met tijd")}[lv]
    return unit("klokkijken" if lv <= 4 else "tijd", "M", T[0], T[1],
                "Klokkijken op de analoge en digitale klok, tijdsduur berekenen en tijdmaten (seconde, minuut, uur, dag, week, maand, jaar).",
                "Gratis rekenwerkbladen groep %d: %s. Analoge en digitale klok, tijd later en tijdsduur, met antwoorden." % (lv, T[0].lower()),
                "Half vier is 3.30 uur", "De kleine wijzer wijst de uren, de grote de minuten", sets,
                ["De kleine wijzer wijst het uur aan, de grote wijzer de minuten. Staat de grote wijzer op de 6, dan is het half: half vier is 3.30 uur.",
                 "Na half tel je naar het volgende uur: 3.40 uur is “tien over half vier”.",
                 "Op een digitale klok tel je na 12 uur 's middags door: 3 uur 's middags is 15.00 uur."],
                [("Hoe zeg je 3.25 uur?", ["25 minuten na drie", "5 minuten voor half vier"], "vijf voor half vier"),
                 ("De les duurt van 9.15 uur tot 10.45 uur. Hoe lang is dat?", ["9.15 → 10.15 is 1 uur", "10.15 → 10.45 is 30 minuten"], "1 uur en 30 minuten")],
                [["Half vier = 4.30 uur", "Half vier = 3.30 uur: een half uur vóór vier"],
                 ["Een uur heeft 100 minuten", "Een uur heeft 60 minuten"],
                 ["15.00 uur = 5 uur", "15.00 uur = 3 uur 's middags"]],
                [("Waarom is half vier 3.30 uur?", "In het Nederlands zeg je hoe ver je bent op weg naar het volgende uur: half vier is halverwege naar vier uur."),
                 ("Wanneer leert mijn kind de 24-uursklok?", "Meestal in groep 5 of 6, als kinderen de analoge klok goed kunnen lezen.")])


# ============================================================ Meten
LEN = {"km": 100000, "m": 100, "dm": 10, "cm": 1, "mm": F(1, 10)}
GEW = {"kg": 1000, "g": 1}
INH = {"l": 1000, "dl": 100, "cl": 10, "ml": 1}


def meten(lv):
    def om(sys, pairs, mx=None):
        a, b = ch(pairs)
        f = F(sys[a]) / F(sys[b])
        if f > 1:
            n = ri(2, 19) if lv <= 5 else ch([ri(2, 19), F(ri(11, 99), 10)])
            v = n * f
        else:
            v = ri(2, 19) * (1 if lv <= 5 else ch([1, 1, 10]))
            n = v / f
        sh = (lambda x: num(x) if F(x).denominator == 1 else dz(x))
        good = "%s %s" % (sh(v), b)
        wrong = ["%s %s" % (sh(v * 10), b), "%s %s" % (sh(v / 10), b) if F(v / 10).denominator in (1, 10, 100) else "%s %s" % (sh(v * 100), b), "%s %s" % (sh(n), b)]
        if good in wrong:
            return None
        return mcq("%s %s = … %s" % (sh(n), a, b), good, wrong,
                   "1 %s = %s %s. Dus %s %s = <b>%s</b>." % (a, sh(f) if f >= 1 else dz(f), b, sh(n), a, good))

    def lengte():
        if lv == 3:
            return om(LEN, [("m", "cm"), ("cm", "m")])
        if lv == 4:
            return om(LEN, [("m", "cm"), ("cm", "mm"), ("km", "m")])
        return om(LEN, [("m", "cm"), ("cm", "mm"), ("km", "m"), ("m", "dm"), ("dm", "cm"), ("m", "mm"), ("cm", "m"), ("mm", "cm"), ("m", "km")])

    def gewicht():
        return om(GEW, [("kg", "g")] if lv <= 5 else [("kg", "g"), ("g", "kg")])

    def inhoud():
        if lv <= 4:
            return om(INH, [("l", "dl"), ("l", "ml")])
        return om(INH, [("l", "dl"), ("l", "cl"), ("l", "ml"), ("dl", "ml"), ("cl", "ml"), ("ml", "l"), ("dl", "l")])

    def kies():
        rows = [("Hoe lang is een potlood ongeveer?", "15 cm", ["15 m", "15 mm", "15 km"]), ("Hoe hoog is een deur ongeveer?", "2 m", ["2 cm", "20 m", "2 km"]),
                ("Hoe zwaar is een appel ongeveer?", "150 g", ["150 kg", "15 kg", "1,5 g"]), ("Hoeveel past er in een emmer?", "10 l", ["10 ml", "100 l", "1 ml"]),
                ("Hoe ver fiets je in een uur ongeveer?", "15 km", ["15 m", "150 km", "15 cm"]), ("Hoe zwaar is een volwassene ongeveer?", "75 kg", ["75 g", "750 kg", "7,5 kg"]),
                ("Hoeveel drinken past er in een glas?", "200 ml", ["200 l", "2 ml", "20 l"]), ("Hoe dik is een euromunt ongeveer?", "2 mm", ["2 cm", "2 m", "20 cm"]),
                ("Hoe lang is een voetbalveld ongeveer?", "100 m", ["100 cm", "10 km", "10 m"]), ("Hoe zwaar is een pak melk?", "1 kg", ["1 g", "10 kg", "100 g"]),
                ("Hoe lang is een klaslokaal ongeveer?", "8 m", ["8 cm", "80 m", "8 km"]), ("Hoeveel past er in een theelepel?", "5 ml", ["5 l", "50 l", "500 ml"]),
                ("Hoe hoog is de Domtoren in Utrecht ongeveer?", "112 m", ["112 cm", "11 km", "1120 m"]), ("Hoe zwaar is een fiets ongeveer?", "15 kg", ["15 g", "150 kg", "1,5 kg"]),
                ("Hoeveel water past er in een badkuip ongeveer?", "150 l", ["150 ml", "15 ml", "1500 l"]), ("Hoe breed is je duim ongeveer?", "2 cm", ["2 m", "2 mm", "20 cm"]),
                ("Hoe zwaar is een paperclip ongeveer?", "1 g", ["1 kg", "100 g", "10 kg"]), ("Hoe lang is de Afsluitdijk ongeveer?", "32 km", ["32 m", "320 km", "3,2 m"]),
                ("Hoe lang is een liniaal op school meestal?", "30 cm", ["30 m", "30 mm", "3 m"]), ("Hoeveel past er in een flesje water?", "500 ml", ["500 l", "5 ml", "50 l"]),
                ("Hoe zwaar is een boek ongeveer?", "500 g", ["500 kg", "5 g", "50 kg"]), ("Hoe lang is een mier ongeveer?", "5 mm", ["5 cm", "5 m", "50 cm"]),
                ("Hoeveel past er in een pak melk?", "1 l", ["1 ml", "10 l", "100 l"]), ("Hoe hoog is een kind van 8 jaar ongeveer?", "130 cm", ["130 m", "13 cm", "130 mm"]),
                ("Hoe zwaar is een hond ongeveer?", "20 kg", ["20 g", "200 kg", "2 g"]), ("Hoe ver loop je in 10 minuten ongeveer?", "800 m", ["800 km", "80 cm", "8 km"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Het antwoord is ongeveer <b>%s</b>." % a)

    def vergelijk():
        sysn, sysd = ch([("lengte", LEN), ("gewicht", GEW), ("inhoud", INH)])
        units = [x for x in sysd if lv > 4 or x not in ("dm", "cl", "dl", "mm")]
        a, b = R.sample(units, 2)
        na = ri(1, 9) * (10 if sysd[a] < sysd[b] else 1)
        nb = ri(1, 9) * (10 if sysd[b] < sysd[a] else 1)
        va, vb = na * F(sysd[a]), nb * F(sysd[b])
        if va == vb:
            return None
        g = "%d %s" % (na, a) if va > vb else "%d %s" % (nb, b)
        s = "%d %s" % (nb, b) if va > vb else "%d %s" % (na, a)
        return mcq("Wat is meer: %d %s of %d %s?" % (na, a, nb, b), g, [s, "Ze zijn even veel", "Dat kun je niet vergelijken"],
                   "Maak de eenheden gelijk. Dan zie je dat <b>%s</b> meer is." % g)

    def rekenen():
        k = ri(0, 2)
        if k == 0:
            a, b = ri(1, 4), ri(10, 90)
            c = ri(20, 80)
            t = a * 100 + b - c
            if t <= 100 or t % 100 == 0 or c == b:
                return None
            return mcq("Een plank is %d m %d cm lang. Er gaat %d cm af. Hoe lang is de plank nu?" % (a, b, c), "%d m %d cm" % (t // 100, t % 100),
                       ["%d m %d cm" % ((t + 2 * c) // 100, (t + 2 * c) % 100) if (t + 2 * c) % 100 else "%d m" % ((t + 2 * c) // 100), "%d m %d cm" % (a, abs(b - c)), "%d cm" % (t - 100)],
                       "%d m %d cm = %d cm. %d − %d = %d cm = <b>%d m %d cm</b>." % (a, b, a * 100 + b, a * 100 + b, c, t, t // 100, t % 100))
        if k == 1:
            g = ch([250, 500, 750, 200])
            n = ri(2, 8)
            v = F(g * n, 1000)
            return mcq("Een pak boter weegt %d g. Hoeveel kilogram wegen %d pakken?" % (g, n), "%s kg" % dz(v), ["%s kg" % num(g * n), "%s kg" % dz(v * 10), "%s kg" % dz(v + F(1, 2))],
                       "%d × %d g = %s g = <b>%s kg</b>." % (n, g, num(g * n), dz(v)))
        l = ch([1, 2, 3])
        gl = ch([200, 250])
        if l * 1000 % gl:
            return None
        v = l * 1000 // gl
        return mcq("Hoeveel glazen van %d ml kun je vullen met %d liter limonade?" % (gl, l), num(v), nums([l * 10, v * 2, v - 1]),
                   "%d l = %s ml. %s : %d = <b>%d glazen</b>." % (l, num(l * 1000), num(l * 1000), gl, v))

    sets = [("Lengte", [(lengte, 20)]), ("Gewicht en inhoud", [(gewicht, 10), (inhoud, 10)]), ("Wat past erbij?", [(kies, 20)]),
            ("Vergelijken", [(vergelijk, 20)]), ("Verhaaltjessommen", [(rekenen, 20)])]
    if lv == 3:
        sets = [("Centimeter en meter", [(lengte, 14), (vergelijk, 6)]), ("Wat past erbij?", [(kies, 20)]), ("Vergelijken", [(vergelijk, 20)]),
                ("Liter en kilo", [(gewicht, 10), (inhoud, 10)]), ("Meten in verhalen", [(rekenen, 14), (lengte, 6)])]
    T = {3: ("Meten: centimeter, meter, liter en kilo", "Meten"), 4: ("Meten: lengte, gewicht en inhoud", "Meten"),
         5: ("Maten omrekenen", "Maten omrekenen"), 6: ("Het metriek stelsel", "Metriek stelsel"),
         7: ("Maten omrekenen met kommagetallen", "Maten omrekenen"), 8: ("Lengte, gewicht en inhoud omrekenen", "Maten omrekenen")}[lv]
    return unit("meten" if lv <= 4 else "maten-omrekenen", "M", T[0], T[1],
                "Lengte (mm, cm, dm, m, km), gewicht (g, kg) en inhoud (ml, cl, dl, l): schatten, vergelijken, omrekenen en verhaaltjessommen.",
                "Gratis rekenwerkbladen groep %d: %s. Lengte, gewicht en inhoud omrekenen en schatten, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Elke stap in het metriek stelsel is × 10", "km hm dam m dm cm mm", sets,
                ["Bij lengte is elke stap keer of gedeeld door 10: 1 m = 10 dm = 100 cm = 1000 mm, en 1 km = 1000 m.",
                 "Bij gewicht is 1 kg = 1000 g. Bij inhoud is 1 l = 10 dl = 100 cl = 1000 ml.",
                 "Ga je naar een kleinere eenheid, dan wordt het getal groter."],
                [("3,5 m = … cm", ["1 m = 100 cm", "3,5 × 100 = 350"], "350 cm"),
                 ("2500 g = … kg", ["1000 g = 1 kg", "2500 : 1000 = 2,5"], "2,5 kg")],
                [["3 m = 30 cm", "3 m = 300 cm (1 m = 100 cm)"],
                 ["1 l = 100 ml", "1 l = 1000 ml"],
                 ["2500 g = 25 kg", "2500 g = 2,5 kg"]],
                [("Hoe onthoud je het metriek stelsel?", "Met het trapje km – hm – dam – m – dm – cm – mm. Elke trede naar beneden is keer 10, naar boven gedeeld door 10."),
                 ("Waarom eerst schatten?", "Als je weet hoe lang een meter ongeveer is, zie je meteen dat een potlood geen 15 meter lang is.")])


# ============================================================ Omtrek en oppervlakte
def oppervlakte(lv):
    def rect_svg(w, h, lab=True):
        s = 22
        W, H = w * s, h * s
        g = "".join(line(10 + i * s, 10, 10 + i * s, 10 + H, GRAY, 0.6) for i in range(1, w)) + "".join(line(10, 10 + j * s, 10 + W, 10 + j * s, GRAY, 0.6) for j in range(1, h))
        r = "<rect x='10' y='10' width='%d' height='%d' fill='none' stroke='%s' stroke-width='2'/>" % (W, H, GREEN)
        return wrap(W + 20, H + 20, g + r, "rechthoek van %d bij %d hokjes" % (w, h))

    def hokjes():
        w, h = ri(2, 9), ri(2, 6)
        if R.random() < 0.5:
            return mcq("Hoeveel hokjes is de oppervlakte?" + rect_svg(w, h), num(w * h), nums([2 * (w + h), w + h, w * h + w]),
                       "%d rijen van %d hokjes: %d × %d = <b>%d</b>." % (h, w, h, w, w * h))
        return mcq("Hoeveel hokjeszijden is de omtrek?" + rect_svg(w, h), num(2 * (w + h)), nums([w * h, w + h, 2 * w + h]),
                   "Om de figuur heen: %d + %d + %d + %d = <b>%d</b>." % (w, h, w, h, 2 * (w + h)))

    def rechthoek():
        w, h = ri(3, 25), ri(2, 15)
        if h > w:
            w, h = h, w
        un = ch(["cm", "m"])
        if R.random() < 0.5:
            return mcq("Een rechthoek is %d %s lang en %d %s breed. Wat is de oppervlakte?" % (w, un, h, un), "%s %s²" % (num(w * h), un),
                       ["%s %s²" % (num(2 * (w + h)), un), "%s %s" % (num(w * h), un), "%s %s²" % (num(w + h), un)],
                       "Lengte × breedte = %d × %d = <b>%s %s²</b>." % (w, h, num(w * h), un))
        return mcq("Een rechthoek is %d %s lang en %d %s breed. Wat is de omtrek?" % (w, un, h, un), "%s %s" % (num(2 * (w + h)), un),
                   ["%s %s" % (num(w * h), un), "%s %s" % (num(w + h), un), "%s %s²" % (num(2 * (w + h)), un)],
                   "%d + %d + %d + %d = <b>%s %s</b>." % (w, h, w, h, num(2 * (w + h)), un))

    def terug():
        w, h = ri(3, 15), ri(2, 12)
        if R.random() < 0.5:
            return mcq("Een rechthoek heeft een oppervlakte van %d m². Hij is %d m lang. Hoe breed is hij?" % (w * h, w), "%d m" % h, ["%d m" % (w * h - w), "%d m" % (h + 1), "%d m" % (w * h // 2)],
                       "%d : %d = <b>%d m</b>." % (w * h, w, h))
        return mcq("Een vierkant heeft een omtrek van %d cm. Hoe lang is één zijde?" % (4 * w), "%d cm" % w, ["%d cm" % (2 * w), "%d cm" % (4 * w - 4), "%d cm" % (w * w)],
                   "Een vierkant heeft 4 gelijke zijden: %d : 4 = <b>%d cm</b>." % (4 * w, w))

    def driehoek():
        b, h = ri(2, 12) * 2, ri(2, 12)
        if R.random() < 0.6:
            return mcq("Een driehoek heeft een basis van %d cm en een hoogte van %d cm. Wat is de oppervlakte?" % (b, h), "%s cm²" % num(b * h // 2), ["%s cm²" % num(b * h), "%s cm²" % num(b + h), "%s cm²" % num(b * h // 4)],
                       "Basis × hoogte : 2 = %d × %d : 2 = <b>%s cm²</b>." % (b, h, num(b * h // 2)))
        return mcq("Een parallellogram heeft een basis van %d cm en een hoogte van %d cm. Wat is de oppervlakte?" % (b, h), "%s cm²" % num(b * h), ["%s cm²" % num(b * h // 2), "%s cm²" % num(2 * (b + h)), "%s cm²" % num(b * h + h)],
                   "Basis × hoogte = <b>%s cm²</b>." % num(b * h))

    def samengesteld():
        a, b, c, d = ri(6, 14), ri(5, 10), ri(2, 5), ri(2, 4)
        if c >= a or d >= b:
            return None
        v = a * b - c * d
        return mcq("Uit een rechthoek van %d m bij %d m wordt een hoek van %d m bij %d m gehaald. Hoe groot is de oppervlakte die overblijft?" % (a, b, c, d), "%s m²" % num(v),
                   ["%s m²" % num(a * b), "%s m²" % num(a * b + c * d), "%s m²" % num((a - c) * (b - d))],
                   "%d × %d − %d × %d = %d − %d = <b>%s m²</b>." % (a, b, c, d, a * b, c * d, num(v)))

    def inhoud():
        l, w, h = ri(2, 12), ri(2, 8), ri(2, 6)
        if R.random() < 0.6:
            return mcq("Een doos is %d cm lang, %d cm breed en %d cm hoog. Wat is de inhoud?" % (l, w, h), "%s cm³" % num(l * w * h), ["%s cm³" % num(l * w + h), "%s cm²" % num(l * w * h), "%s cm³" % num(2 * (l * w + l * h + w * h))],
                       "Lengte × breedte × hoogte = %d × %d × %d = <b>%s cm³</b>." % (l, w, h, num(l * w * h)))
        v = l * w * h
        return mcq("Een aquarium is %d dm lang, %d dm breed en %d dm hoog. Hoeveel liter water past erin?" % (l, w, h), "%s liter" % num(v), ["%s liter" % num(v * 10), "%s liter" % num(v * 1000), "%s liter" % num(l + w + h)],
                   "%d × %d × %d = %s dm³ en 1 dm³ = 1 liter: <b>%s liter</b>." % (l, w, h, num(v), num(v)))

    def eenheid():
        rows = [("1 m² = … dm²", "100 dm²", ["10 dm²", "1000 dm²", "1 dm²"]), ("1 dm² = … cm²", "100 cm²", ["10 cm²", "1000 cm²", "1 cm²"]),
                ("1 m² = … cm²", "10.000 cm²", ["100 cm²", "1000 cm²", "1.000.000 cm²"]), ("1 dm³ = … liter", "1 liter", ["10 liter", "100 liter", "1000 liter"]),
                ("1 m³ = … dm³", "1000 dm³", ["100 dm³", "10 dm³", "10.000 dm³"]), ("1 cm³ = … ml", "1 ml", ["10 ml", "100 ml", "1000 ml"]),
                ("1 ha = … m²", "10.000 m²", ["100 m²", "1000 m²", "1.000.000 m²"]), ("1 are = … m²", "100 m²", ["10 m²", "1000 m²", "10.000 m²"]),
                ("1 m³ = … liter", "1000 liter", ["100 liter", "10 liter", "10.000 liter"]), ("1 km² = … ha", "100 ha", ["10 ha", "1000 ha", "10.000 ha"]),
                ("3 m² = … dm²", "300 dm²", ["30 dm²", "3000 dm²", "3 dm²"]), ("5 dm² = … cm²", "500 cm²", ["50 cm²", "5000 cm²", "5 cm²"]),
                ("2 m³ = … dm³", "2000 dm³", ["200 dm³", "20 dm³", "20.000 dm³"]), ("4 dm³ = … liter", "4 liter", ["40 liter", "400 liter", "0,4 liter"]),
                ("250 cm³ = … ml", "250 ml", ["25 ml", "2500 ml", "2,5 ml"]), ("1,5 m³ = … liter", "1500 liter", ["150 liter", "15 liter", "15.000 liter"]),
                ("2 ha = … m²", "20.000 m²", ["2000 m²", "200 m²", "200.000 m²"]), ("700 dm² = … m²", "7 m²", ["70 m²", "0,7 m²", "700 m²"]),
                ("3000 dm³ = … m³", "3 m³", ["30 m³", "300 m³", "0,3 m³"]), ("600 cm² = … dm²", "6 dm²", ["60 dm²", "0,6 dm²", "600 dm²"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Bij oppervlakte is elke stap × 100, bij inhoud × 1000: <b>%s</b>." % a)

    if lv == 5:
        sets = [("Hokjes tellen", [(hokjes, 20)]), ("Oppervlakte van een rechthoek", [(rechthoek, 20)]), ("Omtrek", [(rechthoek, 10), (hokjes, 10)]),
                ("Terugrekenen", [(terug, 20)]), ("Gemengd", [(rechthoek, 10), (terug, 10)])]
        T = ("Omtrek en oppervlakte", "Omtrek en oppervlakte")
    elif lv == 6:
        sets = [("Omtrek en oppervlakte", [(rechthoek, 20)]), ("Terugrekenen", [(terug, 20)]), ("Samengestelde figuren", [(samengesteld, 20)]),
                ("Hokjes en figuren", [(hokjes, 12), (rechthoek, 8)]), ("Gemengd", [(samengesteld, 10), (terug, 10)])]
        T = ("Omtrek en oppervlakte van figuren", "Omtrek en oppervlakte")
    elif lv == 7:
        sets = [("Rechthoeken", [(rechthoek, 20)]), ("Driehoek en parallellogram", [(driehoek, 20)]), ("Samengestelde figuren", [(samengesteld, 20)]),
                ("Oppervlaktematen", [(eenheid, 20)]), ("Inhoud", [(inhoud, 20)])]
        T = ("Oppervlakte en inhoud", "Oppervlakte en inhoud")
    else:
        sets = [("Oppervlakte", [(driehoek, 10), (rechthoek, 10)]), ("Samengestelde figuren", [(samengesteld, 20)]), ("Oppervlakte- en inhoudsmaten", [(eenheid, 20)]),
                ("Inhoud van een balk", [(inhoud, 20)]), ("Terugrekenen", [(terug, 20)])]
        T = ("Oppervlakte, inhoud en maten", "Oppervlakte en inhoud")
    return unit("omtrek-en-oppervlakte" if lv <= 6 else "oppervlakte-en-inhoud", "M", T[0], T[1],
                "Omtrek en oppervlakte van rechthoeken, vierkanten, driehoeken en samengestelde figuren; inhoud van een balk; m², cm², m³, dm³ en liter.",
                "Gratis rekenwerkbladen groep %d: %s. Rechthoeken, samengestelde figuren en maten, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Omtrek is eromheen, oppervlakte erbinnen", "Oppervlakte = lengte × breedte", sets,
                ["De omtrek is de lengte van de rand: je telt alle zijden op. De oppervlakte is hoeveel ruimte de figuur binnen de rand inneemt.",
                 "Oppervlakte van een rechthoek: lengte × breedte, in cm² of m². Een driehoek is de helft van een rechthoek: basis × hoogte : 2.",
                 "Inhoud van een balk: lengte × breedte × hoogte, in cm³ of dm³. 1 dm³ = 1 liter."],
                [("Rechthoek 8 m bij 5 m. Omtrek en oppervlakte?", ["Omtrek: 8 + 5 + 8 + 5 = 26 m", "Oppervlakte: 8 × 5 = 40 m²"], "26 m en 40 m²"),
                 ("Doos van 10 cm bij 5 cm bij 4 cm. Inhoud?", ["10 × 5 = 50", "50 × 4 = 200"], "200 cm³")],
                [["Omtrek 8 bij 5 = 40", "Omtrek = 8 + 5 + 8 + 5 = 26"],
                 ["Oppervlakte in cm in plaats van cm²", "Oppervlakte heeft vierkante eenheden: cm²"],
                 ["1 m² = 100 cm²", "1 m² = 100 × 100 = 10.000 cm²"]],
                [("Wat is het verschil tussen omtrek en oppervlakte?", "De omtrek is een lengte (cm, m): hoe lang het hek om een tuin is. De oppervlakte is een vlak (cm², m²): hoeveel gras er in de tuin ligt."),
                 ("Hoe reken je een samengestelde figuur uit?", "Verdeel de figuur in rechthoeken, of reken een grote rechthoek uit en haal het stuk dat ontbreekt eraf.")])


# ============================================================ Vormen en figuren
def vormen(lv):
    if lv == 3:
        rows = [("driehoek", "3 hoeken"), ("vierkant", "4 gelijke zijden"), ("rechthoek", "4 rechte hoeken, 2 lange en 2 korte zijden"), ("cirkel", "rond en plat, geen hoeken"),
                ("vijfhoek", "5 hoeken"), ("zeshoek", "6 hoeken"), ("achthoek", "8 hoeken"), ("ovaal", "plat en rond, maar langwerpig"), ("bol", "rond als een bal"),
                ("kubus", "6 vierkante vlakken"), ("balk", "6 rechthoekige vlakken, zoals een schoenendoos"), ("cilinder", "rond als een blik"),
                ("kegel", "rond onderaan met een punt bovenaan"), ("piramide", "vierkant onderaan met een punt bovenaan")]
    else:
        rows = [("rechte hoek", "precies 90 graden"), ("scherpe hoek", "kleiner dan 90 graden"), ("stompe hoek", "groter dan 90 graden"), ("gestrekte hoek", "precies 180 graden"),
                ("evenwijdige lijnen", "lijnen die elkaar nooit snijden"), ("loodrechte lijnen", "lijnen die een rechte hoek maken"), ("ruit", "4 gelijke zijden, schuine hoeken"),
                ("parallellogram", "2 paar evenwijdige zijden"), ("trapezium", "precies 1 paar evenwijdige zijden"), ("gelijkzijdige driehoek", "3 gelijke zijden"),
                ("gelijkbenige driehoek", "2 gelijke zijden"), ("kubus", "6 vierkante vlakken, 8 hoekpunten, 12 ribben"), ("balk", "6 rechthoekige vlakken"),
                ("symmetrieas", "lijn waarover een figuur precies spiegelt"), ("diagonaal", "lijn van hoekpunt naar tegenoverliggend hoekpunt"),
                ("vierkant", "4 gelijke zijden en 4 rechte hoeken"), ("cirkel", "alle punten even ver van het middelpunt"), ("straal", "lijn van het middelpunt naar de rand van een cirkel"),
                ("middellijn", "lijn door het middelpunt van rand tot rand"), ("rechthoekige driehoek", "een driehoek met één rechte hoek")]

    def naar():
        k, v = ch(rows)
        wrong = [x for x, _ in rows if x != k]
        R.shuffle(wrong)
        return mcq("Welke vorm of welk begrip past hierbij: <b>%s</b>?" % v, k, wrong, "<b>%s</b>: %s." % (k.capitalize(), v))

    def van():
        k, v = ch(rows)
        wrong = [y for x, y in rows if x != k]
        R.shuffle(wrong)
        return mcq("Wat hoort bij een <b>%s</b>?" % k if lv == 3 else "Wat past bij <b>%s</b>?" % k, v, wrong, "%s: <b>%s</b>." % (k.capitalize(), v))

    def tel():
        fig = ch([("driehoek", 3, 3), ("vierkant", 4, 4), ("rechthoek", 4, 4), ("vijfhoek", 5, 5), ("zeshoek", 6, 6), ("achthoek", 8, 8)] if lv == 3 else
                 [("kubus", "ribben", 12), ("kubus", "hoekpunten", 8), ("kubus", "vlakken", 6), ("balk", "ribben", 12), ("piramide met een vierkant grondvlak", "vlakken", 5),
                  ("piramide met een vierkant grondvlak", "hoekpunten", 5), ("driehoekig prisma", "vlakken", 5), ("driehoekig prisma", "ribben", 9), ("cilinder", "vlakken", 3), ("achthoek", "zijden", 8)])
        if lv == 3:
            n, a, b = fig
            k = ch(["hoeken", "zijden"])
            return mcq("Hoeveel %s heeft een %s?" % (k, n), str(a), [str(a + 1), str(a - 1), str(a * 2)], "Een %s heeft <b>%d %s</b>." % (n, a, k))
        n, k, a = fig
        return mcq("Hoeveel %s heeft een %s?" % (k, n), str(a), [str(a + 2), str(a - 2) if a > 2 else str(a + 4), str(a + 4)], "Een %s heeft <b>%d %s</b>." % (n, a, k))

    def hoek():
        g = ch([x for x in range(10, 181, 5) if x != 0])
        good = "een rechte hoek" if g == 90 else "een gestrekte hoek" if g == 180 else "een scherpe hoek" if g < 90 else "een stompe hoek"
        return mcq("Een hoek is %d graden. Wat voor hoek is dat?" % g, good, [x for x in ["een scherpe hoek", "een rechte hoek", "een stompe hoek", "een gestrekte hoek"] if x != good],
                   "Kleiner dan 90° is scherp, 90° is recht, tussen 90° en 180° is stomp, 180° is gestrekt: <b>%s</b>." % good)

    FL = ["driehoek", "vierkant", "rechthoek", "cirkel", "vijfhoek", "zeshoek", "achthoek", "ovaal"]
    RU = ["bol", "kubus", "balk", "cilinder", "kegel", "piramide"]
    HK = {"driehoek": 3, "vierkant": 4, "rechthoek": 4, "vijfhoek": 5, "zeshoek": 6, "achthoek": 8, "cirkel": 0, "ovaal": 0}

    def soort():
        if lv == 3:
            if R.random() < 0.5:
                good = ch(RU)
                ws = R.sample(FL, 3)
                xs = [good] + ws
                R.shuffle(xs)
                return mcq("Welke is een ruimtelijke figuur: %s?" % (", ".join(xs[:3]) + " of " + xs[3]), good, ws, "Een %s is niet plat: <b>%s</b>." % (good, good))
            good = ch(FL)
            ws = R.sample(RU, 3)
            xs = [good] + ws
            R.shuffle(xs)
            return mcq("Welke is een vlakke figuur: %s?" % (", ".join(xs[:3]) + " of " + xs[3]), good, ws, "Een %s is plat: <b>%s</b>." % (good, good))
        k = ch(["een scherpe hoek", "een rechte hoek", "een stompe hoek"])
        lo, hi = {"een scherpe hoek": (10, 85), "een rechte hoek": (90, 90), "een stompe hoek": (95, 175)}[k]
        good = ri(lo, hi) // 5 * 5
        others = [x for x in range(10, 176, 5) if not (lo <= x <= hi)]
        ws = R.sample(others, 3)
        xs = [good] + ws
        R.shuffle(xs)
        return mcq("Welke hoek is %s: %s?" % (k.split()[1][:-1], ", ".join("%d°" % x for x in xs[:3]) + " of %d°" % xs[3]), "%d°" % good, ["%d°" % w for w in ws],
                   "%s: <b>%d°</b>." % (("Scherp is kleiner dan 90°" if k == "een scherpe hoek" else "Recht is precies 90°" if k == "een rechte hoek" else "Stomp is tussen 90° en 180°"), good))

    def meer():
        a, b = R.sample([x for x in HK if HK[x]], 2)
        good = a if HK[a] > HK[b] else b if HK[b] > HK[a] else "ze hebben er even veel"
        return mcq("Wat heeft meer hoeken: een %s of een %s?" % (a, b), good, [x for x in [a, b, "ze hebben er even veel", "geen van beide"] if x != good],
                   "Een %s heeft %d hoeken en een %s %d: <b>%s</b>." % (a, HK[a], b, HK[b], good))

    def voorwerp():
        rows = [("een voetbal", "bol"), ("een dobbelsteen", "kubus"), ("een blik soep", "cilinder"), ("een schoenendoos", "balk"), ("een ijshoorntje", "kegel"),
                ("een suikerklontje", "kubus"), ("een tennisbal", "bol"), ("een rol koekjes", "cilinder"), ("een pak melk", "balk"), ("een feestmuts", "kegel"),
                ("een knikker", "bol"), ("een pak hagelslag", "balk"), ("een verkeerskegel", "kegel"), ("een kaars", "cilinder"), ("een sinaasappel", "bol"),
                ("een bord", "cirkel"), ("een deur", "rechthoek"), ("een schaakbord", "vierkant"), ("een pizza", "cirkel"), ("een stopbord", "achthoek"),
                ("een tegel in de badkamer", "vierkant"), ("een raam", "rechthoek"), ("een punt van een stuk taart", "driehoek"), ("een ei", "ovaal"),
                ("een munt", "cirkel"), ("een boek", "balk"), ("een wc-rol", "cilinder"), ("een honingraatje", "zeshoek")]
        o, f = ch(rows)
        ws = [x for x in FL + RU if x != f]
        R.shuffle(ws)
        return mcq("Welke vorm heeft %s?" % o, f, ws, "%s heeft de vorm van een <b>%s</b>." % (o.capitalize(), f))

    def som():
        if lv == 3:
            return None
        a, b = ri(30, 80), ri(30, 80)
        return mcq("In een driehoek zijn twee hoeken %d° en %d°. Hoe groot is de derde hoek?" % (a, b), "%d°" % (180 - a - b), ["%d°" % (360 - a - b), "%d°" % (90 - (a + b) % 90 or 45), "%d°" % (a + b)],
                   "Samen zijn de hoeken van een driehoek 180°: 180 − %d − %d = <b>%d°</b>." % (a, b, 180 - a - b))

    if lv == 3:
        sets = [("Vormen herkennen", [(naar, 10), (voorwerp, 10)]), ("Wat hoort erbij?", [(van, 10), (voorwerp, 10)]), ("Hoeken en zijden tellen", [(tel, 10), (meer, 10)]),
                ("Vlakke en ruimtelijke figuren", [(soort, 20)]), ("Gemengd", [(meer, 8), (soort, 8), (voorwerp, 4)])]
        T = ("Vormen en figuren", "Vormen en figuren", "Vlakke figuren (driehoek, vierkant, rechthoek, cirkel) en ruimtelijke figuren (kubus, bol, cilinder, piramide) herkennen en beschrijven.")
    else:
        sets = [("Soorten hoeken", [(hoek, 12), (soort, 8)]), ("Hoeken van een driehoek", [(som, 20)]), ("Figuren en begrippen", [(naar, 14), (soort, 6)]),
                ("Eigenschappen", [(van, 14), (soort, 6)]), ("Ruimtefiguren", [(tel, 10), (hoek, 6), (soort, 4)])]
        T = ("Hoeken en figuren", "Hoeken en figuren", "Scherpe, rechte, stompe en gestrekte hoeken, de hoekensom van een driehoek, vierhoeken en ruimtefiguren.")
    return unit("vormen-en-figuren" if lv == 3 else "hoeken-en-figuren", "M", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. Herkennen, tellen en beschrijven, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Kijk naar zijden en hoeken" if lv == 3 else "De hoeken van een driehoek: samen 180°", "Een vierkant is ook een rechthoek" if lv == 3 else "Rechte hoek = 90°, gestrekte hoek = 180°", sets,
                ["Vlakke figuren zijn plat, zoals een driehoek of een cirkel. Ruimtelijke figuren zijn niet plat, zoals een kubus of een bol.",
                 "Een figuur herken je aan het aantal zijden en hoeken en aan hoe die zijden lopen.",
                 "Een rechte hoek is 90°. De drie hoeken van een driehoek zijn samen altijd 180°."],
                [("Hoeveel hoeken heeft een zeshoek?", ["Het woord zegt het al: zes."], "6"),
                 ("Twee hoeken van een driehoek zijn 50° en 70°. De derde?", ["180 − 50 − 70"], "60°")],
                [["Een vierkant is geen rechthoek", "Een vierkant heeft 4 rechte hoeken, dus het is een bijzondere rechthoek"],
                 ["Een kubus heeft 8 ribben", "Een kubus heeft 12 ribben en 8 hoekpunten"],
                 ["De hoeken van een driehoek zijn samen 360°", "Samen 180°; bij een vierhoek 360°"]],
                [("Wat is een ruimtelijke figuur?", "Een figuur met lengte, breedte én hoogte, zoals een kubus, balk, bol, cilinder of piramide."),
                 ("Hoe meet je een hoek?", "Met een geodriehoek. Leg het midden op het hoekpunt en één kant langs een been van de hoek, en lees de graden af.")])


# ============================================================ Tabellen en grafieken
DIER = ["hond", "kat", "konijn", "vis", "cavia", "vogel"]
SPORT = ["voetbal", "hockey", "zwemmen", "tennis", "judo", "korfbal"]


def grafieken(lv):
    def data():
        cat = ch([("huisdieren", DIER), ("sporten", SPORT)])
        names = R.sample(cat[1], 4)
        mx = 10 if lv <= 4 else 30
        vals = [ri(1, mx) for _ in names]
        if len(set(vals)) < 4:
            return None
        return cat[0], names, vals

    def lees():
        d = data()
        if not d:
            return None
        t, names, vals = d
        i = ri(0, 3)
        return mcq("Hoeveel kinderen kozen <b>%s</b>?" % names[i] + staaf(list(zip(names, vals)), "kinderen"), str(vals[i]), [str(v) for v in vals if v != vals[i]] + [str(vals[i] + 1)],
                   "De staaf van %s komt tot <b>%d</b>." % (names[i], vals[i]))

    def meest():
        d = data()
        if not d:
            return None
        t, names, vals = d
        k = R.random() < 0.5
        i = vals.index(max(vals) if k else min(vals))
        return mcq("Wat kozen de %s kinderen?" % ("meeste" if k else "minste") + staaf(list(zip(names, vals)), "kinderen"), names[i], [n for n in names if n != names[i]],
                   "De %s staaf is die van <b>%s</b>." % ("hoogste" if k else "laagste", names[i]))

    def verschil():
        d = data()
        if not d:
            return None
        t, names, vals = d
        i, j = R.sample(range(4), 2)
        hi_, lo_ = (names[i], names[j]) if vals[i] > vals[j] else (names[j], names[i])
        return mcq("Hoeveel kinderen meer kozen %s dan %s?" % (hi_, lo_) + staaf(list(zip(names, vals)), "kinderen"),
                       str(abs(vals[i] - vals[j])), [str(vals[i] + vals[j]), str(max(vals[i], vals[j])), str(abs(vals[i] - vals[j]) + 1)],
                       "%d − %d = <b>%d</b>." % (max(vals[i], vals[j]), min(vals[i], vals[j]), abs(vals[i] - vals[j])))

    def totaal():
        d = data()
        if not d:
            return None
        t, names, vals = d
        v = sum(vals)
        rows = "".join("<tr><td>%s</td><td>%d</td></tr>" % (n, x) for n, x in zip(names, vals))
        tb = "<table class='sn-table' style='width:auto'><thead><tr><th>Keuze</th><th>Aantal</th></tr></thead><tbody>%s</tbody></table>" % rows
        return mcq("Hoeveel kinderen deden in totaal mee?" + tb, str(v), [str(v - vals[0]), str(v + 1), str(max(vals))],
                   "Tel alle aantallen op: <b>%d</b>." % v)

    def gemiddeld():
        n = ri(3, 5)
        base = ri(4, 20)
        vals = [base + ri(-3, 3) for _ in range(n - 1)]
        tot = base * n
        last = tot - sum(vals)
        if last <= 0:
            return None
        vals.append(last)
        if len(set(vals)) < 2:
            return None
        nm, g = K.next()
        return mcq("%s scoort in %d wedstrijden %s doelpunten. Hoeveel is dat gemiddeld per wedstrijd?" % (nm, n, ", ".join(str(v) for v in vals[:-1]) + " en " + str(vals[-1])),
                   str(base), [str(tot), str(base + 1), str(max(vals))],
                   "Samen %d. %d : %d = <b>%d</b>." % (tot, tot, n, base))

    def temp():
        uren = [8, 10, 12, 14, 16]
        t0 = ri(8, 14)
        vals = [t0 + d for d in sorted(R.sample(range(0, 10), 3)) + [ri(4, 8), ri(1, 4)]]
        tb = "<table class='sn-table' style='width:auto'><thead><tr><th>Tijd</th>%s</tr></thead><tbody><tr><th>Temperatuur (°C)</th>%s</tr></tbody></table>" % (
            "".join("<th>%d uur</th>" % h for h in uren), "".join("<td>%d</td>" % v for v in vals))
        k = ri(0, 2)
        if k == 0:
            i = vals.index(max(vals))
            if vals.count(max(vals)) > 1:
                return None
            return mcq("Wanneer was het het warmst?" + tb, "%d uur" % uren[i], ["%d uur" % h for h in uren if h != uren[i]], "De hoogste temperatuur, %d °C, was om <b>%d uur</b>." % (max(vals), uren[i]))
        if k == 1:
            i = ri(0, 3)
            d = vals[i + 1] - vals[i]
            if d == 0:
                return None
            return mcq("Hoeveel graden %s de temperatuur tussen %d uur en %d uur?" % ("steeg" if d > 0 else "daalde", uren[i], uren[i + 1]) + tb, "%d graden" % abs(d),
                       ["%d graden" % vals[i + 1], "%d graden" % (abs(d) + 2), "%d graden" % (vals[i] + vals[i + 1])], "%d − %d = <b>%d graden</b>." % (max(vals[i], vals[i + 1]), min(vals[i], vals[i + 1]), abs(d)))
        return mcq("Wat is het verschil tussen de hoogste en de laagste temperatuur?" + tb, "%d graden" % (max(vals) - min(vals)), ["%d graden" % max(vals), "%d graden" % (max(vals) + min(vals)), "%d graden" % (max(vals) - min(vals) + 1)],
                   "%d − %d = <b>%d graden</b>." % (max(vals), min(vals), max(vals) - min(vals)))

    sets = [("Staafdiagram aflezen", [(lees, 20)]), ("Meeste en minste", [(meest, 20)]), ("Verschil", [(verschil, 20)]),
            ("Tabellen", [(totaal, 10), (temp, 10)] if lv >= 6 else [(totaal, 20)]), ("Rekenen met gegevens", [(gemiddeld, 20)] if lv >= 6 else [(verschil, 10), (lees, 10)])]
    if lv >= 7:
        sets[1] = ("Tabel met temperaturen", [(temp, 20)])
    T = {4: ("Tabellen en staafdiagrammen", "Tabellen en diagrammen"), 5: ("Tabellen en staafdiagrammen", "Tabellen en diagrammen"),
         6: ("Tabellen, diagrammen en gemiddelde", "Tabellen en grafieken"), 7: ("Grafieken, tabellen en gemiddelde", "Tabellen en grafieken"), 8: ("Gegevens verwerken", "Tabellen en grafieken")}[lv]
    return unit("tabellen-en-grafieken", "B", T[0], T[1], "Gegevens aflezen uit tabellen en staafdiagrammen, vergelijken, het verschil en het totaal berekenen en het gemiddelde.",
                "Gratis rekenwerkbladen groep %d: %s. Aflezen, vergelijken en rekenen met gegevens, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Lees eerst de titel en de assen", "Gemiddelde = totaal : aantal", sets,
                ["Bij een staafdiagram kijk je hoe hoog elke staaf komt. Lees eerst wat er langs de assen staat.",
                 "Bij een tabel zoek je de rij en de kolom die bij de vraag horen.",
                 "Het gemiddelde vind je door alle getallen op te tellen en te delen door het aantal getallen."],
                [("Scores 4, 6 en 5. Gemiddelde?", ["4 + 6 + 5 = 15", "15 : 3 = 5"], "5"),
                 ("Hond 12, kat 8. Hoeveel meer voor hond?", ["12 − 8"], "4")],
                [["Bij het gemiddelde vergeten te delen", "Eerst optellen, dan delen door het aantal"],
                 ["De hoogste staaf aflezen als het verschil", "Verschil = groot − klein"],
                 ["De verkeerde rij in de tabel lezen", "Zet je vinger op de rij en de kolom"]],
                [("Waarom leren kinderen grafieken lezen?", "Grafieken en tabellen staan overal: in het weerbericht, in de krant en bij sport. Wie ze kan lezen, begrijpt het nieuws beter."),
                 ("Wat is het verschil tussen een tabel en een grafiek?", "Een tabel zet getallen in rijen en kolommen. Een grafiek laat dezelfde getallen als plaatje zien, zodat je verschillen snel ziet.")])


# ============================================================ Schatten en afronden
def schatten(lv):
    def afr():
        tgt = ch([10, 100] if lv == 5 else [10, 100, 1000] if lv == 6 else [100, 1000, 10000])
        n = ri(tgt + 1, tgt * 100 - 1) if lv > 5 else ri(tgt + 1, min(9999, tgt * 100 - 1))
        if n % tgt == 0:
            return None
        v = (n + tgt // 2) // tgt * tgt
        dn = n // tgt * tgt
        alt = dn if v != dn else dn + tgt
        return mcq("Rond %s af op %s." % (num(n), "tientallen" if tgt == 10 else "honderdtallen" if tgt == 100 else "duizendtallen" if tgt == 1000 else "tienduizendtallen"), num(v),
                   nums([alt, v + tgt, n // (tgt // 10) * (tgt // 10) if tgt > 10 and n // (tgt // 10) * (tgt // 10) != v else v - tgt]),
                   "Kijk naar het cijfer rechts ervan: 5 of meer, dan naar boven. <b>%s</b>." % num(v))

    def som():
        a, b = ri(11, 99) * (10 if lv >= 6 else 1) + ri(1, 9), ri(11, 99) * (10 if lv >= 6 else 1) + ri(1, 9)
        st = 100 if lv >= 6 else 10
        ra, rb = (a + st // 2) // st * st, (b + st // 2) // st * st
        if R.random() < 0.5:
            v = ra + rb
            return mcq("Schat: %s + %s is ongeveer …" % (num(a), num(b)), num(v), nums([v + st * 10, v - st * 5 if v > st * 5 else v + st * 5, ra * rb if ra * rb < 10 ** 7 else v * 10]),
                       "%s + %s = <b>%s</b>." % (num(ra), num(rb), num(v)))
        x, y = ri(11, 49), ri(3, 9) if lv == 5 else ri(11, 49)
        rx, ry = (x + 5) // 10 * 10, (y + 5) // 10 * 10 if y >= 10 else y
        v = rx * ry
        return mcq("Schat: %d × %d is ongeveer …" % (x, y), num(v), nums([v * 10, rx + ry, v // 10 if v >= 100 else v * 2]),
                   "%d × %d = <b>%s</b>." % (rx, ry, num(v)))

    def kan():
        a, b = ri(120, 890), ri(120, 890)
        c = a + b
        wrong = [c * 10, c // 10, c + 1000]
        return mcq("Welke uitkomst van %s + %s kan kloppen?" % (num(a), num(b)), num(c), nums(wrong),
                   "Ongeveer %s + %s = %s. Alleen <b>%s</b> ligt daar dichtbij." % (num(round(a, -2)), num(round(b, -2)), num(round(a, -2) + round(b, -2)), num(c)))

    def winkel():
        ps = [ri(1, 9) * 100 + ch([49, 95, 99, 75, 45]) for _ in range(3)]
        tot = sum(ps)
        v = sum((p + 50) // 100 for p in ps)
        nm, g = K.next()
        return mcq("%s koopt drie dingen van %s. Ongeveer hoeveel euro is dat samen?" % (nm, ", ".join(eur(p) for p in ps[:2]) + " en " + eur(ps[2])), "ongeveer € %d" % v,
                   ["ongeveer € %d" % (v + 3), "ongeveer € %d" % (v - 3) if v > 3 else "ongeveer € %d" % (v + 5), "ongeveer € %d" % (v * 10)],
                   "Rond elk bedrag af op hele euro's en tel op: <b>ongeveer € %d</b>." % v)

    def genoeg():
        p = ri(2, 9) * 100 + ch([49, 95, 99])
        n = ri(3, 6)
        have = ch([1000, 2000, 5000])
        tot = p * n
        good = "ja" if tot <= have else "nee"
        nm, g = K.next()
        return mcq("%s heeft %s. %s wil %d dingen van %s kopen. Heeft %s genoeg geld?" % (nm, eur(have), Zij(g), n, eur(p), zij(g)), good,
                   ["nee" if good == "ja" else "ja", "dat kun je niet schatten", "precies genoeg"],
                   "%d × ongeveer € %d = ongeveer € %d. %s heeft %s: <b>%s</b>." % (n, (p + 50) // 100, n * ((p + 50) // 100), nm, eur(have), good))

    sets = [("Afronden", [(afr, 20)]), ("Schatten van sommen", [(som, 20)]), ("Kan dat kloppen?", [(kan, 20)]),
            ("Schatten in de winkel", [(winkel, 20)]), ("Genoeg geld?", [(genoeg, 20)])]
    return unit("schatten-en-afronden", "G", "Schatten en afronden", "Schatten en afronden",
                "Getallen afronden op tientallen, honderdtallen en duizendtallen en uitkomsten schatten bij optellen, vermenigvuldigen en boodschappen.",
                "Gratis rekenwerkbladen groep %d: schatten en afronden. Afronden, schatten van sommen en bedragen, met antwoorden." % lv,
                "5 of meer: naar boven afronden", "Schat eerst, reken daarna precies", sets,
                ["Bij afronden kijk je naar het cijfer rechts van de plaats waarop je afrondt. Is dat 5 of meer, dan rond je naar boven af.",
                 "Bij schatten maak je de getallen rond, zodat je de som snel uit je hoofd kunt uitrekenen.",
                 "Een schatting helpt om te zien of een uitkomst kan kloppen."],
                [("Rond 3746 af op honderdtallen.", ["Het cijfer na de honderdtallen is 4.", "4 is minder dan 5: naar beneden."], "3700"),
                 ("Schat 48 × 21.", ["48 ≈ 50 en 21 ≈ 20", "50 × 20 = 1000"], "ongeveer 1000")],
                [["3750 afronden op honderdtallen: 3700", "Een 5 rond je naar boven af: 3800"],
                 ["Afronden door alleen het laatste cijfer weg te halen", "Kijk of je naar boven of naar beneden moet"],
                 ["Bij schatten heel precies rekenen", "Schatten is snel en ongeveer: maak de getallen rond"]],
                [("Wanneer schat je?", "In de winkel, bij het plannen van een reis of om een antwoord te controleren. Vaak hoef je het niet precies te weten."),
                 ("Wat is het verschil tussen afronden en schatten?", "Afronden doe je met één getal. Bij schatten rond je de getallen in een som af en reken je daarmee.")])


# ============================================================ Negatieve getallen
def negatief(lv):
    def sn(x):
        return num(x)

    def temp():
        a = ri(-8, 6)
        d = ri(2, 9)
        up = R.random() < 0.5
        v = a + d if up else a - d
        return mcq("Het is %s °C. De temperatuur %s %d graden. Hoe warm is het nu?" % (sn(a), "stijgt" if up else "daalt", d), "%s °C" % sn(v),
                   ["%s °C" % sn(-v) if v else "1 °C", "%s °C" % sn(a - d if up else a + d), "%s °C" % sn(v + 1)],
                   "%s %s %d = <b>%s °C</b>." % (sn(a), "+" if up else "−", d, sn(v)))

    def verschil():
        a, b = ri(-12, -1), ri(1, 12)
        return mcq("Wat is het verschil tussen %s °C en %s °C?" % (sn(a), sn(b)), "%d graden" % (b - a), ["%d graden" % (b + a) if b + a > 0 else "%d graden" % (b - a + 2), "%d graden" % (b - a - 1), "%d graden" % max(-a, b)],
                   "Van %s naar 0 is %d, van 0 naar %d is %d. Samen <b>%d graden</b>." % (sn(a), -a, b, b, b - a))

    def groter():
        a, b = R.sample(range(-15, 10), 2)
        return mcq("Welk getal is groter: %s of %s?" % (sn(a), sn(b)), sn(max(a, b)), [sn(min(a, b)), "Ze zijn even groot", sn(-max(a, b)) if max(a, b) else sn(min(a, b) - 1)],
                   "Op de getallenlijn ligt %s meer naar rechts: <b>%s</b> is groter." % (sn(max(a, b)), sn(max(a, b))))

    def rij():
        xs = R.sample(range(-20, 15), 4)
        s = sorted(xs)
        return mcq("Zet van klein naar groot: %s" % ", ".join(sn(x) for x in xs), ", ".join(sn(x) for x in s),
                   [", ".join(sn(x) for x in sorted(xs, key=abs)), ", ".join(sn(x) for x in s[::-1]), ", ".join(sn(x) for x in sorted(xs, key=lambda x: (x >= 0, -x)))],
                   "Hoe verder links op de getallenlijn, hoe kleiner: <b>%s</b>." % ", ".join(sn(x) for x in s))

    def lijn_():
        lo = ri(-12, -2)
        k = ri(1, 9)
        v = lo + k
        if v == 0 or k == -lo:
            return None
        pic = A.getallenlijn(lo, lo + 10, 1, marks=[(v, "?")], labels=[lo, 0, lo + 10] if lo + 10 > 0 else [lo, lo + 10])
        return mcq("Welk getal hoort bij de pijl?" + pic, sn(v), [sn(-v), sn(v + 1), sn(v - 1)],
                   "Tel vanaf %s naar rechts: <b>%s</b>." % (sn(lo), sn(v)))

    def som():
        a, b = ri(-9, 9), ri(1, 9)
        if R.random() < 0.5:
            v = a - b
            return mcq("%s − %d = ?" % (sn(a), b), sn(v), [sn(a + b), sn(-v) if v else "1", sn(v + 1)], "Ga %d stappen naar links vanaf %s: <b>%s</b>." % (b, sn(a), sn(v)))
        v = a + b
        return mcq("%s + %d = ?" % (sn(a), b), sn(v), [sn(a - b), sn(-v) if v else "−1", sn(v - 1)], "Ga %d stappen naar rechts vanaf %s: <b>%s</b>." % (b, sn(a), sn(v)))

    sets = [("Getallenlijn", [(lijn_, 20)]), ("Vergelijken", [(groter, 12), (rij, 8)]), ("Temperatuur", [(temp, 20)]),
            ("Verschil", [(verschil, 20)]), ("Rekenen", [(som, 20)])]
    return unit("negatieve-getallen", "G", "Negatieve getallen", "Negatieve getallen",
                "Negatieve getallen op de getallenlijn en bij temperatuur: vergelijken, ordenen, verschil en eenvoudig optellen en aftrekken.",
                "Gratis rekenwerkbladen groep %d: negatieve getallen. Getallenlijn, temperatuur en verschil, 100 vragen met antwoorden." % lv,
                "Onder nul is min", "Hoe verder naar links, hoe kleiner", sets,
                ["Negatieve getallen liggen links van 0 op de getallenlijn. Je komt ze tegen bij temperatuur: −5 °C is 5 graden onder nul.",
                 "−8 is kleiner dan −3, want −8 ligt verder naar links.",
                 "Het verschil tussen −4 en 6 is 4 + 6 = 10: eerst naar 0, dan verder."],
                [("Het is −3 °C. Het wordt 5 graden warmer.", ["Van −3 naar 0 is 3 graden.", "Dan nog 2 graden: 2 °C."], "2 °C"),
                 ("Verschil tussen −6 °C en 4 °C?", ["6 + 4"], "10 graden")],
                [["−8 is groter dan −3", "−8 is kleiner: het ligt verder links"],
                 ["Verschil −4 en 6 = 2", "Verschil = 4 + 6 = 10"],
                 ["−3 + 5 = −8", "−3 + 5 = 2 (naar rechts)"]],
                [("Waar kom je negatieve getallen tegen?", "Bij temperatuur in de winter, bij een parkeergarage onder de grond (verdieping −2) en bij een rekening die onder nul staat."),
                 ("Leren kinderen dit op de basisschool?", "Ja, in groep 7 en 8 vooral met de thermometer en de getallenlijn. In de brugklas gaan ze er verder mee rekenen.")])
