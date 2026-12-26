# -*- coding: utf-8 -*-
"""Pictures for math in the Philippines (units without a number or geometry figure): fiesta banderitas and shapes, a tangram-like mat, a bangka race, things to
measure with a hand span, a plaza seen from above, a parol and other polygons, the nested sets of real numbers, a Venn diagram of two clubs, a line graph of tides."""
import math
from pics_sci import P, E, R, T, HIT, K
from pics_mth_sg import L
from pics_cs import cv
BLU, GR, OR, RD, YL, PU = "#2f7fc4", "#6fae7a", "#f0b64a", "#d9534a", "#f7d95e", "#a58bd0"
PIC, CV = {}, {}
pol = lambda x, y, r, n, f, a0=-90, w=3: P("M" + "L".join("%.1f %.1f" % (x + r * math.cos(math.radians(a0 + 360 * i / n)), y + r * math.sin(math.radians(a0 + 360 * i / n))) for i in range(n)) + "Z", f, w)
PIC["ph_fiesta"] = ("Fiesta day in the barangay", R(0, 0, 360, 190, "#d9effa", 0) + R(0, 190, 360, 50, "#cfe0a6", 0) + R(96, 84, 168, 106, "#fbeed3", 3) + P("M82 86L180 40L278 86Z", "#b9774a", 3) + P("M0 14Q180 44 360 14", "none", 2.4), [
    ("tri", "a triangle", "3 sides and 3 corners", P("M26 19H62L44 52Z", RD, 3), 44, 66),
    ("rect", "a rectangle that is not a square", "4 square corners, 2 long sides and 2 short sides", R(158, 124, 44, 66, "#8a5a32", 3), 180, 112),
    ("sq", "a square", "4 square corners and 4 equal sides", R(112, 104, 34, 34, BLU, 3), 129, 152),
    ("circ", "a round shape with no corners", "a circle", E(312, 150, 26, 26, YL, 3) + E(312, 150, 5, 5, K, 0), 312, 190),
    ("tilt", "a square that is turned", "it still has 4 equal sides and 4 square corners", P("M232 98L254 120L232 142L210 120Z", GR, 3), 232, 158)])
def bangka(x, y, c, n): return P("M%d %dQ%d %d %d %dL%d %dQ%d %d %d %dZ" % (x - 30, y, x, y + 20, x + 34, y - 4, x + 26, y + 11, x, y + 24, x - 24, y + 11), c, 2.2) + L(x, y + 8, x, y - 44, K, 2.6) + P("M%d %dL%d %dL%d %dZ" % (x + 2, y - 44, x + 2, y - 4, x + 26, y - 8), "#fff", 2) + L(x - 20, y + 23, x + 24, y + 23, "#8a5a32", 3) + T(x + 9, y - 16, n, 13)
_o = (("p5", "fifth"), ("p4", "fourth"), ("p3", "third"), ("p2", "second"), ("p1", "first"))
PIC["ph_race"] = ("A bangka race: the finish is on the right", R(0, 0, 360, 240, "#bfe3ee", 0) + L(346, 20, 346, 226, RD, 5) + T(328, 14, "Finish", 13) + "".join(P("M%d %dq8 -6 16 0t16 0" % (x, y), "none", 2, "#8cc3d6") for x, y in ((20, 60), (90, 214), (200, 40), (270, 200), (30, 160))), [
    (k, "the boat that is " + w, ("4 boats are in front of it", "3 boats are in front of it", "2 boats are in front of it", "1 boat is in front of it", "no boat is in front of it")[i], bangka(40 + 64 * i, 84 + (i % 2) * 92, (OR, GR, RD, PU, YL)[i], "CAEBD"[i]), 40 + 64 * i, 124 + (i % 2) * 92) for i, (k, w) in enumerate(_o)])
PIC["ph_long"] = ("How long are they? Each box is one hand span", R(0, 0, 360, 240, "#fff8ea", 0) + "".join(R(14 + 41.5 * i, 210, 41.5, 20, ("#f6d7b0", "#fbe9d0")[i % 2], 1.6) for i in range(8)), [
    ("walis", "the longest one", "the broom: 8 hand spans", L(20, 28, 210, 28, "#8a5a32", 7) + P("M210 14L346 6V50L210 42Z", "#d9b45f", 2.4) + "".join(L(222, 20 + 4 * i, 342, 12 + 8 * i, "#a9803a", 1) for i in range(5)), 120, 46),
    ("payong", "the one that is 5 hand spans long", "the umbrella: 5 boxes", P("M14 74L170 62L200 74L170 86Z", BLU, 2.4) + L(200, 74, 222, 74, K, 4), 262, 74),
    ("tsinelas", "the one that is 2 hand spans long", "the slipper: 2 boxes", P("M16 116Q14 100 40 102H80Q98 102 97 116T80 130H40Q14 132 16 116Z", RD, 2.4) + P("M30 116L64 104M30 116L64 128", "none", 3), 140, 116),
    ("sandok", "the one that is 3 hand spans long", "the ladle: 3 boxes", L(50, 156, 138, 156, "#8a5a32", 6) + E(32, 156, 18, 13, "#c98f52", 2.4), 184, 156),
    ("clip", "the shortest one", "the paper clip: much less than 1 box", P("M18 188H34Q42 188 42 194T34 200H22Q17 200 17 196T22 192H34", "none", 2.6, BLU), 74, 194)])
PIC["ph_plaza"] = ("You stand in the middle of the plaza and look at the church", R(0, 0, 360, 240, "#e8e2d0", 0) + E(180, 122, 66, 50, "#d2e6b8", 2.4) + E(180, 122, 13, 13, "#8d5a3a", 2.4) + P("M180 108V80M172 90L180 78L188 90", "none", 4), [
    ("simbahan", "what you see now", "the church, before any turn", R(150, 26, 60, 40, "#fff3da", 2.4) + P("M144 28L180 4L216 28Z", RD, 2.4) + R(172, 44, 16, 22, "#8a5a32", 2), 252, 34),
    ("paaralan", "what you see after a quarter turn clockwise", "the school", R(276, 100, 74, 44, YL, 2.4) + P("M270 102L313 80L356 102Z", GR, 2.4) + R(304, 118, 17, 26, "#fff", 2), 313, 160),
    ("palengke", "what you see after a half turn", "the market behind you", P("M144 190H216L226 208H134Z", BLU, 2.4) + R(142, 208, 76, 24, "#fff", 2.4), 262, 214),
    ("dagat", "what you see after a quarter turn counterclockwise", "the sea", R(0, 76, 74, 92, "#9ed2e6", 2.4) + "".join(P("M8 %dq8 -7 16 0t16 0t16 0" % y, "none", 2.4, "#fff") for y in (98, 122, 146)), 38, 184)])
_star = P("M" + "L".join("%.1f %.1f" % (62 + (42 if i % 2 == 0 else 17) * math.cos(math.radians(-90 + 36 * i)), 64 + (42 if i % 2 == 0 else 17) * math.sin(math.radians(-90 + 36 * i))) for i in range(10)) + "Z", OR, 3)
PIC["ph_polygons"] = ("Polygons at a parol maker’s table", R(0, 0, 360, 240, "#fdf6e8", 0), [
    ("star", "the polygon that is not convex", "a parol: 10 sides, and 5 angles are greater than 180°", _star, 62, 118),
    ("hexa", "the regular hexagon", "6 equal sides and 6 angles of 120°", pol(180, 62, 42, 6, GR), 180, 118),
    ("penta", "the regular pentagon", "5 equal sides and 5 angles of 108°", pol(298, 64, 42, 5, RD), 298, 118),
    ("octa", "the regular octagon", "8 equal sides and 8 angles of 135°", pol(62, 178, 42, 8, BLU, -67.5), 62, 230),
    ("irr", "the irregular quadrilateral", "4 sides of different lengths", P("M150 138L222 170L192 218L136 200Z", YL, 3), 180, 230),
    ("rhomb", "the shape with equal sides but unequal angles", "a rhombus: not regular, since its angles differ", P("M298 138L342 178L298 218L254 178Z", PU, 3), 298, 230)])
PIC["ph_real"] = ("The family of real numbers", R(6, 6, 348, 228, "#fff", 2.4, 12) + L(232, 6, 232, 234, K, 2.4), [
    ("irr", "the irrational numbers", "√2 and π: decimals that never end and never repeat", R(236, 10, 114, 220, "#f7d6d2", 0, 8) + T(293, 90, "√2", 19) + T(293, 130, "π", 21), 293, 28),
    ("rat", "the rational numbers", "fractions, and decimals that end or repeat", R(10, 10, 218, 220, "#dbe9f7", 2, 10) + T(48, 34, "3/4", 15) + T(186, 34, "−0.5", 15), 118, 34),
    ("int", "the integers", "whole numbers and their opposites", R(26, 54, 186, 166, "#dff0d8", 2, 10) + T(52, 74, "−3", 15), 124, 74),
    ("who", "the whole numbers", "zero and the counting numbers", R(44, 92, 150, 118, "#fdeebf", 2, 10) + T(66, 112, "0", 15), 128, 112),
    ("nat", "the natural numbers", "1, 2, 3 and so on: the counting numbers", R(62, 130, 114, 70, "#f9cfa0", 2, 10) + T(118, 180, "1, 2, 3 …", 15), 118, 148)])
PIC["ph_clubs"] = ("Two clubs of Grade 7", R(4, 4, 352, 232, "#fff", 2.4, 10) + E(136, 118, 96, 84, "#dbe9f7", 2.6) + E(224, 118, 96, 84, "#fbe3c6", 2.6), [
    ("both", "those who are in both clubs", "the intersection A ∩ B", P("M180 43Q232 84 232 118T180 193Q128 152 128 118T180 43Z", "#cfe6b0", 2.6) + T(180, 132, "Rica", 14) + T(180, 152, "Enzo", 14), 180, 100),
    ("onlya", "those who are only in the choir", "in A but not in B", HIT(84, 120, 38, 56) + T(84, 132, "Ana", 14) + T(84, 152, "Paolo", 14), 84, 100),
    ("onlyb", "those who are only in the dance troupe", "in B but not in A", HIT(276, 120, 38, 56) + T(276, 132, "Liza", 14) + T(276, 152, "Jomar", 14), 276, 100),
    ("none", "those who are in neither club", "in the universal set but outside both circles", R(20, 206, 104, 24, "#eee", 1.6, 6) + T(72, 218, "Carlo, Bea", 13), 190, 219)])
CV["ph_tide"] = cv("hours after 6 in the morning", "water level", [[0, 40], [18, 62], [34, 78], [48, 70], [66, 42], [84, 20], [100, 30]], [
    ["Boats leave at <b>high tide</b>. Move the ball to that time.", 29, 40, "The highest point of the line is high tide."],
    ["Children look for shells at <b>low tide</b>. Move the ball there.", 79, 90, "The lowest point of the line is low tide."],
    ["Move the ball to a time when the water is <b>falling</b>.", 40, 82, "The line goes down from left to right, so the water gets lower."],
    ["Move the ball to a time in the morning when the water is <b>rising</b>.", 0, 32, "The line goes up from left to right."]], sm=1, h="Up means more. Down means less.")
