# -*- coding: utf-8 -*-
"""
Norge / Engelsk (LK20). Laget fra de svenske enhetene (en_se_*) med Apertium (nordic_src) og språkpakken en_nb.
Sverige / Engelska (opprinnelig). country `se`, subject `english`（name「Engelska」）, grade `arskurs-1`〜`arskurs-9`・`engelska-1`〜`engelska-3`.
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
from se_common import lesson as _lesson, example as _example
import en_core
import en_vocab
import en_read
import en_nb as en_sv

UPDATED = "2026-12-30"
GRADES = ["%d-trinn" % i for i in range(2, 11)] + ["vg%d" % i for i in range(1, 4)]
N = {g: (int(g.split("-")[0]) - 1 if g.endswith("trinn") else 9 + int(g[2:])) for g in GRADES}   # same numbers as the Swedish units (seed)
LAB = {g: ("%s. trinn" % g.split("-")[0] if g.endswith("trinn") else ("Vg1" if g == "vg1" else ("Engelsk 1 (Vg2)" if g == "vg2" else "Engelsk 2 (Vg3)"))) for g in GRADES}
DOM = {"G": "Grammatikk", "W": "Ordforråd", "L": "Leseforståelse", "K": "Muntlig og skriftlig kommunikasjon"}
STD_URL = "https://www.udir.no/lk20/eng01-06"
STD_URL_GY = "https://www.udir.no/lk20/eng04-02"
SRC = {"1–4": "(sammendrag; LK20, læreplan i engelsk, kompetansemål etter 4. trinn)",
       "5–7": "(sammendrag; LK20, læreplan i engelsk, kompetansemål etter 7. trinn; nasjonale prøver på 5. og 8. trinn)",
       "8–10": "(sammendrag; LK20, læreplan i engelsk, kompetansemål etter 10. trinn)",
       "vg1": "(sammendrag; LK20, læreplan i engelsk, kompetansemål etter Vg1 studieforberedende)",
       "vg2": "(sammendrag; LK20, læreplan i engelsk (programfag), Engelsk 1)",
       "vg3": "(sammendrag; LK20, læreplan i engelsk (programfag), Engelsk 2)"}
SWAP = [("lives in ____ Germany", "lives in ____ France"), ("lives in Germany.", "lives in France."),
        ("the German school-leaving exam", "the Norwegian exam"), ("the Swedish national test", "the Norwegian exam"), ("in Germany", "in Norway"), ("from Germany", "from Norway"),
        ("to Germany", "to Norway"), ("in Sweden", "in Norway"), ("from Sweden", "from Norway"), ("to Sweden", "to Norway"), ("Swedish", "Norwegian"), ("Sweden", "Norway"),
        ("I lived in Bonn", "I lived in Bergen"), ("lived in Bonn", "lived in Bergen"), ("Uppsala", "Bergen"), ("Stockholm", "Oslo"), ("Gothenburg", "Trondheim"), ("Gotland", "Lofoten"), ("Malmö", "Tromsø"), ("Umeå", "Bodø")]
LEAKS = ["Germany", "Bonn", "Abitur", "German school", "ß", "Klasse", "Englisch", "Polsk", "matura", "Sweden", "Swedish", "Lgr22", "Gy25", "svensk", "Sverige", "ä", "ö", "Ä", "Ö"]
HEAD = [("<h2>Så tänker du</h2>", "<h2>Slik tenker du</h2>"), ("<h2>Vanliga fel</h2>", "<h2>Vanlige feil</h2>"), ("<th>Fel</th><th>Rätt</th>", "<th>Feil</th><th>Riktig</th>"),
        ("<span class='sn-ex-t'>Exempel</span>", "<span class='sn-ex-t'>Eksempel</span>")]


def lesson(*a, **k):
    h = _lesson(*a, **k)
    for x, y in HEAD:
        h = h.replace(x, y)
    return h


def example(*a, **k):
    return _example(*a, **k).replace("<span class='sn-ex-t'>Exempel</span>", "<span class='sn-ex-t'>Eksempel</span>")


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


def slugify(s):
    import unicodedata
    s = s.lower().replace("æ", "ae").replace("ø", "o").replace("å", "a").replace("’", "").replace("'", "")
    s = "".join(ch for ch in unicodedata.normalize("NFKD", s) if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:70].rstrip("-")


def build(grade, units, only=None):
    n = N[grade]
    lo = n >= 10
    seen = set()
    import json, os
    lp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nordic_slugs_no.json")
    lock = json.load(open(lp)) if os.path.exists(lp) else {}   # published slugs stay the same
    for u in units:
        if hasattr(u, "slug_se"):
            u.slug = u.slug_se
        sl = lock.get("english/%s/%s" % (grade, u.slug)) or slugify(u.short)
        k = 2
        while sl in seen:
            sl = slugify(u.short) + "-%d" % k
            k += 1
        seen.add(sl)
        lock["english/%s/%s" % (grade, u.slug)] = sl
        u.slug_se, u.slug = u.slug, sl
    if not only:
        json.dump(lock, open(lp, "w"), ensure_ascii=False, indent=0, sort_keys=True)   # lock the slugs (new units are added)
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
            code, url, src = "LK20 Engelsk %s · " % LAB[grade], (STD_URL if grade == "vg1" else STD_URL_GY), SRC[grade]
        else:
            t = n + 1
            st = "1–4" if t <= 4 else ("5–7" if t <= 7 else "8–10")
            code, url, src = "LK20 Engelsk etter %s. trinn · " % st.split("–")[1], STD_URL, SRC[st]
        write_unit("no", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – engelsk %s: arbeidsark med fasit" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom], "standard_code": code + DOM[u.dom],
            "standard_url": url, "standard_text": u.std + " " + src,
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
