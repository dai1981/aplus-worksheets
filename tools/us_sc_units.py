# -*- coding: utf-8 -*-
"""Units of the South Carolina SC READY, SCPASS and EOCEP practice (tools/us_sc.py), subject `sc-ready`.
Units are the CAASPP / Regents / FAST / STAAR units with the the South Carolina College- and Career-Ready Standards reporting categories."""
import us_caaspp_units as C
import ny_regents_units as N
import fl_fast_units as F
import tx_staar_units as T
import us_tn_units as TN
import us_in_units as IN
from us_caaspp_units import _d

URL = "https://ed.sc.gov/tests/"
ST = "the South Carolina College- and Career-Ready Standards"
SECT = {}
SECT['grade-3-ela'] = ('Grade 3 ELA', URL, 'SC READY, Grade 3 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-4-ela'] = ('Grade 4 ELA', URL, 'SC READY, Grade 4 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-5-ela'] = ('Grade 5 ELA', URL, 'SC READY, Grade 5 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-6-ela'] = ('Grade 6 ELA', URL, 'SC READY, Grade 6 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-7-ela'] = ('Grade 7 ELA', URL, 'SC READY, Grade 7 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-8-ela'] = ('Grade 8 ELA', URL, 'SC READY, Grade 8 English Language Arts, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['grade-3-math'] = ('Grade 3 Math', URL, 'SC READY, Grade 3 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-4-math'] = ('Grade 4 Math', URL, 'SC READY, Grade 4 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-5-math'] = ('Grade 5 Math', URL, 'SC READY, Grade 5 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-6-math'] = ('Grade 6 Math', URL, 'SC READY, Grade 6 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-7-math'] = ('Grade 7 Math', URL, 'SC READY, Grade 7 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-8-math'] = ('Grade 8 Math', URL, 'SC READY, Grade 8 Mathematics, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['grade-4-science'] = ('Grade 4 Science', URL, 'SCPASS, Grade 4 Science, based on the South Carolina College- and Career-Ready Science Standards')
SECT['grade-6-science'] = ('Grade 6 Science', URL, 'SCPASS, Grade 6 Science, based on the South Carolina College- and Career-Ready Science Standards')
SECT['grade-5-social-studies'] = ('Grade 5 Social Studies', URL, 'SCPASS, Grade 5 Social Studies, based on the South Carolina Social Studies College- and Career-Ready Standards')
SECT['grade-7-social-studies'] = ('Grade 7 Social Studies', URL, 'SCPASS, Grade 7 Social Studies, based on the South Carolina Social Studies College- and Career-Ready Standards')
SECT['algebra-1'] = ('Algebra 1', URL, 'End-of-Course Examination Program (EOCEP), Algebra 1, based on the South Carolina College- and Career-Ready Standards for Mathematics')
SECT['english-2'] = ('English 2', URL, 'End-of-Course Examination Program (EOCEP), English 2, based on the South Carolina College- and Career-Ready Standards for English Language Arts')
SECT['biology-1'] = ('Biology 1', URL, 'End-of-Course Examination Program (EOCEP), Biology 1, based on the South Carolina College- and Career-Ready Science Standards')
SECT['us-history-and-the-constitution'] = ('U.S. History and Constitution', URL, 'End-of-Course Examination Program (EOCEP), U.S. History and the Constitution, based on the South Carolina Social Studies College- and Career-Ready Standards')
ORDER = list(SECT)


def LABEL(sect):
    if "science" in sect or "social" in sect:
        return "SCPASS "
    if sect in ("algebra-1", "english-2", "biology-1", "us-history-and-the-constitution"):
        return "EOCEP "
    return "SC READY "


def label(sect):
    return LABEL(sect) + SECT[sect][0]


def subject(sect):
    return "sc-ready"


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


def grade_6_science():
    return _tsci(6)


def grade_7_social_studies():
    return ss_world2()


def algebra_1():
    return algebra_i()


def english_2():
    return english_ii()


def biology_1():
    return biology()


def us_history_and_the_constitution():
    return us_history()
