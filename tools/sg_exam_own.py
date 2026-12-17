# -*- coding: utf-8 -*-
"""
Own question makers for the Singapore exam practice (sg_exam.py): f(R, lv) -> item or None.
lv is 0..1 (set 1 .. set 50). Wrong answers come from real mistakes.
PSLE style: π = 3.14 or 22/7 as the question says, $ and ¢, cm³ and ℓ, numbers with 5 or more digits grouped
with a no-break space (12 345), Singapore names.
"""
from fractions import Fraction as F

NB = "\u00a0"
GIRLS = ["Siti", "Nurul", "Farah", "Mei Ling", "Hui Min", "Xin Yi", "Priya", "Devi", "Kavya", "Chloe", "Sarah", "Aisha"]
BOYS = ["Ali", "Ahmad", "Hafiz", "Wei Ming", "Jun Jie", "Zhi Hao", "Raju", "Kumar", "Arjun", "Ethan", "Ryan", "Marcus"]


def num(x):
    """exact decimal text; 5 or more digits in the whole part grouped with a no-break space"""
    x = F(x)
    neg = x < 0
    x = abs(x)
    d, k = x.denominator, 0
    while (10 ** k) % d and k < 8:
        k += 1
    if (10 ** k) % d:
        raise ValueError("not exact")
    n = x.numerator * (10 ** k // d)
    s = str(n).rjust(k + 1, "0")
    w, f = (s[:-k], s[-k:].rstrip("0")) if k else (s, "")
    if len(w) >= 5:
        g = []
        while w:
            g.insert(0, w[-3:])
            w = w[:-3]
        w = NB.join(g)
    return ("−" if neg else "") + w + ("." + f if f else "")


def fq(x):
    """a number, or a fraction when it is not an exact decimal"""
    x = F(x)
    try:
        return num(x)
    except ValueError:
        w, r = divmod(x.numerator, x.denominator)
        f = "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (r, x.denominator)
        return (num(w) + " " + f) if w else f


def money(x):
    x = F(x)
    if x.denominator == 1:
        return "$" + num(x)
    return "$" + num(x.numerator * 100 // x.denominator // 100) + "." + "%02d" % (x * 100 % 100)


def mc(R, q, ans, wrongs, e):
    ans = str(ans)
    seen = {ans}
    w = []
    for x in wrongs:
        x = str(x)
        if x not in seen and x and not x.startswith("−"):
            seen.add(x)
            w.append(x)
        if len(w) == 3:
            break
    if len(w) < 3:
        return None
    c = [ans] + w
    R.shuffle(c)
    return {"q": q, "c": c, "a": c.index(ans), "e": e}


def tier(lv, *xs):
    return xs[min(len(xs) - 1, int(lv * len(xs)))]


def who(R):
    if R.random() < 0.5:
        return R.choice(GIRLS), "she", "her"
    return R.choice(BOYS), "he", "his"


# ------------------------------------------------------------------ circles
PI = {"3.14": F(314, 100), "22/7": F(22, 7)}
THINGS = [("circle", "cm"), ("circular pond", "m"), ("round table top", "cm"), ("circular garden", "m"), ("clock face", "cm"),
          ("circular rug", "cm"), ("round tray", "cm"), ("circular badge", "mm"), ("circular plate", "cm"), ("circular field", "m"),
          ("round mirror", "cm"), ("circular coaster", "mm"), ("circular track", "m"), ("round cake", "cm"), ("circular window", "cm")]


def _pi(R, size):
    """(text, value, radius) with a radius that suits the value of π"""
    if R.random() < 0.5:
        return "22/7", PI["22/7"], 7 * R.randint(1, 10 if size else 5)
    return "3.14", PI["3.14"], R.randint(2, 40 if size else 15)


def _thing(R):
    return R.choice(THINGS)


def ci_radius(R, lv):
    t, u = _thing(R)
    if R.random() < 0.5:
        d = 2 * R.randint(3, 80)
        return mc(R, "The diameter of a %s is %s %s. What is its radius?" % (t, num(d), u), "%s %s" % (num(d // 2), u),
                  ["%s %s" % (num(d * 2), u), "%s %s" % (num(d), u), "%s %s" % (num(d // 2 + 2), u)], "The radius is half the diameter: %s ÷ 2 = <b>%s %s</b>." % (num(d), num(d // 2), u))
    r = R.randint(3, 80)
    return mc(R, "The radius of a %s is %s %s. What is its diameter?" % (t, num(r), u), "%s %s" % (num(2 * r), u),
              ["%s %s" % (num(r), u), "%s %s" % (num(r * 4), u), "%s %s" % (num(2 * r + 2), u)], "The diameter is twice the radius: 2 × %s = <b>%s %s</b>." % (num(r), num(2 * r), u))


def ci_circ(R, lv):
    pt, pv, r = _pi(R, lv > 0.4)
    t, u = _thing(R)
    by_d = R.random() < 0.5
    c = 2 * pv * r
    given = "diameter of %s %s" % (num(2 * r), u) if by_d else "radius of %s %s" % (num(r), u)
    q = "A %s has a %s. Find its circumference. (Take π = %s.)" % (t, given, pt)
    return mc(R, q, "%s %s" % (num(c), u), ["%s %s" % (num(pv * r), u), "%s %s" % (num(pv * r * r), u), "%s %s" % (num(4 * pv * r), u)],
              "Circumference = π × diameter = %s × %s = <b>%s %s</b>." % (pt, num(2 * r), num(c), u))


def ci_area(R, lv):
    pt, pv, r = _pi(R, lv > 0.4)
    t, u = _thing(R)
    by_d = R.random() < 0.5
    a = pv * r * r
    given = "diameter of %s %s" % (num(2 * r), u) if by_d else "radius of %s %s" % (num(r), u)
    q = "A %s has a %s. Find its area. (Take π = %s.)" % (t, given, pt)
    w = [num(pv * 4 * r * r), num(2 * pv * r), num(pv * r)]
    return mc(R, q, "%s %s²" % (num(a), u), ["%s %s²" % (x, u) for x in w],
              "Area = π × radius × radius = %s × %s × %s = <b>%s %s²</b>.%s" % (pt, num(r), num(r), num(a), u, " The radius is %s ÷ 2 = %s %s." % (num(2 * r), num(r), u) if by_d else ""))


def ci_semi_perim(R, lv):
    pt, pv, r = _pi(R, True)
    t, u = R.choice([("A semicircle", "cm"), ("A semicircular flower bed", "m"), ("A semicircular stage", "m"), ("A semicircular window", "cm"), ("A semicircular mat", "cm")])
    d = 2 * r
    arc = pv * d / 2
    q = "%s has a diameter of %s %s. Find its perimeter. (Take π = %s.)" % (t, num(d), u, pt)
    return mc(R, q, "%s %s" % (num(arc + d), u), ["%s %s" % (num(arc), u), "%s %s" % (num(pv * d + d), u), "%s %s" % (num(arc + r), u)],
              "Curved part = ½ × π × %s = %s %s. Add the straight edge (the diameter): %s + %s = <b>%s %s</b>." % (num(d), num(arc), u, num(arc), num(d), num(arc + d), u))


def ci_quarter_perim(R, lv):
    pt, pv, r = _pi(R, True)
    u = R.choice(["cm", "m"])
    arc = 2 * pv * r / 4
    q = "A quarter circle has a radius of %s %s. Find its perimeter. (Take π = %s.)" % (num(r), u, pt)
    return mc(R, q, "%s %s" % (num(arc + 2 * r), u), ["%s %s" % (num(arc), u), "%s %s" % (num(arc + r), u), "%s %s" % (num(arc + 4 * r), u)],
              "Curved part = ¼ × 2 × π × %s = %s %s. Add the two radii: %s + %s + %s = <b>%s %s</b>." % (num(r), num(arc), u, num(arc), num(r), num(r), num(arc + 2 * r), u))


def ci_part_area(R, lv):
    pt, pv, r = _pi(R, True)
    u = R.choice(["cm", "m"])
    k = R.choice([2, 4])
    a = pv * r * r / k
    name = "semicircle" if k == 2 else "quarter circle"
    q = "Find the area of a %s of radius %s %s. (Take π = %s.)" % (name, num(r), u, pt)
    return mc(R, q, "%s %s²" % (num(a), u), ["%s %s²" % (num(pv * r * r), u), "%s %s²" % (num(2 * pv * r / k), u), "%s %s²" % (num(pv * r * r / (6 - k)), u)],
              "Area of the whole circle = %s × %s × %s = %s %s². The %s is %s of it: <b>%s %s²</b>." % (pt, num(r), num(r), num(pv * r * r), u, name, "half" if k == 2 else "a quarter", num(a), u))


def ci_back(R, lv):
    pt, pv, r = _pi(R, True)
    t, u = _thing(R)
    c = 2 * pv * r
    if R.random() < 0.5:
        q = "The circumference of a %s is %s %s. What is its diameter? (Take π = %s.)" % (t, num(c), u, pt)
        return mc(R, q, "%s %s" % (num(2 * r), u), ["%s %s" % (num(r), u), "%s %s" % (num(4 * r), u), "%s %s" % (num(2 * r + 2), u)],
                  "Diameter = circumference ÷ π = %s ÷ %s = <b>%s %s</b>." % (num(c), pt, num(2 * r), u))
    a = pv * r * r
    q = "The area of a %s is %s %s². What is its radius? (Take π = %s.)" % (t, num(a), u, pt)
    return mc(R, q, "%s %s" % (num(r), u), ["%s %s" % (num(2 * r), u), "%s %s" % (num(r * r), u), "%s %s" % (num(r + 1), u)],
              "radius × radius = %s ÷ %s = %s, so the radius is <b>%s %s</b>." % (num(a), pt, num(r * r), num(r), u))


def ci_square_quarter(R, lv):
    pt, pv, r = _pi(R, True)
    sq = r * r
    qa = pv * r * r / 4
    if R.random() < 0.5:
        q = ("ABCD is a square of side %s cm. A quarter circle with centre A and radius AB is drawn inside it. "
             "Find the area of the part of the square outside the quarter circle. (Take π = %s.)" % (num(r), pt))
        return mc(R, q, num(sq - qa) + " cm²", [num(qa) + " cm²", num(sq + qa) + " cm²", num(sq - pv * r / 2) + " cm²"],
                  "Square = %s × %s = %s cm². Quarter circle = ¼ × %s × %s × %s = %s cm². Shaded = %s − %s = <b>%s cm²</b>." % (
                      num(r), num(r), num(sq), pt, num(r), num(r), num(qa), num(sq), num(qa), num(sq - qa)))
    d = 2 * r
    big = d * d
    ca = pv * r * r
    q = ("A circle of diameter %s cm fits exactly inside a square of side %s cm. Find the area of the square not covered by the circle. (Take π = %s.)" % (num(d), num(d), pt))
    return mc(R, q, num(big - ca) + " cm²", [num(ca) + " cm²", num(big - pv * d * d) + " cm²" if big > pv * d * d else num(big + ca) + " cm²", num(big - pv * d) + " cm²"],
              "Square = %s × %s = %s cm². Circle = %s × %s × %s = %s cm². Uncovered = <b>%s cm²</b>." % (num(d), num(d), num(big), pt, num(r), num(r), num(ca), num(big - ca)))


def ci_ring(R, lv):
    pt, pv, _ = _pi(R, True)
    if pt == "22/7":
        big = 7 * R.randint(2, 8)
        small = 7 * R.randint(1, big // 7 - 1)
    else:
        big = R.randint(5, 25)
        small = R.randint(2, big - 1)
    a = pv * (big * big - small * small)
    t = R.choice(["Two circles have the same centre.", "A circular path goes round a circular pond.", "A round mirror has a frame of equal width all round."])
    q = "%s The outer radius is %s cm and the inner radius is %s cm. Find the area of the ring between them. (Take π = %s.)" % (t, num(big), num(small), pt)
    return mc(R, q, num(a) + " cm²", [num(pv * (big - small) ** 2) + " cm²", num(pv * big * big) + " cm²", num(2 * pv * (big - small)) + " cm²"],
              "Big circle − small circle = %s × (%s × %s − %s × %s) = %s × %s = <b>%s cm²</b>." % (
                  pt, num(big), num(big), num(small), num(small), pt, num(big * big - small * small), num(a)))


def ci_wheel(R, lv):
    pt, pv, r = _pi(R, True)
    n = R.choice([5, 10, 20, 25, 40, 50, 100])
    d = 2 * r
    dist = pv * d * n
    t = R.choice(["A bicycle wheel", "A wheel", "A trundle wheel", "A toy car wheel", "A roller"])
    q = "%s has a diameter of %s cm. How far does it travel in %d complete turns? (Take π = %s.)" % (t, num(d), n, pt)
    return mc(R, q, num(dist) + " cm", [num(pv * r * n) + " cm", num(pv * r * r * n) + " cm", num(d * n) + " cm"],
              "One turn = circumference = %s × %s = %s cm. %d turns: %s × %d = <b>%s cm</b>." % (pt, num(d), num(pv * d), n, num(pv * d), n, num(dist)))


# ------------------------------------------------------------------ algebra
V = ["a", "b", "c", "k", "m", "n", "p", "r", "t", "w", "x", "y", "z"]


def term(k, v):
    return ("" if k == 1 else num(k)) + "<i>%s</i>" % v


def expr(k, v, c):
    if c == 0:
        return term(k, v)
    return "%s %s %s" % (term(k, v), "+" if c > 0 else "−", num(abs(c)))


def al_simplify(R, lv):
    v = R.choice(V)
    a, b = R.randint(2, 12), R.randint(1, 9)
    c, d = R.randint(1, 15), R.randint(1, 15)
    sub = R.random() < 0.5 and a > b
    if R.random() < tier(lv, 0.8, 0.5, 0.3):
        k = a - b if sub else a + b
        q = "Simplify %s %s %s." % (term(a, v), "−" if sub else "+", term(b, v))
        return mc(R, q, term(k, v) if k else "0", [term(a + b if sub else abs(a - b) or a * b, v), num(k), term(a * b, v) + "<sup>2</sup>" if False else "%s<i>%s</i><sup>2</sup>" % (num(k), v)],
                  "Only the number of <i>%s</i>'s changes: %d %s %d = %d, so the answer is <b>%s</b>." % (v, a, "−" if sub else "+", b, k, term(k, v)))
    sgn = R.choice([1, -1])
    k = a + (-b if sub else b)
    cc = c + sgn * d
    if k <= 0:
        return None
    q = "Simplify %s + %s %s %s %s %s." % (term(a, v), num(c), "−" if sub else "+", term(b, v), "+" if sgn > 0 else "−", num(d))
    right = expr(k, v, cc)
    return mc(R, q, right, [term(k + cc, v) if k + cc > 0 else expr(k, v, -cc), expr(k, v, c - sgn * d), expr(a + b if sub else abs(a - b) or 1, v, cc)],
              "Collect the <i>%s</i> terms: %d %s %d = %d. Collect the numbers: %d %s %d = %d. So the answer is <b>%s</b>. %s and the number cannot be joined." % (
                  v, a, "−" if sub else "+", b, k, c, "+" if sgn > 0 else "−", d, cc, right, term(k, v)))


def al_value(R, lv):
    v = R.choice(V)
    n = R.randint(2, 12)
    a = R.randint(2, 9)
    c = R.randint(1, 20)
    k = R.randrange(4)
    if k == 0:
        q = "Find the value of %s when <i>%s</i> = %d." % (term(a, v), v, n)
        return mc(R, q, num(a * n), [str(a) + str(n), num(a + n), num(a * n + a)], "%s means %d × <i>%s</i> = %d × %d = <b>%d</b>." % (term(a, v), a, v, a, n, a * n))
    if k == 1:
        q = "Find the value of %s when <i>%s</i> = %d." % (expr(a, v, c), v, n)
        return mc(R, q, num(a * n + c), [num(a * (n + c)), str(a) + str(n) + "+" + str(c) if False else num(a + n + c), num(a * n - c) if a * n > c else num(a * n * c)],
                  "%d × %d + %d = %d + %d = <b>%d</b>. Multiply before you add." % (a, n, c, a * n, c, a * n + c))
    if k == 2:
        m = n * a
        q = "Find the value of <span class='fr'><span class='fn'><i>%s</i></span><span class='fd'>%d</span></span> + %d when <i>%s</i> = %d." % (v, a, c, v, m)
        return mc(R, q, num(n + c), [num(m + c), num(m * a + c), fq(F(m + c, a)) if (m + c) % a == 0 else num(n + c + 1)],
                  "%d ÷ %d = %d, then %d + %d = <b>%d</b>." % (m, a, n, n, c, n + c))
    m = R.randint(c // a + 2, 20)
    q = "Find the value of %d − %s when <i>%s</i> = %d." % (a * m + R.randint(1, 9) if False else a * m + c, term(a, v), v, m)
    tot = a * m + c
    return mc(R, q, num(c), [num(tot - m), num(tot + a * m), num(tot - a - m)], "%d × %d = %d, and %d − %d = <b>%d</b>." % (a, m, a * m, tot, a * m, c))


def al_solve(R, lv):
    v = R.choice(V)
    x = R.randint(2, tier(lv, 12, 20, 40))
    a = R.randint(2, 9)
    b = R.randint(1, 30)
    k = R.randrange(3)
    if k == 0:
        q = "Solve %s = %d." % (expr(a, v, b), a * x + b)
        return mc(R, q, "<i>%s</i> = %d" % (v, x), ["<i>%s</i> = %s" % (v, fq(F(a * x + 2 * b, a)) if (a * x + 2 * b) % a == 0 else num(x + b)),
                                                    "<i>%s</i> = %d" % (v, a * x), "<i>%s</i> = %d" % (v, a * x + b - b // 2 if False else x + 1)],
                  "Take away %d from both sides: %s = %d. Divide by %d: <b><i>%s</i> = %d</b>." % (b, term(a, v), a * x, a, v, x))
    if k == 1:
        q = "Solve %s = %d." % (expr(a, v, -b) if a * x > b else expr(a, v, b), a * x - b if a * x > b else a * x + b)
        if a * x <= b:
            return None
        return mc(R, q, "<i>%s</i> = %d" % (v, x), ["<i>%s</i> = %s" % (v, fq(F(a * x - 2 * b, a))) if a * x > 2 * b and (a * x - 2 * b) % a == 0 else "<i>%s</i> = %d" % (v, x + 2),
                                                    "<i>%s</i> = %d" % (v, a * x), "<i>%s</i> = %d" % (v, x - 1)],
                  "Add %d to both sides: %s = %d. Divide by %d: <b><i>%s</i> = %d</b>." % (b, term(a, v), a * x, a, v, x))
    q = "Solve <span class='fr'><span class='fn'><i>%s</i></span><span class='fd'>%d</span></span> = %d." % (v, a, x)
    return mc(R, q, "<i>%s</i> = %d" % (v, a * x), ["<i>%s</i> = %s" % (v, fq(F(x, a))), "<i>%s</i> = %d" % (v, a + x), "<i>%s</i> = %d" % (v, x)],
              "Multiply both sides by %d: <b><i>%s</i> = %d</b>." % (a, v, a * x))


def al_write(R, lv):
    nm, he, his = who(R)
    v = R.choice(["n", "p", "x", "y", "k"])
    a, b = R.randint(2, 9), R.randint(2, 30)
    k = R.randrange(6)
    if k == 0:
        q = "%s has <i>%s</i> stickers. %s buys %d more. How many stickers does %s have now?" % (nm, v, he.capitalize(), b, he)
        return mc(R, q, "<i>%s</i> + %d" % (v, b), ["<i>%s</i> − %d" % (v, b), "%d<i>%s</i>" % (b, v), "<i>%s</i> + %d" % (v, b + 1) if False else "%d − <i>%s</i>" % (b, v)],
                  "Buying more adds: <b><i>%s</i> + %d</b>." % (v, b))
    if k == 1:
        q = "A pen costs $<i>%s</i>. How much do %d pens cost, in dollars?" % (v, a)
        return mc(R, q, "%d<i>%s</i>" % (a, v), ["<i>%s</i> + %d" % (v, a), "<span class='fr'><span class='fn'><i>%s</i></span><span class='fd'>%d</span></span>" % (v, a), "%d + <i>%s</i>" % (a * 10, v)],
                  "%d pens cost %d × $<i>%s</i> = <b>$%d<i>%s</i></b>." % (a, a, v, a, v))
    if k == 2:
        q = "%s shares <i>%s</i> sweets equally among %d friends. How many sweets does each friend get?" % (nm, v, a)
        return mc(R, q, "<span class='fr'><span class='fn'><i>%s</i></span><span class='fd'>%d</span></span>" % (v, a), ["%d<i>%s</i>" % (a, v), "<i>%s</i> − %d" % (v, a), "<span class='fr'><span class='fn'>%d</span><span class='fd'><i>%s</i></span></span>" % (a, v)],
                  "Sharing equally means dividing: <b><i>%s</i> ÷ %d</b>." % (v, a))
    if k == 3:
        q = "%s is <i>%s</i> years old. %s mother is %d times as old as %s. How old is %s mother?" % (nm, v, his.capitalize(), a, "her" if he == "she" else "him", his)
        return mc(R, q, "%d<i>%s</i>" % (a, v), ["<i>%s</i> + %d" % (v, a), "<span class='fr'><span class='fn'><i>%s</i></span><span class='fd'>%d</span></span>" % (v, a), "<i>%s</i> × <i>%s</i>" % (v, v)],
                  "%d times as old: <b>%d<i>%s</i></b>." % (a, a, v))
    if k == 4:
        c = R.randint(2, 9)
        q = "A book costs $<i>%s</i> and a file costs $%d. %s buys %d books and 1 file. How much does %s spend, in dollars?" % (v, c, nm, a, he)
        return mc(R, q, "%d<i>%s</i> + %d" % (a, v, c), ["%d(<i>%s</i> + %d)" % (a, v, c), "<i>%s</i> + %d" % (v, a * c), "%d<i>%s</i>" % (a + c, v)],
                  "%d books: %d<i>%s</i>. Add the file: <b>%d<i>%s</i> + %d</b>." % (a, a, v, a, v, c))
    t = R.choice([50, 100, 20, 10])
    q = "%s had $%d. %s spent $<i>%s</i>. How much money does %s have left, in dollars?" % (nm, t, he.capitalize(), v, he)
    return mc(R, q, "%d − <i>%s</i>" % (t, v), ["<i>%s</i> − %d" % (v, t), "%d + <i>%s</i>" % (t, v), "%d<i>%s</i>" % (t, v)], "Spending takes away: <b>%d − <i>%s</i></b>." % (t, v))


def al_word(R, lv):
    nm, he, his = who(R)
    x = R.randint(3, 25)
    a = R.randint(2, 6)
    b = R.randint(2, 20)
    tot = a * x + b
    q = ("%s thinks of a number, multiplies it by %d and then adds %d. The answer is %d. What is the number?" % (nm, a, b, tot))
    return mc(R, q, num(x), [num(tot - b), fq(F(tot + b, a)) if (tot + b) % a == 0 else num(x + 2), fq(F(tot, a)) if tot % a == 0 else num(x - 1)],
              "Work backwards: %d − %d = %d, then %d ÷ %d = <b>%d</b>." % (tot, b, a * x, a * x, a, x))


# ------------------------------------------------------------------ volume
def vo_cuboid(R, lv):
    l, b, h = R.randint(3, 30), R.randint(2, 20), R.randint(2, 25)
    if R.random() < 0.3:
        s = R.randint(2, 15)
        return mc(R, "A cube has edges of %s cm. What is its volume?" % num(s), num(s ** 3) + " cm³",
                  [num(s * s) + " cm³", num(3 * s) + " cm³", num(6 * s * s) + " cm³"], "Volume = %s × %s × %s = <b>%s cm³</b>." % (num(s), num(s), num(s), num(s ** 3)))
    return mc(R, "A cuboid measures %s cm by %s cm by %s cm. What is its volume?" % (num(l), num(b), num(h)), num(l * b * h) + " cm³",
              [num(l + b + h) + " cm³", num(l * b) + " cm³", num(2 * (l * b + b * h + l * h)) + " cm³"],
              "Volume = length × breadth × height = %s × %s × %s = <b>%s cm³</b>." % (num(l), num(b), num(h), num(l * b * h)))


def vo_litres(R, lv):
    l, b, h = R.choice([10, 20, 25, 30, 40, 50, 60]), R.choice([10, 20, 25, 30, 40]), R.choice([10, 15, 20, 25, 30, 40, 50])
    v = l * b * h
    q = "A tank is a cuboid %s cm long, %s cm wide and %s cm high. How many litres of water can it hold when full? (1 ℓ = 1000 cm³)" % (num(l), num(b), num(h))
    return mc(R, q, num(F(v, 1000)) + " ℓ", [num(v) + " ℓ", num(F(v, 100)) + " ℓ", num(F(v, 10000)) + " ℓ"],
              "Volume = %s × %s × %s = %s cm³ = %s ÷ 1000 = <b>%s ℓ</b>." % (num(l), num(b), num(h), num(v), num(v), num(F(v, 1000))))


def vo_height(R, lv):
    l, b = R.choice([10, 20, 25, 30, 40, 50]), R.choice([10, 20, 25, 30, 40])
    h = R.randint(3, 40)
    v = l * b * h
    if R.random() < 0.5:
        q = "A rectangular tank has a base %s cm by %s cm. It contains %s cm³ of water. What is the height of the water?" % (num(l), num(b), num(v))
    else:
        q = "A rectangular tank has a base %s cm by %s cm. %s ℓ of water is poured into it. What is the height of the water? (1 ℓ = 1000 cm³)" % (num(l), num(b), num(F(v, 1000)))
    return mc(R, q, num(h) + " cm", [num(F(v, l + b)) + " cm" if v % (l + b) == 0 else num(h * 10) + " cm", num(F(v, l)) + " cm", num(h + 5) + " cm"],
              "Height = volume ÷ base area = %s ÷ (%s × %s) = %s ÷ %s = <b>%s cm</b>." % (num(v), num(l), num(b), num(v), num(l * b), num(h)))


def vo_fraction(R, lv):
    l, b, h = R.choice([20, 25, 30, 40, 50, 60]), R.choice([20, 25, 30, 40]), R.choice([20, 30, 40, 50, 60])
    fr = R.choice([F(1, 2), F(1, 4), F(3, 4), F(2, 5), F(3, 5), F(2, 3), F(1, 3)])
    if (h * fr).denominator != 1:
        return None
    wv = l * b * h * fr
    if wv.denominator != 1 or (wv / 1000).denominator > 100:
        return None
    q = "A tank %s cm long, %s cm wide and %s cm high is <span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span> full of water. How much water is in the tank, in litres?" % (
        num(l), num(b), num(h), fr.numerator, fr.denominator)
    full = l * b * h
    return mc(R, q, num(wv / 1000) + " ℓ", [num(F(full, 1000)) + " ℓ", num(F(full, 1000) - wv / 1000) + " ℓ", num(wv) + " ℓ"],
              "Full tank: %s × %s × %s = %s cm³. %s of it: %s cm³ = <b>%s ℓ</b>." % (num(l), num(b), num(h), num(full), "%d/%d" % (fr.numerator, fr.denominator), num(wv), num(wv / 1000)))


def vo_tap(R, lv):
    l, b, h = R.choice([40, 50, 60, 80]), R.choice([30, 40, 50]), R.choice([30, 40, 50, 60])
    v = l * b * h
    rate = R.choice([2, 4, 5, 6, 8, 10, 12, 15])
    t = F(v, 1000 * rate)
    if t.denominator != 1:
        return None
    q = "Water flows from a tap at %d ℓ per minute into an empty tank %s cm by %s cm by %s cm. How long does it take to fill the tank?" % (rate, num(l), num(b), num(h))
    return mc(R, q, num(t) + " min", [num(F(v, 1000) * rate) + " min", num(F(v, 100 * rate)) + " min", num(t + rate) + " min"],
              "Capacity = %s cm³ = %s ℓ. Time = %s ÷ %d = <b>%s min</b>." % (num(v), num(F(v, 1000)), num(F(v, 1000)), rate, num(t)))


def vo_pour(R, lv):
    l1, b1 = R.choice([20, 30, 40]), R.choice([10, 20, 25])
    h1 = R.choice([12, 15, 18, 20, 24, 30])
    v = l1 * b1 * h1
    l2, b2 = R.choice([30, 40, 50, 60]), R.choice([20, 25, 30, 40])
    h2 = F(v, l2 * b2)
    if h2.denominator > 10 or (l1, b1) == (l2, b2):
        return None
    q = ("Tank A, %s cm by %s cm, has water %s cm deep. All the water is poured into empty Tank B, %s cm by %s cm. How deep is the water in Tank B?"
         % (num(l1), num(b1), num(h1), num(l2), num(b2)))
    return mc(R, q, num(h2) + " cm", [num(h1) + " cm", num(F(v, l2)) + " cm" if F(v, l2).denominator <= 10 else num(h2 * 2) + " cm", num(h1 * l2 * b2 / (l1 * b1)) + " cm" if (h1 * F(l2 * b2, l1 * b1)).denominator <= 10 else num(h2 + 3) + " cm"],
              "Volume of water = %s × %s × %s = %s cm³. Depth in B = %s ÷ (%s × %s) = <b>%s cm</b>." % (num(l1), num(b1), num(h1), num(v), num(v), num(l2), num(b2), num(h2)))


def vo_edge(R, lv):
    l, b, h = R.randint(4, 25), R.randint(3, 20), R.randint(2, 20)
    v = l * b * h
    q = "A cuboid has a volume of %s cm³. Its length is %s cm and its breadth is %s cm. What is its height?" % (num(v), num(l), num(b))
    return mc(R, q, num(h) + " cm", [num(v - l - b) + " cm", num(F(v, l)) + " cm" if v % l == 0 else num(h + 2) + " cm", num(F(v, l + b)) + " cm" if v % (l + b) == 0 else num(h * 2) + " cm"],
              "Height = %s ÷ (%s × %s) = %s ÷ %s = <b>%s cm</b>." % (num(v), num(l), num(b), num(v), num(l * b), num(h)))


MAKERS = {
    "circles": [(1, ci_radius), (3, ci_circ), (3, ci_area), (2, ci_semi_perim), (2, ci_quarter_perim), (2, ci_part_area), (2, ci_back), (2, ci_square_quarter), (1, ci_ring), (2, ci_wheel)],
    "algebra": [(3, al_simplify), (3, al_value), (3, al_solve), (3, al_write), (1, al_word)],
    "volume": [(3, vo_cuboid), (2, vo_litres), (2, vo_height), (2, vo_fraction), (1, vo_tap), (1, vo_pour), (2, vo_edge)],
}


# ------------------------------------------------------------------ fraction word problems
def frh(f):
    f = F(f)
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (f.numerator, f.denominator)


FRS = [F(a, b) for b in (3, 4, 5, 6, 7, 8, 9, 10, 12) for a in range(1, b) if F(a, b).denominator == b]
ITEMS = [("stickers", "had"), ("beads", "had"), ("marbles", "had"), ("stamps", "collected"), ("cards", "had"), ("sweets", "bought"), ("eggs", "bought"), ("buns", "baked")]


def fw_part(R, lv):
    nm, he, his = who(R)
    f = R.choice(FRS)
    thing, verb = R.choice(ITEMS)
    tot = f.denominator * R.randint(4, tier(lv, 15, 40, 90))
    part = tot * f
    if R.random() < 0.5:
        q = "%s %s %s %s. %s gave %s of them to %s friends. How many %s did %s give away?" % (nm, verb, num(tot), thing, he.capitalize(), frh(f), his, thing, he)
        return mc(R, q, num(part), [num(tot - part), num(tot // f.denominator), num(tot * f.denominator // f.numerator) if (tot * f.denominator) % f.numerator == 0 else num(part + f.denominator)],
                  "%s of %s = %s ÷ %d × %d = <b>%s</b>." % (frh(f), num(tot), num(tot), f.denominator, f.numerator, num(part)))
    q = "%s %s %s %s. %s gave %s of them away. How many %s did %s have left?" % (nm, verb, num(tot), thing, he.capitalize(), frh(f), thing, he)
    return mc(R, q, num(tot - part), [num(part), num(tot // f.denominator), num(tot - tot // f.denominator) if f.numerator > 1 else num(tot - part - 1)],
              "%s gave away %s of %s = %s. Left: %s − %s = <b>%s</b>. (Or: %s of %s are left.)" % (he.capitalize(), frh(f), num(tot), num(part), num(tot), num(part), num(tot - part), frh(1 - f), num(tot)))


def fw_remainder(R, lv):
    nm, he, his = who(R)
    f1 = R.choice([F(1, 4), F(1, 3), F(2, 5), F(1, 5), F(3, 8), F(1, 6), F(2, 7)])
    f2 = R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
    left = (1 - f1) * (1 - f2)
    u = left.denominator
    k = R.randint(2, tier(lv, 8, 20, 40))
    tot = u * k * (f1.denominator)
    tot = tot // F(tot).denominator
    rest = tot * left
    if rest.denominator != 1 or (tot * f1).denominator != 1:
        return None
    a, b = R.choice([("a dress", "a bag"), ("books", "stationery"), ("a watch", "a meal"), ("a toy", "snacks"), ("shoes", "a cap")])
    q = ("%s spent %s of %s money on %s and %s of the remainder on %s. %s had %s left. How much money did %s have at first?" %
         (nm, frh(f1), his, a, frh(f2), b, he.capitalize(), money(rest), he))
    wrong_whole = rest / (1 - f1 - f2) if f1 + f2 < 1 else rest * 2
    return mc(R, q, money(tot), [money(wrong_whole) if F(wrong_whole).denominator in (1, 2, 4, 5, 10, 20, 25, 50, 100) else money(tot + k), money(rest / (1 - f2)), money(rest / (1 - f1)) if F(rest / (1 - f1)).denominator in (1, 2, 4, 5) else money(tot * 2)],
              "After spending on %s, %s of the money was left. %s of that remainder was left at the end: %s × %s = %s of the money = %s. "
              "So the money at first = %s ÷ %s = <b>%s</b>." % (a, frh(1 - f1), frh(1 - f2), frh(1 - f1), frh(1 - f2), frh(left), money(rest), money(rest), frh(left), money(tot)))


def fw_rest(R, lv):
    f1 = R.choice([F(1, 4), F(1, 3), F(2, 5), F(1, 5), F(1, 6), F(3, 10), F(1, 8)])
    f2 = R.choice([f for f in [F(1, 3), F(1, 4), F(2, 5), F(1, 2), F(1, 6), F(3, 8), F(1, 5)] if f1 + f < 1])
    rest = 1 - f1 - f2
    k = R.randint(3, tier(lv, 15, 40, 80))
    tot = (f1.denominator * f2.denominator // F(f1.denominator, f2.denominator).numerator) * k
    if (tot * rest).denominator != 1 or (tot * f1).denominator != 1 or (tot * f2).denominator != 1:
        return None
    n = tot * rest
    c1, c2, c3 = R.sample(["red", "blue", "green", "yellow", "white", "pink"], 3)
    thing = R.choice(["beads", "balloons", "marbles", "flowers", "buttons"])
    q = "In a box, %s of the %s are %s, %s are %s and the rest are %s. There are %s %s %s. How many %s are there altogether?" % (
        frh(f1), thing, c1, frh(f2), c2, c3, num(n), c3, thing, thing)
    return mc(R, q, num(tot), [num(n * rest.denominator), num(n + tot * f1), num(tot * 2) if n * rest.denominator == tot * 2 else num(tot + n)],
              "%s fraction: 1 − %s − %s = %s. %s of the total = %s, so the total = %s ÷ %s = <b>%s</b>." % (
                  c3.capitalize(), frh(f1), frh(f2), frh(rest), frh(rest), num(n), num(n), frh(rest), num(tot)))


def fw_compare(R, lv):
    f = R.choice([F(a, b) for b in (3, 4, 5, 7, 8, 9, 12) for a in range(1, b) if F(a, b).denominator == b and F(a, b) < F(1, 2)] + [F(5, 12), F(3, 8), F(2, 5)])
    tot = f.denominator * R.randint(10, tier(lv, 30, 60, 120))
    b = tot * f
    g = tot - b
    place = R.choice(["school", "camp", "hall", "concert", "library talk"])
    w1, w2 = R.choice([("boys", "girls"), ("adults", "children"), ("teachers", "pupils")]) if place != "school" else ("boys", "girls")
    q = "There were %s people at a %s. %s of them were %s and the rest were %s. How many more %s than %s were there?" % (num(tot), place, frh(f), w1, w2, w2, w1)
    return mc(R, q, num(g - b), [num(g), num(b), num(tot - 2 * b + 1) if False else num(g + b - b // 2)],
              "%s: %s of %s = %s. %s: %s − %s = %s. Difference: %s − %s = <b>%s</b>." % (w1.capitalize(), frh(f), num(tot), num(b), w2.capitalize(), num(tot), num(b), num(g), num(g), num(b), num(g - b)))


def fw_of_other(R, lv):
    nm, he, his = who(R)
    f = R.choice([F(3, 4), F(2, 3), F(3, 5), F(4, 5), F(5, 6), F(5, 8), F(3, 7), F(4, 9)])
    big = f.denominator * R.randint(4, tier(lv, 12, 25, 50))
    small = big * f
    k = R.randrange(3)
    if k == 0:
        q = "%s's mass is %s of %s father's mass. %s father weighs %s kg. What is %s's mass?" % (nm, frh(f), his, his.capitalize(), num(big), nm)
        return mc(R, q, num(small) + " kg", [num(big - small) + " kg", num(big / f) + " kg" if (big / f).denominator == 1 else num(small + 2) + " kg", num(big + small) + " kg"],
                  "%s of %s kg = <b>%s kg</b>." % (frh(f), num(big), num(small)))
    if k == 1:
        q = "A pencil case costs %s of the price of a bag. The pencil case costs %s. How much does the bag cost?" % (frh(f), money(small))
        return mc(R, q, money(big), [money(small * f) if (small * f * 100).denominator == 1 else money(big + 1), money(small + small * (1 - f)) if (small * (1 - f) * 100).denominator == 1 else money(big - 1), money(big - small)],
                  "%s of the bag's price = %s, so 1 unit = %s ÷ %d = %s and the bag = %d units = <b>%s</b>." % (frh(f), money(small), money(small), f.numerator, money(small / f.numerator), f.denominator, money(big)))
    q = "Container A holds %s of the water in Container B. Together they hold %s ℓ. How much water is in Container B?" % (frh(f), num(big + small))
    return mc(R, q, num(big) + " ℓ", [num(small) + " ℓ", num((big + small) * f) + " ℓ" if ((big + small) * f).denominator == 1 else num(big - 1) + " ℓ", num((big + small) / 2) + " ℓ" if ((big + small) % 2 == 0) else num(big + 2) + " ℓ"],
              "A = %d units, B = %d units. Together %d units = %s ℓ, so 1 unit = %s ℓ and B = %d units = <b>%s ℓ</b>." % (
                  f.numerator, f.denominator, f.numerator + f.denominator, num(big + small), num((big + small) / (f.numerator + f.denominator)), f.denominator, num(big)))


def fw_journey(R, lv):
    f1 = R.choice([F(1, 3), F(2, 5), F(1, 4), F(3, 8), F(2, 7)])
    f2 = R.choice([F(1, 2), F(2, 3), F(1, 3), F(3, 4), F(3, 5)])
    left = (1 - f1) * (1 - f2)
    k = R.randint(2, tier(lv, 6, 12, 25))
    tot = left.denominator * k
    if (tot * left).denominator != 1:
        return None
    rest = tot * left
    q = "A cyclist rode %s of a journey in the morning and %s of the remaining distance in the afternoon. %s km of the journey was left. How long was the whole journey?" % (frh(f1), frh(f2), num(rest))
    return mc(R, q, num(tot) + " km", [num(rest / (1 - f1 - f2)) + " km" if f1 + f2 < 1 and (rest / (1 - f1 - f2)).denominator == 1 else num(tot + k) + " km", num(rest / (1 - f2)) + " km" if (rest / (1 - f2)).denominator == 1 else num(tot - k) + " km", num(rest * 2) + " km" if rest * 2 != tot else num(tot * 2) + " km"],
              "Left after the morning: %s. Left at the end: %s × %s = %s of the journey = %s km. Whole journey = %s ÷ %s = <b>%s km</b>." % (
                  frh(1 - f1), frh(1 - f1), frh(1 - f2), frh(left), num(rest), num(rest), frh(left), num(tot)))


MAKERS["fractions"] = [(2, fw_part), (3, fw_remainder), (3, fw_rest), (2, fw_compare), (2, fw_of_other), (2, fw_journey)]


# ------------------------------------------------------------------ binomial expansions (O-Level Additional Mathematics)
from math import comb


def sn(x):
    return ("−" if x < 0 else "") + num(abs(x))


def mcn(R, q, ans, wrongs, e):
    """mc that allows negative answers"""
    ans = str(ans)
    seen, w = {ans}, []
    for x in wrongs:
        x = str(x)
        if x and x not in seen:
            seen.add(x)
            w.append(x)
        if len(w) == 3:
            break
    if len(w) < 3:
        return None
    c = [ans] + w
    R.shuffle(c)
    return {"q": q, "c": c, "a": c.index(ans), "e": e}


def _lin(a, b, v="x"):
    bb = "" if abs(b) == 1 else num(abs(b))
    return "%s %s %s%s" % (num(a), "−" if b < 0 else "+", bb, v)


def bi_coef(R, lv):
    n = R.randint(3, tier(lv, 5, 7, 9))
    k = R.randint(2, n - 1)
    a = R.randint(1, tier(lv, 2, 3, 4) if n < 8 else 2)
    b = R.choice([1, 2, 3, -1, -2, -3] if n < 8 else [1, 2, -1, -2])
    ans = comb(n, k) * a ** (n - k) * b ** k
    q = "Find the coefficient of x<sup>%d</sup> in the expansion of (%s)<sup>%d</sup>." % (k, _lin(a, b), n)
    w = [comb(n, k) * b ** k, comb(n, k) * a ** (n - k) * b, a ** (n - k) * b ** k, comb(n, k + 1) * a ** (n - k - 1) * b ** (k + 1),
         comb(n, k - 1) * a ** (n - k + 1) * b ** (k - 1), -ans]
    return mcn(R, q, sn(ans), [sn(x) for x in w],
               "The term in x<sup>%d</sup> is <sup>%d</sup>C<sub>%d</sub>(%s)<sup>%d</sup>(%sx)<sup>%d</sup>, so the coefficient is %d × %s × %s = <b>%s</b>."
               % (k, n, k, num(a), n - k, {1: "", -1: "−"}.get(b, sn(b)), k, comb(n, k), sn(a ** (n - k)), sn(b ** k), sn(ans)))


def bi_indep(R, lv):
    if R.random() < 0.5:
        n = R.choice([4, 6, 8])
        c = R.choice([1, 2, 3, -1, -2, -3])
        r = n // 2
        q = "Find the term independent of x in the expansion of (x %s %s/x)<sup>%d</sup>." % ("−" if c < 0 else "+", num(abs(c)), n)
        how = "x<sup>%d − r</sup> × x<sup>−r</sup> = x<sup>0</sup> gives r = %d" % (n, r)
    else:
        n = R.choice([3, 6, 9])
        c = R.choice([1, 2, 3, -1, -2])
        r = 2 * n // 3
        q = "Find the term independent of x in the expansion of (x<sup>2</sup> %s %s/x)<sup>%d</sup>." % ("−" if c < 0 else "+", num(abs(c)), n)
        how = "x<sup>2(%d − r)</sup> × x<sup>−r</sup> = x<sup>0</sup> gives r = %d" % (n, r)
    ans = comb(n, r) * c ** r
    w = [comb(n, r) * abs(c) ** r if c < 0 else comb(n, r), comb(n, r - 1) * c ** (r - 1), comb(n, r + 1) * c ** (r + 1) if r < n else c ** r,
         c ** r, -ans, comb(n, r) * c, comb(n, r) * c ** (r + 1)]
    return mcn(R, q, sn(ans), [sn(x) for x in w], "%s, so the term is <sup>%d</sup>C<sub>%d</sub> × (%s)<sup>%d</sup> = <b>%s</b>." % (how, n, r, sn(c), r, sn(ans)))


def bi_first3(R, lv):
    n = R.randint(4, tier(lv, 6, 8, 10))
    b = R.choice([2, 3, -2, -3, 4])
    t1, t2 = n * b, comb(n, 2) * b * b

    def f(x, y):
        return "1 %s %sx %s %sx<sup>2</sup>" % ("−" if x < 0 else "+", num(abs(x)), "−" if y < 0 else "+", num(abs(y)))
    q = "Find the first three terms in the expansion of (1 %s %dx)<sup>%d</sup> in ascending powers of x." % ("−" if b < 0 else "+", abs(b), n)
    w = [f(t1, comb(n, 2) * b), f(t1, n * b * b), f(b, comb(n, 2) * b * b), f(t1, comb(n, 2) * abs(b) * b)]
    return mcn(R, q, f(t1, t2), w, "1 + <sup>%d</sup>C<sub>1</sub>(%sx) + <sup>%d</sup>C<sub>2</sub>(%sx)<sup>2</sup> = <b>%s</b>. Square the whole term %sx, not just x." % (n, sn(b), n, sn(b), f(t1, t2), sn(b)))


def bi_find_n(R, lv):
    n = R.randint(5, 12)
    k = 2 if lv < 0.5 or n < 6 else R.choice([2, 3])
    v = comb(n, k)
    q = "In the expansion of (1 + x)<sup>n</sup>, the coefficient of x<sup>%d</sup> is %s. Find the value of n." % (k, num(v))
    w = [n - 1, n + 1, v // n if v // n != n else n + 2, 2 * n, v // k]
    return mcn(R, q, str(n), [str(x) for x in w if x > 0], "<sup>n</sup>C<sub>%d</sub> = %s. Try n = %d: <sup>%d</sup>C<sub>%d</sub> = %s, so <b>n = %d</b>." % (k, num(v), n, n, k, num(v), n))


def bi_product(R, lv):
    n = R.randint(4, tier(lv, 6, 8))
    b = R.choice([2, 3, -2, -1])
    p = R.choice([1, 2, 3, -1, -2])
    c1, c2 = n * b, comb(n, 2) * b * b
    ans = c2 + p * c1
    q = "Find the coefficient of x<sup>2</sup> in the expansion of (1 %s %sx)(1 %s %sx)<sup>%d</sup>." % (
        "−" if p < 0 else "+", "" if abs(p) == 1 else num(abs(p)), "−" if b < 0 else "+", "" if abs(b) == 1 else num(abs(b)), n)
    w = [c2, c2 + c1, c2 * p, ans + c1, c2 - p * c1]
    return mcn(R, q, sn(ans), [sn(x) for x in w], "(1 + …)<sup>%d</sup> = 1 %s %sx %s %sx<sup>2</sup> + …. The x<sup>2</sup> terms: 1 × %s + (%s) × (%s) = <b>%s</b>."
               % (n, "−" if c1 < 0 else "+", num(abs(c1)), "+", num(c2), sn(c2), sn(p), sn(c1), sn(ans)))


MAKERS["binomial"] = [(3, bi_coef), (2, bi_indep), (2, bi_first3), (1, bi_find_n), (2, bi_product)]
