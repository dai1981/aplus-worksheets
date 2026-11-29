# -*- coding: utf-8 -*-
"""Polska / matematyka, liceum, klasy 3–4（zakres podstawowy）:
klasa 3: ciągi liczbowe, ciąg arytmetyczny, ciąg geometryczny, trygonometria kątów do 180°, geometria analityczna, funkcja wykładnicza;
klasa 4: stereometria, statystyka, kombinatoryka, rachunek prawdopodobieństwa."""
import math
from fractions import Fraction as F
import pl_ml as L
from pl_common import pl as plw, zl
from pl_ml import (ri, ch, unit, n, sgn, FR, poly, lin, surd, simp, sq, W, iv, MI, TRIP, num, dec, fr, fi, expr)

P2 = lambda u, v: "(%s; %s)" % (n(u), n(v))
A_ = lambda k: "a<sub>%s</sub>" % k


def nn(v):
    """liczba n·x: '3n', 'n', '−n'"""
    return lin(v, 0, "n")


# ============================================================ 1. ciągi liczbowe
def ciagi():
    def wzor_lin():
        a, b = ch([2, 3, 4, 5, -2, -3, 7]), ri(-9, 9)
        return a, b, lin(a, b, "n")

    def wyraz():
        r = ri(0, 2)
        k = ri(2, 12)
        if r == 0:
            a, b, f = wzor_lin()
            v = a * k + b
            return W("Ciąg określony jest wzorem %s = %s. Oblicz %s." % (A_("n"), f, A_(k)), num(v), [num(v + a), num(v - a), num(a + b) if a + b != v else num(v + 1), num(a * k)],
                     "%s = %s · %d %s %s = <b>%s</b>." % (A_(k), num(a), k, MI if b < 0 else "+", num(abs(b)), num(v)))
        if r == 1:
            p = ri(-6, 6)
            q = ri(-9, 9)
            v = k * k + p * k + q
            return W("Ciąg określony jest wzorem %s = %s. Oblicz %s." % (A_("n"), poly([1, p, q], "n"), A_(k)), num(v), [num(v + 1), num(k * 2 + p * k + q) if k * 2 + p * k + q != v else num(v + 2), num(v - p) if p else num(v + 3), num(k * k)] if k * k != v else [num(v + 1), num(v + 2), num(v - 3)],
                     "%s = %d² %s = <b>%s</b>." % (A_(k), k, ("+ " + num(p * k) if p * k >= 0 else MI + " " + num(-p * k)) + (" + %s" % num(q) if q >= 0 else " − %s" % num(-q)), num(v)))
        c = ri(1, 6)
        b = ri(-5, 9)
        v = F(2 * k + b, k + c)
        return W("Ciąg określony jest wzorem %s = %s. Oblicz %s." % (A_("n"), FR(lin(2, b, "n"), lin(1, c, "n")), A_(k)), n(v), [n(F(2 * k + b, k)), n(v + 1), n(F(2 * k + b + 1, k + c)) if F(2 * k + b + 1, k + c) != v else n(v - 1), n(F(k + c, 2 * k + b)) if 2 * k + b and F(k + c, 2 * k + b) != v else n(v + 2)],
                 "%s = (2 · %d %s %d) : (%d + %d) = <b>%s</b>." % (A_(k), k, MI if b < 0 else "+", abs(b), k, c, n(v)))

    def ktory():
        a, b, f = wzor_lin()
        k = ri(3, 40)
        v = a * k + b
        return W("Który wyraz ciągu %s = %s jest równy %s?" % (A_("n"), f, num(v)), "%s" % A_(k), [A_(k + 1), A_(k - 1), A_(abs(v)) if abs(v) not in (k, k + 1, k - 1) and v else A_(k + 2), A_(k * 2)],
                 "%s = %s, %s = %s, <b>n = %d</b>." % (f, num(v), nn(a), num(v - b), k))

    def mono():
        r = ri(0, 2)
        if r == 0:
            a, b, f = wzor_lin()
            ans = "rosnący" if a > 0 else "malejący"
            return W("Jaki jest ciąg %s = %s?" % (A_("n"), f), ans, [x for x in ["rosnący", "malejący", "stały", "ani rosnący, ani malejący"] if x != ans],
                     "%s − %s = %s, więc ciąg jest <b>%s</b>." % (A_("n+1"), A_("n"), num(a), ans))
        if r == 1:
            k = ri(0, 12)
            ans = "rosnący" if k <= 2 else "ani rosnący, ani malejący"
            return W("Jaki jest ciąg %s = %s?" % (A_("n"), poly([1, -k, 0], "n")), ans, [x for x in ["rosnący", "malejący", "stały", "ani rosnący, ani malejący"] if x != ans],
                     "%s − %s = 2n + 1 − %d. %s Ciąg jest <b>%s</b>." % (A_("n+1"), A_("n"), k, "Ta różnica jest dodatnia dla każdego n." if k <= 2 else "Dla małych n różnica jest ujemna, a dla dużych dodatnia.", ans))
        c = ri(2, 9)
        s = ch([1, -1])
        ans = "malejący" if s > 0 else "rosnący"
        return W("Jaki jest ciąg %s = %s?" % (A_("n"), FR(num(c), "n") if s > 0 else MI + FR(num(c), "n")), ans, [x for x in ["rosnący", "malejący", "stały", "ani rosnący, ani malejący"] if x != ans],
                 "Gdy n rośnie, %d : n maleje, więc ciąg jest <b>%s</b>." % (c, ans))

    def ujemne():
        p = ri(1, 6)
        q = p + ri(2, 12)
        cs = [1, -(p + q), p * q]
        cnt = q - p - 1
        return W("Ile wyrazów ciągu %s = %s jest ujemnych?" % (A_("n"), poly(cs, "n")), num(cnt), [num(cnt + 1), num(cnt + 2), num(q - p) if q - p != cnt else num(cnt + 3), num(max(cnt - 1, 0)) if cnt - 1 >= 0 else num(cnt + 4)],
                 "(n − %d)(n − %d) &lt; 0 dla %d &lt; n &lt; %d, czyli <b>%d</b> wyrazów." % (p, q, p, q, cnt))

    def rekur():
        a1 = ri(-5, 9)
        r = ri(0, 1)
        if r == 0:
            d = ri(-6, 7)
            if d == 0:
                return None
            v = a1 + 3 * d
            return W("Ciąg określony jest rekurencyjnie: %s = %s, %s = %s %s %d. Oblicz %s." % (A_(1), num(a1), A_("n+1"), A_("n"), MI if d < 0 else "+", abs(d), A_(4)), num(v), [num(a1 + 4 * d), num(a1 + 2 * d), num(a1 * d) if a1 * d != v else num(v + 1), num(v + 1)],
                     "%s = %s, %s = %s, <b>%s = %s</b>." % (A_(2), num(a1 + d), A_(3), num(a1 + 2 * d), A_(4), num(v)))
        m = ch([2, 3, -2])
        c = ri(-3, 3)
        a2 = m * a1 + c
        a3 = m * a2 + c
        a4 = m * a3 + c
        if abs(a4) > 1000:
            return None
        return W("Ciąg określony jest rekurencyjnie: %s = %s, %s = %s%s. Oblicz %s." % (A_(1), num(a1), A_("n+1"), "%s%s" % (num(m) if m != 1 else "", A_("n")), "" if c == 0 else " %s %d" % (MI if c < 0 else "+", abs(c)), A_(4)), num(a4), [num(a3), num(m * a4 + c), num(a4 + c) if c else num(a4 + 1), num(a1 * m ** 3)] if a1 * m ** 3 != a4 else [num(a3), num(m * a4 + c), num(a4 + 5)],
                 "%s = %s, %s = %s, <b>%s = %s</b>." % (A_(2), num(a2), A_(3), num(a3), A_(4), num(a4)))

    sets = [("Wyrazy ciągu", [(wyraz, 20)]), ("Który to wyraz?", [(ktory, 20)]), ("Monotoniczność ciągu", [(mono, 20)]), ("Wyrazy dodatnie i ujemne", [(ujemne, 12), (wyraz, 8)]),
            ("Ciągi rekurencyjne", [(rekur, 20)])]
    return unit("ciagi-liczbowe", "C", "Ciągi liczbowe", "Ciągi liczbowe",
                "Ciąg liczbowy określony wzorem ogólnym i rekurencyjnie, obliczanie wyrazów, sprawdzanie, który wyraz ma daną wartość, monotoniczność ciągu, liczba wyrazów spełniających warunek.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: ciągi liczbowe – wzór ogólny, wzór rekurencyjny, monotoniczność. 100 zadań z odpowiedziami.",
                "aₙ – wyraz o numerze n", "Rosnący: aₙ₊₁ − aₙ &gt; 0", sets,
                ["Ciąg to funkcja, której argumentami są liczby naturalne 1, 2, 3, … Wyraz o numerze n zapisujemy aₙ.",
                 "Aby sprawdzić, który wyraz ma daną wartość, rozwiązujemy równanie aₙ = liczba; n musi być liczbą naturalną.",
                 "Ciąg jest rosnący, gdy aₙ₊₁ − aₙ &gt; 0 dla każdego n, a malejący, gdy ta różnica jest zawsze ujemna.",
                 "We wzorze rekurencyjnym podajemy pierwszy wyraz i sposób obliczania kolejnego z poprzedniego."],
                [("aₙ = 3n − 2, który wyraz to 40?", ["3n − 2 = 40", "n = 14"], "a₁₄"), ("aₙ = 5 − 2n", ["aₙ₊₁ − aₙ = −2"], "ciąg malejący")],
                [["n = 4,5 też jest numerem wyrazu", "Numer wyrazu musi być liczbą naturalną"], ["aₙ₊₁ to aₙ + 1", "aₙ₊₁ to wyraz o numerze n + 1: wstawiamy n + 1 do wzoru"]],
                [("Czym różni się wzór ogólny od rekurencyjnego?", "Wzór ogólny daje każdy wyraz od razu. Wzór rekurencyjny – kolejny wyraz z poprzedniego."),
                 ("Czy ciąg może nie być ani rosnący, ani malejący?", "Tak, np. aₙ = (−1)ⁿ ma wyrazy −1, 1, −1, 1, …")])


# ============================================================ 2. ciąg arytmetyczny
def arytmetyczny():
    def r_an():
        a1, r = ri(-10, 15), ri(-6, 7)
        if r == 0:
            return None
        k = ri(5, 30)
        v = a1 + (k - 1) * r
        if L.R.random() < 0.5:
            return W("W ciągu arytmetycznym %s = %s, %s = %s. Oblicz %s." % (A_(1), num(a1), A_(2), num(a1 + r), A_(k)), num(v), [num(a1 + k * r), num(a1 * k) if a1 * k != v else num(v + 1), num(v - r), num(k * r)] if k * r != v else [num(a1 + k * r), num(v - r), num(v + 2)],
                     "r = %s, %s = %s + %d · %s = <b>%s</b>." % (num(r), A_(k), num(a1), k - 1, sgn(r), num(v)))
        i, j = sorted(L.R.sample(range(2, 12), 2))
        ai, aj = a1 + (i - 1) * r, a1 + (j - 1) * r
        return W("W ciągu arytmetycznym %s = %s i %s = %s. Oblicz różnicę r." % (A_(i), num(ai), A_(j), num(aj)), "r = %s" % num(r), ["r = %s" % n(F(aj - ai, j - i + 1)) if F(aj - ai, j - i + 1) != r else "r = %s" % num(r + 1), "r = %s" % num(aj - ai) if aj - ai != r else "r = %s" % num(r - 1), "r = %s" % num(-r), "r = %s" % num(r * 2)],
                 "%s − %s = %d · r, %s = %dr, <b>r = %s</b>." % (A_(j), A_(i), j - i, num(aj - ai), j - i, num(r)))

    def suma():
        a1, r = ri(-5, 12), ri(-3, 6)
        k = ri(5, 25)
        S = (2 * a1 + (k - 1) * r) * k // 2
        if (2 * a1 + (k - 1) * r) * k % 2:
            return None
        if L.R.random() < 0.5:
            return W("Oblicz sumę %d początkowych wyrazów ciągu arytmetycznego, w którym %s = %s i r = %s." % (k, A_(1), num(a1), num(r)), num(S), [num((a1 + a1 + k * r) * k // 2) if (a1 + a1 + k * r) * k % 2 == 0 and (a1 + a1 + k * r) * k // 2 != S else num(S + k), num(a1 * k), num(S + r), num((a1 + (k - 1) * r) * k)] if a1 * k != S else [num(S + k), num(S + r), num(S - 1)],
                     "S = (2%s + (n − 1)r) · n : 2 = (%s + %s) · %d : 2 = <b>%s</b>." % (A_(1), num(2 * a1), num((k - 1) * r), k, num(S)))
        N = ri(10, 100)
        S2 = N * (N + 1) // 2
        return W("Oblicz sumę wszystkich liczb naturalnych od 1 do %d." % N, num(S2), [num(N * N // 2), num(N * (N - 1) // 2), num(S2 + N), num(N * (N + 1))],
                 "To ciąg arytmetyczny: S = (1 + %d) · %d : 2 = <b>%s</b>." % (N, N, num(S2)))

    def srodek():
        r = ri(0, 1)
        if r == 0:
            a, b = ri(-10, 20), ri(-10, 20)
            if (a + b) % 2 or a == b:
                return None
            return W("Liczby %s, x, %s są kolejnymi wyrazami ciągu arytmetycznego. Oblicz x." % (num(a), num(b)), "x = %s" % num((a + b) // 2), ["x = %s" % num(a + b), "x = %s" % num(b - a) if b - a != (a + b) // 2 else "x = %s" % num((a + b) // 2 + 1), "x = %s" % num((a + b) // 2 + 1), "x = %s" % num(a * b) if a * b != (a + b) // 2 else "x = %s" % num((a + b) // 2 - 2)],
                     "Środkowy wyraz to średnia sąsiednich: x = (%s + %s) : 2 = <b>%s</b>." % (num(a), sgn(b), num((a + b) // 2)))
        x = ri(-5, 8)
        p, q = ri(1, 4), ri(1, 5)
        # (x − p), 2x + c, (5x − q) →  2(2x + c) = (x − p) + (5x − q) → 4x + 2c = 6x − p − q → c = (2x − p − q)/2
        if (2 * x - p - q) % 2:
            return None
        c = (2 * x - p - q) // 2
        return W("Liczby x − %d, 2x %s %d, 5x − %d są kolejnymi wyrazami ciągu arytmetycznego. Oblicz x." % (p, MI if c < 0 else "+", abs(c), q), "x = %s" % num(x), ["x = %s" % num(x + 1), "x = %s" % num(-x) if x else "x = 2", "x = %s" % num(x - 2), "x = %s" % num(c)] if c != x else ["x = %s" % num(x + 1), "x = %s" % num(-x) if x else "x = 2", "x = %s" % num(x - 2)],
                 "2(2x %s %d) = (x − %d) + (5x − %d), skąd <b>x = %s</b>." % (MI if c < 0 else "+", abs(c), p, q, num(x)))

    def zad():
        r = ri(0, 2)
        if r == 0:
            a, d, k = ri(8, 20), ri(1, 4), ri(8, 25)
            S = (2 * a + (k - 1) * d) * k // 2
            if (2 * a + (k - 1) * d) * k % 2:
                return None
            return W("W pierwszym rzędzie amfiteatru jest %d miejsc, a w każdym następnym o %d więcej. Ile miejsc jest w %d rzędach?" % (a, d, k), num(S), [num(a * k), num((a + (k - 1) * d) * k), num(S + a), num(S - d * k)],
                     "S = (2 · %d + %d · %d) · %d : 2 = <b>%s</b>." % (a, k - 1, d, k, num(S)))
        if r == 1:
            a, d, k = ri(20, 100), ch([5, 10, 15, 20]), ri(6, 12)
            v = a + (k - 1) * d
            return W("Ola odkłada w pierwszym tygodniu %d zł, a w każdym kolejnym o %d zł więcej. Ile odłoży w %d. tygodniu?" % (a, d, k), "%s zł" % num(v), ["%s zł" % num(a + k * d), "%s zł" % num(a * k), "%s zł" % num((2 * a + (k - 1) * d) * k // 2), "%s zł" % num(v - d)],
                     "%s = %d + %d · %d = <b>%s zł</b>." % (A_(k), a, k - 1, d, num(v)))
        a, d = ri(5, 30), ri(2, 9)
        k = ri(5, 30)
        v = a + (k - 1) * d
        return W("Ile wyrazów ma ciąg arytmetyczny %d, %d, %d, …, %d?" % (a, a + d, a + 2 * d, v), num(k), [num(k - 1), num(k + 1), num((v - a) // d + 2), num(v // d) if v // d not in (k, k - 1, k + 1) else num(k + 3)],
                 "%d + (n − 1) · %d = %d, n − 1 = %d, <b>n = %d</b>." % (a, d, v, k - 1, k))

    sets = [("Wyraz ogólny i różnica", [(r_an, 20)]), ("Suma wyrazów", [(suma, 20)]), ("Trzy kolejne wyrazy", [(srodek, 20)]), ("Zadania z treścią", [(zad, 20)]),
            ("Wszystko razem", [(r_an, 7), (suma, 7), (srodek, 6)])]
    return unit("ciag-arytmetyczny", "C", "Ciąg arytmetyczny", "Ciąg arytmetyczny",
                "Ciąg arytmetyczny: różnica, wzór na n-ty wyraz, suma n początkowych wyrazów, warunek na trzy kolejne wyrazy, zastosowania w zadaniach praktycznych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: ciąg arytmetyczny – wzór na n-ty wyraz, różnica, suma wyrazów, zadania. 100 zadań z odpowiedziami.",
                "aₙ = a₁ + (n − 1)r", "Sₙ = (a₁ + aₙ) · n : 2", sets,
                ["W ciągu arytmetycznym każdy wyraz powstaje z poprzedniego przez dodanie tej samej liczby r (różnicy).",
                 "Wzór ogólny: aₙ = a₁ + (n − 1)r. Suma n początkowych wyrazów: Sₙ = (a₁ + aₙ) · n : 2.",
                 "Trzy liczby a, b, c tworzą ciąg arytmetyczny, gdy b jest średnią arytmetyczną: 2b = a + c."],
                [("a₁ = 3, r = 4, a₁₀ = ?", ["3 + 9 · 4"], "39"), ("1 + 2 + … + 100", ["(1 + 100) · 100 : 2"], "5050")],
                [["aₙ = a₁ + nr", "Do a₁ dodajemy (n − 1) razy r"], ["Sₙ = (a₁ + aₙ) · n", "Trzeba jeszcze podzielić przez 2"]],
                [("Jak sprawdzić, czy ciąg jest arytmetyczny?", "Sprawdź, czy różnica między każdymi dwoma kolejnymi wyrazami jest taka sama."),
                 ("Skąd wzór na sumę?", "Dodajemy wyrazy w parach od końców: pierwszy z ostatnim, drugi z przedostatnim – każda para daje tę samą sumę.")])


# ============================================================ 3. ciąg geometryczny
def geometryczny():
    def q_an():
        a1 = ch([1, 2, 3, 4, 5, -2, -3])
        q = ch([F(2), F(3), F(-2), F(1, 2), F(-1, 2), F(1, 3)])
        k = ri(3, 7)
        v = a1 * q ** (k - 1)
        if abs(v) > 5000:
            return None
        if L.R.random() < 0.5:
            return W("W ciągu geometrycznym %s = %s, %s = %s. Oblicz %s." % (A_(1), num(a1), A_(2), n(a1 * q), A_(k)), n(v), [n(a1 * q ** k), n(a1 * q * (k - 1)) if a1 * q * (k - 1) != v else n(v + 1), n(-v), n(a1 * q ** (k - 2))],
                     "q = %s, %s = %s · (%s)<sup>%d</sup> = <b>%s</b>." % (n(q), A_(k), num(a1), n(q), k - 1, n(v)))
        return W("W ciągu geometrycznym %s = %s i %s = %s. Oblicz iloraz q." % (A_(1), num(a1), A_(2), n(a1 * q)), "q = %s" % n(q), ["q = %s" % n(1 / q), "q = %s" % n(a1 * q - a1) if a1 * q - a1 != q else "q = %s" % n(q + 1), "q = %s" % n(-q), "q = %s" % n(q * q) if q * q != q else "q = 1"],
                 "q = %s : %s = <b>%s</b>." % (A_(2), A_(1), n(q)))

    def srodek():
        a = ch([1, 2, 3, 4, 5, 6, 8, 9])
        q = ch([2, 3, 4, 5])
        b = a * q * q
        x = a * q
        return W("Liczby %s, x, %s są kolejnymi wyrazami ciągu geometrycznego o wyrazach dodatnich. Oblicz x." % (num(a), num(b)), "x = %s" % num(x), ["x = %s" % n(F(a + b, 2)), "x = %s" % num(a * b), "x = %s" % num(x + q), "x = %s" % num(-x)],
                 "x² = %s · %s = %s, x = <b>%s</b>." % (num(a), num(b), num(a * b), num(x)))

    def suma():
        a1 = ch([1, 2, 3, 4, 5])
        q = ch([2, 3, -2])
        k = ri(3, 8)
        S = a1 * (q ** k - 1) // (q - 1)
        if abs(S) > 50000:
            return None
        return W("Oblicz sumę %d początkowych wyrazów ciągu geometrycznego, w którym %s = %s i q = %s." % (k, A_(1), num(a1), num(q)), num(S), [num(a1 * q ** (k - 1)), num(a1 * (q ** (k + 1) - 1) // (q - 1)), num(a1 * k * q), num(S + 1)],
                 "S = %s · (q<sup>n</sup> − 1) : (q − 1) = %s · (%s − 1) : %s = <b>%s</b>." % (A_(1), num(a1), num(q ** k), num(q - 1), num(S)))

    def procent():
        r = ri(0, 1)
        if r == 0:
            k = ri(2, 20) * 1000
            p = ch([2, 3, 4, 5, 6, 8, 10])
            t = ri(2, 4)
            v = k * (1 + p / 100.0) ** t
            gr = int(round(v * 100))
            return W("Na lokatę wpłacono %s zł na %d%% rocznie z roczną kapitalizacją odsetek. Ile będzie na koncie po %d latach?" % (num(k), p, t), zl(gr),
                     [zl(int(round(k * (1 + p * t / 100.0) * 100))), zl(int(round(k * (1 + p / 100.0) ** (t - 1) * 100))), zl(int(round(k * (1 + p / 100.0) ** (t + 1) * 100))), zl(gr + 10000)],
                     "Kwoty tworzą ciąg geometryczny o ilorazie %s: %s · %s<sup>%d</sup> ≈ <b>%s</b>." % (dec(1 + p / 100.0), num(k), dec(1 + p / 100.0), t, zl(gr)))
        N0 = ch([100, 200, 500, 1000, 50])
        T = ch([1, 2, 3, 4])
        t = T * ri(2, 5)
        v = N0 * 2 ** (t // T)
        return W("Liczba bakterii podwaja się co %d %s. Na początku było ich %s. Ile będzie po %d godzinach?" % (T, plw(T, "godzinę", "godziny", "godzin"), num(N0), t), num(v), [num(N0 * 2 * (t // T)), num(N0 * 2 ** (t // T - 1)), num(N0 * 2 ** (t // T + 1)), num(N0 * t)],
                     "Podwojeń jest %d : %d = %d, więc %s · 2<sup>%d</sup> = <b>%s</b>." % (t, T, t // T, num(N0), t // T, num(v)))

    def ktory():
        a1 = ch([1, 2, 3, 5])
        q = ch([2, 3])
        k = ri(4, 10)
        v = a1 * q ** (k - 1)
        if v > 100000:
            return None
        return W("Który wyraz ciągu geometrycznego %s, %s, %s, … jest równy %s?" % (num(a1), num(a1 * q), num(a1 * q * q), num(v)), A_(k), [A_(k + 1), A_(k - 1), A_(k + 2), A_(2 * k)],
                 "%s · %d<sup>n − 1</sup> = %s, %d<sup>n − 1</sup> = %s = %d<sup>%d</sup>, <b>n = %d</b>." % (num(a1), q, num(v), q, num(v // a1), q, k - 1, k))

    sets = [("Iloraz i n-ty wyraz", [(q_an, 20)]), ("Trzy kolejne wyrazy", [(srodek, 20)]), ("Suma wyrazów", [(suma, 20)]), ("Procent składany i wzrost", [(procent, 20)]),
            ("Wszystko razem", [(ktory, 10), (q_an, 5), (suma, 5)])]
    return unit("ciag-geometryczny", "C", "Ciąg geometryczny i procent składany", "Ciąg geometryczny",
                "Ciąg geometryczny: iloraz, wzór na n-ty wyraz, suma n początkowych wyrazów, warunek na trzy kolejne wyrazy, procent składany i wzrost wykładniczy.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: ciąg geometryczny – iloraz, n-ty wyraz, suma, procent składany. 100 zadań z odpowiedziami.",
                "aₙ = a₁ · qⁿ⁻¹", "b² = a · c dla trzech kolejnych wyrazów", sets,
                ["W ciągu geometrycznym każdy wyraz powstaje z poprzedniego przez pomnożenie przez tę samą liczbę q (iloraz).",
                 "Wzór ogólny: aₙ = a₁ · qⁿ⁻¹. Suma n początkowych wyrazów dla q ≠ 1: Sₙ = a₁ · (qⁿ − 1) : (q − 1).",
                 "Trzy liczby a, b, c tworzą ciąg geometryczny, gdy b² = a · c.",
                 "Kapitał na lokacie z kapitalizacją roczną p% rośnie jak ciąg geometryczny o ilorazie 1 + p/100."],
                [("a₁ = 3, q = 2, a₅ = ?", ["3 · 2⁴"], "48"), ("Lokata 1000 zł, 5%, 2 lata", ["1000 · 1,05²"], "1102,50 zł")],
                [["aₙ = a₁ · qⁿ", "Wykładnik to n − 1"], ["Procent składany liczę jak prosty: 1000 + 2 · 50", "Odsetki doliczamy do kapitału: 1000 · 1,05 · 1,05"]],
                [("Czym różni się ciąg geometryczny od arytmetycznego?", "W arytmetycznym dodajemy stałą liczbę, w geometrycznym mnożymy przez stałą liczbę."),
                 ("Gdzie spotyka się ciąg geometryczny?", "W lokatach i kredytach, wzroście liczby bakterii, rozpadzie promieniotwórczym.")])


# ============================================================ 4. trygonometria kątów do 180°
def trygonometria_180():
    VAL = {("sin", 120): "√3/2", ("sin", 135): "√2/2", ("sin", 150): "1/2", ("cos", 120): MI + "1/2", ("cos", 135): MI + "√2/2", ("cos", 150): MI + "√3/2",
           ("tg", 120): MI + "√3", ("tg", 135): MI + "1", ("tg", 150): MI + "√3/3", ("cos", 90): "0", ("sin", 90): "1", ("sin", 180): "0", ("cos", 180): MI + "1"}
    ALLV = sorted(set(VAL.values()) | {"√3/2", "√2/2", "1/2", "√3", "1", "√3/3"})

    BANK = [("sin 150° + cos 120°", "0"), ("sin 120° · cos 150°", MI + "3/4"), ("tg 135° + tg 45°", "0"), ("2 cos 120°", MI + "1"), ("sin² 135° + cos² 135°", "1"),
            ("4 sin 150° · cos 60°", "1"), ("cos 180° + sin 90°", "0"), ("tg 120° · tg 30°", MI + "1"), ("2 sin 150° − tg 135°", "2"), ("cos² 150°", "3/4"),
            ("sin 135° · cos 135°", MI + "1/2"), ("6 cos 120° · sin 30°", MI + "3/2"), ("sin 90° − cos 120°", "3/2"), ("tg² 150°", "1/3"), ("cos 120° + cos 60°", "0"),
            ("sin 120° − sin 60°", "0"), ("2 sin² 120°", "3/2"), ("tg 135° · cos 180°", "1")]
    BV = sorted({v for _, v in BANK} | {"1/2", MI + "1/4", "2", "√3"})

    def wyr():
        q, v = ch(BANK)
        return W("Oblicz: %s" % q, v, L.R.sample([x for x in BV if x != v], 4), "Korzystamy z wzorów sin(180° − α) = sin α, cos(180° − α) = −cos α. Wynik: <b>%s</b>." % v)

    def wart():
        f, a = ch(sorted(VAL))
        v = VAL[(f, a)]
        return W("Podaj wartość: %s %d°" % (f, a), v, L.R.sample([x for x in ALLV if x != v], 4),
                 "%s %d° = %s%s(180° − %d°) = <b>%s</b>." % (f, a, "" if f == "sin" else MI, f, a, v) if a not in (90, 180) else "%s %d° = <b>%s</b>." % (f, a, v))

    def znak():
        a, b, c = ch(TRIP[:6] + [(8, 15, 17), (7, 24, 25), (20, 21, 29)])
        if L.R.random() < 0.5:
            a, b = b, a
        g = ch(["cos", "tg"])
        v = F(-b, c) if g == "cos" else F(-a, b)
        wr = [-v, F(-c, b), F(a, c), F(-a, c), F(b, a)]
        return W("Kąt α jest rozwarty i sin α = %s. Oblicz %s α." % (fr(a, c), g), n(v), [n(x) for x in wr if x != v],
                 "cos² α = 1 − sin² α = %s, a dla kąta rozwartego cosinus jest ujemny: cos α = %s%s. Odpowiedź: <b>%s</b>." % (fi(F(b * b, c * c)), n(F(-b, c)), ", tg α = sin α : cos α = %s" % n(F(-a, b)) if g == "tg" else "", n(v)))

    def cosinusy():
        a, b = ri(2, 9), ri(2, 9)
        g = ch([60, 120, 90])
        c2 = a * a + b * b - (a * b if g == 60 else (-a * b if g == 120 else 0))
        ans = sq(c2)
        wr = [sq(a * a + b * b + (a * b if g == 60 else (-a * b if g == 120 else a * b))), sq(a * a + b * b) if g != 90 else sq(a * a + b * b + a * b), num(a + b), sq(abs(a * a - b * b) or 3)]
        return W("Trójkąt ma boki %d i %d, a kąt między nimi %d°. Oblicz długość trzeciego boku." % (a, b, g), ans, wr,
                 "Twierdzenie cosinusów: c² = %d + %d − 2 · %d · %d · cos %d° = %d, c = <b>%s</b>." % (a * a, b * b, a, b, g, c2, ans))

    def sinusy():
        a = ri(2, 12)
        al = ch([30, 90, 45, 60, 150, 120, 135])
        if al in (30, 150):
            Rr = num(a)
        elif al == 90:
            Rr = n(F(a, 2))
        elif al in (45, 135):
            Rr = surd(1, 2) if a == 2 else (n(F(a, 2)) + "√2" if F(a, 2) != 1 else "√2")
        else:
            v = F(a, 3)
            Rr = (n(v) if v != 1 else "") + "√3"
        wr = [num(2 * a), n(F(a, 2)) if Rr != n(F(a, 2)) else num(a), (n(F(a, 2)) + "√3") if "√3" not in Rr else num(a), (n(F(a, 2)) + "√2") if "√2" not in Rr else num(2 * a + 1)]
        return W("W trójkącie bok o długości %d leży naprzeciw kąta %d°. Oblicz promień okręgu opisanego na tym trójkącie." % (a, al), "R = " + Rr, ["R = " + w for w in wr],
                 "Twierdzenie sinusów: %d : sin %d° = 2R, R = %d : (2 sin %d°) = <b>%s</b>." % (a, al, a, al, Rr))

    def tozs():
        t = ch([F(2), F(3), F(1, 2), F(1, 3), F(3, 4), F(4, 3), F(5, 12), F(12, 5), F(4), F(1, 4)])
        v = t / (1 + t * t)
        wr = [t / (1 + t), 1 / (1 + t * t), t, t * t / (1 + t * t), F(1, 2) if v != F(1, 2) else F(1, 3)]
        return W("Kąt α jest ostry i tg α = %s. Oblicz sin α · cos α." % n(t), n(v), [n(x) for x in wr if x != v],
                 "sin α · cos α = tg α · cos² α = tg α : (1 + tg² α) = %s : %s = <b>%s</b>." % (n(t), n(1 + t * t), n(v)))

    def tozs2():
        a, b, c = ch(TRIP[:6] + [(8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)])
        if L.R.random() < 0.5:
            a, b = b, a
        g = ch(["sin", "cos"])
        v = F(a, c) if g == "sin" else F(b, c)
        wr = [F(b, c) if g == "sin" else F(a, c), F(a, b), F(c, a), F(b, a), F(a + b, c)]
        return W("Kąt α jest ostry i tg α = %s. Oblicz %s α." % (fr(a, b), g), n(v), [n(x) for x in wr if x != v],
                 "Rysujemy trójkąt prostokątny o przyprostokątnych %d i %d. Przeciwprostokątna: √(%d + %d) = %d. %s α = <b>%s</b>." % (a, b, a * a, b * b, c, g, n(v)))

    sets = [("Wartości dla kątów do 180°", [(wart, 9), (wyr, 11)]), ("Kąt rozwarty – znaki funkcji", [(znak, 20)]), ("Twierdzenie cosinusów", [(cosinusy, 20)]), ("Twierdzenie sinusów", [(sinusy, 20)]),
            ("Tożsamości trygonometryczne", [(tozs, 8), (tozs2, 12)])]
    return unit("trygonometria-katy-do-180", "T", "Trygonometria kątów od 0° do 180°", "Trygonometria do 180°",
                "Funkcje trygonometryczne kątów od 0° do 180°, wzory redukcyjne sin(180° − α) i cos(180° − α), znaki funkcji dla kąta rozwartego, tożsamości trygonometryczne, twierdzenie sinusów i twierdzenie cosinusów.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: trygonometria do 180° – kąt rozwarty, twierdzenie sinusów i cosinusów, tożsamości. 100 zadań z odpowiedziami.",
                "sin(180° − α) = sin α", "cos(180° − α) = −cos α", sets,
                ["Dla kąta rozwartego sinus jest dodatni, a cosinus i tangens ujemne: sin 120° = sin 60°, cos 120° = −cos 60°.",
                 "Twierdzenie cosinusów: c² = a² + b² − 2ab cos γ. Dla γ = 90° to twierdzenie Pitagorasa.",
                 "Twierdzenie sinusów: a : sin α = b : sin β = c : sin γ = 2R, gdzie R to promień okręgu opisanego.",
                 "Tożsamości: sin² α + cos² α = 1, tg α = sin α : cos α."],
                [("cos 150°", ["−cos 30°"], "−√3/2"), ("a = 5, b = 3, γ = 120°", ["c² = 25 + 9 + 15 = 49"], "c = 7")],
                [["cos 120° = 1/2", "Kąt rozwarty – cosinus ujemny: cos 120° = −1/2"], ["W twierdzeniu cosinusów zawsze odejmuję", "Dla kąta rozwartego cos γ &lt; 0, więc −2ab cos γ dodaje się"]],
                [("Kiedy stosować twierdzenie cosinusów?", "Gdy znamy dwa boki i kąt między nimi albo trzy boki trójkąta."),
                 ("Po co twierdzenie sinusów?", "Gdy znamy bok i kąt naprzeciw niego – pozwala obliczyć inne boki lub promień okręgu opisanego.")])


# ============================================================ 5. geometria analityczna
def geometria_analityczna():
    def odl():
        x1, y1 = ri(-6, 6), ri(-6, 6)
        if L.R.random() < 0.6:
            a, b, c = ch(TRIP[:6])
            dx, dy = a * ch([1, -1]), b * ch([1, -1])
            ans = num(c)
        else:
            dx, dy = ri(-5, 5), ri(-5, 5)
            if dx == 0 or dy == 0:
                return None
            ans = sq(dx * dx + dy * dy)
            if "√" not in ans:
                return None
        x2, y2 = x1 + dx, y1 + dy
        return W("Oblicz długość odcinka AB, gdy A = %s i B = %s." % (P2(x1, y1), P2(x2, y2)), ans, [num(abs(dx) + abs(dy)), sq(dx * dx + dy * dy + 2) if dx * dx + dy * dy + 2 else "1", num(dx * dx + dy * dy), sq(abs(dx * dx - dy * dy)) if dx * dx != dy * dy else "2"],
                 "|AB| = √((%s)² + (%s)²) = √%d = <b>%s</b>." % (num(dx), num(dy), dx * dx + dy * dy, ans))

    def srodek():
        x1, y1, x2, y2 = ri(-8, 8), ri(-8, 8), ri(-8, 8), ri(-8, 8)
        if (x1, y1) == (x2, y2):
            return None
        S = (F(x1 + x2, 2), F(y1 + y2, 2))
        if L.R.random() < 0.5:
            return W("Wyznacz środek odcinka AB, gdy A = %s i B = %s." % (P2(x1, y1), P2(x2, y2)), P2(*S), [P2(x1 + x2, y1 + y2), P2(F(x2 - x1, 2), F(y2 - y1, 2)), P2(S[1], S[0]) if S[0] != S[1] else P2(S[0] + 1, S[1]), P2(S[0], -S[1]) if S[1] else P2(S[0], 1)],
                     "S = ((x₁ + x₂) : 2; (y₁ + y₂) : 2) = <b>%s</b>." % P2(*S))
        return W("Punkt S = %s jest środkiem odcinka AB, a A = %s. Wyznacz B." % (P2(*S), P2(x1, y1)), P2(x2, y2), [P2(2 * x1 - S[0], 2 * y1 - S[1]), P2(S[0] - x1, S[1] - y1), P2(x1 + S[0], y1 + S[1]), P2(-x2, y2) if x2 else P2(1, y2)],
                 "B = (2 · %s − %s; 2 · %s − %s) = <b>%s</b>." % (n(S[0]), sgn(x1), n(S[1]), sgn(y1), P2(x2, y2)))

    def param():
        a = ri(-5, 5)
        if a == 0:
            return None
        k = ri(-6, 6)
        if L.R.random() < 0.5:
            return W("Dla jakiego m proste y = (m %s %d)x + 1 i y = %sx − 4 są równoległe?" % (MI if k > 0 else "+", abs(k), num(a) if abs(a) != 1 else ("" if a == 1 else MI)), "m = %s" % num(a + k), ["m = %s" % num(a - k), "m = %s" % num(k), "m = %s" % n(k - F(1, a)), "m = %s" % num(-a + k)],
                     "Proste równoległe mają równe współczynniki: m %s %d = %s, <b>m = %s</b>." % (MI if k > 0 else "+", abs(k), num(a), num(a + k)))
        m = k - F(1, a)
        return W("Dla jakiego m proste y = (m %s %d)x + 1 i y = %sx − 4 są prostopadłe?" % (MI if k > 0 else "+", abs(k), num(a) if abs(a) != 1 else ("" if a == 1 else MI)), "m = %s" % n(m), ["m = %s" % num(a + k), "m = %s" % n(k + F(1, a)), "m = %s" % n(-m) if m else "m = 1", "m = %s" % num(-a + k)],
                 "Iloczyn współczynników to −1: (m %s %d) · %s = −1, <b>m = %s</b>." % (MI if k > 0 else "+", abs(k), sgn(a), n(m)))

    def okrag():
        a, b, r = ri(-6, 6), ri(-6, 6), ri(1, 9)
        eq = "(%s)² + (%s)² = %d" % (sh2("x", a), sh2("y", b), r * r)
        rr = ri(0, 2)
        if rr == 0:
            return W("Wyznacz środek i promień okręgu %s." % eq, "S = %s, r = %d" % (P2(a, b), r), ["S = %s, r = %d" % (P2(-a, -b), r) if a or b else "S = (1; 1), r = %d" % r, "S = %s, r = %d" % (P2(a, b), r * r) if r > 1 else "S = %s, r = 2" % P2(a, b), "S = %s, r = %d" % (P2(-a, -b), r * r) if a or b else "S = (0; 0), r = %d" % (r + 1), "S = %s, r = %d" % (P2(b, a), r) if a != b else "S = %s, r = %d" % (P2(a, b + 1), r)],
                     "Równanie (x − a)² + (y − b)² = r² opisuje okrąg o środku (a; b) i promieniu r: <b>S = %s, r = %d</b>." % (P2(a, b), r))
        if rr == 1:
            ans = "(%s)² + (%s)² = %d" % (sh2("x", a), sh2("y", b), r * r)
            return W("Napisz równanie okręgu o środku S = %s i promieniu %d." % (P2(a, b), r), ans, ["(%s)² + (%s)² = %d" % (sh2("x", -a), sh2("y", -b), r * r) if a or b else "x² + y² = %d" % (r * r + 1),
                                                                                              "(%s)² + (%s)² = %d" % (sh2("x", a), sh2("y", b), r) if r > 1 else "(%s)² + (%s)² = 2" % (sh2("x", a), sh2("y", b)),
                                                                                              "(%s)² + (%s)² = %d" % (sh2("x", b), sh2("y", a), r * r) if a != b else "(%s)² + (%s)² = %d" % (sh2("x", a), sh2("y", b), 2 * r * r),
                                                                                              "(%s)² − (%s)² = %d" % (sh2("x", a), sh2("y", b), r * r)],
                     "(x − a)² + (y − b)² = r²: <b>%s</b>." % ans)
        p, q, c = ch(TRIP[:4])
        x, y = a + p, b + q
        return W("Czy punkt P = %s leży na okręgu (%s)² + (%s)² = %d?" % (P2(x, y), sh2("x", a), sh2("y", b), c * c), "tak", ["nie, leży wewnątrz okręgu", "nie, leży na zewnątrz okręgu", "nie da się tego sprawdzić"],
                 "(%s)² + (%s)² = %d + %d = %d, więc punkt <b>leży na okręgu</b>." % (num(x - a), num(y - b), p * p, q * q, c * c))

    def odl_prosta():
        A, B, c = ch([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10)])
        A *= ch([1, -1])
        x0, y0 = ri(-5, 5), ri(-5, 5)
        C = ri(-20, 20)
        v = abs(A * x0 + B * y0 + C)
        d = F(v, c)
        if v == 0:
            return None
        eq = expr([(A, "x"), (B, "y"), (C, "")]) + " = 0"
        return W("Oblicz odległość punktu P = %s od prostej %s." % (P2(x0, y0), eq), n(d), [n(F(v)), n(F(v, c * c)), n(d + 1), n(F(abs(A * x0 + B * y0), c)) if abs(A * x0 + B * y0) != v else n(d + 2)],
                 "d = |%s · %s + %s · %s + %s| : √(%d² + %d²) = %d : %d = <b>%s</b>." % (num(A), sgn(x0), num(B), sgn(y0), sgn(C), A, B, v, c, n(d)))

    def sh2(v, p):
        return v if p == 0 else "%s %s %d" % (v, MI if p > 0 else "+", abs(p))

    sets = [("Długość odcinka", [(odl, 20)]), ("Środek odcinka", [(srodek, 20)]), ("Proste równoległe i prostopadłe", [(param, 20)]), ("Równanie okręgu", [(okrag, 20)]),
            ("Odległość punktu od prostej", [(odl_prosta, 14), (odl, 6)])]
    return unit("geometria-analityczna", "G", "Geometria analityczna: odcinki, proste i okręgi", "Geometria analityczna",
                "Długość i środek odcinka w układzie współrzędnych, warunek równoległości i prostopadłości prostych, odległość punktu od prostej, równanie okręgu o danym środku i promieniu.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: geometria analityczna – długość i środek odcinka, proste, okrąg, odległość punktu od prostej. 100 zadań z odpowiedziami.",
                "|AB| = √((x₂ − x₁)² + (y₂ − y₁)²)", "Okrąg: (x − a)² + (y − b)² = r²", sets,
                ["Długość odcinka AB obliczamy z twierdzenia Pitagorasa: |AB| = √((x₂ − x₁)² + (y₂ − y₁)²). Środek odcinka to średnie współrzędnych.",
                 "Proste y = a₁x + b₁ i y = a₂x + b₂ są równoległe, gdy a₁ = a₂, a prostopadłe, gdy a₁ · a₂ = −1.",
                 "Odległość punktu (x₀; y₀) od prostej Ax + By + C = 0: d = |Ax₀ + By₀ + C| : √(A² + B²).",
                 "Okrąg o środku (a; b) i promieniu r: (x − a)² + (y − b)² = r²."],
                [("A = (1; 2), B = (4; 6)", ["√(3² + 4²) = √25"], "|AB| = 5"), ("(x + 2)² + (y − 3)² = 16", ["a = −2, b = 3, r² = 16"], "S = (−2; 3), r = 4")],
                [["Środek okręgu (x + 2)² … to (2; …)", "Znak się zmienia: x + 2 = x − (−2), środek ma x = −2"], ["Promień to prawa strona równania", "Prawa strona to r², więc r = √(prawej strony)"]],
                [("Do czego przydaje się geometria analityczna?", "Pozwala liczyć odległości i kąty za pomocą współrzędnych – tak działa nawigacja GPS i grafika komputerowa."),
                 ("Jak sprawdzić, czy punkt leży na okręgu?", "Wstaw jego współrzędne do równania okręgu. Jeśli obie strony są równe, punkt leży na okręgu.")])


# ============================================================ 6. funkcja wykładnicza
def wykladnicza():
    def wart():
        a = ch([2, 3, 4, 5, F(1, 2), F(1, 3), F(2, 3)])
        x = ri(-3, 3)
        k = ri(-3, 3)
        v = F(a) ** x + k
        base = n(a) if F(a).denominator == 1 else "(%s)" % n(a)
        f = "%s<sup>x</sup>%s" % (base, "" if k == 0 else " %s %d" % (MI if k < 0 else "+", abs(k)))
        return W("Oblicz f(%s), gdy f(x) = %s." % (num(x), f), n(v), [n(F(a) * x + k), n(F(a) ** (-x) + k) if x else n(v + 1), n(-F(a) ** x + k) if F(a) ** x != 0 else n(v + 2), n(v + 1)],
                 "f(%s) = %s<sup>%s</sup>%s = <b>%s</b>." % (num(x), base, num(x), "" if k == 0 else " %s %d" % (MI if k < 0 else "+", abs(k)), n(v)))

    def mono():
        good = ch([F(1, 2), F(1, 3), F(2, 5), F(3, 4), F(1, 5), F(2, 3)])
        bad = L.R.sample([F(2), F(3), F(5, 2), F(4, 3), F(10), F(3, 2)], 3)
        want = ch(["malejąca", "rosnąca"])
        if want == "rosnąca":
            good, bad = bad[0], [good] + L.R.sample([F(1, 2), F(1, 3), F(2, 5), F(3, 4), F(1, 5), F(2, 3)], 2)
            if good in bad:
                return None
        fs = lambda b: "f(x) = %s<sup>x</sup>" % (n(b) if b.denominator == 1 else "(%s)" % n(b))
        opts = [fs(good)] + [fs(b) for b in bad]
        L.R.shuffle(opts)
        return W("Która funkcja jest %s: %s?" % (want, "; ".join(opts)), fs(good), [fs(b) for b in bad],
                 "Funkcja a<sup>x</sup> jest rosnąca dla a &gt; 1 i malejąca dla 0 &lt; a &lt; 1. Odpowiedź: <b>%s</b>." % fs(good))

    def rown():
        r = ri(0, 2)
        if r == 0:
            a = ch([2, 3, 5])
            k = ri(-3, 6)
            c = ri(-2, 2)
            v = F(a) ** k
            if v > 10000:
                return None
            e = "x" if c == 0 else "x %s %d" % (MI if c > 0 else "+", abs(c))
            return W("Rozwiąż równanie: %d<sup>%s</sup> = %s" % (a, e, n(v)), "x = %s" % num(k + c), ["x = %s" % num(k), "x = %s" % num(k - c) if c else "x = %s" % num(k + 1), "x = %s" % num(-(k + c)) if k + c else "x = 1", "x = %s" % n(v / a) if (v / a).denominator == 1 and v / a != k + c else "x = %s" % num(k + c + 2)],
                     "%s = %d<sup>%s</sup>, więc %s = %s i <b>x = %s</b>." % (n(v), a, num(k), e, num(k), num(k + c)))
        if r == 1:
            a = ch([2, 3])
            k = ri(1, 5)
            return W("Rozwiąż równanie: (%s)<sup>x</sup> = %s" % (fr(1, a), num(a ** k)), "x = %s" % num(-k), ["x = %s" % num(k), "x = %s" % n(F(1, k)), "x = %s" % n(F(-1, k)) if k > 1 else "x = −2", "x = %s" % num(a ** k)],
                     "(%s)<sup>x</sup> = %d<sup>−x</sup> i %s = %d<sup>%d</sup>, więc −x = %d, <b>x = %s</b>." % (fr(1, a), a, num(a ** k), a, k, k, num(-k)))
        b, p, q = ch([(4, 2, 2), (8, 2, 3), (9, 3, 2), (27, 3, 3), (25, 5, 2), (16, 2, 4)])
        k = ri(1, 7)
        if b ** 0 and p ** k > 10000:
            return None
        x = F(k, q)
        if x.denominator == 1:
            return None
        return W("Rozwiąż równanie: %d<sup>x</sup> = %s" % (b, num(p ** k)), "x = %s" % n(x), ["x = %s" % n(F(q, k)), "x = %s" % n(F(k * q)), "x = %s" % n(x + 1), "x = %s" % num(k)],
                 "%d<sup>x</sup> = %d<sup>%dx</sup> i %s = %d<sup>%d</sup>, więc %dx = %d, <b>x = %s</b>." % (b, p, q, num(p ** k), p, k, q, k, n(x)))

    def wzrost():
        r = ri(0, 1)
        if r == 0:
            m0 = ch([16, 32, 64, 80, 96, 128, 160, 200, 320, 400])
            T = ch([5, 8, 10, 12, 20, 30])
            k = ri(1, 4)
            if m0 % (2 ** k):
                return None
            return W("Okres połowicznego rozpadu izotopu wynosi %d lat. Ile gramów z %d g pozostanie po %d latach?" % (T, m0, T * k), "%s g" % n(F(m0, 2 ** k)), ["%s g" % n(F(m0, 2 * k)), "%s g" % n(F(m0, 2 ** (k + 1))), "%s g" % n(F(m0) - F(m0, 2) * k) if m0 - m0 // 2 * k > 0 and F(m0) - F(m0, 2) * k != F(m0, 2 ** k) else "%s g" % n(F(m0, 2 ** k) + 1), "%s g" % n(F(m0, 2 ** (k - 1)))],
                     "Minęły %d okresy: %d · (½)<sup>%d</sup> = <b>%s g</b>." % (k, m0, k, n(F(m0, 2 ** k))) if k in (2, 3, 4) else "Minął 1 okres: %d : 2 = <b>%s g</b>." % (m0, n(F(m0, 2))))
        a = ch([2, 3])
        q = ri(-5, 5)
        ans = iv(q, None)
        return W("Wyznacz zbiór wartości funkcji f(x) = %d<sup>x</sup> %s %d." % (a, MI if q < 0 else "+", abs(q)) if q else "Wyznacz zbiór wartości funkcji f(x) = %d<sup>x</sup>." % a, ans, [iv(q, None, True), iv(None, q), "ℝ", iv(-q, None) if q else iv(1, None)],
                 "a<sup>x</sup> przyjmuje wszystkie wartości dodatnie, więc f przyjmuje wartości większe od %s: <b>%s</b>." % (num(q), ans))

    sets = [("Wartości funkcji wykładniczej", [(wart, 20)]), ("Monotoniczność", [(mono, 20)]), ("Równania wykładnicze", [(rown, 20)]), ("Wzrost i rozpad", [(wzrost, 20)]),
            ("Wszystko razem", [(wart, 6), (rown, 8), (wzrost, 6)])]
    return unit("funkcja-wykladnicza", "F", "Funkcja wykładnicza", "Funkcja wykładnicza",
                "Funkcja wykładnicza f(x) = aˣ, jej wartości, wykres, monotoniczność i zbiór wartości, proste równania wykładnicze, zastosowania: wzrost wykładniczy i rozpad promieniotwórczy.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 3: funkcja wykładnicza – wartości, monotoniczność, równania, rozpad promieniotwórczy. 100 zadań z odpowiedziami.",
                "aˣ rośnie dla a &gt; 1", "aˣ maleje dla 0 &lt; a &lt; 1", sets,
                ["Funkcja wykładnicza to f(x) = aˣ, gdzie a &gt; 0 i a ≠ 1. Jej wartości są zawsze dodatnie, a wykres przechodzi przez punkt (0; 1).",
                 "Dla a &gt; 1 funkcja jest rosnąca, dla 0 &lt; a &lt; 1 – malejąca.",
                 "Równanie wykładnicze rozwiązujemy, sprowadzając obie strony do tej samej podstawy: 2ˣ = 32 = 2⁵, więc x = 5.",
                 "Wzrost wykładniczy: wielkość mnoży się przez stałą liczbę w równych odstępach czasu, np. podwaja się co godzinę."],
                [("4ˣ = 8", ["2²ˣ = 2³", "2x = 3"], "x = 3/2"), ("100 g, okres połowicznego rozpadu 5 lat, 15 lat", ["3 okresy", "100 : 8"], "12,5 g")],
                [["2⁻³ = −8", "2⁻³ = 1/8 – wartości aˣ są zawsze dodatnie"], ["(1/2)ˣ jest rosnąca", "Dla podstawy mniejszej od 1 funkcja maleje"]],
                [("Czym różni się wzrost wykładniczy od liniowego?", "Liniowy to dodawanie stałej liczby, wykładniczy – mnożenie przez stałą. Wykładniczy szybko staje się ogromny."),
                 ("Gdzie spotyka się funkcję wykładniczą?", "W bankowości (procent składany), biologii (bakterie), fizyce (rozpad promieniotwórczy).")])


# ============================================================ klasa 4: stereometria
def stereometria():
    BOX = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9), (6, 6, 7, 11), (2, 10, 11, 15), (3, 4, 12, 13), (4, 8, 8, 12), (2, 4, 4, 6)]

    def prost():
        a, b, c, d = ch(BOX)
        k = ri(1, 3)
        a, b, c, d = a * k, b * k, c * k, d * k
        r = ri(0, 2)
        if r == 0:
            return W("Prostopadłościan ma krawędzie %d, %d i %d. Oblicz długość jego przekątnej." % (a, b, c), num(d), [num(a + b + c), sq(a * a + b * b), num(d + 1), sq(a * a + b * b + c * c + 2 * a)],
                     "d = √(%d² + %d² + %d²) = √%d = <b>%d</b>." % (a, b, c, d * d, d))
        if r == 1:
            return W("Oblicz objętość prostopadłościanu o krawędziach %d cm, %d cm i %d cm." % (a, b, c), "%s cm³" % num(a * b * c), ["%s cm³" % num(2 * (a * b + b * c + a * c)), "%s cm³" % num(a + b + c), "%s cm³" % num(a * b * c * 2), "%s cm³" % num(a * b + c)],
                     "V = abc = <b>%s cm³</b>." % num(a * b * c))
        return W("Oblicz pole powierzchni całkowitej prostopadłościanu o krawędziach %d cm, %d cm i %d cm." % (a, b, c), "%s cm²" % num(2 * (a * b + b * c + a * c)), ["%s cm²" % num(a * b * c), "%s cm²" % num(a * b + b * c + a * c), "%s cm²" % num(4 * (a + b + c)), "%s cm²" % num(2 * (a * b + b * c + a * c) + a * b)],
                 "P = 2(ab + bc + ac) = 2(%d + %d + %d) = <b>%s cm²</b>." % (a * b, b * c, a * c, num(2 * (a * b + b * c + a * c))))

    def szescian():
        a = ri(1, 12)
        r = ri(0, 2)
        if r == 0:
            return W("Oblicz długość przekątnej sześcianu o krawędzi %d." % a, surd(a, 3), [surd(a, 2), num(3 * a), num(a * a * 3), surd(a, 6)],
                     "d = a√3 = <b>%s</b>." % surd(a, 3))
        if r == 1:
            k = ri(1, 9)
            return W("Przekątna sześcianu ma długość %s. Oblicz objętość sześcianu." % surd(k, 3), num(k ** 3), [num(3 * k ** 3), num(k * k), num((k + 1) ** 3), num(6 * k * k)],
                     "a√3 = %s, więc a = %d, V = %d³ = <b>%s</b>." % (surd(k, 3), k, k, num(k ** 3)))
        return W("Oblicz pole powierzchni sześcianu o krawędzi %d cm." % a, "%s cm²" % num(6 * a * a), ["%s cm²" % num(a ** 3), "%s cm²" % num(4 * a * a), "%s cm²" % num(12 * a), "%s cm²" % num(6 * a)],
                 "P = 6a² = 6 · %d = <b>%s cm²</b>." % (a * a, num(6 * a * a)))

    def ostroslup():
        r = ri(0, 1)
        if r == 0:
            a = 2 * ri(1, 8)
            h = ri(2, 15)
            V = F(a * a * h, 3)
            return W("Ostrosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz jego objętość." % (a, h), "%s cm³" % n(V), ["%s cm³" % num(a * a * h), "%s cm³" % n(F(a * h, 3)), "%s cm³" % n(F(a * a * h, 2)), "%s cm³" % n(V + a)],
                     "V = ⅓ · a² · h = ⅓ · %d · %d = <b>%s cm³</b>." % (a * a, h, n(V)))
        p, q, c = ch([(3, 4, 5), (6, 8, 10), (5, 12, 13), (4, 3, 5), (12, 5, 13), (8, 6, 10), (9, 12, 15), (12, 9, 15)])
        a = 2 * p
        return W("Ostrosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz wysokość ściany bocznej." % (a, q), "%d cm" % c, ["%d cm" % (p + q), "%s cm" % sq(a * a + q * q), "%d cm" % (c + 1), "%d cm" % a],
                 "Wysokość ściany: √((a/2)² + H²) = √(%d + %d) = <b>%d cm</b>." % (p * p, q * q, c))

    def obrotowe():
        r_, h = ri(1, 9), ri(1, 12)
        rr = ri(0, 3)
        if rr == 0:
            return W("Oblicz objętość walca o promieniu %d cm i wysokości %d cm." % (r_, h), "%sπ cm³" % num(r_ * r_ * h), ["%sπ cm³" % num(2 * r_ * h), "%sπ cm³" % num(r_ * h), "%sπ cm³" % n(F(r_ * r_ * h, 3)), "%sπ cm³" % num(2 * r_ * r_ * h)],
                     "V = πr²h = π · %d · %d = <b>%sπ cm³</b>." % (r_ * r_, h, num(r_ * r_ * h)))
        if rr == 1:
            return W("Oblicz pole powierzchni całkowitej walca o promieniu %d cm i wysokości %d cm." % (r_, h), "%sπ cm²" % num(2 * r_ * r_ + 2 * r_ * h), ["%sπ cm²" % num(r_ * r_ + 2 * r_ * h), "%sπ cm²" % num(2 * r_ * h), "%sπ cm²" % num(r_ * r_ * h), "%sπ cm²" % num(2 * r_ * r_ + r_ * h)],
                     "P = 2πr² + 2πrh = <b>%sπ cm²</b>." % num(2 * r_ * r_ + 2 * r_ * h))
        if rr == 2:
            p, q, c = ch(TRIP[:5])
            return W("Stożek ma promień podstawy %d cm i wysokość %d cm. Oblicz jego objętość." % (p, q), "%sπ cm³" % n(F(p * p * q, 3)), ["%sπ cm³" % num(p * p * q), "%sπ cm³" % num(p * c), "%sπ cm³" % n(F(p * q, 3)), "%sπ cm³" % n(F(p * p * c, 3))],
                     "V = ⅓πr²h = ⅓ · π · %d · %d = <b>%sπ cm³</b>." % (p * p, q, n(F(p * p * q, 3))))
        p, q, c = ch(TRIP[:5])
        return W("Stożek ma promień podstawy %d cm i wysokość %d cm. Oblicz pole jego powierzchni bocznej." % (p, q), "%sπ cm²" % num(p * c), ["%sπ cm²" % num(p * q), "%sπ cm²" % num(p * c + p * p), "%sπ cm²" % num(2 * p * c), "%sπ cm²" % num(c * c)],
                 "Tworząca l = √(%d + %d) = %d, P<sub>b</sub> = πrl = <b>%sπ cm²</b>." % (p * p, q * q, c, num(p * c)))

    def kula():
        r_ = ri(1, 9)
        if L.R.random() < 0.5:
            v = F(4 * r_ ** 3, 3)
            return W("Oblicz objętość kuli o promieniu %d cm." % r_, "%sπ cm³" % n(v), ["%sπ cm³" % num(4 * r_ * r_), "%sπ cm³" % num(r_ ** 3), "%sπ cm³" % n(F(4 * r_ * r_, 3)), "%sπ cm³" % n(v * 2)],
                     "V = 4/3 · π · %d³ = <b>%sπ cm³</b>." % (r_, n(v)))
        return W("Oblicz pole powierzchni kuli o promieniu %d cm." % r_, "%sπ cm²" % num(4 * r_ * r_), ["%sπ cm²" % num(r_ * r_), "%sπ cm²" % n(F(4 * r_ ** 3, 3)), "%sπ cm²" % num(2 * r_ * r_), "%sπ cm²" % num(4 * r_)],
                 "P = 4πr² = 4 · π · %d = <b>%sπ cm²</b>." % (r_ * r_, num(4 * r_ * r_)))

    sets = [("Prostopadłościan", [(prost, 20)]), ("Sześcian", [(szescian, 20)]), ("Ostrosłup", [(ostroslup, 20)]), ("Walec i stożek", [(obrotowe, 20)]),
            ("Kula i wszystko razem", [(kula, 12), (prost, 4), (obrotowe, 4)])]
    return unit("stereometria", "G", "Stereometria: graniastosłupy, ostrosłupy i bryły obrotowe", "Stereometria",
                "Przekątne, pola powierzchni i objętości graniastosłupów (prostopadłościan, sześcian), ostrosłupów prawidłowych, walca, stożka i kuli; zastosowanie twierdzenia Pitagorasa w bryłach.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 4: stereometria – przekątne, objętości i pola graniastosłupów, ostrosłupów, walca, stożka i kuli. 100 zadań z odpowiedziami.",
                "Ostrosłup i stożek: V = ⅓ · P · H", "Kula: V = 4/3 πr³, P = 4πr²", sets,
                ["Przekątna prostopadłościanu o krawędziach a, b, c ma długość √(a² + b² + c²). Dla sześcianu: a√3.",
                 "Objętość graniastosłupa i walca: V = P<sub>p</sub> · H. Objętość ostrosłupa i stożka: V = ⅓ · P<sub>p</sub> · H.",
                 "W ostrosłupie i stożku często szukamy odcinka z twierdzenia Pitagorasa: wysokość, wysokość ściany bocznej lub tworząca tworzą trójkąt prostokątny.",
                 "Kula o promieniu r: V = 4/3 πr³, P = 4πr²."],
                [("Prostopadłościan 2 × 3 × 6", ["√(4 + 9 + 36) = √49"], "przekątna 7"), ("Stożek r = 3, h = 4", ["l = 5", "Pb = π · 3 · 5"], "15π")],
                [["Objętość ostrosłupa to P · H", "Brakuje ⅓: V = ⅓ · P · H"], ["Pole kuli to πr²", "To pole koła. Pole sfery to 4πr²"]],
                [("Ile razy objętość stożka jest mniejsza od walca o tej samej podstawie i wysokości?", "Trzy razy."),
                 ("Jak zapamiętać wzory dla kuli?", "Objętość ma r³ (sześcian – trzy wymiary), pole ma r² (kwadrat – dwa wymiary).")])


# ============================================================ klasa 4: statystyka
def statystyka():
    def dane(k):
        return sorted(ri(1, 20) for _ in range(k))

    def srednia():
        k = ri(5, 9)
        xs = dane(k)
        s = sum(xs)
        if s % k:
            return None
        m = s // k
        L.R.shuffle(xs)
        return W("Oblicz średnią arytmetyczną liczb: %s." % ", ".join(num(x) for x in xs), num(m), [num(sorted(xs)[k // 2]) if sorted(xs)[k // 2] != m else num(m + 1), num(s), num(m + 2), num(s // (k - 1)) if s // (k - 1) != m else num(m - 1)],
                     "Suma %d : %d = <b>%s</b>." % (s, k, num(m)))

    def mediana():
        k = ri(5, 10)
        xs = dane(k)
        sx = sorted(xs)
        med = F(sx[k // 2]) if k % 2 else F(sx[k // 2 - 1] + sx[k // 2], 2)
        L.R.shuffle(xs)
        wr = [F(xs[k // 2]), F(sum(xs), k), F(sx[k // 2 - 1]), F(sx[0] + sx[-1], 2), med + 1]
        return W("Wyznacz medianę liczb: %s." % ", ".join(num(x) for x in xs), n(med), [n(w) for w in wr if w != med],
                 "Po uporządkowaniu: %s. Mediana to %s: <b>%s</b>." % (", ".join(num(x) for x in sx), "środkowa liczba" if k % 2 else "średnia dwóch środkowych liczb", n(med)))

    def dominanta():
        base = L.R.sample(range(1, 15), 5)
        m = base[0]
        xs = base + [m, m] + [base[1]]
        L.R.shuffle(xs)
        return W("Wyznacz dominantę zestawu danych: %s." % ", ".join(num(x) for x in xs), num(m), [num(base[1]), num(max(xs)) if max(xs) != m else num(min(xs)), num(len(xs)), num(sorted(xs)[len(xs) // 2]) if sorted(xs)[len(xs) // 2] not in (m, base[1]) else num(m + 20)],
                     "Najczęściej występuje liczba %s (3 razy). Dominanta: <b>%s</b>." % (num(m), num(m)))

    def wazona():
        oc = [(6, ri(1, 3)), (5, ri(1, 4)), (4, ri(2, 6)), (3, ri(1, 5)), (2, ri(0, 2))]
        oc = [(o, c) for o, c in oc if c]
        N = sum(c for _, c in oc)
        s = sum(o * c for o, c in oc)
        m = F(s, N)
        if m.denominator not in (1, 2, 4, 5, 10, 20, 25):
            return None
        tab = ", ".join("%s – %s" % (num(o), npl_(c)) for o, c in oc)
        return W("Uczniowie otrzymali oceny: %s. Oblicz średnią ocen." % tab, dec(float(m)), [dec(round(sum(o for o, _ in oc) / float(len(oc)), 2)), dec(round(float(m) + 0.5, 2)), dec(round(N / float(len(oc)), 2)), dec(round(float(m) - 0.3, 2))],
                     "Średnia ważona: %d : %d = <b>%s</b>." % (s, N, dec(float(m))))

    def npl_(c):
        return "%d %s" % (c, plw(c, "osoba", "osoby", "osób"))

    def odch():
        m = ri(5, 30)
        a, b, s = ch([(1, 7, 5), (2, 14, 10), (7, 17, 13), (3, 21, 15), (1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 4)])
        xs = [m - a, m + a, m - b, m + b]
        if min(xs) < 0:
            return None
        L.R.shuffle(xs)
        if L.R.random() < 0.5:
            return W("Oblicz odchylenie standardowe liczb: %s." % ", ".join(num(x) for x in xs), num(s), [num(s * s), num((a + b) // 2) if (a + b) // 2 != s else num(s + 1), num(m), num(2 * s)],
                     "Średnia to %d. Wariancja: (%d + %d + %d + %d) : 4 = %d, odchylenie σ = √%d = <b>%d</b>." % (m, a * a, a * a, b * b, b * b, s * s, s * s, s))
        return W("Oblicz wariancję liczb: %s." % ", ".join(num(x) for x in xs), num(s * s), [num(s), num(2 * s * s), num(m), num(a * a + b * b)] if a * a + b * b != s * s else [num(s), num(2 * s * s) if s != 0 else "1", num(m)],
                 "Średnia to %d, wariancja to średnia kwadratów odchyleń: (%d + %d + %d + %d) : 4 = <b>%d</b>." % (m, a * a, a * a, b * b, b * b, s * s))

    sets = [("Średnia arytmetyczna", [(srednia, 20)]), ("Mediana", [(mediana, 20)]), ("Dominanta i średnia ważona", [(dominanta, 10), (wazona, 10)]),
            ("Wariancja i odchylenie standardowe", [(odch, 20)]), ("Wszystko razem", [(srednia, 7), (mediana, 7), (wazona, 6)])]
    return unit("statystyka-opisowa", "D", "Statystyka opisowa", "Statystyka",
                "Średnia arytmetyczna i ważona, mediana, dominanta, wariancja i odchylenie standardowe; interpretacja parametrów statystycznych zestawu danych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 4: statystyka – średnia, średnia ważona, mediana, dominanta, odchylenie standardowe. 100 zadań z odpowiedziami.",
                "Mediana: środkowa wartość danych", "σ = √(średnia kwadratów odchyleń)", sets,
                ["Średnia arytmetyczna to suma danych podzielona przez ich liczbę. Średnią ważoną liczymy, mnożąc każdą wartość przez jej wagę (liczbę wystąpień).",
                 "Mediana to środkowa liczba w uporządkowanym zestawie; przy parzystej liczbie danych – średnia dwóch środkowych. Dominanta to wartość występująca najczęściej.",
                 "Wariancja to średnia kwadratów odchyleń od średniej, a odchylenie standardowe σ to pierwiastek z wariancji. Mówi, jak bardzo dane są rozrzucone."],
                [("2, 4, 4, 5, 10", ["suma 25, średnia 5", "środkowa liczba 4"], "średnia 5, mediana 4"), ("3, 5, 7, 9", ["średnia 6", "(9 + 1 + 1 + 9) : 4 = 5"], "wariancja 5")],
                [["Mediana bez uporządkowania danych", "Najpierw ustawiamy liczby od najmniejszej do największej"], ["Odchylenie standardowe to wariancja", "σ to pierwiastek z wariancji"]],
                [("Kiedy lepsza jest mediana niż średnia?", "Gdy w danych są wartości odstające, np. jedna bardzo wysoka pensja. Mediana się wtedy prawie nie zmienia."),
                 ("Co mówi małe odchylenie standardowe?", "Że dane są skupione blisko średniej.")])


# ============================================================ klasa 4: kombinatoryka
def kombinatoryka():
    def mnozenie():
        r = ri(0, 2)
        if r == 0:
            a, b, c = ri(2, 8), ri(2, 6), ri(1, 5)
            return W("Ola ma %d %s, %d %s i %d %s butów. Na ile sposobów może się ubrać?" % (a, plw(a, "bluzkę", "bluzki", "bluzek"), b, plw(b, "spódnicę", "spódnice", "spódnic"), c, plw(c, "parę", "pary", "par")), num(a * b * c), [num(a + b + c), num(a * b + c), num(a * b * c * 2), num((a + b) * c)],
                     "Reguła mnożenia: %d · %d · %d = <b>%s</b>." % (a, b, c, num(a * b * c)))
        if r == 1:
            k = ri(2, 6)
            return W("Ile jest kodów PIN złożonych z %d cyfr (cyfry mogą się powtarzać)?" % k, num(10 ** k), [num(10 * k), num(9 ** k), num(math.perm(10, k)), num(10 ** (k - 1))],
                     "Każda z %d pozycji ma 10 możliwości: 10<sup>%d</sup> = <b>%s</b>." % (k, k, num(10 ** k)))
        a, b = ri(2, 6), ri(2, 9)
        return W("Z miasta A do B %s %d %s, a z B do C – %d %s. Iloma trasami można dojechać z A do C przez B?" % ("prowadzą" if plw(a, 1, 2, 5) == 2 else "prowadzi", a, plw(a, "droga", "drogi", "dróg"), b, plw(b, "droga", "drogi", "dróg")), num(a * b), [num(a + b), num(a * b * 2), num(a ** b) if a ** b < 10 ** 6 else num(a * b + 1), num(a * b - 1)],
                 "%d · %d = <b>%s</b>." % (a, b, num(a * b)))

    def perm():
        k = ri(3, 8)
        if L.R.random() < 0.5:
            return W("Na ile sposobów można ustawić %d osób w kolejce?" % k if k >= 5 else "Na ile sposobów można ustawić %d osoby w kolejce?" % k, num(math.factorial(k)), [num(k * k), num(2 ** k), num(math.factorial(k - 1)), num(k * (k - 1))],
                     "%d! = <b>%s</b>." % (k, num(math.factorial(k))))
        m = ch([2, 3]) if k >= 4 else 2
        role = {2: "przewodniczącego i zastępcę", 3: "przewodniczącego, zastępcę i skarbnika"}[m]
        return W("Na ile sposobów spośród %d uczniów można wybrać %s (każdy na inne stanowisko)?" % (k, role),
                 num(math.perm(k, m)), [num(math.comb(k, m)), num(k * m), num(k ** m), num(math.factorial(k))],
                 "Reguła mnożenia: %s = <b>%s</b>." % (" · ".join(str(k - i) for i in range(m)), num(math.perm(k, m))))

    def anagram():
        w = ch(["LAS", "KOT", "DOM", "RYBA", "PIES", "KOSZ", "BIURO", "KROWA", "OBRAZ", "WAGON", "PLECAK", "MOTYL", "KUFER", "STOLIK", "SOWA"])
        k = len(w)
        return W("Ile różnych „słów” (także bez sensu) można ułożyć, przestawiając litery słowa %s?" % w, num(math.factorial(k)), [num(k * k), num(math.factorial(k - 1)), num(2 ** k), num(k * (k - 1))],
                 "Litery są różne, więc liczba ustawień to %d! = <b>%s</b>." % (k, num(math.factorial(k))))

    def liczby():
        r = ri(0, 3)
        if r == 0:
            return W("Ile jest liczb trzycyfrowych o różnych cyfrach?", "648", ["720", "900", "504", "1000"], "Pierwsza cyfra: 9 możliwości (bez 0), druga: 9, trzecia: 8. 9 · 9 · 8 = <b>648</b>.") if L.R.random() < 0.3 else None
        if r == 1:
            ds = sorted(L.R.sample(range(1, 10), ri(3, 6)))
            k = len(ds)
            return W("Ile liczb trzycyfrowych można zapisać za pomocą cyfr %s, jeśli cyfry mogą się powtarzać?" % ", ".join(map(str, ds)), num(k ** 3), [num(math.perm(k, 3)), num(3 * k), num(k ** 2), num(math.comb(k, 3)) if math.comb(k, 3) != k ** 3 else num(k ** 3 + 1)],
                     "Każda z trzech pozycji: %d możliwości, %d³ = <b>%s</b>." % (k, k, num(k ** 3)))
        if r == 2:
            ds = sorted(L.R.sample(range(1, 10), ri(3, 7)))
            k = len(ds)
            return W("Ile liczb trzycyfrowych o różnych cyfrach można zapisać za pomocą cyfr %s?" % ", ".join(map(str, ds)), num(math.perm(k, 3)), [num(k ** 3), num(math.comb(k, 3)), num(3 * k), num(math.perm(k, 2))],
                     "%d · %d · %d = <b>%s</b>." % (k, k - 1, k - 2, num(math.perm(k, 3))))
        d = ri(2, 4)
        cnt = {2: 450, 3: 300, 4: 225}[d]
        return W("Ile jest liczb trzycyfrowych podzielnych przez %d?" % d, num(cnt), [num(900 // d + 1), num(1000 // d), num(cnt - 1), num(999 // d)] if 999 // d != cnt else [num(900 // d + 1), num(1000 // d), num(cnt - 1)],
                 "Liczby od 100 do 999 podzielne przez %d: %d − %d = <b>%s</b>." % (d, 999 // d, 99 // d, num(cnt)))

    def pary():
        k = ri(4, 30)
        r = ri(0, 2)
        if r == 0:
            return W("Na spotkaniu %s %d %s. Każda wita się z każdą jednym uściskiem dłoni. Ile jest powitań?" % ("są" if plw(k, 1, 2, 5) == 2 else "jest", k, plw(k, "osoba", "osoby", "osób")), num(k * (k - 1) // 2), [num(k * (k - 1)), num(k * k), num(k * (k - 1) // 2 + k), num(2 * k)],
                     "Każda z %d osób wita się z %d innymi, każde powitanie liczymy raz: %d · %d : 2 = <b>%s</b>." % (k, k - 1, k, k - 1, num(k * (k - 1) // 2)))
        if r == 1:
            return W("W turnieju %s %d %s. Każda gra z każdą dwa mecze (u siebie i na wyjeździe). Ile meczów rozegrano?" % ("grają" if plw(k, 1, 2, 5) == 2 else "gra", k, plw(k, "drużyna", "drużyny", "drużyn")), num(k * (k - 1)), [num(k * (k - 1) // 2), num(2 * k), num(k * k), num(k * (k - 1) * 2)],
                     "%d · %d = <b>%s</b>." % (k, k - 1, num(k * (k - 1))))
        return W("Na okręgu zaznaczono %d %s. Ile różnych odcinków o końcach w tych punktach można narysować?" % (k, plw(k, "punkt", "punkty", "punktów")), num(k * (k - 1) // 2), [num(k * (k - 1)), num(k), num(k * (k - 3) // 2), num(2 ** k) if 2 ** k < 10 ** 7 else num(k * k)],
                 "Wybieramy 2 punkty z %d bez kolejności: %d · %d : 2 = <b>%s</b>." % (k, k, k - 1, num(k * (k - 1) // 2)))

    sets = [("Reguła mnożenia", [(mnozenie, 20)]), ("Ustawienia i wybory", [(perm, 12), (anagram, 8)]), ("Ile jest liczb?", [(liczby, 20)]), ("Pary i uściski dłoni", [(pary, 20)]),
            ("Wszystko razem", [(mnozenie, 8), (liczby, 4), (pary, 8)])]
    return unit("kombinatoryka", "D", "Kombinatoryka: reguła mnożenia i dodawania", "Kombinatoryka",
                "Zliczanie obiektów w prostych sytuacjach kombinatorycznych, reguła mnożenia i reguła dodawania, ustawienia elementów (n!), wybór z uwzględnieniem kolejności, liczby o określonych własnościach, pary nieuporządkowane.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 4: kombinatoryka – reguła mnożenia, ustawienia, liczby trzycyfrowe, uściski dłoni. 100 zadań z odpowiedziami.",
                "Reguła mnożenia: a · b · c", "Ustawienie n elementów: n!", sets,
                ["Reguła mnożenia: jeśli wybór składa się z kilku etapów, mnożymy liczby możliwości w kolejnych etapach.",
                 "Liczba ustawień n różnych elementów w kolejności to n! = 1 · 2 · … · n.",
                 "Gdy kolejność nie ma znaczenia (np. para osób), dzielimy wynik przez liczbę ustawień wybranych elementów: n(n − 1) : 2."],
                [("4 bluzki i 3 spódnice", ["4 · 3"], "12"), ("Uściski dłoni 10 osób", ["10 · 9 : 2"], "45")],
                [["Dodaję możliwości zamiast mnożyć", "Gdy wybieramy jedno I drugie, mnożymy"], ["Przy uściskach liczę każdą parę dwa razy", "Uścisk A z B to ten sam co B z A, więc dzielimy przez 2"]],
                [("Kiedy dodajemy, a kiedy mnożymy?", "Mnożymy, gdy wybieramy kolejno kilka rzeczy (to i to). Dodajemy, gdy wybieramy jedną z rozłącznych możliwości (to albo to)."),
                 ("Ile to jest 0!?", "Z definicji 0! = 1.")])


# ============================================================ klasa 4: prawdopodobieństwo
def prawdopodobienstwo():
    def kostka():
        r = ri(0, 2)
        if r == 0:
            evs = [("liczbę parzystą", 3), ("liczbę większą od 4", 2), ("liczbę pierwszą", 3), ("szóstkę", 1), ("liczbę mniejszą od 3", 2), ("liczbę podzielną przez 3", 2), ("co najmniej 2 oczka", 5), ("liczbę nieparzystą mniejszą od 5", 2)]
            t, k = ch(evs)
            return W("Rzucamy raz sześcienną kostką do gry. Jakie jest prawdopodobieństwo, że wypadnie %s?" % t, n(F(k, 6)), [n(F(k, 36)), n(F(6 - k, 6)) if 6 - k != k else n(F(k + 1, 6)), n(F(1, k)) if k > 1 and F(1, k) != F(k, 6) else n(F(k, 12)), n(F(k + 1, 6)) if k < 5 else n(F(1, 2))],
                     "Sprzyjające wyniki: %d z 6, P = <b>%s</b>." % (k, n(F(k, 6))))
        if r == 1:
            s = ri(2, 12)
            c = 6 - abs(s - 7)
            return W("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie %d?" % s, n(F(c, 36)), [n(F(c, 12)), n(F(1, 11)), n(F(c + 1, 36)), n(F(s, 36))] if F(s, 36) != F(c, 36) else [n(F(c, 12)), n(F(1, 11)), n(F(c + 1, 36))],
                     "Wszystkich wyników jest 36, sprzyjających %d. P = <b>%s</b>." % (c, n(F(c, 36))))
        k = ri(1, 6)
        return W("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że na obu wypadnie ta sama liczba oczek?" if k == 1 else "Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że na obu kostkach wypadnie %d?" % k,
                 n(F(1, 6)) if k == 1 else n(F(1, 36)), [n(F(1, 36)), n(F(1, 12)), n(F(1, 3)), n(F(2, 6))] if k == 1 else [n(F(1, 6)), n(F(2, 36)), n(F(1, 12)), n(F(1, 3))],
                 "Sprzyjające: 6 z 36 = <b>1/6</b>." if k == 1 else "Tylko wynik (%d; %d): 1 z 36 = <b>1/36</b>." % (k, k))

    def monety():
        evs = [(2, "dwa orły", F(1, 4)), (2, "co najmniej jeden orzeł", F(3, 4)), (2, "dokładnie jeden orzeł", F(1, 2)), (3, "trzy orły", F(1, 8)), (3, "co najmniej jeden orzeł", F(7, 8)),
               (3, "dokładnie dwa orły", F(3, 8)), (3, "dokładnie jedna reszka", F(3, 8)), (3, "co najwyżej jeden orzeł", F(1, 2)), (4, "cztery reszki", F(1, 16)), (4, "dokładnie dwa orły", F(6, 16)), (4, "co najmniej jeden orzeł", F(15, 16))]
        k, t, p = ch(evs)
        wr = [F(1, 2), F(1, k + 1), 1 - p, F(1, 2 ** k), F(k, 2 ** k), F(1, 4), F(1, 8)]
        return W("Rzucamy %s monetami. Jakie jest prawdopodobieństwo, że wypadną %s?" % ({2: "dwiema", 3: "trzema", 4: "czterema"}[k], t) if not t.startswith(("co ", "dokładnie jed")) else
                 "Rzucamy %s monetami. Jakie jest prawdopodobieństwo zdarzenia: %s?" % ({2: "dwiema", 3: "trzema", 4: "czterema"}[k], t), n(p), [n(w) for w in wr if w != p],
                 "Wszystkich wyników jest 2<sup>%d</sup> = %d. P = <b>%s</b>." % (k, 2 ** k, n(p)))

    def kule(b, c):
        wb = "%d %s" % (b, plw(b, "kula biała", "kule białe", "kul białych"))
        wc = "%d %s" % (c, plw(c, "czarna", "czarne", "czarnych"))
        return ("są " if plw(b, 1, 2, 5) == 2 else "jest ") + wb + " i " + wc

    def urna():
        b, c = ri(2, 9), ri(2, 9)
        r = ri(0, 2)
        if r == 0:
            return W("W urnie %s. Losujemy jedną kulę. Jakie jest prawdopodobieństwo wylosowania kuli białej?" % kule(b, c), n(F(b, b + c)), [n(F(b, c)), n(F(c, b + c)) if b != c else n(F(1, b + c)), n(F(1, b)), n(F(b, b + c + 1))],
                     "P = %d : %d = <b>%s</b>." % (b, b + c, n(F(b, b + c))))
        if r == 1:
            p = F(b * (b - 1), (b + c) * (b + c - 1))
            return W("W urnie %s. Losujemy kolejno dwie kule bez zwracania. Jakie jest prawdopodobieństwo, że obie będą białe?" % kule(b, c), n(p), [n(F(b, b + c) ** 2), n(F(b, b + c)), n(F(2 * b, b + c)) if 2 * b < b + c else n(F(b - 1, b + c)), n(F(b * c, (b + c) * (b + c - 1)))],
                     "%s · %s = <b>%s</b>." % (fr(b, b + c), fr(b - 1, b + c - 1), n(p)))
        p = F(b * b, (b + c) ** 2)
        return W("W urnie %s. Losujemy kulę, zwracamy ją i losujemy drugi raz. Jakie jest prawdopodobieństwo, że obie będą białe?" % kule(b, c), n(p), [n(F(b * (b - 1), (b + c) * (b + c - 1))), n(F(b, b + c)), n(F(2 * b, (b + c) ** 2)), n(F(b * c, (b + c) ** 2))],
                 "Losowania są niezależne: %s · %s = <b>%s</b>." % (fr(b, b + c), fr(b, b + c), n(p)))

    def wlasnosci():
        r = ri(0, 1)
        if r == 0:
            p = F(ri(1, 19), 20)
            return W("Prawdopodobieństwo zdarzenia A wynosi %s. Jakie jest prawdopodobieństwo zdarzenia przeciwnego A′?" % dec(float(p)), dec(float(1 - p)), [dec(float(p)), dec(float(1 - p) + 0.1) if 1 - p + F(1, 10) < 1 else dec(float(1 - p) - 0.1), dec(float(p) / 2), "1"],
                     "P(A′) = 1 − P(A) = 1 − %s = <b>%s</b>." % (dec(float(p)), dec(float(1 - p))))
        pa, pb = F(ri(2, 7), 10), F(ri(2, 6), 10)
        pab = F(ri(1, int(min(pa, pb) * 10)), 10)
        v = pa + pb - pab
        if v > 1:
            return None
        return W("P(A) = %s, P(B) = %s i P(A ∩ B) = %s. Oblicz P(A ∪ B)." % (dec(float(pa)), dec(float(pb)), dec(float(pab))), dec(float(v)), [dec(float(pa + pb)), dec(float(pa * pb)), dec(float(pa + pb + pab)) if pa + pb + pab <= 1 else dec(float(v) - 0.1) if v > F(1, 10) else "0,05", dec(float(pa - pb + pab)) if pa - pb + pab > 0 and pa - pb + pab != v else dec(float(v) + 0.05)],
                 "P(A ∪ B) = P(A) + P(B) − P(A ∩ B) = <b>%s</b>." % dec(float(v)))

    def losowanie():
        N = ri(20, 100)
        k = ri(2, 9)
        c = N // k
        return W("Losujemy jedną liczbę ze zbioru {1, 2, …, %d}. Jakie jest prawdopodobieństwo, że będzie podzielna przez %d?" % (N, k), n(F(c, N)), [n(F(1, k)) if F(1, k) != F(c, N) else n(F(c + 1, N)), n(F(c + 1, N)), n(F(k, N)), n(F(c, N - 1))],
                     "Liczb podzielnych przez %d jest %d, więc P = %d : %d = <b>%s</b>." % (k, c, c, N, n(F(c, N))))

    sets = [("Rzut kostką", [(kostka, 20)]), ("Rzut monetą", [(monety, 11), (losowanie, 9)]), ("Losowanie kul", [(urna, 20)]), ("Zdarzenie przeciwne i suma zdarzeń", [(wlasnosci, 20)]),
            ("Wszystko razem", [(kostka, 2), (urna, 9), (losowanie, 9)])]
    return unit("rachunek-prawdopodobienstwa", "D", "Rachunek prawdopodobieństwa", "Rachunek prawdopodobieństwa",
                "Klasyczna definicja prawdopodobieństwa, rzuty kostką i monetą, losowanie kul z urny ze zwracaniem i bez zwracania, zdarzenie przeciwne, prawdopodobieństwo sumy zdarzeń.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 4: prawdopodobieństwo – kostki, monety, urny, zdarzenie przeciwne, suma zdarzeń. 100 zadań z odpowiedziami.",
                "P(A) = sprzyjające : wszystkie", "P(A′) = 1 − P(A)", sets,
                ["Klasyczna definicja: P(A) = liczba wyników sprzyjających : liczba wszystkich jednakowo prawdopodobnych wyników.",
                 "Przy dwóch kostkach jest 36 wyników, przy trzech monetach – 2³ = 8.",
                 "Zdarzenie przeciwne: P(A′) = 1 − P(A). Gdy łatwiej policzyć „żadnego orła”, liczymy przeciwne zdarzenie.",
                 "P(A ∪ B) = P(A) + P(B) − P(A ∩ B)."],
                [("Suma 7 na dwóch kostkach", ["6 wyników z 36"], "1/6"), ("Co najmniej jeden orzeł w 3 rzutach", ["1 − 1/8"], "7/8")],
                [["Suma oczek na dwóch kostkach: 11 wyników", "Wyników jest 36 – każda para (a; b) osobno"], ["Bez zwracania mnożę te same ułamki", "Po wylosowaniu jednej kuli zmienia się liczba kul w urnie"]],
                [("Czy prawdopodobieństwo może być większe od 1?", "Nie. Zawsze 0 ≤ P(A) ≤ 1."),
                 ("Dlaczego suma 7 na dwóch kostkach jest najczęstsza?", "Bo daje ją najwięcej par: (1; 6), (2; 5), (3; 4), (4; 3), (5; 2), (6; 1).")])


def units(lv):
    if lv == 3:
        return [ciagi, arytmetyczny, geometryczny, trygonometria_180, geometria_analityczna, wykladnicza]
    return [stereometria, statystyka, kombinatoryka, prawdopodobienstwo]
