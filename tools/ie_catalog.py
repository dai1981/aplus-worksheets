# -*- coding: utf-8 -*-
"""Ireland: catalog.json の国・教科・学年を content/ie から作り直す（教科を足したら実行）。  python3 tools/ie_catalog.py"""
import glob
import json
import os
import ie_common as I

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COUNTRY = {"code": "ie", "name": "Ireland", "lang": "en", "hreflang": "en-ie", "paper": "a4", "standard": "NCCA curriculum",
           "intro": "Free printable maths worksheets with answers and online practice for Irish primary and post-primary schools, following the Primary Mathematics Curriculum, the Junior Cycle and the Leaving Certificate. Short lessons, 100 practice questions per topic and answer keys.",
           "sort": 34}
SUBJ = {"maths": ("Maths", 1, "Maths worksheets with answers from Senior Infants to 6th Year: for every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet. Following the Primary Mathematics Curriculum (NCCA, 2023), the Junior Cycle Mathematics specification and the Leaving Certificate Mathematics syllabus."),
        "english": ("English", 2, "English worksheets with answers from Senior Infants to 5th Year: grammar, punctuation, spelling, vocabulary, reading and writing. For every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet, following the Primary Language Curriculum and the Junior Cycle English specification."),
        "science": ("Science", 3, "Science worksheets with answers from Senior Infants to 6th Year: living things, materials, energy and forces, Earth and space, and the Leaving Certificate Biology, Chemistry and Physics. For every topic a short lesson, 100 practice questions and a printable A4 worksheet."),
        "computing": ("Computer Science", 4, "Computer Science worksheets with answers from 1st Year to 6th Year: algorithms, programming in Python, data representation, computer systems, networks and the Leaving Certificate Computer Science. For every topic a short lesson, 100 practice questions and a printable A4 worksheet.")}
SUBJ_WORD = {"maths": "maths", "english": "English", "science": "science", "computing": "computer science"}
LEVEL_S = {"english": {"P": "Primary Language Curriculum", "J": "Junior Cycle English specification", "S": "Leaving Certificate English syllabus"},
           "science": {"P": "Primary Science Curriculum", "J": "Junior Cycle Science specification", "S": "Leaving Certificate science syllabuses"},
           "computing": {"P": "Primary Curriculum", "J": "Junior Cycle Coding short course", "S": "Leaving Certificate Computer Science specification"}}
LEVEL = {"P": "Primary Mathematics Curriculum", "J": "Junior Cycle Mathematics specification", "S": "Leaving Certificate Mathematics syllabus"}


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    c["countries"] = [x for x in c["countries"] if x["code"] != "ie"] + [COUNTRY]
    c["subjects"] = [x for x in c["subjects"] if x["country"] != "ie"]
    c["grades"] = [x for x in c["grades"] if x["country"] != "ie"]
    names = {v[0]: (v[1], v[2]) for v in I.GRADES.values()}
    for s, (name, sort, intro) in SUBJ.items():
        if not glob.glob(os.path.join(ROOT, "content", "ie", s, "*", "*.json")):
            continue
        c["subjects"].append({"country": "ie", "slug": s, "name": name, "intro": intro, "sort": sort})
        for g, gs in sorted(I.SORT.items(), key=lambda x: x[1]):
            fs = glob.glob(os.path.join(ROOT, "content", "ie", s, g, "*.json"))
            if not fs:
                continue
            gname, lv = names[g]
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            lvn = LEVEL_S.get(s, LEVEL)[lv]
            intro = "%s %s worksheets following the %s: %s. 100 practice questions per topic with answers, ready to print.%s" % (
                gname, SUBJ_WORD[s], lvn, ", ".join(u["short_title"] for u in us),
                " With Junior Cycle exam practice." if g == "third-year" else (" With Leaving Certificate exam practice." if g == "sixth-year" else ""))
            c["grades"].append({"country": "ie", "subject": s, "slug": g, "name": gname, "intro": intro, "sort": gs})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
