# -*- coding: utf-8 -*-
"""Units of the Massachusetts MCAS practice (tools/us_ma.py), subject `mcas`:
ELA and Mathematics Grades 3–8 and 10, Science and Technology/Engineering Grades 5 and 8, high school Biology and Introductory Physics.
Units are the CAASPP / FAST / Regents units with the Massachusetts Curriculum Framework reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.doe.mass.edu/mcas/"
CF = "the Massachusetts Curriculum Frameworks"
SECT = {}
for _g in list(range(3, 9)) + [10]:
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Massachusetts Comprehensive Assessment System (MCAS), Grade %d English Language Arts, based on %s for English Language Arts and Literacy" % (_g, CF))
for _g in list(range(3, 9)) + [10]:
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Massachusetts Comprehensive Assessment System (MCAS), Grade %d Mathematics, based on %s for Mathematics" % (_g, CF))
for _g in (5, 8):
    SECT["grade-%d-science" % _g] = ("Grade %d Science" % _g, URL, "Massachusetts Comprehensive Assessment System (MCAS), Grade %d Science and Technology/Engineering, based on %s for Science and Technology/Engineering" % (_g, CF))
SECT["biology"] = ("Biology", URL, "Massachusetts Comprehensive Assessment System (MCAS), high school Biology, based on %s for Science and Technology/Engineering" % CF)
SECT["introductory-physics"] = ("Introductory Physics", URL, "Massachusetts Comprehensive Assessment System (MCAS), high school Introductory Physics, based on %s for Science and Technology/Engineering" % CF)
ORDER = list(SECT)


def label(sect):
    return "MCAS " + SECT[sect][0]


def subject(sect):
    return "mcas"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

AF, GE, SP, NQ = "Algebra and Functions", "Geometry", "Statistics and Probability", "Number and Quantity"


def grade_10_math():
    out = [_d(u, {"Statistics and Probability": SP, "Number and Quantity": NQ}.get(u["dom"], AF)) for u in N.algebra_i()]
    keep = ("rigid-motions-and-transformations", "congruent-triangles-and-quadrilaterals", "similarity-and-dilations",
            "right-triangles-and-trigonometry", "coordinate-geometry", "circles", "volume-and-modeling")
    out += [_d(u, GE) for u in N.geometry() if u["slug"] in keep]
    return out


RD, LA, WR = "Reading", "Language", "Writing"
ED = {"Reading Literary Texts": RD, "Reading Informational Texts": RD, "Reading: Vocabulary": LA, "Writing: Revise and Edit": LA,
      "Reading Literary and Informational Texts": RD}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)


def grade_10_ela():
    out = [_d(u, LA if u["slug"].startswith("revising") else RD) for u in F._reading("english-ii")]
    for u in N.english_language_arts():
        if u["slug"] in ("literary-texts", "informational-texts", "rhetoric-and-writing-strategies", "vocabulary-in-context"):
            out.append(_d(u, {"rhetoric-and-writing-strategies": WR, "vocabulary-in-context": LA}.get(u["slug"], RD)))
    return out


SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


BI = {"biomolecules-cells-and-viruses": "Molecules to Organisms", "cell-transport-enzymes-and-homeostasis": "Molecules to Organisms",
      "photosynthesis-respiration-and-plants": "Molecules to Organisms", "cell-cycle-and-cell-division": "Molecules to Organisms",
      "dna-and-genetics": "Heredity", "evolution": "Evolution", "ecological-relationships-and-populations": "Ecology",
      "ecosystems-energy-and-cycles": "Ecology"}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


PH = {"kinematics": "Motion and Forces", "forces-and-newtons-laws": "Motion and Forces",
      "projectiles-circular-motion-and-gravity": "Motion and Forces", "momentum-and-impulse": "Motion and Forces",
      "work-energy-and-power": "Energy", "electricity-and-circuits": "Energy", "magnetism-and-induction": "Motion and Forces",
      "waves-sound-and-light": "Waves"}


def introductory_physics():
    return [_d(u, PH[u["slug"]]) for u in N.physics() if u["slug"] in PH]


def units(sect):
    return globals()[sect.replace("-", "_")]()
