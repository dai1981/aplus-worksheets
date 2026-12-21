# -*- coding: utf-8 -*-
"""Beeldvragen / questions avec images pour le theorie-examen in België (drv.py be-vl, be-fr): borden, lichten, strepen."""
from sci_common import item
import be_drv_signs as S
from be_drv_signs import L
from us_dmv import near, dot, cap


def q_(nl, fr):
    return lambda R: R.choice(L(nl, fr))


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.mean(k))
        w = near(R, [cap(S.mean(x)) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(L(["Wat betekent dit verkeersbord?", "Wat zegt dit verkeersbord je?", "Welke betekenis heeft dit bord?"],
                       ["Que signifie ce panneau ?", "Que t’indique ce panneau ?", "Quelle est la signification de ce panneau ?"]))
        return item(S.one(k) + q, dot(a), [dot(x) for x in w],
                    L("Dit is het bord %s „%s”: %s.", "C’est le signal %s « %s » : %s.") % (S.SIGNS[k]["code"], S.nm(k), S.mean(k)))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.act(k)
        w = near(R, [S.act(x) for x in pool if x != k and S.act(x) != a], a)
        if not w:
            return None
        q = R.choice(L(["Je ziet dit bord. Wat doe je?", "Hoe gedraag je je bij dit verkeersbord?", "Wat is juist bij dit bord?"],
                       ["Tu vois ce panneau. Que fais-tu ?", "Comment dois-tu te comporter devant ce panneau ?", "Que faut-il faire devant ce panneau ?"]))
        return item(S.one(k) + q, a, w, L("Het bord „%s” betekent: %s. %s", "Le signal « %s » signifie : %s. %s") % (S.nm(k), S.mean(k), a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.nm(k))
        w = near(R, [cap(S.nm(x)) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(L(["Hoe heet dit verkeersbord?", "Welke naam heeft dit bord?"], ["Comment s’appelle ce panneau ?", "Quel est le nom de ce panneau ?"])),
                    a, w, L("Dit is het bord %s „%s”: %s.", "C’est le signal %s « %s » : %s.") % (S.SIGNS[k]["code"], S.nm(k), S.mean(k)))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = S.gname(S.SIGNS[k]["group"])
        w = [S.gname(g) for g in S.GROUP_NAMES if S.gname(g) != a]
        R.shuffle(w)
        return item(S.one(k) + L("Tot welke groep behoort dit bord?", "À quel groupe appartient ce panneau ?"), cap(a), [cap(x) for x in w[:3]],
                    L("Het bord „%s” (%s) is %s.", "Le signal « %s » (%s) est %s.") % (S.nm(k), S.SIGNS[k]["code"], a))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.mean(x) != S.mean(k)]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item(L("Welk bord betekent: „%s”?", "Quel panneau signifie : « %s » ?") % cap(S.mean(k)) + S.board(order), letter, [x for x in "ABCD" if x != letter],
                  L("Bord %s is „%s”. De andere: %s.", "Le panneau %s est « %s ». Les autres : %s.") % (letter, S.nm(k),
                    "; ".join("%s = %s" % ("ABCD"[i], S.nm(x)) for i, x in enumerate(order) if x != k)))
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
        g = S.SIGNS[k]["group"]
        others = [x for x in pool if S.SIGNS[x]["group"] != g]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        kk = S.gname(g)
        it = item(L("Welk van deze borden is %s?", "Lequel de ces panneaux est %s ?") % kk + S.board(order), letter, [x for x in "ABCD" if x != letter],
                  L("Bord %s („%s”) is %s. %s", "Le panneau %s (« %s ») est %s. %s") % (letter, S.nm(k), kk,
                    " ".join(L("%s is %s.", "%s est %s.") % ("ABCD"[i], S.gname(S.SIGNS[x]["group"])) for i, x in enumerate(order) if x != k)))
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
        ma, mb = S.nm(a), S.nm(b)
        o1, o2 = R.sample([S.nm(x) for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='%s' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (L("twee verkeersborden", "deux panneaux"), S.sign(a), S.sign(b),
                                                                                     S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item(L("Welke namen horen bij de borden 1 en 2?", "Quels noms correspondent aux panneaux 1 et 2 ?") + svg, ans, w,
                  L("Bord 1 is „%s”: %s. Bord 2 is „%s”: %s.", "Le panneau 1 est « %s » : %s. Le panneau 2 est « %s » : %s.") % (ma, S.mean(a), mb, S.mean(b)))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [(("een driehoek met de punt naar boven en een rode rand", "un triangle pointe en haut avec un bord rouge"), ("het waarschuwt voor een gevaar", "il avertit d’un danger")),
          (("een ronde schijf met een rode rand", "un disque avec un bord rouge"), ("het verbiedt of beperkt iets", "il interdit ou limite quelque chose")),
          (("een blauwe ronde schijf zonder rode rand", "un disque bleu sans bord rouge"), ("het legt iets op, bijvoorbeeld een richting", "il impose quelque chose, par exemple une direction")),
          (("een achthoek", "un octogone"), ("je moet stoppen en voorrang verlenen", "tu dois t’arrêter et céder le passage")),
          (("een driehoek met de punt naar beneden", "un triangle pointe en bas"), ("je moet voorrang verlenen", "tu dois céder le passage")),
          (("een geel vierkant op zijn punt met een witte rand", "un carré jaune sur pointe avec un bord blanc"), ("je rijdt op een voorrangsweg", "tu roules sur une route prioritaire")),
          (("een blauw vierkant of rechthoekig bord", "un panneau bleu carré ou rectangulaire"), ("het geeft een aanwijzing of informatie", "il donne une indication ou une information"))]


def shape(R, lv):
    s, m = R.choice(SHAPES)
    s, m = L(*s), L(*m)
    if R.random() < 0.5:
        w = [L(*x[1]) for x in SHAPES if L(*x[0]) != s]
        R.shuffle(w)
        return item(L("Een verkeersbord heeft deze vorm: %s. Wat zegt het je?", "Un panneau a cette forme : %s. Que t’indique-t-il ?") % s, cap(m), [cap(x) for x in w[:3]],
                    "%s: %s." % (cap(s), m))
    w = [cap(L(*x[0])) for x in SHAPES if L(*x[0]) != s]
    R.shuffle(w)
    return item(L("Welke vorm heeft een bord dat zegt: %s?", "Quelle forme a un panneau qui dit : %s ?") % m, cap(s), w[:3], "%s: %s." % (cap(s), m))


def lights(R, lv):
    key, st, nm_, act = R.choice(S.LIGHTS)
    nm_, act = L(*nm_), L(*act)
    if R.random() < 0.6:
        w = near(R, [L(*x[3]) for x in S.LIGHTS if x[0] != key] + [L("Doorrijden, want het wordt zo weer groen.", "Passer, car le feu va bientôt redevenir vert.")], act)
        return item(S.light_svg(st) + L("Je ziet een %s. Wat doe je?", "Tu vois un %s. Que fais-tu ?") % nm_, act, w,
                    L("De volgorde is groen, oranje, rood. %s", "L’ordre est vert, orange, rouge. %s") % act)
    w = [L(*x[2]) for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + L("Wat toont dit verkeerslicht?", "Que montre ce feu ?"), cap(nm_), [cap(x) for x in w[:3]],
                L("Het toont %s. %s", "Il montre un %s. %s") % (nm_, act))


def sequence(R, lv):
    seq = L(["groen", "oranje", "rood"], ["vert", "orange", "rouge"])
    i = R.randrange(2)
    a = seq[i + 1]
    w = L(["groen", "oranje", "rood", "knipperend groen", "rood en oranje samen"], ["vert", "orange", "rouge", "vert clignotant", "rouge et orange ensemble"])
    w = [x for x in w if x not in (a, seq[i])]
    R.shuffle(w)
    return item(L("Welk licht volgt in België direct op „%s”?", "Quel feu suit directement le « %s » en Belgique ?") % seq[i], cap(a), [cap(x) for x in w[:3]],
                L("De volgorde is groen, oranje, rood. Er is geen rood en oranje samen.", "L’ordre est vert, orange, rouge. Il n’y a pas de rouge et orange ensemble."))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = L("Ja, als het veilig kan", "Oui, si c’est sans danger") if ok else L("Nee, die streep mag ik niet overschrijden", "Non, je ne peux pas franchir cette ligne")
    w = [L("Nee, die streep mag ik niet overschrijden", "Non, je ne peux pas franchir cette ligne"), L("Ja, als het veilig kan", "Oui, si c’est sans danger"),
         L("Alleen als de trekker me een teken geeft", "Seulement si le tracteur me fait signe"), L("Ja, maar alleen met de knipperlichten aan", "Oui, mais seulement avec les feux de détresse")]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + L("Je rijdt in de blauwe auto achter een trage trekker. In het midden is %s. Mag je over de streep om in te halen?",
                                    "Tu roules dans la voiture bleue derrière un tracteur lent. Au milieu, il y a %s. Peux-tu franchir la ligne pour dépasser ?") % S.centre_name(k),
                a, w, L("Een onderbroken streep mag je overschrijden als het veilig is. Een doorlopende streep nooit; bij twee strepen naast elkaar geldt de streep aan jouw kant.",
                        "Une ligne discontinue peut être franchie si c’est sans danger. Une ligne continue jamais ; avec deux lignes côte à côte, c’est la ligne de ton côté qui compte."))
