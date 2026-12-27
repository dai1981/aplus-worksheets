# -*- coding: utf-8 -*-
"""México, Cultura Digital (MCCEMS). Dibujos propios: el Metro de la Ciudad de México como grafo, un aviso de privacidad, la alerta sísmica como sistema distribuido,
una red comunitaria de telefonía, un reporte de baches con datos abiertos, un letrero de fraude por mensaje. Dibujos comunes con palabras mexicanas (W, O). Claves mxd-..."""
import copy, re
import pics_cs_es as ES
from pics_sci import P, E, R, T, HIT, K
from pics_cs_fr import box, ar, dot
W = [(r"\bordenador\b", "computadora"), (r"\bel computadora\b", "la computadora"), (r"\bmóvil\b", "celular"), (r"\berrata\b", "error de dedo"), (r"\btrozos\b", "pedazos"), (r"\btrozo\b", "pedazo"), (r"\baltavoz\b", "bocina"),
     (r"\binstituto\b", "plantel"), (r"\bhonrada\b", "honesta"), (r"\bNotas\b", "Calificaciones"), (r"\bdeprisa\b", "rápido"), (r"\bun computadora\b", "una computadora"), (r"\bEl bulo\b", "La noticia falsa"), (r"\bel bulo\b", "la noticia falsa"),
     (r"\bhabitación\b", "recámara"), (r"\benseña\b", "muestra"), (r"\bsuma de comprobación\b", "suma de verificación"), (r"\bclave ajena\b", "clave foránea"), (r"\ben curso\b", "en proceso"), (r"\breconocimiento\b", "atribución"), (r"«", "“"), (r"»", "”"),
     (r"36,72 N  4,42 O", "20.4 N  97.4 O"), (r"2,4 MB", "2.4 MB"), (r"p \+ 0,2 · p", "p + 0.2 × p"), (r"cuando no hay computadora", "sin computadora"), (r"\bcable submarino\b", "cable submarino"), (r"\bfactura\b", "factura"), (r"\bla web\b", "la página"), (r"Pulsa aquí", "Da clic aquí"), (r"\bbolis\b", "plumas"), (r">cola<", ">lápiz<"), (r"\bvídeo\b", "video"), (r"\bEn curso\b", "En proceso"), (r"Reserva de pista", "Reserva de cancha"), (r"nombre@centro\.es", "ana@prepa.test"), (r"\bNada\b", "Aura"), (r"\bPlatero\b", "Balún"), (r"\bIrene\b", "Itzel"), (r"\bNR\b", "XM"), (r"gráfico", "gráfica"), (r"\bhonrado\b", "honesto")]
def w(s):
    for a, b in W: s = re.sub(a, b, s)
    return s
O = {"redinstituto_es": "La red de un plantel", "archivo_es": "Las propiedades de un archivo", "modelo_es": "El ciclo de una simulación", "huerto_es": "Un invernadero con sensores", "formulario_es": "Un formulario bien pensado", "noticia_es": "Una publicación que hay que revisar"}
PIC, CV = {}, {}
for k, v in ES.PIC.items():
    PIC["mxd-" + k[:-3]] = (O.get(k) or w(v[0]), w(v[1]), [(q[0], w(q[1]), w(q[2]), w(q[3])) + tuple(q[4:]) for q in v[2]]) + tuple(v[3:])
def mv(k, n, x=None, y=None, name=None):
    t = PIC[k]; q = []
    for z in t[2]:
        if z[1] == n: z = (z[0], name or z[1], z[2], z[3], x or z[4], y or z[5]) + tuple(z[6:])
        q.append(z)
    assert any(z[1] == (name or n) for z in q), (k, n); PIC[k] = (t[0], t[1], q) + tuple(t[3:])
mv("mxd-phishing", "saludo general", 238); mv("mxd-phishing", "enlace falso", 270); mv("mxd-phishing", "petición de la clave", 290, name="pide la clave"); mv("mxd-phishing", "adjunto disfrazado", 250)
mv("mxd-paquete", "dirección de origen", name="origen"); mv("mxd-paquete", "dirección de destino", name="destino"); mv("mxd-paquete", "suma de verificación", name="verificación")
mv("mxd-viaje", "celular", 26, 140); mv("mxd-viaje", "servidor DNS", 262); mv("mxd-noticia", "“comparte ya”", 180, 200)
del PIC["mxd-metro"]
for k, c in ES.CV.items():
    c = copy.deepcopy(c); c["x"] = w(c["x"]); c["y"] = w(c["y"]); c["h"] = w(c["h"])
    c["c"] = [[w(z[0]), z[1], z[2], w(z[3])] for z in c["c"]]
    CV["mxd-" + k[:-3]] = c
def ln(d, c, s=7): return P(d, "none", s, c)
A, Y, V, G = "#2f6fb5", "#e7a52b", "#4f9a6d", "#6b7a84"
PIC["mxd-metro"] = ("Transbordos del centro del Metro de la CDMX: un grafo", "", [
 ("dg", "Línea 8", "es una arista: une Bellas Artes con Salto del Agua", ln("M212,76L152,160", V), 160, 104),
 ("e1", "Línea 2", "es una arista: une Hidalgo con Bellas Artes", ln("M78,60H202", A), 138, 40),
 ("ve", "vértice", "es una estación: aquí, Bellas Artes", dot(222, 60, "BA", "#fff", 20, 15), 292, 60),
 ("pe", "peso", "además indica los minutos del recorrido", ln("M222,80V158", A) + T(240, 120, "6", 17), 280, 120),
 ("e2", "camino", "va de Balderas a Pino Suárez y pasa por Salto del Agua", ln("M78,178H118", "#d6418a") + ln("M162,178H200", "#d6418a") + dot(140, 178, "SA", "#fff", 19, 14), 140, 214),
 ("tr", "transbordo", "aquí cambias entre las líneas 1 y 2", dot(222, 178, "PS", "#ffe07a", 20, 15), 288, 178),
 ("ci", "ciclo", "sale de Hidalgo y regresa sin repetir tramo", ln("M58,80V158", "#8a9a2b") + dot(58, 60, "H", "#fff", 20, 15) + dot(58, 178, "B", "#fff", 20, 15) + P("M92,96q30,-12 50,6q6,18 -10,30q-26,10 -44,-6", "none", 3, "#c0392b") + ar(96, 134, 86, 122, "#c0392b", 3) + HIT(114, 114, 28, 22), 116, 116)])
def rl(y, n, x=36, a=288): return "".join(R(x, y + 9 * i, a - (60 if i == n - 1 else 0), 3.4, "#b9c2c8", 0, 1) for i in range(n))
PIC["mxd-aviso"] = ("Un aviso de privacidad por dentro", R(20, 4, 320, 232, "#fbfcfd", 2, 8), [
 ("re", "responsable", "dice qué empresa guarda tus datos y dónde está", R(30, 10, 300, 32, "#ffe07a", 1.4, 4) + T(180, 27, "Tienda Colibrí, S. A. de C. V.", 14), 180, 54),
 ("da", "datos que recaba", "enumera lo que te piden: nombre, correo, ubicación", R(30, 64, 144, 46, "#bfe6cb", 1.4, 4) + T(102, 80, "nombre, correo,", 13) + T(102, 97, "ubicación", 13), 102, 122),
 ("fi", "finalidades", "explican para qué los quieren", R(186, 64, 144, 46, "#d9e8f7", 1.4, 4) + T(258, 80, "enviar tu pedido", 13) + T(258, 97, "y publicidad", 13), 258, 122),
 ("ar", "derechos ARCO", "indica cómo acceder, rectificar, cancelar u oponerte", R(30, 134, 144, 38, "#d9b8ec", 1.4, 4) + T(102, 154, "arco@colibri.example", 12), 102, 184),
 ("tr", "transferencias", "avisa a quién más le pasarán tus datos", R(186, 134, 144, 38, "#ffb27a", 1.4, 4) + T(258, 154, "a la paquetería", 13), 258, 184),
 ("no", "opción de negarte", "te deja decir que no a lo que no es necesario", R(60, 200, 20, 20, "#fff", 2.4, 3) + T(204, 211, "No quiero recibir publicidad", 14), 180, 229)])
PIC["mxd-alerta"] = ("La alerta sísmica, un sistema distribuido", R(0, 0, 360, 240, "#dcebf4", 0) + P("M0,150H96L120,240H0Z", "#6fb0d2", 0) + P("M96,150H360V240H120Z", "#d9b27a", 0), [
 ("si", "sismo en la costa", "libera ondas que viajan a unos 4 km por segundo", E(112, 208, 9, 9, "#c0392b", 2) + "".join(E(112, 208, r, r, "none", 2.4, "#c0392b") for r in (17, 25)), 176, 222),
 ("se", "sensor sísmico", "es uno de decenas: si uno falla, los demás siguen", P("M112,150V122H132V150Z", "#f4f6f7", 2.4) + P("M122,122V106", "none", 2.6) + E(122, 102, 4, 4, "#e7a52b", 1.6), 78, 112),
 ("ra", "enlace de radio", "va casi a la velocidad de la luz y le gana al sismo", P("M134,92Q190,30 246,70", "none", 3, A) + ar(238, 62, 250, 74, A, 3), 190, 30),
 ("ce", "centro de control", "junta las señales y decide si se activa la alerta", R(222, 86, 66, 64, "#fff", 2.4, 3) + R(230, 94, 50, 26, "#2b3036", 1.6, 2) + P("M233,108h10l4,-9l6,17l5,-8h18", "none", 2, "#7fe0a0"), 252, 166),
 ("bo", "bocinas", "avisan a la gente segundos antes de que llegue la onda", P("M322,150V84", "none", 4, G) + P("M322,72l-16,6v14l16,6Z", "#ffb27a", 2.2) + P("M334,74q8,10 0,22M342,68q13,16 0,34", "none", 2.6, "#c0392b"), 318, 52)])
PIC["mxd-comunitaria"] = ("Una red de telefonía comunitaria en la sierra", R(0, 0, 360, 240, "#dcebf4", 0) + P("M0,150L70,86L130,140L210,64L290,130L360,96V240H0Z", "#8fbf86", 2), [
 ("to", "torre", "la levantó la comunidad en asamblea", P("M196,150L210,52L224,150M201,118H219M204,92H216M198,140H222", "none", 3, "#38424a"), 164, 104),
 ("an", "antena", "manda y recibe las señales de radio", R(203, 34, 14, 22, "#ffe07a", 2, 2) + P("M190,34q-8,11 0,22M230,34q8,11 0,22", "none", 2.6, A), 210, 18),
 ("en", "enlace a internet", "une a la comunidad con el resto del mundo", E(316, 40, 26, 15, "#fff", 2) + P("M224,44Q258,28 290,38", "none", 2.8, "#c0392b"), 298, 68),
 ("se", "servidor local", "conecta las llamadas del pueblo aunque se caiga internet", R(146, 166, 44, 50, "#4a5560", 2.2, 3) + "".join(R(152, 173 + 14 * i, 32, 8, "#9fb0ba", 1, 1) + E(158, 177 + 14 * i, 2, 2, "#7fe0a0", 0) for i in range(3)), 168, 230),
 ("ce", "celular", "es un aparato común, sin nada especial", R(52, 168, 24, 42, "#2b3036", 2.2, 4) + R(55, 173, 18, 29, "#a9d5f0", 1, 1), 64, 226),
 ("ca", "casas", "pagan una cuota mucho menor que la comercial", "".join(P("M%s,%sv-24h30v24Z" % (x, y), "#f6e3b4", 2) + P("M%s,%sl20,-16l20,16Z" % (x - 5, y - 24), "#c0573f", 2) for x, y in ((250, 206), (304, 214))), 288, 230)])
PIC["mxd-fraude"] = ("Un mensaje para robarte", R(88, 2, 184, 236, "#2b3036", 2.4, 16) + R(96, 14, 168, 212, "#eef3f6", 1, 6), [
 ("nu", "desconocido", "un banco no escribe desde un celular cualquiera", R(100, 18, 160, 24, "#ffb27a", 1.2, 4) + T(180, 31, "+52 55 0000 0000", 13), 322, 32),
 ("pr", "susto", "busca que actúes con emoción y no con calma", R(102, 50, 150, 36, "#fff", 1.2, 6) + T(177, 62, "Se hizo un cargo de", 12) + T(177, 77, "$8,900 a tu cuenta", 12), 44, 68),
 ("en", "enlace corto", "esconde a qué dirección te lleva", R(102, 92, 150, 24, "#d9e8f7", 1.2, 6) + T(177, 105, "banco-seguro.example/x7", 11.5, ), 322, 106),
 ("ti", "prisa", "quiere que no preguntes a nadie", R(102, 122, 150, 24, "#ffe07a", 1.2, 6) + T(177, 135, "Tienes 10 minutos", 12), 44, 136),
 ("co", "código", "si lo compartes, le das la llave de tu cuenta", R(102, 152, 150, 38, "#f6c1bb", 1.2, 6) + T(177, 165, "Dinos el código de", 12) + T(177, 180, "6 dígitos", 12), 324, 172),
 ("bl", "bloquear", "es lo primero que conviene tocar", R(118, 196, 124, 24, "#c0392b", 1.6, 12) + T(180, 209, "Bloquear", 13), 44, 210)])
PIC["mxd-baches"] = ("Datos abiertos de una colonia", R(10, 10, 236, 220, "#eef2f4", 2, 6) + "".join(P(d, "none", 12, "#fff") for d in ("M10,76H246", "M10,158H246", "M84,10V230", "M172,10V230")), [
 ("ba", "punto en el mapa", "es un reporte: un bache con su ubicación", "".join(E(x, y, 6, 6, "#c0392b", 1.6) for x, y in ((40, 76), (84, 40), (232, 158))), 44, 98),
 ("zo", "zona con muchos reportes", "dice dónde conviene empezar", E(172, 118, 34, 52, "rgba(231,165,43,.35)", 2.4, Y) + "".join(E(x, y, 6, 6, "#c0392b", 1.6) for x, y in ((172, 84), (160, 104), (184, 118), (170, 138), (176, 156))), 172, 184),
 ("fi", "filtro", "muestra solo los datos que te interesan", R(256, 20, 96, 34, "#ffe07a", 2, 5) + T(304, 38, "2026", 15), 304, 66),
 ("le", "simbología", "explica qué significa cada marca", R(256, 82, 96, 34, "#fff", 2, 5) + E(272, 99, 6, 6, "#c0392b", 1.6) + T(312, 100, "bache", 14), 304, 128),
 ("de", "botón de descarga", "te da la tabla para analizarla tú", R(256, 146, 96, 38, "#bfe6cb", 2, 5) + T(304, 166, "CSV", 16), 304, 198)])
mv("mxd-phishing", "prisa inventada", name="prisa")
mv("mxd-hoja", "letra de la columna", 306, 104, "columna"); mv("mxd-hoja", "número de la fila", 26, 232, "fila"); mv("mxd-hoja", "celda de texto", 26, 78, "texto")
for _a, _b, _x in (("texto de ejemplo", "ejemplo", 324), ("mensaje de error", "error", 40), ("botón secundario", "secundario", 34), ("botón principal", "principal", 326), ("indicador de progreso", "progreso", 324)): mv("mxd-formulario", _a, _x, name=_b)
mv("mxd-huerto", "programa en la nube", 200, name="programa")
for _k, _t in list(PIC.items()):  # labels stay inside the drawing
    PIC[_k] = (_t[0], _t[1], [tuple(z[:4]) + (max(len(z[1]) * 3.7 + 3, min(357 - len(z[1]) * 3.7, z[4])),) + tuple(z[5:]) if z[1] else z for z in _t[2]]) + tuple(_t[3:])
