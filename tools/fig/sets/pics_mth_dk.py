# -*- coding: utf-8 -*-
"""Pictures for maths in Denmark (units without a number figure): harbour houses, a playground for position words, a bicycle made of shapes, building bricks, a parcel and its parts,
quadrilaterals with the kite (drage), a windmill as a circle, a fold-out box, a slice of layer cake, a triangle with its special lines, a graph with a hole, the volume of an open box, an asymptote, coffee that cools, railway lines as a graph."""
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
# 0. klasse: husene ved havnen
PIC["dk_havn"] = ("Husene ved havnen", R(0, 0, 360, 186, "#e4f1f9", 0) + R(0, 186, 360, 54, "#6fa8cf", 0) + R(0, 176, 360, 12, "#b9b1a4", 2) + R(20, 84, 84, 92, "#d9a441", 3) + R(252, 74, 88, 102, "#7fb2a0", 3) + P("M246 74L296 34L346 74Z", "#8c4a3a", 3), [
    ("gav", "trekant", "gavlen har 3 sider og 3 hjørner", P("M14 84L62 36L110 84Z", RD, 3), 62, 20), ("dor", "rektangel", "døren har 2 lange og 2 korte sider", R(50, 124, 28, 52, "#3f6b8f", 3), 64, 208), ("vin", "kvadrat", "vinduet har 4 lige lange sider", R(276, 98, 38, 38, "#fff", 3) + L(295, 98, 295, 136, K, 2) + L(276, 117, 314, 117, K, 2), 296, 208),
    ("kra", "cirkel", "redningskransen er rund uden hjørner", L(180, 92, 180, 176, K, 5) + E(180, 108, 28, 28, "#fff", 9, RD) + E(180, 108, 14, 14, "#e4f1f9", 2), 180, 58)])
# 0. klasse: legepladsen
_kid = lambda x, y, c: E(x, y, 9, 9, "#f4d3b0", 2.2) + P("M%d %dL%d %dH%dZ" % (x, y + 9, x + 10, y + 34, x - 10), c, 2.2) + L(x - 4, y + 34, x - 4, y + 46, K, 2.6) + L(x + 4, y + 34, x + 4, y + 46, K, 2.6)
PIC["dk_legeplads"] = ("Hvor er børnene på legepladsen?", R(0, 0, 360, 176, "#e7f3fa", 0) + R(0, 176, 360, 64, "#a9d38f", 0) + P("M118 92H200V104H118Z", WO, 3) + L(124, 104, 124, 200, K, 5) + L(194, 104, 194, 200, K, 5) + P("M200 96L300 196", "none", 9, "#e2b93b") + P("M104 92L159 52L214 92Z", RD, 3), [
    ("ove", "oppe på", "drengen står oppe på tårnet", _kid(144, 52, BLU).replace("", ""), 104, 40), ("und", "under", "katten ligger under tårnet", E(158, 186, 20, 10, "#6b625a", 2.4) + E(178, 178, 8, 7, "#6b625a", 2.4) + P("M173 173L173 165L178 171L184 165L184 173", "#6b625a", 2), 158, 218), ("ned", "nederst", "sandkassen er nederst ved rutsjebanen", R(276, 192, 76, 22, "#ecd9a5", 3), 314, 226),
    ("bag", "bag ved", "træet står bag ved hegnet", R(46, 108, 14, 70, WO, 2.4) + E(53, 84, 36, 34, GR, 2.6) + "".join(R(x, 146, 9, 40, "#fff", 2) for x in (12, 28, 44, 60, 76)) + L(8, 158, 90, 158, K, 2.4), 48, 40), ("ved", "ved siden af", "pigen står ved siden af træet", _kid(104, 142, OR), 100, 208)])
# 1. klasse: cyklen
PIC["dk_cykel"] = ("Figurer på cykelturen", R(0, 0, 360, 196, "#edf5ea", 0) + R(0, 196, 360, 44, "#c9ccd1", 0), [
    ("hju", "cirkel", "hjulet har ingen hjørner", E(66, 160, 38, 38, "#fff", 5) + E(186, 160, 38, 38, "#fff", 5), 66, 218), ("ste", "trekant", "cykelstellet har 3 hjørner", P("M66 160L98 100L128 160Z", "none", 6, RD) + P("M98 100H168L128 160Z", "none", 6, RD) + L(168, 100, 186, 160, K, 5) + L(162, 84, 168, 100, K, 5) + L(152, 82, 172, 82, K, 5) + R(82, 90, 32, 8, K, 0), 128, 64),
    ("ski", "kvadrat", "skiltet har 4 lige lange sider", L(262, 108, 262, 196, K, 5) + R(230, 44, 64, 64, BLU, 3) + E(250, 84, 9, 9, "#fff", 0) + E(274, 84, 9, 9, "#fff", 0) + P("M250 84L258 66H270L274 84", "none", 3, "#fff"), 262, 26), ("tav", "rektangel", "bænken har 2 lange og 2 korte sider", R(306, 150, 50, 18, WO, 3) + L(312, 168, 312, 196, K, 4) + L(350, 168, 350, 196, K, 4), 326, 134)])
# 2. klasse: byggeklodser
PIC["dk_klodser"] = ("Et tårn af rumfigurer", R(0, 0, 360, 200, "#f6f2ea", 0) + R(0, 200, 360, 40, "#d8c6a6", 0) + L(0, 200, 360, 200, K, 3), [
    ("kas", "kasse", "den lange klods har 6 rektangler", R(40, 158, 130, 42, G2, 2.6) + P("M40 158L56 142H186L170 158Z", "#cfe8d1", 2.6) + P("M170 158L186 142V184L170 200Z", GR, 2.6), 104, 222), ("ter", "terning", "alle 6 sider er lige store kvadrater", R(76, 100, 42, 42, R2, 2.6) + P("M76 100L88 88H130L118 100Z", "#fbdcd2", 2.6) + P("M118 100L130 88V130L118 142Z", RD, 2.6), 40, 116),
    ("keg", "kegle", "taget har én spids og én cirkel", P("M103 24L78 86Q103 98 128 86Z", O2, 2.6), 150, 46), ("cyl", "cylinder", "søjlen har to cirkler og kan trille", P("M216 104V194Q242 208 268 194V104Z", BLU, 2.6) + E(242, 104, 26, 9, B2, 2.6), 242, 78), ("kug", "kugle", "bolden er rund hele vejen", E(316, 172, 28, 28, YE, 2.6), 316, 128)])
# 3.–4. klasse: pakkens dele
PIC["dk_pakke"] = ("En pakke set udefra", W0 + dash(60, 190, 124, 146) + dash(124, 146, 306, 146) + dash(124, 146, 124, 40) + P("M124 40H306V146", "none", 2.6) + L(60, 84, 124, 40, K, 2.6), [
    ("sid", "sideflade", "en flad side – pakken har 6", R(60, 84, 182, 106, "#d9b98a", 2.6) + R(60, 128, 182, 14, RD, 0), 150, 210), ("kan", "kant", "her mødes to sideflader – der er 12", L(242, 84, 306, 40, BLU, 7) + L(242, 190, 306, 146, K, 2.6), 320, 92), ("hjo", "hjørne", "her mødes tre kanter – der er 8", D(60, 84, 8, GR) + D(242, 190, 8, GR) + D(306, 146, 8, GR), 34, 64)])
# firkanter med drage
PIC["dk_drage"] = ("Firkanternes familie", R(0, 0, 360, 240, "#eef6fb", 0), [
    ("dra", "drage", "to par lige lange sider, der ligger ved siden af hinanden", P("M62 14L94 46L62 108L30 46Z", R2, 3) + P("M62 108Q74 118 62 128", "none", 2.4), 62, 138), ("tra", "trapez", "to af siderne er parallelle", P("M150 28H206L230 92H126Z", YE, 3), 178, 110), ("rom", "rombe", "4 lige lange sider, skæve vinkler", P("M300 18L338 60L300 102L262 60Z", O2, 3), 300, 120),
    ("kva", "kvadrat", "4 lige lange sider og 4 rette vinkler", R(32, 158, 56, 56, B2, 3) + P("M32 202H44V214", "none", 1.8), 60, 230), ("par", "parallelogram", "de modstående sider er parallelle", P("M150 158H232L208 212H126Z", P2, 3), 178, 230), ("rek", "rektangel", "4 rette vinkler, siderne er lige lange to og to", R(262, 160, 82, 50, G2, 3), 302, 230)])
# 5. klasse: vindmøllen
_mm = "".join(L(170, 112, 170 + 92 * cos(t), 112 - 92 * sin(t), "#fff", 9) + L(170, 112, 170 + 92 * cos(t), 112 - 92 * sin(t), "#c9d3da", 5) for t in (pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3))
PIC["dk_molle"] = ("Vindmøllens vinger tegner en cirkel", R(0, 0, 360, 204, "#dcecf6", 0) + R(0, 204, 360, 36, "#b9d9a5", 0) + P("M165 112H175L180 210H160Z", "#eef2f4", 2) + _mm, [
    ("omk", "omkreds", "vejen, som vingespidsen kører på én omgang", P("M170 20A92 92 0 1 1 169.9 20Z", "none", 6, OR), 306, 40), ("rad", "radius", "vingens længde: fra midten til kanten", L(170, 112, 170 + 92 * cos(pi / 6), 112 + 92 * sin(pi / 6), GR, 6), 296, 172), ("cen", "centrum", "navet, som vingerne drejer om", D(170, 112, 9, RD), 194, 92), ("dia", "diameter", "tværs over hele cirklen", L(78, 112, 262, 112, BLU, 5), 40, 112)])
# 6. klasse: udfoldning
PIC["dk_udfold"] = ("Skoæsken foldet ud", W0, [
    ("bun", "bund", "rektanglet i midten, l · b", R(96, 86, 96, 66, YE, 3), 144, 119), ("sid", "lange sider", "sidder langs bundens lange kanter, l · h", R(96, 44, 96, 42, B2, 3) + R(96, 152, 96, 42, B2, 3), 144, 65), ("end", "endestykker", "sidder langs bundens korte kanter, b · h", R(54, 86, 42, 66, G2, 3) + R(192, 86, 42, 66, G2, 3), 74, 172), ("lag", "låg", "lige så stort som bunden", R(234, 86, 96, 66, R2, 3), 282, 119)])
# 9. klasse: lagkagen
def _c(a, r=104, x=126, y=128): return (x + r * cos(a * pi / 180), y - r * sin(a * pi / 180))
_a, _b = _c(60), _c(0)
PIC["dk_lagkage"] = ("Et stykke lagkage er et cirkeludsnit", W0 + E(126, 128, 104, 104, "#fbf3ec", 2) + "".join(E(*_c(a, 84), 7, 7, "#d6455b", 1.6) for a in range(75, 350, 30)), [
    ("uds", "cirkeludsnit", "stykket mellem to radier", P("M126 128L%.1f %.1fA104 104 0 0 1 %.1f %.1fZ" % (_a + _b), O2, 2.4), 196, 98), ("bue", "cirkelbue", "den runde kant på stykket", P("M%.1f %.1fA104 104 0 0 1 %.1f %.1f" % (_a + _b), "none", 7, RD), 268, 66), ("rad", "radius", "de to rette kanter", L(126, 128, _a[0], _a[1], GR, 6) + L(126, 128, _b[0], _b[1], GR, 6), 122, 72),
    ("vin", "centervinkel", "viser, hvor stor en del af 360° stykket er", P("M%.1f %.1fA36 36 0 0 1 %.1f %.1f" % (_c(60, 36) + _c(0, 36)), "none", 5, BLU), 190, 146)])
# 2g: trekantens linjer
PIC["dk_trekant"] = ("Linjer i trekant ABC", W0 + P("M44 198H324L164 46Z", "#fdf8ee", 3) + T(28, 208, "A", 18) + T(340, 208, "B", 18) + T(162, 28, "C", 18), [
    ("hoj", "højde", "står vinkelret på siden c", L(164, 46, 164, 198, RD, 5) + P("M164 184H178V198", "none", 2), 142, 218), ("med", "median", "går til midtpunktet af siden c", L(164, 46, 184, 198, BLU, 5) + D(184, 198, 6, BLU), 210, 218), ("vin", "vinkelhalveringslinje", "deler vinkel A i to lige store vinkler", dash(44, 198, 222, 101, GR, 5), 262, 84), ("mid", "midtnormal", "alle dens punkter er lige langt fra A og C", P("M60 82L148 162", "none", 5, OR) + D(104, 122, 6, OR), 50, 62)])
# grænseværdi
def _X(x): return 60 + 55 * x
def _Y(y): return 208 - 32 * y
_ax = L(24, 208, 344, 208, K, 2.4) + L(60, 8, 60, 232, K, 2.4)
PIC["dk_hul"] = ("Grafen for f(x) = (x² − 4)/(x − 2)", W0 + _ax + L(_X(-.6), _Y(1.4), _X(4), _Y(6), BLU, 4) + T(_X(2), 224, "2", 14) + T(44, _Y(4), "4", 14), [
    ("hul", "hul i grafen", "f(2) findes ikke, for nævneren bliver 0", E(_X(2), _Y(4), 8, 8, "#fff", 3), 208, 108), ("ven", "fra venstre", "f(1,9) = 3,9 og f(1,99) = 3,99", D(_X(1.2), _Y(3.2), 7, GR), 152, 132), ("hoj", "fra højre", "f(2,1) = 4,1 og f(2,01) = 4,01", D(_X(2.8), _Y(4.8), 7, OR), 250, 76), ("gra", "grænseværdien 4", "den højde, grafen nærmer sig fra begge sider", dash(60, _Y(4), 162, _Y(4), RD, 3), 104, 62)])
# optimering: åben æske 24 x 24
_A = lambda x: x * (24 - 2 * x) ** 2
_px, _py = (lambda x: 60 + 22 * x), (lambda y: 208 - .165 * y)
PIC["dk_aeske"] = ("Rumfang af en åben æske: V(x) = x(24 − 2x)²", W0 + _ax + curve(_A, 0, 12, _px, _py) + T(338, 224, "x (cm)", 12) + T(96, 10, "V (cm³)", 12), [
    ("top", "størst rumfang", "V′(4) = 0: tangenten er vandret, V = 1024 cm³", L(_px(2.4), _py(1024), _px(5.6), _py(1024), RD, 3) + D(_px(4), _py(1024), 8, RD), 222, 24), ("vok", "V vokser", "V′(x) er positiv for 0 < x < 4".replace("<", "&lt;"), curve(_A, .2, 2.7, _px, _py, GR, 7), 150, 158), ("aft", "V aftager", "V′(x) er negativ efter x = 4", curve(_A, 6, 10, _px, _py, OR, 7), 272, 110), ("nul", "ingen æske", "x = 0 eller x = 12 giver rumfanget 0", D(60, 208, 7, PU) + D(_px(12), 208, 7, PU), 236, 188)])
# asymptoter
def _U(x): return 150 + 28 * x
def _V(y): return 168 - 18 * y
_f = lambda x: 3 - 2 / (x + 1)
PIC["dk_asym"] = ("Grafen for y = 3 − 2/(x + 1)", W0 + L(16, 168, 348, 168, K, 2.4) + L(150, 8, 150, 234, K, 2.4) + curve(_f, -4.6, -1.36, _U, _V) + curve(_f, -.68, 6.8, _U, _V), [
    ("lod", "lodret asymptote x = −1", "her bliver nævneren 0", dash(122, 8, 122, 234, RD, 4), 58, 220), ("van", "vandret asymptote y = 3", "det y nærmer sig, når x bliver meget stor", dash(16, 114, 348, 114, GR, 4), 272, 96), ("ska", "skæring med y-aksen", "f(0) = 3 − 2 = 1", D(150, 150, 8, OR), 196, 196), ("pun", "punktet (1, 2)", "3 − 2/2 = 2", D(178, 132, 8, PU), 236, 142)])
# kaffe
_k = lambda t: 21 + 64 * exp(-.05 * t)
_kx, _ky = (lambda t: 46 + 4.6 * t), (lambda y: 212 - 2.2 * y)
PIC["dk_kaffe"] = ("Kaffe i et rum på 21 °C: y′ = −k(y − 21)", W0 + L(46, 212, 344, 212, K, 2.4) + L(46, 12, 46, 212, K, 2.4) + curve(_k, 0, 62, _kx, _ky) + T(324, 228, "tid (min)", 12) + T(78, 10, "°C", 12), [
    ("sta", "begyndelsesværdien y(0) = 85", "så varm er kaffen i starten", D(46, _ky(85), 8, RD), 140, 26), ("fal", "falder hurtigst", "forskellen til rummet er størst her", curve(_k, 2, 11, _kx, _ky, OR, 8), 158, 74), ("rum", "rumtemperaturen 21 °C", "grafen nærmer sig den vandrette linje", dash(46, _ky(21), 344, _ky(21), GR, 4), 126, 184), ("lan", "næsten ingen ændring", "y er tæt på 21, så y′ er tæt på 0", D(_kx(54), _ky(_k(54)), 8, PU), 268, 138)])
# jernbanen
_N = {"K": (320, 120), "R": (262, 156), "O": (186, 140), "F": (112, 116), "E": (38, 150), "A": (138, 40), "N": (252, 214)}
def _e(a, b, c=K, w=3): return L(*_N[a], *_N[b], c, w)
def _no(a, c="#fff"): return E(*_N[a], 15, 15, c, 3) + T(_N[a][0], _N[a][1], a if a != "A" else "Å", 14)
PIC["dk_tog"] = ("Hovedbanen som graf", R(0, 0, 360, 240, "#e6f1f7", 0) + _e("R", "K") + _e("O", "F") + _e("F", "E") + _e("F", "A") + _e("R", "N"), [
    ("bro", "en bro i grafen", "Storebælt: fjernes kanten, falder grafen i to dele", _e("R", "O", RD, 7), 222, 118), ("fre", "knuden med grad 3 mod vest", "Fredericia: linjer til Odense, Esbjerg og Aarhus", _no("F", YE), 74, 86), ("end", "knuder med grad 1", "endestationer: kun én linje", _no("K", G2) + _no("E", G2) + _no("A", G2) + _no("N", G2), 320, 90), ("gen", "knude med grad 2", "Odense: linjen kører videre til begge sider", _no("O", B2), 184, 172), ("rin", "knuden med grad 3 mod øst", "Ringsted: linjer til København, Odense og Nykøbing", _no("R", O2), 290, 188)])
