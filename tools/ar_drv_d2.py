# -*- coding: utf-8 -*-
"""Examen de manejo (la Argentina), parte 2: velocidad y distancia, preferencia y rotondas, adelantamiento y rutas, giros y estacionamiento (drv.py ar reglas-de-transito)."""
import drv
import ar_drv_signs as S
import ar_drv_q as Q
from sci_common import item
from us_dmv import near, cap
from ar_drv_d1 import ctx, pick3, dec, GEN, WX


def U(*a, **k):
    return drv.U("ar", *a, **k)


def wl(R, vals, a, fmt):
    out = []
    for v in vals:
        s = fmt(v)
        if s != fmt(a) and s not in out:
            out.append(s)
    R.shuffle(out)
    return out[:3] if len(out) >= 3 else None


# ================================================================ velocidad y distancia
V_QA = [
    ("Según la Ley Nacional de Tránsito 24.449, ¿cuál es la velocidad máxima en las calles de una zona urbana, si no hay otra señal?", "40 km/h",
     ["60 km/h", "30 km/h", "50 km/h"], "La ley fija 40 km/h en calles y 60 km/h en avenidas de las zonas urbanas."),
    ("¿Cuál es la velocidad máxima en las avenidas urbanas, si no hay otra señal?", "60 km/h", ["40 km/h", "80 km/h", "50 km/h"],
     "En las avenidas el máximo es 60 km/h; en las calles, 40 km/h."),
    ("¿Cuál es la velocidad máxima en un cruce urbano sin semáforo?", "30 km/h", ["40 km/h", "20 km/h", "60 km/h"],
     "En las encrucijadas urbanas sin semáforo la ley fija 30 km/h."),
    ("¿Cuál es la velocidad máxima cerca de escuelas durante su horario de funcionamiento?", "20 km/h", ["40 km/h", "30 km/h", "60 km/h"],
     "Cerca de escuelas, lugares deportivos y de gran afluencia de personas, mientras funcionan, el máximo es 20 km/h."),
    ("En zona rural, ¿cuál es la velocidad máxima para automóviles, si no hay otra señal?", "110 km/h",
     ["130 km/h", "90 km/h", "100 km/h"], "En zona rural los autos, camionetas y motos pueden ir a 110 km/h; los colectivos a 90 km/h y los camiones a 80 km/h."),
    ("¿Cuál es la velocidad máxima para automóviles en una autopista, si no hay otra señal?", "130 km/h", ["110 km/h", "120 km/h", "150 km/h"],
     "En autopista los autos y las motos pueden llegar a 130 km/h; en semiautopista, a 120 km/h."),
    ("¿Cuál es la velocidad máxima para automóviles en una semiautopista?", "120 km/h", ["110 km/h", "130 km/h", "100 km/h"],
     "La semiautopista permite 120 km/h para autos y motos."),
    ("¿Cuál es la velocidad mínima en una ruta o autopista?", "La mitad de la velocidad máxima de esa vía", ["40 km/h en todas las vías",
     "No hay velocidad mínima", "La velocidad del auto de adelante"], "Circular demasiado despacio también es peligroso: la mínima es la mitad de la máxima."),
    ("¿Cuál es la velocidad máxima en un paso a nivel sin barreras ni semáforo?", "20 km/h, después de comprobar que no viene el tren",
     ["60 km/h si no se ve el tren", "40 km/h", "No hay límite"], "Antes de cruzar las vías se mira a los dos lados; el cruce se hace a 20 km/h como máximo."),
    ("¿Qué es la «regla de los 3 segundos»?", "Dejar al menos 3 segundos entre tu auto y el de adelante", ["Detenerse 3 segundos en cada esquina",
     "Tocar la bocina 3 segundos antes de adelantarse", "Cambiar de carril cada 3 segundos"],
     "Cuando el auto de adelante pasa un punto fijo, contá: tenés que tardar al menos 3 segundos en llegar al mismo punto."),
    ("¿De qué se compone la distancia total para detenerse?", "De la distancia de reacción más la distancia de frenado",
     ["Solo de la distancia de frenado", "De la distancia de reacción menos la de frenado", "Del largo del auto más la distancia de frenado"],
     "Mientras reaccionás el auto sigue avanzando; después recorre la distancia de frenado."),
    ("Si duplicás la velocidad, ¿qué pasa con la distancia de frenado?", "Se hace unas cuatro veces mayor", ["Queda igual", "Se duplica",
     "Se reduce a la mitad"], "La distancia de frenado crece con el cuadrado de la velocidad: el doble de velocidad, unas cuatro veces la distancia."),
    ("¿Qué pasa con la distancia de frenado en el pavimento mojado?", "Aumenta", ["Disminuye", "Queda igual", "Se reduce a la mitad"],
     "Los neumáticos se agarran menos: frená antes y dejá más distancia."),
    ("¿Cuándo debés manejar más despacio que el límite?", "Cuando llueve, hay niebla, mucho tránsito o el camino está en mal estado",
     ["Nunca, el límite es la velocidad que hay que llevar", "Solo cuando hay control policial", "Solo en autopistas"],
     "El límite es el máximo para buenas condiciones. Si las condiciones son malas, hay que ir más despacio."),
]
V_TF = [
    "en las calles de una zona urbana la velocidad máxima es de [40|60|30|80] km/h",
    "en las avenidas urbanas la velocidad máxima es de [60|40|80|100] km/h",
    "en un cruce urbano sin semáforo la velocidad máxima es de [30|50|60|80] km/h",
    "cerca de escuelas, mientras funcionan, la velocidad máxima es de [20|40|50|60] km/h",
    "en zona rural los automóviles pueden ir como máximo a [110|90|130|150] km/h",
    "en autopista los automóviles pueden ir como máximo a [130|110|120|150] km/h",
    "la velocidad mínima en una vía es [la mitad de la máxima|40 km/h siempre|un cuarto de la máxima|la que quiera cada uno]",
    "la distancia para detenerse es la suma de la distancia de reacción y la distancia de [frenado|adelantamiento|seguridad lateral|estacionamiento]",
    "al duplicar la velocidad, la distancia de frenado se hace unas [cuatro|dos|tres|diez] veces mayor",
    "en el pavimento mojado la distancia de frenado [aumenta|disminuye|queda igual|se reduce a la mitad]",
    ("el límite de velocidad es el máximo, no la velocidad obligatoria", "el límite de velocidad es la velocidad a la que hay que ir siempre"),
    ("con lluvia o niebla hay que dejar más distancia con el auto de adelante", "con niebla conviene acercarse al auto de adelante para ver sus luces"),
    ("el cansancio aumenta el tiempo de reacción", "el cansancio reduce el tiempo de reacción"),
]

ROADS = [("una calle de tu barrio", 40), ("una avenida de la ciudad", 60), ("una ruta en zona rural", 110), ("una autopista", 130),
         ("una semiautopista", 120), ("una calle junto a una escuela, en horario de clases", 20), ("un cruce urbano sin semáforo", 30)]


def road_speed(R, lv):
    rd, v = R.choice(ROADS)
    w = wl(R, [20, 30, 40, 50, 60, 80, 90, 100, 110, 120, 130], v, lambda x: "%d km/h" % x)
    return item("Circulás en auto por %s y no hay ninguna señal de velocidad. Según la Ley Nacional de Tránsito, ¿cuál es el máximo?" % rd,
                "%d km/h" % v, w, "La Ley 24.449 fija para %s un máximo de %d km/h, salvo que una señal indique otra cosa." % (rd, v))


def minimum(R, lv):
    rd, v = R.choice([("una ruta en zona rural", 110), ("una autopista", 130), ("una semiautopista", 120), ("una avenida", 60), ("una calle", 40),
                      ("un tramo con señal de 80 km/h", 80), ("un tramo con señal de 100 km/h", 100)])
    m = v // 2
    w = wl(R, [m - 10, m + 10, v - 20, 40, 30, m + 20], m, lambda x: "%d km/h" % x)
    return item("La velocidad máxima en %s es %d km/h. ¿Cuál es la velocidad mínima?" % (rd, v), "%d km/h" % m, w,
                "La velocidad mínima es la mitad de la máxima: %d ÷ 2 = %d km/h." % (v, m))


def three_sec(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([3, 3, 4, 5, 6])
    d = round(v / 3.6 * t)
    w = wl(R, [round(v / 3.6), v * t, d // 2, d + 20, round(v / 10 * t), d - 10], d, lambda x: "Unos %d m" % x)
    if not w:
        return None
    cond = {3: "Con el camino seco", 4: "Con lluvia ligera", 5: "Con el pavimento mojado", 6: "Con niebla"}[t]
    return item("%s querés dejar %d segundos con el auto de adelante. Vas a %d km/h. ¿A cuántos metros equivale?" % (cond, t, v),
                "Unos %d m" % d, w, "%d km/h ≈ %s m por segundo (%d ÷ 3,6). En %d segundos recorrés unos %d m." % (v, dec(v / 3.6), v, t, d))


def stop_sum(R, lv):
    r = R.choice([10, 12, 14, 15, 17, 20, 22, 25, 28, 30])
    b = R.choice([8, 12, 15, 18, 20, 25, 32, 40, 45, 50, 60])
    a = r + b
    if R.random() < 0.5:
        w = wl(R, [abs(b - r), r, b, a + 10, a * 2, a - 5], a, lambda x: "%d m" % x)
        if not w:
            return None
        return item("La distancia de reacción es de %d m y la de frenado de %d m. ¿Cuál es la distancia total para detenerse?" % (r, b), "%d m" % a, w,
                    "Distancia total = reacción + frenado = %d + %d = %d m." % (r, b, a))
    w = wl(R, [a, r + 5, abs(a - r - 7), b + 10, b - 5], b, lambda x: "%d m" % x)
    if not w:
        return None
    return item("La distancia total para detenerse es de %d m y la de reacción de %d m. ¿Cuál es la distancia de frenado?" % (a, r), "%d m" % b, w,
                "Distancia de frenado = total − reacción = %d − %d = %d m." % (a, r, b))


def brake_scale(R, lv):
    d0 = R.choice([5, 6, 8, 10, 12, 15, 20])
    v0 = R.choice([30, 40, 50, 60])
    k = R.choice([2, 2, 3])
    a = d0 * k * k
    w = wl(R, [d0 * k, d0 + k, d0 * k * 3, a + d0, d0], a, lambda x: "Unos %d m" % x)
    if not w:
        return None
    return item("En pavimento seco, a %d km/h tu distancia de frenado es de unos %d m. En el mismo camino a %d km/h, ¿cuánto será?" % (v0, d0, v0 * k),
                "Unos %d m" % a, w,
                "La distancia de frenado crece con el cuadrado de la velocidad: %d veces más rápido → %d × %d = %d veces más distancia: %d × %d = %d m."
                % (k, k, k, k * k, d0, k * k, a))


def reaction(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1, 2, 3])
    d = round(v / 3.6 * t)
    who = {1: "Estás descansado y atento", 2: "Vas cansado", 3: "Vas viendo el celular un momento"}[t]
    w = wl(R, [round(v / 3.6), v * t, d * 2, d + 10, max(1, d - 8)], d, lambda x: "Unos %d m" % x)
    if not w:
        return None
    return item("%s: tardás unos %d segundo%s en reaccionar. Vas a %d km/h. ¿Cuánto avanza el auto antes de que empieces a frenar?" % (who, t, "" if t == 1 else "s", v),
                "Unos %d m" % d, w, "%d km/h ≈ %s m/s. En %d s se recorren unos %d m sin frenar." % (v, dec(v / 3.6), t, d))


COND = [("Empieza a llover y el pavimento está mojado.", "Bajar la velocidad y dejar más distancia"),
        ("Hay niebla espesa y ves muy poco.", "Bajar mucho la velocidad y encender las luces bajas"),
        ("Un camión grande va delante y te tapa la vista.", "Alejarte un poco para ver mejor el camino"),
        ("Estás muy cansado y se te cierran los ojos.", "Detenerte en un lugar seguro y descansar"),
        ("Pasás por una calle angosta con niños jugando cerca.", "Ir muy despacio, listo para detenerte")]


def cond(R, lv):
    sit, a = R.choice(COND)
    w = pick3(R, [x[1] for x in COND] + ["Subir hasta el límite de velocidad", "Acercarte al auto de adelante para guiarte", "Encender las luces altas y acelerar"], a)
    return item("%s ¿Qué hacés?" % sit, a, w, "El límite es el máximo; cuando las condiciones empeoran, se baja la velocidad y se deja más distancia.")


# ================================================================ preferencia y rotondas
P_QA = [
    ("En una encrucijada sin semáforo ni señales, ¿a quién le cedés el paso?", "Al vehículo que cruza desde mi derecha",
     ["Al vehículo que viene por mi izquierda", "Al vehículo más grande", "Al que toque primero la bocina"],
     "La Ley 24.449 (art. 41) dice que siempre hay que ceder el paso al que cruza desde la derecha. Esa prioridad es absoluta, salvo las excepciones de la ley."),
    ("¿Cuándo se pierde la prioridad del que viene por la derecha?", "Ante una señal en contrario, el tren, los vehículos de emergencia y los peatones en la senda",
     ["Nunca, es absoluta en todos los casos", "Cuando el otro auto es más grande", "Cuando el otro conductor toca la bocina"],
     "Las excepciones son, entre otras: señalización en contrario, vehículos ferroviarios, vehículos de emergencia en servicio, quien circula por una semiautopista y los peatones que cruzan por la senda."),
    ("En una cuesta angosta donde no pueden pasar dos vehículos, ¿quién debe retroceder?", "El que baja, salvo que lleve acoplado y el que sube no",
     ["El que sube", "El vehículo más chico", "El que llegó último"], "En una cuesta estrecha retrocede el que desciende, porque es más fácil y seguro para él."),
    ("En una rotonda, ¿quién tiene la preferencia?", "Los vehículos que ya circulan dentro de la rotonda", ["Los que van a entrar",
     "Los que vienen por la derecha", "Los vehículos más grandes"], "Antes de entrar, cedé el paso a quien ya está circulando en ella."),
    ("¿En qué sentido se circula en una rotonda en la Argentina?", "En sentido contrario a las agujas del reloj", ["En el sentido de las agujas del reloj",
     "En cualquier sentido", "Depende del tránsito"], "En la Argentina se maneja por la derecha, así que la rotonda se recorre en sentido contrario a las agujas del reloj."),
    ("Escuchás la sirena de una ambulancia detrás de vos. ¿Qué hacés?", "Me orillo a la derecha y la dejo pasar", ["Acelero para no estorbar",
     "Me detengo en medio del carril", "Sigo igual porque tengo la luz verde"], "Los vehículos de emergencia con sirena y luces tienen preferencia."),
    ("Vas a girar y un ciclista sigue de frente por el carril a tu derecha. ¿Quién pasa primero?", "El ciclista", ["Yo, porque voy en auto",
     "El que vaya más rápido", "El que toque la bocina primero"], "Al girar cedés el paso a peatones y ciclistas que siguen de frente."),
    ("Salís de un estacionamiento o de una entrada de garaje a la calle. ¿Qué hacés?", "Cedo el paso a peatones y vehículos que circulan por la calle",
     ["Salgo rápido porque tengo preferencia", "Toco la bocina y salgo", "Salgo en reversa sin mirar"],
     "Quien sale de una entrada de garaje o estacionamiento debe ceder el paso."),
    ("Llegás a un cruce de dos calles iguales, sin señales ni semáforo, al mismo tiempo que otro auto que viene por tu izquierda. ¿Quién pasa primero?",
     "Yo, porque el otro auto me tiene a su derecha", ["El otro auto", "El auto más grande", "El que toque primero la bocina"],
     "Tiene prioridad quien viene por la derecha. Vos estás a la derecha del otro auto, así que pasás primero, con precaución."),
    ("¿Quién tiene la preferencia en una senda peatonal sin semáforo?", "El peatón que cruza o va a cruzar", ["El auto si va rápido",
     "El auto si no hay policía", "Quien llegue primero al centro de la calle"], "Hay que detenerse para dejar pasar a los peatones."),
    ("Un colectivo escolar se detiene con las balizas para que bajen niños. ¿Qué hacés?", "Me detengo y espero, con mucho cuidado",
     ["Me adelanto rápido", "Toco la bocina para que se apuren", "Paso por la banquina"], "Los niños pueden cruzar de pronto delante o detrás del colectivo."),
]
P_TF = [
    "en una encrucijada sin señales tiene prioridad el vehículo que viene por la [derecha|izquierda|calle más ancha|calle con más tránsito]",
    "la prioridad del que viene por la derecha cede ante [los vehículos de emergencia en servicio|los autos más grandes|los que tocan bocina|los que van más rápido]",
    "en una rotonda tienen preferencia [los vehículos que ya circulan en ella|los que van a entrar|los que vienen por la derecha|los más grandes]",
    "en la Argentina la rotonda se recorre en sentido [contrario a las agujas del reloj|de las agujas del reloj|que quiera cada uno|del tránsito pesado]",
    "ante una ambulancia con sirena hay que [orillarse a la derecha y dejarla pasar|acelerar|detenerse en medio del carril|seguir igual]",
    "al salir de una entrada de garaje hay que ceder el paso [a peatones y vehículos de la calle|solo a los camiones|a nadie|solo a las motocicletas]",
    "en una cuesta angosta debe retroceder [el que baja|el que sube|el más chico|el que llegó último]",
    ("al girar hay que ceder el paso al ciclista que sigue de frente", "al girar el ciclista que sigue de frente debe esperar al auto"),
    ("el peatón que cruza por la senda peatonal tiene preferencia", "el peatón debe esperar a que no pasen autos aunque esté en la senda peatonal"),
    ("los vehículos de emergencia con sirena encendida tienen preferencia", "una ambulancia debe esperar la luz verde como todos"),
]

DIRS = [("por tu derecha", "El otro auto, porque viene por tu derecha"), ("por tu izquierda", "Vos, porque estás a la derecha del otro auto")]
VEH2 = ["un auto", "una camioneta", "un camión", "una moto", "un colectivo", "un taxi", "una combi"]


def right_rule(R, lv):
    d, a = R.choice(DIRS)
    v = R.choice(VEH2)
    a = a.replace("El otro auto", "El otro vehículo").replace("del otro auto", "del otro vehículo")
    ex = R.choice(["", "La calle es de tierra en los dos sentidos. ", "Es una esquina de barrio. ", "No hay semáforo ni señales. "])
    w = [x for x in ["El otro vehículo, porque viene por tu derecha", "Vos, porque estás a la derecha del otro vehículo",
                     "El vehículo más grande", "El que toque primero la bocina", "El que vaya más rápido"] if x != a]
    R.shuffle(w)
    return item("%sLlegás a una esquina sin señales al mismo tiempo que %s que viene %s. ¿Quién tiene la prioridad?" % (ex, v, d), a, w[:3],
                "En una encrucijada sin señales tiene prioridad el que viene por la derecha (Ley 24.449, art. 41). El tamaño o la velocidad no dan prioridad.")


SIT = [("Vas a entrar a una rotonda y un auto ya circula dentro de ella", "El auto que ya está en la rotonda"),
       ("Girás a la derecha y un peatón cruza la calle a la que entrás", "El peatón"),
       ("Salís de una entrada de garaje y por la calle viene una motocicleta", "La motocicleta"),
       ("Vas por la calle y una ambulancia con sirena viene detrás", "La ambulancia"),
       ("Tu calle tiene una señal de «Ceda el paso» y por la otra viene un auto", "El auto de la otra calle"),
       ("Girás a la izquierda y de frente viene un auto que sigue derecho", "El auto que sigue derecho"),
       ("Un colectivo escolar está detenido con las balizas y bajan niños", "Los niños que bajan del colectivo"),
       ("Vas por la avenida principal y un auto quiere salir de un estacionamiento", "Vos, que vas por la avenida"),
       ("Un patrullero con las luces y la sirena encendidas se acerca a un cruce", "El patrullero"),
       ("Girás a la derecha y un ciclista sigue de frente por tu derecha", "El ciclista"),
       ("Una persona en silla de ruedas cruza la calle donde no hay senda peatonal", "La persona en silla de ruedas"),
       ("Un camión de bomberos con sirena quiere pasar en un semáforo en rojo", "El camión de bomberos"),
       ("Tu calle tiene PARE y un ciclista viene por la otra calle, que no tiene señal", "El ciclista de la otra calle")]


def who_first(R, lv):
    sit, a = R.choice(SIT)
    w = pick3(R, [x[1] for x in SIT] + ["Vos", "El que toque primero la bocina", "El vehículo más grande"], a)
    if a == "Vos, que vas por la avenida":
        w = ["El auto que sale del estacionamiento", "El que toque primero la bocina", "El vehículo más grande"]
    return item("%s. ¿Quién tiene la preferencia?" % sit, a, w, "Respetá la preferencia: peatones, vehículos de emergencia y quien ya circula en la rotonda o por la vía principal.")


EXITS = [(1, "a la derecha"), (2, "de frente"), (3, "a la izquierda"), (4, "de regreso")]


def rotonda(R, lv):
    n, d = R.choice(EXITS)
    w = wl(R, ["la primera", "la segunda", "la tercera", "la cuarta"], ["la primera", "la segunda", "la tercera", "la cuarta"][n - 1],
           lambda x: "Por %s salida" % x)
    a = "Por %s salida" % ["la primera", "la segunda", "la tercera", "la cuarta"][n - 1]
    return item(S.one("rotonda-p") + "Entrás a una rotonda con cuatro salidas iguales, en cruz. Querés ir %s. ¿Por qué salida salís, contando desde la tuya?" % d,
                a, w, "En la Argentina se gira en sentido contrario a las agujas del reloj: la 1.ª salida va a la derecha, la 2.ª de frente, la 3.ª a la izquierda y la 4.ª de regreso.")


SIREN = [("Vas por un carril y una ambulancia con sirena viene detrás", "Orillarte a la derecha con cuidado y dejarla pasar"),
         ("Estás detenido en un semáforo en rojo y una ambulancia necesita pasar", "Moverte un poco solo si es seguro para abrirle paso, sin cruzar el semáforo de golpe"),
         ("Una ambulancia viene de frente por tu carril en una calle angosta", "Detenerte a la orilla y esperar a que pase"),
         ("Ya pasó la ambulancia y un patrullero viene atrás con sirena", "Esperar a la orilla a que pasen todos los vehículos de emergencia"),
         ("Un vehículo de emergencia pasa con las luces encendidas pero sin sirena, sin prisa", "Darle espacio y seguir con precaución")]


def siren(R, lv):
    sit, a = R.choice(SIREN)
    w = pick3(R, [x[1] for x in SIREN] + ["Acelerar para que no te alcance", "Frenar de golpe en medio del carril", "Seguirla de cerca para avanzar más rápido"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Los vehículos de emergencia con sirena tienen preferencia. Abriles paso con calma y sin poner en riesgo a nadie.")


CROSS = [("hay un peatón esperando en la orilla de la senda peatonal", "Detenerme y dejarlo cruzar"),
         ("un niño corre detrás de una pelota hacia la calle", "Frenar y estar listo para detenerme por completo"),
         ("una persona mayor cruza despacio y el semáforo ya cambió a verde para vos", "Esperar a que termine de cruzar"),
         ("una persona con bastón blanco empieza a cruzar", "Detenerme y esperar a que cruce sin tocar la bocina"),
         ("un grupo de estudiantes cruza a la salida de la escuela", "Detenerme y esperar a que crucen todos")]


def peds(R, lv):
    sit, a = R.choice(CROSS)
    w = pick3(R, [x[1] for x in CROSS] + ["Tocar la bocina para que se apure", "Pasar despacio por detrás de la persona", "Acelerar para pasar antes que llegue"], a)
    return item("Vas manejando y %s. ¿Qué hacés?" % sit, a, w, "Los peatones que cruzan por la senda tienen prioridad: se les cede el paso y se les da tiempo.")


# ================================================================ adelantamiento, carriles y ruta
O_QA = [
    ("¿Por qué lado se adelanta en la Argentina?", "Por la izquierda", ["Por la derecha", "Por cualquier lado", "Por la banquina"],
     "Se maneja por la derecha y se adelanta por la izquierda, regresando a la derecha cuando ya es seguro."),
    ("¿Dónde está prohibido adelantarse?", "En curvas, puentes, cruces de ferrocarril y donde hay línea continua", ["En rectas con buena visibilidad",
     "En rutas de cuatro carriles", "En ningún lugar si vas rápido"], "En esos lugares no ves si viene alguien de frente."),
    ("¿Para qué sirve la banquina?", "Para detenerse en una emergencia", ["Para adelantarse por la derecha", "Para circular más rápido",
     "Para estacionarse a descansar un rato"], "La banquina no es un carril para circular ni para adelantarse."),
    ("En una ruta de dos carriles por sentido, ¿qué carril se usa normalmente?", "El de la derecha; el izquierdo es para adelantarse",
     ["El de la izquierda siempre", "Cualquiera, sin importar la velocidad", "La banquina"], "Circulá por la derecha y usá la izquierda solo para adelantarse."),
    ("Te van a adelantar. ¿Qué hacés?", "Mantengo mi velocidad o la bajo, y me pego a la derecha", ["Acelero para que no me pase",
     "Me paso al centro del camino", "Freno de golpe"], "Facilita el adelantamiento: no aceleres mientras te adelantan."),
    ("¿Qué hacés antes de cambiar de carril?", "Miro los espejos y el punto ciego, y pongo la luz de giro con tiempo", ["Cambio rápido sin avisar",
     "Toco la bocina y me cambio", "Solo miro el espejo interior"], "El punto ciego no se ve en los espejos: mirá hacia atrás un momento antes de cambiar."),
    ("Se te descompone el auto en la ruta. ¿Qué hacés?", "Me orillo, enciendo las balizas y coloco los triángulos de seguridad",
     ["Me quedo en mi carril con el auto apagado", "Me bajo a pedir que me lleven en medio del camino", "Enciendo solo las luces altas"],
     "Los triángulos avisan con tiempo a los demás conductores."),
    ("¿A qué número llamás para pedir una ambulancia del servicio de emergencias médicas?", "107", ["100", "103", "078"],
     "El 107 es el número de emergencias médicas; el 100 es de bomberos y el 911, de la policía en la mayoría de las provincias."),
    ("¿Qué hacés al llegar a una cabina de peaje?", "Bajo la velocidad con tiempo y elijo el carril correcto (efectivo o pago electrónico)",
     ["Me cambio de carril al último momento", "Paso sin detenerme", "Me detengo en la banquina"], "Elegí el carril con tiempo para no cruzarte frente a otros."),
]
O_TF = [
    "en la Argentina se adelanta por [la izquierda|la derecha|la banquina|el carril que esté libre]",
    "la banquina sirve para [detenerse en una emergencia|adelantarse por la derecha|circular más rápido|estacionarse a dormir]",
    "en una ruta de dos carriles por sentido, el carril izquierdo es para [adelantarse|circular siempre|estacionarse|los camiones de carga]",
    "está prohibido adelantarse en [las curvas|las rectas con buena visibilidad|las rutas de cuatro carriles|las autopistas]",
    "antes de cambiar de carril hay que revisar los espejos y [el punto ciego|el velocímetro|el radio|la guantera]",
    "el número de emergencias médicas es el [107|100|103|078]",
    "cuando te adelantan hay que [mantener o bajar la velocidad|acelerar|frenar de golpe|pasarse al centro]",
    ("no se adelanta en un puente ni en un cruce de ferrocarril", "en un puente se puede adelantar si se va rápido"),
    ("al descomponerse el auto se colocan los triángulos de seguridad", "al descomponerse el auto basta con encender las luces altas"),
]

SLOW = ["un tractor lento", "un camión de carga", "una camioneta con muebles", "un colectivo", "un ciclista"]


def ov_decide(R, lv):
    line = R.choice(["discontinua", "continua"])
    vis = R.choice(["buena visibilidad", "una curva adelante", "una subida que no deja ver"])
    opp = R.choice(["el carril contrario libre", "un auto que viene de frente"])
    why = []
    if line == "continua":
        why.append("La línea continua prohíbe adelantarse.")
    if vis != "buena visibilidad":
        why.append("Con %s no ves si viene alguien." % vis)
    if opp != "el carril contrario libre":
        why.append("Viene un auto de frente.")
    a = "No" if why else "Sí, con la luz de giro y regresando a la derecha con espacio"
    w = [x for x in ["No", "Sí, con la luz de giro y regresando a la derecha con espacio", "Sí, si tocás la bocina", "Sí, si acelerás mucho"] if x != a]
    return item("Delante va %s. Hay línea amarilla %s, %s y %s. ¿Podés adelantarte?" % (R.choice(SLOW), line, vis, opp), a, w[:3],
                " ".join(why) if why else "La línea es discontinua, ves bien y el carril contrario está libre: podés adelantarte con cuidado.")


def ov_time(R, lv):
    dv = R.choice([10, 15, 18, 20, 30, 36])
    L = R.choice([30, 40, 45, 50, 60, 72, 90])
    t = L / (dv / 3.6)
    f = lambda x: "Unos %s segundos" % dec(x, 1).replace(".0", "")
    w = wl(R, [L / dv, t / 2, t * 2, L / 3.6, t + 5], t, f)
    if not w:
        return None
    return item("Para adelantarse vas %d km/h más rápido que el vehículo de adelante y necesitás avanzar %d m más que él. ¿Cuánto dura el adelantamiento?" % (dv, L), f(t), w,
                "%d km/h ≈ %s m/s. %d ÷ %s ≈ %s segundos. Todo ese tiempo el carril contrario debe estar libre."
                % (dv, dec(dv / 3.6), L, dec(dv / 3.6), dec(t, 1).replace(",0", "")))


BREAK = [("Se te ponchó un neumático en la ruta", "Orillarte con cuidado, encender las balizas y colocar los triángulos"),
         ("Te quedaste sin nafta en la autopista", "Orillarte en la banquina, encender las balizas y pedir auxilio"),
         ("El motor se calentó y sale vapor", "Orillarte, apagar el motor y esperar a que se enfríe antes de abrir"),
         ("Hay un accidente delante y los autos se detienen", "Bajar la velocidad, encender las balizas y no detenerte a mirar")]


def breakdown(R, lv):
    sit, a = R.choice(BREAK)
    w = pick3(R, [x[1] for x in BREAK] + ["Quedarte en tu carril y bajarte a revisar", "Seguir manejando hasta la próxima ciudad"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Salí del camino si podés, hazte visible (balizas, triángulos) y pedí ayuda al 911 o al 107 si hay heridos.")


# ================================================================ giros y estacionamiento
E_QA = [
    ("¿Desde qué carril girás a la derecha?", "Desde el carril de la derecha", ["Desde el carril de la izquierda", "Desde el carril central",
     "Desde cualquier carril"], "Colocate con tiempo en el carril de la derecha y poné la luz de giro."),
    ("¿Desde qué carril girás a la izquierda en una calle de doble sentido?", "Desde el carril más a la izquierda de tu sentido",
     ["Desde el carril de la derecha", "Desde la banquina", "Desde el carril contrario"], "Sin invadir el carril contrario."),
    ("¿Cuándo ponés la luz de giro para girar?", "Con tiempo, antes de empezar a frenar o a moverte", ["Cuando ya estás girando",
     "Solo si viene alguien detrás", "Nunca en calles vacías"], "La luz de giro avisa a todos lo que vas a hacer."),
    ("¿Dónde no se puede estacionar?", "Frente a una entrada de garaje, en una senda peatonal o donde el cordón está pintado de amarillo",
     ["En un espacio de estacionamiento libre", "Junto a la vereda en una calle permitida", "En un estacionamiento público"],
     "Estacionar ahí estorba a peatones y vehículos o está prohibido por la pintura."),
    ("¿Se puede estacionar en un lugar reservado para personas con discapacidad sin tener el permiso?", "No, nunca",
     ["Sí, si es por poco tiempo", "Sí, si dejás las balizas", "Sí, de noche"], "Esos lugares son solo para vehículos con el permiso correspondiente."),
    ("¿A qué distancia de la vereda debe quedar el auto al estacionarse en paralelo?", "Lo más cerca posible, sin subir los neumáticos",
     ["A un metro", "Con dos neumáticos sobre la vereda", "En medio del carril"], "Así no estorbás a los demás vehículos."),
    ("Te estacionás en una bajada junto a la vereda. ¿Hacia dónde girás los neumáticos?", "Hacia la vereda", ["Hacia el centro de la calle",
     "Rectos", "No importa"], "Si el auto se mueve, el neumático se detiene contra la vereda. Poné también el freno de mano."),
    ("¿Se puede girar en U en cualquier calle?", "No; solo donde está permitido y es seguro", ["Sí, en cualquier calle",
     "Sí, si tocás la bocina", "Sí, en las curvas"], "Está prohibida donde hay señal, en curvas, puentes y donde no se ve bien."),
    ("¿Qué hacés antes de abrir la puerta del auto estacionado del lado de la calle?", "Miro si vienen vehículos o ciclistas",
     ["Abro rápido para salir pronto", "Toco la bocina y abro", "Abro sin mirar si es de día"], "Una puerta abierta de pronto puede tirar a un ciclista."),
]
E_TF = [
    "para girar a la derecha hay que colocarse en el carril de la [derecha|izquierda|centro|banquina]",
    "la luz de giro se pone [con tiempo, antes de maniobrar|cuando ya giraste|solo si viene alguien|solo de noche]",
    "el cordón amarillo indica que está prohibido [estacionarse|circular|girar|caminar]",
    "al estacionarte en bajada junto a la vereda girás los neumáticos hacia [la vereda|el centro de la calle|al frente|cualquier lado]",
    "antes de abrir la puerta del lado de la calle hay que mirar si vienen [vehículos o ciclistas|peatones en la vereda solamente|patrulleros|camiones de basura]",
    "los lugares para personas con discapacidad solo los usan [los vehículos con el permiso|los que paran poco tiempo|los taxis|todos de noche]",
    ("el giro en U está prohibido en curvas y puentes", "el giro en U se permite en curvas si no viene nadie"),
    ("no se debe estacionar frente a una entrada de garaje", "se puede estacionar frente a una entrada de garaje si es menos de una hora"),
]

PARK = [("frente a una entrada de garaje", False), ("en un puente", False), ("en una curva", False), ("en una parada de colectivo", False),
        ("en un carril exclusivo para bicicletas", False), ("en la banquina de la autopista para descansar", False),
        ("en una calle donde una placa permite estacionarse", True), ("en la esquina, invadiendo la senda peatonal", False), ("en una senda peatonal", False), ("en un espacio de estacionamiento libre", True),
        ("junto a un cordón pintado de amarillo", False), ("en un lugar para personas con discapacidad, sin permiso", False),
        ("junto a la vereda, en una calle sin prohibiciones", True), ("en doble fila para entrar a un negocio", False),
        ("sobre la vereda", False), ("en un estacionamiento público", True), ("frente a una toma de agua para bomberos", False)]


def park_ok(R, lv):
    wh, ok = R.choice(PARK)
    a = "Sí" if ok else "No"
    w = [x for x in ["Sí", "No", "Solo con las balizas encendidas", "Solo por menos de una hora"] if x != a]
    return item("Querés estacionar tu auto %s. ¿Está permitido?" % wh, a, w,
                "Se puede estacionar donde no estorbás ni hay prohibición. %s." % ("Aquí sí se puede" if ok else "Aquí está prohibido"))


TURNS = [("a la derecha", "Ponerte en el carril derecho, poner la luz de giro y ceder el paso a peatones"),
         ("a la izquierda en una calle de doble sentido", "Ponerte en el carril izquierdo de tu sentido y ceder el paso a los que vienen de frente"),
         ("en U donde está permitido", "Asegurarte de que nadie viene en ningún sentido antes de girar")]


SLOPE = [("en una bajada, junto a la vereda", "Hacia la vereda"), ("en una subida, junto a la vereda", "Hacia el centro de la calle"),
         ("en una bajada, en un camino sin vereda", "Hacia la orilla del camino"), ("en una subida, en un camino sin vereda", "Hacia la orilla del camino")]


def slope(R, lv):
    wh, a = R.choice(SLOPE)
    gear = R.choice(["caja manual", "transmisión automática"])
    w = pick3(R, ["Hacia la vereda", "Hacia el centro de la calle", "Hacia la orilla del camino", "Rectos, sin girar"], a)
    return item("Te estacionás %s; tu auto es de %s. Además del freno de mano, ¿hacia dónde girás los neumáticos delanteros?" % (wh, gear), a, w,
                "Así, si el auto se mueve, el neumático se detiene contra la vereda o sale hacia la orilla y no hacia la calle. "
                "Con caja manual dejá también una velocidad puesta; con automática, la posición P.")


DOOR = [("Vas a abrir la puerta del lado de la calle", "Mirar el espejo y girar la cabeza por si viene un ciclista o un auto"),
        ("Vas a salir en reversa de un espacio de estacionamiento", "Mirar alrededor y salir muy despacio, cediendo el paso"),
        ("Vas a incorporarte a la calle desde el estacionamiento", "Poner la luz de giro y esperar un espacio seguro"),
        ("Un niño va a bajar del auto en una calle con tránsito", "Que baje por el lado de la vereda")]


def door(R, lv):
    sit, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Hacerlo rápido para no estorbar", "Tocar la bocina y hacerlo sin mirar"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Al estacionar y al salir del lugar, los demás no esperan tu maniobra: mirá bien y cedé el paso.")


LANES = ["el carril derecho", "el carril central", "el carril izquierdo"]
GOAL = [("girar a la derecha", "el carril derecho"), ("girar a la izquierda", "el carril izquierdo"), ("seguir de frente", None)]


def lane_turn(R, lv):
    ln = R.choice(LANES)
    goal, need = R.choice(GOAL)
    dist = R.choice([30, 50, 80, 150, 300])
    if need is None:
        a = "Sí, podés seguir en tu carril"
        why = "Para seguir de frente sirve cualquier carril que no sea solo de giro."
    elif need == ln:
        a = "Sí, ya estás en el carril correcto"
        why = "Para %s se usa %s, y ya estás en él." % (goal, need)
    elif dist >= 80:
        a = "Cambiarte con tiempo a %s, con luz de giro y revisando el punto ciego" % need
        why = "Hay distancia suficiente: cambiate con calma a %s." % need
    else:
        a = "No cruzar los carriles de golpe: seguir y buscar otro giro más adelante"
        why = "A %d m ya no hay espacio para cruzar carriles con seguridad; es mejor girar más adelante." % dist
    opts = ["Sí, podés seguir en tu carril", "Sí, ya estás en el carril correcto",
            "Cambiarte con tiempo a %s, con luz de giro y revisando el punto ciego" % (need or "el carril derecho"),
            "No cruzar los carriles de golpe: seguir y buscar otro giro más adelante", "Girar desde tu carril tocando la bocina",
            "Frenar en tu carril hasta que te dejen pasar"]
    w = pick3(R, opts, a)
    return item("Vas por %s de una avenida de tres carriles y querés %s a %d m. ¿Qué hacés?" % (ln, goal, dist), a, w, why)


UT = [("hay una señal de prohibido el giro en U", False), ("estás en una curva", False), ("estás sobre un puente", False),
      ("hay un lugar habilitado para girar en U y ves bien en los dos sentidos", True), ("no ves si viene alguien por una subida", False),
      ("estás en un cruce con semáforo y una placa lo permite", True)]


def uturn(R, lv):
    sit, ok = R.choice(UT)
    a = "Sí, con cuidado" if ok else "No"
    w = [x for x in ["Sí, con cuidado", "No", "Sí, si tocás la bocina", "Sí, si lo hacés rápido"] if x != a]
    return item("Querés girar en U y %s. ¿Podés hacerlo?" % sit, a, w,
                "El giro en U se hace solo donde está permitido y se ve bien en los dos sentidos; nunca en curvas, puentes ni con una señal que lo prohíbe.")


def turn_how(R, lv):
    t, a = R.choice(TURNS)
    w = pick3(R, [x[1] for x in TURNS] + ["Girar desde cualquier carril tocando la bocina", "Poner la luz de giro ya en medio de el giro"], a)
    return item("Vas a girar %s. ¿Qué es lo correcto?" % t, a, w, "Colocate en el carril correcto con tiempo, poné la luz de giro y respetá la preferencia.")


def lane_q(R, lv):
    return Q.lane(R, lv)


UNITS = [
    U("velocidad-y-distancia", 1, "Velocidad y distancia: límites, distancia de frenado y 3 segundos", "Velocidad y distancia",
      "Examen de manejo: 1000 preguntas sobre los límites de velocidad de la Ley Nacional de Tránsito 24.449, la distancia de frenado y la regla de los 3 segundos.",
      "El límite es el máximo; dejá al menos 3 segundos", "Límites de la Ley 24.449, distancia de reacción y de frenado, y cuánta distancia dejar con lluvia, niebla o cansancio.",
      "Ley Nacional de Tránsito 24.449 (arts. 50 a 52, velocidad) y manejo defensivo",
      ["En zona urbana el máximo es <b>40 km/h</b> en calles y <b>60 km/h</b> en avenidas; en zona rural, <b>110 km/h</b> para autos, y en autopista, <b>130 km/h</b>. La mínima es la mitad de la máxima.",
       "La <b>distancia para detenerte</b> = distancia de reacción + distancia de frenado. Al <b>duplicar la velocidad</b>, la de frenado se hace unas <b>cuatro veces</b> mayor.",
       "Dejá al menos <b>3 segundos</b> con el auto de adelante, y más con lluvia, niebla o cansancio."],
      [("Vas a 72 km/h y querés dejar 3 segundos. ¿Cuántos metros son?", ["72 ÷ 3,6 = 20 m por segundo", "20 × 3 = 60 m"], "Unos 60 m")],
      ["Pensar que el límite es la velocidad que hay que llevar.", "Creer que al doble de velocidad se frena en el doble de distancia.", "Ir pegado al auto de adelante con lluvia."],
      [("¿Los límites son iguales en todo el país?", "La Ley 24.449 da los límites generales. Con señales se pueden fijar otros en un tramo, y siempre manda la señal."),
       ("¿Cómo cuento los 3 segundos?", "Elegí un punto fijo; cuando el auto de adelante lo pase, contá «mil uno, mil dos, mil tres». No debés llegar antes al punto.")],
      dict(qa=V_QA, tf=V_TF, topic="la velocidad y la distancia"),
      [(14, ctx(road_speed, WX)), (14, ctx(three_sec, GEN)), (12, ctx(stop_sum, GEN)), (12, ctx(brake_scale, GEN)), (12, ctx(reaction, GEN)), (12, ctx(cond, GEN)), (12, ctx(minimum, GEN))]),
    U("preferencia-y-rotondas", 2, "Preferencia y rotondas: prioridad de la derecha y emergencias", "Preferencia y rotondas",
      "Examen de manejo: 1000 preguntas sobre la preferencia de paso: prioridad del que viene por la derecha, peatones, rotondas, vehículos de emergencia y transporte escolar.",
      "En la esquina, prioridad para el que viene por la derecha", "La prioridad del que viene por la derecha y sus excepciones, a quién ceder el paso al girar, cómo usar una rotonda y qué hacer ante una ambulancia.",
      "Ley Nacional de Tránsito 24.449 (art. 41, prioridades)",
      ["En una encrucijada sin señales tiene <b>prioridad el que viene por la derecha</b>. Esa prioridad se pierde ante señales, el tren, los vehículos de emergencia y los <b>peatones en la senda</b>.",
       "En la <b>rotonda</b> se gira en sentido contrario a las agujas del reloj y tiene preferencia <b>quien ya circula dentro</b>.",
       "Ante una <b>ambulancia, patrullero o bomberos</b> con sirena, orillate a la derecha y dejalos pasar."],
      [("En una rotonda en cruz querés ir a la izquierda. ¿Por qué salida salís?", ["1.ª: derecha", "2.ª: de frente", "3.ª: izquierda"], "Por la tercera salida")],
      ["Entrar a la rotonda sin ceder el paso a quien ya está dentro.", "Girar sin ceder el paso a peatones y ciclistas.", "Acelerar al oír una sirena."],
      [("¿La prioridad de la derecha vale en una avenida?", "Vale en toda encrucijada sin señales. Si hay semáforo o una señal de PARE o de Ceda el paso, mandan ellos."),
       ("¿Por qué los peatones tienen la preferencia?", "Porque son los más vulnerables: un choque con un auto puede ser mortal para ellos.")],
      dict(qa=P_QA, tf=P_TF, topic="la preferencia de paso"),
      [(14, ctx(right_rule, GEN)), (20, ctx(who_first, GEN)), (14, ctx(rotonda, GEN)), (14, ctx(siren, WX)), (14, ctx(peds, WX)), (10, ctx(Q.meaning(["rotonda-p", "ceda-el-paso", "alto", "peatones-p", "ciclistas-p", "zona-escolar"]), GEN)),
       (8, Q.pick(["rotonda-p", "ceda-el-paso", "alto"], S.keys()))]),
    U("adelantamiento-carriles-y-ruta", 3, "Adelantamiento, carriles y ruta: línea central, banquina y averías", "Adelantamiento, carriles y ruta",
      "Examen de manejo: 1000 preguntas sobre adelantamiento, carriles, línea central, banquina, cabinas de peaje y averías en ruta.",
      "Se adelanta por la izquierda, y solo donde se ve bien", "Cuándo se puede adelantar, cuánto dura un adelantamiento, para qué sirve la banquina y qué hacer si el auto se descompone.",
      "Reglas de adelantamiento, uso de carriles y conducción en rutas",
      ["En la Argentina se maneja por la derecha y se <b>se adelanta por la izquierda</b>. No se adelanta en curvas, puentes, cruces de ferrocarril ni con <b>línea continua</b>.",
       "El <b>banquina</b> es para emergencias, no para circular ni para adelantarse.",
       "Si el auto se descompone: orillate, <b>balizas</b>, <b>triángulos</b> y pedí ayuda al <b>911</b> (o al <b>107</b> si hay heridos)."],
      [("Vas 18 km/h más rápido y necesitás avanzar 50 m más. ¿Cuánto dura el adelantamiento?", ["18 km/h = 5 m/s", "50 ÷ 5 = 10 s"], "Unos 10 segundos")],
      ["Adelantarse en curva o con línea continua.", "Usar la banquina para adelantarse.", "Acelerar cuando alguien te está adelantando."],
      [("¿Puedo adelantarme por la derecha?", "En general no. Se adelanta por la izquierda; por la derecha solo cuando el de adelante va a girar a la izquierda y hay carril para hacerlo."),
       ("¿Dónde coloco las balizas portátiles si el auto se descompone?", "Detrás del auto, a una distancia suficiente para que los demás conductores las vean a tiempo y puedan esquivar el vehículo.")],
      dict(qa=O_QA, tf=O_TF, topic="el adelantamiento y los carriles"),
      [(16, ctx(ov_decide, GEN)), (12, ctx(ov_time, GEN)), (14, ctx(Q.lane, GEN)), (12, ctx(breakdown, WX)),
       (8, ctx(Q.meaning(["prohibido-adelantarse", "doble-circulacion", "conserve-su-derecha", "reduccion-carriles", "incorporacion", "autopista"]), GEN))]),
    U("giros-y-estacionamiento", 4, "Giros y estacionamiento: carriles, luces de giro y prohibiciones", "Giros y estacionamiento",
      "Examen de manejo: 1000 preguntas sobre giros, luces de giro, giro en U y estacionamiento: cordón amarillo, entradas de garaje, lugares para personas con discapacidad y pendientes.",
      "Carril correcto, luz de giro con tiempo y sin estorbar", "Desde qué carril girar, cuándo poner la luz de giro, dónde está prohibido estacionarse y cómo dejar el auto en una pendiente.",
      "Ley Nacional de Tránsito 24.449 (giros y estacionamiento, arts. 43 y 49)",
      ["Para girar, colocate con tiempo en el <b>carril correcto</b> y poné la <b>luz de giro</b> antes de frenar.",
       "No te estaciones frente a entradas de garaje, en sendas peatonales, donde el <b>cordón es amarillo</b>, en doble fila ni en lugares para personas con discapacidad sin permiso.",
       "En una <b>bajada</b> junto a la vereda, girá los neumáticos hacia la vereda y poné el freno de mano."],
      [("Te estacionás en bajada junto a la vereda. ¿Hacia dónde girás los neumáticos?", ["Si el auto se mueve, el neumático debe tocar la vereda"], "Hacia la vereda")],
      ["Poner la luz de giro cuando ya estás girando.", "Estacionarse «un momentito» en doble fila.", "Abrir la puerta sin mirar si viene un ciclista."],
      [("¿Me pueden multar por estacionarme en doble fila?", "Sí. Está prohibido estacionar en doble fila porque bloquea un carril."),
       ("¿Qué hago si no sé si puedo estacionarme?", "Buscá señales y la pintura del cordón. Si hay duda, buscá otro lugar.")],
      dict(qa=E_QA, tf=E_TF, topic="los giros y el estacionamiento"),
      [(22, ctx(park_ok, GEN)), (12, ctx(turn_how, GEN)), (14, ctx(slope, WX)), (12, ctx(door, WX)), (16, ctx(lane_turn, GEN)), (12, ctx(uturn, GEN)), (10, ctx(Q.meaning(["prohibido-estacionarse", "estacionamiento-permitido", "prohibida-giro-izquierda",
                                                                            "prohibida-giro-derecha", "prohibida-giro-u", "un-sentido"]), GEN)),
       (10, Q.pick(["prohibido-estacionarse", "prohibida-giro-u", "prohibida-giro-izquierda"], S.keys())), (10, ctx(Q.lights, GEN))]),
]
