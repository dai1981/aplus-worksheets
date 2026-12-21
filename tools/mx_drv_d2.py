# -*- coding: utf-8 -*-
"""Examen de manejo (México), parte 2: velocidad y distancia, preferencia y glorietas, rebase y carreteras, vueltas y estacionamiento (drv.py mx reglas-de-transito)."""
import drv
import mx_drv_signs as S
import mx_drv_q as Q
from sci_common import item
from us_dmv import near, cap
from mx_drv_d1 import ctx, pick3, dec, GEN, WX


def U(*a, **k):
    return drv.U("mx", *a, **k)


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
    ("Según la Ley General de Movilidad y Seguridad Vial, ¿cuál es la velocidad máxima en calles secundarias y terciarias?", "30 km/h",
     ["50 km/h", "60 km/h", "20 km/h"], "La ley fija 30 km/h en calles secundarias y terciarias de las ciudades."),
    ("Según la ley general, ¿cuál es la velocidad máxima en avenidas primarias sin acceso controlado?", "50 km/h", ["30 km/h", "70 km/h", "80 km/h"],
     "En avenidas primarias sin acceso controlado el máximo es 50 km/h."),
    ("¿Cuál es la velocidad máxima cerca de hospitales, asilos y albergues?", "20 km/h", ["40 km/h", "30 km/h", "50 km/h"],
     "Donde hay personas vulnerables la ley fija 20 km/h."),
    ("En carreteras y autopistas federales, ¿cuál es la velocidad máxima para automóviles, si no hay otra señal?", "110 km/h",
     ["80 km/h", "130 km/h", "95 km/h"], "La ley fija 110 km/h para autos; para autobuses 95 km/h y para vehículos de carga 80 km/h."),
    ("¿Cuál es la velocidad máxima en una intersección, según la ley general?", "No más de 50 km/h", ["No más de 80 km/h", "No hay límite",
     "No más de 70 km/h"], "Ninguna intersección puede tener un límite mayor a 50 km/h."),
    ("¿Qué es la «regla de los 3 segundos»?", "Dejar al menos 3 segundos entre tu auto y el de adelante", ["Hacer alto 3 segundos en cada esquina",
     "Tocar el claxon 3 segundos antes de rebasar", "Cambiar de carril cada 3 segundos"],
     "Cuando el auto de adelante pasa un punto fijo, cuenta: debes tardar al menos 3 segundos en llegar al mismo punto."),
    ("¿De qué se compone la distancia total para detenerse?", "De la distancia de reacción más la distancia de frenado",
     ["Solo de la distancia de frenado", "De la distancia de reacción menos la de frenado", "Del largo del auto más la distancia de frenado"],
     "Mientras reaccionas el auto sigue avanzando; después recorre la distancia de frenado."),
    ("Si duplicas la velocidad, ¿qué pasa con la distancia de frenado?", "Se hace unas cuatro veces mayor", ["Queda igual", "Se duplica",
     "Se reduce a la mitad"], "La distancia de frenado crece con el cuadrado de la velocidad: el doble de velocidad, unas cuatro veces la distancia."),
    ("¿Qué pasa con la distancia de frenado en el pavimento mojado?", "Aumenta", ["Disminuye", "Queda igual", "Se reduce a la mitad"],
     "Las llantas se agarran menos: frena antes y deja más distancia."),
    ("¿Cuándo debes manejar más despacio que el límite?", "Cuando llueve, hay neblina, mucho tránsito o el camino está en mal estado",
     ["Nunca, el límite es la velocidad que hay que llevar", "Solo cuando hay policía", "Solo en autopistas"],
     "El límite es el máximo para buenas condiciones. Si las condiciones son malas, hay que ir más despacio."),
    ("¿Por qué el cansancio es peligroso al manejar?", "Porque aumenta el tiempo de reacción", ["Porque reduce el tiempo de reacción",
     "Porque mejora la atención", "No influye si vas despacio"], "Cansado reaccionas más tarde y el auto avanza más antes de frenar."),
]
V_TF = [
    "en calles secundarias y terciarias la velocidad máxima es de [30|50|60|80] km/h",
    "cerca de hospitales, asilos y albergues la velocidad máxima es de [20|40|50|60] km/h",
    "en avenidas primarias sin acceso controlado la velocidad máxima es de [50|30|80|90] km/h",
    "en carreteras federales los automóviles pueden ir como máximo a [110|80|130|150] km/h",
    "la distancia para detenerse es la suma de la distancia de reacción y la distancia de [frenado|rebase|seguridad lateral|estacionamiento]",
    "al duplicar la velocidad, la distancia de frenado se hace unas [cuatro|dos|tres|diez] veces mayor",
    "en el pavimento mojado la distancia de frenado [aumenta|disminuye|queda igual|se reduce a la mitad]",
    "la regla de los [3|10|30|60] segundos sirve para guardar distancia con el auto de adelante",
    ("el límite de velocidad es el máximo, no la velocidad obligatoria", "el límite de velocidad es la velocidad a la que hay que ir siempre"),
    ("con lluvia o neblina hay que dejar más distancia con el auto de adelante", "con neblina conviene acercarse al auto de adelante para ver sus luces"),
    ("el cansancio aumenta el tiempo de reacción", "el cansancio reduce el tiempo de reacción"),
]

ROADS = [("una calle secundaria de tu colonia", 30), ("una avenida primaria sin acceso controlado", 50), ("una carretera federal", 110),
         ("una calle junto a un hospital", 20), ("los carriles centrales de una vía de acceso controlado", 80), ("una calle terciaria", 30)]


def road_speed(R, lv):
    rd, v = R.choice(ROADS)
    w = wl(R, [20, 30, 40, 50, 60, 80, 90, 100, 110, 120], v, lambda x: "%d km/h" % x)
    return item("Circulas en auto por %s y no hay ninguna señal de velocidad. Según la Ley General de Movilidad y Seguridad Vial, ¿cuál es el máximo?" % rd,
                "%d km/h" % v, w, "La ley general fija para %s un máximo de %d km/h (cada estado puede bajarlo con señales)." % (rd, v))


def three_sec(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([3, 3, 4, 5, 6])
    d = round(v / 3.6 * t)
    w = wl(R, [round(v / 3.6), v * t, d // 2, d + 20, round(v / 10 * t), d - 10], d, lambda x: "Unos %d m" % x)
    if not w:
        return None
    cond = {3: "Con el camino seco", 4: "Con lluvia ligera", 5: "Con el pavimento mojado", 6: "Con neblina"}[t]
    return item("%s quieres dejar %d segundos con el auto de adelante. Vas a %d km/h. ¿A cuántos metros equivale?" % (cond, t, v),
                "Unos %d m" % d, w, "%d km/h ≈ %s m por segundo (%d ÷ 3.6). En %d segundos recorres unos %d m." % (v, dec(v / 3.6), v, t, d))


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
    return item("%s: tardas unos %d segundo%s en reaccionar. Vas a %d km/h. ¿Cuánto avanza el auto antes de que empieces a frenar?" % (who, t, "" if t == 1 else "s", v),
                "Unos %d m" % d, w, "%d km/h ≈ %s m/s. En %d s se recorren unos %d m sin frenar." % (v, dec(v / 3.6), t, d))


COND = [("Empieza a llover y el pavimento está mojado.", "Bajar la velocidad y dejar más distancia"),
        ("Hay neblina espesa y ves muy poco.", "Bajar mucho la velocidad y encender las luces bajas"),
        ("Un camión grande va delante y te tapa la vista.", "Alejarte un poco para ver mejor el camino"),
        ("Estás muy cansado y se te cierran los ojos.", "Detenerte en un lugar seguro y descansar"),
        ("Pasas por una calle angosta con niños jugando cerca.", "Ir muy despacio, listo para detenerte")]


def cond(R, lv):
    sit, a = R.choice(COND)
    w = pick3(R, [x[1] for x in COND] + ["Subir hasta el límite de velocidad", "Acercarte al auto de adelante para guiarte", "Encender las luces altas y acelerar"], a)
    return item("%s ¿Qué haces?" % sit, a, w, "El límite es el máximo; cuando las condiciones empeoran, se baja la velocidad y se deja más distancia.")


# ================================================================ preferencia y glorietas
P_QA = [
    ("¿Quién tiene la preferencia en la pirámide de movilidad?", "Los peatones, sobre todo personas con discapacidad o movilidad reducida",
     ["Los automóviles particulares", "El transporte de carga", "Los vehículos más grandes"],
     "La ley ordena dar preferencia primero a peatones, luego a ciclistas, al transporte público, al de carga y al final a los autos particulares."),
    ("En una glorieta, ¿quién tiene la preferencia?", "Los vehículos que ya circulan dentro de la glorieta", ["Los que van a entrar",
     "Los que vienen por la derecha", "Los vehículos más grandes"], "Antes de entrar, cede el paso a quien ya está circulando en ella."),
    ("¿En qué sentido se circula en una glorieta en México?", "En sentido contrario a las manecillas del reloj", ["En el sentido de las manecillas del reloj",
     "En cualquier sentido", "Depende del tránsito"], "En México se maneja por la derecha, así que la glorieta se recorre en sentido contrario a las manecillas."),
    ("Escuchas la sirena de una ambulancia detrás de ti. ¿Qué haces?", "Me orillo a la derecha y la dejo pasar", ["Acelero para no estorbar",
     "Me detengo en medio del carril", "Sigo igual porque tengo la luz verde"], "Los vehículos de emergencia con sirena y luces tienen preferencia."),
    ("Vas a dar vuelta y un ciclista sigue de frente por el carril a tu derecha. ¿Quién pasa primero?", "El ciclista", ["Yo, porque voy en auto",
     "El que vaya más rápido", "El que toque el claxon primero"], "Al dar vuelta cedes el paso a peatones y ciclistas que siguen de frente."),
    ("Sales de un estacionamiento o de una cochera a la calle. ¿Qué haces?", "Cedo el paso a peatones y vehículos que circulan por la calle",
     ["Salgo rápido porque tengo preferencia", "Toco el claxon y salgo", "Salgo en reversa sin mirar"],
     "Quien sale de una cochera o estacionamiento debe ceder el paso."),
    ("Llegas a un cruce de dos calles iguales, sin señales ni semáforo, al mismo tiempo que otro auto. ¿Qué se hace en muchas ciudades?",
     "Pasar uno y uno, por turno", ["Pasa el auto más grande", "Pasa el que toque primero el claxon", "Pasa el que vaya más rápido"],
     "En muchos reglamentos se usa el «uno y uno»: un vehículo de cada calle, por turno."),
    ("¿Quién tiene la preferencia en un cruce peatonal sin semáforo?", "El peatón que cruza o va a cruzar", ["El auto si va rápido",
     "El auto si no hay policía", "Quien llegue primero al centro de la calle"], "Hay que detenerse para dejar pasar a los peatones."),
    ("Un autobús escolar se detiene con las luces intermitentes para que bajen niños. ¿Qué haces?", "Me detengo y espero, con mucho cuidado",
     ["Lo rebaso rápido", "Toco el claxon para que se apuren", "Paso por el acotamiento"], "Los niños pueden cruzar de pronto delante o detrás del autobús."),
]
P_TF = [
    "en la pirámide de movilidad la preferencia la tienen primero [los peatones|los autos particulares|los camiones de carga|las motocicletas]",
    "en una glorieta tienen preferencia [los vehículos que ya circulan en ella|los que van a entrar|los que vienen por la derecha|los más grandes]",
    "en México la glorieta se recorre en sentido [contrario a las manecillas del reloj|de las manecillas del reloj|que quiera cada uno|del tránsito pesado]",
    "ante una ambulancia con sirena hay que [orillarse a la derecha y dejarla pasar|acelerar|detenerse en medio del carril|seguir igual]",
    "al salir de una cochera hay que ceder el paso [a peatones y vehículos de la calle|solo a los camiones|a nadie|solo a las motocicletas]",
    "en muchas ciudades el cruce sin señales se pasa [uno y uno|por tamaño del vehículo|por velocidad|tocando el claxon]",
    ("al dar vuelta hay que ceder el paso al ciclista que sigue de frente", "al dar vuelta el ciclista que sigue de frente debe esperar al auto"),
    ("el peatón que cruza por el cruce peatonal tiene preferencia", "el peatón debe esperar a que no pasen autos aunque esté en el cruce peatonal"),
    ("los vehículos de emergencia con sirena encendida tienen preferencia", "una ambulancia debe esperar la luz verde como todos"),
]

PYR = ["Peatones", "Ciclistas", "Transporte público", "Transporte de carga", "Automóviles particulares"]


def pyramid(R, lv):
    i, j = sorted(R.sample(range(5), 2))
    a = PYR[i]
    w = [PYR[j], "Los dos por igual", "Quien vaya más rápido"]
    sc = R.choice(["", "En una esquina sin semáforo coinciden %s y %s. " % (PYR[i].lower(), PYR[j].lower())])
    return item(sc + "Según la pirámide de movilidad, ¿quién tiene prioridad: %s o %s?" % (PYR[j].lower(), PYR[i].lower()) if R.random() < 0.5 else
                sc + "Según la pirámide de movilidad, ¿quién tiene prioridad: %s o %s?" % (PYR[i].lower(), PYR[j].lower()), a, w,
                "El orden es: peatones, ciclistas, transporte público, transporte de carga y, al final, automóviles particulares.")


SIT = [("Vas a entrar a una glorieta y un auto ya circula dentro de ella", "El auto que ya está en la glorieta"),
       ("Das vuelta a la derecha y un peatón cruza la calle a la que entras", "El peatón"),
       ("Sales de una cochera y por la calle viene una motocicleta", "La motocicleta"),
       ("Vas por la calle y una ambulancia con sirena viene detrás", "La ambulancia"),
       ("Tu calle tiene una señal de «Ceda el paso» y por la otra viene un auto", "El auto de la otra calle"),
       ("Das vuelta a la izquierda y de frente viene un auto que sigue derecho", "El auto que sigue derecho"),
       ("Un autobús escolar está detenido con las luces intermitentes y bajan niños", "Los niños que bajan del autobús"),
       ("Vas por la avenida principal y un auto quiere salir de un estacionamiento", "Tú, que vas por la avenida"),
       ("Una patrulla con la torreta y la sirena encendidas se acerca a un cruce", "La patrulla"),
       ("Das vuelta a la derecha y un ciclista sigue de frente por tu derecha", "El ciclista"),
       ("Una persona en silla de ruedas cruza la calle donde no hay cruce peatonal", "La persona en silla de ruedas"),
       ("Un camión de bomberos con sirena quiere pasar en un semáforo en rojo", "El camión de bomberos"),
       ("Tu calle tiene ALTO y un ciclista viene por la otra calle, que no tiene señal", "El ciclista de la otra calle")]


def who_first(R, lv):
    sit, a = R.choice(SIT)
    w = pick3(R, [x[1] for x in SIT] + ["Tú", "El que toque primero el claxon", "El vehículo más grande"], a)
    if a == "Tú, que vas por la avenida":
        w = ["El auto que sale del estacionamiento", "El que toque primero el claxon", "El vehículo más grande"]
    return item("%s. ¿Quién tiene la preferencia?" % sit, a, w, "Respeta la preferencia: peatones, vehículos de emergencia y quien ya circula en la glorieta o por la vía principal.")


EXITS = [(1, "a la derecha"), (2, "de frente"), (3, "a la izquierda"), (4, "de regreso")]


def glorieta(R, lv):
    n, d = R.choice(EXITS)
    w = wl(R, ["la primera", "la segunda", "la tercera", "la cuarta"], ["la primera", "la segunda", "la tercera", "la cuarta"][n - 1],
           lambda x: "Por %s salida" % x)
    a = "Por %s salida" % ["la primera", "la segunda", "la tercera", "la cuarta"][n - 1]
    return item(S.one("glorieta-p") + "Entras a una glorieta con cuatro salidas iguales, en cruz. Quieres ir %s. ¿Por qué salida sales, contando desde la tuya?" % d,
                a, w, "En México se gira en sentido contrario a las manecillas: la 1.ª salida va a la derecha, la 2.ª de frente, la 3.ª a la izquierda y la 4.ª de regreso.")


SIREN = [("Vas por un carril y una ambulancia con sirena viene detrás", "Orillarte a la derecha con cuidado y dejarla pasar"),
         ("Estás detenido en un semáforo en rojo y una ambulancia necesita pasar", "Moverte un poco solo si es seguro para abrirle paso, sin cruzar el semáforo de golpe"),
         ("Una ambulancia viene de frente por tu carril en una calle angosta", "Detenerte a la orilla y esperar a que pase"),
         ("Ya pasó la ambulancia y otra patrulla viene atrás con sirena", "Esperar a la orilla a que pasen todos los vehículos de emergencia"),
         ("Un vehículo de emergencia pasa con las luces encendidas pero sin sirena, sin prisa", "Darle espacio y seguir con precaución")]


def siren(R, lv):
    sit, a = R.choice(SIREN)
    w = pick3(R, [x[1] for x in SIREN] + ["Acelerar para que no te alcance", "Frenar de golpe en medio del carril", "Seguirla de cerca para avanzar más rápido"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Los vehículos de emergencia con sirena tienen preferencia. Ábreles paso con calma y sin poner en riesgo a nadie.")


CROSS = [("hay un peatón esperando en la orilla del cruce peatonal", "Detenerme y dejarlo cruzar"),
         ("un niño corre detrás de una pelota hacia la calle", "Frenar y estar listo para detenerme por completo"),
         ("una persona mayor cruza despacio y el semáforo ya cambió a verde para ti", "Esperar a que termine de cruzar"),
         ("una persona con bastón blanco empieza a cruzar", "Detenerme y esperar a que cruce sin tocar el claxon"),
         ("un grupo de estudiantes cruza a la salida de la escuela", "Detenerme y esperar a que crucen todos")]


def peds(R, lv):
    sit, a = R.choice(CROSS)
    w = pick3(R, [x[1] for x in CROSS] + ["Tocar el claxon para que se apure", "Pasar despacio por detrás de la persona", "Acelerar para pasar antes que llegue"], a)
    return item("Vas manejando y %s. ¿Qué haces?" % sit, a, w, "Los peatones son los primeros en la pirámide de movilidad: se les cede el paso y se les da tiempo.")


# ================================================================ rebase, carriles y carretera
O_QA = [
    ("¿Por qué lado se rebasa en México?", "Por la izquierda", ["Por la derecha", "Por cualquier lado", "Por el acotamiento"],
     "Se maneja por la derecha y se rebasa por la izquierda, regresando a la derecha cuando ya es seguro."),
    ("¿Dónde está prohibido rebasar?", "En curvas, puentes, cruces de ferrocarril y donde hay raya continua", ["En rectas con buena visibilidad",
     "En carreteras de cuatro carriles", "En ningún lugar si vas rápido"], "En esos lugares no ves si viene alguien de frente."),
    ("¿Para qué sirve el acotamiento?", "Para detenerse en una emergencia", ["Para rebasar por la derecha", "Para circular más rápido",
     "Para estacionarse a descansar un rato"], "El acotamiento no es un carril para circular ni para rebasar."),
    ("En una carretera de dos carriles por sentido, ¿qué carril se usa normalmente?", "El de la derecha; el izquierdo es para rebasar",
     ["El de la izquierda siempre", "Cualquiera, sin importar la velocidad", "El acotamiento"], "Circula por la derecha y usa la izquierda solo para rebasar."),
    ("Te van a rebasar. ¿Qué haces?", "Mantengo mi velocidad o la bajo, y me pego a la derecha", ["Acelero para que no me rebase",
     "Me paso al centro del camino", "Freno de golpe"], "Facilita el rebase: no aceleres mientras te rebasan."),
    ("¿Qué haces antes de cambiar de carril?", "Miro los espejos y el punto ciego, y pongo la direccional con tiempo", ["Cambio rápido sin avisar",
     "Toco el claxon y me cambio", "Solo miro el espejo interior"], "El punto ciego no se ve en los espejos: voltea un momento antes de cambiar."),
    ("Se te descompone el auto en la carretera. ¿Qué haces?", "Me orillo, enciendo las luces intermitentes y coloco los triángulos de seguridad",
     ["Me quedo en mi carril con el auto apagado", "Me bajo a pedir aventón en medio del camino", "Enciendo solo las luces altas"],
     "Los triángulos avisan con tiempo a los demás conductores."),
    ("¿Qué número puedes marcar para pedir auxilio vial en carreteras federales?", "078 (Ángeles Verdes)", ["060", "089", "123"],
     "Los Ángeles Verdes dan auxilio mecánico y orientación en carreteras federales; para una emergencia marca el 911."),
    ("¿Qué haces al llegar a una caseta de cobro?", "Bajo la velocidad con tiempo y elijo el carril correcto (efectivo o pago electrónico)",
     ["Me cambio de carril al último momento", "Paso sin detenerme", "Me detengo en el acotamiento"], "Elige el carril con tiempo para no cruzarte frente a otros."),
]
O_TF = [
    "en México se rebasa por [la izquierda|la derecha|el acotamiento|el carril que esté libre]",
    "el acotamiento sirve para [detenerse en una emergencia|rebasar por la derecha|circular más rápido|estacionarse a dormir]",
    "en una carretera de dos carriles por sentido, el carril izquierdo es para [rebasar|circular siempre|estacionarse|los camiones de carga]",
    "está prohibido rebasar en [las curvas|las rectas con buena visibilidad|las carreteras de cuatro carriles|las autopistas]",
    "antes de cambiar de carril hay que revisar los espejos y [el punto ciego|el velocímetro|el radio|la guantera]",
    "el auxilio vial de los Ángeles Verdes se pide al número [078|060|089|123]",
    "al ser rebasado hay que [mantener o bajar la velocidad|acelerar|frenar de golpe|pasarse al centro]",
    ("no se rebasa en un puente ni en un cruce de ferrocarril", "en un puente se puede rebasar si se va rápido"),
    ("al descomponerse el auto se colocan los triángulos de seguridad", "al descomponerse el auto basta con encender las luces altas"),
]

SLOW = ["un tractor lento", "un camión de carga", "una camioneta con muebles", "un autobús", "un ciclista"]


def ov_decide(R, lv):
    line = R.choice(["discontinua", "continua"])
    vis = R.choice(["buena visibilidad", "una curva adelante", "una subida que no deja ver"])
    opp = R.choice(["el carril contrario libre", "un auto que viene de frente"])
    why = []
    if line == "continua":
        why.append("La raya continua prohíbe rebasar.")
    if vis != "buena visibilidad":
        why.append("Con %s no ves si viene alguien." % vis)
    if opp != "el carril contrario libre":
        why.append("Viene un auto de frente.")
    a = "No" if why else "Sí, con la direccional y regresando a la derecha con espacio"
    w = [x for x in ["No", "Sí, con la direccional y regresando a la derecha con espacio", "Sí, si tocas el claxon", "Sí, si aceleras mucho"] if x != a]
    return item("Delante va %s. Hay raya amarilla %s, %s y %s. ¿Puedes rebasar?" % (R.choice(SLOW), line, vis, opp), a, w[:3],
                " ".join(why) if why else "La raya es discontinua, ves bien y el carril contrario está libre: puedes rebasar con cuidado.")


def ov_time(R, lv):
    dv = R.choice([10, 15, 18, 20, 30, 36])
    L = R.choice([30, 40, 45, 50, 60, 72, 90])
    t = L / (dv / 3.6)
    f = lambda x: "Unos %s segundos" % dec(x, 1).replace(".0", "")
    w = wl(R, [L / dv, t / 2, t * 2, L / 3.6, t + 5], t, f)
    if not w:
        return None
    return item("Para rebasar vas %d km/h más rápido que el vehículo de adelante y necesitas avanzar %d m más que él. ¿Cuánto dura el rebase?" % (dv, L), f(t), w,
                "%d km/h ≈ %s m/s. %d ÷ %s ≈ %s segundos. Todo ese tiempo el carril contrario debe estar libre."
                % (dv, dec(dv / 3.6), L, dec(dv / 3.6), dec(t, 1).replace(".0", "")))


BREAK = [("Se te ponchó una llanta en la carretera", "Orillarte con cuidado, encender las intermitentes y colocar los triángulos"),
         ("Te quedaste sin gasolina en la autopista", "Orillarte en el acotamiento, encender las intermitentes y pedir auxilio"),
         ("El motor se calentó y sale vapor", "Orillarte, apagar el motor y esperar a que se enfríe antes de abrir"),
         ("Hay un accidente delante y los autos se detienen", "Bajar la velocidad, encender las intermitentes y no detenerte a mirar")]


def breakdown(R, lv):
    sit, a = R.choice(BREAK)
    w = pick3(R, [x[1] for x in BREAK] + ["Quedarte en tu carril y bajarte a revisar", "Seguir manejando hasta la próxima ciudad"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Sal del camino si puedes, hazte visible (intermitentes, triángulos) y pide ayuda al 911 o al 078 en carreteras federales.")


# ================================================================ vueltas y estacionamiento
E_QA = [
    ("¿Desde qué carril das vuelta a la derecha?", "Desde el carril de la derecha", ["Desde el carril de la izquierda", "Desde el carril central",
     "Desde cualquier carril"], "Colócate con tiempo en el carril de la derecha y pon la direccional."),
    ("¿Desde qué carril das vuelta a la izquierda en una calle de doble sentido?", "Desde el carril más a la izquierda de tu sentido",
     ["Desde el carril de la derecha", "Desde el acotamiento", "Desde el carril contrario"], "Sin invadir el carril contrario."),
    ("¿Cuándo pones la direccional para dar vuelta?", "Con tiempo, antes de empezar a frenar o a moverte", ["Cuando ya estás dando la vuelta",
     "Solo si viene alguien detrás", "Nunca en calles vacías"], "La direccional avisa a todos lo que vas a hacer."),
    ("¿Dónde no se puede estacionar?", "Frente a una cochera, en un cruce peatonal o donde la guarnición está pintada de amarillo",
     ["En un cajón de estacionamiento libre", "Junto a la banqueta en una calle permitida", "En un estacionamiento público"],
     "Estacionar ahí estorba a peatones y vehículos o está prohibido por la pintura."),
    ("¿Se puede estacionar en un lugar reservado para personas con discapacidad sin tener el permiso?", "No, nunca",
     ["Sí, si es por poco tiempo", "Sí, si dejas las intermitentes", "Sí, de noche"], "Esos lugares son solo para vehículos con el permiso correspondiente."),
    ("¿A qué distancia de la banqueta debe quedar el auto al estacionarse en paralelo?", "Lo más cerca posible, sin subir las llantas",
     ["A un metro", "Con dos llantas sobre la banqueta", "En medio del carril"], "Así no estorbas a los demás vehículos."),
    ("Te estacionas en una bajada junto a la banqueta. ¿Hacia dónde giras las llantas?", "Hacia la banqueta", ["Hacia el centro de la calle",
     "Derechas", "No importa"], "Si el auto se mueve, la llanta se detiene contra la banqueta. Pon también el freno de mano."),
    ("¿Se puede dar vuelta en U en cualquier calle?", "No; solo donde está permitido y es seguro", ["Sí, en cualquier calle",
     "Sí, si tocas el claxon", "Sí, en las curvas"], "Está prohibida donde hay señal, en curvas, puentes y donde no se ve bien."),
    ("¿Qué haces antes de abrir la puerta del auto estacionado del lado de la calle?", "Miro si vienen vehículos o ciclistas",
     ["Abro rápido para salir pronto", "Toco el claxon y abro", "Abro sin mirar si es de día"], "Una puerta abierta de pronto puede tirar a un ciclista."),
]
E_TF = [
    "para dar vuelta a la derecha hay que colocarse en el carril de la [derecha|izquierda|centro|acotamiento]",
    "la direccional se pone [con tiempo, antes de maniobrar|cuando ya diste la vuelta|solo si viene alguien|solo de noche]",
    "la guarnición amarilla indica que está prohibido [estacionarse|circular|dar vuelta|caminar]",
    "al estacionarte en bajada junto a la banqueta giras las llantas hacia [la banqueta|el centro de la calle|al frente|cualquier lado]",
    "antes de abrir la puerta del lado de la calle hay que mirar si vienen [vehículos o ciclistas|peatones en la banqueta solamente|patrullas|camiones de basura]",
    "los lugares para personas con discapacidad solo los usan [los vehículos con el permiso|los que paran poco tiempo|los taxis|todos de noche]",
    ("la vuelta en U está prohibida en curvas y puentes", "la vuelta en U se permite en curvas si no viene nadie"),
    ("no se debe estacionar frente a una cochera", "se puede estacionar frente a una cochera si es menos de una hora"),
]

PARK = [("frente a una cochera", False), ("en un puente", False), ("en una curva", False), ("en una parada de autobús", False),
        ("en un carril exclusivo para bicicletas", False), ("en el acotamiento de la autopista para descansar", False),
        ("en una calle donde una placa permite estacionarse", True), ("en la esquina, invadiendo el cruce peatonal", False), ("en un cruce peatonal", False), ("en un cajón de estacionamiento libre", True),
        ("junto a una guarnición pintada de amarillo", False), ("en un lugar para personas con discapacidad, sin permiso", False),
        ("junto a la banqueta, en una calle sin prohibiciones", True), ("en doble fila para entrar a la tienda", False),
        ("sobre la banqueta", False), ("en un estacionamiento público", True), ("frente a una toma de agua para bomberos", False)]


def park_ok(R, lv):
    wh, ok = R.choice(PARK)
    a = "Sí" if ok else "No"
    w = [x for x in ["Sí", "No", "Solo con las intermitentes encendidas", "Solo por menos de una hora"] if x != a]
    return item("Quieres estacionar tu auto %s. ¿Está permitido?" % wh, a, w,
                "Se puede estacionar donde no estorbas ni hay prohibición. %s." % ("Aquí sí se puede" if ok else "Aquí está prohibido"))


TURNS = [("a la derecha", "Ponerte en el carril derecho, poner la direccional y ceder el paso a peatones"),
         ("a la izquierda en una calle de doble sentido", "Ponerte en el carril izquierdo de tu sentido y ceder el paso a los que vienen de frente"),
         ("en U donde está permitido", "Asegurarte de que nadie viene en ningún sentido antes de girar")]


SLOPE = [("en una bajada, junto a la banqueta", "Hacia la banqueta"), ("en una subida, junto a la banqueta", "Hacia el centro de la calle"),
         ("en una bajada, en un camino sin banqueta", "Hacia la orilla del camino"), ("en una subida, en un camino sin banqueta", "Hacia la orilla del camino")]


def slope(R, lv):
    wh, a = R.choice(SLOPE)
    gear = R.choice(["caja manual", "transmisión automática"])
    w = pick3(R, ["Hacia la banqueta", "Hacia el centro de la calle", "Hacia la orilla del camino", "Derechas, sin girar"], a)
    return item("Te estacionas %s; tu auto es de %s. Además del freno de mano, ¿hacia dónde giras las llantas delanteras?" % (wh, gear), a, w,
                "Así, si el auto se mueve, la llanta se detiene contra la banqueta o sale hacia la orilla y no hacia la calle. "
                "Con caja manual deja también una velocidad puesta; con automática, la posición P.")


DOOR = [("Vas a abrir la puerta del lado de la calle", "Mirar el espejo y voltear por si viene un ciclista o un auto"),
        ("Vas a salir en reversa de un cajón de estacionamiento", "Mirar alrededor y salir muy despacio, cediendo el paso"),
        ("Vas a incorporarte a la calle desde el estacionamiento", "Poner la direccional y esperar un espacio seguro"),
        ("Un niño va a bajar del auto en una calle con tránsito", "Que baje por el lado de la banqueta")]


def door(R, lv):
    sit, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Hacerlo rápido para no estorbar", "Tocar el claxon y hacerlo sin mirar"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Al estacionar y al salir del lugar, los demás no esperan tu maniobra: mira bien y cede el paso.")


LANES = ["el carril derecho", "el carril central", "el carril izquierdo"]
GOAL = [("dar vuelta a la derecha", "el carril derecho"), ("dar vuelta a la izquierda", "el carril izquierdo"), ("seguir de frente", None)]


def lane_turn(R, lv):
    ln = R.choice(LANES)
    goal, need = R.choice(GOAL)
    dist = R.choice([30, 50, 80, 150, 300])
    if need is None:
        a = "Sí, puedes seguir en tu carril"
        why = "Para seguir de frente sirve cualquier carril que no sea solo de vuelta."
    elif need == ln:
        a = "Sí, ya estás en el carril correcto"
        why = "Para %s se usa %s, y ya estás en él." % (goal, need)
    elif dist >= 80:
        a = "Cambiarte con tiempo a %s, con direccional y revisando el punto ciego" % need
        why = "Hay distancia suficiente: cámbiate con calma a %s." % need
    else:
        a = "No cruzar los carriles de golpe: seguir y buscar otra vuelta más adelante"
        why = "A %d m ya no hay espacio para cruzar carriles con seguridad; es mejor dar la vuelta más adelante." % dist
    opts = ["Sí, puedes seguir en tu carril", "Sí, ya estás en el carril correcto",
            "Cambiarte con tiempo a %s, con direccional y revisando el punto ciego" % (need or "el carril derecho"),
            "No cruzar los carriles de golpe: seguir y buscar otra vuelta más adelante", "Dar la vuelta desde tu carril tocando el claxon",
            "Frenar en tu carril hasta que te dejen pasar"]
    w = pick3(R, opts, a)
    return item("Vas por %s de una avenida de tres carriles y quieres %s a %d m. ¿Qué haces?" % (ln, goal, dist), a, w, why)


UT = [("hay una señal de prohibida la vuelta en U", False), ("estás en una curva", False), ("estás sobre un puente", False),
      ("hay un retorno marcado y ves bien en los dos sentidos", True), ("no ves si viene alguien por una subida", False),
      ("estás en un cruce con semáforo y una placa lo permite", True)]


def uturn(R, lv):
    sit, ok = R.choice(UT)
    a = "Sí, con cuidado" if ok else "No"
    w = [x for x in ["Sí, con cuidado", "No", "Sí, si tocas el claxon", "Sí, si lo haces rápido"] if x != a]
    return item("Quieres dar vuelta en U y %s. ¿Puedes hacerlo?" % sit, a, w,
                "La vuelta en U se hace solo donde está permitida y se ve bien en los dos sentidos; nunca en curvas, puentes ni con señal que la prohíbe.")


def turn_how(R, lv):
    t, a = R.choice(TURNS)
    w = pick3(R, [x[1] for x in TURNS] + ["Girar desde cualquier carril tocando el claxon", "Poner la direccional ya en medio de la vuelta"], a)
    return item("Vas a dar vuelta %s. ¿Qué es lo correcto?" % t, a, w, "Colócate en el carril correcto con tiempo, pon la direccional y respeta la preferencia.")


def lane_q(R, lv):
    return Q.lane(R, lv)


UNITS = [
    U("velocidad-y-distancia", 1, "Velocidad y distancia: límites, distancia de frenado y 3 segundos", "Velocidad y distancia",
      "Examen de manejo: 1000 preguntas sobre los límites de velocidad de la Ley General de Movilidad y Seguridad Vial, la distancia de frenado y la regla de los 3 segundos.",
      "El límite es el máximo; deja al menos 3 segundos", "Límites de la ley general, distancia de reacción y de frenado, y cuánta distancia dejar con lluvia, neblina o cansancio.",
      "Ley General de Movilidad y Seguridad Vial (art. 49, límites de velocidad) y manejo defensivo",
      ["La ley general fija <b>30 km/h</b> en calles secundarias, <b>50 km/h</b> en avenidas primarias, <b>20 km/h</b> cerca de hospitales y escuelas, y <b>110 km/h</b> para autos en carreteras federales.",
       "La <b>distancia para detenerte</b> = distancia de reacción + distancia de frenado. Al <b>duplicar la velocidad</b>, la de frenado se hace unas <b>cuatro veces</b> mayor.",
       "Deja al menos <b>3 segundos</b> con el auto de adelante, y más con lluvia, neblina o cansancio."],
      [("Vas a 72 km/h y quieres dejar 3 segundos. ¿Cuántos metros son?", ["72 ÷ 3.6 = 20 m por segundo", "20 × 3 = 60 m"], "Unos 60 m")],
      ["Pensar que el límite es la velocidad que hay que llevar.", "Creer que al doble de velocidad se frena en el doble de distancia.", "Ir pegado al auto de adelante con lluvia."],
      [("¿Todos los estados tienen los mismos límites?", "La ley general da los máximos. Cada estado o ciudad puede poner límites más bajos con señales; siempre manda la señal."),
       ("¿Cómo cuento los 3 segundos?", "Elige un punto fijo; cuando el auto de adelante lo pase, cuenta «mil uno, mil dos, mil tres». No debes llegar antes al punto.")],
      dict(qa=V_QA, tf=V_TF, topic="la velocidad y la distancia"),
      [(14, ctx(road_speed, WX)), (14, ctx(three_sec, GEN)), (12, ctx(stop_sum, GEN)), (12, ctx(brake_scale, GEN)), (12, ctx(reaction, GEN)), (12, ctx(cond, GEN))]),
    U("preferencia-y-glorietas", 2, "Preferencia y glorietas: pirámide de movilidad y emergencias", "Preferencia y glorietas",
      "Examen de manejo: 1000 preguntas sobre la preferencia de paso: pirámide de movilidad, peatones, glorietas, uno y uno, vehículos de emergencia y autobuses escolares.",
      "Primero los peatones; en la glorieta, quien ya está dentro", "La pirámide de movilidad, a quién ceder el paso al dar vuelta, cómo usar una glorieta y qué hacer ante una ambulancia.",
      "Ley General de Movilidad y Seguridad Vial (jerarquía de la movilidad) y reglas de preferencia de paso",
      ["La <b>pirámide de movilidad</b> da la preferencia a <b>peatones</b>, luego a ciclistas, transporte público, carga y, al final, autos particulares.",
       "En la <b>glorieta</b> se gira en sentido contrario a las manecillas y tiene preferencia <b>quien ya circula dentro</b>.",
       "Ante una <b>ambulancia, patrulla o bomberos</b> con sirena, oríllate a la derecha y déjalos pasar."],
      [("En una glorieta en cruz quieres ir a la izquierda. ¿Por qué salida sales?", ["1.ª: derecha", "2.ª: de frente", "3.ª: izquierda"], "Por la tercera salida")],
      ["Entrar a la glorieta sin ceder el paso a quien ya está dentro.", "Dar vuelta sin ceder el paso a peatones y ciclistas.", "Acelerar al oír una sirena."],
      [("¿Qué es el «uno y uno»?", "En cruces sin semáforo, muchos reglamentos piden pasar por turno: un vehículo de cada calle, en el orden en que llegan."),
       ("¿Por qué los peatones tienen la preferencia?", "Porque son los más vulnerables: un choque con un auto puede ser mortal para ellos.")],
      dict(qa=P_QA, tf=P_TF, topic="la preferencia de paso"),
      [(14, ctx(pyramid, GEN)), (20, ctx(who_first, GEN)), (14, ctx(glorieta, GEN)), (14, ctx(siren, WX)), (14, ctx(peds, WX)), (10, ctx(Q.meaning(["glorieta-p", "ceda-el-paso", "alto", "peatones-p", "ciclistas-p", "zona-escolar"]), GEN)),
       (8, Q.pick(["glorieta-p", "ceda-el-paso", "alto"], S.keys()))]),
    U("rebase-carriles-y-carretera", 3, "Rebase, carriles y carretera: raya central, acotamiento y averías", "Rebase, carriles y carretera",
      "Examen de manejo: 1000 preguntas sobre rebase, carriles, raya central, acotamiento, casetas, averías en carretera y auxilio vial.",
      "Se rebasa por la izquierda, y solo donde se ve bien", "Cuándo se puede rebasar, cuánto dura un rebase, para qué sirve el acotamiento y qué hacer si el auto se descompone.",
      "Reglas de rebase, uso de carriles y conducción en carreteras",
      ["En México se maneja por la derecha y se <b>rebasa por la izquierda</b>. No se rebasa en curvas, puentes, cruces de ferrocarril ni con <b>raya continua</b>.",
       "El <b>acotamiento</b> es para emergencias, no para circular ni para rebasar.",
       "Si el auto se descompone: oríllate, <b>luces intermitentes</b>, <b>triángulos</b> y pide ayuda al <b>911</b> o al <b>078</b> (Ángeles Verdes)."],
      [("Vas 18 km/h más rápido y necesitas avanzar 50 m más. ¿Cuánto dura el rebase?", ["18 km/h = 5 m/s", "50 ÷ 5 = 10 s"], "Unos 10 segundos")],
      ["Rebasar en curva o con raya continua.", "Usar el acotamiento para rebasar.", "Acelerar cuando alguien te está rebasando."],
      [("¿Puedo rebasar por la derecha?", "En general no. Se rebasa por la izquierda; por la derecha solo cuando el de adelante va a dar vuelta a la izquierda y hay carril para hacerlo."),
       ("¿Qué son los Ángeles Verdes?", "Un servicio gratuito de auxilio mecánico y orientación en carreteras federales; se llama al 078.")],
      dict(qa=O_QA, tf=O_TF, topic="el rebase y los carriles"),
      [(16, ctx(ov_decide, GEN)), (12, ctx(ov_time, GEN)), (14, ctx(Q.lane, GEN)), (12, ctx(breakdown, WX)),
       (8, ctx(Q.meaning(["prohibido-rebasar", "doble-circulacion", "conserve-su-derecha", "reduccion-carriles", "incorporacion", "autopista"]), GEN))]),
    U("vueltas-y-estacionamiento", 4, "Vueltas y estacionamiento: carriles, direccionales y prohibiciones", "Vueltas y estacionamiento",
      "Examen de manejo: 1000 preguntas sobre vueltas, direccionales, vuelta en U y estacionamiento: guarnición amarilla, cocheras, lugares para personas con discapacidad y pendientes.",
      "Carril correcto, direccional con tiempo y sin estorbar", "Desde qué carril dar vuelta, cuándo poner la direccional, dónde está prohibido estacionarse y cómo dejar el auto en una pendiente.",
      "Reglas de vueltas y estacionamiento de los reglamentos de tránsito",
      ["Para dar vuelta, colócate con tiempo en el <b>carril correcto</b> y pon la <b>direccional</b> antes de frenar.",
       "No te estaciones frente a cocheras, en cruces peatonales, donde la <b>guarnición es amarilla</b>, en doble fila ni en lugares para personas con discapacidad sin permiso.",
       "En una <b>bajada</b> junto a la banqueta, gira las llantas hacia la banqueta y pon el freno de mano."],
      [("Te estacionas en bajada junto a la banqueta. ¿Hacia dónde giras las llantas?", ["Si el auto se mueve, la llanta debe tocar la banqueta"], "Hacia la banqueta")],
      ["Poner la direccional cuando ya estás dando la vuelta.", "Estacionarse «un momentito» en doble fila.", "Abrir la puerta sin mirar si viene un ciclista."],
      [("¿Me pueden multar por estacionarme en doble fila?", "Sí. Está prohibido en los reglamentos de tránsito porque bloquea un carril."),
       ("¿Qué hago si no sé si puedo estacionarme?", "Busca señales y la pintura de la guarnición. Si hay duda, busca otro lugar.")],
      dict(qa=E_QA, tf=E_TF, topic="las vueltas y el estacionamiento"),
      [(22, ctx(park_ok, GEN)), (12, ctx(turn_how, GEN)), (14, ctx(slope, WX)), (12, ctx(door, WX)), (16, ctx(lane_turn, GEN)), (12, ctx(uturn, GEN)), (10, ctx(Q.meaning(["prohibido-estacionarse", "estacionamiento-permitido", "prohibida-vuelta-izquierda",
                                                                            "prohibida-vuelta-derecha", "prohibida-vuelta-u", "un-sentido"]), GEN)),
       (10, Q.pick(["prohibido-estacionarse", "prohibida-vuelta-u", "prohibida-vuelta-izquierda"], S.keys())), (10, ctx(Q.lights, GEN))]),
]
