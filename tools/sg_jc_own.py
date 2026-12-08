# -*- coding: utf-8 -*-
"""
Hand-made question makers for Singapore H2 Mathematics (9758) topics that the UK A level units do not cover:
4.1 complex numbers in cartesian form, 4.2 complex numbers in polar (exponential) form and 5.2 Maclaurin series.
Every maker takes a random.Random and returns an item (uk_alevel_own.item) or None. Arguments are principal
arguments in (−π, π]. Wrong answers come from real mistakes: i² taken as +1, forgetting the conjugate, adding
moduli instead of multiplying them, an argument outside the principal range, a missing factorial.
"""
from fractions import Fraction as F
from uk_alevel_own import item, n, MINUS

I = "<i>i</i>"
Z = "<i>z</i>"
X = "<i>x</i>"


def fr(v):
    """Fraction -> HTML fraction (or integer)"""
    v = F(v)
    if v.denominator == 1:
        return n(v)
    s = "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (abs(v.numerator), v.denominator)
    return (MINUS if v < 0 else "") + s


def cx(a, b):
    """a + bi with integers or Fractions"""
    a, b = F(a), F(b)
    if b == 0:
        return n(a)
    bi = (I if abs(b) == 1 else n(abs(b)) + I)
    if a == 0:
        return (MINUS if b < 0 else "") + bi
    return "%s %s %s" % (n(a), "−" if b < 0 else "+", bi)


def cxf(a, b):
    """a + bi with HTML fractions"""
    a, b = F(a), F(b)
    if b == 0:
        return fr(a)
    bb = abs(b)
    bi = I if bb == 1 else fr(bb) + I
    if a == 0:
        return (MINUS if b < 0 else "") + bi
    return "%s %s %s" % (fr(a), "−" if b < 0 else "+", bi)


def mul(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def nz(r, lo=-6, hi=6, zero=False):
    while True:
        v = r.randint(lo, hi)
        if v or zero:
            return v


# ---------------------------------------------------------------- 4.1 cartesian form

def c_addmul(r):
    z, w = (nz(r), nz(r)), (nz(r), nz(r))
    k = r.random()
    if k < 0.3:
        a, b = nz(r, 2, 5), nz(r, 2, 4)
        right = cx(a * z[0] - b * w[0], a * z[1] - b * w[1])
        wr = [cx(a * z[0] + b * w[0], a * z[1] + b * w[1]), cx(a * z[0] - b * w[0], a * z[1] + b * w[1]), cx(a * z[0] - w[0], a * z[1] - w[1])]
        return item("Given %s = %s and <i>w</i> = %s, find %d%s − %d<i>w</i>." % (Z, cx(*z), cx(*w), a, Z, b), right, wr,
                    "Multiply each number and then subtract real parts and imaginary parts separately: <b>%s</b>." % right)
    p = mul(z, w)
    right = cx(*p)
    wr = [cx(z[0] * w[0] + z[1] * w[1], p[1]), cx(z[0] * w[0], z[1] * w[1]), cx(p[0], z[0] * w[1] - z[1] * w[0]), cx(-p[0], p[1])]
    return item("Express (%s)(%s) in the form <i>a</i> + <i>b</i>%s." % (cx(*z), cx(*w), I), right, wr,
                "Expand: %s + %s%s + %s%s + %s%s². Since %s² = −1, the answer is <b>%s</b>." % (n(z[0] * w[0]), n(z[0] * w[1]), I, n(z[1] * w[0]), I,
                                                                                    n(z[1] * w[1]), I, I, right))


def c_divide(r):
    q = (nz(r, -5, 5), nz(r, -5, 5))
    d = (nz(r, -4, 4), nz(r, -4, 4))
    num_ = mul(q, d)
    right = cx(*q)
    m = d[0] ** 2 + d[1] ** 2
    plain = (F(num_[0], d[0]), F(num_[1], d[1]))
    wr = [cxf(*plain), cx(q[0], -q[1]), cx(-q[0], q[1]), cxf(F(num_[0], m), F(num_[1], m)) if m != 1 else cx(q[1], q[0])]
    return item("Express (%s) ÷ (%s) in the form <i>a</i> + <i>b</i>%s." % (cx(*num_), cx(*d), I), right, wr,
                "Multiply the top and bottom by the conjugate %s. The bottom becomes %d² + %d² = %d, and the top becomes %s. Divide: <b>%s</b>." % (
                    cx(d[0], -d[1]), d[0], d[1], m, cx(q[0] * m, q[1] * m), right))


TRIPLES = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20)]


def c_modulus(r):
    a, b, c = r.choice(TRIPLES)
    if r.random() < 0.5:
        a, b = b, a
    a, b = a * r.choice([1, -1]), b * r.choice([1, -1])
    if r.random() < 0.6:
        return item("Find |%s| for %s = %s." % (Z, Z, cx(a, b)), n(c), [n(abs(a) + abs(b)), n(c * c), n(abs(a - b)) if abs(a - b) != c else n(c + 1)],
                    "|%s| = √(%d² + %d²) = √%d = <b>%d</b>." % (Z, a, b, c * c, c))
    return item("For %s = %s, find %s%s*." % (Z, cx(a, b), Z, Z), n(c * c), [n(a * a - b * b), cx(a * a - b * b, 2 * a * b), n(c)],
                "%s%s* = |%s|² = %d² + %d² = <b>%d</b>. It is always real." % (Z, Z, Z, a, b, c * c))


def c_equal(r):
    x, y = nz(r), nz(r)
    p, q, s, t = nz(r, 1, 3), nz(r, -3, 3), nz(r, 1, 3), nz(r, -3, 3)
    if p * t - q * s == 0:
        return None
    re_, im_ = p * x + q * y, s * x + t * y
    lhs = "(%s) + (%s)%s" % (_lin(p, q), _lin(s, t), I)
    right = "%s = %s, %s = %s" % (X, n(x), "<i>y</i>", n(y))
    wr = ["%s = %s, %s = %s" % (X, n(y), "<i>y</i>", n(x)), "%s = %s, %s = %s" % (X, n(-x), "<i>y</i>", n(y)), "%s = %s, %s = %s" % (X, n(x), "<i>y</i>", n(-y)),
          "%s = %s, %s = %s" % (X, n(re_), "<i>y</i>", n(im_))]
    return item("Real numbers %s and <i>y</i> satisfy %s = %s. Find %s and <i>y</i>." % (X, lhs, cx(re_, im_), X), right, wr,
                "Compare real parts: %s = %d. Compare imaginary parts: %s = %d. Solving gives <b>%s</b>." % (_lin(p, q), re_, _lin(s, t), im_, right))


def _lin(p, q):
    a = (X if p == 1 else "%d%s" % (p, X))
    b = "<i>y</i>" if abs(q) == 1 else "%d<i>y</i>" % abs(q)
    return "%s %s %s" % (a, "−" if q < 0 else "+", b)


def c_quad(r):
    p, q = nz(r, -5, 5, True), nz(r, 1, 6)
    b, c = -2 * p, p * p + q * q
    eq = "%s² %s + %d = 0" % (Z, ("− %d%s" % (abs(b), Z) if b < 0 else "+ %d%s" % (b, Z)) if b else "", c)
    eq = eq.replace("  ", " ")
    right = "%s = %s ± %s" % (Z, n(p), (I if q == 1 else "%d%s" % (q, I))) if p else "%s = ±%s" % (Z, I if q == 1 else "%d%s" % (q, I))
    qs = lambda k: I if k == 1 else "%d%s" % (k, I)
    if p:
        wr = ["%s = %s ± %s" % (Z, n(-p), qs(q)), "%s = %s ± %s" % (Z, n(p), qs(2 * q)), "%s = %s ± %d" % (Z, n(p), q), "%s = %s ± %s" % (Z, n(q), qs(abs(p)))]
    else:
        wr = ["%s = ±%d" % (Z, q), "%s = ±%s" % (Z, qs(2 * q)), "%s = ±%s" % (Z, qs(q * q)), "%s = ±%d" % (Z, q * q)]
    return item("Solve %s." % eq, right, wr,
                "Discriminant %d² − 4(%d) = %d &lt; 0, so the roots are complex: %s = (%d ± √(%d))/2 = <b>%s</b>." % (b, c, b * b - 4 * c, Z, -b, b * b - 4 * c,
                                                                                                         right.split(" = ")[1]))


def c_conjroot(r):
    p, q, k = nz(r, -4, 4), nz(r, 1, 4), nz(r, -5, 5)
    # (z − k)(z² − 2pz + p² + q²)
    s, m = -2 * p, p * p + q * q
    c3, c2, c1, c0 = 1, s - k, m - k * s, -k * m
    poly = _poly3(c2, c1, c0)
    if r.random() < 0.5:
        right = cx(p, -q)
        return item("The equation %s = 0 has real coefficients, and %s is one root. Which is another root?" % (poly, cx(p, q)), right,
                    [cx(-p, q), cx(-p, -q), cx(q, p), n(-k)],
                    "Complex roots of a polynomial with real coefficients come in conjugate pairs, so <b>%s</b> is also a root." % right)
    return item("The equation %s = 0 has a root %s. Find the real root." % (poly, cx(p, q)), n(k), [n(-k), n(m), n(c0)],
                "The roots %s and %s give the factor %s² %s %s + %d. Divide: the other factor is %s − %s, so the real root is <b>%s</b>." % (
                    cx(p, q), cx(p, -q), Z, "−" if s < 0 else "+", ("%d%s" % (abs(s), Z)) if abs(s) != 1 else Z, m, Z, n(k), n(k)))


def _poly3(c2, c1, c0):
    out = "%s³" % Z
    for c, t in ((c2, Z + "²"), (c1, Z), (c0, "")):
        if c == 0:
            continue
        mag = abs(c)
        term = ("%d" % mag if (mag != 1 or not t) else "") + t
        out += " %s %s" % ("−" if c < 0 else "+", term)
    return out


def c_sqrt(r):
    p, q = nz(r, 1, 5), nz(r, -5, 5)
    a, b = p * p - q * q, 2 * p * q
    right = "±(%s)" % cx(p, q)
    return item("Find the square roots of %s." % cx(a, b), right, ["±(%s)" % cx(p, -q), "±(%s)" % cx(q, p), "±(%s)" % cx(a // 2 if a % 2 == 0 else p + 1, q)],
                "Let (<i>x</i> + <i>y</i>%s)² = %s: <i>x</i>² − <i>y</i>² = %d and 2<i>xy</i> = %d. Then <i>x</i> = %d, <i>y</i> = %d, so the roots are <b>%s</b>." % (
                    I, cx(a, b), a, b, p, q, right))


def c_conj_eq(r):
    a, b = nz(r), nz(r)
    k = r.choice([2, 3])
    # z + k z* = (1+k)a + (1−k)b i
    re_, im_ = (1 + k) * a, (1 - k) * b
    right = cx(a, b)
    return item("Find the complex number %s such that %s + %d%s* = %s." % (Z, Z, k, Z, cx(re_, im_)), right,
                [cx(a, -b), cx(-a, b), cxf(F(re_, 1 + k), F(im_, 1 + k))],
                "Let %s = <i>x</i> + <i>y</i>%s, so %s* = <i>x</i> − <i>y</i>%s. Then %d<i>x</i> = %d and %d<i>y</i> = %d, giving <b>%s</b>." % (
                    Z, I, Z, I, 1 + k, re_, 1 - k, im_, right))


def c_powers_i(r):
    k = r.randint(5, 60)
    val = [("1", 0), (I, 1), (MINUS + "1", 2), (MINUS + I, 3)]
    right = val[k % 4][0]
    return item("Simplify %s<sup>%d</sup>." % (I, k), right, [v for v, _ in val if v != right],
                "The powers of %s repeat every 4: %s<sup>4</sup> = 1. %d = 4 × %d + %d, so %s<sup>%d</sup> = %s<sup>%d</sup> = <b>%s</b>." % (
                    I, I, k, k // 4, k % 4, I, k, I, k % 4, right))


# ---------------------------------------------------------------- 4.2 polar and exponential form

def pi(t):
    """Fraction multiple of π -> text"""
    t = F(t)
    if t == 0:
        return "0"
    s = MINUS if t < 0 else ""
    t = abs(t)
    num_ = "" if t.numerator == 1 else str(t.numerator)
    return s + num_ + "π" + ("" if t.denominator == 1 else "/%d" % t.denominator)


def principal(t):
    t = F(t)
    while t > 1:
        t -= 2
    while t <= -1:
        t += 2
    return t


def ex(r_, t):
    """r e^{iθ}"""
    t = F(t)
    if t == 0:
        ang = "0"
    else:
        ang = "%s(%s)" % (I, pi(t)) if (t.denominator != 1 or t < 0) else "%sπ" % I
    return "%se<sup>%s</sup>" % ("" if r_ == "1" else r_, ang)


# cartesian strings for 2·(cos θ + i sin θ) at multiples of π/6, and √2·(…) at multiples of π/4
def _part(c, root):
    """c·√root with integer c"""
    if c == 0:
        return None
    if root == 1:
        return n(c)
    return (MINUS if c < 0 else "") + ("" if abs(c) == 1 else str(abs(c))) + "√%d" % root


def cart(k, t):
    """k·2(cos t + i sin t) for t in sixths, or k·√2(…) for t in quarters (t principal, Fraction)"""
    t = F(t)
    if t.denominator in (1, 2, 3, 6):
        six = int(t * 6) % 12
        table = {0: ((2, 1), (0, 1)), 1: ((1, 3), (1, 1)), 2: ((1, 1), (1, 3)), 3: ((0, 1), (2, 1)), 4: ((-1, 1), (1, 3)), 5: ((-1, 3), (1, 1)),
                 6: ((-2, 1), (0, 1)), 7: ((-1, 3), (-1, 1)), 8: ((-1, 1), (-1, 3)), 9: ((0, 1), (-2, 1)), 10: ((1, 1), (-1, 3)), 11: ((1, 3), (-1, 1))}
        (ac, ar), (bc, br) = table[six]
        mod = "%d" % (2 * k)
    else:
        q = int(t * 4) % 8
        table = {1: ((1, 1), (1, 1)), 3: ((-1, 1), (1, 1)), 5: ((-1, 1), (-1, 1)), 7: ((1, 1), (-1, 1))}
        (ac, ar), (bc, br) = table[q]
        mod = "√2" if k == 1 else "%d√2" % k
    a, b = _part(ac * k, ar), _part(bc * k, br)
    if b is None:
        return a, mod
    bs = b.lstrip(MINUS)
    bi = I if bs == "1" else bs + I
    if a is None:
        return (MINUS if b.startswith(MINUS) else "") + bi, mod
    return "%s %s %s" % (a, "−" if b.startswith(MINUS) else "+", bi), mod


ANG = [F(k, 6) for k in range(-5, 7) if k] + [F(k, 4) for k in (-3, -1, 1, 3)]


def p_arg(r):
    t = r.choice(ANG)
    k = r.choice([1, 1, 2, 3])
    z, mod = cart(k, t)
    if r.random() < 0.55:
        alt = principal(t + 1) if t.denominator > 1 else F(1, 2)
        wr = [pi(-t) if t != 1 else "π/2", pi(t + 2) if t < 0 else pi(t - 2), pi(alt), pi(F(1, 2) - t) if F(1, 2) - t != t else pi(t / 2)]
        return item("Find arg %s, where %s = %s. Give the principal argument." % (Z, Z, z), pi(t), wr,
                    "Plot %s on an Argand diagram to find the quadrant. The principal argument lies in (−π, π], so arg %s = <b>%s</b>." % (z, Z, pi(t)))
    if "√2" in mod:
        wr = [str(2 * k), str(k), str(2 * k * k)]
    else:
        wr = [str(4 * k * k), str(k), "%d√2" % k]
    return item("Find |%s|, where %s = %s." % (Z, Z, z), mod, wr, "|%s| = √(<i>a</i>² + <i>b</i>²) = <b>%s</b>." % (Z, mod))


def p_toexp(r):
    t = r.choice(ANG)
    k = r.choice([1, 2])
    z, mod = cart(k, t)
    right = ex(mod, t)
    wr = [ex(mod, -t), ex(mod, t + 2) if t < 0 else ex(mod, t - 2), ex(mod, principal(t + 1)),
          ex(str(2 * k) if "√2" in mod else str(4 * k * k), t)]
    return item("Express %s in the form <i>r</i>e<sup><i>i</i>θ</sup>, where <i>r</i> &gt; 0 and −π &lt; θ ≤ π." % z, right, wr,
                "<i>r</i> = |%s| = %s and θ = arg %s = %s, so <b>%s</b>." % (z, mod, Z, pi(t), right))


def p_tocart(r):
    t = r.choice(ANG)
    k = r.choice([1, 2])
    z, mod = cart(k, t)
    wr = [cart(k, -t)[0], cart(k, principal(t + 1))[0], cart(k, principal(F(1, 2) - t))[0]]
    return item("Express %s in the form <i>a</i> + <i>b</i>%s." % (ex(mod, t), I), z, wr,
                "%s(cos %s + %s sin %s) = <b>%s</b>." % (mod, pi(t), I, pi(t), z))


def p_muldiv(r):
    r1, r2 = r.randint(2, 6), r.randint(2, 5)
    t1, t2 = r.choice(ANG), r.choice(ANG)
    if r.random() < 0.5:
        rr, tt = r1 * r2, principal(t1 + t2)
        q = "Given %s = %s and <i>w</i> = %s, find %s<i>w</i> in the form <i>r</i>e<sup><i>i</i>θ</sup> with −π &lt; θ ≤ π." % (Z, ex(str(r1), t1), ex(str(r2), t2), Z)
        raw = t1 + t2
        wr = [ex(str(r1 + r2), tt), ex(str(rr), principal(t1 - t2)), ex(str(rr), raw) if raw != tt else ex(str(rr), -tt), ex(str(r1 * r2 * 2), tt)]
        e = "Multiply the moduli: %d × %d = %d. Add the arguments: %s + %s = %s%s. So %s<i>w</i> = <b>%s</b>." % (
            r1, r2, rr, pi(t1), pi(t2), pi(raw), " = %s after adjusting to (−π, π]" % pi(tt) if raw != tt else "", Z, ex(str(rr), tt))
        return item(q, ex(str(rr), tt), wr, e)
    num_ = r1 * r2
    tt = principal(t1 - t2)
    q = "Given %s = %s and <i>w</i> = %s, find %s/<i>w</i> in the form <i>r</i>e<sup><i>i</i>θ</sup> with −π &lt; θ ≤ π." % (Z, ex(str(num_), t1), ex(str(r2), t2), Z)
    raw = t1 - t2
    wr = [ex(str(num_ - r2), tt), ex(str(r1), principal(t1 + t2)), ex(str(r1), raw) if raw != tt else ex(str(r1), -tt), ex(str(r2), tt)]
    return item(q, ex(str(r1), tt), wr, "Divide the moduli: %d ÷ %d = %d. Subtract the arguments: %s − (%s) = %s%s. So <b>%s</b>." % (
        num_, r2, r1, pi(t1), pi(t2), pi(raw), " = %s after adjusting" % pi(tt) if raw != tt else "", ex(str(r1), tt)))


def p_power(r):
    base = r.choice([("1 + %s" % I, "√2", F(1, 4), 2), ("1 − %s" % I, "√2", F(-1, 4), 2), ("√3 + %s" % I, "2", F(1, 6), 4), ("1 + √3%s" % I, "2", F(1, 3), 4),
                     ("−1 + %s" % I, "√2", F(3, 4), 2), ("√3 − %s" % I, "2", F(-1, 6), 4)])
    z, mod, t, sq = base
    k = r.randint(3, 10)
    if sq == 4:
        rk = 2 ** k
    elif k % 2 == 0:
        rk = 2 ** (k // 2)
    else:
        return None
    if rk > 1024:
        return None
    tt = principal(t * k)
    if r.random() < 0.5:
        right = ex(str(rk), tt)
        wr = [ex(str(rk), t * k) if t * k != tt else ex(str(rk), -tt), ex(str(k * int(mod.lstrip("√")) if "√" not in mod else k * 2), tt), ex(str(rk), principal(t + k)),
              ex(str(rk * 2), tt)]
        return item("Express (%s)<sup>%d</sup> in the form <i>r</i>e<sup><i>i</i>θ</sup> with −π &lt; θ ≤ π." % (z, k), right, wr,
                    "%s = %s, so the power is %s<sup>%d</sup>e<sup><i>i</i>(%s)</sup>. %s<sup>%d</sup> = %d and %d × %s = %s%s. Answer: <b>%s</b>." % (
                        z, ex(mod, t), mod, k, pi(t * k), mod, k, rk, k, pi(t), pi(t * k), " → %s" % pi(tt) if t * k != tt else "", right))
    # smallest n for which z^n is real / purely imaginary
    kind = r.choice(["real", "imag"])
    for m in range(1, 13):
        a = t * m
        if (kind == "real" and a.denominator == 1) or (kind == "imag" and (a - F(1, 2)).denominator == 1):
            break
    else:
        return None
    word = "real" if kind == "real" else "purely imaginary"
    return item("Find the smallest positive integer <i>n</i> for which (%s)<sup><i>n</i></sup> is %s." % (z, word), str(m),
                [str(m + 1), str(2 * m), str(max(1, m - 1)) if m > 1 else str(m + 3), str(m + 2)],
                "arg(%s) = %s, so arg((%s)<sup><i>n</i></sup>) = <i>n</i> × %s. It is %s when this is a multiple of %s: smallest <i>n</i> = <b>%d</b>." % (
                    z, pi(t), z, pi(t), word, "π" if kind == "real" else "π/2 (an odd multiple)", m))


def p_conj(r):
    t = r.choice([x for x in ANG if x != 1])
    rr = r.randint(2, 6)
    if r.random() < 0.5:
        return item("Given %s = %s, find arg(%s*)." % (Z, ex(str(rr), t), Z), pi(-t), [pi(t), pi(principal(t + 1)), pi(principal(1 - t))],
                    "The conjugate is the reflection in the real axis, so arg(%s*) = −arg %s = <b>%s</b>." % (Z, Z, pi(-t)))
    right = ex(fr(F(1, rr)), -t)
    return item("Given %s = %s, find 1/%s in the form <i>r</i>e<sup><i>i</i>θ</sup>." % (Z, ex(str(rr), t), Z), right,
                [ex(fr(F(1, rr)), t), ex(str(rr), -t), ex(MINUS + str(rr), t)],
                "1/%s = %s<sup>−1</sup>e<sup>−<i>i</i>θ</sup>: the modulus is 1/%d and the argument is %s, so <b>%s</b>." % (Z, rr, rr, pi(-t), right))


def p_loci(r):
    rows = [("|%s − 2 − 3%s| = 4" % (Z, I), "a circle with centre (2, 3) and radius 4"),
            ("|%s| = 5" % Z, "a circle with centre the origin and radius 5"),
            ("|%s − 4| = |%s + 2%s|" % (Z, Z, I), "the perpendicular bisector of the points 4 and −2" + I.replace("<i>i</i>", "i")),
            ("arg(%s − 1) = π/4" % Z, "a half-line from 1 at angle π/4, not including 1"),
            ("|%s + 1 − %s| = 2" % (Z, I), "a circle with centre (−1, 1) and radius 2"),
            ("arg %s = −π/2" % Z, "the negative imaginary axis, not including the origin"),
            ("|%s − 3%s| = |%s|" % (Z, I, Z), "the perpendicular bisector of 0 and 3i"),
            ("|%s − 6| = 1" % Z, "a circle with centre (6, 0) and radius 1"),
            ("arg(%s + 2%s) = π/2" % (Z, I), "a vertical half-line upwards from −2i, not including −2i"),
            ("|%s − 1| = |%s − 5|" % (Z, Z), "the vertical line Re(z) = 3")]
    k, v = r.choice(rows)
    others = [b for a, b in rows if b != v]
    return item("On an Argand diagram, what is the locus of %s satisfying %s?" % (Z, k), v, r.sample(others, 3),
                "|%s − <i>a</i>| = <i>r</i> is a circle centred at <i>a</i>; |%s − <i>a</i>| = |%s − <i>b</i>| is a perpendicular bisector; arg(%s − <i>a</i>) = θ is a half-line. Here: <b>%s</b>." % (
                    Z, Z, Z, Z, v))


# ---------------------------------------------------------------- 5.2 Maclaurin series

def _sx(c, p):
    """term c·x^p with Fraction c (with HTML fraction)"""
    c = F(c)
    if c == 0:
        return None
    sup = {1: "", 2: "²", 3: "³", 4: "⁴"}
    v = X + sup[p] if p else ""
    mag = abs(c)
    if p and mag == 1:
        body = v
    elif mag.denominator == 1:
        body = "%d%s" % (mag, v)
    else:
        body = fr(mag) + v
    return (c < 0, body)


def series(cs):
    """{power: coeff} -> 1 + 2x − x²/2 …"""
    out = ""
    for p in sorted(cs):
        t = _sx(cs[p], p)
        if not t:
            continue
        neg, body = t
        if not out:
            out = (MINUS if neg else "") + body
        else:
            out += " %s %s" % ("−" if neg else "+", body)
    return out or "0"


def fact(k):
    return 1 if k < 2 else k * fact(k - 1)


def m_exp(r):
    a = F(r.choice([2, 3, -2, -3, 4, -4, 5, -1, F(1, 2), F(-1, 2), F(1, 3), F(3, 2)]))
    deg = r.choice([2, 3])
    cs = {0: 1, 1: a, 2: a ** 2 / 2}
    if deg == 3:
        cs[3] = a ** 3 / 6
    right = series(cs)
    w1 = dict(cs); w1[2] = a ** 2
    w2 = dict(cs); w2[2] = a / 2
    w3 = {p_: c * (1 if p_ % 2 == 0 else -1) for p_, c in cs.items()}
    w4 = dict(cs); w4[0] = 0
    if deg == 3:
        w1 = dict(cs); w1[3] = a ** 3 / 3
    fx = "e<sup>%s</sup>" % _arg(a) if a > 0 else "e<sup>%s</sup>" % (MINUS + _arg(-a))
    sup = "²" if deg == 2 else "³"
    return item("Find the Maclaurin series of %s up to and including the term in %s%s." % (fx, X, sup), right, [series(w) for w in (w1, w2, w3, w4)],
                "Replace %s by %s%s in e<sup><i>x</i></sup> = 1 + %s + %s²/2! + %s³/3! + …: <b>%s</b>." % (X, fr(a), X, X, X, X, right))


def m_binom(r):
    nn = r.choice([F(1, 2), F(-1), F(-2), F(-1, 2), F(1, 3), F(3, 2)])
    a = r.choice([2, 3, -2, 4, -1])
    c1, c2 = nn * a, nn * (nn - 1) / 2 * a * a
    right = series({0: 1, 1: c1, 2: c2})
    wr = [series({0: 1, 1: c1, 2: nn * (nn - 1) * a * a}), series({0: 1, 1: c1, 2: nn * (nn - 1) / 2 * a}), series({0: 1, 1: nn * a, 2: nn * (nn + 1) / 2 * a * a}),
          series({0: 1, 1: c1 + 1, 2: c2})]
    base = "(1 %s %s)" % ("+" if a > 0 else "−", (X if abs(a) == 1 else "%d%s" % (abs(a), X)))
    if nn == -1:
        f_ = "1/%s" % base
    elif nn == F(1, 2):
        f_ = "√%s" % base
    else:
        f_ = "%s<sup>%s</sup>" % (base, n(nn))
    return item("Find the first three terms of the series expansion of %s in ascending powers of %s." % (f_, X), right, wr,
                "(1 + <i>y</i>)<sup><i>n</i></sup> = 1 + <i>ny</i> + <i>n</i>(<i>n</i> − 1)<i>y</i>²/2! + … with <i>n</i> = %s and <i>y</i> = %s%s: <b>%s</b>." % (
                    n(nn), n(a), X, right))


def m_trig(r):
    k = r.choice(["sin", "cos", "ln"])
    a = r.choice([2, 3, 4, 5, 6, F(1, 2), F(1, 3), F(3, 2)])
    if k == "sin":
        right = series({1: a, 3: -F(a) ** 3 / 6})
        wr = [series({1: a, 3: -F(a) / 6}), series({1: a, 3: F(a) ** 3 / 6}), series({0: 1, 2: -F(a) ** 2 / 2}), series({1: a, 3: -F(a) ** 3 / 3})]
        fx, e = "sin %s" % _targ(a), "sin <i>x</i> = <i>x</i> − <i>x</i>³/3! + …"
        up = "³"
    elif k == "cos":
        right = series({0: 1, 2: -F(a) ** 2 / 2})
        wr = [series({0: 1, 2: -F(a) / 2}), series({0: 1, 2: F(a) ** 2 / 2}), series({1: a, 3: -F(a) ** 3 / 6}), series({0: 1, 2: -F(a) ** 2})]
        fx, e = "cos %s" % _targ(a), "cos <i>x</i> = 1 − <i>x</i>²/2! + …"
        up = "²"
    else:
        right = series({1: a, 2: -F(a) ** 2 / 2, 3: F(a) ** 3 / 3})
        wr = [series({1: a, 2: F(a) ** 2 / 2, 3: F(a) ** 3 / 3}), series({1: a, 2: -F(a) / 2, 3: F(a) / 3}), series({0: 1, 1: a, 2: -F(a) ** 2 / 2, 3: F(a) ** 3 / 3}),
              series({1: a, 2: -F(a) ** 2 / 2, 3: F(a) ** 3 / 6})]
        fx, e = "ln(1 + %s)" % _arg(a), "ln(1 + <i>x</i>) = <i>x</i> − <i>x</i>²/2 + <i>x</i>³/3 − …"
        up = "³"
    return item("Using the standard series, expand %s up to and including the term in %s%s." % (fx, X, up), right, wr,
                "Start from %s and replace <i>x</i> by %s: <b>%s</b>." % (e, _arg(a), right))


def _targ(a):
    t = _arg(a)
    return "(%s)" % t if "/" in t else t


def _arg(a):
    a = F(a)
    if a == 1:
        return X
    if a.denominator == 1:
        return "%d%s" % (a, X)
    return "%s/%d" % (X if a.numerator == 1 else "%d%s" % (a.numerator, X), a.denominator)


def m_product(r):
    a, b = r.choice([1, 2, 3, -1, -2]), r.choice([1, 2, 3])
    kind = r.choice(["ecos", "esin", "lncos"])
    if kind == "ecos":
        c2 = F(a * a, 2) - F(b * b, 2)
        q = "e<sup>%s</sup> cos %s" % (_arg(a) if a != -1 else MINUS + X, _arg(b))
        e = "(1 + %s%s + %s%s² + …)(1 − %s%s² + …): the %s² terms are %s − %s = <b>%s</b>." % (n(a), X, fr(F(a * a, 2)), X, fr(F(b * b, 2)), X, X, fr(F(a * a, 2)),
                                                                                         fr(F(b * b, 2)), fr(c2))
        wr = [fr(F(a * a, 2) + F(b * b, 2)), fr(a * a - b * b), fr(F(a * a - b * b, 4)), fr(-c2)]
    elif kind == "esin":
        c2 = F(a * b)
        q = "e<sup>%s</sup> sin %s" % (_arg(a) if a != -1 else MINUS + X, _arg(b))
        e = "(1 + %s%s + …)(%s%s − …): the %s² term is %s%s × %s%s, coefficient <b>%s</b>." % (n(a), X, n(b), X, X, n(a), X, n(b), X, n(c2))
        wr = [n(a + b), n(F(a * b, 2)), n(-c2), n(a * b * b)]
    else:
        q = "ln(cos %s)" % _arg(b)
        c2 = F(-b * b, 2)
        e = "cos %s ≈ 1 − %s%s², and ln(1 + <i>u</i>) ≈ <i>u</i>, so ln(cos %s) ≈ <b>%s</b>%s²." % (_arg(b), fr(F(b * b, 2)), X, _arg(b), fr(c2), X)
        wr = [fr(F(b * b, 2)), fr(-b * b), fr(F(-b, 2))]
    return item("Find the coefficient of %s² in the Maclaurin series of %s." % (X, q), fr(c2), wr, e)


def m_deriv(r):
    f0, f1, f2, f3 = r.randint(-3, 4), r.randint(-4, 5), r.randint(-6, 6), r.randint(-6, 6)
    if f2 % 2 or f3 == 0:
        return None
    right = series({0: f0, 1: f1, 2: F(f2, 2), 3: F(f3, 6)})
    wr = [series({0: f0, 1: f1, 2: f2, 3: f3}), series({0: f0, 1: f1, 2: F(f2, 2), 3: F(f3, 3)}), series({0: f0, 1: f1, 2: F(f2, 3), 3: F(f3, 4)})]
    return item("A function has f(0) = %s, f′(0) = %s, f″(0) = %s and f‴(0) = %s. Write its Maclaurin series up to the term in %s³." % (n(f0), n(f1), n(f2), n(f3), X),
                right, wr, "f(<i>x</i>) = f(0) + f′(0)<i>x</i> + f″(0)<i>x</i>²/2! + f‴(0)<i>x</i>³/3! + … = <b>%s</b>." % right)


def m_small(r):
    rows = [("(1 − cos 2%s)/%s²" % (X, X), "2", ["1", "4", "½"], "cos 2<i>x</i> ≈ 1 − 2<i>x</i>², so 1 − cos 2<i>x</i> ≈ 2<i>x</i>² and the expression ≈ <b>2</b>."),
            ("(sin 3%s)/%s" % (X, X), "3", ["1", "⅓", "9"], "sin 3<i>x</i> ≈ 3<i>x</i>, so the expression ≈ <b>3</b>."),
            ("(tan %s)/(2%s)" % (X, X), "½", ["2", "1", "0"], "tan <i>x</i> ≈ <i>x</i>, so the expression ≈ <b>½</b>."),
            ("(1 − cos %s)/%s²" % (X, X), "½", ["1", "2", "0"], "1 − cos <i>x</i> ≈ <i>x</i>²/2, so the expression ≈ <b>½</b>."),
            ("(sin %s tan %s)/%s²" % (X, X, X), "1", ["0", "2", "½"], "sin <i>x</i> tan <i>x</i> ≈ <i>x</i> × <i>x</i> = <i>x</i>², so the expression ≈ <b>1</b>."),
            ("(sin 2%s)/(sin 5%s)" % (X, X), "⅖", ["5/2", "1", "10"], "sin 2<i>x</i> ≈ 2<i>x</i> and sin 5<i>x</i> ≈ 5<i>x</i>, so the expression ≈ <b>⅖</b>."),
            ("(1 − cos 4%s)/(%s sin %s)" % (X, X, X), "8", ["4", "16", "2"], "1 − cos 4<i>x</i> ≈ 8<i>x</i>² and <i>x</i> sin <i>x</i> ≈ <i>x</i>², so ≈ <b>8</b>."),
            ("(tan 3%s)/(sin %s)" % (X, X), "3", ["⅓", "1", "9"], "tan 3<i>x</i> ≈ 3<i>x</i> and sin <i>x</i> ≈ <i>x</i>, so ≈ <b>3</b>."),
            ("(sin %s)/(3%s)" % (X, X), "⅓", ["3", "1", "0"], "sin <i>x</i> ≈ <i>x</i>, so the expression ≈ <i>x</i>/(3<i>x</i>) = <b>⅓</b>."),
            ("(1 − cos 6%s)/%s²" % (X, X), "18", ["6", "36", "3"], "cos 6<i>x</i> ≈ 1 − 36<i>x</i>²/2 = 1 − 18<i>x</i>², so the expression ≈ <b>18</b>."),
            ("%s/(tan 2%s)" % (X, X), "½", ["2", "1", "0"], "tan 2<i>x</i> ≈ 2<i>x</i>, so the expression ≈ <i>x</i>/(2<i>x</i>) = <b>½</b>."),
            ("(sin² %s)/(1 − cos %s)" % (X, X), "2", ["1", "½", "0"], "sin² <i>x</i> ≈ <i>x</i>² and 1 − cos <i>x</i> ≈ <i>x</i>²/2, so ≈ <b>2</b>."),
            ("(cos %s − 1)/%s²" % (X, X), MINUS + "½", ["½", "0", MINUS + "1"], "cos <i>x</i> − 1 ≈ −<i>x</i>²/2, so the expression ≈ <b>−½</b>."),
            ("(sin 4%s)/(tan 2%s)" % (X, X), "2", ["½", "8", "1"], "sin 4<i>x</i> ≈ 4<i>x</i> and tan 2<i>x</i> ≈ 2<i>x</i>, so ≈ <b>2</b>.")]
    k, right, wr, e = r.choice(rows)
    if r.random() < 0.5:
        return item("For small %s, what value does %s approach as %s → 0?" % (X, k, X), right, wr, e)
    t = r.choice([("cos %s" % X, "1 − <i>x</i>²/2", ["1 − <i>x</i>", "1 − <i>x</i>²", "<i>x</i>"]),
                  ("sin %s" % X, "<i>x</i>", ["1 − <i>x</i>²/2", "1", "<i>x</i>²"]),
                  ("tan %s" % X, "<i>x</i>", ["1", "1 + <i>x</i>", "<i>x</i>²/2"])])
    return item("Which is the small-angle approximation for %s (%s in radians)?" % (t[0], X), t[1], t[2],
                "For small <i>x</i> in radians: sin <i>x</i> ≈ <i>x</i>, cos <i>x</i> ≈ 1 − <i>x</i>²/2, tan <i>x</i> ≈ <i>x</i>. So <b>%s</b>." % t[1])


def m_valid(r):
    a = r.choice([2, 3, 4, 5])
    if r.random() < 0.5:
        nn = r.choice(["½", "−1", "−2", "⅓"])
        right = "|%s| &lt; %s" % (X, fr(F(1, a)))
        return item("For which values of %s is the expansion of (1 + %d%s)<sup>%s</sup> valid?" % (X, a, X, nn), right,
                    ["|%s| &lt; %d" % (X, a), "|%s| &lt; 1" % X, "|%s| ≤ %s" % (X, fr(F(1, a)))],
                    "The expansion of (1 + <i>y</i>)<sup><i>n</i></sup> needs |<i>y</i>| &lt; 1. With <i>y</i> = %d%s: <b>%s</b>." % (a, X, right))
    right = "−%s &lt; %s ≤ %s" % (fr(F(1, a)), X, fr(F(1, a)))
    return item("For which values of %s is the series for ln(1 + %d%s) valid?" % (X, a, X), right,
                ["−%s ≤ %s &lt; %s" % (fr(F(1, a)), X, fr(F(1, a))), "−%d &lt; %s ≤ %d" % (a, X, a), "|%s| &lt; 1" % X],
                "ln(1 + <i>y</i>) = <i>y</i> − <i>y</i>²/2 + … is valid for −1 &lt; <i>y</i> ≤ 1. With <i>y</i> = %d%s: <b>%s</b>." % (a, X, right))


def m_approx(r):
    h = r.choice([F(1, 10), F(1, 5), F(1, 20), F(1, 4)])
    kind = r.choice(["e", "sqrt", "ln"])
    if kind == "e":
        v = 1 + h + h * h / 2
        q = "Use the first three terms of the series for e<sup><i>x</i></sup> to estimate e<sup>%s</sup>." % _dec(h)
        e = "1 + %s + %s²/2 = <b>%s</b>." % (_dec(h), _dec(h), _dec(v))
        wr = [1 + h, 1 + h + h * h, 1 + h + h * h / 6]
    elif kind == "sqrt":
        v = 1 + h / 2 - h * h / 8
        q = "Use the first three terms of the expansion of √(1 + %s) to estimate √%s." % (X, _dec(1 + h))
        e = "√(1 + <i>x</i>) ≈ 1 + <i>x</i>/2 − <i>x</i>²/8 with <i>x</i> = %s: <b>%s</b>." % (_dec(h), _dec(v))
        wr = [1 + h / 2, 1 + h / 2 + h * h / 8, 1 + h / 2 - h * h / 4]
    else:
        v = h - h * h / 2 + h ** 3 / 3
        q = "Use the first three terms of the series for ln(1 + %s) to estimate ln %s." % (X, _dec(1 + h))
        e = "%s − %s²/2 + %s³/3 = <b>%s</b>." % (_dec(h), _dec(h), _dec(h), _dec(v))
        wr = [h - h * h / 2, h + h * h / 2 + h ** 3 / 3, h - h * h + h ** 3]
    return item(q + " Give your answer to 5 decimal places.", _dec(v), [_dec(w) for w in wr], e)


def _dec(v):
    s = "%.5f" % float(v)
    if float(v) == round(float(v), 3):
        s = ("%.3f" % float(v)).rstrip("0").rstrip(".")
    return s.replace("-", MINUS)


# ---------------------------------------------------------------- unit specs (uk_alevel.unit form)

UNITS = {
    "complex-numbers": dict(
        jc=2, sort=9, sec="P", topic="4.1 Complex numbers expressed in cartesian form",
        title="Complex Numbers in Cartesian Form", short="Complex numbers",
        std="Use i² = −1, carry out the four operations on complex numbers in the form x + iy, find complex roots of quadratic equations, "
            "use the conjugate root theorem for polynomial equations with real coefficients and solve equations by equating real and imaginary parts.",
        meta="Free JC 2 H2 Maths worksheets on complex numbers in cartesian form: adding, multiplying and dividing, the modulus and conjugate, "
             "equal complex numbers, complex roots of quadratics and conjugate roots of polynomials. 100 practice questions with answers.",
        kb="i² = −1", ks="Treat i like a letter, then replace i² by −1. Divide by multiplying by the conjugate.",
        think=["A complex number <i>z</i> = <i>x</i> + <i>iy</i> has real part <i>x</i> and imaginary part <i>y</i>. Add, subtract and multiply as with brackets, then use <i>i</i>² = −1.",
               "To divide, multiply the top and bottom by the conjugate of the bottom: (<i>a</i> + <i>bi</i>)(<i>a</i> − <i>bi</i>) = <i>a</i>² + <i>b</i>², which is real.",
               "Two complex numbers are equal only if their real parts are equal and their imaginary parts are equal. A polynomial with real coefficients has complex roots in conjugate pairs."],
        ex=[("Express (3 + 2<i>i</i>) ÷ (1 − <i>i</i>) in the form <i>a</i> + <i>bi</i>.",
             ["Multiply top and bottom by 1 + <i>i</i>.", "Top: (3 + 2<i>i</i>)(1 + <i>i</i>) = 3 + 3<i>i</i> + 2<i>i</i> − 2 = 1 + 5<i>i</i>. Bottom: 1 + 1 = 2."], "½ + (5/2)<i>i</i>")],
        mist=[("Writing <i>i</i>² = 1.", "<i>i</i>² = −1, so (2<i>i</i>)(3<i>i</i>) = −6."),
              ("Dividing the real parts and the imaginary parts separately.", "Multiply the top and bottom by the conjugate of the denominator."),
              ("Saying the conjugate of a root is a root of every polynomial.", "This is only guaranteed when all the coefficients are real.")],
        faq=[("What is the conjugate of a complex number?", "The conjugate of <i>z</i> = <i>x</i> + <i>iy</i> is <i>z</i>* = <i>x</i> − <i>iy</i>. Then <i>zz</i>* = <i>x</i>² + <i>y</i>² = |<i>z</i>|²."),
             ("When do complex roots come in conjugate pairs?", "When the polynomial has real coefficients. If 2 + 3<i>i</i> is a root, then 2 − 3<i>i</i> is also a root."),
             ("How do I find a square root of a complex number?", "Let (<i>x</i> + <i>iy</i>)² equal the number and compare real and imaginary parts: <i>x</i>² − <i>y</i>² and 2<i>xy</i>.")],
        spec=[("Adding, multiplying and powers of i", [(c_addmul, 14), (c_powers_i, 6)]),
              ("Division, modulus and conjugates", [(c_divide, 12), (c_modulus, 8)]),
              ("Equal complex numbers and square roots", [(c_equal, 8), (c_conj_eq, 6), (c_sqrt, 6)]),
              ("Complex roots of polynomials", [(c_quad, 10), (c_conjroot, 10)]),
              ("Mixed practice", [(c_addmul, 4), (c_divide, 4), (c_quad, 4), (c_conjroot, 4), (c_sqrt, 4)])]),
    "complex-numbers-in-polar-form": dict(
        jc=2, sort=10, sec="P", topic="4.2 Complex numbers expressed in polar form",
        title="Complex Numbers in Polar and Exponential Form", short="Polar form of complex numbers",
        std="Represent complex numbers on an Argand diagram, find the modulus and principal argument, convert between cartesian, polar and "
            "exponential forms re^(iθ), multiply, divide and find powers of complex numbers in polar form, and recognise simple loci.",
        meta="Free JC 2 H2 Maths worksheets on complex numbers in polar and exponential form: modulus and principal argument, re^(iθ), "
             "multiplying and dividing, powers, conjugates and loci on an Argand diagram. 100 practice questions with answers.",
        kb="z = re^(iθ), −π < θ ≤ π",
        ks="Multiplying: multiply moduli and add arguments. Dividing: divide moduli and subtract arguments.",
        think=["On an Argand diagram <i>z</i> = <i>x</i> + <i>iy</i> is the point (<i>x</i>, <i>y</i>). Its modulus <i>r</i> = |<i>z</i>| is the distance from the origin.",
               "The principal argument θ is the angle from the positive real axis, with −π &lt; θ ≤ π. Draw a sketch to see the quadrant.",
               "<i>z</i> = <i>r</i>(cos θ + <i>i</i> sin θ) = <i>r</i>e<sup><i>i</i>θ</sup>. For a product, multiply moduli and add arguments; for a power <i>z</i><sup><i>n</i></sup>, raise <i>r</i> to the <i>n</i> and multiply θ by <i>n</i>."],
        ex=[("Express (1 + <i>i</i>)<sup>6</sup> in the form <i>r</i>e<sup><i>i</i>θ</sup>.",
             ["1 + <i>i</i> = √2 e<sup><i>i</i>(π/4)</sup>.", "Raise: (√2)<sup>6</sup> = 8 and 6 × π/4 = 3π/2, which is −π/2 in (−π, π]."], "8e<sup><i>i</i>(−π/2)</sup>")],
        mist=[("Using arctan(<i>y</i>/<i>x</i>) without checking the quadrant.", "−1 − <i>i</i> has argument −3π/4, not π/4."),
              ("Adding the moduli when multiplying.", "Multiply the moduli: |<i>zw</i>| = |<i>z</i>||<i>w</i>|."),
              ("Leaving an argument outside (−π, π].", "Add or subtract 2π to get the principal argument.")],
        faq=[("What is the principal argument?", "The argument θ with −π &lt; θ ≤ π. Every complex number except 0 has exactly one."),
             ("Why is the exponential form useful?", "Because e<sup><i>i</i>α</sup>e<sup><i>i</i>β</sup> = e<sup><i>i</i>(α + β)</sup>, products, quotients and powers become simple."),
             ("When is <i>z</i><sup><i>n</i></sup> real?", "When <i>n</i> × arg <i>z</i> is a multiple of π. It is purely imaginary when it is an odd multiple of π/2.")],
        spec=[("Modulus and argument", [(p_arg, 20)]),
              ("Changing forms", [(p_toexp, 10), (p_tocart, 10)]),
              ("Multiplying and dividing", [(p_muldiv, 14), (p_conj, 6)]),
              ("Powers", [(p_power, 20)]),
              ("Mixed practice and loci", [(p_loci, 8), (p_arg, 4), (p_muldiv, 4), (p_toexp, 4)])]),
    "maclaurin-series": dict(
        jc=1, sort=12, sec="P", topic="5.2 Maclaurin series",
        title="Maclaurin Series", short="Maclaurin series",
        std="Find the Maclaurin series of a function using derivatives at x = 0 and the standard series of e^x, sin x, cos x, ln(1 + x) and (1 + x)^n, "
            "including the range of validity, series of products and composite functions, and small-angle approximations.",
        meta="Free JC 1 H2 Maths worksheets on Maclaurin series: the standard series, binomial expansions with any index, products and composite "
             "functions, ranges of validity, small-angle approximations and estimating values. 100 practice questions with answers.",
        kb="f(x) = f(0) + f′(0)x + f″(0)x²/2! + …",
        ks="Use the standard series and replace x by what is inside the function. Keep only the terms you need.",
        think=["The Maclaurin series of f(<i>x</i>) is f(0) + f′(0)<i>x</i> + f″(0)<i>x</i>²/2! + f‴(0)<i>x</i>³/3! + …. Remember the factorials.",
               "Learn the standard series: e<sup><i>x</i></sup> = 1 + <i>x</i> + <i>x</i>²/2! + …, sin <i>x</i> = <i>x</i> − <i>x</i>³/3! + …, cos <i>x</i> = 1 − <i>x</i>²/2! + …, "
               "ln(1 + <i>x</i>) = <i>x</i> − <i>x</i>²/2 + <i>x</i>³/3 − … and (1 + <i>x</i>)<sup><i>n</i></sup> = 1 + <i>nx</i> + <i>n</i>(<i>n</i> − 1)<i>x</i>²/2! + ….",
               "For e<sup>2<i>x</i></sup> replace <i>x</i> by 2<i>x</i> everywhere. For a product, multiply the two series and collect terms of the same power."],
        ex=[("Expand e<sup>2<i>x</i></sup> cos <i>x</i> up to the term in <i>x</i>².",
             ["e<sup>2<i>x</i></sup> = 1 + 2<i>x</i> + 2<i>x</i>² + …, cos <i>x</i> = 1 − <i>x</i>²/2 + ….", "Multiply: 1 + 2<i>x</i> + 2<i>x</i>² − <i>x</i>²/2."], "1 + 2<i>x</i> + (3/2)<i>x</i>²")],
        mist=[("Forgetting the factorials.", "The term in <i>x</i>³ is f‴(0)<i>x</i>³/3! = f‴(0)<i>x</i>³/6."),
              ("Replacing <i>x</i> by 3<i>x</i> but not squaring the 3.", "(3<i>x</i>)²/2 = 9<i>x</i>²/2, not 3<i>x</i>²/2."),
              ("Ignoring the range of validity.", "(1 + 2<i>x</i>)<sup>−1</sup> is valid only for |<i>x</i>| &lt; ½.")],
        faq=[("Do I have to differentiate to find a Maclaurin series?", "Not always. Using the standard series from the list of formulae is usually faster."),
             ("Why must x be in radians for sin x ≈ x?", "The series sin <i>x</i> = <i>x</i> − <i>x</i>³/6 + … comes from derivatives that are only true in radians."),
             ("When is the series for ln(1 + x) valid?", "For −1 &lt; <i>x</i> ≤ 1.")],
        spec=[("Standard series", [(m_exp, 8), (m_trig, 12)]),
              ("Binomial series with any index", [(m_binom, 14), (m_valid, 6)]),
              ("Products and series from derivatives", [(m_product, 12), (m_deriv, 8)]),
              ("Small-angle approximations and estimates", [(m_small, 12), (m_approx, 8)]),
              ("Mixed practice", [(m_exp, 4), (m_trig, 4), (m_binom, 4), (m_product, 4), (m_deriv, 4)])]),
}
