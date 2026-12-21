# -*- coding: utf-8 -*-
"""Examen de manejo (la Argentina), parte 3: licencia y documentos, alcohol y distracciones, cinturón, niños y usuarios vulnerables, emergencias, clima y mantenimiento (drv.py ar manejo-seguro)."""
import drv
import ar_drv_q as Q
from sci_common import item
from us_dmv import cap
from ar_drv_d1 import ctx, pick3, dec, GEN, WX
from ar_drv_d2 import wl


def U(*a, **k):
    return drv.U("ar", *a, **k)


WHO = ["Una conductora", "Un conductor", "Un repartidor en moto", "Una estudiante", "Un taxista", "Un chofer de camión de pasajeros", "Una vendedora",
       "Un motociclista", "Un joven con licencia nueva", "Una maestra"]

# ================================================================ licencia y documentos
L_QA = [
    ("¿Qué documentos debés llevar al manejar un auto?", "La licencia de conducir, la cédula de identificación del vehículo y el comprobante del seguro obligatorio",
     ["Solo el DNI", "Solo el título del auto", "La partida de nacimiento"], "Son los documentos que exige la Ley 24.449 (art. 40) y que te puede pedir un agente de tránsito."),
    ("¿Quién otorga la Licencia Nacional de Conducir?", "El centro emisor de licencias de tu municipio, con validez en todo el país",
     ["El Ministerio de Educación", "La compañía de seguros", "La concesionaria donde compraste el auto"], "La emite el municipio habilitado y vale en todo el territorio nacional."),
    ("¿Para qué sirve la cédula de identificación del vehículo (cédula verde)?", "Para identificar el vehículo y acreditar su registro", ["Para manejar sin licencia",
     "Para no pagar peajes", "Para estacionar donde quieras"], "Debe ir siempre en el vehículo junto con los demás documentos."),
    ("¿Es obligatorio el seguro para circular?", "Sí, siempre debe estar vigente el seguro obligatorio de responsabilidad civil",
     ["Solo en las rutas", "Solo si el auto es nuevo", "No, es opcional"], "La Ley 24.449 (art. 68) obliga a todo vehículo a tener un seguro que cubra los daños a terceros."),
    ("¿Dónde deben ir las chapas patente?", "Adelante y atrás, limpias y legibles", ["Solo atrás", "En el tablero", "Dentro de la guantera"],
     "Las patentes no se tapan ni se modifican."),
    ("¿Cuál es la edad mínima para obtener la licencia de clase B (autos)?", "17 años", ["16 años", "18 años", "21 años"],
     "La Ley 24.449 (art. 11) fija 17 años para las clases A y B; los menores de 18 necesitan la autorización de sus padres o tutores."),
    ("¿Qué elementos de seguridad deben ir en el auto, además de los documentos?", "Un matafuego y balizas portátiles", ["Una rueda de bicicleta",
     "Un casco para cada pasajero", "Una radio encendida"], "La ley exige matafuego y balizas portátiles reglamentarias."),
    ("¿Qué es la VTV (o RTO)?", "La revisión técnica obligatoria que controla el estado del vehículo", ["Un examen de manejo",
     "El pago de la patente", "Una revisión de la licencia"], "Revisa frenos, luces, dirección, neumáticos y otros elementos de seguridad."),
    ("Un agente de tránsito te detiene. ¿Qué hacés?", "Me detengo en un lugar seguro, apago el motor, mantengo las manos visibles y muestro mis documentos",
     ["Sigo manejando hasta mi casa", "Me bajo del auto corriendo", "Le ofrezco dinero para que me deje ir"],
     "Cooperá con calma. Ofrecer dinero a un agente es un delito (cohecho)."),
    ("¿Cuántos puntos tiene la Licencia Nacional de Conducir en el sistema de puntos?", "20 puntos", ["10 puntos", "12 puntos", "100 puntos"],
     "Cada infracción grave descuenta puntos. Si llegás a cero, quedás inhabilitado para manejar."),
    ("¿Qué pasa la primera vez que te quedás sin puntos?", "Quedás inhabilitado para manejar durante 60 días", ["Te dan 20 puntos más",
     "Pagás una multa y seguís manejando", "Nada, si tenés seguro"], "La primera inhabilitación es de 60 días; si se repite, el plazo es mayor."),
]
L_TF = [
    "al manejar hay que llevar la licencia, la cédula de identificación del vehículo y [el comprobante del seguro|la partida de nacimiento|el título del auto|el pasaporte]",
    "la Licencia Nacional de Conducir la emite [el centro emisor del municipio|la compañía de seguros|la concesionaria|la escuela]",
    "las patentes del auto van [adelante y atrás|solo atrás|solo adelante|dentro del auto]",
    "el seguro obligatorio cubre [los daños a terceros|solo la vida del conductor|solo el robo|solo los vidrios]",
    "la edad mínima para la licencia de clase B es de [17|16|18|21] años",
    "la Licencia Nacional de Conducir comienza con [20|10|12|100] puntos",
    "la primera vez que se pierden todos los puntos, la inhabilitación es de [60|10|365|5] días",
    "ofrecer dinero a un agente de tránsito es [un delito|una costumbre permitida|una multa pagada|un trámite]",
    "además de los documentos, el auto debe llevar [un matafuego y balizas portátiles|un casco|una rueda de bicicleta|una radio]",
    ("la licencia nacional vale en todo el país", "la licencia solo vale en el municipio que la emitió"),
    ("al detenerte un agente, conviene mantener las manos visibles", "al detenerte un agente, lo mejor es bajarse del auto corriendo"),
]

DOCS = [("Te detiene un agente y no llevás la cédula de identificación del vehículo", "Te pueden labrar un acta de infracción"),
        ("Le prestás tu auto a un amigo que no tiene licencia", "No prestarlo: sin licencia no puede manejar"),
        ("El seguro de tu auto vence la próxima semana", "Renovarlo antes de que venza"),
        ("Vas por la ruta sin seguro y chocás con otro auto", "Tenés que pagar vos todos los daños, además de la multa"),
        ("Tu licencia venció hace tres meses", "Renovarla antes de volver a manejar"),
        ("Compraste un auto usado", "Hacer la transferencia en el Registro y obtener la cédula a tu nombre"),
        ("Se te perdió la patente de atrás", "Pedir la reposición en el Registro antes de circular"),
        ("El matafuego del auto está vencido", "Recargarlo o cambiarlo antes de salir")]


def docs(R, lv):
    sit, a = R.choice(DOCS)
    w = pick3(R, [x[1] for x in DOCS] + ["No pasa nada si llevás el DNI", "Podés manejar igual si vas despacio"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Licencia vigente, cédula del vehículo, patentes, seguro, matafuego y balizas: sin ellos te arriesgás a multas y a pagar daños.")


CHECK = [("cédula de identificación del vehículo", True), ("licencia de conducir vigente", True), ("comprobante del seguro obligatorio", True),
         ("partida de nacimiento", False), ("factura de compra del auto", False), ("boleta de la luz", False), ("pasaporte", False), ("boletín de calificaciones", False)]


PURP = [("Licencia de conducir", "acredita que podés manejar ese tipo de vehículo"), ("Cédula de identificación del vehículo", "identifica el vehículo registrado"),
        ("Póliza de seguro", "cubre los daños que causes a otras personas"), ("Patentes", "identifican al vehículo por fuera"),
        ("Oblea de la VTV", "muestra que el auto aprobó la revisión técnica"), ("Matafuego", "sirve para apagar un principio de incendio"),
        ("Balizas portátiles", "avisan a los demás que hay un vehículo detenido en el camino")]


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
                "Al manejar se llevan la licencia vigente, la cédula de identificación del vehículo y el comprobante del seguro obligatorio.")


MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def expiry(R, lv):
    m = R.randrange(12)
    y = R.randrange(2019, 2027)
    n = R.choice([1, 2, 3, 4, 5])
    a = "Hasta %s de %d" % (MESES[m], y + n)
    w = wl(R, [y + n - 1, y + n + 1, y, y + 2 * n], y + n, lambda x: "Hasta %s de %d" % (MESES[m], x))
    if not w:
        return None
    who = R.choice(["Tu licencia", "La licencia de tu mamá", "La licencia de tu papá", "La licencia de tu hermana", "La licencia de tu tío", "La licencia de tu prima"])
    return item("%s se otorgó en %s de %d con una vigencia de %d año%s. ¿Hasta cuándo es válida?" % (who, MESES[m], y, n, "" if n == 1 else "s"), a, w,
                "%d + %d = %d. La vigencia depende de la edad y del tipo de licencia; renovala antes de que venza." % (y, n, y + n))


def points(R, lv):
    k = R.randrange(2)
    if k == 0:
        left = R.choice([20, 18, 16, 15, 12, 10, 8])
        lost = R.choice([2, 3, 4, 5, 10])
        if lost > left:
            return None
        a = left - lost
        w = wl(R, [left + lost, lost, a + 1, a - 1 if a > 0 else 3, 20 - lost], a, lambda x: "%d puntos" % x)
        if not w:
            return None
        return item("Tu licencia tiene %d puntos y cometés una infracción que descuenta %d. ¿Cuántos puntos te quedan?" % (left, lost), "%d puntos" % a, w,
                    "%d − %d = %d. Si llegás a cero, quedás inhabilitado para manejar." % (left, lost, a))
    n = R.choice([1, 2])
    a = "60 días" if n == 1 else "Más de 60 días"
    w = [x for x in ["60 días", "Más de 60 días", "Nada, si pagás la multa", "Un fin de semana"] if x != a]
    return item("Es la %s vez que un conductor se queda sin puntos en su licencia. ¿Cuánto tiempo queda inhabilitado?" % ("primera" if n == 1 else "segunda"), a, w,
                "La primera vez son 60 días de inhabilitación; si se repite, el plazo aumenta.")


STOP = [("El agente te pide la licencia", "Dársela y esperar con calma"), ("No estás de acuerdo con la multa", "Firmar el acta y después presentar un descargo"),
        ("El agente te pide que bajes la ventanilla", "Bajarla y mantener las manos visibles"), ("Es de noche y te detiene un patrullero", "Encender la luz interior del auto y no hacer movimientos bruscos"),
        ("El agente te insinúa que podés «arreglarlo» con dinero", "No dar dinero y pedir el acta de infracción"),
        ("El agente te hace una seña para detenerte", "Poner la luz de giro y detenerte donde sea seguro")]


def stop_scene(R, lv):
    sit, a = R.choice(STOP)
    w = pick3(R, [x[1] for x in STOP] + ["Arrancar y seguir tu camino", "Bajarte rápido del auto para discutir", "Ofrecer dinero para evitar la multa"], a)
    return item("Te detiene un agente de tránsito. %s. ¿Qué hacés?" % sit, a, w,
                "Con un agente: calma, manos visibles y documentos. Si no estás de acuerdo, se presenta un descargo después; dar dinero es un delito.")


# ================================================================ alcohol, celular y cansancio
A_QA = [
    ("Según la Ley 27.714, ¿cuánto alcohol en sangre puede tener quien maneja?", "Nada: alcohol cero", ["0,5 g por litro",
     "0,2 g por litro", "1 g por litro"], "La Ley 27.714 fijó tolerancia cero de alcohol para todos los conductores."),
    ("¿El alcohol cero vale también para los conductores profesionales y los motociclistas?", "Sí, vale para todos los conductores",
     ["No, solo para los autos particulares", "No, los motociclistas pueden tener 0,5 g/L", "No, los profesionales tienen otro límite"],
     "Con la Ley 27.714, nadie puede manejar con alcohol en sangre."),
    ("¿Qué hace el alcohol al manejar?", "Hace más lentos los reflejos y da una falsa confianza", ["Mejora los reflejos",
     "Solo afecta de noche", "No afecta si comés algo"], "Con alcohol ves peor, reaccionás más tarde y calculás mal las distancias."),
    ("¿Qué baja el nivel de alcohol en la sangre?", "Solo el tiempo", ["Tomar un café", "Bañarse con agua fría", "Comer algo dulce"],
     "El cuerpo necesita horas para eliminar el alcohol; el café no lo quita."),
    ("¿Se puede manipular el celular mientras manejás?", "No; está prohibido usarlo con la mano mientras se conduce", ["Sí, si vas despacio",
     "Sí, en los semáforos en rojo para escribir mensajes", "Sí, para ver videos"], "Tomar el celular para hablar, escribir o mirar distrae y está prohibido."),
    ("¿Qué hacés si tenés mucho sueño al manejar?", "Me detengo en un lugar seguro y descanso", ["Abro la ventanilla y sigo",
     "Subo el volumen de la radio", "Manejo más rápido para llegar antes"], "Abrir la ventanilla o subir la radio no quita el sueño; solo descansar."),
    ("En un viaje largo por ruta, ¿cada cuánto conviene descansar?", "Cada dos horas, aproximadamente", ["Cada ocho horas",
     "Solo cuando se acabe la nafta", "Nunca, para llegar más rápido"], "Paradas cortas cada dos horas ayudan a no manejar cansado."),
    ("¿Qué medicamentos pueden afectar al manejar?", "Algunos dan sueño; hay que leer el prospecto o preguntar al médico",
     ["Ninguno", "Solo los que se compran sin receta", "Solo las vitaminas"], "Si un medicamento da sueño o mareo, no manejes."),
    ("¿Qué pasa si te negás a hacer el control de alcoholemia?", "Se considera como si hubieras dado positivo", ["Nada, es voluntario",
     "Te dejan seguir si mostrás la licencia", "Solo pagás un peaje"], "Negarse al control trae las mismas consecuencias que dar positivo."),
]
A_TF = [
    "la Ley 27.714 fijó para todos los conductores [alcohol cero|0,5 g/L|0,2 g/L|1 g/L]",
    "el alcohol cero vale [para todos los conductores|solo para los profesionales|solo de noche|solo en las rutas]",
    "el nivel de alcohol en la sangre solo baja con [el tiempo|un café|agua fría|comida dulce]",
    "mientras manejás, el celular [no se puede manipular|se puede usar con una mano|se usa en los semáforos|se puede mirar si vas despacio]",
    "si tenés mucho sueño, lo correcto es [detenerte y descansar|abrir la ventanilla|subir la radio|acelerar]",
    "en viajes largos conviene descansar cada [dos horas|ocho horas|diez horas|vez que te pare un agente]",
    "negarse al control de alcoholemia se considera [como un resultado positivo|una opción permitida|una falta leve sin multa|un derecho del conductor]",
    ("el alcohol da una falsa sensación de confianza", "el alcohol mejora los reflejos si se toma poco"),
    ("escribir mensajes en un semáforo en rojo también es usar el celular al manejar", "en un semáforo en rojo se pueden escribir mensajes sin problema"),
    ("algunos medicamentos dan sueño y afectan al manejo", "ningún medicamento afecta al manejo"),
]

DRIVE = [("un auto particular", ["Una conductora", "Un conductor", "Una estudiante", "Un joven con licencia nueva", "Una maestra", "Un vendedor"]),
         ("una moto", ["Un motociclista", "Una motociclista", "Un repartidor en moto"]),
         ("un colectivo", ["Un colectivero", "Una colectivera"]), ("un camión", ["Un camionero", "Un chofer de reparto"]),
         ("un taxi", ["Un taxista", "Una taxista"])]
DRINK = [("tomó una cerveza en el almuerzo", True), ("tomó una copa de vino hace dos horas", True), ("no tomó nada de alcohol", False),
         ("tomó un fernet en un asado", True), ("tomó solo agua y gaseosa", False), ("tomó una sidra en un brindis", True)]


def alcohol(R, lv):
    veh, ws = R.choice(DRIVE)
    who = R.choice(ws)
    d, drank = R.choice(DRINK)
    a = "No, porque rige alcohol cero" if drank else "Sí, puede manejar"
    w = [x for x in ["No, porque rige alcohol cero", "Sí, puede manejar", "Sí, si maneja despacio", "Sí, si toma un café antes", "Sí, si espera diez minutos"] if x != a]
    R.shuffle(w)
    return item("%s %s y ahora va a manejar %s. ¿Puede hacerlo según la ley?" % (who, d, veh), a, w[:3],
                "La Ley 27.714 fija alcohol cero para todos los conductores. %s" % ("Si tomó alcohol, no puede manejar." if drank else "Si no tomó alcohol, puede manejar."))


def hours(R, lv):
    n = R.choice([1, 2, 3, 4])
    total = R.choice([0.4, 0.5, 0.6, 0.8])
    rate = 0.1
    left = max(0.0, round(total - rate * n, 2))
    f = lambda x: ("%.2f g/L" % x).replace(".", ",")
    a = f(left)
    w = wl(R, [total, total + rate * n, max(0, total - rate), left + rate / 2, 0.5], left, f)
    if not w:
        return None
    return item("Imaginá que tu cuerpo elimina unos 0,10 g/L por hora y ahora tenés %s de alcohol en sangre. ¿Cuánto tendrías en %d hora%s, sin tomar más?"
                % (f(total), n, "" if n == 1 else "s"), a, w,
                "%s − %d × 0,10 = %s (no baja de cero). Es un ejemplo: cada cuerpo es distinto, el café no lo acelera, y para manejar rige alcohol cero." % (f(total), n, a))


DISTR = [("Te llega un mensaje mientras manejás", "Esperar a detenerme en un lugar seguro para leerlo"),
         ("Necesitás poner una dirección en el mapa del celular", "Hacerlo antes de arrancar o detenerte para hacerlo"),
         ("Tenés que contestar una llamada urgente y no tenés manos libres", "Orillarme en un lugar seguro y contestar"),
         ("Se te cae algo al piso del auto", "Dejarlo hasta que pueda detenerme"),
         ("Te sentís muy cansado después de cuatro horas manejando", "Detenerme a descansar")]


def distract(R, lv):
    sit, a = R.choice(DISTR)
    w = pick3(R, [x[1] for x in DISTR] + ["Hacerlo rápido con una mano", "Hacerlo en el siguiente semáforo en rojo", "Pedir al copiloto que maneje mientras tanto"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Unos segundos sin mirar el camino, a 60 km/h, son decenas de metros a ciegas.")


def blind(R, lv):
    v = R.choice([40, 50, 60, 80, 100])
    t = R.choice([2, 3, 4, 5])
    d = round(v / 3.6 * t)
    w = wl(R, [v * t, round(v / 10 * t), d // 2, d + 25, round(v / 3.6)], d, lambda x: "Unos %d m" % x)
    if not w:
        return None
    return item("Vas a %d km/h y mirás el celular %d segundos. ¿Cuántos metros avanzás sin ver el camino?" % (v, t), "Unos %d m" % d, w,
                "%d km/h ≈ %s m/s; en %d s son unos %d m." % (v, dec(v / 3.6), t, d))


# ================================================================ cinturón, niños y vulnerables
C_QA = [
    ("¿Quiénes deben usar el cinturón de seguridad?", "El conductor y todos los pasajeros, adelante y atrás", ["Solo el conductor",
     "Solo los pasajeros de adelante", "Solo en ruta"], "El cinturón es obligatorio para todos los ocupantes."),
    ("¿Dónde deben viajar los menores de 10 años?", "En el asiento trasero, con un sistema de retención adecuado", ["En el asiento delantero",
     "En las piernas de un adulto", "En la caja de una camioneta"], "La Ley 24.449 (art. 40) pide que los menores de 10 años viajen en el asiento trasero, con un sistema de retención infantil."),
    ("¿Es seguro llevar a un bebé en brazos en el auto?", "No, en un choque no lo podés sostener", ["Sí, si vas despacio",
     "Sí, si va adelante", "Sí, en trayectos cortos"], "El bebé debe ir en su silla, bien sujeta, en el asiento trasero."),
    ("¿Qué deben usar el conductor y el pasajero de una motocicleta?", "Casco", ["Nada, si van despacio", "Solo el conductor",
     "Solo lentes de sol"], "El casco es obligatorio para quien maneja y para quien va de pasajero."),
    ("¿Cuánto espacio conviene dejar al adelantar a un ciclista?", "Al menos 1,5 m", ["20 cm", "Lo mínimo para no tocarlo",
     "No importa si tocás la bocina"], "Conviene dejar al menos 1,5 m de distancia lateral y bajar la velocidad al pasar."),
    ("¿Por qué hay que tener cuidado con los motociclistas?", "Porque son pequeños y quedan fácilmente en el punto ciego", ["Porque siempre van despacio",
     "Porque tienen preferencia en todo", "No hace falta tener cuidado"], "Revisá los espejos y el punto ciego antes de cambiar de carril."),
    ("Una persona con bastón blanco cruza la calle. ¿Qué indica el bastón?", "Que es una persona con discapacidad visual", ["Que es un agente de tránsito",
     "Que cruza un grupo escolar", "Que es una persona mayor sin más"], "Detenete y déjala cruzar sin tocar la bocina."),
    ("¿Por qué no se deja a un niño o a una mascota solos dentro de un auto cerrado?", "Porque el auto se calienta muy rápido y puede ser mortal",
     ["Porque se pueden aburrir", "Porque está prohibido solo de noche", "No pasa nada si dejás una ventana cerrada"],
     "Con el sol, el interior del auto se calienta en pocos minutos."),
]
C_TF = [
    "el cinturón de seguridad lo usan [todos los ocupantes|solo el conductor|solo los de adelante|solo en ruta]",
    "los menores de 10 años viajan en [el asiento trasero|el asiento delantero|las piernas de un adulto|el baúl]",
    "al adelantar a un ciclista conviene dejar al menos [1,5 m|20 cm|50 cm|10 cm]",
    "en una motocicleta el casco lo usan [el conductor y el pasajero|solo el conductor|solo el pasajero|nadie en la ciudad]",
    "un bastón blanco indica una persona con [discapacidad visual|prisa|un perro|un paquete]",
    "los motociclistas quedan fácilmente en [el punto ciego|el centro del espejo|el baúl|el capó]",
    ("un bebé debe viajar en su silla bien sujeta", "un bebé va seguro en los brazos de un adulto"),
    ("un auto cerrado al sol se calienta en pocos minutos", "dejar a un niño en el auto cerrado es seguro si es poco tiempo"),
]

SEATS = [("un niño de 5 años", "En el asiento trasero, en su silla o asiento elevado"), ("un bebé de 8 meses", "En el asiento trasero, en su silla de bebé"),
         ("una niña de 8 años", "En el asiento trasero, con su sistema de retención y cinturón"), ("un adulto", "En cualquier asiento, con el cinturón puesto"),
         ("un adolescente de 15 años", "En cualquier asiento, con el cinturón puesto")]


def seats(R, lv):
    who, a = R.choice(SEATS)
    w = pick3(R, [x[1] for x in SEATS] + ["En el asiento delantero sin cinturón", "En las piernas de un adulto", "En la caja de la camioneta"], a)
    return item("Vas a llevar a %s en tu auto. ¿Cómo debe viajar?" % who, a, w,
                "Los menores de 10 años van atrás con un sistema de retención adecuado; todos usan cinturón.")


VULN = [("Vas a adelantar a un ciclista en una calle", "Dejar al menos 1,5 m y bajar la velocidad"),
        ("Un motociclista va en tu punto ciego", "Esperar a verlo bien antes de cambiar de carril"),
        ("Una persona con bastón blanco cruza", "Detenerme y esperar sin tocar la bocina"),
        ("Niños juegan en la vereda cerca de la calle", "Bajar la velocidad y estar listo para frenar"),
        ("Una persona en silla de ruedas sube por la rampa de la esquina", "Esperar a que termine de cruzar"),
        ("Un ciclista va a girar a la izquierda delante tuyo", "Esperar detrás y dejarle espacio")]


def vuln(R, lv):
    sit, a = R.choice(VULN)
    w = pick3(R, [x[1] for x in VULN] + ["Tocar la bocina para que se aparte", "Pasar muy cerca para no invadir el otro carril", "Acelerar para pasar antes"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Los peatones, los ciclistas y los motociclistas son los más vulnerables: dales espacio y tiempo.")


REL = [("tu hijo", "o"), ("tu hija", "a"), ("tu sobrino", "o"), ("tu sobrina", "a"), ("el hijo de tu vecina", "o"), ("tu nieta", "a"), ("tu nieto", "o")]
DEST = ["a la escuela", "al doctor", "a casa de los abuelos", "al parque", "al cine", "a un partido de fútbol", "de viaje por ruta"]


def front_seat(R, lv):
    who, g = R.choice(REL)
    age = R.randrange(1, 18)
    ok = age >= 10
    a = "Sí, con el cinturón puesto" if ok else "No, debe ir atrás con un sistema de retención"
    w = [x for x in ["Sí, con el cinturón puesto", "No, debe ir atrás con un sistema de retención", "Sí, si va en las piernas de un adulto",
                     "Sí, si el viaje es corto"] if x != a]
    return item("Llevás a %s de %d años %s. ¿Puede ir en el asiento delantero?" % (who, age, R.choice(DEST)), a, w,
                "La Ley 24.449 pide que los menores de 10 años vayan atrás con un sistema de retención. Tiene %d años: %s." % (age, "puede ir adelante con cinturón" if ok else "va atrás"))


def bike_gap(R, lv):
    d = R.choice([0.3, 0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5])
    ok = d >= 1.5
    ds = ("%.1f" % d).replace(".", ",")
    who = R.choice(["un ciclista", "una ciclista", "un repartidor en bicicleta", "un niño en bicicleta", "una persona en bicicleta de carga"])
    a = "Sí, es suficiente" if ok else "No, conviene dejar al menos 1,5 m o esperar"
    w = [x for x in ["Sí, es suficiente", "No, conviene dejar al menos 1,5 m o esperar", "Sí, si tocás la bocina antes", "Sí, si vas rápido"] if x != a]
    return item("Adelantás a %s dejando %s m de espacio lateral. ¿Es suficiente?" % (who, ds), a, w,
                "Conviene dejar al menos 1,5 m al adelantar a un ciclista. Con %s m %s." % (ds, "es suficiente" if ok else "no alcanza"))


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
    ("¿A qué número llamás para pedir una ambulancia del SAME o del servicio de emergencias médicas?", "Al 107", ["Al 100", "Al 911 de bomberos", "Al 103"], "El 107 es emergencias médicas; el 100, bomberos; el 911, la policía."),
    ("¿A qué número llamás para avisar a los bomberos?", "Al 100", ["Al 107", "Al 103", "Al 102"], "El 100 es el número de bomberos; el 107, emergencias médicas; el 911, la policía."),
    ("Ves un accidente con personas heridas. ¿Qué hacés primero?", "Me protejo, señalizo el lugar y llamo al 911 o al 107", ["Muevo a los heridos de inmediato",
     "Les doy agua a todos", "Me voy sin avisar"], "No muevas a un herido salvo que corra un peligro mayor, como fuego."),
    ("En la reanimación cardiopulmonar (RCP) de un adulto, ¿cuántas compresiones por minuto se hacen?", "Entre 100 y 120", ["Entre 20 y 30",
     "Entre 200 y 250", "Entre 50 y 60"], "Se comprime fuerte y rápido en el centro del pecho, unos 5 cm."),
    ("Con lluvia fuerte, ¿qué luces usás?", "Las luces bajas", ["Las luces altas", "Solo las balizas", "Ninguna"],
     "Las luces bajas te hacen visible sin deslumbrar."),
    ("¿Cuándo deben ir encendidas las luces bajas en una ruta?", "Siempre, de día y de noche", ["Solo de noche", "Solo con lluvia", "Nunca de día"],
     "En las rutas las luces bajas van encendidas todo el tiempo para que los demás te vean de lejos."),
    ("¿Por qué no se usan las luces altas con niebla?", "Porque la luz rebota en la niebla y deslumbra al conductor", ["Porque gastan nafta",
     "Porque están prohibidas de día", "Porque se funden"], "Con niebla usá las luces bajas y bajá mucho la velocidad."),
    ("De noche, viene un auto de frente. ¿Qué luces usás?", "Cambio a luces bajas para no deslumbrarlo", ["Dejo las altas encendidas",
     "Apago todas las luces", "Enciendo las balizas"], "Las luces altas solo se usan cuando no hay nadie delante ni de frente."),
    ("¿Qué es el acuaplaneo?", "Cuando los neumáticos pierden contacto con el pavimento por el agua", ["Un tipo de frenado de emergencia",
     "Una señal de ruta", "Lavar el auto con presión"], "Si pasa, soltá el acelerador suavemente y no frenes de golpe ni gires el volante."),
    ("¿Cuál es la profundidad mínima del dibujo de los neumáticos?", "1,6 mm", ["0,2 mm", "5 cm", "No importa"],
     "Con menos dibujo el neumático no saca el agua y patina."),
    ("¿Cuándo revisás la presión de los neumáticos?", "Con los neumáticos fríos, al menos una vez al mes", ["Solo cuando se pinchan",
     "Después de manejar mucho rato", "Nunca, se revisa sola"], "La presión correcta viene en el manual o en una etiqueta del auto."),
]
M_TF = [
    "el número de emergencias médicas es el [107|100|102|103]",
    "el número de los bomberos es el [100|107|102|103]",
    "en las rutas, las luces bajas van encendidas [siempre, de día y de noche|solo de noche|solo con lluvia|nunca de día]",
    "en la RCP de un adulto se hacen entre [100 y 120|20 y 30|200 y 250|50 y 60] compresiones por minuto",
    "con niebla se usan las luces [bajas|altas|balizas solamente|apagadas]",
    "de noche, cuando viene un auto de frente, se usan las luces [bajas|altas|balizas|apagadas]",
    "la profundidad mínima del dibujo de los neumáticos es [1,6 mm|0,2 mm|5 cm|10 cm]",
    "en el acuaplaneo hay que [soltar el acelerador suavemente|frenar de golpe|girar el volante con fuerza|acelerar]",
    "la presión de los neumáticos se revisa con los neumáticos [fríos|calientes|pinchados|recién lavados]",
    ("a un herido no se le mueve salvo que corra un peligro mayor", "a un herido siempre hay que moverlo de inmediato"),
    ("las luces altas deslumbran con niebla", "con niebla conviene usar las luces altas para ver más lejos"),
]

CPR = [30, 30, 30]


def cpr(R, lv):
    k = R.randrange(3)
    if k == 0:
        cyc = R.choice([2, 3, 4, 5])
        a = 30 * cyc
        w = wl(R, [15 * cyc, 32 * cyc, 2 * cyc, a + 30, 100], a, lambda x: "%d compresiones" % x)
        return item("En la RCP de un adulto se hacen 30 compresiones y 2 respiraciones por ciclo. ¿Cuántas compresiones hay en %d ciclos?" % cyc,
                    "%d compresiones" % a, w, "30 × %d = %d. Si no sabés dar respiraciones, hacé solo compresiones continuas." % (cyc, a))
    if k == 1:
        m = R.choice([2, 3, 4])
        lo, hi = 100 * m, 120 * m
        a = "Entre %d y %d" % (lo, hi)
        w = ["Entre %d y %d" % (x, y) for x, y in [(50 * m, 60 * m), (200 * m, 240 * m), (30 * m, 40 * m), (100, 120)] if (x, y) != (lo, hi)][:3]
        return item("Hacés RCP a un adulto durante %d minutos al ritmo correcto. ¿Cuántas compresiones hacés en total, aproximadamente?" % m, a, w,
                    "100 a 120 por minuto × %d = %d a %d." % (m, lo, hi))
    a = "Unos 5 cm"
    return item("¿Qué tan profundo se comprime el pecho de un adulto en la RCP?", a, ["Unos 5 mm", "Unos 20 cm", "Lo menos posible"],
                "Fuerte y rápido: unos 5 cm, en el centro del pecho, dejando que regrese entre cada compresión.")


ACC = [("Chocás solo por daños materiales en una avenida", "Encender las balizas, avisar a la aseguradora y, si se puede, mover los autos para no estorbar"),
       ("Hay una persona herida y no respira", "Llamar al 911 y empezar la RCP si sabés hacerla"),
       ("Un auto se incendia después de un choque", "Alejar a las personas y llamar al 911"),
       ("Ves un accidente en la ruta y ya están los servicios de emergencia", "Seguir con precaución, sin detenerte a mirar"),
       ("Una persona herida está consciente y se queja del cuello", "No moverla y esperar a los paramédicos")]


def accident(R, lv):
    sit, a = R.choice(ACC)
    w = pick3(R, [x[1] for x in ACC] + ["Irte sin avisar a nadie", "Mover de inmediato a todos los heridos", "Darle agua y comida al herido"], a)
    return item("%s. ¿Qué es lo correcto?" % sit, a, w, "Protegé el lugar, llamá al 911 y no muevas a un herido salvo que haya un peligro mayor.")


WEATHER = [("Empieza a llover fuerte de noche", "Luces bajas, menos velocidad y más distancia"),
           ("Entrás a una zona con niebla espesa", "Luces bajas y velocidad muy baja"),
           ("El auto empieza a deslizarse sobre un charco", "Soltar el acelerador suavemente sin frenar de golpe"),
           ("Un auto viene de frente de noche con las luces altas", "Mirar hacia la orilla derecha del camino y bajar la velocidad"),
           ("Sopla viento muy fuerte de lado en un puente", "Bajar la velocidad y tomar firme el volante"),
           ("El camino está inundado y no ves el fondo", "No cruzar y buscar otro camino")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Encender las luces altas", "Acelerar para salir pronto", "Seguir pegado al auto de adelante"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Con mal clima: más despacio, más distancia, luces bajas y movimientos suaves.")


def tread(R, lv):
    d = R.choice([0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 2.5, 3.0, 4.0, 5.0])
    ok = d >= 1.6
    a = "Sí, todavía está por encima del mínimo" if ok else "No, hay que cambiar el neumático"
    w = [x for x in ["Sí, todavía está por encima del mínimo", "No, hay que cambiar el neumático", "Sí, si manejás despacio", "Solo cuando no llueve"] if x != a]
    return item("El dibujo de un neumático mide %s mm de profundidad. ¿Se puede seguir usando?" % ("%.1f" % d).replace(".", ","), a, w,
                "La profundidad mínima es de 1,6 mm. %s mm %s." % (("%.1f" % d).replace(".", ","), "está bien" if ok else "es menos"))


MAINT = [("Se enciende la luz roja de la presión de aceite", "Detenerte en un lugar seguro y apagar el motor"),
         ("La aguja de la temperatura del motor sube al máximo", "Detenerte, apagar el motor y esperar a que se enfríe"),
         ("Oís un chillido metálico al frenar", "Revisar las pastillas de freno pronto"),
         ("El volante vibra a cierta velocidad", "Revisar el balanceo y la alineación de los neumáticos"),
         ("Vas a salir a ruta", "Revisar neumáticos, rueda de auxilio, luces, frenos y niveles antes de salir"),
         ("El pedal del freno se siente muy suave", "Llevar el auto al taller antes de seguir usándolo"),
         ("Un neumático se ve desinflado", "Revisar la presión con el neumático frío y ajustarla"),
         ("Las escobillas del limpiaparabrisas dejan marcas", "Cambiar las escobillas"),
         ("No sirve una luz de freno", "Cambiar la lámpara cuanto antes")]


LIGHT = [("Es de noche en una ruta sin alumbrado y no viene nadie", "Luces altas"), ("Es de noche y alcanzás a otro auto", "Luces bajas"),
         ("Es de noche y viene un auto de frente", "Luces bajas"), ("Hay niebla espesa", "Luces bajas"), ("Llueve fuerte a mediodía", "Luces bajas"),
         ("Entrás a un túnel", "Luces bajas"), ("Te detenés en la banquina por una falla", "Balizas"),
         ("Estás detenido en un embotellamiento en la autopista y viene tránsito rápido detrás", "Balizas")]


def lights(R, lv):
    sit, a = R.choice(LIGHT)
    w = [x for x in ["Luces altas", "Luces bajas", "Balizas", "Ninguna luz"] if x != a]
    return item("%s. ¿Qué luces usás?" % sit, a, w, "Altas solo sin nadie delante ni de frente; bajas con lluvia, niebla, túneles o tránsito cerca; balizas al estar detenido en el camino; en ruta, siempre bajas de día.")


def pressure(R, lv):
    rec = R.choice([30, 32, 33, 35])
    m = rec + R.choice([-8, -6, -4, -2, 0, 3, 5])
    if m == rec:
        a = "Está bien, no hay que ajustarla"
    elif m < rec:
        a = "Inflarla hasta %d libras" % rec
    else:
        a = "Sacarle aire hasta %d libras" % rec
    w = [x for x in ["Está bien, no hay que ajustarla", "Inflarla hasta %d libras" % rec, "Sacarle aire hasta %d libras" % rec, "Inflarla hasta %d libras" % (rec + 10)] if x != a]
    return item("La etiqueta de tu auto indica %d libras para los neumáticos. Con los neumáticos fríos, una marca %d libras. ¿Qué hacés?" % (rec, m), a, w[:3],
                "La presión correcta es la del fabricante (etiqueta o manual), medida en frío. Marcá %d y debe ser %d." % (m, rec))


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
                "%d × %s = %d m. Por eso con lluvia se baja la velocidad y se deja más distancia." % (d, "1,5" if f == 1.5 else "2", a))


def maint(R, lv):
    sit, a = R.choice(MAINT)
    w = pick3(R, [x[1] for x in MAINT] + ["Seguir manejando hasta el próximo servicio", "No hacer nada si el auto todavía avanza"], a)
    return item("%s. ¿Qué hacés?" % sit, a, w, "Un auto en buen estado es parte del manejo seguro: frenos, neumáticos, luces y aceite.")


UNITS = [
    U("licencia-documentos-y-agentes", 1, "Licencia, documentos y agentes: cédula, seguro y sistema de puntos", "Licencia y documentos",
      "Examen de manejo: 1000 preguntas sobre la Licencia Nacional de Conducir, la cédula del vehículo, el seguro obligatorio, la VTV, el sistema de puntos y qué hacer si te detiene un agente.",
      "Licencia vigente, cédula del vehículo y seguro", "Qué documentos y elementos llevar, la edad para la licencia B, el sistema de puntos y cómo actuar si te detiene un agente.",
      "Ley Nacional de Tránsito 24.449 (arts. 11, 13, 40 y 68) y sistema de puntos de la Licencia Nacional de Conducir",
      ["Al manejar llevá la <b>licencia vigente</b>, la <b>cédula de identificación del vehículo</b> y el <b>comprobante del seguro obligatorio</b>, con las <b>patentes</b> adelante y atrás, matafuego y balizas portátiles.",
       "La licencia de clase B se obtiene desde los <b>17 años</b>. La <b>Licencia Nacional de Conducir</b> tiene <b>20 puntos</b>: si llegás a cero, quedás inhabilitado (60 días la primera vez).",
       "Si te detiene un agente: manos visibles y documentos a mano. <b>Ofrecer dinero</b> es un delito."],
      [("Tu licencia tiene 20 puntos y cometés una infracción que descuenta 5. ¿Cuántos quedan?", ["20 − 5 = 15"], "15 puntos")],
      ["Manejar con la licencia vencida.", "Creer que el DNI reemplaza a la licencia.", "Circular sin seguro vigente."],
      [("¿Desde qué edad se puede manejar un auto?", "La licencia de clase B se puede obtener desde los 17 años; entre los 17 y los 18 hace falta la autorización de los padres o tutores."),
       ("¿Sirve la licencia digital en el celular?", "Sí, la versión digital de la Licencia Nacional de Conducir en la app Mi Argentina es válida en los controles.")],
      dict(qa=L_QA, tf=L_TF, topic="la licencia y los documentos", w_roman=3, w_count=2),
      [(18, ctx(docs, GEN)), (12, docs_pick), (12, expiry), (14, points), (16, ctx(stop_scene, WX)), (16, ctx(purpose, GEN)), (10, ctx(Q.meaning(["kilometraje", "autopista", "destino"]), GEN))]),
    U("alcohol-celular-y-cansancio", 2, "Alcohol, celular y cansancio: alcohol cero y distracciones", "Alcohol, celular y cansancio",
      "Examen de manejo: 1000 preguntas sobre el alcohol cero de la Ley 27.714, el control de alcoholemia, el celular al volante, el cansancio y los medicamentos.",
      "Alcohol cero; el celular, nunca en la mano", "Por qué rige alcohol cero, cuánto avanzás sin mirar el camino y qué hacer con sueño en un viaje largo.",
      "Ley 27.714 de alcohol cero al volante y Ley Nacional de Tránsito 24.449 (art. 48, prohibiciones)",
      ["La <b>Ley 27.714</b> fija <b>alcohol cero</b> para todos los conductores. Negarse al control es como dar positivo.",
       "El alcohol solo baja con el <b>tiempo</b>: el café o el agua fría no sirven.",
       "El <b>celular</b> no se manipula al manejar. Con <b>sueño</b>, detenete a descansar; en viajes largos, una pausa cada dos horas."],
      [("Vas a 72 km/h y mirás el celular 3 segundos. ¿Cuánto avanzás a ciegas?", ["72 ÷ 3,6 = 20 m/s", "20 × 3 = 60 m"], "Unos 60 m")],
      ["Creer que un café quita el alcohol.", "Escribir mensajes en el semáforo en rojo.", "Abrir la ventanilla para quitarse el sueño y seguir."],
      [("¿Cuánto puedo tomar si después voy a manejar?", "Nada. Desde la Ley 27.714 rige alcohol cero para todos los conductores."),
       ("¿Qué pasa si me niego al control de alcoholemia?", "Se considera como un resultado positivo, con las mismas sanciones.")],
      dict(qa=A_QA, tf=A_TF, topic="el alcohol y las distracciones"),
      [(20, ctx(alcohol, WX)), (12, ctx(hours, GEN)), (14, ctx(distract, GEN)), (14, ctx(blind, GEN))]),
    U("cinturon-ninos-y-usuarios-vulnerables", 3, "Cinturón, niños y usuarios vulnerables: sillas, ciclistas y motos", "Cinturón, niños y vulnerables",
      "Examen de manejo: 1000 preguntas sobre el cinturón de seguridad, los niños en el auto, el casco, los ciclistas, los motociclistas y los peatones con discapacidad.",
      "Todos con cinturón; los menores de 10, atrás", "Cómo deben viajar los niños, el casco en moto, cuánto espacio dejar a un ciclista y cómo cuidar a los más vulnerables.",
      "Ley Nacional de Tránsito 24.449 (art. 40: cinturón, menores y casco) y protección de usuarios vulnerables",
      ["El <b>cinturón</b> lo usan todos los ocupantes, adelante y atrás.",
       "Los <b>menores de 10 años</b> viajan en el asiento trasero con un <b>sistema de retención</b> adecuado. Nunca un bebé en brazos.",
       "Al adelantar a un <b>ciclista</b> dejá al menos <b>1,5 m</b>. En moto, el <b>casco</b> es para el conductor y el pasajero."],
      [("¿Dónde va una niña de 8 años?", ["Es menor de 10 años", "Va atrás con su sistema de retención"], "En el asiento trasero")],
      ["Llevar a un bebé en brazos «porque es un trayecto corto».", "Pasar rozando a un ciclista.", "Dejar a un niño en el auto cerrado al sol."],
      [("¿El cinturón es obligatorio atrás?", "Sí. En un choque, quien va atrás sin cinturón sale disparado y puede lastimar a los de adelante."),
       ("¿Desde qué edad un niño puede ir adelante?", "La Ley 24.449 pide que los menores de 10 años viajen en el asiento trasero, con un sistema de retención infantil.")],
      dict(qa=C_QA, tf=C_TF, topic="el cinturón y los usuarios vulnerables"),
      [(18, ctx(seats, GEN)), (18, ctx(vuln, WX)), (18, front_seat), (16, ctx(bike_gap, WX)), (12, ctx(moto, GEN)), (10, ctx(Q.meaning(["zona-escolar", "peatones-p", "ciclistas-p", "prohibido-bicicletas", "prohibido-peatones"]), GEN))]),
    U("emergencias-clima-y-mantenimiento", 4, "Emergencias, clima y mantenimiento: 107, RCP, lluvia y neumáticos", "Emergencias, clima y mantenimiento",
      "Examen de manejo: 1000 preguntas sobre emergencias y accidentes (911, 107, RCP), luces en ruta, manejo con lluvia, niebla y de noche, acuaplaneo y mantenimiento de neumáticos, frenos y luces.",
      "107 y 911, luces bajas y neumáticos en buen estado", "Qué hacer ante un accidente, cómo hacer la RCP, qué luces usar con lluvia o niebla y cuándo cambiar un neumático.",
      "Primeros auxilios, uso de las luces (Ley 24.449, art. 47), manejo en condiciones adversas y mantenimiento del vehículo",
      ["En una emergencia llamá al <b>911</b> (policía) o al <b>107</b> (emergencias médicas). No muevas a un herido salvo que corra un peligro mayor. RCP: <b>100 a 120</b> compresiones por minuto, unos <b>5 cm</b>.",
       "En ruta, las <b>luces bajas</b> van siempre encendidas; con lluvia, niebla o de noche con otros autos cerca, usalas, bajá la velocidad y dejá más distancia.",
       "Revisá la presión con los neumáticos fríos y cambiá el neumático si el dibujo tiene menos de <b>1,6 mm</b>."],
      [("Hacés 30 compresiones por ciclo. ¿Cuántas son en 4 ciclos?", ["30 × 4 = 120"], "120 compresiones")],
      ["Usar luces altas con niebla.", "Frenar de golpe en un charco.", "Mover a un herido que se queja del cuello."],
      [("¿Qué es el acuaplaneo y cómo se evita?", "El neumático flota sobre el agua y pierde agarre. Se evita bajando la velocidad con lluvia y con neumáticos en buen estado."),
       ("¿Qué hago si no sé dar respiraciones en la RCP?", "Llamá al 107 y hacé solo compresiones continuas en el centro del pecho hasta que llegue ayuda.")],
      dict(qa=M_QA, tf=M_TF, topic="las emergencias, el clima y el mantenimiento"),
      [(14, ctx(cpr, GEN)), (14, ctx(accident, WX)), (16, ctx(weather, GEN)), (12, ctx(tread, GEN)), (14, ctx(maint, GEN)), (14, ctx(lights, GEN)), (14, ctx(pressure, GEN)), (14, ctx(wet_stop, GEN))]),
]
