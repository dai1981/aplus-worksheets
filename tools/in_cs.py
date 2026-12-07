# -*- coding: utf-8 -*-
"""
India / Computer Science (CBSE 083, Senior Secondary 2025-26, NCERT Computer Science textbooks). Python.
  country in, subject computer-science, grade class-11, class-12
  python3 in_cs.py class-11 [slug|n ...]      seed: 180000 + 1000 * class + sort
  Units: in_cs_units.UNITS(grade) -> [(U, unit_key)]; unit_key in UNIT (CBSE unit name)
"""
import sys
import re
from cs_common import build, Level
import in_cs_units

URL = "https://cbseacademic.nic.in/web_material/CurriculumMain26/SrSec/Computer_Science_SrSec_2025-26.pdf"
UNIT = {"CSO": ("I", "Computer Systems and Organisation"), "CTP1": ("II", "Computational Thinking and Programming – 1"),
        "SLE": ("III", "Society, Law and Ethics"), "CTP2": ("I", "Computational Thinking and Programming – 2"),
        "CN": ("II", "Computer Networks"), "DBM": ("III", "Database Management")}


def cn(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Class %d Computer Science: %s Worksheet with Answers (CBSE)" % (cn(g), title)
    return s if len(s) <= 95 else "Class %d Computer Science: %s Worksheet (CBSE)" % (cn(g), short)


def meta(g, short, what, code):
    return "Free CBSE Class %d Computer Science worksheets on %s: %s. 100 practice questions with answers and a printable A4 worksheet." % (cn(g), short[:1].lower() + short[1:] if short[1:2].islower() else short, what)


BAD = re.compile(r"\b(color|favorite|behavior|organiz|recogniz|analyz|center|gray|Mom|Grade \d)")  # math is a Python module here
CFG = dict(country="in", bad=BAD, subject="computer-science", kids=(), us=False, url=lambda g: URL, label=lambda g: "Class %d" % cn(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the CBSE Computer Science (083) syllabus for Class %d, 2025-26)" % cn(g),
           domain=lambda d, g: UNIT[d][1],
           leak=r"\bGrade \d|\bYear \d|GCSE|A level|OCR|AP CSP|College Board|£|\bpence\b|Computer Misuse Act|Data Protection Act|\bUK\b|England")


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = cn(g)
    for i, (u, key, std) in enumerate(in_cs_units.UNITS(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        code = "Class %d, Unit %s: %s" % (n, UNIT[key][0], UNIT[key][1])
        u["dom"] = key
        build(CFG, g, u, sort, code, std, 180000 + 1000 * n + sort, Level(d="py", cc="in", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
