# -*- coding: utf-8 -*-
"""Own question makers for India Class 7 (Ganita Prakash Parts 1 and 2): statistical questions, outliers, dot plots, double bar graphs,
perpendicular bisectors, 60 and 90 degree constructions, domino tilings, isosceles triangles, mistakes in equations, sum-and-difference
integers, HCF patterns, quick products, triangle constructions."""
import re
from math import gcd
from in_common import T, QN, num, comma, MINUS
from ws_common import svg_wrap, fig

sn = lambda v: (MINUS + str(-v)) if v < 0 else str(v)
A_ = "Asha Bilal Chitra Dev Farida Gopal Hema Irfan Jaya Kiran Lata Manoj".split()


def noexp(f):
    """2<sup>3</sup> -> 2 × 2 × 2 (powers come in Class 8)"""
    def x(s):
        s = re.sub(r"(\d+)<sup>(\d)</sup>", lambda m: " × ".join([m.group(1)] * int(m.group(2))), s)
        return s.replace(" in index form", "").replace("index form", "primes")
    def g(r):
        it = f(r)
        if not it: return None
        c = [x(z) for z in it["c"]]
        if len(set(c)) < 4: return None
        a = it.get("a", 0); return T(x(it["q"]), c[a], [z for i, z in enumerate(c) if i != a], x(it["e"]))
    g.__name__ = f.__name__; return g


# ---------- data ----------
_S = ["How tall are the students of our class?", "How many hours do the people in our lane sleep?", "How far do our classmates travel to school?", "How many mangoes grow on the trees of this orchard?",
      "What do teenagers in our town spend on snacks in a week?", "How much rain falls on a July day in Kochi?", "How long do the batteries of this brand last?", "How many pages do our teachers read in a day?",
      "How much do newborn babies in this hospital weigh?", "How many visitors come to the museum on Sundays?"]
_N = ["How tall is Mount Everest?", "How many sides has a hexagon?", "On which date is Republic Day?", "How many runs did Asha score in yesterday’s match?", "What is 15% of 200?", "Which state has Jaipur as its capital?",
      "How many days has February in a leap year?", "What is the price printed on this packet?", "Did the bus come at 8 o’clock today?", "How many districts does Goa have today?"]


def statq(r):
    ok = r.random() < .5; q = r.choice(_S if ok else _N)
    y, n = "Yes, the answers vary, so data are needed", "No, it has one fixed answer"
    return T("Is this a statistical question? “%s”" % q, y if ok else n, [n if ok else y, "Yes, because it is about a number" if ok else "Yes, every question is statistical", "No, because nobody can count that"],
             ("From case to case the answer is different: <b>%s</b>." if ok else "You need to look it up or measure only once: <b>%s</b>.") % (y if ok else n))


def outl(r):
    k = r.randrange(4); n = r.choice([4, 5, 6]); m = r.randint(8, 30); d = [m + r.randint(-4, 4) for _ in range(n)]
    L = ", ".join(map(str, d)); s = sum(d)
    if k == 0:
        c = r.randint(2, 9)
        if s % n: return None
        a = s // n
        return QN("The mean of %s is %d. Every number is made %d larger. What is the new mean?" % (L, a, c), a + c, [a, a + c * n, a * c], "Every number grows by %d, so the fair share grows by %d too: <b>%d</b>." % (c, c, a + c))
    if k == 1:
        o = r.choice([m * 4, m * 5, 1]); e = d[:]; e.insert(r.randint(0, n), o); w = [x for x in sorted(set(d))]
        if len(w) < 3: return None
        return T("Which number is an outlier in %s?" % ", ".join(map(str, e)), str(o), [str(x) for x in (w[0], w[-1], w[1])], "The others lie between %d and %d. <b>%d</b> is far away from them." % (min(d), max(d), o))
    if k == 2:
        x = r.randint(3, 40)
        if s % n: return None
        a = s // n; ans = "It goes up" if x > a else "It goes down" if x < a else "It stays the same"
        return T("The mean of %d numbers is %d. One more number, %d, joins them. What happens to the mean?" % (n, a, x), ans, [z for z in ("It goes up", "It goes down", "It stays the same", "It becomes zero") if z != ans],
                 "%d is %s the old mean %d, so <b>%s</b>." % (x, "larger than" if x > a else "smaller than" if x < a else "equal to", a, ans[0].lower() + ans[1:]))
    d = sorted(r.sample(range(m - 6, m + 7), 5)); big = d[-1] + r.choice([50, 80, 100]); e = d[:-1] + [big]; r.shuffle(e)
    return QN("In %s one value is much larger than the rest. What is the median?" % ", ".join(map(str, e)), d[2], [sum(e) // 5, d[3], d[1]],
              "In order: %s. The middle one is <b>%d</b>. The large value %d does not disturb it, but it pulls the mean up." % (", ".join(map(str, d[:-1] + [big])), d[2], big))


def dotplot(r):
    lo = r.randint(20, 40); f = [r.choice([0, 1, 1, 2, 2, 3, 4, 5]) for _ in range(7)]; n = sum(f)
    if n < 9 or n % 2 == 0 or f[0] == 0 or f[-1] == 0: return None
    o = []; W = 300
    for i in range(7):
        x = 30 + i * 40; o.append("<text x='%d' y='138' font-size='13' text-anchor='middle' fill='#333'>%d</text><line x1='%d' y1='115' x2='%d' y2='121' stroke='#333'/>" % (x, lo + i, x, x))
        for j in range(f[i]): o.append("<circle cx='%d' cy='%d' r='7' fill='#2a78b5'/>" % (x, 104 - j * 18))
    o.append("<line x1='12' y1='118' x2='288' y2='118' stroke='#333' stroke-width='2'/>")
    s = fig(svg_wrap(300, 145, "".join(o), "dot plot")); d = [lo + i for i in range(7) for _ in range(f[i])]
    t = "Children closed their eyes and said when they felt that 30 seconds were over. Each dot is one child’s time in seconds. " if lo <= 30 <= lo + 6 else "Each dot stands for one plant and shows its height in centimetres. "
    w = "children" if "Children" in t else "plants"; k = r.randrange(4)
    if k == 0:
        md = d[n // 2]; return QN(s + t + "What is the median?", md, [lo + 3 if md != lo + 3 else lo + 2, lo + f.index(max(f)), max(f), n], "There are %d dots. Count from the left to number %d: <b>%d</b>." % (n, n // 2 + 1, md))
    if k == 1: return QN(s + t + "How many %s are shown?" % w, n, [7, sum(1 for x in f if x), n + 1, n - 1], "Count all dots: %s. Together <b>%d</b>." % (" + ".join(str(x) for x in f if x), n))
    if k == 2:
        i = r.randint(1, 5); v = sum(f[i + 1:]); return QN(s + t + "How many %s have a value greater than %d?" % (w, lo + i), v, [v + f[i], sum(f[:i]), n - v], "Count the dots to the right of %d only: <b>%d</b>." % (lo + i, v))
    v = lo + 6 - lo; g = max(f)
    if f.count(g) > 1: return None
    a = lo + f.index(g); return QN(s + t + "Which value appears most often?", a, [g, lo + 6, lo, d[n // 2]], "The highest pile stands over <b>%d</b>, with %d dots." % (a, g))


_DB = [("Children who came to the library", "Mon Tue Wed Thu Fri".split(), ("Class 6", "Class 7"), 5), ("Average rain in cm", "June July Aug Sept".split(), ("Kochi", "Jaipur"), 10),
       ("Runs in five overs", ["1", "2", "3", "4", "5"], ("Team A", "Team B"), 2), ("Books sold", "Hindi English Tamil Bangla".split(), ("last year", "this year"), 20), ("Energy points", "Mon Tue Wed Thu Fri".split(), ("morning", "afternoon"), 1)]


def dbar(r):
    T_, L, (p, q), u = r.choice(_DB); n = len(L); a = [r.randint(1, 8) for _ in L]; b = [r.randint(1, 8) for _ in L]; w = 250 / n; o = []
    for i in range(0, 9):
        y = 160 - i * 16; o.append("<line x1='36' y1='%d' x2='292' y2='%d' stroke='#ddd'/>" % (y, y))
        if i % 2 == 0: o.append("<text x='32' y='%d' font-size='11' text-anchor='end' fill='#333'>%d</text>" % (y + 4, i * u))
    for i in range(n):
        x = 42 + i * w; bw = w * .36
        for j, (v, c) in enumerate(((a[i], "#2a78b5"), (b[i], "#e08a1e"))): o.append("<rect x='%.0f' y='%d' width='%.0f' height='%d' fill='%s'/>" % (x + j * bw, 160 - v * 16, bw, v * 16, c))
        o.append("<text x='%.0f' y='175' font-size='12' text-anchor='middle' fill='#333'>%s</text>" % (x + bw, L[i]))
    o.append("<rect x='60' y='6' width='11' height='11' fill='#2a78b5'/><text x='76' y='16' font-size='12' fill='#333'>%s</text><rect x='170' y='6' width='11' height='11' fill='#e08a1e'/><text x='186' y='16' font-size='12' fill='#333'>%s</text>" % (p, q))
    s = fig(svg_wrap(300, 180, "".join(o), "double bar graph")); h = "The graph shows: %s. " % (T_[0].lower() + T_[1:]); k = r.randrange(4); i = r.randrange(n)
    nm = ("over " + L[i]) if u == 2 else L[i]
    if k == 0:
        if a[i] == b[i]: return None
        v = abs(a[i] - b[i]) * u; return QN(s + h + "Look at %s. How large is the difference between %s and %s?" % (nm, p, q), v, [abs(a[i] - b[i]) if u > 1 else v + 2, (a[i] + b[i]) * u, a[i] * u], "%d and %d: the difference is <b>%d</b>." % (a[i] * u, b[i] * u, v))
    if k == 1:
        df = [abs(x - y) for x, y in zip(a, b)]; g = max(df)
        if df.count(g) > 1: return None
        j = df.index(g); N = [("over " + z) if u == 2 else z for z in L]; return T(s + h + "Where is the difference between the two bars greatest?", N[j], r.sample([z for z in N if z != N[j]], 3), "Compare the two bars side by side. The largest gap is <b>%s</b>, with %d." % (N[j], g * u))
    if k == 2:
        c, v = (p, sum(a)) if r.random() < .5 else (q, sum(b)); d = a if c == p else b; return QN(s + h + "What is the total for %s?" % c, v * u, [(sum(a) + sum(b)) * u, (sum(a) + sum(b) - v) * u, (v + 1) * u, (v - 1) * u], "Add only the bars of this colour: %s = <b>%d</b>." % (" + ".join(str(x * u) for x in d), v * u))
    v = sum(1 for x, y in zip(a, b) if y > x); return QN(s + h + "How many times is the bar for %s higher than the bar for %s?" % (q, p), v, [n - v, v + 1, v + 2, v - 1 if v else 3], "Go through the pairs one by one: <b>%d</b>." % v)


# ---------- constructions and tilings ----------
def perp(r):
    k = r.randrange(6); a = r.randint(5, 24); P, Q = r.choice(["AB", "PQ", "XY", "CD", "KL"]); h = num(a / 2)
    if k == 0: return T("M is the point where the perpendicular bisector of %s%s meets it. %s%s = %d cm. How long is %sM?" % (P, Q, P, Q, a, P), h + " cm", [num(a) + " cm", num(a * 2) + " cm", num(a / 4 if a % 4 == 0 else a / 2 + 1) + " cm"], "The bisector cuts the segment into two equal parts: %d ÷ 2 = <b>%s cm</b>." % (a, h))
    if k == 1:
        n = r.randint(4, 19); return T("The point S lies on the perpendicular bisector of %s%s, and S%s = %d cm. How long is S%s?" % (P, Q, P, n, Q), "%d cm" % n, ["%d cm" % (2 * n), "%s cm" % num(n / 2), "It cannot be known"], "Every point of the perpendicular bisector is equally far from both ends: <b>%d cm</b>." % n)
    if k == 2:
        ok = a // 2 + r.randint(1, 3); w = sorted({max(1, a // 2 - x) for x in (0, 1, 2, 3)}, reverse=True)
        if len(w) < 3 or a < 8: return None
        return T("%s%s is %d cm long. You want to draw arcs from %s and from %s that cross. Which radius is large enough?" % (P, Q, a, P, Q), "%d cm" % ok, ["%d cm" % x for x in w[:3]], "Half of %d cm is %s cm. The arcs cross in two points only if the radius is larger: <b>%d cm</b>." % (a, h, ok))
    if k == 3: return T("At which angle does the perpendicular bisector of %s%s (%d cm) meet %s%s?" % (P, Q, a, P, Q), "90°", ["180°", "45°", "60°"], "Perpendicular means at a right angle: <b>90°</b>.")
    if k == 4:
        x, y = r.sample(range(3, 15), 2); return T("R%s = %d cm and R%s = %d cm. Does R lie on the perpendicular bisector of %s%s?" % (P, x, Q, y, P, Q), "No, the distances differ", ["Yes, always", "Yes, if %s%s is %d cm" % (P, Q, x + y), "Only if R is the midpoint"], "Points on the perpendicular bisector have the same distance from %s and %s. Here %d ≠ %d: <b>No, the distances differ</b>." % (P, Q, x, y))
    n = r.randint(3, 12); return T("Arcs of radius %d cm from %s and from %s cross at C above the segment %s%s. What do you know for certain?" % (n, P, Q, P, Q), "C%s = C%s" % (P, Q), ["C%s = %s%s" % (P, P, Q), "C is the midpoint of %s%s" % (P, Q), "∠%sC%s = 90°" % (P, Q)], "Both distances are %d cm, the radius of the arcs: <b>C%s = C%s</b>." % (n, P, Q))


_AN = [(30, "half of 60°"), (45, "half of 90°"), (120, "two angles of 60° side by side"), (150, "90° and 60° side by side"), (75, "60° and a quarter of 60°"), (15, "a quarter of 60°"), (135, "90° and half of 90°"), (105, "60° and half of 90°"), (22.5, "a quarter of 90°"), (90, "60° and half of 60°")]


def angc(r):
    k = r.randrange(5)
    if k == 0:
        a, t = r.choice(_AN); w = r.sample([x for x, _ in _AN if x != a], 3); return T("With ruler and compass you have made %s. How large is the whole angle?" % t, num(a) + "°", [num(x) + "°" for x in w], "%s: <b>%s°</b>." % (t[0].upper() + t[1:], num(a)))
    if k == 1:
        a, t = r.choice(_AN); w = r.sample([y for x, y in _AN if x != a], 3); return T("How can you construct an angle of %s° with ruler and compass only?" % num(a), t[0].upper() + t[1:], [x[0].upper() + x[1:] for x in w], "<b>%s</b> gives %s°." % (t[0].upper() + t[1:], num(a)))
    if k == 2:
        a = r.randint(20, 88) * 2; return T("The ray BX bisects ∠ABC = %d°. How large is ∠ABX?" % a, "%d°" % (a // 2), ["%d°" % a, "%d°" % (180 - a) if a not in (90, 120) else "%d°" % (a // 2 + 10), "%d°" % (a // 2 + 5)], "Bisect means to cut into two equal parts: %d° ÷ 2 = <b>%d°</b>." % (a, a // 2))
    if k == 3:
        a = r.randint(10, 75); return T("The bisector of an angle makes %d° with each arm. How large is the whole angle?" % a, "%d°" % (2 * a), ["%d°" % a, "%s°" % num(a / 2), "%d°" % (180 - a)], "Two equal halves: 2 × %d° = <b>%d°</b>." % (a, 2 * a))
    n = r.randint(3, 9); return T(*r.choice([
        ("On a ray OA an arc of radius %d cm round O meets it at P. An arc of the same radius round P meets the first arc at Q. How large is ∠POQ?" % n, "60°", ["45°", "90°", "30°"], "OP, OQ and PQ are all %d cm long, so the triangle is equilateral: <b>60°</b>." % n),
        ("To copy an angle with a compass, you copy a triangle with sides %d cm, %d cm and %d cm. Which condition makes sure that the angles are equal?" % (n, n, max(1, n - r.randint(1, 2))), "SSS", ["AAA", "RHS", "SSA"], "All three sides are copied, so the triangles are congruent by <b>SSS</b>."),
        ("You step off the radius of a circle, %d cm, round the circle. How many steps bring you back to the start?" % n, "6", ["4", "5", "8"], "Each step belongs to an angle of 60° at the centre, and 360° ÷ 60° = <b>6</b>. This gives a regular hexagon.")]))


def domino(r):
    k = r.randrange(5); m, n = r.randint(3, 9), r.randint(3, 11)
    if m > n: m, n = n, m
    c = m * n; g = "a grid of %d × %d squares" % (m, n); y, z = "Yes", "No"
    if k == 0:
        ok = c % 2 == 0; e = "One side is even, so whole rows or columns can be filled" if ok else "%d squares are an odd number, but the tiles always cover an even number" % c
        return T("Can %s be covered with 2 × 1 tiles without gaps or overlaps?" % g, y if ok else z, [z if ok else y, "Only if the tiles are cut", "Only if they overlap"], "%s: <b>%s</b>." % (e, y if ok else z))
    if k == 1:
        if c % 2: return None
        return QN("%s is covered with 2 × 1 tiles. How many tiles are needed?" % (g[0].upper() + g[1:]), c // 2, [c, 2 * (m + n), m + n], "%d squares, 2 for each tile: %d ÷ 2 = <b>%d</b>." % (c, c, c // 2))
    if k == 2:
        x = c // 2 + c % 2; b = c // 2; d = r.choice([(x - 1, b), (x - 2, b), (x - 1, b - 1), (x, b - 2)]); ok = d[0] == d[1]
        if ok: return None
        return T("%s is coloured like a chessboard. Some squares are cut out, and %d black and %d white squares are left. Can 2 × 1 tiles cover the rest?" % (g[0].upper() + g[1:], d[0], d[1]), "No, each tile covers one of each colour", ["Yes, if you start in a corner", "Yes, because there are enough squares", "No, chessboards cannot be tiled"],
                 "Every tile lies on one black and one white square. %d and %d are not equal: <b>No, each tile covers one of each colour</b>." % d)
    if k == 3:
        t = r.choice([3, 4, 5]); 
        if c % t: return None
        return QN("%s is to be covered with tiles of %d × 1 squares. How many tiles would that take?" % (g[0].upper() + g[1:], t), c // t, [c, c // 2, c * t], "%d ÷ %d = <b>%d</b>." % (c, t, c // t))
    if c % 2 == 0: return None
    return T("From %s one corner square is cut off. How many squares are left, and could 2 × 1 tiles cover them?" % g, "%d squares, yes" % (c - 1), ["%d squares, no" % (c - 1), "%d squares, no" % c, "%d squares, yes" % (c + 1)], "%d − 1 = %d is even. The corner has the colour that appears once more often, so both colours are now equal: <b>%d squares, yes</b>." % (c, c - 1, c - 1))


# ---------- triangles ----------
def iso(r):
    A, B, C = r.choice([("A", "B", "C"), ("P", "Q", "R"), ("X", "Y", "Z"), ("K", "L", "M")]); k = r.randrange(5); t = "△%s%s%s" % (A, B, C)
    b = r.randint(20, 85)
    if k == 0: return QN("In %s, %s%s = %s%s and ∠%s = %d°. How large is ∠%s?" % (t, A, B, A, C, B, b, C), b, [180 - 2 * b, 180 - b, 90 - b if b != 45 else 60], "The angles opposite equal sides are equal: <b>%d°</b>." % b, unit="°")
    if k == 1: return QN("In %s, %s%s = %s%s and ∠%s = %d°. How large is ∠%s?" % (t, A, B, A, C, B, b, A), 180 - 2 * b, [b, 180 - b, 2 * b], "∠%s = ∠%s = %d°, so ∠%s = 180° − %d° = <b>%d°</b>." % (B, C, b, A, 2 * b, 180 - 2 * b), unit="°")
    if k == 2:
        n = r.randint(4, 19); return QN("In %s, ∠%s = ∠%s = %d° and %s%s = %d cm. How long is %s%s?" % (t, B, C, b, A, B, n, A, C), n, [2 * n, n + 2, b], "Sides opposite equal angles are equal: <b>%d cm</b>." % n, unit=" cm")
    if k == 3: return T("In %s, %s%s = %s%s. D is the midpoint of %s%s. Which condition proves △%s%sD ≅ △%s%sD at once?" % (t, A, B, A, C, B, C, A, B, A, C), "SSS", ["AAA", "SSA", "None of them"], "%s%s = %s%s, %sD = %sD, and %sD belongs to both triangles: <b>SSS</b>." % (A, B, A, C, B, C, A))
    p = r.randint(3, 20); return T("In %s all three angles are 60° and %s%s = %d cm. What is its perimeter?" % (t, A, B, p), "%d cm" % (3 * p), ["%d cm" % p, "%d cm" % (2 * p), "%d cm" % (p + 60)], "Equal angles mean equal sides, so all sides are %d cm: 3 × %d = <b>%d cm</b>." % (p, p, 3 * p))


def cons(r):
    k = r.randrange(6); a, b, c = r.sample(range(3, 13), 3)
    if k == 0:
        if a + b <= c or a + c <= b or b + c <= a: return None
        return T("You construct △ABC with AB = %d cm, BC = %d cm and CA = %d cm, and draw AB first. Which arcs find C?" % (a, b, c), "%d cm round A and %d cm round B" % (c, b), ["%d cm round A and %d cm round B" % (b, c), "%d cm round A and %d cm round B" % (a, a), "%d cm round A and %d cm round B" % (c, a)],
                 "C is %d cm from A and %d cm from B: <b>%d cm round A and %d cm round B</b>." % (c, b, c, b))
    if k == 1:
        x, y = r.randint(40, 130), r.randint(30, 120); ok = x + y < 180
        if x + y == 180 and r.random() < .5: return None
        return T("Can you draw a triangle with two angles of %d° and %d°?" % (x, y), "Yes" if ok else "No", ["No" if ok else "Yes", "Only with a long base", "Only with a short base"], "%d° + %d° = %d°. %s: <b>%s</b>." % (x, y, x + y, "There is something left for the third angle" if ok else "Nothing is left for the third angle", "Yes" if ok else "No"))
    if k == 2:
        lo, hi = sorted((a, b)); return T("Two circles have the radii %d cm and %d cm. Their centres are %d cm apart. How do they lie?" % (a, b, a + b + r.randint(1, 4)), "They do not meet", ["They meet in two points", "They touch in one point", "One lies inside the other"], "%d + %d = %d is less than the distance of the centres: <b>They do not meet</b>, so there is no triangle." % (a, b, a + b))
    if k == 3: return T("The altitude from A to BC in a triangle with BC = %d cm meets BC at" % a, "90°", ["45°", "60°", "180°"], "An altitude is a perpendicular from a vertex to the opposite side: <b>90°</b>.")
    if k == 4:
        x = r.randint(91, 150); y = r.randint(5, 175 - x); return T("A triangle has the angles %d°, %d° and %d°. Where does the altitude from the vertex with %d° to the opposite side meet the line of this side?" % (x, y, 180 - x - y, y), "Outside the triangle", ["At the middle of the side", "Inside the side", "At the vertex with %d°" % (180 - x - y)], "The triangle has an obtuse angle of %d° at one end of that side, so the altitude falls <b>outside the triangle</b>." % x)
    x = r.randint(15, 80); return T("In a right-angled triangle one angle is %d°. How large is the third angle?" % x, "%d°" % (90 - x), ["%d°" % (180 - x), "%d°" % (90 + x), "90°"], "The other two angles make 90° together: 90° − %d° = <b>%d°</b>." % (x, 90 - x)) if x != 45 else None


# ---------- numbers ----------
def mend(r):
    a, x, b = r.randint(2, 9), r.randint(3, 12), r.randint(2, 20); c = a * x + b; k = r.randrange(3)
    L0 = "%dx + %d = %d" % (a, b, c)
    if k == 0: q = "Step 1: %dx = %d + %d. Step 2: x = %d ÷ %d." % (a, c, b, c + b, a); ans = "Step 1: subtract %d instead" % b; w = ["Step 2: multiply by %d instead" % a, "Step 1: divide by %d instead" % b, "There is no mistake"]
    elif k == 1: q = "Step 1: %dx = %d. Step 2: x = %d − %d." % (a, c - b, c - b, a); ans = "Step 2: divide by %d instead" % a; w = ["Step 1: add %d instead" % b, "Step 2: multiply by %d instead" % a, "There is no mistake"]
    else: q = "Step 1: %dx = %d. Step 2: x = %d ÷ %d." % (a, c - b, c - b, a); ans = "There is no mistake"; w = ["Step 1: add %d instead" % b, "Step 2: multiply by %d instead" % a, "Step 2: subtract %d instead" % a]
    p = r.choice(A_); return T("%s solves %s. %s Where is the first mistake?" % (p, L0, q), ans, w, "Right: %dx = %d − %d = %d, then x = %d ÷ %d = %d. So: <b>%s</b>." % (a, c, b, c - b, c - b, a, x, ans))


def both(r):
    a, c = r.sample(range(2, 10), 2); x = r.randint(2, 12); b = r.randint(1, 20)
    if a < c: a, c = c, a
    d = a * x + b - c * x; 
    return QN("Solve %dx + %d = %dx + %d." % (a, b, c, d), x, [(d + b) // (a - c) if (d + b) % (a - c) == 0 else x + 3, (d - b) // (a + c) if (d - b) % (a + c) == 0 and (d - b) // (a + c) != x else x + 1, d - b], "Take %dx from both sides: %dx + %d = %d. So %dx = %d and <b>x = %d</b>." % (c, a - c, b, d, a - c, d - b, x)) if a - c > 1 else None


def sticks(r):
    m, k = r.choice([(3, 1), (2, 1), (5, 1), (4, 2), (3, 2)]); n = r.randint(8, 40); t = m * n + k
    return QN("Position n of a matchstick pattern needs %dn + %d matchsticks. Which position needs %d matchsticks?" % (m, k, t), n, [m * t + k, n + 1, t - m - k], "%dn + %d = %d, so %dn = %d and <b>n = %d</b>." % (m, k, t, m, t - k, n))


def rakesh(r):
    a, b = r.randint(-15, 15), r.randint(-15, 15); s, d = a + b, a - b
    if a == b or a * b == 0: return None
    f = lambda x, y: "%s and %s" % (sn(x), sn(y)); w = [f(*z) for z in ((-a, -b), (b, a), (a + 1, b - 1), (s, d), (a, -b))]; w = [z for z in dict.fromkeys(w) if z != f(a, b)]
    return T("Rakesh thinks of two integers. Their sum is %s, and the first minus the second is %s. Which are they?" % (sn(s), sn(d)), f(a, b), w[:3], "Add sum and difference: twice the first number is %s. So the first is %s, and the second is %s − (%s) = %s: <b>%s</b>." % (sn(s + d), sn(a), sn(s), sn(a), sn(b), f(a, b)))


def missp(r):
    a, b = r.choice([-1, 1]) * r.randint(2, 12), r.choice([-1, 1]) * r.randint(2, 12); p = a * b
    if a > 0 and b > 0: return None
    return QN("Which integer is missing? ___ × (%s) = %s" % (sn(b), sn(p)) if b < 0 else "Which integer is missing? ___ × %d = %s" % (b, sn(p)), a, [-a, p - b, a + 1], "%s ÷ (%s) = <b>%s</b>." % (sn(p), sn(b), sn(a)))


def common(r):
    k = r.randrange(4); n = r.randint(8, 60)
    if k == 0: return QN("What is the HCF of the neighbours %d and %d?" % (n, n + 1), 1, [n, 2, n * (n + 1)], "A number that divides both also divides their difference, which is 1. The HCF is <b>1</b>.")
    if k == 1:
        m = r.randint(3, 9); return QN("%d is a multiple of %d. What is the HCF of %d and %d?" % (n * m, n, n, n * m), n, [n * m, 1, m], "%d divides itself and %d, and no factor of %d is larger: <b>%d</b>." % (n, n * m, n, n))
    if k == 2:
        m = r.randint(3, 9); return QN("What is the LCM of %d and %d?" % (n, n * m), n * m, [n, n * n * m, m], "%d is already a multiple of %d: <b>%d</b>." % (n * m, n, n * m))
    a, b = r.sample(range(4, 26), 2)
    if gcd(a, b) > 1: return None
    return QN("%d and %d are co-prime. What is their LCM?" % (a, b), a * b, [1, a + b, a * b // 2], "They share no prime factor, so all factors are needed: %d × %d = <b>%d</b>." % (a, b, a * b))


def quick(r):
    k = r.randrange(5)
    if k == 0:
        t = r.choice([5, 25, 125, 50]); f, d = {5: (10, 2), 25: (100, 4), 125: (1000, 8), 50: (100, 2)}[t]; n = r.randint(12, 240) * d
        return QN("Work out %s × %d in a clever way." % (comma(n), t), n * t, [n * t * 10, n * t // 10, n * f], "%d = %s ÷ %d. So take %s ÷ %d = %s, and then × %s: <b>%s</b>." % (t, comma(f), d, comma(n), d, comma(n // d), comma(f), comma(n * t)))
    if k == 1:
        b, nm = r.choice([(1000, "+1,000"), (10000, "+10,000"), (100, "+100"), (100000, "+1,00,000")]); n = r.randint(12, 99); return QN("A calculator shows 0. Only the button %s works. How often must you press it to reach %s?" % (nm, comma(n * b)), n, [n * 10, n * 100, n + 1], "%s ÷ %s = <b>%d</b>." % (comma(n * b), nm[1:], n))
    if k == 2:
        a, b = r.choice([(1, 1), (2, 1), (2, 2), (3, 2), (3, 1), (3, 3)]); lo = a + b - 1; w = sorted({"%d or %d digits" % (lo + i, lo + i + 1) for i in (-1, 1, 2, 3) if lo + i > 0}); 
        return T("A %d-digit number is multiplied by a %d-digit number. How many digits can the product have?" % (a, b), "%d or %d digits" % (lo, lo + 1), w[:3], "Smallest: %s × %s. Largest: %s × %s. So <b>%d or %d digits</b>." % (comma(10 ** (a - 1)), comma(10 ** (b - 1)), comma(10 ** a - 1), comma(10 ** b - 1), lo, lo + 1))
    if k == 3:
        v = r.choice([2, 3, 4, 5, 6, 8]); return QN("Someone tastes %d new varieties of rice every day. After about how many years are 1,00,000 varieties reached? (Take 365 days.)" % v, round(100000 / v / 365), [round(100000 / 365) if v > 1 else 27, round(100000 / v / 36.5), round(100000 / v / 30)], "In a year %d × 365 = %s. 1,00,000 ÷ %s is about <b>%d</b>." % (v, comma(v * 365), comma(v * 365), round(100000 / v / 365)))
    s = r.randint(6, 12) * 1000; return QN("You walk %s steps a day. After how many full days have you passed 1 lakh steps?" % comma(s), -(-100000 // s), [-(-1000000 // s), -(-10000 // s), -(-100000 // s) + 3], "1,00,000 ÷ %s is about %s, so on day <b>%d</b>." % (comma(s), num(round(100000 / s, 1)), -(-100000 // s)))
