# -*- coding: utf-8 -*-
"""
Italia / Italiano（国語）。country `it`、subject `italiano`（name「Italiano」）、grade classe-prima〜quinta-liceo（13 学年）。
  primaria・secondaria di primo grado: Indicazioni nazionali per il curricolo（italiano, 2012; nuove Indicazioni DM 221/2025 dalla classe prima nel 2026/27）
  liceo: Indicazioni nazionali per i licei, DM 211/2010（lingua e letteratura italiana）
単元は it_it1（classe prima・seconda）・it_it3（terza・quarta）・it_it5（quinta）・it_it6（media）・it_it9（prima・seconda liceo）・it_it11（terza〜quinta liceo）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [passi], a)], mist[(errore, correzione)], faq[(q, a)], sets=lambda K: [(serie, [(maker, n)])] × 5)
  K は it_ita.KF（it_sci.K の P・G・TF・B に F(fn, *args)）。std5(K, [3 parti], TFt, TFf, topic, mix=) は 3 parti + Esercizi misti + Vero o falso?
  python3 it_ita.py classe-terza [slug|番号 …]   seed は 198000 + 100 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import it_common
from it_sci import K, nbn, ok_text, example, table
import it_sci as _is

UPDATED = "2026-12-14"
GRADES = {"classe-prima": 1, "classe-seconda": 2, "classe-terza": 3, "classe-quarta": 4, "classe-quinta": 5,
          "prima-media": 6, "seconda-media": 7, "terza-media": 8,
          "prima-liceo": 9, "seconda-liceo": 10, "terza-liceo": 11, "quarta-liceo": 12, "quinta-liceo": 13}
NAME = {"classe-prima": "classe prima", "classe-seconda": "classe seconda", "classe-terza": "classe terza", "classe-quarta": "classe quarta",
        "classe-quinta": "classe quinta", "prima-media": "prima media", "seconda-media": "seconda media", "terza-media": "terza media",
        "prima-liceo": "prima liceo", "seconda-liceo": "seconda liceo", "terza-liceo": "terza liceo", "quarta-liceo": "quarta liceo", "quinta-liceo": "quinta liceo"}
MODULE = {"classe-prima": "it_it1", "classe-seconda": "it_it1", "classe-terza": "it_it3", "classe-quarta": "it_it3", "classe-quinta": "it_it5",
          "prima-media": "it_it6", "seconda-media": "it_it6", "terza-media": "it_it6",
          "prima-liceo": "it_it9", "seconda-liceo": "it_it9", "terza-liceo": "it_it11", "quarta-liceo": "it_it11", "quinta-liceo": "it_it11"}
DOM = {"A": "Ascolto e parlato", "L": "Lettura", "S": "Scrittura", "V": "Acquisizione ed espansione del lessico ricettivo e produttivo",
       "G": "Elementi di grammatica esplicita e riflessione sugli usi della lingua"}
DOM_LY = {"A": "Lingua", "S": "Lingua", "V": "Lingua", "G": "Lingua", "L": "Letteratura"}
STD_URL = it_common.STD_URL
STD_URL_LY = it_common.STD_URL_LICEI


def stage(n):
    return 1 if n <= 3 else 2 if n <= 5 else 3 if n <= 8 else 4


SCHOOL = {1: "scuola primaria", 2: "scuola primaria", 3: "scuola secondaria di primo grado"}
TAIL = {1: " (sintesi degli obiettivi di apprendimento di italiano al termine della classe terza della scuola primaria, Indicazioni nazionali)",
        2: " (sintesi degli obiettivi di apprendimento di italiano al termine della classe quinta della scuola primaria, Indicazioni nazionali)",
        3: " (sintesi degli obiettivi di apprendimento di italiano al termine della classe terza della scuola secondaria di primo grado, Indicazioni nazionali)",
        4: " (sintesi degli obiettivi specifici di apprendimento di lingua e letteratura italiana, Indicazioni nazionali per i licei, DM 211/2010)"}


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
    """('Nome', rows, fwd, back[, dict(kw)]) | ('Nome', {gruppo: [..]}[, pos, neg]) | ('Nome', [(maker, n)])"""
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
    out.append(("Esercizi misti", mix))
    out.append(("Vero o falso?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def esc(t):
    t = _is.esc(t)
    return t


def lesson(think, examples, mist):
    h = "<h2>Come si fa</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(examples)
    h += "<h2>Errori frequenti</h2>" + table(["Errore frequente", "Che cosa ricordare"], mist)
    return h


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(198000 + 100 * n + sort)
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
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    st = stage(n)
    gname = NAME[grade]
    if st == 4:
        dom = DOM_LY[u["dom"]]
        code = "Indicazioni nazionali per i licei · Lingua e letteratura italiana · %s" % dom
    else:
        dom = DOM[u["dom"]]
        code = "Indicazioni nazionali · Italiano, %s · %s" % (SCHOOL[st], dom)
    seo = "%s – Italiano %s: schede ed esercizi con soluzioni" % (u["short"], gname)
    write_unit("it", "italiano", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL_LY if st == 4 else STD_URL, "standard_text": u["std"] + TAIL[st],
        "meta_desc": "%s in italiano (%s): %s. 100 esercizi con soluzioni e spiegazioni online e una scheda da stampare con le soluzioni." % (u["short"], gname, u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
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
    import it_ita
    it_ita.main()
