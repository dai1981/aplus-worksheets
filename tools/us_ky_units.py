# -*- coding: utf-8 -*-
"""Units of the Kentucky KSA practice (tools/us_ky.py), subject `ksa`.
Units are the CAASPP / Regents / FAST / STAAR units with the the Kentucky Academic Standards reporting categories."""
import us_caaspp_units as C
import ny_regents_units as N
import fl_fast_units as F
import tx_staar_units as T
import us_tn_units as TN
import us_in_units as IN
from us_caaspp_units import _d

URL = "https://www.education.ky.gov/AA/Assessments/Pages/default.aspx"
ST = "the Kentucky Academic Standards"
SECT = {}
SECT['grade-3-reading'] = ('Grade 3 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 3 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-4-reading'] = ('Grade 4 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 4 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-5-reading'] = ('Grade 5 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 5 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-6-reading'] = ('Grade 6 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 6 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-7-reading'] = ('Grade 7 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 7 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-8-reading'] = ('Grade 8 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 8 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-10-reading'] = ('Grade 10 Reading', URL, 'Kentucky Summative Assessment (KSA), Grade 10 Reading, based on the Kentucky Academic Standards for Reading and Writing')
SECT['grade-3-math'] = ('Grade 3 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 3 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-4-math'] = ('Grade 4 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 4 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-5-math'] = ('Grade 5 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 5 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-6-math'] = ('Grade 6 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 6 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-7-math'] = ('Grade 7 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 7 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-8-math'] = ('Grade 8 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 8 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-10-math'] = ('Grade 10 Math', URL, 'Kentucky Summative Assessment (KSA), Grade 10 Mathematics, based on the Kentucky Academic Standards for Mathematics')
SECT['grade-4-science'] = ('Grade 4 Science', URL, 'Kentucky Summative Assessment (KSA), Grade 4 Science, based on the Kentucky Academic Standards for Science')
SECT['grade-7-science'] = ('Grade 7 Science', URL, 'Kentucky Summative Assessment (KSA), Grade 7 Science, based on the Kentucky Academic Standards for Science')
SECT['grade-11-science'] = ('Grade 11 Science', URL, 'Kentucky Summative Assessment (KSA), Grade 11 Science, based on the Kentucky Academic Standards for Science')
SECT['grade-5-social-studies'] = ('Grade 5 Social Studies', URL, 'Kentucky Summative Assessment (KSA), Grade 5 Social Studies, based on the Kentucky Academic Standards for Social Studies')
SECT['grade-8-social-studies'] = ('Grade 8 Social Studies', URL, 'Kentucky Summative Assessment (KSA), Grade 8 Social Studies, based on the Kentucky Academic Standards for Social Studies')
SECT['grade-11-social-studies'] = ('Grade 11 Social Studies', URL, 'Kentucky Summative Assessment (KSA), Grade 11 Social Studies, based on the Kentucky Academic Standards for Social Studies')
ORDER = list(SECT)


def LABEL(sect):
    return "KSA "


def label(sect):
    return LABEL(sect) + SECT[sect][0]


def subject(sect):
    return "ksa"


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


def _tsci(g):
    return [_d(u, SC.get(u["dom"], u["dom"])) for u in getattr(TN, "grade_%d_science" % g)()]


def english_i():
    return TN.english_i()


def us_history():
    return [_d(u, u["dom"]) for u in TN.us_history()]


def grade_5_social_studies():
    return IN.grade_5_social_studies()


def ss_world():
    return [_d(u, "World History") for u in TN.grade_6_social_studies()]


def ss_world2():
    return [_d(u, "World History") for u in TN.grade_7_social_studies()]


def ss_us():
    return [_d(u, "United States History") for u in TN.grade_8_social_studies()]


def units(sect):
    return globals()[sect.replace("-", "_")]()


def grade_4_science():
    return _tsci(4)


def grade_7_science():
    return _tsci(7)


def grade_10_reading():
    return _hs_ela()


def grade_10_math():
    return grade_11_math()


def grade_11_science():
    return high_school_science()


def grade_8_social_studies():
    return ss_us()


def grade_11_social_studies():
    return us_history()
