# -*- coding: utf-8 -*-
"""Units of the NWEA MAP Growth practice (tools/us_map.py), subject `map-growth`: Math and Reading, Kindergarten–Grade 8,
with the MAP Growth instructional areas (the units are made in us_k8_units)."""
import us_k8_units as K

URL = "https://www.nwea.org/map-growth/"
SECT = {}
for _s, _n in (("math", "Math"), ("reading", "Reading")):
    for _g in K.GRADES:
        SECT["%s-%s" % (_g, _s)] = ("%s %s" % (K.GNAME[_g], _n), URL,
                                    "NWEA MAP Growth %s, %s, instructional areas aligned to the Common Core State Standards" % (_n, K.GNAME[_g]))
ORDER = list(SECT)


def label(sect):
    return "MAP Growth " + SECT[sect][0]


def subject(sect):
    return "map-growth"


def _num(g):
    return "The Real and Complex Number Systems" if g in ("grade-6", "grade-7", "grade-8") else "Number and Operations"


K2 = ("kindergarten", "grade-1", "grade-2")
DOM = {
    "math": {"NO": _num, "OA": "Operations and Algebraic Thinking", "EE": "Operations and Algebraic Thinking", "MD": "Measurement and Data",
             "G": "Geometry", "RP": _num, "NS": _num, "SP": "Statistics and Probability"},
    "reading": {"PA": "Foundational Skills", "PH": "Foundational Skills",
                "VO": lambda g: "Vocabulary Use and Functions" if g in K2 else "Vocabulary",
                "LI": lambda g: "Literature and Informational Text" if g in K2 else "Literary Text",
                "IN": lambda g: "Literature and Informational Text" if g in K2 else "Informational Text",
                "LW": "Language and Writing"},
}


def units(sect):
    return K.units(sect, DOM)
