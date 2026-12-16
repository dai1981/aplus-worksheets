# -*- coding: utf-8 -*-
"""Nederland / rekenen-wiskunde groep 3–8: getallen, optellen en aftrekken, tafels, vermenigvuldigen, delen.
Elk onderwerp is een functie van de groep (lv 3–8) en geeft een dict terug. nl_run.py bouwt de JSON."""
from nl_common import (num, dec, eur, u, woord, mcq, NB, Kids, zij, Zij, wrap, text, line, table,
                       getallenlijn, mab, onder_elkaar, INK, GREEN, FILL, RED, BLUE)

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


def cap(s):
    return s[0].upper() + s[1:]


def unit(slug, dom, title, short, std, meta, kb, ks, sets, think, ex, mist, faq):
    return dict(slug=slug, dom=dom, title=title, short=short, std=std, meta=meta, kb=kb, ks=ks,
                sets=sets, think=think, ex=ex, mist=mist, faq=faq)


def nums(xs):
    return [num(x) for x in xs]


# ============================================================ Getallen
GT = {3: 100, 4: 1000, 5: 10000, 6: 100000, 7: 1000000, 8: 1000000000}
GSLUG = {3: "getallen-tot-100", 4: "getallen-tot-1000", 5: "getallen-tot-10000", 6: "getallen-tot-100000",
         7: "getallen-tot-een-miljoen", 8: "grote-getallen"}
PLAATS = ["eenheden", "tientallen", "honderdtallen", "duizendtallen", "tienduizendtallen", "honderdduizendtallen",
          "miljoenen", "tienmiljoenen", "honderdmiljoenen", "miljarden"]
PLAATS1 = ["eenheid", "tiental", "honderdtal", "duizendtal", "tienduizendtal", "honderdduizendtal", "miljoen", "tienmiljoen", "honderdmiljoen", "miljard"]


def getallen(lv):
    N = GT[lv]
    D = len(str(N)) - 1

    def rn():
        return ri(N // 10 + 1, N - 1) if lv > 3 else ri(11, 99)

    def waarde():
        n = rn()
        s = str(n)
        i = ri(0, len(s) - 1)
        d = int(s[i])
        if d == 0 or s.count(s[i]) > 1:
            return None
        p = len(s) - 1 - i
        v = d * 10 ** p
        wrong = [d * 10 ** k for k in range(len(s)) if k != p] + [d]
        return mcq("Hoeveel is de <b>%d</b> waard in het getal <b>%s</b>?" % (d, num(n)), num(v), nums(wrong),
                   "De %d staat op de plaats van de %s. Hij is dus <b>%s</b> waard." % (d, PLAATS[p], num(v)))

    def opbouw():
        k = min(D, 4) if lv < 8 else ri(4, 6)
        digs = [ri(1, 9)] + [ri(0, 9) for _ in range(k - 1)]
        if lv >= 5 and 0 not in digs[1:]:
            digs[ri(1, k - 1)] = 0
        n = int("".join(map(str, digs)))
        parts = ["%d %s" % (d, (PLAATS1 if d == 1 else PLAATS)[k - 1 - i]) for i, d in enumerate(digs) if d]
        nz = int("".join(str(d) for d in digs if d))
        wrong = [nz, int(str(n)[::-1]) if str(n)[-1] != "0" else n + 10 ** (k - 1), n * 10, n + 10 ** (k - 2)]
        return mcq("Welk getal is %s en %s?" % (", ".join(parts[:-1]), parts[-1]) if len(parts) > 1 else "Welk getal is %s?" % parts[0],
                   num(n), nums(wrong),
                   "Zet elk cijfer op zijn plaats. Op een lege plaats komt een 0: <b>%s</b>." % num(n))

    def splits():
        n = rn()
        s = str(n)
        terms = [int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != "0"]
        if len(terms) < 2:
            return None
        good = " + ".join(nums(terms))
        bad1 = " + ".join(nums([int(c) for c in s if c != "0"]))
        sh = terms[:]
        sh[-1], sh[0] = sh[0] // 10 if sh[0] >= 100 else sh[0], sh[-1]
        bad2 = " + ".join(nums(sh))
        bad3 = " + ".join(nums(terms[:-1] + [terms[-1] * 10]))
        return mcq("Hoe kun je <b>%s</b> splitsen?" % num(n), good, [bad1, bad2, bad3],
                   "%s = %s." % (num(n), good))

    def vergelijk():
        a = rn()
        k = ri(0, len(str(a)) - 2)
        b = a + ch([-1, 1]) * ri(1, 9) * 10 ** k
        if not (0 < b < N) or a == b:
            return None
        if R.random() < 0.5:
            return mcq("Welk getal is het grootst: <b>%s</b> of <b>%s</b>?" % (num(a), num(b)), num(max(a, b)),
                       [num(min(a, b)), "Ze zijn even groot", num(max(a, b) + 10 ** k)],
                       "Vergelijk de cijfers van links naar rechts. Het eerste cijfer dat verschilt, beslist: <b>%s</b>." % num(max(a, b)))
        xs = sorted({a, b, a + 10 ** (k + 1) if a + 10 ** (k + 1) < N else a - 10 ** (k + 1), a - 10 ** k if a - 10 ** k > 0 else a + 2 * 10 ** k})
        if len(xs) < 4:
            return None
        xs2 = xs[:]
        R.shuffle(xs2)
        return mcq("Welk getal is het kleinst? %s" % ", ".join(nums(xs2)), num(xs[0]), nums(xs[1:]),
                   "Vergelijk eerst de grootste plaats en dan de volgende. Het kleinste getal is <b>%s</b>." % num(xs[0]))

    def buur():
        st = ch([1, 10, 100, 1000][:max(2, min(4, D))]) if lv < 8 else ch([1000, 10000, 100000, 1000000])
        n = ri(2, N // st - 2) * st - ch([0, st]) if st > 1 else rn()
        if n <= st or n + st >= N:
            return None
        if R.random() < 0.5:
            v = n + st
            return mcq("Welk getal is <b>%s meer</b> dan %s?" % (num(st), num(n)), num(v), nums([n - st, n + 10 * st, n + st // 10 if st >= 10 else n + 2]),
                       "%s + %s = <b>%s</b>." % (num(n), num(st), num(v)))
        v = n - st
        return mcq("Welk getal is <b>%s minder</b> dan %s?" % (num(st), num(n)), num(v), nums([n + st, n - 10 * st if n - 10 * st > 0 else n - 2 * st, n - st // 10 if st >= 10 else n - 2]),
                   "%s − %s = <b>%s</b>." % (num(n), num(st), num(v)))

    def rij():
        st = ch([2, 5, 10]) if lv == 3 else ch([10, 25, 50, 100]) if lv == 4 else ch([100, 250, 500, 1000]) if lv <= 6 else ch([1000, 5000, 10000, 25000])
        if lv == 8:
            st = ch([100000, 250000, 1000000])
        a = ri(1, max(2, (N // st) // 2)) * st + (ri(1, 9) if lv == 3 and st == 10 else 0)
        seq = [a + i * st for i in range(4)]
        if seq[-1] + st >= N:
            return None
        v = seq[-1] + st
        return mcq("Welk getal komt hierna? %s, …" % ", ".join(nums(seq)), num(v), nums([v + st, seq[-1] + st // 2 if st > 2 else v + 1, v - 1]),
                   "Elke keer komt er %s bij: %s + %s = <b>%s</b>." % (num(st), num(seq[-1]), num(st), num(v)))

    def lijn():
        if lv > 5:
            return None
        lo, step = (ri(0, 8) * 10, 1) if lv == 3 else ((ri(0, 8) * 100, 10) if lv == 4 else (ri(0, 8) * 1000, 100))
        hi = lo + 10 * step
        k = ri(1, 9)
        v = lo + k * step
        if k == 5:
            return None
        pic = getallenlijn(lo, hi, step, marks=[(v, "?")], labels=[lo, lo + 5 * step, hi])
        return mcq("Welk getal hoort bij de pijl?" + pic, num(v), nums([lo + (10 - k) * step, v + step, v - step, lo + k]),
                   "Elk streepje is %s. De pijl staat %d streepjes na %s: <b>%s</b>." % (num(step), k, num(lo), num(v)))

    def tussen():
        st = 10 ** ri(1, D - 1) if D > 1 else 10
        a = ri(1, max(1, N // st - 3)) * st
        b = a + st
        if b >= N or st < 10:
            return None
        v = (a + b) // 2
        return mcq("Welk getal ligt precies in het midden tussen %s en %s?" % (num(a), num(b)), num(v), nums([v + st // 10, a + st // 10, b - st // 10 - st // 10, v - st // 10]),
                   "Het verschil is %s. De helft daarvan is %s. %s + %s = <b>%s</b>." % (num(st), num(st // 2), num(a), num(st // 2), num(v)))

    def woorden():
        if lv > 6:
            return None
        n = rn()
        if R.random() < 0.5:
            s = str(n)
            sw = int(s[:-2] + s[-1] + s[-2]) if len(s) >= 2 and s[-1] != s[-2] and s[-2] != "0" else n + 1
            return mcq("Welk getal is <b>%s</b>?" % woord(n), num(n), nums([sw, n + 10, n * 10 if n * 10 < N else n - 1]),
                       "%s schrijf je als <b>%s</b>. Let op: je zegt de eenheden vóór de tientallen." % (cap(woord(n)), num(n)))
        s = str(n)
        sw = int(s[:-2] + s[-1] + s[-2]) if len(s) >= 2 and s[-1] != s[-2] and s[-2] != "0" else n + 1
        return mcq("Hoe schrijf je <b>%s</b> in woorden?" % num(n), woord(n), [woord(sw), woord(n + 1) if n + 1 < N else woord(n - 1), woord(n + 10) if n + 10 < N else woord(n - 10)],
                   "%s schrijf je als <b>%s</b>." % (num(n), woord(n)))

    def plaat():
        if lv > 4:
            return None
        h, t, e = (0, ri(1, 9), ri(0, 9)) if lv == 3 else (ri(1, 6), ri(0, 9), ri(0, 9))
        n = h * 100 + t * 10 + e
        wrong = [h * 100 + e * 10 + t, h + t + e, n + 10, h * 10 + t + e if h else t + e * 10]
        return mcq("Welk getal zie je?" + mab(h, t, e), num(n), nums([w for w in wrong if w != n]),
                   "%d honderdtallen, %d tientallen en %d eenheden: <b>%s</b>." % (h, t, e, num(n)))

    def verhaal():
        if lv <= 4:
            sc = [("Op het schoolplein staan %s kinderen. Er komen er %s bij.", 1), ("In de bibliotheek staan %s boeken op een kar. Er gaan er %s uit.", -1),
                  ("In de bus zitten %s mensen. Er stappen er %s uit.", -1), ("Op een boom zitten %s vogels. Er komen er %s bij.", 1)]
            n, d = (ri(21, 79), ri(3, 19)) if lv == 3 else (ri(120, 850), ri(12, 140))
        else:
            sc = [("Een stadion heeft %s stoelen. Er komen %s stoelen bij.", 1), ("Een boer heeft %s bloembollen. Hij verkoopt er %s.", -1),
                  ("In een stad wonen %s mensen. Er komen %s mensen bij wonen.", 1), ("Een fabriek maakt %s stroopwafels. Er gaan er %s in dozen.", -1)]
            n = ri(N // 10, N // 2)
            d = ri(1, 9) * 10 ** (D - 2) + ri(0, 9) * 10 ** (D - 3)
        t, sg = ch(sc)
        v = n + sg * d
        if not (0 < v < N):
            return None
        return mcq((t % (num(n), num(d))) + " Hoeveel zijn het er nu?", num(v), nums([n - sg * d, abs(n + sg * d * 10) if lv > 3 else n + sg * (d + 10), v + 10]),
                   "%s %s %s = <b>%s</b>." % (num(n), "+" if sg > 0 else "−", num(d), num(v)))

    big = {3: "Tientallen en eenheden", 4: "Elk cijfer heeft een plaats: H T E",
           5: "D H T E: elk cijfer op zijn plaats", 6: "De plaats bepaalt de waarde",
           7: "Lees grote getallen per drie cijfers", 8: "Een miljard is duizend miljoen"}
    sets = [
        ("Waarde van cijfers", [(waarde, 8), (plaat, 6), (splits, 6)] if lv <= 4 else [(waarde, 10), (splits, 10)]),
        ("Getallen opbouwen", [(opbouw, 10), (woorden, 10)] if lv <= 6 else [(opbouw, 12), (splits, 8)]),
        ("Vergelijken en ordenen", [(vergelijk, 14), (tussen, 6)] if lv == 3 else [(vergelijk, 12), (tussen, 8)]),
        ("Tellen en sprongen", [(rij, 8), (buur, 6), (lijn, 6)] if lv <= 5 else [(rij, 10), (buur, 10)]),
        ("Getallen in verhalen", [(verhaal, 10), (buur, 5), (waarde, 5)]),
    ]
    std = {3: "Getallen tot 100 lezen, schrijven, tellen, ordenen en plaatsen op de getallenlijn; tientallen en eenheden.",
           4: "Getallen tot 1000: honderdtallen, tientallen en eenheden, ordenen, tellen met sprongen en de getallenlijn.",
           5: "Getallen tot 10.000: plaatswaarde, splitsen, vergelijken en ordenen, tellen met sprongen van 100 en 1000.",
           6: "Getallen tot 100.000: plaatswaarde, splitsen, vergelijken, ordenen en getallen in verhalen.",
           7: "Getallen tot een miljoen: plaatswaarde, lezen in groepjes van drie, vergelijken en ordenen.",
           8: "Grote getallen tot een miljard: miljoen en miljard, plaatswaarde, vergelijken en sprongen."}[lv]
    title = {3: "Getallen tot 100", 4: "Getallen tot 1000", 5: "Getallen tot 10.000", 6: "Getallen tot 100.000",
             7: "Getallen tot een miljoen", 8: "Grote getallen: miljoen en miljard"}[lv]
    ex_n = {3: 47, 4: 386, 5: 4072, 6: 36805, 7: 508260, 8: 3405000000}[lv]
    s = str(ex_n)
    first = int(s[0]) * 10 ** (len(s) - 1)
    return unit(GSLUG[lv], "G", title, title.split(":")[0],
                std, "Gratis rekenwerkbladen %s, groep %d: plaatswaarde, splitsen, vergelijken, ordenen en tellen met sprongen. 100 oefenvragen met antwoorden." % (title.split(":")[0].lower(), lv),
                big[lv], "Kijk eerst naar de grootste plaats", sets,
                ["Elk cijfer in een getal heeft een plaats. De plaats bepaalt hoeveel het cijfer waard is.",
                 "Bij vergelijken kijk je eerst naar het cijfer helemaal links. Zijn die gelijk, dan kijk je naar het volgende cijfer."],
                [("Hoeveel is de %s waard in %s?" % (s[0], num(ex_n)), ["De %s staat op de plaats van de %s." % (s[0], PLAATS[len(s) - 1])], num(first)),
                 ("Welk getal is groter: %s of %s?" % (num(ex_n), num(ex_n + 10 ** (len(s) - 2))), ["Het eerste cijfer is gelijk. Kijk naar het tweede cijfer."], num(ex_n + 10 ** (len(s) - 2)))],
                [["306 = 36" if lv >= 4 else "4 tientallen = 4", "306 = 3 honderdtallen, 0 tientallen, 6 eenheden" if lv >= 4 else "4 tientallen = 40"],
                 ["Het getal met de meeste cijfers is niet altijd groter", "Wel bij hele getallen: 1000 is groter dan 999"],
                 ["Bij “achtenveertig” eerst de 8 schrijven en dan de 4: 84", "Je zegt de eenheden eerst, maar schrijft de tientallen eerst: 48"]],
                [("Waarom is plaatswaarde zo belangrijk?", "Omdat hetzelfde cijfer iets anders waard is op een andere plaats: de 5 in 50 is vijftig, de 5 in 500 is vijfhonderd."),
                 ("Hoe oefent mijn kind dit thuis?", "Laat uw kind getallen hardop lezen en splitsen, bijvoorbeeld van huisnummers of prijzen. Daarna kunt u de 100 vragen online maken of het werkblad printen.")])


# ============================================================ Optellen en aftrekken
OSLUG = {3: "optellen-en-aftrekken-tot-100", 4: "optellen-en-aftrekken-tot-1000", 5: "cijferend-optellen-en-aftrekken", 6: "optellen-en-aftrekken-tot-100000"}


def carry_wrong(a, b):
    """optellen zonder onthouden"""
    sa, sb = str(a), str(b).rjust(len(str(a)), "0")
    return int("".join(str((int(x) + int(y)) % 10) for x, y in zip(sa.rjust(len(sb), "0"), sb)))


def borrow_wrong(a, b):
    """bij aftrekken het kleinste cijfer van het grootste aftrekken"""
    sa, sb = str(a), str(b).rjust(len(str(a)), "0")
    return int("".join(str(abs(int(x) - int(y))) for x, y in zip(sa, sb)))


def optellen(lv):
    def ab(kind):
        if lv == 3:
            if kind == "s":
                a, b = ri(2, 9), ri(2, 9)
                if a + b <= 10:
                    return None
                return a, b
            a, b = ri(11, 79), ri(3, 19)
            return (a, b) if a + b < 100 else None
        if lv == 4:
            return (ri(110, 789), ri(12, 199)) if kind != "s" else (ri(11, 89) * 10, ri(11, 89) * 10)
        if lv == 5:
            return (ri(1100, 7999), ri(120, 1999)) if kind != "s" else (ri(11, 89) * 100, ri(11, 89) * 10)
        return (ri(11000, 79999), ri(1200, 19999)) if kind != "s" else (ri(11, 89) * 1000, ri(11, 89) * 100)

    def plus(kind="n"):
        p = ab(kind)
        if not p:
            return None
        a, b = p
        v = a + b
        w1 = carry_wrong(a, b)
        if w1 == v:
            return None
        return mcq("%s + %s = ?" % (num(a), num(b)), num(v), nums([w1, v + 10, v - 1 if v % 10 else v + 100]),
                   "%s + %s = <b>%s</b>. Vergeet niet te onthouden als een kolom meer dan 9 wordt." % (num(a), num(b), num(v)))

    def min_(kind="n"):
        p = ab(kind)
        if not p:
            return None
        a, b = p
        a = a + b
        w1 = borrow_wrong(a, b)
        v = a - b
        if w1 == v:
            return None
        return mcq("%s − %s = ?" % (num(a), num(b)), num(v), nums([w1, v + 10, v - 10]),
                   "%s − %s = <b>%s</b>. Is het cijfer boven te klein, leen dan van de plaats ernaast." % (num(a), num(b), num(v)))

    def snel():
        if R.random() < 0.5:
            return plus("s")
        return min_("s")

    def gat():
        p = ab("n")
        if not p:
            return None
        a, b = p
        s = a + b
        if R.random() < 0.5:
            return mcq("%s + … = %s" % (num(a), num(s)), num(b), nums([s + a, b + 10, b - 1]),
                       "Reken terug: %s − %s = <b>%s</b>." % (num(s), num(a), num(b)))
        return mcq("%s − … = %s" % (num(s), num(a)), num(b), nums([s + a, b + 10, b + 1]),
                   "%s − %s = %s, dus het ontbrekende getal is <b>%s</b>." % (num(s), num(b), num(a), num(b)))

    def sprong():
        if lv == 3:
            a, b = ri(21, 79), ch([9, 19, 29])
            k = 10 * (b // 10 + 1)
        else:
            m = {4: 100, 5: 1000, 6: 10000}[lv]
            a = ri(2, 6) * m + ri(10, m - 10)
            b = ch([m - 1, 2 * m - 1, m - 2])
            k = b + (m - b % m) % m
        if R.random() < 0.5:
            v = a + b
            return mcq("Reken handig: %s + %s = ?" % (num(a), num(b)), num(v), nums([a + k, v - 1, a + k + (k - b)]),
                       "%s + %s − %s = <b>%s</b>. Eerst een rond getal erbij, dan het teveel eraf." % (num(a), num(k), num(k - b), num(v)))
        a = a + k
        v = a - b
        return mcq("Reken handig: %s − %s = ?" % (num(a), num(b)), num(v), nums([a - k, v + 1, a - k - (k - b)]),
                   "%s − %s + %s = <b>%s</b>. Eerst een rond getal eraf, dan het teveel er weer bij." % (num(a), num(k), num(k - b), num(v)))

    def kolom():
        if lv < 5:
            return None
        p = ab("n")
        a, b = p
        if R.random() < 0.5:
            v = a + b
            pic = onder_elkaar([str(a), str(b)], "+")
            return mcq("Reken uit onder elkaar." + pic, num(v), nums([carry_wrong(a, b), v + 100, v - 10]),
                       "Begin rechts bij de eenheden en onthoud wat over de 9 gaat: <b>%s</b>." % num(v))
        a = a + b
        v = a - b
        w = borrow_wrong(a, b)
        if w == v:
            return None
        pic = onder_elkaar([str(a), str(b)], "−")
        return mcq("Reken uit onder elkaar." + pic, num(v), nums([w, v + 100, v + 10]),
                   "Begin rechts. Is het bovenste cijfer te klein, leen dan 1 van de plaats links: <b>%s</b>." % num(v))

    def verhaal():
        p = ab("n")
        if not p:
            return None
        a, b = p
        nm, g = K.next()
        if lv == 3:
            sc = [("%s heeft %d knikkers. %s wint er %d bij." % (nm, a, Zij(g), b), a + b, "+"),
                  ("%s spaart stickers. %s heeft er %d en geeft er %d weg." % (nm, Zij(g), a + b, b), a, "−"),
                  ("In de bus zitten %d mensen. Bij de halte stappen er %d in." % (a, b), a + b, "+")]
        else:
            sc = [("Bij de voetbalwedstrijd zijn %s kinderen en %s volwassenen. Hoeveel mensen zijn dat samen?" % (num(a), num(b)), a + b, "+"),
                  ("%s fietst in een jaar %s kilometer. %s broer fietst %s kilometer minder. Hoeveel kilometer fietst de broer?" % (nm, num(a + b), cap("haar" if g == "f" else "zijn"), num(b)), a, "−"),
                  ("Een boekhandel heeft %s boeken. Er worden er %s verkocht. Hoeveel boeken zijn er nog?" % (num(a + b), num(b)), a, "−"),
                  ("Een school spaart %s flessen statiegeld en daarna nog %s. Hoeveel flessen zijn het samen?" % (num(a), num(b)), a + b, "+")]
        t, v, op = ch(sc)
        q = t if t.endswith("?") else t + " Hoeveel %s nu?" % ("heeft %s er" % zij(g) if "knikkers" in t or "stickers" in t else "zitten er")
        other = a + b if op == "−" else a
        return mcq(q, num(v), nums([other if other != v else v + 10, v + 10, v - 10 if v > 10 else v + 1]),
                   "Dit is een %s: <b>%s</b>." % ("plussom" if op == "+" else "minsom", num(v)))

    sets = [
        ("Handig rekenen", [(snel, 10), (sprong, 10)]),
        ("Optellen", [(plus, 12), (kolom, 8)] if lv >= 5 else [(plus, 20)]),
        ("Aftrekken", [(min_, 12), (kolom, 8)] if lv >= 5 else [(min_, 20)]),
        ("Ontbrekende getallen", [(gat, 14), (sprong, 6)]),
        ("Verhaaltjessommen", [(verhaal, 14), (plus, 3), (min_, 3)]),
    ]
    T = {3: ("Optellen en aftrekken tot 100", "Optellen en aftrekken tot 100", "Sommen tot 100: over het tiental, handig rekenen met 9 en 19, ontbrekende getallen en verhaaltjessommen."),
         4: ("Optellen en aftrekken tot 1000", "Optellen en aftrekken tot 1000", "Optellen en aftrekken tot 1000: rijgen, splitsen, handig rekenen, ontbrekende getallen en verhaaltjessommen."),
         5: ("Cijferend optellen en aftrekken", "Cijferend optellen en aftrekken", "Optellen en aftrekken tot 10.000, ook onder elkaar (cijferend), met onthouden en lenen."),
         6: ("Optellen en aftrekken tot 100.000", "Optellen en aftrekken tot 100.000", "Optellen en aftrekken tot 100.000: cijferend, handig rekenen en verhaaltjessommen.")}[lv]
    exa = {3: (38, 25), 4: (467, 285), 5: (3758, 1465), 6: (46708, 18695)}[lv]
    return unit(OSLUG[lv], "G", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. 100 oefenvragen met uitleg en antwoorden om te printen." % (lv, T[0].lower()),
                "Reken plaats voor plaats", "Wordt een plaats 10 of meer, onthoud dan 1", sets,
                ["Bij optellen en aftrekken reken je plaats voor plaats: eenheden bij eenheden, tientallen bij tientallen.",
                 "Wordt een plaats bij optellen 10 of meer, dan onthoud je 1 voor de plaats links. Is bij aftrekken het cijfer boven te klein, dan leen je 1 van links.",
                 "Met getallen als 9, 99 of 999 reken je handig: eerst een rond getal, dan het verschil terug."],
                [("%s + %s = ?" % (num(exa[0]), num(exa[1])), ["Begin bij de eenheden.", "Onthoud steeds 1 als het 10 of meer wordt."], num(sum(exa))),
                 ("%s − %s = ?" % (num(sum(exa)), num(exa[1])), ["Begin bij de eenheden.", "Leen 1 van links als het bovenste cijfer te klein is."], num(exa[0]))],
                [["%s − %s = %s (kleinste van grootste)" % (num(52), num(27), num(35)), "52 − 27 = 25: leen 1 tiental"],
                 ["Onthouden vergeten: 38 + 25 = 53 wordt 513 of 53 zonder te onthouden", "8 + 5 = 13: schrijf 3, onthoud 1"],
                 ["Bij “… + 25 = 60” het antwoord 85", "Reken terug: 60 − 25 = 35"]],
                [("Wat betekent cijferend rekenen?", "Je zet de getallen onder elkaar, eenheden onder eenheden, en rekent kolom voor kolom van rechts naar links."),
                 ("Wanneer reken je handig in plaats van cijferend?", "Als er getallen als 9, 19 of 99 in de som zitten, of ronde getallen. Dan is uit het hoofd rekenen vaak sneller.")])


# ============================================================ Tafels
def tafels(lv):
    T = [1, 2, 3, 4, 5, 10] if lv == 4 else list(range(2, 11))

    def maal():
        a, b = ch(T), ri(1, 10)
        v = a * b
        return mcq("%d × %d = ?" % (b, a), num(v), nums([v + a, v - a if v > a else v + 2 * a, a + b, v + 1]),
                   "%d keer %d is <b>%d</b>." % (b, a, v))

    def deel():
        a, b = ch(T), ri(1, 10)
        if a == 1:
            return None
        v = a * b
        return mcq("%d : %d = ?" % (v, a), num(b), nums([b + 1, b - 1 if b > 1 else b + 2, v - a, a]),
                   "%d × %d = %d, dus %d : %d = <b>%d</b>." % (b, a, v, v, a, b))

    def gat():
        a, b = ch(T), ri(2, 10)
        v = a * b
        return mcq("… × %d = %d" % (a, v), num(b), nums([b + 1, b - 1, v - a, v + a]),
                   "%d × %d = %d. Het ontbrekende getal is <b>%d</b>." % (b, a, v, b))

    def groep():
        a, b = ch(T), ri(2, 10)
        if a == 1:
            return None
        it = ch([("doosjes", "eieren", "doosje"), ("zakjes", "snoepjes", "zakje"), ("rijen", "stoelen", "rij"), ("tafels", "kinderen", "tafel"), ("bakjes", "aardbeien", "bakje")])
        v = a * b
        if R.random() < 0.6:
            return mcq("Er zijn %d %s met elk %d %s. Hoeveel %s zijn dat samen?" % (b, it[0], a, it[1], it[1]), num(v), nums([a + b, v + a, v - a]),
                       "%d × %d = <b>%d</b>." % (b, a, v))
        return mcq("%d %s worden eerlijk verdeeld over %d %s. Hoeveel %s zijn er per %s?" % (v, it[1], a, it[0], it[1], it[2]),
                   num(b), nums([b + 1, v - a, b - 1 if b > 1 else b + 2]),
                   "%d : %d = <b>%d</b>." % (v, a, b))

    def dubbel():
        a, b = ch(T), ri(2, 10)
        if R.random() < 0.5:
            v = 2 * a * b
            return mcq("Je weet dat %d × %d = %d. Hoeveel is dan %d × %d?" % (b, a, a * b, 2 * b, a), num(v), nums([a * b + 2, a * b + a, v + a]),
                       "Twee keer zoveel groepjes geeft het dubbele: 2 × %d = <b>%d</b>." % (a * b, v))
        v = (b + 1) * a
        return mcq("Je weet dat %d × %d = %d. Hoeveel is dan %d × %d?" % (b, a, a * b, b + 1, a), num(v), nums([a * b + 1, v + a, a * b + b]),
                   "Eén groepje meer: %d + %d = <b>%d</b>." % (a * b, a, v))

    sets = [("Keersommen", [(maal, 20)]), ("Deelsommen", [(deel, 20)]), ("Ontbrekende getallen", [(gat, 14), (dubbel, 6)]),
            ("Handig met tafels", [(dubbel, 10), (maal, 5), (deel, 5)]), ("Verhaaltjessommen", [(groep, 16), (gat, 4)])]
    if lv == 4:
        title, short, std = "De tafels van 1 tot en met 5 en 10", "Tafels 1–5 en 10", "Betekenis van vermenigvuldigen en delen; de tafels van 1, 2, 3, 4, 5 en 10 uit het hoofd en in verhaaltjessommen."
    else:
        title, short, std = "Alle tafels tot en met 10", "Tafels tot 10", "De tafels van 1 tot en met 10 vlot gebruiken bij vermenigvuldigen en delen, ook met handige strategieën."
    return unit("tafels", "G", title, short, std,
                "Gratis rekenwerkbladen groep %d: %s. Keersommen, deelsommen, ontbrekende getallen en verhaaltjessommen, met antwoorden." % (lv, title.lower()),
                "Een keersom is groepjes van hetzelfde", "Een deelsom is een keersom achterstevoren", sets,
                ["Bij 4 × 5 heb je 4 groepjes van 5. Je kunt dat ook als herhaald optellen zien: 5 + 5 + 5 + 5 = 20.",
                 "Een deelsom hoort bij een keersom: 20 : 5 = 4, want 4 × 5 = 20.",
                 "Weet je een som niet? Gebruik een som die je wel kent: 6 × 7 is 5 × 7 en nog één keer 7."],
                [("6 × 4 = ?", ["6 groepjes van 4.", "5 × 4 = 20, nog één keer 4 erbij."], "24"),
                 ("35 : 5 = ?", ["Welk getal keer 5 is 35?", "7 × 5 = 35."], "7")],
                [["3 × 4 = 7 (opgeteld)", "3 × 4 = 12: 3 groepjes van 4"],
                 ["24 : 4 = 8", "24 : 4 = 6, want 6 × 4 = 24"],
                 ["0 × 5 = 5", "0 × 5 = 0: nul groepjes is niets"]],
                [("In welke volgorde leert mijn kind de tafels?", "Meestal eerst de tafels van 1, 2, 5 en 10, daarna 3 en 4 en tot slot 6, 7, 8 en 9."),
                 ("Hoe oefen je tafels het best?", "Kort en vaak: elke dag een paar minuten. Laat uw kind ook de deelsommen erbij zeggen.")])


# ============================================================ Vermenigvuldigen
def vermenigvuldigen(lv):
    def ab():
        if lv == 5:
            return ri(12, 99), ri(3, 9)
        if lv == 6:
            return ri(23, 99), ri(12, 49)
        if lv == 7:
            return ri(123, 899), ri(12, 69)
        return ri(1234, 8999), ri(23, 89)

    def som():
        a, b = ab()
        v = a * b
        if b >= 10:
            w = a * (b // 10) + a * (b % 10)
        else:
            w = (a // 10) * b * 10 + (a % 10) + b
        return mcq("%s × %s = ?" % (num(a), num(b)), num(v), nums([w, v + a, v - 10 * b if v > 10 * b else v + 10]),
                   "%s × %s = <b>%s</b>. Splits: %s." % (num(a), num(b), num(v),
                    "%s × %d + %s × %d" % (num(a), b // 10 * 10, num(a), b % 10) if b >= 10 else "%d × %d + %d × %d" % (a // 10 * 10, b, a % 10, b)))

    def nul():
        f = ch([10, 100, 1000]) if lv >= 6 else ch([10, 100])
        a = ri(2, 99) if lv <= 6 else ri(12, 999)
        k = ch([1, 2, 3, 4, 5, 6, 7, 8, 9]) * (1 if R.random() < 0.5 else f)
        if k == 1:
            k = f
        v = a * k
        return mcq("%s × %s = ?" % (num(a), num(k)), num(v), nums([v * 10, v // 10 if v % 10 == 0 else v + 10, a + k]),
                   "Reken eerst zonder nullen en zet de nullen er daarna achter: <b>%s</b>." % num(v))

    def splits():
        a, b = ab()
        if b < 10:
            t, e = a // 10 * 10, a % 10
            if e == 0:
                return None
            good = "%d × %d + %d × %d" % (t, b, e, b)
            return mcq("Welke splitsing hoort bij %d × %d?" % (a, b), good,
                       ["%d × %d + %d" % (t, b, e), "%d + %d × %d" % (t, e, b), "%d × %d × %d" % (t, e, b)],
                       "%d = %d + %d. Dus %d × %d = %s." % (a, t, e, a, b, good))
        t, e = b // 10 * 10, b % 10
        if e == 0:
            return None
        good = "%s × %d + %s × %d" % (num(a), t, num(a), e)
        return mcq("Welke splitsing hoort bij %s × %d?" % (num(a), b), good,
                   ["%s × %d + %d" % (num(a), t, e), "%s × %d + %d × %d" % (num(a), t, t, e), "%s × %d × %d" % (num(a), t, e)],
                   "%d = %d + %d. Vermenigvuldig %s met allebei en tel op." % (b, t, e, num(a)))

    def schat():
        a, b = ab()
        ra = round(a, -len(str(a)) + 1)
        rb = round(b, -len(str(b)) + 1) if b >= 10 else b
        v = ra * rb
        return mcq("Ongeveer hoeveel is %s × %s?" % (num(a), num(b)), num(v), nums([v * 10, v // 10, ra + rb]),
                   "Rond af: %s × %s = <b>%s</b>." % (num(ra), num(rb), num(v)))

    def verhaal():
        a, b = ab()
        sc = [("Een bus heeft %s stoelen. Er rijden %s bussen. Hoeveel stoelen zijn dat?", (ri(40, 60), ri(3, 9) if lv == 5 else ri(12, 25))),
              ("Een kaartje voor de dierentuin kost %s euro. Er gaan %s kinderen. Hoeveel euro is dat samen?", (ri(12, 25), ri(4, 9) if lv == 5 else ri(21, 35))),
              ("In een doos zitten %s stroopwafels. De winkel heeft %s dozen. Hoeveel stroopwafels zijn dat?", (a, b)),
              ("Een fietser rijdt %s kilometer per dag. Hoeveel kilometer is dat in %s dagen?", (ri(12, 45), ri(4, 9) if lv == 5 else ri(14, 30)))]
        t, (x, y) = ch(sc)
        v = x * y
        return mcq(t % (num(x), num(y)), num(v), nums([x + y, v + x, v - y * 10 if v > y * 10 else v + y]),
                   "%s × %s = <b>%s</b>." % (num(x), num(y), num(v)))

    sets = [("Keer 10, 100 en 1000", [(nul, 20)]), ("Splitsen", [(splits, 12), (som, 8)]), ("Vermenigvuldigen", [(som, 20)]),
            ("Schatten", [(schat, 14), (nul, 6)]), ("Verhaaltjessommen", [(verhaal, 16), (som, 4)])]
    T = {5: ("Vermenigvuldigen met grotere getallen", "Vermenigvuldigen", "Vermenigvuldigen van een getal onder de 100 met een getal onder de 10, keer 10 en 100, splitsen en schatten."),
         6: ("Vermenigvuldigen met twee cijfers", "Vermenigvuldigen", "Vermenigvuldigen van twee getallen van twee cijfers, keer 10, 100 en 1000, splitsen en schatten."),
         7: ("Cijferend vermenigvuldigen", "Cijferend vermenigvuldigen", "Cijferend vermenigvuldigen van drie cijfers keer twee cijfers, schatten en controleren."),
         8: ("Vermenigvuldigen met grote getallen", "Vermenigvuldigen", "Vermenigvuldigen van grote getallen, handig rekenen met nullen, schatten en verhaaltjessommen.")}[lv]
    return unit("vermenigvuldigen", "G", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. Splitsen, keer 10 en 100, schatten en verhaaltjessommen, 100 vragen met antwoorden." % (lv, T[0].lower()),
                "Splits het getal en tel de delen op", "Schat eerst, zo zie je of je antwoord kan", sets,
                ["Bij een grote keersom splits je één getal: 34 × 6 = 30 × 6 + 4 × 6.",
                 "Bij keer 10 of keer 100 reken je eerst zonder nullen en zet je de nullen er daarna achter.",
                 "Schat eerst met ronde getallen. Dan zie je of je antwoord ongeveer klopt."],
                [("34 × 6 = ?", ["30 × 6 = 180", "4 × 6 = 24", "180 + 24 = 204"], "204"),
                 ("23 × 15 = ?", ["23 × 10 = 230", "23 × 5 = 115", "230 + 115 = 345"], "345")],
                [["34 × 6 = 30 × 6 + 4 = 184", "Ook de 4 keer 6: 180 + 24 = 204"],
                 ["40 × 30 = 120", "4 × 3 = 12, twee nullen erachter: 1200"],
                 ["23 × 15 = 23 × 10 + 5 = 235", "23 × 10 + 23 × 5 = 230 + 115 = 345"]],
                [("Wat is cijferend vermenigvuldigen?", "Je zet de getallen onder elkaar en vermenigvuldigt cijfer voor cijfer, van rechts naar links, met onthouden."),
                 ("Waarom eerst schatten?", "Met een schatting zie je meteen of je een fout hebt gemaakt, bijvoorbeeld een nul te veel of te weinig.")])


# ============================================================ Delen
def delen(lv):
    def ab(rest=False):
        if lv == 4:
            d, q = ri(2, 5), ri(2, 10)
        elif lv == 5:
            d, q = ri(3, 9), ri(11, 30)
        elif lv == 6:
            d, q = ri(3, 9), ri(21, 160)
        else:
            d, q = ri(12, 45), ri(12, 99)
        r = ri(1, d - 1) if rest else 0
        return d, q, r

    def som():
        d, q, _ = ab()
        a = d * q
        return mcq("%s : %d = ?" % (num(a), d), num(q), nums([q + 1, q * 10 if lv > 4 else q + 2, q - 1, a - d]),
                   "%d × %s = %s, dus %s : %d = <b>%s</b>." % (d, num(q), num(a), num(a), d, num(q)))

    def rest():
        d, q, r = ab(True)
        a = d * q + r
        good = "%s rest %d" % (num(q), r)
        return mcq("%s : %d = ?" % (num(a), d), good, ["%s rest %d" % (num(q + 1), r), "%s rest %d" % (num(q), r + d if r + d < 10 else d - r if d - r != r else r + 1), "%s rest %d" % (num(q - 1), r + d)],
                   "%d × %s = %s. Er blijft %s − %s = %d over: <b>%s</b>." % (d, num(q), num(d * q), num(a), num(d * q), r, good))

    def nul():
        f = ch([10, 100]) if lv >= 5 else 10
        q = ri(2, 90)
        a = q * f
        return mcq("%s : %s = ?" % (num(a), num(f)), num(q), nums([q * 10, q // 10 if q % 10 == 0 else q + 1, a // 2]),
                   "Bij delen door %s vallen er %s nullen af: <b>%s</b>." % (num(f), "één" if f == 10 else "twee", num(q)))

    def check():
        d, q, _ = ab()
        a = d * q
        return mcq("Welke keersom hoort bij %s : %d = %s?" % (num(a), d, num(q)), "%s × %d = %s" % (num(q), d, num(a)),
                   ["%s + %d = %s" % (num(q), d, num(a)), "%s × %s = %d" % (num(a), num(q), d), "%s × %d = %s" % (num(q), d + 1, num(a))],
                   "Controleer een deelsom met een keersom: %s × %d = %s." % (num(q), d, num(a)))

    def verhaal():
        d, q, r = ab(R.random() < 0.4)
        a = d * q + r
        it = ch([("kinderen", "teams", "kinderen per team"), ("eieren", "doosjes", "eieren per doosje"), ("euro", "personen", "euro per persoon"),
                 ("tulpen", "vazen", "tulpen per vaas"), ("stoelen", "rijen", "stoelen per rij")])
        if r and it[0] in ("kinderen", "eieren", "stoelen"):
            v = q + 1
            return mcq("Er zijn %s %s. In elk van de %s passen er %d. Hoeveel %s zijn er minstens nodig?" % (num(a), it[0], it[1], d, it[1]),
                       num(v), nums([q, a - d, q + 2]),
                       "%s : %d = %s rest %d. Ook voor de laatste %d is er een plek nodig: <b>%s</b>." % (num(a), d, num(q), r, r, num(v)))
        if r:
            return None
        return mcq("%s %s worden eerlijk verdeeld over %d %s. Hoeveel %s?" % (num(a), it[0], d, it[1], it[2]),
                   num(q), nums([q + 1, a - d, q * 10 if q * 10 < a else q + 2]),
                   "%s : %d = <b>%s</b>." % (num(a), d, num(q)))

    import sys
    import calc_var as CV

    def cv(rest_, kinds):
        def gen(_):
            d, q, r = ab(rest_)
            return d * q + r, d
        return CV.wrap(mcq, CV.maker(CV.LiveR(sys.modules[__name__]), "nl", "div", gen, num, kinds))

    cv0 = cv(False, ("digit", "operand", "right", "estimate", "check"))
    cv1 = cv(True, ("digit", "right", "check"))
    sets = [("Delen door 10 en 100", [(nul, 20)]), ("Deelsommen", [(som, 13), (cv0, 7)]), ("Delen met rest", [(rest, 13), (cv1, 7)]),
            ("Controleren", [(check, 10), (som, 4), (cv0, 6)]), ("Verhaaltjessommen", [(verhaal, 16), (rest, 4)])]
    if lv == 4:
        sets[0] = ("Delen door 10 en met rest", [(nul, 10), (rest, 10)])
    T = {4: ("Delen en verdelen", "Delen", "Delen als eerlijk verdelen en als passen; deelsommen bij de tafels, delen met rest en verhaaltjessommen."),
         5: ("Delen met rest", "Delen met rest", "Delen van getallen tot 300 door een getal onder de 10, delen met rest en de rest gebruiken in een verhaaltje."),
         6: ("Delen met grotere getallen", "Delen", "Delen van getallen tot 1500 door een getal onder de 10, delen door 10 en 100, controleren met een keersom."),
         7: ("Staartdelen", "Staartdelen", "Delen door een getal van twee cijfers (staartdeling), delen met rest, schatten en controleren.")}[lv]
    return unit("delen" if lv != 7 else "staartdelen", "G", T[0], T[1], T[2],
                "Gratis rekenwerkbladen groep %d: %s. Deelsommen, rest, delen door 10 en 100 en verhaaltjessommen, met antwoorden." % (lv, T[0].lower()),
                "Delen is het omgekeerde van keer", "Controleer altijd met een keersom", sets,
                ["Bij delen verdeel je eerlijk of kijk je hoe vaak iets past. 24 : 6 = 4, want 4 × 6 = 24.",
                 "Past het niet precies, dan blijft er een rest over. De rest is altijd kleiner dan het getal waardoor je deelt.",
                 "In een verhaaltje bepaal je wat je met de rest doet: soms heb je één extra doos nodig."],
                [("57 : 6 = ?", ["9 × 6 = 54", "57 − 54 = 3"], "9 rest 3"),
                 ("29 kinderen, 4 per auto. Hoeveel auto's?", ["29 : 4 = 7 rest 1", "Het laatste kind moet ook mee."], "8 auto's")],
                [["57 : 6 = 9 rest 9", "De rest is kleiner dan 6: 9 rest 3"],
                 ["29 : 4 = 7 rest 1, dus 7 auto's", "Ook voor de rest is plek nodig: 8 auto's"],
                 ["600 : 10 = 6", "600 : 10 = 60 (één nul eraf)"]],
                [("Wat is een staartdeling?", "Een manier om grote deelsommen op te schrijven: je deelt stap voor stap en trekt telkens af wat je al hebt verdeeld."),
                 ("Hoe weet je of een deelsom goed is?", "Vermenigvuldig het antwoord met het getal waardoor je deelde en tel de rest erbij. Dan moet je het begingetal krijgen.")])
