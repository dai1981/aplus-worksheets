# -*- coding: utf-8 -*-
"""
South Africa / Coding and Robotics, Senior Phase. country za, subject coding-and-robotics (name «Coding and Robotics»), grade grade-7 · grade-8 · grade-9.
  DBE Coding and Robotics curriculum (Grades R–9), Senior Phase strands: Pattern Recognition and Problem Solving, Algorithms and Coding,
  Robotics Skills, Internet and E-Communication Skills, Application Skills.
  The KS3 units (uk_cs_ks3, Python): Year 7 → Grade 7, Year 8 → Grade 8, Year 9 → Grade 9; the UK law unit is replaced by the South African one (za_cs.u_law).
  British English; learners; rand.  (Grades 10–12: Computer Applications Technology, za_cs.py.)
  python3 za_cr.py grade-7 [slug|n ...]      seed: 395000 + 1000 * grade + sort
"""
import re
import sys
import copy
from cs_common import build, Level
import uk_cs_ks3 as KS3
import za_cs

URL = "https://www.education.gov.za/"
DOM = {"PR": "Pattern Recognition and Problem Solving", "AC": "Algorithms and Coding", "RS": "Robotics Skills",
       "IE": "Internet and E-Communication Skills", "AS": "Application Skills"}
KSD = {"AL": "AC", "DA": "PR", "CS": "RS", "IT": "AS", "NW": "IE", "SF": "IE"}
KS = {7: "year-7", 8: "year-8", 9: "year-9"}
DROP = {"ethical-legal-and-environmental-issues"}


def fix(s):
    s = s.replace("GCSE pseudocode uses arrays", "many pseudocode languages use arrays").replace("London Underground map", "Gautrain route map")
    return za_cs.fix(s).replace("CAT lessons", "Coding and Robotics lessons")


def lv(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Grade %d Coding and Robotics: %s Worksheets (South Africa)" % (lv(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free Grade %d Coding and Robotics worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (Senior Phase)." % (lv(g), sh, what)


CFG = dict(za_cs.CFG, subject="coding-and-robotics", fix=fix, url=lambda g: URL, seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the DBE Coding and Robotics curriculum, Senior Phase, Grade %d)" % lv(g),
           domain=lambda d, g: DOM[d])


def units(g):
    n = lv(g)
    out = []
    for u, _, kstd in KS3.UNITS(KS[n]):
        if u["slug"] in DROP:
            continue
        u = copy.copy(u)
        u["dom"] = "PR" if u["slug"] == "computational-thinking" else KSD[u["dom"]]
        out.append((u, "Coding and Robotics Grade %d · %s" % (n, DOM[u["dom"]]), kstd))
    if n == 9:
        u = za_cs.u_law()
        u["dom"] = "IE"
        out.append((u, "Coding and Robotics Grade 9 · %s" % DOM["IE"], "Describe the legal and ethical issues of ICTs, including POPIA, the Cybercrimes Act and copyright."))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 395000 + 1000 * n + sort, Level(d="py", cc="za", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
