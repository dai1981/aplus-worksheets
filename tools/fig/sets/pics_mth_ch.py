# -*- coding: utf-8 -*-
"""Pictures for maths in Switzerland: a cable car on a mountain (position words), a chalet (shapes), a kindergarten table (solids to stack or roll),
things on a hiking path (lengths), a circle drawn with compasses."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
from pics_mth_de import kid
BLU, GR, OR, RD, YE = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d"
PIC = {}
_cross = lambda x, y, s: R(x, y, s, s, RD, 2.2) + R(x + s * .42, y + s * .2, s * .16, s * .6, "#fff", 0) + R(x + s * .2, y + s * .42, s * .6, s * .16, "#fff", 0)
PIC["ch_seilbahn"] = ("Mit der Seilbahn auf den Berg", R(0, 0, 360, 240, "#d6ebf7", 0) + P("M120 214L238 40L276 86L300 66L360 150V240H120Z", "#9aa7b0", 2.4) + P("M238 40L212 78L230 72L240 88L252 72L264 72Z", "#fff", 1.6) + R(0, 206, 360, 34, "#a8d48b", 0) + R(18, 150, 70, 58, "#c98b5a", 2.4) + P("M8 152L53 116L98 152Z", "#8a5a32", 2.4) + R(42, 172, 20, 36, "#6b4226", 1.8) + L(76, 132, 236, 40, K, 2.4), [
    ("oben", "die Fahne auf dem Gipfel", "sie ist ganz oben", L(238, 40, 238, 6, K, 3) + _cross(238, 6, 22), 160, 18),
    ("mitte", "die Gondel zwischen Tal und Gipfel", "unten steht die Station, oben ist der Gipfel", L(156, 86, 156, 98, K, 2.4) + R(138, 98, 36, 28, YE, 2.4, 'rx="6"') + R(144, 104, 24, 10, "#cfe6f7", 1.6), 156, 142),
    ("vor", "das Kind vor der Talstation", "die Station steht hinter ihm", kid(30, 176, BLU), 88, 228),
    ("rechts", "der Steinbock rechts vom Weg", "links von ihm ist der Weg", E(312, 188, 17, 10, "#a9794a", 2) + E(331, 176, 8, 7, "#a9794a", 2) + P("M330 170Q322 154 310 156", "none", 3) + L(302, 196, 302, 210, K, 3) + L(322, 196, 322, 210, K, 3), 246, 150),
    ("unter", "der Weg unter dem Seil", "das Seil hängt darüber", P("M96 226Q150 200 210 214T292 212", "none", 6).replace(K, "#caa46a"), 262, 226)])
PIC["ch_chalet"] = ("Ein Chalet mit Schweizer Fahne", R(0, 0, 360, 240, "#d6ebf7", 0) + R(0, 206, 360, 34, "#a8d48b", 0) + R(66, 110, 190, 98, "#d9a066", 3) + "".join(L(66, y, 256, y, "#b27a43", 1.4) for y in (126, 142, 158, 174, 190)) + L(316, 208, 316, 30, "#7d8790", 4), [
    ("dreieck", "das Dreieck", "drei Ecken und drei Seiten", P("M40 112L161 36L282 112Z", RD, 3), 104, 56),
    ("kreis", "der Kreis", "rund und ohne Ecke", E(161, 82, 17, 17, "#8ec1ea", 3), 161, 82),
    ("quadrat", "das Quadrat", "vier gleich lange Seiten, wie die Schweizer Fahne", _cross(270, 32, 44), 292, 90),
    ("rechteck", "das Rechteck", "vier Ecken, zwei lange und zwei kurze Seiten", R(184, 150, 30, 58, "#6fae7a", 3), 236, 180)])
PIC["ch_bautisch"] = ("Auf dem Bautisch", R(0, 0, 360, 240, "#fdf6e7", 0) + R(14, 176, 332, 14, "#8a5a32", 2) + L(40, 190, 40, 236, "#6b4226", 9) + L(320, 190, 320, 236, "#6b4226", 9), [
    ("wuerfel", "der Bauklotz", "er steht fest, man kann ihn stapeln", R(34, 126, 50, 50, YE, 2.4) + P("M34 126L48 112H98L84 126M98 112V162L84 176", "#ffe49b", 2.2), 60, 100),
    ("kugel", "die Murmel", "sie rollt in jede Richtung", E(138, 152, 24, 24, "#8ec1ea", 2.4) + P("M124 144Q138 130 152 146", "none", 2.6), 138, 116),
    ("rolle", "der Käselaib", "flach liegt er still, auf dem Rand rollt er", P("M182 140V166Q220 186 258 166V140Z", "#e9b949", 2.4) + E(220, 140, 38, 12, "#fbe08c", 2.4), 220, 116),
    ("dach", "die Schokoladenschachtel", "vorn und hinten ist ein Dreieck", P("M276 176L298 132L320 176Z", "#f2c94c", 2.4) + P("M298 132L324 120L346 164L320 176Z", "#e6b93a", 2.4), 268, 90)])
PIC["ch_laengen"] = ("Auf dem Wanderweg", R(0, 0, 360, 240, "#eaf5e0", 0) + L(30, 20, 30, 224, "#7d8790", 2) + T(30, 12, "Start", 12), [
    ("lang", "der Wanderstock", "er ist am längsten", L(30, 48, 330, 48, "#8a5a32", 8) + E(332, 48, 8, 8, "#8a5a32", 2), 180, 30),
    ("mittel", "die Karotte", "kürzer als der Stock, länger als der Käfer", P("M30 100L190 112L30 124Z", OR, 2.4) + P("M30 112l-14 -10M30 112l-16 0M30 112l-14 10", "none", 3), 120, 90),
    ("kurz", "der Käfer", "er ist am kürzesten", E(54, 172, 24, 14, RD, 2.4) + L(54, 158, 54, 186, K, 2) + E(82, 172, 7, 8, K, 0), 58, 150)])
PIC["ch_kreis"] = ("Kreis mit Zirkel gezeichnet", R(0, 0, 360, 240, "#fff", 0) + "".join(L(x, 0, x, 240, "#e2ecf5", 1) for x in range(20, 360, 20)) + "".join(L(0, y, 360, y, "#e2ecf5", 1) for y in range(20, 240, 20)), [
    ("linie", "die Kreislinie", "alle ihre Punkte sind gleich weit von M entfernt", '<circle cx="180" cy="120" r="100" fill="none" stroke="%s" stroke-width="5"/>' % BLU, 260, 44),
    ("d", "der Durchmesser", "er geht durch M und ist doppelt so lang wie der Radius", L(80, 120, 280, 120, RD, 5), 110, 106),
    ("r", "der Radius", "er geht vom Mittelpunkt zur Kreislinie", L(180, 120, 240, 40, GR, 5), 226, 92),
    ("m", "der Mittelpunkt M", "hier sticht die Spitze des Zirkels ein", E(180, 120, 7, 7, K, 0), 180, 142)])
SHORT = {"oben": "oben", "mitte": "dazwischen", "vor": "vor der Station", "rechts": "rechts", "unter": "unter dem Seil", "dreieck": "Dreieck", "kreis": "Kreis", "quadrat": "Quadrat", "rechteck": "Rechteck",
         "wuerfel": "Bauklotz", "kugel": "Murmel", "rolle": "Käselaib", "dach": "Schachtel", "lang": "Wanderstock", "mittel": "Karotte", "kurz": "Käfer"}   # short labels for the guides
