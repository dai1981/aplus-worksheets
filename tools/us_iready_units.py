# -*- coding: utf-8 -*-
"""Units of the i-Ready Diagnostic practice (tools/us_iready.py), subject `i-ready`: Math and Reading, Kindergarten–Grade 8,
with the i-Ready domains (the units are made in us_k8_units). i-Ready Reading has no grammar domain, so the grammar units are left out."""
import us_k8_units as K

URL = "https://www.curriculumassociates.com/programs/i-ready-assessment/diagnostic"
SECT = {}
for _s, _n in (("math", "Math"), ("reading", "Reading")):
    for _g in K.GRADES:
        SECT["%s-%s" % (_g, _s)] = ("%s %s" % (K.GNAME[_g], _n), URL,
                                    "i-Ready Diagnostic for %s, %s, domains aligned to the Common Core State Standards" % (_n, K.GNAME[_g]))
ORDER = list(SECT)


def label(sect):
    return "i-Ready " + SECT[sect][0]


def subject(sect):
    return "i-ready"


DOM = {
    "math": {"NO": "Number and Operations", "RP": "Number and Operations", "NS": "Number and Operations", "OA": "Algebra and Algebraic Thinking",
             "EE": "Algebra and Algebraic Thinking", "MD": "Measurement and Data", "SP": "Measurement and Data", "G": "Geometry"},
    "reading": {"PA": "Phonological Awareness", "PH": "Phonics and High-Frequency Words", "VO": "Vocabulary",
                "LI": "Comprehension: Literature", "IN": "Comprehension: Informational Text", "LW": None},
}


def units(sect):
    return [u for u in K.units(sect, DOM) if u["dom"]]
