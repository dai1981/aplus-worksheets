# -*- coding: utf-8 -*-
"""
España / Tecnología y Digitalización。country `es`、subject `tecnologia-y-digitalizacion`（name「Tecnología y Digitalización」）、grade 1-eso〜4-eso。
  LOMLOE, Real Decreto 217/2022：1.º〜3.º ESO は Tecnología y Digitalización（saberes básicos A〜E のうち情報の部分）、4.º ESO は Digitalización（bloques A〜D）
  単元は es_i1（1.º・2.º）・es_i3（3.º）・es_i4（4.º）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(pregunta, [pasos], respuesta)], mist[(error, corrección)], faq[], sets=lambda K: [(serie, [(maker, n)])] × 5)
  K は es_sci.K（P・G・TF・B・F）、問題は es_inf_gen。python3 es_inf.py 3-eso [slug|番号]   seed は 250000 + 1000 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import es_sci
import es_common
from es_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="«{k}»: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"1-eso": (1, "1.º de ESO", "es_i1"), "2-eso": (2, "2.º de ESO", "es_i1"), "3-eso": (3, "3.º de ESO", "es_i3"), "4-eso": (4, "4.º de ESO", "es_i4")}
# 1.º〜3.º ESO: Tecnología y Digitalización；4.º ESO: Digitalización
DOM = {"A": "Proceso de resolución de problemas", "B": "Comunicación y difusión de ideas", "C": "Pensamiento computacional, programación y robótica",
       "D": "Digitalización del entorno personal de aprendizaje", "E": "Tecnología sostenible",
       "DA": "Dispositivos digitales, sistemas operativos y de comunicación", "DB": "Digitalización del entorno personal de aprendizaje",
       "DC": "Seguridad y bienestar digital", "DD": "Ciudadanía digital crítica"}
STD_URL = es_common.STD_URL_ESO
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(es_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    t = re.sub(r"([\dn)])!", r"\1", t)
    es_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, gname, _ = GR[grade]
    U_ = Unit(250000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [es_sci.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = es_sci.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    subj = "Digitalización" if n == 4 else "Tecnología y Digitalización"
    code = "LOMLOE ESO · %s · %s" % (subj, dom)
    tail = " (síntesis de los saberes básicos de %s, %s, Real Decreto 217/2022, bloque «%s»)" % (subj, gname, dom)
    seo = "%s – %s %s: fichas con soluciones" % (short, subj, gname)
    write_unit("es", "tecnologia-y-digitalizacion", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom, "standard_code": code,
        "standard_url": STD_URL, "standard_text": std + tail,
        "meta_desc": "%s en %s (%s, LOMLOE): %s. 100 ejercicios corregidos al momento, con explicaciones, y una ficha para imprimir con soluciones." % (short, subj, gname, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(GR[grade][2]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import es_inf
    es_inf.main()
