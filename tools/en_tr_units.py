# -*- coding: utf-8 -*-
"""
Türkiye / İngilizce. country `tr`, subject `english`（name「İngilizce」）, grade `2-sinif`〜`12-sinif`.
  単元: en_tr_<N>_sinif.py の UNITS（U・ref は en_mx_units と同じ形。slug と ref はメキシコの英語と同じ：
    2-sinif = 3-primaria、3 = 4-primaria、4 = 5-primaria、5 = 6-primaria、6〜8 = 1〜3-secundaria、9・10 = 1・2-bachillerato、11・12 = 3-bachillerato を半分ずつ）
    dom: G Dil bilgisi / W Kelime bilgisi / L Okuma / K İletişim ve yazma
  python3 en_run.py tr 8-sinif [numara|slug …]     seed は 136000 + 100 × sınıf + numara
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from tr_common import lesson as _lesson, example as _example
import en_core
import en_vocab
import en_read
import en_tr
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["%d-sinif" % n for n in range(2, 13)]
N = {g: int(g.split("-")[0]) for g in GRADES}
LAB = {g: "%d. Sınıf" % N[g] for g in GRADES}
DOM = {"G": "Dil bilgisi", "W": "Kelime bilgisi", "L": "Okuma", "K": "İletişim ve yazma"}
URL_TEMEL = "https://tymm.meb.gov.tr/ogretim-programlari/ders/ingilizce-dersi-temel-egitim"
URL_LISE = "https://tymm.meb.gov.tr/ogretim-programlari/ders/ingilizce-dersi-9-12"
SRC = " (özet; Türkiye Yüzyılı Maarif Modeli, İngilizce Dersi Öğretim Programı, temel eğitim, %s, MEB 2024)"
SRC_L = " (özet; Türkiye Yüzyılı Maarif Modeli, İngilizce Dersi Öğretim Programı, ortaöğretim 9-12, %s, MEB 2024)"
# İngilizce cümleler: Almanya → Türkiye
SWAP = [("in Germany", "in Turkey"), ("from Germany", "from Turkey"), ("I lived in Bonn", "I lived in İzmir")]

def lesson(think, ex, mist):
    return _lesson(think, [_example(a, b, c) for a, b, c in ex], mist)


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
    lise = n >= 9
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 136000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_tr.P)
        V = en_vocab.Vocab(R, en_tr.P)
        X = en_read.Read(R, en_tr.P)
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
        code = "Maarif Modeli İngilizce · %s · %s" % (LAB[grade], DOM[u.dom])
        url, src = (URL_LISE, SRC_L % LAB[grade]) if lise else (URL_TEMEL, SRC % LAB[grade])
        write_unit("tr", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – %s İngilizce: Çalışma Kâğıdı ve Cevaplı Test" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": code, "standard_url": url,
            "standard_text": u.std + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
