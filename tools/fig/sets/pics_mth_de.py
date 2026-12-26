# -*- coding: utf-8 -*-
"""Pictures for maths in Germany (units without a number figure): a playground, a shelf with solids, a half-timbered house, lines on squared paper,
the special lines of a triangle, a right-angled triangle, a line in space."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d"
PIC = {}
def kid(x, y, c): return E(x, y, 9, 9, "#f6d3b3", 2) + P("M%d %dh16l4 24h-24Z" % (x - 8, y + 9), c, 2) + L(x - 4, y + 33, x - 4, y + 44, K, 3) + L(x + 4, y + 33, x + 4, y + 44, K, 3)
_grid = R(0, 0, 360, 240, "#fff", 0) + "".join(L(x, 0, x, 240, "#d5e4f2", 1) for x in range(20, 360, 20)) + "".join(L(0, y, 360, y, "#d5e4f2", 1) for y in range(20, 240, 20))
PIC["de_spielplatz"] = ("Auf dem Spielplatz", R(0, 0, 360, 170, "#d6ebf7", 0) + R(0, 170, 360, 70, "#a8d48b", 0) + R(24, 96, 70, 74, "#c98b5a", 2.4) + P("M14 98L59 60L104 98Z", RD, 2.4) + R(150, 128, 92, 9, "#8a5a32", 2) + R(158, 137, 8, 44, "#8a5a32", 1.6) + R(226, 137, 8, 44, "#8a5a32", 1.6) + R(290, 90, 16, 90, "#8a5a32", 2) + E(298, 72, 40, 36, GR, 2.4), [
    ("auf", "der Vogel auf dem Dach", "er sitzt höher als das Haus", E(59, 48, 12, 8, BLU, 2) + E(72, 42, 6, 6, BLU, 2) + P("M77 41l7 2l-7 2Z", OR, 1), 62, 26),
    ("vor", "das Kind vor dem Haus", "das Haus steht hinter ihm", kid(59, 136, YE), 59, 206),
    ("unter", "der Ball unter der Bank", "die Bank ist über ihm", E(196, 168, 13, 13, "#fff", 2.4) + P("M183 168H209", RD, 3), 196, 200),
    ("aufbank", "der Rucksack auf der Bank", "er liegt höher als die Sitzfläche", R(184, 98, 28, 30, "#7c5cc4", 2.4, 'rx="6"') + R(190, 110, 16, 11, "#b7a3e6", 1.6), 198, 84),
    ("zwischen", "der Hund zwischen Bank und Baum", "links steht die Bank, rechts der Baum", E(264, 176, 15, 9, "#d2a679", 2) + E(279, 166, 7, 7, "#d2a679", 2) + L(255, 184, 255, 196, K, 3) + L(272, 184, 272, 196, K, 3), 262, 212)])
PIC["de_regal"] = ("Im Regal der Klasse", R(12, 108, 336, 12, "#8a5a32", 2) + R(12, 212, 336, 12, "#8a5a32", 2), [
    ("wuerfel", "der Würfel", "6 gleiche quadratische Flächen, 8 Ecken und 12 Kanten", P("M34 64L50 48H94V92L78 108H34Z", YE, 2.4) + P("M34 64H78V108M78 64L94 48", "none", 2.2), 62, 34),
    ("kugel", "die Kugel", "keine Ecken und keine Kanten, sie rollt in jede Richtung", E(180, 78, 30, 30, RD, 2.4) + P("M162 66Q170 54 182 54", "none", 2.4), 180, 34),
    ("zylinder", "der Zylinder", "2 Kreise und 1 gewölbte Fläche", P("M266 54V98Q296 114 326 98V54Z", GR, 2.4) + E(296, 54, 30, 10, "#cfe9d6", 2.4), 296, 30),
    ("quader", "der Quader", "6 rechteckige Flächen, immer 2 gegenüber sind gleich", P("M18 178L34 162H112V196L96 212H18Z", "#8ec1ea", 2.4) + P("M18 178H96V212M96 178L112 162", "none", 2.2), 62, 146),
    ("kegel", "der Kegel", "1 Kreis unten und 1 Spitze oben", P("M150 204L180 140L210 204Q180 220 150 204Z", OR, 2.4), 180, 126),
    ("pyramide", "die Pyramide", "1 Quadrat unten und 4 Dreiecke, die sich in der Spitze treffen", P("M262 204L296 140L334 194L304 212Z", "#d5bdea", 2.4) + L(296, 140, 304, 212, K, 2.2), 296, 126)])
PIC["de_haus"] = ("Ein Fachwerkhaus", R(0, 0, 360, 240, "#d6ebf7", 0) + R(0, 206, 360, 34, "#a8d48b", 0) + R(70, 104, 220, 104, "#fff3da", 3) + "".join(L(x, 104, x, 208, "#6b4226", 6) for x in (72, 180, 288)) + L(70, 156, 290, 156, "#6b4226", 6), [
    ("dreieck", "das Dreieck", "3 gerade Seiten und 3 Ecken", P("M56 104L180 26L304 104Z", RD, 3), 250, 54),
    ("kreis", "der Kreis", "eine runde Linie, keine Ecke", E(180, 72, 18, 18, "#8ec1ea", 3), 180, 72),
    ("quadrat", "das Quadrat", "4 gleich lange Seiten und 4 rechte Winkel", R(108, 112, 36, 36, "#8ec1ea", 3), 126, 130),
    ("rechteck", "das Rechteck", "4 rechte Winkel, 2 lange und 2 kurze Seiten", R(216, 162, 28, 46, "#6fae7a", 3), 230, 185)])
PIC["de_linien"] = ("Linien auf Karopapier", _grid, [
    ("strecke", "die Strecke", "sie hat einen Anfangspunkt und einen Endpunkt", L(40, 40, 140, 40, BLU, 5) + L(40, 32, 40, 48, BLU, 4) + L(140, 32, 140, 48, BLU, 4), 90, 24),
    ("strahl", "der Strahl", "er hat einen Anfangspunkt, aber kein Ende", L(200, 40, 358, 40, OR, 5) + L(200, 32, 200, 48, OR, 4), 280, 24),
    ("gerade", "die Gerade g", "sie hat keinen Anfang und kein Ende", L(0, 100, 360, 100, K, 4) + T(20, 86, "g", 17), 60, 86),
    ("parallel", "die Parallele zu g", "der Abstand zu g ist überall gleich", L(0, 180, 360, 180, GR, 5), 60, 196),
    ("senkrecht", "die Senkrechte zu g", "sie bildet mit g rechte Winkel", L(240, 60, 240, 240, RD, 5) + R(240, 84, 16, 16, "none", 2.4), 262, 140)])
PIC["de_ecktransversalen"] = ("Besondere Linien im Dreieck", R(0, 0, 360, 240, "#fff", 0) + P("M40 206L330 206L130 34Z", "#eef5fb", 3) + T(28, 214, "A", 17) + T(342, 214, "B", 17) + T(128, 18, "C", 17), [
    ("hoehe", "die Höhe auf c", "sie startet in C und trifft die Seite c im rechten Winkel", L(130, 34, 130, 206, RD, 4.5) + R(130, 192, 14, 14, "none", 2.2), 114, 130),
    ("sh", "die Seitenhalbierende von c", "sie geht von C zur Mitte der Seite c", L(130, 34, 185, 206, BLU, 4.5) + E(185, 206, 5, 5, BLU, 1), 168, 118),
    ("wh", "die Winkelhalbierende von β", "sie teilt den Winkel bei B in zwei gleich große Winkel", L(330, 206, 87, 116, GR, 4.5), 262, 164),
    ("ms", "die Mittelsenkrechte von c", "sie steht in der Mitte von c senkrecht, muss aber nicht durch C gehen", L(185, 236, 185, 40, OR, 4) + R(185, 192, 14, 14, "none", 2.2), 198, 224)])
PIC["de_rechtwinklig"] = ("Ein rechtwinkliges Dreieck", R(0, 0, 360, 240, "#fff", 0) + P("M50 200H310V50Z", "#eef5fb", 0) + R(290, 180, 20, 20, "none", 2.4), [
    ("hyp", "die Hypotenuse", "die längste Seite, sie liegt dem rechten Winkel gegenüber", L(50, 200, 310, 50, RD, 6), 164, 112),
    ("gk", "die Gegenkathete von α", "sie liegt dem Winkel α gegenüber", L(310, 50, 310, 200, BLU, 6), 330, 125),
    ("ak", "die Ankathete von α", "sie liegt am Winkel α an und ist nicht die längste Seite", L(50, 200, 310, 200, GR, 6), 190, 218),
    ("alpha", "der Winkel α", "seine Schenkel sind Ankathete und Hypotenuse", P("M50 200L112 200A62 62 0 0 0 104 169Z", YE, 2.4) + T(90, 190, "α", 17), 40, 178)])
PIC["de_raumgerade"] = ("Eine Gerade im Raum", R(0, 0, 360, 240, "#fff", 0) + L(120, 170, 120, 16, K, 2.4) + L(120, 170, 350, 170, K, 2.4) + L(120, 170, 30, 236, K, 2.4) + T(134, 20, "z", 15) + T(346, 156, "y", 15) + T(24, 222, "x", 15), [
    ("stuetz", "der Stützvektor", "er führt vom Ursprung zu einem Punkt der Geraden", L(120, 170, 196, 104, BLU, 5) + P("M196 104l-14 4l8 9Z", BLU, 1), 146, 122),
    ("richtung", "der Richtungsvektor", "er zeigt, wohin die Gerade läuft", L(196, 104, 262, 80, RD, 6) + P("M262 80l-15 -1l5 11Z", RD, 1), 236, 74),
    ("ursprung", "der Ursprung", "der Punkt (0|0|0), in dem sich die Achsen treffen", E(120, 170, 6, 6, K, 0), 104, 158),
    ("gerade", "die Gerade g", "alle Punkte, die man vom Stützpunkt aus erreicht", L(60, 153, 190, 106, GR, 3.5) + L(270, 77, 356, 46, GR, 3.5), 326, 40)])
