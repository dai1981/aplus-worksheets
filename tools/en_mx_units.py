# -*- coding: utf-8 -*-
"""
México / Inglés. country `mx`, subject `english`（name「Inglés」）, grade `3-primaria`〜`6-primaria`・`1-secundaria`〜`3-secundaria`・`1-bachillerato`〜`3-bachillerato`.
  単元: en_mx_<grade>.py の UNITS（grade の「-」は「_」に。U・ref は en_cn_units と同じ形。slug と ref は中国の英語と同じ：
    3-primaria = grade-3 … 6-primaria = grade-6、1-secundaria = grade-7 … 3-secundaria = grade-9、1-bachillerato = grade-10 … 3-bachillerato = grade-12）
    dom: G Gramática / W Vocabulario / L Comprensión lectora / K Comunicación y escritura
  python3 en_run.py mx 1-secundaria [número|slug …]     seed は 134000 + 100 × n + número（n は 3-primaria 3 … 3-bachillerato 12）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from es_common import lesson as _lesson
from mx_common import STD_URL as _MXURL
import en_core
import en_vocab
import en_read
import en_mx
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["3-primaria", "4-primaria", "5-primaria", "6-primaria", "1-secundaria", "2-secundaria", "3-secundaria",
          "1-bachillerato", "2-bachillerato", "3-bachillerato"]
N = {g: i for i, g in enumerate(GRADES, 3)}
LAB = {"3-primaria": "3.er grado de primaria", "4-primaria": "4.º grado de primaria", "5-primaria": "5.º grado de primaria", "6-primaria": "6.º grado de primaria",
       "1-secundaria": "1.er grado de secundaria", "2-secundaria": "2.º grado de secundaria", "3-secundaria": "3.er grado de secundaria",
       "1-bachillerato": "1.er año de bachillerato", "2-bachillerato": "2.º año de bachillerato", "3-bachillerato": "3.er año de bachillerato"}
DOM = {"G": "Gramática", "W": "Vocabulario", "L": "Comprensión lectora", "K": "Comunicación y escritura"}
FASE = {3: "Fase 4", 4: "Fase 4", 5: "Fase 5", 6: "Fase 5", 7: "Fase 6", 8: "Fase 6", 9: "Fase 6"}
SRC = " (síntesis; Programa sintético, campo formativo Lenguajes: inglés, Nueva Escuela Mexicana, SEP 2024, %s)"
SRC_BACH = " (síntesis; Marco Curricular Común de la Educación Media Superior, MCCEMS: inglés, progresiones de aprendizaje, SEP)"
STD_URL_BACH = "https://educacionmediasuperior.sep.gob.mx/work/models/sems/Resource/13634/1/images/Progresiones_del_MCCEMS_2024_final.pdf"
# oraciones en inglés: lugares de Alemania → México
SWAP = [("in Germany", "in Mexico"), ("from Germany", "from Mexico"), ("I lived in Bonn", "I lived in Guadalajara")]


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
    bach = n >= 10
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 134000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_mx.P)
        V = en_vocab.Vocab(R, en_mx.P)
        X = en_read.Read(R, en_mx.P)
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
        if bach:
            code = "MCCEMS · Inglés, bachillerato · %s" % DOM[u.dom]
            url, src = STD_URL_BACH, SRC_BACH
        else:
            code = "Programa sintético, Lenguajes (inglés) · %s · %s" % (FASE[n], DOM[u.dom])
            url, src = _MXURL[n], SRC % FASE[n]
        write_unit("mx", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Inglés %s: ejercicios con respuestas" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": code, "standard_url": url,
            "standard_text": u.std + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
