# -*- coding: utf-8 -*-
"""Preguntas con imagen para el examen de manejo en México (drv.py mx): señales, semáforos y rayas."""
from sci_common import item
import mx_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["una señal preventiva", "una señal restrictiva", "una señal informativa", "una señal de obra"]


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


SHAPES = [("un rombo amarillo", "avisa de un peligro o de una situación que viene más adelante"),
          ("una placa blanca con un anillo rojo y una franja roja", "prohíbe algo"),
          ("una placa blanca con un anillo rojo y sin franja", "indica una obligación o una restricción, por ejemplo un límite de velocidad"),
          ("un octágono rojo", "obliga a hacer alto total"),
          ("un triángulo con el vértice hacia abajo", "obliga a ceder el paso"),
          ("un rombo naranja", "avisa de obras o de una desviación"),
          ("un rectángulo verde", "indica la dirección hacia ciudades o caminos")]
COLOURS = [("una señal con el fondo verde", "indica destinos y direcciones en los caminos"),
           ("una señal con el fondo azul", "indica un servicio, como un hospital o una gasolinera"),
           ("una señal con el fondo naranja", "avisa de obras o de una desviación"),
           ("una señal con el fondo café", "indica un sitio turístico o cultural"),
           ("una señal con el fondo amarillo", "avisa de un peligro más adelante")]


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
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Pasar sin reducir la velocidad, porque siempre tienes preferencia.",
                                                              "Avanzar despacio hasta el centro del cruce."], act)
        return item(S.light_svg(st) + "El semáforo está como en la imagen. ¿Qué haces?", act, w,
                    "En México el orden es verde, verde intermitente, amarillo, rojo y otra vez verde. %s" % act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key and x[2] != nm]
    R.shuffle(w)
    return item(S.light_svg(st) + "¿Qué luz muestra este semáforo?", cap(nm), w[:3], "Es %s. %s" % (nm, act))


SEQ = ["verde", "verde intermitente", "amarillo", "rojo", "verde"]


def sequence(R, lv):
    i = R.randrange(4)
    a = cap(SEQ[i + 1])
    w = [x for x in ["Rojo", "Rojo y amarillo a la vez", "Verde", "Amarillo", "Verde intermitente", "Amarillo intermitente"] if x != a]
    R.shuffle(w)
    return item("En un semáforo normal en México, ¿qué luz viene justo después de la luz %s?" % SEQ[i], a, w[:3],
                "El orden habitual es verde, verde intermitente, amarillo, rojo y otra vez verde.")


DELANTE = ["un tractor lento", "un camión de carga", "un ciclista", "una camioneta", "un autobús", "una motocicleta lenta", "un camión de mudanzas"]
OBJ = [("rebasarlo", "rebasar"), ("dar vuelta a la izquierda hacia un camino", "dar vuelta a la izquierda"), ("dar vuelta en U", "dar vuelta en U")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    want, nm = R.choice(OBJ)
    v = R.choice(DELANTE)
    ok = S.may_cross(k)
    a = "Sí, si no hay peligro y el carril contrario está libre" if ok else "No, no puedo cruzar esta raya"
    w = [x for x in ["Sí, si no hay peligro y el carril contrario está libre", "No, no puedo cruzar esta raya", "Sí, con las luces intermitentes encendidas",
                     "Sí, si antes toco el claxon", "Sí, pero solo de noche"] if x != a]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Vas en el auto azul, detrás de %s. En el centro del camino hay %s. Quieres %s. ¿Puedes cruzar la raya?"
                % (v, S.CENTRE[k][0], want), a, w[:3],
                "La raya amarilla discontinua se puede cruzar si no hay peligro. La raya continua no se cruza, por ejemplo para %s; "
                "con una doble raya cuenta la de tu lado." % nm)
