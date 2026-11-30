# -*- coding: utf-8 -*-
"""
Nederland / Engels. country `nl`, subject `english`（name「Engels」）, grade `groep-5`〜`groep-8`・`klas-1`〜`klas-6`.
  Eenheden: en_nl_<grade>.py の UNITS（grade の「-」は「_」、並び順が sort）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Grammatica / W Woordenschat / L Leesvaardigheid / K Gesprekken en schrijven
    sets: ref("klasse-6", "present-progressive", [5 titels]) — de opbouw van de sets van de Duitse eenheid, met het Nederlandse taalpakket
  python3 en_run.py nl klas-2 [nummer|slug …]     seed は 143000 + 100 × n + nummer（n は groep-N が N、klas-N が 8 + N、足りないときは +7）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from nl_common import lesson, example
import en_core
import en_vocab
import en_read
import en_nl

UPDATED = "2026-11-30"
GRADES = ["groep-5", "groep-6", "groep-7", "groep-8", "klas-1", "klas-2", "klas-3", "klas-4", "klas-5", "klas-6"]
N = {g: (int(g[6:]) if g.startswith("groep") else 8 + int(g[5:])) for g in GRADES}
LAB = {g: ("groep %s" % g[6:] if g.startswith("groep") else "klas %s" % g[5:]) for g in GRADES}
DOM = {"G": "Grammatica", "W": "Woordenschat", "L": "Leesvaardigheid", "K": "Gesprekken en schrijven"}
STD_URL = "https://www.slo.nl/publish/pages/23182/kerndoelen-en-toelichtingsdocument-moderne-vreemde-talen.pdf"
STD_URL_BV = "https://www.examenblad.nl/2026/vakken/talen/engels"
SRC_PO = "(samenvatting; kerndoelen moderne vreemde talen, SLO 2025, Engels in het primair onderwijs; streefniveau aan het eind van de basisschool: A1 van het Europees Referentiekader)"
SRC_VO = "(samenvatting; kerndoelen moderne vreemde talen, SLO 2025, Engels in de onderbouw van het voortgezet onderwijs; streefniveau A2 tot B1 van het Europees Referentiekader)"
SRC_BV = "(samenvatting; examenprogramma Engelse taal en cultuur havo/vwo, examenblad.nl; eindniveau havo B2, vwo B2 tot C1 van het Europees Referentiekader)"
SWAP = [("lives in ____ Germany", "lives in ____ France"), ("lives in Germany.", "lives in France."), ("A lot of cars", "A lot of tulip bulbs"), ("cars are produced in Germany", "tulip bulbs are produced in the Netherlands"),
        ("the German school-leaving exam", "the Dutch school-leaving exam"), ("in Germany", "in the Netherlands"), ("from Germany", "from the Netherlands"),
        ("to Germany", "to the Netherlands"), ("I lived in Bonn", "I lived in Utrecht"), ("lived in Bonn", "lived in Utrecht")]
LEAKS = ["Germany", "Bonn", "Abitur", "German school", "ß", "„", "Klasse", "Englisch"]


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


def sw(s):
    for a, b in SWAP:
        s = s.replace(a, b)
    return re.sub("„([^“”„]*)“", "“\\1”", s)


def _swap(it):
    it["q"], it["e"] = sw(it["q"]), sw(it["e"])
    it["c"] = [sw(c) for c in it["c"]]
    return it


def _check(s, where):
    for w in LEAKS:
        assert w not in s, (where, w, s[:200])


def build(grade, units, only=None):
    n = N[grade]
    po, bv = grade.startswith("groep"), n >= 12
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        for k in range(8):
            un = Unit(143000 + 100 * n + i + 7 * k)
            R = un.R
            E = en_core.En(R, en_nl.P)
            V = en_vocab.Vocab(R, en_nl.P)
            X = en_read.Read(R, en_nl.P)
            _, kl, sl, titles = u.sets
            spec = _de_sets(kl, sl)(E, V, X)
            assert len(titles) == 5 and len(spec) == 5, u.slug
            try:
                sets = [{"title": t, "items": [_swap(x) for x in un.take(mk, 20)]} for t, (_, mk) in zip(titles, spec)]
                break
            except AssertionError as e:
                err = e
        else:
            raise AssertionError("%s: %s" % (u.slug, err))
        balance(sets, R)
        for s in sets:
            for it in s["items"]:
                _check(it["q"] + " ".join(it["c"]) + it["e"], u.slug)
        body = lesson(u.think, [example(q, st, a) for q, st, a in u.ex], u.mist)
        assert len(u.title) <= 60 and len(u.kb) <= 60 and len(u.ks) <= 150, (u.slug, len(u.title), len(u.kb), len(u.ks))
        faq = [{"q": q, "a": a} for q, a in u.faq]
        for t in [body, u.title, u.meta, u.kb, u.ks, u.std] + [f["q"] + f["a"] for f in faq]:
            _check(t, u.slug)
        if po:
            code, url, src = "Kerndoelen Engels primair onderwijs (SLO) · ", STD_URL, SRC_PO
        elif bv:
            code, url, src = "Examenprogramma Engelse taal en cultuur havo/vwo · ", STD_URL_BV, SRC_BV
        else:
            code, url, src = "Kerndoelen Engels onderbouw vo (SLO) · ", STD_URL, SRC_VO
        write_unit("nl", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Engels %s: werkbladen met antwoorden" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom], "standard_code": code + DOM[u.dom],
            "standard_url": url, "standard_text": u.std + " " + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
