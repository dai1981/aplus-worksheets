# -*- coding: utf-8 -*-
"""Pictures for maths in Ireland (units that have no number figure): a farmyard, a round tower, a field gate, a ladder, the parts of a circle,
a ship and a lighthouse, a power, a shed from three sides, a sliotar in the air, two machines, a room, a histogram, Pascal's triangle."""
from pics_sci import P, E, R, T, HIT, K
BLU, GR, OR, RD, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#5b3fa8"
PIC, CV = {}, {}
def L(x1, y1, x2, y2, c=K, w=3, d=""): return "<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='%s' stroke-linecap='round' %s/>" % (x1, y1, x2, y2, c, w, d and "stroke-dasharray='%s'" % d)
# ---- a farmyard (position words)
_hen = lambda x, y: E(x, y, 14, 11, "#c9763d", 2) + E(x + 12, y - 11, 6, 6, "#c9763d", 1.8) + P("M%d %dl8 3l-8 3Z" % (x + 17, y - 13), "#f0b64a", 1.2) + P("M%d %dq3 -7 6 0" % (x + 9, y - 16), "#d2342a", 1.2) + E(x + 13, y - 12, 1.3, 1.3, K, 0) + L(x - 3, y + 11, x - 3, y + 18, K, 1.6) + L(x + 4, y + 11, x + 4, y + 18, K, 1.6)
PIC["farmyard"] = ("In the farmyard", R(0, 190, 360, 50, "#c9d9a8", 0) + R(28, 92, 104, 106, "#c4573c", 2.6) + P("M18 94L80 48L142 94Z", "#6d7680", 2.6) + R(60, 134, 40, 64, "#5c3a22", 2) + R(292, 170, 56, 28, "#9b6b43", 2.2, 3), [
    ("cock", "the cockerel", "what is on top of the roof", E(80, 34, 11, 9, "#d98a1f", 2) + E(89, 22, 5, 5, "#d98a1f", 1.6) + P("M93 21l7 2l-7 3Z", "#f7d774", 1) + P("M70 34q-12 -10 -4 -18q4 8 10 12Z", "#3b6d52", 1.6) + P("M86 18q3 -6 6 0", "#d2342a", 1.2) + L(80, 43, 80, 49, K, 2), 122, 30),
    ("calf", "the calf", "what is inside the shed, looking out", E(80, 158, 14, 17, "#f3ece0", 2) + E(80, 170, 9, 7, "#eab5a8", 1.6) + E(74, 153, 1.8, 1.8, K, 0) + E(86, 153, 1.8, 1.8, K, 0) + P("M66 146q-10 -2 -8 6q6 2 9 -1M94 146q10 -2 8 6q-6 2 -9 -1", "#8a5a3a", 1.6), 80, 214),
    ("dog", "the sheepdog", "what is between the shed and the wall", E(186, 176, 22, 12, "#33383d", 2) + E(208, 162, 9, 9, "#33383d", 2) + P("M212 164l10 3l-9 4Z", "#fff", 1.4) + P("M204 155l-2 -8l8 5Z", "#33383d", 1.4) + E(210, 160, 1.5, 1.5, "#fff", 0) + P("M164 172q-12 -8 -8 -18", "none", 4, "#33383d") + "".join(L(x, 186, x, 198, "#33383d", 4) for x in (174, 180, 194, 200)), 186, 140),
    ("hen", "the hen", "what is on top of the wall", _hen(318, 152), 318, 124),
    ("duck", "the duck", "what is in the puddle, in front of the shed", E(238, 220, 40, 11, "#a9d3ee", 1.8) + E(236, 208, 15, 9, "#fff", 2) + E(250, 197, 6, 6, "#fff", 1.8) + P("M255 197l9 2l-9 3Z", "#ee8a2c", 1.2) + E(251, 196, 1.3, 1.3, K, 0), 296, 222),
    ("plane", "the crow", "what is high above the wall", P("M262 62q14 -16 26 0q12 -16 28 -2q-16 -2 -26 12q-12 -12 -28 -10Z", "#2b2f33", 1.6), 290, 94)])
# ---- a round tower: cone on a cylinder
PIC["roundtower"] = ("A round tower, like the one at Glendalough", R(0, 204, 360, 36, "#bcd6a4", 0), [
    ("cone", "the cap on top", "a cone: it has one circular face and comes to a point", P("M148 78L180 14L212 78Q180 92 148 78Z", "#8b949c", 2.6), 262, 48),
    ("cyl", "the tall body", "a cylinder: round and the same width all the way up", P("M148 78Q180 92 212 78V206Q180 220 148 206Z", "#c9c2b2", 2.6) + "".join(P("M150 %dQ180 %d 210 %d" % (y, y + 13, y), "none", 0.8, "#a59d8b") for y in (100, 120, 182, 196)), 262, 128),
    ("door", "the door", "a rectangle: 4 sides and 4 right angles, set high above the ground", R(170, 142, 20, 34, "#5c3a22", 2), 98, 160),
    ("win", "the small window", "a triangle: 3 straight sides", P("M170 118L180 100L190 118Z", "#33383d", 2), 98, 110),
    ("stone", "the big stone", "a cuboid: 6 flat faces, like a cereal box lying down", P("M264 186L276 174H330L318 186Z", "#d5d0c4", 2) + P("M318 186L330 174V196L318 210Z", "#a8a294", 2) + R(264, 186, 54, 24, "#c1bbac", 2), 296, 158)])
# ---- a field gate: parallel, perpendicular, acute, obtuse, right
_gate = "".join(L(60, y, 300, y, "#8d9aa5", 6) for y in (92, 118, 144, 170)) + L(60, 66, 60, 196, "#8d9aa5", 7) + L(300, 66, 300, 196, "#8d9aa5", 7)
PIC["gate"] = ("A field gate", R(0, 200, 360, 40, "#bcd6a4", 0) + R(34, 40, 16, 164, "#9b6b43", 2.2, 2) + R(310, 40, 16, 164, "#9b6b43", 2.2, 2) + _gate, [
    ("par", "the top bar and the bottom bar", "parallel lines: always the same distance apart, so they never meet", L(60, 66, 300, 66, BLU, 8) + L(60, 196, 300, 196, BLU, 8), 180, 48),
    ("diag", "the brace", "a sloping line, not parallel and not perpendicular to the bars", L(60, 196, 300, 66, RD, 6), 196, 154),
    ("right", "the bottom right corner", "a right angle: the post and the bar are perpendicular", P("M300 174H278V196", "none", 5, GR) + HIT(286, 184, 18, 16), 262, 222),
    ("acute", "the angle under the brace, at the bottom left", "an acute angle: smaller than a right angle", P("M108 196A48 48 0 0 0 102 173", "none", 6, OR) + HIT(108, 184, 18, 16), 130, 222)])
# ---- a ladder against a wall
PIC["ladder"] = ("A ladder on level ground", R(290, 20, 26, 190, "#d9c7ae", 2) + "".join(L(290, y, 316, y, "#b7a07f", 1.4) for y in range(40, 210, 20)) + P("M274 206V190H290", "none", 2.4) + P("M176 206A40 40 0 0 0 159 172", "none", 3, OR) + T(192, 190, "A", 20, "#8a4500"), [
    ("hyp", "the ladder", "the hypotenuse: the longest side, across from the right angle", L(136, 206, 290, 50, "#b5752f", 8) + "".join(L(136 + 154 * t - 6, 206 - 156 * t - 6, 136 + 154 * t + 6, 206 - 156 * t + 6, "#7a4a22", 3) for t in (.12, .24, .36, .48, .6, .72, .84)), 180, 104),
    ("opp", "the wall side", "the opposite side: it does not touch angle A", L(290, 50, 290, 206, BLU, 6), 322, 14),
    ("adj", "the ground from the foot of the ladder to the wall", "the adjacent side: it touches angle A and the right angle", L(136, 206, 290, 206, GR, 6), 214, 228)])
# ---- parts of a circle
PIC["circleparts"] = ("A camogie centre circle, marked up", E(170, 122, 92, 92, "#eaf4e4", 2.4), [
    ("sector", "the slice", "a sector: two radii and the arc between them", P("M170 122L262 122A92 92 0 0 0 216 42Z", "#f3c58a", 2), 206, 96),
    ("arc", "the edge of the slice", "an arc: part of the circumference", P("M262 122A92 92 0 0 0 216 42", "none", 7, RD) + HIT(252, 80, 16, 24), 280, 66),
    ("chord", "the line inside that misses the centre", "a chord: it joins two points on the circle", L(90, 168, 216, 202, BLU, 5), 130, 160),
    ("seg", "the piece cut off by that line", "a segment: a chord and an arc, no centre point", P("M90 168A92 92 0 0 0 216 202Z", "#b9d7ee", 1.8), 140, 226),
    ("tan", "the line that touches the circle once", "a tangent: at right angles to the radius at that point", L(78, 20, 78, 226, PU, 5), 126, 14),
    ("diam", "the line through the centre", "a diameter: the longest chord, twice the radius", L(105, 57, 170, 122, GR, 5) + L(170, 122, 235, 187, GR, 5), 122, 98)])
# ---- a ship and Hook Lighthouse
PIC["hook"] = ("A ship and Hook Lighthouse", R(0, 0, 360, 240, "#dcedf7", 0) + P("M300 240Q262 214 282 184Q300 170 360 176V240Z", "#cfe0b4", 1.6) + R(293, 166, 14, 20, "#fff", 1.8) + R(293, 172, 14, 5, K, 0) + E(300, 190, 4, 4, K, 0) + E(120, 86, 5, 5, K, 0) + P("M84 84H112L106 96H90Z", "#7b8894", 1.6), [
    ("north", "the north line at the ship", "where every bearing starts", L(120, 86, 120, 28, K, 3.5) + P("M120 16L112 34H128Z", K, 1), 148, 26),
    ("bear", "the bearing of the lighthouse from the ship", "turn clockwise from north: 120°", P("M120 54A32 32 0 0 1 148 102", "none", 6, OR) + HIT(146, 74, 18, 22), 186, 66),
    ("sight", "the line of sight", "the straight line from the ship to the lighthouse", L(125, 89, 294, 187, RD, 4), 190, 154),
    ("north2", "the north line at the lighthouse", "parallel to the first north line", L(300, 162, 300, 104, PU, 3.5) + P("M300 92L292 110H308Z", PU, 1), 196, 216)])
# ---- a power
PIC["index"] = ("One power, three parts", T(232, 104, "means", 14, "#555") + T(238, 138, "2 × 2 × 2 × 2 × 2", 19) + T(238, 168, "= 32", 19), [
    ("base", "the base", "the number that is multiplied by itself", T(76, 142, "2", 96, GR) + HIT(76, 140, 28, 38), 76, 198),
    ("ind", "the index", "how many of the base are multiplied. Two or more are called indices", T(116, 86, "5", 50, RD) + HIT(116, 86, 18, 24), 116, 40),
    ("val", "the value", "what you get when you work it out: 32, not 2 × 5 = 10", HIT(238, 168, 34, 14) + P("M206 184H270", "none", 3, BLU), 238, 208)])
# ---- a shed and its three views
PIC["shed"] = ("A turf shed, drawn in 3D", P("M58 178H178L302 118V66L262 30L142 90Q136 92 118 72L58 124Z", "#fff", 0.1, "none"), [
    ("front", "the end wall with the point", "the front elevation: what you see from straight in front", P("M58 180V124L118 78L178 124V180Z", "#f3c58a", 2.6), 118, 208),
    ("roof", "the sloping roof", "part of the plan: from above you see it as a rectangle", P("M118 78L242 22L302 68L178 124Z", "#c4573c", 2.6), 258, 24),
    ("side", "the long wall", "part of the side elevation: a rectangle", P("M178 124L302 68V124L178 180Z", "#a9cfe8", 2.6), 262, 164),
    ("ridge", "the ridge", "one line on the plan, and the top edge of the side elevation", L(118, 78, 242, 22, PU, 6), 150, 34)])
# ---- a sliotar in the air: a quadratic in context
PIC["puck"] = ("The height of a sliotar after a puck", R(0, 200, 360, 40, "#bcd6a4", 0) + L(40, 24, 40, 200, K, 2.6) + L(40, 200, 340, 200, K, 2.6) + T(22, 30, "h", 17) + T(330, 222, "t", 17) + P("M40 180Q170 -96 316 200", "none", 3.4, "#7a4a22"), [
    ("start", "the point on the height axis", "t = 0: the height when it leaves the hurley", E(40, 180, 8, 8, RD, 2) + HIT(40, 180, 14, 14), 78, 180),
    ("max", "the top of the curve", "the maximum height: halfway between two times with equal heights", E(167, 46, 8, 8, BLU, 2) + HIT(167, 46, 16, 14), 167, 22),
    ("root", "where the sliotar lands", "h = 0: the positive root of the quadratic equation", E(316, 200, 8, 8, GR, 2) + HIT(316, 200, 14, 14), 236, 222),
    ("axis", "the dashed line", "the axis of symmetry of the curve", L(167, 58, 167, 198, OR, 3, "7 6") + HIT(167, 136, 12, 50), 208, 136)])
# ---- two function machines
PIC["machines"] = ("Two machines in a row: g(f(x))", L(18, 120, 48, 120, K, 3) + L(150, 120, 196, 120, K, 3) + L(298, 120, 344, 120, K, 3) + P("M48 120l-9 -6v12ZM196 120l-9 -6v12ZM346 120l-9 -6v12Z", K, 1), [
    ("in", "the input", "x = 3 goes in here", T(24, 98, "3", 26, RD) + HIT(24, 98, 16, 18), 28, 70),
    ("f", "the inner function", "f(x) = 2x works first: 3 becomes 6", R(50, 84, 98, 72, "#a9cfe8", 2.6, 10) + T(99, 122, "f: × 2", 21), 99, 180),
    ("mid", "the number in between", "f(3) = 6: it comes out of f and goes into g", T(172, 98, "6", 26, OR) + HIT(172, 98, 16, 18), 172, 66),
    ("g", "the outer function", "g(x) = x + 5 works second: 6 becomes 11", R(198, 84, 98, 72, "#f3c58a", 2.6, 10) + T(247, 122, "g: + 5", 21), 247, 180),
    ("out", "the output", "g(f(3)) = 11", T(324, 98, "11", 26, GR) + HIT(324, 98, 18, 18), 306, 60)])
# ---- a room with a string from corner to corner
PIC["room"] = ("A classroom, 8 m by 6 m by 3 m", P("M50 196H230L320 146V56H140L50 106Z", "#f7f3e8", 1.6) + P("M50 106H230V196M230 106L320 56", "none", 1.6) + P("M140 56V146H320M140 146L50 196", "none", 1.4, "#9aa7ad") + T(140, 216, "8", 17) + T(286, 184, "6", 17) + T(336, 104, "3", 17), [
    ("floor", "the diagonal of the floor", "find it first: √(8² + 6²) = 10 m", L(50, 196, 320, 146, BLU, 5), 240, 220),
    ("up", "the height of the room, in the far corner", "it is at right angles to every line on the floor", L(320, 146, 320, 56, GR, 6), 344, 136),
    ("str", "the string", "the diagonal of the room: √(10² + 3²) ≈ 10.4 m", L(50, 196, 320, 56, RD, 5), 166, 116),
    ("ang", "the angle between the string and the floor", "use tan: 3 ÷ 10, about 17°", P("M110 185A62 62 0 0 0 105 168", "none", 6, OR) + HIT(110, 176, 12, 12), 84, 138)])
# ---- a histogram with equal classes (Leaving Certificate)
_h = [(60, 40), (100, 90), (140, 130), (180, 80), (220, 30), (260, 20)]
PIC["histo"] = ("Minutes 39 students take to get to school", L(56, 24, 56, 200, K, 2.6) + L(56, 200, 330, 200, K, 2.6) + "".join(T(60 + 40 * i, 216, str(10 * i), 13) for i in range(7)) + "".join(L(52, 200 - 10 * f, 56, 200 - 10 * f, K, 1.6) + T(40, 200 - 10 * f, str(f), 12) for f in (4, 8, 12, 16)) + "".join(R(x, 200 - h, 40, h, "#dfe8ee", 2) for x, h in _h if x not in (140, 260)), [
    ("modal", "the tallest bar", "the modal class: 20 to 30 minutes, with 13 students", R(140, 70, 40, 130, "#f3c58a", 2), 160, 54),
    ("tail", "the last bar", "the tail: 2 students need 50 to 60 minutes, so the shape is not quite symmetric", R(260, 180, 40, 20, "#b9d7ee", 2), 280, 164),
    ("freq", "the scale at the side", "the frequency: how many students are in each class", L(56, 24, 56, 196, RD, 6), 132, 40),
    ("int", "the scale along the bottom", "the class intervals: equal widths and no gaps", L(60, 200, 300, 200, GR, 7), 190, 228)])
# ---- Pascal's triangle
_tri = lambda n, k: (180 + (2 * k - n) * 24, 34 + n * 38)
_pt = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
def _c(n, k, c, tc=K): x, y = _tri(n, k); return E(x, y, 17, 17, c, 1.8) + T(x, y + 1, str(_pt[n][k]), 17, tc)
PIC["pascal"] = ("Pascal’s triangle", "".join(_c(n, k, "#fff") for n in range(5) for k in range(n + 1) if (n, k) not in ((0, 0), (2, 0), (2, 1), (3, 1), (4, 2))) + T(48, 34, "n = 0", 13) + T(48, 186, "n = 4", 13), [
    ("top", "the top of the triangle", "(a + b)⁰ = 1", _c(0, 0, "#cfe8d4"), 218, 34),
    ("two", "two that make 3", "1 + 2 = 3: each number is the sum of the two above it", _c(2, 0, "#b9d7ee") + _c(2, 1, "#b9d7ee"), 292, 72),
    ("three", "the number under that pair", "3 = C(3, 1), the coefficient of a²b in (a + b)³", _c(3, 1, "#f3c58a"), 86, 148),
    ("six", "the middle of row 4", "6 = C(4, 2), the coefficient of a²b² in (a + b)⁴", _c(4, 2, "#f0b0a4"), 180, 222)])
# ---- line graph: a pot of tea
from pics_cs import cv
CV["kettle"] = cv("minutes after the tea is poured", "temperature (°C)", [[0, 92], [12, 72], [26, 55], [42, 42], [62, 32], [82, 26], [100, 23]], [
    ["Move the ball to where the tea is <b>cooling fastest</b>.", 0, 18, "The line is steepest at the start: the tea is much hotter than the kitchen."],
    ["Move the ball to where the temperature <b>hardly changes any more</b>.", 78, 100, "The line is nearly flat: the tea is almost as cool as the kitchen."]], sm=1, h="Steep means a quick change. Flat means almost no change.")
CV["walkhome"] = cv("minutes after 2:30 pm", "km from school", [[0, 0], [30, 45], [50, 45], [80, 92], [100, 92]], [
    ["Aoife walks home and stops to talk to Oisín. Move the ball to where she <b>stops to talk</b>.", 30, 50, "Time goes on but the distance stays the same, so the line is flat. The line goes up again afterwards."],
    ["Move the ball to where Aoife is <b>already at home</b>.", 80, 100, "The line is flat and does not go up again."],
    ["Move the ball to a time in the <b>first part of the walk</b>.", 0, 30, "The line goes up from 0: she gets further from school every minute."]], h="Is the distance growing here, or does it stay the same?")
# where the name of a part goes, and shorter names
_AT = {"farmyard": {"cock": (150, 30), "duck": (314, 222)}, "roundtower": {"win": (92, 110)},
 "gate": {"right": (268, 222), "acute": (110, 222, "the angle under the brace")},
 "ladder": {"opp": (300, 12, "the wall"), "adj": (214, 228, "the ground")},
 "circleparts": {"sector": (300, 146), "chord": (142, 218, "the line that misses the centre"), "seg": (262, 224, "the cut-off piece"), "diam": (180, 14), "tan": (182, 14, "the line that touches once"), "arc": (306, 40)},
 "hook": {"north": (204, 26), "bear": (252, 66, "the bearing of the lighthouse"), "sight": (150, 156)},
 "shed": {"roof": (92, 30)}, "puck": {"start": (134, 182), "axis": (222, 124)},
 "room": {"up": (276, 36, "the height of the room"), "str": (120, 36), "ang": (110, 226, "the angle at the floor")},
 "histo": {"freq": (276, 40), "tail": (296, 160)}, "pascal": {"top": (278, 34), "three": (296, 72, "the number under the pair")}}
for _k, _p in _AT.items(): PIC[_k] = PIC[_k][:2] + ([(x[0], (_p[x[0]] + (x[1],))[2] if x[0] in _p else x[1]) + tuple(x[2:4]) + (_p[x[0]][:2] if x[0] in _p else tuple(x[4:])) for x in PIC[_k][2]],)
