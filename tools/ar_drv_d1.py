# -*- coding: utf-8 -*-
"""Examen de manejo (la Argentina), parte 1: señales preventivas, reglamentarias, informativas y de obra, semáforos y marcas en el pavimento (drv.py ar senales-de-transito)."""
import drv
import ar_drv_signs as S
import ar_drv_q as Q
from sci_common import item
from us_dmv import near, cap, dot

P_, R_, I_, O_ = S.keys("P"), S.keys("R"), S.keys("I"), S.keys("O")
ALL = list(S.SIGNS)
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def U(*a, **k):
    return drv.U("ar", *a, **k)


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


def dec(x, d=1):
    return (("%." + str(d) + "f") % x).replace(".", ",")


GEN = ["", "Manejás el auto de tu familia.", "Vas al trabajo en auto.", "Llevás a tus hijos a la escuela.", "Hacés prácticas con tu instructor de manejo.",
       "Manejás un auto alquilado.", "Vas de viaje por ruta.", "Llevás a dos pasajeros.", "Acabás de sacar tu licencia."]
WX = ["", "Es de noche.", "Está lloviendo.", "Hay niebla.", "Es muy temprano.", "El sol está bajo y te deslumbra.", "El pavimento está mojado.", "Ya está oscureciendo."]


# ================================================================ preventivas
P_QA = [
    ("¿Qué forma y color tienen las señales preventivas?", "Un rombo con el fondo amarillo y el símbolo negro",
     ["Una placa blanca con un anillo rojo", "Un rectángulo con el fondo verde", "Un octágono rojo"],
     "Las señales preventivas avisan de un peligro o de una situación que viene más adelante. Son rombos amarillos con el símbolo negro."),
    ("¿Qué te pide una señal preventiva?", "Más atención y, si hace falta, bajar la velocidad", ["Detenerte siempre", "Tocar la bocina",
     "Encender las luces altas"], "Una señal preventiva no prohíbe nada: avisa para que te prepares."),
    ("¿Dónde se colocan las señales preventivas?", "Antes del peligro, para que haya tiempo de prepararse", ["Justo encima del peligro",
     "Después del peligro", "Solo en las ciudades"], "Se ponen antes del lugar peligroso, a una distancia que depende de la velocidad del camino."),
    ("¿Qué hacés ante la señal «Zona escolar»?", "Bajo la velocidad y estoy listo para detenerme", ["Toco la bocina para que se aparten los niños",
     "Acelero para pasar rápido", "Enciendo las balizas y sigo igual"],
     "Las niñas y los niños pueden cruzar sin mirar. Ir despacio permite frenar a tiempo."),
    ("Un animal cruza de pronto delante tuyo en la ruta. ¿Qué hacés?", "Freno con fuerza manteniendo el volante derecho",
     ["Doy un volantazo", "Acelero para pasar antes", "Suelto el volante y espero"],
     "Un volantazo puede sacarte del camino o llevarte al carril contrario. Es mejor frenar sin cambiar de dirección."),
    ("¿Qué significa la señal «Calzada resbaladiza»?", "Que el camino puede estar resbaloso, sobre todo si está mojado",
     ["Que hay un autolavado", "Que se prohíbe adelantarse", "Que el camino termina"], "Bajá la velocidad y evitá frenar o girar de golpe."),
    ("¿Qué hacés antes de una pendiente peligrosa de bajada?", "Uso una velocidad baja y el freno de motor",
     ["Pongo el auto en neutral para ahorrar nafta", "Freno sin soltar hasta abajo", "Meto la velocidad más alta"],
     "El freno de motor retiene el auto. Frenar todo el tiempo calienta los frenos y los hace menos eficaces."),
    ("¿Qué hacés al ver la señal «Cruce de ferrocarril»?", "Bajo la velocidad, miro y escucho; me detengo si viene un tren",
     ["Acelero para cruzar rápido", "Toco la bocina y cruzo sin mirar", "Me detengo siempre un minuto"],
     "El tren no puede frenar a tiempo: siempre tiene preferencia."),
    ("¿Qué indica la señal «Reductor de velocidad»?", "Que más adelante hay un lomo de burro", ["Que el camino se acaba", "Que hay una cabina de peaje",
     "Que la velocidad mínima es 40 km/h"], "Reducí mucho la velocidad antes del lomo de burro para no dañar el auto ni perder el control."),
    ("¿Qué significa la señal «Incorporación de tránsito»?", "Que más adelante se une tránsito de otro carril", ["Que termina el camino",
     "Que hay una rotonda", "Que se prohíbe girar"], "Vigilá a los vehículos que se incorporan y dejá espacio."),
    ("¿Qué hacés ante la señal «Ganado»?", "Bajo la velocidad y vigilo los bordes del camino", ["Toco la bocina sin parar",
     "Enciendo las luces altas aunque venga alguien", "Acelero"], "Pueden cruzar vacas, caballos u otros animales de granja."),
    ("¿Qué indica la señal «PARE próximo»?", "Que más adelante hay una señal de PARE", ["Que ya debés detenerte aquí",
     "Que se acaba el límite de velocidad", "Que hay un semáforo descompuesto"], "Avisá con tiempo para que bajes la velocidad y hagas alto donde está la señal."),
]
P_TF = [
    "las señales preventivas son rombos con el fondo [amarillo|verde|azul|blanco]",
    "una señal preventiva [avisa de un peligro|prohíbe pasar|indica un servicio|marca un destino]",
    "el tren tiene [siempre la preferencia en un cruce|preferencia solo de noche|que ceder el paso a los autos|preferencia solo si toca el silbato]",
    "en una bajada larga conviene usar [el freno de motor|el neutral|solo el freno de mano|la velocidad más alta]",
    "en una calzada resbaladiza hay que evitar [frenar y girar de golpe|bajar la velocidad|tomar el volante con las dos manos|mirar lejos]",
    "la señal «Zona escolar» pide [bajar la velocidad y estar listo para detenerse|tocar la bocina|acelerar para pasar rápido|encender las luces altas]",
    "la señal «Reductor de velocidad» avisa de [un lomo de burro|una cabina de peaje|un puente angosto|una rotonda]",
    "ante un animal en el camino conviene [frenar fuerte sin cambiar de dirección|dar un volantazo|acelerar|soltar el volante]",
    "la señal «Curva cerrada» pide [bajar mucho la velocidad antes de la curva|frenar dentro de la curva|adelantarse antes de la curva|cambiar al carril izquierdo]",
    "la señal «Puente angosto» indica que el puente es [más angosto que el camino|más ancho que el camino|solo para peatones|con peaje]",
    ("una señal preventiva pide más atención", "una señal preventiva obliga siempre a detenerse"),
    ("antes de un cruce de ferrocarril hay que mirar y escuchar", "en un cruce de ferrocarril se puede pasar si el tren todavía está lejos y suena el silbato"),
    ("en un estrechamiento puede ser necesario esperar a los que vienen de frente", "en un estrechamiento siempre tenés la preferencia"),
]

HAZ = [("curva-derecha", "Una curva a la derecha"), ("curva-izquierda", "Una curva a la izquierda"), ("curva-cerrada", "Una curva muy cerrada"),
       ("camino-sinuoso", "Varias curvas seguidas"), ("incorporacion", "Tránsito que se incorpora"), ("cruce-caminos", "Un cruce de caminos"),
       ("rotonda-p", "Una rotonda"), ("semaforo-p", "Un semáforo"), ("superficie-derrapante", "Un camino resbaloso"), ("peatones-p", "Peatones que cruzan"),
       ("ciclistas-p", "Ciclistas"), ("pendiente", "Una bajada pronunciada"), ("puente-angosto", "Un puente angosto"), ("cruce-ferrocarril", "Las vías del tren"),
       ("zona-escolar", "Niñas y niños que pueden cruzar"), ("reductor", "Un lomo de burro"), ("ganado", "Animales de granja"), ("entronque-t", "El fin del camino en T"),
       ("estrechamiento", "Un camino que se hace angosto")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "¿De qué te avisa esta señal?", a, w, "Señal «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    d = R.choice([100, 150, 200, 250, 300])
    v = R.choice([40, 50, 60, 70, 80, 90, 100, 110])
    k = R.choice(P_[:18])
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Unos %d segundos" % s
    w = ["Unos %d segundos" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    return item(S.one(k) + "Vas a %d km/h y ves esta señal a %d m del lugar que anuncia. Si no bajas la velocidad, ¿en cuánto tiempo llegás?" % (v, d),
                a, w[:3], "%d km/h ≈ %s m/s (se divide por 3,6). %d ÷ %s ≈ %d segundos." % (v, dec(ms), d, dec(ms), s))


CURVE = [("una curva cerrada", "Bajar la velocidad antes de entrar a la curva"), ("una bajada pronunciada", "Usar una velocidad baja y el freno de motor"),
         ("un lomo de burro", "Bajar mucho la velocidad antes del lomo de burro"), ("un puente angosto", "Ver si viene alguien de frente antes de entrar"),
         ("un cruce de ferrocarril", "Mirar y escuchar por si viene un tren"), ("una zona escolar", "Vigilar a las niñas y los niños que puedan cruzar"),
         ("un camino resbaloso", "Evitar frenar y girar de golpe")]


def prep(R, lv):
    what, a = R.choice(CURVE)
    w = pick3(R, [x[1] for x in CURVE] + ["Acelerar para pasar rápido", "Tocar la bocina sin parar"], a)
    return item("Una señal preventiva te avisa de %s. ¿Qué es lo más importante?" % what, a, w,
                "Las señales preventivas avisan con tiempo para que adaptes tu manejo. Ante %s: %s." % (what, a.lower()))


# ================================================================ reglamentarias
R_QA = [
    ("¿Qué debés hacer ante una señal de PARE?", "Detenerme por completo y avanzar solo cuando el paso esté libre",
     ["Detenerme solo si viene alguien", "Pasar despacio sin detenerme si está libre", "Tocar la bocina y seguir"],
     "En el PARE la detención es obligatoria, aunque no venga nadie: los neumáticos deben quedar quietos antes de la línea de detención."),
    ("¿Qué forma tiene la señal de PARE?", "Un octágono rojo", ["Un triángulo con el vértice hacia abajo", "Un rombo amarillo", "Un círculo azul"],
     "Es la única señal con forma de octágono."),
    ("¿Qué debés hacer ante la señal «Ceda el paso»?", "Ceder el paso y detenerme solo si es necesario", ["Detenerme siempre tres segundos",
     "Acelerar para entrar antes", "Tocar la bocina para avisar"], "En el «Ceda el paso» te detenés solo si se acerca alguien por la otra vía."),
    ("¿Cómo son las señales reglamentarias?", "Placas blancas con un anillo rojo y el símbolo negro", ["Rombos amarillos", "Rectángulos verdes",
     "Rombos naranjas"], "Las señales reglamentarias indican limitaciones o prohibiciones; casi todas son placas blancas con un anillo rojo."),
    ("¿Qué indica la franja roja diagonal en una señal reglamentaria?", "Que lo que muestra el símbolo está prohibido", ["Que es solo una recomendación",
     "Que la señal ya no vale", "Que vale solo de noche"], "Con franja, la señal prohíbe; sin franja, indica una obligación o una restricción."),
    ("¿Qué significa una placa con una «E» cruzada por una franja roja?", "Prohibido estacionarse", ["Estacionamiento permitido", "Entrada prohibida",
     "Escuela cercana"], "La «E» es de estacionamiento; con la franja roja, está prohibido."),
    ("Con la señal «Prohibido estacionarse», ¿podés detenerte un momento para que baje un pasajero?", "Sí, si es breve y no dejás el auto",
     ["No, nunca", "Sí, pero solo de noche", "Sí, durante una hora"], "La señal prohíbe dejar el vehículo estacionado; una parada breve con el conductor en el auto no es estacionarse."),
    ("¿Qué significa la señal «Prohibido adelantarse»?", "Que no podés adelantarte a otros vehículos en ese tramo", ["Que no podés cambiar de carril nunca",
     "Que la velocidad máxima es 40 km/h", "Que debés adelantarte por la derecha"], "Quedate detrás del vehículo de adelante hasta que termine la prohibición."),
    ("¿Qué significa la señal «Conserve su derecha»?", "Que hay que pasar por la derecha del cantero central o del obstáculo", ["Que hay que estacionarse a la derecha",
     "Que está prohibido girar a la derecha", "Que la calle es de un solo sentido"], "Circulá por el lado derecho del cantero central."),
    ("¿Qué significa el número de una señal de velocidad?", "La velocidad máxima permitida en km/h", ["La velocidad mínima", "La velocidad recomendada en curvas",
     "La distancia a la siguiente salida"], "No podés pasar de esa velocidad, y debés ir más despacio si las condiciones lo piden."),
    ("Tu calle tiene una señal de PARE y la otra calle no tiene señales. ¿Quién tiene la preferencia?", "Los vehículos que circulan por la otra calle",
     ["Vos, si llegaste primero", "El que viene por la derecha, aunque tenga el PARE", "El vehículo más grande"],
     "El PARE te obliga a detenerte y a ceder el paso a la vía que no tiene la señal, aunque vengan por tu izquierda."),
    ("¿Qué indica la señal «Doble circulación»?", "Que a partir de ahí se circula en los dos sentidos", ["Que hay dos carriles en el mismo sentido",
     "Que se permite adelantarse", "Que el camino es con peaje"], "Mantenete en tu carril derecho y vigilá a los que vienen de frente."),
]
R_TF = [
    "en el PARE hay que [detenerse por completo|detenerse solo si viene alguien|bajar la velocidad sin detenerse|detenerse solo de noche]",
    "la señal de PARE es un [octágono|triángulo|círculo|rombo]",
    "la señal «Ceda el paso» es un triángulo con el vértice hacia [abajo|arriba|la izquierda|la derecha]",
    "las señales reglamentarias son placas blancas con un anillo [rojo|verde|azul|amarillo]",
    "una franja roja diagonal en una señal reglamentaria significa [que está prohibido|que es una recomendación|que la señal ya no vale|que vale solo de día]",
    "la letra de las señales de estacionamiento en la Argentina es la [E|P|S|A]",
    "la señal «Prohibido adelantarse» muestra [dos autos|un camión|una flecha hacia arriba|una persona]",
    "quien tiene un PARE debe ceder el paso [a los vehículos de la otra calle|solo a los que vienen por la derecha|solo a los camiones|a nadie]",
    "la señal «Conserve su derecha» pide pasar por [la derecha del cantero central|la izquierda del cantero central|la banquina|el carril contrario]",
    ("una señal de velocidad indica el máximo, no la velocidad obligatoria", "una señal de velocidad indica la velocidad a la que hay que ir siempre"),
    ("el PARE obliga a detenerse aunque no venga nadie", "en el PARE basta con bajar la velocidad si no viene nadie"),
]

LIMS = [20, 30, 40, 60, 80, 100, 110, 120, 130]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    v = lim + R.choice([-15, -10, -5, -2, 0, 3, 6, 8, 12, 15, 18, 22, 25, 30, 35, 40])
    if v <= 5 or v > 150:
        return None
    k = R.randrange(3)
    sg = S.one("velocidad-%d" % lim)
    if k == 0:
        if v > lim:
            a = "Sí, en %d km/h" % (v - lim)
        else:
            a = "No, vas dentro del límite"
        w = pick3(R, ["No, vas dentro del límite"] + ["Sí, en %d km/h" % x for x in sorted({abs(v - lim) + 5, abs(v - lim) + 10, max(1, abs(v - lim) - 3), lim // 10, 5})], a)
        return item(sg + "Después de esta señal tu velocímetro marca %d km/h. ¿Superás el límite?" % v, a, w,
                    "El número es el máximo: %d km/h. Vas a %d km/h, %s." % (lim, v, "por encima del límite" if v > lim else "dentro del límite"))
    if k == 1:
        a = "%d km/h" % lim
        w = pick3(R, ["%d km/h" % x for x in LIMS + [50, 70, 90] if x != lim], a)
        return item(sg + "¿Cuál es la velocidad máxima después de esta señal?", a, w, "La señal indica que no se puede pasar de %d km/h." % lim)
    a = "Bajar a %d km/h o menos" % lim if v > lim else "Seguir sin pasar de %d km/h" % lim
    w = pick3(R, [a, "Mantener %d km/h si no hay tránsito" % max(v, lim + 10), "Subir a %d km/h para no estorbar" % (lim + 10),
                  "Bajar a %d km/h solo si hay policía" % lim, "Subir a %d km/h si la calle está vacía" % (lim + 20)], a)
    return item(sg + "Vas a %d km/h y aparece esta señal. ¿Qué hacés?" % v, a, w,
                "El límite es %d km/h y es obligatorio aunque no haya tránsito ni policía." % lim)


WANT = [("dejar bajar a un pasajero sin salir del auto", True), ("recoger a un niño que te espera en la vereda", True),
        ("dejar el auto una hora para ir al banco", False), ("ir a comprar facturas dejando el auto", False), ("dejar el auto toda la noche", False),
        ("bajar una maleta sin alejarte del auto, en un minuto", True)]


def halt_scene(R, lv):
    want, brief = R.choice(WANT)
    a = "Sí" if brief else "No"
    why = ("Es una parada breve con el conductor junto al auto; la señal prohíbe estacionarse, no detenerse un momento." if brief else
           "Dejar el auto y alejarse es estacionarse, y la señal lo prohíbe.")
    w = [x for x in ["Sí", "No", "Solo con las balizas encendidas", "Solo si pagás el parquímetro"] if x != a]
    return item(S.one("prohibido-estacionarse") + "Hay esta señal. Querés %s. ¿Está permitido?" % want, a, w, why)


TURN = [("prohibida-giro-izquierda", "Seguir de frente o girar a la derecha"), ("prohibida-giro-derecha", "Seguir de frente o girar a la izquierda"),
        ("prohibida-giro-u", "Seguir hasta un lugar donde esté permitido girar"), ("prohibido-seguir-frente", "Girar a la izquierda o a la derecha")]


def turn_scene(R, lv):
    k, a = R.choice(TURN)
    dest = R.choice(["a tu casa", "al mercado", "a la escuela", "al hospital", "a la estación de servicio", "al centro"])
    w = pick3(R, [x[1] for x in TURN] + ["Hacer la maniobra si no viene nadie", "Hacer la maniobra con las balizas encendidas"], a)
    return item(S.one(k) + "Vas %s y llegás a una esquina con esta señal. ¿Qué podés hacer?" % dest, a, w,
                "La señal «%s» indica que %s. %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))


ORDER = [("tu calle tiene PARE y por la otra calle, sin señales, viene un auto por tu izquierda", "El auto de la otra calle"),
         ("tu calle tiene PARE y por la otra calle, sin señales, viene un auto por tu derecha", "El auto de la otra calle"),
         ("tu calle tiene PARE y por la otra calle viene un ciclista", "El ciclista"),
         ("te detuviste en el PARE y un peatón empieza a cruzar delante tuyo por la senda", "El peatón"),
         ("tu calle tiene PARE y una ambulancia con sirena viene por la otra calle", "La ambulancia")]


def four_way(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Vos, porque ya te detuviste", "Vos, porque estás a la derecha del otro auto", "El auto más grande", "El que toque primero la bocina"], a)
    return item(S.one("alto") + "Llegás a un cruce. %s. ¿Quién pasa primero?" % cap(sit), a, w,
                "Quien tiene PARE se detiene por completo y cede el paso a todos los que circulan por la otra calle, aunque vengan por la izquierda. "
                "Los peatones en la senda y los vehículos de emergencia también pasan primero.")


# ================================================================ informativas y de obra
I_QA = [
    ("¿De qué color son las señales que indican destinos en rutas?", "Verdes", ["Azules", "Marrones", "Naranjas"],
     "Las señales de destino tienen el fondo verde con letras blancas."),
    ("¿De qué color son las señales de servicios, como un hospital o una estación de servicio?", "Azules", ["Verdes", "Rojas", "Amarillas"],
     "Las señales de servicios tienen el fondo azul."),
    ("¿De qué color son las señales de obras?", "Naranjas", ["Amarillas", "Verdes", "Azules"], "Las señales de obra son de color naranja y avisan de trabajos o desviaciones."),
    ("¿Para qué sirve una señal de kilometraje?", "Para saber en qué kilómetro del camino estás", ["Para saber la velocidad máxima",
     "Para saber cuánto cuesta la cabina de peaje", "Para saber cuántos carriles hay"], "Es muy útil para decir dónde estás si pedís ayuda."),
    ("¿Qué hacés al ver una señal de obra con personas trabajando?", "Bajo la velocidad y obedezco al personal de la obra",
     ["Acelero para salir pronto de la obra", "Toco la bocina para que se aparten", "Me adelanto por la banquina"],
     "En las obras hay personas y maquinaria cerca del camino."),
    ("¿Qué indica una señal informativa de destino con una flecha?", "La dirección para llegar a esa ciudad o lugar", ["Una prohibición de girar",
     "El inicio de un camino con peaje", "El fin de la velocidad máxima"], "Usala para elegir con tiempo tu carril."),
    ("¿Qué significa una flecha blanca sobre fondo negro con la leyenda de un solo sentido?", "Que la calle tiene circulación en un solo sentido",
     ["Que hay que girar obligatoriamente", "Que es una calle cerrada", "Que se permite el giro en U"],
     "Solo podés circular en el sentido de la flecha."),
    ("¿Quién tiene prioridad sobre las señales fijas en una zona de obras?", "Las indicaciones del personal de la obra y las señales de obra",
     ["Las señales verdes de destino", "Ninguna, valen igual", "Lo que diga el GPS"], "Las señales de obra son temporales y reflejan la situación actual del camino."),
    ("¿Qué indica una señal azul con una «H»?", "Que hay un hospital cerca", ["Que hay un hotel", "Que hay un helipuerto", "Que hay que detenerse"],
     "Cerca de un hospital, manejá con calma y sin hacer ruido innecesario."),
]
I_TF = [
    "las señales de destino tienen el fondo [verde|azul|marrón|naranja]",
    "las señales de servicios, como un hospital, tienen el fondo [azul|verde|rojo|amarillo]",
    "las señales de obra son de color [naranja|azul|verde|marrón]",
    "una señal de kilometraje indica [en qué kilómetro estás|la velocidad máxima|el precio de la cabina de peaje|la hora]",
    "una señal azul con una «H» indica [un hospital|un hotel|un helipuerto|un alto]",
    "en una zona de obras hay que obedecer [al personal de la obra|solo a las señales verdes|al GPS|al auto de adelante]",
    "una señal de destino sirve para [elegir el carril con tiempo|saber la velocidad mínima|saber dónde estacionarse|saber la hora]",
    ("las señales de obra son temporales", "las señales de obra son solo un adorno y no hay que hacerles caso"),
    ("la señal de kilometraje ayuda a decir dónde estás al pedir ayuda", "la señal de kilometraje indica cuántos kilómetros faltan para la frontera"),
]

DIRS = [("por una ruta hacia otra ciudad", "Verde"), ("hacia un hospital", "Azul"), ("por un desvío por obras", "Naranja"),
        ("hacia una estación de servicio", "Azul"), ("hacia la próxima localidad de la ruta", "Verde"), ("por un tramo en reparación", "Naranja"),
        ("hacia un lugar con teléfono y primeros auxilios", "Azul")]


def direction(R, lv):
    wo, a = R.choice(DIRS)
    w = pick3(R, ["Verde", "Azul", "Marrón", "Naranja", "Amarillo", "Rojo"], a)
    return item("En la Argentina, ¿de qué color es el fondo de una señal que indica la dirección %s?" % wo, a, w,
                "Verde: destinos. Azul: servicios. Naranja: obras y desvíos.")


KM = [125, 47, 212, 88, 310, 19, 156, 73, 240, 64]


def km_post(R, lv):
    km = R.choice(KM)
    d = R.choice([2, 3, 5, 8, 10, 12])
    up = R.random() < 0.5
    a = "En el kilómetro %d" % (km + d if up else km - d)
    w = pick3(R, ["En el kilómetro %d" % x for x in (km + d, km - d, km, km + 2 * d, km + 10) if x > 0], a)
    return item("Pasaste la señal del kilómetro %d. Después avanzaste %d km en el sentido en que los kilómetros %s. ¿Dónde estás aproximadamente?"
                % (km, d, "aumentan" if up else "disminuyen"), a, w,
                "%d %s %d = %d. Dar el kilómetro ayuda a que la ayuda llegue rápido." % (km, "+" if up else "−", d, km + d if up else km - d))


WORK = [("Un trabajador con una paleta te indica «PARE»", "Detenerme y esperar su indicación"),
        ("Un trabajador con una paleta te indica «SIGA»", "Avanzar despacio y con precaución"),
        ("Hay conos que cierran tu carril", "Pasarme con tiempo al carril abierto y alternarme con los demás"),
        ("Una señal naranja indica desviación", "Seguir la desviación indicada"),
        ("Hay maquinaria trabajando junto al camino", "Dejar más espacio a la maquinaria")]


def obra(R, lv):
    sit, a = R.choice(WORK)
    w = pick3(R, [x[1] for x in WORK] + ["Pasar rápido para salir pronto de la obra", "Adelantarse a todos por la banquina"], a)
    return item(S.one(R.choice(O_)) + "Entrás a una zona de obras. %s. ¿Qué hacés?" % sit, a, w,
                "En las obras mandan el personal de la obra y las señales de obra. Ir despacio protege a quienes trabajan.")


# ================================================================ semáforos y marcas
M_QA = [
    ("¿Qué significa la luz amarilla del semáforo?", "Detenerse antes del cruce, salvo que ya estés tan cerca que no puedas frenar con seguridad",
     ["Acelerar para pasar antes del rojo", "Que va a cambiar a verde", "Que solo pueden pasar los que van a girar"],
     "El amarillo avisa que viene el rojo. No es una invitación a acelerar."),
    ("¿Qué indica la luz roja del semáforo?", "Detenerse antes de la línea de detención y esperar la luz verde", ["Pasar si no viene nadie",
     "Girar a la derecha con precaución", "Bajar la velocidad sin detenerse"], "Con rojo no se avanza, ni para girar a la derecha, salvo una flecha verde."),
    ("¿Qué significa la luz amarilla intermitente?", "Pasar con precaución, cediendo el paso a quien corresponda", ["Detenerse siempre",
     "Tenés preferencia total", "El cruce está cerrado"], "Muchos semáforos funcionan así de noche o cuando no hay mucho tránsito."),
    ("¿Qué significa la luz roja intermitente?", "Detenerse por completo y avanzar cuando sea seguro, como en un PARE", ["Seguir sin detenerse",
     "Esperar a que cambie a verde", "Girar solo a la derecha"], "Funciona igual que una señal de PARE."),
    ("Un agente de tránsito te indica que avances, pero el semáforo está en rojo. ¿Qué hacés?", "Obedezco al agente y avanzo",
     ["Espero a que cambie a verde", "Toco la bocina para que el agente se quite", "Me echo en reversa"],
     "Las indicaciones del agente están por encima del semáforo, de las señales y de las marcas."),
    ("Girás con luz verde y un peatón cruza la calle a la que entrás. ¿Qué hacés?", "Le cedo el paso", ["Toco la bocina para que se apure",
     "Paso delante de él si tengo verde", "Giro rápido antes de que llegue"], "Al girar, los peatones que cruzan tienen preferencia."),
    ("¿Qué indica la línea de detención?", "El lugar donde debés detenerte antes del cruce o de la senda peatonal", ["El inicio de un carril de adelantamiento",
     "El final de la calle", "El lugar para estacionarse"], "Detenete antes de la línea, sin invadir el paso de peatones."),
    ("¿Qué significan las franjas blancas anchas pintadas a lo ancho de la calle (cebra)?", "Una senda peatonal", ["Un lugar de estacionamiento",
     "Un carril para bicicletas", "Un lomo de burro"], "En la senda peatonal los peatones tienen preferencia."),
    ("¿Se puede circular sobre una zona con líneas diagonales (zona achurada)?", "No, no se debe circular ni estacionar sobre ella",
     ["Sí, si no hay tránsito", "Sí, para adelantarse", "Sí, de noche"], "La zona achurada separa carriles o protege una zona: no se usa para circular."),
    ("¿Qué significa un cordón pintado de amarillo?", "Que está prohibido estacionarse ahí", ["Que es estacionamiento de pago",
     "Que es zona de carga permitida", "Que es parada de taxis"], "El cordón amarillo indica que no se puede estacionar."),
    ("¿Podés entrar a un cruce con luz verde si del otro lado no hay espacio para tu auto?", "No, espero para no bloquear el cruce",
     ["Sí, siempre con verde", "Sí, si toco la bocina", "Sí, si voy rápido"], "Quedarte en medio del cruce bloquea el paso de los demás."),
]
M_TF = [
    "con la luz amarilla hay que [detenerse si se puede hacer con seguridad|acelerar para pasar|tocar la bocina|girar]",
    "con la luz roja se puede girar a la derecha [solo si se enciende una flecha verde en esa dirección|siempre que no venga nadie|si se toca la bocina|de noche]",
    "la luz roja intermitente funciona como [un PARE|un ceda el paso|una luz verde|una señal de obra]",
    "las indicaciones del agente de tránsito están por encima [del semáforo|de nada|solo de las marcas|solo de noche]",
    "la línea central que separa los sentidos de circulación es de color [amarillo|blanco|azul|rojo]",
    "una línea central continua [no se puede cruzar|se puede cruzar si no hay tránsito|se puede cruzar de noche|se puede cruzar para adelantarse camiones]",
    "una línea central discontinua [se puede cruzar si no hay peligro|nunca se puede cruzar|solo la cruzan los colectivos|indica un lomo de burro]",
    "un cordón amarillo indica que está prohibido [estacionarse|caminar|circular|tocar la bocina]",
    "en la senda peatonal tienen la preferencia [los peatones|los autos|los camiones|los que van más rápido]",
    ("al girar con luz verde hay que ceder el paso a los peatones que cruzan", "con luz verde los peatones deben esperar a que pasen todos los autos"),
    ("no se debe entrar a un cruce si no hay espacio para salir de él", "con luz verde se puede quedar uno en medio del cruce"),
]

AMBER = [(10, 50, "Seguir con precaución: ya no podés frenar con seguridad"), (60, 60, "Detenerme antes de la línea de detención"),
         (25, 40, "Seguir con precaución: ya no podés frenar con seguridad"), (80, 50, "Detenerme antes de la línea de detención"),
         (45, 40, "Detenerme antes de la línea de detención"), (15, 60, "Seguir con precaución: ya no podés frenar con seguridad"),
         (100, 70, "Detenerme antes de la línea de detención"), (70, 60, "Detenerme antes de la línea de detención")]


def amber(R, lv):
    d, v, a = R.choice(AMBER)
    w = pick3(R, ["Seguir con precaución: ya no podés frenar con seguridad", "Detenerme antes de la línea de detención",
                  "Acelerar para pasar antes del rojo", "Frenar de golpe aunque estés encima de la línea"], a)
    return item(S.light_svg([None, "on", None]) + "Vas a %d km/h y el semáforo cambia a amarillo cuando estás a unos %d m de la línea de detención. ¿Qué hacés?" % (v, d),
                a, w, "Con amarillo hay que detenerse; solo se sigue si ya estás tan cerca que frenar sería peligroso. Nunca hay que acelerar.")


AGENT = [("con los brazos extendidos hacia los lados y te da el frente", "Detenerte"), ("con los brazos extendidos y te da la espalda", "Detenerte"),
         ("de perfil hacia vos, con los brazos extendidos", "Avanzar con precaución"), ("con un brazo levantado verticalmente", "Prepararte para detenerte")]


def agent(R, lv):
    pos, a = R.choice(AGENT)
    w = pick3(R, [x[1] for x in AGENT] + ["Girar en U", "Tocar la bocina y pasar"], a)
    return item("Un agente de tránsito dirige el cruce. Está %s. ¿Qué debés hacer?" % pos, a, w,
                "Si el agente te da el frente o la espalda, te detenés; si te da el costado (de perfil), podés avanzar. El brazo levantado avisa que va a cambiar.")


ARROWS = [("Con luz roja se enciende una flecha verde hacia la izquierda; vas a girar a la izquierda", "Girar con precaución en el sentido de la flecha"),
          ("Con luz roja se enciende una flecha verde hacia la izquierda; vas a seguir de frente", "Esperar la luz verde"),
          ("La luz está en rojo, no hay flecha y querés girar a la derecha; no hay ninguna señal que lo permita", "Esperar la luz verde"),
          ("La luz está en rojo, no viene nadie y querés girar a la derecha", "Esperar la luz verde"),
          ("La luz está en verde, vas a girar a la derecha y un peatón cruza la calle a la que entrás", "Ceder el paso al peatón y girar después")]


def arrows(R, lv):
    sit, a = R.choice(ARROWS)
    w = pick3(R, [x[1] for x in ARROWS] + ["Pasar si no viene nadie", "Tocar la bocina y pasar"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w,
                "La flecha verde permite avanzar solo en su dirección. Con luz roja no se gira a la derecha: solo se avanza en la dirección de una flecha verde.")


UNITS = [
    U("senales-preventivas", 1, "Señales preventivas: curvas, cruces, lomos de burro y zonas escolares", "Señales preventivas",
      "Examen de manejo: 1000 preguntas sobre señales preventivas: curvas, cruces, incorporaciones, lomos de burro, cruces de ferrocarril, zonas escolares y animales.",
      "El rombo amarillo avisa de un peligro más adelante", "Qué anuncia cada señal preventiva, cómo prepararte con tiempo y cuánto tardás en llegar al peligro.",
      "Señales preventivas del Sistema de Señalización Vial Uniforme (Ley 24.449, anexo L del Decreto 779/95) y manejo ante peligros del camino",
      ["Las <b>señales preventivas</b> son rombos <b>amarillos</b> con el símbolo negro. No prohíben nada: avisan de lo que viene para que te prepares.",
       "Se colocan <b>antes</b> del peligro. Al verlas, poné más atención y bajá la velocidad si hace falta, sobre todo en curvas, lomos de burro y zonas escolares.",
       "En un <b>cruce de ferrocarril</b> el tren siempre tiene la preferencia: mirá, escuchá y detenete si viene."],
      [("Vas a 72 km/h y la señal está a 200 m del peligro. ¿En cuánto tiempo llegás?", ["72 ÷ 3,6 = 20 m por segundo", "200 ÷ 20 = 10 segundos"], "Unos 10 segundos")],
      ["Esperar a ver el peligro para bajar la velocidad.", "Dar un volantazo ante un animal en el camino.", "Cruzar las vías porque el tren «todavía está lejos»."],
      [("¿Una señal preventiva obliga a detenerse?", "No. Avisa de un peligro. Vos decidís cómo adaptarte: más atención y, si hace falta, menos velocidad."),
       ("¿De qué color son las señales preventivas?", "Son rombos con el fondo amarillo y el símbolo negro. Las de obra son parecidas, pero naranjas.")],
      dict(qa=P_QA, tf=P_TF, topic="las señales preventivas"),
      [(14, ctx(Q.meaning(P_), GEN)), (10, ctx(Q.action(P_), GEN)), (8, ctx(Q.name(P_), GEN)), (12, Q.pick(P_, ALL)), (8, Q.odd_kind(P_, ALL)),
       (6, Q.pair(P_)), (10, ctx(hazard, WX)), (12, ctx(dist_time, GEN)), (10, ctx(prep, WX))]),
    U("senales-reglamentarias", 2, "Señales reglamentarias: PARE, ceda el paso, velocidad y giros", "Señales reglamentarias",
      "Examen de manejo: 1000 preguntas sobre señales reglamentarias: PARE, ceda el paso, límites de velocidad, giros prohibidos y estacionamiento.",
      "El anillo rojo limita; con franja roja, prohíbe", "PARE y ceda el paso, a quién ceder el paso con un PARE, los límites de velocidad y las prohibiciones.",
      "Señales reglamentarias del Sistema de Señalización Vial Uniforme (Ley 24.449, anexo L del Decreto 779/95)",
      ["Las <b>señales reglamentarias</b> son casi todas placas blancas con un <b>anillo rojo</b>. Con <b>franja roja</b> diagonal, lo que muestra está prohibido.",
       "El <b>PARE</b> es un octágono rojo: te detenés por completo aunque no venga nadie. El <b>ceda el paso</b> es un triángulo invertido: te detenés solo si hace falta.",
       "Con un <b>PARE</b> se cede el paso a toda la otra calle, aunque venga por la izquierda."],
      [("La señal dice 60 y tu velocímetro marca 72 km/h. ¿Superás el límite?", ["72 − 60 = 12", "Vas 12 km/h por encima"], "Sí, en 12 km/h")],
      ["Pasar el PARE despacio sin detenerse.", "Creer que la velocidad de la señal es la velocidad obligatoria.", "Girar en U donde una señal lo prohíbe."],
      [("¿Qué diferencia hay entre PARE y ceda el paso?", "En el PARE siempre te detenés por completo. En el ceda el paso solo te detenés si viene alguien por la otra vía."),
       ("¿Puedo detenerme un momento donde está prohibido estacionarse?", "Sí, para que suba o baje alguien, si es breve y no dejás el auto solo.")],
      dict(qa=R_QA, tf=R_TF, topic="las señales reglamentarias"),
      [(12, ctx(Q.meaning(R_), GEN)), (10, ctx(Q.action(R_), GEN)), (6, Q.name(R_)), (10, Q.pick(R_, ALL)), (5, Q.odd_kind(R_, ALL)),
       (5, Q.pair(R_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (12, ctx(turn_scene, GEN)),
       (12, ctx(four_way, GEN))]),
    U("senales-informativas-y-transitorias", 3, "Señales informativas y transitorias: destinos, servicios y obras", "Señales informativas y transitorias",
      "Examen de manejo: 1000 preguntas sobre señales informativas y de obra: destinos, servicios, kilometraje, obras y desvíos.",
      "Verde para destinos, azul para servicios, naranja para obras", "Los colores de las señales informativas, cómo usar el kilometraje al pedir ayuda y cómo pasar por una zona de obras.",
      "Señales informativas y transitorias del Sistema de Señalización Vial Uniforme (Ley 24.449)",
      ["Las <b>señales informativas</b> orientan: <b>verde</b> para destinos, <b>azul</b> para servicios (hospital, estación de servicio) .",
       "La <b>señal de kilometraje</b> dice en qué kilómetro estás; sirve para dar tu ubicación si pedís ayuda.",
       "Las <b>señales de obra</b> son <b>naranjas</b>. En una obra mandan el personal y estas señales: bajá la velocidad y seguí las desviaciones."],
      [("Pasaste el kilómetro 125 y avanzaste 8 km en el sentido en que aumentan. ¿Dónde estás?", ["125 + 8 = 133"], "En el kilómetro 133")],
      ["Confundir una señal naranja de obra con una preventiva amarilla.", "Cambiar de carril al último momento por no leer la señal de destino.", "Acelerar en una obra para salir pronto."],
      [("¿Por qué sirve la señal de kilometraje?", "Porque al pedir ayuda podés decir el camino y el kilómetro en que estás, y la ayuda llega más rápido."),
       ("¿Qué hago si un trabajador de la obra me indica «PARE» con su paleta?", "Te detenés y esperás a que te indique «SIGA».")],
      dict(qa=I_QA, tf=I_TF, topic="las señales informativas y de obra"),
      [(12, ctx(Q.meaning(I_ + O_), GEN)), (10, ctx(Q.action(I_ + O_), GEN)), (6, Q.name(I_ + O_)), (10, Q.pick(I_ + O_, ALL)), (6, Q.odd_kind(I_ + O_, ALL)),
       (5, Q.pair(I_ + O_)), (4, Q.group_of(ALL)), (6, Q.shape), (12, ctx(direction, GEN)), (14, ctx(km_post, GEN)), (14, ctx(obra, WX))]),
    U("semaforos-y-marcas-en-el-pavimento", 4, "Semáforos, agentes y marcas en el pavimento", "Semáforos y marcas en el pavimento",
      "Examen de manejo: 1000 preguntas sobre semáforos, agentes de tránsito y marcas en el pavimento: luz amarilla, luces intermitentes, flechas, líneas centrales y sendas peatonales.",
      "Primero el agente, luego el semáforo y luego las señales", "El significado de cada luz, las indicaciones del agente, los giros con flecha y qué líneas se pueden cruzar.",
      "Semáforos, indicaciones de los agentes y marcas en el pavimento (Ley 24.449, arts. 36 y 44)",
      ["La <b>luz amarilla</b> anuncia el rojo: detenete, salvo que ya no puedas frenar con seguridad.",
       "Las indicaciones del <b>agente de tránsito</b> mandan sobre el semáforo, y el semáforo sobre las señales y las marcas.",
       "La línea central <b>amarilla continua</b> no se cruza; la <b>discontinua</b> se puede cruzar si no hay peligro. En la <b>senda peatonal</b> los peatones tienen preferencia."],
      [("El semáforo está en verde pero el agente te indica que te detengas. ¿Qué hacés?", ["El agente y el semáforo dicen cosas distintas", "Manda el agente"], "Te detenés")],
      ["Acelerar con la luz amarilla.", "Girar a la derecha con luz roja.", "Cruzar la línea amarilla continua para adelantarse."],
      [("¿Se puede girar a la derecha con luz roja?", "No. Con luz roja se espera la verde; solo se avanza en la dirección de una flecha verde encendida."),
       ("¿Qué hago si el semáforo está apagado?", "Bajá la velocidad y cruzá con precaución, respetando las señales, la preferencia y las indicaciones de los agentes.")],
      dict(qa=M_QA, tf=M_TF, topic="los semáforos y las marcas en el pavimento", w_roman=3, w_count=2),
      [(12, ctx(Q.lights, GEN)), (8, Q.sequence), (14, ctx(Q.lane, GEN)), (14, ctx(amber, WX)), (12, ctx(agent, GEN)), (12, ctx(arrows, GEN)), (6, Q.shape)]),
]
