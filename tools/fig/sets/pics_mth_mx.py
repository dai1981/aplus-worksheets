# -*- coding: utf-8 -*-
"""Pictures for maths in Mexico (units without a number figure): papel picado, a tianguis stall as solids, the town square, September, Maya numbers,
lines of the circle, the four notable lines of a triangle, the ellipse, a feasible region, a triangle with its letters."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, PK = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#e0559a"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def paper(x, y, c): return P("M%d %dh104v78l-9 10-8.3-10-8.7 10-8.7-10-8.6 10-8.7-10-8.7 10-8.6-10-8.7 10-8.7-10-8.6 10-8.7-10Z" % (x, y), c, 2.2)
PIC["mx_papel"] = ("Papel picado en la calle", R(0, 0, 360, 240, "#dff0fa", 0) + P("M0 14Q180 26 360 14M0 126Q180 138 360 126", "none", 2.4) + paper(10, 18, PK) + paper(128, 20, YE) + paper(246, 18, "#8fd0a6") + paper(10, 130, "#9cc9e8") + paper(128, 132, "#f0a45c") + paper(246, 130, "#c9b1ea"), [
    ("triangulo", "el triángulo", "tiene 3 lados y 3 vértices", P("M62 32L92 84H32Z", "#fff", 2.4), 62, 70),
    ("cuadrado", "el cuadrado", "sus 4 lados miden lo mismo y sus esquinas son rectas", R(156, 36, 48, 48, "#fff", 2.4), 180, 60),
    ("circulo", "el círculo", "su borde es curvo: no tiene lados ni vértices", E(298, 58, 27, 27, "#fff", 2.4), 298, 58),
    ("rectangulo", "el rectángulo", "tiene 2 lados largos y 2 cortos, con esquinas rectas", R(24, 154, 76, 36, "#fff", 2.4), 62, 172),
    ("hexagono", "el hexágono", "tiene 6 lados y 6 vértices", P("M152 172L166 148H194L208 172L194 196H166Z", "#fff", 2.4), 180, 172),
    ("rombo", "el rombo", "tiene 4 lados iguales, pero sus esquinas no son rectas", P("M298 142L320 172L298 202L276 172Z", "#fff", 2.4), 298, 172)])
PIC["mx_tianguis"] = ("Un puesto del tianguis", R(0, 0, 360, 240, "#fdf6e8", 0) + "".join(P("M%d 0h30v18q-15 12-30 0Z" % x, PK if i % 2 else "#fff", 1.6) for i, x in enumerate(range(0, 360, 30))) + R(8, 118, 344, 9, "#8a5a32", 2) + R(8, 222, 344, 9, "#8a5a32", 2), [
    ("esfera", "la toronja: una esfera", "rueda para cualquier lado y no tiene ninguna cara plana", E(62, 87, 30, 30, "#f3b04a", 2.4) + P("M58 56q6-8 12-4", "none", 2.4), 62, 87),
    ("cilindro", "la lata de chiles: un cilindro", "tiene 2 bases redondas y una superficie curva", P("M150 60V106Q180 122 210 106V60Z", GR, 2.4) + E(180, 60, 30, 10, "#e8ecee", 2.4) + P("M170 94q8-16 20-8q-6 10-20 8Z", RD, 1.6), 180, 84),
    ("cono", "el piloncillo: un cono", "tiene 1 base redonda y 1 punta", P("M266 108Q296 126 326 108L302 48H290Z", "#a8642e", 2.4), 296, 92),
    ("prisma", "la caja de mazapanes: un prisma", "tiene 6 caras rectangulares; las opuestas son iguales", P("M20 164L36 148H108V206L92 222H20Z", "#f6d25e", 2.4) + P("M20 164H92V222M92 164L108 148", "none", 2.2), 56, 193),
    ("cubo", "el cubo de jabón", "sus 6 caras son cuadrados iguales", P("M146 172L160 158H208V206L194 220H146Z", "#9fd0ee", 2.4) + P("M146 172H194V220M194 172L208 158", "none", 2.2), 170, 196),
    ("piramide", "la vela: una pirámide", "su base es un cuadrado y sus otras caras son triángulos que llegan a la misma punta", P("M250 206L298 146L340 200L296 220Z", "#e58fb8", 2.4) + P("M298 146L296 220", "none", 2.2), 280, 194)])
def kid(x, y, c): return E(x, y, 9, 9, "#c98f62", 2) + P("M%d %dh16l4 24h-24Z" % (x - 8, y + 9), c, 2) + L(x - 4, y + 33, x - 4, y + 44, K, 3) + L(x + 4, y + 33, x + 4, y + 44, K, 3)
PIC["mx_zocalo"] = ("En el zócalo", R(0, 0, 360, 146, "#d9ecf7", 0) + R(0, 146, 360, 94, "#e4d3b4", 0) + P("M116 64L180 26L244 64Z", RD, 2.4) + "".join(R(x, 64, 7, 66, "#f3e6cc", 1.8) for x in (126, 158, 195, 227)) + R(112, 130, 136, 26, "#d8c39a", 2.4) + R(268, 176, 76, 8, "#8a5a32", 2) + L(278, 184, 278, 204, K, 4) + L(334, 184, 334, 204, K, 4) + R(40, 96, 10, 62, "#8a5a32", 2) + E(45, 78, 36, 30, GR, 2.4), [
    ("arriba", "la paloma arriba del kiosco", "está hasta arriba, en la punta del techo", E(180, 16, 12, 7, "#f4f4f0", 2) + E(190, 10, 5, 5, "#f4f4f0", 2) + P("M194 10l7 2l-7 2Z", OR, 1.2), 206, 24),
    ("dentro", "el músico dentro del kiosco", "el techo queda sobre él y tiene columnas a los dos lados", E(180, 86, 9, 9, "#c98f62", 2) + P("M172 95h16l4 34h-24Z", BLU, 2) + P("M170 112L198 100", "none", 5, "#a8642e"), 180, 110),
    ("lado", "la niña junto al árbol", "está al lado del árbol, a la derecha", kid(76, 124, PK), 76, 180),
    ("abajo", "el perro debajo de la banca", "la banca queda por encima de él", E(304, 200, 16, 8, "#c99a62", 2) + E(322, 194, 7, 7, "#c99a62", 2) + P("M317 188l-3 8M327 188l3 8", "none", 3), 304, 220),
    ("encima", "la pelota encima de la banca", "toca la banca por arriba", E(306, 164, 12, 12, "#fff", 2.4) + P("M294 164Q306 156 318 164M306 152V176", "none", 1.8), 306, 142)])
_c = lambda d: (24 + ((d + 1) % 7) * 46, 74 + ((d + 1) // 7) * 32)          # 1 September on a Tuesday (2026)
_num = "".join(T(_c(d)[0] + 17, _c(d)[1] + 8, str(d), 14) for d in range(1, 31))
PIC["mx_calendario"] = ("Septiembre de 2026", W0 + R(8, 6, 344, 228, "#fffdf6", 2.4, 8) + "".join(T(41 + i * 46, 52, d, 13, "#8a4500") for i, d in enumerate("D L M M J V S".split())) + _num, [
    ("mes", "el nombre del mes", "dice en qué mes estamos: septiembre tiene 30 días", R(9.5, 7.5, 341, 30, GR, 0, 6) + T(180, 23, "SEPTIEMBRE", 16, "#fff"), 180, 23),
    ("domingos", "la columna de los domingos", "de un número al de abajo pasan 7 días", R(20, 66, 42, 160, "#f0a090' fill-opacity='.55", 1.6, 6), 41, 146),
    ("semana", "una semana completa", "es una fila: va de domingo a sábado", R(66, 131, 276, 29, "#8fc0ea' fill-opacity='.55", 1.6, 6), 296, 146),
    ("dieciseis", "el 16 de septiembre", "es miércoles: el Día de la Independencia", R(159, 132, 40, 27, YE + "' fill-opacity='.6", 2, 6), 179, 146),
    ("ultimo", "el último día del mes", "es el 30; al día siguiente es 1 de octubre", R(159, 196, 40, 27, "#8fd0a6' fill-opacity='.55", 2, 6), 179, 210)])
_dot = lambda x, y: E(x, y, 6, 6, K, 0)
_bar = lambda x, y, w=54: R(x - w / 2, y - 5, w, 10, K, 0, 4)
_shell = P("M-26 0Q-22-16 0-16Q22-16 26 0Q22 14 0 14Q-22 14-26 0Z", "#f3e6cc", 2.4) + P("M-14 -10Q-6 0-14 9M0-14V12M14-10Q6 0 14 9", "none", 1.8)
PIC["mx_maya"] = ("La numeración maya", R(0, 0, 360, 240, "#efe4cc", 0) + R(14, 12, 150, 216, "#fdf8ec", 2.4, 8) + R(196, 12, 150, 216, "#fdf8ec", 2.4, 8) + L(196, 84, 346, 84, "#b8a888", 2, "6 5") + L(196, 156, 346, 156, "#b8a888", 2, "6 5"), [
    ("punto", "un punto", "vale 1 en el primer nivel; se juntan como máximo 4", _dot(66, 44) + _dot(89, 44) + _dot(112, 44) + T(140, 44, "3", 16, "#8a4500"), 89, 44),
    ("raya", "una raya", "vale 5; en un nivel caben como máximo 3", _bar(89, 100) + _bar(89, 118) + T(140, 109, "10", 16, "#8a4500"), 89, 109),
    ("caracol", "el caracol", "vale 0: guarda el lugar de un nivel vacío", "<g transform='translate(89 186)'>%s</g>" % _shell + T(140, 186, "0", 16, "#8a4500"), 89, 186),
    ("primero", "el primer nivel", "está hasta abajo y cuenta de 1 en 1", _dot(246, 184) + _dot(268, 184) + _bar(257, 202) + T(318, 194, "7 × 1", 14, "#8a4500"), 257, 194),
    ("segundo", "el segundo nivel", "cada unidad de aquí vale 20", _dot(238, 120) + _dot(257, 120) + _dot(276, 120) + T(318, 120, "3 × 20", 14, "#8a4500"), 257, 120),
    ("tercero", "el tercer nivel", "cada unidad de aquí vale 400", _dot(257, 48) + T(318, 48, "1 × 400", 14, "#8a4500"), 257, 48)])
PIC["mx_circulo"] = ("Rectas y segmentos en la circunferencia", W0 + E(170, 124, 82, 82, "#eef5fb", 3), [
    ("centro", "el centro", "ahí se apoya la punta del compás", E(170, 124, 7, 7, RD, 0), 170, 144),
    ("radio", "un radio", "va del centro a la circunferencia", L(170, 124, 112, 182, BLU, 5), 130, 150),
    ("diametro", "un diámetro", "es la cuerda que pasa por el centro: mide 2 radios", L(88, 124, 252, 124, OR, 5), 222, 110),
    ("cuerda", "una cuerda", "une dos puntos de la circunferencia sin pasar por el centro", L(134, 197.7, 206, 197.7, PU, 5), 170, 184),
    ("tangente", "una recta tangente", "toca la circunferencia en un solo punto", L(252, 14, 252, 234, GR, 5), 268, 60),
    ("secante", "una recta secante", "corta la circunferencia en dos puntos y sigue de largo", L(24, 98, 244, 27, PK, 5), 62, 70),
    ("exterior", "una recta exterior", "no toca la circunferencia", L(318, 14, 340, 234, "#6b7680", 5), 312, 130)])
def tri(x, y): return P("M%d %dL%d %dL%d %dZ" % (x, y + 92, x + 140, y + 92, x + 42, y + 8), "#f3f7fb", 2.4)
PIC["mx_notables"] = ("Las cuatro rectas notables", W0 + L(180, 6, 180, 234, "#c9c2b4", 1.6) + L(8, 120, 352, 120, "#c9c2b4", 1.6) + tri(18, 8) + tri(202, 8) + tri(18, 128) + tri(202, 128), [
    ("altura", "la altura", "sale de un vértice y llega perpendicular al lado opuesto", L(60, 16, 60, 100, RD, 5) + R(60, 88, 12, 12, "none", 1.8), 72, 66),
    ("mediana", "la mediana", "une un vértice con el punto medio del lado opuesto", L(244, 16, 272, 100, BLU, 5) + P("M234 94v12M310 94v12", "none", 2), 258, 66),
    ("mediatriz", "la mediatriz", "es perpendicular a un lado y pasa por su punto medio, aunque no toque un vértice", L(88, 134, 88, 234, OR, 5) + R(88, 208, 12, 12, "none", 1.8) + P("M50 214v12M126 214v12", "none", 2), 100, 170),
    ("bisectriz", "la bisectriz", "parte un ángulo en dos ángulos iguales", L(202, 220, 296, 172, GR, 5) + P("M228 220A26 26 0 0 0 214 196", "none", 2), 252, 200)])
PIC["mx_elipse"] = ("La elipse por dentro", W0 + E(180, 120, 140, 84, "#eef5fb", 3), [
    ("centro", "el centro", "es el punto medio entre los dos focos", E(180, 120, 6, 6, K, 0), 180, 140),
    ("mayor", "el semieje mayor, a", "va del centro al vértice más lejano", L(180, 120, 320, 120, OR, 5), 258, 106),
    ("menor", "el semieje menor, b", "va del centro al punto más cercano de la curva", L(180, 120, 180, 36, BLU, 5), 194, 74),
    ("foco", "un foco", "está a la distancia c del centro, sobre el eje mayor", E(68, 120, 8, 8, RD, 2), 68, 142),
    ("vertice", "un vértice", "es un extremo del eje mayor", E(320, 120, 8, 8, YE, 2), 338, 120),
    ("suma", "un punto de la curva", "sus distancias a los dos focos siempre suman 2a", L(68, 120, 110, 192.8, "#8d97a1", 2, "5 5") + L(292, 120, 110, 192.8, "#8d97a1", 2, "5 5") + E(110, 192.8, 7, 7, GR, 2), 110, 212)])
PIC["mx_region"] = ("La región factible", W0 + P("M44 212V18M44 212H344", "none", 2.6) + L(44, 52, 284, 212, "#8d97a1", 3) + L(44, 122, 330, 212, "#8d97a1", 3) + T(338, 228, "x", 14) + T(32, 24, "y", 14), [
    ("region", "la región factible", "aquí se cumplen todas las restricciones a la vez", P("M44 212V122L225 172.7L284 212Z", "#fbe3b5", 2), 116, 180),
    ("vertice", "un vértice de la región", "ahí se cruzan dos fronteras; en puntos así se prueba la función objetivo", E(225, 172.7, 8, 8, RD, 2), 242, 158),
    ("frontera", "una recta frontera", "aparece al cambiar la desigualdad por un signo igual", L(44, 52, 284, 212, BLU, 4), 100, 74),
    ("fuera", "un punto que no cumple", "rompe al menos una restricción", E(276, 80, 7, 7, PU, 2), 276, 60)])
PIC["mx_triangulo"] = ("Un terreno triangular", R(0, 0, 360, 240, "#eef4e4", 0) + P("M42 196L318 196L206 44Z", "#dfe9c9", 3) + T(26, 206, "A", 18) + T(334, 206, "B", 18) + T(206, 28, "C", 18), [
    ("a", "el lado a", "queda enfrente del ángulo A", L(318, 196, 206, 44, RD, 6), 282, 112),
    ("b", "el lado b", "queda enfrente del ángulo B", L(42, 196, 206, 44, BLU, 6), 106, 112),
    ("c", "el lado c", "queda enfrente del ángulo C", L(42, 196, 318, 196, GR, 6), 180, 216),
    ("angulo", "el ángulo A", "lo forman los lados b y c", P("M42 196L88 196A46 46 0 0 0 73.3 162.2Z", YE, 2.4), 98, 180),
    ("altura", "la altura sobre c", "parte el terreno en dos triángulos rectángulos", L(206, 44, 206, 196, OR, 4, "8 6") + R(206, 182, 14, 14, "none", 2), 190, 140)])

SHORT = {"mx_papel": {k: k for k in "cuadrado rombo".split()} | {"triangulo": "triángulo", "circulo": "círculo", "rectangulo": "rectángulo", "hexagono": "hexágono"},
         "mx_tianguis": {"esfera": "esfera", "cilindro": "cilindro", "cono": "cono", "prisma": "prisma", "cubo": "cubo", "piramide": "pirámide"},
         "mx_zocalo": {"arriba": "arriba", "dentro": "dentro", "lado": "al lado", "abajo": "debajo", "encima": "encima"},
         "mx_calendario": {"mes": "mes", "domingos": "domingos", "semana": "una semana", "dieciseis": "16", "ultimo": "último día"},
         "mx_maya": {"punto": "punto", "raya": "raya", "caracol": "caracol", "primero": "nivel 1", "segundo": "nivel 2", "tercero": "nivel 3"},
         "mx_circulo": {"centro": "centro", "radio": "radio", "diametro": "diámetro", "cuerda": "cuerda", "tangente": "tangente", "secante": "secante", "exterior": "exterior"},
         "mx_notables": {"altura": "altura", "mediana": "mediana", "mediatriz": "mediatriz", "bisectriz": "bisectriz"},
         "mx_elipse": {"centro": "centro", "mayor": "a", "menor": "b", "foco": "foco", "vertice": "vértice", "suma": "punto"},
         "mx_region": {"region": "región factible", "vertice": "vértice", "frontera": "frontera", "fuera": "no cumple"},
         "mx_triangulo": {"a": "a", "b": "b", "c": "c", "angulo": "ángulo A", "altura": "altura"}}
