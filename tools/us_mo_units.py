# -*- coding: utf-8 -*-
"""Units of the Missouri MAP practice (tools/us_mo.py), subject `missouri-map`.
Units are the CAASPP / Regents / FAST / STAAR units with the the Missouri Learning Standards reporting categories."""
import us_caaspp_units as C
import ny_regents_units as N
import fl_fast_units as F
import tx_staar_units as T
import us_tn_units as TN
from us_caaspp_units import _d

URL = "https://dese.mo.gov/college-career-readiness/assessment"
ST = "the Missouri Learning Standards"
SECT = {}
SECT['grade-3-ela'] = ('Grade 3 ELA', URL, 'Missouri Assessment Program (MAP), Grade 3 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-4-ela'] = ('Grade 4 ELA', URL, 'Missouri Assessment Program (MAP), Grade 4 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-5-ela'] = ('Grade 5 ELA', URL, 'Missouri Assessment Program (MAP), Grade 5 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-6-ela'] = ('Grade 6 ELA', URL, 'Missouri Assessment Program (MAP), Grade 6 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-7-ela'] = ('Grade 7 ELA', URL, 'Missouri Assessment Program (MAP), Grade 7 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-8-ela'] = ('Grade 8 ELA', URL, 'Missouri Assessment Program (MAP), Grade 8 English Language Arts, based on the Missouri Learning Standards')
SECT['grade-3-math'] = ('Grade 3 Math', URL, 'Missouri Assessment Program (MAP), Grade 3 Mathematics, based on the Missouri Learning Standards')
SECT['grade-4-math'] = ('Grade 4 Math', URL, 'Missouri Assessment Program (MAP), Grade 4 Mathematics, based on the Missouri Learning Standards')
SECT['grade-5-math'] = ('Grade 5 Math', URL, 'Missouri Assessment Program (MAP), Grade 5 Mathematics, based on the Missouri Learning Standards')
SECT['grade-6-math'] = ('Grade 6 Math', URL, 'Missouri Assessment Program (MAP), Grade 6 Mathematics, based on the Missouri Learning Standards')
SECT['grade-7-math'] = ('Grade 7 Math', URL, 'Missouri Assessment Program (MAP), Grade 7 Mathematics, based on the Missouri Learning Standards')
SECT['grade-8-math'] = ('Grade 8 Math', URL, 'Missouri Assessment Program (MAP), Grade 8 Mathematics, based on the Missouri Learning Standards')
SECT['grade-5-science'] = ('Grade 5 Science', URL, 'Missouri Assessment Program (MAP), Grade 5 Science, based on the Missouri Learning Standards')
SECT['grade-8-science'] = ('Grade 8 Science', URL, 'Missouri Assessment Program (MAP), Grade 8 Science, based on the Missouri Learning Standards')
SECT['algebra-i'] = ('Algebra I', URL, 'Missouri Assessment Program (MAP), Algebra I end-of-course assessment, based on the Missouri Learning Standards')
SECT['geometry'] = ('Geometry', URL, 'Missouri Assessment Program (MAP), Geometry end-of-course assessment, based on the Missouri Learning Standards')
SECT['algebra-ii'] = ('Algebra II', URL, 'Missouri Assessment Program (MAP), Algebra II end-of-course assessment, based on the Missouri Learning Standards')
SECT['english-ii'] = ('English II', URL, 'Missouri Assessment Program (MAP), English II end-of-course assessment, based on the Missouri Learning Standards')
SECT['biology'] = ('Biology', URL, 'Missouri Assessment Program (MAP), Biology end-of-course assessment, based on the Missouri Learning Standards')
SECT['government'] = ('Government', URL, 'Missouri Assessment Program (MAP), Government end-of-course assessment, based on the Missouri Learning Standards')
ORDER = list(SECT)


def LABEL(sect):
    return "Missouri MAP "


def label(sect):
    return LABEL(sect) + SECT[sect][0]


def subject(sect):
    return "missouri-map"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {'Reading Literary Texts': 'Reading Literature', 'Reading Informational Texts': 'Reading Informational Text', 'Reading: Vocabulary': 'Vocabulary', 'Writing: Revise and Edit': 'Language and Editing', 'Reading Literary and Informational Texts': 'Reading Literature and Informational Text'}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

SC = {"Physical Sciences": "Physical Science", "Earth and Space Sciences": "Earth and Space Science", "Life Sciences": "Life Science",
      "Engineering, Technology and Applications of Science": "Engineering"}


def grade_5_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_5_science()]


def grade_8_science():
    return [_d(u, SC[u["dom"]]) for u in C.grade_8_science()]


def grade_4_science():
    return [_d(u, SC.get(u["dom"], u["dom"])) for u in TN.grade_4_science()]


def high_school_science():
    return [_d(u, SC[u["dom"]]) for u in C.high_school_science()]


def grade_11_math():
    return [_d(u, u["dom"]) for u in C.grade_11_math()]


def _hs_ela():
    return [_d(u, ED.get(u["dom"], u["dom"])) for u in C.grade_11_ela()]


def algebra_i():
    return [_d(u, u["dom"]) for u in N.algebra_i()]


def geometry():
    return [_d(u, u["dom"]) for u in N.geometry()]


def algebra_ii():
    return [_d(u, u["dom"]) for u in N.algebra_ii()]


def english_ii():
    return TN.english_ii()


def biology():
    return [_d(u, u["dom"]) for u in TN.biology()]


AG = {"Origins and Purposes of Law and Government": "Foundations of Government",
      "Roles, Rights and Responsibilities of Citizens": "Roles of Citizens",
      "Organization and Function of Government": "Functions of Government",
      "Government Policies and Political Processes": "Political Processes"}


def government():
    return [_d(u, AG[u["dom"]]) for u in F.units("civics")]


def grade_8_social_studies():
    return [_d(u, "United States History") for u in T.grade_8_social_studies()]


def units(sect):
    return globals()[sect.replace("-", "_")]()
