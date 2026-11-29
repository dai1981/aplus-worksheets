# -*- coding: utf-8 -*-
"""Polska / matematyka, klasy 1–3（edukacja wczesnoszkolna）: liczby, dodawanie i odejmowanie, mnożenie i dzielenie,
pieniądze, zegar i kalendarz, mierzenie, figury, zadania tekstowe. Każdy temat to funkcja klasy (lv 1–3)."""
from pl_common import (num, dec, zl, u, pl, npl, slownie, mcq, NB, Kids, wrap, text, line, table, hm,
                       os_liczbowa, klocki, pisemnie, zegar, slupki, INK, GREEN, FILL, RED, BLUE)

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


RZ = ["jedności", "dziesiątek", "setek", "tysięcy"]
# rzeczy: (1, 2–4, 5+)
RZECZY = [("jabłko", "jabłka", "jabłek"), ("cukierek", "cukierki", "cukierków"), ("naklejka", "naklejki", "naklejek"),
          ("kredka", "kredki", "kredek"), ("książka", "książki", "książek"), ("kasztan", "kasztany", "kasztanów"),
          ("piłka", "piłki", "piłek"), ("balon", "balony", "balonów"), ("muszelka", "muszelki", "muszelek"),
          ("znaczek", "znaczki", "znaczków"), ("kulka", "kulki", "kulek"), ("klocek", "klocki", "klocków"),
          ("gruszka", "gruszki", "gruszek"), ("karta", "karty", "kart"), ("orzech", "orzechy", "orzechów")]


def thing():
    return ch(RZECZY)


# ============================================================ Liczby
LT = {1: 20, 2: 100, 3: 1000}
LSLUG = {1: "liczby-do-20", 2: "liczby-do-100", 3: "liczby-do-1000"}


def liczby(lv):
    N = LT[lv]

    def rn():
        return ri(1, 20) if lv == 1 else ri(11, 99) if lv == 2 else ri(101, 999)

    def rzad():
        n = rn()
        s = str(n)
        i = ri(0, len(s) - 1)
        p = len(s) - 1 - i
        d = int(s[i])
        if s.count(s[i]) > 1:
            return None
        wrong = [int(c) for c in s if c != s[i]] + [n // 10 ** p, d * 10 ** p]
        return mcq("Jaka cyfra stoi w rzędzie %s w liczbie <b>%s</b>?" % (RZ[p], num(n)), str(d), [str(w) for w in wrong if w != d] + [str((d + 1) % 10)],
                   "Rząd %s to %s cyfra od prawej. W liczbie %s jest to <b>%d</b>." % (RZ[p], ["pierwsza", "druga", "trzecia"][p], num(n), d))

    def ile_dz():
        n = rn()
        if lv == 1:
            n = ri(10, 20)
            d, j = divmod(n, 10)
            return mcq("Ile dziesiątek i ile jedności ma liczba <b>%d</b>?" % n, "%d dziesiątka i %d jedności" % (d, j) if d == 1 else "%d dziesiątki i %d jedności" % (d, j),
                       ["%d dziesiątki i %d jedności" % (j, d) if j > 1 else "%d dziesiątka i %d jedności" % (j, d), "%d dziesiątek" % n, "0 dziesiątek i %d jedności" % n],
                       "%d = %d + %d, czyli <b>%d dziesiątka i %d jedności</b>." % (n, 10 * d, j, d, j))
        s, h, t, e = n, n // 100, n // 10 % 10, n % 10
        w = [h * 100 + e * 10 + t, int(str(n)[::-1]), h + t + e, n + 10]
        pic = klocki(h, t, e) if lv == 3 and h <= 4 else klocki(0, t, e) if lv == 2 else ""
        if lv == 2:
            n = 10 * t + e
            w = [e * 10 + t, t + e, n + 10, n - 1]
        if not pic:
            return None
        return mcq("Jaką liczbę pokazują klocki?" + pic, num(n), nums([x for x in w if x != n and x > 0]),
                   "Liczymy setki, dziesiątki i jedności: <b>%s</b>." % num(n))

    def wieksza():
        a = rn()
        b = int(str(a)[::-1]) if str(a)[-1] != "0" else a + ri(1, 9)
        if a == b or b > N or b < 1:
            b = a + ch([-1, 1]) * ri(1, 9)
        if a == b or not (0 < b <= N):
            return None
        if R.random() < 0.5:
            return mcq("Która liczba jest <b>większa</b>: %s czy %s?" % (num(a), num(b)), num(max(a, b)), [num(min(a, b)), "obie są równe", num(max(a, b) + 1)],
                       "Porównujemy najpierw cyfry z lewej strony. Większa jest liczba <b>%s</b>." % num(max(a, b)))
        return mcq("Która liczba jest <b>mniejsza</b>: %s czy %s?" % (num(a), num(b)), num(min(a, b)), [num(max(a, b)), "obie są równe", num(min(a, b) - 1) if min(a, b) > 1 else num(max(a, b) + 1)],
                   "Mniejsza jest liczba <b>%s</b>." % num(min(a, b)))

    def znak():
        a, b = rn(), rn()
        if R.random() < 0.2:
            b = a
        s = "&lt;" if a < b else "&gt;" if a > b else "="
        word = "mniejsze od" if a < b else "większe od" if a > b else "równe"
        return mcq("Jaki znak wstawić? %s ☐ %s" % (num(a), num(b)), s, [x for x in ("&lt;", "&gt;", "=", "+") if x != s],
                   "%s jest %s %s, więc %s %s %s." % (num(a), word, num(b), num(a), s, num(b)))

    def sasiad():
        n = rn()
        st = ch([1, 2]) if lv == 1 else ch([1, 10])
        if lv == 3:
            st = ch([1, 10, 100])
        if R.random() < 0.5:
            v = n + st
            if v > N:
                return None
            return mcq("Jaka liczba jest o <b>%s większa</b> od %s?" % (num(st), num(n)), num(v), nums([n - st, n + st + 1, n + 10 * st if st < 100 else n + 1]),
                       "%s + %s = <b>%s</b>." % (num(n), num(st), num(v)))
        v = n - st
        if v < 1:
            return None
        return mcq("Jaka liczba jest o <b>%s mniejsza</b> od %s?" % (num(st), num(n)), num(v), nums([n + st, v - 1, n - 2 * st if n - 2 * st > 0 else v + 2]),
                   "%s − %s = <b>%s</b>." % (num(n), num(st), num(v)))

    def ciag():
        st = ch([1, 2, 3]) if lv == 1 else ch([2, 5, 10]) if lv == 2 else ch([10, 20, 50, 100])
        a = ri(0, 8) if lv == 1 else ri(1, 9) if lv == 2 else ri(1, 9) * 10 + ch([0, 5])
        seq = [a + i * st for i in range(4)]
        v = seq[-1] + st
        if v > N:
            return None
        if R.random() < 0.4:
            seq = seq[::-1]
            v = seq[-1] - st
            if v < 0:
                return None
            return mcq("Jaka liczba będzie następna? %s, …" % ", ".join(nums(seq)), num(v), nums([v + 2 * st, seq[-1] + st, v - 1 if v > 0 else v + 1]),
                       "Za każdym razem odejmujemy %d: %s − %d = <b>%s</b>." % (st, num(seq[-1]), st, num(v)))
        return mcq("Jaka liczba będzie następna? %s, …" % ", ".join(nums(seq)), num(v), nums([v + 1, v + st, seq[-1] + 1 if st > 1 else v + 2]),
                   "Za każdym razem dodajemy %d: %s + %d = <b>%s</b>." % (st, num(seq[-1]), st, num(v)))

    def os_():
        lo, step = (ch([0, 5, 10]), 1) if lv == 1 else (ri(0, 9) * 10, 1) if lv == 2 else (ri(0, 9) * 100, 10)
        if lv == 2 and R.random() < 0.5:
            lo, step = 0, 10
        hi = lo + 10 * step
        k = ri(1, 9)
        if k == 5:
            return None
        v = lo + k * step
        pic = os_liczbowa(lo, hi, step, marks=[(v, "?")], labels=[lo, lo + 5 * step, hi])
        return mcq("Jaka liczba jest w miejscu strzałki?" + pic, num(v), nums([lo + (10 - k) * step, v + step, v - step, lo + k]),
                   "Jedna kreska to %s. Strzałka jest %s za liczbą %s: <b>%s</b>." % (num(step), npl(k, "kreska", "kreski", "kresek"), num(lo), num(v)))

    def slow():
        n = rn() if lv > 1 else ri(1, 20)
        s = str(n)
        sw = int(s[::-1]) if len(s) == 2 and s[1] != "0" and s[0] != s[1] else n + 1
        if R.random() < 0.5:
            return mcq("Zapisz cyframi: <b>%s</b>." % slownie(n), num(n), nums([sw, n + 10 if n + 10 <= N else n - 10, n + 1]),
                       "%s to <b>%s</b>." % (cap(slownie(n)), num(n)))
        return mcq("Jak przeczytać liczbę <b>%s</b>?" % num(n), slownie(n), [slownie(sw), slownie(n + 1), slownie(n - 1)],
                   "%s czytamy: <b>%s</b>." % (num(n), slownie(n)))

    def rozklad():
        if lv == 1:
            return None
        n = rn()
        s = str(n)
        parts = [int(c) * 10 ** (len(s) - 1 - i) for i, c in enumerate(s) if c != "0"]
        if len(parts) < 2:
            return None
        good = " + ".join(nums(parts))
        return mcq("Jak rozłożyć liczbę <b>%s</b>?" % num(n), good,
                   [" + ".join(c for c in s if c != "0"), " + ".join(nums([parts[0] // 10] + parts[1:])) if parts[0] >= 100 else " + ".join(nums([parts[0]] + [parts[1] * 10])), " + ".join(nums(parts[:-1] + [parts[-1] + 10]))],
                   "%s = <b>%s</b>." % (num(n), good))

    sets = [
        ("Cyfry i rzędy", [(rzad, 10), (ile_dz, 10)] if lv > 1 else [(ile_dz, 7), (slow, 13)]),
        ("Czytanie i zapisywanie liczb", [(slow, 10), (rozklad, 10)] if lv > 1 else [(sasiad, 10), (os_, 10)]),
        ("Porównywanie liczb", [(wieksza, 10), (znak, 10)]),
        ("Sąsiedzi i ciągi liczb", [(sasiad, 8), (ciag, 6), (os_, 6)] if lv > 1 else [(ciag, 10), (wieksza, 5), (znak, 5)]),
        ("Wszystko razem", [(rzad, 5), (znak, 5), (ciag, 5), (os_, 5)] if lv > 1 else [(sasiad, 6), (os_, 7), (slow, 7)]),
    ]
    title = {1: "Liczby do 20", 2: "Liczby do 100", 3: "Liczby do 1000"}[lv]
    std = {1: "Liczenie w zakresie 20, zapisywanie i odczytywanie liczb, porównywanie liczb, dziesiątki i jedności, oś liczbowa.",
           2: "Liczby w zakresie 100: dziesiątki i jedności, zapis cyframi i słowami, porównywanie, liczenie dziesiątkami, oś liczbowa.",
           3: "Liczby w zakresie 1000: setki, dziesiątki i jedności, zapis cyframi i słowami, porównywanie, rozkład liczby, oś liczbowa."}[lv]
    ex_n = {1: 14, 2: 47, 3: 386}[lv]
    return unit(LSLUG[lv], "L", title, title, std,
                "Darmowe karty pracy z matematyki dla klasy %d: %s – rzędy, zapis słowny, porównywanie i oś liczbowa. 100 zadań z odpowiedziami." % (lv, title.lower()),
                {1: "Dziesiątki i jedności", 2: "Najpierw dziesiątki, potem jedności", 3: "Setki, dziesiątki, jedności"}[lv],
                "Miejsce cyfry mówi, ile ona jest warta", sets,
                ["Każda cyfra w liczbie stoi w swoim rzędzie: jedności, dziesiątek, setek. Rząd mówi, ile cyfra jest warta.",
                 "Gdy porównujesz liczby, zacznij od cyfry z lewej strony. Jeśli jest taka sama, patrz na następną."],
                [("Ile jest wart rząd dziesiątek w liczbie %s?" % num(ex_n), ["Cyfra dziesiątek to %s." % str(ex_n)[-2]], num(int(str(ex_n)[-2]) * 10)),
                 ("Która liczba jest większa: %s czy %s?" % (num(ex_n), num(ex_n + 10)), ["Cyfra dziesiątek jest większa w drugiej liczbie."], num(ex_n + 10))],
                [["Liczbę „czterdzieści siedem” zapisuję 74", "Najpierw piszemy dziesiątki: 47"],
                 ["Znak &lt; i &gt; mylą mi się", "Dziób znaku zawsze wskazuje mniejszą liczbę: 3 &lt; 8"]],
                [("Jak ćwiczyć liczby w domu?", "Czytajcie razem numery domów, ceny i strony w książce. Pytaj: ile tu dziesiątek? Która liczba jest większa?"),
                 ("Czy karty pracy są darmowe?", "Tak. Lekcja, 100 zadań online i karty pracy z odpowiedziami są bezpłatne, bez logowania.")])


# ============================================================ Dodawanie i odejmowanie
DSLUG = {(1, 10): "dodawanie-i-odejmowanie-do-10", (1, 20): "dodawanie-i-odejmowanie-do-20", (2, 100): "dodawanie-i-odejmowanie-do-100",
         (3, 1000): "dodawanie-i-odejmowanie-do-1000"}


def dod(lv, N):
    def pair(op):
        if N == 10:
            a = ri(1, 9)
            b = ri(1, 10 - a) if op == "+" else ri(1, a)
            return a, b
        if N == 20:
            if op == "+":
                a, b = ri(2, 9), ri(2, 9)
                if a + b <= 10 and R.random() < 0.7:
                    a = ri(11, 18) - b if ri(0, 1) else a
                if a + b > 20 or a + b <= 10 and R.random() < 0.5:
                    return None
                return a, b
            a = ri(11, 18)
            b = ri(2, 9)
            return a, b
        if N == 100:
            if op == "+":
                a, b = ri(11, 79), ri(3, 49)
                return (a, b) if a + b <= 100 else None
            a = ri(30, 99)
            b = ri(3, a - 5)
            return a, b
        if op == "+":
            a, b = ri(110, 790), ri(15, 400)
            return (a, b) if a + b <= 1000 else None
        a = ri(300, 999)
        b = ri(15, a - 50)
        return a, b

    def calc(op):
        def mk():
            p = pair(op)
            if not p:
                return None
            a, b = p
            v = a + b if op == "+" else a - b
            if N <= 20:
                wrong = [v + 1, v - 1, (a - b) if op == "+" and a > b else a + b, v + 10 if v + 10 <= N else v - 2]
            else:
                if op == "+":
                    nc = int("".join(str((int(x) + int(y)) % 10) for x, y in zip(str(a).rjust(4, "0"), str(b).rjust(4, "0"))))
                    wrong = [nc, v + 10, v - 10, v + 1]
                else:
                    sa, sb = str(a).rjust(4, "0"), str(b).rjust(4, "0")
                    nb = int("".join(str(abs(int(x) - int(y))) for x, y in zip(sa, sb)))
                    wrong = [nb, v + 10, v - 10, v - 1]
            return mcq("Oblicz: %s %s %s = ?" % (num(a), "+" if op == "+" else "−", num(b)), num(v), nums([w for w in wrong if w > 0 and w != v]),
                       "%s %s %s = <b>%s</b>." % (num(a), "+" if op == "+" else "−", num(b), num(v)) + (
                           " Pamiętaj o przekroczeniu dziesiątki." if N > 20 and ((op == "+" and a % 10 + b % 10 >= 10) or (op == "−" and a % 10 < b % 10)) else ""))
        return mk

    def okienko():
        op = ch("+−")
        p = pair("+" if op == "+" else "-")
        if not p:
            return None
        a, b = p
        if op == "+":
            c = a + b
            if R.random() < 0.5:
                q = "%s + ☐ = %s" % (num(a), num(c))
            else:
                q = "☐ + %s = %s" % (num(b), num(c))
                a, b = b, a
            return mcq("Jaka liczba pasuje do okienka? %s" % q, num(b), nums([c + a, c - a + 1, c - a - 1, c]),
                       "Liczymy %s − %s = <b>%s</b>. Sprawdzenie: %s + %s = %s." % (num(c), num(a), num(b), num(a), num(b), num(c)))
        c = a - b
        return mcq("Jaka liczba pasuje do okienka? %s − ☐ = %s" % (num(a), num(c)), num(b), nums([a + c, b + 1, b - 1 if b > 1 else b + 2]),
                   "Liczymy %s − %s = <b>%s</b>." % (num(a), num(c), num(b)))

    def slowne():
        op = ch("+−")
        p = pair("+" if op == "+" else "-")
        if not p:
            return None
        a, b = p
        if b < 2 or a < 2:
            return None
        n = K.name()
        f = thing()
        if op == "+":
            v = a + b
            q = "%s ma %s. Dostaje jeszcze %s. Ile %s ma teraz %s?" % (n, npl(a, *f), npl(b, *f), f[2], n)
            wrong = [a - b if a > b else a + b + 1, v + 1, v - 1]
            e = "%s + %s = <b>%s</b>." % (num(a), num(b), num(v))
        else:
            v = a - b
            q = "%s ma %s. Oddaje koledze %s. Ile %s ma teraz %s?" % (n, npl(a, *f), npl(b, *f), f[2], n)
            wrong = [a + b, v + 1, v - 1 if v > 1 else v + 2]
            e = "%s − %s = <b>%s</b>." % (num(a), num(b), num(v))
        return mcq(q, npl(v, *f), [npl(w, *f) for w in wrong if w > 0 and w != v], e)

    def porownaj():
        a, b = pair("+") or (None, None)
        if a is None:
            return None
        c, d = pair("+") or (None, None)
        if c is None or a + b == c + d:
            return None
        s = "&lt;" if a + b < c + d else "&gt;"
        return mcq("Jaki znak wstawić? %s + %s ☐ %s + %s" % (num(a), num(b), num(c), num(d)), s, ["=", "&lt;" if s == "&gt;" else "&gt;", "−"],
                   "%s + %s = %s, a %s + %s = %s. Dlatego %s." % (num(a), num(b), num(a + b), num(c), num(d), num(c + d), s))

    def pisem():
        if N < 1000:
            return None
        op = ch("+-")
        p = pair(op)
        if not p:
            return None
        a, b = p
        v = a + b if op == "+" else a - b
        pic = pisemnie([num(a), num(b)], "+" if op == "+" else "−")
        return mcq("Oblicz pisemnie." + pic, num(v), nums([v + 10, v - 10, v + 100 if v + 100 < 1000 else v - 100]),
                   "Liczymy od jedności, potem dziesiątki i setki: <b>%s</b>." % num(v))

    def trzy():
        if N == 10:
            a, b, c = ri(1, 4), ri(1, 3), ri(1, 3)
        elif N == 20:
            a, b, c = ri(3, 9), ri(2, 7), ri(1, 5)
        elif N == 100:
            a, b, c = ri(10, 50), ri(5, 30), ri(2, 19)
        else:
            a, b, c = ri(100, 500), ri(50, 300), ri(20, 150)
        if a + b + c > N:
            return None
        v = a + b + c
        return mcq("Oblicz: %s + %s + %s = ?" % (num(a), num(b), num(c)), num(v), nums([v + 1, v - 1, a + b, v + 10]),
                   "%s + %s = %s, a potem %s + %s = <b>%s</b>." % (num(a), num(b), num(a + b), num(a + b), num(c), num(v)))

    big = {10: "Dodawanie i odejmowanie do 10", 20: "Przez dziesiątkę: najpierw do 10", 100: "Najpierw dziesiątki, potem jedności", 1000: "Setki, dziesiątki, jedności"}[N]
    title = {10: "Dodawanie i odejmowanie do 10", 20: "Dodawanie i odejmowanie do 20", 100: "Dodawanie i odejmowanie do 100", 1000: "Dodawanie i odejmowanie do 1000"}[N]
    sets = [
        ("Dodawanie", [(calc("+"), 14), (trzy, 6)]),
        ("Odejmowanie", [(calc("−"), 20)]),
        ("Okienka", [(okienko, 14), (porownaj, 6)]),
        ("Pisemnie i w pamięci" if N == 1000 else "Porównywanie wyników", [(pisem, 10), (calc("+"), 5), (calc("−"), 5)] if N == 1000 else [(porownaj, 10), (trzy, 10)]),
        ("Zadania z treścią", [(slowne, 20)]),
    ]
    ex = {10: (4, 3, 7), 20: (8, 5, 13), 100: (47, 25, 72), 1000: (368, 245, 613)}[N]
    return unit(DSLUG[(lv, N)], "L", title, title.replace("Dodawanie i odejmowanie", "Dodawanie i odejmowanie"),
                "Dodawanie i odejmowanie w zakresie %d, uzupełnianie okienek, porównywanie wyników i rozwiązywanie prostych zadań z treścią." % N,
                "Darmowe karty pracy z matematyki dla klasy %d: %s – rachunki, okienka i zadania z treścią. 100 zadań z odpowiedziami." % (lv, title.lower()),
                big, "Sprawdzaj odejmowanie dodawaniem", sets,
                ["Przy dodawaniu przez dziesiątkę najpierw uzupełnij do pełnej dziesiątki, a potem dodaj resztę." if N == 20 else
                 "Dodawaj osobno dziesiątki i osobno jedności. Jeśli jedności dają więcej niż 9, powstaje nowa dziesiątka." if N >= 100 else
                 "Dodawanie to łączenie, odejmowanie to zabieranie. Możesz liczyć na palcach albo na osi liczbowej.",
                 "Wynik odejmowania łatwo sprawdzić: dodaj wynik do liczby, którą odejmowałeś. Musi wyjść liczba, od której zacząłeś."],
                [("%s + %s = ?" % (num(ex[0]), num(ex[1])), ["%s + %s = %s" % (num(ex[0]), num(ex[1]), num(ex[2]))], num(ex[2])),
                 ("%s − %s = ?" % (num(ex[2]), num(ex[1])), ["Sprawdzenie: %s + %s = %s" % (num(ex[0]), num(ex[1]), num(ex[2]))], num(ex[0]))],
                [["8 + 5 = 12", "8 + 2 = 10, 10 + 3 = 13"],
                 ["W okienku 7 + ☐ = 12 wpisuję 19", "Liczymy 12 − 7 = 5"]],
                [("Jak szybko liczyć w pamięci?", "Ćwicz rozkładanie liczb na dziesiątki i jedności oraz pary, które dają 10: 1 i 9, 2 i 8, 3 i 7, 4 i 6, 5 i 5."),
                 ("Ile zadań jest w karcie pracy?", "Każdy temat ma 100 zadań w 5 rundach po 20. Kartę pracy można wydrukować razem z odpowiedziami.")])


# ============================================================ Mnożenie i dzielenie
def mnozenie(lv, part="both"):
    M = 5 if lv == 2 else 10

    def mn():
        a, b = ri(2, 10), ri(2, 10 if lv == 3 else 5)
        if R.random() < 0.5:
            a, b = b, a
        if lv == 2 and a * b > 50:
            return None
        v = a * b
        return mcq("Oblicz: %d · %d = ?" % (a, b), num(v), nums([v + a, v - b, a + b, v + 10]),
                   "%d · %d to %d razy po %d: <b>%d</b>." % (a, b, a, b, v))

    def dz():
        a, b = ri(2, 10), ri(2, 10)
        v = a * b
        if lv == 2 and (v > 50 or min(a, b) > 5):
            return None
        return mcq("Oblicz: %d : %d = ?" % (v, a), num(b), nums([b + 1, b - 1, v - a, a]),
                   "%d · %d = %d, więc %d : %d = <b>%d</b>." % (a, b, v, v, a, b))

    def okno():
        a, b = ri(2, 10), ri(2, 10)
        v = a * b
        if lv == 2 and (v > 50 or min(a, b) > 5):
            return None
        if R.random() < 0.5:
            return mcq("Jaka liczba pasuje do okienka? %d · ☐ = %d" % (a, v), num(b), nums([v - a, b + 1, b - 1, v // 2 if v // 2 != b else v]),
                       "%d · %d = %d, więc w okienku jest <b>%d</b>." % (a, b, v, b))
        return mcq("Jaka liczba pasuje do okienka? ☐ : %d = %d" % (a, b), num(v), nums([a + b, v + a, v - a, b]),
                   "%d · %d = <b>%d</b>." % (a, b, v))

    def rzedy():
        a, b = ri(2, 5), ri(2, 7)
        s = []
        for r in range(a):
            for c in range(b):
                s.append("<circle cx='%d' cy='%d' r='9' fill='%s' stroke='%s' stroke-width='1.2'/>" % (20 + c * 26, 20 + r * 26, FILL, GREEN))
        pic = wrap(14 + b * 26, 14 + a * 26, "".join(s), "%d rzędy po %d kropek" % (a, b))
        return mcq("Ile jest kropek? Zapisz to mnożeniem." + pic, "%d · %d = %d" % (a, b, a * b), ["%d + %d = %d" % (a, b, a + b), "%d · %d = %d" % (a, b, a * b + b), "%d · %d = %d" % (a, a, a * a) if a != b else "%d · %d = %d" % (b, b + 1, b * b + b)],
                   "Jest %s po %s, czyli %d · %d = <b>%d</b>." % (npl(a, "rząd", "rzędy", "rzędów"), npl(b, "kropka", "kropki", "kropek"), a, b, a * b))

    def slowne():
        n = K.name()
        a, b = ri(2, 9 if lv == 3 else 5), ri(2, 9 if lv == 3 else 5)
        if lv == 2 and a * b > 50:
            return None
        k = ri(0, 3)
        if k == 0:
            q = "%s ma %s, w każdym jest %s. Ile jest wszystkich kredek?" % (n, npl(a, "pudełko", "pudełka", "pudełek"), npl(b, "kredka", "kredki", "kredek"))
            return mcq(q, npl(a * b, "kredka", "kredki", "kredek"), [npl(w, "kredka", "kredki", "kredek") for w in (a + b, a * b + b, a * b - a)], "%d · %d = <b>%d</b>." % (a, b, a * b))
        if k == 1:
            q = "%s ma %s i dzieli je po równo dla %s dzieci. Ile cukierków dostaje każde dziecko?" % (n, npl(a * b, "cukierek", "cukierki", "cukierków"), num(a))
            return mcq(q, npl(b, "cukierek", "cukierki", "cukierków"), [npl(w, "cukierek", "cukierki", "cukierków") for w in (b + 1, a * b - a, a)], "%d : %d = <b>%d</b>." % (a * b, a, b))
        if k == 2:
            q = "Jeden bilet kosztuje %d zł. Ile kosztuje %d biletów?" % (b, a) if a >= 5 else "Jeden bilet kosztuje %d zł. Ile kosztują %d bilety?" % (b, a)
            return mcq(q, zl(100 * a * b), [zl(100 * w) for w in (a + b, a * b + b, a * b - b)], "%d · %d zł = <b>%d zł</b>." % (a, b, a * b))
        b = ri(2, 4)
        a = ri(3, 8)
        q = "W sali jest %d dzieci. Przy każdym stoliku siedzi %d dzieci. Ile stolików jest zajętych?" % (a * b, b) if b > 4 else "W sali jest %d dzieci. Przy każdym stoliku siedzi %d dzieci. Ile stolików jest zajętych?" % (a * b, b)
        q = q.replace("siedzi 2 dzieci", "siedzi dwoje dzieci").replace("siedzi 3 dzieci", "siedzi troje dzieci").replace("siedzi 4 dzieci", "siedzi czworo dzieci")
        return mcq(q, npl(a, "stolik", "stoliki", "stolików"), [npl(w, "stolik", "stoliki", "stolików") for w in (a + 1, a * b - b, b if b != a else a + 2)], "%d : %d = <b>%d</b>." % (a * b, b, a))

    def kolejnosc():
        if lv < 3:
            return None
        a, b, c = ri(2, 9), ri(2, 9), ri(2, 9)
        if R.random() < 0.5:
            v = a + b * c
            return mcq("Oblicz: %d + %d · %d = ?" % (a, b, c), num(v), nums([(a + b) * c, v + 1, a + b + c]),
                       "Najpierw mnożymy: %d · %d = %d, potem dodajemy: %d + %d = <b>%d</b>." % (b, c, b * c, a, b * c, v))
        v = (a + b) * c
        return mcq("Oblicz: (%d + %d) · %d = ?" % (a, b, c), num(v), nums([a + b * c, v + c, a * c + b]),
                   "Najpierw nawias: %d + %d = %d, potem %d · %d = <b>%d</b>." % (a, b, a + b, a + b, c, v))

    def reszta():
        if lv < 3:
            return None
        b = ri(3, 9)
        q, r = ri(2, 9), ri(1, b - 1)
        a = b * q + r
        return mcq("Oblicz: %d : %d = ? (z resztą)" % (a, b), "%d r. %d" % (q, r), ["%d r. %d" % (q + 1, r), "%d r. %d" % (q, r + b if r + b < 10 else b - r if b - r != r else r + 1), "%d" % q],
                   "%d · %d = %d, a %d − %d = %d. Wynik: <b>%d r. %d</b>." % (b, q, b * q, a, b * q, r, q, r))

    if lv == 2:
        title, slug = "Mnożenie i dzielenie", "mnozenie-i-dzielenie"
        sets = [("Mnożenie", [(mn, 14), (rzedy, 6)]), ("Dzielenie", [(dz, 20)]), ("Okienka", [(okno, 20)]),
                ("Mnożenie na obrazkach", [(rzedy, 10), (mn, 5), (dz, 5)]), ("Zadania z treścią", [(slowne, 20)])]
        std = "Mnożenie i dzielenie w zakresie 50: dodawanie jednakowych składników, rozdzielanie po równo, uzupełnianie okienek i proste zadania z treścią."
        kb, ks = "Mnożenie to dodawanie po tyle samo", "3 · 4 = 4 + 4 + 4"
    elif part == "mn":
        title, slug = "Tabliczka mnożenia", "tabliczka-mnozenia"
        sets = [("Tabliczka do 50", [(mn, 20)]), ("Cała tabliczka mnożenia", [(mn, 20)]), ("Okienka", [(okno, 20)]),
                ("Kolejność działań", [(kolejnosc, 20)]), ("Zadania z treścią", [(slowne, 20)])]
        std = "Tabliczka mnożenia w zakresie 100, związek mnożenia z dodawaniem, kolejność działań i zadania z treścią."
        kb, ks = "Tabliczka mnożenia do 100", "Najpierw mnożymy, potem dodajemy"
    else:
        title, slug = "Dzielenie", "dzielenie"
        sets = [("Dzielenie w tabliczce", [(dz, 20)]), ("Okienka", [(okno, 20)]), ("Dzielenie z resztą", [(reszta, 20)]),
                ("Mnożenie i dzielenie", [(dz, 10), (mn, 10)]), ("Zadania z treścią", [(slowne, 20)])]
        std = "Dzielenie w zakresie tabliczki mnożenia, dzielenie z resztą, związek dzielenia z mnożeniem i zadania z treścią."
        kb, ks = "Dzielenie sprawdzamy mnożeniem", "12 : 3 = 4, bo 3 · 4 = 12"
    return unit(slug, "L", title, title, std,
                "Darmowe karty pracy z matematyki dla klasy %d: %s – rachunki, okienka i zadania z treścią. 100 zadań z odpowiedziami." % (lv, title.lower()),
                kb, ks, sets,
                ["Mnożenie to szybsze dodawanie tych samych liczb: 3 · 4 = 4 + 4 + 4 = 12.",
                 "Dzielenie to rozdzielanie po równo. Każde dzielenie możesz sprawdzić mnożeniem: 12 : 3 = 4, bo 3 · 4 = 12."],
                [("4 · 5 = ?", ["5 + 5 + 5 + 5 = 20"], "20"), ("18 : 3 = ?", ["3 · 6 = 18"], "6")],
                [["3 · 4 = 7", "3 · 4 to 4 + 4 + 4 = 12"], ["20 : 4 = 16", "Dzielenie to nie odejmowanie: 20 : 4 = 5"]],
                [("Jak nauczyć się tabliczki mnożenia?", "Codziennie po kilka minut. Zacznij od mnożenia przez 2, 5 i 10, potem przez 3 i 4. Pomaga zamiana kolejności: 3 · 8 = 8 · 3."),
                 ("Czy dzieci muszą znać tabliczkę na pamięć?", "Pod koniec klasy III dzieci powinny sprawnie mnożyć i dzielić w zakresie tabliczki mnożenia.")])


# ============================================================ Pieniądze
def pieniadze(lv):
    MX = {1: 20, 2: 100, 3: 1000}[lv]

    def suma():
        coins = [1, 2, 5] if lv == 1 else [1, 2, 5, 10, 20] if lv == 2 else [2, 5, 10, 20, 50, 100]
        k = ri(2, 4)
        xs = [ch(coins) for _ in range(k)]
        v = sum(xs)
        if v > MX:
            return None
        xs.sort(reverse=True)
        name = lambda c: "%d zł" % c
        q = "Masz monety i banknoty: %s i %s. Ile masz razem?" % (", ".join(name(c) for c in xs[:-1]), name(xs[-1])) if lv > 1 else "Masz monety: %s i %s. Ile masz razem?" % (", ".join(name(c) for c in xs[:-1]), name(xs[-1]))
        return mcq(q, zl(100 * v), [zl(100 * w) for w in (v + 1, v - 1, len(xs) + v // 2, v + xs[0])], "%s = <b>%d zł</b>." % (" + ".join(str(c) for c in xs), v))

    def reszta():
        price = ri(2, 9) if lv == 1 else ri(11, 89) if lv == 2 else ri(110, 890)
        pay = 10 if price < 10 else 20 if price < 20 and lv == 1 else 100 if price < 100 else (price // 100 + 1) * 100 if lv == 3 else 100
        if pay > MX or pay <= price:
            return None
        n = K.name()
        v = pay - price
        return mcq("%s kupuje zabawkę za %d zł i płaci banknotem %d zł. Ile reszty dostaje?" % (n, price, pay) if pay >= 10 else "", zl(100 * v),
                   [zl(100 * w) for w in (v + 1, v - 1 if v > 1 else v + 2, price + pay if price + pay < 2000 else v + 10, v + 10)],
                   "%d zł − %d zł = <b>%d zł</b>." % (pay, price, v))

    def wiecej_kasy():
        vals = [1, 2, 5] if lv == 1 else [1, 2, 5, 10, 20] if lv == 2 else [5, 10, 20, 50, 100]
        a = sorted((ch(vals) for _ in range(ri(2, 3))), reverse=True)
        b = sorted((ch(vals) for _ in range(ri(1, 3))), reverse=True)
        if sum(a) == sum(b) or a == b:
            return None
        fa, fb = " + ".join("%d zł" % x for x in a), " + ".join("%d zł" % x for x in b)
        big = fa if sum(a) > sum(b) else fb
        sm = fb if big == fa else fa
        return mcq("Gdzie jest więcej pieniędzy: %s czy %s?" % (fa, fb), big, [sm, "tyle samo", "nie da się policzyć"],
                   "%s = %d zł, a %s = %d zł. Więcej jest w: <b>%s</b>." % (fa, sum(a), fb, sum(b), big))

    def grosze():
        if lv == 1:
            g = ch([1, 2, 5, 10])
            return mcq("Ile groszy ma %s?" % ("1 złoty" if g == 1 else "%d złote" % g if g < 5 else "%d złotych" % g), "%d gr" % (100 * g),
                       ["%d gr" % g, "%d gr" % (10 * g), "%d gr" % (1000 * g)], "1 zł = 100 gr, więc %d zł = <b>%d gr</b>." % (g, 100 * g))
        zlo, gr = ri(1, 9 if lv == 2 else 49), ch([10, 20, 30, 40, 50, 60, 70, 80, 90] if lv == 2 else [5, 15, 25, 35, 45, 55, 65, 75, 85, 95])
        if R.random() < 0.5:
            return mcq("Ile to groszy: %d zł %d gr?" % (zlo, gr), "%s gr" % num(100 * zlo + gr), ["%s gr" % num(zlo + gr), "%s gr" % num(10 * zlo + gr), "%s gr" % num(100 * zlo + gr + 100)],
                       "%d zł = %s gr, a %s gr + %d gr = <b>%s gr</b>." % (zlo, num(100 * zlo), num(100 * zlo), gr, num(100 * zlo + gr)))
        return mcq("Zamień: %s gr = ?" % num(100 * zlo + gr), "%d zł %d gr" % (zlo, gr), ["%d zł %d gr" % (zlo + 1, gr), "%d zł %d gr" % (gr, zlo) if gr != zlo else "%d zł" % zlo, "%d zł" % (zlo + gr)],
                   "100 gr = 1 zł, więc %s gr = <b>%d zł %d gr</b>." % (num(100 * zlo + gr), zlo, gr))

    def zakupy():
        items = [("bułka", "bułki", "bułek", 1), ("lizak", "lizaki", "lizaków", 2), ("zeszyt", "zeszyty", "zeszytów", 3), ("długopis", "długopisy", "długopisów", 4), ("lody", "lody", "lodów", 5)]
        if lv > 1:
            items += [("książka", "książki", "książek", 25), ("piłka", "piłki", "piłek", 18), ("puzzle", "puzzle", "puzzli", 32)]
        if lv == 3:
            items += [("rower", "rowery", "rowerów", 450), ("hulajnoga", "hulajnogi", "hulajnóg", 190), ("plecak", "plecaki", "plecaków", 120)]
        a, b = R.sample(items, 2)
        k = ri(2, 4 if lv > 1 else 3)
        pa = a[3] + ri(0, 2)
        pb = b[3] + ri(0, 2)
        v = k * pa + pb
        if v > MX or "lody" in (a[0], b[0]):
            return None
        return mcq("%s kosztuje %d zł, a %s kosztuje %d zł. Ile kosztują razem: %s i 1 %s?" % (cap(a[0]), pa, b[0], pb, npl(k, a[0], a[1], a[2]), b[0]),
                   zl(100 * v), [zl(100 * w) for w in (pa + pb, k * (pa + pb), v + 1)], "%d · %d zł + %d zł = <b>%d zł</b>." % (k, pa, pb, v))

    def ktore():
        vals = [1, 2, 5] if lv == 1 else [1, 2, 5, 10, 20] if lv == 2 else [2, 5, 10, 20, 50, 100, 200]
        def combo():
            return tuple(sorted((ch(vals) for _ in range(ri(2, 3))), reverse=True))
        g = combo()
        v = sum(g)
        if v > MX:
            return None
        bad = []
        for _ in range(30):
            o = combo()
            if sum(o) != v and o not in bad and sum(o) <= MX:
                bad.append(o)
        if len(bad) < 3:
            return None
        fmt = lambda o: " + ".join("%d zł" % x for x in o)
        return mcq("Którymi monetami lub banknotami zapłacisz dokładnie %d zł?" % v, fmt(g), [fmt(o) for o in bad[:3]], "%s = <b>%d zł</b>." % (fmt(g), v))

    title = "Pieniądze"
    sets = [("Liczymy pieniądze", [(suma, 12), (ktore, 8)]), ("Złote i grosze", [(grosze, 20)] if lv > 1 else [(grosze, 3), (wiecej_kasy, 17)]),
            ("Reszta", [(reszta, 20)]), ("Zakupy", [(zakupy, 20)]), ("Wszystko razem", [(suma, 5), (reszta, 5), (zakupy, 5), (wiecej_kasy, 5)])]
    return unit("pieniadze", "M", title + " – złote i grosze", title,
                "Rozpoznawanie monet i banknotów, liczenie pieniędzy, zamiana złotych na grosze, obliczanie reszty i kosztu zakupów w zakresie %d zł." % MX,
                "Darmowe karty pracy z matematyki dla klasy %d: pieniądze – monety, banknoty, reszta i zakupy. 100 zadań z odpowiedziami." % lv,
                "1 zł = 100 gr", "Reszta = to, co dajesz − cena", sets,
                ["Polskie monety to 1, 2, 5, 10, 20 i 50 groszy oraz 1, 2 i 5 złotych. Banknoty to 10, 20, 50, 100, 200 i 500 złotych.",
                 "Reszta to różnica między kwotą, którą płacisz, a ceną: płacę 10 zł za rzecz za 7 zł, więc dostaję 3 zł reszty."],
                [("Masz 5 zł, 2 zł i 2 zł. Ile masz razem?", ["5 + 2 + 2 = 9"], "9 zł"), ("Płacisz 20 zł za książkę za 14 zł. Ile reszty?", ["20 − 14 = 6"], "6 zł")],
                [["2 zł 50 gr = 250 zł", "2 zł 50 gr = 250 gr"], ["Liczę tylko, ile mam monet", "Liczymy wartość: trzy monety po 2 zł to 6 zł"]],
                [("Jak ćwiczyć liczenie pieniędzy?", "Bawcie się w sklep. Dziecko płaci i wydaje resztę prawdziwymi monetami albo monetami z papieru."),
                 ("Ile groszy ma złotówka?", "1 złoty to 100 groszy.")])


# ============================================================ Zegar i kalendarz
DNI = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]
DNI_PO = ["poniedziałku", "wtorku", "środzie", "czwartku", "piątku", "sobocie", "niedzieli"]
DNI_PRZED = ["poniedziałkiem", "wtorkiem", "środą", "czwartkiem", "piątkiem", "sobotą", "niedzielą"]
MIES = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]
MIES_PO = ["styczniu", "lutym", "marcu", "kwietniu", "maju", "czerwcu", "lipcu", "sierpniu", "wrześniu", "październiku", "listopadzie", "grudniu"]
MIES_PRZED = ["styczniem", "lutym", "marcem", "kwietniem", "majem", "czerwcem", "lipcem", "sierpniem", "wrześniem", "październikiem", "listopadem", "grudniem"]
MDAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
SLOW_GODZ = ["dwunasta", "pierwsza", "druga", "trzecia", "czwarta", "piąta", "szósta", "siódma", "ósma", "dziewiąta", "dziesiąta", "jedenasta", "dwunasta"]


def zegar_kal(lv):
    def odczyt():
        h = ri(1, 12)
        m = 0 if lv == 1 else ch([0, 15, 30, 45]) if lv == 2 else ch(range(0, 60, 5))
        if lv == 1 and R.random() < 0.4:
            m = 30
        pic = zegar(h, m)
        h2 = h % 12 + 1
        wrong = [hm(h2, m), hm(m // 5 if m else h % 12 + 2, h * 5 % 60), hm(h, (m + 30) % 60), hm(h - 1 if h > 1 else 12, m)]
        return mcq("Którą godzinę pokazuje zegar?" + pic, hm(h, m), [w for w in wrong if w != hm(h, m)],
                   "Krótka wskazówka pokazuje godzinę, długa minuty: <b>%s</b>." % hm(h, m))

    def pozniej():
        h = ri(6, 20)
        m = 0 if lv == 1 else ch([0, 15, 30, 45]) if lv == 2 else ch(range(0, 60, 5))
        dh = ri(1, 4)
        dm = 0 if lv == 1 else ch([0, 15, 30]) if lv == 2 else ch([10, 20, 25, 35, 40, 50])
        t = h * 60 + m + dh * 60 + dm
        if t >= 24 * 60:
            return None
        v = hm(t // 60, t % 60)
        dur = ("%d godz." % dh) + (" %d min" % dm if dm else "")
        n = K.name()
        return mcq("%s zaczyna wycieczkę o %s. Wycieczka trwa %s – o której się kończy?" % (n, hm(h, m), dur), v,
                   [hm((h + dh + 1) % 24, (m + dm) % 60), hm(h + dh - 1 if h + dh >= 1 else 0, (m + dm) % 60), hm((h + dh) % 24, m), hm((h + dh) % 24, (m + dm + 10) % 60)],
                   "%s + %s = <b>%s</b>." % (hm(h, m), dur, v))

    def dzien():
        i = ri(0, 6)
        if R.random() < 0.5:
            v = DNI[(i + 1) % 7]
            return mcq("Jaki dzień tygodnia jest po %s?" % ("niedzieli" if i == 6 else DNI_PO[i]), v, [DNI[(i - 1) % 7], DNI[(i + 2) % 7], DNI[i]],
                       "Po %s jest <b>%s</b>." % (DNI_PO[i], v))
        v = DNI[(i - 1) % 7]
        return mcq("Jaki dzień tygodnia jest przed %s?" % DNI_PRZED[i], v, [DNI[(i + 1) % 7], DNI[(i - 2) % 7], DNI[i]],
                   "Przed %s jest <b>%s</b>." % (DNI_PRZED[i], v))

    def za_dni():
        i = ri(0, 6)
        k = ri(2, 9) if lv == 1 else ri(3, 13)
        v = DNI[(i + k) % 7]
        return mcq("Dziś jest %s. Jaki dzień będzie za %d dni?" % (DNI[i], k), v,
                   [DNI[(i + k + 1) % 7], DNI[(i + k - 1) % 7], DNI[(i - k) % 7] if DNI[(i - k) % 7] != v else DNI[(i + k + 2) % 7]],
                   "Liczymy dni po kolei: <b>%s</b>." % v)

    def miesiac():
        i = ri(0, 11)
        r = R.random()
        if r < 0.35:
            v = MIES[(i + 1) % 12]
            return mcq("Jaki miesiąc jest po %s?" % MIES_PO[i], v, [MIES[(i - 1) % 12], MIES[(i + 2) % 12], MIES[i]], "Po %s jest <b>%s</b>." % (MIES_PO[i], v))
        if r < 0.7:
            v = MIES[(i - 1) % 12]
            return mcq("Jaki miesiąc jest przed %s?" % MIES_PRZED[i], v, [MIES[(i + 1) % 12], MIES[(i - 2) % 12], MIES[i]], "Przed %s jest <b>%s</b>." % (MIES_PRZED[i], v))
        if lv == 1:
            return mcq("Którym miesiącem w roku jest %s?" % MIES[i], "%d." % (i + 1), ["%d." % x for x in ((i + 1) % 12 + 1, (i - 1) % 12 + 1, (i + 2) % 12 + 1)],
                       "%s to <b>%d.</b> miesiąc roku." % (cap(MIES[i]), i + 1))
        return mcq("Ile dni ma %s (w roku, który nie jest przestępny)?" % MIES[i], str(MDAYS[i]), [str(x) for x in (30, 31, 28, 29) if x != MDAYS[i]],
                   "%s ma <b>%d dni</b>." % (cap(MIES[i]), MDAYS[i]))

    def jednostki():
        if lv == 1:
            rows = [("Ile godzin ma doba?", "24", ["12", "60", "7"]), ("Ile dni ma tydzień?", "7", ["5", "10", "12"]), ("Ile miesięcy ma rok?", "12", ["10", "7", "24"]),
                    ("Ile minut ma godzina?", "60", ["100", "24", "30"]), ("Jaki dzień jest pierwszym dniem weekendu?", "sobota", ["piątek", "niedziela", "poniedziałek"]),
                    ("W którym miesiącu jest Boże Narodzenie?", "w grudniu", ["w styczniu", "w listopadzie", "w lutym"]), ("Kiedy zaczyna się rok szkolny?", "we wrześniu", ["w sierpniu", "w czerwcu", "w październiku"]),
                    ("Ile dni ma weekend?", "2", ["5", "7", "1"]), ("Ile dni w tygodniu chodzisz do szkoły?", "5", ["7", "2", "6"]), ("Który miesiąc jest pierwszy w roku?", "styczeń", ["grudzień", "luty", "wrzesień"])]
        else:
            rows = [("Ile minut to pół godziny?", "30", ["50", "15", "20"]), ("Ile minut to kwadrans?", "15", ["25", "30", "10"]), ("Ile minut to trzy kwadranse?", "45", ["30", "35", "75"]),
                    ("Ile sekund ma minuta?", "60", ["100", "30", "24"]), ("Ile godzin to dwie doby?", "48", ["24", "36", "14"]), ("Ile dni ma rok przestępny?", "366", ["365", "360", "364"]),
                    ("Ile dni mają dwa tygodnie?", "14", ["12", "10", "21"]), ("Ile minut to półtorej godziny?", "90", ["60", "150", "75"]),
                    ("Ile dni ma luty w roku przestępnym?", "29", ["28", "30", "31"]), ("Ile godzin to pół doby?", "12", ["6", "24", "10"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Odpowiedź: <b>%s</b>." % a)

    def trwa():
        if lv == 1:
            return None
        h1 = ri(7, 14)
        m1 = ch([0, 15, 30, 45]) if lv == 2 else ch(range(0, 60, 5))
        d = ch([30, 45, 60, 75, 90, 120]) if lv == 2 else ri(4, 30) * 5
        t = h1 * 60 + m1 + d
        v = "%d min" % d if d < 60 else ("%d godz." % (d // 60)) + (" %d min" % (d % 60) if d % 60 else "")
        alt = lambda x: "%d min" % x if x < 60 else ("%d godz." % (x // 60)) + (" %d min" % (x % 60) if x % 60 else "")
        return mcq("Film zaczyna się o %s, a kończy o %s. Ile trwa?" % (hm(h1, m1), hm(t // 60, t % 60)), v, [alt(d + 15), alt(abs(d - 15)) if d > 15 else alt(d + 30), alt(d + 60)],
                   "Od %s do %s mija <b>%s</b>." % (hm(h1, m1), hm(t // 60, t % 60), v))

    sets = [("Odczytywanie godzin", [(odczyt, 16 if lv == 1 else 20), (pozniej, 4 if lv == 1 else 0)]), ("Upływ czasu", [(pozniej, 12), (trwa, 8)] if lv > 1 else [(pozniej, 20)]),
            ("Dni tygodnia", [(dzien, 10), (za_dni, 10)]), ("Miesiące", [(miesiac, 20)]), ("Jednostki czasu", [(jednostki, 6), (za_dni, 7), (miesiac, 7)])]
    std = {1: "Odczytywanie pełnych godzin i połówek na zegarze, dni tygodnia, miesiące, kolejność dni i miesięcy.",
           2: "Odczytywanie godzin i kwadransów na zegarze, upływ czasu, dni tygodnia, miesiące, liczba dni w miesiącu.",
           3: "Odczytywanie godzin i minut na zegarze, obliczanie upływu czasu, kalendarz, jednostki czasu: doba, godzina, minuta, sekunda."}[lv]
    return unit("zegar-i-kalendarz", "M", "Zegar i kalendarz", "Zegar i kalendarz", std,
                "Darmowe karty pracy z matematyki dla klasy %d: zegar i kalendarz – godziny, upływ czasu, dni tygodnia i miesiące. 100 zadań z odpowiedziami." % lv,
                "Krótka wskazówka – godziny", "Długa wskazówka pokazuje minuty", sets,
                ["Na zegarze krótka wskazówka pokazuje godzinę, a długa minuty. Gdy długa wskazówka stoi na 12, jest pełna godzina.",
                 "Tydzień ma 7 dni, a rok ma 12 miesięcy. Kolejność dni i miesięcy warto znać na pamięć."],
                [("Długa wskazówka na 6, krótka między 3 a 4. Która godzina?", ["Minęło pół godziny po trzeciej."], "3:30"),
                 ("Dziś jest wtorek. Jaki dzień będzie za 2 dni?", ["wtorek → środa → czwartek"], "czwartek")],
                [["Mylę wskazówki", "Krótka wskazówka to godziny, długa to minuty"], ["Po grudniu jest listopad", "Po grudniu zaczyna się nowy rok: styczeń"]],
                [("Jak ćwiczyć odczytywanie godzin?", "Pytaj dziecko o godzinę w ciągu dnia, najlepiej na zegarze ze wskazówkami."),
                 ("Które miesiące mają 31 dni?", "Styczeń, marzec, maj, lipiec, sierpień, październik i grudzień.")])


# ============================================================ Mierzenie
def mierzenie(lv):
    def dl():
        if lv == 1:
            a, b = ri(3, 15), ri(3, 15)
            if a == b:
                return None
            return mcq("Ołówek ma %d cm, a kredka %d cm. Która rzecz jest dłuższa i o ile?" % (a, b),
                       "%s o %d cm" % ("ołówek" if a > b else "kredka", abs(a - b)), ["%s o %d cm" % ("kredka" if a > b else "ołówek", abs(a - b)), "%s o %d cm" % ("ołówek" if a > b else "kredka", a + b), "są równe"],
                       "%d − %d = %d, więc dłuższa rzecz to: <b>%s</b>." % (max(a, b), min(a, b), abs(a - b), "ołówek" if a > b else "kredka"))
        if R.random() < 0.35:
            a, b = ri(12, 60), ri(8, 39)
            return mcq("Jedna wstążka ma %d cm, a druga %d cm. Ile centymetrów mają razem?" % (a, b), "%d cm" % (a + b), ["%d cm" % x for x in (a + b + 10, a - b if a > b else a + b + 1, a + b - 1)],
                       "%d + %d = <b>%d cm</b>." % (a, b, a + b))
        if R.random() < 0.5:
            m = ri(1, 9)
            c = ch([0, 10, 25, 50, 75]) if lv == 3 else 0
            v = 100 * m + c
            q = "Ile to centymetrów: %d m%s?" % (m, " %d cm" % c if c else "")
            return mcq(q, "%d cm" % v, ["%d cm" % x for x in (10 * m + c, m + c if c else 1000 * m, v + 100)], "1 m = 100 cm, więc wynik to <b>%d cm</b>." % v)
        cm = ri(2, 9) * 10
        if lv == 3 and R.random() < 0.5:
            c = ri(2, 9)
            return mcq("Ile to milimetrów: %d cm?" % c, "%d mm" % (10 * c), ["%d mm" % x for x in (100 * c, c, 10 * c + 10)], "1 cm = 10 mm, więc <b>%d mm</b>." % (10 * c))
        return mcq("Ile centymetrów brakuje do 1 metra, gdy masz %d cm?" % cm, "%d cm" % (100 - cm), ["%d cm" % x for x in (cm, 100 - cm + 10, 1000 - cm)], "100 − %d = <b>%d cm</b>." % (cm, 100 - cm))

    def masa():
        if lv == 1 and R.random() < 0.6:
            a, b = ri(1, 9), ri(1, 9)
            o = ch([("arbuz", "melon"), ("worek ziemniaków", "worek marchwi"), ("pies", "kot"), ("plecak", "torba")])
            if R.random() < 0.5 or a == b:
                return mcq("%s waży %d kg, a %s %d kg. Ile ważą razem?" % (cap(o[0]), a, o[1], b), "%d kg" % (a + b), ["%d kg" % x for x in (a + b + 1, abs(a - b) if a != b else a + b + 2, a + b - 1)],
                           "%d + %d = <b>%d kg</b>." % (a, b, a + b))
            return mcq("%s waży %d kg, a %s %d kg. Co jest cięższe?" % (cap(o[0]), a, o[1], b), o[0] if a > b else o[1], [o[1] if a > b else o[0], "ważą tyle samo", "nie wiadomo"],
                       "%d kg %s %d kg, więc więcej waży: <b>%s</b>." % (max(a, b), "&gt;", min(a, b), o[0] if a > b else o[1]))
        if lv == 1:
            rows = [("Co jest cięższe: arbuz czy jabłko?", "arbuz"), ("Co jest lżejsze: piórko czy kamień?", "piórko"), ("Co jest cięższe: rower czy ołówek?", "rower"),
                    ("Co jest lżejsze: balon czy cegła?", "balon"), ("Co jest cięższe: plecak z książkami czy pusty plecak?", "plecak z książkami"),
                    ("Co jest cięższe: pies czy mysz?", "pies"), ("Co jest lżejsze: kartka czy książka?", "kartka")]
            q, a = ch(rows)
            opts = q.split(": ")[1].rstrip("?").split(" czy ")
            other = [o for o in opts if o != a][0]
            return mcq(q, a, [other, "ważą tyle samo", "nie da się tego powiedzieć"], "Odpowiedź: <b>%s</b>." % a)
        if R.random() < 0.5:
            k = ri(1, 9)
            if lv == 2:
                a, b = ri(2, 9), ri(1, 5)
                return mcq("Worek mąki waży %d kg, a worek cukru %d kg. Ile ważą razem?" % (a, b), "%d kg" % (a + b), ["%d kg" % x for x in (a - b if a > b else a + b + 1, a * b, a + b + 10)], "%d + %d = <b>%d kg</b>." % (a, b, a + b))
            g = ch([0, 250, 500, 750])
            return mcq("Ile to gramów: %d kg%s?" % (k, " %d g" % g if g else ""), "%s g" % num(1000 * k + g), ["%s g" % num(x) for x in (100 * k + g, 10 * k + g if g else 10 * k, 1000 * k + g + 1000)],
                       "1 kg = 1000 g, więc <b>%s g</b>." % num(1000 * k + g))
        rows = [("Ile może ważyć jabłko?", "200 g", ["2 kg", "20 kg", "2 g"]), ("Ile może ważyć dorosły człowiek?", "70 kg", ["7 kg", "700 kg", "70 g"]),
                ("Ile może ważyć kot?", "4 kg", ["40 kg", "400 g", "4 g"]), ("Ile może ważyć tabliczka czekolady?", "100 g", ["10 kg", "1 kg", "1 g"]),
                ("Ile może ważyć rower?", "12 kg", ["120 kg", "1 kg", "12 g"]), ("Ile może ważyć kostka masła?", "200 g", ["20 kg", "2 kg", "2 g"])]
        q, a, w = ch(rows)
        return mcq(q, a, w, "Najbardziej pasuje <b>%s</b>." % a)

    def poj():
        if lv == 1:
            return None
        if R.random() < 0.5:
            a, b = ri(1, 9), ri(1, 9)
            return mcq("W butelce jest %d l soku, a w drugiej %d l. Ile litrów soku jest razem?" % (a, b), "%d l" % (a + b), ["%d l" % x for x in (abs(a - b) + 1 if a != b else a + b + 2, a * b + 1, a + b + 10)], "%d + %d = <b>%d l</b>." % (a, b, a + b))
        k = ri(2, 6)
        if lv == 2:
            return mcq("Ile szklanek po pół litra napełnisz z %d litrów soku?" % k, str(2 * k), [str(k), str(k + 2), str(4 * k)], "Z 1 litra są 2 szklanki po pół litra, więc z %d litrów <b>%d</b>." % (k, 2 * k))
        return mcq("Ile to mililitrów: %d l?" % k, "%s ml" % num(1000 * k), ["%s ml" % num(x) for x in (100 * k, 10 * k, 10000 * k)], "1 l = 1000 ml, więc <b>%s ml</b>." % num(1000 * k))

    def temp():
        if lv < 3:
            return None
        a = ri(-5, 12)
        d = ri(2, 9)
        if R.random() < 0.5:
            v = a + d
            return mcq("Rano termometr pokazuje %s °C. W południe jest o %d stopni cieplej. Ile stopni jest w południe?" % (str(a).replace("-", "−"), d), "%s °C" % str(v).replace("-", "−"),
                       ["%s °C" % str(x).replace("-", "−") for x in (a - d, v + 1, -v if v else v + 2)], "%s + %d = <b>%s °C</b>." % (str(a).replace("-", "−"), d, str(v).replace("-", "−")))
        return mcq("Rano jest %d °C, w nocy %d °C. O ile stopni cieplej jest rano?" % (a + d, a) if a >= 0 else "Rano jest %d °C, w nocy %s °C. O ile stopni cieplej jest rano?" % (a + d, str(a).replace("-", "−")),
                   "o %d °C" % d, ["o %d °C" % x for x in (abs(2 * a + d) if abs(2 * a + d) != d else d + 3, d + 1, d + 10)], "Różnica to <b>%d °C</b>." % d)

    def obw():
        if lv == 1:
            return None
        a, b = ri(2, 9), ri(2, 9)
        if a == b:
            return mcq("Kwadrat ma bok %d cm. Ile wynosi jego obwód?" % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, a * a + 1 if a * a != 4 * a else 3 * a, 4 * a + 4)], "4 · %d = <b>%d cm</b>." % (a, 4 * a))
        v = 2 * (a + b)
        return mcq("Prostokąt ma boki %d cm i %d cm. Ile wynosi jego obwód?" % (a, b), "%d cm" % v, ["%d cm" % x for x in (a + b, a * b if a * b != v else v + 2, 2 * a + b)],
                   "%d + %d + %d + %d = <b>%d cm</b>." % (a, b, a, b, v))

    sets = [("Długość", [(dl, 20)]), ("Masa", [(masa, 20)]), ("Pojemność" if lv > 1 else "Długość i masa", [(poj, 20)] if lv > 1 else [(dl, 10), (masa, 10)]),
            ("Temperatura i obwód" if lv == 3 else "Obwód" if lv == 2 else "Porównywanie", [(temp, 10), (obw, 10)] if lv == 3 else [(obw, 20)] if lv == 2 else [(dl, 10), (masa, 10)]),
            ("Wszystko razem", [(dl, 7), (masa, 7), (poj if lv > 1 else dl, 6)])]
    std = {1: "Porównywanie długości i masy, mierzenie linijką w centymetrach, ważenie i porównywanie przedmiotów.",
           2: "Pomiar długości w centymetrach i metrach, masy w kilogramach, pojemności w litrach, obwód prostokąta.",
           3: "Jednostki długości (mm, cm, m), masy (g, kg), pojemności (ml, l), temperatura i obwód figur."}[lv]
    return unit("mierzenie", "M", "Mierzenie: długość, masa i pojemność", "Mierzenie", std,
                "Darmowe karty pracy z matematyki dla klasy %d: mierzenie długości, masy i pojemności. 100 zadań z odpowiedziami." % lv,
                "1 m = 100 cm, 1 kg = 1000 g" if lv > 1 else "Linijką mierzymy w centymetrach", "Zawsze zapisuj jednostkę", sets,
                ["Długość mierzymy w centymetrach i metrach, masę w gramach i kilogramach, a pojemność w litrach.",
                 "1 metr to 100 centymetrów, 1 kilogram to 1000 gramów, a 1 litr to 1000 mililitrów."],
                [("Ile to centymetrów: 2 m?", ["1 m = 100 cm", "2 · 100 = 200"], "200 cm"), ("Ile ważą razem 3 kg i 4 kg?", ["3 + 4 = 7"], "7 kg")],
                [["1 m = 10 cm", "1 m = 100 cm"], ["Linijkę przykładam od kreski 1", "Mierzymy od kreski 0"]],
                [("Jak ćwiczyć mierzenie w domu?", "Mierzcie linijką i miarką przedmioty w domu, ważcie owoce w sklepie i porównujcie, co jest cięższe."),
                 ("Ile gramów ma kilogram?", "1 kilogram to 1000 gramów.")])


# ============================================================ Figury
COLS = [(FILL, GREEN), ("#fde7b0", INK), ("#cfe0f5", INK), ("#f6d0d0", INK), ("#e3d7f5", INK)]


def fig_svg(kind):
    """figura w losowym rozmiarze, kolorze i położeniu"""
    import math
    f, st = R.choice(COLS)
    sc = R.uniform(0.7, 1.0)
    cx, cy = 70 + R.randint(-8, 8), 55
    rot = R.choice([0, 15, 30, 45, 60, 90]) if kind != "koło" else 0
    def poly(pts):
        out = []
        for x, y in pts:
            a = math.radians(rot)
            x, y = x * sc, y * sc
            out.append("%.1f,%.1f" % (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
        return "<polygon points='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (" ".join(out), f, st)
    if kind == "koło":
        s = "<circle cx='%d' cy='%d' r='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, 42 * sc, f, st)
    elif kind == "kwadrat":
        s = poly([(-34, -34), (34, -34), (34, 34), (-34, 34)])
    elif kind == "prostokąt":
        w = R.choice([48, 52, 44])
        s = poly([(-w, -24), (w, -24), (w, 24), (-w, 24)])
    elif kind == "trójkąt":
        s = poly([(0, -42), (R.choice([40, 34, 46]), 34), (-R.choice([40, 30, 46]), 34)])
    else:
        n = 5 if kind == "pięciokąt" else 6
        s = poly([(42 * math.cos(math.radians(360.0 * i / n - 90)), 42 * math.sin(math.radians(360.0 * i / n - 90))) for i in range(n)])
    return wrap(140, 110, s, "figura")


FIG = {"koło": (0, "nie ma boków ani wierzchołków"), "trójkąt": (3, "ma 3 boki"), "kwadrat": (4, "ma 4 równe boki i 4 kąty proste"),
       "prostokąt": (4, "ma 4 kąty proste, a przeciwne boki są równe"), "pięciokąt": (5, "ma 5 boków"), "sześciokąt": (6, "ma 6 boków")}


def figury(lv):
    names = ["koło", "trójkąt", "kwadrat", "prostokąt"] + (["pięciokąt", "sześciokąt"] if lv > 1 else [])

    def nazwa():
        k = ch(names)
        return mcq("Jak nazywa się ta figura?" + fig_svg(k), k, R.sample([n for n in names if n != k], 3), "To jest <b>%s</b>: %s." % (k, FIG[k][1]))

    def boki():
        k = ch([n for n in names if n != "koło"])
        n = FIG[k][0]
        return mcq("Ile boków ma ta figura?" + fig_svg(k), str(n), [str(x) for x in (n + 1, n - 1, n + 2)], "%s ma <b>%d</b> %s." % (cap(k), n, pl(n, "bok", "boki", "boków")))

    def ktora():
        k = ch(names)
        return mcq("Która figura %s?" % FIG[k][1], k, R.sample([n for n in names if n != k and not (k == "kwadrat" and n == "prostokąt")], 3),
                   "<b>%s</b> %s." % (cap(k), FIG[k][1]))

    def wierz():
        k = ch([n for n in names if n != "koło"])
        n = FIG[k][0]
        return mcq("Ile wierzchołków ma ta figura?" + fig_svg(k), str(n), [str(x) for x in (n + 1, n - 1, 2 * n)], "%s ma tyle wierzchołków, ile boków: <b>%d</b>." % (cap(k), n))

    def ile_fig():
        k = ch(["trójkąt", "kwadrat", "koło"])
        n = ri(2, 6)
        other = [x for x in ["trójkąt", "kwadrat", "koło"] if x != k]
        m = ri(1, 4)
        s = []
        shapes = [k] * n + [ch(other) for _ in range(m)]
        R.shuffle(shapes)
        for i, sh in enumerate(shapes):
            x = 10 + i * 46
            if sh == "koło":
                s.append("<circle cx='%d' cy='30' r='18' fill='%s' stroke='%s' stroke-width='1.5'/>" % (x + 18, FILL, GREEN))
            elif sh == "kwadrat":
                s.append("<rect x='%d' y='12' width='36' height='36' fill='#fde7b0' stroke='%s' stroke-width='1.5'/>" % (x, INK))
            else:
                s.append("<polygon points='%d,12 %d,48 %d,48' fill='#cfe0f5' stroke='%s' stroke-width='1.5'/>" % (x + 18, x + 36, x, INK))
        pic = wrap(20 + len(shapes) * 46, 60, "".join(s), "rząd figur")
        gen = {"trójkąt": "trójkątów", "kwadrat": "kwadratów", "koło": "kół"}[k]
        acc = {"trójkąt": "trójkąty", "kwadrat": "kwadraty", "koło": "koła"}[k]
        return mcq("Ile jest %s?" % gen + pic, str(n), [str(x) for x in (n + 1, n - 1 if n > 1 else n + 2, n + m)], "Liczymy tylko %s: <b>%d</b>." % (acc, n))

    def bryly():
        rows = [("piłka", "kula"), ("kostka do gry", "sześcian"), ("puszka", "walec"), ("czapka urodzinowa", "stożek"), ("pudełko po butach", "prostopadłościan"), ("pomarańcza", "kula"),
                ("rolka papieru", "walec"), ("lizak w kształcie kulki", "kula"), ("klocek w kształcie kostki", "sześcian"), ("lejek", "stożek"),
                ("kostka cukru", "sześcian"), ("świeca w kształcie słupka", "walec"), ("rożek do lodów", "stożek"), ("cegła", "prostopadłościan"), ("pudełko zapałek", "prostopadłościan"),
                ("arbuz", "kula"), ("słoik", "walec"), ("pudełko od soku", "prostopadłościan")]
        a, b = ch(rows)
        opts = ["kula", "sześcian", "walec", "stożek", "prostopadłościan"]
        return mcq("Jaką bryłę przypomina %s?" % a, b, R.sample([o for o in opts if o != b], 3), "%s przypomina <b>%s</b>." % (cap(a), b))

    def obwod():
        if lv < 3:
            return None
        k = ch(["trójkąt", "kwadrat", "prostokąt"])
        if k == "kwadrat":
            a = ri(2, 12)
            return mcq("Kwadrat ma bok %d cm. Oblicz jego obwód." % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, 3 * a, 4 * a + 4)], "4 · %d = <b>%d cm</b>." % (a, 4 * a))
        if k == "prostokąt":
            a, b = ri(3, 15), ri(2, 9)
            if a == b:
                return None
            v = 2 * a + 2 * b
            return mcq("Prostokąt ma boki %d cm i %d cm. Oblicz jego obwód." % (a, b), "%d cm" % v, ["%d cm" % x for x in (a + b, a * b if a * b != v else v + 4, v + 2)], "%d + %d + %d + %d = <b>%d cm</b>." % (a, b, a, b, v))
        a, b, c = ri(3, 9), ri(3, 9), ri(3, 9)
        if a + b <= c or a + c <= b or b + c <= a:
            return None
        v = a + b + c
        return mcq("Trójkąt ma boki %d cm, %d cm i %d cm. Oblicz jego obwód." % (a, b, c), "%d cm" % v, ["%d cm" % x for x in (v + 1, a + b, 3 * a if 3 * a != v else v + 3)], "%d + %d + %d = <b>%d cm</b>." % (a, b, c, v))

    def symetria():
        rows = [("motyl", "tak"), ("liść klonu", "tak"), ("litera A", "tak"), ("litera F", "nie"), ("serce", "tak"), ("litera R", "nie"), ("koło", "tak"), ("litera G", "nie"), ("kwadrat", "tak"), ("cyfra 7", "nie"), ("litera H", "tak"), ("litera J", "nie"), ("litera M", "tak"), ("litera L", "nie"), ("litera T", "tak"), ("litera P", "nie"),
                ("trójkąt równoboczny", "tak"), ("litera Z", "nie"), ("litera O", "tak"), ("cyfra 4", "nie"), ("cyfra 8", "tak"), ("litera K", "nie")]
        a, b = ch(rows)
        return mcq("Czy %s ma oś symetrii?" % a, b, ["nie" if b == "tak" else "tak", "tylko czasem", "nie da się sprawdzić"],
                   "%s – <b>%s</b>." % (cap(a), "ma oś symetrii" if b == "tak" else "nie ma osi symetrii"))

    sets = [("Nazwy figur", [(nazwa, 20)]), ("Boki i wierzchołki", [(boki, 10), (wierz, 10)]), ("Cechy figur", [(ktora, 2), (ile_fig, 18)]),
            ("Obwód" if lv == 3 else "Liczymy figury", [(obwod, 20)] if lv == 3 else [(ile_fig, 20)]),
            ("Bryły i symetria", [(bryly, 10), (symetria, 10)])]
    title = "Figury geometryczne" if lv < 3 else "Figury i obwód"
    slug = "figury-geometryczne" if lv < 3 else "figury-i-obwod"
    std = {1: "Rozpoznawanie koła, kwadratu, prostokąta i trójkąta, liczenie boków i wierzchołków, rozpoznawanie brył w otoczeniu.",
           2: "Nazywanie figur (także pięciokąt i sześciokąt), boki i wierzchołki, cechy kwadratu i prostokąta, bryły i oś symetrii.",
           3: "Figury płaskie i ich cechy, obliczanie obwodu trójkąta, kwadratu i prostokąta, bryły i oś symetrii."}[lv]
    return unit(slug, "G", title, title, std,
                "Darmowe karty pracy z matematyki dla klasy %d: %s – nazwy figur, boki, wierzchołki%s i bryły. 100 zadań z odpowiedziami." % (lv, title.lower(), ", obwód" if lv == 3 else ""),
                "Kwadrat też jest prostokątem" if lv > 1 else "Policz boki, a poznasz figurę", "Obwód to suma długości wszystkich boków" if lv == 3 else "Trójkąt ma 3 boki, kwadrat 4", sets,
                ["Figury rozpoznajemy po liczbie boków i wierzchołków. Trójkąt ma 3 boki, kwadrat i prostokąt mają po 4.",
                 "Kwadrat ma wszystkie boki równe. Prostokąt ma równe przeciwległe boki. Koło nie ma boków."] +
                (["Obwód figury to suma długości wszystkich jej boków."] if lv == 3 else []),
                [("Ile boków ma pięciokąt?", ["Pięć – jak w nazwie."], "5"), ("Prostokąt ma boki 5 cm i 3 cm. Obwód?", ["5 + 3 + 5 + 3 = 16"], "16 cm")],
                [["Koło ma jeden bok", "Koło nie ma boków ani wierzchołków"], ["Obwód prostokąta to 5 + 3", "Dodajemy wszystkie cztery boki: 5 + 3 + 5 + 3"]],
                [("Jak ćwiczyć figury w domu?", "Szukajcie figur w otoczeniu: okno to prostokąt, zegar to koło, kanapka przecięta na skos to trójkąty."),
                 ("Czy kwadrat jest prostokątem?", "Tak. Kwadrat ma 4 kąty proste jak prostokąt, a dodatkowo wszystkie boki równe.")])


# ============================================================ Zadania tekstowe
def zadania(lv):
    N = 100 if lv == 2 else 1000

    def dwa():
        n = K.name()
        a = ri(20, 60) if lv == 2 else ri(120, 600)
        b = ri(5, 25) if lv == 2 else ri(30, 200)
        c = ri(5, 20) if lv == 2 else ri(20, 150)
        v = a + b - c
        if v <= 0 or a + b > N:
            return None
        f = thing()
        return mcq("%s ma %s. Dostaje jeszcze %s, a potem oddaje %s. Ile %s ma teraz?" % (n, npl(a, *f), npl(b, *f), npl(c, *f), f[2]), npl(v, *f),
                   [npl(w, *f) for w in (a + b + c, a - b + c if a - b + c > 0 else v + 10, v + 10, a + b)], "%s + %s − %s = <b>%s</b>." % (num(a), num(b), num(c), num(v)))

    def wiecej():
        n1, n2 = K.name(), K.name()
        if n1 == n2:
            return None
        a = ri(10, 50) if lv == 2 else ri(100, 500)
        d = ri(3, 30) if lv == 2 else ri(20, 300)
        f = thing()
        if R.random() < 0.5:
            v = a + d
            if v > N:
                return None
            return mcq("%s ma %s, a %s ma o %s więcej. Ile %s ma %s?" % (n1, npl(a, *f), n2, num(d), f[2], n2), npl(v, *f), [npl(w, *f) for w in (a - d if a > d else v + 1, v + 10, d)],
                       "O %s więcej, czyli %s + %s = <b>%s</b>." % (num(d), num(a), num(d), num(v)))
        v = a - d
        if v <= 0:
            return None
        return mcq("%s ma %s, a %s ma o %s mniej. Ile %s ma %s?" % (n1, npl(a, *f), n2, num(d), f[2], n2), npl(v, *f), [npl(w, *f) for w in (a + d, v + 10, d)],
                   "O %s mniej, czyli %s − %s = <b>%s</b>." % (num(d), num(a), num(d), num(v)))

    def razy():
        a = ri(2, 9)
        k = ri(2, 5 if lv == 2 else 9)
        if a * k > N:
            return None
        n1, n2 = K.name(), K.name()
        if n1 == n2:
            return None
        f = thing()
        if R.random() < 0.5:
            return mcq("%s ma %s, a %s ma %d razy więcej. Ile %s ma %s?" % (n1, npl(a, *f), n2, k, f[2], n2), npl(a * k, *f), [npl(w, *f) for w in (a + k, a * k + a, a * k - k)],
                       "%d razy więcej, czyli %d · %d = <b>%d</b>." % (k, a, k, a * k))
        return mcq("%s ma %s, a %s ma %d razy mniej. Ile %s ma %s?" % (n1, npl(a * k, *f), n2, k, f[2], n2), npl(a, *f), [npl(w, *f) for w in (a * k - k, a + 1, a * k + k)],
                   "%d razy mniej, czyli %d : %d = <b>%d</b>." % (k, a * k, k, a))

    def cena():
        n = K.name()
        k = ri(2, 6)
        p = ri(2, 9) if lv == 2 else ri(5, 40)
        pay = 50 if k * p < 50 else 100 if k * p < 100 else 200
        if pay > N or k * p >= pay:
            return None
        v = pay - k * p
        return mcq("%s kupuje %s po %d zł i płaci banknotem %d zł. Ile reszty dostaje?" % (n, npl(k, "zeszyt", "zeszyty", "zeszytów"), p, pay), zl(100 * v),
                   [zl(100 * w) for w in (pay - p, k * p, v + 10)], "%d · %d zł = %d zł, %d zł − %d zł = <b>%d zł</b>." % (k, p, k * p, pay, k * p, v))

    def grupy():
        k = ri(2, 6 if lv == 2 else 9)
        a = ri(2, 6 if lv == 2 else 9)
        r = 0 if lv == 2 else ri(0, a - 1)
        tot = k * a + r
        if r:
            return mcq("%d dzieci jedzie na wycieczkę. W jednym samochodzie mieszczą się %d dzieci. Ile samochodów trzeba?" % (tot, a), str(k + 1), [str(k), str(k + 2), str(tot - a)],
                       "%d : %d = %d r. %d. Reszta dzieci też musi jechać, więc potrzeba <b>%d</b> samochodów." % (tot, a, k, r, k + 1))
        return mcq("%d dzieci ustawia się w pary po %d. Ile jest grup?" % (tot, a) if a != 2 else "%d dzieci ustawia się w pary. Ile jest par?" % tot, str(k), [str(k + 1), str(tot - a), str(k * 2 if k * 2 != k else k + 3)],
                   "%d : %d = <b>%d</b>." % (tot, a, k))

    def czas():
        n = K.name()
        a = ri(20, 50)
        b = ri(10, 40)
        v = a + b
        return mcq("%s czyta książkę %d minut, a potem gra w piłkę %d minut. Ile minut to razem?" % (n, a, b), "%d minut" % v if v % 10 not in (2, 3, 4) or v % 100 in (12, 13, 14) else "%d minuty" % v,
                   ["%d minut" % w if w % 10 not in (2, 3, 4) else "%d minuty" % w for w in (a - b if a > b else v + 5, v + 10, v - 10)], "%d + %d = <b>%d</b> minut." % (a, b, v))

    sets = [("Zadania o więcej i mniej", [(wiecej, 20)]), ("Zadania z dwoma działaniami", [(dwa, 20)]), ("Razy więcej, razy mniej", [(razy, 20)]),
            ("Zakupy i reszta", [(cena, 14), (czas, 6)]), ("Wszystko razem", [(grupy, 8), (wiecej, 4), (dwa, 4), (razy, 4)])]
    return unit("zadania-tekstowe", "L", "Zadania z treścią", "Zadania z treścią",
                "Rozwiązywanie zadań z treścią w zakresie %d: o więcej i o mniej, razy więcej i razy mniej, zadania z dwoma działaniami, zakupy i czas." % N,
                "Darmowe karty pracy z matematyki dla klasy %d: zadania z treścią – o więcej, razy więcej, zakupy i reszta. 100 zadań z odpowiedziami." % lv,
                "Przeczytaj, zapisz działanie, policz", "„O więcej” to dodawanie, „razy więcej” to mnożenie", sets,
                ["Przeczytaj zadanie dwa razy. Zapisz, co wiesz, i czego szukasz.",
                 "„O 5 więcej” oznacza dodawanie: + 5. „5 razy więcej” oznacza mnożenie: · 5. „O 5 mniej” to odejmowanie, a „5 razy mniej” to dzielenie."],
                [("Ola ma 12 naklejek, a Kuba 3 razy więcej. Ile naklejek ma Kuba?", ["3 razy więcej to mnożenie: 12 · 3."], "36 naklejek"),
                 ("Antek ma 40 zł. Kupuje 3 zeszyty po 5 zł. Ile mu zostaje?", ["3 · 5 = 15", "40 − 15 = 25"], "25 zł")],
                [["„3 razy więcej” liczę jako + 3", "„3 razy więcej” to · 3"], ["Zapominam o odpowiedzi", "Na końcu zapisz odpowiedź pełnym zdaniem"]],
                [("Jak pomóc dziecku w zadaniach z treścią?", "Poproś, by opowiedziało zadanie własnymi słowami i narysowało je. Rysunek często pokazuje, jakie działanie wybrać."),
                 ("Czy trzeba pisać odpowiedź?", "Tak. Krótka odpowiedź zdaniem pomaga sprawdzić, czy wynik ma sens.")])


def units(lv):
    if lv == 1:
        return [lambda: liczby(1), lambda: dod(1, 10), lambda: dod(1, 20), lambda: pieniadze(1), lambda: zegar_kal(1), lambda: mierzenie(1), lambda: figury(1)]
    if lv == 2:
        return [lambda: liczby(2), lambda: dod(2, 100), lambda: mnozenie(2), lambda: zadania(2), lambda: pieniadze(2), lambda: zegar_kal(2), lambda: mierzenie(2), lambda: figury(2)]
    return [lambda: liczby(3), lambda: dod(3, 1000), lambda: mnozenie(3, "mn"), lambda: mnozenie(3, "dz"), lambda: zadania(3), lambda: pieniadze(3),
            lambda: zegar_kal(3), lambda: mierzenie(3), lambda: figury(3)]
