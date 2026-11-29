# -*- coding: utf-8 -*-
"""Polska / matematyka, liceum, klasa 1（zakres podstawowy）:
liczby rzeczywiste, logarytmy, przedziały i wartość bezwzględna, wzory skróconego mnożenia, równania i nierówności liniowe,
układy równań, własności funkcji, funkcja liniowa, trygonometria w trójkącie prostokątnym, podobieństwo i twierdzenie Talesa."""
from fractions import Fraction as F
import pl_ml as L
from pl_common import pl as plw
from pl_ml import (ri, ch, unit, n, sgn, FR, poly, lin, surd, simp, sq, W, sysx, iv, MI, TRIP, num, dec, fr, fi, expr, NB)


# ============================================================ 1. liczby rzeczywiste
def liczby_rzeczywiste():
    NS = [2, 3, 5, 6, 7, 10, 11, 13, 15, 17]

    def niewym():
        m = ch(NS)
        k = ri(1, 5)
        irr = surd(k, m) if k > 1 else "√%d" % m
        sqv = ri(2, 12)
        a, b = ri(1, 9), ri(2, 9)
        opts = ["√%d" % (sqv * sqv), fr(a, b), "0,(%d)" % ri(1, 9), irr]
        L.R.shuffle(opts)
        return W("Która z liczb jest niewymierna: %s?" % ", ".join(opts), irr, [o for o in opts if o != irr],
                 "√%d = %d, %s i 0,(…) to liczby wymierne. Liczba <b>%s</b> jest niewymierna, bo %d nie jest kwadratem liczby naturalnej." % (sqv * sqv, sqv, fr(a, b), irr, m))

    def uprosc():
        m = ch(NS)
        k = ri(2, 7)
        s = k * k * m
        return W("Wyłącz czynnik przed znak pierwiastka: √%d" % s, surd(k, m), [surd(m, k) if m != k and simp(k)[1] == k else surd(k + 1, m), surd(k * k, m), surd(k, 2 * m) if 2 * m != m else None, "%d√%d" % (k - 1, m) if k > 2 else surd(k + 2, m)],
                 "√%d = √(%d · %d) = <b>%s</b>." % (s, k * k, m, surd(k, m)))

    def dodaj():
        m = ch([2, 3, 5, 6, 7])
        p, q = ri(1, 6), ri(1, 6)
        if p == q:
            return None
        op = ch("+−")
        v = p + q if op == "+" else p - q
        ans = surd(v, m) if v else "0"
        return W("Oblicz: √%d %s √%d" % (p * p * m, op, q * q * m), ans, ["√%d" % (p * p * m + q * q * m) if op == "+" else "√%d" % abs(p * p * m - q * q * m), surd(p * q, m), surd(v + 1, m) if v + 1 else "1", surd(v, 2 * m) if v else "√2"],
                 "√%d = %s, √%d = %s, więc wynik to <b>%s</b>." % (p * p * m, surd(p, m), q * q * m, surd(q, m), ans))

    def mnoz():
        m = ch([2, 3, 5, 6, 7, 10])
        a, b = ri(1, 6), ri(1, 6)
        v = a * b * m
        return W("Oblicz: %s · %s" % (surd(a, m), surd(b, m)), num(v), [surd(a * b, m), num(v * m), num((a + b) * m), num(a * b)],
                 "√%d · √%d = %d, więc %d · %d · %d = <b>%s</b>." % (m, m, m, a, b, m, num(v)))

    def niewym_mian():
        m = ch([2, 3, 5, 6, 7, 10, 11])
        a = ri(1, 12)
        g = F(a, m)
        if g.denominator == 1:
            ans = surd(g.numerator, m)
        else:
            ans = FR(surd(g.numerator, m), num(g.denominator))
        wr = [FR(num(a), num(m)), FR("√%d" % m, num(a)) if a > 1 else FR("√%d" % m, "2"), surd(a, m), FR(surd(a, m), num(m * m))]
        return W("Usuń niewymierność z mianownika: %s" % FR(num(a), "√%d" % m), ans, wr,
                 "Mnożymy licznik i mianownik przez √%d: %s = <b>%s</b>." % (m, FR(surd(a, m), num(m)), ans))

    def pot_calk():
        a, b = ri(1, 5), ri(2, 6)
        if a == b or __import__("math").gcd(a, b) > 1:
            return None
        k = ri(1, 3)
        x = F(a, b)
        v = (1 / x) ** k
        base = "(%s)" % fr(a, b) if a != 1 else "(%s)" % fr(1, b)
        return W("Oblicz: %s<sup>%s%d</sup>" % (base, MI, k), n(v), [n(x ** k), MI + n(v), n(1 / x * k) if k > 1 else n(v + 1), n(-(x ** k))],
                 "Potęga o wykładniku ujemnym to odwrotność: (%s)<sup>%d</sup> = <b>%s</b>." % (fi(1 / x), k, n(v)))

    def pot_wym():
        r = ch([2, 3, 4, 5, 10])
        q = ch([2, 3])
        p = ri(1, 3)
        if p % q == 0:
            return None
        b = r ** q
        if b > 1000:
            return None
        neg = L.R.random() < 0.3
        v = F(r) ** p
        if neg:
            v = 1 / v
        e = "%s%d/%d" % (MI if neg else "", p, q)
        wr = [n(F(b * p, q)) if b * p % q == 0 else n(v + 1), n(1 / v), n(F(r) ** (p + 1) if not neg else 1 / F(r) ** (p + 1)), n(F(b) ** p)]
        return W("Oblicz: %s<sup>%s</sup>" % (num(b), e), n(v), wr,
                 "%s<sup>1/%d</sup> = %d, więc %s<sup>%s</sup> = %s%d<sup>%d</sup> = <b>%s</b>." % (num(b), q, r, num(b), e, "1 : " if neg else "", r, p, n(v)))

    def pot_dz():
        a = ch([2, 3, 5])
        x, y, z = ri(2, 9), ri(2, 9), ri(1, 5)
        v = x + y - z
        return W("Zapisz w postaci jednej potęgi: %d<sup>%d</sup> · %d<sup>%d</sup> : %d<sup>%d</sup>" % (a, x, a, y, a, z), "%d<sup>%d</sup>" % (a, v),
                 ["%d<sup>%d</sup>" % (a, x * y - z), "%d<sup>%d</sup>" % (a, x + y + z), "%d<sup>%d</sup>" % (a * a, v), "%d<sup>%d</sup>" % (a, x * y // z) if x * y // z != v else None],
                 "Wykładniki dodajemy przy mnożeniu i odejmujemy przy dzieleniu: %d + %d − %d = %d, wynik <b>%d<sup>%d</sup></b>." % (x, y, z, v, a, v))

    sets = [("Liczby wymierne i niewymierne", [(niewym, 20)]), ("Wyłączanie czynnika przed pierwiastek", [(uprosc, 12), (mnoz, 8)]),
            ("Działania na pierwiastkach", [(dodaj, 14), (niewym_mian, 6)]), ("Potęgi o wykładnikach całkowitych", [(pot_calk, 12), (pot_dz, 8)]),
            ("Potęgi o wykładnikach wymiernych", [(pot_wym, 14), (niewym_mian, 6)])]
    return unit("liczby-rzeczywiste", "L", "Liczby rzeczywiste: pierwiastki i potęgi", "Liczby rzeczywiste",
                "Liczby wymierne i niewymierne, działania na pierwiastkach, wyłączanie czynnika przed znak pierwiastka, usuwanie niewymierności z mianownika, potęgi o wykładnikach całkowitych i wymiernych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: liczby rzeczywiste – pierwiastki, niewymierność w mianowniku, potęgi o wykładnikach wymiernych. 100 zadań z odpowiedziami.",
                "√(a²b) = a√b", "a⁻ⁿ = 1/aⁿ, a^(1/n) = ⁿ√a", sets,
                ["Liczba niewymierna nie da się zapisać jako ułamek. Przykłady: √2, √3, π.",
                 "Pierwiastek upraszczamy, wyłączając kwadrat: √50 = √(25 · 2) = 5√2. Dodawać można tylko pierwiastki z tej samej liczby: 2√3 + 5√3 = 7√3.",
                 "Niewymierność z mianownika usuwamy, mnożąc licznik i mianownik przez ten sam pierwiastek.",
                 "Potęga o wykładniku ujemnym to odwrotność: 2⁻³ = 1/8. Potęga o wykładniku 1/n to pierwiastek: 8^(1/3) = 2."],
                [("√12 + √27", ["√12 = 2√3", "√27 = 3√3"], "5√3"), ("6 : √3", ["6√3 : 3"], "2√3"), ("27^(2/3)", ["∛27 = 3", "3² = 9"], "9")],
                [["√9 + √16 = √25", "Nie dodajemy liczb pod pierwiastkiem: √9 + √16 = 3 + 4 = 7"], ["2⁻³ = −8", "2⁻³ = 1/8 – minus w wykładniku oznacza odwrotność"],
                 ["0,(3) jest niewymierne", "Ułamek okresowy to liczba wymierna: 0,(3) = 1/3"]],
                [("Czy suma dwóch liczb niewymiernych jest niewymierna?", "Nie zawsze. Na przykład √2 + (−√2) = 0, a 0 jest liczbą wymierną."),
                 ("Po co usuwać niewymierność z mianownika?", "Łatwiej wtedy porównywać i dodawać liczby oraz szacować ich wartość.")])


# ============================================================ 2. logarytmy
def logarytmy():
    BASES = [2, 3, 4, 5, 10]

    def defin():
        a = ch(BASES)
        k = ri(-2, 4)
        if a ** abs(k) > 10000:
            return None
        b = F(a) ** k
        bs = n(b)
        return W("Oblicz: log<sub>%d</sub> %s" % (a, bs), num(k), [num(k + 1), num(-k) if k else "1", num(b / a) if (b / a).denominator == 1 and b / a != k else num(k + 2), num(a * k) if a * k != k else num(k - 1)],
                 "%d<sup>%s</sup> = %s, więc log<sub>%d</sub> %s = <b>%s</b>." % (a, num(k), bs, a, bs, num(k)))

    def rown():
        a = ch(BASES)
        k = ri(-2, 4)
        if a ** abs(k) > 10000:
            return None
        v = F(a) ** k
        return W("Rozwiąż równanie: log<sub>%d</sub> x = %s" % (a, num(k)), "x = %s" % n(v), ["x = %s" % n(a * k) if a * k != v else "x = %s" % n(v + 1), "x = %s" % n(F(k) ** a) if k > 0 and F(k) ** a != v else "x = %s" % n(v * a), "x = %s" % n(a + k) if a + k != v else "x = %s" % n(v * 2), "x = %s" % n(1 / v) if v != 1 else "x = 0"],
                 "Z definicji: x = %d<sup>%s</sup> = <b>%s</b>." % (a, num(k), n(v)))

    def podst():
        a = ch([2, 3, 4, 5, 6, 7, 10])
        k = ri(2, 4)
        b = a ** k
        if b > 10000:
            return None
        return W("Rozwiąż równanie: log<sub>x</sub> %s = %d" % (num(b), k), "x = %d" % a, ["x = %s" % num(b // k) if b % k == 0 else "x = %d" % (a + 1), "x = %s" % num(b * k), "x = %d" % (a * a) if a * a != a else "x = 2", "x = %d" % (k)],
                 "x<sup>%d</sup> = %s, więc <b>x = %d</b> (podstawa logarytmu jest dodatnia)." % (k, num(b), a))

    def ilocz():
        a = ch([6, 10, 12, 15, 20])
        k = ri(1, 3)
        t = a ** k
        ds = [d for d in range(2, t) if t % d == 0 and d * d != t or (t % d == 0 and d * d == t)]
        if not ds:
            return None
        m = ch(ds)
        nn = t // m
        if L.R.random() < 0.5:
            return W("Oblicz: log<sub>%d</sub> %s + log<sub>%d</sub> %s" % (a, num(m), a, num(nn)), num(k), [num(k + 1), "log<sub>%d</sub> %s" % (a, num(m + nn)), num(m + nn), num(2 * k)],
                     "log<sub>%d</sub> %s + log<sub>%d</sub> %s = log<sub>%d</sub> %s = <b>%d</b>." % (a, num(m), a, num(nn), a, num(t), k))
        big = t * m
        if big > 100000:
            return None
        return W("Oblicz: log<sub>%d</sub> %s − log<sub>%d</sub> %s" % (a, num(big), a, num(m)), num(k), [num(k + 1), "log<sub>%d</sub> %s" % (a, num(big - m)), num(big // m), num(k - 1) if k > 1 else num(k + 2)],
                 "log<sub>%d</sub> %s − log<sub>%d</sub> %s = log<sub>%d</sub> (%s : %s) = log<sub>%d</sub> %s = <b>%d</b>." % (a, num(big), a, num(m), a, num(big), num(m), a, num(t), k))

    def pot():
        a = ch([2, 3, 5])
        c = ri(2, 3)
        m = ch([2, 3, 4, 5, 6, 8, 9])
        if a ** 4 < m:
            return None
        k = ri(1, 3)
        t = m ** c
        # c · log_a m − log_a (m^c / a^k)
        if t % (a ** k):
            return None
        q = t // a ** k
        if q < 2:
            return None
        return W("Oblicz: %d log<sub>%d</sub> %d − log<sub>%d</sub> %s" % (c, a, m, a, num(q)), num(k), [num(k + 1), num(c * k), "log<sub>%d</sub> %s" % (a, num(c * m - q)) if c * m - q > 0 else num(k + 2), num(k - 1) if k > 1 else num(k + 3)],
                 "%d log<sub>%d</sub> %d = log<sub>%d</sub> %s, a %s : %s = %s = %d<sup>%d</sup>, więc wynik to <b>%d</b>." % (c, a, m, a, num(t), num(t), num(q), num(a ** k), a, k, k))

    def lg():
        i, j, kk = ri(0, 3), ri(0, 2), ri(-1, 2)
        if i + j == 0:
            return None
        x = F(2) ** i * F(3) ** j * F(10) ** kk
        if x > 100000 or x == 1:
            return None
        v = round(i * 0.301 + j * 0.477 + kk, 3)
        xs = dec(float(x)) if x.denominator != 1 else num(x.numerator)
        return W("Wiedząc, że log 2 ≈ 0,301 i log 3 ≈ 0,477, oblicz log %s." % xs, dec(v, 3), [dec(v + 1, 3), dec(v - 1, 3) if v - 1 != 0 else dec(v + 2, 3), dec(round(0.301 * 0.477 * (i + j) + kk, 3), 3), dec(-v, 3) if v else "1,000"],
                 "%s = %s, więc log %s ≈ <b>%s</b>." % (xs, " · ".join(["2"] * i + ["3"] * j + (["10"] * kk if kk > 0 else []) + (["0,1"] if kk < 0 else [])), xs, dec(v, 3)))

    def dzies():
        k = ri(-4, 6)
        x = F(10) ** k
        xs = dec(float(x)) if k < 0 else num(x.numerator)
        return W("Oblicz: log %s" % xs, num(k), [num(k + 1), num(-k) if k else "1", num(k * 10) if k else "10", num(k - 1)],
                 "10<sup>%s</sup> = %s, więc log %s = <b>%s</b>." % (num(k), xs, xs, num(k)))

    sets = [("Definicja logarytmu", [(defin, 20)]), ("Równania z logarytmem", [(rown, 12), (podst, 8)]), ("Logarytm iloczynu i ilorazu", [(ilocz, 20)]),
            ("Logarytm potęgi", [(pot, 12), (dzies, 8)]), ("Logarytmy dziesiętne", [(lg, 20)])]
    return unit("logarytmy", "L", "Logarytmy i ich własności", "Logarytmy",
                "Definicja logarytmu, związek logarytmowania z potęgowaniem, logarytm iloczynu, ilorazu i potęgi, logarytm dziesiętny, obliczanie przybliżonych wartości logarytmów.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: logarytmy – definicja, wzory na logarytm iloczynu, ilorazu i potęgi, logarytm dziesiętny. 100 zadań z odpowiedziami.",
                "logₐ b = c, gdy aᶜ = b", "Logarytm iloczynu to suma logarytmów", sets,
                ["Logarytm log<sub>a</sub> b to wykładnik, do którego trzeba podnieść a, żeby otrzymać b. Na przykład log<sub>2</sub> 8 = 3, bo 2³ = 8.",
                 "Podstawa a jest dodatnia i różna od 1, a liczba logarytmowana b jest dodatnia.",
                 "Wzory: log<sub>a</sub> (xy) = log<sub>a</sub> x + log<sub>a</sub> y, log<sub>a</sub> (x : y) = log<sub>a</sub> x − log<sub>a</sub> y, log<sub>a</sub> x<sup>k</sup> = k log<sub>a</sub> x.",
                 "Logarytm dziesiętny zapisujemy bez podstawy: log 1000 = 3."],
                [("log<sub>3</sub> 81", ["3<sup>4</sup> = 81"], "4"), ("log<sub>6</sub> 4 + log<sub>6</sub> 9", ["log<sub>6</sub> 36", "6² = 36"], "2")],
                [["log<sub>2</sub> 8 = 4, bo 8 : 2 = 4", "log<sub>2</sub> 8 = 3, bo 2³ = 8"], ["log (x + y) = log x + log y", "Suma logarytmów to logarytm iloczynu: log x + log y = log (xy)"],
                 ["log<sub>2</sub> (−8) = −3", "Logarytm liczby ujemnej nie istnieje"]],
                [("Do czego służą logarytmy?", "Opisują duże zakresy wielkości: skalę Richtera, decybele, pH. Pomagają też rozwiązywać równania, w których niewiadoma jest w wykładniku."),
                 ("Co oznacza log bez podstawy?", "To logarytm dziesiętny, czyli o podstawie 10.")])


# ============================================================ 3. przedziały i wartość bezwzględna
def przedzialy():
    def nalezy():
        a = ri(-8, 5)
        b = a + ri(3, 9)
        lc, rc = ch([True, False]), ch([True, False])
        good = [x for x in range(a, b + 1) if (x > a or lc) and (x < b or rc)]
        edge = ([a] if not lc else []) + ([b] if not rc else [])
        x = ch(good)
        bad = edge + [a - 1, b + 1, a - 2, b + 2]
        return W("Która liczba należy do przedziału %s?" % iv(a, b, lc, rc), num(x), [num(y) for y in bad],
                 "Do przedziału %s należą liczby %s; nawias okrągły oznacza, że końca nie liczymy. Odpowiedź: <b>%s</b>." % (iv(a, b, lc, rc), "od %s do %s" % (num(a), num(b)), num(x)))

    def ile():
        a = ri(-9, 6)
        b = a + ri(2, 12)
        lc, rc = ch([True, False]), ch([True, False])
        c = (b - a + 1) - (0 if lc else 1) - (0 if rc else 1)
        return W("Ile liczb całkowitych należy do przedziału %s?" % iv(a, b, lc, rc), num(c), [num(c + 1), num(c + 2), num(c - 1) if c > 1 else num(c + 3), num(b - a + 3)],
                 "Liczymy liczby całkowite od %s do %s, sprawdzając końce: <b>%s</b>." % (num(a if lc else a + 1), num(b if rc else b - 1), num(c)))

    def czesc():
        a1 = ri(-8, 2)
        b1 = a1 + ri(4, 9)
        a2 = ri(a1 + 1, b1 - 1)
        b2 = b1 + ri(1, 6)
        l1, r1, l2, r2 = [ch([True, False]) for _ in range(4)]
        A, B = iv(a1, b1, l1, r1), iv(a2, b2, l2, r2)
        if L.R.random() < 0.5:
            ans = iv(a2, b1, l2, r1)
            return W("Wyznacz A ∩ B, gdy A = %s i B = %s." % (A, B), ans, [iv(a1, b2, l1, r2), iv(a2, b1, not l2, r1), iv(a1, a2, l1, not l2), iv(b1, b2, not r1, r2)],
                     "Część wspólna to liczby należące do obu przedziałów: od %s do %s, czyli <b>%s</b>." % (num(a2), num(b1), ans))
        ans = iv(a1, b2, l1, r2)
        return W("Wyznacz A ∪ B, gdy A = %s i B = %s." % (A, B), ans, [iv(a2, b1, l2, r1), iv(a1, b2, not l1, r2), iv(a1, b1, l1, r1), iv(a1, b2, l1, not r2)],
                 "Suma przedziałów to liczby z A lub z B: <b>%s</b>." % ans)

    def abs_wart():
        r = ri(0, 2)
        if r == 0:
            a, b, c = ri(-15, 15), ri(-15, 15), ri(-15, 15)
            v = abs(a) - abs(b - c)
            return W("Oblicz: |%s| − |%s − %s|" % (num(a), num(b), sgn(c)), num(v), [num(abs(a) - abs(b) - abs(c)), num(a - (b - c)), num(abs(a) + abs(b - c)), num(-v) if v else "1"],
                     "|%s| = %s, |%s − %s| = %s, więc wynik to <b>%s</b>." % (num(a), num(abs(a)), num(b), sgn(c), num(abs(b - c)), num(v)))
        m = ch([2, 3, 5, 6, 7, 10])
        k = ri(1, 4)
        s = __import__("math").isqrt(m)
        if r == 1:
            # |√m − k|
            if k * k > m:
                ans, wr = "%d − √%d" % (k, m), ["√%d − %d" % (m, k), "√%d + %d" % (m, k), MI + "√%d − %d" % (m, k)]
            else:
                ans, wr = "√%d − %d" % (m, k), ["%d − √%d" % (k, m), "√%d + %d" % (m, k), MI + "√%d − %d" % (m, k)]
            return W("Zapisz bez wartości bezwzględnej: |√%d − %d|" % (m, k), ans, wr,
                     "√%d ≈ %s, więc liczba pod modułem jest %s. Odpowiedź: <b>%s</b>." % (m, dec(m ** 0.5, 2), "ujemna" if k * k > m else "dodatnia", ans))
        k = ri(2, 6)
        ans = ("π − %d" % k) if k < 3.14159 else ("%d − π" % k)
        return W("Zapisz bez wartości bezwzględnej: |%d − π|" % k, ans, ["%d − π" % k if ans != "%d − π" % k else "π − %d" % k, "%d + π" % k, MI + "%d − π" % k],
                 "π ≈ 3,14, więc %d − π jest liczbą %s. Odpowiedź: <b>%s</b>." % (k, "ujemną" if k < 3.14 else "dodatnią", ans))

    def rown():
        a, b = ri(-9, 9), ri(1, 9)
        x1, x2 = a - b, a + b
        z = "x − %d" % a if a > 0 else ("x + %d" % -a if a < 0 else "x")
        return W("Rozwiąż równanie: |%s| = %d" % (z, b), "x = %s lub x = %s" % (num(x1), num(x2)), ["x = %s" % num(x2), "x = %s lub x = %s" % (num(-x2), num(-x1)), "x = %s lub x = %s" % (num(-b), num(b)), "x = %s lub x = %s" % (num(x1 - 1), num(x2 + 1))],
                 "Odległość x od %s na osi liczbowej wynosi %d: <b>x = %s lub x = %s</b>." % (num(a), b, num(x1), num(x2)))

    def nier():
        a, b = ri(-9, 9), ri(1, 8)
        z = "x − %d" % a if a > 0 else ("x + %d" % -a if a < 0 else "x")
        op = ch(["&lt;", "≤", "&gt;", "≥"])
        cl = op in ("≤", "≥")
        if op in ("&lt;", "≤"):
            ans = "x ∈ " + iv(a - b, a + b, cl, cl)
            wr = ["x ∈ " + iv(None, a - b, False, cl) + " ∪ " + iv(a + b, None, cl), "x ∈ " + iv(a - b, a + b, not cl, not cl), "x ∈ " + iv(-b, b, cl, cl) if a else "x ∈ " + iv(-b - 1, b + 1, cl, cl), "x ∈ " + iv(a, a + b, cl, cl)]
        else:
            ans = "x ∈ " + iv(None, a - b, False, cl) + " ∪ " + iv(a + b, None, cl)
            wr = ["x ∈ " + iv(a - b, a + b, cl, cl), "x ∈ " + iv(None, a - b, False, not cl) + " ∪ " + iv(a + b, None, not cl), "x ∈ " + iv(a + b, None, cl), "x ∈ " + iv(None, -b, False, cl) + " ∪ " + iv(b, None, cl) if a else "x ∈ " + iv(None, a - b - 1, False, cl) + " ∪ " + iv(a + b + 1, None, cl)]
        return W("Rozwiąż nierówność: |%s| %s %d" % (z, op, b), ans, wr,
                 "Odległość x od %s jest %s %d. Odpowiedź: <b>%s</b>." % (num(a), {"&lt;": "mniejsza niż", "≤": "nie większa niż", "&gt;": "większa niż", "≥": "nie mniejsza niż"}[op], b, ans))

    sets = [("Przedziały liczbowe", [(nalezy, 12), (ile, 8)]), ("Część wspólna i suma przedziałów", [(czesc, 20)]), ("Wartość bezwzględna", [(abs_wart, 20)]),
            ("Równania z wartością bezwzględną", [(rown, 20)]), ("Nierówności z wartością bezwzględną", [(nier, 20)])]
    return unit("przedzialy-i-wartosc-bezwzgledna", "L", "Przedziały liczbowe i wartość bezwzględna", "Przedziały i wartość bezwzględna",
                "Przedziały liczbowe, część wspólna i suma przedziałów, wartość bezwzględna i jej interpretacja geometryczna, równania |x − a| = b i nierówności |x − a| < b, |x − a| > b.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: przedziały liczbowe, wartość bezwzględna, równania i nierówności z modułem. 100 zadań z odpowiedziami.",
                "|x − a| to odległość x od a", "Nawias ⟨ ⟩ – koniec należy, ( ) – nie należy", sets,
                ["Przedział ⟨2; 5) to liczby od 2 do 5, z liczbą 2, ale bez 5. Symbol ∞ zawsze ma nawias okrągły.",
                 "Część wspólna A ∩ B to liczby należące do obu zbiorów, a suma A ∪ B – do co najmniej jednego.",
                 "Wartość bezwzględna |x − a| to odległość liczby x od liczby a na osi liczbowej. Dlatego |x − 3| = 2 ma rozwiązania 1 i 5.",
                 "|x − a| &lt; b daje przedział (a − b; a + b), a |x − a| &gt; b – dwa przedziały na zewnątrz."],
                [("|x + 2| = 5", ["odległość x od −2 wynosi 5"], "x = −7 lub x = 3"), ("|x − 1| ≤ 3", ["x od −2 do 4"], "x ∈ ⟨−2; 4⟩")],
                [["|x − 3| = 2 ma jedno rozwiązanie x = 5", "Są dwa rozwiązania: x = 1 lub x = 5"], ["(−∞; 3⟩ zapisuję jako ⟨−∞; 3⟩", "Przy nieskończoności zawsze stawiamy nawias okrągły"],
                 ["|√2 − 2| = √2 − 2", "√2 − 2 &lt; 0, więc |√2 − 2| = 2 − √2"]],
                [("Czym różni się nawias ⟨ od (?", "Nawias ostry ⟨ oznacza, że koniec należy do przedziału. Nawias okrągły – że nie należy."),
                 ("Czy wartość bezwzględna może być ujemna?", "Nie. To odległość, więc zawsze jest liczbą nieujemną.")])


# ============================================================ 4. wzory skróconego mnożenia
def wzory():
    def kw():
        a, b = ri(1, 6), ri(1, 9)
        s = ch([1, -1])
        x = "x" if a == 1 else "%dx" % a
        q = "(%s %s %d)²" % (x, "+" if s > 0 else MI, b)
        ans = poly([a * a, 2 * a * b * s, b * b])
        return W("Rozwiń: %s" % q, ans, [poly([a * a, 0, b * b]), poly([a * a, a * b * s, b * b]), poly([a * a, -2 * a * b * s, b * b]), poly([a, 2 * a * b * s, b])],
                 "(a %s b)² = a² %s 2ab + b²: <b>%s</b>." % ("+" if s > 0 else MI, "+" if s > 0 else MI, ans))

    def roz():
        a, b = ri(1, 6), ri(1, 9)
        x = "x" if a == 1 else "%dx" % a
        ans = poly([a * a, 0, -b * b])
        return W("Oblicz: (%s − %d)(%s + %d)" % (x, b, x, b), ans, [poly([a * a, 0, b * b]), poly([a * a, -2 * a * b, -b * b]), poly([a, 0, -b]), poly([a * a, -2 * a * b, b * b])],
                 "(a − b)(a + b) = a² − b²: <b>%s</b>." % ans)

    def rozklad():
        r = ri(0, 2)
        if r == 0:
            a, b = ri(1, 5), ri(1, 9)
            x = "x" if a == 1 else "%dx" % a
            return W("Rozłóż na czynniki: %s" % poly([a * a, 0, -b * b]), "(%s − %d)(%s + %d)" % (x, b, x, b),
                     ["(%s − %d)²" % (x, b), "(%s + %d)²" % (x, b), "(%s − %d)(%s + %d)" % (x, b * b, x, b * b) if b > 1 else "(%s − 2)(%s + 2)" % (x, x), "(%s − %d)(%s − %d)" % (x, b, x, b)],
                     "Różnica kwadratów: a² − b² = (a − b)(a + b), wynik <b>(%s − %d)(%s + %d)</b>." % (x, b, x, b))
        if r == 1:
            a, b = ri(1, 5), ri(1, 9)
            s = ch([1, -1])
            x = "x" if a == 1 else "%dx" % a
            ans = "(%s %s %d)²" % (x, "+" if s > 0 else MI, b)
            return W("Zapisz w postaci kwadratu: %s" % poly([a * a, 2 * a * b * s, b * b]), ans, ["(%s %s %d)²" % (x, MI if s > 0 else "+", b), "(%s %s %d)²" % (x, "+" if s > 0 else MI, b * b), "(%s − %d)(%s + %d)" % (x, b, x, b), "(%s %s %d)²" % (x, "+" if s > 0 else MI, 2 * b)],
                     "To wzór na kwadrat %s: <b>%s</b>." % ("sumy" if s > 0 else "różnicy", ans))
        a, b = ri(2, 9), ri(1, 9)
        g = ri(2, 6)
        if __import__("math").gcd(a, b) > 1:
            return None
        ans = "%dx(%s)" % (g, lin(a, b)) if a != 0 else None
        return W("Wyłącz wspólny czynnik przed nawias: %s" % poly([g * a, g * b, 0]), ans, ["%d(%s)" % (g, poly([a, b, 0])), "x(%s)" % lin(g * a, b), "%dx(%s)" % (g, lin(a, g * b)), "%dx²(%s)" % (g, lin(a, b))],
                 "Wspólny czynnik to %dx: <b>%s</b>." % (g, ans))

    def liczb():
        m = ch([2, 3, 5, 6, 7])
        a = ri(1, 6)
        r = ri(0, 1)
        if r == 0:
            s = ch([1, -1])
            c = a * a + m
            ans = "%d %s %s" % (c, "+" if s > 0 else MI, surd(2 * a, m))
            return W("Oblicz: (%d %s √%d)²" % (a, "+" if s > 0 else MI, m), ans, [num(a * a + m), "%d %s %s" % (a * a - m, "+" if s > 0 else MI, surd(2 * a, m)), "%d %s %s" % (c, "+" if s > 0 else MI, surd(a, m)), "%d %s %s" % (c, MI if s > 0 else "+", surd(2 * a, m))],
                     "(a %s b)² = a² %s 2ab + b² = %d %s %s + %d = <b>%s</b>." % ("+" if s > 0 else MI, "+" if s > 0 else MI, a * a, "+" if s > 0 else MI, surd(2 * a, m), m, ans))
        v = a * a - m
        return W("Oblicz: (%d − √%d)(%d + √%d)" % (a, m, a, m), num(v), [num(a * a + m), num(a - m), num(-v) if v else "1", "%d − %s" % (a * a, surd(2, m))],
                 "(a − b)(a + b) = a² − b² = %d − %d = <b>%s</b>." % (a * a, m, num(v)))

    def upr():
        a = ri(1, 9)
        r = ri(0, 2)
        if r == 0:
            ans = "%dx" % (4 * a)
            return W("Uprość: (x + %d)² − (x − %d)²" % (a, a), ans, ["%d" % (2 * a * a), "0", "%dx" % (2 * a), "2x² + %d" % (2 * a * a)],
                     "x² + %dx + %d − (x² − %dx + %d) = <b>%s</b>." % (2 * a, a * a, 2 * a, a * a, ans))
        if r == 1:
            b = ri(1, 9)
            v = b * b - a * a
            return W("Uprość: (x − %d)(x + %d) − (x − %d)(x + %d)" % (a, a, b, b), num(v), [num(-v) if v else "1", "2x² − %d" % (a * a + b * b), num(a * a + b * b), num(v + 2 * a) if v + 2 * a != v else num(v + 1)],
                     "x² − %d − (x² − %d) = <b>%s</b>." % (a * a, b * b, num(v)))
        b = ri(1, 9)
        v = (a + b) * (a + b) - 2 * a * b
        return W("Wiedząc, że x + y = %d i xy = %d, oblicz x² + y²." % (a + b, a * b), num(v), [num((a + b) ** 2), num((a + b) ** 2 + 2 * a * b), num(a * b * 2), num(v - 1)],
                 "x² + y² = (x + y)² − 2xy = %d − %d = <b>%s</b>." % ((a + b) ** 2, 2 * a * b, num(v)))

    sets = [("Kwadrat sumy i różnicy", [(kw, 20)]), ("Różnica kwadratów", [(roz, 20)]), ("Rozkład na czynniki", [(rozklad, 20)]), ("Wzory i pierwiastki", [(liczb, 20)]),
            ("Upraszczanie wyrażeń", [(upr, 20)])]
    return unit("wzory-skroconego-mnozenia", "A", "Wzory skróconego mnożenia", "Wzory skróconego mnożenia",
                "Wzory skróconego mnożenia: kwadrat sumy, kwadrat różnicy, różnica kwadratów; przekształcanie wyrażeń algebraicznych, rozkład na czynniki, wyłączanie wspólnego czynnika przed nawias, działania na wyrażeniach z pierwiastkami.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: wzory skróconego mnożenia – kwadrat sumy i różnicy, różnica kwadratów, rozkład na czynniki. 100 zadań z odpowiedziami.",
                "(a + b)² = a² + 2ab + b²", "(a − b)(a + b) = a² − b²", sets,
                ["Kwadrat sumy: (a + b)² = a² + 2ab + b². Kwadrat różnicy: (a − b)² = a² − 2ab + b².",
                 "Różnica kwadratów: a² − b² = (a − b)(a + b). Wzory czytamy w obie strony – także do rozkładu na czynniki.",
                 "Wzory działają też dla pierwiastków: (2 + √3)² = 4 + 4√3 + 3 = 7 + 4√3."],
                [("(2x − 3)²", ["4x² − 2 · 2x · 3 + 9"], "4x² − 12x + 9"), ("x² − 49", ["x² − 7²"], "(x − 7)(x + 7)")],
                [["(a + b)² = a² + b²", "Brakuje wyrazu 2ab: (a + b)² = a² + 2ab + b²"], ["(x − 3)² = x² − 9", "(x − 3)² = x² − 6x + 9"],
                 ["x² + 9 = (x + 3)(x − 3)", "Rozkładamy różnicę kwadratów, nie sumę: x² − 9 = (x + 3)(x − 3)"]],
                [("Po co uczyć się wzorów skróconego mnożenia?", "Przyspieszają rachunki i są potrzebne przy funkcji kwadratowej, równaniach i upraszczaniu wyrażeń."),
                 ("Jak zapamiętać wzór na kwadrat sumy?", "Kwadrat pierwszego, plus podwojony iloczyn, plus kwadrat drugiego.")])


# ============================================================ 5. równania i nierówności liniowe
def rownania_liniowe():
    def side(a, b):
        return lin(a, b)

    def rown():
        x0 = ri(-9, 9)
        a = ch([2, 3, 4, 5, -2, -3])
        b = ri(-6, 6)
        c = ri(-5, 5)
        if c == a:
            return None
        d = a * (x0 - b) - c * x0
        left = "%d(x %s %d)" % (a, MI if b >= 0 else "+", abs(b)) if b else "%dx" % a
        if a < 0:
            left = "%s%d(x %s %d)" % (MI, -a, MI if b >= 0 else "+", abs(b)) if b else "%s%dx" % (MI, -a)
        return W("Rozwiąż równanie: %s = %s" % (left, side(c, d)), "x = %s" % num(x0), ["x = %s" % num(-x0) if x0 else "x = 1", "x = %s" % num(x0 + 1), "x = %s" % num(x0 - 2), "brak rozwiązań"],
                 "Po przeniesieniu wyrazów: %s = %s, więc <b>x = %s</b>." % (lin(a - c, 0), num((a - c) * x0), num(x0)))

    def rown_ul():
        x0 = ri(-9, 12)
        b, d = ch([2, 3, 4, 5, 6]), ch([2, 3, 4, 5])
        if b == d:
            return None
        m = ri(-3, 4)
        a = b * m - x0
        c = x0 - d * m
        t1 = lin(1, a)
        t2 = lin(1, -c)
        return W("Rozwiąż równanie: %s = %s" % (FR(t1, num(b)), FR(t2, num(d))), "x = %s" % num(x0), ["x = %s" % num(x0 + 1), "x = %s" % num(-x0) if x0 else "x = 2", "x = %s" % num(x0 * 2) if x0 else "x = −1", "x = %s" % num(x0 - 3)],
                 "Mnożymy na krzyż: %d(%s) = %d(%s), skąd <b>x = %s</b>." % (d, t1, b, t2, num(x0)))

    def ile():
        a = ri(2, 6)
        b = ri(-9, 9)
        r = ri(0, 2)
        if r == 0:
            q, ans = "%d(x − 1) = %dx %s %d" % (a, a, MI if b < 0 else "+", abs(b) if b else 1), "brak rozwiązań"
            if b == -a:
                return None
        elif r == 1:
            q, ans = "%d(x %s %d) = %dx %s %d" % (a, MI if b < 0 else "+", abs(b), a, MI if a * b < 0 else "+", abs(a * b)), "nieskończenie wiele rozwiązań"
            if b == 0:
                return None
        else:
            c = ri(1, 5)
            if c == a:
                return None
            q, ans = "%dx %s %d = %dx" % (a, MI if b < 0 else "+", abs(b) if b else 1, c), "dokładnie jedno rozwiązanie"
        return W("Ile rozwiązań ma równanie %s?" % q, ans, [x for x in ["brak rozwiązań", "nieskończenie wiele rozwiązań", "dokładnie jedno rozwiązanie", "dokładnie dwa rozwiązania"] if x != ans],
                 "Po uproszczeniu: %s. Odpowiedź: <b>%s</b>." % ({"brak rozwiązań": "otrzymujemy sprzeczność, np. 0 = liczba różna od 0", "nieskończenie wiele rozwiązań": "obie strony są takie same (0 = 0)",
                                                                   "dokładnie jedno rozwiązanie": "otrzymujemy x = liczba"}[ans], ans))

    def nier():
        s = ri(-8, 8)
        a = ch([2, 3, 4, 5, -2, -3, -4])
        c = ri(-3, 3)
        if a == c:
            return None
        k = a - c
        b = ri(-9, 9)
        d = k * s + b
        op = ch(["&gt;", "≥", "&lt;", "≤"])
        cl = op in ("≥", "≤")
        great = op in ("&gt;", "≥")
        if k < 0:
            great = not great
        ans = "x ∈ " + (iv(s, None, cl) if great else iv(None, s, False, cl))
        wr = ["x ∈ " + (iv(None, s, False, cl) if great else iv(s, None, cl)), "x ∈ " + (iv(s, None, not cl) if great else iv(None, s, False, not cl)), "x ∈ " + (iv(-s, None, cl) if great else iv(None, -s, False, cl)) if s else "x ∈ " + iv(1, None, cl),
              "x ∈ " + (iv(s + 1, None, cl) if great else iv(None, s - 1, False, cl))]
        return W("Rozwiąż nierówność: %s %s %s" % (lin(a, b), op, lin(c, d)), ans, wr,
                 "%s %s %s%s Odpowiedź: <b>%s</b>." % (lin(k, 0), op, num(k * s), " – dzieląc przez liczbę ujemną, zmieniamy zwrot nierówności." if k < 0 else ".", ans))

    def najm():
        a = ri(2, 5)
        b = ri(-9, 9)
        c = ri(-9, 20)
        # a x + b > c → x > (c − b)/a
        t = F(c - b, a)
        v = int(t) + 1 if t >= 0 or t.denominator == 1 else int(t)
        if t.denominator == 1:
            v = int(t) + 1
        return W("Jaka jest najmniejsza liczba całkowita spełniająca nierówność %s &gt; %s?" % (lin(a, b), num(c)), num(v), [num(v - 1), num(v + 1), num(c - b), num(c)],
                 "x &gt; %s, więc najmniejsza liczba całkowita to <b>%s</b>." % (n(t), num(v)))

    def zad():
        r = ri(0, 3)
        if r == 0:
            k = ri(10, 60)
            s = 3 * k + 3
            return W("Suma trzech kolejnych liczb naturalnych wynosi %d. Jaka jest najmniejsza z nich?" % s, num(k), [num(k + 1), num(s // 3), num(k - 1), num(k + 2)] if s // 3 != k else [num(k + 1), num(k - 1), num(k + 2)],
                     "x + (x + 1) + (x + 2) = %d, 3x = %d, <b>x = %d</b>." % (s, s - 3, k))
        if r == 1:
            a = ri(6, 15)
            b = a + ri(2, 8)
            return W("Obwód prostokąta wynosi %d cm. Jeden bok jest o %d cm dłuższy od drugiego. Ile ma krótszy bok?" % (2 * (a + b), b - a), "%d cm" % a, ["%d cm" % b, "%d cm" % (a + b), "%d cm" % (2 * a), "%d cm" % (a - 1)],
                     "2x + 2(x + %d) = %d, 4x = %d, <b>x = %d cm</b>." % (b - a, 2 * (a + b), 4 * a, a))
        if r == 2:
            c = ri(8, 14)
            y = ri(4, 12)
            nm, g = girl()
            lat = lambda v: ("za %d lat" if v >= 5 else "za %d lata") % v
            return W("%s ma %d lat, a jej mama %d. Za ile lat mama będzie dwa razy starsza od %s?" % (nm, c, 2 * c + y, g), lat(y), [lat(y + 1), lat(2 * y), lat(c), lat(y + 3)],
                     "%d + x = 2(%d + x), x = %d − %d = <b>%d</b>." % (2 * c + y, c, 2 * c + y, 2 * c, y))
        m = ri(2, 8) * 50
        p = ch([10, 20, 25, 40])
        c = m * (100 + p) // 100
        return W("Po podwyżce o %d%% bluza kosztuje %d zł. Ile kosztowała przed podwyżką?" % (p, c), "%d zł" % m, ["%d zł" % (c - c * p // 100), "%d zł" % (c - p), "%d zł" % (c * (100 - p) // 100 + 5), "%d zł" % (m + 10)],
                 "%s · x = %d, x = <b>%d zł</b>." % (dec(1 + p / 100.0), c, m))

    def girl():
        gen = {"Zuzia": "Zuzi", "Julia": "Julii", "Ola": "Oli", "Maja": "Mai", "Lena": "Leny", "Hania": "Hani", "Ewa": "Ewy", "Kasia": "Kasi"}
        nm = ch(sorted(gen))
        return nm, gen[nm]

    sets = [("Równania liniowe", [(rown, 20)]), ("Równania z ułamkami", [(rown_ul, 20)]), ("Liczba rozwiązań", [(ile, 12), (rown, 8)]),
            ("Nierówności liniowe", [(nier, 14), (najm, 6)]), ("Zadania tekstowe", [(zad, 20)])]
    return unit("rownania-i-nierownosci-liniowe", "A", "Równania i nierówności liniowe", "Równania i nierówności liniowe",
                "Rozwiązywanie równań i nierówności liniowych z jedną niewiadomą, także z ułamkami; równania sprzeczne i tożsamościowe; zbiór rozwiązań nierówności jako przedział; zadania tekstowe.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: równania i nierówności liniowe – rozwiązania, przedziały, liczba rozwiązań, zadania tekstowe. 100 zadań z odpowiedziami.",
                "Mnożąc przez liczbę ujemną, zmień znak", "Rozwiązanie nierówności zapisujemy jako przedział", sets,
                ["Równanie przekształcamy tak, aby niewiadome były po jednej stronie, a liczby po drugiej. Ułamki usuwamy, mnożąc obie strony przez wspólny mianownik.",
                 "Równanie może mieć jedno rozwiązanie, nie mieć rozwiązań (sprzeczne, np. 0 = 5) albo mieć ich nieskończenie wiele (tożsamość, np. 0 = 0).",
                 "Nierówność rozwiązujemy jak równanie, ale przy mnożeniu lub dzieleniu przez liczbę ujemną zmieniamy zwrot nierówności."],
                [("3(x − 2) = x + 4", ["3x − 6 = x + 4", "2x = 10"], "x = 5"), ("−2x + 1 &gt; 7", ["−2x &gt; 6", "x &lt; −3"], "x ∈ (−∞; −3)")],
                [["−2x &gt; 6, więc x &gt; −3", "Dzielimy przez −2 i zmieniamy zwrot: x &lt; −3"], ["2(x + 3) = 2x + 6 nie ma rozwiązań", "To tożsamość – każda liczba jest rozwiązaniem"],
                 ["Nierówność x ≥ 2 to (2; +∞)", "Liczba 2 należy do zbioru: ⟨2; +∞)"]],
                [("Czym różni się równanie sprzeczne od tożsamościowego?", "Równanie sprzeczne nie ma rozwiązań (np. 0 = 3), a tożsamościowe jest prawdziwe dla każdej liczby (np. 0 = 0)."),
                 ("Jak sprawdzić rozwiązanie?", "Wstaw je do równania i porównaj obie strony.")])


# ============================================================ 6. układy równań
def uklady():
    def eq(a, b, c):
        t = []
        if a:
            t.append((a, "x"))
        if b:
            t.append((b, "y"))
        return "%s = %s" % (expr(t), num(c))

    def rozw():
        x0, y0 = ri(-6, 8), ri(-6, 8)
        a, b, d, e = ch([1, 2, 3, -1, 4]), ch([1, -1, 2, -2, 3]), ch([1, 2, -1, 3, -3]), ch([1, -1, 2, 4, -2])
        if a * e - b * d == 0:
            return None
        c, f = a * x0 + b * y0, d * x0 + e * y0
        ans = "x = %s, y = %s" % (num(x0), num(y0))
        wr = ["x = %s, y = %s" % (num(y0), num(x0)) if x0 != y0 else "x = %s, y = %s" % (num(x0 + 1), num(y0)), "x = %s, y = %s" % (num(x0), num(-y0)) if y0 else "x = %s, y = 1" % num(x0),
              "x = %s, y = %s" % (num(-x0), num(y0)) if x0 else "x = 1, y = %s" % num(y0), "x = %s, y = %s" % (num(x0 + 1), num(y0 - 1))]
        return W("Rozwiąż układ równań: %s" % sysx(eq(a, b, c), eq(d, e, f)), ans, wr,
                 "Metodą podstawiania lub przeciwnych współczynników otrzymujemy <b>%s</b>. Sprawdzenie: %s · %s + %s · %s = %s." % (ans, L.sgn(a), L.sgn(x0), L.sgn(b), L.sgn(y0), num(c)))

    def ile():
        a, b = ch([1, 2, 3]), ch([1, -1, 2, -2, 3])
        c = ri(-9, 9)
        k = ch([2, 3, -1, -2])
        r = ri(0, 2)
        if r == 0:
            d, e, f, ans = a * k, b * k, c * k, "nieskończenie wiele rozwiązań (układ nieoznaczony)"
        elif r == 1:
            d, e, f, ans = a * k, b * k, c * k + ch([1, 2, -3, 5]), "brak rozwiązań (układ sprzeczny)"
        else:
            d, e = ch([1, 2, -1, 3]), ch([1, -1, 2, -3])
            if a * e - b * d == 0:
                return None
            f, ans = ri(-9, 9), "dokładnie jedno rozwiązanie (układ oznaczony)"
        opts = ["nieskończenie wiele rozwiązań (układ nieoznaczony)", "brak rozwiązań (układ sprzeczny)", "dokładnie jedno rozwiązanie (układ oznaczony)", "dokładnie dwa rozwiązania"]
        return W("Ile rozwiązań ma układ równań: %s" % sysx(eq(a, b, c), eq(d, e, f)), ans, [o for o in opts if o != ans],
                 "%s Odpowiedź: <b>%s</b>." % ("Drugie równanie to pierwsze pomnożone przez %s." % num(k) if r == 0 else "Lewe strony są proporcjonalne, a prawe nie – proste są równoległe." if r == 1 else "Współczynniki nie są proporcjonalne – proste się przecinają.", ans))

    def przec():
        x0, y0 = ri(-5, 6), ri(-6, 8)
        a1, a2 = ri(-4, 4), ri(-4, 4)
        if a1 == a2:
            return None
        b1, b2 = y0 - a1 * x0, y0 - a2 * x0
        ans = "(%s; %s)" % (num(x0), num(y0))
        return W("W jakim punkcie przecinają się proste y = %s i y = %s?" % (lin(a1, b1), lin(a2, b2)), ans, ["(%s; %s)" % (num(y0), num(x0)) if x0 != y0 else "(%s; %s)" % (num(x0 + 1), num(y0)), "(%s; %s)" % (num(-x0), num(y0)) if x0 else "(1; %s)" % num(y0), "(%s; %s)" % (num(x0), num(b1)) if b1 != y0 else "(%s; %s)" % (num(x0), num(y0 + 2)), "(0; %s)" % num(b2) if b2 != y0 or x0 else "(1; 1)"],
                 "%s = %s, więc x = %s i y = %s. Punkt: <b>%s</b>." % (lin(a1, b1), lin(a2, b2), num(x0), num(y0), ans))

    def zad():
        r = ri(0, 4)
        if r == 0:
            a, b = ri(5, 60), ri(5, 60)
            if a == b:
                return None
            return W("Suma dwóch liczb wynosi %d, a ich różnica %d. Jaka jest większa liczba?" % (a + b, abs(a - b)), num(max(a, b)), [num(min(a, b)), num(a + b), num((a + b) // 2 + 1), num(abs(a - b))],
                     "x + y = %d, x − y = %d, 2x = %d, <b>x = %d</b>." % (a + b, abs(a - b), 2 * max(a, b), max(a, b)))
        if r == 1:
            k, c = ri(3, 15), ri(3, 15)
            return W("Na podwórku są kury i króliki. Mają razem %d %s i %d %s. Ile jest królików?" % (k + c, plw(k + c, "głowa", "głowy", "głów"), 2 * k + 4 * c, plw(2 * k + 4 * c, "noga", "nogi", "nóg")), num(c), [num(k), num(k + c), num(c + 1), num((2 * k + 4 * c) // 4)] if (2 * k + 4 * c) // 4 != c else [num(k), num(k + c), num(c + 1), num(c + 2)],
                     "k + r = %d, 2k + 4r = %d, 2r = %d, <b>r = %d</b>." % (k + c, 2 * k + 4 * c, 2 * c, c))
        if r == 2:
            nn, u_ = ri(5, 30), ri(5, 30)
            pn, pu = ch([30, 32, 36, 40]), ch([16, 18, 20, 24])
            return W("Sprzedano %d %s: normalne po %d zł i ulgowe po %d zł, razem za %s zł. Ile było biletów ulgowych?" % (nn + u_, plw(nn + u_, "bilet", "bilety", "biletów"), pn, pu, num(nn * pn + u_ * pu)), num(u_), [num(nn), num(nn + u_ - u_ // 2) if nn + u_ - u_ // 2 != u_ else num(u_ + 3), num(u_ + 1), num(u_ - 1)],
                     "n + u = %d, %dn + %du = %s, skąd <b>u = %d</b>." % (nn + u_, pn, pu, num(nn * pn + u_ * pu), u_))
        if r == 3:
            ch_, dz_ = ri(8, 16), ri(8, 16)
            if ch_ == dz_:
                return None
            more = "dziewcząt" if dz_ > ch_ else "chłopców"
            return W("W klasie %s. %s jest o %d więcej. Ilu jest chłopców?" % ("są %d uczniowie" % (ch_ + dz_) if plw(ch_ + dz_, 1, 2, 5) == 2 else "jest %d uczniów" % (ch_ + dz_), "Dziewcząt" if dz_ > ch_ else "Chłopców", abs(dz_ - ch_)), num(ch_), [num(dz_), num((ch_ + dz_) // 2) if (ch_ + dz_) // 2 not in (ch_, dz_) else num(ch_ + 1), num(abs(dz_ - ch_)), num(ch_ + 2)],
                     "c + d = %d, a %s jest o %d więcej, więc <b>c = %d</b>." % (ch_ + dz_, more, abs(dz_ - ch_), ch_))
        a, b = ri(2, 9), ri(2, 9)
        pa, pb = ch([3, 4, 5]), ch([6, 7, 8])
        return W("Za 2 zeszyty i 3 długopisy zapłacono %d zł, a za 3 zeszyty i 1 długopis %d zł. Ile kosztuje zeszyt?" % (2 * pa + 3 * pb, 3 * pa + pb),
                 "%d zł" % pa, ["%d zł" % pb, "%d zł" % (pa + 1), "%d zł" % (pa + pb), "%d zł" % (pb - 1)],
                 "2z + 3d = %d, 3z + d = %d. Z drugiego d = %d − 3z, po podstawieniu <b>z = %d zł</b>." % (2 * pa + 3 * pb, 3 * pa + pb, 3 * pa + pb, pa))

    sets = [("Rozwiązywanie układów", [(rozw, 20)]), ("Układy – ćwiczenia", [(rozw, 20)]), ("Liczba rozwiązań", [(ile, 20)]), ("Punkt przecięcia prostych", [(przec, 20)]),
            ("Zadania tekstowe", [(zad, 20)])]
    return unit("uklady-rownan", "A", "Układy równań liniowych", "Układy równań",
                "Rozwiązywanie układów dwóch równań liniowych z dwiema niewiadomymi metodą podstawiania i przeciwnych współczynników; interpretacja geometryczna; układy oznaczone, nieoznaczone i sprzeczne; zadania tekstowe.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: układy równań liniowych – metody rozwiązywania, liczba rozwiązań, punkt przecięcia prostych, zadania. 100 zadań z odpowiedziami.",
                "Układ = dwie proste na wykresie", "Rozwiązanie to punkt przecięcia prostych", sets,
                ["Metoda podstawiania: z jednego równania wyznaczamy x lub y i wstawiamy do drugiego.",
                 "Metoda przeciwnych współczynników: mnożymy równania tak, aby przy jednej niewiadomej były liczby przeciwne, i dodajemy równania stronami.",
                 "Każde równanie to prosta. Proste przecinają się – jedno rozwiązanie; są równoległe – brak rozwiązań; pokrywają się – nieskończenie wiele rozwiązań."],
                [("x + y = 7, x − y = 1", ["dodajemy: 2x = 8", "x = 4, y = 3"], "x = 4, y = 3")],
                [["Podaję tylko x", "Rozwiązaniem układu jest para liczb: x i y"], ["Dodaję równania bez wyrównania współczynników", "Najpierw mnożymy równanie, by współczynniki były przeciwne"]],
                [("Jak sprawdzić rozwiązanie układu?", "Wstaw x i y do obu równań. Oba muszą być prawdziwe."),
                 ("Kiedy układ jest sprzeczny?", "Gdy proste są równoległe i różne – nie mają punktu wspólnego.")])


# ============================================================ 7. własności funkcji
def funkcje():
    def dziedz():
        a = ri(-9, 9)
        r = ri(0, 4)
        za = "x − %d" % a if a > 0 else ("x + %d" % -a if a < 0 else "x")
        if r == 0:
            ans = "ℝ ∖ {%s}" % num(a)
            return W("Wyznacz dziedzinę funkcji f(x) = %s" % FR("1", za), ans, ["ℝ ∖ {%s}" % num(-a) if a else "ℝ ∖ {1}", "ℝ", iv(a, None, True), iv(a, None)],
                     "Mianownik nie może być zerem: %s ≠ 0, więc x ≠ %s. Dziedzina: <b>%s</b>." % (za, num(a), ans))
        if r == 1:
            ans = iv(a, None, True)
            return W("Wyznacz dziedzinę funkcji f(x) = √(%s)" % za, ans, [iv(a, None), iv(None, a, False, True), "ℝ ∖ {%s}" % num(a), iv(-a, None, True) if a else iv(1, None, True)],
                     "Pod pierwiastkiem liczba nieujemna: %s ≥ 0, x ≥ %s. Dziedzina: <b>%s</b>." % (za, num(a), ans))
        if r == 2:
            ans = iv(a, None)
            return W("Wyznacz dziedzinę funkcji f(x) = %s" % FR("1", "√(%s)" % za), ans, [iv(a, None, True), "ℝ ∖ {%s}" % num(a), iv(None, a), iv(-a, None) if a else iv(1, None)],
                     "Pod pierwiastkiem w mianowniku liczba dodatnia: x &gt; %s. Dziedzina: <b>%s</b>." % (num(a), ans))
        if r == 3:
            a = abs(a) or 2
            ans = "ℝ ∖ {%s, %s}" % (num(-a), num(a))
            return W("Wyznacz dziedzinę funkcji f(x) = %s" % FR("x + 1", "x² − %d" % (a * a)), ans, ["ℝ ∖ {%s}" % num(a), "ℝ ∖ {%s}" % num(a * a), "ℝ", "ℝ ∖ {%s}" % num(-1)],
                     "x² − %d = 0 dla x = %s lub x = %s. Dziedzina: <b>%s</b>." % (a * a, num(-a), num(a), ans))
        ans = iv(None, a, False, True)
        za2 = "%d − x" % a if a >= 0 else "%s − x" % num(a)
        if a < 0:
            za2 = MI + "x %s %d" % (MI, -a)
        return W("Wyznacz dziedzinę funkcji f(x) = √(%s)" % za2, ans, [iv(a, None, True), iv(None, a), iv(None, -a, False, True) if a else iv(None, 1, False, True), "ℝ"],
                 "%s ≥ 0, więc x ≤ %s. Dziedzina: <b>%s</b>." % (za2, num(a), ans))

    def wart():
        a, b, c = ri(-3, 3), ri(-6, 6), ri(-9, 9)
        if a == 0:
            a = 1
        x = ri(-4, 4)
        v = a * x * x + b * x + c
        return W("Oblicz f(%s), gdy f(x) = %s." % (num(x), poly([a, b, c])), num(v), [num(a * x * x - b * x + c) if b * x else num(v + 1), num(-a * x * x + b * x + c) if x else num(v + 2), num(a * 2 * x + b * x + c) if a * 2 * x != a * x * x else num(v - 1), num(v + 10)],
                 "f(%s) = %s · %s² + %s · %s + %s = <b>%s</b>." % (num(x), L.sgn(a), L.sgn(x), L.sgn(b), L.sgn(x), L.sgn(c), num(v)))

    def zero():
        r = ri(0, 1)
        if r == 0:
            a = ch([2, 3, 4, 5, -2, -3, -4, 6])
            b = ri(-12, 12)
            if b == 0:
                return None
            z = F(-b, a)
            return W("Wyznacz miejsce zerowe funkcji f(x) = %s." % lin(a, b), "x = %s" % n(z), ["x = %s" % n(-z), "x = %s" % n(F(-a, b)) if F(-a, b) != z else "x = %s" % n(z + 1), "x = %s" % num(b), "x = %s" % n(z + 1)],
                     "%s = 0, %s = %s, <b>x = %s</b>." % (lin(a, b), lin(a, 0), num(-b), n(z)))
        p, q = ri(-8, 8), ri(-8, 8)
        if p == q:
            return None
        f1 = "x − %d" % p if p > 0 else ("x + %d" % -p if p < 0 else "x")
        f2 = "x − %d" % q if q > 0 else ("x + %d" % -q if q < 0 else "x")
        lo, hi = sorted([p, q])
        return W("Wyznacz miejsca zerowe funkcji f(x) = %s(%s)(%s)." % (num(ch([2, -1, 3, -2])), f1, f2), "x = %s lub x = %s" % (num(lo), num(hi)),
                 ["x = %s lub x = %s" % (num(-hi), num(-lo)), "x = %s" % num(hi), "x = %s lub x = %s" % (num(lo), num(hi + 1)), "x = %s lub x = %s" % (num(lo * hi), num(lo + hi)) if lo * hi != lo else "x = 0 lub x = 1"],
                 "Iloczyn jest zerem, gdy jeden z czynników jest zerem: <b>x = %s lub x = %s</b>." % (num(lo), num(hi)))

    def arg():
        a = ch([2, 3, 4, 5, -2, -3])
        b = ri(-9, 9)
        x = ri(-6, 8)
        w = a * x + b
        return W("Dla jakiego argumentu funkcja f(x) = %s przyjmuje wartość %s?" % (lin(a, b), num(w)), "x = %s" % num(x), ["x = %s" % num(a * w + b), "x = %s" % num(-x) if x else "x = 1", "x = %s" % num(x + 1), "x = %s" % num(w)] if w != x else ["x = %s" % num(-x) if x else "x = 1", "x = %s" % num(x + 1), "x = %s" % num(x - 2)],
                 "%s = %s, %s = %s, <b>x = %s</b>." % (lin(a, b), num(w), lin(a, 0), num(w - b), num(x)))

    def punkt():
        a = ch([2, 3, -2, -1, 4, -3])
        b = ri(-6, 6)
        x = ri(-4, 5)
        y = a * x + b
        P = lambda u, v: "(%s; %s)" % (num(u), num(v))
        return W("Który punkt należy do wykresu funkcji f(x) = %s?" % lin(a, b), P(x, y), [P(x, y + 1), P(y, x) if y != x else P(x + 1, y), P(x, -y) if y else P(x, 2), P(-x, y) if x else P(1, y + 3)],
                 "f(%s) = %s, więc do wykresu należy punkt <b>%s</b>." % (num(x), num(y), P(x, y)))

    sets = [("Dziedzina funkcji", [(dziedz, 20)]), ("Wartości funkcji", [(wart, 20)]), ("Miejsca zerowe", [(zero, 20)]), ("Argument dla danej wartości", [(arg, 12), (punkt, 8)]),
            ("Punkty na wykresie", [(punkt, 12), (dziedz, 8)])]
    return unit("wlasnosci-funkcji", "F", "Funkcje i ich własności", "Własności funkcji",
                "Pojęcie funkcji, dziedzina funkcji danej wzorem, obliczanie wartości funkcji, argument dla danej wartości, miejsca zerowe, odczytywanie punktów należących do wykresu.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: funkcje – dziedzina, wartości, miejsca zerowe, punkty na wykresie. 100 zadań z odpowiedziami.",
                "Miejsce zerowe: f(x) = 0", "Dziedzina: bez zera w mianowniku", sets,
                ["Funkcja przyporządkowuje każdemu argumentowi x dokładnie jedną wartość f(x).",
                 "Dziedzina to zbiór argumentów, dla których wzór ma sens: mianownik nie może być zerem, pod pierwiastkiem kwadratowym nie może być liczby ujemnej.",
                 "Miejsce zerowe to argument, dla którego f(x) = 0. Na wykresie – punkt przecięcia z osią OX.",
                 "Punkt (a; b) należy do wykresu, gdy f(a) = b."],
                [("f(x) = 2x − 6, miejsce zerowe", ["2x − 6 = 0", "x = 3"], "x = 3"), ("f(x) = √(x − 4), dziedzina", ["x − 4 ≥ 0"], "⟨4; +∞)")],
                [["Dziedzina √(x − 2) to (2; +∞)", "Pierwiastek z zera istnieje: ⟨2; +∞)"], ["Miejsce zerowe to f(0)", "f(0) to punkt przecięcia z osią OY; miejsce zerowe to x, dla którego f(x) = 0"]],
                [("Czym różni się argument od wartości?", "Argument to x, który wstawiamy do wzoru. Wartość to wynik f(x)."),
                 ("Czy funkcja może mieć kilka miejsc zerowych?", "Tak, np. f(x) = (x − 1)(x + 2) ma dwa: 1 i −2.")])


# ============================================================ 8. funkcja liniowa
def funkcja_liniowa():
    P = lambda u, v: "(%s; %s)" % (num(u), num(v))

    def wsp():
        x1, x2 = ri(-6, 6), ri(-6, 6)
        if x1 == x2:
            return None
        a = F(ri(-6, 6), ch([1, 1, 2, 3]))
        b = ri(-6, 6)
        y1, y2 = a * x1 + b, a * x2 + b
        if y1.denominator != 1 or y2.denominator != 1:
            return None
        return W("Oblicz współczynnik kierunkowy prostej przechodzącej przez punkty A = %s i B = %s." % (P(x1, int(y1)), P(x2, int(y2))), "a = %s" % n(a),
                 ["a = %s" % n(1 / a) if a and 1 / a != a else "a = %s" % n(a + 2), "a = %s" % n(-a) if a else "a = 1", "a = %s" % n(a + 1), "a = %s" % n(F(x2 - x1, 1) / (y2 - y1)) if y2 != y1 and F(x2 - x1, 1) / (y2 - y1) != a else "a = %s" % n(a - 1)],
                 "a = (y<sub>B</sub> − y<sub>A</sub>) : (x<sub>B</sub> − x<sub>A</sub>) = %s : %s = <b>%s</b>." % (num(int(y2 - y1)), num(x2 - x1), n(a)))

    def wzor():
        a, b = ri(-4, 4), ri(-6, 6)
        if a == 0:
            return None
        x1, x2 = ri(-4, 0), ri(1, 4)
        y1, y2 = a * x1 + b, a * x2 + b
        ans = "y = %s" % lin(a, b)
        return W("Wyznacz wzór funkcji liniowej, której wykres przechodzi przez punkty %s i %s." % (P(x1, y1), P(x2, y2)), ans,
                 ["y = %s" % lin(-a, b), "y = %s" % lin(a, -b) if b else "y = %s" % lin(a, 1), "y = %s" % lin(b, a) if b != a else "y = %s" % lin(a + 1, b), "y = %s" % lin(a, y1)] if y1 != b else ["y = %s" % lin(-a, b), "y = %s" % lin(a, -b) if b else "y = %s" % lin(a, 1), "y = %s" % lin(a + 1, b)],
                 "a = %s : %s = %s, b = %s − %s · %s = %s. Wzór: <b>%s</b>." % (num(y2 - y1), num(x2 - x1), num(a), num(y1), num(a), L.sgn(x1), num(b), ans))

    def rown_perp():
        a = ch([F(1), F(2), F(-1), F(-2), F(3), F(1, 2), F(-1, 2), F(-3)])
        b = ri(-5, 5)
        x0, y0 = ri(-4, 4), ri(-6, 6)
        par = L.R.random() < 0.5
        a2 = a if par else -1 / a
        c = y0 - a2 * x0
        if c.denominator != 1:
            return None
        ans = "y = %s" % lin(a2, c)
        return W("Wyznacz równanie prostej %s do prostej y = %s i przechodzącej przez punkt %s." % ("równoległej" if par else "prostopadłej", lin(a, b), P(x0, y0)), ans,
                 ["y = %s" % lin(-1 / a if par else a, y0 - (-1 / a if par else a) * x0), "y = %s" % lin(a2, b) if b != c else "y = %s" % lin(a2, c + 1), "y = %s" % lin(-a2, c), "y = %s" % lin(a2, y0) if y0 != c else "y = %s" % lin(a2, c - 2)],
                 "Proste %s mają %s. a = %s, b = %s − %s · %s = %s. Odpowiedź: <b>%s</b>." % ("równoległe" if par else "prostopadłe", "równe współczynniki kierunkowe" if par else "współczynniki o iloczynie −1", n(a2), num(y0), L.sgn(a2), L.sgn(x0), n(c), ans))

    def mono():
        k = ri(-8, 8)
        s = ch([1, -1])
        km = "m − %d" % k if k > 0 else ("m + %d" % -k if k < 0 else "m")
        if s < 0:
            km = "%d − m" % k if k >= 0 else "%s − m" % num(k)
        b = ri(-6, 6)
        want = ch(["rosnąca", "malejąca"])
        up = (want == "rosnąca") == (s > 0)
        ans = "m ∈ " + (iv(k, None) if up else iv(None, k))
        return W("Dla jakich wartości m funkcja f(x) = (%s)x %s %d jest %s?" % (km, MI if b < 0 else "+", abs(b), want), ans,
                 ["m ∈ " + (iv(None, k) if up else iv(k, None)), "m ∈ " + (iv(k, None, True) if up else iv(None, k, False, True)), "m ∈ " + (iv(-k, None) if up else iv(None, -k)) if k else "m ∈ " + iv(1, None), "m = %s" % num(k)],
                 "Funkcja liniowa jest %s, gdy współczynnik kierunkowy %s: %s %s 0. Odpowiedź: <b>%s</b>." % (want, "jest dodatni" if want == "rosnąca" else "jest ujemny", km, "&gt;" if want == "rosnąca" else "&lt;", ans))

    def oy():
        a, b = ri(-6, 6), ri(-9, 9)
        if a == 0:
            return None
        z = F(-b, a)
        if L.R.random() < 0.5:
            return W("W jakim punkcie wykres funkcji f(x) = %s przecina oś OY?" % lin(a, b), P(0, b), [P(b, 0), P(0, a), P(0, -b) if b else P(0, 1), "(%s; 0)" % n(z) if z != 0 else P(1, 0)],
                     "f(0) = %s, punkt przecięcia z osią OY to <b>%s</b>." % (num(b), P(0, b)))
        return W("W jakim punkcie wykres funkcji f(x) = %s przecina oś OX?" % lin(a, b), "(%s; 0)" % n(z), [P(0, b), "(%s; 0)" % n(-z) if z else P(1, 0), "(%s; 0)" % num(b) if b != z else P(2, 0), "(0; %s)" % n(z) if z else P(0, 3)],
                 "f(x) = 0 dla x = %s, punkt <b>(%s; 0)</b>." % (n(z), n(z)))

    def zast():
        r = ri(0, 2)
        if r == 0:
            st, kk = ch([8, 9, 10, 12]), ch([3, 4, 5, 6])
            km = ri(3, 30)
            return W("Przejazd taksówką kosztuje %d zł za start i %d zł za każdy kilometr. Ile kosztuje kurs na %d km?" % (st, kk, km), "%d zł" % (st + kk * km), ["%d zł" % ((st + kk) * km), "%d zł" % (kk * km), "%d zł" % (st * km + kk), "%d zł" % (st + kk * km + kk)],
                     "k(x) = %dx + %d, k(%d) = <b>%d zł</b>." % (kk, st, km, st + kk * km))
        if r == 1:
            v0, a = ri(10, 40), ri(2, 6)
            t = ri(2, 10)
            return W("Świeca ma %d cm i w każdej godzinie skraca się o %d cm. Ile centymetrów będzie miała po %d h?" % (v0 + a * t + ri(0, 5) * 0, a, t), "%d cm" % v0, ["%d cm" % (v0 + a * t + a * t), "%d cm" % (v0 - a), "%d cm" % (a * t), "%d cm" % (v0 + a)],
                     "h(t) = %d − %dt, h(%d) = <b>%d cm</b>." % (v0 + a * t, a, t, v0))
        ab, za = ch([30, 40, 50, 60]), ch([2, 3, 4, 5])
        gb = ri(5, 40)
        return W("Abonament kosztuje %d zł miesięcznie i %d zł za każdy GB internetu ponad limit. Ile GB ponad limit wykorzystano, gdy rachunek wyniósł %d zł?" % (ab, za, ab + za * gb), "%d GB" % gb,
                 ["%d GB" % (gb + 1), "%d GB" % ((ab + za * gb) // za), "%d GB" % (gb * za), "%d GB" % (gb - 2)], "%d + %dx = %d, %dx = %d, <b>x = %d</b>." % (ab, za, ab + za * gb, za, za * gb, gb))

    sets = [("Współczynnik kierunkowy", [(wsp, 20)]), ("Wzór funkcji przez dwa punkty", [(wzor, 20)]), ("Proste równoległe i prostopadłe", [(rown_perp, 20)]),
            ("Monotoniczność i punkty przecięcia z osiami", [(mono, 10), (oy, 10)]), ("Zastosowania funkcji liniowej", [(zast, 14), (oy, 6)])]
    return unit("funkcja-liniowa", "F", "Funkcja liniowa i jej wykres", "Funkcja liniowa",
                "Funkcja liniowa y = ax + b, współczynnik kierunkowy i wyraz wolny, wzór prostej przez dwa punkty, monotoniczność, proste równoległe i prostopadłe, punkty przecięcia z osiami, zastosowania.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: funkcja liniowa – współczynnik kierunkowy, wzór przez dwa punkty, proste równoległe i prostopadłe. 100 zadań z odpowiedziami.",
                "y = ax + b", "a &gt; 0 – rosnąca, a &lt; 0 – malejąca", sets,
                ["W y = ax + b liczba a to współczynnik kierunkowy (nachylenie), a b – punkt przecięcia z osią OY.",
                 "Współczynnik kierunkowy przez dwa punkty: a = (y₂ − y₁) : (x₂ − x₁).",
                 "Proste równoległe mają równe współczynniki a. Proste prostopadłe – współczynniki o iloczynie −1, np. 2 i −1/2.",
                 "Dla a &gt; 0 funkcja jest rosnąca, dla a &lt; 0 malejąca, dla a = 0 stała."],
                [("Prosta przez (1; 3) i (3; 7)", ["a = (7 − 3) : (3 − 1) = 2", "b = 3 − 2 = 1"], "y = 2x + 1"), ("Prostopadła do y = 2x przez (0; 4)", ["a = −1/2"], "y = −1/2 x + 4")],
                [["Prostopadła do y = 2x ma a = −2", "Iloczyn współczynników to −1: a = −1/2"], ["a = (x₂ − x₁) : (y₂ − y₁)", "Na górze różnica y, na dole różnica x"]],
                [("Co oznacza współczynnik kierunkowy?", "O ile zmienia się y, gdy x rośnie o 1. Dla a = 3 każdy krok w prawo to 3 w górę."),
                 ("Gdzie spotyka się funkcję liniową?", "W rachunkach za taksówkę, prąd, abonament – stała opłata plus koszt za jednostkę.")])


# ============================================================ 9. trygonometria w trójkącie prostokątnym
def trygonometria_prostokatny():
    FN = {"sin": lambda a, b, c: F(a, c), "cos": lambda a, b, c: F(b, c), "tg": lambda a, b, c: F(a, b)}

    def odczyt():
        a, b, c = ch(TRIP)
        if L.R.random() < 0.5:
            a, b = b, a
        f = ch(["sin", "cos", "tg"])
        v = FN[f](a, b, c)
        others = [FN[g](a, b, c) for g in FN if g != f] + [F(c, a), F(b, a)]
        return W("W trójkącie prostokątnym przyprostokątne mają %d i %d, a przeciwprostokątna %d. Oblicz %s α, gdzie α leży naprzeciw boku %d." % (a, b, c, f, a), n(v), [n(x) for x in others if x != v],
                 "%s α = %s = <b>%s</b>." % (f, {"sin": "przyprostokątna naprzeciw : przeciwprostokątna", "cos": "przyprostokątna przy kącie : przeciwprostokątna", "tg": "przyprostokątna naprzeciw : przyprostokątna przy kącie"}[f], n(v)))

    VAL = {("sin", 30): F(1, 2), ("cos", 60): F(1, 2), ("tg", 45): F(1)}
    SURD = {("sin", 30): "1/2", ("sin", 45): "√2/2", ("sin", 60): "√3/2", ("cos", 30): "√3/2", ("cos", 45): "√2/2", ("cos", 60): "1/2", ("tg", 30): "√3/3", ("tg", 45): "1", ("tg", 60): "√3"}
    BANK = [("sin 30° + cos 60°", "1"), ("2 sin 30°", "1"), ("tg 45° − sin 30°", "1/2"), ("sin² 45° + cos² 45°", "1"), ("tg 60° · tg 30°", "1"), ("4 cos² 30°", "3"),
            ("2 sin² 60°", "3/2"), ("sin 60° · cos 30°", "3/4"), ("6 tg² 30°", "2"), ("sin 45° · cos 45°", "1/2"), ("cos² 60° + sin² 30°", "1/2"), ("2 cos 60° + tg 45°", "2"),
            ("tg² 60° − 1", "2"), ("8 sin 30° · cos 60°", "2"), ("sin² 30° + cos² 30°", "1"), ("4 sin 30° − tg 45°", "1"), ("3 tg² 30° + 1", "2"), ("2 sin 45° · √2", "2"),
            ("tg 45° + tg² 60°", "4"), ("10 cos 60°", "5"), ("cos 30° · tg 30°", "1/2"), ("12 sin² 60°", "9"), ("sin 30° · tg 45° · 6", "3"), ("2 tg 30° · √3", "2")]

    def wart():
        if L.R.random() < 0.35:
            f, d = ch(sorted(SURD))
            v = SURD[(f, d)]
            return W("Podaj wartość: %s %d°" % (f, d), v, [x for x in sorted(set(SURD.values())) if x != v][:0] + L.R.sample([x for x in sorted(set(SURD.values())) if x != v], 3),
                     "%s %d° = <b>%s</b>." % (f, d, v))
        q, v = ch(BANK)
        wr = [x for x in ["1", "1/2", "2", "3/2", "3", "3/4", "√3", "0", "4", "5", "9"] if x != v]
        return W("Oblicz: %s" % q, v, L.R.sample(wr, 4), "Podstawiamy wartości: sin 30° = 1/2, sin 45° = √2/2, sin 60° = √3/2, tg 30° = √3/3, tg 60° = √3. Wynik: <b>%s</b>." % v)

    def bok():
        c = 2 * ri(1, 15)
        ang = ch([30, 60, 45])
        naprzeciw = L.R.random() < 0.5
        if ang == 45:
            ans = surd(c // 2, 2) if c > 2 else "√2"
            wr = [num(c // 2), surd(c // 2, 3) if c > 2 else "√3", num(c), surd(c, 2)]
        elif (ang == 30) == naprzeciw:
            ans = num(c // 2)
            wr = [surd(c // 2, 3) if c > 2 else "√3", surd(c // 2, 2) if c > 2 else "√2", num(c), surd(c, 3)]
        else:
            ans = surd(c // 2, 3) if c > 2 else "√3"
            wr = [num(c // 2), surd(c, 3), surd(c // 2, 2) if c > 2 else "√2", num(c * 2)]
        return W("W trójkącie prostokątnym przeciwprostokątna ma %d cm, a jeden kąt ostry %d°. Oblicz długość przyprostokątnej leżącej %s." % (c, ang, "naprzeciw tego kąta" if naprzeciw else "przy tym kącie"), ans + " cm", [w + " cm" for w in wr],
                 "%s %d° = x : %d, więc x = %d · %s = <b>%s cm</b>." % ("sin" if naprzeciw else "cos", ang, c, c, SURD[("sin" if naprzeciw else "cos", ang)], ans))

    def tozs():
        a, b, c = ch(TRIP[:6] + [(8, 15, 17), (7, 24, 25), (20, 21, 29)])
        if L.R.random() < 0.5:
            a, b = b, a
        x = F(a, c)
        g = ch(["cos", "tg"])
        v = F(b, c) if g == "cos" else F(a, b)
        wr = [F(b, a), F(c, b), F(a, c), F(c, a), 1 - x, F(b, c) if g == "tg" else F(a, b)]
        return W("Kąt α jest ostry i sin α = %s. Oblicz %s α." % (fr(x.numerator, x.denominator), g), n(v), [n(w) for w in wr if w != v],
                 "sin² α + cos² α = 1, więc cos α = %s%s. Odpowiedź: <b>%s</b>." % (fi(F(b, c)), ", tg α = sin α : cos α = %s" % fi(F(a, b)) if g == "tg" else "", n(v)))

    def zad():
        r = ri(0, 2)
        if r == 0:
            d = ri(5, 30)
            t = ch(["0,4", "0,5", "0,7", "0,8", "1,2", "1,5", "2"])
            tv = float(t.replace(",", "."))
            h = round(d * tv, 2)
            return W("Promienie słońca padają pod kątem α, dla którego tg α = %s. Cień drzewa ma %d m. Jak wysokie jest drzewo?" % (t, d), dec(h) + " m", [dec(round(d / tv, 2)) + " m", dec(d + tv) + " m", dec(round(h * 2, 2)) + " m", dec(round(h + 1, 2)) + " m"],
                     "tg α = h : %d, h = %d · %s = <b>%s m</b>." % (d, d, t, dec(h)))
        if r == 1:
            L_ = 2 * ri(2, 6)
            ans = surd(L_ // 2, 3)
            return W("Drabina o długości %d m opiera się o ścianę i tworzy z ziemią kąt 60°. Na jakiej wysokości opiera się o ścianę?" % L_, ans + " m", [num(L_ // 2) + " m", surd(L_ // 2, 2) + " m", surd(L_, 3) + " m", num(L_) + " m"],
                     "h = %d · sin 60° = %d · √3/2 = <b>%s m</b>." % (L_, L_, ans))
        d = ri(10, 60)
        return W("Z odległości %d m od wieży widać jej szczyt pod kątem 45°. Jaką wysokość ma wieża (wzrost obserwatora pomijamy)?" % d, "%d m" % d, ["%d m" % (2 * d), surd(d, 2) + " m", "%d m" % (d // 2) if d // 2 != d else "1 m", surd(d, 3) + " m"],
                 "tg 45° = 1, więc h = <b>%d m</b>." % d)

    sets = [("Funkcje trygonometryczne z boków", [(odczyt, 20)]), ("Wartości dla 30°, 45°, 60°", [(wart, 20)]), ("Obliczanie boków", [(bok, 20)]),
            ("Związki między funkcjami", [(tozs, 20)]), ("Zadania praktyczne", [(zad, 14), (bok, 6)])]
    return unit("trygonometria-w-trojkacie-prostokatnym", "T", "Trygonometria w trójkącie prostokątnym", "Trygonometria w trójkącie prostokątnym",
                "Sinus, cosinus i tangens kąta ostrego w trójkącie prostokątnym, wartości dla kątów 30°, 45°, 60°, obliczanie boków, związki sin² α + cos² α = 1 i tg α = sin α : cos α, zadania praktyczne.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: trygonometria w trójkącie prostokątnym – sin, cos, tg, wartości 30°, 45°, 60°, zadania. 100 zadań z odpowiedziami.",
                "sin² α + cos² α = 1", "tg α = sin α : cos α", sets,
                ["sin α = przyprostokątna naprzeciw kąta : przeciwprostokątna. cos α = przyprostokątna przy kącie : przeciwprostokątna. tg α = naprzeciw : przy kącie.",
                 "Warto znać wartości: sin 30° = 1/2, sin 45° = √2/2, sin 60° = √3/2, tg 30° = √3/3, tg 45° = 1, tg 60° = √3.",
                 "Dla kąta ostrego sin² α + cos² α = 1 i tg α = sin α : cos α – dzięki temu z jednej funkcji obliczamy pozostałe."],
                [("Boki 3, 4, 5; kąt naprzeciw 3", ["sin α = 3/5", "cos α = 4/5", "tg α = 3/4"], "sin α = 3/5"), ("sin α = 5/13", ["cos² α = 1 − 25/169 = 144/169"], "cos α = 12/13")],
                [["sin α = przyprostokątna : przyprostokątna", "To tangens. Sinus dzieli przez przeciwprostokątną"], ["sin 60° = 1/2", "sin 60° = √3/2, a 1/2 to sin 30°"]],
                [("Jak zapamiętać wartości dla 30°, 45°, 60°?", "Sinusy rosną: 1/2, √2/2, √3/2. Cosinusy są w odwrotnej kolejności."),
                 ("Do czego służy trygonometria?", "Do obliczania wysokości i odległości, których nie da się zmierzyć bezpośrednio – w geodezji, budownictwie, nawigacji.")])


# ============================================================ 10. podobieństwo i twierdzenie Talesa
def podobienstwo():
    def skala():
        k = ch([F(2), F(3), F(4), F(1, 2), F(3, 2), F(5, 2)])
        a, b, c = ch(TRIP[:5])
        m = ri(1, 3)
        a, b, c = a * m * 2, b * m * 2, c * m * 2
        x = k * b
        if x.denominator != 1:
            return None
        return W("Trójkąt o bokach %d, %d i %d jest podobny do trójkąta, w którym bok odpowiadający bokowi %d ma %s. Ile ma bok odpowiadający bokowi %d?" % (a, b, c, a, n(k * a), b), n(x),
                 [n(b + k * a - a), n(k * c), n(b / k) if b / k != x else n(x + 1), n(x + 2)], "Skala k = %s : %d = %s, więc szukany bok to %d · %s = <b>%s</b>." % (n(k * a), a, n(k), b, n(k), n(x)))

    def pole():
        k = ri(2, 5)
        p = ri(2, 15)
        if L.R.random() < 0.5:
            return W("Trójkąty są podobne w skali %d. Pole mniejszego wynosi %d cm². Jakie jest pole większego?" % (k, p), "%d cm²" % (p * k * k), ["%d cm²" % (p * k), "%d cm²" % (p * k * 2), "%d cm²" % (p + k * k), "%d cm²" % (p * k * k * k)],
                     "Stosunek pól to kwadrat skali: %d · %d² = <b>%d cm²</b>." % (p, k, p * k * k))
        o = ri(5, 30)
        return W("Wielokąty są podobne w skali %d. Obwód mniejszego wynosi %d cm. Jaki jest obwód większego?" % (k, o), "%d cm" % (o * k), ["%d cm" % (o * k * k), "%d cm" % (o + k), "%d cm" % (o * k + k), "%d cm" % (o * (k + 1))],
                 "Stosunek obwodów równa się skali: %d · %d = <b>%d cm</b>." % (o, k, o * k))

    def tales():
        a = ri(2, 9)
        b = ri(2, 9)
        k = ri(2, 4)
        c = a * k
        x = b * k
        if L.R.random() < 0.5:
            return W("Ramiona kąta o wierzchołku O przecięto prostymi równoległymi. Na jednym ramieniu |OA| = %d, |AB| = %d, a na drugim |OC| = %d. Oblicz |CD|." % (a, b, c), num(x), [num(b + c - a), num(c * a // b) if c * a % b == 0 and c * a // b != x else num(x + 1), num(x + 2), num(b * a)] if b * a != x else [num(b + c - a), num(x + 1), num(x + 2)],
                     "Z twierdzenia Talesa: |OA| : |AB| = |OC| : |CD|, czyli %d : %d = %d : x, x = <b>%d</b>." % (a, b, c, x))
        h = ri(2, 4)
        d = ri(3, 12)
        t = d * ri(2, 5)
        return W("Słupek o wysokości %d m rzuca cień długości %d m. W tym samym czasie cień drzewa ma %d m. Jak wysokie jest drzewo?" % (h, d, t), "%s m" % n(F(h * t, d)), ["%s m" % n(F(t * d, h)), "%s m" % n(F(t - d + h)), "%s m" % n(F(h * t, d) + 1), "%s m" % n(F(t, h))],
                 "Trójkąty są podobne: h : %d = %d : %d, h = <b>%s m</b>." % (t, h, d, n(F(h * t, d))))

    def katy():
        r = ri(0, 2)
        if r == 0:
            p, q, s = sorted(L.R.sample(range(1, 8), 3))
            if 180 % (p + q + s):
                return None
            u_ = 180 // (p + q + s)
            return W("Kąty trójkąta mają miary w stosunku %d : %d : %d. Jaka jest miara największego kąta?" % (p, q, s), "%d°" % (s * u_), ["%d°" % (p * u_), "%d°" % (q * u_), "%d°" % (s * 10), "%d°" % (180 - s * u_)] if 180 - s * u_ not in (p * u_, q * u_, s * u_) else ["%d°" % (p * u_), "%d°" % (q * u_), "%d°" % (s * 10 + 5)],
                     "%d + %d + %d = %d części, 1 część = 180° : %d = %d°, największy kąt: <b>%d°</b>." % (p, q, s, p + q + s, p + q + s, u_, s * u_))
        if r == 1:
            a = ri(20, 80)
            return W("W trójkącie równoramiennym kąt przy podstawie ma %d°. Ile ma kąt między ramionami?" % a, "%d°" % (180 - 2 * a), ["%d°" % (180 - a), "%d°" % a, "%d°" % (90 - a) if 90 - a > 0 else "%d°" % (a + 10), "%d°" % (360 - 2 * a)],
                     "180° − 2 · %d° = <b>%d°</b>." % (a, 180 - 2 * a))
        a, b = ri(30, 80), ri(30, 80)
        if a + b >= 170:
            return None
        return W("Dwa kąty trójkąta mają %d° i %d°. Jaki jest kąt zewnętrzny przy trzecim wierzchołku?" % (a, b), "%d°" % (a + b), ["%d°" % (180 - a - b), "%d°" % (360 - a - b), "%d°" % abs(a - b) if a != b else "%d°" % (a + b + 10), "%d°" % (a + b + 10)],
                 "Kąt zewnętrzny równa się sumie dwóch kątów wewnętrznych do niego nieprzyległych: <b>%d°</b>." % (a + b))

    sets = [("Boki trójkątów podobnych", [(skala, 20)]), ("Pola i obwody figur podobnych", [(pole, 20)]), ("Twierdzenie Talesa", [(tales, 20)]), ("Kąty w trójkącie", [(katy, 20)]),
            ("Wszystko razem", [(skala, 6), (pole, 6), (tales, 8)])]
    return unit("podobienstwo-i-twierdzenie-talesa", "G", "Trójkąty podobne i twierdzenie Talesa", "Podobieństwo i twierdzenie Talesa",
                "Kąty w trójkącie, cechy podobieństwa trójkątów, skala podobieństwa, stosunek obwodów i pól figur podobnych, twierdzenie Talesa i jego zastosowania.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 1: trójkąty podobne, skala, pola figur podobnych, twierdzenie Talesa. 100 zadań z odpowiedziami.",
                "Pola figur podobnych: k²", "Obwody figur podobnych: k", sets,
                ["Trójkąty są podobne, gdy mają równe kąty albo boki proporcjonalne. Iloraz odpowiadających boków to skala k.",
                 "Obwody figur podobnych są w stosunku k, a pola – w stosunku k².",
                 "Twierdzenie Talesa: proste równoległe przecinające ramiona kąta wyznaczają na nich odcinki proporcjonalne.",
                 "Suma kątów w trójkącie to 180°. Kąt zewnętrzny równa się sumie dwóch kątów wewnętrznych do niego nieprzyległych."],
                [("Skala 3, pole mniejszego 5 cm²", ["5 · 9"], "45 cm²"), ("|OA| = 4, |AB| = 6, |OC| = 8", ["4 : 6 = 8 : x"], "x = 12")],
                [["Skala 2 – pole też 2 razy większe", "Pole jest k² = 4 razy większe"], ["Porównuję boki nieodpowiadające sobie", "Zestawiamy boki naprzeciw równych kątów"]],
                [("Gdzie stosuje się twierdzenie Talesa?", "Do mierzenia wysokości drzew i budynków po długości cieni oraz przy podziale odcinka na równe części."),
                 ("Czy każde dwa trójkąty równoboczne są podobne?", "Tak, bo mają równe kąty (po 60°).")])


def units(lv):
    return [liczby_rzeczywiste, logarytmy, przedzialy, wzory, rownania_liniowe, uklady, funkcje, funkcja_liniowa, trygonometria_prostokatny, podobienstwo]
