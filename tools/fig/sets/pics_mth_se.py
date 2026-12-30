# -*- coding: utf-8 -*-
"""Pictures for maths in Sweden (units without a number figure): a red cottage and a tractor made of shapes, a cat and things around a table, solids on a fika table, a cuboid and its parts, quadrilaterals,
the parts of a circle and of a sector, the net of a box, a triangle ABC, graphs with a hole, a maximum and asymptotes, a cooling cup, a small network of ferry lines."""
from math import sin, cos, pi, exp
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#ea7a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2 = "#a9cdec", "#9bcf9f", "#f9d3a4", "#f3b6a4", "#c9b1ea"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def dash(x1, y1, x2, y2, c="#8a948d", w=2): return L(x1, y1, x2, y2, c, w, "6 5")
def curve(f, a, b, X, Y, c=BLU, w=4, n=80): return P("M" + "L".join("%.1f %.1f" % (X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)), "none", w, c)
SKY = R(0, 0, 360, 190, "#e3f0f8", 0) + R(0, 190, 360, 50, "#b9d9a5", 0)
# ---- förskoleklass: röd stuga
PIC["se_stuga"] = ("En röd stuga av figurer", SKY + R(96, 110, 150, 82, "#b8402e", 3), [
    ("tri", "triangel", "taket har 3 sidor och 3 hörn", P("M82 112L171 40L260 112Z", "#4b4f56", 3), 171, 26), ("rek", "rektangel", "dörren har 2 långa och 2 korta sidor", R(188, 134, 32, 58, "#fff", 3) + D(212, 164, 3), 206, 208),
    ("kva", "kvadrat", "fönstret har 4 lika långa sidor", R(118, 130, 40, 40, "#fff", 3) + L(138, 130, 138, 170, K, 2) + L(118, 150, 158, 150, K, 2), 138, 208), ("cir", "cirkel", "solen är rund och har inga hörn", E(314, 48, 24, 24, YE, 3), 314, 90)])
# ---- åk 1: traktor
PIC["se_traktor"] = ("En traktor av figurer", SKY + L(0, 190, 360, 190, K, 3) + R(238, 74, 9, 34, K, 0), [
    ("kva", "kvadrat", "hytten: 4 lika långa sidor och 4 hörn", R(116, 42, 66, 66, B2, 3), 78, 66), ("rek", "rektangel", "motorn: 4 hörn, men bara två och två sidor är lika långa", R(116, 108, 156, 50, RD, 3), 212, 132),
    ("tri", "triangel", "plogen: 3 sidor och 3 hörn", P("M284 188V138L332 188Z", OR, 3), 320, 134), ("cir", "cirkel", "hjulen: inga hörn, därför rullar de", E(150, 158, 32, 32, "#4b4f56", 3) + E(150, 158, 12, 12, YE, 2) + E(246, 168, 21, 21, "#4b4f56", 3) + E(246, 168, 8, 8, YE, 2), 198, 214)])
# ---- förskoleklass: lägesord
_kat = E(180, 88, 24, 15, "#8f8a84", 2.4) + E(204, 74, 12, 11, "#8f8a84", 2.4) + P("M196 66L197 55L204 63ZM206 63L212 55L213 67Z", "#8f8a84", 2) + D(208, 73, 2) + P("M156 88Q140 80 146 64", "none", 5, "#8f8a84")
PIC["se_bord"] = ("Var är sakerna?", R(0, 0, 360, 196, "#fdf6e6", 0) + R(0, 196, 360, 44, "#d9c7a8", 0) + R(110, 103, 140, 12, WO, 2.4) + R(120, 115, 10, 82, WO, 2.4) + R(230, 115, 10, 82, WO, 2.4) + R(290, 152, 58, 46, O2, 2.4), [
    ("pa", "på bordet", "katten sitter på bordet", _kat, 250, 74), ("un", "under bordet", "bollen ligger under bordet", E(180, 180, 16, 16, RD, 2.4) + P("M165 176Q180 184 195 176", "none", 2), 180, 146),
    ("ov", "över bordet", "lampan hänger över bordet", L(180, 0, 180, 16, K, 3) + P("M160 34Q180 2 200 34Z", YE, 2.4) + E(180, 36, 6, 5, "#fff", 1.8), 250, 24), ("br", "bredvid bordet", "stolen står bredvid bordet", R(40, 150, 46, 9, BLU, 2.4) + R(40, 98, 8, 100, BLU, 2.4) + R(78, 159, 8, 39, BLU, 2.4), 58, 218),
    ("i", "i lådan", "nallen sitter i lådan", E(319, 136, 16, 14, WO, 2.4) + E(306, 124, 6, 6, WO, 2) + E(332, 124, 6, 6, WO, 2) + D(313, 134, 2) + D(325, 134, 2) + E(319, 141, 3, 2, K, 0) + R(290, 152, 58, 46, O2, 2.4), 318, 216)])
# ---- åk 2: fikabordet
PIC["se_fika"] = ("Kroppar på fikabordet", R(0, 0, 360, 184, "#fdf6e6", 0) + R(0, 184, 360, 56, "#d8b98d", 0) + L(0, 184, 360, 184, K, 3), [
    ("rat", "rätblock", "mjölkpaketet: 6 sidoytor som är rektanglar", R(18, 84, 42, 100, "#fff", 2.4) + P("M18 84L30 70H72L60 84Z", G2, 2.4) + P("M60 84L72 70V170L60 184Z", GR, 2.4) + T(39, 132, "mjölk", 10), 46, 210),
    ("cyl", "cylinder", "burken: två runda ytor och en böjd", P("M92 106V174Q121 192 150 174V106Z", OR, 2.4) + E(121, 106, 29, 11, O2, 2.4), 121, 210), ("kub", "kub", "sockerbiten: 6 lika stora kvadrater", R(172, 146, 38, 38, "#fff", 2.4) + P("M172 146L183 134H221L210 146Z", "#eef3f7", 2.4) + P("M210 146L221 134V172L210 184Z", "#cfd9e2", 2.4), 196, 116),
    ("klo", "klot", "apelsinen: rund åt alla håll", E(258, 160, 24, 24, OR, 2.4) + P("M258 136Q262 128 270 128", "none", 2.6, GR), 258, 210), ("kon", "kon", "festhatten: en rund yta och en spets", P("M294 178L322 92L350 178Q322 192 294 178Z", PU, 2.4) + E(322, 90, 7, 7, YE, 2), 322, 210)])
# ---- åk 3: rätblockets delar
PIC["se_ratblock"] = ("Ett rätblock och dess delar", W0 + dash(70, 200, 118, 150) + dash(118, 150, 298, 150) + dash(118, 150, 118, 40) + P("M118 40H298V150", "none", 2.6), [
    ("sid", "sidoyta", "en platt yta; ett rätblock har 6", R(70, 90, 180, 110, B2, 2.6), 160, 144), ("kan", "kant", "där två sidoytor möts; det finns 12", L(250, 90, 298, 40, OR, 7) + L(250, 200, 298, 150, K, 2.6) + L(70, 90, 118, 40, K, 2.6), 316, 78), ("hor", "hörn", "där tre kanter möts; det finns 8", D(70, 90, 8, RD) + D(250, 200, 8, RD) + D(298, 150, 8, RD), 44, 74)])
# ---- åk 3-4: fyrhörningar
PIC["se_fyr"] = ("Fyrhörningar och en som smitit in", W0, [
    ("kva", "kvadrat", "4 lika långa sidor och 4 räta vinklar", R(24, 26, 70, 70, B2, 3) + P("M24 84H36V96", "none", 1.8), 59, 114), ("rek", "rektangel", "4 räta vinklar, två och två sidor lika långa", R(126, 36, 104, 56, G2, 3) + P("M126 80H138V92", "none", 1.8), 178, 114),
    ("rom", "romb", "4 lika långa sidor men sneda vinklar", P("M300 22L340 62L300 102L260 62Z", O2, 3), 300, 120), ("par", "parallellogram", "motstående sidor är parallella", P("M52 146H146L118 206H24Z", P2, 3), 84, 224),
    ("tra", "parallelltrapets", "två sidor är parallella", P("M184 146H236L264 206H160Z", YE, 3), 210, 224), ("tri", "triangel", "bara 3 hörn, alltså ingen fyrhörning", P("M312 146L346 206H282Z", R2, 3), 314, 224)])
# ---- åk 5: cirkeln
PIC["se_cirkel"] = ("Cirkelns delar", W0 + E(180, 122, 92, 92, "#f3f8fc", 0), [
    ("omk", "omkrets", "hela vägen runt cirkeln", P("M180 30A92 92 0 1 1 179.9 30Z", "none", 7, BLU), 316, 58), ("dia", "diameter", "tvärs över, genom medelpunkten", L(88, 122, 272, 122, RD, 6), 128, 142), ("rad", "radie", "från medelpunkten ut till cirkeln", L(180, 122, 224, 41, GR, 6), 174, 72), ("med", "medelpunkt", "lika långt till alla punkter på cirkeln", D(180, 122, 8, K), 214, 146)])
# ---- åk 6: utvikning
PIC["se_utvik"] = ("Utvikning av en ask", W0, [
    ("bot", "botten", "rektangeln i mitten", R(124, 88, 112, 66, YE, 3), 180, 121), ("lan", "långsidor", "sitter mot bottens långa kanter", R(124, 50, 112, 38, B2, 3) + R(124, 154, 112, 38, B2, 3), 180, 70), ("kor", "kortsidor", "sitter mot bottens korta kanter", R(86, 88, 38, 66, O2, 3) + R(236, 88, 38, 66, O2, 3), 302, 166),
    ("loc", "lock", "lika stort som botten", R(124, 192, 112, 44, G2, 3), 180, 214)])
# ---- åk 9: cirkelsektor
def _c(a, r=100, x=130, y=122): return (x + r * cos(a * pi / 180), y - r * sin(a * pi / 180))
_a, _b = _c(80), _c(10)
PIC["se_sektor"] = ("En cirkelsektor", W0 + E(130, 122, 100, 100, "#f6f8f7", 2), [
    ("sek", "cirkelsektor", "tårtbiten mellan två radier", P("M130 122L%.1f %.1fA100 100 0 0 1 %.1f %.1fZ" % (_a + _b), YE, 2.4), 172, 80), ("bag", "cirkelbåge", "den krökta kanten på biten", P("M%.1f %.1fA100 100 0 0 1 %.1f %.1f" % (_a + _b), "none", 7, RD), 262, 36),
    ("rad", "radie", "de två raka kanterna", L(130, 122, _a[0], _a[1], GR, 6) + L(130, 122, _b[0], _b[1], GR, 6), 108, 68), ("vin", "medelpunktsvinkel", "berättar hur stor del av varvet det är", P("M%.1f %.1fA34 34 0 0 1 %.1f %.1f" % (_c(80, 34) + _c(10, 34)), "none", 5, BLU), 180, 146)])
# ---- triangel ABC
PIC["se_abc"] = ("Triangeln ABC", W0 + P("M60 190H310L150 46Z", "#eef5fb", 0) + T(44, 200, "A", 18) + T(326, 200, "B", 18) + T(146, 28, "C", 18), [
    ("a", "sidan a", "står mitt emot vinkeln A", L(310, 190, 150, 46, RD, 6), 256, 108), ("b", "sidan b", "står mitt emot vinkeln B", L(60, 190, 150, 46, GR, 6), 74, 108), ("c", "sidan c", "står mitt emot vinkeln C", L(60, 190, 310, 190, BLU, 6), 190, 216),
    ("va", "vinkeln A", "ligger mellan sidorna b och c", P("M94 190A34 34 0 0 0 78 161L60 190Z", YE, 2.4), 124, 170), ("vc", "vinkeln C", "ligger mellan sidorna a och b", P("M135 70A28 28 0 0 0 171 65L150 46Z", O2, 2.4), 160, 88)])
# ---- gränsvärde: hål i grafen
def _X(x): return 70 + 60 * x
def _Y(y): return 206 - 36 * y
_ax = L(30, 206, 340, 206, K, 2.4) + L(70, 10, 70, 230, K, 2.4)
PIC["se_hal"] = ("Grafen till f(x) = (x² − 4)/(x − 2)", W0 + _ax + L(_X(-.5), _Y(1.5), _X(3.2), _Y(5.2), BLU, 4) + T(_X(2), 222, "2", 14) + T(54, _Y(4), "4", 14), [
    ("hal", "hålet i grafen", "f(2) finns inte, för nämnaren blir 0", E(_X(2), _Y(4), 8, 8, "#fff", 3), 262, 90), ("van", "från vänster", "x = 1,9 ger 3,9 och x = 1,99 ger 3,99", D(_X(1.5), _Y(3.5), 7, GR), 112, 66), ("hog", "från höger", "x = 2,1 ger 4,1 och x = 2,01 ger 4,01", D(_X(2.5), _Y(4.5), 7, OR), 276, 48),
    ("gra", "gränsvärdet 4", "höjden som grafen närmar sig från båda håll", dash(70, _Y(4), 182, _Y(4), RD, 3), 118, 46)])
# ---- optimering: hage vid en mur
PIC["se_max"] = ("Arean A(x) = 40x − 2x²", W0 + _ax + curve(lambda x: 40 * x - 2 * x * x, 0, 20, lambda x: 70 + 12 * x, lambda y: 206 - .85 * y) + T(330, 222, "x (m)", 12) + T(108, 16, "area (m²)", 12), [
    ("max", "största arean", "här är A′(x) = 0 och tangenten är vågrät", L(150, 36, 230, 36, RD, 3) + D(190, 36, 8, RD), 270, 26), ("vax", "arean växer", "A′(x) är positiv", curve(lambda x: 40 * x - 2 * x * x, 1, 7, lambda x: 70 + 12 * x, lambda y: 206 - .85 * y, GR, 7), 146, 130), ("avt", "arean minskar", "A′(x) är negativ", curve(lambda x: 40 * x - 2 * x * x, 13, 19, lambda x: 70 + 12 * x, lambda y: 206 - .85 * y, OR, 7), 234, 152),
    ("nol", "ingen hage alls", "x = 0 eller x = 20 ger arean 0", D(70, 206, 7, PU) + D(310, 206, 7, PU), 296, 186)])
# ---- asymptoter
def _U(x): return 150 + 30 * x
def _V(y): return 130 - 20 * y
_f = lambda x: 1 + 2 / (x - 1)
PIC["se_asy"] = ("Grafen till y = 1 + 2/(x − 1)", W0 + L(20, 130, 344, 130, K, 2.4) + L(150, 10, 150, 232, K, 2.4) + curve(_f, -4.2, .58, _U, _V) + curve(_f, 1.4, 6.3, _U, _V), [
    ("lod", "lodrät asymptot x = 1", "där nämnaren blir 0", dash(180, 10, 180, 232, RD, 4), 262, 216), ("vag", "vågrät asymptot y = 1", "värdet när x är mycket stort", dash(20, 110, 344, 110, GR, 4), 82, 92), ("nol", "nollstället x = −1", "här skär grafen x-axeln", D(120, 130, 8, OR), 80, 150), ("pun", "punkten (3, 2)", "1 + 2/2 = 2", D(240, 90, 8, PU), 288, 82)])
# ---- avsvalning
PIC["se_kaffe"] = ("Kaffe som svalnar, y′ = −k(y − 20)", W0 + L(50, 210, 344, 210, K, 2.4) + L(50, 12, 50, 210, K, 2.4) + curve(lambda t: 20 + 65 * exp(-.055 * t), 0, 56, lambda t: 50 + 5 * t, lambda y: 210 - 2.2 * y) + T(326, 226, "tid (min)", 12) + T(84, 10, "°C", 12), [
    ("sta", "startvärdet y(0) = 85", "så varmt är kaffet från början", D(50, 23, 8, RD), 142, 24), ("bra", "störst förändring", "skillnaden mot rummet är som störst", curve(lambda t: 20 + 65 * exp(-.055 * t), 2, 10, lambda t: 50 + 5 * t, lambda y: 210 - 2.2 * y, OR, 8), 156, 66), ("rum", "rummets temperatur 20 °C", "kurvan närmar sig den här linjen", dash(50, 166, 344, 166, GR, 4), 200, 186), ("lan", "nästan ingen förändring", "y är nära 20, alltså är y′ nära 0", D(300, 210 - 2.2 * (20 + 65 * exp(-2.75)), 8, PU), 274, 134)])
# ---- graf: båtlinjer
_N = {"A": (64, 60), "B": (180, 34), "C": (296, 76), "D": (120, 168), "E": (252, 180)}
def _k(a, b, c=K, w=3): return L(*_N[a], *_N[b], c, w)
def _no(a, c="#fff"): return E(*_N[a], 15, 15, c, 3) + T(_N[a][0], _N[a][1], a, 15)
PIC["se_natverk"] = ("Båtlinjer mellan fem öar", R(0, 0, 360, 240, "#e3f0f8", 0) + _k("A", "D") + _k("B", "D") + _k("B", "E") + _k("D", "E"), [
    ("kan", "en kant", "en båtlinje mellan två öar", _k("A", "B", OR, 7), 104, 30), ("bro", "en bro i grafen", "tas den bort kommer man inte till C", _k("C", "E", RD, 7), 316, 134), ("hog", "noden med högst grad", "tre kanter möts i B, D och E", _no("B", YE) + _no("D", YE) + _no("E", YE), 184, 206), ("ett", "en nod med graden 1", "ö C har bara en linje", _no("C", G2), 324, 46), ("tva", "en nod med graden 2", "från ö A går två linjer", _no("A", B2), 44, 92)])
