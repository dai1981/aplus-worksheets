# -*- coding: utf-8 -*-
"""Test DGT permiso B, parte 3: permiso por puntos, alcohol y distracciones, ocupantes y usuarios vulnerables, alumbrado, emergencias y vehículo (drv.py es conductor-y-seguridad)."""
import drv
from sci_common import item
from es_drv_d1 import ctx, pick3, GEN, GENP
from es_drv_d2 import num, opts_m, lateral


def U(*a, **k):
    return drv.U("es", *a, **k)


GENL = ["", "Tienes el permiso B.", "Conduces desde hace unos años.", "Estás preparando el examen teórico.", "Estás repasando las normas de tráfico."]


def n2(x):
    return ("%.2f" % x).replace(".", ",")


def pts(p):
    return "ningún punto" if p == 0 else ("1 punto" if p == 1 else "%d puntos" % p)


def Pts(p):
    s = pts(p)
    return s[:1].upper() + s[1:]


def eur(x):
    return ("%d" % x if x < 1000 else "%d.%03d" % (x // 1000, x % 1000)) + " €"


# ================================================================ permiso por puntos
PER_QA = [
    ("¿Con cuántos puntos empieza un conductor que obtiene su primer permiso?", "Con 8 puntos", ["Con 12 puntos", "Con 15 puntos", "Con 20 puntos"],
     "Los conductores noveles empiezan con 8 puntos; si en 2 años no pierden ninguno, pasan a 12."),
    ("¿Cuántos puntos tiene un conductor con experiencia, sin bonificaciones?", "12 puntos", ["8 puntos", "15 puntos", "20 puntos"],
     "El saldo general es de 12 puntos; con bonificaciones se puede llegar a 15."),
    ("¿Cuál es el saldo máximo de puntos?", "15 puntos", ["12 puntos", "20 puntos", "30 puntos"],
     "Con 3 años sin infracciones se llega a 14 puntos; con otros 3 años, a 15, que es el máximo."),
    ("¿Qué pasa si pierdes todos los puntos?", "El permiso pierde su vigencia y no puedes conducir", ["Pagas una multa y sigues conduciendo",
     "Te devuelven 8 puntos", "Solo puedes conducir de día"],
     "Con 0 puntos el permiso pierde su vigencia. Para volver a conducir hay que esperar, hacer un curso de sensibilización y aprobar el examen teórico."),
    ("¿Cuánto tiempo hay que esperar para obtener un permiso nuevo tras perder todos los puntos por primera vez?", "6 meses", ["1 mes", "2 años", "5 años"],
     "La primera vez hay que esperar 6 meses (3 meses los conductores profesionales); si vuelve a ocurrir en 3 años, el plazo se duplica."),
    ("¿Cuántos puntos se recuperan, como máximo, con un curso de sensibilización parcial?", "6 puntos", ["2 puntos", "12 puntos", "15 puntos"],
     "El curso parcial devuelve hasta 6 puntos y se puede hacer una vez cada 2 años (una vez al año los profesionales)."),
    ("¿Cuándo recuperas tu saldo inicial sin hacer cursos?", "Tras 2 años sin infracciones que quiten puntos", ["Tras 6 meses", "Cada vez que renuevas el permiso",
     "Nunca"], "Si pasan 2 años sin infracciones con pérdida de puntos, se recupera el saldo inicial."),
    ("¿Cuántos puntos se pierden por conducir sujetando el móvil con la mano?", "6 puntos", ["2 puntos", "3 puntos", "4 puntos"],
     "Sujetar el móvil con la mano mientras se conduce: 200 € y 6 puntos (desde 2022)."),
    ("¿Cuántos puntos se pierden por no llevar el cinturón de seguridad?", "4 puntos", ["2 puntos", "6 puntos", "Ningún punto"],
     "No usar el cinturón, el casco o el sistema de retención infantil: 200 € y 4 puntos."),
    ("¿Durante cuánto tiempo tiene validez el permiso B de un conductor de 30 años?", "10 años", ["5 años", "2 años", "Toda la vida"],
     "El permiso B vale 10 años hasta los 65 años; a partir de los 65, 5 años."),
    ("¿Durante cuánto tiempo debe llevar la placa «L» un conductor novel?", "Durante el primer año", ["Durante los 3 primeros meses", "Durante los 2 primeros años",
     "Solo en autopista"], "La «L» (blanca sobre fondo verde) se lleva en la parte trasera durante el primer año."),
    ("¿Desde qué edad se puede obtener el permiso B?", "Desde los 18 años", ["Desde los 16 años", "Desde los 17 años", "Desde los 21 años"],
     "El permiso B se puede obtener a partir de los 18 años."),
]
PER_TF = [
    "un conductor novel empieza con [8|12|15|6] puntos",
    "el saldo general de un conductor con experiencia es de [12|8|20|10] puntos",
    "el saldo máximo de puntos, con bonificaciones, es de [15|12|20|30] puntos",
    "si un novel no pierde puntos en [2 años|6 meses|5 años|10 años], pasa a tener 12 puntos",
    "tras 3 años sin infracciones, un conductor con 12 puntos pasa a tener [14|13|15|20] puntos",
    "un curso de sensibilización parcial devuelve como máximo [6|2|12|15] puntos",
    "conducir sujetando el móvil con la mano quita [6|2|3|4] puntos",
    "no usar el cinturón de seguridad quita [4|2|6|1] puntos",
    "el permiso B tiene una validez de [10|5|15|20] años hasta los 65 años",
    "a partir de los 65 años el permiso B se renueva cada [5|10|2|1] años",
    "la placa «L» del conductor novel es una L blanca sobre fondo [verde|rojo|azul|amarillo]",
    "la placa «L» se lleva durante [el primer año|los 3 primeros meses|los 2 primeros años|los 5 primeros años]",
    ("con 0 puntos el permiso pierde su vigencia", "con 0 puntos se puede seguir conduciendo pagando una multa"),
    ("pagar la multa en 20 días la reduce a la mitad, pero no evita la pérdida de puntos", "pagar la multa en 20 días evita la pérdida de puntos"),
]

OFF = [("conducir sujetando el móvil con la mano", 6, 200), ("no llevar puesto el cinturón de seguridad", 4, 200), ("saltarse un semáforo en rojo", 4, 200),
       ("no detenerse en un STOP", 4, 200), ("no ceder el paso a otro vehículo", 4, 200), ("no ceder el paso a un peatón en un paso de peatones", 4, 200),
       ("no mantener la distancia de seguridad", 4, 200), ("conducir con auriculares", 3, 200), ("adelantar a un ciclista sin dejar 1,5 m", 6, 200),
       ("circular en sentido contrario", 6, 500), ("conducir con 0,35 mg/l de alcohol en aire espirado", 4, 500),
       ("conducir con 0,55 mg/l de alcohol en aire espirado", 6, 1000), ("conducir tras haber consumido drogas", 6, 1000),
       ("superar en 35 km/h un límite de 50 km/h", 4, 400), ("superar en 25 km/h un límite de 50 km/h", 2, 300), ("superar en 55 km/h un límite de 120 km/h", 4, 400)]


def puntos(R, lv):
    o, p, f = R.choice(OFF)
    a = Pts(p)
    w = [x for x in ["2 puntos", "3 puntos", "4 puntos", "6 puntos", "8 puntos", "12 puntos"] if x != a]
    R.shuffle(w)
    return item("¿Cuántos puntos se pierden por esta infracción: %s?" % o, a, w[:3], "%s: %s (multa de %s)." % (o[:1].upper() + o[1:], pts(p), eur(f)))


def multa(R, lv):
    o, p, f = R.choice(OFF)
    a = eur(f)
    w = pick3(R, [eur(x) for x in (100, 200, 300, 400, 500, 600, 1000)], a)
    k = R.randrange(2)
    if k == 0:
        return item("¿Qué multa corresponde a esta infracción: %s?" % o, a, w, "%s: %s y %s." % (o[:1].upper() + o[1:], eur(f), pts(p)))
    half = f // 2
    a = eur(half)
    w = pick3(R, [eur(x) for x in (f, f // 4 if f >= 400 else f + 100, f - 50, half + 100, half - 50) if x > 0], a)
    return item("Te multan por %s (multa de %s). Pagas en 10 días. ¿Cuánto pagas?" % (o, eur(f)), a, w,
                "Si pagas en 20 días naturales, la multa se reduce un 50 %%: %s ÷ 2 = %s. Los puntos se pierden igualmente." % (eur(f), eur(half)))


def puntos_sum(R, lv):
    n = R.choice([2, 3])
    offs = R.sample(OFF, n)
    tot = sum(p for _, p, _ in offs)
    start = R.choice([12, 12, 14, 15, 8, 10])
    rest = max(0, start - tot)
    lst = "; ".join(o for o, _, _ in offs)
    if R.randrange(2) == 0:
        r = opts_m(R, tot, [tot + 1, tot - 1, tot + 2, max(1, tot - 2), tot * 2], "puntos")
        if not r:
            return None
        return item("En días distintos, un conductor comete estas infracciones: %s. ¿Cuántos puntos pierde en total?" % lst, r[0], r[1],
                    " + ".join(str(p) for _, p, _ in offs) + " = %d puntos." % tot)
    a = "%d puntos" % rest if rest > 1 else ("1 punto" if rest == 1 else "Ninguno: el permiso pierde su vigencia")
    w = ["%d puntos" % x for x in sorted({start, start - tot + 2, start - tot - 2, tot}) if 1 < x <= 15 and x != rest]
    w += ["Ninguno: el permiso pierde su vigencia"] if rest else []
    w = [x for x in dict.fromkeys(w) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Un conductor tiene %d puntos. En días distintos comete: %s. ¿Cuántos puntos le quedan?" % (start, lst), a, w[:3],
                "%d − (%s) = %d.%s" % (start, " + ".join(str(p) for _, p, _ in offs), start - tot, " Con 0 puntos el permiso pierde su vigencia." if not rest else ""))


def bonus(R, lv):
    k = R.randrange(3)
    if k == 0:
        y = R.choice([1, 2, 3, 4])
        a = "12 puntos" if y >= 2 else "8 puntos"
        w = [x for x in ["8 puntos", "10 puntos", "12 puntos", "14 puntos", "15 puntos"] if x != a]
        R.shuffle(w)
        return item("Eres conductor novel y llevas %d %s sin perder ningún punto. ¿Cuántos puntos tienes?" % (y, "año" if y == 1 else "años"), a, w[:3],
                    "El novel empieza con 8 puntos y pasa a 12 tras 2 años sin perder puntos.")
    y = R.choice([3, 4, 6, 7, 9])
    a = "15 puntos" if y >= 6 else "14 puntos"
    w = [x for x in ["12 puntos", "13 puntos", "14 puntos", "15 puntos", "18 puntos", "20 puntos"] if x != a]
    R.shuffle(w)
    return item("Tienes 12 puntos y pasas %d años sin ninguna infracción que quite puntos. ¿Cuántos puntos tendrás?" % y, a, w[:3],
                "Con 3 años sin infracciones se suman 2 puntos (14); con otros 3 años, 1 punto más (15, el máximo).")


def vigencia(R, lv):
    age = R.choice([19, 25, 34, 42, 49, 55, 61, 64, 66, 70, 74, 79, 83])
    yrs = 10 if age < 65 else 5
    a = "%d años" % yrs
    w = [x for x in ["10 años", "5 años", "3 años", "2 años", "1 año", "15 años"] if x != a]
    R.shuffle(w)
    return item("Renuevas el permiso B a los %d años. ¿Durante cuánto tiempo tendrá validez?" % age, a, w[:3],
                "El permiso B vale 10 años hasta los 65 años y 5 años a partir de esa edad.")


def sin_puntos(R, lv):
    k = R.randrange(2)
    if k == 0:
        second = R.random() < 0.5
        a = "12 meses" if second else "6 meses"
        w = [x for x in ["3 meses", "6 meses", "12 meses", "2 años", "5 años"] if x != a]
        R.shuffle(w)
        return item("Pierdes todos los puntos %s. ¿Cuánto tiempo debes esperar, como mínimo, para obtener un permiso nuevo?"
                    % ("por segunda vez en menos de 3 años" if second else "por primera vez"), a, w[:3],
                    "La primera vez, 6 meses; si se repite en 3 años, 12 meses. Además hay que hacer el curso de sensibilización y aprobar el examen teórico.")
    a = "Hacer un curso de sensibilización y reeducación vial y aprobar el examen teórico"
    w = ["Pagar una multa de 1.000 €", "Esperar 1 mes y nada más", "Repetir el examen práctico sin curso"]
    return item("Tu permiso ha perdido la vigencia por falta de puntos. ¿Qué debes hacer, además de esperar el plazo, para volver a conducir?", a, w,
                "Para obtener un permiso nuevo hay que superar el curso de sensibilización y reeducación vial y aprobar el examen teórico.")


# ================================================================ alcohol, drogas y distracciones
ALC_QA = [
    ("¿Cuál es la tasa máxima de alcohol en aire espirado para un conductor general?", "0,25 mg/l", ["0,50 mg/l", "0,15 mg/l", "0,10 mg/l"],
     "Conductores en general: 0,5 g/l en sangre o 0,25 mg/l en aire espirado."),
    ("¿Cuál es la tasa máxima de alcohol en sangre para un conductor novel?", "0,3 g/l", ["0,5 g/l", "0 g/l", "0,8 g/l"],
     "Noveles (menos de 2 años de permiso) y profesionales: 0,3 g/l en sangre o 0,15 mg/l en aire espirado."),
    ("¿Cuál es la tasa máxima de alcohol en aire espirado para un conductor novel?", "0,15 mg/l", ["0,25 mg/l", "0,30 mg/l", "0,05 mg/l"],
     "Noveles y profesionales: 0,15 mg/l en aire espirado."),
    ("¿A partir de qué tasa en aire espirado conducir es un delito?", "Más de 0,60 mg/l", ["Más de 0,25 mg/l", "Más de 0,30 mg/l", "Más de 1,20 mg/l"],
     "Superar 0,60 mg/l en aire espirado (1,2 g/l en sangre) es delito contra la seguridad vial."),
    ("¿Qué elimina el alcohol de la sangre?", "Solo el paso del tiempo", ["Un café cargado", "Una ducha fría", "Comer mucho"],
     "El cuerpo elimina el alcohol poco a poco; el café o el agua no lo aceleran."),
    ("¿Qué efecto tiene el alcohol en la conducción?", "Alarga el tiempo de reacción y da una falsa sensación de seguridad", ["Mejora los reflejos",
     "Solo da sueño", "No tiene efecto con poca cantidad"], "Incluso con poca cantidad, el alcohol reduce la atención y la visión y hace subestimar los riesgos."),
    ("¿Te puedes negar a la prueba de alcohol?", "No, es obligatoria y negarse es delito", ["Sí, si no has bebido", "Sí, si tienes prisa",
     "Sí, si eres pasajero"], "Los conductores están obligados a someterse a las pruebas; negarse es delito."),
    ("¿Qué sanción tiene conducir tras haber consumido drogas?", "1.000 € y 6 puntos", ["200 € y 4 puntos", "Ninguna, si no se nota", "100 € sin puntos"],
     "La presencia de drogas en el organismo del conductor se sanciona con 1.000 € y 6 puntos."),
    ("¿Cuándo es conveniente parar a descansar en un viaje largo?", "Cada 2 horas o cada 200 km", ["Cada 6 horas", "Solo al llegar", "Cada 30 minutos"],
     "Se recomienda parar cada 2 horas o cada 200 km, y antes si aparecen señales de cansancio."),
    ("¿Qué haces si tienes mucho sueño al volante?", "Paro en un lugar seguro y descanso", ["Bajo la ventanilla y sigo", "Pongo la radio alta",
     "Acelero para llegar antes"], "Solo el descanso elimina el sueño. Abrir la ventanilla o subir la música no sirve."),
    ("¿Se puede conducir con auriculares conectados a un aparato de sonido?", "No, está prohibido", ["Sí, con volumen bajo", "Sí, solo en ciudad",
     "Sí, con un solo auricular"], "Conducir con auriculares conectados a aparatos receptores o reproductores de sonido está prohibido: 200 € y 3 puntos."),
]
ALC_TF = [
    "la tasa máxima general en aire espirado es de [0,25|0,50|0,15|0,10] mg/l",
    "la tasa máxima general en sangre es de [0,5|0,3|0,8|1,2] g/l",
    "para noveles y profesionales, la tasa máxima en aire espirado es de [0,15|0,25|0,30|0] mg/l",
    "se considera conductor novel durante los [2|5|1|3] primeros años de permiso a efectos de la tasa de alcohol",
    "superar en aire espirado los [0,60|0,25|0,30|0,15] mg/l es delito contra la seguridad vial",
    "conducir sujetando el móvil con la mano se sanciona con [200 € y 6 puntos|100 € sin puntos|500 € y 2 puntos|1.000 € y 12 puntos]",
    "conducir con auriculares conectados a un reproductor se sanciona con [3|6|1|8] puntos",
    "el alcohol se elimina [solo con el paso del tiempo|con un café|con agua fría|haciendo ejercicio]",
    "en un viaje largo se recomienda descansar cada [2 horas|6 horas|30 minutos|8 horas]",
    "la presencia de drogas en el conductor se sanciona con [1.000 € y 6 puntos|200 € y 2 puntos|100 € sin puntos|500 € sin puntos]",
    ("usar el manos libres sin sujetar el móvil está permitido", "sujetar el móvil está permitido si se está parado en un semáforo"),
    ("negarse a la prueba de alcohol es un delito", "negarse a la prueba de alcohol solo se sanciona con una multa leve"),
]


def tasa(R, lv):
    n = R.choice([1, 2, 3, 4, 5])
    h = R.choice([0, 1, 2, 3, 4])
    novel = R.random() < 0.35
    t = max(0.0, n * 0.2 - 0.15 * h)
    lim = 0.3 if novel else 0.5
    if abs(t - lim) < 0.03:
        return None
    if R.randrange(2) == 0:
        if t == 0:
            return None
        ws = [x for x in dict.fromkeys(round(c, 2) for c in [n * 0.2, t + 0.15, t + 0.3, t - 0.15, 0.15 * h, t + 0.1]) if x > 0 and abs(x - t) > 0.01]
        R.shuffle(ws)
        if len(ws) < 3:
            return None
        return item("Calcula unos 0,2 g/l en sangre por cada consumición y unos 0,15 g/l eliminados cada hora. Tomas %d %s %s. ¿Qué tasa estimada tienes?"
                    % (n, "consumición" if n == 1 else "consumiciones", "y te pones enseguida al volante" if h == 0 else "y esperas %d %s" % (h, "hora" if h == 1 else "horas")),
                    n2(t) + " g/l", [n2(x) + " g/l" for x in ws[:3]],
                    "%d × 0,2 = %s g/l; %d × 0,15 = %s g/l; %s − %s ≈ %s g/l." % (n, n2(n * 0.2), h, n2(0.15 * h), n2(n * 0.2), n2(0.15 * h), n2(t)))
    ok = t < lim
    a = "Sí, la tasa estimada está por debajo del límite" if ok else "No, la tasa estimada supera el límite"
    w = [x for x in ["Sí, la tasa estimada está por debajo del límite", "No, la tasa estimada supera el límite", "Sí, si tomo un café", "Sí, si conduzco despacio"] if x != a]
    return item("%s Calcula unos 0,2 g/l por consumición y 0,15 g/l eliminados cada hora. Has tomado %d %s %s. ¿Puedes conducir?"
                % ("Tienes el permiso desde hace un año (límite 0,3 g/l)." if novel else "Tienes el permiso desde hace 10 años (límite 0,5 g/l).", n,
                   "consumición" if n == 1 else "consumiciones", "ahora mismo" if h == 0 else "hace %d %s" % (h, "hora" if h == 1 else "horas")), a, w,
                "Tasa estimada: %s g/l. Límite: %s g/l. Es solo una estimación: lo más seguro es no beber si vas a conducir." % (n2(t), n2(lim)))


def sancion(R, lv):
    t = R.choice([0.10, 0.20, 0.28, 0.35, 0.45, 0.55, 0.65, 0.80])
    novel = R.random() < 0.35
    lim, hi = (0.15, 0.30) if novel else (0.25, 0.50)
    if t > 0.60:
        a = "Delito: además de la pena, retirada del permiso de 1 a 4 años"
    elif t <= lim:
        a = "Ninguna sanción por la tasa"
    elif t <= hi:
        a = "500 € y 4 puntos"
    else:
        a = "1.000 € y 6 puntos"
    opts = ["Ninguna sanción por la tasa", "500 € y 4 puntos", "1.000 € y 6 puntos", "Delito: además de la pena, retirada del permiso de 1 a 4 años", "200 € sin puntos"]
    w = pick3(R, opts, a)
    return item("%s Un control mide %s mg/l de alcohol en aire espirado. ¿Qué sanción corresponde?"
                % ("Eres conductor novel." if novel else "Tienes el permiso desde hace muchos años.", n2(t)), a, w,
                "Límite: %s mg/l. Hasta el doble del límite: 500 € y 4 puntos; más del doble: 1.000 € y 6 puntos; más de 0,60 mg/l: delito." % n2(lim))


def movil(R, lv):
    s = R.choice([("mientras conduces, hablar por el móvil sujetándolo con la mano", "Prohibido: 200 € y 6 puntos"),
                  ("escribir un mensaje parado en un semáforo en rojo, con el motor encendido", "Prohibido: 200 € y 6 puntos"),
                  ("mientras conduces, hablar con el sistema de manos libres del coche, sin tocar el móvil", "Permitido"),
                  ("mientras conduces, seguir el navegador fijado en un soporte, sin manipularlo", "Permitido"),
                  ("mientras conduces, escuchar música con auriculares", "Prohibido: 200 € y 3 puntos"),
                  ("mirar las redes sociales con el móvil en la mano en un atasco", "Prohibido: 200 € y 6 puntos"),
                  ("llamar por teléfono después de estacionar, con el motor apagado", "Permitido")])
    a = s[1]
    w = pick3(R, ["Prohibido: 200 € y 6 puntos", "Prohibido: 200 € y 3 puntos", "Permitido", "Prohibido: 50 € sin puntos", "Permitido solo en ciudad"], a)
    return item("Quieres %s. ¿Está permitido?" % s[0], a, w,
                "Sujetar el móvil con la mano está prohibido incluso parado en un semáforo: 200 € y 6 puntos. Los auriculares también están prohibidos (200 € y 3 puntos). "
                "El manos libres y el navegador fijado sin manipular están permitidos.")


def pausa(R, lv):
    d = R.choice([300, 400, 500, 600, 700, 800, 900])
    v = R.choice([90, 100, 110])
    h = d / v
    n = int(h // 2)
    if h % 2 == 0:
        n -= 1
    if n < 1:
        return None
    a = "Al menos %d" % n
    w = ["Al menos %d" % x for x in sorted({max(0, n - 1), n + 1, n + 2, 0}) if x != n]
    R.shuffle(w)
    return item("Tienes que recorrer %d km a una media de %d km/h. Si paras cada 2 horas, ¿cuántas paradas haces como mínimo?" % (d, v), a, w[:3],
                "Duración ≈ %d ÷ %d ≈ %s h de conducción. Una parada cada 2 horas: al menos %d %s." % (d, v, num(h), n, "parada" if n == 1 else "paradas"))


# ================================================================ ocupantes y usuarios vulnerables
OCU_QA = [
    ("¿Hasta qué estatura un niño debe usar un sistema de retención infantil (sillita o elevador)?", "Hasta 135 cm", ["Hasta 100 cm", "Hasta 120 cm", "Hasta 180 cm"],
     "Los menores de 135 cm deben usar un sistema de retención infantil homologado y adaptado a su talla y peso."),
    ("¿Dónde debe viajar, en general, un niño que mide menos de 135 cm?", "En los asientos traseros", ["En el asiento delantero", "En brazos de un adulto",
     "Donde quiera"], "Los menores de 135 cm viajan detrás, salvo excepciones (por ejemplo, si los asientos traseros están ocupados por otros niños)."),
    ("Llevas una sillita a contramarcha en el asiento delantero. ¿Qué debes hacer?", "Desactivar el airbag del acompañante", ["Activar el airbag",
     "Nada", "Llevar al niño en brazos"], "El airbag frontal golpearía la sillita a contramarcha: hay que desactivarlo."),
    ("¿Quién es responsable de que un menor lleve el sistema de retención?", "El conductor", ["El propio menor", "Nadie", "El dueño del coche, aunque no vaya"],
     "El conductor responde de que los menores usen el cinturón o el sistema de retención."),
    ("Un pasajero adulto no lleva el cinturón. ¿Quién es sancionado?", "El propio pasajero", ["El conductor, con 4 puntos", "Nadie", "El dueño del coche"],
     "Cada ocupante mayor de edad responde de llevar su cinturón."),
    ("¿Qué separación lateral dejas al adelantar a un ciclista?", "Al menos 1,5 m", ["Al menos 50 cm", "Al menos 1 m", "Ninguna, si toco el claxon"],
     "Al menos 1,5 m; si no es posible, se espera detrás."),
    ("¿Pueden circular los patinetes eléctricos por la acera?", "No", ["Sí, despacio", "Sí, si no hay peatones", "Sí, de noche"],
     "Los vehículos de movilidad personal no pueden circular por las aceras ni por las zonas peatonales."),
    ("¿Es obligatorio el casco para un ciclista adulto en una vía interurbana?", "Sí", ["No, nunca", "Solo de noche", "Solo si va por el arcén"],
     "En vías interurbanas el casco es obligatorio para los ciclistas; los menores de 16 años deben llevarlo también en ciudad."),
    ("¿Cómo abres la puerta del lado de la calzada para proteger a los ciclistas?", "Con la mano más alejada de la puerta, girándome para mirar atrás",
     ["De golpe, para salir rápido", "Con la mano más cercana, sin mirar", "Tocando antes el claxon"],
     "Abrir con la mano más alejada (apertura holandesa) obliga a girar el cuerpo y ver si llega un ciclista."),
    ("¿Cómo actúas ante una persona mayor que cruza despacio fuera del paso de peatones?", "Reduzco, me detengo si hace falta y la dejo cruzar",
     ["Toco el claxon para que se dé prisa", "Paso por detrás de ella sin frenar", "Le hago ráfagas con las luces"],
     "Los usuarios vulnerables no tienen carrocería: se reduce la velocidad y se les deja pasar."),
    ("¿Pueden los ciclistas circular en columna de a dos?", "Sí, pegados al lado derecho", ["No, nunca", "Solo en autopista", "Solo de noche"],
     "Los ciclistas pueden circular en columna de a dos, lo más a la derecha posible, salvo en tramos sin visibilidad o con mucho tráfico."),
]
OCU_TF = [
    "un niño de menos de [135|100|120|180] cm debe usar un sistema de retención infantil",
    "los niños de menos de 135 cm viajan, en general, en los asientos [traseros|delanteros|del conductor|que prefieran]",
    "con una sillita a contramarcha delante hay que [desactivar el airbag|activar el airbag|llevar al niño en brazos|bajar el asiento]",
    "no usar el cinturón o la sillita infantil se sanciona con [200 € y 4 puntos|100 € sin puntos|500 € y 6 puntos|1.000 € y 2 puntos]",
    "de los menores sin sistema de retención responde [el conductor|el propio menor|nadie|el dueño del coche]",
    "un pasajero adulto sin cinturón es sancionado [él mismo|a través del conductor|nunca|solo en autopista]",
    "al adelantar a un ciclista se deja una separación de al menos [1,5 m|50 cm|1 m|30 cm]",
    "los patinetes eléctricos [no pueden circular por las aceras|pueden circular por las aceras|pueden ir por la autopista|no necesitan frenos]",
    "en vías interurbanas, el casco del ciclista es [obligatorio|opcional|prohibido|solo para niños]",
    "la «apertura holandesa» consiste en abrir la puerta con la mano [más alejada|más cercana|izquierda siempre|derecha siempre]",
    ("un niño no debe viajar nunca en brazos de un adulto", "un niño puede viajar en brazos de un adulto en trayectos cortos"),
    ("los ciclistas pueden circular en columna de a dos", "los ciclistas deben circular siempre de uno en uno, incluso en vías amplias"),
]

KIDS = [(1, 75, "En una sillita a contramarcha"), (3, 95, "En una sillita con su propio arnés"), (6, 118, "En un elevador con respaldo"),
        (9, 130, "En un elevador, porque mide menos de 135 cm"), (12, 150, "Con el cinturón, como un adulto")]


def nino(R, lv):
    age, cm, how = R.choice(KIDS)
    if R.randrange(2) == 0:
        a = "No, en general debe ir detrás" if cm < 135 else "Sí, con el cinturón, porque mide más de 135 cm"
        w = [x for x in ["No, en general debe ir detrás", "Sí, con el cinturón, porque mide más de 135 cm", "Sí, en brazos de un adulto",
                         "Sí, siempre, a cualquier edad", "No, nunca, aunque mida 180 cm"] if x != a]
        R.shuffle(w)
        return item("Tu pasajero tiene %d %s y mide %d cm. Los asientos traseros están libres. ¿Puede ir en el asiento delantero?"
                    % (age, "año" if age == 1 else "años", cm), a, w[:3],
                    "Los menores de 135 cm deben viajar detrás con su sistema de retención, salvo excepciones (asientos traseros ocupados por otros niños, coche sin asientos traseros…). "
                    "Nunca en brazos.")
    a = how
    w = [x[2] for x in KIDS if x[2] != how] + ["En brazos de un adulto"]
    R.shuffle(w)
    return item("¿Cómo suele viajar en el coche un niño de %d %s que mide %d cm?" % (age, "año" if age == 1 else "años", cm), a, w[:3],
                "El sistema depende del peso y la talla: sillita a contramarcha para los más pequeños, después sillita con arnés y luego elevador hasta 135 cm.")


BELT = [("tú, el conductor, no llevas puesto el cinturón", "Yo, el conductor: 200 € y 4 puntos"),
        ("tu pasajero de 16 años no lleva el cinturón", "Yo, el conductor: multa"),
        ("tu pasajero de 30 años no lleva el cinturón", "El pasajero: multa"),
        ("tu hijo de 5 años viaja sin sillita", "Yo, el conductor: multa")]


def cinturon(R, lv):
    s, a = R.choice(BELT)
    w = [x for x in ["Yo, el conductor: 200 € y 4 puntos", "Yo, el conductor: multa", "El pasajero: multa", "Nadie, no es obligatorio"] if x != a]
    return item("En un control, %s. ¿Quién es sancionado?" % s, a, w,
                "Por los menores responde el conductor; un pasajero mayor de edad responde de su propio cinturón. Los 4 puntos se quitan al conductor por su propio cinturón.")


VUL = [("un ciclista va delante de ti en una carretera estrecha con línea continua y no ves lo que viene de frente", "Quedarme detrás hasta que pueda adelantarlo dejando 1,5 m"),
       ("una persona mayor empieza a cruzar despacio fuera del paso de peatones", "Reducir, detenerme si hace falta y dejarla cruzar"),
       ("un niño juega con una pelota en el borde de la acera", "Reducir la velocidad y estar preparado para frenar"),
       ("un jinete va por el borde de una carretera rural", "Reducir, no tocar el claxon y dejar mucho espacio al adelantar"),
       ("un patinete eléctrico llega por el carril bici a tu derecha mientras giras a la derecha", "Dejarle pasar antes de girar"),
       ("un rebaño de ovejas cruza la carretera", "Detenerme y esperar a que pase el rebaño")]


def vulnerables(R, lv):
    s, a = R.choice(VUL)
    w = pick3(R, [x[1] for x in VUL] + ["Tocar el claxon para que se aparte", "Pasar cerca, porque va por mi carril"], a)
    return item("%s. ¿Qué haces?" % (s[:1].upper() + s[1:]), a, w,
                "Los usuarios vulnerables (peatones, ciclistas, jinetes, niños) no tienen carrocería: se reduce la velocidad, se mantiene la distancia y se les deja pasar.")


TIME = ["", "Es la hora de salida del colegio.", "Es de noche.", "Llueve.", "Es sábado por la mañana, día de mercado.", "Vas con algo de prisa.", "Hace viento.",
        "Son las 8 de la mañana."]
VMP = [("un adulto circula en patinete eléctrico por la acera", "No, los patinetes no pueden ir por la acera"),
       ("un adulto circula en patinete eléctrico por el carril bici de la ciudad", "Sí, está permitido"),
       ("dos amigos suben juntos al mismo patinete eléctrico", "No, el patinete es para una sola persona"),
       ("un adulto empuja a mano el patinete por la acera", "Sí, está permitido"),
       ("un adulto circula en patinete eléctrico por una autovía", "No, los patinetes no pueden ir por vías interurbanas"),
       ("un adulto circula en patinete eléctrico mientras habla con el móvil en la mano", "No, está prohibido usar el móvil")]


def patinete(R, lv):
    s, a = R.choice(VMP)
    if a.startswith("Sí"):
        w = ["No, los patinetes no pueden ir por la acera", "No, el patinete es para una sola persona", "No, los patinetes no pueden ir por vías interurbanas"]
    else:
        w = ["Sí, está permitido", "Sí, si va despacio"] + [x[1] for x in VMP if x[1].startswith("No") and x[1] != a][:1]
    return item("En la ciudad, %s. ¿Está permitido?" % s, a, w[:3],
                "Patinete eléctrico: una sola persona, sin móvil en la mano, nunca por la acera ni por vías interurbanas; sí por calzadas urbanas y carriles bici.")


DOOR = [("abrir la puerta del lado de la calzada después de estacionar", "Mirar por el retrovisor y abrir con la mano más alejada, girándome"),
        ("hacer bajar a un niño", "Hacerlo bajar por el lado de la acera"),
        ("girar a la derecha mientras llega un ciclista por tu derecha", "Mirar el ángulo muerto y dejar pasar al ciclista"),
        ("pasar junto a un autobús escolar parado que deja bajar a niños", "Reducir mucho y esperar que algún niño cruce"),
        ("pasar ante un paso de peatones donde una persona espera", "Detenerme y dejarla cruzar")]


def puerta(R, lv):
    s, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Hacerlo deprisa para no molestar a nadie", "Tocar el claxon para avisar"], a)
    return item("Tienes que %s. ¿Qué haces?" % s, a, w, "Peatones, ciclistas y niños son vulnerables: mira antes de actuar, reduce la velocidad y déjales pasar.")


# ================================================================ alumbrado, emergencias y vehículo
VEH_QA = [
    ("¿Cuándo deben encenderse las luces de cruce?", "De noche, en túneles y cuando hay poca visibilidad", ["Solo en autopista", "Nunca de día",
     "Solo con nieve"], "Las luces de cruce se usan de noche, en los túneles y siempre que la visibilidad sea insuficiente, también de día."),
    ("¿Cuándo se usa la luz antiniebla trasera?", "Solo con niebla espesa, lluvia muy intensa o nieve que reducen mucho la visibilidad",
     ["Siempre que llueva", "De noche en autopista", "En los túneles iluminados"], "La antiniebla trasera deslumbra a los de detrás: solo en condiciones especialmente desfavorables."),
    ("¿Cuándo cambias de luces de carretera (largas) a luces de cruce?", "Cuando me cruzo con otro vehículo o circulo detrás de él", ["Solo en ciudad",
     "Nunca de noche", "Solo con lluvia"], "Se cambia a luces de cruce para no deslumbrar a quien viene de frente o va delante."),
    ("¿Qué haces si sufres aquaplaning?", "Suelto el acelerador y sujeto el volante firme y recto, sin frenar de golpe", ["Freno fuerte", "Acelero", "Doy un volantazo"],
     "Los neumáticos no tocan el asfalto: se suelta el acelerador y se mantiene el volante recto hasta que recuperan el agarre."),
    ("¿Cuál es la profundidad mínima legal del dibujo de los neumáticos?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"],
     "Por debajo de 1,6 mm el neumático está gastado y no evacúa el agua: hay que cambiarlo."),
    ("Desde el 1 de enero de 2026, ¿cómo se señaliza un vehículo inmovilizado en la vía?", "Con la baliza luminosa V-16 conectada", ["Con los dos triángulos",
     "Con un pañuelo blanco en la ventanilla", "Con el capó abierto"],
     "Desde 2026 la baliza V-16 conectada sustituye a los triángulos; se coloca en el techo sin salir del coche."),
    ("¿Qué significan las siglas PAS en un accidente?", "Proteger, Avisar y Socorrer", ["Parar, Ayudar y Salir", "Pedir Ayuda Siempre", "Proteger, Apagar y Salir"],
     "PAS: Proteger el lugar, Avisar a los servicios de emergencia y Socorrer a los heridos."),
    ("¿Qué número llamas en una emergencia en cualquier país de la Unión Europea?", "El 112", ["El 911", "El 091", "El 062"],
     "El 112 es el número único europeo de emergencias."),
    ("¿Debes quitar el casco a un motorista herido?", "No, salvo que sea imprescindible para que respire", ["Sí, siempre", "Sí, para que esté más cómodo",
     "Sí, antes de llamar al 112"], "Quitar el casco puede agravar una lesión de cuello; solo se hace si es imprescindible."),
    ("¿Cuándo debe pasar la primera ITV un turismo particular nuevo?", "A los 4 años", ["Al año", "A los 10 años", "Nunca"],
     "Turismos particulares: primera ITV a los 4 años, después cada 2 años hasta los 10 y luego cada año."),
    ("¿Cuándo debes ponerte el chaleco reflectante?", "Antes de salir del coche en una vía interurbana", ["Solo de noche", "Solo en ciudad", "Después de llamar al 112"],
     "El chaleco se pone antes de bajar del vehículo cuando se sale a la calzada o al arcén de una vía interurbana."),
]
VEH_TF = [
    "la profundidad mínima legal del dibujo de los neumáticos es de [1,6|0,5|3|5] mm",
    "desde 2026, un vehículo inmovilizado se señaliza con [la baliza V-16 conectada|dos triángulos|un pañuelo blanco|las luces largas]",
    "la baliza V-16 se coloca [en el techo, sin salir del coche|a 50 metros detrás|en el carril contrario|dentro del maletero]",
    "en los túneles es obligatorio llevar encendidas [las luces de cruce|las luces largas|solo las de posición|ninguna luz]",
    "la luz antiniebla trasera se usa con [niebla espesa, lluvia muy intensa o nieve|cualquier lluvia|cualquier noche|el sol de frente]",
    "el número único europeo de emergencias es el [112|911|091|062]",
    "PAS significa Proteger, Avisar y [Socorrer|Salir|Señalizar|Sujetar]",
    "un turismo particular nuevo pasa la primera ITV a los [4|2|1|10] años",
    "entre los 4 y los 10 años, un turismo particular pasa la ITV cada [2 años|año|5 años|6 meses]",
    "a partir de los 10 años, un turismo particular pasa la ITV cada [año|2 años|4 años|6 meses]",
    "en caso de aquaplaning se [suelta el acelerador|frena fuerte|acelera|da un volantazo]",
    "el chaleco reflectante se pone [antes de salir del coche|después de colocar la baliza a pie|solo de noche|solo en ciudad]",
    ("al casco de un motorista herido no se le quita salvo que sea imprescindible", "al motorista herido hay que quitarle siempre el casco"),
    ("las luces de cruce también se encienden de día si hay poca visibilidad", "las luces de cruce solo se encienden de noche"),
]

LUCES = [("Es de noche en una carretera sin iluminación y no viene nadie de frente", "Las luces de carretera (largas)"),
         ("Es de noche en una carretera y viene un coche de frente", "Las luces de cruce"),
         ("Una niebla espesa reduce la visibilidad a 40 m", "Las luces de cruce y las antiniebla delantera y trasera"),
         ("Llueve con fuerza de día en una carretera convencional, sin niebla", "Las luces de cruce"),
         ("De noche circulas detrás de otro coche fuera de poblado", "Las luces de cruce"),
         ("Entras en un túnel", "Las luces de cruce"),
         ("Es de noche en una avenida bien iluminada de la ciudad", "Las luces de cruce")]


def luces(R, lv):
    s, a = R.choice(LUCES)
    w = pick3(R, ["Las luces de carretera (largas)", "Las luces de cruce", "Las luces de cruce y las antiniebla delantera y trasera", "Solo la antiniebla trasera",
                  "Ninguna luz", "Las luces de emergencia"], a)
    return item("%s. ¿Qué luces enciendes?" % s, a, w,
                "Largas en vías sin iluminar cuando no deslumbras a nadie; de cruce al cruzarte o seguir a otro vehículo, en túneles, en poblado iluminado y con poca visibilidad; "
                "antiniebla trasera solo con niebla espesa, lluvia muy intensa o nieve.")


CALL = [("un coche ha empezado a arder", "El 112"), ("hay un herido grave que no responde", "El 112"),
        ("ves un accidente y el responsable se da a la fuga", "El 112"), ("estás de vacaciones en otro país europeo", "El 112")]
NOT = ["El 911", "El 900 100 100", "El 010", "El 116 000"]


def llamar(R, lv):
    k = R.randrange(2)
    if k == 0:
        s, a = R.choice(CALL)
        w = R.sample(NOT, 3)
        return item("En la carretera, %s. ¿A qué número llamas?" % s, a, w,
                    "El 112 es el número de emergencias en toda la Unión Europea; desde él se avisa a sanitarios, bomberos y policía.")
    info = R.choice([("dónde estás exactamente", "El lugar exacto (carretera, kilómetro y sentido)"), ("cuántos heridos hay", "El número de heridos y su estado"),
                     ("si hay peligro añadido", "Si hay fuego, mercancías peligrosas o personas atrapadas")])
    a = info[1]
    w = pick3(R, ["El lugar exacto (carretera, kilómetro y sentido)", "El número de heridos y su estado", "Si hay fuego, mercancías peligrosas o personas atrapadas",
                  "La marca de tu coche y su color", "Tu número de permiso de conducir"], a)
    return item("Llamas al 112 por un accidente. Te preguntan %s. ¿Qué información das?" % info[0], a, w,
                "Al avisar, di el lugar exacto, cuántos heridos hay y su estado, y si hay peligros añadidos. No cuelgues hasta que te lo digan.")


FASES = ["Proteger", "Avisar", "Socorrer"]
FASE_ACT = [("encender las luces de emergencia y colocar la baliza V-16", "Proteger"), ("llamar al 112", "Avisar"),
            ("colocar en posición lateral de seguridad a un herido inconsciente que respira", "Socorrer"),
            ("ponerte el chaleco antes de bajar del coche", "Proteger"), ("decir por teléfono el punto kilométrico y el número de heridos", "Avisar"),
            ("presionar una herida que sangra mucho", "Socorrer"), ("apagar el motor de los coches accidentados", "Proteger")]


def fases(R, lv):
    s, a = R.choice(FASE_ACT)
    w = [x for x in FASES if x != a] + ["Esperar"]
    return item("En un accidente debes %s. ¿A qué fase de la conducta PAS corresponde?" % s, a, w,
                "Proteger (evitar más accidentes), Avisar (llamar a emergencias con datos precisos), Socorrer (primeros auxilios).")


def baliza(R, lv):
    k = R.randrange(2)
    if k == 0:
        s = R.choice([("colocar la baliza V-16 en el techo sacando el brazo por la ventanilla", "Sí, así se usa la V-16"),
                      ("salir andando por el arcén a colocar dos triángulos a 50 m", "No, desde 2026 se usa la baliza V-16 conectada"),
                      ("encender las luces de emergencia y después colocar la V-16", "Sí, así se usa la V-16"),
                      ("dejar la V-16 en la guantera porque es de día", "No, la V-16 se coloca también de día")])
        a = s[1]
        w = [x for x in ["Sí, así se usa la V-16", "No, desde 2026 se usa la baliza V-16 conectada", "No, la V-16 se coloca también de día",
                         "Sí, pero solo de noche"] if x != a]
        return item("Tu coche se queda parado en el arcén de una carretera convencional. Decides %s. ¿Es correcto?" % s[0], a, w,
                    "Desde el 1 de enero de 2026 la señalización se hace con la baliza V-16 conectada, de día y de noche. Se coloca en el techo sin bajar del coche, lo que evita atropellos.")
    a = "Avisa automáticamente de tu posición a la DGT, que la muestra a otros conductores"
    w = ["Llama sola a la grúa de tu seguro", "Bloquea las puertas del coche", "Enciende las luces largas del coche"]
    return item("Además de dar luz, ¿qué hace la baliza V-16 conectada?", a, w,
                "La V-16 conectada envía su posición a la plataforma de la DGT para que se muestre en paneles y navegadores.")


def consumo(R, lv):
    c = R.choice([5, 6, 7, 8])
    d = R.choice([150, 200, 300, 400, 450, 600])
    p = R.choice([1.5, 1.6, 1.7])
    L = c * d / 100
    if R.random() < 0.5:
        r = opts_m(R, L, [L * 2, L / 2, c * d / 10, L + 5], "litros")
        if not r:
            return None
        return item("Tu coche consume %d litros cada 100 km. ¿Cuántos litros necesitas para %d km?" % (c, d), r[0], r[1],
                    "%d × %d ÷ 100 = %s litros." % (c, d, num(L)))
    cost = round(L * p, 2)
    ws = [x for x in dict.fromkeys(round(c_, 2) for c_ in [cost * 2, cost / 2, cost + 10, L, cost * 1.5]) if abs(x - cost) > 0.5]
    R.shuffle(ws)
    return item("Tu coche consume %d litros cada 100 km y el combustible cuesta %s € el litro. ¿Cuánto cuesta un viaje de %d km?" % (c, n2(p), d),
                n2(cost) + " €", [n2(x) + " €" for x in ws[:3]], "%d × %d ÷ 100 = %s litros; × %s € = %s €." % (c, d, num(L), n2(p), n2(cost)))


def neumaticos(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0])
    ok = mm >= 1.6
    a = "No, el neumático sigue por encima del mínimo" if ok else "Sí, está por debajo del mínimo de 1,6 mm"
    w = [x for x in ["No, el neumático sigue por encima del mínimo", "Sí, está por debajo del mínimo de 1,6 mm", "No, el mínimo es 0,5 mm", "Sí, el mínimo es 5 mm"] if x != a]
    return item("El dibujo de tu neumático mide %s mm. ¿Estás obligado por ley a cambiarlo?" % num(mm), a, w,
                "La ley exige al menos 1,6 mm. Pero el agarre en mojado baja mucho antes: conviene cambiarlos hacia los 3 mm.")


def itv(R, lv):
    y = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15])
    if y < 4:
        nxt = 4
    elif y < 10:
        nxt = y + 2 if y % 2 == 0 else y + 1
    else:
        nxt = y + 1
    a = "Cuando el coche tenga %d años" % nxt
    w = ["Cuando el coche tenga %d años" % x for x in sorted({nxt + 1, nxt + 2, max(y + 1, nxt - 1), 10, 14}) if x != nxt and x > y]
    w = [x for x in dict.fromkeys(w)]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Tu turismo particular, comprado nuevo, tiene %d %s y nunca se ha saltado una ITV. ¿Cuándo le toca la próxima?" % (y, "año" if y == 1 else "años"),
                a, w[:3], "Primera ITV a los 4 años, después cada 2 años hasta los 10 (4, 6, 8, 10) y luego cada año.")


UNITS = [
    U("permiso-por-puntos", 1, "Permiso por puntos: noveles, bonificaciones, multas y vigencia", "Permiso por puntos",
      "Test DGT permiso B: permiso por puntos, 8 puntos del novel, 12 y 15 puntos, puntos por infracción, multas, pago con descuento, pérdida de vigencia y renovación. 1000 preguntas.",
      "Novel 8, general 12, máximo 15 puntos", "Puntos del novel y del conductor con experiencia, bonificaciones, puntos por infracción, descuento del 50 %, pérdida de vigencia y validez.",
      "Permiso por puntos, sanciones, recuperación de puntos y vigencia del permiso",
      ["El <b>novel</b> empieza con <b>8 puntos</b> y pasa a <b>12</b> si en 2 años no pierde ninguno. Con 3 años sin infracciones se llega a 14, y luego a <b>15</b> (máximo).",
       "Ejemplos: móvil en la mano <b>6 puntos</b>; cinturón, semáforo en rojo o STOP <b>4 puntos</b>; auriculares <b>3 puntos</b>.",
       "Pagar en 20 días reduce la multa a la <b>mitad</b>, pero los puntos se pierden igual. Con 0 puntos el permiso pierde su vigencia."],
      [("Tienes 12 puntos. Te saltas un semáforo en rojo y, otro día, conduces con el móvil en la mano. ¿Cuántos puntos te quedan?",
        ["Semáforo en rojo: 4 puntos", "Móvil en la mano: 6 puntos", "12 − 10 = 2"], "2 puntos")],
      ["Pensar que el novel tiene 12 puntos desde el primer día.", "Creer que pagar la multa con descuento evita perder puntos.", "Olvidar renovar el permiso cada 10 años."],
      [("¿Cómo se recuperan los puntos sin hacer cursos?", "Si pasan 2 años sin infracciones que quiten puntos, se recupera el saldo inicial; después llegan las bonificaciones."),
       ("¿Cuántos puntos devuelve un curso?", "El curso de sensibilización parcial devuelve hasta 6 puntos, una vez cada 2 años.")],
      dict(qa=PER_QA, tf=PER_TF, topic="el permiso por puntos"),
      [(16, ctx(puntos, GENL)), (12, ctx(multa, GENL)), (18, ctx(puntos_sum, GENL)), (10, ctx(bonus, GENL)), (8, ctx(vigencia, GENL)), (8, ctx(sin_puntos, GENL))]),
    U("alcohol-drogas-y-distracciones", 2, "Alcohol, drogas, móvil y cansancio al volante", "Alcohol y distracciones",
      "Test DGT permiso B: tasas de alcohol (0,25 y 0,15 mg/l), sanciones y delito, drogas, móvil y auriculares, cansancio y descansos. 1000 preguntas con respuestas.",
      "General 0,25 mg/l, novel 0,15 mg/l en aire", "Tasas de alcohol en sangre y en aire, cálculo aproximado, sanciones y delito, drogas, móvil, auriculares y descansos cada 2 horas.",
      "Alcohol, drogas, distracciones y fatiga en la conducción",
      ["Tasa máxima: <b>0,5 g/l</b> en sangre o <b>0,25 mg/l</b> en aire; noveles (2 primeros años) y profesionales: <b>0,3 g/l</b> o <b>0,15 mg/l</b>.",
       "Hasta el doble del límite: <b>500 € y 4 puntos</b>; más del doble: <b>1.000 € y 6 puntos</b>; más de <b>0,60 mg/l</b>: delito. Drogas: 1.000 € y 6 puntos.",
       "El móvil en la mano está prohibido incluso parado en un semáforo: <b>200 € y 6 puntos</b>. Descansa cada 2 horas o 200 km."],
      [("Tomas 3 consumiciones. Contando 0,2 g/l por consumición y 0,15 g/l eliminados cada hora, ¿cuántas horas tardas en bajar de 0,5 g/l?",
        ["3 × 0,2 = 0,6 g/l", "Tras 1 hora: 0,6 − 0,15 = 0,45 g/l"], "Aproximadamente 1 hora (es solo una estimación)")],
      ["Creer que un café o una ducha eliminan el alcohol.", "Coger el móvil «solo un segundo» en un semáforo.", "Seguir conduciendo con sueño bajando la ventanilla."],
      [("¿Cuánto hay que esperar después de beber?", "No hay una regla segura: la eliminación cambia de una persona a otra. Lo más seguro es no beber si vas a conducir."),
       ("¿Puedo usar el navegador del móvil?", "Sí, si está fijado en un soporte y no lo manipulas mientras conduces.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="el alcohol y las distracciones"),
      [(22, ctx(tasa, GENP)), (16, ctx(sancion, GENP)), (16, ctx(movil, GEN)), (10, ctx(pausa, GEN))]),
    U("ocupantes-y-usuarios-vulnerables", 3, "Ocupantes, niños y usuarios vulnerables", "Ocupantes y usuarios vulnerables",
      "Test DGT permiso B: cinturón, sistemas de retención infantil (135 cm), asientos traseros, airbag, ciclistas, peatones, patinetes eléctricos y apertura de puertas. 1000 preguntas.",
      "Menos de 135 cm: sillita y asiento trasero", "Cinturón y responsables de la sanción, sistemas de retención infantil, airbag, ciclistas a 1,5 m, peatones, patinetes y apertura holandesa.",
      "Uso del cinturón y de los sistemas de retención infantil; comportamiento con peatones, ciclistas y vehículos de movilidad personal",
      ["Los menores de <b>135 cm</b> usan un sistema de retención infantil y viajan, en general, en los <b>asientos traseros</b>.",
       "Con una sillita a contramarcha delante, hay que <b>desactivar el airbag</b>. Nunca se lleva a un niño en brazos.",
       "Ciclistas: <b>1,5 m</b> al adelantar. Patinetes eléctricos: nunca por la acera. Abre la puerta con la mano más alejada."],
      [("Tu pasajero de 17 años no lleva el cinturón. ¿Quién es sancionado?", ["Es menor de edad", "Responde el conductor"], "El conductor")],
      ["Llevar a un niño de 120 cm delante porque «el viaje es corto».", "Poner una sillita a contramarcha delante con el airbag activado.", "Abrir la puerta sin mirar si viene un ciclista."],
      [("¿Un niño puede viajar en brazos de un adulto?", "No, nunca: en un choque el adulto no puede sujetarlo."),
       ("¿Cuándo puede ir un niño de menos de 135 cm delante?", "Solo en casos excepcionales, por ejemplo si los asientos traseros están ocupados por otros niños o el coche no tiene asientos traseros.")],
      dict(qa=OCU_QA, tf=OCU_TF, topic="los ocupantes y los usuarios vulnerables"),
      [(16, ctx(ctx(nino, GEN), TIME)), (10, ctx(ctx(cinturon, GEN), TIME)), (18, ctx(ctx(vulnerables, GEN), TIME)), (10, ctx(ctx(lateral, GEN), TIME)),
       (10, ctx(patinete, TIME)), (10, ctx(ctx(puerta, GEN), TIME))]),
    U("alumbrado-emergencias-y-vehiculo", 4, "Alumbrado, emergencias, baliza V-16 y mantenimiento del vehículo", "Alumbrado, emergencias y vehículo",
      "Test DGT permiso B: luces de cruce y de carretera, antiniebla, aquaplaning, baliza V-16, conducta PAS, 112, neumáticos, ITV y consumo. 1000 preguntas con respuestas.",
      "Proteger, Avisar, Socorrer y la baliza V-16", "Qué luces usar, aquaplaning, actuación PAS y llamada al 112, baliza V-16 desde 2026, chaleco, neumáticos de 1,6 mm, ITV y consumo.",
      "Alumbrado, actuación en caso de accidente o avería y mantenimiento del vehículo",
      ["Luces de <b>cruce</b> de noche, en túneles y con poca visibilidad; <b>largas</b> sin iluminación y sin deslumbrar; antiniebla trasera solo con niebla espesa o lluvia muy intensa.",
       "Accidente: <b>PAS</b> (Proteger, Avisar al <b>112</b>, Socorrer). Desde 2026 se señaliza con la <b>baliza V-16</b> conectada, en el techo y sin salir del coche.",
       "Neumáticos: al menos <b>1,6 mm</b>. ITV de un turismo: a los 4 años, luego cada 2 años hasta los 10 y después cada año."],
      [("Tu coche consume 6 litros cada 100 km. ¿Cuántos litros necesitas para 350 km?", ["6 × 350 ÷ 100"], "21 litros")],
      ["Dejar encendida la antiniebla trasera con lluvia ligera.", "Salir a la calzada sin el chaleco reflectante.", "Seguir usando los triángulos en lugar de la baliza V-16."],
      [("¿Tengo que salir del coche para poner la baliza V-16?", "No: se coloca en el techo sacando el brazo por la ventanilla, y así se evita el riesgo de atropello."),
       ("¿Qué datos doy al llamar al 112?", "El lugar exacto (carretera, kilómetro y sentido), el número de heridos y su estado, y si hay peligros añadidos.")],
      dict(qa=VEH_QA, tf=VEH_TF, topic="el alumbrado y las emergencias"),
      [(14, ctx(luces, GEN)), (10, ctx(llamar, GEN)), (10, ctx(fases, GEN)), (10, ctx(baliza, GEN)), (12, ctx(consumo, GEN)), (8, ctx(neumaticos, GEN)), (8, ctx(itv, GEN))]),
]
