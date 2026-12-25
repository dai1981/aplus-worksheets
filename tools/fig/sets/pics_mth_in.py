# -*- coding: utf-8 -*-
"""Pictures for maths in India (units that have no number figure): a village yard, a rangoli of flat shapes, things of a potter and a sweet shop,
a kite and a ladder, a village map, a stepwell, a kite-flying triangle, a temple tower and its shadow, a tangent wheel, an ellipse, a histogram."""
from pics_sci import P, E, R, T, HIT, K
from pics_mth_sg import L
BLU, GR, OR, RD, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#5b3fa8"
PIC, CV = {}, {}
_cow = lambda x, y: E(x, y, 30, 17, "#f3ead9", 2.2) + E(x - 34, y - 10, 11, 9, "#f3ead9", 2.2) + P("M%d %dl-4 -9M%d %dl5 -9" % (x - 38, y - 18, x - 30, y - 18), "none", 2.2) + "".join(L(x + d, y + 14, x + d, y + 34, K, 3) for d in (-18, -8, 10, 20)) + E(x - 38, y - 11, 1.6, 1.6, K, 0) + E(x + 4, y - 4, 8, 5, "#a9774a", 0)
PIC["yard"] = ("A village yard", R(0, 0, 360, 170, "#dcecf5", 0) + R(0, 170, 360, 70, "#e3cf9f", 0) + R(20, 96, 96, 74, "#f0d3a4", 2.4) + P("M10 98L68 48L126 98Z", "#b5713a", 2.4) + R(56, 126, 24, 44, "#7a4a22", 2) + P("M290 170V92", "none", 14, "#8a5a32") + E(290, 70, 52, 42, "#6fae5a", 2.2), [
    ("roof", "the crow on the roof", "it is on top of the house", E(68, 38, 12, 8, "#2b2b2b", 0) + E(56, 32, 6, 6, "#2b2b2b", 0) + P("M50 32l-8 2l8 2Z", OR, 1), 100, 22),
    ("under", "the cow under the tree", "the tree is above it", _cow(286, 176), 286, 222),
    ("front", "the pot in front of the house", "it stands before the wall", P("M22 186Q10 206 26 218H50Q66 206 54 186Z", "#c9703f", 2.4) + E(38, 184, 17, 5, "#8a4a26", 2.2), 40, 222),
    ("between", "the dog between the pot and the cow", "the pot is on its left and the cow is on its right", E(160, 196, 20, 10, "#c98a45", 2.2) + E(140, 186, 9, 8, "#c98a45", 2.2) + L(150, 204, 150, 218, K, 3) + L(172, 204, 172, 218, K, 3) + P("M180 192q12 -4 10 -14", "none", 3) + E(137, 185, 1.4, 1.4, K, 0), 160, 222),
    ("above", "the kite above the tree and the house", "it flies higher than both", P("M176 14L198 40L176 66L154 40Z", RD, 2.2) + P("M176 66q12 20 -4 40", "none", 1.6), 216, 30)])
PIC["rangoli"] = ("A rangoli on the floor", R(0, 0, 360, 240, "#e7dccb", 0), [
    ("sq", "the square", "4 equal sides and 4 square corners", R(118, 58, 124, 124, "#f7d774", 2.6), 180, 200),
    ("circ", "the circle", "one curved line, no corners", E(180, 120, 44, 44, "#e58a70", 2.6), 180, 126),
    ("tri", "the triangle", "3 straight sides and 3 corners", P("M242 60L330 120L242 180Z", "#6fae7a", 2.6), 300, 190),
    ("rect", "the rectangle", "2 long sides, 2 short sides and 4 square corners", R(118, 16, 124, 36, "#8ab6e0", 2.6), 280, 38),
    ("oval", "the oval", "a curved shape that is longer one way", E(62, 120, 48, 26, "#c9a3dc", 2.6), 62, 164)])
PIC["mela"] = ("On a table at the mela", R(10, 180, 340, 14, "#a9774a", 2.4), [
    ("cube", "the dice", "a cube: 6 square faces, all the same", P("M22 138L34 124H78V166L66 180H22Z", "#fdfdfb", 2.4) + P("M22 138H66V180M66 138L78 124", "none", 2.2) + E(44, 159, 4, 4, K, 0) + E(32, 148, 3, 3, K, 0) + E(56, 170, 3, 3, K, 0), 50, 112),
    ("cuboid", "the brick", "a cuboid: 6 flat faces, long and not all the same", P("M92 150L106 136H172V166L158 180H92Z", "#c9603f", 2.4) + P("M92 150H158V180M158 150L172 136", "none", 2.2), 132, 124),
    ("cyl", "the drum (dholak)", "a cylinder: 2 flat circles and a curved surface", P("M190 118V170Q212 184 234 170V118Z", "#d98a1f", 2.4) + E(212, 118, 22, 8, "#fff3da", 2.4) + P("M190 126L201 172L212 126L223 172L234 126", "none", 1.4), 212, 98),
    ("cone", "the birthday cap", "a cone: a flat circle, a curved surface and a point", P("M246 172L268 86L290 172Q268 186 246 172Z", "#8ab6e0", 2.4) + E(268, 86, 5, 5, RD, 1.6), 268, 70),
    ("sph", "the laddoo", "a sphere: round on every side", E(322, 156, 24, 24, "#f0a93c", 2.4) + "".join(E(x, y, 2, 2, "#b5651d", 0) for x, y in ((314, 150), (328, 146), (332, 162), (318, 166))), 322, 120)])
PIC["linepic"] = ("Lines in a village", R(0, 0, 360, 190, "#dcecf5", 0) + R(0, 190, 360, 50, "#cfe0a8", 0) + R(40, 80, 70, 110, "#f0d3a4", 2.2), [
    ("st", "the pole", "a standing line (vertical)", L(180, 40, 180, 190, "#7a4a22", 8), 206, 60),
    ("sl", "the clothes line", "a sleeping line (horizontal)", L(180, 86, 340, 86, BLU, 5) + "".join(R(x, 86, 24, 30, c, 1.8) for x, c in ((210, "#e58a70"), (250, "#f7d774"), (290, "#8ccf9f"))), 280, 140),
    ("la", "the ladder", "a slanting line", L(118, 190, 92, 60, "#8a5a32", 5) + L(136, 190, 108, 60, "#8a5a32", 5) + "".join(L(118 - (190 - y) / 5, y, 136 - (190 - y) / 4.6, y, "#8a5a32", 3) for y in (170, 148, 126, 104, 82)), 146, 130),
    ("cu", "the rainbow", "a curved line", P("M20 70Q120 -40 220 40", "none", 9, RD) + P("M26 80Q122 -24 214 50", "none", 6, "#f0b64a"), 120, 34)])
PIC["gaon"] = ("A village map: 1 cm on the map is 100 m", R(0, 0, 360, 240, "#eef3df", 0) + L(20, 124, 340, 124, "#c9b98a", 16) + L(180, 20, 180, 224, "#c9b98a", 16) + P("M330 48L322 64H338Z", K, 1) + L(330, 62, 330, 84, K, 3) + T(330, 42, "N", 14), [
    ("sch", "the school", "north-west of the crossing", R(52, 44, 70, 44, "#f0b64a", 2.4) + P("M46 46L87 22L128 46Z", "#b5713a", 2.4), 86, 108),
    ("well", "the well", "north-east of the crossing", E(246, 68, 26, 14, "#8ab6e0", 2.6) + P("M220 68V84Q246 102 272 84V68", "none", 2.6), 246, 44),
    ("post", "the post office", "south-west of the crossing", R(56, 156, 62, 44, "#e58a70", 2.4) + R(78, 174, 18, 26, "#fff", 1.8), 88, 218),
    ("bus", "the bus stand", "south-east of the crossing", R(232, 158, 84, 36, "#6fae7a", 2.4) + E(252, 196, 8, 8, K, 0) + E(296, 196, 8, 8, K, 0) + R(240, 164, 60, 12, "#fff", 1.4), 274, 222),
    ("cross", "the crossing", "where the two roads meet", E(180, 124, 13, 13, "#fff", 2.6), 214, 146)])
PIC["patang"] = ("A kite on a tight string", P("M40 200H290V50Z", "#eaf3fb", 0.1) + P("M274 200V184H290", "none", 2.4) + P("M96 200A58 58 0 0 0 90 171", "none", 4, OR) + T(116, 190, "θ", 18, "#8a4500") + P("M290 18L308 48L290 78L272 48Z", "#e58a70", 2), [
    ("hyp", "the string", "the hypotenuse: it faces the right angle and is the longest side", L(40, 200, 286, 52, RD, 6), 140, 112),
    ("opp", "the height of the kite", "the opposite side: it does not touch θ", L(290, 80, 290, 200, BLU, 6), 326, 146),
    ("adj", "the distance along the ground", "the adjacent side: from θ to the right angle", L(40, 200, 290, 200, GR, 6), 170, 222)])
PIC["minar"] = ("A tower seen from the ground", R(0, 200, 360, 40, "#e3cf9f", 0) + P("M250 200L258 44H282L290 200Z", "#d9774a", 2.4) + "".join(L(254 + i, y, 286 - i, y, K, 1.6) for i, y in ((0, 160), (1, 120), (2, 80))), [
    ("sight", "the line of sight", "from the eye to the top of the tower", L(60, 186, 270, 46, RD, 4), 140, 104),
    ("elev", "the angle of elevation", "between the level line and the line of sight, when you look up", P("M106 186A46 46 0 0 0 98 160", "none", 6, OR) + HIT(110, 172, 24, 20), 146, 174),
    ("level", "the level line", "it runs straight out from the eye, parallel to the ground", L(60, 186, 250, 186, GR, 4, "9 7"), 186, 222),
    ("eye", "the eye of the observer", "every angle here is measured at this point", E(52, 186, 9, 9, "#f0c9a0", 2.4) + E(54, 186, 3, 3, K, 0), 34, 164),
    ("ht", "the height of the tower", "the side opposite the angle of elevation", L(308, 44, 308, 200, BLU, 5) + L(300, 44, 316, 44, BLU, 4) + L(300, 200, 316, 200, BLU, 4), 336, 120)])
PIC["pahiya"] = ("A wheel and a tight rope", E(140, 130, 76, 76, "#fdf6e6", 2.8) + E(140, 130, 4, 4, K, 0) + T(126, 126, "O", 15), [
    ("tan", "the tangent", "it touches the circle at exactly one point", L(60, 54, 340, 54, RD, 6), 300, 38),
    ("rad", "the radius to the point of contact", "it meets the tangent at a right angle", L(140, 130, 140, 57, BLU, 6) + P("M140 68H153V54", "none", 2.6), 176, 96),
    ("pt", "the point of contact", "the only point that the tangent and the circle share", E(140, 54, 7, 7, OR, 2.4), 140, 32),
    ("sec", "the secant", "it cuts the circle at two points", L(30, 176, 320, 156, GR, 5), 300, 184)])
PIC["ellip"] = ("An ellipse with its centre at O", L(14, 120, 346, 120, K, 1.8) + L(180, 14, 180, 226, K, 1.8) + E(180, 120, 130, 78, "none", 3), [
    ("maj", "the major axis", "the longest chord, length 2a", L(50, 120, 310, 120, RD, 7), 104, 106),
    ("mnr", "the minor axis", "length 2b, through the centre", L(180, 42, 180, 198, BLU, 7), 214, 70),
    ("foc", "the two foci", "the distances from any point of the curve to them add up to 2a", E(76, 120, 7, 7, OR, 2.2) + E(284, 120, 7, 7, OR, 2.2), 284, 146),
    ("ver", "the vertices", "the ends of the major axis", E(50, 120, 8, 8, "#fff", 3, ) + E(310, 120, 8, 8, "#fff", 3), 334, 100),
    ("lat", "a latus rectum", "the chord through a focus, at right angles to the major axis", L(284, 73, 284, 167, GR, 5), 306, 186)])
PIC["sapling"] = ("Heights of 40 saplings", L(46, 200, 344, 200, K, 2.4) + L(46, 200, 46, 24, K, 2.4) + "".join(T(x, 217, str(v), 13) for x, v in ((66, 20), (126, 30), (186, 40), (246, 50), (306, 60))) + "".join(T(34, 204 - 30 * i, str(4 * i), 12) for i in range(1, 6)), [
    ("mod", "the class with the highest bar", "30 to 40 cm: 16 saplings", R(126, 80, 60, 120, "#f0b64a", 2.4), 156, 70),
    ("few", "the class with the fewest saplings", "50 to 60 cm: 4 saplings", R(246, 170, 60, 30, "#8ccf9f", 2.4), 276, 160),
    ("oth", "the class 20 to 30 cm", "8 saplings", R(66, 140, 60, 60, "#8ab6e0", 2.4), 94, 130),
    ("fou", "the class 40 to 50 cm", "12 saplings", R(186, 110, 60, 90, "#e58a70", 2.4), 224, 102),
    ("yax", "the axis for the frequency", "it tells how many saplings are in each class", HIT(40, 60, 16, 50) + L(46, 24, 46, 110, PU, 6), 88, 34)])

# Class 5: a tangram (Chapter 7) and the plan of a garden fort (Chapter 14)
_tg = lambda t, f: P("M" + "L".join("%d %d" % (62 + x * .95, 6 + y * .95) for x, y in t) + "Z", f, 2.6)
PIC["tangram5"] = ("The seven tangram pieces in their square", R(62, 6, 228, 228, "#fff", 2.6), [
    ("big", "the two big triangles", "each of them is a quarter of the whole square", _tg(((0, 0), (240, 0), (120, 120)), "#f3ce8a") + _tg(((0, 0), (0, 240), (120, 120)), "#f3ce8a"), 176, 46),
    ("sq", "the small square", "it covers as much as two small triangles", _tg(((120, 120), (180, 60), (240, 120), (180, 180)), "#fff2b3"), 233, 124),
    ("par", "the parallelogram", "its opposite sides are parallel, but it has no right angle", _tg(((0, 240), (60, 180), (180, 180), (120, 240)), "#d9c5ea"), 146, 210),
    ("mid", "the middle triangle", "half as large as a big triangle", _tg(((240, 120), (240, 240), (120, 240)), "#bcd3f0"), 250, 212),
    ("sml", "the two small triangles", "four of them cover one big triangle", _tg(((240, 0), (240, 120), (180, 60)), "#f0a8a0") + _tg(((120, 120), (180, 180), (60, 180)), "#f0a8a0"), 176, 160)])
PIC["qila"] = ("The plan of an old fort, seen from above", R(0, 0, 360, 240, "#eef3df", 0) + R(40, 24, 250, 190, "#f7e7cf", 6) + P("M330 30L322 46H338Z", K, 1) + L(330, 44, 330, 72, K, 2.4) + T(330, 90, "N", 15), [
    ("gate", "the main gate", "in the middle of the west wall", R(30, 98, 22, 44, "#c2543f", 2.6), 78, 124),
    ("river", "the river", "it flows along the outside of the east wall", R(298, 104, 22, 136, "#8ab6e0", 2) + P("M304 130q5 6 10 0M304 160q5 6 10 0M304 190q5 6 10 0", "none", 1.8, "#fff"), 340, 170),
    ("garden", "the garden", "in the north-east corner of the fort", R(212, 34, 68, 56, "#8fc98a", 2.4) + L(246, 34, 246, 90, "#fff", 4) + L(212, 62, 280, 62, "#fff", 4), 246, 106),
    ("hall", "the hall of pillars", "in the centre of the fort", R(136, 98, 66, 44, "#e9b98a", 2.4) + "".join(E(148 + 14 * i, y, 3.4, 3.4, K, 0) for i in range(4) for y in (108, 132)), 169, 160),
    ("well", "the stepwell", "in the south-west corner of the fort", "".join(R(56 + 6 * i, 162 + 6 * i, 44 - 12 * i, 44 - 12 * i, c, 1.8) for i, c in enumerate(("#d9c9a4", "#c9b48a", "#8ab6e0"))), 78, 154)])
