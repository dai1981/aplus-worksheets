# -*- coding: utf-8 -*-
"""Units of the North Carolina EOG / EOC practice (tools/us_nc.py), subject `nc-eog-eoc`:
End-of-Grade Reading and Mathematics (Grades 3–8), Science (Grades 5 and 8), and the End-of-Course
NC Math 1, NC Math 3, English II and Biology. Units are the CAASPP / FAST / Regents units with the
North Carolina Standard Course of Study domains."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.dpi.nc.gov/districts-schools/testing-and-school-accountability/state-tests"
SCOS = "the North Carolina Standard Course of Study"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-reading" % _g] = ("Grade %d Reading" % _g, URL, "North Carolina End-of-Grade (EOG) Test, Grade %d Reading, based on %s for English Language Arts" % (_g, SCOS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "North Carolina End-of-Grade (EOG) Test, Grade %d Mathematics, based on %s for Mathematics" % (_g, SCOS))
SECT.update({
    "grade-5-science": ("Grade 5 Science", URL, "North Carolina End-of-Grade (EOG) Test, Grade 5 Science, based on %s for Science" % SCOS),
    "grade-8-science": ("Grade 8 Science", URL, "North Carolina End-of-Grade (EOG) Test, Grade 8 Science, based on %s for Science" % SCOS),
    "nc-math-1": ("NC Math 1", URL, "North Carolina End-of-Course (EOC) Test: NC Math 1, based on %s for Mathematics" % SCOS),
    "nc-math-3": ("NC Math 3", URL, "North Carolina End-of-Course (EOC) Test: NC Math 3, based on %s for Mathematics" % SCOS),
    "english-ii": ("English II", URL, "North Carolina End-of-Course (EOC) Test: English II, based on %s for English Language Arts" % SCOS),
    "biology": ("Biology", URL, "North Carolina End-of-Course (EOC) Test: Biology, based on %s for Science" % SCOS),
})
ORDER = list(SECT)


def label(sect):
    return "NC " + ("EOC " if sect in ("nc-math-1", "nc-math-3", "english-ii", "biology") else "EOG ") + SECT[sect][0].replace("NC Math", "Math")


def subject(sect):
    return "nc-eog-eoc"


# ---------------- math: NC SCOS domains (same names as the Common Core) ----------------
def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

# ---------------- Reading ----------------
RL, RI, LA = "Reading for Literature", "Reading for Informational Text", "Language"
RD = {C.RL: RL, C.RI: RI, C.RV: LA, C.WR: LA}


def _rd(u):
    d = u["dom"]
    if d in RD:
        return RD[d]
    return RL if "Literary" in d else (RI if "Informational" in d else LA)


def _reading(g):
    return [_d(u, _rd(u)) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_reading" % _g] = (lambda g: lambda: _reading(g))(_g)

# ---------------- science ----------------
S5 = {"Physical Sciences": "Forces, Motion, Matter and Energy", "Earth and Space Sciences": "Earth Systems, Structures and Processes",
      "Life Sciences": "Ecosystems, Structures and Functions of Living Organisms"}
S8 = {"Physical Sciences": "Matter, Energy and Forces", "Earth and Space Sciences": "Earth Systems, Structures and Processes",
      "Life Sciences": "Structures, Functions and Evolution of Living Organisms"}


def grade_5_science():
    return [_d(u, S5[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, S8[u["dom"]]) for u in C.grade_8_science()]


# ---------------- EOC ----------------
NQ, AL, FN, SP = "Number and Quantity", "Algebra", "Functions", "Statistics and Probability"
M1 = {"exponents-and-radicals": NQ, "linear-equations-and-inequalities": AL, "functions-domain-and-range": FN,
      "linear-functions-and-graphs": FN, "systems-of-equations-and-inequalities": AL, "polynomials-and-factoring": AL,
      "quadratic-equations": AL, "quadratic-functions": FN, "exponential-functions-and-sequences": FN, "statistics-and-data": SP}


def nc_math_1():
    return [_d(u, M1[u["slug"]]) for u in N.algebra_i() if u["slug"] in M1]


M3 = {"complex-numbers-and-radicals": NQ, "polynomial-functions": FN, "rational-and-radical-equations": AL,
      "functions-and-transformations": FN, "quadratics-and-systems": AL, "exponential-and-logarithmic-functions": FN,
      "sequences-and-series": FN, "trigonometric-functions": FN, "statistics-and-probability": SP}


def nc_math_3():
    return [_d(u, M3[u["slug"]]) for u in N.algebra_ii() if u["slug"] in M3]


def english_ii():
    out = [_d(u, LA if u["slug"].startswith("revising") else (RL if "literary" in u["slug"] else RI)) for u in F._reading("english-ii")]
    for u in N.english_language_arts():
        if u["slug"] in ("literary-texts", "informational-texts", "vocabulary-in-context"):
            out.append(_d(u, {"literary-texts": RL, "informational-texts": RI}.get(u["slug"], LA)))
    return out


BI = {"biomolecules-cells-and-viruses": "Structures and Functions of Living Organisms",
      "cell-transport-enzymes-and-homeostasis": "Structures and Functions of Living Organisms",
      "photosynthesis-respiration-and-plants": "Matter and Energy in Living Systems", "cell-cycle-and-cell-division": "Molecular Biology",
      "dna-and-genetics": "Molecular Biology and Genetics", "evolution": "Evolution and Genetics",
      "ecological-relationships-and-populations": "Ecosystems", "ecosystems-energy-and-cycles": "Ecosystems"}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


def units(sect):
    return globals()[sect.replace("-", "_")]()
