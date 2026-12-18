# -*- coding: utf-8 -*-
"""Units of the Arizona AASA / AzSCI practice (tools/us_az.py), subject `aasa-azsci`:
Arizona’s Academic Standards Assessment (ELA and Mathematics, Grades 3–8) and the Arizona Science Test, AzSCI (Grades 5, 8 and 11).
Units are the CAASPP units with the Arizona Academic Standards reporting categories."""
import us_caaspp_units as C
from us_caaspp_units import _d

URL = "https://www.azed.gov/assessment"
AZ = "the Arizona Academic Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Arizona’s Academic Standards Assessment (AASA), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, AZ))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Arizona’s Academic Standards Assessment (AASA), Grade %d Mathematics, based on %s for Mathematics" % (_g, AZ))
for _k, _n in (("grade-5-science", "Grade 5 Science"), ("grade-8-science", "Grade 8 Science"), ("high-school-science", "High School Science")):
    SECT[_k] = (_n, URL, "Arizona Science Test (AzSCI), %s, based on %s for Science" % (_n, AZ))
ORDER = list(SECT)


def label(sect):
    return ("AzSCI " if "science" in sect else "AASA ") + SECT[sect][0]


def subject(sect):
    return "aasa-azsci"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {"Reading Literary Texts": "Reading for Literature", "Reading Informational Texts": "Reading for Information",
      "Reading: Vocabulary": "Vocabulary", "Writing: Revise and Edit": "Language",
      "Reading Literary and Informational Texts": "Reading for Literature and Information"}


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
