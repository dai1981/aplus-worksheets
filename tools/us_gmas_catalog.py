# -*- coding: utf-8 -*-
"""Adds the Georgia Milestones practice (us/georgia-milestones) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "georgia-milestones": ("Georgia Milestones", 13, "Georgia Milestones practice: 1000 test-style questions for each topic of the End-of-Grade tests "
                                                     "(ELA and Math Grades 3–8, Science Grades 5 and 8) and the End-of-Course tests, with every answer explained."),
}
G = [("georgia-milestones", "grade-%d-ela" % g, "Grade %d ELA" % g,
      "Georgia Milestones Grade %d ELA practice: reading, vocabulary, and writing and language. Each topic has 1000 questions." % g)
     for g in range(3, 9)]
G += [("georgia-milestones", "grade-%d-math" % g, "Grade %d Math" % g,
       "Georgia Milestones Grade %d Math practice by domain. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [("georgia-milestones", "grade-5-science", "Grade 5 Science", "Georgia Milestones Grade 5 Science practice: earth, physical and life science."),
      ("georgia-milestones", "grade-8-science", "Grade 8 Science", "Georgia Milestones Grade 8 Science practice: matter, force and motion, energy, waves and electricity."),
      ("georgia-milestones", "algebra-concepts-and-connections", "Algebra: Concepts and Connections",
       "Georgia Milestones EOC Algebra practice: equations, functions, quadratics, exponentials and data."),
      ("georgia-milestones", "american-literature-and-composition", "American Literature and Composition",
       "Georgia Milestones EOC American Literature practice: literary and informational texts, vocabulary, writing and language."),
      ("georgia-milestones", "biology", "Biology", "Georgia Milestones EOC Biology practice: cells, organisms, genetics, ecology and evolution."),
      ("georgia-milestones", "us-history", "United States History",
       "Georgia Milestones EOC United States History practice from colonization to the modern era.")]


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
    print("catalog: us georgia-milestones", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
