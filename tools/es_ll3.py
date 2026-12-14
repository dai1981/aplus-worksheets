# -*- coding: utf-8 -*-
"""Lengua 3.º y 4.º de Primaria（segundo ciclo）。"""
from es_len import I, std5
from es_sci import it, gq
import es_len_gen as G
import es_len_lex as L

# ------------------------------------------------------------ 3.º: el sustantivo
COLECT0 = [("oveja", "rebaño"), ("abeja", "enjambre"), ("árbol", "bosque"), ("pez", "banco"), ("soldado", "ejército"), ("músico", "orquesta"),
          ("libro", "biblioteca"), ("isla", "archipiélago"), ("estrella", "constelación"), ("lobo", "manada"), ("barco", "flota"),
          ("pájaro", "bandada"), ("persona", "gente"), ("jugador", "equipo"), ("mueble", "mobiliario"), ("uva", "racimo"), ("diente", "dentadura"),
          ("pino", "pinar"), ("cerdo", "piara"), ("alumno", "alumnado"), ("hoja", "follaje"), ("cantante", "coro"), ("flor", "ramo"),
          ("avión", "escuadrilla"), ("vaca", "vacada"), ("palabra", "vocabulario"), ("olivo", "olivar"), ("pelo", "cabellera")]
COLECT = [(L.plural(a), b) for a, b in COLECT0]
SUST_T = {"los nombres propios": ["Madrid", "Lucía", "Ebro", "Pirineos", "Toby", "Mallorca", "Andrés", "Teide", "Guadalquivir", "Barcelona", "Elena", "Atlántico"],
          "los nombres comunes": ["ciudad", "niña", "río", "montaña", "perro", "isla", "mesa", "volcán", "lápiz", "mar", "zapato", "ventana"],
          "los nombres abstractos": ["alegría", "miedo", "amistad", "bondad", "tristeza", "paciencia", "libertad", "valentía", "cariño", "esperanza"]}
SUST_C = {"los nombres concretos": ["mesa", "perro", "manzana", "coche", "árbol", "pelota", "libro", "zapato", "nube", "ventana", "flor", "casa"],
          "los nombres abstractos": ["alegría", "miedo", "amistad", "bondad", "tristeza", "paciencia", "libertad", "valentía", "cariño", "esperanza",
                                     "belleza", "justicia"]}

# ------------------------------------------------------------ el adjetivo: grados
SUPER = [("grande", "grandísimo"), ("alto", "altísimo"), ("rápido", "rapidísimo"), ("fácil", "facilísimo"), ("bueno", "buenísimo"), ("feo", "feísimo"),
         ("lento", "lentísimo"), ("rico", "riquísimo"), ("largo", "larguísimo"), ("feliz", "felicísimo"), ("caro", "carísimo"), ("limpio", "limpísimo"),
         ("triste", "tristísimo"), ("dulce", "dulcísimo"), ("fuerte", "fortísimo"), ("blanco", "blanquísimo"), ("listo", "listísimo"), ("guapo", "guapísimo"),
         ("bajo", "bajísimo"), ("delgado", "delgadísimo"), ("rojo", "rojísimo"), ("pequeño", "pequeñísimo")]
GRADOS = [("Mi perro es grande.", "grado positivo"), ("Tu casa es más grande que la mía.", "grado comparativo"), ("Este pastel es riquísimo.", "grado superlativo"),
          ("Ana es tan alta como Luis.", "grado comparativo"), ("La sopa está muy caliente.", "grado superlativo"), ("El río es largo.", "grado positivo"),
          ("Hoy hace menos frío que ayer.", "grado comparativo"), ("El examen fue facilísimo.", "grado superlativo"), ("La tortuga es lenta.", "grado positivo"),
          ("Mi bici es más rápida que la tuya.", "grado comparativo"), ("La película es muy divertida.", "grado superlativo"), ("El cielo está azul.", "grado positivo"),
          ("Leo es tan simpático como su hermano.", "grado comparativo"), ("La montaña es altísima.", "grado superlativo"), ("El café está frío.", "grado positivo"),
          ("Este libro es menos interesante que aquel.", "grado comparativo"), ("Tu gato es guapísimo.", "grado superlativo"), ("El agua está limpia.", "grado positivo"),
          ("El limón es más ácido que la naranja.", "grado comparativo"), ("La calle es estrechísima.", "grado superlativo")]

# ------------------------------------------------------------ determinantes
DET = {"los artículos": ["el", "la", "los", "las", "un", "una", "unos", "unas"],
       "los demostrativos": ["este", "esta", "ese", "esa", "aquel", "aquella", "estos", "esas", "aquellos"],
       "los posesivos": ["mi", "tu", "su", "nuestro", "vuestra", "mis", "tus", "sus", "nuestras"],
       "los numerales": ["dos", "tres", "diez", "primer", "segunda", "tercer", "cien", "quinto", "veinte"]}
DET_F = [("este libro", "este", "demostrativo"), ("mi mochila", "mi", "posesivo"), ("tres gatos", "tres", "numeral"), ("las flores", "las", "artículo"),
         ("aquella casa", "aquella", "demostrativo"), ("nuestro equipo", "nuestro", "posesivo"), ("el primer día", "el", "artículo"), ("unos amigos", "unos", "artículo"),
         ("esas montañas", "esas", "demostrativo"), ("tus zapatos", "tus", "posesivo"), ("diez caramelos", "diez", "numeral"), ("la ventana", "la", "artículo"),
         ("aquel árbol", "aquel", "demostrativo"), ("sus juguetes", "sus", "posesivo"), ("cinco lápices", "cinco", "numeral"), ("una manzana", "una", "artículo"),
         ("estos coches", "estos", "demostrativo"), ("vuestra clase", "vuestra", "posesivo"), ("cien páginas", "cien", "numeral"), ("los peces", "los", "artículo"),
         ("ese perro", "ese", "demostrativo"), ("su hermano", "su", "posesivo"), ("la tercera vez", "la", "artículo"), ("doce huevos", "doce", "numeral"),
         ("aquellos barcos", "aquellos", "demostrativo"), ("nuestras vacaciones", "nuestras", "posesivo"), ("ocho patas", "ocho", "numeral"), ("unas gafas", "unas", "artículo"),
         ("esta tarde", "esta", "demostrativo"), ("mis primos", "mis", "posesivo"), ("cuatro estaciones", "cuatro", "numeral"), ("el abrigo", "el", "artículo"),
         ("esa canción", "esa", "demostrativo"), ("vuestros abuelos", "vuestros", "posesivo"), ("siete días", "siete", "numeral"), ("un regalo", "un", "artículo"),
         ("aquellas nubes", "aquellas", "demostrativo"), ("tu bufanda", "tu", "posesivo"), ("veinte euros", "veinte", "numeral"), ("las tijeras", "las", "artículo"),
         ("estas galletas", "estas", "demostrativo"), ("nuestro pueblo", "nuestro", "posesivo")]


def det_find(R):
    f, d, t = R.choice(DET_F)
    ws = f.split(" ")
    wr = [w for w in ws if w != d] + ["muy", "bonito", "corre", "sobre", "rápido"]
    wr = list(dict.fromkeys(wr))
    return it("¿Cuál es el determinante en %s?" % gq(f), d, R.sample(wr, 3) if len(wr) > 3 else wr[:3], "%s es un determinante %s: va delante del nombre y lo presenta." % (gq(d), t))


def det_kind(R):
    f, d, t = R.choice(DET_F)
    wr = [x for x in ["artículo", "demostrativo", "posesivo", "numeral"] if x != t]
    return it("En %s, ¿de qué clase es el determinante %s?" % (gq(f), gq(d)), t, wr, "%s es un determinante %s." % (gq(d), t))


# ------------------------------------------------------------ pronombres
PRON = [("Lucía", "ella"), ("Pablo", "él"), ("Ana y Marta", "ellas"), ("Pedro y Juan", "ellos"), ("Luis y Elena", "ellos"), ("tú y yo", "nosotros"),
        ("Carmen y yo (dos chicas)", "nosotras"), ("tú y Pablo", "vosotros"), ("tú y Sara (dos chicas)", "vosotras"), ("mi abuela", "ella"),
        ("el perro", "él"), ("las vacas", "ellas"), ("los niños", "ellos"), ("mi hermano y yo", "nosotros"), ("la profesora", "ella"), ("el cartero", "él")]
PRON_PERS = [("yo", "primera persona del singular"), ("tú", "segunda persona del singular"), ("él", "tercera persona del singular"),
             ("ella", "tercera persona del singular"), ("nosotros", "primera persona del plural"), ("vosotros", "segunda persona del plural"),
             ("ellos", "tercera persona del plural"), ("nosotras", "primera persona del plural"), ("vosotras", "segunda persona del plural"),
             ("ellas", "tercera persona del plural")]
PRON_ORA = [("Mi tía vive en Cádiz.", "Ella vive en Cádiz."), ("Los niños juegan al fútbol.", "Ellos juegan al fútbol."),
            ("Marta y Luisa cantan en el coro.", "Ellas cantan en el coro."), ("El conductor frena despacio.", "Él frena despacio."),
            ("Sergio pinta un cuadro.", "Él pinta un cuadro."), ("Las gallinas comen maíz.", "Ellas comen maíz."), ("Tú y yo somos amigos.", "Nosotros somos amigos."),
            ("Tú y Raúl llegáis tarde.", "Vosotros llegáis tarde."), ("La abuela hace galletas.", "Ella hace galletas."), ("Los bomberos apagan el fuego.", "Ellos apagan el fuego."),
            ("Daniela lee un cómic.", "Ella lee un cómic."), ("Mi padre y yo vamos al cine.", "Nosotros vamos al cine."),
            ("Las jugadoras celebran el gol.", "Ellas celebran el gol."), ("El panadero abre a las siete.", "Él abre a las siete."), ("Mis vecinos tienen un huerto.", "Ellos tienen un huerto."),
            ("Tú y Elena cantáis muy bien.", "Vosotras cantáis muy bien."), ("Mi hermana y yo somos gemelas.", "Nosotras somos gemelas."), ("La jirafa come hojas.", "Ella come hojas."),
            ("Los delfines saltan en el agua.", "Ellos saltan en el agua."), ("El médico receta un jarabe.", "Él receta un jarabe."), ("Las nubes tapan el sol.", "Ellas tapan el sol."),
            ("Tú y Marcos jugáis al tenis.", "Vosotros jugáis al tenis."), ("Mi abuelo cuenta historias.", "Él cuenta historias."), ("Lola y yo vamos en bici.", "Nosotras vamos en bici."),
            ("Los turistas hacen fotos.", "Ellos hacen fotos."), ("Mi madre trabaja en un hospital.", "Ella trabaja en un hospital."), ("El cocinero prepara la paella.", "Él prepara la paella."),
            ("Las hormigas llevan comida.", "Ellas llevan comida."), ("Rubén y yo estudiamos juntos.", "Nosotros estudiamos juntos."), ("La pianista toca una pieza.", "Ella toca una pieza.")]


def pron_ora(R):
    a_, b_ = R.choice(PRON_ORA)
    p = b_.split(" ")[0]
    rest = b_[len(p):]
    wr = [x.capitalize() + rest for x in ["él", "ella", "ellos", "ellas", "nosotros", "vosotros"] if x.capitalize() != p]
    return it("¿Qué oración cambia bien el nombre por un pronombre? %s" % a_, b_, R.sample(wr, 3), "%s → %s" % (a_, b_))


# ------------------------------------------------------------ verbos
V3 = ["cantar", "saltar", "bailar", "nadar", "pintar", "dibujar", "estudiar", "comer", "beber", "correr", "aprender", "vivir", "subir", "partir",
      "ser", "tener", "ir", "estar"]
T3 = ["presente", "pretérito perfecto simple", "futuro simple"]

# ------------------------------------------------------------ b y v
BV_B = ["hombre", "cambio", "también", "amable", "blusa", "brazo", "cabra", "cantaba", "saltaba", "escribir", "subir", "recibir", "posibilidad",
        "amabilidad", "biblioteca", "bueno", "buzo", "burro", "sombrero", "nombre", "tabla", "abrigo", "bicicleta", "jugaba", "pensaba", "bebida",
        "prohibir", "sabía", "habilidad", "bombero", "hablaba", "libro", "obligar", "cumbre", "embudo", "abuelo"]
BV_V = ["envidia", "invierno", "enviar", "nuevo", "nueve", "octavo", "suave", "activo", "deportivo", "atractivo", "vaca", "vivir", "verano",
        "volar", "ventana", "llover", "servir", "nervio", "invitar", "conversar", "inventar", "nueva", "lavar", "pavo", "clavo", "decisivo",
        "evitar", "vivo", "viejo", "verde", "volcán", "selva", "cava", "lluvia", "huevo", "uva"]


def bv_why(w):
    if "mb" in w:
        return "Después de m se escribe b."
    if "bl" in w or "br" in w:
        return "Delante de l y r se escribe b (bl, br)."
    if w.endswith("aba"):
        return "Las terminaciones -aba del pasado se escriben con b."
    if w.endswith("bir") and w not in ("vivir", "servir"):
        return "Los verbos acabados en -bir se escriben con b (salvo hervir, servir y vivir)."
    if "bilidad" in w:
        return "Las palabras acabadas en -bilidad llevan b."
    if w.startswith(("bu", "bur", "bus")):
        return "Las palabras que empiezan por bu-, bur-, bus- se escriben con b."
    if "nv" in w:
        return "Después de n se escribe v."
    if w.endswith(("avo", "ave", "eve", "evo", "ivo", "iva", "ava")):
        return "Los adjetivos acabados en -avo, -ave, -evo, -eve, -ivo se escriben con v."
    if w.startswith("v") or "v" in w:
        return "Esta palabra se escribe con v; si dudas, búscala en el diccionario."
    return "Esta palabra se escribe con b; si dudas, búscala en el diccionario."


TIPOS = [("¿Vienes al parque?", "interrogativa"), ("¡Qué bonito día!", "exclamativa"), ("Cierra la puerta.", "exhortativa"), ("El tren sale a las ocho.", "enunciativa afirmativa"),
         ("No quiero sopa.", "enunciativa negativa"), ("¿Dónde vives?", "interrogativa"), ("¡Qué frío hace!", "exclamativa"), ("Recoge tus juguetes.", "exhortativa"),
         ("Mañana es lunes.", "enunciativa afirmativa"), ("Nunca llego tarde.", "enunciativa negativa"), ("¿Quién ha llamado?", "interrogativa"), ("¡Cuánta gente!", "exclamativa"),
         ("Lávate las manos.", "exhortativa"), ("Mi gato es negro.", "enunciativa afirmativa"), ("No hay leche en la nevera.", "enunciativa negativa"),
         ("¿Cuántos años tienes?", "interrogativa"), ("¡Qué susto!", "exclamativa"), ("Escuchad con atención.", "exhortativa"), ("Las ballenas son mamíferos.", "enunciativa afirmativa"),
         ("Tampoco me gusta el queso.", "enunciativa negativa"), ("¿Por qué lloras?", "interrogativa"), ("¡Me encanta este libro!", "exclamativa"), ("Siéntate aquí.", "exhortativa"),
         ("Hoy llueve mucho.", "enunciativa afirmativa"), ("No tengo frío.", "enunciativa negativa")]

PREF = [("deshacer", "des-: lo contrario"), ("desordenar", "des-: lo contrario"), ("deshonesto", "des-: lo contrario"), ("imposible", "im-: no"),
        ("inútil", "in-: no"), ("increíble", "in-: no"), ("impaciente", "im-: no"), ("rehacer", "re-: volver a"), ("releer", "re-: volver a"),
        ("reconstruir", "re-: volver a"), ("prehistoria", "pre-: antes"), ("precocinado", "pre-: antes"), ("prever", "pre-: antes"),
        ("subterráneo", "sub-: debajo"), ("submarino", "sub-: debajo"), ("subrayar", "sub-: debajo"), ("bicolor", "bi-: dos"), ("bicicleta", "bi-: dos"),
        ("bilingüe", "bi-: dos"), ("supermercado", "super-: encima o muy grande"), ("superhéroe", "super-: encima o muy grande"), ("antiarrugas", "anti-: contra"),
        ("antivirus", "anti-: contra"), ("anticongelante", "anti-: contra")]
SUF = [("panadero", "-ero: oficio"), ("zapatero", "-ero: oficio"), ("jardinero", "-ero: oficio"), ("perrito", "-ito: pequeño"), ("casita", "-ita: pequeño"),
       ("librito", "-ito: pequeño"), ("cochazo", "-azo: grande"), ("golazo", "-azo: grande"), ("manaza", "-aza: grande"), ("panadería", "-ería: tienda"),
       ("frutería", "-ería: tienda"), ("zapatería", "-ería: tienda"), ("limonero", "-ero: árbol"), ("naranjo", "-o: árbol"), ("rápidamente", "-mente: de qué manera"),
       ("tranquilamente", "-mente: de qué manera"), ("amablemente", "-mente: de qué manera"), ("lavable", "-able: que se puede"), ("comestible", "-ible: que se puede"),
       ("dentista", "-ista: oficio"), ("florista", "-ista: oficio"), ("pianista", "-ista: oficio")]
PREF_C = [("hacer", "deshacer"), ("posible", "imposible"), ("útil", "inútil"), ("ordenar", "desordenar"), ("paciente", "impaciente"), ("leer", "releer"),
          ("abrochar", "desabrochar"), ("cómodo", "incómodo"), ("tapar", "destapar"), ("feliz", "infeliz"), ("perfecto", "imperfecto"), ("atar", "desatar"),
          ("correcto", "incorrecto"), ("obedecer", "desobedecer"), ("visible", "invisible"), ("conocido", "desconocido"), ("prudente", "imprudente"),
          ("enchufar", "desenchufar"), ("capaz", "incapaz"), ("cansado", "infatigable")]
PREF_C = [p for p in PREF_C if p[0] != "cansado"]

# ------------------------------------------------------------ 4.º: sujeto y predicado
SP3 = [("Mi hermano", "juega al baloncesto.", "juegan"), ("Los pájaros", "cantan por la mañana.", "canta"), ("La profesora", "explica la lección.", "explican"),
       ("Lucía y Daniel", "pintan un mural.", "pinta"), ("El viento", "mueve las hojas.", "mueven"), ("Las abejas", "fabrican miel.", "fabrica"),
       ("Nuestro equipo", "ganó el partido.", "ganaron"), ("El cartero", "reparte las cartas.", "reparten"), ("Mis abuelos", "viven en un pueblo.", "vive"),
       ("La tormenta", "asustó al perro.", "asustaron"), ("Ese libro", "tiene muchas ilustraciones.", "tienen"), ("Los bomberos", "apagaron el incendio.", "apagó"),
       ("El tren de las ocho", "llega con retraso.", "llegan"), ("Mi amiga Sara", "toca la guitarra.", "tocan"), ("El sol", "calienta la tierra.", "calientan"),
       ("Las niñas de mi clase", "organizan una fiesta.", "organiza"), ("Un gato negro", "cruzó la calle.", "cruzaron"), ("La biblioteca", "abre a las diez.", "abren"),
       ("Mis primos", "llegarán mañana.", "llegará"), ("El panadero", "hornea el pan temprano.", "hornean"), ("Los alumnos de cuarto", "visitaron el museo.", "visitó"),
       ("La abuela de Raúl", "teje bufandas de lana.", "tejen"), ("Dos ardillas", "suben por el tronco.", "sube"), ("El río Ebro", "pasa por Zaragoza.", "pasan"),
       ("Mi perro y mi gato", "duermen juntos.", "duerme"), ("La luna", "ilumina el camino.", "iluminan"), ("Las olas", "rompen contra las rocas.", "rompe"),
       ("Aquel señor del sombrero", "vende periódicos.", "venden"), ("Nuestros vecinos", "regaron las plantas.", "regó"), ("El médico", "escucha al paciente.", "escuchan"),
       ("Los músicos", "afinan sus instrumentos.", "afina"), ("Mi tía Carmen", "cocina muy bien.", "cocinan"), ("El reloj de la plaza", "da las doce.", "dan"),
       ("Las hojas secas", "cubren el suelo.", "cubre"), ("Un niño pequeño", "llora en el parque.", "lloran")]
SP = [(a, b) for a, b, _ in SP3]
SP_INV = [("Me gusta el chocolate.", "el chocolate"), ("Por la tarde llegaron mis tíos.", "mis tíos"), ("A Pablo le encantan los dinosaurios.", "los dinosaurios"),
          ("En el jardín crecen rosas.", "rosas"), ("Ayer llovió mucho.", "no tiene sujeto"), ("Mañana viene el fontanero.", "el fontanero"),
          ("Me duelen los pies.", "los pies"), ("Hoy jugamos al ajedrez.", "nosotros (sujeto omitido)"), ("Al fondo del pasillo está el baño.", "el baño"),
          ("Os gustan las películas de miedo.", "las películas de miedo")]


def sujeto(R):
    if R.random() < 0.3:
        o, s = R.choice(SP_INV)
        cand = [x for x in ["me", "a Pablo", "ayer", "por la tarde", "en el jardín", "mañana", "hoy", "al fondo", "os", "no tiene sujeto", "nosotros (sujeto omitido)"] if x != s]
        ws = [x for x in o.rstrip(".").split(" ") if len(x) > 3 and x.lower() not in s][:2]
        wr = list(dict.fromkeys(ws + R.sample(cand, 3)))[:3]
        return it("¿Cuál es el sujeto de %s?" % gq(o.rstrip(".")), s, wr, "Preguntamos al verbo quién lo hace o de qué se habla: el sujeto es %s." % gq(s) if "no tiene" not in s else "Los verbos de tiempo como llover no tienen sujeto.")
    s, p = R.choice(SP)
    o = "%s %s" % (s, p)
    ws = p.rstrip(".").split(" ")
    if R.random() < 0.5:
        wr = [p.rstrip("."), " ".join(ws[1:]), s.split(" ")[-1]]
        wr = [x for x in dict.fromkeys(wr) if x != s]
        return it("¿Cuál es el sujeto de %s?" % gq(o.rstrip(".")), s, wr[:3], "¿Quién %s? %s. Ese es el sujeto." % (p.rstrip("."), s))
    a = p.rstrip(".")
    wr = [s, s + " " + ws[0], " ".join(ws[1:])]
    wr = [x for x in dict.fromkeys(wr) if x != a]
    return it("¿Cuál es el predicado de %s?" % gq(o.rstrip(".")), a, wr[:3], "El predicado es lo que se dice del sujeto: %s. Su núcleo es el verbo %s." % (gq(a), gq(ws[0])))


def nucleo(R):
    s, p = R.choice(SP)
    v = p.split(" ")[0]
    ws = [x for x in (s + " " + p.rstrip(".")).split(" ") if x != v and len(x) > 2]
    if len(set(ws)) < 3:
        return None
    return it("¿Cuál es el verbo (núcleo del predicado) en %s?" % gq(s + " " + p.rstrip(".")), v, R.sample(sorted(set(ws)), 3), "%s es el verbo: concuerda con el sujeto %s." % (gq(v), gq(s)))


IRR_P = {"tiene": ["tienes", "tenemos"], "mueve": ["mueves", "movemos"], "reparte": ["repartes", "repartimos"], "viven": ["vives", "vivimos"],
         "abre": ["abres", "abrimos"], "teje": ["tejes", "tejemos"], "suben": ["subes", "subimos"], "duermen": ["duermes", "dormimos"],
         "rompen": ["rompes", "rompemos"], "vende": ["vendes", "vendemos"], "cubren": ["cubres", "cubrimos"], "da": ["das", "damos"],
         "juega": ["juegas", "jugamos"], "calienta": ["calientas", "calentamos"]}


def _otras(v):
    """otras personas de una forma verbal（tú y nosotros）"""
    if v in IRR_P:
        return IRR_P[v]
    for fin, t_, n_ in (("aron", "aste", "amos"), ("ieron", "iste", "imos"), ("arán", "arás", "aremos"), ("ará", "arás", "aremos"),
                        ("ó", "aste", "amos"), ("an", "as", "amos"), ("en", "es", "emos"), ("a", "as", "amos"), ("e", "es", "emos")):
        if v.endswith(fin):
            b_ = v[:-len(fin)]
            return [b_ + t_, b_ + n_]
    return []


def concord_sv(R):
    s, p, alt = R.choice(SP3)
    v = p.split(" ")[0]
    rest = p[len(v):]
    ok = s + " " + p
    wr = [s + " " + alt + rest] + [s + " " + x + rest for x in _otras(v)]
    wr = [x for x in dict.fromkeys(wr) if x != ok]
    if len(wr) < 3:
        return None
    return it("¿Qué oración tiene el sujeto y el verbo bien concordados?", ok, wr[:3], "El verbo concuerda en número y persona con el sujeto: %s → %s." % (gq(s), gq(v)))


T4 = ["presente", "pretérito perfecto simple", "pretérito imperfecto", "futuro simple", "pretérito perfecto compuesto", "pretérito pluscuamperfecto"]
V4 = ["cantar", "saltar", "bailar", "nadar", "pintar", "estudiar", "trabajar", "comer", "beber", "correr", "aprender", "vivir", "subir", "partir",
      "tener", "hacer", "ser", "estar", "decir", "poner"]
SIMPCOMP = [(L.conj(v, t, p), "simple" if " " not in L.conj(v, t, p) else "compuesta") for v in ["cantar", "comer", "vivir", "saltar"] for t in T4 for p in (0, 2, 5)]

# ------------------------------------------------------------ g y j
GJ_G = ["coger", "recoger", "proteger", "elegir", "dirigir", "corregir", "exigir", "colegio", "gente", "general", "girasol", "gigante", "religión",
        "región", "agenda", "ángel", "biología", "geografía", "imagen", "origen", "página", "vegetal", "urgente", "inteligente", "magia", "energía",
        "gimnasio", "registro", "sugerir", "agitar"]
GJ_J = ["garaje", "paisaje", "viaje", "equipaje", "personaje", "mensaje", "conserje", "tejer", "crujir", "dije", "dijiste", "trajimos",
        "condujeron", "relojería", "cerrajero", "extranjero", "jefe", "jirafa", "jinete", "ajeno", "objeto", "sujeto", "tejido", "mejilla",
        "brújula", "pasajero", "ejemplo", "abeja", "oreja"]


def gj_why(w):
    if w.endswith(("ger", "gir")) and w not in ("tejer", "crujir"):
        return "Los verbos acabados en -ger y -gir se escriben con g (salvo tejer y crujir)."
    if w in ("tejer", "crujir"):
        return "Tejer y crujir son excepciones: se escriben con j."
    if w.endswith("aje") or w.endswith("eje") or "aje" in w[-5:]:
        return "Las palabras acabadas en -aje y -eje se escriben con j."
    if w.endswith(("logía", "grafía")):
        return "Las terminaciones -logía y -grafía llevan g."
    if w.startswith("geo") or w.startswith("gen") or "gen" in w:
        return "Las palabras con gen y geo se escriben con g."
    if w.endswith(("gía", "gio", "gión", "gia")):
        return "Las terminaciones -gía, -gio, -gión llevan g."
    if w.endswith(("jero", "jería")):
        return "Las terminaciones -jero y -jería llevan j."
    if w in ("dije", "dijiste", "trajimos", "condujeron"):
        return "Los verbos que no tienen g ni j en el infinitivo (decir, traer, conducir) llevan j en el pasado."
    if "j" in w:
        return "Esta palabra se escribe con j."
    return "Esta palabra se escribe con g."


H_W = ["hacer", "hielo", "hierro", "hueso", "huevo", "huella", "hierba", "hueco", "huerto", "hombre", "hora", "hoja", "humo", "humano",
       "humilde", "hermano", "hermoso", "hospital", "hotel", "hiena", "helado", "harina", "hambre", "historia", "hijo", "hogar", "huracán",
       "había", "hecho", "hipopótamo", "hexágono", "hidratar", "zanahoria", "almohada", "búho", "deshacer", "ahorrar", "prohibir", "ahora", "cohete", "vehículo"]
H_NO = ["ola", "oso", "ojo", "árbol", "uva", "ala", "isla", "edad", "orilla", "uña", "abrir", "echar", "ancho", "ahí"]


def h_why(w):
    if w.startswith(("hie", "hue")):
        return "Las palabras que empiezan por hie- y hue- llevan h."
    if w.startswith(("hum",)):
        return "Las palabras que empiezan por hum- llevan h."
    if w.startswith(("hidr", "hip", "hex", "hiper")):
        return "Las palabras que empiezan por hidr-, hip-, hex- llevan h."
    if w.startswith(("hab", "hac", "hec", "hag")):
        return "Las formas de los verbos haber y hacer llevan h."
    if w in ("zanahoria", "almohada", "búho", "deshacer", "ahorrar", "prohibir", "ahora", "cohete", "vehículo"):
        return "Es una h intercalada: va en medio de la palabra."
    return "Esta palabra empieza por h, aunque no suene."


ADV = {"los adverbios de lugar": ["aquí", "allí", "cerca", "lejos", "arriba", "abajo", "dentro", "fuera", "delante", "detrás"],
       "los adverbios de tiempo": ["hoy", "ayer", "mañana", "ahora", "pronto", "tarde", "siempre", "nunca", "luego", "todavía"],
       "los adverbios de modo": ["bien", "mal", "deprisa", "despacio", "así", "rápidamente", "fácilmente", "mejor", "peor", "alegremente"],
       "los adverbios de cantidad": ["mucho", "poco", "bastante", "demasiado", "muy", "más", "menos", "casi", "nada", "tanto"]}
ADV_ORA = [("Mi casa está lejos.", "lejos", "lugar"), ("Llegamos tarde al cine.", "tarde", "tiempo"), ("Lucía canta muy bien.", "bien", "modo"),
           ("Hoy comemos paella.", "hoy", "tiempo"), ("El gato duerme fuera.", "fuera", "lugar"), ("Habla despacio, por favor.", "despacio", "modo"),
           ("Comes demasiado rápido.", "demasiado", "cantidad"), ("Mañana iremos al museo.", "mañana", "tiempo"), ("Deja la caja aquí.", "aquí", "lugar"),
           ("El examen me salió mal.", "mal", "modo"), ("Siempre desayuno fruta.", "siempre", "tiempo"), ("Nadas muy deprisa.", "deprisa", "modo"),
           ("Mi abuelo vive cerca.", "cerca", "lugar"), ("Trabaja poco.", "poco", "cantidad"), ("Ahora empieza la película.", "ahora", "tiempo"),
           ("Los niños juegan arriba.", "arriba", "lugar"), ("Has crecido bastante este año.", "bastante", "cantidad"), ("Resolvió el problema fácilmente.", "fácilmente", "modo"),
           ("Mi hermano come poco por la noche.", "poco", "cantidad"), ("El autobús llegó pronto a la estación.", "pronto", "tiempo"), ("Los gatos esperan dentro de casa.", "dentro", "lugar"),
           ("Marta conduce muy despacio por la ciudad.", "despacio", "modo"), ("Nunca bebo refrescos con la comida.", "nunca", "tiempo"), ("Tu mochila pesa demasiado para ti.", "demasiado", "cantidad"),
           ("Los coches aparcan detrás del edificio.", "detrás", "lugar"), ("Ayer visitamos a la abuela.", "ayer", "tiempo"), ("El equipo jugó mal el domingo.", "mal", "modo"),
           ("Todavía no he terminado los deberes.", "todavía", "tiempo"), ("El perro corre alegremente por el prado.", "alegremente", "modo"), ("Ese pastel lleva mucho azúcar.", "mucho", "cantidad")]
PREP = ["a", "ante", "bajo", "con", "contra", "de", "desde", "durante", "en", "entre", "hacia", "hasta", "mediante", "para", "por", "según", "sin", "sobre", "tras"]
PREP_ORA = [("El libro está sobre la mesa.", "sobre"), ("Voy al cine con mis amigos.", "con"), ("Trabaja desde las ocho.", "desde"), ("El gato duerme bajo la cama.", "bajo"),
            ("Caminamos hacia el río.", "hacia"), ("Llegó sin paraguas.", "sin"), ("Estudio para el examen.", "para"), ("Esperé hasta las diez.", "hasta"),
            ("El regalo es para ti.", "para"), ("Vivo en Valencia.", "en"), ("Salió tras la cena.", "tras"), ("Lo guardé entre los libros.", "entre"),
            ("Habló durante una hora.", "durante"), ("Juega contra el equipo azul.", "contra"), ("Según el mapa, es por aquí.", "según")]
NO_PREP = ["la", "mesa", "muy", "y", "pero", "rápido", "casa", "este", "mi", "ayer", "corre", "bonito"]


def adv_find(R):
    o, a, t = R.choice(ADV_ORA)
    ws = [x.strip(".,") for x in o.split(" ") if x.strip(".,").lower() != a]
    ws = [x for x in ws if len(x) > 1]
    if len(ws) < 3:
        return None
    return it("¿Cuál es el adverbio en %s?" % gq(o.rstrip(".")), a, R.sample(ws, 3), "%s es un adverbio de %s: no cambia de forma." % (gq(a), t))


def prep_find(R):
    o, a = R.choice(PREP_ORA)
    ws = [x.strip(".,") for x in o.split(" ") if x.strip(".,").lower() != a and x.strip(".,").lower() not in PREP]
    if len(ws) < 3:
        return None
    return it("¿Cuál es la preposición en %s?" % gq(o.rstrip(".")), a, R.sample(ws, 3), "%s es una preposición: une palabras y no cambia de forma." % gq(a))


def prep_which(R):
    a = R.choice(PREP)
    return it("¿Qué palabra es una preposición?", a, R.sample(NO_PREP, 3), "%s está en la lista de las preposiciones: a, ante, bajo, con, contra, de, desde…" % gq(a))


COMP = [("sacapuntas", "sacar + puntas"), ("paraguas", "parar + aguas"), ("girasol", "girar + sol"), ("bocacalle", "boca + calle"), ("rompecabezas", "romper + cabezas"),
        ("abrelatas", "abrir + latas"), ("cumpleaños", "cumplir + años"), ("mediodía", "medio + día"), ("pelirrojo", "pelo + rojo"), ("lavaplatos", "lavar + platos"),
        ("cortacésped", "cortar + césped"), ("pasatiempo", "pasar + tiempo"), ("salvavidas", "salvar + vidas"), ("telaraña", "tela + araña"),
        ("aguanieve", "agua + nieve"), ("hispanohablante", "hispano + hablante"), ("puntapié", "punta + pie"), ("guardabarros", "guardar + barros"),
        ("rascacielos", "rascar + cielos"), ("sordomudo", "sordo + mudo"), ("altavoz", "alto + voz"), ("parabrisas", "parar + brisas")]
CLASE_P = {"las palabras primitivas": ["pan", "mar", "flor", "zapato", "libro", "casa", "papel", "árbol", "sol", "tierra"],
           "las palabras derivadas": ["panadero", "marinero", "florero", "zapatería", "librería", "casita", "papelera", "arboleda", "soleado", "terrestre"],
           "las palabras compuestas": ["sacapuntas", "girasol", "paraguas", "cumpleaños", "abrelatas", "pelirrojo", "rascacielos", "altavoz", "telaraña", "mediodía"]}
FAM = [("pan", "panadería"), ("mar", "marinero"), ("flor", "florista"), ("zapato", "zapatero"), ("libro", "librería"), ("casa", "caserío"), ("papel", "papelería"),
       ("árbol", "arboleda"), ("sol", "soleado"), ("tierra", "terremoto"), ("leche", "lechería"), ("fruta", "frutero"), ("pez", "pecera"),
       ("hielo", "deshielo"), ("caja", "cajero"), ("carta", "cartero"), ("jardín", "jardinero"), ("diente", "dentista"), ("niño", "niñez"),
       ("nube", "nublado")]

NARR = [("narrador", "la voz que cuenta la historia"), ("personajes", "quienes participan en la historia"), ("espacio", "el lugar donde ocurre la historia"),
        ("tiempo", "cuándo ocurre la historia"), ("planteamiento", "la parte en la que se presentan los personajes y la situación"),
        ("nudo", "la parte en la que aparece el problema"), ("desenlace", "la parte en la que se resuelve el problema"), ("protagonista", "el personaje principal"),
        ("antagonista", "el personaje que se opone al protagonista"), ("diálogo", "la conversación entre los personajes"), ("título", "el nombre de la historia"),
        ("narrador en primera persona", "el que cuenta la historia y además participa en ella (yo)"),
        ("narrador en tercera persona", "el que cuenta la historia desde fuera (él, ella)")]
FRAG = [("Había una vez una niña que vivía con su abuela junto al bosque.", "planteamiento"), ("Un día, el lobo engañó a la niña y llegó antes a casa de la abuela.", "nudo"),
        ("Al final, el leñador salvó a la abuela y todos vivieron tranquilos.", "desenlace"), ("Érase una vez un pastor que cuidaba sus ovejas en la montaña.", "planteamiento"),
        ("Pero una noche desaparecieron tres ovejas y nadie sabía por qué.", "nudo"), ("Por fin encontraron las ovejas en una cueva y regresaron al rebaño.", "desenlace"),
        ("Hace mucho tiempo, en un castillo lejano, vivía un rey muy goloso.", "planteamiento"), ("De repente, el cocinero se puso enfermo y no había quién hiciera pasteles.", "nudo"),
        ("Finalmente, la princesa aprendió a cocinar y el rey quedó encantado.", "desenlace"), ("En un pueblo de pescadores vivía un niño llamado Tomás.", "planteamiento"),
        ("Una mañana, una tormenta arrastró su barca mar adentro.", "nudo"), ("Al día siguiente, unos marineros lo rescataron y volvió a casa.", "desenlace"),
        ("Había una vez un ratón que vivía en una biblioteca enorme.", "planteamiento"), ("Pero un día el bibliotecario trajo un gato muy hambriento.", "nudo"),
        ("Desde entonces, el ratón y el gato se hicieron amigos y leían juntos.", "desenlace"), ("En lo alto de una colina vivía una familia de conejos.", "planteamiento"),
        ("Una noche, un zorro rondó la madriguera buscando comida.", "nudo"), ("Al amanecer, el zorro se marchó y los conejos celebraron una fiesta.", "desenlace")]
VOZ = [("Yo nunca había visto un mar tan grande.", "narrador en primera persona"), ("Ella abrió la puerta despacio.", "narrador en tercera persona"),
       ("Aquel verano aprendí a nadar en el río.", "narrador en primera persona"), ("Los niños corrieron hacia el castillo.", "narrador en tercera persona"),
       ("Mi abuelo me regaló un reloj antiguo.", "narrador en primera persona"), ("El dragón se escondió en la cueva.", "narrador en tercera persona"),
       ("Cuando llegué al colegio, todos me miraron.", "narrador en primera persona"), ("Marta guardó el secreto durante años.", "narrador en tercera persona"),
       ("Nunca olvidaré el día en que encontré aquel mapa.", "narrador en primera persona"), ("El pirata enterró el cofre bajo una palmera.", "narrador en tercera persona"),
       ("Me desperté y vi que la casa estaba vacía.", "narrador en primera persona"), ("Los dos hermanos cruzaron el puente de madera.", "narrador en tercera persona"),
       ("Aquella noche no pude dormir por los truenos.", "narrador en primera persona"), ("La bruja preparó una sopa de calabaza.", "narrador en tercera persona"),
       ("Mi perro y yo exploramos la cueva.", "narrador en primera persona"), ("El caballero llegó tarde al torneo.", "narrador en tercera persona")]


def UNITS(grade):
    if grade == "3-primaria":
        return [
            I("G", "el-sustantivo", "El sustantivo", "El sustantivo",
              "Reconocer y clasificar los sustantivos: comunes y propios, individuales y colectivos, concretos y abstractos.",
              "distinguir sustantivos comunes y propios, individuales y colectivos, concretos y abstractos",
              "El sustantivo nombra personas, animales, cosas e ideas.", "Propio: Lucía. Colectivo: rebaño (muchas ovejas). Abstracto: alegría.",
              ["El sustantivo (o nombre) nombra personas, animales, cosas, lugares e ideas.", "Los propios nombran uno en concreto y van con mayúscula (Madrid); los comunes, a cualquiera (ciudad).",
               "Los colectivos nombran un grupo en singular (enjambre = muchas abejas). Los abstractos nombran lo que no se puede ver ni tocar (miedo, amistad)."],
              [("¿Cuál es el colectivo de «oveja»?", ["Muchas ovejas forman un rebaño."], "rebaño"), ("¿«Alegría» es concreto o abstracto?", ["No se puede tocar."], "abstracto")],
              [("Pensar que «bosque» es un nombre individual.", "Es colectivo: muchos árboles."), ("Escribir «madrid» con minúscula.", "Es propio: Madrid.")],
              [("¿Qué es un sustantivo colectivo?", "Uno que, en singular, nombra un conjunto: rebaño, orquesta, enjambre."), ("¿Qué es un sustantivo abstracto?", "Uno que nombra ideas o sentimientos: amistad, miedo.")],
              lambda K: std5(K, [("Individual y colectivo", COLECT, "¿Qué sustantivo colectivo nombra un conjunto de {k}?", "¿Qué nombra el sustantivo colectivo «{v}»?", dict(fe="{v}: un conjunto de {k}")),
                                 ("Comunes, propios, abstractos", SUST_T, "¿Cuál de estos es de {g}?", "¿Cuál de estos NO es de {g}?"),
                                 ("Concretos y abstractos", SUST_C, "¿Cuál de estos es de {g}?", "¿Cuál de estos NO es de {g}?")],
                             ["«Madrid» es un nombre propio.", "«Rebaño» es un nombre colectivo.", "«Amistad» es un nombre abstracto.", "«Mesa» es un nombre concreto.",
                              "Los nombres propios llevan mayúscula.", "«Enjambre» es el colectivo de «abeja».", "«Ciudad» es un nombre común."],
                             [("«Bosque» es un nombre individual.", "Es colectivo: muchos árboles."), ("«Miedo» es un nombre concreto.", "Es abstracto."),
                              ("«Lucía» es un nombre común.", "Es propio."), ("Los nombres comunes llevan mayúscula.", "Solo los propios."),
                              ("«Orquesta» es el colectivo de «árbol».", "Es el de «músico»."), ("«Pelota» es un nombre abstracto.", "Es concreto: se puede tocar.")],
                             "el sustantivo")),
            I("G", "el-adjetivo-y-sus-grados", "El adjetivo y sus grados", "Grados del adjetivo",
              "Reconocer el grado positivo, comparativo y superlativo del adjetivo y formar superlativos.",
              "distinguir los grados del adjetivo y formar el superlativo con -ísimo",
              "Positivo, comparativo y superlativo.", "alto → más alto que → altísimo (o muy alto).",
              ["El grado positivo dice la cualidad sin más: alto.", "El comparativo compara: más alto que, menos alto que, tan alto como.",
               "El superlativo la dice en grado máximo: altísimo, muy alto."],
              [("Superlativo de «rico»", ["c → qu delante de i."], "riquísimo"), ("«Tan alta como»", ["Compara dos cosas."], "grado comparativo")],
              [("Escribir «ricísimo».", "Se escribe riquísimo."), ("Decir «más mejor».", "Mejor ya es comparativo.")],
              [("¿Cómo se forma el superlativo?", "Con muy delante (muy alto) o con -ísimo (altísimo)."), ("¿Qué es el comparativo de igualdad?", "tan … como: tan alto como.")],
              lambda K: std5(K, [("Forma el superlativo", SUPER, "¿Cuál es el superlativo de «{k}»?", "¿De qué adjetivo es el superlativo «{v}»?", dict(fe="{k} → {v}")),
                                 ("¿En qué grado está?", GRADOS, "¿En qué grado está el adjetivo de esta oración? {k}", None, dict(extra=("la oración no tiene adjetivo",))),
                                 ("Más grados", GRADOS, "Indica el grado del adjetivo: {k}", None, dict(extra=("la oración no tiene adjetivo",)))],
                             ["«Altísimo» está en grado superlativo.", "«Más alto que» es comparativo.", "«Alto» está en grado positivo.", "El superlativo de «rico» es riquísimo.",
                              "«Tan alto como» es un comparativo de igualdad.", "«Muy alto» es superlativo.", "El superlativo de «largo» es larguísimo."],
                             [("«Altísimo» está en grado positivo.", "Es superlativo."), ("El superlativo de «rico» es ricísimo.", "Es riquísimo."),
                              ("«Más alto que» es superlativo.", "Es comparativo."), ("«Muy alto» es comparativo.", "Es superlativo."),
                              ("Se dice «más mejor».", "Se dice «mejor»."), ("«Tan alto como» es positivo.", "Es comparativo.")],
                             "los grados del adjetivo")),
            I("G", "los-determinantes", "Los determinantes", "Los determinantes",
              "Reconocer los determinantes artículos, demostrativos, posesivos y numerales.",
              "encontrar el determinante de un grupo de palabras y decir de qué clase es",
              "El determinante va delante del nombre.", "Artículo: el. Demostrativo: este. Posesivo: mi. Numeral: tres.",
              ["Los determinantes acompañan al nombre y van delante de él.", "Artículos: el, la, un… Demostrativos (cerca o lejos): este, ese, aquel.",
               "Posesivos (de quién): mi, tu, su, nuestro. Numerales (cuántos o qué orden): tres, primer."],
              [("¿Qué clase de determinante es «aquella»?", ["Indica lejanía."], "demostrativo"), ("Determinante de «tus zapatos»", ["De quién: tus."], "tus, posesivo")],
              [("Confundir «mi» (posesivo) con «mí» (pronombre).", "Mi libro, para mí."), ("Pensar que «tres» no es determinante.", "Es numeral.")],
              [("¿Qué indican los demostrativos?", "Si algo está cerca (este), a media distancia (ese) o lejos (aquel)."), ("¿Qué indican los posesivos?", "A quién pertenece algo: mi, tu, su…")],
              lambda K: std5(K, [("Busca el determinante", [(K.F(det_find), 20)]), ("¿Qué clase es?", [(K.F(det_kind), 20)]),
                                 ("Clasifica", DET, "¿Cuál de estos está entre {g}?", "¿Cuál de estos NO está entre {g}?")],
                             ["«Este» es un determinante demostrativo.", "«Mi» es un determinante posesivo.", "«Tres» es un determinante numeral.", "«La» es un artículo.",
                              "Los determinantes van delante del nombre.", "«Aquel» indica que algo está lejos.", "«Nuestro» es un posesivo."],
                             [("«Este» es un determinante posesivo.", "Es demostrativo."), ("Los determinantes van detrás del nombre.", "Van delante."),
                              ("«Mi» es un artículo.", "Es posesivo."), ("«Cinco» es un demostrativo.", "Es numeral."), ("«Aquel» indica que algo está cerca.", "Indica lejanía."),
                              ("«Unos» es un posesivo.", "Es un artículo.")],
                             "los determinantes")),
            I("G", "los-pronombres-personales", "Los pronombres personales", "Los pronombres",
              "Reconocer los pronombres personales y usarlos para sustituir al nombre.",
              "cambiar nombres por pronombres y decir la persona y el número de cada pronombre",
              "El pronombre sustituye al nombre.", "Lucía → ella. Pablo y tú → vosotros.",
              ["Los pronombres personales sustituyen al nombre para no repetirlo: Lucía canta → Ella canta.",
               "Primera persona: yo, nosotros. Segunda: tú, vosotros. Tercera: él, ella, ellos, ellas."],
              [("¿Qué pronombre sustituye a «Pedro y Juan»?", ["Dos chicos: ellos."], "ellos"), ("¿Qué persona es «nosotras»?", ["Primera, plural."], "primera persona del plural")],
              [("Decir «él» para María.", "María → ella."), ("Confundir «tú» con «tu».", "Tú (pronombre) lleva tilde; tu (posesivo) no.")],
              [("¿Para qué sirven los pronombres?", "Para no repetir los nombres."), ("¿Qué pronombre uso para «tú y yo»?", "Nosotros o nosotras.")],
              lambda K: std5(K, [("Cambia por un pronombre", PRON, "¿Qué pronombre sustituye a «{k}»?", None, dict(fe="{k} → {v}")),
                                 ("Persona y número", PRON_PERS, "¿Qué persona es el pronombre «{k}»?", "¿Qué pronombre es de la {v}?", dict(fe="«{k}» es de la {v}")),
                                 ("En la oración", [(K.F(pron_ora), 20)])],
                             ["«Ella» es un pronombre personal.", "«Nosotros» es primera persona del plural.", "«Tú» lleva tilde cuando es pronombre.",
                              "Los pronombres sustituyen al nombre.", "«Ellos» es tercera persona del plural.", "«Yo» es primera persona del singular.", "«Lucía» se sustituye por «ella»."],
                             [("«Nosotros» es tercera persona.", "Es primera persona del plural."), ("«Pablo» se sustituye por «ella».", "Se sustituye por «él»."),
                              ("Los pronombres acompañan al nombre.", "Lo sustituyen."), ("«Vosotros» es primera persona.", "Es segunda persona del plural."),
                              ("«Tú» nunca lleva tilde.", "Lleva tilde cuando es pronombre."), ("«Ellas» es singular.", "Es plural.")],
                             "los pronombres")),
            I("G", "el-verbo-persona-numero-y-tiempo", "El verbo: persona, número y tiempo", "El verbo",
              "Reconocer el infinitivo y la conjugación, la persona, el número y el tiempo (presente, pasado y futuro).",
              "conjugar verbos en presente, pasado y futuro y decir su persona y su conjugación",
              "El verbo cambia según quién y cuándo.", "Infinitivo en -ar, -er, -ir. Presente, pasado y futuro.",
              ["El infinitivo es el nombre del verbo: cantar, comer, vivir.", "Primera conjugación -ar, segunda -er, tercera -ir.",
               "El verbo cambia de forma según la persona (yo, tú, él…) y el tiempo: canto, canté, cantaré."],
              [("Nosotros ___ (comer, futuro)", ["comer + emos"], "comeremos"), ("¿Qué persona es «vivís»?", ["Vosotros vivís."], "segunda persona del plural")],
              [("Decir «yo cantó».", "Yo canté; él cantó."), ("Pensar que «comer» es de la primera conjugación.", "Termina en -er: segunda.")],
              [("¿Qué es el infinitivo?", "La forma que da nombre al verbo: saltar, correr, subir."), ("¿Cuántas conjugaciones hay?", "Tres: -ar, -er, -ir.")],
              lambda K: std5(K, [("Conjuga", [(K.F(G.conj_q, V3, T3), 20)]), ("¿Qué persona?", [(K.F(G.person_q, V3[:14], T3), 20)]),
                                 ("¿Qué conjugación?", [(K.F(G.inf_q, V3[:14]), 20)])],
                             ["«Cantar» es de la primera conjugación.", "«Comer» es de la segunda conjugación.", "«Vivir» es de la tercera conjugación.",
                              "«Cantaremos» está en futuro.", "«Comí» está en pasado.", "«Nosotros» es primera persona del plural.", "El infinitivo termina en -ar, -er o -ir."],
                             [("«Vivir» es de la primera conjugación.", "Es de la tercera."), ("«Cantaré» está en pasado.", "Está en futuro."),
                              ("Se dice «yo cantó».", "Se dice «yo canté»."), ("«Comer» termina en -ir.", "Termina en -er."),
                              ("«Saltamos» es tercera persona.", "Es primera persona del plural."), ("Hay cinco conjugaciones.", "Hay tres.")],
                             "el verbo")),
            I("O", "la-silaba-tonica", "La sílaba tónica", "Sílaba tónica",
              "Identificar la sílaba tónica y clasificar las palabras en agudas, llanas y esdrújulas.",
              "encontrar la sílaba tónica y decir si una palabra es aguda, llana o esdrújula",
              "La sílaba tónica suena más fuerte.", "Aguda: la última (ca-mión). Llana: la penúltima (ca-sa). Esdrújula: la antepenúltima (pá-ja-ro).",
              ["Al decir una palabra, una sílaba suena con más fuerza: es la sílaba tónica.", "Si es la última, la palabra es aguda; si es la penúltima, llana; si es la antepenúltima, esdrújula.",
               "Para encontrarla, llama a la palabra como si la gritaras: ¡ca-MIÓN!"],
              [("Tónica de «ventana»", ["ven – TA – na"], "ta"), ("«Teléfono» es…", ["te – LÉ – fo – no: antepenúltima."], "esdrújula")],
              [("Pensar que la tónica siempre lleva tilde.", "Casa tiene tónica (ca) y no lleva tilde."), ("Contar desde el principio.", "Se cuenta desde el final.")],
              [("¿Todas las palabras tienen sílaba tónica?", "Sí, todas las de más de una sílaba."), ("¿Las esdrújulas llevan tilde?", "Sí, siempre.")],
              lambda K: std5(K, [("¿Cuál es la tónica?", [(K.F(G.tonic_syl), 20)]), ("Aguda, llana o esdrújula", [(K.F(G.classify), 20)]),
                                 ("Más palabras", [(K.F(G.tonic_syl, G.TILDES), 20)])],
                             ["La sílaba tónica es la que suena más fuerte.", "«Camión» es aguda.", "«Casa» es llana.", "«Pájaro» es esdrújula.",
                              "Las esdrújulas siempre llevan tilde.", "La tónica de «ventana» es ta.", "Contamos las sílabas desde el final."],
                             [("La sílaba tónica siempre lleva tilde.", "No siempre: casa no lleva tilde."), ("«Pájaro» es llana.", "Es esdrújula."),
                              ("«Camión» es esdrújula.", "Es aguda."), ("La tónica de «ventana» es ven.", "Es ta."), ("Contamos las sílabas desde el principio.", "Desde el final."),
                              ("«Casa» es aguda.", "Es llana.")],
                             "la sílaba tónica")),
            I("O", "la-b-y-la-v", "La b y la v", "La b y la v",
              "Aplicar las reglas de b y v: mb, nv, bl, br, -aba, -bir, -bilidad, adjetivos en -avo, -ivo.",
              "elegir entre b y v aplicando las reglas más útiles",
              "Siempre mb y nv.", "bl, br, -aba, -bir, -bilidad con b; -ivo, -avo con v.",
              ["Después de m va b (cambio); después de n va v (enviar).", "Se escriben con b: bl y br (blusa, brazo), el pasado en -aba (saltaba), los verbos en -bir (escribir) y -bilidad.",
               "Se escriben con v los adjetivos en -avo, -ave, -evo, -eve, -ivo (octavo, suave, nuevo, activo)."],
              [("ca_io (cambio)", ["Después de m: b."], "b"), ("acti_o", ["Adjetivo en -ivo."], "v")],
              [("Escribir «canbio».", "Delante de b, m: cambio."), ("Escribir «cantava».", "El pasado -aba lleva b."), ("Escribir «vivir» con b.", "Vivir es una excepción de -bir.")],
              [("¿Hay excepciones en -bir?", "Sí: hervir, servir y vivir."), ("¿Y si no hay regla?", "Consulta el diccionario.")],
              lambda K: std5(K, [("Palabras con b", [(G.spell_pair(K.R, BV_B, "bv", bv_why), 20)]), ("Palabras con v", [(G.spell_pair(K.R, BV_V, "bv", bv_why), 20)]),
                                 ("B y v mezcladas", [(G.spell_bad(K.R, BV_B + BV_V, "bv", bv_why), 20)])],
                             ["Después de m se escribe b.", "Después de n se escribe v.", "«Cantaba» se escribe con b.", "«Escribir» se escribe con b.",
                              "«Activo» se escribe con v.", "«Blusa» se escribe con b.", "«Vivir» es una excepción de los verbos en -bir."],
                             [("Después de n se escribe b.", "Se escribe v: enviar."), ("«Cantaba» se escribe con v.", "El pasado -aba lleva b."),
                              ("«Nuevo» se escribe con b.", "Los adjetivos en -evo llevan v."), ("«Cambio» se escribe con v.", "Después de m va b."),
                              ("Los verbos en -bir se escriben con v.", "Se escriben con b."), ("«Brazo» se escribe con v.", "br lleva b.")],
                             "la b y la v")),
            I("E", "tipos-de-oraciones", "Tipos de oraciones", "Tipos de oraciones",
              "Distinguir oraciones enunciativas (afirmativas y negativas), interrogativas, exclamativas y exhortativas.",
              "decir si una oración afirma, niega, pregunta, expresa emoción o da una orden",
              "Según lo que queremos decir.", "Enunciativa: informa. Interrogativa: pregunta (¿?). Exclamativa: emoción (¡!). Exhortativa: orden.",
              ["Las enunciativas informan: afirman (Hoy llueve) o niegan (No llueve).", "Las interrogativas preguntan y llevan ¿?; las exclamativas expresan emoción y llevan ¡!.",
               "Las exhortativas dan una orden o un consejo: Cierra la puerta."],
              [("«¡Qué frío!»", ["Emoción: ¡!"], "exclamativa"), ("«No tengo hambre.»", ["Informa y niega."], "enunciativa negativa")],
              [("Olvidar el signo de apertura en las preguntas.", "En español se abre y se cierra: ¿Vienes?"), ("Confundir exclamativa y exhortativa.", "Exclamativa: emoción. Exhortativa: orden.")],
              [("¿Las exhortativas llevan siempre ¡!?", "No necesariamente: Cierra la puerta."), ("¿Qué signos lleva una pregunta?", "El signo de interrogación de apertura al principio y el de cierre al final: ¿Vienes?")],
              lambda K: std5(K, [("¿Qué tipo es?", TIPOS, "¿Qué tipo de oración es esta? {k}", None),
                                 ("Más oraciones", TIPOS, "Clasifica la oración: {k}", None),
                                 ("Busca la oración", TIPOS, "¿Qué clase de oración es esta según lo que expresa? {k}", "¿Cuál de estas oraciones es {v}?")],
                             ["«¿Vienes?» es interrogativa.", "«¡Qué bonito!» es exclamativa.", "«Cierra la puerta.» es exhortativa.", "«No quiero sopa.» es enunciativa negativa.",
                              "Las preguntas llevan signo de interrogación al principio y al final.", "Las enunciativas informan.", "«Hoy llueve.» es enunciativa afirmativa."],
                             [("«¿Vienes?» es exclamativa.", "Es interrogativa."), ("Las preguntas solo llevan signo de interrogación al final.", "Lo llevan al principio y al final."),
                              ("«Cierra la puerta.» es interrogativa.", "Es exhortativa."), ("«No tengo frío.» es afirmativa.", "Es negativa."),
                              ("Las exclamativas dan órdenes.", "Expresan emoción."), ("«Mañana es lunes.» es exhortativa.", "Es enunciativa afirmativa.")],
                             "los tipos de oraciones")),
            I("V", "prefijos-y-sufijos", "Prefijos y sufijos", "Prefijos y sufijos",
              "Formar palabras derivadas con prefijos y sufijos y conocer su significado.",
              "reconocer prefijos y sufijos, saber qué significan y formar palabras nuevas",
              "Prefijo delante, sufijo detrás.", "des-hacer (lo contrario), pan-adero (oficio), perr-ito (pequeño).",
              ["El prefijo va delante de la palabra y cambia su significado: hacer → deshacer.", "El sufijo va detrás: pan → panadero, casa → casita.",
               "Así se forman palabras derivadas."],
              [("Contrario de «posible»", ["Prefijo im-"], "imposible"), ("¿Qué significa -ito en «librito»?", ["Pequeño."], "pequeño")],
              [("Escribir «inposible».", "Delante de p se escribe m: imposible."), ("Confundir prefijo y sufijo.", "Prefijo: delante. Sufijo: detrás.")],
              [("¿Qué significa «re-»?", "Volver a hacer: releer, rehacer."), ("¿Qué indica «-ería»?", "Una tienda: frutería, panadería.")],
              lambda K: std5(K, [("Prefijos", PREF, "¿Qué prefijo y qué significado tiene «{k}»?", "¿Qué palabra lleva el prefijo «{v}»?", dict(fe="{k}: {v}")),
                                 ("Sufijos", SUF, "¿Qué sufijo y qué significado tiene «{k}»?", "¿Qué palabra lleva el sufijo «{v}»?", dict(fe="{k}: {v}")),
                                 ("Lo contrario con prefijo", PREF_C, "¿Cuál es lo contrario de «{k}» formado con un prefijo?", "¿De qué palabra se forma «{v}»?", dict(fe="{k} → {v}"))],
                             ["«Des-» significa lo contrario.", "«Re-» significa volver a.", "«-ito» indica pequeño.", "«Panadero» lleva el sufijo -ero.",
                              "El prefijo va delante de la palabra.", "«Imposible» lleva el prefijo im-.", "«Frutería» lleva el sufijo -ería."],
                             [("El sufijo va delante de la palabra.", "Va detrás."), ("«Re-» significa lo contrario.", "Significa volver a."),
                              ("«-azo» indica pequeño.", "Indica grande."), ("Se escribe «inposible».", "Se escribe imposible."),
                              ("«Panadero» lleva un prefijo.", "Lleva un sufijo: -ero."), ("«Sub-» significa encima.", "Significa debajo.")],
                             "los prefijos y sufijos")),
        ]
    return [
        I("G", "sujeto-y-predicado", "Sujeto y predicado", "Sujeto y predicado",
          "Reconocer el sujeto y el predicado de la oración y la concordancia entre sujeto y verbo.",
          "encontrar el sujeto y el predicado, el verbo de la oración y la concordancia",
          "Sujeto: quién. Predicado: qué se dice.", "Pregunta al verbo «¿quién?»: Los pájaros (sujeto) cantan por la mañana (predicado).",
          ["El sujeto es de quien se dice algo; el predicado es lo que se dice. El núcleo del predicado es el verbo.",
           "Para encontrar el sujeto, pregunta al verbo ¿quién?: ¿Quién canta? Los pájaros.",
           "El sujeto y el verbo concuerdan en número y persona: el pájaro canta, los pájaros cantan."],
          [("Sujeto de «Me gusta el chocolate»", ["¿Qué me gusta? El chocolate."], "el chocolate")],
          [("Pensar que el sujeto siempre va al principio.", "Puede ir detrás: Me duelen los pies."), ("Decir «los niños juega».", "Concuerdan: los niños juegan.")],
          [("¿Puede no aparecer el sujeto?", "Sí: «Jugamos» tiene sujeto omitido (nosotros)."), ("¿Qué es el núcleo del predicado?", "El verbo.")],
          lambda K: std5(K, [("Sujeto y predicado", [(K.F(sujeto), 20)]), ("El verbo", [(K.F(nucleo), 20)]), ("La concordancia", [(K.F(concord_sv), 20)])],
                         ["El sujeto es de quien se dice algo.", "El núcleo del predicado es el verbo.", "En «Me gusta el chocolate», el sujeto es el chocolate.",
                          "El sujeto y el verbo concuerdan en número.", "El sujeto puede ir detrás del verbo.", "«Jugamos» tiene el sujeto omitido.", "Para buscar el sujeto preguntamos ¿quién?"],
                         [("El sujeto siempre va al principio.", "Puede ir detrás del verbo."), ("El núcleo del predicado es un nombre.", "Es el verbo."),
                          ("En «Me gusta el chocolate», el sujeto es «me».", "Es «el chocolate»."), ("Se dice «los niños juega».", "Se dice «los niños juegan»."),
                          ("Toda oración tiene el sujeto escrito.", "Puede estar omitido."), ("El predicado es de quien se habla.", "Es lo que se dice del sujeto.")],
                         "el sujeto y el predicado")),
        I("G", "tiempos-simples-y-compuestos", "Tiempos simples y compuestos", "Tiempos verbales",
          "Conjugar los tiempos simples y compuestos del indicativo y reconocerlos.",
          "conjugar y reconocer el presente, los pretéritos y el futuro, simples y compuestos",
          "Compuesto: haber + participio.", "He cantado, había cantado. Simple: canto, cantaba, canté, cantaré.",
          ["Los tiempos simples tienen una sola palabra: canto, cantaba, canté, cantaré.", "Los compuestos usan haber + participio: he cantado, había cantado.",
           "El participio termina en -ado o -ido: cantado, comido, vivido (algunos son irregulares: hecho, dicho, puesto)."],
          [("Pretérito perfecto compuesto de «comer», yo", ["he + comido"], "he comido"), ("«Habíamos vivido»", ["había + participio"], "pretérito pluscuamperfecto")],
          [("Decir «he hacido».", "El participio de hacer es hecho."), ("Confundir «comí» y «comía».", "Comí: perfecto simple. Comía: imperfecto.")],
          [("¿Qué es un participio?", "La forma en -ado o -ido que usamos con haber."), ("¿Cuántas palabras tiene un tiempo compuesto?", "Dos: haber y el participio.")],
          lambda K: std5(K, [("Conjuga", [(K.F(G.conj_q, V4, T4), 20)]), ("¿Qué tiempo es?", [(K.F(G.conj_q, V4[:14], T4, True), 20)]),
                             ("Simple o compuesto", sorted(set(SIMPCOMP)), "La forma «{k}», ¿es simple o compuesta?", None, dict(extra=("no es un verbo", "es un infinitivo")))],
                         ["«He cantado» es un tiempo compuesto.", "«Canté» es un tiempo simple.", "Los tiempos compuestos usan el verbo haber.", "El participio de «hacer» es hecho.",
                          "«Cantaba» es pretérito imperfecto.", "«Había comido» es pretérito pluscuamperfecto.", "«Cantaremos» es futuro simple."],
                         [("«He cantado» es un tiempo simple.", "Es compuesto."), ("El participio de «hacer» es hacido.", "Es hecho."),
                          ("Los tiempos compuestos usan el verbo ser.", "Usan haber."), ("«Comía» es pretérito perfecto simple.", "Es imperfecto."),
                          ("«Cantaré» es pasado.", "Es futuro."), ("Los tiempos simples tienen dos palabras.", "Tienen una.")],
                         "los tiempos verbales")),
        I("O", "reglas-de-acentuacion", "Las reglas de acentuación", "La tilde",
          "Aplicar las reglas generales de acentuación de agudas, llanas y esdrújulas.",
          "decidir si una palabra lleva tilde según sea aguda, llana o esdrújula",
          "Agudas en vocal, n, s; llanas en otra; esdrújulas, siempre.", "camión, árbol, pájaro llevan tilde; reloj, casa no.",
          ["Agudas: llevan tilde si terminan en vocal, n o s (camión, sofá).", "Llanas: llevan tilde si NO terminan en vocal, n o s (árbol, lápiz).",
           "Esdrújulas: llevan tilde siempre (pájaro, música)."],
          [("¿Lleva tilde «reloj»?", ["Aguda terminada en j."], "No"), ("¿Lleva tilde «arbol»?", ["Llana terminada en l."], "Sí: árbol")],
          [("Escribir «examen» con tilde.", "Llana en n: sin tilde."), ("Escribir «camion».", "Aguda en n: camión.")],
          [("¿Por qué «lápiz» lleva tilde?", "Es llana y termina en z."), ("¿Y los plurales?", "Pueden cambiar: examen → exámenes, camión → camiones.")],
          lambda K: std5(K, [("¿Cuál está bien escrita?", [(K.F(G.needs_tilde), 20)]), ("¿Lleva tilde?", [(K.F(G.why_tilde), 20)]),
                             ("Clasifica", [(K.F(G.classify), 20)])],
                         ["Las esdrújulas siempre llevan tilde.", "«Camión» lleva tilde porque es aguda y termina en n.", "«Reloj» no lleva tilde.", "«Árbol» lleva tilde porque es llana y termina en l.",
                          "«Examen» no lleva tilde.", "«Pájaro» es esdrújula.", "«Casa» es llana y no lleva tilde."],
                         [("Las llanas terminadas en vocal llevan tilde.", "Las que terminan en vocal no la llevan."), ("«Reloj» lleva tilde.", "Es aguda en j: sin tilde."),
                          ("«Examen» lleva tilde.", "Es llana en n: sin tilde."), ("Las esdrújulas nunca llevan tilde.", "La llevan siempre."),
                          ("«Camión» no lleva tilde.", "Es aguda en n: la lleva."), ("«Árbol» es aguda.", "Es llana.")],
                         "la tilde")),
        I("O", "la-g-y-la-j", "La g y la j", "La g y la j",
          "Aplicar las reglas de g y j: -ger, -gir, gen, geo, -logía, -aje, -eje, -jero, -jería.",
          "elegir entre g y j delante de e, i aplicando las reglas",
          "-ger y -gir con g; -aje y -jero con j.", "coger, elegir, gente, geografía; garaje, cerrajero, dije.",
          ["Los verbos en -ger y -gir se escriben con g: coger, elegir (salvo tejer y crujir).", "gen, geo, -logía, -gía, -gión llevan g: gente, geografía, biología, región.",
           "-aje, -eje, -jero, -jería llevan j: viaje, cerrajero, relojería. Y el pasado de decir, traer, conducir: dije, traje, conduje."],
          [("reco_er", ["Verbo en -ger."], "g"), ("via_e", ["Termina en -aje."], "j")],
          [("Escribir «elejir».", "Verbo en -gir: elegir."), ("Escribir «garage».", "-aje: garaje."), ("Escribir «dijimos» con g.", "Dijimos: pasado de decir.")],
          [("¿Por qué «cojo» lleva j si «coger» lleva g?", "Delante de a, o, u la g sonaría distinta: cojo, coja."), ("¿Hay excepciones a -ger y -gir?", "Sí: tejer y crujir.")],
          lambda K: std5(K, [("Palabras con g", [(G.spell_pair(K.R, GJ_G, "g", gj_why), 20)]), ("Palabras con j", [(G.spell_pair(K.R, GJ_J, "g", gj_why), 20)]),
                             ("G y j mezcladas", [(G.spell_bad(K.R, GJ_G + GJ_J, "g", gj_why), 20)])],
                         ["«Coger» se escribe con g.", "«Garaje» se escribe con j.", "Los verbos en -gir llevan g.", "«Tejer» es una excepción.",
                          "«Geografía» lleva g.", "«Cerrajero» lleva j.", "«Dije» se escribe con j."],
                         [("«Elegir» se escribe con j.", "Se escribe con g."), ("«Garaje» se escribe con g.", "-aje lleva j."), ("«Tejer» se escribe con g.", "Es excepción: con j."),
                          ("«Gente» se escribe con j.", "gen lleva g."), ("«Dije» se escribe con g.", "Se escribe con j."), ("«Relojería» se escribe con g.", "-jería lleva j.")],
                         "la g y la j")),
        I("O", "la-h", "La h", "La h",
          "Escribir correctamente las palabras con h: hie-, hue-, hum-, hidr-, hip-, haber, hacer y h intercalada.",
          "reconocer las palabras que llevan h aunque no suene",
          "La h no suena, pero se escribe.", "hie-, hue-, hum-, hidr-, hip- y los verbos haber y hacer llevan h.",
          ["La h no tiene sonido, por eso hay que fijarse al escribir.", "Llevan h las palabras que empiezan por hie-, hue- (hielo, huevo), hum- (humo), hidr-, hip-, hex-.",
           "También las formas de haber y hacer (había, hecho) y algunas en medio de palabra (zanahoria, almohada)."],
          [("_uevo", ["Empieza por hue-."], "h"), ("¿Cuál está bien: «aora» o «ahora»?", ["h intercalada."], "ahora")],
          [("Escribir «uevo».", "hue- lleva h: huevo."), ("Escribir «a echo» por «ha hecho».", "Del verbo hacer: hecho.")],
          [("¿Por qué no suena la h?", "Hace siglos sonaba; hoy solo se escribe."), ("¿Cómo sé si lleva h?", "Aplica las reglas y, si dudas, usa el diccionario.")],
          lambda K: std5(K, [("¿Cuál está bien?", [(G.spell(K.R, H_W, "h", h_why), 20)]), ("¿Cuál está mal?", [(G.spell_bad(K.R, H_W, "h", h_why), 20)]),
                             ("¿Con h o sin h?", [(G.spell_bad(K.R, H_W + H_NO, "h", h_why), 20)])],
                         ["«Huevo» se escribe con h.", "La h no suena.", "«Hielo» empieza por hie- y lleva h.", "«Zanahoria» tiene una h intercalada.",
                          "«Había» se escribe con h.", "«Humo» empieza por hum- y lleva h.", "«Ola» del mar no lleva h."],
                         [("«Huevo» se escribe sin h.", "hue- lleva h."), ("La h suena como la j.", "La h no suena."), ("«Hielo» se escribe «ielo».", "hie- lleva h."),
                          ("«Había» no lleva h.", "Las formas de haber llevan h."), ("«Zanahoria» se escribe «zanaoria».", "Tiene h intercalada."),
                          ("Todas las palabras que empiezan por vocal llevan h.", "No: ola, oso, árbol.")],
                         "la h")),
        I("G", "adverbios-y-preposiciones", "Adverbios y preposiciones", "Adverbios y preposiciones",
          "Reconocer los adverbios (lugar, tiempo, modo, cantidad) y las preposiciones.",
          "encontrar adverbios y preposiciones y clasificar los adverbios",
          "El adverbio dice dónde, cuándo, cómo o cuánto.", "Aquí (lugar), hoy (tiempo), bien (modo), mucho (cantidad). Preposiciones: a, con, de, en, para, por…",
          ["Los adverbios no cambian de forma y dicen dónde (aquí), cuándo (hoy), cómo (bien) o cuánto (mucho).", "Las preposiciones unen palabras: a, ante, bajo, con, contra, de, desde, durante, en, entre, hacia, hasta, mediante, para, por, según, sin, sobre, tras."],
          [("Adverbio en «Llegamos tarde»", ["¿Cuándo? tarde."], "tarde"), ("Preposición en «Vivo en Valencia»", ["Une vivo y Valencia."], "en")],
          [("Decir que «rápido» en «coche rápido» es adverbio.", "Ahí es adjetivo (dice cómo es el coche)."), ("Pensar que las preposiciones cambian de forma.", "No cambian nunca.")],
          [("¿Qué adverbios terminan en -mente?", "Muchos de modo: rápidamente, fácilmente."), ("¿Las preposiciones cambian?", "No: siempre son iguales.")],
          lambda K: std5(K, [("Busca el adverbio", [(K.F(adv_find), 20)]), ("Clases de adverbios", ADV, "¿Cuál de estos está entre {g}?", "¿Cuál de estos NO está entre {g}?"),
                             ("Preposiciones", [(K.F(prep_find), 12), (K.F(prep_which), 8)])],
                         ["«Aquí» es un adverbio de lugar.", "«Hoy» es un adverbio de tiempo.", "«Bien» es un adverbio de modo.", "«Mucho» es un adverbio de cantidad.",
                          "«Con» es una preposición.", "Los adverbios no cambian de forma.", "«Para» es una preposición."],
                         [("«Aquí» es un adverbio de tiempo.", "Es de lugar."), ("Los adverbios cambian de género y número.", "No cambian."),
                          ("«Mesa» es una preposición.", "Es un nombre."), ("«Ayer» es un adverbio de modo.", "Es de tiempo."),
                          ("Las preposiciones cambian de forma.", "No cambian."), ("«Despacio» es un adverbio de cantidad.", "Es de modo.")],
                         "los adverbios y las preposiciones")),
        I("V", "palabras-derivadas-y-compuestas", "Palabras derivadas y compuestas", "Derivadas y compuestas",
          "Distinguir palabras primitivas, derivadas y compuestas y reconocer familias de palabras.",
          "saber si una palabra es primitiva, derivada o compuesta y de qué palabras se forma",
          "Primitiva: pan. Derivada: panadero. Compuesta: sacapuntas.", "Las compuestas unen dos palabras: saca + puntas.",
          ["Las palabras primitivas no vienen de otra: pan, flor.", "Las derivadas se forman con prefijos o sufijos: panadero, florero.",
           "Las compuestas unen dos palabras: sacapuntas (sacar + puntas), girasol (girar + sol). Las palabras de la misma familia comparten la raíz."],
          [("«Girasol»", ["girar + sol"], "compuesta"), ("Familia de «mar»", ["Comparten mar-."], "marinero")],
          [("Pensar que «florero» es compuesta.", "Es derivada: flor + -ero."), ("Escribir «para aguas».", "Se escribe junto: paraguas.")],
          [("¿Qué es una familia de palabras?", "Las palabras que comparten la misma raíz: pan, panadero, panadería."), ("¿Las compuestas se escriben juntas?", "Sí: rascacielos, cumpleaños.")],
          lambda K: std5(K, [("Compuestas", COMP, "¿De qué dos palabras se forma «{k}»?", "¿Qué palabra compuesta se forma con {v}?", dict(fe="{k} = {v}")),
                             ("Primitiva, derivada o compuesta", CLASE_P, "¿Cuál de estas está entre {g}?", "¿Cuál de estas NO está entre {g}?"),
                             ("Familias de palabras", FAM, "¿Qué palabra es de la familia de «{k}»?", "¿De qué palabra primitiva viene «{v}»?", dict(fe="«{v}» es de la familia de «{k}»"))],
                         ["«Sacapuntas» es una palabra compuesta.", "«Panadero» es una palabra derivada.", "«Pan» es una palabra primitiva.", "«Girasol» une girar y sol.",
                          "Las palabras de una familia comparten la raíz.", "«Marinero» es de la familia de «mar».", "«Cumpleaños» se escribe junto."],
                         [("«Florero» es una palabra compuesta.", "Es derivada."), ("«Sol» es una palabra derivada.", "Es primitiva."),
                          ("«Paraguas» se escribe «para aguas».", "Se escribe junto."), ("«Panadero» es primitiva.", "Es derivada."),
                          ("«Marinero» es de la familia de «pan».", "Es de la familia de «mar»."), ("Las compuestas tienen un solo sufijo.", "Unen dos palabras.")],
                         "las palabras derivadas y compuestas")),
        I("C", "el-cuento-y-la-narracion", "El cuento y la narración", "La narración",
          "Reconocer los elementos de la narración (narrador, personajes, espacio y tiempo) y sus partes.",
          "reconocer el narrador, los personajes, el espacio, el tiempo y las partes de un cuento",
          "Planteamiento, nudo y desenlace.", "El narrador cuenta; los personajes actúan en un espacio y un tiempo.",
          ["Una narración cuenta hechos que les ocurren a unos personajes en un lugar (espacio) y un momento (tiempo).",
           "Tiene tres partes: planteamiento (presentación), nudo (problema) y desenlace (solución).",
           "El narrador puede contar en primera persona (yo) o en tercera (él, ella)."],
          [("«Érase una vez un pastor…»", ["Presenta al personaje."], "planteamiento"), ("«Aquel verano aprendí a nadar.»", ["Cuenta con yo."], "primera persona")],
          [("Confundir el narrador con el autor.", "El narrador es la voz que cuenta; el autor escribe el libro."), ("Poner el problema en el desenlace.", "El problema es el nudo.")],
          [("¿Qué es el protagonista?", "El personaje principal de la historia."), ("¿Dónde está el problema del cuento?", "En el nudo.")],
          lambda K: std5(K, [("Los elementos", NARR, "En una narración, ¿qué significa «{k}»?", "¿Cómo se llama {v}?", dict(fe="{k}: {v}")),
                             ("Las partes", FRAG, "¿A qué parte del cuento pertenece este fragmento? {k}", "¿Qué fragmento pertenece al {v}?", dict(extra=("es el título del cuento",))),
                             ("El narrador", VOZ, "¿Quién cuenta esta historia? {k}", "¿Qué oración está contada por un {v}?", dict(extra=("el autor del libro", "un personaje que no habla")))],
                         ["El nudo es la parte en la que aparece el problema.", "El desenlace resuelve el problema.", "El narrador es la voz que cuenta la historia.",
                          "El protagonista es el personaje principal.", "El espacio es el lugar donde ocurre la historia.", "«Érase una vez» suele empezar el planteamiento.",
                          "Un narrador en primera persona dice «yo»."],
                         [("El problema aparece en el desenlace.", "Aparece en el nudo."), ("El narrador y el autor son siempre lo mismo.", "El narrador es la voz que cuenta."),
                          ("El espacio es cuándo ocurre la historia.", "Es dónde."), ("El planteamiento resuelve el problema.", "Lo resuelve el desenlace."),
                          ("Un narrador en tercera persona dice «yo».", "Dice él, ella."), ("El antagonista es el personaje principal.", "Es el que se opone al protagonista.")],
                         "la narración")),
    ]
