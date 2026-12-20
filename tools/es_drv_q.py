# -*- coding: utf-8 -*-
"""Preguntas con imagen para el test del permiso B (drv.py es): señales, semáforos y marcas viales."""
from sci_common import item
import es_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["una señal de advertencia de peligro", "una señal de prohibición", "una señal de obligación", "una señal de indicación", "una señal de prioridad"]


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["¿Qué significa esta señal?", "¿Qué indica esta señal?", "¿Cuál es el significado de esta señal?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w],
                    "Es la señal «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Ves esta señal. ¿Qué haces?", "¿Cómo debes actuar ante esta señal?", "¿Qué debes hacer al ver esta señal?"])
        return item(S.one(k) + q, a, w, "La señal «%s» indica que %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["¿Cómo se llama esta señal?", "¿Cuál es el nombre de esta señal?"]), a, w,
                    "Es la señal «%s»: %s." % (a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "¿A qué grupo pertenece esta señal?", cap(a), [cap(x) for x in w[:3]],
                    "La señal «%s» es %s." % (S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    """¿Qué señal significa …? cuatro señales de la A a la D"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("¿Qué señal significa: «%s»?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "La señal %s es «%s». Las demás: %s." % (letter, S.SIGNS[k]["name"],
                                                         "; ".join("%s = %s" % ("ABCD"[i], S.SIGNS[x]["name"]) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("¿Cuál de estas señales es %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "La señal %s («%s») es %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                                   " ".join("La %s es %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='dos señales' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("¿Qué nombres corresponden a las señales 1 y 2?" + svg, ans, w,
                  "La señal 1 es «%s»: %s. La señal 2 es «%s»: %s." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("un triángulo con el vértice hacia arriba y el borde rojo", "advierte de un peligro"),
          ("un círculo con el borde rojo", "prohíbe algo"),
          ("un círculo con el fondo azul, sin borde rojo", "obliga a hacer algo, por ejemplo a seguir una dirección"),
          ("un octógono rojo", "obliga a detenerse (STOP)"),
          ("un triángulo con el vértice hacia abajo", "obliga a ceder el paso"),
          ("un cuadrado amarillo apoyado en un vértice, con borde blanco", "indica una calzada con prioridad"),
          ("un cuadrado o un rectángulo con el fondo azul", "da una indicación, por ejemplo un estacionamiento o un sentido único")]
COLOURS = [("un cartel de orientación con el fondo azul", "indica la dirección por una autopista o una autovía"),
           ("un cartel de orientación con el fondo blanco", "indica la dirección por una carretera convencional"),
           ("un cartel con el fondo amarillo", "señala una situación provisional, por ejemplo obras o un desvío"),
           ("un cartel con el fondo marrón", "indica un lugar de interés turístico o cultural"),
           ("un cartel blanco con el nombre de una localidad", "marca la entrada a un poblado")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Una señal tiene esta forma: %s. ¿Qué te indica?" % s, cap(m), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [x[1] for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("¿Qué significa %s?" % s, cap(m), [cap(x) for x in w[:3]], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("¿Qué cartel %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- semáforos ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Pasar sin reducir la velocidad, porque siempre tienes prioridad.",
                                                              "Avanzar despacio hasta el centro del cruce."], act)
        return item(S.light_svg(st) + "El semáforo está como en la imagen. ¿Qué haces?", act, w,
                    "En España el orden es verde, amarillo, rojo y otra vez verde (no hay fase de rojo y amarillo a la vez). %s" % act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key] + ["La luz amarilla intermitente"]
    R.shuffle(w)
    return item(S.light_svg(st) + "¿Qué luz muestra este semáforo?", cap(nm), w[:3], "Es %s. %s" % (nm, act))


SEQ = ["verde", "amarillo", "rojo", "verde"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[i + 1])
    w = [x for x in ["Rojo", "Rojo y amarillo a la vez", "Verde", "Amarillo", "Amarillo intermitente"] if x != a]
    R.shuffle(w)
    return item("En un semáforo normal, ¿qué luz se enciende justo después del %s?" % SEQ[i], a, w[:3],
                "El orden es verde, amarillo, rojo y otra vez verde. En España no hay fase de rojo y amarillo a la vez.")


DELANTE = ["un tractor lento", "un camión", "un ciclista", "una cosechadora", "un autobús", "una autocaravana", "un ciclomotor"]
OBJ = [("adelantarlo", "adelantar"), ("girar a la izquierda hacia un camino", "girar a la izquierda"), ("cambiar de sentido", "cambiar de sentido")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    want, nm = R.choice(OBJ)
    v = R.choice(DELANTE)
    ok = S.may_cross(k)
    bike = v == "un ciclista" and want == "adelantarlo"
    if bike and not ok:
        a = "Sí, para adelantar a un ciclista si hay visibilidad y no hay peligro"
    else:
        a = "Sí, si no hay peligro" if ok else "No, no puedo cruzar esta línea"
    w = [x for x in ["Sí, si no hay peligro", "No, no puedo cruzar esta línea", "Sí, con las luces de emergencia encendidas",
                     "Sí, si antes toco el claxon", "Sí, para adelantar a un ciclista si hay visibilidad y no hay peligro"] if x != a]
    if bike and not ok:
        w = [x for x in w if x != "Sí, si no hay peligro"]
    elif ok:
        w = [x for x in w if not x.startswith("Sí, para adelantar")]
    return item(S.centre_svg(k) + "Vas en el coche azul, detrás de %s. En el centro de la calzada hay %s. Quieres %s. ¿Puedes cruzar la línea?"
                % (v, S.CENTRE[k][0], want), a, w[:3],
                "La línea discontinua se puede cruzar si no hay peligro. La línea continua no se puede cruzar ni pisar, por ejemplo para %s; "
                "con una línea doble cuenta la de tu lado. La única excepción es adelantar a ciclistas cuando hay visibilidad y no hay peligro." % nm)
