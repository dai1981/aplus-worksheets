# -*- coding: utf-8 -*-
"""CCSE, tarea 2: derechos y deberes fundamentales (drv.py es-ccse derechos-y-deberes)."""
import datetime as dt
import drv
import es_cit_c as C
from sci_common import item
from es_ccse_d1 import NAMES, CHICOS, MESES, DIAS


def U(*a, **k):
    return drv.U("es-ccse", *a, **k)


# ================================================================ 4. Derechos fundamentales
ART = [
    ("el artículo 14", "todos los españoles son iguales ante la ley, sin discriminación"),
    ("el artículo 15", "todos tienen derecho a la vida y a la integridad física; está abolida la pena de muerte"),
    ("el artículo 16", "se garantiza la libertad ideológica, religiosa y de culto"),
    ("el artículo 18", "se garantiza el derecho al honor, a la intimidad y a la propia imagen"),
    ("el artículo 20", "se reconoce el derecho a expresar libremente pensamientos e ideas"),
    ("el artículo 21", "se reconoce el derecho de reunión pacífica y sin armas"),
    ("el artículo 22", "se reconoce el derecho de asociación"),
    ("el artículo 27", "todos tienen derecho a la educación; la enseñanza básica es obligatoria y gratuita"),
    ("el artículo 28", "todos tienen derecho a sindicarse y se reconoce el derecho a la huelga"),
    ("el artículo 32", "el hombre y la mujer tienen derecho a contraer matrimonio con plena igualdad"),
    ("el artículo 43", "se reconoce el derecho a la protección de la salud"),
    ("el artículo 47", "todos los españoles tienen derecho a disfrutar de una vivienda digna"),
]
DER = [
    ("la libertad de expresión", "decir y escribir lo que piensas, respetando el honor de los demás"),
    ("la libertad religiosa", "practicar una religión, cambiar de religión o no tener ninguna"),
    ("el derecho de reunión", "reunirte pacíficamente y sin armas con otras personas"),
    ("el derecho de asociación", "crear asociaciones o formar parte de ellas"),
    ("el derecho a la huelga", "dejar de trabajar colectivamente para defender intereses laborales"),
    ("la libertad sindical", "afiliarte al sindicato que elijas o no afiliarte a ninguno"),
    ("el derecho a la intimidad", "que nadie difunda tu vida privada ni tu imagen sin permiso"),
    ("la presunción de inocencia", "ser considerado inocente mientras un juez no te declare culpable"),
    ("la tutela judicial efectiva", "acudir a los jueces para defender tus derechos"),
    ("la inviolabilidad del domicilio", "que nadie entre en tu casa sin tu permiso o sin orden judicial, salvo en caso de delito flagrante"),
    ("el derecho a la educación", "recibir enseñanza básica obligatoria y gratuita"),
    ("el derecho a la protección de la salud", "recibir atención sanitaria pública"),
]
G_EXP = {
    "un uso permitido de la libertad de expresión": ["criticar al Gobierno en un periódico", "opinar en una red social sin insultar", "escribir un libro sobre política",
                                                    "participar en una tertulia de radio", "firmar una petición pública", "hacer una viñeta de humor sobre un político"],
    "una conducta castigada por la ley": ["insultar a alguien por su origen", "amenazar de muerte a una persona en internet", "incitar al odio contra un grupo",
                                          "difundir fotos íntimas de otra persona sin permiso", "acosar a un compañero en redes sociales", "hacer apología del terrorismo"],
}
CRITERIO = ["el origen", "el sexo", "la religión", "la edad", "una discapacidad", "la orientación sexual", "el color de la piel", "la nacionalidad",
            "el embarazo", "las opiniones políticas", "el estado civil", "el idioma"]
OBJETIVO = ["la titulación exigida para el puesto", "la experiencia laboral necesaria", "el carné de conducir para un puesto de conductor",
            "el conocimiento de un programa informático exigido", "la puntualidad en la entrevista", "las competencias para el trabajo"]
DF_QA = [
    ("¿Qué dice el artículo 14 de la Constitución?", "Que todos los españoles son iguales ante la ley", ["Que el rey decide las leyes", "Que solo votan los propietarios",
     "Que la religión católica es obligatoria"], "Prohíbe la discriminación por nacimiento, raza, sexo, religión, opinión o cualquier otra circunstancia."),
    ("¿Está permitida la pena de muerte en España?", "No, está abolida", ["Sí, para delitos graves", "Sí, en tiempos de paz", "Solo si lo decide el rey"],
     "La Constitución la abolió; en 1995 se suprimió también en el Código Penal Militar."),
    ("¿Qué hay que hacer para organizar una manifestación en la calle?", "Comunicarlo antes a la autoridad", ["Pedir permiso al rey", "Nada, no hay ninguna regla",
     "Pagar un impuesto especial"], "Se comunica a la Delegación o Subdelegación del Gobierno, normalmente con diez días de antelación."),
    ("¿Puede la policía entrar en tu casa sin tu permiso?", "Solo con orden judicial o en caso de delito flagrante", ["Sí, cuando quiera", "Sí, si es de noche",
     "Solo si lo pide un vecino"], "El domicilio es inviolable según el artículo 18."),
    ("¿Quién defiende los derechos de los ciudadanos ante la Administración?", "El Defensor del Pueblo", ["El ministro de Hacienda", "El alcalde",
     "El presidente del Senado"], "Es una institución independiente y gratuita."),
    ("¿Qué recurso protege los derechos fundamentales ante el Tribunal Constitucional?", "El recurso de amparo", ["El recurso de reposición",
     "La declaración de la renta", "La moción de censura"], "Se usa cuando se vulnera un derecho fundamental."),
    ("¿Pueden casarse en España dos personas del mismo sexo?", "Sí, desde 2005", ["No, está prohibido", "Solo en Madrid", "Solo por la Iglesia"],
     "España fue uno de los primeros países del mundo en aprobarlo."),
    ("¿Desde qué año pueden votar las mujeres en España?", "Desde 1931", ["Desde 1978", "Desde 1812", "Desde 1975"],
     "La Constitución de 1931 lo reconoció; las mujeres votaron por primera vez en 1933."),
    ("¿Cuándo se es mayor de edad en España?", "A los 18 años", ["A los 16 años", "A los 21 años", "A los 14 años"], "Lo dice el artículo 12 de la Constitución."),
    ("¿Hay que pagar por la enseñanza básica en un colegio público?", "No, es gratuita", ["Sí, siempre", "Solo los extranjeros", "Solo en la ESO"],
     "La enseñanza básica es obligatoria y gratuita."),
    ("¿Qué derecho protege tu imagen y tu vida privada?", "El derecho a la intimidad y a la propia imagen", ["El derecho a la huelga", "El derecho de asociación",
     "El derecho de petición"], "Está en el artículo 18."),
]
DF_TF = [
    "el derecho a la igualdad está en el artículo [14|20|47|27] de la Constitución",
    "la libertad religiosa está en el artículo [16|14|28|43] de la Constitución",
    "el derecho a la educación está en el artículo [27|16|20|32] de la Constitución",
    "el derecho a una vivienda digna está en el artículo [47|14|21|18] de la Constitución",
    "la mayoría de edad en España es a los [18|16|21|14] años",
    "el matrimonio entre personas del mismo sexo es legal desde [2005|1978|1995|2015]",
    "las mujeres tienen derecho a votar desde [1931|1978|1812|1975]",
    "una manifestación se comunica normalmente con [diez|dos|treinta|sesenta] días de antelación",
    ("La pena de muerte está abolida en España.", "La Constitución permite la pena de muerte en tiempos de paz."),
    ("Nadie puede ser discriminado por su religión.", "Una empresa puede rechazar a alguien por su religión."),
    ("Hombres y mujeres tienen los mismos derechos en el matrimonio.", "En el matrimonio el marido decide solo por los dos."),
    ("Toda persona es inocente mientras no se demuestre lo contrario.", "Una persona detenida por la policía ya es culpable."),
    ("Puedes afiliarte al sindicato que quieras o a ninguno.", "Es obligatorio afiliarse a un sindicato para trabajar."),
]


def disc_maker(R, lv):
    n = R.choice(NAMES)
    job = R.choice(["de dependiente", "de camarero", "de administrativo", "de cocinero", "de conductor", "de enfermero", "de recepcionista", "de mozo de almacén"])
    if R.random() < 0.75:
        c = R.choice(CRITERIO)
        q = "Una empresa rechaza a %s para un puesto %s por %s. ¿Es legal?" % (n, job, c)
        a, e = "No, es una discriminación prohibida", "Discriminar por %s está prohibido por la Constitución y las leyes." % c
    else:
        c = R.choice(OBJETIVO)
        q = "Una empresa elige a otra persona en lugar de %s para un puesto %s por %s. ¿Es legal?" % (n, job, c)
        a, e = "Sí, es un criterio objetivo del puesto", "Una empresa puede elegir según criterios objetivos relacionados con el trabajo."
    w = ["No, es una discriminación prohibida", "Sí, es un criterio objetivo del puesto", "Sí, si lo autoriza el alcalde", "Solo en empresas pequeñas"]
    return item(q, a, [x for x in w if x != a][:3], e)


def mani_maker(R, lv):
    y = R.randint(2027, 2060)
    m = R.randint(1, 12)
    d = R.randint(12, 28)
    fecha = dt.date(y, m, d)
    ant = R.randint(3, 25)
    com = fecha - dt.timedelta(days=ant)
    ok = ant >= 10
    q = "Una asociación quiere manifestarse el %d de %s de %d y lo comunica a la Delegación del Gobierno el %d de %s. ¿Lo comunica con la antelación habitual?" % (
        d, MESES[m - 1], y, com.day, MESES[com.month - 1])
    a = "Sí, con al menos diez días" if ok else "No, lo normal son al menos diez días"
    w = ["No, lo normal son al menos diez días" if ok else "Sí, con al menos diez días", "No hace falta comunicar nada", "No, hay que pedir permiso al rey"]
    return item(q, a, w, "Hay %d días de antelación. La ley pide normalmente diez días naturales (y 24 horas en casos urgentes)." % ant)


# ================================================================ 5. Deberes y servicios de ayuda
DEB = [
    ("contribuir al sostenimiento de los gastos públicos", "pagar impuestos según tu capacidad económica"),
    ("cumplir las leyes", "respetar las normas aunque no estés de acuerdo con ellas"),
    ("escolarizar a los hijos", "llevar a los hijos de 6 a 16 años a la escuela"),
    ("empadronarse", "inscribirse en el padrón del ayuntamiento donde vives"),
    ("formar parte de una mesa electoral", "acudir si te toca en el sorteo"),
    ("ser jurado", "participar en un juicio si te eligen por sorteo"),
    ("defender España", "un deber y un derecho de los españoles según el artículo 30"),
    ("conservar el medio ambiente", "proteger la naturaleza para las próximas generaciones"),
    ("auxiliar a una persona en peligro", "ayudarla o avisar a los servicios de emergencia"),
]
TEL = [
    ("112", "el teléfono de emergencias en toda España y en la Unión Europea"),
    ("016", "el teléfono de atención a las víctimas de violencia de género"),
    ("091", "la Policía Nacional"),
    ("062", "la Guardia Civil"),
    ("092", "la Policía Local"),
    ("024", "la línea de atención a la conducta suicida"),
    ("010", "la información municipal en muchas ciudades"),
]
SC_TEL = [
    ("Tu vecino se ha caído y no se mueve.", "El 112"),
    ("Hay un incendio en tu edificio.", "El 112"),
    ("Una amiga te cuenta que su pareja la maltrata y quiere pedir ayuda.", "El 016"),
    ("Viajas por una carretera fuera de la ciudad y ves un accidente.", "El 112"),
    ("Quieres denunciar un robo en tu barrio que ya ha pasado.", "El 091"),
    ("Una persona te dice que tiene pensamientos de quitarse la vida.", "El 024"),
    ("Estás de vacaciones en Francia y necesitas ayuda urgente.", "El 112"),
    ("Hay un coche mal aparcado que bloquea tu garaje.", "El 092"),
]
SC_TEL_OPTS = ["El 112", "El 016", "El 091", "El 062", "El 092", "El 024", "El 010"]
JUZ = [
    ("el juzgado de lo social", "los conflictos entre trabajadores y empresas"),
    ("el juzgado de lo contencioso-administrativo", "los conflictos entre los ciudadanos y la Administración"),
    ("el juzgado de lo penal", "los delitos"),
    ("el juzgado de primera instancia", "los conflictos civiles entre particulares, como divorcios o deudas"),
    ("el juzgado de paz", "los asuntos menores en municipios sin juzgado de primera instancia"),
    ("el Tribunal del Jurado", "algunos delitos, con ciudadanos elegidos por sorteo"),
    ("la Audiencia Nacional", "delitos muy graves como el terrorismo"),
]
SC_JUZ = [
    ("Tu empresa no te ha pagado las horas extra.", "El juzgado de lo social"),
    ("El ayuntamiento te ha puesto una multa que crees injusta y quieres recurrir ante un juez.", "El juzgado de lo contencioso-administrativo"),
    ("Una pareja quiere divorciarse.", "El juzgado de primera instancia"),
    ("Alguien ha cometido un robo con violencia.", "El juzgado de lo penal"),
    ("Te han despedido y crees que el despido no es justo.", "El juzgado de lo social"),
    ("La Administración ha denegado tu autorización de residencia y quieres recurrir ante un juez.", "El juzgado de lo contencioso-administrativo"),
]
SC_JUZ_OPTS = ["El juzgado de lo social", "El juzgado de lo contencioso-administrativo", "El juzgado de primera instancia", "El juzgado de lo penal", "El Tribunal Constitucional"]
G_DEB = {
    "un deber de los ciudadanos": ["pagar impuestos", "cumplir las leyes", "escolarizar a los hijos de 6 a 16 años", "respetar los derechos de los demás",
                                   "acudir a una mesa electoral si te toca", "empadronarse en el municipio"],
    "un derecho de los ciudadanos": ["votar", "afiliarse a un sindicato", "hacer huelga", "practicar una religión", "recibir atención sanitaria", "asociarse"],
}
DB_QA = [
    ("¿Entre qué edades es obligatoria la escolarización en España?", "Entre los 6 y los 16 años", ["Entre los 3 y los 12 años", "Entre los 8 y los 18 años",
     "Entre los 6 y los 14 años"], "La enseñanza básica comprende Primaria y ESO."),
    ("¿Cuál es el teléfono de emergencias en toda la Unión Europea?", "El 112", ["El 911", "El 016", "El 091"], "Es gratuito y atiende cualquier urgencia."),
    ("¿Qué teléfono atiende a las víctimas de violencia de género?", "El 016", ["El 112", "El 062", "El 010"], "Es gratuito y no deja rastro en la factura."),
    ("¿Qué número tiene la Guardia Civil?", "El 062", ["El 091", "El 092", "El 016"], "La Policía Nacional tiene el 091 y la Policía Local el 092."),
    ("¿A partir de qué edad es obligatorio el DNI para los españoles?", "A partir de los 14 años", ["A partir de los 18 años", "A partir de los 6 años",
     "A partir de los 21 años"], "Los extranjeros residentes tienen la Tarjeta de Identidad de Extranjero (TIE)."),
    ("¿Dónde te empadronas?", "En el ayuntamiento del municipio donde vives", ["En la comisaría", "En el banco", "En el centro de salud"],
     "El padrón es necesario para muchos trámites, como la tarjeta sanitaria o la escolarización."),
    ("¿Qué juzgado resuelve los conflictos laborales?", "El juzgado de lo social", ["El juzgado de lo penal", "El Tribunal Constitucional", "El juzgado de paz"],
     "Antes suele ser obligatorio intentar una conciliación."),
    ("¿Es obligatorio pagar impuestos?", "Sí, todos contribuyen según su capacidad económica", ["No, es voluntario", "Solo las empresas", "Solo los extranjeros"],
     "Lo dice el artículo 31 de la Constitución."),
    ("¿Qué es el Tribunal del Jurado?", "Un tribunal con ciudadanos elegidos por sorteo para juzgar algunos delitos", ["Un tribunal formado por el rey y los ministros",
     "Un tribunal de fútbol", "Un juzgado de tráfico"], "Ser jurado es un deber ciudadano."),
    ("¿Qué debes hacer si ves a una persona herida en un accidente?", "Ayudarla si puedes sin peligro y llamar al 112", ["Seguir tu camino sin hacer nada",
     "Grabarla con el móvil y publicarlo", "Esperar a que llegue otra persona"], "No auxiliar a una persona en peligro puede ser delito."),
]
DB_TF = [
    "la escolarización es obligatoria entre los [6 y los 16|3 y los 12|8 y los 18|6 y los 14] años",
    "el teléfono de emergencias europeo es el [112|911|016|091]",
    "el teléfono para víctimas de violencia de género es el [016|112|062|010]",
    "la Guardia Civil tiene el teléfono [062|091|092|016]",
    "la Policía Nacional tiene el teléfono [091|062|092|112]",
    "el DNI es obligatorio para los españoles a partir de los [14|18|6|21] años",
    "los conflictos laborales los resuelve el juzgado de [lo social|lo penal|paz|primera instancia]",
    ("Todos deben contribuir a los gastos públicos según su capacidad.", "Solo las personas ricas pagan impuestos."),
    ("Los padres deben escolarizar a sus hijos.", "La escuela es voluntaria hasta los 16 años."),
    ("El 016 no deja rastro en la factura del teléfono.", "Llamar al 016 cuesta mucho dinero."),
    ("Hay que empadronarse en el municipio donde se vive.", "El padrón se hace en la comisaría."),
]


def escuela_maker(R, lv):
    n = R.choice(NAMES)
    a = R.randint(3, 19)
    r = "Sí, la escolarización es obligatoria de 6 a 16 años" if 6 <= a < 16 else "No, a esa edad ya no es obligatoria" if a >= 16 else "No, aún no es obligatoria, aunque puede ir a Educación Infantil"
    opts = ["Sí, la escolarización es obligatoria de 6 a 16 años", "No, a esa edad ya no es obligatoria",
            "No, aún no es obligatoria, aunque puede ir a Educación Infantil", "Solo si sus padres son españoles"]
    q = "El hijo de %s tiene %d años al empezar el curso. ¿Está obligado a ir a la escuela?" % (n, a)
    return item(q, r, [x for x in opts if x != r], "La enseñanza básica es obligatoria de los 6 a los 16 años.")


def dni_maker(R, lv):
    n = R.choice(CHICOS)
    y = R.randint(2010, 2045)
    m = R.randint(1, 10)
    a = y + 14
    q = "%s es español y nació en %s de %d. ¿En qué año le será obligatorio tener el DNI?" % (n, MESES[m - 1], y)
    return item(q, str(a), [str(a + 4), str(a - 4), str(a + 2)], "El DNI es obligatorio a partir de los 14 años: %d + 14 = %d." % (y, a))


def jurado_maker(R, lv):
    n = R.choice(CHICOS)
    a = R.randint(15, 40)
    ok = a >= 18
    q = "%s es español, tiene %d años y sabe leer y escribir. ¿Puede ser elegido jurado?" % (n, a)
    a1 = "Sí" if ok else "No, hay que ser mayor de edad"
    w = ["No, hay que ser mayor de edad" if ok else "Sí", "No, hay que ser juez", "Sí, pero solo para juicios de tráfico"]
    return item(q, a1, w, "Para ser jurado hay que ser español, mayor de edad, saber leer y escribir y vivir en la provincia.")


UNITS = [
    U("derechos-fundamentales", 4, "Derechos fundamentales: prueba CCSE", "Derechos fundamentales",
      "Preguntas de práctica para la prueba CCSE sobre los derechos de la Constitución: igualdad, libertades, reunión, intimidad, educación, salud y vivienda.",
      "Todos somos iguales ante la ley", "Artículos de la Constitución, libertades de expresión y religión, manifestaciones, discriminación, amparo y Defensor del Pueblo.",
      "Los derechos y libertades fundamentales",
      ["Todos son <b>iguales ante la ley</b> (artículo 14). Está prohibida la discriminación por origen, sexo, religión u opinión.",
       "Se garantizan la <b>libertad religiosa</b>, la <b>libertad de expresión</b>, el <b>derecho de reunión</b> (las manifestaciones se comunican antes) y la <b>intimidad</b>.",
       "Para defenderlos: los <b>jueces</b>, el <b>recurso de amparo</b> ante el Tribunal Constitucional y el <b>Defensor del Pueblo</b>."],
      [("Una empresa rechaza a una candidata porque está embarazada. ¿Es legal?", ["El embarazo es un motivo de discriminación prohibido"], "No")],
      ["Creer que la libertad de expresión permite insultar o amenazar.", "Creer que una manifestación necesita permiso; se comunica antes.",
       "Confundir el recurso de amparo con la moción de censura."],
      [("¿Tienen derechos los extranjeros?", "Sí. Los extranjeros disfrutan en España de las libertades públicas en los términos de los tratados y las leyes."),
       ("¿Qué hago si me discriminan?", "Puedes denunciarlo ante la policía, la Inspección de Trabajo o pedir ayuda al Defensor del Pueblo.")],
      dict(qa=DF_QA, tf=DF_TF, topic="los derechos fundamentales", w_roman=3, w_count=1),
      [C.pr(ART, "¿Qué dice %s de la Constitución?", "¿Qué artículo de la Constitución dice esto: %s?", 18), C.pr(DER, "¿Qué te permite %s?", "¿Qué derecho te permite %s?", 18),
       (28, disc_maker), (7, mani_maker)] + C.grp(G_EXP, 22, 14)),
    U("deberes-y-servicios-de-ayuda", 5, "Deberes y servicios de ayuda: prueba CCSE", "Deberes y ayuda",
      "Preguntas de práctica para la prueba CCSE sobre los deberes de los ciudadanos, la escolarización obligatoria, el padrón, los juzgados y los teléfonos de ayuda.",
      "112, 016, 091, 062", "Impuestos, escolarización de 6 a 16 años, padrón, DNI y TIE, jurado, juzgados y teléfonos de emergencia y de ayuda.",
      "Los deberes de los ciudadanos, la justicia y los teléfonos de ayuda",
      ["Deberes: <b>pagar impuestos</b>, <b>cumplir las leyes</b>, <b>escolarizar a los hijos de 6 a 16 años</b>, <b>empadronarse</b> y acudir a una mesa electoral o como jurado si toca.",
       "Teléfonos: <b>112</b> emergencias, <b>016</b> violencia de género, <b>091</b> Policía Nacional, <b>062</b> Guardia Civil, <b>092</b> Policía Local.",
       "Juzgados: <b>lo social</b> (trabajo), <b>contencioso-administrativo</b> (Administración), <b>penal</b> (delitos), <b>primera instancia</b> (asuntos civiles)."],
      [("Hay un incendio en tu casa. ¿A qué número llamas?", ["El 112 atiende todas las emergencias"], "Al 112")],
      ["Confundir el 016 (violencia de género) con el 112 (emergencias).", "Creer que la escuela es obligatoria desde los 3 años; lo es de 6 a 16.",
       "Creer que el padrón se hace en la policía; se hace en el ayuntamiento."],
      [("¿El 016 aparece en la factura del teléfono?", "No. La llamada es gratuita y no deja rastro en la factura."),
       ("¿Qué es la TIE?", "La Tarjeta de Identidad de Extranjero: el documento que acredita la identidad y la residencia legal de un extranjero.")],
      dict(qa=DB_QA, tf=DB_TF, topic="los deberes y la ayuda", w_roman=3, w_count=1),
      [C.pr(DEB, "¿En qué consiste el deber de %s?", "¿Qué deber consiste en %s?", 14), C.pr(TEL, "¿Qué es el %s?", "¿Qué teléfono es %s?", 12),
       C.pr(JUZ, "¿Qué asuntos resuelve %s?", "¿Qué órgano resuelve %s?", 12),
       (14, C.scen(SC_TEL, SC_TEL_OPTS, "¿A qué número llamas? %s")), (12, C.scen(SC_JUZ, SC_JUZ_OPTS, "¿Qué órgano judicial es competente? %s")),
       (18, escuela_maker), (14, dni_maker), (14, jurado_maker)] + C.grp(G_DEB, 20, 14)),
]
