# -*- coding: utf-8 -*-
"""CCSE, tarea 5: sociedad española (drv.py es-ccse sociedad-espanola)."""
import drv
import es_cit_c as C
from sci_common import item
from es_ccse_d1 import NAMES, CHICOS, MESES


def U(*a, **k):
    return drv.U("es-ccse", *a, **k)


def eur(x):
    s = ("%.2f" % x).replace(".", ",")
    ent, dec = s.split(",")
    if len(ent) > 3:
        ent = ent[:-3] + "." + ent[-3:]
    return ("%s,%s €" % (ent, dec)) if dec != "00" else ("%s €" % ent)


# ================================================================ 11. Trabajo, impuestos y Seguridad Social
TRAB = [
    ("el contrato indefinido", "el contrato de trabajo sin fecha de finalización"),
    ("el contrato temporal", "el contrato de trabajo para una necesidad concreta y por un tiempo limitado"),
    ("el salario mínimo interprofesional", "la cantidad mínima que debe cobrar cualquier trabajador"),
    ("la nómina", "el documento mensual que detalla el salario y los descuentos"),
    ("las pagas extraordinarias", "las dos pagas adicionales al año, normalmente en verano y en Navidad"),
    ("el convenio colectivo", "el acuerdo entre sindicatos y empresas sobre condiciones de trabajo"),
    ("el SEPE", "el servicio público estatal que gestiona las prestaciones por desempleo"),
    ("la Seguridad Social", "el sistema que cubre la salud, la jubilación y otras prestaciones"),
    ("la Inspección de Trabajo", "el organismo que vigila que las empresas cumplan las leyes laborales"),
    ("la Agencia Tributaria", "el organismo que gestiona los impuestos del Estado"),
    ("el autónomo", "la persona que trabaja por cuenta propia"),
    ("el finiquito", "el pago que recibe el trabajador al terminar la relación laboral"),
]
IMP = [
    ("el IRPF", "el impuesto sobre la renta de las personas físicas"),
    ("el IVA", "el impuesto que se paga al comprar productos y servicios"),
    ("el IBI", "el impuesto municipal sobre los inmuebles, como una vivienda"),
    ("la declaración de la renta", "el trámite anual para calcular el IRPF, normalmente de abril a junio"),
    ("la retención", "la parte del salario que la empresa adelanta a Hacienda cada mes"),
    ("el impuesto de circulación", "el impuesto municipal por tener un vehículo"),
]
G_LAB = {
    "un derecho del trabajador": ["cobrar al menos el salario mínimo", "tener vacaciones pagadas", "hacer huelga", "afiliarse a un sindicato",
                                  "recibir una nómina", "trabajar en condiciones de seguridad"],
    "una obligación del trabajador": ["cumplir el horario de trabajo", "seguir las normas de seguridad", "avisar a la empresa si se pone enfermo",
                                      "realizar las tareas acordadas", "presentar la baja médica a tiempo"],
}
TR_QA = [
    ("¿Cuál es la duración máxima de la jornada ordinaria de trabajo?", "40 horas semanales de promedio en cómputo anual", ["35 horas semanales",
     "50 horas semanales", "60 horas semanales"], "El convenio colectivo puede fijar menos horas."),
    ("¿Cuántos días de vacaciones pagadas tiene como mínimo un trabajador al año?", "30 días naturales", ["15 días naturales", "10 días laborables", "60 días naturales"],
     "No se pueden cambiar por dinero, salvo al terminar el contrato."),
    ("¿Cuántas pagas extraordinarias hay al año, en general?", "Dos", ["Una", "Cuatro", "Ninguna"], "Normalmente en verano y en Navidad, aunque pueden prorratearse."),
    ("¿A partir de qué edad se puede trabajar en España?", "A partir de los 16 años", ["A partir de los 14 años", "A partir de los 18 años", "A partir de los 12 años"],
     "Los menores de 18 años tienen limitaciones, por ejemplo no pueden hacer horas extra."),
    ("¿Qué organismo gestiona la prestación por desempleo?", "El SEPE", ["La Agencia Tributaria", "El ayuntamiento", "La Guardia Civil"],
     "La prestación por desempleo se conoce popularmente como «el paro»."),
    ("¿Cuál es el tipo general del IVA en España?", "El 21 %", ["El 10 %", "El 4 %", "El 30 %"], "Hay tipos reducidos del 10 % y superreducidos del 4 %."),
    ("¿Cuándo se presenta normalmente la declaración de la renta?", "Entre abril y junio", ["En enero", "En diciembre", "En agosto"],
     "Se presenta a la Agencia Tributaria, sobre todo por internet."),
    ("¿Quién vigila que las empresas cumplan las leyes laborales?", "La Inspección de Trabajo", ["El Defensor del Pueblo", "El Tribunal Constitucional",
     "El ayuntamiento"], "Cualquier persona puede presentar una denuncia."),
    ("¿Qué es un trabajador autónomo?", "Una persona que trabaja por cuenta propia", ["Un trabajador de la Administración", "Un trabajador sin contrato",
     "Un trabajador menor de edad"], "Debe darse de alta en la Seguridad Social y en Hacienda."),
    ("¿Qué documento detalla cada mes el salario y los descuentos?", "La nómina", ["El finiquito", "El padrón", "El contrato de alquiler"],
     "En ella aparecen las cotizaciones y la retención del IRPF."),
]
TR_TF = [
    "la jornada máxima ordinaria es de [40|35|50|60] horas semanales de promedio",
    "las vacaciones mínimas son [30|15|20|45] días naturales al año",
    "en España se puede trabajar a partir de los [16|14|18|12] años",
    "el tipo general del IVA es del [21|10|4|16] %",
    "la prestación por desempleo la gestiona [el SEPE|la Agencia Tributaria|el ayuntamiento|la DGT]",
    "la declaración de la renta se presenta normalmente entre [abril y junio|enero y marzo|julio y septiembre|octubre y diciembre]",
    "en general hay [dos|una|tres|cuatro] pagas extraordinarias al año",
    ("Un trabajador tiene derecho a cobrar al menos el salario mínimo.", "Una empresa puede pagar menos del salario mínimo a los extranjeros."),
    ("Las vacaciones no se pueden cambiar por dinero mientras dura el contrato.", "Las vacaciones siempre se pueden cambiar por dinero."),
    ("Los autónomos deben darse de alta en la Seguridad Social.", "Los autónomos no tienen que pagar ninguna cotización."),
    ("La Agencia Tributaria gestiona los impuestos del Estado.", "La Agencia Tributaria gestiona el padrón municipal."),
]


def iva_maker(R, lv):
    tipo, prod = R.choice([(21, "una televisión"), (21, "un teléfono móvil"), (21, "una chaqueta"), (21, "una reparación del coche"), (10, "una comida en un restaurante"),
                           (10, "una noche de hotel"), (10, "un billete de autobús"), (4, "una barra de pan"), (4, "un libro en papel"), (4, "un medicamento")])
    base = R.randrange(10, 900, 5) if tipo > 4 else R.randrange(2, 60)
    iva = base * tipo / 100.0
    tot = base + iva
    if R.random() < 0.5:
        q = "El precio de %s sin IVA es de %s. Con un IVA del %d %%, ¿cuánto se paga en total?" % (prod, eur(base), tipo)
        a = eur(tot)
        w = [eur(base + base * t / 100.0) for t in (4, 10, 21) if t != tipo] + [eur(base * (1 - tipo / 100.0))]
        e = "%s + %d %% de IVA (%s) = %s." % (eur(base), tipo, eur(iva), a)
    else:
        q = "El precio de %s sin IVA es de %s. ¿Cuánto IVA se paga, con un tipo del %d %%?" % (prod, eur(base), tipo)
        a = eur(iva)
        w = [eur(base * t / 100.0) for t in (4, 10, 21) if t != tipo] + [eur(tot)]
        e = "%s × %d %% = %s." % (eur(base), tipo, a)
    return item(q, a, w[:3], e)


def vac_maker(R, lv):
    n = R.choice(CHICOS)
    m = R.randint(2, 11)
    d = m * 2.5
    f = lambda x: ("%.1f" % x).replace(".0", "").replace(".", ",")
    q = "%s empezó a trabajar el 1 de %s y tiene un contrato de %d meses. ¿Cuántos días naturales de vacaciones le corresponden, como mínimo?" % (n, MESES[R.randint(0, 11)], m)
    w = []
    for x in (m * 2, 30, m * 3, d + 5, d - 5, m + 2):
        if f(x) != f(d) and f(x) not in w:
            w.append(f(x))
    return item(q, "%s días" % f(d), ["%s días" % x for x in w[:3]], "30 días por año son 2,5 días por mes: %d × 2,5 = %s días." % (m, f(d)))


def horas_maker(R, lv):
    n = R.choice(NAMES)
    h = R.randint(41, 50)
    q = "En la empresa de %s, la jornada pactada es de 40 horas semanales y esta semana ha trabajado %d horas. ¿Cuántas horas extraordinarias ha hecho?" % (n, h)
    a = h - 40
    return item(q, ("%d horas" % a) if a > 1 else "1 hora", ["%d horas" % x for x in (a + 5, a + 2, h)], "%d − 40 = %d." % (h, a))


# ================================================================ 12. Educación y sanidad
ETAPA = [
    ("la Educación Infantil", "de 0 a 6 años, no obligatoria"), ("la Educación Primaria", "de 6 a 12 años, obligatoria"),
    ("la ESO", "de 12 a 16 años, obligatoria"), ("el Bachillerato", "de 16 a 18 años, no obligatorio"),
    ("la Formación Profesional", "estudios para aprender un oficio"), ("la universidad", "estudios superiores de grado, máster y doctorado"),
    ("la prueba de acceso a la universidad", "el examen que se hace al terminar el Bachillerato"),
]
SAN = [
    ("la tarjeta sanitaria individual", "la tarjeta que da acceso a la sanidad pública"),
    ("el centro de salud", "el lugar donde te atiende tu médico de familia"),
    ("el médico de familia", "el médico que te atiende habitualmente en el centro de salud"),
    ("las urgencias del hospital", "el servicio para los problemas de salud graves e inmediatos"),
    ("la farmacia de guardia", "la farmacia abierta por la noche y en días festivos"),
    ("el pediatra", "el médico de los niños"),
    ("la receta electrónica", "la receta del médico que se guarda en la tarjeta sanitaria"),
    ("la baja médica", "el documento que acredita que no puedes trabajar por enfermedad"),
]
G_EDU = {
    "una etapa obligatoria de la enseñanza": ["la Educación Primaria", "la ESO"],
    "una etapa NO obligatoria de la enseñanza": ["la Educación Infantil", "el Bachillerato", "la Formación Profesional", "la universidad"],
    "un servicio de la sanidad pública": ["la atención en el centro de salud", "las urgencias del hospital", "la vacunación infantil", "la atención del pediatra",
                                          "las revisiones durante el embarazo"],
}
ES_QA = [
    ("¿Qué etapas de la enseñanza son obligatorias en España?", "La Educación Primaria y la ESO", ["El Bachillerato y la universidad",
     "Solo la Educación Infantil", "La Formación Profesional"], "La enseñanza obligatoria va de los 6 a los 16 años."),
    ("¿Qué significa ESO?", "Educación Secundaria Obligatoria", ["Escuela Superior Oficial", "Estudios Sociales Obligatorios", "Enseñanza Superior Optativa"],
     "Dura cuatro cursos, de los 12 a los 16 años."),
    ("¿Qué documento necesitas para usar la sanidad pública?", "La tarjeta sanitaria individual", ["El carné de conducir", "La tarjeta del banco",
     "El pasaporte"], "Se pide en el centro de salud o en la administración sanitaria de tu comunidad."),
    ("¿Quién gestiona la sanidad pública en tu región?", "La comunidad autónoma", ["El ayuntamiento", "La Unión Europea", "El SEPE"],
     "Cada comunidad tiene su servicio de salud."),
    ("¿Adónde vas normalmente si te encuentras mal y no es urgente?", "Al centro de salud, con cita previa", ["A urgencias del hospital", "A la comisaría",
     "Al ayuntamiento"], "Las urgencias son para los casos graves."),
    ("¿Cuántos cursos tiene la Educación Primaria?", "Seis", ["Cuatro", "Dos", "Ocho"], "Va de los 6 a los 12 años."),
    ("¿Cuántos cursos tiene el Bachillerato?", "Dos", ["Cuatro", "Seis", "Uno"], "Va normalmente de los 16 a los 18 años."),
    ("¿Es gratuita la enseñanza obligatoria en los centros públicos?", "Sí", ["No, hay que pagar matrícula", "Solo para los españoles", "Solo en Primaria"],
     "Los libros y el comedor pueden tener coste, con ayudas."),
    ("¿Qué farmacia está abierta por la noche y los festivos?", "La farmacia de guardia", ["La farmacia del hospital privado", "Ninguna farmacia",
     "La farmacia del ayuntamiento"], "En las farmacias cerradas se indica cuál está de guardia."),
    ("¿Qué médico atiende a los niños en el centro de salud?", "El pediatra", ["El dentista", "El oculista", "El cirujano"], "Las vacunas infantiles son gratuitas."),
]
ES_TF = [
    "la Educación Primaria va de los [6 a los 12|3 a los 6|12 a los 16|16 a los 18] años",
    "la ESO va de los [12 a los 16|6 a los 12|16 a los 18|3 a los 6] años",
    "el Bachillerato tiene [dos|cuatro|seis|tres] cursos",
    "la Educación Primaria tiene [seis|cuatro|dos|ocho] cursos",
    "la sanidad pública la gestionan sobre todo [las comunidades autónomas|los ayuntamientos|las empresas privadas|las diputaciones]",
    "para usar la sanidad pública se necesita [la tarjeta sanitaria|el carné de conducir|la tarjeta del banco|el libro de familia]",
    ("La enseñanza obligatoria es gratuita en los centros públicos.", "Hay que pagar para ir a un colegio público de Primaria."),
    ("La Educación Infantil no es obligatoria.", "La Educación Infantil es obligatoria desde los dos años."),
    ("Las urgencias del hospital son para problemas graves.", "Hay que ir a urgencias para pedir una receta normal."),
    ("Los niños tienen derecho a las vacunas del calendario oficial.", "Las vacunas infantiles solo se ponen en clínicas privadas."),
]


def etapa_maker(R, lv):
    n = R.choice(NAMES)
    a = R.randint(3, 17)
    if a < 6:
        r = "En Educación Infantil"
    elif a < 12:
        r = "En Educación Primaria"
    elif a < 16:
        r = "En la ESO"
    else:
        r = "En Bachillerato o Formación Profesional"
    opts = ["En Educación Infantil", "En Educación Primaria", "En la ESO", "En Bachillerato o Formación Profesional"]
    q = "La hija de %s cumple %d años en septiembre, al empezar el curso, y sigue un curso normal. ¿En qué etapa está?" % (n, a)
    return item(q, r, [x for x in opts if x != r], "Infantil 0-6, Primaria 6-12, ESO 12-16, Bachillerato 16-18.")


CURSOS = [(6, "1.º de Primaria"), (7, "2.º de Primaria"), (8, "3.º de Primaria"), (9, "4.º de Primaria"), (10, "5.º de Primaria"), (11, "6.º de Primaria"),
          (12, "1.º de ESO"), (13, "2.º de ESO"), (14, "3.º de ESO"), (15, "4.º de ESO"), (16, "1.º de Bachillerato"), (17, "2.º de Bachillerato")]


def curso_maker(R, lv):
    n = R.choice(CHICOS)
    i = R.randrange(len(CURSOS))
    a, c = CURSOS[i]
    w = sorted([CURSOS[j][1] for j in (i - 3, i - 2, i - 1, i + 1, i + 2, i + 3) if 0 <= j < len(CURSOS)], key=lambda t: abs(len(t) - len(c)) + R.random() * 6)
    q = "%s cumple %d años en el año en que empieza el curso y nunca ha repetido. ¿En qué curso está?" % (n, a)
    return item(q, c, w[:3], "Se empieza 1.º de Primaria el año en que se cumplen 6 años; con %d años se está en %s." % (a, c))


def fin_maker(R, lv):
    y = R.randint(2024, 2050)
    k = R.choice(["p", "e", "b"])
    if k == "p":
        a, q = y + 6, "Una niña empieza 1.º de Primaria en septiembre de %d y no repite ningún curso. ¿En qué año termina la Primaria?" % y
        e = "Primaria tiene seis cursos: termina en junio de %d." % a
    elif k == "e":
        a, q = y + 10, "Un niño empieza 1.º de Primaria en septiembre de %d y no repite ningún curso. ¿En qué año termina la ESO?" % y
        e = "Seis cursos de Primaria y cuatro de ESO: termina en junio de %d." % a
    else:
        a, q = y + 2, "Una alumna empieza 1.º de Bachillerato en septiembre de %d y no repite. ¿En qué año termina el Bachillerato?" % y
        e = "El Bachillerato tiene dos cursos: termina en junio de %d." % a
    return item(q, "En %d" % a, ["En %d" % x for x in (a - 1, a + 1, a + 2)], e)


SC_SAN = [
    ("Tienes un poco de fiebre y tos desde hace dos días.", "Al centro de salud, con cita"),
    ("Una persona sufre un fuerte dolor en el pecho y le cuesta respirar.", "Al 112"),
    ("Necesitas un medicamento un domingo por la noche.", "A la farmacia de guardia"),
    ("Te has hecho un corte muy profundo y no deja de sangrar.", "A urgencias del hospital"),
    ("Necesitas renovar la receta de un tratamiento habitual.", "Al centro de salud, con cita"),
    ("A tu hijo le toca una vacuna del calendario infantil.", "Al centro de salud, con cita"),
    ("Un vecino se ha desmayado y no responde.", "Al 112"),
    ("Necesitas una baja médica porque estás enfermo y no puedes trabajar.", "Al centro de salud, con cita"),
]
SC_SAN_OPTS = ["Al centro de salud, con cita", "Al 112", "A la farmacia de guardia", "A urgencias del hospital", "Al ayuntamiento"]


def desist_maker(R, lv):
    y = R.randint(2026, 2050)
    m = R.randint(1, 12)
    k = (m - 1 + 6) % 12
    ya = y + (m - 1 + 6) // 12
    q = "Firmaste un contrato de alquiler de vivienda el 1 de %s de %d. ¿Desde cuándo puedes dejar la vivienda antes de terminar el contrato, avisando con 30 días?" % (
        MESES[m - 1], y)
    a = "Desde el 1 de %s de %d" % (MESES[k], ya)
    w = []
    for d in (1, 3, 12):
        kk = (m - 1 + d) % 12
        yy = y + (m - 1 + d) // 12
        w.append("Desde el 1 de %s de %d" % (MESES[kk], yy))
    return item(q, a, w, "El inquilino puede desistir cuando han pasado al menos seis meses, avisando con 30 días de antelación.")


# ================================================================ 13. Vivienda y trámites
VIV = [
    ("el contrato de arrendamiento", "el contrato de alquiler de una vivienda"),
    ("la fianza", "el dinero que entrega el inquilino al firmar, un mes de renta en una vivienda"),
    ("el inquilino", "la persona que vive de alquiler"),
    ("el casero o arrendador", "el propietario que alquila la vivienda"),
    ("la comunidad de propietarios", "el conjunto de vecinos propietarios de un edificio"),
    ("la cédula de habitabilidad", "el documento que acredita que una vivienda cumple las condiciones para vivir en ella"),
    ("el empadronamiento", "la inscripción en el padrón del municipio donde vives"),
    ("el NIE", "el número de identidad de extranjero"),
    ("la TIE", "la tarjeta de identidad de extranjero"),
    ("el certificado digital", "el documento electrónico para hacer trámites por internet"),
    ("la cita previa", "la reserva de día y hora para hacer un trámite"),
    ("el libro de familia", "el documento donde constan el matrimonio y los hijos"),
]
SC_TRAM = [
    ("Quieres inscribirte como vecino en tu nuevo municipio.", "Al ayuntamiento"),
    ("Quieres renovar tu tarjeta de residencia.", "A la Oficina de Extranjería o a la comisaría"),
    ("Quieres pedir la tarjeta sanitaria.", "Al centro de salud"),
    ("Quieres inscribir el nacimiento de tu hijo.", "Al Registro Civil"),
    ("Quieres pedir la prestación por desempleo.", "Al SEPE"),
    ("Quieres presentar la declaración de la renta.", "A la Agencia Tributaria"),
    ("Quieres casarte por lo civil.", "Al Registro Civil, al ayuntamiento o a un notario"),
    ("Quieres matricular a tu hijo en un colegio público.", "Al colegio o a la consejería de educación"),
]
SC_TRAM_OPTS = ["Al ayuntamiento", "A la Oficina de Extranjería o a la comisaría", "Al centro de salud", "Al Registro Civil", "Al SEPE", "A la Agencia Tributaria",
                "Al Registro Civil, al ayuntamiento o a un notario", "Al colegio o a la consejería de educación"]
G_CIV = {
    "una norma de convivencia en una comunidad de vecinos": ["no hacer ruido de noche", "sacar la basura a la hora indicada", "cuidar las zonas comunes",
                                                              "respetar las normas de la comunidad", "pagar la cuota de la comunidad"],
    "una conducta que puede ser multada": ["tirar basura a la calle", "no recoger los excrementos del perro", "hacer ruido de madrugada", "fumar en un bar",
                                           "aparcar en una plaza reservada a personas con discapacidad"],
}
G_GASTO = {
    "un gasto que normalmente paga el inquilino": ["la factura de la luz", "la factura del agua", "el gas de la vivienda", "internet en casa",
                                                   "las pequeñas reparaciones por el uso diario", "una bombilla fundida"],
    "un gasto que normalmente paga el propietario": ["el IBI", "las reparaciones necesarias de la vivienda", "la derrama de la comunidad para arreglar el tejado",
                                                     "el seguro del edificio", "el cambio de una caldera que se ha estropeado por viejo"],
}
G_DOC = {
    "un documento de identidad o de residencia": ["el DNI", "el pasaporte", "la TIE", "el certificado de registro de ciudadano de la Unión"],
    "un documento relacionado con la vivienda": ["el contrato de alquiler", "la cédula de habitabilidad", "el recibo del IBI", "el certificado energético",
                                                 "el volante de empadronamiento"],
}
VI_QA = [
    ("¿Cuánto es la fianza obligatoria en el alquiler de una vivienda?", "Un mes de renta", ["Tres meses de renta", "Un año de renta", "Nada"],
     "Se devuelve al final del contrato si la vivienda está en buen estado."),
    ("Si el casero es una persona física, ¿cuántos años puede el inquilino quedarse como mínimo, con prórrogas?", "Cinco años", ["Un año", "Diez años", "Tres meses"],
     "Si el casero es una empresa, el mínimo es de siete años."),
    ("¿Dónde te empadronas?", "En el ayuntamiento", ["En la comisaría", "En el banco", "En el colegio"], "El padrón sirve para muchos trámites."),
    ("¿Qué es el NIE?", "El número de identidad de extranjero", ["Un impuesto municipal", "Un tipo de contrato de trabajo", "Un carné de biblioteca"],
     "Lo necesitas para trabajar, abrir una cuenta o firmar contratos."),
    ("¿Dónde se inscribe el nacimiento de un hijo?", "En el Registro Civil", ["En la Agencia Tributaria", "En el SEPE", "En la Seguridad Social"],
     "Muchos hospitales pueden comunicarlo directamente."),
    ("¿Qué documento acredita la identidad de un extranjero residente?", "La TIE", ["El DNI", "El libro de familia", "La tarjeta sanitaria"],
     "La Tarjeta de Identidad de Extranjero incluye el NIE."),
    ("¿Qué hace falta para muchos trámites en la Administración?", "Pedir cita previa", ["Pagar una propina", "Ir sin documentos", "Llevar a un testigo"],
     "Muchos trámites también se pueden hacer por internet con certificado digital."),
    ("¿Quién paga normalmente el IBI de una vivienda?", "El propietario", ["El inquilino siempre", "El ayuntamiento", "El banco"],
     "El contrato puede decir que lo pague el inquilino."),
    ("¿Qué sistema de identificación electrónica permite hacer trámites con una clave?", "Cl@ve", ["La cita previa", "El libro de familia", "El IBI"],
     "Cl@ve permite identificarse en muchos servicios públicos por internet."),
]
VI_TF = [
    "la fianza de un alquiler de vivienda es de [un mes|tres meses|seis meses|un año] de renta",
    "si el casero es una persona física, el contrato dura como mínimo [cinco|un|diez|dos] años con prórrogas",
    "si el casero es una empresa, el contrato dura como mínimo [siete|cinco|tres|diez] años con prórrogas",
    "el padrón se hace en [el ayuntamiento|la comisaría|el banco|la farmacia]",
    "el nacimiento se inscribe en [el Registro Civil|la Agencia Tributaria|el SEPE|el ayuntamiento de Madrid]",
    "la TIE es la [tarjeta de identidad de extranjero|tarjeta sanitaria|tarjeta del transporte|tarjeta de crédito]",
    ("El empadronamiento es necesario para muchos trámites.", "Empadronarse está prohibido para los extranjeros."),
    ("Los vecinos deben respetar las normas de la comunidad.", "En una comunidad de vecinos no hay ninguna norma."),
    ("La fianza se devuelve si la vivienda queda en buen estado.", "La fianza nunca se devuelve."),
    ("Muchos trámites se pueden hacer por internet.", "Todos los trámites hay que hacerlos en persona en Madrid."),
]


def fianza_maker(R, lv):
    r = R.randrange(400, 1600, 25)
    viv = R.random() < 0.75
    a = r * (1 if viv else 2)
    q = "Alquilas %s por %s al mes. ¿Cuánto es la fianza legal obligatoria?" % ("una vivienda" if viv else "un local para una tienda", eur(r))
    w = [eur(r * k) for k in ((2 if viv else 1), 3, 6)]
    return item(q, eur(a), w, "La fianza legal es de %s de renta: %s." % ("un mes" if viv else "dos meses", eur(a)))


def duracion_maker(R, lv):
    y = R.randint(2026, 2050)
    m = R.randint(1, 12)
    fis = R.random() < 0.6
    d = 5 if fis else 7
    q = "Firmas un contrato de alquiler de vivienda habitual en %s de %d con %s. Si cumples el contrato, ¿hasta qué año puedes quedarte como mínimo con las prórrogas?" % (
        MESES[m - 1], y, "un casero particular" if fis else "una empresa")
    a = y + d
    w = [y + x for x in (1, 3, 5, 7, 10) if y + x != a]
    R.shuffle(w)
    return item(q, "Hasta %s de %d" % (MESES[m - 1], a), ["Hasta %s de %d" % (MESES[m - 1], x) for x in w[:3]],
                "El mínimo es de %d años cuando el arrendador es %s." % (d, "una persona física" if fis else "una persona jurídica"))


UNITS = [
    U("trabajo-impuestos-y-seguridad-social", 11, "Trabajo, impuestos y Seguridad Social: prueba CCSE", "Trabajo e impuestos",
      "Preguntas de práctica para la prueba CCSE sobre el trabajo en España: contratos, jornada, vacaciones, salario mínimo, SEPE, IRPF e IVA.",
      "40 horas y 30 días de vacaciones", "Contratos, jornada máxima, vacaciones, pagas extra, desempleo, Seguridad Social, IRPF, IVA y declaración de la renta.",
      "El trabajo, los impuestos y la Seguridad Social",
      ["La jornada ordinaria es de <b>40 horas semanales</b> de promedio. Hay <b>30 días naturales</b> de vacaciones y, en general, <b>dos pagas extraordinarias</b>.",
       "Se puede trabajar desde los <b>16 años</b>. El <b>SEPE</b> gestiona el paro y la <b>Seguridad Social</b> cubre la salud y la jubilación.",
       "Impuestos: <b>IRPF</b> (declaración de la renta, de abril a junio), <b>IVA</b> (21 % general, 10 % y 4 % reducidos) e <b>IBI</b> (municipal)."],
      [("Un televisor cuesta 400 € sin IVA. ¿Cuánto pagas?", ["IVA general: 21 %", "400 + 84 = 484"], "484 €")],
      ["Creer que la jornada máxima es de 35 horas; es de 40 horas.", "Confundir el SEPE (desempleo) con la Agencia Tributaria (impuestos).",
       "Creer que todo lleva el mismo IVA; hay tipos del 21 %, 10 % y 4 %."],
      [("¿Necesito un permiso para trabajar?", "Los ciudadanos de la UE no. Otras personas necesitan una autorización de residencia y trabajo."),
       ("¿Qué es la vida laboral?", "Un informe de la Seguridad Social con todos los periodos en los que has trabajado y cotizado.")],
      dict(qa=TR_QA, tf=TR_TF, topic="el trabajo y los impuestos", w_roman=3, w_count=1),
      [C.pr(TRAB, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 18), C.pr(IMP, "¿Qué es %s?", "¿Qué impuesto o trámite es este: %s?", 10),
       (22, iva_maker), (14, vac_maker), (12, horas_maker)] + C.grp(G_LAB, 20, 14)),
    U("educacion-y-sanidad", 12, "Educación y sanidad: prueba CCSE", "Educación y sanidad",
      "Preguntas de práctica para la prueba CCSE sobre el sistema educativo y la sanidad pública en España.",
      "Primaria y ESO son obligatorias", "Etapas educativas, escolarización de 6 a 16 años, tarjeta sanitaria, centro de salud, urgencias y farmacia de guardia.",
      "El sistema educativo y la sanidad pública",
      ["Etapas: <b>Infantil</b> (0-6), <b>Primaria</b> (6-12), <b>ESO</b> (12-16), <b>Bachillerato</b> o <b>Formación Profesional</b> (16-18) y <b>universidad</b>.",
       "La enseñanza <b>obligatoria</b> (Primaria y ESO) es <b>gratuita</b> en los centros públicos.",
       "Para la <b>sanidad pública</b> necesitas la <b>tarjeta sanitaria</b>. Vas al <b>centro de salud</b>; en caso grave, a <b>urgencias</b> o al <b>112</b>."],
      [("Un niño tiene 13 años. ¿En qué etapa está?", ["La ESO va de 12 a 16 años"], "En la ESO")],
      ["Creer que el Bachillerato es obligatorio.", "Ir a urgencias por problemas leves en vez de al centro de salud.",
       "Creer que la sanidad la gestionan los ayuntamientos; la gestionan las comunidades autónomas."],
      [("¿Pueden estudiar los hijos de extranjeros?", "Sí. Todos los menores tienen derecho a la educación, también en la enseñanza no obligatoria."),
       ("¿Cómo pido la tarjeta sanitaria?", "Normalmente en tu centro de salud, con el padrón y el documento de identidad o la afiliación a la Seguridad Social.")],
      dict(qa=ES_QA, tf=ES_TF, topic="la educación y la sanidad", w_roman=3, w_count=1),
      [C.pr(ETAPA, "¿Qué es %s?", "¿Qué etapa o estudio es este: %s?", 14), C.pr(SAN, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 14), (18, etapa_maker), (18, curso_maker), (14, fin_maker),
       (14, C.scen(SC_SAN, SC_SAN_OPTS, "¿Adónde vas o a quién llamas? %s"))]
      + C.grp(G_EDU, 22, 14)),
    U("vivienda-y-tramites", 13, "Vivienda y trámites: prueba CCSE", "Vivienda y trámites",
      "Preguntas de práctica para la prueba CCSE sobre la vivienda, el alquiler, el padrón y los trámites con la Administración en España.",
      "Fianza, padrón y cita previa", "Contrato de alquiler, fianza, duración mínima, comunidad de vecinos, padrón, NIE y TIE, Registro Civil y trámites por internet.",
      "La vivienda y los trámites administrativos",
      ["Para <b>alquilar</b> se firma un contrato y se entrega una <b>fianza</b> de <b>un mes</b> de renta. Con un casero particular, el contrato dura como mínimo <b>cinco años</b>.",
       "En el <b>ayuntamiento</b> te <b>empadronas</b>. Los extranjeros tienen un <b>NIE</b> y, si residen, una <b>TIE</b>.",
       "Muchos trámites necesitan <b>cita previa</b> o se hacen por internet con <b>certificado digital</b> o <b>Cl@ve</b>."],
      [("El alquiler de una vivienda es de 700 € al mes. ¿Cuánto es la fianza?", ["En vivienda, la fianza es de un mes de renta"], "700 €")],
      ["Creer que el padrón se hace en la comisaría; se hace en el ayuntamiento.", "Confundir el NIE (número) con la TIE (tarjeta).",
       "Creer que la fianza no se devuelve nunca."],
      [("¿Puedo empadronarme si vivo de alquiler?", "Sí. Puedes empadronarte con el contrato de alquiler o con autorización de quien vive contigo."),
       ("¿Qué es el Registro Civil?", "La oficina pública donde se inscriben nacimientos, matrimonios, defunciones y la nacionalidad.")],
      dict(qa=VI_QA, tf=VI_TF, topic="la vivienda y los trámites", w_roman=3, w_count=1),
      [C.pr(VIV, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 18), (16, C.scen(SC_TRAM, SC_TRAM_OPTS, "¿Adónde vas? %s")), (14, fianza_maker), (5, duracion_maker), (6, desist_maker)]
      + C.grp(G_CIV, 20, 12) + C.grp(G_GASTO, 20, 12) + C.grp(G_DOC, 14, 10)),
]
