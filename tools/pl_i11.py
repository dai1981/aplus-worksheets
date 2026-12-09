# -*- coding: utf-8 -*-
"""Polska / Informatyka, liceum klasa 2 i 3 (podstawa programowa dla liceum, zakres podstawowy): algorytmy na liczbach i napisach,
systemy pozycyjne, sortowanie, arkusz i bazy danych, strony WWW, grafika, sieci, licencje i nowe technologie."""
import math
from pl_inf import I
import pl_inf_gen as D
from pl_inf_gen import sq, nq, pyout, pynum, mil


def lst(xs):
    return "[" + ", ".join(repr(x) for x in xs) + "]"

VQ = "Co oznacza pojęcie „{k}”?"
VB = "Które pojęcie pasuje do opisu: {v}?"


def std(K, T, G, TF, a, b):
    return [("Pojęcia", [(K.P(T, VQ, VB), 20)]), ("Klasyfikacja", [(K.G(G), 20)]),
            ("Prawda czy fałsz?", [(K.TF(*TF, topic=a), 10), (K.TF(*TF, topic=b), 10)]),
            ("W praktyce", [(K.P(T, "Do czego służy „{k}”?"), 10), (K.G(G), 10)]),
            ("Ćwiczenia mieszane", [(K.P(T, VQ, VB), 7), (K.G(G), 7), (K.TF(*TF, topic=a), 6)])]


# ------------------------------------------------------------------ generatory
def nwd(R):
    k = R.randrange(4)
    a, b = R.randint(12, 200), R.randint(12, 200)
    g = math.gcd(a, b)
    if k == 0:
        return nq("Ile wynosi NWD(%d, %d)?" % (a, b), g, [a * b // g, min(a, b), g * 2, abs(a - b)], "", "Algorytm Euklidesa: zamieniamy (a, b) na (b, a mod b), aż b = 0. NWD = %d." % g)
    if k == 1:
        lcm = a * b // g
        return nq("Ile wynosi NWW(%d, %d)?" % (a, b), lcm, [a * b, g, lcm // 2 if lcm % 2 == 0 else lcm + a, a + b], "", "NWW = a · b : NWD = %d · %d : %d = %s." % (a, b, g, mil(lcm)))
    if k == 2:
        x, y, n = max(a, b), min(a, b), 0
        while y:
            x, y = y, x % y
            n += 1
        return nq("Ile razy wykona się pętla <b>while b != 0: a, b = b, a %% b</b> dla a = %d i b = %d?" % (max(a, b), min(a, b)), n, [n + 1, n - 1 if n > 1 else n + 2, g, n + 3], "",
                  "Liczymy kolejne reszty aż do zera: %d obrotów pętli." % n)
    lines = ["a, b = %d, %d" % (a, b), "while b != 0:", "  a, b = b, a % b", "print(a)"]
    return pynum(lines, [b, a % b if a % b else a, g * 2, a * b // g], "To algorytm Euklidesa z dzieleniem z resztą; wynik to NWD = %d." % g)


def _primes(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(n + 1) if s[i]]


def pierwsze(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([10, 20, 30, 40, 50, 60, 100])
        c = len(_primes(n))
        return nq("Ile jest liczb pierwszych nie większych niż %d?" % n, c, [c + 1, c - 1, n // 2, n // 3], "", "Sito Eratostenesa zostawia: %s." % ", ".join(map(str, _primes(n))))
    if k == 1:
        n = R.choice([x for x in range(51, 200) if x % 2 and x % 5])
        p = n in _primes(200)
        d = next((i for i in range(3, int(n ** 0.5) + 1, 2) if n % i == 0), None)
        return sq("Czy liczba <b>%d</b> jest pierwsza?" % n, "tak" if p else "nie, dzieli się przez %d" % d,
                  ["nie, dzieli się przez 2", "nie, dzieli się przez 5", "tak" if not p else "nie, dzieli się przez 3"] + (["nie, dzieli się przez 7"] if not p and d != 7 else ["nie, dzieli się przez 11"]),
                  ("Sprawdzamy dzielniki do √%d; żaden nie dzieli %d." % (n, n)) if p else "%d = %d · %d." % (n, d, n // d))
    if k == 2:
        n = R.choice([30, 40, 50, 60, 100])
        p = R.choice([2, 3, 5, 7])
        first = p * p
        return nq("W sicie Eratostenesa do %d skreślamy wielokrotności liczby %d. Od której liczby zaczynamy skreślanie?" % (n, p), first, [p * 2, p, p + 1, p * 3], "",
                  "Mniejsze wielokrotności %d zostały już skreślone wcześniej, więc zaczynamy od %d · %d = %d." % (p, p, p, first))
    n = R.choice([12, 18, 20, 24, 28, 36, 40, 45, 48, 60, 72, 84, 90, 96, 120])
    f, m, i = [], n, 2
    while m > 1:
        while m % i == 0:
            f.append(i)
            m //= i
        i += 1
    a = " · ".join(map(str, f))
    w = [" · ".join(map(str, f[:-1] + [f[-1] * 2])), " · ".join(map(str, f[:-1] + [f[-1] + 2])), " · ".join(map(str, [f[0] * f[1]] + f[2:])), " · ".join(map(str, [n // 2, 2])), " · ".join(map(str, f + [1]))]
    return sq("Jaki jest rozkład liczby <b>%d</b> na czynniki pierwsze?" % n, a, w, "Dzielimy przez najmniejszą liczbę pierwszą tak długo, jak się da: %d = %s." % (n, a))


def horner(R):
    k = R.randrange(3)
    if k == 0:
        base = R.choice([2, 3, 5, 8])
        dig = [R.randrange(1, base)] + [R.randrange(base) for _ in range(R.randint(2, 3))]
        v = 0
        for d in dig:
            v = v * base + d
        s = "".join(map(str, dig))
        return nq("Ile wynosi liczba <b>%s</b> zapisana w systemie o podstawie %d, w systemie dziesiętnym?" % (s, base), v,
                  [int(s), v + 1, sum(dig) * base, v - base], "", "Schemat Hornera: zaczynamy od 0 i dla każdej cyfry liczymy w · %d + cyfra. Wynik: %d." % (base, v))
    if k == 1:
        x = R.randint(2, 4)
        c = [R.randint(1, 5) for _ in range(4)]
        v = 0
        for a in c:
            v = v * x + a
        poly = "%sx³ + %sx² + %sx + %d" % tuple([str(a) if a != 1 else "" for a in c[:3]] + [c[3]])
        return nq("Oblicz schematem Hornera wartość W(x) = %s dla x = %d." % (poly, x), v, [sum(c) * x, v + x, c[0] * x ** 3, v - c[3]], "",
                  "((%d · %d + %d) · %d + %d) · %d + %d = %d." % (c[0], x, c[1], x, c[2], x, c[3], v))
    n = R.randint(20, 120)
    base = R.choice([2, 3, 8])
    s, m = "", n
    while m:
        s = str(m % base) + s
        m //= base
    return sq("Jak zapisać liczbę <b>%d</b> w systemie o podstawie %d?" % (n, base), s, [s[::-1] if s[::-1] != s else s + "0", s + "1", str(n % base) + s, s[1:] or "1"],
              "Dzielimy przez %d i zapisujemy reszty od ostatniej do pierwszej: %s." % (base, s))


def scalanie(R):
    k = R.randrange(3)
    if k == 0:
        a = sorted(R.sample(range(1, 50), 3))
        b = sorted(R.sample([x for x in range(1, 50) if x not in a], 3))
        m = sorted(a + b)
        i = R.randint(2, 5)
        return sq("Scalamy posortowane listy %s i %s. Jaki element znajdzie się na pozycji %d (licząc od 1)?" % (lst(a), lst(b), i), str(m[i - 1]),
                  [str(x) for x in m if x != m[i - 1]], "Scalona lista: %s." % lst(m))
    if k == 1:
        n = R.choice([8, 16, 32, 64, 128, 1024])
        l = int(math.log2(n))
        return nq("Sortowanie przez scalanie dzieli listę o %d elementach na połowy. Ile poziomów podziału jest potrzebnych, aby dojść do list jednoelementowych?" % n, l,
                  [n // 2, l + 1, n, l * 2], "", "Każdy poziom dzieli długość przez 2: 2 do potęgi %d = %d." % (l, n))
    xs = R.sample(range(1, 30), 6)
    p = xs[0]
    left = [x for x in xs[1:] if x < p]
    right = [x for x in xs[1:] if x > p]
    if not left or not right:
        return None
    return sq("Sortowanie szybkie z pivotem %d (pierwszy element) dzieli listę %s. Jakie elementy trafią do lewej części?" % (p, lst(xs)), lst(left),
              [lst(right), lst(sorted(xs[1:])[:len(left) + 1]), lst(xs[1:len(left) + 1]) if xs[1:len(left) + 1] != left else lst(left + right[:1])],
              "Do lewej części trafiają elementy mniejsze od pivota %d, w kolejności z listy." % p)


SLOWA = ["kajak", "radar", "potop", "kot", "anna", "oko", "kotek", "python", "zakaz", "rotor", "las", "sedes", "informatyka", "kobyła"]


def napisy(R):
    k = R.randrange(4)
    w = R.choice(SLOWA)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(s == s[::-1])"], ["False" if w == w[::-1] else "True", "kajak", "1", "None"],
                     "s[::-1] to napis odwrócony; „%s” %s palindromem." % (w, "jest" if w == w[::-1] else "nie jest"))
    if k == 1:
        a, b = R.choice([("kot", "tok"), ("lato", "tola"), ("mapa", "pama"), ("serwer", "werser"), ("lis", "sil"), ("lampa", "palma"), ("kran", "nark"), ("dom", "mod")])
        if R.random() < 0.4:
            b = b[:-1] + ("a" if b[-1] != "a" else "o")
        return pyout(["a = '%s'" % a, "b = '%s'" % b, "print(sorted(a) == sorted(b))"], ["True" if sorted(a) != sorted(b) else "False", "None", "0", "1"],
                     "Słowa są anagramami, gdy po posortowaniu liter dają ten sam ciąg.")
    if k == 2:
        ch = R.choice(sorted(set(w)))
        return pynum(["s = '%s'" % w, "print(s.count('%s'))" % ch], [len(w), w.count(ch) + 1, w.index(ch) + 1 if w.index(ch) + 1 != w.count(ch) else len(w) - 1, 0],
                     "count liczy wystąpienia litery „%s” w napisie: %d." % (ch, w.count(ch)))
    return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[0:3], w[1:5], w[2:4], w[:4]], "Wycinek s[1:4] obejmuje znaki o indeksach 1, 2 i 3: „%s”." % w[1:4])


KLASY = [("1a", "Kowalska"), ("1b", "Nowak"), ("2a", "Wiśniewski"), ("2b", "Zielińska")]
UCZ = [("Zuzia", "1a"), ("Kuba", "1b"), ("Lena", "2a"), ("Antek", "1a"), ("Julia", "2b"), ("Szymon", "1b"), ("Maja", "2a")]


def join(R):
    rows = R.sample(UCZ, 5)
    t1 = "<b>Uczen</b><table class='sn-table'><tr><th>imie</th><th>klasa</th></tr>" + "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows) + "</table>"
    t2 = "<b>Klasa</b><table class='sn-table'><tr><th>klasa</th><th>wychowawca</th></tr>" + "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in KLASY) + "</table>"
    wych = dict(KLASY)
    k = R.randrange(3)
    if k == 0:
        r = R.choice(rows)
        return sq(t1 + t2 + "Jaki wychowawca pojawi się obok imienia %s?<span class='code'>SELECT u.imie, k.wychowawca FROM Uczen u JOIN Klasa k ON u.klasa = k.klasa;</span>" % r[0],
                  wych[r[1]], [w for c, w in KLASY if c != r[1]], "JOIN łączy wiersze o tej samej klasie: %s jest w klasie %s, wychowawca: %s." % (r[0], r[1], wych[r[1]]))
    if k == 1:
        c, w = R.choice(KLASY)
        n = sum(1 for r in rows if r[1] == c)
        return nq(t1 + t2 + "Ile wierszy zwróci to zapytanie?<span class='code'>SELECT u.imie FROM Uczen u JOIN Klasa k ON u.klasa = k.klasa WHERE k.wychowawca = &#39;%s&#39;;</span>" % w,
                  n if n else 0, [n + 1, 5, 4 - n if 4 - n != n else 3, 2 if n != 2 else 1], "", "Pasują uczniowie z klasy %s: %d." % (c, n)) if n else None
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    c = R.choice(sorted(g))
    return nq(t1 + "Jaka liczba pojawi się obok klasy %s?<span class='code'>SELECT klasa, COUNT(*) FROM Uczen GROUP BY klasa;</span>" % c, g[c],
              [len(rows), g[c] + 1, len(g), max(g.values()) + 1], "", "GROUP BY liczy uczniów w każdej klasie osobno: w %s jest %d." % (c, g[c]))


TAGI = [("&lt;h1&gt;", "nagłówek najwyższego stopnia"), ("&lt;p&gt;", "akapit tekstu"), ("&lt;a href=…&gt;", "odnośnik do innej strony"), ("&lt;img src=…&gt;", "obrazek"),
        ("&lt;ul&gt;", "listę wypunktowaną"), ("&lt;ol&gt;", "listę numerowaną"), ("&lt;li&gt;", "element listy"), ("&lt;table&gt;", "tabelę"), ("&lt;br&gt;", "przejście do nowej linii"),
        ("&lt;strong&gt;", "ważny, pogrubiony tekst")]
CSS = [("color", "kolor tekstu"), ("background-color", "kolor tła"), ("font-size", "rozmiar czcionki"), ("font-family", "krój czcionki"), ("text-align", "wyrównanie tekstu"),
       ("margin", "margines zewnętrzny elementu"), ("padding", "odstęp treści od krawędzi"), ("border", "obramowanie"), ("width", "szerokość elementu")]


def www(R):
    k = R.randrange(4)
    if k == 0:
        t, v = R.choice(TAGI)
        return sq("Co tworzy znacznik HTML <b>%s</b>?" % t, v, [y for x, y in TAGI if x != t], "Znacznik %s tworzy %s." % (t, v))
    if k == 1:
        t, v = R.choice(TAGI)
        return sq("Którym znacznikiem HTML utworzysz %s?" % v, t, [x for x, y in TAGI if x != t], "%s – %s." % (t, v))
    if k == 2:
        p, v = R.choice(CSS)
        return sq("Co ustawia właściwość CSS <b>%s</b>?" % p, v, [y for x, y in CSS if x != p], "%s ustawia %s." % (p, v))
    sel, a = R.choice([("p", "wszystkie akapity"), (".uwaga", "elementy z atrybutem class=&quot;uwaga&quot;"), ("#menu", "element z atrybutem id=&quot;menu&quot;"), ("h1", "wszystkie nagłówki h1")])
    others = [y for s2, y in [("p", "wszystkie akapity"), (".uwaga", "elementy z atrybutem class=&quot;uwaga&quot;"), ("#menu", "element z atrybutem id=&quot;menu&quot;"), ("h1", "wszystkie nagłówki h1")] if s2 != sel]
    return sq("<span class='code'>%s { color: red; }</span>Których elementów dotyczy ta reguła CSS?" % sel, a, others, "Selektor z kropką wybiera klasę, z krzyżykiem – identyfikator, a sama nazwa – znacznik.")


# ------------------------------------------------------------------ tabele
LICZ = [("NWD", "największy wspólny dzielnik dwóch liczb"), ("NWW", "najmniejsza wspólna wielokrotność dwóch liczb"), ("algorytm Euklidesa", "wyznacza NWD przez powtarzanie dzielenia z resztą"),
        ("reszta z dzielenia", "wynik operacji a % b w Pythonie"), ("liczba pierwsza", "liczba większa od 1, która dzieli się tylko przez 1 i przez siebie"),
        ("liczba złożona", "liczba większa od 1, która ma więcej niż dwa dzielniki"), ("sito Eratostenesa", "algorytm wyznaczający wszystkie liczby pierwsze do n przez skreślanie wielokrotności"),
        ("rozkład na czynniki pierwsze", "zapis liczby jako iloczynu liczb pierwszych"), ("dzielnik", "liczba, przez którą dana liczba dzieli się bez reszty"), ("pierwiastek z n", "granica sprawdzania dzielników przy badaniu, czy n jest pierwsza")]
LICZ_TF = (["NWD(a, b) · NWW(a, b) = a · b.", "Algorytm Euklidesa kończy się, gdy reszta wynosi 0.", "Liczba 1 nie jest liczbą pierwszą.", "Wystarczy sprawdzać dzielniki do pierwiastka z n.",
            "Każdą liczbę większą od 1 można rozłożyć na czynniki pierwsze.", "2 jest jedyną parzystą liczbą pierwszą."],
           [("Liczba 1 jest liczbą pierwszą.", "Liczba pierwsza musi być większa od 1."), ("NWD dwóch liczb jest zawsze większe od obu liczb.", "NWD jest nie większy od mniejszej z nich."),
            ("Aby sprawdzić, czy 97 jest pierwsza, trzeba sprawdzić wszystkie liczby do 96.", "Wystarczy do pierwiastka z 97, czyli do 9."), ("Liczba 91 jest pierwsza.", "91 = 7 · 13.")])
SYS = [("system pozycyjny", "system, w którym wartość cyfry zależy od jej miejsca"), ("podstawa systemu", "liczba różnych cyfr i mnożnik kolejnych pozycji"),
       ("system dwójkowy", "system o podstawie 2, z cyframi 0 i 1"), ("system ósemkowy", "system o podstawie 8, z cyframi od 0 do 7"), ("system szesnastkowy", "system o podstawie 16, z cyframi 0–9 i A–F"),
       ("schemat Hornera", "sposób obliczania wartości liczby lub wielomianu przez kolejne mnożenie i dodawanie"), ("waga pozycji", "potęga podstawy, przez którą mnoży się cyfrę"),
       ("system rzymski", "system niepozycyjny, w którym wartość znaku nie zależy od miejsca"), ("bit", "najmniejsza jednostka informacji: 0 albo 1")]
SYS_TF = (["W systemie ósemkowym nie ma cyfry 8.", "Jedna cyfra szesnastkowa odpowiada czterem bitom.", "Schemat Hornera zmniejsza liczbę mnożeń.", "System rzymski nie jest pozycyjny.",
           "101 w systemie dwójkowym to 5."],
          [("W systemie dwójkowym są cyfry 0, 1 i 2.", "Są tylko cyfry 0 i 1."), ("Liczba 128 jest poprawnym zapisem w systemie ósemkowym.", "W systemie ósemkowym nie ma cyfry 8."),
           ("Wartość cyfry nie zależy od jej pozycji w systemie dziesiętnym.", "System dziesiętny jest pozycyjny."), ("F w systemie szesnastkowym oznacza 16.", "F oznacza 15.")])
SORT = [("sortowanie przez scalanie", "dzieli listę na połowy, sortuje je i scala w jedną uporządkowaną listę"), ("sortowanie szybkie", "dzieli listę względem pivota na elementy mniejsze i większe"),
        ("pivot", "element, względem którego sortowanie szybkie dzieli listę"), ("scalanie", "łączenie dwóch posortowanych list w jedną posortowaną"),
        ("dziel i zwyciężaj", "metoda dzielenia problemu na mniejsze podproblemy tego samego typu"), ("O(n log n)", "złożoność sortowania przez scalanie"),
        ("sortowanie bąbelkowe", "zamienia sąsiednie elementy, które są w złej kolejności"), ("stabilność sortowania", "zachowanie kolejności równych elementów")]
SORT_TF = (["Sortowanie przez scalanie ma złożoność O(n log n).", "Sortowanie szybkie korzysta z metody dziel i zwyciężaj.", "Scalanie dwóch posortowanych list da się wykonać w czasie liniowym.",
            "Dla dużych danych sortowanie przez scalanie jest szybsze niż bąbelkowe."],
           [("Sortowanie przez scalanie ma złożoność O(n²).", "Ma złożoność O(n log n)."), ("Pivot musi być zawsze największym elementem.", "Pivot może być dowolnym elementem."),
            ("Sortowanie bąbelkowe jest najszybsze dla miliona liczb.", "Ma złożoność O(n²) i jest bardzo wolne."), ("Scalać można tylko listy nieposortowane.", "Scala się listy posortowane.")])
NAP = [("napis", "ciąg znaków, w Pythonie typ str"), ("palindrom", "słowo czytane tak samo od lewej i od prawej, np. kajak"), ("anagram", "słowo z tych samych liter w innej kolejności"),
       ("indeks", "numer pozycji znaku w napisie, liczony od 0"), ("wycinek", "fragment napisu, np. s[1:4]"), ("len()", "funkcja podająca długość napisu"),
       ("count()", "metoda licząca wystąpienia fragmentu w napisie"), ("upper()", "metoda zamieniająca litery na wielkie"), ("kod ASCII", "liczba przypisana znakowi, np. A to 65")]
NAP_TF = (["W Pythonie pierwszy znak napisu ma indeks 0.", "s[::-1] odwraca napis.", "Napisy w Pythonie są niezmienne.", "Słowo kajak jest palindromem.", "lampa i palma to anagramy."],
          [("W Pythonie pierwszy znak napisu ma indeks 1.", "Indeksy zaczynają się od 0."), ("s[1:4] zawiera znak o indeksie 4.", "Koniec wycinka nie jest wliczany."),
           ("Słowo kotek jest palindromem.", "Czytane od tyłu daje ketok."), ("len('ala') zwraca 2.", "Zwraca 3.")])
ARK = [("adres względny", "adres komórki, który zmienia się przy kopiowaniu formuły"), ("adres bezwzględny", "adres z dolarami, np. $A$1, który się nie zmienia"),
       ("formuła", "wyrażenie zaczynające się od znaku ="), ("funkcja JEŻELI", "zwraca jedną z dwóch wartości zależnie od warunku"), ("filtr", "pokazuje tylko wiersze spełniające warunek"),
       ("sortowanie danych", "porządkowanie wierszy według wybranej kolumny"), ("tabela przestawna", "narzędzie do grupowania i podsumowania danych"),
       ("wykres kolumnowy", "wykres do porównywania wartości w kategoriach"), ("wykres liniowy", "wykres do pokazywania zmian w czasie"), ("mediana", "środkowa wartość uporządkowanych danych")]
ARK_G = {"wykres liniowy": ["temperatura w kolejnych dniach", "liczba ludności w kolejnych latach", "kurs waluty w kolejnych tygodniach"],
         "wykres kołowy": ["udział partii w wynikach wyborów", "struktura wydatków rodziny", "udział źródeł energii w produkcji prądu"],
         "wykres kolumnowy": ["liczba uczniów w klasach", "liczba medali poszczególnych krajów", "sprzedaż w różnych sklepach"]}
ARK_TF = (["Formuła w arkuszu zaczyna się od znaku =.", "$A$1 nie zmienia się przy kopiowaniu.", "Wykres liniowy dobrze pokazuje zmiany w czasie.", "Tabela przestawna grupuje i podsumowuje dane.",
           "Mediana jest mniej wrażliwa na wartości skrajne niż średnia."],
          [("Adres A1 nie zmienia się przy kopiowaniu formuły.", "To adres względny, więc się zmienia."), ("Wykres kołowy najlepiej pokazuje zmiany w czasie.", "Do tego służy wykres liniowy."),
           ("Filtr usuwa dane z arkusza.", "Filtr tylko ukrywa wiersze."), ("Średnia zawsze równa się medianie.", "Mogą się różnić.")])
BD = [("relacyjna baza danych", "baza złożona z tabel powiązanych kluczami"), ("klucz główny", "pole jednoznacznie identyfikujące rekord"), ("klucz obcy", "pole wskazujące klucz główny innej tabeli"),
      ("JOIN", "łączy wiersze dwóch tabel według wspólnego pola"), ("GROUP BY", "grupuje wiersze o tej samej wartości"), ("COUNT", "zlicza wiersze"), ("WHERE", "filtruje wiersze według warunku"),
      ("ORDER BY", "sortuje wynik zapytania"), ("relacja jeden do wielu", "jeden rekord jednej tabeli odpowiada wielu rekordom drugiej"), ("redundancja", "niepotrzebne powtarzanie tych samych danych")]
BD_TF = (["Klucz główny nie może się powtarzać.", "JOIN łączy wiersze dwóch tabel.", "GROUP BY tworzy jeden wiersz dla każdej grupy.", "Klucz obcy wskazuje klucz główny innej tabeli.",
          "Podział danych na tabele zmniejsza redundancję."],
         [("Klucz główny może się powtarzać.", "Musi być unikalny."), ("WHERE sortuje wyniki.", "WHERE filtruje, sortuje ORDER BY."),
          ("JOIN usuwa jedną z tabel.", "JOIN łączy dane z tabel w wyniku zapytania."), ("COUNT sumuje wartości liczbowe.", "COUNT zlicza wiersze; sumuje SUM.")])
WWW = [("HTML", "język znaczników opisujący treść i strukturę strony"), ("CSS", "język opisujący wygląd strony"), ("znacznik", "polecenie HTML w nawiasach ostrych"),
       ("atrybut", "dodatkowa informacja w znaczniku, np. href lub src"), ("selektor", "część reguły CSS wskazująca elementy"), ("klasa (class)", "nazwa grupy elementów, w CSS z kropką"),
       ("identyfikator (id)", "unikalna nazwa jednego elementu, w CSS z krzyżykiem"), ("strona responsywna", "strona dopasowująca układ do szerokości ekranu"),
       ("hosting", "usługa udostępniania strony na serwerze"), ("domena", "łatwa do zapamiętania nazwa adresu strony")]
WWW_G = {"znaczniki HTML": ["&lt;h1&gt;", "&lt;p&gt;", "&lt;img&gt;", "&lt;table&gt;", "&lt;ul&gt;", "&lt;li&gt;", "&lt;a&gt;"],
         "właściwości CSS": ["color", "font-size", "margin", "padding", "border", "background-color", "text-align"],
         "atrybuty HTML": ["href", "src", "alt", "class", "id", "lang"]}
WWW_TF = (["HTML opisuje treść, a CSS wygląd strony.", "Jeden plik CSS może obsługiwać wiele stron.", "Atrybut href wskazuje adres odnośnika.", "Strona responsywna dobrze wygląda na telefonie.",
           "Identyfikator powinien być unikalny na stronie."],
          [("CSS służy do pisania treści strony.", "Treść opisuje HTML."), ("Atrybut src określa adres odnośnika.", "Adres odnośnika to href; src to źródło obrazka."),
           ("Każda strona musi mieć własny plik CSS.", "Wiele stron może korzystać z jednego pliku."), ("Selektor #menu wybiera elementy o klasie menu.", "Krzyżyk wybiera identyfikator.")])
GRA = [("grafika rastrowa", "obraz zbudowany z pikseli"), ("grafika wektorowa", "obraz opisany figurami i wzorami, skalowany bez utraty jakości"),
       ("rozdzielczość", "liczba pikseli obrazu, np. 1920 × 1080"), ("głębia kolorów", "liczba bitów na jeden piksel"), ("RGB", "model barw z trzech składowych: czerwonej, zielonej i niebieskiej"),
       ("kompresja stratna", "zmniejsza plik, tracąc część informacji, np. JPG"), ("kompresja bezstratna", "zmniejsza plik bez utraty informacji, np. PNG lub ZIP"),
       ("klatki na sekundę", "liczba obrazów wyświetlanych w ciągu sekundy filmu"), ("SVG", "format grafiki wektorowej"), ("warstwa", "osobny poziom obrazu w edytorze grafiki")]
GRA_G = {"formaty grafiki rastrowej": ["JPG", "PNG", "GIF", "BMP", "WebP"], "formaty grafiki wektorowej": ["SVG", "EPS", "AI"], "formaty dźwięku": ["MP3", "WAV", "FLAC", "OGG"], "formaty wideo": ["MP4", "AVI", "MKV", "WebM"]}
GRA_TF = (["Grafikę wektorową można powiększać bez utraty jakości.", "JPG stosuje kompresję stratną.", "W RGB kolor biały to (255, 255, 255).", "Większa głębia kolorów zwiększa rozmiar pliku.",
           "PNG stosuje kompresję bezstratną."],
          [("Powiększenie grafiki rastrowej nigdy nie pogarsza jakości.", "Piksele stają się widoczne."), ("PNG traci jakość przy każdym zapisie.", "PNG jest bezstratny."),
           ("W RGB kolor czarny to (255, 255, 255).", "Czarny to (0, 0, 0)."), ("SVG to format grafiki rastrowej.", "SVG to grafika wektorowa.")])
SIEC = [("adres IP", "liczbowy adres urządzenia w sieci"), ("maska podsieci", "określa, która część adresu IP oznacza sieć"), ("brama domyślna", "router, przez który komputer łączy się z innymi sieciami"),
        ("DHCP", "usługa automatycznie przydzielająca adresy IP"), ("DNS", "usługa tłumacząca nazwy domen na adresy IP"), ("adres prywatny", "adres używany w sieci lokalnej, np. 192.168.x.x"),
        ("NAT", "tłumaczenie adresów prywatnych na publiczny adres routera"), ("IPv6", "nowa wersja adresów IP o długości 128 bitów"), ("przełącznik", "urządzenie łączące komputery w sieci lokalnej"),
        ("ping", "polecenie sprawdzające, czy inny komputer odpowiada")]
SIEC_TF = (["Adres 192.168.1.10 jest adresem prywatnym.", "DHCP przydziela adresy IP automatycznie.", "Maska /24 oznacza 255.255.255.0.", "Adres IPv4 ma 32 bity.",
            "Brama domyślna to zwykle router."],
           [("Każda liczba w adresie IPv4 może mieć wartość do 999.", "Od 0 do 255."), ("DNS przydziela adresy IP.", "DNS tłumaczy nazwy domen; adresy przydziela DHCP."),
            ("Adres IPv6 ma 32 bity.", "Ma 128 bitów."), ("Dwa komputery w jednej sieci mogą mieć ten sam adres IP.", "Adresy w jednej sieci muszą być różne.")])
LIC = [("licencja", "umowa określająca, jak wolno korzystać z utworu lub programu"), ("freeware", "program darmowy, ale zwykle bez dostępu do kodu"),
       ("shareware", "program do wypróbowania, za dalsze używanie trzeba zapłacić"), ("open source", "oprogramowanie z dostępnym kodem źródłowym"),
       ("GNU GPL", "licencja wolnego oprogramowania wymagająca udostępnienia zmienionego kodu"), ("Creative Commons", "rodzina licencji określających zasady udostępniania utworów"),
       ("domena publiczna", "utwory, z których wolno korzystać bez ograniczeń, bo prawa majątkowe wygasły"), ("licencja OEM", "licencja przypisana do konkretnego komputera"),
       ("prawo cytatu", "możliwość przytoczenia fragmentu cudzego utworu z podaniem źródła"), ("plagiat", "przedstawienie cudzej pracy jako własnej")]
LIC_G = {"programy open source": ["LibreOffice", "Firefox", "GIMP", "Linux", "Python", "VLC"], "programy komercyjne": ["Microsoft Office", "Adobe Photoshop", "Windows", "macOS"]}
LIC_TF = (["Darmowy program nie musi mieć otwartego kodu.", "Licencja CC BY wymaga podania autora.", "Prawa majątkowe w Polsce wygasają zwykle 70 lat po śmierci autora.",
           "Kod open source można czytać i modyfikować zgodnie z licencją.", "Cytat trzeba oznaczyć i podać źródło."],
          [("Każdy darmowy program jest open source.", "Freeware może mieć zamknięty kod."), ("Plik znaleziony w internecie zawsze można wykorzystać bez pytania.", "Trzeba sprawdzić licencję."),
           ("Licencja OEM pozwala przenieść system na dowolny komputer.", "OEM jest przypisana do konkretnego komputera."), ("Plagiat jest dozwolony w pracy szkolnej.", "Plagiat narusza prawo autorskie i zasady uczciwości.")])
NOW = [("chmura obliczeniowa", "korzystanie z mocy obliczeniowej i dysków przez internet"), ("Internet rzeczy", "sieć urządzeń z czujnikami wymieniających dane"),
       ("sztuczna inteligencja generatywna", "AI tworząca nowe teksty, obrazy lub dźwięki"), ("rzeczywistość rozszerzona", "nakładanie obrazów cyfrowych na widok świata rzeczywistego"),
       ("rzeczywistość wirtualna", "całkowicie sztuczny świat, do którego użytkownik się przenosi"), ("blockchain", "rozproszony rejestr danych, trudny do zmiany wstecz"),
       ("druk 3D", "wytwarzanie przedmiotów warstwa po warstwie z modelu cyfrowego"), ("inteligentny dom", "dom, w którym urządzenia sterowane są automatycznie i zdalnie"),
       ("big data", "bardzo duże zbiory danych analizowane komputerowo"), ("cyfrowy ślad", "dane, które zostawiamy, korzystając z internetu")]
NOW_G = {"usługi w chmurze": ["dysk internetowy", "poczta w przeglądarce", "dokumenty edytowane online", "wideokonferencje"],
         "urządzenia Internetu rzeczy": ["inteligentny termostat", "opaska sportowa", "czujnik dymu z Wi-Fi", "inteligentne gniazdko", "kamera domowa podłączona do sieci", "licznik prądu z odczytem zdalnym"],
         "zastosowania AI": ["tłumacz tekstu online", "rozpoznawanie twarzy w telefonie", "asystent głosowy", "generator obrazów z opisu", "filtr spamu w poczcie"]}
NOW_TF = (["Dane w chmurze są przechowywane na serwerach.", "AI generatywna może popełniać błędy.", "Urządzenia IoT trzeba aktualizować.", "Druk 3D buduje przedmiot warstwa po warstwie.",
           "Rzeczywistość rozszerzona łączy świat rzeczywisty z cyfrowym."],
          [("Dane w chmurze nie są nigdzie zapisane.", "Są na serwerach w centrach danych."), ("Odpowiedzi AI generatywnej są zawsze prawdziwe.", "Trzeba je sprawdzać."),
           ("Urządzenia IoT nie zbierają żadnych danych.", "Zbierają, często także dane osobowe."), ("VR i AR to to samo.", "AR nakłada obraz na świat rzeczywisty, VR go zastępuje.")])


def _u(dom, slug, title, short, std_, what, kb, ks, think, ex, mist, faq, sets):
    return I(dom, slug, title, short, std_, what, kb, ks, think, ex, mist, faq, sets)


def UNITS(grade):
    if grade == "liceum-2":
        return [
            _u("I", "nwd-i-algorytm-euklidesa", "NWD, NWW i algorytm Euklidesa", "Algorytm Euklidesa",
               "Uczeń wyznacza NWD i NWW algorytmem Euklidesa, śledzi jego działanie i zapisuje go w Pythonie.",
               "największy wspólny dzielnik, najmniejsza wspólna wielokrotność, algorytm Euklidesa z odejmowaniem i z resztą",
               "NWD(a, b) = NWD(b, a mod b)", "Powtarzamy dzielenie z resztą, aż reszta będzie równa 0; NWW = a · b : NWD.",
               ["<b>Algorytm Euklidesa</b>: dopóki b ≠ 0, zastępujemy parę (a, b) parą (b, a mod b). Gdy b = 0, NWD to a.",
                "<b>NWW</b> liczymy ze wzoru NWW(a, b) = a · b : NWD(a, b).", "W Pythonie: <b>while b != 0: a, b = b, a % b</b>."],
               [("Oblicz NWD(48, 18).", ["48 mod 18 = 12.", "18 mod 12 = 6.", "12 mod 6 = 0."], "6")],
               [("Kończenie algorytmu za wcześnie.", "Kończymy dopiero, gdy reszta jest równa 0."), ("Liczenie NWW jako a · b.", "Trzeba jeszcze podzielić przez NWD.")],
               [("Po co skracać ułamki przez NWD?", "Podzielenie licznika i mianownika przez NWD daje od razu ułamek nieskracalny."),
                ("Czy wersja z odejmowaniem też działa?", "Tak, ale jest wolniejsza; wersja z resztą wykonuje znacznie mniej kroków.")],
               lambda K: [("NWD i NWW", [(K.F(nwd), 20)]), ("Pojęcia", [(K.P(LICZ, VQ, VB), 20)]), ("Program w Pythonie", [(K.F(nwd), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*LICZ_TF, topic="dzielnikach"), 10), (K.TF(*LICZ_TF, topic="algorytmie Euklidesa"), 10)]),
                          ("Ćwiczenia mieszane", [(K.F(nwd), 14), (K.P(LICZ, VQ, VB), 6)])]),
            _u("I", "liczby-pierwsze-i-rozklad-na-czynniki", "Liczby pierwsze i rozkład na czynniki", "Liczby pierwsze",
               "Uczeń sprawdza, czy liczba jest pierwsza, wyznacza liczby pierwsze sitem Eratostenesa i rozkłada liczby na czynniki pierwsze.",
               "liczby pierwsze i złożone, sprawdzanie dzielników do pierwiastka, sito Eratostenesa, rozkład na czynniki pierwsze",
               "Dzielniki sprawdzamy tylko do pierwiastka z n", "Sito skreśla wielokrotności kolejnych liczb pierwszych, zaczynając od ich kwadratu.",
               ["Liczba <b>pierwsza</b> ma dokładnie dwa dzielniki. Wystarczy sprawdzić dzielniki od 2 do <b>pierwiastka z n</b>.",
                "<b>Sito Eratostenesa</b>: wypisujemy liczby od 2 do n i skreślamy wielokrotności kolejnych liczb pierwszych.",
                "<b>Rozkład na czynniki</b>: dzielimy przez najmniejszą liczbę pierwszą, dopóki się da, potem przez następną."],
               [("Rozłóż 60 na czynniki pierwsze.", ["60 : 2 = 30, 30 : 2 = 15.", "15 : 3 = 5."], "2 · 2 · 3 · 5")],
               [("Uznawanie 1 za liczbę pierwszą.", "Liczba pierwsza jest większa od 1."), ("Sprawdzanie wszystkich liczb do n.", "Wystarczy do pierwiastka z n.")],
               [("Gdzie używa się liczb pierwszych?", "W kryptografii, np. w szyfrowaniu RSA opartym na trudności rozkładu dużych liczb."),
                ("Dlaczego sito zaczyna od p · p?", "Mniejsze wielokrotności p zostały już skreślone przy mniejszych liczbach pierwszych.")],
               lambda K: [("Czy liczba jest pierwsza?", [(K.F(pierwsze), 20)]), ("Pojęcia", [(K.P(LICZ, VQ, VB), 20)]), ("Sito i rozkład", [(K.F(pierwsze), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*LICZ_TF, topic="liczbach pierwszych"), 10), (K.TF(*LICZ_TF, topic="dzielnikach"), 10)]),
                          ("Ćwiczenia mieszane", [(K.F(pierwsze), 10), (K.F(nwd), 10)])]),
            _u("I", "systemy-pozycyjne-i-schemat-hornera", "Systemy pozycyjne i schemat Hornera", "Schemat Hornera",
               "Uczeń zamienia liczby między systemami pozycyjnymi i oblicza wartości liczb oraz wielomianów schematem Hornera.",
               "systemy pozycyjne o różnych podstawach, zamiana na system dziesiętny i z niego, schemat Hornera dla liczb i wielomianów",
               "Mnóż przez podstawę i dodawaj kolejną cyfrę", "Schemat Hornera liczy wartość liczby lub wielomianu bez potęgowania, tylko mnożeniem i dodawaniem.",
               ["W systemie o podstawie p cyfra na k-tej pozycji od prawej ma wagę p do potęgi k (licząc od 0).",
                "<b>Schemat Hornera</b>: w = 0; dla każdej cyfry od lewej: w = w · p + cyfra.", "Zamiana z systemu dziesiętnego: dzielimy przez p i zapisujemy reszty od końca."],
               [("Zamień 1011 z systemu dwójkowego na dziesiętny.", ["w = 1.", "w = 1 · 2 + 0 = 2.", "w = 2 · 2 + 1 = 5.", "w = 5 · 2 + 1 = 11."], "11")],
               [("Czytanie reszt w złej kolejności.", "Reszty zapisujemy od ostatniej do pierwszej."), ("Używanie cyfry 8 w systemie ósemkowym.", "Cyfry są od 0 do p − 1.")],
               [("Po co schemat Hornera?", "Wymaga mniej mnożeń niż liczenie potęg osobno, więc jest szybszy."), ("Dlaczego informatycy używają systemu szesnastkowego?", "Jedna cyfra szesnastkowa to dokładnie 4 bity.")],
               lambda K: [("Schemat Hornera", [(K.F(horner), 20)]), ("Zamiana systemów", [(K.F(D.bases), 20)]), ("Pojęcia", [(K.P(SYS, VQ, VB), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*SYS_TF, topic="systemach liczbowych"), 10), (K.TF(*SYS_TF, topic="schemacie Hornera"), 10)]),
                          ("Ćwiczenia mieszane", [(K.F(horner), 10), (K.F(D.bases), 10)])]),
            _u("I", "sortowanie-przez-scalanie-i-szybkie", "Sortowanie przez scalanie i sortowanie szybkie", "Szybkie sortowanie",
               "Uczeń opisuje i śledzi algorytmy sortowania przez scalanie i sortowania szybkiego oraz porównuje ich złożoność z sortowaniem bąbelkowym.",
               "metoda dziel i zwyciężaj, scalanie list, poziomy podziału, pivot, złożoność O(n log n) i O(n²)",
               "Dziel na mniejsze części, potem łącz", "Sortowanie przez scalanie ma złożoność O(n log n), więc dla dużych danych jest dużo szybsze niż bąbelkowe.",
               ["<b>Sortowanie przez scalanie</b> dzieli listę na połowy, sortuje je i <b>scala</b>, za każdym razem wybierając mniejszy z pierwszych elementów.",
                "<b>Sortowanie szybkie</b> wybiera <b>pivot</b> i dzieli listę na elementy mniejsze i większe od niego, a potem sortuje części.",
                "Lista o n = 2 do potęgi k elementach ma k poziomów podziału."],
               [("Scal [2, 7, 9] i [3, 4, 10].", ["Porównujemy pierwsze elementy.", "2, 3, 4, 7, 9, 10."], "[2, 3, 4, 7, 9, 10]")],
               [("Scalanie list nieposortowanych.", "Scalamy tylko listy posortowane."), ("Mylenie O(n log n) z O(n²).", "Bąbelkowe jest O(n²).")],
               [("Które sortowanie wybrać dla miliona liczb?", "Sortowanie przez scalanie lub szybkie; w Pythonie najlepiej wbudowane sorted()."),
                ("Czym jest metoda dziel i zwyciężaj?", "Dzieleniem problemu na mniejsze tego samego typu, rozwiązaniem ich i połączeniem wyników.")],
               lambda K: [("Scalanie i podział", [(K.F(scalanie), 20)]), ("Sortowanie bąbelkowe i przez wstawianie", [(K.F(D.bubble), 10), (K.F(D.insertion), 10)]),
                          ("Pojęcia", [(K.P(SORT, VQ, VB), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*SORT_TF, topic="sortowaniu"), 10), (K.TF(*SORT_TF, topic="złożoności sortowania"), 10)]),
                          ("Ćwiczenia mieszane", [(K.F(scalanie), 10), (K.F(D.zlozonosc), 10)])]),
            _u("II", "przetwarzanie-napisow", "Przetwarzanie napisów w Pythonie", "Napisy",
               "Uczeń przetwarza napisy w Pythonie: indeksy i wycinki, palindromy, anagramy i zliczanie znaków.",
               "indeksy i wycinki, odwracanie napisu, palindromy, anagramy, metody count i upper oraz kody znaków",
               "s[::-1] odwraca napis, sorted(s) porządkuje litery", "Palindrom jest równy swojemu odwróceniu, a anagramy mają takie same litery po posortowaniu.",
               ["Znaki napisu mają <b>indeksy</b> od 0. Wycinek <b>s[a:b]</b> obejmuje znaki od a do b − 1.",
                "Napis jest <b>palindromem</b>, gdy s == s[::-1]. Słowa są <b>anagramami</b>, gdy sorted(a) == sorted(b).",
                "<b>s.count(x)</b> liczy wystąpienia, <b>len(s)</b> podaje długość."],
               [("Co wyświetli print('python'[1:4])?", ["Indeksy 1, 2, 3.", "y, t, h."], "yth")],
               [("Liczenie indeksów od 1.", "Indeksy zaczynają się od 0."), ("Wliczanie końca wycinka.", "Koniec wycinka nie jest wliczany.")],
               [("Czy wielkość liter ma znaczenie?", "Tak: 'A' i 'a' to różne znaki; przed porównaniem można użyć lower()."),
                ("Jak sprawdzić palindrom z pominięciem spacji?", "Najpierw usuń spacje, np. s.replace(' ', ''), a potem porównaj z odwróceniem.")],
               lambda K: [("Palindromy i anagramy", [(K.F(napisy), 20)]), ("Napisy w Pythonie", [(K.F(D.texto_py), 20)]), ("Pojęcia", [(K.P(NAP, VQ, VB), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*NAP_TF, topic="napisach"), 10), (K.TF(*NAP_TF, topic="palindromach i anagramach"), 10)]),
                          ("Ćwiczenia mieszane", [(K.F(napisy), 10), (K.F(D.texto_py), 10)])]),
            _u("III", "analiza-danych-w-arkuszu", "Analiza danych w arkuszu kalkulacyjnym", "Analiza danych",
               "Uczeń analizuje dane w arkuszu: formuły, adresowanie, funkcje statystyczne i logiczne, sortowanie, filtry, tabele przestawne i wykresy.",
               "adresy względne i bezwzględne, funkcje SUMA, ŚREDNIA, LICZ.JEŻELI i JEŻELI, mediana, filtry, tabela przestawna i dobór wykresu",
               "Wykres dobiera się do pytania", "Wykres liniowy pokazuje zmiany w czasie, kolumnowy porównuje kategorie, a kołowy pokazuje udziały w całości.",
               ["Formuła zaczyna się od <b>=</b>. Adres <b>względny</b> zmienia się przy kopiowaniu, <b>bezwzględny</b> ($A$1) nie.",
                "Funkcje SUMA, ŚREDNIA, MAX, LICZ.JEŻELI i JEŻELI szybko podsumowują dane; <b>tabela przestawna</b> grupuje je.",
                "Do analizy dobierz odpowiedni wykres i opisz osie."],
               [("Jaki wykres pokaże temperaturę w kolejnych dniach?", ["Dane zmieniają się w czasie."], "Liniowy")],
               [("Kopiowanie formuły bez $ przy stałej.", "Stałą komórkę zablokuj: $A$1."), ("Wybór wykresu kołowego dla danych z wielu lat.", "Użyj wykresu liniowego.")],
               [("Czym różni się mediana od średniej?", "Mediana to środkowa wartość; nie zmienia się mocno przez jedną skrajną wartość."),
                ("Do czego służy tabela przestawna?", "Do szybkiego grupowania i podsumowania dużych tabel, np. sumy sprzedaży według miesięcy.")],
               lambda K: [("Formuły i funkcje", [(K.F(D.arkusz), 20)]), ("Statystyka", [(K.F(D.statystyka), 20)]), ("Dobór wykresu", [(K.G(ARK_G), 20)]),
                          ("Prawda czy fałsz?", [(K.TF(*ARK_TF, topic="arkuszu kalkulacyjnym"), 10), (K.TF(*ARK_TF, topic="analizie danych"), 10)]),
                          ("Ćwiczenia mieszane", [(K.P(ARK, VQ, VB), 10), (K.F(D.arkusz), 10)])]),
        ]
    return [
        _u("III", "zapytania-sql-z-laczeniem-tabel", "Zapytania SQL z łączeniem tabel", "Łączenie tabel w SQL",
           "Uczeń projektuje relacyjną bazę danych z kilku tabel i formułuje zapytania SQL z łączeniem tabel, grupowaniem i funkcjami agregującymi.",
           "relacje jeden do wielu, klucz główny i obcy, JOIN, GROUP BY, COUNT, MAX, WHERE i ORDER BY",
           "JOIN łączy wiersze o wspólnym kluczu", "GROUP BY tworzy jeden wiersz dla każdej grupy, a COUNT liczy jej elementy.",
           ["W bazie relacyjnej dane dzieli się na <b>tabele</b>; <b>klucz obcy</b> wskazuje <b>klucz główny</b> innej tabeli.",
            "<b>JOIN … ON</b> łączy wiersze dwóch tabel o tej samej wartości wspólnego pola.", "<b>GROUP BY</b> grupuje wiersze, a <b>COUNT</b>, <b>SUM</b>, <b>MAX</b> podsumowują każdą grupę."],
           [("Jak policzyć uczniów w każdej klasie?", ["Grupujemy według klasy.", "Liczymy wiersze w grupie."], "SELECT klasa, COUNT(*) FROM Uczen GROUP BY klasa;")],
           [("Brak warunku ON w JOIN.", "Bez niego każdy wiersz połączy się z każdym."), ("Mylenie WHERE z GROUP BY.", "WHERE filtruje, GROUP BY grupuje.")],
           [("Po co dzielić dane na kilka tabel?", "Żeby nie powtarzać tych samych danych i łatwo je poprawiać w jednym miejscu."),
            ("Czym różni się COUNT od SUM?", "COUNT liczy wiersze, a SUM dodaje wartości liczbowe w kolumnie.")],
           lambda K: [("JOIN i GROUP BY", [(K.F(join), 20)]), ("Zapytania SELECT", [(K.F(D.sql), 20)]), ("Pojęcia", [(K.P(BD, VQ, VB), 20)]),
                      ("Prawda czy fałsz?", [(K.TF(*BD_TF, topic="bazach danych"), 10), (K.TF(*BD_TF, topic="zapytaniach SQL"), 10)]),
                      ("Ćwiczenia mieszane", [(K.F(join), 10), (K.F(D.sql), 10)])]),
        _u("III", "tworzenie-stron-internetowych", "Tworzenie stron internetowych w HTML i CSS", "Strony WWW",
           "Uczeń tworzy stronę internetową w HTML, formatuje ją arkuszem stylów CSS i wie, jak opublikować ją w sieci.",
           "znaczniki i atrybuty HTML, selektory i właściwości CSS, klasy i identyfikatory, strona responsywna, domena i hosting",
           "HTML to treść, CSS to wygląd", "Selektor z kropką wybiera klasę, z krzyżykiem identyfikator, a sama nazwa znacznik.",
           ["<b>HTML</b> opisuje treść znacznikami, np. &lt;h1&gt;, &lt;p&gt;, &lt;a href=…&gt;, &lt;img src=…&gt;.",
            "<b>CSS</b> ustala wygląd: reguła ma <b>selektor</b> i <b>właściwości</b>, np. p { color: navy; }.",
            "Aby strona była dostępna w internecie, potrzebne są <b>domena</b> i <b>hosting</b>."],
           [("Jak ustawić niebieski kolor tekstu wszystkich akapitów?", ["Selektor: p.", "Właściwość: color."], "p { color: blue; }")],
           [("Używanie src w odnośniku.", "Odnośnik ma href, obrazek ma src."), ("Mylenie kropki i krzyżyka.", "Kropka – klasa, krzyżyk – identyfikator.")],
           [("Dlaczego CSS trzyma się w osobnym pliku?", "Jeden plik zmienia wygląd całej witryny i kod HTML jest czytelniejszy."),
            ("Co to jest strona responsywna?", "Strona, która dopasowuje układ do ekranu komputera, tabletu i telefonu.")],
           lambda K: [("Znaczniki HTML", [(K.F(www), 15), (K.G(WWW_G), 5)]), ("Pojęcia", [(K.P(WWW, VQ, VB), 20)]), ("HTML czy CSS?", [(K.G(WWW_G), 15), (K.F(www), 5)]),
                      ("Prawda czy fałsz?", [(K.TF(*WWW_TF, topic="HTML i CSS"), 10), (K.TF(*WWW_TF, topic="tworzeniu stron"), 10)]),
                      ("Ćwiczenia mieszane", [(K.F(www), 10), (K.P(WWW, "Do czego służy „{k}”?"), 10)])]),
        _u("III", "grafika-i-multimedia", "Grafika i multimedia", "Grafika i multimedia",
           "Uczeń rozróżnia grafikę rastrową i wektorową, oblicza rozmiar obrazu i dźwięku oraz dobiera format i rodzaj kompresji.",
           "piksele, rozdzielczość, głębia kolorów, RGB, grafika wektorowa, kompresja stratna i bezstratna, formaty plików i wideo",
           "Rozmiar obrazu = piksele · bity na piksel", "Grafika wektorowa skaluje się bez utraty jakości; JPG kompresuje stratnie, PNG bezstratnie.",
           ["Obraz <b>rastrowy</b> składa się z pikseli; jego rozmiar to szerokość · wysokość · głębia kolorów (w bitach).",
            "<b>Grafika wektorowa</b> (np. SVG) opisuje figury wzorami, więc nie traci jakości przy powiększaniu.",
            "<b>Kompresja stratna</b> (JPG, MP3) usuwa część informacji, <b>bezstratna</b> (PNG, ZIP) nie."],
           [("Ile bajtów zajmie obraz 100 × 100 pikseli przy 24 bitach na piksel?", ["100 · 100 · 24 = 240 000 bitów.", ": 8."], "30 000 bajtów")],
           [("Zapisywanie logo w JPG.", "Logo lepiej zapisać w SVG lub PNG."), ("Zapominanie o dzieleniu przez 8.", "1 bajt = 8 bitów.")],
           [("Dlaczego zdjęcia zapisuje się w JPG?", "Kompresja stratna mocno zmniejsza plik, a różnice są dla oka mało widoczne."),
            ("Co oznacza 30 kl./s?", "Film wyświetla 30 obrazów w ciągu sekundy.")],
           lambda K: [("Rozmiar obrazu i kompresja", [(K.F(D.imagen), 12), (K.F(D.rle), 8)]), ("Formaty plików", [(K.G(GRA_G), 20)]), ("Pojęcia", [(K.P(GRA, VQ, VB), 20)]),
                      ("Prawda czy fałsz?", [(K.TF(*GRA_TF, topic="grafice komputerowej"), 10), (K.TF(*GRA_TF, topic="kompresji"), 10)]),
                      ("Ćwiczenia mieszane", [(K.P(GRA, "Czym jest „{k}”?"), 10), (K.F(D.unidades), 10)])]),
        _u("III", "adresacja-i-uslugi-sieciowe", "Adresacja i usługi sieciowe", "Adresacja sieci",
           "Uczeń opisuje adresację IP, maskę podsieci, bramę domyślną i usługi DHCP, DNS i NAT oraz oblicza czas przesyłania danych.",
           "adresy IPv4 i IPv6, adresy prywatne, maska podsieci, brama domyślna, DHCP, DNS, NAT i przepustowość",
           "Maska mówi, która część adresu to sieć", "W sieci /24 pierwsze trzy liczby adresu to sieć, a ostatnia oznacza urządzenie.",
           ["Adres <b>IPv4</b> ma 32 bity zapisane jako cztery liczby od 0 do 255. <b>Maska</b> /24 to 255.255.255.0.",
            "<b>DHCP</b> przydziela adresy, <b>DNS</b> tłumaczy nazwy, a <b>NAT</b> pozwala wielu urządzeniom korzystać z jednego adresu publicznego.",
            "Czas przesyłania = rozmiar w bitach : przepustowość."],
           [("Ile urządzeń zmieści sieć /24?", ["8 bitów na urządzenia: 256 adresów.", "Bez adresu sieci i rozgłoszeniowego."], "254")],
           [("Mylenie DNS z DHCP.", "DNS – nazwy, DHCP – adresy."), ("Zapominanie, że 1 B = 8 b.", "Zamieniaj megabajty na megabity.")],
           [("Dlaczego wprowadzono IPv6?", "Adresów IPv4 jest tylko około 4,3 miliarda i zaczęło ich brakować."), ("Do czego służy polecenie ping?", "Sprawdza, czy inne urządzenie odpowiada i ile trwa odpowiedź.")],
           lambda K: [("Adresy IP", [(K.F(D.ip), 20)]), ("Przepustowość", [(K.F(D.predkosc), 20)]), ("Pojęcia", [(K.P(SIEC, VQ, VB), 20)]),
                      ("Prawda czy fałsz?", [(K.TF(*SIEC_TF, topic="adresacji IP"), 10), (K.TF(*SIEC_TF, topic="usługach sieciowych"), 10)]),
                      ("Ćwiczenia mieszane", [(K.F(D.pakiet), 10), (K.F(D.ip), 10)])]),
        _u("V", "licencje-i-otwarte-zasoby", "Licencje oprogramowania i otwarte zasoby", "Licencje",
           "Uczeń rozróżnia rodzaje licencji oprogramowania i utworów, korzysta z otwartych zasobów zgodnie z prawem i unika plagiatu.",
           "licencje komercyjne, freeware, shareware, open source, GNU GPL, Creative Commons, domena publiczna, prawo cytatu i plagiat",
           "Przed użyciem sprawdź licencję", "Darmowy nie znaczy otwarty, a utwór z internetu nie jest automatycznie do wolnego użytku.",
           ["<b>Licencja</b> mówi, co wolno zrobić z programem lub utworem: używać, kopiować, zmieniać, sprzedawać.",
            "<b>Open source</b> udostępnia kod; <b>freeware</b> jest darmowe, ale często zamknięte. <b>Creative Commons</b> określa warunki, np. podanie autora (BY).",
            "Z cudzych utworów korzystamy zgodnie z licencją lub <b>prawem cytatu</b>, zawsze podając źródło."],
           [("Czy zdjęcie na licencji CC BY można użyć w prezentacji?", ["BY oznacza uznanie autorstwa."], "Tak, podając autora")],
           [("Utożsamianie darmowego z otwartym.", "Freeware może mieć zamknięty kod."), ("Brak podania źródła.", "To może być plagiat.")],
           [("Kiedy utwór trafia do domeny publicznej?", "W Polsce zwykle 70 lat po śmierci autora wygasają autorskie prawa majątkowe."),
            ("Czy mogę sprzedawać program na licencji GPL?", "Tak, ale musisz udostępnić kod źródłowy na tej samej licencji.")],
           lambda K: std(K, LIC, LIC_G, LIC_TF, "licencjach", "prawie autorskim")),
        _u("IV", "nowe-technologie-i-chmura", "Nowe technologie: chmura, Internet rzeczy i AI", "Nowe technologie",
           "Uczeń opisuje działanie i zastosowania chmury obliczeniowej, Internetu rzeczy, AI generatywnej i innych nowych technologii oraz ocenia ich skutki.",
           "chmura obliczeniowa, Internet rzeczy, AI generatywna, rzeczywistość rozszerzona i wirtualna, blockchain, druk 3D i big data",
           "Nowe technologie dają szanse i niosą ryzyko", "Oceniając technologię, myśl o korzyściach, prywatności, bezpieczeństwie i wpływie na środowisko.",
           ["<b>Chmura</b> to korzystanie z serwerów przez internet; <b>Internet rzeczy</b> łączy urządzenia z czujnikami.",
            "<b>AI generatywna</b> tworzy teksty i obrazy, ale może się mylić; jej odpowiedzi trzeba sprawdzać.",
            "Każda technologia zostawia <b>cyfrowy ślad</b> i wymaga dbania o bezpieczeństwo, np. aktualizacji."],
           [("Termostat z Wi-Fi sterowany z telefonu to przykład czego?", ["Urządzenie z czujnikiem połączone z siecią."], "Internetu rzeczy")],
           [("Ślepe zaufanie odpowiedziom AI.", "Sprawdzaj fakty w wiarygodnych źródłach."), ("Brak aktualizacji urządzeń IoT.", "Aktualizacje zamykają luki bezpieczeństwa.")],
           [("Gdzie są dane w chmurze?", "Na serwerach w centrach danych, często w wielu krajach."), ("Jak AI wpływa na pracę?", "Automatyzuje część zadań, ale tworzy też nowe zawody i wymaga nowych umiejętności.")],
           lambda K: std(K, NOW, NOW_G, NOW_TF, "nowych technologiach", "chmurze i IoT")),
    ]
