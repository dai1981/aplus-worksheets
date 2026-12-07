# -*- coding: utf-8 -*-
"""
Texas / Computer Science: Technology Applications TEKS (19 TAC Chapter 126, adopted 2022) for Kindergarten to Grade 8,
and the high school computer science TEKS (19 TAC Chapter 127, Subchapter O): Fundamentals of Computer Science (§127.788),
AP Computer Science Principles (§127.772) and AP Computer Science A (§127.771).
  python3 tx_cs.py grade-4 [slug|n ...]      seed: 175000 + 1000 * order + sort
  The units are the US computer science units (us_cs) with a new seed, TEKS codes and Texas standard text.
  K-8 codes are TEKS knowledge and skills statements, e.g. "4.1, 4.2" (computational thinking).
"""
import re
import sys
import copy
import us_cs
from cs_common import build

GRADES = ["kindergarten", "grade-1", "grade-2", "grade-3", "grade-4", "grade-5", "grade-6", "grade-7", "grade-8",
          "fundamentals-of-computer-science", "ap-computer-science-principles", "ap-computer-science-a"]
SRC = {"fundamentals-of-computer-science": "intro-to-computer-science"}
NAME = {"kindergarten": "Kindergarten", "fundamentals-of-computer-science": "Fundamentals of Computer Science",
        "ap-computer-science-principles": "AP Computer Science Principles", "ap-computer-science-a": "AP Computer Science A"}
SEC = {"kindergarten": "126.1", "grade-1": "126.2", "grade-2": "126.3", "grade-3": "126.8", "grade-4": "126.9", "grade-5": "126.10",
       "grade-6": "126.17", "grade-7": "126.18", "grade-8": "126.19",
       "fundamentals-of-computer-science": "127.788", "ap-computer-science-principles": "127.772", "ap-computer-science-a": "127.771"}
URL_A = "https://tea.texas.gov/about-tea/laws-and-rules/sboe-rules-tac/sboe-tac-currently-in-effect/ch126a.pdf"
URL_B = "https://tea.texas.gov/about-tea/laws-and-rules/sboe-rules-tac/sboe-tac-currently-in-effect/ch126b.pdf"
URL_O = "https://tea.texas.gov/about-tea/laws-and-rules/sboe-rules-tac/sboe-tac-currently-in-effect/ch127o.pdf"

# Technology Applications strands (K-8): key -> (knowledge and skills numbers, strand, summary)
STRAND = {
    "CT": ((1, 2), "Computational Thinking",
           "Students break problems into smaller parts, find patterns, use abstraction, and design, follow and debug algorithms and programs with sequences, loops, conditionals and variables."),
    "CI": ((4,), "Creativity and Innovation",
           "Students describe how technology has changed over time and how emerging technologies affect the way people live, learn and work."),
    "DL": ((5, 6, 7), "Data Literacy, Management, and Representation",
           "Students collect, organize, analyze and represent data with digital tools, use search strategies, and communicate results to an audience."),
    "DS": ((10,), "Digital Citizenship",
           "Students protect their privacy and accounts, use strong passwords, recognize cybersecurity threats and cyberbullying, and stay safe online."),
    "DE": ((8, 9), "Digital Citizenship",
           "Students manage their digital footprint, communicate with respect, follow acceptable use policies, respect intellectual property and cite digital sources."),
    "PT": ((11, 12), "Practical Technology Concepts",
           "Students use technology terminology, describe how hardware, software, storage and networks work together, and choose and troubleshoot digital tools."),
}
SAFE = re.compile(r"safe|security|cyber|encrypt|password|footprint|wellbeing|responsible|citizenship")
# high school: CSTA / AP domain -> strand name
HS_SUM = {"AP": "Students use computational thinking to design algorithms, and write, trace, test and debug Python programs with variables, data types, selection, iteration, functions and lists.",
          "DA": "Students represent data in binary and other encodings, organize and query data, and analyze it to solve problems.",
          "CS": "Students describe the hardware and software components of computing systems, how they store and process data, and how to choose and troubleshoot them.",
          "NI": "Students explain how networks and the internet transmit data, and identify cybersecurity threats and ways to protect systems and data.",
          "IC": "Students evaluate the ethical, legal, social and environmental impacts of computing, including privacy, intellectual property and the responsible use of technology."}
HS_DOM = {"AP": "Algorithms and Programming", "DA": "Data and Analysis", "CS": "Computing Systems", "NI": "Networks and Cybersecurity",
          "IC": "Impacts of Computing"}


def strand(slug, dom):
    if dom == "AP":
        return "CT"
    if dom == "DA":
        return "DL"
    if dom == "CS":
        return "PT"
    if dom == "NI":
        return "DS" if SAFE.search(slug) else "PT"
    if re.search(r"search", slug):
        return "DL"
    if re.search(r"technology-around-us", slug):
        return "CI"
    return "DS" if SAFE.search(slug) else "DE"


def gnum(g):
    return "K" if g == "kindergarten" else g.split("-")[-1]


def label(g):
    return NAME.get(g, "Grade %s" % g.split("-")[-1])


def order(g):
    return GRADES.index(g)


def url(g):
    if g in ("kindergarten", "grade-1", "grade-2", "grade-3", "grade-4", "grade-5"):
        return URL_A
    if g in ("grade-6", "grade-7", "grade-8"):
        return URL_B
    return URL_O


def seo(g, title, short):
    if g.startswith("ap-"):
        s = "Texas %s: %s Practice Questions" % ("AP CSP" if g.endswith("principles") else "AP CSA", title)
    elif g == "fundamentals-of-computer-science":
        s = "Fundamentals of Computer Science (TEKS): %s Worksheets" % title
    else:
        s = "%s Technology Applications (TEKS): %s Worksheets" % (label(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    if g.startswith("ap-") or g == "fundamentals-of-computer-science":
        return "Free Texas %s practice on %s: %s. 100 questions with answers and explanations, plus a printable worksheet (TEKS §%s)." % (label(g), sh, what, SEC[g])
    return "Free Texas %s technology applications and computer science worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (TEKS %s)." % (
        label(g), sh, what, code.split(",")[0])


def std_tail(g):
    if g in ("kindergarten",) or g.startswith("grade-"):
        return " (summary of the Texas Essential Knowledge and Skills for Technology Applications, %s, 19 TAC §%s, adopted 2022)" % (label(g), SEC[g])
    if g == "ap-computer-science-principles":
        return " (summary of the Texas Essential Knowledge and Skills for AP Computer Science Principles, 19 TAC §127.772, and the College Board course framework; code uses the AP CSP exam reference sheet)"
    if g == "ap-computer-science-a":
        return " (summary of the Texas Essential Knowledge and Skills for AP Computer Science A, 19 TAC §127.771, and the College Board course framework; code is in Java)"
    return " (summary of the Texas Essential Knowledge and Skills for Fundamentals of Computer Science, 19 TAC §127.788, adopted 2022; code is in Python)"


def domain(d, g):
    if g in ("ap-computer-science-principles", "ap-computer-science-a"):
        return us_cs.DOM[d]
    if g == "fundamentals-of-computer-science":
        return HS_DOM[d]
    return STRAND[d][1]


FIX = [(r"\bCSTA\b", "TEKS"), (r"\bCSTA level 3A\b", "Fundamentals of Computer Science")]


def fix(s):
    s = us_cs.fix(s)
    for a, b in FIX:
        s = re.sub(a, b, s)
    return s


CFG = dict(us_cs.CFG, country="us-tx", url=url, label=label, seo=seo, meta=meta, std_tail=std_tail, domain=domain, fix=fix)


def units(g):
    src = SRC.get(g, g)
    out = []
    for u, code, std, y in us_cs.units(src):
        u = copy.copy(u)
        if g in ("kindergarten",) or g.startswith("grade-"):
            k = strand(u["slug"], u["dom"])
            nums, _, summ = STRAND[k]
            code = ", ".join("%s.%d" % (gnum(g), n) for n in nums)
            std = summ
            u["dom"] = k
        elif g == "fundamentals-of-computer-science":
            code = "TEKS §127.788 (%s)" % HS_DOM[u["dom"]]
            std = HS_SUM[u["dom"]]
        else:
            code = "TEKS §%s; %s" % (SEC[g], code)
        out.append((u, code, std, y))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    for i, (u, code, std, y) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 175000 + 1000 * order(g) + sort, us_cs.level(SRC.get(g, g), y))


if __name__ == "__main__":
    main()
