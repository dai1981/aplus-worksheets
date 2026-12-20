# -*- coding: utf-8 -*-
"""Questions avec image pour le code de la route (drv.py fr) : panneaux, feux et marquages au sol."""
from sci_common import item
import fr_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["un panneau de danger", "un panneau de prescription", "un panneau d’indication", "un panneau d’intersection et de priorité"]


def kind(k):
    return S.GROUP_NAMES.get(S.SIGNS[k]["group"], "un panneau de localisation")


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Que signifie ce panneau ?", "Qu’indique ce panneau ?", "Quel est le sens de ce panneau ?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w],
                    "C’est le panneau %s « %s » : %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Tu vois ce panneau. Que fais-tu ?", "Quel comportement adopter devant ce panneau ?", "Que dois-tu faire à ce panneau ?"])
        return item(S.one(k) + q, a, w, "Le panneau %s « %s » signifie que %s. %s" % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Comment s’appelle ce panneau ?", "Quel est le nom de ce panneau ?"]), a, w,
                    "C’est le panneau %s « %s » : %s." % (S.SIGNS[k]["nr"], a, S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice([x for x in keys if S.SIGNS[x]["group"] in S.GROUP_NAMES])
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "À quelle famille appartient ce panneau ?", cap(a), [cap(x) for x in w[:3]],
                    "Le panneau %s « %s » est %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    """Quel panneau signifie … ? quatre panneaux A à D"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Quel panneau signifie : « %s » ?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Le panneau %s est « %s ». Les autres : %s." % (letter, S.SIGNS[k]["name"],
                                                               " ; ".join("%s = %s" % ("ABCD"[i], S.SIGNS[x]["name"]) for i, x in enumerate(order) if x != k)))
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
        others = [x for x in pool if kind(x) != kk and S.SIGNS[x]["group"] in S.GROUP_NAMES]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Lequel de ces panneaux est %s ?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Le panneau %s (« %s ») est %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                                       " ".join("%s est %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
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
        ans = "1 : %s ; 2 : %s" % (ma, mb)
        w = ["1 : %s ; 2 : %s" % (mb, ma), "1 : %s ; 2 : %s" % (ma, o1), "1 : %s ; 2 : %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='deux panneaux' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Quels noms correspondent aux panneaux 1 et 2 ?" + svg, ans, w,
                  "Le panneau 1 est « %s » : %s. Le panneau 2 est « %s » : %s." % (ma, S.SIGNS[a]["meaning"], mb, S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


def number(keys, per=3):
    """codes des panneaux : A14, B1, AB4…"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        a = S.SIGNS[k]["nr"]
        w = near(R, sorted({S.SIGNS[x]["nr"] for x in keys if S.SIGNS[x]["nr"] != a}), a)
        if not w:
            return None
        used[k] = used.get(k, 0) + 1
        return item(S.one(k) + "Quel est le code officiel de ce panneau ?", "Panneau " + a, ["Panneau " + x for x in w],
                    "« %s » est le panneau %s. La lettre indique la famille : A danger, AB intersection et priorité, B prescription, C indication, E localisation."
                    % (S.SIGNS[k]["name"], a))
    return f


SHAPES = [("un triangle pointe en haut à bord rouge", "il signale un danger"),
          ("un cercle à bord rouge", "il interdit quelque chose"),
          ("un cercle à fond bleu sans bord rouge", "il oblige à faire quelque chose, par exemple à suivre une direction"),
          ("un octogone rouge", "il impose l’arrêt (stop)"),
          ("un triangle pointe en bas", "il impose de céder le passage"),
          ("un losange jaune bordé de blanc", "il indique une route prioritaire"),
          ("un carré ou un rectangle à fond bleu", "il donne une indication, par exemple un parking ou un sens unique")]
COLOURS = [("un panneau de direction à fond bleu", "indique la direction par l’autoroute"),
           ("un panneau de direction à fond vert", "indique un itinéraire principal (grand itinéraire)"),
           ("un panneau de direction à fond blanc", "indique un itinéraire local"),
           ("un panneau à fond jaune", "signale une situation temporaire, par exemple des travaux ou une déviation"),
           ("un panneau à fond marron", "indique un lieu touristique ou culturel"),
           ("un panneau blanc à bord rouge avec un nom de ville", "marque l’entrée d’une agglomération")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Un panneau a cette forme : %s. Que t’indique-t-il ?" % s, cap(m), [cap(x) for x in w[:3]], "%s : %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("Que signifie %s ?" % s, "Il " + m, ["Il " + x[:1].lower() + x[1:] for x in w[:3]], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Quel panneau %s ?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- feux ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["Passer sans ralentir, car tu es toujours prioritaire.",
                                                              "Avancer doucement jusqu’au milieu du carrefour."], act)
        return item(S.light_svg(st) + "Le feu est comme sur l’image. Que fais-tu ?", act, w,
                    "En France, l’ordre est vert, jaune, rouge, puis de nouveau vert (il n’y a pas de phase rouge et jaune). %s" % act)
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key] + ["Le feu jaune clignotant"]
    R.shuffle(w)
    return item(S.light_svg(st) + "Quel signal montre ce feu ?", cap(nm), w[:3], "C’est %s. %s" % (nm, act))


SEQ = ["vert", "jaune", "rouge", "vert"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[i + 1])
    w = [x for x in ["Rouge", "Rouge et jaune ensemble", "Vert", "Jaune", "Jaune clignotant"] if x != a]
    R.shuffle(w)
    return item("Sur un feu tricolore ordinaire, quelle couleur suit directement le %s ?" % SEQ[i], a, w[:3],
                "L’ordre est vert, jaune, rouge, puis de nouveau vert. En France, il n’y a pas de phase rouge et jaune.")


VORNE = ["un tracteur lent", "un camion", "un cycliste", "une moissonneuse-batteuse", "un autocar", "un camping-car", "une voiturette"]
ZIEL = [("le dépasser", "dépasser"), ("tourner à gauche vers un chemin", "tourner à gauche"), ("faire demi-tour", "faire demi-tour")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    want, nm = R.choice(ZIEL)
    v = R.choice(VORNE)
    a = "Oui, si c’est sans danger" if ok else "Non, je ne peux pas franchir cette ligne"
    w = [x for x in ["Oui, si c’est sans danger", "Non, je ne peux pas franchir cette ligne",
                     "Oui, mais avec les feux de détresse", "Oui, si je klaxonne avant"] if x != a]
    return item(S.centre_svg(k) + "Tu es dans la voiture bleue, derrière %s. Au milieu de la chaussée, il y a %s. Tu veux %s. Peux-tu franchir la ligne ?"
                % (v, S.CENTRE[k][0], want), a, w,
                "Une ligne discontinue peut être franchie si c’est sans danger. Une ligne continue ne doit jamais être franchie, même pour %s ; "
                "avec une ligne mixte, c’est la ligne de ton côté qui compte." % nm)
