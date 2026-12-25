# -*- coding: utf-8 -*-
"""Pictures for maths in Singapore (units that have no number figure): a queue at a hawker stall, a playground made of flat shapes, a provision shop
shelf of solids, a sepak takraw court, scissors at a craft table, a kueh lapis (parallelogram), a wheelchair ramp, a ferry, a stem-and-leaf diagram,
a matrix, a triangle of vectors, a fish tank, a modulus graph, a complex number."""
from pics_sci import P, E, R, T, HIT, K
BLU, GR, OR, RD, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#5b3fa8"
PIC, CV = {}, {}
def L(x1, y1, x2, y2, c=K, w=3, d=""): return "<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='%s' stroke-linecap='round' %s/>" % (x1, y1, x2, y2, c, w, d and "stroke-dasharray='%s'" % d)
# ---- a queue: 5 people, the stall on the left
def man(x, top, hair, ex=""): return P("M%d 200V156Q%d 140 %d 140T%d 156V200Z" % (x - 14, x - 14, x, x + 14), top, 2.2) + E(x, 124, 13, 14, "#f0c9a0", 2.2) + P("M%d 120Q%d 102 %d 120Q%d 112 %d 120Z" % (x - 13, x, x + 13, x, x - 13), hair, 1.6) + E(x - 5, 126, 1.5, 1.5, K, 0) + ex
PIC["queue"] = ("Queuing for chicken rice", R(0, 200, 360, 40, "#d9d3c6", 0) + R(10, 60, 84, 140, "#f3e2b8", 2.6) + P("M4 60H100L92 34H12Z", "#c8452f", 2.4) + T(52, 48, "RICE", 13, "#fff") + R(10, 146, 84, 12, "#a9774a", 2) + L(26, 78, 26, 92, K, 1.6) + E(26, 104, 9, 13, "#c98a45", 1.8) + L(48, 78, 48, 92, K, 1.6) + E(48, 104, 9, 13, "#c98a45", 1.8), [
    ("p1", "the 1st person in the queue", "the person next to the stall. We count from the stall", man(124, "#5b8fd0", "#3a2a1c"), 124, 220),
    ("p2", "the 2nd person in the queue", "right after the 1st", man(172, "#e0a04a", "#2b2b2b"), 172, 90),
    ("p3", "the 3rd person in the queue", "there are 2 people in front", man(220, "#6fae7a", "#5a3a22"), 220, 220),
    ("p4", "the 4th person in the queue", "there are 3 people in front", man(268, "#c56aa0", "#2b2b2b"), 268, 90),
    ("p5", "the last person in the queue", "the 5th: nobody stands behind", man(316, "#8a7ad0", "#777"), 316, 220)])
# ---- a playground elephant made of flat shapes
PIC["playpic"] = ("A playground made of flat shapes", R(0, 204, 360, 36, "#e8d6a8", 0) + L(70, 118, 70, 204, "#7a4a22", 6) + L(190, 118, 190, 204, "#7a4a22", 6), [
    ("tri", "the triangle", "3 straight sides and 3 corners", P("M56 70L130 18L204 70Z", RD, 2.6), 236, 32),
    ("rect", "the rectangle", "4 sides: 2 long and 2 short", R(60, 74, 140, 44, "#f0b64a", 2.6), 130, 134),
    ("circ", "the circle", "one curved line and no corners", E(300, 60, 28, 28, "#f7d774", 2.6), 300, 102),
    ("half", "the half circle", "one straight line and one curved line", P("M236 204A44 44 0 0 1 324 204Z", "#6fae7a", 2.6), 280, 222),
    ("quar", "the quarter circle", "two straight lines and one curved line", P("M96 204V150A54 54 0 0 1 150 204Z", BLU, 2.6), 130, 222)])
# ---- a provision shop shelf
PIC["shop"] = ("On the shelf of a provision shop", R(14, 176, 332, 14, "#a9774a", 2.4) + R(24, 190, 12, 44, "#8a5a32", 2) + R(324, 190, 12, 44, "#8a5a32", 2), [
    ("cube", "the cube", "6 square faces, all the same size", P("M26 128L40 112H88V160L74 176H26Z", "#f0b64a", 2.4) + P("M26 128H74V176M74 128L88 112", "none", 2.2), 56, 96),
    ("cuboid", "the cuboid", "6 flat faces, like a packet drink", P("M106 88L118 76H156V164L144 176H106Z", "#8ccf9f", 2.4) + P("M106 88H144V176M144 88L156 76", "none", 2.2), 130, 58),
    ("cyl", "the cylinder", "2 flat circles and 1 curved surface", P("M176 110V170Q200 182 224 170V110Z", "#6fa8dc", 2.4) + E(200, 110, 24, 9, "#cfe3f5", 2.4), 200, 90),
    ("cone", "the cone", "1 flat circle, 1 curved surface and a point", P("M238 170L262 90L286 170Q262 182 238 170Z", "#e58a70", 2.4), 262, 72),
    ("sph", "the sphere", "only a curved surface: it rolls every way", E(318, 150, 25, 25, "#cfe08a", 2.4) + P("M296 146Q318 160 340 146", "none", 1.4), 318, 112)])
# ---- a window: right angles
PIC["fan"] = ("Angles on a stall sign", "", [
    ("right", "the right angle", "a square corner: your angle tester fits exactly", P("M40 200V90H150", "none", 5) + P("M40 112H62V90", "none", 4, GR) + HIT(70, 120, 28, 26), 96, 70),
    ("small", "the angle smaller than a right angle", "the tester sticks out: the arms are closer together", P("M150 200L190 120M150 200H236", "none", 5) + P("M178 200A28 28 0 0 0 162 175", "none", 5, OR) + HIT(180, 184, 26, 22), 204, 224),
    ("big", "the angle bigger than a right angle", "the arms are opened wider than the tester", P("M280 120L236 60M280 120H346", "none", 5) + P("M304 120A24 24 0 0 0 266 100", "none", 5, RD) + HIT(284, 104, 26, 22), 292, 146)])
# ---- a sepak takraw court
PIC["court"] = ("A court, seen from above", R(40, 40, 280, 160, "#8cc7a4", 0.1), [
    ("par", "the two long lines", "parallel lines: always the same distance apart. We write //", L(40, 40, 320, 40, BLU, 7) + L(40, 200, 320, 200, BLU, 7), 180, 222),
    ("perp", "the net and one long line", "perpendicular lines: they meet at a right angle. We write ⊥", L(180, 48, 180, 192, RD, 6) + P("M180 60H194V46", "none", 2.6), 232, 120),
    ("slant", "the path of the ball", "neither parallel nor perpendicular to the long lines", L(70, 170, 290, 74, OR, 4, "9 8") + E(290, 74, 8, 8, "#e9a13b", 2), 104, 128)])
# ---- a parallelogram slice of kueh
PIC["kueh"] = ("A slice of kueh, cut as a parallelogram", P("M80 60H300L250 180H30Z", "#f6d7de", 0.1), [
    ("par", "the top and the bottom", "one pair of parallel sides, and they are equal", L(80, 60, 300, 60, BLU, 7) + L(30, 180, 250, 180, BLU, 7), 190, 40),
    ("par2", "the two slanted sides", "the other pair of parallel sides, also equal", L(80, 60, 30, 180, GR, 7) + L(300, 60, 250, 180, GR, 7), 312, 132),
    ("ang", "the two marked corners at opposite ends", "opposite angles: they are equal", P("M106 60A26 26 0 0 1 70 84", "none", 5, OR) + P("M224 180A26 26 0 0 1 260 156", "none", 5, OR) + HIT(92, 78, 18, 16) + HIT(238, 162, 18, 16), 150, 104),
    ("co", "the corner at the bottom left", "it adds up to 180° with the top left corner, because they lie between parallel sides", P("M58 180A28 28 0 0 0 41 154", "none", 5, RD) + HIT(52, 170, 18, 16), 88, 210)])
# ---- a ramp
PIC["ramp"] = ("A ramp up to a lift lobby", P("M30 200H300V120Z", "#e6e1d6", 0.1) + R(300, 120, 50, 80, "#cfd8df", 2) + P("M284 200V184H300", "none", 2.4) + P("M96 200A66 66 0 0 0 93 181", "none", 4, OR) + T(116, 189, "θ", 18, "#8a4500"), [
    ("hyp", "the slope", "the hypotenuse: it faces the right angle and is the longest side", L(30, 200, 300, 120, RD, 7), 150, 136),
    ("opp", "the height of the ramp", "the opposite side: it does not touch θ", L(300, 120, 300, 200, BLU, 6), 300, 98),
    ("adj", "the ground under the ramp", "the adjacent side: it runs from θ to the right angle", L(30, 200, 300, 200, GR, 6), 170, 222)])
# ---- a bumboat and a lighthouse
PIC["ferry"] = ("From a bumboat to a lighthouse", R(0, 0, 360, 240, "#d3eaf2", 0) + P("M262 150Q290 128 330 146Q344 166 300 172Q262 170 262 150Z", "#cfe0b4", 1.6) + R(289, 118, 14, 30, "#fff", 1.8) + R(289, 126, 14, 6, RD, 0) + P("M72 74H110L102 88H82Z", "#7a4a22", 1.8) + E(92, 74, 4, 4, K, 0), [
    ("north", "the north line at the boat", "every bearing starts here", L(92, 74, 92, 24, K, 3.5) + P("M92 12L84 30H100Z", K, 1), 200, 20),
    ("bear", "the bearing of the lighthouse from the boat", "clockwise from north: 110°, always 3 digits", P("M92 44A30 30 0 0 1 120 85", "none", 6, OR) + HIT(116, 62, 18, 22), 250, 60),
    ("sight", "the line of sight", "the straight line between the two places", L(96, 76, 294, 146, RD, 4), 196, 138),
    ("back", "the angle for the way back", "180° more: a bearing of 290°", P("M296 124A24 24 0 1 1 274 138", "none", 6, GR) + L(296, 148, 296, 100, PU, 3) + P("M296 88L289 104H303Z", PU, 1), 280, 200)])
# ---- a stem-and-leaf diagram
_s = lambda y, s, l: T(96, y, s, 20) + "".join(T(140 + 24 * i, y, c, 20) for i, c in enumerate(l))
PIC["stem"] = ("Minutes 13 students waited for a bus", L(116, 36, 116, 176, K, 2.4) + _s(52, "", "3 5 8".split()) + _s(88, "1", "0 2 2 7 9".split()) + _s(124, "2", "1 4 6".split()) + _s(160, "", "0 5".split()), [
    ("st", "the stem 3", "it stands for 3 tens", T(96, 160, "3", 20, RD) + HIT(96, 160, 16, 16) + P("M82 146H108V174H82Z", "none", 2.4, RD), 52, 186),
    ("lf", "the leaf that shows 27 minutes", "stem 2 has 1, 4, 6: so 27 is not here, look again", "", 0, 0),
    ("key", "the key", "it tells you how to read a leaf: 1 | 2 means 12", R(200, 188, 146, 32, "#f7f1df", 2) + T(273, 205, "1 | 2 means 12", 15), 130, 206),
    ("zero", "the stem 0", "for the times below 10: 3, 5 and 8 minutes", T(96, 52, "0", 20, BLU) + HIT(96, 52, 16, 16) + P("M82 38H108V66H82Z", "none", 2.4, BLU), 60, 16)])
PIC["stem"][2].pop(1)
PIC["stem"][2].append(("mode", "the two equal leaves", "12 comes twice: it is the mode", R(152, 74, 48, 28, "none", 2.6, 6, RD) if False else P("M152 74H200V102H152Z", "none", 2.6, GR) + HIT(176, 88, 24, 14), 286, 92))
# ---- a matrix
_m = [["12", "5", "8"], ["7", "9", "3"]]
PIC["matrix"] = ("Drinks sold at two stalls", P("M96 60H82V188H96M284 60H298V188H284", "none", 3.4) + "".join(T(120 + 70 * j, 92 + 64 * i, _m[i][j], 26) for i in range(2) for j in range(3) if (i, j) != (1, 1)) + T(120, 40, "kopi", 14, "#555") + T(190, 40, "teh", 14, "#555") + T(260, 40, "bandung", 14, "#555") + T(42, 92, "Stall A", 14, "#555") + T(42, 156, "Stall B", 14, "#555"), [
    ("row", "the first row", "everything that Stall A sold", P("M98 72H282V112H98Z", "none", 3, RD) + HIT(190, 78, 90, 6), 326, 92, ),
    ("col", "the last column", "all the bandung, one number for each stall", P("M238 66H284V184H238Z", "none", 3, BLU) + HIT(276, 130, 8, 50), 262, 206),
    ("el", "the element in row 2, column 2", "9: the teh sold at Stall B", E(190, 156, 22, 20, "#ffe9c4", 2.4) + T(190, 157, "9", 26), 190, 192),
    ("ord", "the pair of brackets", "they hold a 2 × 3 matrix: rows first, then columns", P("M96 60H82V188H96M284 60H298V188H284", "none", 6, GR), 100, 220)])
# ---- vector geometry
PIC["vecgeo"] = ("M is the midpoint of AB", P("M60 190L300 190L130 50Z", "#f6f3ea", 0.1) + T(44, 196, "O", 18) + T(318, 196, "B", 18) + T(122, 34, "A", 18) + T(230, 112, "M", 18), [
    ("a", "the arrow from O to A", "the position vector a", L(60, 190, 130, 50, RD, 5) + P("M130 50L117 62L130 68Z", RD, 1) + T(78, 112, "a", 20, RD), 40, 140),
    ("b", "the arrow from O to B", "the position vector b", L(60, 190, 300, 190, BLU, 5) + P("M300 190L284 183V197Z", BLU, 1) + T(180, 208, "b", 20, BLU), 90, 226),
    ("ab", "the line from A to B", "the vector b − a: back along a, then along b", L(130, 50, 300, 190, K, 4), 282, 132),
    ("om", "the arrow from O to M", "½(a + b): halfway between a and b", L(60, 190, 215, 120, GR, 5) + P("M215 120L199 120L205 133Z", GR, 1), 160, 126)])
# ---- a fish tank
PIC["tank"] = ("A fish tank, 60 cm by 25 cm by 40 cm", P("M50 80V200H250L310 160V40H110L50 80Z", "#dff0f6", 0.1) + P("M50 80H250V200M250 80L310 40M50 80L110 40H310V160M50 80V200H250L310 160", "none", 1.8) + P("M110 40V160H310M110 160L50 200", "none", 1.4, "#8aa4ad") + T(150, 216, "60", 16) + T(292, 188, "25", 16) + T(328, 104, "40", 16), [
    ("base", "the diagonal of the base", "√(60² + 25²) = 65 cm: find it first", L(50, 200, 310, 160, BLU, 5), 176, 160),
    ("h", "the height at the far corner", "at right angles to every line in the base", L(310, 160, 310, 40, GR, 6), 330, 134),
    ("space", "the line from corner to corner", "√(65² + 40²) ≈ 76.3 cm", L(50, 200, 310, 40, RD, 5), 168, 104),
    ("ang", "the angle at the bottom corner", "tan θ = 40 ÷ 65, so θ ≈ 31.6°", P("M112 190A66 66 0 0 0 104 167", "none", 6, OR) + HIT(110, 178, 12, 12), 180, 18)])
# ---- y = |2x − 4|
PIC["modg"] = ("The graph of y = |2x − 4|", L(30, 190, 340, 190, K, 2.6) + L(90, 20, 90, 220, K, 2.6) + T(334, 208, "x", 16) + T(76, 24, "y", 16) + T(162, 208, "2", 15) + T(76, 114, "4", 15), [
    ("vert", "the sharp corner", "(2, 0): where 2x − 4 changes sign", E(162, 190, 8, 8, PU, 2) + HIT(162, 190, 14, 14), 162, 226),
    ("ref", "the reflected part", "here 2x − 4 is negative, so we use −(2x − 4)", L(56, 38, 158, 184, RD, 5), 44, 74),
    ("same", "the part that stays", "here 2x − 4 is positive, so nothing changes", L(166, 184, 268, 38, GR, 5), 300, 74),
    ("old", "the dashed line", "y = 2x − 4 before the modulus: negative values below the axis", L(156, 198, 138, 224, "#888", 4, "6 6") + HIT(146, 212, 10, 10), 230, 222)])
# ---- a complex number in polar form (52 px = 1)
PIC["argand"] = ("z = 1 + √3 i on an Argand diagram", L(40, 125, 340, 125, K, 2.4) + L(110, 14, 110, 232, K, 2.4) + T(326, 143, "Re", 14) + T(90, 22, "Im", 14), [
    ("z", "the point", "z = 1 + √3 i, or 2e^(iπ/3)", E(162, 35, 8, 8, RD, 2) + HIT(162, 35, 16, 16), 226, 30),
    ("mod", "the length of the line from 0", "the modulus: √(1 + 3) = 2", L(110, 125, 158, 42, BLU, 5), 256, 74),
    ("arg", "the angle", "the argument: π/3, measured anticlockwise from the real axis", P("M150 125A40 40 0 0 0 130 90", "none", 6, OR) + HIT(144, 106, 14, 14), 206, 104),
    ("con", "the mirror point below the axis", "the conjugate z* = 1 − √3 i: same modulus, argument −π/3", L(162, 47, 162, 206, "#aaa", 1.6, "4 5") + E(162, 215, 8, 8, PU, 2) + HIT(162, 215, 18, 14), 250, 190)])
