# -*- coding: utf-8 -*-
"""Malaysia: catalog.json の国・教科・学年を content/my から作り直す（教科を足したら実行）。  python3 tools/my_catalog.py"""
import glob
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
COUNTRY = {"code": "my", "name": "Malaysia", "lang": "en", "hreflang": "en-my", "paper": "a4", "standard": "KSSR / KSSM",
           "intro": "Free printable worksheets with answers and online practice for Malaysian schools, from Year 1 to Form 6, following KSSR, KSSM and STPM. Short lessons, 100 practice questions per topic and answer keys.",
           "sort": 36}
SUBJ = {
    "bahasa-melayu": ("Bahasa Melayu", 0, "Lembaran kerja Bahasa Melayu dengan jawapan dari Tahun 1 hingga Tingkatan 5: tatabahasa, ejaan, peribahasa, puisi, karangan dan kesusasteraan. Setiap topik ada pelajaran ringkas, 100 soalan latihan dan lembaran kerja A4, mengikut DSKP KSSR dan KSSM Bahasa Melayu."),
    "maths": ("Maths", 1, "Maths worksheets with answers from Year 1 to Form 6: for every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet. Following KSSR Mathematics, KSSM Mathematics and Additional Mathematics, and STPM Mathematics (T)."),
    "english": ("English", 2, "English worksheets with answers from Year 1 to Form 6: grammar, punctuation, spelling, vocabulary, reading and writing. For every topic a short lesson, 100 practice questions with instant feedback and a printable A4 worksheet, following KSSR and KSSM English Language and MUET."),
    "science": ("Science", 3, "Science worksheets with answers from Year 3 to Form 5: living things, materials, energy, forces and the Earth, and SPM Physics, Chemistry and Biology. For every topic a short lesson, 100 practice questions and a printable A4 worksheet, following KSSR Science and KSSM."),
    "computer-science": ("Computer Science", 4, "Computer Science worksheets with answers from Form 1 to Form 5: computational thinking, algorithms, Python programming, data representation, computer systems and networks, databases, web pages and digital citizenship. For every topic a short lesson, 100 practice questions and a printable A4 worksheet, following KSSM Asas Sains Komputer (Form 1–3) and KSSM Computer Science (Form 4–5)."),
}
WORD = {"bahasa-melayu": "Bahasa Melayu", "maths": "maths", "english": "English", "science": "science", "computer-science": "computer science"}
GRADES = ["year-%d" % i for i in range(1, 7)] + ["form-%d" % i for i in range(1, 7)]


def gname(g):
    k, n = g.split("-")
    return ("Year %s" if k == "year" else "Form %s") % n


def curr(s, g):
    k, n = g.split("-")
    n = int(n)
    if k == "year":
        return "KSSR"
    if n == 6:
        return "STPM" if s == "maths" else "MUET"
    return "KSSM" + (" (SPM)" if n >= 4 else "")


def main():
    p = os.path.join(ROOT, "content", "catalog.json")
    c = json.load(open(p))
    c["countries"] = [x for x in c["countries"] if x["code"] != "my"] + [COUNTRY]
    c["subjects"] = [x for x in c["subjects"] if x["country"] != "my"]
    c["grades"] = [x for x in c["grades"] if x["country"] != "my"]
    for s, (name, sort, intro) in SUBJ.items():
        if not glob.glob(os.path.join(ROOT, "content", "my", s, "*", "*.json")):
            continue
        c["subjects"].append({"country": "my", "slug": s, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate(GRADES, 1):
            fs = glob.glob(os.path.join(ROOT, "content", "my", s, g, "*.json"))
            if not fs:
                continue
            us = sorted((json.load(open(f)) for f in fs), key=lambda u: u["sort"])
            if s == "bahasa-melayu":
                k, n = g.split("-")
                gi = "Lembaran kerja Bahasa Melayu %s %s mengikut DSKP %s: %s. 100 soalan latihan bagi setiap topik dengan jawapan, sedia untuk dicetak." % (
                    "Tahun" if k == "year" else "Tingkatan", n, "KSSR" if k == "year" else "KSSM", ", ".join(u["short_title"] for u in us))
            else:
                gi = "%s %s worksheets following %s: %s. 100 practice questions per topic with answers, ready to print." % (
                    gname(g), WORD[s], curr(s, g), ", ".join(u["short_title"] for u in us))
            c["grades"].append({"country": "my", "subject": s, "slug": g, "name": gname(g), "intro": gi, "sort": i})
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
    import my_kpp_catalog
    my_kpp_catalog.main()


if __name__ == "__main__":
    main()
