# -*- coding: utf-8 -*-
"""Argentina, Educación Digital (NAP EDPR). Dibujos propios: las combinaciones del subte de Buenos Aires como grafo, el viaje de un dato por la fibra federal y Las Toninas,
el lector SUBE como entrada-proceso-salida, una alerta de crecida como sistema distribuido, el robo de una cuenta de mensajería, un pedido de hábeas data. Dibujos comunes con palabras argentinas (W, O). Claves ard-..."""
import copy, re
import pics_cs_es as ES
from pics_sci import P, E, R, T, HIT, K
from pics_cs_fr import box, ar, dot
W = [(r"\bordenador\b", "computadora"), (r"\bel computadora\b", "la computadora"), (r"\bun computadora\b", "una computadora"), (r"cuando no hay computadora", "sin computadora"), (r"\bmóvil\b", "celular"), (r"\berrata\b", "error de tipeo"), (r"\btrozos\b", "pedazos"), (r"\btrozo\b", "pedazo"), (r"\baltavoz\b", "parlante"),
     (r"\binstituto\b", "escuela"), (r"\bhonrada\b", "honesta"), (r"\bdeprisa\b", "rápido"), (r"\bEl bulo\b", "La noticia falsa"), (r"\bel bulo\b", "la noticia falsa"), (r"\bhabitación\b", "pieza"), (r"\benseña\b", "muestra"), (r"\bsuma de comprobación\b", "suma de verificación"), (r"\bclave ajena\b", "clave foránea"),
     (r"\breconocimiento\b", "atribución"), (r"36,72 N  4,42 O", "34,60 S  58,38 O"), (r"usa 01–12", "usá 01–12"), (r"«comparte ya»", "«compartilo ya»"), (r"Comparte antes", "Compartilo antes"), (r"Pulsa aquí", "Hacé clic acá"), (r"Envíanos", "Mandanos"), (r"¡Hazlo YA", "¡Hacelo YA"), (r"\bbolis\b", "biromes"), (r">cola<", ">goma<"), (r"\bvídeo\b", "video"), (r"Reserva de pista", "Reserva de cancha"), (r"nombre@centro\.es", "ana@escuela.test"),
     (r"\bNada\b", "Ñandú"), (r"\bPlatero\b", "Lluvia"), (r"\bIrene\b", "Malena"), (r"\bSamir\b", "Ciro"), (r"\bNR\b", "MB"), (r"entra en el perfil", "entrá al perfil"), (r"míralo antes", "miralo antes"), (r"Lleva la bola", "Llevá la bola"), (r"Lee el eje", "Leé el eje"), (r"te duermes", "te dormís"), (r"Compara la", "Compará la"), (r"Busca primero", "Buscá primero"), (r"\bRojo\b", "Rojo")]
def w(s):
    for a, b in W: s = re.sub(a, b, s)
    return s
O = {"redinstituto_es": "La red de una escuela", "archivo_es": "Las propiedades de un archivo", "modelo_es": "El ciclo de una simulación", "huerto_es": "Un viñedo con sensores", "formulario_es": "Un formulario bien pensado", "noticia_es": "Una publicación para revisar", "phishing_es": "Un correo tramposo"}
PIC, CV = {}, {}
for k, v in ES.PIC.items():
    PIC["ard-" + k[:-3]] = (O.get(k) or w(v[0]), w(v[1]), [(q[0], w(q[1]), w(q[2]), w(q[3])) + tuple(q[4:]) for q in v[2]]) + tuple(v[3:])
def mv(k, n, x=None, y=None, name=None):
    t = PIC[k]; q = []
    for z in t[2]:
        if z[1] == n: z = (z[0], name or z[1], z[2], z[3], x or z[4], y or z[5]) + tuple(z[6:])
        q.append(z)
    assert any(z[1] == (name or n) for z in q), (k, n); PIC[k] = (t[0], t[1], q) + tuple(t[3:])
mv("ard-phishing", "saludo general", 238); mv("ard-phishing", "enlace falso", 270); mv("ard-phishing", "petición de la clave", 290, name="pide la clave"); mv("ard-phishing", "adjunto disfrazado", 250); mv("ard-phishing", "prisa inventada", name="apuro")
mv("ard-paquete", "dirección de origen", name="origen"); mv("ard-paquete", "dirección de destino", name="destino"); mv("ard-paquete", "suma de verificación", name="verificación")
mv("ard-noticia", "«compartilo ya»", 180, 200)
mv("ard-hoja", "letra de la columna", 306, 104, "columna"); mv("ard-hoja", "número de la fila", 26, 232, "fila"); mv("ard-hoja", "celda de texto", 26, 78, "texto")
for _a, _b, _x in (("texto de ejemplo", "ejemplo", 324), ("mensaje de error", "error", 40), ("botón secundario", "secundario", 34), ("botón principal", "principal", 326), ("indicador de progreso", "progreso", 324)): mv("ard-formulario", _a, _x, name=_b)
mv("ard-huerto", "programa en la nube", 200, name="programa")
for _k in ("metro", "viaje"): del PIC["ard-" + _k]
for k, c in ES.CV.items():
    c = copy.deepcopy(c); c["x"] = w(c["x"]); c["y"] = w(c["y"]); c["h"] = w(c["h"])
    c["c"] = [[w(z[0]), z[1], z[2], w(z[3])] for z in c["c"]]
    CV["ard-" + k[:-3]] = c
def ln(d, c, s=7): return P(d, "none", s, c)
A, Y, V, G, RO, VI = "#2f6fb5", "#e7a52b", "#4f9a6d", "#6b7a84", "#c0392b", "#7b4fa3"
PIC["ard-subte"] = ("Cuatro combinaciones del subte porteño: un grafo", "", [
 ("a1", "línea A", "es una arista: une Perú con Lima", ln("M250,176H110", "#3aa6d8"), 180, 194),
 ("a2", "línea D", "es una arista: une Catedral con 9 de Julio", ln("M250,160V72", V), 280, 116),
 ("a3", "línea C", "tiene dos aristas en este dibujo", ln("M234,58L108,160M96,192V212", A), 158, 100),
 ("ve", "vértice", "es una combinación: tres estaciones unidas por pasillos", dot(250, 54, "OB", "#ffe07a", 21, 14), 318, 54),
 ("pm", "grado 3", "llegan tres aristas a Plaza de Mayo", dot(250, 176, "PM", "#fff", 21, 14), 318, 176),
 ("av", "Avenida de Mayo", "es el paso obligado para salir de OB si se corta la línea D", dot(92, 176, "AM", "#fff", 21, 14), 62, 142),
 ("in", "Independencia", "se alcanza por la línea C o por la E", ln("M118,224Q220,234 246,198", VI) + dot(96, 218, "IN", "#fff", 18, 13), 44, 200)], )
PIC["ard-viaje"] = ("De La Quiaca a un servidor del otro lado del mar", R(0, 0, 360, 240, "#eadfb6", 0) + P("M214,0q-14,40 4,80q18,44 -8,84q-10,40 6,76H360V0Z", "#a9d5f0", 0), [
 ("ce", "celular", "manda el pedido", R(22, 20, 24, 42, "#2b3036", 2.2, 4) + R(25, 25, 18, 29, "#fff", 1, 1), 40, 74),
 ("ro", "router", "es la puerta de salida de la casa", R(66, 40, 46, 20, "#fff", 2.4, 4) + P("M74,40V24M104,40V24", "none", 2.6) + E(78, 50, 2.4, 2.4, V, 0) + E(88, 50, 2.4, 2.4, Y, 0), 92, 74),
 ("fi", "fibra terrestre", "cruza las provincias junto a las rutas", P("M88,62Q60,110 104,128T176,176", "none", 4, RO), 62, 128),
 ("dn", "DNS", "traduce el nombre del sitio en una dirección IP", R(140, 74, 48, 34, "#ffe07a", 2.2, 4) + T(164, 92, "DNS", 14), 164, 122),
 ("to", "Las Toninas", "es la playa donde salen los cables al mar", E(190, 184, 11, 11, "#fff", 3, RO) + E(190, 184, 4, 4, RO, 0), 152, 204),
 ("ca", "cable submarino", "lleva casi todo el tráfico entre países, por el fondo del mar", P("M202,184Q250,214 278,150T318,82", "none", 5, "#38424a") + HIT(262, 180, 24, 20), 288, 200),
 ("se", "servidor", "recibe el pedido y contesta", R(298, 24, 44, 54, "#4a5560", 2.2, 3) + "".join(R(304, 31 + 15 * i, 32, 9, "#9fb0ba", 1, 1) + E(310, 35.5 + 15 * i, 2, 2, "#7fe0a0", 0) for i in range(3)), 320, 14)])
PIC["ard-sube"] = ("El lector del colectivo: entrada, proceso, salida", R(110, 12, 140, 216, "#38424a", 2.4, 14), [
 ("ta", "tarjeta", "es la entrada: lleva un número y un saldo", R(6, 122, 78, 48, "#7fc4e8", 2.4, 6) + T(45, 146, "tarjeta", 13) + P("M88,136q8,10 0,20M96,130q12,16 0,32", "none", 2.6, A), 46, 184),
 ("an", "antena", "lee la tarjeta por radio, sin contacto", E(180, 148, 30, 30, "#4a5560", 2.4) + E(180, 148, 19, 19, "none", 2.4, "#7fc4e8") + E(180, 148, 8, 8, "none", 2.4, "#7fc4e8"), 286, 148),
 ("pr", "procesador", "comprueba si alcanza el saldo y resta el boleto", R(150, 190, 60, 26, "#c8d6c0", 2.2, 3) + "".join(P("M%s,190v-6M%s,216v6" % (x, x), "none", 2.4) for x in (160, 172, 188, 200)), 286, 204),
 ("pa", "pantalla", "es una salida: muestra el saldo que queda", R(124, 24, 112, 48, "#d7f0dc", 2.4, 4) + T(180, 40, "Saldo", 13) + T(180, 58, "$ 3.420", 16), 288, 48),
 ("lu", "luz", "es una salida: verde si el viaje está pago", E(148, 94, 11, 11, "#5fd08a", 2.4), 74, 94),
 ("so", "sonido", "es una salida que sirve a quien no ve la pantalla", P("M204,88h8l10,-8v28l-10,-8h-8Z", "#ffe07a", 2.2) + P("M228,86q7,8 0,16", "none", 2.4, Y), 286, 94)])
PIC["ard-crecida"] = ("Alerta de crecida en un río de sierra", R(0, 0, 360, 240, "#dcebf4", 0) + P("M0,96L52,40L98,84L150,30L212,96L262,62L360,104V240H0Z", "#a9bf8c", 0) + P("M100,82Q90,130 142,146T232,184T360,214V240H214Q200,206 128,170T82,84Z", "#6fb0d2", 0), [
 ("ll", "tormenta", "cae en las cumbres, lejos del balneario", E(104, 26, 34, 14, "#8d9aa5", 2.2) + P("M84,44l-6,14M102,44l-6,14M120,44l-6,14", "none", 2.6, A), 44, 24),
 ("pl", "pluviómetro", "mide cuánta agua cae cada minuto", R(150, 48, 18, 30, "#fff", 2.4, 2) + R(152, 62, 14, 15, "#7fc4e8", 0) + P("M159,78V94", "none", 3), 212, 52),
 ("ni", "sensor de nivel", "avisa si el río sube aguas arriba", P("M112,108V148", "none", 4, "#38424a") + R(102, 98, 20, 14, "#ffb27a", 2.2, 3) + P("M106,122h12M106,132h12", "none", 2), 50, 122),
 ("ra", "radio", "manda los datos aunque se corte la luz del pueblo", P("M172,60Q236,18 286,72", "none", 3, RO) + ar(278, 62, 289, 76, RO, 3), 244, 28),
 ("ce", "centro de alerta", "compara todos los sensores antes de avisar", R(270, 80, 62, 42, "#fff", 2.4, 3) + R(278, 88, 46, 20, "#2b3036", 1.4, 2) + P("M281,102l9,-3l8,1l8,-9l12,2", "none", 2, "#7fe0a0"), 300, 134),
 ("si", "sirena", "suena minutos antes de que llegue el agua", P("M246,186V158", "none", 4, G) + P("M234,158h24l-5,-14h-14Z", RO, 2.2) + P("M264,144q8,8 0,16M228,144q-8,8 0,16", "none", 2.4, RO), 292, 168),
 ("ba", "balneario", "tiene tiempo de despejar la orilla", P("M176,214l18,-18l18,18Z", "#ffe07a", 2.2) + P("M194,196V228", "none", 2.8), 140, 222)])
PIC["ard-cuenta"] = ("Así roban una cuenta de mensajería", R(88, 2, 184, 236, "#2b3036", 2.4, 16) + R(96, 14, 168, 212, "#eef3f6", 1, 6), [
 ("nu", "foto robada", "copiaron la foto de tu tía; el número es otro", E(112, 32, 11, 11, "#ffb27a", 1.8) + R(128, 20, 128, 24, "#fff", 1.2, 4) + T(192, 33, "Tía (nº nuevo)", 13), 44, 32),
 ("hi", "excusa", "explica de antemano por qué cambió el número", R(102, 50, 150, 34, "#fff", 1.2, 6) + T(177, 61, "Se me rompió el", 12) + T(177, 75, "celu, agendame", 12), 318, 68),
 ("ap", "apuro", "no te deja tiempo de llamar", R(102, 90, 150, 24, "#ffe07a", 1.2, 6) + T(177, 103, "¿Estás? Es urgente", 12), 44, 102),
 ("co", "código de 6 dígitos", "es la llave: si lo pasás, entran a tu cuenta", R(102, 120, 150, 34, "#f6c1bb", 1.2, 6) + T(177, 131, "Te llegó un código", 12) + T(177, 145, "por error, ¿me lo das?", 12), 300, 168),
 ("pl", "pedido de plata", "lo van a mandar también a todos tus contactos", R(102, 160, 104, 24, "#d9e8f7", 1.2, 6) + T(154, 173, "¿Me transferís?", 12), 44, 172),
 ("ll", "llamada", "es la mejor defensa: escuchar la voz por el número viejo", R(118, 194, 124, 26, "#5fd08a", 1.6, 13) + T(180, 208, "Llamar", 14), 304, 208)])
PIC["ard-habeas"] = ("Un pedido de datos personales, parte por parte", R(20, 4, 320, 232, "#fbfcfd", 2, 8), [
 ("ti", "titular", "es la persona de quien hablan los datos: vos", R(30, 12, 144, 34, "#ffe07a", 1.4, 4) + T(102, 30, "Abril Sosa, DNI …", 13), 102, 58),
 ("re", "responsable", "es quien guarda la base de datos", R(186, 12, 144, 34, "#ffb27a", 1.4, 4) + T(258, 30, "Gimnasio Ñandú", 13), 258, 58),
 ("de", "derecho que ejerce", "puede ser acceder, rectificar, actualizar o suprimir", R(30, 72, 300, 34, "#bfe6cb", 1.4, 4) + T(180, 90, "Pido saber qué datos míos tienen", 14), 180, 118),
 ("ac", "acuse de recibo", "prueba en qué fecha lo pediste", R(30, 132, 144, 34, "#d9e8f7", 1.4, 4) + T(102, 150, "Recibido 3/11", 13), 102, 178),
 ("pl", "plazo", "si no contestan a tiempo, se puede reclamar", R(186, 132, 144, 34, "#f6c1bb", 1.4, 4) + T(258, 150, "responder: 10 días", 13), 258, 178),
 ("aa", "AAIP", "es el organismo que recibe el reclamo", R(70, 192, 220, 26, "#d9b8ec", 1.4, 4) + T(180, 206, "Agencia de Acceso a la Información", 12), 180, 229)])
for _k, _t in list(PIC.items()):
    PIC[_k] = (_t[0], _t[1], [tuple(z[:4]) + (max(len(z[1]) * 3.7 + 3, min(357 - len(z[1]) * 3.7, z[4])),) + tuple(z[5:]) if z[1] else z for z in _t[2]]) + tuple(_t[3:])
