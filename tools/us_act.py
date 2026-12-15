# -*- coding: utf-8 -*-
"""
ACT (enhanced ACT, from 2025) - country `us`, subject `act`, grades = test sections (english, math, reading, science).
One unit = one skill with 1000 questions (50 sets x 20, easy -> test level, 4 answer choices like the enhanced ACT).
All questions are written here; several makers are shared with the SAT generators (us_sat_*.py).
Runner:  python3 us_act.py math [slug|number ...]   seed: 800000 + 10000 x section + sort
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import re
import sys
from uk_11p import Gen, plain   # noqa: F401
from ws_common import write_unit
from us_sat import GB

UPDATED = "2026-12-14"
SECT = {"english": (1, "English", ["us_act_en"]),
        "math": (2, "Math", ["us_act_ma", "us_act_ma2"]),
        "reading": (3, "Reading", ["us_act_rd"]),
        "science": (4, "Science", ["us_act_sci"])}
URL = "https://www.act.org/content/act/en/products-and-services/the-act/test-preparation.html"
SAT_WORD = re.compile(r"\bSAT\b|Digital SAT|College Board")


def make(sect, slug, sort, short, title, meta, kb, ks, std, body, faq, sets, dom, skill):
    n, sname, _ = SECT[sect]
    seo = "ACT %s: %s – 1000 Practice Questions" % (sname, short)
    for k in (title, seo, short, meta, kb, ks):
        assert "<" not in k, k
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    texts = [title, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            assert len(it["c"]) == 4, it
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        p = plain(t)
        m = GB.search(p)
        assert not m, (slug, m.group(0), t[:100])
        m = SAT_WORD.search(p)
        assert not m, (slug, m.group(0), t[:120])
        assert "\\" not in t, t[:80]
        assert not re.search(r"\bNone\b(?! of)", p), (slug, t[:120])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom,
            "standard_code": "ACT %s: %s" % (sname, skill), "standard_url": URL,
            "standard_text": std + " (practice in the style of the ACT %s test, reporting category: %s)" % (sname, dom),
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
    write_unit("us", "act", sect, unit)


def units(sect):
    out = []
    for f in SECT[sect][2]:
        try:
            out += importlib.import_module(f).UNITS
        except ModuleNotFoundError as e:
            if e.name != f:
                raise
    return out


def build(sect, slug, sort, fn, dom, skill):
    G = Gen(800000 + 10000 * SECT[sect][0] + sort)
    d = fn(G)
    make(sect, slug, sort, d["short"], d["title"], d["meta"], d["kb"], d["ks"], d["std"], d["body"], d["faq"], d["sets"], dom, skill)


if __name__ == "__main__":
    s = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn, dom, skill in units(s):
        if not want or slug in want or str(sort) in want:
            build(s, slug, sort, fn, dom, skill)
            print("ok", slug)
