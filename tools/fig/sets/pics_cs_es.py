"""Dibujos para Tecnología y Digitalización (España, ESO). Dibujos propios (ficha de un archivo, plano de metro como grafo, pila y cola, bucle de una simulación, placa controladora,
viaje con cable submarino, formulario, tablas relacionadas, licencias, tablero de tareas, clave pública, vecinos más cercanos, publicación, huerto con sensores) y dibujos comunes con palabras españolas."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, G3, BLU, PIC as BASE, cv, CV as CB
from pics_cs_fr import box, ar, dot, tb, fo, fi
import pics_cs_gb
GB = pics_cs_gb.PIC
PIC, CV = {}, {}
def again(new, src, title, words, sub=()):
    t, b, p = (BASE.get(src) or GB[src]); assert {x[0] for x in p} == set(words), (src, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[new] = (title, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("redcasa_es", "homenet", "La red de una casa", {"cloud": ("internet", "une redes de todo el mundo"), "rou": ("router", "une la red de casa con internet"), "wifi": ("wifi", "lleva los datos por ondas de radio"), "pho": ("móvil", "está conectado aquí sin cable"), "cab": ("cable Ethernet", "da una conexión rápida y estable"), "pc": ("ordenador", "está conectado aquí por cable"), "pri": ("impresora", "la usan todos los aparatos de la red")})
again("url_es", "url", "Las partes de una dirección web", {"pro": ("protocolo", "indica las reglas de la conversación (aquí, cifrada)"), "dom": ("dominio", "es el nombre que el DNS traduce a una IP"), "pat": ("ruta", "señala una página concreta dentro del servidor")}, [("https://www.nasa.gov/mission/apollo.html", "https://www.mar.test/visitas/mapa.html"), ("nasa.gov", "mar.test"), ("/mission/apollo.html", "/visitas/mapa.html")])
again("phishing_es", "phish", "Un correo trampa", {"sen": ("remitente raro", "no usa el dominio del banco de verdad"), "hey": ("saludo general", "sirve para miles de personas a la vez"), "urg": ("prisa inventada", "quiere que actúes sin pensar"), "lin": ("enlace falso", "lleva a una copia de la web"), "ask": ("petición de la clave", "un banco nunca la hace por correo"), "att": ("adjunto disfrazado", "parece una factura y es un programa")}, [("From: MyBank", "De: TuBanco"), ("help@mybnk-333.biz", "ayuda@tubnco-88.biz"), ("Dear customer,", "Estimado cliente:"), ("Act NOW or lose your account!", "¡Hazlo YA o cerramos tu cuenta!"), ("Click here to log in", "Pulsa aquí para entrar"), ("Send us your password", "Envíanos tu contraseña"), ("bill.pdf.exe", "factura.pdf.exe")])
again("hoja_es", "sheet", "Una hoja de cálculo", {"bar": ("barra de fórmulas", "enseña la fórmula que hay detrás del número"), "col": ("letra de la columna", "es la primera parte de la referencia"), "row": ("número de la fila", "es la segunda parte de la referencia"), "act": ("celda activa", "muestra el resultado de la fórmula"), "lab": ("celda de texto", "explica qué hay en la columna")}, [("Item", "Cosa"), ("Price", "Precio"), ("pens", "bolis"), ("glue", "cola")])
again("editor_es", "ide", "Un editor para programar", {"run": ("botón Ejecutar", "pone en marcha el programa"), "num": ("números de línea", "ayudan a localizar un error"), "ed": ("editor", "es donde se escribe el código"), "err": ("marca de error", "avisa aquí de una errata"), "out": ("consola", "enseña lo que escribe print")}, [("Hello!", "¡Hola!"), ("Bye", "Adiós"), ("name == ", "nombre == "), ("name = ", "nombre = ")])
again("funcion_es", "func", "Una función en Python", {"nam": ("nombre de la función", "dice qué calcula"), "par": ("parámetros", "esperan los valores de la llamada"), "bod": ("cuerpo", "solo se ejecuta cuando se llama a la función"), "ret": ("return", "devuelve el resultado"), "cal": ("llamada", "pone en marcha la función"), "arg": ("argumentos", "son los valores que se pasan de verdad")}, [("(width, height):", "(base, altura):"), ("result = width * height", "total = base * altura"), ("return result", "return total")])
again("paquete_es", "packet", "Un paquete por dentro", {"src": ("dirección de origen", "sirve para poder contestar"), "dst": ("dirección de destino", "la lee cada router del camino"), "num": ("número de secuencia", "permite ordenar los trozos"), "dat": ("datos", "son un trozo del mensaje"), "chk": ("suma de comprobación", "descubre errores de transmisión")}, [("from", "de"), (">to<", ">a<"), ("see you", "nos vemos")])
again("capas_es", "layers", "Las cuatro capas de TCP/IP", {"app": ("capa de aplicación", "habla el idioma del servicio: HTTP, DNS, correo"), "tra": ("capa de transporte", "numera los trozos y pide los que faltan: TCP"), "int": ("capa de internet", "lleva los paquetes de dirección en dirección: IP"), "lnk": ("capa de enlace", "mueve los bits por cable o por radio: Ethernet, wifi")}, [(">Application<", ">Aplicación<"), (">Transport<", ">Transporte<"), (">Link<", ">Enlace<"), (">send<", ">envía<"), (">get<", ">recibe<")])
again("robot_es", "sensors", "Un robot y sus componentes", {"cam": ("cámara", "es un sensor de luz"), "lamp": ("faro", "es un actuador que alumbra"), "proc": ("controlador", "lee los sensores y decide según el programa"), "whe": ("motores de las ruedas", "son actuadores que mueven el robot"), "bum": ("sensor de contacto", "avisa de un choque"), "spk": ("altavoz", "es un actuador que hace ruido")})
again("almacen_es", "storage", "Dónde guardar los archivos", {"ssd": ("disco SSD", "guarda sin piezas que se muevan"), "hdd": ("disco duro", "guarda en un plato magnético que gira"), "usb": ("memoria USB", "cabe en el bolsillo y se pierde con facilidad"), "dvd": ("DVD", "se lee con un láser"), "clo": ("nube", "son servidores lejanos a los que se llega por internet")})
again("diagrama_es", "flow", "Los símbolos de un diagrama de flujo", {"ter": ("inicio o fin", "marca los extremos del algoritmo"), "io": ("entrada o salida", "pide o enseña un dato"), "pro": ("proceso", "hace un cálculo o una acción"), "dec": ("decisión", "es una pregunta de sí o no"), "sub": ("flecha", "indica el paso siguiente")}, [("INPUT age", "leer edad"), ("years = 18 − age", "n = 18 − edad"), ("years &gt; 0?", "¿n &gt; 0?"), (">Yes<", ">Sí<"), ("Start", "Inicio")])
again("redinstituto_es", "schoolnet", "La red de un instituto", {"wan": ("salida a internet (WAN)", "une el centro con el exterior"), "rou": ("router", "une dos redes distintas"), "srv": ("servidor", "ofrece archivos y servicios a los demás equipos"), "sw": ("switch", "manda los datos al equipo correcto de la LAN"), "wap": ("punto de acceso", "conecta las tabletas por radio"), "nic": ("tarjeta de red", "da al equipo su dirección MAC"), "pc": ("equipo cliente", "pide servicios al servidor")})
again("navegador_es", "browser", "La ventana de un navegador", {"tab": ("pestaña", "guarda una página abierta"), "back": ("botón Atrás", "vuelve a la página anterior: es una pila"), "url": ("barra de direcciones", "muestra el dominio: míralo antes que el dibujo"), "lock": ("candado", "indica que la conexión va cifrada, no que la web sea honrada"), "link": ("enlace", "lleva a otra página"), "img": ("imagen", "es un archivo aparte que también se descarga"), "scr": ("barra de desplazamiento", "enseña qué parte de la página estás viendo")}, [("Zoo", "Parque"), ("https://www.zoo.org", "https://parque.test"), ("Our tigers", "Tigres")])
# ---- dibujos propios
G = "#6b7a84"
PIC["archivo_es"] = ("La ficha de un archivo", box(8, 10, 344, 220, "#f7f9fa", "", 14, 2) + R(8, 10, 344, 28, "#d9e8f7", 2, 6) + T(64, 25, "Propiedades", 14), [
 ("no", "nombre", "lo elige la persona que guarda", R(116, 50, 108, 28, "#ffe07a", 1.6, 4) + T(170, 65, "excursion", 16), 170, 92),
 ("ex", "extensión", "indica el formato: aquí, una foto", R(224, 50, 56, 28, "#ffb27a", 1.6, 4) + T(252, 65, ".jpg", 16), 300, 64),
 ("ta", "tamaño", "se mide en bytes y depende de la compresión", R(116, 104, 108, 28, "#bfe6cb", 1.6, 4) + T(170, 119, "2,4 MB", 16), 262, 118),
 ("me", "metadatos", "cuentan cuándo y dónde se hizo la foto", R(116, 146, 226, 58, "#d9b8ec", 1.6, 4) + T(229, 162, "3 de mayo, 11:20", 14) + T(229, 186, "36,72 N  4,42 O", 14), 229, 216),
 ("mi", "miniatura", "enseña el contenido en pequeño", R(24, 54, 78, 64, "#a9d5f0", 1.8, 4) + E(46, 76, 8, 8, "#ffd34d", 1.4) + P("M24,118L52,84L72,104L84,92L102,110V118Z", "#6aa873", 1.6), 63, 134)])
PIC["metro_es"] = ("Un plano de metro es un grafo", "", [
 ("ve", "vértice", "es una estación", "".join(dot(x, y, t, "#fff", 17, 14) for x, y, t in ((50, 60, "A"), (200, 60, "C"), (310, 120, "E"), (110, 180, "D"))), 50, 24),
 ("ar", "arista", "es el tramo que une dos estaciones", P("M67,60H183", "none", 7, "#d9822b"), 124, 44),
 ("ca", "camino", "une dos vértices pasando por varias aristas", P("M214,68L296,114", "none", 7, "#3a7fc4") + P("M294,128L214,176", "none", 7, "#3a7fc4"), 296, 74),
 ("gr", "vértice de grado 3", "tiene tres aristas: es un transbordo", P("M184,180H128", "none", 7, "#4f9a6d") + P("M200,163V78", "none", 7, "#4f9a6d") + dot(200, 180, "B", "#ffe07a", 19, 15), 200, 216),
 ("ci", "ciclo", "sale de un vértice y vuelve a él sin repetir arista", P("M232,98q28,-12 34,14q-2,24 -30,26", "none", 3, "#c0392b") + ar(240, 139, 230, 130, "#c0392b", 3) + HIT(240, 118, 22, 22), 328, 158)])
PIC["pilacola_es"] = ("Dos maneras de esperar", T(80, 16, "pila (LIFO)", 14) + T(252, 16, "cola (FIFO)", 14) + P("M44,60V206H116V60", "none", 3.4, G) + P("M170,104H346M170,152H346", "none", 3.4, G), [
 ("ci", "cima", "es el único sitio por donde se entra y se sale de la pila", box(50, 78, 60, 38, "#ffe07a", "3.º", 16), 140, 78),
 ("fo", "fondo de la pila", "será lo último en salir", box(50, 164, 60, 38, "#d9e8f7", "1.º", 16) + box(50, 121, 60, 38, "#d9e8f7", "2.º", 16), 80, 222),
 ("fr", "frente de la cola", "sale primero: llegó antes que nadie", box(178, 109, 46, 38, "#bfe6cb", "1.º", 16) + ar(168, 128, 144, 128, "#4f9a6d", 4), 196, 90),
 ("fi", "final de la cola", "es donde se coloca quien llega", box(294, 109, 46, 38, "#ffb27a", "3.º", 16) + box(236, 109, 46, 38, "#d9e8f7", "2.º", 16) + ar(326, 190, 318, 158, "#d9822b", 4), 300, 204)])
PIC["modelo_es"] = ("El bucle de una simulación", ar(120, 60, 148, 60) + P("M212,86V108", "none", 3.5, G) + ar(212, 92, 212, 110) + P("M212,150V170", "none", 3.5, G) + ar(212, 152, 212, 172), [
 ("pa", "parámetros", "no cambian durante la simulación: las tasas", box(8, 34, 112, 52, "#ffe07a", "nacen: 20 %", 14), 64, 22),
 ("es", "estado inicial", "es el valor con el que se empieza", box(150, 34, 124, 52, "#bfe6cb", "50 conejos", 15), 212, 22),
 ("pt", "regla de cada paso", "calcula el estado nuevo a partir del anterior", box(142, 110, 140, 40, "#d9e8f7", "p = p + 0,2 · p", 14), 76, 130),
 ("re", "repetición", "hace avanzar el tiempo", P("M284,130H326V60H280", "none", 3.8, "#c0392b") + ar(300, 60, 277, 60, "#c0392b", 3.8) + HIT(326, 95, 14, 34), 318, 154),
 ("va", "validación", "compara el resultado con datos reales", box(132, 174, 160, 36, "#d9b8ec", "¿coincide?", 15), 212, 224)])
def pins(x, y, n, c="#222"): return "".join(R(x + 13 * i, y, 9, 9, c, 1, 0) for i in range(n))
PIC["placa_es"] = ("Una placa controladora", R(52, 44, 270, 152, "#2f8f9d", 2.6, 10), [
 ("us", "conector USB", "recibe el programa desde el ordenador", R(34, 62, 56, 38, "#cfd6da", 2.2, 3), 34, 44),
 ("mi", "microcontrolador", "ejecuta el programa", R(178, 114, 96, 30, "#2b3036", 2, 3) + "".join(R(184 + 12 * i, 109, 5, 5, "#cfd6da", .8, 0) + R(184 + 12 * i, 144, 5, 5, "#cfd6da", .8, 0) for i in range(8)), 140, 130),
 ("di", "pines digitales", "solo distinguen encendido y apagado", R(134, 52, 172, 15, "#1c1f22", 1.4, 2) + pins(138, 55, 13, "#8a949b"), 220, 30),
 ("an", "pines analógicos", "leen valores intermedios, como la luz", R(222, 174, 84, 15, "#1c1f22", 1.4, 2) + pins(226, 177, 6, "#8a949b"), 264, 212),
 ("al", "alimentación", "da energía cuando no hay ordenador", R(38, 142, 46, 34, "#2b3036", 2.2, 3) + E(38, 159, 5, 11, "#6b7a84", 1.4), 50, 212),
 ("re", "botón de reinicio", "vuelve a empezar el programa", R(104, 54, 22, 22, "#cfd6da", 1.8, 3) + E(115, 65, 6, 6, "#e0523f", 1.6), 116, 92)])
PIC["viaje_es"] = ("El viaje de una petición", R(0, 150, 360, 90, "#a9d5f0", 0, 0) + P("M0,150H92V176Q92,196 112,196M270,196Q288,196 288,176V150H360", "none", 0) + P("M0,120H86L104,150V240H0Z", "#d8cfa8", 2) + P("M360,120H278L262,150V240H360Z", "#d8cfa8", 2) + P("M44,72V64Q44,46 62,46H84M36,102", "none", 0), [
 ("mo", "móvil", "manda la petición", R(8, 84, 22, 38, "#2b3036", 2, 4) + R(11, 89, 16, 26, "#a9cdf0", 1, 1), 20, 72),
 ("ro", "router de casa", "es la puerta de salida", box(40, 98, 40, 20, "#fff", "", 12) + P("M48,98V84M72,98V84", "none", 2.6) + ar(30, 108, 38, 108, "#d9822b", 3), 62, 74),
 ("pr", "proveedor", "lleva tus paquetes a la red mundial", box(18, 166, 68, 34, "#ffd89a", "", 13) + P("M60,120V164", "none", 3.2, "#d9822b") + "".join(E(32 + 13 * i, 183, 3, 3, "#4f9a6d", 1) for i in range(4)), 52, 214),
 ("ca", "cable submarino", "cruza el mar con fibra óptica", P("M86,184H118Q150,214 184,206T266,184H282", "none", 6, "#2b3036") + P("M86,184H118Q150,214 184,206T266,184H282", "none", 2, "#ffe07a"), 184, 178),
 ("se", "servidor", "recibe la petición y contesta", box(284, 156, 60, 54, "#d9e8f7", "", 14) + "".join(R(291, 163 + 15 * i, 46, 10, "#9fb6cb", 1.2, 2) for i in range(3)), 314, 226),
 ("dn", "servidor DNS", "traduce el nombre en una dirección IP", box(150, 26, 74, 40, "#bfe6cb", "DNS", 17) + P("M74,92L146,56", "none", 2.6, "#4f9a6d").replace("/>", ' stroke-dasharray="6 5"/>'), 250, 44)])
PIC["formulario_es"] = ("Una pantalla bien pensada", box(70, 8, 220, 224, "#fff", "", 14, 2.4, 12) + R(70, 8, 220, 30, "#d9e8f7", 2.4, 10) + T(180, 24, "Reserva de pista", 15), [
 ("et", "etiqueta", "dice qué hay que escribir en cada campo", T(116, 54, "Correo", 14) + HIT(116, 54, 34, 10), 36, 54),
 ("ej", "texto de ejemplo", "enseña el formato que se espera", R(86, 64, 188, 26, "#fff", 1.6, 4) + T(150, 78, "nombre@centro.es", 13), 314, 78),
 ("er", "mensaje de error", "explica qué falla y cómo arreglarlo", R(86, 98, 188, 26, "#fff", 2.4, 4).replace(K, "#c0392b") + T(112, 112, "32/13", 14) + T(180, 136, "Ese mes no existe: usa 01–12", 12), 34, 126),
 ("se", "botón secundario", "se nota menos a propósito", R(86, 188, 78, 30, "#fff", 1.8, 6) + T(125, 204, "Cancelar", 14), 40, 204),
 ("pr", "botón principal", "destaca: es lo que casi todos quieren hacer", R(176, 188, 98, 30, "#1f8a5b", 1.8, 6) + T(225, 204, "Reservar", 15).replace(K, "#fff"), 318, 204),
 ("pa", "indicador de progreso", "dice cuánto falta para terminar", R(86, 156, 188, 12, "#e3e8eb", 1.4, 6) + R(86, 156, 126, 12, "#6aa9ee", 1.4, 6) + T(180, 178, "paso 2 de 3", 12), 318, 160)])
PIC["tablas_es"] = ("Dos tablas relacionadas", P("M196,132H214V76H232", "none", 3.6, "#c0392b"), [
 ("li", "nombre de la tabla", "indica de qué son las filas", T(100, 22, "Préstamo", 16) + T(290, 22, "Alumno", 16) + HIT(100, 22, 40, 11) + HIT(290, 22, 34, 11), 196, 22),
 ("pk", "clave primaria", "identifica una sola fila", tb(8, 62, 40, 28, "#ffe07a", "1") + tb(8, 90, 40, 28, "#ffe07a", "2") + tb(8, 118, 40, 28, "#ffe07a", "3") + tb(234, 62, 34, 28, "#ffe07a", "7") + tb(234, 90, 34, 28, "#ffe07a", "9"), 46, 164),
 ("fk", "clave ajena", "repite la clave primaria de otra tabla", tb(146, 62, 52, 28, "#f4b8a4", "9") + tb(146, 90, 52, 28, "#f4b8a4", "7") + tb(146, 118, 52, 28, "#f4b8a4", "7"), 172, 164),
 ("at", "atributos", "dan nombre a las columnas", "".join(tb(x, 34, w, 28, "#a9cdf0", t) for x, w, t in ((8, 40, "id"), (48, 98, "libro"), (146, 52, "id_al"), (234, 34, "id"), (268, 84, "nombre"))), 314, 134),
 ("va", "registro", "es una fila: los datos de una sola cosa", tb(48, 62, 98, 28, "#fff", "Platero") + tb(48, 90, 98, 28, "#fff", "Momo") + tb(48, 118, 98, 28, "#fff", "Nada") + tb(268, 62, 84, 28, "#fff", "Irene") + tb(268, 90, 84, 28, "#fff", "Samir"), 104, 188)])
def cc(x, y, t): return E(x, y, 24, 24, "#fff", 3.4) + T(x, y + 1, t, 17)
PIC["licencias_es"] = ("Las condiciones de una licencia abierta", "", [
 ("by", "reconocimiento", "obliga a decir quién es el autor", cc(60, 66, "BY"), 60, 108),
 ("nc", "no comercial", "no deja usar la obra para ganar dinero", cc(180, 66, "NC"), 180, 108),
 ("nd", "sin obra derivada", "no deja publicar versiones cambiadas", cc(300, 66, "ND"), 300, 108),
 ("sa", "compartir igual", "obliga a compartir los cambios con la misma licencia", cc(110, 172, "SA"), 110, 214),
 ("pd", "cero (CC0)", "renuncia a todos los derechos posibles", cc(250, 172, "0"), 250, 214)])
def nota(x, y, t, c): return R(x, y, 88, 30, c, 1.6, 4) + T(x + 44, y + 16, t, 13)
PIC["tablero_es"] = ("Un tablero de tareas", "".join(R(8 + 116 * i, 14, 112, 176, "#eef2f4", 1.8, 6) for i in range(3)), [
 ("pe", "pendiente", "guarda lo que nadie ha empezado", T(64, 30, "Pendiente", 14) + nota(20, 46, "buscar fotos", "#ffe07a") + nota(20, 84, "montar vídeo", "#ffe07a") + nota(20, 122, "ensayar", "#ffe07a"), 64, 206),
 ("cu", "en curso", "debe tener pocas tareas a la vez", T(180, 30, "En curso", 14) + nota(136, 46, "guion", "#a9cdf0"), 180, 206),
 ("he", "hecho", "enseña el avance del equipo", T(296, 30, "Hecho", 14) + nota(252, 46, "encuesta", "#bfe6cb") + nota(252, 84, "gráfico", "#bfe6cb"), 296, 206),
 ("re", "responsable", "es la persona que se ocupa de la tarea", E(222, 78, 13, 13, "#ffb27a", 2) + T(222, 79, "NR", 11), 222, 106),
 ("fe", "fecha límite", "avisa de cuándo tiene que estar", R(142, 128, 76, 26, "#fff", 1.6, 4) + T(180, 142, "14 mar", 13), 180, 168)])
def llave(x, y, c): return E(x, y, 9, 9, "none", 4, c) + P("M%s,%sh24v8M%s,%sv6" % (x + 9, y, x + 24, y), "none", 4, c)
PIC["publica_es"] = ("Cifrar con dos claves", box(6, 84, 80, 60, "#fff", "HOLA", 18) + box(140, 84, 80, 60, "#2b3036", "", 18) + T(180, 115, "x9#k2", 16).replace(K, "#8fe3a1") + box(274, 84, 80, 60, "#fff", "HOLA", 18), [
 ("tc", "texto en claro", "lo entiende cualquiera", HIT(46, 114, 40, 30) + P("M20,132H72", "none", 1.6, G), 46, 164),
 ("pu", "clave pública", "la puede tener todo el mundo: sirve para cifrar", ar(90, 114, 134, 114, "#4f9a6d", 4) + llave(96, 82, "#4f9a6d"), 112, 52),
 ("ci", "texto cifrado", "viaja por la red sin que nadie lo entienda", HIT(180, 114, 40, 30) + P("M150,136H210", "none", 1.6, "#8fe3a1"), 180, 164),
 ("pv", "clave privada", "solo la tiene quien recibe: sirve para descifrar", ar(224, 114, 268, 114, "#c0392b", 4) + llave(230, 82, "#c0392b"), 246, 52)])
PIC["vecinos_es"] = ("Los 3 vecinos más cercanos", P("M34,14V212H350", "none", 3) + T(324, 226, "azúcar", 13) + T(66, 12, "acidez", 13), [
 ("nu", "fruta nueva", "todavía no tiene etiqueta", P("M192,102l5,12 13,1 -10,9 3,13 -11,-7 -11,7 3,-13 -10,-9 13,-1Z", "#ffd34d", 2.4), 192, 152),
 ("ci", "zona de los vecinos", "encierra los k ejemplos más parecidos (aquí, k = 3)", E(192, 120, 50, 50, "none", 3, G), 192, 184),
 ("li", "limones", "ganan la votación por 2 a 1", "".join(P("M%s,%sq12,-10 24,0q-12,10 -24,0Z" % (x - 12, y), "#ffe34d", 2) for x, y in ((164, 100), (214, 88), (84, 50), (128, 66), (106, 96))), 60, 80),
 ("na", "naranjas", "solo tienen un voto en esa zona", "".join(E(x, y, 9, 9, "#f29b38", 2) for x, y in ((224, 138), (276, 158), (306, 186), (258, 190), (324, 144))), 318, 118)])
PIC["noticia_es"] = ("Una publicación que examinar", box(50, 8, 260, 224, "#fff", "", 14, 2.2, 10), [
 ("cu", "cuenta", "dice quién publica: entra en el perfil", E(76, 32, 14, 14, "#d9b8ec", 2) + T(164, 32, "noticias_24h_xx", 14), 30, 32),
 ("fe", "fecha", "a veces descubre que la noticia es vieja", T(278, 32, "2016", 14) + HIT(278, 32, 20, 10), 330, 32),
 ("ti", "titular", "usa mayúsculas y alarma para que no pienses", R(62, 52, 236, 28, "#ffe07a", 1.4, 4) + T(180, 67, "¡LO QUE NO TE CUENTAN!", 15), 330, 67),
 ("im", "imagen", "se puede buscar para ver de dónde salió", R(62, 86, 236, 82, "#a9d5f0", 1.8, 4) + P("M62,168L120,118L160,146L206,104L298,168Z", "#7d9a86", 1.8), 30, 128),
 ("ll", "«comparte ya»", "pide difusión antes de que lo compruebes", T(168, 184, "Comparte antes de que lo borren", 12) + HIT(146, 184, 88, 9), 330, 184),
 ("bo", "botones", "difunden el contenido con un solo toque", "".join(R(66 + 80 * i, 198, 70, 24, "#e3e8eb", 1.6, 5) for i in range(3)) + P("M92,216l8,-10 8,10Z", "#e0523f", 1.4) + P("M170,204h20v10h-12l-6,5v-5h-2Z", "#6aa9ee", 1.4) + P("M252,214l10,-9v5h8v8h-8", "none", 2.4), 30, 210)])
PIC["huerto_es"] = ("Un campo con sensores", R(0, 0, 360, 112, "#cfe6f5", 0, 0) + R(0, 112, 360, 128, "#b98a57", 0, 0) + "".join(P("M%s,112q-14,-22 -20,-14q2,14 20,14q14,-24 22,-14q-4,14 -22,14Z" % x, "#6aa873", 1.6) for x in (60, 116, 236, 290)), [
 ("dr", "dron", "fotografía el cultivo desde arriba", P("M70,34H130M82,34V28M118,34V28M70,28H94M106,28H130", "none", 3) + R(88, 32, 24, 14, "#6b7a84", 2, 4), 100, 62),
 ("hu", "sensor de humedad", "mide el agua que hay en la tierra", P("M170,112V178M182,112V178", "none", 5, "#cfd6da") + R(160, 88, 32, 28, "#bfe6cb", 2.2, 4), 214, 160),
 ("an", "antena", "envía los datos por radio", P("M330,112V46", "none", 4) + E(330, 42, 5, 5, "#e0523f", 1.6) + P("M318,34q-6,8 0,16M342,34q6,8 0,16", "none", 2.4), 300, 72),
 ("nu", "programa en la nube", "decide si hace falta regar", P("M206,46q-20,0 -18,-16q2,-12 16,-10q6,-16 24,-10q12,4 12,14q16,0 14,12q-2,10 -14,10Z", "#fff", 2.2), 218, 66),
 ("ri", "riego por goteo", "se abre solo donde falta agua", P("M10,206H350", "none", 7, "#2b3036") + "".join(P("M%s,214q-5,8 0,11q5,-3 0,-11Z" % x, "#6aa9ee", 1.4) for x in (60, 116, 176, 236, 290)), 120, 186)])
CV["claves_es"] = dict(cv("letras de la contraseña", "tiempo para probarlas todas", [[0, 2], [30, 3], [50, 6], [65, 14], [78, 32], [90, 66], [100, 98]], [["Lleva la bola a donde una letra más <b>apenas cambia nada</b>.", 0, 45, "Con cuatro o cinco letras, un ordenador las prueba todas en un momento."], ["Lleva la bola a donde una letra más <b>complica muchísimo</b> el ataque.", 72, 100, "Cada letra multiplica las combinaciones. Por eso importa más la longitud que un símbolo raro."]]), sm=1, h="¿Dónde es casi plana la curva? ¿Dónde se dispara?")
CV["bulo_es"] = dict(cv("horas desde que se publica", "personas que lo han visto", [[0, 2], [12, 12], [25, 48], [40, 78], [60, 90], [80, 95], [100, 97]], [["Lleva la bola a donde el bulo se difunde <b>más deprisa</b>.", 13, 32, "La curva es más empinada aquí. En las primeras horas, no compartirlo es lo que más ayuda."], ["Lleva la bola a donde un desmentido <b>llega ya tarde</b> para casi todos.", 62, 100, "Casi todos lo han visto. Por eso conviene comprobar antes, no después."]]), sm=1, h="Busca primero el tramo con más pendiente.")
CV["pantalla_es"] = dict(cv("minutos de móvil en la cama", "minutos que se retrasa el sueño", [[0, 3], [20, 12], [40, 30], [60, 55], [80, 78], [100, 96]], [["Lleva la bola a donde el retraso es <b>muy pequeño</b>.", 0, 20, "Dejar el móvil fuera de la habitación es la forma más sencilla de quedarse aquí."], ["Lleva la bola a donde se pierde <b>más sueño</b>.", 80, 100, "Es un modelo sencillo, no una ley: a cada persona le afecta de una manera."]]), sm=1, h="Lee el eje vertical: cuanto más arriba, más tarde te duermes.")
CV["aparato_es"] = dict(cv("años de uso", "impacto por año", [[0, 98], [20, 60], [40, 40], [60, 30], [80, 24], [100, 20]], [["Lleva la bola a donde <b>un año más</b> de uso ahorra más.", 0, 26, "La fabricación se paga una vez. Al principio, cada año más la reparte mucho mejor."], ["Lleva la bola a donde el impacto por año es <b>menor</b>.", 78, 100, "Un aparato que dura reparte su fabricación entre muchos años."]]), sm=1, h="La pendiente indica lo que se gana con un año más.")
CV["conejos_es"] = dict(cv("meses", "conejos en la isla", [[0, 4], [20, 12], [35, 30], [50, 58], [65, 80], [80, 90], [100, 94]], [["Lleva la bola a donde la población crece <b>más deprisa</b>.", 38, 60, "Ya hay muchos conejos y todavía queda hierba: es el tramo más empinado."], ["Lleva la bola a donde la comida <b>frena</b> el crecimiento.", 76, 100, "La curva se aplana: la isla no puede alimentar a más. Un modelo sin este límite fallaría."]]), sm=1, h="Crecer deprisa significa mucha pendiente, no mucha altura.")
def recv(n, x, y, words):
    d = {k: v for k, v in CB[n].items()}; d["x"], d["y"] = x, y; c = [list(q) for q in d["c"]]; assert len(c) == len(words)
    for q, w in zip(c, words): q[0], q[3] = w
    d["c"] = c; return d
CV["buscar_es"] = recv("searchgrow", "elementos de la lista", "comparaciones (peor caso)", [("Azul: secuencial. Rojo: binaria. Lleva la bola a donde las dos cuestan <b>casi lo mismo</b>.", "En una lista muy corta no compensa ordenar antes."), ("Azul: secuencial. Rojo: binaria. Lleva la bola a donde la binaria <b>ahorra más</b>.", "Al duplicar la lista, la secuencial hace el doble; la binaria, una comparación más.")])
CV["buscar_es"]["h"] = "Compara la altura de las dos curvas."
CV["nucleos_es"] = recv("amdahl", "número de procesadores", "aceleración", [("Lleva la bola a donde <b>un procesador más</b> ayuda mucho.", "La curva sube deprisa: el trabajo repartible se divide entre pocos."), ("Lleva la bola a donde añadir procesadores <b>casi no sirve</b>.", "La curva se aplana: lo que tarda es la parte que no se puede repartir.")])
CV["nucleos_es"]["h"] = "¿Dónde sube mucho la curva? ¿Dónde es casi plana?"
