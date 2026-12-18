# -*- coding: utf-8 -*-
"""Units of the Washington SBA / WCAS practice (tools/us_wa.py), subject `sba-wcas`:
Smarter Balanced Assessments (ELA and Mathematics, Grades 3–8 and 10) and the Washington Comprehensive Assessment of Science, WCAS (Grades 5, 8 and 11).
Units are the CAASPP units with the Washington State Learning Standards reporting categories."""
import us_caaspp_units as C
from us_caaspp_units import _d

URL = "https://ospi.k12.wa.us/student-success/testing/state-testing"
WA = "the Washington State Learning Standards"
SECT = {}
for _g in list(range(3, 9)) + [10]:
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Smarter Balanced Assessment (SBA), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, WA))
for _g in list(range(3, 9)) + [10]:
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Smarter Balanced Assessment (SBA), Grade %d Mathematics, based on %s for Mathematics" % (_g, WA))
for _k, _n in (("grade-5-science", "Grade 5 Science"), ("grade-8-science", "Grade 8 Science"), ("high-school-science", "High School Science")):
    SECT[_k] = (_n, URL, "Washington Comprehensive Assessment of Science (WCAS), %s, based on %s for Science" % (_n, WA))
ORDER = list(SECT)


def label(sect):
    return ("WCAS " if "science" in sect else "SBA ") + SECT[sect][0]


def subject(sect):
    return "sba-wcas"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)


def grade_10_math():
    return [_d(u, u["dom"]) for u in C.grade_11_math()]


def _ela(g):
    return [_d(u, u["dom"]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)


def grade_10_ela():
    return [_d(u, u["dom"]) for u in C.grade_11_ela()]


SC = {"Physical Sciences": "Physical Sciences", "Earth and Space Sciences": "Earth and Space Sciences", "Life Sciences": "Life Sciences"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


def high_school_science():
    return [_d(u, SC[u["dom"]]) for u in C.high_school_science()]


def units(sect):
    return globals()[sect.replace("-", "_")]()
