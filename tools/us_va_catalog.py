# -*- coding: utf-8 -*-
"""Adds the Virginia State Test practice (us/virginia-sol) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "virginia-sol": ("Virginia SOL", 16, "Virginia SOL practice: 1000 test-style questions for each topic of the Standards of Learning tests "
                                         "(Reading and Math Grades 3–8, Science Grades 5 and 8) and the end-of-course tests, with every answer explained."),
}
S = "virginia-sol"
G = [(S, "grade-%d-reading" % g, "Grade %d Reading" % g, "Virginia SOL Grade %d Reading practice: word analysis, fiction and nonfiction. Each topic has 1000 questions." % g) for g in range(3, 9)]
G += [(S, "grade-%d-math" % g, "Grade %d Math" % g, "Virginia SOL Grade %d Math practice by reporting category. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [(S, "grade-5-science", "Grade 5 Science", "Virginia SOL Grade 5 Science practice: force, motion, energy and matter, earth and space, living systems."),
      (S, "grade-8-science", "Grade 8 Science", "Virginia SOL Grade 8 Science practice: physical, earth and life science."),
      (S, "algebra-i", "Algebra I", "Virginia SOL Algebra I practice: expressions, equations, functions and statistics."),
      (S, "geometry", "Geometry", "Virginia SOL Geometry practice: reasoning, triangles, polygons and circles, three-dimensional figures."),
      (S, "algebra-ii", "Algebra II", "Virginia SOL Algebra II practice: complex numbers, polynomial, rational, exponential and logarithmic functions."),
      (S, "eoc-reading", "EOC Reading", "Virginia SOL end-of-course Reading practice: vocabulary, fiction and nonfiction."),
      (S, "earth-science", "Earth Science", "Virginia SOL Earth Science practice: astronomy, earth materials, oceans, weather and resources."),
      (S, "biology", "Biology", "Virginia SOL Biology practice: cells, life processes, genetics, evolution and ecosystems."),
      (S, "chemistry", "Chemistry", "Virginia SOL Chemistry practice: atomic structure, formulas and reactions, molar relationships and phases of matter."),
      (S, "virginia-and-us-history", "Virginia and US History", "Virginia SOL Virginia and United States History practice from colonization to the present."),
      (S, "world-history-ii", "World History II", "Virginia SOL World History and Geography II practice from 1500 to the present.")]


def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "us" and s["slug"] in SUBJ)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "us" and g.get("subject") in SUBJ)]
    n = 0
    for subj, (name, sort, intro) in SUBJ.items():
        have = [g for g in G if g[0] == subj and os.path.isdir(os.path.join(ROOT, "content", "us", subj, g[1]))]
        if not have:
            continue
        c["subjects"].append({"country": "us", "slug": subj, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate([g for g in G if g[0] == subj], 1):
            if g in have:
                c["grades"].append({"country": "us", "subject": subj, "slug": g[1], "name": g[2], "intro": g[3], "sort": i})
                n += 1
    print("catalog: us virginia-sol", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
