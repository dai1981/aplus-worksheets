# -*- coding: utf-8 -*-
"""New Zealand: catalog.json の国・教科・学年を content/nz から作り直す（教科を足したら実行）。  python3 tools/nz_catalog.py"""
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COUNTRY = {"code": "nz", "name": "New Zealand", "lang": "en", "hreflang": "en-nz", "paper": "a4", "standard": "The New Zealand Curriculum",
           "intro": "Free printable worksheets with answers and online practice for New Zealand schools, from Year 1 to Year 13, following the New Zealand Curriculum and NCEA. Short lessons, 100 practice questions per topic and answer keys.",
           "sort": 35}
SUBJ = {
    "maths": ("Maths", 1, "Maths worksheets with answers from Year 1 to Year 13: for every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet. Following the New Zealand Curriculum: Mathematics and Statistics (2025) and NCEA Mathematics and Statistics."),
    "english": ("English", 2, "English worksheets with answers from Year 1 to Year 13: grammar, punctuation, spelling, vocabulary, reading and writing. For every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet, following the New Zealand Curriculum: English (2025) and NCEA English."),
    "science": ("Science", 3, "Science worksheets with answers from Year 1 to Year 13: the Living World, the Material World, the Physical World, Planet Earth and Beyond, and NCEA Biology, Chemistry, Physics and Earth and Space Science. For every topic a short lesson, 100 practice questions and a printable A4 worksheet."),
    "digital-technologies": ("Digital Technologies", 4, "Digital Technologies worksheets with answers from Year 1 to Year 11: computational thinking, algorithms, programming, data representation, digital systems and staying safe online. For every topic a short lesson, 100 practice questions and a printable A4 worksheet."),
}
WORD = {"maths": "maths", "english": "English", "science": "science", "digital-technologies": "digital technologies"}


def curr(s, n):
    if n >= 11:
        return "NCEA Level %d" % (n - 10)
    ph = 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 8 else 4
    return "New Zealand Curriculum" + (" (Phase %d)" % ph if s in ("maths", "english") else "")


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    c["countries"] = [x for x in c["countries"] if x["code"] != "nz"] + [COUNTRY]
    c["subjects"] = [x for x in c["subjects"] if x["country"] != "nz"]
    c["grades"] = [x for x in c["grades"] if x["country"] != "nz"]
    for s, (name, sort, intro) in SUBJ.items():
        if not glob.glob(os.path.join(ROOT, "content", "nz", s, "*", "*.json")):
            continue
        c["subjects"].append({"country": "nz", "slug": s, "name": name, "intro": intro, "sort": sort})
        for n in range(1, 14):
            g = "year-%d" % n
            fs = glob.glob(os.path.join(ROOT, "content", "nz", s, g, "*.json"))
            if not fs:
                continue
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            gi = "Year %d %s worksheets following the %s: %s. 100 practice questions per topic with answers, ready to print.%s" % (
                n, WORD[s], curr(s, n), ", ".join(u["short_title"] for u in us),
                " With NCEA practice." if n >= 11 else "")
            c["grades"].append({"country": "nz", "subject": s, "slug": g, "name": "Year %d" % n, "intro": gi, "sort": n})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
