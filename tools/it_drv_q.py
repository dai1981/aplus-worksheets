# -*- coding: utf-8 -*-
"""Domande con immagine per i quiz della patente B (drv.py it): segnali, semafori e segnaletica orizzontale."""
from sci_common import item
import it_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["un segnale di pericolo", "un segnale di divieto", "un segnale di obbligo", "un segnale di indicazione", "un segnale di precedenza"]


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
        q = R.choice(["Che cosa significa questo segnale?", "Che cosa indica questo segnale?", "Qual è il significato di questo segnale?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w],
                    "È il segnale «%s»: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Vedi questo segnale. Che cosa fai?", "Come ti comporti davanti a questo segnale?", "Che cosa devi fare con questo segnale?"])
        return item(S.one(k) + q, a, w, "Il segnale «%s» indica che %s. %s" % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Come si chiama questo segnale?", "Qual è il nome di questo segnale?"]), a, w,
                    "È il segnale «%s»: %s." % (a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "A quale gruppo appartiene questo segnale?", cap(a), [cap(x) for x in w[:3]],
                    "Il segnale «%s» è %s." % (S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    """Quale segnale significa …? quattro segnali da A a D"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Quale segnale significa: «%s»?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Il segnale %s è «%s». Gli altri: %s." % (letter, S.SIGNS[k]["name"],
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
        it = item("Quale di questi segnali è %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Il segnale %s («%s») è %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                                   " ".join("%s è %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='due segnali' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Quali nomi corrispondono ai segnali 1 e 2?" + svg, ans, w,
                  "Il segnale 1 è «%s»: %s. Il segnale 2 è «%s»: %s." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("un triangolo con il vertice in alto e il bordo rosso", "segnala un pericolo"),
          ("un cerchio con il bordo rosso", "vieta qualcosa"),
          ("un cerchio con il fondo blu, senza bordo rosso", "obbliga a fare qualcosa, per esempio a seguire una direzione"),
          ("un ottagono rosso", "impone di fermarsi (STOP)"),
          ("un triangolo con il vertice in basso", "impone di dare la precedenza"),
          ("un quadrato giallo appoggiato su un vertice, bordato di bianco", "indica una strada con diritto di precedenza"),
          ("un quadrato o un rettangolo con il fondo blu", "dà un’indicazione, per esempio un parcheggio o un senso unico")]
COLOURS = [("un cartello di direzione con il fondo verde", "indica la direzione per l’autostrada"),
           ("un cartello di direzione con il fondo blu", "indica la direzione su una strada extraurbana"),
           ("un cartello di direzione con il fondo bianco", "indica una località all’interno del centro abitato"),
           ("un cartello con il fondo giallo", "segnala una situazione temporanea, per esempio lavori o una deviazione"),
           ("un cartello con il fondo marrone", "indica un luogo di interesse turistico o culturale"),
           ("un cartello bianco con il nome di un comune", "segna l’inizio di un centro abitato")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Un segnale ha questa forma: %s. Che cosa ti indica?" % s, cap(m), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [x[1] for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("Che cosa significa %s?" % s, cap(m), [cap(x) for x in w[:3]], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Quale cartello %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- semafori ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Passare senza rallentare, perché hai sempre la precedenza.",
                                                              "Avanzare piano fino al centro dell’incrocio."], act)
        return item(S.light_svg(st) + "Il semaforo è come nell’immagine. Che cosa fai?", act, w,
                    "In Italia l’ordine è verde, giallo, rosso e poi di nuovo verde (non c’è la fase rosso e giallo insieme). %s" % act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key] + ["La luce gialla lampeggiante"]
    R.shuffle(w)
    return item(S.light_svg(st) + "Quale luce mostra questo semaforo?", cap(nm), w[:3], "È %s. %s" % (nm, act))


SEQ = ["verde", "giallo", "rosso", "verde"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[i + 1])
    w = [x for x in ["Rosso", "Rosso e giallo insieme", "Verde", "Giallo", "Giallo lampeggiante"] if x != a]
    R.shuffle(w)
    return item("In un semaforo normale, quale luce si accende subito dopo il %s?" % SEQ[i], a, w[:3],
                "L’ordine è verde, giallo, rosso e poi di nuovo verde. In Italia non c’è la fase rosso e giallo.")


DAVANTI = ["un trattore lento", "un camion", "un ciclista", "una mietitrebbia", "un autobus", "un camper", "un’ape (motocarro)"]
SCOPO = [("sorpassarlo", "sorpassare"), ("svoltare a sinistra in una strada di campagna", "svoltare a sinistra"), ("fare inversione", "fare inversione")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    want, nm = R.choice(SCOPO)
    v = R.choice(DAVANTI)
    a = "Sì, se non c’è pericolo" if ok else "No, non posso oltrepassare questa striscia"
    w = [x for x in ["Sì, se non c’è pericolo", "No, non posso oltrepassare questa striscia",
                     "Sì, ma con le luci di emergenza accese", "Sì, se prima suono il clacson"] if x != a]
    return item(S.centre_svg(k) + "Sei nell’auto blu, dietro %s. Al centro della carreggiata c’è %s. Vuoi %s. Puoi oltrepassare la striscia?"
                % (v, S.CENTRE[k][0], want), a, w,
                "La striscia discontinua si può oltrepassare se non c’è pericolo. La striscia continua non si deve mai oltrepassare, nemmeno per %s; "
                "con due strisce affiancate conta quella dal tuo lato." % nm)
