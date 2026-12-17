# -*- coding: utf-8 -*-
"""Own makers for AP Calculus BC (us_ap.py): improper integrals, integration by parts, partial fractions,
Euler's method, logistic growth, parametric/vector, polar, series convergence, Taylor series.
Each maker(R, lv) returns {"q", "c", "a", "e"} or None."""
import math
from fractions import Fraction as F
from us_ap_own import item, num, fr, poly, bank

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def sn(v):
    return fr(v)


def kx(k, v="x"):
    k = F(k)
    if k == 1:
        return v
    if k == -1:
        return "−" + v
    return fr(k) + v


def shuffle_w(R, w):
    w = list(w)
    R.shuffle(w)
    return w


def I(a, b):
    return "∫<sub>%s</sub><sup>%s</sup>" % (a, b)


# ------------------------------------------------------------------ improper integrals
def improper(R, lv):
    k = R.randrange(9)
    if k == 0:
        p = F(R.choice([F(3, 2), 2, 3, 4, 5, F(5, 2), F(4, 3), 6]))
        a = 1 if p.denominator != 1 else R.choice([1, 1, 2])
        v = 1 / ((p - 1) * F(a) ** int(p - 1)) if a != 1 else 1 / (p - 1)
        ps = fr(p)
        return item("Evaluate %s 1/x<sup>%s</sup> dx." % (I(a, "∞"), ps), fr(v), ["diverges", fr(1 / (p + 1)), fr(v + 1)],
                    "∫ x<sup>−%s</sup> dx = −1/((%s − 1)x<sup>%s − 1</sup>). As x → ∞ this → 0, so the value is %s." % (ps, ps, ps, fr(v)))
    if k == 1:
        p = R.choice([F(1, 2), F(1, 3), 1, F(2, 3), F(3, 4)])
        conv = "diverges"
        return item("Does %s 1/x<sup>%s</sup> dx converge? If so, to what value?" % (I(1, "∞"), fr(p)), conv,
                    ["converges to %s" % fr(1 / (1 - F(p))) if p != 1 else "converges to 1", "converges to 0", "converges to 1/%s" % fr(p) if p != 1 else "converges to ½"],
                    "A p-integral %s 1/x<sup>p</sup> dx converges only when p &gt; 1. Here p = %s ≤ 1, so it diverges." % (I(1, "∞"), fr(p)))
    if k == 2:
        c = R.choice([2, 3, 4, 5, F(1, 2), F(1, 3)])
        a = R.choice([0, 0, 1])
        v = (F(1) / F(c)) if a == 0 else None
        if a == 0:
            return item("Evaluate %s e<sup>−%sx</sup> dx." % (I(0, "∞"), fr(c)), fr(v), [fr(c), "diverges", fr(-v)],
                        "∫ e<sup>−%sx</sup> dx = −e<sup>−%sx</sup>/%s. From 0 to ∞: 0 − (−1/%s) = %s." % (fr(c), fr(c), fr(c), fr(c), fr(v)))
        return item("Evaluate %s e<sup>−%sx</sup> dx." % (I(1, "∞"), fr(c)), "e<sup>−%s</sup>/%s" % (fr(c), fr(c)),
                    ["%s·e<sup>−%s</sup>" % (fr(c), fr(c)), "1/%s" % fr(c), "diverges"],
                    "The value is 0 − (−e<sup>−%s</sup>/%s) = e<sup>−%s</sup>/%s." % (fr(c), fr(c), fr(c), fr(c)))
    if k == 3:
        p = R.choice([F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(1, 4)])
        b = R.choice([1, 4, 8, 9, 16, 27])
        v = F(1) / (1 - p) * F(b) ** (1 - p)
        if (F(b) ** (1 - p)) != (F(b) ** (1 - p)):
            return None
        val = (1 - p) * math.log(b)
        exact = round(math.exp(val))
        if abs(math.exp(val) - exact) > 1e-9:
            return None
        v = F(exact) / (1 - p)
        return item("Evaluate %s 1/x<sup>%s</sup> dx (an improper integral, since the integrand is unbounded at x = 0)." % (I(0, b), fr(p)), fr(v),
                    ["diverges", fr(F(exact)), fr(v * 2)],
                    "x<sup>−%s</sup> integrates to x<sup>%s</sup>/%s. Take the limit as the lower bound → 0⁺: %d<sup>%s</sup>/%s − 0 = %s." % (fr(p), fr(1 - p), fr(1 - p), b, fr(1 - p), fr(1 - p), fr(v)))
    if k == 4:
        p = R.choice([2, 3, F(3, 2)])
        return item("Does %s 1/x<sup>%s</sup> dx converge?" % (I(0, 1), fr(p)), "No, it diverges",
                    ["Yes, to %s" % fr(1 / (F(p) - 1)), "Yes, to 1", "Yes, to 0"],
                    "Near x = 0, 1/x<sup>p</sup> with p ≥ 1 is too large: ∫<sub>0</sub><sup>1</sup> 1/x<sup>p</sup> dx converges only when p &lt; 1.")
    if k == 5:
        c = R.choice([1, 2, 3, 4])
        return item("Evaluate %s x e<sup>−x<sup>2</sup></sup> dx." % I(0, "∞") if c == 1 else "Evaluate %s %dx e<sup>−x<sup>2</sup></sup> dx." % (I(0, "∞"), c),
                    fr(F(c, 2)), [fr(c), "diverges", fr(F(c, 4))],
                    "Let u = x²: ∫ x e<sup>−x²</sup> dx = −½e<sup>−x²</sup>. From 0 to ∞ the value is ½, times %d is %s." % (c, fr(F(c, 2))))
    if k == 6:
        a = R.choice([1, 2, 3])
        return item("Evaluate %s 1/(x<sup>2</sup> + %d) dx." % (I(0, "∞"), a * a) if a > 1 else "Evaluate %s 1/(1 + x<sup>2</sup>) dx." % I(0, "∞"),
                    "π/%d" % (2 * a), ["π/%d" % a if a > 1 else "π", "diverges", "π/%d" % (4 * a)],
                    "∫ 1/(x² + %d) dx = (1/%d)arctan(x/%d). As x → ∞, arctan → π/2, so the value is π/%d." % (a * a, a, a, 2 * a))
    if k == 7:
        f, ans, w, e = R.choice([
            (I(1, "∞") + " ln x / x dx", "diverges", ["converges to 1", "converges to 0", "converges to ½"], "∫ ln x / x dx = ½(ln x)², which → ∞."),
            (I(2, "∞") + " 1/(x ln x) dx", "diverges", ["converges to ln 2", "converges to 1", "converges to 0"], "∫ 1/(x ln x) dx = ln|ln x|, which → ∞."),
            (I(2, "∞") + " 1/(x(ln x)<sup>2</sup>) dx", "converges to 1/ln 2", ["diverges", "converges to ln 2", "converges to 2"], "∫ 1/(x(ln x)²) dx = −1/ln x, so the value is 0 + 1/ln 2."),
            (I(1, "∞") + " x/(x<sup>2</sup> + 1) dx", "diverges", ["converges to ½", "converges to π/2", "converges to 1"], "∫ x/(x² + 1) dx = ½ln(x² + 1), which → ∞."),
            (I(1, "∞") + " (1/x<sup>2</sup> − 1/x<sup>3</sup>) dx", "converges to ½", ["converges to 1", "diverges", "converges to 0"], "Each part is a p-integral with p &gt; 1: 1 − ½ = ½."),
            (I(1, "∞") + " 1/(x + 1)<sup>2</sup> dx", "converges to ½", ["converges to 1", "diverges", "converges to ¼"], "−1/(x + 1) from 1 to ∞ gives 0 + ½ = ½."),
            (I(0, "∞") + " 1/(x + 1) dx", "diverges", ["converges to 1", "converges to ln 2", "converges to 0"], "ln(x + 1) → ∞."),
            (I(0, "∞") + " 1/(x + 2)<sup>3</sup> dx", "converges to 1/8", ["converges to ¼", "diverges", "converges to 1/16"], "−1/(2(x + 2)²) from 0 to ∞ gives 1/8."),
            (I(1, "∞") + " e<sup>−x</sup> dx", "converges to 1/e", ["converges to e", "diverges", "converges to 1"], "−e<sup>−x</sup> from 1 to ∞ gives e<sup>−1</sup>."),
            (I(0, "∞") + " cos x dx", "diverges", ["converges to 0", "converges to 1", "converges to π"], "sin b keeps oscillating as b → ∞, so the limit does not exist."),
        ])
        return item("Does %s converge? If so, to what value?" % f, ans, w, e)
    return bank([
        ("Why is ∫<sub>1</sub><sup>∞</sup> f(x) dx called improper?", "One limit of integration is infinite", ["The integrand is negative", "The function has no antiderivative", "The integral equals zero"],
         "An integral is improper when a limit is infinite or the integrand is unbounded on the interval."),
        ("An improper integral is evaluated as", "a limit of definite integrals", ["an infinite sum of rectangles", "the derivative at infinity", "the value of the integrand at infinity"],
         "For example, ∫<sub>1</sub><sup>∞</sup> f dx = lim<sub>b→∞</sub> ∫<sub>1</sub><sup>b</sup> f dx."),
        ("If 0 ≤ f(x) ≤ g(x) for x ≥ 1 and ∫<sub>1</sub><sup>∞</sup> g dx converges, then ∫<sub>1</sub><sup>∞</sup> f dx", "converges",
         ["diverges", "may converge or diverge", "equals ∫ g dx"], "This is the comparison test: a smaller positive function under a finite area also has finite area."),
        ("If 0 ≤ g(x) ≤ f(x) for x ≥ 1 and ∫<sub>1</sub><sup>∞</sup> g dx diverges, then ∫<sub>1</sub><sup>∞</sup> f dx", "diverges",
         ["converges", "may converge or diverge", "equals ∫ g dx"], "A larger positive function than one with infinite area also has infinite area."),
        ("Which integral is improper?", "∫<sub>0</sub><sup>1</sup> 1/√x dx", ["∫<sub>1</sub><sup>4</sup> 1/√x dx", "∫<sub>0</sub><sup>1</sup> √x dx", "∫<sub>0</sub><sup>2</sup> x<sup>2</sup> dx"],
         "1/√x is unbounded at x = 0, which is in [0, 1]."),
        ("Which integral is improper because the integrand is unbounded inside the interval?", "∫<sub>−1</sub><sup>1</sup> 1/x<sup>2</sup> dx",
         ["∫<sub>1</sub><sup>2</sup> 1/x<sup>2</sup> dx", "∫<sub>−1</sub><sup>1</sup> x<sup>2</sup> dx", "∫<sub>0</sub><sup>1</sup> e<sup>x</sup> dx"], "1/x² blows up at x = 0, inside [−1, 1]."),
        ("A student writes ∫<sub>−1</sub><sup>1</sup> 1/x<sup>2</sup> dx = [−1/x]<sub>−1</sub><sup>1</sup> = −2. What is wrong?", "The integrand is unbounded at 0, so the integral diverges",
         ["The antiderivative should be 1/x", "The limits are in the wrong order", "Nothing; the answer is correct"], "You cannot apply the FTC across a vertical asymptote; each half diverges."),
    ])(R, lv)


# ------------------------------------------------------------------ integration by parts
def by_parts(R, lv):
    k = R.randrange(10)
    a = R.choice([2, 3, 4, 5])
    if k == 0:
        return item("Find ∫ x e<sup>%dx</sup> dx." % a, "(x/%d − 1/%d)e<sup>%dx</sup> + C" % (a, a * a, a),
                    ["(x/%d + 1/%d)e<sup>%dx</sup> + C" % (a, a * a, a), "½x<sup>2</sup>e<sup>%dx</sup> + C" % a, "(x − 1)e<sup>%dx</sup> + C" % a],
                    "u = x, dv = e<sup>%dx</sup>dx: x·e<sup>%dx</sup>/%d − ∫ e<sup>%dx</sup>/%d dx = (x/%d − 1/%d)e<sup>%dx</sup> + C." % (a, a, a, a, a, a, a * a, a))
    if k == 1:
        return item("Find ∫ x cos(%dx) dx." % a, "(x/%d) sin(%dx) + (1/%d) cos(%dx) + C" % (a, a, a * a, a),
                    ["(x/%d) sin(%dx) − (1/%d) cos(%dx) + C" % (a, a, a * a, a), "−(x/%d) sin(%dx) + C" % (a, a), "½x<sup>2</sup> sin(%dx) + C" % a],
                    "u = x, dv = cos(%dx)dx, v = sin(%dx)/%d. Then ∫ sin(%dx)/%d dx = −cos(%dx)/%d, and subtracting gives + cos(%dx)/%d." % (a, a, a, a, a, a, a * a, a, a * a))
    if k == 2:
        return item("Find ∫ x sin(%dx) dx." % a, "−(x/%d) cos(%dx) + (1/%d) sin(%dx) + C" % (a, a, a * a, a),
                    ["(x/%d) cos(%dx) + (1/%d) sin(%dx) + C" % (a, a, a * a, a), "−(x/%d) cos(%dx) − (1/%d) sin(%dx) + C" % (a, a, a * a, a), "½x<sup>2</sup> sin(%dx) + C" % a],
                    "u = x, v = −cos(%dx)/%d. x·(−cos(%dx)/%d) + ∫ cos(%dx)/%d dx = −(x/%d)cos(%dx) + sin(%dx)/%d + C." % (a, a, a, a, a, a, a, a, a, a * a))
    if k == 3:
        n = R.choice([1, 2, 3])
        if n == 1:
            return item("Find ∫ x ln x dx.", "(x<sup>2</sup>/2) ln x − x<sup>2</sup>/4 + C", ["(x<sup>2</sup>/2) ln x + x<sup>2</sup>/4 + C", "x ln x − x + C", "½(ln x)<sup>2</sup> + C"],
                        "u = ln x, dv = x dx: (x²/2)ln x − ∫ (x²/2)(1/x) dx = (x²/2)ln x − x²/4 + C.")
        return item("Find ∫ x<sup>%d</sup> ln x dx." % n, "(x<sup>%d</sup>/%d) ln x − x<sup>%d</sup>/%d + C" % (n + 1, n + 1, n + 1, (n + 1) ** 2),
                    ["(x<sup>%d</sup>/%d) ln x + x<sup>%d</sup>/%d + C" % (n + 1, n + 1, n + 1, (n + 1) ** 2), "(x<sup>%d</sup>/%d) ln x + C" % (n + 1, n + 1), "%dx<sup>%d</sup> ln x − x<sup>%d</sup> + C" % (n, n - 1, n)],
                    "u = ln x, v = x<sup>%d</sup>/%d. Then ∫ x<sup>%d</sup>/%d dx = x<sup>%d</sup>/%d." % (n + 1, n + 1, n, n + 1, n + 1, (n + 1) ** 2))
    if k == 4:
        return item("Find ∫ ln x dx.", "x ln x − x + C", ["1/x + C", "x ln x + x + C", "(ln x)<sup>2</sup>/2 + C"],
                    "Write it as ∫ 1·ln x dx with u = ln x, dv = dx: x ln x − ∫ x·(1/x) dx = x ln x − x + C.")
    if k == 5:
        b = R.choice([1, 2])
        if b == 1:
            return item("Evaluate ∫<sub>0</sub><sup>1</sup> x e<sup>x</sup> dx.", "1", ["e − 1", "e", "e/2"],
                        "∫ x e<sup>x</sup> dx = (x − 1)e<sup>x</sup>. From 0 to 1: 0 − (−1) = 1.")
        return item("Evaluate ∫<sub>1</sub><sup>e</sup> ln x dx.", "1", ["e − 1", "e", "0"], "x ln x − x from 1 to e: (e − e) − (0 − 1) = 1.")
    if k == 6:
        f, u, dv = R.choice([("x<sup>2</sup> e<sup>x</sup>", "x<sup>2</sup>", "e<sup>x</sup> dx"), ("x sin x", "x", "sin x dx"), ("x ln x", "ln x", "x dx"),
                             ("arctan x", "arctan x", "dx"), ("x sec<sup>2</sup> x", "x", "sec<sup>2</sup> x dx"), ("x<sup>3</sup> ln x", "ln x", "x<sup>3</sup> dx"),
                             ("x e<sup>−x</sup>", "x", "e<sup>−x</sup> dx"), ("ln(x)/x<sup>2</sup>", "ln x", "x<sup>−2</sup> dx")])
        return item("For ∫ %s dx by parts, the best choice of u is" % f, "u = " + u, ["u = " + dv.replace(" dx", "").replace("dx", "1"), "u = " + f, "u = 1"],
                    "Choose u so that du is simpler (LIATE: logarithmic, inverse trig, algebraic, trig, exponential). Here u = %s and dv = %s." % (u, dv))
    if k == 7:
        return item("The integration by parts formula is", "∫ u dv = uv − ∫ v du", ["∫ u dv = uv + ∫ v du", "∫ u dv = u′v − ∫ uv′ dx", "∫ u dv = ∫ u dx · ∫ v dx"],
                    "It comes from the product rule: d(uv) = u dv + v du.")
    if k == 8:
        return item("Find ∫ x<sup>2</sup> e<sup>x</sup> dx.", "(x<sup>2</sup> − 2x + 2)e<sup>x</sup> + C",
                    ["(x<sup>2</sup> + 2x + 2)e<sup>x</sup> + C", "(x<sup>2</sup> − 2x)e<sup>x</sup> + C", "⅓x<sup>3</sup>e<sup>x</sup> + C"],
                    "Apply parts twice (tabular method): x²e<sup>x</sup> − 2xe<sup>x</sup> + 2e<sup>x</sup> + C.")
    return item("Find ∫ e<sup>x</sup> sin x dx.", "½e<sup>x</sup>(sin x − cos x) + C",
                ["½e<sup>x</sup>(sin x + cos x) + C", "e<sup>x</sup>(sin x − cos x) + C", "−e<sup>x</sup> cos x + C"],
                "Parts twice brings back the original integral I: 2I = e<sup>x</sup>(sin x − cos x).")


# ------------------------------------------------------------------ partial fractions
def partial(R, lv):
    k = R.randrange(5)
    a, b = R.sample([-4, -3, -2, -1, 1, 2, 3, 4, 5], 2)
    if a == b:
        return None
    pa = "x %s %d" % ("−" if a > 0 else "+", abs(a))
    pb = "x %s %d" % ("−" if b > 0 else "+", abs(b))
    if k == 0:
        # 1/((x−a)(x−b)) = A/(x−a) + B/(x−b), A = 1/(a−b)
        A = F(1, a - b)
        return item("If 1/((%s)(%s)) = A/(%s) + B/(%s), find A." % (pa, pb, pa, pb), fr(A), [fr(-A), fr(a - b), "1"],
                    "Cover-up: put x = %d in 1/(%s): A = 1/(%d − (%d)) = %s." % (a, pb, a, b, fr(A)))
    if k == 1:
        c = R.choice([1, 2, 3, 5])
        A, B = F(c, a - b), F(c, b - a)
        return item("Find ∫ %d/((%s)(%s)) dx." % (c, pa, pb),
                    "%s ln|%s| %s %s ln|%s| + C" % (fr(A), pa, "+" if B > 0 else "−", fr(abs(B)), pb),
                    ["%s ln|%s| %s %s ln|%s| + C" % (fr(-A), pa, "+" if B < 0 else "−", fr(abs(B)), pb),
                     "%d ln|(%s)(%s)| + C" % (c, pa, pb), "%s ln|%s| + C" % (fr(A), pa)],
                    "A = %d/(%d − (%d)) = %s and B = %d/(%d − (%d)) = %s, then each term integrates to a logarithm." % (c, a, b, fr(A), c, b, a, fr(B)))
    if k == 2:
        p, q = R.choice([(2, 1), (3, 1), (1, 2), (4, 1), (5, 2)])
        # (p x + q)/((x−a)(x−b)): A = (pa+q)/(a−b)
        A = F(p * a + q, a - b)
        B = F(p * b + q, b - a)
        num_ = poly({1: p, 0: q})
        return item("Decompose (%s)/((%s)(%s)). What is the coefficient of 1/(%s)?" % (num_, pa, pb, pb), fr(B), [fr(A), fr(-B) if B else "1", fr(p)],
                    "Put x = %d: B = (%d·%d + %d)/(%d − (%d)) = %s." % (b, p, b, q, b, a, fr(B)))
    if k == 3:
        return item("Which form is correct for the partial fraction decomposition of 1/(x<sup>2</sup>(%s))?" % pa,
                    "A/x + B/x<sup>2</sup> + C/(%s)" % pa, ["A/x<sup>2</sup> + B/(%s)" % pa, "A/x + B/(%s)" % pa, "(Ax + B)/x<sup>2</sup> only"],
                    "A repeated linear factor x² needs one term for each power: A/x + B/x².")
    return item("Evaluate ∫<sub>2</sub><sup>3</sup> 1/(x(x − 1)) dx.", "ln(4/3)", ["ln 2", "ln(3/2)", "1/6"],
                "1/(x(x − 1)) = 1/(x − 1) − 1/x, so the value is [ln|x − 1| − ln|x|] from 2 to 3 = ln(2/3) − ln(1/2) = ln(4/3).")


# ------------------------------------------------------------------ Euler's method
EU = {"x+y": ("x + y", lambda x, y: x + y), "xy": ("xy", lambda x, y: x * y), "y-x": ("y − x", lambda x, y: y - x),
      "x-y": ("x − y", lambda x, y: x - y), "2x+y": ("2x + y", lambda x, y: 2 * x + y), "x2+y": ("x<sup>2</sup> + y", lambda x, y: x * x + y),
      "y2": ("y<sup>2</sup>", lambda x, y: y * y), "x+2y": ("x + 2y", lambda x, y: x + 2 * y), "3x": ("3x<sup>2</sup>", lambda x, y: 3 * x * x),
      "y/2": ("y/2", lambda x, y: y / 2), "1+y": ("1 + y", lambda x, y: 1 + y), "x-2y": ("x − 2y", lambda x, y: x - 2 * y)}


def euler(R, lv):
    key_ = R.choice(sorted(EU))
    ex, f = EU[key_]
    x0, y0 = R.choice([0, 0, 1, 2]), R.choice([1, 2, 3, -1])
    h = R.choice([F(1, 2), F(1, 10), F(1, 4), 1, F(1, 5)])
    n = R.choice([1, 2, 2, 3]) if lv > .3 else R.choice([1, 2])
    x, y = F(x0), F(y0)
    steps = []
    wrong_f = []
    for i in range(n):
        m = f(x, y)
        steps.append("y ≈ %s + %s·(%s) = %s" % (num(float(y)), num(float(h)), num(float(m)), num(float(y + h * m))))
        y = y + h * m
        x = x + h
    if abs(float(y)) > 1e5:
        return None
    # wrong: slope at end, forgot h, one step fewer
    xx, yy = F(x0), F(y0)
    for i in range(n):
        yy = yy + f(xx, yy)
        xx += h
    w2 = F(y0) + n * h * f(F(x0), F(y0))
    word = {1: "one step", 2: "two steps", 3: "three steps"}[n]
    return item("Let y = f(x) solve dy/dx = %s with f(%s) = %s. Use Euler’s method with %s of size %s to approximate f(%s)." % (ex, num(x0), num(y0), word, num(float(h)), num(float(x))),
                num(float(y)), [num(float(yy)), num(float(w2)), num(float(y + h)), num(float(y - h * f(x - h, y)))],
                "; ".join(steps) + ".")


def logistic(R, lv):
    k = R.randrange(7)
    M = R.choice([100, 200, 500, 800, 1000, 1200, 2000, 5000, 600, 300, 400, 10000])
    c = R.choice([F(1, 2), F(1, 5), F(1, 10), F(3, 10), F(1, 4), F(2, 5), F(1, 20), 2, 3])
    form = R.randrange(3)
    if form == 0:
        de = "dP/dt = %sP(1 − P/%s)" % (fr(c) if c != 1 else "", "{:,}".format(M))
    elif form == 1:
        cc = F(c, M)
        de = "dP/dt = %sP(%s − P)" % (fr(cc), "{:,}".format(M))
    else:
        de = "dP/dt = %sP − %sP<sup>2</sup>" % (fr(c), fr(F(c, M)))
    Ms = "{:,}".format(M)
    if k == 0:
        return item("A population satisfies %s. What is the carrying capacity?" % de, Ms, ["{:,}".format(M // 2), fr(c), "{:,}".format(2 * M)],
                    "dP/dt = 0 when P = %s; the population levels off there." % Ms)
    if k == 1:
        return item("A population satisfies %s. For what P is the population growing fastest?" % de, "{:,}".format(M // 2),
                    [Ms, "{:,}".format(M // 4), "{:,}".format(3 * M // 4)], "A logistic population grows fastest at half the carrying capacity: %s/2." % Ms)
    if k == 2:
        p0 = R.choice([M // 10, M // 5, M // 4, 2 * M, 3 * M // 2])
        return item("A population satisfies %s with P(0) = %s. Find lim<sub>t→∞</sub> P(t)." % (de, "{:,}".format(p0)), Ms,
                    ["{:,}".format(p0), "∞", "{:,}".format(M // 2)], "Any positive starting value approaches the carrying capacity %s." % Ms)
    if k == 3:
        p0 = R.choice([M // 10, M // 5, M // 4, 2 * M, 3 * M // 2, 6 * M // 5])
        inc = p0 < M
        return item("A population satisfies %s with P(0) = %s. Which is true for t ≥ 0?" % (de, "{:,}".format(p0)),
                    "P is increasing" if inc else "P is decreasing", ["P is decreasing" if inc else "P is increasing", "P is constant", "P grows without bound"],
                    "Below the carrying capacity dP/dt &gt; 0; above it dP/dt &lt; 0. Here P(0) %s %s." % ("&lt;" if inc else "&gt;", Ms))
    if k == 4:
        P = R.choice([M // 4, M // 2, 3 * M // 4, M // 10])
        r = float(c) * P * (1 - P / M)
        return item("A population satisfies %s. How fast is it growing when P = %s?" % (de, "{:,}".format(P)), num(r) + " per unit time",
                    [num(float(c) * P) + " per unit time", num(float(c) * (1 - P / M)) + " per unit time", num(r * 2) + " per unit time"],
                    "Substitute P = %s: %s·%s·(1 − %s/%s) = %s." % ("{:,}".format(P), fr(c), "{:,}".format(P), "{:,}".format(P), Ms, num(r)))
    if k == 5:
        A = R.choice([3, 4, 9, 19, 4, 1])
        ex_ = ("t/%d" % F(c).denominator) if F(c).numerator == 1 and F(c).denominator > 1 else ("%st" % num(float(c)))
        return item("The solution of a logistic equation is P(t) = %s/(1 + %de<sup>−%s</sup>). What is P(0)?" % (Ms, A, ex_), num(M / (1 + A)),
                    [Ms, num(M / A), num(M / 2)], "At t = 0, e<sup>0</sup> = 1, so P(0) = %s/(1 + %d) = %s." % (Ms, A, num(M / (1 + A))))
    return bank([
        ("A logistic model differs from an exponential model because the logistic model", "has a growth rate that slows as the population nears a limit",
         ["grows at a constant rate", "always decreases", "has no equilibrium solutions"], "Logistic growth includes the factor (1 − P/M), which shrinks as P → M."),
        ("For dP/dt = kP(1 − P/M), the graph of P(t) for 0 &lt; P(0) &lt; M/2 has", "a point of inflection where P = M/2",
         ["no point of inflection", "a maximum at P = M", "a point of inflection where P = M"], "The growth rate is greatest at M/2, where P changes from concave up to concave down."),
        ("Which are the equilibrium solutions of dP/dt = kP(1 − P/M)?", "P = 0 and P = M", ["P = M only", "P = M/2", "P = 0 only"], "dP/dt = 0 when P = 0 or P = M."),
    ])(R, lv)


# ------------------------------------------------------------------ parametric and vector-valued
def parametric(R, lv):
    k = R.randrange(11)
    a, b, c, d = R.choice([1, 2, 3]), R.randint(-4, 4), R.choice([1, 2, 3, 4]), R.randint(-5, 5)
    t = R.choice([1, 2, 3, -1, -2])
    if k == 0:
        # x = a t^2 + b, y = c t^3 + d : dy/dx = 3c t /(2a)
        v = F(3 * c * t, 2 * a)
        return item("For x = %s, y = %s, find dy/dx at t = %d." % (poly({2: a, 0: b}, "t"), poly({3: c, 0: d}, "t"), t), fr(v),
                    [fr(F(2 * a, 3 * c * t)), fr(3 * c * t * t), fr(v * t)],
                    "dy/dx = (dy/dt)/(dx/dt) = %s/%s = %s at t = %d." % (poly({2: 3 * c}, "t"), poly({1: 2 * a}, "t"), fr(v), t))
    if k == 1:
        # x = a t + b, y = c t^2 + d t : dy/dx = (2ct + d)/a
        v = F(2 * c * t + d, a)
        return item("For x = %s, y = %s, find dy/dx at t = %d." % (poly({1: a, 0: b}, "t"), poly({2: c, 1: d}, "t"), t), fr(v),
                    [fr(F(a, 2 * c * t + d)) if 2 * c * t + d else "undefined", fr(2 * c * t + d), fr(v + 1)],
                    "dy/dt = %s and dx/dt = %d, so dy/dx = %s." % (poly({1: 2 * c, 0: d}, "t"), a, fr(v)))
    if k == 2:
        r = R.choice([2, 3, 4, 5])
        th = R.choice([("π/4", "−1"), ("π/3", "−√3/3"), ("π/6", "−√3"), ("3π/4", "1"), ("2π/3", "√3/3")])
        return item("For x = %d cos t, y = %d sin t, find dy/dx at t = %s." % (r, r, th[0]), th[1],
                    [th[1].lstrip("−") if th[1].startswith("−") else "−" + th[1], "0", "%d" % r],
                    "dy/dx = (%d cos t)/(−%d sin t) = −cot t = %s at t = %s." % (r, r, th[1], th[0]))
    if k == 3:
        # horizontal tangent: dy/dt = 0, dx/dt ≠ 0 ; y = t^2 − 2pt, x = t^3 + 1
        p = R.choice([1, 2, 3, 4, -1, -2])
        return item("The curve x = %s, y = %s has a horizontal tangent at t =" % (poly({3: 1, 0: 1}, "t"), poly({2: 1, 1: -2 * p}, "t")), fr(p),
                    [fr(-p), "0", fr(2 * p)], "A horizontal tangent needs dy/dt = 2t − %s = 0 with dx/dt ≠ 0, so t = %s." % (fr(2 * p), fr(p)))
    if k == 4:
        # speed: x' = 3, y' = 4 style
        vx, vy = R.choice([(3, 4), (5, 12), (6, 8), (8, 15), (7, 24), (9, 12), (1, 1), (2, 3)])
        sp = math.sqrt(vx * vx + vy * vy)
        s = str(int(sp)) if sp == int(sp) else "√%d" % (vx * vx + vy * vy)
        T = R.choice([1, 2])
        return item("A particle moves with x(t) = %s and y(t) = %s. What is its speed at t = %d?" % (poly({1: vx, 0: R.randint(0, 5)}, "t"), poly({2: F(vy, 2 * T), 0: R.randint(0, 5)}, "t"), T),
                    s, [str(vx + vy), str(vx * vx + vy * vy), str(abs(vy - vx))],
                    "Velocity = ⟨%d, %d⟩ at t = %d; speed = √(%d² + %d²) = %s." % (vx, vy, T, vx, vy, s))
    if k == 5:
        # velocity vector
        p, q = R.choice([2, 3]), R.choice([2, 3, 4])
        T = R.choice([1, 2])
        vx, vy = p * T ** (p - 1), q * T ** (q - 1)
        return item("The position of a particle is ⟨t<sup>%d</sup>, t<sup>%d</sup>⟩. What is its velocity vector at t = %d?" % (p, q, T), "⟨%d, %d⟩" % (vx, vy),
                    ["⟨%d, %d⟩" % (T ** p, T ** q), "⟨%d, %d⟩" % (vy, vx), "⟨%d, %d⟩" % (p * (p - 1) * T ** max(0, p - 2), q * (q - 1) * T ** max(0, q - 2))],
                    "Differentiate each component: ⟨%dt<sup>%d</sup>, %dt<sup>%d</sup>⟩ = ⟨%d, %d⟩ at t = %d." % (p, p - 1, q, q - 1, vx, vy, T))
    if k == 6:
        # arc length of x = t^2, y = (2/3) t^3 ... use x = t^2/2, y = ... known nice: x = t², y = (2/3)t³, speed = 2t√(1+t²)
        return bank([
            ("The length of the curve x = 3t, y = 4t for 0 ≤ t ≤ 2 is", "10", ["7", "14", "5"], "Speed = √(3² + 4²) = 5, length = 5 × 2 = 10."),
            ("The length of the curve x = 5t, y = 12t for 0 ≤ t ≤ 1 is", "13", ["17", "7", "169"], "Speed = √(25 + 144) = 13."),
            ("The length of the curve x = 2 cos t, y = 2 sin t for 0 ≤ t ≤ π is", "2π", ["4π", "π", "2"], "Speed = 2, so length = 2π (half a circle of radius 2)."),
            ("The length of the curve x = 3 cos t, y = 3 sin t for 0 ≤ t ≤ 2π is", "6π", ["3π", "9π", "6"], "A full circle of radius 3."),
            ("The arc length of a parametric curve from t = a to t = b is", "∫<sub>a</sub><sup>b</sup> √((dx/dt)<sup>2</sup> + (dy/dt)<sup>2</sup>) dt",
             ["∫<sub>a</sub><sup>b</sup> (dx/dt + dy/dt) dt", "∫<sub>a</sub><sup>b</sup> √(x<sup>2</sup> + y<sup>2</sup>) dt", "∫<sub>a</sub><sup>b</sup> (dy/dx) dt"], "Length is the integral of speed."),
            ("The length of y = f(x) from x = a to x = b is", "∫<sub>a</sub><sup>b</sup> √(1 + (f′(x))<sup>2</sup>) dx", ["∫<sub>a</sub><sup>b</sup> (1 + f′(x)) dx", "∫<sub>a</sub><sup>b</sup> √(1 + f(x)<sup>2</sup>) dx", "∫<sub>a</sub><sup>b</sup> f(x) dx"],
             "Each small piece has length √(dx² + dy²) = √(1 + (dy/dx)²) dx."),
            ("The length of y = (2/3)x<sup>3/2</sup> from x = 0 to x = 3 is", "14/3", ["2", "√3", "8/3"], "f′ = √x, √(1 + x) integrated from 0 to 3 = (2/3)(8 − 1) = 14/3."),
            ("The length of y = 2x + 1 from x = 0 to x = 4 is", "4√5", ["8", "20", "√5"], "√(1 + 2²) = √5, times 4."),
            ("The total distance traveled by a particle from t = a to t = b is", "∫<sub>a</sub><sup>b</sup> |v(t)| dt (the integral of speed)", ["∫<sub>a</sub><sup>b</sup> v(t) dt", "|∫<sub>a</sub><sup>b</sup> v(t) dt|", "v(b) − v(a)"],
             "Distance integrates speed; ∫ v dt gives displacement."),
        ])(R, lv)
    if k == 7:
        # second derivative: x = t^2, y = t^3 -> d2y/dx2 = 3/(4t)
        return item("For x = t<sup>2</sup>, y = t<sup>3</sup>, find d<sup>2</sup>y/dx<sup>2</sup> at t = %d." % t, fr(F(3, 4 * t)),
                    [fr(F(3 * t, 2)), fr(F(3, 2)), fr(6 * t)],
                    "dy/dx = 3t²/(2t) = 3t/2. Then d²y/dx² = (d/dt(3t/2))/(dx/dt) = (3/2)/(2t) = %s." % fr(F(3, 4 * t)))
    if k == 8:
        # displacement from velocity vector
        p, q, T = R.choice([1, 2, 3]), R.choice([2, 4, 6]), R.choice([1, 2, 3])
        dx, dy = p * T, F(q, 2) * T * T
        x0, y0 = R.randint(-3, 3), R.randint(-3, 3)
        return item("A particle has velocity ⟨%d, %st⟩ and is at (%s, %s) when t = 0. Where is it at t = %d?" % (p, "" if q == 1 else q, sn(x0), sn(y0), T),
                    "(%s, %s)" % (fr(x0 + dx), fr(y0 + dy)), ["(%s, %s)" % (fr(dx), fr(dy)), "(%s, %s)" % (fr(x0 + p), fr(y0 + q * T)), "(%s, %s)" % (fr(x0 + dx), fr(y0 + q * T * T))],
                    "Integrate each component: x = %s + %dt, y = %s + %st². At t = %d: (%s, %s)." % (sn(x0), p, sn(y0), fr(F(q, 2)), T, fr(x0 + dx), fr(y0 + dy)))
    if k == 9:
        # acceleration vector
        p, q, T = R.choice([2, 3]), R.choice([3, 4]), R.choice([1, 2])
        ax, ay = p * (p - 1) * T ** (p - 2), q * (q - 1) * T ** (q - 2)
        return item("The position of a particle is ⟨t<sup>%d</sup>, t<sup>%d</sup>⟩. What is its acceleration vector at t = %d?" % (p, q, T), "⟨%d, %d⟩" % (ax, ay),
                    ["⟨%d, %d⟩" % (p * T ** (p - 1), q * T ** (q - 1)), "⟨%d, %d⟩" % (ay, ax), "⟨%d, %d⟩" % (T ** p, T ** q)],
                    "Differentiate twice: ⟨%d, %d⟩." % (ax, ay))
    return item("Eliminate the parameter: x = %s, y = %s." % (poly({1: 1, 0: b}, "t"), poly({2: 1}, "t")),
                "y = (%s)<sup>2</sup>" % poly({1: 1, 0: -b}), ["y = (%s)<sup>2</sup>" % poly({1: 1, 0: b}), "y = x<sup>2</sup> %s %d" % ("+" if b >= 0 else "−", abs(b)), "x = y<sup>2</sup>"],
                "From x = t %s %d, t = x %s %d. Substitute into y = t²." % ("+" if b >= 0 else "−", abs(b), "−" if b >= 0 else "+", abs(b)) if b else "From x = t, t = x, so y = x².")


# ------------------------------------------------------------------ polar
def polar(R, lv):
    k = R.randrange(10)
    if k == 0:
        r = R.choice([2, 3, 4, 5, 6])
        th, cx, cy = R.choice([("π/2", "0", "%d"), ("π", "−%d", "0"), ("3π/2", "0", "−%d"), ("0", "%d", "0")])
        cx, cy = cx.replace("%d", str(r)), cy.replace("%d", str(r))
        return item("Convert the polar point (%d, %s) to rectangular coordinates." % (r, th), "(%s, %s)" % (cx, cy),
                    ["(%s, %s)" % (cy, cx), "(%d, %d)" % (r, r), "(−%s, %s)" % (cx.lstrip("−"), cy) if cx != "0" else "(%s, −%s)" % (cx, cy.lstrip("−")) if cy != "0" else "(1, 1)"],
                    "x = r cos θ and y = r sin θ.")
    if k == 1:
        n = R.choice([2, 3, 4, 5, 6, 7])
        f = R.choice(["cos", "sin"])
        a = R.choice([1, 2, 3, 4])
        pet = n if n % 2 else 2 * n
        return item("How many petals does the rose curve r = %s %s(%dθ) have?" % ("" if a == 1 else a, f, n), str(pet),
                    [str(2 * n if n % 2 else n), str(n + 1), str(a * n) if a * n not in (pet, ) else str(pet + 2)],
                    "For r = a %s(nθ), there are n petals if n is odd and 2n petals if n is even. Here n = %d." % (f, n))
    if k == 2:
        a = R.choice([2, 3, 4, 5, 6])
        f = R.choice(["cos", "sin"])
        return item("The polar curve r = %d %s θ is a circle. What is its radius?" % (a, f), fr(F(a, 2)), [str(a), str(2 * a), fr(F(a, 4))],
                    "r = %d %s θ gives a circle of diameter %d through the pole, so its radius is %s." % (a, f, a, fr(F(a, 2))))
    if k == 3:
        a = R.choice([1, 2, 3, 4, 5])
        return item("Find the area enclosed by the circle r = %d." % a, "%sπ" % ("" if a == 1 else a * a), ["%sπ" % ("2" if a == 1 else 2 * a), "%sπ" % fr(F(a * a, 2)), "%d" % (a * a)],
                    "A = ½∫<sub>0</sub><sup>2π</sup> %d<sup>2</sup> dθ = %sπ." % (a, a * a))
    if k == 4:
        a = R.choice([2, 4, 6])
        A = F(a * a, 4)
        return item("Find the area inside r = %d sin θ (0 ≤ θ ≤ π)." % a, "%sπ" % fr(A) if A != 1 else "π", ["%sπ" % fr(A * 2), "%sπ" % fr(A * 4), fr(A)],
                    "It is a circle of radius %d, area π(%d)² = %sπ. Or ½∫<sub>0</sub><sup>π</sup> %d sin²θ dθ." % (a // 2, a // 2, fr(A), a * a))
    if k == 5:
        f, ans, e = R.choice([("2 + cos θ", "2 + cos θ", ""), ("3θ", "", ""), ("1 + sin θ", "", "")])
        return bank([
            ("The area enclosed by a polar curve r = f(θ) from θ = α to θ = β is", "½∫<sub>α</sub><sup>β</sup> r<sup>2</sup> dθ",
             ["∫<sub>α</sub><sup>β</sup> r dθ", "∫<sub>α</sub><sup>β</sup> r<sup>2</sup> dθ", "½∫<sub>α</sub><sup>β</sup> r dθ"], "Each thin sector has area ½r² dθ."),
            ("For a polar curve r = f(θ), dy/dx equals", "(r′ sin θ + r cos θ)/(r′ cos θ − r sin θ)",
             ["r′/r", "(r cos θ)/(r sin θ)", "(r′ cos θ − r sin θ)/(r′ sin θ + r cos θ)"], "Use x = r cos θ and y = r sin θ, then dy/dx = (dy/dθ)/(dx/dθ)."),
            ("If dr/dθ &gt; 0 for a polar curve, then as θ increases", "the curve moves away from the pole", ["the curve moves toward the pole", "y is increasing", "x is increasing"],
             "dr/dθ measures how the distance from the origin changes."),
            ("Which equation is the polar form of x<sup>2</sup> + y<sup>2</sup> = 9?", "r = 3", ["r = 9", "θ = 3", "r = 3θ"], "x² + y² = r², so r² = 9."),
            ("Which equation is the polar form of y = x?", "θ = π/4", ["r = π/4", "r = θ", "θ = π/2"], "Every point on y = x (both directions) has θ = π/4 (with r negative for the other half)."),
            ("The polar equation r = 4 sec θ represents", "the vertical line x = 4", ["the horizontal line y = 4", "a circle of radius 4", "a parabola"], "r cos θ = 4 means x = 4."),
            ("The polar equation r = 5 csc θ represents", "the horizontal line y = 5", ["the vertical line x = 5", "a circle of radius 5", "a cardioid"], "r sin θ = 5 means y = 5."),
            ("The curve r = 1 + cos θ is called", "a cardioid", ["a rose", "a circle", "a spiral"], "r = a(1 ± cos θ) or a(1 ± sin θ) is heart-shaped."),
            ("The curve r = θ (θ ≥ 0) is", "a spiral that moves away from the pole", ["a circle", "a rose with infinitely many petals", "a straight line"],
             "r grows as θ grows."),
            ("To find the area between two polar curves r = f(θ) (outer) and r = g(θ) (inner), integrate", "½(f(θ)<sup>2</sup> − g(θ)<sup>2</sup>)",
             ["½(f(θ) − g(θ))<sup>2</sup>", "f(θ) − g(θ)", "½(f(θ) − g(θ))"], "Subtract the inner area from the outer area, each ½∫r² dθ."),
        ])(R, lv)
    if k == 6:
        a = R.choice([2, 3, 4])
        x, y, rr, th = R.choice([(a, a, "%d√2" % a, "π/4"), (0, a, str(a), "π/2"), (-a, 0, str(a), "π"), (a, 0, str(a), "0"), (0, -a, str(a), "3π/2")])
        return item("Convert the rectangular point (%s, %s) to polar form (r &gt; 0, 0 ≤ θ &lt; 2π)." % (sn(x), sn(y)), "(%s, %s)" % (rr, th),
                    ["(%s, %s)" % (th, rr), "(%d, %s)" % (2 * a, th), "(%s, %s)" % (rr, "π/3" if th != "π/3" else "π/6")],
                    "r = √(x² + y²) and tan θ = y/x, choosing θ in the correct quadrant.")
    if k == 7:
        # dr/dθ for r = a + b cos θ at θ
        a, b = R.choice([2, 3, 4]), R.choice([1, 2, 3])
        th, s = R.choice([("π/2", 1), ("π/6", F(1, 2)), ("3π/2", -1)])
        v = -b * s
        return item("For r = %d + %d cos θ, find dr/dθ at θ = %s." % (a, b, th), fr(v), [fr(-v) if v else "1", fr(a + b), "0" if v else fr(b)],
                    "dr/dθ = −%d sin θ, and sin(%s) = %s." % (b, th, fr(s)))
    if k == 8:
        a = R.choice([1, 2, 3, 4])
        return item("Find the area of one petal of r = %s cos(2θ)." % ("" if a == 1 else a), "%sπ/8" % ("" if a == 1 else fr(a * a)),
                    ["%sπ/4" % ("" if a == 1 else fr(a * a)), "%sπ/2" % ("" if a == 1 else fr(a * a)), "%sπ" % ("" if a == 1 else fr(a * a))],
                    "One petal runs from θ = −π/4 to π/4: ½∫ %d cos²(2θ) dθ = %sπ/8." % (a * a, fr(a * a)))
    a = R.choice([2, 3, 4, 5])
    return item("At which θ in [0, π] do r = %d and r = %d + %d cos θ intersect?" % (a, a, a) if False else "At which θ in (0, π) do r = %d sin θ and r = %d cos θ intersect?" % (a, a),
                "π/4", ["π/2", "π/3", "3π/4"], "Set %d sin θ = %d cos θ, so tan θ = 1 and θ = π/4." % (a, a))


# ------------------------------------------------------------------ series convergence
def geo_sum(R):
    a = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 20])
    r = R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(-1, 2), F(-1, 3), F(1, 5), F(2, 5), F(-2, 3)])
    return a, r


def series(R, lv):
    k = R.randrange(14)
    if k == 0:
        a, r = geo_sum(R)
        s = F(a) / (1 - r)
        terms = " + ".join(fr(a * r ** i) if i == 0 or a * r ** i > 0 else "(" + fr(a * r ** i) + ")" for i in range(3))
        return item("Find the sum of the geometric series %s + ⋯." % terms, fr(s), [fr(F(a) / (1 + r)), fr(F(a) * r / (1 - r)), "diverges"],
                    "a = %s and r = %s, |r| &lt; 1, so the sum is a/(1 − r) = %s." % (fr(a), fr(r), fr(s)))
    if k == 1:
        a, r = geo_sum(R)
        s = F(a) * r / (1 - r)
        return item("Find Σ<sub>n=1</sub><sup>∞</sup> %s(%s)<sup>n</sup>." % ("" if a == 1 else fr(a), fr(r)), fr(s), [fr(F(a) / (1 - r)), fr(F(a) * r / (1 + r)), "diverges"],
                    "The first term (n = 1) is %s and r = %s, so the sum is %s/(1 − %s) = %s." % (fr(a * r), fr(r), fr(a * r), fr(r), fr(s)))
    if k == 2:
        r = R.choice([F(3, 2), F(5, 4), 2, F(-3, 2), 3, F(4, 3)])
        return item("Does Σ<sub>n=0</sub><sup>∞</sup> (%s)<sup>n</sup> converge?" % fr(r), "No, |r| ≥ 1", ["Yes, to %s" % fr(1 / (1 - F(r))), "Yes, to 0", "Yes, to 1"],
                    "A geometric series converges only when |r| &lt; 1.")
    if k == 3:
        p = R.choice([F(1, 2), 1, F(3, 2), 2, 3, F(2, 3), F(4, 3), F(5, 4), F(1, 3), 4])
        conv = p > 1
        return item("Does Σ<sub>n=1</sub><sup>∞</sup> 1/n<sup>%s</sup> converge or diverge?" % fr(p), "converges" if conv else "diverges",
                    ["diverges" if conv else "converges", "cannot be determined", "converges to 0"],
                    "A p-series converges when p &gt; 1 and diverges when p ≤ 1. Here p = %s." % fr(p))
    if k == 4:
        a, b = R.choice([1, 2, 3, 5]), R.choice([1, 2, 3, 4, 7])
        c, d = R.choice([2, 3, 4, 1]), R.choice([1, 5, 9])
        lim = F(a, c)
        return item("What does the nth-term test say about Σ (%s)/(%s)?" % (poly({1: a, 0: b}, "n"), poly({1: c, 0: d}, "n")),
                    "It diverges, since the terms → %s ≠ 0" % fr(lim), ["It converges, since the terms → %s" % fr(lim), "It converges by the p-series test", "The test is inconclusive"],
                    "If lim a<sub>n</sub> ≠ 0 the series diverges. Here a<sub>n</sub> → %s." % fr(lim))
    if k == 5:
        return item("If lim<sub>n→∞</sub> a<sub>n</sub> = 0, then Σ a<sub>n</sub>", "may converge or diverge",
                    ["must converge", "must diverge", "converges to 0"], "The harmonic series has terms → 0 but diverges; so the nth-term test is inconclusive.")
    if k == 6:
        # ratio test with factorial / power
        b = R.choice([2, 3, 4, 5, 10])
        kind = R.choice(["fact", "pow", "poly"])
        if kind == "fact":
            return item("Use the ratio test on Σ %d<sup>n</sup>/n!. What is lim |a<sub>n+1</sub>/a<sub>n</sub>|, and what does it show?" % b, "0, so the series converges",
                        ["%d, so the series diverges" % b, "1, so the test is inconclusive", "∞, so the series diverges"], "a<sub>n+1</sub>/a<sub>n</sub> = %d/(n + 1) → 0 &lt; 1." % b)
        if kind == "pow":
            p = R.choice([2, 3])
            return item("Use the ratio test on Σ n<sup>%d</sup>/%d<sup>n</sup>. What is the limit L?" % (p, b), "L = 1/%d, so it converges" % b,
                        ["L = %d, so it diverges" % b, "L = 1, inconclusive", "L = 0, so it converges"], "The ratio is ((n + 1)/n)<sup>%d</sup>/%d → 1/%d." % (p, b, b))
        return item("Use the ratio test on Σ 1/n<sup>2</sup>. What is the limit L?", "L = 1, so the test is inconclusive",
                    ["L = 0, so it converges", "L = 2, so it diverges", "L = ½, so it converges"], "For any p-series the ratio → 1; use the p-series test instead (it converges).")
    if k == 7:
        p = R.choice([F(1, 2), 1, F(1, 3), F(2, 3)])
        return item("How does Σ<sub>n=1</sub><sup>∞</sup> (−1)<sup>n+1</sup>/n<sup>%s</sup> behave?" % fr(p) if p != 1 else "How does Σ<sub>n=1</sub><sup>∞</sup> (−1)<sup>n+1</sup>/n behave?",
                    "converges conditionally", ["converges absolutely", "diverges", "converges to 0"],
                    "The alternating series test gives convergence, but Σ 1/n<sup>%s</sup> diverges (p ≤ 1), so the convergence is conditional." % fr(p))
    if k == 8:
        p = R.choice([2, 3, F(3, 2), 4])
        return item("How does Σ<sub>n=1</sub><sup>∞</sup> (−1)<sup>n</sup>/n<sup>%s</sup> behave?" % fr(p), "converges absolutely", ["converges conditionally", "diverges", "converges to 0"],
                    "Σ 1/n<sup>%s</sup> converges (p &gt; 1), so the series converges absolutely." % fr(p))
    if k == 9:
        # alternating series error bound
        n = R.choice([3, 4, 5, 6, 9, 10, 19, 99])
        p = R.choice([1, 2, 3])
        bnd = F(1, (n + 1) ** p)
        return item("The sum S of Σ (−1)<sup>k+1</sup>/k<sup>%d</sup> is approximated by the first %d terms. By the alternating series error bound, |error| is at most" % (p, n) if p > 1
                    else "The sum S of Σ (−1)<sup>k+1</sup>/k is approximated by the first %d terms. By the alternating series error bound, |error| is at most" % n,
                    fr(bnd), [fr(F(1, n ** p)), fr(F(1, (n + 2) ** p)), fr(bnd * 2)],
                    "The error is at most the first omitted term: 1/%d%s = %s." % (n + 1, ("<sup>%d</sup>" % p) if p > 1 else "", fr(bnd)))
    if k == 10:
        # telescoping
        c = R.choice([1, 2, 3])
        return item("Find Σ<sub>n=1</sub><sup>∞</sup> (1/n − 1/(n + %d))." % c, fr(sum(F(1, i) for i in range(1, c + 1))), ["1", "0", "diverges"] if c > 1 else ["½", "0", "diverges"],
                    "The series telescopes: everything cancels except the first %d term%s, 1%s." % (c, "s" if c > 1 else "", "" if c == 1 else " + " + " + ".join("1/%d" % i for i in range(2, c + 1))))
    if k == 11:
        rows = [("Σ 1/(n<sup>2</sup> + 1)", "converges, by comparison with Σ 1/n<sup>2</sup>"), ("Σ 1/(n + 1)", "diverges, by limit comparison with Σ 1/n"),
                ("Σ 1/√n", "diverges, since it is a p-series with p = ½"), ("Σ n/(n<sup>3</sup> + 2)", "converges, by limit comparison with Σ 1/n<sup>2</sup>"),
                ("Σ 1/2<sup>n</sup>", "converges, since it is geometric with r = ½"), ("Σ n/(n + 1)", "diverges, since the terms → 1"),
                ("Σ ln n / n", "diverges, by comparison with Σ 1/n"), ("Σ 1/(n ln n) (n ≥ 2)", "diverges, by the integral test"),
                ("Σ sin<sup>2</sup> n / n<sup>2</sup>", "converges, by comparison with Σ 1/n<sup>2</sup>"), ("Σ n!/n<sup>n</sup>", "converges, by the ratio test"),
                ("Σ (1 + 1/n)<sup>n</sup>", "diverges, since the terms → e"), ("Σ 3<sup>n</sup>/n!", "converges, by the ratio test"),
                ("Σ 1/(2n − 1)", "diverges, by limit comparison with Σ 1/n"), ("Σ 1/n<sup>1.1</sup>", "converges, since it is a p-series with p = 1.1")]
        i = R.randrange(len(rows))
        ans = rows[i][1]
        verdict, why = ans.split(", ", 1)
        flip = ("diverges" if verdict == "converges" else "converges") + ", " + why
        other = shuffle_w(R, [r[1] for r in rows if not r[1].startswith(verdict)])
        return item("Which statement about %s is correct?" % rows[i][0], ans, [flip] + other, ans[0].upper() + ans[1:] + ".")
    if k == 12:
        return bank([
            ("The integral test can be used on Σ f(n) when f is", "positive, continuous and decreasing", ["increasing", "alternating", "any differentiable function"], "These conditions let the area under f bound the sum."),
            ("The ratio test is inconclusive when the limit L equals", "1", ["0", "½", "∞"], "L &lt; 1 converges, L &gt; 1 diverges, L = 1 gives no conclusion."),
            ("A series converges absolutely when", "Σ |a<sub>n</sub>| converges", ["Σ a<sub>n</sub> converges", "a<sub>n</sub> → 0", "the terms alternate in sign"], "Absolute convergence uses the absolute values."),
            ("If Σ |a<sub>n</sub>| converges, then Σ a<sub>n</sub>", "converges", ["diverges", "may diverge", "equals Σ |a<sub>n</sub>|"], "Absolute convergence implies convergence."),
            ("The harmonic series Σ 1/n", "diverges", ["converges to 1", "converges to 2", "converges to ln 2"], "It is a p-series with p = 1."),
            ("The alternating harmonic series Σ (−1)<sup>n+1</sup>/n converges to", "ln 2", ["1", "0", "π/4"], "It is the Maclaurin series of ln(1 + x) at x = 1."),
            ("The alternating series test requires that the terms b<sub>n</sub>", "decrease and approach 0", ["increase", "approach 1", "be negative"], "Both conditions are needed for convergence."),
            ("In the limit comparison test, if lim a<sub>n</sub>/b<sub>n</sub> = c with 0 &lt; c &lt; ∞, then", "both series converge or both diverge",
             ["Σ a<sub>n</sub> converges", "Σ a<sub>n</sub> diverges", "nothing can be concluded"], "The two series behave the same way."),
            ("A sequence and a series are different because", "a series is the sum of the terms of a sequence", ["a sequence is always infinite", "a series has no limit", "they are the same thing"],
             "Σ a<sub>n</sub> adds the terms of the sequence a<sub>n</sub>."),
            ("Σ<sub>n=0</sub><sup>∞</sup> 1/n! equals", "e", ["1", "∞", "2"], "This is the Maclaurin series of e<sup>x</sup> at x = 1."),
        ])(R, lv)
    # partial sums
    a, r = geo_sum(R)
    n = R.choice([3, 4, 5])
    s = sum(F(a) * r ** i for i in range(n))
    return item("Find the partial sum S<sub>%d</sub> of the geometric series with first term %s and ratio %s." % (n, fr(a), fr(r)), fr(s),
                [fr(F(a) / (1 - r)), fr(sum(F(a) * r ** i for i in range(n + 1))), fr(F(a) * r ** (n - 1))],
                "S<sub>%d</sub> = a(1 − r<sup>%d</sup>)/(1 − r) = %s." % (n, n, fr(s)))


# ------------------------------------------------------------------ Taylor and power series
def taylor(R, lv):
    k = R.randrange(13)
    if k == 0:
        c = R.choice([2, 3, -2, -1, 4, F(1, 2)])
        n = R.choice([2, 3, 4])
        coef = F(c) ** n / math.factorial(n)
        return item("What is the coefficient of x<sup>%d</sup> in the Maclaurin series for e<sup>%sx</sup>?" % (n, fr(c)), fr(coef),
                    [fr(F(c) ** n), fr(F(c) / math.factorial(n)), fr(F(c) ** n / n)],
                    "e<sup>u</sup> = Σ u<sup>n</sup>/n!, so the x<sup>%d</sup> term is (%s)<sup>%d</sup>/%d! = %s." % (n, fr(c), n, n, fr(coef)))
    if k == 1:
        c = R.choice([2, 3, 1])
        n = R.choice([3, 5])
        coef = F((-1) ** ((n - 1) // 2) * c ** n, math.factorial(n))
        return item("What is the coefficient of x<sup>%d</sup> in the Maclaurin series for sin(%sx)?" % (n, "" if c == 1 else c), fr(coef),
                    [fr(-coef), fr(F(c ** n, n)), fr(F(c, math.factorial(n)))],
                    "sin u = u − u³/3! + u⁵/5! − ⋯ with u = %sx." % ("" if c == 1 else c))
    if k == 2:
        c = R.choice([2, 3, 1])
        n = R.choice([2, 4])
        coef = F((-1) ** (n // 2) * c ** n, math.factorial(n))
        return item("What is the coefficient of x<sup>%d</sup> in the Maclaurin series for cos(%sx)?" % (n, "" if c == 1 else c), fr(coef),
                    [fr(-coef), fr(F(c ** n, n)), fr(F(c, math.factorial(n)))],
                    "cos u = 1 − u²/2! + u⁴/4! − ⋯ with u = %sx." % ("" if c == 1 else c))
    if k == 3:
        c = R.choice([2, 3, 4, F(1, 2), F(1, 3), 5])
        return item("For what x does Σ<sub>n=0</sub><sup>∞</sup> (%sx)<sup>n</sup> converge?" % fr(c), "|x| &lt; %s" % fr(1 / F(c)),
                    ["|x| &lt; %s" % fr(c), "|x| ≤ %s" % fr(1 / F(c)), "all real x"], "It is geometric with r = %sx, so we need |%sx| &lt; 1." % (fr(c), fr(c)))
    if k == 4:
        b = R.choice([2, 3, 4, 5, 10])
        a = R.choice([0, 1, 2, -1, -3])
        ctr = "x" if a == 0 else "(x %s %d)" % ("−" if a > 0 else "+", abs(a))
        return item("What is the radius of convergence of Σ<sub>n=1</sub><sup>∞</sup> %s<sup>n</sup>/(n·%d<sup>n</sup>)?" % (ctr, b), str(b),
                    ["1/%d" % b, "1", str(abs(a)) if abs(a) not in (b, 1, 0) else "∞"], "The ratio test gives |%s|/%d &lt; 1, so R = %d." % (ctr.strip("()"), b, b))
    if k == 5:
        b = R.choice([2, 3, 4, 5])
        a = R.choice([0, 1, 2, -1])
        lo, hi = a - b, a + b
        ctr = "x" if a == 0 else "(x %s %d)" % ("−" if a > 0 else "+", abs(a))
        return item("What is the interval of convergence of Σ<sub>n=1</sub><sup>∞</sup> %s<sup>n</sup>/(n·%d<sup>n</sup>)?" % (ctr, b), "[%d, %d)" % (lo, hi),
                    ["(%d, %d)" % (lo, hi), "[%d, %d]" % (lo, hi), "(%d, %d]" % (lo, hi)],
                    "R = %d. At x = %d the series is harmonic (diverges); at x = %d it is alternating harmonic (converges)." % (b, hi, lo))
    if k == 6:
        rows = [("e<sup>x</sup>", "1 + x + x<sup>2</sup>/2! + x<sup>3</sup>/3! + ⋯"), ("sin x", "x − x<sup>3</sup>/3! + x<sup>5</sup>/5! − ⋯"),
                ("cos x", "1 − x<sup>2</sup>/2! + x<sup>4</sup>/4! − ⋯"), ("1/(1 − x)", "1 + x + x<sup>2</sup> + x<sup>3</sup> + ⋯"),
                ("ln(1 + x)", "x − x<sup>2</sup>/2 + x<sup>3</sup>/3 − ⋯"), ("arctan x", "x − x<sup>3</sup>/3 + x<sup>5</sup>/5 − ⋯"),
                ("1/(1 + x)", "1 − x + x<sup>2</sup> − x<sup>3</sup> + ⋯"), ("e<sup>−x</sup>", "1 − x + x<sup>2</sup>/2! − x<sup>3</sup>/3! + ⋯")]
        i = R.randrange(len(rows))
        if R.random() < .5:
            w = shuffle_w(R, [r[1] for j, r in enumerate(rows) if j != i])
            return item("Which is the Maclaurin series for %s?" % rows[i][0], rows[i][1], w, "This is one of the standard series to know.")
        w = shuffle_w(R, [r[0] for j, r in enumerate(rows) if j != i])
        return item("Which function has the Maclaurin series %s?" % rows[i][1], rows[i][0], w, "This is one of the standard series to know.")
    if k == 7:
        # Taylor polynomial of e^x about a?  f(a), f'(a)...: for polynomial
        a = R.choice([1, 2, -1])
        c3, c2, c1, c0 = R.randint(1, 3), R.randint(-3, 3), R.randint(-4, 4), R.randint(-5, 5)
        f = lambda x: c3 * x ** 3 + c2 * x ** 2 + c1 * x + c0
        f1 = lambda x: 3 * c3 * x ** 2 + 2 * c2 * x + c1
        f2 = lambda x: 6 * c3 * x + 2 * c2
        ca = "(x %s %d)" % ("−" if a > 0 else "+", abs(a))
        t2 = F(f2(a), 2)
        return item("For f(x) = %s, what is the coefficient of %s<sup>2</sup> in the Taylor series about x = %d?" % (poly({3: c3, 2: c2, 1: c1, 0: c0}), ca, a), fr(t2),
                    [fr(f2(a)), fr(f1(a)), fr(c2)] if fr(c2) != fr(t2) else [fr(f2(a)), fr(f1(a)), fr(t2 + 1)],
                    "The coefficient is f″(%d)/2! = %d/2 = %s." % (a, f2(a), fr(t2)))
    if k == 8:
        # Lagrange error bound for e^x
        x = R.choice([F(1, 2), F(1, 10), F(1, 5), 1])
        n = R.choice([2, 3, 4])
        M = 3 if x == 1 else 2
        bnd = F(M) * x ** (n + 1) / math.factorial(n + 1)
        return item("The degree-%d Maclaurin polynomial for e<sup>x</sup> is used to estimate e<sup>%s</sup>. Using |f<sup>(%d)</sup>| ≤ %d on the interval, the Lagrange error bound is" % (n, fr(x), n + 1, M),
                    fr(bnd), [fr(F(M) * x ** n / math.factorial(n)), fr(x ** (n + 1) / math.factorial(n + 1)), fr(bnd * (n + 1))],
                    "|R<sub>%d</sub>| ≤ M|x|<sup>%d</sup>/%d! = %d(%s)<sup>%d</sup>/%d = %s." % (n, n + 1, n + 1, M, fr(x), n + 1, math.factorial(n + 1), fr(bnd)))
    if k == 9:
        # substitution: series for x e^{x} or e^{x^2} etc.
        rows = [("e<sup>x<sup>2</sup></sup>", "1 + x<sup>2</sup> + x<sup>4</sup>/2! + x<sup>6</sup>/3! + ⋯", "substitute x² for x in the series for e<sup>x</sup>"),
                ("x e<sup>x</sup>", "x + x<sup>2</sup> + x<sup>3</sup>/2! + x<sup>4</sup>/3! + ⋯", "multiply the series for e<sup>x</sup> by x"),
                ("1/(1 − x<sup>2</sup>)", "1 + x<sup>2</sup> + x<sup>4</sup> + x<sup>6</sup> + ⋯", "substitute x² in 1/(1 − x)"),
                ("1/(1 + x<sup>2</sup>)", "1 − x<sup>2</sup> + x<sup>4</sup> − x<sup>6</sup> + ⋯", "substitute −x² in 1/(1 − x)"),
                ("sin(x<sup>2</sup>)", "x<sup>2</sup> − x<sup>6</sup>/3! + x<sup>10</sup>/5! − ⋯", "substitute x² in the series for sin x"),
                ("x cos x", "x − x<sup>3</sup>/2! + x<sup>5</sup>/4! − ⋯", "multiply the series for cos x by x"),
                ("1/(1 − 2x)", "1 + 2x + 4x<sup>2</sup> + 8x<sup>3</sup> + ⋯", "substitute 2x in 1/(1 − x)"),
                ("e<sup>2x</sup>", "1 + 2x + 2x<sup>2</sup> + (4/3)x<sup>3</sup> + ⋯", "substitute 2x in the series for e<sup>x</sup>")]
        i = R.randrange(len(rows))
        w = shuffle_w(R, [r[1] for j, r in enumerate(rows) if j != i])
        return item("Which series represents %s?" % rows[i][0], rows[i][1], w, "To get it, " + rows[i][2] + ".")
    if k == 10:
        # derivative of series / f^(n)(0) from series
        n = R.choice([3, 4, 5, 6])
        c = R.choice([2, 3, 5, F(1, 2), 7])
        v = F(c) * math.factorial(n)
        return item("If f(x) = Σ a<sub>k</sub>x<sup>k</sup> and the coefficient of x<sup>%d</sup> is %s, what is f<sup>(%d)</sup>(0)?" % (n, fr(c), n), fr(v),
                    [fr(c), fr(F(c) * n), fr(F(c) / math.factorial(n))], "a<sub>n</sub> = f<sup>(n)</sup>(0)/n!, so f<sup>(%d)</sup>(0) = %d!·%s = %s." % (n, n, fr(c), fr(v)))
    if k == 11:
        rows = [("Σ x<sup>n</sup>/n!", "all real numbers"), ("Σ x<sup>n</sup>", "(−1, 1)"), ("Σ n! x<sup>n</sup>", "only x = 0"), ("Σ x<sup>n</sup>/n", "[−1, 1)"),
                ("Σ (−1)<sup>n</sup>x<sup>2n+1</sup>/(2n + 1)", "[−1, 1]"), ("Σ x<sup>n</sup>/n<sup>2</sup>", "[−1, 1]")]
        i = R.randrange(len(rows))
        w = shuffle_w(R, sorted({r[1] for j, r in enumerate(rows) if r[1] != rows[i][1]}))
        return item("What is the interval of convergence of %s?" % rows[i][0], rows[i][1], w, "Use the ratio test for the radius, then test each endpoint separately.")
    return bank([
        ("A Taylor polynomial of degree n about x = a matches f at a in", "the value and the first n derivatives", ["only the value", "the value and the first derivative", "every point near a"],
         "T<sub>n</sub>(a) = f(a), T′<sub>n</sub>(a) = f′(a), …, up to the nth derivative."),
        ("The Taylor series of f about x = a is", "Σ f<sup>(n)</sup>(a)(x − a)<sup>n</sup>/n!", ["Σ f<sup>(n)</sup>(a)x<sup>n</sup>", "Σ f(a)(x − a)<sup>n</sup>", "Σ f<sup>(n)</sup>(0)(x − a)<sup>n</sup>/n"],
         "Each coefficient is f<sup>(n)</sup>(a)/n!."),
        ("A Maclaurin series is a Taylor series centered at", "x = 0", ["x = 1", "x = e", "any point"], "Maclaurin means a = 0."),
        ("Differentiating the series for sin x term by term gives the series for", "cos x", ["−cos x", "−sin x", "tan x"], "d/dx(x − x³/3! + ⋯) = 1 − x²/2! + ⋯."),
        ("Integrating 1/(1 + x<sup>2</sup>) = 1 − x<sup>2</sup> + x<sup>4</sup> − ⋯ term by term gives the series for", "arctan x", ["ln(1 + x)", "arcsin x", "tan x"], "∫ 1/(1 + x²) dx = arctan x."),
        ("Differentiating or integrating a power series term by term", "keeps the same radius of convergence", ["doubles the radius", "halves the radius", "makes it converge everywhere"],
         "The endpoints may change, but the radius does not."),
    ])(R, lv)


MAKERS = {"improper": improper, "by_parts": by_parts, "partial": partial, "euler": euler, "logistic": logistic, "parametric": parametric,
          "polar": polar, "series": series, "taylor": taylor}


# ------------------------------------------------------------------ AP Physics 2: circuits
def _par(*rs):
    return 1 / sum(1 / F(r) for r in rs)


DEV = ["resistor", "bulb", "heater", "lamp", "coil", "wire"]


def circuits2(R, lv):
    k = R.randrange(16)
    V = R.choice([3, 6, 9, 12, 18, 24, 120, 1.5, 4.5])
    Vs = num(V)
    if k == 0:
        rs = R.sample([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30], R.choice([2, 3]))
        Rt = sum(rs)
        return nqv("Resistors of %s Ω are connected in series. What is the equivalent resistance?" % ", ".join(map(str, rs)), Rt,
                   [float(_par(*rs)), Rt / len(rs), max(rs)], "Ω", "In series, resistances add: R = %s = %d Ω." % (" + ".join(map(str, rs)), Rt))
    if k == 1:
        rs = R.choice([(6, 3), (4, 4), (12, 6), (10, 15), (20, 30), (6, 12), (2, 6), (3, 6, 6), (12, 12, 6), (4, 12)])
        Rt = _par(*rs)
        return nqv("Resistors of %s Ω are connected in parallel. What is the equivalent resistance?" % ", ".join(map(str, rs)), float(Rt),
                   [sum(rs), float(sum(F(1, r) for r in rs)), sum(rs) / len(rs)], "Ω",
                   "1/R = %s, so R = %s Ω. A parallel combination is smaller than its smallest resistor." % (" + ".join("1/%d" % r for r in rs), num(float(Rt))))
    if k == 2:
        r = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 20, 24, 48])
        I = V / r
        dev = R.choice(DEV)
        return nqv("A %s V battery is connected to a %d Ω %s. What current flows?" % (Vs, r, dev), I, [V * r, r / V, I * 2], "A",
                   "I = V/R = %s/%d = %s A." % (Vs, r, num(I)))
    if k == 3:
        r = R.choice([2, 3, 4, 6, 8, 12, 24, 240, 144])
        P = V * V / r
        return nqv("A %s V source is connected across a %d Ω resistor. What power does the resistor dissipate?" % (Vs, r), P, [V / r, V * r, V * V / r / 2], "W",
                   "P = V²/R = %s²/%d = %s W." % (Vs, r, num(P)))
    if k == 4:
        I = R.choice([0.5, 1, 2, 3, 0.2, 1.5, 4])
        r = R.choice([2, 4, 5, 10, 20, 50])
        P = I * I * r
        return nqv("A current of %s A passes through a %d Ω resistor. What power is dissipated?" % (num(I), r), P, [I * r, I * I * r * 2, I * r * r], "W",
                   "P = I²R = %s² × %d = %s W." % (num(I), r, num(P)))
    if k == 5:
        r1, r2 = R.choice([(2, 4), (3, 6), (4, 8), (5, 10), (2, 10), (6, 12), (1, 3), (4, 12)])
        I = V / (r1 + r2)
        V1 = I * r1
        return nqv("A %s V battery is connected to %d Ω and %d Ω resistors in series. What is the potential difference across the %d Ω resistor?" % (Vs, r1, r2, r1), V1,
                   [I * r2, V, V / 2], "V", "I = %s/%d = %s A, so V = IR = %s × %d = %s V." % (Vs, r1 + r2, num(I), num(I), r1, num(V1)))
    if k == 6:
        r1, r2 = R.choice([(2, 4), (3, 6), (4, 12), (6, 12), (10, 15), (5, 20), (6, 3)])
        I1 = V / r1
        return nqv("A %s V battery is connected to %d Ω and %d Ω resistors in parallel. What current flows through the %d Ω resistor?" % (Vs, r1, r2, r1), I1,
                   [V / r2, V / (r1 + r2), V / float(_par(r1, r2))], "A", "Each branch has the full %s V: I = %s/%d = %s A." % (Vs, Vs, r1, num(I1)))
    if k == 7:
        r1, r2, r3 = R.choice([(2, 6, 3), (4, 6, 12), (5, 10, 10), (3, 4, 4), (1, 6, 3), (2, 12, 6), (6, 20, 30)])
        Rt = r1 + _par(r2, r3)
        return nqv("A %d Ω resistor is in series with a parallel pair of %d Ω and %d Ω. What is the total resistance?" % (r1, r2, r3), float(Rt),
                   [r1 + r2 + r3, float(_par(r1, r2, r3)), r1 + (r2 + r3) / 2], "Ω", "The parallel pair is %s Ω; add %d Ω: %s Ω." % (num(float(_par(r2, r3))), r1, num(float(Rt))))
    if k == 8:
        emf = R.choice([6, 9, 12, 1.5, 3])
        r_in, Rl = R.choice([(0.5, 5.5), (1, 5), (1, 11), (2, 10), (0.5, 2.5), (0.2, 2.8)])
        I = emf / (r_in + Rl)
        Vt = I * Rl
        return nqv("A battery has emf %s V and internal resistance %s Ω. It is connected to a %s Ω load. What is the terminal voltage?" % (num(emf), num(r_in), num(Rl)), Vt,
                   [emf, emf / Rl * Rl - 0 if False else I * r_in, emf - I * Rl if emf - I * Rl > 0 else emf / 2], "V",
                   "I = ε/(R + r) = %s A; terminal voltage = IR = %s V (less than the emf)." % (num(I), num(Vt)))
    if k == 9:
        rho, L, A = R.choice([(1.7e-8, 10, 1e-6), (1.7e-8, 2, 5e-7), (2.8e-8, 5, 1e-6), (1.0e-6, 2, 2e-7), (1.0e-6, 0.5, 1e-7), (5.6e-8, 4, 2e-6)])
        Rw = rho * L / A
        return nqv("A wire has resistivity %s Ω·m, length %s m and cross-sectional area %s m². What is its resistance?" % (sci(rho), num(L), sci(A)), Rw,
                   [rho * A / L, rho / (L * A), Rw * 2], "Ω", "R = ρL/A = %s Ω." % num(Rw))
    if k == 10:
        c = R.choice(["double the length", "double the diameter", "halve the length", "double the area", "use a wire of half the cross-sectional area"])
        ans = {"double the length": "it doubles", "double the diameter": "it becomes one quarter", "halve the length": "it halves",
               "double the area": "it halves", "use a wire of half the cross-sectional area": "it doubles"}[c]
        w = [x for x in ["it doubles", "it halves", "it becomes one quarter", "it becomes four times", "it stays the same"] if x != ans]
        return item("A wire is replaced by one of the same material. If you %s, what happens to its resistance?" % c, ans, shuffle_w(R, w), "R = ρL/A: R is proportional to length and inversely proportional to area (area ∝ diameter²).")
    if k == 11:
        Rr = R.choice([1e3, 2e3, 5e3, 10e3, 100e3, 1e6, 470e3])
        C = R.choice([1e-6, 10e-6, 100e-6, 47e-6, 2.2e-6, 500e-6])
        tau = Rr * C
        return nqv("A %s Ω resistor is connected in series with a %s F capacitor. What is the time constant of the circuit?" % (sci(Rr), sci(C)), tau,
                   [Rr / C, C / Rr, tau / 2], "s", "τ = RC = %s × %s = %s s." % (sci(Rr), sci(C), num(tau)))
    if k == 12:
        C = R.choice([2, 5, 10, 20, 47, 100]) * 1e-6
        Vc = R.choice([3, 6, 9, 12, 20])
        Q = C * Vc
        E = 0.5 * C * Vc * Vc
        if R.random() < .5:
            return nqv("A %s μF capacitor is charged to %d V. What charge is stored?" % (num(C * 1e6), Vc), Q * 1e6, [C / Vc * 1e6, Q * 1e6 / 2, Q * Vc * 1e6], "μC",
                       "Q = CV = %s μF × %d V = %s μC." % (num(C * 1e6), Vc, num(Q * 1e6)))
        return nqv("A %s μF capacitor is charged to %d V. How much energy is stored?" % (num(C * 1e6), Vc), E * 1e6, [C * Vc * Vc * 1e6, C * Vc * 1e6, E * 1e6 / Vc], "μJ",
                   "U = ½CV² = ½ × %s μF × %d² = %s μJ." % (num(C * 1e6), Vc, num(E * 1e6)))
    if k == 13:
        Is = R.choice([(2, 3), (1.5, 0.5), (4, 1), (0.3, 0.2), (5, 2), (1, 2.5)])
        a, b = Is
        return nqv("At a junction, currents of %s A and %s A flow in, and one wire carries current out. What is the current in that wire?" % (num(a), num(b)), a + b,
                   [abs(a - b), a * b, (a + b) / 2], "A", "Kirchhoff’s junction rule: current in = current out, so %s + %s = %s A." % (num(a), num(b), num(a + b)))
    if k == 14:
        drops = R.sample([1, 2, 3, 4, 5, 6], 2)
        emf = sum(drops) + R.choice([1, 2, 3, 4])
        last = emf - sum(drops)
        return nqv("In a single loop, a %d V battery is in series with three resistors. Two of them have potential drops of %d V and %d V. What is the drop across the third?" % (emf, drops[0], drops[1]),
                   last, [emf, sum(drops), emf + sum(drops)], "V", "Kirchhoff’s loop rule: the drops add to the emf, so %d − %d − %d = %d V." % (emf, drops[0], drops[1], last))
    return bank([
        ("Adding another resistor in parallel to a circuit", "decreases the total resistance", ["increases the total resistance", "does not change the total resistance", "stops the current"],
         "Each new branch gives the current another path."),
        ("Adding another bulb in series with a single bulb on the same battery makes each bulb", "dimmer", ["brighter", "the same brightness", "go out"],
         "The total resistance rises, so the current and the power in each bulb fall."),
        ("An ideal ammeter is connected", "in series and has nearly zero resistance", ["in parallel and has nearly zero resistance", "in series and has very large resistance", "in parallel and has very large resistance"],
         "It must carry the same current without changing it."),
        ("An ideal voltmeter is connected", "in parallel and has very large resistance", ["in series and has very large resistance", "in parallel and has nearly zero resistance", "in series and has nearly zero resistance"],
         "It measures the potential difference without drawing current."),
        ("Kirchhoff’s junction rule is a statement of conservation of", "charge", ["energy", "momentum", "mass"], "Charge cannot pile up at a junction."),
        ("Kirchhoff’s loop rule is a statement of conservation of", "energy", ["charge", "momentum", "current"], "The potential changes around any closed loop add to zero."),
        ("Just after a switch is closed in a series circuit with an uncharged capacitor, the capacitor acts like", "a wire (zero potential difference)", ["an open switch", "a very large resistor", "a battery"],
         "With no charge, there is no potential difference across it, so current flows freely at first."),
        ("A long time after a capacitor in a DC circuit is charged, the current in its branch is", "zero", ["at its maximum", "equal to the battery current", "half its first value"], "A fully charged capacitor blocks steady current."),
        ("Conventional current flows", "from the positive terminal to the negative terminal through the external circuit", ["from negative to positive through the external circuit", "only inside the battery", "in the same direction as electrons move"],
         "Electrons move the opposite way to conventional current."),
        ("In a series circuit, the current is", "the same in every component", ["largest in the largest resistor", "shared equally between branches", "zero in the smallest resistor"], "There is only one path."),
        ("In a parallel circuit, the potential difference across each branch is", "the same as across the whole combination", ["shared in proportion to resistance", "zero", "largest across the smallest resistor"],
         "Each branch connects the same two points."),
    ])(R, lv)


def sci(x):
    if x == 0:
        return "0"
    e = int(math.floor(math.log10(abs(x))))
    if -2 <= e <= 4:
        return num(x)
    m = x / 10 ** e
    ms = num(m)
    return "%s × 10<sup>%s</sup>" % (ms, ("−%d" % -e) if e < 0 else str(e))


def nqv(q, v, wrongs, unit, e):
    u = (" " + unit) if unit else ""
    a = num(v) + u
    ws = []
    for w in wrongs:
        if w is None or w <= 0:
            continue
        s = num(w) + u
        if s != a and s not in ws:
            ws.append(s)
    for f in (2, 0.5, 4, 0.25, 10):
        s = num(v * f) + u
        if s != a and s not in ws:
            ws.append(s)
    return item(q, a, ws, e)


# ------------------------------------------------------------------ AP Physics 2: geometric optics
MAT = [("air", 1.00), ("water", 1.33), ("glass", 1.50), ("crown glass", 1.52), ("diamond", 2.42), ("acrylic", 1.49), ("ice", 1.31), ("ethanol", 1.36)]
SIN = {20: 0.342, 25: 0.423, 30: 0.5, 35: 0.574, 40: 0.643, 45: 0.707, 50: 0.766, 55: 0.819, 60: 0.866}


def optics2(R, lv):
    k = R.randrange(14)
    if k == 0:
        (m1, n1), (m2, n2) = R.sample(MAT, 2)
        if n1 == n2:
            return None
        th = R.choice(list(SIN))
        s2 = n1 * SIN[th] / n2
        if s2 >= 1:
            return item("Light goes from %s (n = %s) into %s (n = %s) at %d° to the normal. What happens?" % (m1, num(n1), m2, num(n2), th),
                        "Total internal reflection: no refracted ray", ["It refracts toward the normal", "It refracts at %d°" % th, "It refracts away from the normal at 90°"],
                        "n₁ sin θ₁ / n₂ = %s &gt; 1, so no refraction angle exists." % num(s2))
        ang = math.degrees(math.asin(s2))
        w = [math.degrees(math.asin(min(.999, n2 * SIN[th] / n1))) if n2 * SIN[th] / n1 < 1 else th + 10, th * n1 / n2, th]
        return nqv("Light travels from %s (n = %s) into %s (n = %s), hitting the boundary at %d° to the normal. What is the angle of refraction?" % (m1, num(n1), m2, num(n2), th),
                   ang, w, "°", "Snell’s law: sin θ₂ = (%s × sin %d°)/%s = %s, so θ₂ = %s°." % (num(n1), th, num(n2), num(s2), num(ang)))
    if k == 1:
        m, n = R.choice(MAT[1:])
        c = math.degrees(math.asin(1 / n))
        return nqv("What is the critical angle for light going from %s (n = %s) into air?" % (m, num(n)), c, [math.degrees(math.asin(1 / n / 1.0)) + 10, 90 / n, 90 - c], "°",
                   "sin θ<sub>c</sub> = 1/%s = %s, so θ<sub>c</sub> = %s°." % (num(n), num(1 / n), num(c)))
    if k == 2:
        m, n = R.choice(MAT[1:])
        v = 3e8 / n
        return nqv("What is the speed of light in %s (n = %s)?" % (m, num(n)), v / 1e8, [3 * n, 3, 3 / n / 2], "× 10<sup>8</sup> m/s",
                   "v = c/n = (3.00 × 10⁸)/%s = %s × 10⁸ m/s." % (num(n), num(v / 1e8)))
    if k in (3, 4, 5):
        kind = ["converging lens", "concave mirror", "diverging lens"][k - 3] if k != 5 else R.choice(["diverging lens", "convex mirror"])
        f = R.choice([5, 8, 10, 12, 15, 20, 25, 30])
        if kind in ("diverging lens", "convex mirror"):
            fs = -f
            do = R.choice([5, 10, 15, 20, 30, 40, 60])
        else:
            fs = f
            do = R.choice([x for x in [1.5 * f, 2 * f, 3 * f, 4 * f, 0.5 * f, 1.25 * f, 5 * f] if x != f])
        di = 1 / (1 / fs - 1 / do)
        M = -di / do
        if abs(di) > 1000:
            return None
        if R.random() < .55:
            return nqv("An object is %s cm from a %s of focal length %s cm. Where is the image (distance from the %s)?" % (num(do), kind, num(f), kind.split()[-1]),
                       abs(di), [do, f, abs(1 / (1 / fs + 1 / do)) if (1 / fs + 1 / do) else 2 * f], "cm",
                       "1/f = 1/d<sub>o</sub> + 1/d<sub>i</sub>: 1/d<sub>i</sub> = 1/%s − 1/%s, so d<sub>i</sub> = %s cm (%s image)." % (num(fs), num(do), num(di), "real" if di > 0 else "virtual"))
        nat = ("real, inverted" if di > 0 else "virtual, upright") + (", enlarged" if abs(M) > 1 else ", reduced" if abs(M) < 1 else ", same size")
        opts = ["real, inverted, enlarged", "real, inverted, reduced", "virtual, upright, enlarged", "virtual, upright, reduced", "real, inverted, same size"]
        return item("An object is %s cm from a %s with focal length %s cm. Describe the image." % (num(do), kind, num(f)), nat, shuffle_w(R, [o for o in opts if o != nat]),
                    "d<sub>i</sub> = %s cm and M = −d<sub>i</sub>/d<sub>o</sub> = %s." % (num(di), num(M)))
    if k == 6:
        do, di = R.choice([(10, 30), (20, 60), (15, 30), (30, 15), (40, 10), (12, 36), (24, 8)])
        M = -di / do
        return nqv("A lens forms a real image %d cm from the lens of an object %d cm away. What is the size of the magnification?" % (di, do), abs(M), [do / di, di + do, di - do], "",
                   "|M| = d<sub>i</sub>/d<sub>o</sub> = %d/%d = %s." % (di, do, num(abs(M))))
    if k == 7:
        do, di = R.choice([(30, 15), (20, 20), (60, 20), (40, 40), (15, 30), (12, 6), (36, 18)])
        f = 1 / (1 / do + 1 / di)
        return nqv("A converging lens forms a real image %d cm away from an object placed %d cm in front of it. What is the focal length?" % (di, do), f, [do + di, (do + di) / 2, abs(do - di)], "cm",
                   "1/f = 1/%d + 1/%d, so f = %s cm." % (do, di, num(f)))
    if k == 8:
        r = R.choice([10, 20, 24, 30, 40, 50, 60])
        return nqv("A spherical mirror has a radius of curvature of %d cm. What is its focal length?" % r, r / 2, [r, r * 2, r / 4], "cm", "f = R/2 = %s cm." % num(r / 2))
    if k == 9:
        P = R.choice([2, 4, 5, 10, 2.5, -2, -4, 8])
        f = 100 / P
        return nqv("A lens has a power of %s diopters. What is the magnitude of its focal length?" % num(P), abs(f), [abs(P), abs(1 / P), abs(f) * 10], "cm",
                   "f = 1/P = 1/%s m = %s cm (%s lens)." % (num(P), num(f), "converging" if P > 0 else "diverging"))
    if k == 10:
        th = R.choice([20, 25, 30, 35, 40, 50, 60])
        q = R.choice(["angle of reflection", "angle between the reflected ray and the mirror"])
        ans = th if q == "angle of reflection" else 90 - th
        return nqv("A ray strikes a plane mirror at %d° to the normal. What is the %s?" % (th, q), ans, [90 - ans if 90 - ans != ans else 2 * th, 2 * th, 180 - th], "°",
                   "The angle of reflection equals the angle of incidence (%d°), measured from the normal." % th)
    if k == 11:
        (m1, n1), (m2, n2) = R.sample(MAT, 2)
        if n1 == n2:
            return None
        ans = "toward the normal" if n2 > n1 else "away from the normal"
        return item("Light passes from %s into %s. How does the ray bend?" % (m1, m2), ans, ["away from the normal" if ans == "toward the normal" else "toward the normal", "it does not bend", "it reflects back"],
                    "%s has a %s index of refraction than %s, so the light %s and bends %s." % (m2.capitalize(), "higher" if n2 > n1 else "lower", m1, "slows down" if n2 > n1 else "speeds up", ans))
    if k == 12:
        h, do, di = R.choice([(2, 10, 30), (4, 20, 20), (3, 15, 45), (5, 40, 10), (6, 30, 15), (1.5, 12, 36)])
        hi = h * di / do
        return nqv("A %s cm tall object forms a real image; d<sub>o</sub> = %d cm and d<sub>i</sub> = %d cm. How tall is the image?" % (num(h), do, di), hi, [h * do / di, h, h + di - do if h + di - do > 0 else h * 3], "cm",
                   "h<sub>i</sub>/h<sub>o</sub> = d<sub>i</sub>/d<sub>o</sub>, so h<sub>i</sub> = %s × %d/%d = %s cm (inverted)." % (num(h), di, do, num(hi)))
    return bank([
        ("Total internal reflection can happen only when light", "goes from a higher index to a lower index at more than the critical angle",
         ["goes from a lower index to a higher index", "hits any boundary at 90°", "travels in a vacuum"], "Only then can the refraction angle reach 90°."),
        ("An optical fiber keeps light inside it by", "total internal reflection", ["refraction into the cladding", "diffraction", "absorption"], "The core has a higher index than the cladding."),
        ("A plane mirror forms an image that is", "virtual, upright and the same size", ["real and inverted", "virtual and smaller", "real and the same size"], "The image is as far behind the mirror as the object is in front."),
        ("An object placed at the focal point of a converging lens forms", "no image (the rays leave parallel)", ["a real image at 2f", "a virtual image at f", "an image the same size"], "1/d<sub>i</sub> = 0."),
        ("A diverging lens always forms an image that is", "virtual, upright and reduced", ["real and inverted", "virtual and enlarged", "real and enlarged"], "Its rays spread out, so they only seem to meet."),
        ("A convex mirror is used as a car side mirror because it", "gives a wide field of view with upright images", ["magnifies distant cars", "forms real images", "removes glare"], "Its images are always virtual, upright and smaller."),
        ("A magnifying glass uses a converging lens with the object", "inside the focal length", ["at 2f", "beyond 2f", "at the focal point"], "Then the image is virtual, upright and enlarged."),
        ("In the thin lens equation, a negative image distance means the image is", "virtual (on the same side as the object)", ["real", "inverted", "larger"], "Real images have d<sub>i</sub> &gt; 0."),
        ("A negative magnification means the image is", "inverted", ["upright", "virtual", "smaller"], "M = −d<sub>i</sub>/d<sub>o</sub>; real images give negative M."),
        ("Dispersion in a prism happens because", "the index of refraction depends on wavelength", ["light reflects inside the prism", "the prism absorbs some colors", "light speeds up in glass"],
         "Violet light bends more than red light."),
    ])(R, lv)


MAKERS.update({"circuits2": circuits2, "optics2": optics2})
