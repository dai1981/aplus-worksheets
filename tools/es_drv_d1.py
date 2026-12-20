# -*- coding: utf-8 -*-
"""Test DGT permiso B, parte 1: señales de peligro, prioridad, prohibición, obligación, indicación, semáforos, agentes y marcas viales (drv.py es senales)."""
import drv
import es_drv_signs as S
import es_drv_q as Q
from sci_common import item
from us_dmv import near

PELIGRO, PRIO = S.keys("peligro"), S.keys("prioridad")
PROH, OBL, IND = S.keys("prohibicion"), S.keys("obligacion"), S.keys("indicacion")
ALL = list(S.SIGNS)
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def U(*a, **k):
    return drv.U("es", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "Conduces un turismo.", "Llevas a dos pasajeros.", "Conduces un coche prestado.", "Haces una práctica con tu profesor de autoescuela.",
       "Haces una práctica con tu profesora de autoescuela.", "Vas al trabajo.", "Vuelves de vacaciones."]
GENP = ["", "Conduces un turismo.", "Llevas a dos pasajeros.", "Conduces un coche prestado.", "Vas al trabajo.", "Vuelves de vacaciones.",
        "Vas a ver a unos amigos."]
WX = ["", "Es de noche.", "Llueve.", "Hay niebla.", "Es muy temprano.", "El sol está bajo y deslumbra."]


# ---------- velocidad: multa y puntos (Ley sobre Tráfico, cuadro de sanciones por exceso de velocidad) ----------
def speed_pen(lim, over):
    """(multa en euros, puntos, delito)"""
    steps = (20, 30, 40, 50) if lim <= 50 else (30, 50, 60, 70)
    if over <= steps[0]:
        f, p = 100, 0
    elif over <= steps[1]:
        f, p = 300, 2
    elif over <= steps[2]:
        f, p = 400, 4
    elif over <= steps[3]:
        f, p = 500, 6
    else:
        f, p = 600, 6
    delito = over > (60 if lim <= 50 else 80)
    return f, p, delito


def pts(p):
    return "ningún punto" if p == 0 else ("1 punto" if p == 1 else "%d puntos" % p)


def eur(x):
    return ("%d" % x if x < 1000 else "%d.%03d" % (x // 1000, x % 1000)) + " €"


# ================================================================ señales de peligro
PEL_QA = [
    ("¿Qué forma tienen las señales de advertencia de peligro?", "Un triángulo con el vértice hacia arriba y el borde rojo",
     ["Un círculo con el borde rojo", "Un triángulo con el vértice hacia abajo", "Un cuadrado con el fondo azul"],
     "Las señales de peligro son triángulos con el vértice hacia arriba, fondo blanco y borde rojo."),
    ("Fuera de poblado, ¿a qué distancia del peligro se colocan normalmente las señales de peligro?", "Entre 150 y 250 metros antes",
     ["Entre 10 y 20 metros antes", "Justo en el lugar del peligro", "A 1 kilómetro como mínimo"],
     "Salvo que un panel complementario indique otra cosa, se colocan entre 150 y 250 metros antes del peligro."),
    ("¿Qué te pide una señal de advertencia de peligro?", "Más atención y adaptar la velocidad", ["Detenerte siempre", "Tocar el claxon",
     "Encender las luces largas"], "Una señal de peligro no prohíbe nada: pide atención y una velocidad adecuada."),
    ("Debajo de una señal de peligro hay un panel complementario «300 m». ¿Qué indica?", "Que el peligro está a unos 300 metros",
     ["Que el peligro dura 300 metros", "Que el límite es 30 km/h", "Que hay que guardar 300 metros de distancia"],
     "El panel de distancia indica a cuántos metros se encuentra el peligro."),
    ("Debajo de una señal de peligro hay un panel con una flecha vertical y «2 km». ¿Qué indica?", "Que el peligro continúa durante unos 2 kilómetros",
     ["Que el peligro empieza dentro de 2 kilómetros", "Que el límite es 20 km/h", "Que hay una salida a 2 kilómetros"],
     "El panel de extensión indica la longitud del tramo peligroso."),
    ("¿Qué haces ante la señal «Niños» cerca de un colegio?", "Reduzco la velocidad y estoy preparado para detenerme",
     ["Toco el claxon para que se aparten los niños", "Acelero para pasar rápido", "Enciendo las luces de emergencia"],
     "Los niños pueden salir entre los coches. Ir despacio permite detenerse a tiempo."),
    ("Un corzo cruza delante de ti. ¿Qué haces?", "Freno con fuerza manteniendo las ruedas rectas", ["Doy un volantazo", "Acelero para pasar antes",
     "Suelto el volante y espero"], "Un volantazo puede llevarte contra un árbol o al carril contrario. Es mejor frenar sin cambiar de trayectoria."),
    ("¿Cuándo cruzan con más frecuencia los animales salvajes?", "Al amanecer y al anochecer", ["A mediodía", "Solo en invierno", "Solo cuando llueve"],
     "El riesgo de atropellar un animal salvaje es mayor al salir y al ponerse el sol."),
    ("¿Qué significa la señal «Pavimento deslizante»?", "Que la calzada puede estar resbaladiza, sobre todo con lluvia",
     ["Que hay un túnel de lavado", "Que las cadenas son obligatorias", "Que está prohibido adelantar"], "Reduce la velocidad y evita frenazos y giros bruscos."),
    ("¿Qué haces antes de una bajada con fuerte pendiente?", "Reduzco una marcha antes de la bajada y uso el freno motor",
     ["Pongo punto muerto para ahorrar", "Freno sin parar hasta abajo", "Meto la marcha más larga"],
     "El freno motor retiene el coche. Frenar sin parar calienta los frenos y los hace menos eficaces."),
    ("¿De qué color es el fondo de las señales de obras?", "Amarillo", ["Blanco", "Azul", "Verde"],
     "Las señales de obras son provisionales: tienen el fondo amarillo y prevalecen sobre las señales fijas."),
    ("¿Qué indica la cruz de San Andrés?", "La situación de un paso a nivel sin barreras; el tren tiene prioridad",
     ["Un cruce en el que tienes prioridad", "Una prohibición de girar", "El fin de todas las prohibiciones"],
     "Ante la cruz de San Andrés te detienes si se acerca un tren y cruzas solo con las vías libres."),
    ("¿Qué haces cuando se encienden las luces rojas intermitentes de un paso a nivel?", "Me detengo: se acerca un tren",
     ["Paso deprisa antes de que bajen las barreras", "Reduzco la velocidad pero sigo", "Toco el claxon y paso"],
     "Las luces rojas intermitentes anuncian la llegada de un tren: es obligatorio detenerse."),
]
PEL_TF = [
    "las señales de peligro son triángulos con el vértice hacia [arriba|abajo|la izquierda|la derecha]",
    "fuera de poblado, una señal de peligro se coloca normalmente entre [150 y 250|10 y 20|500 y 800|1.000 y 2.000] metros antes del peligro",
    "el riesgo de encontrar animales salvajes es mayor [al amanecer y al anochecer|a mediodía|solo en verano|solo en las noches de luna llena]",
    "en un pavimento deslizante hay que evitar [los frenazos y los giros bruscos|reducir la velocidad|llevar el volante con las dos manos|mirar lejos]",
    "antes de una bajada con fuerte pendiente se [reduce una marcha|pone punto muerto|acelera|apaga el motor]",
    "un panel complementario de distancia debajo de una señal de peligro indica [a cuántos metros está el peligro|la velocidad máxima|dónde estacionar|la duración de las obras]",
    "las señales de obras tienen el fondo [amarillo|blanco|azul|verde]",
    "en un paso a nivel, las luces rojas intermitentes anuncian [la llegada de un tren|el fin de las obras|un estacionamiento|una vía con prioridad]",
    "la cruz de San Andrés indica un paso a nivel [sin barreras|con barreras|cerrado para siempre|solo para peatones]",
    "ante un animal en la calzada conviene [frenar fuerte sin cambiar de trayectoria|dar un volantazo|acelerar|cerrar los ojos]",
    "la señal «Intersección con prioridad» indica que en el próximo cruce [tienes prioridad|debes detenerte|debes ceder el paso a la derecha|está prohibido girar]",
    "la señal de peligro «Ciclistas» recuerda que hay que adelantarlos dejando al menos [1,5 metros|50 centímetros|30 centímetros|5 metros] de separación",
    ("una señal de peligro pide más atención", "una señal de peligro obliga siempre a detenerse"),
    ("en un estrechamiento de calzada hay que esperar cruzarse con otro vehículo", "en un estrechamiento de calzada siempre tienes prioridad"),
]

HAZ = [("otros-peligros", "Un peligro sin señal propia"), ("ninos", "Niños que pueden cruzar"), ("animales-libertad", "Animales salvajes"),
       ("pavimento-deslizante", "Una calzada resbaladiza"), ("obras", "Obras en la vía"), ("peatones", "Peatones que pueden cruzar"),
       ("ciclistas", "Ciclistas"), ("paso-nivel-sin-barreras", "Un paso a nivel sin barreras"), ("paso-nivel-barreras", "Un paso a nivel con barreras"),
       ("bajada-pronunciada", "Una bajada muy inclinada"), ("estrechamiento", "Una calzada que se estrecha"), ("perfil-irregular", "Baches o resaltos en la calzada"),
       ("semaforos", "Un semáforo"), ("curva-derecha", "Una curva a la derecha"), ("curvas-peligrosas", "Dos curvas, la primera a la izquierda"),
       ("interseccion-giratoria", "Una glorieta"), ("interseccion-prioridad", "Un cruce en el que tienes prioridad")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "¿De qué peligro te avisa esta señal?", a, w,
                "Señal «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    """tiempo hasta el peligro"""
    d = R.choice([150, 180, 200, 250])
    v = R.choice([50, 60, 70, 80, 90, 100])
    k = R.choice(PELIGRO[:14])
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Unos %d segundos" % s
    w = ["Unos %d segundos" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    f = ("%.1f" % ms).replace(".", ",")
    return item(S.one(k) + "Circulas a %d km/h por una carretera convencional y ves esta señal, colocada a %d m del peligro. "
                "¿En cuánto tiempo, aproximadamente, llegas al peligro si no reduces la velocidad?" % (v, d),
                a, w[:3], "%d km/h ≈ %s m/s (se divide entre 3,6). %d ÷ %s ≈ %d segundos." % (v, f, d, f, s))


def dist_where(R, lv):
    k = R.choice(PELIGRO[:14])
    z = R.choice([None, None, 100, 200, 300, 400, 500, 800])
    if z:
        opts = ["Unos %d metros después de la señal" % x for x in (50, 100, 150, 200, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Debajo de esta señal un panel complementario indica «%d m». ¿Dónde empieza el peligro?" % z,
                    "Unos %d metros después de la señal" % z, opts[:3], "El panel de distancia indica dónde está el peligro: a unos %d m." % z)
    a = "Entre 150 y 250 metros antes del peligro"
    w = ["Unos 20 metros antes del peligro", "Justo en el lugar del peligro", "Unos 2 kilómetros antes del peligro"]
    return item(S.one(k) + "Circulas fuera de poblado. No hay ningún panel complementario. ¿Dónde se coloca normalmente esta señal?",
                a, w, "Fuera de poblado, las señales de peligro se colocan normalmente entre 150 y 250 m antes del peligro.")


# ================================================================ prioridad y prohibición
PRO_QA = [
    ("¿Qué debes hacer ante una señal de STOP?", "Detenerme por completo en la línea y ceder el paso, aunque la vía esté libre",
     ["Detenerme solo si viene un vehículo", "Pasar despacio sin detenerme si está libre", "Tocar el claxon y pasar despacio"],
     "En el STOP la detención es obligatoria: ruedas paradas en la línea de detención y después se cede el paso."),
    ("¿Qué debes hacer ante la señal «Ceda el paso»?", "Ceder el paso y detenerme solo si es necesario", ["Detenerme siempre tres segundos",
     "Acelerar para incorporarme", "Tocar el claxon para avisar"], "En el «Ceda el paso» te detienes solo si se acerca un vehículo por la otra vía."),
    ("¿Qué forma tiene la señal «Ceda el paso»?", "Un triángulo con el vértice hacia abajo", ["Un octógono", "Un triángulo con el vértice hacia arriba",
     "Un cuadrado amarillo"], "Es la única señal con forma de triángulo con el vértice hacia abajo."),
    ("¿Qué indican las señales redondas con el borde rojo?", "Una prohibición", ["Una obligación", "Un peligro", "Una indicación"],
     "Las señales redondas con borde rojo prohíben; las redondas con fondo azul obligan."),
    ("Con la señal «Estacionamiento prohibido», ¿puedes parar para que baje un pasajero?", "Sí, la parada está permitida",
     ["No, también está prohibida la parada", "Sí, pero solo de noche", "No, salvo con las luces de emergencia"],
     "Esta señal prohíbe estacionar, pero permite una parada breve para que suba o baje alguien."),
    ("Con la señal «Parada y estacionamiento prohibido», ¿puedes dejar bajar a un pasajero?", "No, también está prohibida la parada",
     ["Sí, durante un minuto", "Sí, si sigues al volante", "Sí, con las luces de emergencia"], "Esta señal (con un aspa) prohíbe parar y estacionar."),
    ("¿Cuánto dura como máximo una parada?", "Menos de 2 minutos, sin que el conductor abandone el vehículo", ["Hasta 10 minutos", "Hasta 1 hora",
     "No hay ningún límite"], "Parada: inmovilización de menos de 2 minutos sin que el conductor abandone el vehículo. Si dura más o el conductor se va, es estacionamiento."),
    ("¿Qué significa la señal «Fin de prohibiciones»?", "Terminan todas las prohibiciones señaladas antes, como un límite de velocidad o la prohibición de adelantar",
     ["Ya no hay ninguna norma", "Termina la autopista", "Ya no vale la prioridad de la derecha"],
     "Después de esta señal se aplican otra vez las normas generales, por ejemplo 90 km/h en una carretera convencional."),
    ("Con la señal «Adelantamiento prohibido», ¿puedes adelantar a una motocicleta?", "Sí, a los vehículos de dos ruedas sí se puede adelantar",
     ["No, no se puede adelantar a nadie", "Sí, pero solo a más de 90 km/h", "No, salvo de noche"],
     "Esta señal prohíbe adelantar a vehículos de motor, salvo a los de dos ruedas."),
    ("¿Qué indica el cuadrado amarillo con borde blanco?", "Que circulas por una calzada con prioridad", ["Un peligro", "Un estacionamiento", "Una zona 30"],
     "La señal «Calzada con prioridad» da prioridad en todas las intersecciones hasta la señal de fin de prioridad."),
    ("¿Hasta dónde vale la prioridad de la señal «Intersección con prioridad»?", "Solo hasta el próximo cruce", ["Hasta el final del poblado",
     "Durante 10 kilómetros", "Hasta el próximo semáforo"],
     "La señal triangular de intersección con prioridad vale solo para ese cruce; el cuadrado amarillo da prioridad en toda la vía."),
    ("En una zona 30, ¿puedes ir a 40 km/h si la calle está vacía?", "No, el límite de 30 km/h vale en toda la zona", ["Sí, hasta 50 km/h",
     "Sí, de noche", "Sí, en las calles anchas de la zona"], "El límite vale hasta la señal de fin de zona."),
    ("¿Quién puede circular con la señal «Circulación prohibida»?", "Ningún vehículo; un ciclista puede pasar llevando la bicicleta a pie",
     ["Solo los turismos", "Todos, si van despacio", "Solo los camiones"], "La señal prohíbe la circulación de todos los vehículos en ambos sentidos."),
]
PRO_TF = [
    "en el STOP hay que [detenerse siempre|detenerse solo si hay tráfico|reducir la velocidad sin detenerse|detenerse solo de noche]",
    "la señal de STOP es un [octógono|triángulo|círculo|cuadrado]",
    "la señal «Ceda el paso» es un triángulo con el vértice hacia [abajo|arriba|la izquierda|la derecha]",
    "las señales redondas con el borde rojo [prohíben|obligan|avisan de un peligro|indican un servicio]",
    "las señales redondas con el fondo azul [obligan|prohíben|avisan de un peligro|indican un estacionamiento]",
    "la señal «Estacionamiento prohibido» prohíbe [estacionar, pero no parar|parar y estacionar|solo parar|circular]",
    "la señal «Parada y estacionamiento prohibido» prohíbe [parar y estacionar|solo estacionar|adelantar|el paso de peatones]",
    "una parada dura menos de [2 minutos|10 minutos|30 minutos|1 hora] y el conductor no abandona el vehículo",
    "la señal «Calzada con prioridad» es un cuadrado [amarillo con borde blanco|azul con borde rojo|blanco con borde negro|verde]",
    "la señal «Adelantamiento prohibido» permite adelantar a [los vehículos de dos ruedas|los turismos|los camiones|los autobuses]",
    "la señal «Intersección con prioridad» vale [solo para el próximo cruce|en toda la vía|hasta salir del poblado|para los vehículos que vienen por la derecha]",
    "en la señal «Fin de prohibiciones» la franja diagonal es de color [negro o gris|rojo|azul|verde]",
    ("después de la señal «Fin de prohibiciones» vuelven a valer los límites genéricos", "después de la señal «Fin de prohibiciones» ya no hay ningún límite de velocidad"),
    ("el límite de una zona 30 vale hasta la señal de fin de zona", "el límite de una zona 30 vale solo hasta el primer cruce"),
]

LIMS = [30, 50, 60, 70, 80, 90, 100, 120]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    over = R.choice([4, 8, 12, 15, 18, 22, 25, 28, 33, 36, 42, 45, 48, 52, 55, 58, 63, 66, 69, 72, 75, 85, 90])
    if lim + over > 210:
        return None
    v = lim + over
    f, p, delito = speed_pen(lim, over)
    k = R.randrange(4)
    sg = S.one("velocidad-%d" % lim) if lim in (20, 30, 40, 50, 60, 70, 80, 90, 100, 120) else ""
    if k == 0:
        a = "En %d km/h" % over
        w = ["En %d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(sg + "Después de esta señal el radar mide %d km/h (ya descontado el margen). ¿En cuánto superas el límite?" % v, a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        a = pts(p)[:1].upper() + pts(p)[1:]
        w = [x for x in ["Ningún punto", "2 puntos", "4 puntos", "6 puntos", "8 puntos", "12 puntos"] if x != a]
        R.shuffle(w)
        steps = "20, 30, 40 y 50" if lim <= 50 else "30, 50, 60 y 70"
        return item(sg + "Circulas a %d km/h (velocidad medida) donde esta señal limita la velocidad a %d km/h. ¿Cuántos puntos pierdes?" % (v, lim), a, w[:3],
                    "Con un límite de %d km/h, los escalones están en %s km/h de exceso: 0, 2, 4, 6 y 6 puntos. Aquí, %d km/h de más: %s."
                    % (lim, steps, over, pts(p)))
    if k == 2:
        a = "%s y %s" % (eur(f), pts(p))
        cands = ["%s y %s" % (eur(x), pts(y)) for x, y in ((100, 0), (300, 2), (400, 4), (500, 6), (600, 6), (200, 4), (1000, 6))]
        w = pick3(R, cands, a)
        return item(sg + "El límite es %d km/h y circulas a %d km/h (velocidad medida). ¿Qué sanción te corresponde?" % (lim, v), a, w,
                    "Exceso de %d km/h sobre %d km/h: %s. Si pagas en 20 días naturales, la multa se reduce a la mitad (los puntos no)."
                    % (over, lim, a))
    if delito:
        a = "Sí, es un delito contra la seguridad vial"
    else:
        a = "No, es una infracción administrativa"
    w = [x for x in ["Sí, es un delito contra la seguridad vial", "No, es una infracción administrativa",
                     "Solo si es de noche", "Solo si es la segunda vez"] if x != a]
    return item("Superas en %d km/h un límite de %d km/h en %s. ¿Cometes un delito?" % (over, lim, "una vía urbana" if lim <= 50 else "una vía interurbana"),
                a, w, "Es delito superar el límite en más de 60 km/h en vía urbana o en más de 80 km/h en vía interurbana. Aquí: %d km/h de más." % over)


STAT = [("parada-estacionamiento-prohibido", "Parada y estacionamiento prohibido"), ("estacionamiento-prohibido", "Estacionamiento prohibido")]
WANT = [("dejar bajar a un pasajero", "parada"), ("recoger a un niño que te espera en la acera", "parada"),
        ("descargar unas cajas sin alejarte del coche, en un minuto", "parada"), ("dejar el coche una hora para hacer la compra", "estac"),
        ("ir a comprar el pan dejando el coche", "estac"), ("dejar el coche toda la noche", "estac"),
        ("meter una maleta en el maletero sin alejarte del coche", "parada")]


def halt_scene(R, lv):
    key, nm = R.choice(STAT)
    want, x = R.choice(WANT)
    if key == "parada-estacionamiento-prohibido":
        a, why = "No", "Esta señal prohíbe parar y estacionar: no puedes detenerte ni un momento."
    elif x == "parada":
        a, why = "Sí", "Es una parada de menos de 2 minutos sin dejar el vehículo. La señal prohíbe estacionar, no parar."
    else:
        a, why = "No", "Dejar el coche y alejarse es estacionar. La señal lo prohíbe."
    w = {"Sí": ["No", "Solo con las luces de emergencia encendidas", "Solo con un tique de la zona azul"],
         "No": ["Sí", "Solo con las luces de emergencia encendidas", "Solo con un tique de la zona azul"]}[a]
    return item(S.one(key) + "Hay esta señal. Quieres %s. ¿Está permitido?" % want, a, w, why)


ROUND = [("llegas a la entrada de la glorieta", "Ceder el paso a los vehículos que ya circulan por la glorieta"),
         ("quieres tomar la primera salida", "Circular por el carril exterior y poner el intermitente derecho"),
         ("quieres tomar una salida más adelante", "Pasar al carril exterior con tiempo y poner el intermitente derecho antes de tu salida"),
         ("quieres volver por donde has venido", "Dar la vuelta dejando la isleta a tu izquierda y salir por el carril exterior")]


def roundabout(R, lv):
    i = R.randrange(len(ROUND))
    want, a = ROUND[i]
    w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ["Pasar antes que los vehículos que ya circulan por la glorieta",
                                                       "Girar en el sentido de las agujas del reloj alrededor de la isleta"], a)
    return item(S.one("sentido-giratorio") + "Llegas a una glorieta con esta señal y con un «Ceda el paso» en la entrada. Tú %s. ¿Qué haces?" % want,
                a, w, "Los vehículos que ya circulan por la glorieta tienen prioridad. Se gira en sentido contrario a las agujas del reloj "
                      "y se sale desde el carril exterior, con el intermitente derecho.")


# ================================================================ obligación, indicación y límites
IND_QA = [
    ("¿Cuál es la velocidad máxima de un turismo en autopista y autovía?", "120 km/h", ["100 km/h", "130 km/h", "110 km/h"],
     "En autopistas y autovías el límite genérico para turismos y motocicletas es 120 km/h."),
    ("¿Cuál es la velocidad máxima de un turismo en una carretera convencional?", "90 km/h", ["100 km/h", "80 km/h", "110 km/h"],
     "En carreteras convencionales el límite genérico para turismos y motocicletas es 90 km/h."),
    ("¿Cuál es la velocidad mínima en autopista y autovía?", "60 km/h", ["40 km/h", "80 km/h", "No hay velocidad mínima"],
     "No se puede circular a menos de la mitad del límite genérico: en autopista y autovía, 60 km/h."),
    ("¿Cuál es el límite en una calle de un solo carril por sentido dentro de poblado, si no hay señal?", "30 km/h", ["50 km/h", "20 km/h", "40 km/h"],
     "En vías urbanas: 20 km/h si calzada y acera están al mismo nivel, 30 km/h con un carril por sentido y 50 km/h con dos o más carriles por sentido."),
    ("¿Cuál es el límite en una calle de plataforma única (calzada y acera al mismo nivel)?", "20 km/h", ["30 km/h", "10 km/h", "50 km/h"],
     "En las calles de plataforma única el límite es 20 km/h."),
    ("¿Cuál es el límite en una vía urbana con dos o más carriles por sentido, si no hay señal?", "50 km/h", ["30 km/h", "60 km/h", "70 km/h"],
     "Con dos o más carriles por sentido, el límite genérico urbano es 50 km/h."),
    ("¿Quién no puede circular por una autopista?", "Los peatones, las bicicletas y los ciclomotores", ["Los turismos con remolque", "Los autobuses",
     "Las autocaravanas"], "La autopista está prohibida a peatones, bicicletas, ciclomotores y vehículos que no alcanzan la velocidad mínima."),
    ("¿De qué color es el fondo de los carteles de orientación de autopistas y autovías?", "Azul", ["Verde", "Blanco", "Marrón"],
     "Azul: autopistas y autovías. Blanco: carreteras convencionales. Marrón: lugares turísticos. Amarillo: obras y situaciones provisionales."),
    ("¿Qué significa un cartel con el fondo amarillo?", "Una señalización provisional, por ejemplo obras o un desvío", ["Una vía con prioridad",
     "Un lugar turístico", "Una autopista de peaje"], "La señalización provisional tiene el fondo amarillo y prevalece sobre la fija."),
    ("¿Para qué sirve un panel complementario?", "Completa o precisa la señal que está encima", ["Anula siempre la señal", "Es solo para peatones",
     "Es publicidad"], "Un panel complementario indica, por ejemplo, una distancia, un horario, los días o los vehículos afectados."),
    ("¿Qué haces ante un paso de peatones si un peatón va a cruzar?", "Me detengo y le dejo cruzar", ["Toco el claxon y sigo",
     "Acelero para pasar antes", "Reduzco solo si ya está en el centro"], "Los peatones tienen prioridad en los pasos señalizados."),
    ("¿Qué velocidad máxima hay en una calle residencial?", "20 km/h", ["30 km/h", "40 km/h", "50 km/h"],
     "En la calle residencial los peatones pueden usar toda la calzada; los vehículos no pasan de 20 km/h y les ceden el paso."),
    ("¿Qué indica la señal azul cuadrada con una flecha blanca hacia arriba?", "Que la calzada es de sentido único", ["Que hay que seguir recto",
     "Que empieza una autopista", "Que la vía tiene prioridad"], "La señal «Calzada de sentido único» indica que se circula en un solo sentido, el de la flecha."),
    ("¿Qué indica la señal de entrada a poblado?", "Que empiezan las normas de las vías urbanas, como sus límites de velocidad",
     ["Que se puede tocar el claxon", "Que empieza una autovía", "Que termina la zona 30"],
     "Desde la señal de entrada a poblado rigen los límites urbanos aunque todavía no se vean casas."),
]
IND_TF = [
    "en autopistas y autovías el límite para turismos es [120|100|130|110] km/h",
    "en carreteras convencionales el límite para turismos es [90|100|80|110] km/h",
    "en autopistas y autovías la velocidad mínima es [60|40|80|30] km/h",
    "en una vía urbana con un solo carril por sentido el límite es [30|50|20|40] km/h",
    "en una vía urbana de plataforma única el límite es [20|30|10|50] km/h",
    "en una vía urbana con dos o más carriles por sentido el límite es [50|30|60|70] km/h",
    "los carteles de orientación de autopistas y autovías tienen el fondo [azul|verde|blanco|marrón]",
    "los carteles de orientación de las carreteras convencionales tienen el fondo [blanco|azul|amarillo|rojo]",
    "los lugares de interés turístico se indican con el fondo [marrón|azul|verde|rojo]",
    "un panel complementario [precisa la señal que está encima|anula la señal|sustituye a un semáforo|es solo para peatones]",
    "la autopista está prohibida [a peatones, bicicletas y ciclomotores|a los turismos con remolque|a los autobuses|a las autocaravanas]",
    "en una calle residencial el límite es [20|30|40|10] km/h",
    ("los límites urbanos empiezan en la señal de entrada a poblado", "los límites urbanos empiezan en las primeras casas"),
    ("la señalización provisional amarilla prevalece sobre la fija", "la señalización provisional amarilla es solo un consejo"),
]

HORAS = [("laborables de 9 a 20 h", (0, 5), (9, 20)), ("de lunes a viernes de 8 a 14 h", (0, 4), (8, 14)), ("de lunes a sábado de 9 a 21 h", (0, 5), (9, 21)),
         ("de lunes a viernes de 7 a 19 h", (0, 4), (7, 19)), ("todos los días de 0 a 24 h", (0, 6), (0, 24))]


def panel(R, lv):
    txt, (d0, d1), (h0, h1) = R.choice(HORAS)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 13, 15, 17, 18, 19, 20, 21, 22, 23])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "No, en este momento la prohibición está vigente" if on else "Sí, a esta hora la prohibición no está vigente"
    w = [x for x in ["No, en este momento la prohibición está vigente", "Sí, a esta hora la prohibición no está vigente",
                     "Sí, pero solo con un tique de la zona azul", "No, la prohibición vale a cualquier hora"] if x != a]
    return item(S.one("estacionamiento-prohibido") + "Debajo de esta señal un panel indica «%s». Es %s y son las %d:%02d. ¿Puedes dejar el coche estacionado una hora?"
                % (txt, DIAS[d], h, m), a, w,
                "El panel limita la prohibición a ese horario (los días laborables van de lunes a sábado). El %s a las %d:%02d está %s."
                % (DIAS[d], h, m, "dentro de ese horario" if on else "fuera de ese horario"))


ROADS = [("por una autopista", "120 km/h"), ("por una autovía", "120 km/h"), ("por una carretera convencional", "90 km/h"),
         ("por una calle con un solo carril por sentido", "30 km/h"), ("por una calle de plataforma única", "20 km/h"),
         ("por una avenida con dos carriles por sentido", "50 km/h"), ("por una calle residencial", "20 km/h")]


def via_limit(R, lv):
    road, a = R.choice(ROADS)
    w = pick3(R, ["20 km/h", "30 km/h", "50 km/h", "80 km/h", "90 km/h", "100 km/h", "120 km/h", "130 km/h"], a)
    cond = R.choice(["No hay ninguna señal de velocidad.", "No hay señales y el asfalto está seco.", "No hay señales y llueve un poco."])
    return item("Conduces un turismo %s. %s ¿Cuál es la velocidad máxima?" % (road, cond), a, w,
                "Límites genéricos para turismos: autopista y autovía 120, carretera convencional 90; en poblado 50 con dos o más carriles por sentido, "
                "30 con un carril por sentido y 20 en plataforma única o calle residencial. Con lluvia hay que adaptar la velocidad, pero el límite genérico no cambia. Aquí: %s." % a)


DIR = [("por una autopista o una autovía", "Azul"), ("por una carretera convencional", "Blanco"), ("hacia un castillo que se puede visitar", "Marrón"),
       ("por un desvío durante unas obras", "Amarillo")]


def direction(R, lv):
    wo, a = R.choice(DIR)
    w = pick3(R, ["Azul", "Blanco", "Marrón", "Amarillo", "Verde", "Rojo"], a)
    return item("En España, ¿de qué color es el fondo de un cartel de orientación que indica la dirección %s?" % wo, a, w,
                "Azul: autopistas y autovías. Blanco: carreteras convencionales. Marrón: lugares turísticos. Amarillo: señalización provisional.")


ZONE = [("entrada-poblado", "50 km/h como máximo, o menos según el número de carriles"), ("zona-30", "30 km/h como máximo en toda la zona"),
        ("autovia", "120 km/h como máximo y 60 km/h como mínimo"), ("autopista", "120 km/h como máximo y 60 km/h como mínimo"),
        ("fin-poblado", "90 km/h como máximo en una carretera convencional"), ("calle-residencial", "20 km/h como máximo y prioridad a los peatones")]


def zone_speed(R, lv):
    k, a = R.choice(ZONE)
    w = pick3(R, [x[1] for x in ZONE if x[1] != a] + ["70 km/h como máximo en todos los casos"], a)
    return item(S.one(k) + "Conduces un turismo sin remolque y el asfalto está seco. ¿Qué límite rige después de esta señal, si no hay otras indicaciones?",
                a, w, "Después de la señal «%s»: %s." % (S.SIGNS[k]["name"], a))


PLAZAS = [("líneas azules", "Estacionamiento con limitación horaria, normalmente de pago (zona azul)"),
          ("líneas blancas", "Estacionamiento libre, salvo otra señal"),
          ("una línea amarilla continua en el bordillo", "Prohibido parar y estacionar"),
          ("una línea amarilla discontinua en el bordillo", "Prohibido estacionar, pero se puede parar"),
          ("una línea amarilla en zigzag", "Prohibido estacionar, por ejemplo en una parada de autobús")]


def plazas(R, lv):
    s, a = R.choice(PLAZAS)
    w = pick3(R, [x[1] for x in PLAZAS if x[1] != a], a)
    return item("Junto a la acera ves %s. ¿Qué significa normalmente?" % s, a, w,
                "Azul: estacionamiento limitado. Blanco: libre. Amarillo continuo: prohibido parar y estacionar. Amarillo discontinuo: prohibido estacionar. "
                "Zigzag amarillo: prohibido estacionar en esa zona.")


# ================================================================ semáforos, agentes y marcas viales
MARK_QA = [
    ("¿Qué significa la luz amarilla fija del semáforo?", "Detenerse, salvo si se está tan cerca que no se puede parar con seguridad",
     ["Acelerar para pasar antes del rojo", "Que va a encenderse el verde", "Que solo pueden pasar los que giran"],
     "Con la luz amarilla fija hay que detenerse, salvo cuando se está tan cerca del cruce que no se puede hacer con seguridad."),
    ("¿Qué significa una luz amarilla intermitente?", "Extremar la precaución y respetar las normas de prioridad", ["Tienes siempre prioridad",
     "Hay que detenerse siempre", "Va a encenderse el rojo"],
     "La luz amarilla intermitente pide precaución. El paso se regula por las señales o por la prioridad de la derecha."),
    ("¿Qué significa una flecha verde encendida al lado de la luz roja?", "Puedes ir en la dirección de la flecha, con precaución",
     ["Debes detenerte como con el rojo", "Solo pueden pasar los autobuses", "Puedes ir en todas las direcciones"],
     "La flecha verde permite pasar en la dirección indicada aunque las otras luces estén en rojo."),
    ("¿En qué orden se encienden las luces del semáforo en España?", "Verde, amarillo, rojo y otra vez verde", ["Verde, amarillo, rojo, rojo y amarillo, verde",
     "Rojo, verde, amarillo, rojo", "Verde, rojo, amarillo, verde"], "En España no hay fase de rojo y amarillo a la vez: después del rojo se enciende el verde."),
    ("¿Qué se obedece primero?", "Al agente, después la señalización circunstancial, los semáforos, las señales verticales y las marcas viales",
     ["Los semáforos antes que al agente", "Las marcas viales antes que las señales", "La prioridad de la derecha antes que nada"],
     "Orden de prioridad: agentes, señalización circunstancial (por ejemplo, obras), semáforos, señales verticales y, por último, marcas viales."),
    ("Un agente levanta el brazo verticalmente. ¿Qué haces?", "Me detengo, salvo si ya estoy dentro del cruce", ["Paso", "Giro solo a la derecha",
     "Cambio de sentido"], "El brazo levantado verticalmente obliga a detenerse a quienes se acercan; quien ya está en el cruce debe dejarlo libre."),
    ("Un agente está de frente a ti con los brazos extendidos horizontalmente. ¿Qué haces?", "Me detengo", ["Paso", "Toco el claxon",
     "Paso por la derecha del agente"], "Quien llega de frente o por detrás del agente debe detenerse; quien llega por los lados puede pasar."),
    ("¿Puedes cruzar una línea continua para adelantar a un turismo?", "No", ["Sí, si no viene nadie", "Sí, de noche", "Sí, si el turismo va despacio"],
     "La línea continua no se puede cruzar ni pisar. Solo se permite cruzarla para adelantar a ciclistas cuando hay visibilidad y no hay peligro."),
    ("¿Qué prevalece, una marca vial amarilla de obras o una blanca?", "La amarilla, porque es provisional", ["La blanca, porque es fija",
     "Las dos valen igual", "Ninguna de las dos"], "Las marcas amarillas de obras son provisionales y prevalecen sobre las blancas."),
    ("¿Se puede circular o parar sobre un cebreado (franjas oblicuas)?", "No, no se debe usar", ["Sí, para estacionar", "Sí, para adelantar", "Sí, de noche"],
     "El cebreado marca una zona por la que no se debe circular, ni parar, ni estacionar."),
    ("¿Dónde te detienes en un STOP?", "En la línea de detención, una línea blanca continua", ["En el centro del cruce", "Sobre el paso de peatones",
     "Donde quiera antes de la señal"], "En el STOP la línea de detención es continua; en el «Ceda el paso» es discontinua."),
    ("¿Qué indican las flechas de retorno pintadas en la calzada?", "Que hay que volver al carril derecho porque se acerca una línea continua",
     ["Que hay que girar en el próximo cruce", "Que hay un estacionamiento", "Que el límite sube"], "Las flechas de retorno piden volver al propio carril."),
    ("¿Qué indica la flecha amarilla intermitente de un semáforo?", "Que puedes girar en esa dirección con precaución, cediendo el paso a los peatones",
     ["Que debes detenerte siempre", "Que tienes prioridad sobre los peatones", "Que el semáforo está averiado"],
     "La flecha amarilla intermitente permite girar con precaución; los peatones que cruzan tienen prioridad."),
]
MARK_TF = [
    "en España, después de la luz roja se enciende directamente la luz [verde|amarilla|roja y amarilla|amarilla intermitente]",
    "con la luz amarilla fija hay que [detenerse si se puede hacer con seguridad|acelerar|tocar el claxon|estacionar]",
    "la luz amarilla intermitente pide [precaución|siempre detenerse|prioridad para ti|una velocidad más alta]",
    "la flecha verde encendida permite pasar [en la dirección de la flecha|en todas las direcciones|solo recto|solo después del rojo]",
    "las indicaciones del agente prevalecen [sobre todas las demás señales|solo sobre las marcas viales|después de los semáforos|después de la prioridad de la derecha]",
    "el brazo levantado verticalmente del agente significa [detención para quien se acerca|paso libre para todos|giro a la derecha|acelerar]",
    "una línea continua [no se puede cruzar ni pisar|se puede cruzar para adelantar a un camión|se puede pisar|se cruza de noche]",
    "una línea discontinua [se puede cruzar si no hay peligro|no se puede cruzar nunca|indica un estacionamiento|es solo para autobuses]",
    "las marcas viales amarillas de obras [prevalecen sobre las blancas|valen solo de noche|son un consejo|valen solo para camiones]",
    "en el STOP la línea de detención es [continua|discontinua|amarilla|en zigzag]",
    "en el «Ceda el paso» la línea de detención es [discontinua|continua|amarilla|en zigzag]",
    "la línea continua se puede cruzar para adelantar a [ciclistas, si hay visibilidad y no hay peligro|un tractor|un camión lento|cualquier vehículo si no viene nadie]",
    ("no se debe circular ni parar sobre un cebreado", "el cebreado sirve para una parada breve"),
    ("las flechas de retorno piden volver al propio carril", "las flechas de retorno permiten adelantar siempre"),
]

AGENT = [("levanta el brazo verticalmente", "Detenerme antes del cruce", "El brazo levantado verticalmente obliga a detenerse a quienes se acercan, salvo a los que ya están en el cruce."),
         ("tiene los brazos extendidos horizontalmente y tú llegas de frente", "Detenerme", "De frente o por detrás del agente: detención."),
         ("tiene los brazos extendidos horizontalmente y tú llegas por su espalda", "Detenerme", "De frente o por detrás del agente: detención."),
         ("tiene los brazos extendidos horizontalmente y tú llegas por su lado", "Pasar si la vía está libre", "Quien llega por los lados del agente puede pasar."),
         ("te hace una señal con la mano para que avances", "Pasar con precaución", "La señal del agente te permite pasar, aunque el semáforo esté en rojo.")]


def agent(R, lv):
    pose, a, why = R.choice(AGENT)
    sem = R.choice(["", " El semáforo está en verde.", " El semáforo está en rojo.", " En tu vía hay un STOP.", " Circulas por una calzada con prioridad."])
    same = {"Detenerme": "Detenerme antes del cruce", "Detenerme antes del cruce": "Detenerme",
            "Pasar si la vía está libre": "Pasar con precaución", "Pasar con precaución": "Pasar si la vía está libre"}
    w = pick3(R, [x for x in ["Detenerme antes del cruce", "Detenerme", "Pasar si la vía está libre", "Seguir solo el semáforo", "Pasar con precaución",
                              "Girar obligatoriamente a la derecha", "Tocar el claxon y pasar"] if x != same.get(a)], a)
    return item("Un agente regula el tráfico en el cruce. El agente %s.%s ¿Qué haces?" % (pose, sem), a, w,
                "Las indicaciones de los agentes prevalecen sobre los semáforos y las señales. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 80])
    reac = v / 10 * 3
    brake = (v / 10) ** 2
    stop = reac + brake
    if abs(d - stop) < 5:
        return None
    can = d > stop
    a = "Me detengo, porque puedo hacerlo con seguridad antes de la línea" if can else "Paso, porque ya no puedo detenerme con seguridad"
    w = [x for x in ["Me detengo, porque puedo hacerlo con seguridad antes de la línea", "Paso, porque ya no puedo detenerme con seguridad",
                     "Acelero fuerte para pasar antes del rojo", "Me detengo en medio del cruce"] if x != a]
    return item("Circulas a %d km/h. El semáforo se pone en amarillo cuando estás a %d m de la línea de detención. Tu distancia de detención es de unos %d m. ¿Qué haces?"
                % (v, d, round(stop)), a, w,
                "Distancia de detención ≈ distancia de reacción (decenas × 3 = %d m) + distancia de frenado (decenas al cuadrado = %d m) = %d m. "
                "Si es más corta que la distancia a la línea (%d m), debes detenerte; si no, pasas." % (round(reac), round(brake), round(stop), d))


def flash(R, lv):
    k = R.randrange(3)
    if k == 0:
        img = S.light_svg([None, "on", None], True)
        a = "Paso con precaución respetando las señales y la prioridad de la derecha"
        w = ["Me detengo como con el rojo", "Paso: tengo prioridad", "Espero a que se ponga verde"]
        sit = R.choice(["No hay señales antes del cruce.", "Son las 2 de la madrugada.", "El semáforo parece averiado."])
        return item(img + "La luz amarilla parpadea. %s ¿Qué haces?" % sit, a, w,
                    "La luz amarilla intermitente pide precaución; no da prioridad. Sin señales rige la prioridad de la derecha.")
    side = R.choice(["a la derecha", "a la izquierda"])
    col = R.choice(["verde", "amarilla intermitente"]) if k == 1 else "amarilla intermitente"
    who = R.choice(["Unos peatones cruzan la calle a la que vas a entrar.", "La calle a la que vas a entrar está libre.", "Un ciclista cruza por el paso para ciclistas."])
    if "libre" in who:
        a = "Giro %s con precaución" % side
    else:
        a = "Cedo el paso y después giro %s" % side
    w = pick3(R, ["Giro %s con precaución" % side, "Cedo el paso y después giro %s" % side, "Me quedo parado hasta el verde",
                  "Giro %s sin mirar" % side, "Sigo recto aunque esté en rojo"], a)
    return item("El semáforo está en rojo, pero hay encendida una flecha %s hacia %s. %s ¿Qué haces?" % (col, side.replace("a la ", "la "), who), a, w,
                "La flecha permite pasar en su dirección; hay que ceder el paso a los peatones y ciclistas que cruzan.")


ORDEN = ["Las indicaciones de un agente", "La señalización circunstancial (por ejemplo, conos de obras)", "Un semáforo", "Una señal vertical", "Una marca vial"]
CASE = [("un agente te indica que pases y el semáforo está en rojo", "Paso, porque prevalece el agente"),
        ("hay conos de obras que te desvían al carril izquierdo y la línea del centro es continua", "Sigo los conos, porque prevalecen sobre las marcas viales"),
        ("el semáforo está en verde y en la acera hay una señal de STOP", "Paso, porque el semáforo prevalece sobre la señal vertical"),
        ("hay una señal de 40 km/h y en el suelo está pintado un 60", "Respeto los 40 km/h, porque la señal vertical prevalece sobre la marca vial")]


def prevalence(R, lv):
    if R.random() < 0.45:
        i, j = sorted(R.sample(range(len(ORDEN)), 2))
        a = ORDEN[i]
        w = pick3(R, [ORDEN[j], "Las dos valen igual", "La que se vea más grande"], a)
        if not w:
            return None
        return item("Dan órdenes distintas: %s y %s. ¿Qué debes obedecer?" % (ORDEN[i].lower(), ORDEN[j].lower()), a, w,
                    "Orden de prioridad: agentes, señalización circunstancial, semáforos, señales verticales y marcas viales.")
    c = R.choice(CASE)
    w = pick3(R, ["Paso, porque prevalece el agente", "Sigo los conos, porque prevalecen sobre las marcas viales",
                  "Paso, porque el semáforo prevalece sobre la señal vertical", "Respeto los 40 km/h, porque la señal vertical prevalece sobre la marca vial",
                  "Me detengo, porque el semáforo en rojo prevalece sobre el agente", "Respeto la línea continua, porque prevalece sobre los conos"], c[1])
    return item("En un cruce %s. ¿Qué haces?" % c[0], c[1], w,
                "Orden de prioridad: agentes, señalización circunstancial, semáforos, señales verticales y marcas viales.")


UNITS = [
    U("senales-de-peligro", 1, "Señales de peligro: curvas, pasos a nivel, animales y obras", "Señales de peligro",
      "Test DGT permiso B: señales de advertencia de peligro, distancia al peligro, paneles complementarios, pasos a nivel, animales y obras. 1000 preguntas con respuestas.",
      "Un triángulo avisa: presta más atención", "Reconocer las señales de peligro, saber dónde se colocan y cómo actuar ante curvas, animales, obras y pasos a nivel.",
      "Señales de advertencia de peligro, cruz de San Andrés y comportamiento ante el peligro",
      ["Las <b>señales de peligro</b> son triángulos con el vértice hacia arriba y el borde rojo. No prohíben nada, pero piden <b>más atención</b>.",
       "Fuera de poblado se colocan normalmente <b>entre 150 y 250 m</b> antes del peligro. Un panel complementario puede indicar otra distancia o la longitud del tramo.",
       "Las señales de <b>obras</b> tienen el fondo <b>amarillo</b> y prevalecen sobre las señales fijas."],
      [("Circulas a 72 km/h y ves una señal de peligro colocada a 200 m. ¿Cuántos segundos faltan para llegar al peligro?",
        ["72 km/h ÷ 3,6 = 20 m/s", "200 ÷ 20 = 10 segundos"], "Unos 10 segundos")],
      ["No reducir la velocidad porque todavía no se ve el peligro.", "Dar un volantazo ante un animal en lugar de frenar.",
       "Pasar un paso a nivel con las luces rojas intermitentes encendidas."],
      [("¿Una señal de peligro me obliga a detenerme?", "No. Pide más atención y adaptar la velocidad."),
       ("¿Qué hago después de atropellar un animal salvaje?", "Encender las luces de emergencia, ponerse el chaleco, colocar la baliza V-16 y llamar al 112.")],
      dict(qa=PEL_QA, tf=PEL_TF, topic="las señales de peligro"),
      [(14, ctx(Q.meaning(PELIGRO), GEN)), (10, ctx(Q.action(PELIGRO), GEN)), (8, ctx(Q.name(PELIGRO), GEN)), (12, Q.pick(PELIGRO, ALL)), (8, Q.odd_kind(PELIGRO, ALL)),
       (6, Q.pair(PELIGRO)), (8, ctx(hazard, WX)), (12, ctx(dist_where, GEN)), (14, ctx(dist_time, GENP))]),
    U("senales-de-prioridad-y-prohibicion", 2, "Prioridad y prohibición: STOP, ceda el paso, multas y puntos", "Prioridad y prohibición",
      "Test DGT permiso B: STOP, ceda el paso, calzada con prioridad, glorietas, señales de prohibición, parada y estacionamiento, límites de velocidad, multas y puntos. 1000 preguntas.",
      "Redonda y roja prohíbe, redonda y azul obliga", "STOP y ceda el paso, glorietas, parada o estacionamiento prohibidos, límites de velocidad, multas, puntos y delito.",
      "Señales de prioridad y de prohibición, límites de velocidad y sanciones por exceso de velocidad",
      ["<b>Redonda con borde rojo</b>: prohibición. <b>Redonda con fondo azul</b>: obligación.",
       "<b>STOP</b>: detención siempre obligatoria. <b>Ceda el paso</b>: te detienes solo si es necesario.",
       "<b>Estacionamiento prohibido</b>: se puede parar. <b>Parada y estacionamiento prohibido</b> (aspa): no se puede ni parar. Una parada dura menos de <b>2 minutos</b>."],
      [("Circulas a 95 km/h (velocidad medida) donde el límite es 50 km/h. ¿Qué sanción te corresponde?",
        ["95 − 50 = 45 km/h de exceso", "Con límite de 50, de 41 a 50 km/h de más: 500 € y 6 puntos"], "500 € y 6 puntos")],
      ["En el STOP, pasar despacio sin detenerse.", "Pensar que con «Estacionamiento prohibido» tampoco se puede parar.", "Entrar en la glorieta antes que los que ya circulan por ella."],
      [("¿Qué diferencia hay entre parar y estacionar?", "La parada dura menos de 2 minutos y el conductor no deja el vehículo. Si dura más o el conductor se va, es estacionamiento."),
       ("¿Se pierden puntos por un pequeño exceso de velocidad?", "No. Hasta 20 km/h de más (límites de hasta 50) o 30 km/h de más (límites mayores) son 100 € sin puntos.")],
      dict(qa=PRO_QA, tf=PRO_TF, topic="las señales de prioridad y de prohibición"),
      [(10, ctx(Q.meaning(PROH + PRIO), GEN)), (9, ctx(Q.action(PROH + PRIO), GEN)), (6, Q.name(PROH + PRIO)), (10, Q.pick(PROH + PRIO, ALL)),
       (5, Q.odd_kind(PROH + PRIO, ALL)), (5, Q.pair(PROH + PRIO)), (4, Q.group_of(ALL)), (4, Q.shape), (24, ctx(speed_scene, GENP)), (12, ctx(halt_scene, GEN)),
       (8, ctx(roundabout, GEN))]),
    U("senales-de-obligacion-e-indicacion", 3, "Obligación e indicación: poblados, autopistas y límites genéricos", "Obligación e indicación",
      "Test DGT permiso B: señales de obligación e indicación, entrada a poblado, autopista y autovía, límites genéricos (120, 90, 50, 30, 20), carteles y paneles. 1000 preguntas.",
      "Autopista 120, convencional 90, ciudad 50-30-20", "Señales azules, entrada a poblado, límites genéricos según la vía, velocidad mínima, colores de los carteles, paneles y zona azul.",
      "Señales de obligación y de indicación, carteles de orientación, paneles complementarios y límites genéricos de velocidad",
      ["<b>Autopista y autovía</b>: 120 km/h como máximo y <b>60 km/h como mínimo</b>. <b>Carretera convencional</b>: 90 km/h.",
       "En poblado: <b>50 km/h</b> con dos o más carriles por sentido, <b>30 km/h</b> con un carril por sentido y <b>20 km/h</b> en plataforma única o calle residencial.",
       "Colores de los carteles: <b>azul</b> autopista y autovía, <b>blanco</b> carretera convencional, <b>marrón</b> turismo, <b>amarillo</b> provisional."],
      [("Un panel indica «laborables de 9 a 20 h» bajo un «Estacionamiento prohibido». Es domingo a las 11. ¿Puedes estacionar?",
        ["El domingo no es día laborable"], "Sí, la prohibición no está vigente")],
      ["Esperar a las primeras casas para reducir la velocidad.", "Ir a 50 km/h por una calle de un solo carril por sentido.", "Circular por debajo de 60 km/h en una autovía sin motivo."],
      [("¿Qué límite hay en una carretera convencional?", "90 km/h para turismos y motocicletas, salvo señal que indique otra cosa."),
       ("¿Cambian los límites con la lluvia?", "Los límites genéricos no cambian, pero hay que adaptar la velocidad a la lluvia, la niebla o el estado de la vía.")],
      dict(qa=IND_QA, tf=IND_TF, topic="las señales de indicación y los límites de velocidad"),
      [(10, ctx(Q.meaning(IND + OBL + ["zona-30"]), GEN)), (8, ctx(Q.action(IND + OBL + ["zona-30"]), GEN)), (6, Q.name(IND + OBL)),
       (8, Q.pick(IND + OBL, ALL)), (5, Q.odd_kind(IND + OBL, ALL)), (4, Q.pair(IND + OBL)), (6, Q.shape), (14, ctx(panel, GEN)), (16, ctx(via_limit, GENP)),
       (8, ctx(direction, GEN)), (12, ctx(zone_speed, GENP)), (8, ctx(plazas, GEN))]),
    U("semaforos-agentes-y-marcas-viales", 4, "Semáforos, agentes y marcas viales", "Semáforos, agentes y marcas viales",
      "Test DGT permiso B: semáforos, luz amarilla intermitente, flechas, señales de los agentes, orden de prioridad de las señales, líneas continuas y discontinuas y marcas amarillas. 1000 preguntas.",
      "Agente, obras, semáforo, señal y marca vial", "Luz amarilla y flechas, gestos de los agentes, orden de prioridad de las señales, líneas blancas y amarillas, cebreados y líneas de detención.",
      "Semáforos, señales de los agentes, marcas viales y orden de prioridad entre señales",
      ["En España el semáforo pasa del <b>verde al amarillo y luego al rojo</b>, y del rojo directamente al verde. Con el amarillo te detienes si puedes hacerlo con seguridad.",
       "<b>Orden de prioridad</b>: agentes, señalización circunstancial (obras), semáforos, señales verticales y marcas viales.",
       "<b>Línea continua</b>: no se cruza ni se pisa (solo para adelantar a ciclistas con visibilidad). <b>Línea discontinua</b>: se puede cruzar si no hay peligro."],
      [("El semáforo está en verde, pero un agente levanta el brazo verticalmente. ¿Qué haces?", ["El agente prevalece sobre el semáforo", "Brazo levantado: detención"],
        "Me detengo antes del cruce")],
      ["Acelerar con el amarillo cuando se puede parar.", "Creer que la luz amarilla intermitente da prioridad.", "Cruzar una línea continua para adelantar a un tractor."],
      [("¿Se puede pasar con el amarillo?", "Solo si estás tan cerca de la línea que no puedes detenerte con seguridad."),
       ("¿Qué hago si el agente y el semáforo dicen cosas distintas?", "Obedecer al agente: sus indicaciones prevalecen sobre el semáforo.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="los semáforos y las marcas viales"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (20, ctx(Q.lane, GEN)), (14, ctx(agent, GEN)), (14, ctx(yellow_scene, GEN)), (12, ctx(flash, GEN)),
       (10, ctx(prevalence, GEN)), (6, ctx(plazas, GEN))]),
]
