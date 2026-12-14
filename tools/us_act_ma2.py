# -*- coding: utf-8 -*-
"""ACT Math (2): plane geometry, coordinate geometry, trigonometry, statistics and probability, counting, ratios and rates."""
from fractions import Fraction as F
from math import comb, perm, factorial, isqrt
from sci_common import lesson
from us_sat_h import N, E, QN, X, Y, v, fr, mcq, pick, nz, TIER, MI, P, lin, com, D, money, R2
import us_sat_geo as GE
import us_sat_ps as PS
from us_sat_geo import rt

GEO, STAT, IES = "Geometry", "Statistics and Probability", "Integrating Essential Skills"
DEG = "°"


def ordn(n):
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


# ============================================================ 9. plane geometry
def poly_ang(R, lv):
    k = pick(R, TIER(lv, ("sum", "each"), ("sum", "each", "ext", "find"), ("each", "ext", "find", "sides"), ("sides", "find", "ext")))
    names = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon", 9: "nonagon", 10: "decagon", 12: "dodecagon"}
    n = R.choice((5, 6, 8, 9, 10, 12, 15, 18, 20))
    nm = names.get(n, "%d-sided polygon" % n)
    if k == "sum":
        return QN("What is the sum of the interior angles of a %s?" % nm, 180 * (n - 2), [180 * n, 360, 180 * (n - 1)], "Sum = 180(%s − 2) = 180 × %d = <b>%s%s</b>." % (v("n"), n - 2, com(180 * (n - 2)), DEG), unit=DEG)
    if k == "each":
        return QN("What is the measure of each interior angle of a regular %s?" % nm, F(180 * (n - 2), n), [F(360, n), 180 * (n - 2), F(180, n)], "Each angle = 180(%d − 2) ÷ %d = <b>%s%s</b>." % (n, n, N(F(180 * (n - 2), n)), DEG), f=lambda x: N(x, True), unit=DEG)
    if k == "ext":
        return QN("What is the measure of each exterior angle of a regular %s?" % nm, F(360, n), [F(180 * (n - 2), n), F(180, n), 360], "The exterior angles add to 360%s: 360 ÷ %d = <b>%s%s</b>." % (DEG, n, N(F(360, n), True), DEG), f=lambda x: N(x, True), unit=DEG)
    if k == "sides":
        n = R.choice((5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36))
        e = 360 // n
        return QN("Each interior angle of a regular polygon measures %s%s. How many sides does it have?" % (N(180 - e), DEG), n, [n + 2, n - 2, 360 // (180 - e) if (180 - e) and 360 % (180 - e) == 0 else n + 1], "Each exterior angle is 180 − %s = %d%s, and 360 ÷ %d = <b>%d</b> sides." % (N(180 - e), e, DEG, e, n))
    m = 4 if R.random() < 0.5 else 5
    angs = sorted(R.sample(range(60, 150), m - 1))
    rest = 180 * (m - 2) - sum(angs)
    if rest <= 20 or rest >= 180:
        return None
    nm = names[m]
    return QN("Three%s angles of a %s measure %s. What is the measure of the remaining angle?" % ("" if m == 4 else " of the", nm if m == 4 else "pentagon", ", ".join("%d%s" % (a, DEG) for a in angs[:-1]) + (" and %d%s" % (angs[-1], DEG))) if m == 4 else
              "Four angles of a pentagon measure %s. What is the measure of the fifth angle?" % (", ".join("%d%s" % (a, DEG) for a in angs[:-1]) + " and %d%s" % (angs[-1], DEG)),
              rest, [360 - sum(angs) if m == 5 else 180 * 3 - sum(angs), 180 - rest, rest + 10], "The angles of a %s add to %d%s: %d − %d = <b>%d%s</b>." % (nm, 180 * (m - 2), DEG, 180 * (m - 2), sum(angs), rest, DEG), unit=DEG)


def plane(G):
    sets = G.sets([(2, GE.angles), (2, GE.area_vol), (1, poly_ang), (1, GE.circ)])
    body = lesson(
        "<p>Angles on a line add to 180%s, around a point to 360%s and in a triangle to 180%s. Parallel lines cut by a transversal make equal corresponding and alternate angles.</p>"
        "<p>The interior angles of an %s-sided polygon add to 180(%s − 2)%s; the exterior angles always add to 360%s.</p>"
        "<p>Area: rectangle %s%s, triangle ½%s%s, trapezoid ½(%s<sub>1</sub> + %s<sub>2</sub>)%s, circle %s%s². Volume: prism %s%s%s, cylinder %s%s²%s. "
        "The ACT does <b>not</b> give a formula sheet, so learn these.</p>" % (
            DEG, DEG, DEG, v("n"), v("n"), DEG, DEG, v("l"), v("w"), v("b"), v("h"), v("b"), v("b"), v("h"), "π", v("r"), v("l"), v("w"), v("h"), "π", v("r"), v("h")),
        [("Each interior angle of a regular hexagon", ["180 × 4 ÷ 6"], "120%s" % DEG), ("Area of a trapezoid with bases 6 and 10, height 4", ["½(6 + 10)(4)"], "32")],
        ["Using 180n instead of 180(n − 2) for the angle sum.",
         "Using the diameter instead of the radius in πr².",
         "Forgetting the ½ in the triangle and trapezoid formulas."])
    return dict(short="Plane Geometry", title="ACT Math: Angles, Polygons, Area and Volume",
                meta="ACT Math practice: 1000 questions on angles, parallel lines, polygons, circles, area and volume, with every answer explained.",
                kb="Learn the formulas: no reference sheet on the ACT", ks="Angle sums, polygon angles 180(n − 2), and the area and volume formulas for triangles, trapezoids, circles, prisms and cylinders.",
                std="Solve problems with angles, polygons, circles, area, surface area and volume",
                body=body, sets=sets,
                faq=[("Does the ACT give formulas?", "No. You must know the area and volume formulas yourself."),
                     ("How do I find one interior angle of a regular polygon?", "Find the sum 180(n − 2) and divide by n, or subtract each exterior angle 360/n from 180."),
                     ("What about π?", "Answers are often left in terms of π, such as 36π.")])


# ============================================================ 10. coordinate geometry
def coord(R, lv):
    k = pick(R, TIER(lv, ("mid", "dist", "slope"), ("dist", "mid", "perp", "par"), ("perp", "circle", "end", "dist"), ("circle", "circ2", "end", "perp")))
    x1, y1 = nz(R, -9, 9), nz(R, -9, 9)
    if k == "dist":
        a, b, c = pick(R, [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20)])
        if R.random() < 0.5:
            a, b = b, a
        x2, y2 = x1 + a * R.choice((1, -1)), y1 + b * R.choice((1, -1))
        return QN("What is the distance between (%s, %s) and (%s, %s)?" % (N(x1), N(y1), N(x2), N(y2)), c, [a + b, c * c, abs(x2 - x1 + y2 - y1) if abs(x2 - x1 + y2 - y1) != c else c + 2],
                  "√((%s − %s)² + (%s − %s)²) = √(%d + %d) = <b>%d</b>." % (N(x2), P(x1), N(y2), P(y1), a * a, b * b, c))
    x2, y2 = nz(R, -9, 9), nz(R, -9, 9)
    if k == "mid":
        if (x1 + x2) % 2 or (y1 + y2) % 2:
            return None
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        return mcq("What is the midpoint of the segment with endpoints (%s, %s) and (%s, %s)?" % (N(x1), N(y1), N(x2), N(y2)), "(%s, %s)" % (N(mx), N(my)),
                   ["(%s, %s)" % (N(x1 + x2), N(y1 + y2)), "(%s, %s)" % (N(F(x2 - x1, 2)), N(F(y2 - y1, 2))), "(%s, %s)" % (N(my), N(mx)) if mx != my else "(%s, %s)" % (N(mx + 1), N(my))],
                   "Average the coordinates: ((%s + %s)/2, (%s + %s)/2) = <b>(%s, %s)</b>." % (N(x1), P(x2), N(y1), P(y2), N(mx), N(my)))
    if k == "end":
        mx, my = nz(R, -8, 8), nz(R, -8, 8)
        ex, ey = 2 * mx - x1, 2 * my - y1
        return mcq("The midpoint of a segment is (%s, %s), and one endpoint is (%s, %s). What is the other endpoint?" % (N(mx), N(my), N(x1), N(y1)), "(%s, %s)" % (N(ex), N(ey)),
                   ["(%s, %s)" % (N(F(mx + x1, 2)), N(F(my + y1, 2))), "(%s, %s)" % (N(mx - x1), N(my - y1)), "(%s, %s)" % (N(2 * mx + x1), N(2 * my + y1))],
                   "The midpoint is halfway, so go the same distance again: (2 · %s − %s, 2 · %s − %s) = <b>(%s, %s)</b>." % (N(mx), P(x1), N(my), P(y1), N(ex), N(ey)))
    if k == "slope":
        if x1 == x2:
            return None
        m = F(y2 - y1, x2 - x1)
        return QN("What is the slope of the line through (%s, %s) and (%s, %s)?" % (N(x1), N(y1), N(x2), N(y2)), m, [1 / m if m else None, -m, F(x2 - x1, y2 - y1) * -1 if y2 != y1 else None],
                  "(%s − %s) ÷ (%s − %s) = <b>%s</b>." % (N(y2), P(y1), N(x2), P(x1), N(m)))
    if k in ("perp", "par"):
        m = F(nz(R, -6, 6), R.choice((1, 1, 2, 3)))
        b = nz(R, -9, 9)
        line = "%s = %s" % (Y, E((m, X), (b, "")))
        if k == "par":
            return QN("What is the slope of a line parallel to %s?" % line, m, [-m, -1 / m, 1 / m if abs(m) != 1 else b], "Parallel lines have the same slope: <b>%s</b>." % N(m))
        return QN("What is the slope of a line perpendicular to %s?" % line, -1 / m, [m, 1 / m, -m], "Perpendicular slopes are negative reciprocals: %s1 ÷ %s = <b>%s</b>." % (MI, P(m), N(-1 / m)))
    h, kk, r = nz(R, -8, 8), nz(R, -8, 8), R.randint(2, 9)
    eq = "(%s)² + (%s)² = %d" % (lin(h), lin(kk, Y), r * r)
    if k == "circle":
        if R.random() < 0.5:
            return mcq("What is the center of the circle %s?" % eq, "(%s, %s)" % (N(h), N(kk)), ["(%s, %s)" % (N(-h), N(-kk)), "(%s, %s)" % (N(-h), N(kk)), "(%s, %s)" % (N(h), N(-kk))],
                       "In (%s − %s)² + (%s − %s)² = %s², the center is (%s, %s): <b>(%s, %s)</b>." % (X, v("h"), Y, v("k"), v("r"), v("h"), v("k"), N(h), N(kk)))
        return QN("What is the radius of the circle %s?" % eq, r, [r * r, 2 * r, r + 1], "The right side is %s² = %d, so %s = <b>%d</b>." % (v("r"), r * r, v("r"), r))
    c = h * h + kk * kk - r * r
    gen = "%s² + %s² %s %s" % (X, Y, "" if True else "", "")
    terms = E((-2 * h, X), (-2 * kk, Y), (c, ""))
    q = "The equation %s² + %s² %s = 0 describes a circle. What is its radius?" % (X, Y, (" " + terms) if terms.startswith(MI) else "+ " + terms)
    return QN(q, r, [r * r, abs(c), h * h + kk * kk], "Complete the squares: (%s)² + (%s)² = %d, so the radius is √%d = <b>%d</b>." % (lin(h), lin(kk, Y), r * r, r * r, r))


def coordinate(G):
    sets = G.sets([(3, coord), (1, GE.circ)])
    body = lesson(
        "<p>Distance: √((%s<sub>2</sub> − %s<sub>1</sub>)² + (%s<sub>2</sub> − %s<sub>1</sub>)²). Midpoint: the averages of the coordinates.</p>"
        "<p>Slope = rise ÷ run. Parallel lines have equal slopes; perpendicular slopes are negative reciprocals (2 and %s½).</p>"
        "<p>A circle with center (%s, %s) and radius %s: (%s − %s)² + (%s − %s)² = %s². If the equation is expanded, complete the square in %s and in %s.</p>" % (
            X, X, Y, Y, MI, v("h"), v("k"), v("r"), X, v("h"), Y, v("k"), v("r"), X, Y),
        [("Distance from (1, 2) to (7, 10)", ["√(36 + 64)"], "10"), ("Center of (%s + 3)² + (%s − 5)² = 16" % (X, Y), ["%s = %s3, %s = 5" % (v("h"), MI, v("k"))], "(%s3, 5)" % MI)],
        ["Adding the coordinates for the midpoint but forgetting to divide by 2.",
         "Taking only the reciprocal (not the negative) for a perpendicular slope.",
         "Reading the center of (x + 3)² as +3 instead of −3."])
    return dict(short="Coordinate Geometry", title="ACT Math: Coordinate Geometry",
                meta="ACT Math practice: 1000 questions on distance, midpoints, slopes, parallel and perpendicular lines and equations of circles, with explanations.",
                kb="Midpoint averages, distance is Pythagoras", ks="Use the distance and midpoint formulas, negative reciprocal slopes for perpendicular lines and (x − h)² + (y − k)² = r² for circles.",
                std="Use coordinates to find distances, midpoints and slopes, and work with equations of lines and circles",
                body=body, sets=sets,
                faq=[("Is the distance formula the Pythagorean theorem?", "Yes: the horizontal and vertical changes are the legs of a right triangle."),
                     ("What if the circle equation is not in standard form?", "Group the x terms and the y terms and complete the square for each."),
                     ("Are vertical lines perpendicular to horizontal lines?", "Yes, even though a vertical line has no defined slope.")])


# ============================================================ 11. trigonometry
UC = {0: ("0", "1", "0"), 30: ("½", "√3/2", "√3/3"), 45: ("√2/2", "√2/2", "1"), 60: ("√3/2", "½", "√3"), 90: ("1", "0", "undefined"),
      120: ("√3/2", MI + "½", MI + "√3"), 135: ("√2/2", MI + "√2/2", MI + "1"), 150: ("½", MI + "√3/2", MI + "√3/3"), 180: ("0", MI + "1", "0"),
      210: (MI + "½", MI + "√3/2", "√3/3"), 225: (MI + "√2/2", MI + "√2/2", "1"), 240: (MI + "√3/2", MI + "½", "√3"), 270: (MI + "1", "0", "undefined"),
      300: (MI + "√3/2", "½", MI + "√3"), 315: (MI + "√2/2", "√2/2", MI + "1"), 330: (MI + "½", "√3/2", MI + "√3/3")}
RAD = {0: "0", 30: "π/6", 45: "π/4", 60: "π/3", 90: "π/2", 120: "2π/3", 135: "3π/4", 150: "5π/6", 180: "π", 210: "7π/6", 225: "5π/4", 240: "4π/3",
       270: "3π/2", 300: "5π/3", 315: "7π/4", 330: "11π/6"}
VALS = ["0", "½", "√2/2", "√3/2", "1", MI + "½", MI + "√2/2", MI + "√3/2", MI + "1"]


def trig2(R, lv):
    k = pick(R, TIER(lv, ("uc", "rad"), ("uc", "rad", "quad", "amp"), ("uc", "amp", "per", "law", "ident"), ("law", "per", "ident", "cos", "uc")))
    if k == "uc":
        a = R.choice(list(UC))
        fn = R.randint(0, 2 if lv > 0.3 else 1)
        name = ["sin", "cos", "tan"][fn]
        ans = UC[a][fn]
        if ans == "undefined":
            return None
        unit = "%d%s" % (a, DEG) if R.random() < 0.5 else RAD[a]
        pool = [x for x in (VALS + ["√3", MI + "√3", "√3/3"] if fn == 2 else VALS) if x != ans]
        other = UC[a][1 - fn] if fn < 2 else UC[a][0]
        w = [other] if other != ans else []
        neg = ans[1:] if ans.startswith(MI) else MI + ans
        if neg != "0" and neg != MI + "0":
            w.append(neg)
        w += R.sample(pool, 3)
        return mcq("What is the value of %s %s?" % (name, unit), ans, w, "On the unit circle, %s %s = <b>%s</b>." % (name, unit, ans))
    if k == "rad":
        a = R.choice([x for x in RAD if x])
        if R.random() < 0.5:
            return mcq("What is %d%s in radians?" % (a, DEG), RAD[a], [RAD[b] for b in R.sample([x for x in RAD if x != a], 3)], "Multiply by π/180: %d × π/180 = <b>%s</b>." % (a, RAD[a]))
        return mcq("What is %s radians in degrees?" % RAD[a], "%d%s" % (a, DEG), ["%d%s" % (b, DEG) for b in R.sample([x for x in RAD if x != a], 3)], "Multiply by 180/π: <b>%d%s</b>." % (a, DEG))
    if k == "quad":
        q_ = R.randint(1, 4)
        names = ["I", "II", "III", "IV"]
        a = R.choice([x for x in range(5, 360, 5) if (x - 1) // 90 + 1 == q_ and x % 90])
        signs = {1: ("positive", "positive"), 2: ("positive", "negative"), 3: ("negative", "negative"), 4: ("negative", "positive")}[q_]
        s, c = signs
        return mcq("An angle of %d%s is in which quadrant, and what are the signs of its sine and cosine?" % (a, DEG), "Quadrant %s: sine %s, cosine %s" % (names[q_ - 1], s, c),
                   ["Quadrant %s: sine %s, cosine %s" % (names[i], signs2[0], signs2[1]) for i, signs2 in enumerate([("positive", "positive"), ("positive", "negative"), ("negative", "negative"), ("negative", "positive")]) if i != q_ - 1],
                   "%d%s is between %d%s and %d%s, so it is in Quadrant %s, where sine is %s and cosine is %s." % (a, DEG, 90 * (q_ - 1), DEG, 90 * q_, DEG, names[q_ - 1], s, c))
    if k in ("amp", "per"):
        a = nz(R, -6, 6)
        b = R.choice((2, 3, 4, F(1, 2), 6))
        fn = R.choice(("sin", "cos"))
        ex = "%s = %s %s(%s%s)" % (Y, N(a) if abs(a) != 1 else ("" if a == 1 else MI), fn, N(b) if b != 1 else "", X)
        if k == "amp":
            return QN("What is the amplitude of the graph of %s?" % ex, abs(a), [a if a < 0 else 2 * a, b if b != abs(a) else abs(a) + 1, 2 * abs(a)], "The amplitude is |%s| = <b>%d</b>." % (v("a"), abs(a)))
        per = 2 / F(b)
        f = lambda x: (N(x) + "π") if x != 1 else "π"
        return mcq("What is the period of the graph of %s?" % ex, f(per), [f(2 * F(b)), f(1 / F(b)), "%s" % f(per * 2)], "The period is 2π ÷ %s = <b>%s</b>." % (N(b), f(per)))
    if k == "ident":
        t = R.choice(("pyth", "tan", "pyth2"))
        th = "θ"
        if t == "pyth":
            return mcq("For all values of %s, sin²%s + cos²%s equals:" % (th, th, th), "1", ["0", "2", "tan²%s" % th], "This is the Pythagorean identity: <b>sin²%s + cos²%s = 1</b>." % (th, th))
        if t == "tan":
            return mcq("Which of the following is equal to tan %s for all %s where it is defined?" % (th, th), "sin %s ÷ cos %s" % (th, th), ["cos %s ÷ sin %s" % (th, th), "1 ÷ sin %s" % th, "sin %s · cos %s" % (th, th)],
                       "By definition <b>tan %s = sin %s ÷ cos %s</b>." % (th, th, th))
        a, b, c = pick(R, [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)])
        return mcq("If sin %s = %s and %s is in Quadrant I, what is cos %s?" % (th, fr(a, c), th, th), fr(b, c), [fr(a, b), fr(c, b), fr(b, a)],
                   "cos²%s = 1 − (%d/%d)² = %d/%d, so cos %s = <b>%d/%d</b>." % (th, a, c, b * b, c * c, th, b, c))
    if k == "law":
        A_, B_ = R.choice([(30, 90), (30, 45), (45, 60), (30, 60), (45, 90)])
        sa, sb = {30: "½", 45: "√2/2", 60: "√3/2", 90: "1"}[A_], {30: "½", 45: "√2/2", 60: "√3/2", 90: "1"}[B_]
        a = R.randint(2, 12)
        q = "In triangle %s, angle %s = %d%s, angle %s = %d%s and side %s = %d (opposite %s). Which expression gives side %s (opposite %s)?" % (
            "ABC", v("A"), A_, DEG, v("B"), B_, DEG, v("a"), a, v("A"), v("b"), v("B"))
        return mcq(q, "%d sin %d%s ÷ sin %d%s" % (a, B_, DEG, A_, DEG), ["%d sin %d%s ÷ sin %d%s" % (a, A_, DEG, B_, DEG), "%d sin %d%s · sin %d%s" % (a, A_, DEG, B_, DEG), "sin %d%s ÷ (%d sin %d%s)" % (B_, DEG, a, A_, DEG)],
                   "Law of sines: %s/sin %s = %s/sin %s, so %s = %d sin %d%s ÷ sin %d%s." % (v("a"), v("A"), v("b"), v("B"), v("b"), a, B_, DEG, A_, DEG))
    a, b = R.randint(3, 12), R.randint(3, 12)
    C = R.choice((60, 90, 120))
    c2 = a * a + b * b - {60: a * b, 90: 0, 120: -a * b}[C]
    return QN("In a triangle, two sides have lengths %d and %d, and the angle between them is %d%s. What is the square of the third side?" % (a, b, C, DEG), c2,
              [a * a + b * b, a * a + b * b - 2 * a * b, (a + b) ** 2 if C != 90 else a * b], "Law of cosines: %s² = %d² + %d² − 2(%d)(%d)cos %d%s = <b>%s</b>." % (v("c"), a, b, a, b, C, DEG, com(c2)))


def trigonometry(G):
    sets = G.sets([(3, trig2), (1, GE.trig)])
    body = lesson(
        "<p>Right triangles: SOH-CAH-TOA. Special triangles: 30-60-90 has sides 1 : √3 : 2 and 45-45-90 has sides 1 : 1 : √2.</p>"
        "<p>Unit circle: cos is the %s-coordinate and sin is the %s-coordinate. 180%s = π radians. Sine is positive in Quadrants I and II, cosine in I and IV.</p>"
        "<p>For %s = %s sin(%s%s): amplitude |%s|, period 2π/%s. For any triangle: law of sines %s/sin %s = %s/sin %s; law of cosines %s² = %s² + %s² − 2%s%s cos %s.</p>" % (
            X, Y, DEG, Y, v("a"), v("b"), X, v("a"), v("b"), v("a"), v("A"), v("b"), v("B"), v("c"), v("a"), v("b"), v("a"), v("b"), v("C")),
        [("cos 120%s" % DEG, ["120%s is in Quadrant II, reference angle 60%s" % (DEG, DEG), "cos 60%s = ½, negative in II" % DEG], MI + "½"),
         ("Period of %s = 3 sin(4%s)" % (Y, X), ["2π ÷ 4"], "π/2")],
        ["Forgetting the sign of cosine in Quadrant II.",
         "Confusing the amplitude with the period.",
         "Using the law of cosines with the wrong angle (it must be between the two sides)."])
    return dict(short="Trigonometry", title="ACT Math: Trigonometry and the Unit Circle",
                meta="ACT Math practice: 1000 questions on SOH-CAH-TOA, the unit circle, radians, graphs of sine and cosine, identities and the laws of sines and cosines.",
                kb="SOH-CAH-TOA and the unit circle", ks="Know the special angles, the signs in each quadrant, amplitude and period, and when to use the law of sines or cosines.",
                std="Use right-triangle trigonometry, the unit circle, trigonometric graphs and identities, and the laws of sines and cosines",
                body=body, sets=sets,
                faq=[("How much trigonometry is on the ACT?", "Usually a few questions: right triangles, the unit circle and sometimes the law of sines or cosines."),
                     ("Is the law of sines given?", "Sometimes it is given in the question, but it is safer to know it."),
                     ("Radians or degrees?", "Both appear. 180° = π radians.")])


# ============================================================ 12. statistics, probability and counting
def countq(R, lv):
    k = pick(R, TIER(lv, ("fund", "perm", "prob"), ("perm", "comb", "fund", "atleast"), ("comb", "atleast", "ev", "arr"), ("ev", "arr", "comb", "atleast")))
    if k == "fund":
        a, b, c = R.randint(2, 8), R.randint(2, 6), R.randint(2, 5)
        w = R.choice(["shirts", "sandwiches", "notebooks"])
        if w == "shirts":
            q = "A store sells %d styles of shirts, %d colors and %d sizes. How many different shirts (style, color and size) are possible?" % (a, b, c)
        elif w == "sandwiches":
            q = "A deli offers %d kinds of bread, %d fillings and %d sauces. How many sandwiches with one of each are possible?" % (a, b, c)
        else:
            q = "A notebook comes in %d sizes, %d cover colors and %d paper types. How many different notebooks are possible?" % (a, b, c)
        return QN(q, a * b * c, [a + b + c, a * b + c, (a + b) * c], "Multiply the choices: %d × %d × %d = <b>%d</b>." % (a, b, c, a * b * c))
    if k == "perm":
        n, r = R.randint(5, 12), R.randint(2, 4)
        q = "In how many ways can a club of %d members choose a president, a vice president%s?" % (n, " and a secretary" if r == 3 else (" a secretary and a treasurer" if r == 4 else ""))
        if r == 4:
            q = "In how many ways can a club of %d members choose a president, a vice president, a secretary and a treasurer?" % n
        return QN(q, perm(n, r), [comb(n, r), n ** r, n * r], "Order matters: %s = <b>%s</b>." % (" × ".join(str(n - i) for i in range(r)), com(perm(n, r))))
    if k == "comb":
        n, r = R.randint(6, 15), R.randint(2, 4)
        return QN("A teacher chooses %d students from a group of %d to form a committee. How many different committees are possible?" % (r, n), comb(n, r), [perm(n, r), n * r, comb(n, r - 1)],
                  "Order does not matter: %d!/(%d!·%d!) = <b>%s</b>." % (n, r, n - r, com(comb(n, r))))
    if k == "arr":
        n = R.randint(4, 7)
        if R.random() < 0.5:
            return QN("In how many different orders can %d books be arranged on a shelf?" % n, factorial(n), [n * n, n * (n - 1), 2 ** n], "%d! = <b>%s</b>." % (n, com(factorial(n))))
        word = R.choice(["LEVEL", "APPLE", "BANANA", "PEPPER", "LETTER", "COFFEE"])
        from collections import Counter
        cnt = Counter(word)
        tot = factorial(len(word))
        for c in cnt.values():
            tot //= factorial(c)
        return QN("How many different arrangements of the letters in %s are there?" % word, tot, [factorial(len(word)), tot * 2, len(word) ** 2], "%d! divided by the factorials of the repeated letters = <b>%s</b>." % (len(word), com(tot)))
    if k == "prob":
        r_, b, g = R.randint(1, 9), R.randint(1, 9), R.randint(1, 9)
        tot = r_ + b + g
        return QN("A bag has %d red, %d blue and %d green marbles. One is drawn at random. What is the probability that it is blue?" % (r_, b, g), F(b, tot), [F(b, r_ + g), F(r_ + g, tot), F(1, 3)],
                  "%d blue out of %d marbles: <b>%s</b>." % (b, tot, N(F(b, tot))))
    if k == "atleast":
        n = R.randint(2, 4)
        p = F(1, R.choice((2, 6)))
        what = "heads" if p == F(1, 2) else "a 6"
        thing = "a fair coin is tossed" if p == F(1, 2) else "a fair die is rolled"
        ans = 1 - (1 - p) ** n
        return QN("If %s %d times, what is the probability of getting %s at least once?" % (thing, n, what), ans, [p * n, (1 - p) ** n, p ** n], "P(at least one) = 1 − P(none) = 1 − (%s)<sup>%d</sup> = <b>%s</b>." % (N(1 - p), n, N(ans)))
    vals = sorted(R.sample(range(0, 50), 3))
    ps = [F(R.randint(1, 5), 10)]
    ps.append(F(R.randint(1, 9 - int(ps[0] * 10)), 10))
    ps.append(1 - ps[0] - ps[1])
    if ps[2] <= 0:
        return None
    ev = sum(a * b for a, b in zip(vals, ps))
    t = tbl_ev(vals, ps)
    return QN("A game pays the amounts below with the given probabilities. What is the expected value of one game?" + t, ev, [F(sum(vals), 3), max(vals) * max(ps), sum(vals)],
              "Multiply each amount by its probability and add: <b>%s</b>." % (D(ev) or N(ev)), f=lambda x: "$" + (D(x) or N(x)))


def tbl_ev(vals, ps):
    from us_sat_h import tbl
    return tbl(["Prize ($)"] + [str(v_) for v_ in vals], ["Probability"] + [D(p) for p in ps])


def stats(G):
    sets = G.sets([(2, PS.data1), (1, PS.prob), (2, countq), (1, PS.two_var)])
    body = lesson(
        "<p>Mean = sum ÷ count; median = the middle value; mode = the most common; range = largest − smallest.</p>"
        "<p>Counting: multiply independent choices. When order matters (president, then vice president) use permutations; when it does not (a committee) use combinations.</p>"
        "<p>Probability = favorable ÷ total. P(at least one) = 1 − P(none). Expected value = the sum of each outcome times its probability.</p>",
        [("Choose 3 of 8 for a committee", ["8 · 7 · 6 ÷ 3!"], "56"), ("P(at least one 6 in 2 rolls)", ["1 − (5/6)²"], "11/36"),
         ("Mean of 4, 7, 9, 12", ["32 ÷ 4"], "8")],
        ["Using permutations when order does not matter.",
         "Adding probabilities of overlapping events.",
         "Forgetting to sort the data before finding the median."])
    return dict(short="Statistics and Probability", title="ACT Math: Statistics, Probability and Counting",
                meta="ACT Math practice: 1000 questions on mean, median, data displays, probability, permutations, combinations and expected value, with explanations.",
                kb="Order matters: permutation. It doesn’t: combination.", ks="Know mean, median and mode, count choices by multiplying, and use 1 − P(none) for at least one.",
                std="Describe and interpret data; compute probabilities, permutations, combinations and expected values",
                body=body, sets=sets,
                faq=[("Permutation or combination?", "If swapping two chosen people changes the outcome (offices, rankings), use permutations; otherwise combinations."),
                     ("What is expected value?", "The long-run average result: add each outcome times its probability."),
                     ("Is the median affected by outliers?", "Much less than the mean.")])


# ============================================================ 13. ratios, percentages, rates and units (Integrating Essential Skills)
CONV = [("feet", "inches", 12), ("yards", "feet", 3), ("miles", "feet", 5280), ("hours", "minutes", 60), ("minutes", "seconds", 60), ("days", "hours", 24),
        ("gallons", "quarts", 4), ("pounds", "ounces", 16), ("kilometers", "meters", 1000), ("meters", "centimeters", 100), ("liters", "milliliters", 1000)]


def rates(R, lv):
    k = pick(R, TIER(lv, ("conv", "unit", "dist"), ("conv", "unit", "dist", "work"), ("conv2", "work", "mix", "dist"), ("conv2", "mix", "work", "avg")))
    if k == "conv":
        a, b, f = R.choice(CONV)
        n = R.randint(2, 30)
        return QN("How many %s are in %d %s?" % (b, n, a), n * f, [F(n, f), n + f, n * f * 2], "1 %s = %d %s, so %d × %d = <b>%s</b>." % (a[:-1] if a.endswith("s") else a, f, b, n, f, com(n * f)))
    if k == "conv2":
        sp = R.choice((30, 45, 60, 15, 90))
        ans = F(sp * 5280, 3600)
        return QN("A car travels at %d miles per hour. What is its speed in feet per second? (1 mile = 5,280 feet)" % sp, ans, [F(sp * 5280, 60), F(sp * 3600, 5280), sp * 5280],
                  "%d × 5,280 ÷ 3,600 = <b>%s</b> feet per second." % (sp, N(ans, True)), f=lambda x: N(x, True))
    if k == "unit":
        n, p = R.randint(3, 24), R.randint(2, 40)
        tot = n * p
        m = R.randint(2, 30)
        it = R.choice(("cans of soup", "pencils", "bottles of water", "bags of rice"))
        return QN("If %d %s cost $%s, how much do %d %s cost at the same price?" % (n, it, com(tot), m, it), m * p, [F(tot, m), tot + m, m * tot], "Each costs $%s ÷ %d = $%d, so %d cost <b>$%s</b>." % (com(tot), n, p, m, com(m * p)), f=lambda x: "$" + N(x, True))
    if k == "dist":
        s, t = R.randint(20, 70), R.randint(2, 9)
        if R.random() < 0.5:
            return QN("A cyclist rides at %d km per hour for %d hours. How far does she go?" % (s // 3, t), (s // 3) * t, [F(s // 3, t), s // 3 + t, (s // 3) * t * 2], "Distance = rate × time = %d × %d = <b>%d km</b>." % (s // 3, t, (s // 3) * t), f=lambda x: N(x, True) + " km")
        return QN("A train travels %d miles in %d hours. What is its average speed?" % (s * t, t), s, [s * t * t, s * t - t, F(t, s * t)], "Speed = distance ÷ time = %d ÷ %d = <b>%d miles per hour</b>." % (s * t, t, s), f=lambda x: N(x, True) + " mph")
    if k == "work":
        a, b = R.choice([(2, 3), (3, 6), (4, 12), (6, 3), (5, 20), (10, 15), (12, 6), (4, 6)])
        t = F(a * b, a + b)
        return QN("One pump can fill a tank in %d hours and another can fill it in %d hours. Working together, how many hours do they take?" % (a, b), t, [F(a + b, 2), a + b, F(a + b, a * b)],
                  "Together they fill 1/%d + 1/%d = %s of the tank per hour, so the time is <b>%s hours</b>." % (a, b, N(F(1, a) + F(1, b)), N(t, True)), f=lambda x: N(x, True))
    if k == "mix":
        a, b = R.choice((10, 20, 30, 40)), R.choice((50, 60, 70, 80))
        x, y = R.randint(1, 9) * 10, R.randint(1, 9) * 10
        c = F(a * x + b * y, x + y)
        return QN("%d liters of a %d%% salt solution are mixed with %d liters of a %d%% salt solution. What is the percent of salt in the mixture?" % (x, a, y, b), c, [F(a + b, 2), F(a * y + b * x, x + y), a + b],
                  "Salt: %d%% of %d + %d%% of %d = %s liters out of %d liters, which is <b>%s%%</b>." % (a, x, b, y, N(F(a * x + b * y, 100), True), x + y, N(c, True)), f=lambda x: N(x, True) + "%")
    a, b = R.randint(3, 8), R.randint(3, 8)
    s1, s2 = R.randint(20, 60), R.randint(20, 60)
    if s1 == s2:
        return None
    d = s1 * s2 * 2
    avg = F(2 * d, F(d, s1) + F(d, s2))
    return QN("A driver goes %d miles at %d miles per hour and returns the same %d miles at %d miles per hour. What is the average speed for the whole trip?" % (d, s1, d, s2), avg, [F(s1 + s2, 2), s1 + s2, F(s1 * s2, s1 + s2)],
              "Total distance %d ÷ total time (%s + %s hours) = <b>%s mph</b>." % (2 * d, N(F(d, s1), True), N(F(d, s2), True), N(avg, True)), f=lambda x: N(x, True))


def essential(G):
    sets = G.sets([(2, PS.ratio), (2, PS.pct), (2, rates)])
    body = lesson(
        "<p>Integrating Essential Skills covers the math from earlier grades used in harder problems: ratios, percentages, rates, unit conversions and averages.</p>"
        "<p>Percent change = (new − old) ÷ old. A 20% increase multiplies by 1.2; a 20% decrease by 0.8. Two changes multiply: +20% then −20% is ×0.96, not ×1.</p>"
        "<p>Convert units by multiplying by fractions equal to 1 (12 inches / 1 foot) so the old unit cancels. Rate × time = amount.</p>",
        [("$80 increased by 15%", ["80 × 1.15"], "$92"), ("3 yards in inches", ["3 × 3 × 12"], "108"),
         ("Pumps: 3 hours and 6 hours together", ["1/3 + 1/6 = 1/2 per hour"], "2 hours")],
        ["Taking a percent of the new value instead of the original.",
         "Averaging two speeds directly when the times are different.",
         "Dividing instead of multiplying in a unit conversion."])
    return dict(short="Ratios, Percentages and Rates", title="ACT Math: Ratios, Percentages, Rates and Units",
                meta="ACT Math practice: 1000 questions on ratios, proportions, percentages, unit conversions, speed, work and mixture problems, with explanations.",
                kb="Set up a rate and let the units cancel", ks="Use multipliers for percent change, proportions for ratios, and write units on every number so conversions cancel correctly.",
                std="Solve problems with ratios, proportions, percentages, rates and unit conversions",
                body=body, sets=sets,
                faq=[("What is Integrating Essential Skills?", "An ACT reporting category for problems that use earlier math (rates, percents, ratios, area) in multi-step questions."),
                     ("How do I find the average speed of a round trip?", "Divide the total distance by the total time; do not average the two speeds."),
                     ("How do I solve a work problem?", "Add the rates (jobs per hour) and divide 1 job by the total rate.")])


UNITS = [("plane-geometry", 9, plane, GEO, "Plane geometry"),
         ("coordinate-geometry", 10, coordinate, GEO, "Coordinate geometry"),
         ("trigonometry", 11, trigonometry, GEO, "Trigonometry"),
         ("statistics-and-probability", 12, stats, STAT, "Statistics and probability"),
         ("ratios-percentages-and-rates", 13, essential, IES, "Ratios, percentages, rates and units")]
