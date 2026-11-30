# -*- coding: utf-8 -*-
"""
Vlaanderen (België) / Engels. country `be-vl`, subject `english`（name「Engels」）, grade `secundair-1`〜`secundair-6`.
  Engels begint in Vlaanderen in het secundair onderwijs（eindtermen eerste, tweede en derde graad）.
  De eenheden van Nederland / Engels（en_nl_<grade>.py）worden hergebruikt en in het Vlaams geschreven（be_common._vl_node）.
  De oefeningen worden opnieuw gemaakt met het Nederlandse taalpakket（nieuw seed）.
    secundair-1 = groep 7 + groep 8, secundair-2 = klas 1, secundair-3 = klas 2, secundair-4 = klas 3,
    secundair-5 = klas 4 + klas 5（eerste 9）, secundair-6 = klas 5（laatste 6）+ klas 6
  python3 en_run.py be-vl secundair-2 [nummer|slug …]     seed は 146000 + 100 × n + nummer（n は secundair-N が N、足りないときは +7）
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
import en_nl_units as NU
import be_common as B

UPDATED = "2026-12-01"
SRC = {
    "secundair-1": [("groep_7", None), ("groep_8", None)],
    "secundair-2": [("klas_1", None)],
    "secundair-3": [("klas_2", None)],
    "secundair-4": [("klas_3", None)],
    "secundair-5": [("klas_4", None), ("klas_5", slice(0, 9))],
    "secundair-6": [("klas_5", slice(9, None)), ("klas_6", None)],
}
ORD = {1: "1ste", 2: "2de", 3: "3de", 4: "4de", 5: "5de", 6: "6de"}
GRAAD = {1: "eerste", 2: "eerste", 3: "tweede", 4: "tweede", 5: "derde", 6: "derde"}
NIVEAU = {"eerste": "A1 tot A2", "tweede": "A2 tot B1", "derde": "B2"}
DOM = NU.DOM
STD_URL = "https://onderwijsdoelen.be"
SWAP = [("A lot of tulip bulbs are produced in the Netherlands", "A lot of chocolates are produced in Belgium"),
        ("A lot of tulip bulbs ____ (produce) in the Netherlands", "A lot of chocolates ____ (produce) in Belgium"),
        ("A lot of tulip bulbs", "A lot of chocolates"), ("the Dutch school-leaving exam", "the end-of-year exams"),
        ("the Netherlands", "Belgium"), ("de kassabon", "het kasticket"), ("De kassabon", "Het kasticket"),
        ("woorden die in Nederland vaak nodig zijn!", "woorden die je aan de kust en langs de Schelde nodig hebt!"), ("lived in Utrecht", "lived in Ghent"), ("live in Utrecht", "live in Ghent")]
VL_EXAM = [(r"\bIn vwo-teksten\b", "In teksten in de derde graad"), (r"\bvwo-teksten\b", "teksten in de derde graad"),
           (r"\bhet centraal examen\b", "de examens"), (r"\bhet eindexamen\b", "de examens"), (r"\bhet schoolexamen\b", "de examens"),
           (r"\bcentraal examen\b", "examen"), (r"\beindexamen\b", "examen"), (r"\bschoolexamen\b", "examen")]
LEAKS = B.VL_LEAKS + ["Netherlands", "Dutch", "Utrecht", "tulip", "eindexamen", "centraal examen", "schoolexamen", "examenblad",
                      "klas 4", "klas 5", "klas 6", "Germany", "Bonn", "Abitur", "ß", "„", "Klasse", "Englisch"]


class Pack(en_nl.Pack):
    DIA_FIX = {"I’m from Germany.": "I’m from Belgium."}


P = Pack()
CUR = [""]


def gname(g):
    return ORD[int(g.split("-")[1])] + " jaar secundair"


def conv(s):
    if not isinstance(s, str):
        return s
    s = NU.sw(s)
    for a, b in SWAP:
        s = s.replace(a, b)
    s = re.sub(r"\bEngels (groep \d|klas \d)( \((havo/)?vwo\))?:", "Engels %s:" % CUR[0], s)
    for a, b in VL_EXAM:
        s = re.sub(a, b, s)
    s = s.replace("Nederlandse", "\x01")          # de taal: „Nederlandse werkwoorden“ blijft
    s = B.apply(s, B._vl_node)
    return s.replace("\x01", "Nederlandse")


def check(s, where):
    bad = B.leaks(s, LEAKS)
    assert not bad, (where, bad, B.strip_tags(s)[:300])
    return s


def _item(it):
    it = dict(it)
    it["q"], it["e"] = conv(it["q"]), conv(it["e"])
    it["c"] = [conv(c) for c in it["c"]]
    return it


def units(grade):
    out = []
    for m, sl in SRC[grade]:
        us = importlib.import_module("en_nl_" + m).UNITS
        out += us[sl] if sl else us
    slugs = [u.slug for u in out]
    assert len(slugs) == len(set(slugs)), slugs
    return out


def build(grade, only=None):
    n = int(grade.split("-")[1])
    gn = gname(grade)
    CUR[0] = gn
    for i, u in enumerate(units(grade), 1):
        if only and i not in only and u.slug not in only:
            continue
        for k in range(8):
            un = Unit(146000 + 100 * n + i + 7 * k)
            R = un.R
            E = en_core.En(R, P)
            V = en_vocab.Vocab(R, P)
            X = en_read.Read(R, P)
            _, kl, sl, titles = u.sets
            spec = NU._de_sets(kl, sl)(E, V, X)
            assert len(titles) == 5 and len(spec) == 5, u.slug
            try:
                sets = [{"title": conv(t), "items": [_item(x) for x in un.take(mk, 20)]} for t, (_, mk) in zip(titles, spec)]
                break
            except AssertionError as e:
                err = e
        else:
            raise AssertionError("%s: %s" % (u.slug, err))
        balance(sets, R)
        for s in sets:
            for it in s["items"]:
                check(it["q"] + " " + " ".join(it["c"]) + " " + it["e"], u.slug)
                assert len({re.sub(r"\s+", " ", c).strip().lower() for c in it["c"]}) == len(it["c"]), (u.slug, it["c"])
        f = conv
        body = lesson([f(x) for x in u.think], [example(f(q), [f(x) for x in st], f(a)) for q, st, a in u.ex], [(f(a), f(b)) for a, b in u.mist])
        title, short, meta, kb, ks = f(u.title), f(u.short), f(u.meta), f(u.kb), f(u.ks)
        faq = [{"q": f(q), "a": f(a)} for q, a in u.faq]
        gr = GRAAD[n]
        std = f(u.std) + " (samenvatting; eindtermen Engels %s graad secundair onderwijs, Vlaanderen; streefniveau %s van het Europees Referentiekader)." % (gr, NIVEAU[gr])
        for s in [title, short, meta, kb, ks, body, std] + [x["q"] + " " + x["a"] for x in faq]:
            check(s, u.slug)
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u.slug, len(title), len(kb), len(ks))
        write_unit("be-vl", "english", grade, {
            "slug": u.slug, "title": NU.plain(title),
            "seo_title": NU.plain("%s – Engels %s: werkbladen met oplossingen" % (short, gn)),
            "short_title": NU.plain(short), "domain": DOM[u.dom],
            "standard_code": "Eindtermen Engels %s graad · %s" % (gr, DOM[u.dom]),
            "standard_url": STD_URL, "standard_text": std,
            "meta_desc": NU.plain(meta), "key_big": NU.plain(kb), "key_sub": NU.plain(ks),
            "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
