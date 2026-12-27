# -*- coding: utf-8 -*-
"""Pictures for maths in Argentina (units without a number figure): the school yard, a neighbourhood of blocks (cuadras) with its square and diagonal,
the shapes of a woven guard, the shelf of the almacén (solids), Buenos Aires landmarks as solids, a truco score made of matches."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, CEL = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8ec9ee"
PIC = {}
# ---- the yard at break: flag pole, girl with a guardapolvo, bench, dog, kite
def nene(x, y): return E(x, y, 9, 9, "#e9bd95", 2) + P("M%d %dh16l5 27h-26Z" % (x - 8, y + 9), "#fff", 2) + L(x, y + 12, x, y + 34, "#b9c4cc", 1.6) + L(x - 4, y + 36, x - 4, y + 46, K, 3) + L(x + 4, y + 36, x + 4, y + 46, K, 3)
PIC["ar_patio"] = ("En el patio de la escuela", R(0, 0, 360, 150, "#dff0fa", 0) + R(0, 150, 360, 90, "#d9cdb6", 0) + R(12, 60, 104, 96, "#f6e2b8", 2.4) + R(12, 48, 104, 14, "#b9705a", 2.4) + R(50, 112, 28, 44, "#7a5230", 2) + R(24, 78, 22, 20, CEL, 2) + R(82, 78, 22, 20, CEL, 2) + L(206, 24, 206, 196, "#8d97a1", 5) + R(194, 194, 24, 8, "#8d97a1", 2)
    + R(268, 176, 78, 8, "#3f8f5a", 2) + L(278, 184, 278, 204, K, 4) + L(336, 184, 336, 204, K, 4), [
    ("arriba", "la bandera arriba del mástil", "está en la punta: hay que levantar la vista", R(208, 24, 54, 11, CEL, 1.8) + R(208, 35, 54, 11, "#fff", 1.8) + R(208, 46, 54, 11, CEL, 1.8) + E(235, 40.5, 4, 4, YE, 1), 288, 40),
    ("entre", "la nena entre el aula y el mástil", "a un lado tiene el aula y al otro, el mástil", nene(160, 140), 160, 204),
    ("encima", "la mochila arriba del banco", "está apoyada en el asiento", R(292, 148, 28, 28, RD, 2.2, 7) + R(298, 160, 16, 11, "#e58a76", 1.6, 3) + P("M300 148q6-9 12 0", "none", 2.4), 306, 130),
    ("debajo", "el perro debajo del banco", "el banco le queda por encima", E(306, 201, 17, 8, "#b98a5a", 2) + E(326, 194, 8, 7, "#b98a5a", 2) + P("M330 189l5 8l-7 1Z", "#7a5230", 1.4) + P("M290 198q-9-4-8-11", "none", 2.4), 306, 222),
    ("adelante", "la pelota adelante de la puerta", "está más cerca de vos que la puerta", E(64, 186, 13, 13, "#fff", 2.4) + P("M52 182q12 8 24 0M64 173v26", "none", 1.6), 92, 196)])
# ---- blocks, a square, a diagonal
PIC["ar_barrio"] = ("Un barrio en damero", R(0, 0, 360, 240, "#cfcabd", 0) + "".join(R(12 + i * 88, 12 + j * 76, 70, 58, "#f2ead8", 1.6) for i in range(4) for j in range(3) if (i, j) != (1, 1)), [
    ("plaza", "la plaza", "ocupa una manzana entera, sin casas", R(100, 88, 70, 58, "#a9d6a0", 2.4) + P("M100 88L170 146M170 88L100 146", "none", 2, "#e9dfc2") + E(135, 117, 10, 10, CEL, 2) + E(114, 103, 7, 7, GR, 1.6) + E(156, 131, 7, 7, GR, 1.6), 135, 78),
    ("escuela", "la escuela", "está a la derecha de la plaza, cruzando una calle", R(192, 92, 62, 50, "#fff", 2.2) + P("M192 104H254", "none", 2) + R(216, 118, 14, 24, "#7a5230", 1.8) + T(223, 98, "ESCUELA", 9), 223, 156),
    ("panaderia", "la panadería", "está arriba a la izquierda, en la esquina del plano", R(16, 16, 40, 50, "#f0c88a", 2) + E(36, 42, 14, 8, "#c98a3a", 1.8) + P("M29 38l4 8M36 37l4 9", "none", 1.5), 68, 40),
    ("esquina", "una esquina", "es el lugar donde se cruzan dos calles", E(91, 79, 9, 9, RD, 2), 72, 80),
    ("cuadra", "una cuadra", "es el tramo de calle que va de una esquina a la otra", L(272, 155, 350, 155, BLU, 7), 311, 172)])
# ---- woven guard with flat shapes
_z = "".join(P("M%d 10l12 12l12-12Z" % x, RD, 0) + P("M%d 230l12-12l12 12Z" % x, RD, 0) for x in range(12, 340, 24))
PIC["ar_guarda"] = ("Una guarda tejida en el telar", R(0, 0, 360, 240, "#5b2f2a", 0) + R(8, 24, 344, 192, "#f6ead2", 2) + _z, [
    ("rombo", "el rombo", "tiene 4 lados iguales; parado en una punta parece más alto que ancho", P("M62 34L94 78L62 122L30 78Z", RD, 3), 62, 78),
    ("cuadrado", "el cuadrado girado", "tiene 4 lados iguales y 4 esquinas rectas, aunque esté parado en un vértice", P("M160 32L206 78L160 124L114 78Z", BLU, 3), 160, 78),
    ("hexagono", "el hexágono", "tiene 6 lados y 6 vértices", P("M226 78L250 36H298L322 78L298 120H250Z", YE, 3), 274, 78),
    ("triangulo", "el triángulo", "tiene 3 lados y 3 vértices", P("M28 206L72 136L116 206Z", GR, 3), 72, 184),
    ("rectangulo", "el rectángulo", "tiene 4 esquinas rectas; sus lados son iguales de a dos", R(136, 144, 106, 56, "#e08a5a", 3), 189, 172),
    ("circulo", "el círculo", "es redondo: no tiene lados ni vértices", E(292, 172, 32, 32, "#c9b1ea", 3), 292, 172)])
# ---- shelf of the almacén
PIC["ar_almacen"] = ("En el estante del almacén", R(0, 0, 360, 240, "#f7efe0", 0) + R(8, 108, 344, 10, "#8a5a32", 2) + R(8, 216, 344, 10, "#8a5a32", 2), [
    ("esfera", "la pelota: una esfera", "rueda para cualquier lado y no tiene caras planas", E(62, 77, 30, 30, "#fff", 2.6) + P("M62 62l13 9l-5 15h-16l-5-15Z", K, 1.4), 62, 30),
    ("cilindro", "la lata de duraznos: un cilindro", "tiene 2 bases redondas y una superficie curva", P("M150 50V98Q180 114 210 98V50Z", OR, 2.4) + E(180, 50, 30, 10, "#e8ecee", 2.4) + E(180, 80, 13, 11, "#f7d58a", 2), 180, 28),
    ("cubo", "el cubo mágico", "sus 6 caras son cuadrados iguales", P("M264 62L282 44H330V90L312 108H264Z", "#fff", 2.4) + "".join(R(264 + i * 16, 62 + j * 15.3, 16, 15.3, (RD, YE, GR, BLU, "#fff", OR)[(i * 2 + j) % 6], 1.6) for i in range(3) for j in range(3)) + P("M264 62H312V108M312 62L330 44", "none", 2.2), 296, 28),
    ("prisma", "el paquete de yerba: un prisma", "tiene 6 caras rectangulares; las opuestas son iguales", P("M28 146L42 134H96V204L82 216H28Z", "#3f8f5a", 2.4) + P("M28 146H82V216M82 146L96 134", "none", 2.2) + R(34, 164, 42, 24, "#f6ead2", 1.6) + T(55, 176, "YERBA", 11), 118, 170),
    ("cono", "el bonete: un cono", "tiene 1 base redonda y 1 punta", P("M150 208L180 132L210 208Q180 224 150 208Z", "#e06fa0", 2.4) + E(174, 180, 4, 4, YE, 1) + E(188, 196, 4, 4, CEL, 1) + E(166, 202, 4, 4, YE, 1), 226, 160),
    ("piramide", "el velador: una pirámide", "tiene 1 base y triángulos que se juntan en una punta", P("M258 206L296 134L336 196L304 215Z", "#c9b1ea", 2.4) + L(296, 134, 304, 215, K, 2.2), 330, 150)])
# ---- truco: points in groups of five (four sides and the diagonal)
def fos(x, y, n):
    S = [(x, y, x, y + 44), (x + 4, y - 4, x + 44, y - 4), (x + 48, y, x + 48, y + 44), (x + 4, y + 48, x + 44, y + 48), (x + 5, y + 43, x + 43, y + 1)][:n]
    return "".join(L(a, b, c, d, "#d9a65a", 5) + E(a, b, 4, 4, RD, 1) for a, b, c, d in S)
PIC["ar_truco"] = ("Un tanteador de truco con fósforos", R(0, 0, 360, 240, "#2f7d57", 0) + L(180, 14, 180, 226, "#fff", 3) + T(90, 22, "Nosotros", 15, "#fff") + T(270, 22, "Ellos", 15, "#fff"), [
    ("cinco", "un grupo completo: 5 puntos", "son 4 fósforos en cuadrado y 1 cruzado", fos(66, 48, 5), 90, 72),
    ("dos", "el grupo que recién empieza: 2 puntos", "solo tiene 2 fósforos", fos(66, 132, 2), 90, 160),
    ("cuatro", "el grupo al que le falta la diagonal: 4 puntos", "el cuadrado está cerrado, pero nadie lo cruzó", fos(246, 48, 4), 270, 72)])
SHORT = {"ar_patio": {"arriba": "arriba", "entre": "entre", "encima": "encima", "debajo": "debajo", "adelante": "adelante"},
         "ar_barrio": {"plaza": "plaza", "escuela": "escuela", "panaderia": "panadería", "esquina": "esquina", "cuadra": "cuadra"},
         "ar_guarda": {"rombo": "rombo", "cuadrado": "cuadrado", "hexagono": "hexágono", "triangulo": "triángulo", "rectangulo": "rectángulo", "circulo": "círculo"},
         "ar_almacen": {"esfera": "esfera", "cilindro": "cilindro", "cubo": "cubo", "prisma": "prisma", "cono": "cono", "piramide": "pirámide"},
         "ar_truco": {"cinco": "5 puntos", "dos": "2 puntos", "cuatro": "4 puntos"}}
