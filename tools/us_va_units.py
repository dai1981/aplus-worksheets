# -*- coding: utf-8 -*-
"""Units of the Virginia SOL practice (tools/us_va.py), subject `virginia-sol`:
Standards of Learning tests in Reading and Mathematics (Grades 3–8), Science (Grades 5 and 8), and the
end-of-course tests Algebra I, Geometry, Algebra II, Reading, Earth Science, Biology, Chemistry,
Virginia and United States History, and World History and Geography II.
Units are the CAASPP / FAST / STAAR / Regents units with the Virginia SOL reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.doe.virginia.gov/teaching-learning-assessment/student-assessment/virginia-sol-assessment-program"
SOL = "the Virginia Standards of Learning"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-reading" % _g] = ("Grade %d Reading" % _g, URL, "Virginia Standards of Learning (SOL) Test, Grade %d Reading, based on %s for English" % (_g, SOL))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Virginia Standards of Learning (SOL) Test, Grade %d Mathematics, based on %s for Mathematics" % (_g, SOL))
_EOC = [("grade-5-science", "Grade 5 Science", "Grade 5 Science", "Science"),
        ("grade-8-science", "Grade 8 Science", "Grade 8 Science", "Science"),
        ("algebra-i", "Algebra I", "end-of-course Algebra I", "Mathematics"),
        ("geometry", "Geometry", "end-of-course Geometry", "Mathematics"),
        ("algebra-ii", "Algebra II", "end-of-course Algebra II", "Mathematics"),
        ("eoc-reading", "EOC Reading", "end-of-course Reading", "English"),
        ("earth-science", "Earth Science", "end-of-course Earth Science", "Science"),
        ("biology", "Biology", "end-of-course Biology", "Science"),
        ("chemistry", "Chemistry", "end-of-course Chemistry", "Science"),
        ("virginia-and-us-history", "Virginia and US History", "end-of-course Virginia and United States History", "History and Social Science"),
        ("world-history-ii", "World History II", "end-of-course World History and Geography: 1500 A.D. (C.E.) to the Present", "History and Social Science")]
for _s, _n, _t, _a in _EOC:
    SECT[_s] = (_n, URL, "Virginia Standards of Learning (SOL) Test, %s, based on %s for %s" % (_t, SOL, _a))
ORDER = list(SECT)


def label(sect):
    return "Virginia SOL " + SECT[sect][0]


def subject(sect):
    return "virginia-sol"


# ---------------- math ----------------
NS, CE, MG, PS, PF = ("Number and Number Sense", "Computation and Estimation", "Measurement and Geometry",
                      "Probability and Statistics", "Patterns, Functions and Algebra")
MD = {C.NBT: NS, C.NF: NS, C.NS: NS, C.OA: CE, C.RP: PF, C.EE: PF, C.FN: PF, C.GEO: MG, C.MD: MG, C.SP: PS}


def _math(g):
    return [_d(u, MD[u["dom"]]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

# ---------------- Reading ----------------
WA, FT, NF = "Word Analysis and Vocabulary", "Comprehension of Fictional Texts", "Comprehension of Nonfiction Texts"


def _rd(u):
    d = u["dom"]
    if "Informational" in d and "Literary" not in d:
        return NF
    if "Literary" in d:
        return FT
    return WA


def _reading(g):
    return [_d(u, _rd(u)) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_reading" % _g] = (lambda g: lambda: _reading(g))(_g)

# ---------------- science ----------------
S5 = {"Physical Sciences": "Force, Motion, Energy and Matter", "Earth and Space Sciences": "Earth and Space Systems",
      "Life Sciences": "Living Systems and Processes"}


def grade_5_science():
    return [_d(u, S5[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, S5[u["dom"]]) for u in C.grade_8_science()]


# ---------------- EOC ----------------
EI, FN, ST, PR = "Expressions and Operations", "Functions", "Statistics", "Equations and Inequalities"
A1 = {"exponents-and-radicals": EI, "linear-equations-and-inequalities": PR, "functions-domain-and-range": FN,
      "linear-functions-and-graphs": FN, "systems-of-equations-and-inequalities": PR, "polynomials-and-factoring": EI,
      "quadratic-equations": PR, "quadratic-functions": FN, "exponential-functions-and-sequences": FN, "statistics-and-data": ST}


def algebra_i():
    return [_d(u, A1[u["slug"]]) for u in N.algebra_i() if u["slug"] in A1]


A2 = {"complex-numbers-and-radicals": EI, "polynomial-functions": FN, "rational-and-radical-equations": PR,
      "functions-and-transformations": FN, "quadratics-and-systems": PR, "exponential-and-logarithmic-functions": FN,
      "sequences-and-series": FN, "trigonometric-functions": FN, "statistics-and-probability": ST}


def algebra_ii():
    return [_d(u, A2[u["slug"]]) for u in N.algebra_ii() if u["slug"] in A2]


RS, TR, PO, TH = "Reasoning, Lines and Transformations", "Triangles", "Polygons and Circles", "Three-Dimensional Figures"
GE = {"geometric-definitions-and-proof": RS, "rigid-motions-and-transformations": RS, "parallel-lines-and-triangles": RS,
      "congruent-triangles-and-quadrilaterals": TR, "similarity-and-dilations": TR, "right-triangles-and-trigonometry": TR,
      "coordinate-geometry": PO, "circles": PO, "volume-and-modeling": TH}


def geometry():
    return [_d(u, GE[u["slug"]]) for u in N.geometry() if u["slug"] in GE]


def eoc_reading():
    out = [_d(u, WA if u["slug"].startswith("revising") else (FT if "literary" in u["slug"] else NF)) for u in F._reading("english-ii")]
    for u in N.english_language_arts():
        if u["slug"] in ("literary-texts", "informational-texts", "vocabulary-in-context"):
            out.append(_d(u, {"literary-texts": FT, "informational-texts": NF}.get(u["slug"], WA)))
    return out


ES = {"the-sun-stars-and-the-universe": "Astronomy", "orbits-and-the-solar-system": "Astronomy",
      "earths-history-and-dating": "Earth Materials and Processes", "plate-tectonics-and-earths-interior": "Earth Materials and Processes",
      "water-rocks-and-surface-processes": "Earth Materials and Processes", "weather-and-climate": "Oceanography and Meteorology",
      "resources-hazards-and-climate-change": "Scientific Investigation and Earth Resources"}


def earth_science():
    return [_d(u, ES[u["slug"]]) for u in N.earth_and_space_sciences()]


BI = {"biomolecules-cells-and-viruses": "Cells", "cell-transport-enzymes-and-homeostasis": "Cells",
      "photosynthesis-respiration-and-plants": "Systems and Life Processes", "cell-cycle-and-cell-division": "Cells",
      "dna-and-genetics": "Genetics", "evolution": "Changes in Life Over Time", "ecological-relationships-and-populations": "Ecosystems",
      "ecosystems-energy-and-cycles": "Ecosystems"}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


CH = {"Atomic Concepts": "Atomic Structure and Periodic Relationships", "Periodic Table": "Atomic Structure and Periodic Relationships",
      "Chemical Bonding": "Nomenclature, Chemical Formulas and Reactions", "Math of Chemistry": "Molar Relationships",
      "Physical Behavior of Matter": "Phases of Matter and Kinetic Molecular Theory", "Kinetics and Equilibrium": "Nomenclature, Chemical Formulas and Reactions",
      "Acids, Bases and Salts": "Nomenclature, Chemical Formulas and Reactions", "Nuclear Chemistry": "Atomic Structure and Periodic Relationships"}


def chemistry():
    return [_d(u, CH[u["dom"]]) for u in N.chemistry()]


H1, H2, H3, H4 = ("Colonization through the Constitution", "Expansion, Civil War and Reconstruction",
                  "Industrialization, Progressivism and World War I", "The Twentieth Century and Beyond")
UH = {"colonial-foundations-and-the-revolution": H1, "constitutional-foundations": H1, "expansion-sectionalism-and-civil-war": H2,
      "industrialization-and-the-progressive-era": H3, "imperialism-and-world-war-i": H3, "depression-new-deal-and-world-war-ii": H4,
      "cold-war-and-civil-rights": H4, "modern-america": H4}


def virginia_and_us_history():
    return [_d(u, UH[u["slug"]]) for u in N.us_history_and_government() if u["slug"] in UH]


WH = {"the-world-in-1750": "The World around 1500 to 1800", "enlightenment-revolution-and-nationalism": "Revolutions and Nationalism",
      "industrial-revolution-and-imperialism": "Industrialization and Imperialism", "unresolved-global-conflict": "The World Wars",
      "cold-war-and-decolonization": "The Cold War and Independence Movements", "tensions-globalization-and-human-rights": "The Contemporary World"}


def world_history_ii():
    return [_d(u, WH[u["slug"]]) for u in N.global_history_and_geography_ii()]


def units(sect):
    return globals()[sect.replace("-", "_")]()
