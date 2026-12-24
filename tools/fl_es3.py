# -*- coding: utf-8 -*-
"""Spanish for English speakers: grammar makers (part 3)."""
import re
from fl_core import item, near, bank_maker
import fl_es as S
from fl_es import V, b, rg, form, subj, PNAME, TNAME
from fl_es2 import low, num_words


def cap(s):
    return s[0].upper() + s[1:]


# ------------------------------------------------------------------ reflexive verbs
RP = ["me", "te", "se", "nos", "os", "se"]
REFL = [("levantar", "levantarse", "a las siete", "get up"), ("duchar", "ducharse", "por la mañana", "take a shower"),
        ("lavar", "lavarse", "los dientes", "brush (your) teeth"), ("acostar", "acostarse", "a las diez", "go to bed"),
        ("vestir", "vestirse", "rápido", "get dressed"), ("despertar", "despertarse", "temprano", "wake up"),
        ("sentir", "sentirse", "bien", "feel"), ("llamar", "llamarse", "", "be called")]


def refl_maker(tenses=("pres",)):
    rows = [r for r in REFL if r[0] != "llamar"]
    def mk(R):
        v, inf, c, en = R.choice(rows)
        t = R.choice(tenses)
        p, s_es, _ = subj(R)
        f = form(v, t, p)
        ans = RP[p] + " " + f
        mark = {"pres": "", "pret": "Ayer ", "imp": "Antes ", "fut": "Mañana "}[t]
        sent = "%s%s ____ %s." % (mark, low(s_es) if mark else s_es, c)
        wr = [f, RP[(p + 2) % 6 if (p + 2) % 6 != 4 or S.REG == "es" else 2] + " " + f, RP[p] + " " + form(v, t, 2 if p != 2 else 0),
              "se " + form(v, t, p) if p not in (2, 5) else "me " + f, RP[p] + " " + inf[:-2]]
        tn = " (%s)" % TNAME[t] if t != "pres" else ""
        q = "Complete with %s%s: %s" % (b(inf), tn, b(cap(sent)))
        return item(q, ans, near(ans, wr, R), "%s is reflexive: %s goes before the verb: %s." % (b(inf), b(RP[p]), b(cap(sent.replace("____", ans)))))
    return mk


ROUTINE = [("Me despierto a las siete.", "I wake up at seven."), ("Me levanto temprano.", "I get up early."), ("Me ducho por la mañana.", "I shower in the morning."),
           ("Me visto en mi dormitorio.", "I get dressed in my bedroom."), ("Desayuno a las siete y media.", "I have breakfast at half past seven."),
           ("Me lavo los dientes.", "I brush my teeth."), ("Salgo de casa a las ocho.", "I leave home at eight."), ("Vuelvo a casa a las cuatro.", "I come home at four."),
           ("Hago los deberes.|Hago la tarea.", "I do my homework."), ("Ceno con mi familia.", "I have dinner with my family."), ("Me acuesto a las diez.", "I go to bed at ten."),
           ("Me relajo viendo la tele.", "I relax watching TV."), ("Me peino antes de salir.", "I comb my hair before going out."), ("Me pongo el uniforme.", "I put on my uniform.")]


# ------------------------------------------------------------------ gerund, participles
def gerund_maker():
    verbs = [v for v in S.FR if v not in ("ser", "estar", "poder")]
    def mk(R):
        v = R.choice(verbs)
        g = V[v]["ger"]
        stem, e = v[:-2], v[-2:]
        reg = stem + ("ando" if e == "ar" else "iendo")
        wr = [reg if reg != g else stem + ("iendo" if e == "ar" else "ando"), V[v]["pp"], v[:-1] + "ndo", g[:-4] + "ado" if g.endswith("ando") else stem + "ido"]
        why = " (irregular)" if g != reg else ""
        return item("What is the gerund (-ing form) of %s?" % b(v), g, near(g, wr, R), "%s → %s%s." % (b(v), b(g), why))
    return mk


def participle_maker(irregular_only=False):
    verbs = [v for v in S.FR if v not in ("ser", "estar")]
    irr = [v for v in verbs if V[v]["pp"] != v[:-2] + ("ado" if v.endswith("ar") else "ido")]
    def mk(R):
        v = R.choice(irr if irregular_only or R.random() < 0.5 else verbs)
        pp = V[v]["pp"]
        stem, e = v[:-2], v[-2:]
        reg = stem + ("ado" if e == "ar" else "ido")
        wr = [reg if reg != pp else stem + ("ido" if e == "ar" else "ado"), V[v]["ger"], stem + "to", stem + ("ado" if e != "ar" else "iado")]
        return item("What is the past participle of %s?" % b(v), pp, near(pp, wr, R), "%s → %s%s." % (b(v), b(pp), " (irregular)" if pp != reg else ""))
    return mk


# ------------------------------------------------------------------ object pronouns
DO_OBJ = [("el pan", "m", 0), ("la leche", "f", 0), ("los zapatos", "m", 1), ("las fresas", "f", 1), ("el libro", "m", 0), ("la camiseta", "f", 0),
          ("los deberes", "m", 1), ("las llaves", "f", 1), ("el regalo", "m", 0), ("la película", "f", 0), ("los platos", "m", 1), ("las fotos", "f", 1),
          ("el coche", "m", 0), ("la ventana", "f", 0), ("los billetes", "m", 1), ("las gafas", "f", 1), ("a Pedro", "m", 0), ("a María", "f", 0),
          ("a mis abuelos", "m", 1), ("a mis primas", "f", 1)]
DO_VERB = {"el pan": "comprar", "la leche": "beber", "los zapatos": "buscar", "las fresas": "comer", "el libro": "leer", "la camiseta": "llevar",
           "los deberes": "terminar", "las llaves": "buscar", "el regalo": "abrir", "la película": "ver", "los platos": "lavar", "las fotos": "mostrar",
           "el coche": "lavar", "la ventana": "cerrar", "los billetes": "comprar", "las gafas": "buscar", "a Pedro": "llamar", "a María": "ver",
           "a mis abuelos": "visitar", "a mis primas": "ayudar"}
DOP = {("m", 0): "lo", ("f", 0): "la", ("m", 1): "los", ("f", 1): "las"}


def do_maker():
    rows = [r for r in DO_OBJ if not (r[0] in ("los deberes", "las gafas", "el coche", "los billetes") and S.REG == "la")]
    def mk(R):
        o, g, pl = R.choice(rows)
        v = DO_VERB[o]
        p = R.choice([0, 3])
        f = form(v, "pres", p)
        ans = DOP[(g, pl)]
        sent = "%s %s %s. → ____ %s." % (cap(f), o, R.choice(["hoy", "ahora", "siempre"]), f)
        wr = [x for x in ("lo", "la", "los", "las", "le", "les") if x != ans and not (o in ("a Pedro", "a mis abuelos") and x in ("le", "les"))]   # leísmo de persona is accepted
        q = "Replace the object with a pronoun: %s" % b(sent)
        return item(q, cap(ans), [cap(w) for w in near(ans, wr, R)], "%s is %s %s, so the direct object pronoun is %s." % (b(o), "masculine" if g == "m" else "feminine",
                                                                                                                          "plural" if pl else "singular", b(ans)))
    return mk


IO_TO = [("a mí", "me", 0), ("a ti", "te", 1), ("a mi madre", "le", 2), ("a mi profesor", "le", 2), ("a nosotros", "nos", 3), ("a vosotros", "os", 4),
         ("a mis padres", "les", 5), ("a mis amigas", "les", 5)]
IO_V = [("dar", "un regalo"), ("enviar", "un mensaje"), ("escribir", "una carta"), ("comprar", "un libro"), ("mostrar", "las fotos"),
        ("contar", "un secreto"), ("decir", "la verdad"), ("traer", "la comida"), ("pedir", "ayuda"), ("servir", "la sopa")]


def io_maker():
    tos = [x for x in IO_TO if x[2] in S.PERS]
    def mk(R):
        to, pr, tp = R.choice(tos)
        v, o = R.choice(IO_V)
        p = R.choice([q for q in (0, 2, 3, 5) if q != tp and not (q == 0 and tp == 3) and not (q == 3 and tp == 0)])
        f = form(v, "pres", p)
        s_es = {0: "Yo", 2: "Ana", 3: "Nosotros", 5: "Ellos"}[p]
        sent = "%s ____ %s %s %s." % (s_es, f, o, to)
        wr = [x for x in ("me", "te", "le", "nos", "les", "lo", "la", "se") if x != pr and (x != "os" or S.REG == "es")]
        return item("Complete with the indirect object pronoun: %s" % b(sent), pr, near(pr, wr, R),
                    "%s → %s. Spanish usually keeps both: %s." % (b(to), b(pr), b(sent.replace("____", pr))))
    return mk


def double_maker():
    def mk(R):
        to, pr, tp = R.choice([x for x in IO_TO if x[2] in S.PERS])
        o, g, pl = R.choice([r for r in DO_OBJ if not r[0].startswith("a ") and r[0] not in ("la película", "la ventana", "el coche", "los deberes")])
        v = R.choice(["dar", "enviar", "comprar", "mostrar", "traer"])
        p = R.choice([q for q in (0, 3, 5) if q != tp and not (q == 0 and tp == 3) and not (q == 3 and tp == 0)])
        f = form(v, "pres", p)
        d = DOP[(g, pl)]
        i = "se" if pr in ("le", "les") else pr
        ans = i + " " + d
        sent = "%s %s %s %s. → ____ %s." % (cap(pr), f, o, to, f)
        wr = [pr + " " + d, d + " " + i, i + " " + ("la" if d == "lo" else "lo" if d == "la" else "las" if d == "los" else "los"), "se le", pr + " " + i]
        why = " Le / les become <b>se</b> before lo, la, los, las." if pr in ("le", "les") else ""
        return item("Replace both objects with pronouns: %s" % b(sent), cap(ans), [cap(w) for w in near(ans, wr, R)],
                    "Indirect pronoun first, then direct: %s.%s" % (b(ans), why))
    return mk


# ------------------------------------------------------------------ comparatives
PEOPLE = [("Ana", "f"), ("Pedro", "m"), ("Lucía", "f"), ("Carlos", "m"), ("Marta", "f"), ("Diego", "m"), ("mi hermana", "f"), ("mi primo", "m")]
CMP = [("alto", "taller", "tall"), ("bajo", "shorter", "short"), ("simpático", "nicer", "nice"), ("divertido", "funnier", "funny"),
       ("perezoso", "lazier", "lazy"), ("tímido", "shyer", "shy"), ("inteligente", "more intelligent", "intelligent"),
       ("trabajador", "more hard-working", "hard-working"), ("hablador", "more talkative", "talkative"), ("deportista", "sportier", "sporty")]


def compar_maker():
    def mk(R):
        (a, ga), (c, gc) = R.sample(PEOPLE, 2)
        adj, cmp_en, base_en = R.choice(CMP)
        f = S.adj_form(adj, ga, False) if adj != "deportista" else "deportista"
        kind = R.choice(["more", "less", "as"])
        ans = {"more": "más … que", "less": "menos … que", "as": "tan … como"}[kind]
        en = {"more": "%s than" % cmp_en, "less": "less %s than" % base_en, "as": "as %s as" % base_en}[kind]
        sent = "%s es ____ %s ____ %s." % (cap(a), f, c)
        wr = [x for x in ("más … que", "menos … que", "tan … como", "más … de", "tan … que", "más … como") if x != ans]
        return item("Complete (“%s”): %s" % (en, b(sent)), ans, near(ans, wr, R), "“%s” = %s: %s." % (en, b(ans), b(sent.replace("____", ans.split(" … ")[0], 1).replace("____", ans.split(" … ")[1], 1))))
    return mk


IRR_CMP = [("Este libro es ____ que la película.", "mejor", ["más bueno", "más mejor", "bueno"], "better"),
           ("El tiempo hoy es ____ que ayer.", "peor", ["más malo", "más peor", "malo"], "worse"),
           ("Mi hermana es ____ que yo.", "mayor", ["más mayor", "mayora", "grande"], "older"),
           ("Mi primo es ____ que yo.", "menor", ["más menor", "más joven de", "pequeño"], "younger"),
           ("Juego al tenis ____ que mi padre.", "mejor", ["más bien", "más mejor", "bueno"], "better"),
           ("Canto ____ que mi hermano.", "peor", ["más mal", "más peor", "malo"], "worse"),
           ("Es ____ estudiar ahora.", "mejor", ["más bueno", "bien", "más mejor"], "better"),
           ("Este restaurante es ____ que el otro.", "peor", ["más malo", "más peor", "mal"], "worse"),
           ("Mis abuelos son ____ que mis padres.", "mayores", ["más mayores", "mayor", "más viejos de"], "older"),
           ("Mis hermanos son ____ que yo.", "menores", ["más menores", "menor", "más jóvenes de"], "younger")]


def superl_maker():
    places = [("la clase", "the class"), ("la familia", "the family"), ("el equipo", "the team"), ("el colegio", "the school"), ("el grupo", "the group")]
    def mk(R):
        (a, g) = R.choice(PEOPLE)
        adj, cmp_en, base_en = R.choice(CMP)
        f = S.adj_form(adj, g, False) if adj != "deportista" else "deportista"
        pl, pen = R.choice(places)
        if pl == "el colegio" and S.REG == "la":
            pl, pen = "la escuela", "the school"
        art = "la" if g == "f" else "el"
        noun = "chica" if g == "f" else "chico"
        ans = "%s %s más %s de" % (art, noun, f)
        sent = "%s es ____ %s." % (cap(a), pl)
        sup_en = cmp_en.replace("more ", "most ").replace("er", "est") if not cmp_en.startswith("more") else cmp_en.replace("more", "most")
        sup_en = {"taller": "tallest", "shorter": "shortest", "nicer": "nicest", "funnier": "funniest", "lazier": "laziest", "shyer": "shyest",
                  "sportier": "sportiest"}.get(cmp_en, sup_en)
        wr = ["%s %s más %s que" % (art, noun, f), "%s %s más %s en" % (art, noun, f), "%s %s %s más de" % (art, noun, f), "%s más %s %s de" % (art, f, noun)]
        return item("Complete (“the %s … in”): %s" % (sup_en, b(sent)), ans, near(ans, wr, R),
                    "Superlative = el / la + noun + más + adjective + %s (not “en”): %s." % (b("de"), b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ preterite vs imperfect
PI = [  # sentence with ____, verb, person, tense, reason
    ("Ayer ____ (comer) en un restaurante.", "comer", 0, "pret", "a single finished action (ayer)"),
    ("De niño, siempre ____ (jugar) en el parque.", "jugar", 0, "imp", "a habit in the past (siempre, de niño)"),
    ("El sábado pasado mis amigos ____ (ir) a la playa.", "ir", 5, "pret", "a finished event at a specific time"),
    ("Cuando era pequeña, mi abuela ____ (vivir) en el campo.", "vivir", 2, "imp", "background in the past"),
    ("Era verano: ____ (hacer) sol y los niños jugaban.", "hacer", 2, "imp", "a description of the weather in the past"),
    ("Mientras yo ____ (leer), sonó el teléfono.", "leer", 0, "imp", "an action in progress that was interrupted"),
    ("Mientras yo leía, el teléfono ____ (sonar).", "sonar", 2, "pret", "the action that interrupted"),
    ("En 2010 nosotros ____ (viajar) a Perú.", "viajar", 3, "pret", "a finished event at a specific time"),
    ("Todos los veranos ____ (ir, nosotros) a la costa.", "ir", 3, "imp", "a repeated action in the past"),
    ("Anoche ____ (ver, yo) una película.", "ver", 0, "pret", "a single finished action (anoche)"),
    ("Mi casa ____ (ser) grande y tenía un jardín.", "ser", 2, "imp", "a description in the past"),
    ("De repente, el perro ____ (salir) corriendo.", "salir", 2, "pret", "a sudden action (de repente)"),
    ("Cuando tenía diez años, ____ (tocar, yo) el piano.", "tocar", 0, "imp", "a habit at that age"),
    ("La semana pasada ____ (escribir, tú) un correo a la profesora.", "escribir", 1, "pret", "a finished action last week"),
    ("Antes mis padres ____ (trabajar) en un banco.", "trabajar", 5, "imp", "how things used to be"),
    ("El año pasado ____ (aprender, yo) a nadar.", "aprender", 0, "pret", "a completed achievement"),
    ("Mi abuelo ____ (tener) el pelo negro de joven.", "tener", 2, "imp", "a description in the past"),
    ("Ayer ____ (tener, yo) un examen.", "tener", 0, "pret", "a single event yesterday"),
    ("Cuando llegué, mis hermanos ____ (dormir).", "dormir", 5, "imp", "what was going on at that moment"),
    ("Cuando sonó la alarma, me ____ (levantar).", "levantar", 0, "pret", "an action that followed another"),
    ("En aquella época ____ (desayunar, nosotros) cereales.", "desayunar", 3, "imp", "a habit in the past"),
    ("Esta mañana ____ (desayunar, nosotros) tostadas.", "desayunar", 3, "pret", "a finished action this morning"),
    ("El concierto ____ (empezar) a las nueve y terminó a las once.", "empezar", 2, "pret", "a specific moment"),
    ("____ (ser) las nueve cuando empezó el concierto.", "ser", 5, "imp", "the time in the past"),
    ("Los niños ____ (estar) cansados porque era tarde.", "estar", 5, "imp", "a state in the past"),
    ("Mis padres se ____ (casar) en 1998.", "casar", 5, "pret", "a one-off event with a date"),
    ("Cuando vivíamos en Galicia, siempre ____ (llover) en noviembre.", "llover", 2, "imp", "a repeated situation in the past"),
    ("Ayer ____ (llover) toda la tarde.", "llover", 2, "pret", "a finished period of time (toda la tarde)"),
    ("De cachorro, mi perro ____ (ser) muy juguetón.", "ser", 2, "imp", "a description of character in the past"),
    ("Anoche ellos ____ (llegar) tarde a la fiesta.", "llegar", 5, "pret", "a single finished action"),
    ("De pequeño, yo ____ (querer) ser astronauta.", "querer", 0, "imp", "a mental state in the past"),
    ("Tres veces ____ (perder, nosotros) el autobús.", "perder", 3, "pret", "a counted number of times"),
    ("Mientras cocinaba, mi padre ____ (cantar).", "cantar", 2, "imp", "two actions in progress at the same time"),
    ("Cristóbal Colón ____ (llegar) a América en 1492.", "llegar", 2, "pret", "a historical event with a date"),
    ("Cuando era niño, no me ____ (gustar) las verduras.", "gustar", 5, "imp", "a past like or dislike"),
    ("Durante dos horas ____ (estudiar, yo) para el examen.", "estudiar", 0, "pret", "a closed period of time (durante dos horas)"),
    ("Cuando era niña, cada día ____ (caminar, ella) al colegio.", "caminar", 2, "imp", "a daily habit in the past"),
    ("Un día ____ (encontrar, ella) un gato en la calle.", "encontrar", 2, "pret", "a single event (un día)"),
]
EXTRA_V = {"sonar": {"pret": "soné sonaste sonó sonamos sonasteis sonaron".split(), "imp": "sonaba sonabas sonaba sonábamos sonabais sonaban".split(),
                     "pres": "sueno suenas suena sonamos sonáis suenan".split()},
           "llover": {"pret": ["", "", "llovió", "", "", ""], "imp": ["", "", "llovía", "", "", ""], "pres": ["", "", "llueve", "", "", ""]},
           "casar": {"pret": "casé casaste casó casamos casasteis casaron".split(), "imp": "casaba casabas casaba casábamos casabais casaban".split(),
                     "pres": "caso casas casa casamos casáis casan".split()}}


def _f(v, t, p):
    if v in EXTRA_V:
        return EXTRA_V[v][t][p]
    if v == "gustar":
        return {"pret": ["", "", "gustó", "", "", "gustaron"], "imp": ["", "", "gustaba", "", "", "gustaban"], "pres": ["", "", "gusta", "", "", "gustan"]}[t][p]
    return form(v, t, p)


def pret_imp_maker(reason=False):
    rows = [r for r in PI if not ("colegio" in r[0] and S.REG == "la")]
    def mk(R):
        s, v, p, t, why = R.choice(rows)
        ans = _f(v, t, p)
        other = "imp" if t == "pret" else "pret"
        s2 = s.replace("Cada día ____ (caminar, ella) al colegio", "Cada día ____ (caminar, ella) al colegio")
        if s.startswith("____ (hacer) sol y ____ calor."):
            ans = "Hacía"
            return item("Preterite or imperfect? %s" % b("____ (hacer) sol y hacía calor."), ans, ["Hizo", "Hace", "Hacía hecho"],
                        "Weather in the past as background uses the imperfect: %s." % b("Hacía sol y hacía calor"))
        if reason:
            q = "Why is the %s used in %s?" % (TNAME[t], b(re.sub(r"____ \([^)]*\)", ans, s)))
            reasons = [r[4] for r in PI if r[3] == other]
            w = near(why, reasons, R)
            return item(q, "it shows " + why, ["it shows " + x for x in w], "%s: %s." % (TNAME[t].capitalize(), why), en=True)
        wr = [_f(v, other, p), _f(v, "pres", p), _f(v, t, (p + 2) % 6) if (p + 2) % 6 in S.PERS else _f(v, t, 3 if p != 3 else 0)]
        if v not in EXTRA_V and v != "gustar":
            wr.append(form(v, "fut", p))
        wr = [w for w in wr if w]
        if s.startswith("____"):
            ans, wr = cap(ans), [cap(w) for w in wr]
        return item("Preterite or imperfect? %s" % b(s), ans, near(ans, wr, R), "%s: %s → %s." % (TNAME[t].capitalize(), why, b(ans)))
    return mk


# ------------------------------------------------------------------ commands
CMD = ["hablar", "escuchar", "mirar", "comprar", "cerrar", "abrir", "escribir", "leer", "comer", "beber", "venir", "decir", "hacer", "poner", "salir",
       "tener", "ir", "ser", "traer", "pedir", "repetir", "seguir", "volver", "dormir", "esperar", "limpiar", "preparar", "llamar", "pagar", "buscar",
       "empezar", "jugar", "elegir", "enviar", "lavar", "ayudar", "tomar"]
CMD_C = {"hablar": "más despacio", "escuchar": "con atención", "mirar": "la pizarra" if True else "", "comprar": "pan", "cerrar": "la puerta", "abrir": "el libro",
         "escribir": "tu nombre", "leer": "el texto", "comer": "más fruta", "beber": "agua", "venir": "aquí", "decir": "la verdad", "hacer": "los ejercicios",
         "poner": "la mesa", "salir": "ahora", "tener": "cuidado", "ir": "a casa", "ser": "bueno", "traer": "el cuaderno", "pedir": "ayuda", "repetir": "la frase",
         "seguir": "recto", "volver": "pronto", "dormir": "bien", "esperar": "un momento", "limpiar": "tu habitación", "preparar": "la cena", "llamar": "a tu madre",
         "pagar": "la cuenta", "buscar": "la palabra", "empezar": "ya", "jugar": "con tu hermano", "elegir": "un número", "enviar": "el mensaje",
         "lavar": "los platos", "ayudar": "a tu abuela", "tomar": "el autobús"}


def cmd_maker(kinds=("tu", "tu_neg"), irregular=False):
    IRR = ["venir", "decir", "hacer", "poner", "salir", "tener", "ir", "ser"]
    def mk(R):
        v = R.choice(IRR if irregular and R.random() < 0.7 else CMD)
        k = R.choice(kinds)
        c = rg(CMD_C[v])
        if c == "la pizarra" and S.REG == "la":
            c = "el pizarrón"
        if v == "limpiar" and S.REG == "la":
            c = "tu cuarto"
        if k == "tu":
            ans = V[v]["imper"]["tu"]
            wr = [V[v]["pres"][1], v, V[v]["subj"][1], V[v]["subj"][2], V[v]["pres"][2] if V[v]["pres"][2] != ans else None]
            who, en = "a friend", "tú, affirmative"
            why = "The affirmative tú command is usually the él / ella form of the present%s: %s." % (" (this one is irregular)" if ans != V[v]["pres"][2] else "", b(ans))
        elif k == "tu_neg":
            ans = "no " + V[v]["subj"][1]
            wr = ["no " + V[v]["pres"][1], "no " + V[v]["imper"]["tu"], "no " + v, "no " + V[v]["subj"][2]]
            who, en = "a friend", "tú, negative"
            why = "Negative tú commands use the present subjunctive: %s." % b(ans)
        elif k in ("ud_neg", "ustedes_neg"):
            pp = 2 if k == "ud_neg" else 5
            ans = "no " + V[v]["subj"][pp]
            wr = ["no " + V[v]["pres"][pp], "no " + V[v]["subj"][1], "no " + v, "no " + V[v]["subj"][5 if pp == 2 else 2]]
            who, en = ("a teacher", "usted, negative") if pp == 2 else ("a group", "ustedes, negative")
            why = "Negative %s commands use no + the present subjunctive: %s." % ("usted" if pp == 2 else "ustedes", b(ans))
        elif k == "ud":
            ans = V[v]["subj"][2]
            wr = [V[v]["pres"][2], V[v]["imper"]["tu"], V[v]["subj"][1], v]
            who, en = "a teacher", "usted, affirmative"
            why = "Usted commands use the present subjunctive: %s." % b(ans)
        else:
            ans = V[v]["subj"][5]
            wr = [V[v]["pres"][5], V[v]["subj"][2], V[v]["imper"]["tu"], V[v]["subj"][4] if S.REG == "es" else v]
            who, en = "a group", "ustedes, affirmative"
            why = "Ustedes commands use the present subjunctive: %s." % b(ans)
        if v == "ser":
            c = "bueno" if k != "ustedes" else "buenos"
            if k == "ud":
                c = "paciente"
        if k not in ("tu", "tu_neg"):
            c = re.sub(r"\btu\b", "su", c)
            if v == "ser":
                c = "pacientes" if "ustedes" in k else "paciente"
        sent = "____ %s." % c
        q = "Command to %s (%s) with %s: %s" % (who, en, b(v), b(sent))
        A = cap(ans)
        return item(q, A, [cap(w) for w in near(ans, [w for w in wr if w], R)], why)
    return mk


# ------------------------------------------------------------------ por / para, saber / conocer
POR_PARA = [
    ("Este regalo es ____ mi madre.", "para", "the person who receives something"), ("Gracias ____ tu ayuda.", "por", "the reason (thanks for)"),
    ("Estudio ____ aprobar el examen.", "para", "a purpose (in order to)"), ("Caminamos ____ el parque.", "por", "movement through a place"),
    ("Salimos ____ Madrid mañana.", "para", "a destination"), ("Pagué veinte dólares ____ la camiseta.", "por", "an exchange (in exchange for)"),
    ("Necesito el informe ____ el lunes.", "para", "a deadline"), ("Hablo con mi abuela ____ teléfono.", "por", "a means of communication"),
    ("Trabajo ____ la mañana.", "por", "a part of the day"), ("Este libro es ____ niños.", "para", "who something is intended for"),
    ("Viajamos ____ avión.", "por", "a means of transport (also en avión)"), ("Lo hago ____ ti.", "por", "on behalf of / because of someone"),
    ("Corro tres veces ____ semana.", "por", "frequency (per)"), ("____ mí, el español es fácil.", "Para", "an opinion (for me / in my opinion)"),
    ("Estudio ____ ser médico.", "para", "a goal"), ("El partido se canceló ____ la lluvia.", "por", "a cause"), ("Me quedé en Chile ____ dos semanas.", "por", "a length of time"),
    ("El tren ____ Sevilla sale a las diez.", "para", "a destination"), ("Necesitamos platos ____ la fiesta.", "para", "a purpose / occasion"),
    ("Paseo ____ la playa todas las tardes.", "por", "movement along a place"), ("Te llamo ____ la noche.", "por", "a part of the day"),
    ("La carta fue escrita ____ mi hermano.", "por", "the agent of a passive sentence (by)"), ("Es demasiado difícil ____ un niño.", "para", "a comparison with what is expected"),
    ("Voy al mercado ____ comprar fruta.", "para", "a purpose (in order to)"), ("Cambié mi bici ____ un monopatín.", "por", "an exchange"),
    ("____ fin terminamos.", "Por", "a fixed expression (por fin = at last)"), ("____ ejemplo, el inglés y el francés.", "Por", "a fixed expression (por ejemplo)"),
    ("Tengo que leer el libro ____ mañana.", "para", "a deadline"), ("Este vaso es ____ el agua.", "para", "a use"), ("Pasé ____ tu casa ayer.", "por", "movement through / by a place"),
    ("Fue castigado ____ llegar tarde.", "por", "a reason"), ("Trabaja ____ una empresa grande.", "para", "an employer"),
    ("Hay un regalo ____ cada alumno.", "para", "who receives something"), ("Votamos ____ el mejor proyecto.", "por", "in favor of"),
    ("Gana diez euros ____ hora.", "por", "a rate (per hour)"), ("Salgo ____ la puerta de atrás.", "por", "through a place"),
    ("Mañana salgo ____ Lima.", "para", "a destination"), ("Ahorro dinero ____ comprar una bici.", "para", "a purpose (in order to)"),
    ("____ un extranjero, habla muy bien.", "Para", "a comparison with what is expected"), ("La tarea es ____ el jueves.", "para", "a deadline"),
    ("Me mandó la foto ____ correo electrónico.", "por", "a means of communication"), ("Estuvimos en la playa ____ tres horas.", "por", "a length of time"),
    ("Lo compré ____ cinco dólares.", "por", "an exchange (in exchange for)"), ("Este champú es ____ el pelo rizado.", "para", "a use"),
    ("Me enfadé ____ su comentario.", "por", "a cause"), ("Trabajo ____ ahorrar dinero.", "para", "a purpose (in order to)"),
    ("Damos un paseo ____ el río.", "por", "movement along a place"), ("Estas flores son ____ la profesora.", "para", "the person who receives something"),
    ("Hace ejercicio dos veces ____ semana.", "por", "frequency (per)"), ("Llegamos tarde ____ el tráfico.", "por", "a cause"),
    ("____ nosotros, la familia es lo más importante.", "Para", "an opinion (for me / in my opinion)"), ("Estudia ____ ser abogada.", "para", "a goal"),
    ("Te espero ____ la tarde.", "por", "a part of the day"), ("El cuadro fue pintado ____ Frida Kahlo.", "por", "the agent of a passive sentence (by)"),
    ("Vamos al parque ____ jugar.", "para", "a purpose (in order to)"), ("Este autobús va ____ el centro.", "para", "a destination"),
    ("Mi madre trabaja ____ un hospital.", "para", "an employer"), ("Te cambio el libro ____ el juego.", "por", "an exchange"),
    ("Hablamos ____ videollamada.", "por", "a means of communication"), ("No fui a clase ____ estar enfermo.", "por", "a reason"),
    ("Necesito las fotos ____ el viernes.", "para", "a deadline"), ("Viajo ____ todo el país.", "por", "movement through a place"),
    ("La sopa está muy caliente ____ los niños.", "para", "a comparison with what is expected"), ("____ eso no vine.", "Por", "a fixed expression (por eso = that is why)"),
    ("Corro ____ las mañanas.", "por", "a part of the day"), ("Hay una carta ____ ti.", "para", "who receives something"),
]


# the two filler options must be impossible: “a” and “de” would be right in some of these sentences
PP_FILL = [("regalo es", "a en"), ("Gracias", "de en"), ("Salimos", "con entre"), ("Trabajo ____ la mañana", "de con"), ("____ mí", "con de"), ("El tren", "con sin"), ("Paseo", "de con"),
           ("Te llamo", "de con"), ("La carta fue", "de en"), ("Voy al mercado", "de en"), ("para mañana", "con a"), ("libro ____ mañana", "con a"), ("Pasé", "con en"),
           ("regalo ____ cada", "a en"), ("Salgo", "con entre"), ("Mañana salgo", "con entre"), ("cinco dólares", "de en"), ("Me enfadé", "a en"), ("flores son", "a en"),
           ("____ nosotros", "de en"), ("Te espero", "de con"), ("Vamos al parque", "de en"), ("Viajo", "de con"), ("____ eso", "de con"), ("Corro ____ las", "de con"),
           ("Hay una carta", "a en"), ("libro es", "a en")]


def por_para_maker(reason=False):
    rows = [r for r in POR_PARA if S.REG == "es" or "euros" not in r[0]]
    def mk(R):
        s, a, why = R.choice(rows)
        if reason:
            other = "por" if a.lower() == "para" else "para"
            w = near(why, [r[2] for r in POR_PARA if r[1].lower() == other], R)
            return item("Why is %s used in %s?" % (b(a.lower()), b(s.replace("____", a))), "it expresses " + why, ["it expresses " + x for x in w],
                        "%s: %s." % (b(a.lower()), why), en=True)
        cap_ = s.startswith("____")
        opts = ["por", "para"] + next((f for k, f in PP_FILL if k in s), "a de").split()
        opts = [cap(o) for o in opts] if cap_ else opts
        return item("Choose %s or %s: %s" % (b("por"), b("para"), b(s)), a, [o for o in opts if o != a], "%s shows %s: %s." % (b(a.lower()), why, b(s.replace("____", a))))
    return mk


SABER = [("nadar", "how to swim"), ("cocinar", "how to cook"), ("que tienes razón", "that you are right"), ("dónde está el museo", "where the museum is"),
         ("hablar francés", "how to speak French"), ("esquiar", "how to ski"), ("cuánto cuesta", "how much it costs"), ("qué hora es", "what time it is"),
         ("tocar la guitarra", "how to play the guitar"), ("cuándo empieza la película", "when the movie starts"), ("por qué llora", "why she is crying"), ("conducir", "how to drive")]
CONOCER = [("a mi profesor", "my teacher"), ("Madrid", "Madrid"), ("a la nueva alumna", "the new pupil"), ("este restaurante", "this restaurant"),
           ("un buen médico", "a good doctor"), ("la ciudad", "the city"), ("a tus padres", "your parents"), ("la música de Shakira", "Shakira’s music"),
           ("a mucha gente", "lots of people"), ("México", "Mexico"), ("esta novela", "this novel"), ("al presidente", "the president")]


def saber_conocer_maker():
    def mk(R):
        sv = R.random() < 0.5
        o, en = R.choice(SABER if sv else CONOCER)
        v = "saber" if sv else "conocer"
        p, s_es, s_en = subj(R)
        neg = R.random() < 0.3
        ans = V[v]["pres"][p]
        sent = "%s %s____ %s." % (s_es, "no " if neg else "", o)
        other = "conocer" if sv else "saber"
        wr = [V[other]["pres"][p], {"saber": "sabo", "conocer": "conoco"}[v] if p == 0 else V[v]["pres"][0], V[other]["pres"][2 if p != 2 else 0]]
        why = "facts or how to do something" if sv else "a person, place or thing you are familiar with"
        return item("Choose %s or %s: %s" % (b("saber"), b("conocer"), b(sent)), ans, wr, "%s is for %s: %s." % (b(v), why, b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ subjunctive
SUBJ_T = [("Quiero que", "I want", "wish"), ("Espero que", "I hope", "hope"), ("Es importante que", "it is important", "impersonal expression"),
          ("Mis padres quieren que", "my parents want", "wish"), ("Me alegra que", "I am glad", "emotion"), ("Dudo que", "I doubt", "doubt"),
          ("No creo que", "I don’t think", "doubt"), ("Es posible que", "it is possible", "impersonal expression"), ("Ojalá que", "hopefully", "wish"),
          ("Es necesario que", "it is necessary", "impersonal expression"), ("Prefiero que", "I prefer", "wish"), ("Me molesta que", "it bothers me", "emotion"),
          ("Es una pena que", "it is a pity", "emotion"), ("El profesor pide que", "the teacher asks", "request"), ("Te recomiendo que", "I recommend", "advice"),
          ("Cuando", "when (future)", "a future time (cuando + future meaning)"), ("Antes de que", "before", "antes de que")]
IND_T = [("Creo que", "I think", "belief"), ("Sé que", "I know", "certainty"), ("Es verdad que", "it is true", "certainty"), ("Pienso que", "I think", "belief"),
         ("Estoy seguro de que", "I am sure", "certainty"), ("Es obvio que", "it is obvious", "certainty"), ("Me dicen que", "they tell me", "reporting")]
SUBJ_V = ["venir", "estudiar", "comer", "escribir", "hacer", "tener", "salir", "decir", "ir", "ser", "estar", "dormir", "pedir", "volver", "llegar", "leer",
          "ayudar", "limpiar", "traer", "poner", "saber", "dar", "ver", "jugar", "empezar", "elegir", "seguir", "conocer"]


def subj_maker(with_ind=True, only_forms=False):
    def mk(R):
        use_ind = with_ind and R.random() < 0.3
        tr, en, why = R.choice(IND_T if use_ind else SUBJ_T)
        v = R.choice(SUBJ_V)
        p, s_es, s_en = subj(R)
        if tr in ("Quiero que", "Espero que", "Prefiero que", "Dudo que", "No creo que", "Creo que", "Sé que", "Pienso que", "Estoy seguro de que") and p == 0:
            return None
        if tr == "Te recomiendo que" and p != 1:
            return None
        if tr == "Cuando":
            sent = "Cuando %s ____ %s, te llamaré." % (low(s_es), S.comp(v))
            if v in ("ser", "saber", "conocer"):
                return None
        elif tr == "Antes de que":
            sent = "Te lo digo antes de que %s ____ %s." % (low(s_es), S.comp(v))
            if p == 1 or "usted" in low(s_es):
                return None
        else:
            sent = "%s %s ____ %s." % (tr, low(s_es), S.comp(v))
        ans = V[v]["pres" if use_ind else "subj"][p]
        wr = [V[v]["subj" if use_ind else "pres"][p], v, V[v]["subj" if not use_ind else "pres"][(p + 2) % 6 if (p + 2) % 6 in S.PERS else 2]]
        # after an indicative trigger the future and the preterite are correct too, so they are never wrong options there
        wr += [V[v]["subj"][(p + 2) % 6 if (p + 2) % 6 in S.PERS else 2]] if use_ind else [V[v]["fut"][p], V[v]["pret"][p]]
        if use_ind:
            ex = "%s expresses %s, so it takes the indicative: %s." % (b(tr), why, b(sent.replace("____", ans)))
        else:
            ex = "%s (%s) triggers the subjunctive: %s." % (b(tr), why, b(sent.replace("____", ans)))
        q = "Indicative or subjunctive? Complete with %s: %s" % (b(v), b(sent)) if with_ind else "Complete with the present subjunctive of %s: %s" % (b(v), b(sent))
        return item(q, ans, near(ans, wr, R), ex)
    return mk


def subj_form_maker():
    def mk(R):
        v = R.choice(SUBJ_V + ["hablar", "beber", "vivir", "pensar", "querer", "poder", "pagar", "buscar"])
        p = R.choice(S.PERS)
        ans = V[v]["subj"][p]
        y = V[v]["pres"][0]
        wr = [V[v]["pres"][p], V[v]["imp"][p], V[v]["subj"][(p + 1) % 6 if (p + 1) % 6 in S.PERS else 0], v[:-2] + ("e" if v.endswith("ar") else "a") + ["", "s", "", "mos", "is", "n"][p]]
        how = "start from the yo form %s, drop the -o and add the opposite vowel" % b(y) if y.endswith("o") else "this verb is irregular"
        return item("What is the present subjunctive of %s for %s?" % (b(v), b(PNAME[p].split(" (")[0])), ans, near(ans, wr, R), "To form it, %s: %s." % (how, b(ans)))
    return mk


IMP_SUBJ_T = [("Quería que", "wish"), ("Mis padres querían que", "wish"), ("Era importante que", "impersonal expression"), ("Esperaba que", "hope"),
              ("Me pidió que", "request"), ("Si", "an unreal condition (si + imperfect subjunctive)")]


def imp_subj_maker():
    def mk(R):
        tr, why = R.choice(IMP_SUBJ_T)
        v = R.choice(SUBJ_V)
        p, s_es, _ = subj(R)
        if tr in ("Quería que", "Esperaba que") and p == 0:
            return None
        if tr == "Me pidió que" and p == 0:
            return None
        ans = V[v]["subj_imp"][p]
        if tr == "Si":
            sent = "Si %s ____ %s, sería genial." % (low(s_es), S.comp(v))
            if v in ("ser", "saber", "conocer", "estar"):
                return None
        else:
            sent = "%s %s ____ %s." % (tr, low(s_es), S.comp(v))
        wr = [V[v]["subj"][p], V[v]["imp"][p], V[v]["pret"][p], V[v]["cond"][p]]
        return item("Complete with the imperfect subjunctive of %s: %s" % (b(v), b(sent)), ans, near(ans, wr, R),
                    "After a past trigger (%s) we use the imperfect subjunctive: %s. It comes from the ellos preterite %s." % (why, b(ans), b(V[v]["pret"][5])))
    return mk


SI = [("tener", "tiempo", "ir", "al cine"), ("hacer", "buen tiempo", "jugar", "al fútbol"), ("ganar", "la lotería", "comprar", "una casa grande"),
      ("estudiar", "más", "sacar", "mejores notas"), ("llover", "", "quedarse", "en casa"), ("tener", "dinero", "viajar", "por el mundo"),
      ("salir", "ahora", "llegar", "a tiempo"), ("comer", "bien", "estar", "más sano"), ("ver", "a Pedro", "decir", "la verdad"),
      ("llegar", "temprano", "ayudar", "en la cocina"), ("encontrar", "las llaves", "abrir", "la puerta"), ("terminar", "pronto", "salir", "con amigos"),
      ("venir", "a la fiesta", "bailar", "toda la noche"), ("saber", "la respuesta", "decir", "la verdad"), ("hablar", "español", "trabajar", "en México")]


def si_maker(kind="1"):
    rows = [r for r in SI if r[0] not in ("llover",) and r[2] != "quedarse"]
    def mk(R):
        cv, cc, rv, rc = R.choice(rows)
        p, s_es, _ = subj(R)
        gap = R.choice(["c", "r"])
        if kind == "1":
            cf, rf = V[cv]["pres"][p], V[rv]["fut"][p]
        else:
            cf, rf = V[cv]["subj_imp"][p], V[rv]["cond"][p]
        cp, who = p, low(s_es) + " "
        if (cv, cc) == ("hacer", "buen tiempo"):      # impersonal: hace buen tiempo
            cp, who = 2, ""
            cf = V[cv]["pres" if kind == "1" else "subj_imp"][2]
        if gap == "c":
            sent = "Si %s____ %s, %s %s." % (who, cc, rf, rc)
            ans = cf
            wr = [V[cv]["fut"][cp], V[cv]["subj"][cp], V[cv]["cond"][cp]] + ([V[cv]["subj_imp"][cp]] if kind == "1" else [V[cv]["pres"][cp], V[cv]["imp"][cp]])
        else:
            sent = "Si %s%s %s, ____ %s." % (who, cf, cc, rc)
            ans = rf
            # “si + presente, presente” is a possible sentence, so the present is not offered
            wr = [V[rv]["fut" if kind == "2" else "cond"][p], V[rv]["subj"][p], V[rv]["fut" if kind == "1" else "cond"][2 if p != 2 else 0], rv]
        sent = re.sub(r"\s+,", ",", re.sub(r"\s+", " ", sent))
        rule = "si + present, future" if kind == "1" else "si + imperfect subjunctive, conditional"
        return item("Complete the %s condition: %s" % ("real (likely)" if kind == "1" else "unreal (unlikely)", b(sent)), ans, near(ans, wr, R),
                    "Pattern: %s → %s." % (b(rule), b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ false friends
FALSE_FR = [
    ("embarazada", "pregnant", "embarrassed", "avergonzado"), ("éxito", "success", "exit", "salida"), ("librería", "bookstore", "library", "biblioteca"),
    ("carpeta", "folder", "carpet", "alfombra"), ("ropa", "clothes", "rope", "cuerda"), ("sensible", "sensitive", "sensible", "sensato"),
    ("actual", "current", "actual", "real"), ("actualmente", "currently", "actually", "en realidad"), ("realizar", "to carry out", "to realize", "darse cuenta"),
    ("molestar", "to bother", "to molest", "abusar"), ("constipado", "having a cold", "constipated", "estreñido"), ("asistir", "to attend", "to assist", "ayudar"),
    ("recordar", "to remember", "to record", "grabar"), ("lectura", "reading", "lecture", "conferencia"), ("fábrica", "factory", "fabric", "tela"),
    ("pariente", "relative", "parent", "padre"), ("colegio", "school", "college", "universidad"), ("introducir", "to insert", "to introduce", "presentar"),
    ("largo", "long", "large", "grande"), ("éxito", "success", "exit", "salida"), ("vaso", "glass (for drinking)", "vase", "jarrón"),
    ("campo", "countryside", "camp", "campamento"), ("compromiso", "commitment, engagement", "compromise", "acuerdo"), ("decepción", "disappointment", "deception", "engaño"),
    ("discusión", "argument", "discussion", "conversación"), ("dormitorio", "bedroom", "dormitory", "residencia"), ("en absoluto", "not at all", "absolutely", "totalmente"),
    ("fútbol", "soccer", "American football", "fútbol americano"), ("grabar", "to record", "to grab", "agarrar"), ("pretender", "to try, aim to", "to pretend", "fingir"),
    ("suceso", "event", "success", "éxito"), ("tópico", "cliché", "topic", "tema"), ("bizarro", "brave", "bizarre", "raro"), ("contestar", "to answer", "to contest", "disputar"),
    ("disgusto", "upset, annoyance", "disgust", "asco"), ("excitante", "thrilling, stimulating", "exciting (in general)", "emocionante"), ("mayor", "older", "mayor", "alcalde"),
    ("nudo", "knot", "nude", "desnudo"), ("once", "eleven", "once", "una vez"), ("sopa", "soup", "soap", "jabón"),
    ("advertir", "to warn", "to advertise", "anunciar"), ("atender", "to look after, serve", "to attend", "asistir a"), ("billón", "a trillion", "a billion", "mil millones"),
    ("casualidad", "coincidence", "casualty", "víctima"), ("envolver", "to wrap", "to involve", "implicar"), ("educado", "polite", "educated", "culto"),
    ("firma", "signature", "firm (company)", "empresa"), ("injuria", "insult", "injury", "herida"), ("miseria", "poverty", "misery", "tristeza"),
    ("noticia", "piece of news", "notice", "aviso"), ("quitar", "to take away", "to quit", "dejar"), ("resumir", "to summarize", "to resume", "reanudar"),
    ("simpático", "nice, friendly", "sympathetic", "comprensivo"), ("soportar", "to put up with", "to support", "apoyar"), ("suceder", "to happen", "to succeed", "tener éxito"),
    ("pan", "bread", "pan", "sartén"), ("red", "network", "red", "rojo"), ("sano", "healthy", "sane", "cuerdo"), ("argumento", "plot (of a story)", "argument", "discusión"),
    ("carta", "letter", "card", "tarjeta"), ("codo", "elbow", "code", "código"), ("dato", "piece of data", "date", "fecha"), ("collar", "necklace", "collar", "cuello"),
    ("bigote", "mustache", "bigot", "intolerante"), ("jubilación", "retirement", "jubilation", "alegría"),
]


def false_friend_maker():
    rows = list({r[0]: r for r in FALSE_FR}.values())
    def mk(R):
        es, real, looks, es_for = R.choice(rows)
        if R.random() < 0.6:
            w = near(real, [r[1] for r in rows if r[1] != real] + [looks], R)
            if looks not in w:
                w = [looks] + w[:2]
            return item("What does %s really mean?" % b(es), real, w, "%s means “%s”, not “%s” (that is %s)." % (b(es), real, looks, b(es_for)), en=True)
        w = near(es_for, [r[3] for r in rows if r[3] != es_for] + [es], R)
        if es not in w:
            w = [es] + w[:2]
        return item("How do you say “%s” in Spanish? (careful: false friend)" % looks, es_for, w, "“%s” is %s. %s means “%s”." % (looks, b(es_for), b(es), real))
    mk.size = 2 * len(rows)
    return mk


# ------------------------------------------------------------------ translation (English → Spanish sentence)
EN_SUBJ = {(0, "Yo"): "I", (1, "Tú"): "you", (2, "Ana"): "Ana", (2, "Mi hermano"): "my brother", (2, "Ella"): "she", (2, "Él"): "he",
           (3, "Nosotros"): "we", (5, "Mis padres"): "my parents", (5, "Ellos"): "they", (5, "Mis amigos"): "my friends", (4, "Vosotros"): "you all"}
NO_TR = {"ser", "estar", "poder", "deber", "saber", "conocer", "querer", "creer", "preferir", "necesitar", "desayunar", "cenar", "almorzar", "mirar", "esperar",
         "buscar", "escuchar", "caminar", "llamar", "ayudar", "pensar", "volver", "dar", "salir", "tocar"}


def en3(v):
    if v == "have":
        return "has"
    if v in ("go", "do"):
        return v + "es"
    if v.endswith(("sh", "ch", "s", "x")):
        return v + "es"
    if v.endswith("y") and v[-2] not in "aeiou":
        return v[:-1] + "ies"
    return v + "s"


def translate_maker(tenses=("pres",)):
    verbs = [v for v in S.FR if v not in NO_TR]
    subs = [k for k in EN_SUBJ if k[0] in S.PERS]
    def mk(R):
        v = R.choice(verbs)
        t = R.choice(tenses)
        (p, s_es) = R.choice(subs)
        s_en = EN_SUBJ[(p, s_es)]
        c_es, base, past, c_en = S.FR[v]
        if t == "pres":
            vb = en3(base) if p == 2 else base
            mark_en, mark_es = "", ""
        elif t == "pret":
            vb = past
            mark_en, mark_es = " yesterday", " ayer"
        elif t == "fut":
            vb = "will " + base
            mark_en, mark_es = " tomorrow", " mañana"
        else:
            vb = ("am" if p == 0 else "is" if p == 2 else "are") + " going to " + base
            mark_en, mark_es = " tomorrow", " mañana"
        en = "%s %s %s%s." % (cap(s_en), vb, c_en, mark_en)
        def es_s(pp, tt, sub=None):
            f = form(v, tt, pp) if tt != "ira" else V["ir"]["pres"][pp] + " a " + v
            return "%s %s %s%s." % (sub or s_es, f, S.comp(v), mark_es)
        ans = es_s(p, t)
        others = [x for x in S.PERS if x != p and form(v, t if t != "ira" else "pres", x) != form(v, t if t != "ira" else "pres", p)]
        wr = [es_s(R.choice(others), t), es_s(p, "pret" if t != "pret" else "pres"), es_s(p, "fut" if t not in ("fut",) else "cond"),
              es_s(p, "imp" if t != "imp" else "pret")]
        if t == "ira":
            wr = [es_s(R.choice(others), t), "%s %s %s %s%s." % (s_es, V["ir"]["pres"][p], v, S.comp(v), mark_es), es_s(p, "imp"),
                  "%s %s a %s %s%s." % (s_es, V["ir"]["pret"][p], v, S.comp(v), mark_es)]
        wr = [w for w in wr if w != ans]
        return item("Which sentence means “%s”?" % en, ans, near(ans, wr, R), "“%s” = %s (%s, %s)." % (en, b(ans), TNAME.get(t, "ir a + infinitive"), PNAME[p].split(" (")[0]))
    return mk


def translate_back(tenses=("pres",)):
    """What does the sentence mean? (into English)"""
    verbs = [v for v in S.FR if v not in NO_TR and v in V]
    subs = [(p, s, e, "m") for (p, s), e in EN_SUBJ.items() if p in S.PERS]
    MK = {"pres": "", "pret": " ayer", "fut": " mañana", "ira": " mañana"}

    def en(v, t, p, s):
        c, base, past, ce = S.FR[v]
        vb = {"pres": en3(base) if p == 2 else base, "pret": past, "fut": "will " + base, "imp": "used to " + base,
              "ira": ("am" if p == 0 else "is" if p == 2 else "are") + " going to " + base}[t]
        return "%s %s %s%s." % (cap(s), vb, ce, {"pres": "", "imp": "", "pret": " yesterday"}.get(t, " tomorrow"))

    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p, s, s_en, g = R.choice(subs)
        f = form(v, t, p) if t != "ira" else V["ir"]["pres"][p] + " a " + v
        sent = re.sub(r"\s+", " ", "%s %s %s%s." % (s, f, S.comp(v), MK[t])).replace(" .", ".")
        a = en(v, t, p, s_en)
        t2 = "fut" if t in ("pret", "imp") else "pret"
        o = R.choice([x for x in subs if x[2] != s_en])
        v2 = R.choice([x for x in verbs if x != v and S.FR[x][1] != S.FR[v][1] and S.FR[x][3] != S.FR[v][3]])
        return item("What does %s mean?" % b(sent.rstrip(".")), a, [en(v, t2, p, s_en), en(v, t, o[0], o[2]), en(v2, t, p, s_en)],
                    "%s = %s; the verb is the %s of %s." % (b(s), "“%s”" % s_en, TNAME.get(t, "near future (ir a)"), b(v)), en=True)
    return mk


# ------------------------------------------------------------------ reading
NAMES_F = ["Lucía", "Sofía", "Marta", "Elena", "Paula", "Carmen", "Valeria", "Daniela"]
NAMES_M = ["Pablo", "Diego", "Javier", "Mateo", "Hugo", "Andrés", "Lucas", "Tomás"]
CITIES = [("Sevilla", "España"), ("Valencia", "España"), ("Bogotá", "Colombia"), ("Lima", "Perú"), ("Quito", "Ecuador"), ("Santiago", "Chile"),
          ("Monterrey", "México"), ("Córdoba", "Argentina"), ("Montevideo", "Uruguay"), ("Cuzco", "Perú")]
HOBBY = [("jugar al fútbol", "playing soccer"), ("leer novelas", "reading novels"), ("tocar la guitarra", "playing the guitar"), ("nadar", "swimming"),
         ("cocinar", "cooking"), ("bailar", "dancing"), ("dibujar", "drawing"), ("montar en bici", "cycling")]
HATE = [("las matemáticas", "math"), ("madrugar", "getting up early"), ("el invierno", "winter"), ("las películas de terror", "horror movies"),
        ("hacer los deberes|hacer la tarea", "doing homework"), ("el pescado", "fish")]
PETS = [("un perro", "a dog"), ("un gato", "a cat"), ("dos peces", "two fish"), ("un conejo", "a rabbit"), ("un loro", "a parrot"), ("no tiene mascotas", "no pets")]
SUBJS = [("la historia", "history"), ("el inglés", "English"), ("las ciencias", "science"), ("el arte", "art"), ("la música", "music"), ("la geografía", "geography")]
JOBS = [("médico", "médica", "a doctor"), ("profesor", "profesora", "a teacher"), ("ingeniero", "ingeniera", "an engineer"), ("periodista", "periodista", "a journalist"),
        ("veterinario", "veterinaria", "a vet"), ("cocinero", "cocinera", "a chef")]
TRIPS = [("a la playa", "to the beach"), ("a la montaña", "to the mountains"), ("a Madrid", "to Madrid"),
         ("a la capital", "to the capital"), ("al campo", "to the countryside")]


def passage(R):
    fem = R.random() < 0.5
    n = R.choice(NAMES_F if fem else NAMES_M)
    age = R.randint(12, 17)
    city, country = R.choice(CITIES)
    sib = R.randint(0, 3)
    hob, hob_en = R.choice(HOBBY)
    hate, hate_en = R.choice(HATE)
    hate = rg(hate)
    pet, pet_en = R.choice(PETS)
    sub, sub_en = R.choice(SUBJS)
    job = R.choice(JOBS)
    trip, trip_en = R.choice(TRIPS)
    t_up = R.choice([6, 7])
    sib_es = "no tiene hermanos" if sib == 0 else ("tiene un hermano" if sib == 1 else "tiene %s hermanos" % num_words(sib))
    pet_es = pet if pet.startswith("no") else "tiene " + pet
    hate_v = "Odia" if True else ""
    text = ("¡Hola! Me llamo %s y tengo %s años. Vivo en %s, en %s. En mi familia somos %s: mis padres, %s y yo. %s. "
            "Me levanto a las %s. Mi asignatura favorita es %s. En mi tiempo libre me encanta %s, pero odio %s. "
            "El verano pasado fui %s con mi familia. En el futuro quiero ser %s.") % (
        n, num_words(age), city, country, num_words(3 + sib) if sib else "tres",
        ("mi hermano" if sib == 1 else "mis %s hermanos" % num_words(sib)) if sib else "mi gato",
        ("Tengo " + pet) if not pet.startswith("no") else "No tengo mascotas", num_words(t_up), sub, hob, hate, trip, job[1] if fem else job[0])
    if not sib:
        text = text.replace("En mi familia somos tres: mis padres, mi gato y yo.", "Soy hijo único." if not fem else "Soy hija única.")
    if REG_SPAIN() is False:
        text = text.replace("Mi asignatura favorita", "Mi materia favorita")
    qs = [("How old is %s?" % n, "%d" % age, ["%d" % x for x in (age - 2, age + 1, age + 3)], "tengo %s años" % num_words(age)),
          ("Where does %s live?" % n, "in %s" % city, ["in %s" % c[0] for c in CITIES if c[0] != city][:6], "Vivo en %s" % city),
          ("What does %s love doing?" % n, hob_en, [h[1] for h in HOBBY if h[1] != hob_en], "me encanta %s" % hob),
          ("What does %s hate?" % n, hate_en, [h[1] for h in HATE if h[1] != hate_en], "odio %s" % hate),
          ("What is %s’s favorite subject?" % n, sub_en, [s[1] for s in SUBJS if s[1] != sub_en], "favorita es %s" % sub),
          ("What time does %s get up?" % n, "at %d" % t_up, ["at %d" % x for x in (5, 8, 9, 10) if x != t_up], "Me levanto a las %s" % num_words(t_up)),
          ("Where did %s go last summer?" % n, trip_en, [t[1] for t in TRIPS if t[1] != trip_en], "fui %s" % trip),
          ("What does %s want to be?" % n, job[2], [j[2] for j in JOBS if j[2] != job[2]], "quiero ser %s" % (job[1] if fem else job[0])),
          ("How many brothers or sisters does %s have?" % n, str(sib), [str(x) for x in range(0, 5) if x != sib],
           ("hij%s únic%s" % (("a", "a") if fem else ("o", "o"))) if not sib else ("mi hermano" if sib == 1 else "mis %s hermanos" % num_words(sib))),
          ("What pets does %s have?" % n, pet_en, [p[1] for p in PETS if p[1] != pet_en], "No tengo mascotas" if pet.startswith("no") else "Tengo " + pet)]
    return text, qs


def REG_SPAIN():
    return S.REG == "es"


def reading_maker():
    def mk(R):
        text, qs = passage(R)
        q, a, w, key = R.choice(qs)
        w = near(a, w, R)
        return item("<span class='pas'><span lang='es'>%s</span></span>%s" % (text, q), a, w, "The text says %s." % b(key), en=True)
    return mk
