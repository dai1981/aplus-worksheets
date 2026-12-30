# -*- coding: utf-8 -*-
"""Pictures for maths in Norway (units without a number figure): a seaside boathouse and a skiing scene of shapes, a lavvo camp for position words, things in a backpack on a trip, a wooden box and its parts,
quadrilaterals as road and kitchen things, a circle as a ski-lift wheel, a net of a lunch box, a sector as a lefse slice, triangle ABC with a height, a graph with a hole, a fish pen against a pier, asymptotes, a thermos of cocoa, ferries in the fjord."""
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
# ---- 1. trinn: båt og naust
_SEA = R(0, 0, 360, 168, "#e3f0f8", 0) + P("M0 168V108L58 60L118 112L170 74L236 128L300 84L360 122V168Z", "#c9d9d2", 0) + R(0, 168, 360, 72, "#7fb2d6", 0)
PIC["no_naust"] = ("Naust og seilbåt av figurer", _SEA, [
    ("sei", "trekant", "seilet har 3 sider og 3 hjørner", P("M84 44V150H148Z", "#fff", 3), 62, 72), ("dor", "rektangel", "porten på naustet har 2 lange og 2 korte sider", R(228, 86, 104, 84, RD, 3) + P("M216 88L280 42L344 88Z", "#4b4f56", 3) + R(262, 108, 38, 62, "#fff", 3), 280, 190),
    ("vin", "kvadrat", "vinduet har 4 like lange sider", R(236, 112, 20, 20, YE, 3), 196, 122), ("bla", "sirkel", "blåsen (bøya) er rund og har ingen hjørner", P("M40 160H156L138 186H60Z", WO, 3) + E(182, 192, 15, 15, OR, 3) + L(182, 177, 182, 168, K, 3), 212, 206)])
# ---- 2. trinn: sykkeltur og trafikkskilt
_G = R(0, 0, 360, 176, "#eaf4fa", 0) + R(0, 176, 360, 64, "#c9ccd1", 0) + L(0, 208, 360, 208, "#fff", 4, "26 18")
PIC["no_skilt"] = ("Former på veien til skolen", _G, [
    ("tre", "trekant", "fareskiltet: 3 hjørner", L(48, 86, 48, 178, K, 5) + P("M48 24L88 94H8Z", "#fff", 7, RD), 48, 192), ("sir", "sirkel", "fartsgrensen: ingen hjørner", L(144, 86, 144, 178, K, 5) + E(144, 60, 33, 33, "#fff", 7, RD) + T(144, 60, "30", 22), 144, 14),
    ("kva", "kvadrat", "skiltet for gangfelt: 4 like lange sider", L(240, 90, 240, 178, K, 5) + R(208, 28, 64, 64, BLU, 3) + P("M240 38L262 82H218Z", "#fff", 0), 240, 192), ("rek", "rektangel", "bussen: 2 lange og 2 korte sider", R(276, 110, 78, 58, YE, 3) + R(284, 118, 24, 20, "#fff", 2.4) + R(318, 118, 26, 20, "#fff", 2.4) + E(294, 170, 9, 9, "#4b4f56", 2.4) + E(336, 170, 9, 9, "#4b4f56", 2.4), 314, 98)])
# ---- posisjonsord: lavvo på vidda
_rein = E(92, 168, 24, 12, "#9a8f86", 2.4) + L(78, 178, 76, 198, K, 3) + L(88, 180, 88, 198, K, 3) + L(104, 178, 106, 198, K, 3) + E(120, 154, 9, 7, "#9a8f86", 2.4) + P("M120 147Q116 128 104 122M116 134L108 136M120 147Q126 130 136 126M124 134L132 138", "none", 2.6)
PIC["no_lavvo"] = ("Hvor er tingene ved lavvoen?", R(0, 0, 360, 178, "#dceaf4", 0) + R(0, 178, 360, 62, "#f4f8fa", 0) + P("M208 30L142 198H288Z", "#d9b98a", 3) + L(208, 30, 198, 12, K, 3) + L(208, 30, 220, 12, K, 3), [
    ("for", "foran", "bålet brenner foran lavvoen", P("M196 222L228 212M196 212L228 222", "none", 5, WO) + P("M212 214Q198 200 211 184Q214 194 220 192Q226 204 212 214Z", OR, 2), 256, 220), ("ved", "til venstre", "reinen står til venstre for lavvoen", _rein, 60, 214),
    ("ove", "over", "stjernen lyser over lavvoen", P("M262 18L267 30L280 31L270 39L273 52L262 45L251 52L254 39L244 31L257 30Z", YE, 2), 306, 34), ("inn", "inne i", "soveposen ligger inne i lavvoen", P("M208 78L176 198H240Z", "#5b4636", 2) + E(208, 180, 22, 9, BLU, 2), 208, 156),
    ("hoy", "til høyre", "pulken står til høyre for lavvoen", P("M300 186H346L338 204H308Z", RD, 2.4) + L(300, 186, 290, 176, K, 2.4), 322, 164)])
# ---- 3. trinn: romfigurer i tursekken
PIC["no_tur"] = ("Romfigurer på tur", R(0, 0, 360, 184, "#e8f1ea", 0) + R(0, 184, 360, 56, "#b9d9a5", 0) + L(0, 184, 360, 184, K, 3), [
    ("syl", "sylinder", "termosen: to runde flater og én buet", P("M26 78V176Q46 188 66 176V78Z", BLU, 2.4) + E(46, 78, 20, 8, B2, 2.4) + R(34, 56, 24, 20, "#d8dde2", 2.4), 46, 210), ("pri", "rett firkantet prisme", "matboksen: 6 rektangler", R(94, 142, 74, 42, G2, 2.4) + P("M94 142L108 126H182L168 142Z", "#cfe8d1", 2.4) + P("M168 142L182 126V168L168 184Z", GR, 2.4), 138, 108),
    ("ter", "terning", "spillterningen: 6 like store kvadrater", R(204, 148, 36, 36, "#fff", 2.4) + P("M204 148L214 137H250L240 148Z", "#eef3f7", 2.4) + P("M240 148L250 137V173L240 184Z", "#cfd9e2", 2.4) + D(214, 158, 3) + D(230, 174, 3) + D(222, 166, 3), 226, 210), ("kul", "kule", "appelsinen: rund på alle kanter", E(276, 162, 21, 21, OR, 2.4), 278, 128), ("kje", "kjegle", "is i kremmerhus: én spiss og én sirkel", P("M312 118L330 184L348 118Q330 128 312 118Z", O2, 2.4) + E(330, 112, 19, 15, "#fff", 2.4), 330, 84)])
# ---- 4. trinn: delene av et prisme
PIC["no_kasse"] = ("Et rett firkantet prisme", W0 + dash(54, 196, 110, 152) + dash(110, 152, 308, 152) + dash(110, 152, 110, 44) + P("M110 44H308V152", "none", 2.6), [
    ("fla", "sideflate", "en flat side; prismet har 6", R(54, 88, 198, 108, O2, 2.6), 150, 144), ("kan", "kant", "der to flater møtes; det er 12", L(252, 88, 308, 44, BLU, 7) + L(252, 196, 308, 152, K, 2.6) + L(54, 88, 110, 44, K, 2.6), 326, 92), ("hjo", "hjørne", "der tre kanter møtes; det er 8", D(54, 88, 8, RD) + D(252, 196, 8, RD) + D(308, 152, 8, RD), 34, 66)])
# ---- firkanter
PIC["no_firkant"] = ("Firkanter – og én som ikke hører til", W0, [
    ("tra", "trapes", "to sider er parallelle", P("M40 28H92L116 92H18Z", YE, 3), 66, 116), ("rom", "rombe", "4 like lange sider, men skjeve vinkler", P("M180 20L222 60L180 100L138 60Z", O2, 3), 180, 120), ("rek", "rektangel", "4 rette vinkler, sidene er like lange to og to", R(244, 32, 98, 56, G2, 3) + P("M244 76H256V88", "none", 1.8), 294, 112),
    ("kva", "kvadrat", "4 like lange sider og 4 rette vinkler", R(32, 142, 64, 64, B2, 3) + P("M32 194H44V206", "none", 1.8), 64, 226), ("fem", "femkant", "5 hjørner, altså ikke en firkant", P("M180 138L220 168L205 208H155L140 168Z", R2, 3), 180, 228), ("par", "parallellogram", "motstående sider er parallelle", P("M270 146H350L320 206H240Z", P2, 3), 296, 228)])
# ---- sirkelen: hjulet i skiheisen
PIC["no_hjul"] = ("Delene av en sirkel", W0 + E(170, 118, 96, 96, "#f3f8fc", 0), [
    ("omk", "omkrets", "hele veien rundt sirkelen", P("M170 22A96 96 0 1 1 169.9 22Z", "none", 7, OR), 306, 44), ("dia", "diameter", "tvers over, gjennom sentrum", L(102, 186, 238, 50, BLU, 6), 118, 134), ("rad", "radius", "fra sentrum og ut til sirkelen", L(170, 118, 266, 118, GR, 6), 222, 136), ("sen", "sentrum", "like langt fra alle punkter på sirkelen", D(170, 118, 8, K), 156, 92)])
# ---- utbretting av en matboks
PIC["no_utbrett"] = ("Utbretting av en eske", W0, [
    ("bun", "bunn", "rektangelet i midten", R(92, 84, 100, 70, YE, 3), 142, 119), ("lan", "langsider", "sitter på de lange kantene av bunnen", R(92, 46, 100, 38, B2, 3) + R(92, 154, 100, 38, B2, 3), 142, 65), ("kor", "kortsider", "sitter på de korte kantene av bunnen", R(54, 84, 38, 70, G2, 3) + R(192, 84, 38, 70, G2, 3), 212, 166), ("lok", "lokk", "like stort som bunnen", R(230, 84, 100, 70, R2, 3), 280, 119)])
# ---- sirkelsektor: et lefsestykke
def _c(a, r=104, x=126, y=128): return (x + r * cos(a * pi / 180), y - r * sin(a * pi / 180))
_a, _b = _c(72), _c(0)
PIC["no_sektor"] = ("En sirkelsektor", W0 + E(126, 128, 104, 104, "#f8f4ec", 2), [
    ("sek", "sirkelsektor", "stykket mellom to radier", P("M126 128L%.1f %.1fA104 104 0 0 1 %.1f %.1fZ" % (_a + _b), O2, 2.4), 186, 92), ("bue", "sirkelbue", "den krumme kanten av stykket", P("M%.1f %.1fA104 104 0 0 1 %.1f %.1f" % (_a + _b), "none", 7, RD), 256, 48), ("rad", "radius", "de to rette kantene", L(126, 128, _a[0], _a[1], GR, 6) + L(126, 128, _b[0], _b[1], GR, 6), 114, 70),
    ("vin", "sentralvinkel", "forteller hvor stor del av runden det er", P("M%.1f %.1fA36 36 0 0 1 %.1f %.1f" % (_c(72, 36) + _c(0, 36)), "none", 5, BLU), 182, 148)])
# ---- trekant ABC med høyde
PIC["no_abc"] = ("Trekanten ABC", W0 + P("M50 196H318L198 50Z", "#fdf8ee", 0) + T(34, 206, "A", 18) + T(334, 206, "B", 18) + T(196, 32, "C", 18), [
    ("a", "siden a", "ligger rett overfor vinkel A", L(318, 196, 198, 50, BLU, 6), 286, 112), ("b", "siden b", "ligger rett overfor vinkel B", L(50, 196, 198, 50, OR, 6), 98, 112), ("c", "siden c", "ligger rett overfor vinkel C", L(50, 196, 318, 196, GR, 6), 126, 220), ("h", "høyden h", "står vinkelrett på siden c", dash(198, 50, 198, 196, RD, 4) + P("M198 182H212V196", "none", 2), 214, 134),
    ("va", "vinkel A", "ligger mellom sidene b og c", P("M88 196A38 38 0 0 0 77 169L50 196Z", YE, 2.4), 118, 180)])
# ---- grenseverdi: hull i grafen
def _X(x): return 60 + 55 * x
def _Y(y): return 208 - 32 * y
_ax = L(24, 208, 344, 208, K, 2.4) + L(60, 8, 60, 232, K, 2.4)
PIC["no_hull"] = ("Grafen til f(x) = (x² − 1)/(x − 1)", W0 + _ax + L(_X(-.6), _Y(.4), _X(4.6), _Y(5.6), BLU, 4) + T(_X(1), 224, "1", 14) + T(44, _Y(2), "2", 14), [
    ("hul", "hullet i grafen", "f(1) finnes ikke, for nevneren blir 0", E(_X(1), _Y(2), 8, 8, "#fff", 3), 190, 160), ("ven", "fra venstre", "x = 0,9 gir 1,9, og x = 0,99 gir 1,99", D(_X(.45), _Y(1.45), 7, GR), 128, 190), ("hoy", "fra høyre", "x = 1,1 gir 2,1, og x = 1,01 gir 2,01", D(_X(1.6), _Y(2.6), 7, OR), 208, 118),
    ("gre", "grenseverdien 2", "høyden grafen nærmer seg fra begge sider", dash(60, _Y(2), 107, _Y(2), RD, 3), 128, 92)])
# ---- optimering: merd langs en brygge
_A = lambda x: 60 * x - 2 * x * x
_px, _py = (lambda x: 60 + 9 * x), (lambda y: 208 - .4 * y)
PIC["no_topp"] = ("Arealet A(x) = 60x − 2x²", W0 + _ax + curve(_A, 0, 30, _px, _py) + T(338, 224, "x (m)", 12) + T(96, 12, "areal (m²)", 12), [
    ("top", "størst areal", "her er A′(x) = 0, og tangenten er vannrett", L(_px(11), _py(450), _px(19), _py(450), RD, 3) + D(_px(15), _py(450), 8, RD), 270, 28), ("vok", "arealet vokser", "A′(x) er positiv", curve(_A, 2, 11, _px, _py, GR, 7), 152, 140), ("avt", "arealet minker", "A′(x) er negativ", curve(_A, 19, 28, _px, _py, OR, 7), 246, 160), ("nul", "ikke noe areal", "x = 0 eller x = 30 gir areal 0", D(60, 208, 7, PU) + D(_px(30), 208, 7, PU), 196, 188)])
# ---- asymptoter
def _U(x): return 120 + 30 * x
def _V(y): return 150 - 18 * y
_f = lambda x: 2 + 4 / (x - 2)
PIC["no_asym"] = ("Grafen til y = 2 + 4/(x − 2)", W0 + L(16, 150, 348, 150, K, 2.4) + L(120, 8, 120, 234, K, 2.4) + curve(_f, -3.4, 1.35, _U, _V) + curve(_f, 2.72, 7.5, _U, _V), [
    ("lod", "loddrett asymptote x = 2", "der nevneren blir 0", dash(180, 8, 180, 234, RD, 4), 264, 220), ("van", "vannrett asymptote y = 2", "verdien når x er svært stor", dash(16, 114, 348, 114, GR, 4), 268, 130), ("nul", "nullpunktet x = 0", "2 + 4/(−2) = 0", D(120, 150, 8, OR), 66, 172), ("pun", "punktet (4, 4)", "2 + 4/2 = 4", D(240, 78, 8, PU), 292, 62)])
# ---- avkjøling: kakao på termosen
_k = lambda t: 5 + 75 * exp(-.06 * t)
PIC["no_kakao"] = ("Kakao ute i 5 °C: y′ = −k(y − 5)", W0 + L(46, 212, 344, 212, K, 2.4) + L(46, 12, 46, 212, K, 2.4) + curve(_k, 0, 58, lambda t: 46 + 5 * t, lambda y: 212 - 2.3 * y) + T(324, 228, "tid (min)", 12) + T(78, 10, "°C", 12), [
    ("sta", "startverdien y(0) = 80", "så varm er kakaoen når du heller den opp", D(46, 28, 8, RD), 140, 30), ("bra", "raskest endring", "forskjellen fra lufta er størst her", curve(_k, 2, 10, lambda t: 46 + 5 * t, lambda y: 212 - 2.3 * y, OR, 8), 154, 78), ("luf", "lufttemperaturen 5 °C", "kurven nærmer seg denne linja", dash(46, 200.5, 344, 200.5, GR, 4), 128, 184), ("lan", "nesten ingen endring", "y er nær 5, så y′ er nær 0", D(296, 212 - 2.3 * _k(50), 8, PU), 276, 160)])
# ---- graf: ferjer i fjorden
_N = {"A": (58, 54), "B": (150, 120), "C": (68, 186), "D": (246, 58), "E": (300, 164)}
def _e(a, b, c=K, w=3): return L(*_N[a], *_N[b], c, w)
def _no(a, c="#fff"): return E(*_N[a], 15, 15, c, 3) + T(_N[a][0], _N[a][1], a, 15)
PIC["no_ferje"] = ("Ferjesamband mellom fem kaier", R(0, 0, 360, 240, "#dcecf6", 0) + _e("A", "B") + _e("B", "C") + _e("B", "D"), [
    ("kan", "en kant", "et samband mellom to kaier", _e("A", "C", OR, 7), 34, 120), ("bro", "en bro i grafen", "fjernes den, kommer ingen til E", _e("D", "E", RD, 7), 310, 104), ("hoy", "noden med høyest grad", "tre kanter møtes i B", _no("B", YE), 186, 150), ("en", "en node med grad 1", "kai E har bare ett samband", _no("E", G2), 292, 200), ("to", "noder med grad 2", "fra A, C og D går det to samband", _no("A", B2) + _no("C", B2) + _no("D", B2), 144, 40)])
