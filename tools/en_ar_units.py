# -*- coding: utf-8 -*-
"""
Argentina / Inglés. country `ar`, subject `english`（name「Inglés」）, grade `3-grado`〜`6-grado`・`1-ano`〜`6-ano`.
  単元は España の英語（en_es_<grade>.py）の U を ar_common でアルゼンチン式（voseo・語・学年名）に直して使う。問題は en_ar のパックで作り直す。
    3〜6-grado = es 3〜6-primaria、1〜4-ano = es 1〜4-eso、5-ano・6-ano = es 1・2-bachillerato
  python3 en_run.py ar 1-ano [número|slug …]     seed は 138000 + 100 × n + número（n は 3-grado 3 … 6-ano 12）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
import ar_common as A
import en_core
import en_vocab
import en_read
import en_ar
import en_es_units as ES

UPDATED = "2026-11-30"
GRADES = ["3-grado", "4-grado", "5-grado", "6-grado", "1-ano", "2-ano", "3-ano", "4-ano", "5-ano", "6-ano"]
SRC = {"3-grado": "3-primaria", "4-grado": "4-primaria", "5-grado": "5-primaria", "6-grado": "6-primaria",
       "1-ano": "1-eso", "2-ano": "2-eso", "3-ano": "3-eso", "4-ano": "4-eso", "5-ano": "1-bachillerato", "6-ano": "2-bachillerato"}
N = {g: i for i, g in enumerate(GRADES, 3)}
DOM = ES.DOM
CICLO = {3: "primer ciclo de la primaria", 4: "segundo ciclo de la primaria", 5: "segundo ciclo de la primaria", 6: "segundo ciclo de la primaria",
         7: "ciclo básico de la secundaria", 8: "ciclo básico de la secundaria", 9: "ciclo básico de la secundaria",
         10: "ciclo orientado de la secundaria", 11: "ciclo orientado de la secundaria", 12: "ciclo orientado de la secundaria"}
STD_URL = "https://www.educ.ar/recursos/150380/nap-lenguas-extranjeras"
SRC_TXT = " (síntesis; Núcleos de Aprendizajes Prioritarios de Lenguas Extranjeras, Consejo Federal de Educación, Res. CFE 181/12, inglés, %s)"
# oraciones en inglés: lugares de España / Alemania → Argentina
EN = [("in Germany", "in Argentina"), ("from Germany", "from Argentina"), ("I lived in Bonn", "I lived in Córdoba"),
      ("in Valencia now", "in Córdoba now"), ("paella", "empanadas"), ("to Mallorca", "to Bariloche"), ("been to Mallorca", "been to Bariloche"),
      ("Madrid is ____ (big) than Toledo.", "Buenos Aires is ____ (big) than Mendoza."), ("visit Granada", "visit Salta"), ("visited Granada", "visited Salta"),
      ("spoken in Spain.", "spoken in Argentina."), ("a Spanish author", "an Argentinian author"), ("made in Valencia", "made in Córdoba"),
      ("I’m from Spain. I live in Sevilla.", "I’m from Argentina. I live in Rosario."), ("You’re Spanish, aren’t you?", "You’re Argentinian, aren’t you?"),
      ("In Bilbao.", "In Mendoza."), ("€3.99 = three euros ninety-nine.", "$3.99 = three dollars ninety-nine.")]
ES_POST = [("para la PAU y los exámenes de Bachillerato", "para los exámenes finales y de ingreso a la universidad"), ("la PAU", "los exámenes de ingreso"),
           ("vos y vosotros", "vos y ustedes"), ("tú y vosotros", "vos y ustedes"), ("vosotros", "ustedes"),
           ("habitación para dormir", "habitación para dormir"), ("los deberes", "la tarea"), ("(deberes)", "(tarea)"),
           ("living room (salón)", "living room (living)"), ("sofa (sofá)", "sofa (sillón)"), ("wardrobe (armario)", "wardrobe (placard)"),
           ("cupboard (armario de cocina)", "cupboard (alacena)"), ("¿Cómo se dice armario (ropero)?", "¿Cómo se dice placard?"),
           ("classroom (aula)", "classroom (aula)"), ("trainers (zapatillas de deporte)", "trainers (zapatillas)"), ("swimsuit (bañador)", "swimsuit (malla)"),
           ("¿Cómo se dice zapatillas de deporte?", "¿Cómo se dice zapatillas?"), ("basketball (baloncesto)", "basketball (básquet)"),
           ("car (coche), bus (autobús)", "car (auto), bus (colectivo)"), ("underground (metro)", "underground (subte)"), ("lorry (camión)", "lorry (camión)")]


def conv(s):
    for a, b in EN:
        s = s.replace(a, b)
    s = A.apply(s)
    for a, b in ES_POST:
        s = s.replace(a, b)
    return s


def check(s, where):
    bad = [w for w in A.leaks(s) if w not in ("español", "española", "españolas", "castellano")]
    assert not bad, (where, bad, s[:200])
    return s


def _item(it):
    it = dict(it)
    for k in ("q", "e"):
        for a, b in EN + [("in Spain", "in Argentina"), ("from Spain", "from Argentina")]:
            it[k] = it[k].replace(a, b)
        it[k] = A.apply(it[k])
        for a, b in ES_POST:
            it[k] = it[k].replace(a, b)
    it["c"] = [c.replace("in Spain", "in Argentina").replace("from Spain", "from Argentina") for c in it["c"]]
    return it


def build(grade, only=None):
    n = N[grade]
    mod = importlib.import_module("en_es_" + SRC[grade].replace("-", "_"))
    for i, u in enumerate(mod.UNITS, 1):
        if only and i not in only and u.slug not in only:
            continue
        un = Unit(138000 + 100 * n + i)
        R = un.R
        E = en_core.En(R, en_ar.P)
        V = en_vocab.Vocab(R, en_ar.P)
        X = en_read.Read(R, en_ar.P)
        if isinstance(u.sets, tuple):
            _, kl, sl, titles = u.sets
            spec = ES._de_sets(kl, sl)(E, V, X)
            spec = [(t, mk) for t, (_, mk) in zip(titles, spec)]
        else:
            spec = u.sets(E, V, X)
        assert len(spec) == 5, u.slug
        sets = []
        for title, makers in spec:
            try:
                its = un.take(makers, 20)
            except AssertionError as e:
                raise AssertionError("%s / %s: %s" % (u.slug, title, e))
            its = [_item(ES._swap(x)) for x in its]
            for x in its:
                check(x["q"] + " " + x["e"], (u.slug, "item"))
            sets.append({"title": conv(title), "items": its})
        balance(sets, R)
        title, short, meta, kb, ks = conv(u.title), conv(u.short), conv(u.meta), conv(u.kb), conv(u.ks)
        think = [conv(t) for t in u.think]
        ex = [(conv(q), [conv(s) for s in st], conv(a)) for q, st, a in u.ex]
        mist = [(conv(a), conv(b)) for a, b in u.mist]
        faq = [{"q": conv(q), "a": conv(a)} for q, a in u.faq]
        body = ES.lesson(think, ex, mist)
        for s in [title, short, meta, kb, ks, body] + [f["q"] + f["a"] for f in faq]:
            check(s, u.slug)
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u.slug, len(title), len(kb), len(ks))
        lab = A.gname(grade)
        write_unit("ar", "english", grade, {
            "slug": u.slug, "title": ES.plain(title),
            "seo_title": ES.plain("%s – Inglés %s: fichas con respuestas" % (short, lab)),
            "short_title": ES.plain(short), "domain": DOM[u.dom],
            "standard_code": "NAP Lenguas Extranjeras (inglés) · %s · %s" % (CICLO[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": conv(u.std) + SRC_TXT % CICLO[n],
            "meta_desc": ES.plain(meta), "key_big": ES.plain(kb), "key_sub": ES.plain(ks),
            "body_html": body, "faq": faq,
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
