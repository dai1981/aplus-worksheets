# -*- coding: utf-8 -*-
"""
Brasil / Inglês. country `br`, subject `english`（name「Inglês」）, grade `6-ano`〜`9-ano`・`1-serie`〜`3-serie`.
  単元: en_br_<grade>.py の UNITS（grade の「-」は「_」に。U・ref は en_mx_units と同じ形。slug と ref は中国・メキシコの英語と同じ：
    6-ano = grade-3〜5、7-ano = grade-6〜7、8-ano = grade-8、9-ano = grade-9、1-serie = grade-10 … 3-serie = grade-12）
    dom: G Conhecimentos linguísticos / W Vocabulário / L Leitura / K Oralidade e escrita
  python3 en_run.py br 9-ano [número|slug …]     seed は 135000 + 100 × n + número（n は 6-ano 6 … 3-serie 12）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from br_common import lesson as _lesson
from br_common import STD_URL as _EFURL
from br_sci import STD_URL_EM as _EMURL
import en_core
import en_vocab
import en_read
import en_br
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["6-ano", "7-ano", "8-ano", "9-ano", "1-serie", "2-serie", "3-serie"]
N = {g: i for i, g in enumerate(GRADES, 6)}
LAB = {"6-ano": "6º ano", "7-ano": "7º ano", "8-ano": "8º ano", "9-ano": "9º ano",
       "1-serie": "1ª série do Ensino Médio", "2-serie": "2ª série do Ensino Médio", "3-serie": "3ª série do Ensino Médio"}
DOM = {"G": "Conhecimentos linguísticos", "W": "Vocabulário", "L": "Leitura", "K": "Oralidade e escrita"}
SRC = " (síntese; BNCC, Língua Inglesa, Ensino Fundamental – Anos Finais, %s, MEC 2018)"
SRC_EM = " (síntese; BNCC, Ensino Médio, área de Linguagens e suas Tecnologias: Língua Inglesa, MEC 2018)"
# frases em inglês: lugares da Alemanha → Brasil
SWAP = [("in Germany", "in Brazil"), ("from Germany", "from Brazil"), ("I lived in Bonn", "I lived in Curitiba")]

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
    em = n >= 10
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 135000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_br.P)
        V = en_vocab.Vocab(R, en_br.P)
        X = en_read.Read(R, en_br.P)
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
        if em:
            code = "BNCC Ensino Médio · Linguagens (Língua Inglesa) · %s" % DOM[u.dom]
            url, src = _EMURL, SRC_EM
        else:
            code = "BNCC Língua Inglesa · %s · %s" % (LAB[grade], DOM[u.dom])
            url, src = _EFURL, SRC % LAB[grade]
        write_unit("br", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Inglês %s: atividades com gabarito" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": code, "standard_url": url,
            "standard_text": u.std + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
