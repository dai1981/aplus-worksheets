# -*- coding: utf-8 -*-
"""Units of the California CAASPP practice (tools/us_caaspp.py), subject `caaspp`:
Smarter Balanced Mathematics and ELA (Grades 3–8 and 11) and the California Science Test, CAST (Grades 5, 8 and high school).
Units are the FAST/STAAR and Regents units with Common Core domains, Smarter Balanced targets and California NGSS domains."""
import re
import fl_fast_units as F
import ny_regents_units as N

URL = "https://www.caaspp.org/"
SB = "the California Common Core State Standards"
SECT = {}
for _g in list(range(3, 9)) + [11]:
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "California CAASPP Smarter Balanced Mathematics, Grade %d, based on %s" % (_g, SB))
for _g in list(range(3, 9)) + [11]:
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "California CAASPP Smarter Balanced English Language Arts/Literacy, Grade %d, based on %s" % (_g, SB))
for _k, _n in (("grade-5-science", "Grade 5 Science"), ("grade-8-science", "Grade 8 Science"), ("high-school-science", "High School Science")):
    SECT[_k] = (_n, URL, "California Science Test (CAST), %s, based on the California Next Generation Science Standards" % _n)
ORDER = list(SECT)


def label(sect):
    if sect.endswith("science"):
        return "CAST " + SECT[sect][0]
    return "CAASPP " + SECT[sect][0]


def subject(sect):
    return "caaspp"


def _d(u, dom, **kw):
    u = dict(u)
    u["dom"] = dom
    u["std"] = re.sub(r"\s*\((?:AI-|AII-|G-|\d)[^()]*\)\s*$", "", u["std"])
    u.update(kw)
    return u


# ---------------- math: Common Core domains ----------------
OA, NBT, NF, MD, GEO = ("Operations and Algebraic Thinking", "Number and Operations in Base Ten", "Number and Operations—Fractions",
                       "Measurement and Data", "Geometry")
RP, NS, EE, FN, SP = ("Ratios and Proportional Relationships", "The Number System", "Expressions and Equations", "Functions",
                      "Statistics and Probability")
MDOM = {
    3: {"place-value-and-comparing-numbers": NBT, "fractions": NF, "addition-and-subtraction": NBT, "multiplication-and-division": OA,
        "word-problems-and-input-output-tables": OA, "figures-area-and-perimeter": MD, "time-liquid-volume-and-weight": MD, "data-analysis": MD},
    4: {"whole-numbers-place-value-and-rounding": NBT, "decimals": NF, "fractions": NF, "addition-subtraction-and-multi-step-problems": OA,
        "multiplication": NBT, "division-word-problems-and-patterns": OA, "lines-angles-and-symmetry": GEO, "measurement-area-and-perimeter": MD,
        "data-analysis": MD},
    5: {"decimals-and-number-properties": NBT, "whole-number-operations": NBT, "decimal-operations": NBT, "fraction-operations": NF,
        "expressions-equations-and-patterns": OA, "geometry-and-volume": MD, "coordinate-plane-and-measurement": GEO, "data-analysis": MD},
    6: {"integers-and-rational-numbers": NS, "operations-with-integers": NS, "fractions-and-decimals": NS, "ratios-rates-and-percents": RP,
        "expressions-and-relationships": EE, "equations-and-inequalities": EE, "geometry-and-measurement": GEO, "data-analysis": SP},
    7: {"rational-numbers": NS, "proportional-relationships": RP, "percents": RP, "similarity-scale-and-conversions": GEO,
        "circles-area-and-volume": GEO, "equations-and-inequalities": EE, "probability": SP, "data-and-sampling": SP},
    8: {"real-numbers-and-scientific-notation": NS, "proportional-and-linear-relationships": FN, "equations-and-systems": EE,
        "transformations-and-angles": GEO, "pythagorean-theorem-and-distance": GEO, "volume-and-surface-area": GEO, "data-and-statistics": SP},
}


def _math(g):
    return [_d(u, MDOM[g][u["slug"]]) for u in F._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

HS = {"Number and Quantity": "Number and Quantity", "Algebra": "Algebra", "Functions": "Functions",
      "Statistics and Probability": "Statistics and Probability"}


def grade_11_math():
    out = [_d(u, HS[u["dom"]]) for u in N.algebra_ii()]
    keep = ("similarity-and-dilations", "right-triangles-and-trigonometry", "coordinate-geometry", "volume-and-modeling")
    out += [_d(u, "Geometry") for u in N.geometry() if u["slug"] in keep]
    return out


# ---------------- ELA: Smarter Balanced claims ----------------
RL, RI, RV, WR = "Reading Literary Texts", "Reading Informational Texts", "Reading: Vocabulary", "Writing: Revise and Edit"
RD = {"Vocabulary": RV, "Reading Prose and Poetry": RL, "Reading Informational Text": RI, "Reading Across Genres": "Reading Literary and Informational Texts",
      "Communication: Conventions": WR}


def _ela(g):
    return [_d(u, RD[u["dom"]]) for u in F._reading("grade-%d-reading" % g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

E11 = {"literary-texts": RL, "informational-texts": RI, "rhetoric-and-writing-strategies": "Writing: Argument and Research",
       "vocabulary-in-context": RV, "language-conventions": WR}


def grade_11_ela():
    return [_d(u, E11[u["slug"]]) for u in N.english_language_arts()]


# ---------------- CAST ----------------
PS, LS, ESS = "Physical Sciences", "Life Sciences", "Earth and Space Sciences"
SDOM = {"Matter and Energy": PS, "Force, Motion, and Energy": PS, "Earth and Space": ESS, "Organisms and Environments": LS}


def grade_5_science():
    return [_d(u, SDOM[u["dom"]]) for u in F.T.units("grade-5-science")]


def grade_8_science():
    return [_d(u, SDOM[u["dom"]]) for u in F.T.units("grade-8-science")]


def high_school_science():
    pick = [(N.life_science_biology, LS, ("biomolecules-and-cell-structure", "dna-genes-and-protein-synthesis", "heredity-and-genetics",
                                          "photosynthesis-and-cellular-respiration", "ecosystems-energy-and-cycles", "evolution-and-natural-selection")),
            (N.chemistry, PS, ("atomic-structure", "chemical-bonding", "moles-formulas-and-stoichiometry", "kinetics-and-equilibrium")),
            (N.physics, PS, ("forces-and-newtons-laws", "work-energy-and-power", "electricity-and-circuits", "waves-sound-and-light")),
            (N.earth_and_space_sciences, ESS, ("the-sun-stars-and-the-universe", "plate-tectonics-and-earths-interior", "weather-and-climate",
                                                "resources-hazards-and-climate-change"))]
    out = []
    for fn, dom, keep in pick:
        us = {u["slug"]: u for u in fn()}
        for k in keep:
            if k in us:
                out.append(_d(us[k], dom))
    return out


def units(sect):
    return globals()[sect.replace("-", "_")]()
