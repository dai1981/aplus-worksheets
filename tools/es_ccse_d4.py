# -*- coding: utf-8 -*-
"""CCSE, tarea 4: cultura e historia de España (drv.py es-ccse cultura-e-historia)."""
import datetime as dt
import drv
import es_cit_c as C
from sci_common import item
from us_dmv import near
from es_ccse_d1 import MESES, DIAS


def U(*a, **k):
    return drv.U("es-ccse", *a, **k)


# ================================================================ 8. Historia de España
EV = [
    (711, "la llegada de los musulmanes a la península ibérica"),
    (1469, "el matrimonio de Isabel de Castilla y Fernando de Aragón"),
    (1492, "la toma de Granada y la llegada de Colón a América"),
    (1519, "el comienzo de la primera vuelta al mundo de Magallanes y Elcano"),
    (1588, "la derrota de la Armada Invencible"),
    (1605, "la publicación de la primera parte del Quijote"),
    (1700, "la llegada de la dinastía de los Borbones con Felipe V"),
    (1808, "el levantamiento del 2 de mayo y el comienzo de la guerra de la Independencia"),
    (1812, "la Constitución de Cádiz, conocida como «la Pepa»"),
    (1873, "la proclamación de la Primera República"),
    (1898, "la pérdida de Cuba, Puerto Rico y Filipinas"),
    (1931, "la proclamación de la Segunda República"),
    (1936, "el comienzo de la guerra civil"),
    (1939, "el final de la guerra civil y el comienzo de la dictadura de Franco"),
    (1975, "la muerte de Franco y la proclamación de Juan Carlos I como rey"),
    (1977, "las primeras elecciones democráticas tras la dictadura"),
    (1978, "la aprobación de la Constitución"),
    (1981, "el intento de golpe de Estado del 23 de febrero"),
    (1982, "la entrada de España en la OTAN"),
    (1986, "la entrada de España en la Comunidad Económica Europea"),
    (1992, "los Juegos Olímpicos de Barcelona y la Exposición Universal de Sevilla"),
    (2002, "la llegada de los billetes y monedas en euros"),
    (2005, "la aprobación del matrimonio entre personas del mismo sexo"),
    (2014, "la proclamación de Felipe VI como rey"),
]
PERS = [
    ("los Reyes Católicos", "Isabel y Fernando, que unieron sus reinos en el siglo XV", "h"),
    ("Cristóbal Colón", "el navegante que llegó a América en 1492 con apoyo de la Corona de Castilla", "h"),
    ("Juan Sebastián Elcano", "el marino que completó la primera vuelta al mundo", "h"),
    ("Carlos I", "el rey de España que fue también emperador del Sacro Imperio", "h"),
    ("Felipe II", "el rey que mandó construir El Escorial", "h"),
    ("Francisco Franco", "el dictador que gobernó España de 1939 a 1975", "h"),
    ("Adolfo Suárez", "el primer presidente del Gobierno de la democracia", "p"),
    ("Juan Carlos I", "el rey durante la Transición, que abdicó en 2014", "p"),
    ("Clara Campoamor", "la diputada que defendió el voto de las mujeres en 1931", "p"),
    ("Manuel Azaña", "el presidente de la Segunda República durante la guerra civil", "p"),
    ("Felipe González", "el presidente del Gobierno de 1982 a 1996", "p"),
    ("Antonio de Nebrija", "el autor de la primera gramática de la lengua castellana, en 1492", "h"),
]
TERM = [
    ("la Reconquista", "el largo proceso en que los reinos cristianos recuperaron los territorios de al-Ándalus"),
    ("al-Ándalus", "el territorio de la península bajo dominio musulmán"),
    ("el Siglo de Oro", "la época de gran esplendor de las letras y las artes en los siglos XVI y XVII"),
    ("la guerra de la Independencia", "la guerra contra las tropas de Napoleón de 1808 a 1814"),
    ("la Transición", "el paso de la dictadura a la democracia entre 1975 y 1978"),
    ("el 23-F", "el intento de golpe de Estado del 23 de febrero de 1981"),
    ("los Pactos de la Moncloa", "los acuerdos económicos y políticos de 1977 entre los partidos"),
    ("la Movida madrileña", "el movimiento cultural de los años ochenta en Madrid"),
    ("la Pepa", "el nombre popular de la Constitución de Cádiz de 1812"),
    ("la dictadura", "el régimen sin libertades políticas que hubo en España de 1939 a 1975"),
]
G_HIS = {
    "una constitución que ha tenido España": ["la Constitución de 1812", "la Constitución de 1869", "la Constitución de 1876", "la Constitución de 1931",
                                             "la Constitución de 1978"],
    "un rey o una reina de España": ["Isabel la Católica", "Carlos I", "Felipe II", "Felipe V", "Carlos III", "Alfonso XIII", "Juan Carlos I", "Felipe VI"],
    "una organización internacional de la que España es miembro": ["la Unión Europea", "la OTAN", "las Naciones Unidas", "el Consejo de Europa"],
}

# ================================================================ 9. Arte, literatura y ciencia
OBRA = [
    ("Miguel de Cervantes", "Don Quijote de la Mancha", "l"), ("Federico García Lorca", "La casa de Bernarda Alba", "l"), ("Lope de Vega", "Fuenteovejuna", "l"),
    ("Calderón de la Barca", "La vida es sueño", "l"), ("Benito Pérez Galdós", "Fortunata y Jacinta", "l"), ("Antonio Machado", "Campos de Castilla", "l"),
    ("Juan Ramón Jiménez", "Platero y yo", "l"), ("Camilo José Cela", "La familia de Pascual Duarte", "l"), ("Rosalía de Castro", "Cantares gallegos", "l"),
    ("Miguel Delibes", "Los santos inocentes", "l"), ("Diego Velázquez", "Las meninas", "a"), ("Francisco de Goya", "El tres de mayo de 1808 en Madrid", "a"),
    ("Pablo Picasso", "Guernica", "a"), ("Salvador Dalí", "La persistencia de la memoria", "a"), ("El Greco", "El entierro del conde de Orgaz", "a"),
    ("Antoni Gaudí", "la Sagrada Familia", "a"), ("Joan Miró", "El carnaval de Arlequín", "a"), ("Bartolomé Esteban Murillo", "La Inmaculada de Soult", "a"),
]
MONUM = [
    ("la Alhambra", "Granada"), ("la Mezquita-Catedral", "Córdoba"), ("la Sagrada Familia", "Barcelona"), ("el Museo del Prado", "Madrid"),
    ("el Museo Guggenheim", "Bilbao"), ("el acueducto romano", "Segovia"), ("la catedral del apóstol Santiago", "Santiago de Compostela"),
    ("la Ciudad de las Artes y las Ciencias", "Valencia"), ("la Giralda", "Sevilla"), ("el Park Güell", "Barcelona"), ("el Museo Reina Sofía", "Madrid"),
    ("el monasterio de El Escorial", "San Lorenzo de El Escorial"), ("la muralla romana", "Lugo"), ("el teatro romano", "Mérida"), ("el Teatro-Museo Dalí", "Figueres"),
]
CIEN = [
    ("Santiago Ramón y Cajal", "el médico que recibió el Premio Nobel en 1906 por sus estudios del sistema nervioso"),
    ("Severo Ochoa", "el científico que recibió el Premio Nobel de Medicina en 1959"),
    ("Margarita Salas", "la bioquímica que investigó el ADN de los virus"),
    ("Isaac Peral", "el inventor de uno de los primeros submarinos"),
    ("Juan de la Cierva", "el ingeniero que inventó el autogiro"),
    ("Manuel de Falla", "el compositor de El amor brujo"),
    ("Isaac Albéniz", "el compositor de la suite Iberia"),
    ("Pedro Almodóvar", "el director de cine que ganó el Óscar por Todo sobre mi madre"),
    ("Rafael Nadal", "el tenista con catorce títulos de Roland Garros"),
    ("Paco de Lucía", "el gran guitarrista de flamenco"),
]
G_ART = {
    "un escritor o una escritora en lengua española": ["Miguel de Cervantes", "Federico García Lorca", "Antonio Machado", "Benito Pérez Galdós",
                                                     "Emilia Pardo Bazán", "Camilo José Cela", "Miguel Delibes", "Carmen Martín Gaite"],
    "un pintor español": ["Diego Velázquez", "Francisco de Goya", "Pablo Picasso", "Salvador Dalí", "Joan Miró", "El Greco", "Joaquín Sorolla"],
    "un científico o una científica española": ["Santiago Ramón y Cajal", "Severo Ochoa", "Margarita Salas", "Isaac Peral", "Juan de la Cierva"],
}
AR_QA = [
    ("¿Quién escribió Don Quijote de la Mancha?", "Miguel de Cervantes", ["Lope de Vega", "Federico García Lorca", "Antonio Machado"],
     "La primera parte se publicó en 1605."),
    ("¿Quién pintó Las meninas?", "Diego Velázquez", ["Francisco de Goya", "El Greco", "Pablo Picasso"], "Está en el Museo del Prado."),
    ("¿Qué pintor hizo el Guernica?", "Pablo Picasso", ["Salvador Dalí", "Joan Miró", "Diego Velázquez"], "Está en el Museo Reina Sofía de Madrid."),
    ("¿Qué arquitecto diseñó la Sagrada Familia?", "Antoni Gaudí", ["Santiago Calatrava", "Rafael Moneo", "Juan de Herrera"], "El templo está en Barcelona."),
    ("¿Qué día se celebra el Día del Libro?", "El 23 de abril", ["El 12 de octubre", "El 6 de diciembre", "El 1 de mayo"],
     "Recuerda la fecha de la muerte de Cervantes y Shakespeare en 1616."),
    ("¿Cuál es el premio literario más importante en lengua española?", "El Premio Cervantes", ["El Premio Goya", "El Premio Princesa de Girona",
     "El Premio Óscar"], "Lo entrega el rey cada año en Alcalá de Henares."),
    ("¿Cómo se llaman los premios del cine español?", "Los Premios Goya", ["Los Premios Cervantes", "Los Premios Nadal", "Los Premios Max"],
     "Los entrega la Academia de Cine."),
    ("¿Qué baile y música del sur de España es Patrimonio de la Humanidad?", "El flamenco", ["La sardana", "La jota", "El vals"],
     "La UNESCO lo declaró en 2010."),
    ("¿Dónde está la Alhambra?", "En Granada", ["En Córdoba", "En Sevilla", "En Toledo"], "Fue palacio y fortaleza de los reyes nazaríes."),
    ("¿Qué científico español recibió el Premio Nobel de Medicina en 1906?", "Santiago Ramón y Cajal", ["Severo Ochoa", "Isaac Peral", "Juan de la Cierva"],
     "Estudió las neuronas."),
]
AR_TF = [
    "Don Quijote de la Mancha fue escrito por [Miguel de Cervantes|Lope de Vega|Antonio Machado|Benito Pérez Galdós]",
    "Las meninas es una obra de [Diego Velázquez|Francisco de Goya|El Greco|Salvador Dalí]",
    "el Guernica es una obra de [Pablo Picasso|Joan Miró|Salvador Dalí|Joaquín Sorolla]",
    "la Sagrada Familia fue diseñada por [Antoni Gaudí|Santiago Calatrava|Juan de Herrera|Rafael Moneo]",
    "la Alhambra está en [Granada|Córdoba|Sevilla|Toledo]",
    "el Día del Libro se celebra el [23 de abril|12 de octubre|6 de diciembre|1 de mayo]",
    "el Museo Guggenheim está en [Bilbao|Madrid|Barcelona|Valencia]",
    "los premios del cine español se llaman [Premios Goya|Premios Cervantes|Premios Nadal|Premios Planeta]",
    ("El flamenco es Patrimonio Cultural Inmaterial de la Humanidad.", "El flamenco es un baile típico de Galicia."),
    ("El Museo del Prado está en Madrid.", "El Museo del Prado está en Barcelona."),
    ("El Premio Cervantes reconoce a escritores en lengua española.", "El Premio Cervantes es un premio de fútbol."),
    ("Santiago Ramón y Cajal estudió el sistema nervioso.", "Santiago Ramón y Cajal pintó el Guernica."),
]

# ================================================================ 10. Fiestas, tradiciones y gastronomía
FIESTA = [
    ("los Sanfermines", "Pamplona, en julio, con los encierros"), ("las Fallas", "Valencia, en marzo, con grandes figuras que se queman"),
    ("la Feria de Abril", "Sevilla, en primavera, con casetas y sevillanas"), ("la Tomatina", "Buñol, en agosto, con una batalla de tomates"),
    ("el Carnaval de Cádiz", "Cádiz, en febrero, con chirigotas"), ("la Semana Santa", "toda España, en primavera, con procesiones"),
    ("la noche de San Juan", "muchos lugares, la noche del 23 de junio, con hogueras"), ("las fiestas del Pilar", "Zaragoza, en octubre"),
    ("el Carnaval de Santa Cruz de Tenerife", "Tenerife, en febrero, con grandes desfiles"), ("los Moros y Cristianos", "Alcoy, en abril"),
]
COMIDA = [
    ("la paella", "la Comunitat Valenciana"), ("el gazpacho", "Andalucía"), ("la fabada", "Asturias"), ("el pulpo a la gallega", "Galicia"),
    ("el cocido madrileño", "Madrid"), ("la escalivada", "Cataluña"), ("el marmitako", "el País Vasco"), ("las papas arrugadas", "Canarias"),
    ("la ensaimada", "las Illes Balears"), ("las migas extremeñas", "Extremadura"), ("el pisto manchego", "Castilla-La Mancha"), ("el lechazo asado", "Castilla y León"),
]
G_TRAD = {
    "una costumbre de Navidad y Año Nuevo en España": ["comer doce uvas a medianoche el 31 de diciembre", "la cabalgata de Reyes el 5 de enero",
                                                       "el sorteo de la Lotería de Navidad el 22 de diciembre", "el roscón de Reyes", "poner el belén"],
    "un deporte muy popular en España": ["el fútbol", "el baloncesto", "el tenis", "el ciclismo", "el balonmano", "el pádel"],
    "un plato típico de la cocina española": ["la tortilla de patatas", "la paella", "el gazpacho", "el cocido", "la fabada", "el salmorejo"],
}
FT_QA = [
    ("¿Qué se come en España a medianoche del 31 de diciembre?", "Doce uvas, una con cada campanada", ["Doce aceitunas", "Un roscón entero", "Turrón y cava a las ocho"],
     "Es la tradición de las uvas de la suerte, muchas veces siguiendo las campanadas de la Puerta del Sol."),
    ("¿Cuándo traen los Reyes Magos los regalos a los niños?", "La noche del 5 al 6 de enero", ["El 24 de diciembre por la mañana", "El 31 de diciembre",
     "El 15 de agosto"], "El 6 de enero es festivo."),
    ("¿Dónde se celebran los Sanfermines?", "En Pamplona", ["En Valencia", "En Sevilla", "En Bilbao"], "Empiezan el 6 de julio con el chupinazo."),
    ("¿Qué fiesta de Valencia termina con la quema de grandes figuras?", "Las Fallas", ["La Tomatina", "La Feria de Abril", "Los Sanfermines"],
     "La noche de la cremà es el 19 de marzo."),
    ("¿Cuándo se celebra el sorteo de la Lotería de Navidad?", "El 22 de diciembre", ["El 6 de enero", "El 31 de diciembre", "El 12 de octubre"],
     "Los niños de San Ildefonso cantan los números premiados."),
    ("¿De qué región es típica la paella?", "De la Comunitat Valenciana", ["De Asturias", "De Galicia", "Del País Vasco"],
     "Se hace con arroz, tradicionalmente con pollo, conejo y verduras."),
    ("¿Qué es la siesta?", "Un descanso corto después de comer", ["Una fiesta de verano", "Un plato típico", "Un baile regional"],
     "Es una costumbre tradicional, aunque hoy muchas personas no la hacen."),
    ("¿A qué hora suele comer al mediodía mucha gente en España?", "Entre las dos y las tres de la tarde", ["A las once de la mañana", "A las doce en punto",
     "A las seis de la tarde"], "Los horarios de comidas en España son más tardíos que en otros países."),
    ("¿Qué fiesta consiste en lanzarse tomates en Buñol?", "La Tomatina", ["Las Fallas", "El Carnaval de Cádiz", "La Feria de Abril"], "Se celebra el último miércoles de agosto."),
    ("¿Qué día es la Fiesta Nacional de España?", "El 12 de octubre", ["El 6 de diciembre", "El 2 de mayo", "El 24 de junio"], "Hay un desfile militar en Madrid."),
]
FT_TF = [
    "los Sanfermines se celebran en [Pamplona|Valencia|Sevilla|Bilbao]",
    "las Fallas se celebran en [Valencia|Pamplona|Cádiz|Zaragoza]",
    "la Feria de Abril se celebra en [Sevilla|Granada|Málaga|Madrid]",
    "la Tomatina se celebra en [Buñol|Alcoy|Pamplona|Cádiz]",
    "los Reyes Magos traen regalos la noche del [5 al 6 de enero|24 al 25 de diciembre|31 de diciembre al 1 de enero|23 al 24 de junio]",
    "el sorteo de la Lotería de Navidad es el [22 de diciembre|6 de enero|31 de diciembre|12 de octubre]",
    "la fabada es un plato típico de [Asturias|Andalucía|Valencia|Canarias]",
    "el gazpacho es un plato típico de [Andalucía|Asturias|Galicia|Aragón]",
    ("En Nochevieja se comen doce uvas a medianoche.", "En Nochevieja se comen doce aceitunas al mediodía."),
    ("La Semana Santa se celebra con procesiones en muchas ciudades.", "La Semana Santa se celebra siempre en agosto."),
    ("La noche de San Juan se celebra con hogueras.", "La noche de San Juan es en diciembre."),
    ("En España se suele cenar más tarde que en muchos otros países europeos.", "En España se suele cenar a las cinco de la tarde."),
]


def comida_maker(R, lv):
    p, r = R.choice(COMIDA)
    if R.random() < 0.55:
        w = near(R, sorted({x[1] for x in COMIDA if x[1] != r}), r)
        it = item("¿De dónde es típico el plato llamado %s?" % p, C.cp(r), [C.cp(x) for x in w], "%s es un plato típico de %s." % (C.cp(p), r))
    else:
        w = R.sample([x[0] for x in COMIDA if x[1] != r], 3)
        it = item("¿Qué plato es típico de %s?" % r, C.cp(p), [C.cp(x) for x in w], "%s es un plato típico de %s." % (C.cp(p), r))
    it["key"] = "/".join(sorted(w))
    return it


def monum_maker(R, lv):
    m, c = R.choice(MONUM)
    if R.random() < 0.55:
        w = near(R, sorted({x[1] for x in MONUM if x[1] != c}), c)
        it = item("¿Dónde está %s?" % m, "En %s" % c, ["En %s" % x for x in w], "%s está en %s." % (C.cp(m), c))
    else:
        w = R.sample([x[0] for x in MONUM if x[1] != c], 3)
        it = item("¿Qué monumento o museo está en %s?" % c, C.cp(m), [C.cp(x) for x in w], "%s está en %s." % (C.cp(m), c))
    it["key"] = "/".join(sorted(w))
    return it


def obra_maker(R, lv):
    a, o, g = R.choice(OBRA)
    same = [x for x in OBRA if x[2] == g and x[0] != a]
    if R.random() < 0.5:
        w = near(R, [x[0] for x in same], a)
        return item("¿Quién es el autor de «%s»?" % o, a, w, "«%s» es obra de %s." % (o, a))
    w = near(R, [x[1] for x in same], o)
    return item("¿Cuál de estas obras es de %s?" % a, "«%s»" % o, ["«%s»" % x for x in w], "«%s» es obra de %s." % (o, a))


def libro_maker(R, lv):
    y = R.randint(2027, 2060)
    k = R.choice([("el Día del Libro", 4, 23), ("la noche de San Juan", 6, 23), ("el día de Reyes", 1, 6), ("Nochevieja", 12, 31), ("la Nochebuena", 12, 24)])
    n, m, d = k
    wd = dt.date(y, m, d).weekday()
    w = [DIAS[(wd + x) % 7] for x in (1, 3, 5)]
    return item("En %d, ¿qué día de la semana es %s (%d de %s)?" % (y, n, d, MESES[m - 1]), C.cp(DIAS[wd]), [C.cp(x) for x in w],
                "El %d de %s de %d es %s." % (d, MESES[m - 1], y, DIAS[wd]))


UNITS = [
    U("historia-de-espana", 8, "Historia de España: prueba CCSE", "Historia de España",
      "Preguntas de práctica para la prueba CCSE sobre la historia de España, desde al-Ándalus y los Reyes Católicos hasta la Transición y la democracia.",
      "De 1492 a la Constitución de 1978", "Fechas y personajes clave: Reyes Católicos, Colón, Siglo de Oro, Constitución de 1812, guerra civil, Transición y Unión Europea.",
      "Las grandes etapas de la historia de España",
      ["En <b>711</b> llegan los musulmanes (<b>al-Ándalus</b>). En <b>1492</b>, los <b>Reyes Católicos</b> toman Granada y <b>Colón</b> llega a América.",
       "En <b>1812</b> se aprueba la <b>Constitución de Cádiz</b>. Tras la <b>Segunda República</b> (1931) y la <b>guerra civil</b> (1936-1939), hubo una dictadura hasta <b>1975</b>.",
       "La <b>Transición</b> lleva a la democracia: elecciones en <b>1977</b>, <b>Constitución de 1978</b> y entrada en la <b>Comunidad Económica Europea en 1986</b>."],
      [("Ordena: guerra civil, Constitución de Cádiz, Transición.", ["Constitución de Cádiz: 1812", "Guerra civil: 1936-1939; Transición: desde 1975"],
        "Constitución de Cádiz, guerra civil, Transición")],
      ["Confundir la Constitución de 1812 con la de 1978.", "Creer que España entró en la Unión Europea en 1992; fue en 1986.",
       "Confundir la Primera República (1873) con la Segunda (1931)."],
      [("¿Qué fue la Transición?", "El paso de la dictadura de Franco a la democracia, con acuerdos entre fuerzas políticas muy distintas."),
       ("¿Por qué 1492 es tan importante?", "Ese año terminó la Reconquista con la toma de Granada y Colón llegó a América.")],
      dict(qa=[], tf=[], topic="la historia de España", w_roman=0, w_count=0),
      [(18, C.first_of(EV)), (16, C.order3(EV)), (14, C.when(EV)), (14, C.between(EV)),
       (14, C.people(PERS, "¿Quién fue %s?", "¿Quién fue %s?")), C.pr(TERM, "¿Qué fue o qué es %s?", "¿Cómo se llama esto: %s?", 14)] + C.grp(G_HIS, 12, 8)),
    U("arte-literatura-y-ciencia", 9, "Arte, literatura y ciencia: prueba CCSE", "Arte, literatura y ciencia",
      "Preguntas de práctica para la prueba CCSE sobre la cultura española: escritores, pintores, monumentos, museos, científicos, música y cine.",
      "De Cervantes a Picasso", "Grandes obras y autores, monumentos y museos, científicos, música, cine y deporte de España.",
      "La cultura española: arte, literatura y ciencia",
      ["Literatura: <b>Cervantes</b> (el Quijote), <b>Lope de Vega</b>, <b>García Lorca</b>, <b>Machado</b>. El <b>Premio Cervantes</b> es el más importante de la lengua española.",
       "Pintura y arquitectura: <b>Velázquez</b> (Las meninas), <b>Goya</b>, <b>Picasso</b> (Guernica), <b>Dalí</b> y <b>Gaudí</b> (Sagrada Familia).",
       "Monumentos: <b>Alhambra</b> (Granada), <b>Mezquita</b> (Córdoba), <b>Museo del Prado</b> (Madrid). Ciencia: <b>Ramón y Cajal</b> y <b>Severo Ochoa</b>, premios Nobel."],
      [("¿Dónde está el Guggenheim?", ["Es un museo de arte contemporáneo", "Está junto a la ría del Nervión"], "En Bilbao")],
      ["Confundir Velázquez (Las meninas) con Goya (El tres de mayo).", "Creer que el Guernica está en el Prado; está en el Reina Sofía.",
       "Confundir los Premios Goya (cine) con el Premio Cervantes (literatura)."],
      [("¿Qué es el Siglo de Oro?", "La época de los siglos XVI y XVII en que brillaron Cervantes, Lope de Vega, Calderón y Velázquez."),
       ("¿Hay museos gratuitos?", "Muchos museos públicos tienen horas o días de entrada gratuita.")],
      dict(qa=AR_QA, tf=AR_TF, topic="el arte y la cultura", w_roman=3, w_count=1),
      [(26, obra_maker), (22, monum_maker), C.pr(CIEN, "¿Quién es %s?", "¿Quién es: %s?", 14)] + C.grp(G_ART, 22, 14)),
    U("fiestas-tradiciones-y-gastronomia", 10, "Fiestas, tradiciones y gastronomía: prueba CCSE", "Fiestas y tradiciones",
      "Preguntas de práctica para la prueba CCSE sobre las fiestas populares, las tradiciones, los horarios y la gastronomía de España.",
      "Fallas, Sanfermines y doce uvas", "Fiestas populares y religiosas, Navidad y Reyes, horarios de las comidas, platos típicos de cada región y deportes.",
      "Las fiestas, las tradiciones y la gastronomía de España",
      ["Fiestas populares: <b>Fallas</b> (Valencia), <b>Sanfermines</b> (Pamplona), <b>Feria de Abril</b> (Sevilla), <b>Semana Santa</b> y <b>San Juan</b>.",
       "En Navidad: la <b>Lotería</b> (22 de diciembre), las <b>doce uvas</b> en Nochevieja y los <b>Reyes Magos</b> (6 de enero).",
       "Cada región tiene sus platos: <b>paella</b> (Valencia), <b>gazpacho</b> (Andalucía), <b>fabada</b> (Asturias), <b>pulpo a la gallega</b>. Se come y se cena tarde."],
      [("¿Qué día de la semana fue el Día del Libro en 2030?", ["El 23 de abril de 2030", "Fue martes"], "Martes")],
      ["Confundir las Fallas (Valencia) con los Sanfermines (Pamplona).", "Creer que los regalos llegan solo el 25 de diciembre; muchas familias celebran los Reyes.",
       "Creer que la paella es de Andalucía; es de la Comunitat Valenciana."],
      [("¿Son festivas todas estas fiestas?", "No. Hay fiestas nacionales, autonómicas y locales. Cada año se publica el calendario laboral."),
       ("¿Por qué se come tan tarde en España?", "Es una costumbre del país: la comida suele ser entre las dos y las tres y la cena después de las nueve.")],
      dict(qa=FT_QA, tf=FT_TF, topic="las fiestas y tradiciones", w_roman=3, w_count=1),
      [C.pr(FIESTA, "¿Dónde y cuándo se celebra(n) %s?", "¿Qué fiesta se celebra en %s?", 18), (22, comida_maker), (16, libro_maker)] + C.grp(G_TRAD, 24, 16)),
]
