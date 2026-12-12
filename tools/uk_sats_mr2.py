# -*- coding: utf-8 -*-
"""KS2 SATs Papers 2 and 3 (reasoning), part 2: measurement, geometry, position and direction, statistics.
New SATs-style question kinds (with diagrams) are mixed with the 11+ question makers (kept to the KS2 content only)."""
import math
from fractions import Fraction as Fr
from sci_common import lesson, bar_chart, pie
from uk_11p_ma import TIER
from uk_11p_vr import mcq
from uk_sats_ar import ds, W
from uk_sats_mr import grab, money, NAMES, he
import uk_11p_ma2 as M2

INK, GRID, PT, LINE2 = "#2b2b2b", "#d6d6d6", "#c0392b", "#1f6fb2"
FONT = "Arial, Helvetica, sans-serif"


def svg(w, h, body, label):
    return ("<svg data-pf='lg' xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d' width='%d' height='%d' role='img' aria-label='%s'>"
            "<g font-family='%s'>%s</g></svg>" % (w, h, w, h, label, FONT, body))


def tx(x, y, s, size=13, anchor="middle", weight=400, col=INK):
    return "<text x='%g' y='%g' font-size='%d' font-weight='%d' fill='%s' text-anchor='%s'>%s</text>" % (x, y, size, weight, col, anchor, s)


def ln(x1, y1, x2, y2, col=INK, w=1.5, dash=""):
    d = " stroke-dasharray='%s'" % dash if dash else ""
    return "<line x1='%g' y1='%g' x2='%g' y2='%g' stroke='%s' stroke-width='%g'%s/>" % (x1, y1, x2, y2, col, w, d)


def neg(n):
    return ("−%d" % -n) if n < 0 else "%d" % n


def pt(x, y):
    return "(%s, %s)" % (neg(x), neg(y))


# ============================================================ 7. measures and conversions
MU = [("km", "m", 1000), ("m", "cm", 100), ("cm", "mm", 10), ("kg", "g", 1000), ("l", "ml", 1000)]


def meas_new(R, lv):
    k = R.choice(TIER(lv, ("dec", "miles", "order"), ("dec", "miles", "order", "cut", "mix"), ("cut", "mix", "dur", "miles", "dec"),
                      ("cut", "mix", "dur", "order")))
    if k == "dec":
        big, small, f = R.choice(MU)
        n = Fr(R.randint(1, 99 if f == 10 else 999), 1000 if f == 1000 else 100 if f == 100 else 10) * TIER(lv, 1, 1, 10, 10)
        n = Fr(R.randint(1, 9 * f), f) if R.random() < 0.5 else n
        v = n * f
        if v.denominator != 1 or n == int(n):
            return None
        if R.random() < 0.5:
            return mcq("How many %s are in %s %s?" % (small, ds(n), big), "%s %s" % (ds(v), small), ["%s %s" % (x, small) for x in W([v * 10, v / 10, n * (100 if f == 1000 else 1000)])],
                       "1 %s = %s %s, so multiply by %s: %s × %s = <b>%s %s</b>." % (big, ds(f), small, ds(f), ds(n), ds(f), ds(v), small))
        return mcq("Write %s %s in %s." % (ds(v), small, big), "%s %s" % (ds(n), big), ["%s %s" % (x, big) for x in W([n * 10, n / 10, v])],
                   "There are %s %s in 1 %s, so divide by %s: %s ÷ %s = <b>%s %s</b>." % (ds(f), small, big, ds(f), ds(v), ds(f), ds(n), big))
    if k == "miles":
        m = R.choice((5, 10, 15, 20, 25, 30, 40, 45, 50, 60, 75, 100))
        km = m * 8 // 5
        if R.random() < 0.5:
            return mcq("5 miles is about 8 km. About how many km is %d miles?" % m, "%d km" % km, ["%d km" % x for x in (m * 5 // 8 if m % 8 == 0 else m + 3, m * 8, km + 8, m + 8, km - 5)],
                       "%d miles is %d lots of 5 miles, so it is %d × 8 = <b>%d km</b>." % (m, m // 5, m // 5, km))
        return mcq("5 miles is about 8 km. About how many miles is %d km?" % km, "%d miles" % m, ["%d miles" % x for x in (km * 8 // 5, km - 3, m + 5, km * 5, m - 5)],
                   "%d km is %d lots of 8 km, so it is %d × 5 = <b>%d miles</b>." % (km, km // 8, km // 8, m))
    if k == "order":
        big, small, f = R.choice([u for u in MU if u[2] == 1000])
        base = R.randint(1, 4)
        vals = set()
        while len(vals) < 4:
            vals.add(base * f + R.choice((-1, 1)) * R.randint(5, 900) * R.choice((1, 1, 10 // 10)))
        vals = sorted(v for v in vals if v > 0)
        if len(vals) < 4:
            return None
        shown = []
        for i, v in enumerate(vals):
            shown.append((v, "%s %s" % (ds(Fr(v, f)), big) if i % 2 == 0 else "%s %s" % (ds(v), small)))
        R.shuffle(shown)
        mx = max(shown)[1]
        mn = min(shown)[1]
        want = R.choice(("heaviest" if big == "kg" else "longest" if big == "km" else "greatest", "lightest" if big == "kg" else "shortest" if big == "km" else "smallest"))
        ans = mx if want in ("heaviest", "longest", "greatest") else mn
        opts = [s for _, s in shown if s != ans]
        return mcq("Which is the %s? %s" % (want, ", ".join(s for _, s in shown)), ans, opts,
                   "Change them all to %s: %s. The %s is <b>%s</b>." % (small, ", ".join("%s %s" % (ds(v), small) for v, _ in sorted(shown)), want, ans))
    if k == "cut":
        whole_cm = R.choice((150, 200, 240, 250, 300, 320, 360, 400, 450, 480, 500, 600))
        piece = R.choice([p for p in (15, 20, 25, 30, 35, 40, 45, 60, 75, 80) if whole_cm % p != 0 or R.random() < 0.4])
        n, left = divmod(whole_cm, piece)
        thing = R.choice(("ribbon", "rope", "string", "wood"))
        return mcq("A piece of %s is %s m long. It is cut into as many pieces of %d cm as possible. How many pieces are there?" % (thing, ds(Fr(whole_cm, 100)), piece),
                   str(n), W([n + 1, whole_cm // 10 // piece if whole_cm // 10 // piece != n else n - 1, n * 10, n - 1]),
                   "%s m = %d cm. %d ÷ %d = %d%s, so there are <b>%d</b> whole pieces." % (ds(Fr(whole_cm, 100)), whole_cm, whole_cm, piece, n,
                                                                                    " remainder %d" % left if left else "", n))
    if k == "mix":
        big, small, f = R.choice([u for u in MU if u[2] in (1000, 100)])
        a = R.randint(11, 49) * TIER(lv, 1, 10, 10, 10) if f == 1000 else R.randint(11, 99)
        b = Fr(R.randint(11, 95), 10)
        tot = b * f + a
        if tot.denominator != 1:
            return None
        Q = {"l": ("%s holds %s l of water. %d ml more is poured in. How much water is in it now, in ml?" % (R.choice(("A jug", "A bottle", "A tank", "A bucket")), ds(b), a)),
             "kg": ("A %s weighs %s kg. %d g more %s added. How heavy is it now, in g?" % (R.choice(("bag of potatoes", "box of apples", "sack of flour")), ds(b), a,
                                                                                         "is")),
             "km": ("A walk is %s km long. The route is made %d m longer. How long is it now, in m?" % (ds(b), a)),
             "m": ("A path is %s m long. It is made %d cm longer. How long is it now, in cm?" % (ds(b), a))}[big]
        return mcq(Q, "%s %s" % (ds(tot), small), ["%s %s" % (x, small) for x in W([b + a, b * 10 + a, b * f * 10 + a, tot + a])],
                   "%s %s = %s %s. Then %s + %d = <b>%s %s</b>." % (ds(b), big, ds(b * f), small, ds(b * f), a, ds(tot), small))
    if k == "dur":
        st = R.randint(6 * 12, 20 * 12) * 5
        d = R.randint(25, 250)
        en = st + d
        if en >= 24 * 60:
            return None
        h = lambda m: "%02d:%02d" % (m // 60, m % 60)
        hrs, mins = divmod(d, 60)
        def HM(a, b):
            ps = []
            if a:
                ps.append("%d hour%s" % (a, "" if a == 1 else "s"))
            if b or not a:
                ps.append("%d minute%s" % (b, "" if b == 1 else "s"))
            return " ".join(ps)
        ans = HM(hrs, mins)
        wr = [HM(hrs + 1, mins), "%d minutes" % (hrs * 100 + mins), HM(hrs, (mins + 40) % 60 if mins else 40), HM(max(hrs - 1, 1), mins + 5 if mins < 55 else 15)]
        tdiff = (en // 60 * 100 + en % 60) - (st // 60 * 100 + st % 60)
        wr.insert(0, "%d minutes" % tdiff if tdiff != d else "%d minutes" % (d + 10))
        return mcq("A coach leaves at %s and arrives at %s. How long is the journey?" % (h(st), h(en)), ans, wr,
                   "Count on from %s to %s: that is %d minutes, which is <b>%s</b>. (Do not subtract the times like ordinary numbers: an hour has 60 minutes, not 100.)" % (h(st), h(en), d, ans))
    return None


def measures(G):
    old = grab(M2.measures, avoid=r"speed|km per hour|travels")
    sets = G.sets([(2, old), (3, meas_new)])
    body = lesson(
        "<p>Learn the metric facts: 1 km = 1,000 m, 1 m = 100 cm, 1 cm = 10 mm, 1 kg = 1,000 g, 1 l = 1,000 ml. To change to a <b>smaller</b> unit, "
        "multiply; to change to a <b>bigger</b> unit, divide. 5 miles is about 8 km.</p>"
        "<p>For time, remember there are 60 minutes in an hour. Count on to find how long something takes, and use the 24-hour clock carefully.</p>",
        [("How many g are in 2.35 kg?", ["1 kg = 1,000 g.", "2.35 × 1,000 = 2,350."], "2,350 g"),
         ("A coach leaves at 09:45 and arrives at 11:20", ["09:45 to 10:00 is 15 minutes.", "10:00 to 11:20 is 1 hour 20 minutes."], "1 hour 35 minutes")],
        ["Multiplying when you should divide (a smaller number of a bigger unit).",
         "Moving the digits the wrong number of places for kg ↔ g (3 places, not 2).",
         "Subtracting times as if an hour had 100 minutes."])
    return dict(short="Measures and Conversions", title="KS2 SATs Reasoning: Measures, Conversions and Time",
                meta="KS2 SATs maths reasoning practice: 1000 questions on converting units of length, mass and capacity, miles and kilometres, and time, with explained answers.",
                kb="Smaller unit: multiply. Bigger unit: divide",
                ks="Learn 1 km = 1,000 m, 1 kg = 1,000 g, 1 l = 1,000 ml, 1 m = 100 cm. 5 miles is about 8 km. An hour has 60 minutes.",
                std="Convert between standard units of length, mass, volume and time using decimal notation; convert between miles and kilometres; solve problems involving units of measure",
                body=body, sets=sets,
                faq=[("How do I remember which way to convert?", "If the unit gets smaller, you need more of them, so multiply. 3 kg is 3,000 g."),
                     ("Do I need to know imperial units?", "Yes, roughly: 5 miles ≈ 8 km, 1 inch ≈ 2.5 cm and 1 pound ≈ 0.45 kg. The test usually gives the fact you need."),
                     ("Why can't I subtract 09:45 from 11:20?", "Times use 60 minutes in an hour, so 11:20 − 09:45 is not 175 minutes. Count on instead: 1 hour 35 minutes.")])


# ============================================================ 8. perimeter, area and volume
def rect_svg(w, h, cut=None, unit="cm"):
    """rectilinear shape: w x h rectangle, cut = (cw, ch) taken from the top-right corner, labels on every side"""
    sc = min(240.0 / w, 200.0 / h)
    X = lambda v: 40 + v * sc
    Y = lambda v: 20 + (h - v) * sc
    if cut:
        cw, ch = cut
        pts = [(0, 0), (w, 0), (w, h - ch), (w - cw, h - ch), (w - cw, h), (0, h)]
    else:
        pts = [(0, 0), (w, 0), (w, h), (0, h)]
    d = " ".join("%s%g %g" % ("M" if i == 0 else "L", X(x), Y(y)) for i, (x, y) in enumerate(pts)) + " Z"
    s = ["<path d='%s' fill='#e8f2fb' stroke='%s' stroke-width='2'/>" % (d, INK)]
    labs = []
    if cut:
        cw, ch = cut
        labs = [((0, 0), (w, 0), w, "b"), ((w, 0), (w, h - ch), h - ch, "r"), ((w, h - ch), (w - cw, h - ch), cw, "b"),
                ((w - cw, h - ch), (w - cw, h), ch, "r"), ((w - cw, h), (0, h), w - cw, "t"), ((0, h), (0, 0), h, "l")]
    else:
        labs = [((0, 0), (w, 0), w, "b"), ((w, 0), (w, h), h, "r")]
    for (x1, y1), (x2, y2), v, side in labs:
        mx, my = (X(x1) + X(x2)) / 2, (Y(y1) + Y(y2)) / 2
        dx, dy, an = {"b": (0, 17, "middle"), "t": (0, -7, "middle"), "r": (6, 5, "start"), "l": (-6, 5, "end")}[side]
        s.append(tx(mx + dx, my + dy, "%d %s" % (v, unit), 13, an))
    W_ = int(X(w) + 70)
    H_ = int(Y(0) + 26)
    return svg(W_, H_, "".join(s), "shape with side lengths")


def tri_svg(b, hgt, off):
    sc = min(200.0 / max(b, off + 1, b - off), 130.0 / hgt)
    x0, y0 = 50, 20 + hgt * sc
    A, B, C = (x0, y0), (x0 + b * sc, y0), (x0 + off * sc, y0 - hgt * sc)
    s = ["<path d='M%g %g L%g %g L%g %g Z' fill='#e8f2fb' stroke='%s' stroke-width='2'/>" % (A + B + C + (INK,)),
         ln(C[0], C[1], C[0], y0, INK, 1.2, "5 4"),
         "<path d='M%g %g h8 v-8 h-8' fill='none' stroke='%s' stroke-width='1.2'/>" % (C[0], y0, INK),
         tx((A[0] + B[0]) / 2, y0 + 18, "%d cm" % b), tx(C[0] + 6, (C[1] + y0) / 2 + 4, "%d cm" % hgt, 13, "start") if off * 2 <= b else tx(C[0] - 6, (C[1] + y0) / 2 + 4, "%d cm" % hgt, 13, "end")]
    lo = min(A[0], C[0])
    if lo < 50:
        return None
    return svg(int(max(B[0], C[0]) + 70), int(y0 + 26), "".join(s), "triangle with base and perpendicular height")


def area_new(R, lv):
    k = R.choice(TIER(lv, ("rect", "lshape", "cubes"), ("tri", "lshape", "para", "cuboid"), ("tri", "lshape", "para", "cuboid", "same", "back"),
                      ("lshape", "tri", "same", "back", "cuboid")))
    if k == "rect":
        w, h = R.randint(3, 15), R.randint(2, 12)
        if w == h:
            return None
        area = R.random() < 0.5
        ans = w * h if area else 2 * (w + h)
        it = mcq("What is the %s of this rectangle?<br>%s" % ("area" if area else "perimeter", rect_svg(w, h)), "%d %s" % (ans, "cm²" if area else "cm"),
                 ["%d %s" % (x, "cm²" if area else "cm") for x in ((2 * (w + h)) if area else w * h, w + h, ans + w, ans * 2)],
                 ("Area = length × width = %d × %d = <b>%d cm²</b>." % (w, h, w * h)) if area else
                 "Perimeter = %d + %d + %d + %d = <b>%d cm</b>." % (w, h, w, h, ans))
        if it:
            it["key"] = "%d,%d" % (w, h)
        return it
    if k == "lshape":
        w, h = R.randint(6, 16), R.randint(5, 14)
        cw, ch = R.randint(2, w - 2), R.randint(2, h - 2)
        area = R.random() < 0.6
        A = w * h - cw * ch
        P = 2 * (w + h)
        ans = A if area else P
        u = "cm²" if area else "cm"
        wr = [w * h, A + cw * ch // 2, P, A - cw] if area else [P - 2 * cw, P - cw - ch, A, P + cw]
        it = mcq("What is the %s of this shape?<br>%s" % ("area" if area else "perimeter", rect_svg(w, h, (cw, ch))), "%d %s" % (ans, u), ["%d %s" % (x, u) for x in wr],
                 ("Split it into two rectangles, or take the missing corner away: %d × %d − %d × %d = %d − %d = <b>%d cm²</b>." % (w, h, cw, ch, w * h, cw * ch, A)) if area else
                 "Add all six sides: %d + %d + %d + %d + %d + %d = <b>%d cm</b>. (It is the same as the perimeter of the whole %d × %d rectangle.)" % (w, h - ch, cw, ch, w - cw, h, P, w, h))
        if it:
            it["key"] = "%d,%d,%d,%d" % (w, h, cw, ch)
        return it
    if k == "tri":
        b, hgt = R.randint(4, 16), R.randint(3, 12)
        if b * hgt % 2:
            return None
        off = R.randint(1, b - 1)
        pic = tri_svg(b, hgt, off)
        if not pic:
            return None
        ans = b * hgt // 2
        it = mcq("What is the area of this triangle?<br>%s" % pic, "%d cm²" % ans, ["%d cm²" % x for x in (b * hgt, b + hgt, ans + b, 2 * (b + hgt))],
                 "Area of a triangle = ½ × base × perpendicular height = ½ × %d × %d = <b>%d cm²</b>." % (b, hgt, ans))
        if it:
            it["key"] = "%d,%d,%d" % (b, hgt, off)
        return it
    if k == "para":
        b, hgt, sl = R.randint(5, 16), R.randint(3, 10), 0
        sl = hgt + R.randint(1, 4)
        ans = b * hgt
        return mcq("A parallelogram has a base of %d cm, a sloping side of %d cm and a perpendicular height of %d cm. What is its area?" % (b, sl, hgt), "%d cm²" % ans,
                   ["%d cm²" % x for x in (b * sl, ans // 2 if ans % 2 == 0 else ans + 1, 2 * (b + sl), b * hgt * sl)],
                   "Area of a parallelogram = base × perpendicular height = %d × %d = <b>%d cm²</b>. The sloping side is not used." % (b, hgt, ans))
    if k == "cubes":
        a, b, c = R.randint(2, 6), R.randint(2, 6), R.randint(2, 5)
        ans = a * b * c
        return mcq("A box is %d cubes long, %d cubes wide and %d cubes tall. How many cubes are there altogether?" % (a, b, c), str(ans),
                   W([a * b + c, a + b + c, 2 * (a * b + b * c + a * c), ans + a * b]),
                   "One layer has %d × %d = %d cubes. There are %d layers: %d × %d = <b>%d</b>." % (a, b, a * b, c, a * b, c, ans))
    if k == "cuboid":
        a, b, c = R.randint(2, 15), R.randint(2, 10), R.randint(2, 8)
        unit = R.choice(("cm", "m"))
        if R.random() < 0.5:
            ans = a * b * c
            return mcq("A cuboid is %d %s long, %d %s wide and %d %s high. What is its volume?" % (a, unit, b, unit, c, unit), "%s %s³" % (ds(ans), unit),
                       ["%s %s³" % (ds(x), unit) for x in (a * b + c, a + b + c, 2 * (a * b + b * c + a * c), a * b)],
                       "Volume = length × width × height = %d × %d × %d = <b>%s %s³</b>." % (a, b, c, ds(ans), unit))
        v = a * b * c
        return mcq("A cuboid has a volume of %s cm³. It is %d cm long and %d cm wide. How high is it?" % (ds(v), a, b), "%d cm" % c,
                   ["%d cm" % x for x in (v // a, v - a * b, c + 2, v // (a + b) if v % (a + b) == 0 else c * 2)],
                   "Length × width = %d × %d = %d. Height = %s ÷ %d = <b>%d cm</b>." % (a, b, a * b, ds(v), a * b, c))
    if k == "same":
        A = R.choice((12, 16, 18, 20, 24, 30, 36))
        pairs = [(x, A // x) for x in range(1, int(A ** 0.5) + 1) if A % x == 0]
        x, y = R.choice(pairs)
        P = 2 * (x + y)
        q = "A rectangle has an area of %d cm². Its sides are whole numbers of centimetres. Which of these could be its perimeter?" % A
        other = [2 * (a + b) for a in range(1, 20) for b in range(a, 20) if a * b != A]
        other = [p for p in other if p not in [2 * (a + b) for a, b in pairs]]
        R.shuffle(other)
        it = mcq(q, "%d cm" % P, ["%d cm" % p for p in sorted(set(other[:6]))[:4]],
                 "%d = %d × %d, so the sides could be %d cm and %d cm. Perimeter = 2 × (%d + %d) = <b>%d cm</b>. Shapes with the same area can have different perimeters." % (A, x, y, x, y, x, y, P))
        if it:
            it["key"] = "%d,%d" % (x, y)
        return it
    if k == "back":
        side = R.randint(3, 15)
        P = 4 * side
        return mcq("A square has a perimeter of %d cm. What is its area?" % P, "%d cm²" % (side * side),
                   ["%d cm²" % x for x in (P * P // 16 + side, P, (P // 2) ** 2 if P < 40 else side * 2, side * 4 + 1)],
                   "Each side is %d ÷ 4 = %d cm. Area = %d × %d = <b>%d cm²</b>." % (P, side, side, side, side * side))
    return None


def areas(G):
    old = grab(M2.shapes_area, avoid=r"π|circle|surface")
    sets = G.sets([(2, old), (3, area_new)])
    body = lesson(
        "<p><b>Perimeter</b> is the distance all the way round (add the sides, in cm). <b>Area</b> is the space inside (in cm²). "
        "Rectangle: length × width. Triangle: ½ × base × perpendicular height. Parallelogram: base × perpendicular height.</p>"
        "<p><b>Volume</b> is the space inside a 3D shape (in cm³): cuboid = length × width × height. For L-shapes, split into rectangles first.</p>",
        [("Triangle: base 10 cm, height 6 cm", ["½ × 10 × 6", "= 30"], "30 cm²"),
         ("Cuboid 5 cm × 4 cm × 3 cm", ["5 × 4 = 20 for one layer", "20 × 3 = 60"], "60 cm³")],
        ["Mixing up area and perimeter.",
         "Forgetting the ½ for a triangle, or using the sloping side instead of the perpendicular height.",
         "Missing sides of an L-shape when finding the perimeter."])
    return dict(short="Perimeter, Area and Volume", title="KS2 SATs Reasoning: Perimeter, Area and Volume",
                meta="KS2 SATs maths reasoning practice: 1000 questions on perimeter, area of rectangles, triangles, parallelograms and L-shapes, and volume of cuboids, with diagrams.",
                kb="Area inside, perimeter round, volume fills",
                ks="Rectangle: l × w. Triangle: ½ × b × h. Parallelogram: b × h. Cuboid: l × w × h. Use cm, cm² and cm³ correctly.",
                std="Calculate the area of parallelograms and triangles and the volume of cuboids; recognise that shapes with the same areas can have different perimeters",
                body=body, sets=sets,
                faq=[("Why does a triangle's area have a ½?", "A triangle is exactly half of a parallelogram (or rectangle) with the same base and height."),
                     ("What is perpendicular height?", "The height measured at a right angle to the base, not the sloping side."),
                     ("Which units do I use?", "cm for perimeter, cm² for area and cm³ for volume (or m, m² and m³).")])


# ============================================================ 9. angles
POLY = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 8: "octagon", 9: "nonagon", 10: "decagon"}


def ang_new(R, lv):
    k = R.choice(TIER(lv, ("line", "point", "kind"), ("vert", "point", "tri", "kind"), ("vert", "reg", "sum", "iso", "x"), ("reg", "sum", "x", "iso", "vert")))
    if k == "kind":
        a = R.choice((R.randint(10, 85), R.randint(95, 175), R.randint(185, 355), 90, 180))
        name = "an acute angle" if a < 90 else "a right angle" if a == 90 else "an obtuse angle" if a < 180 else "a straight line" if a == 180 else "a reflex angle"
        return mcq("What kind of angle is %d°?" % a, name, [x for x in ("an acute angle", "an obtuse angle", "a reflex angle", "a right angle") if x != name],
                   "Acute: less than 90°. Right: 90°. Obtuse: between 90° and 180°. Reflex: more than 180°. So %d° is <b>%s</b>." % (a, name))
    if k == "line":
        a = R.randint(15, 165)
        return mcq("Angles on a straight line: one angle is %d°. What is the other?" % a, "%d°" % (180 - a), ["%d°" % x for x in (360 - a, 90 - a if a < 90 else a - 90, 180 + a, 170 - a)],
                   "Angles on a straight line add up to 180°: 180° − %d° = <b>%d°</b>." % (a, 180 - a))
    if k == "point":
        n = R.choice((2, 3))
        xs = [R.randint(40, 150) for _ in range(n)]
        rest = 360 - sum(xs)
        if rest <= 10:
            return None
        return mcq("Angles around a point: %s and one more angle. What is the missing angle?" % ", ".join("%d°" % x for x in xs), "%d°" % rest,
                   ["%d°" % x for x in (180 - sum(xs) if sum(xs) < 170 else rest + 10, rest - 10, 360 - xs[0], rest + 90)],
                   "Angles around a point add up to 360°: 360° − %d° = <b>%d°</b>." % (sum(xs), rest))
    if k == "vert":
        a = R.randint(25, 155)
        pick = R.choice(("opp", "adj"))
        ans = a if pick == "opp" else 180 - a
        return mcq("Two straight lines cross. One of the angles is %d°. What is the angle %s it?" % (a, "vertically opposite" if pick == "opp" else "next to (on the same straight line as)"),
                   "%d°" % ans, ["%d°" % x for x in (180 - ans, 360 - a, 90 - a if a < 90 else a - 90, ans + 10)],
                   ("Vertically opposite angles are equal, so it is <b>%d°</b>." % a) if pick == "opp" else
                   "The two angles make a straight line, so 180° − %d° = <b>%d°</b>." % (a, ans))
    if k == "tri":
        a, b = R.randint(25, 100), R.randint(20, 100)
        c = 180 - a - b
        if c < 10:
            return None
        return mcq("Two angles in a triangle are %d° and %d°. What is the third angle?" % (a, b), "%d°" % c,
                   ["%d°" % x for x in (360 - a - b, c + 10, 90 - c if c < 90 else c - 90, a + b)],
                   "Angles in a triangle add up to 180°: 180° − %d° − %d° = <b>%d°</b>." % (a, b, c))
    if k == "iso":
        top = R.randint(20, 140)
        if top % 2:
            return None
        base = (180 - top) // 2
        if R.random() < 0.5:
            return mcq("An isosceles triangle has one angle of %d° between its two equal sides. What size is each of the other two angles?" % top, "%d°" % base,
                       ["%d°" % x for x in (180 - top, top, 90 - top // 2 + 10, (360 - top) // 2)],
                       "The other two angles are equal. 180° − %d° = %d°, then %d° ÷ 2 = <b>%d°</b>." % (top, 180 - top, 180 - top, base))
        return mcq("An isosceles triangle has two equal angles of %d°. What is the third angle?" % base, "%d°" % top,
                   ["%d°" % x for x in (180 - base, base, 360 - 2 * base, top + 10)],
                   "180° − %d° − %d° = <b>%d°</b>." % (base, base, top))
    if k == "reg":
        n = R.choice((5, 6, 8, 9, 10))
        ang = 180 * (n - 2) // n
        return mcq("What is the size of each angle inside a regular %s?" % POLY[n], "%d°" % ang,
                   ["%d°" % x for x in (360 // n, 180 * (n - 2), 180 - ang + 10, ang + 12)],
                   "A %s splits into %d triangles from one corner, so its angles add up to %d × 180° = %d°. Each angle is %d° ÷ %d = <b>%d°</b>." % (
                       POLY[n], n - 2, n - 2, 180 * (n - 2), 180 * (n - 2), n, ang))
    if k == "sum":
        n = R.choice((4, 5, 6, 8))
        s = 180 * (n - 2)
        xs = [R.randint(60, 170) for _ in range(n - 1)]
        rest = s - sum(xs)
        if not 30 <= rest <= 200:
            return None
        return mcq("%s %s has angles of %s and one more angle. What is the missing angle?" % ("An" if POLY[n][0] in "aeiou" else "A", POLY[n], ", ".join("%d°" % x for x in xs)), "%d°" % rest,
                   ["%d°" % x for x in (360 - sum(xs) if n == 4 and 360 > sum(xs) else rest + 180, rest + 10, rest - 20, s)],
                   "The angles of %s %s add up to %d°. %d° − %d° = <b>%d°</b>." % ("an" if POLY[n][0] in "aeiou" else "a", POLY[n], s, s, sum(xs), rest))
    if k == "x":
        a = R.randint(2, 6)
        b = R.randint(5, 40)
        x = R.randint(8, 30)
        tot = a * x + b
        if tot > 160:
            return None
        other = 180 - tot
        return mcq("Angles on a straight line are %d° and (%dx + %d)°. What is x?" % (other, a, b), "x = %d" % x,
                   ["x = %d" % v for v in (tot, (180 - other) // a, x + 2, (180 - other + b) // a if (180 - other + b) % a == 0 else x - 1)],
                   "%dx + %d = 180 − %d = %d, so %dx = %d and x = <b>%d</b>." % (a, b, other, tot, a, tot - b, x))
    return None


def angles(G):
    old = grab(M2.angles, avoid=r"exterior|rotational|reflected|moved|faces|edges|vertices|3D|quadrilateral has|lines of symmetry|clock|minute hand")
    sets = G.sets([(2, old), (3, ang_new)])
    body = lesson(
        "<p>Angle facts to know: a right angle is 90°, angles on a <b>straight line</b> add up to 180°, angles around a <b>point</b> add up to 360°, "
        "angles in a <b>triangle</b> add up to 180° and in a <b>quadrilateral</b> 360°. <b>Vertically opposite</b> angles are equal.</p>"
        "<p>In a regular polygon all the angles are the same: find the total (number of triangles × 180°), then divide.</p>",
        [("Triangle with 48° and 75°", ["48 + 75 = 123", "180 − 123 = 57"], "57°"),
         ("Each angle of a regular hexagon", ["4 triangles: 4 × 180° = 720°", "720° ÷ 6 = 120°"], "120°")],
        ["Using 360° for angles on a straight line (it is 180°).",
         "Thinking vertically opposite angles add up to 180° (they are equal).",
         "Dividing 360° by the number of sides to find an interior angle."])
    return dict(short="Angles", title="KS2 SATs Reasoning: Angles and Missing Angles",
                meta="KS2 SATs maths reasoning practice: 1000 missing-angle questions on straight lines, points, triangles, quadrilaterals, vertically opposite angles and regular polygons.",
                kb="Line 180°, point 360°, triangle 180°",
                ks="Vertically opposite angles are equal. A quadrilateral's angles add up to 360°. For regular polygons, find the total and divide.",
                std="Find unknown angles in triangles, quadrilaterals and regular polygons; recognise angles where they meet at a point, are on a straight line, or are vertically opposite",
                body=body, sets=sets,
                faq=[("How do I find the angles inside any polygon?", "Split it into triangles from one corner. A shape with n sides makes n − 2 triangles, so the angles add up to (n − 2) × 180°."),
                     ("Can I measure the angle in the test?", "Only if the question says so. Most diagrams say 'not drawn accurately', so you must calculate."),
                     ("What is a reflex angle?", "An angle bigger than 180° but less than 360°.")])


# ============================================================ 10. properties of shapes
SOLIDS = [("cube", 6, 12, 8), ("cuboid", 6, 12, 8), ("triangular prism", 5, 9, 6), ("square-based pyramid", 5, 8, 5), ("triangular-based pyramid", 4, 6, 4),
          ("pentagonal prism", 7, 15, 10), ("hexagonal prism", 8, 18, 12), ("pentagonal pyramid", 6, 10, 6)]
QUADS = [("square", "4 equal sides and 4 right angles"), ("rectangle", "4 right angles and opposite sides equal, but not all sides equal"),
         ("rhombus", "4 equal sides but no right angles"), ("parallelogram", "2 pairs of parallel sides, no right angles and not all sides equal"),
         ("trapezium", "exactly 1 pair of parallel sides"), ("kite", "2 pairs of equal sides next to each other and no parallel sides")]
NETS = [("cube", "6 squares"), ("cuboid", "6 rectangles, in 3 matching pairs"), ("triangular prism", "2 triangles and 3 rectangles"),
        ("square-based pyramid", "1 square and 4 triangles"), ("triangular-based pyramid", "4 triangles"), ("cylinder", "2 circles and 1 rectangle"),
        ("cone", "1 circle and a curved part like a fan"), ("pentagonal prism", "2 pentagons and 5 rectangles")]
TRIS = [("equilateral", "3 equal sides and 3 equal angles"), ("isosceles", "exactly 2 equal sides and 2 equal angles"),
        ("scalene", "no equal sides and no equal angles"), ("right-angled", "one angle of 90°")]
SYM = [("square", 4), ("rectangle", 2), ("equilateral triangle", 3), ("regular pentagon", 5), ("regular hexagon", 6), ("rhombus", 2),
       ("parallelogram", 0), ("isosceles triangle", 1), ("kite", 1), ("regular octagon", 8)]


def circle_svg(r, show):
    s = ["<circle cx='110' cy='95' r='70' fill='#e8f2fb' stroke='%s' stroke-width='2'/>" % INK, "<circle cx='110' cy='95' r='3' fill='%s'/>" % INK]
    if show == "r":
        s += [ln(110, 95, 180, 95, PT, 2), tx(145, 88, "%s cm" % ds(r), 13, "middle", 600, PT)]
    else:
        s += [ln(40, 95, 180, 95, PT, 2), tx(110, 88, "%s cm" % ds(2 * r), 13, "middle", 600, PT)]
    return svg(220, 175, "".join(s), "circle")


def prop_new(R, lv):
    k = R.choice(TIER(lv, ("solid", "quad", "tri", "sym", "circ", "regp", "prism"), ("solid", "quad", "net", "circ", "sym", "tri", "regp", "prism", "edges"),
                      ("quad", "net", "circ", "solid2", "par", "sym", "prism", "regp", "edges", "rings", "isop"),
                      ("quad", "net", "circ", "solid2", "par", "prism", "edges", "rings", "isop", "regp")))
    if k == "prism":
        n = R.randint(3, 12)
        base = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon", 9: "nonagon", 10: "decagon", 11: "hendecagon", 12: "dodecagon"}[n]
        kind = R.choice(("prism", "pyramid"))
        what = R.choice(("faces", "edges", "vertices"))
        f, e, v = (n + 2, 3 * n, 2 * n) if kind == "prism" else (n + 1, 2 * n, n + 1)
        ans = {"faces": f, "edges": e, "vertices": v}[what]
        art = "an" if base[0] in "aeiou" else "a"
        return mcq("A %s has a base that is %s %s (%d sides). How many %s does it have?" % (kind, art, base, n, what), str(ans), W([f, e, v, ans + 1, ans - 1, 2 * ans]),
                   ("A prism with an n-sided end has n + 2 faces, 3n edges and 2n vertices. " if kind == "prism" else
                    "A pyramid with an n-sided base has n + 1 faces, 2n edges and n + 1 vertices. ") + "Here n = %d, so there are <b>%d</b> %s." % (n, ans, what))
    if k == "regp":
        n = R.choice((3, 4, 5, 6, 8, 10))
        nm = {3: "equilateral triangle", 4: "square", 5: "regular pentagon", 6: "regular hexagon", 8: "regular octagon", 10: "regular decagon"}[n]
        side = Fr(R.randint(2, 40), R.choice((1, 1, 2, 10)))
        if side.denominator == 10 and side > 4 or side < 1:
            return None
        P = side * n
        if R.random() < 0.5:
            return mcq("%s %s has sides of %s cm. What is its perimeter?" % ("An" if nm[0] in "aeiou" else "A", nm, ds(side)), "%s cm" % ds(P),
                       ["%s cm" % x for x in W([side * (n - 1), side * 4 if n != 4 else side * 6, side + n, P * 2])],
                       "All %d sides are equal: %d × %s = <b>%s cm</b>." % (n, n, ds(side), ds(P)))
        return mcq("%s %s has a perimeter of %s cm. How long is each side?" % ("An" if nm[0] in "aeiou" else "A", nm, ds(P)), "%s cm" % ds(side),
                   ["%s cm" % x for x in W([P / 4 if n != 4 else P / 2, P - n, side * 2, P / (n + 1)])],
                   "It has %d equal sides: %s ÷ %d = <b>%s cm</b>." % (n, ds(P), n, ds(side)))
    if k == "edges":
        a, b, c = R.randint(2, 15), R.randint(2, 12), R.randint(2, 10)
        if R.random() < 0.4:
            a = b = c
            return mcq("A cube has edges of %d cm. What is the total length of all its edges?" % a, "%d cm" % (12 * a), ["%d cm" % x for x in (8 * a, 6 * a, a ** 3, 4 * a)],
                       "A cube has 12 edges, all the same length: 12 × %d = <b>%d cm</b>." % (a, 12 * a))
        if len({a, b, c}) < 3:
            return None
        return mcq("A cuboid measures %d cm by %d cm by %d cm. What is the total length of all its edges?" % (a, b, c), "%d cm" % (4 * (a + b + c)),
                   ["%d cm" % x for x in (a + b + c, 2 * (a + b + c), a * b * c, 12 * (a + b + c))],
                   "A cuboid has 12 edges: 4 of each length. 4 × (%d + %d + %d) = 4 × %d = <b>%d cm</b>." % (a, b, c, a + b + c, 4 * (a + b + c)))
    if k == "rings":
        n = R.randint(2, 6)
        r = Fr(R.randint(2, 30), R.choice((1, 2)))
        L = 2 * r * n
        return mcq("%d identical circles fit exactly in a row inside a rectangle. Each circle has a radius of %s cm. How long is the rectangle?" % (n, ds(r)), "%s cm" % ds(L),
                   ["%s cm" % x for x in W([r * n, 2 * r, r * n + 2 * r, 4 * r * n])],
                   "Each circle is 2 × %s = %s cm across (its diameter). %d diameters: %d × %s = <b>%s cm</b>." % (ds(r), ds(2 * r), n, n, ds(2 * r), ds(L)))
    if k == "isop":
        eq, other = R.randint(4, 20), R.randint(3, 25)
        if eq == other or 2 * eq <= other:
            return None
        P = 2 * eq + other
        return mcq("An isosceles triangle has two sides of %d cm and one side of %d cm. What is its perimeter?" % (eq, other), "%d cm" % P,
                   ["%d cm" % x for x in (eq + other, 2 * other + eq, 3 * eq, P + eq)],
                   "Two sides are %d cm and one is %d cm: %d + %d + %d = <b>%d cm</b>." % (eq, other, eq, eq, other, P))
    if k == "solid":
        nm, f, e, v = R.choice(SOLIDS)
        what, ans = R.choice((("faces", f), ("edges", e), ("vertices", v)))
        return mcq("How many %s does a %s have?" % (what, nm), str(ans), W([f, e, v, ans + 1, ans + 2]),
                   "A %s has %d faces, %d edges and %d vertices, so the answer is <b>%d</b>." % (nm, f, e, v, ans))
    if k == "solid2":
        nm, f, e, v = R.choice(SOLIDS)
        if nm == "cuboid":
            return None
        cands = [s for s in SOLIDS if s[0] not in ("cuboid", nm) and (s[1], s[2], s[3]) != (f, e, v)]
        R.shuffle(cands)
        return mcq("Which 3D shape has %d faces, %d edges and %d vertices?" % (f, e, v), "a " + nm, ["a " + c[0] for c in cands],
                   "Count them: a %s has %d faces, %d edges and %d vertices. The answer is <b>a %s</b>." % (nm, f, e, v, nm))
    if k == "quad":
        nm, desc = R.choice(QUADS)
        others = [q for q, _ in QUADS if q != nm]
        R.shuffle(others)
        if R.random() < 0.6:
            return mcq("Which quadrilateral has %s?" % desc, "a " + nm, ["a " + o for o in others],
                       "A %s has %s. The answer is <b>a %s</b>." % (nm, desc, nm))
        fact = {"square": ("All its sides are equal.", True), "rectangle": ("Its diagonals are equal in length.", True),
                "rhombus": ("All its angles are right angles.", False), "parallelogram": ("Its opposite angles are equal.", True),
                "trapezium": ("It has two pairs of parallel sides.", False), "kite": ("It has exactly one line of symmetry.", True)}[nm]
        ans = "True" if fact[1] else "False"
        return mcq("True or false? A %s: %s" % (nm, fact[0]), ans, ["False" if fact[1] else "True", "Only if it is a square", "You cannot tell"],
                   "A %s has %s. So the statement is <b>%s</b>." % (nm, desc, ans.lower()))
    if k == "net":
        nm, desc = R.choice(NETS)
        others = [n for n, _ in NETS if n != nm]
        R.shuffle(others)
        if R.random() < 0.5:
            return mcq("A net is made of %s. Which 3D shape does it fold up to make?" % desc, "a " + nm, ["a " + o for o in others],
                       "The net shows every face of the shape laid flat. %s fold up into <b>a %s</b>." % (desc[0].upper() + desc[1:], nm))
        wr = [d for n, d in NETS if n != nm]
        R.shuffle(wr)
        return mcq("Which of these could be the net of a %s?" % nm, desc, wr,
                   "A %s has these faces: %s. So its net is <b>%s</b>." % (nm, desc, desc))
    if k == "tri":
        nm, desc = R.choice(TRIS)
        others = [t for t, _ in TRIS if t != nm]
        return mcq("A triangle has %s. What type of triangle is it?" % desc, nm, others,
                   "A triangle with %s is <b>%s</b>." % (desc, nm))
    if k == "circ":
        r = Fr(R.randint(3, 60), R.choice((1, 1, 2, 10)))
        if r.denominator == 10 and r > 9 or r < 2:
            return None
        show = R.choice(("r", "d"))
        if show == "r":
            ans = ds(2 * r) + " cm"
            q = "The radius of this circle is %s cm. What is its diameter?<br>%s" % (ds(r), circle_svg(r, "r"))
            return mcq(q, ans, ["%s cm" % x for x in W([r / 2, r + 2, r * 4, r * r])],
                       "The diameter goes right across the circle through the centre, so it is twice the radius: %s × 2 = <b>%s</b>." % (ds(r), ans))
        ans = ds(r) + " cm"
        q = "The diameter of this circle is %s cm. What is its radius?<br>%s" % (ds(2 * r), circle_svg(r, "d"))
        return mcq(q, ans, ["%s cm" % x for x in W([4 * r, 2 * r + 2, r + 1, r / 2])],
                   "The radius goes from the centre to the edge, so it is half the diameter: %s ÷ 2 = <b>%s</b>." % (ds(2 * r), ans))
    if k == "sym":
        nm, n = R.choice(SYM)
        return mcq("How many lines of symmetry does a %s have?" % nm, str(n), W([n + 1, n * 2, n - 1 if n else 2, 4 if n != 4 else 2]) + (["0"] if n else []),
                   "A %s has <b>%d</b> line%s of symmetry.%s" % (nm, n, "" if n == 1 else "s", " (A parallelogram that is not a rectangle or rhombus has none: folding it never makes the halves match.)" if nm == "parallelogram" else ""))
    if k == "par":
        pairs = [("the opposite sides of a rectangle", "parallel"), ("two sides of a square that meet at a corner", "perpendicular"),
                 ("the rails of a straight railway track", "parallel"), ("the edge of a wall and the floor", "perpendicular"),
                 ("the two lines of the letter T", "perpendicular"), ("the lines of an equals sign (=)", "parallel"),
                 ("the two lines of a plus sign (+)", "perpendicular"), ("the top and bottom edges of a door", "parallel"),
                 ("the two sloping sides of the letter V", "neither parallel nor perpendicular"), ("the hands of a clock at 2 o'clock", "neither parallel nor perpendicular"),
                 ("the hands of a clock at 3 o'clock", "perpendicular"), ("the two long sides of a ruler", "parallel")]
        what, ans = R.choice(pairs)
        return mcq("Are %s parallel, perpendicular, or neither?" % what, ans,
                   [x for x in ("parallel", "perpendicular", "neither parallel nor perpendicular", "both parallel and perpendicular") if x != ans],
                   "Parallel lines never meet and stay the same distance apart. Perpendicular lines meet at a right angle. These are <b>%s</b>." % ans)
    return None


def shapes(G):
    old = grab(M2.angles, keep=r"faces|edges|vertices|3D|quadrilateral has|lines of symmetry")
    sets = G.sets([(1, old), (4, prop_new)])
    body = lesson(
        "<p>Know the properties of 2D shapes: equal sides, equal angles, right angles, <b>parallel</b> sides (never meet) and <b>perpendicular</b> sides (meet at 90°). "
        "Learn the special quadrilaterals: square, rectangle, rhombus, parallelogram, trapezium and kite.</p>"
        "<p>For 3D shapes, count <b>faces</b> (flat surfaces), <b>edges</b> (where two faces meet) and <b>vertices</b> (corners). "
        "A net is a 3D shape opened out flat. In a circle, the diameter is twice the radius.</p>",
        [("Faces, edges and vertices of a triangular prism", ["2 triangles + 3 rectangles = 5 faces.", "9 edges, 6 vertices."], "5, 9, 6"),
         ("Radius of a circle with diameter 13 cm", ["radius = diameter ÷ 2", "13 ÷ 2 = 6.5"], "6.5 cm")],
        ["Mixing up a rhombus (no right angles) with a square.",
         "Counting only the edges you can see in a picture of a 3D shape.",
         "Doubling the diameter to find the radius."])
    return dict(short="Properties of Shapes", title="KS2 SATs Reasoning: Properties of 2D and 3D Shapes",
                meta="KS2 SATs maths reasoning practice: 1000 questions on quadrilaterals, triangles, symmetry, parallel lines, nets, faces, edges and vertices, and parts of circles.",
                kb="Sides, angles, faces, edges, vertices",
                ks="Know the special quadrilaterals and triangles, count faces, edges and vertices, and remember diameter = 2 × radius.",
                std="Compare and classify geometric shapes based on their properties and sizes; recognise, describe and build 3D shapes, including making nets; name parts of circles",
                body=body, sets=sets,
                faq=[("Is a square a rectangle?", "Yes. A square has 4 right angles and opposite sides equal, so it is a special rectangle (and a special rhombus)."),
                     ("What is the difference between a pyramid and a prism?", "A prism has the same shape all the way through (two matching ends). A pyramid comes to a point."),
                     ("How do I check a net?", "Picture folding it: every face must appear once, and no two faces may land on top of each other.")])


# ============================================================ 11. position and direction
def grid_svg(pts, lo=-6, hi=6, poly=False, labels=True):
    u = 20
    n = hi - lo
    X = lambda x: 24 + (x - lo) * u
    Y = lambda y: 18 + (hi - y) * u
    s = []
    for i in range(lo, hi + 1):
        s.append(ln(X(i), Y(lo), X(i), Y(hi), GRID, 1) + ln(X(lo), Y(i), X(hi), Y(i), GRID, 1))
    s.append(ln(X(lo), Y(0), X(hi), Y(0), INK, 2) + ln(X(0), Y(lo), X(0), Y(hi), INK, 2))
    for i in range(lo, hi + 1):
        if i and i % 2 == 0:
            s.append(tx(X(i), Y(0) + 15, neg(i), 11) + tx(X(0) - 5, Y(i) + 4, neg(i), 11, "end"))
    s.append(tx(X(hi) + 9, Y(0) + 4, "x", 13, "start") + tx(X(0), Y(hi) - 5, "y", 13))
    if poly:
        d = " ".join("%s%g %g" % ("M" if i == 0 else "L", X(x), Y(y)) for i, (x, y, _) in enumerate(pts)) + " Z"
        s.append("<path d='%s' fill='rgba(31,111,178,0.15)' stroke='%s' stroke-width='2'/>" % (d, LINE2))
    for x, y, nm in pts:
        s.append("<circle cx='%g' cy='%g' r='4' fill='%s'/>" % (X(x), Y(y), PT))
        if labels and nm:
            s.append(tx(X(x) + 7, Y(y) - 6, nm, 13, "start", 700, PT))
    return svg(int(X(hi) + 22), int(Y(lo) + 24), "".join(s), "coordinate grid")


def pos_new(R, lv):
    k = R.choice(TIER(lv, ("read", "trans", "read1"), ("read", "trans", "refl", "missing"), ("trans", "refl", "missing", "vec", "sq"),
                      ("missing", "vec", "sq", "refl", "trans")))
    lim = 6
    if k in ("read", "read1"):
        quad1 = k == "read1"
        x, y = (R.randint(1, lim), R.randint(1, lim)) if quad1 else (R.randint(-lim, lim), R.randint(-lim, lim))
        if not quad1 and (x == 0 or y == 0 or (x > 0 and y > 0)):
            return None
        it = mcq("What are the coordinates of point A?<br>%s" % grid_svg([(x, y, "A")]), pt(x, y), [pt(y, x), pt(-x, y), pt(x, -y), pt(-y, -x)],
                 "Read across first (x), then up or down (y): A is at <b>%s</b>." % pt(x, y))
        if it:
            it["key"] = pt(x, y)
        return it
    if k == "trans":
        x, y = R.randint(-5, 5), R.randint(-5, 5)
        dx, dy = R.choice((-1, 1)) * R.randint(1, 6), R.choice((-1, 1)) * R.randint(1, 6)
        nx, ny = x + dx, y + dy
        desc = "%d %s and %d %s" % (abs(dx), "right" if dx > 0 else "left", abs(dy), "up" if dy > 0 else "down")
        return mcq("Point P is at %s. It is translated %s. Where is it now?" % (pt(x, y), desc), pt(nx, ny), [pt(x + dy, y + dx), pt(x - dx, y - dy), pt(nx, y - dy), pt(x - dx, ny)],
                   "Change x by %s (%s) and y by %s (%s): %s → <b>%s</b>." % (("+%d" % dx) if dx > 0 else "−%d" % -dx, "right" if dx > 0 else "left",
                                                                         ("+%d" % dy) if dy > 0 else "−%d" % -dy, "up" if dy > 0 else "down", pt(x, y), pt(nx, ny)))
    if k == "refl":
        x, y = R.randint(-6, 6), R.randint(-6, 6)
        if x == 0 or y == 0:
            return None
        ax = R.choice(("x", "y"))
        ans = pt(x, -y) if ax == "x" else pt(-x, y)
        return mcq("Point Q is at %s. It is reflected in the %s-axis. Where is it now?" % (pt(x, y), ax), ans, [pt(-x, y) if ax == "x" else pt(x, -y), pt(-x, -y), pt(y, x), pt(x, y)],
                   ("Reflecting in the x-axis keeps x the same and changes the sign of y" if ax == "x" else "Reflecting in the y-axis keeps y the same and changes the sign of x") + ": <b>%s</b>." % ans)
    if k == "missing":
        x, y = R.randint(-5, 2), R.randint(-5, 2)
        w, h = R.randint(2, 6), R.randint(2, 5)
        if w == h:
            return None
        P = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        if max(a for a, _ in P) > 6 or max(b for _, b in P) > 6:
            return None
        miss = R.randint(0, 3)
        names = "ABCD"
        shown = [(a, b, names[i]) for i, (a, b) in enumerate(P) if i != miss]
        mx, my = P[miss]
        it = mcq("ABCD is a rectangle. Three of its corners are shown. What are the coordinates of %s?<br>%s" % (names[miss], grid_svg(shown)), pt(mx, my),
                 [pt(my, mx), pt(mx + 1, my), pt(mx, my - 1), pt(-mx, my), pt(mx, -my)],
                 "%s must line up with the corner next to it across and the corner next to it up or down. Its coordinates are <b>%s</b>." % (names[miss], pt(mx, my)))
        if it:
            it["key"] = "%s%d" % (pt(x, y), w * 10 + h + miss * 100)
        return it
    if k == "vec":
        x1, y1 = R.randint(-6, 6), R.randint(-6, 6)
        x2, y2 = R.randint(-6, 6), R.randint(-6, 6)
        dx, dy = x2 - x1, y2 - y1
        if not dx or not dy:
            return None
        desc = lambda a, b: "%d %s and %d %s" % (abs(a), "right" if a > 0 else "left", abs(b), "up" if b > 0 else "down")
        return mcq("A shape is translated so that the point %s moves to %s. Describe the translation." % (pt(x1, y1), pt(x2, y2)), desc(dx, dy),
                   [desc(-dx, -dy), desc(dy, dx), desc(dx, -dy), desc(-dx, dy)],
                   "x goes from %s to %s (%s) and y goes from %s to %s (%s): <b>%s</b>." % (neg(x1), neg(x2), "+%d" % dx if dx > 0 else "−%d" % -dx,
                                                                                         neg(y1), neg(y2), "+%d" % dy if dy > 0 else "−%d" % -dy, desc(dx, dy)))
    if k == "sq":
        x, y = R.randint(-6, 2), R.randint(-6, 2)
        s_ = R.randint(2, 5)
        P = [(x, y), (x + s_, y), (x + s_, y + s_), (x, y + s_)]
        i = R.randint(0, 3)
        a, b = P[i]
        j = (i + 2) % 4
        c, d = P[j]
        return mcq("A square has opposite corners at %s and %s. Its sides are parallel to the axes. What could be the coordinates of another corner?" % (pt(a, b), pt(c, d)),
                   pt(a, d), [pt(a + c, b + d), pt((a + c) // 2, (b + d) // 2) if (a + c) % 2 == 0 and (b + d) % 2 == 0 else pt(a, b + 1), pt(-a, d), pt(c, d + s_)],
                   "The other corners share one coordinate with each: (x of one, y of the other). <b>%s</b> works (so does %s)." % (pt(a, d), pt(c, b)))
    return None


def position(G):
    old = grab(M2.angles, keep=r"reflected|moved")
    sets = G.sets([(1, old), (4, pos_new)])
    body = lesson(
        "<p>Coordinates are written (x, y): go <b>across</b> first, then <b>up or down</b>. The grid has four quadrants, so x and y can be negative.</p>"
        "<p>A <b>translation</b> slides a shape: add to x to move right, subtract to move left; add to y to move up, subtract to move down. "
        "A <b>reflection</b> in the x-axis changes the sign of y; in the y-axis it changes the sign of x.</p>",
        [("(−2, 3) translated 5 right and 4 down", ["x: −2 + 5 = 3", "y: 3 − 4 = −1"], "(3, −1)"),
         ("(4, −5) reflected in the y-axis", ["y stays −5", "x changes sign: −4"], "(−4, −5)")],
        ["Reading y before x.",
         "Moving the wrong way across zero with negative numbers.",
         "Changing the wrong coordinate when reflecting."])
    return dict(short="Position and Direction", title="KS2 SATs Reasoning: Coordinates, Translations and Reflections",
                meta="KS2 SATs maths reasoning practice: 1000 questions on coordinates in all four quadrants, missing corners of shapes, translations and reflections in the axes.",
                kb="Along the corridor, then up the stairs",
                ks="Write (x, y). Right and up add, left and down subtract. Reflect in the x-axis: y changes sign. In the y-axis: x changes sign.",
                std="Describe positions on the full coordinate grid (all four quadrants); draw and translate simple shapes on the coordinate plane, and reflect them in the axes",
                body=body, sets=sets,
                faq=[("How do I remember which coordinate comes first?", "'Along the corridor, then up the stairs': x (across) first, then y (up or down)."),
                     ("What happens to (0, 4) when it is reflected in the y-axis?", "It stays at (0, 4), because it is on the mirror line."),
                     ("How do I find a missing corner of a rectangle?", "Each corner shares its x with one neighbour and its y with the other.")])


# ============================================================ 12. statistics
def line_svg(xs, ys, ylab, step, ymax):
    u = 46
    H = 150.0
    X = lambda i: 56 + i * u
    Y = lambda v: 16 + H - H * v / ymax
    s = []
    v = 0
    while v <= ymax:
        s.append(ln(56, Y(v), X(len(xs) - 1) + 14, Y(v), GRID, 1) + tx(50, Y(v) + 4, ds(v), 11, "end"))
        v += step
    s.append(ln(56, Y(0), X(len(xs) - 1) + 14, Y(0), INK, 1.6) + ln(56, Y(0), 56, Y(ymax), INK, 1.6))
    d = " ".join("%s%g %g" % ("M" if i == 0 else "L", X(i), Y(y)) for i, y in enumerate(ys))
    s.append("<path d='%s' fill='none' stroke='%s' stroke-width='2.4'/>" % (d, LINE2))
    for i, (x, y) in enumerate(zip(xs, ys)):
        s.append("<circle cx='%g' cy='%g' r='3.5' fill='%s'/>" % (X(i), Y(y), LINE2) + tx(X(i), Y(0) + 16, x, 11))
    s.append(tx(14, Y(ymax / 2), ylab, 11, "middle") .replace("<text ", "<text transform='rotate(-90 14 %g)' " % Y(ymax / 2)))
    return svg(int(X(len(xs) - 1) + 30), int(Y(0) + 26), "".join(s), "line graph")


COLS = ["#1f6fb2", "#e67e22", "#27ae60", "#c0392b", "#8e44ad", "#f1c40f"]


def stat_new(R, lv):
    k = R.choice(TIER(lv, ("bar", "mean", "line"), ("bar", "mean", "line", "pie", "tt"), ("pie", "line", "meanmiss", "tt", "two"), ("pie", "meanmiss", "two", "line", "tt")))
    if k == "bar":
        labs = R.choice((["Mon", "Tue", "Wed", "Thu", "Fri"], ["Red", "Blue", "Green", "Yellow"], ["Cats", "Dogs", "Fish", "Birds", "Rabbits"]))
        stp = R.choice((1, 2, 5))
        vals = [R.randint(1, 10) * stp for _ in labs]
        if len(set(vals)) < len(vals):
            return None
        pic = bar_chart(labs, vals, ymax=max(vals) + stp, step=stp, label="bar chart")
        q = R.choice(("diff", "tot", "most"))
        if q == "diff":
            a, b = R.sample(range(len(labs)), 2)
            ans = abs(vals[a] - vals[b])
            it = mcq("How many more for %s than for %s?<br>%s" % (labs[a] if vals[a] > vals[b] else labs[b], labs[b] if vals[a] > vals[b] else labs[a], pic), str(ans),
                     W([vals[a] + vals[b], ans + stp, max(vals[a], vals[b]), ans - stp if ans > stp else ans + 2 * stp]),
                     "Read both bars: %d and %d. The difference is <b>%d</b>." % (max(vals[a], vals[b]), min(vals[a], vals[b]), ans))
        elif q == "tot":
            ans = sum(vals)
            it = mcq("What is the total of all the bars?<br>%s" % pic, str(ans), W([ans - vals[0], ans + stp, max(vals) * len(vals), ans - stp]),
                     "%s = <b>%d</b>." % (" + ".join(map(str, vals)), ans))
        else:
            i = vals.index(max(vals))
            j = vals.index(min(vals))
            it = mcq("Which has the most?<br>%s" % pic, labs[i], [l for l in labs if l != labs[i]][:2] + [labs[j]] + [l for l in labs if l not in (labs[i], labs[j])],
                     "The tallest bar is <b>%s</b> with %d." % (labs[i], vals[i]))
        if it:
            it["key"] = ",".join(map(str, vals)) + q
        return it
    if k == "mean":
        n = R.randint(3, 6)
        m = R.randint(4, 40)
        xs = [m + R.randint(-m + 1, 15) for _ in range(n - 1)]
        last = m * n - sum(xs)
        if last <= 0:
            return None
        xs.append(last)
        R.shuffle(xs)
        thing = R.choice(("goals scored in %d matches", "books read by %d pupils", "cakes sold on %d days", "points scored in %d games"))
        return mcq("These are the %s: %s. What is the mean?" % (thing % n, ", ".join(map(str, xs))), str(m),
                   W([sum(xs), sorted(xs)[n // 2], m + 1, sum(xs) // (n - 1) if sum(xs) % (n - 1) == 0 else m - 1]),
                   "Add them up: %s = %d. Divide by how many there are: %d ÷ %d = <b>%d</b>." % (" + ".join(map(str, xs)), sum(xs), sum(xs), n, m))
    if k == "meanmiss":
        n = R.randint(3, 5)
        m = R.randint(10, 60)
        xs = [m + R.randint(-9, 9) for _ in range(n - 1)]
        last = m * n - sum(xs)
        if last <= 0:
            return None
        nm = R.choice(NAMES)
        return mcq("%s's mean score in %d tests is %d. %s first %d scores were %s. What was the last score?" % (nm, n, m, (his_ := ("Her" if he(nm) == "she" else "His")), n - 1,
                                                                                                      ", ".join(map(str, xs))), str(last),
                   W([m, last + 1, m * n, m * (n - 1) - sum(xs) if m * (n - 1) > sum(xs) else last - 2]),
                   "Total of all %d scores = %d × %d = %d. The first %d add up to %d. %d − %d = <b>%d</b>." % (n, n, m, m * n, n - 1, sum(xs), m * n, sum(xs), last))
    if k == "line":
        hrs = ["9am", "10am", "11am", "12pm", "1pm", "2pm"][:R.randint(5, 6)]
        stp = R.choice((2, 5))
        ys = [R.randint(1, 8) * stp for _ in hrs]
        ymax = (max(ys) // stp + 1) * stp
        pic = line_svg(hrs, ys, "temperature (°C)", stp, ymax)
        a, b = sorted(R.sample(range(len(hrs)), 2))
        if ys[a] == ys[b]:
            return None
        rise = ys[b] - ys[a]
        q = "By how many degrees did the temperature %s between %s and %s?<br>%s" % ("rise" if rise > 0 else "fall", hrs[a], hrs[b], pic)
        it = mcq(q, "%d °C" % abs(rise), ["%s °C" % x for x in W([ys[a] + ys[b], abs(rise) + stp, max(ys[a], ys[b]), abs(rise) - stp if abs(rise) > stp else abs(rise) + 2 * stp])],
                 "At %s it was %d °C and at %s it was %d °C. The change is <b>%d °C</b>." % (hrs[a], ys[a], hrs[b], ys[b], abs(rise)))
        if it:
            it["key"] = ",".join(map(str, ys))
        return it
    if k == "pie":
        tot = R.choice((20, 24, 30, 36, 40, 60, 80, 100, 120))
        fr_ = R.choice([Fr(1, 2), Fr(1, 4), Fr(3, 4), Fr(1, 3), Fr(1, 5), Fr(1, 10), Fr(2, 5), Fr(1, 6), Fr(1, 8)])
        part = tot * fr_
        if part.denominator != 1:
            return None
        part = int(part)
        others = tot - part
        o1 = R.randint(1, others - 1) if others > 1 else 0
        if o1 <= 0:
            return None
        parts = [("Football", part, COLS[0]), ("Swimming", o1, COLS[1]), ("Tennis", others - o1, COLS[2])]
        if len({p for _, p, _ in parts}) < 3:
            return None
        pic = pie(parts, label="pie chart")
        ang = int(360 * fr_)
        it = mcq("%d children chose their favourite sport. The Football section is %s of the pie chart (an angle of %d°). How many children chose football?<br>%s" % (tot, fs(fr_), ang, pic),
                 str(part), W([fr_.denominator, ang, tot - part, part + fr_.denominator]),
                 "%s of %d = %d ÷ %d × %d = <b>%d</b>." % (fs(fr_), tot, tot, fr_.denominator, fr_.numerator, part))
        if it:
            it["key"] = "%d,%s,%d" % (tot, fr_, o1)
        return it
    if k == "tt":
        st = ["Ashby", "Burton", "Corley", "Denby"]
        base = R.randint(7 * 60, 16 * 60)
        gaps = [R.randint(6, 25) for _ in range(3)]
        dep = [base, base + R.randint(40, 90)]
        h = lambda m: "%02d:%02d" % (m // 60, m % 60)
        rows = []
        for i, s in enumerate(st):
            rows.append([s] + [h(d + sum(gaps[:i])) for d in dep])
        table = "<table class='sn-table'><tr><th>Station</th><th>Bus 1</th><th>Bus 2</th></tr>%s</table>" % "".join(
            "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(r) for r in rows)
        a, b = sorted(R.sample(range(4), 2))
        ans = sum(gaps[a:b])
        it = mcq("How long does Bus 2 take to get from %s to %s?<br>%s" % (st[a], st[b], table), "%d minutes" % ans,
                 ["%s minutes" % x for x in W([ans + 10, ans + 40 if ans < 20 else ans - 10, sum(gaps), ans + gaps[0] if b < 3 else ans - 5])],
                 "Bus 2 leaves %s at %s and reaches %s at %s. That is <b>%d minutes</b>." % (st[a], rows[a][2], st[b], rows[b][2], ans))
        if it:
            it["key"] = rows[0][1] + str(gaps)
        return it
    if k == "two":
        cols = ["Walk", "Car", "Bus"]
        boys = [R.randint(3, 20) for _ in cols]
        girls = [R.randint(3, 20) for _ in cols]
        table = "<table class='sn-table'><tr><th></th>%s<th>Total</th></tr><tr><td>Boys</td>%s<td>%d</td></tr><tr><td>Girls</td>%s<td>%d</td></tr></table>" % (
            "".join("<th>%s</th>" % c for c in cols), "".join("<td>%d</td>" % b for b in boys), sum(boys), "".join("<td>%d</td>" % g for g in girls), sum(girls))
        i = R.randint(0, 2)
        q = R.choice(("col", "all", "diff"))
        if q == "col":
            ans = boys[i] + girls[i]
            it = mcq("How many children come to school by %s?<br>%s" % (cols[i].lower() if cols[i] != "Walk" else "walking", table), str(ans),
                     W([boys[i], girls[i], ans + 1, sum(boys)]), "%d boys + %d girls = <b>%d</b>." % (boys[i], girls[i], ans))
        elif q == "all":
            ans = sum(boys) + sum(girls)
            it = mcq("How many children are in the table altogether?<br>%s" % table, str(ans), W([sum(boys), sum(girls), ans - 1, ans + 10]),
                     "%d + %d = <b>%d</b>." % (sum(boys), sum(girls), ans))
        else:
            if boys[i] == girls[i]:
                return None
            ans = abs(boys[i] - girls[i])
            more = "boys" if boys[i] > girls[i] else "girls"
            it = mcq("How many more %s than %s %s?<br>%s" % (more, "girls" if more == "boys" else "boys", "walk" if i == 0 else "come by " + cols[i].lower(), table), str(ans),
                     W([boys[i] + girls[i], ans + 1, max(boys[i], girls[i]), ans + 2]), "%d − %d = <b>%d</b>." % (max(boys[i], girls[i]), min(boys[i], girls[i]), ans))
        if it:
            it["key"] = str(boys + girls)
        return it
    return None


from uk_sats_ar import fs  # noqa: E402


def statistics(G):
    old = grab(M2.data, keep=r"mean|table|pie")
    sets = G.sets([(1, old), (4, stat_new)])
    body = lesson(
        "<p>Read graphs carefully: check the <b>scale</b> on the axis before reading a bar or a point. Line graphs show how something changes over time; "
        "pie charts show fractions of a whole; tables and timetables need the right row and column.</p>"
        "<p>The <b>mean</b> is the total divided by how many there are. If you know the mean, multiply it by how many there are to find the total.</p>",
        [("Mean of 12, 15, 9, 20", ["12 + 15 + 9 + 20 = 56", "56 ÷ 4 = 14"], "14"),
         ("A pie chart of 40 children: Football is ¼", ["¼ of 40", "40 ÷ 4 = 10"], "10 children")],
        ["Reading a scale as going up in 1s when it goes up in 2s or 5s.",
         "Finding the total but forgetting to divide for the mean.",
         "Reading the wrong row or column in a timetable."])
    return dict(short="Statistics", title="KS2 SATs Reasoning: Graphs, Tables, Pie Charts and the Mean",
                meta="KS2 SATs maths reasoning practice: 1000 questions on bar charts, line graphs, pie charts, timetables, two-way tables and the mean, with diagrams and explanations.",
                kb="Check the scale, then read",
                ks="Read the scale first. Mean = total ÷ how many. A pie chart shows fractions of the whole: ½ is 180°, ¼ is 90°.",
                std="Interpret and construct pie charts and line graphs and use these to solve problems; complete, read and interpret information in tables, including timetables; calculate and interpret the mean as an average",
                body=body, sets=sets,
                faq=[("How do I find a missing number from the mean?", "Mean × number of values = total. Subtract the values you know from the total."),
                     ("How do pie chart angles work?", "The whole circle is 360°. A section of 90° is ¼ of the whole, 180° is ½ and 120° is ⅓."),
                     ("Are mode and median in the KS2 test?", "No. The mean is the only average in the KS2 curriculum.")])


UNITS = [("measures-and-conversions", 7, measures, "Measurement"),
         ("perimeter-area-and-volume", 8, areas, "Measurement"),
         ("angles", 9, angles, "Geometry"),
         ("properties-of-shapes", 10, shapes, "Geometry"),
         ("position-and-direction", 11, position, "Geometry"),
         ("statistics", 12, statistics, "Statistics")]
