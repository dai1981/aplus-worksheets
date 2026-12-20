# -*- coding: utf-8 -*-
"""
Señales para el test del permiso B (drv.py es), dibujadas en un cuadrado 100 x 100.
Grupos del Catálogo oficial de señales de circulación: peligro, prioridad, prohibición, obligación e indicación.
Se circula por la derecha; en la glorieta se gira en sentido contrario a las agujas del reloj.
  SIGNS[key] : group, name, meaning, action, draw
  sign(key), one(key), board([keys]) como en it_drv_signs.
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import fr_drv_signs as FR
import it_drv_signs as IT
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light

RED, BLU, BLK, WHT, YEL = UK.RED, UK.BLU, UK.BLK, UK.WHT, UK.YEL
ring, blue, tri = UK.ring, UK.blue, UK.tri

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def it(k):
    return IT.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def fr(k):
    return FR.SIGNS[k]["draw"]


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def poblado(end=False):
    g = rect(4, 22, 92, 56, WHT, BLK, 3, 4) + T(50, 56, "VILLANUEVA", 12)
    if end:
        g += path("M12 74L88 26", RED, 6)
    return g


def autopista(end=False, autovia=False):
    g = rect(4, 14, 92, 72, BLU, r=6) + path("M26 82L44 38M74 82L56 38", WHT, 5) + path("M50 82V70M50 60V50", WHT, 3)
    if not autovia:
        g += path("M18 34Q50 18 82 34", WHT, 5)
    if end:
        g += path("M10 80L90 20", RED, 6)
    return g


def zona30():
    return IT.zona30()


def calle_residencial():
    return DE.SIGNS["verkehrsberuhigt"]["draw"]()


# ---------------------------------------------------------------- peligro
S("otros-peligros", "peligro", "Otros peligros", "un peligro que no tiene una señal propia; un panel complementario puede indicar cuál es",
  "Reducir la velocidad y buscar el peligro señalado.", uk("other-danger"))
S("curva-derecha", "peligro", "Curva peligrosa hacia la derecha", "se acerca una curva peligrosa hacia la derecha", "Reducir la velocidad antes de la curva.",
  uk("bend-right"))
S("curvas-peligrosas", "peligro", "Curvas peligrosas, la primera a la izquierda", "hay dos curvas seguidas, la primera hacia la izquierda",
  "Reducir la velocidad a tiempo y circular lo más cerca posible del borde derecho.", uk("double-bend"))
S("perfil-irregular", "peligro", "Perfil irregular", "el pavimento tiene baches, resaltos o hundimientos", "Reducir la velocidad para no perder el control.",
  uk("uneven-road"))
S("estrechamiento", "peligro", "Estrechamiento de calzada", "la calzada se estrecha por los dos lados",
  "Reducir la velocidad y vigilar a los vehículos que vienen de frente.", uk("road-narrows"))
S("pavimento-deslizante", "peligro", "Pavimento deslizante", "la calzada puede estar resbaladiza, sobre todo con lluvia",
  "Reducir la velocidad y evitar frenazos y giros bruscos.", uk("slippery-road"))
S("paso-nivel-barreras", "peligro", "Paso a nivel con barreras", "se acerca un paso a nivel con barreras o semibarreras",
  "Reducir la velocidad y fijarse en las barreras y en las luces rojas.", uk("level-crossing-barrier"))
S("paso-nivel-sin-barreras", "peligro", "Paso a nivel sin barreras", "se acerca un paso a nivel sin barreras",
  "Reducir la velocidad y mirar a ambos lados antes de cruzar las vías.", uk("level-crossing-no-barrier"))
S("ninos", "peligro", "Niños", "pueden cruzar niños, por ejemplo cerca de un colegio", "Reducir la velocidad y estar preparado para detenerse.", uk("children"))
S("peatones", "peligro", "Peatones", "pueden cruzar peatones; suele haber un paso de peatones", "Reducir la velocidad y ceder el paso a los peatones.",
  uk("pedestrians"))
S("animales-libertad", "peligro", "Paso de animales en libertad", "pueden cruzar animales salvajes, sobre todo al amanecer y al anochecer",
  "Reducir la velocidad y vigilar los bordes de la carretera.", it("animali-selvatici"))
S("bajada-pronunciada", "peligro", "Bajada con fuerte pendiente", "se acerca una bajada muy inclinada",
  "Reducir una marcha antes de la bajada y usar el freno motor.", uk("steep-hill-down"))
S("semaforos", "peligro", "Semáforos", "se acerca un cruce regulado por semáforos", "Reducir la velocidad y estar preparado para detenerse.", uk("traffic-signals"))
S("ciclistas", "peligro", "Ciclistas", "pueden cruzar o circular ciclistas", "Vigilar a los ciclistas y adelantarlos con al menos 1,5 m de separación.",
  uk("cycle-route"))
S("obras", "peligro", "Obras", "hay obras en la vía; las señales de obras tienen el fondo amarillo",
  "Reducir la velocidad y vigilar a los trabajadores y a la maquinaria.", fr("travaux"))
S("cruz-san-andres", "peligro", "Situación de un paso a nivel sin barreras (cruz de San Andrés)", "marca el lugar de un paso a nivel sin barreras; el tren tiene prioridad",
  "Detenerse si se acerca un tren y cruzar solo con las vías libres.", DE.andreas)
S("interseccion-giratoria", "peligro", "Intersección con circulación giratoria", "se acerca una glorieta",
  "Reducir la velocidad y prepararse para ceder el paso a los vehículos que ya circulan por la glorieta.", fr("giratoire"))
S("interseccion-prioridad", "peligro", "Intersección con prioridad", "en el próximo cruce tienes prioridad; los que llegan por la vía transversal deben ceder el paso",
  "Seguir con prudencia; la prioridad vale solo en ese cruce.", DE.bar301)

# ---------------------------------------------------------------- prioridad
S("ceda-el-paso", "prioridad", "Ceda el paso", "debes ceder el paso a los vehículos de la vía a la que te aproximas",
  "Reducir la velocidad, detenerse si es necesario y ceder el paso.", DE.give_way)
S("stop", "prioridad", "Detención obligatoria (STOP)", "debes detenerte en la línea y ceder el paso",
  "Detenerse por completo en la línea de detención y después ceder el paso.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("calzada-con-prioridad", "prioridad", "Calzada con prioridad", "circulas por una vía con prioridad en todas las intersecciones siguientes",
  "Seguir con prudencia hasta la señal de fin de prioridad.", DE.priority_road)
S("fin-prioridad", "prioridad", "Fin de prioridad", "la vía deja de tener prioridad", "Volver a aplicar la prioridad de la derecha o las señales que haya.",
  fr("fin-prioritaire"))

# ---------------------------------------------------------------- prohibición
S("circulacion-prohibida", "prohibicion", "Circulación prohibida", "ningún vehículo puede circular en ningún sentido",
  "No entrar; se puede llevar la bicicleta a pie.", lambda: ring())
S("entrada-prohibida", "prohibicion", "Entrada prohibida", "no puedes entrar en esta vía en este sentido", "No entrar y buscar otro recorrido.",
  uk("no-entry"))
S("giro-izquierda-prohibido", "prohibicion", "Giro a la izquierda prohibido", "no puedes girar a la izquierda en el próximo cruce",
  "Seguir recto o girar a la derecha.", uk("no-left-turn"))
S("media-vuelta-prohibida", "prohibicion", "Media vuelta prohibida", "no puedes cambiar de sentido", "No dar media vuelta; buscar un lugar donde esté permitido.",
  uk("no-u-turn"))
S("adelantamiento-prohibido", "prohibicion", "Adelantamiento prohibido", "no puedes adelantar a vehículos de motor, salvo a los de dos ruedas",
  "Quedarse detrás del vehículo de delante hasta el final de la prohibición.", DE.SIGNS["ueberholverbot"]["draw"])
S("peatones-prohibido", "prohibicion", "Entrada prohibida a peatones", "los peatones no pueden pasar", "Si vas a pie, tomar otro camino.", uk("no-pedestrians"))
S("ciclos-prohibido", "prohibicion", "Entrada prohibida a ciclos", "las bicicletas no pueden circular por aquí", "Si vas en bicicleta, bajarse y llevarla a pie.",
  uk("no-cycling"))
for v in (20, 30, 40, 50, 60, 70, 80, 90, 100, 120):
    S("velocidad-%d" % v, "prohibicion", "Velocidad máxima %d km/h" % v, "no puedes superar los %d km/h" % v,
      "No superar los %d km/h y adaptar la velocidad a las condiciones." % v, speed(v))
S("estacionamiento-prohibido", "prohibicion", "Estacionamiento prohibido", "está prohibido estacionar, pero la parada está permitida",
  "No dejar el vehículo estacionado; se puede parar brevemente para que suba o baje alguien.", uk("no-waiting"))
S("parada-estacionamiento-prohibido", "prohibicion", "Parada y estacionamiento prohibido", "están prohibidas la parada y el estacionamiento",
  "No detenerse, ni siquiera para que baje un pasajero.", uk("no-stopping"))
S("fin-prohibiciones", "prohibicion", "Fin de prohibiciones", "terminan todas las prohibiciones señaladas antes (velocidad, adelantamiento)",
  "Volver a las normas generales, por ejemplo 90 km/h en una carretera convencional.", DE.end_all)
S("fin-velocidad-70", "prohibicion", "Fin de la limitación de velocidad (70 km/h)", "termina el límite de 70 km/h",
  "Volver al límite genérico de esa vía.", lambda: IT.end_speed(70))
S("zona-30", "prohibicion", "Zona 30", "en toda la zona la velocidad máxima es 30 km/h",
  "No superar los 30 km/h en toda la zona y vigilar a peatones y ciclistas.", zona30)

# ---------------------------------------------------------------- obligación
S("sentido-derecha", "obligacion", "Sentido obligatorio a la derecha", "debes girar a la derecha en el próximo cruce", "Girar a la derecha en el próximo cruce.",
  fr("tourner-droite"))
S("sentido-recto", "obligacion", "Única dirección permitida: recto", "debes seguir recto en el próximo cruce", "Seguir recto, sin girar.", uk("ahead-only"))
S("paso-obligatorio-derecha", "obligacion", "Paso obligatorio por la derecha", "debes pasar por la derecha del obstáculo o del refugio",
  "Pasar por la derecha de la señal.", fr("contournement-droite"))
S("sentido-giratorio", "obligacion", "Intersección de sentido giratorio obligatorio", "debes girar alrededor de la isleta central en sentido contrario a las agujas del reloj",
  "Girar en sentido contrario a las agujas del reloj y salir con el intermitente derecho.", it("rotatoria"))
S("via-ciclos", "obligacion", "Vía reservada para ciclos", "este carril o esta vía están reservados a las bicicletas",
  "No circular ni estacionar con el coche en la vía ciclista.", DE.SIGNS["radweg"]["draw"])

# ---------------------------------------------------------------- indicación
S("aparcamiento", "indicacion", "Estacionamiento", "aquí hay una zona de estacionamiento", "Estacionar aquí respetando las normas indicadas.", DE.p_sign)
S("sentido-unico", "indicacion", "Calzada de sentido único", "la vía es de sentido único en la dirección de la flecha",
  "Circular solo en el sentido de la flecha.", fr("sens-unique"))
S("calzada-sin-salida", "indicacion", "Calzada sin salida", "la vía no tiene salida", "Entrar solo si hay que ir a esa calle.", DE.dead_end)
S("paso-peatones", "indicacion", "Situación de un paso para peatones", "aquí hay un paso de peatones",
  "Reducir la velocidad y dejar pasar a los peatones que cruzan o van a cruzar.", DE.crossing350)
S("calle-residencial", "indicacion", "Calle residencial", "empieza una zona en la que los peatones pueden usar toda la calzada y la velocidad máxima es 20 km/h",
  "Circular muy despacio (20 km/h como máximo) y ceder el paso a los peatones.", calle_residencial)
S("autopista", "indicacion", "Autopista", "empieza una autopista", "Aplicar las normas de la autopista, por ejemplo 120 km/h como máximo para un turismo.",
  autopista)
S("fin-autopista", "indicacion", "Fin de autopista", "termina la autopista", "Volver a las normas de la vía normal, con límites más bajos.", lambda: autopista(True))
S("autovia", "indicacion", "Autovía", "empieza una autovía", "Aplicar las normas de la autovía: 120 km/h como máximo y 60 km/h como mínimo.",
  lambda: autopista(False, True))
S("entrada-poblado", "indicacion", "Entrada a poblado", "entras en un poblado; desde aquí rigen los límites de las vías urbanas",
  "Reducir la velocidad: 50 km/h como máximo, o menos según la vía (30 km/h si hay un solo carril por sentido).", poblado)
S("fin-poblado", "indicacion", "Fin de poblado", "sales del poblado; vuelven a regir los límites de las vías interurbanas",
  "Aplicar los límites de fuera de poblado, por ejemplo 90 km/h en una carretera convencional.", lambda: poblado(True))

GROUP_NAMES = {"peligro": "una señal de advertencia de peligro", "prioridad": "una señal de prioridad", "prohibicion": "una señal de prohibición",
               "obligacion": "una señal de obligación", "indicacion": "una señal de indicación"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Señal de tráfico'>%s</svg></div>" % (size, sign(key))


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


# ---------- semáforos (en España no hay fase rojo y amarillo) ----------
LIGHTS = [
    ("rojo", ["on", None, None], "la luz roja", "Detenerse antes de la línea de detención y esperar a la luz verde."),
    ("amarillo", [None, "on", None], "la luz amarilla fija", "Detenerse, salvo si se está tan cerca que no se puede parar con seguridad."),
    ("verde", [None, None, "on"], "la luz verde", "Pasar si la vía está libre, cediendo el paso a los peatones al girar."),
]


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='semáforo'>%s</svg></div>" % light(states, flash)


# ---------- marcas viales (se circula por la derecha, hacia arriba) ----------
CENTRE = {
    "continua": ("una línea continua", "S", False),
    "doble": ("una línea doble continua", "SS", False),
    "discontinua": ("una línea discontinua", "B", True),
    "mixta-disc": ("una línea doble, discontinua en tu lado", "BS", True),
    "mixta-cont": ("una línea doble, continua en tu lado", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='calzada vista desde arriba con la marca vial en el centro'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
