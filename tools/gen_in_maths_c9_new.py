# -*- coding: utf-8 -*-
"""
India Class 9 Maths: the chapters that are new in 2026-27 (CBSE Class IX Mathematics syllabus 2026-27, NCERT Ganita Manjari)
  introduction-to-linear-polynomials  exploring-algebraic-identities  area-and-perimeter  introduction-to-probability
  sequences-and-progressions  propositions-and-their-converses  understanding-data  the-world-of-algorithms
  python3 tools/gen_in_maths_c9_new.py [slug ...]
Every question is our own. Wrong answers come from real mistakes (rate and start swapped, 2ab forgotten, n in place of n - 1,
diameter used as radius, a converse taken as true, a plain mean in place of a weighted one, a loop run once too often).
"""
import math
import random
import sys
from fractions import Fraction as F
from in_common import num, S, make, lesson, mix, T, Q, QN, table, svg_wrap, text, line, People, comma, GREEN, FILL, INK, GRAY, BLUE, RED

R = random.Random(909100)
P = People(R)
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def fr(v):
    v = F(v)
    if v.denominator == 1: return num(int(v))
    s = "−" if v < 0 else ""
    return s + "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s</span></span>" % (num(abs(v.numerator)), num(v.denominator))


def lin(a, b, x="x"):
    """ax + b as text"""
    t = {1: x, -1: "−" + x}.get(a, ("−%d%s" % (-a, x)) if a < 0 else "%d%s" % (a, x))
    return t + (" + %d" % b if b > 0 else " − %d" % -b if b < 0 else "")


def pl(n, w): return "%d %s%s" % (n, w, "" if n == 1 else "s")


def quad(a, b, c, x="x"):
    t = "" if a == 1 else "−" if a == -1 else num(a)
    t += x + "²"
    if b: t += (" + " if b > 0 else " − ") + ("" if abs(b) == 1 else num(abs(b))) + x
    if c: t += (" + " if c > 0 else " − ") + num(abs(c))
    return t


def rup(n): return "₹" + comma(n)


def q4(q, ans, wr, e):
    ws = []
    for w in wr:
        if w != ans and w not in ws: ws.append(w)
    if len(ws) < 3: return None
    return T(q, ans, ws, e)


# ------------------------------------------------------------------ linear polynomials
GROW = [("A taxi charges %s to start and %s for each kilometre.", "distance x km", "fare", (40, 90), (12, 25)), ("A hall can be booked for a fixed %s plus %s for each guest.", "x guests", "cost", (500, 3000), (40, 250)),
        ("A mobile plan has a fixed fee of %s and costs %s for each extra GB.", "x extra GB", "bill", (149, 399), (10, 40)), ("A cook charges %s to come and %s for each plate served.", "x plates", "bill", (300, 1500), (60, 180)),
        ("A cycle shop asks a deposit of %s and then %s for each hour.", "x hours", "payment", (100, 500), (20, 60)), ("A printer charges %s to set the page and %s for each copy.", "x copies", "bill", (50, 400), (2, 9)),
        ("A library card costs %s and each book borrowed costs %s.", "x books", "cost", (50, 300), (5, 20)), ("A tailor charges %s for the design and %s for each uniform.", "x uniforms", "bill", (200, 900), (250, 600))]
DECAY = [("A tank holds %d litres and loses %d litres every minute.", "x minutes", "litres left", (300, 2000), (5, 40)), ("A candle is %d mm tall and burns down %d mm every hour.", "x hours", "height in mm", (120, 300), (8, 25)),
         ("A stack has %d sheets and a class uses %d sheets a day.", "x days", "sheets left", (400, 2000), (12, 60)), ("A phone battery shows %d per cent and drops %d per cent every hour.", "x hours", "per cent left", (70, 100), (3, 9)),
         ("A godown has %d sacks of rice and sends out %d sacks a day.", "x days", "sacks left", (300, 1500), (10, 45))]


def lp_name(r):
    k = r.randint(0, 3); a, b, c = r.choice([2, 3, 4, 5, 7, 9, -2, -3, -6]), r.randint(1, 12), r.randint(1, 15)
    if k == 0:
        d = r.randint(1, 5); names = {0: "constant", 1: "linear", 2: "quadratic", 3: "cubic"}
        ps = {1: lin(a, b), 2: quad(r.randint(1, 5), a, b), 3: "%dx³ + %dx" % (b + 1, c), 0: num(b)}
        d = r.randint(0, 3)
        return q4("What kind of polynomial is %s?" % ps[d], names[d], [names[i] for i in range(4) if i != d], "Its highest power of x is %d, so it is <b>%s</b>." % (d, names[d]))
    if k == 1:
        return QN("What is the coefficient of x in %s?" % quad(c, a, b), a, [c, b, -a, 2], "The x term is %s, so the coefficient is <b>%s</b>." % (lin(a, 0), num(a)))
    if k == 2:
        good = lin(a, b); bad = [quad(1, a, b), "%d/x + %d" % (abs(a), b), "%dx³" % b, "√x + %d" % b, "%d + x²" % c]; r.shuffle(bad)
        return q4("Which of these is a linear polynomial?", good, bad[:3], "A linear polynomial has 1 as its highest power of x, and x is never under a root or in a denominator: <b>%s</b>." % good)
    m, n = r.randint(2, 9), r.randint(2, 9)
    return QN("What is the degree of the polynomial %s?" % " + ".join(r.sample(["%dx<sup>%d</sup>" % (b + 1, m), "%dx" % (c + 1) if m <= 2 else "%dx<sup>%d</sup>" % (c + 1, m - 1), str(n)], 3)), m, [m + (m - 1 if m > 2 else 1), b + 1, n, m - 1], "The degree is the highest power of x: <b>%d</b>." % m)


def lp_value(r):
    a, b, x = r.choice([-1, 1]) * r.randint(2, 12), r.choice([-1, 1]) * r.randint(1, 20), r.randint(-6, 9)
    if x == 0: return None
    v = a * x + b
    if r.random() < 0.6:
        return QN("If p(x) = %s, find p(%s)." % (lin(a, b), num(x)), v, [a * x - b, a + x + b, -a * x + b, a * (x + b)], "p(%s) = %s × %s %s %d = %s %s %d = <b>%s</b>." % (num(x), num(a), num(x) if x > 0 else "(%s)" % num(x), "+" if b > 0 else "−", abs(b), num(a * x), "+" if b > 0 else "−", abs(b), num(v)))
    return QN("For which x does p(x) = %s have the value %s?" % (lin(a, b), num(v)), x, [-x, v, F(v + b, a), v - b], "%s = %s gives %s = %s, so x = <b>%s</b>." % (lin(a, b), num(v), lin(a, 0), num(v - b), num(x)))


def lp_model(r):
    if r.random() < 0.6:
        t, xs, y, s, k = r.choice(GROW); b = r.randrange(s[0], s[1] + 1, 10 if s[0] >= 50 else 5); a = r.randint(*k)
        kind = r.randint(0, 2); st = t % (rup(b), rup(a)); name = "y"
        if kind == 0: return q4("%s Which rule gives the %s y in rupees for %s?" % (st, y, xs), "y = %dx + %s" % (a, comma(b)), ["y = %sx + %d" % (comma(b), a), "y = %sx" % comma(a + b), "y = %dx − %s" % (a, comma(b))], "The start %s is added once and %s is paid x times: <b>y = %dx + %s</b>." % (rup(b), rup(a), a, comma(b)))
        x = r.randint(3, 20); v = a * x + b
        if kind == 1: return QN("%s What is the %s for %s?" % (st, y, xs.replace("x", str(x))), v, [(a + b) * x, a * x, b * x + a, a + b + x], "%d × %d + %s = %s + %s = <b>%s</b>." % (a, x, comma(b), comma(a * x), comma(b), rup(v)), fmt=lambda z: rup(int(z)))
        return QN("%s The %s came to %s. What was x (%s)?" % (st, y, rup(v), xs), x, [v // a, (v + b) // a, x + b // a if b >= a else x + 3, v // (a + b)], "%s − %s = %s, and %s ÷ %d = <b>%d</b>." % (comma(v), comma(b), comma(v - b), comma(v - b), a, x))
    t, xs, y, s, k = r.choice(DECAY); b = r.randrange(s[0], s[1] + 1, 10); a = r.randint(*k); st = t % (b, a); kind = r.randint(0, 2)
    if kind == 0: return q4("%s Which rule gives the %s y after %s?" % (st, y, xs), "y = %d − %dx" % (b, a), ["y = %d + %dx" % (b, a), "y = %dx − %d" % (a, b), "y = %dx" % (b - a)], "It starts at %d and falls by %d each time: <b>y = %d − %dx</b>, a linear decay." % (b, a, b, a))
    x = r.randint(2, max(2, min(9, b // a - 1))); v = b - a * x
    if kind == 1: return QN("%s What is the number for the %s after %s?" % (st, y, xs.replace("x", str(x))), v, [b + a * x, (b - a) * x, b - a, a * x], "%d − %d × %d = %d − %d = <b>%d</b>." % (b, a, x, b, a * x, v))
    return QN("%s After how many of these steps (%s) is the %s equal to %d?" % (st, xs, y, v), x, [v // a, (b + v) // a, x + 1, x - 1], "(%d − %d) ÷ %d = %d ÷ %d = <b>%d</b>." % (b, v, a, b - v, a, x))


def lp_pattern(r):
    k = r.randint(0, 2); a, b = r.randint(2, 9), r.randint(-3, 9)
    if a + b < 1: return None
    ts = [a * i + b for i in range(1, 6)]
    if k == 0:
        sh = r.choice(["matchsticks", "tiles", "beads", "dots", "sticks", "coins"])
        return q4("A pattern uses %s, … %s in figures 1, 2, 3, 4. Which rule gives the number in figure x?" % (", ".join(map(str, ts[:4])), sh), lin(a, b), [lin(b, a) if b not in (0, 1, -1) else lin(a, b + 1), lin(1, ts[0] - 1) if ts[0] != 1 else lin(1, a), lin(a, -b) if b else lin(a, 1), lin(a, a + b)], "Each figure adds %d, so the rule starts with %dx. Figure 1: %d %s %d = %d. Rule: <b>%s</b>." % (a, a, a, "+" if b >= 0 else "−", abs(b), ts[0], lin(a, b)))
    n = r.randint(10, 60)
    if k == 1: return QN("The number of tiles in figure x of a pattern is %s. How many tiles are in figure %d?" % (lin(a, b), n), a * n + b, [a + n + b, a * n, a * (n + b), a * n - b], "%d × %d %s %d = <b>%d</b>." % (a, n, "+" if b >= 0 else "−", abs(b), a * n + b))
    return q4("The values of y for x = 0, 1, 2, 3 are %s. Is y a linear polynomial in x?" % ", ".join(num(a * i + b) for i in range(4)), "Yes, y goes up by %d each time" % a, ["No, y goes up by %d each time" % a, "Yes, y doubles each time", "No, the value at x = 0 is not 0" if b else "No, the value at x = 0 is 0"], "Equal steps in x give equal steps of %d in y, so <b>y = %s</b> is linear." % (a, lin(a, b)))


def lp_line(r):
    a, b = r.choice([-1, 1]) * r.randint(1, 8), r.choice([-1, 1]) * r.randint(1, 12); k = r.randint(0, 5)
    if k == 0: return QN("What is the slope of the line y = %s?" % lin(a, b), a, [b, -a, -b, a + b], "In y = ax + b the slope is a, the number that multiplies x: <b>%s</b>." % num(a))
    if k == 1: return QN("At which value of y does the line y = %s cut the y-axis?" % lin(a, b), b, [a, -b, -a, 0], "On the y-axis x = 0, so y = <b>%s</b>." % num(b))
    if k == 2:
        x1, d = r.randint(-4, 5), r.randint(1, 5); x2 = x1 + d; y1, y2 = a * x1 + b, a * x2 + b
        return QN("A line passes through (%s, %s) and (%s, %s). What is its slope?" % tuple(map(num, (x1, y1, x2, y2))), a, [-a, y2 - y1, F(d, y2 - y1), a + 1], "Slope = change in y ÷ change in x = %s ÷ %d = <b>%s</b>." % (num(y2 - y1), d, num(a)), fmt=fr)
    if k == 3: return q4("Which line goes down from left to right?", "y = %s" % lin(-abs(a), b), ["y = %s" % lin(abs(a), b), "y = %s" % lin(abs(a) + 1, -b), "y = %s" % lin(abs(a) + 2, b)], "A line falls when its slope is negative: <b>y = %s</b>." % lin(-abs(a), b))
    if k == 4:
        c = b + r.choice([-3, 2, 4, 5, -6])
        return q4("Which line is parallel to y = %s?" % lin(a, b), "y = %s" % lin(a, c), ["y = %s" % lin(-a, b), "y = %s" % lin(a + (1 if a != -1 else -1), b), "y = %s" % lin(a + (2 if a != -2 else 3), c)], "Parallel lines have the same slope, %s, and a different intercept: <b>y = %s</b>." % (num(a), lin(a, c)))
    a2 = abs(a) + r.randint(1, 5)
    return q4("Which line is the steepest?", "y = %s" % lin(a2 + 2, b), ["y = %s" % lin(abs(a), b + 20), "y = %s" % lin(a2, b), "y = %s" % lin(a2 + 1, -b)], "The steepest line has the largest slope. The intercept only moves the line up or down: <b>y = %s</b>." % lin(a2 + 2, b))


# ------------------------------------------------------------------ identities
def id_expand(r):
    a, b = r.randint(1, 6), r.randint(1, 9); k = r.randint(0, 3); x = r.choice("xpmy")
    if k == 0: return q4("Expand (%s)²." % lin(a, b, x), quad(a * a, 2 * a * b, b * b, x), [quad(a * a, 0, b * b, x), quad(a * a, a * b, b * b, x), quad(a, 2 * a * b, b * b, x) if a > 1 else quad(1, 2 * b, 2 * b, x) , quad(a * a, 2 * a * b, 2 * b, x)], "Square, twice the product, square: %d × %d × 2 = %d, so <b>%s</b>." % (a, b, 2 * a * b, quad(a * a, 2 * a * b, b * b, x)))
    if k == 1: return q4("Expand (%s)²." % lin(a, -b, x), quad(a * a, -2 * a * b, b * b, x), [quad(a * a, -2 * a * b, -b * b, x), quad(a * a, 0, -b * b, x), quad(a * a, -a * b, b * b, x), quad(a * a, 2 * a * b, b * b, x)], "(a − b)² = a² − 2ab + b². The last term is a square, so it is positive: <b>%s</b>." % quad(a * a, -2 * a * b, b * b, x))
    if k == 2: return q4("Expand (%s)(%s)." % (lin(a, b, x), lin(a, -b, x)), quad(a * a, 0, -b * b, x), [quad(a * a, 0, b * b, x), quad(a * a, -2 * a * b, -b * b, x), quad(a * a, 2 * a * b, -b * b, x)], "(a + b)(a − b) = a² − b²: the middle terms cancel. <b>%s</b>." % quad(a * a, 0, -b * b, x))
    c = r.choice([-1, 1]) * r.randint(1, 9)
    if c == -b or c == b: return None
    return q4("Expand (%s)(%s)." % (lin(1, b, x), lin(1, c, x)), quad(1, b + c, b * c, x), [quad(1, b * c, b + c, x), quad(1, b - c, b * c, x), quad(1, b + c, -b * c, x)], "(x + a)(x + b) = x² + (a + b)x + ab: sum %s, product %s. <b>%s</b>." % (num(b + c), num(b * c), quad(1, b + c, b * c, x)))


def id_factor(r):
    b, c = r.choice([-1, 1]) * r.randint(1, 10), r.choice([-1, 1]) * r.randint(1, 10); k = r.randint(0, 2); x = r.choice("xym")
    pr = lambda p, q: "(%s)(%s)" % (lin(1, p, x), lin(1, q, x))
    if k == 0:
        if b in (c, -c): return None
        b, c = max(b, c), min(b, c)
        return q4("Factorise %s." % quad(1, b + c, b * c, x), pr(b, c), [pr(-b, -c), pr(b + 1, c - 1), pr(b, -c), pr(b * c, 1)], "Two numbers with product %s and sum %s are %s and %s: <b>%s</b>." % (num(b * c), num(b + c), num(b), num(c), pr(b, c)))
    a, b = r.randint(1, 5), r.randint(1, 10)
    if math.gcd(a, b) > 1: return None
    if k == 1: return q4("Factorise %s." % quad(a * a, 0, -b * b, x), "(%s)(%s)" % (lin(a, b, x), lin(a, -b, x)), ["(%s)²" % lin(a, -b, x), "(%s)²" % lin(a, b, x), "(%s)(%s)" % (lin(a * a, b, x), lin(1, -b, x)) if a > 1 else "(%s)(%s)" % (lin(1, b * b, x), lin(1, -1, x)) if b > 1 else "(x − 1)(x − 1)"], "A difference of two squares: %s − %d² = <b>(%s)(%s)</b>." % ("(%s)²" % lin(a, 0, x) if a > 1 else x + "²", b, lin(a, b, x), lin(a, -b, x)))
    s = r.choice([-1, 1])
    return q4("Factorise %s." % quad(a * a, 2 * a * b * s, b * b, x), "(%s)²" % lin(a, b * s, x), ["(%s)²" % lin(a, -b * s, x), "(%s)(%s)" % (lin(a, b, x), lin(a, -b, x)), "(%s)²" % lin(a, 2 * b * s, x)], "%s and %d are squares and the middle term is twice the product: <b>(%s)²</b>." % (quad(a * a, 0, 0, x), b * b, lin(a, b * s, x)))


def id_num(r):
    k = r.randint(0, 3); b = r.randint(1, 9)
    if k == 0:
        a = r.choice([50, 60, 100, 200, 300, 500, 1000]); s = r.choice([-1, 1]); n = a + s * b
        return QN("Use an identity to find %s²." % comma(n), n * n, [a * a + b * b, a * a + s * a * b + b * b, a * a - b * b, n * n + 2 * b], "(%s %s %d)² = %s %s %s + %d = <b>%s</b>." % (comma(a), "+" if s > 0 else "−", b, comma(a * a), "+" if s > 0 else "−", comma(2 * a * b), b * b, comma(n * n)), fmt=lambda z: comma(int(z)))
    if k == 1:
        a = r.choice([40, 50, 70, 80, 100, 200, 500])
        return QN("Use an identity to find %d × %d." % (a + b, a - b), a * a - b * b, [a * a + b * b, a * a, a * a - 2 * b, a * a - b], "(%d + %d)(%d − %d) = %s − %d = <b>%s</b>." % (a, b, a, b, comma(a * a), b * b, comma(a * a - b * b)), fmt=lambda z: comma(int(z)))
    if k == 2:
        a, c = r.choice([50, 100, 200, 300]), r.randint(1, 9)
        if b == c: return None
        return QN("Use (x + a)(x + b) to find %d × %d." % (a + b, a + c), (a + b) * (a + c), [a * a + b * c, a * a + (b + c) + b * c, a * a + (b + c) * a, a * a + b * c * a], "%s + (%d + %d) × %d + %d × %d = %s + %s + %d = <b>%s</b>." % (comma(a * a), b, c, a, b, c, comma(a * a), comma((b + c) * a), b * c, comma((a + b) * (a + c))), fmt=lambda z: comma(int(z)))
    s, p = r.randint(5, 15), r.randint(2, 24); v = r.randint(0, 1)
    if s * s <= 4 * p: return None
    if v == 0: return QN("If a + b = %d and ab = %d, find a² + b²." % (s, p), s * s - 2 * p, [s * s, s * s + 2 * p, s * s - p], "a² + b² = (a + b)² − 2ab = %d − %d = <b>%d</b>." % (s * s, 2 * p, s * s - 2 * p))
    return QN("If a + b = %d and ab = %d, find (a − b)²." % (s, p), s * s - 4 * p, [s * s - 2 * p, s * s + 4 * p, s * s], "(a − b)² = (a + b)² − 4ab = %d − %d = <b>%d</b>." % (s * s, 4 * p, s * s - 4 * p))


def id_more(r):
    k = r.randint(0, 4); a, b, c = r.randint(1, 4), r.randint(1, 5), r.randint(1, 5); x = "x"
    if k == 0:
        cub = lambda m, s: "x³ %s %sx² + %sx %s %d" % ("+" if s > 0 else "−", num(3 * m) if 3 * m > 1 else "", num(3 * m * m), "+" if s > 0 else "−", m ** 3)
        s = r.choice([-1, 1]); b = r.randint(1, 7)
        return q4("Expand (x %s %d)³." % ("+" if s > 0 else "−", b), cub(b, s), ["x³ %s %d" % ("+" if s > 0 else "−", b ** 3), "x³ %s %dx² + %dx %s %d" % ("+" if s > 0 else "−", 3 * b, 3 * b, "+" if s > 0 else "−", b ** 3) if b > 1 else "x³ %s x² + x %s 1" % ("+" if s > 0 else "−", "+" if s > 0 else "−"), "x³ %s %dx² + %sx %s %d" % ("+" if s > 0 else "−", 2 * b, "" if b == 1 else b * b, "+" if s > 0 else "−", b ** 3)], "(a ± b)³ = a³ ± 3a²b + 3ab² ± b³ with b = %d: <b>%s</b>." % (b, cub(b, s)))
    if k == 1:
        p, q, w = r.randint(2, 7), r.randint(2, 7), r.randint(2, 7)
        return QN("Expand (%dx + %dy + %dz)². What is the coefficient of xy?" % (p, q, w), 2 * p * q, [p * q, p * p + q * q, 2 * q * w if q * w != p * q else 2 * p * q + 2, (p + q) ** 2], "(a + b + c)² has the term 2ab: 2 × %d × %d = <b>%d</b>." % (p, q, 2 * p * q))
    if k == 2:
        b = r.randint(1, 9); s = r.choice([-1, 1]); sg = "+" if s > 0 else "−"; op = "−" if s > 0 else "+"
        return q4("Factorise x³ %s %d." % (sg, b ** 3), "(x %s %d)(x² %s %sx + %d)" % (sg, b, op, "" if b == 1 else b, b * b), ["(x %s %d)³" % (sg, b), "(x %s %d)(x² %s %dx + %d)" % (sg, b, op, 2 * b, b * b), "(x %s %d)(x² %s %sx + %d)" % (op, b, op, "" if b == 1 else b, b * b)], "a³ %s b³ = (a %s b)(a² %s ab + b²) with b = %d, because %d³ = %d." % (sg, sg, op, b, b, b ** 3))
    if k == 3:
        m, n = r.randint(1, 9), r.randint(1, 9)
        if m == n: return None
        return q4("Simplify the rational expression: (%s) ÷ (%s)." % (quad(1, m + n, m * n), lin(1, m)), lin(1, n), [lin(1, m), lin(1, m * n), lin(1, m + n), lin(1, -n)], "%s = (%s)(%s). Cancel the common factor: <b>%s</b>, for x ≠ −%d." % (quad(1, m + n, m * n), lin(1, m), lin(1, n), lin(1, n), m))
    m = r.randint(2, 12); s = r.choice([-1, 1])
    return q4("Simplify (%s) ÷ (%s)." % (quad(1, 0, -m * m), lin(1, s * m)), lin(1, -s * m), [lin(1, s * m), "x² − %d" % m, "x"], "x² − %d = (x + %d)(x − %d). Cancel %s: <b>%s</b>." % (m * m, m, m, lin(1, s * m), lin(1, -s * m)))


def tiles_svg(m, n):
    """algebra tiles: one x-square, m + n strips, m x n unit squares"""
    X, u = 78, 20; W, H = X + m * u + 20, X + n * u + 20
    o = ["<rect x='10' y='10' width='%d' height='%d' fill='#cfe6fb' stroke='%s' stroke-width='1.5'/>" % (X, X, BLUE), text(10 + X / 2, 10 + X / 2 + 5, "x²", 15, "middle", INK)]
    for i in range(m): o.append("<rect x='%d' y='10' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='1.5'/>" % (10 + X + i * u, u, X, FILL, GREEN)); o.append(text(10 + X + i * u + u / 2, 10 + X / 2 + 4, "x", 12, "middle", INK))
    for j in range(n): o.append("<rect x='10' y='%d' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='1.5'/>" % (10 + X + j * u, X, u, FILL, GREEN)); o.append(text(10 + X / 2, 10 + X + j * u + 14, "x", 12, "middle", INK))
    for i in range(m):
        for j in range(n): o.append("<rect x='%d' y='%d' width='%d' height='%d' fill='#fff3c4' stroke='#b7950b'/>" % (10 + X + i * u, 10 + X + j * u, u, u))
    return svg_wrap(W, H, "".join(o), "Algebra tiles: one x squared tile, %d upright strips, %d flat strips and %d unit squares" % (m, n, m * n))


def id_tiles(r):
    m, n = r.randint(1, 6), r.randint(1, 5); k = r.randint(0, 3)
    if k == 0: return q4(tiles_svg(m, n) + "The rectangle has %s and %s. Which product does it show?" % (pl(m, "upright strip"), pl(n, "flat strip")), "(%s)(%s)" % (lin(1, m), lin(1, n)), ["(%s)(%s)" % (lin(1, m + 1), lin(1, n)), "x² + %d" % (m * n), "(%s)²" % lin(1, m + n), "x(%s)" % lin(1, m + n)], "The top side is x + %d and the left side is x + %d, so the area is <b>(%s)(%s)</b>." % (m, n, lin(1, m), lin(1, n)))
    if k == 1: return q4(tiles_svg(m, n) + "The tiles show 1 large square, %s and %s. What is the total area?" % (pl(m + n, "strip"), pl(m * n, "small square")), quad(1, m + n, m * n), [quad(1, m * n, m + n), quad(1, 0, m * n) , quad(1, m + n, m + n), quad(2, m + n, m * n)], "x² + %s + %s + %d = <b>%s</b>." % (lin(m, 0), lin(n, 0), m * n, quad(1, m + n, m * n)))
    if k == 2:
        b = r.randint(1, 12)
        return QN("What must be added to x² + %dx to make a perfect square?" % (2 * b), b * b, [2 * b, 4 * b * b, b, b * b + 1], "Split %dx into two strips of %dx. The missing corner is %d × %d = <b>%d</b>, giving (x + %d)²." % (2 * b, b, b, b, b * b, b))
    a, b = r.randint(8, 30), r.randint(2, 7)
    return QN("A square sheet of side %d cm has a square of side %d cm cut from one corner. What area is left?" % (a, b), a * a - b * b, [(a - b) ** 2, a * a + b * b, 2 * (a - b)], "a² − b² = (%d + %d)(%d − %d) = %d × %d = <b>%d cm²</b>." % (a, b, a, b, a + b, a - b, a * a - b * b), unit=" cm²")


# ------------------------------------------------------------------ area and perimeter
def sector(ang, lab):
    W, H, cx, cy, rr = 200, 190, 100, 95, 75; t = math.radians(ang)
    x, y = cx + rr * math.cos(t), cy - rr * math.sin(t)
    o = "<circle cx='%d' cy='%d' r='%d' fill='#fff' stroke='%s' stroke-width='2'/>" % (cx, cy, rr, GRAY)
    o += "<path d='M%d %d L%d %d A%d %d 0 %d 0 %.1f %.1f Z' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, cx + rr, cy, rr, rr, 1 if ang > 180 else 0, x, y, FILL, GREEN)
    o += text(cx + rr / 2, cy + 17, lab, 13, "middle", INK) + text(cx + 26 * math.cos(t / 2), cy - 26 * math.sin(t / 2) + 4, "%d°" % ang, 12, "middle", INK)
    return svg_wrap(W, H, o, "Circle with a shaded sector")


def ap_circle(r):
    d = 7 * r.randint(1, 12); k = r.randint(0, 3); th = r.choice(["wheel", "plate", "round table", "bangle", "drum top", "circular pond", "flower bed", "clock face"])
    if k == 0: return QN("A %s has radius %d cm. Find its circumference (π = 22/7)." % (th, d), 44 * d // 7, [22 * d // 7, 22 * d * d // 7, 88 * d // 7], "C = 2πr = 2 × 22/7 × %d = <b>%d cm</b>." % (d, 44 * d // 7), unit=" cm")
    if k == 1: return QN("A %s has radius %d cm. Find its area (π = 22/7)." % (th, d), 22 * d * d // 7, [44 * d // 7, 88 * d * d // 7, 44 * d * d // 7], "A = πr² = 22/7 × %d × %d = <b>%s cm²</b>." % (d, d, comma(22 * d * d // 7)), unit=" cm²", fmt=lambda z: comma(int(z)))
    if k == 2: return QN("A %s has circumference %d cm. Find its radius (π = 22/7)." % (th, 44 * d // 7), d, [2 * d, 22 * d // 7, d + 7], "r = C ÷ 2π = %d × 7 ÷ 44 = <b>%d cm</b>." % (44 * d // 7, d), unit=" cm")
    n = r.choice([50, 100, 200, 250, 500]); c = 22 * d * 2 // 7
    return QN("A cycle wheel has radius %d cm. How far does it roll in %d turns (π = 22/7)?" % (d, n), F(c * n, 100), [F(c * n, 200), F(22 * d * d * n, 700), F(c * n, 10)], "One turn is %d cm. %d × %d cm = %s cm = <b>%s m</b>." % (c, n, c, comma(c * n), num(F(c * n, 100))), unit=" m") if d <= 42 else None


def ap_arc(r):
    ang = r.choice([30, 36, 40, 45, 60, 72, 90, 120, 135, 150, 180, 240, 270, 300]); rad = 7 * r.randint(1, 9); k = r.randint(0, 2); f = F(ang, 360)
    L, A = f * F(44, 7) * rad, f * F(22, 7) * rad * rad; g = math.gcd(ang, 360)
    if k == 0:
        if L.denominator not in (1, 2, 5): return None
        return QN(sector(ang, "%d cm" % rad) + "Find the length of the arc of the shaded sector, radius %d cm and angle %d° (π = 22/7)." % (rad, ang), L, [L / 2, A, L + 2 * rad, f * 2 * L if f != F(1, 2) else L * 2], "%d/360 × 2 × 22/7 × %d = %s × %d = <b>%s cm</b>." % (ang, rad, "%d/%d" % (ang // g, 360 // g), 44 * rad // 7, num(L)), unit=" cm")
    if k == 1:
        if A.denominator not in (1, 2, 5): return None
        return QN(sector(ang, "%d cm" % rad) + "Find the area of the shaded sector, radius %d cm and angle %d° (π = 22/7)." % (rad, ang), A, [L, A * 2, F(22, 7) * rad * rad - A if ang != 180 else A / 2, A / 2], "%d/360 × 22/7 × %d² = %d/%d × %s = <b>%s cm²</b>." % (ang, rad, ang // g, 360 // g, comma(22 * rad * rad // 7), num(A)), unit=" cm²")
    if L.denominator not in (1, 2, 5): return None
    return QN("A sector has radius %d cm and angle %d°. Find its whole perimeter (π = 22/7)." % (rad, ang), L + 2 * rad, [L, L + rad, 2 * L + 2 * rad], "Arc %s cm plus two radii, 2 × %d cm: <b>%s cm</b>." % (num(L), rad, num(L + 2 * rad)), unit=" cm")


HERON = [(3, 4, 5), (5, 5, 6), (5, 5, 8), (13, 14, 15), (13, 13, 10), (9, 10, 17), (7, 15, 20), (11, 13, 20), (12, 17, 25), (10, 13, 13), (17, 17, 16), (8, 15, 17), (10, 17, 21), (4, 13, 15), (25, 25, 14), (15, 28, 41), (20, 21, 29), (17, 25, 26), (17, 25, 28), (25, 39, 40), (26, 28, 30), (13, 20, 21), (15, 34, 35)]
BRAHMA = [(7, 15, 20, 24), (25, 39, 60, 52), (4, 7, 4, 1), (1, 7, 5, 5), (2, 9, 6, 7), (6, 6, 6, 6), (3, 4, 3, 4), (5, 12, 5, 12), (5, 5, 5, 11), (9, 10, 9, 22), (13, 10, 13, 20), (8, 9, 12, 19), (4, 14, 13, 13), (7, 9, 7, 9), (10, 10, 10, 22)]


def ap_heron(r):
    m = r.choice([1, 1, 2, 3, 4]); a, b, c = (m * v for v in r.choice(HERON)); s = F(a + b + c, 2); A = math.isqrt(int(s * (s - a) * (s - b) * (s - c))); k = r.randint(0, 3)
    pl = r.choice(["field", "park", "plot of land", "garden", "piece of cloth"]); u = "m"
    if k <= 1: return QN("A triangular %s has sides %d m, %d m and %d m. Find its area with Heron’s formula." % (pl, a, b, c), A, [F(a * b, 2), int(s), A * 2, A + int(s)], "s = %d. Area = √(%d × %d × %d × %d) = <b>%s m²</b>." % (s, s, s - a, s - b, s - c, comma(A)), unit=" m²", fmt=lambda z: comma(z) if z.denominator == 1 else num(z))
    if k == 2: return QN("For a triangle with sides %d cm, %d cm and %d cm, what is s in Heron’s formula?" % (a, b, c), s, [a + b + c, F(a + b + c, 3), s + 1], "s is half the perimeter: %d ÷ 2 = <b>%s cm</b>." % (a + b + c, num(s)), unit=" cm")
    a, b, c, d = (m * v for v in r.choice(BRAHMA)); s = F(a + b + c + d, 2); v = (s - a) * (s - b) * (s - c) * (s - d)
    if v.denominator != 1: return None
    A = math.isqrt(int(v))
    if A * A != v or A == 0: return None
    return QN("A cyclic quadrilateral has sides %d cm, %d cm, %d cm and %d cm. Use Brahmagupta’s formula √((s − a)(s − b)(s − c)(s − d)) to find its area." % (a, b, c, d), A, [int(s), A * 2, a * b, A + int(s)], "s = %s. √(%s × %s × %s × %s) = √%s = <b>%s cm²</b>." % (num(s), num(s - a), num(s - b), num(s - c), num(s - d), comma(int(v)), comma(A)), unit=" cm²")


def ap_poly(r):
    a, b, h = r.randint(5, 40), r.randint(4, 30), r.randint(3, 24); k = r.randint(0, 5); c = a + r.randint(2, 15)
    if k == 0: return QN("A parallelogram has base %d cm, slanting side %d cm and height %d cm. Find its area." % (a, h + 2, h), a * h, [a * (h + 2), F(a * h, 2), 2 * (a + h + 2)], "Area = base × height, not base × slanting side: %d × %d = <b>%d cm²</b>." % (a, h, a * h), unit=" cm²")
    if k == 1: return QN("A triangle has base %d cm and height %d cm. Find its area." % (a, h), F(a * h, 2), [a * h, a + h, F(a * h, 4)], "½ × %d × %d = <b>%s cm²</b>." % (a, h, num(F(a * h, 2))), unit=" cm²")
    if k == 2:
        x, y = r.randint(2, 9), r.randint(2, 9)
        return QN("The Sulbasutras show how to make a square equal in area to a rectangle. A rectangle is %d cm by %d cm. How long is the side of the equal square?" % (x * x, y * y), x * y, [x + y, F(x * x + y * y, 2), x * x * y * y // 2], "Area = %d × %d = %d cm², and √%d = <b>%d cm</b>." % (x * x, y * y, x * x * y * y, x * x * y * y, x * y), unit=" cm") if x != y else None
    if k == 3: return QN("A rectangular field is %d m by %d m. What does it cost to fence all round at ₹%d a metre?" % (a + 20, b + 10, h + 10), 2 * (a + b + 30) * (h + 10), [(a + b + 30) * (h + 10), (a + 20) * (b + 10) * (h + 10), 2 * (a + b + 30) + h + 10], "Perimeter = 2 × (%d + %d) = %d m. %d × ₹%d = <b>%s</b>." % (a + 20, b + 10, 2 * (a + b + 30), 2 * (a + b + 30), h + 10, rup(2 * (a + b + 30) * (h + 10))), fmt=lambda z: rup(int(z)))
    if k == 4:
        w = r.randint(1, 4)
        return QN("A garden is %d m by %d m. A path %d m wide runs all round it on the outside. Find the area of the path." % (c, b, w), (c + 2 * w) * (b + 2 * w) - c * b, [(c + w) * (b + w) - c * b, 2 * w * (c + b), (c + 2 * w) * (b + 2 * w)], "Outer rectangle: %d × %d = %s. Garden: %s. Path = <b>%d m²</b>." % (c + 2 * w, b + 2 * w, comma((c + 2 * w) * (b + 2 * w)), comma(c * b), (c + 2 * w) * (b + 2 * w) - c * b), unit=" m²")
    q = 14 * r.randint(1, 4)
    return QN("The largest possible circle is cut from a square sheet of side %d cm. What area is left over (π = 22/7)?" % q, q * q - 22 * q * q // 28, [22 * q * q // 28, q * q - 22 * q * q // 7 if False else 22 * q * q // 7, q * q], "Square: %d. Circle of radius %d: %d. Left: <b>%d cm²</b>." % (q * q, q // 2, 22 * q * q // 28, q * q - 22 * q * q // 28), unit=" cm²")


def ap_ring(r):
    a, b = 7 * r.randint(2, 7), 7 * r.randint(1, 5); k = r.randint(0, 2)
    if a <= b: return None
    if k == 0: return QN("A ring lies between two circles with the same centre, radii %d cm and %d cm. Find its area (π = 22/7)." % (a, b), 22 * (a * a - b * b) // 7, [22 * (a - b) ** 2 // 7, 44 * (a - b) // 7, 22 * (a * a + b * b) // 7], "π(R² − r²) = 22/7 × (%s − %s) = 22/7 × %s = <b>%s cm²</b>." % (comma(a * a), comma(b * b), comma(a * a - b * b), comma(22 * (a * a - b * b) // 7)), unit=" cm²", fmt=lambda z: comma(int(z)))
    if k == 1:
        w = r.randint(10, 60); d = 7 * r.randint(1, 5)
        return QN("A running track has two straight sides of %d m and two semicircular ends of radius %d m. How long is one lap (π = 22/7)?" % (w, d), 2 * w + 44 * d // 7, [2 * w + 22 * d // 7, w + 44 * d // 7, 2 * w + 4 * d], "The two ends make one circle, 2 × 22/7 × %d = %d m. Lap = %d + %d = <b>%d m</b>." % (d, 44 * d // 7, 2 * w, 44 * d // 7, 2 * w + 44 * d // 7), unit=" m")
    n = r.choice([2, 3, 4, 5, 10]); return q4("The radius of a circle becomes %d times as long (it was %d cm). What happens to its area?" % (n, b), "It becomes %d times as large" % (n * n), ["It becomes %d times as large" % n, "It becomes %d times as large" % (2 * n) if n != 2 else "It becomes 3 times as large", "It becomes %d times as large" % (n ** 3) if n < 5 else "It does not change"], "Area = πr², so the factor is squared: %d² = <b>%d</b>." % (n, n * n))


# ------------------------------------------------------------------ probability
def pf(v): return fr(v) if 0 < v < 1 else num(int(v))


def pr(q, ans, wr, e):
    ans = F(ans); ws = [F(w) for w in wr if w is not None] + [1 - ans, ans / 2, F(ans.denominator - ans.numerator, ans.denominator + 1), F(1, ans.denominator), F(ans.numerator + 1, ans.denominator + 1)]
    ws = [w for w in dict.fromkeys(ws) if w != ans and 0 <= w <= 1]
    return Q(q, ans, ws[:3], e, fmt=pf) if len(ws) >= 3 else None


EVT = [("a tossed coin lands heads", "even chance"), ("tomorrow comes after today", "certain"), ("a die shows 7", "impossible"), ("a die shows a number less than 6", "likely"), ("a die shows 6", "unlikely"), ("a month chosen at random has 32 days", "impossible"),
       ("a die shows an even number", "even chance"), ("a month chosen at random has at least 28 days", "certain"), ("a day chosen at random is a Sunday", "unlikely"), ("a day chosen at random is not a Monday", "likely"), ("a triangle has four sides", "impossible"),
       ("a letter chosen from the word MADAM is a vowel", "unlikely"), ("a letter chosen from the word MADAM is a consonant", "likely"), ("the sum of two dice is at least 2", "certain"), ("the sum of two dice is 1", "impossible"), ("a digit from 0 to 9 is odd", "even chance"), ("a number from 1 to 100 is a multiple of 10", "unlikely"), ("a number from 1 to 100 is not a perfect square", "likely")]


def pb_scale(r):
    k = r.randint(0, 3)
    if k == 0:
        e, a = r.choice(EVT); al = ["impossible", "unlikely", "even chance", "likely", "certain"]; w = [x for x in al if x != a]; r.shuffle(w)
        return q4("How likely is this event: %s?" % e, a, w[:3], "On the probability scale from 0 to 1 this event is <b>%s</b>." % a)
    if k == 1:
        n = r.randint(1, 9); bad = r.choice(["%d/%d" % (n + 6, n + 5), "1.%d" % n, "−0.%d" % n, "%d%%" % (100 + n)]); g = ["0.%d" % n, "%d%%" % (10 * n), "%d/%d" % (n, n + 3)]
        return q4("Which of these cannot be a probability?", bad, g, "A probability lies between 0 and 1 (0% and 100%), so <b>" + bad + "</b> is not possible.")
    p = F(r.randint(1, 19), 20) if k == 2 else F(r.randint(1, 11), 12)
    w = r.choice(["it rains today", "the bus is late", "a seed sprouts", "the home team wins", "a bulb is faulty"])
    return pr("The probability that %s is %s. What is the probability that this does not happen?" % (w, pf(p)), 1 - p, [p, F(1, 2)], "The two probabilities add up to 1: 1 − %s = <b>%s</b>." % (pf(p), pf(1 - p)))


def pb_emp(r):
    n = r.choice([20, 25, 40, 50, 80, 100, 120, 150, 200, 250, 500]); x = r.randint(2, n - 2); k = r.randint(0, 3)
    s = r.choice([("A drawing pin was dropped %d times and landed point up %d times.", "it lands point up"), ("Out of %d cars passing a school gate, %d were white.", "the next car is white"), ("In %d matches a batter hit a four in the first over %d times.", "this happens in the next match"),
                  ("Of %d seeds planted, %d sprouted.", "a seed sprouts"), ("A bottle cap was tossed %d times and fell open side up %d times.", "it falls open side up"), ("Out of %d days in the record of a town, %d were rainy.", "a day is rainy"), ("A shop checked %d bulbs and found %d that did not light.", "a bulb does not light")])
    if k <= 1: return pr((s[0] % (n, x)) + " What is the experimental probability that %s?" % s[1], F(x, n), [F(n - x, n), F(x, n + x), F(1, x)], "Number of times it happened ÷ number of trials = %d ÷ %d = <b>%s</b>." % (x, n, pf(F(x, n))))
    if k == 2:
        m = r.choice([2, 3, 4, 5, 10]) * n
        return QN((s[0] % (n, x)) + " About how many times would you expect this in %s trials?" % comma(m), F(x * m, n), [x + m - n, m - x, x, F(x * m, n) + n], "%d/%d of %s = <b>%s</b>." % (x, n, comma(m), comma(x * m // n)), fmt=lambda z: comma(int(z)))
    h = r.randint(n // 2 - n // 10, n // 2 + n // 10)
    return q4("A fair coin was tossed %d times and gave %d heads. Which statement is correct?" % (n, h), "The experimental probability of heads is %d/%d" % (h, n), ["The theoretical probability of heads is %d/%d" % (h, n), "The next toss must be tails", "The coin cannot be fair because it is not exactly half" if 2 * h != n else "The next %d tosses will also give %d heads" % (n, h)], "%d/%d comes from the experiment. The theoretical value for a fair coin is 1/2, and results move close to it when there are many tosses." % (h, n))


COLS = ["red", "blue", "green", "yellow", "white", "black"]


def pb_theo(r):
    k = r.randint(0, 4)
    if k <= 1:
        c = r.sample(COLS, 3); n = [r.randint(2, 9) for _ in c]; t = sum(n); it = r.choice(["balls", "beads", "marbles", "tokens", "counters"])
        s = "A bag has %d %s, %d %s and %d %s %s." % (n[0], c[0], n[1], c[1], n[2], c[2], it)
        if k == 0: return pr(s + " One is taken without looking. What is the probability that it is %s?" % c[0], F(n[0], t), [F(n[0], t - n[0]), F(1, 3), F(n[1], t)], "%d %s out of %d in all: <b>%s</b>." % (n[0], c[0], t, pf(F(n[0], t))))
        return pr(s + " One is taken without looking. What is the probability that it is not %s?" % c[0], F(t - n[0], t), [F(n[0], t), F(2, 3), F(n[1], t)], "%d + %d = %d are not %s, out of %d: <b>%s</b>." % (n[1], n[2], t - n[0], c[0], t, pf(F(t - n[0], t))))
    if k == 2:
        n = r.choice([10, 12, 15, 20, 24, 25, 30, 36, 40, 50]); m = r.randint(2, 9); q = n // m
        return pr("Cards are numbered 1 to %d. One is picked at random. What is the probability that its number is a multiple of %d?" % (n, m), F(q, n), [F(m, n), F(1, m), F(q + 1, n)], "Multiples of %d up to %d: %d of them. <b>%s</b>." % (m, n, q, pf(F(q, n))))
    if k == 3:
        w = r.choice(["MUMBAI", "KOLKATA", "BENGALURU", "HYDERABAD", "JAIPUR", "LUCKNOW", "CHENNAI", "GUWAHATI", "MATHEMATICS", "BRAHMAGUPTA", "ARYABHATA", "PROBABILITY", "INDIA", "PUDUCHERRY", "NAGPUR", "SRINAGAR", "BHOPAL"]); l = r.choice(sorted(set(w))); v = r.random() < 0.35
        x = sum(ch in "AEIOU" for ch in w) if v else w.count(l)
        return pr("A letter is picked at random from the word %s. What is the probability that it is %s?" % (w, "a vowel" if v else "the letter %s" % l), F(x, len(w)), [F(1, len(set(w))), F(1, 26), F(x, len(set(w))) if x < len(set(w)) else None], "%d of the %d letters: <b>%s</b>." % (x, len(w), pf(F(x, len(w)))))
    a, b = r.randint(1, 5), r.choice(["greater than", "less than"]); x = 6 - a if b == "greater than" else a - 1
    if x == 0: return None
    nm = r.choice(["Meera", "Arjun", "Zoya", "Kabir"])
    return pr("%s rolls a die once. What is the probability of a number %s %d?" % (nm, b, a), F(x, 6), [F(x + 1, 6), F(a, 6)], "There are %d such numbers out of 6: <b>%s</b>." % (x, pf(F(x, 6))))


def pb_tree(r):
    k = r.randint(0, 6)
    if k == 0:
        t = r.randint(2, 12); n = 6 - abs(t - 7); return pr("Two dice are rolled. What is the probability that the numbers add up to %d?" % t, F(n, 36), [F(1, 11), F(1, 12), F(n + 1, 36)], "A table of outcomes has 6 × 6 = 36 cells and %d of them give %d: <b>%s</b>." % (n, t, pf(F(n, 36))))
    if k == 1:
        n = r.choice([2, 3, 4]); h = r.randint(0, n); c = math.comb(n, h)
        return pr("A fair coin is tossed %d times. What is the probability of exactly %d head%s?" % (n, h, "" if h == 1 else "s"), F(c, 2 ** n), [F(h, n) if h else F(1, n), F(1, n + 1), F(1, 2)], "The tree has %d branches at the end and %d of them show %d head%s: <b>%s</b>." % (2 ** n, c, h, "" if h == 1 else "s", pf(F(c, 2 ** n))))
    if k == 2:
        a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(1, 4); th = r.choice([("kurtas", "pyjamas", "stoles"), ("rotis", "sabzis", "sweets"), ("shirts", "trousers", "caps"), ("routes to school", "routes home", "vehicles")])
        return QN("There are %d %s, %d %s and %d %s to choose from. One of each is chosen. How many different outcomes are in the sample space?" % (a, th[0], b, th[1], c, th[2]), a * b * c, [a + b + c, a * b + c, a * b], "Each branch splits again: %d × %d × %d = <b>%d</b>." % (a, b, c, a * b * c))
    if k == 3:
        a, b = r.randint(2, 7), r.randint(2, 7); t = a + b
        return pr("A bag has %d red and %d blue balls. A ball is taken, its colour is noted and it is put back. A second ball is taken. What is the probability that both are red?" % (a, b), F(a * a, t * t), [F(a, t), F(2 * a, 2 * t + 1), F(a * b, t * t)], "Along the branch: %s × %s = <b>%s</b>." % (pf(F(a, t)), pf(F(a, t)), pf(F(a * a, t * t))))
    if k == 4:
        n = r.randint(1, 6); return pr("A coin is tossed and a die is rolled. What is the probability of a head and the number %d?" % n, F(1, 12), [F(1, 8), F(2, 3), F(1, 6)], "There are 2 × 6 = 12 outcomes and one of them is a head with %d: <b>%s</b>." % (n, pf(F(1, 12))))
    if k == 5:
        m = r.randint(2, 6); n = sum(1 for x in range(1, 7) for y in range(1, 7) if abs(x - y) == m - 1)
        return pr("Two dice are rolled. What is the probability that the two numbers differ by %d?" % (m - 1), F(n, 36), [F(1, 6), F(n // 2, 36), F(m, 36)], "Count the cells of the 6 × 6 table: %d of 36, so <b>%s</b>." % (n, pf(F(n, 36))))
    a, b = r.randint(2, 5), r.randint(2, 5); return pr("Spinner A has %d equal parts numbered 1 to %d and spinner B has %d equal parts numbered 1 to %d. Both are spun. What is the probability that both show 1?" % (a, a, b, b), F(1, a * b), [F(1, a + b), F(2, a + b), F(1, a)], "%d × %d = %d equally likely outcomes, one of them is (1, 1): <b>%s</b>." % (a, b, a * b, pf(F(1, a * b))))


def pb_words(r):
    B = [("What is the sample space of an experiment?", "The list of all possible outcomes", ["The outcome that happens most often", "The number of times it is repeated", "The outcomes we hope to get"]),
         ("When a die is rolled, which event has probability 1?", "Getting a number less than 7", ["Getting a 6", "Getting an even number", "Getting a number less than 6"]),
         ("Which probability is found by doing an experiment many times?", "Empirical probability", ["Theoretical probability", "Certain probability", "Equal probability"]),
         ("Which probability is found by counting equally likely outcomes?", "Theoretical probability", ["Empirical probability", "Statistical probability", "Observed probability"]),
         ("A coin has shown heads five times in a row. What is the probability of heads on the next toss?", "Still one half", ["Less than one half", "More than one half", "It must be zero now"]),
         ("What do all the probabilities at the end of a tree diagram add up to?", "1", ["100", "0", "The number of branches"]),
         ("What does a random experiment always have?", "Outcomes that cannot be predicted in advance", ["Outcomes that are all the same", "Outcomes that are decided by the player", "Exactly two outcomes each time"]),
         ("An event has probability 0. What does this say?", "It cannot happen", ["It will surely happen", "It happens half of the time", "It happens very rarely"]),
         ("Which set is the sample space for tossing two coins?", "HH, HT, TH, TT", ["HH, TT", "H, T", "HH, HT, TT"]),
         ("Why are HT and TH counted as two outcomes when two coins are tossed?", "They are different results on the two coins", ["One of them is more likely", "They are counted once by mistake", "The coins are always the same"])]
    q, a, w = r.choice(B); return q4(q, a, w, "<b>%s</b> is correct." % a)


# ------------------------------------------------------------------ sequences
def term(a, d): return lin(d, a - d, "n")


def sq_basic(r):
    k = r.randint(0, 4)
    if k == 0:
        a, d = r.randint(-10, 30), r.choice([-1, 1]) * r.randint(2, 15); t = [a + i * d for i in range(5)]
        return QN("What is the next term of the sequence %s, …?" % ", ".join(map(num, t)), a + 5 * d, [a + 5 * d + 1, a + 4 * d - d, a + 6 * d, t[4] + 1], "The same number, %s, is added each time: %s %s %d = <b>%s</b>." % (num(d), num(t[4]), "+" if d > 0 else "−", abs(d), num(a + 5 * d)))
    if k == 1:
        a, q = r.randint(1, 9), r.randint(2, 5); t = [a * q ** i for i in range(4)]
        return QN("What is the next term of the sequence %s, …?" % ", ".join(map(comma, t)), a * q ** 4, [2 * t[3] - t[2], t[3] + q, t[3] * (q + 1)], "Each term is multiplied by %d: %s × %d = <b>%s</b>." % (q, comma(t[3]), q, comma(a * q ** 4)), fmt=lambda z: comma(int(z)))
    if k == 2:
        n = r.randint(3, 20); s = r.choice([("square", lambda x: x * x, "n²"), ("triangular", lambda x: x * (x + 1) // 2, "n(n + 1)/2"), ("cube", lambda x: x ** 3, "n³"), ("odd", lambda x: 2 * x - 1, "2n − 1")])
        return QN("What is the %s number in position %d of its sequence?" % (s[0], n), s[1](n), [s[1](n + 1), s[1](n - 1), 2 * n, n + 3], "Use the rule %s with n = %d: <b>%s</b>." % (s[2], n, comma(s[1](n))), fmt=lambda z: comma(int(z)))
    a, d, q = r.randint(1, 9), r.randint(2, 9), r.randint(2, 4)
    ap = ", ".join(num(a + i * d) for i in range(4)); gp = ", ".join(comma(a * q ** i) for i in range(4)); sq = ", ".join(str((a + i) ** 2) for i in range(4)); tri = ", ".join(str(a + i * (i + 1) // 2) for i in range(4))
    if k == 3: return q4("Which sequence is an arithmetic progression?", ap, [gp, sq, tri], "Its terms go up by the same number, %d, each time: <b>%s</b>." % (d, ap))
    return q4("Which sequence is a geometric progression?", gp, [ap, sq, tri], "Each term is %d times the one before: <b>%s</b>." % (q, gp))


def sq_rule(r):
    a, d = r.randint(-9, 25), r.choice([-1, 1]) * r.randint(2, 12); k = r.randint(0, 4); t = ", ".join(num(a + i * d) for i in range(4))
    if a == d: return None
    if k == 0: return q4("Find the explicit rule for the nth term of %s, …" % t, term(a, d), [lin(d, a, "n"), lin(a, d - a, "n") if a not in (0,) else lin(d, d, "n"), lin(1, d, "n"), lin(-d, a + d, "n")], "a + (n − 1)d = %s + (n − 1) × %s = <b>%s</b>." % (num(a), num(d) if d > 0 else "(%s)" % num(d), term(a, d)))
    if k == 1:
        s = lambda x: "+ %d" % x if x > 0 else "− %d" % -x
        return q4("Which recursive rule gives the sequence %s, …?" % t, "t₁ = %s, tₙ = tₙ₋₁ %s" % (num(a), s(d)), ["t₁ = %s, tₙ = tₙ₋₁ %s" % (num(a), s(-d)), "t₁ = %s, tₙ = tₙ₋₁ %s" % (num(d), s(a) if a else "+ 0"), "t₁ = %s, tₙ = %s × tₙ₋₁" % (num(a), num(d))], "Start at %s and add %s to the term before." % (num(a), num(d)))
    n = r.randint(8, 60)
    if k == 2: return QN("Find term %d of the AP %s, …" % (n, t), a + (n - 1) * d, [a + n * d, a + (n + 1) * d, a * n + d], "a + (n − 1)d = %s + %d × %s = <b>%s</b>." % (num(a), n - 1, num(d) if d > 0 else "(%s)" % num(d), num(a + (n - 1) * d)))
    if k == 3: return QN("Which term of the AP %s, … is %s?" % (t, num(a + (n - 1) * d)), n, [n - 1, n + 1, n + 2], "%s = %s + (n − 1) × %s, so n − 1 = %d and n = <b>%d</b>." % (num(a + (n - 1) * d), num(a), num(d) if d > 0 else "(%s)" % num(d), n - 1, n))
    b = r.randint(-9, 12)
    return QN("The rule of a sequence is tₙ = %s. What is t<sub>%d</sub>?" % (lin(d, b, "n") if b else lin(d, 0, "n"), n), d * n + b, [d + n + b, d * (n + b), d * (n - 1) + b], "%s × %d %s %d = <b>%s</b>." % (num(d), n, "+" if b >= 0 else "−", abs(b), num(d * n + b)))


def sq_gp(r):
    a, q, n = r.randint(1, 6), r.choice([2, 2, 3, 3, 4, 5, 10]), r.randint(4, 8); k = r.randint(0, 5)
    if a * q ** n > 5 * 10 ** 6: return None
    t = ", ".join(comma(a * q ** i) for i in range(3)); pw = lambda e: "%d<sup>%d</sup>" % (q, e); c = lambda z: comma(int(z)) if F(z).denominator == 1 else fr(z)
    if k == 0: return QN("Find term %d of the GP %s, …" % (n, t), a * q ** (n - 1), [a * q ** n, a * q ** (n - 2), a * q * (n - 1), a + (n - 1) * (a * q - a)], "ar<sup>n − 1</sup> = %d × %s = <b>%s</b>." % (a, pw(n - 1), comma(a * q ** (n - 1))), fmt=c)
    if k == 1: return QN("What is the common ratio of the GP %s, …?" % t, q, [a * q - a, a * q, F(1, q)], "Divide a term by the one before: %s ÷ %d = <b>%d</b>." % (comma(a * q), a, q), fmt=c)
    if k == 2:
        m = r.randint(3, 6); s = a * 2 ** m if r.random() < 0.5 else 2 ** m * r.randint(3, 25)
        return QN("A ball is dropped from %d cm. Each bounce reaches half the height before it. How high is bounce %d?" % (s, m), F(s, 2 ** m), [F(s, 2 ** (m - 1)), F(s, 2 * m), F(s, 2 ** (m + 1))], "%d halved %d times: <b>%s cm</b>." % (s, m, num(F(s, 2 ** m))), unit=" cm")
    if k == 3:
        st, h, w = r.randint(2, 40) * 10, r.randint(3, 7), r.choice(["bacteria in a dish", "weeds on a pond", "shares of a message"])
        return QN("The number of %s doubles every hour. It starts at %d. How many are there after %d hours?" % (w, st, h), st * 2 ** h, [st * 2 * h, st * 2 ** (h - 1), st + 2 ** h, st * h * h], "%d × 2<sup>%d</sup> = %d × %d = <b>%s</b>." % (st, h, st, 2 ** h, comma(st * 2 ** h)), fmt=c)
    if k == 4:
        m = r.randint(1, 7); g = r.randint(0, 1)
        if g: return QN("In the Sierpinski triangle every shaded triangle is replaced by 3 smaller ones at each stage. Stage 0 has 1. How many shaded triangles are there at stage %d?" % m, 3 ** m, [3 * m, 3 ** (m - 1) if m > 1 else 4, 3 ** m + 1, 4 ** m], "Multiply by 3 at each stage: 3<sup>%d</sup> = <b>%s</b>." % (m, comma(3 ** m)), fmt=c)
        return QN("In the Sierpinski carpet every shaded square is replaced by 8 smaller ones at each stage. Stage 0 has 1. How many shaded squares are there at stage %d?" % min(m, 5), 8 ** min(m, 5), [8 * min(m, 5) if m > 1 else 9, 9 ** min(m, 5), 8 ** min(m, 5) + 1, 8 ** (min(m, 5) + 1)], "Multiply by 8 at each stage: 8<sup>%d</sup> = <b>%s</b>." % (min(m, 5), comma(8 ** min(m, 5))), fmt=c)
    x, y = r.randint(2, 9), r.randint(2, 6)
    return QN("Three terms of a GP are %d, ?, %d, and all are positive. What is the middle term?" % (x, x * y * y), x * y, [F(x + x * y * y, 2), x * y * y - x, x + y], "Its square is %d × %d = %d, so it is <b>%d</b>." % (x, x * y * y, x * x * y * y, x * y))


def sq_sum(r):
    k = r.randint(0, 4); n = r.randint(8, 100)
    if k == 0: return QN("Find 1 + 2 + 3 + … + %d." % n, n * (n + 1) // 2, [n * n // 2 if n % 2 == 0 else n * (n - 1) // 2, n * (n + 1), n * (n - 1) // 2], "n(n + 1)/2 = %d × %d ÷ 2 = <b>%s</b>." % (n, n + 1, comma(n * (n + 1) // 2)), fmt=lambda z: comma(int(z)))
    if k == 1:
        m = r.randint(3, 10); return QN("What is the least number of moves for a Tower of Hanoi with %d discs?" % m, 2 ** m - 1, [2 ** m, 2 * m - 1, m * m, 2 ** (m - 1) - 1], "2<sup>%d</sup> − 1 = %s − 1 = <b>%s</b>." % (m, comma(2 ** m), comma(2 ** m - 1)), fmt=lambda z: comma(int(z)))
    if k == 2:
        m = r.randint(4, 30); it = r.choice(["cans", "oranges", "bricks", "pots", "boxes"])
        return QN("A shop stacks %s with 1 at the top, 2 in the next row, 3 in the next, and so on for %d rows. How many %s are there?" % (it, m, it), m * (m + 1) // 2, [m * m, m * (m + 1), m * (m - 1) // 2], "%d × %d ÷ 2 = <b>%d</b>." % (m, m + 1, m * (m + 1) // 2))
    if k == 3:
        m = r.randint(5, 40); return QN("Find the sum of the first %d odd numbers, 1 + 3 + 5 + …" % m, m * m, [m * (m + 1), m * (m + 1) // 2, (m + 1) ** 2, (m - 1) ** 2], "The first n odd numbers always make a square: %d² = <b>%s</b>." % (m, comma(m * m)), fmt=lambda z: comma(int(z)))
    a, b = sorted(r.sample(range(10, 80), 2)); s = lambda x: x * (x + 1) // 2
    if b - a < 5: return None
    return QN("Find %d + %d + … + %d (every whole number in between)." % (a + 1, a + 2, b), s(b) - s(a), [s(b), s(b) - s(a) + a, s(b) - s(a) - b, s(b - a)], "Sum to %d minus sum to %d: %s − %s = <b>%s</b>." % (b, a, comma(s(b)), comma(s(a)), comma(s(b) - s(a))), fmt=lambda z: comma(int(z)))


def sq_word(r):
    nm = P.pick(1) if False else r.choice(["Ananya", "Rohan", "Fatima", "Kabir", "Meena", "Vivaan"]); a, d, n = r.randrange(50, 600, 10), r.randrange(10, 120, 5), r.randint(5, 24); k = r.randint(0, 4)
    if k == 0: return QN("%s saves %s in the first month and %s more each month than the month before. How much is saved in month %d?" % (nm, rup(a), rup(d), n), a + (n - 1) * d, [a + n * d, a * n + d, (n - 1) * d], "%d + %d × %d = <b>%s</b>." % (a, n - 1, d, rup(a + (n - 1) * d)), fmt=lambda z: rup(int(z)))
    if k == 1:
        s, e = r.randint(12, 40), r.randint(1, 4); m = r.randint(6, 25)
        return QN("A hall has %d seats in row 1, and each row has %d more than the row in front. How many seats are in row %d?" % (s, e, m), s + (m - 1) * e, [s + m * e, s * m, s + m], "%d + %d × %d = <b>%d</b>." % (s, m - 1, e, s + (m - 1) * e))
    if k == 2:
        s, e = r.randint(15, 30) * 100, r.randint(2, 9) * 25; m = r.randint(4, 8)
        return QN("A cycle bought for %s loses %s of its value every year. What is its value after %d years?" % (rup(s * 4), rup(e * 2), m), s * 4 - m * e * 2, [s * 4 - (m - 1) * e * 2, s * 4 + m * e * 2, s * 4 - e * 2], "%s − %d × %d = <b>%s</b>." % (comma(s * 4), m, e * 2, rup(s * 4 - m * e * 2)), fmt=lambda z: rup(int(z)))
    if k == 3:
        f = r.choice([("a taxi fare that rises by ₹%d for every kilometre" % r.randint(12, 25), "AP"), ("money that grows by %d%% of itself every year" % r.randint(4, 12), "GP"), ("a rope cut in half again and again", "GP"), ("a staircase whose steps are each %d cm higher than the last" % r.randint(14, 19), "AP"), ("a paper folded so that its layers double each time", "GP"), ("a wage that goes up by ₹%d every year" % (r.randint(5, 30) * 100), "AP"), ("a message each person passes to %d new people" % r.randint(2, 5), "GP"), ("a tank that loses %d litres every minute" % r.randint(3, 30), "AP")])
        return q4("What kind of sequence do you get from %s?" % f[1 - 1], "An arithmetic progression" if f[1] == "AP" else "A geometric progression", ["A geometric progression" if f[1] == "AP" else "An arithmetic progression", "A sequence of square numbers", "Neither an AP nor a GP"], "The same number is %s each time." % ("added or taken away" if f[1] == "AP" else "used to multiply"))
    x = r.randint(3, 12); return QN("%s does %d push-ups on day 1 and adds %d every day. On which day does %s first do %d?" % (nm, x + 5, x, nm, x + 5 + (n - 1) * x), n, [n - 1, n + 1, n + 3], "(%d − %d) ÷ %d = %d steps after day 1, so day <b>%d</b>." % (x + 5 + (n - 1) * x, x + 5, x, n - 1, n))


# ------------------------------------------------------------------ propositions and converses
CV = [("a number", "it", "is divisible by 6", "is divisible by 3", False, "9 is divisible by 3 but not by 6"), ("a quadrilateral", "it", "is a square", "has four equal sides", False, "a rhombus that leans has four equal sides"),
      ("two angles", "they", "form a linear pair", "add up to 180°", False, "110° and 70° in two different triangles are not a linear pair"), ("a triangle", "it", "is equilateral", "is isosceles", False, "a triangle with sides 5, 5 and 3 is isosceles only"),
      ("a triangle", "it", "has two equal sides", "has two equal angles", True, ""), ("a quadrilateral", "it", "is a parallelogram", "has equal opposite sides", True, ""), ("a number", "it", "ends in 0", "is divisible by 5", False, "25 is divisible by 5 but ends in 5"),
      ("two lines", "they", "are parallel", "make equal corresponding angles with a transversal", True, ""), ("a quadrilateral", "it", "is a rectangle", "has equal diagonals", False, "some trapeziums have equal diagonals"),
      ("two triangles", "they", "are congruent", "have equal areas", False, "right triangles with short sides 2, 6 and 3, 4 both have area 6"), ("a number", "it", "is a multiple of 10", "is even", False, "4 is even but not a multiple of 10"),
      ("a chord", "it", "is a diameter", "passes through the centre", True, ""), ("two angles", "they", "are vertically opposite", "are equal", False, "two equal angles can lie in different figures"), ("a quadrilateral", "it", "is a rhombus", "has diagonals that meet at right angles", False, "a kite also has diagonals at right angles"),
      ("two numbers", "they", "are both odd", "have an even sum", False, "2 and 4 have an even sum but are not odd"), ("two numbers", "they", "are both even", "have an even product", False, "3 × 2 = 6 is even but 3 is odd"), ("a quadrilateral", "it", "is cyclic", "has opposite angles that add up to 180°", True, ""),
      ("a city", "it", "is Lucknow", "is in Uttar Pradesh", False, "Kanpur is in Uttar Pradesh too"), ("a number", "it", "is divisible by 4", "is even", False, "6 is even but not divisible by 4"), ("a triangle", "it", "has three equal angles", "has three equal sides", True, ""),
      ("a whole number", "it", "is divisible by 9", "has a digit sum divisible by 9", True, ""), ("a triangle", "it", "has a right angle", "has two acute angles", False, "a triangle with angles 70°, 60° and 50° has no right angle"), ("a quadrilateral", "it", "is a square", "is a rectangle", False, "a 3 by 5 rectangle is not a square"),
      ("two circles", "they", "have equal radii", "have equal areas", True, ""), ("a number", "it", "is a perfect square and even", "is divisible by 4", False, "8 is divisible by 4 but is not a perfect square")]


def cap(s): return s[0].upper() + s[1:]


def neg(v):
    """is cyclic -> is not cyclic; has two equal sides -> does not have two equal sides"""
    for a, b in (("is ", "is not "), ("are ", "are not "), ("has ", "does not have "), ("ends ", "does not end "), ("passes ", "does not pass ")):
        if v.startswith(a): return b + v[len(a):]
    return "do not " + v


def pc_conv(r):
    s, pn, p, q, c, ex = r.choice(CV); k = r.randint(0, 3)
    st, cv = "If %s %s, then %s %s." % (s, p, pn, q), "If %s %s, then %s %s." % (s, q, pn, p)
    if k == 0:
        return q4("What is the converse of this statement? “%s”" % st, cv, ["If %s %s, then %s %s." % (s, neg(p), pn, neg(q)), "If %s %s, then %s %s." % (s, neg(q), pn, neg(p)), "If %s %s, then %s %s." % (s, p, pn, neg(q))], "The converse swaps the two parts: <b>%s</b>" % cv)
    if k == 1: return q4("“%s” is true. What about its converse?" % st, "The converse is %s" % ("also true" if c else "false"), ["The converse is %s" % ("false" if c else "also true"), "A converse is always true", "A converse is always false"], "Converse: %s " % cv + ("This can be proved too, so it is <b>true</b>." if c else "It is <b>false</b>: %s." % ex))
    if k == 2 and not c:
        w = r.sample([x[5] for x in CV if x[5] and x[0] != s], 3); return q4("Which counterexample shows that the converse of “%s” is false?" % st, cap(ex), [cap(x) for x in w], "The converse is “%s” This case breaks it." % cv)
    return q4("In “%s”, which part is the hypothesis (what is given)?" % st, cap("%s %s" % (s, p)), [cap("%s %s" % (pn, q)), "The whole statement", "The word then"], "The part after “if” is given: <b>%s %s</b>. The part after “then” is the conclusion." % (s, p))


def pc_num(r):
    k = r.randint(0, 5); n, m = r.randint(2, 12), r.randint(2, 9)
    if k == 0:
        a = m * n; d = r.randint(2, 6); big = m * d
        cx = next((m * t for t in range(1, 60) if (m * t) % big), None); w = [big, 2 * big, 3 * big]
        return QN("Claim: “If a number is divisible by %d, it is divisible by %d.” Which number is a counterexample?" % (m, big), cx + big * n, [w[0], w[1] + big * n, 3 * big * n], "%d ÷ %d is exact, but %d ÷ %d leaves a remainder: <b>%d</b> breaks the claim." % (cx + big * n, m, cx + big * n, big, cx + big * n), near=(big * 5,))
    if k == 1:
        a = r.randint(35, 80); return QN("In triangle ABC, AB = AC and ∠B = %d°. Find ∠A." % a, 180 - 2 * a, [a, 180 - a, F(180 - a, 2)], "Equal sides give equal angles: ∠C = %d°. ∠A = 180° − 2 × %d° = <b>%d°</b>." % (a, a, 180 - 2 * a), unit="°")
    if k == 2:
        a = r.randint(20, 80); return QN("In triangle PQR, ∠P = %d° and ∠Q = %d°. PR = %d cm. Which length is QR?" % (a, a, n + 3), n + 3, [2 * (n + 3), n + 4, F(n + 3, 2)], "Equal angles have equal opposite sides (this is a converse). QR is opposite P and PR is opposite Q: <b>%d cm</b>." % (n + 3), unit=" cm")
    if k == 3:
        a = r.randint(40, 140)
        if a == 90: return None
        return q4("A transversal cuts two lines. The corresponding angles are %d° and %d°. What can you say about the lines?" % (a, a), "They are parallel", ["They meet on the left", "They are perpendicular", "Nothing can be said"], "The converse of the corresponding angles result: equal corresponding angles mean <b>parallel lines</b>.")
    if k == 4:
        t = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41), (20, 21, 29)]); s = r.randint(1, 6); u = [s * v for v in t]; ok_ = r.random() < 0.5
        if not ok_: u[2] += r.choice([1, 2, -1])
        if u[2] <= u[1]: return None
        return q4("Is a triangle with sides %d cm, %d cm and %d cm right-angled?" % tuple(u), ("Yes, because %d² + %d² = %d²" if ok_ else "No, because %d² + %d² is not %d²") % tuple(u), [("No, because %d² + %d² is not %d²" if ok_ else "Yes, because %d² + %d² = %d²") % tuple(u), "Yes, because %d + %d is more than %d" % tuple(u), "No, because its three sides are different"], "%s + %s = %s and %d² = %s. The converse of the Baudhayana–Pythagoras theorem decides it." % (comma(u[0] ** 2), comma(u[1] ** 2), comma(u[0] ** 2 + u[1] ** 2), u[2], comma(u[2] ** 2)))
    a = r.randint(60, 120); b = r.choice([180 - a, 180 - a, 180 - a + r.choice([5, 10, -5])]); yes = a + b == 180
    return q4("In quadrilateral ABCD, ∠A = %d° and ∠C = %d°. Can a circle pass through all four corners?" % (a, b), "Yes, because ∠A + ∠C = 180°" if yes else "No, because ∠A + ∠C is not 180°", ["No, because ∠A and ∠C are not equal" if a != b else "No, because all angles must be equal", "Yes, a circle passes through any four points", "It cannot be known without ∠B"], "%d° + %d° = %d°. Opposite angles add up to 180° exactly when the quadrilateral is cyclic." % (a, b, a + b))


def pc_congr(r):
    k = r.randint(0, 5); a, b, c = r.randint(4, 12), r.randint(4, 12), r.randint(30, 80); t = r.choice([("ABC", "PQR"), ("DEF", "XYZ"), ("KLM", "RST")]); A, B_ = t
    if a == b: return None
    s = lambda T_, i, j: T_[i] + T_[j]
    R1 = {"SAS": "%s = %s = %d cm, ∠%s = ∠%s = %d°, %s = %s = %d cm" % (s(A, 0, 1), s(B_, 0, 1), a, A[1], B_[1], c, s(A, 1, 2), s(B_, 1, 2), b), "ASA": "∠%s = ∠%s = %d°, %s = %s = %d cm, ∠%s = ∠%s = %d°" % (A[0], B_[0], c, s(A, 0, 1), s(B_, 0, 1), a, A[1], B_[1], 100 - c),
          "SSS": "%s = %s = %d cm, %s = %s = %d cm, %s = %s = %d cm" % (s(A, 0, 1), s(B_, 0, 1), a, s(A, 1, 2), s(B_, 1, 2), b, s(A, 0, 2), s(B_, 0, 2), max(a, b) + 1), "RHS": "∠%s = ∠%s = 90°, %s = %s = %d cm, %s = %s = %d cm" % (A[1], B_[1], s(A, 0, 2), s(B_, 0, 2), max(a, b) + 3, s(A, 0, 1), s(B_, 0, 1), min(a, b)),
          "AAS": "∠%s = ∠%s = %d°, ∠%s = ∠%s = %d°, %s = %s = %d cm" % (A[0], B_[0], c, A[1], B_[1], 100 - c, s(A, 1, 2), s(B_, 1, 2), a)}
    if k <= 3:
        n = r.choice(sorted(R1)); w = [x for x in R1 if x != n and not (n in ("ASA", "AAS") and x in ("ASA", "AAS"))]; r.shuffle(w)
        return q4("In triangles %s and %s, %s. Which condition proves them congruent?" % (A, B_, R1[n]), n, w[:3], "The equal parts in order match <b>%s</b>." % n)
    if k == 4: return q4("In triangles %s and %s, %s = %s = %d cm, %s = %s = %d cm and ∠%s = ∠%s = %d°. Are they surely congruent?" % (A, B_, s(A, 0, 1), s(B_, 0, 1), a + 6, s(A, 1, 2), s(B_, 1, 2), int((a + 6) * .643) + 2, A[0], B_[0], 40), "No, the angle is not between the two sides", ["Yes, by SAS", "Yes, by SSA", "Yes, because three parts are equal"], "Two sides and an angle that is not between them (SSA) can fit two different triangles, so this is <b>not enough</b>.")
    return q4("Three angles of triangle %s are %d°, %d° and %d°, the same as in triangle %s. Are they surely congruent?" % (A, c, 100 - c, 80, B_), "No, they may have different sizes", ["Yes, by AAA", "Yes, by ASA", "Yes, equal angles mean equal sides"], "Equal angles give the same shape. Without one equal side the size is not fixed, so they need <b>not</b> be congruent.")


def pc_proof(r):
    B = [("What is a proposition in mathematics?", "A statement that is either true or false", ["A question that needs an answer", "A figure drawn with a compass", "A rule that is never proved"]), ("How many counterexamples are needed to show that a general statement is false?", "One", ["Two", "Ten", "All of them"]),
         ("Can a general statement be proved by checking 100 examples?", "No, the next case may fail", ["Yes, 100 is enough", "Yes, if the examples are large", "Yes, if a computer checks them"]), ("Which is a proposition?", "The sum of two odd numbers is even.", ["Find the sum of 5 and 7.", "Is 7 a prime number?", "Draw a triangle ABC."]),
         ("What is an axiom?", "A statement accepted without proof", ["A statement that has been proved", "A statement that is false", "A statement with a counterexample"]), ("What is a theorem?", "A statement that has been proved", ["A statement accepted without proof", "A guess from a few examples", "A definition of a new word"]),
         ("A statement and its converse are both true. How can they be joined?", "With “if and only if”", ["With “either, or”", "With “neither, nor”", "With “except when”"]), ("What is a statement called while people believe it but nobody has proved it?", "A conjecture", ["An axiom", "A corollary", "A definition"]),
         ("What does a proof by contradiction begin with?", "Supposing that the statement is false", ["Checking a few examples", "Measuring the figure", "Writing the converse"]), ("Why is a careful drawing not a proof?", "It shows only one case", ["It is always wrong", "It uses a ruler", "It has no labels"])]
    if r.random() < 0.45: q, a, w = r.choice(B); return q4(q, a, w, "<b>%s</b> is correct." % a.rstrip("."))
    k = r.randint(0, 3); n = r.randint(2, 40)
    if k == 0: return q4("To prove that the sum of two odd numbers is even, which form should the odd numbers take (they may be %d and %d or any others)?" % (2 * n + 1, 2 * n + 7), "2m + 1 and 2n + 1", ["2m + 1 and 2m + 1", "%d and %d" % (2 * n + 1, 2 * n + 7), "m + 1 and n + 1"], "Two different letters cover every pair: 2m + 1 + 2n + 1 = 2(m + n + 1), which is even.")
    if k == 1: return QN("Claim: “n² + n + 41 is always prime.” It works for n = %d. What is its value there?" % (n % 39 + 1), (n % 39 + 1) ** 2 + (n % 39 + 1) + 41, [(n % 39 + 1) ** 2 + 41, (n % 39 + 1) * 3 + 41, ((n % 39 + 1) + 1) ** 2 + 41], "%d² + %d + 41 = <b>%s</b>, a prime. But n = 41 gives 41 × 43, so the claim is false." % (n % 39 + 1, n % 39 + 1, comma((n % 39 + 1) ** 2 + (n % 39 + 1) + 41)))
    if k == 2:
        p = r.choice([9, 15, 21, 25, 27, 33, 35, 39, 45, 49, 51, 55, 57, 63, 65, 69, 75, 77, 81, 85, 87, 91, 93, 95, 99]); o = r.sample([11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97], 3)
        f = next(x for x in (3, 5, 7) if p % x == 0); return QN("Claim: “Every odd number greater than 1 is prime.” Which number is a counterexample?", p, o, "%d = %d × %d is odd but not prime: <b>%d</b>." % (p, f, p // f, p), near=()) if True else None
    a = r.randint(2, 9); return q4("Claim: “For every number x, x² is greater than x.” Which value of x breaks it?", "x = 0.%d" % a, ["x = %d" % (a + 1), "x = −%d" % a, "x = %d.5" % (a + 1)], "0.%d² = %s, which is smaller than 0.%d." % (a, num(F(a * a, 100)), a))


# ------------------------------------------------------------------ data
def ud_mean(r):
    n = r.choice([5, 6, 7, 8]); lo = r.randint(5, 60); v = [lo + r.randint(0, 18) for _ in range(n)]; k = r.randint(0, 3); s = sorted(v); w = r.choice(["The marks of some students are", "The runs in some innings are", "The daily rainfall in mm was", "The heights of some seedlings in cm are", "The number of buses each day was"])
    l = ", ".join(map(str, v)); med = F(s[(n - 1) // 2] + s[n // 2], 2)
    if k == 0:
        if sum(v) % n and F(sum(v), n).denominator not in (2, 5): return None
        return QN("%s %s. Find the mean." % (w, l), F(sum(v), n), [med, F(sum(v), n - 1), s[-1] - s[0], F(s[0] + s[-1], 2)], "%d ÷ %d = <b>%s</b>." % (sum(v), n, num(F(sum(v), n))))  if F(sum(v), n - 1).denominator in (1, 2, 5) else None
    if k == 1: return QN("%s %s. Find the median." % (w, l), med, [v[n // 2], s[n // 2 - 1] if s[n // 2 - 1] != med else s[0], s[-1] - s[0], s[0]], "In order: %s. The middle is <b>%s</b>." % (", ".join(map(str, s)), num(med)))
    if k == 2:
        m = r.choice(v); u = sorted(v + [m, m]); c = [u.count(x) for x in set(u)]
        if c.count(max(c)) > 1: return None
        r.shuffle(u); return QN("%s %s. Find the mode." % (w, ", ".join(map(str, u))), m, [max(u), sorted(u)[len(u) // 2], min(u), u.count(m)], "%d comes %d times, more than any other value: <b>%d</b>." % (m, u.count(m), m))
    a = r.randint(10, 60); x = r.randint(1, 9); return QN("The mean of %d numbers is %d. One more number, %d, joins them. What is the new mean?" % (n, a, a + x * (n + 1)), a + x, [a + x * (n + 1), F(2 * a + x * (n + 1), 2), a + 1 if x > 1 else a - 1, a], "Total %d + %d = %d, shared by %d numbers: <b>%d</b>." % (n * a, a + x * (n + 1), n * a + a + x * (n + 1), n + 1, a + x))


def ud_weight(r):
    k = r.randint(0, 4); o = lambda v: F(v).denominator in (1, 2, 4, 5, 10, 20, 25)
    if k == 0:
        a, b = r.sample(range(40, 96), 2); p, q = r.sample([10, 15, 20, 25, 30, 35, 40, 45, 50], 2); m = F(a * p + b * q, p + q)
        if not o(m) or m == F(a + b, 2): return None
        return QN("Section A has %d students with mean mark %d. Section B has %d students with mean mark %d. Find the mean of both sections together." % (p, a, q, b), m, [F(a + b, 2), F(a * q + b * p, p + q) if o(F(a * q + b * p, p + q)) else a, max(a, b)], "(%d × %d + %d × %d) ÷ %d = %s ÷ %d = <b>%s</b>." % (p, a, q, b, p + q, comma(p * a + q * b), p + q, num(m)))
    if k == 1:
        a, b = r.sample(range(30, 100, 2), 2); w = r.choice([(80, 20), (70, 30), (60, 40), (75, 25), (90, 10)]); m = F(a * w[0] + b * w[1], 100)
        return QN("A final score gives %d%% weight to the written paper and %d%% to the project. A student gets %d in the paper and %d in the project (each out of 100). Find the weighted score." % (w[0], w[1], a, b), m, [F(a + b, 2), F(a * w[1] + b * w[0], 100), a], "%s × %d + %s × %d = <b>%s</b>." % (num(F(w[0], 100)), a, num(F(w[1], 100)), b, num(m)))
    if k == 2:
        a, b = r.sample(range(40, 200, 10), 2); p, q = r.randint(1, 9), r.randint(1, 9); m = F(a * p + b * q, p + q); th = r.choice(["dal", "rice", "tea leaves", "nuts", "sweets"])
        if p == q or not o(m): return None
        return QN("A shopkeeper mixes %d kg of %s at ₹%d a kg with %d kg at ₹%d a kg. What is the average price of 1 kg of the mix?" % (p, th, a, q, b), m, [F(a + b, 2), F(a * q + b * p, p + q) if o(F(a * q + b * p, p + q)) else max(a, b), min(a, b)], "(%d × %d + %d × %d) ÷ %d = %s ÷ %d = <b>₹%s</b>." % (p, a, q, b, p + q, comma(p * a + q * b), p + q, num(m)), fmt=lambda z: "₹" + num(z))
    if k == 3:
        v = sorted(r.sample(range(1, 12), 4)); f = [r.randint(1, 9) for _ in v]; m = F(sum(x * y for x, y in zip(v, f)), sum(f))
        if not o(m): return None
        return QN("Find the mean of the data in the table (value × frequency)." + table([["Value"] + [str(x) for x in v], ["Frequency"] + [str(x) for x in f]]), m, [F(sum(v), 4), F(sum(x * y for x, y in zip(v, f)), 4), F(sum(f), 4)], "%s = %d. %d ÷ %d = <b>%s</b>." % (" + ".join("%d × %d" % z for z in zip(v, f)), m * sum(f), m * sum(f), sum(f), num(m)))
    d = r.choice([12, 20, 24, 30, 36, 40, 60]); s1, s2 = r.sample([x for x in (10, 12, 15, 20, 24, 30, 40, 60) if d % x == 0] or [1, 2], 2) if len([x for x in (10, 12, 15, 20, 24, 30, 40, 60) if d % x == 0]) > 1 else (0, 0)
    if not s1: return None
    m = F(2 * d, 1) / (F(d, s1) + F(d, s2))
    if not o(m): return None
    return QN("A cyclist goes %d km at %d km/h and comes back at %d km/h. Find the average speed for the whole trip." % (d, s1, s2), m, [F(s1 + s2, 2), s1 + s2, min(s1, s2)], "Time: %s h + %s h. Average = total distance ÷ total time = %d ÷ %s = <b>%s km/h</b>." % (num(F(d, s1)), num(F(d, s2)), 2 * d, num(F(d, s1) + F(d, s2)), num(m)), unit=" km/h")


C3 = ["#1e8449", "#f4b942", "#5b9bd5"]


def stack_svg(names, rows, parts, full, ylab):
    W, H, L, B, top = 460, 280, 52, 225, 34; ym = 100 if full else 10 * -(-max(map(sum, rows)) // 10); st = 20 if full else (10 if ym <= 60 else 20)
    if not full: ym = st * -(-ym // st)
    o = []
    for v in range(0, ym + 1, st):
        y = B - (B - top) * v / ym; o += [line(L, y, W - 10, y, GRAY, 1), text(L - 6, y + 4, str(v) + ("%" if full else ""), 12, "end", INK, weight=400)]
    sl = (W - 10 - L) / len(names)
    for i, (n, w) in enumerate(zip(names, rows)):
        x = L + i * sl + sl * .22; c = 0; t = sum(w) if full else 1
        for j, v in enumerate(w):
            h = (B - top) * (v * 100 / t if full else v) / ym; y = B - (B - top) * (c * 100 / t if full else c) / ym - h; c += v
            o += ["<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s' stroke='#fff'/>" % (x, y, sl * .56, h, C3[j])]
            if h > 15: o.append(text(x + sl * .28, y + h / 2 + 4, (num(F(v * 100, t)) + "%") if full else str(v), 12, "middle", "#fff" if j == 0 else INK))
        o.append(text(x + sl * .28, B + 17, n, 12, "middle", INK, weight=400))
    for j, p in enumerate(parts): o += ["<rect x='%d' y='%d' width='12' height='12' fill='%s'/>" % (L + j * 125, 260, C3[j]), text(L + j * 125 + 17, 270, p, 12, "start", INK, weight=400)]
    o.append(text(L - 40, 18, ylab, 12, "start", INK, weight=700)); return svg_wrap(W, H, "".join(o), "Stacked bar graph")


SETS = [(["Class 6", "Class 7", "Class 8", "Class 9"], ["Walk", "Bus", "Cycle"], "Students"), (["Mon", "Tue", "Wed", "Thu"], ["Tea", "Milk", "Lassi"], "Cups sold"), (["Ganga", "Yamuna", "Kaveri", "Narmada"], ["Gold", "Silver", "Bronze"], "Medals"), (["April", "May", "June", "July"], ["Mango", "Banana", "Guava"], "Crates")]


def ud_stack(r):
    n, p, y = r.choice(SETS); rows = [[r.randint(6, 30) for _ in p] for _ in n]; k = r.randint(0, 4); i, j = r.randrange(4), r.randrange(3)
    if k <= 2:
        g = stack_svg(n, rows, p, False, y)
        if k == 0: return QN(g + "The stacked bar graph shows %s. What is the total for %s?" % (y.lower(), n[i]), sum(rows[i]), [max(rows[i]), sum(rows[i][:2]), sum(rows[i]) - 10, sum(rows[(i + 1) % 4])], "%s = <b>%d</b>." % (" + ".join(map(str, rows[i])), sum(rows[i])))
        if k == 1: return QN(g + "In the stacked bar graph, what is the total of %s for all four bars?" % p[j], sum(w[j] for w in rows), [sum(w[(j + 1) % 3] for w in rows), rows[i][j], sum(w[j] for w in rows) + 10], "%s = <b>%d</b>." % (" + ".join(str(w[j]) for w in rows), sum(w[j] for w in rows)))
        d = sorted((w[j] for w in rows), reverse=True)
        if d[0] == d[1]: return None
        b = max(range(4), key=lambda t: rows[t][j]); return q4(g + "In the stacked bar graph, which bar has the largest number for %s?" % p[j], n[b], [x for x in n if x != n[b]], "Compare the %s parts only, not the full bars: %d is the largest, in <b>%s</b>." % (p[j], rows[b][j], n[b]))
    tot = [r.choice([20, 40, 50, 80, 100]) for _ in n]; pc = []
    for _ in n:
        a, b = r.randrange(20, 55, 5), r.randrange(15, 40, 5); pc.append([a, b, 100 - a - b])
    rows = [[t * x // 100 if t * x % 100 == 0 else None for x in q] for t, q in zip(tot, pc)]
    if any(v is None for w in rows for v in w): return None
    g = stack_svg(n, rows, p, True, "Share of " + y.lower())
    if k == 3: return QN(g + "The 100%% stacked bar graph shows shares. %s has a total of %d. What number does the %s part stand for?" % (n[i], tot[i], p[j]), rows[i][j], [pc[i][j], tot[i] - rows[i][j], rows[i][j] * 2], "%d%% of %d = <b>%d</b>." % (pc[i][j], tot[i], rows[i][j]))
    return q4(g + "Two bars of this 100%% stacked bar graph have the same height. What does this say about the totals of %s and %s?" % (n[0], n[1]), "Nothing, every bar is 100%", ["The two totals are equal", "%s has the larger total" % n[0], "%s has the larger total" % n[1]], "In a 100% stacked bar graph every bar has the full height. It compares <b>shares</b>, not totals.")


def ud_choose(r):
    k = r.randint(0, 3)
    if k == 0:
        b = r.randint(8, 25) * 1000; v = [b + 500 * r.randint(0, 4) for _ in range(4)]; big = b * r.randint(6, 12)
        return q4("The monthly pay of five workers is %s and %s. Which average describes a usual worker best?" % (", ".join(rup(x) for x in v), rup(big)), "The median", ["The mean", "The range", "The largest value"], "One very large value pulls the mean up. The middle value, the <b>median</b>, is not moved by it.")
    if k == 1:
        s = r.randint(5, 8); return q4("A shoe shop sold sizes %d, %d, %d, %d, %d, %d today. Which average helps most when it orders new stock?" % (s, s + 1, s + 1, s + 1, s + 2, s + 3), "The mode", ["The mean", "The median", "The range"], "The shop needs the size that is sold most often, the <b>mode</b>: size %d." % (s + 1))
    if k == 2:
        n, m, x = r.randint(4, 9), r.randint(20, 80), r.randint(1, 12); return QN("The mean of %d numbers is %d. Every number is increased by %d. What is the new mean?" % (n, m, x), m + x, [m, m + n * x, m * x], "Every value moves by %d, so the balance point moves by %d too: <b>%d</b>." % (x, x, m + x))
    n, m = r.randint(4, 9), r.randint(20, 80); y = r.randint(5, 40); return QN("The mean of %d numbers is %d. One of them was written as %d instead of %d. What should the mean be?" % (n, m, y, y + 3 * n), m + 3, [m - 3, m + 3 * n, m], "The total goes up by %d. %d ÷ %d = 3, so the mean becomes <b>%d</b>." % (3 * n, 3 * n, n, m + 3))


# ------------------------------------------------------------------ algorithms
def steps(l): return "<ol>" + "".join("<li>%s</li>" % x for x in l) + "</ol>"


def al_follow(r):
    k = r.randint(0, 4)
    if k == 0:
        a, b, c, x = r.randint(2, 9), r.randint(1, 20), r.randint(2, 5), r.randint(1, 20)
        return QN("Follow the steps with the input %d. What is the output?" % x + steps(["Take the input.", "Multiply by %d." % a, "Add %d." % b, "Multiply by %d." % c, "Give the result."]), (a * x + b) * c, [a * x + b * c, a * (x + b) * c, a * x * c + b], "%d × %d = %d, + %d = %d, × %d = <b>%d</b>." % (x, a, a * x, b, a * x + b, c, (a * x + b) * c))
    if k == 1:
        x = r.choice([13, 11, 17, 19, 9, 6, 7, 10, 12, 14, 15, 18, 20, 21, 22, 23, 25, 26, 28, 30, 34, 36, 40, 42, 44, 48, 52]); n = 0; t = [x]
        while t[-1] != 1: t.append(t[-1] // 2 if t[-1] % 2 == 0 else 3 * t[-1] + 1)
        return QN("Collatz rule: if the number is even, halve it; if it is odd, multiply by 3 and add 1. How many steps take %d to 1?" % x, len(t) - 1, [len(t), len(t) - 2, max(t)], "%s: <b>%d steps</b>." % (" → ".join(map(str, t)), len(t) - 1))
    if k == 2:
        n = r.randint(100, 999999); s = str(n); d = sum(map(int, s)); return QN("Follow the steps with the input %s. What is the output?" % s + steps(["Write the digits.", "Add the digits.", "If the sum has more than one digit, add its digits again.", "Give the one-digit result."]), 1 + (n - 1) % 9, [d if d > 9 else 9, (n - 1) % 9 or 3, len(s)], "The digit sum of %s is %d, which leads to <b>%d</b>." % (s, d, 1 + (n - 1) % 9))
    if k == 3:
        n, s = r.randint(3, 9), r.randint(1, 9); d = r.randint(2, 9)
        return QN("What is the output?" + steps(["Set T = %d." % s, "Repeat %d times: add %d to T." % (n, d), "Give T."]), s + n * d, [s + (n - 1) * d, n * d, s + (n + 1) * d, (s + d) * n], "%d + %d × %d = <b>%d</b>." % (s, n, d, s + n * d))
    n = r.randint(3, 9); s = r.randint(1, 4); return QN("What is the output?" + steps(["Set P = %d." % s, "Repeat %d times: double P." % n, "Give P."]), s * 2 ** n, [s * 2 * n, s * 2 ** (n - 1), s * 2 ** (n + 1), s + 2 * n], "%d × 2<sup>%d</sup> = <b>%s</b>." % (s, n, comma(s * 2 ** n)), fmt=lambda z: comma(int(z)))


def al_euclid(r):
    g = r.randint(2, 30); a, b = g * r.randint(5, 40), g * r.randint(3, 30); k = r.randint(0, 3)
    if a < b: a, b = b, a
    h = math.gcd(a, b); t = []; x, y = a, b
    while y: t.append("%d = %d × %d + %d" % (x, y, x // y, x % y)); x, y = y, x % y
    if a == b or a % b == 0 or len(t) > 6: return None
    if k <= 1: return QN("Use Euclid’s algorithm to find the HCF of %d and %d." % (a, b), h, [a % b if a % b != h else h * 2, a * b // h, a - b, h * 2, 1], "%s. The last remainder that is not 0 is <b>%d</b>." % ("; ".join(t), h), near=(1, h))
    if k == 2: return QN("Euclid’s algorithm for the HCF of %d and %d starts with a division. What is the first remainder?" % (a, b), a % b, [a // b, a - b, h if h != a % b else b], "%s, so the remainder is <b>%d</b>." % (t[0], a % b))
    return QN("How many divisions does Euclid’s algorithm need for the HCF of %d and %d?" % (a, b), len(t), [len(t) - 1, len(t) + 1, h], "%s. That is <b>%d</b> division%s." % ("; ".join(t), len(t), "" if len(t) == 1 else "s"))


def al_sieve(r):
    k = r.randint(0, 4); pr_ = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** .5) + 1))]
    if k == 0:
        n = r.randint(30, 390); s = max(p for p in pr_ if p * p <= n); return QN("To find all primes up to %d with the sieve of Eratosthenes, up to which prime must you cross out multiples?" % n, s, [next((p for p in pr_ if p > s)), n // 2, max([p for p in pr_ if p < s] or [1])], "%d² = %d is not more than %d, but the next prime squared is. Stop at <b>%d</b>." % (s, s * s, n, s))
    if k == 1:
        n = r.randint(20, 100); p = r.choice([2, 3, 5, 7]); c = n // p - 1
        return QN("In a sieve of the numbers 2 to %d, you circle %d and cross out its other multiples. How many numbers are multiples of %d after %d itself?" % (n, p, p, p), c, [c + 1, c - 1, n // p + 2], "%d ÷ %d = %d multiples, less %d itself: <b>%d</b>." % (n, p, n // p, p, c))
    if k == 2:
        n = r.randint(20, 120); p = r.choice([x for x in range(n, n + 60) if x in pr_]); w = r.sample([x for x in range(n, n + 60) if x % 2 and x not in pr_], 3); return QN("Which number between %d and %d stays uncrossed in the sieve?" % (n, n + 60), p, w, "It is not a multiple of any smaller number, so <b>%d</b> is prime." % p, near=())
    if k == 3:
        n = r.randint(40, 250); return QN("How many steps does it take to check whether %d is prime if you divide only by primes whose square is not more than %d? Count the primes to try." % (n, n), sum(p * p <= n for p in pr_), [sum(p <= n // 2 for p in pr_), sum(p * p <= n for p in pr_) + 1, sum(p * p <= n for p in pr_) - 1], "Try %s: <b>%d</b> primes." % (", ".join(str(p) for p in pr_ if p * p <= n), sum(p * p <= n for p in pr_)))
    n = r.randint(10, 60); s = [p for p in pr_ if p <= n]; return QN("How many primes are there up to %d?" % n, len(s), [len(s) + 1, len(s) - 1, len(s) + 2], "%s: <b>%d</b>. (1 is not a prime.)" % (", ".join(map(str, s)), len(s)))


def al_root(r):
    k = r.randint(0, 2); n = r.choice([x for x in range(5, 150) if math.isqrt(x) ** 2 != x]); a = r.choice([math.isqrt(n), math.isqrt(n) + 1])
    if k == 0:
        v = (F(a) + F(n, a)) / 2
        if v.denominator not in (1, 2, 4, 5, 8, 10, 20): return None
        return QN("To find √%d, start with the guess %d and take the average of the guess and %d ÷ guess. What is the next guess?" % (n, a, n), v, [F(n, a) if F(n, a).denominator in (1, 2, 4, 5, 8, 10) else a, F(a + n, 2), v + F(1, 2)], "(%d + %s) ÷ 2 = <b>%s</b>." % (a, num(F(n, a)) if F(n, a).denominator in (1, 2, 4, 5, 8, 10) else "%d/%d" % (n, a), num(v)))
    if k == 1:
        t = r.randint(8, 1000); m = math.ceil(math.log2(t + 1)); return QN("A number from 1 to %s is hidden. Each guess is answered “higher”, “lower” or “correct”. You always guess the middle. How many guesses are always enough?" % comma(t), m, [t // 2, m + 2, m - 2], "Each guess halves what is left, and 2<sup>%d</sup> = %s is the first power of 2 above %s: <b>%d</b>." % (m, comma(2 ** m), comma(t), m), fmt=lambda z: comma(int(z)))
    s = math.isqrt(n); return q4("Between which two whole numbers does √%d lie?" % n, "%d and %d" % (s, s + 1), ["%d and %d" % (s - 1, s), "%d and %d" % (s + 1, s + 2), "%d and %d" % (n // 2, n // 2 + 1) if n // 2 not in (s, s - 1, s + 1) else "%d and %d" % (n, n + 1)], "%d² = %d and %d² = %d, so √%d is between <b>%d and %d</b>." % (s, s * s, s + 1, (s + 1) ** 2, n, s, s + 1))


def al_words(r):
    B = [("What is an algorithm?", "A finite list of clear steps that solves a task", ["A formula that is always short", "A machine that does sums", "A guess that is often right"]), ("Which is NOT needed in every algorithm?", "A computer", ["Clear steps", "An end", "A result"]),
         ("Where does the word “algorithm” come from?", "The name of the scholar al-Khwarizmi", ["The Greek word for number", "The name of a computer", "The Latin word for tree"]), ("Which way of multiplying works by doubling one number and halving the other?", "Doubling and halving", ["Long division", "The sieve", "Prime factorisation"]),
         ("Two algorithms give the same answer. What makes one better?", "It needs fewer steps", ["It has a longer name", "It uses larger numbers", "It was found later"]), ("What does “repeat until the remainder is 0” describe?", "A loop with a stopping rule", ["A single step", "A choice with no end", "A definition"]),
         ("What happens if a loop has no stopping rule that is ever met?", "It never ends", ["It gives 0", "It ends after ten turns", "It gives the right answer sooner"]), ("Which Indian mathematician described the pulveriser (kuttaka) method for equations in whole numbers?", "Aryabhata", ["Euclid", "Descartes", "Euler"])]
    if r.random() < 0.3: q, a, w = r.choice(B); return q4(q, a, w, "<b>%s</b> is correct." % a)
    a, b = r.randint(11, 63), r.randint(12, 60); k = r.randint(0, 1); rows = []; x, y = a, b
    while x: rows.append((x, y)); x, y = x // 2, y * 2
    ad = [q for p, q in rows if p % 2]
    if k == 0: return QN("Multiply %d × %d by doubling and halving: halve %d (drop remainders) and double %d. Which numbers in the second column are added when the first is odd? Give their sum." % (a, b, a, b), a * b, [a * b - ad[0], a * b + b, rows[-1][1]], "%s = <b>%s</b>." % (" + ".join(map(str, ad)), comma(a * b)), fmt=lambda z: comma(int(z)))
    return QN("In doubling and halving for %d × %d, you halve %d until you reach 1, dropping remainders. How many rows does the table have?" % (a, b, a), len(rows), [len(rows) - 1, len(rows) + 1, len(ad) if len(ad) not in (len(rows), len(rows) - 1) else len(rows) + 2], "%s: <b>%d</b> rows." % (" → ".join(str(p) for p, _ in rows), len(rows)))


SRC = " (summary of the CBSE Class IX Mathematics syllabus 2026-27)"
U = {
 "introduction-to-linear-polynomials": (13, "II", 2, "Introduction to Linear Polynomials: Growth, Decay and y = ax + b", "linear polynomials",
  "Definition and degree of a polynomial, terms and coefficients; linear polynomials and their uses; linear patterns; modelling linear growth and linear decay; visualising linear relationships; slope and y-intercept of y = ax + b" + SRC,
  "Class 9 linear polynomials worksheet (Ganita Manjari Chapter 2): degree, value, linear patterns, growth and decay, slope and intercept of y = ax + b. 100 questions with answers.",
  "Equal steps in x, equal steps in y", "In y = ax + b, a is the change for each step and b is the starting value.",
  "<p>A <b>linear polynomial</b> such as 15x + 40 has 1 as its highest power of x. When x goes up by 1, its value always changes by the same amount.</p><p>In <b>y = ax + b</b>, b is where you start (the value at x = 0) and a is the change for every step of x. If a is positive the quantity grows. If a is negative it decays.</p><p>On a graph, a is the <b>slope</b> and b is the <b>y-intercept</b>.</p>",
  [("A taxi charges ₹40 to start and ₹15 for each kilometre. What is the fare for 8 km?", ["y = 15x + 40", "15 × 8 + 40 = 120 + 40"], "₹160"), ("A tank holds 500 litres and loses 20 litres a minute. When are 300 litres left?", ["500 − 20x = 300", "20x = 200"], "After 10 minutes")],
  ["Swapping the start and the rate: y = 40x + 15 for the taxi.", "Adding a and b first and then multiplying: (15 + 40) × 8.", "Calling y = 5 − 2x a growing quantity because it has a 5 in front."],
  [("What makes a polynomial linear?", "Its highest power of the variable is 1, so it can be written as ax + b with a not equal to 0."), ("What do a and b mean in y = ax + b?", "b is the value at x = 0, and a is how much y changes when x goes up by 1."), ("What is linear decay?", "A quantity that falls by the same amount in every step, such as a candle that burns 12 mm every hour.")],
  [("Polynomials and their degree", [(lp_name, 20)]), ("Values of a linear polynomial", [(lp_value, 20)]), ("Linear patterns", [(lp_pattern, 20)]), ("Growth and decay", [(lp_model, 20)]), ("Slope and intercept", [(lp_line, 20)])]),
 "exploring-algebraic-identities": (14, "II", 4, "Exploring Algebraic Identities: Squares, Cubes and Factorisation", "algebraic identities",
  "Revisiting algebraic identities and visualising them with geometric models; factorisation using identities; more identities and their uses; factorising quadratic expressions with and without algebra tiles; finding new identities; simplifying rational expressions" + SRC,
  "Class 9 algebraic identities worksheet (Ganita Manjari Chapter 4): squares, cubes, algebra tiles, factorisation and rational expressions. 100 questions with answers.",
  "(a + b)² = a² + 2ab + b²", "a² − b² = (a + b)(a − b), and x² + (a + b)x + ab = (x + a)(x + b).",
  "<p>An <b>identity</b> is an equation that is true for every value of its letters. You can see (a + b)² in a square of side a + b: one a², one b² and <b>two</b> rectangles ab.</p><p>Read from left to right, an identity expands. Read from right to left, it <b>factorises</b>.</p><p>To factorise x² + 7x + 12, look for two numbers with product 12 and sum 7: they are 3 and 4.</p>",
  [("Find 103 × 97.", ["(100 + 3)(100 − 3) = 100² − 3²", "10,000 − 9"], "9,991"), ("Simplify (x² + 7x + 12) ÷ (x + 3).", ["x² + 7x + 12 = (x + 3)(x + 4)", "Cancel the common factor x + 3"], "x + 4, for x ≠ −3")],
  ["Writing (a + b)² = a² + b². The two rectangles ab are missing.", "Writing the last term of (a − b)² as −b². A square is never negative.", "Cancelling a term instead of a factor in a fraction."],
  [("What is an algebraic identity?", "An equation that is true for all values of the letters, for example (a − b)² = a² − 2ab + b²."), ("What is (a + b)³?", "a³ + 3a²b + 3ab² + b³."), ("How do algebra tiles show factorisation?", "One x² tile, strips of area x and unit squares are placed as a rectangle. Its two sides are the two factors.")],
  [("Expanding with identities", [(id_expand, 20)]), ("Algebra tiles and squares", [(id_tiles, 20)]), ("Numbers with identities", [(id_num, 20)]), ("Factorising", [(id_factor, 20)]), ("Cubes and rational expressions", [(id_more, 20)])]),
 "area-and-perimeter": (15, "VI", 6, "Measuring Space: Perimeter and Area of Circles, Sectors and Polygons", "perimeter and area",
  "Perimeter of shapes and of a circle; introduction to π and its irrationality; length of an arc; area of rectangles, parallelograms and triangles, Heron's formula; squaring a rectangle as in the Baudhayana Sulbasutra; area of a circle and of a sector; Brahmagupta's formula for a cyclic 4-gon" + SRC,
  "Class 9 perimeter and area worksheet (Ganita Manjari Chapter 6): circles, arcs, sectors, Heron’s and Brahmagupta’s formulas. 100 questions with answers.",
  "C = 2πr, A = πr²", "A sector of angle θ is θ/360 of the whole circle.",
  "<p>The distance round a circle divided by its diameter is always the same number, <b>π</b>. It is irrational. 22/7 and 3.14 are only close to it.</p><p><b>Circumference</b> = 2πr and <b>area</b> = πr². For a sector of angle θ, take θ/360 of each.</p><p><b>Heron’s formula</b>: with s = half the perimeter, the area of a triangle is √(s(s − a)(s − b)(s − c)). <b>Brahmagupta’s formula</b> does the same for a cyclic quadrilateral: √((s − a)(s − b)(s − c)(s − d)).</p>",
  [("Find the area of a sector of radius 14 cm and angle 90° (π = 22/7).", ["90/360 = 1/4", "1/4 × 22/7 × 14 × 14 = 1/4 × 616"], "154 cm²"), ("A triangle has sides 13 m, 14 m and 15 m. Find its area.", ["s = 42 ÷ 2 = 21", "√(21 × 8 × 7 × 6) = √7,056"], "84 m²")],
  ["Using the diameter in πr².", "Giving the arc as the perimeter of a sector. The two radii belong to it too.", "Using s as the whole perimeter in Heron’s formula."],
  [("Is π equal to 22/7?", "No. π is irrational and 22/7 is a fraction that is close to it: 3.1428… and 3.1415…"), ("When can Brahmagupta’s formula be used?", "Only for a cyclic quadrilateral, one whose four corners lie on a circle. With d = 0 it becomes Heron’s formula."), ("What is the perimeter of a sector?", "The arc plus two radii.")],
  [("Circumference and area of a circle", [(ap_circle, 20)]), ("Triangles, parallelograms and paths", [(ap_poly, 20)]), ("Arcs and sectors", [(ap_arc, 20)]), ("Heron and Brahmagupta", [(ap_heron, 20)]), ("Rings, tracks and scaling", [(ap_ring, 20)])]),
 "introduction-to-probability": (16, "VII", 7, "Introduction to Probability: The Mathematics of Maybe", "introduction to probability",
  "The concept of probability and randomness; the probability scale; empirical probability from experiments and statistical data; theoretical probability, sample space and events; tree diagrams and tables" + SRC,
  "Class 9 introduction to probability worksheet (Ganita Manjari Chapter 7): the probability scale, experiments, sample space, tables and tree diagrams. 100 questions with answers.",
  "Probability goes from 0 to 1", "Favourable outcomes ÷ all outcomes, when all are equally likely.",
  "<p>A <b>probability</b> is a number from 0 (impossible) to 1 (certain).</p><p><b>Empirical</b> probability comes from doing: number of times it happened ÷ number of trials. <b>Theoretical</b> probability comes from counting: favourable outcomes ÷ all outcomes in the <b>sample space</b>, when all are equally likely.</p><p>With many trials the empirical value comes close to the theoretical one.</p>",
  [("A bag has 3 red and 5 blue balls. What is the probability of red?", ["3 favourable outcomes out of 3 + 5 = 8"], "3/8"), ("Two coins are tossed. What is the probability of exactly one head?", ["Sample space: HH, HT, TH, TT", "HT and TH: 2 out of 4"], "1/2")],
  ["Writing red : blue = 3/5 in place of red out of all = 3/8.", "Thinking that tails is “due” after five heads.", "Counting HT and TH as one outcome."],
  [("What is the difference between empirical and theoretical probability?", "Empirical probability is found from an experiment. Theoretical probability is found by counting equally likely outcomes."), ("What is a sample space?", "The set of all possible outcomes. For one die it is 1, 2, 3, 4, 5, 6."), ("How does a tree diagram help?", "Each branch is one choice. Following the branches lists every outcome without missing any.")],
  [("The probability scale", [(pb_scale, 16), (pb_words, 4)]), ("Probability from experiments", [(pb_emp, 20)]), ("Counting outcomes", [(pb_theo, 20)]), ("Cards, letters and bags", [(pb_theo, 16), (pb_words, 4)]), ("Tables and tree diagrams", [(pb_tree, 20)])]),
 "sequences-and-progressions": (17, "II", 8, "Sequences and Progressions: AP, GP and Patterns", "sequences and progressions",
  "Introduction to sequences; explicit and recursive rules; arithmetic progressions, nth term and practical contexts; sum of the first n natural numbers; geometric progressions, nth term and practical contexts; geometric progressions in fractals; the Tower of Hanoi" + SRC,
  "Class 9 sequences and progressions worksheet (Ganita Manjari Chapter 8): explicit and recursive rules, AP, GP, fractals and Tower of Hanoi. 100 questions with answers.",
  "AP: add d. GP: multiply by r.", "nth term: a + (n − 1)d or arⁿ⁻¹.",
  "<p>A <b>sequence</b> is a list of numbers in order. An <b>explicit rule</b> gives any term at once. A <b>recursive rule</b> gives the first term and says how to get from one term to the next.</p><p><b>AP</b>: add the same number d each time. Term n is a + (n − 1)d, because there are n − 1 steps after the first term.</p><p><b>GP</b>: multiply by the same number r each time. Term n is a × r<sup>n − 1</sup>.</p><p>1 + 2 + … + n = n(n + 1)/2.</p>",
  [("Find term 20 of 5, 9, 13, …", ["d = 4, so 19 steps of 4", "5 + 19 × 4 = 5 + 76"], "81"), ("Find term 6 of 3, 6, 12, …", ["r = 2, so 5 steps", "3 × 2<sup>5</sup> = 3 × 32"], "96")],
  ["Using n steps in place of n − 1: 5 + 20 × 4 = 85.", "Adding in a GP because the first two terms look like an AP.", "Writing a recursive rule without the first term."],
  [("What is the difference between an AP and a GP?", "In an AP the same number is added every time. In a GP every term is multiplied by the same number."), ("What is a recursive rule?", "A rule that gives each term from the one before, for example t₁ = 5 and tₙ = tₙ₋₁ + 4."), ("How many moves does the Tower of Hanoi need?", "For n discs the least number is 2 to the power n, minus 1: 7 moves for 3 discs, 31 moves for 5 discs.")],
  [("Finding the pattern", [(sq_basic, 20)]), ("Explicit and recursive rules", [(sq_rule, 20)]), ("Sums and the Tower of Hanoi", [(sq_sum, 20)]), ("Geometric progressions and fractals", [(sq_gp, 20)]), ("Progressions in real life", [(sq_word, 20)])]),
 "propositions-and-their-converses": (18, "IV", 9, "Propositions and Their Converses: If, Then and Counterexamples", "propositions and converses",
  "Theorems on triangles; propositions and their converses; counterexamples which show that some converses are false; congruence of triangles by SAS, SSS, ASA, RHS and AAS; why SSA is not valid in general; application problems" + SRC,
  "Class 9 propositions and converses worksheet (Ganita Manjari Chapter 9): converse, counterexample, congruence and proof. 100 questions with answers.",
  "A true statement can have a false converse", "The converse of “if p, then q” is “if q, then p”. Test it on its own.",
  "<p>A <b>proposition</b> is a statement that is true or false. Many have the form <b>if p, then q</b>: p is what is given and q is what follows.</p><p>The <b>converse</b> swaps the parts: if q, then p. It is a new statement and needs its own proof.</p><p>One <b>counterexample</b> is enough to show that a statement is false. No number of examples proves that it is true.</p>",
  [("Is the converse of “If a number is divisible by 6, then it is divisible by 3” true?", ["Converse: if a number is divisible by 3, then it is divisible by 6", "Try 9: it is divisible by 3 but not by 6"], "No, 9 is a counterexample"), ("In triangle PQR, ∠P = ∠Q and PR = 7 cm. Find QR.", ["Equal angles have equal opposite sides", "PR is opposite Q, and QR is opposite P"], "7 cm")],
  ["Taking the converse as true because the statement is true.", "Using SSA to prove congruence. The angle must be between the two sides.", "Calling five examples a proof."],
  [("What is the converse of a statement?", "For “if p, then q” it is “if q, then p”."), ("What is a counterexample?", "One case that fits the first part of a statement but not the second. It shows that the statement is false."), ("Why does SSA not prove congruence?", "With two sides and an angle that is not between them, the third corner can often lie in two places, so two different triangles fit.")],
  [("Statements and proof", [(pc_proof, 20)]), ("Writing the converse", [(pc_conv, 20)]), ("Counterexamples and true converses", [(pc_conv, 10), (pc_num, 10)]), ("Congruent triangles", [(pc_congr, 20)]), ("Using a statement or its converse", [(pc_num, 20)])]),
 "understanding-data": (19, "VII", 10, "Understanding Data: Averages, Weighted Means and Stacked Bars", "understanding data",
  "Graphical representation of data; measures of central tendency (mean, median and mode); weighted averages; stacked bar graphs and 100% stacked bar graphs" + SRC,
  "Class 9 understanding data worksheet (Ganita Manjari Chapter 10): mean, median, mode, weighted averages and stacked bar graphs. 100 questions with answers.",
  "Large groups count more", "Weighted mean = sum of (value × weight) ÷ sum of the weights.",
  "<p>The <b>mean</b> shares the total equally. The <b>median</b> is the middle value in order. The <b>mode</b> is the value that comes most often.</p><p>When groups have different sizes, the mean of the means is wrong. Use a <b>weighted average</b>: multiply each value by its weight, add, and divide by the sum of the weights.</p><p>A <b>stacked bar graph</b> shows parts and totals. A <b>100% stacked bar graph</b> shows only shares: every bar has the same height.</p>",
  [("20 students have mean 60 and 30 students have mean 70. Find the mean of all 50.", ["20 × 60 + 30 × 70 = 1,200 + 2,100 = 3,300", "3,300 ÷ 50"], "66"), ("Find the median of 12, 7, 9, 15, 10, 8.", ["In order: 7, 8, 9, 10, 12, 15", "(9 + 10) ÷ 2"], "9.5")],
  ["Taking (60 + 70) ÷ 2 = 65 for groups of different sizes.", "Finding the middle before putting the values in order.", "Comparing totals in a 100% stacked bar graph."],
  [("When do I need a weighted average?", "When the values do not count equally, for example sections with different numbers of students or marks with different weights."), ("What is a stacked bar graph?", "A bar graph in which each bar is cut into parts. The whole bar is the total and each part is one group."), ("What does a 100% stacked bar graph show?", "The share of each part. It does not show which total is larger.")],
  [("Mean, median and mode", [(ud_mean, 20)]), ("Reading stacked bar graphs", [(ud_stack, 20)]), ("Choosing and changing averages", [(ud_choose, 10), (ud_mean, 10)]), ("Weighted averages", [(ud_weight, 20)]), ("Averages and graphs together", [(ud_stack, 10), (ud_weight, 10)])]),
 "the-world-of-algorithms": (20, "I", 11, "The World of Algorithms: Step by Step to an Answer", "algorithms",
  "Algorithms as clear, finite lists of steps: Euclid's algorithm for the HCF, the sieve for prime numbers, approximating square roots, doubling and halving, and comparing the number of steps (summary of the algorithmic thinking outcomes of the CBSE Class IX Mathematics syllabus 2026-27)",
  "Class 9 algorithms worksheet (Ganita Manjari Chapter 11): Euclid’s algorithm, the sieve, square roots by averaging, loops and steps. 100 questions with answers.",
  "Clear steps that always end", "Follow each step exactly, and count how many you need.",
  "<p>An <b>algorithm</b> is a finite list of clear steps that solves a task. Long addition is one. Finding the HCF with Euclid’s method is another.</p><p><b>Euclid’s algorithm</b>: divide the larger number by the smaller, then the smaller by the remainder, and go on until the remainder is 0. The last divisor is the HCF.</p><p>Two algorithms can give the same answer with a very different number of steps.</p>",
  [("Find the HCF of 252 and 105.", ["252 = 105 × 2 + 42", "105 = 42 × 2 + 21", "42 = 21 × 2 + 0"], "21"), ("Start with the guess 3 for √10 and improve it once.", ["10 ÷ 3 = 3.333…", "(3 + 3.333…) ÷ 2"], "About 3.167")],
  ["Taking the quotient in place of the remainder in Euclid’s algorithm.", "Doing a loop once too often or once too few.", "Counting 1 as a prime in the sieve."],
  [("What is an algorithm?", "A finite list of clear steps that takes an input and gives a result."), ("Why does Euclid’s algorithm work?", "Any number that divides both a and b also divides the remainder of a ÷ b, so the HCF does not change from step to step."), ("When can I stop in the sieve of Eratosthenes?", "At the largest prime whose square is not more than the last number in the list.")],
  [("Following the steps", [(al_follow, 20)]), ("Euclid’s algorithm", [(al_euclid, 20)]), ("The sieve and prime numbers", [(al_sieve, 20)]), ("Square roots and searching", [(al_root, 20)]), ("Doubling, halving and loops", [(al_words, 12), (al_follow, 8)])]),
}


def main(only):
    global R
    for i, (slug, u) in enumerate(U.items()):
        R.seed(909100 + i)
        if only and slug not in only: continue
        sort, un, ch, title, short, std, meta, kb, ks, think, ex, mist, faq, spec = u
        seen = set(); sets = [S(t, mix(R, parts, seen)) for t, parts in spec]
        make(9, slug, sort, un, ch, title, short, std, meta, kb, ks, lesson(think, ex, mist), faq, sets, R)


if __name__ == "__main__":
    main(sys.argv[1:])
