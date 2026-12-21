# -*- coding: utf-8 -*-
"""CCSE, tarea 1: gobierno, legislación y participación ciudadana (drv.py es-ccse gobierno-legislacion-y-participacion)."""
import datetime as dt
import drv
import es_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("es-ccse", *a, **k)


NAMES = ["Lucía", "Hugo", "Fátima", "Mateo", "Aisha", "Pablo", "Valentina", "Youssef", "Carmen", "Daniel", "Nadia", "Andrés", "Inés", "Omar", "Elena", "Iván"]
CHICOS = ["Hugo", "Mateo", "Pablo", "Youssef", "Daniel", "Andrés", "Omar", "Iván", "Alejandro", "Diego", "Karim", "Javier", "Mohamed", "Sergio", "Adrián", "Rubén"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def nb(n):
    return "{:,}".format(n).replace(",", ".") if n >= 10000 else str(n)


# ================================================================ 1. La Constitución y la Corona
CONST = [
    ("la Constitución española", "la norma suprema del Estado, aprobada en referéndum en 1978"),
    ("la monarquía parlamentaria", "la forma política del Estado español"),
    ("el Estado social y democrático de Derecho", "lo que España es según el artículo 1 de la Constitución"),
    ("la soberanía nacional", "el poder que reside en el pueblo español, del que emanan los poderes del Estado"),
    ("el pluralismo político", "uno de los valores superiores, junto con la libertad, la justicia y la igualdad"),
    ("el Estado aconfesional", "ninguna religión tiene carácter estatal"),
    ("la Transición", "el paso de la dictadura a la democracia tras la muerte de Franco"),
    ("los padres de la Constitución", "los siete diputados que redactaron el texto constitucional"),
    ("el Tribunal Constitucional", "el órgano que vela por que las leyes respeten la Constitución"),
    ("el Defensor del Pueblo", "la institución que defiende los derechos de los ciudadanos ante la Administración"),
]
REY = [
    ("Felipe VI", "el rey de España desde 2014"),
    ("Juan Carlos I", "el rey que reinó desde 1975 hasta 2014"),
    ("la princesa Leonor", "la heredera de la Corona, princesa de Asturias"),
    ("la reina Letizia", "la esposa del rey Felipe VI"),
    ("el palacio de la Zarzuela", "la residencia oficial de los reyes"),
    ("el Palacio Real", "el palacio de Madrid donde el rey celebra actos de Estado"),
    ("la princesa de Asturias", "el título de la heredera de la Corona"),
]
G_SIMB = {
    "un símbolo de España": ["la bandera roja y amarilla", "el escudo de España", "la Marcha Real", "la Corona"],
    "un valor superior de la Constitución": ["la libertad", "la justicia", "la igualdad", "el pluralismo político"],
    "una lengua cooficial en alguna comunidad autónoma": ["el catalán", "el gallego", "el euskera", "el valenciano", "el aranés"],
}
CO_QA = [
    ("¿En qué año se aprobó la Constitución española?", "En 1978", ["En 1975", "En 1981", "En 1986"], "Se aprobó en referéndum el 6 de diciembre de 1978."),
    ("¿Cuándo se celebra el Día de la Constitución?", "El 6 de diciembre", ["El 12 de octubre", "El 1 de mayo", "El 2 de mayo"], "Es fiesta en toda España."),
    ("¿Cuál es la forma política del Estado español?", "La monarquía parlamentaria", ["La república federal", "La monarquía absoluta", "La república presidencialista"],
     "Lo dice el artículo 1.3 de la Constitución."),
    ("¿Quién es el jefe del Estado en España?", "El rey", ["El presidente del Gobierno", "El presidente del Congreso", "El presidente del Tribunal Supremo"],
     "El rey es el símbolo de la unidad y permanencia del Estado."),
    ("¿Quién es el rey de España desde 2014?", "Felipe VI", ["Juan Carlos I", "Alfonso XIII", "Felipe V"], "Juan Carlos I abdicó en junio de 2014."),
    ("¿Quién es la heredera de la Corona?", "La princesa Leonor", ["La infanta Sofía", "La reina Letizia", "La infanta Elena"],
     "Tiene el título de princesa de Asturias."),
    ("¿De qué colores es la bandera de España?", "Roja, amarilla y roja", ["Roja, blanca y roja", "Amarilla, verde y roja", "Azul, blanca y roja"],
     "La franja amarilla es el doble de ancha que cada una de las rojas."),
    ("¿Cómo se llama el himno nacional de España?", "La Marcha Real", ["El Himno de Riego", "La Internacional", "El Cara al Sol"], "No tiene letra oficial."),
    ("¿Qué día se celebra la Fiesta Nacional de España?", "El 12 de octubre", ["El 6 de diciembre", "El 1 de enero", "El 15 de agosto"],
     "También se celebra el Día de la Hispanidad."),
    ("¿Cuál es la lengua oficial del Estado?", "El castellano", ["El catalán", "El inglés", "El latín"],
     "Las demás lenguas españolas son también oficiales en sus comunidades autónomas."),
    ("¿Cuáles son los valores superiores del ordenamiento jurídico según la Constitución?", "La libertad, la justicia, la igualdad y el pluralismo político",
     ["La fe, la patria, la familia y el orden", "La riqueza, la fuerza, la unidad y la lengua", "La disciplina, el trabajo, la autoridad y la tradición"],
     "Están en el artículo 1.1."),
    ("¿Tiene España una religión oficial?", "No, el Estado es aconfesional", ["Sí, la católica", "Sí, la protestante", "Sí, cada comunidad elige la suya"],
     "Ninguna confesión tiene carácter estatal, aunque los poderes públicos cooperan con las confesiones."),
    ("¿Cuántos artículos tiene la Constitución, sin contar las disposiciones finales?", "169", ["100", "250", "52"], "Además tiene un preámbulo y varias disposiciones."),
]
CO_TF = [
    "la Constitución española se aprobó en [1978|1975|1981|1986]",
    "el Día de la Constitución es el [6 de diciembre|12 de octubre|1 de mayo|2 de mayo]",
    "la Fiesta Nacional de España es el [12 de octubre|6 de diciembre|1 de enero|25 de julio]",
    "el rey de España es [Felipe VI|Juan Carlos I|Alfonso XIII|Carlos III]",
    "el himno de España se llama [la Marcha Real|el Himno de Riego|la Internacional|el Himno de la Alegría]",
    "la forma política del Estado español es la [monarquía parlamentaria|república federal|monarquía absoluta|república presidencialista]",
    "la residencia oficial de los reyes es el [palacio de la Zarzuela|palacio de la Moncloa|palacio de Cibeles|palacio de San Telmo]",
    "la Constitución tiene [169|100|250|52] artículos",
    ("La soberanía nacional reside en el pueblo español.", "La soberanía nacional reside en el rey."),
    ("España es un Estado aconfesional.", "La Constitución establece una religión oficial del Estado."),
    ("El castellano es la lengua oficial del Estado.", "El catalán es la única lengua oficial en toda España."),
    ("El rey es el jefe del Estado.", "El presidente del Gobierno es el jefe del Estado."),
    ("La Constitución fue aprobada en referéndum.", "La Constitución fue aprobada solo por el rey, sin votación."),
]
FIESTAS_NAC = [("la Fiesta Nacional", 10, 12), ("el Día de la Constitución", 12, 6), ("el Día del Trabajador", 5, 1), ("Año Nuevo", 1, 1),
               ("la Epifanía del Señor", 1, 6), ("la Asunción de la Virgen", 8, 15), ("Todos los Santos", 11, 1), ("la Inmaculada Concepción", 12, 8), ("Navidad", 12, 25)]


def fiesta_maker(R, lv):
    n, m, d = R.choice(FIESTAS_NAC)
    if R.random() < 0.35:
        w = ["el %d de %s" % (x[2], MESES[x[1] - 1]) for x in FIESTAS_NAC if x[0] != n]
        R.shuffle(w)
        a = "el %d de %s" % (d, MESES[m - 1])
        return item("¿Qué día es %s?" % n, C.cp(a), [C.cp(x) for x in w[:3]], "%s es %s." % (C.cp(n), a))
    y = R.randint(2027, 2060)
    wd = dt.date(y, m, d).weekday()
    w = [DIAS[(wd + k) % 7] for k in (1, 2, 5)]
    return item("En %d, ¿qué día de la semana es %s (%d de %s)?" % (y, n, d, MESES[m - 1]), C.cp(DIAS[wd]), [C.cp(x) for x in w],
                "El %d de %s de %d es %s." % (d, MESES[m - 1], y, DIAS[wd]))


def anos_maker(R, lv):
    y = R.randint(2027, 2099)
    k = R.choice(["c", "r", "e", "u"])
    if k == "c":
        a, q = y - 1978, "En %d, ¿cuántos años habrán pasado desde la aprobación de la Constitución?" % y
        e = "%d − 1978 = %d." % (y, a)
    elif k == "r":
        a, q = y - 2014, "En %d, ¿cuántos años hará que Felipe VI es rey, si sigue reinando?" % y
        e = "Felipe VI es rey desde 2014: %d − 2014 = %d." % (y, a)
    elif k == "e":
        a, q = y - 1986, "En %d, ¿cuántos años hará que España entró en la Comunidad Económica Europea?" % y
        e = "España entró en 1986: %d − 1986 = %d." % (y, a)
    else:
        a, q = y - 1977, "En %d, ¿cuántos años habrán pasado desde las primeras elecciones democráticas tras la dictadura?" % y
        e = "Fueron en 1977: %d − 1977 = %d." % (y, a)
    return item(q, "%d años" % a, ["%d años" % (a + d) for d in (-10, 1, 10)], e)


# ================================================================ 2. Las Cortes Generales y el Gobierno
ORG = [
    ("el Congreso de los Diputados", "la cámara de 350 diputados elegidos cada cuatro años"),
    ("el Senado", "la cámara de representación territorial"),
    ("las Cortes Generales", "el Congreso de los Diputados y el Senado juntos"),
    ("el Gobierno", "el presidente, los vicepresidentes y los ministros"),
    ("el presidente del Gobierno", "quien dirige la acción del Gobierno, investido por el Congreso"),
    ("el Consejo de Ministros", "la reunión semanal del presidente con todos los ministros"),
    ("el Tribunal Supremo", "el órgano judicial superior en todos los órdenes, salvo en garantías constitucionales"),
    ("el Consejo General del Poder Judicial", "el órgano de gobierno de los jueces"),
    ("el Tribunal de Cuentas", "el órgano que fiscaliza las cuentas del Estado"),
    ("el Consejo de Estado", "el órgano consultivo supremo del Gobierno"),
]
SEDE = [
    ("el palacio de la Moncloa", "la sede de la Presidencia del Gobierno"),
    ("el palacio de las Cortes", "el edificio del Congreso de los Diputados, en la Carrera de San Jerónimo"),
    ("el palacio del Senado", "el edificio del Senado, en la plaza de la Marina Española"),
    ("el palacio de la Zarzuela", "la residencia de los reyes"),
]
G_PODER = {
    "parte del poder legislativo": ["el Congreso de los Diputados", "el Senado", "los diputados", "los senadores", "las Cortes Generales"],
    "parte del poder ejecutivo": ["el Gobierno", "el presidente del Gobierno", "los ministros", "el Consejo de Ministros"],
    "parte del poder judicial": ["el Tribunal Supremo", "los jueces", "las audiencias provinciales", "los juzgados de primera instancia", "los tribunales superiores de justicia"],
}
FUNC = [
    ("nombrar al presidente del Gobierno tras la investidura", "el rey"),
    ("otorgar la confianza al candidato a presidente del Gobierno", "el Congreso de los Diputados"),
    ("dirigir la política interior y exterior", "el Gobierno"),
    ("aprobar las leyes", "las Cortes Generales"),
    ("presentar una moción de censura", "el Congreso de los Diputados"),
    ("juzgar si una ley es contraria a la Constitución", "el Tribunal Constitucional"),
    ("sancionar y promulgar las leyes", "el rey"),
    ("aprobar los Presupuestos Generales del Estado", "las Cortes Generales"),
]
CG_QA = [
    ("¿Cuántos diputados tiene el Congreso?", "350", ["300", "265", "500"], "Se eligen cada cuatro años."),
    ("¿Cada cuántos años se eligen, como máximo, los diputados?", "Cada cuatro años", ["Cada cinco años", "Cada seis años", "Cada dos años"],
     "La legislatura puede terminar antes si se disuelven las Cortes."),
    ("¿Quién elige al presidente del Gobierno?", "El Congreso de los Diputados, en una votación de investidura", ["Todos los ciudadanos directamente",
     "El Senado", "El rey sin votación"], "Después, el rey lo nombra."),
    ("¿Dónde está la sede del presidente del Gobierno?", "En el palacio de la Moncloa", ["En el palacio de la Zarzuela", "En el Palacio Real", "En el palacio del Senado"],
     "Está en Madrid."),
    ("¿Cuántos senadores elige cada provincia peninsular?", "Cuatro", ["Dos", "Seis", "Diez"], "Otros senadores los designan los parlamentos autonómicos."),
    ("¿Cómo se llaman las dos cámaras que forman las Cortes Generales?", "El Congreso de los Diputados y el Senado", ["El Gobierno y el Senado",
     "El Congreso y el Tribunal Supremo", "La Corona y el Congreso"], "Las Cortes Generales representan al pueblo español."),
    ("¿Cuántos magistrados tiene el Tribunal Constitucional?", "Doce", ["Nueve", "Quince", "Siete"], "Los nombra el rey a propuesta de distintas instituciones."),
    ("¿Quién nombra al presidente del Gobierno?", "El rey, después de la investidura en el Congreso", ["El Senado", "El Tribunal Supremo", "El Defensor del Pueblo"],
     "El rey actúa como árbitro y moderador de las instituciones."),
    ("¿Qué es una moción de censura?", "Una votación del Congreso para sustituir al presidente del Gobierno por otro candidato",
     ["Una ley sobre la prensa", "Una sanción de tráfico", "Una reunión del Consejo de Ministros"], "Debe incluir un candidato alternativo."),
    ("¿Qué institución elige al Defensor del Pueblo?", "Las Cortes Generales", ["El rey", "El Gobierno", "Los ayuntamientos"], "Su mandato dura cinco años."),
    ("¿Quiénes forman el Gobierno?", "El presidente, los vicepresidentes y los ministros", ["Los diputados y los senadores", "El rey y la reina",
     "Los presidentes de las comunidades autónomas"], "Así lo dice el artículo 98 de la Constitución."),
]
CG_TF = [
    "el Congreso tiene [350|300|265|500] diputados",
    "los diputados se eligen como máximo cada [cuatro|cinco|seis|dos] años",
    "la sede del presidente del Gobierno es el [palacio de la Moncloa|palacio de la Zarzuela|Palacio Real|palacio de Linares]",
    "cada provincia peninsular elige [cuatro|dos|seis|diez] senadores",
    "el Tribunal Constitucional tiene [doce|nueve|quince|siete] magistrados",
    "el presidente del Gobierno es elegido por [el Congreso de los Diputados|el Senado|el Tribunal Supremo|los ayuntamientos]",
    "el Defensor del Pueblo es elegido por [las Cortes Generales|el rey|el Gobierno|el Tribunal Supremo]",
    ("Las Cortes Generales aprueban las leyes.", "El rey aprueba solo las leyes sin las Cortes."),
    ("El Gobierno responde de su gestión ante el Congreso.", "El Gobierno no tiene que responder ante nadie."),
    ("Los jueces son independientes.", "El Gobierno puede ordenar a un juez cómo debe sentenciar."),
    ("El Senado es la cámara de representación territorial.", "El Senado está formado por los ministros."),
    ("El rey sanciona y promulga las leyes.", "El rey puede cambiar las leyes que aprueban las Cortes."),
]


def mocion_maker(R, lv):
    v = R.randint(140, 220)
    ok = v >= 176
    q = "Una moción de censura con un candidato alternativo recibe %d votos a favor en el Congreso de los Diputados (350 escaños). ¿Prospera?" % v
    a = "Sí, el candidato es investido presidente" if ok else "No, necesita al menos 176 votos"
    w = ["No, necesita al menos 176 votos" if ok else "Sí, el candidato es investido presidente", "Sí, se convocan elecciones automáticamente",
         "No, necesita la aprobación del Senado"]
    return item(q, a, w, "La moción necesita mayoría absoluta: 176 de 350 votos. Aquí hay %d." % v)


def invest_maker(R, lv):
    si = R.randint(140, 200)
    no = R.randint(120, 350 - si)
    k = R.choice([1, 2])
    if k == 1:
        ok = si >= 176
        q = "En la primera votación de investidura, un candidato obtiene %d síes y %d noes (350 diputados). ¿Es investido?" % (si, no)
        e = "En la primera votación hace falta mayoría absoluta: 176 votos. Ha obtenido %d." % si
        bad = "Sí, basta con tener más síes que noes"
    else:
        ok = si > no
        q = "En la segunda votación de investidura, un candidato obtiene %d síes y %d noes. ¿Es investido?" % (si, no)
        e = "En la segunda votación basta la mayoría simple: más síes (%d) que noes (%d)?" % (si, no)
        bad = "No, siempre hacen falta 176 votos"
    a = "Sí" if ok else "No"
    w = ["No" if ok else "Sí", bad, "Depende de lo que decida el Senado"]
    return item(q, a, w, e.replace("?", "." if ok else ": no."))


# ================================================================ 3. Elecciones y participación ciudadana
PART = [
    ("el sufragio universal", "el derecho de todos los ciudadanos mayores de edad a votar"),
    ("el voto secreto", "nadie puede saber lo que ha votado cada persona"),
    ("la iniciativa legislativa popular", "la posibilidad de presentar una proposición de ley con al menos 500.000 firmas"),
    ("el referéndum", "la consulta directa a los ciudadanos sobre una decisión política"),
    ("el censo electoral", "la lista de las personas que pueden votar"),
    ("la mesa electoral", "el grupo de ciudadanos que controla la votación en un colegio electoral"),
    ("el voto por correo", "la forma de votar sin ir al colegio electoral el día de la elección"),
    ("el derecho de petición", "el derecho a dirigir peticiones por escrito a los poderes públicos"),
    ("la circunscripción electoral", "la provincia, en las elecciones al Congreso"),
    ("la ley d’Hondt", "el sistema para repartir los escaños de forma proporcional"),
]
G_ELEC = {
    "unas elecciones que se celebran en España": ["las elecciones generales", "las elecciones municipales", "las elecciones autonómicas",
                                                  "las elecciones al Parlamento Europeo"],
    "un cargo que NO se elige con el voto de los ciudadanos": ["el rey", "los jueces", "los ministros", "el presidente del Tribunal Supremo", "el Defensor del Pueblo"],
}
EL_QA = [
    ("¿A partir de qué edad se puede votar en España?", "A partir de los 18 años", ["A partir de los 16 años", "A partir de los 21 años",
     "A partir de los 25 años"], "La mayoría de edad es a los 18 años."),
    ("¿Es obligatorio votar en España?", "No, votar es un derecho", ["Sí, con multa si no se vota", "Sí, en las elecciones generales", "Sí, para los funcionarios"],
     "Participar es importante, pero no es obligatorio."),
    ("¿Pueden los extranjeros de la Unión Europea votar en las elecciones municipales?", "Sí, si están inscritos en el censo electoral",
     ["No, nunca", "Solo en Madrid", "Solo si son propietarios de una vivienda"], "También pueden votar en las elecciones al Parlamento Europeo."),
    ("¿Cuántas firmas hacen falta para una iniciativa legislativa popular?", "Al menos 500.000", ["Al menos 5.000", "Al menos 50.000", "Al menos 5 millones"],
     "Así lo establece la Constitución."),
    ("¿Cada cuántos años hay elecciones municipales?", "Cada cuatro años", ["Cada cinco años", "Cada seis años", "Cada dos años"], "Se eligen los concejales."),
    ("¿Cada cuántos años hay elecciones al Parlamento Europeo?", "Cada cinco años", ["Cada cuatro años", "Cada seis años", "Cada tres años"],
     "Votan los ciudadanos de toda la Unión Europea."),
    ("¿Quién elige al alcalde?", "Los concejales del ayuntamiento", ["El presidente del Gobierno", "El rey", "El delegado del Gobierno"],
     "Los vecinos eligen a los concejales y estos eligen al alcalde."),
    ("¿Qué es la circunscripción electoral en las elecciones al Congreso?", "La provincia", ["El barrio", "La comunidad autónoma", "Toda España"],
     "Ceuta y Melilla eligen cada una un diputado."),
    ("¿Quiénes forman parte de una mesa electoral?", "Ciudadanos del censo elegidos por sorteo", ["Policías", "Miembros de los partidos", "Funcionarios del Gobierno"],
     "Formar parte de la mesa es obligatorio si te toca."),
    ("¿Qué día de la semana se suelen celebrar las elecciones en España?", "El domingo", ["El lunes", "El miércoles", "El viernes"],
     "Así más personas pueden votar."),
]
EL_TF = [
    "en España se puede votar a partir de los [18|16|21|25] años",
    "una iniciativa legislativa popular necesita al menos [500.000|5.000|50.000|5 millones de] firmas",
    "las elecciones municipales son cada [cuatro|cinco|seis|dos] años",
    "las elecciones europeas son cada [cinco|cuatro|seis|tres] años",
    "el alcalde es elegido por [los concejales|el presidente del Gobierno|el rey|el delegado del Gobierno]",
    "en las elecciones al Congreso, la circunscripción es [la provincia|el municipio|la comunidad autónoma|el barrio]",
    "las elecciones se celebran normalmente en [domingo|lunes|miércoles|viernes]",
    ("El voto es libre, igual, directo y secreto.", "El voto es público y hay que decir a quién se vota."),
    ("Los ciudadanos de la Unión Europea pueden votar en las elecciones municipales.", "Ningún extranjero puede votar en las elecciones municipales."),
    ("Formar parte de una mesa electoral es obligatorio si te toca en el sorteo.", "Formar parte de una mesa electoral es siempre voluntario."),
    ("Votar es un derecho y no una obligación.", "En España hay multa por no votar."),
]


def edad_maker(R, lv):
    n = R.choice(CHICOS)
    a = R.randint(14, 30)
    roles = [("votar en las elecciones generales", 18), ("ser elegido diputado", 18), ("ser elegido concejal", 18), ("votar en las elecciones municipales", 18),
             ("formar parte de una mesa electoral", 18)]
    r, mn = R.choice(roles)
    ok = a >= mn
    q = "%s tiene nacionalidad española y %d años. ¿Puede %s?" % (n, a, r)
    a1 = "Sí" if ok else "No, hay que tener 18 años"
    w = ["No, hay que tener 18 años" if ok else "Sí", "No, hay que tener 21 años", "Sí, pero solo con permiso de sus padres"]
    return item(q, a1, w, "Hay que ser mayor de edad (18 años) para %s." % r)


def prox_maker(R, lv):
    y = R.randint(2027, 2080)
    k = R.choice(["g", "m", "e", "a"])
    if k == "g":
        q, d = "Unas elecciones generales se celebraron en %d y la legislatura dura completa. ¿En qué año serán las siguientes?" % y, 4
    elif k == "m":
        q, d = "Las últimas elecciones municipales fueron en %d. ¿En qué año serán las siguientes?" % y, 4
    elif k == "e":
        q, d = "Las últimas elecciones al Parlamento Europeo fueron en %d. ¿En qué año serán las siguientes?" % y, 5
    else:
        q, d = "Un Defensor del Pueblo fue elegido en %d. ¿En qué año termina su mandato?" % y, 5
    a = y + d
    w = [y + x for x in (3, 4, 5, 6) if y + x != a]
    R.shuffle(w)
    return item(q, str(a), [str(x) for x in w[:3]], "El mandato dura %d años: %d + %d = %d." % (d, y, d, a))


def ilp_maker(R, lv):
    f = R.randrange(200000, 900000, 5000)
    ok = f >= 500000
    q = "Una asociación recoge %s firmas válidas para presentar una iniciativa legislativa popular. ¿Son suficientes?" % nb(f)
    a = "Sí, se necesitan al menos 500.000" if ok else "No, se necesitan al menos 500.000"
    w = ["No, se necesitan al menos 500.000" if ok else "Sí, se necesitan al menos 500.000", "Sí, basta con 100.000", "No, se necesitan un millón"]
    return item(q, a, w, "La Constitución exige al menos 500.000 firmas acreditadas.")


UNITS = [
    U("constitucion-y-corona", 1, "La Constitución y la Corona: prueba CCSE", "Constitución y Corona",
      "Preguntas de práctica para la prueba CCSE sobre la Constitución de 1978, la monarquía parlamentaria, el rey, los símbolos y las lenguas de España.",
      "Constitución de 1978", "Monarquía parlamentaria, Felipe VI, valores superiores, bandera, Marcha Real, 12 de octubre y lenguas oficiales.",
      "La Constitución española, la Corona y los símbolos del Estado",
      ["La <b>Constitución</b> se aprobó en referéndum el <b>6 de diciembre de 1978</b>. España es un <b>Estado social y democrático de Derecho</b>.",
       "La forma política es la <b>monarquía parlamentaria</b>. El <b>rey Felipe VI</b> (desde 2014) es el jefe del Estado; la heredera es la <b>princesa Leonor</b>.",
       "Símbolos: la <b>bandera</b> roja y amarilla, la <b>Marcha Real</b> y la <b>Fiesta Nacional del 12 de octubre</b>. El <b>castellano</b> es la lengua oficial del Estado."],
      [("¿Cuántos años tenía la Constitución en 2028?", ["Se aprobó en 1978", "2028 − 1978 = 50"], "50 años")],
      ["Confundir el Día de la Constitución (6 de diciembre) con la Fiesta Nacional (12 de octubre).", "Creer que el presidente del Gobierno es el jefe del Estado; es el rey.",
       "Creer que España tiene una religión oficial; el Estado es aconfesional."],
      [("¿Por qué es importante la Constitución en la prueba CCSE?", "Porque es la norma suprema: organiza el Estado y reconoce los derechos y deberes de todos."),
       ("¿Qué lenguas son oficiales en España?", "El castellano en todo el Estado, y además el catalán, el gallego, el euskera, el valenciano y el aranés en sus comunidades.")],
      dict(qa=CO_QA, tf=CO_TF, topic="la Constitución y la Corona", w_roman=3, w_count=1),
      [C.pr(CONST, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 18), C.pr(REY, "¿Quién o qué es %s?", "¿Quién o qué es esto: %s?", 12),
       (22, fiesta_maker), (14, anos_maker)] + C.grp(G_SIMB, 18, 12)),
    U("cortes-generales-y-gobierno", 2, "Las Cortes Generales y el Gobierno: prueba CCSE", "Cortes y Gobierno",
      "Preguntas de práctica para la prueba CCSE sobre el Congreso, el Senado, el Gobierno, el presidente del Gobierno y los poderes del Estado.",
      "350 diputados, investidura en el Congreso", "Cortes Generales, Congreso y Senado, Gobierno y Moncloa, investidura, moción de censura, jueces y Tribunal Constitucional.",
      "Las Cortes Generales, el Gobierno y la separación de poderes",
      ["Las <b>Cortes Generales</b> son el <b>Congreso de los Diputados</b> (350 diputados, cuatro años) y el <b>Senado</b>, la cámara territorial. Aprueban las leyes.",
       "El <b>presidente del Gobierno</b> es investido por el <b>Congreso</b> y nombrado por el rey. Su sede es el <b>palacio de la Moncloa</b>.",
       "Hay separación de poderes: <b>legislativo</b> (Cortes), <b>ejecutivo</b> (Gobierno) y <b>judicial</b> (jueces independientes). El <b>Tribunal Constitucional</b> controla las leyes."],
      [("Una moción de censura obtiene 180 votos. ¿Prospera?", ["Necesita mayoría absoluta: 176 de 350", "180 es más que 176"], "Sí")],
      ["Creer que el presidente del Gobierno se elige directamente; lo elige el Congreso.", "Confundir la Moncloa (Gobierno) con la Zarzuela (reyes).",
       "Creer que el Tribunal Supremo y el Tribunal Constitucional son lo mismo."],
      [("¿Qué hace el Senado?", "Revisa las leyes, representa a los territorios y participa en decisiones como la reforma de la Constitución."),
       ("¿Puede el Gobierno caer antes de cuatro años?", "Sí, si prospera una moción de censura o si el presidente disuelve las Cortes y convoca elecciones.")],
      dict(qa=CG_QA, tf=CG_TF, topic="las Cortes y el Gobierno", w_roman=3, w_count=1),
      [C.pr(ORG, "¿Qué es %s?", "¿Qué institución es esta: %s?", 18), C.pr(SEDE, "¿Qué es %s?", "¿Qué edificio es este: %s?", 8),
       C.pr(FUNC, "¿Quién se encarga de %s?", "¿Qué hace %s?", 12), (12, mocion_maker), (12, invest_maker), (10, anos_maker), (10, fiesta_maker)] + C.grp(G_PODER, 18, 12)),
    U("elecciones-y-participacion", 3, "Elecciones y participación: prueba CCSE", "Elecciones y participación",
      "Preguntas de práctica para la prueba CCSE sobre el derecho al voto, las elecciones generales, municipales y europeas y la participación ciudadana.",
      "Votar a partir de los 18 años", "Sufragio universal, tipos de elecciones, alcaldes y concejales, mesas electorales, referéndum e iniciativa legislativa popular.",
      "Las elecciones y la participación de los ciudadanos",
      ["Se vota a partir de los <b>18 años</b>. El voto es <b>universal, libre, igual, directo y secreto</b>, pero <b>no es obligatorio</b>.",
       "Hay elecciones <b>generales</b> y <b>municipales</b> (cada cuatro años), <b>autonómicas</b> y <b>europeas</b> (cada cinco años). Los concejales eligen al <b>alcalde</b>.",
       "Los ciudadanos también participan con el <b>referéndum</b>, la <b>iniciativa legislativa popular</b> (500.000 firmas) y el <b>derecho de petición</b>."],
      [("Elecciones municipales en 2027. ¿Cuándo son las siguientes?", ["Las municipales son cada cuatro años", "2027 + 4 = 2031"], "En 2031")],
      ["Creer que el alcalde se elige directamente; lo eligen los concejales.", "Creer que votar es obligatorio.",
       "Creer que ningún extranjero puede votar; los ciudadanos de la UE votan en las municipales."],
      [("¿Pueden votar los extranjeros que no son de la UE?", "En las municipales pueden votar los nacionales de países con acuerdo de reciprocidad, con requisitos de residencia."),
       ("¿Qué pasa si me toca estar en una mesa electoral?", "Es obligatorio acudir, salvo una causa justificada que debes comunicar a la Junta Electoral de Zona.")],
      dict(qa=EL_QA, tf=EL_TF, topic="las elecciones", w_roman=3, w_count=1),
      [C.pr(PART, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 18), (22, edad_maker), (16, prox_maker), (8, ilp_maker), (10, anos_maker)] + C.grp(G_ELEC, 18, 12)),
]
