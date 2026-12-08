# -*- coding: utf-8 -*-
"""
British Columbia, Canada / Math / Calculus 12 (BC's Curriculum, Mathematics: Calculus 12). grade calculus-12 (sort 13).
The units are the UK A level calculus units (uk_alevel_units, uk_gap_units) and the India Class 11-12 calculus chapters
(limits, continuity, applications of derivatives and integrals, differential equations), built with a new seed and
written with B.C. names, $, Canadian spelling and North American terms (slope, ln, csc).
  python3 cabc_calc.py [slug|n ...]      seed: 255000 + 100 * sort (+1000 per retry)
"""
import importlib
import re
import sys
import ws_common
import xport
import cabc_hsm as BC

GRADE = "calculus-12"
NAME = "Calculus 12"
URL = "https://curriculum.gov.bc.ca/curriculum/mathematics/12/calculus"
UPDATED = "2026-12-08"
SEED = 255000

# (sort, slug, source, domain, title, short, topics, std)
UNITS = [
    (1, "limits-and-the-derivative", ("in", "gen_in_maths_c11_limits_and_derivatives"), "Limits",
     "Limits and the Derivative", "Limits",
     "limits by substitution and factoring, special limits, the definition of the derivative and the first rules",
     "Evaluate limits graphically, numerically and algebraically, and use limits to define the derivative."),
    (2, "continuity-and-differentiability", ("in", "gen_in_maths_c12_continuity_and_differentiability"), "Limits",
     "Continuity and Differentiability", "Continuity",
     "continuity at a point, the chain rule, implicit differentiation, logarithmic differentiation and second derivatives",
     "Determine where a function is continuous and differentiable, and differentiate composite and implicitly defined functions."),
    (3, "derivatives-tangents-and-critical-points", ("uk", 12, "differentiation"), "Derivatives",
     "Derivatives, Tangents and Critical Points", "Derivatives",
     "the power rule, slopes of tangents and normals, increasing and decreasing functions and critical points",
     "Use the power rule to find derivatives, equations of tangent lines and critical points."),
    (4, "chain-rule-and-implicit-differentiation", ("uk", 13, "differentiation-techniques"), "Derivatives",
     "The Chain Rule and Implicit Differentiation", "Chain rule",
     "the chain rule, derivatives of exponential, logarithmic and trigonometric functions and implicit differentiation",
     "Differentiate exponential, logarithmic and trigonometric functions, and use the chain rule and implicit differentiation."),
    (5, "product-and-quotient-rules", ("uk", 13, "product-and-quotient-rules"), "Derivatives",
     "The Product Rule and the Quotient Rule", "Product and quotient rules",
     "the product rule, the quotient rule and derivatives of tan x, sec x and csc x",
     "Differentiate products and quotients of functions."),
    (6, "applications-of-derivatives", ("in", "gen_in_maths_c12_application_of_derivatives"), "Applications of Derivatives",
     "Applications of Derivatives", "Applications of derivatives",
     "rates of change, related rates, increasing and decreasing functions, tangent lines and maximum and minimum values",
     "Use derivatives to solve problems about rates of change, related rates, curve sketching and optimization."),
    (7, "antiderivatives-and-definite-integrals", ("uk", 12, "integration"), "Integrals",
     "Antiderivatives and Definite Integrals", "Integrals",
     "antiderivatives of powers, the fundamental theorem of calculus and areas under curves",
     "Find antiderivatives and use the fundamental theorem of calculus to evaluate definite integrals and areas."),
    (8, "integration-techniques", ("uk", 13, "integration-techniques"), "Integrals",
     "Integration by Substitution and by Parts", "Integration techniques",
     "integrating exponential, trigonometric and reciprocal functions, substitution and integration by parts",
     "Find antiderivatives of exponential, logarithmic and trigonometric functions and use substitution."),
    (9, "areas-between-curves", ("in", "gen_in_maths_c12_application_of_integrals"), "Integrals",
     "Areas Under and Between Curves", "Areas",
     "areas under curves, areas between a curve and a line and areas between two curves",
     "Use definite integrals to find the area of a region under a curve and between two curves."),
    (10, "differential-equations", ("in", "gen_in_maths_c12_differential_equations"), "Integrals",
     "Differential Equations", "Differential equations",
     "order and degree, verifying solutions, separable equations and growth and decay models",
     "Solve simple differential equations, including separable equations and exponential growth and decay."),
]

WORDS = [("gradient", "slope"), ("Gradient", "Slope"), ("gradients", "slopes"), ("Gradients", "Slopes"),
         ("cosec", "csc"), ("modulus", "absolute value"), ("factorise", "factor"), ("factorising", "factoring"), ("Factorise", "Factor"),
         ("factorised", "factored"), ("Factorising", "Factoring"), ("trapezium", "trapezoid"), ("pupils", "students"), ("Optimisation", "Optimization"), ("optimisation", "optimization"),
         ("first principle", "definition of the derivative"), ("first principles", "the definition of the derivative")]
LEAKS = BC.CFG.leaks.pattern + r"|₹|\bRs\b|\blakh|\bcrore|NCERT|CBSE|\bClass 1[12]\b|\bA[- ]level|\bYear 1[23]\b|\bAS\b|Edexcel|\bAQA\b|\bOCR\b|India|\brupees?\b"
CFG = xport.Country("ca-bc", BC.GIRLS, BC.BOYS, BC.PLACES, BC.CFG.money, BC.CFG.comma, BC.CFG.words + WORDS, LEAKS, BC.CFG.fix)


def grab_uk(year, slug, sort, seed):
    import uk_alevel
    import uk_alevel_units as UU
    import uk_gap_units
    u = next(x for x in UU.units() + UU.units13() + uk_gap_units.units() if x["slug"] == slug and x["year"] == year)
    got = {}
    uk_alevel.write_unit = lambda c, sub, g, d: got.update(d)
    uk_alevel.unit(year, slug, sort, u["strand"], u["title"], u["short"], u["std"], u["meta"], u["kb"], u["ks"], u["think"], u["ex"], u["mist"],
                   u["faq"], u["spec"], seed)
    return got


def grab_in(modname, seed):
    import in_sr
    import in_common
    got = {}
    orig = in_sr.U
    in_common.write_unit = lambda c, sub, g, d: got.update(d)
    in_sr.U = lambda *a: orig(*a[:-1], seed)
    sys.modules.pop(modname, None)
    try:
        importlib.import_module(modname)
    finally:
        in_sr.U = orig
    return got


def ln(s):
    s = re.sub(r"\blog\b(?!<sub>)", "ln", s)
    s = re.sub(r"₹\s?", "$", s)
    s = re.sub(r"\brupees?\b", "dollars", s)
    return s


def build(sort_or_slug, off=0):
    for (sort, s, src, dom, title, short, topics, std) in UNITS:
        if sort_or_slug not in (s, str(sort)):
            continue
        seed = SEED + 100 * sort + off
        d = grab_uk(src[1], src[2], sort, seed) if src[0] == "uk" else grab_in(src[1], seed)
        pre = ln if src[0] == "in" else (lambda t: t)
        rep = [("Year 13", NAME), ("Year 12", NAME), ("Class 12", NAME), ("Class 11", NAME)]
        A = lambda t: CFG.text(pre(t), rep) if isinstance(t, str) else t
        for st in d["sets"]:
            st["title"] = A(st["title"])
            for it in st["items"]:
                it["q"], it["e"] = A(it["q"]), A(it["e"])
                it["c"] = [A(c) for c in it["c"]]
        seo = "%s: %s Worksheets (BC Curriculum)" % (NAME, title)
        if len(seo) > 95:
            seo = "%s: %s Worksheets (BC Curriculum)" % (NAME, short)
        d.update(slug=s, title=title, short_title=short, seo_title=seo, key_big=A(d["key_big"]), key_sub=A(d["key_sub"]),
                 body_html=A(d["body_html"]), faq=[{"q": A(f["q"]), "a": A(f["a"])} for f in d["faq"] if not re.search(r"NCERT|CBSE|India", f["q"] + f["a"])],
                 meta_desc="Free B.C. %s worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (NAME, short[:1].lower() + short[1:], topics),
                 domain=dom, standard_code="%s: %s" % (NAME, dom), standard_url=URL,
                 standard_text=std + " (summary of BC’s Curriculum, Calculus 12)", sort=sort, updated=UPDATED)
        d.pop("pdf_url", None)
        d["pdf_url"] = ""
        xport.check(CFG, s, d["sets"], [d["key_big"], d["key_sub"], d["body_html"], d["title"], d["meta_desc"]] + [x for f in d["faq"] for x in (f["q"], f["a"])])
        ws_common.write_unit("ca-bc", "math", GRADE, d)
        print("wrote ca-bc calculus-12 %s" % s)
        return
    raise KeyError(sort_or_slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or u[1] in sys.argv[1:] or str(u[0]) in sys.argv[1:]:
            for off in range(0, 6000, 1000):
                try:
                    build(u[1], off)
                    break
                except AssertionError as e:
                    print("retry", u[1], off, str(e)[:300])
