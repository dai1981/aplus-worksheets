# -*- coding: utf-8 -*-
"""
España / Lengua Castellana y Literatura（国語）。country `es`、subject `lengua`（name「Lengua Castellana y Literatura」）。LOMLOE。
  1.º〜6.º de Primaria: Real Decreto 157/2022（bloques: Las lenguas y sus hablantes, Comunicación, Educación literaria, Reflexión sobre la lengua）
  1.º〜4.º de ESO: Real Decreto 217/2022、1.º・2.º de Bachillerato: Real Decreto 243/2022（Lengua Castellana y Literatura I・II）
単元は es_ll1（1.º・2.º）・es_ll3（3.º・4.º）・es_ll5（5.º・6.º）・es_ll7（1.º・2.º ESO）・es_ll9（3.º・4.º ESO）・es_ll11（Bachillerato）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [pasos], resp)], mist[(error, corrección)], faq[(q, a)], sets=lambda K: [...])
  K は es_len.KL（es_sci.K の P・G・TF・B に F(fn, *args)）。std5(K, [3 partes], verdaderas, [(falsa, corrección)], tema, mix=)
    parte: ("Nombre", rows, fwd, back[, dict]) | ("Nombre", {grupo: [..]}[, pos, neg]) | ("Nombre", [(maker, n)])
  python3 es_len.py 3-primaria [slug|número …]   seed は 168000 + 100 × n + número
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import es_common
from es_sci import K, it, esc, ok_text, nbn, example, table, GRADES, NAME

UPDATED = "2026-12-14"
MODULE = {"1-primaria": "es_ll1", "2-primaria": "es_ll1", "3-primaria": "es_ll3", "4-primaria": "es_ll3", "5-primaria": "es_ll5",
          "6-primaria": "es_ll5", "1-eso": "es_ll7", "2-eso": "es_ll7", "3-eso": "es_ll9", "4-eso": "es_ll9",
          "1-bachillerato": "es_ll11", "2-bachillerato": "es_ll11"}
DOM = {"G": "Reflexión sobre la lengua: gramática", "O": "Reflexión sobre la lengua: ortografía", "V": "Reflexión sobre la lengua: léxico",
       "L": "Comunicación: comprensión lectora", "E": "Comunicación: textos y discurso", "C": "Educación literaria",
       "H": "Las lenguas y sus hablantes"}
CICLO = {1: "primer ciclo", 2: "primer ciclo", 3: "segundo ciclo", 4: "segundo ciclo", 5: "tercer ciclo", 6: "tercer ciclo"}
SUBJ = "Lengua Castellana y Literatura"


class KL(K):
    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["¿Qué afirmación sobre %s es verdadera?", "¿Qué frase sobre %s es correcta?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["¿Qué afirmación sobre %s es falsa?", "¿Qué frase sobre %s es incorrecta?"]) % topic
            return it(stem, f, w, "Es falso: %s %s" % (f[0].lower() + f[1:] if not f[1:2].isupper() else f, c))
        return mk

    def F(self, fn, *a, **kw):
        R = self

        def mk():
            return fn(R.R, *a, **kw)
        return mk


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, dom
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = dict(t[4]) if len(t) > 4 else {}
    if "match" not in kw and any(str(r[0]).rstrip().endswith((".", "?", "!", "»")) for r in t[1]):
        kw["match"] = False           # oraciones: sin «¿Qué pareja es correcta?»
    if "fe" not in kw and any(str(r[0]).rstrip().endswith((".", "?", "!", "»")) for r in t[1]):
        kw["fe"] = "{v}: {k}"
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def std5(K_, parts, tft, tff, topic, mix=None):
    for s in tft + [a for a, _ in tff]:
        assert s.endswith((".", "!", "?")), s
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b_, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b_[0][0], 7), (c[0][0], 6)]
    out.append(("Ejercicios variados", mix))
    out.append(("¿Verdadero o falso?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def lesson(think, examples, mist):
    h = "<h2>Cómo se hace</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(examples)
    h += "<h2>Errores frecuentes</h2>" + table(["Error frecuente", "Lo que hay que recordar"], mist)
    return h


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(168000 + 100 * n + sort)
    sets = U_.sets(u["sets"](KL(U_.R)))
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
    dom = DOM[u["dom"]]
    gname = NAME[grade]
    if n <= 6:
        code = "LOMLOE Primaria (%s) · %s" % (CICLO[n], dom)
        tail = " (resumen de los saberes básicos de Lengua Castellana y Literatura, %s de Primaria, Real Decreto 157/2022)" % CICLO[n]
        url = es_common.STD_URL
    elif n <= 10:
        code = "LOMLOE ESO · %s" % dom
        tail = " (resumen de los saberes básicos de Lengua Castellana y Literatura de la ESO, Real Decreto 217/2022)"
        url = es_common.STD_URL_ESO
    else:
        code = "LOMLOE Bachillerato · Lengua Castellana y Literatura %s · %s" % ("I" if n == 11 else "II", dom)
        tail = " (resumen de los saberes básicos de Lengua Castellana y Literatura %s, Real Decreto 243/2022)" % ("I" if n == 11 else "II")
        url = es_common.STD_URL_BACH
    seo = "%s – Lengua %s: fichas con soluciones" % (u["short"], gname)
    write_unit("es", "lengua", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": u["std"] + tail,
        "meta_desc": "%s en Lengua Castellana y Literatura (%s): %s. 100 ejercicios resueltos en línea con explicaciones y una ficha para imprimir con soluciones." % (u["short"], gname, u["what"]),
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
    import es_len
    es_len.main()
