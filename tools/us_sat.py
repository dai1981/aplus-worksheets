# -*- coding: utf-8 -*-
"""
SAT (Digital SAT, College Board) - country `us`, subject `sat`, grades = test sections (math, reading-and-writing).
One unit = one SAT skill with 1000 questions (50 sets x 20, easy -> test level). All questions are written here.
Runner:  python3 us_sat.py math [slug|number ...]   seed: 790000 + 10000 x section + sort
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import re
import sys
from uk_11p import Gen, plain   # noqa: F401  (same 50 x 20 engine as the 11+)
from ws_common import write_unit

UPDATED = "2026-12-13"
SECT = {"math": (1, "Math", ["us_sat_alg", "us_sat_ps", "us_sat_geo"]),
        "reading-and-writing": (2, "Reading and Writing", ["us_sat_rw", "us_sat_rw2"])}
URL = "https://satsuite.collegeboard.org/sat/whats-on-the-test"
GB = re.compile(r"\b(colour|colours|favourite|behaviour|centre|centres|metre|metres|litre|litres|grey|maths|programme|organise|realise|"
                r"recognise|theatre|travelled|pupils|neighbour|neighbours|labour|analyse|apologise|cheque|tyre|kerb|aluminium|"
                r"lorry|petrol|autumn|fortnight|whilst|amongst)\b", re.I)


def make(sect, slug, sort, short, title, meta, kb, ks, std, body, faq, sets, dom, skill):
    n, sname, _ = SECT[sect]
    seo = "SAT %s: %s – 1000 Practice Questions" % (sname, short)
    for k in (title, seo, short, meta, kb, ks):
        assert "<" not in k, k
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    texts = [title, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = GB.search(plain(t))
        assert not m, (slug, m.group(0), t[:100])
        assert "\\" not in t, t[:80]
        assert "None" not in plain(t), (slug, t[:120])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom,
            "standard_code": "SAT %s: %s" % (sname, skill), "standard_url": URL,
            "standard_text": std + " (practice in the style of the Digital SAT, %s section, domain: %s)" % (sname, dom),
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
    write_unit("us", "sat", sect, unit)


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
    G = Gen(790000 + 10000 * SECT[sect][0] + sort)
    d = fn(G)
    make(sect, slug, sort, d["short"], d["title"], d["meta"], d["kb"], d["ks"], d["std"], d["body"], d["faq"], d["sets"], dom, skill)


if __name__ == "__main__":
    s = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn, dom, skill in units(s):
        if not want or slug in want or str(sort) in want:
            build(s, slug, sort, fn, dom, skill)
            print("ok", slug)
