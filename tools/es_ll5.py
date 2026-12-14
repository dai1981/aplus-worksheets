# -*- coding: utf-8 -*-
"""Lengua 5.º y 6.º de Primaria（tercer ciclo）。"""
from es_len import I, std5
from es_sci import it, gq
from ela_common import item_cs
import es_len_gen as G
import es_len_lex as L

# ------------------------------------------------------------ 5.º: modos verbales
VM = ["cantar", "saltar", "bailar", "estudiar", "trabajar", "comer", "beber", "correr", "aprender", "vivir", "subir", "partir", "escuchar", "pintar"]


def _imper(v, p):
    """imperativo afirmativo: tú (p=1) y vosotros (p=4)"""
    return L.conj(v, "presente", 2) if p == 1 else v[:-1] + "d"


def modo_q(R):
    v = R.choice(VM)
    k = R.random()
    if k < 0.4:
        t = R.choice(["presente", "pretérito perfecto simple", "pretérito imperfecto", "futuro simple"])
        p = R.randrange(6)
        f, m = L.conj(v, t, p), "indicativo"
    elif k < 0.8:
        p = R.randrange(6)
        f, m = L.conj(v, "presente de subjuntivo", p), "subjuntivo"
    else:
        p = R.choice([1, 4])
        f, m = _imper(v, p), "imperativo"
    if m == "imperativo" and p == 1:
        return None          # «canta» también es indicativo
    if m == "subjuntivo" and f in {L.conj(v, t, q) for t in ("presente", "pretérito perfecto simple") for q in range(6)}:
        return None
    wr = [x for x in ["indicativo", "subjuntivo", "imperativo", "infinitivo"] if x != m]
    why = {"indicativo": "presenta la acción como algo real", "subjuntivo": "expresa deseo, duda o posibilidad", "imperativo": "da una orden"}[m]
    return it("¿En qué modo está la forma %s (verbo %s)?" % (gq(f), gq(v)), m, wr, "%s está en %s: %s." % (gq(f), m, why))


SUBJ_T = [("Ojalá {s} ___ pronto.", "regresar"), ("Quiero que {s} ___ conmigo.", "bailar"), ("Espero que {s} ___ el examen.", "aprobar"),
          ("Es posible que {s} ___ tarde.", "cenar"), ("Mi madre quiere que {s} ___ la habitación.", "ordenar"), ("Ojalá {s} ___ la carrera.", "ganar"),
          ("Necesito que {s} ___ la verdad.", "escuchar"), ("Dudo que {s} ___ tan rápido.", "correr"),
          ("Me alegra que {s} ___ aquí.", "vivir"), ("Te pido que {s} ___ la puerta.", "abrir")]
SUJ = [("tú", 1), ("vosotros", 4), ("Lucía", 2), ("mis primos", 5), ("nosotros", 3)]


def subj_fill(R):
    t, v = R.choice(SUBJ_T)
    if v == "aprobar":
        v = "estudiar"
        t = "Espero que {s} ___ para el examen."
    s, p = R.choice(SUJ)
    a = L.conj(v, "presente de subjuntivo", p)
    wr = [L.conj(v, x, p) for x in ("presente", "futuro simple", "pretérito perfecto simple")]
    wr = [x for x in dict.fromkeys(wr) if x != a]
    return it("Completa con el verbo %s: %s" % (gq(v), t.format(s=s)), a, wr[:3], "Tras «%s» se usa el subjuntivo: %s." % (t.split(" {s}")[0].lower(), a))


def imper_fill(R):
    v = R.choice(VM)
    p = R.choice([1, 4])
    who = "ti" if p == 1 else "vosotros"
    a = _imper(v, p)
    wr = [_imper(v, 5 - p), L.conj(v, "presente", p), v[:-2] + ("ar" if v.endswith("ar") else "er" if v.endswith("er") else "ir")]
    wr = [x for x in dict.fromkeys(wr) if x != a]
    if len(wr) < 3:
        wr.append(L.conj(v, "presente de subjuntivo", p))
    wr = [x for x in dict.fromkeys(wr) if x != a]
    return it("Completa la orden dirigida a %s con el verbo %s: ¡___ ahora!" % (who, gq(v)), a.capitalize(), [x.capitalize() for x in wr[:3]],
              "El imperativo de %s para %s es %s." % (gq(v), "tú" if p == 1 else "vosotros", gq(a)))


# ------------------------------------------------------------ verbos irregulares
IRRV = ["ser", "estar", "ir", "tener", "hacer", "decir", "poder", "querer", "venir", "poner", "saber", "salir", "traer", "dar", "ver"]
IRR_T = ["presente", "pretérito perfecto simple", "futuro simple", "presente de subjuntivo"]


def inf_irr(R):
    v = R.choice(IRRV)
    t = R.choice(IRR_T)
    p = R.randrange(6)
    f = L.conj(v, t, p)
    if v in ("ser", "ir") and t == "pretérito perfecto simple":
        return None          # fui: ser o ir
    wr = [x for x in IRRV if x != v and f not in {L.conj(x, tt, q) for tt in IRR_T for q in range(6)}]
    return it("¿Cuál es el infinitivo de %s?" % gq(f), v, R.sample(wr, 3), "%s es una forma del verbo %s (%s, %s)." % (gq(f), gq(v), t, L.PERS[p]))


def irr_err(R):
    pairs = [("andar", "anduve", "andé"), ("tener", "tuve", "tení"), ("hacer", "hice", "hací"), ("decir", "dije", "decí"), ("poner", "puse", "poní"),
             ("saber", "supe", "sabí"), ("traer", "traje", "traí"), ("venir", "vine", "vení"), ("poder", "pude", "podí"), ("querer", "quise", "querí"),
             ("caber", "cupe", "cabí"), ("conducir", "conduje", "conducí")]
    v, ok, bad = R.choice(pairs)
    others = [o for vv, o, _ in pairs if vv != v]
    return it("¿Cuál es la forma correcta del pretérito perfecto simple de %s (yo)?" % gq(v), ok, [bad, ok[:-1] + "í", R.choice(others)],
              "%s es irregular: yo %s, no «%s»." % (v.capitalize(), ok, bad))


# ------------------------------------------------------------ diptongo e hiato
DIP = ["aire", "cielo", "cuidado", "ciudad", "peine", "causa", "huevo", "nieve", "bueno", "piano", "agua", "viaje", "euro", "cuento", "siete", "fuego",
       "auto", "deuda", "hielo", "piedra", "suelo", "jaula", "boina", "reina", "lluvia", "ruido", "guante", "radio", "novio", "historia"]
HIA = ["país", "río", "tío", "poeta", "leer", "oído", "maíz", "baúl", "día", "frío", "aéreo", "caer", "museo", "toalla", "héroe", "océano", "raíz",
       "reír", "oasis", "zoológico", "teatro", "pelear", "creer", "aldea", "tranvía", "sandía", "maestro", "paella", "canoa", "bacalao"]
TRI = ["buey", "uruguay", "estudiáis", "limpiéis", "miau", "guau", "averiguáis", "copiáis", "cambiáis", "paraguay"]
VS = "aeiouáéíóúü"


def grupo(w):
    """(vocales seguidas, tipo)"""
    s = L.silabas(w)
    flat = w
    i = 0
    while i < len(flat) - 1:
        if flat[i] in VS and (flat[i + 1] in VS or (flat[i + 1] == "y" and i + 2 == len(flat))):
            j = i
            while j + 1 < len(flat) and (flat[j + 1] in VS or (flat[j + 1] == "y" and j + 2 == len(flat))):
                j += 1
            grp = flat[i:j + 1]
            if i > 0 and flat[i - 1] in "qg" and flat[i] == "u" and j + 1 <= len(flat) and len(grp) == 2 and grp[1] in "eiéí":
                i = j + 1
                continue
            # ¿en la misma sílaba?
            pos = 0
            idx = []
            for k, x in enumerate(s):
                idx += [k] * len(x)
            same = len(set(idx[i:j + 1])) == 1
            if len(grp) >= 3 and same:
                return grp, "triptongo"
            return grp, "diptongo" if same else "hiato"
        i += 1
    return None, None


def dh_q(R):
    w = R.choice(DIP + HIA + TRI)
    g, t = grupo(w)
    if not g:
        return None
    s = L.silabas(w)
    wr = [x for x in ["diptongo", "hiato", "triptongo", "no tiene vocales juntas"] if x != t]
    why = {"diptongo": "las dos vocales van en la misma sílaba", "hiato": "las vocales van en sílabas distintas",
           "triptongo": "las tres vocales van en la misma sílaba"}[t]
    return it("En %s, las vocales %s forman…" % (gq(w), gq(g)), t, wr, "%s se separa %s: %s." % (gq(w), " – ".join(s), why))


def dh_find(R):
    t = R.choice(["diptongo", "hiato"])
    a = R.choice(DIP if t == "diptongo" else HIA)
    wr = R.sample(HIA if t == "diptongo" else DIP, 3)
    return it("¿Qué palabra tiene un %s?" % t, a, wr, "%s: %s." % (gq(a), " – ".join(L.silabas(a))))


def hiato_tilde(R):
    w = R.choice([x for x in HIA if any(c in x for c in "íú")])
    b = L.sin_tilde(w)
    wr = [b] + [x for x in L.faltas(w, "tilde") if x != b]
    wr = [x for x in dict.fromkeys(wr) if x != w][:3]
    if len(wr) < 3:
        return None
    return it("¿Cuál está bien escrita?", w, wr, "%s lleva tilde en la í o la ú para romper el diptongo: %s." % (gq(w), " – ".join(L.silabas(w))))


# ------------------------------------------------------------ tilde diacrítica
DIAC = {("él", "el"): (["{N} dice que {x} vendrá mañana.", "Este regalo es para {x}.", "Fui al cine con {x}."],
                       ["{x} perro de {N} ladra mucho.", "Me gusta {x} verano.", "{x} tren llega a las ocho."]),
        ("tú", "tu"): (["¿Vienes {x} a la fiesta?", "{x} siempre llegas pronto.", "Lo sabes {x} mejor que nadie."],
                       ["¿Dónde está {x} mochila?", "Me encanta {x} bici.", "{x} hermano juega al fútbol."]),
        ("mí", "mi"): (["Este libro es para {x}.", "A {x} me gusta la pizza.", "Hazlo por {x}."],
                       ["{x} casa está lejos.", "Te presento a {x} amiga {N}.", "{x} gato duerme mucho."]),
        ("sí", "si"): (["{N} dijo que {x}.", "¡Claro que {x}!", "Eso {x} me gusta."],
                       ["{x} llueve, no saldremos.", "No sé {x} vendrá.", "{x} estudias, aprobarás."]),
        ("té", "te"): (["Me gusta el {x} con limón.", "¿Quieres un {x} caliente?", "Tomamos {x} en la merienda."],
                       ["{x} quiero mucho.", "Mañana {x} llamo.", "¿{x} gusta el helado?"]),
        ("sé", "se"): (["Ya {x} la respuesta.", "No {x} dónde está {N}.", "Yo {x} nadar."],
                       ["{N} {x} peina cada mañana.", "El niño {x} cayó.", "Aquí {x} vende pan."]),
        ("más", "mas"): (["Quiero {x} sopa.", "Tengo {x} libros que tú.", "Corre {x} rápido."], []),
        ("dé", "de"): (["Dile que te {x} el libro.", "Espero que me {x} una respuesta.", "Ojalá {N} me {x} la razón."],
                       ["Es un vaso {x} agua.", "Vengo {x} Sevilla.", "La casa {x} {N} es grande."])}


def _cap(x):
    i = 1 if x[:1] in "¿¡" else 0
    return x[:i] + x[i].upper() + x[i + 1:]


def diac_q(R):
    pairs = sorted(DIAC)
    pr = R.choice(pairs)
    ac, no = pr
    yes_s, no_s = DIAC[pr]
    use_ac = R.random() < 0.5 or not no_s
    tpl = R.choice(yes_s if use_ac else no_s)
    n = R.choice(G.NAMES)
    good = _cap(tpl.format(x=ac if use_ac else no, N=n))
    bad = _cap(tpl.format(x=no if use_ac else ac, N=n))
    others = []
    for pr2 in pairs:
        if pr2 == pr:
            continue
        a2, n2 = pr2
        y2, no2 = DIAC[pr2]
        if no2 and R.random() < 0.5:
            t2 = R.choice(no2)
            x = a2
        else:
            t2 = R.choice(y2)
            x = n2
        s2 = t2.format(x=x, N=R.choice(G.NAMES))
        others.append(_cap(s2))
    wr = [bad] + R.sample(others, 2)
    DA = {"él": "pronombre", "tú": "pronombre", "mí": "pronombre", "sí": "afirmación o pronombre", "té": "la bebida", "sé": "del verbo saber",
          "más": "adverbio de cantidad", "dé": "del verbo dar"}
    DN = {"el": "artículo", "tu": "posesivo", "mi": "posesivo", "si": "conjunción (condición o duda)", "te": "pronombre", "se": "pronombre",
          "mas": "conjunción (pero)", "de": "preposición"}
    why = "Aquí va %s. %s, con tilde, es %s; %s, sin tilde, es %s." % (gq(ac if use_ac else no), _cap(ac), DA[ac], no, DN[no])
    return item_cs("¿En qué oración está bien usada la tilde?", good, wr, why)


# ------------------------------------------------------------ ll e y
LL_W = ["calle", "valle", "muelle", "sello", "cuchillo", "pasillo", "bombilla", "ardilla", "mantequilla", "rodilla", "camello", "botella", "estrella",
        "llave", "lluvia", "llorar", "lleno", "galleta", "pollo", "caballo", "silla", "orilla", "toalla", "tortilla", "amarillo", "anillo"]
Y_W = ["rey", "ley", "hoy", "muy", "hay", "voy", "estoy", "soy", "jersey", "yegua", "yeso", "yema", "ayer", "mayo", "playa", "rayo", "payaso",
       "joya", "cayó", "leyó", "oyendo", "creyendo", "huyó", "construyó", "proyecto", "desayuno"]


def lly_why(w):
    if w.endswith(("illo", "illa")):
        return "Las palabras acabadas en -illo e -illa llevan ll."
    if w.endswith(("alle", "elle", "ello", "ella")):
        return "Las terminaciones -alle, -elle, -ello, -ella llevan ll."
    if w.endswith("y") and len(w) > 1:
        return "Al final de palabra, el sonido i sin acento se escribe y."
    if w in ("cayó", "leyó", "oyendo", "creyendo", "huyó", "construyó"):
        return "Los verbos que no tienen ll ni y en el infinitivo (caer, leer, oír…) llevan y."
    if w.startswith("ye"):
        return "Las palabras que empiezan por ye- llevan y."
    if "y" in w:
        return "Esta palabra se escribe con y."
    return "Esta palabra se escribe con ll."


# ------------------------------------------------------------ puntuación
COSAS = ["pan", "leche", "huevos", "manzanas", "arroz", "queso", "tomates", "galletas", "zumo", "aceite", "patatas", "yogures"]


def punt_q(R):
    k = R.choice(["enum", "voc", "dos", "preg", "excl"])
    n = R.choice(G.NAMES)
    if k == "enum":
        a, b, c, d = R.sample(COSAS, 4)
        ok = "Compré %s, %s, %s y %s." % (a, b, c, d)
        wr = ["Compré %s %s %s y %s." % (a, b, c, d), "Compré %s, %s, %s, y %s." % (a, b, c, d), "Compré, %s, %s, %s y %s." % (a, b, c, d)]
        why = "En una enumeración separamos los elementos con coma, pero no ponemos coma antes de y."
    elif k == "voc":
        v = R.choice(["ven aquí", "cierra la ventana", "te llama tu madre", "has ganado", "pásame la sal", "date prisa"])
        ok = "%s, %s." % (n, v)
        wr = ["%s %s." % (n, v), "%s: %s." % (n, v), "%s; %s." % (n, v)]
        why = "El nombre de la persona a quien hablamos (vocativo) se separa con coma."
    elif k == "dos":
        a, b, c = R.sample(COSAS, 3)
        ok = "En la lista hay tres cosas: %s, %s y %s." % (a, b, c)
        wr = ["En la lista hay tres cosas, %s, %s y %s." % (a, b, c), "En la lista hay tres cosas; %s, %s y %s." % (a, b, c),
              "En la lista hay tres cosas %s, %s, y %s." % (a, b, c)]
        why = "Los dos puntos anuncian una enumeración."
    elif k == "preg":
        v = R.choice(["vendrás mañana", "has hecho los deberes", "quieres jugar", "te gusta el cine", "has visto a mi perro"])
        ok = "%s, ¿%s?" % (n, v)
        wr = ["%s, %s." % (n, v), "%s ¿%s?" % (n, v), "%s; ¿%s?" % (n, v)]
        why = "La pregunta lleva signo de apertura (¿) y de cierre (?); el vocativo va fuera, separado por coma."
    else:
        v = R.choice(["qué alegría verte", "qué susto me has dado", "cuánto has crecido", "qué bien lo has hecho"])
        ok = "¡%s, %s!" % (v[0].upper() + v[1:], n)
        wr = ["%s, %s." % (v[0].upper() + v[1:], n), "¡%s %s!" % (v[0].upper() + v[1:], n), "¿%s, %s?" % (v[0].upper() + v[1:], n)]
        why = "Las exclamaciones llevan signo de apertura (¡) y de cierre (!)."
    return item_cs("¿Qué oración está bien puntuada?", ok, wr, why)


SIGNOS = [("separar los elementos de una enumeración", "la coma"), ("separar el nombre de la persona a quien hablamos", "la coma"),
          ("anunciar una enumeración", "los dos puntos"), ("después del saludo de una carta", "los dos puntos"), ("cerrar una oración", "el punto"),
          ("indicar que algo queda sin terminar", "los puntos suspensivos"), ("marcar lo que dice un personaje en un diálogo", "la raya"),
          ("citar las palabras exactas de alguien", "las comillas"), ("encerrar una aclaración", "los paréntesis"), ("separar oraciones de un mismo párrafo", "el punto y seguido"),
          ("terminar un párrafo", "el punto y aparte"), ("terminar un texto", "el punto final"), ("expresar una pregunta", "los signos de interrogación"),
          ("expresar emoción o sorpresa", "los signos de exclamación"), ("separar oraciones largas relacionadas", "el punto y coma")]

# ------------------------------------------------------------ homófonas
HOMO = [("hola", "saludo"), ("ola", "onda del mar"), ("hecho", "del verbo hacer"), ("echo", "del verbo echar"), ("vaca", "animal que da leche"),
        ("baca", "soporte en el techo del coche"), ("tubo", "pieza hueca y alargada"), ("tuvo", "del verbo tener"), ("bello", "hermoso"),
        ("vello", "pelo fino del cuerpo"), ("votar", "dar el voto"), ("botar", "hacer que algo rebote"), ("rayar", "hacer rayas"), ("rallar", "desmenuzar con un rallador"),
        ("casa", "vivienda"), ("caza", "acción de cazar"), ("hierba", "planta pequeña del campo"), ("hierva", "del verbo hervir"), ("valla", "cerca o barrera"),
        ("vaya", "del verbo ir"), ("cayó", "del verbo caer"), ("calló", "del verbo callar"), ("honda", "profunda"), ("onda", "ondulación"), ("ciervo", "animal con cuernos"),
        ("siervo", "criado o esclavo"), ("hay", "del verbo haber"), ("ay", "expresa dolor"), ("halla", "del verbo hallar (encontrar)"), ("haya", "del verbo haber o árbol")]
HOMO_TAG = {w: i // 2 for i, (w, _) in enumerate(HOMO)}
HOMO_FILL = [("La ___ del mar es muy alta.", "ola", "hola"), ("___, ¿cómo estás?", "Hola", "Ola"), ("Ya he ___ los deberes.", "hecho", "echo"),
             ("Te ___ de menos.", "echo", "hecho"), ("La ___ da mucha leche.", "vaca", "baca"), ("Pusimos las maletas en la ___ del coche.", "baca", "vaca"),
             ("El agua pasa por el ___.", "tubo", "tuvo"), ("Mi hermana ___ fiebre ayer.", "tuvo", "tubo"), ("¡Qué paisaje tan ___!", "bello", "vello"),
             ("Los mayores de edad pueden ___.", "votar", "botar"), ("Sabe ___ la pelota.", "botar", "votar"), ("Hay que ___ el queso.", "rallar", "rayar"),
             ("No debes ___ la mesa.", "rayar", "rallar"), ("La ___ del zorro está prohibida.", "caza", "casa"), ("Mi ___ tiene jardín.", "casa", "caza"),
             ("La ___ del parque está verde.", "hierba", "hierva"), ("Espera a que el agua ___.", "hierva", "hierba"), ("Saltó la ___ del jardín.", "valla", "vaya"),
             ("Quiero que ___ al médico.", "vaya", "valla"), ("El vaso se ___ al suelo.", "cayó", "calló"), ("Cuando entró el profesor, todos se ___.", "calló", "cayó"),
             ("El pozo es muy ___.", "honda", "onda"), ("En el bosque vimos un ___.", "ciervo", "siervo"), ("No ___ pan en casa.", "hay", "ay"), ("¡___, qué daño!", "Ay", "Hay"),
             ("Espero que no ___ tráfico.", "haya", "halla"), ("Siempre ___ la solución.", "halla", "haya"),
             ("El surfista cogió una ___ enorme.", "ola", "hola"), ("Dijo ___ a todos al entrar.", "hola", "ola"), ("Es un ___ que llovió mucho.", "hecho", "echo"),
             ("Cada mañana ___ sal a la sopa.", "echo", "hecho"), ("La ___ del coche llevaba las bicis.", "baca", "vaca"), ("Ordeñaron la ___ por la mañana.", "vaca", "baca"),
             ("El ___ de la pasta de dientes está vacío.", "tubo", "tuvo"), ("Nadie ___ miedo en la tormenta.", "tuvo", "tubo"), ("Tiene un ___ fino en los brazos.", "vello", "bello"),
             ("El domingo vamos a ___ en las elecciones.", "votar", "botar"), ("El balón no deja de ___.", "botar", "votar"), ("Vamos a ___ zanahoria para la ensalada.", "rallar", "rayar"),
             ("El gato puede ___ el sofá con las uñas.", "rayar", "rallar"), ("El león sale de ___ al amanecer.", "caza", "casa"), ("Volvemos a ___ a las seis.", "casa", "caza"),
             ("La vaca come ___ fresca.", "hierba", "hierva"), ("Deja que la leche ___ un minuto.", "hierva", "hierba"), ("Pintaron la ___ de blanco.", "valla", "vaya"),
             ("Ojalá te ___ bien el examen.", "vaya", "valla"), ("La manzana se ___ del árbol.", "cayó", "calló"), ("El perro se ___ al oír su nombre.", "calló", "cayó"),
             ("Buceamos en la parte más ___ del lago.", "honda", "onda"), ("El agua formó una ___ al tirar la piedra.", "onda", "honda"),
             ("El ___ corría por el bosque.", "ciervo", "siervo"), ("En la Edad Media, el ___ trabajaba para el señor.", "siervo", "ciervo"),
             ("¿___ alguien en casa?", "Hay", "Ay"), ("Puede que ___ llegado ya.", "haya", "halla"), ("El detective ___ una pista.", "halla", "haya")]
HOMO_FILL = [(q.replace("Cuando entró el profesor, todos se ___.", "Cuando entró el profesor, Luis se ___."), a, b) for q, a, b in HOMO_FILL]
HOMO_FILL = [(q, "calló" if q.startswith("Cuando entró") else a, b) for q, a, b in HOMO_FILL]


def homo_fill(R):
    q, a, b = R.choice(HOMO_FILL)
    pool = sorted({x for _, x, y in HOMO_FILL for x in (x, y)} - {a, b})
    pool = [x for x in pool if x[0].isupper() == a[0].isupper()]
    if len(pool) < 2:
        return None
    return item_cs("Completa: %s" % q, a, [b] + R.sample(pool, 2), "%s y %s suenan igual, pero significan cosas distintas. Aquí va %s." % (gq(a), gq(b), gq(a)))


# ------------------------------------------------------------ el poema
RIMA_W = ["canción", "corazón", "razón", "ratón", "montón", "camión", "balcón", "jabón", "amor", "flor", "calor", "dolor", "color", "sol", "farol",
          "caracol", "luna", "cuna", "una", "laguna", "fortuna", "mar", "cantar", "pensar", "lugar", "alba", "malva", "salva", "casa", "pasa", "cama",
          "rama", "llama", "playa", "raya", "vida", "herida", "partida", "ventana", "mañana", "campana", "rana", "cielo", "pañuelo", "vuelo", "suelo",
          "camino", "destino", "molino", "pino", "noche", "coche", "broche", "verde", "pierde", "muerde", "gato", "rato", "plato", "zapato", "nube",
          "sube", "tuve", "estrella", "bella", "huella", "doncella", "lejos", "espejos", "viejos", "tarde", "arde", "alarde", "risa", "brisa", "prisa"]


def rima_part(w):
    s = L.silabas(w)
    t = L.tonica(w)
    tail = "".join(s[t:])
    # desde la vocal tónica
    v = L.sin_tilde(tail)
    for i, c in enumerate(v):
        if c in "aeiou":
            # en diptongo creciente (ie, ue, ia…), la tónica es la segunda
            if c in "iu" and i + 1 < len(v) and v[i + 1] in "aeo":
                continue
            return v[i:]
    return v


def vocales(x):
    return "".join(c for c in x if c in "aeiou")


def rima_q(R):
    a, b = R.sample(RIMA_W, 2)
    ra, rb = rima_part(a), rima_part(b)
    if ra == rb:
        t = "rima consonante"
    elif vocales(ra) == vocales(rb):
        t = "rima asonante"
    else:
        t = "no riman"
    wr = [x for x in ["rima consonante", "rima asonante", "no riman", "riman solo en la primera sílaba"] if x != t]
    why = {"rima consonante": "desde la vocal tónica se repiten vocales y consonantes (%s / %s)" % (ra, rb),
           "rima asonante": "desde la vocal tónica solo se repiten las vocales (%s / %s)" % (vocales(ra), vocales(rb)),
           "no riman": "desde la vocal tónica no se repiten los sonidos (%s / %s)" % (ra, rb)}[t]
    return it("¿Cómo riman %s y %s?" % (gq(a), gq(b)), t, wr, "%s." % why.capitalize())


def rima_find(R):
    a = R.choice(RIMA_W)
    ra = rima_part(a)
    cons = [w for w in RIMA_W if w != a and rima_part(w) == ra]
    if not cons:
        return None
    b = R.choice(cons)
    no = [w for w in RIMA_W if vocales(rima_part(w)) != vocales(ra)]
    return it("¿Qué palabra rima en consonante con %s?" % gq(a), b, R.sample(no, 3), "%s y %s repiten %s desde la vocal tónica." % (gq(a), gq(b), gq(ra)))


POEMAS = [(["Por la orilla del río", "camina un caracol;", "lleva su casa a cuestas", "y se esconde del sol."], 1),
          (["La luna se asoma", "detrás del tejado,", "el gato la mira", "muy enamorado.", "", "Le canta canciones", "con voz de violín,", "y ella se esconde", "detrás del jardín."], 2),
          (["Vuela la cometa,", "sube sin parar,", "quiere tocar las nubes", "y no quiere bajar."], 1),
          (["En mi huerto hay tomates,", "lechugas y pimientos.", "", "Los riego por la tarde", "y crecen muy contentos.", "", "Mi abuelo me enseña", "a plantar con paciencia."], 3),
          (["Llueve sobre el tejado,", "llueve sobre el jardín;", "las gotas hacen música", "como un tambor sin fin.", "", "Mañana saldrá el sol", "y todo brillará."], 2)]


def poema_q(R):
    lines, st = R.choice(POEMAS)
    nv = sum(1 for x in lines if x)
    txt = "<br>".join(x if x else "&nbsp;" for x in lines)
    pas = "<span class='pas'>%s</span>" % txt
    if R.random() < 0.5:
        return it("Lee el poema: %s¿Cuántos versos tiene?" % pas, str(nv), G.w3(R, str(nv), [str(x) for x in range(2, 12)]),
                  "Cada línea es un verso: hay %d versos." % nv)
    return it("Lee el poema: %s¿Cuántas estrofas tiene?" % pas, str(st), G.w3(R, str(st), [str(x) for x in range(1, 8)]),
              "Las estrofas son grupos de versos separados por un espacio: hay %d." % st)


GEN_L = [("el cuento", "género narrativo"), ("la novela", "género narrativo"), ("la fábula", "género narrativo"), ("la leyenda", "género narrativo"),
         ("el poema", "género lírico"), ("la canción", "género lírico"), ("la oda", "género lírico"), ("la nana", "género lírico"),
         ("la comedia", "género dramático"), ("la tragedia", "género dramático"), ("la obra de títeres", "género dramático"), ("el drama", "género dramático"),
         ("el mito", "género narrativo"), ("el romance", "género lírico"), ("el sainete", "género dramático")]
GEN_R = [("Cuenta una historia con narrador y personajes.", "género narrativo"), ("Expresa sentimientos, normalmente en verso.", "género lírico"),
         ("Está escrito para ser representado en un escenario.", "género dramático"), ("Tiene diálogos y acotaciones.", "género dramático"),
         ("Se organiza en versos y estrofas.", "género lírico"), ("Tiene planteamiento, nudo y desenlace.", "género narrativo"),
         ("Los personajes hablan directamente, sin narrador.", "género dramático"), ("Busca la musicalidad con la rima y el ritmo.", "género lírico"),
         ("Suele estar escrito en prosa y lo cuenta un narrador.", "género narrativo"), ("Se divide en actos y escenas.", "género dramático"),
         ("Usa recursos como la metáfora para expresar emociones.", "género lírico"), ("Incluye acotaciones para los actores.", "género dramático"),
         ("Presenta personajes, espacio y tiempo a través de un narrador.", "género narrativo"), ("Suele ser breve y musical, como una canción.", "género lírico"),
         ("Se escribe para el escenario y el público.", "género dramático"), ("Puede contar leyendas, mitos y fábulas.", "género narrativo")]

# ------------------------------------------------------------ 6.º: complementos
COMPL = [("Mi tío compró <u>un coche</u>.", "complemento directo"), ("Luis escribe <u>una carta</u>.", "complemento directo"),
         ("Lucía regaló flores <u>a su madre</u>.", "complemento indirecto"), ("El abuelo contó un cuento <u>a los nietos</u>.", "complemento indirecto"),
         ("Jugamos <u>en el parque</u>.", "complemento circunstancial de lugar"), ("Llegaré <u>mañana</u>.", "complemento circunstancial de tiempo"),
         ("Habla <u>muy despacio</u>.", "complemento circunstancial de modo"), ("Fui al médico <u>con mi padre</u>.", "complemento circunstancial de compañía"),
         ("Corta el pan <u>con un cuchillo</u>.", "complemento circunstancial de instrumento"), ("Lo hizo <u>por amor</u>.", "complemento circunstancial de causa"),
         ("El perro come <u>pienso</u>.", "complemento directo"), ("Di la verdad <u>a tus padres</u>.", "complemento indirecto"),
         ("Estudiamos <u>por la tarde</u>.", "complemento circunstancial de tiempo"), ("Vive <u>en Granada</u>.", "complemento circunstancial de lugar"),
         ("Ana saluda <u>a su vecina</u>.", "complemento directo"), ("Pedro envió un mensaje <u>a Marta</u>.", "complemento indirecto"),
         ("Trabaja <u>con alegría</u>.", "complemento circunstancial de modo"), ("Abrió la lata <u>con un abrelatas</u>.", "complemento circunstancial de instrumento"),
         ("Pinto <u>un paisaje</u>.", "complemento directo"), ("Compré un regalo <u>a mi hermana</u>.", "complemento indirecto"),
         ("Paseamos <u>por la playa</u>.", "complemento circunstancial de lugar"), ("Desayuno <u>todos los días</u>.", "complemento circunstancial de tiempo"),
         ("Bailaron <u>con sus amigos</u>.", "complemento circunstancial de compañía"), ("No salió <u>por la lluvia</u>.", "complemento circunstancial de causa"),
         ("Mi hermano toca <u>el violín</u>.", "complemento directo"), ("El cartero dio el paquete <u>al vecino</u>.", "complemento indirecto"),
         ("Corre <u>rápidamente</u>.", "complemento circunstancial de modo"), ("Nadamos <u>en la piscina</u>.", "complemento circunstancial de lugar")]
SUSTIT = [("Compré <u>el pan</u>.", "lo"), ("Compré <u>la leche</u>.", "la"), ("Leo <u>los cuentos</u>.", "los"), ("Riego <u>las plantas</u>.", "las"),
          ("Di un beso <u>a mi abuela</u>.", "le"), ("Escribo cartas <u>a mis amigos</u>.", "les"), ("Ana pinta <u>un cuadro</u>.", "lo"),
          ("Mario recoge <u>la mesa</u>.", "la"), ("Pedí ayuda <u>al profesor</u>.", "le"), ("Contamos un chiste <u>a las niñas</u>.", "les"),
          ("Lavo <u>los platos</u>.", "los"), ("Busco <u>las llaves</u>.", "las"), ("Regalé un libro <u>a Lucía</u>.", "le"), ("Abrimos <u>la puerta</u>.", "la"),
          ("Explico la lección <u>a los alumnos</u>.", "les"), ("Guardo <u>el balón</u>.", "lo")]
SUSTIT += [("Ana come <u>las fresas</u>.", "las"), ("Pinté <u>el muro</u>.", "lo"), ("Cierra <u>la ventana</u>.", "la"), ("Compramos <u>los billetes</u>.", "los"),
           ("Llevé flores <u>a mi tía</u>.", "le"), ("Envié fotos <u>a mis primos</u>.", "les"), ("Encontré <u>las gafas</u>.", "las"), ("Leí <u>el periódico</u>.", "lo"),
           ("Preparo <u>la cena</u>.", "la"), ("Pregunté la hora <u>a un señor</u>.", "le"), ("Devolví el balón <u>a los niños</u>.", "les"), ("Ordené <u>los juguetes</u>.", "los"),
           ("Dimos de comer <u>al perro</u>.", "le"), ("Escuché <u>la canción</u>.", "la")]

COPU = [("Mi hermana es médica.", "copulativa"), ("El cielo está nublado.", "copulativa"), ("Tu perro parece cansado.", "copulativa"),
        ("La sopa está caliente.", "copulativa"), ("Luis es muy alto.", "copulativa"), ("Las calles parecen limpias.", "copulativa"),
        ("Estos zapatos son nuevos.", "copulativa"), ("La profesora está contenta.", "copulativa"), ("Mi padre es cocinero.", "copulativa"),
        ("El examen fue fácil.", "copulativa"), ("Mi hermana estudia medicina.", "predicativa"), ("El cielo se nubló de repente.", "predicativa"),
        ("Tu perro duerme en el sofá.", "predicativa"), ("Luis juega al baloncesto.", "predicativa"), ("Las calles se llenaron de gente.", "predicativa"),
        ("La profesora corrige los exámenes.", "predicativa"), ("Mi padre cocina muy bien.", "predicativa"), ("Los niños cantan una canción.", "predicativa"),
        ("El tren llegó tarde.", "predicativa"), ("Marta lee un libro de aventuras.", "predicativa")]
ATRIB = [("Mi hermana es médica.", "médica"), ("El cielo está nublado.", "nublado"), ("Tu perro parece cansado.", "cansado"), ("La sopa está caliente.", "caliente"),
         ("Luis es muy alto.", "muy alto"), ("Las calles parecen limpias.", "limpias"), ("Estos zapatos son nuevos.", "nuevos"), ("La profesora está contenta.", "contenta"),
         ("Mi padre es cocinero.", "cocinero"), ("El examen fue fácil.", "fácil"), ("Aquella casa es de madera.", "de madera"), ("El agua del río está fría.", "fría"),
         ("Los alumnos parecen nerviosos.", "nerviosos"), ("La película fue divertidísima.", "divertidísima"), ("Mi abuela es simpática.", "simpática"),
         ("La ciudad está muy tranquila.", "muy tranquila"), ("Tu idea parece buena.", "buena"), ("El cielo está despejado.", "despejado"), ("Mis amigos son muy graciosos.", "muy graciosos"),
         ("La puerta está abierta.", "abierta"), ("El problema parece difícil.", "difícil"), ("Ese edificio es altísimo.", "altísimo"), ("Las naranjas están maduras.", "maduras"),
         ("Mi primo es bombero.", "bombero"), ("Los pasteles parecen ricos.", "ricos"), ("Aquel río es muy largo.", "muy largo"), ("La biblioteca está llena.", "llena"),
         ("Las tortugas son lentas.", "lentas")]


def atrib_q(R):
    o, a = R.choice(ATRIB)
    ws = o.rstrip(".").split(" ")
    v = [w for w in ws if w in ("es", "está", "parece", "son", "parecen", "fue")][0]
    i = ws.index(v)
    suj = " ".join(ws[:i])
    wr = [suj, v, suj + " " + v]
    wr = [x for x in dict.fromkeys(wr) if x != a]
    return it("¿Cuál es el atributo en %s?" % gq(o.rstrip(".")), a, wr[:3], "Con ser, estar o parecer, el atributo dice cómo es el sujeto: %s." % gq(a))


# ------------------------------------------------------------ voz pasiva
PAS = [("El cartero", "reparte", "las cartas", "son repartidas"), ("Los alumnos", "pintaron", "el mural", "fue pintado"), ("Mi abuela", "hizo", "la tarta", "fue hecha"),
       ("Los bomberos", "apagaron", "el fuego", "fue apagado"), ("El jardinero", "corta", "el césped", "es cortado"), ("La alcaldesa", "inauguró", "la biblioteca", "fue inaugurada"),
       ("Cervantes", "escribió", "el Quijote", "fue escrito"), ("Los médicos", "atienden", "a los pacientes", "son atendidos"), ("El viento", "derribó", "los árboles", "fueron derribados"),
       ("La policía", "detuvo", "al ladrón", "fue detenido"), ("Mi hermano", "lavó", "los platos", "fueron lavados"), ("El público", "aplaudió", "a la cantante", "fue aplaudida"),
       ("Los niños", "construyeron", "un castillo de arena", "fue construido"), ("El profesor", "corrige", "los exámenes", "son corregidos"), ("Los turistas", "visitan", "el museo", "es visitado"),
       ("Una tormenta", "destruyó", "el puente", "fue destruido"), ("El chef", "prepara", "los platos", "son preparados"), ("Picasso", "pintó", "el Guernica", "fue pintado"),
       ("Los vecinos", "limpiaron", "la playa", "fue limpiada"), ("El árbitro", "pita", "el final", "es pitado"), ("Los niños", "plantaron", "unos árboles", "fueron plantados"),
       ("El dentista", "revisa", "los dientes", "son revisados"), ("Mi padre", "arregló", "la bici", "fue arreglada"), ("La orquesta", "toca", "una sinfonía", "es tocada"),
       ("Los científicos", "descubrieron", "una vacuna", "fue descubierta"), ("El panadero", "hornea", "el pan", "es horneado"), ("La directora", "felicitó", "a los alumnos", "fueron felicitados"),
       ("El perro", "mordió", "la pelota", "fue mordida"), ("Los albañiles", "construyen", "la casa", "es construida"), ("Mi hermana", "escribió", "un poema", "fue escrito"),
       ("El granjero", "ordeña", "las vacas", "son ordeñadas"), ("El viento", "abrió", "la ventana", "fue abierta"), ("Los alumnos", "leen", "el libro", "es leído"),
       ("La profesora", "explicó", "la lección", "fue explicada"), ("Los pescadores", "pescaron", "un atún", "fue pescado"), ("El mecánico", "revisó", "el motor", "fue revisado"),
       ("Lucía", "ganó", "el concurso", "fue ganado"), ("Los bomberos", "rescataron", "al gato", "fue rescatado"), ("El público", "llenó", "el estadio", "fue llenado")]


def pasiva_q(R):
    s, v, cd, pv = R.choice(PAS)
    act = "%s %s %s." % (s, v, cd)
    cdp = cd[2:] if cd.startswith("a ") else cd
    cdp = cdp.replace("al ", "el ", 1) if cd.startswith("al ") else cdp
    cdp = cdp[0].upper() + cdp[1:]
    sl = s[0].lower() + s[1:] if s.split(" ")[0] in ("El", "La", "Los", "Las", "Mi", "Una", "Un") else s
    ok = "%s %s por %s." % (cdp, pv, sl)
    ser, part = pv.split(" ")
    flip = {"es": "son", "son": "es", "fue": "fueron", "fueron": "fue"}[ser]
    wr = ["%s %s %s por %s." % (cdp, flip, part, sl), "%s %s por %s." % (s, pv, cd), "%s %s %s por %s." % (cdp, ser, v, sl)]
    wr = [x.replace("por al ", "por el ").replace("por a ", "por ") for x in wr]
    return item_cs("¿Cuál es la voz pasiva de %s?" % gq(act.rstrip(".")), ok, wr, "En la pasiva, el complemento directo pasa a sujeto, el verbo es ser + participio y el sujeto pasa a complemento agente (por…): %s" % ok)


VOZ_T = [("Los alumnos pintaron el mural.", "voz activa"), ("El mural fue pintado por los alumnos.", "voz pasiva"), ("El cartero reparte las cartas.", "voz activa"),
         ("Las cartas son repartidas por el cartero.", "voz pasiva"), ("La alcaldesa inauguró la biblioteca.", "voz activa"), ("La biblioteca fue inaugurada por la alcaldesa.", "voz pasiva"),
         ("El Quijote fue escrito por Cervantes.", "voz pasiva"), ("Cervantes escribió el Quijote.", "voz activa"), ("El ladrón fue detenido por la policía.", "voz pasiva"),
         ("La policía detuvo al ladrón.", "voz activa"), ("Los exámenes son corregidos por el profesor.", "voz pasiva"), ("El profesor corrige los exámenes.", "voz activa"),
         ("El puente fue destruido por una tormenta.", "voz pasiva"), ("Una tormenta destruyó el puente.", "voz activa"), ("La tarta fue hecha por mi abuela.", "voz pasiva"),
         ("Mi abuela hizo la tarta.", "voz activa")]

# ------------------------------------------------------------ conjunciones
CONJ = {"las conjunciones copulativas (suman)": ["y", "e", "ni"], "las conjunciones disyuntivas (eligen)": ["o", "u"],
        "las conjunciones adversativas (oponen)": ["pero", "sino", "mas", "aunque"], "las conjunciones causales (dan la causa)": ["porque", "pues", "ya que", "puesto que"],
        "las conjunciones finales (dan la finalidad)": ["para que", "a fin de que"], "las conjunciones condicionales (ponen una condición)": ["si", "siempre que"]}


def ye_q(R):
    k = R.random()
    if k < 0.5:
        a, b = R.choice([("padres", "hijos"), ("Ana", "Isabel"), ("agua", "hielo"), ("perros", "hienas"), ("fuerte", "inteligente"), ("madre", "hija"),
                         ("cobre", "hierro"), ("geografía", "historia"), ("Luis", "Inés"), ("rápido", "ingenioso"), ("verano", "invierno"), ("aguja", "hilo"),
                         ("tijeras", "hilo"), ("Francia", "Italia"), ("leones", "hipopótamos"), ("sal", "hierbas"), ("pan", "higos"), ("Marta", "Irene"),
                         ("ciencias", "idiomas"), ("valiente", "honrado"), ("cerezas", "uvas"), ("tierra", "hielo"), ("Pedro", "Hugo"), ("canciones", "himnos")])
        ok = "e" if (b[0] in "iI" or b.startswith(("hi", "Hi"))) and not b.startswith(("hie", "hia", "hio", "hiu")) else "y"
        return it("Completa: %s ___ %s" % (a, b), ok, [x for x in ["y", "e", "o", "u"] if x != ok], "Delante de palabras que empiezan por i- o hi- cambiamos y por e." if ok == "e" else "Usamos y: la palabra siguiente no empieza por el sonido i.")
    a, b = R.choice([("siete", "ocho"), ("uno", "otro"), ("plata", "oro"), ("minutos", "horas"), ("mujer", "hombre"), ("ayer", "hoy"), ("diez", "once"),
                     ("este", "oeste"), ("bueno", "malo"), ("libros", "revistas")])
    bb = L.sin_tilde(b.lower())
    ok = "u" if bb[0] == "o" or bb.startswith("ho") else "o"
    return it("Completa: %s ___ %s" % (a, b), ok, [x for x in ["o", "u", "y", "e"] if x != ok], "Delante de palabras que empiezan por o- u ho- cambiamos o por u." if ok == "u" else "Usamos o: la palabra siguiente no empieza por o.")


PQT = {"pregunta": ["¿___ no vino {N} ayer?", "¿___ está tan contento {N}?", "¿___ has cerrado la ventana?", "¿___ lloras, {N}?", "¿___ no me llamaste?",
                    "¿___ se ha ido {N} tan pronto?", "¿___ te gusta tanto el fútbol?", "¿___ llegas tarde, {N}?"],
       "pregunta indirecta": ["No sé ___ está enfadado {N}.", "Dime ___ te ríes.", "{N} no entiende ___ se apagó la luz.", "Pregúntale a {N} ___ no vino.",
                              "Ya entiendo ___ te gusta tanto.", "¿Sabes ___ el cielo es azul?", "Nadie sabe ___ se fue {N}.", "Explícame ___ has tardado."],
       "causa": ["No vine ___ estaba enfermo.", "{N} sonríe ___ ha aprobado.", "Llegó tarde ___ perdió el autobús.", "Salimos pronto ___ había mucho tráfico.",
                 "Gana ___ entrena mucho.", "Me abrigo ___ hace frío.", "{N} está cansado ___ ha corrido mucho.", "No juego ___ me duele el pie."],
       "sustantivo": ["Nadie sabe el ___ de la decisión de {N}.", "Explícame el ___ de tu respuesta.", "No entiendo el ___ de tanta prisa.",
                      "{N} quiere saber el ___ de todo.", "Me contó el ___ de su enfado.", "Ese es el ___ de mi viaje."],
       "relativo": ["Este es el motivo ___ me marché.", "Esa es la razón ___ {N} no vino.", "Ese es el camino ___ pasamos ayer.", "Esta es la calle ___ vive {N}.",
                    "Esas son las causas ___ protestan.", "Fue el puente ___ cruzamos el río."]}
PQA = {"pregunta": "por qué", "pregunta indirecta": "por qué", "causa": "porque", "sustantivo": "porqué", "relativo": "por que"}
PQE = {"pregunta": "En las preguntas directas se escribe separado y con tilde: por qué.",
       "pregunta indirecta": "En las preguntas indirectas también se escribe separado y con tilde: por qué.",
       "causa": "Para dar la causa se escribe junto y sin tilde: porque.",
       "sustantivo": "Si va con «el» y significa «el motivo», es un sustantivo: el porqué.",
       "relativo": "Si equivale a «por el que», «por la que» o «por los que», se escribe separado y sin tilde: por que."}


def pq_q(R):
    k = R.choice(sorted(PQT))
    t = R.choice(PQT[k])
    q = t.replace("{N}", R.choice(G.NAMES))
    a = PQA[k]
    opts = ["por qué", "porque", "porqué", "por que"]
    if q.startswith("¿___"):
        a = a.capitalize()
        opts = [o.capitalize() for o in opts]
    wr = [x for x in opts if x != a]
    return item_cs("Completa: %s" % q, a, wr, PQE[k])


RECURSOS = [("Tus ojos son como luceros.", "comparación"), ("Su pelo es suave como la seda.", "comparación"), ("Corre como el viento.", "comparación"),
            ("Era tan valiente como un león.", "comparación"), ("Las perlas de tu boca brillan.", "metáfora"), ("La luna es un queso redondo.", "metáfora"),
            ("El río de la vida sigue su curso.", "metáfora"), ("Tus ojos son dos luceros.", "metáfora"), ("El viento canta entre los árboles.", "personificación"),
            ("Las flores sonríen al sol.", "personificación"), ("La luna nos mira desde el cielo.", "personificación"), ("El reloj se quejaba cada hora.", "personificación"),
            ("Te lo he dicho un millón de veces.", "hipérbole"), ("Me muero de hambre.", "hipérbole"), ("Lloró un río de lágrimas.", "hipérbole"),
            ("Tengo tanta sed que me bebería el mar.", "hipérbole"), ("Verde que te quiero verde, verde viento, verdes ramas.", "anáfora"),
            ("Por ti la luna, por ti el mar, por ti la vida.", "anáfora"), ("Ya llega la noche, ya llega el silencio.", "anáfora"),
            ("El tictac del reloj no me deja dormir.", "onomatopeya"), ("El perro hizo guau, guau.", "onomatopeya"), ("Se oía el clic de la cerradura.", "onomatopeya"),
            ("Con el ala aleve del leve abanico.", "aliteración"), ("El ruido con que rueda la ronca tempestad.", "aliteración")]
TEXTOS = [("Había una vez un leñador muy pobre que vivía en el bosque con sus hijos…", "texto narrativo"),
          ("Ayer, cuando salíamos del colegio, empezó a llover y corrimos hasta casa.", "texto narrativo"),
          ("La casa tenía un tejado rojo, paredes blancas y un jardín lleno de rosas.", "texto descriptivo"),
          ("Mi perro es pequeño, de pelo rizado y negro, con orejas muy largas.", "texto descriptivo"),
          ("Las abejas viven en colmenas. La reina pone los huevos y las obreras fabrican la miel.", "texto expositivo"),
          ("El agua hierve a cien grados. Al hervir, pasa del estado líquido al gaseoso.", "texto expositivo"),
          ("Creo que deberíamos reciclar más, porque así reducimos la basura y cuidamos el planeta.", "texto argumentativo"),
          ("Hay que prohibir los coches en el centro: el aire estaría más limpio y las calles serían más seguras.", "texto argumentativo"),
          ("Primero, bate los huevos. Después, añade el azúcar. Por último, mete la mezcla en el horno.", "texto instructivo"),
          ("Para montar la estantería, coloca las baldas y atorníllalas con la llave.", "texto instructivo"),
          ("—¿Vienes al cine? —preguntó Ana. —Claro, voy contigo —respondió Luis.", "texto dialogado"),
          ("—Buenos días, ¿qué desea? —Un kilo de manzanas, por favor.", "texto dialogado"),
          ("El dragón tenía escamas verdes, ojos amarillos y unas alas enormes.", "texto descriptivo"),
          ("Los volcanes se forman cuando el magma sale a la superficie por una grieta.", "texto expositivo"),
          ("Para hacer una cometa necesitas papel, cañas y cuerda. Primero, une las cañas en forma de cruz.", "texto instructivo"),
          ("En mi opinión, los deberes deberían ser más cortos, ya que necesitamos tiempo para jugar.", "texto argumentativo")]
LENG = [("el gallego", "Galicia"), ("el catalán", "Cataluña, la Comunidad Valenciana (valenciano) y las Islas Baleares"), ("el euskera", "el País Vasco y parte de Navarra"),
        ("el castellano", "todo el territorio español"), ("el aranés", "el Valle de Arán (Cataluña)"), ("el asturiano o bable", "Asturias")]
LENG_R = [("el andaluz", "seseo o ceceo en muchas zonas"), ("el canario", "usar «ustedes» en lugar de «vosotros»"), ("el extremeño", "aspirar la s final"),
          ("el murciano", "perder algunas consonantes finales")]
DIAL = {"las lenguas cooficiales de España": ["catalán", "gallego", "euskera", "valenciano"], "las variedades o dialectos del castellano": ["andaluz", "canario", "extremeño", "murciano"],
        "las lenguas de otros países": ["francés", "inglés", "alemán", "italiano"]}


def UNITS(grade):
    if grade == "5-primaria":
        return [
            I("G", "los-modos-verbales", "Los modos verbales", "Los modos verbales",
              "Distinguir los modos indicativo, subjuntivo e imperativo y usarlos correctamente.",
              "reconocer si un verbo está en indicativo, subjuntivo o imperativo y usar cada modo",
              "Indicativo, real; subjuntivo, deseo; imperativo, orden.", "canto (indicativo), ojalá cante (subjuntivo), ¡canta! (imperativo).",
              ["El indicativo presenta las acciones como reales: estudio, estudié, estudiaré.", "El subjuntivo expresa deseos, dudas o posibilidades: ojalá estudie, quiero que estudies.",
               "El imperativo da órdenes: ¡estudia!, ¡estudiad!"],
              [("Ojalá tú ___ (bailar).", ["Deseo: subjuntivo."], "bailes"), ("¿Modo de «comáis»?", ["Quiero que comáis: subjuntivo."], "subjuntivo")],
              [("Decir «quiero que vienes».", "Tras «quiero que» va subjuntivo: vengas."), ("Usar el infinitivo para mandar: «¡Callar!»", "Lo correcto es ¡callad!")],
              [("¿Qué expresa el subjuntivo?", "Deseo, duda, posibilidad o algo que todavía no es real."), ("¿El imperativo tiene todas las personas?", "No: sobre todo tú y vosotros (y usted, ustedes).")],
              lambda K: std5(K, [("¿Qué modo es?", [(K.F(modo_q), 20)]), ("El subjuntivo", [(K.F(subj_fill), 20)]), ("El imperativo", [(K.F(imper_fill), 20)])],
                             ["«Ojalá llueva» está en subjuntivo.", "«Estudiad» está en imperativo.", "«Comimos» está en indicativo.", "El imperativo da órdenes.",
                              "Tras «quiero que» se usa el subjuntivo.", "El indicativo presenta la acción como real.", "«Bailes» es una forma de subjuntivo."],
                             [("«Ojalá llueva» está en indicativo.", "Está en subjuntivo."), ("Se dice «quiero que vienes».", "Se dice «quiero que vengas»."),
                              ("El imperativo expresa duda.", "Da órdenes."), ("«Comimos» está en subjuntivo.", "Está en indicativo."),
                              ("Para mandar a vosotros se dice «¡callar!».", "Se dice «¡callad!»."), ("El subjuntivo presenta hechos reales.", "Expresa deseo, duda o posibilidad.")],
                             "los modos verbales")),
            I("G", "los-verbos-irregulares", "Los verbos irregulares", "Verbos irregulares",
              "Conjugar los verbos irregulares más frecuentes y reconocer su infinitivo.",
              "conjugar ser, estar, ir, tener, hacer, decir, poder, venir… y reconocer su infinitivo",
              "Los irregulares cambian la raíz.", "tener → tengo, tuve, tendré. Hacer → hago, hice, haré.",
              ["Un verbo es irregular si cambia su raíz o sus terminaciones: tener → tengo, tuve.", "Los más usados son irregulares: ser, estar, ir, tener, hacer, decir, poder, querer, venir, poner, saber.",
               "Para saber el infinitivo de una forma, piensa en «¿qué verbo es?»: tuvo → tener."],
              [("Yo ___ (hacer, pasado)", ["hacer → hice"], "hice"), ("Infinitivo de «pusimos»", ["pusimos → poner"], "poner")],
              [("Decir «andé».", "Se dice anduve."), ("Decir «hací».", "Se dice hice."), ("Decir «cabo» por «quepo».", "Caber: yo quepo.")],
              [("¿Por qué «fui» es especial?", "Es el pasado de ser y de ir: lo decide el contexto."), ("¿Cómo aprendo los irregulares?", "Con práctica: conjúgalos en voz alta y fíjate en la primera persona.")],
              lambda K: std5(K, [("Conjuga", [(K.F(G.conj_q, IRRV, IRR_T), 20)]), ("¿De qué verbo es?", [(K.F(inf_irr), 20)]),
                                 ("Formas correctas", [(K.F(irr_err), 12), (K.F(G.conj_q, IRRV, ["presente"]), 8)])],
                             ["«Tuve» es del verbo tener.", "El pasado de «andar» es anduve.", "«Hice» es del verbo hacer.", "«Fui» puede ser de ser o de ir.",
                              "«Pusimos» es del verbo poner.", "«Quepo» es del verbo caber.", "Los verbos irregulares cambian su raíz."],
                             [("El pasado de «andar» es andé.", "Es anduve."), ("«Tuve» es del verbo traer.", "Es de tener."), ("Se dice «hací».", "Se dice hice."),
                              ("«Dije» es del verbo dar.", "Es de decir."), ("Los verbos irregulares nunca cambian.", "Cambian su raíz o sus terminaciones."),
                              ("El futuro de «tener» es teneré.", "Es tendré.")],
                             "los verbos irregulares")),
            I("O", "diptongo-e-hiato", "Diptongo, hiato y triptongo", "Diptongo e hiato",
              "Reconocer diptongos, triptongos e hiatos y aplicar la tilde en los hiatos con í, ú.",
              "saber si dos vocales juntas forman diptongo o hiato y escribir bien la tilde del hiato",
              "Diptongo: misma sílaba. Hiato: sílabas distintas.", "ai-re (diptongo), pa-ís (hiato), buey (triptongo).",
              ["Un diptongo son dos vocales en la misma sílaba: ai-re, cie-lo.", "Un hiato son dos vocales juntas en sílabas distintas: po-e-ta, rí-o.",
               "Un triptongo son tres vocales en la misma sílaba: buey, U-ru-guay. La í y la ú tónicas junto a a, e, o forman hiato y llevan tilde: país, baúl."],
              [("«Cielo»", ["cie – lo"], "diptongo"), ("«Maíz»", ["ma – íz: la í rompe el diptongo."], "hiato con tilde")],
              [("Escribir «pais».", "Es hiato con í: país."), ("Separar «cie-lo» como «ci-e-lo».", "ie es diptongo: cie – lo.")],
              [("¿Dos vocales fuertes forman diptongo?", "No: a, e, o juntas forman hiato (po-e-ta)."), ("¿Por qué «río» lleva tilde?", "Para marcar el hiato: rí – o.")],
              lambda K: std5(K, [("¿Diptongo o hiato?", [(K.F(dh_q), 20)]), ("Busca la palabra", [(K.F(dh_find), 20)]),
                                 ("La tilde en el hiato", [(K.F(hiato_tilde), 10), (K.F(dh_q), 10)])],
                             ["En «aire» hay un diptongo.", "En «poeta» hay un hiato.", "«Buey» tiene un triptongo.", "«País» lleva tilde para marcar el hiato.",
                              "El diptongo va en una sola sílaba.", "Dos vocales abiertas juntas forman hiato.", "«Cielo» se separa cie – lo."],
                             [("En «poeta» hay un diptongo.", "Es hiato: po – e – ta."), ("«País» se escribe sin tilde.", "Lleva tilde: país."),
                              ("El hiato va en una sola sílaba.", "Va en sílabas distintas."), ("En «aire» hay un hiato.", "Es diptongo: ai – re."),
                              ("Un triptongo tiene dos vocales.", "Tiene tres."), ("«Cielo» se separa ci – e – lo.", "Se separa cie – lo.")],
                             "el diptongo y el hiato")),
            I("O", "la-tilde-diacritica", "La tilde diacrítica", "Tilde diacrítica",
              "Usar la tilde diacrítica en monosílabos: él/el, tú/tu, mí/mi, sí/si, té/te, sé/se, más/mas, dé/de.",
              "decidir cuándo llevan tilde él, tú, mí, sí, té, sé, más y dé",
              "Se escribe igual, pero significa distinto.", "él (pronombre) / el (artículo); tú / tu; té (bebida) / te.",
              ["Los monosílabos no llevan tilde, salvo algunos que se escriben igual que otros: él / el.", "Él, tú, mí son pronombres; el, tu, mi acompañan al nombre.",
               "Sí (afirmación), té (bebida), sé (saber), más (cantidad), dé (dar) llevan tilde; si, te, se, mas, de, no."],
              [("Este regalo es para ___ (mi/mí).", ["Pronombre: para mí."], "mí"), ("¿Quieres un ___ (te/té)?", ["La bebida."], "té")],
              [("Escribir «tu» en «¿Vienes tú?».", "Es pronombre: tú."), ("Poner tilde en «ti».", "Ti nunca lleva tilde.")],
              [("¿«Ti» lleva tilde?", "No, nunca."), ("¿Y «fue», «dio», «vio»?", "No: son monosílabos y no llevan tilde.")],
              lambda K: std5(K, [("¿Dónde va la tilde?", [(K.F(diac_q), 20)]), ("Más oraciones", [(K.F(diac_q), 20)]), ("Repaso", [(K.F(diac_q), 20)])],
                             ["«Él» lleva tilde cuando es pronombre.", "«Té» lleva tilde cuando es la bebida.", "«Ti» nunca lleva tilde.", "«Sé» lleva tilde cuando es del verbo saber.",
                              "«Mi» no lleva tilde cuando acompaña al nombre.", "«Más» lleva tilde cuando indica cantidad.", "«Tú» lleva tilde cuando es pronombre."],
                             [("«Ti» lleva tilde.", "Nunca la lleva."), ("En «mi casa», mi lleva tilde.", "Acompaña al nombre: sin tilde."),
                              ("«Te» lleva tilde en «te quiero».", "Es pronombre: sin tilde."), ("«El» lleva tilde en «el perro».", "Es artículo: sin tilde."),
                              ("«Si» lleva tilde en «si llueve».", "Es condición: sin tilde."), ("«Fue» lleva tilde.", "Es monosílabo: sin tilde.")],
                             "la tilde diacrítica")),
            I("O", "la-ll-y-la-y", "La ll y la y", "La ll y la y",
              "Aplicar las reglas de ll e y: -illo, -illa, -alle, -ello; y al final de palabra; formas verbales con y.",
              "elegir entre ll e y aplicando las reglas",
              "-illo e -illa con ll; al final, y.", "cuchillo, bombilla, calle; rey, hoy, muy; cayó, leyó.",
              ["Se escriben con ll las palabras acabadas en -illo, -illa (pasillo) y en -alle, -elle, -ello, -ella (calle, sello).",
               "Se escribe y al final de palabra si suena i sin acento: rey, hoy, muy.", "Llevan y las formas de verbos sin ll ni y en el infinitivo: caer → cayó, leer → leyó."],
              [("cuchi_o", ["-illo"], "ll"), ("re_ (monarca)", ["Al final suena i: y."], "y")],
              [("Escribir «cayó» con ll.", "Viene de caer: cayó."), ("Escribir «rei».", "Al final: rey.")],
              [("¿«Calló» y «cayó» son iguales?", "No: calló es de callar; cayó, de caer."), ("¿Por qué «hoy» lleva y?", "Porque suena i al final y no lleva acento.")],
              lambda K: std5(K, [("Palabras con ll", [(G.spell_pair(K.R, LL_W, "y", lly_why), 20)]), ("Palabras con y", [(G.spell_pair(K.R, Y_W, "y", lly_why), 20)]),
                                 ("Ll e y mezcladas", [(G.spell_bad(K.R, LL_W + Y_W, "y", lly_why), 20)])],
                             ["«Cuchillo» se escribe con ll.", "«Rey» termina en y.", "«Cayó» se escribe con y.", "«Calle» se escribe con ll.",
                              "Las palabras acabadas en -illa llevan ll.", "«Hoy» termina en y.", "«Leyó» viene de leer y lleva y."],
                             [("«Cuchillo» se escribe con y.", "-illo lleva ll."), ("«Rey» se escribe «rei».", "Al final: rey."), ("«Cayó» se escribe con ll.", "Viene de caer: cayó."),
                              ("Las palabras acabadas en -illa llevan y.", "Llevan ll."), ("«Calle» se escribe «caye».", "Se escribe calle."), ("«Hoy» se escribe «hoi».", "Se escribe hoy.")],
                             "la ll y la y")),
            I("O", "los-signos-de-puntuacion", "Los signos de puntuación", "La puntuación",
              "Usar la coma, los dos puntos, los signos de interrogación y exclamación y otros signos.",
              "puntuar bien enumeraciones, vocativos, preguntas y exclamaciones y saber para qué sirve cada signo",
              "La coma separa; los dos puntos anuncian.", "Compré pan, leche y huevos. Lucía, ven. Tengo tres cosas: …",
              ["La coma separa los elementos de una enumeración (sin coma antes de y) y el vocativo: Ana, ven.", "Los dos puntos anuncian una enumeración o van tras el saludo de una carta.",
               "Las preguntas y exclamaciones se abren y se cierran: ¿…? ¡…!"],
              [("Pon la coma: «Pedro ven aquí»", ["Pedro es vocativo."], "Pedro, ven aquí.")],
              [("Poner coma antes de y en una enumeración.", "Pan, leche y huevos."), ("Olvidar el signo de apertura en las preguntas.", "En español se abre y se cierra.")],
              [("¿Para qué sirven los puntos suspensivos?", "Para dejar algo sin terminar o crear intriga."), ("¿Qué es el vocativo?", "El nombre de la persona a quien hablamos.")],
              lambda K: std5(K, [("¿Cuál está bien puntuada?", [(K.F(punt_q), 20)]), ("¿Para qué sirve?", SIGNOS, "¿Qué signo usamos para {k}?", "¿Cuál es un uso de {v}?", dict(fe="{v}: para {k}")),
                                 ("Más oraciones", [(K.F(punt_q), 20)])],
                             ["En una enumeración no se pone coma antes de y.", "El vocativo se separa con coma.", "Los dos puntos anuncian una enumeración.",
                              "Las preguntas llevan signo de apertura y de cierre.", "La raya marca lo que dicen los personajes.", "El punto y aparte termina un párrafo.", "Las comillas citan palabras exactas."],
                             [("En una enumeración se pone coma antes de y.", "No se pone."), ("Las preguntas solo llevan signo al final.", "Llevan apertura y cierre."),
                              ("Los dos puntos terminan un texto.", "Anuncian, por ejemplo, una enumeración."), ("El vocativo no se separa con coma.", "Se separa con coma."),
                              ("La raya sirve para preguntar.", "Marca lo que dicen los personajes."), ("El punto final termina un párrafo.", "Termina el texto.")],
                             "los signos de puntuación")),
            I("V", "palabras-homofonas", "Palabras homófonas", "Homófonas",
              "Distinguir palabras que suenan igual y se escriben distinto: hola/ola, hecho/echo, tubo/tuvo…",
              "elegir la palabra homófona correcta según el significado",
              "Suenan igual, significan distinto.", "hola (saludo) / ola (del mar); tuvo (tener) / tubo (pieza hueca).",
              ["Las palabras homófonas suenan igual pero se escriben de forma distinta y significan cosas distintas.",
               "Para elegir, piensa en el significado: «hecho» viene de hacer; «echo», de echar."],
              [("Ya he ___ los deberes (hecho/echo)", ["De hacer."], "hecho"), ("Mi hermana ___ fiebre (tubo/tuvo)", ["De tener."], "tuvo")],
              [("Escribir «a echo» por «ha hecho».", "Ha hecho: verbo haber + hacer."), ("Confundir «haya» y «halla».", "Haya: haber. Halla: hallar.")],
              [("¿Qué diferencia hay con las homógrafas?", "Las homógrafas se escriben igual (vino de venir y vino de beber)."), ("¿Cómo no equivocarme?", "Pregúntate de qué verbo o palabra viene.")],
              lambda K: std5(K, [("¿Qué significa?", HOMO, "¿Qué significa «{k}»?", "¿Qué palabra significa «{v}»?", dict(fe="«{k}»: {v}")),
                                 ("Completa la oración", [(K.F(homo_fill), 20)]), ("Más oraciones", [(K.F(homo_fill), 20)])],
                             ["«Hola» es un saludo.", "«Tuvo» es del verbo tener.", "«Echo» es del verbo echar.", "«Vaca» es un animal y «baca», un soporte del coche.",
                              "Las palabras homófonas suenan igual.", "«Hierva» es del verbo hervir.", "«Cayó» es del verbo caer."],
                             [("«Ola» es un saludo.", "Es una onda del mar."), ("«Tubo» es del verbo tener.", "Es «tuvo»."), ("Las homófonas se escriben igual.", "Se escriben distinto."),
                              ("«Hecho» es del verbo echar.", "Es de hacer."), ("«Calló» es del verbo caer.", "Es de callar."), ("«Valla» es del verbo ir.", "Es «vaya».")],
                             "las palabras homófonas")),
            I("C", "el-poema-verso-estrofa-y-rima", "El poema: verso, estrofa y rima", "Verso, estrofa y rima",
              "Reconocer versos, estrofas y la rima consonante y asonante.",
              "contar versos y estrofas y distinguir la rima consonante de la asonante",
              "Verso: cada línea. Estrofa: grupo de versos.", "Rima consonante: repite vocales y consonantes. Asonante: solo vocales.",
              ["Cada línea de un poema es un verso; un grupo de versos es una estrofa.", "La rima se mira desde la última vocal acentuada.",
               "Consonante: se repite todo (canción / corazón). Asonante: solo las vocales (casa / alba)."],
              [("¿Cómo riman «flor» y «amor»?", ["-or / -or: todo igual."], "consonante"), ("¿Y «luna» y «cuna»?", ["-una / -una"], "consonante")],
              [("Mirar la rima desde el principio de la palabra.", "Se mira desde la última vocal acentuada."), ("Confundir verso y estrofa.", "Verso: línea. Estrofa: grupo.")],
              [("¿Todos los poemas riman?", "No: hay poemas en verso libre, sin rima."), ("¿Qué es una estrofa?", "Un grupo de versos separado de los demás por un espacio.")],
              lambda K: std5(K, [("¿Cómo riman?", [(K.F(rima_q), 20)]), ("Busca la rima", [(K.F(rima_find), 20)]), ("Versos y estrofas", [(K.F(poema_q), 10), (K.F(rima_q), 10)])],
                             ["Cada línea de un poema es un verso.", "Una estrofa es un grupo de versos.", "«Flor» y «amor» riman en consonante.", "«Casa» y «alba» riman en asonante.",
                              "La rima asonante solo repite vocales.", "La rima se mira desde la última vocal acentuada.", "Hay poemas sin rima."],
                             [("Una estrofa es una sola línea.", "Es un grupo de versos."), ("«Casa» y «alba» riman en consonante.", "Riman en asonante."),
                              ("La rima consonante solo repite vocales.", "Repite vocales y consonantes."), ("Todos los poemas riman.", "Hay verso libre."),
                              ("La rima se mira desde la primera letra.", "Desde la última vocal acentuada."), ("Cada estrofa es un verso.", "Cada línea es un verso.")],
                             "el poema")),
            I("C", "los-generos-literarios", "Los géneros literarios", "Géneros literarios",
              "Distinguir los géneros narrativo, lírico y dramático y sus subgéneros principales.",
              "reconocer si un texto es narrativo, lírico o dramático y clasificar cuentos, poemas y obras de teatro",
              "Narrativo cuenta, lírico siente, dramático representa.", "Cuento y novela: narrativo. Poema: lírico. Comedia y tragedia: dramático.",
              ["El género narrativo cuenta una historia con narrador: cuento, novela, fábula, leyenda.", "El lírico expresa sentimientos, normalmente en verso: poema, canción.",
               "El dramático se escribe para ser representado: comedia, tragedia. Tiene diálogos y acotaciones."],
              [("La fábula", ["Cuenta una historia con moraleja."], "género narrativo"), ("Tiene actos y escenas", ["Se representa."], "género dramático")],
              [("Pensar que todo lo escrito en verso es lírico.", "Hay teatro y narraciones en verso."), ("Confundir acotaciones y diálogos.", "Las acotaciones explican cómo actuar.")],
              [("¿Qué son las acotaciones?", "Las indicaciones del autor sobre cómo se mueven o hablan los personajes."), ("¿Qué es una fábula?", "Un relato breve, con animales, que deja una enseñanza (moraleja).")],
              lambda K: std5(K, [("¿Qué género es?", GEN_L, "¿A qué género pertenece {k}?", None, dict(extra=("género periodístico",))),
                                 ("Rasgos de cada género", GEN_R, "¿De qué género es este rasgo? {k}", "¿Qué rasgo es propio del {v}?", dict(extra=("género periodístico",))),
                                 ("Más obras", GEN_L, "Clasifica: {k}", "¿Qué obra es del {v}?", dict(extra=("género periodístico",)))],
                             ["La novela es del género narrativo.", "La comedia es del género dramático.", "El poema es del género lírico.", "Las acotaciones son propias del teatro.",
                              "La fábula tiene una moraleja.", "El género lírico expresa sentimientos.", "El teatro se divide en actos y escenas."],
                             [("La novela es del género lírico.", "Es narrativo."), ("La tragedia es del género narrativo.", "Es dramático."),
                              ("El teatro no tiene diálogos.", "Está hecho de diálogos."), ("Todo lo escrito en verso es lírico.", "También hay teatro en verso."),
                              ("La fábula es del género dramático.", "Es narrativa."), ("El género lírico cuenta historias con narrador.", "Expresa sentimientos.")],
                             "los géneros literarios")),
        ]
    return [
        I("G", "los-complementos-del-verbo", "Los complementos del verbo", "Complementos del verbo",
          "Reconocer el complemento directo, el indirecto y los circunstanciales.",
          "decir si un complemento es directo, indirecto o circunstancial y sustituirlo por un pronombre",
          "CD: lo, la. CI: le, les. CC: dónde, cuándo, cómo.", "Compré el pan → Lo compré. Di un beso a mi abuela → Le di un beso.",
          ["El complemento directo (CD) recibe la acción y se sustituye por lo, la, los, las: Compré el pan → Lo compré.",
           "El indirecto (CI) dice a quién o para quién y se sustituye por le, les: Escribo a Ana → Le escribo.",
           "Los circunstanciales (CC) dicen dónde, cuándo, cómo, con quién, con qué o por qué."],
          [("Compré <u>la leche</u>.", ["La compré."], "complemento directo"), ("Jugamos <u>en el parque</u>.", ["¿Dónde?"], "CC de lugar")],
          [("Decir «la di un beso a mi abuela».", "Es CI: le di un beso."), ("Pensar que todo lo que va con «a» es CI.", "Saludo a mi vecina: es CD (la saludo).")],
          [("¿Cómo distingo CD y CI?", "Sustituye: si cabe lo, la, los, las es CD; si cabe le, les, CI."), ("¿Cuántos circunstanciales hay?", "Muchos: lugar, tiempo, modo, compañía, instrumento, causa…")],
          lambda K: std5(K, [("¿Qué complemento es?", COMPL, "¿Qué es lo subrayado en esta oración? {k}", "¿En qué oración lo subrayado es un {v}?"),
                             ("Sustituye por un pronombre", SUSTIT, "¿Qué pronombre sustituye a lo subrayado? {k}", None, dict(extra=("se", "me"))),
                             ("Más complementos", COMPL, "Identifica el complemento subrayado: {k}", "¿Qué oración tiene subrayado un {v}?")],
                         ["El complemento directo se sustituye por lo, la, los, las.", "El indirecto se sustituye por le, les.", "«En el parque» es un CC de lugar.",
                          "«Mañana» es un CC de tiempo.", "«Con un cuchillo» es un CC de instrumento.", "En «Compré el pan», el pan es CD.", "«A mi abuela» en «Di un beso a mi abuela» es CI."],
                         [("El CD se sustituye por le.", "Se sustituye por lo, la, los, las."), ("«Mañana» es un CC de lugar.", "Es de tiempo."),
                          ("Se dice «la di un beso a mi abuela».", "Se dice «le di»."), ("Todo lo que va con «a» es CI.", "«Saludo a mi vecina» es CD."),
                          ("«Con alegría» es CC de compañía.", "Es de modo."), ("El CI dice dónde ocurre algo.", "Dice a quién o para quién.")],
                         "los complementos del verbo")),
        I("G", "oraciones-copulativas-y-predicativas", "Oraciones copulativas y predicativas", "Copulativas y predicativas",
          "Distinguir el predicado nominal (ser, estar, parecer + atributo) del predicado verbal.",
          "saber si una oración es copulativa o predicativa y encontrar el atributo",
          "Ser, estar, parecer + atributo.", "Mi hermana es médica (copulativa). Mi hermana estudia medicina (predicativa).",
          ["Las oraciones copulativas tienen los verbos ser, estar o parecer y un atributo que dice cómo es el sujeto.",
           "El atributo concuerda con el sujeto y se sustituye por lo: Es médica → Lo es.", "Las predicativas tienen cualquier otro verbo, que expresa una acción."],
          [("La sopa está caliente.", ["Estar + atributo."], "copulativa"), ("Atributo de «Luis es muy alto»", ["¿Cómo es Luis?"], "muy alto")],
          [("Pensar que «estar» siempre es copulativo.", "«Está en casa» indica lugar: predicativa."), ("Llamar atributo al CD.", "El atributo va con ser, estar o parecer.")],
          [("¿Qué es el atributo?", "Lo que se dice del sujeto con ser, estar o parecer."), ("¿Por qué se llama copulativo?", "Porque el verbo une (copula) el sujeto con el atributo.")],
          lambda K: std5(K, [("¿Copulativa o predicativa?", COPU, "¿Qué tipo de oración es? {k}", "¿Qué oración es {v}?", dict(extra=("impersonal", "pasiva"))),
                             ("Busca el atributo", [(K.F(atrib_q), 20)]),
                             ("Más oraciones", COPU, "Clasifica la oración: {k}", "Señala la oración {v}.", dict(extra=("impersonal", "pasiva")))],
                         ["«La sopa está caliente» es copulativa.", "El atributo se sustituye por lo.", "«Luis juega al fútbol» es predicativa.", "Ser, estar y parecer son verbos copulativos.",
                          "El atributo concuerda con el sujeto.", "En «Mi padre es cocinero», el atributo es cocinero.", "Las predicativas expresan acciones."],
                         [("«La sopa está caliente» es predicativa.", "Es copulativa."), ("El atributo se sustituye por le.", "Se sustituye por lo."),
                          ("«Correr» es un verbo copulativo.", "Los copulativos son ser, estar y parecer."), ("En «Mi padre es cocinero», el atributo es mi padre.", "Es cocinero."),
                          ("Las copulativas expresan acciones.", "Dicen cómo es el sujeto."), ("«Luis juega al fútbol» tiene atributo.", "Es predicativa.")],
                         "las oraciones copulativas y predicativas")),
        I("G", "voz-activa-y-pasiva", "Voz activa y voz pasiva", "Voz activa y pasiva",
          "Transformar oraciones activas en pasivas y reconocer el complemento agente.",
          "pasar una oración de activa a pasiva y reconocer en qué voz está",
          "Pasiva: ser + participio + por.", "El cartero reparte las cartas → Las cartas son repartidas por el cartero.",
          ["En la voz activa el sujeto hace la acción: Los alumnos pintaron el mural.", "En la pasiva el sujeto recibe la acción: El mural fue pintado por los alumnos.",
           "Para pasarla a pasiva: el CD pasa a sujeto, el verbo es ser + participio y quien hace la acción va con «por» (complemento agente)."],
          [("Pasa a pasiva: «Mi abuela hizo la tarta»", ["tarta → sujeto, fue hecha, por mi abuela"], "La tarta fue hecha por mi abuela.")],
          [("Olvidar la concordancia: «Las cartas es repartida».", "Las cartas son repartidas."), ("Cambiar el tiempo del verbo.", "pintaron → fue pintado (también pasado).")],
          [("¿Qué es el complemento agente?", "Quien hace la acción en la pasiva, con «por»."), ("¿Toda oración se puede pasar a pasiva?", "Solo las que tienen complemento directo.")],
          lambda K: std5(K, [("Pasa a pasiva", [(K.F(pasiva_q), 20)]), ("¿Activa o pasiva?", VOZ_T, "¿En qué voz está esta oración? {k}", "¿Qué oración está en {v}?", dict(extra=("voz impersonal", "voz media"))),
                             ("Más transformaciones", [(K.F(pasiva_q), 12), (K.P(VOZ_T, "Indica la voz de esta oración: {k}", None, match=False, extra=("voz impersonal", "voz media")), 8)])],
                         ["La pasiva se forma con ser + participio.", "El complemento agente va con «por».", "«El mural fue pintado por los alumnos» está en pasiva.",
                          "En la pasiva, el CD de la activa pasa a sujeto.", "«Los alumnos pintaron el mural» está en activa.", "El participio concuerda con el sujeto en la pasiva.", "Solo las oraciones con CD se pueden pasar a pasiva."],
                         [("La pasiva se forma con haber + participio.", "Se forma con ser + participio."), ("El complemento agente va con «para».", "Va con «por»."),
                          ("Se dice «las cartas es repartida».", "Se dice «las cartas son repartidas»."), ("«Cervantes escribió el Quijote» está en pasiva.", "Está en activa."),
                          ("En la pasiva el sujeto hace la acción.", "La recibe."), ("Todas las oraciones se pueden pasar a pasiva.", "Solo las que tienen CD.")],
                         "la voz activa y pasiva")),
        I("G", "las-conjunciones", "Las conjunciones", "Las conjunciones",
          "Reconocer y clasificar las conjunciones y usar e/u en lugar de y/o.",
          "clasificar conjunciones y elegir entre y/e y entre o/u",
          "Las conjunciones unen palabras y oraciones.", "y, e, ni (suman); o, u (eligen); pero, sino (oponen); porque (causa).",
          ["Las conjunciones unen palabras u oraciones y no cambian de forma.", "Copulativas: y, e, ni. Disyuntivas: o, u. Adversativas: pero, sino, aunque. Causales: porque, pues, ya que.",
           "La y cambia a e delante de i-, hi- (padres e hijos); la o cambia a u delante de o-, ho- (siete u ocho)."],
          [("agua ___ hielo", ["hielo empieza por hie- (sonido y)."], "y"), ("minutos ___ horas", ["horas empieza por ho-."], "u")],
          [("Decir «padres y hijos».", "Es padres e hijos."), ("Escribir «agua e hielo».", "Hie- suena «ye»: agua y hielo.")],
          [("¿Por qué «agua y hielo» y no «e»?", "Porque hie- no suena i, suena ye."), ("¿Qué expresan las adversativas?", "Una oposición: quiero ir, pero llueve.")],
          lambda K: std5(K, [("Clasifica", CONJ, "¿Cuál de estas está entre {g}?", "¿Cuál de estas NO está entre {g}?"), ("Y o e, o o u", [(K.F(ye_q), 20)]),
                             ("Más conjunciones", CONJ, "Elige una de {g}:", "Elige la que NO es de {g}:")],
                         ["«Pero» es una conjunción adversativa.", "«Porque» es una conjunción causal.", "Se dice «padres e hijos».", "Se dice «siete u ocho».",
                          "Las conjunciones unen palabras u oraciones.", "«O» es una conjunción disyuntiva.", "«Ni» es una conjunción copulativa."],
                         [("«Pero» es una conjunción copulativa.", "Es adversativa."), ("Se dice «padres y hijos».", "Se dice «padres e hijos»."), ("Se dice «siete o ocho».", "Se dice «siete u ocho»."),
                          ("Las conjunciones cambian de género.", "No cambian de forma."), ("Se dice «agua e hielo».", "Se dice «agua y hielo»."), ("«Porque» es disyuntiva.", "Es causal.")],
                         "las conjunciones")),
        I("O", "porque-por-que-porque-y-por-que", "Porque, por qué, porqué y por que", "Porque y por qué",
          "Distinguir porque (causa), por qué (pregunta), porqué (el motivo) y por que (por el que).",
          "elegir entre porque, por qué, porqué y por que según la oración",
          "Pregunta: por qué. Respuesta: porque.", "El porqué = el motivo. Por que = por el que.",
          ["Por qué (separado y con tilde) pregunta: ¿Por qué lloras? No sé por qué llora.", "Porque (junto y sin tilde) da la causa: Lloro porque me duele.",
           "Porqué (junto y con tilde) es un sustantivo, va con «el»: el porqué. Por que (separado y sin tilde) equivale a «por el que»."],
          [("¿___ no viniste?", ["Pregunta."], "Por qué"), ("No vine ___ estaba enfermo.", ["Causa."], "porque")],
          [("Escribir «¿Porque lloras?».", "Es pregunta: ¿Por qué lloras?"), ("Escribir «el por qué».", "Es sustantivo: el porqué.")],
          [("¿Las preguntas indirectas llevan tilde?", "Sí: No sé por qué llora."), ("¿Cuándo uso «por que»?", "Cuando puedes decir «por el que» o «por la que».")],
          lambda K: std5(K, [("Completa", [(K.F(pq_q), 20)]), ("Más oraciones", [(K.F(pq_q), 20)]), ("Repaso", [(K.F(pq_q), 17)])],
                         ["«Por qué» se usa en las preguntas.", "«Porque» da la causa.", "«El porqué» significa el motivo.", "Las preguntas indirectas también llevan «por qué».",
                          "«Por que» equivale a «por el que».", "«Porqué» lleva tilde.", "«Porque» se escribe junto y sin tilde."],
                         [("«Porque» se usa en las preguntas.", "Se usa «por qué»."), ("«El por qué» significa el motivo.", "Se escribe «el porqué»."),
                          ("Las preguntas indirectas llevan «porque».", "Llevan «por qué»."), ("«Porque» lleva tilde.", "No la lleva."),
                          ("«Por qué» da la causa.", "La causa se da con «porque»."), ("«Porqué» nunca lleva tilde.", "Siempre la lleva.")],
                         "porque y por qué", mix=[(K.F(pq_q), 20)])),
        I("C", "los-recursos-literarios", "Los recursos literarios", "Recursos literarios",
          "Reconocer comparación, metáfora, personificación, hipérbole, anáfora, onomatopeya y aliteración.",
          "identificar los recursos literarios más comunes en versos y frases",
          "Comparación con «como»; metáfora sin «como».", "Personificación: el viento canta. Hipérbole: me muero de hambre.",
          ["La comparación relaciona dos cosas con «como»: ojos como luceros. La metáfora las identifica sin «como»: tus ojos son luceros.",
           "La personificación da cualidades humanas a cosas o animales: el viento canta. La hipérbole exagera: te lo he dicho mil veces.",
           "La anáfora repite palabras al principio de versos; la onomatopeya imita sonidos (tictac); la aliteración repite sonidos."],
          [("«Las flores sonríen al sol»", ["Las flores no sonríen: humanas."], "personificación"), ("«Corre como el viento»", ["Usa «como»."], "comparación")],
          [("Confundir comparación y metáfora.", "Si hay «como», es comparación."), ("Pensar que toda exageración es mentira.", "La hipérbole exagera para expresar más.")],
          [("¿Para qué sirven los recursos literarios?", "Para embellecer el lenguaje y expresar más."), ("¿Qué es una onomatopeya?", "Una palabra que imita un sonido: guau, tictac.")],
          lambda K: std5(K, [("¿Qué recurso es?", RECURSOS, "¿Qué recurso literario hay en esta frase? {k}", "¿En qué frase hay una {v}?"),
                             ("Más frases", RECURSOS, "Identifica el recurso: {k}", "Busca un ejemplo de {v}."),
                             ("Repaso", RECURSOS, "¿Qué figura literaria aparece? {k}", "¿Qué frase contiene una {v}?")],
                         ["«Corre como el viento» es una comparación.", "«Las flores sonríen» es una personificación.", "«Me muero de hambre» es una hipérbole.",
                          "La metáfora no usa «como».", "«Tictac» es una onomatopeya.", "La anáfora repite palabras al principio de los versos.", "«Tus ojos son dos luceros» es una metáfora."],
                         [("«Corre como el viento» es una metáfora.", "Es una comparación."), ("«Me muero de hambre» es una personificación.", "Es una hipérbole."),
                          ("La comparación no usa «como».", "Sí lo usa."), ("«Guau» es una anáfora.", "Es una onomatopeya."),
                          ("«El viento canta» es una hipérbole.", "Es una personificación."), ("La metáfora siempre lleva «como».", "No lo lleva.")],
                         "los recursos literarios")),
        I("E", "los-tipos-de-textos", "Los tipos de textos", "Tipos de textos",
          "Reconocer textos narrativos, descriptivos, expositivos, argumentativos, instructivos y dialogados.",
          "saber de qué tipo es un texto según su intención",
          "Cada texto tiene una intención.", "Narrar, describir, explicar, opinar, dar instrucciones o dialogar.",
          ["Narrativo: cuenta hechos. Descriptivo: dice cómo es algo. Expositivo: explica un tema con datos.",
           "Argumentativo: defiende una opinión con razones. Instructivo: da pasos para hacer algo. Dialogado: reproduce una conversación."],
          [("«Primero bate los huevos…»", ["Da pasos."], "texto instructivo"), ("«Creo que deberíamos reciclar…»", ["Opinión con razones."], "texto argumentativo")],
          [("Confundir expositivo y argumentativo.", "El expositivo informa; el argumentativo opina."), ("Pensar que un cuento es descriptivo.", "Cuenta hechos: narrativo.")],
          [("¿Qué es un texto expositivo?", "El que explica un tema de forma objetiva, como un libro de texto."), ("¿Un texto puede mezclar tipos?", "Sí: un cuento puede tener descripciones y diálogos.")],
          lambda K: std5(K, [("¿Qué tipo de texto es?", TEXTOS, "¿Qué tipo de texto es este? {k}", "¿Qué fragmento es un {v}?"),
                             ("Más textos", TEXTOS, "Clasifica el texto: {k}", "Señala el {v}."),
                             ("Repaso", TEXTOS, "Identifica el tipo de texto: {k}", "¿Cuál es un {v}?")],
                         ["Una receta es un texto instructivo.", "Un cuento es un texto narrativo.", "El texto argumentativo defiende una opinión.", "El texto expositivo explica un tema.",
                          "El texto descriptivo dice cómo es algo.", "Una conversación escrita con rayas es un texto dialogado.", "Un artículo de opinión es argumentativo."],
                         [("Una receta es un texto narrativo.", "Es instructivo."), ("El texto expositivo da opiniones.", "Explica un tema de forma objetiva."),
                          ("Un cuento es un texto instructivo.", "Es narrativo."), ("El texto descriptivo da instrucciones.", "Dice cómo es algo."),
                          ("Un texto no puede mezclar tipos.", "Puede mezclarlos."), ("El texto argumentativo cuenta hechos.", "Defiende una opinión.")],
                         "los tipos de textos")),
        I("H", "las-lenguas-de-espana", "Las lenguas de España", "Lenguas de España",
          "Conocer las lenguas cooficiales de España y las variedades del castellano.",
          "saber qué lenguas se hablan en España, dónde, y qué son los dialectos",
          "En España se hablan varias lenguas.", "Castellano en todo el país; catalán, gallego y euskera son cooficiales en sus comunidades.",
          ["El castellano o español es la lengua oficial de todo el Estado.", "Son cooficiales en sus comunidades el catalán (valenciano en la Comunidad Valenciana), el gallego y el euskera.",
           "El castellano tiene variedades según la zona (dialectos): andaluz, canario, murciano, extremeño…"],
          [("¿Dónde se habla gallego?", ["Galicia."], "en Galicia"), ("¿El andaluz es una lengua?", ["Es una variedad del castellano."], "un dialecto")],
          [("Pensar que el andaluz se habla mal.", "Es una variedad tan correcta como las demás."), ("Creer que el euskera viene del latín.", "Su origen es anterior y distinto.")],
          [("¿Qué es una lengua cooficial?", "Una lengua oficial junto al castellano en una comunidad autónoma."), ("¿Qué es el seseo?", "Pronunciar la z y la c (ce, ci) como s.")],
          lambda K: std5(K, [("¿Dónde se habla?", LENG, "¿Dónde se habla {k}?", "¿Qué lengua se habla en {v}?", dict(fe="{k}: {v}")),
                             ("Lenguas y dialectos", DIAL, "¿Cuál de estas está entre {g}?", "¿Cuál de estas NO está entre {g}?"),
                             ("Rasgos de las variedades", LENG_R + [("el gallego", "lengua romance de Galicia"), ("el euskera", "lengua que no viene del latín")],
                              "¿Qué rasgo corresponde a {k}?", "¿A qué variedad o lengua corresponde este rasgo: {v}?", dict(fe="{k}: {v}"))],
                         ["El castellano es oficial en toda España.", "El gallego se habla en Galicia.", "El euskera no viene del latín.", "El andaluz es una variedad del castellano.",
                          "El catalán es cooficial en Cataluña.", "En Canarias se dice «ustedes» en lugar de «vosotros».", "Todas las variedades del castellano son correctas."],
                         [("El gallego se habla en el País Vasco.", "Se habla en Galicia."), ("El andaluz es una lengua distinta del castellano.", "Es una variedad del castellano."),
                          ("El euskera viene del latín.", "Su origen es distinto."), ("Solo hay una lengua en España.", "Hay varias lenguas cooficiales."),
                          ("Algunas variedades del castellano son incorrectas.", "Todas son correctas."), ("El catalán se habla en Galicia.", "Se habla en Cataluña, Valencia y Baleares.")],
                         "las lenguas de España")),
    ]
