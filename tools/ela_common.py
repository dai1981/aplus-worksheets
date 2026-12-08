# -*- coding: utf-8 -*-
"""
Shared helpers for US English Language Arts (subject `ela`, Common Core State Standards for ELA & Literacy).
Same rules as the other generators: HTML attributes in single quotes, no backslashes, no emoji.
All sentences and passages are written for this site (no copied texts).

A unit is 5 sets of 20 questions (easy -> hard). Makers return an item (or None) and Unit.take keeps
every question in the unit different (question text + answer).
"""
import re
from sci_common import Unit, item, bank, lesson, kid_lesson, pick   # noqa: F401
from ws_common import write_unit, People, GIRLS, BOYS   # noqa: F401

UPDATED = "2026-12-08"
STRANDS = {"RL": "Reading: Literature", "RI": "Reading: Informational Text", "RF": "Reading: Foundational Skills",
           "L": "Language", "W": "Writing", "SL": "Speaking and Listening"}
GRADE_NAME = {"kindergarten": "Kindergarten", "grade-1": "Grade 1", "grade-2": "Grade 2", "grade-3": "Grade 3", "grade-4": "Grade 4",
              "grade-5": "Grade 5", "grade-6": "Grade 6", "grade-7": "Grade 7", "grade-8": "Grade 8",
              "grades-9-10": "Grades 9–10", "grades-11-12": "Grades 11–12"}
KIDS = ("kindergarten", "grade-1", "grade-2")
US_BAD = re.compile(r"\b(colour|favourite|behaviour|neighbour|centre|metre|litre|organise|realise|grey|mum|pupils?|maths|theatre|travelled|jewellery)\b", re.I)


def std_url(code):
    """'L.3.1b' -> https://www.thecorestandards.org/ELA-Literacy/L/3/"""
    s, g = code.split(".")[:2]
    return "https://www.thecorestandards.org/ELA-Literacy/%s/%s/" % (s, g)


def domain_of(code):
    return STRANDS[code.split(".")[0]]


def q(s):
    """A sentence shown inside a question."""
    return "<i>%s</i>" % s


def u(w):
    return "<u>%s</u>" % w


def cap(s):
    return s[0].upper() + s[1:] if s else s


def an(w):
    return ("an " if w[0].lower() in "aeiou" and not w.lower().startswith(("uni", "use", "eu", "one")) else "a ") + w


def clean(t):
    return re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", t, flags=re.S)


def make(grade, slug, sort, code, std_text, title, short, meta, key_big, key_sub, body, faq, sets, domain=None, seo=None):
    gname = GRADE_NAME[grade]
    seo_title = seo or "%s Worksheets – %s ELA (Common Core)" % (short, gname)
    for k in (title, seo_title, short, meta, key_big, key_sub):
        assert "<" not in k, k
    assert len(seo_title) <= 95, seo_title
    if grade in KIDS:
        assert len(title) <= 40 and len(key_big) <= 40 and len(key_sub) <= 90, (title, key_big, key_sub)
    else:
        assert len(title) <= 70 and len(key_big) <= 60 and len(key_sub) <= 150, (title, key_big, key_sub)
    codes = [c.strip() for c in code.split(",")]
    texts = [title, meta, key_big, key_sub, body, std_text] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        m = US_BAD.search(clean(t))
        assert not m, (slug, m.group(0), t[:120])
        assert "\\" not in t, t[:80]
    unit = {
        "slug": slug, "title": title, "seo_title": seo_title, "short_title": short,
        "domain": domain or domain_of(codes[0]),
        "standard_code": code, "standard_url": std_url(codes[0]), "standard_text": std_text,
        "meta_desc": meta, "key_big": key_big, "key_sub": key_sub, "body_html": body,
        "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    }
    write_unit("us", "ela", grade, unit)


def item_cs(q_, a, wrong, e):
    """Like item, but choices may differ only in capital letters (capitalization questions)."""
    c = [a] + list(wrong)
    assert len(c) == 4 and len({x.strip() for x in c}) == 4, (q_, c)
    assert "\\" not in q_ + e + "".join(c), q_
    return {"q": q_, "c": c, "a": 0, "e": e}
