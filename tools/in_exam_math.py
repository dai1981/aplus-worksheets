# -*- coding: utf-8 -*-
"""
Extra JEE Main mathematics makers (fn(R, lv) -> item) for in_exam: binomial theorem and counting, with numbers chosen
widely. Wrong answers come from real mistakes (ⁿCᵣ₊₁ for ⁿCᵣ, forgetting the power of the coefficient or its sign,
P for C, adding instead of multiplying). M[name] = [(weight, maker)].
"""
from math import comb, factorial, perm
from fractions import Fraction as F
from uk_alsci import tq
from in_common import num


def C(n, k):
    return "<sup>%d</sup>C<sub>%d</sub>" % (n, k)


def N(q, v, ws, e):
    a = num(v)
    out = []
    for w in ws:
        if w is None:
            continue
        s = num(w)
        if s != a and s not in out:
            out.append(s)
    for d in (1, -1, 2, 10):
        if len(out) >= 3:
            break
        s = num(v + d)
        if s != a and s not in out:
            out.append(s)
    return tq(q, a, out[:3], e)


def term(c, p, x="x"):
    if p == 0:
        return num(c)
    s = "" if c == 1 else "−" if c == -1 else num(c)
    return s + x + ("<sup>%d</sup>" % p if p != 1 else "")


def bi_coef(R, lv):
    """coefficient of x^r in (a x + b)^n"""
    n = R.randint(4, 12)
    a, b = R.choice([1, 1, 2, 3, -1, -2]), R.choice([1, 2, 3, -1, -2, -3])
    r = R.randint(1, n - 1)
    v = comb(n, r) * a ** r * b ** (n - r)
    expr = "(%s %s %s)<sup>%d</sup>" % (term(a, 1), "+" if b > 0 else "−", num(abs(b)), n)
    return N("What is the coefficient of x<sup>%d</sup> in the expansion of %s?" % (r, expr), v,
             [comb(n, r), comb(n, r) * a * b, comb(n, r + 1) * a ** r * b ** (n - r), -v],
             "The term with x<sup>%d</sup> is %s(%s)<sup>%d</sup>(%s)<sup>%d</sup>, so the coefficient is <b>%s</b>." % (r, C(n, r), term(a, 1), r, num(b), n - r, num(v)))


def bi_const(R, lv):
    """term independent of x in (x^p + c/x^q)^n"""
    p, q = R.choice([(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (2, 3), (3, 2)])
    n = R.choice([k for k in range(3, 16) if (k * p) % (p + q) == 0])
    r = n * p // (p + q)
    c = R.choice([1, 2, 3, -1, -2])
    v = comb(n, r) * c ** r
    expr = "(%s %s %s/x%s)<sup>%d</sup>" % (term(1, p), "+" if c > 0 else "−", num(abs(c)), "<sup>%d</sup>" % q if q > 1 else "", n)
    return N("What is the term independent of x in the expansion of %s?" % expr, v, [comb(n, r), comb(n, r + 1) * c ** (r + 1), comb(n, r) * c, -v],
             "T<sub>r+1</sub> has x<sup>%d(%d − r) − %dr</sup>; this is x⁰ when r = %d, so the term is %s × (%s)<sup>%d</sup> = <b>%s</b>." % (p, n, q, r, C(n, r), num(c), r, num(v)))


def bi_misc(R, lv):
    k = R.choice(["count", "sum", "mid", "greatest", "odd"])
    n = R.randint(4, 20)
    if k == "count":
        return N("How many terms are there in the expansion of (a + b)<sup>%d</sup>?" % n, n + 1, [n, n + 2, 2 * n], "There are n + 1 = <b>%d</b> terms." % (n + 1))
    if k == "sum":
        return N("What is the sum of all the binomial coefficients in the expansion of (1 + x)<sup>%d</sup>?" % n, 2 ** n, [2 ** (n - 1), n * n, 2 * n], "Put x = 1: 2<sup>%d</sup> = <b>%s</b>." % (n, num(2 ** n)))
    if k == "odd":
        return N("What is the sum of the binomial coefficients %s + %s + %s + … in the expansion of (1 + x)<sup>%d</sup>?" % (C(n, 0), C(n, 2), C(n, 4), n), 2 ** (n - 1), [2 ** n, 2 ** (n - 2), n * (n - 1) // 2],
                 "The even-place and odd-place coefficients have equal sums, each 2<sup>n−1</sup> = <b>%s</b>." % num(2 ** (n - 1)))
    if k == "mid":
        m = 2 * R.randint(2, 8)
        a, b = R.choice([1, 2, 3]), R.choice([1, 2, 3])
        v = comb(m, m // 2) * a ** (m // 2) * b ** (m // 2)
        return N("What is the coefficient of the middle term in the expansion of (%s + %s)<sup>%d</sup>?" % (term(a, 1), term(b, 1, "y"), m), v, [comb(m, m // 2), comb(m, m // 2 + 1) * a ** (m // 2) * b ** (m // 2), v * 2],
                 "There are %d terms; the middle one is T<sub>%d</sub> = %s(%s)<sup>%d</sup>(%s)<sup>%d</sup>, coefficient <b>%s</b>." % (m + 1, m // 2 + 1, C(m, m // 2), term(a, 1), m // 2, term(b, 1, "y"), m // 2, num(v)))
    r = R.randint(1, n - 1)
    return N("What is the value of %s + %s?" % (C(n, r), C(n, r - 1)), comb(n + 1, r), [comb(n, r) * comb(n, r - 1), comb(n + 1, r + 1), comb(n, r)], "Pascal's rule: %s + %s = %s = <b>%s</b>." % (C(n, r), C(n, r - 1), C(n + 1, r), num(comb(n + 1, r))))


def pc_count(R, lv):
    k = R.choice(["perm", "comb", "word", "circle", "comm", "team", "digits", "lines", "hand", "tri", "atleast", "together"])
    n = R.randint(5, 14)
    if k == "hand":
        m = R.randint(5, 60)
        return N("At a meeting each of %d people shakes hands once with every other person. How many handshakes are there?" % m, comb(m, 2), [m * (m - 1), m * m, comb(m, 2) + m], "%s = <b>%s</b>." % (C(m, 2), num(comb(m, 2))))
    if k == "tri":
        m = R.randint(5, 30)
        return N("How many triangles can be formed by joining %d points in a plane, no three of which are in a line?" % m, comb(m, 3), [perm(m, 3), comb(m, 2), m ** 3 // 6], "%s = <b>%s</b>." % (C(m, 3), num(comb(m, 3))))
    if k == "atleast":
        m = R.randint(3, 15)
        return N("A shop has %d different kinds of fruit. In how many ways can a customer choose at least one kind?" % m, 2 ** m - 1, [2 ** m, m * m, 2 ** (m - 1)], "Each kind is in or out: 2<sup>%d</sup> − 1 = <b>%s</b>." % (m, num(2 ** m - 1)))
    if k == "together":
        g, t = R.randint(3, 8), R.randint(2, 5)
        v = factorial(g + 1) * factorial(t)
        return N("%d boys and %d girls stand in a line. In how many ways can they stand if the %d girls must be together?" % (g, t, t), v, [factorial(g + t), factorial(g + 1), factorial(g) * factorial(t)],
                 "Treat the girls as one block: (%d + 1)! × %d! = <b>%s</b>." % (g, t, num(v)))
    r = R.randint(2, min(5, n - 1))
    if k == "perm":
        return N("In how many ways can %d of %d different books be arranged in a row on a shelf?" % (r, n), perm(n, r), [comb(n, r), n ** r, factorial(n)], "<sup>%d</sup>P<sub>%d</sub> = %d!/%d! = <b>%s</b>." % (n, r, n, n - r, num(perm(n, r))))
    if k == "comb":
        return N("In how many ways can %d students be chosen from a class of %d?" % (r, n), comb(n, r), [perm(n, r), comb(n, r - 1), n * r], "%s = <b>%s</b>." % (C(n, r), num(comb(n, r))))
    if k == "word":
        w = R.choice(["APPLE", "BANANA", "LETTER", "COFFEE", "PEPPER", "BALLOON", "SUCCESS", "COMMITTEE", "MISSISSIPPI", "ARRANGE", "GARDEN", "MOTHER", "PENCIL", "INDIA", "KERALA", "ASSAM", "AGRA", "DELHI", "NAGPUR", "STATISTICS", "ENGINEER", "TOMATO", "PAPAYA"])
        from collections import Counter
        cnt = Counter(w)
        v = factorial(len(w))
        for c in cnt.values():
            v //= factorial(c)
        rep = [c for c in cnt.values() if c > 1]
        return N("How many different arrangements can be made of all the letters of the word %s?" % w, v, [factorial(len(w)), v * 2 if rep else factorial(len(w) - 1), v // 2 if rep and v % 2 == 0 else v + 1],
                 "%d letters%s: %d!%s = <b>%s</b>." % (len(w), "" if not rep else " with repeats " + ", ".join("%s × %d" % (ch, c) for ch, c in sorted(cnt.items()) if c > 1), len(w),
                                                         "" if not rep else " ÷ (" + " × ".join("%d!" % c for c in rep) + ")", num(v)))
    if k == "circle":
        return N("In how many ways can %d people sit round a circular table?" % n, factorial(n - 1), [factorial(n), factorial(n - 1) // 2, factorial(n - 2)], "Fix one person: (n − 1)! = %d! = <b>%s</b>." % (n - 1, num(factorial(n - 1))))
    if k == "comm":
        a, b = R.randint(4, 9), R.randint(3, 8)
        x, y = R.randint(1, 3), R.randint(1, 3)
        v = comb(a, x) * comb(b, y)
        return N("A committee of %d men and %d women is to be chosen from %d men and %d women. In how many ways can this be done?" % (x, y, a, b), v, [comb(a, x) + comb(b, y), comb(a + b, x + y), perm(a, x) * perm(b, y)],
                 "%s × %s = %d × %d = <b>%s</b>." % (C(a, x), C(b, y), comb(a, x), comb(b, y), num(v)))
    if k == "team":
        m = R.randint(8, 16)
        s = R.randint(3, 7)
        v = comb(m - 1, s - 1)
        return N("A team of %d is to be chosen from %d players, and the captain must always be in it. In how many ways can the team be chosen?" % (s, m), v, [comb(m, s), comb(m - 1, s), perm(m - 1, s - 1)],
                 "Choose the other %d from %d: %s = <b>%s</b>." % (s - 1, m - 1, C(m - 1, s - 1), num(v)))
    if k == "digits":
        d = R.randint(3, 5)
        pool = R.randint(d, 9)
        v = perm(pool, d)
        return N("How many %d-digit numbers can be made from the digits 1 to %d if no digit is repeated?" % (d, pool), v, [pool ** d, comb(pool, d), perm(pool, d - 1)], "<sup>%d</sup>P<sub>%d</sub> = <b>%s</b>." % (pool, d, num(v)))
    m = R.randint(5, 15)
    if R.random() < 0.5:
        return N("How many straight lines can be drawn through %d points in a plane, no three of which are in a line?" % m, comb(m, 2), [perm(m, 2), m * m, comb(m, 3)], "%s = <b>%s</b>." % (C(m, 2), num(comb(m, 2))))
    return N("How many diagonals does a polygon with %d sides have?" % m, comb(m, 2) - m, [comb(m, 2), m * (m - 3), comb(m, 2) + m], "%s − %d = <b>%s</b>." % (C(m, 2), m, num(comb(m, 2) - m)))


# ------------------------------------------------------------ differential equations
def de_order(R, lv):
    o, d = R.randint(1, 3), R.randint(1, 3)
    D = {1: "dy/dx", 2: "d²y/dx²", 3: "d³y/dx³"}
    lower = D[o - 1] if o > 1 else "y"
    extra = R.choice(["x", "sin x", "x²", "e<sup>x</sup>"])
    eq = "(%s)<sup>%d</sup> + %d(%s) + y = %s" % (D[o], d, R.randint(2, 7), lower, extra) if d > 1 else "%s + %d(%s)<sup>%d</sup> + y = %s" % (D[o], R.randint(2, 7), lower, R.randint(2, 3), extra)
    if R.random() < 0.5:
        return tq("What is the order of the differential equation %s?" % eq, num(o), [num(x) for x in (1, 2, 3, 4) if x != o][:3],
                  "The order is the highest derivative that appears: %s, so the order is <b>%d</b>." % (D[o], o))
    return tq("What is the degree of the differential equation %s?" % eq, num(d), [num(x) for x in (1, 2, 3, 4) if x != d][:3],
              "The degree is the power of the highest-order derivative (%s) once the equation is a polynomial in derivatives: <b>%d</b>." % (D[o], d))


def de_if(R, lv):
    k = R.choice([1, 2, 3, -1, -2, 4])
    form = R.choice(("const", "x", "tan", "inv"))
    if form == "const":
        P, ans, wr = num(k), "e<sup>%s</sup>" % term(k, 1), ["e<sup>%s</sup>" % term(-k, 1), "e<sup>%s</sup>" % term(k, 2), term(k, 1)]
    elif form == "x":
        P, ans, wr = term(k, 1), "e<sup>%s</sup>" % ("x²/2" if k == 1 else "%s/2" % term(k, 2) if k % 2 else term(k // 2, 2)), ["e<sup>%s</sup>" % term(k, 1), "e<sup>%s</sup>" % term(k, 2), "e<sup>−%s</sup>" % ("x²/2" if k == 1 else term(abs(k), 2))]
    elif form == "tan":
        P, ans, wr = "tan x", "sec x", ["cos x", "e<sup>tan x</sup>", "log(sec x)"]
    else:
        k = abs(k)
        P = "%s/x" % num(k) if k > 1 else "1/x"
        ans = "x<sup>%d</sup>" % k if k > 1 else "x"
        wr = ["x<sup>%d</sup>" % (k + 1), "1/x<sup>%d</sup>" % k if k > 1 else "1/x", "e<sup>%s</sup>" % ("x" if k == 1 else term(k, 1))]
    Q = R.choice(["x", "x²", "sin x", "e<sup>x</sup>", "cos x", "1"])
    return tq("What is the integrating factor of dy/dx + (%s)y = %s?" % (P, Q), ans, wr,
              "For dy/dx + Py = Q the integrating factor is e<sup>∫P dx</sup>. Here ∫(%s) dx gives an integrating factor of <b>%s</b>." % (P, ans))


def de_growth(R, lv):
    k = R.choice([2, 3, 4, 5])
    t = R.choice([2, 3, 4, 5, 10])
    n = R.randint(2, 4)
    if R.random() < 0.5:
        return N("A population grows at a rate proportional to its size and doubles in %d years. How many times its starting size will it be after %d years?" % (t, t * n),
                 2 ** n, [2 * n, 2 ** (n - 1), 2 ** (n + 1), n], "P = P<sub>0</sub>e<sup>kt</sup> doubles every %d years, so after %d years it has doubled %d times: 2<sup>%d</sup> = <b>%d</b>." % (t, t * n, n, n, 2 ** n))
    return tq("The rate of change of y is proportional to y, with dy/dt = %dy and y = %d when t = 0. Which is y?" % (k, n),
              "%de<sup>%dt</sup>" % (n, k), ["%de<sup>%dt</sup>" % (k, n), "e<sup>%dt</sup> + %d" % (k, n - 1), "%de<sup>t/%d</sup>" % (n, k)],
              "Separate the variables: dy/y = %d dt, so ln y = %dt + c and y = Ce<sup>%dt</sup>. With y(0) = %d, <b>y = %de<sup>%dt</sup></b>." % (k, k, k, n, n, k))


def de_check(R, lv):
    k = R.randint(2, 12)
    A = R.randint(2, 9)
    kind = R.choice(("shm", "exp", "lin"))
    if kind == "shm":
        q = "Which function is a solution of d²y/dx² + %dy = 0?" % (k * k)
        ans = "y = %d sin %dx" % (A, k)
        wr = ["y = %de<sup>%dx</sup>" % (A, k), "y = %d sin %dx" % (A, k * k), "y = %dx<sup>2</sup>" % k]
        e = "y = %d sin %dx gives y'' = −%d × %d sin %dx, so y'' + %dy = 0." % (A, k, k * k, A, k, k * k)
    elif kind == "exp":
        q = "Which function is a solution of dy/dx = %dy?" % k
        ans = "y = %de<sup>%dx</sup>" % (A, k)
        wr = ["y = %de<sup>x</sup>" % k, "y = %de<sup>x/%d</sup>" % (A, k), "y = %dx<sup>%d</sup>" % (A, k)]
        e = "y = %de<sup>%dx</sup> gives dy/dx = %d × %de<sup>%dx</sup> = %dy." % (A, k, k, A, k, k)
    else:
        q = "Which function is a solution of x(dy/dx) = %dy?" % k
        ans = "y = %dx<sup>%d</sup>" % (A, k)
        wr = ["y = %de<sup>%dx</sup>" % (A, k), "y = %dx" % (A * k), "y = %dx<sup>%d</sup>" % (A, k + 1)]
        e = "y = %dx<sup>%d</sup> gives x(dy/dx) = x × %dx<sup>%d</sup> = %dy." % (A, k, A * k, k - 1, k)
    return tq(q, ans, wr, e + " The answer is <b>%s</b>." % ans)


def de_form(R, lv):
    n = R.randint(1, 4)
    fams = {1: ("y = Ae<sup>3x</sup>", "y = mx (lines through the origin)", "y = Ax<sup>2</sup>"),
            2: ("y = A cos x + B sin x", "y = Ae<sup>x</sup> + Be<sup>−x</sup>", "y = mx + c (all straight lines)"),
            3: ("y = Ax<sup>2</sup> + Bx + C", "y = Ae<sup>x</sup> + Be<sup>2x</sup> + Ce<sup>3x</sup>", "all circles in a plane"),
            4: ("y = Ax<sup>3</sup> + Bx<sup>2</sup> + Cx + D", "y = (A + Bx)e<sup>x</sup> + C cos x + D sin x", "y = Ae<sup>x</sup> + Be<sup>−x</sup> + C sin x + D cos x")}
    f = R.choice(fams[n])
    return tq("What is the order of the differential equation formed from the family %s, where the letters A, B, C, D, m, c are arbitrary constants?" % f,
              num(n), [num(x) for x in (1, 2, 3, 4) if x != n],
              "The order equals the number of arbitrary constants that must be removed: <b>%d</b>." % n)


def L(*fs):
    return [(4.0, f) for f in fs]


M = {"bin": L(bi_coef, bi_const, bi_misc), "pc": L(pc_count), "de": [(14.0, f) for f in (de_order, de_if, de_growth, de_check, de_form)]}
