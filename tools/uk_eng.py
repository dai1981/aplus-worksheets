# -*- coding: utf-8 -*-
"""
UK English (National Curriculum in England: English programmes of study, KS1-KS3) - country `uk`, subject `english`.
British spelling and terms (full stop, inverted commas, semi-colon, fronted adverbial). All sentences written for this site.
Runner:  python3 uk_eng.py year-6 [slug|number ...]   seed: 620000 + 1000 x year + sort
"""
import importlib
import re
import sys
from sci_common import Unit, item, lesson, pick   # noqa: F401
from ws_common import write_unit

UPDATED = "2026-12-08"
STD_URL = "https://www.gov.uk/government/publications/national-curriculum-in-england-english-programmes-of-study"
STD_URL_GCSE = "https://www.gov.uk/government/publications/gcse-english-language-and-gcse-english-literature-new-content"
AREA = {"G": "Grammar", "P": "Punctuation", "S": "Spelling", "V": "Vocabulary", "R": "Reading comprehension", "W": "Writing", "L": "Spoken language"}
KS3 = {"G": "Grammar and vocabulary", "P": "Grammar and vocabulary", "S": "Grammar and vocabulary", "V": "Grammar and vocabulary", "R": "Reading", "W": "Writing", "L": "Spoken language"}
GCSE = {"G": "Writing (vocabulary, grammar and accuracy)", "P": "Writing (vocabulary, grammar and accuracy)", "S": "Writing (vocabulary, grammar and accuracy)", "V": "Writing (vocabulary, grammar and accuracy)", "R": "Reading", "W": "Writing", "L": "Spoken language"}
STAT = {"G": "Vocabulary, grammar and punctuation", "P": "Vocabulary, grammar and punctuation", "S": "Spelling (Appendix 1)",
        "V": "Vocabulary, grammar and punctuation", "R": "Reading – comprehension", "W": "Writing"}
UK_BAD = re.compile(r"\b(color|colors|colored|favorite|behavior|neighbor|neighbors|center|centered|liter|organize|organized|realize|realized|recognize|"
                    r"gray|mom|moms|math|theater|traveled|traveling|jewelry|apologize|vacation|cookie|cookies|candy|sidewalk|mailman|soccer|"
                    r"period at the end|quotation marks|semicolon|semicolons|fall term|eraser|flashlight|diaper|grade \d)\b", re.I)
FILES = {"year-10": ["uk_eng_y10"], "year-11": ["uk_eng_y11"], "year-7": ["uk_eng_y7"], "year-8": ["uk_eng_y8"], "year-9": ["uk_eng_y9"], "year-1": ["uk_eng_y1"], "year-2": ["uk_eng_y2"], "year-3": ["uk_eng_y3a", "uk_eng_y3b"], "year-4": ["uk_eng_y4a", "uk_eng_y4b"], "year-5": ["uk_eng_y5a", "uk_eng_y5b"], "year-6": ["uk_eng_y6a", "uk_eng_y6b"]}
YN = {"year-%d" % i: i for i in range(1, 14)}


def q(s):
    return "<i>%s</i>" % s


def cap(s):
    return s[0].upper() + s[1:] if s else s


def clean(t):
    return re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", t, flags=re.S)


def make(year, slug, sort, area, std_text, title, short, meta, key_big, key_sub, body, faq, sets):
    n = YN[year]
    seo = "Year %d English: %s Worksheets (%s)" % (n, short, "KS3" if 7 <= n <= 9 else "GCSE" if n >= 10 else ("SPaG" if area in "GPSV" else "Reading"))
    for k in (title, seo, short, meta, key_big, key_sub):
        assert "<" not in k, k
    assert len(seo) <= 95, seo
    lim = (40, 40, 90) if n <= 2 else (70, 60, 150)
    assert len(title) <= lim[0] and len(key_big) <= lim[1] and len(key_sub) <= lim[2], (title, key_big, key_sub)
    texts = [title, meta, key_big, key_sub, body, std_text] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        m = UK_BAD.search(clean(t))
        assert not m, (slug, m.group(0), t[:120])
        assert "\\" not in t, t[:80]
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": AREA[area],
            "standard_code": ("GCSE English Language: %s" % GCSE[area]) if n >= 10 else ("KS3: %s" % KS3[area]) if 7 <= n <= 9 else "Year %d: %s" % (n, STAT[area]), "standard_url": STD_URL_GCSE if n >= 10 else STD_URL, "standard_text": std_text,
            "meta_desc": meta, "key_big": key_big, "key_sub": key_sub, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("uk", "english", year, unit)


def units(year):
    out = []
    for f in FILES[year]:
        out += importlib.import_module(f).UNITS
    return out


def build(year, slug, sort, fn):
    U = Unit(620000 + 1000 * YN[year] + sort)
    d = fn(U)
    make(year, slug, sort, d["area"], d["std"], d["title"], d["short"], d["meta"], d["kb"], d["ks"], d["body"], d["faq"], d["sets"])


if __name__ == "__main__":
    y = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn in units(y):
        if not want or slug in want or str(sort) in want:
            build(y, slug, sort, fn)
            print("wrote", y, slug)
