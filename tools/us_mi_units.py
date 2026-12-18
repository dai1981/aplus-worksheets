# -*- coding: utf-8 -*-
"""Units of the Michigan M-STEP practice (tools/us_mi.py), subject `m-step`:
English Language Arts and Mathematics (Grades 3–8), Science (Grades 5, 8 and 11) and Social Studies (Grades 8 and 11).
Units are the CAASPP / FAST / Regents units with the Michigan K-12 Standards reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
from us_caaspp_units import _d

URL = "https://www.michigan.gov/mde/services/student-assessment/m-step"
MS = "the Michigan K-12 Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Michigan Student Test of Educational Progress (M-STEP), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, MS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Michigan Student Test of Educational Progress (M-STEP), Grade %d Mathematics, based on %s for Mathematics" % (_g, MS))
for _g in (5, 8, 11):
    SECT["grade-%d-science" % _g] = ("Grade %d Science" % _g, URL, "Michigan Student Test of Educational Progress (M-STEP), Grade %d Science, based on the Michigan Science Standards" % _g)
for _g in (8, 11):
    SECT["grade-%d-social-studies" % _g] = ("Grade %d Social Studies" % _g, URL, "Michigan Student Test of Educational Progress (M-STEP), Grade %d Social Studies, based on %s for Social Studies" % (_g, MS))
ORDER = list(SECT)


def label(sect):
    return "M-STEP " + SECT[sect][0]


def subject(sect):
    return "m-step"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

RD, WR, LG = "Reading", "Writing", "Language"


def _rd(u):
    d = u["dom"]
    if d.startswith("Writing"):
        return WR
    if d.startswith("Language"):
        return LG
    return RD


def _ela(g):
    return [_d(u, _rd(u)) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


def grade_11_science():
    return [_d(u, SC[u["dom"]]) for u in C.high_school_science()]


H8 = {"colonial-foundations-and-the-revolution": "U.S. History: Revolution and the New Nation",
      "constitutional-foundations": "U.S. History: Revolution and the New Nation",
      "expansion-sectionalism-and-civil-war": "U.S. History: Expansion, Reform, Civil War and Reconstruction"}
C8 = {"origins-and-purposes-of-government": "Civics: Purposes and Foundations of Government",
      "the-constitution-and-federalism": "Civics: Purposes and Foundations of Government"}


def grade_8_social_studies():
    out = [_d(u, H8[u["slug"]]) for u in N.us_history_and_government() if u["slug"] in H8]
    out += [_d(u, C8[u["slug"]]) for u in F.units("civics") if u["slug"] in C8]
    return out


H11 = {"civil-war-and-reconstruction": "U.S. History: Industrial America and Progressivism",
       "industrialization-and-the-progressive-era": "U.S. History: Industrial America and Progressivism",
       "imperialism-and-world-war-i": "U.S. History: Becoming a World Power",
       "depression-new-deal-and-world-war-ii": "U.S. History: Depression and World War II",
       "cold-war-and-civil-rights": "U.S. History: Postwar United States",
       "modern-america": "U.S. History: Contemporary United States"}
C11 = {"rights-and-responsibilities-of-citizens": "Civics: Citizenship and Civic Participation",
       "landmark-supreme-court-cases": "Civics: Citizenship and Civic Participation",
       "the-three-branches-of-government": "Civics: Structure and Functions of Government",
       "elections-parties-and-public-policy": "Civics: Citizenship and Civic Participation"}


def grade_11_social_studies():
    out = [_d(u, H11[u["slug"]]) for u in F.units("us-history")]
    out += [_d(u, C11[u["slug"]]) for u in F.units("civics") if u["slug"] in C11]
    return out


def units(sect):
    return globals()[sect.replace("-", "_")]()
