# -*- coding: utf-8 -*-
"""
KS2 SATs (the national curriculum tests taken at the end of Year 6 in England) - country `uk`, subject `ks2-sats`,
grades = test papers (arithmetic, maths-reasoning, reading, grammar-punctuation-and-spelling).
One unit = one question type with 1000 questions (50 sets x 20, easy -> test level). All questions are written here.
Runner:  python3 uk_sats.py arithmetic [slug|number ...]   seed: 780000 + 10000 x paper + sort
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import re
import sys
from uk_11p import Gen, plain   # noqa: F401  (same 50 x 20 engine as the 11+)
from ws_common import write_unit

UPDATED = "2026-12-13"
SECT = {"arithmetic": (1, "Arithmetic", ["uk_sats_ar"],
                       "https://www.gov.uk/government/publications/key-stage-2-mathematics-test-framework"),
        "maths-reasoning": (2, "Maths Reasoning", ["uk_sats_mr", "uk_sats_mr2"],
                            "https://www.gov.uk/government/publications/key-stage-2-mathematics-test-framework"),
        "reading": (3, "Reading", ["uk_sats_rd"],
                    "https://www.gov.uk/government/publications/key-stage-2-english-reading-test-framework"),
        "grammar-punctuation-and-spelling": (4, "Grammar, Punctuation and Spelling", ["uk_sats_gps", "uk_sats_gps2"],
                                             "https://www.gov.uk/government/publications/key-stage-2-english-grammar-punctuation-and-spelling-test-framework")}
SHORT = {"maths-reasoning": "Reasoning", "grammar-punctuation-and-spelling": "GPS"}
US = re.compile(r"\b(color|colors|favorite|behavior|center|centers|liter|liters|meter|meters|gray|mom|math|program|organize|realize|recognize|theater|traveled|candy|cookie|cookies)\b", re.I)


def make(sect, slug, sort, short, title, meta, kb, ks, std, body, faq, sets, dom):
    n, sname, _, url = SECT[sect]
    seo = "KS2 SATs %s: %s – 1000 Practice Questions" % (SHORT.get(sect, sname), short)
    for k in (title, seo, short, meta, kb, ks):
        assert "<" not in k, k
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    texts = [title, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = US.search(re.sub(r"\b[A-Z]{2,}\b", " ", plain(t)))
        assert not m, (slug, m.group(0), t[:100])
        assert "\\" not in t, t[:80]
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom,
            "standard_code": "KS2 SATs %s: %s" % (sname, short), "standard_url": url,
            "standard_text": std + " (practice in the style of the key stage 2 national curriculum tests (SATs) taken in Year 6 in England)",
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
    write_unit("uk", "ks2-sats", sect, unit)


def units(sect):
    out = []
    for f in SECT[sect][2]:
        out += importlib.import_module(f).UNITS
    return out


CAPPED = {"sentence-types", "clauses-and-conjunctions", "figurative-language", "spelling"}   # 同じ問いと正解が何度も出ないように


def build(sect, slug, sort, fn, dom):
    G = Gen(780000 + 10000 * SECT[sect][0] + sort)
    if slug in CAPPED:
        G.cap = 3
    d = fn(G)
    make(sect, slug, sort, d["short"], d["title"], d["meta"], d["kb"], d["ks"], d["std"], d["body"], d["faq"], d["sets"], dom)


if __name__ == "__main__":
    s = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn, dom in units(s):
        if not want or slug in want or str(sort) in want:
            build(s, slug, sort, fn, dom)
