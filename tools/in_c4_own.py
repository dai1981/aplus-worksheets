# -*- coding: utf-8 -*-
"""Own question makers for Class 4 of NCERT Maths Mela: solids and circles (Chapter 1) and measuring length (Chapter 6)."""
from ws_common import svg_wrap, text, fig
from in_prim import mcq, Kid
from in_c3_own import mc

INK = "stroke='#333' stroke-width='2.2' stroke-linejoin='round'"
DASH = "stroke='#999' stroke-width='1.6' stroke-dasharray='4 4' fill='none'"


def P(pts, c):
    return "<path d='M%sz' fill='%s' %s/>" % ("L".join("%d %d" % p for p in pts), c, INK)


def solid(n):
    if n == "cube":
        s = P([(20, 45), (90, 45), (90, 115), (20, 115)], "#f3d9a4") + P([(20, 45), (48, 20), (118, 20), (90, 45)], "#fbeccb") + P([(90, 45), (118, 20), (118, 90), (90, 115)], "#dcb870")
    elif n == "cuboid":
        s = P([(8, 60), (104, 60), (104, 110), (8, 110)], "#bfe0d2") + P([(8, 60), (34, 36), (130, 36), (104, 60)], "#e0f2ea") + P([(104, 60), (130, 36), (130, 86), (104, 110)], "#93c4b0")
    elif n == "square pyramid":
        s = P([(14, 104), (70, 14), (92, 118)], "#f1c1b0") + P([(70, 14), (92, 118), (128, 92)], "#d99a84")
    elif n == "triangular prism":
        s = P([(12, 110), (44, 42), (76, 110)], "#cfd6ef") + P([(44, 42), (96, 24), (128, 92), (76, 110)], "#a9b6df")
    elif n == "cylinder":
        s = "<path d='M28 34V102A42 14 0 0 0 112 102V34' fill='#f7d6df' %s/><ellipse cx='70' cy='34' rx='42' ry='14' fill='#fdecf0' %s/>" % (INK, INK)
    elif n == "cone":
        s = "<path d='M24 100L70 12L116 100A46 14 0 0 1 24 100z' fill='#ffe08a' %s/>" % INK
    else:
        s = "<circle cx='70' cy='66' r='48' fill='#cbe5f7' %s/><path d='M22 66A48 15 0 0 0 118 66' fill='none' stroke='#333' stroke-width='1.5'/>" % INK
    return fig(svg_wrap(140, 128, s, "a solid shape"))


# name: (faces, edges, corners, things)
S = {"cube": (6, 12, 8, ["a die", "a cube of jaggery", "a cube-shaped gift box"]), "cuboid": (6, 12, 8, ["a brick", "a matchbox", "a tin trunk", "a geometry box", "a bar of soap in its box"]),
     "square pyramid": (5, 8, 5, ["a pyramid-shaped paperweight", "the top of a small temple model"]), "triangular prism": (5, 9, 6, ["a camping tent", "a wedge under a door", "a desk calendar that stands like a tent"])}
WORD = ["faces", "edges", "corners"]


def fev(r):
    n = r.choice(list(S)); t = S[n]; w = r.randrange(3); th = r.choice(t[3]); a = t[w]
    how = {"cube": "6 faces, 12 edges, 8 corners", "cuboid": "6 faces, 12 edges, 8 corners", "square pyramid": "1 square face and 4 triangles, 4 + 4 edges, 4 + 1 corners", "triangular prism": "2 triangles and 3 rectangles, 3 + 3 + 3 edges, 3 + 3 corners"}[n]
    q = solid(n) + ("This %s looks like %s. How many %s does it have?" % (n, th, WORD[w]) if r.random() < .6 else "Count the %s of this %s. Do not forget the ones you cannot see." % (WORD[w], n))
    return mcq(q, a, [t[(w + 1) % 3], t[(w + 2) % 3], a - 1, a + 1, a + 2], "A %s has %s. So it has <b>%d</b> %s." % (n, how, a, WORD[w]))


def round_solid(r):
    T = [("cylinder", "How many flat faces does a cylinder have?", "2", ["1", "0", "3"], "The top and the bottom are flat circles: <b>2</b>."), ("cone", "How many flat faces does a cone have?", "1", ["2", "0", "3"], "Only the bottom is flat: <b>1</b>."), ("sphere", "How many flat faces does a sphere have?", "0", ["1", "2", "6"], "A sphere is curved everywhere: <b>0</b> flat faces."),
         ("cylinder", "What shape are the flat faces of a cylinder?", "circles", ["squares", "rectangles", "triangles"], "They are <b>circles</b> of the same size."), ("cone", "Press the flat face of a cone on wet sand. Which mark does it leave?", "a circle", ["a triangle", "a square", "a rectangle"], "The flat face is <b>a circle</b>. The triangle is only what you see from the side."),
         ("cube", "Press one face of a cube on wet sand. Which mark does it leave?", "a square", ["a cube", "a circle", "a triangle"], "Every face of a cube is <b>a square</b>."), ("square pyramid", "Which flat shapes make a square pyramid?", "1 square, 4 triangles", ["4 squares, 1 triangle", "5 triangles", "2 squares, 3 triangles"], "The bottom is a square and 4 triangles meet at the top: <b>1 square, 4 triangles</b>."),
         ("triangular prism", "Which flat shapes make a triangular prism?", "2 triangles, 3 rectangles", ["3 triangles, 2 rectangles", "5 triangles", "1 triangle, 4 rectangles"], "Two ends and three long faces: <b>2 triangles, 3 rectangles</b>."), ("sphere", "Which toy has the shape of this solid?", "a marble", ["a die", "a birthday cap", "a dholak"], "<b>A marble</b> is round in every direction."),
         ("cylinder", "Which thing has the shape of this solid?", "a drum", ["a ball", "a brick", "a birthday cap"], "<b>A drum</b> has two round flat ends."), ("cone", "Which thing has the shape of this solid?", "a birthday cap", ["a die", "a drum", "a marble"], "<b>A birthday cap</b> goes up to a point.")]
    n, q, a, w, e = r.choice(T)
    return mcq(solid(n) + q, a, w, e)


def circle(r):
    k = r.choice([0, 0, 0, 1, 1, 1, 2, 3, 3, 4]); R = r.randint(2, 25); u = r.choice(["cm", "cm", "cm", "m"]) if R < 15 else "cm"
    t = r.choice(["bangle", "roti", "coin", "steel thali", "bullock-cart wheel", "plate", "clock face", "round rangoli", "bicycle wheel", "lid of a pot", "circle drawn with a compass", "round carrom striker"]); q = r.random() < .5
    big = {"bangle": (3, 4), "coin": (1, 1), "round carrom striker": (2, 2), "roti": (8, 13), "steel thali": (12, 18), "plate": (9, 14), "clock face": (8, 20), "lid of a pot": (6, 15), "bicycle wheel": (25, 35), "bullock-cart wheel": (50, 75), "round rangoli": (20, 90), "circle drawn with a compass": (2, 12)}[t]
    R = r.randint(*big)
    if k == 0: return mcq("The radius of a %s is %d cm. What is its diameter?" % (t, R), "%d cm" % (2 * R), ["%d cm" % x for x in (R, R + 2, 4 * R, 2 * R + 2)], "The diameter is two radii: 2 × %d = <b>%d cm</b>." % (R, 2 * R))
    if k == 1: return mcq("A %s is %d cm wide, measured straight across through its centre. What is its radius?" % (t, 2 * R), "%d cm" % R, ["%d cm" % x for x in (4 * R, 2 * R, R + 1, R + 2)], "The width through the centre is the diameter. Half of %d is <b>%d cm</b>." % (2 * R, R))
    if k == 2:
        a, w, e = r.choice([("the radius", ["the diameter", "the edge", "the corner"], "From the centre to the circle: <b>the radius</b>."), ("the diameter", ["the radius", "the centre", "half the circle"], "From one side to the other through the centre: <b>the diameter</b>."), ("the centre", ["the corner", "the radius", "the diameter"], "The point in the middle is <b>the centre</b>.")])
        s = "<circle cx='70' cy='70' r='58' fill='#eaf5ef' %s/>" % INK + {"the radius": "<path d='M70 70L111 29' stroke='#c0392b' stroke-width='4'/>", "the diameter": "<path d='M12 70H128' stroke='#c0392b' stroke-width='4'/>", "the centre": ""}[a] + "<circle cx='70' cy='70' r='5' fill='%s'/>" % ("#c0392b" if a == "the centre" else "#333")
        return mcq(fig(svg_wrap(140, 140, s, "a circle with a red part")) + r.choice(["What do we call the red part?", "Zara draws a circle with a compass and colours one part red. What is it called?", "A potter marks one part of his wheel in red. What is its name?"]), a, w, e)
    if k == 3:
        K = Kid(r).next(); R = r.randint(2, 15)
        s = "<circle cx='70' cy='70' r='58' fill='#fff6df' %s/><circle cx='70' cy='70' r='4' fill='#333'/>" % INK
        if q: s += "<path d='M70 70H128' stroke='#c0392b' stroke-width='3'/>" + text(98, 62, "%d cm" % R, 15)
        else: s += "<path d='M12 70H128' stroke='#c0392b' stroke-width='3'/>" + text(70, 60, "%d cm" % (2 * R), 15)
        a, b = (2 * R, R) if q else (R, 2 * R)
        return mcq(fig(svg_wrap(140, 140, s, "a circle with one length written")) + "%s wants to know the %s of this circle. What is it?" % (K["n"], "diameter" if q else "radius"), "%d cm" % a, ["%d cm" % x for x in (b, a + 2, a + 1, 4 * R)], "The red line is the %s, %d cm. The %s is <b>%d cm</b>." % ("radius" if q else "diameter", b, "diameter" if q else "radius", a))
    T = [("How many diameters can you draw in one circle?", "as many as you like", ["only 1", "only 2", "only 4"], "Every straight line through the centre gives a new diameter: <b>as many as you like</b>."), ("You fold a paper circle exactly in half. What is the fold line?", "a diameter", ["a radius", "a side", "a corner"], "It goes from side to side through the centre: <b>a diameter</b>."),
         ("You fold a paper circle in half and then in half again. Where do the two fold lines cross?", "at the centre", ["on the edge", "at a corner", "nowhere"], "Both folds are diameters, so they cross <b>at the centre</b>."), ("How many corners does a circle have?", "none", ["1", "2", "4"], "It is one smooth curve: <b>none</b>."),
         ("You open a compass to 5 cm and draw a circle. What is 5 cm?", "the radius", ["the diameter", "the width", "all the way round"], "The pencil stays 5 cm away from the centre: 5 cm is <b>the radius</b>."), ("Why does a wheel roll smoothly?", "Every point of the rim is equally far from the centre", ["It has four equal sides", "It has corners all round", "Its diameter keeps changing"], "All radii of a circle are equal, so <b>every point of the rim is equally far from the centre</b>.")]
    return mcq(*r.choice(T))


def pack(r):
    k = r.randrange(4); K = Kid(r).next()
    if k == 0:
        R, n = r.randint(1, 6), r.randint(3, 8); t = {1: "coins", 2: "carrom strikers", 3: "bangles", 4: "diyas", 5: "saucers", 6: "small plates"}[R]
        return mcq("%s puts %d round %s in a straight row so that they touch. Each has a radius of %d cm. How long is the row?" % (K["n"], n, t, R), "%d cm" % (2 * R * n), ["%d cm" % x for x in (R * n, 2 * R * n + 2 * R, 2 * R + n, 2 * R * n - R)], "Each is 2 × %d = %d cm wide. %d × %d = <b>%d cm</b>." % (R, 2 * R, n, 2 * R, 2 * R * n))
    if k == 1:
        n, (f, e, v, _) = r.choice([x for x in S.items()]); m = r.randint(1, 5)
        return mcq("%s makes %d model%s of a %s with sticks for the edges and balls of clay for the corners. How many %s are needed?" % (K["n"], m, "" if m == 1 else "s", n, "sticks" if m % 2 else "balls of clay"), m * (e if m % 2 else v), [m * f, m * (v if m % 2 else e), m * (e if m % 2 else v) + m, m * (e if m % 2 else v) - 1], "One %s has %d edges and %d corners. %d × %d = <b>%d</b>." % (n, e, v, m, e if m % 2 else v, m * (e if m % 2 else v)))
    if k == 2:
        n, m = r.randint(3, 8), r.randint(2, 6); N = {3: "triangles", 4: "squares", 5: "pentagons", 6: "hexagons", 7: "seven-sided shapes", 8: "octagons"}[n]
        return mcq("%s makes %d separate %s with matchsticks, one matchstick for each side. How many matchsticks does %s need?" % (K["n"], m, N, K["he"]), n * m, [n + m, n * m + n, n * m - m, n * (m - 1)], "Each has %d sides. %d × %d = <b>%d</b>." % (n, m, n, n * m))
    a, b = r.sample([3, 4, 5, 6, 8], 2); x, y = r.randint(1, 5), r.randint(1, 5); N = {3: "triangle", 4: "square", 5: "pentagon", 6: "hexagon", 8: "octagon"}
    return mcq("%s draws %d %s%s and %d %s%s. How many corners did %s draw in all?" % (K["n"], x, N[a], "" if x == 1 else "s", y, N[b], "" if y == 1 else "s", K["he"]), a * x + b * y, [(a + b) * max(x, y), a + b + x + y, a * y + b * x, a * x + b * y + 2], "%d × %d + %d × %d = %d + %d = <b>%d</b>." % (x, a, y, b, a * x, b * y, a * x + b * y))


# ------------------------------------------------------------ length
def unit4(r):
    T = [("the thickness of a coin", "millimetres (mm)"), ("the length of an ant", "millimetres (mm)"), ("the width of a maths book", "centimetres (cm)"), ("the length of a chapati roller", "centimetres (cm)"), ("your waist for a new school uniform", "centimetres (cm)"), ("the length of a kabaddi court", "metres (m)"), ("the height of the Qutub Minar", "metres (m)"),
         ("the length of a train platform", "metres (m)"), ("the cloth for a turban", "metres (m)"), ("the distance from Delhi to Agra", "kilometres (km)"), ("the length of the river Ganga", "kilometres (km)"), ("the distance a bus travels in an hour", "kilometres (km)"), ("the thickness of a fingernail", "millimetres (mm)"), ("the height of a water pot", "centimetres (cm)"), ("the width of a road", "metres (m)"), ("the way from one town to the next", "kilometres (km)")]
    a, c = r.choice(T); U = ["millimetres (mm)", "centimetres (cm)", "metres (m)", "kilometres (km)"]
    return mcq("Which unit is best for measuring %s?" % a, c, [u for u in U if u != c], "Choose a unit that gives a number that is not too big and not too small: <b>%s</b>." % c)


def about4(r):
    T = [("tall is a door", "2 m", ["20 cm", "20 m", "2 km"]), ("long is a cricket pitch", "20 m", ["2 m", "20 cm", "2 km"]), ("thick is a ₹5 coin", "2 mm", ["2 cm", "2 m", "20 cm"]), ("long is a new pencil", "18 cm", ["18 mm", "18 m", "2 m"]), ("wide is a door", "90 cm", ["9 cm", "9 m", "90 m"]),
         ("high is a ceiling fan above the floor", "2 m 50 cm", ["25 cm", "25 m", "12 m"]), ("long is a cricket bat", "85 cm", ["8 cm", "8 m", "85 m"]), ("long is an auto-rickshaw", "3 m", ["30 cm", "30 m", "3 km"]), ("tall is a child in Class 4", "130 cm", ["13 cm", "13 m", "30 cm"]), ("tall is a full-grown elephant", "3 m", ["30 cm", "30 m", "1 m"]),
         ("long is a railway coach", "24 m", ["2 m", "240 m", "24 cm"]), ("far do you walk in 15 minutes", "1 km", ["1 m", "100 km", "10 m"]), ("long is a grain of rice", "7 mm", ["7 cm", "7 m", "70 cm"]), ("long is a dupatta", "2 m 50 cm", ["25 cm", "25 m", "50 cm"]), ("wide is a ruler", "3 cm", ["3 mm", "30 cm", "3 m"])]
    a, c, w = r.choice(T)
    return mcq("About how %s? Choose the best estimate." % a, c, w, "Picture 1 cm (a fingernail) and 1 m (one long step). The best estimate is <b>%s</b>." % c)


def convert4(r):
    k = r.choice([0, 0, 0, 1, 1, 1, 2, 2, 3, 3]); a = r.randint(1, 9)
    if k == 0:
        c = r.choice([r.randint(1, 9), r.randint(10, 99)]); v = 100 * a + c; t = r.choice(["A rope", "A sari border", "A carpet", "A bamboo pole", "A shelf", "A garden bed", "A roll of cloth", "A wire", "A wall", "A boat"])
        return mcq("%s is %d m %d cm long. Write this in centimetres." % (t, a, c), "%d cm" % v, ["%d cm" % x for x in (10 * a + c, a + c, 100 * a + 10 * c if c < 10 else v + 100, 1000 * a + c)], "%d m = %d cm. %d + %d = <b>%d cm</b>." % (a, 100 * a, 100 * a, c, v))
    if k == 1:
        c = r.choice([r.randint(1, 9), r.randint(10, 99)]); v = 100 * a + c; t = r.choice(["A snake", "A python", "A ladder", "A table", "A flag", "A cloth banner", "A bench", "A ribbon", "A plank", "A curtain"])
        return mcq("%s is %d cm long. Write this in metres and centimetres." % (t, v), mc(v), [mc(x) for x in (100 * a + 10 * c if c < 10 else v + 10, v + 100, 100 * a + (c + 5) % 100 or 1, v - 1)], "%d cm = %d cm + %d cm = <b>%s</b>." % (v, 100 * a, c, mc(v)))
    if k == 2:
        c = r.randint(1, 9); v = 10 * a + c; t = r.choice(["A nail", "A leaf", "A key", "A beetle", "A crayon", "A bead", "A seed pod", "A shell", "An eraser"])
        return mcq("%s is %d cm %d mm long. How many millimetres is that?" % (t, a, c), "%d mm" % v, ["%d mm" % x for x in (a + c, 100 * a + c, 10 * c + a if c != a else v + 9, v + 10)], "%d cm = %d mm. %d + %d = <b>%d mm</b>." % (a, 10 * a, 10 * a, c, v))
    c = r.choice([50, 100, 200, 250, 300, 400, 500, 750, 800]); v = 1000 * a + c
    return mcq("The %s is %d km %d m away. How many metres is that?" % (r.choice(["railway station", "next village", "river ghat", "post office", "old fort", "market", "temple on the hill"]), a, c), "{:,} m".format(v), ["{:,} m".format(x) for x in (100 * a + c, 1000 * a + c // 10, v + 1000, 10000 * a + c)], "%d km = %s m. %s + %d = <b>%s m</b>." % (a, "{:,}".format(1000 * a), "{:,}".format(1000 * a), c, "{:,}".format(v)))


def compare4(r):
    k = r.randrange(3); K = Kid(r)
    if k == 0:
        L = r.sample(range(105, 480, 5), 4); T = [("%d cm" % v if i % 2 else mc(v)) for i, v in enumerate(L)]; o = sorted(range(4), key=lambda i: L[i]); big = r.random() < .5
        if big: o = o[::-1]
        a = ", ".join(T[i] for i in o); W = [o[::-1], [o[1], o[0], o[2], o[3]], [o[0], o[2], o[1], o[3]]]
        return mcq("Put these %s in order, %s first: %s." % (r.choice(["ropes", "bamboo poles", "cloths", "carpets", "wires"]), "longest" if big else "shortest", ", ".join(T)), a, [", ".join(T[i] for i in w) for w in W], "In cm they are %s. In order: <b>%s</b>." % (", ".join("%d cm" % v for v in L), a))
    if k == 1:
        a, b = r.sample(range(105, 390, 5), 2); p, q = K.next(), K.next(); hi, lo = max(a, b), min(a, b)
        return mcq("In the long jump %s jumps %s and %s jumps %s. How much farther is the longer jump?" % (p["n"], mc(a), q["n"], mc(b)), "%d cm" % (hi - lo), ["%d cm" % x for x in (hi - lo + 10, abs(a % 100 - b % 100) or hi - lo + 5, hi - lo + 100, abs(hi - lo - 10) or 15)], "%d cm − %d cm = <b>%d cm</b>." % (hi, lo, hi - lo))
    v = r.randint(2, 9); s = r.choice([(100, "m", "cm"), (10, "cm", "mm"), (1000, "km", "m")]); x = v * s[0]; d = r.choice([-1, 1]) * r.choice([1, 2, 5]) * s[0] // 10; y = x + d
    if r.random() < .3: y = x
    c = "%d %s is longer" % (v, s[1]) if y < x else "{:,} {} is longer".format(y, s[2]) if y > x else "They are equal"
    O = ["%d %s is longer" % (v, s[1]), "{:,} {} is longer".format(y, s[2]), "They are equal", "They cannot be compared"]
    return mcq("Which is longer, {} {} or {:,} {}?".format(v, s[1], y, s[2]), c, [o for o in O if o != c], "{} {} = {:,} {}. So <b>{}</b>.".format(v, s[1], x, s[2], c[0].lower() + c[1:] if c[0] == "T" else c))


def story4(r):
    K = Kid(r); p, q = K.next(), K.next(); k = r.randrange(7)
    if k == 0:
        a, b = r.randrange(150, 480, 5), r.randrange(105, 330, 5)
        return mcq("A tailor needs %s of cloth for a kurta and %s for a salwar. How much cloth is that in all?" % (mc(a), mc(b)), mc(a + b), [mc(x) for x in (a + b + 100, a + b - 100, a + b + 10, abs(a - b) + 105)], "%d cm + %d cm = %d cm = <b>%s</b>." % (a, b, a + b, mc(a + b)))
    if k == 1:
        a, b = r.choice([500, 600, 800, 1000]), r.randrange(105, 480, 5)
        return mcq("A roll has %d m of rope. %s cuts off %s. How much is left?" % (a // 100, p["n"], mc(b)), mc(a - b), [mc(x) for x in (a - b + 100, a + b, a - b + 10, a - b - 5) if x > 0], "%d cm − %d cm = %d cm = <b>%s</b>." % (a, b, a - b, mc(a - b)))
    if k == 2:
        n, s = r.randint(4, 20), r.choice([25, 50, 60, 75, 20, 40])
        return mcq("%s plants %d marigold seedlings in a row, %d cm apart. How far is it from the first seedling to the last?" % (p["n"], n, s), mc((n - 1) * s) if (n - 1) * s >= 100 else "%d cm" % ((n - 1) * s), [(mc(x) if x >= 100 else "%d cm" % x) for x in (n * s, (n + 1) * s, (n - 2) * s)], "%d seedlings have only %d gaps between them. %d × %d cm = <b>%s</b>." % (n, n - 1, n - 1, s, mc((n - 1) * s) if (n - 1) * s >= 100 else "%d cm" % ((n - 1) * s)))
    if k == 3:
        d = r.choice([250, 350, 400, 450, 600, 650, 700, 750, 850, 900]); n = r.choice([2, 4, 5, 6])
        t = {2: "to school and back", 4: "to school and back on 2 days", 5: "to the milk booth, one way, on 5 days", 6: "to school and back on 3 days"}[n]
        v = d * n; f = lambda x: "%d m" % x if x < 1000 else "%d km" % (x // 1000) if x % 1000 == 0 else "%d km %d m" % divmod(x, 1000)
        return mcq("The way is %d m long. How far does %s walk %s?" % (d, p["n"], t), f(v), [f(x) for x in (v + 1000, v - d, v + d, d * n // 10 if n > 2 else d * 3)], "%d × %d m = %s m = <b>%s</b>." % (n, d, "{:,}".format(v), f(v)))
    if k == 4:
        s = r.choice([20, 25, 50, 10, 40]); m = r.choice([2, 3, 4, 5, 6]); n = m * 100 // s
        if m * 100 % s: raise AssertionError
        return mcq("%s cuts %d m of string into pieces of %d cm for paper kites. How many pieces?" % (p["n"], m, s), n, [n + 1, m * 10 // s or n + 2, n - 1, n * 2], "%d m = %d cm. %d ÷ %d = <b>%d</b>." % (m, m * 100, m * 100, s, n))
    if k == 5:
        h, d = r.randint(118, 139), r.randint(4, 15)
        return mcq("%s is %s tall. %s is %d cm shorter. How tall is %s?" % (p["n"], mc(h), q["n"], d, q["n"]), mc(h - d), [mc(x) for x in (h + d, h - d + 10, h - d - 1) if x > 100], "%d − %d = %d cm = <b>%s</b>." % (h, d, h - d, mc(h - d)))
    L, W = r.randint(2, 9) * 10, r.randint(1, 5) * 10 + 5
    if W >= L: raise AssertionError
    return mcq("%s sticks gold ribbon once around the edge of a rectangular card, %d cm long and %d cm wide. How much ribbon is needed?" % (p["n"], L, W), "%d cm" % (2 * (L + W)), ["%d cm" % x for x in (L + W, 2 * L + W, 4 * L, 2 * (L + W) + 10)], "%d + %d + %d + %d = <b>%d cm</b>." % (L, W, L, W, 2 * (L + W)))


if __name__ == "__main__":
    import random
    for f in (fev, round_solid, circle, pack, unit4, about4, convert4, compare4, story4):
        r = random.Random(5); s = set()
        for _ in range(3000):
            try: x = f(r)
            except AssertionError: continue
            if x: s.add(x["q"]); assert len(set(x["c"])) == 4, x
        print(f.__name__, len(s))
