# -*- coding: utf-8 -*-
"""
Indonesia / Bahasa Inggris. country `id`, subject `english`（name「Bahasa Inggris」）, grade `kelas-3`〜`kelas-12`.
  単元: en_id_kelas_N.py の UNITS（U・ref は en_cn_units と同じ形。slug と ref は中国の英語と同じ：kelas N = grade-N）
    dom: G Tata bahasa / W Kosakata / L Membaca / K Komunikasi dan menulis
  python3 en_run.py id kelas-7 [番号|slug …]     seed は 133000 + 100 × kelas + 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from id_common import lesson as _lesson, example
import en_core
import en_vocab
import en_read
import en_id
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["kelas-%d" % i for i in range(3, 13)]
N = {g: int(g.split("-")[1]) for g in GRADES}
LAB = {g: "Kelas %s" % g.split("-")[1] for g in GRADES}
SCHOOL = {n: ("SD" if n <= 6 else "SMP" if n <= 9 else "SMA") for n in range(3, 13)}
DOM = {"G": "Tata bahasa", "W": "Kosakata", "L": "Membaca", "K": "Komunikasi dan menulis"}
STAGE = {n: ("Fase B" if n <= 4 else "Fase C" if n <= 6 else "Fase D" if n <= 9 else "Fase E" if n == 10 else "Fase F") for n in range(3, 13)}
SRC = " (ringkasan; Capaian Pembelajaran Bahasa Inggris, Kurikulum Merdeka, Keputusan Kepala BSKAP No. 046/H/KR/2025, %s)"
STD_URL = "https://internal-portal.kemdikbud.go.id/download/file/1933"
# kalimat Inggris: tempat di Jerman menjadi Indonesia
SWAP = [("in Germany", "in Indonesia"), ("from Germany", "from Indonesia"), ("I lived in Bonn", "I lived in Bandung")]


def lesson(think, ex, mist):
    return _lesson(think, [example(*e) for e in ex], mist)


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
        seed = 133000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_id.P)
        V = en_vocab.Vocab(R, en_id.P)
        X = en_read.Read(R, en_id.P)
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
        write_unit("id", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Bahasa Inggris %s %s: Latihan Soal dengan Kunci Jawaban" % (u.short, LAB[grade], SCHOOL[n])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "Capaian Pembelajaran Bahasa Inggris · %s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
