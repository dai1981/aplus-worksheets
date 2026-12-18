# -*- coding: utf-8 -*-
"""Units of the Colorado CMAS practice (tools/us_co.py), subject `cmas`:
Colorado Measures of Academic Success: ELA and Mathematics (Grades 3–8) and Science (Grades 5, 8 and 11).
Units are the CAASPP units with the Colorado Academic Standards reporting categories."""
import us_caaspp_units as C
from us_caaspp_units import _d

URL = "https://www.cde.state.co.us/assessment/cmas"
AZ = "the Colorado Academic Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Colorado Measures of Academic Success (CMAS), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, AZ))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Colorado Measures of Academic Success (CMAS), Grade %d Mathematics, based on %s for Mathematics" % (_g, AZ))
for _k, _n in (("grade-5-science", "Grade 5 Science"), ("grade-8-science", "Grade 8 Science"), ("high-school-science", "High School Science")):
    SECT[_k] = (_n, URL, "Colorado Measures of Academic Success (CMAS), %s, based on %s for Science" % (_n, AZ))
ORDER = list(SECT)


def label(sect):
    return "CMAS " + SECT[sect][0]


def subject(sect):
    return "cmas"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {"Reading Literary Texts": "Reading Literary Text", "Reading Informational Texts": "Reading Informational Text",
      "Reading: Vocabulary": "Vocabulary", "Writing: Revise and Edit": "Writing and Language Conventions",
      "Reading Literary and Informational Texts": "Reading Literary and Informational Text"}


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
