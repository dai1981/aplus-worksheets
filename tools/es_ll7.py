# -*- coding: utf-8 -*-
"""Lengua 1.º y 2.º de ESO。"""
from es_len import I, std5
from es_sci import it, gq
from ela_common import item_cs
import es_len_gen as G
import es_len_lex as L
import es_metrica as M
import es_ll5

# ------------------------------------------------------------ 1.º ESO: categorías gramaticales
CAT = [("El <u>perro</u> ladra.", "sustantivo"), ("Tengo una casa <u>enorme</u>.", "adjetivo"), ("<u>Aquella</u> montaña es alta.", "determinante"),
       ("<u>Nosotros</u> llegamos pronto.", "pronombre"), ("Mi hermano <u>estudia</u> mucho.", "verbo"), ("Vive <u>lejos</u> de aquí.", "adverbio"),
       ("El libro está <u>sobre</u> la mesa.", "preposición"), ("Quiero ir, <u>pero</u> llueve.", "conjunción"), ("<u>¡Ay!</u>, me he cortado.", "interjección"),
       ("La <u>alegría</u> se notaba en su cara.", "sustantivo"), ("Compré <u>tres</u> manzanas.", "determinante"), ("<u>Ella</u> canta en el coro.", "pronombre"),
       ("Lo hizo <u>rápidamente</u>.", "adverbio"), ("Viajamos <u>hacia</u> el sur.", "preposición"), ("Estudia <u>porque</u> quiere aprobar.", "conjunción"),
       ("El cielo está <u>gris</u>.", "adjetivo"), ("Los niños <u>juegan</u> en el patio.", "verbo"), ("<u>¡Ojalá!</u>", "interjección"),
       ("<u>Madrid</u> es la capital.", "sustantivo"), ("<u>Mis</u> amigos son simpáticos.", "determinante"), ("¿Me <u>lo</u> prestas?", "pronombre"),
       ("Llegaremos <u>mañana</u>.", "adverbio"), ("Salió <u>sin</u> abrigo.", "preposición"), ("No es rojo <u>sino</u> naranja.", "conjunción"),
       ("Es una película <u>interesante</u>.", "adjetivo"), ("Ayer <u>llovió</u> mucho.", "verbo"), ("<u>¡Bravo!</u>, lo has conseguido.", "interjección"),
       ("Tiene mucha <u>paciencia</u>.", "sustantivo"), ("<u>Esos</u> zapatos son míos.", "determinante"), ("Esos zapatos son <u>míos</u>.", "pronombre"),
       ("Habla <u>muy</u> bajo.", "adverbio"), ("Trabaja <u>desde</u> las ocho.", "preposición"), ("¿Prefieres té <u>o</u> café?", "conjunción"),
       ("Llevaba una chaqueta <u>azul</u>.", "adjetivo"), ("Mañana <u>iremos</u> al museo.", "verbo"), ("<u>¡Uf!</u>, qué calor.", "interjección"),
       ("El <u>río</u> baja crecido.", "sustantivo"), ("<u>Algunos</u> alumnos faltaron.", "determinante"), ("<u>Alguien</u> llama a la puerta.", "pronombre"),
       ("<u>Quizás</u> venga.", "adverbio")]
CAT_G = {"los sustantivos": ["mesa", "felicidad", "Sevilla", "rebaño", "lápiz", "miedo", "ciudad", "ordenador"],
         "los verbos": ["corríamos", "saltar", "habían dicho", "leyendo", "escribiré", "pensaba", "durmió", "cantad"],
         "los adverbios": ["aquí", "siempre", "despacio", "nunca", "bastante", "tampoco", "quizás", "ayer"],
         "las preposiciones": ["ante", "bajo", "hacia", "según", "tras", "mediante", "durante", "contra"],
         "las conjunciones": ["pero", "aunque", "porque", "sino", "ni", "pues", "si", "o"]}

# ------------------------------------------------------------ el sintagma
SINT = [("la casa de mi abuela", "sintagma nominal", "casa"), ("muy contento", "sintagma adjetival", "contento"), ("bastante lejos", "sintagma adverbial", "lejos"),
        ("en el jardín", "sintagma preposicional", "en"), ("come manzanas", "sintagma verbal", "come"), ("un perro grande", "sintagma nominal", "perro"),
        ("demasiado caro", "sintagma adjetival", "caro"), ("muy cerca", "sintagma adverbial", "cerca"), ("con su hermano", "sintagma preposicional", "con"),
        ("lee un libro", "sintagma verbal", "lee"), ("las flores rojas", "sintagma nominal", "flores"), ("lleno de agua", "sintagma adjetival", "lleno"),
        ("tan pronto", "sintagma adverbial", "pronto"), ("hacia el norte", "sintagma preposicional", "hacia"), ("canta canciones", "sintagma verbal", "canta"),
        ("mi amigo Pedro", "sintagma nominal", "amigo"), ("orgulloso de su hija", "sintagma adjetival", "orgulloso"), ("muy mal", "sintagma adverbial", "mal"),
        ("sin azúcar", "sintagma preposicional", "sin"), ("escribe cartas a su madre", "sintagma verbal", "escribe"), ("aquellos días felices", "sintagma nominal", "días"),
        ("bastante alto", "sintagma adjetival", "alto"), ("demasiado tarde", "sintagma adverbial", "tarde"), ("para ti", "sintagma preposicional", "para")]
SINT_T = [(a, b) for a, b, _ in SINT]


def nucleo_s(R):
    s, t, n = R.choice(SINT)
    ws = [w for w in s.split(" ") if w != n]
    ws += [w for w in ["muy", "el", "de", "mi"] if w not in s.split(" ")]
    wr = list(dict.fromkeys(ws))[:3]
    if len(wr) < 3:
        return None
    return it("¿Cuál es el núcleo del %s %s?" % (t, gq(s)), n, wr, "En el %s, el núcleo es %s." % (t, gq(n)))


# ------------------------------------------------------------ formas no personales
VNP = ["cantar", "saltar", "bailar", "estudiar", "trabajar", "comer", "beber", "correr", "aprender", "vivir", "subir", "partir", "escribir", "abrir",
       "romper", "volver", "hacer", "decir", "poner", "ver", "ir", "leer", "traer", "venir", "poder"]


def fnp_q(R):
    v = R.choice(VNP)
    k = R.choice(["gerundio", "participio"])
    a = L.gerundio(v) if k == "gerundio" else L.participio(v)
    reg_g = v[:-2] + ("ando" if v.endswith("ar") else "iendo")
    reg_p = v[:-2] + ("ado" if v.endswith("ar") else "ido")
    wr = [L.participio(v) if k == "gerundio" else L.gerundio(v), reg_g if k == "gerundio" else reg_p, v]
    wr = [x for x in dict.fromkeys(wr) if x != a]
    if len(wr) < 3:
        wr.append(L.conj(v, "presente", 2))
    wr = [x for x in dict.fromkeys(wr) if x != a][:3]
    return it("¿Cuál es el %s de %s?" % (k, gq(v)), a, wr, "El %s de %s es %s%s." % (k, gq(v), gq(a), " (irregular)" if a not in (reg_g, reg_p) else ""))


def fnp_which(R):
    v = R.choice(VNP)
    p = R.randrange(6)
    f = R.choice([("infinitivo", v), ("gerundio", L.gerundio(v)), ("participio", L.participio(v)), ("forma personal", L.conj(v, "presente", p))])
    k, x = f
    if k == "forma personal" and x in (v, L.gerundio(v), L.participio(v)):
        return None
    wr = [y for y in ["infinitivo", "gerundio", "participio", "forma personal"] if y != k]
    return it("¿Qué forma verbal es %s?" % gq(x), k, wr, {"infinitivo": "%s termina en -ar, -er o -ir: es el infinitivo.",
                                                          "gerundio": "%s termina en -ando o -iendo: es el gerundio.",
                                                          "participio": "%s es el participio (-ado, -ido o irregular).",
                                                          "forma personal": "%s tiene persona y número: es una forma personal."}[k] % gq(x))


# ------------------------------------------------------------ sujeto
SUJ7 = [("Me encantan las películas de terror.", "las películas de terror"), ("A Lucía le duele la cabeza.", "la cabeza"), ("Llegaron tarde mis primos.", "mis primos"),
        ("Hoy jugamos un partido.", "sujeto omitido (nosotros)"), ("Ayer nevó en la sierra.", "no tiene sujeto (impersonal)"), ("Hay mucha gente en la plaza.", "no tiene sujeto (impersonal)"),
        ("Os gusta el chocolate.", "el chocolate"), ("En el bosque viven muchos animales.", "muchos animales"), ("Hace frío esta mañana.", "no tiene sujeto (impersonal)"),
        ("Compraste un regalo precioso.", "sujeto omitido (tú)"), ("Nos preocupa tu salud.", "tu salud"), ("Por la ventana entraba el sol.", "el sol"),
        ("Se vende piso.", "piso"), ("Leeré ese libro.", "sujeto omitido (yo)"), ("Me molestan los ruidos.", "los ruidos"), ("Llueve desde el lunes.", "no tiene sujeto (impersonal)"),
        ("A mi hermano le gustan los videojuegos.", "los videojuegos"), ("Cantaron muy bien.", "sujeto omitido (ellos o ellas)"), ("Al final del pasillo está el despacho.", "el despacho"),
        ("Es tarde.", "no tiene sujeto (impersonal)"), ("Te sienta bien ese color.", "ese color"), ("Saldremos a las nueve.", "sujeto omitido (nosotros)"),
        ("Faltan dos semanas para las vacaciones.", "dos semanas"), ("Amaneció despejado.", "no tiene sujeto (impersonal)"),
        ("Me duelen los pies.", "los pies"), ("Sonó el timbre del recreo.", "el timbre del recreo"), ("Hubo tormenta anoche.", "no tiene sujeto (impersonal)"),
        ("Volvisteis muy tarde.", "sujeto omitido (vosotros)"), ("A mis padres les encanta el cine.", "el cine"), ("En verano florecen las adelfas.", "las adelfas"),
        ("Graniza en el valle.", "no tiene sujeto (impersonal)"), ("Terminaré el trabajo hoy.", "sujeto omitido (yo)"), ("Nos sobra comida.", "comida"),
        ("Desde el balcón se ve el mar.", "el mar"), ("Hace tres días que no llueve.", "no tiene sujeto (impersonal)"), ("Ganaste la carrera.", "sujeto omitido (tú)"),
        ("Le interesan las ciencias.", "las ciencias"), ("Pasó un coche a toda velocidad.", "un coche"), ("Está nublado.", "no tiene sujeto (impersonal)"),
        ("Bailamos toda la noche.", "sujeto omitido (nosotros)")]


def suj7(R):
    o, s = R.choice(SUJ7)
    cand = ["me", "a Lucía", "hoy", "ayer", "en la sierra", "la plaza", "os", "en el bosque", "esta mañana", "nos", "por la ventana", "sujeto omitido (yo)",
            "sujeto omitido (nosotros)", "no tiene sujeto (impersonal)", "a mi hermano", "te", "para las vacaciones"]
    ws = [w for w in o.rstrip(".").split(" ") if len(w) > 3 and w.lower() not in s]
    pool = [x for x in cand if x != s and x.lower() not in s and (x in o.lower() or x.startswith(("sujeto", "no tiene")))]
    wr = list(dict.fromkeys(pool + ws))
    if len(wr) < 3:
        return None
    return it("¿Cuál es el sujeto de %s?" % gq(o.rstrip(".")), s, R.sample(wr, 3),
              "Preguntamos al verbo y probamos la concordancia: el sujeto es %s." % s if "no tiene" not in s and "omitido" not in s else
              ("Es una oración impersonal: no tiene sujeto." if "no tiene" in s else "El sujeto no aparece, pero se sabe por la terminación del verbo: %s." % s))


TSUJ = [("Llueve mucho.", "oración impersonal"), ("Comimos paella.", "sujeto omitido"), ("Me gustan las fresas.", "sujeto pospuesto (detrás del verbo)"),
        ("Mi primo vive en Lugo.", "sujeto antepuesto (delante del verbo)"), ("Hay tres sillas.", "oración impersonal"), ("Iréis al teatro.", "sujeto omitido"),
        ("Llegó el invierno.", "sujeto pospuesto (detrás del verbo)"), ("Los alumnos aplaudieron.", "sujeto antepuesto (delante del verbo)"), ("Hace mucho calor.", "oración impersonal"),
        ("Escribiste una carta.", "sujeto omitido"), ("Nos encanta el mar.", "sujeto pospuesto (detrás del verbo)"), ("La tienda abre a las diez.", "sujeto antepuesto (delante del verbo)"),
        ("Nieva en la montaña.", "oración impersonal"), ("Leeremos el capítulo.", "sujeto omitido"), ("Faltan tres días.", "sujeto pospuesto (detrás del verbo)"),
        ("El tren salió puntual.", "sujeto antepuesto (delante del verbo)"),
        ("Hubo un examen.", "oración impersonal"), ("Correréis mañana.", "sujeto omitido"), ("Sonó el teléfono.", "sujeto pospuesto (detrás del verbo)"),
        ("Mi gato duerme mucho.", "sujeto antepuesto (delante del verbo)"), ("Graniza.", "oración impersonal"), ("Cantaste muy bien.", "sujeto omitido"),
        ("Le duele la espalda.", "sujeto pospuesto (detrás del verbo)"), ("Las clases empiezan en septiembre.", "sujeto antepuesto (delante del verbo)"),
        ("Está oscuro.", "oración impersonal"), ("Saludamos a la profesora.", "sujeto omitido"), ("Me sobran dos euros.", "sujeto pospuesto (detrás del verbo)"),
        ("Los pájaros cantan al amanecer.", "sujeto antepuesto (delante del verbo)")]

# ------------------------------------------------------------ acentuación (repaso)
INTER = [("¿___ vienes?", "Cuándo", "Cuando"), ("No sé ___ se llama.", "cómo", "como"), ("¿___ has comido?", "Qué", "Que"), ("Dime ___ vives.", "dónde", "donde"),
         ("¡___ calor hace!", "Qué", "Que"), ("¿___ es tu mochila?", "Cuál", "Cual"), ("Me pregunto ___ llegará.", "cuándo", "cuando"), ("¿___ ha llamado?", "Quién", "Quien"),
         ("Lo hice ___ me dijiste.", "como", "cómo"), ("Te llamo ___ llegue.", "cuando", "cuándo"), ("La casa ___ vivo es pequeña.", "donde", "dónde"),
         ("Dijo ___ vendría.", "que", "qué"), ("Es el chico ___ ganó.", "que", "qué"), ("Ese es el amigo con ___ fui.", "quien", "quién"),
         ("¡___ bien cantas!", "Qué", "Que"), ("No entiendo ___ funciona.", "cómo", "como"), ("¿___ cuesta?", "Cuánto", "Cuanto"), ("Come ___ quieras.", "cuanto", "cuánto"),
         ("¿___ te llamas?", "Cómo", "Como"), ("¿De ___ es este libro?", "quién", "quien"), ("Pregúntale ___ quiere.", "qué", "que"), ("¡___ gente hay!", "Cuánta", "Cuanta"),
         ("¿___ prefieres, el rojo o el azul?", "Cuál", "Cual"), ("Ignoro ___ lo hizo.", "quién", "quien"), ("Lo dejé ___ estaba.", "donde", "dónde"), ("¿Hasta ___ llegaremos?", "dónde", "donde"),
         ("Iré ___ pueda.", "cuando", "cuándo"), ("¿Por ___ lloras?", "qué", "que")]


def inter_q(R):
    q, a, b = R.choice(INTER)
    pool = sorted({x for _, x, y in INTER for x in (x, y)} - {a, b})
    pool = [x for x in pool if x[0].isupper() == a[0].isupper() and L.sin_tilde(x.lower()) != L.sin_tilde(a.lower())]
    wr = [b] + R.sample(pool, 2)
    e = "Es interrogativo o exclamativo: lleva tilde." if a != L.sin_tilde(a) else "No pregunta ni exclama: va sin tilde."
    return item_cs("Completa: %s" % q, a, wr, e)


# ------------------------------------------------------------ formación de palabras
FORM = [("panadero", "derivación (sufijo)"), ("deshacer", "derivación (prefijo)"), ("sacapuntas", "composición"), ("aterrizar", "parasíntesis"),
        ("ONU", "sigla"), ("ovni", "acrónimo"), ("librería", "derivación (sufijo)"), ("imposible", "derivación (prefijo)"), ("girasol", "composición"),
        ("enrojecer", "parasíntesis"), ("DNI", "sigla"), ("radar", "acrónimo"), ("cristalero", "derivación (sufijo)"), ("prehistoria", "derivación (prefijo)"),
        ("pelirrojo", "composición"), ("anochecer", "parasíntesis"), ("RAE", "sigla"), ("láser", "acrónimo"), ("felizmente", "derivación (sufijo)"),
        ("submarino", "derivación (prefijo)"), ("rompeolas", "composición"), ("embarcar", "parasíntesis"), ("UE", "sigla"), ("sida", "acrónimo"),
        ("arboleda", "derivación (sufijo)"), ("releer", "derivación (prefijo)"), ("bocacalle", "composición"), ("entristecer", "parasíntesis")]
MORF = [("panaderos", "pan"), ("cantábamos", "cant"), ("florecita", "flor"), ("desordenar", "orden"), ("marinero", "mar"), ("zapatería", "zapat"),
        ("niñas", "niñ"), ("terrestre", "terr"), ("librerías", "libr"), ("deshacer", "hac"), ("leíste", "le"), ("jardinero", "jardin"), ("amablemente", "amabl"),
        ("casitas", "cas"), ("solitario", "sol"), ("dentista", "dent")]


# ------------------------------------------------------------ la comunicación
COMU = [("emisor", "quien envía el mensaje"), ("receptor", "quien recibe el mensaje"), ("mensaje", "la información que se transmite"),
        ("código", "el conjunto de signos y reglas que comparten emisor y receptor"), ("canal", "el medio físico por el que circula el mensaje"),
        ("contexto", "la situación en la que se produce la comunicación"), ("ruido", "lo que dificulta que el mensaje llegue bien")]
FUNC = [("¡Qué alegría me da verte!", "función expresiva"), ("Cierra la puerta, por favor.", "función apelativa"), ("El agua hierve a cien grados.", "función representativa"),
        ("¿Me oyes? ¿Hay alguien ahí?", "función fática"), ("«Casa» es un sustantivo.", "función metalingüística"), ("Verde que te quiero verde.", "función poética"),
        ("Estoy muy cansado.", "función expresiva"), ("Abrid los libros en la página diez.", "función apelativa"), ("Madrid es la capital de España.", "función representativa"),
        ("Hola, ¿qué tal?", "función fática"), ("«Rápidamente» es un adverbio.", "función metalingüística"), ("Tus ojos, dos luceros en la noche.", "función poética"),
        ("¡Ay, qué daño!", "función expresiva"), ("No olvides tu abrigo.", "función apelativa"), ("La Tierra gira alrededor del Sol.", "función representativa"),
        ("Bueno, pues nada, ya hablamos.", "función fática"), ("La palabra «tren» tiene una sílaba.", "función metalingüística"), ("El río de la vida corre sin parar.", "función poética")]

# ------------------------------------------------------------ figuras literarias（1.º ESO）
FIG = [("Sus manos de nieve acariciaban el piano.", "metáfora"), ("Era blanca como la nieve.", "comparación o símil"), ("La blanca nieve cubría el campo.", "epíteto"),
       ("Del salón en el ángulo oscuro.", "hipérbaton"), ("Es tan corto el amor y tan largo el olvido.", "antítesis"), ("Las estrellas parpadean de sueño.", "personificación"),
       ("Érase un hombre a una nariz pegado.", "hipérbole"), ("Por ti la luz, por ti el día, por ti la vida.", "anáfora"), ("El verde césped crecía junto al río.", "epíteto"),
       ("Tu risa, campana de plata.", "metáfora"), ("Lloraba como un niño perdido.", "comparación o símil"), ("Te espero desde hace un siglo.", "hipérbole"),
       ("Mi corazón es un volcán.", "metáfora"), ("Fuego frío, dulce amargura.", "antítesis"), ("El sol se despereza tras los montes.", "personificación"),
       ("Volverán las oscuras golondrinas.", "hipérbaton"), ("La fría nieve caía despacio.", "epíteto"), ("Ágil como una gacela, corría.", "comparación o símil"),
       ("Ya viene el día, ya viene la luz.", "anáfora"), ("El viento susurraba secretos.", "personificación")]

# ------------------------------------------------------------ 2.º ESO: funciones sintácticas
FUN = [("Compré <u>un libro</u>.", "complemento directo"), ("Di el regalo <u>a mi madre</u>.", "complemento indirecto"), ("Confío <u>en ti</u>.", "complemento de régimen"),
       ("Vivimos <u>en Toledo</u>.", "complemento circunstancial"), ("Mi tío es <u>arquitecto</u>.", "atributo"), ("Los niños llegaron <u>cansados</u>.", "complemento predicativo"),
       ("La carta fue escrita <u>por Ana</u>.", "complemento agente"), ("Hablamos <u>de fútbol</u>.", "complemento de régimen"), ("Pinté <u>la valla</u>.", "complemento directo"),
       ("Envié un mensaje <u>a Luis</u>.", "complemento indirecto"), ("Salió <u>por la tarde</u>.", "complemento circunstancial"), ("La sopa está <u>fría</u>.", "atributo"),
       ("Marta volvió <u>contenta</u>.", "complemento predicativo"), ("El cuadro fue pintado <u>por Goya</u>.", "complemento agente"), ("Se acordó <u>de su abuela</u>.", "complemento de régimen"),
       ("Llamé <u>a mi primo</u>.", "complemento directo"), ("Le contó un secreto <u>a su amiga</u>.", "complemento indirecto"), ("Lo hizo <u>con cuidado</u>.", "complemento circunstancial"),
       ("Tu idea parece <u>buena</u>.", "atributo"), ("El equipo terminó <u>agotado</u>.", "complemento predicativo"), ("La ley fue aprobada <u>por el Parlamento</u>.", "complemento agente"),
       ("Pienso <u>en las vacaciones</u>.", "complemento de régimen"), ("Busco <u>mis llaves</u>.", "complemento directo"), ("Preparé la cena <u>a mis padres</u>.", "complemento indirecto"),
       ("Corrió <u>hasta la meta</u>.", "complemento circunstancial"), ("Aquellos años fueron <u>felices</u>.", "atributo"), ("Eligieron <u>delegada</u> a Sara.", "complemento predicativo"),
       ("El ladrón fue detenido <u>por la policía</u>.", "complemento agente"), ("Carece <u>de experiencia</u>.", "complemento de régimen"), ("Saludé <u>a los vecinos</u>.", "complemento directo"),
       ("Escribiré <u>a mis abuelos</u> una postal.", "complemento indirecto"), ("Estudio <u>todos los días</u>.", "complemento circunstancial")]
SUST7 = [("Compré <u>un libro</u>.", "Lo compré."), ("Di el regalo <u>a mi madre</u>.", "Le di el regalo."), ("Pinté <u>la valla</u>.", "La pinté."),
         ("Mi tío es <u>arquitecto</u>.", "Mi tío lo es."), ("Llamé <u>a mi primo</u>.", "Lo llamé."), ("Envié un mensaje <u>a Luis</u>.", "Le envié un mensaje."),
         ("Busco <u>mis llaves</u>.", "Las busco."), ("Preparé la cena <u>a mis padres</u>.", "Les preparé la cena."), ("Saludé <u>a los vecinos</u>.", "Los saludé."),
         ("La sopa está <u>fría</u>.", "La sopa lo está."), ("Leí <u>las noticias</u>.", "Las leí."), ("Conté un cuento <u>a los niños</u>.", "Les conté un cuento."),
         ("Riego <u>las plantas</u>.", "Las riego."), ("Abrimos <u>la ventana</u>.", "La abrimos."), ("Vimos <u>el partido</u>.", "Lo vimos."), ("Ordené <u>los libros</u>.", "Los ordené."),
         ("Pregunté la hora <u>a un señor</u>.", "Le pregunté la hora."), ("Regalaron flores <u>a sus abuelas</u>.", "Les regalaron flores."), ("Esperamos <u>a Marta</u>.", "La esperamos."),
         ("Lavé <u>los platos</u>.", "Los lavé."), ("Dieron un premio <u>a la alumna</u>.", "Le dieron un premio."), ("Escuchamos <u>la canción</u>.", "La escuchamos."),
         ("Mostré las fotos <u>a mis amigos</u>.", "Les mostré las fotos."), ("Encontré <u>el mapa</u>.", "Lo encontré."), ("Visitamos <u>a las tías</u>.", "Las visitamos."),
         ("Devolví el libro <u>a la bibliotecaria</u>.", "Le devolví el libro."), ("Mi hermana parece <u>cansada</u>.", "Mi hermana lo parece."), ("Cerré <u>las puertas</u>.", "Las cerré.")]


def sust7(R):
    o, a = R.choice(SUST7)
    v = a.rstrip(".").split(" ")
    pr = [x for x in ("lo", "la", "los", "las", "le", "les") if x in [w.lower() for w in v]]
    if not pr:
        return None
    p = pr[0]
    alts = [x for x in ("lo", "la", "los", "las", "le", "les") if x != p]
    wr = []
    for x in alts:
        w = " ".join(x if w.lower() == p else w for w in v)
        w = w[0].upper() + w[1:] + "."
        wr.append(w)
    return it("¿Cómo se sustituye lo subrayado por un pronombre? %s" % o, a, R.sample(wr, 3), "Lo subrayado se sustituye por %s: %s" % (gq(p), a))


IMPERS = [("Llueve a cántaros.", "impersonal de fenómeno natural"), ("Anocheció muy pronto.", "impersonal de fenómeno natural"), ("Hay mucha gente.", "impersonal con haber"),
          ("Había dos coches aparcados.", "impersonal con haber"), ("Hace frío.", "impersonal con hacer, ser o estar"), ("Es tarde.", "impersonal con hacer, ser o estar"),
          ("Se vive bien aquí.", "impersonal con se"), ("Se habla de política.", "impersonal con se"), ("Se venden pisos.", "pasiva refleja"), ("Se alquila apartamento.", "pasiva refleja"),
          ("Se busca camarero.", "pasiva refleja"), ("Nieva en la sierra.", "impersonal de fenómeno natural"), ("Hubo un accidente.", "impersonal con haber"),
          ("Está nublado.", "impersonal con hacer, ser o estar"), ("Se trabaja mucho en esta empresa.", "impersonal con se"), ("Se arreglan bicicletas.", "pasiva refleja"),
          ("Truena desde hace una hora.", "impersonal de fenómeno natural"), ("Hace dos años que no lo veo.", "impersonal con hacer, ser o estar"),
          ("Se come bien en ese restaurante.", "impersonal con se"), ("Se compran muebles antiguos.", "pasiva refleja"), ("Mi hermano duerme.", "personal (con sujeto)"),
          ("Los árboles se mueven.", "personal (con sujeto)"), ("Ana se peina.", "personal (con sujeto)"), ("Llegaron los invitados.", "personal (con sujeto)")]
CLAS = [("Mi madre es enfermera.", "copulativa"), ("El niño come fruta.", "predicativa transitiva"), ("El bebé duerme.", "predicativa intransitiva"),
        ("Luis se lava las manos.", "predicativa reflexiva"), ("Ana y Pedro se escriben cartas.", "predicativa recíproca"), ("El puente fue construido en 1900.", "pasiva"),
        ("El cielo está despejado.", "copulativa"), ("Escribo una carta.", "predicativa transitiva"), ("Los pájaros vuelan alto.", "predicativa intransitiva"),
        ("Me miro en el espejo.", "predicativa reflexiva"), ("Los jugadores se abrazaron.", "predicativa recíproca"), ("El ladrón fue detenido.", "pasiva"),
        ("Esa película parece aburrida.", "copulativa"), ("Lucía toca el piano.", "predicativa transitiva"), ("El tren llega tarde.", "predicativa intransitiva"),
        ("Nos peinamos antes de salir.", "predicativa reflexiva"), ("Los dos amigos se saludaron.", "predicativa recíproca"), ("La novela fue escrita por Galdós.", "pasiva"),
        ("Tu hermano es muy alto.", "copulativa"), ("Compramos pan.", "predicativa transitiva"), ("Mi abuela camina despacio.", "predicativa intransitiva"),
        ("Te duchas cada mañana.", "predicativa reflexiva"), ("Las vecinas se ayudan.", "predicativa recíproca"), ("Los premios fueron entregados ayer.", "pasiva")]

# ------------------------------------------------------------ métrica
VERSOS = ["Por la orilla del río", "camina un caracol", "La luna se asoma", "detrás del tejado", "El viento de la tarde", "mueve las hojas secas",
          "Bajo el puente del río viejo", "La niña mira el mar en calma", "Mi abuelo cuenta historias", "junto al fuego de la casa", "Cantaba el gallo al amanecer",
          "Las nubes corren hacia el norte", "Con diez cañones por banda", "Volverán las oscuras golondrinas", "En la plaza del pueblo", "suena una canción",
          "Brilla la estrella en el cielo oscuro", "El mar se lleva mi barca de papel", "Dormía el pueblo en silencio", "Cae la nieve sobre la montaña",
          "Llegaba la noche serena", "y el campo dormía", "El tren se pierde entre los pinos", "Una paloma blanca", "vuela sobre el trigal",
          "Mi corazón es un pájaro", "que canta en la mañana", "Las olas besan la arena dorada", "Pasan los días como hojas", "En el jardín de mi infancia",
          "Bajo la lluvia de abril", "el agua canta en la fuente", "Oscuro está el camino del bosque", "La tarde muere sobre el olivar"]
VERSOS = [v for v in VERSOS if " y " not in " %s " % v.lower() and not v.lower().startswith("y ")]
NOMBRE_V = {2: "bisílabo", 3: "trisílabo", 4: "tetrasílabo", 5: "pentasílabo", 6: "hexasílabo", 7: "heptasílabo", 8: "octosílabo",
            9: "eneasílabo", 10: "decasílabo", 11: "endecasílabo", 12: "dodecasílabo", 13: "tridecasílabo", 14: "alejandrino"}


def met_count(R):
    v = R.choice(VERSOS)
    n, s, adj, t = M.computo(v)
    pasos = "%d sílabas" % n
    if s:
        pasos += ", %s %d sinalefa%s" % ("menos", s, "" if s == 1 else "s")
    if adj:
        pasos += ", %s 1 por terminar en palabra %s" % ("más" if adj > 0 else "menos", "aguda" if adj > 0 else "esdrújula")
    return it("¿Cuántas sílabas métricas tiene el verso %s?" % gq(v), str(t), G.w3(R, str(t), [str(t + d) for d in (-2, -1, 1, 2)]),
              "%s: %s = %d sílabas métricas." % (gq(v), pasos, t))


def met_arte(R):
    v = R.choice(VERSOS)
    t = M.computo(v)[3]
    a = "de arte menor" if t <= 8 else "de arte mayor"
    nm = NOMBRE_V.get(t)
    if R.random() < 0.5 and nm:
        wr = [NOMBRE_V[x] for x in (t - 1, t + 1, t + 3) if x in NOMBRE_V]
        if len(wr) < 3:
            wr.append(NOMBRE_V[t - 2] if t - 2 in NOMBRE_V else "alejandrino")
        return it("¿Cómo se llama un verso como %s?" % gq(v), nm, wr[:3], "Tiene %d sílabas métricas: es un %s." % (t, nm))
    return it("¿El verso %s es de arte mayor o de arte menor?" % gq(v), a, [x for x in ["de arte mayor", "de arte menor", "verso libre", "prosa"] if x != a],
              "Tiene %d sílabas métricas. Hasta 8 son de arte menor; desde 9, de arte mayor." % t)


ESTROFAS = [("pareado", "dos versos que riman entre sí"), ("terceto", "tres versos de arte mayor (ABA)"), ("cuarteto", "cuatro versos de arte mayor con rima ABBA"),
            ("serventesio", "cuatro versos de arte mayor con rima ABAB"), ("redondilla", "cuatro versos de arte menor con rima abba"),
            ("cuarteta", "cuatro versos de arte menor con rima abab"), ("quintilla", "cinco versos de arte menor con dos rimas"),
            ("soneto", "catorce versos endecasílabos: dos cuartetos y dos tercetos"), ("romance", "serie de octosílabos con rima asonante en los pares"),
            ("décima", "diez versos octosílabos"), ("lira", "cinco versos que combinan heptasílabos y endecasílabos")]
RIMAS = [("canción", "corazón"), ("luna", "cuna"), ("casa", "alba"), ("rosa", "hermosa"), ("mar", "cantar"), ("tarde", "arde"), ("cielo", "vuelo"),
         ("vida", "herida"), ("noche", "coche"), ("risa", "brisa"), ("verde", "pierde"), ("sola", "ola"), ("mano", "verano"), ("pino", "camino"),
         ("alma", "calma"), ("fuego", "luego"), ("tierra", "sierra"), ("niña", "viña")]

# ------------------------------------------------------------ semántica
HIPER = [("animal", "perro, gato, caballo"), ("fruta", "manzana, pera, plátano"), ("mueble", "silla, mesa, armario"), ("flor", "rosa, clavel, margarita"),
         ("instrumento musical", "piano, guitarra, violín"), ("deporte", "fútbol, tenis, natación"), ("color", "rojo, azul, verde"), ("prenda de vestir", "camisa, pantalón, falda"),
         ("vehículo", "coche, autobús, moto"), ("árbol", "pino, roble, olmo"), ("herramienta", "martillo, sierra, destornillador"), ("ave", "gorrión, águila, paloma"),
         ("verdura", "lechuga, acelga, espinaca"), ("planeta", "Marte, Venus, Júpiter"), ("metal", "hierro, cobre, oro"), ("pez", "trucha, sardina, merluza")]
CAMPO = {"el campo semántico de la escuela": ["pizarra", "pupitre", "cuaderno", "recreo", "maestra", "examen"],
         "el campo semántico del mar": ["ola", "marea", "orilla", "arrecife", "faro", "espuma"],
         "el campo semántico de la cocina": ["sartén", "horno", "receta", "cazuela", "cucharón", "fogón"],
         "el campo semántico del tiempo atmosférico": ["lluvia", "granizo", "niebla", "tormenta", "nube", "viento"]}
RELS = [("alto / bajo", "antonimia"), ("contento / alegre", "sinonimia"), ("flor / rosa", "hiperonimia"), ("rosa / flor", "hiponimia"),
        ("banco (asiento) / banco (entidad)", "polisemia u homonimia"), ("vaca / baca", "homofonía"), ("comenzar / empezar", "sinonimia"), ("frío / caliente", "antonimia"),
        ("mueble / silla", "hiperonimia"), ("pino / árbol", "hiponimia"), ("hola / ola", "homofonía"), ("rápido / veloz", "sinonimia"), ("subir / bajar", "antonimia"),
        ("deporte / tenis", "hiperonimia"), ("sardina / pez", "hiponimia"), ("tuvo / tubo", "homofonía")]

# ------------------------------------------------------------ casos especiales de tilde
ESPEC = [("Escribe bien: ___ (decimoséptimo / decimoseptimo / décimoséptimo).", "decimoséptimo", ["decimoseptimo", "décimoséptimo", "décimoseptimo"],
          "Las palabras compuestas solo llevan la tilde del último componente si les corresponde: decimoséptimo."),
         ("Escribe bien el adverbio de «fácil»:", "fácilmente", ["facilmente", "fácilménte", "facilménte"], "Los adverbios en -mente conservan la tilde del adjetivo: fácil → fácilmente."),
         ("Escribe bien el adverbio de «rápido»:", "rápidamente", ["rapidamente", "rapidaménte", "rápidaménte"], "Los adverbios en -mente conservan la tilde del adjetivo."),
         ("Escribe bien el adverbio de «lento»:", "lentamente", ["léntamente", "lentaménte", "lentámente"], "«Lento» no lleva tilde, así que «lentamente» tampoco."),
         ("¿Cómo se escribe? Mi hermano ___ (fue / fué) al cine.", "fue", ["fué", "fúe", "Fue."], "«Fue» es monosílabo: no lleva tilde."),
         ("¿Cómo se escribe? El niño ___ (vio / vió) un ciervo.", "vio", ["vió", "vío", "bio"], "«Vio» es monosílabo: no lleva tilde."),
         ("¿Cómo se escribe? Me ___ (dio / dió) un regalo.", "dio", ["dió", "dío", "di o"], "«Dio» es monosílabo: no lleva tilde."),
         ("¿Cómo se escribe? Escribe el ___ (guion / guión) de la obra.", "guion", ["guión", "güion", "guíon"], "«Guion» es monosílabo según la ortografía actual: sin tilde."),
         ("¿Cómo se escribe? ___ (África / Africa) es un continente.", "África", ["Africa", "Áfrika", "Afríca"], "Las mayúsculas también llevan tilde: África."),
         ("¿Cómo se escribe? Viajamos a ___ (Álava / Alava).", "Álava", ["Alava", "Alavá", "Álavá"], "Las mayúsculas también llevan tilde: Álava."),
         ("Escribe bien: ___ (asimismo / asímismo).", "asimismo", ["asímismo", "así mismo es incorrecto", "asímísmo"], "«Asimismo» es una sola palabra llana terminada en vocal: sin tilde."),
         ("¿Cómo se escribe? ___ (Aun / Aún) no ha llegado.", "Aún", ["Aun", "Áun", "Aú n"], "«Aún» lleva tilde cuando significa «todavía»."),
         ("¿Cómo se escribe? Aprobó, ___ (aun / aún) sin estudiar.", "aun", ["aún", "áun", "haun"], "«Aun» sin tilde significa «incluso»."),
         ("¿Cómo se escribe? Vivo ___ (solo / sólo) en un piso.", "solo", ["sólo", "sóló", "soló"], "«Solo» no lleva tilde, ni como adjetivo ni como adverbio, según la norma actual."),
         ("Escribe bien: ___ (tiovivo / tíovivo).", "tiovivo", ["tíovivo", "tiovívo", "tío vivo"], "En las compuestas, el primer componente pierde su tilde: tiovivo."),
         ("Escribe bien: ___ (hispanoamericano / hispánoamericano).", "hispanoamericano", ["hispánoamericano", "hispanoaméricano", "hispano americano"], "Las compuestas solo conservan la tilde del último componente si le corresponde."),
         ("Escribe bien: ___ (cortésmente / cortesmente).", "cortésmente", ["cortesmente", "córtesmente", "cortesménte"], "Los adverbios en -mente conservan la tilde del adjetivo: cortés."),
         ("Escribe bien: ___ (veintidós / veintidos).", "veintidós", ["veintidos", "veíntidos", "véintidós"], "«Veintidós» es aguda terminada en s: lleva tilde."),
         ("¿Cómo se escribe? Ese ___ (truhan / truhán) me engañó.", "truhan", ["truhán", "trúhan", "truan"], "«Truhan» es monosílabo según la ortografía actual: sin tilde."),
         ("Escribe bien: ___ (balompié / balompie).", "balompié", ["balompie", "balómpie", "bálompie"], "«Balompié» es aguda terminada en vocal: lleva tilde.")]

ARG = [("Según la OMS, dormir ocho horas mejora la salud.", "argumento de autoridad"), ("El 70 % de los alumnos prefiere el horario de mañana.", "argumento de datos"),
       ("Mi vecino dejó de fumar y ahora corre maratones.", "argumento de ejemplo"), ("Si no reciclamos, los vertederos se llenarán.", "argumento de causa y consecuencia"),
       ("Igual que una planta necesita agua, un niño necesita cariño.", "argumento de analogía"), ("Todo el mundo sabe que el deporte es bueno.", "argumento de la mayoría"),
       ("Un estudio de la universidad demuestra que leer mejora la memoria.", "argumento de autoridad"), ("Las ventas de libros subieron un 12 % este año.", "argumento de datos"),
       ("Por ejemplo, en Finlandia los alumnos tienen pocos deberes.", "argumento de ejemplo"), ("Como hay más coches, hay más contaminación.", "argumento de causa y consecuencia"),
       ("Del mismo modo que un motor necesita gasolina, el cuerpo necesita comida.", "argumento de analogía"), ("La mayoría de la gente usa el móvil a diario.", "argumento de la mayoría")]
ESTR = [("introducción", "presenta el tema o la tesis"), ("desarrollo", "explica el tema o da los argumentos"), ("conclusión", "resume las ideas o reafirma la tesis"),
        ("tesis", "la idea principal que se defiende"), ("argumentos", "las razones que apoyan la tesis"), ("contraargumento", "una razón contraria a la tesis")]
CONEC = [("Además", "adición"), ("Asimismo", "adición"), ("Sin embargo", "oposición"), ("No obstante", "oposición"), ("Por tanto", "consecuencia"),
         ("En consecuencia", "consecuencia"), ("En primer lugar", "orden"), ("Por último", "orden"), ("Por ejemplo", "ejemplificación"), ("Es decir", "explicación"),
         ("En conclusión", "conclusión"), ("En resumen", "conclusión"), ("Porque", "causa"), ("Ya que", "causa")]

SUBG = [("la epopeya", "subgénero narrativo"), ("el cantar de gesta", "subgénero narrativo"), ("la novela", "subgénero narrativo"), ("el cuento", "subgénero narrativo"),
        ("la leyenda", "subgénero narrativo"), ("la fábula", "subgénero narrativo"), ("la tragedia", "subgénero dramático"), ("la comedia", "subgénero dramático"),
        ("el drama", "subgénero dramático"), ("el entremés", "subgénero dramático"), ("el auto sacramental", "subgénero dramático"), ("la oda", "subgénero lírico"),
        ("la elegía", "subgénero lírico"), ("la égloga", "subgénero lírico"), ("la sátira", "subgénero lírico"), ("la canción", "subgénero lírico")]
SUBG_D = [("la tragedia", "obra con personajes nobles y final desgraciado"), ("la comedia", "obra con personajes corrientes y final feliz"),
          ("el entremés", "pieza teatral breve y cómica"), ("la oda", "poema que alaba algo o a alguien"), ("la elegía", "poema que lamenta una muerte o una pérdida"),
          ("la égloga", "poema de pastores en un paisaje idealizado"), ("la epopeya", "narración en verso de las hazañas de un héroe"),
          ("la fábula", "relato breve con animales y una moraleja"), ("la leyenda", "relato tradicional con un fondo real y elementos fantásticos"),
          ("el auto sacramental", "obra teatral religiosa de un solo acto")]
TEATRO = [("acotación", "indicación del autor sobre cómo actúan o dónde están los personajes"), ("acto", "cada gran parte de una obra de teatro"),
          ("escena", "parte de un acto marcada por la entrada o salida de personajes"), ("diálogo", "conversación entre personajes"),
          ("monólogo", "un personaje habla solo en voz alta"), ("aparte", "comentario que el público oye pero los demás personajes no"),
          ("dramaturgo", "autor de obras de teatro")]


def UNITS(grade):
    if grade == "1-eso":
        return [
            I("G", "las-categorias-gramaticales", "Las categorías gramaticales", "Categorías gramaticales",
              "Reconocer las clases de palabras: sustantivo, adjetivo, determinante, pronombre, verbo, adverbio, preposición, conjunción e interjección.",
              "identificar la categoría de cualquier palabra en una oración",
              "Nueve clases de palabras.", "Variables: sustantivo, adjetivo, determinante, pronombre, verbo. Invariables: adverbio, preposición, conjunción, interjección.",
              ["Las palabras variables cambian de forma: sustantivo, adjetivo, determinante, pronombre y verbo.", "Las invariables no cambian: adverbio, preposición, conjunción e interjección.",
               "Una misma palabra puede cambiar de clase según la oración: «nuestros» es determinante en «nuestros libros» y pronombre en «son nuestros»."],
              [("«Esos zapatos son <u>míos</u>»", ["Sustituye a un nombre."], "pronombre"), ("«Habla <u>muy</u> bajo»", ["Modifica a otro adverbio."], "adverbio")],
              [("Confundir determinante y pronombre.", "El determinante acompaña al nombre; el pronombre lo sustituye."), ("Pensar que «rápido» siempre es adjetivo.", "«Corre rápido»: adverbio.")],
              [("¿Qué es una palabra invariable?", "La que no cambia de género, número ni persona: hoy, con, pero."), ("¿La interjección es una oración?", "Expresa una emoción por sí sola: ¡ay!, ¡bravo!")],
              lambda K: std5(K, [("¿Qué categoría es?", CAT, "¿Qué categoría gramatical es la palabra subrayada? {k}", "¿En qué oración la palabra subrayada es de la categoría «{v}»?"),
                                 ("Clasifica", CAT_G, "¿Cuál de estas palabras está entre {g}?", "¿Cuál de estas palabras NO está entre {g}?"),
                                 ("Más oraciones", CAT, "Indica la clase de la palabra subrayada: {k}", "Busca la oración en la que lo subrayado pertenece a la categoría «{v}».")],
                             ["Hay nueve categorías gramaticales.", "El adverbio es invariable.", "El pronombre sustituye al nombre.", "«Pero» es una conjunción.",
                              "«¡Ay!» es una interjección.", "«Sobre» puede ser una preposición.", "El determinante acompaña al nombre."],
                             [("El adverbio cambia de género.", "Es invariable."), ("El pronombre acompaña al nombre.", "Lo sustituye."), ("«Pero» es una preposición.", "Es una conjunción."),
                              ("«Ayer» es un sustantivo.", "Es un adverbio."), ("Las preposiciones son variables.", "Son invariables."), ("«Gris» es un verbo.", "Es un adjetivo.")],
                             "las categorías gramaticales")),
            I("G", "el-sintagma", "El sintagma y su núcleo", "El sintagma",
              "Reconocer los sintagmas nominal, adjetival, adverbial, preposicional y verbal y su núcleo.",
              "decir de qué tipo es un sintagma y cuál es su núcleo",
              "El núcleo da nombre al sintagma.", "Sustantivo → nominal; adjetivo → adjetival; adverbio → adverbial; preposición → preposicional; verbo → verbal.",
              ["Un sintagma es un grupo de palabras organizado alrededor de un núcleo.", "Si el núcleo es un sustantivo, es nominal (la casa azul); si es un adjetivo, adjetival (muy alto).",
               "El preposicional empieza por una preposición seguida de un término (en el jardín); el verbal tiene un verbo como núcleo."],
              [("«demasiado caro»", ["Núcleo: caro (adjetivo)."], "sintagma adjetival"), ("Núcleo de «la casa de mi abuela»", ["El sustantivo principal."], "casa")],
              [("Decir que el núcleo de «la casa de mi abuela» es «abuela».", "Es casa; «de mi abuela» es un complemento."), ("Confundir adjetival y adverbial.", "Mira si el núcleo es adjetivo o adverbio.")],
              [("¿Qué es el término de un sintagma preposicional?", "Lo que va detrás de la preposición: en <u>el jardín</u>."), ("¿Un sintagma puede tener otro dentro?", "Sí: la casa <u>de mi abuela</u>.")],
              lambda K: std5(K, [("¿Qué sintagma es?", SINT_T, "¿Qué tipo de sintagma es «{k}»?", "¿Cuál es un {v}?"),
                                 ("El núcleo", [(K.F(nucleo_s), 20)]),
                                 ("Más sintagmas", SINT_T, "Clasifica el sintagma «{k}».", "Señala un {v}.")],
                             ["«En el jardín» es un sintagma preposicional.", "El núcleo del sintagma nominal es un sustantivo.", "«Muy contento» es un sintagma adjetival.",
                              "«Bastante lejos» es un sintagma adverbial.", "El núcleo del sintagma verbal es el verbo.", "Un sintagma puede contener otro.", "En «la casa de mi abuela», el núcleo es casa."],
                             [("«En el jardín» es un sintagma nominal.", "Es preposicional."), ("El núcleo del sintagma nominal es un verbo.", "Es un sustantivo."),
                              ("«Muy contento» es un sintagma adverbial.", "Es adjetival."), ("En «la casa de mi abuela», el núcleo es abuela.", "Es casa."),
                              ("Un sintagma no puede contener otro.", "Sí puede."), ("«Come manzanas» es un sintagma nominal.", "Es verbal.")],
                             "el sintagma")),
            I("G", "formas-no-personales-del-verbo", "Las formas no personales del verbo", "Infinitivo, gerundio, participio",
              "Reconocer y formar el infinitivo, el gerundio y el participio, también los irregulares.",
              "formar gerundios y participios y distinguir las formas personales de las no personales",
              "Infinitivo -r, gerundio -ndo, participio -do.", "cantar, cantando, cantado. Irregulares: hecho, dicho, escrito, roto, visto.",
              ["Las formas no personales no indican persona: infinitivo (cantar), gerundio (cantando) y participio (cantado).",
               "Hay participios irregulares: hacer → hecho, decir → dicho, escribir → escrito, romper → roto, volver → vuelto, ver → visto.",
               "Algunos gerundios cambian: leer → leyendo, ir → yendo, decir → diciendo."],
              [("Participio de «romper»", ["Irregular."], "roto"), ("Gerundio de «leer»", ["i → y entre vocales."], "leyendo")],
              [("Decir «rompido».", "Es roto."), ("Decir «leiendo».", "Es leyendo."), ("Decir «escribido».", "Es escrito.")],
              [("¿Para qué sirve el participio?", "Para formar los tiempos compuestos (he cantado) y la pasiva (fue cantado)."), ("¿Las formas no personales tienen tiempo?", "No tienen persona ni tiempo propio.")],
              lambda K: std5(K, [("Gerundio y participio", [(K.F(fnp_q), 20)]), ("¿Qué forma es?", [(K.F(fnp_which), 20)]), ("Más formas", [(K.F(fnp_q), 10), (K.F(fnp_which), 10)])],
                             ["El participio de «hacer» es hecho.", "El gerundio de «leer» es leyendo.", "«Cantar» es un infinitivo.", "El gerundio termina en -ndo.",
                              "Las formas no personales no tienen persona.", "El participio de «romper» es roto.", "El gerundio de «ir» es yendo."],
                             [("El participio de «romper» es rompido.", "Es roto."), ("El gerundio de «leer» es leiendo.", "Es leyendo."), ("«Cantando» es un participio.", "Es un gerundio."),
                              ("Las formas no personales indican la persona.", "No la indican."), ("El participio de «escribir» es escribido.", "Es escrito."), ("El gerundio termina en -do.", "Termina en -ndo.")],
                             "las formas no personales")),
            I("G", "el-sujeto-y-sus-tipos", "El sujeto y sus tipos", "El sujeto",
              "Reconocer el sujeto (también pospuesto y omitido) y las oraciones impersonales.",
              "encontrar el sujeto aunque vaya detrás del verbo o no aparezca, y reconocer las oraciones sin sujeto",
              "El sujeto concuerda con el verbo.", "Me gustan las fresas: sujeto «las fresas». Llueve: sin sujeto.",
              ["El sujeto concuerda en número y persona con el verbo: me gusta el libro / me gustan los libros.", "Puede ir detrás del verbo (pospuesto) o no aparecer (omitido): Comimos (nosotros).",
               "Las oraciones impersonales no tienen sujeto: llueve, hay gente, hace frío."],
              [("Sujeto de «A Lucía le duele la cabeza»", ["¿Qué le duele? la cabeza (concuerda)."], "la cabeza"), ("«Hay mucha gente»", ["Haber impersonal."], "no tiene sujeto")],
              [("Pensar que «A Lucía» es el sujeto.", "Es complemento indirecto; el sujeto es «la cabeza»."), ("Decir «habían muchas personas».", "Haber impersonal va en singular: había.")],
              [("¿Cómo encuentro el sujeto?", "Cambia el número del verbo: lo que también cambia es el sujeto."), ("¿Qué es un sujeto omitido?", "El que no aparece pero se sabe por la terminación del verbo.")],
              lambda K: std5(K, [("¿Cuál es el sujeto?", [(K.F(suj7), 20)]), ("¿Dónde está el sujeto?", TSUJ, "¿Cómo es el sujeto de esta oración? {k}", "¿Qué oración corresponde a «{v}»?"),
                                 ("Más oraciones", [(K.F(suj7), 12), (K.P(TSUJ, "Clasifica el sujeto de esta oración: {k}", None, match=False), 8)])],
                             ["En «Me gustan las fresas», el sujeto es las fresas.", "«Llueve» es una oración impersonal.", "El sujeto concuerda con el verbo.",
                              "En «Comimos paella», el sujeto está omitido.", "El sujeto puede ir detrás del verbo.", "«Hay» impersonal va en singular.", "«Hace frío» no tiene sujeto."],
                             [("En «Me gustan las fresas», el sujeto es «me».", "Es las fresas."), ("«Llueve» tiene sujeto.", "Es impersonal."), ("Se dice «habían muchas personas».", "Se dice «había»."),
                              ("El sujeto siempre va delante del verbo.", "Puede ir detrás."), ("En «A Lucía le duele la cabeza», el sujeto es Lucía.", "Es la cabeza."),
                              ("El sujeto omitido no existe.", "No aparece, pero se deduce del verbo.")],
                             "el sujeto")),
            I("O", "la-acentuacion", "La acentuación", "La acentuación",
              "Aplicar las reglas generales de acentuación, la tilde en los hiatos y en interrogativos y exclamativos.",
              "poner la tilde según las reglas generales, en los hiatos y en qué, cómo, cuándo, dónde, quién",
              "Reglas generales, hiatos y diacríticas.", "camión, árbol, pájaro; país, río; ¿Qué quieres? / Dijo que sí.",
              ["Agudas con tilde si terminan en vocal, n o s; llanas si no terminan así; esdrújulas siempre.", "La í y la ú tónicas junto a a, e, o llevan tilde aunque no lo pida la regla: país, búho.",
               "Qué, cómo, cuándo, dónde, quién, cuál, cuánto llevan tilde cuando preguntan o exclaman, también en preguntas indirectas."],
              [("No sé ___ vendrá (cuándo / cuando)", ["Pregunta indirecta."], "cuándo"), ("Te llamo ___ llegue (cuándo / cuando)", ["No pregunta."], "cuando")],
              [("Escribir «examen» con tilde.", "Llana en n: sin tilde."), ("Olvidar la tilde en «No sé dónde está».", "Pregunta indirecta: dónde.")],
              [("¿Las mayúsculas llevan tilde?", "Sí: Álvaro, África."), ("¿«Solo» lleva tilde?", "Según la norma actual, no.")],
              lambda K: std5(K, [("Reglas generales", [(K.F(G.needs_tilde), 10), (K.F(G.why_tilde), 10)]), ("Interrogativos y exclamativos", [(K.F(inter_q), 20)]),
                                 ("Hiatos y diacríticas", [(K.F(es_ll5.hiato_tilde), 10), (K.F(es_ll5.diac_q), 10)])],
                             ["«País» lleva tilde por el hiato.", "Las esdrújulas siempre llevan tilde.", "«Cuándo» lleva tilde en las preguntas.", "En «No sé dónde está», dónde lleva tilde.",
                              "Las mayúsculas llevan tilde.", "«Examen» no lleva tilde.", "«Té» lleva tilde cuando es la bebida."],
                             [("«País» no lleva tilde.", "Lleva tilde por el hiato."), ("En «No sé dónde está», donde va sin tilde.", "Lleva tilde: pregunta indirecta."),
                              ("Las mayúsculas no llevan tilde.", "Sí la llevan."), ("«Examen» lleva tilde.", "Es llana en n: sin tilde."),
                              ("«Cuando» siempre lleva tilde.", "Solo cuando pregunta o exclama."), ("Las esdrújulas llevan tilde solo si terminan en n o s.", "La llevan siempre.")],
                             "la acentuación")),
            I("V", "la-formacion-de-palabras", "La formación de palabras", "Formación de palabras",
              "Distinguir derivación, composición, parasíntesis, siglas y acrónimos, y reconocer el lexema.",
              "decir cómo se ha formado una palabra y encontrar su lexema",
              "Lexema + morfemas.", "Derivación: pan-adero. Composición: saca-puntas. Parasíntesis: a-terr-izar. Sigla: ONU. Acrónimo: ovni.",
              ["El lexema lleva el significado (pan-); los morfemas añaden información (-adero, -s).", "Derivación: lexema + prefijo o sufijo. Composición: dos lexemas (girasol).",
               "Parasíntesis: prefijo y sufijo a la vez (en-roj-ecer) o composición + derivación. Siglas: iniciales (ONU). Acrónimos: se leen como palabra (ovni)."],
              [("«anochecer»", ["a + noche + cer a la vez."], "parasíntesis"), ("Lexema de «panaderos»", ["pan-"], "pan")],
              [("Pensar que «aterrizar» es derivada simple.", "Lleva prefijo y sufijo a la vez: parasíntesis."), ("Confundir sigla y acrónimo.", "La sigla se deletrea (DNI); el acrónimo se lee como palabra (ovni).")],
              [("¿Qué es un morfema flexivo?", "El que indica género, número, persona o tiempo: -s, -a, -mos."), ("¿«Ovni» es una sigla?", "Es un acrónimo: se lee como una palabra.")],
              lambda K: std5(K, [("¿Cómo se formó?", FORM, "¿Cómo se ha formado la palabra «{k}»?", "¿Qué palabra se ha formado por {v}?"),
                                 ("El lexema", MORF, "¿Cuál es el lexema de «{k}»?", None, dict(fe="El lexema de {k} es {v}", extra=("pan", "flor", "-ero", "-s", "des-"))),
                                 ("Más palabras", FORM, "Indica el procedimiento de formación de «{k}».", "Señala una palabra formada por {v}.")],
                             ["«Girasol» se ha formado por composición.", "«Aterrizar» es parasintética.", "«ONU» es una sigla.", "«Ovni» es un acrónimo.",
                              "El lexema lleva el significado.", "«Panadero» se ha formado por derivación.", "«Imposible» tiene un prefijo."],
                             [("«Girasol» se ha formado por derivación.", "Por composición."), ("«ONU» es un acrónimo.", "Es una sigla."), ("El morfema lleva el significado principal.", "Lo lleva el lexema."),
                              ("«Aterrizar» se forma solo con un sufijo.", "Lleva prefijo y sufijo: parasíntesis."), ("«Panadero» es compuesta.", "Es derivada."),
                              ("«Ovni» se deletrea letra a letra.", "Se lee como una palabra.")],
                             "la formación de palabras")),
            I("E", "la-comunicacion-y-las-funciones-del-lenguaje", "La comunicación y las funciones del lenguaje", "Funciones del lenguaje",
              "Reconocer los elementos de la comunicación y las funciones del lenguaje.",
              "identificar emisor, receptor, mensaje, código, canal y contexto, y las seis funciones del lenguaje",
              "Seis elementos y seis funciones.", "Expresiva, apelativa, representativa, fática, metalingüística y poética.",
              ["En toda comunicación hay emisor, receptor, mensaje, código, canal y contexto.", "Según la intención, el lenguaje cumple funciones: expresiva (sentimientos), apelativa (pedir u ordenar), representativa (informar).",
               "Fática (comprobar el canal: ¿me oyes?), metalingüística (hablar de la lengua) y poética (embellecer el mensaje)."],
              [("«Cierra la puerta.»", ["Pide algo al receptor."], "función apelativa"), ("«"+"Casa» es un sustantivo.»", ["Habla de la lengua."], "función metalingüística")],
              [("Confundir expresiva y apelativa.", "Expresiva: el emisor; apelativa: el receptor."), ("Pensar que el canal es el idioma.", "El idioma es el código; el canal es el medio (aire, papel).")],
              [("¿Un mensaje puede tener varias funciones?", "Sí, aunque suele predominar una."), ("¿Qué es el código?", "El conjunto de signos y reglas que comparten emisor y receptor, como una lengua.")],
              lambda K: std5(K, [("Elementos", COMU, "En la comunicación, ¿qué es el {k}?", "¿Qué término corresponde a esta definición: {v}?", dict(fe="{k}: {v}")),
                                 ("Funciones", FUNC, "¿Qué función del lenguaje predomina? {k}", "¿Qué enunciado tiene {v}?"),
                                 ("Más enunciados", FUNC, "Indica la función del lenguaje: {k}", "Señala un ejemplo de {v}.")],
                             ["El emisor envía el mensaje.", "El código es el conjunto de signos que comparten emisor y receptor.", "«¿Me oyes?» tiene función fática.",
                              "La función apelativa se centra en el receptor.", "La función metalingüística habla de la lengua.", "La función poética embellece el mensaje.", "El canal es el medio por el que circula el mensaje."],
                             [("El receptor envía el mensaje.", "Lo recibe."), ("El canal es el idioma.", "El idioma es el código."), ("«¿Me oyes?» tiene función poética.", "Tiene función fática."),
                              ("La función expresiva se centra en el receptor.", "Se centra en el emisor."), ("La función representativa expresa sentimientos.", "Informa de forma objetiva."),
                              ("Un mensaje solo puede tener una función.", "Puede tener varias.")],
                             "la comunicación")),
            I("C", "las-figuras-literarias", "Las figuras literarias", "Figuras literarias",
              "Reconocer metáfora, comparación, epíteto, hipérbaton, antítesis, personificación, hipérbole y anáfora.",
              "identificar las figuras literarias más frecuentes en un verso o una frase",
              "Las figuras embellecen el lenguaje.", "Epíteto: la blanca nieve. Hipérbaton: cambia el orden. Antítesis: opone ideas.",
              ["La comparación usa «como»; la metáfora identifica sin nexo: manos de nieve.", "El epíteto es un adjetivo que dice algo obvio del nombre (la blanca nieve); el hipérbaton altera el orden lógico.",
               "La antítesis opone ideas (tan corto el amor y tan largo el olvido); la personificación da rasgos humanos; la hipérbole exagera; la anáfora repite al principio."],
              [("«La blanca nieve»", ["La nieve ya es blanca."], "epíteto"), ("«Del salón en el ángulo oscuro»", ["Orden alterado."], "hipérbaton")],
              [("Confundir epíteto con cualquier adjetivo.", "El epíteto dice una cualidad propia del nombre."), ("Pensar que toda oposición es antítesis.", "Debe enfrentar dos ideas contrarias.")],
              [("¿Qué es un hipérbaton?", "Alterar el orden habitual de las palabras."), ("¿Para qué sirven las figuras?", "Para dar belleza y fuerza expresiva al texto.")],
              lambda K: std5(K, [("¿Qué figura es?", FIG, "¿Qué figura literaria hay en esta frase? {k}", "¿En qué frase hay un ejemplo de {v}?"),
                                 ("Más figuras", FIG, "Identifica la figura: {k}", "Señala un ejemplo de {v}."),
                                 ("Repaso", FIG, "¿Qué recurso aparece? {k}", "¿Qué frase contiene {v}?")],
                             ["«La blanca nieve» es un epíteto.", "El hipérbaton altera el orden de las palabras.", "La antítesis opone dos ideas.", "«Era blanca como la nieve» es una comparación.",
                              "La metáfora no usa «como».", "«El viento susurraba» es una personificación.", "La anáfora repite palabras al principio."],
                             [("«La blanca nieve» es una hipérbole.", "Es un epíteto."), ("El hipérbaton exagera.", "Altera el orden."), ("La antítesis repite palabras.", "Opone ideas."),
                              ("La metáfora siempre usa «como».", "No lo usa."), ("«Te espero desde hace un siglo» es un epíteto.", "Es una hipérbole."),
                              ("La personificación compara con «como».", "Da rasgos humanos a lo que no lo es.")],
                             "las figuras literarias")),
        ]
    return [
        I("G", "los-complementos-del-verbo", "Los complementos del verbo", "Complementos del verbo",
          "Reconocer CD, CI, complemento de régimen, CC, atributo, complemento predicativo y complemento agente.",
          "identificar la función de cada complemento y sustituirlo por pronombres",
          "Cada complemento tiene su prueba.", "CD → lo, la; CI → le, les; CRég → preposición exigida; Atr → lo; CPred → así.",
          ["CD: se sustituye por lo, la, los, las. CI: por le, les. El complemento de régimen lleva una preposición exigida por el verbo (confiar en, hablar de).",
           "El atributo va con ser, estar o parecer y se sustituye por lo. El complemento predicativo dice cómo está el sujeto o el CD con otro verbo (llegaron cansados).",
           "El complemento agente aparece en la pasiva con «por»; los circunstanciales indican lugar, tiempo, modo, causa…"],
          [("Confío <u>en ti</u>.", ["Confiar exige «en»."], "complemento de régimen"), ("Llegaron <u>cansados</u>.", ["Dice cómo llegaron; no es ser/estar."], "complemento predicativo")],
          [("Confundir CRég y CC.", "Si la preposición la exige el verbo, es régimen."), ("Confundir atributo y predicativo.", "Atributo con ser, estar, parecer.")],
          [("¿Cómo sé si es régimen?", "Si al quitar la preposición la oración pierde sentido: hablar de fútbol."), ("¿El predicativo concuerda?", "Sí, con el sujeto o el CD: llegaron cansados.")],
          lambda K: std5(K, [("¿Qué función es?", FUN, "¿Qué función cumple lo subrayado? {k}", "¿En qué oración lo subrayado es un {v}?"),
                             ("Sustituye por pronombres", [(K.F(sust7), 20)]),
                             ("Más oraciones", FUN, "Indica la función de lo subrayado: {k}", "Busca un ejemplo de {v}.")],
                         ["El CD se sustituye por lo, la, los, las.", "El complemento de régimen lleva una preposición exigida por el verbo.", "El atributo va con ser, estar o parecer.",
                          "El complemento agente aparece en la pasiva.", "El complemento predicativo concuerda con el sujeto o el CD.", "En «Confío en ti», en ti es complemento de régimen.",
                          "El CI se sustituye por le, les."],
                         [("El complemento agente aparece en la voz activa.", "Aparece en la pasiva."), ("El atributo va con cualquier verbo.", "Va con ser, estar o parecer."),
                          ("En «Confío en ti», en ti es CC.", "Es complemento de régimen."), ("El CD se sustituye por le.", "Por lo, la, los, las."),
                          ("El predicativo no concuerda.", "Concuerda con el sujeto o el CD."), ("En «Llegaron cansados», cansados es atributo.", "Es complemento predicativo.")],
                         "los complementos del verbo")),
        I("G", "oraciones-impersonales-y-pasivas-reflejas", "Oraciones impersonales y pasivas reflejas", "Impersonales y pasivas reflejas",
          "Distinguir las oraciones impersonales (fenómenos naturales, haber, hacer, se) y las pasivas reflejas.",
          "saber si una oración es impersonal, pasiva refleja o personal",
          "Impersonal: sin sujeto. Pasiva refleja: el verbo concuerda.", "Se venden pisos (pasiva refleja). Se vive bien (impersonal con se).",
          ["Las impersonales no tienen sujeto: fenómenos naturales (llueve), haber (hay gente), hacer, ser o estar (hace frío, es tarde).",
           "Impersonal con se: el verbo va siempre en singular y no hay sujeto: se vive bien.", "Pasiva refleja: se + verbo que concuerda con el sujeto paciente: se venden pisos / se vende piso."],
          [("«Se venden pisos»", ["El verbo concuerda con «pisos»."], "pasiva refleja"), ("«Hubo un accidente»", ["Haber impersonal."], "impersonal con haber")],
          [("Decir «hubieron problemas».", "Haber impersonal va en singular: hubo."), ("Decir «se vende pisos».", "Concuerda: se venden pisos.")],
          [("¿Cómo distingo impersonal con se y pasiva refleja?", "Si el verbo concuerda con un sustantivo, es pasiva refleja."), ("¿Por qué «había muchas personas»?", "Haber impersonal no tiene sujeto y va en singular.")],
          lambda K: std5(K, [("¿Qué tipo es?", IMPERS, "¿Qué tipo de oración es? {k}", "¿Qué oración es {v}?"),
                             ("Más oraciones", IMPERS, "Clasifica: {k}", "Señala la oración de tipo «{v}»."),
                             ("Repaso", IMPERS, "¿De qué clase es esta oración? {k}", "Busca un ejemplo de tipo «{v}».")],
                         ["«Llueve» es impersonal.", "«Se venden pisos» es pasiva refleja.", "«Hay mucha gente» es impersonal.", "Haber impersonal va en singular.",
                          "En la pasiva refleja el verbo concuerda con el sujeto.", "«Se vive bien aquí» es impersonal con se.", "«Hace frío» no tiene sujeto."],
                         [("Se dice «hubieron problemas».", "Se dice «hubo problemas»."), ("«Se venden pisos» es impersonal.", "Es pasiva refleja."), ("«Llueve» tiene sujeto.", "Es impersonal."),
                          ("Se dice «se vende pisos».", "Se dice «se venden pisos»."), ("Las impersonales tienen sujeto omitido.", "No tienen sujeto."), ("«Hace frío» es pasiva refleja.", "Es impersonal.")],
                         "las oraciones impersonales")),
        I("G", "clasificacion-de-la-oracion-simple", "Clasificación de la oración simple", "La oración simple",
          "Clasificar las oraciones simples en copulativas o predicativas, transitivas o intransitivas, reflexivas, recíprocas y pasivas.",
          "clasificar una oración simple según su predicado",
          "Copulativa o predicativa; transitiva si hay CD.", "Reflexiva: me lavo. Recíproca: se abrazan. Pasiva: fue construido.",
          ["Copulativas: ser, estar, parecer + atributo. Predicativas: el resto.", "Transitivas: tienen CD (escribo una carta). Intransitivas: no (el bebé duerme).",
           "Reflexivas: el sujeto hace y recibe la acción (me lavo). Recíprocas: varios sujetos se la hacen mutuamente (se abrazan). Pasivas: ser + participio."],
          [("«Los jugadores se abrazaron»", ["Unos a otros."], "recíproca"), ("«Me miro en el espejo»", ["A mí mismo."], "reflexiva")],
          [("Confundir reflexiva y recíproca.", "Recíproca: unos a otros."), ("Pensar que toda oración con «se» es reflexiva.", "Puede ser recíproca, impersonal o pasiva refleja.")],
          [("¿Qué es una oración transitiva?", "La que tiene complemento directo."), ("¿Una pasiva es transitiva?", "No: en la pasiva el antiguo CD es sujeto.")],
          lambda K: std5(K, [("Clasifica", CLAS, "¿Cómo se clasifica esta oración? {k}", "¿Qué oración es {v}?"),
                             ("Más oraciones", CLAS, "Indica el tipo de oración: {k}", "Señala la oración de tipo «{v}»."),
                             ("Repaso", CLAS, "¿De qué tipo es? {k}", "Busca una oración {v}.")],
                         ["«Me miro en el espejo» es reflexiva.", "«Los jugadores se abrazaron» es recíproca.", "Las transitivas tienen CD.", "«El bebé duerme» es intransitiva.",
                          "«Mi madre es enfermera» es copulativa.", "La pasiva se forma con ser + participio.", "No toda oración con «se» es reflexiva."],
                         [("«Los jugadores se abrazaron» es reflexiva.", "Es recíproca."), ("Las intransitivas tienen CD.", "No lo tienen."), ("«El bebé duerme» es transitiva.", "Es intransitiva."),
                          ("«Mi madre es enfermera» es predicativa.", "Es copulativa."), ("Toda oración con «se» es reflexiva.", "No: puede ser recíproca o impersonal."),
                          ("«Escribo una carta» es intransitiva.", "Es transitiva.")],
                         "la oración simple")),
        I("C", "la-metrica", "La métrica", "La métrica",
          "Medir versos (sinalefa y ley del acento final), distinguir arte mayor y menor y conocer las estrofas principales.",
          "contar las sílabas métricas de un verso y reconocer estrofas como el cuarteto, la redondilla o el soneto",
          "Sinalefa une; la última palabra ajusta.", "Aguda +1, esdrújula −1. Hasta 8 sílabas, arte menor; desde 9, arte mayor.",
          ["Contamos las sílabas del verso; si una palabra acaba en vocal y la siguiente empieza por vocal (o h), se unen: sinalefa.",
           "Si el verso acaba en palabra aguda, se suma una sílaba; si acaba en esdrújula, se resta una.", "Hasta 8 sílabas son versos de arte menor; desde 9, de arte mayor. El romance usa octosílabos y el soneto, endecasílabos."],
          [("«camina un caracol»", ["7 sílabas − 1 sinalefa (na-un) + 1 (aguda)"], "7")],
          [("Olvidar la sinalefa.", "Vocal final + vocal inicial se unen."), ("No sumar en la palabra aguda.", "Aguda final: +1.")],
          [("¿Qué es la rima asonante?", "La que repite solo las vocales desde la última tónica."), ("¿Qué es un soneto?", "Catorce endecasílabos: dos cuartetos y dos tercetos.")],
          lambda K: std5(K, [("Cuenta las sílabas", [(K.F(met_count), 20)]), ("Nombre del verso", [(K.F(met_arte), 20)]),
                             ("Las estrofas", ESTROFAS, "¿Qué es la estrofa llamada «{k}»?", "¿Qué estrofa tiene {v}?", dict(fe="{k}: {v}"))],
                         ["La sinalefa une la vocal final de una palabra con la inicial de la siguiente.", "Si el verso acaba en aguda, se suma una sílaba.", "El octosílabo es de arte menor.",
                          "El endecasílabo es de arte mayor.", "El soneto tiene catorce versos.", "El romance usa octosílabos.", "Si el verso acaba en esdrújula, se resta una sílaba."],
                         [("Si el verso acaba en aguda, se resta una sílaba.", "Se suma una."), ("El octosílabo es de arte mayor.", "Es de arte menor."),
                          ("El soneto tiene doce versos.", "Tiene catorce."), ("La sinalefa separa sílabas.", "Une sílabas."), ("El romance usa endecasílabos.", "Usa octosílabos."),
                          ("La redondilla es de arte mayor.", "Es de arte menor.")],
                         "la métrica")),
        I("V", "relaciones-semanticas", "Relaciones semánticas", "Relaciones semánticas",
          "Reconocer sinonimia, antonimia, hiperonimia, hiponimia, homofonía y campos semánticos.",
          "relacionar palabras por su significado: sinónimos, antónimos, hiperónimos, hipónimos y campos semánticos",
          "Hiperónimo: general. Hipónimo: concreto.", "flor (hiperónimo) → rosa, clavel (hipónimos). Campo semántico: palabras de un mismo tema.",
          ["Sinónimos: igual significado. Antónimos: significado opuesto.", "El hiperónimo es la palabra general (animal) y los hipónimos, las concretas (perro, gato).",
           "Un campo semántico agrupa palabras de la misma categoría o tema (ola, marea, orilla). Homófonas: suenan igual y se escriben distinto."],
          [("Hiperónimo de «rosa, clavel, margarita»", ["Palabra general."], "flor"), ("«pino / árbol»", ["pino es más concreto."], "hiponimia")],
          [("Invertir hiperónimo e hipónimo.", "Hiperónimo es el general."), ("Confundir campo semántico y familia léxica.", "La familia comparte lexema; el campo, el tema.")],
          [("¿Qué es la polisemia?", "Una palabra con varios significados: banco."), ("¿Qué diferencia hay con la familia léxica?", "La familia comparte lexema: mar, marinero, marea.")],
          lambda K: std5(K, [("Hiperónimos", HIPER, "¿Cuál es el hiperónimo de {v}?", None, dict(fe="{k} es el hiperónimo de {v}", extra=("objeto", "cosa"))),
                             ("Campos semánticos", CAMPO, "¿Qué palabra pertenece a {g}?", "¿Qué palabra NO pertenece a {g}?"),
                             ("¿Qué relación hay?", RELS, "¿Qué relación semántica hay entre {k}?", "¿Qué pareja muestra {v}?")],
                         ["«Flor» es el hiperónimo de «rosa».", "«Rosa» es un hipónimo de «flor».", "«Alto» y «bajo» son antónimos.", "Un campo semántico agrupa palabras de un mismo tema.",
                          "«Hola» y «ola» son homófonas.", "«Comenzar» y «empezar» son sinónimos.", "«Animal» es hiperónimo de «perro»."],
                         [("«Rosa» es el hiperónimo de «flor».", "Es un hipónimo."), ("«Alto» y «bajo» son sinónimos.", "Son antónimos."), ("Un campo semántico comparte el lexema.", "Comparte el tema."),
                          ("«Hola» y «ola» son antónimos.", "Son homófonas."), ("«Perro» es hiperónimo de «animal».", "Es hipónimo."), ("Los hipónimos son más generales.", "Son más concretos.")],
                         "las relaciones semánticas")),
        I("O", "la-tilde-en-casos-especiales", "La tilde en casos especiales", "Casos especiales de tilde",
          "Aplicar la tilde en palabras compuestas, adverbios en -mente, mayúsculas, monosílabos y aún/aun.",
          "escribir bien la tilde en compuestas, adverbios en -mente, mayúsculas, monosílabos y aún",
          "-mente conserva la tilde; los monosílabos no.", "fácilmente, decimoséptimo, África; fue, dio, vio, guion sin tilde.",
          ["Los adverbios en -mente conservan la tilde del adjetivo: fácil → fácilmente; lento → lentamente.", "En las compuestas, solo el último componente lleva tilde si le corresponde: decimoséptimo, tiovivo.",
           "Los monosílabos no llevan tilde (fue, dio, vio, guion), salvo la diacrítica. Las mayúsculas sí llevan tilde. Aún (todavía) lleva tilde; aun (incluso), no."],
          [("Adverbio de «rápido»", ["Conserva la tilde."], "rápidamente"), ("«___ no ha llegado» (aún / aun)", ["= todavía"], "Aún")],
          [("Escribir «fué».", "Monosílabo: fue."), ("Escribir «decimoseptimo».", "Lleva tilde: decimoséptimo.")],
          [("¿«Solo» lleva tilde?", "No, según la ortografía de 2010."), ("¿«Guion» lleva tilde?", "No: se considera monosílabo.")],
          lambda K: std5(K, [("Elige la forma correcta", [(K.B(ESPEC), 17)]), ("Interrogativos", [(K.F(inter_q), 20)]),
                             ("Diacríticas", [(K.F(es_ll5.diac_q), 20)])],
                         ["Los adverbios en -mente conservan la tilde del adjetivo.", "«Fue» no lleva tilde.", "Las mayúsculas llevan tilde.", "«Aún» lleva tilde cuando significa todavía.",
                          "«Decimoséptimo» lleva tilde.", "«Guion» se escribe sin tilde.", "«Lentamente» no lleva tilde."],
                         [("Se escribe «fué».", "Se escribe fue."), ("Las mayúsculas no llevan tilde.", "Sí la llevan."), ("«Fácilmente» se escribe sin tilde.", "Conserva la de fácil."),
                          ("«Aun» con el sentido de todavía no lleva tilde.", "Lleva tilde: aún."), ("Se escribe «guión».", "Se escribe guion."), ("«Tiovivo» lleva tilde en la i.", "Se escribe tiovivo.")],
                         "la tilde en casos especiales", mix=[(K.F(inter_q), 10), (K.F(es_ll5.diac_q), 10)])),
        I("E", "el-texto-argumentativo", "El texto argumentativo", "Texto argumentativo",
          "Reconocer la estructura del texto argumentativo, los tipos de argumentos y los conectores.",
          "identificar la tesis, los tipos de argumentos y los conectores de un texto argumentativo",
          "Tesis + argumentos + conclusión.", "Argumentos de autoridad, datos, ejemplo, causa, analogía. Conectores: además, sin embargo, por tanto.",
          ["El texto argumentativo defiende una tesis con argumentos y termina con una conclusión.", "Tipos de argumentos: de autoridad (un experto lo dice), de datos, de ejemplo, de causa y consecuencia, de analogía, de la mayoría.",
           "Los conectores ordenan las ideas: además (adición), sin embargo (oposición), por tanto (consecuencia), en conclusión."],
          [("«Según la OMS…»", ["Cita a un experto."], "argumento de autoridad"), ("«Sin embargo»", ["Opone."], "oposición")],
          [("Confundir la tesis con un argumento.", "La tesis es la idea que se defiende."), ("Usar «sin embargo» para añadir.", "Sin embargo opone; para añadir, además.")],
          [("¿Qué es la tesis?", "La opinión principal que defiende el autor."), ("¿Es válido el argumento de la mayoría?", "Es débil: que mucha gente piense algo no lo hace verdadero.")],
          lambda K: std5(K, [("Tipos de argumentos", ARG, "¿Qué tipo de argumento es? {k}", "¿Qué frase es un {v}?"),
                             ("Estructura", ESTR, "En un texto argumentativo, ¿qué es la parte llamada «{k}»?", "¿Qué parte corresponde a esta definición: {v}?", dict(fe="{k}: {v}")),
                             ("Conectores", CONEC, "¿Qué valor tiene el conector «{k}»?", "¿Qué conector expresa {v}?", dict(fe="{k}: {v}"))],
                         ["La tesis es la idea que se defiende.", "«Sin embargo» expresa oposición.", "Citar a un experto es un argumento de autoridad.", "«Por tanto» expresa consecuencia.",
                          "El argumento de la mayoría es débil.", "La conclusión resume o reafirma la tesis.", "«Además» añade información."],
                         [("«Sin embargo» añade información.", "Expresa oposición."), ("La tesis es un ejemplo.", "Es la idea que se defiende."), ("«Por tanto» expresa causa.", "Expresa consecuencia."),
                          ("Citar datos es un argumento de autoridad.", "Es un argumento de datos."), ("La introducción cierra el texto.", "Lo cierra la conclusión."),
                          ("El argumento de la mayoría siempre es válido.", "Es un argumento débil.")],
                         "el texto argumentativo")),
        I("C", "los-subgeneros-literarios", "Los subgéneros literarios", "Subgéneros literarios",
          "Reconocer los subgéneros narrativos, líricos y dramáticos y los elementos del texto teatral.",
          "clasificar epopeya, novela, oda, elegía, tragedia, comedia, entremés… y reconocer acotaciones, actos y escenas",
          "Cada género tiene sus subgéneros.", "Narrativos: novela, cuento, epopeya. Líricos: oda, elegía, égloga. Dramáticos: tragedia, comedia, entremés.",
          ["Narrativos: epopeya, cantar de gesta, novela, cuento, leyenda, fábula.", "Líricos: oda (alabanza), elegía (lamento), égloga (pastores), sátira (crítica).",
           "Dramáticos: tragedia, comedia, drama, entremés, auto sacramental. El texto teatral tiene actos, escenas, diálogos y acotaciones."],
          [("La elegía", ["Lamenta una pérdida."], "subgénero lírico"), ("Comentario que no oyen los demás personajes", ["Teatro."], "aparte")],
          [("Pensar que la comedia es cualquier obra divertida.", "Es teatro con final feliz y personajes corrientes."), ("Confundir oda y elegía.", "Oda: alabanza. Elegía: lamento.")],
          [("¿Qué es el auto sacramental?", "Una obra religiosa en un acto, típica del Barroco."), ("¿Qué es un entremés?", "Una pieza teatral breve y cómica.")],
          lambda K: std5(K, [("¿Qué subgénero es?", SUBG, "¿A qué grupo pertenece {k}?", "¿Qué obra es un {v}?", dict(extra=("subgénero periodístico",))),
                             ("Definiciones", SUBG_D, "¿Qué es {k}?", "¿Qué subgénero corresponde a esta definición: {v}?", dict(fe="{k}: {v}")),
                             ("El texto teatral", TEATRO, "En el teatro, ¿qué es el {k}?", "¿Qué término corresponde a esta definición: {v}?", dict(fe="{k}: {v}"))],
                         ["La oda es un subgénero lírico.", "La tragedia tiene un final desgraciado.", "El entremés es una pieza teatral breve y cómica.", "La epopeya narra hazañas de un héroe.",
                          "La elegía lamenta una pérdida.", "Las acotaciones son indicaciones del autor.", "La fábula tiene una moraleja."],
                         [("La oda es un subgénero dramático.", "Es lírico."), ("La comedia tiene final desgraciado.", "Tiene final feliz."), ("La elegía alaba algo.", "Lamenta una pérdida."),
                          ("El entremés es una obra larga y trágica.", "Es breve y cómico."), ("La epopeya es teatro.", "Es narrativa."), ("Las acotaciones las dicen los actores.", "Son indicaciones del autor.")],
                         "los subgéneros literarios")),
    ]
