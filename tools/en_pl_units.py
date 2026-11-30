# -*- coding: utf-8 -*-
"""
Polska / Język angielski. country `pl`, subject `english`（name「Język angielski」）, grade `klasa-1`〜`klasa-8`・`liceum-1`〜`liceum-4`.
  Jednostki: en_pl_<grade>.py の UNITS（grade の「-」は「_」、並び順が sort）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Gramatyka / W Słownictwo / L Czytanie / K Mówienie i pisanie
    sets: ref("klasse-6", "present-progressive", [5 tytułów]) — budowa zestawów z niemieckiej jednostki, z polskim pakietem językowym
  python3 en_run.py pl klasa-7 [numer|slug …]     seed は 144000 + 100 × n + numer（n は klasa-N が N、liceum-N が 8 + N、足りないときは +7）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from pl_common import lesson, example
import en_core
import en_vocab
import en_read
import en_pl

UPDATED = "2026-11-30"
GRADES = ["klasa-%d" % i for i in range(1, 9)] + ["liceum-%d" % i for i in range(1, 5)]
N = {g: (int(g[6:]) if g.startswith("klasa") else 8 + int(g[7:])) for g in GRADES}
LAB = {g: ("klasa %s" % g[6:] if g.startswith("klasa") else "liceum klasa %s" % g[7:]) for g in GRADES}
DOM = {"G": "Gramatyka", "W": "Słownictwo", "L": "Czytanie", "K": "Mówienie i pisanie"}
STD_URL = "https://eli.gov.pl/eli/DU/2024/996/ogl/pol/pdf"
STD_URL_LO = "https://eli.gov.pl/eli/DU/2024/1019/ogl/pol/pdf"
SRC_1 = "(streszczenie; podstawa programowa kształcenia ogólnego dla szkoły podstawowej, język obcy nowożytny, I etap edukacyjny, klasy I–III)"
SRC_2 = "(streszczenie; podstawa programowa kształcenia ogólnego dla szkoły podstawowej, język obcy nowożytny, II etap edukacyjny, wariant II.1, klasy IV–VIII; poziom A2+ na koniec klasy 8)"
SRC_LO = "(streszczenie; podstawa programowa kształcenia ogólnego dla liceum ogólnokształcącego, język obcy nowożytny, wariant III.1; poziom B1+ w zakresie podstawowym i B2+ w zakresie rozszerzonym)"
SWAP = [("lives in ____ Germany", "lives in ____ France"), ("lives in Germany.", "lives in France."),
        ("the German school-leaving exam", "the Polish matura exam"), ("in Germany", "in Poland"), ("from Germany", "from Poland"),
        ("to Germany", "to Poland"), ("I lived in Bonn", "I lived in Kraków"), ("lived in Bonn", "lived in Kraków")]
LEAKS = ["Germany", "Bonn", "Abitur", "German school", "ß", "Klasse", "Englisch"]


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
    return re.sub("„([^“”„]*)“", "„\\1”", s)


def _swap(it):
    it["q"], it["e"] = sw(it["q"]), sw(it["e"])
    it["c"] = [sw(c) for c in it["c"]]
    return it


def _check(s, where):
    for w in LEAKS:
        assert w not in s, (where, w, s[:200])


def build(grade, units, only=None):
    n = N[grade]
    lo = n >= 9
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        for k in range(8):
            un = Unit(144000 + 100 * n + i + 7 * k)
            R = un.R
            E = en_core.En(R, en_pl.P)
            V = en_vocab.Vocab(R, en_pl.P)
            X = en_read.Read(R, en_pl.P)
            if callable(u.sets):
                spec = u.sets(E, V, X)
                titles = [t for t, _ in spec]
            else:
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
        if lo:
            code, url, src = "Podstawa programowa, język angielski (liceum) · ", STD_URL_LO, SRC_LO
        elif n <= 3:
            code, url, src = "Podstawa programowa, język angielski (klasy 1–3) · ", STD_URL, SRC_1
        else:
            code, url, src = "Podstawa programowa, język angielski (klasy 4–8) · ", STD_URL, SRC_2
        write_unit("pl", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – język angielski, %s: karty pracy z odpowiedziami" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom], "standard_code": code + DOM[u.dom],
            "standard_url": url, "standard_text": u.std + " " + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
