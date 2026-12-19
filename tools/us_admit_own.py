# -*- coding: utf-8 -*-
"""Own questions for the US admission tests (ISEE, SSAT, HSPT; tools/us_admit.py): quantitative comparison and verbal logic.
Each maker is fn(R, lv) -> item {q, c, a, e} or None; lv is 0..1 (easy -> test level). Registered in uk_gcse_own.MAKERS."""
from fractions import Fraction as F
import uk_gcse_own

A_GT, B_GT, EQ, CD = ("The quantity in Column A is greater.", "The quantity in Column B is greater.",
                      "The two quantities are equal.", "The relationship cannot be determined from the information given.")
CHOICES = [A_GT, B_GT, EQ, CD]


def n(x):
    if isinstance(x, F):
        if x.denominator == 1:
            x = x.numerator
        else:
            return "%d/%d" % (x.numerator, x.denominator) if x > 0 else "−%d/%d" % (-x.numerator, x.denominator)
    if isinstance(x, float) and x == int(x):
        x = int(x)
    s = "{:,}".format(x) if isinstance(x, int) else ("%g" % x)
    return s.replace("-", "−")


def table(info, a, b):
    t = "<table class='sn-table'><tr><th>Column A</th><th>Column B</th></tr><tr><td>%s</td><td>%s</td></tr></table>" % (a, b)
    info = info.replace("<", "&lt;").replace(">", "&gt;").replace("&lt;sup&gt;", "<sup>").replace("&lt;/sup&gt;", "</sup>")
    return (info + "<br>" if info else "") + "Compare the two quantities." + t


def rel(va, vb):
    return A_GT if va > vb else B_GT if vb > va else EQ


def qc_item(R, info, a, b, ans, e):
    return {"q": table(info, a, b), "c": list(CHOICES), "a": CHOICES.index(ans), "e": e}


def qc_arith(R, lv):
    k = R.choice(["mul", "frac", "pct", "pow"] if lv > .3 else ["mul", "add", "frac"])
    if k == "add":
        a, b, c, d = [R.randint(12, 99) for _ in range(4)]
        va, vb = a + b, c + d
        return qc_item(R, "", "%d + %d" % (a, b), "%d + %d" % (c, d), rel(va, vb), "Column A is %d and Column B is %d." % (va, vb))
    if k == "mul":
        a, b = R.randint(3, 19), R.randint(3, 19)
        if R.random() < .3:
            c, d = b, a
        else:
            c, d = R.randint(3, 19), R.randint(3, 19)
        va, vb = a * b, c * d
        return qc_item(R, "", "%d × %d" % (a, b), "%d × %d" % (c, d), rel(va, vb), "Column A is %s and Column B is %s." % (n(va), n(vb)))
    if k == "frac":
        p, q = R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (3, 5), (1, 6), (5, 6), (3, 8)])
        m = q * R.randint(2, 12)
        r, s = R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (3, 5), (1, 5), (4, 5)])
        mm = s * R.randint(2, 12)
        va, vb = F(p * m, q), F(r * mm, s)
        return qc_item(R, "", "%d/%d of %d" % (p, q, m), "%d/%d of %d" % (r, s, mm), rel(va, vb), "%d/%d of %d is %s and %d/%d of %d is %s." % (p, q, m, n(va), r, s, mm, n(vb)))
    if k == "pct":
        p, m = R.choice([10, 20, 25, 30, 40, 50, 60, 75]), R.randint(2, 20) * 20
        r, mm = R.choice([10, 20, 25, 30, 40, 50, 60, 75]), R.randint(2, 20) * 20
        va, vb = F(p * m, 100), F(r * mm, 100)
        return qc_item(R, "", "%d%% of %d" % (p, m), "%d%% of %d" % (r, mm), rel(va, vb), "%d%% of %d is %s and %d%% of %d is %s." % (p, m, n(va), r, mm, n(vb)))
    a, b = R.randint(2, 6), R.randint(2, 6)
    if a == b:
        return None
    va, vb = a ** b, b ** a
    return qc_item(R, "", "%d<sup>%d</sup>" % (a, b), "%d<sup>%d</sup>" % (b, a), rel(va, vb), "%d<sup>%d</sup> = %s and %d<sup>%d</sup> = %s." % (a, b, n(va), b, a, n(vb)))


def qc_variable(R, lv):
    k = R.choice(["pos_sq", "neg_cube", "int_range", "frac_x", "sum_fixed", "lin"])
    if k == "pos_sq":
        return qc_item(R, "x > 0", "x", "x<sup>2</sup>", CD,
                       "If x = 2, then x<sup>2</sup> is greater, but if x = 1/2, then x is greater. The answer depends on x.")
    if k == "neg_cube":
        return qc_item(R, "x < 0", "x<sup>3</sup>", "x<sup>2</sup>", B_GT,
                       "For a negative x, x<sup>3</sup> is negative and x<sup>2</sup> is positive, so Column B is always greater.")
    if k == "int_range":
        lo = R.randint(-5, 15)
        return qc_item(R, "x is an integer and %s < x < %s" % (n(lo), n(lo + 2)), "x", n(lo + 1), EQ,
                       "The only integer between %s and %s is %s." % (n(lo), n(lo + 2), n(lo + 1)))
    if k == "frac_x":
        return qc_item(R, "0 < x < 1", "1/x", "x", A_GT, "For 0 < x < 1, x is less than 1 and 1/x is greater than 1.")
    if k == "sum_fixed":
        s = R.randint(10, 40)
        return qc_item(R, "a + b = %d and a > b" % s, "a", n(F(s, 2)), A_GT,
                       "If a and b were equal, each would be %s. Since a is the larger one, a is more than %s." % (n(F(s, 2)), n(F(s, 2))))
    m, c, x = R.randint(2, 6), R.randint(1, 20), R.randint(1, 9)
    y = m * x + c
    t = R.randint(-3, 3)
    return qc_item(R, "%dx + %d = %d" % (m, c, y), "x", n(x + t), rel(x, x + t), "Subtract %d and divide by %d: x = %d." % (c, m, x))


def qc_stats_geo(R, lv):
    k = R.choice(["mean_median", "rect_square", "perim", "angle"])
    if k == "mean_median":
        xs = sorted(R.sample(range(1, 40), 5))
        mean, med = F(sum(xs), 5), xs[2]
        return qc_item(R, "The data set is %s." % ", ".join(map(str, xs)), "the mean", "the median", rel(mean, med),
                       "The mean is %d ÷ 5 = %s and the median is %d." % (sum(xs), n(mean), med))
    if k == "rect_square":
        l, w = R.randint(2, 15), R.randint(2, 15)
        s = R.randint(2, 15)
        return qc_item(R, "A rectangle is %d by %d. A square has side %d." % (l, w, s), "the area of the rectangle", "the area of the square",
                       rel(l * w, s * s), "The rectangle has area %d and the square has area %d." % (l * w, s * s))
    if k == "perim":
        s = R.randint(3, 20)
        a, b = R.randint(3, 20), R.randint(3, 20)
        return qc_item(R, "A square has side %d. A rectangle is %d by %d." % (s, a, b), "the perimeter of the square", "the perimeter of the rectangle",
                       rel(4 * s, 2 * (a + b)), "The square's perimeter is %d and the rectangle's is %d." % (4 * s, 2 * (a + b)))
    a = R.randint(20, 80)
    b = R.randint(20, 160 - a)
    c = 180 - a - b
    t = R.choice([-10, -5, 0, 5, 10])
    return qc_item(R, "A triangle has angles of %d° and %d°." % (a, b), "the third angle", "%d°" % (c + t), rel(c, c + t),
                   "The angles of a triangle add up to 180°, so the third angle is %d°." % c)


NAMES = ["Ava", "Ben", "Cara", "Dev", "Ella", "Finn", "Gia", "Hugo", "Iris", "Jon", "Kai", "Lena", "Max", "Nina", "Omar", "Pia", "Reed", "Sara", "Theo", "Uma"]
RELS = [("taller than", "shorter than"), ("older than", "younger than"), ("faster than", "slower than"), ("heavier than", "lighter than")]


def logic(R, lv):
    a, b, c = R.sample(NAMES, 3)
    more, less = R.choice(RELS)
    q = "%s is %s %s. %s is %s %s. Which statement must be true?" % (a, more, b, b, more, c)
    ans = R.choice(["%s is %s %s." % (a, more, c), "%s is %s %s." % (c, less, a)])
    wrong = ["%s is %s %s." % (c, more, a), "%s is %s %s." % (a, less, c), "%s is %s %s." % (b, more, a), "%s is %s %s." % (c, more, b)]
    R.shuffle(wrong)
    return uk_gcse_own.it(R, q, ans, wrong, "%s is %s %s, and %s is %s %s, so %s is %s %s." % (a, more, b, b, more, c, a, more, c))


def logic_some(R, lv):
    grp = R.choice([("dogs", "pets", "animals"), ("roses", "flowers", "plants"), ("squares", "rectangles", "shapes"), ("violins", "string instruments", "instruments"),
                    ("oaks", "trees", "plants"), ("trout", "fish", "animals"), ("sedans", "cars", "vehicles"), ("pennies", "coins", "money")])
    x, y, z = grp
    q = "All %s are %s. All %s are %s. Which statement must be true?" % (x, y, y, z)
    ans = "All %s are %s." % (x, z)
    wrong = ["All %s are %s." % (z, x), "All %s are %s." % (y, x), "No %s are %s." % (x, z), "All %s are %s." % (z, y)]
    return uk_gcse_own.it(R, q, ans, wrong, "Every one of the %s is one of the %s, and every one of those is one of the %s." % (x, y, z))


uk_gcse_own.MAKERS["admit_qc_lower"] = [(3, qc_arith), (1, qc_stats_geo)]
uk_gcse_own.MAKERS["admit_qc"] = [(2, qc_arith), (2, qc_variable), (1.5, qc_stats_geo)]
uk_gcse_own.MAKERS["admit_logic"] = [(3, logic), (1, logic_some)]
