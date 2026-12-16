# -*- coding: utf-8 -*-
"""
US Social Studies (C3 Framework for Social Studies State Standards, NCSS 2013).
  Units: us_ss_<grade>.py UNITS() -> [H(...)] (H from tx_own: three tables, a mixed set and true/false).
  Every question is checked so that the right answer is never clearly longer than the wrong ones
  (longest wrong answer × 1.3, from 4 words) — such questions are made again.
  python3 us_ss.py us-history [slug|n ...]      seed: 3100000 + 1000 * grade number + sort
"""
import re
import sys
import importlib
import tx_own
from tx_own import K, esc, ok_text
from sci_common import Unit, lesson
from ws_common import write_unit

UPDATED = "2026-12-16"
GRADES = ["grade-3", "grade-4", "grade-5", "grade-6", "grade-7", "grade-8",
          "us-history", "us-government", "world-history", "world-geography", "economics"]
LABEL = {"us-history": "U.S. History", "us-government": "U.S. Government and Civics", "world-history": "World History",
         "world-geography": "World Geography", "economics": "Economics"}
MODULE = {g: "us_ss_" + g.replace("-", "_") for g in GRADES}
DOMAIN = {"H": "History", "C": "Civics", "G": "Geography", "E": "Economics"}
CODE = {"H": "D2.His", "C": "D2.Civ", "G": "D2.Geo", "E": "D2.Eco"}
URL = "https://www.socialstudies.org/standards/c3"
TOPICS = {"history", "civics-and-government", "geography", "economics"}
tx_own.TOPICS = TOPICS


def words(s):
    return len(re.sub(r"<[^>]+>", "", s).split())


def plain(s):
    return re.sub(r"<[^>]+>", "", s)


def long_ok(x):
    """False when the right answer is clearly the longest choice (the giveaway the site avoids)"""
    a = plain(x["c"][x["a"]])
    w = [plain(c) for i, c in enumerate(x["c"]) if i != x["a"]]
    if words(a) < 4:
        return True
    return len(a) <= 1.3 * max(len(t) for t in w)


class SK(K):
    """tx_own.K with a guard: a maker returns None when the answer gives itself away by length"""
    def _g(self, mk):
        def f():
            x = mk()
            if x is None or not long_ok(x):
                return None
            return x
        return f

    def P(self, *a, **k):
        return self._g(K.P(self, *a, **k))

    def G(self, *a, **k):
        return self._g(K.G(self, *a, **k))

    def TF(self, *a, **k):
        return self._g(K.TF(self, *a, **k))

    def B(self, *a, **k):
        return self._g(K.B(self, *a, **k))

    def F(self, *a, **k):
        return self._g(K.F(self, *a, **k))


def H(dom, code, *a, **k):
    """dom: H/C/G/E; code: C3 indicator, e.g. 'D2.His.1.9-12'"""
    return tx_own.H(dom, code, *a, **k)


def seed_of(grade, sort):
    return 3100000 + 1000 * GRADES.index(grade) + sort


def label(grade):
    return LABEL.get(grade) or "Grade " + grade.split("-")[1]


def build(grade, u, sort):
    U_ = Unit(seed_of(grade, sort))
    sets = U_.sets(u["sets"](SK(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [re.sub(r"^([\d,.]+) billion dollars$", r"$\1 billion", re.sub(r"^([\d,.]+) dollars$", r"$\1", esc(c))) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
            assert long_ok(x), (u["slug"], x["q"], x["c"])
    exs = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = lesson(esc(u["think"]), exs, [esc(m) for m in u["mist"]])
    faq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    lab = label(grade)
    dom = u["dom"]
    std = u["std"] + " (summary of the C3 Framework for Social Studies State Standards, %s, %s)" % (DOMAIN[dom], u["code"])
    meta = "Free %s worksheets on %s: %s. 100 practice questions with answers." % (
        lab if grade in LABEL else lab + " social studies", u["short"] if u["short"][1:2].isupper() else u["short"][:1].lower() + u["short"][1:], u["what"])
    seo = "%s: %s Worksheets" % (lab if grade in LABEL else lab + " Social Studies", u["title"])
    if len(seo) > 95:
        seo = "%s: %s Worksheets" % (lab, u["short"])
    unit = {
        "slug": u["slug"], "title": u["title"], "seo_title": seo, "short_title": u["short"],
        "domain": DOMAIN[dom], "standard_code": "C3 Framework: " + u["code"], "standard_url": URL, "standard_text": std,
        "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    }
    write_unit("us", "social-studies", grade, unit)


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS()


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import us_ss
    us_ss.main()
