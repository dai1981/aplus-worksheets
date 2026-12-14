# -*- coding: utf-8 -*-
"""Lengua 1.º y 2.º de Primaria（primer ciclo）。"""
from es_len import I, std5
from es_sci import it, gq
from ela_common import item_cs
import es_len_gen as G
import es_len_lex as L

CIUDADES = ["Madrid", "Sevilla", "Valencia", "Bilbao", "Toledo", "Granada", "Málaga", "Zaragoza", "Cádiz", "León", "Oviedo", "Murcia",
            "Salamanca", "Burgos", "Segovia", "Córdoba", "Alicante", "Santander", "Logroño", "Huesca"]
MASCOTAS = ["Toby", "Luna", "Kira", "Rocky", "Nala", "Coco", "Bimba", "Thor", "Lola", "Simba"]
PLANTILLAS = ["{n} vive en {c}.", "{n} va al colegio en {c}.", "Mi perro se llama {p}.", "El gato de {n} se llama {p}.",
              "{n} y {m} juegan en el parque.", "Mañana {n} viaja a {c}.", "{n} tiene una bici roja.", "Mi amiga {g} canta muy bien.",
              "El abuelo de {n} vive en {c}.", "{n} lee un cuento con {m}.", "En verano vamos a {c}.", "La tortuga de {n} se llama {p}."]


def _low(s):
    return s[0].lower() + s[1:]


def mayus(R):
    t = R.choice(PLANTILLAS)
    n, m = R.sample(G.NAMES, 2)
    d = dict(n=n, m=m, c=R.choice(CIUDADES), p=R.choice(MASCOTAS), g=R.choice(G.GIRLS))
    ok = t.format(**d)
    props = [d[k] for k in "nmcpg" if "{%s}" % k in t]
    wr = []
    for x in props:
        if ok.startswith(x):
            continue
        wr.append(ok.replace(x, _low(x), 1))
    if not ok.startswith(tuple(props)):
        wr.append(_low(ok))
    else:
        first = ok.split(" ")[0]
        wr.append(ok.replace(first, _low(first), 1))
    wr.append(ok[:-1])
    wr = list(dict.fromkeys(w for w in wr if w != ok))
    if len(wr) < 3:
        return None
    return item_cs("¿Qué oración está bien escrita?", ok, R.sample(wr, 3),
                   "Empieza con mayúscula, los nombres de personas, animales y lugares llevan mayúscula y al final va un punto: %s" % ok)


def mayus_why(R):
    rows = [(n, "es el nombre de una persona") for n in R.sample(G.NAMES, 6)] + [(c, "es el nombre de un lugar") for c in R.sample(CIUDADES, 6)] \
        + [(p, "es el nombre de un animal") for p in R.sample(MASCOTAS, 4)]
    k, v = R.choice(rows)
    wr = ["es el nombre de una persona", "es el nombre de un lugar", "es el nombre de un animal", "es una palabra larga"]
    wr = [x for x in wr if x != v]
    return it("¿Por qué %s se escribe con mayúscula?" % gq(k), "Porque " + v, ["Porque " + x for x in wr], "%s %s, por eso va con mayúscula." % (gq(k), v))


SUST = {"el": ["perro", "libro", "árbol", "sol", "coche", "gato", "balón", "tren", "lápiz", "zapato", "pez", "ratón", "barco", "helado", "camión", "caracol"],
        "la": ["mesa", "casa", "luna", "flor", "silla", "vaca", "pelota", "ventana", "nube", "mano", "llave", "manzana", "cama", "nariz", "fresa", "rana"]}


def articulo(R):
    g = R.choice(["el", "la"])
    n = R.choice(SUST[g])
    if R.random() < 0.5:
        a = g
        wr = [x for x in ["el", "la", "los", "las"] if x != a]
        return it("¿Qué palabra va delante de %s: ___ %s?" % (gq(n), n), a, wr, "Decimos %s %s." % (a, n))
    p = L.plural(n)
    a = "los" if g == "el" else "las"
    wr = [x for x in ["el", "la", "los", "las"] if x != a]
    return it("¿Qué palabra va delante de %s: ___ %s?" % (gq(p), p), a, wr, "%s es plural: decimos %s %s." % (gq(p), a, p))


def un_una(R):
    g = R.choice(["el", "la"])
    n = R.choice(SUST[g])
    a = "un" if g == "el" else "una"
    return it("¿Qué va delante de %s: ___ %s?" % (gq(n), n), a, [x for x in ["un", "una", "unos", "unas"] if x != a],
              "Decimos %s %s, igual que %s %s." % (a, n, g, n))


def es_nombre(R):
    nombres = SUST["el"] + SUST["la"]
    otros = ["correr", "saltar", "rojo", "grande", "comer", "bonito", "azul", "dormir", "pequeño", "cantar", "alto", "rápido"]
    if R.random() < 0.6:
        a = R.choice(nombres)
        return it("¿Qué palabra es un nombre?", a, R.sample(otros, 3), "%s es un nombre: nombra una cosa, un animal o un lugar." % gq(a))
    a = R.choice(otros)
    return it("¿Qué palabra NO es un nombre?", a, R.sample(nombres, 3), "%s no nombra una cosa ni un animal." % gq(a))


def sing_plur(R):
    g = R.choice(["el", "la"])
    n = R.choice(SUST[g])
    p = L.plural(n)
    art = {"el": "los", "la": "las"}[g]
    if R.random() < 0.5:
        a = "%s %s" % (art, p)
        pool = ["%s %s" % (g, n)] + ["%s %s" % ({"el": "los", "la": "las"}[gg], L.plural(x)) for gg in SUST for x in SUST[gg] if x != n]
        sing = ["%s %s" % (gg, x) for gg in SUST for x in SUST[gg] if x != n]
        return it("¿Cuál habla de varias cosas (plural)?", a, R.sample(sing, 3), "%s es plural: son varios." % gq(a))
    a = "%s %s" % (g, n)
    pl = ["%s %s" % ({"el": "los", "la": "las"}[gg], L.plural(x)) for gg in SUST for x in SUST[gg] if x != n]
    return it("¿Cuál habla de una sola cosa (singular)?", a, R.sample(pl, 3), "%s es singular: es uno solo." % gq(a))


ORACIONES = ["El perro come pan.", "Mi hermana lee un cuento.", "La vaca come hierba.", "El sol sale por la mañana.", "Pedro juega al fútbol.",
             "Los niños cantan en clase.", "Mi mamá hace una tarta.", "El pájaro vuela alto.", "La niña salta a la comba.", "Mi abuelo pinta la valla.",
             "El gato duerme en la cama.", "Lucía bebe un vaso de leche.", "Los peces nadan en el río.", "Hoy hace mucho frío.",
             "El tren llega tarde.", "Mi tío tiene un huerto.", "Ana riega las flores.", "El mono come plátanos.",
             "La abuela teje una bufanda.", "Mi primo monta en bici.", "El cartero trae una carta.", "Las ranas saltan en la charca.",
             "Carlos dibuja un barco.", "La luna brilla de noche.", "Mi clase tiene una pizarra verde.", "El bebé duerme en la cuna.",
             "Los patos nadan en el lago.", "Papá prepara la cena.", "La maestra cuenta un cuento.", "El caracol sube por la pared.",
             "Marta come una manzana roja.", "El viento mueve las hojas.", "Mi hermano juega con su perro.", "Las abejas hacen miel.",
             "El payaso tiene la nariz roja.", "Hugo lleva una gorra azul.", "La gallina pone un huevo.", "Llueve mucho en otoño."]


def orden(R):
    o = R.choice(ORACIONES)
    ws = o[:-1].split(" ")
    if len(ws) < 3:
        return None
    wr = set()
    for _ in range(30):
        x = ws[:]
        R.shuffle(x)
        s = " ".join(x)
        if s != o[:-1]:
            wr.add(s + ".")
        if len(wr) >= 3:
            break
    if len(wr) < 3:
        return None
    return item_cs("¿Qué oración tiene las palabras bien ordenadas?", o, sorted(wr)[:3], "La oración bien ordenada es: %s" % o)


def cuenta_pal(R):
    o = R.choice(ORACIONES)
    n = len(o[:-1].split(" "))
    return it("¿Cuántas palabras tiene esta oración? %s" % o, str(n), G.w3(R, str(n), [str(x) for x in range(2, 9)]),
              "%s: %d palabras." % (" / ".join(o[:-1].split(" ")), n))


def es_oracion(R):
    o = R.choice(ORACIONES)
    ws = o[:-1].split(" ")
    no = [" ".join(ws[:2]) + ".", "perro gato casa mesa.", "y el de la.", "muy rojo grande.", "en la por.", "come bebe salta."]
    return it("¿Cuál es una oración (dice algo con sentido)?", o, R.sample([x for x in no if x != o], 3),
              "%s dice algo completo y con sentido: es una oración." % gq(o[:-1]))


# ------------------------------------------------------------ comprensión
ANIM = [("un perro", "perro"), ("una gata", "gata"), ("un conejo", "conejo"), ("una tortuga", "tortuga"), ("un loro", "loro"), ("un pez", "pez")]
LUGAR = ["el parque", "la playa", "el campo", "el jardín", "la granja", "el bosque"]
COSA = ["una pelota roja", "una cometa azul", "un barco de papel", "un balón nuevo", "un cubo amarillo", "una bici verde"]
COMIDA = ["un bocadillo", "una manzana", "un plátano", "un yogur", "unas galletas", "una naranja"]
DIA = ["el lunes", "el martes", "el miércoles", "el jueves", "el viernes", "el sábado", "el domingo"]


def cuento(R, hard=False):
    n = R.choice(G.NAMES)
    an, an1 = R.choice(ANIM)
    lug = R.choice(LUGAR)
    cos = R.choice(COSA)
    com = R.choice(COMIDA)
    dia = R.choice(DIA)
    pet = R.choice(MASCOTAS)
    f = ["%s tiene %s que se llama %s." % (n, an, pet), "%s, %s y %s van a %s." % (dia.capitalize(), n, pet, lug),
         "Llevan %s." % cos, "A media mañana, %s come %s." % (n, com)]
    if hard:
        f.append("Después empieza a llover y vuelven a casa corriendo.")
    qs = [("¿Cómo se llama el animal de %s?" % n, pet, [x for x in MASCOTAS if x != pet], 0),
          ("¿Qué animal tiene %s?" % n, an, [a for a, _ in ANIM if a != an], 0),
          ("¿Adónde van %s y %s?" % (n, pet), "a " + lug, ["a " + x for x in LUGAR if x != lug], 1),
          ("¿Qué llevan?", cos, [x for x in COSA if x != cos], 2),
          ("¿Qué come %s?" % n, com, [x for x in COMIDA if x != com], 3),
          ("¿Qué día pasa la historia?", dia, [x for x in DIA if x != dia], 1)]
    if hard:
        qs.append(("¿Por qué vuelven a casa?", "porque empieza a llover", ["porque tienen sueño", "porque pierden la pelota", "porque es de noche"], 4))
    q, a, wr, k = R.choice(qs)
    pas = "<span class='pas'>%s</span>" % " ".join(f)
    return it("Lee: %s%s" % (pas, q), a, R.sample(wr, 3), "En el texto dice: %s" % f[k])


# ------------------------------------------------------------ 2.º
GEN = [("el niño", "la niña"), ("el gato", "la gata"), ("el perro", "la perra"), ("el abuelo", "la abuela"), ("el tío", "la tía"),
       ("el león", "la leona"), ("el profesor", "la profesora"), ("el doctor", "la doctora"), ("el rey", "la reina"), ("el actor", "la actriz"),
       ("el caballo", "la yegua"), ("el toro", "la vaca"), ("el gallo", "la gallina"), ("el padre", "la madre"), ("el hombre", "la mujer"),
       ("el príncipe", "la princesa"), ("el héroe", "la heroína"), ("el pintor", "la pintora"), ("el hermano", "la hermana"), ("el yerno", "la nuera"),
       ("el carnero", "la oveja"), ("el conejo", "la coneja"), ("el maestro", "la maestra"), ("el alcalde", "la alcaldesa"), ("el poeta", "la poetisa")]
ADJ = ["alto", "bajo", "rojo", "azul", "grande", "pequeño", "rápido", "lento", "bonito", "feo", "dulce", "salado", "frío", "caliente",
       "alegre", "triste", "largo", "corto", "nuevo", "viejo", "limpio", "sucio", "suave", "duro"]
NO_ADJ = ["correr", "mesa", "saltar", "perro", "casa", "comer", "libro", "jugar", "flor", "dormir", "zapato", "beber"]
FRASES_ADJ = [("el gato negro", "negro"), ("una flor amarilla", "amarilla"), ("el coche rápido", "rápido"), ("una casa grande", "grande"),
              ("el perro pequeño", "pequeño"), ("la sopa caliente", "caliente"), ("un helado frío", "frío"), ("la niña alegre", "alegre"),
              ("el lápiz azul", "azul"), ("una tarta dulce", "dulce"), ("el río largo", "largo"), ("la camisa limpia", "limpia"),
              ("un libro nuevo", "nuevo"), ("la piedra dura", "dura"), ("el osito suave", "suave"), ("un árbol alto", "alto"),
              ("la cama blanda", "blanda"), ("el camino estrecho", "estrecho"), ("una ventana abierta", "abierta"), ("el niño simpático", "simpático"),
              ("una calle ancha", "ancha"), ("el tren lento", "lento"), ("la manzana verde", "verde"), ("el queso salado", "salado"),
              ("un payaso divertido", "divertido"), ("la noche oscura", "oscura"), ("el mar azul", "azul"), ("una bolsa pesada", "pesada"),
              ("el bebé pequeño", "pequeño"), ("la abuela cariñosa", "cariñosa"), ("un vaso vacío", "vacío"), ("el sol brillante", "brillante"),
              ("una sopa rica", "rica"), ("el pantalón corto", "corto"), ("la caja vieja", "vieja"), ("un perro peludo", "peludo")]


def adj_find(R):
    f, a = R.choice(FRASES_ADJ)
    ws = [w for w in f.split(" ") if w != a]
    wr = ws + [R.choice(NO_ADJ)]
    wr = list(dict.fromkeys(wr))[:3]
    if len(wr) < 3:
        return None
    return it("¿Cuál es el adjetivo en %s?" % gq(f), a, wr, "%s dice cómo es: es el adjetivo." % gq(a))


def adj_which(R):
    a = R.choice(ADJ)
    return it("¿Qué palabra es un adjetivo (dice cómo es algo)?", a, R.sample(NO_ADJ, 3), "%s dice cómo es algo: es un adjetivo." % gq(a))


CONC = {"la casa": "blanco nuevo viejo alto pequeño bonito limpio", "los perros": "negro blanco pequeño viejo bonito limpio",
        "las flores": "rojo blanco bonito pequeño", "el coche": "rojo negro nuevo viejo blanco pequeño limpio", "las niñas": "alto pequeño limpio",
        "los zapatos": "negro rojo nuevo viejo limpio", "la mesa": "redondo nuevo viejo blanco largo", "el pastel": "rico pequeño redondo",
        "las camisas": "blanco negro rojo nuevo limpio largo", "los gatos": "negro blanco pequeño", "la sopa": "rico", "el camino": "largo",
        "la falda": "rojo negro nuevo largo bonito", "los libros": "nuevo viejo pequeño", "el caballo": "negro blanco alto viejo",
        "las sillas": "rojo nuevo viejo blanco", "la caja": "pequeño redondo rojo negro", "los vasos": "limpio pequeño redondo"}
CONCORD = [(sn, a) for sn, v in CONC.items() for a in v.split()]


def _forma(adj, sn):
    fem = sn.split(" ")[0] in ("la", "las")
    pl = sn.split(" ")[0] in ("los", "las")
    b = adj[:-1]
    return b + ("a" if fem else "o") + ("s" if pl else "")


def concord(R):
    sn, adj = R.choice(CONCORD)
    a = _forma(adj, sn)
    b = adj[:-1]
    wr = [b + x for x in ("o", "a", "os", "as") if b + x != a]
    return it("Completa: %s ___ (%s)." % (sn, adj), a, wr, "El adjetivo concuerda con el nombre: %s %s." % (sn, a))


T_ADV = {"pasado": "Ayer", "presente": "Hoy", "futuro": "Mañana"}
TIEMPO_T = {"pasado": "pretérito perfecto simple", "presente": "presente", "futuro": "futuro simple"}


def verbo_tiempo(R):
    v = R.choice(["cantar", "bailar", "saltar", "nadar", "comer", "beber", "correr", "pintar", "dibujar", "subir", "mirar", "escuchar"])
    t = R.choice(list(T_ADV))
    p = R.choice([0, 2, 3, 5])
    suj = {0: "yo", 2: R.choice(G.NAMES), 3: "nosotros", 5: "mis amigos"}[p]
    a = L.conj(v, TIEMPO_T[t], p)
    if R.random() < 0.5:
        wr = [L.conj(v, TIEMPO_T[x], p) for x in T_ADV if x != t] + [L.conj(v, "presente", (p + 1) % 6)]
        wr = [x for x in dict.fromkeys(wr) if x != a]
        return it("Completa: %s %s ___ (%s)." % (T_ADV[t], suj, v), a, wr[:3], "%s habla del %s: %s %s." % (T_ADV[t], t, suj, a))
    wr = [x for x in ["pasado", "presente", "futuro", "no es un verbo"] if x != t]
    return it("%s: ¿cuándo pasa?" % gq("%s %s %s" % (T_ADV[t], suj, a)), t, wr, "%s indica %s: la acción está en %s." % (gq(T_ADV[t]), t, t))


def es_verbo(R):
    vs = ["corre", "salta", "come", "canta", "duerme", "lee", "pinta", "nada", "escribe", "juega", "baila", "ríe", "bebe", "camina",
          "llora", "mira", "sube", "barre", "cocina", "dibuja", "grita", "vuela", "nada", "estudia"]
    no = ["mesa", "rojo", "perro", "alto", "casa", "feliz", "libro", "grande", "flor", "azul", "silla", "bonito", "nube", "lento"]
    if R.random() < 0.5:
        a = R.choice(vs)
        return it("¿Qué palabra es un verbo (dice lo que se hace)?", a, R.sample(no, 3), "%s dice una acción: es un verbo." % gq(a))
    a = R.choice(no)
    return it("¿Qué palabra NO es un verbo?", a, R.sample(sorted(set(vs)), 3), "%s no dice una acción: no es un verbo." % gq(a))


CQ = ["casa", "cola", "cuna", "queso", "quince", "química", "paquete", "mosquito", "boca", "taco", "cuchara", "pequeño", "parque", "barca",
      "esquina", "máquina", "vaca", "loco", "curioso", "pequeña", "chaqueta", "quieto", "cubo", "corona", "cuento", "arquero", "raqueta",
      "quitar", "queja", "parque", "tanque", "bosque", "cocina", "cueva", "quemar", "coco", "barquito", "etiqueta", "muñeco"]
GG = ["gato", "goma", "gusano", "guitarra", "guerra", "juguete", "hormiga", "lago", "amigo", "seguir", "pingüino", "cigüeña", "paragüero",
      "agüita", "manguera", "guisante", "águila", "gorro", "tortuga", "lengua", "guepardo", "hoguera", "guiso", "juguetería", "antigüedad",
      "vergüenza", "lingüista", "bilingüe", "gusto", "gota", "laguna", "merengue", "sigue", "guindilla", "gato", "galleta", "gaviota"]


def cq_err(w):
    out = []
    for a, b in (("qu", "c"), ("qu", "k"), ("ca", "ka"), ("co", "ko"), ("cu", "ku"), ("gue", "ge"), ("gui", "gi"), ("güe", "gue"), ("güi", "gui"),
                 ("ga", "gua"), ("go", "guo"), ("ge", "gue"), ("c", "qu")):
        if a in w:
            x = w.replace(a, b, 1)
            if x != w and not L.real(x):
                out.append(x)
    return list(dict.fromkeys(out))


def cq_spell(R, words):
    w = R.choice(words)
    f = cq_err(w) + [x for x in L.faltas(w, "bv h tilde r") if x not in cq_err(w)]
    f = [x for x in dict.fromkeys(f) if x != w]
    if len(f) < 3:
        return None
    return it("¿Qué palabra está bien escrita?", w, R.sample(f[:4], 3), _cq_why(w))


def _cq_why(w):
    if "qu" in w:
        return "Con e, i escribimos qu: %s." % w
    if "gü" in w:
        return "Si la u suena delante de e, i, lleva diéresis: %s." % w
    if "gue" in w or "gui" in w:
        return "Para el sonido suave de g delante de e, i escribimos gu: %s." % w
    if "g" in w:
        return "Con a, o, u escribimos g: %s." % w
    return "Con a, o, u escribimos c: %s." % w


def cq_gap(R):
    w = R.choice(CQ + GG)
    for a in ("qu", "gü", "gu", "c", "g"):
        i = w.find(a)
        nx = w[i + len(a)] if 0 <= i and i + len(a) < len(w) else ""
        if i >= 0 and ((a in ("c", "g") and nx in "aouáóú") or (a in ("gu", "qu", "gü") and nx in "eiéí")):
            gap = w[:i] + "_" + w[i + len(a):]
            opts = ["c", "qu", "k", "g", "gu", "gü"]
            fam = ["c", "qu", "k", "z"] if a in ("c", "qu") else ["g", "gu", "gü", "j"]
            wr = [x for x in fam if x != a][:3]
            return it("¿Qué falta en %s?" % gq(gap), a, wr, _cq_why(w))
    return None


RR = ["perro", "carro", "torre", "gorra", "burro", "tierra", "guitarra", "zorro", "barrer", "correr", "arroz", "jarra", "parra", "barro",
      "pera", "cara", "toro", "loro", "mariposa", "naranja", "coral", "pared", "ratón", "rosa", "rueda", "honra", "alrededor", "enredo",
      "rata", "subrayar", "risa", "rana", "remo", "sonrisa", "raro", "enredadera", "cariño", "tortuga", "cerrar", "arriba", "error", "terremoto",
      "barrera", "turrón", "churro", "cerro", "corral", "ferretería", "marrón", "regalo", "ropa", "rayo", "rueda", "radio", "israelí", "redondo",
      "hierro", "pizarra", "mirar", "dinero", "caramelo", "farol", "hora", "ladrar", "carrera", "careta", "corazón"]
RR = [w for w in RR if w]


def rr_why(w):
    if "rr" in w:
        return "Entre vocales, el sonido fuerte se escribe rr: %s." % w
    if w.startswith("r"):
        return "Al principio de palabra se escribe una r, aunque suene fuerte: %s." % w
    i = w.find("r")
    if 0 < i and w[i - 1] in "nls":
        return "Después de n, l o s se escribe una r: %s." % w
    return "Entre vocales, el sonido suave se escribe con una r: %s." % w


def rr_spell(R):
    w = R.choice(RR)
    f = L.faltas(w, "r") + ["rr" + w[1:]] * (w.startswith("r")) + [x for x in L.faltas(w, "bv h tilde") if x]
    f = [x for x in dict.fromkeys(f) if x != w and not L.real(x)]
    if len(f) < 3:
        return None
    return it("¿Qué palabra está bien escrita?", w, R.sample(f[:4], 3), rr_why(w))


def rr_gap(R):
    w = R.choice(RR)
    i = w.find("rr") if "rr" in w else w.find("r")
    a = "rr" if "rr" in w else "r"
    gap = w[:i] + "_" + w[i + len(a):]
    return it("¿Qué falta en %s?" % gq(gap), a, [x for x in ["r", "rr", "l", "d"] if x != a][:3], rr_why(w))


SIN = [("contento", "alegre"), ("bonito", "precioso"), ("rápido", "veloz"), ("grande", "enorme"), ("empezar", "comenzar"), ("terminar", "acabar"),
       ("hablar", "conversar"), ("mirar", "observar"), ("casa", "hogar"), ("coche", "automóvil"), ("cara", "rostro"), ("tirar", "lanzar"),
       ("asustado", "miedoso"), ("listo", "inteligente"), ("ayudar", "colaborar"), ("andar", "caminar"), ("regalo", "obsequio"), ("cansado", "agotado"),
       ("famoso", "conocido"), ("delgado", "flaco")]
ANT = [("alto", "bajo"), ("grande", "pequeño"), ("frío", "caliente"), ("día", "noche"), ("subir", "bajar"), ("abrir", "cerrar"), ("lleno", "vacío"),
       ("limpio", "sucio"), ("rápido", "lento"), ("alegre", "triste"), ("nuevo", "viejo"), ("entrar", "salir"), ("ganar", "perder"), ("encender", "apagar"),
       ("dulce", "salado"), ("duro", "blando"), ("cerca", "lejos"), ("reír", "llorar"), ("delante", "detrás"), ("fácil", "difícil"), ("mucho", "poco"),
       ("comprar", "vender"), ("pesado", "ligero"), ("ancho", "estrecho")]


def UNITS(grade):
    if grade == "1-primaria":
        return [
            I("O", "el-abecedario", "El abecedario", "El abecedario",
              "Conocer el nombre y el orden de las letras; distinguir vocales y consonantes.",
              "saber el orden de las letras, encontrar la primera letra de una palabra y contar las vocales",
              "El abecedario tiene 27 letras.", "Las vocales son a, e, i, o, u. Las demás letras son consonantes.",
              ["El abecedario tiene 27 letras, de la a a la z. La ñ va después de la n.", "Las vocales son a, e, i, o, u. Las demás son consonantes.",
               "Para saber con qué letra empieza una palabra, la decimos despacio y escuchamos el principio."],
              [("¿Qué letra va después de la n?", ["Decimos: … m, n, ñ, o …"], "ñ"), ("¿Cuántas vocales tiene «mesa»?", ["m-e-s-a: e y a."], "2")],
              [("Confundir la b y la d.", "La b tiene la barriga a la derecha; la d, a la izquierda."), ("Olvidar la ñ.", "La ñ va entre la n y la o.")],
              [("¿Cuántas letras tiene el abecedario?", "Tiene 27 letras."), ("¿Qué es una vocal?", "Es una de estas letras: a, e, i, o, u.")],
              lambda K: std5(K, [("Antes o después", [(K.F(G.abc_next), 20)]), ("La primera letra", [(K.F(G.first_letter), 20)]),
                                 ("Vocales y consonantes", [(K.F(G.vowel_count), 12), (K.F(G.is_vowel), 8)])],
                             ["El abecedario tiene 27 letras.", "La a es una vocal.", "La m es una consonante.", "La ñ va después de la n.",
                              "La z es la última letra del abecedario.", "Las vocales son cinco.", "La palabra «sol» empieza por la s."],
                             [("El abecedario tiene 10 letras.", "Tiene 27."), ("La t es una vocal.", "Es una consonante."), ("La c va antes de la b.", "Decimos a, b, c."),
                              ("Las vocales son ocho.", "Son cinco: a, e, i, o, u."), ("La a es la última letra.", "Es la primera."), ("La ñ va después de la z.", "Va después de la n.")],
                             "el abecedario")),
            I("O", "las-silabas", "Las sílabas", "Las sílabas",
              "Separar las palabras en sílabas y reconocer la primera y la última sílaba.",
              "contar las sílabas de una palabra, separarla y encontrar su primera o su última sílaba",
              "Una sílaba se dice de un golpe de voz.", "Damos una palmada en cada sílaba: pe – lo – ta.",
              ["Decimos la palabra despacio y damos una palmada en cada sílaba.", "Cada sílaba tiene al menos una vocal.",
               "«Sol» tiene una sílaba; «casa», dos (ca – sa); «pelota», tres (pe – lo – ta)."],
              [("¿Cuántas sílabas tiene «zapato»?", ["za – pa – to"], "3"), ("¿Cuál es la primera sílaba de «luna»?", ["lu – na"], "lu")],
              [("Contar las letras en lugar de las sílabas.", "Contamos golpes de voz, no letras."), ("Separar «pe-rro» como «per-ro».", "La rr no se separa: pe – rro.")],
              [("¿Qué es una sílaba?", "Es cada golpe de voz con el que decimos una palabra."), ("¿Puede una palabra tener una sola sílaba?", "Sí: sol, pan, mar, flor.")],
              lambda K: std5(K, [("Contar sílabas", [(K.F(G.syl_count), 20)]), ("Separar en sílabas", [(K.F(G.syl_split), 20)]),
                                 ("Primera y última", [(K.F(G.syl_first), 20)])],
                             ["La palabra «sol» tiene una sílaba.", "La palabra «casa» tiene dos sílabas.", "La palabra «pelota» tiene tres sílabas.",
                              "Cada sílaba tiene al menos una vocal.", "Damos una palmada en cada sílaba.", "«Luna» empieza por la sílaba lu.", "«Perro» se separa pe – rro."],
                             [("La palabra «sol» tiene tres sílabas.", "Tiene una."), ("Una sílaba es siempre una letra.", "Puede tener varias letras."),
                              ("«Casa» se separa cas – a.", "Se separa ca – sa."), ("Contamos las letras para saber las sílabas.", "Contamos los golpes de voz."),
                              ("«Pelota» tiene dos sílabas.", "Tiene tres: pe – lo – ta."), ("«Luna» empieza por la sílaba na.", "Empieza por lu.")],
                             "las sílabas")),
            I("O", "mayusculas-y-punto", "Mayúsculas y punto", "Mayúsculas y punto",
              "Escribir con mayúscula al principio y en los nombres propios; poner punto al final de la oración.",
              "elegir la oración bien escrita, con mayúsculas en su sitio y punto al final",
              "Mayúscula al empezar y punto al final.", "Los nombres de personas, animales y lugares también llevan mayúscula.",
              ["La oración empieza con mayúscula y termina con un punto.", "Los nombres propios llevan mayúscula: Ana, Toby, Sevilla.",
               "Los nombres comunes van en minúscula: perro, ciudad, niña."],
              [("¿Cuál está bien: «ana vive en Toledo.» o «Ana vive en Toledo.»?", ["Ana es un nombre propio y está al principio."], "Ana vive en Toledo.")],
              [("Escribir «madrid» en minúscula.", "Es un lugar: Madrid."), ("Olvidar el punto.", "Toda oración termina con punto.")],
              [("¿Cuándo se usa mayúscula?", "Al empezar a escribir, después de punto y en los nombres propios."),
               ("¿Los días de la semana llevan mayúscula?", "No: lunes, martes… se escriben en minúscula.")],
              lambda K: std5(K, [("¿Cuál está bien escrita?", [(K.F(mayus), 20)]), ("¿Por qué mayúscula?", [(K.F(mayus_why), 20)]),
                                 ("Más oraciones", [(K.F(mayus), 20)])],
                             ["Las oraciones empiezan con mayúscula.", "Los nombres de personas llevan mayúscula.", "Al final de la oración ponemos punto.",
                              "«Sevilla» se escribe con mayúscula.", "«perro» se escribe con minúscula.", "Los nombres de mascotas llevan mayúscula.", "Después de un punto va mayúscula."],
                             [("«ana» se escribe con minúscula.", "Es un nombre: Ana."), ("Las oraciones terminan con mayúscula.", "Terminan con punto."),
                              ("«Gato» siempre lleva mayúscula.", "Solo al principio de la oración."), ("«madrid» va en minúscula.", "Es un lugar: Madrid."),
                              ("Los días de la semana llevan mayúscula.", "Van en minúscula."), ("Después de un punto va minúscula.", "Va mayúscula.")],
                             "las mayúsculas")),
            I("G", "el-nombre-y-el-articulo", "El nombre y el artículo", "Nombre y artículo",
              "Reconocer el nombre y usar el artículo adecuado: el, la, los, las, un, una.",
              "elegir el, la, los, las, un o una delante de un nombre y reconocer los nombres",
              "Delante del nombre va el artículo.", "El y un van con palabras como «perro»; la y una, con palabras como «mesa».",
              ["El nombre dice cómo se llama una persona, un animal o una cosa: niña, gato, mesa.", "Delante del nombre va el artículo: el, la, los, las, un, una.",
               "Si hay varios, usamos los o las: los perros, las mesas."],
              [("___ luna", ["Decimos la luna."], "la"), ("___ trenes", ["Son varios: los trenes."], "los")],
              [("Decir «el mesa».", "Decimos la mesa."), ("Decir «la perros».", "Son varios perros: los perros.")],
              [("¿Qué es un nombre?", "Es la palabra con la que llamamos a las personas, los animales y las cosas."), ("¿Qué es un artículo?", "Es la palabrita que va delante del nombre: el, la, un, una.")],
              lambda K: std5(K, [("El, la, los, las", [(K.F(articulo), 20)]), ("Un o una", [(K.F(un_una), 20)]), ("¿Es un nombre?", [(K.F(es_nombre), 20)])],
                             ["Delante de «mesa» decimos la.", "Delante de «perro» decimos el.", "«Gato» es un nombre.", "«Los» va con palabras en plural.",
                              "«Correr» no es un nombre.", "Decimos una flor.", "Decimos un balón."],
                             [("Decimos el mesa.", "Decimos la mesa."), ("«Saltar» es un nombre.", "Es una acción."), ("Decimos la sol.", "Decimos el sol."),
                              ("«Las» va con una sola cosa.", "Va con varias."), ("Decimos un casa.", "Decimos una casa."), ("Decimos los flores.", "Decimos las flores.")],
                             "el nombre y el artículo")),
            I("G", "singular-y-plural", "Singular y plural", "Singular y plural",
              "Distinguir singular y plural y formar el plural de los nombres.",
              "saber si una palabra es singular o plural y escribir su plural",
              "Singular es uno; plural, varios.", "Si termina en vocal, añade -s: casa, casas. Si termina en consonante, -es: flor, flores.",
              ["Singular: una sola cosa (el perro). Plural: varias (los perros).", "Si la palabra termina en vocal, añadimos -s: mesa → mesas.",
               "Si termina en consonante, añadimos -es: flor → flores. Si termina en z, cambia a c: pez → peces."],
              [("Plural de «sol»", ["Termina en consonante: -es."], "soles"), ("Plural de «luz»", ["z → c y -es."], "luces")],
              [("Decir «flors».", "Termina en consonante: flores."), ("Escribir «pezes».", "La z cambia a c: peces.")],
              [("¿Qué es el plural?", "Es la forma que usamos para hablar de varias cosas."), ("¿Siempre se añade -s?", "No: si termina en consonante, -es.")],
              lambda K: std5(K, [("¿Uno o varios?", [(K.F(sing_plur), 20)]), ("Escribe el plural", [(K.F(G.plural_q), 20)]),
                                 ("Con su artículo", [(K.F(articulo), 20)])],
                             ["«Casas» está en plural.", "«Perro» está en singular.", "El plural de «flor» es flores.", "El plural de «pez» es peces.",
                              "El plural de «mesa» es mesas.", "Los plurales suelen terminar en s.", "«Los» y «las» van con el plural."],
                             [("El plural de «flor» es flors.", "Es flores."), ("«Gatos» está en singular.", "Está en plural."), ("El plural de «luz» es luzes.", "Es luces."),
                              ("«Las» va con el singular.", "Va con el plural."), ("El plural de «tren» es trens.", "Es trenes."), ("«Mesa» está en plural.", "Está en singular.")],
                             "el singular y el plural")),
            I("G", "la-oracion", "La oración", "La oración",
              "Reconocer la oración como un grupo de palabras con sentido; ordenar palabras y contar las palabras.",
              "ordenar las palabras de una oración, contarlas y reconocer las oraciones",
              "Una oración dice algo con sentido.", "Empieza con mayúscula y termina con punto: El gato duerme.",
              ["Una oración es un grupo de palabras ordenadas que dice algo completo.", "Empieza con mayúscula y termina con punto.",
               "Si cambiamos el orden de las palabras, la oración puede no tener sentido."],
              [("Ordena: duerme / gato / El", ["Primero quién: El gato. Luego qué hace: duerme."], "El gato duerme.")],
              [("Escribir palabras sueltas: «perro casa».", "Una oración dice algo completo."), ("Desordenar las palabras.", "Primero quién y luego qué hace.")],
              [("¿Qué es una oración?", "Es un grupo de palabras que dice algo con sentido."), ("¿Cómo sé cuántas palabras hay?", "Contamos los espacios en blanco y sumamos uno.")],
              lambda K: std5(K, [("Ordenar palabras", [(K.F(orden), 20)]), ("Contar palabras", [(K.F(cuenta_pal), 20)]),
                                 ("¿Es una oración?", [(K.F(es_oracion), 20)])],
                             ["Una oración dice algo con sentido.", "La oración empieza con mayúscula.", "La oración termina con punto.", "«El perro come.» es una oración.",
                              "Las palabras de la oración van en orden.", "Entre palabra y palabra dejamos un espacio.", "«Mi gato duerme.» tiene tres palabras."],
                             [("«casa perro mesa» es una oración.", "Son palabras sueltas."), ("La oración termina con mayúscula.", "Termina con punto."),
                              ("El orden de las palabras no importa.", "Sí importa para que tenga sentido."), ("«El sol sale.» tiene dos palabras.", "Tiene tres."),
                              ("Las palabras se escriben todas juntas.", "Dejamos un espacio entre ellas."), ("La oración empieza con punto.", "Empieza con mayúscula.")],
                             "la oración")),
            I("L", "comprension-lectora", "Leer y comprender", "Comprensión lectora",
              "Leer textos breves y responder a preguntas sobre quién, qué, dónde y cuándo.",
              "leer un texto corto y encontrar en él quién, qué, dónde y cuándo",
              "La respuesta está en el texto.", "Lee despacio y busca la palabra de la pregunta: ¿quién?, ¿dónde?, ¿cuándo?",
              ["Primero leemos todo el texto.", "Después leemos la pregunta y buscamos en el texto la parte que habla de eso.",
               "¿Quién? es una persona o un animal. ¿Dónde? es un lugar. ¿Cuándo? es un momento."],
              [("«Ana va al parque el lunes.» ¿Dónde va Ana?", ["Buscamos el lugar: al parque."], "al parque")],
              [("Contestar sin leer el texto.", "La respuesta está en el texto."), ("Confundir ¿dónde? y ¿cuándo?", "Dónde es un lugar; cuándo, un momento.")],
              [("¿Qué hago si no sé la respuesta?", "Vuelve a leer el texto despacio."), ("¿Para qué sirven las preguntas?", "Para comprobar que has entendido lo que lees.")],
              lambda K: std5(K, [("Lee y contesta", [(K.F(cuento), 20)]), ("Otro texto", [(K.F(cuento), 20)]), ("Más textos", [(K.F(cuento), 20)])],
                             ["La respuesta está en el texto.", "¿Dónde? pregunta por un lugar.", "¿Cuándo? pregunta por un momento.", "¿Quién? pregunta por una persona o un animal.",
                              "Primero leemos el texto y luego la pregunta.", "Si no sabemos, volvemos a leer.", "¿Qué? pregunta por una cosa o una acción."],
                             [("¿Dónde? pregunta por un momento.", "Pregunta por un lugar."), ("No hace falta leer el texto.", "La respuesta está en él."),
                              ("¿Cuándo? pregunta por una persona.", "Pregunta por un momento."), ("¿Quién? pregunta por un lugar.", "Pregunta por una persona o un animal."),
                              ("Leemos solo la primera palabra.", "Leemos todo el texto."), ("La respuesta siempre es «sí».", "Hay que buscarla en el texto.")],
                             "la comprensión")),
        ]
    return [
        I("O", "el-orden-alfabetico", "El orden alfabético", "Orden alfabético",
          "Ordenar palabras alfabéticamente por la primera y la segunda letra.",
          "ordenar palabras por orden alfabético mirando la primera y la segunda letra",
          "Miramos la primera letra.", "Si la primera letra es igual, miramos la segunda: barco, bota.",
          ["El orden alfabético es el orden de las letras del abecedario.", "Para ordenar palabras miramos su primera letra.",
           "Si empiezan igual, miramos la segunda letra: cama va antes que cine."],
          [("¿Qué va primero: «mesa» o «luna»?", ["l va antes que m."], "luna"), ("¿Qué va primero: «pato» o «pera»?", ["Empiezan por p: a va antes que e."], "pato")],
          [("Mirar la última letra.", "Se mira la primera."), ("Olvidar la ñ.", "La ñ va después de la n.")],
          [("¿Para qué sirve el orden alfabético?", "Para buscar palabras en el diccionario y ordenar listas."), ("¿Y si empiezan por la misma letra?", "Miramos la segunda letra, y si hace falta la tercera.")],
          lambda K: std5(K, [("¿Cuál va primero?", [(K.F(G.alpha_first), 20)]), ("¿Cuál va la última?", [(K.F(G.alpha_last), 20)]),
                             ("Misma primera letra", [(K.F(G.alpha_first, 4, True), 20)])],
                         ["La a es la primera letra.", "«Árbol» va antes que «barco».", "Si empiezan igual, miramos la segunda letra.", "La ñ va después de la n.",
                          "El diccionario está en orden alfabético.", "«Gato» va antes que «luna».", "«Pato» va antes que «pera»."],
                         [("Miramos la última letra.", "Miramos la primera."), ("«Mesa» va antes que «luna».", "La l va antes que la m."),
                          ("La z es la primera letra.", "Es la última."), ("«Pera» va antes que «pato».", "La a va antes que la e."),
                          ("La ñ va después de la o.", "Va después de la n."), ("El diccionario no tiene orden.", "Está en orden alfabético.")],
                         "el orden alfabético")),
        I("G", "masculino-y-femenino", "Masculino y femenino", "Masculino y femenino",
          "Reconocer el género de los nombres y formar el femenino.",
          "pasar nombres de masculino a femenino y al revés",
          "El niño, la niña.", "Muchas palabras cambian la o por a; otras cambian toda la palabra: el caballo, la yegua.",
          ["Los nombres pueden ser masculinos (el niño) o femeninos (la niña).", "Muchos cambian la -o por -a o añaden -a: gato → gata, profesor → profesora.",
           "Otros cambian de palabra: el toro, la vaca; el padre, la madre."],
          [("Femenino de «el abuelo»", ["-o → -a"], "la abuela"), ("Femenino de «el gallo»", ["Cambia de palabra."], "la gallina")],
          [("Decir «la tora».", "Es la vaca."), ("Decir «la reya».", "Es la reina.")],
          [("¿Todas las palabras cambian la o por a?", "No: algunas cambian toda la palabra, como caballo y yegua."), ("¿Qué artículo va con el femenino?", "la, las, una, unas.")],
          lambda K: std5(K, [("Pasa a femenino", GEN, "¿Cuál es el femenino de «{k}»?", "¿Cuál es el masculino de «{v}»?", dict(fe="{k} – {v}")),
                             ("Pasa a masculino", GEN, "¿Cuál es el femenino de «{k}»?", "¿Cuál es el masculino de «{v}»?", dict(fe="{k} – {v}")),
                             ("Un o una", [(K.F(un_una), 20)])],
                         ["El femenino de «el niño» es la niña.", "El femenino de «el toro» es la vaca.", "El femenino de «el rey» es la reina.",
                          "«La gata» es femenino.", "«El perro» es masculino.", "El femenino de «el actor» es la actriz.", "El masculino de «la yegua» es el caballo."],
                         [("El femenino de «el toro» es la tora.", "Es la vaca."), ("«La mesa» es masculino.", "Es femenino."), ("El femenino de «el rey» es la reya.", "Es la reina."),
                          ("El masculino de «la gallina» es el gallino.", "Es el gallo."), ("Todas las palabras cambian la o por a.", "Algunas cambian de palabra."),
                          ("«El gato» es femenino.", "Es masculino.")],
                         "el masculino y el femenino",
                         mix=[(K.F(un_una), 10), (K.F(articulo), 10)])),
        I("G", "el-adjetivo", "El adjetivo", "El adjetivo",
          "Reconocer el adjetivo como palabra que dice cómo es el nombre y hacerlo concordar.",
          "encontrar el adjetivo y escribirlo en masculino, femenino, singular o plural",
          "El adjetivo dice cómo es algo.", "Concuerda con el nombre: el gato negro, las gatas negras.",
          ["El adjetivo dice cómo es una persona, un animal o una cosa: alto, rojo, rápido.", "Va con el nombre y concuerda con él: la casa blanca, los perros blancos."],
          [("¿Cuál es el adjetivo en «la flor roja»?", ["¿Cómo es la flor? Roja."], "roja"), ("las mesas ___ (redondo)", ["Femenino y plural."], "redondas")],
          [("Decir «las casas blanco».", "Concuerda: las casas blancas."), ("Pensar que «correr» es un adjetivo.", "Correr es una acción: un verbo.")],
          [("¿Qué es un adjetivo?", "Es la palabra que dice cómo es un nombre."), ("¿Qué es la concordancia?", "Que el adjetivo y el nombre tienen el mismo género y número.")],
          lambda K: std5(K, [("Busca el adjetivo", [(K.F(adj_find), 20)]), ("¿Es un adjetivo?", [(K.F(adj_which), 20)]), ("Que concuerden", [(K.F(concord), 20)])],
                         ["«Rojo» es un adjetivo.", "El adjetivo dice cómo es algo.", "Decimos «las flores rojas».", "«Grande» es un adjetivo.",
                          "En «el gato negro», el adjetivo es negro.", "El adjetivo concuerda con el nombre.", "Decimos «la sopa fría»."],
                         [("«Saltar» es un adjetivo.", "Es un verbo."), ("Decimos «las casas blanco».", "Decimos «las casas blancas»."), ("En «el gato negro», el adjetivo es gato.", "Es negro."),
                          ("El adjetivo dice lo que hacemos.", "Dice cómo es algo."), ("Decimos «el coche nueva».", "Decimos «el coche nuevo»."), ("«Mesa» es un adjetivo.", "Es un nombre.")],
                         "el adjetivo")),
        I("G", "el-verbo", "El verbo: ayer, hoy y mañana", "El verbo",
          "Reconocer el verbo como palabra que expresa acción y distinguir pasado, presente y futuro.",
          "encontrar el verbo y escribirlo en pasado, presente o futuro",
          "El verbo dice lo que se hace.", "Ayer canté (pasado), hoy canto (presente), mañana cantaré (futuro).",
          ["El verbo dice una acción: correr, saltar, comer.", "Ayer → pasado (salté). Hoy → presente (salto). Mañana → futuro (saltaré)."],
          [("Mañana yo ___ (nadar).", ["Mañana: futuro."], "nadaré"), ("«Ayer comí»: ¿cuándo pasa?", ["Ayer: pasado."], "pasado")],
          [("Decir «mañana comí».", "Mañana es futuro: comeré."), ("Pensar que «mesa» es un verbo.", "Mesa es un nombre.")],
          [("¿Qué es un verbo?", "Es la palabra que dice lo que hace alguien."), ("¿Qué tiempos hay?", "Pasado, presente y futuro.")],
          lambda K: std5(K, [("Ayer, hoy, mañana", [(K.F(verbo_tiempo), 20)]), ("¿Es un verbo?", [(K.F(es_verbo), 20)]), ("Más tiempos", [(K.F(verbo_tiempo), 20)])],
                         ["«Saltar» es un verbo.", "«Ayer canté» está en pasado.", "«Mañana cantaré» está en futuro.", "«Hoy canto» está en presente.",
                          "El verbo dice una acción.", "«Comeremos» está en futuro.", "«Corrió» está en pasado."],
                         [("«Mesa» es un verbo.", "Es un nombre."), ("«Ayer canté» está en futuro.", "Está en pasado."), ("«Mañana comí» está bien dicho.", "Se dice «mañana comeré»."),
                          ("El verbo dice cómo es algo.", "Dice una acción."), ("«Hoy salto» está en pasado.", "Está en presente."), ("«Bailaré» está en pasado.", "Está en futuro.")],
                         "el verbo")),
        I("O", "c-qu-g-gu", "C y qu, g y gu", "C, qu, g, gu",
          "Escribir correctamente ca, co, cu, que, qui y ga, go, gu, gue, gui, güe, güi.",
          "elegir entre c y qu, y entre g, gu y gü",
          "Con e, i se escribe qu: queso.", "Ga, go, gu; gue, gui; si la u suena, diéresis: pingüino.",
          ["Ca, co, cu se escriben con c: casa, cola, cuna. Que, qui con qu: queso, quince.", "Ga, go, gu con g: gato, goma. Gue, gui con gu: guerra, guitarra.",
           "Si la u suena delante de e, i, se ponen dos puntos: pingüino, cigüeña."],
          [("pe_eño", ["Suena «que»: qu."], "qu"), ("pin_ino", ["La u suena: gü."], "gü")],
          [("Escribir «keso».", "Con qu: queso."), ("Escribir «gerra».", "Con gu: guerra."), ("Escribir «pinguino».", "La u suena: pingüino.")],
          [("¿Cuándo se usa la k?", "En muy pocas palabras, como kilo o koala."), ("¿Qué es la diéresis?", "Son los dos puntos sobre la u (ü) para que suene.")],
          lambda K: std5(K, [("C o qu", [(K.F(cq_spell, CQ), 20)]), ("G, gu o gü", [(K.F(cq_spell, GG), 20)]), ("¿Qué falta?", [(K.F(cq_gap), 20)])],
                         ["«Queso» se escribe con qu.", "«Casa» se escribe con c.", "«Guitarra» se escribe con gu.", "«Pingüino» lleva diéresis.",
                          "Delante de e, i escribimos qu.", "Delante de a, o, u escribimos c.", "«Gato» se escribe con g."],
                         [("«Queso» se escribe «keso».", "Se escribe con qu."), ("«Guerra» se escribe «gerra».", "Se escribe con gu."),
                          ("«Pingüino» no lleva diéresis.", "Sí la lleva porque la u suena."), ("«Casa» se escribe con qu.", "Se escribe con c."),
                          ("Delante de e, i escribimos c para el sonido «k».", "Escribimos qu."), ("«Cuna» se escribe «quna».", "Se escribe con c.")],
                         "la c, la qu, la g y la gu")),
        I("O", "la-r-y-la-rr", "La r y la rr", "La r y la rr",
          "Usar r y rr según el sonido y la posición.",
          "elegir entre r y rr en palabras como perro, pera, ratón y alrededor",
          "Entre vocales, sonido fuerte: rr.", "Al principio y después de n, l, s, el sonido fuerte se escribe con una r: ratón, Enrique.",
          ["El sonido fuerte entre dos vocales se escribe rr: perro, torre.", "Al principio de palabra se escribe una r: rosa, ratón.",
           "Después de n, l o s también una r: honra, alrededor. El sonido suave entre vocales es r: pera, loro."],
          [("pe_o (animal)", ["Sonido fuerte entre vocales."], "rr"), ("_ana", ["Al principio: una r."], "r")],
          [("Escribir «rrosa».", "Al principio: rosa."), ("Escribir «pero» para el animal.", "Es perro.")],
          [("¿Puede empezar una palabra por rr?", "No, nunca."), ("¿Por qué «pera» lleva una r?", "Porque suena suave.")],
          lambda K: std5(K, [("¿Cuál está bien?", [(K.F(rr_spell), 20)]), ("¿R o rr?", [(K.F(rr_gap), 20)]), ("Más palabras", [(K.F(rr_spell), 20)])],
                         ["«Perro» se escribe con rr.", "«Rosa» empieza con una r.", "Ninguna palabra empieza por rr.", "«Pera» lleva una r.",
                          "Después de n se escribe una r.", "«Torre» lleva rr.", "«Ratón» empieza con una r."],
                         [("«Rosa» se escribe «rrosa».", "Se escribe con una r."), ("«Perro» se escribe con una r.", "Se escribe con rr."),
                          ("Hay palabras que empiezan por rr.", "Ninguna empieza por rr."), ("«Loro» se escribe «lorro».", "Se escribe con una r."),
                          ("Después de n se escribe rr.", "Se escribe una r: honra."), ("«Torre» lleva una r.", "Lleva rr.")],
                         "la r y la rr")),
        I("V", "sinonimos-y-antonimos", "Sinónimos y antónimos", "Sinónimos y antónimos",
          "Reconocer palabras de significado parecido (sinónimos) y contrario (antónimos).",
          "encontrar sinónimos y antónimos de palabras sencillas",
          "Sinónimo: significa lo mismo.", "Antónimo: significa lo contrario. Alto – bajo.",
          ["Los sinónimos significan lo mismo o casi lo mismo: contento – alegre.", "Los antónimos significan lo contrario: alto – bajo, abrir – cerrar."],
          [("Sinónimo de «rápido»", ["Lo mismo: veloz."], "veloz"), ("Antónimo de «lleno»", ["Lo contrario: vacío."], "vacío")],
          [("Confundir sinónimo con antónimo.", "Sinónimo: igual. Antónimo: contrario."), ("Decir que «grande» y «enorme» son antónimos.", "Son sinónimos.")],
          [("¿Para qué sirven los sinónimos?", "Para no repetir la misma palabra."), ("¿Todas las palabras tienen antónimo?", "No: «mesa» no tiene antónimo.")],
          lambda K: std5(K, [("Sinónimos", SIN, "¿Qué palabra es un sinónimo de «{k}»?", "¿Qué palabra es un sinónimo de «{v}»?", dict(fe="{k} y {v} significan lo mismo")),
                             ("Antónimos", ANT, "¿Cuál es el antónimo de «{k}»?", "¿Cuál es el antónimo de «{v}»?", dict(fe="{k} y {v} significan lo contrario")),
                             ("Más antónimos", ANT, "¿Qué palabra significa lo contrario de «{k}»?", "¿Qué palabra significa lo contrario de «{v}»?", dict(fe="{k} y {v} significan lo contrario"))],
                         ["«Alegre» es un sinónimo de «contento».", "«Bajo» es el antónimo de «alto».", "Los antónimos significan lo contrario.",
                          "Los sinónimos significan lo mismo.", "«Cerrar» es el antónimo de «abrir».", "«Veloz» es un sinónimo de «rápido».", "«Noche» es el antónimo de «día»."],
                         [("«Alegre» es un antónimo de «contento».", "Es un sinónimo."), ("«Bajo» es un sinónimo de «alto».", "Es su antónimo."),
                          ("Los sinónimos significan lo contrario.", "Significan lo mismo."), ("«Enorme» es el antónimo de «grande».", "Es un sinónimo."),
                          ("«Vacío» es un sinónimo de «lleno».", "Es su antónimo."), ("Los antónimos significan lo mismo.", "Significan lo contrario.")],
                         "los sinónimos y antónimos")),
        I("L", "comprension-lectora", "Leer y comprender", "Comprensión lectora",
          "Leer textos breves, localizar información y explicar el porqué de los hechos.",
          "leer un texto corto y contestar quién, qué, dónde, cuándo y por qué",
          "Busca la respuesta en el texto.", "Para el porqué, fíjate en lo que pasa antes: «empieza a llover y vuelven».",
          ["Leemos todo el texto y después la pregunta.", "Buscamos la frase del texto que habla de lo que se pregunta.",
           "¿Por qué? pregunta por la causa: lo que hace que algo pase."],
          [("«Empieza a llover y vuelven a casa.» ¿Por qué vuelven?", ["La causa: llueve."], "porque empieza a llover")],
          [("Contestar con lo que pensamos y no con el texto.", "La respuesta está en el texto."), ("Confundir ¿por qué? con ¿cuándo?", "Por qué pide una causa.")],
          [("¿Cómo leo mejor?", "Despacio, y volviendo atrás si no entiendo algo."), ("¿Qué pregunta ¿por qué??", "La causa de lo que pasa.")],
          lambda K: std5(K, [("Lee y contesta", [(K.F(cuento, True), 20)]), ("Otro texto", [(K.F(cuento, True), 20)]), ("Más textos", [(K.F(cuento, True), 20)])],
                         ["La respuesta está en el texto.", "¿Por qué? pregunta por la causa.", "¿Dónde? pregunta por un lugar.", "Si no entiendo, vuelvo a leer.",
                          "¿Cuándo? pregunta por un momento.", "Primero leemos todo el texto.", "¿Quién? pregunta por una persona o un animal."],
                         [("¿Por qué? pregunta por un lugar.", "Pregunta por la causa."), ("No hace falta leer el texto.", "La respuesta está en él."),
                          ("¿Dónde? pregunta por un momento.", "Pregunta por un lugar."), ("Leemos solo la pregunta.", "Leemos el texto y la pregunta."),
                          ("¿Cuándo? pregunta por una causa.", "Pregunta por un momento."), ("La respuesta siempre está en la primera palabra.", "Hay que buscarla en todo el texto.")],
                         "la comprensión")),
    ]
