# -*- coding: utf-8 -*-
"""Pictures for maths in South Africa (units that have no number figure): a rondavel yard, a painted Ndebele wall, a spaza shop shelf, children racing on
sports day, a grid map of a small town, a beadwork panel, Table Mountain and its cableway, the CAST diagram, a flagpole problem in space, a timeline of
payments, a rondavel as a cylinder and a cone, a diagram of quadrilaterals, a graph and its inverse."""
from pics_sci import P, E, R, T, HIT, K
from pics_mth_sg import L
BLU, GR, OR, RD, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#5b3fa8"
PIC, CV = {}, {}
def goat(x, y, c="#f7f3ea"): return E(x, y, 22, 13, c, 2.2) + E(x + 25, y - 11, 10, 8, c, 2.2) + P("M%d %dq-2 -10 -8 -12M%d %dq2 -10 -2 -14" % (x + 24, y - 18, x + 29, y - 18), "none", 2.2) + "".join(L(x + d, y + 10, x + d, y + 26, K, 3) for d in (-14, -6, 8, 15)) + E(x + 28, y - 12, 1.5, 1.5, K, 0)
def hen(x, y, c="#a9562f"): return E(x, y, 14, 10, c, 2) + E(x + 13, y - 11, 6, 6, c, 2) + P("M%d %dl7 3l-7 2Z" % (x + 18, y - 12), OR, 1) + P("M%d %dq3 -7 6 0Z" % (x + 9, y - 16), RD, 1) + L(x - 3, y + 9, x - 3, y + 17, OR, 2) + L(x + 4, y + 9, x + 4, y + 17, OR, 2)
_hut = lambda x, w, wall: R(x, 112, w, 66, wall, 2.4) + P("M%d 114L%d 52L%d 114Z" % (x - 14, x + w / 2, x + w + 14), "#c9a45a", 2.4) + R(x + w / 2 - 12, 136, 24, 42, "#6b4226", 2)
PIC["za_yard"] = ("A yard with a rondavel", R(0, 0, 360, 178, "#d6ebf7", 0) + R(0, 178, 360, 62, "#d9bf8a", 0) + _hut(40, 96, "#f3e4c8") + R(214, 142, 70, 9, "#8a5a32", 2) + R(220, 150, 7, 40, "#8a5a32", 1.6) + R(271, 150, 7, 40, "#8a5a32", 1.6), [
    ("top", "the hen on top of the roof", "it is higher than the walls", hen(88, 38), 88, 16),
    ("infront", "the goat in front of the hut", "the hut is behind the goat", goat(90, 196), 94, 224),
    ("ontable", "the pot on the table", "it stands on the table top", P("M232 122Q228 142 240 142H258Q270 142 266 122Z", "#3a3a3a", 2) + E(249, 121, 18, 5, "#555", 2), 249, 104),
    ("undertable", "the ball under the table", "the table is above it", E(249, 180, 13, 13, "#fff", 2.4) + P("M249 174l6 4l-2 7h-8l-2 -7Z", K, 0.6), 249, 212),
    ("next", "the bucket next to the table", "it stands beside the table", P("M300 156H336L330 192H306Z", BLU, 2.4) + P("M300 156Q318 132 336 156", "none", 2.4), 320, 212)])
PIC["za_wall"] = ("A painted Ndebele wall", R(0, 0, 360, 240, "#f4ead6", 0) + R(10, 10, 340, 214, "#fffdf6", 6) + L(180, 10, 180, 224, K, 4) + L(10, 118, 350, 118, K, 4), [
    ("tri", "the triangle", "3 straight sides and 3 corners", P("M30 100L94 26L158 100Z", RD, 5), 94, 82),
    ("sq", "the square", "4 equal sides and 4 square corners", R(230, 26, 76, 76, BLU, 5), 268, 64),
    ("rect", "the rectangle", "2 long sides, 2 short sides and 4 square corners", R(30, 140, 130, 58, "#f0b64a", 5), 95, 169),
    ("circ", "the circle", "one round line and no corners", E(268, 170, 40, 40, "#6fae7a", 5), 268, 170)])
PIC["za_shelf"] = ("On the shelf of a spaza shop", R(10, 178, 340, 14, "#8a5a32", 2.4) + R(20, 192, 12, 44, "#6b4226", 2) + R(328, 192, 12, 44, "#6b4226", 2), [
    ("box", "the box of matches", "a rectangular prism: 6 flat faces", P("M22 146L38 130H98V162L82 178H22Z", "#f0b64a", 2.4) + P("M22 146H82V178M82 146L98 130", "none", 2.2), 60, 116),
    ("tin", "the tin of beans", "a cylinder: 2 flat circles and 1 curved surface", P("M118 104V172Q142 184 166 172V104Z", RD, 2.4) + E(142, 104, 24, 9, "#e9e9e9", 2.4) + R(119, 124, 46, 26, "#fff3da", 0.1), 142, 82),
    ("ball", "the soccer ball", "a sphere: only a curved surface", E(212, 148, 30, 30, "#fff", 2.4) + P("M212 134l13 9l-5 15h-16l-5 -15Z", K, 1) + L(212, 118, 212, 134, K, 2) + L(225, 143, 240, 138, K, 2) + L(199, 143, 184, 138, K, 2), 212, 106),
    ("cone", "the ice-cream cone", "a cone: 1 flat circle, 1 curved surface and a point", P("M256 112H296L276 178Z", "#e0b070", 2.4) + E(276, 108, 20, 13, "#ffd6e2", 2.4), 276, 82),
    ("pyr", "the tent-shaped tea bag", "a pyramid: a flat base and faces that meet at one point", P("M306 176L330 116L346 164L336 176Z", "#cfe08a", 2.4) + L(330, 116, 336, 176, K, 2), 328, 100)])
def kid(x, top, n): return P("M%d 196V150Q%d 134 %d 134T%d 150V196Z" % (x - 13, x - 13, x, x + 13), top, 2.2) + E(x, 119, 12, 13, "#8d5a3a", 2.2) + P("M%d 116Q%d 98 %d 116Z" % (x - 12, x, x + 12), "#1d1d1d", 1.6) + R(x - 8, 152, 16, 17, "#fff", 1.6)
_race = (("p5", "fifth", "#e0a04a"), ("p4", "fourth", "#c56aa0"), ("p3", "third", "#6fae7a"), ("p2", "second", "#5b8fd0"), ("p1", "first", "#e0663f"))
PIC["za_race"] = ("Sports day: running to the finish on the right", R(0, 196, 360, 44, "#c9764a", 0) + L(0, 218, 360, 218, "#fff", 2.4) + L(338, 60, 338, 196, K, 4) + P("M338 62H300V88H338Z", "#fff", 2) + R(338, 62, 0, 0, K, 0) + P("M338 62h-12v8h12zM326 70h-12v9h12zM314 62h-14v8h14z", K, 0.5), [
    (a, "the child who is " + b, ("4 children are in front", "3 children are in front", "2 children are in front", "only 1 child is in front", "nobody is in front")[i], kid(32 + 58 * i, c, b), 32 + 58 * i, (90, 212)[i % 2]) for i, (a, b, c) in enumerate(_race)])
_g = lambda i, j: (52 + 56 * i, 188 - 44 * j)
PIC["za_town"] = ("A small town on a grid", R(24, 10, 280, 178 + 22, "#eef3df", 2.4) + "".join(L(24 + 56 * i, 10, 24 + 56 * i, 210, "#b9c7a4", 1.4) for i in range(1, 5)) + "".join(L(24, 10 + 50 * i, 304, 10 + 50 * i, "#b9c7a4", 1.4) for i in range(1, 4)) + "".join(T(52 + 56 * i, 224, c, 15) for i, c in enumerate("ABCDE")) + "".join(T(12, 185 - 50 * i, str(i + 1), 15) for i in range(4)) + P("M334 34L326 52H342Z", K, 1) + L(334, 50, 334, 76, K, 3) + T(334, 22, "N", 15), [
    ("school", "the school", "in block A4", R(32, 26, 40, 26, "#f0b64a", 2.2) + P("M28 27L52 13L76 27Z", RD, 2) + R(47, 36, 10, 16, "#fff", 1.4), 108, 40),
    ("clinic", "the clinic", "in block D3", R(198, 70, 44, 32, "#fff", 2.2) + P("M216 76h8v6h6v8h-6v6h-8v-6h-6v-8h6Z", RD, 0.8), 220, 86),
    ("taxi", "the taxi rank", "in block B2", R(86, 122, 46, 20, "#fff", 2.2) + R(86, 129, 46, 5, "#f0b64a", 0.6) + E(97, 143, 5, 5, K, 0) + E(122, 143, 5, 5, K, 0), 108, 118),
    ("spaza", "the spaza shop", "in block E1", R(258, 170, 40, 28, "#8ab6e0", 2.2) + R(264, 178, 28, 9, "#fff", 1.4), 278, 184),
    ("field", "the soccer field", "in block C1", R(142, 168, 44, 32, "#8fc98a", 2.2) + L(164, 168, 164, 200, "#fff", 2) + E(164, 184, 6, 6, "none", 1.6, "#fff"), 164, 184)])
_h = lambda x, y, s, f: P("M%s %sL%s %sL%s %sL%s %sL%s %sL%s %sZ" % sum(((round(x + s * a, 1), round(y + s * b, 1)) for a, b in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866))), ()), f, 2.6)
PIC["za_beads"] = ("A beadwork panel", R(0, 0, 360, 240, "#efe6d6", 0) + R(14, 14, 332, 206, "#fffdf6", 4), [
    ("hex", "the hexagon", "6 sides; copies of it fit together with no gaps", _h(76, 84, 44, "#f0b64a"), 76, 84),
    ("tri", "the triangle", "3 sides; 6 equal ones can be put together as a hexagon", P("M142 122L186 46L230 122Z", RD, 2.6), 186, 98),
    ("rho", "the rhombus", "4 equal sides; 2 equal triangles make it", P("M240 122L262 84L306 84L284 122Z", BLU, 2.6), 274, 104),
    ("tra", "the trapezium", "4 sides, only one pair is parallel; 3 equal triangles make it", P("M32 204L54 166H98L120 204Z", "#6fae7a", 2.6), 76, 190),
    ("circ", "the circle", "copies of it always leave gaps", E(186, 176, 32, 32, "#c9a3dc", 2.6), 186, 176),
    ("sq", "the square", "4 right angles; copies of it fit together with no gaps", R(250, 144, 62, 62, "#8ccfd0", 2.6), 281, 175)])
PIC["za_cable"] = ("The cableway up Table Mountain", R(0, 0, 360, 210, "#dcecf5", 0) + R(0, 206, 360, 34, "#cfe0a8", 0) + P("M250 206L262 60Q268 44 284 46H360V206Z", "#a9b3a0", 2.4) + P("M254 206V192H268", "none", 2.4) + P("M100 206A60 60 0 0 0 92 172", "none", 4, OR) + T(116, 190, "θ", 18, "#8a4500"), [
    ("hyp", "the cable", "the hypotenuse: the longest side, opposite the right angle", L(40, 206, 268, 48, RD, 6) + R(140, 116, 26, 18, "#fff", 2.2) + E(153, 125, 4, 4, BLU, 0), 128, 100),
    ("opp", "the height it climbs", "the opposite side: it faces θ", L(268, 50, 268, 206, BLU, 6), 296, 130),
    ("adj", "the level distance", "the adjacent side: it runs from θ to the right angle", L(40, 206, 268, 206, GR, 6), 158, 224)])
PIC["za_cast"] = ("The CAST diagram", L(180, 12, 180, 228, K, 2.4) + L(50, 120, 310, 120, K, 2.4) + T(322, 120, "0°", 14) + T(180, 234, "270°", 12) + T(32, 120, "180°", 13) + T(196, 10, "90°", 12), [
    ("q1", "quadrant 1", "0° to 90°: all three ratios are positive", R(186, 20, 116, 94, "#fff3c4", 0.1) + T(244, 66, "A", 34), 244, 98),
    ("q2", "quadrant 2", "90° to 180°: only sin is positive", R(58, 20, 116, 94, "#d6ecf7", 0.1) + T(116, 66, "S", 34), 116, 98),
    ("q3", "quadrant 3", "180° to 270°: only tan is positive", R(58, 126, 116, 94, "#e1f1dc", 0.1) + T(116, 172, "T", 34), 116, 204),
    ("q4", "quadrant 4", "270° to 360°: only cos is positive", R(186, 126, 116, 94, "#f7dcd4", 0.1) + T(244, 172, "C", 34), 244, 204)])
PIC["za_mast"] = ("A cellphone mast TB seen from A and C", P("M40 186L316 216L210 158Z", "#e6efd3", 0.1) + L(210, 158, 316, 216, BLU, 3) + T(26, 186, "A", 17) + T(332, 218, "C", 17) + T(226, 152, "B", 17) + T(210, 18, "T", 17), [
    ("mast", "the mast TB", "vertical: it makes 90° with AB and with CB", L(210, 30, 210, 158, RD, 7) + P("M198 160v-13h12", "none", 2), 184, 104),
    ("ab", "the line AB", "in the horizontal plane, on the ground", L(40, 186, 210, 158, BLU, 5), 140, 184),
    ("ac", "the line AC", "the side of triangle ABC that the sine rule or cosine rule often gives", L(40, 186, 316, 216, GR, 5), 170, 220),
    ("at", "the line of sight AT", "from A to the top of the mast", L(40, 186, 210, 30, PU, 5), 100, 100),
    ("el", "the angle of elevation at A", "angle TAB, in a vertical plane", P("M80 180A40 40 0 0 0 69 159", "none", 6, OR) + HIT(84, 168, 18, 16), 130, 158)])
PIC["za_time"] = ("Six equal deposits, one at the end of every month", L(24, 120, 340, 120, K, 3) + "".join(L(34 + 48 * i, 112, 34 + 48 * i, 128, K, 2.6) + T(34 + 48 * i, 144, str(i), 14) for i in range(7)), [
    ("t0", "T₀, today", "no money goes in yet", E(34, 120, 9, 9, "#fff", 3), 34, 100),
    ("first", "the first deposit", "it earns interest for 5 months", R(68, 62, 28, 34, "#8ccf9f", 2.2) + T(82, 79, "x", 17) + L(82, 96, 82, 112, GR, 3), 82, 46),
    ("last", "the last deposit", "it earns no interest at all", R(308, 62, 28, 34, "#f0b64a", 2.2) + T(322, 79, "x", 17) + L(322, 96, 322, 112, OR, 3), 322, 46),
    ("fv", "the future value F", "all six deposits with their interest, counted at month 6", R(250, 172, 100, 36, "#f7dcd4", 2.4) + T(300, 190, "F", 19) + L(322, 172, 322, 154, RD, 3), 226, 192)])
PIC["za_rond"] = ("A rondavel, ready to be measured", R(0, 206, 360, 34, "#d9bf8a", 0) + R(214, 158, 28, 48, "#6b4226", 2), [
    ("cone", "the thatched roof", "a cone: its curved surface is πrℓ", P("M84 110L180 26L276 110Q180 134 84 110Z", "#c9a45a", 2.6), 180, 92),
    ("cyl", "the round wall", "a cylinder: its curved surface is 2πrh", P("M104 116V200Q180 220 256 200V116Q180 134 104 116Z", "#f3e4c8", 2.6), 160, 164),
    ("sl", "the slant height ℓ", "from the tip of the roof down its side", L(180, 26, 276, 110, RD, 6), 246, 54),
    ("h", "the height of the wall", "straight up, at a right angle to the ground", L(70, 116, 70, 204, BLU, 5) + L(62, 116, 78, 116, BLU, 4) + L(62, 204, 78, 204, BLU, 4), 42, 160),
    ("r", "the radius of the floor", "from the centre to the wall", L(180, 226, 256, 226, GR, 6) + E(180, 226, 4, 4, K, 0), 290, 226)])
_X = lambda x: round(180 + 26 * x, 1); _Y = lambda y: round(150 - 26 * y, 1)
_cu = lambda f, a, b: "M" + "L".join("%s %s" % (_X(x), _Y(y)) for x, y in ((a + (b - a) * i / 40.0, f(a + (b - a) * i / 40.0)) for i in range(41)))
PIC["za_inv"] = ("y = 2ˣ and its inverse", L(40, 150, 330, 150, K, 1.8) + L(180, 12, 180, 230, K, 1.8) + T(336, 160, "x", 14) + T(192, 14, "y", 14), [
    ("exp", "the graph of y = 2ˣ", "it passes through (0; 1) and stays above the x-axis", P(_cu(lambda x: 2 ** x, -5, 2.3), "none", 6, RD), 98, 128),
    ("log", "the graph of y = log₂x", "it passes through (1; 0) and stays right of the y-axis", P("M" + "L".join("%s %s" % (_X(2 ** t), _Y(t)) for t in [-3 + 5.3 * i / 40.0 for i in range(41)]), "none", 6, BLU), 284, 120),
    ("mir", "the line y = x", "the mirror: each graph is the reflection of the other in it", L(_X(-2.8), _Y(-2.8), _X(4.8), _Y(4.8), GR, 4, "8 6"), 120, 220)])
PIC["za_cubic"] = ("A cubic graph", L(20, 150, 340, 150, K, 1.8) + L(150, 12, 150, 232, K, 1.8) + P("M" + "L".join("%.1f %.1f" % (171 + 65 * u, 114 - 33 * (u ** 3 - 3 * u)) for u in [-2.13 + 4.2 * i / 60.0 for i in range(61)]), "none", 4), [
    ("max", "the local maximum", "here f′(x) = 0 and f″(x) < 0".replace("<", "&lt;"), E(106, 48, 9, 9, RD, 2.4), 106, 24),
    ("min", "the local minimum", "here f′(x) = 0 and f″(x) > 0".replace(">", "&gt;"), E(236, 180, 9, 9, BLU, 2.4), 236, 206),
    ("inf", "the point of inflection", "here f″(x) = 0: the curve changes from concave down to concave up", E(171, 114, 9, 9, "#f0b64a", 2.4), 214, 104),
    ("yi", "the y-intercept", "here x = 0", E(150, 82.5, 8, 8, "#fff", 3), 196, 72)])
