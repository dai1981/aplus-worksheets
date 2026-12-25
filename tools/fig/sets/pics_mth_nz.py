# -*- coding: utf-8 -*-
"""Pictures for maths in New Zealand (units that have no number figure): a day at the domain, a school camp map with grid references, a box, a prism,
the sides of a right-angled triangle, a bearing, a power, a box in space."""
from pics_sci import P, E, R, T, HIT, K
BLU, GR, OR, RD = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f"
PIC, CV = {}, {}
def L(x1, y1, x2, y2, c=K, w=3, d=""): return "<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='%s' stroke-linecap='round' %s/>" % (x1, y1, x2, y2, c, w, d and "stroke-dasharray='%s'" % d)
def tree(x, y): return R(x - 7, y - 34, 14, 36, "#9a6a3c", 2) + E(x, y - 56, 30, 32, "#4f9d63") + "".join(E(x + a, y + b, 4, 4, "#d2342a", 0.8) for a, b in ((-14, -62), (6, -74), (14, -50), (-6, -44)))
# ---- a picnic at the domain (position words)
PIC["domain"] = ("At the domain", R(0, 196, 360, 44, "#bfe0b0", 0) + tree(46, 206) + tree(314, 206) + R(112, 128, 130, 12, "#c79055", 2.4, 3) + R(124, 140, 10, 62, "#c79055", 2) + R(220, 140, 10, 62, "#c79055", 2), [
    ("bird", "the bird", "what is on top of the table", E(176, 112, 20, 13, "#8a6a4a") + E(196, 101, 9, 9, "#8a6a4a") + P("M204 100L218 104L204 106Z", "#e9a13b", 1.6) + E(198, 99, 1.6, 1.6, K, 0) + L(172, 124, 172, 128, K, 2) + L(180, 124, 180, 128, K, 2)),
    ("cat", "the cat", "what is under the table", E(176, 184, 24, 14, "#e09a4a") + E(200, 172, 11, 10, "#e09a4a") + P("M192 165L193 153L200 162Z", "#e09a4a", 2) + P("M202 162L209 153L210 166Z", "#e09a4a", 2) + P("M152 182Q138 172 146 160", "none", 4, "#b5702a") + E(203, 171, 1.6, 1.6, K, 0)),
    ("kite", "the kite", "what is high above the table", P("M150 14L178 40L150 72L126 40Z", "#e0563f") + L(150, 14, 150, 72, K, 1.6) + L(126, 40, 178, 40, K, 1.6) + P("M150 72Q162 84 146 94", "none", 2, BLU)),
    ("ball", "the ball", "what is beside the table, next to the right-hand tree", E(262, 190, 14, 14, "#fff") + P("M250 184Q262 194 274 184M252 198Q262 188 272 198", "none", 1.8)),
    ("bag", "the bag", "what is between the left-hand tree and the table", R(78, 172, 28, 28, "#5b8fd0", 2.4, 5) + P("M84 172Q92 156 100 172", "none", 2.4) + R(84, 184, 16, 9, "#cfe0f5", 1.6, 2))])
# ---- a camp map with grid references
def cell(c, r): return 40 + "ABCDEF".index(c) * 50 + 25, 10 + (5 - r) * 40 + 20
_g = R(40, 10, 300, 200, "#e6f1dc", 2.4) + "".join(L(40 + i * 50, 10, 40 + i * 50, 210, "#a9bfa0", 1.2) for i in range(1, 6)) + "".join(L(40, 10 + i * 40, 340, 10 + i * 40, "#a9bfa0", 1.2) for i in range(1, 5)) + "".join(T(65 + i * 50, 224, c, 14) for i, c in enumerate("ABCDEF")) + "".join(T(26, 30 + i * 40, 5 - i, 14) for i in range(5)) + P("M340 74Q280 84 268 120Q256 164 196 210", "none", 12, "#8cc3e8")
def at(c, r, o): x, y = cell(c, r); return "<g transform='translate(%s %s)'>%s</g>" % (x, y, o)
PIC["campmap"] = ("A school camp", _g, [
    ("whare", "the wharenui", "the place at B4", at("B", 4, P("M-20 14V-2L0 -16L20 -2V14Z", "#c4573c") + P("M-23 0L0 -17L23 0", "none", 4, "#7a2a1b") + R(-5, 0, 10, 14, "#5c2417", 1.4))),
    ("tents", "the tents", "the place at D5", at("D", 5, P("M-20 12L-7 -10L6 12Z", "#f0b64a", 2) + P("M-4 12L8 -8L20 12Z", "#6fae7a", 2))),
    ("fire", "the campfire", "the place at C3", at("C", 3, L(-10, 12, 10, 6, "#7a4a22", 4) + L(-10, 6, 10, 12, "#7a4a22", 4) + P("M0 -14Q12 0 5 8H-5Q-12 0 0 -14Z", "#ee8a2c", 1.8))),
    ("bush", "the bush track", "the place at A1", at("A", 1, E(-8, 0, 11, 13, "#3f8a55", 1.8) + E(8, 2, 11, 12, "#5aa56c", 1.8))),
    ("fox", "the flying fox", "the place at C1", at("C", 1, L(-20, -12, 20, 2, K, 2) + L(0, -5, 0, 4, K, 2) + E(0, 8, 5, 5, "#e9a13b", 1.6))),
    ("wharf", "the wharf", "the place at F2", at("F", 2, R(-16, -5, 32, 10, "#b98a5a", 1.8) + L(-10, 5, -10, 14) + L(10, 5, 10, 14))),
    ("field", "the football goal", "the place at A5", at("A", 5, R(-17, -10, 34, 22, "#fff", 2.4) + L(-8, -10, -8, 12, "#aaa", 1) + L(0, -10, 0, 12, "#aaa", 1) + L(8, -10, 8, 12, "#aaa", 1)))])
# ---- a prism: tent shape
PIC["tent3d"] = ("A triangular prism, like a pup tent", "", [
    ("back", "the ground sheet", "the rectangular face it stands on", P("M40 196L142 196L318 150L216 150Z", "#d9cbb0", 2.4)),
    ("side", "a sloping face", "a face that is a rectangle, not a base", P("M91 74L267 28L318 150L142 196Z", "#a9cfe8")),
    ("base", "the triangle at the front", "one of the two matching bases, which gives the prism its name", P("M40 196L91 74L142 196Z", "#f3c58a")),
    ("edge", "the ridge", "an edge, where two sloping faces meet", L(91, 74, 267, 28, RD, 6)),
    ("vert", "the front bottom corner", "a vertex, where three edges meet", E(142, 196, 8, 8, "#5b3fa8", 1.6))])
# ---- right-angled triangle
PIC["trig"] = ("The sides, seen from angle θ", P("M60 200H290V60Z", "#f6f1e4", 0.1, "none") + P("M274 200V184H290", "none", 2.4) + P("M104 200A44 44 0 0 0 97 176", "none", 3, OR) + T(122, 186, "θ", 20, "#8a4500"), [
    ("hyp", "the hypotenuse", "the side across from the right angle, always the longest", L(60, 200, 290, 60, RD, 6) + T(160, 118, "H", 20, RD) + HIT(160, 118, 16, 16)),
    ("opp", "the opposite side", "the side that does not touch θ", L(290, 60, 290, 200, BLU, 6) + T(312, 130, "O", 20, BLU) + HIT(312, 130, 16, 16)),
    ("adj", "the adjacent side", "the side between θ and the right angle", L(60, 200, 290, 200, GR, 6) + T(178, 222, "A", 20, GR) + HIT(178, 222, 16, 14))])
# ---- bearing from a boat to a lighthouse
PIC["bearing"] = ("From the boat to the lighthouse", R(0, 0, 360, 240, "#dcedf7", 0) + E(110, 170, 5, 5, K, 0) + E(262, 82, 5, 5, K, 0), [
    ("north", "the north line at the boat", "where you start to turn", L(110, 170, 110, 40, K, 3.5) + P("M110 26L102 46H118Z", K, 1) + T(110, 14, "N", 16)),
    ("bear", "the bearing", "the clockwise angle from north to the line of sight, here 060°", P("M110 118A52 52 0 0 1 155 144", "none", 6, OR) + T(148, 112, "060°", 15, "#8a4500") + HIT(144, 122, 24, 20)),
    ("sight", "the line of sight", "the straight line that joins the two places", L(116, 166.5, 256, 85.5, RD, 4)),
    ("north2", "the north line at the lighthouse", "what you need to measure the bearing back", L(262, 82, 262, 30, "#5b3fa8", 3.5) + P("M262 18L254 38H270Z", "#5b3fa8", 1)),
    ("backb", "the back bearing", "060° + 180° = 240°, the way home", P("M262 60A22 22 0 1 1 243 93", "none", 6, GR) + T(312, 104, "240°", 15, "#1d6b40") + HIT(306, 100, 26, 16))])
# ---- a power
PIC["power"] = ("One term, five parts", T(258, 108, "is the same as", 13, "#555") + T(262, 140, "7 × x × x × x", 17), [
    ("coef", "the coefficient", "the number that multiplies the power", T(78, 124, "7", 84, BLU) + HIT(78, 124, 26, 40)),
    ("base", "the base", "what gets multiplied by itself", T(128, 128, "x", 88, GR) + HIT(128, 130, 24, 34)),
    ("exp", "the exponent", "how many times the base is used as a factor", T(168, 82, "3", 46, RD) + HIT(168, 82, 18, 24))])
# ---- three directions in space
PIC["box3d"] = ("A shipping container, seen in space", P("M70 190H230L300 150V60H140L70 100Z", "#eef4f8", 1.6) + P("M70 100H230V190M230 100L300 60", "none", 1.6) + P("M70 190L140 150H300M140 150V60", "none", 1.4, "#9aa7ad"), [
    ("i", "the i component", "how far you go along", L(70, 190, 230, 190, RD, 6) + T(150, 210, "4i", 18, RD) + HIT(150, 210, 18, 14)),
    ("j", "the j component", "how far you go back", L(230, 190, 300, 150, GR, 6) + T(284, 186, "3j", 18, GR) + HIT(284, 186, 18, 14)),
    ("k", "the k component", "how far you go up", L(300, 150, 300, 60, BLU, 6) + T(324, 106, "2k", 18, BLU) + HIT(324, 106, 18, 14)),
    ("r", "the vector r", "the straight way from corner to corner, √(16 + 9 + 4) long", L(70, 190, 300, 60, OR, 5) + T(170, 118, "r", 20, "#8a4500") + HIT(170, 118, 14, 14))])
# where the name of a part goes
_AT = {"domain": {"bird": (216, 82), "cat": (176, 218), "kite": (214, 40), "ball": (268, 222), "bag": (78, 222)},
 "campmap": {"whare": (118, 74), "tents": (218, 58), "fire": (170, 134), "bush": (84, 168), "fox": (170, 168), "wharf": (296, 174), "field": (98, 54)},
 "tent3d": {"back": (234, 206), "side": (206, 112), "base": (82, 218), "edge": (180, 22), "vert": (176, 218)},
 "trig": {"hyp": (112, 86), "opp": (290, 40), "adj": (232, 226)},
 "bearing": {"north": (60, 72), "bear": (196, 128), "sight": (214, 150), "north2": (268, 14), "backb": (296, 132)},
 "power": {"coef": (72, 176), "base": (128, 186), "exp": (184, 42)},
 "box3d": {"i": (92, 226), "j": (290, 214), "k": (306, 40), "r": (134, 94)}}
for _k, _p in _AT.items(): PIC[_k] = PIC[_k][:2] + ([tuple(x[:4]) + _p[x[0]] for x in PIC[_k][2]],)
