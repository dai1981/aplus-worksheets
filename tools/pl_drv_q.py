# -*- coding: utf-8 -*-
"""Pytania z rysunkiem do testów na prawo jazdy (drv.py pl): znaki, sygnalizator, linie na jezdni."""
from sci_common import item
import pl_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["znaki ostrzegawcze", "znaki zakazu", "znaki nakazu", "znaki informacyjne"]


SG = {"A": "znak ostrzegawczy", "B": "znak zakazu", "C": "znak nakazu", "D": "znak informacyjny"}


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "%s „%s”" % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"])


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Co oznacza ten znak?", "O czym informuje cię ten znak?", "Jakie jest znaczenie tego znaku?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "To znak %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Widzisz ten znak. Jak należy się zachować?", "Co powinieneś zrobić, gdy widzisz ten znak?", "Które zachowanie jest właściwe przy tym znaku?"])
        return item(S.one(k) + q, a, w, "Znak %s oznacza, że %s. %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["name"])
        w = near(R, [cap(S.SIGNS[x]["name"]) for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Jak nazywa się ten znak?", "Jaką nazwę ma ten znak?"]), a, w,
                    "To znak %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Do jakiej grupy należy ten znak?", cap(a), [cap(x) for x in w[:3]],
                    "Znak %s należy do grupy: %s (seria %s)." % (nm(k), a, S.SIGNS[k]["group"]))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Który znak oznacza: „%s”?%s" % (S.SIGNS[k]["meaning"], S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Znak %s to %s. Pozostałe: %s." % (letter, nm(k), "; ".join("%s – %s" % ("ABCD"[i], nm(x)) for i, x in enumerate(order) if x != k)))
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
        it = item("Który z tych znaków należy do grupy: %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Znak %s (%s) to %s. %s" % (letter, nm(k), SG[S.SIGNS[k]["group"]],
                                              " ".join("%s: %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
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
        ma, mb = cap(S.SIGNS[a]["name"]), cap(S.SIGNS[b]["name"])
        o1, o2 = R.sample([cap(S.SIGNS[x]["name"]) for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='dwa znaki drogowe' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Jakie nazwy mają znaki 1 i 2?" + svg, ans, w,
                  "Znak 1 to %s: %s. Znak 2 to %s: %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


def number(keys, per=3):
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
        return item(S.one(k) + "Jakie oznaczenie ma ten znak w rozporządzeniu o znakach i sygnałach drogowych?", a, w,
                    "„%s” to znak %s." % (cap(S.SIGNS[k]["name"]), a))
    return f


SHAPES = [("trójkąt wierzchołkiem do góry z czerwoną obwódką i żółtym tłem", "ostrzega przed niebezpieczeństwem"),
          ("koło z czerwoną obwódką i białym tłem", "czegoś zabrania"),
          ("niebieskie koło bez czerwonej obwódki", "nakazuje, na przykład kierunek jazdy"),
          ("ośmiokąt", "nakazuje zatrzymać się i ustąpić pierwszeństwa"),
          ("trójkąt wierzchołkiem w dół", "nakazuje ustąpić pierwszeństwa"),
          ("żółty romb z białą obwódką", "informuje, że jedziesz drogą z pierwszeństwem")]
COLOURS = [("tabliczka pod znakiem", "uzupełnia albo ogranicza znaczenie znaku nad nią"),
           ("biała tablica z czarnymi budynkami", "oznacza początek obszaru zabudowanego"),
           ("niebieski kwadrat z białą literą P", "oznacza parking"),
           ("niebieski kwadrat z białym trójkątem i pieszym", "oznacza przejście dla pieszych"),
           ("biało-czerwony słupek z ukośnymi kreskami", "wskazuje odległość do przejazdu kolejowego"),
           ("krzyż św. Andrzeja", "stoi bezpośrednio przed przejazdem kolejowym bez zapór")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Znak drogowy ma taki kształt: %s. Co ci mówi?" % s, cap(m), [cap(x) for x in w[:3]], "%s – taki znak %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("Co oznacza: %s?" % s, cap(m), w[:3], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Który element %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- sygnalizator ----------
def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key], act)
        return item(S.light_svg(st) + "Sygnalizator nadaje %s. Jak należy się zachować?" % nmz, act, w,
                    "Kolejność sygnałów: zielony, żółty, czerwony, czerwony i żółty, potem znowu zielony. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Jaki sygnał nadaje ten sygnalizator?", cap(nmz), [cap(x) for x in w[:3]], "Nadaje %s. %s" % (nmz, act))


SEQ = ["sygnał zielony", "sygnał żółty", "sygnał czerwony", "sygnał czerwony i żółty", "sygnał zielony"]


def sequence(R, lv):
    i = R.randrange(4)
    a = cap(SEQ[i + 1])
    w = [cap(x) for x in ["sygnał czerwony", "sygnał czerwony i żółty", "sygnał zielony", "sygnał żółty", "sygnał żółty migający"] if cap(x) != a]
    R.shuffle(w)
    return item("Który sygnał zapala się na zwykłym sygnalizatorze bezpośrednio po sygnale „%s”?" % SEQ[i].split(" ", 1)[1], a, w[:3],
                "Kolejność: zielony, żółty, czerwony, czerwony i żółty, a potem znowu zielony.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Tak, jeśli można to zrobić bezpiecznie" if ok else "Nie, tej linii nie wolno przekraczać"
    w = ["Nie, tej linii nie wolno przekraczać", "Tak, jeśli można to zrobić bezpiecznie",
         "Tylko gdy kierowca ciągnika da mi znak ręką", "Tak, ale tylko z włączonymi światłami awaryjnymi"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Jedziesz niebieskim samochodem za wolnym ciągnikiem rolniczym. Na środku jezdni jest %s. "
                "Czy możesz najechać na tę linię, żeby wyprzedzić?" % S.CENTRE[k][0], a, w,
                "Linię przerywaną wolno przekroczyć, jeśli jest to bezpieczne. Linii ciągłej nie wolno przekraczać ani po niej jechać; "
                "przy linii jednostronnie przekraczalnej liczy się linia po twojej stronie.")
