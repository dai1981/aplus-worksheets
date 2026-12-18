# -*- coding: utf-8 -*-
"""Units of the Minnesota MCA practice (tools/us_mn.py), subject `mca`.
Units are the CAASPP / Regents / FAST / STAAR units with the the Minnesota Academic Standards reporting categories."""
import us_caaspp_units as C
import ny_regents_units as N
import fl_fast_units as F
import tx_staar_units as T
import us_tn_units as TN
from us_caaspp_units import _d

URL = "https://education.mn.gov/MDE/fam/tests/"
ST = "the Minnesota Academic Standards"
SECT = {}
SECT['grade-3-reading'] = ('Grade 3 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 3 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-4-reading'] = ('Grade 4 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 4 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-5-reading'] = ('Grade 5 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 5 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-6-reading'] = ('Grade 6 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 6 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-7-reading'] = ('Grade 7 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 7 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-8-reading'] = ('Grade 8 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 8 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-10-reading'] = ('Grade 10 Reading', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 10 Reading, based on the Minnesota Academic Standards in English Language Arts')
SECT['grade-3-math'] = ('Grade 3 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 3 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-4-math'] = ('Grade 4 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 4 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-5-math'] = ('Grade 5 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 5 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-6-math'] = ('Grade 6 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 6 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-7-math'] = ('Grade 7 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 7 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-8-math'] = ('Grade 8 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 8 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-11-math'] = ('Grade 11 Math', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 11 Mathematics, based on the Minnesota Academic Standards in Mathematics')
SECT['grade-5-science'] = ('Grade 5 Science', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 5 Science, based on the Minnesota Academic Standards in Science')
SECT['grade-8-science'] = ('Grade 8 Science', URL, 'Minnesota Comprehensive Assessments (MCA), Grade 8 Science, based on the Minnesota Academic Standards in Science')
SECT['high-school-science'] = ('High School Science', URL, 'Minnesota Comprehensive Assessments (MCA), High School Science, based on the Minnesota Academic Standards in Science')
ORDER = list(SECT)


def LABEL(sect):
    return "MCA "


def label(sect):
    return LABEL(sect) + SECT[sect][0]


def subject(sect):
    return "mca"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {'Reading Literary Texts': 'Literature', 'Reading Informational Texts': 'Informational Text', 'Reading: Vocabulary': 'Vocabulary', 'Writing: Revise and Edit': 'Language', 'Writing: Argument and Research': 'Author’s Craft and Purpose', 'Reading Literary and Informational Texts': 'Literature and Informational Text'}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_reading" % _g] = (lambda g: lambda: _ela(g))(_g)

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


def grade_10_reading():
    return _hs_ela()
