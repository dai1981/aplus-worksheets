# -*- coding: utf-8 -*-
"""ACT Math (1): number and quantity, complex numbers and matrices, algebra, quadratics, functions, exponentials and logs, sequences.
Every maker takes (R, lv) and returns an item with 4 choices. Several makers come from the SAT generators."""
from fractions import Fraction as F
from math import gcd, isqrt
from sci_common import lesson
from us_sat_h import N, E, QN, X, Y, v, fr, mcq, pick, nz, TIER, MI, P, xp, poly, lin, com, D
import us_sat_alg as A
from us_sat_geo import rt
from pc_common import mat, det_h

NQ, ALG, FUN = "Number and Quantity", "Algebra", "Functions"
I_ = "<i>i</i>"


def ordn(n):
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def lesson_x(think, ex, mist):
    return lesson(think, ex, mist)


# ============================================================ 1. number and quantity
def sci_s(m, e):
    return "%s × 10<sup>%s</sup>" % (D(m) or N(m), N(e))


def nq(R, lv):
    k = pick(R, TIER(lv, ("pow", "abs", "gcf", "ord"), ("pow", "sci", "rad", "gcf", "frac"), ("rad", "sci", "pow2", "frac", "rat"), ("pow2", "rad2", "sci2", "rat", "frac")))
    if k == "pow":
        b, m, n = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9)
        op = R.choice(("mul", "div", "pow"))
        if op == "mul":
            q = "Which of the following is equivalent to %s<sup>%d</sup> · %s<sup>%d</sup>?" % (v("a"), m, v("a"), n)
            return mcq(q, "%s<sup>%d</sup>" % (v("a"), m + n), ["%s<sup>%d</sup>" % (v("a"), m * n), "%s<sup>%d</sup>" % (v("a"), abs(m - n) + 20), "2%s<sup>%d</sup>" % (v("a"), m + n)],
                       "When you multiply powers with the same base, add the exponents: %d + %d = %d." % (m, n, m + n))
        if op == "div":
            if m <= n:
                m, n = n + 2, m
            q = "Which of the following is equivalent to %s<sup>%d</sup> ÷ %s<sup>%d</sup> for %s ≠ 0?" % (v("b"), m, v("b"), n, v("b"))
            return mcq(q, "%s<sup>%d</sup>" % (v("b"), m - n), ["%s<sup>%d</sup>" % (v("b"), m + n), "%s<sup>%s</sup>" % (v("b"), N(F(m, n))) if m % n else "%s<sup>%d</sup>" % (v("b"), m * n), "1"],
                       "When you divide powers with the same base, subtract the exponents: %d − %d = %d." % (m, n, m - n))
        q = "Which of the following is equivalent to (%s<sup>%d</sup>)<sup>%d</sup>?" % (v("c"), m, n)
        return mcq(q, "%s<sup>%d</sup>" % (v("c"), m * n), ["%s<sup>%d</sup>" % (v("c"), m + n), "%s<sup>%d</sup>" % (v("c"), m ** 2 if m * n != m ** 2 else m * n + 1), "%d%s<sup>%d</sup>" % (n, v("c"), m)],
                   "A power of a power multiplies the exponents: %d × %d = %d." % (m, n, m * n))
    if k == "pow2":
        a, m, n, p = R.randint(2, 5), R.randint(2, 6), R.randint(1, 5), R.randint(2, 4)
        n = R.randint(2, 5)
        q = "Which of the following is equivalent to (%d%s<sup>%d</sup>%s<sup>%d</sup>)<sup>%d</sup>?" % (a, X, m, Y, n, p)
        ans = "%s%s<sup>%d</sup>%s<sup>%d</sup>" % (com(a ** p), X, m * p, Y, n * p)
        return mcq(q, ans, ["%d%s<sup>%d</sup>%s<sup>%d</sup>" % (a * p, X, m * p, Y, n * p), "%s%s<sup>%d</sup>%s<sup>%d</sup>" % (com(a ** p), X, m + p, Y, n + p),
                            "%d%s<sup>%d</sup>%s<sup>%d</sup>" % (a, X, m * p, Y, n * p)],
                   "Raise every factor to the power %d: %d<sup>%d</sup> = %s, and multiply each exponent by %d." % (p, a, p, com(a ** p), p))
    if k == "abs":
        a, b = nz(R, -15, 15), nz(R, -15, 15)
        q = "What is the value of |%s| − |%s|?" % (N(a), N(b))
        return QN(q, abs(a) - abs(b), [a - b, abs(a - b), -(abs(a) + abs(b)), abs(a) + abs(b)], "Absolute value is the distance from 0: %d − %d = <b>%s</b>." % (abs(a), abs(b), N(abs(a) - abs(b))))
    if k == "gcf":
        g = R.randint(2, 12)
        a, b = g * R.randint(2, 9), g * R.randint(2, 9)
        if gcd(a, b) == min(a, b):
            return None
        if R.random() < 0.5:
            gg = gcd(a, b)
            return QN("What is the greatest common factor of %d and %d?" % (a, b), gg, [a * b // gg, min(a, b), gg * 2 if a % (gg * 2) == 0 else gg + 1], "The largest number that divides both %d and %d is <b>%d</b>." % (a, b, gg))
        l = a * b // gcd(a, b)
        return QN("What is the least common multiple of %d and %d?" % (a, b), l, [a * b, gcd(a, b), l * 2], "The smallest number that both %d and %d divide into is <b>%s</b>." % (a, b, com(l)))
    if k == "ord":
        a, b, c, d = R.randint(2, 9), R.randint(2, 9), R.randint(2, 9), R.randint(2, 6)
        val = a + b * (c - d) ** 2 if c != d else None
        if val is None:
            return None
        q = "What is the value of %d + %d(%d − %d)²?" % (a, b, c, d)
        return QN(q, val, [(a + b) * (c - d) ** 2, a + (b * (c - d)) ** 2, a + b * (c - d) * 2],
                  "Parentheses, then the exponent, then multiply, then add: %d + %d × %d = <b>%s</b>." % (a, b, (c - d) ** 2, N(val)))
    if k in ("sci", "sci2"):
        m1, e1 = F(R.randint(11, 99), 10), R.randint(2, 9)
        m2, e2 = F(R.randint(11, 49), 10), R.randint(-6, 9)
        if k == "sci" or R.random() < 0.5:
            p = m1 * m2
            e = e1 + e2
            if p >= 10:
                p, e = p / 10, e + 1
            if D(p, 3) is None:
                return None
            q = "What is (%s)(%s) written in scientific notation?" % (sci_s(m1, e1), sci_s(m2, e2))
            return mcq(q, sci_s(p, e), [sci_s(p, e1 * e2), sci_s(p * 10 if p * 10 < 100 else p, e - 1) if p * 10 < 100 else sci_s(p, e + 1), sci_s(m1 + m2, e) if D(m1 + m2) else sci_s(p, e - 2)],
                       "Multiply the numbers (%s × %s = %s) and add the exponents (%s + %s), then adjust so the first number is between 1 and 10." % (D(m1), D(m2), D(m1 * m2), N(e1), N(e2)))
        n = R.randint(2, 9) * 10 ** R.randint(3, 7) + R.randint(1, 9) * 10 ** R.randint(1, 2)
        s = str(n).rstrip("0")
        m = F(n, 10 ** (len(str(n)) - 1))
        e = len(str(n)) - 1
        if D(m, 6) is None:
            return None
        q = "Which of the following is equal to %s?" % com(n)
        return mcq(q, "%s × 10<sup>%d</sup>" % (D(m, 6), e), ["%s × 10<sup>%d</sup>" % (D(m, 6), e + 1), "%s × 10<sup>%d</sup>" % (D(m, 6), e - 1), "%s × 10<sup>%d</sup>" % (s, len(str(n)) - len(s))],
                   "Move the decimal point %d places to the left: %s = <b>%s × 10<sup>%d</sup></b>." % (e, com(n), D(m, 6), e))
    if k in ("rad", "rad2"):
        a = R.choice((2, 3, 5, 6, 7, 10, 11))
        s1, s2 = R.randint(2, 6), R.randint(2, 6)
        if k == "rad":
            n = a * s1 * s1
            return mcq("Which of the following is equivalent to √%d?" % n, rt(n), ["%d√%d" % (s1 * s1, a), "%d√%d" % (s1, a * s1), "%d√%d" % (a, s1 * s1) if a > 1 else "%d" % n],
                       "%d = %d × %d, and √%d = %d, so √%d = <b>%s</b>." % (n, s1 * s1, a, s1 * s1, s1, n, rt(n)))
        n1, n2 = a * s1 * s1, a * s2 * s2
        if s1 == s2:
            return None
        return mcq("What is √%d + √%d in simplest form?" % (n1, n2), "%d√%d" % (s1 + s2, a), ["√%d" % (n1 + n2), "%d√%d" % (s1 * s2, a), "%d√%d" % (s1 + s2, 2 * a)],
                   "√%d = %d√%d and √%d = %d√%d. Like radicals add: <b>%d√%d</b>." % (n1, s1, a, n2, s2, a, s1 + s2, a))
    if k == "frac":
        a, b, c, d = R.randint(1, 9), R.randint(2, 12), R.randint(1, 9), R.randint(2, 12)
        op = R.choice("+−÷")
        x, y = F(a, b), F(c, d)
        if op == "+":
            ans, ws = x + y, [F(a + c, b + d), F(a * c, b * d), x - y]
        elif op == "−":
            ans, ws = x - y, [F(a - c, b - d) if b != d else None, F(a + c, b + d), y - x]
        else:
            ans, ws = x / y, [x * y, y / x, F(a, d) * F(c, b)]
        q = "What is %s %s %s?" % (fr(a, b), op, fr(c, d))
        return QN(q, ans, ws, "Work with a common denominator (or multiply by the reciprocal for ÷): the result is <b>%s</b>." % N(ans))
    a, b = R.randint(2, 9), R.randint(2, 9)
    n = R.randint(2, 4)
    q = "Which of the following is equivalent to %s<sup>%s</sup>?" % (N(a ** n), fr(1, n))
    return mcq(q, N(a), [N(F(a ** n, n)), N(a ** n * n) if a ** n * n < 10000 else N(a + n), N(a ** (n - 1))], "An exponent of 1/%d means the %s root, and %s<sup>1/%d</sup> = <b>%d</b>." % (n, {2: "square", 3: "cube", 4: "fourth"}[n], N(a ** n), n, a))


def number_quantity(G):
    sets = G.sets([(1, nq)])
    body = lesson(
        "<p>The ACT checks that you can work quickly and exactly with numbers: order of operations, absolute value, factors and multiples, fractions, exponents, radicals and scientific notation.</p>"
        "<p>Exponent rules: <b>multiply → add</b> exponents, <b>divide → subtract</b>, <b>power of a power → multiply</b>. A fractional exponent is a root: %s<sup>1/2</sup> = √%s.</p>"
        "<p>Simplify radicals by pulling out the largest perfect square: √72 = √36 · √2 = 6√2. Only like radicals add: 2√3 + 5√3 = 7√3.</p>" % (X, X),
        [("Simplify (2%s³)⁴." % X, ["2⁴ = 16", "%s<sup>3·4</sup> = %s<sup>12</sup>" % (X, X)], "16%s<sup>12</sup>" % X),
         ("(3 × 10⁵)(4 × 10³)", ["3 × 4 = 12, 10⁵ × 10³ = 10⁸", "12 × 10⁸ = 1.2 × 10⁹"], "1.2 × 10⁹"),
         ("√50 + √18", ["5√2 + 3√2"], "8√2")],
        ["Multiplying exponents when the bases are multiplied (add them instead).",
         "Adding radicals with different numbers under the root, such as √2 + √3 = √5.",
         "Leaving scientific notation with a first number of 10 or more (12 × 10⁸ should be 1.2 × 10⁹)."])
    return dict(short="Number and Quantity", title="ACT Math: Number and Quantity",
                meta="ACT Math practice: 1000 questions on exponents, radicals, scientific notation, fractions, absolute value, factors and multiples, with every answer explained.",
                kb="Know the exponent rules cold", ks="Add exponents when multiplying, subtract when dividing, multiply for a power of a power. Pull perfect squares out of radicals.",
                std="Perform calculations on real numbers and expressions with integer and rational exponents, radicals and scientific notation",
                body=body, sets=sets,
                faq=[("Is a calculator allowed on ACT Math?", "Yes, an approved calculator is allowed on the whole Math test, but exact answers with radicals and fractions are often faster by hand."),
                     ("What is a rational exponent?", "An exponent written as a fraction. The denominator is the root and the numerator is the power: 8^(2/3) = (∛8)² = 4."),
                     ("How do I write a number in scientific notation?", "Write it as a number from 1 up to (but not including) 10, times a power of 10.")])


# ============================================================ 2. complex numbers and matrices
def cs(a, b):
    """a + bi"""
    a, b = F(a), F(b)
    if b == 0:
        return N(a)
    bi = ("" if abs(b) == 1 else N(abs(b))) + I_
    if a == 0:
        return (MI if b < 0 else "") + bi
    return "%s %s %s" % (N(a), MI if b < 0 else "+", bi)


def cxm(R, lv):
    k = pick(R, TIER(lv, ("add", "sub", "ipow"), ("mul", "add", "ipow", "conj"), ("mul", "sq", "conj", "mod"), ("div", "mul", "sq", "mod", "conj")))
    a, b, c, d = nz(R, -9, 9), nz(R, -9, 9), nz(R, -9, 9), nz(R, -9, 9)
    if k == "add":
        return mcq("What is (%s) + (%s)?" % (cs(a, b), cs(c, d)), cs(a + c, b + d), [cs(a + d, b + c), cs(a + c, b - d) if d else cs(a + c + 1, b + d), cs(a * c, b * d)],
                   "Add the real parts (%s + %s) and the imaginary parts (%s + %s): <b>%s</b>." % (N(a), P(c), N(b), P(d), cs(a + c, b + d)))
    if k == "sub":
        return mcq("What is (%s) − (%s)?" % (cs(a, b), cs(c, d)), cs(a - c, b - d), [cs(a - c, b + d), cs(a + c, b - d), cs(c - a, d - b)],
                   "Subtract the real parts and the imaginary parts separately: <b>%s</b>." % cs(a - c, b - d))
    if k == "ipow":
        n = R.randint(5, 99)
        val = ["1", I_, MI + "1", MI + I_][n % 4]
        return mcq("For %s = √%s1, what is %s<sup>%d</sup>?" % (I_, MI, I_, n), val, [x for x in ["1", I_, MI + "1", MI + I_] if x != val],
                   "The powers of %s repeat every 4: %s, %s1, %s%s, 1. %d ÷ 4 leaves a remainder of %d, so %s<sup>%d</sup> = <b>%s</b>." % (I_, I_, MI, MI, I_, n, n % 4, I_, n, val))
    if k == "mul":
        re_, im = a * c - b * d, a * d + b * c
        return mcq("What is (%s)(%s)?" % (cs(a, b), cs(c, d)), cs(re_, im), [cs(a * c + b * d, im), cs(a * c, b * d), cs(re_, a * d - b * c) if a * d - b * c != im else cs(re_ + 2, im)],
                   "FOIL and use %s² = %s1: real part %s · %s − (%s)(%s) = %s, imaginary part %s · %s + %s · %s = %s. The product is <b>%s</b>." % (
                       I_, MI, N(a), P(c), N(b), N(d), N(re_), N(a), P(d), N(b), P(c), N(im), cs(re_, im)))
    if k == "sq":
        re_, im = a * a - b * b, 2 * a * b
        return mcq("What is (%s)²?" % cs(a, b), cs(re_, im), [cs(a * a + b * b, im), cs(a * a, b * b), cs(re_, a * b)],
                   "(%s)² = %s² + 2(%s)(%s)%s + (%s%s)² = %s %s %s + (%s) = <b>%s</b>." % (cs(a, b), P(a), N(a), N(b), I_, N(b), I_, N(a * a), "+" if im >= 0 else MI, N(abs(im)) + I_, N(-b * b), cs(re_, im)))
    if k == "conj":
        return mcq("What is the complex conjugate of %s?" % cs(a, b), cs(a, -b), [cs(-a, b), cs(-a, -b), cs(b, a)],
                   "The conjugate keeps the real part and changes the sign of the imaginary part: <b>%s</b>." % cs(a, -b))
    if k == "mod":
        tr = pick(R, [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25)])
        a, b = tr[0] * R.choice((1, -1)), tr[1] * R.choice((1, -1))
        return QN("What is |%s|, the distance of %s from 0 in the complex plane?" % (cs(a, b), cs(a, b)), tr[2], [abs(a) + abs(b), tr[2] ** 2, abs(a - b)],
                  "|%s + %s%s| = √(%s² + %s²) = √%d = <b>%d</b>." % (v("a"), v("b"), I_, v("a"), v("b"), tr[2] ** 2, tr[2]))
    c, d = R.randint(1, 5), nz(R, -5, 5)
    den = c * c + d * d
    re_, im = F(a * c + b * d, den), F(b * c - a * d, den)
    return mcq("Which of the following is equal to %s ÷ (%s)?" % (cs(a, b) if b else N(a), cs(c, d)), cs(re_, im), [cs(F(a, c), F(b, d)), cs(re_, -im), cs(F(a * c - b * d, den), im)],
               "Multiply the top and bottom by the conjugate %s. The bottom becomes %d² + %d² = %d, so the result is <b>%s</b>." % (cs(c, -d), c, abs(d), den, cs(re_, im)))


def matq(R, lv):
    k = pick(R, TIER(lv, ("add", "scal", "dim"), ("add", "scal", "mul1", "det"), ("mul", "det", "dim", "mul1"), ("mul", "det", "inv", "solve")))
    A_ = [[nz(R, -6, 9) for _ in range(2)] for _ in range(2)]
    B_ = [[nz(R, -6, 9) for _ in range(2)] for _ in range(2)]
    if k == "add":
        Cm = [[A_[i][j] + B_[i][j] for j in range(2)] for i in range(2)]
        return mcq("What is %s + %s?" % (mat(A_), mat(B_)), mat(Cm), [mat([[A_[i][j] * B_[i][j] for j in range(2)] for i in range(2)]), mat([[A_[i][j] - B_[i][j] for j in range(2)] for i in range(2)]),
                                                                    mat([[Cm[1][0], Cm[1][1]], [Cm[0][0], Cm[0][1]]]) if Cm[0] != Cm[1] else mat([[Cm[0][0] + 1, Cm[0][1]], Cm[1]])],
                   "Add the entries in the same positions: <b>%s</b>." % mat(Cm))
    if k == "scal":
        s = nz(R, -5, 5)
        if abs(s) == 1:
            return None
        Cm = [[s * x for x in r] for r in A_]
        return mcq("What is %s%s?" % (N(s), mat(A_)), mat(Cm), [mat([[s + x for x in r] for r in A_]), mat([[s * A_[0][0], A_[0][1]], [A_[1][0], A_[1][1]]]), mat([[-x for x in r] for r in Cm])],
                   "Multiply every entry by %s: <b>%s</b>." % (N(s), mat(Cm)))
    if k == "dim":
        m, n, p = R.randint(1, 5), R.randint(1, 5), R.randint(1, 5)
        if len({m, n, p}) < 3:
            return None
        return mcq("Matrix %s has %d rows and %d columns, and matrix %s has %d rows and %d columns. What are the dimensions of the product %s%s?" % (v("A"), m, n, v("B"), n, p, v("A"), v("B")),
                   "%d × %d" % (m, p), ["%d × %d" % (n, n), "%d × %d" % (p, m), "%d × %d" % (m, n)],
                   "An (%d × %d) matrix times an (%d × %d) matrix gives the outer numbers: <b>%d × %d</b>." % (m, n, n, p, m, p))
    if k == "mul1":
        x = [nz(R, -5, 6), nz(R, -5, 6)]
        r = [A_[0][0] * x[0] + A_[0][1] * x[1], A_[1][0] * x[0] + A_[1][1] * x[1]]
        return mcq("What is %s%s?" % (mat(A_), mat([[x[0]], [x[1]]])), mat([[r[0]], [r[1]]]),
                   [mat([[A_[0][0] * x[0]], [A_[1][1] * x[1]]]), mat([[A_[0][0] * x[0] + A_[1][0] * x[1]], [A_[0][1] * x[0] + A_[1][1] * x[1]]]) if A_[0][1] != A_[1][0] else mat([[r[0] + 1], [r[1]]]),
                    mat([[r[1]], [r[0]]]) if r[0] != r[1] else mat([[r[0]], [r[1] - 1]])],
                   "Each row times the column: %s(%s) + %s(%s) = %s and %s(%s) + %s(%s) = %s." % (N(A_[0][0]), N(x[0]), N(A_[0][1]), N(x[1]), N(r[0]), N(A_[1][0]), N(x[0]), N(A_[1][1]), N(x[1]), N(r[1])))
    if k == "mul":
        Cm = [[sum(A_[i][t] * B_[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
        wrong = [mat([[A_[i][j] * B_[i][j] for j in range(2)] for i in range(2)]),
                 mat([[sum(B_[i][t] * A_[t][j] for t in range(2)) for j in range(2)] for i in range(2)]),
                 mat([[Cm[0][0], Cm[1][0]], [Cm[0][1], Cm[1][1]]])]
        return mcq("What is %s%s?" % (mat(A_), mat(B_)), mat(Cm), wrong,
                   "Row of the first times column of the second. Top-left: %s(%s) + %s(%s) = %s. The product is <b>%s</b>." % (N(A_[0][0]), N(B_[0][0]), N(A_[0][1]), N(B_[1][0]), N(Cm[0][0]), mat(Cm)))
    det = A_[0][0] * A_[1][1] - A_[0][1] * A_[1][0]
    if k == "det":
        return QN("What is the determinant of %s?" % mat(A_), det, [A_[0][0] * A_[1][1] + A_[0][1] * A_[1][0], A_[0][1] * A_[1][0] - A_[0][0] * A_[1][1], A_[0][0] * A_[1][0] - A_[0][1] * A_[1][1]],
                  "%s = %s(%s) − (%s)(%s) = <b>%s</b>." % (det_h(A_), N(A_[0][0]), N(A_[1][1]), N(A_[0][1]), N(A_[1][0]), N(det)))
    if k == "inv":
        if det == 0:
            return None
        kk = A_[0][0] + A_[1][1]
        m = [[A_[0][0], A_[0][1]], [A_[1][0], v("k")]]
        kv = R.randint(-6, 9)
        dd = A_[0][0] * kv - A_[0][1] * A_[1][0]
        if dd != 0:
            dval = dd
        else:
            return None
        q = "For what value of %s does %s have no inverse?" % (v("k"), mat(m))
        if (A_[0][1] * A_[1][0]) % A_[0][0]:
            return None
        ans = F(A_[0][1] * A_[1][0], A_[0][0])
        return QN(q, ans, [-ans, F(A_[0][0], 1), kk, dval], "No inverse when the determinant is 0: %s%s − (%s)(%s) = 0, so %s = <b>%s</b>." % (N(A_[0][0]), v("k"), N(A_[0][1]), N(A_[1][0]), v("k"), N(ans)))
    s = nz(R, -5, 5)
    t = nz(R, -5, 5)
    Cm = [[A_[i][j] + s for j in range(2)] for i in range(2)]
    q = "If %s + %s = %s, what is %s?" % (mat(A_), v("M"), mat(Cm), v("M"))
    return mcq(q, mat([[s, s], [s, s]]), [mat([[-s, -s], [-s, -s]]), mat([[A_[i][j] + Cm[i][j] for j in range(2)] for i in range(2)]), mat([[s, t], [t, s]]) if s != t else mat([[s, 0], [0, s]])],
               "%s = %s − %s, entry by entry: every entry is <b>%s</b>." % (v("M"), mat(Cm), mat(A_), N(s)))


def complex_matrices(G):
    sets = G.sets([(1, cxm), (1, matq)])
    body = lesson(
        "<p><b>Complex numbers.</b> %s = √%s1, so %s² = %s1. Add and subtract real and imaginary parts separately; multiply like binomials and replace %s² by %s1. "
        "The powers of %s repeat in a cycle of 4: %s, %s1, %s%s, 1.</p>"
        "<p><b>Matrices.</b> Add entries in matching positions. To multiply, take a row of the first matrix times a column of the second. "
        "An (m × n) times an (n × p) matrix is (m × p). The determinant of [a b; c d] is ad − bc; the matrix has no inverse when it is 0.</p>" % (I_, MI, I_, MI, I_, MI, I_, I_, MI, MI, I_),
        [("(2 + 3%s)(1 − %s)" % (I_, I_), ["2 − 2%s + 3%s − 3%s²" % (I_, I_, I_), "2 + %s + 3" % I_], "5 + %s" % I_),
         ("%s<sup>27</sup>" % I_, ["27 = 4 × 6 + 3", "%s³ = %s%s" % (I_, MI, I_)], MI + I_),
         ("det %s" % mat([[3, 2], [1, 4]]), ["3 · 4 − 2 · 1"], "10")],
        ["Writing %s² = 1 instead of %s1." % (I_, MI),
         "Multiplying matrices entry by entry (that only works for addition).",
         "Computing the determinant as ad + bc instead of ad − bc."])
    return dict(short="Complex Numbers and Matrices", title="ACT Math: Complex Numbers and Matrices",
                meta="ACT Math practice: 1000 questions on complex numbers (powers of i, products, conjugates, division) and matrices (addition, multiplication, determinants), with explanations.",
                kb="i² = −1, and matrices multiply row by column", ks="Treat i like a variable and replace i² by −1. For matrices, multiply each row of the first by each column of the second.",
                std="Perform arithmetic operations on complex numbers and on matrices; find determinants and decide whether a matrix is invertible",
                body=body, sets=sets,
                faq=[("Are matrices still on the ACT?", "Yes. Matrices are part of Number and Quantity, usually one or two questions on adding, multiplying or finding a determinant."),
                     ("How do I divide complex numbers?", "Multiply the top and bottom by the conjugate of the bottom, so the bottom becomes a real number."),
                     ("Is matrix multiplication commutative?", "No. AB and BA are usually different, and sometimes only one of them is defined.")])


# ============================================================ 3. linear equations and inequalities (shared with the SAT makers)
def linear(G):
    sets = G.sets([(2, A.lin1), (1, A.ineq), (1, A.lin2), (1, A.linf)])
    body = lesson(
        "<p>Solve linear equations by doing the same thing to both sides. For an inequality, the only new rule is: <b>multiplying or dividing by a negative number flips the sign</b>.</p>"
        "<p>A line %s = %s%s + %s has slope %s (rise over run) and %s-intercept %s. Parallel lines have equal slopes; perpendicular slopes multiply to %s1.</p>"
        "<p>In word problems, the slope is the rate (per hour, per item) and the intercept is the starting amount or fixed fee.</p>" % (Y, v("m"), X, v("b"), v("m"), Y, v("b"), MI),
        [("3 − 2%s > 11" % X, ["%s2%s > 8" % (MI, X), "divide by %s2 and flip" % MI], "%s < %s4" % (X, MI)),
         ("Slope through (1, 4) and (5, 12)", ["(12 − 4) ÷ (5 − 1)"], "2"),
         ("A plan costs $20 plus $15 per month. Cost after 6 months?", ["20 + 15 × 6"], "$110")],
        ["Forgetting to flip the inequality sign after dividing by a negative.",
         "Computing slope as run over rise.",
         "Swapping the fixed fee and the rate in a cost model."])
    return dict(short="Linear Equations and Inequalities", title="ACT Math: Linear Equations, Inequalities and Lines",
                meta="ACT Math practice: 1000 questions on linear equations, inequalities, slope, intercepts and linear models, with every answer explained.",
                kb="Dividing by a negative flips the sign", ks="Solve step by step, keep the inequality sign in mind, and read slope as a rate and the intercept as a starting value.",
                std="Solve linear equations and inequalities in one variable, and interpret slope and intercept of linear equations in two variables",
                body=body, sets=sets,
                faq=[("How many linear questions are on the ACT?", "Linear equations and lines appear throughout Algebra and Integrating Essential Skills, often several questions per test."),
                     ("What is the fastest way to find slope?", "Pick two points and divide the change in y by the change in x."),
                     ("How do I graph an inequality?", "Draw the boundary line, dashed for < or >, solid for ≤ or ≥, and shade the side that makes it true.")])


def systems_expr(G):
    sets = G.sets([(2, A.sysq), (2, A.eqv)])
    body = lesson(
        "<p>A system of two linear equations can have one solution (lines cross), no solution (parallel lines) or infinitely many (the same line). "
        "Use <b>substitution</b> when one variable is alone, and <b>elimination</b> when coefficients match.</p>"
        "<p>Equivalent expressions: distribute, combine like terms and factor. Check by plugging in a simple number such as %s = 2 into both forms.</p>" % X,
        [("%s + %s = 10, %s − %s = 4" % (X, Y, X, Y), ["Add: 2%s = 14" % X, "%s = 7, %s = 3" % (X, Y)], "(7, 3)"),
         ("3(%s − 2) − 2(%s + 1)" % (X, X), ["3%s − 6 − 2%s − 2" % (X, X)], "%s − 8" % X)],
        ["Subtracting only the first term when subtracting a whole expression in parentheses.",
         "Stopping after finding x when the question asks for y or for x + y.",
         "Thinking parallel lines have infinitely many solutions."])
    return dict(short="Systems and Expressions", title="ACT Math: Systems of Equations and Equivalent Expressions",
                meta="ACT Math practice: 1000 questions on systems of linear equations and on rewriting algebraic expressions, with explanations.",
                kb="Eliminate a variable, then solve", ks="Line up the equations, add or subtract to remove one variable, and check the answer in both equations.",
                std="Solve systems of linear equations and rewrite algebraic expressions in equivalent forms",
                body=body, sets=sets,
                faq=[("Substitution or elimination?", "Use substitution when a variable is already alone; use elimination when two coefficients are equal or opposite."),
                     ("How can I tell a system has no solution?", "The lines have the same slope but different intercepts."),
                     ("How do I check equivalent expressions?", "Plug the same number into both forms. If the values differ, they are not equivalent.")])


# ============================================================ 4. quadratics and polynomials
def quad(R, lv):
    k = pick(R, TIER(lv, ("roots", "fact", "vertex"), ("roots", "fact", "vertex", "sumprod", "rem"), ("disc", "sumprod", "rem", "vertex", "zero"), ("disc", "rem", "zero", "sumprod", "nl")))
    r1, r2 = nz(R, -9, 9), nz(R, -9, 9)
    if k == "nl":
        return A.nonlin(R, lv)
    if k == "roots":
        if r1 == r2:
            return None
        b, c = -(r1 + r2), r1 * r2
        q = "What are the solutions of %s = 0?" % poly([1, b, c])
        a1, a2 = sorted((r1, r2))
        f = lambda p, q_: "%s = %s and %s = %s" % (X, N(p), X, N(q_))
        return mcq(q, f(a1, a2), [f(-a2, -a1), f(a1, -a2) if a1 != -a2 else f(a1 + 1, a2), f(-a1, a2) if -a1 != a2 else f(a1, a2 + 1)],
                   "%s = (%s)(%s), so %s = <b>%s</b> or %s = <b>%s</b>." % (poly([1, b, c]), lin(r1), lin(r2), X, N(r1), X, N(r2)))
    if k == "fact":
        b, c = -(r1 + r2), r1 * r2
        right = "(%s)(%s)" % (lin(r1), lin(r2))
        return mcq("Which of the following is a factored form of %s?" % poly([1, b, c]), right,
                   ["(%s)(%s)" % (lin(-r1), lin(-r2)), "(%s)(%s)" % (lin(r1), lin(-r2)) if r1 != r2 and r1 != -r2 else "(%s)²" % lin(r1 + 1), "(%s)(%s)" % (lin(c), lin(1)) if c != 1 else "(%s)(%s)" % (lin(2), lin(3))],
                   "Find two numbers that multiply to %s and add to %s: %s and %s. So %s = <b>%s</b>." % (N(c), N(b), N(-r1), N(-r2), poly([1, b, c]), right))
    if k == "vertex":
        a = nz(R, -3, 3)
        h, kk = nz(R, -8, 8), nz(R, -15, 15)
        b, c = -2 * a * h, a * h * h + kk
        q = "What is the vertex of the parabola %s = %s?" % (Y, poly([a, b, c]))
        return mcq(q, "(%s, %s)" % (N(h), N(kk)), ["(%s, %s)" % (N(-h), N(kk)), "(%s, %s)" % (N(h), N(c)), "(%s, %s)" % (N(F(-b, a)), N(kk))],
                   "%s = %s%s ÷ (2 · %s) = %s, and %s(%s) = %s. The vertex is <b>(%s, %s)</b>." % (X, MI, P(b), N(a), N(h), Y, N(h), N(kk), N(h), N(kk)))
    if k == "sumprod":
        a = nz(R, -4, 5)
        b, c = nz(R, -20, 20), nz(R, -20, 20)
        if R.random() < 0.5:
            return QN("What is the sum of the solutions of %s = 0?" % poly([a, b, c]), F(-b, a), [F(b, a), F(c, a), F(-c, a)], "For %s%s² + %s%s + %s = 0, the sum of the solutions is %s%s/%s = <b>%s</b>." % (v("a"), X, v("b"), X, v("c"), MI, v("b"), v("a"), N(F(-b, a))))
        return QN("What is the product of the solutions of %s = 0?" % poly([a, b, c]), F(c, a), [F(-c, a), F(-b, a), F(b, a)], "For %s%s² + %s%s + %s = 0, the product of the solutions is %s/%s = <b>%s</b>." % (v("a"), X, v("b"), X, v("c"), v("c"), v("a"), N(F(c, a))))
    if k == "rem":
        cs_ = [nz(R, -5, 5), R.randint(-9, 9), R.randint(-9, 9), R.randint(-9, 9)]
        a = nz(R, -4, 4)
        val = sum(c * a ** (3 - i) for i, c in enumerate(cs_))
        q = "What is the remainder when %s is divided by %s?" % (poly(cs_), lin(a))
        return QN(q, val, [sum(c * (-a) ** (3 - i) for i, c in enumerate(cs_)), cs_[3], sum(cs_)], "By the Remainder Theorem the remainder is %s(%s) = <b>%s</b>." % (v("p"), N(a), N(val)))
    if k == "disc":
        a, b, c = nz(R, -5, 5), nz(R, -12, 12), nz(R, -12, 12)
        d = b * b - 4 * a * c
        ans = "two real solutions" if d > 0 else "exactly one real solution" if d == 0 else "no real solutions"
        return mcq("How many real solutions does %s = 0 have?" % poly([a, b, c]), ans, [x for x in ["two real solutions", "exactly one real solution", "no real solutions", "infinitely many solutions"] if x != ans],
                   "The discriminant is %s² − 4(%s)(%s) = %s, which is %s." % (P(b), N(a), N(c), N(d), "positive" if d > 0 else "zero" if d == 0 else "negative"))
    r3 = nz(R, -6, 6)
    if len({r1, r2, r3}) < 3:
        return None
    cs_ = [1, -(r1 + r2 + r3), r1 * r2 + r1 * r3 + r2 * r3, -r1 * r2 * r3]
    return mcq("Which of the following is a zero of %s(%s) = %s, given that %s(%s) = 0?" % (v("p"), X, poly(cs_), v("p"), N(r1)), N(r2) if r2 != -r1 else N(r3),
               [N(-r2) if -r2 not in (r1, r2, r3) else N(r2 + 20), N(r1 * r2 * r3), N(-(r1 + r2 + r3)) if -(r1 + r2 + r3) not in (r1, r2, r3) else N(r3 + 30)],
               "%s(%s) = (%s)(%s)(%s), so the zeros are %s, %s and %s." % (v("p"), X, lin(r1), lin(r2), lin(r3), N(r1), N(r2), N(r3)))


def quadratics(G):
    sets = G.sets([(1, quad)])
    body = lesson(
        "<p>Factor %s² + %s%s + %s by finding two numbers that multiply to %s and add to %s. The zeros of a polynomial are the values that make each factor 0.</p>"
        "<p>For %s%s² + %s%s + %s: the vertex is at %s = %s%s/(2%s), the sum of the solutions is %s%s/%s and the product is %s/%s. "
        "The discriminant %s² − 4%s%s tells the number of real solutions (positive: 2, zero: 1, negative: 0).</p>"
        "<p>The Remainder Theorem: dividing %s(%s) by (%s − %s) leaves the remainder %s(%s).</p>" % (
            X, v("b"), X, v("c"), v("c"), v("b"), v("a"), X, v("b"), X, v("c"), X, MI, v("b"), v("a"), MI, v("b"), v("a"), v("c"), v("a"), v("b"), v("a"), v("c"),
            v("p"), X, X, v("a"), v("p"), v("a")),
        [("%s² − 5%s − 14 = 0" % (X, X), ["(%s − 7)(%s + 2)" % (X, X)], "%s = 7 or %s = %s2" % (X, X, MI)),
         ("Vertex of %s = 2%s² − 8%s + 3" % (Y, X, X), ["%s = 8 ÷ 4 = 2" % X, "%s = 8 − 16 + 3 = %s5" % (Y, MI)], "(2, %s5)" % MI)],
        ["Writing (x + 7)(x − 2) when the zeros are 7 and −2 (the signs flip).",
         "Forgetting the minus sign in −b/(2a).",
         "Using p(−a) for the remainder when dividing by (x − a)."])
    return dict(short="Quadratics and Polynomials", title="ACT Math: Quadratics and Polynomials",
                meta="ACT Math practice: 1000 questions on factoring, solving quadratics, vertices, the discriminant, sum and product of roots, zeros and the Remainder Theorem.",
                kb="Factors give zeros, the vertex is at −b/(2a)", ks="Factor to find the zeros, use −b/(2a) for the vertex, and the discriminant to count real solutions.",
                std="Solve quadratic equations, analyze polynomial functions, and use the Remainder Theorem and the discriminant",
                body=body, sets=sets,
                faq=[("Should I factor or use the quadratic formula?", "Try factoring first; if the numbers are awkward, use the quadratic formula."),
                     ("What does the discriminant tell me?", "Whether a quadratic has two, one or no real solutions."),
                     ("What is the Remainder Theorem?", "The remainder when p(x) is divided by (x − a) equals p(a).")])


# ============================================================ 5. functions
def funq(R, lv):
    k = pick(R, TIER(lv, ("eval", "comp", "nlf"), ("comp", "inv", "shift", "nlf"), ("inv", "comp2", "shift", "dom", "nlf"), ("comp2", "dom", "piece", "inv", "shift")))
    f, g = v("f"), v("g")
    if k == "nlf":
        return A.nlf(R, lv)
    if k == "eval":
        a, b, c = nz(R, -4, 4), R.randint(-9, 9), R.randint(-9, 9)
        x = nz(R, -5, 5)
        val = a * x * x + b * x + c
        return QN("If %s(%s) = %s, what is %s(%s)?" % (f, X, poly([a, b, c]), f, N(x)), val, [a * x * 2 + b * x + c, -a * x * x + b * x + c, a * x * x - b * x + c], "Substitute %s: %s(%s)² + %s(%s) + %s = <b>%s</b>." % (N(x), N(a), N(x), N(b), N(x), N(c), N(val)))
    if k in ("comp", "comp2"):
        m, b = nz(R, -5, 5), R.randint(-9, 9)
        a, c = nz(R, -3, 3), R.randint(-9, 9)
        x = nz(R, -4, 4)
        gx = m * x + b
        if k == "comp":
            ans = a * gx * gx + c
            return QN("Let %s(%s) = %s and %s(%s) = %s. What is %s(%s(%s))?" % (f, X, poly([a, 0, c]), g, X, E((m, X), (b, "")), f, g, N(x)), ans,
                      [m * (a * x * x + c) + b, a * x * x + c + gx, a * gx + c], "First %s(%s) = %s, then %s(%s) = <b>%s</b>." % (g, N(x), N(gx), f, N(gx), N(ans)))
        right = poly([a * m * m, 2 * a * m * b, a * b * b + c])
        return mcq("Let %s(%s) = %s and %s(%s) = %s. Which expression is %s(%s(%s))?" % (f, X, poly([a, 0, c]), g, X, E((m, X), (b, "")), f, g, X), right,
                   [E((m * a, X + "²"), (m * c + b, "")), poly([a * m, 0, a * b + c]) if a * m != a * m * m or b else poly([a * m, 1, c]), poly([a * m * m, 0, a * b * b + c]) if b else poly([a * m * m, 1, c])],
                   "Put %s into %s: %s(%s)² %s %s = <b>%s</b>." % (g + "(" + X + ")", f, N(a), E((m, X), (b, "")), "+" if c >= 0 else MI, N(abs(c)), right))
    if k == "inv":
        m, b = nz(R, -6, 6), nz(R, -12, 12)
        if abs(m) == 1:
            return None
        right = "%s(%s) = %s" % (f + "<sup>" + MI + "1</sup>", X, "(%s)/%s" % (E((1, X), (-b, "")), N(m)) if m > 0 else "(%s)/%s" % (E((-1, X), (b, "")), N(-m)))
        return mcq("If %s(%s) = %s, which of the following is the inverse function?" % (f, X, E((m, X), (b, ""))), right,
                   ["%s(%s) = %s" % (f + "<sup>" + MI + "1</sup>", X, E((F(1, m), X), (b, ""))), "%s(%s) = %s" % (f + "<sup>" + MI + "1</sup>", X, E((m, X), (-b, ""))),
                    "%s(%s) = (%s)/%s" % (f + "<sup>" + MI + "1</sup>", X, E((1, X), (b, "")), N(m))],
                   "Swap %s and %s and solve: %s = %s, so %s = <b>(%s)/%s</b>." % (X, Y, X, E((m, Y), (b, "")), Y, E((1, X), (-b, "")), N(m)))
    if k == "shift":
        h, kk = nz(R, -6, 6), nz(R, -6, 6)
        hs = ("%s units to the %s" % (abs(h), "right" if h > 0 else "left")).replace("1 units", "1 unit")
        ks_ = ("%s units %s" % (abs(kk), "up" if kk > 0 else "down")).replace("1 units", "1 unit")
        expr = "%s(%s) %s %s" % (f, lin(h), "+" if kk > 0 else MI, N(abs(kk)))
        hs2 = ("%s units to the %s" % (abs(h), "left" if h > 0 else "right")).replace("1 units", "1 unit")
        ks2 = ("%s units %s" % (abs(kk), "down" if kk > 0 else "up")).replace("1 units", "1 unit")
        return mcq("The graph of %s = %s is the graph of %s = %s(%s) moved how?" % (Y, expr, Y, f, X), "%s and %s" % (hs, ks_), ["%s and %s" % (hs2, ks_), "%s and %s" % (hs, ks2), "%s and %s" % (hs2, ks2)],
                   "Inside the parentheses, %s shifts the graph the opposite way: %s. Outside, the constant moves it %s." % (lin(h), hs, ks_))
    if k == "dom":
        a = nz(R, -9, 9)
        if R.random() < 0.5:
            return mcq("What is the domain of %s(%s) = √(%s)?" % (f, X, lin(a)), "%s ≥ %s" % (X, N(a)), ["%s ≤ %s" % (X, N(a)), "%s ≥ %s" % (X, N(-a)), "all real numbers"],
                       "The expression under the root cannot be negative: %s ≥ 0, so <b>%s ≥ %s</b>." % (lin(a), X, N(a)))
        return mcq("For which value of %s is %s(%s) = 1/(%s) undefined?" % (X, f, X, lin(a)), N(a), [N(-a), "0", "1"] if a not in (1, -1) else [N(-a), "0", "2"],
                   "The denominator is 0 when %s = <b>%s</b>." % (X, N(a)))
    t = R.randint(-3, 3)
    a, b = nz(R, -4, 4), R.randint(-6, 6)
    x = R.randint(-6, 6)
    val = a * x + b if x < t else x * x
    return QN("The function %s is defined by %s(%s) = %s for %s < %s and %s(%s) = %s² for %s ≥ %s. What is %s(%s)?" % (f, f, X, E((a, X), (b, "")), X, N(t), f, X, X, X, N(t), f, N(x)), val,
              [x * x if x < t else a * x + b, a * x - b, -val], "Since %s %s %s, use %s: %s(%s) = <b>%s</b>." % (N(x), "<" if x < t else "≥", N(t), E((a, X), (b, "")) if x < t else X + "²", f, N(x), N(val)))


def functions(G):
    sets = G.sets([(1, funq)])
    body = lesson(
        "<p>%s(%s) means: put the number in for %s. For a composition %s(%s(%s)) work from the inside out: first %s, then %s.</p>"
        "<p>To find an inverse, swap %s and %s and solve for %s. %s(%s − %s) + %s moves the graph %s units right and %s units up.</p>"
        "<p>Domain: no zero in a denominator and no negative number under a square root.</p>" % (
            v("f"), X, X, v("f"), v("g"), X, v("g"), v("f"), X, Y, Y, v("f"), X, v("h"), v("k"), v("h"), v("k")),
        [("%s(%s) = 2%s + 1, %s(%s) = %s²; %s(%s(3))" % (v("f"), X, X, v("g"), X, X, v("f"), v("g")), ["%s(3) = 9" % v("g"), "%s(9) = 19" % v("f")], "19"),
         ("Inverse of %s(%s) = 3%s − 6" % (v("f"), X, X), ["%s = 3%s − 6" % (X, Y), "%s = (%s + 6)/3" % (Y, X)], "(%s + 6)/3" % X)],
        ["Working a composition from the outside in.",
         "Moving the graph left for f(x − 3) (it moves right).",
         "Forgetting that a square root cannot have a negative number inside."])
    return dict(short="Functions", title="ACT Math: Functions, Composition and Inverses",
                meta="ACT Math practice: 1000 questions on function notation, composition, inverses, transformations, domains and piecewise functions, with explanations.",
                kb="Compositions work from the inside out", ks="Evaluate the inner function first. For inverses swap x and y. Shifts inside the parentheses go the opposite way.",
                std="Evaluate, compose and invert functions; interpret transformations, domains and piecewise definitions",
                body=body, sets=sets,
                faq=[("What is f(g(x))?", "The output of g becomes the input of f."),
                     ("How do I know a function has an inverse?", "It must be one-to-one: no two inputs give the same output."),
                     ("Why does f(x − 2) move right?", "The graph reaches each old value 2 units later, so everything shifts 2 units right.")])


# ============================================================ 6. exponentials and logarithms
def logq(R, lv):
    k = pick(R, TIER(lv, ("eval", "expo", "grow"), ("eval", "solve", "grow", "rule"), ("solve", "rule", "exsol", "grow"), ("exsol", "rule", "solve", "decay")))
    b = R.choice((2, 3, 4, 5, 10))
    n = R.randint(1, 5) if b < 10 else R.randint(1, 6)
    if b ** n > 10 ** 6:
        n = 3
    if k == "eval":
        return QN("What is the value of log<sub>%d</sub> %s?" % (b, com(b ** n)), n, [b ** n // b, n + 1, F(b ** n, b) if b ** n % b == 0 else n + 2], "%d<sup>%d</sup> = %s, so log<sub>%d</sub> %s = <b>%d</b>." % (b, n, com(b ** n), b, com(b ** n), n))
    if k == "expo":
        return QN("If %d<sup>%s</sup> = %s, what is %s?" % (b, X, com(b ** n), X), n, [b ** n // b, n + 1, n - 1 if n > 1 else n + 3], "%d<sup>%d</sup> = %s, so %s = <b>%d</b>." % (b, n, com(b ** n), X, n))
    if k == "solve":
        c = nz(R, -5, 5)
        val = b ** n + c
        return QN("If log<sub>%d</sub>(%s) = %d, what is %s?" % (b, E((1, X), (-c, "")), n, X), val, [b ** n - c, n * b + c, b * n], "Rewrite as %d<sup>%d</sup> = %s, so %s = %s %s %s = <b>%s</b>." % (b, n, E((1, X), (-c, "")), X, com(b ** n), "+" if c >= 0 else MI, N(abs(c)), N(val)))
    if k == "rule":
        x, y = R.randint(2, 9), R.randint(2, 9)
        t = R.choice(("add", "sub", "pow"))
        if t == "add":
            return mcq("Which of the following is equivalent to log %d + log %d?" % (x, y), "log %d" % (x * y), ["log %d" % (x + y), "(log %d)(log %d)" % (x, y), "log %s" % N(F(x, y)) if x % y == 0 else "2 log %d" % (x + y)],
                       "log %s + log %s = log %s%s, so the sum is <b>log %d</b>." % (v("a"), v("b"), v("a"), v("b"), x * y))
        if t == "sub":
            if x == y:
                return None
            return mcq("Which of the following is equivalent to log %d − log %d?" % (x * y, y), "log %d" % x, ["log %d" % (x * y - y), "log %d ÷ log %d" % (x * y, y), "log %d" % (x * y * y)],
                       "log %s − log %s = log(%s/%s): %d ÷ %d = %d, so <b>log %d</b>." % (v("a"), v("b"), v("a"), v("b"), x * y, y, x, x))
        return mcq("Which of the following is equivalent to %d log %d?" % (y, x), "log %s" % com(x ** y), ["log %d" % (x * y), "(log %d)<sup>%d</sup>" % (x, y), "log %d" % (x + y)],
                   "%s log %s = log %s<sup>%s</sup>: %d<sup>%d</sup> = %s, so <b>log %s</b>." % (v("k"), v("a"), v("a"), v("k"), x, y, com(x ** y), com(x ** y)))
    if k == "exsol":
        b = R.choice((2, 3, 5))
        p, q_ = R.randint(1, 4), R.randint(1, 4)
        c = R.randint(-4, 4)
        # b^(p x + c) = b^(q_ * m)  -> choose a solution
        sol = nz(R, -5, 5)
        rhs = p * sol + c
        if rhs <= 0 or rhs > 12:
            return None
        return QN("If %d<sup>%s</sup> = %s, what is %s?" % (b, E((p, X), (c, "")), com(b ** rhs), X), sol, [rhs, F(rhs + c, p), sol + 1], "%s = %d<sup>%d</sup>, so %s = %d and %s = <b>%s</b>." % (com(b ** rhs), b, rhs, E((p, X), (c, "")), rhs, X, N(sol)))
    p0 = R.randint(2, 50) * 100
    r = R.choice((2, 3, 5, 10, 20, 25))
    t = R.randint(2, 6)
    if k == "grow":
        q = "A population of %s grows by %d%% each year. Which expression gives the population after %s years?" % (com(p0), r, v("t"))
        return mcq(q, "%s(%s)<sup>%s</sup>" % (com(p0), D(F(100 + r, 100)), v("t")), ["%s(%s)<sup>%s</sup>" % (com(p0), D(F(r, 100)), v("t")), "%s(1 + %d)<sup>%s</sup>" % (com(p0), r, v("t")),
                                                                                      "%s + %d%s" % (com(p0), p0 * r // 100, v("t"))],
                   "Growing by %d%% means multiplying by 1 + %s = %s every year: <b>%s(%s)<sup>%s</sup></b>." % (r, D(F(r, 100)), D(F(100 + r, 100)), com(p0), D(F(100 + r, 100)), v("t")))
    q = "A car worth $%s loses %d%% of its value each year. Which expression gives its value after %s years?" % (com(p0 * 10), r, v("t"))
    return mcq(q, "%s(%s)<sup>%s</sup>" % (com(p0 * 10), D(F(100 - r, 100)), v("t")), ["%s(%s)<sup>%s</sup>" % (com(p0 * 10), D(F(r, 100)), v("t")), "%s(%s)<sup>%s</sup>" % (com(p0 * 10), D(F(100 + r, 100)), v("t")),
                                                                                          "%s − %d%s" % (com(p0 * 10), p0 * 10 * r // 100, v("t"))],
               "Losing %d%% leaves %d%% each year, so multiply by %s: <b>%s(%s)<sup>%s</sup></b>." % (r, 100 - r, D(F(100 - r, 100)), com(p0 * 10), D(F(100 - r, 100)), v("t")))


def exp_log(G):
    sets = G.sets([(1, logq)])
    body = lesson(
        "<p>log<sub>%s</sub> %s = %s means %s<sup>%s</sup> = %s. Rewrite a logarithm equation as an exponent equation to solve it.</p>"
        "<p>Rules: log %s + log %s = log %s%s, log %s − log %s = log(%s/%s), %s log %s = log %s<sup>%s</sup>. With no base written, the base is 10.</p>"
        "<p>Growth by %s%% per period: multiply by (1 + %s/100) each period. Decay by %s%%: multiply by (1 − %s/100).</p>" % (
            v("b"), v("x"), v("y"), v("b"), v("y"), v("x"), v("a"), v("b"), v("a"), v("b"), v("a"), v("b"), v("a"), v("b"), v("k"), v("a"), v("a"), v("k"), v("r"), v("r"), v("r"), v("r")),
        [("log<sub>2</sub> 32", ["2<sup>5</sup> = 32"], "5"),
         ("log<sub>3</sub>(%s − 1) = 2" % X, ["3² = %s − 1" % X], "%s = 10" % X),
         ("$500 growing 4%% a year for 3 years", ["500(1.04)³"], "about $562.43")],
        ["Writing log 2 + log 5 = log 7 (it is log 10 = 1).",
         "Using 0.04 instead of 1.04 as the growth factor.",
         "Forgetting that log with no base means base 10."])
    return dict(short="Exponentials and Logarithms", title="ACT Math: Exponential Functions and Logarithms",
                meta="ACT Math practice: 1000 questions on evaluating logarithms, log rules, exponential equations and growth and decay models, with explanations.",
                kb="A logarithm is an exponent", ks="log_b x = y means b^y = x. Use the log rules to combine, and (1 ± r) as the factor in growth and decay.",
                std="Evaluate and solve exponential and logarithmic equations and model exponential growth and decay",
                body=body, sets=sets,
                faq=[("Do I need natural logs on the ACT?", "Rarely. Most questions use base 10 or small bases like 2 and 3."),
                     ("What is the growth factor for 6% growth?", "1.06."),
                     ("How do I solve 2^(x + 1) = 32?", "Write 32 as 2^5, then set the exponents equal: x + 1 = 5, so x = 4.")])


# ============================================================ 7. sequences
def seqq(R, lv):
    k = pick(R, TIER(lv, ("anext", "gnext", "an"), ("an", "gn", "which", "sum"), ("sum", "gn", "an2", "which"), ("gsum", "an2", "sum", "gn")))
    a1, d = nz(R, -20, 30), nz(R, -9, 12)
    if k == "anext":
        xs = [a1 + d * i for i in range(4)]
        return QN("What is the next term of the arithmetic sequence %s, …?" % ", ".join(N(x) for x in xs), xs[3] + d, [xs[3] - d, xs[3] + 2 * d, xs[3] * 2], "The common difference is %s, so the next term is %s + %s = <b>%s</b>." % (N(d), N(xs[3]), P(d), N(xs[3] + d)))
    if k == "gnext":
        a, r = nz(R, -6, 9), R.choice((2, 3, -2, -3, 4))
        xs = [a * r ** i for i in range(4)]
        return QN("What is the next term of the geometric sequence %s, …?" % ", ".join(N(x) for x in xs), xs[3] * r, [xs[3] + (xs[3] - xs[2]), xs[3] * -r, xs[3] * r * r], "The common ratio is %s, so the next term is %s × %s = <b>%s</b>." % (N(r), N(xs[3]), P(r), N(xs[3] * r)))
    if k in ("an", "an2"):
        n = R.randint(10, 60)
        if k == "an2":
            a5 = a1 + 4 * d
            a9 = a1 + 8 * d
            return QN("In an arithmetic sequence, the 5th term is %s and the 9th term is %s. What is the %s term?" % (N(a5), N(a9), ordn(n)), a1 + (n - 1) * d, [a1 + n * d, a5 + (n - 5) * d * 2, a1 + (n - 1) * (a9 - a5)],
                      "The difference is (%s − %s) ÷ 4 = %s. Then %s + (%d − 5)(%s) = <b>%s</b>." % (N(a9), P(a5), N(d), N(a5), n, N(d), N(a1 + (n - 1) * d)))
        return QN("The first term of an arithmetic sequence is %s and the common difference is %s. What is the %s term?" % (N(a1), N(d), ordn(n)), a1 + (n - 1) * d, [a1 + n * d, a1 * (n - 1) * d, d + (n - 1) * a1],
                  "%s<sub>%s</sub> = %s<sub>1</sub> + (%s − 1)%s = %s + %d(%s) = <b>%s</b>." % (v("a"), v("n"), v("a"), v("n"), v("d"), N(a1), n - 1, N(d), N(a1 + (n - 1) * d)))
    if k == "gn":
        a, r = R.randint(1, 9), R.choice((2, 3, -2))
        n = R.randint(5, 9)
        val = a * r ** (n - 1)
        return QN("A geometric sequence has first term %d and common ratio %s. What is the %s term?" % (a, N(r), ordn(n)), val, [a * r ** n, a * r * (n - 1), (a * r) ** (n - 1)], "%s<sub>%s</sub> = %s · %s<sup>%s − 1</sup> = %d · %s<sup>%d</sup> = <b>%s</b>." % (
            v("a"), v("n"), v("a"), v("r"), v("n"), a, P(r), n - 1, N(val)))
    if k == "which":
        a, r = R.randint(1, 9), R.randint(2, 4)
        arith = ", ".join(N(a + r * i) for i in range(4))
        geo = ", ".join(N(a * r ** i) for i in range(4))
        sq = ", ".join(N((a + i) ** 2) for i in range(4))
        fib = ", ".join(N(x) for x in (a, a + 1, 2 * a + 1, 3 * a + 2))
        if R.random() < 0.5:
            return mcq("Which of the following is a geometric sequence?", geo, [arith, sq, fib], "Each term is %d times the one before: <b>%s</b>." % (r, geo))
        return mcq("Which of the following is an arithmetic sequence?", arith, [geo, sq, fib], "The same number (%d) is added each time: <b>%s</b>." % (r, arith))
    if k == "sum":
        n = R.randint(8, 40)
        s = n * (2 * a1 + (n - 1) * d) // 2 if (n * (2 * a1 + (n - 1) * d)) % 2 == 0 else None
        if s is None:
            return None
        an = a1 + (n - 1) * d
        return QN("What is the sum of the first %d terms of the arithmetic sequence that starts %s, %s, %s, …?" % (n, N(a1), N(a1 + d), N(a1 + 2 * d)), s, [n * an, n * (a1 + an), s + an],
                  "The %s term is %s. Sum = %d(%s + %s) ÷ 2 = <b>%s</b>." % (ordn(n), N(an), n, N(a1), P(an), N(s)))
    a, r = R.randint(1, 6), R.choice((2, 3))
    n = R.randint(4, 8)
    s = a * (r ** n - 1) // (r - 1)
    return QN("What is the sum of the first %d terms of the geometric sequence %d, %d, %d, …?" % (n, a, a * r, a * r * r), s, [a * r ** (n - 1), a * r ** n, s - a], "Sum = %s(%s<sup>%s</sup> − 1)/(%s − 1) = %d(%d<sup>%d</sup> − 1)/%d = <b>%s</b>." % (
        v("a"), v("r"), v("n"), v("r"), a, r, n, r - 1, N(s)))


def sequences(G):
    sets = G.sets([(1, seqq)])
    body = lesson(
        "<p><b>Arithmetic</b>: add the same number %s each time. %s<sub>%s</sub> = %s<sub>1</sub> + (%s − 1)%s, and the sum of %s terms is %s(%s<sub>1</sub> + %s<sub>%s</sub>)/2.</p>"
        "<p><b>Geometric</b>: multiply by the same ratio %s each time. %s<sub>%s</sub> = %s<sub>1</sub> · %s<sup>%s − 1</sup>, and the sum of %s terms is %s<sub>1</sub>(%s<sup>%s</sup> − 1)/(%s − 1).</p>" % (
            v("d"), v("a"), v("n"), v("a"), v("n"), v("d"), v("n"), v("n"), v("a"), v("a"), v("n"),
            v("r"), v("a"), v("n"), v("a"), v("r"), v("n"), v("n"), v("a"), v("r"), v("n"), v("r")),
        [("20th term of 7, 11, 15, …", ["7 + 19 × 4"], "83"), ("6th term of 3, 6, 12, …", ["3 · 2⁵"], "96")],
        ["Using n instead of n − 1 in the nth-term formula.",
         "Treating a geometric sequence as arithmetic.",
         "Adding the first and last terms but forgetting to multiply by n and divide by 2."])
    return dict(short="Sequences and Series", title="ACT Math: Arithmetic and Geometric Sequences",
                meta="ACT Math practice: 1000 questions on arithmetic and geometric sequences, nth terms and sums, with every answer explained.",
                kb="Arithmetic adds, geometric multiplies", ks="Find the common difference or ratio first, then use a(n) = a1 + (n − 1)d or a(n) = a1 · r^(n − 1).",
                std="Recognize arithmetic and geometric sequences and find terms and sums",
                body=body, sets=sets,
                faq=[("How do I tell arithmetic from geometric?", "Subtract consecutive terms: a constant difference means arithmetic. Divide them: a constant ratio means geometric."),
                     ("Do I need the sum formulas?", "They save time; you can also add short sequences directly."),
                     ("Why n − 1?", "The first term already counts; you add the difference only n − 1 times to reach the nth term.")])


UNITS = [("number-and-quantity", 1, number_quantity, NQ, "Number and Quantity"),
         ("complex-numbers-and-matrices", 2, complex_matrices, NQ, "Complex numbers and matrices"),
         ("linear-equations-and-inequalities", 3, linear, ALG, "Linear equations, inequalities and lines"),
         ("systems-and-expressions", 4, systems_expr, ALG, "Systems of equations and expressions"),
         ("quadratics-and-polynomials", 5, quadratics, ALG, "Quadratics and polynomials"),
         ("functions", 6, functions, FUN, "Functions"),
         ("exponentials-and-logarithms", 7, exp_log, FUN, "Exponential and logarithmic functions"),
         ("sequences-and-series", 8, sequences, FUN, "Sequences")]
