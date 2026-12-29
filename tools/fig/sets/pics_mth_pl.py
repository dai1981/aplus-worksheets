# -*- coding: utf-8 -*-
"""Pictures for maths in Poland (units without a number figure): a steam engine made of shapes, solids on a kitchen shelf with a paper cut-out from Łowicz, a town-hall clock with Roman numerals,
the parts of a pyramid with a square base, the sides of a right triangle seen from α, the graph of a polynomial with its roots, a choice tree (zupa and drugie danie)."""
from math import sin, cos, pi
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#ea7a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2 = "#a9cdec", "#9bcf9f", "#f9d3a4", "#f3b6a4", "#c9b1ea"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def dash(x1, y1, x2, y2, c="#8a948d", w=2): return L(x1, y1, x2, y2, c, w, "6 5")
# ---- klasa 1: lokomotywa z figur
PIC["pl_lokomotywa"] = ("Lokomotywa z figur", R(0, 0, 360, 196, "#e3f0f8", 0) + R(0, 196, 360, 44, "#d9c7a8", 0) + L(0, 196, 360, 196, K, 4) + R(96, 176, 184, 8, K, 0), [
    ("prost", "prostokąt", "4 boki: dwa dłuższe i dwa krótsze", R(170, 108, 116, 58, GR, 3), 228, 138), ("kwad", "kwadrat", "4 boki, wszystkie tak samo długie", R(92, 78, 72, 72, BLU, 3), 128, 62),
    ("troj", "trójkąt", "3 boki i 3 wierzchołki", P("M286 184V120L336 184Z", OR, 3), 326, 110), ("kolo", "koło", "nie ma boków ani wierzchołków", E(120, 176, 20, 20, RD, 3) + E(186, 176, 20, 20, RD, 3) + E(252, 176, 20, 20, RD, 3) + D(120, 176) + D(186, 176) + D(252, 176), 186, 216),
    ("komin", "komin: też prostokąt, tylko stoi", "4 boki, jest wyższy niż szerszy", R(240, 58, 24, 50, PU, 3) + E(270, 40, 13, 9, "#fff", 2) + E(296, 26, 17, 11, "#fff", 2), 196, 52)])
# ---- klasa 2: półka w kuchni i wycinanka
_h = "M64 60C50 40 22 48 28 74C33 94 52 104 64 116"
PIC["pl_polka"] = ("Półka babci i wycinanka z Łowicza", R(0, 0, 360, 240, "#fdf6e6", 0) + R(132, 162, 220, 9, WO, 2) + R(10, 18, 108, 138, "#fff", 2.4), [
    ("wyc", "oś symetrii", "zagniesz tu kartkę i obie połowy się pokryją", P(_h + "C76 104 95 94 100 74C106 48 78 40 64 60Z", RD, 2.4) + P("M64 116V146M64 132L48 122M64 132L80 122", "none", 4, GR) + E(46, 72, 7, 7, YE, 2) + E(82, 72, 7, 7, YE, 2) + dash(64, 22, 64, 152, K, 3), 64, 178),
    ("sz", "sześcian", "6 ścian i każda jest kwadratem", R(142, 120, 42, 42, B2, 2.4) + P("M142 120L154 108H196L184 120Z", "#d3e6f5", 2.4) + P("M184 120L196 108V150L184 162Z", BLU, 2.4), 168, 190), ("prp", "prostopadłościan", "karton mleka: ściany są prostokątami", R(212, 76, 34, 86, "#fff", 2.4) + P("M212 76L224 64H258L246 76Z", G2, 2.4) + P("M246 76L258 64V150L246 162Z", GR, 2.4) + T(229, 122, "mleko", 10), 236, 206),
    ("wal", "walec", "puszka: dwa koła i bok, który się toczy", P("M272 112V156Q290 168 308 156V112Z", OR, 2.4) + E(290, 112, 18, 7, O2, 2.4), 290, 190), ("kula", "kula", "jabłko: cała okrągła, toczy się w każdą stronę", E(334, 146, 16, 16, RD, 2.4) + P("M334 130Q336 122 341 120", "none", 2.4), 328, 106)])
# ---- klasa 4: zegar na ratuszu
_r = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
def _n(i, c=K, s=16): return T(180 + 78 * sin(i * pi / 6), 126 - 78 * cos(i * pi / 6), _r[i], s, c)
PIC["pl_ratusz"] = ("Zegar na wieży ratusza", R(0, 0, 360, 240, "#e3f0f8", 0) + R(76, 22, 208, 218, "#d08a63", 2.6) + E(180, 126, 98, 98, "#fffdf5", 4) + "".join(_n(i) for i in range(12) if i not in (4, 6, 9, 11)) + L(180, 126, 180, 74, K, 4) + L(180, 126, 208, 142, K, 6) + D(180, 126, 6), [
    ("iv", "IV = 5 − 1", "I stoi przed V, więc odejmujemy", E(248, 165, 19, 16, YE, 2.4) + _n(4), 322, 182), ("vi", "VI = 5 + 1", "I stoi po V, więc dodajemy", E(180, 204, 19, 15, G2, 2.4) + _n(6), 322, 226), ("ix", "IX = 10 − 1", "I stoi przed X, więc odejmujemy", E(102, 126, 18, 15, O2, 2.4) + _n(9), 38, 126), ("xi", "XI = 10 + 1", "I stoi po X, więc dodajemy", E(141, 58, 18, 15, B2, 2.4) + _n(11), 38, 46)])
# ---- klasa 8: ostrosłup
PIC["pl_ostroslup"] = ("Ostrosłup prawidłowy czworokątny", W0 + dash(120, 150, 270, 150) + dash(120, 150, 60, 206) + dash(120, 150, 165, 30) + R(168, 170, 9, 9, "none", 1.8), [
    ("pp", "podstawa (Pp)", "kwadrat; jego pole to a · a", P("M60 206H210L270 150H120Z", G2, 2.4), 100, 226), ("sc", "ściana boczna", "trójkąt równoramienny, są takie 4", P("M60 206H210L165 30Z", B2, 2.4), 74, 110), ("h", "wysokość ostrosłupa (H)", "od wierzchołka prosto w dół do środka podstawy", L(165, 30, 165, 178, RD, 5), 284, 100), ("hs", "wysokość ściany (h)", "leży na ścianie bocznej, jest dłuższa niż H", L(165, 30, 135, 206, OR, 5), 292, 220),
    ("w", "wierzchołek ostrosłupa", "tu spotykają się wszystkie ściany boczne", D(165, 30, 8, PU), 250, 26)])
# ---- liceum 1: trójkąt prostokątny
PIC["pl_trojkat"] = ("Boki trójkąta z perspektywy kąta α", W0 + P("M50 186L290 186L290 60Z", "#eef5fb", 0) + P("M274 186V170H290", "none", 2) + D(281, 178, 2.4), [
    ("alfa", "kąt α", "z tego kąta patrzymy na boki", P("M94 186A44 44 0 0 0 89 165.5L50 186Z", YE, 2.4), 112, 174), ("przy", "przyprostokątna przy kącie α", "dotyka α i kąta prostego", L(50, 186, 290, 186, GR, 8), 160, 212), ("nap", "przyprostokątna naprzeciw α", "nie dotyka kąta α", L(290, 186, 290, 60, RD, 8), 250, 36), ("prz", "przeciwprostokątna", "leży naprzeciw kąta prostego, jest najdłuższa", L(50, 186, 290, 60, BLU, 8), 96, 102)])
# ---- liceum 2: wielomian W(x) = x(x - 2)(x + 2)
def _X(x): return 180 + 46 * x
def _Y(y): return 122 - 24 * y
_w = "M" + "L".join("%.1f %.1f" % (_X(i / 10), _Y((i / 10) ** 3 - 4 * i / 10)) for i in range(-25, 26))
PIC["pl_wielomian"] = ("Wykres W(x) = x³ − 4x", W0 + "".join(L(_X(i), 14, _X(i), 230, "#e2e8e4", 1.4) for i in range(-3, 4)) + L(24, 122, 336, 122, K, 2.4) + L(180, 14, 180, 230, K, 2.4) + T(330, 138, "x", 14) + P(_w, "none", 4, BLU), [
    ("m2", "x = −2", "pierwiastek z czynnika (x + 2)", D(_X(-2), 122, 8, RD), 56, 146), ("m0", "x = 0", "pierwiastek z czynnika x wyłączonego przed nawias", D(180, 122, 8, GR), 208, 146), ("m22", "x = 2", "pierwiastek z czynnika (x − 2)", D(_X(2), 122, 8, OR), 296, 104), ("w1", "W(1) = −3", "tyle wynosi reszta z dzielenia przez (x − 1)", D(_X(1), _Y(-3), 8, PU), 278, 196)])
# ---- liceum 4: drzewko wyboru
def _br(x, y, a): return "".join(L(x, y, x + 78, y + d, "#8a948d", 2) for d in a)
PIC["pl_obiad"] = ("Obiad w barze mlecznym: drzewko wyborów", W0 + L(40, 120, 128, 66, K, 2.4) + L(40, 120, 128, 174, K, 2.4) + _br(140, 66, (-40, 0, 40)) + _br(140, 174, (-40, 0, 40)), [
    ("st", "początek", "stąd wychodzą wszystkie wybory", D(40, 120, 9, PU), 40, 146), ("e1", "zupa: 2 możliwości", "pierwszy etap wyboru", D(134, 66, 11, RD) + D(134, 174, 11, RD), 116, 28), ("e2", "drugie danie: 3 możliwości", "drugi etap, tyle samo przy każdej zupie", "".join(R(212, y - 9, 18, 18, BLU, 2, 3) for y in (26, 66, 106)) + "".join(R(212, y - 9, 18, 18, B2, 2, 3) for y in (134, 174, 214)), 104, 222), ("razem", "2 · 3 = 6 obiadów", "liczba wszystkich końców drzewka", P("M246 18H258V222H246", "none", 4, GR), 306, 122)])
