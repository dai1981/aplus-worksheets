# -*- coding: utf-8 -*-
"""
Italia / Inglese. country `it`, subject `english`（name「Inglese」）, grade `classe-prima`〜`quinta-liceo`.
  Unità: en_it_<grade>.py の UNITS（U のリスト、並び順が sort）。grade の「-」は「_」に（en_it_classe_prima.py）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Grammatica / W Lessico / L Comprensione scritta / K Interazione e mediazione
    sets: lambda E, V, X: [(titolo, [(maker, numero)]) × 5]  oppure  ref("klasse-5", "have-got", [5 titoli])
          （ref は Deutschland の単元のセットの作り方を使い、題だけイタリア語にする。問題はイタリア語のパックで作る）
  python3 en_run.py it classe-quinta [numero|slug …]     seed は 126000 + 100 × n + numero（n は classe-prima 1 … quinta-liceo 13）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from it_common import lesson, STD_URL, STD_URL_LICEI
import en_core
import en_vocab
import en_read
import en_it
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["classe-prima", "classe-seconda", "classe-terza", "classe-quarta", "classe-quinta", "prima-media", "seconda-media", "terza-media",
          "prima-liceo", "seconda-liceo", "terza-liceo", "quarta-liceo", "quinta-liceo"]
N = {g: i for i, g in enumerate(GRADES, 1)}
LAB = {g: g.replace("-", " ") for g in GRADES}
DOM = {"G": "Grammatica", "W": "Lessico", "L": "Comprensione scritta", "K": "Interazione e mediazione"}
SRC_EL = "(sintesi; Indicazioni nazionali per il curricolo, lingua inglese, traguardi al termine della scuola primaria; livello A1 del QCER)"
SRC_MD = "(sintesi; Indicazioni nazionali per il curricolo, lingua inglese, traguardi al termine della scuola secondaria di primo grado; livello A2 del QCER)"
SRC_LY = "(sintesi; Indicazioni nazionali per i licei, DM 211/2010, lingua e cultura straniera; livello B2 del QCER al termine del liceo)"
# ciò che nelle frasi inglesi è tipico della Germania
SWAP = [("in Germany", "in Italy"), ("from Germany", "from Italy"), ("I lived in Bonn", "I lived in Bologna")]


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
    el, ly = n <= 5, n >= 9
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 126000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_it.P)
        V = en_vocab.Vocab(R, en_it.P)
        X = en_read.Read(R, en_it.P)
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
        area = "scuola primaria" if el else "liceo" if ly else "scuola secondaria di primo grado"
        write_unit("it", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Inglese %s: schede ed esercizi con soluzioni" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": ("Indicazioni nazionali per i licei · Lingua inglese · %s" if ly else "Indicazioni nazionali · Inglese, " + area + " · %s") % DOM[u.dom],
            "standard_url": STD_URL_LICEI if ly else STD_URL,
            "standard_text": u.std + " " + (SRC_EL if el else SRC_LY if ly else SRC_MD),
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
