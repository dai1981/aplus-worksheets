# -*- coding: utf-8 -*-
"""
España / Inglés. country `es`, subject `english`（name「Inglés」）, grade `3-primaria`〜`6-primaria`・`1-eso`〜`4-eso`・`1-bachillerato`・`2-bachillerato`.
  単元: en_es_<grade>.py の UNITS（en_mx の単元をスペイン式に：3〜6-primaria = mx 3〜6-primaria、1〜3-eso = mx 1〜3-secundaria、
    4-eso = mx 1-bachillerato、1-bachillerato = mx 2-bachillerato、2-bachillerato = mx 3-bachillerato）
    dom: G Gramática / W Vocabulario / L Comprensión lectora / K Comunicación y escritura
  python3 en_run.py es 1-eso [número|slug …]     seed は 137000 + 100 × n + número（n は 3-primaria 3 … 2-bachillerato 12）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from es_common import lesson as _lesson
from es_common import STD_URL, STD_URL_ESO, STD_URL_BACH
import en_core
import en_vocab
import en_read
import en_es
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["3-primaria", "4-primaria", "5-primaria", "6-primaria", "1-eso", "2-eso", "3-eso", "4-eso",
          "1-bachillerato", "2-bachillerato"]
N = {g: i for i, g in enumerate(GRADES, 3)}
LAB = {"3-primaria": "3.º de Primaria", "4-primaria": "4.º de Primaria", "5-primaria": "5.º de Primaria", "6-primaria": "6.º de Primaria",
       "1-eso": "1.º de ESO", "2-eso": "2.º de ESO", "3-eso": "3.º de ESO", "4-eso": "4.º de ESO",
       "1-bachillerato": "1.º de Bachillerato", "2-bachillerato": "2.º de Bachillerato"}
DOM = {"G": "Gramática", "W": "Vocabulario", "L": "Comprensión lectora", "K": "Comunicación y escritura"}
SRC_P = " (síntesis; Real Decreto 157/2022, área de Lengua Extranjera, Educación Primaria, %s)"
SRC_E = " (síntesis; Real Decreto 217/2022, materia Lengua Extranjera, ESO, %s)"
SRC_B = " (síntesis; Real Decreto 243/2022, materia Lengua Extranjera %s, Bachillerato)"
CICLO = {3: "segundo ciclo", 4: "segundo ciclo", 5: "tercer ciclo", 6: "tercer ciclo", 7: "1.º a 3.º de ESO", 8: "1.º a 3.º de ESO", 9: "1.º a 3.º de ESO", 10: "4.º de ESO"}
# oraciones en inglés: lugares de Alemania → México
SWAP = [("in Germany", "in Spain"), ("from Germany", "from Spain"), ("I lived in Bonn", "I lived in Valencia")]


def lesson(think, ex, mist):
    return _lesson(think, ex, mist)


class U:
    def __init__(self, slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets):
        self.__dict__.update(locals())
        del self.__dict__["self"]


def ref(klasse, slug, titles):
    return ("ref", klasse, slug, titles)


def plain(t):
    assert not re.search(r"<[a-zA-Z/]", t), t
    assert "<" not in t, t
    return t


def _de_sets(klasse, slug):
    mod = importlib.import_module("en_de_k%d" % int(klasse.split("-")[1]))
    for u in mod.UNITS:
        if u.slug == slug:
            return u.sets
    raise KeyError((klasse, slug))


def _swap(it):
    for k in ("q", "e"):
        for a, b in SWAP:
            it[k] = it[k].replace(a, b)
    out = []
    for c in it["c"]:
        for a, b in SWAP:
            c = c.replace(a, b)
        out.append(c)
    it["c"] = out
    return it


def build(grade, units, only=None):
    n = N[grade]
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 137000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_es.P)
        V = en_vocab.Vocab(R, en_es.P)
        X = en_read.Read(R, en_es.P)
        if isinstance(u.sets, tuple):
            _, kl, sl, titles = u.sets
            spec = _de_sets(kl, sl)(E, V, X)
            assert len(titles) == 5, u.slug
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
            sets.append({"title": title, "items": [_swap(x) for x in its]})
        balance(sets, R)
        body = lesson(u.think, u.ex, u.mist)
        assert len(u.title) <= 60 and len(u.kb) <= 60 and len(u.ks) <= 150, (u.slug, len(u.title), len(u.kb), len(u.ks))
        if n >= 11:
            lev = "I" if n == 11 else "II"
            code = "LOMLOE Bachillerato · Lengua Extranjera %s (Inglés) · %s" % (lev, DOM[u.dom])
            url, src = STD_URL_BACH, SRC_B % lev
        elif n >= 7:
            code = "LOMLOE ESO · Lengua Extranjera (Inglés) · %s" % DOM[u.dom]
            url, src = STD_URL_ESO, SRC_E % CICLO[n]
        else:
            code = "LOMLOE Primaria · Lengua Extranjera (Inglés) · %s" % DOM[u.dom]
            url, src = STD_URL, SRC_P % CICLO[n]
        write_unit("es", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Inglés %s: fichas con soluciones" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": code, "standard_url": url,
            "standard_text": u.std + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
