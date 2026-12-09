# -*- coding: utf-8 -*-
"""
France / Français（国語）。country `fr`、subject `francais`（name「Français」）、grade cp〜premiere（terminale は philosophie なので作らない）。
  cycle 2（CP・CE1・CE2）: programmes de français, BO n° 41 du 31 octobre 2024
  cycle 3（CM1・CM2・6e）: programmes de français, BO n° 16 du 17 avril 2025
  cycle 4（5e・4e・3e）: programmes de français, arrêté du 18 février 2026, BO n° 10 du 5 mars 2026
  lycée（seconde・première）: programme de français, BO spécial n° 1 du 22 janvier 2019（bac de français en première）
単元は fr_ff1（cp・ce1・ce2）・fr_ff4（cm1・cm2）・fr_ff6（6e・5e）・fr_ff8（4e・3e）・fr_ff10（seconde・premiere）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [steps], a)], mist[(erreur, correction)], faq[(q, a)], sets=lambda K: [(série, [(maker, n)])] × 5)
  K は fr_fra.KF（fr_sci.K の P・G・TF・B に F(fn, *args)）。std5(K, [3 parties], TFt, TFf, topic, mix=) は 3 parties + Exercices mélangés + Vrai ou faux ?
  python3 fr_fra.py ce2 [slug|番号 …]   seed は 165000 + 100 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import fr_common
from fr_sci import K, nbn, ok_text, example
import fr_sci as _fs
import re as _re
_UNQ = [(_re.compile(r"\b([Qq])u’(est (?:un |une |COD|suivi|toujours|sujet)|est-il toujours)"), r"\1ue \2"),
        (_re.compile(r"\b((?:Parce|parce|Pour|pour|Bien|bien|Dès|dès|Afin|Ne…|ne…|Alors|Avant|Après|Sans|Tandis|Si bien) )qu’(exprime|est)"), r"\1que \2"),
        (_re.compile(r"\bd’il chante"), "de il chante")]


def esc(t):
    t = _fs.esc(t)
    for r, b in _UNQ:
        t = r.sub(b, t)
    return t

UPDATED = "2026-12-09"
GRADES = {"cp": 1, "ce1": 2, "ce2": 3, "cm1": 4, "cm2": 5, "6e": 6, "5e": 7, "4e": 8, "3e": 9, "seconde": 10, "premiere": 11}
NAME = {"cp": "CP", "ce1": "CE1", "ce2": "CE2", "cm1": "CM1", "cm2": "CM2", "6e": "6e", "5e": "5e", "4e": "4e", "3e": "3e",
        "seconde": "seconde", "premiere": "première"}
MODULE = {"cp": "fr_ff1", "ce1": "fr_ff1", "ce2": "fr_ff1", "cm1": "fr_ff4", "cm2": "fr_ff4", "6e": "fr_ff6", "5e": "fr_ff6",
          "4e": "fr_ff8", "3e": "fr_ff8", "seconde": "fr_ff10", "premiere": "fr_ff10"}
DOM = {"L": "Lecture et compréhension de l’écrit", "E": "Écriture", "G": "Étude de la langue : grammaire et conjugaison",
       "O": "Étude de la langue : orthographe", "V": "Étude de la langue : lexique", "C": "Culture littéraire et artistique"}
DOM_LY = {"L": "Lecture et culture littéraire", "C": "Lecture et culture littéraire", "E": "Expression écrite et orale",
          "G": "Étude de la langue", "O": "Étude de la langue", "V": "Étude de la langue"}
STD_URL = {2: "https://www.education.gouv.fr/bo/2024/Hebdo41/MENE2415135A",
           3: "https://www.education.gouv.fr/bo/2025/Hebdo16/MENE2504620A",
           4: "https://www.education.gouv.fr/bo/2026/Hebdo10/MENE2602912A",
           5: "https://eduscol.education.gouv.fr/1696/programmes-et-ressources-en-francais-voie-gt"}
TAIL = {2: " (résumé du programme de français du cycle 2, BO n° 41 du 31 octobre 2024)",
        3: " (résumé du programme de français du cycle 3, BO n° 16 du 17 avril 2025)",
        4: " (résumé du programme de français du cycle 4, arrêté du 18 février 2026, BO n° 10 du 5 mars 2026)",
        5: " (résumé du programme de français de seconde et de première générales et technologiques, BO spécial n° 1 du 22 janvier 2019)"}


class KF(K):
    def F(self, fn, *a, **kw):
        R = self

        def mk():
            return fn(R.R, *a, **kw)
        return mk


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, dom
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _part(K_, t):
    """('Nom', rows, fwd, back[, dict(kw)]) | ('Nom', {groupe: [..]}[, pos, neg]) | ('Nom', [(maker, n)])"""
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def std5(K_, parts, tft, tff, topic, mix=None):
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b_, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b_[0][0], 7), (c[0][0], 6)]
    out.append(("Exercices mélangés", mix))
    out.append(("Vrai ou faux ?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def stage(n):
    return 2 if n <= 3 else 3 if n <= 6 else 4 if n <= 9 else 5


def lesson(think, examples, mist):
    h = "<h2>Comment faire</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(examples)
    h += "<h2>Erreurs fréquentes</h2>" + fr_common.table(["Erreur fréquente", "Ce qu’il faut retenir"], mist)
    return fr_common.fp(h)


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(165000 + 100 * n + sort)
    sets = U_.sets(u["sets"](KF(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    u = dict(u, kb=nbn(u["kb"]), ks=nbn(u["ks"]), std=nbn(u["std"]), what=nbn(u["what"]))
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in fq):
        ok_text(fr_common.fp(s), u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    st = stage(n)
    dom = (DOM_LY if st == 5 else DOM)[u["dom"]]
    if st == 5:
        code = "Programme de français de %s · %s" % (NAME[grade], dom)
    else:
        code = "Programme de français du cycle %d · %s" % (st, dom)
    gname = NAME[grade]
    seo = "%s – Français %s : fiches et exercices corrigés" % (u["short"], gname)
    write_unit("fr", "francais", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL[st], "standard_text": fr_common.fp(u["std"] + TAIL[st]),
        "meta_desc": fr_common.fp("%s en français (%s) : %s. 100 exercices corrigés en ligne avec explications et une fiche à imprimer avec corrigé." % (u["short"], gname, u["what"])),
        "key_big": fr_common.fp(u["kb"]), "key_sub": fr_common.fp(u["ks"]), "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        try:
            build(grade, u, i + 1)
        except AssertionError:
            print("FAILED", grade, u["slug"])
            raise
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import fr_fra
    fr_fra.main()
