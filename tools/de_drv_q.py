# -*- coding: utf-8 -*-
"""Bildfragen für die Führerschein-Theorie (drv.py de): Verkehrszeichen, Ampeln, Fahrbahnmarkierungen."""
from sci_common import item
import de_drv_signs as S
from us_dmv import near, dot, cap

KINDS = ["ein Gefahrzeichen", "ein Vorschriftzeichen", "ein Richtzeichen", "ein Zusatzzeichen"]


def kind(k):
    return S.GROUP_NAMES.get(S.SIGNS[k]["group"], "ein anderes Zeichen")


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = cap(S.SIGNS[k]["meaning"])
        w = near(R, [cap(S.SIGNS[x]["meaning"]) for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Was bedeutet dieses Verkehrszeichen?", "Was zeigt dir dieses Zeichen an?", "Welche Bedeutung hat dieses Zeichen?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w],
                    "Das ist Zeichen %s „%s“: %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], cap(S.SIGNS[k]["meaning"])))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Du siehst dieses Zeichen. Wie verhältst du dich richtig?", "Wie musst du dich bei diesem Zeichen verhalten?",
                      "Was ist bei diesem Zeichen richtig?"])
        return item(S.one(k) + q, a, w, "Zeichen %s „%s“ bedeutet: %s. %s" % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], cap(S.SIGNS[k]["meaning"]), a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Wie heißt dieses Verkehrszeichen?", "Welchen Namen hat dieses Zeichen?"]), a, w,
                    "Das ist Zeichen %s „%s“: %s." % (S.SIGNS[k]["nr"], a, cap(S.SIGNS[k]["meaning"])))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        R.shuffle(w)
        return item(S.one(k) + "Zu welcher Gruppe gehört dieses Zeichen?", cap(a), [cap(x) for x in w[:3]],
                    "Zeichen %s „%s“ ist %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], a))
    return f


def pick(keys, pool, per=4):
    """Welches Zeichen bedeutet …? vier Zeichen A–D"""
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Welches Zeichen bedeutet: „%s“?%s" % (cap(S.SIGNS[k]["meaning"]), S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Zeichen %s ist „%s“. Die anderen: %s." % (letter, S.SIGNS[k]["name"],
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
        others = [x for x in pool if kind(x) != kk and S.SIGNS[x]["group"] in S.GROUP_NAMES]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        letter = "ABCD"[order.index(k)]
        it = item("Welches dieser Zeichen ist %s?%s" % (kk, S.board(order)), letter, [x for x in "ABCD" if x != letter],
                  "Zeichen %s („%s“) ist %s. %s" % (letter, S.SIGNS[k]["name"], kk,
                                                   " ".join("%s ist %s." % ("ABCD"[i], kind(x)) for i, x in enumerate(order) if x != k)))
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='zwei Verkehrszeichen' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Welche Namen gehören zu den Zeichen 1 und 2?" + svg, ans, w,
                  "Zeichen 1 ist „%s“: %s. Zeichen 2 ist „%s“: %s." % (ma, cap(S.SIGNS[a]["meaning"]), mb, cap(S.SIGNS[b]["meaning"])))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


def number(keys, per=3):
    """Zeichennummern: Welche Nummer hat …?"""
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
        return item(S.one(k) + "Unter welcher Nummer steht dieses Zeichen in der StVO?", "Zeichen " + a, ["Zeichen " + x for x in w],
                    "„%s“ ist Zeichen %s." % (S.SIGNS[k]["name"], a))
    return f


SHAPES = [("ein Dreieck mit der Spitze nach oben und rotem Rand", "es warnt vor einer Gefahr"),
          ("ein Kreis mit rotem Rand", "es verbietet etwas"),
          ("ein blauer Kreis ohne roten Rand", "es schreibt etwas vor, zum Beispiel eine Fahrtrichtung"),
          ("ein Achteck", "du musst anhalten und Vorfahrt gewähren"),
          ("ein Dreieck mit der Spitze nach unten", "du musst Vorfahrt gewähren"),
          ("eine gelbe Raute mit weißem Rand", "du bist auf einer Vorfahrtstraße")]
COLOURS = [("ein blauer Wegweiser", "zeigt den Weg auf der Autobahn"), ("ein gelber Wegweiser", "zeigt den Weg auf Bundes- und Landstraßen"),
           ("ein brauner Wegweiser", "weist auf eine touristische Sehenswürdigkeit hin"), ("eine gelbe Ortstafel", "zeigt den Anfang einer geschlossenen Ortschaft"),
           ("ein Zeichen mit gelbem Grund an einer Baustelle", "gilt vorübergehend und geht anderen Zeichen vor"),
           ("ein weißes Schild unter einem Verkehrszeichen", "ist ein Zusatzzeichen und ergänzt oder beschränkt das Zeichen darüber")]


def shape(R, lv):
    if R.random() < 0.45:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Ein Verkehrszeichen hat diese Form: %s. Was sagt es dir?" % s, cap(m), [cap(x) for x in w[:3]],
                    "%s: %s." % (cap(s), m))
    s, m = R.choice(COLOURS)
    if R.random() < 0.5:
        w = [cap(x[1]) for x in COLOURS if x[0] != s]
        R.shuffle(w)
        return item("Welche Aussage passt zu diesem Zeichen: %s?" % s, cap(m), w[:3], "%s %s." % (cap(s), m))
    w = [cap(x[0]) for x in COLOURS if x[0] != s]
    R.shuffle(w)
    return item("Welches Zeichen %s?" % m, cap(s), w[:3], "%s %s." % (cap(s), m))


# ---------- Ampeln ----------
def lights(R, lv):
    key, st, nm, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key], act)
        return item(S.light_svg(st) + "Die Ampel zeigt %s. Wie verhältst du dich?" % nm, act, w,
                    "Die Reihenfolge ist Grün, Gelb, Rot, Rot und Gelb, dann wieder Grün. %s" % act)
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Was zeigt diese Ampel?", cap(nm), [cap(x) for x in w[:3]], "Sie zeigt %s. %s" % (nm, act))


SEQ = ["Grün", "Gelb", "Rot", "Rot und Gelb", "Grün"]


def sequence(R, lv):
    i = R.randrange(4)
    a = SEQ[i + 1]
    w = [x for x in ["Rot", "Rot und Gelb", "Grün", "Gelb", "Gelbes Blinklicht"] if x != a]
    R.shuffle(w)
    return item("Welches Lichtzeichen folgt an einer normalen Ampel direkt auf „%s“?" % SEQ[i], a, w[:3],
                "Die Reihenfolge ist Grün, Gelb, Rot, Rot und Gelb und dann wieder Grün.")


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Ja, wenn es gefahrlos möglich ist" if ok else "Nein, die Linie darf ich nicht überfahren"
    w = ["Nein, die Linie darf ich nicht überfahren", "Ja, wenn es gefahrlos möglich ist",
         "Nur wenn der Lkw-Fahrer mir ein Zeichen gibt", "Ja, aber nur mit Warnblinklicht"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Du fährst im blauen Auto hinter einem langsamen Traktor. In der Mitte ist %s. Darfst du zum Überholen über die Linie fahren?"
                % S.CENTRE[k][0], a, w,
                "Eine Leitlinie (unterbrochen) darf überfahren werden, wenn es gefahrlos ist. Eine durchgezogene Linie (Fahrstreifenbegrenzung) "
                "darf nicht überfahren werden; bei einer einseitigen Linie gilt die Linie auf deiner Seite.")
