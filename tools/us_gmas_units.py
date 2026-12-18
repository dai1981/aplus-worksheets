# -*- coding: utf-8 -*-
"""Units of the Georgia Milestones practice (tools/us_gmas.py), subject `georgia-milestones`:
End-of-Grade ELA and Mathematics (Grades 3–8), Science (Grades 5 and 8), and the End-of-Course
Algebra: Concepts and Connections, American Literature and Composition, Biology and United States History.
Units are the CAASPP / STAAR / Regents units with the Georgia Milestones domains."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.gadoe.org/Curriculum-Instruction-and-Assessment/Assessment/Pages/Georgia-Milestones-Assessment-System.aspx"
GAS = "the Georgia K-12 Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Georgia Milestones End-of-Grade (EOG) Assessment, Grade %d English Language Arts, based on %s" % (_g, GAS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Georgia Milestones End-of-Grade (EOG) Assessment, Grade %d Mathematics, based on %s" % (_g, GAS))
SECT.update({
    "grade-5-science": ("Grade 5 Science", URL, "Georgia Milestones End-of-Grade (EOG) Assessment, Grade 5 Science, based on the Georgia Standards of Excellence for Science"),
    "grade-8-science": ("Grade 8 Science", URL, "Georgia Milestones End-of-Grade (EOG) Assessment, Grade 8 Science (Physical Science), based on the Georgia Standards of Excellence for Science"),
    "algebra-concepts-and-connections": ("Algebra: Concepts and Connections", URL, "Georgia Milestones End-of-Course (EOC) Assessment: Algebra: Concepts and Connections, based on %s" % GAS),
    "american-literature-and-composition": ("American Literature and Composition", URL, "Georgia Milestones End-of-Course (EOC) Assessment: American Literature and Composition, based on %s" % GAS),
    "biology": ("Biology", URL, "Georgia Milestones End-of-Course (EOC) Assessment: Biology, based on the Georgia Standards of Excellence for Science"),
    "us-history": ("United States History", URL, "Georgia Milestones End-of-Course (EOC) Assessment: United States History, based on the Georgia Standards of Excellence for Social Studies"),
})
ORDER = list(SECT)
EOC = ("algebra-concepts-and-connections", "american-literature-and-composition", "biology", "us-history")


SHORT = {"algebra-concepts-and-connections": "Algebra", "american-literature-and-composition": "American Literature", "us-history": "US History"}


def label(sect):
    return "Georgia Milestones " + SHORT.get(sect, SECT[sect][0])


def subject(sect):
    return "georgia-milestones"


# ---------------- math ----------------
NR, PA, GS, MDR, DS = ("Numerical Reasoning", "Patterning & Algebraic Reasoning", "Geometric & Spatial Reasoning",
                       "Measurement & Data Reasoning", "Data & Statistical Reasoning")
MD = {C.NBT: NR, C.NF: NR, C.NS: NR, C.OA: PA, C.RP: PA, C.EE: PA, C.FN: PA, C.GEO: GS, C.MD: MDR, C.SP: DS}


def _math(g):
    return [_d(u, MD[u["dom"]]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

# ---------------- ELA ----------------
RV, WL = "Reading and Vocabulary", "Writing and Language"
RD = {C.RL: RV, C.RI: RV, C.RV: RV, C.WR: WL, "Reading Literary and Informational Texts": RV}


def _ela(g):
    return [_d(u, RD[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

# ---------------- science ----------------
S5 = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, S5[u["dom"]]) for u in C.grade_5_science()]


MAT, FM, EW = "Structure and Properties of Matter", "Force and Motion", "Energy, Waves and Electricity"
S8 = {"matter-and-chemical-reactions": MAT, "atomic-structure": MAT, "force-motion-and-energy": FM,
      "waves-and-thermal-energy": EW, "electricity-and-circuits": EW}


def grade_8_science():
    g8 = {u["slug"]: u for u in C.grade_8_science()}
    hs = {u["slug"]: u for u in C.high_school_science()}
    order = ["matter-and-chemical-reactions", "atomic-structure", "force-motion-and-energy", "waves-and-thermal-energy", "electricity-and-circuits"]
    return [_d(g8.get(s) or hs[s], S8[s]) for s in order]


# ---------------- EOC ----------------
FG = "Functional & Graphical Reasoning"
A1 = {"exponents-and-radicals": NR, "linear-equations-and-inequalities": PA, "functions-domain-and-range": FG,
      "linear-functions-and-graphs": FG, "systems-of-equations-and-inequalities": PA, "polynomials-and-factoring": PA,
      "quadratic-equations": PA, "quadratic-functions": FG, "exponential-functions-and-sequences": FG, "statistics-and-data": DS}


def algebra_concepts_and_connections():
    return [_d(u, A1[u["slug"]]) for u in N.algebra_i() if u["slug"] in A1]


def american_literature_and_composition():
    out = [_d(u, WL if u["dom"].startswith(("Writing", "Language")) else RV) for u in N.english_language_arts()]
    e2 = {u["slug"]: u for u in F._reading("english-ii")}
    out.append(_d(e2["revising-and-editing"], WL, title="Revising and Editing"))
    return out


CE, OR_, GE, EC, EV = "Cells", "Organisms", "Genetics", "Ecology", "Evolution"
BI = {"biomolecules-cells-and-viruses": CE, "cell-transport-enzymes-and-homeostasis": CE, "photosynthesis-respiration-and-plants": OR_,
      "cell-cycle-and-cell-division": CE, "dna-and-genetics": GE, "evolution": EV, "ecological-relationships-and-populations": EC,
      "ecosystems-energy-and-cycles": EC}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


H1, H2, H3, H4 = ("Colonization through the Constitution", "New Republic through Reconstruction",
                  "Industrialization, Reform and Imperialism", "Establishment as a World Power through the Modern Era")
UH = {"colonial-foundations-and-the-revolution": H1, "constitutional-foundations": H1, "expansion-sectionalism-and-civil-war": H2,
      "industrialization-and-the-progressive-era": H3, "imperialism-and-world-war-i": H3, "depression-new-deal-and-world-war-ii": H4,
      "cold-war-and-civil-rights": H4, "modern-america": H4}


def us_history():
    return [_d(u, UH[u["slug"]]) for u in N.us_history_and_government() if u["slug"] in UH]


def units(sect):
    return globals()[sect.replace("-", "_")]()
