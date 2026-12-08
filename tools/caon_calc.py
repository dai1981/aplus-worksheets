# -*- coding: utf-8 -*-
"""
Ontario, Canada / Math / Grade 12 / MCV4U Calculus and Vectors: the calculus strands
(A Rate of Change, B Derivatives and Their Applications). The vector units are already in caon_hsm.
The units are built like B.C. Calculus 12 (cabc_calc): UK A level and India Class 11-12 calculus units,
with a new seed and Ontario names, $, Canadian spelling and North American terms.
  python3 caon_calc.py [slug|n ...]      seed: 236000 + 100 * sort (+1000 per retry)
"""
import re
import sys
import ws_common
import xport
import cabc_calc as BCC
import caon_hsm as ON

GRADE = "grade-12"
URL = "https://www.edu.gov.on.ca/eng/curriculum/secondary/math1112currb.pdf"
UPDATED = "2026-12-08"
SEED = 236000
DOM = "MCV4U: Calculus and Vectors"

# (sort, slug, source, strand, title, short, topics, std)
UNITS = [
    (16, "rates-of-change-and-limits", ("in", "gen_in_maths_c11_limits_and_derivatives"), "Rate of Change",
     "Rates of Change and Limits", "Rates of change and limits",
     "average and instantaneous rates of change, limits by substitution and factoring, and the definition of the derivative",
     "Demonstrate an understanding of rate of change by making connections between average rate of change over an interval and instantaneous rate of change at a point, using the slopes of secants and tangents and the concept of the limit."),
    (17, "the-derivative-and-the-power-rule", ("uk", 12, "differentiation"), "Derivatives and Their Applications",
     "The Derivative and the Power Rule", "The power rule",
     "the power rule, slopes of tangents and normals, increasing and decreasing functions and critical points",
     "Verify the power rule for functions of the form f(x) = xⁿ, and use the derivative to find the equation of a tangent and the key features of a polynomial function."),
    (18, "product-quotient-and-chain-rules", ("uk", 13, "product-and-quotient-rules"), "Derivatives and Their Applications",
     "The Product, Quotient and Chain Rules", "Product, quotient and chain rules",
     "the product rule, the quotient rule and derivatives of composite functions",
     "Verify the sum, difference, product, quotient and chain rules, and use them to determine derivatives of polynomial and rational functions."),
    (19, "derivatives-of-exponential-and-trigonometric-functions", ("uk", 13, "differentiation-techniques"), "Rate of Change",
     "Derivatives of Exponential and Trigonometric Functions", "Exponential and trigonometric derivatives",
     "derivatives of eˣ, aˣ, ln x, sin x and cos x and the chain rule with these functions",
     "Determine the derivatives of exponential functions and of the sine and cosine functions, and use the chain rule with them."),
    (20, "curve-sketching-and-optimization", ("in", "gen_in_maths_c12_application_of_derivatives"), "Derivatives and Their Applications",
     "Curve Sketching and Optimization", "Curve sketching and optimization",
     "increasing and decreasing intervals, local maximums and minimums, tangent lines, related rates and optimization problems",
     "Use the first and second derivatives to sketch curves, and solve optimization and related-rates problems arising from real-world applications."),
]

LEAKS = ON.CFG.leaks.pattern + r"|₹|\bRs\b|\blakh|\bcrore|NCERT|CBSE|\bClass 1[12]\b|\bA[- ]level|\bYear 1[23]\b|\bAS\b|Edexcel|\bAQA\b|\bOCR\b|India|\brupees?\b|British Columbia|B\.C\."
CFG = xport.Country("ca-on", ON.GIRLS, ON.BOYS, ON.PLACES, ON.cad, ON.CFG.comma, ON.CFG.words + BCC.WORDS, LEAKS, ON.CFG.fix)


def build(sort_or_slug, off=0):
    for (sort, s, src, strand, title, short, topics, std) in UNITS:
        if sort_or_slug not in (s, str(sort)):
            continue
        seed = SEED + 100 * sort + off
        d = BCC.grab_uk(src[1], src[2], sort, seed) if src[0] == "uk" else BCC.grab_in(src[1], seed)
        pre = BCC.ln if src[0] == "in" else (lambda t: t)
        rep = [("Year 13", "MCV4U"), ("Year 12", "MCV4U"), ("Class 12", "MCV4U"), ("Class 11", "MCV4U")]
        A = lambda t: CFG.text(pre(t), rep) if isinstance(t, str) else t
        for st in d["sets"]:
            st["title"] = A(st["title"])
            for it in st["items"]:
                it["q"], it["e"] = A(it["q"]), A(it["e"])
                it["c"] = [A(c) for c in it["c"]]
        seo = "Grade 12 Calculus (MCV4U): %s Worksheets (Ontario)" % title
        if len(seo) > 95:
            seo = "Grade 12 Calculus (MCV4U): %s Worksheets (Ontario)" % short
        d.update(slug=s, title=title, short_title=short, seo_title=seo, key_big=A(d["key_big"]), key_sub=A(d["key_sub"]),
                 body_html=A(d["body_html"]), faq=[{"q": A(f["q"]), "a": A(f["a"])} for f in d["faq"] if not re.search(r"NCERT|CBSE|India", f["q"] + f["a"])],
                 meta_desc="Free Ontario Grade 12 MCV4U worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (short[:1].lower() + short[1:], topics),
                 domain=DOM, standard_code="MCV4U: %s" % strand, standard_url=URL,
                 standard_text=std + " (summary of The Ontario Curriculum, Grades 11 and 12: Mathematics, MCV4U Calculus and Vectors)",
                 sort=sort, updated=UPDATED, pdf_url="")
        xport.check(CFG, s, d["sets"], [d["key_big"], d["key_sub"], d["body_html"], d["title"], d["meta_desc"]] + [x for f in d["faq"] for x in (f["q"], f["a"])])
        ws_common.write_unit("ca-on", "math", GRADE, d)
        print("wrote ca-on grade-12 %s" % s)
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
