# -*- coding: utf-8 -*-
"""España / Tecnología y Digitalización: generadores de preguntas en español (traducidos de br_inf_gen).
fn(R) -> item o None. El código Python se ejecuta para obtener la respuesta."""
import math
from es_sci import it, nq as _nq, _es
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "¿Qué muestra este programa en pantalla?"


def mil(n):
    """4 cifras juntas (1000), 5 o más con espacio fino (12 345)"""
    return _es(str(n))


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    """los enteros grandes se escriben exactos (12 000 000); los demás números van a es_sci.nq"""
    if isinstance(ans, int) and abs(ans) >= 10 ** 6 and all(isinstance(w, int) for w in wrongs if w is not None):
        a = mil(ans)
        out = []
        for w in wrongs:
            if w is None or w == ans or (w < 0 and not neg) or w == 0:
                continue
            s = mil(w)
            if s not in out:
                out.append(s)
        if len(out) < 3:
            return None
        u = " " + unit if unit else ""
        return it(q, a + u, [x + u for x in out[:3]], e)
    return _nq(q, ans, wrongs, unit, e, d=d, neg=neg)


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
    bf = _blank(lines, a, "es")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ representación de números
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("¿Cuál es el valor decimal del número binario <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Se suman las potencias de 2 donde hay un 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("¿Cómo se escribe <b>%d</b> en binario?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Se divide entre 2 varias veces y se leen los restos de abajo arriba: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("¿Cuál es el valor decimal de <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("¿Cómo se escribe <b>%d</b> en hexadecimal?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d, es decir, %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("¿Cómo se escribe <b>%s</b>₂ en hexadecimal?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Se agrupan los bits de 4 en 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("¿Cuál es el mayor número natural que se puede representar con <b>%d bits</b>?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Con %d bits hay 2^%d = %s combinaciones, de 0 a %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Calcula en binario: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, es decir, %s en binario (con las llevadas)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("En la tabla ASCII, el código de «A» es 65. ¿Cuál es el código de «%s»?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Las letras son consecutivas: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("En la tabla ASCII, el código de «a» es 97. ¿Cuál es el código de «%s»?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["acción", "niño", "año", "canción", "árbol", "música", "lápiz", "camión", "señal", "ratón", "pingüino", "corazón"])
    n = len(w.encode("utf-8"))
    return nq("¿Cuántos bytes ocupa la palabra <b>%s</b> codificada en UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Las letras sin tilde ocupan 1 byte; las letras con tilde, la ñ y la ü ocupan 2 bytes en UTF-8: %d bytes." % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("¿Cuántos píxeles tiene una imagen de <b>%s × %s</b> píxeles?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s píxeles." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Una imagen de <b>%s × %s</b> píxeles usa RGB con 3 bytes por píxel, sin compresión. ¿Cuántos MB ocupa (1 MB = 10⁶ bytes)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s bytes." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Con <b>%d bits</b> por píxel, ¿cuántos colores distintos se pueden representar?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Con %d bits hay 2^%d = %s combinaciones." % (bits, bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("¿Cuántos bytes hay en <b>%d %s</b> (prefijos del Sistema Internacional, 1 kB = 1000 bytes)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s bytes." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("¿Cuántos bits hay en <b>%d bytes</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bits: %d × 8 = %d bits." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("En un pendrive de <b>%d GB</b> se van a guardar archivos de %d MB cada uno. ¿Cuántos archivos caben como máximo (1 GB = 1000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("¿Cuántos bytes hay en <b>%d KiB</b> (1 KiB = 1024 bytes)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1024 = %s bytes." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("BN") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Una fila de una imagen en blanco (B) y negro (N) es <b>%s</b>. ¿Cómo queda con la codificación por repetición (RLE: número seguido del color)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Se cuentan las repeticiones seguidas del mismo color: %s." % enc)
    return sq("¿Qué secuencia representa la fila codificada por repetición (RLE) <b>%s</b>?" % enc, s, [s[::-1] if s[::-1] != s else s + "B", s[1:] + s[0] if s[1:] + s[0] != s else s + "N", "".join("N" if c == "B" else "B" for c in s)],
              "Se repite cada color el número de veces indicado.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("¿Cómo se representa <b>−%d</b> en complemento a 2 con 8 bits?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Se escribe %d = %s, se invierten los bits (%s) y se suma 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("La palabra de 8 bits <b>%s</b> representa un entero en complemento a 2. ¿Cuánto vale?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "El bit de la izquierda es 1: el número es negativo. %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("En complemento a 2 con <b>%d bits</b>, ¿cuál es el menor número representable?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Con %d bits se va de −%s a %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("En complemento a 2 con <b>%d bits</b>, ¿cuál es el mayor número representable?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Con %d bits se va de −%s a %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ lógica
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Se evalúa cada comparación: and es verdadero si las dos lo son, or si al menos una lo es, y not invierte el valor.")


PUERTAS = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def puerta(R):
    g = R.choice(sorted(PUERTAS))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = PUERTAS[g](x, y)
        return sq("¿Cuál es la salida de la puerta <b>%s</b> con entradas A = %d y B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "No se puede saber"], "Tabla de verdad de %s: para (%d, %d) la salida es %d." % (g, x, y, v))
    c = sum(PUERTAS[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("En la tabla de verdad de la puerta <b>%s</b> con dos entradas, ¿cuántas filas tienen salida 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Se prueban las 4 combinaciones: %d dan 1." % c)


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Se siguen las asignaciones línea a línea.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// da el cociente entero y % da el resto de la división.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n vale %d, después %d y después %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** es la potencia y / siempre da un número decimal (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'hola'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Sevilla'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "En Python, %s es de tipo %s." % (v, t), q="¿De qué tipo es el valor guardado en x?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) va de %d a %d (el último valor no entra): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "Se divide %d entre %d hasta llegar a 0, contando los pasos." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Bucles anidados: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Se cuentan los elementos mayores que %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('negativo')", "elif n < 10:", "  print('pequeño')", "elif n < 20:", "  print('mediano')", "else:", "  print('grande')"],
                 ["negativo", "pequeño", "mediano", "grande"], "Python comprueba las condiciones en orden y ejecuta solo el primer bloque verdadero.")


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Los índices empiezan en 0: t[%d] es el elemento número %d." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] es el último elemento y t[0] es el primero.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append añade un elemento al final: la longitud aumenta en 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "La lista por comprensión se queda con los elementos pares y multiplica cada uno por 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "El corte t[%d:%d] se detiene antes del índice %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "Es el algoritmo del máximo: m guarda el mayor valor visto hasta ahora.")


NOMBRES = ["Lucía", "Hugo", "Martina", "Pablo", "Sofía", "Mateo", "Julia", "Daniel"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NOMBRES, 3)
    vv = R.sample(range(4, 11), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Se accede a un valor por su clave.")
    if k == 1:
        return pyout([D, "d['Leo'] = 9", "print(len(d))"], ["3", "9", "5", "1"], "Una clave nueva añade un par: ahora hay 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "El bucle recorre las claves; d[c] da el valor de cada una.")
    if k == 3:
        return pyout(["alumno = {'nombre': '%s', 'edad': %d, 'nota': %d}" % (nn[0], vv[0] + 7, vv[1]), "print(alumno['nota'] + alumno['edad'])"],
                     [vv[0] + 7, vv[1], vv[1] + vv[0], "%s%d" % (nn[0], vv[1])], "Un registro guarda varios campos con nombre: se suma la nota con la edad.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Leo"])], ["True", "False", "None", "KeyError"], "in comprueba si la clave existe en el diccionario.")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d; después f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def suma(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(suma(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(base, altura):", "  return base * altura", "print(area(%d, %d) + area(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "La misma función sirve para rectángulos distintos: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d y g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["ordenador", "algoritmo", "python", "teclado", "variable", "programa", "internet", "datos"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len da el número de caracteres.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "El corte s[1:4] toma los índices 1, 2 y 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Se cuenta cuántas veces aparece «%s»: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "El corte [::-1] invierte el texto.")


# ------------------------------------------------------------ depuración
def depura(R):
    """¿en qué línea está el error?"""
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('suma:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('suma:', s"}[bad]
        why = {1: "faltan los dos puntos al final del for", 2: "la línea del bucle necesita sangría", 3: "falta cerrar el paréntesis"}[bad]
    elif k == 1:
        L2 = ["edad = input('Edad: ')", "nacimiento = 2026 - edad", "print(nacimiento)"]
        bad, why = 1, "input devuelve texto: hay que convertirlo con int(edad)"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "la lista tiene los índices 0, 1 y 2: t[3] no existe"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('igual')"]
        bad, why = 1, "para comparar se usa ==, no ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 está fuera del bucle (sin sangría): el bucle no termina nunca"
    opts = ["línea %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("ninguna línea")
    return sq(code(L2) + "Este programa tiene un error. ¿En qué línea está?", "línea %d" % (bad + 1), [o for o in opts if o != "línea %d" % (bad + 1)],
              "El error está en la línea %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ algoritmos clásicos
def insercion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Se aplica la ordenación por inserción a %s. ¿Cómo queda la lista después de insertar los elementos de índice 1 a %d?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Después de %d pasos, los %d primeros elementos están ordenados entre sí." % (k, k + 1))


def seleccion_ord(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Se aplica la ordenación por selección a %s. ¿Cómo queda la lista después de %d %s?" % (lst(xs), k, "pasos" if k > 1 else "paso"), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "En cada paso se busca el menor valor de la parte sin ordenar y se intercambia con el primero de esa parte.")


def burbuja(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Ordenación por burbuja (de menor a mayor) de %s: ¿cómo queda la lista después de la primera pasada?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Se comparan los vecinos y se intercambian los que están desordenados: al final de la pasada el mayor queda al final.")
    return nq("Ordenación por burbuja (de menor a mayor) de %s: ¿cuántos intercambios hay en la primera pasada?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Se cuentan los pares de vecinos intercambiados: %d." % sw)


def busqueda(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("En la búsqueda secuencial (lineal) se busca <b>%d</b> en %s, del principio al final. ¿Cuántas comparaciones se hacen hasta encontrarlo?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Se compara un elemento cada vez: %d está en la posición %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("En una lista ordenada de <b>%s</b> elementos, ¿cuántas comparaciones hace como máximo la búsqueda binaria?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Cada paso parte la lista por la mitad: unas log₂(n) + 1 = %d comparaciones." % c)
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
    return nq("Se busca <b>%d</b> con búsqueda binaria en %s (centro = (inicio + fin) // 2). ¿Con cuántos valores se compara %d?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Valores comparados: %s." % ", ".join(map(str, s)))


def complejidad(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Un algoritmo O(n²) tarda 1 segundo con n = %s. ¿Cuántos segundos tarda, aproximadamente, con n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "s",
                  "Si n se hace %d veces mayor, el tiempo crece %d² = %d veces." % (f, f, f * f))
    if k == 1:
        return nq("Un algoritmo O(n) tarda 2 segundos con n = %s. ¿Cuántos segundos tarda, aproximadamente, con n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "s",
                  "Con coste lineal, el tiempo crece como n: %d × 2 = %d s." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>  for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("búsqueda binaria en una lista ordenada", "O(log n)"), ("ordenación por selección", "O(n²)"), ("ordenación por mezcla (merge sort)", "O(n log n)"), ("buscar el mayor valor de una lista", "O(n)")]
    c, a = R.choice(xs)
    return sq("¿Cuál es la complejidad temporal de: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Se cuenta cómo crece el número de operaciones con n: %s." % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def recursion(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f calcula el factorial: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p calcula la potencia: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s suma las cifras de %d." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "¿Cuántas veces se llama a la función f en total (contando la primera llamada)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Cada llamada con n ≥ 2 genera otras dos: f(%d) hace %d llamadas en total." % (n, _calls(n)))


def pila_cola(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("desapilar" if k == 0 else "desencolar")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("apilar(%d)" if k == 0 else "encolar(%d)") % x)
    if not st or not out:
        return None
    nombre = "pila" if k == 0 else "cola"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Sobre una %s vacía se hacen estas operaciones: %s. ¿Qué elemento sale en la siguiente extracción?" % (nombre, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "La pila es LIFO (el último en entrar es el primero en salir); la cola es FIFO (el primero en entrar es el primero en salir).")
    return sq("Sobre una %s vacía se hacen estas operaciones: %s. ¿Cuál fue el último elemento extraído?" % (nombre, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Se siguen las operaciones una a una (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ grafos y árboles
def _grafo(R):
    s = list("ABCDEF")[:R.randint(5, 6)]
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 3)):
        p = tuple(sorted(R.sample(s, 2)))
        e.add(p)
    return s, sorted(e)


def grafo(R):
    s, e = _grafo(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = ", ".join("%s–%s" % p for p in e)
    k = R.randrange(5)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("Un grafo no dirigido tiene las aristas: %s. ¿Cuál es el grado del vértice <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s está unido a %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Un grafo no dirigido tiene las aristas: %s. ¿Cuántas aristas tiene?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Se cuentan los pares de la lista: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("Un grafo no dirigido tiene las aristas: %s. ¿Cuál es la suma de los grados de todos los vértices?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Cada arista cuenta dos veces, una en cada extremo: 2 × %d = %d." % (len(e), tot))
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
        return nq("Grafo con las aristas: %s. ¿Cuál es el menor número de aristas de un camino de A a <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Saliendo de A y avanzando por capas de vecinos, se llega a %s en %d %s." % (x, dist[x], "arista" if dist[x] == 1 else "aristas"))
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
    return sq("Grafo con las aristas: %s. ¿Cuál es el orden del recorrido en anchura desde A (vecinos en orden alfabético)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "El recorrido en anchura visita todos los vecinos de A, después los vecinos de estos (usa una cola).")


def arbol(R):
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

    def en(t):
        return [] if t is None else en(t[1]) + [t[0]] + en(t[2])

    def hojas(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else hojas(t[1]) + hojas(t[2]))
    q = "Se insertan, en este orden, los valores %s en un árbol binario de búsqueda vacío. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "¿Cuál es la altura del árbol (un árbol con solo la raíz tiene altura 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "La altura es el número de nodos del camino más largo de la raíz a una hoja: %d." % h(t))
    if k == 1:
        f = hojas(t)
        return nq(q + "¿Cuántas hojas (nodos sin hijos) tiene el árbol?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Se cuentan los nodos sin hijo izquierdo ni derecho: %d." % f)
    if k == 2:
        return sq(q + "¿Cuál es el recorrido en orden (izquierda, raíz, derecha)?", " ".join(map(str, en(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "En un árbol binario de búsqueda, el recorrido en orden da los valores de menor a mayor.")
    return sq(q + "¿Cuál es el recorrido en preorden (raíz, izquierda, derecha)?", " ".join(map(str, pre(t))), [" ".join(map(str, en(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Preorden: primero la raíz, después el subárbol izquierdo y por último el derecho.")


# ------------------------------------------------------------ autómatas
def automata(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("Un autómata tiene los estados PAR (inicial) e IMPAR. Al leer un 1 cambia de estado; al leer un 0 se queda donde está. ¿En qué estado termina después de leer <b>%s</b>?" % s,
                  "PAR" if par else "IMPAR", ["IMPAR" if par else "PAR", "se bloquea en el primer 0", "vuelve al inicio con cada 0"], "La cadena tiene %d unos: el autómata cambia de estado %d veces." % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["moneda", "empujón"]) for _ in range(R.randint(4, 7))]
        st = "bloqueado"
        n = 0
        for e in seq:
            if st == "bloqueado" and e == "moneda":
                st = "desbloqueado"
            elif st == "desbloqueado" and e == "empujón":
                st = "bloqueado"
                n += 1
        q = ("Un torniquete empieza <b>bloqueado</b>. La moneda lo desbloquea; un empujón con el torniquete desbloqueado deja pasar a una persona y lo vuelve a bloquear; en los demás casos no cambia nada. "
             "Eventos: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "¿Cómo termina el torniquete?", st, ["desbloqueado" if st == "bloqueado" else "bloqueado", "roto", "sin estado"], "Se sigue la tabla de transiciones evento a evento.")
        return nq(q + "¿Cuántas personas han pasado?", n, [n + 1, seq.count("moneda"), seq.count("empujón"), n + 2], "", "Solo pasa alguien cuando hay un empujón con el torniquete desbloqueado: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("Un autómata acepta las palabras (con las letras a y b) que terminan en «ab». ¿Se acepta la palabra <b>%s</b>?" % w, "sí" if ok else "no",
              ["no" if ok else "sí", "solo si empieza por a", "depende de la longitud"], ("La palabra %s termina en «ab»." if ok else "La palabra %s no termina en «ab».") % w)


# ------------------------------------------------------------ redes
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("¿Cuál es la dirección de red del equipo <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "La máscara /%d conserva los primeros %d bits (%d bytes) y pone a cero el resto." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("¿Cuántos equipos se pueden direccionar en una red <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Quedan %d bits para los equipos: 2^%d − 2 = %s (se restan la dirección de red y la de difusión)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Los equipos <b>%s</b> y <b>%s</b> usan la máscara /%d. ¿Están en la misma red?" % (addr, o, m), "sí" if same else "no", ["no" if same else "sí", "solo con un router", "no se puede saber"],
              "Se comparan los primeros %d bytes de las dos direcciones." % (m // 8))


def velocidad(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("¿Cuántos segundos se tarda en transferir un archivo de <b>%d MB</b> con una conexión de <b>%d Mbit/s</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "s",
              "%d MB = %s Mbit; %s : %d = %d s." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def paquetes(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Un archivo de <b>%s bytes</b> se divide en paquetes que llevan como máximo <b>%s bytes</b> de datos cada uno. ¿Cuántos paquetes hacen falta?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s : %s = %s; se redondea hacia arriba: %d paquetes." % (mil(f), mil(p), _es("%g" % (f / p)), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("Los paquetes de un mensaje llegan en el orden %s. Cada uno lleva un número de secuencia. ¿Qué hace el ordenador que los recibe?" % ", ".join(map(str, order)),
                  "los ordena por número de secuencia y reconstruye el mensaje", ["descarta los paquetes desordenados", "muestra el mensaje en el orden de llegada", "pide de nuevo el mensaje entero"],
                  "El número de secuencia permite reconstruir el mensaje en el orden correcto, aunque los paquetes lleguen desordenados.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Un mensaje se envió en <b>%d paquetes</b> y %d se %s por el camino. ¿Cuántos paquetes hay que reenviar?" % (n, p, "perdió" if p == 1 else "perdieron"), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Solo se reenvían los paquetes perdidos: %d." % p)


# ------------------------------------------------------------ datos y hojas de cálculo
def hoja(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(5)
    if k == 0:
        return nq(tab + "¿Qué valor muestra la celda con la fórmula <b>=SUMA(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Suma de A1 a A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "¿Qué valor muestra la celda con la fórmula <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "El mayor valor de B1 a B4 es %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "¿Qué valor muestra la fórmula <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "¿Qué valor muestra la fórmula <b>=CONTAR.SI(A1:A4;\">%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Se cuentan las celdas mayores que %d." % v)
    return sq("La celda C1 contiene <b>=A1+B$1</b>. ¿Qué fórmula aparece al copiarla en C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "La referencia relativa A1 pasa a A3; en B$1 la fila está fijada por el signo de dólar.")


ALUMNOS = [("Lucía", "1A", 8), ("Hugo", "1B", 6), ("Martina", "1A", 9), ("Pablo", "1C", 5), ("Sofía", "1B", 7), ("Mateo", "1C", 6), ("Julia", "1A", 7), ("Daniel", "1B", 10)]


def sql_tab(rows):
    return "<b>Alumno</b><table class='sn-table'><tr><th>nombre</th><th>grupo</th><th>nota</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(ALUMNOS, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([6, 7, 8])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "¿Cuántas filas devuelve la consulta?<span class='code'>SELECT nombre FROM Alumno WHERE nota &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Se quedan las notas mayores o iguales que %d." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "¿Qué devuelve la consulta?<span class='code'>SELECT MAX(nota) FROM Alumno WHERE grupo = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 11], "", "La nota más alta del grupo %s es %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "¿Qué devuelve la consulta?<span class='code'>SELECT COUNT(DISTINCT grupo) FROM Alumno;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT cuenta cada grupo una sola vez.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        if o[0][2] == o[1][2]:
            return None
        return sq(sql_tab(rows) + "¿Qué nombre aparece en la primera fila del resultado?<span class='code'>SELECT nombre FROM Alumno ORDER BY nota;</span>", o[0][0], [o[-1][0], rows[0][0], o[1][0]],
                  "ORDER BY ordena de menor a mayor cuando no se indica nada más.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "¿Cuántas filas devuelve la consulta?<span class='code'>SELECT grupo, COUNT(*) FROM Alumno GROUP BY grupo;</span>", len(g), [6, len(g) + 1, max(g.values()), 1], "",
              "GROUP BY crea una fila para cada grupo distinto.")


def estadistica(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Después de ordenar, el elemento central es la mediana: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "El rango es el mayor menos el menor: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum suma los valores y // da la parte entera de la media: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ seguridad y criptografía
def cesar(R):
    w = R.choice(["SECRETO", "PYTHON", "ROUTER", "BINARIO", "MENSAJE", "TECLADO", "ESCUELA", "CLAVE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("Se cifra <b>%s</b> con el cifrado César de clave %d (desplazamiento hacia la derecha, alfabeto de 26 letras sin la Ñ). ¿Cuál es el mensaje cifrado?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Cada letra avanza %d posiciones en el alfabeto." % k)
    return sq("El mensaje <b>%s</b> se cifró con el cifrado César de clave %d (alfabeto de 26 letras sin la Ñ). ¿Cuál es el texto original?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Se retrocede cada letra %d posiciones." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Calcula el XOR bit a bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "El XOR da 1 cuando los dos bits son distintos.")


SIMB = [(36, "letras minúsculas y cifras"), (52, "letras mayúsculas y minúsculas"), (62, "letras mayúsculas, minúsculas y cifras")]


def contrasena(R):
    k = R.randrange(6)
    if k == 3:
        m, nombre = R.choice(SIMB)
        n = R.choice([2, 3])
        return nq("Una contraseña tiene <b>%d caracteres</b>, elegidos entre %d símbolos (%s). ¿Cuántas contraseñas distintas hay?" % (n, m, nombre), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), n ** m if n ** m < 10 ** 9 else m * m * n * 2], "",
                  "Hay %d opciones en cada una de las %d posiciones: %d^%d = %s." % (m, n, m, n, mil(m ** n)))
    if k == 4:
        m, nombre = R.choice(SIMB + [(10, "cifras"), (26, "letras minúsculas")])
        return nq("En una contraseña formada por %s (%d símbolos), ¿por cuánto se multiplica el número de contraseñas posibles al añadir <b>un carácter</b>?" % (nombre, m), m, [2, m + 1, m * 2, m - 1], "",
                  "La nueva posición tiene %d opciones, así que el total se hace %d veces mayor." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Un programa prueba <b>%s contraseñas por segundo</b>. ¿Cuánto tarda, en el peor caso, en probar todas las contraseñas de %d cifras?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "s",
                  "10^%d = %s contraseñas; %s : %s = %s s." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Una contraseña tiene <b>%d cifras</b> (de 0 a 9). ¿Cuántas contraseñas distintas hay?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "Hay 10 opciones en cada posición: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Una contraseña tiene <b>%d letras</b> minúsculas (26 letras, sin ñ ni tildes). ¿Cuántas contraseñas distintas hay?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "26 opciones en cada posición: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Un programa prueba <b>%s contraseñas por segundo</b>. ¿Cuántos segundos tarda, en el peor caso, en probar todas las contraseñas de %d caracteres elegidos entre %d símbolos?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "s", "%d^%d = %s contraseñas; %s : %s = %s s." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ paralelismo
def paralelo(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("Una tarea tarda <b>%d minutos</b> en un solo procesador y se puede dividir en partes iguales e independientes. ¿Cuánto tarda con <b>%d procesadores</b>, en el caso ideal?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "min", "Cada procesador hace 1/%d del trabajo al mismo tiempo: %d : %d = %d min." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Un programa tiene <b>%d s</b> de trabajo que solo se puede hacer en secuencia y <b>%d s</b> que se pueden repartir entre procesadores. ¿Cuánto tarda con %d procesadores?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "s", "La parte secuencial no se acelera: %d + %d : %d = %d s." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("Un archivo se guarda en <b>%d servidores</b> distintos, con %d copias de cada parte. ¿Cuántos servidores pueden fallar a la vez sin que se pierda ninguna parte, en el peor caso?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Si cada parte tiene %d copias, solo se pierde cuando fallan las %d: se aguantan %d fallos." % (d, d, d - 1))


# ------------------------------------------------------------ robótica
DIRS = ["norte", "este", "sur", "oeste"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["avanza", "avanza", "derecha", "izquierda"])
        cmds.append(c)
        if c == "avanza":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "derecha":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Un robot empieza en el punto (0, 0) mirando al <b>norte</b>. «avanza» mueve una casilla; «derecha» e «izquierda» giran 90° sin moverse. Órdenes: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "¿En qué punto termina?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Se siguen las órdenes una a una, recordando hacia dónde mira el robot.")
    return sq(q + "¿Hacia dónde mira al final?", DIRS[d], [z for z in DIRS if z != DIRS[d]], "Cada giro a la derecha avanza un punto cardinal en el sentido de las agujas del reloj; a la izquierda, en sentido contrario.")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["distancia = %d" % v, "if distancia < %d:" % lim, "  print('para')", "else:", "  print('avanza')"], ["para", "avanza", "gira", "error"],
                     "El sensor mide %d cm; el límite es %d cm." % (v, lim))
    luz = R.randint(0, 100)
    return pyout(["luz = %d" % luz, "if luz < 30:", "  print('enciende el faro')", "elif luz < 70:", "  print('media luz')", "else:", "  print('faro apagado')"],
                 ["enciende el faro", "media luz", "faro apagado", "error"], "El programa compara la lectura del sensor de luz (%d) con los límites 30 y 70." % luz)


# ------------------------------------------------------------ IA y datos
def exactitud(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>predijo spam</th><th>predijo no spam</th></tr><tr><th>es spam</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>no es spam</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "Un modelo de IA clasificó %d correos. ¿Cuántos acertó?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Aciertos = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "¿Cuál es la exactitud del modelo (porcentaje de aciertos, redondeado)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Exactitud = aciertos : total = %d : %d ≈ %d %%." % (tp + tn, tot, p))


def vecino(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["gato", "perro"]))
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
    return sq("Ejemplos de entrenamiento: %s. Con el método de los k vecinos más cercanos, con <b>k = %d</b> y distancia en línea recta, ¿qué etiqueta recibe el punto (%d, %d)?" % (txt, k, x, y),
              a, ["gato" if a == "perro" else "perro", "empate", "ninguna"], "Los %d más cercanos son: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def simula(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["pob = %d" % p, "for anio in range(%d):" % n, "  pob = pob * %d" % r, "print(pob)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "La población se multiplica por %d cada año, %d veces: %d × %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["agua = %d" % s, "dia = 0", "while agua > %d:" % (s - d * n), "  agua = agua - %d" % d, "  dia = dia + 1", "print(dia)"], [n + 1, n - 1, s // d, d],
                     "El depósito pierde %d cada día hasta llegar a %d: %d días." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "En cada paso se suma la velocidad y esta aumenta en 1: %s." % " + ".join(str(v + i) for i in range(t)))
