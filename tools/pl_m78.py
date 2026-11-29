# -*- coding: utf-8 -*-
"""Polska / matematyka, klasy 7–8 – dodatkowe działy:
klasa 7: liczby wymierne i rozwinięcia dziesiętne, trójkąty i czworokąty, równania w zadaniach tekstowych;
klasa 8: przekształcanie wzorów, trójkąty o kątach 30°, 60°, 90° i 45°, 45°, 90°, odcinki w układzie współrzędnych, graniastosłupy – objętość i pole."""
import math
from fractions import Fraction as F
import pl_ml as L
from pl_common import pl as plw
from pl_ml import (ri, ch, unit, n, sgn, FR, lin, surd, sq, W, MI, TRIP, num, dec, fr, fi)

P2 = lambda u, v: "(%s; %s)" % (n(u), n(v))


def rozw(a, b):
    """a/b → rozwinięcie dziesiętne z okresem w nawiasie: 0,1(6)"""
    ip, r = divmod(a, b)
    digs, seen = [], {}
    while r and r not in seen:
        seen[r] = len(digs)
        r *= 10
        digs.append(str(r // b))
        r %= b
    s = num(ip)
    if not digs:
        return s
    if r:
        k = seen[r]
        return s + "," + "".join(digs[:k]) + "(" + "".join(digs[k:]) + ")"
    return s + "," + "".join(digs)


# ============================================================ klasa 7: liczby wymierne
def liczby_wymierne():
    def okres():
        b = ch([3, 6, 7, 9, 11, 12, 15, 18, 22, 27, 33, 37])
        a = ri(1, b - 1)
        if math.gcd(a, b) > 1:
            return None
        v = rozw(a, b)
        if "(" not in v:
            return None
        wr = [v.replace("(", "").replace(")", ""), rozw(a + 1, b) if math.gcd(a + 1, b) == 1 and a + 1 < b else rozw(a, b + 1), "0," + "".join(str(a)) + "(" + str(b) + ")", rozw(b, a * 10 + 1) if b < a * 10 + 1 else "0,(%d)" % a]
        return W("Zapisz ułamek %s w postaci rozwinięcia dziesiętnego." % fr(a, b), v, wr, "Dzielimy %d : %d. Cyfry zaczynają się powtarzać, okres piszemy w nawiasie: <b>%s</b>." % (a, b, v))

    def skonczone():
        good = [(a, b) for b in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50) for a in range(1, b) if math.gcd(a, b) == 1]
        bad = [(a, b) for b in (3, 6, 7, 9, 11, 12, 14, 15) for a in range(1, b) if math.gcd(a, b) == 1]
        if L.R.random() < 0.5:
            g = ch(good)
            bs = L.R.sample(bad, 3)
            opts = [g] + bs
            ans, wr, t, why = fr(*g), [fr(*x) for x in bs], "skończone", "Mianownik ma w rozkładzie tylko dwójki i piątki"
        else:
            g = ch(bad)
            bs = L.R.sample(good, 3)
            opts = [g] + bs
            ans, wr, t, why = fr(*g), [fr(*x) for x in bs], "nieskończone okresowe", "Mianownik ma w rozkładzie czynnik inny niż 2 i 5"
        o = [fr(*x) for x in opts]
        L.R.shuffle(o)
        return W("Który z ułamków %s ma rozwinięcie dziesiętne %s?" % (", ".join(o), t), ans, wr, "%s: %s = <b>%s</b>." % (why, ans, rozw(*g)))

    def zaokr():
        v = ri(10000, 999999) / 1000.0
        p = ch([0, 1, 2])
        r = round(v + 1e-9, p)
        names = {0: "do jedności", 1: "do części dziesiętnych", 2: "do części setnych"}
        wr = [dec(math.floor(v * 10 ** p) / 10 ** p, p) if dec(math.floor(v * 10 ** p) / 10 ** p, p) != dec(r, p) else dec(r + 10 ** -p, p), dec(round(v, p + 1), p + 1), dec(r + 10 ** -p, p), dec(round(v, max(p - 1, 0)) if p else round(v, -1), max(p - 1, 0))]
        return W("Zaokrąglij liczbę %s %s." % (dec(v, 3), names[p]), dec(r, p), wr,
                 "Patrzymy na cyfrę po miejscu zaokrąglenia: 5 lub więcej – zaokrąglamy w górę. Wynik: <b>%s</b>." % dec(r, p))

    def porown():
        xs = set()
        while len(xs) < 4:
            b = ch([2, 3, 4, 5, 6, 8, 9, 10])
            a = ri(-2 * b, 2 * b)
            if a == 0:
                continue
            xs.add(F(a, b))
        xs = sorted(xs)
        want = ch(["największa", "najmniejsza"])
        g = xs[-1] if want == "największa" else xs[0]
        sh = []
        for x in xs:
            sh.append(dec(float(x)) if x.denominator in (2, 4, 5, 8, 10) and L.R.random() < 0.5 else n(x))
        smap = dict(zip(xs, sh))
        opts = list(sh)
        L.R.shuffle(opts)
        return W("Która z liczb jest %s: %s?" % (want, "; ".join(opts)), smap[g], [smap[x] for x in xs if x != g],
                 "Zamieniamy na ułamki dziesiętne i porównujemy. Liczba %s: <b>%s</b>." % (want, smap[g]))

    def dzial():
        a, b = F(ri(-9, 9), ch([2, 3, 4, 5])), F(ri(-9, 9), ch([2, 3, 4, 6]))
        c = ri(-5, 5)
        if a == 0 or b == 0 or c == 0:
            return None
        op = ch(["+", "−", "·"])
        v = a + b if op == "+" else (a - b if op == "−" else a * b)
        v = v * c
        q = "(%s %s %s) · %s" % (n(a), op, sgn(b), sgn(c))
        wr = [(a - b if op == "+" else a + b) * c if op != "·" else (a + b) * c, -v, v + 1, (a + b * c) if op == "+" else v / 2]
        return W("Oblicz: %s" % q, n(v), [n(w) for w in wr if w != v],
                 "Najpierw nawias: %s, potem mnożenie przez %s: <b>%s</b>." % (n(v / c), sgn(c), n(v)))

    sets = [("Rozwinięcia okresowe", [(okres, 20)]), ("Rozwinięcia skończone i nieskończone", [(skonczone, 20)]), ("Zaokrąglanie", [(zaokr, 20)]), ("Porównywanie liczb wymiernych", [(porown, 20)]),
            ("Działania na liczbach wymiernych", [(dzial, 20)])]
    return unit("liczby-wymierne-i-rozwiniecia-dziesietne", "L", "Liczby wymierne i rozwinięcia dziesiętne", "Liczby wymierne",
                "Liczby wymierne dodatnie i ujemne, rozwinięcia dziesiętne skończone i nieskończone okresowe, zaokrąglanie, porównywanie i porządkowanie liczb wymiernych, działania na ułamkach zwykłych i dziesiętnych.",
                "Darmowe karty pracy z matematyki dla klasy 7: liczby wymierne – rozwinięcia okresowe, zaokrąglanie, porównywanie, działania. 100 zadań z odpowiedziami.",
                "1/3 = 0,(3)", "Mianownik tylko z 2 i 5 – rozwinięcie skończone", sets,
                ["Każdy ułamek zwykły można zamienić na dziesiętny, dzieląc licznik przez mianownik. Gdy cyfry się powtarzają, piszemy okres w nawiasie: 1/6 = 0,1(6).",
                 "Ułamek nieskracalny ma rozwinięcie skończone, gdy mianownik ma w rozkładzie tylko czynniki 2 i 5.",
                 "Zaokrąglając, patrzymy na pierwszą odrzucaną cyfrę: 0–4 – w dół, 5–9 – w górę."],
                [("5/12", ["5 : 12 = 0,41666…"], "0,41(6)"), ("3,1475 do setnych", ["trzecia cyfra po przecinku to 7"], "3,15")],
                [["0,(3) to liczba niewymierna", "Rozwinięcie okresowe to liczba wymierna: 0,(3) = 1/3"], ["−0,5 &lt; −0,7", "Na osi −0,5 leży bliżej zera, więc −0,5 &gt; −0,7"]],
                [("Jak zamienić 0,(3) na ułamek zwykły?", "To 1/3. Ogólnie 0,(a) = a/9, a 0,(ab) = ab/99."),
                 ("Która liczba ujemna jest większa?", "Ta, która leży bliżej zera, np. −2 &gt; −5.")])


# ============================================================ klasa 7: trójkąty i czworokąty
def trojkaty_czworokaty():
    def katy():
        r = ri(0, 2)
        if r == 0:
            a, b = ri(20, 80), ri(20, 80)
            if a + b >= 170:
                return None
            return W("Dwa kąty trójkąta mają %d° i %d°. Ile ma trzeci kąt?" % (a, b), "%d°" % (180 - a - b), ["%d°" % (a + b), "%d°" % (360 - a - b), "%d°" % abs(a - b) if a != b else "%d°" % (a + 5), "%d°" % (90 - a + b) if 0 < 90 - a + b < 180 and 90 - a + b != 180 - a - b else "%d°" % (180 - a - b + 10)],
                     "Suma kątów trójkąta to 180°: 180° − %d° − %d° = <b>%d°</b>." % (a, b, 180 - a - b))
        if r == 1:
            a = ri(30, 150)
            return W("W równoległoboku jeden kąt ma %d°. Ile mają kąty sąsiednie?" % a, "%d°" % (180 - a), ["%d°" % a, "%d°" % (360 - a), "%d°" % (90 - a) if a < 90 else "%d°" % (a - 90 + 5), "%s°" % n(F(a, 2))],
                     "Kąty sąsiednie w równoległoboku sumują się do 180°: <b>%d°</b>." % (180 - a))
        a = ri(20, 80)
        return W("W trójkącie równoramiennym kąt między ramionami ma %d°. Ile ma kąt przy podstawie?" % (180 - 2 * a), "%d°" % a, ["%d°" % (180 - a), "%d°" % (2 * a), "%d°" % (180 - 2 * a), "%d°" % (90 - a) if 90 - a != a else "%d°" % (a + 10)],
                 "(180° − %d°) : 2 = <b>%d°</b>." % (180 - 2 * a, a))

    def nierownosc():
        a, b, c = sorted([ri(1, 15), ri(1, 15), ri(1, 15)])
        ok = a + b > c
        return W("Czy z odcinków o długościach %d cm, %d cm i %d cm można zbudować trójkąt?" % tuple(L.R.sample([a, b, c], 3)), "tak" if ok else "nie", ["nie" if ok else "tak", "tylko prostokątny", "tylko równoramienny"],
                 "Najdłuższy bok %d cm musi być krótszy od sumy pozostałych: %d + %d = %d. %s" % (c, a, b, a + b, "Warunek spełniony – <b>tak</b>." if ok else "Warunek niespełniony – <b>nie</b>."))

    def pola():
        r = ri(0, 3)
        if r == 0:
            a, b, h = ri(3, 20), ri(2, 15), ri(2, 12)
            if a == b:
                return None
            v = F((a + b) * h, 2)
            return W("Oblicz pole trapezu o podstawach %d cm i %d cm oraz wysokości %d cm." % (a, b, h), "%s cm²" % n(v), ["%s cm²" % n(v * 2), "%s cm²" % num(a * b * h), "%s cm²" % num(a * h), "%s cm²" % n(v + h)],
                     "P = (a + b) · h : 2 = (%d + %d) · %d : 2 = <b>%s cm²</b>." % (a, b, h, n(v)))
        if r == 1:
            a, h = ri(3, 20), ri(2, 15)
            return W("Oblicz pole równoległoboku o boku %d cm i wysokości opuszczonej na ten bok %d cm." % (a, h), "%s cm²" % num(a * h), ["%s cm²" % n(F(a * h, 2)), "%s cm²" % num(2 * (a + h)), "%s cm²" % num(a + h), "%s cm²" % num(a * h * 2)],
                     "P = a · h = <b>%s cm²</b>." % num(a * h))
        if r == 2:
            d1, d2 = ri(2, 20), ri(2, 20)
            return W("Oblicz pole rombu o przekątnych %d cm i %d cm." % (d1, d2), "%s cm²" % n(F(d1 * d2, 2)), ["%s cm²" % num(d1 * d2), "%s cm²" % num(d1 + d2), "%s cm²" % n(F(d1 * d2, 4)), "%s cm²" % num(2 * (d1 + d2))],
                     "P = d₁ · d₂ : 2 = <b>%s cm²</b>." % n(F(d1 * d2, 2)))
        a, h = ri(2, 20), ri(2, 20)
        return W("Oblicz pole trójkąta o podstawie %d cm i wysokości %d cm." % (a, h), "%s cm²" % n(F(a * h, 2)), ["%s cm²" % num(a * h), "%s cm²" % num(a + h), "%s cm²" % n(F(a * h, 4)), "%s cm²" % n(F(a * h, 2) + 1)],
                 "P = a · h : 2 = <b>%s cm²</b>." % n(F(a * h, 2)))

    def odwr():
        r = ri(0, 1)
        if r == 0:
            a, b = ri(3, 15), ri(2, 12)
            if a == b:
                return None
            h = ri(2, 10)
            P = (a + b) * h
            if P % 2:
                return None
            return W("Trapez ma pole %d cm² i podstawy %d cm i %d cm. Ile ma wysokość?" % (P // 2, a, b), "%d cm" % h, ["%d cm" % (2 * h), "%s cm" % n(F(P // 2, a + b)) if F(P // 2, a + b) != h else "%d cm" % (h + 1), "%d cm" % (P // 2 - a - b) if P // 2 - a - b > 0 and P // 2 - a - b != h else "%d cm" % (h + 2), "%s cm" % n(F(P // 2, a))],
                     "P = (a + b) · h : 2, więc h = 2P : (a + b) = %d : %d = <b>%d cm</b>." % (P, a + b, h))
        a, h = ri(2, 15), ri(2, 15)
        return W("Trójkąt ma pole %s cm² i podstawę %d cm. Ile ma wysokość opuszczona na tę podstawę?" % (n(F(a * h, 2)), a), "%d cm" % h, ["%s cm" % n(F(h, 2)), "%s cm" % n(F(a * h, 2 * a) * 4) if F(a * h, 2 * a) * 4 != h else "%d cm" % (h + 1), "%s cm" % n(F(a * h, 2) - a) if F(a * h, 2) - a > 0 and F(a * h, 2) - a != h else "%d cm" % (h + 3), "%d cm" % (2 * h)],
                 "h = 2P : a = %s : %d = <b>%d cm</b>." % (num(a * h), a, h))

    sets = [("Kąty w trójkątach i czworokątach", [(katy, 20)]), ("Nierówność trójkąta", [(nierownosc, 20)]), ("Pola wielokątów", [(pola, 20)]), ("Wysokość z pola", [(odwr, 20)]),
            ("Wszystko razem", [(katy, 7), (pola, 7), (odwr, 6)])]
    return unit("trojkaty-i-czworokaty", "G", "Trójkąty i czworokąty: kąty i pola", "Trójkąty i czworokąty",
                "Suma kątów trójkąta, kąty w trójkącie równoramiennym i równoległoboku, nierówność trójkąta, pola trójkąta, równoległoboku, rombu i trapezu, obliczanie wysokości z pola.",
                "Darmowe karty pracy z matematyki dla klasy 7: trójkąty i czworokąty – kąty, nierówność trójkąta, pola trapezu, rombu i równoległoboku. 100 zadań z odpowiedziami.",
                "Trapez: P = (a + b) · h : 2", "Trójkąt: najdłuższy bok &lt; suma dwóch", sets,
                ["Suma kątów w trójkącie wynosi 180°, a w czworokącie 360°. W równoległoboku kąty sąsiednie sumują się do 180°.",
                 "Z trzech odcinków zbudujemy trójkąt, gdy najdłuższy jest krótszy od sumy dwóch pozostałych.",
                 "Pola: trójkąt a · h : 2, równoległobok a · h, romb d₁ · d₂ : 2, trapez (a + b) · h : 2."],
                [("Trapez 8 cm i 4 cm, h = 5 cm", ["(8 + 4) · 5 : 2"], "30 cm²"), ("Odcinki 3, 4, 8", ["3 + 4 = 7 &lt; 8"], "nie da się zbudować trójkąta")],
                [["Pole trapezu to (a + b) · h", "Trzeba podzielić przez 2"], ["W równoległoboku kąty sąsiednie są równe", "Równe są kąty przeciwległe; sąsiednie sumują się do 180°"]],
                [("Czy romb jest równoległobokiem?", "Tak. Romb to równoległobok, w którym wszystkie boki są równe."),
                 ("Jak policzyć wysokość, znając pole?", "Przekształć wzór: dla trójkąta h = 2P : a, dla trapezu h = 2P : (a + b).")])


# ============================================================ klasa 7: równania w zadaniach
def rownania_zadania():
    GIRLS = {"Zuzia": "Zuzi", "Julia": "Julii", "Ola": "Oli", "Maja": "Mai", "Lena": "Leny", "Hania": "Hani", "Ewa": "Ewy", "Kasia": "Kasi"}
    BOYS = {"Antek": "Antka", "Kuba": "Kuby", "Franek": "Franka", "Szymon": "Szymona", "Filip": "Filipa", "Tomek": "Tomka", "Igor": "Igora", "Bartek": "Bartka"}

    def wiek():
        g = ch(sorted(GIRLS))
        b = ch(sorted(BOYS))
        x = ri(5, 15)
        d = ri(2, 8)
        k = ch([2, 3])
        # brat (b) ma x lat, g ma x + d; za y lat ...
        if L.R.random() < 0.5:
            s = 2 * x + d
            return W("%s jest o %d lat%s starsza od %s. Razem mają %d %s. Ile lat ma %s?" % (g, d, "a" if d in (2, 3, 4) else "", BOYS[b], s, plw(s, "rok", "lata", "lat"), b), "%d" % x, ["%d" % (x + d), "%d" % (s // 2), "%d" % (x - 1), "%d" % (x + 1)] if s // 2 not in (x, x + d) else ["%d" % (x + d), "%d" % (x - 1), "%d" % (x + 1)],
                     "x + (x + %d) = %d, 2x = %d, <b>x = %d</b>." % (d, s, 2 * x, x))
        m = k * x
        return W("Mama jest %s razy starsza od %s. Razem mają %d %s. Ile lat ma %s?" % ({2: "dwa", 3: "trzy"}[k], GIRLS[g], m + x, plw(m + x, "rok", "lata", "lat"), g), "%d" % x, ["%d" % m, "%d" % ((m + x) // 2), "%d" % (x + k), "%d" % (x - 1)],
                 "x + %dx = %d, %dx = %d, <b>x = %d</b>." % (k, m + x, k + 1, m + x, x))

    def kupno():
        a, b = ch([3, 4, 5, 6]), ch([7, 8, 9, 12])
        k1, k2 = ri(2, 8), ri(2, 8)
        tot = a * k1 + b * k2
        return W("Kupiono %d zeszytów po %d zł i kilka długopisów po %d zł. Razem zapłacono %d zł. Ile kupiono długopisów?" % (k1, a, b, tot) if k1 >= 5 else "Kupiono %d zeszyty po %d zł i kilka długopisów po %d zł. Razem zapłacono %d zł. Ile kupiono długopisów?" % (k1, a, b, tot),
                 num(k2), [num(k2 + 1), num(k1), num(tot // b) if tot // b not in (k2, k2 + 1, k1) else num(k2 + 2), num(k2 - 1) if k2 > 1 else num(k2 + 3)],
                 "%d · %d + %dx = %d, %dx = %d, <b>x = %d</b>." % (k1, a, b, tot, b, b * k2, k2))

    def liczby_():
        r = ri(0, 2)
        if r == 0:
            x = ri(3, 40)
            k = ch([2, 3, 4, 5])
            c = ri(3, 30)
            return W("Gdy pewną liczbę pomnożymy przez %d i dodamy %d, otrzymamy %d. Jaka to liczba?" % (k, c, k * x + c), num(x), [num((k * x + c + c) // k) if (k * x + 2 * c) % k == 0 else num(x + 1), num(k * x), num(x + c) if x + c != x else num(x + 2), num(x - 1)],
                     "%dx + %d = %d, %dx = %d, <b>x = %d</b>." % (k, c, k * x + c, k, k * x, x))
        if r == 1:
            x = ri(5, 50)
            d = ri(2, 20)
            return W("Jedna liczba jest o %d większa od drugiej, a ich suma wynosi %d. Jaka jest mniejsza liczba?" % (d, 2 * x + d), num(x), [num(x + d), num((2 * x + d) // 2) if (2 * x + d) // 2 not in (x, x + d) else num(x + 1), num(x - d) if x - d > 0 else num(x + 2), num(2 * x)],
                     "x + (x + %d) = %d, <b>x = %d</b>." % (d, 2 * x + d, x))
        x = ri(10, 60)
        return W("Suma czterech kolejnych liczb parzystych wynosi %d. Jaka jest najmniejsza z nich?" % (4 * (2 * x) + 12), num(2 * x), [num(2 * x + 2), num((8 * x + 12) // 4), num(2 * x - 2), num(2 * x + 6)],
                 "x + (x + 2) + (x + 4) + (x + 6) = %d, 4x = %d, <b>x = %d</b>." % (8 * x + 12, 8 * x, 2 * x))

    def geom():
        r = ri(0, 1)
        if r == 0:
            a = ri(3, 30)
            d = ri(1, 10)
            o = 2 * (2 * a + d)
            return W("Obwód prostokąta wynosi %d cm. Jeden bok jest o %d cm dłuższy od drugiego. Ile ma dłuższy bok?" % (o, d), "%d cm" % (a + d), ["%d cm" % a, "%d cm" % (o // 4), "%d cm" % (o // 2 - d) if o // 2 - d != a + d else "%d cm" % (a + d + 1), "%d cm" % (a + 2 * d)] if o // 4 not in (a, a + d) else ["%d cm" % a, "%d cm" % (a + 2 * d), "%d cm" % (a + d + 1)],
                     "2x + 2(x + %d) = %d, x = %d, dłuższy bok: <b>%d cm</b>." % (d, o, a, a + d))
        a = ri(20, 70)
        return W("W trójkącie jeden kąt jest dwa razy większy od drugiego, a trzeci ma %d°. Ile ma najmniejszy kąt?" % (180 - 3 * a), "%d°" % a, ["%d°" % (2 * a), "%d°" % (180 - 3 * a) if 180 - 3 * a != a else "%d°" % (a + 5), "%d°" % (60), "%d°" % (a + 10)] if a != 60 else ["%d°" % (2 * a), "%d°" % (a + 10), "%d°" % (a - 10)],
                 "x + 2x + %d° = 180°, 3x = %d°, <b>x = %d°</b>." % (180 - 3 * a, 3 * a, a))

    def procentowe():
        c = ri(4, 40) * 10
        p = ch([10, 20, 25, 30, 40, 50])
        v = c * (100 - p) // 100
        if c * (100 - p) % 100:
            return None
        return W("Po obniżce o %d%% kurtka kosztuje %d zł. Ile kosztowała przed obniżką?" % (p, v), "%d zł" % c, ["%d zł" % (v + v * p // 100), "%d zł" % (v + p), "%d zł" % (c + 10), "%d zł" % (v * 2) if v * 2 != c else "%d zł" % (c - 10)],
                 "%s · x = %d, x = <b>%d zł</b>." % (dec((100 - p) / 100.0), v, c))

    sets = [("Zadania o wieku", [(wiek, 20)]), ("Zakupy", [(kupno, 20)]), ("Zadania o liczbach", [(liczby_, 20)]), ("Zadania geometryczne", [(geom, 20)]),
            ("Procenty w równaniach", [(procentowe, 14), (kupno, 6)])]
    return unit("rownania-w-zadaniach", "A", "Równania w zadaniach tekstowych", "Równania w zadaniach",
                "Zapisywanie treści zadań za pomocą równań pierwszego stopnia z jedną niewiadomą i ich rozwiązywanie: zadania o wieku, zakupach, liczbach, figurach i procentach; sprawdzanie rozwiązania z treścią zadania.",
                "Darmowe karty pracy z matematyki dla klasy 7: równania w zadaniach tekstowych – wiek, zakupy, liczby, figury, procenty. 100 zadań z odpowiedziami.",
                "Oznacz niewiadomą literą x", "Sprawdź wynik z treścią zadania", sets,
                ["Przeczytaj zadanie i oznacz literą x to, czego szukasz. Pozostałe wielkości zapisz za pomocą x.",
                 "Ułóż równanie, rozwiąż je i sprawdź, czy wynik pasuje do treści (np. wiek nie może być ujemny).",
                 "Kolejne liczby naturalne to x, x + 1, x + 2, a kolejne liczby parzyste – x, x + 2, x + 4."],
                [("Suma dwóch liczb to 30, jedna jest o 4 większa", ["x + (x + 4) = 30", "2x = 26"], "13 i 17"), ("Po obniżce o 20% cena to 80 zł", ["0,8x = 80"], "100 zł")],
                [["Obniżka o 20%: dodaję 20% do nowej ceny", "Nowa cena to 80% starej: 0,8x = nowa cena"], ["Kolejne liczby parzyste to x, x + 1", "To x, x + 2, x + 4"]],
                [("Jak zacząć zadanie tekstowe?", "Ustal, czego szukasz, i oznacz to literą. Potem zapisz pozostałe dane za pomocą tej litery."),
                 ("Po co sprawdzać wynik?", "Żeby wychwycić błąd w równaniu – wynik musi pasować do treści zadania.")])


# ============================================================ klasa 8: przekształcanie wzorów
def przeksztalcanie_wzorow():
    FORMS = [
        ("P = a · h", "a", FR("P", "h"), [FR("h", "P"), "P · h", "P − h"]),
        ("P = a · h", "h", FR("P", "a"), [FR("a", "P"), "P · a", "P − a"]),
        ("P = " + FR("a · h", "2"), "h", FR("2P", "a"), [FR("P", "2a"), FR("a", "2P"), "2P · a"]),
        ("P = " + FR("a · h", "2"), "a", FR("2P", "h"), [FR("P", "2h"), FR("h", "2P"), "2P − h"]),
        ("s = v · t", "t", FR("s", "v"), [FR("v", "s"), "s · v", "s − v"]),
        ("s = v · t", "v", FR("s", "t"), [FR("t", "s"), "s · t", "s − t"]),
        ("V = a · b · c", "c", FR("V", "ab"), [FR("ab", "V"), "V · ab", "V − ab"]),
        ("Ob = 2a + 2b", "a", FR("Ob − 2b", "2"), [FR("Ob", "2") + " − 2b", "Ob − 2b", FR("Ob + 2b", "2")]),
        ("P = " + FR("(a + b) · h", "2"), "h", FR("2P", "a + b"), [FR("P", "2(a + b)"), FR("2P", "a") + " + b", "2P − a − b"]),
        ("y = ax + b", "x", FR("y − b", "a"), [FR("y", "a") + " − b", FR("y + b", "a"), "(y − b) · a"]),
        ("y = ax + b", "b", "y − ax", ["y + ax", "ax − y", FR("y", "ax")]),
        ("d = " + FR("m", "V"), "m", "d · V", [FR("d", "V"), FR("V", "d"), "d + V"]),
        ("d = " + FR("m", "V"), "V", FR("m", "d"), [FR("d", "m"), "m · d", "m − d"]),
        ("F = m · a", "a", FR("F", "m"), [FR("m", "F"), "F · m", "F − m"]),
        ("P = πr²", "r²", FR("P", "π"), [FR("π", "P"), "P · π", "P − π"]),
        ("E = m · g · h", "h", FR("E", "mg"), [FR("mg", "E"), "E · mg", "E − mg"]),
        ("v = " + FR("s", "t"), "t", FR("s", "v"), [FR("v", "s"), "s · v", "v − s"]),
        ("v = " + FR("s", "t"), "s", "v · t", [FR("v", "t"), FR("t", "v"), "v + t"]),
        ("c = " + FR("a + b", "2"), "a", "2c − b", ["c − b", FR("c", "2") + " − b", "2c + b"]),
        ("U = R · I", "I", FR("U", "R"), [FR("R", "U"), "U · R", "U − R"]),
        ("W = F · s", "s", FR("W", "F"), [FR("F", "W"), "W · F", "W − F"]),
        ("P = 2πr", "r", FR("P", "2π"), [FR("2π", "P"), "2πP", FR("P", "π")]),
    ]

    def przekszt():
        f, v, ans, wr = ch(FORMS)
        return W("Ze wzoru %s wyznacz %s." % (f, v), v + " = " + ans, [v + " = " + w for w in wr], "Przenosimy wyrazy i dzielimy obie strony tak, aby %s zostało samo: <b>%s = %s</b>." % (v, v, ans))

    def podst():
        r = ri(0, 4)
        if r == 0:
            a, h = ri(2, 20), ri(2, 20)
            P = a * h
            if P % 2:
                return None
            return W("Ze wzoru P = %s oblicz h, gdy P = %d i a = %d." % (FR("a · h", "2"), P // 2, a), "h = %d" % h, ["h = %s" % n(F(P // 2, a)), "h = %d" % (P // 2 * a), "h = %d" % (P // 2 - a) if P // 2 - a > 0 and P // 2 - a != h else "h = %d" % (h + 1), "h = %d" % (2 * h)],
                     "h = 2P : a = %d : %d = <b>%d</b>." % (P, a, h))
        if r == 1:
            v, t = ri(2, 30), ri(2, 12)
            return W("Ze wzoru s = v · t oblicz t, gdy s = %d km i v = %d km/h." % (v * t, v), "t = %d h" % t, ["t = %d h" % (v * t * v), "t = %d h" % (v * t - v), "t = %s h" % n(F(v, v * t)), "t = %d h" % (t + 1)],
                     "t = s : v = %d : %d = <b>%d h</b>." % (v * t, v, t))
        if r == 2:
            a, x, b = ri(2, 9), ri(-9, 9), ri(-12, 12)
            y = a * x + b
            return W("Ze wzoru y = ax + b oblicz x, gdy y = %s, a = %d i b = %s." % (num(y), a, num(b)), "x = %s" % num(x), ["x = %s" % n(F(y + b, a)) if F(y + b, a) != x else "x = %s" % num(x + 1), "x = %s" % n(F(y, a) - b) if F(y, a) - b != x else "x = %s" % num(x - 1), "x = %s" % num(a * y + b), "x = %s" % num(-x) if x else "x = 2"],
                     "x = (y − b) : a = (%s − %s) : %d = <b>%s</b>." % (num(y), sgn(b), a, num(x)))
        if r == 3:
            o, b = 2 * ri(10, 60), ri(2, 20)
            a = o // 2 - b
            if a <= 0:
                return None
            return W("Ze wzoru Ob = 2a + 2b oblicz a, gdy Ob = %d cm i b = %d cm." % (o, b), "a = %d cm" % a, ["a = %d cm" % (o - 2 * b), "a = %d cm" % (o // 2 + b), "a = %d cm" % (o // 2), "a = %d cm" % (a + 2)] if o - 2 * b != a else ["a = %d cm" % (o // 2 + b), "a = %d cm" % (a + 2), "a = %d cm" % (a - 1)],
                     "a = (Ob − 2b) : 2 = (%d − %d) : 2 = <b>%d cm</b>." % (o, 2 * b, a))
        m, V = ri(2, 40), ch([2, 4, 5, 8, 10])
        return W("Ze wzoru d = m : V oblicz m, gdy d = %d g/cm³ i V = %d cm³." % (m, V), "m = %d g" % (m * V), ["m = %s g" % n(F(m, V)), "m = %s g" % n(F(V, m)), "m = %d g" % (m + V), "m = %d g" % (m * V * 2)],
                 "m = d · V = %d · %d = <b>%d g</b>." % (m, V, m * V))

    sets = [("Wyznaczanie zmiennej ze wzoru", [(przekszt, 11), (podst, 9)]), ("Wzory geometryczne", [(przekszt, 6), (podst, 14)]), ("Obliczenia ze wzorów", [(podst, 20)]),
            ("Wzory z fizyki", [(przekszt, 3), (podst, 17)]), ("Wszystko razem", [(podst, 20)])]
    return unit("przeksztalcanie-wzorow", "A", "Przekształcanie wzorów", "Przekształcanie wzorów",
                "Przekształcanie wzorów matematycznych, geometrycznych i fizycznych w celu wyznaczenia wskazanej wielkości, obliczanie wartości wielkości ze wzoru po podstawieniu danych.",
                "Darmowe karty pracy z matematyki dla klasy 8: przekształcanie wzorów – wyznaczanie zmiennej, wzory na pole, prędkość, gęstość. 100 zadań z odpowiedziami.",
                "Przekształcaj jak równanie", "Co mnoży – przenieś dzieląc", sets,
                ["Wzór przekształcamy jak równanie: wykonujemy to samo działanie po obu stronach.",
                 "Jeśli szukana wielkość jest mnożona przez liczbę lub literę, dzielimy przez nią obie strony. Jeśli jest dzielona – mnożymy.",
                 "Najpierw przenosimy składniki (dodawanie i odejmowanie), potem czynniki (mnożenie i dzielenie)."],
                [("P = a · h : 2, wyznacz h", ["2P = a · h", "h = 2P : a"], "h = 2P/a"), ("y = 3x + 6, wyznacz x", ["3x = y − 6"], "x = (y − 6)/3")],
                [["Z s = vt: t = v : s", "t = s : v"], ["Z y = ax + b: x = y : a − b", "Najpierw odejmujemy b, potem dzielimy: x = (y − b) : a"]],
                [("Po co przekształcać wzory?", "Żeby obliczyć inną wielkość, np. czas z drogi i prędkości albo wysokość z pola."),
                 ("Jak sprawdzić, czy przekształcenie jest dobre?", "Podstaw liczby do obu wersji wzoru – wyniki muszą się zgadzać.")])


# ============================================================ klasa 8: trójkąty szczególne
def trojkaty_szczegolne():
    def t30():
        r = ri(0, 3)
        a = ri(1, 12)
        if r == 0:
            return W("W trójkącie o kątach 30°, 60°, 90° krótsza przyprostokątna ma %d cm. Ile ma przeciwprostokątna?" % a, "%d cm" % (2 * a), ["%s cm" % surd(a, 3), "%s cm" % surd(a, 2), "%d cm" % (3 * a), "%s cm" % surd(2 * a, 3)],
                     "Przeciwprostokątna jest dwa razy dłuższa od krótszej przyprostokątnej: <b>%d cm</b>." % (2 * a))
        if r == 1:
            return W("W trójkącie o kątach 30°, 60°, 90° krótsza przyprostokątna ma %d cm. Ile ma dłuższa przyprostokątna?" % a, "%s cm" % surd(a, 3), ["%d cm" % (2 * a), "%s cm" % surd(a, 2), "%s cm" % surd(2 * a, 3), "%d cm" % (a + 1)],
                     "Dłuższa przyprostokątna to a√3: <b>%s cm</b>." % surd(a, 3))
        if r == 2:
            c = 2 * a
            return W("W trójkącie o kątach 30°, 60°, 90° przeciwprostokątna ma %d cm. Ile ma przyprostokątna leżąca naprzeciw kąta 30°?" % c, "%d cm" % a, ["%s cm" % surd(a, 3), "%d cm" % c, "%s cm" % surd(a, 2), "%d cm" % (c - 1)],
                     "Naprzeciw kąta 30° leży bok o połowę krótszy od przeciwprostokątnej: <b>%d cm</b>." % a)
        return W("W trójkącie o kątach 30°, 60°, 90° dłuższa przyprostokątna ma %s cm. Ile ma krótsza przyprostokątna?" % surd(a, 3), "%d cm" % a, ["%s cm" % surd(a, 3), "%d cm" % (2 * a), "%d cm" % (3 * a), "%s cm" % surd(a, 2)],
                 "a√3 = %s, więc a = <b>%d cm</b>." % (surd(a, 3), a))

    def t45():
        a = ri(1, 14)
        r = ri(0, 2)
        if r == 0:
            return W("W trójkącie prostokątnym równoramiennym przyprostokątne mają %d cm. Ile ma przeciwprostokątna?" % a, "%s cm" % surd(a, 2), ["%d cm" % (2 * a), "%s cm" % surd(a, 3), "%d cm" % (a + 1), "%s cm" % surd(2 * a, 2)],
                     "Przeciwprostokątna to a√2: <b>%s cm</b>." % surd(a, 2))
        if r == 1:
            return W("W trójkącie prostokątnym równoramiennym przeciwprostokątna ma %s cm. Ile mają przyprostokątne?" % surd(a, 2), "%d cm" % a, ["%s cm" % surd(a, 2), "%d cm" % (2 * a), "%s cm" % n(F(a, 2)), "%s cm" % surd(a, 3)],
                     "a√2 = %s, więc a = <b>%d cm</b>." % (surd(a, 2), a))
        return W("Kwadrat ma przekątną %s cm. Ile ma bok?" % surd(a, 2), "%d cm" % a, ["%s cm" % surd(a, 2), "%d cm" % (2 * a), "%s cm" % n(F(a, 2)), "%d cm" % (a + 2)],
                 "d = a√2, więc a = <b>%d cm</b>." % a)

    def rownoboczny():
        a = 2 * ri(1, 10)
        r = ri(0, 2)
        if r == 0:
            return W("Oblicz wysokość trójkąta równobocznego o boku %d cm." % a, "%s cm" % surd(a // 2, 3), ["%s cm" % surd(a, 3), "%d cm" % (a // 2), "%s cm" % surd(a // 2, 2), "%d cm" % a],
                     "h = a√3 : 2 = <b>%s cm</b>." % surd(a // 2, 3))
        if r == 1:
            v = F(a * a, 4)
            return W("Oblicz pole trójkąta równobocznego o boku %d cm." % a, "%s cm²" % ((n(v) if v != 1 else "") + "√3"), ["%s cm²" % ((n(v * 2) if v * 2 != 1 else "") + "√3"), "%s cm²" % num(a * a), "%s cm²" % ((n(v) if v != 1 else "") + "√2"), "%s cm²" % n(v)],
                     "P = a²√3 : 4 = <b>%s cm²</b>." % ((n(v) if v != 1 else "") + "√3"))
        h = a // 2
        return W("Wysokość trójkąta równobocznego ma %s cm. Ile ma jego bok?" % surd(h, 3), "%d cm" % a, ["%d cm" % h, "%s cm" % surd(a, 3), "%d cm" % (3 * h), "%s cm" % surd(h, 2)],
                 "h = a√3 : 2, więc a = 2h : √3 = <b>%d cm</b>." % a)

    def zad():
        r = ri(0, 2)
        if r == 0:
            L_ = 2 * ri(2, 8)
            return W("Drabina o długości %d m tworzy z ziemią kąt 60°. Jak daleko od ściany stoi jej dolny koniec?" % L_, "%d m" % (L_ // 2), ["%s m" % surd(L_ // 2, 3), "%d m" % L_, "%s m" % surd(L_ // 2, 2), "%d m" % (L_ // 2 + 1)],
                     "Przy kącie 60° bok przyległy to połowa przeciwprostokątnej: <b>%d m</b>." % (L_ // 2))
        if r == 1:
            a = ri(2, 12)
            return W("Romb o boku %d cm ma kąt ostry 60°. Ile ma krótsza przekątna?" % a, "%d cm" % a, ["%s cm" % surd(a, 3), "%d cm" % (2 * a), "%s cm" % surd(a, 2), "%s cm" % n(F(a, 2))],
                     "Krótsza przekątna dzieli romb na dwa trójkąty równoboczne, więc ma <b>%d cm</b>." % a)
        a = ri(2, 12)
        return W("Prostokąt ma bok %d cm, a przekątna tworzy z tym bokiem kąt 45°. Ile ma przekątna?" % a, "%s cm" % surd(a, 2), ["%d cm" % (2 * a), "%s cm" % surd(a, 3), "%d cm" % a, "%s cm" % surd(2 * a, 2)],
                 "Prostokąt jest kwadratem, więc d = a√2 = <b>%s cm</b>." % surd(a, 2))

    sets = [("Trójkąt 30°, 60°, 90°", [(t30, 20)]), ("Trójkąt 45°, 45°, 90°", [(t45, 20)]), ("Trójkąt równoboczny", [(rownoboczny, 20)]), ("Zadania praktyczne", [(zad, 20)]),
            ("Wszystko razem", [(t30, 7), (t45, 7), (rownoboczny, 6)])]
    return unit("trojkaty-szczegolne", "G", "Trójkąty o kątach 30°, 60°, 90° i 45°, 45°, 90°", "Trójkąty szczególne",
                "Zależności między bokami w trójkątach prostokątnych o kątach 30°, 60°, 90° i 45°, 45°, 90°, wysokość i pole trójkąta równobocznego, przekątna kwadratu, zastosowania w zadaniach.",
                "Darmowe karty pracy z matematyki dla klasy 8: trójkąty o kątach 30°, 60°, 90° i 45°, 45°, 90°, trójkąt równoboczny, przekątna kwadratu. 100 zadań z odpowiedziami.",
                "30°, 60°, 90°: boki a, a√3, 2a", "45°, 45°, 90°: boki a, a, a√2", sets,
                ["W trójkącie o kątach 30°, 60°, 90° przeciwprostokątna jest dwa razy dłuższa od krótszej przyprostokątnej, a dłuższa przyprostokątna ma długość a√3.",
                 "Trójkąt prostokątny równoramienny ma kąty 45°, 45°, 90°. Przy przyprostokątnych a przeciwprostokątna ma a√2 – tyle samo co przekątna kwadratu o boku a.",
                 "Wysokość trójkąta równobocznego dzieli go na dwa trójkąty 30°, 60°, 90°: h = a√3 : 2, P = a²√3 : 4."],
                [("Trójkąt 30°, 60°, 90°, krótsza przyprostokątna 5", ["przeciwprostokątna 10", "dłuższa 5√3"], "10 i 5√3"), ("Kwadrat o boku 7", ["d = 7√2"], "7√2")],
                [["Naprzeciw 30° jest dłuższa przyprostokątna", "Naprzeciw najmniejszego kąta leży najkrótszy bok"], ["Przekątna kwadratu to 2a", "Przekątna kwadratu to a√2"]],
                [("Skąd się bierze a√3?", "Z twierdzenia Pitagorasa: (2a)² − a² = 3a², więc dłuższa przyprostokątna to a√3."),
                 ("Gdzie spotyka się trójkąty 30°, 60°, 90°?", "W trójkątach równobocznych i sześciokątach foremnych – ich wysokości tworzą takie trójkąty.")])


# ============================================================ klasa 8: odcinki w układzie współrzędnych
def odcinki_uklad():
    def os_():
        x1, y1 = ri(-9, 9), ri(-9, 9)
        d = ri(1, 15)
        if L.R.random() < 0.5:
            x2, y2 = x1 + d * ch([1, -1]), y1
        else:
            x2, y2 = x1, y1 + d * ch([1, -1])
        return W("Oblicz długość odcinka AB, gdy A = %s i B = %s." % (P2(x1, y1), P2(x2, y2)), num(d), [num(abs(x1 + x2) + abs(y1 + y2)) if abs(x1 + x2) + abs(y1 + y2) != d else num(d + 1), num(d + 1), num(2 * d), num(abs(x2) + abs(y2)) if abs(x2) + abs(y2) not in (d, d + 1, 2 * d) else num(d + 3)],
                 "Odcinek jest równoległy do osi, więc jego długość to różnica współrzędnych: <b>%d</b>." % d)

    def pit():
        a, b, c = ch(TRIP[:5])
        x1, y1 = ri(-6, 6), ri(-6, 6)
        dx, dy = a * ch([1, -1]), b * ch([1, -1])
        if L.R.random() < 0.5:
            dx, dy = dy, dx
        x2, y2 = x1 + dx, y1 + dy
        return W("Oblicz długość odcinka o końcach %s i %s." % (P2(x1, y1), P2(x2, y2)), num(c), [num(a + b), num(c + 1), num(a * a + b * b), num(abs(b - a)) if abs(b - a) not in (c, c + 1) else num(c + 2)],
                 "Różnice współrzędnych: %d i %d. Z twierdzenia Pitagorasa: √(%d + %d) = <b>%d</b>." % (abs(dx), abs(dy), dx * dx, dy * dy, c))

    def srodek():
        x1, y1 = ri(-9, 9), ri(-9, 9)
        x2, y2 = x1 + 2 * ri(-6, 6), y1 + 2 * ri(-6, 6)
        if (x1, y1) == (x2, y2):
            return None
        S = ((x1 + x2) // 2, (y1 + y2) // 2)
        return W("Wyznacz środek odcinka o końcach A = %s i B = %s." % (P2(x1, y1), P2(x2, y2)), P2(*S), [P2(x1 + x2, y1 + y2), P2((x2 - x1) // 2, (y2 - y1) // 2), P2(S[1], S[0]) if S[0] != S[1] else P2(S[0] + 1, S[1]), P2(-S[0], S[1]) if S[0] else P2(S[0], S[1] + 1)],
                 "Środek ma współrzędne będące średnimi: ((%s + %s) : 2; (%s + %s) : 2) = <b>%s</b>." % (num(x1), sgn(x2), num(y1), sgn(y2), P2(*S)))

    def figury():
        r = ri(0, 1)
        if r == 0:
            x1, y1 = ri(-8, 2), ri(-8, 2)
            w, h = ri(2, 9), ri(2, 9)
            return W("Prostokąt ma wierzchołki %s, %s, %s i %s. Oblicz jego pole." % (P2(x1, y1), P2(x1 + w, y1), P2(x1 + w, y1 + h), P2(x1, y1 + h)), num(w * h), [num(2 * (w + h)), num(w + h), num(w * h * 2), num((w + 1) * (h + 1))],
                     "Boki mają długość %d i %d, pole: %d · %d = <b>%s</b>." % (w, h, w, h, num(w * h)))
        x1, y1 = ri(-8, 2), ri(-8, 2)
        w, h = ri(2, 10), ri(2, 10)
        v = F(w * h, 2)
        return W("Trójkąt ma wierzchołki %s, %s i %s. Oblicz jego pole." % (P2(x1, y1), P2(x1 + w, y1), P2(x1, y1 + h)), n(v), [num(w * h), n(v + 1), num(w + h), n(v * 2 + 1)],
                 "To trójkąt prostokątny o przyprostokątnych %d i %d: P = %d · %d : 2 = <b>%s</b>." % (w, h, w, h, n(v)))

    sets = [("Odcinki równoległe do osi", [(os_, 20)]), ("Długość odcinka z twierdzenia Pitagorasa", [(pit, 20)]), ("Środek odcinka", [(srodek, 20)]), ("Pola figur w układzie", [(figury, 20)]),
            ("Wszystko razem", [(os_, 6), (pit, 7), (srodek, 7)])]
    return unit("odcinki-w-ukladzie-wspolrzednych", "G", "Odcinki w układzie współrzędnych", "Odcinki w układzie współrzędnych",
                "Długość odcinka równoległego do osi i dowolnego odcinka (z twierdzenia Pitagorasa), współrzędne środka odcinka, pola wielokątów o wierzchołkach w punktach kratowych.",
                "Darmowe karty pracy z matematyki dla klasy 8: odcinki w układzie współrzędnych – długość, środek odcinka, pola figur. 100 zadań z odpowiedziami.",
                "Długość: √(Δx² + Δy²)", "Środek: średnie współrzędnych", sets,
                ["Gdy odcinek jest równoległy do osi, jego długość to różnica jednej pary współrzędnych.",
                 "Dla dowolnego odcinka rysujemy trójkąt prostokątny o przyprostokątnych równych różnicom współrzędnych i stosujemy twierdzenie Pitagorasa.",
                 "Środek odcinka AB ma współrzędne będące średnimi arytmetycznymi współrzędnych końców."],
                [("A = (1; 2), B = (4; 6)", ["różnice 3 i 4", "√(9 + 16)"], "5"), ("A = (−2; 4), B = (6; 0)", ["(−2 + 6) : 2 = 2", "(4 + 0) : 2 = 2"], "S = (2; 2)")],
                [["Długość to suma różnic współrzędnych", "To przeciwprostokątna: √(Δx² + Δy²)"], ["Środek to różnica współrzędnych", "Środek to średnia: (x₁ + x₂) : 2"]],
                [("Do czego służy twierdzenie Pitagorasa w układzie współrzędnych?", "Do obliczania odległości między punktami, gdy odcinek nie jest równoległy do osi."),
                 ("Jak policzyć pole trójkąta na kratkach?", "Gdy dwa boki leżą wzdłuż linii siatki, to trójkąt prostokątny: P = a · b : 2.")])


# ============================================================ klasa 8: graniastosłupy
def graniastoslupy8():
    def prost():
        a, b, c, d = ch([(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9), (3, 4, 12, 13), (2, 4, 4, 6), (6, 6, 7, 11)])
        k = ri(1, 2)
        a, b, c, d = a * k, b * k, c * k, d * k
        if L.R.random() < 0.5:
            return W("Prostopadłościan ma krawędzie %d cm, %d cm i %d cm. Ile ma jego przekątna?" % (a, b, c), "%d cm" % d, ["%d cm" % (a + b + c), "%s cm" % sq(a * a + b * b), "%d cm" % (d + 1), "%s cm" % sq(a * a + c * c)],
                     "d = √(%d + %d + %d) = √%d = <b>%d cm</b>." % (a * a, b * b, c * c, d * d, d))
        return W("Ile ma przekątna podstawy prostopadłościanu o krawędziach podstawy %d cm i %d cm?" % (a, b), "%s cm" % sq(a * a + b * b), ["%d cm" % (a + b), "%s cm" % sq(a * a + b * b + c * c), "%s cm" % sq(abs(a * a - b * b) or 2), "%d cm" % (a * b)],
                 "d = √(%d + %d) = <b>%s cm</b>." % (a * a, b * b, sq(a * a + b * b)))

    def objetosc():
        r = ri(0, 2)
        if r == 0:
            a, h = ri(2, 12), ri(2, 15)
            return W("Graniastosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz jego objętość." % (a, h), "%s cm³" % num(a * a * h), ["%s cm³" % num(4 * a * h), "%s cm³" % num(a * h), "%s cm³" % num(2 * a * a + 4 * a * h), "%s cm³" % n(F(a * a * h, 3))],
                     "V = a² · h = %d · %d = <b>%s cm³</b>." % (a * a, h, num(a * a * h)))
        if r == 1:
            p, q, h = ri(2, 12), ri(2, 12), ri(2, 15)
            v = F(p * q, 2) * h
            return W("Graniastosłup prosty ma w podstawie trójkąt prostokątny o przyprostokątnych %d cm i %d cm. Wysokość graniastosłupa to %d cm. Oblicz objętość." % (p, q, h), "%s cm³" % n(v), ["%s cm³" % num(p * q * h), "%s cm³" % n(v / 3), "%s cm³" % num(p + q + h), "%s cm³" % n(v + h)],
                     "V = P<sub>p</sub> · h = (%d · %d : 2) · %d = <b>%s cm³</b>." % (p, q, h, n(v)))
        a = 2 * ri(1, 6)
        h = ri(2, 12)
        v = F(a * a, 4) * h
        return W("Graniastosłup prawidłowy trójkątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz jego objętość." % (a, h), "%s√3 cm³" % n(v), ["%s√3 cm³" % n(v * 2), "%s cm³" % num(a * a * h), "%s√2 cm³" % n(v), "%s√3 cm³" % n(v / 2) if v / 2 != 1 else "√3 cm³"],
                 "P<sub>p</sub> = %d²√3 : 4 = %s√3, V = %s√3 · %d = <b>%s√3 cm³</b>." % (a, n(F(a * a, 4)), n(F(a * a, 4)), h, n(v)))

    def pole():
        r = ri(0, 1)
        if r == 0:
            a, h = ri(2, 12), ri(2, 15)
            P = 2 * a * a + 4 * a * h
            return W("Oblicz pole powierzchni całkowitej graniastosłupa prawidłowego czworokątnego o krawędzi podstawy %d cm i wysokości %d cm." % (a, h), "%s cm²" % num(P), ["%s cm²" % num(a * a * h), "%s cm²" % num(4 * a * h), "%s cm²" % num(a * a + 4 * a * h), "%s cm²" % num(2 * a * a + 2 * a * h)],
                     "P = 2a² + 4ah = %d + %d = <b>%s cm²</b>." % (2 * a * a, 4 * a * h, num(P)))
        a, b, c = ch([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)])
        h = ri(2, 12)
        P = a * b + (a + b + c) * h
        return W("Graniastosłup prosty ma w podstawie trójkąt prostokątny o bokach %d cm, %d cm i %d cm. Wysokość graniastosłupa to %d cm. Oblicz pole powierzchni całkowitej." % (a, b, c, h), "%s cm²" % num(P), ["%s cm²" % num(a * b // 2 + (a + b + c) * h), "%s cm²" % num((a + b + c) * h), "%s cm²" % num(a * b * h // 2), "%s cm²" % num(P + a * b)],
                 "2 · P<sub>p</sub> = 2 · %d = %d, P<sub>b</sub> = %d · %d = %d, razem <b>%s cm²</b>." % (a * b // 2, a * b, a + b + c, h, (a + b + c) * h, num(P)))

    def zad():
        r = ri(0, 1)
        if r == 0:
            a, b, c = ri(2, 8) * 10, ri(2, 6) * 10, ri(2, 6) * 10
            V = a * b * c
            return W("Akwarium ma wymiary %d cm × %d cm × %d cm. Ile litrów wody się w nim zmieści?" % (a, b, c), "%s l" % n(F(V, 1000)), ["%s l" % num(V), "%s l" % n(F(V, 100)), "%s l" % n(F(V, 10000)), "%s l" % n(F(2 * (a * b + b * c + a * c), 1000))],
                     "V = %s cm³ = %s dm³ = <b>%s l</b>." % (num(V), n(F(V, 1000)), n(F(V, 1000))))
        a = ri(2, 10)
        return W("Sześcian ma objętość %s cm³. Ile wynosi pole jego powierzchni?" % num(a ** 3), "%s cm²" % num(6 * a * a), ["%s cm²" % num(a * a), "%s cm²" % num(4 * a * a), "%s cm²" % num(6 * a), "%s cm²" % num(a ** 3)],
                 "a = ∛%s = %d, P = 6a² = <b>%s cm²</b>." % (num(a ** 3), a, num(6 * a * a)))

    sets = [("Przekątne prostopadłościanu", [(prost, 20)]), ("Objętość graniastosłupa", [(objetosc, 20)]), ("Pole powierzchni", [(pole, 20)]), ("Zadania praktyczne", [(zad, 20)]),
            ("Wszystko razem", [(objetosc, 7), (pole, 7), (prost, 6)])]
    return unit("graniastoslupy-objetosc-i-pole", "G", "Graniastosłupy: objętość, pole i przekątne", "Graniastosłupy – objętość i pole",
                "Graniastosłupy proste i prawidłowe, objętość i pole powierzchni całkowitej, przekątna prostopadłościanu i podstawy obliczana z twierdzenia Pitagorasa, zamiana jednostek objętości, zadania praktyczne.",
                "Darmowe karty pracy z matematyki dla klasy 8: graniastosłupy – objętość, pole powierzchni, przekątna prostopadłościanu, zadania. 100 zadań z odpowiedziami.",
                "V = pole podstawy · h", "1 dm³ = 1 litr", sets,
                ["Objętość każdego graniastosłupa prostego to pole podstawy razy wysokość.",
                 "Pole powierzchni całkowitej to dwa pola podstawy plus pole powierzchni bocznej (obwód podstawy razy wysokość).",
                 "Przekątna prostopadłościanu o krawędziach a, b, c ma długość √(a² + b² + c²).",
                 "1 dm³ = 1 l, 1 m³ = 1000 l, 1 cm³ = 1 ml."],
                [("Graniastosłup prawidłowy czworokątny, a = 3, h = 10", ["V = 9 · 10"], "90"), ("Akwarium 50 × 30 × 40 cm", ["60 000 cm³ = 60 dm³"], "60 l")],
                [["Objętość graniastosłupa trójkątnego to a · b · h", "Pole podstawy trójkąta to a · h : 2"], ["1 l = 1 cm³", "1 l = 1 dm³ = 1000 cm³"]],
                [("Czym różni się graniastosłup prawidłowy od prostego?", "Prosty ma krawędzie boczne prostopadłe do podstawy. Prawidłowy jest prosty i ma w podstawie wielokąt foremny."),
                 ("Jak liczyć objętość w litrach?", "Policz objętość w dm³ – to od razu wynik w litrach.")])
