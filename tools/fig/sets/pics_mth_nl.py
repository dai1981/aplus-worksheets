# -*- coding: utf-8 -*-
"""Pictures for maths in the Netherlands (units without a number figure): a windmill of shapes, children cycling to school, a petting farm (on, under, in, next to), a towpath with three boats and a balance,
the parts of a day, solids on a Dutch breakfast table, SOSCASTOA triangle, routes in a grid, a tree diagram, the bars of a binomial distribution."""
from math import sin, cos, pi
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#ea7a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2 = "#a9cdec", "#9bcf9f", "#f9d3a4", "#f3b6a4", "#c9b1ea"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def dash(x1, y1, x2, y2, c="#8a948d", w=2): return L(x1, y1, x2, y2, c, w, "6 5")
# ---- groep 1-2: vormen in een molen
PIC["nl_molen"] = ("Vormen bij de molen", R(0, 0, 360, 190, "#dcecf8", 0) + R(0, 190, 360, 50, "#9bcf9f", 0) + P("M92 190L108 88H172L188 190Z", "#d9b18c", 2.6) + L(140, 74, 66, 22, K, 4) + L(140, 74, 214, 126, K, 4) + L(140, 74, 192, 6, K, 4) + L(140, 74, 88, 142, K, 4) + P("M74 16L126 52L118 63L66 28Z M206 132L154 96L162 85L214 120Z", "#fff", 2) + R(236, 128, 96, 62, "#f3e2c0", 2.6), [
    ("cirkel", "cirkel", "helemaal rond, geen hoeken", E(140, 74, 15, 15, RD, 3), 300, 36), ("rechthoek", "rechthoek", "4 hoeken: twee lange en twee korte zijden", R(124, 142, 30, 48, GR, 3), 76, 174),
    ("driehoek", "driehoek", "3 hoeken en 3 zijden", P("M228 128L284 84L340 128Z", OR, 3), 284, 74), ("vierkant", "vierkant", "4 hoeken en alle zijden even lang", R(252, 144, 30, 30, BLU, 3), 267, 206)])
# ---- groep 1-2: naar school op de fiets
def _fiets(x, c, h): return E(x - 17, 178, 14, 14, "none", 3) + E(x + 17, 178, 14, 14, "none", 3) + P("M%d 178L%d 156H%dL%d 178L%d 156M%d 156L%d 178" % (x - 17, x - 8, x + 12, x - 2, x - 8, x + 12, x + 17), "none", 2.6, c) + P("M%d 154L%d 124L%d 146" % (x - 8, x, x + 13), "none", 7, c) + L(x - 6, 152, x + 2, 178, "#33414e", 5) + E(x + 3, 110, 11, 11, "#f3cfa9", 2) + P("M%d 108Q%d 92 %d 106" % (x - 8, x + 2, x + 14), h, 2)
PIC["nl_fietsen"] = ("Naar school op de fiets", R(0, 0, 360, 192, "#e6f1f8", 0) + R(0, 192, 360, 48, "#b9705a", 0) + dash(0, 216, 360, 216, "#fff", 3) + R(328, 60, 32, 132, "#c96f45", 2.4) + T(334, 50, "school", 13), [
    ("een", "eerste", "rijdt helemaal vooraan", _fiets(290, OR, "#3a2a1c"), 290, 84), ("twee", "tweede", "er rijdt 1 kind voor", _fiets(222, BLU, "#e0b04b"), 222, 84), ("drie", "derde", "er rijden 2 kinderen voor", _fiets(154, GR, "#2b2b2b"), 154, 84),
    ("vier", "vierde", "er rijden 3 kinderen voor", _fiets(86, PU, "#8a4a22"), 86, 84), ("laatst", "laatste", "er komt niemand meer achter", _fiets(26, RD, "#2b2b2b"), 30, 84)])
# ---- groep 1-2: op de kinderboerderij
def _kip(x, y, c="#fff"): return P("M%d %dQ%d %d %d %dQ%d %d %d %dZ" % (x - 15, y - 8, x - 14, y + 12, x + 4, y + 11, x + 18, y + 6, x + 14, y - 14), c, 2.2) + E(x + 14, y - 15, 7, 7, c, 2.2) + P("M%d %dL%d %dL%d %dZ" % (x + 20, y - 17, x + 28, y - 14, x + 20, y - 11), OR, 1.6) + D(x + 15, y - 17, 1.6) + E(x + 13, y - 24, 4, 3, RD, 0) + L(x, y + 11, x, y + 19, OR, 2.4) + L(x + 6, y + 10, x + 6, y + 19, OR, 2.4)
PIC["nl_boerderij"] = ("Op de kinderboerderij", R(0, 0, 360, 176, "#e3f0f8", 0) + R(0, 176, 360, 64, "#a9d49c", 0) + R(118, 72, 124, 76, "#c98a5a", 2.8) + P("M106 74L180 54L254 74Z", "#8a3f2c", 2.8) + R(154, 92, 52, 56, "#4c3526", 2.2) + L(126, 148, 126, 206, K, 5) + L(234, 148, 234, 206, K, 5), [
    ("op", "op het hok: de haan", "hij staat bovenop het dak", _kip(178, 36, "#f0c7a0"), 82, 34), ("in", "in het hok: het konijn", "het zit binnen, achter de opening", E(180, 132, 17, 14, "#f1ece2", 2) + E(180, 114, 10, 9, "#f1ece2", 2) + P("M175 107L172 92L179 105M184 105L189 92L186 107", "#f1ece2", 2) + D(177, 113, 1.6) + D(183, 113, 1.6), 180, 84),
    ("onder", "onder het hok: de kip", "ze loopt tussen de poten door", _kip(178, 188), 180, 226), ("links", "links naast het hok: de geit", "kijk aan de kant van je linkerhand", E(56, 178, 28, 16, "#e8e1d3", 2.4) + E(26, 156, 11, 10, "#e8e1d3", 2.4) + P("M22 148L14 134M30 147L30 133", "none", 3, WO) + D(23, 155, 1.8) + P("M38 192V212M50 194V212M64 194V212M76 190V212", "none", 4), 94, 226),
    ("rechts", "rechts naast het hok: de emmer", "kijk aan de kant van je rechterhand", P("M284 168H330L322 212H292Z", B2, 2.4) + P("M284 168Q307 130 330 168", "none", 2.4), 262, 226)])
# ---- groep 1-2: meten
def _boot(x, y, w, c): return P("M%d %dH%dL%d %dH%dZ" % (x, y, x + w, x + w - 10, y + 16, x + 10), c, 2.4) + R(x + w * .55, y - 13, w * .28, 13, "#fff", 2.2)
PIC["nl_boten"] = ("Boten in de sloot en een weegschaal", R(0, 0, 360, 118, "#bfe0f1", 0) + R(0, 118, 360, 122, "#fdf6e6", 0) + dash(26, 8, 26, 112), [
    ("lang", "de langste boot", "hij komt het verst voorbij de stippellijn", _boot(26, 22, 210, OR), 290, 32), ("midden", "de middelste boot", "langer dan de ene, korter dan de andere", _boot(26, 58, 140, GR), 230, 68), ("kort", "de kortste boot", "hij is het eerst afgelopen", _boot(26, 94, 78, BLU), 170, 104),
    ("zwaar", "de zware kant: de kaas", "hij zakt naar beneden", L(180, 218, 180, 152, K, 5) + P("M152 222H208", "none", 6) + L(94, 178, 266, 146, K, 5) + D(180, 162, 6, RD) + P("M62 206Q94 226 126 206Z", "#cfd5da", 2.4) + L(94, 178, 64, 206, K, 1.8) + L(94, 178, 124, 206, K, 1.8) + P("M72 206V190Q94 178 116 190V206Z", YE, 2.4), 94, 236),
    ("licht", "de lichte kant: de cracker", "hij gaat omhoog", P("M236 176Q266 196 296 176Z", "#cfd5da", 2.4) + L(266, 146, 238, 176, K, 1.8) + L(266, 146, 294, 176, K, 1.8) + R(250, 168, 32, 7, "#e2b777", 2), 270, 212)])
# ---- groep 1-2: de dag
def _vak(x, c): return R(x, 30, 82, 150, c, 2.4, 6)
PIC["nl_dag"] = ("Een dag van Noor", W0, [
    ("ochtend", "ochtend: ontbijten", "je bent net wakker", _vak(6, "#fdeccb") + E(47, 70, 17, 17, YE, 2) + R(18, 140, 58, 6, WO, 1.6) + R(26, 122, 20, 18, "#fff", 2, 3) + E(62, 134, 11, 6, "#e2b777", 2), 47, 202), ("middag", "middag: buiten spelen", "de zon staat hoog en de school is uit", _vak(94, "#cfe8f7") + E(135, 54, 15, 15, YE, 2) + E(120, 152, 13, 13, RD, 2.2) + P("M150 166V122M150 122L162 140M150 122L138 140", "none", 3.4) + E(150, 112, 9, 9, "#f3cfa9", 2), 135, 202),
    ("avond", "avond: tandenpoetsen", "na het eten, voor het slapen", _vak(182, "#f3c9a6") + P("M190 92Q223 70 256 92", "none", 3, OR) + R(204, 118, 40, 9, BLU, 2, 4) + P("M206 118V110M212 118V110M218 118V110M224 118V110", "none", 2.6, "#fff") + R(214, 140, 18, 26, "#fff", 2, 3), 223, 202), ("nacht", "nacht: slapen", "het is donker en je ziet de maan", _vak(270, "#2f3e66") + P("M316 46A16 16 0 1 0 330 72A19 19 0 0 1 316 46Z", YE, 2) + D(290, 58, 2, "#fff") + D(296, 88, 2, "#fff") + R(280, 142, 62, 18, "#a9cdec", 2.2, 4) + E(292, 138, 9, 8, "#f3cfa9", 2), 311, 202)])
# ---- groep 3: ruimtefiguren aan tafel
PIC["nl_tafel"] = ("Vormen op de ontbijttafel", R(0, 0, 360, 150, "#fdf6e6", 0) + R(0, 150, 360, 90, "#cfa577", 0), [
    ("balk", "balk", "het pak hagelslag: 6 platte vlakken", P("M22 74H72V168H22Z", RD, 2.4) + P("M22 74L38 60H88L72 74Z", R2, 2.4) + P("M72 74L88 60V152L72 168Z", "#9c3322", 2.4) + T(47, 124, "hagel", 14, "#fff"), 52, 188), ("kubus", "kubus", "de dobbelsteen: 6 gelijke vierkanten", R(112, 122, 44, 44, "#fff", 2.4) + P("M112 122L124 110H168L156 122Z", "#eef3f6", 2.4) + P("M156 122L168 110V154L156 166Z", "#d5dde2", 2.4) + D(124, 134, 4) + D(134, 144, 4) + D(144, 154, 4), 138, 188),
    ("cil", "cilinder", "het blik: 2 ronde vlakken, het kan rollen", P("M190 88V158Q212 174 234 158V88Z", GR, 2.4) + E(212, 88, 22, 9, G2, 2.4), 212, 192), ("kegel", "kegel", "het feesthoedje: rond van onderen, een punt van boven", P("M276 62L304 158Q276 172 248 158Z", YE, 2.4) + D(276, 60, 5, RD), 276, 190), ("bol", "bol", "de sinaasappel: overal rond", E(332, 142, 22, 22, OR, 2.4) + D(326, 126, 2.4, "#5b3a12"), 330, 188)])
# ---- klas 3: SOSCASTOA
PIC["nl_soh"] = ("De zijden gezien vanuit hoek A", W0 + P("M50 190L290 190L290 56Z", "#eef5fb", 0) + P("M274 190V174H290", "none", 2) + T(38, 204, "A", 18) + T(304, 204, "B", 18) + T(304, 52, "C", 18), [
    ("hoek", "hoek A", "de hoek van waaruit je kijkt", P("M92 190A42 42 0 0 0 86.6 169.6L50 190Z", YE, 2.4), 112, 178), ("aan", "aanliggende rechthoekszijde", "ligt tegen hoek A aan, maar is niet de langste", L(50, 190, 290, 190, GR, 8), 170, 214), ("over", "overstaande rechthoekszijde", "ligt tegenover hoek A", L(290, 190, 290, 56, RD, 8), 326, 122), ("schuin", "schuine zijde", "ligt tegenover de rechte hoek en is het langst", L(50, 190, 290, 56, BLU, 8), 146, 108)])
# ---- wiskunde A: tellen
_g = "".join(L(70 + 44 * i, 50, 70 + 44 * i, 182, "#b9c6cf", 2) for i in range(5)) + "".join(L(70, 50 + 44 * j, 246, 50 + 44 * j, "#b9c6cf", 2) for j in range(4))
PIC["nl_rooster"] = ("Kortste routes van S naar F", W0 + _g + T(56, 200, "S", 18) + T(262, 46, "F", 18), [
    ("rechts", "4 stappen naar rechts", "van S naar F zijn er 4 vakjes breed", P("M70 182H246", "none", 6, BLU), 158, 206), ("omhoog", "3 stappen omhoog", "van S naar F zijn er 3 vakjes hoog", P("M246 182V50", "none", 6, GR), 306, 122), ("route", "één kortste route", "7 stappen: nooit terug en nooit omlaag", P("M70 182V138H158V94H202V50H246", "none", 6, OR), 116, 116), ("start", "startpunt", "hier heb je nog 7 stappen te kiezen", D(70, 182, 9, RD), 34, 176)])
# ---- wiskunde A: kansverdeling
_b = [1, 4, 6, 4, 1]
PIC["nl_binom"] = ("X = aantal keer kop bij 4 worpen", W0 + L(50, 196, 320, 196, K, 2.6) + L(50, 196, 50, 26, K, 2.6) + "".join(T(83 + 48 * i, 214, str(i), 15) for i in range(5)) + T(24, 24, "kans", 13), [
    ("nul", "P(X = 0) = 1/16", "alle vier de worpen zijn munt", R(65, 196 - 25, 36, 25, B2, 2.4), 84, 160), ("een", "P(X = 1) = 4/16", "kop kan op 4 verschillende plekken vallen", R(113, 196 - 100, 36, 100, G2, 2.4), 118, 84), ("top", "P(X = 2) = 6/16", "de hoogste staaf, bij de verwachtingswaarde", R(161, 196 - 150, 36, 150, O2, 2.4), 179, 34), ("staart", "P(X ≥ 3) = 5/16", "twee staven samen: 4/16 + 1/16", R(209, 196 - 100, 36, 100, P2, 2.4) + R(257, 196 - 25, 36, 25, P2, 2.4), 270, 84)])
