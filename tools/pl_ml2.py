# -*- coding: utf-8 -*-
"""Polska / matematyka, liceum, klasa 2（zakres podstawowy）:
przekształcenia wykresów, funkcja kwadratowa, równania i nierówności kwadratowe, wielomiany, wyrażenia i równania wymierne,
kąty w okręgu i wielokąty, pola figur płaskich."""
import math
from fractions import Fraction as F
import pl_ml as L
from pl_common import pl as plw
from pl_ml import (ri, ch, unit, n, sgn, FR, poly, lin, surd, sq, W, iv, MI, TRIP, num, dec, fr, fi, expr)

P2 = lambda u, v: "(%s; %s)" % (n(u), n(v))


def sh(v, p):
    """x − p jako tekst: x − 3, x + 2, x"""
    if p == 0:
        return v
    return "%s %s %s" % (v, MI if p > 0 else "+", n(abs(p)))


def canon(a, p, q):
    a = F(a)
    s = "" if a == 1 else (MI if a == -1 else n(a))
    out = "%s(%s)²" % (s, sh("x", p)) if p else "%sx²" % s
    if q:
        out += " %s %s" % (MI if q < 0 else "+", n(abs(q)))
    return out


def factored(a, r1, r2):
    s = "" if a == 1 else (MI if a == -1 else num(a))
    return "%s(%s)(%s)" % (s, sh("x", r1), sh("x", r2))


# ============================================================ 1. przekształcenia wykresów
def przeksztalcenia():
    FUN = [("x²", lambda u: "(%s)²" % u if u != "x" else "x²"), ("√x", lambda u: "√(%s)" % u if u != "x" else "√x"), ("|x|", lambda u: "|%s|" % u),
           ("1/x", lambda u: FR("1", u))]

    def tail(q):
        return "" if q == 0 else " %s %s" % (MI if q < 0 else "+", num(abs(q)))

    def przes():
        name, g = ch(FUN)
        p, q = ri(-6, 6), ri(-6, 6)
        if p == 0 and q == 0:
            return None
        ans = "y = " + g(sh("x", p)) + tail(q)
        wr = ["y = " + g(sh("x", -p)) + tail(q), "y = " + g(sh("x", p)) + tail(-q), "y = " + g(sh("x", q)) + tail(p), "y = " + g(sh("x", -p)) + tail(-q)]
        return W("Wykres funkcji f(x) = %s przesunięto o wektor [%s; %s]. Jaki wzór ma otrzymana funkcja?" % (g("x"), num(p), num(q)), ans, wr,
                 "Przesunięcie o wektor [p; q] daje y = f(x − p) + q: <b>%s</b>." % ans)

    def wektor():
        name, g = ch(FUN)
        p, q = ri(-6, 6), ri(-6, 6)
        if p == 0 and q == 0:
            return None
        V = lambda a, b: "[%s; %s]" % (num(a), num(b))
        return W("Wykres funkcji y = %s%s powstał z wykresu f(x) = %s przez przesunięcie o wektor:" % (g(sh("x", p)), tail(q), g("x")), V(p, q), [V(-p, q), V(p, -q) if q else V(p, 1), V(-p, -q) if p or q else V(1, 1), V(q, p) if p != q else V(p + 1, q)],
                 "y = f(x − p) + q oznacza przesunięcie o [p; q], tu <b>%s</b>." % V(p, q))

    def sym():
        a, b, c = ri(-3, 3), ri(-6, 6), ri(-6, 6)
        if a == 0 or b == 0:
            return None
        f = poly([a, b, c])
        if L.R.random() < 0.5:
            ans = "y = " + poly([-a, -b, -c])
            return W("Wykres funkcji f(x) = %s przekształcono przez symetrię względem osi OX. Jaki wzór ma nowa funkcja?" % f, ans, ["y = " + poly([a, -b, c]), "y = " + poly([-a, -b, c]) if c else "y = " + poly([-a, b, 0]), "y = " + poly([-a, b, -c]), "y = " + poly([a, b, -c])],
                     "Symetria względem OX: y = −f(x), zmieniamy znaki wszystkich wyrazów: <b>%s</b>." % ans)
        ans = "y = " + poly([a, -b, c])
        return W("Wykres funkcji f(x) = %s przekształcono przez symetrię względem osi OY. Jaki wzór ma nowa funkcja?" % f, ans, ["y = " + poly([-a, -b, -c]), "y = " + poly([-a, b, c]), "y = " + poly([a, b, -c]) if c else "y = " + poly([a, b, 1]), "y = " + poly([-a, -b, c])],
                 "Symetria względem OY: y = f(−x), zmieniamy znaki przy nieparzystych potęgach x: <b>%s</b>." % ans)

    def punkt():
        x, y = ri(-6, 6), ri(-6, 6)
        r = ri(0, 2)
        if r == 0:
            p, q = ri(-5, 5), ri(-5, 5)
            if p == 0 and q == 0:
                return None
            return W("Punkt A = %s należy do wykresu funkcji y = f(x). Jaki punkt należy do wykresu funkcji y = f(x %s %d) %s %d?" % (P2(x, y), MI if p > 0 else "+", abs(p) or 0, MI if q < 0 else "+", abs(q)) if p else
                     "Punkt A = %s należy do wykresu funkcji y = f(x). Jaki punkt należy do wykresu funkcji y = f(x) %s %d?" % (P2(x, y), MI if q < 0 else "+", abs(q)),
                     P2(x + p, y + q), [P2(x - p, y + q), P2(x + p, y - q), P2(x - p, y - q), P2(x + q, y + p)], "Przesuwamy punkt o wektor [%s; %s]: <b>%s</b>." % (num(p), num(q), P2(x + p, y + q)))
        if x == 0 or y == 0 or abs(x) == abs(y):
            return None
        if r == 1:
            return W("Punkt A = %s należy do wykresu funkcji y = f(x). Jaki punkt należy do wykresu funkcji y = −f(x)?" % P2(x, y), P2(x, -y), [P2(-x, y), P2(-x, -y), P2(y, x), P2(x, y)],
                     "Symetria względem osi OX zmienia znak drugiej współrzędnej: <b>%s</b>." % P2(x, -y))
        return W("Punkt A = %s należy do wykresu funkcji y = f(x). Jaki punkt należy do wykresu funkcji y = f(−x)?" % P2(x, y), P2(-x, y), [P2(x, -y), P2(-x, -y), P2(y, x), P2(x, y)],
                 "Symetria względem osi OY zmienia znak pierwszej współrzędnej: <b>%s</b>." % P2(-x, y))

    def wierz():
        p, q = ri(-6, 6), ri(-6, 6)
        a = ch([1, -1, 2, -2, F(1, 2)])
        return W("Jakie współrzędne ma wierzchołek paraboli y = %s?" % canon(a, p, q), P2(p, q), [P2(-p, q) if p else P2(1, q), P2(p, -q) if q else P2(p, 1), P2(q, p) if p != q else P2(p + 1, q), P2(-p, -q) if p or q else P2(2, 2)],
                 "Parabola y = a(x − p)² + q ma wierzchołek (p; q): <b>%s</b>." % P2(p, q))

    sets = [("Przesunięcie o wektor", [(przes, 20)]), ("Odczytywanie wektora", [(wektor, 20)]), ("Symetrie względem osi", [(sym, 20)]), ("Obraz punktu", [(punkt, 20)]),
            ("Wierzchołek po przesunięciu", [(wierz, 14), (przes, 6)])]
    return unit("przeksztalcenia-wykresow-funkcji", "F", "Przekształcenia wykresów funkcji", "Przekształcenia wykresów",
                "Szkicowanie wykresów funkcji y = f(x − p) + q, y = −f(x), y = f(−x) na podstawie wykresu y = f(x); przesunięcie o wektor; symetria względem osi układu współrzędnych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: przekształcenia wykresów funkcji – przesunięcie o wektor, symetrie względem osi. 100 zadań z odpowiedziami.",
                "y = f(x − p) + q: wektor [p; q]", "−f(x): symetria OX, f(−x): symetria OY", sets,
                ["Wykres y = f(x − p) + q to wykres y = f(x) przesunięty o wektor [p; q]: o p w prawo i o q w górę.",
                 "Uwaga na znak: f(x − 3) to przesunięcie w prawo, a f(x + 3) – w lewo.",
                 "Wykres y = −f(x) jest symetryczny do y = f(x) względem osi OX, a y = f(−x) – względem osi OY."],
                [("f(x) = x², wektor [2; −3]", ["y = (x − 2)² − 3"], "y = (x − 2)² − 3"), ("Punkt (4; 1) na wykresie f, wykres y = f(−x)", ["zmieniamy znak x"], "(−4; 1)")],
                [["f(x + 2) to przesunięcie w prawo", "f(x + 2) to przesunięcie o 2 w lewo"], ["−f(x) to symetria względem OY", "−f(x) to symetria względem OX"]],
                [("Jak szybko narysować wykres y = (x − 1)² + 2?", "Narysuj parabolę y = x² i przesuń ją o 1 w prawo i o 2 w górę. Wierzchołek będzie w punkcie (1; 2)."),
                 ("Czy przesunięcie zmienia kształt wykresu?", "Nie. Przesunięcie i symetria nie zmieniają kształtu ani wielkości wykresu, tylko jego położenie.")])


# ============================================================ 2. funkcja kwadratowa
def funkcja_kwadratowa():
    def ogolna():
        a = ch([1, -1, 2, -2, 3])
        p, q = ri(-5, 5), ri(-9, 9)
        return a, p, q, [a, -2 * a * p, a * p * p + q]

    def wierz():
        a, p, q, cs = ogolna()
        return W("Wyznacz współrzędne wierzchołka paraboli y = %s." % poly(cs), P2(p, q), [P2(-p, q) if p else P2(1, q), P2(p, -q) if q else P2(p, 1), P2(p, cs[2]) if cs[2] != q else P2(p, q + 2), P2(q, p) if q != p else P2(p + 1, q + 1)],
                 "p = −b : 2a = %s, q = f(p) = %s. Wierzchołek: <b>%s</b>." % (num(p), num(q), P2(p, q)))

    def kanon():
        a, p, q, cs = ogolna()
        ans = "y = " + canon(a, p, q)
        return W("Zapisz funkcję y = %s w postaci kanonicznej." % poly(cs), ans, ["y = " + canon(a, -p, q), "y = " + canon(a, p, -q) if q else "y = " + canon(a, p, 1), "y = " + canon(a, p, cs[2]) if cs[2] != q else "y = " + canon(a, -p, -q), "y = " + canon(1 if a != 1 else 2, p, q)],
                 "Wierzchołek (%s; %s), więc <b>%s</b>." % (num(p), num(q), ans))

    def miejsca():
        a = ch([1, -1, 2, -2, 3])
        r1, r2 = sorted(L.R.sample(range(-8, 9), 2))
        cs = [a, -a * (r1 + r2), a * r1 * r2]
        if L.R.random() < 0.4:
            d = cs[1] ** 2 - 4 * cs[0] * cs[2]
            return W("Oblicz wyróżnik Δ trójmianu %s." % poly(cs), num(d), [num(cs[1] ** 2 + 4 * cs[0] * cs[2]), num(cs[1] ** 2 - 2 * cs[0] * cs[2]), num(cs[1] - 4 * cs[0] * cs[2]), num(d + 4)],
                     "Δ = b² − 4ac = %s − 4 · %s · %s = <b>%s</b>." % (num(cs[1] ** 2), sgn(cs[0]), sgn(cs[2]), num(d)))
        ans = "x = %s lub x = %s" % (num(r1), num(r2))
        return W("Wyznacz miejsca zerowe funkcji f(x) = %s." % poly(cs), ans, ["x = %s lub x = %s" % (num(-r2), num(-r1)), "x = %s lub x = %s" % (num(r1), num(r2 + 1)), "x = %s" % num(r2), "brak miejsc zerowych"],
                 "Δ = %s, √Δ = %s, x = (−b ± √Δ) : 2a: <b>%s</b>." % (num(cs[1] ** 2 - 4 * cs[0] * cs[2]), num(abs(a) * (r2 - r1)), ans))

    def iloczyn():
        a = ch([1, -1, 2, -2, 3])
        r1, r2 = sorted(L.R.sample(range(-8, 9), 2))
        cs = [a, -a * (r1 + r2), a * r1 * r2]
        ans = "f(x) = " + factored(a, r1, r2)
        return W("Zapisz funkcję f(x) = %s w postaci iloczynowej." % poly(cs), ans, ["f(x) = " + factored(a, -r1, -r2), "f(x) = " + factored(1 if a != 1 else 2, r1, r2), "f(x) = " + factored(a, r1, -r2) if r2 else "f(x) = " + factored(a, r1, 1),
                                                                                    "f(x) = " + factored(a, r1 + 1, r2 - 1) if r1 + 1 != r2 - 1 else "f(x) = " + factored(a, r1 - 1, r2 + 1)],
                 "Miejsca zerowe to %s i %s, więc <b>%s</b>." % (num(r1), num(r2), ans))

    def wartosci():
        a, p, q, cs = ogolna()
        r = L.R.random()
        if r < 0.5:
            ans = iv(q, None, True) if a > 0 else iv(None, q, False, True)
            return W("Wyznacz zbiór wartości funkcji f(x) = %s." % poly(cs), ans, [iv(None, q, False, True) if a > 0 else iv(q, None, True), iv(p, None, True) if a > 0 else iv(None, p, False, True), iv(q, None) if a > 0 else iv(None, q), "ℝ"],
                     "Wierzchołek ma y = %s, a ramiona są skierowane %s. Zbiór wartości: <b>%s</b>." % (num(q), "w górę" if a > 0 else "w dół", ans))
        up = a > 0
        ans = iv(p, None, True) if up else iv(None, p, False, True)
        return W("W jakim przedziale funkcja f(x) = %s jest rosnąca?" % poly(cs), ans, [iv(None, p, False, True) if up else iv(p, None, True), iv(q, None, True) if up else iv(None, q, False, True), iv(-p, None, True) if up and p else iv(None, -p, False, True) if p else iv(1, None, True), "ℝ"],
                 "Wierzchołek ma x = %s, ramiona %s, więc funkcja rośnie w przedziale <b>%s</b>." % (num(p), "w górę" if up else "w dół", ans))

    def przedzial():
        a, p, q, cs = ogolna()
        lo = ri(-6, 3)
        hi = lo + ri(2, 6)
        f = lambda x: a * (x - p) ** 2 + q
        vals = [f(lo), f(hi)] + ([q] if lo <= p <= hi else [])
        want = ch(["największą", "najmniejszą"])
        v = max(vals) if want == "największą" else min(vals)
        wr = [min(vals) if want == "największą" else max(vals), q, f(lo) if f(lo) != v else f(hi), f(hi) + 1, v + 2]
        return W("Jaką %s wartość przyjmuje funkcja f(x) = %s w przedziale ⟨%s; %s⟩?" % (want, poly(cs), num(lo), num(hi)), num(v), [num(w) for w in wr],
                 "f(%s) = %s, f(%s) = %s%s. Odpowiedź: <b>%s</b>." % (num(lo), num(f(lo)), num(hi), num(f(hi)), ", a wierzchołek (x = %s) leży w przedziale: f(%s) = %s" % (num(p), num(p), num(q)) if lo <= p <= hi else ", wierzchołek (x = %s) leży poza przedziałem" % num(p), num(v)))

    def optym():
        r = ri(0, 2)
        if r == 0:
            s = 2 * ri(5, 40)
            return W("Suma dwóch liczb wynosi %d. Jaki największy iloczyn mogą mieć te liczby?" % s, num((s // 2) ** 2), [num(s * s // 2), num((s // 2) * (s // 2 - 1)), num(s), num((s // 2) ** 2 + s // 2)],
                     "x(%d − x) ma największą wartość dla x = %d: %d · %d = <b>%s</b>." % (s, s // 2, s // 2, s // 2, num((s // 2) ** 2)))
        if r == 1:
            o = 4 * ri(3, 30)
            return W("Prostokąt ma obwód %d cm. Jakie największe pole może mieć?" % o, "%s cm²" % num((o // 4) ** 2), ["%s cm²" % num(o * o // 8), "%s cm²" % num((o // 4) * (o // 4 - 1)), "%s cm²" % num(o), "%s cm²" % num((o // 2) ** 2)],
                     "P(x) = x(%d − x), największe dla x = %d (kwadrat): <b>%s cm²</b>." % (o // 2, o // 4, num((o // 4) ** 2)))
        Lw = 4 * ri(5, 30)
        return W("Działkę w kształcie prostokąta przy ścianie budynku ogrodzono z trzech stron siatką o długości %d m. Jakie największe pole może mieć działka?" % Lw, "%s m²" % num(Lw * Lw // 8),
                 ["%s m²" % num((Lw // 4) ** 2), "%s m²" % num((Lw // 3) ** 2), "%s m²" % num(Lw * Lw // 4), "%s m²" % num(Lw * Lw // 16)],
                 "P(x) = x(%d − 2x), największe dla x = %d m: %d · %d = <b>%s m²</b>." % (Lw, Lw // 4, Lw // 4, Lw // 2, num(Lw * Lw // 8)))

    sets = [("Wierzchołek paraboli", [(wierz, 20)]), ("Postać kanoniczna i iloczynowa", [(kanon, 10), (iloczyn, 10)]), ("Wyróżnik i miejsca zerowe", [(miejsca, 20)]),
            ("Zbiór wartości i monotoniczność", [(wartosci, 20)]), ("Wartość największa i najmniejsza", [(przedzial, 12), (optym, 8)])]
    return unit("funkcja-kwadratowa", "F", "Funkcja kwadratowa", "Funkcja kwadratowa",
                "Postać ogólna, kanoniczna i iloczynowa funkcji kwadratowej, wierzchołek paraboli, wyróżnik i miejsca zerowe, zbiór wartości, monotoniczność, wartość największa i najmniejsza w przedziale domkniętym, zadania optymalizacyjne.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: funkcja kwadratowa – wierzchołek, postać kanoniczna i iloczynowa, Δ, wartość największa. 100 zadań z odpowiedziami.",
                "Wierzchołek: p = −b/2a, q = f(p)", "Δ = b² − 4ac", sets,
                ["Postać ogólna: y = ax² + bx + c. Postać kanoniczna: y = a(x − p)² + q, gdzie (p; q) to wierzchołek. Postać iloczynowa: y = a(x − x₁)(x − x₂).",
                 "Wyróżnik Δ = b² − 4ac: dla Δ &gt; 0 są dwa miejsca zerowe, dla Δ = 0 jedno, dla Δ &lt; 0 żadnego.",
                 "Dla a &gt; 0 ramiona paraboli są skierowane w górę, a najmniejsza wartość to q. Dla a &lt; 0 – w dół, a q jest wartością największą.",
                 "Na przedziale ⟨m; n⟩ porównujemy f(m), f(n) i – jeśli wierzchołek leży w przedziale – wartość q."],
                [("y = x² − 6x + 5", ["p = 6 : 2 = 3", "q = 9 − 18 + 5 = −4"], "W = (3; −4), y = (x − 3)² − 4"), ("x² − x − 6 = 0", ["Δ = 1 + 24 = 25", "x = (1 ± 5) : 2"], "x = −2 lub x = 3")],
                [["p = b : 2a", "p = −b : 2a – pamiętaj o minusie"], ["Wartość największa jest zawsze w wierzchołku", "Tylko gdy wierzchołek leży w przedziale; inaczej sprawdzamy końce"]],
                [("Do czego służy postać kanoniczna?", "Od razu widać wierzchołek paraboli, oś symetrii i najmniejszą lub największą wartość funkcji."),
                 ("Gdzie spotyka się funkcję kwadratową?", "Tor rzuconej piłki, pole prostokąta o stałym obwodzie, zysk zależny od ceny – to przykłady funkcji kwadratowych.")])


# ============================================================ 3. równania i nierówności kwadratowe
def rownania_kwadratowe():
    def niezup():
        r = ri(0, 2)
        k = ri(1, 12)
        if r == 0:
            a = ch([1, 2, 3])
            return W("Rozwiąż równanie: %s = 0" % poly([a, 0, -a * k * k]), "x = %s lub x = %s" % (num(-k), num(k)), ["x = %s" % num(k), "x = %s lub x = %s" % (num(-k * k), num(k * k)), "brak rozwiązań", "x = 0 lub x = %s" % num(k)],
                     "x² = %d, więc <b>x = %s lub x = %s</b>." % (k * k, num(-k), num(k)))
        if r == 1:
            a = ch([1, 2, 3, -1])
            b = ri(-12, 12)
            if b == 0:
                return None
            z = F(-b, a)
            lo, hi = sorted([F(0), z])
            return W("Rozwiąż równanie: %s = 0" % poly([a, b, 0]), "x = %s lub x = %s" % (n(lo), n(hi)), ["x = %s" % n(z), "x = 0 lub x = %s" % n(-z), "x = %s lub x = %s" % (n(-abs(z)), n(abs(z))), "brak rozwiązań"],
                     "Wyłączamy x przed nawias: x(%s) = 0. <b>x = %s lub x = %s</b>." % (lin(a, b), n(lo), n(hi)))
        return W("Rozwiąż równanie: %s = 0" % poly([1, 0, k * k]), "brak rozwiązań", ["x = %s lub x = %s" % (num(-k), num(k)), "x = %s" % num(k), "x = 0", "x = %s" % num(-k * k)],
                 "x² = %s, a kwadrat liczby nie może być ujemny: <b>brak rozwiązań</b>." % num(-k * k))

    def pelne():
        a = ch([1, 1, -1, 2, 3])
        r1, r2 = sorted(L.R.sample(range(-9, 10), 2))
        cs = [a, -a * (r1 + r2), a * r1 * r2]
        ans = "x = %s lub x = %s" % (num(r1), num(r2))
        return W("Rozwiąż równanie: %s = 0" % poly(cs), ans, ["x = %s lub x = %s" % (num(-r2), num(-r1)), "x = %s lub x = %s" % (num(r1 - 1), num(r2)), "x = %s" % num(r1), "x = %s lub x = %s" % (num(r1 * r2), num(r1 + r2)) if r1 * r2 not in (r1, r2) else "brak rozwiązań"],
                 "Δ = %s, x₁ = %s, x₂ = %s: <b>%s</b>." % (num(cs[1] ** 2 - 4 * cs[0] * cs[2]), num(r1), num(r2), ans))

    def ile():
        a, b, c = ch([1, -1, 2, 3, -2]), ri(-8, 8), ri(-9, 9)
        d = b * b - 4 * a * c
        ans = "dwa rozwiązania" if d > 0 else ("jedno rozwiązanie" if d == 0 else "brak rozwiązań")
        return W("Ile rozwiązań ma równanie %s = 0?" % poly([a, b, c]), ans, [x for x in ["dwa rozwiązania", "jedno rozwiązanie", "brak rozwiązań", "trzy rozwiązania"] if x != ans],
                 "Δ = %s %s 0, więc <b>%s</b>." % (num(d), "&gt;" if d > 0 else ("=" if d == 0 else "&lt;"), ans))

    def nier():
        a = ch([1, -1, 2, -2])
        r1, r2 = sorted(L.R.sample(range(-8, 9), 2))
        cs = [a, -a * (r1 + r2), a * r1 * r2]
        op = ch(["&gt;", "≥", "&lt;", "≤"])
        cl = op in ("≥", "≤")
        inside = (op in ("&lt;", "≤")) == (a > 0)
        ins = "x ∈ " + iv(r1, r2, cl, cl)
        out = "x ∈ " + iv(None, r1, False, cl) + " ∪ " + iv(r2, None, cl)
        ans = ins if inside else out
        wr = [out if inside else ins, "x ∈ " + iv(r1, r2, not cl, not cl) if inside else "x ∈ " + iv(None, r1, False, not cl) + " ∪ " + iv(r2, None, not cl), "x ∈ " + iv(-r2, -r1, cl, cl), "x ∈ " + iv(r1, None, cl)]
        return W("Rozwiąż nierówność: %s %s 0" % (poly(cs), op), ans, wr,
                 "Miejsca zerowe: %s i %s, ramiona paraboli %s. Odpowiedź: <b>%s</b>." % (num(r1), num(r2), "w górę" if a > 0 else "w dół", ans))

    def zad():
        r = ri(0, 2)
        if r == 0:
            k = ri(3, 30)
            return W("Iloczyn dwóch kolejnych liczb naturalnych wynosi %s. Jaka jest mniejsza z nich?" % num(k * (k + 1)), num(k), [num(k + 1), num(k - 1), num(k * (k + 1) // 2), num(k + 2)],
                     "x(x + 1) = %s, x² + x − %s = 0, x = <b>%s</b> (ujemne rozwiązanie odrzucamy)." % (num(k * (k + 1)), num(k * (k + 1)), num(k)))
        if r == 1:
            a = ri(3, 15)
            b = a + ri(1, 8)
            return W("Prostokąt ma pole %d cm², a jeden bok jest o %d cm dłuższy od drugiego. Ile ma krótszy bok?" % (a * b, b - a), "%d cm" % a, ["%d cm" % b, "%d cm" % (a * b // 2), "%d cm" % (a + 1), "%d cm" % (b - a)],
                     "x(x + %d) = %d, rozwiązanie dodatnie: <b>x = %d cm</b>." % (b - a, a * b, a))
        k = ri(4, 12)
        return W("Ile boków ma wielokąt, który ma %d %s?" % (k * (k - 3) // 2, plw(k * (k - 3) // 2, "przekątną", "przekątne", "przekątnych")), num(k), [num(k + 1), num(k - 1), num(k * (k - 3) // 2), num(2 * k)],
                 "n(n − 3) : 2 = %d, n² − 3n − %d = 0, <b>n = %d</b>." % (k * (k - 3) // 2, k * (k - 3), k))

    sets = [("Równania niezupełne", [(niezup, 20)]), ("Równania zupełne", [(pelne, 20)]), ("Liczba rozwiązań", [(ile, 20)]), ("Nierówności kwadratowe", [(nier, 20)]),
            ("Zadania tekstowe", [(zad, 14), (nier, 6)])]
    return unit("rownania-i-nierownosci-kwadratowe", "A", "Równania i nierówności kwadratowe", "Równania i nierówności kwadratowe",
                "Rozwiązywanie równań kwadratowych zupełnych i niezupełnych, liczba rozwiązań w zależności od wyróżnika, nierówności kwadratowe, zadania tekstowe prowadzące do równań kwadratowych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: równania i nierówności kwadratowe – Δ, równania niezupełne, nierówności, zadania. 100 zadań z odpowiedziami.",
                "x = (−b ± √Δ) : 2a", "Nierówność: rysuj parabolę i odczytaj", sets,
                ["Równanie ax² + bx = 0 rozwiązujemy, wyłączając x przed nawias. Równanie x² = k ma dwa rozwiązania dla k &gt; 0.",
                 "Równanie zupełne rozwiązujemy wzorami: Δ = b² − 4ac, x₁,₂ = (−b ± √Δ) : 2a.",
                 "Nierówność kwadratową rozwiązujemy w trzech krokach: miejsca zerowe, szkic paraboli, odczytanie, gdzie wykres jest nad osią lub pod nią."],
                [("x² − 5x + 6 = 0", ["Δ = 25 − 24 = 1", "x = (5 ± 1) : 2"], "x = 2 lub x = 3"), ("x² − 4 &lt; 0", ["miejsca zerowe −2 i 2", "ramiona w górę"], "x ∈ (−2; 2)")],
                [["x² = 9, więc x = 3", "Są dwa rozwiązania: x = −3 lub x = 3"], ["Dzielę x² = 3x przez x", "Tracimy rozwiązanie x = 0; wyłączamy x przed nawias"]],
                [("Co zrobić, gdy Δ &lt; 0?", "Równanie nie ma rozwiązań. W nierówności wynik zależy od tego, czy cała parabola leży nad osią, czy pod nią."),
                 ("Jak sprawdzić rozwiązanie?", "Wstaw liczbę do równania – lewa strona musi dać 0.")])


# ============================================================ 4. wielomiany
def wielomiany():
    def rnd_poly(d):
        cs = [ch([1, -1, 2, -2, 3])] + [ri(-5, 5) for _ in range(d)]
        return cs

    def ev(cs, x):
        v = 0
        for c in cs:
            v = v * x + c
        return v

    def wart():
        cs = rnd_poly(3)
        x = ri(-3, 3)
        v = ev(cs, x)
        return W("Oblicz W(%s), gdy W(x) = %s." % (num(x), poly(cs)), num(v), [num(ev(cs, -x)) if ev(cs, -x) != v else num(v + 1), num(v + 2), num(v - cs[-1] * 2) if cs[-1] else num(v - 3), num(sum(cs))] if sum(cs) != v else [num(ev(cs, -x)) if ev(cs, -x) != v else num(v + 1), num(v + 2), num(v - 3)],
                 "Podstawiamy x = %s: <b>%s</b>." % (num(x), num(v)))

    def stopien():
        d1, d2, d3 = ri(1, 5), ri(1, 4), ri(0, 3)
        a1 = ch([1, 2, 3, -1])
        f1 = poly([a1] + [0] * (d1 - 1) + [ri(1, 5)])
        f2 = poly([1] + [0] * (d2 - 1) + [-ri(1, 5)])
        q = "(%s)(%s)" % (f1, f2) + ("" if d3 == 0 else " + x%s" % {1: "", 2: "²", 3: "³"}[d3])
        return W("Jakiego stopnia jest wielomian W(x) = %s?" % q, num(d1 + d2), [num(d1 * d2) if d1 * d2 != d1 + d2 else num(d1 + d2 + 1), num(max(d1, d2)), num(d1 + d2 - 1), num(d1 + d2 + d3) if d3 and d1 + d2 + d3 != d1 + d2 else num(d1 + d2 + 2)],
                 "Stopień iloczynu to suma stopni: %d + %d = <b>%d</b>." % (d1, d2, d1 + d2))

    def dzial():
        a, b = rnd_poly(2), rnd_poly(1)
        if L.R.random() < 0.5:
            s = [a[0], a[1] + b[0], a[2] + b[1]]
            return W("Oblicz W(x) + P(x), gdy W(x) = %s i P(x) = %s." % (poly(a), poly(b)), poly(s), [poly([a[0] + b[0], a[1] + b[1], a[2]]), poly([a[0], a[1] - b[0], a[2] - b[1]]), poly([a[0], a[1] + b[0], a[2] - b[1]]), poly([a[0], a[1] + b[0], a[2] + b[1] + 1])],
                     "Dodajemy wyrazy podobne: <b>%s</b>." % poly(s))
        m = [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1] + a[2] * b[0], a[2] * b[1]]
        return W("Oblicz W(x) · P(x), gdy W(x) = %s i P(x) = %s." % (poly(a), poly(b)), poly(m), [poly([m[0], m[1], m[2] + 1, m[3]]), poly([a[0] * b[0], a[1] * b[1], a[2] * b[1]]), poly([m[0], -m[1], m[2], m[3]]), poly([m[0], m[1], m[2], -m[3]]) if m[3] else poly([m[0], m[1], -m[2], 1])],
                 "Mnożymy każdy wyraz przez każdy: <b>%s</b>." % poly(m))

    def pierw():
        r = ri(0, 2)
        if r == 0:
            p, q, s = sorted(L.R.sample(range(-7, 8), 3))
            zs = ["(%s)" % sh("x", v) if v else "x" for v in (p, q, s)]
            ans = "x ∈ {%s, %s, %s}" % (num(p), num(q), num(s))
            return W("Rozwiąż równanie: %s = 0" % "".join(zs), ans, ["x ∈ {%s, %s, %s}" % (num(-s), num(-q), num(-p)), "x ∈ {%s, %s}" % (num(p), num(s)), "x ∈ {%s, %s, %s}" % (num(p), num(q), num(s + 1)), "x = %s" % num(p * q * s) if p * q * s else "x = 1"],
                     "Iloczyn jest zerem, gdy jeden z czynników jest zerem: <b>%s</b>." % ans)
        k = ri(1, 9)
        if r == 1:
            ans = "x ∈ {%s, 0, %s}" % (num(-k), num(k))
            return W("Rozwiąż równanie: %s = 0" % poly([1, 0, -k * k, 0]), ans, ["x ∈ {0, %s}" % num(k), "x ∈ {%s, %s}" % (num(-k), num(k)), "x ∈ {0, %s}" % num(k * k), "x ∈ {%s, 0, %s}" % (num(-k * k), num(k * k))],
                     "x(x² − %d) = x(x − %d)(x + %d) = 0: <b>%s</b>." % (k * k, k, k, ans))
        m = ri(-8, 8)
        if m == 0 or abs(m) == k:
            return None
        rs = sorted([m, -k, k])
        ans = "x ∈ {%s}" % ", ".join(num(v) for v in rs)
        return W("Rozwiąż równanie: (x² − %d)(%s) = 0" % (k * k, sh("x", m)), ans, ["x ∈ {%s, %s}" % (num(k), num(m)), "x ∈ {%s}" % ", ".join(num(v) for v in sorted([-m, -k, k])), "x ∈ {%s, %s, %s}" % (num(-k * k), num(k * k), num(m)), "x ∈ {%s, %s}" % (num(-k), num(k))],
                 "x² − %d = 0 daje x = ±%d, a drugi czynnik x = %s: <b>%s</b>." % (k * k, k, num(m), ans))

    def bezout():
        cs = rnd_poly(3)
        a = ri(-3, 3)
        if a == 0:
            return None
        v = ev(cs, a)
        return W("Jaka jest reszta z dzielenia wielomianu W(x) = %s przez dwumian %s?" % (poly(cs), sh("x", a)), num(v), [num(ev(cs, -a)) if ev(cs, -a) != v else num(v + 1), num(v + 2), num(cs[-1]) if cs[-1] != v else num(v - 2), num(0) if v else num(1)],
                 "Z twierdzenia Bézouta reszta to W(%s) = <b>%s</b>." % (num(a), num(v)))

    def param():
        a = ri(-3, 3)
        if a == 0:
            return None
        b, c = ri(-5, 5), ri(-9, 9)
        # W(x) = x³ + m x² + b x + c, W(a) = 0 → m = −(a³ + b a + c)/a²
        m = F(-(a ** 3 + b * a + c), a * a)
        if m.denominator != 1:
            return None
        rest = expr([(b, "x"), (c, "")])
        rest = "" if rest == "0" else (" − " + rest[1:] if rest.startswith(MI) else " + " + rest)
        return W("Liczba %s jest pierwiastkiem wielomianu W(x) = x³ + mx²%s. Oblicz m." % (num(a), rest),
                 "m = %s" % n(m), ["m = %s" % n(-m) if m else "m = 1", "m = %s" % n(m + 1), "m = %s" % n(m * a) if m * a != m else "m = %s" % n(m - 1), "m = %s" % num(a)] if a != m else ["m = %s" % n(-m) if m else "m = 1", "m = %s" % n(m + 1), "m = %s" % n(m - 2)],
                 "W(%s) = 0: %s + %s · m + %s = 0, skąd <b>m = %s</b>." % (num(a), num(a ** 3), num(a * a), num(b * a + c), n(m)))

    sets = [("Wartość i stopień wielomianu", [(wart, 12), (stopien, 8)]), ("Dodawanie i mnożenie wielomianów", [(dzial, 20)]), ("Równania wielomianowe", [(pierw, 20)]),
            ("Twierdzenie Bézouta", [(bezout, 20)]), ("Pierwiastki i parametry", [(param, 12), (pierw, 8)])]
    return unit("wielomiany", "A", "Wielomiany i równania wielomianowe", "Wielomiany",
                "Wielomiany jednej zmiennej: stopień, wartość, dodawanie, odejmowanie i mnożenie, rozkład na czynniki, równania wielomianowe w postaci iloczynowej, twierdzenie Bézouta i reszta z dzielenia przez dwumian x − a.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: wielomiany – stopień, działania, równania, twierdzenie Bézouta. 100 zadań z odpowiedziami.",
                "Reszta z dzielenia przez (x − a) to W(a)", "Iloczyn = 0, gdy jeden czynnik = 0", sets,
                ["Stopień wielomianu to najwyższa potęga x. Stopień iloczynu to suma stopni czynników.",
                 "Równanie wielomianowe rozwiązujemy, rozkładając wielomian na czynniki: wyłączając wspólny czynnik, stosując wzory skróconego mnożenia lub grupując wyrazy.",
                 "Twierdzenie Bézouta: reszta z dzielenia W(x) przez (x − a) wynosi W(a). Jeśli W(a) = 0, to a jest pierwiastkiem i W(x) dzieli się przez (x − a)."],
                [("x³ − 4x = 0", ["x(x² − 4) = 0", "x(x − 2)(x + 2) = 0"], "x ∈ {−2, 0, 2}"), ("Reszta z dzielenia x³ + 2x − 1 przez x − 1", ["W(1) = 1 + 2 − 1"], "2")],
                [["x³ = 4x, dzielę przez x", "Tracimy pierwiastek 0. Przenosimy na jedną stronę i wyłączamy x"], ["Reszta z dzielenia przez (x + 2) to W(2)", "To W(−2), bo x + 2 = x − (−2)"]],
                [("Ile pierwiastków może mieć wielomian stopnia 3?", "Co najwyżej trzy. Może mieć też jeden, np. x³ + 1."),
                 ("Po co twierdzenie Bézouta?", "Pozwala szybko obliczyć resztę i sprawdzić, czy liczba jest pierwiastkiem, bez dzielenia pisemnego.")])


# ============================================================ 5. wyrażenia i równania wymierne
def wymierne():
    def dziedz():
        a, b = ri(-8, 8), ri(-8, 8)
        if a == b:
            return None
        lo, hi = sorted([a, b])
        ans = "ℝ ∖ {%s, %s}" % (num(lo), num(hi))
        return W("Wyznacz dziedzinę wyrażenia %s." % FR("x + %d" % ri(1, 9), "(%s)(%s)" % (sh("x", a), sh("x", b))), ans, ["ℝ ∖ {%s, %s}" % (num(-hi), num(-lo)), "ℝ ∖ {%s}" % num(hi), "ℝ", "ℝ ∖ {%s, %s}" % (num(lo), num(hi + 1))],
                 "Mianownik nie może być zerem: x ≠ %s i x ≠ %s. Dziedzina: <b>%s</b>." % (num(lo), num(hi), ans))

    def upr():
        a = ri(1, 9)
        r = ri(0, 2)
        s = ch([1, -1])
        if r == 0:
            ans = lin(1, s * a)
            return W("Uprość wyrażenie %s (dla x ≠ %s)." % (FR("x² − %d" % (a * a), sh("x", -s * a)), num(-s * a)), ans, [lin(1, -s * a), "x² − %d" % a, lin(1, 0) if a else "1", lin(1, s * a * a)],
                     "x² − %d = (x − %d)(x + %d), skracamy: <b>%s</b>." % (a * a, a, a, ans))
        if r == 1:
            ans = lin(1, s * a)
            return W("Uprość wyrażenie %s (dla x ≠ 0)." % FR(poly([1, s * a, 0]), "x"), ans, [lin(1, 0), lin(s * a, 0) if a != 1 else lin(2, 0), lin(1, -s * a), poly([1, s * a, 0])],
                     "Wyłączamy x: x(%s) : x = <b>%s</b>." % (ans, ans))
        ans = lin(1, -s * a)
        return W("Uprość wyrażenie %s (dla x ≠ %s)." % (FR(poly([1, -2 * s * a, a * a]), sh("x", s * a)), num(s * a)), ans, [lin(1, s * a), poly([1, 0, a * a]), lin(1, -2 * s * a), lin(2, -s * a)],
                 "Licznik to (%s)², skracamy: <b>%s</b>." % (sh("x", s * a), ans))

    def rown():
        x0 = ri(-9, 12)
        c = ch([2, 3, 4, -1, -2, 5])
        b = ri(-6, 6)
        if x0 == b:
            return None
        a = c * (x0 - b) - x0
        return W("Rozwiąż równanie: %s = %s" % (FR(lin(1, a), sh("x", b)), num(c)), "x = %s" % num(x0), ["x = %s" % num(b), "x = %s" % num(-x0) if x0 else "x = 1", "x = %s" % num(x0 + 1), "brak rozwiązań"],
                 "x ≠ %s. Mnożymy przez mianownik: %s = %s(%s), skąd <b>x = %s</b>." % (num(b), lin(1, a), num(c), sh("x", b), num(x0)))

    def odwr():
        r = ri(0, 2)
        if r == 0:
            p, q = ri(-6, 6), ri(-6, 6)
            if p == 0 or q == 0:
                return None
            a = p * q
            return W("Wykres funkcji f(x) = a/x przechodzi przez punkt %s. Ile wynosi a?" % P2(p, q), "a = %s" % num(a), ["a = %s" % n(F(q, p)) if F(q, p) != a else "a = %s" % num(a + 1), "a = %s" % num(p + q), "a = %s" % num(-a), "a = %s" % n(F(p, q)) if F(p, q) != a else "a = %s" % num(a - 1)],
                     "q = a : p, więc a = p · q = %s · %s = <b>%s</b>." % (num(p), sgn(q), num(a)))
        if r == 1:
            w, d = ri(2, 9), ri(2, 12)
            w2 = ch([x for x in range(2, 16) if (w * d) % x == 0 and x != w])
            vb = "wykona %d robotników" % w2 if w2 >= 5 else "wykonają %d robotnicy" % w2
            return W("%d robotników wykonuje pracę w %d dni. W ile dni tę samą pracę %s?" % (w, d, vb) if w >= 5 else "%d robotnicy wykonują pracę w %d dni. W ile dni tę samą pracę %s?" % (w, d, vb),
                     "w %d dni" % (w * d // w2) if w * d // w2 != 1 else "w 1 dzień", ["w %d dni" % (d * w2 // w) if d * w2 % w == 0 and d * w2 // w != w * d // w2 else "w %d dni" % (w * d // w2 + 1), "w %d dni" % (w * d), "w %d dni" % (d + w - w2) if d + w - w2 > 1 and d + w - w2 != w * d // w2 else "w %d dni" % (w * d // w2 + 2), "w %d dni" % (w * d // w2 + 3)],
                     "To proporcjonalność odwrotna: %d · %d = %d · x, x = <b>%d</b>." % (w, d, w2, w * d // w2))
        v, t = ch([40, 50, 60, 80, 90]), ch([2, 3, 4, 5, 6])
        v2 = ch([x for x in (30, 40, 45, 50, 60, 72, 80, 90, 100, 120) if (v * t) % x == 0 and x != v])
        return W("Samochód jadący z prędkością %d km/h pokonuje trasę w %d h. W ile godzin pokona ją z prędkością %d km/h?" % (v, t, v2), "%s h" % n(F(v * t, v2)), ["%s h" % n(F(v2 * t, v)), "%s h" % n(F(t * v2 - v, v) if t * v2 > v else F(t + 1)), "%s h" % n(F(v * t, v2) + 1), "%s h" % num(v * t)],
                 "s = %d · %d = %d km, t = %d : %d = <b>%s h</b>." % (v, t, v * t, v * t, v2, n(F(v * t, v2))))

    def dodaj():
        a, b = ri(1, 6), ri(1, 6)
        c = ri(1, 6)
        top = lin(a + b, a * c)
        ans = FR(top, "x(%s)" % sh("x", -c))
        return W("Wykonaj dodawanie: %s + %s" % (FR(num(a), "x"), FR(num(b), sh("x", -c))), ans, [FR(num(a + b), "x(%s)" % sh("x", -c)), FR(num(a + b), "2x + %d" % c), FR(lin(a + b, c), "x(%s)" % sh("x", -c)) if a != 1 else FR(lin(a + b, 2 * c), "x(%s)" % sh("x", -c)), FR(top, "x + %d" % c)],
                 "Wspólny mianownik x(%s): %s = <b>%s</b>." % (sh("x", -c), FR("%d(%s) + %dx" % (a, sh("x", -c), b), "x(%s)" % sh("x", -c)), ans))

    sets = [("Dziedzina wyrażenia wymiernego", [(dziedz, 20)]), ("Skracanie wyrażeń", [(upr, 20)]), ("Dodawanie wyrażeń wymiernych", [(dodaj, 20)]), ("Równania wymierne", [(rown, 20)]),
            ("Proporcjonalność odwrotna", [(odwr, 20)])]
    return unit("wyrazenia-i-rownania-wymierne", "A", "Wyrażenia i równania wymierne", "Wyrażenia wymierne",
                "Dziedzina wyrażenia wymiernego, skracanie, dodawanie i odejmowanie wyrażeń wymiernych, proste równania wymierne, funkcja f(x) = a/x i proporcjonalność odwrotna w zadaniach.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: wyrażenia wymierne – dziedzina, skracanie, dodawanie, równania, proporcjonalność odwrotna. 100 zadań z odpowiedziami.",
                "Mianownik nie może być zerem", "y = a/x: proporcjonalność odwrotna", sets,
                ["Wyrażenie wymierne to iloraz wielomianów. Dziedziną są liczby, dla których mianownik nie jest zerem.",
                 "Skracamy czynniki, nie składniki: (x² − 9) : (x − 3) = (x − 3)(x + 3) : (x − 3) = x + 3.",
                 "Równanie wymierne: najpierw dziedzina, potem mnożymy obie strony przez mianownik i sprawdzamy, czy wynik należy do dziedziny.",
                 "Wielkości są odwrotnie proporcjonalne, gdy ich iloczyn jest stały: y = a/x."],
                [("(x + 5) : (x − 1) = 3", ["x ≠ 1", "x + 5 = 3x − 3", "2x = 8"], "x = 4"), ("6 robotników – 10 dni, 4 robotników – ?", ["6 · 10 = 4 · x"], "15 dni")],
                [["(x + 2) : x = 2 po skróceniu x", "Nie skracamy składnika. Skracać można tylko czynniki"], ["Zapominam o dziedzinie", "Rozwiązanie, które zeruje mianownik, odrzucamy"]],
                [("Jak rozpoznać proporcjonalność odwrotną?", "Gdy jedna wielkość rośnie dwa razy, druga maleje dwa razy, a ich iloczyn się nie zmienia."),
                 ("Czy wynik równania wymiernego zawsze jest dobry?", "Nie. Sprawdź, czy nie zeruje mianownika – wtedy go odrzucamy.")])


# ============================================================ 6. kąty w okręgu i wielokąty
def katy_w_okregu():
    def srodk():
        a = ri(10, 89)
        if L.R.random() < 0.5:
            return W("Kąt środkowy ma %d°. Ile ma kąt wpisany oparty na tym samym łuku?" % (2 * a), "%d°" % a, ["%d°" % (4 * a) if 4 * a < 360 else "%d°" % (a + 10), "%d°" % (180 - a), "%d°" % (2 * a), "%d°" % (90 - a // 2) if 90 - a // 2 > 0 else "%d°" % (a + 20)],
                     "Kąt wpisany jest dwa razy mniejszy od środkowego: %d° : 2 = <b>%d°</b>." % (2 * a, a))
        return W("Kąt wpisany ma %d°. Ile ma kąt środkowy oparty na tym samym łuku?" % a, "%d°" % (2 * a), ["%s°" % n(F(a, 2)), "%d°" % (180 - a), "%d°" % a, "%d°" % (360 - 2 * a)],
                 "Kąt środkowy jest dwa razy większy od wpisanego: 2 · %d° = <b>%d°</b>." % (a, 2 * a))

    def polokrag():
        a = ri(10, 80)
        r = ri(0, 1)
        if r == 0:
            return W("Trójkąt ABC jest wpisany w okrąg, a bok AB jest średnicą. Kąt BAC ma %d°. Ile ma kąt ABC?" % a, "%d°" % (90 - a), ["%d°" % (180 - a), "%d°" % a, "%d°" % (90 + a), "%d°" % (2 * a) if 2 * a != 90 - a else "%d°" % (a + 5)],
                     "Kąt ACB jest oparty na średnicy, więc ma 90°. ∠ABC = 180° − 90° − %d° = <b>%d°</b>." % (a, 90 - a))
        b = ri(20, 160)
        return W("Z punktu P poprowadzono dwie styczne do okręgu o środku O w punktach A i B. Kąt APB ma %d°. Ile ma kąt AOB?" % b, "%d°" % (180 - b), ["%d°" % b, "%d°" % (360 - b), "%s°" % n(F(b, 2)), "%d°" % (90 - b // 2) if b < 180 else "%d°" % (b + 10)],
                 "Promień jest prostopadły do stycznej, więc w czworokącie OAPB są dwa kąty proste: 360° − 180° − %d° = <b>%d°</b>." % (b, 180 - b))

    def czworokat():
        r = ri(0, 1)
        if r == 0:
            a = ri(40, 140)
            return W("Czworokąt ABCD jest wpisany w okrąg. Kąt A ma %d°. Ile ma kąt C?" % a, "%d°" % (180 - a), ["%d°" % a, "%d°" % (360 - a), "%d°" % (90 - a) if a < 90 else "%d°" % (a - 90 + 10), "%s°" % n(F(a, 2))],
                     "W czworokącie wpisanym w okrąg przeciwległe kąty sumują się do 180°: <b>%d°</b>." % (180 - a))
        a, b, c = ri(4, 15), ri(4, 15), ri(4, 15)
        d = a + c - b
        if d <= 0:
            return None
        return W("Czworokąt ABCD jest opisany na okręgu. |AB| = %d, |BC| = %d, |CD| = %d. Ile wynosi |DA|?" % (a, b, c), num(d), [num(a + b - c) if a + b - c > 0 and a + b - c != d else num(d + 2), num(b + c - a) if b + c - a > 0 and b + c - a != d else num(d + 3), num(d + 1), num(a + b + c)],
                 "W czworokącie opisanym na okręgu sumy przeciwległych boków są równe: %d + %d = %d + x, <b>x = %d</b>." % (a, c, b, d))

    def wielokat():
        k = ri(5, 12)
        r = ri(0, 2)
        if r == 0:
            return W("Ile wynosi suma kątów wewnętrznych %d-kąta?" % k, "%s°" % num((k - 2) * 180), ["%s°" % num(k * 180), "%s°" % num((k - 1) * 180), "%s°" % num(360), "%s°" % num((k - 3) * 180)],
                     "S = (n − 2) · 180° = %d · 180° = <b>%s°</b>." % (k - 2, num((k - 2) * 180)))
        if r == 1:
            if (k - 2) * 180 % k:
                return None
            return W("Ile ma kąt wewnętrzny %d-kąta foremnego?" % k, "%d°" % ((k - 2) * 180 // k), ["%d°" % (360 // k) if 360 % k == 0 else "%d°" % ((k - 2) * 180 // k + 10), "%d°" % (180 // k) if 180 % k == 0 else "%d°" % ((k - 2) * 180 // k - 10), "%d°" % ((k - 1) * 180 // k) if (k - 1) * 180 % k == 0 else "%d°" % ((k - 2) * 180 // k + 5), "%d°" % (180 - (k - 2) * 180 // k)],
                     "(%d − 2) · 180° : %d = <b>%d°</b>." % (k, k, (k - 2) * 180 // k))
        return W("Ile przekątnych ma %d-kąt?" % k, num(k * (k - 3) // 2), [num(k * (k - 3)), num(k * (k - 1) // 2), num(k - 3), num(k * (k - 2) // 2)],
                 "n(n − 3) : 2 = %d · %d : 2 = <b>%s</b>." % (k, k - 3, num(k * (k - 3) // 2)))

    sets = [("Kąt środkowy i wpisany", [(srodk, 20)]), ("Średnica i styczne", [(polokrag, 20)]), ("Czworokąty wpisane i opisane", [(czworokat, 20)]), ("Kąty wielokątów", [(wielokat, 20)]),
            ("Wszystko razem", [(srodk, 6), (polokrag, 7), (czworokat, 7)])]
    return unit("katy-w-okregu-i-wielokaty", "G", "Kąty w okręgu, czworokąty i wielokąty", "Kąty w okręgu",
                "Kąty środkowe i wpisane, kąt wpisany oparty na średnicy, styczna do okręgu, czworokąty wpisane w okrąg i opisane na okręgu, suma kątów wielokąta, wielokąty foremne, liczba przekątnych.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: kąty w okręgu – środkowy i wpisany, styczne, czworokąty wpisane i opisane, wielokąty. 100 zadań z odpowiedziami.",
                "Kąt wpisany = połowa środkowego", "Kąt oparty na średnicy ma 90°", sets,
                ["Kąt wpisany jest dwa razy mniejszy od kąta środkowego opartego na tym samym łuku. Kąty wpisane oparte na tym samym łuku są równe.",
                 "Kąt wpisany oparty na średnicy jest prosty. Promień poprowadzony do punktu styczności jest prostopadły do stycznej.",
                 "W czworokąt można wpisać okrąg, gdy sumy przeciwległych boków są równe. Na czworokącie można opisać okrąg, gdy sumy przeciwległych kątów wynoszą 180°.",
                 "Suma kątów wewnętrznych n-kąta to (n − 2) · 180°."],
                [("Kąt środkowy 110°", ["110° : 2"], "kąt wpisany 55°"), ("Sześciokąt foremny", ["4 · 180° : 6"], "120°")],
                [["Kąt wpisany jest dwa razy większy od środkowego", "Jest dwa razy mniejszy"], ["Suma kątów n-kąta to n · 180°", "To (n − 2) · 180°"]],
                [("Dlaczego kąt oparty na średnicy jest prosty?", "Kąt środkowy oparty na półokręgu ma 180°, a kąt wpisany jest jego połową."),
                 ("Na jakim czworokącie zawsze da się opisać okrąg?", "Na każdym prostokącie i kwadracie, a także na trapezie równoramiennym.")])


# ============================================================ 7. pola figur płaskich
def pola_figur():
    def trojkat_sin():
        a, b = ri(2, 12), ri(2, 12)
        g = ch([30, 150, 90, 60, 120, 45, 135])
        s = {30: (F(1, 2), 1), 150: (F(1, 2), 1), 90: (F(1), 1), 60: (F(1, 2), 3), 120: (F(1, 2), 3), 45: (F(1, 2), 2), 135: (F(1, 2), 2)}[g]
        coef = F(a * b, 2) * s[0]
        ans = (n(coef) if s[1] == 1 else (n(coef) + "√%d" % s[1] if coef != 1 else "√%d" % s[1])) + " cm²"
        alt = [n(F(a * b, 2)) + " cm²", n(F(a * b)) + " cm²", n(coef * 2) + (("√%d" % s[1]) if s[1] > 1 else "") + " cm²", n(coef) + "√%d cm²" % (5 - s[1] if s[1] != 2 else 3) if s[1] != 1 else n(coef + 1) + " cm²"]
        return W("Trójkąt ma boki %d cm i %d cm, a kąt między nimi %d°. Oblicz jego pole." % (a, b, g), ans, alt,
                 "P = ½ · a · b · sin γ = ½ · %d · %d · sin %d° = <b>%s</b>." % (a, b, g, ans))

    def rownoboczny():
        a = ri(2, 14)
        r = ri(0, 1)
        if r == 0:
            v = F(a * a, 4)
            ans = (n(v) if v != 1 else "") + "√3 cm²"
            return W("Oblicz pole trójkąta równobocznego o boku %d cm." % a, ans, [(n(F(a * a, 2)) if a * a != 2 else "") + "√3 cm²", num(a * a) + " cm²", (n(v) if v != 1 else "") + "√2 cm²", n(F(a * a, 4)) + " cm²" if v.denominator != 1 or True else ""],
                     "P = a²√3 : 4 = %d√3 : 4 = <b>%s</b>." % (a * a, ans))
        v = F(a, 2)
        ans = (n(v) if v != 1 else "") + "√3 cm"
        return W("Oblicz wysokość trójkąta równobocznego o boku %d cm." % a, ans, [(n(F(a)) if a != 1 else "") + "√3 cm", (n(v) if v != 1 else "") + "√2 cm", n(v) + " cm", num(a) + " cm"],
                 "h = a√3 : 2 = <b>%s</b>." % ans)

    def czworokaty():
        r = ri(0, 2)
        if r == 0:
            a, b, h = ri(4, 20), ri(2, 15), ri(2, 12)
            if a == b:
                return None
            return W("Trapez ma podstawy %d cm i %d cm oraz wysokość %d cm. Oblicz jego pole." % (a, b, h), "%s cm²" % n(F((a + b) * h, 2)), ["%s cm²" % n(F((a + b) * h)), "%s cm²" % n(F(a * b * h, 2)), "%s cm²" % n(F(a * h)), "%s cm²" % n(F((a + b) * h, 2) + h)],
                     "P = (a + b) · h : 2 = (%d + %d) · %d : 2 = <b>%s cm²</b>." % (a, b, h, n(F((a + b) * h, 2))))
        if r == 1:
            d1, d2 = ri(2, 20), ri(2, 20)
            return W("Romb ma przekątne %d cm i %d cm. Oblicz jego pole." % (d1, d2), "%s cm²" % n(F(d1 * d2, 2)), ["%s cm²" % n(F(d1 * d2)), "%s cm²" % n(F(d1 + d2)), "%s cm²" % n(F(d1 * d2, 4)), "%s cm²" % n(F(d1 * d2, 2) + 2)],
                     "P = d₁ · d₂ : 2 = <b>%s cm²</b>." % n(F(d1 * d2, 2)))
        a, b = ri(3, 15), ri(3, 15)
        g = ch([30, 45, 60])
        s = {30: (F(1, 2), 1), 45: (F(1, 2), 2), 60: (F(1, 2), 3)}[g]
        c = F(a * b) * s[0]
        ans = (n(c) if s[1] == 1 else (n(c) if c != 1 else "") + "√%d" % s[1]) + " cm²"
        return W("Równoległobok ma boki %d cm i %d cm, a kąt ostry %d°. Oblicz jego pole." % (a, b, g), ans, [n(F(a * b)) + " cm²", n(c / 2) + (("√%d" % s[1]) if s[1] > 1 else "") + " cm²", n(F(a * b, 2) + 1) + " cm²" if s[1] > 1 else n(c * 2) + " cm²", n(c) + "√%d cm²" % ({1: 2, 2: 3, 3: 2}[s[1]])],
                 "P = a · b · sin α = %d · %d · sin %d° = <b>%s</b>." % (a, b, g, ans))

    def kolo():
        r_ = ri(2, 12)
        rr = ri(0, 2)
        if rr == 0:
            return W("Oblicz pole koła o promieniu %d cm." % r_, "%dπ cm²" % (r_ * r_), ["%dπ cm²" % (2 * r_), "%dπ cm²" % (r_ * r_ * 2), "%d cm²" % (r_ * r_), "%dπ cm²" % (4 * r_ * r_)],
                     "P = πr² = <b>%dπ cm²</b>." % (r_ * r_))
        a = ch([30, 45, 60, 90, 120, 135, 150, 180, 240, 270])
        if rr == 1:
            v = F(a * r_ * r_, 360)
            ans = ("" if v == 1 else n(v)) + "π cm²"
            return W("Oblicz pole wycinka koła o promieniu %d cm i kącie środkowym %d°." % (r_, a), ans, [("" if F(a * 2 * r_, 360) == 1 else n(F(a * 2 * r_, 360))) + "π cm²", n(F(r_ * r_)) + "π cm²", ("" if F(a * r_ * r_, 180) == 1 else n(F(a * r_ * r_, 180))) + "π cm²", n(v) + " cm²"],
                     "P = (α : 360°) · πr² = <b>%s</b>." % ans)
        v = F(a * 2 * r_, 360)
        ans = ("" if v == 1 else n(v)) + "π cm"
        return W("Oblicz długość łuku okręgu o promieniu %d cm, wyznaczonego przez kąt środkowy %d°." % (r_, a), ans, [("" if F(a * r_ * r_, 360) == 1 else n(F(a * r_ * r_, 360))) + "π cm", n(F(2 * r_)) + "π cm", ("" if F(a * r_, 360) == 1 else n(F(a * r_, 360))) + "π cm", n(v) + " cm"],
                 "l = (α : 360°) · 2πr = <b>%s</b>." % ans)

    sets = [("Pole trójkąta z sinusem", [(trojkat_sin, 20)]), ("Trójkąt równoboczny", [(rownoboczny, 20)]), ("Pola czworokątów", [(czworokaty, 20)]), ("Koło, wycinek i łuk", [(kolo, 20)]),
            ("Wszystko razem", [(trojkat_sin, 6), (czworokaty, 7), (kolo, 7)])]
    return unit("pola-figur-plaskich", "G", "Pola figur płaskich", "Pola figur płaskich",
                "Pole trójkąta ze wzoru P = ½ab sin γ, trójkąt równoboczny, pola trapezu, rombu i równoległoboku, pole koła i wycinka koła, długość łuku.",
                "Darmowe karty pracy z matematyki dla liceum, klasa 2: pola figur – trójkąt z sinusem, trójkąt równoboczny, trapez, romb, koło i wycinek. 100 zadań z odpowiedziami.",
                "P = ½ · a · b · sin γ", "Wycinek koła: (α : 360°) · πr²", sets,
                ["Pole trójkąta można obliczyć z dwóch boków i kąta między nimi: P = ½ab sin γ. Dla kąta rozwartego sin(180° − α) = sin α, np. sin 150° = ½.",
                 "Trójkąt równoboczny o boku a: h = a√3 : 2, P = a²√3 : 4.",
                 "Trapez: P = (a + b)h : 2. Romb: P = d₁d₂ : 2. Równoległobok: P = ah = ab sin α.",
                 "Wycinek koła o kącie α to część koła: P = (α : 360°) · πr², a łuk l = (α : 360°) · 2πr."],
                [("a = 6, b = 8, γ = 30°", ["½ · 6 · 8 · ½"], "12"), ("Trójkąt równoboczny, a = 4", ["16√3 : 4"], "4√3")],
                [["Pole trójkąta to a · b · sin γ", "Brakuje ½: P = ½ab sin γ"], ["Wycinek 90° to ½ koła", "90° to ¼ pełnego kąta, więc ¼ koła"]],
                [("Ile wynosi sin 120°?", "sin 120° = sin 60° = √3/2, bo sin(180° − α) = sin α."),
                 ("Jak policzyć pole wielokąta nieregularnego?", "Podziel go na trójkąty, prostokąty lub trapezy i dodaj ich pola.")])


def units(lv):
    return [przeksztalcenia, funkcja_kwadratowa, rownania_kwadratowe, wielomiany, wymierne, katy_w_okregu, pola_figur]
