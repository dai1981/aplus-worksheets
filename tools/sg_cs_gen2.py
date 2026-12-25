# -*- coding: utf-8 -*-
"""Singapore SEC G3 Computing (K349, first examined 2027): the parts that the older 7155 units do not have.
Two's complement and extended ASCII (1.2), NAND / NOR / XOR and the Boolean laws (1.3), text, date and ranking functions (3.2),
dictionaries and text algorithms (2.3, 2.5), home networks, packets and addresses (4.1, 4.2), AI, nearest neighbour and online falsehoods (5.3, 5.4)."""
import contextlib
import io
import itertools
from cs_common import it, nq, sq, U
from cs_gen import sheet
from cs_gen4 import codeblock
import cs_gen5 as G5
import cs_gen2 as G2
from sg_cs_gen import NAMES, ITEMS, money


# ------------------------------------------------------------ 1.2 extended ASCII
def ascii_bits(R):
    k = R.randrange(3)
    up = R.random() < 0.5
    base, first = (65, "A") if up else (97, "a")
    i = R.randint(1, 25)
    c = chr(base + i)
    b = format(base + i, "08b")
    if k == 0:
        return sq("In 8-bit extended ASCII, “%s” is stored as %d. Which byte stores “%s”?" % (first, base, c), b,
                  [format(base + i + 1, "08b"), format(base + i - 1, "08b"), format(base + i + (32 if up else -32), "08b")],
                  "“%s” is %d letters after “%s”: %d + %d = %d, which is %s in binary." % (c, i, first, base, i, base + i, b))
    if k == 1:
        return sq("“%s” is %d in ASCII. Which character does the byte <b>%s</b> store?" % (first, base, b), "“%s”" % c,
                  ["“%s”" % chr(base + (i + 1) % 26), "“%s”" % chr(base + i - 1), "“%s”" % chr(base + i + (32 if up else -32))],
                  "%s is %d in denary, and %d − %d = %d places after “%s” is “%s”." % (b, base + i, base + i, base, i, first, c))
    return sq("“%s” is %d in ASCII. What is the hexadecimal code of “%s”?" % (first, base, c), "%X" % (base + i),
              ["%X" % (base + i + 1), "%X" % (base + i - 1), str(base + i)], "The denary code is %d + %d = %d, which is %X in hexadecimal." % (base, i, base + i, base + i))


ASCII_TF = (["Extended ASCII uses 8 bits for each character.", "8 bits can store 256 different characters.", "Capital and small letters have different codes.",
             "The digit character “7” has its own code, which is not 7.", "A space also has a character code."],
            [("Extended ASCII can store every Chinese character.", "256 codes are far too few; Unicode is needed for Chinese characters."),
             ("“A” and “a” have the same code.", "“A” is 65 and “a” is 97."),
             ("The character “7” is stored as 00000111.", "“7” has the code 55, which is 00110111."),
             ("Extended ASCII has 128 characters.", "Standard 7-bit ASCII has 128; the extended set has 256."),
             ("In two’s complement, 11111111 stands for 255.", "It stands for −1: −128 + 127.")])


def rng(R):
    n = R.choice([4, 5, 6, 7, 8, 9, 10])
    lo, hi = -2 ** (n - 1), 2 ** (n - 1) - 1
    f = lambda v: ("−" if v < 0 else "") + "{:,}".format(abs(v))
    k = R.randrange(3)
    if k == 0:
        return sq("Which whole numbers can be stored in %d-bit two’s complement?" % n, "%s to %s" % (f(lo), f(hi)), ["%s to %s" % (f(lo), f(hi + 1)), "%s to %s" % (f(lo + 1), f(hi)), "0 to %s" % f(2 ** n - 1)],
                  "The first bit is worth %s, and the other %d bits add up to at most %s." % (f(lo), n - 1, f(hi)))
    if k == 1:
        return sq("What is the smallest number of bits needed to store %s in two’s complement?" % f(lo), str(n), [str(n + 1), str(n - 1), str(n + 2)], "With %d bits the first place value is %s, so %s fits exactly. With %d bits the smallest number is only %s." % (n, f(lo), f(lo), n - 1, f(lo // 2)))
    return sq("What does the %d-bit two’s complement number <b>%s</b> stand for?" % (n, "1" * n), "−1", [f(2 ** n - 1), f(lo), "0"], "%s + %s = −1. A row of ones is always −1 in two’s complement." % (f(lo), f(hi)))


# ------------------------------------------------------------ 1.3 gates and laws
GATE = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b), "XOR": lambda a, b: a ^ b}
SAY = {"AND": "AND gives 1 only when both inputs are 1.", "OR": "OR gives 1 when at least one input is 1.", "NAND": "NAND is NOT AND: it gives 0 only when both inputs are 1.",
       "NOR": "NOR is NOT OR: it gives 1 only when both inputs are 0.", "XOR": "XOR gives 1 when the inputs are different."}


def tt(R):
    g = R.choice(sorted(GATE))
    q = "ABXY"
    p, r = R.choice([("A", "B"), ("X", "Y"), ("P", "R"), ("S", "T"), ("M", "N")])
    order = [(0, 0), (0, 1), (1, 0), (1, 1)]
    t = G5.tbl([p, r, "Q"], [[a, b, GATE[g](a, b)] for a, b in order])
    if R.random() < 0.5:
        return sq("%sWhich gate has this truth table for the inputs %s and %s?" % (t, p, r), g, R.sample([x for x in sorted(GATE) if x != g], 3), SAY[g])
    col = "".join(str(GATE[g](a, b)) for a, b in order)
    others = sorted({"".join(str(GATE[x](a, b)) for a, b in order) for x in GATE} - {col})
    return sq("The inputs %s and %s are written in the order 00, 01, 10, 11. Which column of outputs belongs to %s %s gate?" % (p, r, "a" if g[:3] in ("NAN", "NOR") and g != "XOR" else "an", g), ", ".join(col),
              [", ".join(x) for x in R.sample(others, 3)], SAY[g])


def expr3(R):
    g1, g2 = R.choice(sorted(GATE)), R.choice(sorted(GATE))
    n = R.random() < 0.4
    e = "(A %s B) %s %s" % (g1, g2, "(NOT C)" if n else "C")
    f = lambda a, b, c: GATE[g2](GATE[g1](a, b), 1 - c if n else c)
    ones = sum(f(*x) for x in itertools.product((0, 1), repeat=3))
    if R.random() < 0.5:
        return nq("Q = %s has a truth table with 8 rows. In how many rows is Q equal to 1?" % e, ones, [8 - ones, ones + 1, ones - 1 if ones else 7], "",
                  "Work out Q for all 8 combinations of A, B and C. %s %s Q is 1 in %d row%s." % (SAY[g1], "" if g1 == g2 else SAY[g2], ones, "" if ones == 1 else "s"))
    a, b, c = (R.randint(0, 1) for _ in range(3))
    m = GATE[g1](a, b)
    v = f(a, b, c)
    return sq("A = %d, B = %d and C = %d. What are the values of (A %s B) and of Q = %s?" % (a, b, c, g1, e), "%d and %d" % (m, v),
              ["%d and %d" % (m, 1 - v), "%d and %d" % (1 - m, v), "%d and %d" % (1 - m, 1 - v)],
              "%s With A = %d and B = %d that is %d. %sThen %s gives Q = %d." % (SAY[g1], a, b, m, "NOT C is %d. " % (1 - c) if n else "", g2, v))


LAWS = [("identity law", "{x} OR 0", "{x}"), ("identity law", "{x} AND 1", "{x}"), ("null law", "{x} AND 0", "0"), ("null law", "{x} OR 1", "1"),
        ("idempotent law", "{x} AND {x}", "{x}"), ("idempotent law", "{x} OR {x}", "{x}"), ("inverse law", "{x} AND (NOT {x})", "0"), ("inverse law", "{x} OR (NOT {x})", "1"),
        ("double negation", "NOT (NOT {x})", "{x}"), ("absorption law", "{x} OR ({x} AND {y})", "{x}"), ("absorption law", "{x} AND ({x} OR {y})", "{x}"),
        ("De Morgan’s theorem", "NOT ({x} AND {y})", "(NOT {x}) OR (NOT {y})"), ("De Morgan’s theorem", "NOT ({x} OR {y})", "(NOT {x}) AND (NOT {y})"),
        ("distributive law", "({x} AND {y}) OR ({x} AND {z})", "{x} AND ({y} OR {z})"), ("distributive law", "({x} OR {y}) AND ({x} OR {z})", "{x} OR ({y} AND {z})"),
        ("commutative law", "{x} AND {y}", "{y} AND {x}"), ("associative law", "({x} OR {y}) OR {z}", "{x} OR ({y} OR {z})")]


def law(R):
    x, y, z = R.choice([("A", "B", "C"), ("P", "Q", "R"), ("X", "Y", "Z"), ("D", "E", "F"), ("S", "T", "U")])
    nm, l, r = R.choice(LAWS[:15])
    l, r = (s.format(x=x, y=y, z=z) for s in (l, r))
    if R.random() < 0.3:
        return sq("%s = %s is an example of which rule?" % (l, r), nm, R.sample(sorted({n for n, _, _ in LAWS} - {nm}), 3), "%s = %s: this is the %s." % (l, r, nm))
    wr = [x, "0", "1", "NOT %s" % x]
    if "Morgan" in nm:
        op = "AND" if "AND" in l else "OR"
        wr = ["(NOT %s) %s (NOT %s)" % (x, op, y), "(NOT %s) %s %s" % (x, "OR" if op == "AND" else "AND", y), "%s %s %s" % (x, "OR" if op == "AND" else "AND", y)]
    elif "distributive" in nm:
        a, b = ("AND", "OR") if l.startswith("(%s AND" % x) else ("OR", "AND")
        wr = ["%s %s (%s %s %s)" % (x, b, y, a, z), "%s %s (%s %s %s)" % (x, a, y, a, z), "(%s %s %s) %s %s" % (x, b, y, a, z)]
    elif "absorption" in nm:
        wr = [y, "%s AND %s" % (x, y), "%s OR %s" % (x, y)]
    wr = [w for w in wr if w != r]
    return sq("Which is the simplest form of <b>%s</b>?" % l if "distributive" not in nm else "Which expression always has the same value as <b>%s</b>?" % l, r, wr[:3], "By the %s, %s = %s." % (nm, l, r))


GATES_TF = (["A NAND gate gives 0 only when both inputs are 1.", "A NOR gate gives 1 only when both inputs are 0.", "An XOR gate gives 0 when its inputs are the same.",
             "NOT (A AND B) equals (NOT A) OR (NOT B).", "A truth table with 3 inputs has 8 rows.", "A NAND gate with joined inputs works as a NOT gate."],
            [("NOT (A OR B) equals (NOT A) OR (NOT B).", "The operator changes too: it equals (NOT A) AND (NOT B)."), ("An XOR gate gives 1 when both inputs are 1.", "Then the inputs are the same, so XOR gives 0."),
             ("A OR 1 equals A.", "A OR 1 is always 1."), ("A truth table with 3 inputs has 6 rows.", "It has 2 × 2 × 2 = 8 rows."), ("A NAND gate is an OR gate with its inputs swapped.", "It is an AND gate followed by NOT."),
             ("A AND (NOT A) equals 1.", "A and NOT A are never both 1, so it is always 0.")])


# ------------------------------------------------------------ 3.2 text, date and ranking functions
STAFF = ["LIM-23-CCA", "TAN-19-LIB", "RAJ-31-LAB", "NUR-27-ART", "ONG-14-GYM", "SIT-42-MUS", "KOH-35-SCI", "DEV-28-MAT", "FOO-16-CCA", "ZUL-33-LAB"]


def sh_text(R):
    s = R.choice(STAFF)
    rows = [[s]] + [[x] for x in R.sample([x for x in STAFF if x != s], 2)]
    t = sheet(R, rows, ["Staff code"])
    k = R.randrange(6)
    if k == 0:
        n = R.choice([2, 3, 4])
        return sq("%sWhat does <b>=LEFT(A2, %d)</b> show?" % (t, n), s[:n], [s[:n + 1], s[-n:], s[1:n + 1]], "LEFT takes the first %d characters of %s: %s." % (n, s, s[:n]))
    if k == 1:
        n = R.choice([2, 3])
        return sq("%sWhat does <b>=RIGHT(A2, %d)</b> show?" % (t, n), s[-n:], [s[:n], s[-n - 1:], s[-n:-1] + "-" if n > 2 else s[-3:-1]], "RIGHT takes the last %d characters of %s: %s." % (n, s, s[-n:]))
    if k == 2:
        a, n = R.choice([(5, 2), (1, 3), (8, 2), (5, 1), (2, 2), (8, 3), (4, 3), (2, 3)])
        g = s[a - 1:a - 1 + n]
        return sq("%sWhat does <b>=MID(A2, %d, %d)</b> show?" % (t, a, n), g, [s[a:a + n], s[a - 1:a + n], s[a - 1:max(a, n)] if n > a else s[a - 2:a - 2 + n] if a > 1 else s[1:n + 2]],
                  "MID starts at character %d (the first character is number 1) and takes %d: %s." % (a, n, g))
    if k == 3:
        c = R.choice("-" + s[4] + s[7])
        p = s.index(c) + 1
        return nq("%sWhat does <b>=FIND(\"%s\", A2)</b> show?" % (t, c), p, [p - 1, p + 1, len(s)], "", "FIND gives the position of the first “%s”, counting from 1: %d." % (c, p))
    if k == 4:
        n = R.randint(1, 9)
        a = len(s) + n
        return nq("%sWhat does <b>=LEN(A2) + %d</b> show?" % (t, n), a, [a - 2, a - 1, n + 8 - 1 if n + 7 != a else a + 1], "", "%s has %d characters, because the hyphens count too. %d + %d = %d." % (s, len(s), len(s), n, a))
    h = R.choice(["Hall", "Gate", "Bus", "Team", "Row"])
    m = s[4:6]
    return sq("%sWhat does <b>=\"%s \" &amp; MID(A2, 5, 2)</b> show?" % (t, h), "%s %s" % (h, m), ["%s%s" % (h, m), "%s %s" % (m, h), "%s & %s" % (h, m)],
              "MID gives %s, and &amp; joins the texts. The space is inside the quotation marks, so the result is %s %s." % (m, h, m))


def sh_rank(R):
    n = 6
    v = R.sample(range(31, 99), n)
    nm = R.sample(NAMES, n)
    t = sheet(R, [[a, b] for a, b in zip(nm, v)], ["Name", "Points"])
    s = sorted(v)
    k = R.randrange(5)
    if k == 0:
        j = R.choice([2, 3])
        return nq("%sWhat does <b>=LARGE(B2:B7, %d)</b> show?" % (t, j), s[-j], [s[j - 1], s[-1], s[-j - 1]], "", "In order from the largest: %s. Number %d is %d." % (", ".join(map(str, s[::-1])), j, s[-j]))
    if k == 1:
        j = R.choice([2, 3])
        return nq("%sWhat does <b>=SMALL(B2:B7, %d)</b> show?" % (t, j), s[j - 1], [s[-j], s[0], s[j]], "", "In order from the smallest: %s. Number %d is %d." % (", ".join(map(str, s)), j, s[j - 1]))
    if k == 2:
        i = R.randrange(n)
        r = sorted(v, reverse=True).index(v[i]) + 1
        return nq("%sWhat does <b>=RANK.EQ(B%d, B2:B7)</b> show?" % (t, i + 2), r, [7 - r, i + 1 if i + 1 not in (r, 7 - r) else r + 1, r + 2 if r < 5 else r - 2], "", "Without a third argument RANK.EQ ranks from the largest. %d is number %d in %s." % (v[i], r, ", ".join(map(str, s[::-1]))))
    if k == 3:
        x = (s[2] + s[3]) / 2
        f = lambda z: ("%.1f" % z).rstrip("0").rstrip(".")
        return sq("%sWhat does <b>=MEDIAN(B2:B7)</b> show?" % t, f(x), [str(s[2]), str(s[3]), f((v[2] + v[3]) / 2) if (v[2] + v[3]) / 2 not in (x, s[2], s[3]) else str(s[-1])],
                  "There are 6 values, so take the mean of the middle two in order, %d and %d: %s." % (s[2], s[3], f(x)))
    lim = R.choice([50, 60, 70])
    y = [z for z in v if z >= lim]
    if len(y) < 2 or len(y) > 4:
        return None
    return nq("%sWhat does <b>=SUMIF(B2:B7, \"&gt;=%d\")</b> show?" % (t, lim), sum(y), [len(y), sum(v) - sum(y), sum(v)], "", "SUMIF adds only the values that are %d or more: %s = %d." % (lim, " + ".join(map(str, y)), sum(y)))


def sh_num(R):
    k = R.randrange(5)
    if k == 0:
        a, b = R.randint(41, 199), R.choice([5, 10, 25, 20])
        if a % b == 0:
            a += 1
        up, dn = -(-a // b) * b, a // b * b
        w = R.random() < 0.5
        return nq("What does <b>=%s.MATH(%d, %d)</b> show?" % ("CEILING" if w else "FLOOR", a, b), up if w else dn, [dn if w else up, a // b + (1 if w else 0), a], "",
                  "%s to a multiple of %d: %d." % ("CEILING.MATH rounds up" if w else "FLOOR.MATH rounds down", b, up if w else dn))
    if k == 1:
        a, b = R.randint(40, 300), R.randint(6, 45)
        if a % b == 0:
            a += 1
        r = R.randrange(2)
        u = R.choice(["students", "chairs", "books", "eggs", "stickers"])
        g = {"students": "buses", "chairs": "rows", "books": "boxes", "eggs": "trays", "stickers": "sheets"}[u]
        return nq("%d %s are put into full %s of %d. Which value does <b>=%s(%d, %d)</b> show?" % (a, u, g, b, "MOD" if r else "QUOTIENT", a, b), a % b if r else a // b,
                  [a // b if r else a % b, a // b + 1, b - a % b], "", "%d ÷ %d = %d remainder %d. QUOTIENT gives the whole number part, MOD the remainder." % (a, b, a // b, a % b))
    if k == 2:
        a, b = R.choice([(2, 5), (3, 4), (5, 3), (2, 8), (4, 3), (10, 3), (7, 2), (2, 6), (6, 3), (9, 2), (3, 3), (2, 7), (8, 2), (12, 2)])
        return nq("What does <b>=POWER(%d, %d)</b> show?" % (a, b), a ** b, [a * b, b ** a if b ** a != a ** b else a ** b + 1, a + b], "", "POWER(%d, %d) is %d to the power of %d: %d." % (a, b, a, b, a ** b))
    if k == 3:
        m, d1 = R.choice([("March", 31), ("June", 30), ("August", 31), ("April", 30), ("October", 31)]), R.randint(3, 20)
        mm = {"March": ("April", 3), "June": ("July", 6), "August": ("September", 8), "April": ("May", 4), "October": ("November", 10)}[m[0]]
        d2 = R.randint(2, 25)
        a = m[1] - d1 + d2
        return nq("B1 contains the date %d %s 2027 and B2 contains %d %s 2027. What does <b>=DAYS(B2, B1)</b> show?" % (d1, m[0], d2, mm[0]), a, [a + 1, a - 1, d2 + d1], "",
                  "From %d %s to the end of the month is %d days, and then %d more: %d. The end date is written first." % (d1, m[0], m[1] - d1, d2, a))
    codes = R.sample(["A12", "B07", "C31", "D22", "E05", "F18", "G40"], 5)
    pr = R.sample(range(3, 40), 5)
    t = sheet(R, [[c, p] for c, p in zip(codes, pr)], ["Code", "Stock"])
    i = R.randrange(5)
    if R.random() < 0.5:
        return nq("%sWhat does <b>=MATCH(\"%s\", A2:A6, 0)</b> show?" % (t, codes[i]), i + 1, [i + 2, pr[i], i if i else 6], "", "MATCH gives the position inside the range A2:A6, not the row number of the sheet: %d." % (i + 1))
    return nq("%sWhat does <b>=INDEX(B2:B6, MATCH(\"%s\", A2:A6, 0))</b> show?" % (t, codes[i]), pr[i], [i + 1, pr[(i + 1) % 5], pr[i - 1]], "", "MATCH finds %s at position %d, and INDEX takes the value at that position in B2:B6: %d." % (codes[i], i + 1, pr[i]))


FN = [("COUNT", "counts the cells in a range that contain numbers"), ("COUNTA", "counts the cells in a range that are not empty"), ("COUNTBLANK", "counts the empty cells in a range"),
      ("TODAY", "gives today’s date"), ("NOW", "gives the date and the time at this moment"), ("DAYS", "gives the number of days between two dates"),
      ("CONCAT", "joins several pieces of text into one"), ("LEN", "gives the number of characters in a text"), ("RAND", "gives a random decimal from 0 up to, but not including, 1"),
      ("RANDBETWEEN", "gives a random whole number between two limits, both included"), ("MODE.SNGL", "gives the value that appears most often"), ("AVERAGEIF", "gives the mean of only the cells that meet a condition"),
      ("SUMIF", "adds only the cells that meet a condition"), ("RANK.EQ", "gives the place of a value in a list"), ("INDEX", "gives the value at a certain position in a range"),
      ("MATCH", "gives the position at which a value is found in a range"), ("SEARCH", "finds the position of a text without caring about capital letters"), ("FIND", "finds the position of a text and treats capital and small letters as different")]


# ------------------------------------------------------------ 2.3 and 2.5 dictionaries and text algorithms
def _run(src):
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        exec("\n".join(src), {})
    return f.getvalue().strip()


def pyout(src, wrongs, e, q="What is printed?"):
    a = _run(src)
    ws = []
    for w in wrongs:
        w = str(w)
        if w != a and w not in ws:
            ws.append(w)
    if len(ws) < 3:
        return None
    return it("%s%s" % (codeblock([s.replace("    ", "\u00a0" * 4) for s in src]), q), a, ws[:3], e.format(a=a))


DCT = [("stock", ["pens", "rulers", "files", "glue", "clips"]), ("price", ["kopi", "teh", "milo", "toast", "eggs"]), ("score", ["Mei", "Ravi", "Siti", "Jun", "Devi"]), ("seats", ["red", "blue", "green", "gold", "pink"])]


def dic(R):
    nm, ks = R.choice(DCT)
    ks = R.sample(ks, 3)
    v = R.sample(range(2, 40), 3)
    head = "%s = {%s}" % (nm, ", ".join("\"%s\": %d" % p for p in zip(ks, v)))
    i = R.randrange(3)
    k = R.randrange(6)
    if k == 0:
        return pyout([head, "print(%s[\"%s\"])" % (nm, ks[i])], [v[i - 1], v[(i + 1) % 3], ks[i], i], "The key \"%s\" leads to its value, {a}." % ks[i])
    if k == 1:
        n = R.randint(2, 9)
        return pyout([head, "%s[\"%s\"] = %s[\"%s\"] + %d" % (nm, ks[i], nm, ks[i], n), "print(%s[\"%s\"])" % (nm, ks[i])], [v[i], n, v[i] - n, sum(v) + n], "The old value %d is read, %d is added and the result {a} is stored under the same key." % (v[i], n))
    if k == 2:
        new = R.random() < 0.5
        key = "new" if new else ks[i]
        return pyout([head, "%s[\"%s\"] = %d" % (nm, key, R.randint(41, 60)), "print(len(%s))" % nm], [3 if new else 4, 2, 6, sum(v)], "“%s” %s, so there are {a} pairs." % (key, "is a new key" if new else "is already a key and only its value changes"))
    if k == 3:
        x = R.choice(ks + ["paper", "tray"])
        return pyout([head, "print(\"%s\" in %s)" % (x, nm)], ["True", "False", x, "Error", 1], "in looks at the keys of the dictionary: {a}.")
    if k == 4:
        lim = R.randint(8, 25)
        return pyout([head, "t = 0", "for k in %s:" % nm, "    if %s[k] > %d:" % (nm, lim), "        t = t + %s[k]" % nm, "print(t)"], [sum(v), sum(1 for z in v if z > lim), sum(z for z in v if z <= lim), max(v), 0], "The loop goes through the keys and adds only values greater than %d: {a}." % lim)
    b = R.randint(0, 40)
    return pyout([head, "best = \"%s\"" % ks[0], "for k in %s:" % nm, "    if %s[k] %s %s[best]:" % (nm, "><"[b % 2], nm), "        best = k", "print(best)"], ks + ["best", max(v), min(v)], "best always holds the key with the %s value so far, so {a} is printed." % ("largest" if b % 2 == 0 else "smallest"))


WORDS = ["banana", "merlion", "computer", "satellite", "programming", "mississippi", "singapore", "algorithm", "noodles", "bookkeeper", "rambutan", "keyboard", "parallel", "hawker"]


def txtalg(R):
    w = R.choice(WORDS)
    k = R.randrange(5)
    c = R.choice(sorted(set(w)))
    if k == 0:
        return pyout(["word = \"%s\"" % w, "n = 0", "for ch in word:", "    if ch == \"%s\":" % c, "        n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0, w.count(c) + 2], "The loop counts how often “%s” appears in %s: {a}." % (c, w))
    if k == 1:
        return pyout(["word = \"%s\"" % w, "pos = -1", "for i in range(len(word)):", "    if word[i] == \"%s\" and pos == -1:" % c, "        pos = i", "print(pos)"], [w.index(c) + 1, w.rindex(c), len(w) - 1, -1, w.count(c)], "pos is set only once, at the first “%s”. Counting from 0 that is index {a}." % c)
    if k == 2:
        return pyout(["word = \"%s\"" % w, "out = \"\"", "for ch in word:", "    if ch != \"%s\":" % c, "        out = out + ch", "print(out)"], [w.replace(c, "", 1), c * w.count(c), w[::-1], w], "Every character except “%s” is added to out: {a}." % c)
    if k == 3:
        a = w[:6]
        return pyout(["word = \"%s\"" % a, "out = \"\"", "for ch in word:", "    out = ch + out", "print(out)"], [a, a[1:] + a[0], a[-1] + a[:-1], a[::-1][:-1]], "Each new character is put in front, so the word comes out reversed: {a}.")
    day, mth, yr = R.randint(10, 28), R.choice(["03", "05", "08", "11"]), R.choice(["2025", "2026", "2027"])
    s = "%d/%s/%s" % (day, mth, yr)
    return pyout(["text = \"%s\"" % s, "part = \"\"", "parts = []", "for ch in text + \"/\":", "    if ch == \"/\":", "        parts.append(part)", "        part = \"\"", "    else:", "        part = part + ch", "print(parts[%d])" % (day % 3)],
                 [day, mth, yr, s, "/"], "The text is cut at every “/”, giving the parts %d, %s and %s. Index %d is {a}." % (day, mth, yr, day % 3))


def scope(R):
    a, b, c = R.sample(range(2, 20), 3)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "def f():", "    x = %d" % b, "f()", "print(x)"], [b, a + b, "Error", 0], "The x inside f is a local variable. The global x is still {a}.")
    if k == 1:
        return pyout(["x = %d" % a, "def f():", "    global x", "    x = x + %d" % b, "f()", "f()", "print(x)"], [a, a + b, b, 2 * b], "global x means that f changes the variable outside, twice: {a}.")
    if k == 2:
        return pyout(["x = %d" % a, "def f(x):", "    x = x * 2", "    return x", "y = f(%d)" % b, "print(x + y)"], [2 * a + 2 * b, 2 * b, a + b, 4 * b], "The parameter x is local, so the outer x stays %d. f returns %d, and the sum is {a}." % (a, 2 * b))
    return pyout(["x = %d" % a, "def f(n):", "    return n + x", "x = %d" % c, "print(f(%d))" % b], [a + b, b, c, a + b + c], "f reads the global x at the moment it is called, and by then x is %d: {a}." % c)


DICT_TF = (["Each key in a dictionary can appear only once.", "Values in a dictionary are found by key, not by position.", "Assigning to a new key adds a pair to the dictionary.",
            "A key can be a string or an integer.", "A for loop over a dictionary goes through its keys.", "A local variable disappears when its function ends."],
           [("Two pairs in a dictionary can have the same key.", "Writing to the same key again replaces the old value."), ("d[0] always gives the first pair of a dictionary d.", "d[0] looks for a key 0."),
            ("Reading a key that is not in the dictionary gives 0.", "It causes a KeyError."), ("Two keys may not have the same value.", "Only keys must be different; values may repeat."),
            ("“x in d” searches the values of the dictionary d.", "It searches the keys."), ("A variable made inside a function can be used anywhere in the program.", "It is local to the function unless it is declared global.")])


# ------------------------------------------------------------ 4.1 and 4.2 home networks, packets and addresses
def packets(R):
    size, p = R.randint(12, 98) * 100, R.choice([500, 1000, 1500, 1200, 800])
    n = -(-size // p)
    k = R.randrange(3)
    if k == 0:
        return nq("A file of {:,} bytes is sent in packets that hold at most {:,} bytes of data each. How many packets are needed?".format(size, p), n, [n - 1, n + 1, size // 100], "",
                  "{:,} ÷ {:,} = {:.2f}, and a part of a packet still needs a packet of its own: {}.".format(size, p, size / p, n))
    h = R.choice([20, 24, 32, 40])
    n = R.randint(3, 30)
    if k == 1:
        return nq("A message is split into %d packets. Each packet has a header of %d bytes. How many bytes of headers are sent in all?" % (n, h), n * h, [n + h, (n - 1) * h, h], " bytes", "Every packet needs its own header: {} × {} = {:,} bytes.".format(n, h, n * h))
    seq = list(range(1, R.randint(6, 9)))
    m = R.choice(seq[1:-1])
    got = [x for x in seq if x != m]
    R.shuffle(got)
    return nq("A message was sent as packets numbered 1 to %d. The receiver gets packets %s. Which packet must be asked for again?" % (seq[-1], ", ".join(map(str, got))), m, [got[-1], seq[-1], got[0]] if len({got[-1], seq[-1], got[0]}) == 3 else [x for x in got[:3]], "",
              "Packets may arrive in any order. Number %d is the only one missing." % m)


def _ip(R):
    return ".".join(str(x) for x in (R.choice([192, 10, 172, 203]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)))


def _mac(R):
    return ":".join("%02X" % R.randrange(256) for _ in range(6))


def _v6(R):
    return ":".join("%x" % R.randrange(4096, 65536) for _ in range(8))


def addr(R):
    k = R.randrange(4)
    ip, mac, v6 = _ip(R), _mac(R), _v6(R)
    if k == 0:
        t = R.choice([("an IPv4 address", ip), ("a MAC address", mac), ("an IPv6 address", v6)])
        w = [x for x in (ip, mac, v6) if x != t[1]] + ["%d.%d.%d" % (R.randint(10, 255), R.randint(0, 255), R.randint(0, 255))]
        return sq("Which of these is written as %s?" % t[0], t[1], w, "IPv4: four numbers from 0 to 255 with dots. MAC: six pairs of hexadecimal digits. IPv6: eight groups of hexadecimal digits with colons.")
    if k == 1:
        bad = ip.split(".")
        i = R.randrange(4)
        bad[i] = str(R.randint(256, 399))
        bad = ".".join(bad)
        return sq("Which of these cannot be an IPv4 address?", bad, [ip, _ip(R), _ip(R)], "Each number is stored in 8 bits, so it can be 255 at most.")
    if k == 2:
        a, n = R.choice([("an IPv4 address", 32), ("a MAC address", 48), ("an IPv6 address", 128)])
        by = R.random() < 0.5
        return sq("How many %s long is %s such as %s?" % ("bytes" if by else "bits", a, {32: ip, 48: mac, 128: v6}[n]), str(n // 8 if by else n), [str(x // 8 if by else x) for x in (32, 48, 64, 128) if x != n][:3],
                  "IPv4 uses 32 bits (4 bytes), a MAC address 48 bits (6 bytes) and IPv6 128 bits (16 bytes).")
    x = R.choice(["laptop", "printer", "smart TV", "handphone", "tablet"])
    pl = R.choice(["the library", "a friend’s flat", "a hotel", "school", "a café"])
    w = R.random() < 0.5
    return sq("%s takes a %s from home and connects it at %s. What happens to its %s address?" % (R.choice(NAMES), x, pl, "MAC" if w else "IP"),
              "It stays the same" if w else "It gets one from the new network", ["It gets one from the new network" if w else "It stays the same", "It is deleted for ever", "It becomes the address of the website"],
              "The MAC address belongs to the network interface controller. The IP address is given by the network the device joins.")


NETDEV = [("a modem", "converts signals so that a home network can use the line of the internet provider"), ("a router", "passes packets between the home network and the internet"),
          ("a switch", "connects wired devices in one network and sends data only to the right one"), ("a wireless access point", "lets devices join the network by Wi-Fi"),
          ("a network interface controller", "is the part of a device that connects it to a network and holds its MAC address"),
          ("a protocol", "is a set of rules for how devices communicate"), ("a packet", "is a small unit of data with a header, sent over a network"),
          ("an echo check", "sends the received data back so that the sender can compare it"), ("an automatic repeat request", "makes the sender send data again after an error or when no reply comes in time"),
          ("a checksum", "is a number worked out from the data and sent with it to find errors")]
NET_G = {"part of a packet’s header": ["the address of the sender", "the address of the receiver", "the number of the packet", "the total number of packets"],
         "typical of a wired connection": ["a cable to every device", "a stable speed", "hard to tap without touching the line", "less freedom to move about"],
         "typical of a wireless connection": ["radio waves", "walls that weaken the signal", "a signal strangers nearby can receive", "easy to add visitors’ handphones"]}
NET_TF = (["A home network is a LAN and the internet is a WAN.", "Packets of one message can take different routes.", "The packet number lets the receiver put the data in order.",
           "Many home devices combine a modem, a router, a switch and an access point in one box.", "IPv6 was introduced because IPv4 addresses are running out.", "In a mesh Wi-Fi system the access points pass data to one another."],
          [("Packets always arrive in the order in which they were sent.", "They can take different routes and arrive in any order."), ("A MAC address changes whenever a device joins another network.", "The IP address changes; the MAC address belongs to the hardware."),
           ("Without a modem or router no two devices at home can exchange data.", "A LAN also works without the internet."), ("An echo check corrects errors by itself.", "It only shows that the data came back different; it must be sent again."),
           ("A switch connects the home to the internet provider.", "That is the job of the modem and the router."), ("Wi-Fi and the internet are the same thing.", "Wi-Fi is only a wireless way to join a local network.")])


# ------------------------------------------------------------ 5.3 and 5.4 AI and online falsehoods
FEAT = [(("rambutan", "longan"), ("mass (g)", "width (mm)"), (30, 40), (10, 24)), (("cat", "rabbit"), ("mass (kg)", "ear length (cm)"), (4, 6), (2, 9)),
        (("train ride", "bus ride"), ("distance (km)", "stops"), (18, 9), (5, 12)), (("squash ball", "table tennis ball"), ("mass (g)", "width (mm)"), (24, 40), (4, 41)),
        (("ripe", "unripe"), ("softness", "sweetness"), (8, 9), (3, 2)), (("action game", "puzzle game"), ("speed", "thinking"), (9, 3), (2, 8))]
TRI = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (4, 3, 5), (8, 6, 10), (12, 5, 13), (15, 8, 17), (12, 9, 15), (7, 24, 25), (20, 15, 25)]


def euclid(R):
    x, y, d = R.choice(TRI)
    a, b = R.randint(1, 20), R.randint(1, 20)
    return nq("Two items have the features (%d, %d) and (%d, %d). What is the Euclidean distance between them?" % (a, b, a + x, b + y), d, [x + y, d * d, abs(x - y) if abs(x - y) not in (0, d) else d + 1], "",
              "√(%d² + %d²) = √%d = %d." % (x, y, d * d, d))


def nearest(R):
    (c1, c2), f, p1, p2 = R.choice(FEAT)
    pts = []
    for c, p in ((c1, p1), (c1, p1), (c2, p2), (c2, p2)):
        pts.append((max(0, p[0] + R.randint(-3, 3)), max(0, p[1] + R.randint(-3, 3)), c))
    R.shuffle(pts)
    n = (R.randint(min(p1[0], p2[0]), max(p1[0], p2[0])), R.randint(min(p1[1], p2[1]), max(p1[1], p2[1])))
    ds = [(p[0] - n[0]) ** 2 + (p[1] - n[1]) ** 2 for p in pts]
    m = min(ds)
    if ds.count(m) > 1 or sorted(ds)[1] - m < 3 or m == 0:
        return None
    i = ds.index(m)
    t = G5.tbl(["Item", f[0], f[1], "Label"], [["PQRS"[j], p[0], p[1], p[2]] for j, p in enumerate(pts)])
    w = ", ".join("%s: %d" % ("PQRS"[j], d) for j, d in enumerate(ds))
    if R.random() < 0.5:
        return sq("%sA new item has the features (%d, %d). Which item in the table is its nearest neighbour?" % (t, n[0], n[1]), "PQRS"[i], [c for c in "PQRS" if c != "PQRS"[i]], "Squared distances: %s. The smallest belongs to %s." % (w, "PQRS"[i]))
    return sq("%sA new item has the features (%d, %d). Which label does the nearest neighbour method give it, and because of which item?" % (t, n[0], n[1]), "%s, because of %s" % (pts[i][2], "PQRS"[i]),
              ["%s, because of %s" % (pts[j][2], "PQRS"[j]) for j in range(4) if j != i], "Squared distances: %s. %s is closest, so its label is copied." % (w, "PQRS"[i]))


AI_TERMS = [("artificial intelligence", "computers doing tasks that seem to need human intelligence"), ("machine learning", "a computer finding patterns in data instead of following rules written for each case"),
            ("training data", "the examples from which a model learns"), ("a label", "the correct class that is given with an example"), ("a feature", "a measured property used to compare items, such as mass or length"),
            ("classification", "deciding to which group an item belongs"), ("the nearest neighbour method", "giving a new item the label of the most similar known item"),
            ("bias", "unfair results for some groups, caused by one-sided data"), ("face recognition", "comparing a face with stored faces to find out who it is"), ("spam filtering", "sorting unwanted emails from the others")]
POFMA = [("a correction direction", "requires a notice to be put up saying that a statement is false, with a link to the facts"), ("a stop communication direction", "requires a false statement to be taken down or no longer spread"),
         ("a disabling direction", "requires an internet platform to block access to a false statement for users in Singapore"), ("engagement", "is measured by likes, comments, shares and viewing time"),
         ("a recommendation algorithm", "chooses which posts a user is shown next"), ("an echo chamber", "is a feed in which people see mostly opinions like their own"), ("fact-checking", "means comparing a claim with reliable sources before sharing it")]
AI_G = {"a use of AI that recognises patterns": ["unlocking a handphone with a face", "turning speech into text", "finding cats in a photo album", "moving junk email to the spam folder"],
        "a task for a simple fixed rule": ["switching on a lamp at 7 pm every day", "adding 9% GST to a price", "opening a gate when a button is pressed", "sounding a bell at the end of a lesson"],
        "a risk of using AI": ["unfair results for people missing from the data", "decisions that nobody can explain", "fake videos of real people", "private data used without consent"]}
AI_TF = (["A model trained on one-sided data can give unfair results.", "In the nearest neighbour method the smallest distance decides.", "POFMA is about false statements of fact, not about opinions.",
          "Posts that make people angry often get a lot of engagement.", "A machine-learning model can be wrong even when it seems certain.", "A correction direction can leave the original post online next to the facts."],
         [("Machine learning means that a programmer writes a rule for every case.", "The model finds patterns in examples."), ("The most shared post is the most accurate one.", "Sharing shows interest, not truth."),
          ("POFMA forbids every criticism of the government.", "It deals with false statements of fact; opinions and criticism are not covered."), ("An AI system is always neutral because it is a machine.", "It learns from data chosen by people, including their mistakes."),
          ("The nearest neighbour method uses the item that is furthest away.", "It uses the most similar item, the one with the smallest distance."), ("If a video shows a person speaking, it must be real.", "Videos can be generated or changed by AI.")])


# ------------------------------------------------------------ units
def _u(slug, dom, title, short, what, kb, ks, think, ex, mist, faq, sets):
    return U(slug, dom, title, short, what, kb, ks, think, ex, mist, faq, sets)


UNITS = {
    "twos-complement-and-extended-ascii": lambda: _u(
        "twos-complement-and-extended-ascii", "1.2", "Two’s complement and extended ASCII", "Two’s complement and ASCII",
        "negative numbers in two’s complement, their range, and characters in 8-bit extended ASCII", "In two’s complement the first bit is worth −128",
        "To make a number negative, flip all the bits and add 1. In extended ASCII one byte stores one character, such as 65 for A.",
        "<p>With 8 bits, <b>two’s complement</b> can store whole numbers from −128 to 127. The place values are −128, 64, 32, 16, 8, 4, 2 and 1, so a number that starts with 1 is negative. "
        "To find the code of a negative number, write the positive number, <b>flip every bit</b> and <b>add 1</b>. <b>Extended ASCII</b> uses 8 bits for each character, which gives 256 codes. "
        "Letters are in alphabetical order: A is 65 and a is 97.</p>",
        [("What is −20 in 8-bit two’s complement?", ["20 is 00010100.", "Flip every bit: 11101011.", "Add 1: 11101100."], "11101100"), ("“A” is 65. Which character has the code 01000100?", ["01000100 is 68.", "68 is 3 more than 65."], "“D”")],
        ["Flipping the bits and forgetting to add 1.", "Reading 11101100 as 236 although the question says two’s complement."],
        [("Why is there one more negative number than positive ones?", "Because 0 needs a code too and starts with a 0 bit, like the positive numbers: −128 to −1 are 128 codes, 0 to 127 are the other 128."),
         ("Why does the digit “5” not have the code 5?", "Codes 0 to 31 were kept for control characters. The digits follow later: “0” is 48 and “5” is 53.")],
        lambda K, L: [("From two’s complement to denary", [(K.F(G5.twos_to_den), 20)]), ("From denary to two’s complement", [(K.F(G5.den_to_twos), 20)]), ("Subtraction and range", [(K.F(G5.twos_sub), 14), (K.F(rng), 6)]),
                      ("Extended ASCII", [(K.F(ascii_bits), 15), (K.TF(*ASCII_TF, topic="character codes and two’s complement"), 5)]), ("Mixed practice", [(K.F(G5.twos_to_den), 6), (K.F(G5.den_to_twos), 6), (K.F(ascii_bits), 8)])]),
    "nand-nor-xor-and-boolean-laws": lambda: _u(
        "nand-nor-xor-and-boolean-laws", "1.3", "NAND, NOR, XOR and the Boolean laws", "NAND, NOR, XOR and laws",
        "the NAND, NOR and XOR gates, truth tables with 3 inputs, and the Boolean laws including De Morgan’s theorem", "NAND = NOT AND, NOR = NOT OR, XOR = different",
        "De Morgan: break the bar and change the sign. NOT (A AND B) = (NOT A) OR (NOT B).",
        "<p><b>NAND</b> is AND followed by NOT, <b>NOR</b> is OR followed by NOT, and <b>XOR</b> gives 1 when its two inputs are different. A truth table for 3 inputs has 2 × 2 × 2 = 8 rows. "
        "The <b>Boolean laws</b> let you replace an expression with a shorter one that always has the same value, for example A OR (A AND B) = A. <b>De Morgan’s theorem</b>: NOT (A AND B) = (NOT A) OR (NOT B), and NOT (A OR B) = (NOT A) AND (NOT B).</p>",
        [("A = 1, B = 1, C = 0. What is (A NAND B) OR C?", ["A NAND B = NOT (1 AND 1) = 0.", "0 OR 0 = 0."], "0"), ("Simplify A AND (A OR B).", ["If A is 0, the result is 0.", "If A is 1, the bracket is 1 and the result is 1."], "A")],
        ["Writing NOT (A OR B) as (NOT A) OR (NOT B).", "Giving XOR the output 1 when both inputs are 1."],
        [("Why are NAND and NOR called universal gates?", "Every other gate can be built from NAND gates alone, or from NOR gates alone, so a chip can be made from one kind of gate."),
         ("How can I check a simplified expression?", "Write the truth tables of both expressions. If the output columns agree in every row, they are equal.")],
        lambda K, L: [("Recognising gates", [(K.F(tt), 20)]), ("Expressions with 3 inputs", [(K.F(expr3), 20)]), ("The Boolean laws", [(K.F(law), 20)]), ("True or false?", [(K.TF(*GATES_TF, topic="logic gates"), 12), (K.F(tt), 8)]),
                      ("Mixed practice", [(K.F(expr3), 8), (K.F(law), 8), (K.F(tt), 4)])]),
    "text-date-and-ranking-functions": lambda: _u(
        "text-date-and-ranking-functions", "3.2", "Text, date and ranking functions", "Text, date and ranking",
        "LEFT, RIGHT, MID, LEN, FIND, DAYS, LARGE, SMALL, RANK.EQ, MEDIAN, SUMIF, CEILING.MATH, INDEX and MATCH", "Text positions in a spreadsheet start at 1",
        "LEFT, RIGHT and MID cut text; LARGE, SMALL and RANK.EQ put numbers in order; INDEX with MATCH finds a value in any column.",
        "<p><b>LEFT</b>, <b>RIGHT</b> and <b>MID</b> take characters from a text, <b>LEN</b> counts them and <b>FIND</b> gives the position of a character, starting at 1. <b>&amp;</b> or CONCAT joins texts. "
        "<b>LARGE</b>(range, 2) is the second largest value and <b>RANK.EQ</b> the place of a value. <b>DAYS</b>(end, start) counts days. <b>CEILING.MATH</b> rounds up and <b>FLOOR.MATH</b> down to a multiple. "
        "<b>MATCH</b> finds the position of a value, and <b>INDEX</b> gives the value at a position.</p>",
        [("A2 contains LIM-23-CCA. What does =MID(A2, 5, 2) show?", ["Character 5 is the 2.", "Take 2 characters."], "23"), ("What does =CEILING.MATH(83, 20) show?", ["Multiples of 20: 60, 80, 100.", "Round up."], "100")],
        ["Counting text positions from 0, as in Python.", "Writing the start date first in DAYS.", "Thinking MATCH gives the row number of the sheet."],
        [("What is the difference between FIND and SEARCH?", "FIND treats capital and small letters as different, SEARCH does not."), ("Why use INDEX and MATCH instead of VLOOKUP?", "VLOOKUP can only return a value to the right of the search column; INDEX with MATCH can return one from any column.")],
        lambda K, L: [("Cutting and joining text", [(K.F(sh_text), 20)]), ("Largest, smallest and rank", [(K.F(sh_rank), 20)]), ("Rounding, dates and INDEX with MATCH", [(K.F(sh_num), 20)]),
                      ("Which function?", [(K.P(FN, "What does the function {k} do?", "Which function {v}?"), 20)]), ("Mixed practice", [(K.F(sh_text), 7), (K.F(sh_rank), 7), (K.F(sh_num), 6)])]),
    "dictionaries-and-text-algorithms": lambda: _u(
        "dictionaries-and-text-algorithms", "2.5", "Dictionaries, scope and text algorithms", "Dictionaries and text",
        "Python dictionaries, local and global variables, and algorithms that search, filter and split text without built-in methods", "A dictionary finds a value by its key",
        "stock[\"pens\"] reads a value and stock[\"pens\"] = 5 stores one. A loop with a result variable can count, find, filter and split text.",
        "<p>A <b>dictionary</b> stores pairs of a <b>key</b> and a <b>value</b>: {\"pens\": 12, \"files\": 4}. Each key appears only once. A for loop goes through the keys. "
        "Variables made inside a function are <b>local</b>; with the keyword <b>global</b> a function can change a variable outside. "
        "Many text algorithms have the same shape: start with an empty result, look at each character, decide, and add to the result.</p>",
        [("d = {\"a\": 3, \"b\": 5}; d[\"a\"] = d[\"a\"] + d[\"b\"]. What is d[\"a\"]?", ["The old value is 3 and d[\"b\"] is 5.", "3 + 5."], "8"), ("What does the loop “out = ch + out” do with “cat”?", ["c, then ac, then tac.", "Each new letter goes in front."], "It reverses it: “tac”")],
        ["Looking for a value by position, as in a list.", "Forgetting the last part when splitting text, because no separator follows it."],
        [("When is a dictionary better than a list?", "When you look things up by name, such as a price by product. In a list you would have to search from the start."), ("Why write a search loop if Python has methods for it?", "The syllabus asks you to design such algorithms yourself, and the same pattern works for conditions that no method covers.")],
        lambda K, L: [("Reading and changing a dictionary", [(K.F(dic), 20)]), ("Text algorithms", [(K.F(txtalg), 20)]), ("Local and global variables", [(K.F(scope), 20)]), ("True or false?", [(K.TF(*DICT_TF, topic="dictionaries and variables"), 12), (K.F(dic), 8)]),
                      ("Mixed practice", [(K.F(dic), 7), (K.F(txtalg), 8), (K.F(scope), 5)])]),
    "home-networks-packets-and-addresses": lambda: _u(
        "home-networks-packets-and-addresses", "4.2", "Home networks, packets and addresses", "Home networks",
        "modems, routers, switches and access points, packets, protocols, and MAC, IPv4 and IPv6 addresses", "Modem, router, switch, access point: four jobs",
        "Data travels in numbered packets. A MAC address belongs to the hardware; an IP address is given by the network.",
        "<p>A home network is a <b>LAN</b>; the internet is a <b>WAN</b>. The <b>modem</b> connects to the line of the provider, the <b>router</b> passes packets between the two networks, the <b>switch</b> joins wired devices and the <b>wireless access point</b> offers Wi-Fi. "
        "Data is cut into <b>packets</b>, each with a header that holds addresses and a number. An <b>IPv4</b> address has 32 bits (four numbers from 0 to 255), an <b>IPv6</b> address 128 bits, and a <b>MAC</b> address 48 bits.</p>",
        [("A file of 3,200 bytes is sent in packets of 1,000 bytes. How many are needed?", ["3 packets hold 3,000 bytes.", "The other 200 bytes need one more."], "4"), ("Can 192.168.300.1 be an IPv4 address?", ["Each number has 8 bits.", "The largest is 255, but 300 is larger."], "No")],
        ["Thinking that Wi-Fi and the internet are the same thing.", "Thinking that packets must arrive in order."],
        [("Why do I see only one box at home?", "Most homes have one box that is router, switch and access point in one; the modem may be inside it or in a separate box."), ("Why does a device need two addresses?", "The MAC address identifies the hardware inside the local network; the IP address says where it is reached at the moment, across networks.")],
        lambda K, L: [("Who does what?", [(K.P(NETDEV, "Which description fits {k}?", "Which of these {v}?"), 20)]), ("Packets", [(K.F(packets), 20)]), ("MAC, IPv4 and IPv6", [(K.F(addr), 20)]),
                      ("Wired, wireless and headers", [(K.G(NET_G, "Which is {g}?", "Which is NOT {g}?"), 10), (K.TF(*NET_TF, topic="home networks"), 10)]), ("Mixed practice", [(K.F(packets), 7), (K.F(addr), 8), (K.P(NETDEV, "Which description fits {k}?", "Which of these {v}?"), 5)])]),
    "artificial-intelligence-and-online-falsehoods": lambda: _u(
        "artificial-intelligence-and-online-falsehoods", "5.4", "Artificial intelligence and online falsehoods", "AI and falsehoods",
        "machine learning, the nearest neighbour method, biased data, engagement-based feeds and POFMA", "Nearest neighbour: copy the label of the closest item",
        "Distance = √((x₂ − x₁)² + (y₂ − y₁)²). A model is only as fair as the examples it learned from.",
        "<p><b>Machine learning</b> finds patterns in examples instead of following a rule written for every case. The <b>nearest neighbour</b> method compares a new item with labelled items by their <b>features</b> and copies the label of the one with the smallest <b>Euclidean distance</b>. "
        "If the examples are one-sided, the results are <b>biased</b>. Social media feeds are often sorted by <b>engagement</b>, which can spread falsehoods. In Singapore the <b>Protection from Online Falsehoods and Manipulation Act (POFMA)</b> allows directions to correct or stop false statements of fact.</p>",
        [("How far is (2, 3) from (5, 7)?", ["Differences: 3 and 4.", "√(3² + 4²) = √25."], "5"), ("The nearest known fruit to a new fruit is labelled longan. How is the new fruit classified?", ["The nearest neighbour decides.", "Its label is copied."], "As a longan")],
        ["Adding the differences instead of squaring them.", "Thinking that a popular post must be true."],
        [("Can I compare squared distances?", "Yes. The order stays the same, so you only need the square root when the distance itself is asked for."), ("Does POFMA cover opinions?", "No. It covers false statements of fact. Opinions, criticism, satire and parody are not its target.")],
        lambda K, L: [("Euclidean distance", [(K.F(euclid), 20)]), ("Nearest neighbour", [(K.F(nearest), 20)]), ("AI words and risks", [(K.P(AI_TERMS, "What is {k}?", "Which term means “{v}”?"), 12), (K.G(AI_G, "Which is {g}?", "Which is NOT {g}?"), 8)]),
                      ("Feeds, falsehoods and POFMA", [(K.P(POFMA, "Which description fits {k}?", "Which of these {v}?"), 11), (K.TF(*AI_TF, topic="AI and online falsehoods"), 9)]), ("Mixed practice", [(K.F(euclid), 7), (K.F(nearest), 9), (K.P(AI_TERMS, "What is {k}?", "Which term means “{v}”?"), 4)])]),
}
