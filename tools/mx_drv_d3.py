# -*- coding: utf-8 -*-
"""Examen de manejo (México), parte 3: licencia y documentos, alcohol y distracciones, cinturón, niños y usuarios vulnerables, emergencias, clima y mantenimiento (drv.py mx manejo-seguro)."""
import drv
import mx_drv_q as Q
from sci_common import item
from us_dmv import cap
from mx_drv_d1 import ctx, pick3, dec, GEN, WX
from mx_drv_d2 import wl


def U(*a, **k):
    return drv.U("mx", *a, **k)


WHO = ["Una conductora", "Un conductor", "Un repartidor en moto", "Una estudiante", "Un taxista", "Un chofer de camión de pasajeros", "Una vendedora",
       "Un motociclista", "Un joven con licencia nueva", "Una maestra"]

# ================================================================ licencia y documentos
L_QA = [
    ("¿Qué documentos debes llevar al manejar?", "La licencia de manejo, la tarjeta de circulación y la póliza de seguro",
     ["Solo el INE", "Solo la factura del auto", "El acta de nacimiento"], "Son los documentos que te pide un agente de tránsito."),
    ("¿Quién expide la licencia de manejo para un auto particular?", "El gobierno del estado (o de la Ciudad de México) donde vives",
     ["La Secretaría de Educación Pública", "La aseguradora", "La agencia de autos"], "Cada entidad tiene sus requisitos, costos y vigencias."),
    ("¿Para qué sirve la tarjeta de circulación?", "Para acreditar que el vehículo está registrado y sus placas", ["Para manejar sin licencia",
     "Para no pagar casetas", "Para estacionarse donde sea"], "Debe ir siempre en el vehículo."),
    ("¿Cuándo es obligatorio el seguro de responsabilidad civil para circular por carreteras federales?", "Siempre que circules por ellas",
     ["Solo de noche", "Solo si el auto es nuevo", "Nunca"], "La ley federal obliga a tener al menos un seguro que cubra daños a terceros en caminos federales."),
    ("¿Dónde deben ir las placas del auto?", "Adelante y atrás, limpias y visibles", ["Solo atrás", "En el tablero", "Dentro de la guantera"],
     "Las placas no se tapan ni se ocultan."),
    ("¿Qué pide la ley general antes de obtener una licencia por primera vez?", "Acreditar los conocimientos y habilidades para manejar, con un examen",
     ["Solo pagar el trámite", "Solo tener 15 años", "Solo tener un auto"], "La Ley General de Movilidad y Seguridad Vial pide evaluar al aspirante antes de darle la licencia."),
    ("Un menor de edad tiene un permiso de manejo en muchos estados. ¿Qué suele pedirse?", "La firma responsiva de su madre, padre o tutor",
     ["Nada, basta con querer manejar", "Un auto nuevo", "Tener 15 años cumplidos solamente"], "Los permisos para menores (por ejemplo desde los 16 años) dependen de cada estado."),
    ("¿Qué es la verificación vehicular?", "Una revisión de las emisiones contaminantes del auto en algunos estados", ["Un examen de manejo",
     "El pago de la tenencia", "Una revisión de la licencia"], "En la Ciudad de México y otros estados es obligatoria cada semestre o cada año."),
    ("Un agente de tránsito te detiene. ¿Qué haces?", "Me orillo, apago el motor, mantengo las manos visibles y muestro mis documentos",
     ["Sigo manejando hasta mi casa", "Me bajo del auto corriendo", "Le ofrezco dinero para que me deje ir"],
     "Coopera con calma. Ofrecer dinero a un agente es un delito (cohecho)."),
]
L_TF = [
    "al manejar hay que llevar la licencia, la tarjeta de circulación y [la póliza de seguro|el acta de nacimiento|la factura del auto|el pasaporte]",
    "la licencia para un auto particular la expide [el gobierno del estado|la aseguradora|la agencia de autos|la escuela]",
    "las placas van [adelante y atrás|solo atrás|solo adelante|dentro del auto]",
    "en carreteras federales es obligatorio el seguro de [responsabilidad civil|vida|gastos médicos del conductor|robo total]",
    "ofrecer dinero a un agente de tránsito es [un delito|una costumbre permitida|una multa pagada|un trámite]",
    "la verificación vehicular revisa [las emisiones contaminantes|la licencia|el examen teórico|la tenencia]",
    ("los requisitos y la vigencia de la licencia cambian según el estado", "la licencia es igual y cuesta lo mismo en todo el país"),
    ("al detenerte un agente, conviene mantener las manos visibles", "al detenerte un agente, lo mejor es bajarse del auto corriendo"),
]

DOCS = [("Te detiene un agente en la Ciudad de México y no traes la tarjeta de circulación", "Te pueden multar"),
        ("Le prestas tu auto a un amigo que no tiene licencia", "No prestarlo: sin licencia no puede manejar"),
        ("Tu póliza de seguro vence la próxima semana", "Renovarla antes de que venza"),
        ("Te cambiaste de domicilio a otro estado", "Hacer el cambio de placas o de registro según las reglas del nuevo estado"),
        ("Vas por una carretera federal sin seguro y chocas con otro auto", "Tienes que pagar tú todos los daños, además de la multa"),
        ("Tu licencia venció hace tres meses", "Debes renovarla antes de volver a manejar"),
        ("Compraste un auto usado", "Haces el cambio de propietario y llevas la nueva tarjeta de circulación"),
        ("Se te perdió la placa de atrás", "Reportarla y tramitar la reposición antes de circular")]


def docs(R, lv):
    sit, a = R.choice(DOCS)
    w = pick3(R, [x[1] for x in DOCS] + ["No pasa nada si llevas el INE", "Puedes manejar con una foto de la licencia en el celular"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Licencia vigente, tarjeta de circulación, placas y seguro: sin ellos te arriesgas a multas y a pagar daños.")


CHECK = [("tarjeta de circulación", True), ("licencia de manejo vigente", True), ("póliza de seguro", True), ("acta de nacimiento", False),
         ("factura original del auto", False), ("comprobante de domicilio", False), ("pasaporte", False), ("boleta de calificaciones", False)]


PURP = [("Licencia de manejo", "acredita que puedes manejar ese tipo de vehículo"), ("Tarjeta de circulación", "acredita que el vehículo está registrado"),
        ("Póliza de seguro", "cubre los daños que causes a otras personas"), ("Placas", "identifican al vehículo por fuera"),
        ("Constancia de verificación", "muestra que el auto pasó la revisión de emisiones"), ("Engomado o calcomanía de placas", "acompaña a las placas y debe ir visible")]


def purpose(R, lv):
    d, p = R.choice(PURP)
    if R.random() < 0.5:
        w = pick3(R, [x[0] for x in PURP], d)
        return item("¿Qué documento o elemento %s?" % p, d, w, "%s: %s." % (d, p))
    w = pick3(R, [cap(x[1]) for x in PURP], cap(p))
    return item("¿Para qué sirve: %s?" % d.lower(), cap(p), w, "%s: %s." % (d, p))


def docs_pick(R, lv):
    yes = [x[0] for x in CHECK if x[1]]
    no = [x[0] for x in CHECK if not x[1]]
    a = R.choice(yes)
    w = R.sample(no, 3)
    return item("¿Cuál de estos documentos te puede pedir un agente de tránsito al manejar?", cap(a), [cap(x) for x in w],
                "Al manejar se llevan la licencia vigente, la tarjeta de circulación y la póliza de seguro.")


MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def expiry(R, lv):
    m = R.randrange(12)
    y = R.randrange(2019, 2027)
    n = R.choice([2, 3, 4, 5, 10])
    a = "Hasta %s de %d" % (MESES[m], y + n)
    w = wl(R, [y + n - 1, y + n + 1, y, y + 2 * n], y + n, lambda x: "Hasta %s de %d" % (MESES[m], x))
    if not w:
        return None
    who = R.choice(["Tu licencia", "La licencia de tu mamá", "La licencia de tu papá", "La licencia de tu hermana", "La licencia de tu tío", "El permiso de tu primo"])
    fem = who.startswith(("Tu licencia", "La licencia"))
    return item("%s se expidió en %s de %d con una vigencia de %d años. ¿Hasta cuándo es válid%s?" % (who, MESES[m], y, n, "a" if fem else "o"), a, w,
                "%d + %d = %d. La vigencia depende del estado y del tipo de licencia; renuévala antes de que venza." % (y, n, y + n))


STOP = [("El agente te pide la licencia", "Dársela y esperar con calma"), ("No estás de acuerdo con la multa", "Aceptar la boleta y después inconformarte por la vía legal"),
        ("El agente te pide que bajes la ventana", "Bajarla y mantener las manos visibles"), ("Es de noche y te detiene una patrulla", "Encender la luz interior del auto y no hacer movimientos bruscos"),
        ("El agente te insinúa que puedes «arreglarlo» con dinero", "No dar dinero y pedir la boleta de infracción"),
        ("El agente te hace una seña para orillarte", "Poner la direccional y orillarte donde sea seguro")]


def stop_scene(R, lv):
    sit, a = R.choice(STOP)
    w = pick3(R, [x[1] for x in STOP] + ["Arrancar y seguir tu camino", "Bajarte rápido del auto para discutir", "Ofrecer dinero para evitar la multa"], a)
    return item("Te detiene un agente de tránsito. %s. ¿Qué haces?" % sit, a, w,
                "Con un agente: calma, manos visibles y documentos. Si no estás de acuerdo, se reclama después; dar dinero es un delito.")


# ================================================================ alcohol, celular y cansancio
A_QA = [
    ("Según la Ley General de Movilidad y Seguridad Vial, ¿cuál es el límite de alcohol para conductores de autos particulares?",
     "0.25 mg por litro en aire espirado (0.05 g por decilitro en sangre)", ["0.8 mg por litro en aire espirado", "No hay límite",
     "1 g por decilitro en sangre"], "Con más de eso no se puede manejar. Lo más seguro es no tomar nada si vas a manejar."),
    ("¿Cuál es el límite de alcohol para choferes de transporte de pasajeros y de carga?", "Cero", ["0.25 mg por litro",
     "0.4 mg por litro", "El mismo que para cualquier auto"], "Quien transporta personas o carga no puede tener nada de alcohol."),
    ("¿Cuál es el límite de alcohol para motociclistas en la ley general?", "0.1 mg por litro en aire espirado", ["0.4 mg por litro",
     "0.8 mg por litro", "No hay límite"], "El límite para motociclistas es más bajo que para los autos."),
    ("¿Qué hace el alcohol al manejar?", "Hace más lentos los reflejos y da una falsa confianza", ["Mejora los reflejos",
     "Solo afecta de noche", "No afecta si comes algo"], "Con alcohol ves peor, reaccionas más tarde y calculas mal las distancias."),
    ("¿Qué baja el nivel de alcohol en la sangre?", "Solo el tiempo", ["Tomar café", "Bañarse con agua fría", "Comer algo dulce"],
     "El cuerpo necesita horas para eliminar el alcohol; el café no lo quita."),
    ("¿Se puede usar el celular al manejar?", "Solo con manos libres, sin tomarlo con la mano", ["Sí, si vas despacio",
     "Sí, en los semáforos en rojo para escribir mensajes", "Sí, para ver videos"], "Tomar el celular para hablar, escribir o mirar distrae y está prohibido."),
    ("¿Qué haces si tienes mucho sueño al manejar?", "Me detengo en un lugar seguro y descanso", ["Abro la ventana y sigo",
     "Subo el volumen del radio", "Manejo más rápido para llegar antes"], "Abrir la ventana o el radio no quita el sueño; solo descansar."),
    ("En un viaje largo por carretera, ¿cada cuánto conviene descansar?", "Cada dos horas, aproximadamente", ["Cada ocho horas",
     "Solo cuando se acabe la gasolina", "Nunca, para llegar más rápido"], "Paradas cortas cada dos horas ayudan a no manejar cansado."),
    ("¿Qué medicamentos pueden afectar al manejar?", "Algunos dan sueño; hay que leer la etiqueta o preguntar al médico",
     ["Ninguno", "Solo los que se compran sin receta", "Solo las vitaminas"], "Si un medicamento da sueño o mareo, no manejes."),
]
A_TF = [
    "el límite de alcohol para autos particulares es [0.25|0.8|1.0|2.0] mg por litro en aire espirado",
    "el límite de alcohol para choferes de transporte de pasajeros es [cero|0.25 mg por litro|0.4 mg por litro|el que quieran]",
    "el límite de alcohol para motociclistas es [0.1|0.8|0.5|1.0] mg por litro en aire espirado",
    "el nivel de alcohol en la sangre solo baja con [el tiempo|un café|agua fría|comida dulce]",
    "el celular al manejar solo se puede usar con [manos libres|una mano|el auto en movimiento lento|los ojos en la pantalla]",
    "si tienes mucho sueño, lo correcto es [detenerte y descansar|abrir la ventana|subir el radio|acelerar]",
    "en viajes largos conviene descansar cada [dos horas|ocho horas|diez horas|vez que te pare un agente]",
    ("el alcohol da una falsa sensación de confianza", "el alcohol mejora los reflejos si se toma poco"),
    ("escribir mensajes en un semáforo en rojo también es usar el celular al manejar", "en un semáforo en rojo se puede escribir mensajes sin problema"),
    ("algunos medicamentos dan sueño y afectan al manejar", "ningún medicamento afecta al manejo"),
]

DRIVE = [("auto particular", 0.25, ["Una conductora", "Un conductor", "Una estudiante", "Un joven con licencia nueva", "Una maestra", "Un vendedor"]),
         ("motocicleta", 0.10, ["Un motociclista", "Una motociclista", "Un repartidor en moto"]),
         ("camión de pasajeros", 0.0, ["Un chofer", "Una chofer"]), ("camión de carga", 0.0, ["Un trailero", "Un chofer de reparto"]),
         ("taxi", 0.0, ["Un taxista", "Una taxista"])]


def alcohol(R, lv):
    veh, lim, ws = R.choice(DRIVE)
    who = R.choice(ws)
    lv_ = R.choice([0.0, 0.05, 0.08, 0.12, 0.18, 0.22, 0.24, 0.28, 0.35, 0.45, 0.6])
    ok = lv_ <= lim if lim > 0 else lv_ == 0
    a = "Sí, está dentro del límite" if ok else "No, rebasa el límite"
    w = [x for x in ["Sí, está dentro del límite", "No, rebasa el límite", "Sí, si maneja despacio", "Sí, si toma un café antes"] if x != a]
    lims = "cero" if lim == 0 else "%.2f mg/L" % lim
    art = "una" if veh == "motocicleta" else "un"
    return item("%s maneja %s %s. El alcoholímetro marca %.2f mg por litro en aire espirado. ¿Puede seguir manejando según la ley general?" % (who, art, veh, lv_),
                a, w, "Para %s %s el límite es %s. Marcó %.2f mg/L: %s." % (art, veh, lims, lv_, "dentro del límite" if ok else "por encima del límite"))


def hours(R, lv):
    n = R.choice([1, 2, 3, 4])
    total = 0.0 + R.choice([0.15, 0.2, 0.25, 0.3])
    rate = 0.1
    left = max(0.0, total - rate * n)
    a = "%.2f mg/L" % left
    w = wl(R, [total, total + rate * n, max(0, total - rate), left + rate / 2, 0.25], left, lambda x: "%.2f mg/L" % x)
    if not w:
        return None
    return item("Imagina que tu cuerpo elimina unos 0.10 mg/L por hora y ahora marcas %.2f mg/L en aire espirado. ¿Cuánto marcarías en %d hora%s, sin tomar más?"
                % (total, n, "" if n == 1 else "s"), a, w,
                "%.2f − %d × 0.10 = %.2f mg/L (no baja de cero). Es un ejemplo: cada cuerpo es distinto, y el café no lo acelera." % (total, n, left))


DISTR = [("Te llega un mensaje mientras manejas", "Esperar a detenerme en un lugar seguro para leerlo"),
         ("Necesitas poner una dirección en el mapa del celular", "Hacerlo antes de arrancar o detenerte para hacerlo"),
         ("Tienes que contestar una llamada urgente y no tienes manos libres", "Orillarme en un lugar seguro y contestar"),
         ("Se te cae algo al piso del auto", "Dejarlo hasta que pueda detenerme"),
         ("Te sientes muy cansado después de cuatro horas manejando", "Detenerme a descansar")]


def distract(R, lv):
    sit, a = R.choice(DISTR)
    w = pick3(R, [x[1] for x in DISTR] + ["Hacerlo rápido con una mano", "Hacerlo en el siguiente semáforo en rojo", "Pedir al copiloto que maneje mientras tanto"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Unos segundos sin mirar el camino, a 60 km/h, son decenas de metros a ciegas.")


def blind(R, lv):
    v = R.choice([40, 50, 60, 80, 100])
    t = R.choice([2, 3, 4, 5])
    d = round(v / 3.6 * t)
    w = wl(R, [v * t, round(v / 10 * t), d // 2, d + 25, round(v / 3.6)], d, lambda x: "Unos %d m" % x)
    if not w:
        return None
    return item("Vas a %d km/h y miras el celular %d segundos. ¿Cuántos metros avanzas sin ver el camino?" % (v, t), "Unos %d m" % d, w,
                "%d km/h ≈ %s m/s; en %d s son unos %d m." % (v, dec(v / 3.6), t, d))


# ================================================================ cinturón, niños y vulnerables
C_QA = [
    ("¿Quiénes deben usar el cinturón de seguridad?", "El conductor y todos los pasajeros, adelante y atrás", ["Solo el conductor",
     "Solo los pasajeros de adelante", "Solo en carretera"], "El cinturón es obligatorio para todos los ocupantes."),
    ("¿Dónde deben viajar los menores de 12 años?", "En el asiento trasero, con un sistema de retención adecuado", ["En el asiento delantero",
     "En las piernas de un adulto", "En la cajuela de una camioneta"], "La ley general pide que los menores de 12 años viajen atrás con un sistema de retención infantil."),
    ("¿Es seguro llevar a un bebé en brazos en el auto?", "No, en un choque no lo puedes sostener", ["Sí, si vas despacio",
     "Sí, si va adelante", "Sí, en trayectos cortos"], "El bebé debe ir en su silla, bien sujeta, en el asiento trasero."),
    ("¿Qué deben usar el conductor y el pasajero de una motocicleta?", "Casco", ["Nada, si van despacio", "Solo el conductor",
     "Solo lentes de sol"], "El casco es obligatorio para quien maneja y para quien va de pasajero."),
    ("¿Cuánto espacio conviene dejar al rebasar a un ciclista?", "Al menos 1.5 m", ["20 cm", "Lo mínimo para no tocarlo",
     "No importa si tocas el claxon"], "En muchas ciudades, como la Ciudad de México, el reglamento pide al menos 1.5 m."),
    ("¿Por qué hay que tener cuidado con los motociclistas?", "Porque son pequeños y quedan fácilmente en el punto ciego", ["Porque siempre van despacio",
     "Porque tienen preferencia en todo", "No hace falta tener cuidado"], "Revisa los espejos y el punto ciego antes de cambiar de carril."),
    ("Una persona con bastón blanco cruza la calle. ¿Qué indica el bastón?", "Que es una persona con discapacidad visual", ["Que es un agente de tránsito",
     "Que cruza un grupo escolar", "Que es una persona mayor sin más"], "Detente y déjala cruzar sin tocar el claxon."),
    ("¿Por qué no se deja a un niño o a una mascota solos dentro de un auto cerrado?", "Porque el auto se calienta muy rápido y puede ser mortal",
     ["Porque se pueden aburrir", "Porque está prohibido solo de noche", "No pasa nada si dejas una ventana cerrada"],
     "Con el sol, el interior del auto se calienta en pocos minutos."),
]
C_TF = [
    "el cinturón de seguridad lo usan [todos los ocupantes|solo el conductor|solo los de adelante|solo en carretera]",
    "los menores de 12 años viajan en [el asiento trasero|el asiento delantero|las piernas de un adulto|la cajuela]",
    "al rebasar a un ciclista conviene dejar al menos [1.5 m|20 cm|50 cm|10 cm]",
    "en una motocicleta el casco lo usan [el conductor y el pasajero|solo el conductor|solo el pasajero|nadie en la ciudad]",
    "un bastón blanco indica una persona con [discapacidad visual|prisa|un perro|un paquete]",
    "los motociclistas quedan fácilmente en [el punto ciego|el centro del espejo|la cajuela|el cofre]",
    ("un bebé debe viajar en su silla bien sujeta", "un bebé va seguro en los brazos de un adulto"),
    ("un auto cerrado al sol se calienta en pocos minutos", "dejar a un niño en el auto cerrado es seguro si es poco tiempo"),
]

SEATS = [("un niño de 5 años", "En el asiento trasero, en su silla o asiento elevado"), ("un bebé de 8 meses", "En el asiento trasero, en su silla de bebé"),
         ("una niña de 10 años", "En el asiento trasero, con su sistema de retención y cinturón"), ("un adulto", "En cualquier asiento, con el cinturón puesto"),
         ("un adolescente de 15 años", "En cualquier asiento, con el cinturón puesto")]


def seats(R, lv):
    who, a = R.choice(SEATS)
    w = pick3(R, [x[1] for x in SEATS] + ["En el asiento delantero sin cinturón", "En las piernas de un adulto", "En la cajuela de la camioneta"], a)
    return item("Vas a llevar a %s en tu auto. ¿Cómo debe viajar?" % who, a, w,
                "Los menores de 12 años van atrás con un sistema de retención adecuado; todos usan cinturón.")


VULN = [("Rebasas a un ciclista en una calle", "Dejar al menos 1.5 m y bajar la velocidad"),
        ("Un motociclista va en tu punto ciego", "Esperar a verlo bien antes de cambiar de carril"),
        ("Una persona con bastón blanco cruza", "Detenerme y esperar sin tocar el claxon"),
        ("Niños juegan en la banqueta cerca de la calle", "Bajar la velocidad y estar listo para frenar"),
        ("Una persona en silla de ruedas sube por la rampa de la esquina", "Esperar a que termine de cruzar"),
        ("Un ciclista va a dar vuelta a la izquierda delante de ti", "Esperar detrás y dejarle espacio")]


def vuln(R, lv):
    sit, a = R.choice(VULN)
    w = pick3(R, [x[1] for x in VULN] + ["Tocar el claxon para que se aparte", "Pasar muy cerca para no invadir el otro carril", "Acelerar para pasar antes"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Los peatones, los ciclistas y los motociclistas son los más vulnerables: dales espacio y tiempo.")


REL = [("tu hijo", "o"), ("tu hija", "a"), ("tu sobrino", "o"), ("tu sobrina", "a"), ("el hijo de tu vecina", "o"), ("tu nieta", "a"), ("tu nieto", "o")]
DEST = ["a la escuela", "al doctor", "a casa de los abuelos", "al parque", "al cine", "a un partido de futbol", "de viaje por carretera"]


def front_seat(R, lv):
    who, g = R.choice(REL)
    age = R.randrange(1, 18)
    ok = age >= 12
    a = "Sí, con el cinturón puesto" if ok else "No, debe ir atrás con un sistema de retención"
    w = [x for x in ["Sí, con el cinturón puesto", "No, debe ir atrás con un sistema de retención", "Sí, si va en las piernas de un adulto",
                     "Sí, si el viaje es corto"] if x != a]
    return item("Llevas a %s de %d años %s. ¿Puede ir en el asiento delantero?" % (who, age, R.choice(DEST)), a, w,
                "La ley general pide que los menores de 12 años vayan atrás con un sistema de retención. Tiene %d años: %s." % (age, "puede ir adelante con cinturón" if ok else "va atrás"))


def bike_gap(R, lv):
    d = R.choice([0.3, 0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5])
    ok = d >= 1.5
    who = R.choice(["un ciclista", "una ciclista", "un repartidor en bicicleta", "un niño en bicicleta", "una persona en bicicleta de carga"])
    a = "Sí, deja al menos 1.5 m" if ok else "No, debes dejar al menos 1.5 m o esperar"
    w = [x for x in ["Sí, deja al menos 1.5 m", "No, debes dejar al menos 1.5 m o esperar", "Sí, si tocas el claxon antes", "Sí, si vas rápido"] if x != a]
    return item("Rebasas a %s dejando %.1f m de espacio lateral. ¿Es suficiente?" % (who, d), a, w,
                "En muchas ciudades se pide al menos 1.5 m al rebasar a un ciclista. Con %.1f m %s." % (d, "sí cumples" if ok else "no cumples"))


MOTO = [("El conductor de una moto lleva casco y su pasajero no", "No; los dos deben llevar casco"),
        ("Un motociclista lleva a un niño de 5 años parado delante de él", "No; es muy peligroso y no está permitido"),
        ("Una motociclista circula entre los autos a mucha velocidad", "No; debe circular por un carril y con precaución"),
        ("Un motociclista y su pasajero llevan casco abrochado", "Sí, es lo correcto"),
        ("Un repartidor lleva el casco colgado del brazo", "No; el casco debe ir puesto y abrochado")]


def moto(R, lv):
    sit, a = R.choice(MOTO)
    w = pick3(R, [x[1] for x in MOTO] + ["Sí, si van despacio", "Sí, en calles cortas"], a)
    return item("%s. ¿Es correcto?" % sit, a, w, "En moto, el casco puesto y abrochado es obligatorio para quien maneja y para quien va de pasajero.")


# ================================================================ emergencias, clima y mantenimiento
M_QA = [
    ("¿A qué número llamas en una emergencia en México?", "Al 911", ["Al 066", "Al 060", "Al 123"], "El 911 es el número único de emergencias."),
    ("Ves un accidente con personas heridas. ¿Qué haces primero?", "Me protejo, señalizo el lugar y llamo al 911", ["Muevo a los heridos de inmediato",
     "Les doy agua a todos", "Me voy sin avisar"], "No muevas a un herido salvo que corra un peligro mayor, como fuego."),
    ("En la reanimación cardiopulmonar (RCP) de un adulto, ¿cuántas compresiones por minuto se hacen?", "Entre 100 y 120", ["Entre 20 y 30",
     "Entre 200 y 250", "Entre 50 y 60"], "Se comprime fuerte y rápido en el centro del pecho, unos 5 cm."),
    ("Con lluvia fuerte, ¿qué luces usas?", "Las luces bajas", ["Las luces altas", "Solo las intermitentes", "Ninguna"],
     "Las luces bajas te hacen visible sin deslumbrar."),
    ("¿Por qué no se usan las luces altas con neblina?", "Porque la luz rebota en la neblina y deslumbra al conductor", ["Porque gastan gasolina",
     "Porque están prohibidas de día", "Porque se funden"], "Con neblina usa las luces bajas y baja mucho la velocidad."),
    ("De noche, viene un auto de frente. ¿Qué luces usas?", "Cambio a luces bajas para no deslumbrarlo", ["Dejo las altas encendidas",
     "Apago todas las luces", "Enciendo las intermitentes"], "Las luces altas solo se usan cuando no hay nadie delante ni de frente."),
    ("¿Qué es el acuaplaneo?", "Cuando las llantas pierden contacto con el pavimento por el agua", ["Un tipo de frenado de emergencia",
     "Una señal de carretera", "Lavar el auto con presión"], "Si pasa, suelta el acelerador suavemente y no frenes de golpe ni gires el volante."),
    ("¿Cuál es la profundidad mínima recomendada del dibujo de las llantas?", "1.6 mm", ["0.2 mm", "5 cm", "No importa"],
     "Con menos dibujo la llanta no saca el agua y patina."),
    ("¿Cuándo revisas la presión de las llantas?", "Con las llantas frías, al menos una vez al mes", ["Solo cuando se ponchan",
     "Después de manejar mucho rato", "Nunca, se revisa sola"], "La presión correcta viene en el manual o en una etiqueta del auto."),
]
M_TF = [
    "el número único de emergencias en México es el [911|066|060|123]",
    "en la RCP de un adulto se hacen entre [100 y 120|20 y 30|200 y 250|50 y 60] compresiones por minuto",
    "con neblina se usan las luces [bajas|altas|intermitentes solamente|apagadas]",
    "de noche, cuando viene un auto de frente, se usan las luces [bajas|altas|intermitentes|apagadas]",
    "la profundidad mínima recomendada del dibujo de las llantas es [1.6 mm|0.2 mm|5 cm|10 cm]",
    "en el acuaplaneo hay que [soltar el acelerador suavemente|frenar de golpe|girar el volante con fuerza|acelerar]",
    "la presión de las llantas se revisa con las llantas [frías|calientes|ponchadas|recién lavadas]",
    ("a un herido no se le mueve salvo que corra un peligro mayor", "a un herido siempre hay que moverlo de inmediato"),
    ("las luces altas deslumbran con neblina", "con neblina conviene usar las luces altas para ver más lejos"),
]

CPR = [30, 30, 30]


def cpr(R, lv):
    k = R.randrange(3)
    if k == 0:
        cyc = R.choice([2, 3, 4, 5])
        a = 30 * cyc
        w = wl(R, [15 * cyc, 32 * cyc, 2 * cyc, a + 30, 100], a, lambda x: "%d compresiones" % x)
        return item("En la RCP de un adulto se hacen 30 compresiones y 2 respiraciones por ciclo. ¿Cuántas compresiones hay en %d ciclos?" % cyc,
                    "%d compresiones" % a, w, "30 × %d = %d. Si no sabes dar respiraciones, haz solo compresiones continuas." % (cyc, a))
    if k == 1:
        m = R.choice([2, 3, 4])
        lo, hi = 100 * m, 120 * m
        a = "Entre %d y %d" % (lo, hi)
        w = ["Entre %d y %d" % (x, y) for x, y in [(50 * m, 60 * m), (200 * m, 240 * m), (30 * m, 40 * m), (100, 120)] if (x, y) != (lo, hi)][:3]
        return item("Haces RCP a un adulto durante %d minutos al ritmo correcto. ¿Cuántas compresiones haces en total, aproximadamente?" % m, a, w,
                    "100 a 120 por minuto × %d = %d a %d." % (m, lo, hi))
    a = "Unos 5 cm"
    return item("¿Qué tan profundo se comprime el pecho de un adulto en la RCP?", a, ["Unos 5 mm", "Unos 20 cm", "Lo menos posible"],
                "Fuerte y rápido: unos 5 cm, en el centro del pecho, dejando que regrese entre cada compresión.")


ACC = [("Chocas solo por daños materiales en una avenida", "Encender las intermitentes, avisar a la aseguradora y, si se puede, mover los autos para no estorbar"),
       ("Hay una persona herida y no respira", "Llamar al 911 y empezar la RCP si sabes hacerla"),
       ("Un auto se incendia después de un choque", "Alejar a las personas y llamar al 911"),
       ("Ves un accidente en la carretera y ya están los servicios de emergencia", "Seguir con precaución, sin detenerte a mirar"),
       ("Una persona herida está consciente y se queja del cuello", "No moverla y esperar a los paramédicos")]


def accident(R, lv):
    sit, a = R.choice(ACC)
    w = pick3(R, [x[1] for x in ACC] + ["Irte sin avisar a nadie", "Mover de inmediato a todos los heridos", "Darle agua y comida al herido"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Protege el lugar, llama al 911 y no muevas a un herido salvo que haya un peligro mayor.")


WEATHER = [("Empieza a llover fuerte de noche", "Luces bajas, menos velocidad y más distancia"),
           ("Entras a una zona con neblina espesa", "Luces bajas y velocidad muy baja"),
           ("El auto empieza a deslizarse sobre un charco", "Soltar el acelerador suavemente sin frenar de golpe"),
           ("Un auto viene de frente de noche con las luces altas", "Mirar hacia la orilla derecha del camino y bajar la velocidad"),
           ("Sopla viento muy fuerte de lado en un puente", "Bajar la velocidad y tomar firme el volante"),
           ("El camino está inundado y no ves el fondo", "No cruzar y buscar otro camino")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Encender las luces altas", "Acelerar para salir pronto", "Seguir pegado al auto de adelante"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Con mal clima: más despacio, más distancia, luces bajas y movimientos suaves.")


def tread(R, lv):
    d = R.choice([0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 2.5, 3.0, 4.0, 5.0])
    ok = d >= 1.6
    a = "Sí, todavía está por encima del mínimo" if ok else "No, hay que cambiar la llanta"
    w = [x for x in ["Sí, todavía está por encima del mínimo", "No, hay que cambiar la llanta", "Sí, si manejas despacio", "Solo cuando no llueve"] if x != a]
    return item("El dibujo de una llanta mide %.1f mm de profundidad. ¿Se puede seguir usando?" % d, a, w,
                "La profundidad mínima recomendada es de 1.6 mm. %.1f mm %s." % (d, "está bien" if ok else "es menos"))


MAINT = [("Se enciende el foco rojo de la presión de aceite", "Detenerte en un lugar seguro y apagar el motor"),
         ("La aguja de la temperatura del motor sube al máximo", "Detenerte, apagar el motor y esperar a que se enfríe"),
         ("Oyes un chillido metálico al frenar", "Revisar las balatas de los frenos pronto"),
         ("El volante vibra a cierta velocidad", "Revisar el balanceo y la alineación de las llantas"),
         ("Vas a salir a carretera", "Revisar llantas, refacción, luces, frenos y niveles antes de salir"),
         ("El pedal del freno se siente muy suave", "Llevar el auto al taller antes de seguir usándolo"),
         ("Una llanta se ve baja", "Revisar la presión con la llanta fría y ajustarla"),
         ("Las plumas limpiaparabrisas dejan rayas", "Cambiar las plumas"),
         ("No sirve una luz de freno", "Cambiar el foco cuanto antes")]


LIGHT = [("Es de noche en una carretera sin alumbrado y no viene nadie", "Luces altas"), ("Es de noche y alcanzas a otro auto", "Luces bajas"),
         ("Es de noche y viene un auto de frente", "Luces bajas"), ("Hay neblina espesa", "Luces bajas"), ("Llueve fuerte a mediodía", "Luces bajas"),
         ("Entras a un túnel", "Luces bajas"), ("Te detienes en el acotamiento por una falla", "Luces intermitentes"),
         ("Estás detenido en un embotellamiento en la autopista y viene tránsito rápido detrás", "Luces intermitentes")]


def lights(R, lv):
    sit, a = R.choice(LIGHT)
    w = [x for x in ["Luces altas", "Luces bajas", "Luces intermitentes", "Ninguna luz"] if x != a]
    return item("%s. ¿Qué luces usas?" % sit, a, w, "Altas solo sin nadie delante ni de frente; bajas con lluvia, neblina, túneles o tránsito cerca; intermitentes al estar detenido en el camino.")


def pressure(R, lv):
    rec = R.choice([30, 32, 33, 35])
    m = rec + R.choice([-8, -6, -4, -2, 0, 3, 5])
    if m == rec:
        a = "Está bien, no hay que ajustarla"
    elif m < rec:
        a = "Inflarla hasta %d psi" % rec
    else:
        a = "Sacarle aire hasta %d psi" % rec
    w = [x for x in ["Está bien, no hay que ajustarla", "Inflarla hasta %d psi" % rec, "Sacarle aire hasta %d psi" % rec, "Inflarla hasta %d psi" % (rec + 10)] if x != a]
    return item("La etiqueta de tu auto indica %d psi para las llantas. Con las llantas frías, una marca %d psi. ¿Qué haces?" % (rec, m), a, w[:3],
                "La presión correcta es la del fabricante (etiqueta o manual), medida en frío. Marca %d y debe ser %d." % (m, rec))


DRY = {40: 9, 50: 14, 60: 20, 70: 27, 80: 36, 90: 45, 100: 56}


def wet_stop(R, lv):
    v = R.choice(sorted(DRY))
    d = DRY[v]
    f = R.choice([1.5, 2])
    a = round(d * f)
    fs = "una vez y media mayor" if f == 1.5 else "el doble"
    w = wl(R, [d, d + 5, round(d * 3), round(d / 2), a + 10], a, lambda x: "Unos %d m" % x)
    if not w:
        return None
    return item("A %d km/h en pavimento seco tu auto frena en unos %d m. Con el pavimento mojado puede necesitar %s. ¿Cuánto sería?" % (v, d, fs), "Unos %d m" % a, w,
                "%d × %s = %d m. Por eso con lluvia se baja la velocidad y se deja más distancia." % (d, "1.5" if f == 1.5 else "2", a))


def maint(R, lv):
    sit, a = R.choice(MAINT)
    w = pick3(R, [x[1] for x in MAINT] + ["Seguir manejando hasta el próximo servicio", "No hacer nada si el auto todavía avanza"], a)
    return item("%s. ¿Qué haces?" % sit, a, w, "Un auto en buen estado es parte del manejo seguro: frenos, llantas, luces y aceite.")


UNITS = [
    U("licencia-documentos-y-agentes", 1, "Licencia, documentos y agentes: tarjeta, seguro y placas", "Licencia y documentos",
      "Examen de manejo: 1000 preguntas sobre la licencia de manejo, la tarjeta de circulación, el seguro, las placas, la verificación y qué hacer si te detiene un agente.",
      "Licencia vigente, tarjeta de circulación y seguro", "Qué documentos llevar, quién expide la licencia, el seguro en carreteras federales y cómo actuar si te detiene un agente.",
      "Licencia de manejo y documentos del vehículo (Ley General de Movilidad y Seguridad Vial y reglamentos estatales)",
      ["Al manejar lleva la <b>licencia vigente</b>, la <b>tarjeta de circulación</b> y la <b>póliza de seguro</b>. Las placas van adelante y atrás.",
       "La licencia la expide el <b>gobierno de tu estado</b>; los requisitos, costos y vigencias cambian de un estado a otro.",
       "Si te detiene un agente: oríllate, manos visibles y documentos a la mano. <b>Ofrecer dinero</b> es un delito."],
      [("Te detiene un agente y no traes la tarjeta de circulación. ¿Qué pasa?", ["La tarjeta debe ir siempre en el auto"], "Te pueden multar")],
      ["Manejar con la licencia vencida.", "Creer que el INE sustituye a la licencia.", "Circular por carretera federal sin seguro."],
      [("¿Desde qué edad se puede manejar?", "Depende del estado. Muchos dan permisos para menores desde los 16 años con la firma de un tutor, y licencia desde los 18."),
       ("¿Sirve una foto de mi licencia en el celular?", "En general no: debes traer la licencia física, salvo que tu estado tenga una licencia digital oficial.")],
      dict(qa=L_QA, tf=L_TF, topic="la licencia y los documentos", w_roman=3, w_count=2),
      [(20, ctx(docs, GEN)), (14, docs_pick), (14, expiry), (16, ctx(stop_scene, WX)), (16, ctx(purpose, GEN)), (12, ctx(Q.meaning(["kilometraje", "autopista", "destino"]), GEN))]),
    U("alcohol-celular-y-cansancio", 2, "Alcohol, celular y cansancio: límites, alcoholímetro y distracciones", "Alcohol, celular y cansancio",
      "Examen de manejo: 1000 preguntas sobre los límites de alcohol de la ley general, el alcoholímetro, el celular al volante, el cansancio y los medicamentos.",
      "Si tomas, no manejes; el celular, solo con manos libres", "Los límites de alcohol para autos, motos y transporte público, cuánto avanzas sin mirar el camino y qué hacer con sueño.",
      "Ley General de Movilidad y Seguridad Vial (límites de alcohol) y prevención de distracciones",
      ["La ley general fija <b>0.25 mg/L</b> en aire espirado para autos, <b>0.1 mg/L</b> para motocicletas y <b>cero</b> para transporte de pasajeros y de carga.",
       "El alcohol solo baja con el <b>tiempo</b>: el café o el agua fría no sirven.",
       "El <b>celular</b> solo con manos libres. Con <b>sueño</b>, detente a descansar; en viajes largos, una pausa cada dos horas."],
      [("Vas a 72 km/h y miras el celular 3 segundos. ¿Cuánto avanzas a ciegas?", ["72 ÷ 3.6 = 20 m/s", "20 × 3 = 60 m"], "Unos 60 m")],
      ["Creer que un café quita el alcohol.", "Escribir mensajes en el semáforo en rojo.", "Abrir la ventana para quitarse el sueño y seguir."],
      [("¿Qué pasa si me pasan por el alcoholímetro y rebaso el límite?", "Depende del estado. En la Ciudad de México, por ejemplo, rebasar 0.4 mg/L lleva a un arresto administrativo de 20 a 36 horas."),
       ("¿Cuánto puedo tomar y manejar?", "Lo más seguro es nada. El efecto depende del cuerpo, de la comida y del tiempo; no hay una cantidad segura.")],
      dict(qa=A_QA, tf=A_TF, topic="el alcohol y las distracciones"),
      [(20, ctx(alcohol, WX)), (12, ctx(hours, GEN)), (14, ctx(distract, GEN)), (14, ctx(blind, GEN))]),
    U("cinturon-ninos-y-usuarios-vulnerables", 3, "Cinturón, niños y usuarios vulnerables: sillas, ciclistas y motos", "Cinturón, niños y vulnerables",
      "Examen de manejo: 1000 preguntas sobre el cinturón de seguridad, los niños en el auto, el casco, los ciclistas, los motociclistas y los peatones con discapacidad.",
      "Todos con cinturón; los menores de 12, atrás", "Cómo deben viajar los niños, el casco en moto, cuánto espacio dejar a un ciclista y cómo cuidar a los más vulnerables.",
      "Ley General de Movilidad y Seguridad Vial (cinturón, sistemas de retención infantil y casco) y protección de usuarios vulnerables",
      ["El <b>cinturón</b> lo usan todos los ocupantes, adelante y atrás.",
       "Los <b>menores de 12 años</b> viajan en el asiento trasero con un <b>sistema de retención</b> adecuado. Nunca un bebé en brazos.",
       "Al rebasar a un <b>ciclista</b> deja al menos <b>1.5 m</b>. En moto, el <b>casco</b> es para el conductor y el pasajero."],
      [("¿Dónde va una niña de 8 años?", ["Es menor de 12 años", "Va atrás con su sistema de retención"], "En el asiento trasero")],
      ["Llevar a un bebé en brazos «porque es un trayecto corto».", "Pasar rozando a un ciclista.", "Dejar a un niño en el auto cerrado al sol."],
      [("¿El cinturón es obligatorio atrás?", "Sí. En un choque, quien va atrás sin cinturón sale disparado y puede lastimar a los de adelante."),
       ("¿Desde qué edad un niño puede ir adelante?", "La ley general pide que los menores de 12 años vayan atrás con un sistema de retención.")],
      dict(qa=C_QA, tf=C_TF, topic="el cinturón y los usuarios vulnerables"),
      [(18, ctx(seats, GEN)), (18, ctx(vuln, WX)), (18, front_seat), (16, ctx(bike_gap, WX)), (12, ctx(moto, GEN)), (10, ctx(Q.meaning(["zona-escolar", "peatones-p", "ciclistas-p", "prohibido-bicicletas", "prohibido-peatones"]), GEN))]),
    U("emergencias-clima-y-mantenimiento", 4, "Emergencias, clima y mantenimiento: 911, RCP, lluvia y llantas", "Emergencias, clima y mantenimiento",
      "Examen de manejo: 1000 preguntas sobre emergencias y accidentes (911, RCP), manejo con lluvia, neblina y de noche, acuaplaneo y mantenimiento de llantas, frenos y luces.",
      "911, luces bajas con mal clima y llantas en buen estado", "Qué hacer ante un accidente, cómo hacer la RCP, qué luces usar con lluvia o neblina y cuándo cambiar una llanta.",
      "Primeros auxilios, manejo en condiciones adversas y mantenimiento del vehículo",
      ["En una emergencia llama al <b>911</b>. No muevas a un herido salvo que corra un peligro mayor. RCP: <b>100 a 120</b> compresiones por minuto, unos <b>5 cm</b>.",
       "Con lluvia, neblina o de noche con otros autos cerca, usa <b>luces bajas</b>, baja la velocidad y deja más distancia.",
       "Revisa la presión con las llantas frías y cambia la llanta si el dibujo tiene menos de <b>1.6 mm</b>."],
      [("Haces 30 compresiones por ciclo. ¿Cuántas son en 4 ciclos?", ["30 × 4 = 120"], "120 compresiones")],
      ["Usar luces altas con neblina.", "Frenar de golpe en un charco.", "Mover a un herido que se queja del cuello."],
      [("¿Qué es el acuaplaneo y cómo se evita?", "La llanta flota sobre el agua y pierde agarre. Se evita bajando la velocidad con lluvia y con llantas en buen estado."),
       ("¿Qué hago si no sé dar respiraciones en la RCP?", "Llama al 911 y haz solo compresiones continuas en el centro del pecho hasta que llegue ayuda.")],
      dict(qa=M_QA, tf=M_TF, topic="las emergencias, el clima y el mantenimiento"),
      [(14, ctx(cpr, GEN)), (14, ctx(accident, WX)), (16, ctx(weather, GEN)), (12, ctx(tread, GEN)), (14, ctx(maint, GEN)), (14, ctx(lights, GEN)), (14, ctx(pressure, GEN)), (14, ctx(wet_stop, GEN))]),
]
