# -*- coding: utf-8 -*-
"""
Spanish for English speakers: question makers.
Region: "la" (Latin-American Spanish, no vosotros: US pages) or "es" (Spain Spanish with vosotros: UK pages).
Call setup(region) before using the makers.
"""
import json, os, re
from fl_core import COMMON_GENDER, word_class, item, near, bank_maker, pairs_maker
import fl_es_vocab as VOC

HERE = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(HERE, "fl_data", "es_verbs.json"), encoding="utf-8"))
REG = "la"
PERS = [0, 1, 2, 3, 5]


def setup(region):
    global REG, PERS
    REG = region
    PERS = [0, 1, 2, 3, 4, 5] if region == "es" else [0, 1, 2, 3, 5]


def rg(s):
    """'Spain|LatAm' → the form for this region"""
    if "|" not in s:
        return s
    a, b = s.split("|", 1)
    return a if REG == "es" else b


def b(s):
    return "<b>%s</b>" % s


TNAME = {"pres": "present", "pret": "preterite", "imp": "imperfect", "fut": "future", "cond": "conditional", "subj": "present subjunctive",
         "perf": "present perfect", "plup": "pluperfect", "prog": "present progressive", "subj_imp": "imperfect subjunctive"}
PNAME = ["yo (I)", "tú (you, informal)", "él / ella / usted", "nosotros (we)", "vosotros (you all, Spain)", "ellos / ellas / ustedes"]
HABER = {"perf": ["he", "has", "ha", "hemos", "habéis", "han"], "plup": V["haber"]["imp"]}
ESTAR = V["estar"]["pres"]


def form(v, t, p):
    if t in ("perf", "plup"):
        return HABER[t][p] + " " + V[v]["pp"]
    if t == "prog":
        return ESTAR[p] + " " + V[v]["ger"]
    return V[v][t][p]


# subjects (person, Spanish, English)
SUBJ = [(0, "Yo", "I"), (1, "Tú", "you"), (2, "Ana", "Ana"), (2, "Mi hermano", "my brother"), (2, "Usted", "you (formal)"),
        (2, "El profesor", "the teacher"), (2, "Ella", "she"), (2, "Él", "he"), (3, "Nosotros", "we"), (3, "Mi familia y yo", "my family and I"),
        (4, "Vosotros", "you all"), (5, "Mis padres", "my parents"), (5, "Ellos", "they"), (5, "Ustedes", "you all"), (5, "Mis amigos", "my friends")]


def subj(R, p=None):
    c = [s for s in SUBJ if s[0] in PERS and (p is None or s[0] == p)]
    return R.choice(c)


# verb + complement that works in every tense (Spanish complement, English verb, English past, English complement)
FR = {
 "hablar": ("español", "speak", "spoke", "Spanish"), "estudiar": ("matemáticas", "study", "studied", "math"), "trabajar": ("en una tienda", "work", "worked", "in a store"),
 "escuchar": ("música", "listen", "listened", "to music"), "mirar": ("las estrellas", "look", "looked", "at the stars"), "comprar": ("pan", "buy", "bought", "bread"),
 "cocinar": ("la cena", "cook", "cooked", "dinner"), "bailar": ("en la fiesta", "dance", "danced", "at the party"), "cantar": ("en el coro", "sing", "sang", "in the choir"),
 "nadar": ("en el mar", "swim", "swam", "in the sea"), "viajar": ("a México", "travel", "traveled", "to Mexico"), "llamar": ("a la abuela", "call", "called", "grandma"),
 "llegar": ("tarde", "arrive", "arrived", "late"), "visitar": ("el museo", "visit", "visited", "the museum"), "ayudar": ("en casa", "help", "helped", "at home"),
 "esperar": ("el tren", "wait", "waited", "for the train"), "necesitar": ("ayuda", "need", "needed", "help"), "ganar": ("el partido", "win", "won", "the match"),
 "terminar": ("el proyecto", "finish", "finished", "the project"), "preparar": ("la comida", "prepare", "prepared", "the meal"), "limpiar": ("la cocina", "clean", "cleaned", "the kitchen"),
 "caminar": ("por el parque", "walk", "walked", "in the park"), "descansar": ("en el sofá", "rest", "rested", "on the sofa"), "desayunar": ("fruta", "have", "had", "fruit for breakfast"),
 "cenar": ("pescado", "have", "had", "fish for dinner"), "buscar": ("las llaves", "look", "looked", "for the keys"), "tocar": ("el piano", "play", "played", "the piano"),
 "pagar": ("la cuenta", "pay", "paid", "the bill"), "jugar": ("al fútbol", "play", "played", "soccer"), "empezar": ("la clase", "start", "started", "the lesson"),
 "almorzar": ("en la cafetería", "have", "had", "lunch in the cafeteria"), "pensar": ("mucho", "think", "thought", "a lot"), "cerrar": ("la puerta", "close", "closed", "the door"),
 "contar": ("un chiste", "tell", "told", "a joke"), "encontrar": ("una moneda", "find", "found", "a coin"), "recordar": ("la fecha", "remember", "remembered", "the date"),
 "comer": ("fruta", "eat", "ate", "fruit"), "beber": ("agua", "drink", "drank", "water"), "leer": ("un libro", "read", "read", "a book"),
 "aprender": ("inglés", "learn", "learned", "English"), "correr": ("en el parque", "run", "ran", "in the park"), "vender": ("fruta", "sell", "sold", "fruit"),
 "comprender": ("la lección", "understand", "understood", "the lesson"), "romper": ("un vaso", "break", "broke", "a glass"), "volver": ("a casa", "come", "came", "back home"),
 "querer": ("un helado", "want", "wanted", "an ice cream"), "entender": ("el problema", "understand", "understood", "the problem"), "perder": ("el autobús", "miss", "missed", "the bus"),
 "tener": ("un examen", "have", "had", "an exam"), "hacer": ("ejercicio", "do", "did", "exercise"), "poner": ("la mesa", "set", "set", "the table"),
 "saber": ("la respuesta", "know", "knew", "the answer"), "conocer": ("a Marta", "know", "knew", "Marta"), "ver": ("una película", "watch", "watched", "a movie"),
 "traer": ("la comida", "bring", "brought", "the food"), "ser": ("de Lima", "be", "was", "from Lima"), "estar": ("en casa", "be", "was", "at home"),
 "vivir": ("en una ciudad grande", "live", "lived", "in a big city"), "escribir": ("una carta", "write", "wrote", "a letter"), "abrir": ("la ventana", "open", "opened", "the window"),
 "recibir": ("un regalo", "receive", "received", "a present"), "subir": ("la montaña", "climb", "climbed", "the mountain"), "compartir": ("la pizza", "share", "shared", "the pizza"),
 "dormir": ("ocho horas", "sleep", "slept", "eight hours"), "pedir": ("una pizza", "order", "ordered", "a pizza"), "servir": ("la sopa", "serve", "served", "the soup"),
 "repetir": ("la pregunta", "repeat", "repeated", "the question"), "preferir": ("el té", "prefer", "preferred", "tea"), "seguir": ("las instrucciones", "follow", "followed", "the instructions"),
 "venir": ("a la fiesta", "come", "came", "to the party"), "salir": ("con amigos", "go", "went", "out with friends"), "decir": ("la verdad", "tell", "told", "the truth"),
 "ir": ("al cine", "go", "went", "to the movies"), "oír": ("un ruido", "hear", "heard", "a noise"), "conducir": ("despacio", "drive", "drove", "slowly"),
 "dar": ("un paseo", "go", "went", "for a walk"), "llevar": ("una chaqueta", "wear", "wore", "a jacket"), "sacar": ("buenas notas", "get", "got", "good grades"),
 "olvidar": ("el paraguas", "forget", "forgot", "the umbrella"), "enviar": ("un mensaje", "send", "sent", "a message"), "construir": ("una casa", "build", "built", "a house"),
 "elegir": ("un libro", "choose", "chose", "a book"), "proteger": ("la naturaleza", "protect", "protected", "nature"), "reciclar": ("el plástico", "recycle", "recycled", "plastic"),
 "ahorrar": ("dinero", "save", "saved", "money"), "lavar": ("los platos", "wash", "washed", "the dishes"), "mostrar": ("las fotos", "show", "showed", "the photos"),
 "creer": ("la historia", "believe", "believed", "the story"), "usar": ("el diccionario", "use", "used", "the dictionary"), "practicar": ("deporte", "do", "did", "sport"),
 "tomar": ("el autobús", "take", "took", "the bus"),
}
if True:  # Latin-American wording of two complements
    pass

REGULAR_AR = ["hablar", "estudiar", "trabajar", "escuchar", "mirar", "comprar", "cocinar", "bailar", "cantar", "nadar", "viajar", "llamar", "visitar",
              "ayudar", "esperar", "necesitar", "ganar", "terminar", "preparar", "limpiar", "caminar", "descansar", "desayunar", "cenar", "tomar",
              "usar", "lavar", "reciclar", "ahorrar", "olvidar"]
REGULAR_ER = ["comer", "beber", "aprender", "correr", "vender", "comprender", "romper", "creer", "leer"]
REGULAR_IR = ["vivir", "escribir", "abrir", "recibir", "subir", "compartir"]
STEM_IE = ["pensar", "cerrar", "empezar", "querer", "entender", "perder", "preferir"]
STEM_UE = ["dormir", "volver", "contar", "encontrar", "recordar", "almorzar", "jugar", "mostrar"]
STEM_I = ["pedir", "servir", "repetir", "seguir", "elegir"]
YO_IRR = ["tener", "hacer", "poner", "salir", "venir", "decir", "traer", "conocer", "saber", "ver", "dar", "conducir", "oír"]
VERY_IRR = ["ser", "estar", "ir"]
ALL = [v for v in FR]
PRET_IRR = ["tener", "hacer", "poner", "venir", "decir", "traer", "saber", "querer", "conducir", "estar", "ser", "ir", "dar", "ver", "leer", "oír",
            "construir", "creer", "pedir", "dormir", "servir", "repetir", "seguir", "elegir", "preferir"]
PRET_SPELL = ["buscar", "tocar", "sacar", "practicar", "llegar", "pagar", "jugar", "empezar", "almorzar"]
PP_IRR = ["hacer", "decir", "escribir", "abrir", "romper", "volver", "ver", "poner"]

MARK = {"pres": ["todos los días", "normalmente", "los lunes"], "pret": ["ayer", "la semana pasada", "el sábado pasado", "anoche"],
        "imp": ["antes", "cada verano", "entonces"], "fut": ["mañana", "el año que viene", "la próxima semana"],
        "cond": ["con más tiempo", "sin problema", "en ese caso"], "perf": ["hoy", "esta semana", "ya"], "plup": ["antes de la clase", "ya"],
        "prog": ["ahora mismo", "en este momento"]}


STATIVE = {"ser", "estar", "tener", "saber", "conocer", "querer", "preferir", "creer", "entender", "comprender", "recordar", "necesitar", "vivir"}


def comp(v, t="pres", p=0):
    c = FR[v][0]
    if v == "ser" and t in ("pret", "perf", "plup"):
        c = "puntuales" if p in (3, 4, 5) else "puntual"
    elif v == "ser" and t != "pres":
        c = "muy felices" if p in (3, 4, 5) else "muy feliz"
    return c


def _person_of(f, t, v):
    return [p for p in PERS if form(v, t, p) == f]


def conj_maker(verbs, tenses, mode="fill", show_tense=True, spelling_note=None):
    """fill: a sentence with a gap; choose the right form."""
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if v not in V or (t not in ("perf", "plup", "prog") and t not in V[v]):
            return None
        if t == "prog" and v in ("estar", "ser", "tener", "ir", "saber", "conocer", "querer", "poder", "deber", "creer", "necesitar", "preferir"):
            return None          # these verbs are not natural in the progressive
        p, s_es, s_en = subj(R)
        ans = form(v, t, p)
        if mode == "fill":
            mk_ = R.choice(MARK.get(t, [""])) if not (t == "pres" and v in STATIVE) else ""
            subj_l = s_es if s_es == "Ana" else s_es.lower()
            if mk_ == "ya":
                sent = "%s ya ____ %s." % (s_es, comp(v, t, p))
            elif mk_ and R.random() < 0.5:
                sent = "%s %s ____ %s." % (mk_[0].upper() + mk_[1:], subj_l, comp(v, t, p))
            else:
                sent = "%s ____ %s%s." % (s_es, comp(v, t, p), (" " + mk_) if mk_ else "")
            q = "Choose the correct %sform of %s: %s" % ((TNAME[t] + " ") if show_tense else "", b(v), b(sent))
        else:
            q = "What is the %s of %s for %s?" % (TNAME[t], b(v), b(s_es.lower() if s_es not in ("Ana", "Usted", "Mis padres", "El profesor", "Mi hermano", "Mis amigos", "Mi familia y yo") else s_es))
        wr = [form(v, t, x) for x in PERS if form(v, t, x) != ans]
        wr += [form(v, t2, p) for t2 in ("pres", "pret", "imp", "fut", "subj") if t2 != t and t2 in V[v]]
        if t in ("perf", "plup"):
            wr += [HABER[t][p] + " " + rg_wrong_pp(v), V["haber"]["pres" if t == "plup" else "imp"][p] + " " + V[v]["pp"], ESTAR[p] + " " + V[v]["pp"]]
        if t == "prog":
            wr += [ESTAR[p] + " " + V[v]["pp"], V["ser"]["pres"][p] + " " + V[v]["ger"], ESTAR[p] + " " + v]
        if v in V and t == "pret":
            wr += [_regular(v, "pret", p)]
        if t == "pres":
            wr += [_regular(v, "pres", p)]
        w = near(ans, wr, R)
        pn = PNAME[p].split(" (")[0]
        if s_es.lower() in ("yo", "tú", "nosotros", "vosotros", "ellos", "ella", "él", "usted", "ustedes"):
            e = "The %s of %s for %s is %s." % (TNAME[t], b(v), b(s_es.lower()), b(ans))
        else:
            e = "%s = %s, so the %s of %s is %s." % (s_es, pn, TNAME[t], b(v), b(ans))
        if spelling_note and v in spelling_note:
            e += " " + spelling_note[v]
        return item(q, ans, w, e)
    mk.size = len(verbs) * len(tenses) * len(PERS) * 6
    return mk


def rg_wrong_pp(v):
    stem, g = v[:-2], v[-2:]
    reg = stem + ("ado" if g == "ar" else "ido")
    return reg if reg != V[v]["pp"] else stem + ("ido" if g == "ar" else "ado")


def _regular(v, t, p):
    """what a learner would wrongly write by applying the regular pattern"""
    stem, g = v[:-2], v[-2:]
    if v == "ir":
        return None
    E = {"pres": {"ar": "o as a amos áis an", "er": "o es e emos éis en", "ir": "o es e imos ís en"},
         "pret": {"ar": "é aste ó amos asteis aron", "er": "í iste ió imos isteis ieron", "ir": "í iste ió imos isteis ieron"}}
    if g not in ("ar", "er", "ir") and v != "oír":
        return None
    if v == "oír":
        stem, g = "o", "ir"
    return stem + E[t][g].split()[p]


def tense_id_maker(verbs, tenses):
    """Which tense is this form?"""
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if t not in ("perf", "plup", "prog") and t not in V[v]:
            return None
        p = R.choice(PERS)
        f = form(v, t, p)
        same = [t2 for t2 in tenses + ["pres", "pret", "imp", "fut", "cond"] if t2 != t and (t2 in ("perf", "plup", "prog") or t2 in V[v])
                and any(form(v, t2, x) == f for x in PERS)]
        if same:
            return None
        names = [TNAME[x] for x in dict.fromkeys(["pres", "pret", "imp", "fut", "cond", "subj", "perf", "prog"]) if x != t]
        w = near(TNAME[t], names, R)
        q = "Which tense is %s (from %s)?" % (b(f), b(v))
        return item(q, TNAME[t], w, "%s is the %s of %s (%s)." % (b(f), TNAME[t], b(v), PNAME[p]), en=True)
    return mk


def person_id_maker(verbs, tenses):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if t not in ("perf", "plup", "prog") and t not in V[v]:
            return None
        p = R.choice(PERS)
        f = form(v, t, p)
        ps = _person_of(f, t, v)
        good = [s for s in SUBJ if s[0] in ps]
        bad = [s for s in SUBJ if s[0] in PERS and s[0] not in ps]
        if not good or len({s[0] for s in bad}) < 3:
            return None
        a = R.choice(good)
        seenp, w = set(), []
        for s in R.sample(bad, len(bad)):
            if s[0] not in seenp:
                seenp.add(s[0]); w.append(s[1])
        q = "Which subject goes with %s (%s of %s)?" % (b(f), TNAME[t], b(v))
        return item(q, a[1], w, "%s is the %s form for %s." % (b(f), PNAME[a[0]].split(" (")[0], b(a[1])))
    return mk


# ------------------------------------------------------------------ nouns, articles, adjectives
FEM_EL = {"agua", "aula"}


def nouns():
    out = []
    for key, (_, words, _) in VOC.THEMES.items():
        for es, en in words:
            es = rg(es)
            m = re.match(r"^(el|la|los|las) (\w+)$", es)
            if m and m.group(2) not in FEM_EL:
                out.append((m.group(1), m.group(2), en))
    return list(dict.fromkeys(out))


UN = {"el": "un", "la": "una", "los": "unos", "las": "unas"}


def a_an(en):
    return ("an " if en[:1].lower() in "aeio" or en.startswith(("um", "un")) and not en.startswith("uni") else "a ") + en


def article_maker(kind="def"):
    NS = [n for n in nouns() if n[0] in ("el", "la") and n[1] not in COMMON_GENDER and (kind == "def" or n[1] not in UNCOUNT)]
    def mk(R):
        art, n, en = R.choice(NS)
        en0 = en.replace("the ", "")
        if kind == "def":
            q = "Choose the correct article: %s (%s)" % (b("____ " + n), en)
            opts = ["el", "la", "los", "las"]
            ans = art
            e = "%s is %s, so it takes %s." % (b(n), "masculine" if art == "el" else "feminine", b(art))
        else:
            q = "Choose the correct article: %s (%s)" % (b("____ " + n), a_an(en0))
            opts = ["un", "una", "unos", "unas"]
            ans = UN[art]
            e = "%s is %s: %s." % (b(n), "masculine" if art == "el" else "feminine", b(ans + " " + n))
        return item(q, ans, [o for o in opts if o != ans], e)
    mk.size = 2 * len(NS)
    return mk


def gender_maker():
    NS = [n for n in nouns() if n[0] in ("el", "la") and n[1] not in COMMON_GENDER]
    def mk(R):
        art, n, en = R.choice(NS)
        g = "masculine" if art == "el" else "feminine"
        hint = ""
        if (art == "el" and n.endswith("a")) or (art == "la" and n.endswith("o")):
            hint = " It is an exception to the -o / -a rule."
        elif n.endswith(("ción", "sión", "dad", "tad")):
            hint = " Nouns ending in -ción, -sión, -dad and -tad are feminine."
        q = "Is %s (%s) masculine or feminine?" % (b(n), en)
        w = ["feminine" if g == "masculine" else "masculine", "both, it can change", "neither, it is neuter"]
        return item(q, g, w, "We say %s, so it is %s.%s" % (b(art + " " + n), g, hint), en=True)
    mk.size = len(NS)
    return mk


PL_IRR = {"examen": "exámenes", "joven": "jóvenes", "clóset": "clósets", "camping": "campings", "currículum": "currículums",
          "laptop": "laptops", "jersey": "jerséis"}
# nouns that are not counted: no "un / una" and no plural questions
UNCOUNT = {"fútbol", "baloncesto", "básquetbol", "tenis", "natación", "ciclismo", "atletismo", "equitación", "esquí", "computación", "informática",
           "música", "química", "física", "biología", "historia", "geografía", "inglés", "leche", "pan", "agua", "carne", "arroz", "pasta", "sal", "azúcar",
           "mantequilla", "café", "té", "zumo", "jugo", "queso", "jamón", "pollo", "pescado", "dinero", "equipaje", "extranjero", "primavera", "verano",
           "otoño", "invierno", "norte", "sur", "este", "oeste", "lluvia", "nieve", "viento", "sol", "trueno", "clima", "calor", "frío", "estrés", "ejercicio",
           "contaminación", "deforestación", "reciclaje", "sequía", "privacidad", "ciberacoso", "campo", "cielo", "temperatura", "gripe", "gripa", "tos", "fiebre",
           "pelo", "garganta", "tráfico", "energía", "electricidad", "basura", "plástico", "vidrio", "papel", "aire", "medio", "salud", "desempleo", "paro", "arte", "dibujo"}


def plural(n):
    if n in PL_IRR:
        return PL_IRR[n]
    if n.endswith("z"):
        return n[:-1] + "ces"
    if n[-1] in "aeiouéá":
        return n + "s"
    acc = {"ión": "iones", "ón": "ones", "án": "anes", "és": "eses", "ín": "ines"}
    for k, r in acc.items():
        if n.endswith(k):
            return n[: -len(k)] + r
    if n.endswith(("s", "x")) and not n.endswith(("és",)):
        return n if n[-2] not in "aeiou" or len(n) < 4 else n + "es"
    return n + "es"


def plural_maker():
    NS = [n for n in nouns() if n[0] in ("el", "la") and not n[1].endswith(("s", "x")) and n[1] not in ("bebé", "té", "café", "sofá", "menú", "jardín") and n[1] not in UNCOUNT]
    def mk(R):
        art, n, en = R.choice(NS)
        pl = ("los " if art == "el" else "las ") + plural(n)
        w = [("los " if art == "el" else "las ") + n + "s", ("los " if art == "el" else "las ") + n + "es",
             ("las " if art == "el" else "los ") + plural(n), art + " " + plural(n)]
        if n.endswith("z"):
            w.append(("los " if art == "el" else "las ") + n + "es")
        if n.endswith(("ión", "ón", "án", "és", "ín")):
            w.append(("los " if art == "el" else "las ") + n + "es")
        q = "What is the plural of %s (%s)?" % (b(art + " " + n), en)
        rule = ("a new accent keeps the stress in place" if n in ("examen", "joven") else "-y becomes -is" if n == "jersey" else
                "words from other languages just add -s" if n in PL_IRR else "add -s after a vowel" if n[-1] in "aeiouéá" else "change -z to -ces" if n.endswith("z") else
                "add -es and drop the written accent" if n.endswith(("ión", "ón", "án", "és", "ín")) else "add -es after a consonant")
        return item(q, pl, near(pl, w, R), "Plural: %s, and %s becomes %s: %s." % (rule, b(art), b("los" if art == "el" else "las"), b(pl)))
    mk.size = len(NS)
    return mk


ADJ = [("alto", "tall"), ("bajo", "short"), ("simpático", "nice"), ("divertido", "funny"), ("perezoso", "lazy"), ("tímido", "shy"),
       ("rubio", "blond"), ("moreno", "dark-haired"), ("delgado", "thin"), ("guapo", "good-looking"), ("nuevo", "new"), ("viejo", "old"),
       ("pequeño", "small"), ("bonito", "pretty"), ("caro", "expensive"), ("barato", "cheap"), ("rojo", "red"), ("blanco", "white"),
       ("negro", "black"), ("amarillo", "yellow"), ("cómodo", "comfortable"), ("limpio", "clean"), ("moderno", "modern"),
       ("inteligente", "intelligent"), ("grande", "big"), ("interesante", "interesting"), ("fácil", "easy"), ("difícil", "difficult"),
       ("azul", "blue"), ("verde", "green"), ("joven", "young"), ("trabajador", "hard-working"), ("hablador", "talkative"),
       ("español", "Spanish"), ("inglés", "English"), ("alemán", "German"), ("francés", "French")]
ADJ_NOUN = {"alto": ["chico", "chica", "edificio", "torre"], "bajo": ["chico", "chica", "árbol", "mesa"], "simpático": ["chico", "chica", "vecino", "profesora"],
            "divertido": ["chico", "chica", "libro", "película"], "perezoso": ["chico", "chica", "gato", "perra"], "tímido": ["chico", "chica", "niño", "niña"],
            "rubio": ["chico", "chica", "niño", "niña"], "moreno": ["chico", "chica", "hombre", "mujer"], "delgado": ["chico", "chica", "perro", "gata"],
            "guapo": ["chico", "chica", "actor", "actriz"], "nuevo": ["coche", "casa", "libro", "camisa"], "viejo": ["coche", "casa", "libro", "bicicleta"],
            "pequeño": ["perro", "casa", "jardín", "ciudad"], "bonito": ["vestido", "casa", "pueblo", "playa"], "caro": ["coche", "falda", "reloj", "camisa"],
            "barato": ["libro", "falda", "abrigo", "chaqueta"], "rojo": ["coche", "falda", "sombrero", "camisa"], "blanco": ["gato", "casa", "vestido", "camisa"],
            "negro": ["perro", "gata", "abrigo", "falda"], "amarillo": ["coche", "flor", "sombrero", "camiseta"], "cómodo": ["sofá", "silla", "zapato", "cama"],
            "limpio": ["suelo", "cocina", "baño", "mesa"], "moderno": ["edificio", "ciudad", "museo", "cocina"],
            "inteligente": ["chico", "chica", "perro", "profesora"], "grande": ["perro", "casa", "jardín", "ciudad"], "interesante": ["libro", "película", "museo", "clase"],
            "fácil": ["examen", "pregunta", "ejercicio", "lección"], "difícil": ["examen", "pregunta", "ejercicio", "lección"], "azul": ["coche", "falda", "cielo", "camisa"],
            "verde": ["árbol", "planta", "jardín", "camisa"], "joven": ["profesor", "profesora", "hombre", "mujer"], "trabajador": ["chico", "chica", "hombre", "mujer"],
            "hablador": ["chico", "chica", "niño", "niña"], "español": ["chico", "chica", "libro", "ciudad"], "inglés": ["chico", "chica", "libro", "ciudad"],
            "alemán": ["chico", "chica", "coche", "ciudad"], "francés": ["chico", "chica", "vino", "ciudad"]}
NG = {"chico": "m", "chica": "f", "edificio": "m", "torre": "f", "árbol": "m", "mesa": "f", "vecino": "m", "profesora": "f", "libro": "m", "película": "f",
      "gato": "m", "perra": "f", "niño": "m", "niña": "f", "hombre": "m", "mujer": "f", "perro": "m", "gata": "f", "actor": "m", "actriz": "f",
      "coche": "m", "casa": "f", "camisa": "f", "bicicleta": "f", "jardín": "m", "ciudad": "f", "vestido": "m", "pueblo": "m", "playa": "f",
      "falda": "f", "reloj": "m", "abrigo": "m", "chaqueta": "f", "sombrero": "m", "flor": "f", "camiseta": "f", "sofá": "m", "silla": "f",
      "zapato": "m", "cama": "f", "suelo": "m", "cocina": "f", "baño": "m", "museo": "m", "examen": "m", "pregunta": "f", "ejercicio": "m",
      "lección": "f", "cielo": "m", "planta": "f", "profesor": "m", "vino": "m"}


def adj_form(a, g, pl):
    acc = {"inglés": "ingles", "alemán": "aleman", "francés": "frances"}
    if a.endswith("o"):
        s = a if g == "m" else a[:-1] + "a"
    elif a in acc or a in ("español", "trabajador", "hablador"):
        base = acc.get(a, a)
        s = a if g == "m" else base + "a"
        if pl:
            return (base + "es") if g == "m" else base + "as"
    else:
        s = a
    if not pl:
        return s
    if s[-1] in "aeo":
        return s + "s"
    if s.endswith("z"):
        return s[:-1] + "ces"
    if s == "joven":
        return "jóvenes"
    if s.endswith("il"):
        return s + "es"
    return s + "es"


def noun_pl(n):
    if n == "actriz":
        return "actrices"
    if n == "lección":
        return "lecciones"
    if n == "examen":
        return "exámenes"
    if n == "jardín":
        return "jardines"
    return plural(n)


def adj_agree_maker():
    def mk(R):
        a, en = R.choice(ADJ)
        n = R.choice(ADJ_NOUN[a])
        g = NG[n]
        pl = R.random() < 0.5
        art = ("los" if g == "m" else "las") if pl else ("el" if g == "m" else "la")
        nn = noun_pl(n) if pl else n
        ans = adj_form(a, g, pl)
        opts = {adj_form(a, gg, pp) for gg in "mf" for pp in (False, True)}
        opts |= {a + "s", a[:-1] + "as" if a.endswith("o") else a + "a"}
        if n in ("chico", "chica", "niño", "niña", "hombre", "mujer", "vecino", "profesora", "profesor", "actor", "actriz", "perro", "perra", "gato", "gata"):
            sent = "%s %s %s ____." % (art.capitalize(), nn, "son" if pl else "es")
        else:
            sent = "%s %s %s ____." % (art.capitalize(), nn, "son" if pl else "es")
        q = "Choose the adjective that agrees (%s): %s" % (en, b(sent))
        why = "%s %s" % ("masculine" if g == "m" else "feminine", "plural" if pl else "singular")
        tail = ""
        if a.endswith("e") or a in ("azul", "verde", "fácil", "difícil", "joven", "gris"):
            tail = " Adjectives ending in -e or a consonant have one form for masculine and feminine."
        return item(q, ans, near(ans, list(opts), R), "%s is %s, so the adjective is %s.%s" % (b(nn), why, b(ans), tail))
    return mk


# ------------------------------------------------------------------ vocabulary
def vocab_makers(theme):
    title, words, phrases = VOC.THEMES[theme]
    W = [(rg(es), en) for es, en in words]
    P = [(rg(es), en) for es, en in phrases]
    m1 = pairs_maker(W, "What does %s mean?" % "<b>{t}</b>", "How do you say %s in Spanish?" % "“{g}”",
                     "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    m2 = pairs_maker(P, "What does %s mean?" % "<b>{t}</b>", "Which sentence means %s?" % "“{g}”",
                     "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    others = [(rg(es), en, k) for k, (_, ws, _) in VOC.THEMES.items() if k != theme for es, en in ws]

    NW = [x for x in W if word_class(x[0]) == "n"]   # nouns only: an adjective or a verb can fit many topics

    def odd(R):
        a = R.choice(NW)
        own = {x[0] for x in W}
        w = [x for x in others if x[0] not in own and word_class(x[0]) == "n"]
        w = R.sample(w, 30)
        tags = []
        out = []
        for x in w:
            if x[2] not in tags:
                tags.append(x[2]); out.append(x[0])
            if len(out) == 3:
                break
        q = "Which word belongs to the topic “%s”?" % title
        return item(q, a[0], out, "%s (%s) belongs to %s." % (b(a[0]), a[1], title))
    odd.size = len(W)
    return m1, m2, odd


def gender_theme_maker(theme):
    title, words, _ = VOC.THEMES[theme]
    NS = []
    for es, en in words:
        es = rg(es)
        m = re.match(r"^(el|la) (\w+)$", es)
        if m and m.group(2) not in FEM_EL and m.group(2) not in COMMON_GENDER:
            NS.append((m.group(1), m.group(2), en))
    def mk(R):
        art, n, en = R.choice(NS)
        q = "Which is correct for “%s”?" % en
        other = "la" if art == "el" else "el"
        ans = art + " " + n
        w = [other + " " + n, ("los " if art == "el" else "las ") + n, UN[other] + " " + n]
        return item(q, ans, w, "%s is %s: %s." % (b(n), "masculine" if art == "el" else "feminine", b(ans)))
    mk.size = len(NS)
    return mk
