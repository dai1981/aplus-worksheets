# -*- coding: utf-8 -*-
"""Units of the Indiana ILEARN practice (tools/us_in.py), subject `ilearn`:
ELA and Mathematics Grades 3–8, Science Grades 4 and 6, Social Studies Grade 5, and the end-of-course
assessments Biology and U.S. Government.
Units are the CAASPP / FAST / STAAR / TCAP units with the Indiana Academic Standards reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import us_tn_units as TN
from tx_staar_units import SS, AP
from ca_eqao_units import U
from us_caaspp_units import _d

URL = "https://www.in.gov/doe/students/assessment/ilearn/"
IS = "the Indiana Academic Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Indiana Learning Evaluation and Assessment Readiness Network (ILEARN), Grade %d English/Language Arts, based on %s for English/Language Arts" % (_g, IS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Indiana Learning Evaluation and Assessment Readiness Network (ILEARN), Grade %d Mathematics, based on %s for Mathematics" % (_g, IS))
for _g in (4, 6):
    SECT["grade-%d-science" % _g] = ("Grade %d Science" % _g, URL, "Indiana Learning Evaluation and Assessment Readiness Network (ILEARN), Grade %d Science, based on %s for Science" % (_g, IS))
SECT["grade-5-social-studies"] = ("Grade 5 Social Studies", URL, "Indiana Learning Evaluation and Assessment Readiness Network (ILEARN), Grade 5 Social Studies, based on %s for Social Studies" % IS)
SECT["biology"] = ("Biology", URL, "ILEARN Biology end-of-course assessment, based on %s for Biology" % IS)
SECT["us-government"] = ("U.S. Government", URL, "ILEARN U.S. Government end-of-course assessment, based on %s for United States Government" % IS)
ORDER = list(SECT)


def label(sect):
    return "ILEARN " + SECT[sect][0]


def subject(sect):
    return "ilearn"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

ED = {"Reading Literary Texts": "Reading: Literature", "Reading Informational Texts": "Reading: Nonfiction",
      "Reading: Vocabulary": "Reading: Vocabulary", "Writing: Revise and Edit": "Writing",
      "Reading Literary and Informational Texts": "Reading: Literature and Nonfiction"}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)

SC = {"Physical Sciences": "Physical Science", "Life Sciences": "Life Science", "Earth and Space Sciences": "Earth and Space Science",
      "Engineering, Technology and Applications of Science": "Engineering"}


def grade_4_science():
    return [_d(u, SC[u["dom"]]) for u in TN.grade_4_science()]


def grade_6_science():
    return [_d(u, SC[u["dom"]]) for u in TN.grade_6_science()]


UH = "United States History"


def grade_5_social_studies():
    return [
        U("early-americas-exploration-and-colonies", UH, "Early Americas, Exploration and the Colonies", "Explorers opened contact between continents.",
          "Describe Native American cultures, European exploration and life in the thirteen colonies.",
          "describe early Native American cultures, European exploration and the founding and growth of the thirteen colonies",
          SS("grade-5", "early-civilizations-of-the-americas", "european-explorers", "thirteen-colonies") + AP("period-1-1491-1607", "period-2-1607-1754")),
        U("revolution-and-the-new-nation", UH, "The Revolution and the New Nation", "The Constitution set up three branches.",
          "Explain the causes of the Revolution, the war, the Constitution and the early years of the United States.",
          "explain the causes and events of the American Revolution and the creation of the Constitution and the new nation",
          SS("grade-5", "road-to-revolution", "american-revolution", "the-constitution", "the-new-nation") + AP("period-3-1754-1800")),
    ]


def biology():
    return [_d(u, u["dom"]) for u in TN.biology()]


AG = {"Origins and Purposes of Law and Government": "Foundations of Government",
      "Roles, Rights and Responsibilities of Citizens": "Roles of Citizens",
      "Organization and Function of Government": "Functions of Government",
      "Government Policies and Political Processes": "Political Processes"}


def us_government():
    return [_d(u, AG[u["dom"]]) for u in F.units("civics")]


def units(sect):
    return globals()[sect.replace("-", "_")]()
