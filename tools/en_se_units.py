# -*- coding: utf-8 -*-
"""
Sverige / Engelska. country `se`, subject `english`（name「Engelska」）, grade `arskurs-1`〜`arskurs-9`・`engelska-1`〜`engelska-3`.
  Enheter: en_se_<grade>.py の UNITS（grade の「-」は「_」、並び順が sort）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Grammatik / W Ordförråd / L Läsförståelse / K Tala, skriva och samtala
    sets: ref("klasse-6", "present-progressive", [5 rubriker]) — set från den tyska enheten, med det svenska språkpaketet
  python3 en_run.py se arskurs-7 [nummer|slug …]     seed は 145000 + 100 × n + nummer（n は arskurs-N が N、engelska-N が 9 + N、足りないときは +7）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from se_common import lesson, example
import en_core
import en_vocab
import en_read
import en_sv

UPDATED = "2026-11-30"
GRADES = ["arskurs-%d" % i for i in range(1, 10)] + ["engelska-%d" % i for i in range(1, 4)]
N = {g: (int(g[8:]) if g.startswith("arskurs") else 9 + int(g[9:])) for g in GRADES}
LAB = {g: ("årskurs %s" % g[8:] if g.startswith("arskurs") else "Engelska nivå %s" % g[9:]) for g in GRADES}
DOM = {"G": "Grammatik", "W": "Ordförråd", "L": "Läsförståelse", "K": "Tala, skriva och samtala"}
STD_URL = "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/engelska"
STD_URL_GY = "https://syllabuswebb.skolverket.se/subject/ENGE/1/pdf"
SRC = {"1–3": "(sammanfattning; Lgr22, kursplan i engelska, centralt innehåll i årskurs 1–3)",
       "4–6": "(sammanfattning; Lgr22, kursplan i engelska, centralt innehåll i årskurs 4–6; nationellt prov i årskurs 6)",
       "7–9": "(sammanfattning; Lgr22, kursplan i engelska, centralt innehåll i årskurs 7–9; nationellt prov i årskurs 9)",
       "gy": "(sammanfattning; Gy25, ämnesplan i engelska, nivå %s)"}
SWAP = [("lives in ____ Germany", "lives in ____ France"), ("lives in Germany.", "lives in France."),
        ("the German school-leaving exam", "the Swedish national test"), ("in Germany", "in Sweden"), ("from Germany", "from Sweden"),
        ("to Germany", "to Sweden"), ("I lived in Bonn", "I lived in Uppsala"), ("lived in Bonn", "lived in Uppsala")]
LEAKS = ["Germany", "Bonn", "Abitur", "German school", "ß", "Klasse", "Englisch", "Polsk", "matura"]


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
    return re.sub("„([^“”„]*)“", "”\\1”", s)


def _swap(it):
    it["q"], it["e"] = sw(it["q"]), sw(it["e"])
    it["c"] = [sw(c) for c in it["c"]]
    return it


def _check(s, where):
    for w in LEAKS:
        assert w not in s, (where, w, s[:200])


def build(grade, units, only=None):
    n = N[grade]
    lo = n >= 10
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        for k in range(8):
            un = Unit(145000 + 100 * n + i + 7 * k)
            R = un.R
            E = en_core.En(R, en_sv.P)
            V = en_vocab.Vocab(R, en_sv.P)
            X = en_read.Read(R, en_sv.P)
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
            code, url, src = "Gy25 Engelska nivå %d · " % (n - 9), STD_URL_GY, SRC["gy"] % (n - 9)
        else:
            st = "1–3" if n <= 3 else ("4–6" if n <= 6 else "7–9")
            code, url, src = "Lgr22 Engelska åk %s · " % st, STD_URL, SRC[st]
        write_unit("se", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – engelska %s: arbetsblad med facit" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom], "standard_code": code + DOM[u.dom],
            "standard_url": url, "standard_text": u.std + " " + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
