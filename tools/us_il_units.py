# -*- coding: utf-8 -*-
"""Units of the Illinois IAR / ISA practice (tools/us_il.py), subject `iar-isa`:
Illinois Assessment of Readiness (ELA and Mathematics, Grades 3–8) and Illinois Science Assessment (Grades 5 and 8, high school).
Units are the CAASPP / FAST / Regents units with the Illinois Learning Standards reporting categories."""
import us_caaspp_units as C
from us_caaspp_units import _d

URL = "https://www.isbe.net/Pages/Assessment.aspx"
IL = "the Illinois Learning Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Illinois Assessment of Readiness (IAR), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, IL))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Illinois Assessment of Readiness (IAR), Grade %d Mathematics, based on %s for Mathematics" % (_g, IL))
for _g, _n in ((5, "Grade 5 Science"), (8, "Grade 8 Science"), (11, "High School Science")):
    SECT["grade-%d-science" % _g if _g < 11 else "high-school-science"] = (_n, URL, "Illinois Science Assessment (ISA), %s, based on %s for Science" % (_n, IL))
ORDER = list(SECT)


def label(sect):
    return ("ISA " if "science" in sect else "IAR ") + SECT[sect][0]


def subject(sect):
    return "iar-isa"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {"Reading Literary Texts": "Reading: Literary Text", "Reading Informational Texts": "Reading: Informational Text",
      "Reading: Vocabulary": "Reading: Vocabulary", "Writing: Revise and Edit": "Writing: Knowledge of Language and Conventions",
      "Reading Literary and Informational Texts": "Reading: Literary and Informational Text"}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


def high_school_science():
    return [_d(u, SC[u["dom"]]) for u in C.high_school_science()]


def units(sect):
    return globals()[sect.replace("-", "_")]()
