# -*- coding: utf-8 -*-
"""Test DGT permiso B, parte 2: prioridad e intersecciones, velocidad y distancias, adelantamiento y autopistas, parada y estacionamiento (drv.py es normas-de-circulacion)."""
import drv
from sci_common import item
from es_drv_d1 import ctx, pick3, GEN, WX


def U(*a, **k):
    return drv.U("es", *a, **k)


def num(x):
    x = round(x, 1)
    return ("%d" % x) if x == int(x) else ("%.1f" % x).replace(".", ",")


def opts_m(R, a, cand, unit="m"):
    w = [c for c in dict.fromkeys(round(c, 1) for c in cand) if c > 0 and abs(c - a) > 0.4]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return "%s %s" % (num(a), unit), ["%s %s" % (num(c), unit) for c in w[:3]]


VEH = ["un turismo", "un camión", "una motocicleta", "una furgoneta", "un autobús", "un taxi", "una autocaravana"]


# ================================================================ prioridad e intersecciones
PR_QA = [
    ("¿Quién tiene prioridad en un cruce sin señales ni semáforo?", "El vehículo que llega por la derecha", ["El vehículo que llega por la izquierda",
     "El vehículo más grande", "El primero que toca el claxon"], "Sin señalización rige la prioridad de los vehículos que llegan por la derecha."),
    ("Sales de un camino de tierra a una carretera asfaltada. ¿Quién tiene prioridad?", "Los vehículos que circulan por la vía pavimentada",
     ["Tú, si llegas por la derecha", "El más rápido", "Nadie"], "Los vehículos que circulan por una vía pavimentada tienen prioridad sobre los que salen de una vía sin pavimentar."),
    ("Giras a la izquierda en un cruce. De frente viene un coche que sigue recto. ¿Quién pasa primero?", "El coche que viene de frente",
     ["Tú, porque has puesto el intermitente", "El que llega por la derecha", "El vehículo más pequeño"],
     "Para girar a la izquierda hay que dejar pasar a los vehículos que vienen de frente."),
    ("Giras a la derecha. Un ciclista sigue recto a tu derecha por el carril bici. ¿Qué haces?", "Le dejo pasar antes de girar",
     ["Paso: soy más grande", "Toco el claxon para que pare", "Giro a la vez que él"],
     "Antes de girar mira el retrovisor y el ángulo muerto, y deja pasar a los ciclistas que siguen recto."),
    ("Giras hacia una calle y unos peatones la están cruzando. ¿Qué haces?", "Espero a que terminen de cruzar", ["Paso entre ellos", "Toco el claxon",
     "Paso si no están en un paso de peatones"], "Al girar debes ceder el paso a los peatones que cruzan la calzada a la que te incorporas, aunque no haya paso de peatones."),
    ("Se acerca una ambulancia con luces azules y sirena. ¿Qué haces?", "Le dejo paso apartándome sin peligro", ["Sigo normalmente",
     "La sigo para ir más rápido", "Me detengo en medio de la calzada"],
     "Los vehículos prioritarios en servicio de urgencia, con luces azules y sirena, tienen prioridad: hay que facilitarles el paso."),
    ("¿Quién tiene prioridad en una glorieta?", "Los vehículos que ya circulan por ella", ["Los que entran por la derecha", "Los más grandes",
     "Los que van a salir por la primera salida"], "En las glorietas tienen prioridad los vehículos que ya circulan por el anillo sobre los que quieren entrar."),
    ("Te incorporas a una autovía por el carril de aceleración. ¿Quién tiene prioridad?", "Los vehículos que circulan por la autovía",
     ["Tú, porque vienes por la derecha", "El que vaya más despacio", "Nadie"], "Quien se incorpora desde el carril de aceleración debe ceder el paso a los que ya circulan por la autovía."),
    ("En un tramo estrecho con mucha pendiente, sin señales, ¿quién tiene preferencia?", "El vehículo que sube", ["El vehículo que baja", "El más rápido",
     "El que toque el claxon primero"], "En los tramos de gran pendiente tiene preferencia el que circula en sentido ascendente, salvo que tenga más cerca un apartadero."),
    ("Tu coche se queda parado sobre un paso a nivel. ¿Qué haces primero?", "Hago bajar a todos y nos alejamos de las vías",
     ["Me quedo en el coche y espero", "Intento repararlo allí", "Abro el capó y espero"], "Primero se aleja a las personas de las vías y después se da la alarma (112)."),
    ("¿Cómo actúas ante un cruce atascado?", "No entro si puedo quedarme parado en medio", ["Entro para no perder mi sitio", "Toco el claxon para pasar",
     "Paso aunque esté en rojo"], "No se debe entrar en un cruce si es probable quedarse detenido en él y bloquear el paso transversal."),
    ("Un vehículo con luz amarilla giratoria (por ejemplo, una grúa o una máquina quitanieves) ¿tiene prioridad?", "No, solo avisa de un peligro o de un vehículo lento",
     ["Sí, siempre", "Sí, pero solo de noche", "Sí, si además toca el claxon"], "La luz amarilla avisa de un vehículo especial o lento; no da prioridad."),
]
PR_TF = [
    "en un cruce sin señales tiene prioridad el vehículo que llega por la [derecha|izquierda|parte de enfrente|parte de atrás]",
    "quien sale de un camino sin pavimentar cede el paso [a los vehículos de la vía pavimentada|solo a los peatones|solo a los que vienen por la derecha|a nadie]",
    "para girar a la izquierda se deja pasar a los vehículos que [vienen de frente|vienen detrás|están estacionados|están a la derecha]",
    "los vehículos prioritarios tienen preferencia cuando llevan [luces azules y sirena|las luces de emergencia|las luces antiniebla|solo el claxon]",
    "en una glorieta tienen prioridad los vehículos que [ya circulan por ella|quieren entrar|vienen por la derecha|van más rápido]",
    "quien se incorpora a una autovía por el carril de aceleración [cede el paso a los que circulan por ella|tiene siempre prioridad|puede detenerse en el carril central|debe tocar el claxon]",
    "en un tramo estrecho de gran pendiente tiene preferencia, en general, el vehículo que [sube|baja|es más grande|llega por la izquierda]",
    "al girar se cede el paso a los [peatones que cruzan|vehículos estacionados|vehículos que vienen detrás|autobuses parados]",
    "antes de girar se comprueban [el retrovisor y el ángulo muerto|solo el velocímetro|solo el retrovisor interior|solo la radio]",
    "la luz amarilla giratoria de un vehículo [avisa de un peligro pero no da prioridad|da siempre prioridad|vale solo de noche|prohíbe adelantar]",
    ("si el coche se queda parado en un paso a nivel, primero se aleja a las personas", "si el coche se queda parado en un paso a nivel, se queda uno dentro"),
    ("en el STOP se cede el paso también a los que llegan por la izquierda", "en el STOP solo se cede el paso a los que llegan por la derecha"),
]

MYSIGN = [("sin señales ni semáforo", None), ("con un STOP en tu vía", "stop"), ("con un «Ceda el paso» en tu vía", "ceda"),
          ("con la señal «Intersección con prioridad» (tienes prioridad en este cruce)", "prio"),
          ("circulando por una calzada con prioridad (cuadrado amarillo)", "prio")]
OTHER = [("por la derecha", "derecha"), ("por la izquierda", "izquierda"), ("de frente, y sigue recto", "frente")]
MOVE = [("seguir recto", "recto"), ("girar a la izquierda", "izquierda"), ("girar a la derecha", "derecha")]


def crossing(R, lv):
    ms, kind = R.choice(MYSIGN)
    od, o = R.choice(OTHER)
    mv, m = R.choice(MOVE)
    veh = R.choice(VEH)
    if o == "frente":
        if m != "izquierda":
            return None
        first, why = "otro", "Al girar a la izquierda se deja pasar a los vehículos que vienen de frente."
    elif kind in ("stop", "ceda"):
        first, why = "otro", "Con %s debes ceder el paso a los vehículos de la vía que cruzas." % ("el STOP" if kind == "stop" else "el «Ceda el paso»")
    elif kind == "prio":
        first, why = "yo", "Con esta señal, los vehículos que llegan por la vía transversal deben cederte el paso."
    else:
        first = "otro" if o == "derecha" else "yo"
        why = "Sin señales rige la prioridad de la derecha: %s." % ("pasa primero el vehículo de la derecha" if o == "derecha" else "el vehículo de la izquierda debe dejarte pasar")
    a = {"otro": "Dejo pasar al otro vehículo", "yo": "Paso primero, con precaución"}[first]
    w = [x for x in ["Dejo pasar al otro vehículo", "Paso primero, con precaución", "Pasa primero el que toque el claxon", "Pasamos a la vez"] if x != a]
    return item("Llegas a un cruce %s. Quieres %s. Llega %s %s. ¿Quién pasa primero?" % (ms, mv, veh, od), a, w, why)


EMERG = [("un camión de bomberos con luces azules y sirena", True), ("una ambulancia con luces azules y sirena", True),
         ("un coche de la Guardia Civil con luces azules y sirena", True), ("una grúa con la luz amarilla giratoria", False),
         ("una máquina quitanieves con la luz amarilla giratoria", False), ("una ambulancia sin luces ni sirena", False)]


def emergency(R, lv):
    who, prio = R.choice(EMERG)
    a = "Le facilito el paso apartándome sin peligro" if prio else "Le dejo pasar si hace falta, pero no tiene prioridad"
    w = [x for x in ["Le facilito el paso apartándome sin peligro", "Le dejo pasar si hace falta, pero no tiene prioridad",
                     "No cambio nada, la prioridad es mía", "Me detengo en medio de la calzada"] if x != a]
    return item("Por el retrovisor ves %s. ¿Qué haces?" % who, a, w,
                "Los vehículos prioritarios (bomberos, policía, ambulancias) tienen preferencia cuando usan luces azules y sirena. "
                "La luz amarilla solo avisa de un vehículo especial o lento: no da prioridad.")


def rail(R, lv):
    k = R.randrange(3)
    if k == 0:
        st = R.choice(["Las luces rojas parpadean.", "Las semibarreras empiezan a bajar.", "Suena una señal acústica y las luces rojas parpadean."])
        a = "Me detengo antes del paso a nivel"
        w = ["Acelero para pasar antes que el tren", "Cruzo muy despacio", "Rodeo las semibarreras"]
        return item("Llegas a un paso a nivel. %s ¿Qué haces?" % st, a, w, "Luces rojas intermitentes o barreras bajando: hay que detenerse, el tren se acerca.")
    if k == 1:
        a = "No entro hasta que pueda dejar libres las vías"
        w = ["Me detengo sobre las vías a esperar", "Entro para no perder mi sitio", "Toco el claxon para que avance la fila"]
        return item("Ante un paso a nivel, el tráfico está parado al otro lado. ¿Qué haces?", a, w,
                    "Solo se entra en un paso a nivel si se puede cruzar sin detenerse sobre las vías.")
    a = "Hago bajar a los pasajeros, nos alejamos de las vías y doy la alarma"
    w = ["Me quedo en el coche para vigilarlo", "Empujo el coche yo solo quedándome en las vías", "Espero a la grúa sentado al volante"]
    return item("El coche se cala sobre un paso a nivel y no arranca. ¿Qué haces primero?", a, w,
                "Primero la vida: bajar y alejarse de las vías; después avisar llamando al 112.")


SLOPE = [("Subes por una pista estrecha de montaña con mucha pendiente y baja otro coche. No hay apartaderos cerca.", "Tengo preferencia, porque subo"),
         ("Bajas por una pista estrecha con mucha pendiente y sube otro coche. No hay apartaderos cerca.", "Le dejo pasar, porque él sube"),
         ("Subes por una pista estrecha con mucha pendiente; justo a tu lado hay un apartadero y baja otro coche.", "Me aparto al apartadero y le dejo pasar"),
         ("En un estrechamiento sin señales, el otro coche ya ha entrado cuando tú llegas.", "Espero a que salga, porque entró primero")]


def narrow(R, lv):
    s, a = R.choice(SLOPE)
    w = pick3(R, [x[1] for x in SLOPE if x[1] != a] + ["Pasa primero el vehículo más grande", "Toco el claxon y paso"], a)
    return item("%s ¿Qué haces?" % s, a, w,
                "En los tramos de gran pendiente tiene preferencia el que sube, salvo que tenga un apartadero más cerca. En un estrechamiento sin señales pasa primero el que entró antes.")


# ================================================================ velocidad y distancias
V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120]


def reac(v):
    return v / 10 * 3


def brk(v, wet=False):
    return (v / 10) ** 2 * (1.5 if wet else 1)


def calc(R, lv):
    v = R.choice(V if lv > 0.3 else V[:7])
    k = R.randrange(6)
    if k == 0:
        a = reac(v)
        r = opts_m(R, a, [brk(v), a * 2, a / 2, a + 6, a - 3, v / 2])
        if not r:
            return None
        return item("Según la regla práctica, ¿qué distancia recorres durante el tiempo de reacción (cerca de 1 segundo) a %d km/h?" % v, r[0], r[1],
                    "Se multiplica la cifra de las decenas por 3: %d × 3 = %s m." % (v // 10, num(a)))
    if k == 1:
        a = brk(v)
        r = opts_m(R, a, [reac(v), a / 2, a * 2, (v / 10) * 2, a + 10, v])
        if not r:
            return None
        return item("Según la regla práctica, ¿cuál es la distancia de frenado en calzada seca a %d km/h?" % v, r[0], r[1],
                    "Se eleva al cuadrado la cifra de las decenas: %d × %d = %s m." % (v // 10, v // 10, num(a)))
    if k == 2:
        a = brk(v, True)
        r = opts_m(R, a, [brk(v), reac(v), a * 2, a / 2, a + reac(v)])
        if not r:
            return None
        return item("Según la regla práctica, ¿cuál es la distancia de frenado en calzada mojada a %d km/h?" % v, r[0], r[1],
                    "Con la calzada mojada la distancia de frenado es aproximadamente 1,5 veces mayor: %d × %d × 1,5 = %s m." % (v // 10, v // 10, num(a)))
    if k == 3:
        a = reac(v) + brk(v)
        r = opts_m(R, a, [brk(v), reac(v) + brk(v, True), reac(v) * 2, a + 15, a - 10])
        if not r:
            return None
        return item("Según la regla práctica, ¿cuál es la distancia de detención en calzada seca a %d km/h?" % v, r[0], r[1],
                    "Distancia de reacción %s m + distancia de frenado %s m = %s m." % (num(reac(v)), num(brk(v)), num(a)))
    if k == 4:
        a = reac(v) + brk(v, True)
        r = opts_m(R, a, [reac(v) + brk(v), brk(v, True), reac(v), a + 12, a - 8])
        if not r:
            return None
        return item("Según la regla práctica, ¿cuál es la distancia de detención en calzada mojada a %d km/h?" % v, r[0], r[1],
                    "Reacción %s m + frenado en mojado %s m = %s m." % (num(reac(v)), num(brk(v, True)), num(a)))
    a = v / 10 * 6
    r = opts_m(R, a, [reac(v), v / 2, v, a + 12, a / 2])
    if not r:
        return None
    return item("Circulas a %d km/h. Con la regla de los 2 segundos, ¿qué distancia mínima debes dejar con el vehículo de delante?" % v, r[0], r[1],
                "En 2 segundos se recorren unas decenas × 6 metros: %d × 6 = %s m." % (v // 10, num(a)))


def compare(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    if v2 > 120:
        return None
    if R.random() < 0.5:
        a = "Se hace %d veces más larga" % (f * f)
        w = ["Se hace %d veces más larga" % x for x in (2, 3, 4, 6, 8, 9, 12) if x != f * f]
        R.shuffle(w)
        return item("Pasas de %d km/h a %d km/h. ¿Cómo cambia la distancia de frenado?" % (v1, v2), a, w[:3],
                    "La distancia de frenado crece con el cuadrado de la velocidad: velocidad × %d, frenado × %d (%s m en lugar de %s m)."
                    % (f, f * f, num(brk(v2)), num(brk(v1))))
    a = "Se hace %d veces más larga" % f
    w = ["Se hace %d veces más larga" % x for x in (2, 3, 4, 6, 9) if x != f]
    R.shuffle(w)
    return item("Pasas de %d km/h a %d km/h. ¿Cómo cambia la distancia recorrida durante el tiempo de reacción?" % (v1, v2), a, w[:3],
                "Crece igual que la velocidad: %s m en lugar de %s m." % (num(reac(v2)), num(reac(v1))))


def mps(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    a = v / 3.6
    t = R.choice([1, 2, 3, 4])
    if R.random() < 0.4:
        r = opts_m(R, a, [v / 3, v / 10, a * 2, a + 5, v / 2], "metros por segundo")
        if not r:
            return None
        return item("¿Cuántos metros recorres en un segundo a %d km/h?" % v, r[0], r[1], "km/h ÷ 3,6 = m/s: %d ÷ 3,6 = %s m/s." % (v, num(a)))
    d = a * t
    r = opts_m(R, d, [d / 2, d * 2, v / 10 * 3, d + 10, a])
    if not r:
        return None
    return item("Circulas a %d km/h y miras el móvil durante %d %s. ¿Qué distancia recorres sin mirar la carretera?"
                % (v, t, "segundo" if t == 1 else "segundos"), r[0], r[1], "%d ÷ 3,6 = %s m/s; × %d s = %s m." % (v, num(a), t, num(d)))


SIT = [("por una vía urbana con dos carriles por sentido", "50 km/h"), ("por una calle con un único carril por sentido", "30 km/h"),
       ("por una calle de plataforma única", "20 km/h"), ("por una carretera convencional", "90 km/h"), ("por una autovía", "120 km/h"),
       ("por una autopista con lluvia ligera", "120 km/h"), ("por una zona 30", "30 km/h"), ("por una calle residencial", "20 km/h")]


def speed_sit(R, lv):
    sit, a = R.choice(SIT)
    who = R.choice(["Tienes el permiso desde hace 6 meses.", "Tienes el permiso desde hace 12 años.", "Llevas la «L» de conductor novel."])
    w = pick3(R, ["20 km/h", "30 km/h", "50 km/h", "70 km/h", "80 km/h", "90 km/h", "100 km/h", "120 km/h"], a)
    return item("%s Conduces un turismo %s y no hay señales de velocidad. ¿Cuál es tu velocidad máxima?" % (who, sit), a, w,
                "Los conductores noveles tienen los mismos límites genéricos que los demás. Turismos: autopista y autovía 120, convencional 90; "
                "en poblado 50, 30 o 20 según la vía. Con lluvia el límite no cambia, pero hay que adaptar la velocidad. Aquí: %s." % a)


def gap(R, lv):
    v = R.choice([70, 80, 90, 100, 120])
    k = R.randrange(2)
    if k == 0:
        a = "Al menos 2 segundos"
        w = ["Al menos medio segundo", "Al menos 1 segundo", "Al menos 6 segundos"]
        return item("Circulas a %d km/h. Según la regla práctica, ¿qué tiempo mínimo debes dejar con el vehículo de delante?" % v, a, w,
                    "La distancia de seguridad debe permitir detenerse a tiempo: con la regla práctica, al menos 2 segundos; con lluvia, más.")
    d = R.choice([15, 20, 25, 30, 40, 50, 60])
    need = v / 10 * 6
    if abs(d - need) < 6:
        return None
    ok = d >= need
    a = "Sí, la distancia es suficiente" if ok else "No, la distancia es demasiado corta"
    w = [x for x in ["Sí, la distancia es suficiente", "No, la distancia es demasiado corta", "Sí, si es de día", "No, siempre hacen falta 200 m"] if x != a]
    return item("Circulas a %d km/h a %d m del coche de delante. ¿Respetas la regla de los 2 segundos?" % (v, d), a, w,
                "A %d km/h se recorren unos %s m en 2 segundos. %d m es %s." % (v, num(need), d, "suficiente" if ok else "demasiado poco"))


SP_QA = [
    ("¿Cuál es el límite genérico de un turismo en una carretera convencional?", "90 km/h", ["100 km/h", "80 km/h", "110 km/h"],
     "Desde 2019 el límite genérico en carreteras convencionales para turismos y motocicletas es 90 km/h."),
    ("¿Puedes superar en 20 km/h el límite para adelantar en una carretera convencional?", "No, nunca se puede superar el límite para adelantar",
     ["Sí, siempre", "Sí, si el adelantamiento es corto", "Sí, de noche"], "Desde 2019 ya no se permite superar el límite en 20 km/h para adelantar."),
    ("¿Qué incluye la distancia de detención?", "La distancia recorrida durante el tiempo de reacción más la distancia de frenado",
     ["Solo la distancia de frenado", "Solo la distancia de reacción", "La distancia hasta el próximo semáforo"], "Distancia de detención = distancia de reacción + distancia de frenado."),
    ("¿Cuánto dura aproximadamente el tiempo de reacción de un conductor atento?", "Cerca de 1 segundo", ["Cerca de 0,1 segundos", "Cerca de 5 segundos", "Cerca de 10 segundos"],
     "Se necesita cerca de 1 segundo para ver el peligro y pisar el freno. El cansancio, el alcohol o el móvil lo alargan."),
    ("Si vas al doble de velocidad, la distancia de frenado es…", "unas cuatro veces mayor", ["el doble", "la misma", "el triple"],
     "La distancia de frenado crece con el cuadrado de la velocidad."),
    ("¿Qué efecto tiene el alcohol en el tiempo de reacción?", "Lo alarga", ["Lo acorta", "No cambia nada", "Lo elimina"],
     "Con alcohol, cansancio o el móvil se reacciona más tarde y se recorre más distancia antes de frenar."),
    ("¿Qué haces con la velocidad antes de una curva cerrada?", "La reduzco antes de la curva", ["La reduzco en mitad de la curva", "Acelero en la curva",
     "La mantengo y freno fuerte en la curva"], "La velocidad se adapta antes de entrar en la curva, en la recta, para no frenar dentro de ella."),
    ("¿Qué es una «velocidad adecuada»?", "Una velocidad que permite detenerse dentro del espacio que se ve delante", ["Siempre la velocidad máxima permitida",
     "Siempre 50 km/h", "La velocidad de los demás vehículos"], "El límite es un máximo: la velocidad se adapta al tráfico, la visibilidad, el tiempo y la vía."),
    ("¿Qué pasa con la distancia de frenado con neumáticos gastados?", "Se hace más larga", ["Se hace más corta", "No cambia", "Desaparece"],
     "Con neumáticos gastados hay menos adherencia y la distancia de frenado aumenta, sobre todo en mojado."),
    ("¿Qué velocidad mínima hay que respetar en autopista y autovía?", "60 km/h", ["40 km/h", "80 km/h", "No hay mínimo"],
     "No se puede circular a menos de la mitad del límite genérico, salvo por causa justificada: en autopista y autovía, 60 km/h."),
]
SP_TF = [
    "la distancia de frenado crece con [el cuadrado de la velocidad|la mitad de la velocidad|la raíz de la velocidad|el tiempo de viaje]",
    "el tiempo de reacción de un conductor atento es de cerca de [1 segundo|0,1 segundos|5 segundos|10 segundos]",
    "con la regla práctica, la distancia mínima con el vehículo de delante es de al menos [2 segundos|medio segundo|5 segundos|10 segundos]",
    "en calzada mojada la distancia de frenado es [más larga|más corta|la misma|nula]",
    "en carretera convencional el límite genérico de un turismo es [90|100|80|110] km/h",
    "en autopista y autovía la velocidad mínima es [60|40|80|30] km/h",
    "para adelantar en carretera convencional se puede superar el límite en [0|20|10|30] km/h",
    "los conductores noveles tienen los límites genéricos [de todos los conductores|rebajados en 20 km/h|limitados a 80 km/h|limitados a 100 km/h en autopista]",
    "la regla práctica de la distancia de reacción es: cifra de las decenas [multiplicada por 3|al cuadrado|dividida entre 2|más 10]",
    "la regla práctica de la distancia de frenado en seco es: cifra de las decenas [al cuadrado|multiplicada por 3|más 10|dividida entre 2]",
    ("el cansancio alarga el tiempo de reacción", "el cansancio acorta el tiempo de reacción"),
    ("la distancia de detención es la suma de la distancia de reacción y la de frenado", "la distancia de detención es igual a la distancia de frenado"),
]


# ================================================================ adelantamiento y autopistas
AD_QA = [
    ("¿Por qué lado se adelanta como norma general?", "Por la izquierda", ["Por la derecha", "Por el lado más libre", "Por el arcén"],
     "Se adelanta por la izquierda; por la derecha solo en casos concretos."),
    ("¿Cuándo puedes adelantar por la derecha?", "Cuando el vehículo de delante indica que gira a la izquierda y se ha desplazado a ese lado",
     ["Cuando el carril derecho está libre", "Cuando el vehículo de delante va despacio", "Nunca"],
     "Se puede adelantar por la derecha a quien ha indicado que gira a la izquierda y se ha desplazado a la izquierda, y en vías urbanas con carriles marcados."),
    ("¿Qué separación lateral mínima dejas al adelantar a un ciclista?", "1,5 metros", ["50 centímetros", "1 metro", "3 metros"],
     "Al adelantar a ciclistas hay que dejar al menos 1,5 m. En vías con dos o más carriles por sentido hay que cambiar completamente de carril."),
    ("¿Puedes adelantar en un cambio de rasante sin visibilidad?", "No, salvo que haya dos carriles en tu sentido", ["Sí, tocando el claxon",
     "Sí, si vas rápido", "Sí, de día"], "Está prohibido adelantar en curvas y cambios de rasante de visibilidad reducida si hay que invadir el sentido contrario."),
    ("¿Puedes adelantar a un vehículo detenido ante un paso de peatones para dejar cruzar a un peatón?", "No", ["Sí, siempre", "Sí, tocando el claxon",
     "Sí, si tienes prisa"], "El vehículo puede ocultar a un peatón que cruza: está prohibido."),
    ("¿Cómo te incorporas a una autovía?", "Uso el carril de aceleración y cedo el paso a los que ya circulan por la autovía",
     ["Paro al final del carril de aceleración", "Entro directamente al carril izquierdo", "Toco el claxon y entro"],
     "El carril de aceleración sirve para alcanzar la velocidad del tráfico; se cede el paso a los que circulan por la autovía."),
    ("¿Cuándo puedes usar el arcén de una autopista?", "Solo en caso de emergencia o avería", ["Para adelantar a una fila", "Para hablar por teléfono",
     "Para descansar un rato"], "El arcén de autopista y autovía se usa solo en caso de emergencia o avería."),
    ("Tu coche se avería en la autovía. ¿Qué haces primero?", "Enciendo las luces de emergencia y me aparto al arcén",
     ["Salgo del coche sin chaleco", "Me quedo en el carril y espero", "Doy marcha atrás hasta la salida"],
     "Primero las luces de emergencia y apartarse lo más a la derecha posible; después la baliza V-16 y el chaleco."),
    ("Te has pasado la salida en la autopista. ¿Qué haces?", "Sigo hasta la siguiente salida", ["Doy marcha atrás por el arcén", "Cambio de sentido en la mediana",
     "Me detengo y espero"], "En autopista y autovía están prohibidas la marcha atrás y el cambio de sentido."),
    ("¿Cuándo vuelves a tu carril después de adelantar?", "Cuando puedo hacerlo sin obligar al adelantado a frenar, por ejemplo al verlo en el retrovisor interior",
     ["Justo al pasarlo un metro", "Cuando él toca el claxon", "Cuando llego a la siguiente curva"],
     "Se vuelve al carril derecho cuando se ha dejado espacio suficiente al vehículo adelantado."),
    ("¿Por qué carril se circula normalmente en una autopista?", "Por el carril derecho", ["Siempre por el izquierdo", "Por el arcén", "Por el que tenga menos tráfico"],
     "Se circula por el carril de la derecha; los demás se usan para adelantar o cuando el tráfico lo aconseje."),
    ("¿Puedes adelantar cuando el vehículo de detrás ya ha empezado a adelantarte?", "No", ["Sí, si eres más rápido", "Sí, tocando el claxon", "Sí, de noche"],
     "No se debe empezar un adelantamiento si el vehículo de detrás ya ha iniciado uno."),
]
AD_TF = [
    "como norma general se adelanta por la [izquierda|derecha|el arcén|la acera]",
    "al adelantar a un ciclista hay que dejar al menos [1,5 m|50 cm|1 m|30 cm] de separación lateral",
    "en una vía con dos o más carriles por sentido, para adelantar a un ciclista hay que [cambiar completamente de carril|tocar el claxon|reducir a 20 km/h|encender las luces largas]",
    "en autopista se circula normalmente por el carril [derecho|izquierdo|central|del arcén]",
    "en autopista y autovía la marcha atrás está [prohibida|permitida por el arcén|permitida de noche|permitida si te pasas la salida]",
    "en caso de avería en autovía, el chaleco reflectante se pone [antes de salir del vehículo|después de colocar la baliza|solo de noche|al llegar a casa]",
    "desde 2026 la avería en la vía se señaliza con [la baliza V-16 conectada|los triángulos|un pañuelo blanco|el claxon]",
    "la baliza V-16 se coloca [en el techo del vehículo|a 50 metros detrás|en el carril contrario|dentro del maletero]",
    "se puede adelantar por la derecha a un vehículo que [gira a la izquierda y se ha desplazado a ese lado|va despacio|toca el claxon|lleva las luces de emergencia]",
    "el arcén de la autopista está reservado a [las emergencias y las averías|los camiones|quienes tienen prisa|las motos]",
    ("no se adelanta cuando la visibilidad hacia delante es insuficiente", "se puede adelantar en un cambio de rasante si se toca el claxon"),
    ("en el carril de aceleración se cede el paso a los que circulan por la autovía", "en el carril de aceleración se tiene siempre prioridad"),
]

NO_OV = [("delante de ti la línea es continua y vas detrás de un camión", False, "La línea continua prohíbe adelantar (salvo a ciclistas)."),
         ("llegas a un cambio de rasante sin visibilidad", False, "Sin visibilidad hacia delante no se puede adelantar invadiendo el sentido contrario."),
         ("hay una señal «Adelantamiento prohibido» y delante va un camión", False, "La prohibición vale para los vehículos de motor, salvo los de dos ruedas."),
         ("hay una señal «Adelantamiento prohibido» y delante va un ciclomotor", True, "Esta señal permite adelantar a los vehículos de dos ruedas."),
         ("la línea es discontinua, la vía está libre en 600 m y delante va un tractor", True, "Línea discontinua y buena visibilidad: se puede adelantar."),
         ("un vehículo está detenido ante un paso de peatones", False, "Puede ocultar a un peatón que cruza: no se adelanta."),
         ("el vehículo de detrás ya ha puesto el intermitente para adelantarte", False, "No se adelanta cuando otro ya te está adelantando."),
         ("te acercas a un paso a nivel", False, "Está prohibido adelantar en los pasos a nivel y en sus proximidades."),
         ("entras en un túnel con un solo carril por sentido", False, "En túneles con un carril por sentido está prohibido adelantar."),
         ("la línea es continua y delante va un ciclista, con buena visibilidad y sin tráfico de frente", True,
          "Se puede cruzar la línea continua para adelantar a ciclistas si hay visibilidad y no hay peligro, dejando 1,5 m.")]


def no_over(R, lv):
    s, ok, why = R.choice(NO_OV)
    a = "Sí, si no hay peligro" if ok else "No, me quedo detrás"
    w = [x for x in ["Sí, si no hay peligro", "No, me quedo detrás", "Sí, si toco el claxon", "Sí, con las luces de emergencia"] if x != a]
    return item("Fuera de poblado, %s. ¿Puedes adelantar?" % s, a, w, why)


def ov_calc(R, lv):
    v1 = R.choice([70, 80, 90])
    v2 = v1 - R.choice([20, 30, 40])
    L = R.choice([40, 50, 60])
    dv = (v1 - v2) / 3.6
    t = L / dv
    if t > 12:
        return None
    if R.randrange(2) == 0:
        a = "Unos %d segundos" % round(t)
        w = ["Unos %d segundos" % x for x in sorted({max(1, round(t / 2)), round(t * 2), round(t) + 3, max(1, round(t) - 2), round(t) + 6}) if x != round(t)]
        R.shuffle(w)
        return item("Circulas a %d km/h y adelantas a un vehículo que va a %d km/h. Para rebasarlo debes ganarle %d m. ¿Cuánto dura aproximadamente el adelantamiento?"
                    % (v1, v2, L), a, w[:3], "Diferencia de velocidad: %d km/h ≈ %s m/s. %d ÷ %s ≈ %d segundos." % (v1 - v2, num(dv), L, num(dv), round(t)))
    d = round(v1 / 3.6 * round(t))
    r = opts_m(R, d, [round(d / 2), d * 2, L, d + 100, d - 60])
    if not r:
        return None
    return item("Tu adelantamiento dura unos %d segundos a %d km/h. ¿Qué distancia recorres durante el adelantamiento?" % (round(t), v1), r[0], r[1],
                "%d km/h ≈ %s m/s; × %d s ≈ %s m. Hace falta vía libre para más del doble de esta distancia, porque puede llegar un vehículo de frente."
                % (v1, num(v1 / 3.6), round(t), num(d)))


def lateral(R, lv):
    who = R.choice(["un ciclista", "un ciclista que sube un puerto", "un grupo de ciclistas en columna de a dos", "una bicicleta eléctrica"])
    road = R.choice(["por una carretera convencional", "por una vía urbana ancha", "por una carretera con buena visibilidad", "por una autovía con dos carriles por sentido"])
    if "autovía" in road:
        a = "Cambiar completamente al carril izquierdo"
        w = ["Dejar al menos 50 cm sin cambiar de carril", "Dejar al menos 1 m sin cambiar de carril", "Tocar el claxon y pasar pegado"]
        why = "En vías con dos o más carriles por sentido hay que cambiar completamente de carril para adelantar a un ciclista."
    else:
        a = "Al menos 1,5 m"
        w = ["Al menos 50 cm", "Al menos 1 m", "Ninguna, basta con tocar el claxon"]
        why = "Al adelantar a ciclistas hay que dejar al menos 1,5 m de separación lateral. Si no es posible, se espera detrás."
    return item("Adelantas a %s %s. ¿Qué separación debes dejar?" % (who, road), a, w, why)


SIDE = [("delante de ti un coche ha puesto el intermitente izquierdo y se ha desplazado al centro de la calzada para girar", True,
         "Se puede adelantar por la derecha a quien gira a la izquierda y se ha desplazado a ese lado."),
        ("en una avenida con carriles marcados, el carril derecho avanza más rápido que el izquierdo", True,
         "En vías urbanas con al menos dos carriles por sentido marcados se puede adelantar por la derecha con precaución."),
        ("en la autovía el carril izquierdo está ocupado por un coche lento y el derecho está libre", False,
         "Con tráfico fluido en autovía no se adelanta por la derecha: se espera a que quede libre el carril izquierdo."),
        ("en una carretera de doble sentido un camión va despacio y el arcén derecho es ancho", False, "No se adelanta nunca circulando por el arcén."),
        ("en la autopista hay retenciones y las filas avanzan a velocidades distintas", True,
         "Con tráfico denso en filas paralelas, que una fila avance más rápido no se considera adelantamiento."),
        ("en una carretera de doble sentido el coche de delante va a 60 km/h y no gira", False, "Se adelanta por la izquierda, no por la derecha.")]


def ov_side(R, lv):
    s, ok, why = R.choice(SIDE)
    a = "Sí, aquí está permitido" if ok else "No, aquí no por la derecha"
    w = [x for x in ["Sí, aquí está permitido", "No, aquí no por la derecha", "Sí, si antes toco el claxon", "Sí, con las luces de emergencia"] if x != a]
    return item("%s. ¿Puedes adelantar por la derecha?" % (s[:1].upper() + s[1:]), a, w, why)


def ov_safe(R, lv):
    v1 = R.choice([70, 80, 90])
    t = R.choice([5, 6, 7, 8])
    v3 = R.choice([70, 80, 90])
    D = R.choice([200, 250, 300, 350, 400, 450, 500])
    need = (v1 + v3) / 3.6 * t
    if abs(D - need) < 25:
        return None
    ok = D > need
    a = "Sí, hay espacio suficiente" if ok else "No, el coche de frente llegará antes de terminar el adelantamiento"
    w = [x for x in ["Sí, hay espacio suficiente", "No, el coche de frente llegará antes de terminar el adelantamiento",
                     "Sí, si le hago ráfagas con las luces", "Sí, el coche de frente frenará"] if x != a]
    return item("Quieres adelantar a %d km/h. El adelantamiento durará unos %d segundos. De frente viene un coche a %d km/h, a %d m de ti. ¿Puedes empezar a adelantar?"
                % (v1, t, v3, D), a, w, "Los dos vehículos se acercan a %d + %d = %d km/h ≈ %s m/s. En %d s: unos %s m. %s"
                % (v1, v3, v1 + v3, num((v1 + v3) / 3.6), t, num(need), "Es menos de %d m." % D if ok else "Es más de %d m: demasiado arriesgado." % D))


STEPS = ["Encender las luces de emergencia", "Detenerse en el arcén, lo más a la derecha posible", "Colocar la baliza V-16 en el techo",
         "Ponerse el chaleco reflectante", "Salir con los pasajeros detrás de la barrera de seguridad", "Llamar a la asistencia o al 112"]


def panne_order(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x != a and x != STEPS[i]] + ["Abrir el capó para reparar"]
    R.shuffle(w)
    return item("Tienes una avería en la autovía. En el orden habitual, ¿qué acción va justo después de «%s»?" % STEPS[i], a, w[:3],
                "Orden habitual: %s. La baliza V-16 se coloca sin salir del coche, sacando el brazo por la ventanilla." % " → ".join(STEPS))


AUTO = [("te has pasado la salida", "Seguir hasta la siguiente salida"),
        ("pinchas una rueda", "Luces de emergencia, arcén, baliza V-16, chaleco y pasajeros detrás de la barrera"),
        ("estás cansado y bostezas a menudo", "Parar en la próxima área de servicio para descansar"),
        ("quieres incorporarte desde el carril de aceleración", "Poner el intermitente y ceder el paso a los vehículos de la autovía"),
        ("delante de ti se forma una retención", "Reducir la velocidad y encender las luces de emergencia para avisar a los de detrás"),
        ("has adelantado a un camión y el carril derecho está libre", "Volver al carril derecho")]


def autopista(R, lv):
    s, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Dar marcha atrás por el arcén", "Quedarse en el carril izquierdo"], a)
    return item("En la autovía %s. ¿Qué haces?" % s, a, w,
                "En autopista y autovía están prohibidos la marcha atrás y el cambio de sentido, el arcén es para emergencias y se circula por el carril derecho.")


# ================================================================ parada y estacionamiento
ST_QA = [
    ("¿Puedes estacionar delante de un vado señalizado?", "No, está prohibido", ["Sí, 10 minutos", "Sí, de noche", "Sí, si te quedas al volante"],
     "Delante de los vados está prohibido estacionar: impide la salida de vehículos."),
    ("¿Puedes estacionar en una plaza para personas con movilidad reducida sin la tarjeta?", "No, está prohibido", ["Sí, 5 minutos", "Sí, de noche",
     "Sí, si te quedas al volante"], "Esas plazas están reservadas a los vehículos con la tarjeta de estacionamiento para personas con movilidad reducida."),
    ("¿Qué debes hacer en una zona azul?", "Sacar el tique y respetar el tiempo pagado", ["Dejar las luces de emergencia encendidas", "Nada en especial",
     "Poner un papel con tu teléfono"], "La zona azul es estacionamiento con limitación horaria: se paga y se respeta el tiempo."),
    ("¿Qué haces antes de abrir la puerta del lado de la calzada?", "Miro por el retrovisor y me giro para ver ciclistas y motos", ["Abro de golpe",
     "Toco el claxon", "No tengo que hacer nada"], "Abrir la puerta con la mano más alejada (apertura holandesa) obliga a girarse y a ver a los ciclistas."),
    ("En una subida, ¿qué marcha dejas metida al estacionar?", "La primera", ["La marcha atrás", "Punto muerto", "La quinta"],
     "En subida se deja la primera y en bajada la marcha atrás, además del freno de mano."),
    ("En una bajada, ¿qué marcha dejas metida al estacionar?", "La marcha atrás", ["La primera", "Punto muerto", "La tercera"],
     "La marcha metida retiene el coche si falla el freno de mano."),
    ("¿En qué lado se estaciona en una vía de doble sentido?", "En el lado derecho, en el sentido de la marcha", ["En el izquierdo, frente a los coches",
     "En el centro de la calzada", "En la acera"], "En vías de doble sentido se estaciona a la derecha. En las de sentido único, en ambos lados si no hay prohibición."),
    ("¿Puedes parar sobre un paso de peatones para que baje un pasajero?", "No", ["Sí, un minuto", "Sí, con las luces de emergencia", "Sí, de noche"],
     "En los pasos de peatones están prohibidas la parada y el estacionamiento."),
    ("¿Qué haces al dejar el coche estacionado?", "Apago el motor, pongo el freno de mano y lo cierro con llave", ["Dejo el motor encendido",
     "Dejo la llave puesta", "Dejo las ventanillas abiertas"], "Un coche bien inmovilizado y cerrado evita accidentes y robos."),
    ("¿Puedes parar en doble fila?", "No, está prohibido", ["Sí, 15 minutos", "Sí, con las luces de emergencia", "Sí, si te quedas cerca del coche"],
     "Parar y estacionar en doble fila está prohibido porque obstaculiza la circulación."),
    ("¿Puedes estacionar en un carril bus o en un carril bici?", "No", ["Sí, poco rato", "Sí, de noche", "Sí, si no pasa nadie"],
     "En los carriles reservados para autobuses o bicicletas están prohibidas la parada y el estacionamiento."),
    ("¿Cuánto dura como máximo una parada?", "Menos de 2 minutos", ["Hasta 10 minutos", "Hasta 30 minutos", "Lo que haga falta"],
     "Si la inmovilización dura más de 2 minutos o el conductor se aleja, es estacionamiento."),
]
ST_TF = [
    "una parada dura menos de [2 minutos|10 minutos|30 minutos|1 hora]",
    "estacionar delante de un vado está [prohibido|permitido 10 minutos|permitido de noche|recomendado]",
    "en una zona azul hay que [sacar el tique y respetar el tiempo|poner las luces de emergencia|dejar el motor encendido|tocar el claxon al llegar]",
    "en una subida se estaciona con [la primera|la marcha atrás|punto muerto|la quinta] metida",
    "en una bajada se estaciona con [la marcha atrás|la primera|punto muerto|la tercera] metida",
    "en una vía de doble sentido se estaciona en el lado [derecho|izquierdo|central|de la acera]",
    "en una vía urbana de sentido único se puede estacionar también en el lado [izquierdo|del carril bus|del paso de peatones|del carril bici], si no hay prohibición",
    "antes de abrir la puerta del lado de la calzada se mira [por el retrovisor y hacia atrás|solo hacia delante|solo el salpicadero|solo el volante]",
    "en los pasos de peatones están prohibidas [la parada y el estacionamiento|solo el estacionamiento|solo la parada de noche|ninguna de las dos]",
    "parar en doble fila está [prohibido|permitido 15 minutos|permitido con las luces de emergencia|permitido los domingos]",
    ("al dejar el coche se apaga el motor y se pone el freno de mano", "al dejar el coche se deja el motor encendido"),
    ("la plaza para personas con movilidad reducida está reservada a los vehículos con la tarjeta", "la plaza para personas con movilidad reducida está libre 5 minutos"),
]

WHERE = [("en la acera", "No, está prohibido"), ("sobre un paso de peatones", "No, están prohibidas la parada y el estacionamiento"),
         ("en un carril bici", "No, está prohibido"), ("delante de un vado", "No, está prohibido"),
         ("en mitad de un cruce", "No, está prohibido"), ("en doble fila", "No, está prohibido"),
         ("en una plaza de zona azul, después de sacar el tique", "Sí, durante el tiempo pagado"),
         ("en una plaza con líneas blancas junto a la acera derecha", "Sí, si ninguna señal lo prohíbe")]


def park_where(R, lv):
    s, a = R.choice(WHERE)
    if a.startswith("No"):
        w = ["Sí, durante el tiempo pagado", "Sí, si ninguna señal lo prohíbe", "Sí, con las luces de emergencia encendidas"]
    else:
        w = pick3(R, ["No, está prohibido", "Sí, durante el tiempo pagado", "Sí, si ninguna señal lo prohíbe", "Sí, con las luces de emergencia encendidas"], a)
    return item("¿Puedes dejar el coche estacionado %s?" % s, a, w,
                "Está prohibido estacionar en aceras, carriles bici, vados, cruces y en doble fila; en los pasos de peatones tampoco se puede parar. "
                "Zona azul: con tique. Líneas blancas: libre. Aquí: %s." % a)


def ticket(R, lv):
    h = R.choice([8, 9, 10, 11, 13, 16, 17, 18])
    m = R.choice([0, 10, 15, 20, 30, 40, 45, 50])
    dur = R.choice([30, 45, 60, 90, 120])
    end = h * 60 + m + dur
    a = "A las %d:%02d" % (end // 60, end % 60)
    w = ["A las %d:%02d" % (x // 60, x % 60) for x in sorted({end - 30, end + 30, end + 60, end - 15}) if x != end]
    R.shuffle(w)
    dtxt = {30: "30 minutos", 45: "45 minutos", 60: "1 hora", 90: "1 hora y media", 120: "2 horas"}[dur]
    return item("Estacionas en la zona azul a las %d:%02d y pagas %s. ¿Hasta qué hora puedes dejar el coche?" % (h, m, dtxt), a, w[:3],
                "%d:%02d + %s = %d:%02d." % (h, m, dtxt, end // 60, end % 60))


def slope(R, lv):
    up = R.random() < 0.5
    a = "La primera" if up else "La marcha atrás"
    w = [x for x in ["La primera", "La marcha atrás", "Punto muerto", "La quinta"] if x != a]
    return item("Estacionas en una calle en %s. ¿Qué marcha dejas metida, además de poner el freno de mano?" % ("subida (el morro del coche hacia arriba)" if up else
                                                                                                      "bajada (el morro del coche hacia abajo)"), a, w,
                "En subida la primera, en bajada la marcha atrás. Así el motor retiene el coche si falla el freno de mano.")


def time_gain(R, lv):
    d = R.choice([20, 30, 40, 50, 60, 100])
    v1, v2 = R.choice([(100, 120), (80, 90), (70, 90), (110, 120), (90, 110)])
    t1, t2 = d / v1 * 60, d / v2 * 60
    g = t1 - t2
    if round(g) < 1:
        return None
    a = "Unos %d %s" % (round(g), "minuto" if round(g) == 1 else "minutos")
    opts = sorted({round(g) * 3, round(g) + 5, round(g) * 10, round(g) + 2})
    w = ["Unos %d minutos" % x for x in opts if x != round(g) and x > 1]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Tienes que recorrer %d km. ¿Cuánto tiempo ganas yendo a %d km/h en lugar de a %d km/h, sin paradas?" % (d, v2, v1), a, w[:3],
                "A %d km/h: %d ÷ %d × 60 ≈ %s min. A %d km/h: ≈ %s min. Ganas ≈ %s min, con una distancia de detención mucho mayor y más riesgo."
                % (v1, d, v1, num(t1), v2, num(t2), num(g)))


AS = [("dejas bajar a un pasajero con el motor en marcha, sin soltar el volante", "Es una parada"),
      ("metes la compra en el maletero sin alejarte del coche, en un minuto", "Es una parada"),
      ("dejas el coche delante de la panadería mientras compras el pan", "Es un estacionamiento"),
      ("te quedas al volante mientras tu amigo sube con las maletas", "Es una parada"),
      ("dejas el coche para ir al cine", "Es un estacionamiento"),
      ("dejas el coche delante de casa toda la noche", "Es un estacionamiento"),
      ("esperas 5 minutos dentro del coche a que salga tu hijo del colegio", "Es un estacionamiento")]


def para_est(R, lv):
    s, a = R.choice(AS)
    w = [x for x in ["Es una parada", "Es un estacionamiento", "No es ni parada ni estacionamiento", "Es una parada solo de noche"] if x != a]
    return item("Detienes tu coche: %s. ¿Es una parada o un estacionamiento?" % s, a, w,
                "Parada: inmovilización de menos de 2 minutos sin que el conductor abandone el vehículo. Si dura más o el conductor se aleja, es estacionamiento.")


UNITS = [
    U("prioridad-e-intersecciones", 1, "Prioridad: cruces, glorietas, vehículos prioritarios y pasos a nivel", "Prioridad e intersecciones",
      "Test DGT permiso B: prioridad de la derecha, giros, glorietas, incorporaciones a autovía, pendientes y estrechamientos, vehículos prioritarios y pasos a nivel. 1000 preguntas.",
      "Sin señales: prioridad a la derecha", "Quién pasa primero en cruces y glorietas, giros a la izquierda, peatones al girar, pendientes, ambulancias y pasos a nivel.",
      "Normas de prioridad de paso en intersecciones, glorietas, estrechamientos y pasos a nivel",
      ["Sin señales tiene prioridad quien llega <b>por la derecha</b>. Excepciones: la vía pavimentada sobre la de tierra, los vehículos sobre raíles y los que ya circulan por la glorieta.",
       "Al girar a la izquierda se deja pasar a los que vienen <b>de frente</b>; al girar, se cede el paso a los <b>peatones</b> que cruzan.",
       "Los vehículos prioritarios con <b>luces azules y sirena</b> tienen preferencia. La luz amarilla no da prioridad."],
      [("Sigues recto en un cruce sin señales. Llega un coche por la izquierda. ¿Quién pasa?", ["Sin señales: prioridad a la derecha", "El coche llega por la izquierda"],
        "Paso yo, con precaución")],
      ["Entrar en la glorieta antes que los que ya circulan por ella.", "Girar sin mirar el ángulo muerto.", "Entrar en un paso a nivel sin poder salir de él."],
      [("¿El vehículo de la izquierda debe dejarme pasar siempre?", "Solo si ninguna señal te obliga a ceder el paso. Con un STOP o un «Ceda el paso» lo cedes tú."),
       ("¿Qué pasa si dos vehículos llegan a la vez a una glorieta?", "Los que ya circulan por la glorieta tienen prioridad; los que entran ceden el paso.")],
      dict(qa=PR_QA, tf=PR_TF, topic="la prioridad de paso"),
      [(34, ctx(crossing, GEN)), (12, ctx(emergency, GEN)), (12, ctx(rail, GEN)), (8, ctx(narrow, GEN))]),
    U("velocidad-y-distancias", 2, "Velocidad y distancias: límites, distancia de detención y de seguridad", "Velocidad y distancias",
      "Test DGT permiso B: límites genéricos, velocidad mínima, tiempo de reacción, distancia de frenado y de detención, regla de los 2 segundos y velocidad adecuada. 1000 preguntas.",
      "Reacción más frenado: distancia de detención", "Límites genéricos, velocidad adecuada, distancias de reacción, frenado y detención en seco y en mojado, y distancia de seguridad.",
      "Velocidad máxima y mínima, velocidad adecuada, distancia de detención y distancia de seguridad",
      ["Regla práctica: <b>distancia de reacción</b> = cifra de las decenas × 3; <b>distancia de frenado</b> en seco = cifra de las decenas al cuadrado; en mojado, unas 1,5 veces más.",
       "<b>Distancia de detención</b> = reacción + frenado. Si duplicas la velocidad, la distancia de frenado se multiplica por 4.",
       "Distancia de seguridad: al menos <b>2 segundos</b> (decenas × 6 en metros). Desde 2019 no se puede superar el límite para adelantar."],
      [("¿Cuál es la distancia de detención en seco a 80 km/h?", ["Reacción: 8 × 3 = 24 m", "Frenado: 8 × 8 = 64 m", "24 + 64 = 88 m"], "Unos 88 m")],
      ["Pensar que a doble velocidad se frena en el doble de metros.", "Dejar menos de 2 segundos con el vehículo de delante.", "Mantener el límite máximo con lluvia o niebla."],
      [("¿Son exactas las reglas prácticas?", "No, dan un orden de magnitud. La distancia real depende de neumáticos, frenos, pavimento y estado del conductor."),
       ("¿Los conductores noveles tienen límites más bajos?", "No. Llevan la «L» el primer año y tienen una tasa de alcohol más baja, pero los mismos límites genéricos.")],
      dict(qa=SP_QA, tf=SP_TF, topic="la velocidad y las distancias"),
      [(26, ctx(calc, GEN)), (10, ctx(compare, GEN)), (10, ctx(mps, GEN)), (14, ctx(speed_sit, WX)), (10, ctx(gap, GEN))]),
    U("adelantamiento-autopistas-y-autovias", 3, "Adelantamiento, autopistas y autovías: normas, prohibiciones y averías", "Adelantamiento y autovías",
      "Test DGT permiso B: adelantamiento por la izquierda y por la derecha, 1,5 m a los ciclistas, prohibiciones, incorporación a autovía, arcén, averías y baliza V-16. 1000 preguntas.",
      "Adelanta por la izquierda y deja 1,5 m al ciclista", "Cuándo y por dónde adelantar, prohibiciones, ciclistas, cálculo de tiempos, carril de aceleración, arcén, averías y baliza V-16.",
      "Adelantamiento, circulación por autopistas y autovías y actuación en caso de avería",
      ["Se adelanta <b>por la izquierda</b>. Por la derecha solo a quien gira a la izquierda y se ha desplazado, o en vías urbanas con carriles marcados.",
       "A los ciclistas se les adelanta dejando <b>al menos 1,5 m</b>; con dos o más carriles por sentido, cambiando completamente de carril.",
       "En autopista y autovía: carril derecho, mínimo <b>60 km/h</b>, sin marcha atrás ni cambio de sentido. En caso de avería, luces de emergencia, <b>baliza V-16</b> y chaleco."],
      [("Adelantas a 90 km/h a un camión que va a 60 km/h y debes ganarle 50 m. ¿Cuánto dura el adelantamiento?", ["Diferencia: 30 km/h ≈ 8,3 m/s", "50 ÷ 8,3 ≈ 6 segundos"],
        "Unos 6 segundos")],
      ["Empezar a adelantar sin ver bastante vía libre de frente.", "Adelantar a un ciclista dejando menos de 1,5 m.", "Bajar del coche en la autovía sin el chaleco puesto."],
      [("¿Se puede adelantar por la derecha en la autovía?", "No con tráfico fluido. Con tráfico denso en filas paralelas, que una fila vaya más rápida no es adelantar."),
       ("¿Siguen valiendo los triángulos?", "Desde el 1 de enero de 2026 la avería se señaliza con la baliza V-16 conectada, que se pone en el techo sin salir del coche.")],
      dict(qa=AD_QA, tf=AD_TF, topic="el adelantamiento y las autovías"),
      [(14, ctx(no_over, GEN)), (12, ctx(ov_calc, GEN)), (8, ctx(lateral, GEN)), (10, ctx(ov_side, GEN)), (12, ctx(ov_safe, GEN)), (8, panne_order), (10, autopista)]),
    U("parada-y-estacionamiento", 4, "Parada y estacionamiento: prohibiciones, zona azul y pendientes", "Parada y estacionamiento",
      "Test DGT permiso B: parada y estacionamiento, lugares prohibidos, vados, doble fila, zona azul, estacionamiento en pendiente y apertura de puertas. 1000 preguntas.",
      "Parada: menos de 2 minutos y sin dejar el coche", "Diferencia entre parada y estacionamiento, lugares prohibidos, zona azul, plazas reservadas, pendientes y apertura segura de puertas.",
      "Parada y estacionamiento: definiciones, lugares prohibidos y forma de estacionar",
      ["<b>Parada</b>: menos de 2 minutos sin que el conductor deje el vehículo. Si no, es <b>estacionamiento</b>.",
       "Prohibido estacionar en aceras, carriles bici y bus, vados, cruces y <b>doble fila</b>; en los pasos de peatones tampoco se puede parar.",
       "En pendiente: <b>primera</b> en subida, <b>marcha atrás</b> en bajada, y siempre el freno de mano."],
      [("Estacionas en la zona azul a las 9:40 y pagas 1 hora y media. ¿Hasta qué hora puedes dejar el coche?", ["9:40 + 1 h 30 min"], "A las 11:10")],
      ["Pensar que con las luces de emergencia se puede parar en doble fila.", "Estacionar en una plaza reservada «solo un momento».", "Abrir la puerta sin mirar si viene un ciclista."],
      [("¿Qué arriesgo si estaciono en una plaza reservada sin tarjeta?", "Una multa y la retirada del vehículo por la grúa."),
       ("¿Se puede estacionar en el lado izquierdo?", "En vías urbanas de sentido único, sí, si no hay prohibición. En las de doble sentido, solo en el lado derecho.")],
      dict(qa=ST_QA, tf=ST_TF, topic="la parada y el estacionamiento"),
      [(16, ctx(park_where, GEN)), (14, ctx(ticket, GEN)), (8, ctx(slope, GEN)), (12, ctx(para_est, GEN)), (10, ctx(time_gain, GEN))]),
]
