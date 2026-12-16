# -*- coding: utf-8 -*-
"""Nederland / Informatica: vraaggeneratoren in het Nederlands (vertaald uit id_inf_gen).
fn(R) -> item of None. Python-code wordt uitgevoerd om het antwoord te bepalen."""
import math
from nl_sci import it, num
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "Wat laat dit programma op het scherm zien?"


def mil(n):
    """4536, 12.345 (punt als scheidingsteken vanaf 5 cijfers)"""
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
    bf = _blank(lines, a, "nl")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ talstelsels
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Wat is de decimale waarde van het binaire getal <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Tel de machten van 2 op waar een 1 staat: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Hoe schrijf je <b>%d</b> binair?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Deel steeds door 2 en lees de resten van onder naar boven: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Wat is de decimale waarde van <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Hoe schrijf je <b>%d</b> hexadecimaal?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d, dus %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Hoe schrijf je <b>%s</b>₂ hexadecimaal?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Groepeer de bits per 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Wat is het grootste natuurlijke getal dat je met <b>%d bits</b> kunt schrijven?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Met %d bits zijn er 2^%d = %s combinaties, van 0 tot en met %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Reken binair uit: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, binair %s (met onthouden)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("In de ASCII-tabel heeft de letter ‘A’ code 65. Welke code heeft ‘%s’?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "De letters staan op volgorde: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("In de ASCII-tabel heeft de letter ‘a’ code 97. Welke code heeft ‘%s’?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["café", "naïef", "één", "privé", "Curaçao", "crème", "fiets", "molen", "school", "drop", "€10", "Ø"])
    n = len(w.encode("utf-8"))
    return nq("Hoeveel bytes neemt de tekst <b>%s</b> in beslag als je hem in UTF-8 codeert?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Gewone letters gebruiken 1 byte; letters met een accent zoals é, ï, ç, è en Ø gebruiken 2 bytes; het €-teken gebruikt 3 bytes. Samen %d bytes." % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Uit hoeveel pixels bestaat een afbeelding van <b>%s × %s</b> pixels?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s pixels." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Een afbeelding van <b>%s × %s</b> pixels gebruikt RGB met 3 bytes per pixel, zonder compressie. Hoeveel MB is het bestand (1 MB = 10⁶ bytes)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s bytes." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Hoeveel verschillende kleuren kun je weergeven met <b>%d bits</b> per pixel?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Met %d bits zijn er 2^%d = %s combinaties." % (bits, bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Hoeveel bytes zijn <b>%d %s</b> (SI-voorvoegsels, 1 kB = 1000 bytes)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s bytes." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Hoeveel bits zijn <b>%d bytes</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bits: %d × 8 = %d bits." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("Op een usb-stick van <b>%d GB</b> wil je bestanden van %d MB zetten. Hoeveel bestanden passen er maximaal op (1 GB = 1000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Hoeveel bytes zijn <b>%d KiB</b> (1 KiB = 1024 bytes)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1024 = %s bytes." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("WZ") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Een rij van een zwart-witafbeelding met witte (W) en zwarte (Z) pixels is <b>%s</b>. Wat is de code met run-length-codering (RLE: eerst het aantal, dan de kleur)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Tel hoe vaak dezelfde kleur achter elkaar staat: %s." % enc)
    return sq("Welke rij pixels hoort bij de RLE-code <b>%s</b>?" % enc, s, [s[::-1] if s[::-1] != s else s + "W", s[1:] + s[0] if s[1:] + s[0] != s else s + "Z", "".join("Z" if c == "W" else "W" for c in s)],
              "Elke kleur wordt herhaald zo vaak als het getal ervoor aangeeft.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Hoe schrijf je <b>−%d</b> in 8-bits two’s complement?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Schrijf %d = %s, keer alle bits om (%s) en tel er 1 bij op: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("Het 8-bits woord <b>%s</b> is een geheel getal in two’s complement. Welke waarde heeft het?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Het meest linkse bit is 1, dus het getal is negatief: %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("Wat is het kleinste getal dat je in two’s complement met <b>%d bits</b> kunt schrijven?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Met %d bits loopt het bereik van −%s tot en met %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("Wat is het grootste getal dat je in two’s complement met <b>%d bits</b> kunt schrijven?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Met %d bits loopt het bereik van −%s tot en met %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ logica
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Reken elke vergelijking uit: <b>and</b> is waar als beide waar zijn, <b>or</b> als minstens één waar is, en <b>not</b> keert de waarde om.")


POORT = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def poort(R):
    g = R.choice(sorted(POORT))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = POORT[g](x, y)
        return sq("Wat is de uitgang van een <b>%s</b>-poort met de ingangen A = %d en B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Dat kun je niet bepalen"], "Waarheidstabel van %s: bij (%d, %d) is de uitgang %d." % (g, x, y, v))
    c = sum(POORT[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("In hoeveel rijen van de waarheidstabel van een <b>%s</b>-poort met twee ingangen is de uitgang 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Probeer de vier combinaties: bij %d ervan is de uitgang 1." % c)


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Volg de toekenningen regel voor regel.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// geeft het gehele quotiënt en % geeft de rest van de deling.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n wordt eerst %d, dan %d en dan %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** is machtsverheffen en / geeft altijd een kommagetal (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'hallo'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Utrecht'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "In Python heeft %s het type %s." % (v, t), q="Welk type heeft de waarde in x?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) loopt van %d tot en met %d (de laatste waarde doet niet mee): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "%d wordt steeds door %d gedeeld tot er 0 overblijft; de stappen worden geteld." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Geneste lussen: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Tel de elementen die groter zijn dan %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('negatief')", "elif n < 10:", "  print('klein')", "elif n < 20:", "  print('middel')", "else:", "  print('groot')"],
                 ["negatief", "klein", "middel", "groot"], "Python controleert de voorwaarden op volgorde en voert alleen het eerste blok uit dat waar is.")


def cijfer(R):
    x = R.randint(10, 100)
    return pyout(["punten = %d" % x, "if punten >= 90:", "  print('uitstekend')", "elif punten >= 75:", "  print('goed')", "elif punten >= 55:", "  print('voldoende')", "else:", "  print('onvoldoende')"],
                 ["uitstekend", "goed", "voldoende", "onvoldoende"], "%d punten worden op volgorde vergeleken met de grenzen 90, 75 en 55." % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "De index begint bij 0: t[%d] is het %de element." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] is het laatste element en t[0] het eerste.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append voegt één element achteraan toe, dus de lengte wordt 1 groter.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "Deze list comprehension neemt alleen de even elementen en vermenigvuldigt ze met 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "Het stuk t[%d:%d] stopt vóór index %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "Dit is het algoritme voor het maximum: m bewaart de grootste waarde tot nu toe.")


NAMEN = ["Emma", "Daan", "Sophie", "Lucas", "Julia", "Sem", "Tess", "Finn"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NAMEN, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Een waarde haal je op met de sleutel.")
    if k == 1:
        return pyout([D, "d['Noah'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "Een nieuwe sleutel voegt één paar toe, dus nu zijn er 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "De lus gaat langs elke sleutel; d[c] is de waarde bij die sleutel.")
    if k == 3:
        u = R.randint(12, 15)
        return pyout(["leerling = {'naam': '%s', 'leeftijd': %d, 'punten': %d}" % (nn[0], u, vv[1]), "print(leerling['punten'] + leerling['leeftijd'])"],
                     [u, vv[1], vv[1] + u + 1, "%s%d" % (nn[0], vv[1])], "Een record bewaart eigenschappen met een naam; de punten worden opgeteld bij de leeftijd.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Noah"])], ["True", "False", "None", "KeyError"], "in controleert of een sleutel in de dictionary staat.")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d; daarna f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def som(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(som(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def opp(l, b):", "  return l * b", "print(opp(%d, %d) + opp(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "Dezelfde functie werkt voor verschillende rechthoeken: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d en g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["computer", "algoritme", "python", "toetsenbord", "variabele", "programma", "internet", "netwerk"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len geeft het aantal tekens.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "Het stuk s[1:4] neemt de indexen 1, 2 en 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Tel hoe vaak ‘%s’ voorkomt: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "Het stuk [::-1] draait de tekst om.")


# ------------------------------------------------------------ debuggen
def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('som:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('som:', s"}[bad]
        why = {1: "de dubbele punt aan het eind van de for-regel ontbreekt", 2: "de regel in de lus moet inspringen", 3: "het sluithaakje ontbreekt"}[bad]
    elif k == 1:
        L2 = ["leeftijd = input('Leeftijd: ')", "jaar = 2026 - leeftijd", "print(jaar)"]
        bad, why = 1, "input geeft tekst, dus je moet eerst int(leeftijd) gebruiken"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "deze lijst heeft alleen de indexen 0, 1 en 2, dus t[3] bestaat niet"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('gelijk')"]
        bad, why = 1, "om te vergelijken gebruik je ==, niet ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 staat buiten de lus (niet ingesprongen), dus de lus stopt nooit"
    opts = ["regel %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("er zit geen fout in")
    return sq(code(L2) + "Dit programma bevat een fout. In welke regel staat de fout?", "regel %d" % (bad + 1), [o for o in opts if o != "regel %d" % (bad + 1)],
              "De fout staat in regel %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ klassieke algoritmen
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
    return sq("Insertion sort wordt toegepast op %s. Hoe ziet de lijst eruit nadat de elementen met index 1 tot en met %d zijn ingevoegd?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Na %d stappen staan de eerste %d elementen onderling op volgorde." % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Selection sort wordt toegepast op %s. Hoe ziet de lijst eruit na %d stappen?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "Bij elke stap zoek je de kleinste waarde in het ongesorteerde deel en wissel je die met het eerste element van dat deel.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Bubble sort (van klein naar groot) op %s: hoe ziet de lijst eruit na de eerste ronde?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Vergelijk steeds twee buren en wissel ze als ze verkeerd staan; aan het eind van de ronde staat de grootste waarde achteraan.")
    return nq("Bubble sort (van klein naar groot) op %s: hoe vaak wordt er in de eerste ronde gewisseld?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Tel de buren die worden gewisseld: %d." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Met lineair zoeken wordt <b>%d</b> van voor naar achter gezocht in %s. Hoeveel vergelijkingen zijn er nodig tot het getal is gevonden?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Er wordt steeds één element vergeleken: %d staat op plaats %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Hoeveel vergelijkingen doet binair zoeken hoogstens in een gesorteerde lijst met <b>%s</b> elementen?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Elke stap halveert de lijst: ongeveer log₂(n) + 1 = %d vergelijkingen." % c)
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
    return nq("Met binair zoeken wordt <b>%d</b> gezocht in %s (midden = (begin + eind) // 2). Met hoeveel waarden wordt %d vergeleken?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "De vergeleken waarden: %s." % ", ".join(map(str, s)))


def complexiteit(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Een O(n²)-algoritme doet 1 seconde over n = %s. Hoeveel seconden duurt het ongeveer bij n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "seconden",
                  "Als n %d keer zo groot wordt, duurt het %d² = %d keer zo lang." % (f, f, f * f))
    if k == 1:
        return nq("Een O(n)-algoritme doet 2 seconden over n = %s. Hoeveel seconden duurt het ongeveer bij n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "seconden",
                  "Bij lineaire tijd groeit de tijd evenredig met n: %d × 2 = %d seconden." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>  for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("binair zoeken in een gesorteerde lijst", "O(log n)"), ("selection sort", "O(n²)"), ("merge sort", "O(n log n)"), ("het grootste getal in een lijst zoeken", "O(n)")]
    c, a = R.choice(xs)
    return sq("Wat is de tijdcomplexiteit van: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Kijk hoe het aantal bewerkingen groeit met n: %s." % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def recursie(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f berekent de faculteit: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p berekent een macht: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s telt de cijfers van %d bij elkaar op." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "Hoe vaak wordt de functie f in totaal aangeroepen (de eerste aanroep meegeteld)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Elke aanroep met n ≥ 2 roept f nog twee keer aan: f(%d) geeft in totaal %d aanroepen." % (n, _calls(n)))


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
    naam = "stack (stapel)" if k == 0 else "queue (wachtrij)"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Op een lege %s worden deze bewerkingen uitgevoerd: %s. Welk element komt er bij de volgende keer uithalen uit?" % (naam, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "Een stack werkt volgens LIFO (wat het laatst erin gaat, gaat er het eerst uit); een queue volgens FIFO (wat het eerst erin gaat, gaat er het eerst uit).")
    return sq("Op een lege %s worden deze bewerkingen uitgevoerd: %s. Welk element is als laatste eruit gehaald?" % (naam, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Volg de bewerkingen een voor een (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ grafen en bomen
def _graaf(R):
    s = list("ABCDEF")[:R.randint(5, 6)]
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 3)):
        p = tuple(sorted(R.sample(s, 2)))
        e.add(p)
    return s, sorted(e)


def graaf(R):
    s, e = _graaf(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = ", ".join("%s–%s" % p for p in e)
    k = R.randrange(5)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("Een ongerichte graaf heeft de kanten %s. Wat is de graad van knoop <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s is verbonden met %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Een ongerichte graaf heeft de kanten %s. Hoeveel kanten heeft de graaf?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Tel de paren in de lijst: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("Een ongerichte graaf heeft de kanten %s. Hoeveel is de som van de graden van alle knopen?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Elke kant telt twee keer mee, één keer bij elk uiteinde: 2 × %d = %d." % (len(e), tot))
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
        return nq("Een graaf heeft de kanten %s. Uit hoeveel kanten bestaat het kortste pad van A naar <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Begin bij A en ga laag voor laag via de buren: %s bereik je in %d kanten." % (x, dist[x]))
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
    return sq("Een graaf heeft de kanten %s. In welke volgorde bezoekt breedte-eerst zoeken (BFS) de knopen vanaf A (buren op alfabetische volgorde)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "BFS bezoekt eerst alle buren van A en daarna de buren van die buren (met een queue).")


def boom(R):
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
    q = "De waarden %s worden een voor een ingevoegd in een lege binaire zoekboom. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Hoe hoog is de boom (een boom met alleen een wortel heeft hoogte 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "De hoogte is het aantal knopen op het langste pad van de wortel naar een blad: %d." % h(t))
    if k == 1:
        f = blad(t)
        return nq(q + "Hoeveel bladeren (knopen zonder kinderen) heeft de boom?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Tel de knopen zonder linker- en rechterkind: %d." % f)
    if k == 2:
        return sq(q + "Wat geeft de inorder-wandeling (links, wortel, rechts)?", " ".join(map(str, ino(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "Bij een binaire zoekboom geeft inorder de waarden van klein naar groot.")
    return sq(q + "Wat geeft de preorder-wandeling (wortel, links, rechts)?", " ".join(map(str, pre(t))), [" ".join(map(str, ino(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Preorder: eerst de wortel, dan de linker deelboom en dan de rechter deelboom.")


# ------------------------------------------------------------ automaten
def automaat(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("Een automaat heeft de toestanden EVEN (start) en ONEVEN. Bij een 1 wisselt de toestand; bij een 0 blijft hij gelijk. In welke toestand eindigt de automaat na het lezen van <b>%s</b>?" % s,
                  "EVEN" if par else "ONEVEN", ["ONEVEN" if par else "EVEN", "hij loopt vast bij de eerste 0", "terug naar de start bij elke 0"], "De invoer bevat %d enen, dus de toestand wisselt %d keer." % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["kaart", "duwen"]) for _ in range(R.randint(4, 7))]
        st = "dicht"
        n = 0
        for e in seq:
            if st == "dicht" and e == "kaart":
                st = "open"
            elif st == "open" and e == "duwen":
                st = "dicht"
                n += 1
        q = ("Een toegangspoortje op het station is eerst <b>dicht</b>. Inchecken met een kaart zet het open; duwen als het open is laat één reiziger door en daarna is het weer dicht; verder verandert er niets. "
             "Gebeurtenissen: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "In welke toestand is het poortje aan het eind?", st, ["open" if st == "dicht" else "dicht", "kapot", "geen toestand"], "Volg de overgangstabel gebeurtenis voor gebeurtenis.")
        return nq(q + "Hoeveel reizigers zijn er doorgelopen?", n, [n + 1, seq.count("kaart"), seq.count("duwen"), n + 2], "", "Er gaat alleen iemand door als er geduwd wordt terwijl het poortje open is: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("Een automaat accepteert woorden (met de letters a en b) die eindigen op ‘ab’. Wordt het woord <b>%s</b> geaccepteerd?" % w, "ja" if ok else "nee",
              ["nee" if ok else "ja", "alleen als het met a begint", "dat hangt van de lengte af"], ("Het woord %s eindigt op ‘ab’." if ok else "Het woord %s eindigt niet op ‘ab’.") % w)


# ------------------------------------------------------------ netwerken
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Wat is het netwerkadres van het apparaat <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "Het subnetmasker /%d houdt de eerste %d bits (%d bytes) en maakt de rest nul." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Hoeveel apparaten kunnen een adres krijgen in een netwerk <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Er blijven %d bits over voor apparaten: 2^%d − 2 = %s (min het netwerkadres en het broadcastadres)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("De apparaten <b>%s</b> en <b>%s</b> gebruiken het subnetmasker /%d. Zitten ze in hetzelfde netwerk?" % (addr, o, m), "ja" if same else "nee", ["nee" if same else "ja", "alleen als er een router is", "dat kun je niet bepalen"],
              "Vergelijk de eerste %d bytes van beide adressen." % (m // 8))


def snelheid(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Hoeveel seconden duurt het om een bestand van <b>%d MB</b> te versturen over een verbinding van <b>%d Mbit/s</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "seconden",
              "%d MB = %s Mbit; %s : %d = %d seconden." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def pakket(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Een bestand van <b>%s bytes</b> wordt opgedeeld in pakketten die elk hoogstens <b>%s bytes</b> data meenemen. Hoeveel pakketten zijn er nodig?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s : %s = %s; naar boven afgerond: %d pakketten." % (mil(f), mil(p), num(f / p), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("De pakketten van een bericht komen aan in de volgorde %s. Elk pakket heeft een volgnummer. Wat doet de ontvangende computer?" % ", ".join(map(str, order)),
                  "de pakketten op volgnummer zetten en het bericht weer samenstellen", ["de pakketten die niet op volgorde zijn weggooien", "het bericht tonen in de volgorde van aankomst", "het hele bericht opnieuw laten versturen"],
                  "Met de volgnummers kan het bericht goed worden samengesteld, ook als de pakketten in een andere volgorde aankomen.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Een bericht wordt verstuurd in <b>%d pakketten</b> en er raken er onderweg %d kwijt. Hoeveel pakketten moeten er opnieuw worden verstuurd?" % (n, p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Alleen de kwijtgeraakte pakketten worden opnieuw verstuurd: %d." % p)


# ------------------------------------------------------------ data en spreadsheets
def spreadsheet(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "Welke waarde toont een cel met de formule <b>=SOM(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "De som van A1 tot en met A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Welke waarde toont een cel met de formule <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "De grootste waarde van B1 tot en met B4 is %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Welke waarde toont de formule <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Welke waarde toont de formule <b>=AANTAL.ALS(A1:A4;\"&gt;%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Tel de cellen met een waarde groter dan %d." % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "Welke waarde toont de formule <b>=GEMIDDELDE(B1:B4)</b>?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) : 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    return sq("In cel C1 staat <b>=A1+B$1</b>. Welke formule krijg je als je deze kopieert naar C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "De relatieve verwijzing A1 wordt A3; bij B$1 staat de rij vast door het dollarteken.")


LEERLINGEN = [("Emma", "4A", 85), ("Daan", "4B", 70), ("Sophie", "4A", 92), ("Lucas", "4C", 65), ("Julia", "4B", 78), ("Sem", "4C", 74), ("Tess", "4A", 81), ("Finn", "4B", 96)]


def sql_tab(rows):
    return "<b>Leerling</b><table class='sn-table'><tr><th>naam</th><th>klas</th><th>punten</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(LEERLINGEN, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([70, 75, 80, 85])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Hoeveel rijen geeft deze query?<span class='code'>SELECT naam FROM Leerling WHERE punten &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Alleen de rijen met %d punten of meer blijven over." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Wat is het resultaat van deze query?<span class='code'>SELECT MAX(punten) FROM Leerling WHERE klas = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 100], "", "Het hoogste aantal punten in klas %s is %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Wat is het resultaat van deze query?<span class='code'>SELECT COUNT(DISTINCT klas) FROM Leerling;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT telt elke klas maar één keer.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        return sq(sql_tab(rows) + "Welke naam staat in de eerste rij van het resultaat?<span class='code'>SELECT naam FROM Leerling ORDER BY punten;</span>", o[0][0], [o[-1][0], rows[0][0] if rows[0][0] != o[0][0] else rows[1][0], o[1][0]],
                  "ORDER BY sorteert van klein naar groot als er niets anders staat.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Hoeveel rijen geeft deze query?<span class='code'>SELECT klas, COUNT(*) FROM Leerling GROUP BY klas;</span>", len(g), [6, len(g) + 1, max(g.values()) if max(g.values()) != len(g) else 5, 1], "",
              "GROUP BY maakt één rij voor elke verschillende klas.")


def statistiek(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Na het sorteren is het middelste element de mediaan: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "De spreidingsbreedte is de grootste min de kleinste waarde: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum telt de waarden op en // geeft het gehele deel van het gemiddelde: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ beveiliging en cryptografie
def caesar(R):
    w = R.choice(["GEHEIM", "PYTHON", "ROUTER", "BINAIR", "BERICHT", "SCHOOL", "SLEUTEL", "CODE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("<b>%s</b> wordt versleuteld met het Caesarcijfer met sleutel %d (naar rechts schuiven, alfabet van 26 letters). Wat is de versleutelde tekst?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Elke letter schuift %d plaatsen op in het alfabet." % k)
    return sq("Het bericht <b>%s</b> is versleuteld met het Caesarcijfer met sleutel %d (alfabet van 26 letters). Wat is de oorspronkelijke tekst?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Elke letter schuift %d plaatsen terug." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Bereken bit voor bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR geeft 1 als de twee bits verschillen.")


SYMB = [(36, "kleine letters en cijfers"), (52, "hoofdletters en kleine letters"), (62, "hoofdletters, kleine letters en cijfers")]


def wachtwoord(R):
    k = R.randrange(6)
    if k == 3:
        m, naam = R.choice(SYMB)
        n = R.choice([2, 3])
        return nq("Een wachtwoord bestaat uit <b>%d tekens</b> gekozen uit %d symbolen (%s). Hoeveel verschillende wachtwoorden zijn er mogelijk?" % (n, m, naam), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), m * m * n * 2], "",
                  "Op elk van de %d plaatsen zijn %d keuzes: %d^%d = %s." % (n, m, m, n, mil(m ** n)))
    if k == 4:
        m, naam = R.choice(SYMB + [(10, "cijfers"), (26, "kleine letters")])
        return nq("Een wachtwoord bestaat uit %s (%d symbolen). Met welk getal wordt het aantal mogelijke wachtwoorden vermenigvuldigd als je er <b>één teken</b> bij zet?" % (naam, m), m, [2, m + 1, m * 2, m - 1], "",
                  "De nieuwe plaats heeft %d keuzes, dus er zijn %d keer zoveel mogelijkheden." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Een programma probeert <b>%s wachtwoorden per seconde</b>. Hoeveel seconden duurt het in het slechtste geval om alle pincodes van %d cijfers te proberen?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "seconden",
                  "10^%d = %s mogelijkheden; %s : %s = %s seconden." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Een pincode bestaat uit <b>%d cijfers</b> (0 tot en met 9). Hoeveel verschillende pincodes zijn er mogelijk?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "Op elke plaats zijn 10 keuzes: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Een wachtwoord bestaat uit <b>%d kleine letters</b> (26 letters). Hoeveel verschillende wachtwoorden zijn er mogelijk?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "26 keuzes op elke plaats: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Een programma probeert <b>%s wachtwoorden per seconde</b>. Hoeveel seconden duurt het in het slechtste geval om alle wachtwoorden van %d tekens uit %d symbolen te proberen?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "seconden", "%d^%d = %s wachtwoorden; %s : %s = %s seconden." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ parallel rekenen
def parallel(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("Een taak duurt <b>%d minuten</b> op één processor en kan worden verdeeld in gelijke, onafhankelijke delen. Hoe lang duurt het in het ideale geval met <b>%d processors</b>?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "minuten", "Elke processor doet tegelijk 1/%d van het werk: %d : %d = %d minuten." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Een programma heeft <b>%d seconden</b> werk dat alleen na elkaar kan en <b>%d seconden</b> werk dat over processors kan worden verdeeld. Hoe lang duurt het met %d processors?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "seconden", "Het deel dat na elkaar moet, gaat niet sneller: %d + %d : %d = %d seconden." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("Een bestand staat op <b>%d servers</b>, met %d kopieën van elk deel. Hoeveel servers mogen er in het slechtste geval tegelijk uitvallen zonder dat er een deel verloren gaat?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Als elk deel %d kopieën heeft, gaat het pas verloren als er %d servers tegelijk uitvallen: %d storingen is nog veilig." % (d, d, d - 1))


# ------------------------------------------------------------ robotica
RICHTING = ["noord", "oost", "zuid", "west"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["vooruit", "vooruit", "rechts", "links"])
        cmds.append(c)
        if c == "vooruit":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "rechts":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Een robot begint in punt (0, 0) en kijkt naar het <b>noorden</b>. ‘vooruit’ verplaatst hem één vakje; ‘rechts’ en ‘links’ draaien hem 90° zonder te verplaatsen. Opdrachten: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "In welk punt stopt de robot?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Volg de opdrachten een voor een en onthoud welke kant de robot op kijkt.")
    return sq(q + "Welke kant kijkt de robot aan het eind op?", RICHTING[d], [z for z in RICHTING if z != RICHTING[d]], "Elke draai naar rechts gaat één windrichting met de klok mee; naar links tegen de klok in.")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["afstand = %d" % v, "if afstand < %d:" % lim, "  print('stop')", "else:", "  print('rijden')"], ["stop", "rijden", "draaien", "fout"],
                     "De sensor meet %d cm; de grens is %d cm." % (v, lim))
    licht = R.randint(0, 100)
    return pyout(["licht = %d" % licht, "if licht < 30:", "  print('lamp aan')", "elif licht < 70:", "  print('lamp gedimd')", "else:", "  print('lamp uit')"],
                 ["lamp aan", "lamp gedimd", "lamp uit", "fout"], "Het programma vergelijkt de meting van de lichtsensor (%d) met de grenzen 30 en 70." % licht)


# ------------------------------------------------------------ AI en data
def nauwkeurigheid(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>voorspeld: spam</th><th>voorspeld: geen spam</th></tr><tr><th>spam</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>geen spam</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "Een AI-model deelt %d e-mails in. Hoeveel e-mails zijn goed ingedeeld?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Goed = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Wat is de nauwkeurigheid van het model (het percentage goede antwoorden, afgerond)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Nauwkeurigheid = goed : totaal = %d : %d ≈ %d%%." % (tp + tn, tot, p))


def buren(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["kat", "hond"]))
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
    return sq("Trainingsdata: %s. Welk label geeft de methode k-dichtstbijzijnde buren (k-NN) met <b>k = %d</b> en de rechte afstand aan het punt (%d, %d)?" % (txt, k, x, y),
              a, ["kat" if a == "hond" else "hond", "gelijkspel", "geen"], "De %d dichtstbijzijnde punten: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def simulatie(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["populatie = %d" % p, "for jaar in range(%d):" % n, "  populatie = populatie * %d" % r, "print(populatie)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "De populatie wordt elk jaar met %d vermenigvuldigd, %d keer: %d × %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["water = %d" % s, "dagen = 0", "while water > %d:" % (s - d * n), "  water = water - %d" % d, "  dagen = dagen + 1", "print(dagen)"], [n + 1, n - 1, s // d, d],
                     "De tank wordt elke dag %d minder tot hij op %d staat: %d dagen." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "Bij elke stap komt de snelheid bij de positie en wordt de snelheid 1 groter: %s." % " + ".join(str(v + i) for i in range(t)))
