# -*- coding: utf-8 -*-
"""SAT Math: Geometry and Trigonometry (4 skills)."""
from fractions import Fraction as F
from math import gcd, isqrt
from sci_common import lesson
from us_sat_h import (TIER, mcq, MI, X, Y, v, fr, N, D, P, E, QN, W, pick, nz, svg, lin)

GEO = "Geometry and Trigonometry"
PI = "π"


def pi(c):
    """c·π, e.g. 36π, π, (4/3)π shown as a fraction times π"""
    c = F(c)
    if c == 1:
        return PI
    if c.denominator == 1:
        return N(c) + PI
    return N(c) + PI


def rt(n):
    """√n simplified: 4√3, 5, √7"""
    a, b = 1, n
    for k in range(isqrt(n), 1, -1):
        if n % (k * k) == 0:
            a, b = k, n // (k * k)
            break
    if b == 1:
        return N(a)
    return ("" if a == 1 else N(a)) + "√" + str(b)


def rtc(c, n):
    """c√n"""
    a, b = 1, n
    for k in range(isqrt(n), 1, -1):
        if n % (k * k) == 0:
            a, b = k, n // (k * k)
            break
    c = c * a
    if b == 1:
        return N(c)
    return ("" if c == 1 else N(c)) + "√" + str(b)


def QS(q, ans, wrongs, e):
    return mcq(q, ans, [w for w in wrongs if w and w != ans], e)


# ------------------------------------------------------------ pictures
def tri_svg(labels, sides=("", "", ""), right=False, label="triangle"):
    """a triangle A (bottom left), B (bottom right), C (top). labels = (A, B, C) text; sides = (AB, BC, CA) text"""
    A, B, C = (40, 170), (260, 170), (90 if right else 170, 40)
    if right:
        C = (40, 40)
    b = "<polygon points='%d,%d %d,%d %d,%d' fill='#eef4fb' stroke='#1d3557' stroke-width='2'/>" % (A + B + C)
    if right:
        b += "<polyline points='40,155 55,155 55,170' fill='none' stroke='#1d3557' stroke-width='1.5'/>"
    for (x, y), t, (dx, dy) in zip((A, B, C), labels, ((-16, 16), (16, 16), (0, -10) if not right else (-16, -4))):
        b += "<text x='%d' y='%d' font-size='15' text-anchor='middle'>%s</text>" % (x + dx, y + dy, t)
    mids = (((A[0] + B[0]) / 2, A[1] + 22), ((B[0] + C[0]) / 2 + 22, (B[1] + C[1]) / 2), ((A[0] + C[0]) / 2 - 24, (A[1] + C[1]) / 2))
    for (x, y), t in zip(mids, sides):
        if t:
            b += "<text x='%.0f' y='%.0f' font-size='14' text-anchor='middle' fill='#c62828'>%s</text>" % (x, y, t)
    return svg(300, 200, b, label)


def parallel_svg(a_label, b_label, pos_a, pos_b):
    """two horizontal parallel lines cut by a transversal; angle labels at positions 1-8 (1-4 at the top line: TL, TR, BR, BL)"""
    b = "<line x1='10' y1='60' x2='310' y2='60' stroke='#1d3557' stroke-width='2'/><line x1='10' y1='150' x2='310' y2='150' stroke='#1d3557' stroke-width='2'/>"
    b += "<line x1='100' y1='10' x2='230' y2='200' stroke='#1d3557' stroke-width='2'/>"
    b += "<text x='300' y='52' font-size='13' font-style='italic'>ℓ</text><text x='300' y='142' font-size='13' font-style='italic'>m</text>"
    # intersections: top (134.2, 60), bottom (195.8, 150)
    off = {1: (-26, -8), 2: (14, -8), 3: (16, 20), 4: (-22, 20)}

    def put(pos, t):
        cx, cy = (134, 60) if pos <= 4 else (196, 150)
        dx, dy = off[(pos - 1) % 4 + 1]
        return "<text x='%d' y='%d' font-size='14' text-anchor='middle' fill='#c62828'>%s</text>" % (cx + dx, cy + dy, t)
    b += put(pos_a, a_label) + put(pos_b, b_label)
    return svg(320, 210, b, "two parallel lines cut by a transversal")


# ============================================================ 16. area and volume
SOLIDS = ["prism", "cyl", "cone", "sphere", "pyr"]


def area_vol(R, lv):
    k = pick(R, TIER(lv, ("rect", "tri", "circle", "prism"), ("prism", "cyl", "circle", "tri", "missing"), ("cyl", "cone", "sphere", "scale", "missing", "cube_sa"),
                     ("cone", "sphere", "scale", "pyr", "cube_sa", "missing", "comp")))
    if k == "rect":
        l, w = R.sample(range(3, 30), 2)
        if R.random() < 0.5:
            return QN("A rectangle has a length of %d centimeters and a width of %d centimeters. What is its area, in square centimeters?" % (l, w), l * w, [2 * (l + w), l + w, l * w * 2],
                      "Area = length × width = %d × %d = <b>%d</b> square centimeters." % (l, w, l * w))
        P0 = 2 * (l + w)
        return QN("A rectangle has a perimeter of %d inches and a length of %d inches. What is its area, in square inches?" % (P0, l), l * w, [l * (P0 - l), P0 * l // 2, l * (P0 // 2)],
                  "Width = (%d − 2 × %d) ÷ 2 = %d. Area = %d × %d = <b>%d</b> square inches." % (P0, l, w, l, w, l * w))
    if k == "tri":
        b, h = R.randint(3, 30), R.randint(3, 30)
        return QN("A triangle has a base of %d meters and a height of %d meters. What is its area, in square meters?" % (b, h), F(b * h, 2), [b * h, b + h, F(b * h, 3)],
                  "Area = ½ × base × height = ½ × %d × %d = <b>%s</b> square meters." % (b, h, N(F(b * h, 2), True)), f=lambda z: N(z, True))
    if k == "circle":
        r = R.randint(2, 15)
        if R.random() < 0.5:
            return QS("A circle has a radius of %d inches. What is the area of the circle, in square inches?" % r, pi(r * r), [pi(2 * r), pi(4 * r * r), pi(r)],
                      "Area = %s%s² = %s × %d² = <b>%s</b> square inches." % (PI, v("r"), PI, r, pi(r * r)))
        d = 2 * r
        return QS("A circle has a diameter of %d inches. What is the area of the circle, in square inches?" % d, pi(r * r), [pi(d * d), pi(d), pi(2 * d)],
                  "The radius is %d ÷ 2 = %d. Area = %s × %d² = <b>%s</b> square inches." % (d, r, PI, r, pi(r * r)))
    if k == "prism":
        l, w, h = R.randint(2, 15), R.randint(2, 12), R.randint(2, 20)
        return QN("A rectangular box is %d inches long, %d inches wide and %d inches tall. What is its volume, in cubic inches?" % (l, w, h), l * w * h,
                  [l + w + h, 2 * (l * w + w * h + l * h), l * w], "Volume = length × width × height = %d × %d × %d = <b>%s</b> cubic inches." % (l, w, h, N(l * w * h)))
    if k == "cyl":
        r, h = R.randint(2, 10), R.randint(2, 20)
        return QS("A right circular cylinder has a radius of %d feet and a height of %d feet. What is its volume, in cubic feet?" % (r, h), pi(r * r * h),
                  [pi(2 * r * h), pi(r * h), pi(F(r * r * h, 3))], "Volume = %s%s²%s = %s × %d² × %d = <b>%s</b> cubic feet." % (PI, v("r"), v("h"), PI, r, h, pi(r * r * h)))
    if k == "cone":
        r, h = R.randint(2, 12), R.choice((3, 6, 9, 12, 15, 4, 5, 8))
        return QS("A right circular cone has a radius of %d centimeters and a height of %d centimeters. What is its volume, in cubic centimeters?" % (r, h), pi(F(r * r * h, 3)),
                  [pi(r * r * h), pi(F(r * h, 3)), pi(F(2 * r * h, 3))], "Volume = ⅓%s%s²%s = ⅓ × %s × %d² × %d = <b>%s</b> cubic centimeters." % (
                      PI, v("r"), v("h"), PI, r, h, pi(F(r * r * h, 3))))
    if k == "sphere":
        r = R.choice((3, 6, 9, 2, 4, 5, 12, 15, 10))
        return QS("A sphere has a radius of %d inches. What is its volume, in cubic inches?" % r, pi(F(4 * r ** 3, 3)),
                  [pi(4 * r * r), pi(r ** 3), pi(F(4 * r * r, 3))], "Volume = (4/3)%s%s³ = (4/3) × %s × %d³ = <b>%s</b> cubic inches." % (PI, v("r"), PI, r, pi(F(4 * r ** 3, 3))))
    if k == "pyr":
        s, h = R.randint(2, 12), R.choice((3, 6, 9, 12, 15))
        return QN("A pyramid has a square base with sides of %d meters and a height of %d meters. What is its volume, in cubic meters?" % (s, h), F(s * s * h, 3),
                  [s * s * h, F(s * h, 3), F(s * s * h, 2)], "Volume = ⅓ × base area × height = ⅓ × %d² × %d = <b>%s</b> cubic meters." % (s, h, N(F(s * s * h, 3))))
    if k == "scale":
        kk = R.choice((2, 3, 4, 5))
        what = R.choice(("area", "volume"))
        if what == "area":
            return QN("Each side of a square is multiplied by %d. The area of the new square is how many times the area of the original square?" % kk, kk * kk, [kk, 2 * kk, kk ** 3],
                      "Area grows by the square of the scale factor: %d² = <b>%d</b>." % (kk, kk * kk))
        return QN("Each edge of a cube is multiplied by %d. The volume of the new cube is how many times the volume of the original cube?" % kk, kk ** 3, [kk, kk * kk, 3 * kk],
                  "Volume grows by the cube of the scale factor: %d³ = <b>%d</b>." % (kk, kk ** 3))
    if k == "cube_sa":
        s = R.randint(2, 12)
        if R.random() < 0.5:
            return QN("A cube has a surface area of %d square inches. What is the volume of the cube, in cubic inches?" % (6 * s * s), s ** 3, [6 * s * s, s * s, (6 * s * s) // 6 * 6],
                      "Each face has area %d ÷ 6 = %d, so an edge is %d. Volume = %d³ = <b>%d</b> cubic inches." % (6 * s * s, s * s, s, s, s ** 3))
        return QN("A cube has a volume of %d cubic centimeters. What is its surface area, in square centimeters?" % s ** 3, 6 * s * s, [s * s, 4 * s * s, s ** 3],
                  "The edge is %d (since %d³ = %d). Surface area = 6 × %d² = <b>%d</b> square centimeters." % (s, s, s ** 3, s, 6 * s * s))
    if k == "missing":
        l, w, h = R.randint(2, 12), R.randint(2, 10), R.randint(2, 15)
        return QN("A rectangular tank has a volume of %d cubic feet. Its base is %d feet by %d feet. What is its height, in feet?" % (l * w * h, l, w), h,
                  [l * w * h - l * w, F(l * w * h, l + w), F(l * w * h, l)], "Height = volume ÷ base area = %d ÷ (%d × %d) = <b>%d</b> feet." % (l * w * h, l, w, h))
    # comp: rectangle with a semicircle
    w = R.choice((4, 6, 8, 10, 12))
    l = R.randint(5, 20)
    r = w // 2
    ans = "%s + %s" % (N(l * w), pi(F(r * r, 2)))
    return QS("A figure is made of a rectangle that is %d units by %d units with a semicircle attached to one of the %d-unit sides. What is the area of the figure, in square units?" % (l, w, w),
              ans, ["%s + %s" % (N(l * w), pi(r * r)), "%s + %s" % (N(l * w), pi(F(w * w, 2))), "%s + %s" % (N(2 * (l + w)), pi(F(r * r, 2)))],
              "Rectangle: %d × %d = %d. The semicircle has radius %d, so its area is ½%s(%d²) = %s. Total: <b>%s</b>." % (l, w, l * w, r, PI, r, pi(F(r * r, 2)), ans))


def area_volume(G):
    sets = G.sets([(1, area_vol)])
    body = lesson(
        "<p>Know the formulas (the SAT gives a reference sheet, but knowing them saves time): rectangle %s%s, triangle ½%s%s, circle %s%s², prism %s%s%s, cylinder %s%s²%s, "
        "cone and pyramid ⅓ × base × height, sphere (4/3)%s%s³.</p>"
        "<p>When every length is multiplied by %s, areas are multiplied by %s² and volumes by %s³.</p>" % (
            v("l"), v("w"), v("b"), v("h"), PI, v("r"), v("l"), v("w"), v("h"), PI, v("r"), v("h"), PI, v("r"), v("k"), v("k"), v("k")),
        [("Cylinder, r = 3, h = 10", ["π × 9 × 10"], "90π"),
         ("Cone, r = 6, h = 4", ["⅓ × π × 36 × 4"], "48π"),
         ("Edges tripled", ["3³"], "volume × 27")],
        ["Using the diameter in a formula that needs the radius.",
         "Forgetting the ⅓ for a cone or pyramid.",
         "Multiplying the area by k instead of k² when lengths are scaled by k."])
    return dict(short="Area and Volume", title="SAT Math: Area and Volume",
                meta="SAT Math practice: 1000 questions on area, perimeter, surface area and the volume of prisms, cylinders, cones, pyramids and spheres, with explanations.",
                kb="Use the radius, and remember ⅓ for points",
                ks="Cones and pyramids are ⅓ × base × height. Scaling lengths by k scales area by k² and volume by k³.",
                std="Solve problems using area, perimeter, surface area and volume of two- and three-dimensional figures",
                body=body, sets=sets,
                faq=[("Are formulas given on the SAT?", "Yes, a reference sheet with area and volume formulas is available, but knowing them saves time."),
                     ("Should I leave π in my answer?", "If the choices are written with π, yes. Otherwise use the π button on the calculator."),
                     ("What happens to volume when the radius doubles?", "For a sphere, the volume is multiplied by 2³ = 8.")])


# ============================================================ 17. lines, angles and triangles
def angles(R, lv):
    k = pick(R, TIER(lv, ("vert", "linear", "tri"), ("par", "tri", "ext", "iso", "linear"), ("par", "ext", "iso", "poly", "sim", "par2"),
                     ("sim", "poly", "par2", "ext", "sim2", "iso")))
    if k == "vert":
        a = R.randint(20, 160)
        return QN("Two lines intersect. One of the angles formed measures %d°. What is the measure of the angle vertical to it?" % a, a, [180 - a, 90 - a if a < 90 else 360 - a, 2 * a],
                  "Vertical angles are equal: <b>%d°</b>." % a, unit="°")
    if k == "linear":
        a = R.randint(15, 165)
        return QN("Two angles form a linear pair. One angle measures %d°. What is the measure of the other angle?" % a, 180 - a, [a, 90 - a if a < 90 else 360 - a, 360 - a],
                  "Angles on a straight line add to 180°: 180 − %d = <b>%d°</b>." % (a, 180 - a), unit="°")
    if k == "tri":
        a, b = R.randint(20, 100), R.randint(20, 100)
        if a + b >= 170:
            return None
        return QN("In triangle %s, the measure of angle %s is %d° and the measure of angle %s is %d°. What is the measure of angle %s?" % (
            "ABC", "A", a, "B", b, "C"), 180 - a - b, [360 - a - b, a + b, 90 - abs(a - b)], "The angles of a triangle add to 180°: 180 − %d − %d = <b>%d°</b>." % (a, b, 180 - a - b), unit="°")
    if k in ("par", "par2"):
        a = R.randint(35, 145)
        if a == 90:
            return None
        rel = R.choice(("alt", "corr", "same"))
        if rel == "alt":
            pa, pb, ans, why = 3, 5, a, "alternate interior angles, so they are equal"
        elif rel == "corr":
            pa, pb, ans, why = 1, 5, a, "corresponding angles, so they are equal"
        else:
            pa, pb, ans, why = 3, 6, 180 - a, "same-side interior angles, so they add to 180°"
        pic = parallel_svg("%d°" % a, v("x") + "°", pa, pb)
        if k == "par2":
            c = R.randint(2, 5)
            dd = ans - c * R.randint(5, 25)
            xv = F(ans - dd, c)
            if xv.denominator != 1 or xv <= 0:
                return None
            pic = parallel_svg("%d°" % a, "(%s)°" % E((c, v("x")), (dd, "")), pa, pb)
            return QN("<div class='qfig'>%s</div>In the figure, line ℓ is parallel to line %s. What is the value of %s?" % (pic, v("m"), v("x")), xv,
                      [F(a - dd, c) if F(a - dd, c) != xv else None, F(180 - a - dd, c) if F(180 - a - dd, c) != xv else None, ans, xv + 10],
                      "The marked angles are %s: %s = %d, so %s = %d and %s = <b>%s</b>." % (why, E((c, v("x")), (dd, "")), ans, E((c, v("x"))), ans - dd, v("x"), N(xv)))
        return QN("<div class='qfig'>%s</div>In the figure, line ℓ is parallel to line %s. What is the value of %s?" % (pic, v("m"), v("x")), ans,
                  [180 - ans, 90 - ans if ans < 90 else ans - 90, 360 - ans], "The two marked angles are %s: %s = <b>%d</b>." % (why, v("x"), ans))
    if k == "ext":
        a, b = R.randint(25, 90), R.randint(25, 90)
        return QN("In a triangle, two interior angles measure %d° and %d°. What is the measure of the exterior angle next to the third interior angle?" % (a, b), a + b,
                  [180 - a - b, 180 - a, 360 - a - b], "An exterior angle equals the sum of the two opposite interior angles: %d + %d = <b>%d°</b>." % (a, b, a + b), unit="°")
    if k == "iso":
        top = R.randint(20, 140)
        if top % 2:
            top += 1
        if R.random() < 0.5:
            return QN("In isosceles triangle %s, %s = %s and the measure of angle %s is %d°. What is the measure of angle %s?" % (
                "PQR", "PQ", "PR", "P", top, "Q"), F(180 - top, 2), [180 - top, top, 90 - top if top < 90 else top - 90],
                "Angles Q and R are opposite the equal sides, so they are equal: (180 − %d) ÷ 2 = <b>%s°</b>." % (top, N(F(180 - top, 2))), unit="°")
        base = R.randint(20, 85)
        return QN("In isosceles triangle %s, %s = %s and the measure of angle %s is %d°. What is the measure of angle %s?" % ("PQR", "PQ", "PR", "Q", base, "P"),
                  180 - 2 * base, [180 - base, base, F(180 - base, 2)], "Angle R also measures %d°, so angle P = 180 − 2 × %d = <b>%d°</b>." % (base, base, 180 - 2 * base), unit="°")
    if k == "poly":
        n = R.choice((5, 6, 8, 9, 10, 12, 15, 18, 20))
        name = {5: "pentagon", 6: "hexagon", 8: "octagon", 9: "nonagon", 10: "decagon", 12: "12-sided polygon", 15: "15-sided polygon", 18: "18-sided polygon", 20: "20-sided polygon"}[n]
        if R.random() < 0.5:
            return QN("What is the sum of the interior angles of a %s?" % name, (n - 2) * 180, [n * 180, (n - 1) * 180, 360], "Sum = (%s − 2) × 180° = %d × 180° = <b>%s°</b>." % (
                v("n"), n - 2, N((n - 2) * 180)), unit="°")
        return QN("What is the measure of each interior angle of a regular %s?" % name, F((n - 2) * 180, n), [F(360, n), F(n * 180, n + 2), 180 - F(180, n)],
                  "Each angle = (%d − 2) × 180° ÷ %d = <b>%s°</b>." % (n, n, N(F((n - 2) * 180, n), True)), f=lambda z: N(z, True), unit="°")
    if k == "sim":
        a, b = R.randint(3, 12), R.randint(3, 12)
        kk = F(R.randint(3, 12), R.randint(2, 6))
        if kk == 1 or (a * kk).denominator != 1 or (b * kk).denominator != 1:
            return None
        return QN("Triangle ABC is similar to triangle DEF, with A, B and C corresponding to D, E and F. AB = %d, BC = %d and DE = %s. What is the length of EF?" % (a, b, N(a * kk)), b * kk,
                  [b + a * kk - a, F(b * a, a * kk), a * kk], "The scale factor is DE ÷ AB = %s ÷ %d = %s. EF = %d × %s = <b>%s</b>." % (
                      N(a * kk), a, N(kk, True), b, N(kk, True), N(b * kk, True)), f=lambda z: N(z, True))
    # sim2: parallel segment inside a triangle
    ad, db = R.randint(2, 10), R.randint(2, 10)
    bc = (ad + db) * R.randint(1, 4)
    de = F(ad * bc, ad + db)
    if de.denominator > 4:
        return None
    pic = tri_svg(("B", "C", "A"), (str(bc), "", ""), label="triangle ABC")
    return QN("In triangle ABC, point D is on side AB and point E is on side AC so that DE is parallel to BC. AD = %d, DB = %d and BC = %d. What is the length of DE?" % (ad, db, bc), de,
              [F(db * bc, ad + db), F(ad * bc, db), bc - db], "Triangles ADE and ABC are similar. AB = %d + %d = %d, so DE = %d × %d ÷ %d = <b>%s</b>." % (
                  ad, db, ad + db, bc, ad, ad + db, N(de, True)), f=lambda z: N(z, True))


def lines_angles(G):
    sets = G.sets([(1, angles)])
    body = lesson(
        "<p>Vertical angles are equal; a linear pair adds to 180°; the angles of a triangle add to 180°; an exterior angle equals the two opposite interior angles. "
        "With parallel lines, alternate interior and corresponding angles are equal and same-side interior angles add to 180°.</p>"
        "<p>In <b>similar triangles</b>, matching sides are in the same ratio. A polygon with %s sides has interior angles that add to (%s − 2) × 180°.</p>" % (v("n"), v("n")),
        [("Angles 48° and 75° in a triangle", ["180 − 48 − 75"], "57°"),
         ("Isosceles, top angle 40°", ["(180 − 40) ÷ 2"], "70°"),
         ("AB = 6, DE = 9, BC = 8", ["scale 1.5"], "EF = 12")],
        ["Making same-side interior angles equal instead of supplementary.",
         "Matching the wrong sides of similar triangles.",
         "Using n × 180° for the angle sum of a polygon."])
    return dict(short="Lines, Angles and Triangles", title="SAT Math: Lines, Angles and Triangles",
                meta="SAT Math practice: 1000 questions on angle relationships, parallel lines, triangle angle sums, isosceles triangles, polygons and similar triangles.",
                kb="Triangles add to 180°, straight lines to 180°",
                ks="Vertical angles are equal. With parallel lines, alternate and corresponding angles are equal. Similar triangles have proportional sides.",
                std="Use concepts and theorems about congruence and similarity, angles, parallel lines and triangles to solve problems",
                body=body, sets=sets,
                faq=[("What angle facts come up most on the SAT?", "Triangle sums, linear pairs and parallel-line angles, often in a figure with an algebra expression."),
                     ("How do I use similar triangles?", "Find the scale factor from one pair of matching sides, then multiply."),
                     ("How do I find each angle of a regular polygon?", "(n − 2) × 180° ÷ n. A regular hexagon has 120° angles.")])


# ============================================================ 18. right triangles and trigonometry
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]


def trig(R, lv):
    k = pick(R, TIER(lv, ("pyth", "pyth_leg", "ratio", "ladder"), ("pyth", "ratio", "s45", "s30", "pyth_rt", "dist"), ("ratio", "comp", "s30", "s45", "rad", "pyth_rt", "dist", "ladder"),
                     ("comp", "rad", "ratio2", "s30", "pyth_rt", "ratio", "dist", "ladder")))
    if k == "dist":
        x1, y1 = nz(R, -9, 9), nz(R, -9, 9)
        a, b, c = R.choice(TRIPLES[:4])
        m = R.randint(1, 2)
        dx, dy = a * m * R.choice((1, -1)), b * m * R.choice((1, -1))
        if R.random() < 0.5:
            dx, dy = dy, dx
        if R.random() < 0.4:
            dx, dy = nz(R, -8, 8), nz(R, -8, 8)
        d2 = dx * dx + dy * dy
        f = lambda p: "(%s, %s)" % (N(p[0]), N(p[1]))
        return QS("What is the distance between the points %s and %s in the %s%s-plane?" % (f((x1, y1)), f((x1 + dx, y1 + dy)), X, Y), rt(d2),
                  [N(abs(dx) + abs(dy)), rt(abs(dx * dx - dy * dy)) if dx * dx != dy * dy else rt(d2 + 1), rt(d2 * 2), N(d2)],
                  "The horizontal distance is %d and the vertical distance is %d. Distance = √(%d² + %d²) = √%d = <b>%s</b>." % (abs(dx), abs(dy), abs(dx), abs(dy), d2, rt(d2)))
    if k == "ladder":
        a, b, c = R.choice(TRIPLES[:3])
        m = R.choice((1, 2, 3)) if c < 10 else 1
        a, b, c = a * m, b * m, c * m
        if R.random() < 0.5:
            a, b = b, a
        if R.random() < 0.5:
            return QN("A %d-foot ladder leans against a vertical wall. The bottom of the ladder is %d feet from the wall. How high up the wall does the ladder reach, in feet?" % (c, a), b,
                      [c - a, c + a, a], "The ladder is the hypotenuse: √(%d² − %d²) = √%d = <b>%d</b> feet." % (c, a, b * b, b))
        return QN("A ramp rises %d inches over a horizontal distance of %d inches. What is the length of the ramp's surface, in inches?" % (a, b), c,
                  [a + b, abs(b - a), c + 1], "The surface is the hypotenuse: √(%d² + %d²) = √%d = <b>%d</b> inches." % (a, b, c * c, c))
    if k in ("pyth", "pyth_leg"):
        a, b, c = R.choice(TRIPLES)
        m = R.randint(1, 12 if c < 20 else 4)
        a, b, c = a * m, b * m, c * m
        if R.random() < 0.5:
            a, b = b, a
        if k == "pyth":
            return QN("A right triangle has legs of length %d and %d. What is the length of the hypotenuse?" % (a, b), c, [a + b, c + 1, b + 1], "%d² + %d² = %d + %d = %d, so the hypotenuse is √%d = <b>%d</b>." % (
                a, b, a * a, b * b, c * c, c * c, c))
        return QN("The hypotenuse of a right triangle has length %d and one leg has length %d. What is the length of the other leg?" % (c, a), b, [c - a, c + a, a],
                  "%d² − %d² = %d, so the other leg is √%d = <b>%d</b>." % (c, a, b * b, b * b, b))
    if k == "pyth_rt":
        a, b = R.randint(1, 12), R.randint(1, 12)
        if isqrt(a * a + b * b) ** 2 == a * a + b * b:
            return None
        return QS("A right triangle has legs of length %d and %d. What is the length of the hypotenuse?" % (a, b), rt(a * a + b * b),
                  [N(a + b), rt(abs(a * a - b * b)) if a != b else rt(2 * a * a + 1), rt(a + b) if a + b > 1 else None, rt(a * a + b * b + 2)],
                  "%d² + %d² = %d, so the hypotenuse is <b>%s</b>." % (a, b, a * a + b * b, rt(a * a + b * b)))
    if k == "ratio":
        a, b, c = R.choice(TRIPLES)
        mm = R.randint(1, 6)
        a, b, c = a * mm, b * mm, c * mm
        f = R.choice(("sin", "cos", "tan"))
        pic = tri_svg(("A", "B", "C"), ("", "", ""), right=True, label="right triangle ABC")
        # right angle at A, AC vertical (leg), AB horizontal (leg), BC hypotenuse. angle B opposite AC.
        AC, AB = R.sample((a, b), 2)
        val = {"sin": F(AC, c), "cos": F(AB, c), "tan": F(AC, AB)}[f]
        q = "In right triangle ABC, angle A is a right angle, AB = %d, AC = %d and BC = %d. What is %s B?" % (AB, AC, c, f)
        return QN(q, val, [F(AB, c) if f != "cos" else F(AC, c), F(AB, AC), F(c, AC), F(c, AB)],
                  "%s B = %s. %s = <b>%s</b>." % (f, {"sin": "opposite ÷ hypotenuse", "cos": "adjacent ÷ hypotenuse", "tan": "opposite ÷ adjacent"}[f],
                                                  {"sin": "AC ÷ BC = %d ÷ %d" % (AC, c), "cos": "AB ÷ BC = %d ÷ %d" % (AB, c), "tan": "AC ÷ AB = %d ÷ %d" % (AC, AB)}[f], N(val)))
    if k == "ratio2":
        a, b, c = R.choice(TRIPLES)
        if R.random() < 0.5:
            a, b = b, a
        g, w = R.choice((("sin", "tan"), ("sin", "cos"), ("cos", "sin"), ("cos", "tan"), ("tan", "sin"), ("tan", "cos")))
        val = {"sin": F(a, c), "cos": F(b, c), "tan": F(a, b)}
        q = "In a right triangle, %s %s = %s, where %s is one of the acute angles. What is %s %s?" % (g, v("θ"), N(val[g]), v("θ"), w, v("θ"))
        return QN(q, val[w], [F(b, a), F(b, c) if w != "cos" else F(a, c), F(c, b), F(c, a)],
                  "Draw the triangle: opposite = %d, adjacent = %d, hypotenuse = %d (%d² + %d² = %d²). %s %s = <b>%s</b>." % (
                      a, b, c, a, b, c, w, v("θ"), N(val[w])))
    if k == "s45":
        s = R.randint(2, 40)
        if R.random() < 0.5:
            return QS("Each leg of an isosceles right triangle has length %d. What is the length of the hypotenuse?" % s, rtc(s, 2),
                      [N(2 * s), rtc(s, 3), N(s * s)], "In a 45°-45°-90° triangle, the hypotenuse is a leg × √2: <b>%s</b>." % rtc(s, 2))
        return QS("The hypotenuse of an isosceles right triangle has length %s. What is the length of each leg?" % rtc(s, 2), N(s), [rtc(s, 2), N(2 * s), rtc(s, 3)],
                  "Divide the hypotenuse by √2: %s ÷ √2 = <b>%s</b>." % (rtc(s, 2), N(s)))
    if k == "s30":
        s = R.randint(2, 30)
        w = R.choice(("hyp", "long", "short"))
        if w == "hyp":
            return QS("In a 30°-60°-90° triangle, the side opposite the 30° angle has length %d. What is the length of the hypotenuse?" % s, N(2 * s), [rtc(s, 3), rtc(s, 2), N(s * 3)],
                      "The hypotenuse is twice the shortest side: <b>%d</b>." % (2 * s))
        if w == "long":
            return QS("In a 30°-60°-90° triangle, the side opposite the 30° angle has length %d. What is the length of the side opposite the 60° angle?" % s, rtc(s, 3),
                      [N(2 * s), rtc(s, 2), rtc(2 * s, 3)], "The side opposite 60° is the shortest side × √3: <b>%s</b>." % rtc(s, 3))
        return QS("In a 30°-60°-90° triangle, the hypotenuse has length %d. What is the length of the side opposite the 30° angle?" % (2 * s), N(s), [rtc(s, 3), N(2 * s), rtc(s, 2)],
                  "The shortest side is half the hypotenuse: <b>%d</b>." % s)
    if k == "comp":
        a, b, c = R.choice(TRIPLES)
        if R.random() < 0.5:
            ang = R.randint(10, 80)
            f1, f2 = R.choice((("sin", "cos"), ("cos", "sin")))
            return QN("For an acute angle, %s(%d°) = %s(%s°). What is the value of %s?" % (f1, ang, f2, v("x"), v("x")), 90 - ang,
                      [ang, 180 - ang, 90 + ang], "The sine of an angle equals the cosine of its complement, so %s = 90 − %d = <b>%d</b>." % (v("x"), ang, 90 - ang))
        f1, f2 = R.choice((("sin", "cos"), ("cos", "sin")))
        if R.random() < 0.5:
            a, b = b, a
        return QN("In right triangle ABC, angle C is the right angle and %s A = %s. What is the value of %s B?" % (f1, N(F(a, c)), f2), F(a, c), [F(b, c), F(a, b), F(c, a)],
                  "A and B are complementary, so %s B = %s A = <b>%s</b>." % (f2, f1, N(F(a, c))))
    # rad
    deg = R.choice((15, 18, 20, 30, 36, 40, 45, 60, 72, 75, 90, 105, 120, 135, 150, 165, 180, 210, 225, 240, 270, 300, 315, 330, 360, 400, 450, 540, 720))
    r = F(deg, 180)
    rs = (PI if r == 1 else (N(r.numerator) if r.numerator != 1 else "") + PI) if r.denominator == 1 else fr((PI if r.numerator == 1 else str(r.numerator) + PI), r.denominator)
    if R.random() < 0.5:
        wr = [fr(PI, 2 if deg != 90 else 3), fr(str(deg) + PI, 360), PI if deg != 180 else "2" + PI, fr("2" + PI, 3) if deg != 120 else fr(PI, 4)]
        return QS("What is %d° in radians?" % deg, rs, wr, "Multiply by %s/180: %d × %s ÷ 180 = <b>%s</b>." % (PI, deg, PI, rs))
    return QN("An angle measures %s radians. What is its measure in degrees?" % rs, deg, [deg * 2, F(deg, 2), 180 - deg if deg < 180 else deg - 90],
              "Replace %s with 180°: <b>%d°</b>." % (PI, deg), unit="°")


def right_triangles(G):
    sets = G.sets([(1, trig)])
    body = lesson(
        "<p>In a right triangle, %s² + %s² = %s² (the hypotenuse is %s). Learn the triples 3-4-5, 5-12-13 and 8-15-17 and the special triangles: "
        "45°-45°-90° sides %s, %s, %s√2 and 30°-60°-90° sides %s, %s√3, 2%s.</p>"
        "<p>SOH-CAH-TOA: sin = opposite ÷ hypotenuse, cos = adjacent ÷ hypotenuse, tan = opposite ÷ adjacent. The sine of an angle equals the cosine of its complement. "
        "180° = %s radians.</p>" % (v("a"), v("b"), v("c"), v("c"), v("s"), v("s"), v("s"), v("s"), v("s"), v("s"), PI),
        [("Legs 9 and 12", ["81 + 144 = 225"], "15"),
         ("sin θ = 5/13, tan θ?", ["adjacent = 12"], "5/12"),
         ("sin 32° = cos x°", ["90 − 32"], "x = 58")],
        ["Using the hypotenuse as a leg in a² + b² = c².",
         "Mixing up opposite and adjacent for the angle asked about.",
         "Writing the long leg of a 30-60-90 triangle as 2s instead of s√3."])
    return dict(short="Right Triangles and Trigonometry", title="SAT Math: Right Triangles and Trigonometry",
                meta="SAT Math practice: 1000 questions on the Pythagorean theorem, special right triangles, sine, cosine and tangent, complementary angles and radians.",
                kb="SOH-CAH-TOA and the special triangles",
                ks="a² + b² = c². 45-45-90: s, s, s√2. 30-60-90: s, s√3, 2s. sin x = cos(90° − x). 180° = π radians.",
                std="Solve problems using the Pythagorean theorem, special right triangles, right triangle trigonometry and radian measure",
                body=body, sets=sets,
                faq=[("Are the special right triangles on the reference sheet?", "Yes, but knowing them by heart makes these questions much faster."),
                     ("Why is sin x equal to cos(90° − x)?", "The side opposite one acute angle is adjacent to the other, and the two acute angles add to 90°."),
                     ("How do I convert degrees to radians?", "Multiply by π/180. For example 60° is π/3.")])


# ============================================================ 19. circles
def circ(R, lv):
    k = pick(R, TIER(lv, ("circum", "area", "eq_read"), ("arc", "sector", "eq_read", "inscribed", "circum"), ("arc", "sector", "eq_cs", "inscribed", "tangent", "radarc"),
                     ("eq_cs", "radarc", "tangent", "sector", "point", "arc")))
    if k == "circum":
        r = R.randint(2, 20)
        return QS("A circle has a radius of %d meters. What is its circumference, in meters?" % r, pi(2 * r), [pi(r * r), pi(r), pi(4 * r)],
                  "Circumference = 2%s%s = 2 × %s × %d = <b>%s</b> meters." % (PI, v("r"), PI, r, pi(2 * r)))
    if k == "area":
        c = R.randint(2, 20) * 2
        r = c // 2
        return QS("A circle has a circumference of %s inches. What is its area, in square inches?" % pi(c), pi(r * r), [pi(c * c), pi(c), pi(2 * r * r)],
                  "2%s%s = %s, so %s = %d. Area = %s × %d² = <b>%s</b> square inches." % (PI, v("r"), pi(c), v("r"), r, PI, r, pi(r * r)))
    if k == "arc":
        r = R.randint(2, 18)
        th = R.choice((30, 40, 45, 60, 72, 90, 120, 135, 150, 210, 240, 270, 300))
        L = F(th, 360) * 2 * r
        return QS("A circle has a radius of %d centimeters. What is the length of an arc with a central angle of %d°?" % (r, th), pi(L),
                  [pi(F(th, 360) * r * r), pi(F(th, 180) * 2 * r), pi(F(th, 360) * r)], "Arc length = (%d ÷ 360) × 2%s(%d) = <b>%s</b> centimeters." % (th, PI, r, pi(L)))
    if k == "sector":
        r = R.randint(2, 15)
        th = R.choice((30, 40, 45, 60, 72, 90, 120, 135, 150, 180, 240, 270))
        A = F(th, 360) * r * r
        return QS("A circle has a radius of %d feet. What is the area of a sector with a central angle of %d°?" % (r, th), pi(A),
                  [pi(F(th, 360) * 2 * r), pi(r * r), pi(F(th, 180) * r * r)], "Sector area = (%d ÷ 360) × %s(%d²) = <b>%s</b> square feet." % (th, PI, r, pi(A)))
    if k == "inscribed":
        c = R.randint(20, 170) * 2 // 2
        if c % 2:
            c += 1
        if R.random() < 0.5:
            return QN("In a circle, a central angle and an inscribed angle intercept the same arc. The central angle measures %d°. What is the measure of the inscribed angle?" % c, c // 2,
                      [c, 2 * c, 180 - c], "An inscribed angle is half the central angle on the same arc: %d ÷ 2 = <b>%d°</b>." % (c, c // 2), unit="°")
        return QN("An inscribed angle in a circle measures %d°. What is the measure of the arc it intercepts?" % (c // 2), c, [c // 2, 180 - c // 2, 360 - c],
                  "The intercepted arc is twice the inscribed angle: <b>%d°</b>." % c, unit="°")
    if k == "eq_read":
        h, kk, r = nz(R, -9, 9), nz(R, -9, 9), R.randint(2, 12)
        eq = "(%s)² + (%s)² = %d" % (lin(h), lin(kk, Y), r * r)
        f = lambda p: "(%s, %s)" % (N(p[0]), N(p[1]))
        if R.random() < 0.5:
            return QS("What is the center of the circle with equation %s?" % eq, f((h, kk)), [f((-h, -kk)), f((kk, h)) if kk != h else f((h, -kk)), f((-h, kk)), f((h, -kk))],
                      "In (%s − %s)² + (%s − %s)² = %s², the center is (%s, %s). Watch the signs: <b>%s</b>." % (X, v("h"), Y, v("k"), v("r"), v("h"), v("k"), f((h, kk))))
        return QN("What is the radius of the circle with equation %s?" % eq, r, [r * r, 2 * r, r + 1], "The right side is %s² = %d, so %s = <b>%d</b>." % (v("r"), r * r, v("r"), r))
    if k == "eq_cs":
        h, kk, r = nz(R, -8, 8), nz(R, -8, 8), R.randint(2, 10)
        c = h * h + kk * kk - r * r
        eq = "%s = 0" % E((1, X + "²"), (1, Y + "²"), (-2 * h, X), (-2 * kk, Y), (c, ""))
        return QN("The equation of a circle in the %s%s-plane is %s. What is the radius of the circle?" % (X, Y, eq), r, [r * r, abs(c) if abs(c) != r else r + 2, r + 1],
                  "Complete the square: (%s)² + (%s)² = %d + %d %s %s = %d. The radius is √%d = <b>%d</b>." % (lin(h), lin(kk, Y), h * h, kk * kk, MI if c > 0 else "+", N(abs(c)), r * r, r * r, r))
    if k == "tangent":
        a, b, c = R.choice(TRIPLES)
        m = R.randint(1, 3)
        a, b, c = a * m, b * m, c * m
        return QN("A line is tangent to a circle with center O at point T. The radius OT is %d and point P on the tangent line is %d from O. What is the length of PT?" % (a, c), b,
                  [c - a, c + a, a], "A tangent is perpendicular to the radius, so OTP is a right triangle: PT = √(%d² − %d²) = <b>%d</b>." % (c, a, b))
    if k == "radarc":
        r = R.randint(2, 15)
        th = R.choice((F(1, 2), F(1, 3), F(1, 4), F(2, 3), F(3, 4), F(5, 6), F(1), F(3, 2)))
        L = r * th
        ths = (PI if th == 1 else fr(PI if th.numerator == 1 else str(th.numerator) + PI, th.denominator))
        return QS("A circle has a radius of %d. What is the length of an arc with a central angle of %s radians?" % (r, ths), pi(L),
                  [pi(r * th * r), pi(2 * r * th), pi(th)], "With the angle in radians, arc length = %s%s = %d × %s = <b>%s</b>." % (v("r"), v("θ"), r, ths, pi(L)))
    # point on circle
    h, kk = nz(R, -6, 6), nz(R, -6, 6)
    a, b, c = R.choice(TRIPLES[:3])
    eq = "(%s)² + (%s)² = %d" % (lin(h), lin(kk, Y), c * c)
    pt = (h + a, kk + b)
    f = lambda p: "(%s, %s)" % (N(p[0]), N(p[1]))
    wr = [f((h + a, kk + a)), f((h + c, kk + c)), f((a, b)) if (a, b) != pt else f((a + 1, b)), f((h + b + 1, kk + a))]
    return QS("Which point lies on the circle %s?" % eq, f(pt), wr, "(%s − %s)² + (%s − %s)² = %d² + %d² = %d. So <b>%s</b> is on the circle." % (
        N(pt[0]), P(h), N(pt[1]), P(kk), a, b, c * c, f(pt)))


def circles(G):
    sets = G.sets([(1, circ)])
    body = lesson(
        "<p>Circumference = 2%s%s, area = %s%s². An arc or a sector is a fraction of the whole circle: (central angle ÷ 360°) × circumference or area. "
        "With radians, arc length = %s%s. An inscribed angle is half the central angle on the same arc, and a tangent is perpendicular to the radius at the point of contact.</p>"
        "<p>The circle (%s − %s)² + (%s − %s)² = %s² has center (%s, %s) and radius %s. If the equation is expanded, complete the square to find them.</p>" % (
            PI, v("r"), PI, v("r"), v("r"), v("θ"), X, v("h"), Y, v("k"), v("r"), v("h"), v("k"), v("r")),
        [("Arc, r = 9, 120°", ["(120 ÷ 360) × 18π"], "6π"),
         ("(x + 2)² + (y − 5)² = 49", ["center (−2, 5)"], "radius 7"),
         ("x² + y² − 6x + 4y = 12", ["(x − 3)² + (y + 2)² = 25"], "radius 5")],
        ["Reading the center of (x + 2)² + … as (2, …) instead of (−2, …).",
         "Giving r² as the radius.",
         "Using the diameter in the area formula."])
    return dict(short="Circles", title="SAT Math: Circles (Arcs, Sectors and Equations)",
                meta="SAT Math practice: 1000 questions on circles: circumference, area, arc length, sectors, inscribed angles, tangents, radians and equations of circles.",
                kb="An arc is a fraction of the whole circle",
                ks="Arc = (angle ÷ 360°) × 2πr; sector = (angle ÷ 360°) × πr². (x − h)² + (y − k)² = r²: center (h, k), radius r.",
                std="Solve problems using circle theorems, arc length, sector area, radians and the equation of a circle in the xy-plane",
                body=body, sets=sets,
                faq=[("How do I find the center from the equation of a circle?", "Change the signs inside the brackets: (x − 3)² + (y + 4)² = 16 has center (3, −4)."),
                     ("What if the circle equation is not in standard form?", "Complete the square for x and for y, then read the center and radius."),
                     ("How is arc length found in radians?", "Multiply the radius by the angle: s = rθ.")])


UNITS = [("area-and-volume", 16, area_volume, GEO, "Area and volume"),
         ("lines-angles-and-triangles", 17, lines_angles, GEO, "Lines, angles, and triangles"),
         ("right-triangles-and-trigonometry", 18, right_triangles, GEO, "Right triangles and trigonometry"),
         ("circles", 19, circles, GEO, "Circles")]
