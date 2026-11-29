# -*- coding: utf-8 -*-
"""Polska / matematyka, klasy 4–5（II etap edukacyjny）.
Klasa 4: liczby naturalne, system rzymski, działania pisemne, kolejność działań, ułamki zwykłe i dziesiętne,
kąty i figury, obwód i pole prostokąta, jednostki miar, kalendarz i czas.
Klasa 5: dzielniki i wielokrotności, działania na ułamkach zwykłych, ułamki dziesiętne, liczby całkowite, kąty,
trójkąty i czworokąty, pole wielokątów, prostopadłościan i sześcian, skala i plan, diagramy i średnia."""
import math
from fractions import Fraction as F
from pl_common import (num, dec, zl, u, pl, npl, slownie, mcq, NB, Kids, wrap, text, line, table, hm,
                       os_liczbowa, pisemnie, slupki, INK, GREEN, FILL, RED, BLUE)
import pl_m1 as M1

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


def fr(a, b):
    return "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s</span></span>" % (num(a), num(b))


def ff(x):
    """Fraction → HTML（liczba mieszana, gdy > 1）"""
    x = F(x)
    neg = x < 0
    x = abs(x)
    if x.denominator == 1:
        s = num(x.numerator)
    else:
        w, r = divmod(x.numerator, x.denominator)
        s = (num(w) + NB if w else "") + fr(r, x.denominator)
    return ("−" if neg else "") + s


def fi(x):
    """Fraction → HTML（ułamek niewłaściwy zostaje niewłaściwy）"""
    x = F(x)
    return num(x.numerator) if x.denominator == 1 else ("−" if x < 0 else "") + fr(abs(x.numerator), x.denominator)


def dz(x, p=None):
    return dec(float(x), p)


def sg(v):
    return num(v) if v >= 0 else "(" + num(v) + ")"


def pic_angle(deg, lab="α"):
    a = math.radians(deg)
    cx, cy, L = 60, 110, 100
    x2, y2 = cx + L * math.cos(a), cy - L * math.sin(a)
    r = 26
    large = 1 if deg > 180 else 0
    ax, ay = cx + r * math.cos(a), cy - r * math.sin(a)
    rot = R.choice([0, 0, 20, -15])
    body = ("<g transform='rotate(%d 110 80)'>" % rot + line(cx, cy, cx + L + 20, cy, INK, 2.5) + line(cx, cy, x2, y2, INK, 2.5)
            + ("<path d='M%.1f %.1f A%d %d 0 %d 0 %.1f %.1f' fill='none' stroke='%s' stroke-width='2'/>" % (cx + r, cy, r, r, large, ax, ay, RED) if deg != 90 else
               "<path d='M%d %d h16 v-16 h-16' fill='none' stroke='%s' stroke-width='2'/>" % (cx, cy - 16, RED))
            + text(cx + 36 * math.cos(a / 2), cy - 36 * math.sin(a / 2) + 5, lab, 14, col=RED) + "</g>")
    return wrap(230, 150, body, "kąt")


# ============================================================ KLASA 4
RZEDY = ["jedności", "dziesiątek", "setek", "tysięcy", "dziesiątek tysięcy", "setek tysięcy"]


def liczby_naturalne(lv=4):
    def rn():
        return ri(1000, 999999)

    def wartosc():
        n = rn()
        s = str(n)
        i = ri(0, len(s) - 1)
        p = len(s) - 1 - i
        d = int(s[i])
        if d == 0 or s.count(s[i]) > 1:
            return None
        v = d * 10 ** p
        return mcq("Ile jest warta cyfra <b>%d</b> w liczbie %s?" % (d, num(n)), num(v), nums([d * 10 ** k for k in range(len(s)) if k != p][:4]),
                   "Cyfra %d stoi w rzędzie %s, więc jest warta <b>%s</b>." % (d, RZEDY[p], num(v)))

    def slow():
        n = rn()
        if n % 1000 > 0 and R.random() < 0.5:
            n = n // 100 * 100
        s = str(n)
        w1 = int(s[:-3] + "0" + s[-3:]) if len(s) < 6 else n + 1000
        w2 = int(s[:-3]) * 100 + n % 1000 if n >= 10000 else n + 100
        if R.random() < 0.5:
            return mcq("Zapisz cyframi: <b>%s</b>." % slownie(n), num(n), nums([w1, w2, n + 10000 if n < 989999 else n - 10000]),
                       "%s to <b>%s</b>." % (cap(slownie(n)), num(n)))
        return mcq("Jak przeczytać liczbę %s?" % num(n), slownie(n), [slownie(x) for x in (n + 1000 if n < 998999 else n - 1000, n + 100 if n < 999899 else n - 100, w2 if w2 != n else n + 10)],
                   "%s czytamy: <b>%s</b>." % (num(n), slownie(n)))

    def zaokr():
        n = rn()
        p = ch([1, 2, 3])
        b = 10 ** p
        v = (n + b // 2) // b * b
        down = n // b * b
        name = ["", "dziesiątek", "setek", "tysięcy"][p]
        return mcq("Zaokrąglij liczbę %s do %s." % (num(n), name), num(v), nums([down if down != v else down + b, (n + 5 * b) // (10 * b) * 10 * b, n // 10 * 10 if n // 10 * 10 != v else v + b]),
                   "Patrzymy na cyfrę po prawej stronie rzędu %s. Wynik: <b>%s</b>." % (name, num(v)))

    def porown():
        a = rn()
        k = ri(1, 4)
        b = a + ch([-1, 1]) * ri(1, 9) * 10 ** k
        if not 999 < b < 1000000:
            return None
        xs = sorted({a, b, a + 10 ** (k + 1) if a + 10 ** (k + 1) < 1000000 else a - 10 ** (k + 1), a + 10 ** (k - 1)})
        if len(xs) < 4:
            return None
        sh = xs[:]
        R.shuffle(sh)
        if R.random() < 0.5:
            return mcq("Która liczba jest największa? %s" % ", ".join(nums(sh)), num(xs[-1]), nums(xs[:-1]), "Porównujemy cyfry od lewej strony. Największa jest <b>%s</b>." % num(xs[-1]))
        return mcq("Która liczba jest najmniejsza? %s" % ", ".join(nums(sh)), num(xs[0]), nums(xs[1:]), "Porównujemy cyfry od lewej strony. Najmniejsza jest <b>%s</b>." % num(xs[0]))

    def os_():
        step = ch([100, 1000, 10000])
        lo = ri(1, 50) * step * 10 if step < 10000 else ri(0, 8) * 100000
        hi = lo + 10 * step
        if hi > 1000000:
            return None
        k = ri(1, 9)
        if k == 5:
            return None
        v = lo + k * step
        pic = os_liczbowa(lo, hi, step, marks=[(v, "?")], labels=[lo, hi])
        return mcq("Jaka liczba jest w miejscu strzałki?" + pic, num(v), nums([lo + k * step // 10, v + step, v - step]),
                   "Jedna kreska to %s. Strzałka jest %s za liczbą %s: <b>%s</b>." % (num(step), npl(k, "kreska", "kreski", "kresek"), num(lo), num(v)))

    def rozk():
        n = rn()
        s = str(n)
        parts = [int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != "0"]
        if len(parts) < 3:
            return None
        good = " + ".join(nums(parts))
        b1 = " + ".join(nums(parts[:-1] + [parts[-1] * 10]))
        b2 = " + ".join(nums([parts[0] // 10] + parts[1:]))
        b3 = " + ".join(nums(parts[:1] + [parts[1] // 10] + parts[2:])) if parts[1] >= 10 else good + " + 1"
        return mcq("Jak rozłożyć liczbę %s na sumę?" % num(n), good, [b1, b2, b3], "%s = <b>%s</b>." % (num(n), good))

    def ile():
        n = ri(2, 99) * 1000 + ch([0, ri(1, 999)])
        p = ch([(100, "setek"), (1000, "tysięcy"), (10, "dziesiątek")])
        v = n // p[0]
        return mcq("Ile pełnych %s jest w liczbie %s?" % (p[1], num(n)), num(v), nums([v * 10, v // 10 if v >= 10 else v + 1, v + 1]),
                   "%s : %s = %s (bez reszty bierzemy tylko pełne). Wynik: <b>%s</b>." % (num(n), num(p[0]), num(v), num(v)))

    sets = [("Wartość cyfry", [(wartosc, 12), (ile, 8)]), ("Czytanie i zapisywanie", [(slow, 20)]), ("Porównywanie i oś liczbowa", [(porown, 12), (os_, 8)]),
            ("Zaokrąglanie", [(zaokr, 20)]), ("Wszystko razem", [(rozk, 10), (wartosc, 4), (zaokr, 3), (os_, 3)])]
    return unit("liczby-naturalne", "L", "Liczby naturalne w dziesiątkowym systemie pozycyjnym", "Liczby naturalne",
                "Odczytywanie i zapisywanie liczb naturalnych wielocyfrowych, wartość cyfry w zależności od pozycji, porównywanie, zaokrąglanie i zaznaczanie liczb na osi liczbowej.",
                "Darmowe karty pracy z matematyki dla klasy 4: liczby naturalne – wartość cyfry, zapis słowny, porównywanie, oś liczbowa i zaokrąglanie. 100 zadań z odpowiedziami.",
                "Pozycja cyfry decyduje o wartości", "Duże liczby czytamy grupami po trzy cyfry", sets,
                ["W systemie dziesiątkowym 10 jedności to dziesiątka, 10 dziesiątek to setka, a 10 setek to tysiąc. Pozycja cyfry mówi, ile jest warta.",
                 "Duże liczby zapisujemy z odstępem co trzy cyfry od prawej: 245 108. Tak łatwiej je przeczytać.",
                 "Przy zaokrąglaniu patrzymy na pierwszą cyfrę za rzędem, do którego zaokrąglamy. 0–4: zostaje, 5–9: zwiększamy o 1."],
                [("Zaokrąglij 46 381 do tysięcy.", ["Cyfra setek to 3, czyli mniej niż 5."], "46 000"),
                 ("Ile jest warta cyfra 7 w liczbie 172 504?", ["7 stoi w rzędzie dziesiątek tysięcy."], "70 000")],
                [["Zaokrąglam 3 650 do setek: 3 600", "Cyfra dziesiątek to 5, więc zaokrąglamy w górę: 3 700"],
                 ["Liczba z większą pierwszą cyfrą jest zawsze większa", "Najpierw porównaj liczbę cyfr: 9 999 &lt; 10 000"]],
                [("Po co zaokrąglać liczby?", "Zaokrąglenia pomagają szybko oszacować wynik, np. ile mniej więcej kosztują zakupy albo ilu kibiców przyszło na mecz."),
                 ("Jak czytać duże liczby?", "Podziel liczbę od prawej na grupy po trzy cyfry. Pierwsza grupa od lewej to tysiące, druga to setki, dziesiątki i jedności.")])


ROM = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def rz(n):
    s = ""
    for v, c in ROM:
        while n >= v:
            s += c
            n -= v
    return s


def system_rzymski(lv=4):
    def do_rz():
        n = ri(1, 3999) if R.random() < 0.3 else ri(1, 100)
        s = rz(n)
        wrong = [rz(n + 1), rz(n - 1) if n > 1 else rz(n + 2), s.replace("IV", "IIII").replace("IX", "VIIII").replace("XL", "XXXX").replace("XC", "LXXXX").replace("CD", "CCCC").replace("CM", "DCCCC"),
                 rz(n + 10), s[::-1] if len(s) > 1 else rz(n + 5)]
        return mcq("Zapisz w systemie rzymskim liczbę %s." % num(n), s, [w for w in wrong if w != s],
                   "%s = <b>%s</b>." % (num(n), s))

    def z_rz():
        n = ri(1, 3999) if R.random() < 0.4 else ri(1, 100)
        s = rz(n)
        return mcq("Jaką liczbę oznacza zapis <b>%s</b>?" % s, num(n), nums([n + 10, abs(n - 2) or n + 2, n + 100 if n < 3000 else n - 100, sum(v for v, c in ROM if len(c) == 1 for _ in range(s.count(c)))]),
                   "%s = <b>%s</b>." % (s, num(n)))

    def rok():
        y = ri(1000, 2030)
        s = rz(y)
        return mcq("Zapisz rok %d w systemie rzymskim." % y, s, [rz(y + 10), rz(y - 100), rz(y + 1)], "%d = <b>%s</b>." % (y, s))

    def porown():
        a, b = ri(1, 200), ri(1, 200)
        if a == b:
            return None
        return mcq("Która liczba jest większa: %s czy %s?" % (rz(a), rz(b)), rz(max(a, b)), [rz(min(a, b)), "są równe", rz(max(a, b) + 1)],
                   "%s = %d, %s = %d. Większa jest <b>%s</b>." % (rz(a), a, rz(b), b, rz(max(a, b))))

    def wiek():
        c = ri(1, 21)
        y = (c - 1) * 100 + ri(1, 100)
        return mcq("W którym wieku był rok %d?" % y, "w %s wieku" % rz(c), ["w %s wieku" % rz(x) for x in (c + 1, c - 1 if c > 1 else c + 2, c + 10)],
                   "Rok %d należy do %s wieku, bo %s wiek to lata %d–%d." % (y, rz(c), rz(c), (c - 1) * 100 + 1, c * 100))

    def dzial():
        a, b = ri(1, 50), ri(1, 50)
        v = a + b
        return mcq("Oblicz i zapisz wynik w systemie rzymskim: %s + %s" % (rz(a), rz(b)), rz(v), [rz(v + 1), rz(abs(a - b) or 1), rz(v + 10)],
                   "%s + %s = %d + %d = %d = <b>%s</b>." % (rz(a), rz(b), a, b, v, rz(v)))

    sets = [("Zapisujemy po rzymsku", [(do_rz, 20)]), ("Odczytujemy liczby rzymskie", [(z_rz, 20)]), ("Lata i wieki", [(rok, 10), (wiek, 10)]),
            ("Porównywanie i działania", [(porown, 10), (dzial, 10)]), ("Wszystko razem", [(do_rz, 5), (z_rz, 5), (wiek, 5), (rok, 5)])]
    return unit("system-rzymski", "L", "System rzymski", "System rzymski",
                "Odczytywanie i zapisywanie liczb w systemie rzymskim w zakresie do 3000 (i więcej), zapis lat i wieków.",
                "Darmowe karty pracy z matematyki dla klasy 4: system rzymski – zapis i odczyt liczb, lata i wieki. 100 zadań z odpowiedziami.",
                "I = 1, V = 5, X = 10, L = 50, C = 100", "Mniejszy znak przed większym odejmujemy: IV = 4", sets,
                ["W systemie rzymskim używamy znaków I (1), V (5), X (10), L (50), C (100), D (500) i M (1000).",
                 "Znaki dodajemy: XII = 10 + 1 + 1 = 12. Gdy mniejszy znak stoi przed większym, odejmujemy go: IX = 10 − 1 = 9.",
                 "Ten sam znak piszemy najwyżej trzy razy obok siebie: 30 = XXX, ale 40 = XL."],
                [("Zapisz 49 po rzymsku.", ["40 = XL", "9 = IX"], "XLIX"), ("Ile to MCMXCIX?", ["M = 1000, CM = 900, XC = 90, IX = 9"], "1999")],
                [["4 = IIII", "4 = IV"], ["49 = IL", "49 = XLIX (40 + 9)"]],
                [("Gdzie dziś spotykamy liczby rzymskie?", "Na tarczach zegarów, w numeracji wieków (XXI wiek), rozdziałów książek, pięter i imion królów (Kazimierz III Wielki)."),
                 ("Jaki jest teraz wiek?", "Lata 2001–2100 to XXI wiek.")])


def dzialania_pisemne(lv=4):
    def dod():
        a, b = ri(1000, 49999), ri(1000, 49999)
        v = a + b
        nc = int("".join(str((int(x) + int(y)) % 10) for x, y in zip(str(a).rjust(6, "0"), str(b).rjust(6, "0"))))
        return mcq("Oblicz pisemnie." + pisemnie([num(a), num(b)], "+"), num(v), nums([nc if nc != v else v + 100, v + 10, v - 1000]),
                   "Dodajemy od jedności. Gdy wynik w rzędzie jest większy niż 9, przenosimy 1 do następnego rzędu: <b>%s</b>." % num(v))

    def odj():
        a = ri(5000, 99999)
        b = ri(1000, a - 500)
        v = a - b
        nb = int("".join(str(abs(int(x) - int(y))) for x, y in zip(str(a).rjust(6, "0"), str(b).rjust(6, "0"))))
        return mcq("Oblicz pisemnie." + pisemnie([num(a), num(b)], "−"), num(v), nums([nb if nb != v else v + 100, v + 10, v + 1000]),
                   "Odejmujemy od jedności. Gdy cyfra u góry jest mniejsza, pożyczamy dziesiątkę z następnego rzędu: <b>%s</b>." % num(v))

    def mn():
        a, b = ri(102, 9876), ri(2, 9)
        v = a * b
        nc = sum(int(c) * b % 10 * 10 ** i for i, c in enumerate(str(a)[::-1]))
        return mcq("Oblicz pisemnie." + pisemnie([num(a), num(b)], "·"), num(v), nums([nc if nc != v else v + 10, v + b, a * (b + 1)]),
                   "Mnożymy %d przez każdą cyfrę liczby %s od prawej i pamiętamy o przeniesieniach: <b>%s</b>." % (b, num(a), num(v)))

    def mn2():
        a, b = ri(12, 99), ri(11, 99)
        v = a * b
        return mcq("Oblicz: %d · %d = ?" % (a, b), num(v), nums([a * (b // 10) + a * (b % 10), v + a, v - 10]),
                   "%d · %d + %d · %d = %s + %s = <b>%s</b>." % (a, b // 10 * 10, a, b % 10, num(a * (b // 10 * 10)), num(a * (b % 10)), num(v)))

    def dziel():
        b = ri(2, 9)
        q = ri(102, 2999)
        a = b * q
        return mcq("Oblicz pisemnie: %s : %d = ?" % (num(a), b), num(q), nums([q + 1, q * 10 if q * 10 < 99999 else q - 10, q - 10, q + 100]),
                   "Dzielimy od lewej: najpierw najwyższe rzędy. Sprawdzenie: %s · %d = %s. Wynik: <b>%s</b>." % (num(q), b, num(a), num(q)))

    def reszta():
        b = ri(3, 9)
        q = ri(21, 999)
        r = ri(1, b - 1)
        a = b * q + r
        return mcq("Oblicz: %s : %d = ? (z resztą)" % (num(a), b), "%s r. %d" % (num(q), r), ["%s r. %d" % (num(q + 1), r), "%s r. %d" % (num(q), (r + 1) % b or b - 1) if (r + 1) % b and (r + 1) % b != r else "%s" % num(q), "%s r. %d" % (num(q - 1), r + b)],
                   "%d · %s = %s, reszta %d. Wynik: <b>%s r. %d</b>." % (b, num(q), num(b * q), r, num(q), r))

    def slowne():
        n = K.name()
        k = ri(0, 3)
        if k == 0:
            a, b = ri(1200, 4999), ri(500, 2999)
            return mcq("Do biblioteki przywieziono %s książek w poniedziałek i %s we wtorek. Ile książek przywieziono razem?" % (num(a), num(b)), num(a + b), nums([a - b if a > b else a + b + 10, a + b + 100, a + b - 10]),
                       "%s + %s = <b>%s</b>." % (num(a), num(b), num(a + b)))
        if k == 1:
            a, b = ri(2000, 9000), ri(500, 1900)
            return mcq("Rower kosztuje %s zł, a hulajnoga %s zł. O ile złotych rower jest droższy?" % (num(a), num(b)), zl(100 * (a - b)), [zl(100 * x) for x in (a + b, a - b + 100, a - b - 10)],
                       "%s − %s = <b>%s zł</b>." % (num(a), num(b), num(a - b)))
        if k == 2:
            a, b = ri(120, 990), ri(3, 9)
            return mcq("Jedna paczka kartek ma %d kartek. Ile kartek jest w %d paczkach?" % (a, b), num(a * b), nums([a + b, a * b + a, a * (b - 1)]),
                       "%d · %d = <b>%s</b>." % (a, b, num(a * b)))
        b = ri(3, 9)
        q = ri(25, 150)
        return mcq("%s kilogramów jabłek pakujemy po %d kg do skrzynek. Ile skrzynek potrzeba?" % (num(b * q), b), num(q), nums([q + 1, b * q - b, q * 10]),
                   "%s : %d = <b>%s</b>." % (num(b * q), b, num(q)))

    sets = [("Dodawanie pisemne", [(dod, 20)]), ("Odejmowanie pisemne", [(odj, 20)]), ("Mnożenie pisemne", [(mn, 14), (mn2, 6)]),
            ("Dzielenie pisemne", [(dziel, 12), (reszta, 8)]), ("Zadania z treścią", [(slowne, 20)])]
    return unit("dzialania-pisemne", "L", "Działania pisemne", "Działania pisemne",
                "Dodawanie i odejmowanie pisemne liczb wielocyfrowych, mnożenie pisemne przez liczbę jednocyfrową, dzielenie pisemne przez liczbę jednocyfrową i dzielenie z resztą.",
                "Darmowe karty pracy z matematyki dla klasy 4: działania pisemne – dodawanie, odejmowanie, mnożenie i dzielenie pisemne. 100 zadań z odpowiedziami.",
                "Cyfra pod cyfrą, rząd pod rzędem", "Liczymy od prawej, dzielimy od lewej", sets,
                ["Liczby zapisujemy jedna pod drugą tak, by jedności były pod jednościami, dziesiątki pod dziesiątkami itd.",
                 "Dodawanie, odejmowanie i mnożenie zaczynamy od prawej strony, od jedności. Dzielenie pisemne zaczynamy od lewej strony.",
                 "Wynik warto sprawdzić działaniem odwrotnym: odejmowanie dodawaniem, dzielenie mnożeniem."],
                [("4 586 + 2 739", ["6 + 9 = 15: piszemy 5, przenosimy 1", "8 + 3 + 1 = 12: piszemy 2, przenosimy 1", "5 + 7 + 1 = 13, 4 + 2 + 1 = 7"], "7 325"),
                 ("1 536 : 4", ["15 : 4 = 3 r. 3", "33 : 4 = 8 r. 1", "16 : 4 = 4"], "384")],
                [["Zapominam o przeniesieniu", "Małą cyfrę przeniesienia zapisz nad następnym rzędem"],
                 ["Przy odejmowaniu odejmuję mniejszą cyfrę od większej", "Gdy u góry jest mniejsza cyfra, pożycz dziesiątkę"]],
                [("Kiedy liczymy pisemnie?", "Gdy liczby są za duże, by policzyć je w pamięci. Pisemne liczenie jest dokładne i łatwe do sprawdzenia."),
                 ("Jak sprawdzić dzielenie?", "Pomnóż wynik przez dzielnik i dodaj resztę. Musisz otrzymać dzielną.")])


def kolejnosc(lv=4):
    def e1():
        a, b, c = ri(2, 40), ri(2, 9), ri(2, 9)
        v = a + b * c
        return mcq("Oblicz: %d + %d · %d" % (a, b, c), num(v), nums([(a + b) * c, v + c, a + b + c]),
                   "Najpierw mnożenie: %d · %d = %d. Potem %d + %d = <b>%d</b>." % (b, c, b * c, a, b * c, v))

    def e2():
        a, b, c = ri(2, 20), ri(2, 20), ri(2, 9)
        v = (a + b) * c
        return mcq("Oblicz: (%d + %d) · %d" % (a, b, c), num(v), nums([a + b * c, a * c + b, v + c]),
                   "Najpierw nawias: %d + %d = %d. Potem %d · %d = <b>%d</b>." % (a, b, a + b, a + b, c, v))

    def e3():
        c = ri(2, 9)
        b = c * ri(2, 9)
        a = ri(b // c + 1, 80)
        v = a - b // c
        return mcq("Oblicz: %d − %d : %d" % (a, b, c), num(v), nums([(a - b) // c if a > b and (a - b) % c == 0 else v + c, v - 1, a - b + c if a > b else v + 2]),
                   "Najpierw dzielenie: %d : %d = %d. Potem %d − %d = <b>%d</b>." % (b, c, b // c, a, b // c, v))

    def e4():
        a, b, c, d = ri(2, 9), ri(2, 9), ri(2, 9), ri(2, 9)
        v = a * b - c * d
        if v <= 0:
            return None
        return mcq("Oblicz: %d · %d − %d · %d" % (a, b, c, d), num(v), nums([(a * b - c) * d if a * b > c else v + 1, v + d, a * (b - c) * d if b > c else v + 10]),
                   "Najpierw oba mnożenia: %d i %d. Potem %d − %d = <b>%d</b>." % (a * b, c * d, a * b, c * d, v))

    def pot():
        a = ri(2, 12)
        k = 2 if a > 6 or R.random() < 0.6 else 3
        v = a ** k
        name = "kwadrat" if k == 2 else "sześcian"
        return mcq("Oblicz %s liczby %d, czyli %d<sup>%d</sup>." % (name, a, a, k), num(v), nums([a * k, a ** k + a, a * a if k == 3 else a * 2 + 1]),
                   "%d<sup>%d</sup> = %s = <b>%s</b>." % (a, k, " · ".join([str(a)] * k), num(v)))

    def e5():
        a, b, c = ri(2, 6), ri(2, 9), ri(1, 9)
        v = a ** 2 + b * c
        return mcq("Oblicz: %d<sup>2</sup> + %d · %d" % (a, b, c), num(v), nums([(a * 2) + b * c, (a ** 2 + b) * c, v + 1]),
                   "Najpierw potęga: %d<sup>2</sup> = %d, potem mnożenie: %d · %d = %d. Razem <b>%d</b>." % (a, a * a, b, c, b * c, v))

    def e6():
        a, b, c, d = ri(20, 60), ri(2, 9), ri(2, 9), ri(2, 5)
        v = a - (b + c) * d
        if v < 0:
            return None
        return mcq("Oblicz: %d − (%d + %d) · %d" % (a, b, c, d), num(v), nums([(a - b - c) * d if a > b + c else v + 1, a - b + c * d if a - b + c * d != v else v + 2, v + d]),
                   "Nawias: %d. Mnożenie: %d · %d = %d. Odejmowanie: %d − %d = <b>%d</b>." % (b + c, b + c, d, (b + c) * d, a, (b + c) * d, v))

    def zapis():
        a, b, c = ri(10, 50), ri(2, 9), ri(2, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Do liczby %d dodaj iloczyn liczb %d i %d. Ile otrzymasz?" % (a, b, c), num(a + b * c), nums([(a + b) * c, a + b + c, a * b + c]),
                       "%d + %d · %d = %d + %d = <b>%d</b>." % (a, b, c, a, b * c, a + b * c))
        if r == 1:
            return mcq("Sumę liczb %d i %d pomnóż przez %d. Ile otrzymasz?" % (a, b, c), num((a + b) * c), nums([a + b * c, a * c + b, (a + b) * c + c]),
                       "(%d + %d) · %d = <b>%d</b>." % (a, b, c, (a + b) * c))
        return mcq("Od liczby %d odejmij różnicę liczb %d i %d. Ile otrzymasz?" % (a + 20, b * 3, c), num(a + 20 - (b * 3 - c)) if b * 3 > c else None, nums([a + 20 - b * 3 - c, a + 20 - b * 3 + c + 1, a + 20]),
                   "%d − (%d − %d) = %d − %d = <b>%d</b>." % (a + 20, b * 3, c, a + 20, b * 3 - c, a + 20 - (b * 3 - c)))

    sets = [("Mnożenie przed dodawaniem", [(e1, 10), (e3, 10)]), ("Nawiasy", [(e2, 10), (e6, 10)]), ("Kwadraty i sześciany", [(pot, 12), (e5, 8)]),
            ("Wyrażenia z czterema działaniami", [(e4, 12), (e6, 8)]), ("Słowa i działania", [(zapis, 14), (e1, 3), (e2, 3)])]
    return unit("kolejnosc-wykonywania-dzialan", "L", "Kolejność wykonywania działań", "Kolejność działań",
                "Obliczanie wartości wyrażeń arytmetycznych z nawiasami i bez, z uwzględnieniem kolejności działań; kwadraty i sześciany liczb naturalnych.",
                "Darmowe karty pracy z matematyki dla klasy 4: kolejność wykonywania działań, nawiasy, kwadraty i sześciany. 100 zadań z odpowiedziami.",
                "Nawias, potęga, mnożenie, dodawanie", "Mnożenie i dzielenie przed dodawaniem i odejmowaniem", sets,
                ["Najpierw wykonujemy działania w nawiasach. Potem potęgi. Potem mnożenie i dzielenie, a na końcu dodawanie i odejmowanie.",
                 "Działania tego samego rodzaju wykonujemy od lewej do prawej: 20 − 5 + 3 = 18."],
                [("6 + 4 · 5", ["4 · 5 = 20", "6 + 20 = 26"], "26"), ("(6 + 4) · 5", ["6 + 4 = 10", "10 · 5 = 50"], "50")],
                [["6 + 4 · 5 = 50", "Najpierw mnożenie: 6 + 20 = 26"], ["3<sup>2</sup> = 6", "3<sup>2</sup> = 3 · 3 = 9"]],
                [("Dlaczego kolejność działań jest ważna?", "Bez umówionej kolejności to samo wyrażenie dałoby różne wyniki. Dzięki zasadom każdy otrzymuje ten sam wynik."),
                 ("Co to jest kwadrat liczby?", "Kwadrat liczby to iloczyn dwóch takich samych liczb: 5<sup>2</sup> = 5 · 5 = 25.")])


def pie(a, b):
    s = []
    cx, cy, r = 60, 60, 50
    for i in range(b):
        a0, a1 = 2 * math.pi * i / b - math.pi / 2, 2 * math.pi * (i + 1) / b - math.pi / 2
        x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        s.append("<path d='M%d %d L%.1f %.1f A%d %d 0 0 1 %.1f %.1f Z' fill='%s' stroke='%s' stroke-width='1.5'/>" % (cx, cy, x0, y0, r, r, x1, y1, "#8fc9a5" if i < a else "#ffffff", INK))
    return wrap(120, 120, "".join(s), "koło podzielone na %d części" % b)


def bar(a, b):
    w = 300.0 / b
    s = "".join("<rect x='%.1f' y='6' width='%.1f' height='34' fill='%s' stroke='%s' stroke-width='1.5'/>" % (6 + i * w, w, "#8fc9a5" if i < a else "#ffffff", INK) for i in range(b))
    return wrap(312, 46, s, "pasek podzielony na %d części" % b)


def ulamki_zwykle(lv=4):
    def czesc():
        b = ri(2, 12)
        a = ri(1, b - 1)
        pic = pie(a, b) if b <= 10 and R.random() < 0.6 else bar(a, b)
        return mcq("Jaką część figury zamalowano?" + pic, fr(a, b), [fr(b - a, b) if b - a != a else fr(a, b + 1), fr(b, a) if a > 1 else fr(a + 1, b), fr(a, b - a) if b - a > 1 and b - a != b else fr(a, b + 2)],
                   "Figura ma %d równych części, zamalowano %d. To <b>%s</b>." % (b, a, fr(a, b)))

    def porown():
        b = ri(3, 12)
        a, c = R.sample(range(1, 2 * b), 2)
        if R.random() < 0.5:
            x, y = F(a, b), F(c, b)
            q = "Który ułamek jest większy: %s czy %s?" % (fr(a, b), fr(c, b))
            g = fr(max(a, c), b)
            return mcq(q, g, [fr(min(a, c), b), "są równe", fr(max(a, c), b + 1)], "Mianowniki są równe, więc większy jest ułamek o większym liczniku: <b>%s</b>." % g)
        a, b2 = ri(1, 5), R.sample(range(2, 13), 2)
        q = "Który ułamek jest większy: %s czy %s?" % (fr(1, b2[0]), fr(1, b2[1]))
        g = fr(1, min(b2))
        return mcq(q, g, [fr(1, max(b2)), "są równe", fr(1, min(b2) + max(b2))], "Liczniki są równe. Im większy mianownik, tym mniejsze części, więc większy jest <b>%s</b>." % g)

    def mieszane():
        b = ri(2, 9)
        w = ri(1, 6)
        a = ri(1, b - 1)
        n = w * b + a
        if R.random() < 0.5:
            return mcq("Zamień ułamek %s na liczbę mieszaną." % fr(n, b), num(w) + NB + fr(a, b), [num(w + 1) + NB + fr(a, b), num(a) + NB + fr(w, b) if w < b and w != a else num(w) + NB + fr(a + 1, b) if a + 1 < b else num(w - 1 if w > 1 else w + 2) + NB + fr(a, b), num(n // 10 if n >= 10 else w) + NB + fr(n % 10 or 1, b + 1)],
                       "%d : %d = %d r. %d, więc %s = <b>%s</b>." % (n, b, w, a, fr(n, b), num(w) + NB + fr(a, b)))
        return mcq("Zamień liczbę mieszaną %s na ułamek niewłaściwy." % (num(w) + NB + fr(a, b)), fr(n, b), [fr(w + a, b), fr(w * a + b, b) if w * a + b != n else fr(n + 1, b), fr(n, w * b)],
                   "%d · %d + %d = %d, więc <b>%s</b>." % (w, b, a, n, fr(n, b)))

    def dodaj():
        b = ri(3, 12)
        a, c = ri(1, b - 1), ri(1, b - 1)
        if R.random() < 0.5:
            v = F(a + c, b)
            ans = fr(a + c, b) if a + c < b else ff(v)
            return mcq("Oblicz: %s + %s" % (fr(a, b), fr(c, b)), ans, [fr(a + c, 2 * b), fr(a + c + 1, b), fr(a * c, b) if a * c != a + c else fr(a + c, b + 1)],
                       "Dodajemy liczniki, mianownik zostaje: %s = <b>%s</b>." % (fr(a + c, b), ans))
        if a == c:
            return None
        a, c = max(a, c), min(a, c)
        return mcq("Oblicz: %s − %s" % (fr(a, b), fr(c, b)), fr(a - c, b), [fr(a - c, 0 + 1) if False else fr(a - c + 1, b), fr(a + c, b), fr(a - c, b + 1)],
                   "Odejmujemy liczniki, mianownik zostaje: <b>%s</b>." % fr(a - c, b))

    def zliczby():
        b = ri(2, 10)
        a = ri(1, b - 1)
        k = ri(2, 12)
        n = b * k
        v = a * k
        return mcq("Oblicz %s z liczby %d." % (fr(a, b), n), num(v), nums([k, n - v, v + a, n // a if n % a == 0 and n // a != v else v + b]),
                   "%d : %d = %d, a %d · %d = <b>%d</b>." % (n, b, k, k, a, v))

    def wlasciwy():
        b = ri(2, 12)
        a = ri(1, 3 * b)
        if a == b:
            return None
        v = "ułamek właściwy" if a < b else "ułamek niewłaściwy"
        return mcq("Jakim ułamkiem jest %s?" % fr(a, b), v, ["ułamek właściwy" if a > b else "ułamek niewłaściwy", "liczba naturalna", "liczba mieszana"],
                   "Licznik %s od mianownika, więc to <b>%s</b>." % ("jest mniejszy" if a < b else "jest większy", v))

    def slowne():
        n = K.name()
        b = ch([2, 3, 4, 5, 6, 8, 10])
        a = ri(1, b - 1)
        k = ri(2, 6)
        tot = b * k
        r = ri(0, 1)
        if r:
            return mcq("Klasa liczy %d uczniów. %s z nich jeździ do szkoły rowerem. Ilu uczniów jeździ rowerem?" % (tot, fr(a, b)), num(a * k), nums([k, tot - a * k, a * k + 1]),
                       "%d : %d · %d = <b>%d</b>." % (tot, b, a, a * k))
        return mcq("%s ma %s. Zjada %s z nich. Ile zjada?" % (n, npl(tot, "truskawka", "truskawki", "truskawek"), fr(a, b)), npl(a * k, "truskawka", "truskawki", "truskawek"),
                   [npl(x, "truskawka", "truskawki", "truskawek") for x in (k, tot - a * k, a * k + b)], "%d : %d = %d, %d · %d = <b>%d</b>." % (tot, b, k, k, a, a * k))

    sets = [("Część całości", [(czesc, 20)]), ("Porównywanie ułamków", [(porown, 12), (wlasciwy, 8)]), ("Liczby mieszane", [(mieszane, 20)]),
            ("Dodawanie i odejmowanie", [(dodaj, 20)]), ("Ułamek z liczby", [(zliczby, 12), (slowne, 8)])]
    return unit("ulamki-zwykle", "U", "Ułamki zwykłe", "Ułamki zwykłe",
                "Opisywanie części całości ułamkiem, porównywanie ułamków o równych licznikach lub mianownikach, liczby mieszane, dodawanie i odejmowanie ułamków o jednakowych mianownikach, ułamek danej liczby.",
                "Darmowe karty pracy z matematyki dla klasy 4: ułamki zwykłe – część całości, porównywanie, liczby mieszane, dodawanie i ułamek liczby. 100 zadań z odpowiedziami.",
                "Mianownik mówi, na ile części dzielimy", "Licznik mówi, ile części bierzemy", sets,
                ["Ułamek %s oznacza, że całość dzielimy na 4 równe części i bierzemy 3 z nich. Liczba na dole to mianownik, na górze – licznik." % fr(3, 4),
                 "Ułamki o tych samych mianownikach dodajemy, dodając liczniki. Mianownik się nie zmienia.",
                 "Aby obliczyć %s z liczby 20, dzielimy 20 przez 4 i mnożymy przez 3: 15." % fr(3, 4)],
                [("Oblicz %s + %s." % (fr(2, 7), fr(3, 7)), ["Mianowniki są równe: 2 + 3 = 5."], fr(5, 7)),
                 ("Zamień %s na liczbę mieszaną." % fr(11, 4), ["11 : 4 = 2 r. 3"], "2" + NB + fr(3, 4))],
                [["%s + %s = %s" % (fr(1, 5), fr(2, 5), fr(3, 10)), "Mianownik się nie zmienia: %s" % fr(3, 5)],
                 ["%s jest większe od %s, bo 8 &gt; 4" % (fr(1, 8), fr(1, 4)), "Im więcej części, tym są mniejsze: %s &lt; %s" % (fr(1, 8), fr(1, 4))]],
                [("Gdzie przydają się ułamki?", "W kuchni (pół szklanki), przy podziale pizzy, w czasie (kwadrans to ćwierć godziny) i przy zakupach na wagę."),
                 ("Co to jest liczba mieszana?", "To liczba złożona z części całkowitej i ułamka właściwego, np. 2" + NB + "1/2 to dwa i pół.")])


def ulamki_dziesietne(lv=4):
    def zapis():
        d = ch([10, 100, 1000] if lv == 5 else [10, 100])
        a = ri(1, d - 1)
        if a % 10 == 0 and d > 10:
            return None
        w = ri(0, 5)
        v = w + F(a, d)
        s = dz(v)
        return mcq("Zapisz w postaci ułamka dziesiętnego: %s" % ((num(w) + NB if w else "") + fr(a, d)), s, [dz(w + F(a, d * 10)), dz(w + F(a, d // 10)) if d > 10 else dz(w + a), dz(a) + "," + str(w) if w else dz(F(a, d) + 1)],
                   "%s = <b>%s</b>." % ((num(w) + NB if w else "") + fr(a, d), s))

    def porown():
        p = ch([1, 2]) if lv == 4 else ch([2, 3])
        a = ri(1, 10 ** p * 9) / 10.0 ** p
        b = ri(1, 10 ** p * 9) / 10.0 ** p
        if a == b:
            return None
        xs = [a, b]
        if lv == 4 and R.random() < 0.5:
            b = a + ch([0.1, 0.01, -0.1, 0.09])
            if b <= 0:
                return None
        return mcq("Która liczba jest większa: %s czy %s?" % (dec(a), dec(b)), dec(max(a, b)), [dec(min(a, b)), "są równe", dec(max(a, b) + 1)],
                   "Porównujemy najpierw całości, potem części dziesiąte, setne… Większa jest <b>%s</b>." % dec(max(a, b)))

    def jedn():
        r = ri(0, 3)
        if r == 0:
            cm = ri(101, 999)
            return mcq("Zapisz w metrach: %d cm." % cm, dec(cm / 100.0) + " m", [dec(cm / 10.0) + " m", dec(cm / 1000.0) + " m", str(cm // 100) + "," + str(cm % 100).rjust(2, "0").rstrip("0") + "0 m" if False else dec(cm / 100.0 + 1) + " m"],
                       "1 cm = 0,01 m, więc %d cm = <b>%s m</b>." % (cm, dec(cm / 100.0)))
        if r == 1:
            g = ri(101, 9999)
            return mcq("Zapisz w kilogramach: %s g." % num(g), dec(g / 1000.0) + " kg", [dec(g / 100.0) + " kg", dec(g / 10000.0) + " kg", dec(g / 1000.0 + 1) + " kg"],
                       "1 g = 0,001 kg, więc %s g = <b>%s kg</b>." % (num(g), dec(g / 1000.0)))
        if r == 2:
            gr = ri(101, 9999)
            if gr % 100 == 0:
                return None
            return mcq("Zapisz w złotych: %s gr." % num(gr), dec(gr / 100.0, 2) + " zł", [dec(gr / 10.0, 1) + " zł", dec(gr / 1000.0, 3) + " zł", dec(gr / 100.0 + 1, 2) + " zł"],
                       "100 gr = 1 zł, więc %s gr = <b>%s zł</b>." % (num(gr), dec(gr / 100.0, 2)))
        m = ri(1, 9) + ri(1, 99) / 100.0
        return mcq("Ile to centymetrów: %s m?" % dec(m), "%d cm" % round(m * 100), ["%d cm" % round(m * 10), "%d cm" % round(m * 1000), "%d cm" % (round(m * 100) + 10)],
                   "1 m = 100 cm, więc %s m = <b>%d cm</b>." % (dec(m), round(m * 100)))

    def dodaj():
        p = 1 if lv == 4 else ch([1, 2, 3])
        a, b = ri(11, 999) / 10.0 ** p, ri(11, 999) / 10.0 ** p
        if lv == 5 and R.random() < 0.4:
            b = ri(11, 99) / 10.0
        if R.random() < 0.5:
            v = a + b
            return mcq("Oblicz: %s + %s" % (dec(a), dec(b)), dec(round(v, 4)), [dec(round(v + 0.1, 4)), dec(round(v + 1, 4)), dec(round(v - 0.01, 4)) if lv == 5 else dec(round(v + 10, 4))],
                       "Liczby podpisujemy przecinek pod przecinkiem: <b>%s</b>." % dec(round(v, 4)))
        a, b = max(a, b), min(a, b)
        if a == b:
            return None
        v = a - b
        return mcq("Oblicz: %s − %s" % (dec(a), dec(b)), dec(round(v, 4)), [dec(round(v + 0.1, 4)), dec(round(a + b, 4)), dec(round(v + 1, 4))],
                   "Przecinek pod przecinkiem: <b>%s</b>." % dec(round(v, 4)))

    def przez10():
        a = ri(11, 9999) / 100.0
        k = ch([10, 100, 1000])
        if R.random() < 0.5:
            v = a * k
            return mcq("Oblicz: %s · %s" % (dec(a), num(k)), dec(round(v, 4)), [dec(round(a * k / 10, 4)), dec(round(a * k * 10, 4)), dec(round(a / k, 5))],
                       "Mnożąc przez %s, przesuwamy przecinek o %d miejsca w prawo: <b>%s</b>." % (num(k), len(str(k)) - 1, dec(round(v, 4))))
        v = a / k
        return mcq("Oblicz: %s : %s" % (dec(a), num(k)), dec(round(v, 6)), [dec(round(v * 10, 6)), dec(round(a * k, 4)), dec(round(v / 10, 7))],
                   "Dzieląc przez %s, przesuwamy przecinek o %d miejsca w lewo: <b>%s</b>." % (num(k), len(str(k)) - 1, dec(round(v, 6))))

    def mnoz():
        a = ri(11, 99) / 10.0
        b = ri(2, 9) if R.random() < 0.5 else ri(11, 49) / 10.0
        v = round(a * b, 4)
        return mcq("Oblicz: %s · %s" % (dec(a), dec(b)), dec(v), [dec(round(v * 10, 4)), dec(round(v / 10, 5)), dec(round(v + 1, 4))],
                   "Mnożymy jak liczby naturalne, a w wyniku oddzielamy tyle cyfr po przecinku, ile mają razem oba czynniki: <b>%s</b>." % dec(v))

    def dziel():
        b = ri(2, 9)
        q = ri(11, 999) / 100.0
        a = round(q * b, 4)
        return mcq("Oblicz: %s : %d" % (dec(a), b), dec(q), [dec(round(q * 10, 4)), dec(round(q + 0.1, 4)), dec(round(q / 10, 5))],
                   "Dzielimy jak liczby naturalne i stawiamy przecinek w wyniku w tym samym miejscu: <b>%s</b>." % dec(q))

    def zaokr():
        a = ri(1001, 99999) / 1000.0
        p = ch([0, 1, 2])
        v = round(a + 1e-9, p)
        name = ["do całości", "do części dziesiątych", "do części setnych"][p]
        return mcq("Zaokrąglij liczbę %s %s." % (dec(a), name), dec(v, p) if p else num(int(v)), [dec(int(a * 10 ** p) / 10.0 ** p, p) if int(a * 10 ** p) / 10.0 ** p != v else dec(v + 10 ** -p, p) if p else num(int(v) + 1),
                                                                                         dec(round(a, p + 1), p + 1), dec(v + 10 ** -p, p) if p else num(int(v) + 1)],
                   "Patrzymy na następną cyfrę po przecinku. Wynik: <b>%s</b>." % (dec(v, p) if p else num(int(v))))

    def slowne():
        r = ri(0, 2)
        n = K.name()
        if r == 0:
            a, b = ri(150, 999), ri(120, 899)
            return mcq("%s kupuje zeszyt za %s zł i blok za %s zł. Ile płaci razem?" % (n, dec(a / 100.0, 2), dec(b / 100.0, 2)), dec((a + b) / 100.0, 2) + " zł",
                       [dec((a + b) / 100.0 + 1, 2) + " zł", dec(abs(a - b) / 100.0, 2) + " zł", dec((a + b) / 100.0 + 0.1, 2) + " zł"], "%s + %s = <b>%s zł</b>." % (dec(a / 100.0, 2), dec(b / 100.0, 2), dec((a + b) / 100.0, 2)))
        if r == 1:
            a, b = ri(12, 95) / 10.0, ri(11, 80) / 10.0
            if a <= b:
                return None
            return mcq("Deska ma %s m. Odcinamy %s m. Ile metrów zostaje?" % (dec(a), dec(b)), dec(round(a - b, 2)) + " m", [dec(round(a + b, 2)) + " m", dec(round(a - b + 1, 2)) + " m", dec(round(a - b + 0.1, 2)) + " m"],
                       "%s − %s = <b>%s m</b>." % (dec(a), dec(b), dec(round(a - b, 2))))
        p, k = ri(150, 990), ri(2, 6)
        return mcq("Kilogram jabłek kosztuje %s zł. Ile kosztuje %d kg?" % (dec(p / 100.0, 2), k), dec(p * k / 100.0, 2) + " zł", [dec(p * k / 1000.0, 2) + " zł", dec((p + k) / 100.0, 2) + " zł", dec(p * k / 100.0 + 1, 2) + " zł"],
                   "%s · %d = <b>%s zł</b>." % (dec(p / 100.0, 2), k, dec(p * k / 100.0, 2)))

    if lv == 4:
        sets = [("Zapis ułamków dziesiętnych", [(zapis, 20)]), ("Porównywanie", [(porown, 20)]), ("Jednostki", [(jedn, 20)]),
                ("Dodawanie i odejmowanie", [(dodaj, 20)]), ("Zadania z treścią", [(slowne, 14), (zapis, 3), (jedn, 3)])]
        std = "Zapisywanie i odczytywanie ułamków dziesiętnych, zamiana ułamków o mianownikach 10 i 100 na dziesiętne, porównywanie, zapis wyrażeń dwumianowanych, dodawanie i odejmowanie."
        kb, ks = "0,3 = 3/10, a 0,03 = 3/100", "Pierwsza cyfra po przecinku to części dziesiąte"
    else:
        sets = [("Dodawanie i odejmowanie", [(dodaj, 20)]), ("Mnożenie i dzielenie przez 10, 100, 1000", [(przez10, 20)]), ("Mnożenie", [(mnoz, 20)]),
                ("Dzielenie i zaokrąglanie", [(dziel, 10), (zaokr, 10)]), ("Zadania z treścią", [(slowne, 14), (porown, 6)])]
        std = "Dodawanie, odejmowanie, mnożenie i dzielenie ułamków dziesiętnych, mnożenie i dzielenie przez 10, 100 i 1000, zaokrąglanie ułamków dziesiętnych."
        kb, ks = "Przecinek pod przecinkiem", "Przy mnożeniu liczymy cyfry po przecinku"
    return unit("ulamki-dziesietne", "U", "Ułamki dziesiętne" + (": działania" if lv == 5 else ""), "Ułamki dziesiętne", std,
                "Darmowe karty pracy z matematyki dla klasy %d: ułamki dziesiętne – %s. 100 zadań z odpowiedziami." % (lv, "zapis, porównywanie, jednostki i dodawanie" if lv == 4 else "dodawanie, mnożenie, dzielenie i zaokrąglanie"),
                kb, ks, sets,
                ["Ułamek dziesiętny to inny zapis ułamka o mianowniku 10, 100, 1000…: 0,7 = 7/10, 0,25 = 25/100.",
                 "Pierwsza cyfra po przecinku to części dziesiąte, druga – setne, trzecia – tysięczne.",
                 "Przy dodawaniu i odejmowaniu podpisujemy liczby tak, by przecinek był pod przecinkiem."],
                [("2,7 + 0,45", ["2,70 + 0,45", "przecinek pod przecinkiem"], "3,15"), ("1,25 · 100", ["Przesuwamy przecinek o 2 miejsca w prawo."], "125")],
                [["0,5 &lt; 0,45, bo 5 &lt; 45", "0,50 &gt; 0,45"], ["2,7 + 0,45 = 0,72", "Podpisujemy przecinek pod przecinkiem: 3,15"]],
                [("Gdzie spotykamy ułamki dziesiętne?", "W cenach (3,49 zł), w pomiarach (1,75 m), w wynikach sportowych (12,3 s) i w temperaturze (36,6 °C)."),
                 ("Czy 0,5 i 0,50 to ta sama liczba?", "Tak. Zera na końcu po przecinku nie zmieniają wartości ułamka.")])


def katy_i_figury(lv=4):
    def rodzaj():
        d = ch([ri(10, 89), 90, ri(91, 179), 180, 360, ri(10, 89), ri(91, 179)])
        v = "ostry" if d < 90 else "prosty" if d == 90 else "rozwarty" if d < 180 else "półpełny" if d == 180 else "pełny"
        return mcq("Kąt ma miarę %d°. Jaki to kąt?" % d, v, R.sample([x for x in ["ostry", "prosty", "rozwarty", "półpełny", "pełny"] if x != v], 3),
                   "Kąt ostry ma mniej niż 90°, prosty 90°, rozwarty od 90° do 180°. Ten kąt jest <b>%s</b>." % v)

    def rodzaj_pic():
        d = ch([ri(20, 80), 90, ri(100, 170)])
        v = "ostry" if d < 90 else "prosty" if d == 90 else "rozwarty"
        return mcq("Jaki to kąt?" + pic_angle(d), v, [x for x in ["ostry", "prosty", "rozwarty", "pełny"] if x != v],
                   "Porównaj kąt z kątem prostym (rogiem kartki). Ten kąt jest <b>%s</b>." % v)

    def proste():
        rows = [("Proste, które się nie przecinają, to proste…", "równoległe", ["prostopadłe", "przecinające się pod kątem ostrym", "krzywe"]),
                ("Proste, które przecinają się pod kątem prostym, to proste…", "prostopadłe", ["równoległe", "pochylone", "rozwarte"]),
                ("Ile kątów prostych tworzą dwie proste prostopadłe?", "4", ["2", "1", "3"]),
                ("Przeciwległe boki prostokąta są…", "równoległe", ["prostopadłe", "różnej długości", "zawsze krótsze"]),
                ("Sąsiednie boki prostokąta są…", "prostopadłe", ["równoległe", "zawsze równe", "przecięte pod kątem ostrym"]),
                ("Ile par boków równoległych ma kwadrat?", "2", ["1", "4", "0"]),
                ("Część prostej ograniczona dwoma punktami to…", "odcinek", ["półprosta", "prosta", "łamana"]),
                ("Część prostej mająca początek, ale nie mająca końca, to…", "półprosta", ["odcinek", "prosta", "okrąg"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Odpowiedź: <b>%s</b>." % a)

    def kolo():
        r = ri(2, 30)
        if R.random() < 0.5:
            return mcq("Promień okręgu ma %d cm. Ile ma średnica?" % r, "%d cm" % (2 * r), ["%d cm" % x for x in (r, r + 2, 4 * r)], "Średnica jest dwa razy dłuższa od promienia: 2 · %d = <b>%d cm</b>." % (r, 2 * r))
        return mcq("Średnica koła ma %d cm. Ile ma promień?" % (2 * r), "%d cm" % r, ["%d cm" % x for x in (2 * r, 4 * r, r + 1)], "Promień to połowa średnicy: %d : 2 = <b>%d cm</b>." % (2 * r, r))

    def zegar_kat():
        h = ri(1, 12)
        m = ch([0, 0, 30])
        if m == 30:
            return None
        d = min(h * 30, 360 - h * 30)
        if d == 0:
            return None
        return mcq("Jaki kąt tworzą wskazówki zegara o godzinie %d:00?" % h, "%d°" % d, ["%d°" % x for x in (d + 30, abs(d - 30) or 60, 360 - d if 360 - d != d else 90)],
                   "Między sąsiednimi cyframi na zegarze jest 30°. O %d:00 to %d · 30° = <b>%d°</b>." % (h, min(h, 12 - h), d))

    def figura():
        rows = [("Czworokąt, który ma cztery kąty proste i wszystkie boki równe, to…", "kwadrat"), ("Czworokąt, który ma cztery kąty proste, to…", "prostokąt"),
                ("Figura, której wszystkie punkty są w tej samej odległości od środka, to…", "okrąg"), ("Najdłuższa cięciwa okręgu to…", "średnica"),
                ("Odcinek łączący środek okręgu z punktem okręgu to…", "promień"), ("Ile wierzchołków ma prostokąt?", "4"), ("Ile przekątnych ma prostokąt?", "2"),
                ("Ile kątów prostych ma kwadrat?", "4")]
        q, a = ch(rows)
        pool = ["kwadrat", "prostokąt", "okrąg", "średnica", "promień", "cięciwa", "trapez", "romb"] if not a.isdigit() else ["1", "2", "3", "4", "6", "8"]
        return mcq(q, a, R.sample([p for p in pool if p != a and not (a == "prostokąt" and p == "kwadrat")], 3), "Odpowiedź: <b>%s</b>." % a)

    def dopel():
        d = ri(10, 80)
        return mcq("Kąt prosty podzielono na dwa kąty. Jeden ma %d°. Ile ma drugi?" % d, "%d°" % (90 - d), ["%d°" % x for x in (180 - d, 90 + d, abs(90 - 2 * d) or 45)],
                   "90° − %d° = <b>%d°</b>." % (d, 90 - d))

    sets = [("Rodzaje kątów", [(rodzaj, 12), (rodzaj_pic, 8)]), ("Kąty na rysunku", [(rodzaj_pic, 12), (dopel, 8)]), ("Proste i odcinki", [(proste, 6), (figura, 6), (dopel, 8)]),
            ("Koło i okrąg", [(kolo, 20)]), ("Kąty na zegarze", [(zegar_kat, 10), (rodzaj, 5), (kolo, 5)])]
    return unit("katy-i-figury", "G", "Kąty, proste i figury", "Kąty i figury",
                "Rozpoznawanie i nazywanie kątów ostrych, prostych, rozwartych, półpełnych i pełnych, proste prostopadłe i równoległe, odcinki i półproste, koło i okrąg: promień i średnica.",
                "Darmowe karty pracy z matematyki dla klasy 4: kąty, proste prostopadłe i równoległe, koło i okrąg. 100 zadań z odpowiedziami.",
                "Kąt prosty ma 90°", "Ostry &lt; 90° &lt; rozwarty &lt; 180°".replace("&lt;", "<"), sets,
                ["Kąt prosty ma 90°, tak jak róg kartki. Kąt ostry jest mniejszy od prostego, a rozwarty większy od prostego i mniejszy od 180°.",
                 "Proste prostopadłe przecinają się pod kątem prostym. Proste równoległe nigdy się nie przecinają.",
                 "Średnica okręgu jest dwa razy dłuższa od promienia."],
                [("Kąt ma 125°. Jaki to kąt?", ["125° jest więcej niż 90° i mniej niż 180°."], "rozwarty"), ("Promień ma 7 cm. Średnica?", ["2 · 7 = 14"], "14 cm")],
                [["Kąt 90° to kąt ostry", "90° to kąt prosty"], ["Średnica to połowa promienia", "Średnica to dwa promienie"]],
                [("Jak sprawdzić, czy kąt jest prosty?", "Przyłóż róg kartki albo ekierkę. Jeśli ramiona pasują dokładnie, kąt jest prosty."),
                 ("Czym różni się koło od okręgu?", "Okrąg to sama linia, a koło to okrąg razem z jego wnętrzem.")])


def obwod_pole(lv=4):
    def obw():
        a, b = ri(2, 30), ri(2, 30)
        if a == b:
            return mcq("Kwadrat ma bok %d cm. Oblicz jego obwód." % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, a * a if a * a != 4 * a else 3 * a, 4 * a + 4)], "4 · %d = <b>%d cm</b>." % (a, 4 * a))
        v = 2 * (a + b)
        return mcq("Prostokąt ma boki %d cm i %d cm. Oblicz jego obwód." % (a, b), "%d cm" % v, ["%d cm" % x for x in (a + b, a * b if a * b != v else v + 2, 2 * a + b)],
                   "2 · %d + 2 · %d = <b>%d cm</b>." % (a, b, v))

    def pole():
        a, b = ri(2, 20), ri(2, 20)
        v = a * b
        if a == b:
            return mcq("Kwadrat ma bok %d cm. Oblicz jego pole." % a, "%d cm²" % v, ["%d cm²" % x for x in (4 * a if 4 * a != v else 2 * a, 2 * a, v + a)], "%d · %d = <b>%d cm²</b>." % (a, a, v))
        return mcq("Prostokąt ma boki %d cm i %d cm. Oblicz jego pole." % (a, b), "%d cm²" % v, ["%d cm²" % x for x in (2 * (a + b) if 2 * (a + b) != v else a + b, a + b, v + a)],
                   "Pole prostokąta = a · b = %d · %d = <b>%d cm²</b>." % (a, b, v))

    def bok():
        a, b = ri(2, 15), ri(2, 15)
        if R.random() < 0.5:
            return mcq("Pole prostokąta wynosi %d cm², a jeden bok ma %d cm. Ile ma drugi bok?" % (a * b, a), "%d cm" % b, ["%d cm" % x for x in (a * b - a, b + 1, a * b // 2 if a * b // 2 != b else b + 3)],
                       "%d : %d = <b>%d cm</b>." % (a * b, a, b))
        o = 2 * (a + b)
        return mcq("Obwód prostokąta wynosi %d cm, a jeden bok ma %d cm. Ile ma drugi bok?" % (o, a), "%d cm" % b, ["%d cm" % x for x in (o - a, o // 2, o - 2 * a)],
                   "%d − 2 · %d = %d, a %d : 2 = <b>%d cm</b>." % (o, a, 2 * b, 2 * b, b))

    def kratki():
        a, b = ri(2, 7), ri(2, 9)
        s = []
        for i in range(a):
            for j in range(b):
                s.append("<rect x='%d' y='%d' width='22' height='22' fill='%s' stroke='%s' stroke-width='1'/>" % (8 + j * 22, 8 + i * 22, FILL, GREEN))
        pic = wrap(16 + b * 22, 16 + a * 22, "".join(s), "prostokąt z kratek")
        if R.random() < 0.5:
            return mcq("Każda kratka to 1 cm². Jakie pole ma prostokąt?" + pic, "%d cm²" % (a * b), ["%d cm²" % x for x in (2 * (a + b), a + b, a * b + a)], "%d · %d = <b>%d cm²</b>." % (a, b, a * b))
        return mcq("Bok kratki ma 1 cm. Jaki obwód ma prostokąt?" + pic, "%d cm" % (2 * (a + b)), ["%d cm" % x for x in (a * b if a * b != 2 * (a + b) else a + b + 1, a + b, 2 * (a + b) + 2)],
                   "2 · %d + 2 · %d = <b>%d cm</b>." % (a, b, 2 * (a + b)))

    def jedn():
        r = ri(0, 2)
        if r == 0:
            k = ri(2, 9)
            return mcq("Ile centymetrów kwadratowych ma %d dm²?" % k, "%d cm²" % (100 * k), ["%d cm²" % x for x in (10 * k, 1000 * k, k)], "1 dm² = 10 cm · 10 cm = 100 cm², więc <b>%d cm²</b>." % (100 * k))
        if r == 1:
            k = ri(2, 9)
            return mcq("Ile metrów kwadratowych ma %d a (arów)?" % k, "%d m²" % (100 * k), ["%d m²" % x for x in (10 * k, 1000 * k, k)], "1 a = 100 m², więc <b>%d m²</b>." % (100 * k))
        k = ri(2, 9)
        return mcq("Ile arów ma %d ha?" % k, "%d a" % (100 * k), ["%d a" % x for x in (10 * k, 1000 * k, k)], "1 ha = 100 a, więc <b>%d a</b>." % (100 * k))

    def slowne():
        a, b = ri(3, 12), ri(3, 9)
        r = ri(0, 2)
        if r == 0:
            return mcq("Pokój ma wymiary %d m na %d m. Ile metrów kwadratowych wykładziny potrzeba?" % (a, b), "%d m²" % (a * b), ["%d m²" % x for x in (2 * (a + b) if 2 * (a + b) != a * b else a + b, a + b, a * b + 10)],
                       "%d · %d = <b>%d m²</b>." % (a, b, a * b))
        if r == 1:
            return mcq("Ogród ma kształt prostokąta %d m na %d m. Ile metrów siatki potrzeba na płot dookoła?" % (a * 2, b * 2), "%d m" % (2 * (2 * a + 2 * b)), ["%d m" % x for x in (4 * a * b, 2 * a + 2 * b, 2 * (2 * a + 2 * b) + 4)],
                       "2 · %d + 2 · %d = <b>%d m</b>." % (2 * a, 2 * b, 2 * (2 * a + 2 * b)))
        c = ri(2, 5)
        return mcq("Boisko ma %d m na %d m. Ile metrów przebiegnie zawodnik, okrążając je %d razy?" % (a * 10, b * 5, c), "%s m" % num(c * 2 * (a * 10 + b * 5)), ["%s m" % num(x) for x in (2 * (a * 10 + b * 5), c * (a * 10 + b * 5), c * a * 10 * b * 5 // 100)],
                   "Obwód: 2 · %d + 2 · %d = %d m, razy %d = <b>%s m</b>." % (a * 10, b * 5, 2 * (a * 10 + b * 5), c, num(c * 2 * (a * 10 + b * 5))))

    sets = [("Obwód", [(obw, 20)]), ("Pole", [(pole, 14), (kratki, 6)]), ("Brakujący bok", [(bok, 20)]), ("Jednostki pola", [(jedn, 10), (kratki, 10)]), ("Zadania z treścią", [(slowne, 20)])]
    return unit("obwod-i-pole-prostokata", "G", "Obwód i pole prostokąta", "Obwód i pole",
                "Obliczanie obwodu wielokąta, pola prostokąta i kwadratu, jednostki pola (cm², dm², m², a, ha) i zadania praktyczne.",
                "Darmowe karty pracy z matematyki dla klasy 4: obwód i pole prostokąta i kwadratu, jednostki pola, zadania praktyczne. 100 zadań z odpowiedziami.",
                "Pole = a · b, obwód = 2a + 2b", "Pole w cm², obwód w cm", sets,
                ["Obwód to długość brzegu figury: dodajemy długości wszystkich boków. Prostokąt: 2 · a + 2 · b.",
                 "Pole to wielkość powierzchni. Pole prostokąta to a · b, a kwadratu a · a. Pole mierzymy w jednostkach kwadratowych: cm², m²."],
                [("Prostokąt 6 cm na 4 cm. Obwód i pole?", ["Obwód: 2 · 6 + 2 · 4 = 20 cm", "Pole: 6 · 4 = 24 cm²"], "20 cm i 24 cm²")],
                [["Pole zapisuję w cm", "Pole zapisujemy w cm²"], ["Obwód prostokąta = a · b", "Obwód = 2a + 2b, a pole = a · b"]],
                [("Co to jest ar i hektar?", "Ar to pole kwadratu o boku 10 m (100 m²). Hektar to pole kwadratu o boku 100 m (10 000 m²). Używa się ich do mierzenia działek i pól."),
                 ("Jak zapamiętać różnicę między obwodem a polem?", "Obwód to płot dookoła ogrodu, a pole to trawa w środku.")])


def jednostki(lv=4):
    def dl():
        rows = [(1, "cm", 10, "mm"), (1, "dm", 10, "cm"), (1, "m", 100, "cm"), (1, "m", 10, "dm"), (1, "km", 1000, "m"), (1, "m", 1000, "mm")]
        a, u1, k, u2 = ch(rows)
        n = ri(2, 15)
        if R.random() < 0.5:
            return mcq("Zamień: %d %s = ? %s" % (n, u1, u2), "%s %s" % (num(n * k), u2), ["%s %s" % (num(x), u2) for x in (n * k * 10, n * k // 10 if k > 10 else n + 10, n + k)],
                       "1 %s = %s %s, więc %d %s = <b>%s %s</b>." % (u1, num(k), u2, n, u1, num(n * k), u2))
        return mcq("Zamień: %s %s = ? %s" % (num(n * k), u2, u1), "%d %s" % (n, u1), ["%s %s" % (num(x), u1) for x in (n * 10, n * k, n + 1)],
                   "1 %s = %s %s, więc %s : %s = <b>%d %s</b>." % (u1, num(k), u2, num(n * k), num(k), n, u1))

    def masa():
        rows = [(1, "kg", 1000, "g"), (1, "dag", 10, "g"), (1, "kg", 100, "dag"), (1, "t", 1000, "kg")]
        a, u1, k, u2 = ch(rows)
        n = ri(2, 20)
        if R.random() < 0.5:
            return mcq("Zamień: %d %s = ? %s" % (n, u1, u2), "%s %s" % (num(n * k), u2), ["%s %s" % (num(x), u2) for x in (n * k * 10, n * k // 10 if k > 10 else n * 100, n + k)],
                       "1 %s = %s %s, więc <b>%s %s</b>." % (u1, num(k), u2, num(n * k), u2))
        return mcq("Zamień: %s %s = ? %s" % (num(n * k), u2, u1), "%d %s" % (n, u1), ["%s %s" % (num(x), u1) for x in (n * 10, n * k, n + 1)],
                   "1 %s = %s %s, więc <b>%d %s</b>." % (u1, num(k), u2, n, u1))

    def dwu():
        m, cm = ri(1, 9), ri(1, 99)
        v = 100 * m + cm
        if R.random() < 0.5:
            return mcq("Zapisz w centymetrach: %d m %d cm." % (m, cm), "%d cm" % v, ["%d cm" % x for x in (m + cm, 10 * m + cm, 1000 * m + cm)], "%d m = %d cm, %d + %d = <b>%d cm</b>." % (m, 100 * m, 100 * m, cm, v))
        kg, dag = ri(1, 9), ri(1, 99)
        return mcq("Zapisz w dekagramach: %d kg %d dag." % (kg, dag), "%d dag" % (100 * kg + dag), ["%d dag" % x for x in (kg + dag, 10 * kg + dag, 1000 * kg + dag)],
                   "1 kg = 100 dag, więc %d + %d = <b>%d dag</b>." % (100 * kg, dag, 100 * kg + dag))

    def ocena():
        rows = [("Ile może ważyć tabliczka czekolady?", "10 dag", ["10 kg", "10 g", "1 t"]), ("Jaką długość może mieć zeszyt?", "21 cm", ["21 m", "21 mm", "2 km"]),
                ("Ile może ważyć samochód osobowy?", "1 t", ["1 kg", "10 dag", "100 g"]), ("Jaką wysokość może mieć dom jednorodzinny?", "9 m", ["9 km", "9 cm", "90 m"]),
                ("Ile może ważyć jabłko?", "20 dag", ["2 kg", "20 g", "2 t"]), ("Jaką długość może mieć mrówka?", "5 mm", ["5 cm", "5 dm", "5 m"]),
                ("Jak daleko może być do sąsiedniego miasta?", "15 km", ["15 m", "150 cm", "15 dm"]), ("Ile może ważyć kostka masła?", "20 dag", ["20 kg", "2 g", "2 t"]),
                ("Jaką grubość może mieć książka?", "3 cm", ["3 m", "3 km", "3 dm"]), ("Ile może ważyć słoń?", "5 t", ["5 kg", "500 g", "50 dag"]),
                ("Jaką długość może mieć sala lekcyjna?", "9 m", ["9 km", "9 cm", "90 m"]), ("Ile może ważyć pies?", "15 kg", ["15 g", "15 t", "150 dag"]),
                ("Jaką długość może mieć ołówek?", "17 cm", ["17 mm", "17 m", "17 dm"]), ("Ile może ważyć plecak ucznia?", "4 kg", ["4 g", "4 t", "40 kg"]),
                ("Jaką długość ma maraton?", "42 km", ["42 m", "420 cm", "4 km"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Najbardziej pasuje <b>%s</b>." % a)

    def dzialania():
        r = ri(0, 2)
        if r == 0:
            a, b = ri(1, 9), ri(10, 90)
            c = ri(200, 900)
            return mcq("Dodaj: %d m %d cm + %d cm. Podaj wynik w centymetrach." % (a, b, c), "%d cm" % (100 * a + b + c), ["%d cm" % x for x in (a + b + c, 100 * a + b, 100 * a + b + c + 100)],
                       "%d cm + %d cm = <b>%d cm</b>." % (100 * a + b, c, 100 * a + b + c))
        if r == 1:
            k = ri(2, 9)
            g = ri(10, 90) * 10
            return mcq("Mama kupuje %d paczki mąki po 1 kg i %d g sera. Ile gramów waży zakup?" % (k, g) if k < 5 else "Mama kupuje %d paczek mąki po 1 kg i %d g sera. Ile gramów waży zakup?" % (k, g),
                       "%s g" % num(1000 * k + g), ["%s g" % num(x) for x in (k + g, 100 * k + g, 1000 * k + g + 1000)], "%s g + %d g = <b>%s g</b>." % (num(1000 * k), g, num(1000 * k + g)))
        km, m = ri(1, 9), ri(100, 900)
        return mcq("Droga do szkoły ma %d km %d m. Ile to metrów?" % (km, m), "%s m" % num(1000 * km + m), ["%s m" % num(x) for x in (km + m, 100 * km + m, 10000 * km + m)],
                   "1 km = 1000 m, więc <b>%s m</b>." % num(1000 * km + m))

    sets = [("Jednostki długości", [(dl, 20)]), ("Jednostki masy", [(masa, 20)]), ("Wyrażenia dwumianowane", [(dwu, 20)]), ("Szacowanie", [(ocena, 8), (dl, 6), (masa, 6)]),
            ("Zadania z treścią", [(dzialania, 20)])]
    return unit("jednostki-dlugosci-i-masy", "M", "Jednostki długości i masy", "Jednostki długości i masy",
                "Zamiana jednostek długości (mm, cm, dm, m, km) i masy (g, dag, kg, t), wyrażenia dwumianowane, szacowanie długości i masy przedmiotów.",
                "Darmowe karty pracy z matematyki dla klasy 4: jednostki długości i masy – zamiana jednostek, wyrażenia dwumianowane, szacowanie. 100 zadań z odpowiedziami.",
                "1 m = 100 cm, 1 kg = 100 dag", "1 km = 1000 m, 1 dag = 10 g", sets,
                ["Długość: 1 cm = 10 mm, 1 dm = 10 cm, 1 m = 100 cm, 1 km = 1000 m.",
                 "Masa: 1 dag = 10 g, 1 kg = 100 dag = 1000 g, 1 t = 1000 kg.",
                 "Zamieniając na mniejszą jednostkę, mnożymy. Zamieniając na większą, dzielimy."],
                [("3 km 250 m = ? m", ["3 km = 3000 m", "3000 + 250 = 3250"], "3250 m"), ("45 dag = ? g", ["1 dag = 10 g"], "450 g")],
                [["1 kg = 10 dag", "1 kg = 100 dag"], ["Zamieniam metry na centymetry, dzieląc przez 100", "Na mniejszą jednostkę mnożymy: 2 m = 200 cm"]],
                [("Co to jest dekagram?", "Dekagram (dag) to 10 gramów. W polskich sklepach często kupuje się wędlinę i ser „na deko”, np. 20 dag szynki."),
                 ("Jak zapamiętać jednostki?", "Pomaga tabelka: mm – cm – dm – m i mnożnik 10 między sąsiednimi jednostkami. Metr ma 100 centymetrów.")])


def kalendarz_czas(lv=4):
    def zegar24():
        h = ri(13, 23)
        m = ri(0, 11) * 5
        r = ri(0, 1)
        if r == 0:
            return mcq("Którą godzinę po południu oznacza zapis %s?" % hm(h, m), "%d:%02d po południu" % (h - 12, m) if h < 18 else "%d:%02d wieczorem" % (h - 12, m),
                       ["%d:%02d %s" % (x, m, "po południu" if h < 18 else "wieczorem") for x in (h - 10, h - 11, (h - 13) or 11)],
                       "Od godziny %d odejmujemy 12: <b>%d:%02d</b>." % (h, h - 12, m))
        return mcq("Zapisz w systemie 24-godzinnym: %d:%02d wieczorem." % (h - 12, m) if h >= 18 else "Zapisz w systemie 24-godzinnym: %d:%02d po południu." % (h - 12, m),
                   hm(h, m), [hm(h - 12, m), hm(h + 1, m) if h < 23 else hm(h - 1, m), hm(h - 10, m)], "Do godziny dodajemy 12: <b>%s</b>." % hm(h, m))

    def uplyw():
        h, m = ri(6, 20), ri(0, 11) * 5
        d = ri(15, 200)
        t = h * 60 + m + d
        if t >= 24 * 60:
            return None
        e = hm(t // 60, t % 60)
        dd = "%d min" % d if d < 60 else "%d godz. %d min" % (d // 60, d % 60) if d % 60 else "%d godz." % (d // 60)
        if R.random() < 0.5:
            return mcq("Pociąg odjeżdża o %s i jedzie %s. O której przyjeżdża?" % (hm(h, m), dd), e, [hm((t + 60) // 60 % 24, t % 60), hm(t // 60, (t + 10) % 60), hm((t - 60) // 60, t % 60)],
                       "%s + %s = <b>%s</b>." % (hm(h, m), dd, e))
        alt = lambda x: "%d min" % x if x < 60 else "%d godz. %d min" % (x // 60, x % 60) if x % 60 else "%d godz." % (x // 60)
        return mcq("Lekcja pływania zaczyna się o %s, a kończy o %s. Ile trwa?" % (hm(h, m), e), dd, [alt(d + 10), alt(d + 60), alt(abs(d - 15)) if d > 15 else alt(d + 30)],
                   "Od %s do %s mija <b>%s</b>." % (hm(h, m), e, dd))

    def jedn():
        rows = [("Ile minut ma 3 godziny?", "180"), ("Ile sekund ma 5 minut?", "300"), ("Ile godzin mają 3 doby?", "72"), ("Ile minut ma pół godziny?", "30"),
                ("Ile minut to 2 godziny i kwadrans?", "135"), ("Ile dni mają 4 tygodnie?", "28"), ("Ile miesięcy ma półrocze?", "6"), ("Ile lat ma wiek?", "100"),
                ("Ile sekund ma kwadrans?", "900"), ("Ile minut ma doba?", "1440"), ("Ile dni ma rok zwykły?", "365"), ("Ile godzin ma tydzień?", "168"),
                ("Ile minut to 4 kwadranse?", "60"), ("Ile lat ma pół wieku?", "50"), ("Ile sekund ma godzina?", "3600"), ("Ile dni ma kwartał, który obejmuje styczeń, luty i marzec w roku zwykłym?", "90"),
                ("Ile minut to 5 godzin?", "300"), ("Ile miesięcy ma kwartał?", "3")]
        q, a = ch(rows)
        v = int(a)
        return mcq(q, num(v), nums([v * 10 if v < 1000 else v // 10, v + 10, v // 2 if v % 2 == 0 and v // 2 != v else v + 1]), "Odpowiedź: <b>%s</b>." % num(v))

    def data():
        mi = ri(0, 11)
        dd = ri(1, M1.MDAYS[mi])
        k = ri(3, 20)
        d2, m2 = dd + k, mi
        if d2 > M1.MDAYS[mi]:
            d2 -= M1.MDAYS[mi]
            m2 = (mi + 1) % 12
        gen = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]
        v = "%d %s" % (d2, gen[m2])
        return mcq("Dziś jest %d %s. Jaka data będzie za %d dni?" % (dd, gen[mi], k), v, ["%d %s" % (d2 + 1 if d2 < 28 else d2 - 1, gen[m2]), "%d %s" % (d2, gen[(m2 + 1) % 12]), "%d %s" % (d2 - 1 if d2 > 1 else d2 + 2, gen[m2])],
                   "Liczymy dni w kalendarzu: <b>%s</b>." % v)

    def wiek():
        y = ri(966, 2026)
        c = (y - 1) // 100 + 1
        return mcq("W którym wieku był rok %d?" % y, "w %s wieku" % rz(c), ["w %s wieku" % rz(x) for x in (c - 1, c + 1, c + 10 if c + 10 <= 30 else c - 2)],
                   "Rok %d należy do %s wieku." % (y, rz(c)))

    def przest():
        y = ch([1900, 2000, 2024, 2025, 2026, 2028, 2100, 1996, 2023, 2020, 2032, 2030, 1800, 2400, 2012, 2019])
        p = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        return mcq("Czy rok %d jest przestępny?" % y, "tak" if p else "nie", ["nie" if p else "tak", "tylko w lutym", "nie da się sprawdzić"],
                   "Rok przestępny dzieli się przez 4, ale lata kończące się na 00 tylko wtedy, gdy dzielą się przez 400. Rok %d %s przestępny." % (y, "jest" if p else "nie jest"))

    def ile_lat():
        y1, y2 = ri(1900, 2010), ri(2011, 2026)
        n = K.name()
        return mcq("%s urodził się w %d roku. Ile lat skończy w %d roku?" % ("Dziadek", y1, y2), npl(y2 - y1, "rok", "lata", "lat"), [npl(x, "rok", "lata", "lat") for x in (y2 - y1 + 1, y2 - y1 - 1, y2 - y1 + 10)],
                   "%d − %d = <b>%d</b>." % (y2, y1, y2 - y1))

    sets = [("Zegar 24-godzinny", [(zegar24, 20)]), ("Upływ czasu", [(uplyw, 20)]), ("Jednostki czasu", [(jedn, 10), (przest, 10)]), ("Kalendarz", [(data, 14), (ile_lat, 6)]),
            ("Wieki i lata", [(wiek, 12), (ile_lat, 8)])]
    return unit("kalendarz-i-czas", "M", "Kalendarz i obliczenia zegarowe", "Kalendarz i czas",
                "Odczytywanie i zapisywanie czasu w systemie 24-godzinnym, obliczenia zegarowe, jednostki czasu, kalendarz, lata przestępne i wieki zapisywane liczbami rzymskimi.",
                "Darmowe karty pracy z matematyki dla klasy 4: kalendarz i czas – zegar 24-godzinny, upływ czasu, daty, wieki i lata przestępne. 100 zadań z odpowiedziami.",
                "Doba ma 24 godziny", "Po 12:00 liczymy dalej: 13:00, 14:00…", sets,
                ["W rozkładach jazdy i na zegarach elektronicznych używamy systemu 24-godzinnego: 15:30 to wpół do czwartej po południu.",
                 "1 godzina = 60 minut, 1 minuta = 60 sekund, 1 doba = 24 godziny, rok zwykły ma 365 dni, a przestępny 366.",
                 "Upływ czasu liczymy krokami: najpierw do pełnej godziny, potem pełne godziny, a na końcu minuty."],
                [("Od 8:45 do 11:20. Ile czasu?", ["8:45 → 9:00 to 15 min", "9:00 → 11:00 to 2 godz.", "11:00 → 11:20 to 20 min"], "2 godz. 35 min")],
                [["1 godz. = 100 min", "1 godz. = 60 min"], ["Rok 1900 był przestępny", "1900 nie dzieli się przez 400, więc nie był przestępny"]],
                [("Który wiek jest teraz?", "Lata 2001–2100 to XXI wiek."),
                 ("Jak liczyć upływ czasu bez błędów?", "Rozłóż czas na kroki: do pełnej godziny, pełne godziny i pozostałe minuty. Na końcu dodaj wszystko.")])


# ============================================================ KLASA 5
def podzielnosc(lv=5):
    PR = [p for p in range(2, 100) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

    def wielokr():
        a = ri(3, 15)
        k = ri(3, 12)
        v = a * k
        return mcq("Która liczba jest wielokrotnością liczby %d?" % a, num(v), nums([v + 1, v - 1, v + a // 2 if a > 3 else v + 2]),
                   "%d · %d = %d, więc <b>%d</b> jest wielokrotnością %d." % (a, k, v, v, a))

    def dzielnik():
        n = ch([12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60, 63, 64, 72, 80, 84, 90, 96, 100])
        ds = [d for d in range(2, n) if n % d == 0]
        nd = [d for d in range(2, n) if n % d]
        g = ch(ds)
        return mcq("Która liczba jest dzielnikiem liczby %d?" % n, num(g), nums(R.sample(nd, 3)), "%d : %d = %d bez reszty, więc <b>%d</b> jest dzielnikiem %d." % (n, g, n // g, g, n))

    def cecha():
        k = ch([2, 3, 5, 9, 10, 4])
        good = k * ri(100, 9999)
        bad = []
        while len(bad) < 3:
            x = ri(100, 99999)
            if x % k and x not in bad:
                bad.append(x)
        rule = {2: "ostatnia cyfra jest parzysta", 3: "suma cyfr dzieli się przez 3", 5: "ostatnia cyfra to 0 lub 5", 9: "suma cyfr dzieli się przez 9",
                10: "ostatnia cyfra to 0", 4: "liczba z dwóch ostatnich cyfr dzieli się przez 4"}[k]
        R.shuffle(bad)
        return mcq("Która z liczb dzieli się przez %d: %s?" % (k, ", ".join(nums(sorted(bad + [good])))), num(good), nums(bad), "Liczba dzieli się przez %d, gdy %s. Pasuje <b>%s</b>." % (k, rule, num(good)))

    def pierwsza():
        p = ch(PR[3:])
        comp = [x for x in range(10, 100) if x not in PR]
        if R.random() < 0.5:
            o = R.sample(comp, 3)
            return mcq("Która z liczb jest liczbą pierwszą: %s?" % ", ".join(nums(sorted(o + [p]))), num(p), nums(o), "<b>%d</b> ma tylko dwa dzielniki: 1 i %d." % (p, p))
        c = ch(comp)
        o = R.sample(PR[3:], 3)
        return mcq("Która z liczb jest liczbą złożoną: %s?" % ", ".join(nums(sorted(o + [c]))), num(c), nums(o),
                   "%d ma więcej niż dwa dzielniki, np. %d. To liczba <b>złożona</b>." % (c, min(d for d in range(2, c) if c % d == 0)))

    def fix_opts(it, opts):
        return it

    def rozklad():
        ps = sorted(R.choice(PR[:5]) for _ in range(ri(2, 4)))
        n = 1
        for p in ps:
            n *= p
        if n > 400:
            return None
        good = " · ".join(map(str, ps))
        w1 = ps[:]
        w1[-1] = w1[-1] + 1
        bad = [" · ".join(map(str, sorted(w1))), " · ".join(map(str, ps[:-1])), " · ".join(map(str, sorted([ps[0] * ps[1]] + ps[2:])))]
        return mcq("Rozłóż liczbę %d na czynniki pierwsze." % n, good, bad, "%d = <b>%s</b>. Wszystkie czynniki są liczbami pierwszymi." % (n, good))

    def nwd():
        from math import gcd
        a, b = ri(2, 12) * ch([2, 3, 4, 5, 6]), ri(2, 12) * ch([2, 3, 4, 5, 6])
        if a == b:
            return None
        g = gcd(a, b)
        if R.random() < 0.5:
            return mcq("Oblicz NWD(%d, %d), czyli największy wspólny dzielnik." % (a, b), num(g), nums([g * 2, a * b // g, 1 if g != 1 else 2, g // 2 if g > 2 else g + 1]),
                       "Największa liczba, przez którą dzielą się %d i %d, to <b>%d</b>." % (a, b, g))
        l = a * b // g
        return mcq("Oblicz NWW(%d, %d), czyli najmniejszą wspólną wielokrotność." % (a, b), num(l), nums([a * b if a * b != l else l * 2, g, l // 2 if l // 2 > max(a, b) else l + a]),
                   "Najmniejsza liczba, która dzieli się przez %d i przez %d, to <b>%d</b>." % (a, b, l))

    def slowne():
        from math import gcd
        r = ri(0, 1)
        if r == 0:
            a, b = ri(2, 9), ri(2, 9)
            if a == b:
                return None
            l = a * b // gcd(a, b)
            return mcq("Jeden autobus odjeżdża z przystanku co %d minut, a drugi co %d minut. O 8:00 odjechały razem. Za ile minut znów odjadą razem?" % (a, b), "za %d minut" % l if l % 10 not in (2, 3, 4) or l % 100 in (12, 13, 14) else "za %d minuty" % l,
                       ["za %d minut" % x if x % 10 not in (2, 3, 4) else "za %d minuty" % x for x in (a + b, a * b if a * b != l else l * 2, max(a, b))], "NWW(%d, %d) = <b>%d</b>." % (a, b, l))
        g = ch([2, 3, 4, 5, 6])
        a, b = g * ri(2, 6), g * ri(2, 6)
        if a == b or gcd(a, b) != g:
            return None
        return mcq("Mamy %d czerwonych i %d niebieskich balonów. Robimy jak najwięcej jednakowych bukietów ze wszystkich balonów. Ile bukietów?" % (a, b), num(g), nums([a + b, gcd(a, b) * 2, 1 if g != 1 else 2]),
                   "NWD(%d, %d) = <b>%d</b>." % (a, b, g))

    sets = [("Wielokrotności i dzielniki", [(wielokr, 10), (dzielnik, 10)]), ("Cechy podzielności", [(cecha, 20)]), ("Liczby pierwsze i złożone", [(pierwsza, 10), (rozklad, 10)]),
            ("NWD i NWW", [(nwd, 20)]), ("Zadania z treścią", [(slowne, 14), (cecha, 6)])]
    out = unit("dzielniki-i-wielokrotnosci", "L", "Dzielniki i wielokrotności", "Dzielniki i wielokrotności",
               "Dzielniki i wielokrotności liczb naturalnych, cechy podzielności przez 2, 3, 4, 5, 9 i 10, liczby pierwsze i złożone, rozkład na czynniki pierwsze, NWD i NWW.",
               "Darmowe karty pracy z matematyki dla klasy 5: dzielniki i wielokrotności, cechy podzielności, liczby pierwsze, NWD i NWW. 100 zadań z odpowiedziami.",
               "Liczba pierwsza ma dwa dzielniki", "Cechy podzielności oszczędzają liczenie", sets,
               ["Dzielnik liczby dzieli ją bez reszty. Wielokrotność powstaje przez mnożenie: wielokrotności 6 to 6, 12, 18…",
                "Liczba pierwsza ma dokładnie dwa dzielniki: 1 i samą siebie. 1 nie jest ani pierwsza, ani złożona.",
                "Przez 3 dzieli się liczba, której suma cyfr dzieli się przez 3. Przez 5 – liczba zakończona cyfrą 0 lub 5."],
               [("Czy 4 152 dzieli się przez 3?", ["4 + 1 + 5 + 2 = 12", "12 dzieli się przez 3."], "tak"), ("NWD(12, 18)", ["Dzielniki 12: 1, 2, 3, 4, 6, 12", "Dzielniki 18: 1, 2, 3, 6, 9, 18"], "6")],
               [["1 jest liczbą pierwszą", "1 ma tylko jeden dzielnik, więc nie jest pierwsza"], ["NWW(4, 6) = 24", "24 to wspólna wielokrotność, ale najmniejsza to 12"]],
               [("Do czego przydaje się NWW?", "Do sprowadzania ułamków do wspólnego mianownika i do zadań o rzeczach, które powtarzają się co pewien czas, np. odjazdach autobusów."),
                ("Ile jest liczb pierwszych?", "Nieskończenie wiele. Pierwsze z nich to 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.")])
    return out


def ulamki_dzialania(lv=5):
    from math import gcd

    def skroc():
        b = ri(2, 12)
        a = ri(1, b - 1)
        if gcd(a, b) != 1:
            return None
        k = ri(2, 9)
        return mcq("Skróć ułamek %s." % fr(a * k, b * k), fr(a, b), [fr(a * k // 2, b * k // 2) if k % 2 == 0 and k > 2 else fr(a + 1, b), fr(a, b * k), fr(a * k, b)],
                   "Dzielimy licznik i mianownik przez %d: <b>%s</b>." % (k, fr(a, b)))

    def rozsz():
        b = ri(2, 10)
        a = ri(1, b - 1)
        k = ri(2, 8)
        return mcq("Rozszerz ułamek %s tak, by miał mianownik %d." % (fr(a, b), b * k), fr(a * k, b * k), [fr(a + b * k - b, b * k), fr(a, b * k), fr(a * k + 1, b * k)],
                   "Mnożymy licznik i mianownik przez %d: <b>%s</b>." % (k, fr(a * k, b * k)))

    def dodaj():
        b, d = R.sample([2, 3, 4, 5, 6, 8, 9, 10, 12], 2)
        a, c = ri(1, b - 1), ri(1, d - 1)
        op = ch("+−")
        x, y = F(a, b), F(c, d)
        if op == "−" and x <= y:
            x, y = y, x
            a, b, c, d = c, d, a, b
        v = x + y if op == "+" else x - y
        if v == 0:
            return None
        wrong = [fr(a + c, b + d) if op == "+" else (fr(abs(a - c), abs(b - d)) if b != d and a != c else fr(a, b)), ff(v + F(1, v.denominator)), ff(v * 2)]
        return mcq("Oblicz: %s %s %s" % (fr(a, b), op, fr(c, d)), ff(v), wrong,
                   "Sprowadzamy do wspólnego mianownika %d: %s %s %s = <b>%s</b>." % ((x + y).denominator if op == "+" else b * d // gcd(b, d), fr(a * (b * d // gcd(b, d)) // b, b * d // gcd(b, d)), op, fr(c * (b * d // gcd(b, d)) // d, b * d // gcd(b, d)), ff(v)))

    def mnoz():
        b, d = ri(2, 10), ri(2, 10)
        a, c = ri(1, b - 1), ri(1, d - 1)
        if R.random() < 0.4:
            n = ri(2, 12)
            v = F(a, b) * n
            return mcq("Oblicz: %s · %d" % (fr(a, b), n), ff(v), [fr(a * n, b * n), ff(F(a, b * n)), ff(v + 1)], "Mnożymy licznik przez %d: %s = <b>%s</b>." % (n, fr(a * n, b), ff(v)))
        v = F(a, b) * F(c, d)
        return mcq("Oblicz: %s · %s" % (fr(a, b), fr(c, d)), ff(v), [ff(F(a + c, b + d)), ff(F(a * d, b * c)) if F(a * d, b * c) != v else ff(v * 2), ff(F(a * c, b + d))],
                   "Mnożymy liczniki i mianowniki: %s = <b>%s</b>." % (fr(a * c, b * d), ff(v)))

    def mieszane():
        w1, w2 = ri(1, 5), ri(1, 4)
        b = ch([2, 3, 4, 5, 6, 8])
        a, c = ri(1, b - 1), ri(1, b - 1)
        v = w1 + w2 + F(a + c, b)
        return mcq("Oblicz: %s + %s" % (num(w1) + NB + fr(a, b), num(w2) + NB + fr(c, b)), ff(v), [ff(v - 1) if a + c >= b else ff(v + 1), num(w1 + w2) + NB + fr(a + c, 2 * b), ff(v + F(1, b))],
                   "Dodajemy całości i ułamki osobno: %d + %d i %s. Wynik <b>%s</b>." % (w1, w2, fr(a + c, b), ff(v)))

    def porown():
        b, d = R.sample([3, 4, 5, 6, 7, 8, 9, 10, 12], 2)
        a, c = ri(1, b - 1), ri(1, d - 1)
        x, y = F(a, b), F(c, d)
        if x == y:
            return None
        g = fr(a, b) if x > y else fr(c, d)
        return mcq("Który ułamek jest większy: %s czy %s?" % (fr(a, b), fr(c, d)), g, [fr(c, d) if x > y else fr(a, b), "są równe", fr(max(a, c), b + d)],
                   "Sprowadzamy do wspólnego mianownika i porównujemy liczniki. Większy jest <b>%s</b>." % g)

    def slowne():
        r = ri(0, 2)
        if r == 0:
            b, d = R.sample([2, 3, 4, 5, 6, 8], 2)
            x, y = F(1, b), F(1, d)
            v = 1 - x - y
            if v <= 0:
                return None
            return mcq("Ola przeczytała w poniedziałek %s książki, a we wtorek %s. Jaka część książki jej została?" % (fr(1, b), fr(1, d)), ff(v), [ff(x + y), ff(F(1, b + d)), ff(1 - F(2, b + d))],
                       "1 − %s − %s = <b>%s</b>." % (fr(1, b), fr(1, d), ff(v)))
        if r == 1:
            p = ri(2, 12)
            b = ch([2, 4, 5, 10])
            a = ri(1, b - 1)
            v = F(a, b) * p
            return mcq("Kilogram czereśni kosztuje %d zł. Ile kosztuje %s kg?" % (p * b if False else p * b, fr(a, b)), zl(int(F(a, b) * p * b * 100)), [zl(p * b * 100), zl(int(p * b * 100 / a)) if a > 1 else zl(p * 100), zl(int(F(a, b) * p * b * 100) + 100)],
                       "%s · %d zł = <b>%s</b>." % (fr(a, b), p * b, zl(int(F(a, b) * p * b * 100))))
        a = ch([2, 3, 4])
        b = ch([3, 4, 5, 6])
        L = ri(2, 6) * b
        return mcq("Wstążka ma %d m. Odcinamy %s jej długości. Ile metrów odcinamy?" % (L, fr(a - 1 if a - 1 >= 1 else 1, b)), "%d m" % (L // b * (a - 1 if a > 1 else 1)), ["%d m" % x for x in (L // b, L - L // b * (a - 1), L // b * a + 1)],
                   "%d : %d · %d = <b>%d m</b>." % (L, b, a - 1, L // b * (a - 1)))

    sets = [("Skracanie i rozszerzanie", [(skroc, 10), (rozsz, 10)]), ("Porównywanie", [(porown, 20)]), ("Dodawanie i odejmowanie", [(dodaj, 14), (mieszane, 6)]),
            ("Mnożenie", [(mnoz, 20)]), ("Zadania z treścią", [(slowne, 14), (dodaj, 6)])]
    return unit("dzialania-na-ulamkach-zwyklych", "U", "Działania na ułamkach zwykłych", "Działania na ułamkach",
                "Skracanie i rozszerzanie ułamków, sprowadzanie do wspólnego mianownika, porównywanie, dodawanie i odejmowanie ułamków o różnych mianownikach i liczb mieszanych, mnożenie ułamków.",
                "Darmowe karty pracy z matematyki dla klasy 5: działania na ułamkach zwykłych – skracanie, wspólny mianownik, dodawanie, odejmowanie i mnożenie. 100 zadań z odpowiedziami.",
                "Najpierw wspólny mianownik", "Mnożymy licznik przez licznik, mianownik przez mianownik", sets,
                ["Ułamek skracamy, dzieląc licznik i mianownik przez tę samą liczbę. Rozszerzamy, mnożąc obie liczby przez tę samą liczbę.",
                 "Aby dodać ułamki o różnych mianownikach, najpierw sprowadzamy je do wspólnego mianownika.",
                 "Ułamki mnożymy, mnożąc licznik przez licznik i mianownik przez mianownik. Przed mnożeniem warto skracać."],
                [("%s + %s" % (fr(1, 4), fr(1, 6)), ["Wspólny mianownik 12", "%s + %s = %s" % (fr(3, 12), fr(2, 12), fr(5, 12))], fr(5, 12)),
                 ("%s · %s" % (fr(2, 3), fr(3, 5)), ["%s" % fr(6, 15), "skracamy przez 3"], fr(2, 5))],
                [["%s + %s = %s" % (fr(1, 2), fr(1, 3), fr(2, 5)), "Mianowników nie dodajemy: %s + %s = %s" % (fr(3, 6), fr(2, 6), fr(5, 6))],
                 ["Wynik zostawiam nieskrócony", "Zawsze skracamy wynik, gdy to możliwe"]],
                [("Jak znaleźć wspólny mianownik?", "Najprościej wziąć NWW obu mianowników. Można też pomnożyć mianowniki, ale wtedy wynik trzeba częściej skracać."),
                 ("Czy przy mnożeniu ułamków potrzebny jest wspólny mianownik?", "Nie. Wspólny mianownik jest potrzebny tylko przy dodawaniu, odejmowaniu i porównywaniu.")])


def liczby_calkowite(lv=5):
    def s(v):
        return num(v)

    def oś():
        lo = ri(-10, -3)
        k = ri(0, 10)
        v = lo + k
        if v == 0:
            return None
        pic = os_liczbowa(lo, lo + 10, 1, marks=[(v, "?")], labels=[lo, 0, lo + 10] if lo + 10 > 0 else [lo, lo + 10])
        return mcq("Jaka liczba jest w miejscu strzałki?" + pic, s(v), [s(-v), s(v + 1), s(v - 1)], "Liczby na lewo od zera są ujemne. Strzałka wskazuje <b>%s</b>." % s(v))

    def porown():
        a, b = ri(-20, 20), ri(-20, 20)
        if a == b:
            return None
        return mcq("Która liczba jest większa: %s czy %s?" % (s(a), s(b)), s(max(a, b)), [s(min(a, b)), "są równe", s(-max(a, b)) if -max(a, b) != min(a, b) else s(max(a, b) + 1)],
                   "Na osi liczbowej większa jest liczba położona bardziej w prawo: <b>%s</b>." % s(max(a, b)))

    def dod():
        a, b = ri(-15, 15), ri(-15, 15)
        v = a + b
        return mcq("Oblicz: %s + %s" % (s(a), sg(b)), s(v), [s(a - b) if a - b != v else s(v + 2), s(-v) if v else s(1), s(v + 1)],
                   "%s + %s = <b>%s</b>." % (s(a), sg(b), s(v)))

    def odj():
        a, b = ri(-15, 15), ri(-15, 15)
        v = a - b
        return mcq("Oblicz: %s − %s" % (s(a), sg(b)), s(v), [s(a + b) if a + b != v else s(v + 2), s(-v) if v else s(1), s(v - 1)],
                   "Odejmowanie zamieniamy na dodawanie liczby przeciwnej: %s + %s = <b>%s</b>." % (s(a), sg(-b), s(v)))

    def temp():
        a = ri(-12, 5)
        d = ri(2, 12)
        if R.random() < 0.5:
            return mcq("Rano było %s °C, a w południe temperatura wzrosła o %d stopni. Ile stopni było w południe?" % (s(a), d), "%s °C" % s(a + d), ["%s °C" % s(x) for x in (a - d, -(a + d) if a + d else 1, a + d + 1)],
                       "%s + %d = <b>%s °C</b>." % (s(a), d, s(a + d)))
        b = a - d
        return mcq("W dzień było %s °C, a w nocy %s °C. O ile stopni spadła temperatura?" % (s(a), s(b)), "o %d °C" % d, ["o %d °C" % x for x in (abs(a + b) if abs(a + b) != d else d + 2, d + 1, abs(a) + abs(b) + 1 if abs(a) + abs(b) + 1 != d else d + 3)],
                   "%s − %s = <b>%d</b>." % (s(a), sg(b), d))

    def przeciw():
        a = ri(-30, 30)
        if a == 0:
            return None
        return mcq("Jaka liczba jest przeciwna do %s?" % s(a), s(-a), [s(a), s(-a + 1), "0"], "Liczby przeciwne leżą na osi tak samo daleko od zera, po dwóch stronach: <b>%s</b>." % s(-a))

    def mn():
        a, b = ri(-9, 9), ri(-9, 9)
        if 0 in (a, b):
            return None
        v = a * b
        if R.random() < 0.5:
            return mcq("Oblicz: %s · %s" % (s(a), sg(b)), s(v), [s(-v), s(a + b) if a + b != v else s(v + 1), s(v + a)], "Znaki %s, więc wynik jest %s: <b>%s</b>." % ("są takie same" if v > 0 else "są różne", "dodatni" if v > 0 else "ujemny", s(v)))
        return mcq("Oblicz: %s : %s" % (s(v), sg(a)), s(b), [s(-b), s(v - a), s(b + 1)], "Znaki %s, więc wynik jest %s: <b>%s</b>." % ("są takie same" if b > 0 else "są różne", "dodatni" if b > 0 else "ujemny", s(b)))

    def wyr():
        a, b, c = ri(-9, 9), ri(-9, 9), ri(-5, 5)
        if c == 0:
            return None
        v = a - b * c
        return mcq("Oblicz: %s − %s · %s" % (s(a), sg(b), sg(c)), s(v), [s((a - b) * c), s(a + b * c) if a + b * c != v else s(v + 2), s(-v) if v else s(3)],
                   "Najpierw mnożenie: %s · %s = %s. Potem %s − %s = <b>%s</b>." % (s(b), sg(c), s(b * c), s(a), sg(b * c), s(v)))

    if lv == 5:
        sets = [("Oś liczbowa", [(oś, 14), (przeciw, 6)]), ("Porównywanie", [(porown, 20)]), ("Dodawanie", [(dod, 20)]), ("Odejmowanie", [(odj, 20)]), ("Temperatura", [(temp, 20)])]
        slug, title = "liczby-calkowite", "Liczby całkowite"
        std = "Liczby całkowite na osi liczbowej, liczby przeciwne, porównywanie, dodawanie i odejmowanie liczb całkowitych, zmiany temperatury."
        meta = "Darmowe karty pracy z matematyki dla klasy 5: liczby całkowite – oś liczbowa, porównywanie, dodawanie, odejmowanie i temperatura. 100 zadań z odpowiedziami."
    else:
        sets = [("Dodawanie i odejmowanie", [(dod, 10), (odj, 10)]), ("Mnożenie i dzielenie", [(mn, 20)]), ("Kolejność działań", [(wyr, 20)]),
                ("Porównywanie i oś", [(porown, 10), (oś, 10)]), ("Zadania z temperaturą", [(temp, 20)])]
        slug, title = "dzialania-na-liczbach-calkowitych", "Działania na liczbach całkowitych"
        std = "Dodawanie, odejmowanie, mnożenie i dzielenie liczb całkowitych, kolejność działań, zastosowania liczb ujemnych."
        meta = "Darmowe karty pracy z matematyki dla klasy 6: działania na liczbach całkowitych – dodawanie, mnożenie, dzielenie i kolejność działań. 100 zadań z odpowiedziami."
    return unit(slug, "L", title, title, std, meta,
                "Minus razy minus daje plus" if lv > 5 else "Ujemne są na lewo od zera", "Odjąć liczbę to dodać liczbę przeciwną", sets,
                ["Liczby ujemne leżą na osi na lewo od zera. Im bardziej w lewo, tym liczba mniejsza: −8 &lt; −3.",
                 "Odejmowanie zamieniamy na dodawanie liczby przeciwnej: 5 − (−2) = 5 + 2 = 7."] +
                (["Iloczyn i iloraz dwóch liczb o takich samych znakach jest dodatni, a o różnych znakach – ujemny."] if lv > 5 else []),
                [("−4 + 9", ["Od −4 idziemy 9 kroków w prawo."], "5"), ("3 − 8", ["Od 3 idziemy 8 kroków w lewo."], "−5")],
                [["−8 &gt; −3, bo 8 &gt; 3", "−8 leży bardziej w lewo, więc −8 &lt; −3"], ["5 − (−2) = 3", "5 − (−2) = 5 + 2 = 7"]],
                [("Gdzie spotykamy liczby ujemne?", "W temperaturze zimą, na koncie bankowym (debet), na piętrach podziemnych w windzie i w głębokości poniżej poziomu morza."),
                 ("Czy zero jest liczbą dodatnią?", "Nie. Zero nie jest ani dodatnie, ani ujemne.")])


def katy5(lv=5):
    def trojkat():
        a, b = ri(20, 100), ri(20, 100)
        c = 180 - a - b
        if c < 10:
            return None
        return mcq("Dwa kąty trójkąta mają %d° i %d°. Ile ma trzeci kąt?" % (a, b), "%d°" % c, ["%d°" % x for x in (360 - a - b, 90 - a + b if 0 < 90 - a + b < 180 and 90 - a + b != c else c + 10, a + b)],
                   "Suma kątów trójkąta to 180°: 180° − %d° − %d° = <b>%d°</b>." % (a, b, c))

    def przyl():
        a = ri(15, 165)
        return mcq("Kąty przyległe: jeden ma %d°. Ile ma drugi?" % a, "%d°" % (180 - a), ["%d°" % x for x in (a, 90 - a if a < 90 else a - 90 if a != 180 - a + 90 else 45, 360 - a)],
                   "Kąty przyległe razem mają 180°: 180° − %d° = <b>%d°</b>." % (a, 180 - a))

    def wierzch():
        a = ri(15, 165)
        return mcq("Dwie proste się przecinają. Jeden z kątów ma %d°. Ile ma kąt wierzchołkowy do niego?" % a, "%d°" % a, ["%d°" % x for x in (180 - a if 180 - a != a else 100, 360 - a, 90 + a if 90 + a < 180 else a - 10)],
                   "Kąty wierzchołkowe są równe: <b>%d°</b>." % a)

    def czworo():
        a, b, c = ri(50, 130), ri(50, 130), ri(50, 130)
        d = 360 - a - b - c
        if not 20 < d < 200:
            return None
        return mcq("Trzy kąty czworokąta mają %d°, %d° i %d°. Ile ma czwarty kąt?" % (a, b, c), "%d°" % d, ["%d°" % x for x in (180 - (a + b + c) % 180 if 180 - (a + b + c) % 180 != d else d + 20, d + 10, abs(d - 90) or 30)],
                   "Suma kątów czworokąta to 360°: 360° − %d° = <b>%d°</b>." % (a + b + c, d))

    def rown():
        a = ri(20, 80)
        if R.random() < 0.5:
            b = (180 - a) / 2.0
            if b != int(b):
                return None
            return mcq("W trójkącie równoramiennym kąt między ramionami ma %d°. Ile ma każdy kąt przy podstawie?" % a, "%d°" % b, ["%d°" % x for x in (180 - a, a, 90 - a // 2 if 90 - a // 2 != b else b + 5)],
                       "(180° − %d°) : 2 = <b>%d°</b>." % (a, b))
        return mcq("W trójkącie równoramiennym kąt przy podstawie ma %d°. Ile ma kąt między ramionami?" % a, "%d°" % (180 - 2 * a), ["%d°" % x for x in (180 - a, a, 90 - a if 90 - a != 180 - 2 * a else 100)],
                   "180° − 2 · %d° = <b>%d°</b>." % (a, 180 - 2 * a))

    def miara():
        d = ri(15, 170)
        if d in (90,):
            return None
        return mcq("Kąt ma miarę około %d°. Jaki to kąt?" % (d,) + pic_angle(d), "ostry" if d < 90 else "rozwarty", ["rozwarty" if d < 90 else "ostry", "prosty", "pełny"],
                   "Kąt %s 90°, więc jest <b>%s</b>." % ("mniejszy od" if d < 90 else "większy od", "ostry" if d < 90 else "rozwarty"))

    def prost():
        a = ri(10, 80)
        return mcq("W trójkącie prostokątnym jeden kąt ostry ma %d°. Ile ma drugi kąt ostry?" % a, "%d°" % (90 - a), ["%d°" % x for x in (180 - a, 90 + a, a)],
                   "Kąty ostre trójkąta prostokątnego razem mają 90°: 90° − %d° = <b>%d°</b>." % (a, 90 - a))

    sets = [("Kąty przyległe i wierzchołkowe", [(przyl, 10), (wierzch, 10)]), ("Suma kątów trójkąta", [(trojkat, 14), (prost, 6)]), ("Trójkąty równoramienne", [(rown, 20)]),
            ("Kąty czworokąta", [(czworo, 20)]), ("Wszystko razem", [(miara, 8), (trojkat, 4), (przyl, 4), (czworo, 4)])]
    return unit("katy", "G", "Kąty i ich miary", "Kąty",
                "Mierzenie kątów, kąty przyległe i wierzchołkowe, suma kątów trójkąta i czworokąta, kąty w trójkącie równoramiennym i prostokątnym.",
                "Darmowe karty pracy z matematyki dla klasy 5: kąty – przyległe, wierzchołkowe, suma kątów trójkąta i czworokąta. 100 zadań z odpowiedziami.",
                "Trójkąt 180°, czworokąt 360°", "Kąty przyległe razem dają 180°", sets,
                ["Kąty przyległe leżą obok siebie na prostej i razem mają 180°. Kąty wierzchołkowe są naprzeciw siebie i są równe.",
                 "Suma kątów w każdym trójkącie to 180°, a w każdym czworokącie 360°.",
                 "W trójkącie równoramiennym kąty przy podstawie są równe."],
                [("Dwa kąty trójkąta: 50° i 65°. Trzeci?", ["180 − 50 − 65 = 65"], "65°"), ("Kąt przyległy do 112°?", ["180 − 112 = 68"], "68°")],
                [["Suma kątów czworokąta to 180°", "Czworokąt da się podzielić na dwa trójkąty: 2 · 180° = 360°"],
                 ["Kąty wierzchołkowe dają razem 180°", "Kąty wierzchołkowe są równe; 180° dają kąty przyległe"]],
                [("Jak mierzyć kąt kątomierzem?", "Środek kątomierza przyłóż do wierzchołka, a jedną linię zera do ramienia kąta. Odczytaj miarę na skali, która zaczyna się od zera na tym ramieniu."),
                 ("Dlaczego suma kątów trójkąta to 180°?", "Gdy oderwiesz trzy rogi papierowego trójkąta i ułożysz je obok siebie, utworzą kąt półpełny, czyli 180°.")])


def trojkaty_czworokaty(lv=5):
    def rodzaj_b():
        r = ri(0, 2)
        a = ri(3, 12)
        if r == 0:
            return mcq("Trójkąt ma boki %d cm, %d cm i %d cm. Jaki to trójkąt?" % (a, a, a), "równoboczny", ["różnoboczny", "prostokątny", "rozwartokątny"], "Wszystkie boki są równe: trójkąt <b>równoboczny</b>.")
        if r == 1:
            b = ri(2, 2 * a - 1)
            if b == a:
                return None
            return mcq("Trójkąt ma boki %d cm, %d cm i %d cm. Jaki to trójkąt?" % (a, a, b), "równoramienny", ["równoboczny", "różnoboczny", "nie istnieje"], "Dwa boki są równe: trójkąt <b>równoramienny</b>.")
        b, c = ri(3, 12), ri(3, 12)
        if len({a, b, c}) < 3 or a + b <= c or a + c <= b or b + c <= a:
            return None
        return mcq("Trójkąt ma boki %d cm, %d cm i %d cm. Jaki to trójkąt?" % (a, b, c), "różnoboczny", ["równoramienny", "równoboczny", "nie istnieje"], "Każdy bok ma inną długość: trójkąt <b>różnoboczny</b>.")

    def rodzaj_k():
        a = ri(20, 80)
        b = ri(20, 120)
        c = 180 - a - b
        if c <= 0:
            return None
        mx = max(a, b, c)
        v = "ostrokątny" if mx < 90 else "prostokątny" if mx == 90 else "rozwartokątny"
        return mcq("Trójkąt ma kąty %d°, %d° i %d°. Jaki to trójkąt?" % (a, b, c), v, R.sample([x for x in ["ostrokątny", "prostokątny", "rozwartokątny", "równoboczny"] if x != v], 3),
                   "Największy kąt ma %d°, więc trójkąt jest <b>%s</b>." % (mx, v))

    def istnieje():
        a, b = ri(2, 12), ri(2, 12)
        c = ri(1, 25)
        ok = a + b > c and a + c > b and b + c > a
        return mcq("Czy istnieje trójkąt o bokach %d cm, %d cm i %d cm?" % (a, b, c), "tak" if ok else "nie", ["nie" if ok else "tak", "tylko prostokątny", "tylko równoboczny"],
                   "Suma dwóch krótszych boków musi być większa od najdłuższego: %d + %d %s %d. Odpowiedź: <b>%s</b>." % (sorted([a, b, c])[0], sorted([a, b, c])[1], "&gt;" if ok else "≤", max(a, b, c), "tak" if ok else "nie"))

    def czworo():
        rows = [("Czworokąt, który ma dokładnie jedną parę boków równoległych, to…", "trapez"),
                ("Czworokąt, który ma dwie pary boków równoległych, to…", "równoległobok"),
                ("Równoległobok, który ma wszystkie boki równe, to…", "romb"),
                ("Romb, który ma kąty proste, to…", "kwadrat"),
                ("Równoległobok, który ma kąty proste, to…", "prostokąt"),
                ("Czworokąt, którego przekątne są prostopadłe i mają równe długości, a boki są równe, to…", "kwadrat"),
                ("Trapez, który ma równe ramiona, to trapez…", "równoramienny"),
                ("Trapez, który ma kąt prosty, to trapez…", "prostokątny")]
        q, a = ch(rows)
        pool = ["trapez", "równoległobok", "romb", "kwadrat", "prostokąt", "deltoid"] if a not in ("równoramienny", "prostokątny") else ["równoramienny", "prostokątny", "różnoboczny", "rozwartokątny"]
        return mcq(q, a, R.sample([p for p in pool if p != a], 3), "Odpowiedź: <b>%s</b>." % a)

    def obw():
        r = ri(0, 2)
        a = ri(3, 20)
        if r == 0:
            return mcq("Romb ma bok %d cm. Oblicz jego obwód." % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, a * a if a * a != 4 * a else 3 * a, 4 * a + 2)], "4 · %d = <b>%d cm</b>." % (a, 4 * a))
        if r == 1:
            b = ri(3, 20)
            if a == b:
                return None
            return mcq("Równoległobok ma boki %d cm i %d cm. Oblicz jego obwód." % (a, b), "%d cm" % (2 * (a + b)), ["%d cm" % x for x in (a + b, a * b if a * b != 2 * (a + b) else a + b + 1, 2 * a + b)],
                       "2 · %d + 2 · %d = <b>%d cm</b>." % (a, b, 2 * (a + b)))
        b = ri(2, 2 * a - 1)
        if b == a:
            return None
        return mcq("Trójkąt równoramienny ma ramię %d cm i podstawę %d cm. Oblicz jego obwód." % (a, b), "%d cm" % (2 * a + b), ["%d cm" % x for x in (a + 2 * b, a + b, 3 * a if 3 * a != 2 * a + b else 3 * b)],
                   "2 · %d + %d = <b>%d cm</b>." % (a, b, 2 * a + b))

    def kat_czw():
        a = ri(40, 140)
        r = ri(0, 1)
        if r == 0:
            return mcq("W równoległoboku jeden kąt ma %d°. Ile ma kąt sąsiedni?" % a, "%d°" % (180 - a), ["%d°" % x for x in (a, 360 - a, 90 + a if 90 + a < 180 and 90 + a != 180 - a else 45)],
                       "Sąsiednie kąty równoległoboku razem mają 180°: <b>%d°</b>." % (180 - a))
        return mcq("W rombie jeden kąt ma %d°. Ile ma kąt naprzeciw niego?" % a, "%d°" % a, ["%d°" % x for x in (180 - a if 180 - a != a else 100, 360 - a, 90)],
                   "Przeciwległe kąty rombu są równe: <b>%d°</b>." % a)

    sets = [("Rodzaje trójkątów", [(rodzaj_b, 10), (rodzaj_k, 10)]), ("Nierówność trójkąta", [(istnieje, 20)]), ("Czworokąty", [(czworo, 5), (kat_czw, 15)]),
            ("Obwody", [(obw, 20)]), ("Wszystko razem", [(rodzaj_k, 6), (istnieje, 4), (rodzaj_b, 5), (obw, 5)])]
    return unit("trojkaty-i-czworokaty", "G", "Trójkąty i czworokąty", "Trójkąty i czworokąty",
                "Rodzaje trójkątów ze względu na boki i kąty, nierówność trójkąta, własności równoległoboku, rombu, trapezu, prostokąta i kwadratu, obwody wielokątów.",
                "Darmowe karty pracy z matematyki dla klasy 5: trójkąty i czworokąty – rodzaje, nierówność trójkąta, własności i obwody. 100 zadań z odpowiedziami.",
                "Kwadrat to romb i prostokąt", "Najdłuższy bok &lt; suma dwóch pozostałych".replace("&lt;", "<"), sets,
                ["Trójkąty dzielimy ze względu na boki (różnoboczne, równoramienne, równoboczne) i ze względu na kąty (ostrokątne, prostokątne, rozwartokątne).",
                 "Trójkąt istnieje tylko wtedy, gdy suma dwóch krótszych boków jest większa od najdłuższego boku.",
                 "Równoległobok ma dwie pary boków równoległych, trapez – co najmniej jedną. Romb to równoległobok o równych bokach."],
                [("Czy istnieje trójkąt 3 cm, 4 cm, 8 cm?", ["3 + 4 = 7, a 7 &lt; 8"], "nie"), ("W równoległoboku kąt 70°. Kąt sąsiedni?", ["180 − 70 = 110"], "110°")],
                [["Kwadrat nie jest rombem", "Kwadrat ma równe boki, więc jest też rombem"], ["Trójkąt 2, 3, 5 istnieje", "2 + 3 = 5, a suma musi być większa od 5"]],
                [("Czym różni się romb od kwadratu?", "Oba mają wszystkie boki równe, ale tylko kwadrat ma kąty proste."),
                 ("Jak sprawdzić, czy z trzech patyczków zbuduję trójkąt?", "Dodaj długości dwóch krótszych. Jeśli suma jest większa od najdłuższego, trójkąt powstanie.")])


def pole_wielokatow(lv=5):
    def tr():
        a, h = ri(2, 20), ri(2, 16)
        if a * h % 2:
            h += 1
        v = a * h // 2
        return mcq("Trójkąt ma podstawę %d cm i wysokość %d cm. Oblicz jego pole." % (a, h), "%d cm²" % v, ["%d cm²" % x for x in (a * h, a + h, v + a)], "P = a · h : 2 = %d · %d : 2 = <b>%d cm²</b>." % (a, h, v))

    def rown():
        a, h = ri(2, 20), ri(2, 15)
        v = a * h
        return mcq("Równoległobok ma bok %d cm i wysokość opuszczoną na ten bok %d cm. Oblicz pole." % (a, h), "%d cm²" % v, ["%d cm²" % x for x in (v // 2 if v % 2 == 0 else v + 1, 2 * (a + h), v + h)],
                   "P = a · h = %d · %d = <b>%d cm²</b>." % (a, h, v))

    def romb():
        e, f = ri(2, 16), ri(2, 16)
        if e * f % 2:
            f += 1
        v = e * f // 2
        return mcq("Romb ma przekątne %d cm i %d cm. Oblicz jego pole." % (e, f), "%d cm²" % v, ["%d cm²" % x for x in (e * f, e + f, 2 * (e + f))], "P = e · f : 2 = %d · %d : 2 = <b>%d cm²</b>." % (e, f, v))

    def trapez():
        a, b, h = ri(4, 20), ri(2, 15), ri(2, 12)
        if a == b:
            return None
        if (a + b) * h % 2:
            h += 1
        v = (a + b) * h // 2
        return mcq("Trapez ma podstawy %d cm i %d cm oraz wysokość %d cm. Oblicz pole." % (a, b, h), "%d cm²" % v, ["%d cm²" % x for x in ((a + b) * h, a * b * h // 2 if a * b * h % 2 == 0 and a * b * h // 2 != v else v + h, (a + b + h))],
                   "P = (a + b) · h : 2 = (%d + %d) · %d : 2 = <b>%d cm²</b>." % (a, b, h, v))

    def wys():
        a, h = ri(2, 15), ri(2, 15)
        if a * h % 2:
            a += 1
        P = a * h // 2
        return mcq("Pole trójkąta wynosi %d cm², a podstawa ma %d cm. Ile wynosi wysokość?" % (P, a), "%d cm" % h, ["%d cm" % x for x in (P // a if P % a == 0 and P // a != h else h + 2, h * 2, P - a if P - a > 0 and P - a != h else h + 1)],
                   "h = 2 · P : a = 2 · %d : %d = <b>%d cm</b>." % (P, a, h))

    def jednostki():
        r = ri(0, 3)
        k = ri(2, 9)
        rows = [("Ile cm² ma %d dm²?" % k, "%d cm²" % (100 * k), ["%d cm²" % x for x in (10 * k, 1000 * k, k)]),
                ("Ile dm² ma %d m²?" % k, "%d dm²" % (100 * k), ["%d dm²" % x for x in (10 * k, 1000 * k, k)]),
                ("Ile m² ma %d ha?" % k, "%s m²" % num(10000 * k), ["%s m²" % num(x) for x in (100 * k, 1000 * k, 100000 * k)]),
                ("Ile mm² ma %d cm²?" % k, "%d mm²" % (100 * k), ["%d mm²" % x for x in (10 * k, 1000 * k, k)])]
        q, a, w = rows[r]
        return mcq(q, a, w, "Jednostka długości 10 razy większa daje jednostkę pola 100 razy większą. Odpowiedź: <b>%s</b>." % a)

    def slowne():
        a, h = ri(4, 20) * 2, ri(3, 12)
        r = ri(0, 1)
        if r == 0:
            return mcq("Działka ma kształt trapezu o podstawach %d m i %d m oraz wysokości %d m. Ile ma metrów kwadratowych?" % (a + 10, a, h * 2), "%s m²" % num((2 * a + 10) * h), ["%s m²" % num(x) for x in ((2 * a + 10) * h * 2, a * h, (2 * a + 10) * h + 10)],
                       "(%d + %d) · %d : 2 = <b>%s m²</b>." % (a + 10, a, h * 2, num((2 * a + 10) * h)))
        return mcq("Żagiel ma kształt trójkąta o podstawie %d dm i wysokości %d dm. Ile dm² materiału potrzeba?" % (a, h), "%d dm²" % (a * h // 2), ["%d dm²" % x for x in (a * h, a + h, a * h // 2 + h)],
                   "%d · %d : 2 = <b>%d dm²</b>." % (a, h, a * h // 2))

    sets = [("Pole trójkąta", [(tr, 14), (wys, 6)]), ("Pole równoległoboku i rombu", [(rown, 10), (romb, 10)]), ("Pole trapezu", [(trapez, 20)]),
            ("Jednostki pola", [(jednostki, 10), (wys, 10)]), ("Zadania z treścią", [(slowne, 14), (tr, 3), (trapez, 3)])]
    return unit("pole-wielokatow", "G", "Pola wielokątów", "Pole wielokątów",
                "Obliczanie pól trójkąta, równoległoboku, rombu i trapezu, wyznaczanie wysokości z pola, zamiana jednostek pola.",
                "Darmowe karty pracy z matematyki dla klasy 5: pola wielokątów – trójkąt, równoległobok, romb i trapez, jednostki pola. 100 zadań z odpowiedziami.",
                "Trójkąt to pół równoległoboku", "P trójkąta = a · h : 2", sets,
                ["Pole równoległoboku to podstawa razy wysokość: P = a · h. Trójkąt to połowa równoległoboku, więc P = a · h : 2.",
                 "Pole rombu możemy liczyć z przekątnych: P = e · f : 2. Pole trapezu: P = (a + b) · h : 2."],
                [("Trapez: a = 8 cm, b = 4 cm, h = 5 cm", ["(8 + 4) · 5 : 2 = 30"], "30 cm²"), ("Trójkąt: a = 9 cm, h = 4 cm", ["9 · 4 : 2 = 18"], "18 cm²")],
                [["Pole trójkąta = a · h", "Trzeba jeszcze podzielić przez 2"], ["Wysokość to dowolny bok", "Wysokość jest prostopadła do podstawy"]],
                [("Co to jest wysokość figury?", "To odcinek prostopadły do podstawy, poprowadzony z przeciwległego wierzchołka lub boku."),
                 ("Ile m² ma hektar?", "1 ha = 10 000 m², tyle co kwadrat o boku 100 m.")])


def prostopadloscian(lv=5):
    def obj():
        a, b, c = ri(2, 12), ri(2, 10), ri(2, 10)
        v = a * b * c
        return mcq("Prostopadłościan ma wymiary %d cm, %d cm i %d cm. Oblicz jego objętość." % (a, b, c), "%s cm³" % num(v), ["%s cm³" % num(x) for x in (a + b + c, 2 * (a * b + b * c + a * c), v + a * b)],
                   "V = a · b · c = %d · %d · %d = <b>%s cm³</b>." % (a, b, c, num(v)))

    def pole():
        a, b, c = ri(2, 10), ri(2, 10), ri(2, 10)
        v = 2 * (a * b + b * c + a * c)
        return mcq("Prostopadłościan ma wymiary %d cm, %d cm i %d cm. Oblicz pole jego powierzchni." % (a, b, c), "%d cm²" % v, ["%d cm²" % x for x in (a * b * c if a * b * c != v else v + 2, a * b + b * c + a * c, 6 * a * b)],
                   "P = 2 · (%d · %d + %d · %d + %d · %d) = <b>%d cm²</b>." % (a, b, b, c, a, c, v))

    def szescian():
        a = ri(2, 12)
        if R.random() < 0.5:
            return mcq("Sześcian ma krawędź %d cm. Oblicz jego objętość." % a, "%s cm³" % num(a ** 3), ["%s cm³" % num(x) for x in (3 * a, a * a, 6 * a * a)], "V = %d · %d · %d = <b>%s cm³</b>." % (a, a, a, num(a ** 3)))
        return mcq("Sześcian ma krawędź %d cm. Oblicz pole jego powierzchni." % a, "%d cm²" % (6 * a * a), ["%d cm²" % x for x in (4 * a * a, a ** 3 if a ** 3 != 6 * a * a else 12 * a, 6 * a)],
                   "Sześcian ma 6 kwadratowych ścian: 6 · %d · %d = <b>%d cm²</b>." % (a, a, 6 * a * a))

    def bud():
        rows = [("Ile ścian ma prostopadłościan?", "6"), ("Ile krawędzi ma prostopadłościan?", "12"), ("Ile wierzchołków ma prostopadłościan?", "8"),
                ("Ile krawędzi wychodzi z jednego wierzchołka sześcianu?", "3"), ("Ile ścian sześcianu jest kwadratami?", "6"), ("Ile par ścian równoległych ma prostopadłościan?", "3"),
                ("Ile krawędzi ma sześcian?", "12"), ("Ile wierzchołków ma sześcian?", "8")]
        q, a = ch(rows)
        return mcq(q, a, [x for x in ("3", "4", "6", "8", "12", "24") if x != a][:3] if a not in ("3", "4") else ["6", "8", "12"], "Odpowiedź: <b>%s</b>." % a)

    def krawedzie():
        a, b, c = ri(2, 15), ri(2, 15), ri(2, 15)
        v = 4 * (a + b + c)
        return mcq("Prostopadłościan ma wymiary %d cm, %d cm i %d cm. Ile wynosi suma długości wszystkich krawędzi?" % (a, b, c), "%d cm" % v, ["%d cm" % x for x in (a + b + c, 2 * (a + b + c), 12 * a if 12 * a != v else v + 4)],
                   "Każda z trzech długości występuje 4 razy: 4 · (%d + %d + %d) = <b>%d cm</b>." % (a, b, c, v))

    def litry():
        a, b, c = ri(2, 9) * 10, ri(2, 6) * 10, ri(2, 6) * 10
        v = a * b * c
        return mcq("Akwarium ma wymiary %d cm, %d cm i %d cm. Ile litrów wody się w nim zmieści? (1 l = 1 dm³ = 1000 cm³)" % (a, b, c), "%s l" % num(v // 1000), ["%s l" % num(x) for x in (v // 100, v // 10000 if v // 10000 else v // 1000 + 1, v // 1000 + 10)],
                   "V = %s cm³ = <b>%s l</b>." % (num(v), num(v // 1000)))

    def jedn():
        k = ri(2, 9)
        rows = [("Ile cm³ ma %d dm³?" % k, "%s cm³" % num(1000 * k), ["%s cm³" % num(x) for x in (100 * k, 10 * k, 10000 * k)]),
                ("Ile litrów ma %d dm³?" % k, "%d l" % k, ["%d l" % x for x in (10 * k, 100 * k, 1000 * k)]),
                ("Ile ml ma %d l?" % k, "%s ml" % num(1000 * k), ["%s ml" % num(x) for x in (100 * k, 10 * k, 10000 * k)]),
                ("Ile dm³ ma %d m³?" % k, "%s dm³" % num(1000 * k), ["%s dm³" % num(x) for x in (100 * k, 10 * k, 10000 * k)])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Jednostka długości 10 razy większa daje jednostkę objętości 1000 razy większą. Odpowiedź: <b>%s</b>." % a)

    sets = [("Budowa brył", [(bud, 6), (krawedzie, 14)]), ("Pole powierzchni", [(pole, 14), (szescian, 6)]), ("Objętość", [(obj, 14), (szescian, 6)]),
            ("Jednostki objętości", [(jedn, 10), (litry, 10)]), ("Zadania z treścią", [(litry, 8), (obj, 6), (pole, 6)])]
    return unit("prostopadloscian-i-szescian", "G", "Prostopadłościan i sześcian", "Prostopadłościan i sześcian",
                "Budowa prostopadłościanu i sześcianu, siatki, suma krawędzi, pole powierzchni, objętość i jednostki objętości (cm³, dm³, m³, l, ml).",
                "Darmowe karty pracy z matematyki dla klasy 5: prostopadłościan i sześcian – krawędzie, pole powierzchni, objętość i litry. 100 zadań z odpowiedziami.",
                "V = a · b · c", "1 l = 1 dm³ = 1000 cm³", sets,
                ["Prostopadłościan ma 6 ścian, 12 krawędzi i 8 wierzchołków. Sześcian to prostopadłościan, którego wszystkie ściany są kwadratami.",
                 "Pole powierzchni to suma pól wszystkich ścian: P = 2ab + 2bc + 2ac. Objętość to V = a · b · c.",
                 "1 litr to objętość sześcianu o krawędzi 10 cm, czyli 1 dm³ = 1000 cm³."],
                [("Prostopadłościan 5 cm × 3 cm × 2 cm", ["V = 5 · 3 · 2 = 30 cm³", "P = 2 · (15 + 6 + 10) = 62 cm²"], "30 cm³ i 62 cm²")],
                [["Objętość zapisuję w cm²", "Objętość zapisujemy w cm³"], ["1 dm³ = 100 cm³", "1 dm³ = 10 · 10 · 10 = 1000 cm³"]],
                [("Do czego przydaje się objętość?", "Do obliczania, ile wody zmieści akwarium albo basen, ile ziemi potrzeba do skrzynki lub ile miejsca zajmie paczka."),
                 ("Ile litrów to metr sześcienny?", "1 m³ = 1000 dm³ = 1000 litrów.")])


def skala(lv=5):
    def mapa():
        s = ch([1000, 10000, 50000, 100000, 200000, 500000, 1000000])
        cm = ri(2, 15)
        real_cm = s * cm
        if real_cm >= 100000:
            v = "%s km" % dec(real_cm / 100000.0)
        else:
            v = "%s m" % num(real_cm // 100)
        w1 = "%s km" % dec(real_cm / 10000.0) if real_cm >= 100000 else "%s m" % num(real_cm // 10)
        w2 = "%s km" % dec(real_cm / 1000000.0) if real_cm >= 100000 else "%s m" % num(real_cm // 1000) if real_cm // 1000 else "%d cm" % real_cm
        w3 = "%s km" % dec(real_cm / 100000.0 + 1) if real_cm >= 100000 else "%s m" % num(real_cm // 100 + 10)
        return mcq("Na mapie w skali 1 : %s odległość między miastami wynosi %d cm. Jaka to odległość w rzeczywistości?" % (num(s), cm), v, [w1, w2, w3],
                   "1 cm na mapie to %s cm w terenie. %d · %s cm = %s cm = <b>%s</b>." % (num(s), cm, num(s), num(real_cm), v))

    def na_mape():
        s = ch([100000, 200000, 500000, 1000000])
        cmv = ri(2, 12)
        km = s * cmv // 100000
        return mcq("Dwa miasta dzieli %s km. Ile centymetrów to będzie na mapie w skali 1 : %s?" % (num(km), num(s)), "%d cm" % cmv, ["%d cm" % x for x in (cmv * 10, cmv * 100, cmv + 1)],
                   "1 cm na mapie to %s km. %s : %s = <b>%d cm</b>." % (dec(s / 100000.0), num(km), dec(s / 100000.0), cmv))

    def plan():
        s = ch([50, 100, 200])
        a, b = ri(2, 9), ri(2, 9)
        if R.random() < 0.5:
            return mcq("Na planie w skali 1 : %d pokój ma wymiary %d cm na %d cm. Jakie wymiary ma w rzeczywistości?" % (s, a, b), "%s m na %s m" % (dec(a * s / 100.0), dec(b * s / 100.0)),
                       ["%s m na %s m" % (dec(a * s / 10.0), dec(b * s / 10.0)), "%d m na %d m" % (a, b), "%s m na %s m" % (dec(a * s / 1000.0), dec(b * s / 1000.0))],
                       "%d cm · %d = %d cm = %s m. Podobnie drugi wymiar. Wynik: <b>%s m na %s m</b>." % (a, s, a * s, dec(a * s / 100.0), dec(a * s / 100.0), dec(b * s / 100.0)))
        return mcq("Jaka skala oznacza, że 1 cm na planie to %d m w rzeczywistości?" % (s // 100) if s >= 100 else "Jaka skala oznacza, że 1 cm na planie to 50 cm w rzeczywistości?",
                   "1 : %d" % s, ["1 : %d" % x for x in (s // 10 if s >= 100 else 5, s * 10, s * 100)], "%s = %d cm, więc skala to <b>1 : %d</b>." % ("%d m" % (s // 100) if s >= 100 else "50 cm", s, s))

    def powieksz():
        k = ch([2, 3, 4, 5, 10])
        a = ri(1, 9)
        return mcq("Rysunek owada wykonano w skali %d : 1. Na rysunku owad ma %d cm. Ile ma w rzeczywistości?" % (k, a * k), "%d cm" % a, ["%d cm" % x for x in (a * k * k, a * k, a + k)],
                   "Skala %d : 1 oznacza powiększenie %d razy: %d : %d = <b>%d cm</b>." % (k, k, a * k, k, a))

    def kmcm():
        k = ch([1, 2, 5, 10, 25, 50])
        cmv = k * 100000
        return mcq("Ile centymetrów ma %d km?" % k, "%s cm" % num(cmv), ["%s cm" % num(x) for x in (cmv // 10, cmv // 100, cmv * 10)], "1 km = 1000 m = 100 000 cm, więc <b>%s cm</b>." % num(cmv))

    sets = [("Odległości na mapie", [(mapa, 20)]), ("Z terenu na mapę", [(na_mape, 16), (kmcm, 4)]), ("Plany", [(plan, 20)]), ("Powiększenia", [(powieksz, 18), (kmcm, 2)]),
            ("Wszystko razem", [(mapa, 7), (na_mape, 6), (plan, 7)])]
    return unit("skala-i-plan", "M", "Skala, plan i mapa", "Skala i plan",
                "Obliczanie odległości rzeczywistych na podstawie mapy i planu w skali, wyznaczanie odległości na mapie, odczytywanie skali, powiększenia i pomniejszenia.",
                "Darmowe karty pracy z matematyki dla klasy 5: skala, plan i mapa – odległości na mapie i w terenie, plan mieszkania. 100 zadań z odpowiedziami.",
                "1 : 100 000 – 1 cm to 1 km", "Skala mówi, ile razy pomniejszono", sets,
                ["Skala 1 : 1000 oznacza, że 1 cm na mapie to 1000 cm, czyli 10 m w terenie.",
                 "Skala 1 : 100 000 oznacza, że 1 cm na mapie to 100 000 cm, czyli 1 km.",
                 "Skala 5 : 1 oznacza powiększenie: obraz jest 5 razy większy od rzeczywistości."],
                [("Mapa 1 : 200 000, odcinek 6 cm", ["1 cm to 2 km", "6 · 2 = 12"], "12 km")],
                [["1 : 1000 – 1 cm to 1000 m", "1 cm to 1000 cm, czyli 10 m"], ["1 km = 1000 cm", "1 km = 100 000 cm"]],
                [("Gdzie używa się skali?", "Na mapach turystycznych i samochodowych, w planach mieszkań, na rysunkach technicznych i w modelach pociągów czy samolotów."),
                 ("Jak szybko przeliczyć skalę mapy?", "Skreśl pięć zer z mianownika skali: 1 : 300 000 oznacza, że 1 cm to 3 km.")])


def diagramy(lv=5):
    LAB = [("Pn", "Wt", "Śr", "Cz", "Pt"), ("I", "II", "III", "IV", "V"), ("Ania", "Bartek", "Celina", "Darek", "Ewa")]

    def slupek():
        labs = ch(LAB)
        k = ri(4, 5)
        step = ch([1, 2, 5, 10])
        data = [(labs[i], ri(1, 9) * step) for i in range(k)]
        if len({v for _, v in data}) < k:
            return None
        pic = slupki(data, "", step)
        r = ri(0, 2)
        vals = [v for _, v in data]
        if r == 0:
            i = ri(0, k - 1)
            return mcq("Diagram pokazuje liczbę przeczytanych książek. Ile wynosi wartość dla „%s”?" % data[i][0] + pic, num(data[i][1]), nums([v for v in vals if v != data[i][1]]),
                       "Odczytujemy wysokość słupka: <b>%s</b>." % num(data[i][1]))
        if r == 1:
            mx = max(data, key=lambda x: x[1])
            return mcq("Diagram pokazuje liczbę przeczytanych książek. Dla którego słupka wartość jest największa?" + pic, mx[0], [l for l, _ in data if l != mx[0]], "Najwyższy słupek: <b>%s</b>." % mx[0])
        return mcq("Diagram pokazuje liczbę przeczytanych książek. Ile wynosi suma wszystkich wartości?" + pic, num(sum(vals)), nums([sum(vals) + step, sum(vals) - step, max(vals) * k]),
                   "%s = <b>%s</b>." % (" + ".join(nums(vals)), num(sum(vals))))

    def srednia():
        k = ri(3, 6)
        vals = [ri(1, 20) for _ in range(k)]
        s = sum(vals)
        if s % k:
            vals[-1] += k - s % k
            s = sum(vals)
        v = s // k
        return mcq("Oblicz średnią arytmetyczną liczb: %s." % ", ".join(nums(vals)), num(v), nums([s, v + 1, (max(vals) + min(vals)) // 2 if (max(vals) + min(vals)) // 2 != v else v - 1]),
                   "Suma: %d, liczb: %d. %d : %d = <b>%d</b>." % (s, k, s, k, v))

    def oceny():
        k = ri(4, 6)
        vals = [ri(2, 6) for _ in range(k)]
        s = sum(vals)
        v = round(s / float(k), 2)
        if abs(v * k - s) > 1e-9:
            return None
        return mcq("Oceny Kuby z matematyki to: %s. Jaka jest średnia ocen?" % ", ".join(map(str, vals)), dec(v), [dec(round(v + 0.5, 2)), dec(round(s / float(k + 1), 2)), dec(max(vals))],
                   "%d : %d = <b>%s</b>." % (s, k, dec(v)))

    def brak():
        k = ri(3, 5)
        avg = ri(4, 15)
        vals = [ri(1, 2 * avg) for _ in range(k - 1)]
        last = avg * k - sum(vals)
        if last <= 0:
            return None
        return mcq("Średnia %d liczb wynosi %d. Znane liczby to %s. Jaka jest ostatnia liczba?" % (k, avg, ", ".join(nums(vals))), num(last), nums([avg, last + k, avg * (k - 1) - sum(vals) if avg * (k - 1) - sum(vals) > 0 else last + 1]),
                   "Suma wszystkich: %d · %d = %d. %d − %d = <b>%d</b>." % (avg, k, avg * k, avg * k, sum(vals), last))

    def tabela():
        t = [ri(2, 25) for _ in range(4)]
        names = ["pociąg", "autobus", "rower", "pieszo"]
        rows = "".join("<tr><td>%s</td><td>%d</td></tr>" % (n, v) for n, v in zip(names, t))
        tab = "<table class='sn-table' style='width:auto'><thead><tr><th>Jak uczniowie docierają do szkoły</th><th>Liczba uczniów</th></tr></thead><tbody>%s</tbody></table>" % rows
        r = ri(0, 1)
        if r == 0:
            return mcq("Ilu uczniów razem odpowiedziało na pytanie?" + tab, num(sum(t)), nums([sum(t) + 1, sum(t) - t[0], max(t) * 4]), "%s = <b>%d</b>." % (" + ".join(map(str, t)), sum(t)))
        i, j = R.sample(range(4), 2)
        if t[i] == t[j]:
            return None
        return mcq("O ilu uczniów więcej wybrało „%s” niż „%s”?" % (names[i], names[j]) + tab if t[i] > t[j] else "O ilu uczniów mniej wybrało „%s” niż „%s”?" % (names[i], names[j]) + tab,
                   num(abs(t[i] - t[j])), nums([t[i] + t[j], abs(t[i] - t[j]) + 1, max(t[i], t[j])]), "%d − %d = <b>%d</b>." % (max(t[i], t[j]), min(t[i], t[j]), abs(t[i] - t[j])))

    sets = [("Diagramy słupkowe", [(slupek, 20)]), ("Tabele", [(tabela, 20)]), ("Średnia arytmetyczna", [(srednia, 20)]), ("Średnia ocen", [(oceny, 10), (brak, 10)]),
            ("Wszystko razem", [(slupek, 7), (tabela, 7), (srednia, 6)])]
    return unit("diagramy-i-srednia", "D", "Diagramy, tabele i średnia arytmetyczna", "Diagramy i średnia",
                "Odczytywanie danych z tabel i diagramów słupkowych, porównywanie danych, obliczanie średniej arytmetycznej.",
                "Darmowe karty pracy z matematyki dla klasy %d: diagramy słupkowe, tabele i średnia arytmetyczna. 100 zadań z odpowiedziami." % lv,
                "Średnia = suma : liczba danych", "Słupek pokazuje wartość", sets,
                ["Na diagramie słupkowym wysokość słupka pokazuje wartość. Najpierw sprawdź, ile znaczy jedna kratka na osi.",
                 "Średnia arytmetyczna to suma wszystkich liczb podzielona przez to, ile jest liczb."],
                [("Średnia z 4, 7, 10", ["4 + 7 + 10 = 21", "21 : 3 = 7"], "7")],
                [["Dzielę sumę przez 10", "Sumę dzielimy przez liczbę danych"], ["Nie sprawdzam skali na diagramie", "Jedna kratka może oznaczać 2, 5 albo 10"]],
                [("Do czego służy średnia?", "Średnia pokazuje typową wartość: średnia ocen, średnia temperatura miesiąca, średni czas dojazdu."),
                 ("Czy średnia musi być jedną z danych?", "Nie. Średnia z 2 i 5 to 3,5, choć takiej liczby wśród danych nie ma.")])


def units(lv):
    if lv == 4:
        return [liczby_naturalne, system_rzymski, dzialania_pisemne, kolejnosc, ulamki_zwykle, lambda: ulamki_dziesietne(4), katy_i_figury, obwod_pole,
                jednostki, kalendarz_czas]
    return [podzielnosc, ulamki_dzialania, lambda: ulamki_dziesietne(5), lambda: liczby_calkowite(5), katy5, trojkaty_czworokaty, pole_wielokatow,
            prostopadloscian, skala, lambda: diagramy(5)]
