# -*- coding: utf-8 -*-
"""Examen de manejo (México), parte 1: señales preventivas, restrictivas, informativas y de obra, semáforos y marcas en el pavimento (drv.py mx senales-de-transito)."""
import drv
import mx_drv_signs as S
import mx_drv_q as Q
from sci_common import item
from us_dmv import near, cap, dot

P_, R_, I_, O_ = S.keys("P"), S.keys("R"), S.keys("I"), S.keys("O")
ALL = list(S.SIGNS)
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def U(*a, **k):
    return drv.U("mx", *a, **k)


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
    return ("%." + str(d) + "f") % x


GEN = ["", "Manejas el auto de tu familia.", "Vas al trabajo en auto.", "Llevas a tus hijos a la escuela.", "Haces prácticas con tu instructor de manejo.",
       "Manejas un auto rentado.", "Vas de viaje por carretera.", "Llevas a dos pasajeros.", "Acabas de sacar tu licencia."]
WX = ["", "Es de noche.", "Está lloviendo.", "Hay neblina.", "Es muy temprano.", "El sol está bajo y te deslumbra.", "El pavimento está mojado.", "Ya está oscureciendo."]


# ================================================================ preventivas
P_QA = [
    ("¿Qué forma y color tienen las señales preventivas?", "Un rombo con el fondo amarillo y el símbolo negro",
     ["Una placa blanca con un anillo rojo", "Un rectángulo con el fondo verde", "Un octágono rojo"],
     "Las señales preventivas avisan de un peligro o de una situación que viene más adelante. Son rombos amarillos con el símbolo negro."),
    ("¿Qué te pide una señal preventiva?", "Más atención y, si hace falta, bajar la velocidad", ["Detenerte siempre", "Tocar el claxon",
     "Encender las luces altas"], "Una señal preventiva no prohíbe nada: avisa para que te prepares."),
    ("¿Dónde se colocan las señales preventivas?", "Antes del peligro, para que haya tiempo de prepararse", ["Justo encima del peligro",
     "Después del peligro", "Solo en las ciudades"], "Se ponen antes del lugar peligroso, a una distancia que depende de la velocidad del camino."),
    ("¿Qué haces ante la señal «Zona escolar»?", "Bajo la velocidad y estoy listo para detenerme", ["Toco el claxon para que se aparten los niños",
     "Acelero para pasar rápido", "Enciendo las luces intermitentes y sigo igual"],
     "Las niñas y los niños pueden cruzar sin mirar. Ir despacio permite frenar a tiempo."),
    ("Un animal cruza de pronto delante de ti en la carretera. ¿Qué haces?", "Freno con fuerza manteniendo el volante derecho",
     ["Doy un volantazo", "Acelero para pasar antes", "Suelto el volante y espero"],
     "Un volantazo puede sacarte del camino o llevarte al carril contrario. Es mejor frenar sin cambiar de dirección."),
    ("¿Qué significa la señal «Superficie derrapante»?", "Que el camino puede estar resbaloso, sobre todo si está mojado",
     ["Que hay un autolavado", "Que se prohíbe rebasar", "Que el camino termina"], "Baja la velocidad y evita frenar o girar de golpe."),
    ("¿Qué haces antes de una pendiente peligrosa de bajada?", "Uso una velocidad baja y el freno de motor",
     ["Pongo el carro en neutral para ahorrar gasolina", "Freno sin soltar hasta abajo", "Meto la velocidad más alta"],
     "El freno de motor retiene el auto. Frenar todo el tiempo calienta los frenos y los hace menos eficaces."),
    ("¿Qué haces al ver la señal «Cruce de ferrocarril»?", "Bajo la velocidad, miro y escucho; me detengo si viene un tren",
     ["Acelero para cruzar rápido", "Toco el claxon y cruzo sin mirar", "Me detengo siempre un minuto"],
     "El tren no puede frenar a tiempo: siempre tiene preferencia."),
    ("¿Qué indica la señal «Reductor de velocidad»?", "Que más adelante hay un tope", ["Que el camino se acaba", "Que hay una caseta de cobro",
     "Que la velocidad mínima es 40 km/h"], "Reduce mucho la velocidad antes del tope para no dañar el auto ni perder el control."),
    ("¿Qué significa la señal «Incorporación de tránsito»?", "Que más adelante se une tránsito de otro carril", ["Que termina el camino",
     "Que hay una glorieta", "Que se prohíbe dar vuelta"], "Vigila a los vehículos que se incorporan y deja espacio."),
    ("¿Qué haces ante la señal «Ganado»?", "Bajo la velocidad y vigilo los bordes del camino", ["Toco el claxon sin parar",
     "Enciendo las luces altas aunque venga alguien", "Acelero"], "Pueden cruzar vacas, caballos u otros animales de granja."),
    ("¿Qué indica la señal «Alto próximo»?", "Que más adelante hay una señal de ALTO", ["Que ya debes detenerte aquí",
     "Que se acaba el límite de velocidad", "Que hay un semáforo descompuesto"], "Avisa con tiempo para que bajes la velocidad y hagas alto donde está la señal."),
]
P_TF = [
    "las señales preventivas son rombos con el fondo [amarillo|verde|azul|blanco]",
    "una señal preventiva [avisa de un peligro|prohíbe pasar|indica un servicio|marca un destino]",
    "el tren tiene [siempre la preferencia en un cruce|preferencia solo de noche|que ceder el paso a los autos|preferencia solo si toca el silbato]",
    "en una bajada larga conviene usar [el freno de motor|el neutral|solo el freno de mano|la velocidad más alta]",
    "en una superficie derrapante hay que evitar [frenar y girar de golpe|bajar la velocidad|tomar el volante con las dos manos|mirar lejos]",
    "la señal «Zona escolar» pide [bajar la velocidad y estar listo para detenerse|tocar el claxon|acelerar para pasar rápido|encender las luces altas]",
    "la señal «Reductor de velocidad» avisa de [un tope|una caseta de cobro|un puente angosto|una glorieta]",
    "ante un animal en el camino conviene [frenar fuerte sin cambiar de dirección|dar un volantazo|acelerar|soltar el volante]",
    "la señal «Curva cerrada» pide [bajar mucho la velocidad antes de la curva|frenar dentro de la curva|rebasar antes de la curva|cambiar al carril izquierdo]",
    "la señal «Puente angosto» indica que el puente es [más angosto que el camino|más ancho que el camino|solo para peatones|de cuota]",
    ("una señal preventiva pide más atención", "una señal preventiva obliga siempre a hacer alto"),
    ("antes de un cruce de ferrocarril hay que mirar y escuchar", "en un cruce de ferrocarril se puede pasar si el tren todavía está lejos y suena el silbato"),
    ("en un estrechamiento puede ser necesario esperar a los que vienen de frente", "en un estrechamiento siempre tienes la preferencia"),
]

HAZ = [("curva-derecha", "Una curva a la derecha"), ("curva-izquierda", "Una curva a la izquierda"), ("curva-cerrada", "Una curva muy cerrada"),
       ("camino-sinuoso", "Varias curvas seguidas"), ("incorporacion", "Tránsito que se incorpora"), ("cruce-caminos", "Un cruce de caminos"),
       ("glorieta-p", "Una glorieta"), ("semaforo-p", "Un semáforo"), ("superficie-derrapante", "Un camino resbaloso"), ("peatones-p", "Peatones que cruzan"),
       ("ciclistas-p", "Ciclistas"), ("pendiente", "Una bajada pronunciada"), ("puente-angosto", "Un puente angosto"), ("cruce-ferrocarril", "Las vías del tren"),
       ("zona-escolar", "Niñas y niños que pueden cruzar"), ("reductor", "Un tope"), ("ganado", "Animales de granja"), ("entronque-t", "El fin del camino en T"),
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
    return item(S.one(k) + "Vas a %d km/h y ves esta señal a %d m del lugar que anuncia. Si no bajas la velocidad, ¿en cuánto tiempo llegas?" % (v, d),
                a, w[:3], "%d km/h ≈ %s m/s (se divide entre 3.6). %d ÷ %s ≈ %d segundos." % (v, dec(ms), d, dec(ms), s))


CURVE = [("una curva cerrada", "Bajar la velocidad antes de entrar a la curva"), ("una bajada pronunciada", "Usar una velocidad baja y el freno de motor"),
         ("un tope", "Bajar mucho la velocidad antes del tope"), ("un puente angosto", "Ver si viene alguien de frente antes de entrar"),
         ("un cruce de ferrocarril", "Mirar y escuchar por si viene un tren"), ("una zona escolar", "Vigilar a las niñas y los niños que puedan cruzar"),
         ("un camino resbaloso", "Evitar frenar y girar de golpe")]


def prep(R, lv):
    what, a = R.choice(CURVE)
    w = pick3(R, [x[1] for x in CURVE] + ["Acelerar para pasar rápido", "Tocar el claxon sin parar"], a)
    return item("Una señal preventiva te avisa de %s. ¿Qué es lo más importante?" % what, a, w,
                "Las señales preventivas avisan con tiempo para que adaptes tu manejo. Ante %s: %s." % (what, a.lower()))


# ================================================================ restrictivas
R_QA = [
    ("¿Qué debes hacer ante una señal de ALTO?", "Detenerme por completo y avanzar solo cuando el paso esté libre",
     ["Detenerme solo si viene alguien", "Pasar despacio sin detenerme si está libre", "Tocar el claxon y seguir"],
     "En el ALTO la detención es obligatoria, aunque no venga nadie: las llantas deben quedar quietas antes de la raya de alto."),
    ("¿Qué forma tiene la señal de ALTO?", "Un octágono rojo", ["Un triángulo con el vértice hacia abajo", "Un rombo amarillo", "Un círculo azul"],
     "Es la única señal con forma de octágono."),
    ("¿Qué debes hacer ante la señal «Ceda el paso»?", "Ceder el paso y detenerme solo si es necesario", ["Detenerme siempre tres segundos",
     "Acelerar para entrar antes", "Tocar el claxon para avisar"], "En el «Ceda el paso» te detienes solo si se acerca alguien por la otra vía."),
    ("¿Cómo son las señales restrictivas?", "Placas blancas con un anillo rojo y el símbolo negro", ["Rombos amarillos", "Rectángulos verdes",
     "Rombos naranjas"], "Las señales restrictivas indican limitaciones o prohibiciones; casi todas son placas blancas con un anillo rojo."),
    ("¿Qué indica la franja roja diagonal en una señal restrictiva?", "Que lo que muestra el símbolo está prohibido", ["Que es solo una recomendación",
     "Que la señal ya no vale", "Que vale solo de noche"], "Con franja, la señal prohíbe; sin franja, indica una obligación o una restricción."),
    ("¿Qué significa una placa con una «E» cruzada por una franja roja?", "Prohibido estacionarse", ["Estacionamiento permitido", "Entrada prohibida",
     "Escuela cercana"], "La «E» es de estacionamiento; con la franja roja, está prohibido."),
    ("Con la señal «Prohibido estacionarse», ¿puedes detenerte un momento para que baje un pasajero?", "Sí, si es breve y no dejas el auto",
     ["No, nunca", "Sí, pero solo de noche", "Sí, durante una hora"], "La señal prohíbe dejar el vehículo estacionado; una parada breve con el conductor en el auto no es estacionarse."),
    ("¿Qué significa la señal «Prohibido rebasar»?", "Que no puedes rebasar a otros vehículos en ese tramo", ["Que no puedes cambiar de carril nunca",
     "Que la velocidad máxima es 40 km/h", "Que debes rebasar por la derecha"], "Quédate detrás del vehículo de adelante hasta que termine la prohibición."),
    ("¿Qué significa la señal «Conserve su derecha»?", "Que hay que pasar por la derecha del camellón o del obstáculo", ["Que hay que estacionarse a la derecha",
     "Que está prohibido dar vuelta a la derecha", "Que la calle es de un solo sentido"], "Circula por el lado derecho del camellón."),
    ("¿Qué significa el número de una señal de velocidad?", "La velocidad máxima permitida en km/h", ["La velocidad mínima", "La velocidad recomendada en curvas",
     "La distancia a la siguiente salida"], "No puedes pasar de esa velocidad, y debes ir más despacio si las condiciones lo piden."),
    ("¿Quién tiene la preferencia en un cruce con ALTO en todas las esquinas, si dos autos llegan uno después del otro?", "El que llegó primero",
     ["El auto más grande", "El que toca el claxon", "El que va más rápido"], "Cada uno hace alto y pasan por turno, en el orden en que llegaron («uno y uno»)."),
    ("¿Qué indica la señal «Doble circulación»?", "Que a partir de ahí se circula en los dos sentidos", ["Que hay dos carriles en el mismo sentido",
     "Que se permite rebasar", "Que el camino es de cuota"], "Mantente en tu carril derecho y vigila a los que vienen de frente."),
]
R_TF = [
    "en el ALTO hay que [detenerse por completo|detenerse solo si viene alguien|bajar la velocidad sin detenerse|detenerse solo de noche]",
    "la señal de ALTO es un [octágono|triángulo|círculo|rombo]",
    "la señal «Ceda el paso» es un triángulo con el vértice hacia [abajo|arriba|la izquierda|la derecha]",
    "las señales restrictivas son placas blancas con un anillo [rojo|verde|azul|amarillo]",
    "una franja roja diagonal en una señal restrictiva significa [que está prohibido|que es una recomendación|que la señal ya no vale|que vale solo de día]",
    "la letra de las señales de estacionamiento en México es la [E|P|S|A]",
    "la señal «Prohibido rebasar» muestra [dos autos|un camión|una flecha hacia arriba|una persona]",
    "en un cruce con ALTO en todas las esquinas pasa primero [el que llegó primero|el auto más grande|el que toca el claxon|el que va más rápido]",
    "la señal «Conserve su derecha» pide pasar por [la derecha del camellón|la izquierda del camellón|el acotamiento|el carril contrario]",
    ("una señal de velocidad indica el máximo, no la velocidad obligatoria", "una señal de velocidad indica la velocidad a la que hay que ir siempre"),
    ("el ALTO obliga a detenerse aunque no venga nadie", "en el ALTO basta con bajar la velocidad si no viene nadie"),
]

LIMS = [20, 30, 40, 50, 60, 80, 100, 110]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    v = lim + R.choice([-15, -10, -5, -2, 0, 3, 6, 8, 12, 15, 18, 22, 25, 30, 35, 40])
    if v <= 5:
        return None
    k = R.randrange(3)
    sg = S.one("velocidad-%d" % lim)
    if k == 0:
        if v > lim:
            a = "Sí, en %d km/h" % (v - lim)
        else:
            a = "No, vas dentro del límite"
        w = pick3(R, ["No, vas dentro del límite"] + ["Sí, en %d km/h" % x for x in sorted({abs(v - lim) + 5, abs(v - lim) + 10, max(1, abs(v - lim) - 3), lim // 10, 5})], a)
        return item(sg + "Después de esta señal tu velocímetro marca %d km/h. ¿Rebasas el límite?" % v, a, w,
                    "El número es el máximo: %d km/h. Vas a %d km/h, %s." % (lim, v, "por encima del límite" if v > lim else "dentro del límite"))
    if k == 1:
        a = "%d km/h" % lim
        w = pick3(R, ["%d km/h" % x for x in LIMS + [70, 90, 120] if x != lim], a)
        return item(sg + "¿Cuál es la velocidad máxima después de esta señal?", a, w, "La señal indica que no se puede pasar de %d km/h." % lim)
    a = "Bajar a %d km/h o menos" % lim if v > lim else "Seguir sin pasar de %d km/h" % lim
    w = pick3(R, [a, "Mantener %d km/h si no hay tránsito" % max(v, lim + 10), "Subir a %d km/h para no estorbar" % (lim + 10),
                  "Bajar a %d km/h solo si hay policía" % lim, "Subir a %d km/h si la calle está vacía" % (lim + 20)], a)
    return item(sg + "Vas a %d km/h y aparece esta señal. ¿Qué haces?" % v, a, w,
                "El límite es %d km/h y es obligatorio aunque no haya tránsito ni policía." % lim)


WANT = [("dejar bajar a un pasajero sin salir del auto", True), ("recoger a un niño que te espera en la banqueta", True),
        ("dejar el auto una hora para ir al banco", False), ("ir a comprar tortillas dejando el auto", False), ("dejar el auto toda la noche", False),
        ("bajar una maleta sin alejarte del auto, en un minuto", True)]


def halt_scene(R, lv):
    want, brief = R.choice(WANT)
    a = "Sí" if brief else "No"
    why = ("Es una parada breve con el conductor junto al auto; la señal prohíbe estacionarse, no detenerse un momento." if brief else
           "Dejar el auto y alejarse es estacionarse, y la señal lo prohíbe.")
    w = [x for x in ["Sí", "No", "Solo con las luces intermitentes encendidas", "Solo si pagas el parquímetro"] if x != a]
    return item(S.one("prohibido-estacionarse") + "Hay esta señal. Quieres %s. ¿Está permitido?" % want, a, w, why)


TURN = [("prohibida-vuelta-izquierda", "Seguir de frente o dar vuelta a la derecha"), ("prohibida-vuelta-derecha", "Seguir de frente o dar vuelta a la izquierda"),
        ("prohibida-vuelta-u", "Seguir hasta un retorno permitido"), ("prohibido-seguir-frente", "Dar vuelta a la izquierda o a la derecha")]


def turn_scene(R, lv):
    k, a = R.choice(TURN)
    dest = R.choice(["a tu casa", "al mercado", "a la escuela", "al hospital", "a la gasolinera", "al centro"])
    w = pick3(R, [x[1] for x in TURN] + ["Hacer la maniobra si no viene nadie", "Hacer la maniobra con las intermitentes encendidas"], a)
    return item(S.one(k) + "Vas %s y llegas a una esquina con esta señal. ¿Qué puedes hacer?" % dest, a, w,
                "La señal «%s» indica que %s. %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))


ORDER = [("tú llegas primero y otro auto llega después", "Tú, porque llegaste primero"),
         ("otro auto llega primero y tú después", "El otro auto, porque llegó primero"),
         ("tú vas a seguir de frente y un peatón empieza a cruzar delante de ti", "El peatón"),
         ("tu calle tiene ALTO y la otra no tiene señal", "Los vehículos de la otra calle")]


def four_way(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["El auto más grande", "El que toque primero el claxon"], a)
    return item(S.one("alto") + "Llegas a un cruce. %s. ¿Quién pasa primero?" % cap(sit), a, w,
                "En un cruce con ALTO en todas las esquinas se pasa por turno, en el orden de llegada («uno y uno»). Los peatones tienen preferencia, "
                "y quien tiene ALTO cede el paso a la calle que no lo tiene.")


# ================================================================ informativas y de obra
I_QA = [
    ("¿De qué color son las señales que indican destinos en carreteras?", "Verdes", ["Azules", "Cafés", "Naranjas"],
     "Las señales de destino tienen el fondo verde con letras blancas."),
    ("¿De qué color son las señales de servicios, como un hospital o una gasolinera?", "Azules", ["Verdes", "Rojas", "Amarillas"],
     "Las señales de servicios tienen el fondo azul."),
    ("¿De qué color son las señales de sitios turísticos?", "Cafés", ["Azules", "Verdes", "Rojas"], "Los sitios turísticos y culturales se indican con fondo café."),
    ("¿De qué color son las señales de obras?", "Naranjas", ["Amarillas", "Verdes", "Azules"], "Las señales de obra son de color naranja y avisan de trabajos o desviaciones."),
    ("¿Para qué sirve una señal de kilometraje?", "Para saber en qué kilómetro del camino estás", ["Para saber la velocidad máxima",
     "Para saber cuánto cuesta la caseta", "Para saber cuántos carriles hay"], "Es muy útil para decir dónde estás si pides ayuda."),
    ("¿Qué haces al ver una señal de obra con personas trabajando?", "Bajo la velocidad y obedezco al personal de la obra",
     ["Acelero para salir pronto de la obra", "Toco el claxon para que se aparten", "Rebaso por el acotamiento"],
     "En las obras hay personas y maquinaria cerca del camino."),
    ("¿Qué indica una señal informativa de destino con una flecha?", "La dirección para llegar a esa ciudad o lugar", ["Una prohibición de girar",
     "El inicio de un camino de cuota", "El fin de la velocidad máxima"], "Úsala para elegir con tiempo tu carril."),
    ("¿Qué significa una flecha blanca sobre fondo negro con la leyenda de un solo sentido?", "Que la calle tiene circulación en un solo sentido",
     ["Que hay que dar vuelta obligatoriamente", "Que es una calle cerrada", "Que se permite la vuelta en U"],
     "Solo puedes circular en el sentido de la flecha."),
    ("¿Quién tiene prioridad sobre las señales fijas en una zona de obras?", "Las indicaciones del personal de la obra y las señales de obra",
     ["Las señales verdes de destino", "Ninguna, valen igual", "Lo que diga el GPS"], "Las señales de obra son temporales y reflejan la situación actual del camino."),
    ("¿Qué indica una señal azul con una «H»?", "Que hay un hospital cerca", ["Que hay un hotel", "Que hay un helipuerto", "Que hay que hacer alto"],
     "Cerca de un hospital, maneja con calma y sin hacer ruido innecesario."),
]
I_TF = [
    "las señales de destino tienen el fondo [verde|azul|café|naranja]",
    "las señales de servicios, como un hospital, tienen el fondo [azul|verde|rojo|amarillo]",
    "los sitios turísticos se indican con el fondo [café|azul|verde|amarillo]",
    "las señales de obra son de color [naranja|azul|verde|café]",
    "una señal de kilometraje indica [en qué kilómetro estás|la velocidad máxima|el precio de la caseta|la hora]",
    "una señal azul con una «H» indica [un hospital|un hotel|un helipuerto|un alto]",
    "en una zona de obras hay que obedecer [al personal de la obra|solo a las señales verdes|al GPS|al auto de adelante]",
    "una señal de destino sirve para [elegir el carril con tiempo|saber la velocidad mínima|saber dónde estacionarse|saber la hora]",
    ("las señales de obra son temporales", "las señales de obra son solo un adorno y no hay que hacerles caso"),
    ("la señal de kilometraje ayuda a decir dónde estás al pedir ayuda", "la señal de kilometraje indica cuántos kilómetros faltan para la frontera"),
]

DIRS = [("por una carretera hacia otra ciudad", "Verde"), ("hacia un hospital", "Azul"), ("hacia una zona arqueológica", "Café"),
        ("por una desviación por obras", "Naranja"), ("hacia una gasolinera", "Azul"), ("hacia un pueblo mágico", "Café")]


def direction(R, lv):
    wo, a = R.choice(DIRS)
    w = pick3(R, ["Verde", "Azul", "Café", "Naranja", "Amarillo", "Rojo"], a)
    return item("En México, ¿de qué color es el fondo de una señal que indica la dirección %s?" % wo, a, w,
                "Verde: destinos. Azul: servicios. Café: sitios turísticos. Naranja: obras y desviaciones.")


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


WORK = [("Un trabajador con una paleta te indica «ALTO»", "Detenerme y esperar su indicación"),
        ("Un trabajador con una paleta te indica «SIGA»", "Avanzar despacio y con precaución"),
        ("Hay conos que cierran tu carril", "Pasarme con tiempo al carril abierto y alternarme con los demás"),
        ("Una señal naranja indica desviación", "Seguir la desviación indicada"),
        ("Hay maquinaria trabajando junto al camino", "Dejar más espacio a la maquinaria")]


def obra(R, lv):
    sit, a = R.choice(WORK)
    w = pick3(R, [x[1] for x in WORK] + ["Pasar rápido para salir pronto de la obra", "Rebasar a todos por el acotamiento"], a)
    return item(S.one(R.choice(O_)) + "Entras a una zona de obras. %s. ¿Qué haces?" % sit, a, w,
                "En las obras mandan el personal de la obra y las señales de obra. Ir despacio protege a quienes trabajan.")


# ================================================================ semáforos y marcas
M_QA = [
    ("¿Qué significa la luz amarilla del semáforo?", "Detenerse antes del cruce, salvo que ya estés tan cerca que no puedas frenar con seguridad",
     ["Acelerar para pasar antes del rojo", "Que va a cambiar a verde", "Que solo pueden pasar los que dan vuelta"],
     "El amarillo avisa que viene el rojo. No es una invitación a acelerar."),
    ("¿Qué indica la luz verde intermitente?", "Que la luz está por cambiar a amarilla", ["Que hay que acelerar", "Que el semáforo está descompuesto",
     "Que tienes preferencia total"], "Es un aviso para que te prepares a detenerte."),
    ("¿Qué significa la luz amarilla intermitente?", "Pasar con precaución, cediendo el paso a quien corresponda", ["Detenerse siempre",
     "Tienes preferencia total", "El cruce está cerrado"], "Muchos semáforos funcionan así de noche o cuando no hay mucho tránsito."),
    ("¿Qué significa la luz roja intermitente?", "Hacer alto total y avanzar cuando sea seguro, como en un ALTO", ["Seguir sin detenerse",
     "Esperar a que cambie a verde", "Dar vuelta solo a la derecha"], "Funciona igual que una señal de ALTO."),
    ("Un agente de tránsito te indica que avances, pero el semáforo está en rojo. ¿Qué haces?", "Obedezco al agente y avanzo",
     ["Espero a que cambie a verde", "Toco el claxon para que el agente se quite", "Me echo en reversa"],
     "Las indicaciones del agente están por encima del semáforo, de las señales y de las marcas."),
    ("Das vuelta con luz verde y un peatón cruza la calle a la que entras. ¿Qué haces?", "Le cedo el paso", ["Toco el claxon para que se apure",
     "Paso delante de él si tengo verde", "Doy la vuelta rápido antes de que llegue"], "Al dar vuelta, los peatones que cruzan tienen preferencia."),
    ("¿Qué indica la raya de alto?", "El lugar donde debes detenerte antes del cruce o del paso peatonal", ["El inicio de un carril de rebase",
     "El final de la calle", "El lugar para estacionarse"], "Detente antes de la raya, sin invadir el paso de peatones."),
    ("¿Qué significan las franjas blancas anchas pintadas a lo ancho de la calle (cebra)?", "Un cruce peatonal", ["Un lugar de estacionamiento",
     "Un carril para bicicletas", "Un tope"], "En el cruce peatonal los peatones tienen preferencia."),
    ("¿Se puede circular sobre una zona con rayas diagonales (zona achurada)?", "No, no se debe circular ni estacionar sobre ella",
     ["Sí, si no hay tránsito", "Sí, para rebasar", "Sí, de noche"], "La zona achurada separa carriles o protege una zona: no se usa para circular."),
    ("¿Qué significa una guarnición pintada de amarillo?", "Que está prohibido estacionarse ahí", ["Que es estacionamiento de pago",
     "Que es zona de carga permitida", "Que es parada de taxis"], "La guarnición amarilla indica que no se puede estacionar."),
    ("¿Puedes entrar a un cruce con luz verde si del otro lado no hay espacio para tu auto?", "No, espero para no bloquear el cruce",
     ["Sí, siempre con verde", "Sí, si toco el claxon", "Sí, si voy rápido"], "Quedarte en medio del cruce bloquea el paso de los demás."),
]
M_TF = [
    "con la luz amarilla hay que [detenerse si se puede hacer con seguridad|acelerar para pasar|tocar el claxon|dar vuelta]",
    "la luz verde intermitente avisa que la luz está por cambiar a [amarilla|roja de inmediato|verde fija|apagarse]",
    "la luz roja intermitente funciona como [un ALTO|un ceda el paso|una luz verde|una señal de obra]",
    "las indicaciones del agente de tránsito están por encima [del semáforo|de nada|solo de las marcas|solo de noche]",
    "la raya central que separa los sentidos de circulación es de color [amarillo|blanco|azul|rojo]",
    "una raya central continua [no se puede cruzar|se puede cruzar si no hay tránsito|se puede cruzar de noche|se puede cruzar para rebasar camiones]",
    "una raya central discontinua [se puede cruzar si no hay peligro|nunca se puede cruzar|solo la cruzan los autobuses|indica un tope]",
    "una guarnición amarilla indica que está prohibido [estacionarse|caminar|circular|tocar el claxon]",
    "en el cruce peatonal tienen la preferencia [los peatones|los autos|los camiones|los que van más rápido]",
    ("al dar vuelta con luz verde hay que ceder el paso a los peatones que cruzan", "con luz verde los peatones deben esperar a que pasen todos los autos"),
    ("no se debe entrar a un cruce si no hay espacio para salir de él", "con luz verde se puede quedar uno en medio del cruce"),
]

AMBER = [(10, 50, "Seguir con precaución: ya no puedes frenar con seguridad"), (60, 60, "Detenerme antes de la raya de alto"),
         (25, 40, "Seguir con precaución: ya no puedes frenar con seguridad"), (80, 50, "Detenerme antes de la raya de alto"),
         (45, 40, "Detenerme antes de la raya de alto"), (15, 60, "Seguir con precaución: ya no puedes frenar con seguridad"),
         (100, 70, "Detenerme antes de la raya de alto"), (70, 60, "Detenerme antes de la raya de alto")]


def amber(R, lv):
    d, v, a = R.choice(AMBER)
    w = pick3(R, ["Seguir con precaución: ya no puedes frenar con seguridad", "Detenerme antes de la raya de alto",
                  "Acelerar para pasar antes del rojo", "Frenar de golpe aunque estés encima de la raya"], a)
    return item(S.light_svg([None, "on", None]) + "Vas a %d km/h y el semáforo cambia a amarillo cuando estás a unos %d m de la raya de alto. ¿Qué haces?" % (v, d),
                a, w, "Con amarillo hay que detenerse; solo se sigue si ya estás tan cerca que frenar sería peligroso. Nunca hay que acelerar.")


AGENT = [("con los brazos extendidos hacia los lados y te da el frente", "Detenerte"), ("con los brazos extendidos y te da la espalda", "Detenerte"),
         ("de perfil hacia ti, con los brazos extendidos", "Avanzar con precaución"), ("con un brazo levantado verticalmente", "Prepararte para detenerte")]


def agent(R, lv):
    pos, a = R.choice(AGENT)
    w = pick3(R, [x[1] for x in AGENT] + ["Dar vuelta en U", "Tocar el claxon y pasar"], a)
    return item("Un agente de tránsito dirige el cruce. Está %s. ¿Qué debes hacer?" % pos, a, w,
                "Si el agente te da el frente o la espalda, te detienes; si te da el costado (de perfil), puedes avanzar. El brazo levantado avisa que va a cambiar.")


ARROWS = [("Con luz roja se enciende una flecha verde hacia la izquierda; vas a dar vuelta a la izquierda", "Dar vuelta con precaución en el sentido de la flecha"),
          ("Con luz roja se enciende una flecha verde hacia la izquierda; vas a seguir de frente", "Esperar la luz verde"),
          ("La luz está en rojo, no hay flecha y quieres dar vuelta a la derecha; no hay ninguna señal que lo permita", "Esperar la luz verde"),
          ("La luz está en rojo y una placa dice «Vuelta derecha continua»; quieres dar vuelta a la derecha", "Dar vuelta con precaución, cediendo el paso a peatones y autos")]


def arrows(R, lv):
    sit, a = R.choice(ARROWS)
    w = pick3(R, [x[1] for x in ARROWS] + ["Pasar si no viene nadie", "Tocar el claxon y pasar"], a)
    return item("%s. ¿Qué haces?" % sit, a, w,
                "La flecha verde permite avanzar solo en su dirección. Con luz roja no se da vuelta a la derecha salvo que una señal lo permita.")


UNITS = [
    U("senales-preventivas", 1, "Señales preventivas: curvas, cruces, topes y zonas escolares", "Señales preventivas",
      "Examen de manejo: 1000 preguntas sobre señales preventivas: curvas, cruces, incorporaciones, topes, cruces de ferrocarril, zonas escolares y animales.",
      "El rombo amarillo avisa de un peligro más adelante", "Qué anuncia cada señal preventiva, cómo prepararte con tiempo y cuánto tardas en llegar al peligro.",
      "Señales preventivas de la NOM-034-SCT2-2011 y manejo ante peligros del camino",
      ["Las <b>señales preventivas</b> son rombos <b>amarillos</b> con el símbolo negro. No prohíben nada: avisan de lo que viene para que te prepares.",
       "Se colocan <b>antes</b> del peligro. Al verlas, pon más atención y baja la velocidad si hace falta, sobre todo en curvas, topes y zonas escolares.",
       "En un <b>cruce de ferrocarril</b> el tren siempre tiene la preferencia: mira, escucha y detente si viene."],
      [("Vas a 72 km/h y la señal está a 200 m del peligro. ¿En cuánto tiempo llegas?", ["72 ÷ 3.6 = 20 m por segundo", "200 ÷ 20 = 10 segundos"], "Unos 10 segundos")],
      ["Esperar a ver el peligro para bajar la velocidad.", "Dar un volantazo ante un animal en el camino.", "Cruzar las vías porque el tren «todavía está lejos»."],
      [("¿Una señal preventiva obliga a detenerse?", "No. Avisa de un peligro. Tú decides cómo adaptarte: más atención y, si hace falta, menos velocidad."),
       ("¿De qué color son las señales preventivas?", "Son rombos con el fondo amarillo y el símbolo negro. Las de obra son parecidas, pero naranjas.")],
      dict(qa=P_QA, tf=P_TF, topic="las señales preventivas"),
      [(14, ctx(Q.meaning(P_), GEN)), (10, ctx(Q.action(P_), GEN)), (8, ctx(Q.name(P_), GEN)), (12, Q.pick(P_, ALL)), (8, Q.odd_kind(P_, ALL)),
       (6, Q.pair(P_)), (10, ctx(hazard, WX)), (12, ctx(dist_time, GEN)), (10, ctx(prep, WX))]),
    U("senales-restrictivas", 2, "Señales restrictivas: ALTO, ceda el paso, velocidad y vueltas", "Señales restrictivas",
      "Examen de manejo: 1000 preguntas sobre señales restrictivas: ALTO, ceda el paso, uno y uno, límites de velocidad, vueltas prohibidas y estacionamiento.",
      "El anillo rojo limita; con franja roja, prohíbe", "ALTO y ceda el paso, el orden en un cruce con ALTO en todas las esquinas, los límites de velocidad y las prohibiciones.",
      "Señales restrictivas de la NOM-034-SCT2-2011",
      ["Las <b>señales restrictivas</b> son casi todas placas blancas con un <b>anillo rojo</b>. Con <b>franja roja</b> diagonal, lo que muestra está prohibido.",
       "El <b>ALTO</b> es un octágono rojo: te detienes por completo aunque no venga nadie. El <b>ceda el paso</b> es un triángulo invertido: te detienes solo si hace falta.",
       "En un cruce con ALTO en todas las esquinas se pasa por turno, en el orden de llegada («<b>uno y uno</b>»)."],
      [("La señal dice 60 y tu velocímetro marca 72 km/h. ¿Rebasas el límite?", ["72 − 60 = 12", "Vas 12 km/h por encima"], "Sí, en 12 km/h")],
      ["Pasar el ALTO despacio sin detenerse.", "Creer que la velocidad de la señal es la velocidad obligatoria.", "Dar vuelta en U donde una señal lo prohíbe."],
      [("¿Qué diferencia hay entre ALTO y ceda el paso?", "En el ALTO siempre te detienes por completo. En el ceda el paso solo te detienes si viene alguien por la otra vía."),
       ("¿Puedo detenerme un momento donde está prohibido estacionarse?", "Sí, para que suba o baje alguien, si es breve y no dejas el auto solo.")],
      dict(qa=R_QA, tf=R_TF, topic="las señales restrictivas"),
      [(12, ctx(Q.meaning(R_), GEN)), (10, ctx(Q.action(R_), GEN)), (6, Q.name(R_)), (10, Q.pick(R_, ALL)), (5, Q.odd_kind(R_, ALL)),
       (5, Q.pair(R_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (12, ctx(turn_scene, GEN)),
       (12, ctx(four_way, GEN))]),
    U("senales-informativas-y-de-obra", 3, "Señales informativas y de obra: destinos, servicios y desviaciones", "Señales informativas y de obra",
      "Examen de manejo: 1000 preguntas sobre señales informativas y de obra: destinos, servicios, sitios turísticos, kilometraje, obras y desviaciones.",
      "Verde para destinos, azul para servicios, naranja para obras", "Los colores de las señales informativas, cómo usar el kilometraje al pedir ayuda y cómo pasar por una zona de obras.",
      "Señales informativas y de obra de la NOM-034-SCT2-2011",
      ["Las <b>señales informativas</b> orientan: <b>verde</b> para destinos, <b>azul</b> para servicios (hospital, gasolinera) y <b>café</b> para sitios turísticos.",
       "La <b>señal de kilometraje</b> dice en qué kilómetro estás; sirve para dar tu ubicación si pides ayuda.",
       "Las <b>señales de obra</b> son <b>naranjas</b>. En una obra mandan el personal y estas señales: baja la velocidad y sigue las desviaciones."],
      [("Pasaste el kilómetro 125 y avanzaste 8 km en el sentido en que aumentan. ¿Dónde estás?", ["125 + 8 = 133"], "En el kilómetro 133")],
      ["Confundir una señal naranja de obra con una preventiva amarilla.", "Cambiar de carril al último momento por no leer la señal de destino.", "Acelerar en una obra para salir pronto."],
      [("¿Por qué sirve la señal de kilometraje?", "Porque al pedir ayuda puedes decir el camino y el kilómetro en que estás, y la ayuda llega más rápido."),
       ("¿Qué hago si un trabajador de la obra me indica «ALTO» con su paleta?", "Te detienes y esperas a que te indique «SIGA».")],
      dict(qa=I_QA, tf=I_TF, topic="las señales informativas y de obra"),
      [(12, ctx(Q.meaning(I_ + O_), GEN)), (10, ctx(Q.action(I_ + O_), GEN)), (6, Q.name(I_ + O_)), (10, Q.pick(I_ + O_, ALL)), (6, Q.odd_kind(I_ + O_, ALL)),
       (5, Q.pair(I_ + O_)), (4, Q.group_of(ALL)), (6, Q.shape), (12, ctx(direction, GEN)), (14, ctx(km_post, GEN)), (14, ctx(obra, WX))]),
    U("semaforos-y-marcas-en-el-pavimento", 4, "Semáforos, agentes y marcas en el pavimento", "Semáforos y marcas en el pavimento",
      "Examen de manejo: 1000 preguntas sobre semáforos, agentes de tránsito y marcas en el pavimento: luz amarilla, verde intermitente, flechas, rayas centrales y cruces peatonales.",
      "Primero el agente, luego el semáforo y luego las señales", "El significado de cada luz, las indicaciones del agente, las vueltas con flecha y qué rayas se pueden cruzar.",
      "Semáforos, indicaciones de los agentes y marcas en el pavimento (NOM-034-SCT2-2011)",
      ["La <b>luz amarilla</b> anuncia el rojo: detente, salvo que ya no puedas frenar con seguridad. El <b>verde intermitente</b> avisa que viene el amarillo.",
       "Las indicaciones del <b>agente de tránsito</b> mandan sobre el semáforo, y el semáforo sobre las señales y las marcas.",
       "La raya central <b>amarilla continua</b> no se cruza; la <b>discontinua</b> se puede cruzar si no hay peligro. En el <b>cruce peatonal</b> los peatones tienen preferencia."],
      [("El semáforo está en verde pero el agente te indica que te detengas. ¿Qué haces?", ["El agente y el semáforo dicen cosas distintas", "Manda el agente"], "Te detienes")],
      ["Acelerar con la luz amarilla.", "Dar vuelta a la derecha con rojo sin una señal que lo permita.", "Cruzar la raya amarilla continua para rebasar."],
      [("¿Se puede dar vuelta a la derecha con luz roja?", "Solo donde una señal lo permite (por ejemplo «Vuelta derecha continua»), después de cederle el paso a peatones y autos."),
       ("¿Qué hago si el semáforo está apagado?", "Baja la velocidad y cruza con precaución, respetando las señales, la preferencia y las indicaciones de los agentes.")],
      dict(qa=M_QA, tf=M_TF, topic="los semáforos y las marcas en el pavimento", w_roman=3, w_count=2),
      [(12, ctx(Q.lights, GEN)), (8, Q.sequence), (14, ctx(Q.lane, GEN)), (14, ctx(amber, WX)), (12, ctx(agent, GEN)), (12, ctx(arrows, GEN)), (6, Q.shape)]),
]
