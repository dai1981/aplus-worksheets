# -*- coding: utf-8 -*-
"""Adds the Pennsylvania PSSA and Keystone Exams practice (us/pssa, us/keystone-exams) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "pssa": ("PSSA", 11, "Pennsylvania PSSA practice: 1000 test-style questions for each reporting category of the Grades 3–8 English Language Arts "
                         "and Mathematics tests and the Grade 4 and 8 Science tests, with every answer explained."),
    "keystone-exams": ("Keystone Exams", 12, "Pennsylvania Keystone Exams practice for Algebra I, Biology and Literature: "
                                             "1000 test-style questions for each module topic, with every answer explained."),
}
G = [("pssa", "grade-%d-ela" % g, "Grade %d ELA" % g,
      "PSSA Grade %d ELA practice: reading literature and informational text, vocabulary and conventions. Each topic has 1000 questions." % g)
     for g in range(3, 9)]
G += [("pssa", "grade-%d-math" % g, "Grade %d Math" % g,
       "PSSA Grade %d Math practice by reporting category. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [("pssa", "grade-4-science", "Grade 4 Science", "PSSA Grade 4 Science practice: physical, life, and earth and space sciences."),
      ("pssa", "grade-8-science", "Grade 8 Science", "PSSA Grade 8 Science practice: physical, life, and earth and space sciences."),
      ("keystone-exams", "algebra-i", "Algebra I", "Keystone Algebra I practice: operations, linear equations and inequalities, linear functions and data."),
      ("keystone-exams", "biology", "Biology", "Keystone Biology practice: cells and cell processes, and continuity and unity of life."),
      ("keystone-exams", "literature", "Literature", "Keystone Literature practice: fiction and nonfiction passages, literary analysis and vocabulary.")]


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
    print("catalog: us pssa / keystone-exams", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
