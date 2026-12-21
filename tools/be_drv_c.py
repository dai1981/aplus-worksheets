# -*- coding: utf-8 -*-
"""Gemeenschappelijke hulpjes voor het Belgische theorie-examen (be-vl, be-fr): tweetalige data omzetten, context, getallen."""
import drv
from be_drv_signs import L, LANG, set_lang
from sci_common import item


def U(cc, *a, **k):
    return drv.U(cc, *a, **k)


def qa(rows):
    """rows: (q_nl, q_fr, a_nl, a_fr, [w_nl], [w_fr], e_nl, e_fr)"""
    return [(L(r[0], r[1]), L(r[2], r[3]), L(r[4], r[5]), L(r[6], r[7])) for r in rows]


def tf(rows):
    return [L(a, b) for a, b in rows]


def pairs(rows):
    """rows: (s_nl, s_fr, a_nl, a_fr) -> [(s, a)]"""
    return [(L(r[0], r[1]), L(r[2], r[3])) for r in rows]


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts())
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


def pick3d(R, ws, a, n=2):
    """like pick3, but no wrong answer that starts with the same n words as the answer"""
    h = lambda t: " ".join(w.strip(",;.:") for w in t.split()[:n]).lower()
    return pick3(R, [x for x in ws if h(x) != h(a)], a)


def cap(s):
    return s[:1].upper() + s[1:]


def GEN():
    return L(["", "Je rijdt met een personenauto.", "Je hebt een voorlopig rijbewijs.", "Je rijdt met twee passagiers.", "Je rijdt met een geleende auto.",
              "Je oefent met je begeleider.", "Je oefent met je rij-instructeur.", "Je bent op weg naar je werk.", "Je rijdt in een onbekende stad."],
             ["", "Tu conduis une voiture.", "Tu as un permis provisoire.", "Tu roules avec deux passagers.", "Tu conduis une voiture empruntée.",
              "Tu t’entraînes avec ton guide.", "Tu t’entraînes avec ton moniteur.", "Tu es en route vers ton travail.", "Tu roules dans une ville inconnue."])


def WX():
    return L(["", "Het is nacht.", "Het regent.", "Het is mistig.", "Het is vroeg in de ochtend.", "De zon verblindt je."],
             ["", "Il fait nuit.", "Il pleut.", "Il y a du brouillard.", "C’est tôt le matin.", "Le soleil t’éblouit."])


def num(x, d=1):
    s = ("%." + str(d) + "f") % x
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return s.replace(".", ",")


def hm(t):
    return ("%d.%02d uur" if LANG[0] == "nl" else "%d h %02d") % (t // 60, t % 60)


def kmh():
    return "km/u" if LANG[0] == "nl" else "km/h"


def scen(rows, tail, expl):
    """rows: (s_nl, s_fr, a_nl, a_fr, [w_nl...], [w_fr...]) -> one situation with its own wrong answers.
    tail and expl are (nl, fr) pairs; expl may contain %s for the answer."""
    def f(R, lv):
        r = R.choice(rows)
        s, a = L(r[0], r[1]), L(r[2], r[3])
        ws = list(L(r[4], r[5]))
        if len(ws) < 3:
            return None
        e = L(*expl)
        return item(s + L(*tail), a, R.sample(ws, 3), e % a if "%s" in e else e)
    return f
