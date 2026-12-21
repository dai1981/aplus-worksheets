# -*- coding: utf-8 -*-
"""
Señales de tránsito para el examen de manejo en México (drv.py mx), dibujadas en un cuadrado 100 x 100.
Grupos de la NOM-034-SCT2-2011 (señalamiento vial):
  P = preventivas (rombo amarillo), R = restrictivas (placa blanca con anillo rojo; ALTO y CEDA EL PASO),
  I = informativas (destino en verde, servicios en azul, turísticas en café), O = de obra (naranja).
En México se circula por la derecha; en la glorieta se gira en sentido contrario a las manecillas del reloj.
  SIGNS[key]: group, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import us_dmv_signs as US
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light, diamond, plate, person, truck, car, bike, n

RED, BLK, WHT, YEL = "#c8102e", "#111", "#fff", "#ffcc00"
BLU, GRN, BRN, ORG = "#1f4e9c", "#00704a", "#7a4a26", "#f47b20"

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def us(k):
    return US.SIGNS[k]["draw"]


# ---------- restrictivas: placa blanca con anillo rojo (con franja si prohíbe) ----------
def rplate(inner, bar=False, label=None):
    g = plate(w=84, h=94) + circ(50, 44, 33, WHT, RED, 6) + inner
    if bar:
        g += path("M27 21L73 67", RED, 6)
    if label:
        g += T(50, 92, label, 9)
    return g


def alto():
    return octagon() + T(50, 59, "ALTO", 26, WHT)


def ceda():
    return (poly([(3, 6), (97, 6), (50, 94)], RED) + poly([(17, 14), (83, 14), (50, 76)], WHT)
            + T(50, 34, "CEDA", 13) + T(50, 49, "EL PASO", 10))


def speed(v):
    return lambda: rplate(T(50, 55, str(v), 30 if v < 100 else 24), label="km/h")


def no_park():
    return rplate(T(50, 57, "E", 36), True)


def park_ok():
    return rplate(T(50, 57, "E", 36))


def turn(kind, bar=True):
    sym = {"left": arrow("M56 66V48Q56 40 48 40H40", (32, 40), 180, 6, 12),
           "right": arrow("M44 66V48Q44 40 52 40H60", (68, 40), 0, 6, 12),
           "u": arrow("M58 66V40Q58 30 49 30Q40 30 40 40V50", (40, 58), 90, 6, 12),
           "ahead": arrow("M50 70V34", (50, 24), 270, 6, 12)}[kind]
    return rplate(sym, bar)


def no_pass():
    return rplate(car(24, 36, 0.62) + car(50, 36, 0.62, RED, WHT), True)


def keep_right():
    return rplate(rect(38, 40, 10, 26, BLK, r=5) + arrow("M38 26Q58 28 58 46V50", (58, 60), 90, 5, 11))


def two_way():
    return rplate(arrow("M40 66V34", (40, 24), 270, 5, 11) + arrow("M60 22V54", (60, 64), 90, 5, 11))


def no_truck():
    return rplate(truck(28, 34, 0.9), True)


def no_bike():
    return rplate(bike(37, 56, 0.85), True)


def no_ped():
    return rplate(person(52, 18, 0.9), True)


def no_horn():
    return rplate(path("M30 38H40L54 28V60L40 50H30Z", BLK, 3, BLK), True)


# ---------- preventivas: rombo amarillo ----------
def train():
    return diamond() + rect(28, 40, 32, 20, BLK, r=2) + rect(56, 32, 14, 28, BLK, r=2) + rect(22, 52, 54, 6, BLK, r=1) + \
        circ(34, 62, 5, BLK) + circ(50, 62, 5, BLK) + circ(66, 62, 5, BLK) + rect(30, 34, 6, 8, BLK, r=1)


def school():
    return diamond() + person(40, 30, 0.8) + person(60, 34, 0.7)


def tope():
    return diamond() + path("M20 64H34Q50 42 66 64H80", BLK, 6)


def cattle():
    return (diamond() + rect(30, 42, 38, 18, BLK, r=6) + rect(64, 34, 14, 14, BLK, r=4) + path("M34 58V72M42 58V72M58 58V72M64 58V72", BLK, 4)
            + path("M68 34L64 26M76 34L80 26", BLK, 3))


def narrows():
    return diamond() + path("M38 82V56L44 42V20M62 82V56L56 42V20", BLK, 6)


# ---------- de obra: rombo naranja ----------
def worker():
    return (diamond(ORG) + circ(46, 26, 6, BLK) + path("M46 33L44 56", BLK, 6, cap="round") + path("M44 56L36 72M44 56L52 72", BLK, 5, cap="round")
            + path("M45 40L60 50", BLK, 4, cap="round") + path("M60 50L66 70", BLK, 3) + poly([(60, 70), (72, 70), (66, 78)], BLK))


def detour():
    return diamond(ORG) + arrow("M30 70V52Q30 40 44 40H60", (72, 40), 0, 7, 13)


# ---------- informativas ----------
def gsq(inner=""):
    return rect(4, 16, 92, 68, GRN, WHT, 2, 6) + inner


def bsq(inner=""):
    return rect(8, 8, 84, 84, BLU, WHT, 2, 6) + inner


def destino():
    return gsq(T(40, 40, "Puebla", 14, WHT) + arrow("M72 36H80", (88, 36), 0, 5, 10, WHT)
               + T(56, 70, "Toluca", 14, WHT) + arrow("M28 66H20", (12, 66), 180, 5, 10, WHT))


def hospital():
    return bsq(T(50, 68, "H", 54, WHT))


def gas():
    return bsq(rect(32, 24, 26, 52, WHT, r=3) + rect(36, 30, 18, 12, BLU, r=1) + path("M58 38H66V70", WHT, 4))


def parking():
    return bsq(T(50, 70, "E", 58, WHT))


def tourist():
    return rect(8, 8, 84, 84, BRN, WHT, 2, 6) + poly([(22, 72), (50, 28), (78, 72)], WHT) + rect(42, 52, 16, 20, BRN)


def autopista():
    return gsq(path("M28 80L44 30M72 80L56 30", WHT, 6) + path("M50 76V66M50 56V46M50 38V32", WHT, 4))


def km_post():
    return rect(30, 4, 40, 92, WHT, BLK, 2, 4) + T(50, 34, "KM", 15) + T(50, 70, "125", 22)


def one_way():
    return rect(4, 32, 92, 36, BLK, r=4) + poly([(14, 45), (70, 45), (70, 38), (88, 50), (70, 62), (70, 55), (14, 55)], WHT)


# ---------------------------------------------------------------- P: preventivas
S("curva-derecha", "P", "Curva a la derecha", "adelante hay una curva hacia la derecha", "Reducir la velocidad antes de la curva y no invadir el carril contrario.",
  us("curve-right"))
S("curva-izquierda", "P", "Curva a la izquierda", "adelante hay una curva hacia la izquierda", "Reducir la velocidad antes de la curva y mantenerse en tu carril.",
  us("curve-left"))
S("curva-cerrada", "P", "Curva cerrada", "adelante hay una curva muy cerrada", "Reducir mucho la velocidad antes de entrar a la curva.", us("sharp-turn"))
S("camino-sinuoso", "P", "Camino sinuoso", "adelante hay varias curvas seguidas", "Ir despacio y mantenerse en tu carril durante todas las curvas.",
  us("winding-road"))
S("curva-inversa", "P", "Curva inversa", "adelante hay dos curvas seguidas en sentidos opuestos", "Reducir la velocidad antes de la primera curva.",
  us("reverse-curve"))
S("incorporacion", "P", "Incorporación de tránsito", "más adelante se incorpora tránsito de otro carril", "Estar atento y dejar espacio a los vehículos que se incorporan.",
  us("merge"))
S("reduccion-carriles", "P", "Reducción de carriles", "un carril termina más adelante", "Cambiar de carril con tiempo y alternarse con los demás.", us("lane-ends"))
S("doble-circulacion-p", "P", "Doble circulación", "más adelante el camino tiene circulación en los dos sentidos", "Mantenerse a la derecha y vigilar a los que vienen de frente.",
  us("two-way-traffic"))
S("cruce-caminos", "P", "Cruce de caminos", "más adelante otro camino cruza el tuyo", "Reducir la velocidad y vigilar a los vehículos que cruzan.", us("crossroad"))
S("entronque-lateral", "P", "Entronque lateral", "más adelante un camino se une por la derecha", "Vigilar a los vehículos que salen del camino lateral.", us("side-road"))
S("entronque-t", "P", "Entronque en T", "el camino termina más adelante y hay que girar a la izquierda o a la derecha",
  "Reducir la velocidad y prepararse para detenerse o girar.", us("t-intersection"))
S("glorieta-p", "P", "Glorieta", "más adelante hay una glorieta", "Reducir la velocidad y ceder el paso a los vehículos que ya circulan en la glorieta.",
  us("roundabout"))
S("semaforo-p", "P", "Semáforo", "más adelante hay un semáforo", "Estar preparado para detenerse.", us("signal-ahead"))
S("alto-proximo", "P", "Alto próximo", "más adelante hay una señal de ALTO", "Reducir la velocidad y prepararse para detenerse por completo.", us("stop-ahead"))
S("superficie-derrapante", "P", "Superficie derrapante", "el camino puede estar resbaloso, sobre todo cuando está mojado",
  "Reducir la velocidad y evitar frenar o girar de golpe.", us("slippery"))
S("peatones-p", "P", "Peatones", "más adelante pueden cruzar peatones", "Reducir la velocidad y ceder el paso a los peatones.", us("pedestrian-crossing"))
S("ciclistas-p", "P", "Ciclistas", "más adelante circulan o cruzan ciclistas", "Vigilar a los ciclistas y rebasarlos dejando una distancia amplia.",
  us("bicycle-crossing"))
S("pendiente", "P", "Pendiente peligrosa", "más adelante hay una bajada pronunciada", "Usar una velocidad baja y el freno de motor.", us("hill"))
S("puente-angosto", "P", "Puente angosto", "el puente de adelante es más angosto que el camino", "Reducir la velocidad y verificar que haya espacio antes de entrar.",
  us("narrow-bridge"))
S("estrechamiento", "P", "Estrechamiento del camino", "el camino se hace más angosto por los dos lados", "Reducir la velocidad y vigilar a los que vienen de frente.",
  narrows)
S("cruce-ferrocarril", "P", "Cruce de ferrocarril", "más adelante hay un cruce con las vías del tren", "Reducir la velocidad, mirar y escuchar; detenerse si viene un tren.",
  train)
S("zona-escolar", "P", "Zona escolar", "hay una escuela cerca y pueden cruzar niñas y niños", "Bajar la velocidad y estar preparado para detenerse.", school)
S("reductor", "P", "Reductor de velocidad (tope)", "más adelante hay un tope en el camino", "Reducir mucho la velocidad antes del tope.", tope)
S("ganado", "P", "Ganado", "pueden cruzar animales de granja", "Reducir la velocidad y vigilar los bordes del camino.", cattle)

# ---------------------------------------------------------------- R: restrictivas
S("alto", "R", "ALTO", "es obligatorio detenerse por completo", "Detenerse por completo antes de la raya de alto y avanzar solo cuando el paso esté libre.", alto)
S("ceda-el-paso", "R", "Ceda el paso", "hay que ceder el paso a los vehículos de la otra vía", "Reducir la velocidad, detenerse si es necesario y ceder el paso.", ceda)
for v in (20, 30, 40, 50, 60, 80, 100, 110):
    S("velocidad-%d" % v, "R", "Velocidad máxima %d km/h" % v, "no se puede circular a más de %d km/h" % v,
      "No pasar de %d km/h y bajar más la velocidad si las condiciones lo exigen." % v, speed(v))
S("prohibido-estacionarse", "R", "Prohibido estacionarse", "no se puede dejar el vehículo estacionado", "No estacionar; buscar un lugar permitido.", no_park)
S("estacionamiento-permitido", "R", "Estacionamiento permitido", "aquí se permite estacionarse", "Estacionar respetando el horario o las indicaciones de la placa.",
  park_ok)
S("prohibida-vuelta-izquierda", "R", "Prohibida la vuelta a la izquierda", "no se puede dar vuelta a la izquierda", "Seguir de frente o dar vuelta a la derecha.",
  lambda: turn("left"))
S("prohibida-vuelta-derecha", "R", "Prohibida la vuelta a la derecha", "no se puede dar vuelta a la derecha", "Seguir de frente o dar vuelta a la izquierda.",
  lambda: turn("right"))
S("prohibida-vuelta-u", "R", "Prohibida la vuelta en U", "no se puede dar vuelta en U", "No regresar aquí; buscar un retorno permitido.", lambda: turn("u"))
S("prohibido-seguir-frente", "R", "Prohibido seguir de frente", "no se puede seguir de frente", "Dar vuelta a la izquierda o a la derecha.", lambda: turn("ahead"))
S("prohibido-rebasar", "R", "Prohibido rebasar", "no se puede rebasar a otros vehículos", "Quedarse detrás del vehículo de adelante hasta que termine la prohibición.",
  no_pass)
S("conserve-su-derecha", "R", "Conserve su derecha", "hay que pasar por la derecha del camellón o del obstáculo", "Circular por el lado derecho del camellón.",
  keep_right)
S("doble-circulacion", "R", "Doble circulación", "a partir de aquí se circula en los dos sentidos", "Mantenerse en el carril derecho y no invadir el contrario.",
  two_way)
S("prohibido-camiones", "R", "Prohibido el paso a camiones", "los camiones de carga no pueden entrar", "Si manejas un camión, usar otra ruta.", no_truck)
S("prohibido-bicicletas", "R", "Prohibido el paso a bicicletas", "las bicicletas no pueden entrar", "Si vas en bicicleta, usar otra ruta.", no_bike)
S("prohibido-peatones", "R", "Prohibido el paso a peatones", "los peatones no pueden pasar por aquí", "Si vas a pie, usar otro camino o un puente peatonal.", no_ped)
S("prohibido-claxon", "R", "Prohibido el uso del claxon", "no se puede tocar el claxon", "No usar el claxon, por ejemplo cerca de un hospital.", no_horn)

# ---------------------------------------------------------------- I: informativas
S("destino", "I", "Señal de destino", "indica la dirección hacia ciudades o lugares", "Elegir con tiempo el carril para el destino al que vas.", destino)
S("autopista", "I", "Autopista", "empieza una autopista o un camino de altas especificaciones", "Respetar el límite de velocidad y circular por la derecha.", autopista)
S("hospital", "I", "Hospital", "hay un hospital cerca", "Seguir esta indicación si necesitas un hospital; no hacer ruido innecesario.", hospital)
S("gasolinera", "I", "Gasolinera", "hay una gasolinera cerca", "Seguir esta indicación si necesitas combustible.", gas)
S("estacionamiento", "I", "Estacionamiento", "hay un estacionamiento cerca", "Seguir esta indicación para estacionar.", parking)
S("turistica", "I", "Sitio turístico", "indica un sitio turístico o cultural cercano", "Seguir esta indicación si quieres visitar ese lugar.", tourist)
S("kilometraje", "I", "Señal de kilometraje", "indica el kilómetro del camino en el que estás", "Usarla para decir dónde estás, por ejemplo al pedir ayuda.", km_post)
S("un-sentido", "I", "Un solo sentido", "la calle tiene circulación en un solo sentido, el de la flecha", "Circular solo en el sentido de la flecha.", one_way)

# ---------------------------------------------------------------- O: de obra
S("hombres-trabajando", "O", "Hombres trabajando", "hay personas trabajando en el camino", "Reducir la velocidad y obedecer al personal de la obra.", worker)
S("desviacion", "O", "Desviación", "por obras hay que seguir otro recorrido", "Seguir la desviación indicada con precaución.", detour)

GROUP_NAMES = {"P": "una señal preventiva", "R": "una señal restrictiva", "I": "una señal informativa", "O": "una señal de obra"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='señal de tránsito'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='cuatro señales de la A a la D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- semáforos (en México suele haber verde intermitente antes del amarillo) ----------
LIGHTS = [
    ("rojo", ["on", None, None], "la luz roja", "Detenerse antes de la raya de alto y esperar la luz verde."),
    ("amarillo", [None, "on", None], "la luz amarilla", "Detenerse antes del cruce, salvo que ya estés tan cerca que no puedas frenar con seguridad."),
    ("verde", [None, None, "on"], "la luz verde", "Avanzar si el cruce está libre, cediendo el paso a los peatones al dar vuelta."),
    ("verde-int", [None, None, "flash"], "la luz verde intermitente", "Prepararse para detenerse: la luz está por cambiar a amarilla."),
    ("amarillo-int", [None, "flash", None], "la luz amarilla intermitente", "Reducir la velocidad y cruzar con precaución, cediendo el paso a quien corresponda."),
    ("rojo-int", ["flash", None, None], "la luz roja intermitente", "Hacer alto total y avanzar solo cuando sea seguro, como en una señal de ALTO."),
]


def light_svg(states):
    st = ["on" if s == "flash" else s for s in states]
    fl = "flash" in states
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='semáforo'>%s</svg></div>" % light(st, fl)


# ---------- rayas centrales (amarillas; el auto azul va por el carril derecho hacia arriba) ----------
YL = "#f2c200"
CENTRE = {
    "continua": ("una raya amarilla continua", "S", False),
    "doble": ("una doble raya amarilla continua", "SS", False),
    "discontinua": ("una raya amarilla discontinua", "B", True),
    "mixta-disc": ("una doble raya: discontinua de tu lado y continua del otro", "BS", True),
    "mixta-cont": ("una doble raya: continua de tu lado y discontinua del otro", "SB", False),
}


def centre_svg(kind):
    """pat[0] = la raya de tu lado (derecho), dibujada en x = 104"""
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, YL, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, YL)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='camino visto desde arriba con la raya central'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
