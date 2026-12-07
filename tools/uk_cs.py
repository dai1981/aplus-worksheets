# -*- coding: utf-8 -*-
"""
UK Computing (National Curriculum in England: computing programmes of study; GCSE and A level Computer Science).
  python3 uk_cs.py year-3 [slug|n ...]      seed: 160000 + 1000 * year + sort
  Units: uk_cs_ks1 (Year 1-2), uk_cs_ks2 (Year 3-6), uk_cs_ks3 (Year 7-9), uk_cs_gcse (Year 10-11), uk_cs_alevel (Year 12-13)
"""
import sys
import importlib
from cs_common import build, Level

URL_POS = "https://www.gov.uk/government/publications/national-curriculum-in-england-computing-programmes-of-study"
URL_GCSE = "https://www.gov.uk/government/publications/gcse-computer-science"
URL_AL = "https://www.gov.uk/government/publications/gce-as-and-a-level-for-computer-science"
DOM = {"AL": "Algorithms and programming", "DA": "Data and data representation", "CS": "Computer systems",
       "NW": "Networks and the internet", "SF": "Online safety and impacts", "IT": "Using technology"}


def yn(g):
    return int(g.split("-")[1])


def ks(n):
    return 1 if n <= 2 else 2 if n <= 6 else 3 if n <= 9 else 4 if n <= 11 else 5


def url(g):
    n = yn(g)
    return URL_POS if n <= 9 else URL_GCSE if n <= 11 else URL_AL


def label(g):
    return "Year %d" % yn(g)


def seo(g, title, short):
    n = yn(g)
    if n <= 9:
        s = "Year %d Computing: %s Worksheets" % (n, title)
    elif n <= 11:
        s = "Year %d GCSE Computer Science: %s Worksheets" % (n, title)
    else:
        s = "Year %d A Level Computer Science: %s Worksheets" % (n, title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    n = yn(g)
    what_ = "GCSE Computer Science" if 10 <= n <= 11 else "A level Computer Science" if n >= 12 else "computing"
    return "Free Year %d %s worksheets on %s: %s. 100 practice questions with answers and a printable A4 worksheet." % (n, what_, short[:1].lower() + short[1:] if short[1:2].islower() else short, what)


def std_tail(g):
    n = yn(g)
    if n <= 9:
        return " (summary of the National Curriculum in England: computing programmes of study, Key Stage %d)" % ks(n)
    if n <= 11:
        return " (summary of the DfE GCSE computer science subject content; examples use OCR exam reference language and Python)"
    return " (summary of the DfE GCE AS and A level subject content for computer science)"


CFG = dict(country="uk", subject="computing", kids=("year-1", "year-2"), us=False, url=url, label=label, seo=seo, meta=meta,
           std_tail=std_tail, domain=lambda d, g: DOM[d], leak=r"\bGrade \d|AP CSP|College Board")
MOD = {1: "uk_cs_ks1", 2: "uk_cs_ks1", 3: "uk_cs_ks2", 4: "uk_cs_ks2", 5: "uk_cs_ks2", 6: "uk_cs_ks2", 7: "uk_cs_ks3", 8: "uk_cs_ks3",
       9: "uk_cs_ks3", 10: "uk_cs_gcse", 11: "uk_cs_gcse", 12: "uk_cs_alevel", 13: "uk_cs_alevel"}


def level(n):
    return Level(d="blk" if n <= 6 else "py" if n <= 9 else "erl", kids=n <= 2, cc="uk", n=n)


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = yn(g)
    units = importlib.import_module(MOD[n]).UNITS(g)
    for i, (u, code, std) in enumerate(units):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 160000 + 1000 * n + sort, level(n))


if __name__ == "__main__":
    main()
