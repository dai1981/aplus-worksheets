# -*- coding: utf-8 -*-
"""Units of the Ohio's State Tests practice (tools/us_oh.py), subject `ohio-state-tests`:
ELA and Mathematics (Grades 3–8), Science (Grades 5 and 8), and the end-of-course tests
Algebra I, Geometry, English Language Arts II, Biology, American History and American Government.
Units are the CAASPP / FAST / Regents units with Ohio's Learning Standards reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://education.ohio.gov/Topics/Testing/Ohios-State-Tests-in-English-Language-Arts-Mathemat"
OLS = "Ohio’s Learning Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Ohio’s State Test, Grade %d English Language Arts, based on %s for English Language Arts" % (_g, OLS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Ohio’s State Test, Grade %d Mathematics, based on %s for Mathematics" % (_g, OLS))
SECT.update({
    "grade-5-science": ("Grade 5 Science", URL, "Ohio’s State Test, Grade 5 Science, based on %s for Science" % OLS),
    "grade-8-science": ("Grade 8 Science", URL, "Ohio’s State Test, Grade 8 Science, based on %s for Science" % OLS),
    "algebra-i": ("Algebra I", URL, "Ohio’s State Test end-of-course: Algebra I, based on %s for Mathematics" % OLS),
    "geometry": ("Geometry", URL, "Ohio’s State Test end-of-course: Geometry, based on %s for Mathematics" % OLS),
    "ela-ii": ("ELA II", URL, "Ohio’s State Test end-of-course: English Language Arts II, based on %s for English Language Arts" % OLS),
    "biology": ("Biology", URL, "Ohio’s State Test end-of-course: Biology, based on %s for Science" % OLS),
    "american-history": ("American History", URL, "Ohio’s State Test end-of-course: American History, based on %s for Social Studies" % OLS),
    "american-government": ("American Government", URL, "Ohio’s State Test end-of-course: American Government, based on %s for Social Studies" % OLS),
})
ORDER = list(SECT)


def label(sect):
    return "Ohio State Test " + SECT[sect][0]


def subject(sect):
    return "ohio-state-tests"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

RL, RI, WR = "Reading Literary Text", "Reading Informational Text", "Writing"


def _rd(u):
    d = u["dom"]
    if d.startswith("Writing") or d.startswith("Language"):
        return WR
    if "Informational" in d and "Literary" not in d:
        return RI
    if "Literary" in d and "Informational" not in d:
        return RL
    return "Reading Literary and Informational Text"


def _ela(g):
    return [_d(u, _rd(u)) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


NQ, AL, FN, SP = "Number and Quantity", "Algebra", "Functions", "Statistics and Probability"
A1 = {"exponents-and-radicals": NQ, "linear-equations-and-inequalities": AL, "functions-domain-and-range": FN,
      "linear-functions-and-graphs": FN, "systems-of-equations-and-inequalities": AL, "polynomials-and-factoring": AL,
      "quadratic-equations": AL, "quadratic-functions": FN, "exponential-functions-and-sequences": FN, "statistics-and-data": SP}


def algebra_i():
    return [_d(u, A1[u["slug"]]) for u in N.algebra_i() if u["slug"] in A1]


GC, GS, GT, GG = "Congruence", "Similarity, Right Triangles and Trigonometry", "Circles and Expressing Properties with Equations", "Geometric Measurement and Modeling"
GE = {"geometric-definitions-and-proof": GC, "rigid-motions-and-transformations": GC, "parallel-lines-and-triangles": GC,
      "congruent-triangles-and-quadrilaterals": GC, "similarity-and-dilations": GS, "right-triangles-and-trigonometry": GS,
      "coordinate-geometry": GT, "circles": GT, "volume-and-modeling": GG}


def geometry():
    return [_d(u, GE[u["slug"]]) for u in N.geometry() if u["slug"] in GE]


def ela_ii():
    out = [_d(u, WR if u["slug"].startswith("revising") else (RL if "literary" in u["slug"] else RI)) for u in F._reading("english-ii")]
    for u in N.english_language_arts():
        if u["slug"] in ("literary-texts", "informational-texts", "rhetoric-and-writing-strategies"):
            out.append(_d(u, {"literary-texts": RL, "informational-texts": RI}.get(u["slug"], WR)))
    return out


BI = {"biomolecules-cells-and-viruses": "Cells", "cell-transport-enzymes-and-homeostasis": "Cells",
      "photosynthesis-respiration-and-plants": "Cells", "cell-cycle-and-cell-division": "Heredity",
      "dna-and-genetics": "Heredity", "evolution": "Evolution", "ecological-relationships-and-populations": "Interdependence",
      "ecosystems-energy-and-cycles": "Interdependence"}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


AH = {"civil-war-and-reconstruction": "Industrialization and Progressivism (1877–1920)",
      "industrialization-and-the-progressive-era": "Industrialization and Progressivism (1877–1920)",
      "imperialism-and-world-war-i": "Foreign Affairs from Imperialism to Post-World War I (1898–1930)",
      "depression-new-deal-and-world-war-ii": "Prosperity, Depression and the New Deal; From Isolation to World War (1919–1945)",
      "cold-war-and-civil-rights": "The Cold War and Social Transformations (1945–1994)",
      "modern-america": "United States and the Post-Cold War World (1991–Present)"}


def american_history():
    return [_d(u, AH[u["slug"]]) for u in F.units("us-history")]


AG = {"Origins and Purposes of Law and Government": "Basic Principles of the U.S. Constitution",
      "Roles, Rights and Responsibilities of Citizens": "Civic Participation and Skills",
      "Organization and Function of Government": "Structures and Functions of the Federal Government",
      "Government Policies and Political Processes": "Role of the People"}


def american_government():
    return [_d(u, AG[u["dom"]]) for u in F.units("civics")]


def units(sect):
    return globals()[sect.replace("-", "_")]()
