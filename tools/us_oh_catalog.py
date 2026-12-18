# -*- coding: utf-8 -*-
"""Adds the Ohio State Test practice (us/ohio-state-tests) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "ohio-state-tests": ("Ohio State Tests", 15, "Ohio’s State Tests practice: 1000 test-style questions for each topic of the ELA and Math tests (Grades 3–8), "
                                                 "Science (Grades 5 and 8) and the end-of-course tests, with every answer explained."),
}
S = "ohio-state-tests"
G = [(S, "grade-%d-ela" % g, "Grade %d ELA" % g, "Ohio State Test Grade %d ELA practice: literary and informational text, vocabulary and writing. Each topic has 1000 questions." % g) for g in range(3, 9)]
G += [(S, "grade-%d-math" % g, "Grade %d Math" % g, "Ohio State Test Grade %d Math practice by domain. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [(S, "grade-5-science", "Grade 5 Science", "Ohio State Test Grade 5 Science practice: earth and space, physical and life science."),
      (S, "grade-8-science", "Grade 8 Science", "Ohio State Test Grade 8 Science practice: earth and space, physical and life science."),
      (S, "algebra-i", "Algebra I", "Ohio end-of-course Algebra I practice: equations, functions, quadratics, exponentials and data."),
      (S, "geometry", "Geometry", "Ohio end-of-course Geometry practice: congruence, similarity, trigonometry, circles and measurement."),
      (S, "ela-ii", "ELA II", "Ohio end-of-course English Language Arts II practice: literary and informational texts and writing."),
      (S, "biology", "Biology", "Ohio end-of-course Biology practice: cells, heredity, evolution and interdependence."),
      (S, "american-history", "American History", "Ohio end-of-course American History practice from 1877 to the present."),
      (S, "american-government", "American Government", "Ohio end-of-course American Government practice: the Constitution, the federal government and civic participation.")]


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
    print("catalog: us ohio-state-tests", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
