# -*- coding: utf-8 -*-
"""Pictures for maths in Austria: an alpine hut (shapes), the giant wheel in the Prater (position words)."""
import math
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
from pics_mth_de import kid
BLU, GR, OR, RD, YE = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d"
PIC = {}
PIC["at_almhuette"] = ("Eine Almhütte", R(0, 0, 360, 240, "#d6ebf7", 0) + P("M0 150L70 60L120 112L190 30L280 120L360 70V240H0Z", "#b9c6cf", 0) + R(0, 200, 360, 40, "#a8d48b", 0) + R(90, 118, 180, 86, "#c98b5a", 3) + "".join(L(90, y, 270, y, "#a5673a", 1.4) for y in (134, 150, 166, 182)), [
    ("dreieck", "das Dreieck", "der Giebel hat drei Ecken und drei Seiten", P("M66 120L180 46L294 120Z", RD, 3), 92, 76),
    ("kreis", "der Kreis", "das Dachfenster ist rund und hat keine Ecke", E(180, 92, 16, 16, "#8ec1ea", 3), 180, 92),
    ("quadrat", "das Quadrat", "vier gleich lange Seiten", R(112, 138, 34, 34, "#8ec1ea", 3), 129, 155),
    ("rechteck", "das Rechteck", "die Tür: zwei lange und zwei kurze Seiten", R(196, 150, 30, 54, "#6fae7a", 3), 211, 178)])
_w = "".join(L(180, 104, 180 + 84 * math.cos(i * math.pi / 5), 104 + 84 * math.sin(i * math.pi / 5), "#9aa7b0", 1.6) for i in range(10)) + E(180, 104, 84, 84, "none", 3) + L(180, 104, 128, 214, K, 5) + L(180, 104, 232, 214, K, 5) + "".join(R(180 + 84 * math.cos(i * math.pi / 5 + math.pi / 2) - 11, 104 + 84 * math.sin(i * math.pi / 5 + math.pi / 2) - 8, 22, 16, "#f1b7ac", 1.8, 'rx="3"') for i in range(10) if i not in (5, 0))
PIC["at_prater"] = ("Im Wiener Prater", R(0, 0, 360, 240, "#d6ebf7", 0) + R(0, 206, 360, 34, "#a8d48b", 0) + _w, [
    ("oben", "die Gondel ganz oben", "von hier sieht man am weitesten", R(167, 8, 26, 20, RD, 2.4, 'rx="4"'), 222, 14),
    ("unten", "die Gondel ganz unten", "hier steigt man ein", R(167, 180, 26, 20, YE, 2.4, 'rx="4"'), 180, 220),
    ("links", "das Kind links vom Riesenrad", "das Rad steht rechts von ihm", kid(44, 172, BLU), 44, 228),
    ("rechts", "der Eisstand rechts vom Riesenrad", "das Rad steht links von ihm", R(284, 168, 52, 42, "#fff", 2.4) + P("M278 168L310 144L342 168Z", OR, 2.4) + E(310, 186, 8, 8, "#f1b7ac", 1.8), 310, 226),
    ("mitte", "die Nabe in der Mitte", "alle Speichen treffen sich hier", E(180, 104, 9, 9, K, 0), 212, 122)])
