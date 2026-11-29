# -*- coding: utf-8 -*-
"""Polska / matematyka, klasy 6–8（II etap edukacyjny）.
Klasa 6: dzielenie ułamków, ułamki zwykłe i dziesiętne, działania na liczbach całkowitych, wyrażenia algebraiczne, równania,
prędkość, droga i czas, graniastosłupy, procenty.
Klasa 7: potęgi, pierwiastki, notacja wykładnicza, procenty, sumy algebraiczne, równania, proporcjonalność, układ współrzędnych.
Klasa 8: twierdzenie Pitagorasa, koło i okrąg, ostrosłupy, symetrie, prawdopodobieństwo, statystyka, procenty w praktyce."""
import math
from fractions import Fraction as F
from pl_common import (num, dec, zl, u, pl, npl, mcq, NB, Kids, wrap, text, line, table, hm, os_liczbowa, slupki, INK, GREEN, FILL, RED, BLUE)
import pl_m1 as M1
import pl_m4 as M4
from pl_m4 import fr, ff, fi, dz, sg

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


cap = M1.cap
unit = M1.unit


def nums(xs):
    return [num(x) for x in xs]


def expr(terms):
    """[(coef, 'x'), (coef, '')] → '3x − 5'"""
    out = []
    for c, v in terms:
        if c == 0:
            continue
        a = abs(c)
        t = ("" if a == 1 and v else num(a)) + v
        if not out:
            out.append(("−" if c < 0 else "") + t)
        else:
            out.append(("− " if c < 0 else "+ ") + t)
    return " ".join(out) if out else "0"


def pct(x):
    return dec(x) + "%"


# ============================================================ KLASA 6
def dzielenie_ulamkow(lv=6):
    def dz1():
        b, d = ri(2, 10), ri(2, 10)
        a, c = ri(1, b - 1), ri(1, d - 1)
        v = F(a, b) / F(c, d)
        return mcq("Oblicz: %s : %s" % (fr(a, b), fr(c, d)), ff(v), [ff(F(a, b) * F(c, d)), ff(F(c, d) / F(a, b)) if F(c, d) / F(a, b) != v else ff(v + 1), ff(F(a, c) if a != c else F(a + 1, c))],
                   "Dzielenie zamieniamy na mnożenie przez odwrotność: %s · %s = <b>%s</b>." % (fr(a, b), fr(d, c), ff(v)))

    def dzn():
        b = ri(2, 10)
        a = ri(1, b - 1)
        n = ri(2, 9)
        v = F(a, b) / n
        if R.random() < 0.5:
            return mcq("Oblicz: %s : %d" % (fr(a, b), n), ff(v), [ff(F(a, b) * n), ff(F(a, n * b + 1)), ff(F(a * n, b)) if F(a * n, b) != F(a, b) * n else ff(v * 2)],
                       "%s · %s = <b>%s</b>." % (fr(a, b), fr(1, n), ff(v)))
        v = F(n) / F(a, b)
        return mcq("Oblicz: %d : %s" % (n, fr(a, b)), ff(v), [ff(F(n) * F(a, b)), ff(F(n * a + 1, b)), ff(v + 1)], "%d · %s = <b>%s</b>." % (n, fr(b, a), ff(v)))

    def odwr():
        b = ri(2, 12)
        a = ri(1, 3 * b)
        if a == b:
            return None
        x = F(a, b)
        return mcq("Jaka jest odwrotność liczby %s?" % ff(x), ff(1 / x), [ff(-x), ff(x), ff(F(b + 1, a))], "Odwrotność %s to %s, bo ich iloczyn to 1: <b>%s</b>." % (fi(x), fi(1 / x), ff(1 / x)))

    def miesz():
        w1, w2 = ri(1, 4), ri(1, 3)
        b, d = ch([2, 3, 4, 5]), ch([2, 3, 4, 5])
        a, c = ri(1, b - 1), ri(1, d - 1)
        x, y = w1 + F(a, b), w2 + F(c, d)
        op = ch(":·")
        v = x / y if op == ":" else x * y
        return mcq("Oblicz: %s %s %s" % (ff(x), op, ff(y)), ff(v), [ff(x * y if op == ":" else x / y), ff(F(w1 * w2) + F(a * c, b * d)) if op == "·" else ff(F(w1, w2) + F(a * d, b * c)), ff(v + F(1, 2))],
                   "Zamieniamy liczby mieszane na ułamki niewłaściwe: %s %s %s = <b>%s</b>." % (fi(x), op, fi(y), ff(v)))

    def kolej():
        b, d = ch([2, 3, 4, 5, 6]), ch([2, 3, 4, 5, 6])
        a, c = ri(1, b - 1), ri(1, d - 1)
        n = ri(2, 6)
        v = F(a, b) + F(c, d) * n
        return mcq("Oblicz: %s + %s · %d" % (fr(a, b), fr(c, d), n), ff(v), [ff((F(a, b) + F(c, d)) * n), ff(v + 1), ff(F(a, b) + F(c, d) + n)],
                   "Najpierw mnożenie: %s · %d = %s, potem dodawanie: <b>%s</b>." % (fr(c, d), n, ff(F(c, d) * n), ff(v)))

    def slowne():
        r = ri(0, 2)
        if r == 0:
            L = ri(2, 9)
            p = ch([2, 4, 5])
            k = p * L
            return mcq("Ile kawałków po %s m można uciąć z wstążki długości %d m?" % (fr(1, p), L), num(k), nums([L, L * (p + 1), k // 2 if k // 2 != L else k + 1]),
                       "%d : %s = %d · %d = <b>%d</b>." % (L, fr(1, p), L, p, k))
        if r == 1:
            n = ri(2, 6)
            q = ch([2, 3, 4])
            return mcq("%d litrów soku rozlewamy do butelek po %s litra. Ile butelek napełnimy?" % (n * 1, fr(1, q)) if n >= 5 else "%d litry soku rozlewamy do butelek po %s litra. Ile butelek napełnimy?" % (n, fr(1, q)),
                       num(n * q), nums([n, n * q + q, n + q]), "%d : %s = <b>%d</b>." % (n, fr(1, q), n * q))
        b = ch([3, 4, 5, 6])
        a = ri(1, b - 1)
        tot = b * ri(3, 7)
        return mcq("%s klasy to %d uczniów. Ilu uczniów jest w klasie?" % (fr(a, b), tot * a // b), num(tot), nums([tot * a // b * a, tot + b, tot * a // b * b // 2 if tot * a // b * b // 2 != tot else tot - 1]),
                   "%d : %s = <b>%d</b>." % (tot * a // b, fr(a, b), tot))

    sets = [("Odwrotność", [(odwr, 20)]), ("Dzielenie ułamków", [(dz1, 20)]), ("Ułamek i liczba naturalna", [(dzn, 20)]), ("Liczby mieszane i kolejność działań", [(miesz, 12), (kolej, 8)]),
            ("Zadania z treścią", [(slowne, 14), (dz1, 6)])]
    return unit("dzielenie-ulamkow", "U", "Dzielenie ułamków zwykłych", "Dzielenie ułamków",
                "Odwrotność liczby, dzielenie ułamków zwykłych i liczb mieszanych, dzielenie ułamka przez liczbę naturalną, kolejność działań na ułamkach.",
                "Darmowe karty pracy z matematyki dla klasy 6: dzielenie ułamków zwykłych – odwrotność, liczby mieszane, kolejność działań. 100 zadań z odpowiedziami.",
                "Dzielić to mnożyć przez odwrotność", "a/b : c/d = a/b · d/c", sets,
                ["Odwrotność ułamka %s to %s. Iloczyn liczby i jej odwrotności to 1." % (fr(2, 3), fr(3, 2)),
                 "Aby podzielić przez ułamek, mnożymy przez jego odwrotność: %s : %s = %s · %s." % (fr(3, 4), fr(2, 5), fr(3, 4), fr(5, 2)),
                 "Liczby mieszane przed dzieleniem zamieniamy na ułamki niewłaściwe."],
                [("%s : %s" % (fr(3, 4), fr(1, 2)), ["%s · %s = %s" % (fr(3, 4), fr(2, 1), fr(6, 4))], "1" + NB + fr(1, 2))],
                [["Odwracam pierwszy ułamek", "Odwracamy dzielnik, czyli drugi ułamek"], ["Dzielę liczniki i mianowniki", "Mnożymy przez odwrotność dzielnika"]],
                [("Dlaczego dzielenie przez 1/2 daje więcej?", "Bo pytamy, ile połówek mieści się w liczbie. W 3 mieści się 6 połówek, więc 3 : 1/2 = 6."),
                 ("Czy liczba 0 ma odwrotność?", "Nie. Żadna liczba pomnożona przez 0 nie daje 1.")])


def zwykle_dziesietne(lv=6):
    def na_dz():
        b = ch([2, 4, 5, 8, 10, 20, 25, 50])
        a = ri(1, 2 * b)
        if a % b == 0:
            return None
        v = F(a, b)
        return mcq("Zamień na ułamek dziesiętny: %s" % fi(v), dz(v), [dz(F(a, b * 10)), dz(v + 1), dec(float(a) + float(b) / 100) if a < 100 else dz(v / 10)],
                   "Rozszerzamy do mianownika 10, 100 lub 1000 albo dzielimy %d : %d = <b>%s</b>." % (a, b, dz(v)))

    def na_zw():
        d = ch([10, 100, 1000])
        a = ri(1, d - 1)
        v = F(a, d)
        return mcq("Zapisz w postaci nieskracalnego ułamka zwykłego: %s" % dz(v), fi(v), [fr(a, d * 10) if F(a, d * 10) != v else fr(a + 1, d), fr(a % 10 or 1, 10) if F(a % 10 or 1, 10) != v else fr(1, 3), fr(v.denominator, v.numerator) if v.numerator != 1 else fr(2, v.denominator)],
                   "%s = %s = <b>%s</b>." % (dz(v), fr(a, d), fi(v)))

    def okres():
        b = ch([3, 6, 7, 9, 11, 12, 15, 18, 22, 27, 30, 33])
        a = ri(1, b - 1)
        if math.gcd(a, b) != 1:
            return None
        s = "%.8f" % (a / float(b))
        ip, fp = s.split(".")
        for L in range(1, 7):
            for st in range(0, 3):
                per = fp[st:st + L]
                if per and fp[st:] [:6] == (per * 6)[:6] and fp[st:st + 2 * L] == per * 2:
                    pre = fp[:st]
                    ans = ip + "," + pre + "(" + per + ")"
                    break
            else:
                continue
            break
        else:
            return None
        w = [ip + "," + per, ip + "," + pre + per + per, ip + ",(" + (pre + per)[::-1] + ")" if (pre + per)[::-1] != pre + per else ip + ",(" + per + "1)"]
        return mcq("Zapisz %s w postaci ułamka dziesiętnego okresowego." % fr(a, b), ans, w, "%d : %d = %s… Powtarza się %s, więc <b>%s</b>." % (a, b, ip + "," + fp[:6], per, ans))

    def porown():
        b = ch([3, 4, 5, 8, 20, 25])
        a = ri(1, b - 1)
        x = F(a, b)
        y = x + ch([F(1, 100), F(-1, 100), F(1, 10), F(-1, 20)])
        if y <= 0:
            return None
        g = fi(x) if x > y else dz(y)
        return mcq("Która liczba jest większa: %s czy %s?" % (fi(x), dz(y)), g, [dz(y) if x > y else fi(x), "są równe", dz(max(x, y) + 1)],
                   "%s = %s, więc większa jest <b>%s</b>." % (fi(x), dz(x) if x.denominator in (2, 4, 5, 8, 10, 20, 25, 50) else "…", g))

    def miesz():
        b = ch([2, 4, 5])
        a = ri(1, b - 1)
        x = F(a, b)
        y = F(ri(1, 99), 100)
        op = ch("+−·")
        if op == "−" and x <= y:
            x, y = y, x
            v = x - y
            return mcq("Oblicz: %s − %s" % (dz(x), fi(y)), dz(v), [dz(x + y), dz(v + F(1, 10)), dz(v + 1)], "Zamieniamy na ułamki dziesiętne: %s − %s = <b>%s</b>." % (dz(x), dz(y), dz(v)))
        v = x + y if op == "+" else x - y if op == "−" else x * y
        if op == "·":
            y = F(ri(2, 9) * 10 + ri(1, 9), 10)
            v = x * y
        return mcq("Oblicz: %s %s %s" % (fi(x), op, dz(y)), dz(v), [dz(v + F(1, 10)), dz(v * 10), dz(x + y if op != "+" else abs(x - y) + F(1, 100))],
                   "%s = %s, więc %s %s %s = <b>%s</b>." % (fi(x), dz(x), dz(x), op, dz(y), dz(v)))

    def ulamek_kwoty():
        b = ch([4, 5, 10, 20])
        a = ri(1, b - 1)
        k = ri(2, 30) * b * 10
        v = F(a, b) * k
        return mcq("Oblicz %s z kwoty %s zł." % (fr(a, b), num(k)), zl(int(v * 100)), [zl(k * 100 // b), zl(int((k - v) * 100)), zl(int(v * 100) + 1000)],
                   "%s : %d · %d = <b>%s</b>." % (num(k), b, a, zl(int(v * 100))))

    sets = [("Na ułamek dziesiętny", [(na_dz, 20)]), ("Na ułamek zwykły", [(na_zw, 20)]), ("Ułamki okresowe", [(okres, 20)]), ("Porównywanie", [(porown, 14), (ulamek_kwoty, 6)]),
            ("Działania na różnych ułamkach", [(miesz, 20)])]
    return unit("ulamki-zwykle-i-dziesietne", "U", "Ułamki zwykłe i dziesiętne", "Ułamki zwykłe i dziesiętne",
                "Zamiana ułamków zwykłych na dziesiętne i odwrotnie, rozwinięcia dziesiętne skończone i nieskończone okresowe, porównywanie, działania na ułamkach zwykłych i dziesiętnych.",
                "Darmowe karty pracy z matematyki dla klasy 6: ułamki zwykłe i dziesiętne – zamiana, ułamki okresowe, porównywanie i działania. 100 zadań z odpowiedziami.",
                "1/4 = 0,25", "Ułamek zwykły to dzielenie licznika przez mianownik", sets,
                ["Ułamek zwykły zamieniamy na dziesiętny, rozszerzając go do mianownika 10, 100 lub 1000 albo dzieląc licznik przez mianownik.",
                 "Niektóre ułamki dają rozwinięcie nieskończone okresowe: 1/3 = 0,333… = 0,(3). Część, która się powtarza, piszemy w nawiasie.",
                 "Gdy w działaniu są oba rodzaje ułamków, zamień wszystkie na jeden rodzaj."],
                [("Zamień %s na ułamek dziesiętny." % fr(3, 8), ["3 : 8 = 0,375"], "0,375"), ("Zapisz 0,45 jako ułamek zwykły.", ["%s, skracamy przez 5" % fr(45, 100)], fr(9, 20))],
                [["1/3 = 0,3", "1/3 = 0,(3), bo trójka powtarza się bez końca"], ["0,5 = 1/5", "0,5 = 5/10 = 1/2"]],
                [("Kiedy ułamek ma skończone rozwinięcie dziesiętne?", "Gdy mianownik nieskracalnego ułamka ma w rozkładzie tylko dwójki i piątki, np. 4, 8, 20, 25."),
                 ("Jak czytać 0,(36)?", "Zero i trzydzieści sześć w okresie, czyli 0,363636…")])


def wyrazenia6(lv=6):
    def wart():
        a, b = ri(2, 9), ri(1, 20)
        x = ri(-5, 10) if lv > 6 else ri(1, 10)
        v = a * x + b
        return mcq("Oblicz wartość wyrażenia %dx + %d dla x = %s." % (a, b, num(x)), num(v), nums([a + x + b, a * (x + b), v + a]),
                   "%d · %s + %d = <b>%s</b>." % (a, sg(x), b, num(v)))

    def zapis():
        rows = [("liczba o 5 większa od x", "x + 5", ["5x", "x − 5", "x : 5"]), ("liczba 3 razy większa od a", "3a", ["a + 3", "a : 3", "a − 3"]),
                ("połowa liczby n", "n : 2", ["2n", "n − 2", "n + 2"]), ("liczba o 7 mniejsza od y", "y − 7", ["7 − y", "7y", "y + 7"]),
                ("suma liczb a i b", "a + b", ["a · b", "a − b", "ab + 1"]), ("iloczyn liczb x i 4", "4x", ["x + 4", "x : 4", "4 − x"]),
                ("kwadrat liczby k", "k²", ["2k", "k + 2", "k : 2"]), ("podwojona suma liczb a i 3", "2(a + 3)", ["2a + 3", "a + 6", "2 + a + 3"]),
                ("różnica liczb x i y", "x − y", ["y − x", "x + y", "xy"]), ("liczba dwa razy mniejsza od t", "t : 2", ["2t", "t − 2", "t + 2"]),
                ("cena 3 zeszytów po z zł", "3z", ["z + 3", "z : 3", "3 + z"]), ("obwód kwadratu o boku a", "4a", ["a²", "a + 4", "2a"])]
        a, g, w = ch(rows)
        return mcq("Jak zapisać wyrażeniem: <b>%s</b>?" % a, g, w, "%s to <b>%s</b>." % (cap(a), g))

    def upr():
        a, b, c = ri(1, 9), ri(1, 9), ri(1, 15)
        if R.random() < 0.5:
            v = expr([(a + b, "x"), (c, "")])
            return mcq("Uprość wyrażenie: %s + %s + %d" % (expr([(a, "x")]), expr([(b, "x")]), c), v, [expr([(a + b + c, "x")]), expr([(a * b, "x"), (c, "")]), expr([(a + b, "x²"), (c, "")])],
                       "Dodajemy wyrazy podobne: %dx + %dx = %dx. Wynik: <b>%s</b>." % (a, b, a + b, v))
        if a == b:
            return None
        v = expr([(a - b, "a"), (c, "")])
        return mcq("Uprość wyrażenie: %s − %s + %d" % (expr([(a, "a")]), expr([(b, "a")]), c), v, [expr([(a + b, "a"), (c, "")]), expr([(a - b + c, "a")]), expr([(b - a, "a"), (c, "")])],
                   "%da − %da = %s. Wynik: <b>%s</b>." % (a, b, expr([(a - b, "a")]), v))

    def nawias():
        a, b, c = ri(2, 9), ri(1, 9), ri(1, 9)
        v = expr([(a * b, "x"), (a * c, "")])
        return mcq("Opuść nawias: %d(%s + %d)" % (a, expr([(b, "x")]), c), v, [expr([(a * b, "x"), (c, "")]), expr([(b, "x"), (a * c, "")]), expr([(a + b, "x"), (a + c, "")])],
                   "Mnożymy każdy wyraz w nawiasie przez %d: <b>%s</b>." % (a, v))

    def obw():
        a = ri(2, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Prostokąt ma boki x i %d. Jakim wyrażeniem zapiszesz jego obwód?" % a, "2x + %d" % (2 * a), ["x + %d" % a, "%dx" % a, "2x + %d" % a], "x + %d + x + %d = <b>2x + %d</b>." % (a, a, 2 * a))
        if r == 1:
            return mcq("Kasia ma x zł, a Kuba o %d zł więcej. Ile złotych mają razem?" % a, "2x + %d" % a, ["x + %d" % a, "2x", "%dx" % (a + 1)], "x + (x + %d) = <b>2x + %d</b>." % (a, a))
        return mcq("Bilet kosztuje b zł. Ile zapłacą %d osoby i jeszcze %d zł za program?" % (a, a + 1) if a < 5 else "Bilet kosztuje b zł. Ile zapłaci %d osób i jeszcze %d zł za program?" % (a, a + 1),
                   "%db + %d" % (a, a + 1), ["b + %d" % (2 * a + 1), "%db" % (2 * a + 1), "%d(b + %d)" % (a, a + 1)], "%d · b + %d = <b>%db + %d</b>." % (a, a + 1, a, a + 1))

    sets = [("Zapisywanie wyrażeń", [(zapis, 10), (obw, 10)]), ("Wartość wyrażenia", [(wart, 20)]), ("Wyrazy podobne", [(upr, 20)]), ("Mnożenie przez nawias", [(nawias, 20)]),
            ("Wyrażenia w zadaniach", [(obw, 8), (wart, 6), (upr, 6)])]
    return unit("wyrazenia-algebraiczne", "A", "Wyrażenia algebraiczne", "Wyrażenia algebraiczne",
                "Zapisywanie wyrażeń algebraicznych na podstawie opisu, obliczanie wartości wyrażeń, porządkowanie wyrażeń: redukcja wyrazów podobnych i mnożenie przez liczbę.",
                "Darmowe karty pracy z matematyki dla klasy 6: wyrażenia algebraiczne – zapisywanie, wartość wyrażenia, wyrazy podobne, nawiasy. 100 zadań z odpowiedziami.",
                "Litera zastępuje liczbę", "Dodajemy tylko wyrazy podobne: 3x + 2x = 5x", sets,
                ["W wyrażeniu algebraicznym litera oznacza liczbę, której jeszcze nie znamy albo która może się zmieniać.",
                 "Wartość wyrażenia obliczamy, wstawiając liczbę w miejsce litery.",
                 "Wyrazy podobne mają tę samą literę. Dodajemy je, dodając liczby przed literą: 3x + 2x = 5x."],
                [("Oblicz 4x − 3 dla x = 5.", ["4 · 5 − 3 = 20 − 3"], "17"), ("Uprość 2a + 7 + 5a.", ["2a + 5a = 7a"], "7a + 7")],
                [["3x + 2 = 5x", "3x i 2 nie są podobne: wyrażenie zostaje 3x + 2"], ["2(x + 3) = 2x + 3", "Mnożymy oba wyrazy: 2x + 6"]],
                [("Po co uczyć się wyrażeń algebraicznych?", "Dzięki nim zapisujemy krótko reguły i wzory, np. obwód kwadratu 4a. To przygotowanie do równań."),
                 ("Czy 3x to to samo co 3 · x?", "Tak. Znak mnożenia między liczbą a literą zwykle pomijamy.")])


def rownania(lv=6):
    def proste():
        a = ri(2, 12)
        x = ri(-10, 20) if lv > 6 else ri(1, 20)
        b = ri(1, 30)
        r = ri(0, 3)
        if r == 0:
            return mcq("Rozwiąż równanie: x + %d = %s" % (b, num(x + b)), "x = %s" % num(x), ["x = %s" % num(v) for v in (x + 2 * b, -x if x else 1, x + 1)], "x = %s − %d = <b>%s</b>." % (num(x + b), b, num(x)))
        if r == 1:
            return mcq("Rozwiąż równanie: %dx = %s" % (a, num(a * x)), "x = %s" % num(x), ["x = %s" % num(v) for v in (a * x - a, x + a, a * x)], "x = %s : %d = <b>%s</b>." % (num(a * x), a, num(x)))
        if r == 2:
            return mcq("Rozwiąż równanie: %dx + %d = %s" % (a, b, num(a * x + b)), "x = %s" % num(x), ["x = %s" % num(v) for v in (x + 1, (a * x + b + b) // a if (a * x + 2 * b) % a == 0 and (a * x + 2 * b) // a != x else x - 1, a * x)],
                       "%dx = %s − %d = %s, więc x = %s : %d = <b>%s</b>." % (a, num(a * x + b), b, num(a * x), num(a * x), a, num(x)))
        return mcq("Rozwiąż równanie: x : %d = %s" % (a, num(x)), "x = %s" % num(a * x), ["x = %s" % num(v) for v in (x, a + x, a * x + a)], "x = %s · %d = <b>%s</b>." % (num(x), a, num(a * x)))

    def dwie():
        a, c = ri(2, 9), ri(1, 8)
        if a == c:
            return None
        x = ri(-8, 12)
        b = ri(-15, 15)
        d = (a - c) * x + b
        return mcq("Rozwiąż równanie: %s = %s" % (expr([(a, "x"), (b, "")]), expr([(c, "x"), (d, "")])), "x = %s" % num(x), ["x = %s" % num(v) for v in (-x if x else 2, x + 1, (d + b) // (a - c) if (d + b) % (a - c) == 0 and (d + b) // (a - c) != x else x - 2)],
                   "Przenosimy: %s = %s, więc x = <b>%s</b>." % (expr([(a - c, "x")]), num(d - b), num(x)))

    def nawias():
        a = ri(2, 6)
        x = ri(-6, 10)
        b = ri(1, 9)
        c = ri(-10, 10)
        rhs = a * (x + b) + c
        return mcq("Rozwiąż równanie: %d(x + %d) %s = %s" % (a, b, ("+ %d" % c) if c >= 0 else "− %d" % -c, num(rhs)), "x = %s" % num(x), ["x = %s" % num(v) for v in (x + b, x - 1, (rhs - c) // a - b + a)],
                   "%dx + %d %s = %s, %dx = %s, x = <b>%s</b>." % (a, a * b, ("+ %d" % c) if c >= 0 else "− %d" % -c, num(rhs), a, num(a * x), num(x)))

    def sprawdz():
        a, b = ri(2, 9), ri(1, 20)
        x = ri(1, 10)
        cands = [x, x + 1, x - 1, x + 2]
        R.shuffle(cands)
        return mcq("Która liczba jest rozwiązaniem równania %dx − %d = %s?" % (a, b, num(a * x - b)), num(x), nums([c for c in cands if c != x]), "Sprawdzamy: %d · %d − %d = %s. Rozwiązaniem jest <b>%d</b>." % (a, x, b, num(a * x - b), x))

    def zad():
        r = ri(0, 3)
        if r == 0:
            x = ri(5, 40)
            d = ri(2, 15)
            return mcq("Suma dwóch liczb wynosi %d. Jedna jest o %d większa od drugiej. Jaka jest mniejsza liczba?" % (2 * x + d, d), num(x), nums([x + d, (2 * x + d) // 2 if (2 * x + d) // 2 != x else x + 1, 2 * x]),
                       "x + (x + %d) = %d, 2x = %d, x = <b>%d</b>." % (d, 2 * x + d, 2 * x, x))
        if r == 1:
            x = ri(3, 20)
            k = ri(2, 4)
            return mcq("Ola ma %d razy więcej naklejek niż Kuba. Razem mają %d naklejek. Ile naklejek ma Kuba?" % (k, (k + 1) * x), num(x), nums([k * x, (k + 1) * x // k if (k + 1) * x % k == 0 and (k + 1) * x // k != x else x + 2, x + 1]),
                       "x + %dx = %d, %dx = %d, x = <b>%d</b>." % (k, (k + 1) * x, k + 1, (k + 1) * x, x))
        if r == 2:
            x = ri(2, 15)
            p = ri(3, 12)
            c = ri(2, 6)
            return mcq("Za %d zeszyty i długopis za %d zł zapłacono %d zł. Ile kosztuje jeden zeszyt?" % (c, p, c * x + p) if c < 5 else "Za %d zeszytów i długopis za %d zł zapłacono %d zł. Ile kosztuje jeden zeszyt?" % (c, p, c * x + p),
                       zl(100 * x), [zl(100 * v) for v in ((c * x + p) // c if (c * x + p) % c == 0 and (c * x + p) // c != x else x + 1, x + p, c * x)], "%dx + %d = %d, %dx = %d, x = <b>%d zł</b>." % (c, p, c * x + p, c, c * x, x))
        x = ri(3, 30)
        y = ri(2, 20)
        return mcq("Mama jest teraz %d razy starsza od syna. Za %d lat będzie od niego o %d lat starsza. Ile lat ma teraz syn?" % (3, y, 2 * x) if False else
                   "Obwód prostokąta wynosi %d cm. Jeden bok ma %d cm. Ile ma drugi bok?" % (2 * (x + y), y), "%d cm" % x, ["%d cm" % v for v in (2 * x + y - y, x + y, 2 * (x + y) - y)],
                   "2x + 2 · %d = %d, 2x = %d, x = <b>%d cm</b>." % (y, 2 * (x + y), 2 * x, x))

    if lv == 6:
        sets = [("Równania z dodawaniem i odejmowaniem", [(proste, 20)]), ("Sprawdzanie rozwiązania", [(sprawdz, 20)]), ("Równania dwukrokowe", [(proste, 20)]),
                ("Równania i nawiasy", [(nawias, 10), (proste, 10)]), ("Zadania z treścią", [(zad, 20)])]
        std = "Rozwiązywanie prostych równań pierwszego stopnia z jedną niewiadomą, sprawdzanie rozwiązania, układanie równań do zadań tekstowych."
    else:
        sets = [("Proste równania", [(proste, 20)]), ("Niewiadoma po obu stronach", [(dwie, 20)]), ("Równania z nawiasami", [(nawias, 20)]),
                ("Sprawdzanie rozwiązania", [(sprawdz, 10), (dwie, 10)]), ("Zadania z treścią", [(zad, 20)])]
        std = "Rozwiązywanie równań pierwszego stopnia z jedną niewiadomą, także z niewiadomą po obu stronach i z nawiasami; zadania tekstowe prowadzące do równań."
    return unit("rownania", "A", "Równania pierwszego stopnia", "Równania", std,
                "Darmowe karty pracy z matematyki dla klasy %d: równania z jedną niewiadomą – rozwiązywanie, sprawdzanie i zadania z treścią. 100 zadań z odpowiedziami." % lv,
                "Co robisz z jednej strony, rób z drugiej", "Na końcu sprawdź rozwiązanie", sets,
                ["Równanie jest jak waga w równowadze. Możemy dodać, odjąć, pomnożyć lub podzielić obie strony przez tę samą liczbę (różną od zera).",
                 "Wyrazy z niewiadomą przenosimy na jedną stronę, a liczby na drugą. Przenosząc wyraz, zmieniamy jego znak.",
                 "Rozwiązanie sprawdzamy, wstawiając je do równania."],
                [("3x + 5 = 20", ["3x = 20 − 5 = 15", "x = 15 : 3"], "x = 5"), ("5x − 4 = 2x + 8", ["5x − 2x = 8 + 4", "3x = 12"], "x = 4")],
                [["x + 7 = 12, więc x = 19", "Odejmujemy 7: x = 5"], ["Przenoszę wyraz bez zmiany znaku", "−4 po przeniesieniu na drugą stronę to +4"]],
                [("Jak ułożyć równanie do zadania?", "Oznacz literą to, czego szukasz. Zapisz zależności z treści jako wyrażenia i połącz je znakiem równości."),
                 ("Czy równanie może nie mieć rozwiązania?", "Tak, np. x + 1 = x. Takie równania nazywamy sprzecznymi.")])


def predkosc(lv=6):
    def v():
        t = ri(2, 6)
        vv = ri(4, 18) * 5
        s = vv * t
        return mcq("Samochód przejechał %d km w %d godziny. Z jaką średnią prędkością jechał?" % (s, t) if t < 5 else "Samochód przejechał %d km w %d godzin. Z jaką średnią prędkością jechał?" % (s, t),
                   "%d km/h" % vv, ["%d km/h" % x for x in (s * t, s - t, vv + 10)], "v = s : t = %d : %d = <b>%d km/h</b>." % (s, t, vv))

    def s():
        t = ri(2, 5)
        vv = ri(3, 20) * 5
        return mcq("Rowerzysta jedzie z prędkością %d km/h. Jaką drogę pokona w %d godziny?" % (vv, t) if t < 5 else "Rowerzysta jedzie z prędkością %d km/h. Jaką drogę pokona w %d godzin?" % (vv, t),
                   "%d km" % (vv * t), ["%d km" % x for x in (vv + t, vv * t + vv, vv * (t - 1))], "s = v · t = %d · %d = <b>%d km</b>." % (vv, t, vv * t))

    def t():
        vv = ch([4, 5, 6, 10, 12, 15, 20, 40, 50, 60, 80, 90])
        k = ri(2, 6)
        s_ = vv * k
        return mcq("Ile godzin potrzeba, by pokonać %d km z prędkością %d km/h?" % (s_, vv), "%d godz." % k, ["%d godz." % x for x in (k + 1, s_ - vv, k * 2)], "t = s : v = %d : %d = <b>%d godz.</b>" % (s_, vv, k))

    def minuty():
        vv = ch([30, 60, 90, 120, 6, 12])
        m = ch([10, 15, 20, 30, 40, 45])
        s_ = F(vv * m, 60)
        if s_.denominator != 1:
            return None
        return mcq("Pociąg jedzie z prędkością %d km/h. Ile kilometrów przejedzie w %d minut?" % (vv, m), "%d km" % s_, ["%d km" % x for x in (vv * m, vv + m, s_ * 2)],
                   "%d min = %s godz. %d · %s = <b>%d km</b>." % (m, fr(m // math.gcd(m, 60), 60 // math.gcd(m, 60)), vv, fr(m // math.gcd(m, 60), 60 // math.gcd(m, 60)), s_))

    def jedn():
        k = ch([18, 36, 54, 72, 90, 108])
        if R.random() < 0.5:
            return mcq("Zamień prędkość %d km/h na m/s." % k, "%d m/s" % (k * 5 // 18), ["%d m/s" % x for x in (k * 18 // 5, k // 10, k * 5 // 18 + 5)],
                       "1 km/h = 1000 m : 3600 s. %d · 1000 : 3600 = <b>%d m/s</b>." % (k, k * 5 // 18))
        m = ri(2, 9) * 100
        return mcq("Piechur przechodzi %d m w ciągu minuty. Ile to kilometrów na godzinę?" % m, "%s km/h" % dec(m * 60 / 1000.0), ["%s km/h" % dec(m / 1000.0), "%s km/h" % dec(m * 60 / 100.0), "%s km/h" % dec(m * 60 / 1000.0 + 1)],
                   "W godzinę: %d · 60 = %s m = <b>%s km/h</b>." % (m, num(m * 60), dec(m * 60 / 1000.0)))

    def czas_jazdy():
        h1, m1 = ri(6, 14), ch([0, 10, 15, 20, 30, 40, 45])
        vv = ch([60, 80, 90, 100, 120])
        k = ri(1, 4)
        s_ = vv * k
        t2 = h1 * 60 + m1 + k * 60
        return mcq("Autokar wyjeżdża o %s i jedzie %d km ze średnią prędkością %d km/h. O której dojedzie?" % (hm(h1, m1), s_, vv), hm(t2 // 60, t2 % 60), [hm(t2 // 60 + 1, t2 % 60), hm(h1 + s_ // 100, m1), hm(t2 // 60 - 1, t2 % 60)],
                   "t = %d : %d = %d godz. %s + %d godz. = <b>%s</b>." % (s_, vv, k, hm(h1, m1), k, hm(t2 // 60, t2 % 60)))

    sets = [("Prędkość", [(v, 20)]), ("Droga", [(s, 20)]), ("Czas", [(t, 14), (czas_jazdy, 6)]), ("Minuty i jednostki", [(minuty, 10), (jedn, 10)]),
            ("Zadania z treścią", [(czas_jazdy, 8), (v, 4), (s, 4), (t, 4)])]
    return unit("predkosc-droga-i-czas", "M", "Prędkość, droga i czas", "Prędkość, droga i czas",
                "Obliczanie prędkości, drogi i czasu w ruchu jednostajnym, zamiana jednostek prędkości (km/h, m/s), obliczenia zegarowe w zadaniach o podróży.",
                "Darmowe karty pracy z matematyki dla klasy 6: prędkość, droga i czas – wzory s = v · t, zamiana km/h na m/s, zadania o podróży. 100 zadań z odpowiedziami.",
                "s = v · t", "v = s : t, t = s : v", sets,
                ["Droga to prędkość razy czas: s = v · t. Z tego wzoru wyznaczamy prędkość v = s : t i czas t = s : v.",
                 "Jednostki muszą do siebie pasować: kilometry z godzinami (km/h) albo metry z sekundami (m/s).",
                 "1 km/h to 1000 m na 3600 s. Aby zamienić km/h na m/s, dzielimy przez 3,6."],
                [("240 km w 3 godz. Prędkość?", ["v = 240 : 3"], "80 km/h"), ("90 km/h przez 20 minut", ["20 min = 1/3 godz.", "90 · 1/3 = 30"], "30 km")],
                [["Mnożę km/h przez minuty", "Najpierw zamień minuty na godziny"], ["v = s · t", "v = s : t"]],
                [("Co to jest średnia prędkość?", "To prędkość, z jaką trzeba by jechać cały czas równo, by pokonać tę samą drogę w tym samym czasie."),
                 ("Ile to 36 km/h w m/s?", "36 : 3,6 = 10 m/s.")])


def graniastoslupy(lv=6):
    def bud():
        n = ri(3, 10)
        name = {3: "trójkątny", 4: "czworokątny", 5: "pięciokątny", 6: "sześciokątny", 7: "siedmiokątny", 8: "ośmiokątny", 9: "dziewięciokątny", 10: "dziesięciokątny"}[n]
        r = ri(0, 2)
        if r == 0:
            return mcq("Ile krawędzi ma graniastosłup %s?" % name, str(3 * n), [str(x) for x in (2 * n, n + 2, 4 * n)], "Graniastosłup o podstawie n-kąta ma 3n krawędzi: 3 · %d = <b>%d</b>." % (n, 3 * n))
        if r == 1:
            return mcq("Ile ścian ma graniastosłup %s?" % name, str(n + 2), [str(x) for x in (n, 2 * n, n + 1)], "%d ścian bocznych i 2 podstawy: <b>%d</b>." % (n, n + 2))
        return mcq("Ile wierzchołków ma graniastosłup %s?" % name, str(2 * n), [str(x) for x in (n, 3 * n, n + 2)], "Po %d wierzchołków w każdej podstawie: <b>%d</b>." % (n, 2 * n))

    def obj():
        a, h = ri(2, 10), ri(3, 15)
        r = ri(0, 1)
        if r == 0:
            b = ri(2, 10)
            if a * b % 2:
                b += 1
            pp = a * b // 2
            return mcq("Podstawą graniastosłupa jest trójkąt prostokątny o przyprostokątnych %d cm i %d cm. Wysokość graniastosłupa to %d cm. Oblicz objętość." % (a, b, h), "%d cm³" % (pp * h),
                       ["%d cm³" % x for x in (a * b * h, pp + h, pp * h + h)], "V = Pp · H = %d · %d : 2 · %d = <b>%d cm³</b>." % (a, b, h, pp * h))
        return mcq("Graniastosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz objętość." % (a, h), "%d cm³" % (a * a * h), ["%d cm³" % x for x in (4 * a * h, a * h, 2 * a * a + 4 * a * h)],
                   "V = a² · H = %d · %d · %d = <b>%d cm³</b>." % (a, a, h, a * a * h))

    def pole():
        a, h = ri(2, 10), ri(3, 12)
        v = 2 * a * a + 4 * a * h
        return mcq("Graniastosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz pole powierzchni całkowitej." % (a, h), "%d cm²" % v,
                   ["%d cm²" % x for x in (a * a * h, 4 * a * h, a * a + 4 * a * h)], "Pc = 2 · %d² + 4 · %d · %d = %d + %d = <b>%d cm²</b>." % (a, a, h, 2 * a * a, 4 * a * h, v))

    def boczne():
        a, b, c, h = ri(3, 9), ri(3, 9), ri(3, 9), ri(4, 12)
        if a + b <= c or a + c <= b or b + c <= a:
            return None
        v = (a + b + c) * h
        return mcq("Graniastosłup trójkątny ma krawędzie podstawy %d cm, %d cm i %d cm oraz wysokość %d cm. Oblicz pole powierzchni bocznej." % (a, b, c, h), "%d cm²" % v,
                   ["%d cm²" % x for x in (a * b * c, (a + b + c) + h, v * 2)], "Pb = obwód podstawy · H = %d · %d = <b>%d cm²</b>." % (a + b + c, h, v))

    def litry():
        a, b, h = ri(2, 10) * 10, ri(2, 8) * 10, ri(2, 8) * 10
        v = a * b * h
        return mcq("Basen dla lalek ma kształt prostopadłościanu %d cm × %d cm × %d cm. Ile to litrów?" % (a, b, h), "%s l" % num(v // 1000), ["%s l" % num(x) for x in (v // 100, v // 10, v // 1000 + 10)],
                   "%s cm³ : 1000 = <b>%s l</b>." % (num(v), num(v // 1000)))

    def jedn():
        k = ri(2, 9)
        rows = [("Ile litrów ma %d m³?" % k, "%s l" % num(1000 * k), ["%s l" % num(x) for x in (100 * k, 10 * k, k)]),
                ("Ile cm³ ma %d l?" % k, "%s cm³" % num(1000 * k), ["%s cm³" % num(x) for x in (100 * k, 10 * k, k)]),
                ("Ile ml ma %d cm³?" % k, "%d ml" % k, ["%d ml" % x for x in (10 * k, 100 * k, 1000 * k)]),
                ("Ile cm³ ma %d dm³?" % k, "%s cm³" % num(1000 * k), ["%s cm³" % num(x) for x in (100 * k, 10 * k, 10000 * k)])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "1 m³ = 1000 dm³ = 1000 l, 1 l = 1000 cm³ = 1000 ml. Odpowiedź: <b>%s</b>." % a)

    sets = [("Budowa graniastosłupów", [(bud, 20)]), ("Pole powierzchni", [(pole, 12), (boczne, 8)]), ("Objętość", [(obj, 20)]), ("Jednostki objętości", [(jedn, 8), (litry, 12)]),
            ("Wszystko razem", [(bud, 2), (pole, 6), (obj, 6), (boczne, 6)])]
    return unit("graniastoslupy", "G", "Graniastosłupy proste", "Graniastosłupy",
                "Rozpoznawanie graniastosłupów prostych, liczba krawędzi, ścian i wierzchołków, pole powierzchni bocznej i całkowitej, objętość, jednostki objętości.",
                "Darmowe karty pracy z matematyki dla klasy %d: graniastosłupy – budowa, pole powierzchni i objętość. 100 zadań z odpowiedziami." % lv,
                "V = Pp · H", "Pole boczne = obwód podstawy · H", sets,
                ["Graniastosłup prosty ma dwie przystające podstawy i ściany boczne, które są prostokątami.",
                 "Objętość graniastosłupa to pole podstawy razy wysokość: V = Pp · H.",
                 "Pole powierzchni całkowitej to dwa pola podstawy i pole powierzchni bocznej."],
                [("Graniastosłup prawidłowy czworokątny: a = 3 cm, H = 10 cm", ["V = 3 · 3 · 10 = 90 cm³", "Pc = 2 · 9 + 4 · 30 = 138 cm²"], "90 cm³ i 138 cm²")],
                [["V = obwód podstawy · H", "V = pole podstawy · H"], ["Graniastosłup trójkątny ma 6 krawędzi", "Ma 3 · 3 = 9 krawędzi"]],
                [("Co oznacza graniastosłup prawidłowy?", "Graniastosłup prosty, którego podstawą jest wielokąt foremny, np. kwadrat albo trójkąt równoboczny."),
                 ("Ile litrów mieści 1 m³?", "1000 litrów.")])


def procenty(lv=6):
    def zam():
        p = ch([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 18, 20, 24, 25, 30, 35, 40, 45, 50, 55, 60, 64, 70, 75, 80, 85, 90, 95, 100, 110, 120, 125, 150, 200])
        x = F(p, 100)
        r = ri(0, 1)
        if r == 0:
            return mcq("Zapisz %d%% w postaci ułamka dziesiętnego." % p, dz(x), [dz(x * 10), dz(x / 10), dz(F(p, 10))] if p % 10 else [dz(x * 10), dz(x / 10), dz(x + 1)],
                       "%d%% = %d/100 = <b>%s</b>." % (p, p, dz(x)))
        return mcq("Zapisz %d%% w postaci nieskracalnego ułamka zwykłego." % p, fi(x), [fr(p, 10) if F(p, 10) != x else fr(1, 2), fr(1, p) if p > 1 else fr(1, 10), fr(x.numerator, x.denominator * 10)],
                   "%d%% = %s = <b>%s</b>." % (p, fr(p, 100), fi(x)))

    def na_proc():
        r = ri(0, 1)
        if r == 0:
            b = ch([2, 4, 5, 10, 20, 25, 50])
            a = ri(1, b - 1)
            p = F(a, b) * 100
            return mcq("Zapisz %s w procentach." % fr(a, b), pct(p), [pct(p / 10), pct(F(a * 10, b)), pct(p + 10)], "%s = %s = <b>%s</b>." % (fr(a, b), fr(int(p), 100), pct(p)))
        x = F(ri(1, 150), 100)
        return mcq("Zapisz %s w procentach." % dz(x), pct(x * 100), [pct(x * 10), pct(x * 1000), pct(x)], "Mnożymy przez 100%%: <b>%s</b>." % pct(x * 100))

    def zliczby():
        p = ch([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80])
        n = ri(2, 40) * 20
        v = F(p * n, 100)
        if v.denominator != 1:
            return None
        return mcq("Oblicz %d%% liczby %s." % (p, num(n)), num(int(v)), nums([p * n, n - int(v), int(v) * 10 if int(v) * 10 != n else int(v) + 5]), "%d%% z %s = %s · %s = <b>%s</b>." % (p, num(n), dz(F(p, 100)), num(n), num(int(v))))

    def jaki():
        n = ri(2, 20) * 10
        b = ch([2, 4, 5, 10, 20, 25])
        a = ri(1, b - 1)
        part = F(a, b) * n
        if part.denominator != 1:
            return None
        return mcq("Jakim procentem liczby %d jest liczba %d?" % (n, part), pct(F(a, b) * 100), [pct(F(part)), pct(F(n, part) * 10 if part else 1), pct(100 - F(a, b) * 100)],
                   "%d : %d = %s = <b>%s</b>." % (part, n, dz(F(a, b)), pct(F(a, b) * 100)))

    def liczba():
        p = ch([10, 20, 25, 40, 50, 75])
        n = ri(2, 30) * 20
        part = p * n // 100
        return mcq("%d%% pewnej liczby to %d. Jaka to liczba?" % (p, part), num(n), nums([part * p // 10 if part * p // 10 != n else n + 10, part + p, n // 2]),
                   "%d : %s = <b>%s</b>." % (part, dz(F(p, 100)), num(n)))

    def obnizka():
        p = ch([10, 15, 20, 25, 30, 40, 50])
        c = ri(4, 40) * 20
        new = c * (100 - p) // 100
        if R.random() < 0.5:
            return mcq("Kurtka kosztowała %d zł. Cenę obniżono o %d%%. Ile kosztuje teraz?" % (c, p), zl(new * 100), [zl((c - p) * 100), zl(c * p // 100 * 100), zl((c + c * p // 100) * 100)],
                       "Obniżka: %d%% z %d = %d zł. %d − %d = <b>%d zł</b>." % (p, c, c * p // 100, c, c * p // 100, new))
        nw = c * (100 + p) // 100
        return mcq("Bilet kosztował %d zł. Cena wzrosła o %d%%. Ile kosztuje teraz?" % (c, p), zl(nw * 100), [zl((c + p) * 100), zl(c * p // 100 * 100), zl(new * 100)],
                   "Podwyżka: %d%% z %d = %d zł. %d + %d = <b>%d zł</b>." % (p, c, c * p // 100, c, c * p // 100, nw))

    def oile():
        c = ri(4, 40) * 10
        p = ch([10, 20, 25, 50, 5, 40])
        d = c * p // 100
        if R.random() < 0.5:
            return mcq("Cena spadła z %d zł do %d zł. O ile procent ją obniżono?" % (c, c - d), "o %d%%" % p, ["o %d%%" % x for x in (d, 100 - p, p * 2)], "Obniżka %d zł to %d : %d = %s = <b>%d%%</b>." % (d, d, c, dz(F(p, 100)), p))
        return mcq("Liczba uczniów wzrosła z %d do %d. O ile procent?" % (c, c + d), "o %d%%" % p, ["o %d%%" % x for x in (d, 100 + p, p * 2)], "Wzrost o %d, %d : %d = <b>%d%%</b>." % (d, d, c, p))

    def diag():
        a = ri(10, 50)
        b = ri(10, 90 - a)
        c = 100 - a - b
        return mcq("W ankiecie %d%% uczniów wybrało piłkę nożną, %d%% siatkówkę, a pozostali koszykówkę. Jaki procent wybrał koszykówkę?" % (a, b), "%d%%" % c, ["%d%%" % x for x in (a + b, 100 - a, abs(a - b) if abs(a - b) != c else c + 5)],
                   "100%% − %d%% − %d%% = <b>%d%%</b>." % (a, b, c))

    if lv == 6:
        sets = [("Procent jako ułamek", [(zam, 20)]), ("Ułamek jako procent", [(na_proc, 20)]), ("Procent liczby", [(zliczby, 20)]), ("Diagramy procentowe", [(diag, 14), (zam, 6)]),
                ("Zakupy i rabaty", [(obnizka, 20)])]
        std = "Zamiana procentów na ułamki i ułamków na procenty, obliczanie procentu danej liczby, odczytywanie danych procentowych z diagramów, proste obniżki i podwyżki cen."
        title = "Procenty"
    else:
        sets = [("Procent liczby", [(zliczby, 20)]), ("Jakim procentem jest…", [(jaki, 20)]), ("Liczba z jej procentu", [(liczba, 20)]), ("Obniżki i podwyżki", [(obnizka, 20)]),
                ("O ile procent?", [(oile, 20)])]
        std = "Obliczanie procentu danej liczby, liczby na podstawie jej procentu i tego, jakim procentem jednej liczby jest druga; obniżki, podwyżki i zmiany procentowe."
        title = "Procenty w zadaniach"
    return unit("procenty", "U", title, "Procenty", std,
                "Darmowe karty pracy z matematyki dla klasy %d: procenty – %s. 100 zadań z odpowiedziami." % (lv, "zamiana na ułamki, procent liczby, rabaty" if lv == 6 else "procent liczby, liczba z procentu, obniżki i podwyżki"),
                "1% to jedna setna", "25% = 1/4, 50% = 1/2, 75% = 3/4", sets,
                ["Procent to setna część: 1% = 1/100 = 0,01. Całość to 100%.",
                 "Aby obliczyć procent liczby, zamieniamy procent na ułamek i mnożymy: 20% z 80 = 0,2 · 80 = 16.",
                 "Przy obniżce o p% nowa cena to (100 − p)% starej ceny, a przy podwyżce (100 + p)%."],
                [("15% z 60", ["0,15 · 60 = 9"], "9"), ("Cena 120 zł obniżona o 25%", ["25% z 120 = 30", "120 − 30 = 90"], "90 zł")],
                [["25% = 0,025", "25% = 25/100 = 0,25"], ["Po obniżce o 20% i podwyżce o 20% cena wraca", "Nie: 100 → 80 → 96"]],
                [("Gdzie spotykamy procenty?", "W rabatach w sklepach, w odsetkach w banku, w wynikach ankiet, na etykietach (np. 3,2% tłuszczu) i w podatku VAT."),
                 ("Jak szybko obliczyć 10%?", "Wystarczy przesunąć przecinek o jedno miejsce w lewo: 10% z 350 to 35.")])


# ============================================================ KLASA 7
SUP = str.maketrans("0123456789−", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def potegi(lv=7):
    def wart():
        a = ch([-3, -2, 2, 3, 4, 5, 10, F(1, 2), F(2, 3), F(-1, 2), F(1, 3)])
        n = ri(2, 4) if abs(a) < 6 else 3
        v = F(a) ** n
        base = ff(a) if F(a).denominator == 1 and a >= 0 else "(" + ff(a) + ")"
        return mcq("Oblicz: %s<sup>%d</sup>" % (base, n), ff(v), [ff(F(a) * n), ff(-v), ff(F(a) ** (n + 1)) if F(a) ** (n + 1) != v else ff(v + 1)],
                   "%s = <b>%s</b>." % (" · ".join([base] * n), ff(v)))

    def mnoz():
        a = ch([2, 3, 5, 7, 10, "x", "a"])
        m, n = ri(2, 9), ri(2, 9)
        b = str(a)
        if R.random() < 0.5:
            return mcq("Zapisz w postaci jednej potęgi: %s<sup>%d</sup> · %s<sup>%d</sup>" % (b, m, b, n), "%s<sup>%d</sup>" % (b, m + n),
                       ["%s<sup>%d</sup>" % (b, m * n), "%s<sup>%d</sup>" % (b, abs(m - n) or 1) if abs(m - n) != m + n else "%s<sup>%d</sup>" % (b, m + n + 1), ("%d<sup>%d</sup>" % (int(a) ** 2, m + n)) if isinstance(a, int) and a < 10 else "2%s<sup>%d</sup>" % (b, m + n)],
                       "Przy mnożeniu potęg o tej samej podstawie dodajemy wykładniki: %d + %d = <b>%d</b>." % (m, n, m + n))
        if m == n:
            return None
        m, n = max(m, n), min(m, n)
        return mcq("Zapisz w postaci jednej potęgi: %s<sup>%d</sup> : %s<sup>%d</sup>" % (b, m, b, n), "%s<sup>%d</sup>" % (b, m - n), ["%s<sup>%d</sup>" % (b, x) for x in (m + n, m * n if m * n != m - n else m + 1)] + ["1"],
                   "Przy dzieleniu odejmujemy wykładniki: %d − %d = <b>%d</b>." % (m, n, m - n))

    def potpot():
        a = ch([2, 3, 5, "x", "a", "y"])
        m, n = ri(2, 5), ri(2, 5)
        b = str(a)
        return mcq("Zapisz w postaci jednej potęgi: (%s<sup>%d</sup>)<sup>%d</sup>" % (b, m, n), "%s<sup>%d</sup>" % (b, m * n), ["%s<sup>%d</sup>" % (b, x) for x in (m + n if m + n != m * n else m * n + 1, m ** n if m ** n != m * n else m * n + 2, m * n - 1)],
                   "Potęgę potęgi zapisujemy, mnożąc wykładniki: %d · %d = <b>%d</b>." % (m, n, m * n))

    def iloczyn():
        a, b = R.sample([2, 3, 4, 5], 2)
        n = ri(2, 4)
        v = (a * b) ** n
        return mcq("Oblicz: %d<sup>%d</sup> · %d<sup>%d</sup>" % (a, n, b, n), num(v), nums([(a * b) * n, a ** n + b ** n, (a + b) ** n]),
                   "%d<sup>%d</sup> · %d<sup>%d</sup> = (%d · %d)<sup>%d</sup> = %d<sup>%d</sup> = <b>%s</b>." % (a, n, b, n, a, b, n, a * b, n, num(v)))

    def zero():
        a = ch([7, 15, 100, 2, "x", 3])
        r = ri(0, 2)
        if r == 0:
            return mcq("Ile wynosi %s<sup>0</sup> (dla %s ≠ 0)?" % (a, a) if isinstance(a, str) else "Ile wynosi %s<sup>0</sup>?" % a, "1", ["0", str(a), "nie istnieje"], "Każda liczba różna od zera podniesiona do potęgi 0 daje <b>1</b>.")
        if r == 1:
            n = ri(2, 6)
            return mcq("Ile wynosi (−1)<sup>%d</sup>?" % n, "1" if n % 2 == 0 else "−1", ["−1" if n % 2 == 0 else "1", "0", str(-n)], "Parzysta potęga liczby ujemnej jest dodatnia, nieparzysta – ujemna: <b>%s</b>." % ("1" if n % 2 == 0 else "−1"))
        n = ri(1, 6)
        return mcq("Ile wynosi 10<sup>%d</sup>?" % n, num(10 ** n), nums([10 * n, 10 ** (n + 1), 10 ** (n - 1) if n > 1 else 11]), "10<sup>%d</sup> to jedynka i %d zer: <b>%s</b>." % (n, n, num(10 ** n)))

    def porown():
        pairs = [((2, 10), (10, 3)), ((3, 4), (4, 3)), ((2, 6), (6, 2)), ((5, 3), (3, 5)), ((2, 8), (4, 4)), ((10, 2), (2, 7)), ((3, 3), (5, 2)), ((2, 5), (5, 2))]
        (a, m), (b, n) = ch(pairs)
        x, y = a ** m, b ** n
        if x == y:
            return mcq("Porównaj: %d<sup>%d</sup> i %d<sup>%d</sup>." % (a, m, b, n), "są równe", ["pierwsza jest większa", "druga jest większa", "nie da się porównać"],
                       "%d<sup>%d</sup> = %s i %d<sup>%d</sup> = %s, więc <b>są równe</b>." % (a, m, num(x), b, n, num(y)))
        g = "pierwsza jest większa" if x > y else "druga jest większa"
        return mcq("Porównaj: %d<sup>%d</sup> i %d<sup>%d</sup>." % (a, m, b, n), g, ["druga jest większa" if x > y else "pierwsza jest większa", "są równe", "nie da się porównać"],
                   "%d<sup>%d</sup> = %s, a %d<sup>%d</sup> = %s. Odpowiedź: <b>%s</b>." % (a, m, num(x), b, n, num(y), g))

    sets = [("Obliczanie potęg", [(wart, 14), (zero, 6)]), ("Mnożenie i dzielenie potęg", [(mnoz, 20)]), ("Potęga potęgi", [(potpot, 20)]), ("Potęga iloczynu", [(iloczyn, 16), (porown, 4)]),
            ("Wszystko razem", [(wart, 5), (mnoz, 5), (potpot, 5), (zero, 5)])]
    return unit("potegi", "L", "Potęgi o wykładnikach naturalnych", "Potęgi",
                "Obliczanie potęg liczb wymiernych o wykładnikach naturalnych, mnożenie i dzielenie potęg o tych samych podstawach, potęga potęgi, potęga iloczynu i ilorazu.",
                "Darmowe karty pracy z matematyki dla klasy 7: potęgi – obliczanie, mnożenie i dzielenie potęg, potęga potęgi. 100 zadań z odpowiedziami.",
                "aᵐ · aⁿ = aᵐ⁺ⁿ", "(aᵐ)ⁿ = aᵐ·ⁿ, a⁰ = 1", sets,
                ["Potęga to skrócony zapis mnożenia: 2<sup>5</sup> = 2 · 2 · 2 · 2 · 2 = 32.",
                 "Mnożąc potęgi o tej samej podstawie, dodajemy wykładniki. Dzieląc – odejmujemy. Potęgę potęgi zapisujemy, mnożąc wykładniki.",
                 "Każda liczba różna od zera do potęgi zerowej to 1."],
                [("3<sup>4</sup> · 3<sup>2</sup>", ["4 + 2 = 6"], "3<sup>6</sup>"), ("(−2)<sup>3</sup>", ["(−2) · (−2) · (−2)"], "−8")],
                [["2<sup>3</sup> = 6", "2<sup>3</sup> = 2 · 2 · 2 = 8"], ["a<sup>2</sup> · a<sup>3</sup> = a<sup>6</sup>", "Wykładniki dodajemy: a<sup>5</sup>"]],
                [("Czy −2<sup>2</sup> to to samo co (−2)<sup>2</sup>?", "Nie. −2<sup>2</sup> = −4, a (−2)<sup>2</sup> = 4. Nawias mówi, co podnosimy do potęgi."),
                 ("Gdzie przydają się potęgi?", "W zapisie bardzo dużych i bardzo małych liczb, w polu (cm²) i objętości (cm³), w informatyce (2<sup>10</sup> = 1024).")])


def pierwiastki(lv=7):
    def kw():
        a = ri(1, 30)
        return mcq("Oblicz: √%d" % (a * a), num(a), nums([a * a // 2 if a * a // 2 != a else a + 1, a + 1, 2 * a if 2 * a != a else 3]), "√%d = %d, bo %d² = %d. Odpowiedź: <b>%d</b>." % (a * a, a, a, a * a, a))

    def sz():
        if R.random() < 0.35:
            p, q = ch([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 10), (3, 10)])
            return mcq("Oblicz: ∛(%s)" % fr(p ** 3, q ** 3), fr(p, q), [fr(p ** 3, q), fr(p, q ** 3), fr(p * 3, q * 3) if False else fr(q, p)], "%s · %s · %s = %s. Odpowiedź: <b>%s</b>." % (fr(p, q), fr(p, q), fr(p, q), fr(p ** 3, q ** 3), fr(p, q)))
        a = ri(1, 10)
        neg = R.random() < 0.3
        x = -a if neg else a
        return mcq("Oblicz: ∛%s" % num(x ** 3), num(x), nums([-x, x * 3 if x * 3 != x else 2, x + 1 if x + 1 else 2]), "∛%s = %s, bo (%s)³ = %s. Odpowiedź: <b>%s</b>." % (num(x ** 3), num(x), num(x), num(x ** 3), num(x)))

    def szac():
        n = ri(2, 150)
        r = math.isqrt(n)
        if r * r == n:
            return None
        return mcq("Między którymi kolejnymi liczbami naturalnymi leży √%d?" % n, "%d i %d" % (r, r + 1), ["%d i %d" % (x, x + 1) for x in (r + 1, r - 1 if r > 1 else r + 2, n // 2)],
                   "%d² = %d &lt; %d &lt; %d = %d², więc √%d leży między <b>%d i %d</b>." % (r, r * r, n, (r + 1) ** 2, r + 1, n, r, r + 1))

    def wylacz():
        k = ch([2, 3, 5, 6, 7])
        a = ri(2, 6)
        n = a * a * k
        return mcq("Wyłącz czynnik przed znak pierwiastka: √%d" % n, "%d√%d" % (a, k), ["%d√%d" % (k, a) if k != a else "%d√%d" % (a + 1, k), "%d√%d" % (a * a, k), "%d√%d" % (a, k * a)],
                   "√%d = √(%d · %d) = %d√%d. Odpowiedź: <b>%d√%d</b>." % (n, a * a, k, a, k, a, k))

    def dzial():
        a, b = ri(2, 9), ri(2, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Oblicz: √%d · √%d" % (a * a, b * b), num(a * b), nums([a + b, a * a * b * b, a * b + 1]), "%d · %d = <b>%d</b>." % (a, b, a * b))
        if r == 1:
            k = ch([2, 3, 5])
            return mcq("Oblicz: %d√%d + %d√%d" % (a, k, b, k), "%d√%d" % (a + b, k), ["%d√%d" % (a + b, 2 * k), "%d√%d" % (a * b, k), "%d" % ((a + b) * k)], "Dodajemy jak wyrazy podobne: <b>%d√%d</b>." % (a + b, k))
        return mcq("Oblicz: √(%d · %d)" % (a * a, b), "%d√%d" % (a, b) if math.isqrt(b) ** 2 != b else num(a * math.isqrt(b)), ["%d√%d" % (b, a) if a != b else "%d√%d" % (a + 1, b), "%d√%d" % (a * a, b), "%d" % (a * b)],
                   "√%d · √%d = %d√%d." % (a * a, b, a, b))

    def kwadrat():
        a = ri(2, 15)
        P = a * a
        if R.random() < 0.5:
            return mcq("Kwadrat ma pole %d cm². Ile ma bok?" % P, "%d cm" % a, ["%d cm" % x for x in (P // 2 if P // 2 != a else a + 1, P // 4 if P // 4 != a and P % 4 == 0 else a + 2, 2 * a)], "a = √%d = <b>%d cm</b>." % (P, a))
        V = a ** 3
        return mcq("Sześcian ma objętość %s cm³. Ile ma krawędź?" % num(V), "%d cm" % a, ["%d cm" % x for x in (V // 3 if V // 3 != a else a + 1, a * a, a + 1)], "a = ∛%s = <b>%d cm</b>." % (num(V), a))

    sets = [("Pierwiastki kwadratowe", [(kw, 20)]), ("Pierwiastki sześcienne", [(sz, 20)]), ("Szacowanie pierwiastków", [(szac, 20)]), ("Wyłączanie czynnika i działania", [(wylacz, 10), (dzial, 10)]),
            ("Zadania z polem i objętością", [(kwadrat, 20)])]
    return unit("pierwiastki", "L", "Pierwiastki kwadratowe i sześcienne", "Pierwiastki",
                "Obliczanie pierwiastków kwadratowych i sześciennych, szacowanie pierwiastków, wyłączanie czynnika przed znak pierwiastka, mnożenie i dodawanie pierwiastków.",
                "Darmowe karty pracy z matematyki dla klasy 7: pierwiastki kwadratowe i sześcienne – obliczanie, szacowanie, działania. 100 zadań z odpowiedziami.",
                "√49 = 7, bo 7² = 49", "∛8 = 2, bo 2³ = 8", sets,
                ["Pierwiastek kwadratowy z liczby a to nieujemna liczba, która podniesiona do kwadratu daje a: √49 = 7.",
                 "Pierwiastek sześcienny z a to liczba, która podniesiona do sześcianu daje a: ∛(−27) = −3.",
                 "Pierwiastki szacujemy kwadratami sąsiednich liczb: 36 &lt; 40 &lt; 49, więc 6 &lt; √40 &lt; 7."],
                [("√72", ["72 = 36 · 2", "√36 · √2 = 6√2"], "6√2"), ("∛125", ["5 · 5 · 5 = 125"], "5")],
                [["√16 = 8", "√16 = 4, bo 4 · 4 = 16"], ["√9 + √16 = √25", "√9 + √16 = 3 + 4 = 7"]],
                [("Czy istnieje pierwiastek kwadratowy z liczby ujemnej?", "W szkole podstawowej nie. Żadna liczba podniesiona do kwadratu nie daje wyniku ujemnego. Pierwiastek sześcienny z liczby ujemnej istnieje."),
                 ("Po co szacować pierwiastki?", "Aby szybko sprawdzić, czy wynik z kalkulatora ma sens, np. przy obliczaniu boku kwadratu.")])


def notacja(lv=7):
    def duza():
        m = ri(11, 99) / 10.0
        k = ri(4, 12)
        n = int(round(m * 10 ** k))
        return mcq("Zapisz w notacji wykładniczej: %s" % num(n), "%s · 10<sup>%d</sup>" % (dec(m), k), ["%s · 10<sup>%d</sup>" % (dec(m), x) for x in (k + 1, k - 1)] + ["%s · 10<sup>%d</sup>" % (dec(m * 10), k - 1)],
                   "Przecinek przesuwamy o %d miejsc w lewo: <b>%s · 10<sup>%d</sup></b>." % (k, dec(m), k))

    def mala():
        m = ri(11, 99) / 10.0
        k = ri(2, 8)
        s = "0," + "0" * (k - 1) + str(int(m * 10))
        return mcq("Zapisz w notacji wykładniczej: %s" % s, "%s · 10<sup>−%d</sup>" % (dec(m), k), ["%s · 10<sup>−%d</sup>" % (dec(m), x) for x in (k + 1, k - 1 if k > 1 else k + 2)] + ["%s · 10<sup>%d</sup>" % (dec(m), k)],
                   "Przecinek przesuwamy o %d miejsc w prawo, więc wykładnik jest ujemny: <b>%s · 10<sup>−%d</sup></b>." % (k, dec(m), k))

    def odczyt():
        m = ri(11, 99) / 10.0
        k = ri(3, 8)
        n = int(round(m * 10 ** k))
        return mcq("Zapisz bez potęgi: %s · 10<sup>%d</sup>" % (dec(m), k), num(n), nums([n // 10, n * 10, int(round(m * 10 ** (k - 2)))]), "Przesuwamy przecinek o %d miejsc w prawo: <b>%s</b>." % (k, num(n)))

    def porown():
        a, b = ri(11, 99) / 10.0, ri(11, 99) / 10.0
        k, l = ri(3, 9), ri(3, 9)
        x, y = a * 10 ** k, b * 10 ** l
        if abs(x - y) < 1e-6:
            return None
        A, B = "%s · 10<sup>%d</sup>" % (dec(a), k), "%s · 10<sup>%d</sup>" % (dec(b), l)
        return mcq("Która liczba jest większa: %s czy %s?" % (A, B), A if x > y else B, [B if x > y else A, "są równe", "nie da się porównać"],
                   "Najpierw porównujemy wykładniki, a gdy są równe – liczby przed potęgą. Większa jest <b>%s</b>." % (A if x > y else B))

    def iloczyn():
        a, b = ri(1, 4), ri(1, 2)
        k, l = ri(2, 6), ri(2, 6)
        v = a * b
        return mcq("Oblicz: (%d · 10<sup>%d</sup>) · (%d · 10<sup>%d</sup>)" % (a, k, b, l), "%d · 10<sup>%d</sup>" % (v, k + l), ["%d · 10<sup>%d</sup>" % (v, k * l), "%d · 10<sup>%d</sup>" % (a + b, k + l), "%d · 10<sup>%d</sup>" % (v, k + l + 1)],
                   "Mnożymy liczby: %d · %d = %d i dodajemy wykładniki: %d + %d = %d. Wynik: <b>%d · 10<sup>%d</sup></b>." % (a, b, v, k, l, k + l, v, k + l))

    def kontekst():
        rows = [("Odległość Ziemi od Słońca to około 150 000 000 km. Zapisz ją w notacji wykładniczej.", "1,5 · 10<sup>8</sup> km", ["1,5 · 10<sup>7</sup> km", "15 · 10<sup>8</sup> km", "1,5 · 10<sup>9</sup> km"]),
                ("Średnica atomu to około 0,0000000001 m. Zapisz ją w notacji wykładniczej.", "1 · 10<sup>−10</sup> m", ["1 · 10<sup>−9</sup> m", "1 · 10<sup>10</sup> m", "1 · 10<sup>−11</sup> m"]),
                ("Polska ma około 37 500 000 mieszkańców. Zapisz tę liczbę w notacji wykładniczej.", "3,75 · 10<sup>7</sup>", ["3,75 · 10<sup>6</sup>", "37,5 · 10<sup>7</sup>", "3,75 · 10<sup>8</sup>"]),
                ("Masa ziarenka piasku to około 0,000002 kg. Zapisz ją w notacji wykładniczej.", "2 · 10<sup>−6</sup> kg", ["2 · 10<sup>−5</sup> kg", "2 · 10<sup>6</sup> kg", "2 · 10<sup>−7</sup> kg"]),
                ("Światło w ciągu sekundy pokonuje około 300 000 km. Zapisz to w notacji wykładniczej.", "3 · 10<sup>5</sup> km", ["3 · 10<sup>6</sup> km", "30 · 10<sup>5</sup> km", "3 · 10<sup>4</sup> km"]),
                ("Grubość kartki to około 0,0001 m. Zapisz ją w notacji wykładniczej.", "1 · 10<sup>−4</sup> m", ["1 · 10<sup>−3</sup> m", "1 · 10<sup>4</sup> m", "1 · 10<sup>−5</sup> m"]),
                ("Wisła ma około 1 047 000 m długości. Zapisz to w notacji wykładniczej.", "1,047 · 10<sup>6</sup> m", ["1,047 · 10<sup>5</sup> m", "10,47 · 10<sup>6</sup> m", "1,047 · 10<sup>7</sup> m"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Liczba przed potęgą musi być od 1 do 10. Odpowiedź: <b>%s</b>." % a)

    sets = [("Duże liczby", [(duza, 20)]), ("Małe liczby", [(mala, 20)]), ("Zapis bez potęgi", [(odczyt, 20)]), ("Porównywanie i mnożenie", [(porown, 10), (iloczyn, 10)]),
            ("Liczby z nauki", [(kontekst, 5), (duza, 8), (mala, 7)])]
    return unit("notacja-wykladnicza", "L", "Notacja wykładnicza", "Notacja wykładnicza",
                "Zapisywanie bardzo dużych i bardzo małych liczb w notacji wykładniczej, zamiana na zapis zwykły, porównywanie i mnożenie liczb w notacji wykładniczej.",
                "Darmowe karty pracy z matematyki dla klasy 7: notacja wykładnicza – duże i małe liczby, porównywanie, mnożenie. 100 zadań z odpowiedziami.",
                "a · 10ⁿ, gdzie 1 ≤ a < 10", "Małe liczby mają ujemny wykładnik", sets,
                ["Notacja wykładnicza to zapis a · 10<sup>n</sup>, w którym 1 ≤ a &lt; 10. Na przykład 45 000 = 4,5 · 10<sup>4</sup>.",
                 "Dla liczb mniejszych od 1 wykładnik jest ujemny: 0,003 = 3 · 10<sup>−3</sup>.",
                 "Wykładnik mówi, o ile miejsc przesuwamy przecinek."],
                [("Zapisz 72 000 000.", ["Przecinek o 7 miejsc w lewo"], "7,2 · 10<sup>7</sup>"), ("Zapisz 0,00045.", ["Przecinek o 4 miejsca w prawo"], "4,5 · 10<sup>−4</sup>")],
                [["45 000 = 45 · 10<sup>3</sup>", "Liczba przed potęgą musi być mniejsza od 10: 4,5 · 10<sup>4</sup>"], ["0,003 = 3 · 10<sup>3</sup>", "Małe liczby mają ujemny wykładnik: 3 · 10<sup>−3</sup>"]],
                [("Kto używa notacji wykładniczej?", "Astronomowie, fizycy, chemicy i biolodzy – wszędzie tam, gdzie liczby mają bardzo dużo zer."),
                 ("Jak zapisać 1 milion?", "1 000 000 = 1 · 10<sup>6</sup>.")])


def sumy_algebraiczne(lv=7):
    def red():
        a, b, c, d = ri(-9, 9), ri(-9, 9), ri(-9, 9), ri(-9, 9)
        if 0 in (a, b) or a + c == 0:
            return None
        q = expr([(a, "x"), (b, "y"), (c, "x"), (d, "")])
        v = expr([(a + c, "x"), (b, "y"), (d, "")])
        return mcq("Zredukuj wyrazy podobne: %s" % q, v, [expr([(a + c + b, "x"), (d, "")]), expr([(a - c, "x"), (b, "y"), (d, "")]) if a - c != a + c else expr([(a + c, "x"), (-b, "y"), (d, "")]), expr([(a + c, "x"), (b + d, "y")])],
                   "Dodajemy osobno wyrazy z x: %s. Wynik: <b>%s</b>." % (expr([(a + c, "x")]), v))

    def nawias_minus():
        a, b, c, d = ri(1, 9), ri(1, 9), ri(1, 9), ri(1, 9)
        v = expr([(a - c, "x"), (b - d, "")])
        return mcq("Uprość: (%s) − (%s)" % (expr([(a, "x"), (b, "")]), expr([(c, "x"), (d, "")])), v, [expr([(a - c, "x"), (b + d, "")]), expr([(a + c, "x"), (b + d, "")]), expr([(a - c, "x"), (d - b, "")]) if b != d else expr([(a - c + 1, "x")])],
                   "Minus przed nawiasem zmienia znaki wszystkich wyrazów w drugim nawiasie. Wynik: <b>%s</b>." % v)

    def jednomian():
        a, b = ri(-6, 6), ri(-6, 6)
        c, d = ri(1, 5), ri(-9, 9)
        if 0 in (a, d):
            return None
        v = expr([(a * c, "x²"), (a * d, "x")])
        return mcq("Pomnóż: %s(%s)" % (expr([(a, "x")]), expr([(c, "x"), (d, "")])), v, [expr([(a * c, "x"), (a * d, "")]), expr([(a * c, "x²"), (d, "")]), expr([(a * c, "x²"), (a * d, "x²")])],
                   "Mnożymy każdy wyraz: %s · %s = %s i %s · %s = %s. Wynik: <b>%s</b>." % (expr([(a, "x")]), expr([(c, "x")]), expr([(a * c, "x²")]), expr([(a, "x")]), num(d), expr([(a * d, "x")]), v))

    def dwie_sumy():
        a, b, c, d = ri(1, 6), ri(-6, 6), ri(1, 6), ri(-6, 6)
        if 0 in (b, d):
            return None
        mid = a * d + b * c
        v = expr([(a * c, "x²"), (mid, "x"), (b * d, "")])
        return mcq("Pomnóż: (%s)(%s)" % (expr([(a, "x"), (b, "")]), expr([(c, "x"), (d, "")])), v, [expr([(a * c, "x²"), (b * d, "")]), expr([(a * c, "x²"), (mid + 1, "x"), (b * d, "")]), expr([(a + c, "x"), (b + d, "")])],
                   "Każdy wyraz pierwszej sumy mnożymy przez każdy wyraz drugiej i redukujemy: <b>%s</b>." % v)

    def wart():
        a, b, c = ri(-5, 5), ri(-9, 9), ri(-9, 9)
        x = ri(-4, 4)
        if a == 0:
            return None
        v = a * x * x + b * x + c
        return mcq("Oblicz wartość wyrażenia %s dla x = %s." % (expr([(a, "x²"), (b, "x"), (c, "")]), num(x)), num(v), nums([a * 2 * x + b * x + c, -v if v else 1, v + a]),
                   "%s · %s² %s = <b>%s</b>." % (num(a), sg(x), ("+ %s · %s + %s" % (sg(b), sg(x), sg(c))), num(v)))

    def zad():
        a = ri(2, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Prostokąt ma boki x i x + %d. Jakim wyrażeniem zapiszesz jego pole?" % a, "x² + %dx" % a, ["2x + %d" % a, "x² + %d" % a, "4x + %d" % (2 * a)], "x · (x + %d) = <b>x² + %dx</b>." % (a, a))
        if r == 1:
            return mcq("Prostokąt ma boki x i x + %d. Jakim wyrażeniem zapiszesz jego obwód?" % a, "4x + %d" % (2 * a), ["2x + %d" % a, "x² + %dx" % a, "4x + %d" % a], "2x + 2(x + %d) = <b>4x + %d</b>." % (a, 2 * a))
        return mcq("Trzy kolejne liczby naturalne to n, n + 1 i n + 2. Jaka jest ich suma?", "3n + 3", ["3n", "n + 3", "3n + 2"], "n + n + 1 + n + 2 = <b>3n + 3</b>.") if a == 2 else \
            mcq("Kuba ma x zł, Ola %d razy więcej, a Ania o %d zł mniej niż Ola. Ile mają razem?" % (a, a), "%dx − %d" % (2 * a + 1, a), ["%dx − %d" % (a + 2, a), "%dx" % (2 * a + 1), "%dx + %d" % (2 * a + 1, a)],
                "x + %dx + (%dx − %d) = <b>%dx − %d</b>." % (a, a, a, 2 * a + 1, a))

    sets = [("Redukcja wyrazów podobnych", [(red, 20)]), ("Dodawanie i odejmowanie sum", [(nawias_minus, 20)]), ("Mnożenie jednomianu przez sumę", [(jednomian, 20)]),
            ("Mnożenie sum algebraicznych", [(dwie_sumy, 20)]), ("Wartość wyrażenia i zadania", [(wart, 12), (zad, 8)])]
    return unit("wyrazenia-algebraiczne", "A", "Sumy algebraiczne", "Sumy algebraiczne",
                "Redukcja wyrazów podobnych, dodawanie i odejmowanie sum algebraicznych, mnożenie jednomianu przez sumę i sumy przez sumę, obliczanie wartości wyrażeń.",
                "Darmowe karty pracy z matematyki dla klasy 7: sumy algebraiczne – wyrazy podobne, opuszczanie nawiasów, mnożenie sum. 100 zadań z odpowiedziami.",
                "Minus przed nawiasem zmienia znaki", "(a + b)(c + d) = ac + ad + bc + bd", sets,
                ["Wyrazy podobne różnią się tylko liczbą przed literami: 3x i −5x są podobne, 3x i 3x² nie są.",
                 "Gdy przed nawiasem stoi minus, opuszczając nawias zmieniamy znaki wszystkich wyrazów w nawiasie.",
                 "Mnożąc sumy, mnożymy każdy wyraz pierwszej sumy przez każdy wyraz drugiej, a potem redukujemy wyrazy podobne."],
                [("(2x + 3)(x − 4)", ["2x · x + 2x · (−4) + 3 · x + 3 · (−4)", "2x² − 8x + 3x − 12"], "2x² − 5x − 12")],
                [["−(x − 3) = −x − 3", "−(x − 3) = −x + 3"], ["x · x = 2x", "x · x = x²"]],
                [("Po co redukować wyrazy podobne?", "Aby wyrażenie było krótsze i łatwiej było obliczyć jego wartość albo rozwiązać równanie."),
                 ("Czy 2x · 3x = 6x?", "Nie. 2x · 3x = 6x², bo x · x = x².")])


def proporcjonalnosc(lv=7):
    def prosta():
        a = ri(2, 8)
        p = ri(2, 15)
        b = ri(2, 12)
        if a == b:
            return None
        return mcq("%s %s %d zł. Ile %s %s?" % (npl(a, "kilogram jabłek", "kilogramy jabłek", "kilogramów jabłek"), "kosztują" if pl(a, 1, 2, 5) == 2 else "kosztuje", a * p,
                                                 "kosztują" if pl(b, 1, 2, 5) == 2 else "kosztuje", npl(b, "kilogram", "kilogramy", "kilogramów")),
                   zl(100 * b * p), [zl(100 * x) for x in (a * p + b, b * p + p, a * p * b)], "1 kg kosztuje %d : %d = %d zł, więc %d kg kosztuje <b>%d zł</b>." % (a * p, a, p, b, b * p))

    def odwrotna():
        a = ri(2, 6)
        d = ri(2, 12)
        b = ch([x for x in range(2, 13) if (a * d) % x == 0 and x != a and a * d // x >= 2])
        v = a * d // b
        return mcq("%d robotników wykonuje pracę w %d dni. W ile dni wykona ją %d robotników, pracując tak samo?" % (a, d, b), "w %d dni" % v if v != 1 else "w 1 dzień",
                   ["w %d dni" % x for x in (d * b // a if d * b % a == 0 and d * b // a != v else v + 2, d + a - b if d + a - b > 0 and d + a - b != v else v + 1, d)], "Proporcjonalność odwrotna: %d · %d = %d, %d : %d = <b>%d</b>." % (a, d, a * d, a * d, b, v))

    def jaka():
        r = ri(0, 1)
        rows_p = [("liczba kupionych biletów i cena za wszystkie bilety", "prosta"), ("czas jazdy i przebyta droga przy stałej prędkości", "prosta"),
                  ("liczba kilogramów mąki i cena zakupu", "prosta"), ("bok kwadratu i jego obwód", "prosta"), ("liczba stron wydrukowanych w czasie i czas druku", "prosta")]
        rows_o = [("liczba pracowników i czas wykonania pracy", "odwrotna"), ("prędkość i czas przejazdu tej samej trasy", "odwrotna"),
                  ("liczba osób dzielących pizzę i wielkość kawałka", "odwrotna"), ("liczba kranów napełniających basen i czas napełniania", "odwrotna"),
                  ("długość boku prostokąta o stałym polu i długość drugiego boku", "odwrotna")]
        rows_n = [("wiek dziecka i jego wzrost", "żadna z nich"), ("bok kwadratu i jego pole", "żadna z nich"), ("numer dnia miesiąca i temperatura", "żadna z nich")]
        q, a = ch(rows_p + rows_o + rows_n)
        lab = {"prosta": "proporcjonalność prosta", "odwrotna": "proporcjonalność odwrotna", "żadna z nich": "żadna z nich"}
        return mcq("Jaka zależność łączy wielkości: %s?" % q, lab[a], [v for k, v in lab.items() if k != a] + ["zawsze stała suma"],
                   "Odpowiedź: <b>%s</b>." % lab[a])

    def proporcja():
        a, b = ri(2, 9), ri(2, 9)
        k = ri(2, 6)
        c = a * k
        x = b * k
        return mcq("Rozwiąż proporcję: %d : %d = %d : x" % (a, b, c), "x = %d" % x, ["x = %d" % v for v in (c * a // b if c * a % b == 0 and c * a // b != x else x + 1, a + b + c, c - a + b if c - a + b != x else x + 2)],
                   "Iloczyn wyrazów skrajnych równa się iloczynowi środkowych: %d · x = %d · %d, x = <b>%d</b>." % (a, b, c, x))

    def przepis():
        n1 = ch([2, 4, 6])
        n2 = ch([x for x in (3, 5, 8, 9, 10, 12) if x != n1])
        m = ri(1, 6) * n1 * 50
        v = F(m * n2, n1)
        if v.denominator != 1:
            return None
        return mcq("Przepis na ciasto dla %d osób wymaga %d g mąki. Ile mąki potrzeba dla %d osób?" % (n1, m, n2), "%s g" % num(int(v)), ["%s g" % num(x) for x in (m + n2 - n1, m * n2, int(v) + 50)],
                   "%d : %d · %d = <b>%s g</b>." % (m, n1, n2, num(int(v))))

    def podzial():
        a, b = ri(1, 5), ri(1, 5)
        if a == b:
            return None
        k = ri(5, 40)
        tot = (a + b) * k
        return mcq("Podziel %d zł między dwie osoby w stosunku %d : %d. Ile dostanie osoba z mniejszą częścią?" % (tot, a, b), zl(100 * min(a, b) * k), [zl(100 * x) for x in (max(a, b) * k, tot // 2, min(a, b) * tot // max(a, b) if min(a, b) * tot % max(a, b) == 0 and min(a, b) * tot // max(a, b) != min(a, b) * k else min(a, b) * k + 10)],
                   "%d części po %d zł. Mniejsza część: %d · %d = <b>%d zł</b>." % (a + b, k, min(a, b), k, min(a, b) * k))

    sets = [("Proporcjonalność prosta", [(prosta, 14), (przepis, 6)]), ("Proporcjonalność odwrotna", [(odwrotna, 20)]), ("Rozpoznawanie zależności", [(jaka, 10), (prosta, 10)]),
            ("Proporcje", [(proporcja, 20)]), ("Podział w danym stosunku", [(podzial, 14), (przepis, 6)])]
    return unit("proporcjonalnosc", "A", "Proporcjonalność prosta i odwrotna", "Proporcjonalność",
                "Rozpoznawanie wielkości wprost i odwrotnie proporcjonalnych, rozwiązywanie proporcji, podział wielkości w danym stosunku, zastosowania w zadaniach.",
                "Darmowe karty pracy z matematyki dla klasy 7: proporcjonalność prosta i odwrotna, proporcje i podział w stosunku. 100 zadań z odpowiedziami.",
                "Stały iloraz lub stały iloczyn", "2 razy więcej biletów – 2 razy wyższa cena", sets,
                ["Wielkości są wprost proporcjonalne, gdy ich iloraz jest stały: dwa razy więcej towaru kosztuje dwa razy więcej.",
                 "Wielkości są odwrotnie proporcjonalne, gdy ich iloczyn jest stały: dwa razy więcej robotników pracuje dwa razy krócej.",
                 "W proporcji a : b = c : d iloczyn wyrazów skrajnych równa się iloczynowi wyrazów środkowych: a · d = b · c."],
                [("3 kg kosztują 12 zł. Ile kosztuje 7 kg?", ["1 kg: 12 : 3 = 4 zł", "7 · 4 = 28"], "28 zł"), ("4 krany napełniają basen w 6 h. A 3 krany?", ["4 · 6 = 24", "24 : 3 = 8"], "8 h")],
                [["Więcej robotników – dłużej", "Więcej robotników – krócej: to proporcjonalność odwrotna"], ["Bok i pole kwadratu są proporcjonalne", "Pole rośnie szybciej niż bok, to nie jest proporcjonalność"]],
                [("Jak sprawdzić, czy wielkości są proporcjonalne?", "Podziel odpowiadające sobie wartości. Jeśli iloraz zawsze jest taki sam, to proporcjonalność prosta. Jeśli stały jest iloczyn – odwrotna."),
                 ("Gdzie spotykamy proporcje?", "W przepisach kulinarnych, w skali mapy, w przeliczaniu walut i w zadaniach o pracy i czasie.")])


def uklad(lv=7):
    def pic(points):
        s = []
        U, O = 18, 120
        for i in range(-6, 7):
            s.append(line(O + i * U, O - 6 * U, O + i * U, O + 6 * U, "#e2e2e2", 1))
            s.append(line(O - 6 * U, O + i * U, O + 6 * U, O + i * U, "#e2e2e2", 1))
        s.append(line(O - 6 * U - 4, O, O + 6 * U + 8, O, INK, 1.8))
        s.append(line(O, O + 6 * U + 4, O, O - 6 * U - 8, INK, 1.8))
        s.append(text(O + 6 * U + 4, O - 6, "x", 12, col=INK))
        s.append(text(O + 10, O - 6 * U - 2, "y", 12, col=INK))
        for i in (-5, 5):
            s.append(text(O + i * U, O + 16, num(i), 10, weight=400))
            s.append(text(O - 12, O - i * U + 4, num(i), 10, weight=400))
        s.append(text(O - 8, O + 14, "0", 10, weight=400))
        for (x, y, lab) in points:
            s.append("<circle cx='%d' cy='%d' r='4.5' fill='%s'/>" % (O + x * U, O - y * U, RED))
            s.append(text(O + x * U + 10, O - y * U - 7, lab, 13, col=RED))
        return wrap(2 * O, 2 * O, "".join(s), "układ współrzędnych", lg=True)

    def odczyt():
        x, y = ri(-6, 6), ri(-6, 6)
        if 0 in (x, y):
            return None
        return mcq("Jakie współrzędne ma punkt A?" + pic([(x, y, "A")]), "A(%s, %s)" % (num(x), num(y)), ["A(%s, %s)" % (num(y), num(x)) if x != y else "A(%s, %s)" % (num(-x), num(y)), "A(%s, %s)" % (num(-x), num(-y)), "A(%s, %s)" % (num(x), num(-y))],
                   "Najpierw odczytujemy x (poziomo), potem y (pionowo): <b>A(%s, %s)</b>." % (num(x), num(y)))

    def cwiartka():
        x, y = ri(-9, 9), ri(-9, 9)
        if 0 in (x, y):
            return None
        q = "I" if x > 0 and y > 0 else "II" if x < 0 < y else "III" if x < 0 and y < 0 else "IV"
        return mcq("W której ćwiartce układu współrzędnych leży punkt (%s, %s)?" % (num(x), num(y)), "w %s" % q, ["w %s" % c for c in ("I", "II", "III", "IV") if c != q],
                   "x jest %s, y jest %s, więc punkt leży w <b>%s</b> ćwiartce." % ("dodatni" if x > 0 else "ujemny", "dodatni" if y > 0 else "ujemny", q))

    def srodek():
        x1, y1, x2, y2 = ri(-8, 8), ri(-8, 8), ri(-8, 8), ri(-8, 8)
        if (x1 + x2) % 2 or (y1 + y2) % 2 or (x1, y1) == (x2, y2):
            return None
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        return mcq("Jakie współrzędne ma środek odcinka AB, gdy A(%s, %s) i B(%s, %s)?" % (num(x1), num(y1), num(x2), num(y2)), "(%s, %s)" % (num(mx), num(my)),
                   ["(%s, %s)" % (num(x1 + x2), num(y1 + y2)), "(%s, %s)" % (num((x2 - x1) // 2), num((y2 - y1) // 2)) if ((x2 - x1) // 2, (y2 - y1) // 2) != (mx, my) else "(%s, %s)" % (num(mx + 1), num(my)), "(%s, %s)" % (num(my), num(mx)) if mx != my else "(%s, %s)" % (num(mx), num(my + 1))],
                   "Średnie współrzędnych: ((%s) : 2, (%s) : 2) = <b>(%s, %s)</b>." % ("%s + %s" % (num(x1), sg(x2)), "%s + %s" % (num(y1), sg(y2)), num(mx), num(my)))

    def odl():
        x, y = ri(-8, 8), ri(-8, 8)
        d = ri(2, 8)
        if R.random() < 0.5:
            return mcq("Punkty A(%s, %s) i B(%s, %s) leżą na prostej poziomej. Jaka jest długość odcinka AB?" % (num(x), num(y), num(x + d), num(y)), num(d), nums([abs(2 * x + d) if abs(2 * x + d) != d else d + 1, d + 1, 2 * d]),
                       "Odejmujemy pierwsze współrzędne: %s − %s = <b>%d</b>." % (num(x + d), sg(x), d))
        return mcq("Punkty A(%s, %s) i B(%s, %s) leżą na prostej pionowej. Jaka jest długość odcinka AB?" % (num(x), num(y), num(x), num(y - d)), num(d), nums([abs(2 * y - d) if abs(2 * y - d) != d else d + 1, d + 2, 2 * d]),
                   "Odejmujemy drugie współrzędne: %s − %s = <b>%d</b>." % (num(y), sg(y - d), d))

    def pole_pr():
        x1, y1 = ri(-6, 0), ri(-6, 0)
        a, b = ri(2, 6), ri(2, 6)
        return mcq("Prostokąt ma wierzchołki A(%s, %s), B(%s, %s), C(%s, %s) i D(%s, %s). Oblicz jego pole." % (num(x1), num(y1), num(x1 + a), num(y1), num(x1 + a), num(y1 + b), num(x1), num(y1 + b)),
                   num(a * b), nums([2 * (a + b) if 2 * (a + b) != a * b else a + b, a + b, a * b + a]), "Boki mają %d i %d, pole: %d · %d = <b>%d</b>." % (a, b, a, b, a * b))

    def symetr():
        x, y = ri(-8, 8), ri(-8, 8)
        if 0 in (x, y):
            return None
        r = ri(0, 2)
        os_ = ["osi x", "osi y", "początku układu"][r]
        nx, ny = (x, -y) if r == 0 else (-x, y) if r == 1 else (-x, -y)
        return mcq("Punkt P(%s, %s) odbijamy symetrycznie względem %s. Jakie współrzędne ma jego obraz?" % (num(x), num(y), os_), "(%s, %s)" % (num(nx), num(ny)),
                   ["(%s, %s)" % (num(a), num(b)) for a, b in ((x, -y), (-x, y), (-x, -y), (y, x)) if (a, b) != (nx, ny)][:3], "Względem %s zmieniamy znak %s: <b>(%s, %s)</b>." % (os_, ["drugiej współrzędnej", "pierwszej współrzędnej", "obu współrzędnych"][r], num(nx), num(ny)))

    sets = [("Odczytywanie współrzędnych", [(odczyt, 20)]), ("Ćwiartki układu", [(cwiartka, 20)]), ("Długości odcinków", [(odl, 14), (pole_pr, 6)]), ("Środek odcinka", [(srodek, 20)]),
            ("Symetrie w układzie", [(symetr, 20)])]
    return unit("uklad-wspolrzednych", "G", "Układ współrzędnych", "Układ współrzędnych",
                "Odczytywanie i zaznaczanie punktów w układzie współrzędnych, ćwiartki, długości odcinków równoległych do osi, środek odcinka, symetria względem osi i początku układu.",
                "Darmowe karty pracy z matematyki dla klasy %d: układ współrzędnych – punkty, ćwiartki, odcinki, środek odcinka, symetrie. 100 zadań z odpowiedziami." % lv,
                "Najpierw x, potem y", "Środek odcinka to średnie współrzędnych", sets,
                ["Punkt w układzie współrzędnych opisują dwie liczby: (x, y). Pierwsza mówi, jak daleko w prawo lub w lewo, druga – w górę lub w dół.",
                 "Środek odcinka AB ma współrzędne ((x₁ + x₂) : 2, (y₁ + y₂) : 2).",
                 "Odbicie względem osi x zmienia znak drugiej współrzędnej, względem osi y – pierwszej."],
                [("Środek odcinka A(2, −4), B(6, 2)", ["(2 + 6) : 2 = 4", "(−4 + 2) : 2 = −1"], "(4, −1)")],
                [["Punkt (3, 5) zaznaczam 3 w górę i 5 w prawo", "Najpierw x: 3 w prawo, potem y: 5 w górę"], ["Odbicie (2, 3) względem osi x to (−2, 3)", "Względem osi x: (2, −3)"]],
                [("Do czego służy układ współrzędnych?", "Do opisywania położenia, np. na mapach, w grach komputerowych i na wykresach."),
                 ("Jak zapamiętać kolejność współrzędnych?", "Najpierw idziesz po podłodze (x), a potem wchodzisz po drabinie (y).")])


# ============================================================ KLASA 8
TRIP = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20), (9, 40, 41), (15, 20, 25), (10, 24, 26), (20, 21, 29), (12, 35, 37)]


def pitagoras(lv=8):
    def przeciw():
        a, b, c = ch(TRIP)
        k = ri(1, 3)
        if c * k > 60:
            k = 1
        a, b, c = a * k, b * k, c * k
        return mcq("Przyprostokątne trójkąta prostokątnego mają %d cm i %d cm. Ile ma przeciwprostokątna?" % (a, b), "%d cm" % c, ["%d cm" % x for x in (a + b, c + 1, (a * a + b * b) // 2)],
                   "c² = %d² + %d² = %d + %d = %d, c = <b>%d cm</b>." % (a, b, a * a, b * b, c * c, c))

    def przypr():
        a, b, c = ch(TRIP)
        k = ri(1, 3)
        if c * k > 60:
            k = 1
        a, b, c = a * k, b * k, c * k
        if R.random() < 0.5:
            a, b = b, a
        return mcq("Przeciwprostokątna ma %d cm, a jedna przyprostokątna %d cm. Ile ma druga przyprostokątna?" % (c, a), "%d cm" % b, ["%d cm" % x for x in (c - a, c + a if c + a != b else b + 2, b + 1)],
                   "b² = %d² − %d² = %d − %d = %d, b = <b>%d cm</b>." % (c, a, c * c, a * a, b * b, b))

    def niewym():
        a, b = ri(1, 7), ri(1, 7)
        s = a * a + b * b
        r = math.isqrt(s)
        if r * r == s:
            return None
        k = 1
        for d in range(2, 10):
            if s % (d * d) == 0:
                k = d
        ans = "√%d cm" % s if k == 1 else "%d√%d cm" % (k, s // (k * k))
        return mcq("Przyprostokątne mają %d cm i %d cm. Ile ma przeciwprostokątna?" % (a, b), ans, ["%d cm" % (a + b), "√%d cm" % (abs(a * a - b * b) or 2), "%d cm" % s],
                   "c² = %d + %d = %d, c = <b>%s</b>." % (a * a, b * b, s, ans))

    def czy():
        a, b, c = ri(3, 15), ri(3, 15), ri(3, 25)
        if R.random() < 0.4:
            a, b, c = ch(TRIP)
        a, b, c = sorted([a, b, c])
        if a + b <= c:
            return None
        ok = a * a + b * b == c * c
        return mcq("Czy trójkąt o bokach %d cm, %d cm i %d cm jest prostokątny?" % (a, b, c), "tak" if ok else "nie", ["nie" if ok else "tak", "tylko równoramienny", "nie da się sprawdzić"],
                   "%d² + %d² = %d, a %d² = %d. %s" % (a, b, a * a + b * b, c, c * c, "Są równe, więc <b>tak</b>." if ok else "Nie są równe, więc <b>nie</b>."))

    def przek():
        a = ri(1, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Kwadrat ma bok %d cm. Ile ma jego przekątna?" % a, "%d√2 cm" % a if a > 1 else "√2 cm", ["%d cm" % (2 * a), "%d√2 cm" % (2 * a), "%d√3 cm" % a if a > 1 else "√3 cm"], "d = a√2 = <b>%s</b>." % ("%d√2 cm" % a if a > 1 else "√2 cm"))
        if r == 1:
            a = 2 * ri(1, 6)
            return mcq("Trójkąt równoboczny ma bok %d cm. Ile ma jego wysokość?" % a, "%d√3 cm" % (a // 2) if a > 2 else "√3 cm", ["%d√2 cm" % (a // 2) if a > 2 else "√2 cm", "%d cm" % a, "%d√3 cm" % a],
                       "h = a√3 : 2 = <b>%s</b>." % ("%d√3 cm" % (a // 2) if a > 2 else "√3 cm"))
        p, q, c = ch(TRIP)
        return mcq("Prostokąt ma boki %d cm i %d cm. Ile ma przekątna?" % (p, q), "%d cm" % c, ["%d cm" % x for x in (p + q, 2 * c, c + 2)], "d² = %d + %d = %d, d = <b>%d cm</b>." % (p * p, q * q, c * c, c))

    def zad():
        a, b, c = ch(TRIP)
        r = ri(0, 2)
        if r == 0:
            return mcq("Drabina o długości %d m opiera się o ścianę. Jej dolny koniec jest %d m od ściany. Na jakiej wysokości opiera się drabina?" % (c, a), "%d m" % b, ["%d m" % x for x in (c - a, c + a, b + 1)],
                       "h² = %d² − %d² = %d, h = <b>%d m</b>." % (c, a, b * b, b))
        if r == 1:
            return mcq("Jacek idzie %d km na wschód, a potem %d km na północ. Jak daleko jest w linii prostej od startu?" % (a, b), "%d km" % c, ["%d km" % x for x in (a + b, c + 1, abs(b - a) or 1)],
                       "d² = %d² + %d² = %d, d = <b>%d km</b>." % (a, b, c * c, c))
        return mcq("Ekran telewizora ma %d cali szerokości i %d cali wysokości. Ile cali ma przekątna?" % (b, a) if b > a else "Ekran ma %d cali szerokości i %d cali wysokości. Ile cali ma przekątna?" % (a, b),
                   "%d cali" % c, ["%d cali" % x for x in (a + b, c + 2, max(a, b) + 1)], "d² = %d² + %d² = %d, d = <b>%d</b>." % (a, b, c * c, c))

    sets = [("Przeciwprostokątna", [(przeciw, 20)]), ("Przyprostokątna", [(przypr, 20)]), ("Wyniki niewymierne", [(niewym, 12), (przek, 8)]), ("Twierdzenie odwrotne", [(czy, 20)]),
            ("Zadania z treścią", [(zad, 14), (przek, 6)])]
    return unit("twierdzenie-pitagorasa", "G", "Twierdzenie Pitagorasa", "Twierdzenie Pitagorasa",
                "Stosowanie twierdzenia Pitagorasa do obliczania długości boków trójkąta prostokątnego, przekątnej kwadratu i prostokąta, wysokości trójkąta równobocznego; twierdzenie odwrotne; zadania praktyczne.",
                "Darmowe karty pracy z matematyki dla klasy 8: twierdzenie Pitagorasa – boki trójkąta prostokątnego, przekątne, zadania praktyczne. 100 zadań z odpowiedziami.",
                "a² + b² = c²", "c to przeciwprostokątna, naprzeciw kąta prostego", sets,
                ["W trójkącie prostokątnym suma kwadratów przyprostokątnych równa się kwadratowi przeciwprostokątnej: a² + b² = c².",
                 "Przeciwprostokątna leży naprzeciw kąta prostego i jest najdłuższym bokiem.",
                 "Przekątna kwadratu o boku a ma długość a√2, a wysokość trójkąta równobocznego a√3 : 2."],
                [("Przyprostokątne 6 i 8", ["c² = 36 + 64 = 100", "c = 10"], "10"), ("Przeciwprostokątna 13, przyprostokątna 5", ["b² = 169 − 25 = 144"], "12")],
                [["c = a + b", "c² = a² + b²"], ["Odejmuję przy szukaniu przeciwprostokątnej", "Szukając przeciwprostokątnej, dodajemy kwadraty"]],
                [("Do czego przydaje się twierdzenie Pitagorasa?", "Do obliczania odległości: długości drabiny, przekątnej ekranu, trasy na skróty przez park."),
                 ("Czy twierdzenie działa w każdym trójkącie?", "Nie. Tylko w trójkącie prostokątnym.")])


def kolo(lv=8):
    def obw():
        r = ri(1, 20)
        if R.random() < 0.5:
            return mcq("Okrąg ma promień %d cm. Oblicz jego długość." % r, "%dπ cm" % (2 * r), ["%dπ cm" % r if r != 2 * r else "π cm", "%dπ cm" % (r * r), "%dπ cm" % (4 * r)], "L = 2πr = 2 · π · %d = <b>%dπ cm</b>." % (r, 2 * r))
        return mcq("Okrąg ma średnicę %d cm. Oblicz jego długość." % (2 * r), "%dπ cm" % (2 * r), ["%dπ cm" % (4 * r), "%dπ cm" % (4 * r * r), "%dπ cm" % r if r > 1 else "π cm"], "L = πd = <b>%dπ cm</b>." % (2 * r))

    def pole():
        r = ri(1, 15)
        if R.random() < 0.5:
            return mcq("Koło ma promień %d cm. Oblicz jego pole." % r, "%dπ cm²" % (r * r) if r > 1 else "π cm²", ["%dπ cm²" % (2 * r), "%dπ cm²" % (4 * r * r), "%dπ cm²" % (r * r + r)], "P = πr² = π · %d² = <b>%s</b>." % (r, "%dπ cm²" % (r * r) if r > 1 else "π cm²"))
        return mcq("Koło ma średnicę %d cm. Oblicz jego pole." % (2 * r), "%dπ cm²" % (r * r) if r > 1 else "π cm²", ["%dπ cm²" % (4 * r * r), "%dπ cm²" % (2 * r), "%dπ cm²" % (2 * r * r)],
                   "r = %d cm, P = π · %d² = <b>%s</b>." % (r, r, "%dπ cm²" % (r * r) if r > 1 else "π cm²"))

    def pi314():
        r = ri(1, 20)
        v = round(2 * 3.14 * r, 2)
        return mcq("Oblicz długość okręgu o promieniu %d cm. Przyjmij π ≈ 3,14." % r, "%s cm" % dec(v), ["%s cm" % dec(round(3.14 * r, 2)), "%s cm" % dec(round(3.14 * r * r, 2)), "%s cm" % dec(round(v + 3.14, 2))],
                   "2 · 3,14 · %d = <b>%s cm</b>." % (r, dec(v)))

    def odwrot():
        r = ri(2, 16)
        if R.random() < 0.5:
            return mcq("Pole koła wynosi %dπ cm². Ile ma promień?" % (r * r), "%d cm" % r, ["%d cm" % x for x in (r * r // 2 if r * r // 2 != r else r + 1, 2 * r, r + 1)], "r² = %d, r = <b>%d cm</b>." % (r * r, r))
        return mcq("Długość okręgu wynosi %dπ cm. Ile ma promień?" % (2 * r), "%d cm" % r, ["%d cm" % x for x in (2 * r, 4 * r, r + 2)], "2πr = %dπ, r = <b>%d cm</b>." % (2 * r, r))

    def wycinek():
        r = ri(2, 12)
        a = ch([30, 45, 60, 90, 120, 180, 270])
        v = F(a, 360) * r * r
        s = fi(v) + "π cm²" if v != 1 else "π cm²"
        return mcq("Oblicz pole wycinka koła o promieniu %d cm i kącie środkowym %d°." % (r, a), s, [fi(F(a, 360) * 2 * r) + "π cm²", fi(F(r * r)) + "π cm²", fi(F(a, 180) * r * r) + "π cm²"],
                   "P = %s · π · %d² = <b>%s</b>." % (fr(a, 360), r, s))

    def zad():
        r = ri(0, 2)
        if r == 0:
            d = ch([50, 60, 70])
            n = ri(10, 100)
            return mcq("Koło roweru ma średnicę %d cm. Jaką drogę pokona rower, gdy koło obróci się %d razy? Przyjmij π ≈ 3,14." % (d, n), "%s m" % dec(round(3.14 * d * n / 100, 2)),
                       ["%s m" % dec(round(3.14 * d * n / 200, 2)), "%s m" % dec(round(3.14 * d * n / 1000, 3)), "%s m" % dec(round(3.14 * d * n / 100 + 3.14, 2))], "3,14 · %d · %d = %s cm = <b>%s m</b>." % (d, n, dec(round(3.14 * d * n, 2)), dec(round(3.14 * d * n / 100, 2))))
        if r == 1:
            R_, r_ = ri(4, 10), ri(1, 3)
            return mcq("Pierścień ma promień zewnętrzny %d cm i wewnętrzny %d cm. Oblicz jego pole." % (R_, r_), "%dπ cm²" % (R_ * R_ - r_ * r_), ["%dπ cm²" % x for x in ((R_ - r_) ** 2, R_ * R_ + r_ * r_, 2 * (R_ - r_))],
                       "π · %d² − π · %d² = <b>%dπ cm²</b>." % (R_, r_, R_ * R_ - r_ * r_))
        a = ri(2, 10)
        return mcq("W kwadrat o boku %d cm wpisano koło. Oblicz pole koła." % (2 * a), "%dπ cm²" % (a * a), ["%dπ cm²" % x for x in (4 * a * a, 2 * a, a)], "r = %d cm, P = π · %d² = <b>%dπ cm²</b>." % (a, a, a * a))

    sets = [("Długość okręgu", [(obw, 14), (pi314, 6)]), ("Pole koła", [(pole, 20)]), ("Od pola do promienia", [(odwrot, 20)]), ("Wycinki koła", [(wycinek, 20)]),
            ("Zadania z treścią", [(zad, 20)])]
    return unit("kolo-i-okrag", "G", "Koło i okrąg: długość i pole", "Koło i okrąg",
                "Obliczanie długości okręgu i pola koła, wyznaczanie promienia, pole wycinka koła i pierścienia, zastosowania z przybliżeniem π ≈ 3,14.",
                "Darmowe karty pracy z matematyki dla klasy 8: koło i okrąg – długość okręgu, pole koła, wycinki, zadania praktyczne. 100 zadań z odpowiedziami.",
                "L = 2πr, P = πr²", "π ≈ 3,14", sets,
                ["Długość okręgu obliczamy ze wzoru L = 2πr albo L = πd, gdzie d to średnica.",
                 "Pole koła to P = πr². Wynik często zostawiamy z π, np. 9π cm², albo przybliżamy, przyjmując π ≈ 3,14.",
                 "Wycinek koła o kącie α ma pole równe α/360° pola całego koła."],
                [("r = 5 cm", ["L = 2 · π · 5 = 10π cm", "P = π · 25 = 25π cm²"], "10π cm i 25π cm²")],
                [["P = 2πr", "2πr to długość okręgu, pole to πr²"], ["Podstawiam średnicę zamiast promienia", "Promień to połowa średnicy"]],
                [("Skąd się bierze liczba π?", "π to stosunek długości okręgu do jego średnicy. Dla każdego okręgu jest taki sam i wynosi około 3,14."),
                 ("Czy π = 3,14?", "Nie dokładnie. 3,14 to przybliżenie. Liczba π ma nieskończenie wiele cyfr po przecinku.")])


def ostroslupy(lv=8):
    def bud():
        n = ri(3, 10)
        name = {3: "trójkątny", 4: "czworokątny", 5: "pięciokątny", 6: "sześciokątny", 7: "siedmiokątny", 8: "ośmiokątny", 9: "dziewięciokątny", 10: "dziesięciokątny"}[n]
        r = ri(0, 2)
        if r == 0:
            return mcq("Ile krawędzi ma ostrosłup %s?" % name, str(2 * n), [str(x) for x in (3 * n, n + 1, n)], "%d krawędzi podstawy i %d bocznych: <b>%d</b>." % (n, n, 2 * n))
        if r == 1:
            return mcq("Ile ścian ma ostrosłup %s?" % name, str(n + 1), [str(x) for x in (n + 2, 2 * n, n)], "%d ścian bocznych i podstawa: <b>%d</b>." % (n, n + 1))
        return mcq("Ile wierzchołków ma ostrosłup %s?" % name, str(n + 1), [str(x) for x in (2 * n, n, n + 2)], "%d wierzchołków podstawy i wierzchołek ostrosłupa: <b>%d</b>." % (n, n + 1))

    def obj():
        a = ri(2, 12)
        H = ri(2, 15) * 3 if R.random() < 0.5 else ri(3, 15)
        if a * a * H % 3:
            return None
        v = a * a * H // 3
        return mcq("Ostrosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Oblicz objętość." % (a, H), "%d cm³" % v, ["%d cm³" % x for x in (a * a * H, a * H, v + a)],
                   "V = %s · Pp · H = %s · %d · %d = <b>%d cm³</b>." % (fr(1, 3), fr(1, 3), a * a, H, v))

    def pole():
        a = ri(2, 12)
        h = ri(3, 15)
        pb = 2 * a * h
        pc = a * a + pb
        return mcq("Ostrosłup prawidłowy czworokątny ma krawędź podstawy %d cm, a wysokość ściany bocznej %d cm. Oblicz pole powierzchni całkowitej." % (a, h), "%d cm²" % pc,
                   ["%d cm²" % x for x in (pb, a * a + 4 * a * h, a * a * h // 3 if a * a * h % 3 == 0 else pc + a)], "Pc = %d² + 4 · %d · %d : 2 = %d + %d = <b>%d cm²</b>." % (a, a, h, a * a, pb, pc))

    def wys():
        p, q, h = ch(TRIP)
        if R.random() < 0.5:
            p, q = q, p
        a, H = 2 * p, q
        return mcq("Ostrosłup prawidłowy czworokątny ma krawędź podstawy %d cm i wysokość %d cm. Ile wynosi wysokość ściany bocznej?" % (a, H), "%d cm" % h,
                   ["%d cm" % x for x in (a // 2 + H, h + 1, a)], "Z twierdzenia Pitagorasa: h² = (%d : 2)² + %d² = %d, h = <b>%d cm</b>." % (a, H, h * h, h))

    def por():
        a = ri(2, 10)
        H = 3 * ri(1, 5)
        return mcq("Graniastosłup i ostrosłup mają takie same podstawy (kwadrat o boku %d cm) i wysokość %d cm. Ile razy objętość graniastosłupa jest większa?" % (a, H), "3 razy",
                   ["2 razy", "tyle samo", "%d razy" % a if a != 3 else "4 razy"], "V graniastosłupa = %d, V ostrosłupa = %d. Iloraz: <b>3</b>." % (a * a * H, a * a * H // 3))

    def tr():
        a = 2 * ri(1, 6)
        H = 3 * ri(1, 4)
        pp = a * a
        v = pp * H // 3
        return mcq("Podstawą ostrosłupa jest prostokąt %d cm × %d cm. Wysokość ostrosłupa to %d cm. Oblicz objętość." % (a, a // 2 + 1, H), "%d cm³" % (a * (a // 2 + 1) * H // 3),
                   ["%d cm³" % x for x in (a * (a // 2 + 1) * H, a * (a // 2 + 1), a * (a // 2 + 1) * H // 3 + H)], "V = %s · %d · %d · %d = <b>%d cm³</b>." % (fr(1, 3), a, a // 2 + 1, H, a * (a // 2 + 1) * H // 3))

    sets = [("Budowa ostrosłupów", [(bud, 20)]), ("Objętość", [(obj, 14), (tr, 6)]), ("Pole powierzchni", [(pole, 20)]), ("Wysokości i twierdzenie Pitagorasa", [(wys, 5), (pole, 5), (obj, 5), (tr, 5)]),
            ("Ostrosłup a graniastosłup", [(por, 6), (bud, 2), (tr, 12)])]
    return unit("ostroslupy", "G", "Ostrosłupy", "Ostrosłupy",
                "Rozpoznawanie ostrosłupów, liczba krawędzi, ścian i wierzchołków, pole powierzchni i objętość ostrosłupa, wysokości w ostrosłupie i twierdzenie Pitagorasa.",
                "Darmowe karty pracy z matematyki dla klasy 8: ostrosłupy – budowa, pole powierzchni i objętość. 100 zadań z odpowiedziami.",
                "V = ⅓ · Pp · H", "Ostrosłup ma 3 razy mniejszą objętość", sets,
                ["Ostrosłup ma jedną podstawę i ściany boczne, które są trójkątami i spotykają się w jednym wierzchołku.",
                 "Objętość ostrosłupa to jedna trzecia pola podstawy razy wysokość: V = ⅓ · Pp · H.",
                 "Pole powierzchni całkowitej to pole podstawy plus pola wszystkich ścian bocznych."],
                [("Ostrosłup prawidłowy czworokątny: a = 6 cm, H = 4 cm", ["V = ⅓ · 36 · 4 = 48 cm³", "h ściany: √(3² + 4²) = 5 cm", "Pc = 36 + 4 · 6 · 5 : 2 = 96 cm²"], "48 cm³ i 96 cm²")],
                [["V = Pp · H", "W ostrosłupie dzielimy jeszcze przez 3"], ["Wysokość ostrosłupa = wysokość ściany", "To dwa różne odcinki, łączy je twierdzenie Pitagorasa"]],
                [("Gdzie spotykamy ostrosłupy?", "Piramidy w Egipcie, dachy wież, namioty i opakowania czekoladek mają kształt ostrosłupów."),
                 ("Ile krawędzi ma ostrosłup sześciokątny?", "12: 6 w podstawie i 6 bocznych.")])


def symetrie(lv=8):
    def osie():
        rows = [("kwadrat", 4), ("prostokąt (niebędący kwadratem)", 2), ("trójkąt równoboczny", 3), ("trójkąt równoramienny (niebędący równobocznym)", 1), ("romb (niebędący kwadratem)", 2),
                ("trapez równoramienny", 1), ("równoległobok (niebędący prostokątem ani rombem)", 0), ("sześciokąt foremny", 6), ("pięciokąt foremny", 5), ("trójkąt różnoboczny", 0),
                ("ośmiokąt foremny", 8), ("odcinek", 2)]
        a, n = ch(rows)
        return mcq("Ile osi symetrii ma %s?" % a, str(n), [str(x) for x in (n + 1, n + 2 if n + 2 != 4 else 3, n - 1 if n > 0 else 4)][:3] if n else ["1", "2", "4"],
                   "%s ma <b>%d</b> %s symetrii." % (cap(a), n, pl(n, "oś", "osie", "osi")))

    def srodek():
        rows = [("kwadrat", "tak"), ("prostokąt", "tak"), ("trójkąt równoboczny", "nie"), ("romb", "tak"), ("równoległobok", "tak"), ("trapez równoramienny", "nie"),
                ("koło", "tak"), ("sześciokąt foremny", "tak"), ("pięciokąt foremny", "nie"), ("litera S", "tak"), ("litera N", "tak"), ("litera A", "nie"), ("litera Z", "tak"), ("litera T", "nie")]
        a, b = ch(rows)
        return mcq("Czy %s ma środek symetrii?" % a, b, ["nie" if b == "tak" else "tak", "tylko czasem", "ma dwa środki"], "%s %s środek symetrii." % (cap(a), "ma" if b == "tak" else "nie ma"))

    def punkt():
        x, y = ri(-9, 9), ri(-9, 9)
        if 0 in (x, y):
            return None
        r = ri(0, 2)
        os_ = ["osi x", "osi y", "punktu (0, 0)"][r]
        nx, ny = (x, -y) if r == 0 else (-x, y) if r == 1 else (-x, -y)
        return mcq("Jakie współrzędne ma punkt symetryczny do (%s, %s) względem %s?" % (num(x), num(y), os_), "(%s, %s)" % (num(nx), num(ny)),
                   ["(%s, %s)" % (num(a), num(b)) for a, b in ((x, -y), (-x, y), (-x, -y), (y, x), (-y, -x)) if (a, b) != (nx, ny)][:3], "Odpowiedź: <b>(%s, %s)</b>." % (num(nx), num(ny)))

    def odl():
        d = ri(2, 15)
        return mcq("Punkt A leży %d cm od prostej l. Jak daleko od prostej l leży punkt A′, symetryczny do A względem l?" % d, "%d cm" % d, ["%d cm" % x for x in (2 * d, d // 2 if d // 2 else d + 1, d + 1)],
                   "Punkt symetryczny leży po drugiej stronie prostej w tej samej odległości: <b>%d cm</b>." % d)

    def odcinek():
        d = ri(2, 15)
        return mcq("Punkty A i A′ są symetryczne względem punktu O. Odcinek AA′ ma %d cm. Ile ma odcinek AO?" % (2 * d), "%d cm" % d, ["%d cm" % x for x in (2 * d, 4 * d, d + 1)],
                   "O jest środkiem odcinka AA′: %d : 2 = <b>%d cm</b>." % (2 * d, d))

    def figura_obraz():
        rows = [("Obrazem odcinka w symetrii osiowej jest…", "odcinek tej samej długości", ["odcinek dwa razy dłuższy", "punkt", "prosta"]),
                ("Obrazem trójkąta w symetrii środkowej jest…", "trójkąt do niego przystający", ["trójkąt dwa razy większy", "czworokąt", "odcinek"]),
                ("Symetria osiowa zachowuje…", "długości odcinków i miary kątów", ["tylko długości odcinków", "tylko miary kątów", "tylko pole figury"]),
                ("Punkt leżący na osi symetrii jest…", "swoim własnym obrazem", ["zawsze przesuwany o 1", "odbijany w nieskończoność", "zamieniany w prostą"]),
                ("Środek symetrii odcinka AB to…", "środek odcinka AB", ["punkt A", "punkt B", "dowolny punkt prostej AB"]),
                ("Oś symetrii odcinka to…", "symetralna odcinka", ["dwusieczna kąta", "przekątna", "prosta równoległa do odcinka"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Odpowiedź: <b>%s</b>." % a)

    def wsp_odl():
        x, y = ri(-9, 9), ri(-9, 9)
        if 0 in (x, y):
            return None
        if R.random() < 0.5:
            return mcq("Punkt (%s, %s) odbito symetrycznie względem osi x. Jaka jest odległość punktu od jego obrazu?" % (num(x), num(y)), num(2 * abs(y)), nums([abs(y), 2 * abs(x) if abs(x) != abs(y) else abs(y) + 1, 2 * abs(y) + 2]),
                       "Obraz to (%s, %s). Odległość: 2 · %d = <b>%d</b>." % (num(x), num(-y), abs(y), 2 * abs(y)))
        return mcq("Punkt (%s, %s) odbito symetrycznie względem osi y. Jaka jest odległość punktu od jego obrazu?" % (num(x), num(y)), num(2 * abs(x)), nums([abs(x), 2 * abs(y) if abs(x) != abs(y) else abs(x) + 1, 2 * abs(x) + 2]),
                   "Obraz to (%s, %s). Odległość: 2 · %d = <b>%d</b>." % (num(-x), num(y), abs(x), 2 * abs(x)))

    sets = [("Osie symetrii figur", [(osie, 8), (punkt, 12)]), ("Środek symetrii", [(srodek, 10), (odcinek, 10)]), ("Symetrie w układzie współrzędnych", [(punkt, 20)]), ("Odległości w symetrii", [(odl, 8), (wsp_odl, 12)]),
            ("Własności symetrii", [(figura_obraz, 4), (osie, 2), (srodek, 2), (wsp_odl, 12)])]
    return unit("symetrie", "G", "Symetria osiowa i środkowa", "Symetrie",
                "Rozpoznawanie figur osiowosymetrycznych i środkowosymetrycznych, liczba osi symetrii wielokątów, punkty symetryczne w układzie współrzędnych, własności symetrii.",
                "Darmowe karty pracy z matematyki dla klasy 8: symetria osiowa i środkowa – osie symetrii, środek symetrii, układ współrzędnych. 100 zadań z odpowiedziami.",
                "Kwadrat ma 4 osie symetrii", "Symetria nie zmienia długości ani kątów", sets,
                ["W symetrii osiowej punkt i jego obraz leżą po dwóch stronach osi, w tej samej odległości od niej.",
                 "W symetrii środkowej środek symetrii jest środkiem odcinka łączącego punkt z jego obrazem.",
                 "Symetrie nie zmieniają długości odcinków ani miar kątów: obraz figury jest do niej przystający."],
                [("Ile osi symetrii ma sześciokąt foremny?", ["3 osie przez przeciwległe wierzchołki", "3 osie przez środki przeciwległych boków"], "6")],
                [["Prostokąt ma 4 osie symetrii", "Prostokąt (niebędący kwadratem) ma 2 osie"], ["Trójkąt równoboczny ma środek symetrii", "Nie ma – ma za to 3 osie symetrii"]],
                [("Gdzie spotykamy symetrię?", "W przyrodzie (motyle, liście, płatki śniegu), w architekturze, w logo firm i we wzorach na tkaninach."),
                 ("Czym różni się symetria osiowa od środkowej?", "W osiowej odbijamy figurę względem prostej jak w lustrze, a w środkowej obracamy ją o 180° wokół punktu.")])


def prawdopodobienstwo(lv=8):
    def kostka():
        n = ch([6, 6, 8, 10, 12])
        k = ri(1, n - 1)
        kinds = [("wypadnie liczba oczek większa niż %d" % k, n - k), ("wypadnie liczba oczek mniejsza niż %d" % (k + 1), k), ("wypadnie co najwyżej %d %s" % (k, pl(k, "oczko", "oczka", "oczek")), k),
                 ("wypadnie liczba parzysta", n // 2), ("wypadnie liczba podzielna przez 3", n // 3), ("wypadnie liczba podzielna przez 4", n // 4), ("wypadnie dokładnie %d" % k, 1)]
        e, m = ch(kinds)
        if n != 6 or R.random() < 0.5:
            v = F(m, n)
            dice = "zwykłą kostką do gry" if n == 6 else "kostką o %d ścianach ponumerowanych od 1 do %d" % (n, n)
            return mcq("Rzucamy raz %s. Jakie jest prawdopodobieństwo, że %s?" % (dice, e.replace("liczba oczek", "liczba oczek" if n == 6 else "liczba").replace("oczko", "oczko" if n == 6 else "oczko")), fi(v),
                       [fi(F(m + 1, n)) if m + 1 < n else fr(1, n), fr(m, 2 * n), fr(1, n) if F(1, n) != v else fr(2, n)], "Sprzyjające wyniki: %d z %d, więc P = <b>%s</b>." % (m, n, fi(v)))
        rows = [("wypadnie 6 oczek", 1), ("wypadnie parzysta liczba oczek", 3), ("wypadnie liczba oczek większa niż 4", 2), ("wypadnie liczba oczek mniejsza niż 3", 2),
                ("wypadnie liczba pierwsza", 3), ("wypadnie co najwyżej 5 oczek", 5), ("wypadnie 7 oczek", 0), ("wypadnie liczba podzielna przez 3", 2), ("wypadnie nieparzysta liczba oczek", 3),
                ("wypadnie co najmniej 1 oczko", 6)]
        e, k = ch(rows)
        v = F(k, 6)
        s = "0" if k == 0 else "1" if k == 6 else fi(v)
        return mcq("Rzucamy raz zwykłą kostką do gry. Jakie jest prawdopodobieństwo, że %s?" % e, s, [fi(F(k + 1, 6)) if k < 5 else fr(1, 2), fr(k or 1, 12), fr(1, 6) if s != fi(F(1, 6)) else fr(1, 3)],
                   "Sprzyjające wyniki: %d z 6, więc P = <b>%s</b>." % (k, s))

    def kule():
        a, b, c = ri(1, 9), ri(1, 9), ri(0, 6)
        n = a + b + c
        col = ch([("białą", a), ("czarną", b)] + ([("zieloną", c)] if c else []))
        v = F(col[1], n)
        return mcq("W pudełku %s %d %s, %d %s%s. Losujemy jedną kulę. Jakie jest prawdopodobieństwo, że wylosujemy %s?" % (
            "jest" if pl(a, 1, 2, 5) != 2 else "są", a, pl(a, "biała kula", "białe kule", "białych kul"), b, pl(b, "czarna", "czarne", "czarnych"), (" i %d %s" % (c, pl(c, "zielona", "zielone", "zielonych"))) if c else "", col[0] + " kulę"),
                   fi(v), [fr(col[1], n - col[1]) if n - col[1] and F(col[1], n - col[1]) != v else fr(1, n + 1), fr(1, n) if F(1, n) != v else fr(2, n + 1), fr(n - col[1], n) if F(n - col[1], n) != v else fr(1, 2) if v != F(1, 2) else fr(1, 3)],
                   "Sprzyjające: %d, wszystkie: %d. P = <b>%s</b>." % (col[1], n, fi(v)))

    def moneta():
        n = ri(1, 3)
        rows = {1: [("wypadnie orzeł", 1, 2)], 2: [("wypadną dwa orły", 1, 4), ("wypadnie dokładnie jeden orzeł", 2, 4), ("wypadnie co najmniej jeden orzeł", 3, 4)],
                3: [("wypadną trzy orły", 1, 8), ("wypadną dokładnie dwa orły", 3, 8), ("wypadnie co najmniej jeden orzeł", 7, 8)]}[n]
        e, k, m = ch(rows)
        v = F(k, m)
        return mcq("Rzucamy %s. Jakie jest prawdopodobieństwo, że %s?" % ({1: "raz monetą", 2: "dwa razy monetą", 3: "trzy razy monetą"}[n], e), fi(v), [fr(1, 2) if v != F(1, 2) else fr(1, 4), fr(k, m * 2), fr(1, m) if F(1, m) != v else fr(3, m)],
                   "Wszystkich wyników jest %d, sprzyjających %d. P = <b>%s</b>." % (m, k, fi(v)))

    def zlicz():
        r = ri(0, 2)
        if r == 0:
            a, b = ri(2, 9), ri(2, 9)
            return mcq("Ola ma %d bluzki i %d spódnice. Na ile sposobów może się ubrać (bluzka i spódnica)?" % (a, b) if a < 5 and b < 5 else "Ola ma %d bluzek i %d spódnic. Na ile sposobów może się ubrać (bluzka i spódnica)?" % (a, b),
                       str(a * b), [str(a + b), str(a * b + 1), str(a * b * 2)], "%d · %d = <b>%d</b>." % (a, b, a * b))
        if r == 1:
            n = ri(2, 4)
            return mcq("Ile jest liczb %d-cyfrowych, w których występują tylko cyfry 1 i 2?" % n, str(2 ** n), [str(2 * n), str(n * n), str(2 ** n + 2)], "Na każdym miejscu są 2 możliwości: 2<sup>%d</sup> = <b>%d</b>." % (n, 2 ** n))
        n = ri(3, 9)
        return mcq("Ile różnych dwucyfrowych liczb można ułożyć z %d różnych cyfr niezerowych, jeśli cyfry się nie powtarzają?" % n, str(n * (n - 1)), [str(n * n), str(2 * n), str(n * (n - 1) // 2)],
                   "Pierwsza cyfra: %d możliwości, druga: %d. %d · %d = <b>%d</b>." % (n, n - 1, n, n - 1, n * (n - 1)))

    def dwie_kostki():
        rows = [("suma oczek wyniesie %d" % t, 6 - abs(t - 7)) for t in range(2, 13)] + [("na obu kostkach wypadnie to samo", 6), ("na obu kostkach wypadnie 6", 1), ("suma oczek wyniesie więcej niż 10", 3)]
        e, k = ch(rows)
        v = F(k, 36)
        return mcq("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że %s?" % e, fi(v), [fr(k, 12), fr(1, 6) if v != F(1, 6) else fr(1, 12), fr(k + 1, 36)],
                   "Wszystkich wyników jest 36, sprzyjających %d. P = %s = <b>%s</b>." % (k, fr(k, 36), fi(v)))

    sets = [("Rzut kostką", [(kostka, 20)]), ("Losowanie kul", [(kule, 20)]), ("Rzuty monetą", [(moneta, 4), (kule, 16)]), ("Zliczanie możliwości", [(zlicz, 20)]),
            ("Dwie kostki", [(dwie_kostki, 8), (kostka, 6), (zlicz, 6)])]
    return unit("prawdopodobienstwo", "D", "Prawdopodobieństwo i zliczanie", "Prawdopodobieństwo",
                "Obliczanie prawdopodobieństw w prostych doświadczeniach losowych (rzut kostką, monetą, losowanie), zliczanie obiektów i możliwości metodą mnożenia.",
                "Darmowe karty pracy z matematyki dla klasy 8: prawdopodobieństwo – rzut kostką i monetą, losowanie kul, zliczanie możliwości. 100 zadań z odpowiedziami.",
                "P = sprzyjające : wszystkie", "Prawdopodobieństwo jest od 0 do 1", sets,
                ["Prawdopodobieństwo zdarzenia to liczba wyników sprzyjających podzielona przez liczbę wszystkich możliwych wyników (gdy są jednakowo prawdopodobne).",
                 "Zdarzenie niemożliwe ma prawdopodobieństwo 0, a zdarzenie pewne – 1.",
                 "Gdy wybieramy po kolei kilka rzeczy, liczbę możliwości mnożymy: 3 bluzki i 4 spódnice dają 12 zestawów."],
                [("Kostka: wypadnie więcej niż 4", ["Sprzyjające: 5, 6", "2 z 6"], fr(1, 3)), ("Dwie monety: dwa orły", ["Wyniki: OO, OR, RO, RR", "1 z 4"], fr(1, 4))],
                [["Prawdopodobieństwo może wynosić 2", "Zawsze jest od 0 do 1"], ["Przy dwóch monetach są 3 wyniki", "Są 4 wyniki: OO, OR, RO, RR"]],
                [("Czy po trzech reszkach orzeł jest bardziej prawdopodobny?", "Nie. Moneta nie pamięta poprzednich rzutów. Za każdym razem orzeł ma prawdopodobieństwo 1/2."),
                 ("Gdzie przydaje się prawdopodobieństwo?", "W grach, w prognozach pogody („70% szans na deszcz”), w ubezpieczeniach i w medycynie.")])


def statystyka(lv=8):
    def sr():
        k = ri(4, 7)
        vals = [ri(1, 30) for _ in range(k)]
        s = sum(vals)
        if s % k:
            vals[-1] += k - s % k
        s = sum(vals)
        return mcq("Oblicz średnią arytmetyczną danych: %s." % ", ".join(nums(vals)), num(s // k), nums([s, s // k + 1, sorted(vals)[k // 2]]) if sorted(vals)[k // 2] != s // k else nums([s, s // k + 1, s // k - 1]),
                   "%d : %d = <b>%d</b>." % (s, k, s // k))

    def med():
        k = ch([5, 7, 6, 8])
        vals = [ri(1, 30) for _ in range(k)]
        sv = sorted(vals)
        m = F(sv[k // 2]) if k % 2 else F(sv[k // 2 - 1] + sv[k // 2], 2)
        if len(set(vals)) < k:
            return None
        return mcq("Wyznacz medianę danych: %s." % ", ".join(nums(vals)), ff(m) if m.denominator == 1 else dz(m), [num(vals[k // 2]) if F(vals[k // 2]) != m else num(sv[0]), dz(F(sum(vals), k)) if F(sum(vals), k) != m else num(sv[-1]), num(sv[-1]) if F(sv[-1]) != m else num(sv[0])],
                   "Porządkujemy: %s. %s" % (", ".join(nums(sv)), "Środkowa wartość to <b>%s</b>." % num(sv[k // 2]) if k % 2 else "Średnia dwóch środkowych: (%d + %d) : 2 = <b>%s</b>." % (sv[k // 2 - 1], sv[k // 2], dz(m))))

    def slupek():
        names = ["styczeń", "luty", "marzec", "kwiecień", "maj"]
        data = [(n[:3], ri(1, 9) * 10) for n in names]
        pic = slupki(data, "mm", 10)
        r = ri(0, 1)
        vals = [v for _, v in data]
        if r == 0:
            return mcq("Diagram pokazuje opady w kolejnych miesiącach. Jaka była średnia miesięczna opadów?" + pic, dz(F(sum(vals), 5)) + " mm", [num(sum(vals)) + " mm", dz(F(sum(vals), 5) + 10) + " mm", num(max(vals)) + " mm"],
                       "%d : 5 = <b>%s mm</b>." % (sum(vals), dz(F(sum(vals), 5))))
        i, j = R.sample(range(5), 2)
        if vals[i] == vals[j]:
            return None
        return mcq("O ile milimetrów więcej spadło w miesiącu „%s” niż w „%s”?" % (data[i][0], data[j][0]) + pic if vals[i] > vals[j] else "O ile milimetrów mniej spadło w miesiącu „%s” niż w „%s”?" % (data[i][0], data[j][0]) + pic,
                   "%d mm" % abs(vals[i] - vals[j]), ["%d mm" % x for x in (vals[i] + vals[j], abs(vals[i] - vals[j]) + 10, max(vals[i], vals[j]))], "%d − %d = <b>%d mm</b>." % (max(vals[i], vals[j]), min(vals[i], vals[j]), abs(vals[i] - vals[j])))

    def procent_d():
        tot = ch([20, 25, 40, 50, 200])
        a = ri(1, tot // 2)
        p = F(a * 100, tot)
        if p.denominator != 1:
            return None
        return mcq("W ankiecie wzięło udział %d uczniów. %d z nich wybrało odpowiedź A. Jaki to procent?" % (tot, a), "%d%%" % p, ["%d%%" % x for x in (a, 100 - p, p * 2 if p * 2 <= 100 else p // 2)],
                   "%d : %d = %s = <b>%d%%</b>." % (a, tot, dz(F(a, tot)), p))

    def rozstep():
        k = ri(5, 8)
        vals = [ri(-5, 30) for _ in range(k)]
        r = max(vals) - min(vals)
        return mcq("Temperatury z kolejnych dni (°C): %s. Ile wynosi rozstęp (różnica między największą a najmniejszą wartością)?" % ", ".join(nums(vals)), "%d °C" % r, ["%d °C" % x for x in (max(vals) + min(vals) if max(vals) + min(vals) != r else r + 2, max(vals), r + 1)],
                   "%s − %s = <b>%d °C</b>." % (num(max(vals)), sg(min(vals)), r))

    def wazona():
        a, b = ri(2, 6), ri(2, 6)
        x, y = ri(2, 5), ri(3, 6)
        if x == y:
            return None
        s = a * x + b * y
        if s % (a + b):
            return None
        return mcq("W klasie %d uczniów dostało ocenę %d, a %d uczniów ocenę %d. Jaka jest średnia ocen?" % (a, x, b, y), num(s // (a + b)), nums([(x + y) // 2 if (x + y) // 2 != s // (a + b) else s // (a + b) + 1, s, s // (a + b) - 1 if s // (a + b) > 1 else 6]),
                   "(%d · %d + %d · %d) : %d = %d : %d = <b>%d</b>." % (a, x, b, y, a + b, s, a + b, s // (a + b)))

    sets = [("Średnia arytmetyczna", [(sr, 14), (wazona, 6)]), ("Mediana", [(med, 20)]), ("Diagramy", [(slupek, 20)]), ("Dane procentowe", [(procent_d, 20)]),
            ("Rozstęp i średnia", [(rozstep, 10), (sr, 5), (med, 5)])]
    return unit("statystyka", "D", "Statystyka: średnia, mediana i diagramy", "Statystyka",
                "Odczytywanie i interpretowanie danych z tabel i diagramów, obliczanie średniej arytmetycznej i ważonej, wyznaczanie mediany i rozstępu, dane procentowe.",
                "Darmowe karty pracy z matematyki dla klasy 8: statystyka – średnia, mediana, rozstęp, diagramy i dane procentowe. 100 zadań z odpowiedziami.",
                "Mediana to środkowa wartość", "Średnia = suma : liczba danych", sets,
                ["Średnia arytmetyczna to suma danych podzielona przez ich liczbę.",
                 "Medianę wyznaczamy po uporządkowaniu danych: to środkowa liczba, a przy parzystej liczbie danych – średnia dwóch środkowych.",
                 "Rozstęp to różnica między największą a najmniejszą wartością."],
                [("Mediana: 7, 2, 9, 4, 5", ["Porządkujemy: 2, 4, 5, 7, 9"], "5"), ("Mediana: 3, 8, 6, 1", ["1, 3, 6, 8", "(3 + 6) : 2"], "4,5")],
                [["Medianę biorę bez porządkowania", "Najpierw uporządkuj dane od najmniejszej"], ["Średnia ocen 2 i 5 dla różnych liczby uczniów to 3,5", "Uwzględnij, ilu uczniów dostało każdą ocenę"]],
                [("Kiedy mediana jest lepsza od średniej?", "Gdy w danych jest jedna bardzo duża lub bardzo mała wartość. Na przykład przy zarobkach mediana lepiej pokazuje typową sytuację."),
                 ("Co to jest średnia ważona?", "Średnia, w której każda wartość liczy się tyle razy, ile razy wystąpiła – jak przy średniej ocen całej klasy.")])


def procenty_praktyka(lv=8):
    def vat():
        netto = ri(2, 50) * 100
        p = ch([23, 8, 5])
        brutto = netto * (100 + p) // 100
        if R.random() < 0.5:
            return mcq("Cena netto towaru to %s zł. Podatek VAT wynosi %d%%. Ile wynosi cena brutto?" % (num(netto), p), zl(brutto * 100), [zl((netto + p) * 100), zl(netto * p), zl(netto * (100 - p) // 100 * 100)],
                       "%s zł + %d%% · %s zł = %s zł + %s zł = <b>%s zł</b>." % (num(netto), p, num(netto), num(netto), num(netto * p // 100), num(brutto)))
        return mcq("Cena brutto to %s zł, w tym VAT %d%%. Ile wynosi cena netto?" % (num(brutto), p), zl(netto * 100), [zl(brutto * (100 - p) // 100 * 100), zl((brutto - p) * 100), zl(brutto * 100)],
                   "Cena brutto to %d%% ceny netto: %s : %s = <b>%s zł</b>." % (100 + p, num(brutto), dz(F(100 + p, 100)), num(netto)))

    def lokata():
        k = ri(2, 50) * 1000
        p = ch([2, 3, 4, 5, 6])
        if R.random() < 0.5:
            v = k * p // 100
            return mcq("Na roczną lokatę wpłacono %s zł na %d%% w skali roku. Ile wyniosą odsetki po roku (bez podatku)?" % (num(k), p), zl(v * 100), [zl(k * 100 // p), zl((k + v) * 100), zl(v * 1000)],
                       "%d%% z %s zł = <b>%s zł</b>." % (p, num(k), num(v)))
        v = int(round(k * (1 + p / 100.0) ** 2))
        return mcq("Wpłacono %s zł na lokatę %d%% rocznie z kapitalizacją roczną. Ile będzie na koncie po 2 latach?" % (num(k), p), zl(v * 100), [zl((k + 2 * k * p // 100) * 100) if k + 2 * k * p // 100 != v else zl((v + 1) * 100), zl((k + k * p // 100) * 100), zl(k * 2 * 100)],
                   "Po roku: %s zł, po dwóch: %s zł. Odpowiedź: <b>%s zł</b>." % (num(k + k * p // 100), num(v), num(v)))

    def dwie_zmiany():
        c = ri(2, 20) * 100
        p, q = ch([10, 20, 25, 50]), ch([10, 20, 25, 50])
        v = c * (100 + p) * (100 - q) // 10000
        if c * (100 + p) * (100 - q) % 10000:
            return None
        return mcq("Cenę %s zł najpierw podniesiono o %d%%, a potem obniżono o %d%%. Jaka jest nowa cena?" % (num(c), p, q), zl(v * 100), [zl(c * (100 + p - q) // 100 * 100) if c * (100 + p - q) // 100 != v else zl((v + 10) * 100), zl(c * 100), zl(c * (100 + p) // 100 * 100)],
                   "%s · %s · %s = <b>%s zł</b>." % (num(c), dz(F(100 + p, 100)), dz(F(100 - q, 100)), num(v)))

    def pkt():
        a, b = ri(2, 40), ri(2, 40)
        if a == b:
            return None
        return mcq("Poparcie dla kandydata wzrosło z %d%% do %d%%. O ile punktów procentowych się zmieniło?" % (min(a, b), max(a, b)), "o %d punktów procentowych" % abs(a - b) if abs(a - b) not in (2, 3, 4) and abs(a - b) % 10 not in (2, 3, 4) or abs(a - b) in (12, 13, 14) else "o %d punkty procentowe" % abs(a - b),
                   ["o %d%%" % abs(a - b) if abs(a - b) != 0 else "o 1%", "o %d punktów procentowych" % (a + b), "o %d%%" % int(abs(a - b) * 100.0 / min(a, b))],
                   "Różnica procentów to punkty procentowe: %d − %d = <b>%d</b>." % (max(a, b), min(a, b), abs(a - b)))

    def stezenie():
        m = ri(2, 10) * 100
        p = ch([2, 5, 10, 20, 25])
        s = m * p // 100
        if R.random() < 0.5:
            return mcq("Ile gramów soli jest w %d g solanki o stężeniu %d%%?" % (m, p), "%d g" % s, ["%d g" % x for x in (m - s, s * 10, p)], "%d%% z %d g = <b>%d g</b>." % (p, m, s))
        return mcq("W %d g roztworu jest %d g cukru. Jakie jest stężenie roztworu?" % (m, s), "%d%%" % p, ["%d%%" % x for x in (s, p * 10, 100 - p)], "%d : %d = %s = <b>%d%%</b>." % (s, m, dz(F(s, m)), p))

    def raty():
        c = ri(10, 60) * 100
        n = ch([10, 12, 20, 24])
        p = ch([5, 10, 15, 20])
        tot = c * (100 + p) // 100
        if tot % n:
            return None
        return mcq("Telewizor kosztuje %s zł. Na raty jest o %d%% droższy. Ile wynosi jedna z %d równych rat?" % (num(c), p, n), zl(tot // n * 100), [zl(c // n * 100) if c % n == 0 else zl((tot // n + 10) * 100), zl(tot * 100), zl((tot // n + p) * 100)],
                   "%s zł · %s = %s zł, %s : %d = <b>%s zł</b>." % (num(c), dz(F(100 + p, 100)), num(tot), num(tot), n, num(tot // n)))

    sets = [("Podatek VAT", [(vat, 20)]), ("Lokaty i odsetki", [(lokata, 20)]), ("Kilka zmian procentowych", [(dwie_zmiany, 14), (raty, 6)]), ("Punkty procentowe", [(pkt, 20)]),
            ("Stężenia", [(stezenie, 20)])]
    return unit("procenty-w-praktyce", "U", "Procenty w praktyce", "Procenty w praktyce",
                "Zastosowania procentów: podatek VAT, ceny netto i brutto, lokaty i odsetki, kolejne zmiany procentowe, punkty procentowe, stężenia roztworów, zakupy na raty.",
                "Darmowe karty pracy z matematyki dla klasy 8: procenty w praktyce – VAT, lokaty, odsetki, punkty procentowe i stężenia. 100 zadań z odpowiedziami.",
                "Brutto = netto + VAT", "Punkty procentowe to różnica procentów", sets,
                ["Cena brutto to cena netto powiększona o podatek VAT. Przy VAT 23% cena brutto to 1,23 ceny netto.",
                 "Odsetki od lokaty to procent wpłaconej kwoty. Przy kapitalizacji odsetki doliczamy do kapitału i w kolejnym roku liczymy procent od większej kwoty.",
                 "Gdy procent zmienia się z 20% na 25%, mówimy, że wzrósł o 5 punktów procentowych (ale o 25%)."],
                [("Netto 200 zł, VAT 23%", ["23% z 200 = 46", "200 + 46"], "246 zł"), ("Solanka 500 g, stężenie 4%", ["4% z 500 g"], "20 g soli")],
                [["Podwyżka o 10% i obniżka o 10% to stara cena", "100 → 110 → 99, cena jest niższa"], ["Wzrost z 20% do 30% to wzrost o 10%", "To wzrost o 10 punktów procentowych, a o 50%"]],
                [("Ile wynosi VAT w Polsce?", "Podstawowa stawka to 23%. Są też stawki obniżone: 8% i 5%, np. na niektóre usługi i żywność."),
                 ("Czym jest kapitalizacja odsetek?", "To dopisanie odsetek do kwoty na lokacie. Potem procent liczy się już od większej sumy.")])


def units(lv):
    import pl_m78 as X
    if lv == 6:
        return [dzielenie_ulamkow, zwykle_dziesietne, lambda: M4.liczby_calkowite(6), wyrazenia6, lambda: rownania(6), predkosc, graniastoslupy, lambda: procenty(6)]
    if lv == 7:
        return [potegi, pierwiastki, notacja, lambda: procenty(7), sumy_algebraiczne, lambda: rownania(7), proporcjonalnosc, uklad,
                X.liczby_wymierne, X.trojkaty_czworokaty, X.rownania_zadania]
    return [pitagoras, kolo, ostroslupy, symetrie, prawdopodobienstwo, statystyka, procenty_praktyka,
            X.przeksztalcanie_wzorow, X.trojkaty_szczegolne, X.odcinki_uklad, X.graniastoslupy8]
