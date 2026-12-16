# -*- coding: utf-8 -*-
"""Polska / Informatyka: generatory zadań po polsku (na wzór nl_inf_gen).
fn(R) -> item albo None. Kod w Pythonie jest uruchamiany, żeby ustalić odpowiedź."""
import math
from pl_sci import it, num
from pl_common import pl
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "Co wyświetli ten program?"
NB = " "


def mil(n):
    """4536, 12 345 (spacja jako separator od 5 cyfr)"""
    return num(int(n))


def ile(n, f1, f2, f5):
    return "%s%s%s" % (mil(n), NB, pl(n, f1, f2, f5))


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def _f(x, d):
    if isinstance(x, int) or float(x).is_integer():
        return ("−" if x < 0 else "") + mil(abs(int(round(x))))
    return num(x, d)


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    a = _f(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        if (w < 0 and not neg) or w == 0:
            continue
        s = _f(w, d)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("%", "°") else NB) + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = _blank(lines, a, "pl")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ systemy liczbowe
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Jaka jest wartość dziesiętna liczby dwójkowej <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Dodaj potęgi dwójki w miejscach, gdzie stoi 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Jak zapisać liczbę <b>%d</b> w systemie dwójkowym?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Dziel przez 2 i odczytaj reszty od dołu do góry: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Jaka jest wartość dziesiętna liczby <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d · 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Jak zapisać liczbę <b>%d</b> w systemie szesnastkowym?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d · 16 + %d, czyli %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Jak zapisać <b>%s</b>₂ w systemie szesnastkowym?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Podziel bity na grupy po 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Jaką największą liczbę naturalną można zapisać na <b>%s</b>?" % ile(w, "bicie", "bitach", "bitach"), 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Liczba kombinacji to 2^%d = %s, czyli liczby od 0 do %s." % (w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Oblicz w systemie dwójkowym: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, czyli dwójkowo %s (z przeniesieniem)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("W tablicy ASCII litera ‘A’ ma kod 65. Jaki kod ma litera ‘%s’?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Litery mają kolejne kody: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("W tablicy ASCII litera ‘a’ ma kod 97. Jaki kod ma litera ‘%s’?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["żółw", "łódź", "gęś", "kot", "dom", "pies", "ćma", "źródło", "szkoła", "mysz", "€10", "ąę"])
    n = len(w.encode("utf-8"))
    return nq("Ile bajtów zajmuje tekst <b>%s</b> zakodowany w UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Zwykłe litery zajmują 1 bajt, polskie litery ze znakami diakrytycznymi (ą, ę, ł, ó, ś, ż, ź, ć, ń) po 2 bajty, a znak € 3 bajty. Razem: %d." % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Z ilu pikseli składa się obraz o wymiarach <b>%s × %s</b> pikseli?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s · %s = %s." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Obraz o wymiarach <b>%s × %s</b> pikseli zapisano w RGB (3 bajty na piksel) bez kompresji. Ile MB zajmuje (1 MB = 10⁶ bajtów)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s · %s · 3 = %s bajtów." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Ile różnych kolorów można zapisać, jeśli na jeden piksel przypada <b>%s</b>?" % ile(bits, "bit", "bity", "bitów"), 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Liczba kombinacji to 2^%d = %s." % (bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Ile bajtów to <b>%d %s</b> (przedrostki SI, 1 kB = 1000 bajtów)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d · %s = %s bajtów." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Ile bitów to <b>%s</b>?" % ile(n, "bajt", "bajty", "bajtów"), n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 bajt = 8 bitów: %d · 8 = %d." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("Na pendrive o pojemności <b>%d GB</b> zapisujesz pliki po %d MB. Ile plików zmieści się najwyżej (1 GB = 1000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Ile bajtów to <b>%d KiB</b> (1 KiB = 1024 bajty)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d · 1024 = %s." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("BC") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Wiersz obrazka z białymi (B) i czarnymi (C) pikselami to <b>%s</b>. Jak wygląda zapis metodą RLE (najpierw liczba, potem kolor)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Policz, ile razy ten sam kolor powtarza się pod rząd: %s." % enc)
    return sq("Który wiersz pikseli odpowiada zapisowi RLE <b>%s</b>?" % enc, s, [s[::-1] if s[::-1] != s else s + "B", s[1:] + s[0] if s[1:] + s[0] != s else s + "C", "".join("C" if c == "B" else "B" for c in s)],
              "Każdy kolor powtarza się tyle razy, ile mówi liczba przed nim.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Jak zapisać liczbę <b>−%d</b> w 8-bitowym kodzie U2?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Zapisz %d = %s, zamień wszystkie bity (%s) i dodaj 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("Słowo 8-bitowe <b>%s</b> to liczba całkowita w kodzie U2. Jaka to liczba?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Najstarszy bit to 1, więc liczba jest ujemna: %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("Jaką najmniejszą liczbę można zapisać w kodzie U2 na <b>%d bitach</b>?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Na %d bitach zakres to od −%s do %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("Jaką największą liczbę można zapisać w kodzie U2 na <b>%d bitach</b>?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Na %d bitach zakres to od −%s do %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ logika
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Oblicz każde porównanie: <b>and</b> daje prawdę, gdy oba warunki są prawdziwe, <b>or</b> – gdy co najmniej jeden, a <b>not</b> odwraca wartość.")


BRAMKA = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def bramka(R):
    g = R.choice(sorted(BRAMKA))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = BRAMKA[g](x, y)
        return sq("Jaki jest stan wyjścia bramki <b>%s</b>, gdy na wejściach jest A = %d i B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Nie da się tego ustalić"], "Tabela prawdy %s: dla (%d, %d) wyjście to %d." % (g, x, y, v))
    c = sum(BRAMKA[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("W ilu wierszach tabeli prawdy bramki <b>%s</b> o dwóch wejściach wyjście ma wartość 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Sprawdź cztery kombinacje wejść: wyjście 1 występuje %s." % ile(c, "raz", "razy", "razy"))


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Wykonuj przypisania wiersz po wierszu.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// daje część całkowitą ilorazu, a % resztę z dzielenia.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n ma kolejno wartości %d, %d i %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** to potęgowanie, a / zawsze daje liczbę zmiennoprzecinkową (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'cześć'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Kraków'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "W Pythonie %s ma typ %s." % (v, t), q="Jaki typ ma wartość zapisana w x?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) przyjmuje wartości od %d do %d (ostatnia liczba nie jest brana): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "Liczbę %d dzielimy przez %d, aż zostanie 0, i liczymy kroki." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Pętle zagnieżdżone: %d · %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Policz elementy większe od %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('ujemna')", "elif n < 10:", "  print('mała')", "elif n < 20:", "  print('średnia')", "else:", "  print('duża')"],
                 ["ujemna", "mała", "średnia", "duża"], "Python sprawdza warunki po kolei i wykonuje tylko pierwszy blok, którego warunek jest prawdziwy.")


def ocena(R):
    x = R.randint(10, 100)
    return pyout(["punkty = %d" % x, "if punkty >= 90:", "  print('celujący')", "elif punkty >= 75:", "  print('dobry')", "elif punkty >= 50:", "  print('dostateczny')", "else:", "  print('niedostateczny')"],
                 ["celujący", "dobry", "dostateczny", "niedostateczny"], "Liczbę punktów (%d) porównujemy po kolei z progami 90, 75 i 50." % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Indeksy zaczynają się od 0: t[%d] to element numer %d." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] to ostatni element, a t[0] pierwszy.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append dodaje jeden element na końcu, więc długość rośnie o 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "To wyrażenie listowe bierze tylko elementy parzyste i mnoży każdy przez 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "Wycinek t[%d:%d] kończy się przed indeksem %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "To algorytm szukania maksimum: m przechowuje największą wartość znalezioną do tej pory.")


IMIONA = ["Zuzia", "Kuba", "Lena", "Antek", "Julia", "Szymon", "Maja", "Filip"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(IMIONA, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Wartość odczytujemy po kluczu.")
    if k == 1:
        return pyout([D, "d['Ola'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "Nowy klucz dodaje jedną parę, więc teraz są 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "Pętla przechodzi po kluczach; d[c] to wartość przypisana do klucza.")
    if k == 3:
        u = R.randint(12, 15)
        return pyout(["uczen = {'imie': '%s', 'wiek': %d, 'punkty': %d}" % (nn[0], u, vv[1]), "print(uczen['punkty'] + uczen['wiek'])"],
                     [u, vv[1], vv[1] + u + 1, "%s%d" % (nn[0], vv[1])], "Rekord przechowuje nazwane pola; dodajemy punkty i wiek.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Ola"])], ["True", "False", "None", "KeyError"], "in sprawdza, czy klucz jest w słowniku.")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d, a potem f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def suma(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(suma(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def pole(a, b):", "  return a * b", "print(pole(%d, %d) + pole(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "Ta sama funkcja liczy pola różnych prostokątów: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d, a g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["komputer", "algorytm", "python", "klawiatura", "zmienna", "program", "internet", "pętla"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len zwraca liczbę znaków.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "Wycinek s[1:4] obejmuje indeksy 1, 2 i 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Policz, ile razy występuje ‘%s’: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "Wycinek [::-1] odwraca tekst.")


# ------------------------------------------------------------ debugowanie
def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('suma:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('suma:', s"}[bad]
        why = {1: "na końcu wiersza z for brakuje dwukropka", 2: "wiersz wewnątrz pętli musi mieć wcięcie", 3: "brakuje nawiasu zamykającego"}[bad]
    elif k == 1:
        L2 = ["wiek = input('Wiek: ')", "rok = 2026 - wiek", "print(rok)"]
        bad, why = 1, "input zwraca tekst, więc trzeba go najpierw zamienić na liczbę: int(wiek)"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "ta lista ma tylko indeksy 0, 1 i 2, więc t[3] nie istnieje"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('równe')"]
        bad, why = 1, "do porównania używa się ==, a nie ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 jest poza pętlą (bez wcięcia), więc pętla nigdy się nie kończy"
    opts = ["wiersz %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("w programie nie ma błędu")
    return sq(code(L2) + "Ten program zawiera błąd. W którym wierszu?", "wiersz %d" % (bad + 1), [o for o in opts if o != "wiersz %d" % (bad + 1)],
              "Błąd jest w wierszu %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ klasyczne algorytmy
def insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Sortujemy przez wstawianie listę %s. Jak wygląda lista po wstawieniu elementów o indeksach od 1 do %d?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Po %d krokach pierwsze elementy (jest ich %d) są już uporządkowane." % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Sortujemy przez wybieranie listę %s. Jak wygląda lista po wykonaniu kroków (liczba kroków: %d)?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "W każdym kroku szukamy najmniejszej wartości w nieposortowanej części i zamieniamy ją z pierwszym elementem tej części.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Sortowanie bąbelkowe (rosnąco) listy %s: jak wygląda lista po pierwszym przejściu?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Porównujemy sąsiadów i zamieniamy ich, gdy stoją w złej kolejności; po pierwszym przejściu największa wartość jest na końcu.")
    return nq("Sortowanie bąbelkowe (rosnąco) listy %s: ile zamian nastąpi w pierwszym przejściu?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Policz zamienione pary sąsiadów: %d." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Wyszukiwanie liniowe szuka liczby <b>%d</b> w liście %s od początku do końca. Ile porównań wykona, zanim ją znajdzie?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Porównujemy po jednym elemencie: %d stoi na miejscu %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Ile porównań wykona co najwyżej wyszukiwanie binarne w posortowanej liście o długości <b>%s</b>?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Każdy krok dzieli listę na pół: około log₂(n) + 1 = %d porównań." % c)
    t = sorted(R.sample(range(1, 99), 9))
    x = R.choice(t)
    g, d, s = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        s.append(t[m])
        if t[m] == x:
            break
        if t[m] < x:
            g = m + 1
        else:
            d = m - 1
    return nq("Wyszukiwanie binarne szuka liczby <b>%d</b> w liście %s (środek = (początek + koniec) // 2). Z iloma wartościami zostanie porównana liczba %d?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Porównywane wartości: %s." % ", ".join(map(str, s)))


def zlozonosc(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Algorytm O(n²) działa 1 s dla n = %s. Ile sekund będzie działał mniej więcej dla n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "s",
                  "Gdy n rośnie %d razy, czas rośnie %d² = %d razy." % (f, f, f * f))
    if k == 1:
        return nq("Algorytm O(n) działa 2 s dla n = %s. Ile sekund będzie działał mniej więcej dla n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "s",
                  "Przy złożoności liniowej czas rośnie proporcjonalnie do n: %d · 2 = %d." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>  for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("wyszukiwanie binarne w posortowanej liście", "O(log n)"), ("sortowanie przez wybieranie", "O(n²)"), ("sortowanie przez scalanie", "O(n log n)"), ("szukanie największej liczby w liście", "O(n)")]
    c, a = R.choice(xs)
    return sq("Jaka jest złożoność czasowa: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Zobacz, jak liczba operacji rośnie razem z n: %s." % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def rekurencja(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f oblicza silnię: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p oblicza potęgę: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s dodaje cyfry liczby %d." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "Ile razy łącznie zostanie wywołana funkcja f (razem z pierwszym wywołaniem)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Każde wywołanie dla n ≥ 2 wywołuje f jeszcze dwa razy: f(%d) daje łącznie %d wywołań." % (n, _calls(n)))


def stack_queue(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("pop" if k == 0 else "dequeue")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("push(%d)" if k == 0 else "enqueue(%d)") % x)
    if not st or not out:
        return None
    nazwa = "Na pustym stosie" if k == 0 else "W pustej kolejce"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("%s wykonano operacje: %s. Który element zostanie zdjęty przy następnej operacji?" % (nazwa, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "Stos działa według zasady LIFO (ostatni wchodzi, pierwszy wychodzi), a kolejka według FIFO (pierwszy wchodzi, pierwszy wychodzi).")
    return sq("%s wykonano operacje: %s. Który element zdjęto jako ostatni?" % (nazwa, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Wykonaj operacje po kolei (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ grafy i drzewa
def _graf(R):
    s = list("ABCDEF")[:R.randint(5, 6)]
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 3)):
        p = tuple(sorted(R.sample(s, 2)))
        e.add(p)
    return s, sorted(e)


def graf(R):
    s, e = _graf(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = ", ".join("%s–%s" % p for p in e)
    k = R.randrange(5)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("Graf nieskierowany ma krawędzie: %s. Jaki jest stopień wierzchołka <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s łączy się z: %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Graf nieskierowany ma krawędzie: %s. Ile ma krawędzi?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Policz pary na liście: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("Graf nieskierowany ma krawędzie: %s. Ile wynosi suma stopni wszystkich wierzchołków?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Każda krawędź liczy się dwa razy, raz przy każdym końcu: 2 · %d = %d." % (len(e), tot))
    dist = {"A": 0}
    q = ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    if k == 3:
        x = R.choice(s[1:])
        return nq("Graf ma krawędzie: %s. Z ilu krawędzi składa się najkrótsza ścieżka z A do <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Zaczynamy w A i idziemy warstwami przez sąsiadów; do %s dochodzimy po %d." % (x, dist[x]))
    seen, q = ["A"], ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in seen:
                seen.append(y)
                q.append(y)
    dfs = []

    def go(x):
        dfs.append(x)
        for y in adj[x]:
            if y not in dfs:
                go(y)
    go("A")
    return sq("Graf ma krawędzie: %s. W jakiej kolejności przeszukiwanie wszerz (BFS) odwiedzi wierzchołki, zaczynając od A (sąsiedzi w kolejności alfabetycznej)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "BFS odwiedza najpierw wszystkich sąsiadów A, a potem sąsiadów tych sąsiadów (z pomocą kolejki).")


def drzewo(R):
    vals = R.sample(range(1, 60), R.randint(6, 8))
    t = None

    def ins(t, v):
        if t is None:
            return [v, None, None]
        if v < t[0]:
            t[1] = ins(t[1], v)
        else:
            t[2] = ins(t[2], v)
        return t
    for v in vals:
        t = ins(t, v)

    def h(t):
        return 0 if t is None else 1 + max(h(t[1]), h(t[2]))

    def pre(t):
        return [] if t is None else [t[0]] + pre(t[1]) + pre(t[2])

    def ino(t):
        return [] if t is None else ino(t[1]) + [t[0]] + ino(t[2])

    def lisc(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else lisc(t[1]) + lisc(t[2]))
    q = "Wartości %s wstawiamy po kolei do pustego drzewa BST. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Jaka jest wysokość drzewa (drzewo z samym korzeniem ma wysokość 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "Wysokość to liczba wierzchołków na najdłuższej ścieżce od korzenia do liścia: %d." % h(t))
    if k == 1:
        f = lisc(t)
        return nq(q + "Ile liści (wierzchołków bez dzieci) ma to drzewo?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Policz wierzchołki bez lewego i prawego dziecka: %d." % f)
    if k == 2:
        return sq(q + "Jaki wynik da przejście in-order (lewe poddrzewo, korzeń, prawe poddrzewo)?", " ".join(map(str, ino(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "W drzewie BST przejście in-order daje wartości rosnąco.")
    return sq(q + "Jaki wynik da przejście pre-order (korzeń, lewe poddrzewo, prawe poddrzewo)?", " ".join(map(str, pre(t))), [" ".join(map(str, ino(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Pre-order: najpierw korzeń, potem lewe, a na końcu prawe poddrzewo.")


# ------------------------------------------------------------ automaty
def automat(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("Automat ma stany PARZYSTY (początkowy) i NIEPARZYSTY. Po wczytaniu 1 zmienia stan, po wczytaniu 0 zostaje w tym samym. W jakim stanie skończy po wczytaniu <b>%s</b>?" % s,
                  "PARZYSTY" if par else "NIEPARZYSTY", ["NIEPARZYSTY" if par else "PARZYSTY", "zatrzyma się na pierwszym 0", "wróci na początek po każdym 0"], "Słowo zawiera tyle jedynek: %d, więc stan zmienia się tyle samo razy." % s.count("1"))
    if k == 1:
        seq = [R.choice(["karta", "pchnięcie"]) for _ in range(R.randint(4, 7))]
        st = "zamknięta"
        n = 0
        for e in seq:
            if st == "zamknięta" and e == "karta":
                st = "otwarta"
            elif st == "otwarta" and e == "pchnięcie":
                st = "zamknięta"
                n += 1
        q = ("Bramka w metrze jest na początku <b>zamknięta</b>. Przyłożenie karty ją otwiera; pchnięcie otwartej bramki przepuszcza jedną osobę i bramka znowu się zamyka; w innych przypadkach nic się nie zmienia. "
             "Zdarzenia: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "W jakim stanie jest bramka na końcu?", st, ["otwarta" if st == "zamknięta" else "zamknięta", "zepsuta", "bez stanu"], "Śledź tabelę przejść zdarzenie po zdarzeniu.")
        return nq(q + "Ile osób przeszło przez bramkę?", n, [n + 1, seq.count("karta"), seq.count("pchnięcie"), n + 2], "", "Ktoś przechodzi tylko wtedy, gdy pcha otwartą bramkę: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("Automat akceptuje słowa (z liter a i b), które kończą się na ‘ab’. Czy słowo <b>%s</b> zostanie zaakceptowane?" % w, "tak" if ok else "nie",
              ["nie" if ok else "tak", "tylko jeśli zaczyna się od a", "to zależy od długości"], ("Słowo %s kończy się na ‘ab’." if ok else "Słowo %s nie kończy się na ‘ab’.") % w)


# ------------------------------------------------------------ sieci
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Jaki jest adres sieci urządzenia <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "Maska /%d zostawia pierwsze %d bitów (bajty: %d), a resztę zeruje." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Ile urządzeń może dostać adres w sieci <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Na urządzenia zostaje %d bitów: 2^%d − 2 = %s (bez adresu sieci i adresu rozgłoszeniowego)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Urządzenia <b>%s</b> i <b>%s</b> mają maskę /%d. Czy są w tej samej sieci?" % (addr, o, m), "tak" if same else "nie", ["nie" if same else "tak", "tylko jeśli jest router", "nie da się tego ustalić"],
              "Porównaj pierwsze bajty obu adresów (tyle, ile obejmuje maska: %d)." % (m // 8))


def predkosc(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Ile sekund trwa przesłanie pliku <b>%d MB</b> łączem o przepustowości <b>%d Mb/s</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "s",
              "%d MB = %s Mb; %s : %d = %d s." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def pakiet(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Plik o rozmiarze <b>%s B</b> dzielimy na pakiety, z których każdy niesie najwyżej <b>%s B</b> danych. Ile pakietów potrzeba?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s : %s = %s; zaokrąglamy w górę: %d." % (mil(f), mil(p), num(f / p), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("Pakiety wiadomości dotarły w kolejności %s. Każdy ma numer kolejny. Co robi komputer odbiorcy?" % ", ".join(map(str, order)),
                  "układa pakiety według numerów i składa wiadomość", ["odrzuca pakiety, które przyszły nie po kolei", "pokazuje wiadomość w kolejności przyjścia", "prosi o ponowne wysłanie całej wiadomości"],
                  "Dzięki numerom wiadomość da się poprawnie złożyć, nawet gdy pakiety przyjdą w innej kolejności.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Wiadomość wysłano w <b>%s</b>, a po drodze zgubiło się kilka z nich (%d). Ile pakietów trzeba wysłać ponownie?" % (ile(n, "pakiecie", "pakietach", "pakietach"), p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Ponownie wysyła się tylko zgubione pakiety: %d." % p)


# ------------------------------------------------------------ dane i arkusz kalkulacyjny
def arkusz(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "Jaką wartość pokaże komórka z formułą <b>=SUMA(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Suma komórek od A1 do A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Jaką wartość pokaże komórka z formułą <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "Największa wartość od B1 do B4 to %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Jaką wartość pokaże formuła <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d · %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Jaką wartość pokaże formuła <b>=LICZ.JEŻELI(A1:A4;\"&gt;%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Policz komórki z wartością większą od %d." % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "Jaką wartość pokaże formuła <b>=ŚREDNIA(B1:B4)</b>?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) : 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    return sq("W komórce C1 jest formuła <b>=A1+B$1</b>. Jaka formuła powstanie po skopiowaniu jej do C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "Adres względny A1 zmienia się na A3, a w B$1 znak dolara blokuje numer wiersza.")


UCZNIOWIE = [("Zuzia", "1a", 85), ("Kuba", "1b", 70), ("Lena", "1a", 92), ("Antek", "1c", 65), ("Julia", "1b", 78), ("Szymon", "1c", 74), ("Maja", "1a", 81), ("Filip", "1b", 96)]


def sql_tab(rows):
    return "<b>Uczen</b><table class='sn-table'><tr><th>imie</th><th>klasa</th><th>punkty</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(UCZNIOWIE, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([70, 75, 80, 85])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Ile wierszy zwróci to zapytanie?<span class='code'>SELECT imie FROM Uczen WHERE punkty &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Zostają tylko wiersze z co najmniej %d punktami." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Jaki jest wynik tego zapytania?<span class='code'>SELECT MAX(punkty) FROM Uczen WHERE klasa = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 100], "", "Największa liczba punktów w klasie %s to %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Jaki jest wynik tego zapytania?<span class='code'>SELECT COUNT(DISTINCT klasa) FROM Uczen;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT liczy każdą klasę tylko raz.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        return sq(sql_tab(rows) + "Czyje imię będzie w pierwszym wierszu wyniku?<span class='code'>SELECT imie FROM Uczen ORDER BY punkty;</span>", o[0][0], [o[-1][0], rows[0][0] if rows[0][0] != o[0][0] else rows[1][0], o[1][0]],
                  "ORDER BY bez dodatkowych słów sortuje rosnąco.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Ile wierszy zwróci to zapytanie?<span class='code'>SELECT klasa, COUNT(*) FROM Uczen GROUP BY klasa;</span>", len(g), [6, len(g) + 1, max(g.values()) if max(g.values()) != len(g) else 5, 1], "",
              "GROUP BY tworzy jeden wiersz dla każdej innej klasy.")


def statystyka(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Po posortowaniu środkowy element to mediana: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "Rozstęp to największa wartość minus najmniejsza: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum dodaje wartości, a // daje część całkowitą średniej: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ bezpieczeństwo i szyfrowanie
def cezar(R):
    w = R.choice(["SEKRET", "PYTHON", "ROUTER", "BINARNY", "WIADOMOSC", "SZKOLA", "KLUCZ", "KOD"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("Słowo <b>%s</b> szyfrujemy szyfrem Cezara z kluczem %d (przesunięcie w prawo, alfabet łaciński z 26 liter). Jaki jest szyfrogram?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Każdą literę przesuwamy o %d miejsc w alfabecie." % k)
    return sq("Szyfrogram <b>%s</b> powstał szyfrem Cezara z kluczem %d (alfabet łaciński z 26 liter). Jaki był tekst jawny?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Każdą literę cofamy o %d miejsc." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Oblicz bit po bicie: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR daje 1, gdy bity się różnią.")


SYMB = [(36, "małe litery i cyfry"), (52, "wielkie i małe litery"), (62, "wielkie litery, małe litery i cyfry")]


def haslo(R):
    k = R.randrange(6)
    if k == 3:
        m, nazwa = R.choice(SYMB)
        n = R.choice([2, 3])
        return nq("Hasło składa się ze znaków (długość: %d) wybranych spośród %d symboli (%s). Ile różnych haseł można utworzyć?" % (n, m, nazwa), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), m * m * n * 2], "",
                  "Na każdym miejscu jest %d możliwości, a miejsc jest %d: %d^%d = %s." % (m, n, m, n, mil(m ** n)))
    if k == 4:
        m, nazwa = R.choice(SYMB + [(10, "cyfry"), (26, "małe litery")])
        return nq("Hasło składa się z symboli z zestawu: %s (liczba symboli: %d). Ile razy wzrośnie liczba możliwych haseł, jeśli dodasz <b>jeden znak</b>?" % (nazwa, m), m, [2, m + 1, m * 2, m - 1], "",
                  "Nowe miejsce ma %d możliwości, więc haseł jest %d razy więcej." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Program sprawdza <b>%s haseł na sekundę</b>. Ile sekund w najgorszym razie zajmie sprawdzenie wszystkich kodów PIN o długości %d cyfr?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "s",
                  "10^%d = %s możliwości; %s : %s = %s s." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Kod PIN ma <b>%d cyfr</b> (od 0 do 9). Ile jest różnych kodów PIN?" % n if n >= 5 else "Kod PIN ma <b>%d cyfry</b> (od 0 do 9). Ile jest różnych kodów PIN?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "Na każdym miejscu jest 10 możliwości: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Hasło składa się z <b>%d małych liter</b> (26 liter). Ile różnych haseł można utworzyć?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "Na każdym miejscu 26 możliwości: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Program sprawdza <b>%s haseł na sekundę</b>. Ile sekund w najgorszym razie zajmie sprawdzenie wszystkich haseł o długości %d znaków wybranych spośród %d symboli?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "s", "%d^%d = %s haseł; %s : %s = %s s." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ obliczenia równoległe
def rownolegle(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("Zadanie trwa <b>%d min</b> na jednym procesorze i da się je podzielić na równe, niezależne części. Ile minut potrwa w idealnym przypadku na tylu procesorach: <b>%d</b>?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "min", "Każdy procesor wykonuje jednocześnie 1/%d pracy: %d : %d = %d." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Program ma <b>%d s</b> pracy, którą można wykonać tylko po kolei, i <b>%d s</b> pracy, którą można rozdzielić między procesory. Ile sekund potrwa na tylu procesorach: %d?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "s", "Części sekwencyjnej nie da się przyspieszyć: %d + %d : %d = %d." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("Plik zapisano na <b>%d serwerach</b>, a każda jego część ma kopie (liczba kopii: %d). Ile serwerów może w najgorszym razie paść jednocześnie, żeby żadna część nie zginęła?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Część zginie dopiero wtedy, gdy padną wszystkie jej kopie naraz (%d), więc bezpieczna jest awaria %d." % (d, d - 1))


# ------------------------------------------------------------ robotyka
KIERUNEK = ["północ", "wschód", "południe", "zachód"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["naprzód", "naprzód", "w prawo", "w lewo"])
        cmds.append(c)
        if c == "naprzód":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "w prawo":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Robot stoi w punkcie (0, 0) i patrzy na <b>północ</b>. Polecenie ‘naprzód’ przesuwa go o jedno pole, a ‘w prawo’ i ‘w lewo’ obracają go o 90° bez ruchu. Polecenia: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "W którym punkcie zatrzyma się robot?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Wykonuj polecenia po kolei i pamiętaj, w którą stronę patrzy robot.")
    return sq(q + "W którą stronę patrzy robot na końcu?", KIERUNEK[d], [z for z in KIERUNEK if z != KIERUNEK[d]], "Obrót w prawo to jeden kierunek zgodnie z ruchem wskazówek zegara, a w lewo – przeciwnie.")


def czujnik(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["odleglosc = %d" % v, "if odleglosc < %d:" % lim, "  print('stop')", "else:", "  print('jedź')"], ["stop", "jedź", "skręć", "błąd"],
                     "Czujnik mierzy %d cm, a próg to %d cm." % (v, lim))
    swiatlo = R.randint(0, 100)
    return pyout(["swiatlo = %d" % swiatlo, "if swiatlo < 30:", "  print('lampa włączona')", "elif swiatlo < 70:", "  print('lampa przyciemniona')", "else:", "  print('lampa wyłączona')"],
                 ["lampa włączona", "lampa przyciemniona", "lampa wyłączona", "błąd"], "Program porównuje odczyt czujnika światła (%d) z progami 30 i 70." % swiatlo)


# ------------------------------------------------------------ SI i dane
def dokladnosc(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>przewidziano: spam</th><th>przewidziano: nie spam</th></tr><tr><th>spam</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>nie spam</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "Model SI sklasyfikował e-maile (łącznie: %d). Ile z nich sklasyfikował poprawnie?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Poprawnie = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Jaka jest dokładność modelu (procent poprawnych odpowiedzi, w zaokrągleniu)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Dokładność = poprawne : wszystkie = %d : %d ≈ %d%%." % (tp + tn, tot, p))


def sasiedzi(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["kot", "pies"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    dd = [(p[0] - x) ** 2 + (p[1] - y) ** 2 for p in d]
    if dd[k - 1] == dd[k]:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(sorted(set(vote)), key=vote.count)
    txt = "; ".join("(%d, %d) %s" % p for p in pts)
    return sq("Dane treningowe: %s. Jaką etykietę metoda k najbliższych sąsiadów (k-NN) z <b>k = %d</b> i odległością w linii prostej nada punktowi (%d, %d)?" % (txt, k, x, y),
              a, ["kot" if a == "pies" else "pies", "remis", "żadną"], "Najbliższe punkty: %s." % "; ".join("(%d, %d) %s" % p for p in d[:k]))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def symulacja(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["populacja = %d" % p, "for rok in range(%d):" % n, "  populacja = populacja * %d" % r, "print(populacja)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "Populacja co roku mnoży się przez %d; liczba lat: %d. Wynik: %d · %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["woda = %d" % s, "dni = 0", "while woda > %d:" % (s - d * n), "  woda = woda - %d" % d, "  dni = dni + 1", "print(dni)"], [n + 1, n - 1, s // d, d],
                     "W zbiorniku ubywa codziennie %d, aż zostanie %d: liczba dni to %d." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "W każdym kroku prędkość dodaje się do położenia, a prędkość rośnie o 1: %s." % " + ".join(str(v + i) for i in range(t)))
