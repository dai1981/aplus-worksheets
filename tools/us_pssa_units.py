# -*- coding: utf-8 -*-
"""Units of the Pennsylvania state assessment practice (tools/us_pssa.py):
subject `pssa`: PSSA English Language Arts and Mathematics (Grades 3–8) and Science (Grades 4 and 8);
subject `keystone-exams`: Keystone Algebra I, Biology and Literature.
Units are the CAASPP / STAAR / Regents units with the PSSA reporting categories and the Keystone modules."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.pa.gov/agencies/education/programs-and-services/instruction/elementary-and-secondary-education/assessment-and-accountability"
PAS = "the Pennsylvania Core Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Pennsylvania System of School Assessment (PSSA), Grade %d English Language Arts, based on %s" % (_g, PAS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Pennsylvania System of School Assessment (PSSA), Grade %d Mathematics, based on %s" % (_g, PAS))
SECT.update({
    "grade-4-science": ("Grade 4 Science", URL, "Pennsylvania System of School Assessment (PSSA), Grade 4 Science, based on the Pennsylvania Science, Technology & Engineering, and Environmental Literacy & Sustainability Standards"),
    "grade-8-science": ("Grade 8 Science", URL, "Pennsylvania System of School Assessment (PSSA), Grade 8 Science, based on the Pennsylvania Science, Technology & Engineering, and Environmental Literacy & Sustainability Standards"),
    "algebra-i": ("Algebra I", URL, "Pennsylvania Keystone Exam: Algebra I, based on the Keystone Assessment Anchors and Eligible Content"),
    "biology": ("Biology", URL, "Pennsylvania Keystone Exam: Biology, based on the Keystone Assessment Anchors and Eligible Content"),
    "literature": ("Literature", URL, "Pennsylvania Keystone Exam: Literature, based on the Keystone Assessment Anchors and Eligible Content"),
})
ORDER = list(SECT)
KEY = ("algebra-i", "biology", "literature")


def label(sect):
    return ("Keystone " if sect in KEY else "PSSA ") + SECT[sect][0]


def subject(sect):
    return "keystone-exams" if sect in KEY else "pssa"


# ---------------- math ----------------
MD = {C.NBT: "Numbers and Operations in Base Ten", C.NF: "Numbers and Operations—Fractions", C.OA: "Operations and Algebraic Thinking",
      C.GEO: "Geometry", C.MD: "Measurement, Data, and Probability"}
MD8 = {C.NS: "Numbers and Operations", C.RP: "Algebraic Concepts", C.EE: "Algebraic Concepts", C.FN: "Algebraic Concepts",
       C.GEO: "Geometry", C.SP: "Data Analysis and Probability"}


def _math(g):
    m = MD if g <= 5 else MD8
    return [_d(u, m[u["dom"]]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

# ---------------- ELA ----------------
RD = {C.RL: "Reading Literature", C.RI: "Reading Informational Text", C.RV: "Reading: Vocabulary Acquisition and Use",
      C.WR: "Writing: Conventions of Standard English", "Reading Literary and Informational Texts": "Reading Literature and Informational Text"}


def _ela(g):
    return [_d(u, RD[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

# ---------------- science ----------------


def grade_4_science():
    return C.grade_5_science()


def grade_8_science():
    return C.grade_8_science()


# ---------------- Keystone ----------------
M1, M2 = "Module 1: Operations and Linear Equations & Inequalities", "Module 2: Linear Functions and Data Organizations"
A1 = {"exponents-and-radicals": M1, "linear-equations-and-inequalities": M1, "systems-of-equations-and-inequalities": M1,
      "polynomials-and-factoring": M1, "functions-domain-and-range": M2, "linear-functions-and-graphs": M2, "statistics-and-data": M2}


def algebra_i():
    return [_d(u, A1[u["slug"]]) for u in N.algebra_i() if u["slug"] in A1]


BA, BB = "Module A: Cells and Cell Processes", "Module B: Continuity and Unity of Life"
BI = {"biomolecules-cells-and-viruses": BA, "cell-transport-enzymes-and-homeostasis": BA, "photosynthesis-respiration-and-plants": BA,
      "cell-cycle-and-cell-division": BB, "dna-and-genetics": BB, "evolution": BB, "ecological-relationships-and-populations": BB,
      "ecosystems-energy-and-cycles": BB}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


FI, NF = "Module 1: Fiction", "Module 2: Nonfiction"


def literature():
    e1 = {u["slug"]: u for u in F._reading("english-i")}
    e2 = {u["slug"]: u for u in F._reading("english-ii")}
    rg = {u["slug"]: u for u in N.english_language_arts()}
    a = e1["vocabulary-and-literary-texts"]
    b = e1["informational-and-argumentative-texts"]
    return [
        _d(a, FI, slug="fiction", title="Fiction: Plot, Character and Theme", kb="Theme is the message the story shows.",
           ks="Analyze plot, character, point of view and theme in stories, plays and poems, and read words in context.",
           std="analyze the elements of fiction, including character, plot, setting, point of view, theme and literary devices",
           src=a["src"] + e2["vocabulary-and-literary-texts"]["src"]),
        _d(rg["literary-texts"], FI, slug="literary-analysis"),
        _d(rg["vocabulary-in-context"], FI),
        _d(b, NF, slug="nonfiction", title="Nonfiction: Central Idea and Structure", kb="Evidence supports the author's claim.",
           ks="Find the central idea and claims, judge evidence and reasoning, and explain text structure and the author's purpose.",
           std="analyze the elements of nonfiction, including central idea, text structure, purpose, claims, evidence and rhetoric",
           src=b["src"] + e2["informational-and-argumentative-texts"]["src"]),
        _d(rg["rhetoric-and-writing-strategies"], NF),
    ]


def units(sect):
    return globals()[sect.replace("-", "_")]()
