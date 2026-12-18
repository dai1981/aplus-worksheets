# -*- coding: utf-8 -*-
"""Units of the New Jersey NJSLA practice (tools/us_nj.py), subject `njsla`:
ELA Grades 3–9, Mathematics Grades 3–8, Algebra I, Geometry and Algebra II, and NJSLA-Science Grades 5, 8 and 11.
Units are the CAASPP / FAST / Regents units with the New Jersey Student Learning Standards reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.nj.gov/education/assessment/"
SL = "the New Jersey Student Learning Standards"
SECT = {}
for _g in range(3, 10):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "New Jersey Student Learning Assessments (NJSLA), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, SL))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "New Jersey Student Learning Assessments (NJSLA), Grade %d Mathematics, based on %s for Mathematics" % (_g, SL))
for _k, _n in (("algebra-i", "Algebra I"), ("geometry", "Geometry"), ("algebra-ii", "Algebra II")):
    SECT[_k] = (_n, URL, "New Jersey Student Learning Assessments (NJSLA), %s, based on %s for Mathematics" % (_n, SL))
for _g in (5, 8, 11):
    SECT["grade-%d-science" % _g] = ("Grade %d Science" % _g, URL, "New Jersey Student Learning Assessment for Science (NJSLA-S), Grade %d, based on %s for Science" % (_g, SL))
ORDER = list(SECT)


def label(sect):
    return "NJSLA " + SECT[sect][0]


def subject(sect):
    return "njsla"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

RL, RI, VO, WL = "Reading Literature", "Reading Informational Text", "Vocabulary", "Writing and Language"
ED = {"Reading Literary Texts": RL, "Reading Informational Texts": RI, "Reading: Vocabulary": VO, "Writing: Revise and Edit": WL,
      "Reading Literary and Informational Texts": "Reading Literature and Informational Text"}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)


def grade_9_ela():
    out = [_d(u, WL if u["slug"].startswith("revising") else (RL if "literary" in u["slug"] else RI)) for u in F._reading("english-i")]
    for u in N.english_language_arts():
        if u["slug"] in ("literary-texts", "vocabulary-in-context"):
            out.append(_d(u, {"literary-texts": RL}.get(u["slug"], VO)))
    return out


def algebra_i():
    return [_d(u, u["dom"]) for u in N.algebra_i()]


def geometry():
    return [_d(u, u["dom"]) for u in N.geometry()]


def algebra_ii():
    return [_d(u, u["dom"]) for u in N.algebra_ii()]


SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


def grade_11_science():
    return [_d(u, SC[u["dom"]]) for u in C.high_school_science()]


def units(sect):
    return globals()[sect.replace("-", "_")]()
