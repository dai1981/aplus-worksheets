# -*- coding: utf-8 -*-
"""Pictures for maths in Spain (units without a number figure): the village square, a town map, a tiled wall, the market as solids, a prism with its words,
the circle, a triangle to solve, a feasible region, the axes in space, a determinant."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def kid(x, y, c): return E(x, y, 9, 9, "#e9bd95", 2) + P("M%d %dh16l4 24h-24Z" % (x - 8, y + 9), c, 2) + L(x - 4, y + 33, x - 4, y + 44, K, 3) + L(x + 4, y + 33, x + 4, y + 44, K, 3)
_font = E(180, 176, 52, 14, "#9cc9e8", 3) + R(174, 128, 12, 46, "#b9b2a6", 2.4) + E(180, 128, 26, 7, "#9cc9e8", 2.4)
PIC["es_plaza"] = ("En la plaza del pueblo", R(0, 0, 360, 150, "#d9ecf7", 0) + R(0, 150, 360, 90, "#e6d6b8", 0) + R(14, 56, 88, 100, "#f3e6cc", 2.4) + P("M8 58L58 26L108 58Z", "#c97b4a", 2.4) + R(44, 108, 28, 48, "#7a5230", 2) + _font + R(268, 176, 76, 8, "#8a5a32", 2) + L(278, 184, 278, 204, K, 4) + L(334, 184, 334, 204, K, 4), [
    ("arriba", "la paloma encima del tejado", "está arriba del todo, a la izquierda", E(58, 20, 12, 7, "#f4f4f0", 2) + E(68, 14, 5, 5, "#f4f4f0", 2) + P("M72 14l7 2l-7 2Z", OR, 1.2), 92, 20),
    ("entre", "la niña entre la casa y la fuente", "a un lado tiene la casa y al otro la fuente", kid(118, 146, RD), 118, 202),
    ("encima", "la pelota encima del banco", "toca el banco por arriba", E(306, 164, 12, 12, "#fff", 2.4) + P("M294 164Q306 156 318 164M306 152V176", "none", 1.8), 306, 142),
    ("debajo", "el gato debajo del banco", "el banco está por encima de él", E(304, 200, 15, 8, "#8d867a", 2) + E(320, 194, 7, 7, "#8d867a", 2) + P("M315 189l1-7l4 5ZM321 187l5-5l1 7Z", "#8d867a", 1.4), 304, 218),
    ("derecha", "la cometa a la derecha de la fuente", "está en el aire, más a la derecha que la fuente", P("M240 34L262 58L246 92L226 62Z", YE, 2.4) + P("M246 92q10 16-4 26", "none", 2), 274, 74)])
_st = "#d8d2c4"
PIC["es_plano"] = ("El plano de un barrio", R(0, 0, 360, 240, "#e9f1e2", 0) + "".join(R(0, y, 360, 26, _st, 0) for y in (62, 158)) + "".join(R(x, 0, 26, 240, _st, 0) for x in (106, 230)) + T(60, 79, "calle Mayor", 11) + T(60, 175, "calle del Río", 11), [
    ("panaderia", "la panadería", "esquina de arriba a la izquierda, encima de la calle Mayor", R(20, 14, 74, 40, "#f0c88a", 2.4) + E(57, 34, 20, 9, "#c98a3a", 2) + P("M46 30l5 8M56 28l5 9M66 29l4 8", "none", 1.8), 57, 34),
    ("cole", "el colegio", "en el centro del plano, entre las cuatro calles", R(142, 98, 78, 50, "#f3b6a4", 2.4) + P("M136 100L181 82L226 100Z", RD, 2.4) + R(174, 124, 14, 24, "#7a5230", 1.8), 181, 114),
    ("parque", "el parque", "a la derecha del colegio, cruzando una calle", R(268, 96, 82, 54, "#a9d6a0", 2.4) + E(290, 118, 13, 13, GR, 2) + E(326, 124, 13, 13, GR, 2) + R(287, 130, 6, 12, "#8a5a32", 1.4) + R(323, 136, 6, 10, "#8a5a32", 1.4), 309, 122),
    ("biblio", "la biblioteca", "debajo del colegio, al cruzar la calle del Río", R(142, 192, 78, 40, "#a9cdec", 2.4) + "".join(R(152 + i * 12, 202, 9, 22, c, 1.4) for i, c in enumerate((RD, YE, GR, PU, OR))), 181, 212),
    ("cruce", "el cruce de arriba a la derecha", "ahí se cortan la calle Mayor y la calle vertical de la derecha", E(243, 75, 11, 11, "#fff", 3), 243, 75)])
PIC["es_azulejos"] = ("Un zócalo de azulejos", R(0, 0, 360, 240, "#eee6d4", 0) + R(12, 10, 336, 220, "#fdfaf2", 2.4), [
    ("cuadrado", "el cuadrado apoyado en un vértice", "tiene 4 lados iguales y 4 ángulos rectos, aunque esté girado", P("M72 24L122 74L72 124L22 74Z", BLU, 3), 72, 74),
    ("hexagono", "el hexágono", "tiene 6 lados y 6 vértices", P("M152 74L180 26H236L264 74L236 122H180Z", "#8fce9f", 3), 208, 74),
    ("triangulo", "el triángulo", "tiene 3 lados y 3 vértices", P("M278 122H340V26Z", YE, 3), 320, 96),
    ("rectangulo", "el rectángulo", "tiene 4 ángulos rectos, 2 lados largos y 2 cortos", R(28, 146, 120, 66, "#e58a76", 3), 88, 179),
    ("circulo", "el círculo", "es redondo: no tiene lados ni vértices", E(214, 178, 38, 38, "#c9b1ea", 3), 214, 178),
    ("rombo", "el rombo", "tiene 4 lados iguales, pero sus ángulos no son rectos", P("M302 138L330 178L302 218L274 178Z", OR, 3), 302, 178)])
PIC["es_mercado"] = ("Un puesto del mercado", R(8, 108, 344, 10, "#8a5a32", 2) + R(8, 214, 344, 10, "#8a5a32", 2) + "".join(P("M%d 0h28v16q-14 12-28 0Z" % x, RD if i % 2 else "#fff", 1.6) for i, x in enumerate(range(12, 348, 28))), [
    ("esfera", "la naranja: una esfera", "rueda hacia todas partes y no tiene ninguna cara plana", E(62, 78, 30, 30, OR, 2.4) + P("M58 48q4-8 12-6", "none", 2.4), 62, 78),
    ("cilindro", "la lata de aceitunas: un cilindro", "tiene 2 bases redondas y una superficie curva", P("M150 58V98Q180 114 210 98V58Z", "#9bb84a", 2.4) + E(180, 58, 30, 10, "#e8ecee", 2.4), 180, 84),
    ("cubo", "el queso en cubo", "sus 6 caras son cuadrados iguales", P("M266 62L282 46H328V92L312 108H266Z", "#f7dd8a", 2.4) + P("M266 62H312V108M312 62L328 46", "none", 2.2), 288, 84),
    ("prisma", "la caja de galletas: un prisma", "tiene 6 caras rectangulares; las opuestas son iguales", P("M18 154L32 140H104V200L90 214H18Z", "#7fb7e6", 2.4) + P("M18 154H90V214M90 154L104 140", "none", 2.2), 54, 184),
    ("cono", "el cucurucho: un cono", "tiene 1 base redonda y 1 punta", P("M150 206L180 134L210 206Q180 222 150 206Z", "#e0b070", 2.4), 180, 186),
    ("piramide", "la caja de turrón: una pirámide", "tiene 1 base y triángulos que se juntan en una punta", P("M262 206L296 134L334 196L304 214Z", "#c9b1ea", 2.4) + L(296, 134, 304, 214, K, 2.2), 290, 184)])
PIC["es_prisma"] = ("Un prisma por dentro y por fuera", P("M70 92L120 52H300V152L250 200H70Z", "#eef5fb", 3) + P("M70 92H250V200M250 92L300 52", "none", 3) + P("M120 52V152H300M120 152L70 200", "none", 2, K, "stroke-dasharray='7 6'"), [
    ("cara", "una cara", "es una parte plana del cuerpo", P("M70 92H250V200H70Z", YE, 3), 160, 146),
    ("arista", "una arista", "es el segmento donde se juntan dos caras", L(120, 52, 300, 52, BLU, 7), 210, 36),
    ("vertice", "un vértice", "es el punto donde se juntan tres aristas", E(250, 92, 9, 9, RD, 2), 272, 108),
    ("oculta", "una arista oculta", "se dibuja a trazos porque no se ve desde delante", L(120, 60, 120, 146, GR, 5, "8 7"), 102, 124)])
PIC["es_circulo"] = ("Las partes de la circunferencia", W0 + E(180, 120, 98, 98, "#eef5fb", 0), [
    ("circ", "la circunferencia", "es la línea: todos sus puntos están a la misma distancia del centro", E(180, 120, 98, 98, "none", 5), 180, 12),
    ("centro", "el centro", "ahí se pincha el compás", E(180, 120, 7, 7, RD, 0), 180, 138),
    ("radio", "un radio", "va del centro a la circunferencia", L(180, 120, 249, 51, BLU, 5), 226, 96),
    ("diametro", "un diámetro", "cruza por el centro y mide 2 radios", L(82, 120, 278, 120, OR, 5), 122, 106),
    ("cuerda", "una cuerda", "une dos puntos de la circunferencia sin pasar por el centro", L(104, 182, 240, 197, PU, 5), 172, 176),
    ("arco", "un arco", "es un trozo de la circunferencia", P("M93 75A98 98 0 0 1 135 33", "none", 9, GR), 98, 42)])
PIC["es_cubo"] = ("Un cubo en el espacio", W0 + P("M90 90L150 46H290V166L230 210H90Z", "#f3f7fb", 0) + P("M150 46V166H290M150 166L90 210", "none", 2.2, "#8d97a1", "stroke-dasharray='7 6'") + P("M90 90H230V210H90ZM90 90L150 46H290V166L230 210M230 90L290 46", "none", 2.6) + T(78, 218, "A", 15) + T(242, 218, "B", 15) + T(302, 172, "C", 15) + T(138, 160, "D", 15) + T(78, 90, "E", 15) + T(244, 104, "F", 15) + T(302, 42, "G", 15) + T(140, 38, "H", 15), [
    ("diag", "la diagonal del cubo", "va de A a G por el interior; con arista a mide a√3", L(90, 210, 290, 46, RD, 5), 206, 126),
    ("cara", "la diagonal de una cara", "va de B a E sin salir de la cara de delante; con arista a mide a√2", L(230, 210, 90, 90, OR, 5), 118, 132),
    ("para", "una arista paralela a AB", "HG tiene la misma dirección que AB y no la corta", L(150, 46, 290, 46, GR, 6), 220, 32),
    ("cruza", "una arista que se cruza con AB", "CG no corta a AB ni es paralela a ella", L(290, 46, 290, 166, PU, 6), 308, 108),
    ("base", "el plano de la base", "contiene A, B, C y D", P("M90 210H230L290 166H150Z", "#a9cdec", 2.4), 190, 190)])
PIC["es_triangulo"] = ("Un triángulo con sus letras", W0 + P("M50 200L310 200L230 50Z", "#eef5fb", 3) + T(34, 212, "A", 18) + T(326, 212, "B", 18) + T(230, 34, "C", 18), [
    ("a", "el lado a", "está enfrente del ángulo A", L(310, 200, 230, 50, RD, 6), 288, 116),
    ("b", "el lado b", "está enfrente del ángulo B", L(50, 200, 230, 50, BLU, 6), 122, 112),
    ("c", "el lado c", "está enfrente del ángulo C", L(50, 200, 310, 200, GR, 6), 190, 220),
    ("ang", "el ángulo A", "es el que forman los lados b y c", P("M50 200L92 200A42 42 0 0 0 82 173Z", YE, 2.4), 104, 186),
    ("h", "la altura sobre c", "es perpendicular a c: divide el triángulo en dos triángulos rectángulos", L(230, 50, 230, 200, OR, 4, "8 6") + R(216, 186, 14, 14, "none", 2), 214, 138)])
PIC["es_region"] = ("La región factible", W0 + P("M50 210V20M50 210H340", "none", 2.6) + L(50, 60, 250, 210, "#8d97a1", 3) + L(50, 110, 320, 210, "#8d97a1", 3) + T(334, 226, "x", 14) + T(38, 26, "y", 14), [
    ("region", "la región factible", "son los puntos que cumplen todas las restricciones a la vez", P("M50 210V110L181.7 158.8L250 210Z", "#cfe6d6", 2), 116, 172),
    ("vertice", "un vértice de la región", "ahí se cortan dos de las rectas frontera; el óptimo se busca en puntos así", E(181.7, 158.8, 8, 8, RD, 2), 200, 144),
    ("recta", "una recta frontera", "sale al cambiar la desigualdad por un igual", L(50, 60, 250, 210, BLU, 4), 98, 80),
    ("fuera", "un punto que no vale", "incumple alguna restricción", E(272, 92, 7, 7, OR, 2), 272, 72)])

# short names for the labelled picture in the guides (!pic)
SHORT = {"es_plaza": {"arriba": "encima del tejado", "entre": "entre la casa y la fuente", "encima": "encima", "debajo": "debajo", "derecha": "a la derecha"},
         "es_plano": {"panaderia": "panadería", "cole": "colegio", "parque": "parque", "biblio": "biblioteca", "cruce": "cruce"},
         "es_azulejos": {"cuadrado": "cuadrado", "hexagono": "hexágono", "triangulo": "triángulo", "rectangulo": "rectángulo", "circulo": "círculo", "rombo": "rombo"},
         "es_mercado": {"esfera": "esfera", "cilindro": "cilindro", "cubo": "cubo", "prisma": "prisma", "cono": "cono", "piramide": "pirámide"},
         "es_prisma": {"cara": "cara", "arista": "arista", "vertice": "vértice", "oculta": "arista oculta"},
         "es_circulo": {"circ": "circunferencia", "centro": "centro", "radio": "radio", "diametro": "diámetro", "cuerda": "cuerda", "arco": "arco"},
         "es_cubo": {"diag": "diagonal del cubo", "cara": "diagonal de una cara", "para": "paralela a AB", "cruza": "se cruza con AB", "base": "base"},
         "es_triangulo": {"a": "a", "b": "b", "c": "c", "ang": "ángulo A", "h": "altura"},
         "es_region": {"region": "región factible", "vertice": "vértice", "recta": "recta frontera", "fuera": "no vale"}}
