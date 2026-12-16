# -*- coding: utf-8 -*-
"""Brasil / Computação (BNCC Computação): geradores de questões em português.
fn(R) -> item ou None. O código Python é executado para obter a resposta."""
import math
from br_sci import it, nq as _nq
from br_sci import _br
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "O que este programa mostra na tela?"


def mil(n):
    """1.000, 12.345 (ponto de milhar a partir de 4 algarismos)"""
    return _br(str(n))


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
    """inteiros grandes ficam exatos (12.000.000), os outros números vão para br_sci.nq"""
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
    bf = _blank(lines, a, "br")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ representação de números
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Qual é o valor decimal do número binário <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Somam-se as potências de 2 onde há um 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Como se escreve <b>%d</b> em binário?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Divide-se por 2 várias vezes e leem-se os restos de baixo para cima: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Qual é o valor decimal de <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Como se escreve <b>%d</b> em hexadecimal?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d, ou seja, %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Como se escreve <b>%s</b>₂ em hexadecimal?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Agrupam-se os bits de 4 em 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Qual é o maior número natural que se pode representar com <b>%d bits</b>?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Com %d bits há 2^%d = %s combinações, de 0 a %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def soma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Calcule em binário: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, ou seja, %s em binário (com os “vai um”)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("Na tabela ASCII, o código de “A” é 65. Qual é o código de “%s”?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "As letras são consecutivas: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("Na tabela ASCII, o código de “a” é 97. Qual é o código de “%s”?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["ação", "maçã", "café", "você", "avô", "pé", "irmã", "lápis", "órgão", "pão", "também", "três"])
    n = len(w.encode("utf-8"))
    return nq("Quantos bytes ocupa a palavra <b>%s</b> codificada em UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "As letras sem acento ocupam 1 byte; as acentuadas (e o ç) ocupam 2 bytes em UTF-8: %d bytes." % n)


def imagem(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Quantos pixels tem uma imagem de <b>%s × %s</b> pixels?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s pixels." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Uma imagem de <b>%s × %s</b> pixels usa RGB com 3 bytes por pixel, sem compressão. Quantos MB ela ocupa (1 MB = 10⁶ bytes)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s bytes." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Com <b>%d bits</b> por pixel, quantas cores diferentes podem ser representadas?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Com %d bits há 2^%d = %s combinações." % (bits, bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Quantos bytes há em <b>%d %s</b> (prefixos do Sistema Internacional, 1 kB = 1.000 bytes)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s bytes." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Quantos bits há em <b>%d bytes</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bits: %d × 8 = %d bits." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("Um pen drive de <b>%d GB</b> vai guardar arquivos de %d MB cada. Quantos arquivos cabem no máximo (1 GB = 1.000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s ÷ %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Quantos bytes há em <b>%d KiB</b> (1 KiB = 1.024 bytes)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1.024 = %s bytes." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("BP") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Uma linha de uma imagem em branco (B) e preto (P) é <b>%s</b>. Como fica com a codificação por repetição (RLE: número seguido da cor)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Contam-se as repetições seguidas da mesma cor: %s." % enc)
    return sq("A linha codificada por repetição (RLE) <b>%s</b> representa qual sequência?" % enc, s, [s[::-1] if s[::-1] != s else s + "B", s[1:] + s[0] if s[1:] + s[0] != s else s + "P", "".join("P" if c == "B" else "B" for c in s)],
              "Repete-se cada cor o número de vezes indicado.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Como se representa <b>−%d</b> em complemento de 2 com 8 bits?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Escreve-se %d = %s, invertem-se os bits (%s) e soma-se 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("A palavra de 8 bits <b>%s</b> representa um inteiro em complemento de 2. Quanto vale?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "O bit mais à esquerda é 1: o número é negativo. %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("Em complemento de 2 com <b>%d bits</b>, qual é o menor número representável?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Com %d bits vai-se de −%s a %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("Em complemento de 2 com <b>%d bits</b>, qual é o maior número representável?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Com %d bits vai-se de −%s a %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ lógica
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Erro", str(a), "None"],
                 "Avalia-se cada comparação: and é verdadeiro se as duas forem verdadeiras, or se pelo menos uma for, e not inverte o valor.")


PORTAS = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def porta(R):
    g = R.choice(sorted(PORTAS))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = PORTAS[g](x, y)
        return sq("Qual é a saída da porta <b>%s</b> com entradas A = %d e B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Não dá para saber"], "Tabela-verdade de %s: para (%d, %d) a saída é %d." % (g, x, y, v))
    c = sum(PORTAS[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("Na tabela-verdade da porta <b>%s</b> com duas entradas, quantas linhas têm saída 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Testam-se as 4 combinações: %d dão 1." % c)


# ------------------------------------------------------------ Python
def atribui(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Seguem-se as atribuições linha por linha.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// dá o quociente inteiro e % dá o resto da divisão.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n vale %d, depois %d, depois %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** é a potência e / sempre dá um número decimal (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'oi'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Recife'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "Em Python, %s é do tipo %s." % (v, t), q="Qual é o tipo do valor guardado em x?")


def laco(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) vai de %d a %d (o último valor não entra): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "Divide-se %d por %d até chegar a 0, contando os passos." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Laços aninhados: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Contam-se os elementos maiores que %d." % v)


def selecao(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('negativo')", "elif n < 10:", "  print('pequeno')", "elif n < 20:", "  print('médio')", "else:", "  print('grande')"],
                 ["negativo", "pequeno", "médio", "grande"], "O Python testa as condições em ordem e executa só o primeiro bloco verdadeiro.")


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Os índices começam em 0: t[%d] é o %dº elemento." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] é o último elemento e t[0] é o primeiro.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append acrescenta um elemento no fim: o tamanho aumenta 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "A lista por compreensão fica com os elementos pares e multiplica cada um por 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "A fatia t[%d:%d] para antes do índice %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "É o algoritmo do maior valor: m guarda o maior valor visto até agora.")


NOMES = ["Ana", "Pedro", "Júlia", "Lucas", "Bia", "Rafael", "Clara", "Davi"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NOMES, 3)
    vv = R.sample(range(4, 11), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Acessa-se um valor pela sua chave.")
    if k == 1:
        return pyout([D, "d['Enzo'] = 9", "print(len(d))"], ["3", "9", "5", "1"], "Uma chave nova acrescenta um par: agora são 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "O laço percorre as chaves; d[c] dá o valor de cada uma.")
    if k == 3:
        return pyout(["aluno = {'nome': '%s', 'idade': %d, 'nota': %d}" % (nn[0], vv[0] + 7, vv[1]), "print(aluno['nota'] + aluno['idade'])"],
                     [vv[0] + 7, vv[1], vv[1] + vv[0], "%s%d" % (nn[0], vv[1])], "Um registro guarda vários campos com nome: soma-se a nota com a idade.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Enzo"])], ["True", "False", "None", "KeyError"], "in verifica se a chave existe no dicionário.")


def funcao(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d; depois f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def soma(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(soma(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(base, altura):", "  return base * altura", "print(area(%d, %d) + area(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "A mesma função serve para retângulos diferentes: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d e g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["computador", "algoritmo", "python", "teclado", "variavel", "programa", "internet", "dados"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len dá o número de caracteres.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "A fatia s[1:4] pega os índices 1, 2 e 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Conta-se quantas vezes aparece “%s”: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "A fatia [::-1] inverte o texto.")


# ------------------------------------------------------------ depuração
def depura(R):
    """qual linha tem o erro?"""
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('soma:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('soma:', s"}[bad]
        why = {1: "falta o dois-pontos no fim do for", 2: "a linha do laço precisa de recuo (indentação)", 3: "falta fechar o parêntese"}[bad]
    elif k == 1:
        L2 = ["idade = input('Idade: ')", "ano = 2026 - idade", "print(ano)"]
        bad, why = 1, "input devolve texto: é preciso converter com int(idade)"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "a lista tem índices 0, 1 e 2: t[3] não existe"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('igual')"]
        bad, why = 1, "para comparar usa-se ==, não ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 está fora do laço (sem recuo): o laço nunca termina"
    opts = ["linha %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("nenhuma linha")
    return sq(code(L2) + "Este programa tem um erro. Em qual linha ele está?", "linha %d" % (bad + 1), [o for o in opts if o != "linha %d" % (bad + 1)],
              "O erro está na linha %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ algoritmos clássicos
def insercao(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Aplica-se a ordenação por inserção em %s. Como fica a lista depois de inserir os elementos de índice 1 a %d?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Depois de %d passos, os %d primeiros elementos estão em ordem entre si." % (k, k + 1))


def selecao_ord(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Aplica-se a ordenação por seleção em %s. Como fica a lista depois de %d %s?" % (lst(xs), k, "passos" if k > 1 else "passo"), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "Em cada passo procura-se o menor valor da parte não ordenada e troca-se com o primeiro dessa parte.")


def bolha(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Ordenação por bolha (crescente) em %s: como fica a lista depois da primeira passagem?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Comparam-se os vizinhos e trocam-se os que estão fora de ordem: no fim da passagem o maior está no final.")
    return nq("Ordenação por bolha (crescente) em %s: quantas trocas há na primeira passagem?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Contam-se os pares de vizinhos trocados: %d." % sw)


def busca(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Na busca sequencial (linear), procura-se <b>%d</b> em %s, do início para o fim. Quantas comparações são feitas até encontrá-lo?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Compara-se um elemento de cada vez: %d está na posição %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Numa lista ordenada de <b>%s</b> elementos, quantas comparações a busca binária faz no máximo?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Cada passo corta a lista pela metade: cerca de log₂(n) + 1 = %d comparações." % c)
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
    return nq("Procura-se <b>%d</b> com busca binária em %s (meio = (início + fim) // 2). Com quantos valores %d é comparado?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Valores comparados: %s." % ", ".join(map(str, s)))


def complexidade(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Um algoritmo O(n²) leva 1 segundo com n = %s. Quantos segundos leva, aproximadamente, com n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "s",
                  "Se n fica %d vezes maior, o tempo cresce %d² = %d vezes." % (f, f, f * f))
    if k == 1:
        return nq("Um algoritmo O(n) leva 2 segundos com n = %s. Quantos segundos leva, aproximadamente, com n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "s",
                  "Com custo linear, o tempo cresce como n: %d × 2 = %d s." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>\u00a0\u00a0for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("busca binária numa lista ordenada", "O(log n)"), ("ordenação por seleção", "O(n²)"), ("merge sort", "O(n log n)"), ("procurar o maior valor de uma lista", "O(n)")]
    c, a = R.choice(xs)
    return sq("Qual é a complexidade de tempo de: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Conta-se como cresce o número de operações com n: %s." % a)


def recursao(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f calcula o fatorial: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p calcula a potência: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s soma os algarismos de %d." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "Quantas vezes a função f é chamada no total (contando a primeira chamada)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Cada chamada com n ≥ 2 gera mais duas: f(%d) faz %d chamadas no total." % (n, _calls(n)))


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def pilha_fila(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("desempilha" if k == 0 else "remove")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("empilha(%d)" if k == 0 else "insere(%d)") % x)
    if not st or not out:
        return None
    nome = "pilha" if k == 0 else "fila"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Uma %s vazia recebe: %s. Qual elemento sai na próxima remoção?" % (nome, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "A pilha é LIFO (o último a entrar é o primeiro a sair); a fila é FIFO (o primeiro a entrar é o primeiro a sair).")
    return sq("Uma %s vazia recebe: %s. Qual foi o último elemento removido?" % (nome, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Seguem-se as operações uma a uma (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ grafos e árvores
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
        return nq("Um grafo não direcionado tem as arestas: %s. Qual é o grau do vértice <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s está ligado a %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Um grafo não direcionado tem as arestas: %s. Quantas arestas ele tem?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Contam-se os pares listados: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("Um grafo não direcionado tem as arestas: %s. Qual é a soma dos graus de todos os vértices?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Cada aresta conta duas vezes, uma em cada ponta: 2 × %d = %d." % (len(e), tot))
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
        return nq("Grafo com as arestas: %s. Qual é o menor número de arestas num caminho de A até <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Partindo de A e avançando por camadas de vizinhos, chega-se a %s em %d %s." % (x, dist[x], "aresta" if dist[x] == 1 else "arestas"))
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
    return sq("Grafo com as arestas: %s. Qual é a ordem da busca em largura a partir de A (vizinhos em ordem alfabética)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "A busca em largura visita todos os vizinhos de A, depois os vizinhos deles (usa uma fila).")


def arvore(R):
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

    def em(t):
        return [] if t is None else em(t[1]) + [t[0]] + em(t[2])

    def folhas(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else folhas(t[1]) + folhas(t[2]))
    q = "Inserem-se, nesta ordem, os valores %s numa árvore binária de busca vazia. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Qual é a altura da árvore (uma árvore só com a raiz tem altura 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "A altura é o número de nós no caminho mais longo da raiz até uma folha: %d." % h(t))
    if k == 1:
        f = folhas(t)
        return nq(q + "Quantas folhas (nós sem filhos) tem a árvore?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Contam-se os nós sem filho à esquerda nem à direita: %d." % f)
    if k == 2:
        return sq(q + "Qual é o percurso em ordem (esquerda, raiz, direita)?", " ".join(map(str, em(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "Numa árvore binária de busca, o percurso em ordem dá os valores em ordem crescente.")
    return sq(q + "Qual é o percurso em pré-ordem (raiz, esquerda, direita)?", " ".join(map(str, pre(t))), [" ".join(map(str, em(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Pré-ordem: primeiro a raiz, depois a subárvore esquerda e por fim a direita.")


# ------------------------------------------------------------ autômatos
def automato(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("Um autômato tem os estados PAR (inicial) e ÍMPAR. Ao ler 1 ele troca de estado; ao ler 0 fica onde está. Em qual estado ele termina depois de ler <b>%s</b>?" % s,
                  "PAR" if par else "ÍMPAR", ["ÍMPAR" if par else "PAR", "trava no primeiro 0", "volta ao início a cada 0"], "A cadeia tem %d uns: o autômato troca de estado %d vezes." % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["moeda", "empurrão"]) for _ in range(R.randint(4, 7))]
        st = "travada"
        n = 0
        for e in seq:
            if st == "travada" and e == "moeda":
                st = "destravada"
            elif st == "destravada" and e == "empurrão":
                st = "travada"
                n += 1
        q = ("Uma catraca começa <b>travada</b>. Moeda destrava; empurrão numa catraca destravada deixa uma pessoa passar e trava de novo; nos outros casos nada muda. "
             "Eventos: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "Como a catraca termina?", st, ["destravada" if st == "travada" else "travada", "quebrada", "sem estado"], "Segue-se a tabela de transições evento por evento.")
        return nq(q + "Quantas pessoas passaram?", n, [n + 1, seq.count("moeda"), seq.count("empurrão"), n + 2], "", "Só passa alguém quando há empurrão com a catraca destravada: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("Um autômato aceita as palavras (com letras a e b) que terminam em “ab”. A palavra <b>%s</b> é aceita?" % w, "sim" if ok else "não",
              ["não" if ok else "sim", "só se começar com a", "depende do tamanho"], ("A palavra %s termina em “ab”." if ok else "A palavra %s não termina em “ab”.") % w)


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
        return sq("Qual é o endereço de rede do host <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "A máscara /%d mantém os primeiros %d bits (%d bytes) e zera o resto." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Quantos hosts podem ser endereçados numa rede <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Sobram %d bits para os hosts: 2^%d − 2 = %s (tiram-se o endereço da rede e o de broadcast)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Os hosts <b>%s</b> e <b>%s</b> usam máscara /%d. Eles estão na mesma rede?" % (addr, o, m), "sim" if same else "não", ["não" if same else "sim", "só com um roteador", "não dá para saber"],
              "Comparam-se os primeiros %d bytes dos dois endereços." % (m // 8))


def velocidade(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Quantos segundos leva para transferir um arquivo de <b>%d MB</b> numa conexão de <b>%d Mbit/s</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "s",
              "%d MB = %s Mbit; %s ÷ %d = %d s." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def pacotes(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Um arquivo de <b>%s bytes</b> é dividido em pacotes que levam no máximo <b>%s bytes</b> de dados cada. Quantos pacotes são necessários?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s ÷ %s = %s; arredonda-se para cima: %d pacotes." % (mil(f), mil(p), _br("%g" % (f / p)), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("Os pacotes de uma mensagem chegam na ordem %s. Cada um tem um número de sequência. O que o computador que recebe faz?" % ", ".join(map(str, order)),
                  "reordena pelos números de sequência e monta a mensagem", ["descarta os pacotes fora de ordem", "mostra a mensagem na ordem em que chegou", "pede a mensagem inteira de novo"],
                  "O número de sequência permite remontar a mensagem na ordem certa, mesmo que os pacotes cheguem fora de ordem.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Uma mensagem foi enviada em <b>%d pacotes</b> e %d %s no caminho. Quantos pacotes precisam ser reenviados?" % (n, p, "se perdeu" if p == 1 else "se perderam"), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Só os pacotes perdidos são reenviados: %d." % p)


# ------------------------------------------------------------ dados e planilhas
def planilha(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(5)
    if k == 0:
        return nq(tab + "Que valor mostra a célula com a fórmula <b>=SOMA(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Soma de A1 até A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Que valor mostra a célula com a fórmula <b>=MÁXIMO(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "O maior valor de B1 a B4 é %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Que valor mostra a fórmula <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Que valor mostra a fórmula <b>=CONT.SE(A1:A4;\">%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Contam-se as células maiores que %d." % v)
    return sq("A célula C1 contém <b>=A1+B$1</b>. Que fórmula aparece ao copiá-la para C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "A referência relativa A1 vira A3; em B$1 a linha está travada pelo cifrão.")


ALUNOS = [("Ana", "1A", 8), ("Pedro", "1B", 6), ("Júlia", "1A", 9), ("Lucas", "1C", 5), ("Bia", "1B", 7), ("Rafael", "1C", 6), ("Clara", "1A", 7), ("Davi", "1B", 10)]


def sql_tab(rows):
    return "<b>Aluno</b><table class='sn-table'><tr><th>nome</th><th>turma</th><th>nota</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(ALUNOS, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([6, 7, 8])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Quantas linhas a consulta devolve?<span class='code'>SELECT nome FROM Aluno WHERE nota &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Ficam as notas maiores ou iguais a %d." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "O que a consulta devolve?<span class='code'>SELECT MAX(nota) FROM Aluno WHERE turma = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 11], "", "A maior nota da turma %s é %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "O que a consulta devolve?<span class='code'>SELECT COUNT(DISTINCT turma) FROM Aluno;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT conta cada turma uma só vez.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        if o[0][2] == o[1][2]:
            return None
        return sq(sql_tab(rows) + "Qual nome aparece na primeira linha do resultado?<span class='code'>SELECT nome FROM Aluno ORDER BY nota;</span>", o[0][0], [o[-1][0], rows[0][0], o[1][0]],
                  "ORDER BY ordena em ordem crescente quando não se indica nada.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Quantas linhas a consulta devolve?<span class='code'>SELECT turma, COUNT(*) FROM Aluno GROUP BY turma;</span>", len(g), [6, len(g) + 1, max(g.values()), 1], "",
              "GROUP BY cria uma linha para cada turma diferente.")


def estatistica(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Depois de ordenar, o elemento do meio é a mediana: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "A amplitude é o maior menos o menor: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum soma os valores e // dá a parte inteira da média: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ segurança e criptografia
def cesar(R):
    w = R.choice(["SEGREDO", "PYTHON", "ROTEADOR", "BINARIO", "MENSAGEM", "TECLADO", "ESCOLA", "CHAVE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("Cifra-se <b>%s</b> com a cifra de César de chave %d (deslocamento para a direita, alfabeto de 26 letras). Qual é a mensagem cifrada?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Cada letra anda %d posições no alfabeto." % k)
    return sq("A mensagem <b>%s</b> foi cifrada com a cifra de César de chave %d. Qual é o texto original?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Volta-se cada letra %d posições." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Calcule o XOR bit a bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "O XOR dá 1 quando os dois bits são diferentes.")


SIMB = [(36, "letras minúsculas e algarismos"), (52, "letras maiúsculas e minúsculas"), (62, "letras maiúsculas, minúsculas e algarismos")]


def senha(R):
    k = R.randrange(6)
    if k == 3:
        m, nome = R.choice(SIMB)
        n = R.choice([2, 3])
        return nq("Uma senha tem <b>%d caracteres</b>, escolhidos entre %d símbolos (%s). Quantas senhas diferentes existem?" % (n, m, nome), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), n ** m if n ** m < 10 ** 9 else m * m * n * 2], "",
                  "São %d escolhas em cada uma das %d posições: %d^%d = %s." % (m, n, m, n, mil(m ** n)))
    if k == 4:
        m, nome = R.choice(SIMB + [(10, "algarismos"), (26, "letras minúsculas")])
        return nq("Numa senha feita de %s (%d símbolos), acrescentar <b>um caractere</b> multiplica o número de senhas possíveis por quanto?" % (nome, m), m, [2, m + 1, m * 2, m - 1], "",
                  "A nova posição tem %d escolhas, então o total fica %d vezes maior." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Um programa testa <b>%s senhas por segundo</b>. Quanto tempo leva, no pior caso, para testar todas as senhas de %d algarismos?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "s",
                  "10^%d = %s senhas; %s ÷ %s = %s s." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Uma senha tem <b>%d algarismos</b> (0 a 9). Quantas senhas diferentes existem?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "São 10 escolhas em cada posição: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Uma senha tem <b>%d letras</b> minúsculas (26 letras, sem acentos). Quantas senhas diferentes existem?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "26 escolhas em cada posição: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Um programa testa <b>%s senhas por segundo</b>. Quantos segundos leva, no pior caso, para testar todas as senhas de %d caracteres escolhidos entre %d símbolos?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "s", "%d^%d = %s senhas; %s ÷ %s = %s s." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ paralelismo
def paralelo(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("Uma tarefa leva <b>%d minutos</b> num único processador e pode ser dividida em partes iguais e independentes. Quanto tempo leva com <b>%d processadores</b>, no caso ideal?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "min", "Cada processador faz 1/%d do trabalho ao mesmo tempo: %d ÷ %d = %d min." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Um programa tem <b>%d s</b> de trabalho que só pode ser feito em sequência e <b>%d s</b> que podem ser divididos entre processadores. Quanto tempo ele leva com %d processadores?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "s", "A parte sequencial não acelera: %d + %d ÷ %d = %d s." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("Um arquivo é guardado em <b>%d servidores</b> diferentes, com %d cópias de cada parte. Quantos servidores podem falhar ao mesmo tempo sem que nenhuma parte se perca, no pior caso?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Se cada parte tem %d cópias, ela só se perde quando todas as %d falham: aguentam-se %d falhas." % (d, d, d - 1))


# ------------------------------------------------------------ robótica
DIRS = ["norte", "leste", "sul", "oeste"]


def robo(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["frente", "frente", "direita", "esquerda"])
        cmds.append(c)
        if c == "frente":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "direita":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Um robô começa no ponto (0, 0) virado para o <b>norte</b>. “frente” anda uma casa, “direita” e “esquerda” giram 90° sem sair do lugar. Comandos: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "Em que ponto ele termina?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Seguem-se os comandos um a um, lembrando para onde o robô está virado.")
    return sq(q + "Para onde ele termina virado?", DIRS[d], [z for z in DIRS if z != DIRS[d]], "Cada giro à direita avança um ponto cardeal no sentido horário; à esquerda, no anti-horário.")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["distancia = %d" % v, "if distancia < %d:" % lim, "  print('para')", "else:", "  print('anda')"], ["para", "anda", "gira", "erro"],
                     "O sensor mede %d cm; o limite é %d cm." % (v, lim))
    luz = R.randint(0, 100)
    return pyout(["luz = %d" % luz, "if luz < 30:", "  print('acende o farol')", "elif luz < 70:", "  print('meia luz')", "else:", "  print('farol apagado')"],
                 ["acende o farol", "meia luz", "farol apagado", "erro"], "O programa compara a leitura do sensor de luz (%d) com os limites 30 e 70." % luz)


# ------------------------------------------------------------ IA e dados
def acuracia(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>previu spam</th><th>previu não spam</th></tr><tr><th>é spam</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>não é spam</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "Um modelo de IA classificou %d e-mails. Quantos ele acertou?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Acertos = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Qual é a acurácia do modelo (porcentagem de acertos, arredondada)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Acurácia = acertos ÷ total = %d ÷ %d ≈ %d%%." % (tp + tn, tot, p))


def vizinho(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["gato", "cachorro"]))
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
    return sq("Exemplos de treino: %s. Pelo método dos k vizinhos mais próximos, com <b>k = %d</b> e distância em linha reta, qual rótulo recebe o ponto (%d, %d)?" % (txt, k, x, y),
              a, ["gato" if a == "cachorro" else "cachorro", "empate", "nenhum"], "Os %d mais próximos são: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def simula(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["pop = %d" % p, "for ano in range(%d):" % n, "  pop = pop * %d" % r, "print(pop)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "A população é multiplicada por %d a cada ano, %d vezes: %d × %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["agua = %d" % s, "dia = 0", "while agua > %d:" % (s - d * n), "  agua = agua - %d" % d, "  dia = dia + 1", "print(dia)"], [n + 1, n - 1, s // d, d],
                     "A caixa perde %d por dia até chegar a %d: %d dias." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "A cada passo soma-se a velocidade e ela aumenta 1: %s." % " + ".join(str(v + i) for i in range(t)))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def ordem_superior(R):
    xs = R.sample(range(1, 20), 5)
    k = R.randrange(4)
    if k == 0:
        return pyout(["t = " + lst(xs), "print(list(map(lambda x: x * 3, t)))"], [lst([x + 3 for x in xs]), lst(xs), lst([x * 3 for x in xs[:3]]), str(sum(xs) * 3)],
                     "map aplica a função a cada elemento da lista.")
    if k == 1:
        return pyout(["t = " + lst(xs), "print(list(filter(lambda x: x % 2 == 1, t)))"], [lst([x for x in xs if x % 2 == 0]), lst(xs), lst([x * 2 for x in xs]), "[]"],
                     "filter mantém os elementos para os quais a função devolve True (aqui, os ímpares).")
    if k == 2:
        a = R.randint(2, 5)
        return pynum(["def aplica(f, x):", "  return f(f(x))", "def dobro(n):", "  return 2 * n", "print(aplica(dobro, %d))" % a], [2 * a, a + 4, a * a, 8 * a],
                     "A função aplica recebe outra função como argumento: dobro(dobro(%d)) = %d." % (a, 4 * a))
    return pyout(["t = " + lst(xs), "print(sorted(t, key=lambda x: -x))"], [lst(sorted(xs)), lst(xs), lst(xs[::-1]), lst(sorted(xs)[:3])],
                 "A função key decide a ordem: com −x a lista fica em ordem decrescente.")


def objetos(R):
    a, c = R.randint(10, 90), R.randint(1, 30)
    k = R.randrange(3)
    if k == 0:
        return pynum(["class Conta:", "  def __init__(self, saldo):", "    self.saldo = saldo", "  def deposita(self, x):", "    self.saldo = self.saldo + x",
                      "c = Conta(%d)" % a, "c.deposita(%d)" % c, "c.deposita(%d)" % c, "print(c.saldo)"], [a + c, a, c * 2, a + 3 * c], "O construtor põe o saldo em %d; cada depósito soma %d." % (a, c))
    if k == 1:
        return pynum(["class Ponto:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def move(self, dx):", "    self.x = self.x + dx",
                      "p = Ponto(%d, %d)" % (a, c), "q = Ponto(%d, %d)" % (c, a), "p.move(5)", "print(p.x + q.x)"], [a + c, a + 5, c + 5, a + c + 10], "Cada objeto tem seus próprios atributos: só p se move.")
    return pynum(["class Animal:", "  def patas(self):", "    return 4", "class Ave(Animal):", "  def patas(self):", "    return 2",
                  "a = Animal()", "v = Ave()", "print(a.patas() * %d + v.patas())" % (c % 5 + 1)], [4 * (c % 5 + 1) + 4, 2 * (c % 5 + 1) + 2, 6, 4 * (c % 5 + 1)],
                 "Ave herda de Animal mas redefine o método patas (sobrescrita).")


def merge(R):
    a = sorted(R.sample(range(1, 50), 4))
    c = sorted(R.sample([x for x in range(1, 50) if x not in a], 4))
    if R.random() < 0.5:
        return sq("Intercalam-se as listas ordenadas %s e %s. Qual é o resultado?" % (lst(a), lst(c)), lst(sorted(a + c)), [lst(a + c), lst(c + a), lst(sorted(a + c, reverse=True))],
                  "A intercalação compara o primeiro de cada lista e pega sempre o menor.")
    n = R.choice([8, 16, 32, 64, 1024])
    return nq("Quantos níveis de divisão o merge sort faz numa lista de <b>%s</b> elementos (até sobrarem listas de 1 elemento)?" % mil(n), int(math.log2(n)), [n // 2, n, int(math.log2(n)) + 1, n - 1], "",
              "Em cada nível divide-se ao meio: log₂(%d) = %d níveis." % (n, int(math.log2(n))))
