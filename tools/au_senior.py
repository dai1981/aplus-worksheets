# -*- coding: utf-8 -*-
"""
AU / Maths / Year 11–12 (Australian Curriculum: Senior Secondary Mathematics — Mathematical Methods and Specialist Mathematics).
The units are the UK A level units (uk_alevel_units: units() Year 12, units13() Year 13) built with a new seed, Australian names,
number style and wording (au_port.auify), and written as content/au/maths/year-11|12/{slug}.json.
  python3 au_senior.py [11|12|slug …]      seed: 98000 + 100 × year + sort
"""
import random
import re
import sys
import ws_common
import au_port
import uk_alevel
import uk_alevel_units as UU

URL = {"MM": "https://www.australiancurriculum.edu.au/senior-secondary-curriculum/mathematics/mathematical-methods/",
       "SM": "https://www.australiancurriculum.edu.au/senior-secondary-curriculum/mathematics/specialist-mathematics/"}
COURSE = {"MM": "Mathematical Methods", "SM": "Specialist Mathematics"}
UPDATED = "2026-12-08"
# (AU year, sort, slug, UK year, course, unit, topic)
UNITS = [
    (11, 1, "quadratics", 12, "MM", 1, "Functions and graphs"),
    (11, 2, "equations-and-inequalities", 12, "MM", 1, "Functions and graphs"),
    (11, 3, "polynomials-and-the-factor-theorem", 12, "MM", 1, "Functions and graphs"),
    (11, 4, "graphs-and-transformations", 12, "MM", 1, "Functions and graphs"),
    (11, 5, "straight-lines-and-circles", 12, "MM", 1, "Functions and graphs"),
    (11, 6, "binomial-expansion", 12, "MM", 1, "Counting and probability"),
    (11, 7, "probability", 12, "MM", 1, "Counting and probability"),
    (11, 8, "trigonometry", 12, "MM", 1, "Trigonometric functions"),
    (11, 9, "radians-arcs-and-sectors", 13, "MM", 1, "Trigonometric functions"),
    (11, 10, "exponentials-and-logarithms", 12, "MM", 2, "Exponential functions"),
    (11, 11, "sequences-and-series", 13, "MM", 2, "Arithmetic and geometric sequences and series"),
    (11, 12, "differentiation", 12, "MM", 2, "Introduction to differential calculus"),
    (11, 13, "vectors", 12, "SM", 1, "Vectors in the plane"),
    (11, 14, "proof", 12, "SM", 2, "Mathematical proof"),
    (12, 1, "differentiation-techniques", 13, "MM", 3, "Further differentiation and applications"),
    (12, 2, "integration", 12, "MM", 3, "Integrals"),
    (12, 3, "conditional-probability", 13, "MM", 3, "Discrete random variables"),
    (12, 4, "normal-distribution", 13, "MM", 4, "Continuous random variables and the normal distribution"),
    (12, 5, "functions-and-modulus", 13, "SM", 3, "Functions and sketching graphs"),
    (12, 6, "trigonometric-functions-and-formulae", 13, "SM", 2, "Trigonometry"),
    (12, 7, "vectors-in-3d", 13, "SM", 3, "Vectors in three dimensions"),
    (12, 8, "integration-techniques", 13, "SM", 4, "Integration and applications of integration"),
    (12, 9, "parametric-and-differential-equations", 13, "SM", 4, "Applications of calculus"),
    (12, 10, "kinematics", 12, "SM", 4, "Rectilinear motion"),
]
LEAKS = re.compile(au_port.LEAKS.pattern + r"|\bA[- ]level|\bAS\b|\bYear 13\b")


def find(uk_year, slug):
    import uk_gap_units
    for u in UU.units() + UU.units13() + uk_gap_units.units():
        if u["slug"] == slug and u["year"] == uk_year:
            return u
    raise KeyError(slug)


def build(slug):
    for (year, sort, s, uky, course, un, topic) in UNITS:
        if s != slug:
            continue
        u = find(uky, s)
        got = {}
        uk_alevel.write_unit = lambda c, sub, g, d: got.update(d)
        uk_alevel.unit(uky, s, sort, u["strand"], u["title"], u["short"], u["std"], u["meta"], u["kb"], u["ks"], u["think"], u["ex"], u["mist"],
                       u["faq"], u["spec"], 98000 + 100 * year + sort)
        names = au_port._names()
        rep = [("Year 13", "Year %d" % year), ("Year 12", "Year %d" % year), ("suvat equations", "constant acceleration formulas"), ("suvat", "constant acceleration")]
        A = lambda t: au_port.auify(t, names, rep)
        d = got
        for st in d["sets"]:
            st["title"] = A(st["title"])
            for it in st["items"]:
                it["q"], it["e"] = A(it["q"]), A(it["e"])
                it["c"] = [A(c) for c in it["c"]]
                assert len(set(it["c"])) == 4, (s, it["q"][:120])
        meta = re.sub(r"^Free Year 1[23] A level maths worksheets", "Free Year %d %s worksheets" % (year, COURSE[course]), d["meta_desc"])
        d.update(meta_desc=A(meta), key_big=A(d["key_big"]), key_sub=A(d["key_sub"]), body_html=A(d["body_html"]),
                 faq=[{"q": A(f["q"]), "a": A(f["a"])} for f in d["faq"]], title=A(d["title"]), short_title=A(d["short_title"]))
        small = {"and", "of", "in", "the", "a", "to", "or"}
        ts = " ".join(w if (i and w in small) else w[0].upper() + w[1:] for i, w in enumerate(d["short_title"].split()))
        d.update(seo_title="Year %d %s: %s Worksheets (Australian Curriculum)" % (year, COURSE[course], ts),
                 domain=COURSE[course], standard_code="%s Unit %d: %s" % (COURSE[course], un, topic), standard_url=URL[course],
                 standard_text=A(u["std"]).rstrip(".") + " (summary; Australian Curriculum: Senior Secondary %s, Unit %d: %s)." % (COURSE[course], un, topic),
                 sort=sort, updated=UPDATED)
        for st in d["sets"]:
            for it in st["items"]:
                t = re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"], flags=re.S)
                m = LEAKS.search(t)
                assert not m, (s, m.group(0), t[:200])
        for t in [d["meta_desc"], d["key_big"], d["key_sub"], d["body_html"], d["title"], d["standard_text"]] + [x for f in d["faq"] for x in (f["q"], f["a"])]:
            m = LEAKS.search(re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", t, flags=re.S))
            assert not m, (s, m.group(0), t[:200])
        ws_common.write_unit("au", "maths", "year-%d" % year, d)
        print("wrote au year-%d %s" % (year, s))
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for x in UNITS:
        if len(sys.argv) < 2 or str(x[0]) in sys.argv[1:] or x[2] in sys.argv[1:]:
            build(x[2])
