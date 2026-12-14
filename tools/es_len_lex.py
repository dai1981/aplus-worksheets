# -*- coding: utf-8 -*-
"""Lengua castellana: sílabas, acento, conjugación y errores de ortografía（generadores de es_len）。"""
import re

VOC = "aeiouáéíóúü"
FUERTE = "aeoáéóíú"          # í, ú acentuadas forman hiato
INSEP = {"pl", "bl", "fl", "cl", "gl", "pr", "br", "fr", "cr", "gr", "tr", "dr"}
ACC = str.maketrans("áéíóú", "aeiou")
TILDE = {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú"}


def sin_tilde(w):
    return w.translate(ACC)


def _units(w):
    """letras → unidades: ch, ll, rr, qu/gu（ante e, i）cuentan como una consonante"""
    out = []
    i = 0
    while i < len(w):
        two = w[i:i + 2]
        if two in ("ch", "ll", "rr"):
            out.append(two)
            i += 2
        elif two in ("qu", "gu") and i + 2 < len(w) and w[i + 2] in "eiéí":
            out.append(two)
            i += 2
        else:
            out.append(w[i])
            i += 1
    return out


def _isv(u, nxt):
    if u == "y":
        return nxt is None or nxt not in VOC      # rey, muy, hay
    return len(u) == 1 and u in VOC


def silabas(w):
    """lista de sílabas（ortográficas）。h y consonantes según las reglas escolares"""
    us = _units(w.lower())
    kinds = [("V" if _isv(u, us[k + 1] if k + 1 < len(us) else None) else "C") for k, u in enumerate(us)]
    # núcleos: vocales seguidas que forman diptongo/triptongo
    nuc = []          # [(ini, fin)]
    k = 0
    while k < len(us):
        if kinds[k] == "V":
            j = k
            while j + 1 < len(us) and kinds[j + 1] == "V":
                a, b = us[j], us[j + 1]
                if (a in FUERTE and b in FUERTE) or (a in "íú") or (b in "íú"):
                    break
                j += 1
            nuc.append((k, j))
            k = j + 1
        else:
            k += 1
    if not nuc:
        return [w]
    cuts = []
    for (a0, a1), (b0, b1) in zip(nuc, nuc[1:]):
        cons = us[a1 + 1:b0]
        n = len(cons)
        if n == 0:
            cut = b0
        elif n == 1:
            cut = b0 - 1
        elif n == 2:
            cut = b0 - 2 if (cons[0] + cons[1]) in INSEP else b0 - 1
        elif n == 3:
            cut = b0 - 2 if (cons[1] + cons[2]) in INSEP else b0 - 1
        else:
            cut = b0 - 2
        cuts.append(cut)
    parts = []
    st = 0
    for c in cuts:
        parts.append("".join(us[st:c]))
        st = c
    parts.append("".join(us[st:]))
    return parts


def tonica(w):
    """índice de la sílaba tónica（por la tilde o por la regla general）"""
    s = silabas(w)
    for i, x in enumerate(s):
        if any(c in x for c in "áéíóú"):
            return i
    if len(s) == 1:
        return 0
    return len(s) - 2 if w[-1] in "aeiouns" else len(s) - 1


def clase(w):
    s = silabas(w)
    d = len(s) - 1 - tonica(w)
    if len(s) == 1:
        return "monosílaba"
    return ["aguda", "llana", "esdrújula"][d] if d < 3 else "sobresdrújula"


def lleva_tilde_por_regla(w):
    """¿necesita tilde según la regla general?（w sin hiato de í/ú）"""
    c = clase(w)
    fin = sin_tilde(w)[-1]
    if c == "aguda":
        return fin in "aeiouns"
    if c == "llana":
        return fin not in "aeiouns"
    return c in ("esdrújula", "sobresdrújula")


def pon_tilde(w_sin, idx):
    """pone la tilde en la vocal del núcleo de la sílaba idx（palabra sin tilde）"""
    s = silabas(w_sin)
    x = s[idx]
    vs = [i for i, c in enumerate(x) if c in "aeiou"]
    if not vs:
        return None
    # en diptongo la tilde va en la vocal abierta; entre i y u, en la segunda
    pos = None
    for i in vs:
        if x[i] in "aeo":
            pos = i
            break
    if pos is None:
        pos = vs[-1]
    if x[pos] == "u" and pos > 0 and x[pos - 1] in "qg" and len(vs) > 1:
        pos = vs[-1]
    s[idx] = x[:pos] + TILDE[x[pos]] + x[pos + 1:]
    return "".join(s)


# ------------------------------------------------------------ errores de ortografía
try:
    from wordfreq import zipf_frequency as _zf
except ImportError:          # pragma: no cover
    _zf = None
REAL = {"baca", "vaca", "tuvo", "tubo", "hola", "ola", "hecho", "echo", "haya", "halla", "aya", "valla", "vaya", "bello", "vello",
        "botar", "votar", "grabe", "grave", "rallar", "rayar", "casa", "caza", "cocer", "coser", "sabia", "savia", "hasta", "asta",
        "honda", "onda", "hora", "ora", "rebelar", "revelar", "cayo", "callo", "hay", "ay", "ahí", "bota", "vota", "hierba", "hierva"}


HOMO_TILDE = {"esta", "está", "papa", "papá", "solo", "sólo", "mas", "más", "si", "sí", "tu", "tú", "el", "él", "te", "té", "se", "sé",
              "de", "dé", "mi", "mí", "aun", "aún", "como", "cómo", "que", "qué", "practico", "práctico", "practicó", "termino", "término", "terminó",
              "publico", "público", "publicó", "limite", "límite", "limité", "deposito", "depósito", "depositó", "ingles", "inglés", "secretaria", "secretaría",
              "rio", "río", "rió", "continuo", "continúo", "continuó", "animo", "ánimo", "animó", "celebre", "célebre", "celebré", "transito", "tránsito", "transitó",
              "calculo", "cálculo", "calculó", "valido", "válido", "validó", "hacia", "hacía", "sabana", "sábana", "esta", "estas", "estás", "llego", "llegó",
              "camino", "caminó", "canto", "cantó", "bebe", "bebé", "habito", "hábito", "habitó", "domino", "dominó", "dómino", "seria", "sería", "fabrica", "fábrica"}


def real(w):
    if w in REAL:
        return True
    return bool(_zf) and _zf(w, "es") >= 2.9


def _sub_all(w, a, b):
    out = []
    for m in re.finditer(re.escape(a), w):
        out.append(w[:m.start()] + b + w[m.end():])
    return out


def faltas(w, kinds="bv g h y c r m x tilde"):
    """formas mal escritas de w（sin palabras reales）, en orden de prioridad"""
    ks = kinds.split()
    out = []

    def add(xs):
        for x in xs:
            if x != w and x not in out and not real(x):
                out.append(x)
    for k in ks:
        if k == "bv":
            add(_sub_all(w, "b", "v") + _sub_all(w, "v", "b"))
        elif k == "g":
            add([w[:i] + "j" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "g" and w[i + 1] in "eiéí"])
            add([w[:i] + "g" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "j" and w[i + 1] in "eiéí"])
        elif k == "h":
            if w.startswith("h"):
                add([w[1:]])
            elif w[0] in VOC:
                add(["h" + w])
            add([w[:i] + w[i + 1:] for i in range(1, len(w)) if w[i] == "h" and w[i - 1] != "c"])
        elif k == "y":
            add(_sub_all(w, "ll", "y") + [w[:i] + "ll" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "y" and w[i + 1] in VOC])
        elif k == "c":
            add([w[:i] + "s" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "c" and w[i + 1] in "eiéí"])
            add(_sub_all(w, "z", "s") + [w[:i] + "z" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "c" and w[i + 1] in "eiéí"])
            add([w[:i] + "k" + w[i + 1:] for i in range(len(w) - 1) if w[i] == "c" and w[i + 1] in "aou"])
            add(_sub_all(w, "qu", "k"))
        elif k == "r":
            add(_sub_all(w, "rr", "r"))
            add([w[:i] + "rr" + w[i + 1:] for i in range(1, len(w) - 1) if w[i] == "r" and w[i - 1] in VOC and w[i + 1] in VOC and w[i - 1:i + 1] != "rr"])
        elif k == "m":
            add(_sub_all(w, "mp", "np") + _sub_all(w, "mb", "nb"))
        elif k == "x":
            add(_sub_all(w, "x", "s") + _sub_all(w, "cc", "c"))
        elif k == "tilde":
            b = sin_tilde(w)
            cand = [b] if b != w else []
            for i in range(len(silabas(b))):
                t = pon_tilde(b, i)
                if t:
                    cand.append(t)
            for x in cand:
                if x != w and x not in out and x not in REAL and x not in HOMO_TILDE:
                    out.append(x)
    return out


# ------------------------------------------------------------ conjugación
PERS = ["yo", "tú", "él / ella", "nosotros", "vosotros", "ellos / ellas"]
PERS_N = ["primera persona del singular", "segunda persona del singular", "tercera persona del singular",
          "primera persona del plural", "segunda persona del plural", "tercera persona del plural"]
END = {
    "presente": {"ar": ["o", "as", "a", "amos", "áis", "an"], "er": ["o", "es", "e", "emos", "éis", "en"], "ir": ["o", "es", "e", "imos", "ís", "en"]},
    "pretérito perfecto simple": {"ar": ["é", "aste", "ó", "amos", "asteis", "aron"], "er": ["í", "iste", "ió", "imos", "isteis", "ieron"],
                                  "ir": ["í", "iste", "ió", "imos", "isteis", "ieron"]},
    "pretérito imperfecto": {"ar": ["aba", "abas", "aba", "ábamos", "abais", "aban"], "er": ["ía", "ías", "ía", "íamos", "íais", "ían"],
                             "ir": ["ía", "ías", "ía", "íamos", "íais", "ían"]},
    "presente de subjuntivo": {"ar": ["e", "es", "e", "emos", "éis", "en"], "er": ["a", "as", "a", "amos", "áis", "an"], "ir": ["a", "as", "a", "amos", "áis", "an"]},
}
FUT = ["é", "ás", "á", "emos", "éis", "án"]
COND = ["ía", "ías", "ía", "íamos", "íais", "ían"]
HABER = {"pretérito perfecto compuesto": ["he", "has", "ha", "hemos", "habéis", "han"],
         "pretérito pluscuamperfecto": ["había", "habías", "había", "habíamos", "habíais", "habían"],
         "futuro compuesto": ["habré", "habrás", "habrá", "habremos", "habréis", "habrán"],
         "condicional compuesto": ["habría", "habrías", "habría", "habríamos", "habríais", "habrían"],
         "pretérito perfecto de subjuntivo": ["haya", "hayas", "haya", "hayamos", "hayáis", "hayan"]}
REG_AR = ["cantar", "hablar", "saltar", "bailar", "mirar", "nadar", "comprar", "cocinar", "escuchar", "trabajar", "ayudar", "lavar",
          "pintar", "dibujar", "caminar", "preparar", "viajar", "estudiar", "limpiar", "visitar", "esperar", "regalar", "ganar", "llamar",
          "terminar", "ordenar", "cenar", "desayunar", "contestar", "entrar", "montar", "guardar", "patinar", "saludar"]
REG_ER = ["comer", "beber", "correr", "aprender", "vender", "meter", "responder", "temer", "comprender", "barrer", "toser", "deber", "esconder", "prometer"]
REG_IR = ["vivir", "subir", "partir", "recibir", "compartir", "decidir", "permitir", "existir", "cumplir", "discutir", "unir", "sufrir", "asistir", "añadir"]
REG = REG_AR + REG_ER + REG_IR
IRR = {
    "ser": {"presente": "soy eres es somos sois son", "pretérito perfecto simple": "fui fuiste fue fuimos fuisteis fueron",
            "pretérito imperfecto": "era eras era éramos erais eran", "presente de subjuntivo": "sea seas sea seamos seáis sean"},
    "estar": {"presente": "estoy estás está estamos estáis están", "pretérito perfecto simple": "estuve estuviste estuvo estuvimos estuvisteis estuvieron",
              "presente de subjuntivo": "esté estés esté estemos estéis estén"},
    "ir": {"presente": "voy vas va vamos vais van", "pretérito perfecto simple": "fui fuiste fue fuimos fuisteis fueron",
           "pretérito imperfecto": "iba ibas iba íbamos ibais iban", "presente de subjuntivo": "vaya vayas vaya vayamos vayáis vayan"},
    "tener": {"presente": "tengo tienes tiene tenemos tenéis tienen", "pretérito perfecto simple": "tuve tuviste tuvo tuvimos tuvisteis tuvieron",
              "presente de subjuntivo": "tenga tengas tenga tengamos tengáis tengan", "fut": "tendr"},
    "hacer": {"presente": "hago haces hace hacemos hacéis hacen", "pretérito perfecto simple": "hice hiciste hizo hicimos hicisteis hicieron",
              "presente de subjuntivo": "haga hagas haga hagamos hagáis hagan", "fut": "har", "part": "hecho"},
    "decir": {"presente": "digo dices dice decimos decís dicen", "pretérito perfecto simple": "dije dijiste dijo dijimos dijisteis dijeron",
              "presente de subjuntivo": "diga digas diga digamos digáis digan", "fut": "dir", "part": "dicho"},
    "poder": {"presente": "puedo puedes puede podemos podéis pueden", "pretérito perfecto simple": "pude pudiste pudo pudimos pudisteis pudieron",
              "presente de subjuntivo": "pueda puedas pueda podamos podáis puedan", "fut": "podr"},
    "querer": {"presente": "quiero quieres quiere queremos queréis quieren", "pretérito perfecto simple": "quise quisiste quiso quisimos quisisteis quisieron",
               "presente de subjuntivo": "quiera quieras quiera queramos queráis quieran", "fut": "querr"},
    "venir": {"presente": "vengo vienes viene venimos venís vienen", "pretérito perfecto simple": "vine viniste vino vinimos vinisteis vinieron",
              "presente de subjuntivo": "venga vengas venga vengamos vengáis vengan", "fut": "vendr"},
    "poner": {"presente": "pongo pones pone ponemos ponéis ponen", "pretérito perfecto simple": "puse pusiste puso pusimos pusisteis pusieron",
              "presente de subjuntivo": "ponga pongas ponga pongamos pongáis pongan", "fut": "pondr", "part": "puesto"},
    "saber": {"presente": "sé sabes sabe sabemos sabéis saben", "pretérito perfecto simple": "supe supiste supo supimos supisteis supieron",
              "presente de subjuntivo": "sepa sepas sepa sepamos sepáis sepan", "fut": "sabr"},
    "salir": {"presente": "salgo sales sale salimos salís salen", "presente de subjuntivo": "salga salgas salga salgamos salgáis salgan", "fut": "saldr"},
    "traer": {"presente": "traigo traes trae traemos traéis traen", "pretérito perfecto simple": "traje trajiste trajo trajimos trajisteis trajeron",
              "presente de subjuntivo": "traiga traigas traiga traigamos traigáis traigan"},
    "dar": {"presente": "doy das da damos dais dan", "pretérito perfecto simple": "di diste dio dimos disteis dieron",
            "presente de subjuntivo": "dé des dé demos deis den"},
    "ver": {"presente": "veo ves ve vemos veis ven", "pretérito perfecto simple": "vi viste vio vimos visteis vieron",
            "pretérito imperfecto": "veía veías veía veíamos veíais veían", "presente de subjuntivo": "vea veas vea veamos veáis vean", "part": "visto"},
    "escribir": {"part": "escrito"}, "abrir": {"part": "abierto"}, "romper": {"part": "roto"}, "volver": {"part": "vuelto"},
}
TIEMPOS_S = ["presente", "pretérito perfecto simple", "pretérito imperfecto", "futuro simple", "condicional simple", "presente de subjuntivo"]
TIEMPOS_C = list(HABER)


def grupo(v):
    return v[-2:]


def participio(v):
    if v in IRR and "part" in IRR[v]:
        return IRR[v]["part"]
    if v == "ir":
        return "ido"
    b, g = v[:-2], grupo(v)
    if g == "ar":
        return b + "ado"
    return b + ("ído" if b and b[-1] in "aeo" else "ido")


def gerundio(v):
    irr = {"ir": "yendo", "decir": "diciendo", "venir": "viniendo", "poder": "pudiendo", "leer": "leyendo", "traer": "trayendo", "oír": "oyendo"}
    if v in irr:
        return irr[v]
    b, g = v[:-2], grupo(v)
    return b + ("ando" if g == "ar" else "iendo")


def conj(v, t, p):
    """forma de v en el tiempo t y la persona p（0〜5）"""
    if t in HABER:
        return HABER[t][p] + " " + participio(v)
    d = IRR.get(v, {})
    if t in d:
        return d[t].split()[p]
    if t in ("futuro simple", "condicional simple"):
        st = d.get("fut", v)
        return st + (FUT if t == "futuro simple" else COND)[p]
    b, g = v[:-2], grupo(v)
    return b + END[t][g][p]


def plural(n):
    """plural de un sustantivo o adjetivo（reglas escolares）"""
    excp = {"lápiz": "lápices", "pez": "peces", "luz": "luces", "voz": "voces", "nariz": "narices", "cruz": "cruces", "raíz": "raíces",
            "examen": "exámenes", "joven": "jóvenes", "virgen": "vírgenes", "imagen": "imágenes", "origen": "orígenes", "carácter": "caracteres",
            "régimen": "regímenes", "espécimen": "especímenes", "crisis": "crisis", "lunes": "lunes", "martes": "martes", "virus": "virus",
            "paraguas": "paraguas", "tórax": "tórax", "sofá": "sofás", "mamá": "mamás", "papá": "papás", "menú": "menús", "rubí": "rubíes",
            "jabalí": "jabalíes", "esquí": "esquís", "bambú": "bambúes", "champú": "champús", "rey": "reyes", "ley": "leyes", "buey": "bueyes"}
    if n in excp:
        return excp[n]
    if n[-1] in "aeiou":
        return n + "s"
    if n.endswith("z"):
        return n[:-1] + "ces"
    s = n + "es"
    # la sílaba tónica se mantiene: camión → camiones, inglés → ingleses
    if any(c in n for c in "áéíóú") and clase(n) == "aguda":
        return sin_tilde(n) + "es"
    return s
