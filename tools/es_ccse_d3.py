# -*- coding: utf-8 -*-
"""CCSE, tarea 3: organización territorial y geografía (drv.py es-ccse organizacion-territorial-y-geografia)."""
import drv
import es_cit_c as C
from sci_common import item
from us_dmv import near


def U(*a, **k):
    return drv.U("es-ccse", *a, **k)


# ================================================================ 6. Comunidades autónomas y provincias
CCAA = [
    ("Andalucía", "Sevilla"), ("Aragón", "Zaragoza"), ("el Principado de Asturias", "Oviedo"), ("las Illes Balears", "Palma"),
    ("Cantabria", "Santander"), ("Castilla y León", "Valladolid"), ("Castilla-La Mancha", "Toledo"), ("Cataluña", "Barcelona"),
    ("la Comunitat Valenciana", "Valencia"), ("Extremadura", "Mérida"), ("Galicia", "Santiago de Compostela"), ("la Comunidad de Madrid", "Madrid"),
    ("la Región de Murcia", "Murcia"), ("la Comunidad Foral de Navarra", "Pamplona"), ("el País Vasco", "Vitoria-Gasteiz"), ("La Rioja", "Logroño"),
]
PROV = [
    ("Almería", "Andalucía"), ("Cádiz", "Andalucía"), ("Córdoba", "Andalucía"), ("Granada", "Andalucía"), ("Huelva", "Andalucía"), ("Jaén", "Andalucía"),
    ("Málaga", "Andalucía"), ("Sevilla", "Andalucía"), ("Huesca", "Aragón"), ("Teruel", "Aragón"), ("Zaragoza", "Aragón"), ("Asturias", "el Principado de Asturias"),
    ("Illes Balears", "las Illes Balears"), ("Las Palmas", "Canarias"), ("Santa Cruz de Tenerife", "Canarias"), ("Cantabria", "Cantabria"),
    ("Ávila", "Castilla y León"), ("Burgos", "Castilla y León"), ("León", "Castilla y León"), ("Palencia", "Castilla y León"), ("Salamanca", "Castilla y León"),
    ("Segovia", "Castilla y León"), ("Soria", "Castilla y León"), ("Valladolid", "Castilla y León"), ("Zamora", "Castilla y León"),
    ("Albacete", "Castilla-La Mancha"), ("Ciudad Real", "Castilla-La Mancha"), ("Cuenca", "Castilla-La Mancha"), ("Guadalajara", "Castilla-La Mancha"),
    ("Toledo", "Castilla-La Mancha"), ("Barcelona", "Cataluña"), ("Girona", "Cataluña"), ("Lleida", "Cataluña"), ("Tarragona", "Cataluña"),
    ("Alicante", "la Comunitat Valenciana"), ("Castellón", "la Comunitat Valenciana"), ("Valencia", "la Comunitat Valenciana"),
    ("Badajoz", "Extremadura"), ("Cáceres", "Extremadura"), ("A Coruña", "Galicia"), ("Lugo", "Galicia"), ("Ourense", "Galicia"), ("Pontevedra", "Galicia"),
    ("Madrid", "la Comunidad de Madrid"), ("Murcia", "la Región de Murcia"), ("Navarra", "la Comunidad Foral de Navarra"), ("Álava", "el País Vasco"),
    ("Gipuzkoa", "el País Vasco"), ("Bizkaia", "el País Vasco"), ("La Rioja", "La Rioja"),
]
INST = [
    ("el ayuntamiento", "la institución que gobierna el municipio, con el alcalde y los concejales"),
    ("la diputación provincial", "la institución que ayuda a los municipios de una provincia"),
    ("el estatuto de autonomía", "la norma institucional básica de cada comunidad autónoma"),
    ("el delegado del Gobierno", "quien representa al Gobierno de España en una comunidad autónoma"),
    ("el parlamento autonómico", "la asamblea elegida por los ciudadanos de una comunidad autónoma"),
    ("el presidente de la comunidad autónoma", "quien dirige el gobierno de una comunidad autónoma"),
    ("el cabildo insular", "el gobierno de cada isla en Canarias"),
    ("el consell insular", "el gobierno de cada isla en las Illes Balears"),
    ("el padrón municipal", "el registro de los vecinos de un municipio"),
    ("la ciudad autónoma", "el estatus especial de Ceuta y Melilla"),
]
G_COMP = {
    "una competencia del Estado": ["las relaciones internacionales", "la defensa y las Fuerzas Armadas", "la nacionalidad y la inmigración", "la moneda",
                                   "la Administración de Justicia"],
    "una competencia que gestionan las comunidades autónomas": ["la sanidad pública", "la educación", "los servicios sociales", "el turismo de la comunidad",
                                                                 "la agricultura de la comunidad"],
    "una competencia de los ayuntamientos": ["la recogida de basuras", "el alumbrado público", "el padrón municipal", "los parques del municipio",
                                             "las licencias de obras", "el transporte urbano"],
}
G_LENG = {
    "una comunidad con una lengua cooficial además del castellano": ["Cataluña", "Galicia", "el País Vasco", "la Comunitat Valenciana", "las Illes Balears",
                                                                    "la Comunidad Foral de Navarra"],
    "una comunidad donde solo el castellano es lengua oficial": ["Andalucía", "Castilla y León", "Extremadura", "la Comunidad de Madrid", "la Región de Murcia",
                                                                 "Castilla-La Mancha", "Cantabria", "La Rioja"],
}
TE_QA = [
    ("¿Cuántas comunidades autónomas hay en España?", "17", ["15", "19", "50"], "Además hay dos ciudades autónomas: Ceuta y Melilla."),
    ("¿Cuántas provincias hay en España?", "50", ["17", "52", "40"], "Cada provincia tiene una diputación provincial o una institución equivalente."),
    ("¿Cuáles son las dos ciudades autónomas?", "Ceuta y Melilla", ["Madrid y Barcelona", "Sevilla y Granada", "Palma y Las Palmas"],
     "Están en el norte de África."),
    ("¿Cómo se llama la norma básica de cada comunidad autónoma?", "El estatuto de autonomía", ["El padrón municipal", "La declaración de la renta",
     "El código de circulación"], "Lo aprueban las Cortes Generales como ley orgánica."),
    ("¿Quién gobierna un municipio?", "El ayuntamiento, con el alcalde y los concejales", ["El delegado del Gobierno", "El rey", "El Tribunal Supremo"],
     "Los concejales se eligen cada cuatro años."),
    ("¿Cuál es la capital de España?", "Madrid", ["Barcelona", "Sevilla", "Toledo"], "Es también la capital de la Comunidad de Madrid."),
    ("¿Qué comunidad autónoma tiene más provincias?", "Castilla y León, con nueve", ["Andalucía, con siete", "Cataluña, con cinco", "Galicia, con seis"],
     "Andalucía tiene ocho provincias."),
    ("¿Cuántas provincias tiene Andalucía?", "Ocho", ["Seis", "Nueve", "Cuatro"], "Almería, Cádiz, Córdoba, Granada, Huelva, Jaén, Málaga y Sevilla."),
    ("¿Qué comunidades autónomas son archipiélagos?", "Las Illes Balears y Canarias", ["Galicia y Asturias", "Murcia y Valencia", "Cantabria y Navarra"],
     "En Canarias cada isla tiene un cabildo; en Baleares, un consell."),
    ("¿Dónde tiene su sede el Parlamento de Canarias?", "En Santa Cruz de Tenerife", ["En Las Palmas de Gran Canaria", "En Madrid", "En Sevilla"],
     "Canarias tiene la capitalidad compartida entre Santa Cruz de Tenerife y Las Palmas de Gran Canaria."),
]
TE_TF = [
    "en España hay [17|15|19|50] comunidades autónomas",
    "en España hay [50|17|52|40] provincias",
    "las ciudades autónomas son [Ceuta y Melilla|Madrid y Barcelona|Sevilla y Cádiz|Palma e Ibiza]",
    "la capital de Galicia es [Santiago de Compostela|A Coruña|Vigo|Lugo]",
    "la capital del País Vasco es [Vitoria-Gasteiz|Bilbao|San Sebastián|Pamplona]",
    "la capital de Extremadura es [Mérida|Badajoz|Cáceres|Plasencia]",
    "la capital de Castilla-La Mancha es [Toledo|Albacete|Ciudad Real|Cuenca]",
    "Castilla y León tiene [nueve|ocho|cinco|cuatro] provincias",
    ("Cada comunidad autónoma tiene un estatuto de autonomía.", "Las comunidades autónomas no tienen ninguna norma propia."),
    ("La sanidad y la educación las gestionan sobre todo las comunidades autónomas.", "Los ayuntamientos dirigen las relaciones internacionales."),
    ("Ceuta y Melilla están en el norte de África.", "Ceuta y Melilla están en las Islas Canarias."),
    ("El delegado del Gobierno representa al Gobierno de España en una comunidad.", "El delegado del Gobierno es elegido por los vecinos de un barrio."),
]


def ccaa_maker(R, lv):
    k = R.random()
    if k < 0.45:
        p, c = R.choice(PROV)
        pool = sorted({x[0] for x in CCAA} | {"Canarias"})
        w = near(R, [x for x in pool if x != c], c)
        it = item("¿En qué comunidad autónoma está la provincia de %s?" % p, C.cp(c), [C.cp(x) for x in w], "La provincia de %s está en %s." % (p, c))
    elif k < 0.75:
        c, cap = R.choice(CCAA)
        w = R.sample([x[1] for x in CCAA if x[1] != cap], 3)
        it = item("¿Cuál es la capital de %s?" % c, cap, w, "La capital de %s es %s." % (c, cap))
    else:
        c, cap = R.choice(CCAA)
        w = R.sample([x[0] for x in CCAA if x[0] != c], 3)
        it = item("%s es la capital de qué comunidad autónoma?" % cap, C.cp(c), [C.cp(x) for x in w], "%s es la capital de %s." % (cap, c))
        it["q"] = "¿" + it["q"]
    it["key"] = "/".join(sorted(w))
    return it


def nprov_maker(R, lv):
    cnt = {}
    for p, c in PROV:
        cnt[c] = cnt.get(c, 0) + 1
    c = R.choice(sorted(x for x in cnt if cnt[x] > 1))
    n = cnt[c]
    w = [n + d for d in (-2, -1, 1, 2, 3) if n + d > 0]
    R.shuffle(w)
    nombres = ", ".join(p for p, x in PROV if x == c)
    return item("¿Cuántas provincias tiene %s?" % c, str(n), [str(x) for x in w[:3]], "%s tiene %d provincias: %s." % (C.cp(c), n, nombres))


# ================================================================ 7. Geografía de España
RIO = [
    ("el Tajo", "el río más largo de la península ibérica, que pasa por Toledo y desemboca en Lisboa"),
    ("el Ebro", "el río más caudaloso de España, que pasa por Zaragoza y desemboca en el Mediterráneo"),
    ("el Guadalquivir", "el río que pasa por Córdoba y Sevilla y es navegable hasta Sevilla"),
    ("el Duero", "el río que pasa por Zamora y desemboca en Oporto, en Portugal"),
    ("el Guadiana", "el río que pasa por Mérida y Badajoz y marca parte de la frontera con Portugal"),
    ("el Miño", "el río de Galicia que pasa por Lugo y Ourense"),
    ("el Júcar", "el río que pasa por Cuenca y desemboca en el Mediterráneo"),
    ("el Segura", "el río que pasa por Murcia"),
]
MONTE = [
    ("los Pirineos", "la cordillera que separa España de Francia"),
    ("la cordillera Cantábrica", "las montañas del norte, junto al mar Cantábrico"),
    ("el Sistema Central", "la cordillera que divide la meseta en dos, al norte de Madrid"),
    ("el Sistema Ibérico", "la cordillera del este de la meseta, donde nace el Tajo"),
    ("Sierra Nevada", "la sierra de Granada con el Mulhacén, el pico más alto de la península"),
    ("el Teide", "el volcán de Tenerife, el pico más alto de España"),
]
ISLA = [
    ("Mallorca", "Baleares"), ("Menorca", "Baleares"), ("Ibiza", "Baleares"), ("Formentera", "Baleares"),
    ("Tenerife", "Canarias"), ("Gran Canaria", "Canarias"), ("Lanzarote", "Canarias"), ("Fuerteventura", "Canarias"),
    ("La Palma", "Canarias"), ("La Gomera", "Canarias"), ("El Hierro", "Canarias"),
]
CIUDAD_RIO = [
    ("Zaragoza", "el Ebro"), ("Sevilla", "el Guadalquivir"), ("Córdoba", "el Guadalquivir"), ("Toledo", "el Tajo"), ("Zamora", "el Duero"),
    ("Valladolid", "el Pisuerga"), ("Mérida", "el Guadiana"), ("Badajoz", "el Guadiana"), ("Lugo", "el Miño"), ("Ourense", "el Miño"),
    ("Murcia", "el Segura"), ("Bilbao", "la ría de Bilbao (el Nervión)"), ("Logroño", "el Ebro"), ("Aranjuez", "el Tajo"),
]
G_GEO = {
    "un mar u océano que baña las costas de España": ["el mar Cantábrico", "el océano Atlántico", "el mar Mediterráneo"],
    "un país o territorio que tiene frontera terrestre con España": ["Portugal", "Francia", "Andorra", "Marruecos", "Gibraltar"],
    "una isla de las Islas Canarias": ["Tenerife", "Gran Canaria", "Lanzarote", "Fuerteventura", "La Palma", "La Gomera", "El Hierro"],
    "una isla de las Illes Balears": ["Mallorca", "Menorca", "Ibiza", "Formentera"],
}
NOVEC = ["Italia", "Alemania", "Bélgica", "Suiza", "Argelia", "Túnez", "Reino Unido", "Irlanda", "Países Bajos", "Austria"]
GE_QA = [
    ("¿Cuál es el pico más alto de España?", "El Teide, en Tenerife", ["El Mulhacén, en Granada", "El Aneto, en Huesca", "El Moncayo, en Zaragoza"],
     "Mide unos 3.715 metros."),
    ("¿Cuál es el pico más alto de la península ibérica?", "El Mulhacén", ["El Teide", "El Aneto", "El Veleta"], "Está en Sierra Nevada, en Granada."),
    ("¿Cuál es el río más largo de la península ibérica?", "El Tajo", ["El Ebro", "El Guadalquivir", "El Duero"], "Mide unos 1.000 km y desemboca en Lisboa."),
    ("¿Qué río pasa por Sevilla?", "El Guadalquivir", ["El Tajo", "El Ebro", "El Duero"], "Es navegable desde el mar hasta Sevilla."),
    ("¿Qué cordillera separa España de Francia?", "Los Pirineos", ["La cordillera Cantábrica", "El Sistema Central", "Sierra Nevada"],
     "En los Pirineos también está Andorra."),
    ("¿Cuántas islas principales forman las Islas Canarias?", "Siete", ["Cuatro", "Cinco", "Diez"], "Tenerife, Gran Canaria, Lanzarote, Fuerteventura, La Palma, La Gomera y El Hierro."),
    ("¿Cuál es la isla más grande de las Illes Balears?", "Mallorca", ["Menorca", "Ibiza", "Formentera"], "Su capital, Palma, es la capital de la comunidad."),
    ("¿Con qué países tiene frontera España en la península?", "Con Portugal, Francia y Andorra", ["Con Italia y Francia", "Con Portugal y Marruecos",
     "Solo con Francia"], "También limita con Gibraltar y, en Ceuta y Melilla, con Marruecos."),
    ("¿Qué mar baña la costa norte de España?", "El mar Cantábrico", ["El mar Mediterráneo", "El mar Rojo", "El mar Negro"],
     "Baña Galicia, Asturias, Cantabria y el País Vasco."),
    ("¿Cómo se llama la gran llanura del centro de la península?", "La Meseta", ["La Mancha Alta", "El Valle Central", "La Gran Llanura"],
     "El Sistema Central la divide en Submeseta Norte y Submeseta Sur."),
]
GE_TF = [
    "el pico más alto de España es [el Teide|el Mulhacén|el Aneto|el Veleta]",
    "el río más largo de la península es [el Tajo|el Ebro|el Duero|el Guadalquivir]",
    "Zaragoza está a orillas del [Ebro|Tajo|Duero|Segura]",
    "Toledo está a orillas del [Tajo|Ebro|Guadalquivir|Miño]",
    "los Pirineos separan España de [Francia|Portugal|Italia|Marruecos]",
    "las Islas Canarias tienen [siete|cuatro|cinco|diez] islas principales",
    "el Mulhacén está en [Sierra Nevada|los Pirineos|el Sistema Central|la cordillera Cantábrica]",
    "la isla más grande de Baleares es [Mallorca|Menorca|Ibiza|Formentera]",
    ("El Ebro desemboca en el mar Mediterráneo.", "El Ebro desemboca en el océano Atlántico, en Lisboa."),
    ("Las Islas Canarias están en el océano Atlántico.", "Las Islas Canarias están en el mar Mediterráneo."),
    ("El mar Cantábrico baña la costa norte de España.", "El mar Cantábrico baña la costa de Andalucía."),
    ("Andorra está entre España y Francia.", "Andorra está entre España y Portugal."),
]


def rio_maker(R, lv):
    c, r = R.choice(CIUDAD_RIO)
    if R.random() < 0.6:
        w = near(R, sorted({x[1] for x in CIUDAD_RIO if x[1] != r}), r)
        it = item("¿Qué río pasa por %s?" % c, C.cp(r), [C.cp(x) for x in w], "%s está a orillas de %s." % (c, r.replace("el ", "", 1) if r.startswith("el ") else r))
    else:
        w = R.sample([x[0] for x in CIUDAD_RIO if x[1] != r], 3)
        it = item("¿Por qué ciudad pasa %s?" % r, c, w, "%s pasa por %s." % (C.cp(r), c))
    it["key"] = "/".join(sorted(w))
    return it


def isla_maker(R, lv):
    i, a = R.choice(ISLA)
    if R.random() < 0.5:
        q = "¿A qué archipiélago pertenece la isla de %s?" % i
        return item(q, "A las %s" % ("Islas Canarias" if a == "Canarias" else "Illes Balears"),
                    ["A las %s" % x for x in (("Illes Balears" if a == "Canarias" else "Islas Canarias"), "Azores", "Islas Columbretes")],
                    "%s es una isla de %s." % (i, "Canarias" if a == "Canarias" else "Baleares"))
    otros = [x[0] for x in ISLA if x[1] != a]
    w = R.sample(otros, 3)
    it = item("¿Cuál de estas islas pertenece a %s?" % ("Canarias" if a == "Canarias" else "Baleares"), i, w,
              "%s es de %s; las otras son de %s." % (i, a, "Baleares" if a == "Canarias" else "Canarias"))
    it["key"] = "/".join(sorted(w))
    return it


def vecino_maker(R, lv):
    si = ["Portugal", "Francia", "Andorra", "Marruecos"]
    if R.random() < 0.5:
        a = R.choice(si)
        w = R.sample(NOVEC, 3)
        q = "¿Cuál de estos países tiene frontera terrestre con España?"
    else:
        a = R.choice(NOVEC)
        w = R.sample(si, 3)
        q = "¿Cuál de estos países NO tiene frontera terrestre con España?"
    it = item(q, a, w, "España tiene frontera con Portugal, Francia y Andorra, con Marruecos en Ceuta y Melilla, y con Gibraltar.")
    it["key"] = "/".join(sorted(w))
    return it


UNITS = [
    U("comunidades-autonomas-y-provincias", 6, "Comunidades autónomas y provincias: prueba CCSE", "Comunidades y provincias",
      "Preguntas de práctica para la prueba CCSE sobre la organización territorial: comunidades autónomas y sus capitales, provincias, municipios y competencias.",
      "17 comunidades y 2 ciudades autónomas", "Comunidades autónomas y capitales, 50 provincias, Ceuta y Melilla, ayuntamientos, estatutos y reparto de competencias.",
      "La organización territorial del Estado",
      ["España se organiza en <b>municipios</b>, <b>provincias</b> (50) y <b>comunidades autónomas</b> (17), además de las <b>ciudades autónomas</b> de <b>Ceuta y Melilla</b>.",
       "Cada comunidad tiene un <b>estatuto de autonomía</b>, un parlamento y un gobierno propios. Gestionan sobre todo la <b>sanidad</b> y la <b>educación</b>.",
       "El <b>Estado</b> se ocupa, por ejemplo, de la defensa, la moneda y la nacionalidad; los <b>ayuntamientos</b>, de servicios como la basura o el padrón."],
      [("¿En qué comunidad está la provincia de Teruel?", ["Aragón tiene tres provincias", "Huesca, Teruel y Zaragoza"], "En Aragón")],
      ["Confundir comunidades (17) y provincias (50).", "Creer que Bilbao es la capital del País Vasco; es Vitoria-Gasteiz.",
       "Creer que Ceuta y Melilla son provincias de Andalucía; son ciudades autónomas."],
      [("¿Por qué hay lenguas cooficiales?", "La Constitución protege la riqueza lingüística: el catalán, el gallego, el euskera y otras lenguas son oficiales en sus comunidades."),
       ("¿Dónde hago el padrón?", "En el ayuntamiento del municipio donde vives.")],
      dict(qa=TE_QA, tf=TE_TF, topic="la organización territorial", w_roman=3, w_count=1),
      [(34, ccaa_maker), (8, nprov_maker), C.pr(INST, "¿Qué es %s?", "¿Cómo se llama esto: %s?", 16)] + C.grp(G_COMP, 22, 14) + C.grp(G_LENG, 14, 10)),
    U("geografia-de-espana", 7, "Geografía de España: prueba CCSE", "Geografía de España",
      "Preguntas de práctica para la prueba CCSE sobre la geografía de España: ríos, montañas, islas, mares, países vecinos y ciudades.",
      "Del Teide a los Pirineos", "Ríos y ciudades, cordilleras y picos, Canarias y Baleares, mares, países vecinos y relieve de la península.",
      "La geografía física de España",
      ["España ocupa la mayor parte de la <b>península ibérica</b>, con las <b>Illes Balears</b>, las <b>Islas Canarias</b>, <b>Ceuta</b> y <b>Melilla</b>. En el centro está la <b>Meseta</b>.",
       "Ríos: <b>Tajo</b> (el más largo), <b>Ebro</b> (el más caudaloso), <b>Guadalquivir</b> (Sevilla), <b>Duero</b>, <b>Guadiana</b>. Montañas: <b>Pirineos</b>, <b>Sierra Nevada</b> (Mulhacén).",
       "El pico más alto de España es el <b>Teide</b> (Tenerife). Las costas las bañan el <b>Cantábrico</b>, el <b>Atlántico</b> y el <b>Mediterráneo</b>."],
      [("¿Qué río pasa por Zaragoza?", ["Zaragoza está en el valle del Ebro"], "El Ebro")],
      ["Confundir el Teide (pico más alto de España) con el Mulhacén (más alto de la península).", "Creer que el Ebro es el río más largo; es el Tajo.",
       "Creer que España tiene frontera con Italia."],
      [("¿Cuál es el clima de España?", "Es variado: oceánico en el norte, mediterráneo en la costa este y sur, continental en el interior y subtropical en Canarias."),
       ("¿Dónde está Gibraltar?", "En el sur de la península, junto al estrecho de Gibraltar. Es un territorio británico.")],
      dict(qa=GE_QA, tf=GE_TF, topic="la geografía de España", w_roman=3, w_count=1),
      [C.pr(RIO, "¿Qué es %s?", "¿Qué río es este: %s?", 14), C.pr(MONTE, "¿Qué es %s?", "¿De qué se trata: %s?", 10),
       (22, rio_maker), (16, isla_maker), (14, vecino_maker), (16, ccaa_maker)] + C.grp(G_GEO, 16, 10)),
]
