# -*- coding: utf-8 -*-
"""Lengua castellana: generadores de preguntas（R = random.Random）。devuelven un item o None。"""
from es_sci import it, gq
from ela_common import item_cs
import es_common
import es_len_lex as L

ABC = list("abcdefghijklmnñopqrstuvwxyz")
VOCALES = "aeiou"
GIRLS = [n for n in es_common.GIRLS if len(n) <= 7][:20]
BOYS = [n for n in es_common.BOYS if len(n) <= 7][:20]
NAMES = GIRLS + BOYS


def w3(R, a, pool):
    w = sorted({x for x in pool if x != a})
    return R.sample(w, 3) if len(w) >= 3 else None


# ------------------------------------------------------------ abecedario
PAL1 = ["árbol", "abeja", "barco", "ballena", "casa", "coche", "dedo", "dado", "elefante", "escoba", "foca", "fresa", "gato", "globo",
        "helado", "hormiga", "isla", "iglú", "jirafa", "juguete", "kiwi", "león", "luna", "mesa", "mono", "nube", "nariz", "ñandú",
        "oso", "ojo", "pato", "pera", "queso", "ratón", "rana", "sol", "sapo", "tomate", "tren", "uva", "uña", "vaca", "vela",
        "wifi", "xilófono", "yate", "yoyó", "zapato", "zorro", "perro", "pelota", "libro", "lápiz", "mamá", "papá", "tortuga", "manzana",
        "caracol", "ventana", "cama", "bota", "pino", "loro", "gallina", "camión", "conejo", "dinosaurio", "estrella", "flor", "gorro"]


def abc_next(R):
    i = R.randrange(1, len(ABC) - 1)
    if R.random() < 0.5:
        a = ABC[i + 1]
        return it("¿Qué letra va justo después de la %s en el abecedario?" % gq(ABC[i]), a, w3(R, a, [ABC[i - 1], ABC[(i + 2) % 27], ABC[(i + 3) % 27], ABC[(i - 2) % 27]]),
                  "En el abecedario decimos: … %s, %s, %s …" % (ABC[i - 1], ABC[i], ABC[i + 1]))
    a = ABC[i - 1]
    return it("¿Qué letra va justo antes de la %s en el abecedario?" % gq(ABC[i]), a, w3(R, a, [ABC[i + 1], ABC[(i + 2) % 27], ABC[(i - 2) % 27], ABC[(i - 3) % 27]]),
              "En el abecedario decimos: … %s, %s, %s …" % (ABC[i - 1], ABC[i], ABC[i + 1]))


def first_letter(R):
    w = R.choice(PAL1)
    a = L.sin_tilde(w)[0]
    if a not in ABC:
        return None
    return it("¿Con qué letra empieza la palabra %s?" % gq(w), a, w3(R, a, [x for x in "abcdefglmnoprstvñ" if x != a]),
              "%s empieza por la letra %s." % (gq(w), a))


def vowel_count(R):
    w = R.choice([x for x in PAL1 if len(x) >= 3])
    n = sum(1 for c in L.sin_tilde(w) if c in VOCALES)
    vs = [c for c in L.sin_tilde(w) if c in VOCALES]
    return it("¿Cuántas vocales tiene la palabra %s?" % gq(w), str(n), w3(R, str(n), [str(x) for x in range(1, 6)]),
              "Las vocales de %s son: %s. Son %d." % (gq(w), ", ".join(vs), n))


def is_vowel(R):
    v = R.choice("aeiou")
    cs = R.sample(list("bcdfglmnprstvz"), 3)
    if R.random() < 0.5:
        return it("¿Qué letra es una vocal?", v, cs, "Las vocales son a, e, i, o, u. %s es una vocal." % gq(v))
    c = R.choice(list("bcdfglmnprstvz"))
    return it("¿Qué letra es una consonante?", c, R.sample([x for x in "aeiou"], 3), "Las vocales son a, e, i, o, u. %s es una consonante." % gq(c))


def alpha_first(R, n=4, same=False):
    pool = sorted({L.sin_tilde(w): w for w in PAL1}.values())
    for _ in range(40):
        if same:
            k = R.choice("bcmpt")
            cand = [w for w in pool if L.sin_tilde(w)[0] == k]
            if len(cand) < n:
                continue
            ws = R.sample(cand, n)
        else:
            ws = R.sample(pool, n)
            if len({L.sin_tilde(w)[0] for w in ws}) < n:
                continue
        key = lambda w: [ABC.index(c) if c in ABC else 0 for c in L.sin_tilde(w)]
        f = min(ws, key=key)
        tip = "Todas empiezan por la misma letra: miramos la segunda letra. " if same else "Miramos la primera letra de cada palabra. "
        return it("¿Qué palabra va primero en orden alfabético: %s?" % ", ".join(ws), f, [w for w in ws if w != f], tip + "%s va primero." % gq(f))
    return None


def alpha_last(R):
    pool = sorted({L.sin_tilde(w): w for w in PAL1}.values())
    for _ in range(40):
        ws = R.sample(pool, 4)
        if len({L.sin_tilde(w)[0] for w in ws}) < 4:
            continue
        key = lambda w: [ABC.index(c) if c in ABC else 0 for c in L.sin_tilde(w)]
        f = max(ws, key=key)
        return it("¿Qué palabra va la última en orden alfabético: %s?" % ", ".join(ws), f, [w for w in ws if w != f], "Miramos la primera letra de cada palabra. %s va la última." % gq(f))
    return None


# ------------------------------------------------------------ sílabas
SIL1 = ["casa", "mesa", "pato", "luna", "sapo", "gato", "foca", "bota", "pera", "mano", "rana", "vaca", "sol", "pan", "mar", "flor", "tren",
        "pelota", "zapato", "tomate", "camisa", "paloma", "conejo", "caracol", "ventana", "manzana", "tortuga", "gallina", "pájaro",
        "mariposa", "elefante", "chocolate", "bicicleta", "dinosaurio", "helado", "ratón", "camión", "limón", "dedo", "nube", "oso",
        "perro", "carro", "silla", "llave", "queso", "guitarra", "estrella", "lápiz", "árbol", "fresa", "libro", "plato", "globo",
        "princesa", "cocodrilo", "hipopótamo", "televisión", "caramelo", "muñeca", "piña", "uña", "cuchara", "teléfono", "jirafa",
        "abeja", "escoba", "plátano", "sandía", "lechuga", "calabaza", "mochila", "ardilla", "paraguas", "sombrero"]
NUM_W = ["una", "dos", "tres", "cuatro", "cinco", "seis"]


def _ok_syl(w):
    s = L.silabas(w)
    return 1 <= len(s) <= 6


def syl_count(R, words=None):
    w = R.choice([x for x in (words or SIL1) if _ok_syl(x)])
    s = L.silabas(w)
    n = len(s)
    return it("¿Cuántas sílabas tiene la palabra %s?" % gq(w), str(n), w3(R, str(n), [str(x) for x in range(1, 7)]),
              "%s se divide así: %s. Tiene %d sílaba%s." % (gq(w), " – ".join(s), n, "" if n == 1 else "s"))


def syl_split(R, words=None):
    w = R.choice([x for x in (words or SIL1) if len(L.silabas(x)) >= 2])
    s = L.silabas(w)
    a = "-".join(s)
    bad = set()
    for k in range(len(s) - 1):
        bad.add("-".join(s[:k] + [s[k] + s[k + 1]] + s[k + 2:]))          # dos sílabas juntas
        x, y = s[k], s[k + 1]
        if len(y) > 1:
            bad.add("-".join(s[:k] + [x + y[0], y[1:]] + s[k + 2:]))      # corte movido a la derecha
        if len(x) > 1:
            bad.add("-".join(s[:k] + [x[:-1], x[-1] + y] + s[k + 2:]))    # corte movido a la izquierda
    bad = {b for b in bad if b != a and all(any(c in "aeiouáéíóúy" for c in p) for p in b.split("-"))}
    bad = sorted(b for b in bad if b.count("-") >= 1)
    if len(bad) < 3:
        return None
    return it("¿Cómo se separa en sílabas la palabra %s?" % gq(w), a, R.sample(bad, 3), "Se separa así: %s." % a)


def syl_first(R, words=None):
    w = R.choice([x for x in (words or SIL1) if len(L.silabas(x)) >= 2])
    s = L.silabas(w)
    last = R.random() < 0.5
    a = s[-1] if last else s[0]
    pool = [x for y in SIL1 if y != w for x in (L.silabas(y)[-1:] if last else L.silabas(y)[:1])]
    pool += s
    return it("¿Cuál es la %s sílaba de %s?" % ("última" if last else "primera", gq(w)), a, w3(R, a, pool),
              "%s: %s. La %s sílaba es %s." % (gq(w), " – ".join(s), "última" if last else "primera", gq(a)))


# ------------------------------------------------------------ acentuación
TILDES = ["camión", "canción", "ratón", "limón", "café", "sofá", "mamá", "papá", "jamás", "también", "francés", "inglés", "algodón", "jabón",
          "balón", "corazón", "avión", "melón", "colibrí", "menú", "bebé", "maní", "rubí", "acción", "razón", "compás", "anís", "autobús",
          "árbol", "lápiz", "fácil", "difícil", "útil", "débil", "azúcar", "cárcel", "césped", "fútbol", "móvil", "ángel", "túnel", "mármol",
          "cráter", "álbum", "tórax", "carácter", "dólar", "néctar", "réptil",
          "pájaro", "teléfono", "música", "lámpara", "brújula", "sábado", "miércoles", "plátano", "médico", "rápido", "número", "página",
          "murciélago", "árboles", "pirámide", "triángulo", "último", "cómico", "océano", "fósforo", "exámenes", "jóvenes", "máquina", "pétalo"]
SINTILDE = ["reloj", "ciudad", "pared", "comer", "papel", "feliz", "nariz", "verdad", "señor", "amor", "calor", "jugar", "azul", "animal",
            "casa", "mesa", "perro", "zapato", "ventana", "joven", "examen", "lunes", "martes", "virus", "crisis", "tesis", "origen", "imagen",
            "camino", "carta", "libro", "silla", "pelota", "escuela", "amigo", "ratones", "canciones", "relojes", "ciudades",
            "mano", "flores", "colores", "corazones", "salud", "pintor", "cantar", "beber", "vivir", "fusil", "farol", "atril", "reptil"]
TILDES = [w for w in TILDES if w != "réptil"]


def _rule(w):
    c = L.clase(w)
    f = L.sin_tilde(w)[-1]
    if c == "aguda":
        return "es aguda y termina en %s" % ("vocal" if f in "aeiou" else gq(f))
    if c == "llana":
        return "es llana y termina en %s" % ("vocal" if f in "aeiou" else gq(f))
    return "es %s, y todas las %s llevan tilde" % (c, c + "s")


def check_tilde_lists():
    for w in TILDES:
        assert L.lleva_tilde_por_regla(w), w
    for w in SINTILDE:
        assert not L.lleva_tilde_por_regla(w), w


def tonic_syl(R, words=None):
    w = R.choice(words or (TILDES + SINTILDE))
    s = L.silabas(w)
    if len(s) < 2:
        return None
    t = L.tonica(w)
    a = s[t]
    pool = [x for i, x in enumerate(s) if i != t]
    pool += [x for y in SIL1 for x in L.silabas(y)[:1]]
    return it("¿Cuál es la sílaba tónica de %s?" % gq(w), a, w3(R, a, pool),
              "%s: %s. La sílaba que suena más fuerte es %s." % (gq(w), " – ".join(s), gq(a)))


def classify(R, words=None):
    w = R.choice(words or (TILDES + SINTILDE))
    c = L.clase(w)
    if c == "monosílaba":
        return None
    s = L.silabas(w)
    opts = ["aguda", "llana", "esdrújula", "sobresdrújula" if R.random() < 0.5 else "monosílaba"]
    return it("La palabra %s, ¿es aguda, llana o esdrújula?" % gq(w), c, [x for x in opts if x != c][:3],
              "%s: %s. La tónica es %s, así que es %s." % (gq(w), " – ".join(s), gq(s[L.tonica(w)]), c))


def needs_tilde(R):
    w = R.choice(TILDES + SINTILDE)
    b = L.sin_tilde(w)
    if b == w:
        cands = [x for x in L.faltas(w, "tilde")]
        if len(cands) < 3:
            return None
        return it("¿Cuál está bien escrita?", w, R.sample(cands, 3), "%s no lleva tilde: %s." % (gq(w), _rule(w)))
    cands = L.faltas(w, "tilde")
    if len(cands) < 3:
        return None
    return it("¿Cuál está bien escrita?", w, R.sample(cands, 3), "%s lleva tilde: %s." % (gq(w), _rule(w)))


def why_tilde(R):
    w = R.choice(TILDES + SINTILDE)
    c = L.clase(w)
    has = L.lleva_tilde_por_regla(w)
    a = ("Sí, porque " if has else "No, porque ") + _rule(w)
    f = L.sin_tilde(w)[-1]
    fin = "vocal" if f in "aeiou" else gq(f)
    wrong = []
    for cc in ("aguda", "llana", "esdrújula"):
        for hh in (True, False):
            if cc == c and hh == has:
                continue
            if cc == "esdrújula":
                if not hh:
                    continue
                wrong.append("Sí, porque es esdrújula, y todas las esdrújulas llevan tilde")
            else:
                wrong.append(("Sí, porque " if hh else "No, porque ") + "es %s y termina en %s" % (cc, fin))
    wrong = [x for x in dict.fromkeys(wrong) if x != a]
    if len(wrong) < 3:
        return None
    return it("¿Lleva tilde la palabra %s?" % L.sin_tilde(w).join(["«", "»"]), a, R.sample(wrong, 3),
              "Se escribe %s (%s): %s." % (gq(w), " – ".join(L.silabas(w)), _rule(w)))


# ------------------------------------------------------------ ortografía: ¿cuál está bien escrita?
def spell(R, words, kinds, why):
    """words: lista; why(w) → explicación"""
    def mk(R=R):
        w = R.choice(words)
        f = L.faltas(w, kinds)
        if len(f) < 3:
            f = f + [x for x in L.faltas(w) if x not in f]
        if len(f) < 3:
            return None
        return it("¿Qué palabra está bien escrita?", w, R.sample(f[:5], 3), why(w))
    return mk


def spell_gap(R, words, a_, b_, why, label=None):
    """palabras con hueco: ca_allo → b / v（opciones: las dos letras y dos palabras）"""
    w = R.choice(words)
    i = w.find(a_)
    if i < 0:
        return None
    gap = w[:i] + "_" + w[i + len(a_):]
    q = "¿Qué falta en %s?" % gq(gap)
    a = a_
    wr = [b_] + [x for x in (label or []) if x not in (a_, b_)]
    if len(wr) < 3:
        return None
    return it(q, a, wr[:3], why(w))


# ------------------------------------------------------------ conjugación
def conj_q(R, verbs, tiempos, ask_tense=False):
    v = R.choice(verbs)
    t = R.choice(tiempos)
    p = R.randrange(6)
    a = L.conj(v, t, p)
    if not a:
        return None
    if ask_tense:
        wr = [x for x in ["presente", "pretérito perfecto simple", "pretérito imperfecto", "futuro simple", "condicional simple",
                          "pretérito perfecto compuesto", "pretérito pluscuamperfecto", "presente de subjuntivo"] if x != t]
        forms = {L.conj(v, x, p) for x in wr}
        wr = [x for x in wr if L.conj(v, x, p) != a]
        return it("¿En qué tiempo está la forma %s (verbo %s)?" % (gq(a), gq(v)), t, R.sample(wr, 3), "%s es el %s de %s (%s)." % (gq(a), t, gq(v), L.PERS[p]))
    wr = set()
    for x in L.TIEMPOS_S + L.TIEMPOS_C:
        f = L.conj(v, x, p)
        if f and f != a and (x in tiempos or len(wr) < 2):
            wr.add(f)
    for q_ in range(6):
        f = L.conj(v, t, q_)
        if f and f != a:
            wr.add(f)
    wr = sorted(wr)
    if len(wr) < 3:
        return None
    return it("Completa con el verbo %s en %s: %s ___." % (gq(v), t, L.PERS[p].split(" / ")[R.randrange(len(L.PERS[p].split(" / ")))]),
              a, R.sample(wr, 3), "%s de %s, %s: %s." % (t.capitalize(), gq(v), L.PERS[p], a))


def person_q(R, verbs, tiempos):
    v = R.choice(verbs)
    t = R.choice(tiempos)
    p = R.randrange(6)
    a = L.conj(v, t, p)
    same = [q_ for q_ in range(6) if L.conj(v, t, q_) == a]
    if len(same) > 1:
        return None
    wr = [L.PERS_N[q_] for q_ in range(6) if q_ != p]
    return it("¿En qué persona está %s?" % gq(a), L.PERS_N[p], R.sample(wr, 3), "%s va con %s: es la %s." % (gq(a), L.PERS[p], L.PERS_N[p]))


def inf_q(R, verbs):
    v = R.choice(verbs)
    t = R.choice(L.TIEMPOS_S[:4])
    p = R.randrange(6)
    a_form = L.conj(v, t, p)
    g = L.grupo(v)
    a = {"ar": "primera conjugación (-ar)", "er": "segunda conjugación (-er)", "ir": "tercera conjugación (-ir)"}[g]
    wr = [x for x in ["primera conjugación (-ar)", "segunda conjugación (-er)", "tercera conjugación (-ir)", "no es un verbo"] if x != a]
    return it("¿De qué conjugación es la forma %s?" % gq(a_form), a, wr, "%s es una forma de %s, que termina en %s." % (gq(a_form), gq(v), gq("-" + g)))


# ------------------------------------------------------------ plural
NOUNS = ["mesa", "casa", "perro", "libro", "flor", "árbol", "lápiz", "pez", "luz", "camión", "ratón", "reloj", "pared", "papel", "canción",
         "nariz", "examen", "joven", "inglés", "mar", "sol", "tren", "avión", "botón", "jardín", "color", "animal", "ciudad", "rey", "ley",
         "voz", "cruz", "sofá", "menú", "imagen", "lunes", "virus", "paraguas", "crisis", "señor", "pantalón", "autobús", "compás", "cartel",
         "nube", "silla", "gato", "zapato", "camisa", "llave", "balón", "melón", "limón", "corazón", "caracol", "farol", "mantel", "túnel",
         "dolor", "motor", "hospital", "lección", "estación", "nuez", "disfraz", "antifaz", "café", "bebé", "mamá", "papá", "martes", "tórax"]


def plural_q(R):
    n = R.choice(NOUNS)
    a = L.plural(n)
    base = L.sin_tilde(n)
    wr = {n + "s", n + "es", base + "es", base + "s", n}
    wr.discard(a)
    if a == n:
        wr = {n + "s", n + "es", n[:-1] + "ses"}
        e = "%s no cambia en plural: el %s, los %s." % (gq(n), n, n)
    elif n.endswith("z"):
        e = "Las palabras que terminan en z cambian la z por c y añaden -es: %s → %s." % (n, a)
    elif n[-1] in "aeiou":
        e = "Si termina en vocal, se añade -s: %s → %s." % (n, a)
    else:
        e = "Si termina en consonante, se añade -es: %s → %s." % (n, a)
        if L.sin_tilde(n) != n and L.sin_tilde(a) == a:
            e += " En plural pierde la tilde: %s es llana y termina en -s." % a
        elif L.sin_tilde(a) != a:
            e += " %s es %s y lleva tilde." % (a.capitalize(), L.clase(a))
    wr = sorted(x for x in wr if x != a and not x.endswith("ss"))
    if len(wr) < 3:
        return None
    if R.random() < 0.4 and a != n:
        sw = {a[:-1], a[:-2], L.sin_tilde(a[:-2]) if a.endswith("es") else a + "s", a}
        sw = sorted(x for x in sw if x != n and x)
        if len(sw) >= 3:
            return it("¿Cuál es el singular de %s?" % gq(a), n, R.sample(sw, 3), e)
    return it("¿Cuál es el plural de %s?" % gq(n), a, R.sample(wr, 3), e)


def spell_bad(R, words, kinds, why):
    """¿Qué palabra está MAL escrita? (una falta entre tres palabras bien escritas)"""
    def mk(R=R):
        w = R.choice(words)
        f = L.faltas(w, kinds)
        if not f:
            return None
        bad = R.choice(f[:2])
        ok = R.sample([x for x in words if x != w], 3)
        return it("¿Qué palabra está mal escrita?", bad, ok, "Se escribe %s. %s" % (gq(w), why(w)))
    return mk


def spell_pair(R, words, kinds, why):
    """los dos tipos de pregunta en un solo generador"""
    a, b = spell(R, words, kinds, why), spell_bad(R, words, kinds, why)

    def mk(R=R):
        return a() if R.random() < 0.5 else b()
    return mk
