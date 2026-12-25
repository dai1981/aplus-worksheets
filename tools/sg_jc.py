# -*- coding: utf-8 -*-
"""
SG / Maths / JC 1–2 (Singapore-Cambridge GCE A-Level H2 Mathematics, syllabus 9758).
The units are the UK A level units (uk_alevel_units, uk_gap_units) built with a new seed, Singapore names, $ and number style (xport.Country),
and written as content/sg/maths/jc-1|2/{slug}.json.
  python3 sg_jc.py [1|2|slug …]      seed: 97000 + 100 × JC + sort
"""
import random
import re
import sys
import ws_common
import uk_alevel
import uk_alevel_units as UU

import xport
import sg_sec

URL = "https://www.moe.gov.sg/-/media/files/post-secondary/syllabuses/maths/2024-pre-university-h2-mathematics.pdf"
DOM = {"P": "Pure Mathematics", "S": "Probability and Statistics"}
UPDATED = "2026-12-08"
# where the unit goes beyond the 9758 syllabus of 2024 (checked in the MOE syllabus): added to standard_text
NOTE = {
        "complex-numbers-in-polar-form": " In the syllabus examined from 2025, polar and exponential form are part of H2 Further Mathematics (9649) and not of H2 Mathematics (9758).",
        "binomial-distribution-and-hypothesis-testing": " H2 Mathematics examines the binomial distribution; its hypothesis tests are about a population mean, so the test for a proportion here is extra practice.",
        "hypothesis-testing-normal-and-correlation": " H2 Mathematics examines tests for a population mean; the test for a correlation coefficient is extra practice."
}
# (JC, sort, slug, UK year, section, topic)
UNITS = [
    (1, 1, "functions-and-modulus", 13, "P", "1.1 Functions"),
    (1, 2, "graphs-and-transformations", 12, "P", "1.2 Graphs and transformations"),
    (1, 3, "equations-and-inequalities", 12, "P", "1.3 Equations and inequalities"),
    (1, 4, "sequences-and-series", 13, "P", "2.1 Sequences and series"),
    (1, 5, "binomial-expansion", 12, "P", "5.2 Maclaurin series"),
    (1, 6, "trigonometric-functions-and-formulae", 13, "P", "1.2 Graphs and transformations"),
    (1, 7, "vectors-in-3d", 13, "P", "3.1 Basic properties of vectors in two and three dimensions"),
    (1, 8, "differentiation", 12, "P", "5.1 Differentiation"),
    (1, 9, "differentiation-techniques", 13, "P", "5.1 Differentiation"),
    (1, 10, "probability", 12, "S", "6.1 Probability"),
    (1, 11, "conditional-probability", 13, "S", "6.1 Probability"),
    (2, 1, "integration", 12, "P", "5.3 Integration techniques"),
    (2, 2, "integration-techniques", 13, "P", "5.3 Integration techniques"),
    (2, 3, "partial-fractions", 13, "P", "5.3 Integration techniques"),
    (2, 4, "parametric-and-differential-equations", 13, "P", "5.5 Differential equations"),
    (2, 5, "binomial-distribution-and-hypothesis-testing", 12, "S", "6.2 Discrete random variables"),
    (2, 6, "normal-distribution", 13, "S", "6.3 Normal distribution"),
    (2, 7, "statistical-sampling-and-data", 12, "S", "6.4 Sampling"),
    (2, 8, "hypothesis-testing-normal-and-correlation", 13, "S", "6.5 Hypothesis testing"),
    (1, 12, "maclaurin-series", None, "P", "5.2 Maclaurin series"),
    (2, 9, "complex-numbers", None, "P", "4.1 Complex numbers expressed in cartesian form"),
    (2, 10, "complex-numbers-in-polar-form", None, "P", "4.2 Complex numbers expressed in polar form"),
]
CFG = xport.Country("sg", sg_sec.GIRLS, sg_sec.BOYS, sg_sec.PLACES, sg_sec.sgd, sg_sec.comma,
                    [("pupils", "students"), ("Pupils", "Students"), ("suvat equations", "kinematics formulae"), ("suvat", "kinematics")],
                    r"£|\bpence\b|\bGCSE|\bUK\b|Britain|British|England|London|\bmiles?\b|\bmph\b|\binch|\bfeet\b|\bA[- ]level|\bAS\b|\bYear 1[23]\b|\bOCR\b|\bAQA\b|Edexcel|\bVAT\b|°F")


def find(uk_year, slug):
    import uk_gap_units
    for u in UU.units() + UU.units13() + uk_gap_units.units():
        if u["slug"] == slug and u["year"] == uk_year:
            return u
    raise KeyError(slug)


def build(slug, off=0):
    for (jc, sort, s, uky, sec, topic) in UNITS:
        if s != slug:
            continue
        got = {}
        uk_alevel.write_unit = lambda c, sub, g, d: got.update(d)
        if uky is None:
            import sg_jc_own
            o = sg_jc_own.UNITS[s]
            u = {"std": o["std"]}
            uk_alevel.unit(13, s, sort, "P", o["title"], o["short"], o["std"], o["meta"].replace("JC %d H2 Maths" % jc, "Year 13 A level maths"), o["kb"], o["ks"],
                           "".join("<p>%s</p>" % t for t in o["think"]), o["ex"], ["%s %s" % (a, b) for a, b in o["mist"]], o["faq"], o["spec"], 97000 + 100 * jc + sort + off)
        else:
            u = find(uky, s)
        if uky is not None:
          uk_alevel.unit(uky, s, sort, u["strand"], u["title"], u["short"], u["std"], u["meta"], u["kb"], u["ks"], u["think"], u["ex"], u["mist"],
                       u["faq"], u["spec"], 97000 + 100 * jc + sort + off)
        rep = [("Year 13", "JC %d" % jc), ("Year 12", "JC %d" % jc)]
        A = lambda t: CFG.text(t, rep)
        d = got
        for st in d["sets"]:
            st["title"] = A(st["title"])
            for it in st["items"]:
                it["q"], it["e"] = A(it["q"]), A(it["e"])
                it["c"] = [A(c) for c in it["c"]]
        meta = re.sub(r"^Free Year 1[23] A level maths worksheets", "Free JC %d H2 Maths worksheets" % jc, d["meta_desc"])
        d.update(meta_desc=A(meta), key_big=A(d["key_big"]), key_sub=A(d["key_sub"]), body_html=A(d["body_html"]),
                 faq=[{"q": A(f["q"]), "a": A(f["a"])} for f in d["faq"]], title=A(d["title"]), short_title=A(d["short_title"]))
        small = {"and", "of", "in", "the", "a", "to", "or"}
        ts = " ".join(w if (i and w in small) else w[0].upper() + w[1:] for i, w in enumerate(d["short_title"].split()))
        d.update(seo_title="JC%d H2 Maths: %s Worksheets (A-Level 9758 with Answers)" % (jc, ts),
                 domain=DOM[sec], standard_code="H2 Further Mathematics (9649): Complex numbers" if s == "complex-numbers-in-polar-form" else "H2 Mathematics (9758): %s" % topic, standard_url=URL,
                 standard_text=A(u["std"]).rstrip(".") + " (summary; Singapore-Cambridge GCE A-Level H2 Mathematics 9758, %s)." % topic + NOTE.get(s, ""),
                 sort=sort, updated=UPDATED)
        xport.check(CFG, s, [{"title": st["title"], "items": st["items"]} for st in d["sets"]],
                    [d["meta_desc"], d["key_big"], d["key_sub"], d["body_html"], d["title"], d["standard_text"]] + [x for f in d["faq"] for x in (f["q"], f["a"])])
        ws_common.write_unit("sg", "maths", "jc-%d" % jc, d)
        print("wrote sg jc-%d %s" % (jc, s))
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for x in UNITS:
        if len(sys.argv) < 2 or str(x[0]) in sys.argv[1:] or x[2] in sys.argv[1:]:
            for off in range(0, 6000, 1000):
                try:
                    build(x[2], off)
                    break
                except AssertionError as e:
                    print("retry", x[2], off, str(e)[:120])
