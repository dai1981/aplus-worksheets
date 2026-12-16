# -*- coding: utf-8 -*-
"""Sverige / Programmering: frågegeneratorer på svenska (översatta från nl_inf_gen).
fn(R) -> item eller None. Python-koden körs för att få fram svaret."""
import math
from se_sci import it, num
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "Vad skriver programmet ut?"


def mil(n):
    """4 536, 12 345（mellanrum från 4 siffror）"""
    return num(int(n))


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
    u = ("" if unit in ("%", "°") else " ") + unit if unit else ""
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
    bf = _blank(lines, a, "se")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ talsystem
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Vilket decimalt värde har det binära talet <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Addera tvåpotenserna där det står en etta: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Hur skrivs <b>%d</b> binärt?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Dela med 2 om och om igen och läs resterna nerifrån och upp: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Vilket decimalt värde har <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d · 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Hur skrivs <b>%d</b> hexadecimalt?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d · 16 + %d, alltså %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Hur skrivs <b>%s</b>₂ hexadecimalt?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Dela upp bitarna i grupper om fyra: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Vilket är det största naturliga tal som kan skrivas med <b>%d bitar</b>?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Med %d bitar finns 2^%d = %s kombinationer, från 0 till och med %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Räkna binärt: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, binärt %s (med minnessiffror)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("I ASCII-tabellen har bokstaven ”A” koden 65. Vilken kod har ”%s”?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Bokstäverna ligger i ordning: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("I ASCII-tabellen har bokstaven ”a” koden 97. Vilken kod har ”%s”?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["Malmö", "Göteborg", "Västerås", "smörgås", "älg", "kanelbulle", "fika", "skola", "dator", "€10", "Åre", "Umeå"])
    n = len(w.encode("utf-8"))
    return nq("Hur många byte tar texten <b>%s</b> om den kodas i UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Vanliga bokstäver tar 1 byte, å, ä och ö tar 2 byte och €-tecknet tar 3 byte. Totalt %d byte." % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Hur många pixlar har en bild på <b>%s · %s</b> pixlar?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s · %s = %s pixlar." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("En bild på <b>%s · %s</b> pixlar använder RGB med 3 byte per pixel, utan komprimering. Hur många MB är filen (1 MB = 10⁶ byte)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s · %s · 3 = %s byte." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Hur många olika färger kan visas med <b>%d bitar</b> per pixel?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Med %d bitar finns 2^%d = %s kombinationer." % (bits, bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Hur många byte är <b>%d %s</b> (SI-prefix, 1 kB = 1 000 byte)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d · %s = %s byte." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Hur många bitar är <b>%d byte</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bitar: %d · 8 = %d bitar." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("På ett USB-minne på <b>%d GB</b> vill du spara filer på %d MB. Hur många filer får plats som mest (1 GB = 1 000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB och %s / %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Hur många byte är <b>%d KiB</b> (1 KiB = 1 024 byte)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d · 1 024 = %s byte." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("VS") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("En rad i en svartvit bild med vita (V) och svarta (S) pixlar är <b>%s</b>. Vilken kod får raden med skurlängdskodning (RLE: först antalet, sedan färgen)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Räkna hur många gånger samma färg kommer efter varandra: %s." % enc)
    return sq("Vilken rad pixlar hör till RLE-koden <b>%s</b>?" % enc, s, [s[::-1] if s[::-1] != s else s + "V", s[1:] + s[0] if s[1:] + s[0] != s else s + "S", "".join("S" if c == "V" else "V" for c in s)],
              "Varje färg upprepas så många gånger som talet framför den anger.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Hur skrivs <b>−%d</b> med 8 bitar i tvåkomplementform?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Skriv %d = %s, vänd alla bitar (%s) och addera 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("Ordet <b>%s</b> på 8 bitar är ett heltal i tvåkomplementform. Vilket värde har det?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Den första biten är 1, så talet är negativt: %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("Vilket är det minsta tal som kan skrivas i tvåkomplementform med <b>%d bitar</b>?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Med %d bitar går intervallet från −%s till och med %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("Vilket är det största tal som kan skrivas i tvåkomplementform med <b>%d bitar</b>?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Med %d bitar går intervallet från −%s till och med %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ logik
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Räkna ut varje jämförelse: <b>and</b> är sant om båda är sanna, <b>or</b> om minst en är sann, och <b>not</b> vänder på värdet.")


GRIND = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def grind(R):
    g = R.choice(sorted(GRIND))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = GRIND[g](x, y)
        return sq("Vilken utsignal ger en <b>%s</b>-grind med insignalerna A = %d och B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Det går inte att avgöra"], "Sanningstabellen för %s: vid (%d, %d) är utsignalen %d." % (g, x, y, v))
    c = sum(GRIND[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("I hur många rader i sanningstabellen för en <b>%s</b>-grind med två insignaler är utsignalen 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Pröva de fyra kombinationerna: i %d av dem är utsignalen 1." % c)


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Följ tilldelningarna rad för rad.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// ger heltalskvoten och % ger resten vid divisionen.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n blir först %d, sedan %d och sedan %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** betyder upphöjt till och / ger alltid ett decimaltal (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'hej'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Uppsala'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "I Python har %s typen %s." % (v, t), q="Vilken typ har värdet i x?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) går från %d till och med %d (det sista värdet är inte med): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "%d delas med %d om och om igen tills 0 återstår, och stegen räknas." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Nästlade loopar: %d · %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Räkna elementen som är större än %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('negativt')", "elif n < 10:", "  print('litet')", "elif n < 20:", "  print('mellan')", "else:", "  print('stort')"],
                 ["negativt", "litet", "mellan", "stort"], "Python prövar villkoren i tur och ordning och kör bara det första block vars villkor är sant.")


def betyg(R):
    x = R.randint(10, 100)
    return pyout(["poang = %d" % x, "if poang >= 90:", "  print('A')", "elif poang >= 75:", "  print('C')", "elif poang >= 55:", "  print('E')", "else:", "  print('F')"],
                 ["A", "C", "E", "F"], "%d poäng jämförs i tur och ordning med gränserna 90, 75 och 55." % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Indexet börjar på 0: t[%d] är element nummer %d." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] är det sista elementet och t[0] det första.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append lägger till ett element sist, så längden ökar med 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "Den här listomfattningen tar bara de jämna elementen och multiplicerar dem med 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "Delen t[%d:%d] slutar före index %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "Det här är algoritmen för maximum: m sparar det största värdet hittills.")


NAMN = ["Alice", "Hugo", "Maja", "Liam", "Ebba", "Nils", "Saga", "Oscar"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NAMN, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Ett värde hämtas med sin nyckel.")
    if k == 1:
        return pyout([D, "d['Noah'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "En ny nyckel lägger till ett par, så nu finns det 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "Loopen går igenom varje nyckel; d[c] är värdet som hör till nyckeln.")
    if k == 3:
        u = R.randint(13, 16)
        return pyout(["elev = {'namn': '%s', 'alder': %d, 'poang': %d}" % (nn[0], u, vv[1]), "print(elev['poang'] + elev['alder'])"],
                     [u, vv[1], vv[1] + u + 1, "%s%d" % (nn[0], vv[1])], "En post sparar egenskaper med namn; poängen läggs ihop med åldern.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Noah"])], ["True", "False", "None", "KeyError"], "in kontrollerar om en nyckel finns i ordboken (dictionary).")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d och sedan f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def summa(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(summa(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(l, b):", "  return l * b", "print(area(%d, %d) + area(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "Samma funktion fungerar för olika rektanglar: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d och g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["dator", "algoritm", "python", "tangentbord", "variabel", "program", "internet", "natverk"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len ger antalet tecken.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "Delen s[1:4] tar index 1, 2 och 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Räkna hur många gånger ”%s” förekommer: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "Delen [::-1] vänder på texten.")


# ------------------------------------------------------------ felsökning
def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('summa:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('summa:', s"}[bad]
        why = {1: "kolonet i slutet av for-raden saknas", 2: "raden i loopen måste vara indragen", 3: "slutparentesen saknas"}[bad]
    elif k == 1:
        L2 = ["alder = input('Ålder: ')", "ar = 2026 - alder", "print(ar)"]
        bad, why = 1, "input ger text, så du måste först använda int(alder)"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "listan har bara index 0, 1 och 2, så t[3] finns inte"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('lika')"]
        bad, why = 1, "för att jämföra använder man ==, inte ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 står utanför loopen (inte indragen), så loopen tar aldrig slut"
    opts = ["rad %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("det finns inget fel")
    return sq(code(L2) + "Programmet innehåller ett fel. På vilken rad är felet?", "rad %d" % (bad + 1), [o for o in opts if o != "rad %d" % (bad + 1)],
              "Felet är på rad %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ klassiska algoritmer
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
    return sq("Insättningssortering (insertion sort) används på %s. Hur ser listan ut när elementen med index 1 till och med %d har satts in?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Efter %d steg står de första %d elementen i ordning sinsemellan." % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Urvalssortering (selection sort) används på %s. Hur ser listan ut efter %d steg?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "I varje steg letar man upp det minsta värdet i den osorterade delen och byter plats på det och det första elementet i den delen.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Bubbelsortering (från minst till störst) av %s: hur ser listan ut efter första varvet?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Jämför två grannar i taget och byt plats på dem om de står fel; i slutet av varvet står det största värdet sist.")
    return nq("Bubbelsortering (från minst till störst) av %s: hur många byten görs under första varvet?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Räkna grannparen som byter plats: %d." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Med linjär sökning letar man efter <b>%d</b> från början till slutet av %s. Hur många jämförelser behövs innan talet hittas?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Ett element jämförs i taget: %d står på plats %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Hur många jämförelser gör binärsökning som mest i en sorterad lista med <b>%s</b> element?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Varje steg halverar listan: ungefär log₂(n) + 1 = %d jämförelser." % c)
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
    return nq("Med binärsökning letar man efter <b>%d</b> i %s (mitten = (början + slut) // 2). Med hur många värden jämförs %d?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "De jämförda värdena: %s." % ", ".join(map(str, s)))


def komplexitet(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("En O(n²)-algoritm tar 1 sekund för n = %s. Ungefär hur många sekunder tar den för n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "sekunder",
                  "Om n blir %d gånger så stort tar det %d² = %d gånger så lång tid." % (f, f, f * f))
    if k == 1:
        return nq("En O(n)-algoritm tar 2 sekunder för n = %s. Ungefär hur många sekunder tar den för n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "sekunder",
                  "Vid linjär tid växer tiden i proportion till n: %d · 2 = %d sekunder." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>\u00a0\u00a0for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("binärsökning i en sorterad lista", "O(log n)"), ("urvalssortering", "O(n²)"), ("samsortering (merge sort)", "O(n log n)"), ("att hitta det största talet i en lista", "O(n)")]
    c, a = R.choice(xs)
    return sq("Vilken tidskomplexitet har: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Se hur antalet operationer växer med n: %s." % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def rekursion(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f räknar ut fakulteten: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p räknar ut en potens: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s räknar ut siffersumman av %d." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "Hur många gånger anropas funktionen f totalt (det första anropet räknas med)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Varje anrop med n ≥ 2 anropar f två gånger till: f(%d) ger totalt %d anrop." % (n, _calls(n)))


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
    namn = "stack" if k == 0 else "kö (queue)"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("På en tom %s görs följande operationer: %s. Vilket element tas ut nästa gång?" % (namn, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "En stack fungerar enligt LIFO (det som läggs in sist tas ut först); en kö enligt FIFO (det som läggs in först tas ut först).")
    return sq("På en tom %s görs följande operationer: %s. Vilket element togs ut sist?" % (namn, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Följ operationerna en i taget (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ grafer och träd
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
        return nq("En oriktad graf har kanterna %s. Vilken grad har noden <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s är förbunden med %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("En oriktad graf har kanterna %s. Hur många kanter har grafen?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Räkna paren i listan: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("En oriktad graf har kanterna %s. Vad blir summan av alla noders grad?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Varje kant räknas två gånger, en gång i varje ände: 2 · %d = %d." % (len(e), tot))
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
        return nq("En graf har kanterna %s. Hur många kanter har den kortaste vägen från A till <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Börja i A och gå lager för lager via grannarna: %s nås efter %d kanter." % (x, dist[x]))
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
    return sq("En graf har kanterna %s. I vilken ordning besöker bredden-först-sökning (BFS) noderna från A (grannar i bokstavsordning)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "BFS besöker först alla grannar till A och sedan grannarnas grannar (med en kö).")


def trad(R):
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

    def blad(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else blad(t[1]) + blad(t[2]))
    q = "Värdena %s sätts in ett i taget i ett tomt binärt sökträd. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Hur högt är trädet (ett träd med bara en rot har höjden 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "Höjden är antalet noder på den längsta vägen från roten till ett löv: %d." % h(t))
    if k == 1:
        f = blad(t)
        return nq(q + "Hur många löv (noder utan barn) har trädet?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Räkna noderna utan vänster- och högerbarn: %d." % f)
    if k == 2:
        return sq(q + "Vad ger en inordertraversering (vänster, rot, höger)?", " ".join(map(str, ino(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "I ett binärt sökträd ger inorder värdena från minst till störst.")
    return sq(q + "Vad ger en preordertraversering (rot, vänster, höger)?", " ".join(map(str, pre(t))), [" ".join(map(str, ino(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Preorder: först roten, sedan det vänstra delträdet och sist det högra delträdet.")


# ------------------------------------------------------------ automater
def automat(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("En automat har tillstånden JÄMN (start) och UDDA. Vid en etta byter den tillstånd; vid en nolla stannar den kvar. I vilket tillstånd slutar automaten efter att ha läst <b>%s</b>?" % s,
                  "JÄMN" if par else "UDDA", ["UDDA" if par else "JÄMN", "den fastnar vid första nollan", "tillbaka till start vid varje nolla"], "Indata innehåller %d ettor, så tillståndet byts %d gånger." % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["kort", "skjut"]) for _ in range(R.randint(4, 7))]
        st = "stängd"
        n = 0
        for e in seq:
            if st == "stängd" and e == "kort":
                st = "öppen"
            elif st == "öppen" and e == "skjut":
                st = "stängd"
                n += 1
        q = ("En spärr i tunnelbanan är först <b>stängd</b>. Ett blippat kort öppnar den; att skjuta på den när den är öppen släpper igenom en resenär och sedan är den stängd igen; annars händer ingenting. "
             "Händelser: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "I vilket tillstånd är spärren i slutet?", st, ["öppen" if st == "stängd" else "stängd", "trasig", "inget tillstånd"], "Följ övergångstabellen en händelse i taget.")
        return nq(q + "Hur många resenärer har gått igenom?", n, [n + 1, seq.count("kort"), seq.count("skjut"), n + 2], "", "Någon går bara igenom när man skjuter på spärren medan den är öppen: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("En automat accepterar ord (med bokstäverna a och b) som slutar på ”ab”. Accepteras ordet <b>%s</b>?" % w, "ja" if ok else "nej",
              ["nej" if ok else "ja", "bara om det börjar med a", "det beror på längden"], ("Ordet %s slutar på ”ab”." if ok else "Ordet %s slutar inte på ”ab”.") % w)


# ------------------------------------------------------------ nätverk
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Vilken nätverksadress har enheten <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "Nätmasken /%d behåller de första %d bitarna (%d byte) och nollställer resten." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Hur många enheter kan få en adress i ett nätverk <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Det återstår %d bitar för enheterna: 2^%d − 2 = %s (minus nätverksadressen och broadcastadressen)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Enheterna <b>%s</b> och <b>%s</b> använder nätmasken /%d. Ligger de i samma nätverk?" % (addr, o, m), "ja" if same else "nej", ["nej" if same else "ja", "bara om det finns en router", "det går inte att avgöra"],
              "Jämför de första %d byten i båda adresserna." % (m // 8))


def hastighet(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Hur många sekunder tar det att skicka en fil på <b>%d MB</b> över en förbindelse på <b>%d Mbit/s</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "sekunder",
              "%d MB = %s Mbit och %s / %d = %d sekunder." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def paket(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("En fil på <b>%s byte</b> delas upp i paket som vart och ett tar med högst <b>%s byte</b> data. Hur många paket behövs?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s / %s = %s, avrundat uppåt: %d paket." % (mil(f), mil(p), num(f / p), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("Paketen i ett meddelande kommer fram i ordningen %s. Varje paket har ett sekvensnummer. Vad gör den mottagande datorn?" % ", ".join(map(str, order)),
                  "sorterar paketen efter sekvensnummer och sätter ihop meddelandet", ["slänger paketen som inte kommer i ordning", "visar meddelandet i den ordning paketen kom", "begär att hela meddelandet skickas om"],
                  "Med sekvensnumren kan meddelandet sättas ihop rätt, även om paketen kommer i en annan ordning.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Ett meddelande skickas i <b>%d paket</b> och %d av dem försvinner på vägen. Hur många paket måste skickas om?" % (n, p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Bara de paket som försvann skickas om: %d." % p)


# ------------------------------------------------------------ data och kalkylblad
def kalkyl(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "Vilket värde visar en cell med formeln <b>=SUMMA(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Summan av A1 till och med A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Vilket värde visar en cell med formeln <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "Det största värdet i B1 till och med B4 är %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Vilket värde visar formeln <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d · %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Vilket värde visar formeln <b>=ANTAL.OM(A1:A4;\"&gt;%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Räkna cellerna med ett värde större än %d." % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "Vilket värde visar formeln <b>=MEDEL(B1:B4)</b>?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) / 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    return sq("I cell C1 står <b>=A1+B$1</b>. Vilken formel får du om du kopierar den till C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "Den relativa referensen A1 blir A3; i B$1 är raden låst med dollartecknet.")


ELEVER = [("Alice", "9A", 85), ("Hugo", "9B", 70), ("Maja", "9A", 92), ("Liam", "9C", 65), ("Ebba", "9B", 78), ("Nils", "9C", 74), ("Saga", "9A", 81), ("Oscar", "9B", 96)]


def sql_tab(rows):
    return "<b>Elev</b><table class='sn-table'><tr><th>namn</th><th>klass</th><th>poang</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(ELEVER, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([70, 75, 80, 85])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Hur många rader ger den här frågan?<span class='code'>SELECT namn FROM Elev WHERE poang &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Bara raderna med %d poäng eller mer blir kvar." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Vilket resultat ger den här frågan?<span class='code'>SELECT MAX(poang) FROM Elev WHERE klass = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 100], "", "Den högsta poängen i klass %s är %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Vilket resultat ger den här frågan?<span class='code'>SELECT COUNT(DISTINCT klass) FROM Elev;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT räknar varje klass bara en gång.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        return sq(sql_tab(rows) + "Vilket namn står på första raden i resultatet?<span class='code'>SELECT namn FROM Elev ORDER BY poang;</span>", o[0][0], [o[-1][0], rows[0][0] if rows[0][0] != o[0][0] else rows[1][0], o[1][0]],
                  "ORDER BY sorterar från minst till störst om inget annat anges.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Hur många rader ger den här frågan?<span class='code'>SELECT klass, COUNT(*) FROM Elev GROUP BY klass;</span>", len(g), [6, len(g) + 1, max(g.values()) if max(g.values()) != len(g) else 5, 1], "",
              "GROUP BY gör en rad för varje olika klass.")


def statistik(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Efter sorteringen är det mittersta elementet medianen: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "Variationsbredden är det största minus det minsta värdet: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum adderar värdena och // ger heltalsdelen av medelvärdet: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ säkerhet och kryptografi
def caesar(R):
    w = R.choice(["HEMLIG", "PYTHON", "ROUTER", "BINAR", "MEDDELANDE", "SKOLA", "NYCKEL", "KOD"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("<b>%s</b> krypteras med Caesarchiffer med nyckeln %d (förskjutning åt höger, alfabet med 26 bokstäver A–Z). Vad blir den krypterade texten?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Varje bokstav flyttas %d steg framåt i alfabetet." % k)
    return sq("Meddelandet <b>%s</b> är krypterat med Caesarchiffer med nyckeln %d (alfabet med 26 bokstäver A–Z). Vad är klartexten?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Varje bokstav flyttas %d steg bakåt." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Räkna bit för bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR ger 1 när de två bitarna är olika.")


SYMB = [(36, "gemener och siffror"), (52, "versaler och gemener"), (62, "versaler, gemener och siffror")]


def losenord(R):
    k = R.randrange(6)
    if k == 3:
        m, namn = R.choice(SYMB)
        n = R.choice([2, 3])
        return nq("Ett lösenord består av <b>%d tecken</b> valda bland %d symboler (%s). Hur många olika lösenord är möjliga?" % (n, m, namn), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), m * m * n * 2], "",
                  "På var och en av de %d platserna finns %d val: %d^%d = %s." % (n, m, m, n, mil(m ** n)))
    if k == 4:
        m, namn = R.choice(SYMB + [(10, "siffror"), (26, "gemener a–z")])
        return nq("Ett lösenord består av %s (%d symboler). Med vilket tal multipliceras antalet möjliga lösenord om du lägger till <b>ett tecken</b>?" % (namn, m), m, [2, m + 1, m * 2, m - 1], "",
                  "Den nya platsen har %d val, så antalet möjligheter blir %d gånger så stort." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Ett program provar <b>%s lösenord per sekund</b>. Hur många sekunder tar det i värsta fall att pröva alla pinkoder med %d siffror?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "sekunder",
                  "10^%d = %s möjligheter och %s / %s = %s sekunder." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("En pinkod består av <b>%d siffror</b> (0 till och med 9). Hur många olika pinkoder är möjliga?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "På varje plats finns 10 val: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Ett lösenord består av <b>%d gemener</b> (26 bokstäver a–z). Hur många olika lösenord är möjliga?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "26 val på varje plats: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Ett program provar <b>%s lösenord per sekund</b>. Hur många sekunder tar det i värsta fall att pröva alla lösenord med %d tecken av %d symboler?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "sekunder", "%d^%d = %s lösenord och %s / %s = %s sekunder." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ parallella beräkningar
def parallell(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("En uppgift tar <b>%d minuter</b> på en processor och kan delas upp i lika stora, oberoende delar. Hur lång tid tar den i bästa fall med <b>%d processorer</b>?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "minuter", "Varje processor gör samtidigt 1/%d av arbetet: %d / %d = %d minuter." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Ett program har <b>%d sekunder</b> arbete som måste göras i följd och <b>%d sekunder</b> arbete som kan delas mellan processorer. Hur lång tid tar det med %d processorer?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "sekunder", "Den del som måste göras i följd går inte fortare: %d + %d / %d = %d sekunder." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("En fil ligger på <b>%d servrar</b>, med %d kopior av varje del. Hur många servrar får i värsta fall gå sönder samtidigt utan att någon del går förlorad?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Om varje del har %d kopior går den förlorad först när %d servrar går sönder samtidigt: %d fel är fortfarande säkert." % (d, d, d - 1))


# ------------------------------------------------------------ robotar
RIKTNING = ["norr", "öster", "söder", "väster"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["framåt", "framåt", "höger", "vänster"])
        cmds.append(c)
        if c == "framåt":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "höger":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "En robot startar i punkten (0, 0) och är vänd mot <b>norr</b>. ”framåt” flyttar den en ruta; ”höger” och ”vänster” vrider den 90° utan att flytta den. Instruktioner: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "I vilken punkt stannar roboten?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Följ instruktionerna en i taget och kom ihåg åt vilket håll roboten är vänd.")
    return sq(q + "Åt vilket väderstreck är roboten vänd i slutet?", RIKTNING[d], [z for z in RIKTNING if z != RIKTNING[d]], "Varje vridning åt höger går ett väderstreck medurs; åt vänster moturs.")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["avstand = %d" % v, "if avstand < %d:" % lim, "  print('stopp')", "else:", "  print('kör')"], ["stopp", "kör", "sväng", "fel"],
                     "Sensorn mäter %d cm och gränsen är %d cm." % (v, lim))
    ljus = R.randint(0, 100)
    return pyout(["ljus = %d" % ljus, "if ljus < 30:", "  print('lampa på')", "elif ljus < 70:", "  print('lampa dämpad')", "else:", "  print('lampa av')"],
                 ["lampa på", "lampa dämpad", "lampa av", "fel"], "Programmet jämför ljussensorns mätvärde (%d) med gränserna 30 och 70." % ljus)


# ------------------------------------------------------------ AI och data
def traffsakerhet(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>förutsagt: skräppost</th><th>förutsagt: inte skräppost</th></tr><tr><th>skräppost</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>inte skräppost</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "En AI-modell sorterar %d e-postmeddelanden. Hur många är rätt sorterade?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Rätt = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Vilken träffsäkerhet har modellen (andelen rätta svar i procent, avrundat)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Träffsäkerhet = rätt / totalt = %d / %d ≈ %d %%." % (tp + tn, tot, p))


def grannar(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["katt", "hund"]))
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
    return sq("Träningsdata: %s. Vilken etikett ger metoden k närmaste grannar (k-NN) med <b>k = %d</b> och raka avstånd till punkten (%d, %d)?" % (txt, k, x, y),
              a, ["katt" if a == "hund" else "hund", "oavgjort", "ingen"], "De %d närmaste punkterna: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def simulering(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["population = %d" % p, "for ar in range(%d):" % n, "  population = population * %d" % r, "print(population)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "Populationen multipliceras med %d varje år, %d gånger: %d · %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["vatten = %d" % s, "dagar = 0", "while vatten > %d:" % (s - d * n), "  vatten = vatten - %d" % d, "  dagar = dagar + 1", "print(dagar)"], [n + 1, n - 1, s // d, d],
                     "Tanken minskar med %d varje dag tills den står på %d: %d dagar." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "I varje steg läggs hastigheten till positionen och hastigheten ökar med 1: %s." % " + ".join(str(v + i) for i in range(t)))


# ------------------------------------------------------------ Programmering nivå 1: klasser, räckvidd, undantag
def klass(R):
    a, c = R.randint(10, 90), R.randint(1, 30)
    k = R.randrange(5)
    if k == 0:
        L = ["class Konto:", "  def __init__(self, saldo):", "    self.saldo = saldo", "  def insattning(self, x):", "    self.saldo = self.saldo + x",
             "k = Konto(%d)" % a, "k.insattning(%d)" % c, "k.insattning(%d)" % c, "print(k.saldo)"]
        return pynum(L, [a + c, a, c * 2, a + 3 * c], "Konstruktorn sätter saldot till %d och varje anrop av insattning lägger till %d." % (a, c))
    if k == 1:
        L = ["class Punkt:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def flytta(self, dx):", "    self.x = self.x + dx",
             "p = Punkt(%d, %d)" % (a, c), "q = Punkt(%d, %d)" % (c, a), "p.flytta(5)", "print(p.x + q.x)"]
        return pynum(L, [a + c, a + 5, c + 5, a + c + 10], "Varje objekt har sina egna attribut: bara p flyttas.")
    if k == 2:
        L = ["class Stack:", "  def __init__(self):", "    self.t = []", "  def push(self, x):", "    self.t.append(x)", "  def pop(self):", "    return self.t.pop()",
             "s = Stack()", "s.push(%d)" % a, "s.push(%d)" % c, "print(s.pop())"]
        return pynum(L, [a, a + c, 2, c + 1], "En stack ger tillbaka det element som lades in sist.")
    if k == 3:
        n = R.randint(2, 5)
        L = ["class Raknare:", "  def __init__(self):", "    self.n = 0", "  def oka(self):", "    self.n = self.n + 1",
             "r1 = Raknare()", "r2 = Raknare()", "for i in range(%d):" % n, "  r1.oka()", "r2.oka()", "print(r1.n, r2.n)"]
        return pyout(L, ["%d %d" % (n, n), "%d %d" % (n + 1, n + 1), "1 1", "%d %d" % (n + 1, 0)], "r1 och r2 är två olika objekt; r1.oka() anropas %d gånger och r2.oka() en gång." % n)
    L = ["class Rektangel:", "  def __init__(self, b, h):", "    self.b = b", "    self.h = h", "  def area(self):", "    return self.b * self.h",
         "r = Rektangel(%d, %d)" % (c % 9 + 2, a % 7 + 2), "print(r.area())"]
    w, h = c % 9 + 2, a % 7 + 2
    return pynum(L, [w + h, 2 * (w + h), w * h + 1, w], "Metoden area använder objektets attribut: %d · %d = %d." % (w, h, w * h))


def rackvidd(R):
    a, c = R.randint(2, 9), R.randint(10, 30)
    k = R.randrange(4)
    if k == 0:
        L = ["x = %d" % c, "def f():", "  x = %d" % a, "  return x", "f()", "print(x)"]
        return pyout(L, [a, a + c, "None", "NameError"], "x i funktionen är en lokal variabel; den globala x ändras inte.")
    if k == 1:
        L = ["x = %d" % c, "def f():", "  global x", "  x = x + %d" % a, "f()", "f()", "print(x)"]
        return pyout(L, [c, c + a, a, "NameError"], "Med global ändrar funktionen den globala variabeln: %d + %d + %d = %d." % (c, a, a, c + 2 * a))
    if k == 2:
        L = ["def f(n):", "  n = n + %d" % a, "  return n", "n = %d" % c, "m = f(n)", "print(n, m)"]
        return pyout(L, ["%d %d" % (c + a, c + a), "%d %d" % (c, c), "%d %d" % (c + a, c), "%d %d" % (c, a)], "Parametern n är lokal; den globala n är kvar %d och f returnerar %d." % (c, c + a))
    L = ["def f():", "  y = %d" % a, "f()", "print(y)"]
    return sq(code(L) + "Vad händer när programmet körs?", "felet NameError", ["programmet skriver ut %d" % a, "programmet skriver ut None", "programmet skriver ut 0"],
              "y är en lokal variabel som bara finns medan f körs, så print(y) ger felet NameError.")


def undantag(R):
    a, c = R.randint(2, 20), R.randint(2, 9)
    k = R.randrange(5)
    if k == 0:
        L = ["try:", "  x = %d / 0" % a, "  print('klart')", "except ZeroDivisionError:", "  print('division med noll')"]
        return pyout(L, ["klart", "%d" % a, "0", "inf"], "Division med noll ger ZeroDivisionError och då körs except-blocket.")
    if k == 1:
        s = R.choice(["'tolv'", "'3,5'", "'abc'", "''"])
        L = ["try:", "  n = int(%s)" % s, "  print(n * 2)", "except ValueError:", "  print('inte ett heltal')"]
        return pyout(L, ["0", "None", "%s%s" % (s.strip("'"), s.strip("'")), "ValueError"], "int kan inte göra om texten ”%s” till ett heltal, så ValueError fångas." % s.strip("'"))
    if k == 2:
        L = ["t = [%d, %d]" % (a, c), "try:", "  print(t[2])", "except IndexError:", "  print('index saknas')"]
        return pyout(L, [str(c), str(a), "None", "%d" % (a + c)], "Listan har bara index 0 och 1, så IndexError fångas.")
    if k == 3:
        L = ["try:", "  x = %d // %d" % (a * c, c), "except ZeroDivisionError:", "  x = 0", "finally:", "  x = x + 1", "print(x)"]
        return pynum(L, [a, 1, 0, a * c], "Inget fel uppstår, så x blir %d; finally körs alltid och lägger till 1." % a)
    d = R.choice(["d['x']", "int('7a')", "1 / 0", "[1, 2][5]"])
    e = {"d['x']": "KeyError", "int('7a')": "ValueError", "1 / 0": "ZeroDivisionError", "[1, 2][5]": "IndexError"}[d]
    pre = ["d = {'y': 1}"] if d == "d['x']" else []
    return sq(code(pre + ["print(%s)" % d]) + "Vilket undantag (exception) uppstår?", e, [x for x in ["KeyError", "ValueError", "ZeroDivisionError", "IndexError", "TypeError"] if x != e],
              "%s ger %s." % (d, e))
