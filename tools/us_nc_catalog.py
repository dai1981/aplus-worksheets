# -*- coding: utf-8 -*-
"""Adds the North Carolina EOG / EOC practice (us/nc-eog-eoc) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "nc-eog-eoc": ("NC EOG / EOC", 14, "North Carolina EOG and EOC practice: 1000 test-style questions for each topic of the End-of-Grade tests "
                                        "(Reading and Math Grades 3–8, Science Grades 5 and 8) and the End-of-Course tests, with every answer explained."),
}
G = [("nc-eog-eoc", "grade-%d-reading" % g, "Grade %d Reading" % g,
      "NC EOG Grade %d Reading practice: literature, informational text and language. Each topic has 1000 questions." % g) for g in range(3, 9)]
G += [("nc-eog-eoc", "grade-%d-math" % g, "Grade %d Math" % g,
       "NC EOG Grade %d Math practice by domain. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [("nc-eog-eoc", "grade-5-science", "Grade 5 Science", "NC EOG Grade 5 Science practice: forces, matter, energy, earth systems and ecosystems."),
      ("nc-eog-eoc", "grade-8-science", "Grade 8 Science", "NC EOG Grade 8 Science practice: matter and energy, earth systems, and living organisms."),
      ("nc-eog-eoc", "nc-math-1", "NC Math 1", "NC EOC Math 1 practice: equations, functions, quadratics, exponentials and data."),
      ("nc-eog-eoc", "nc-math-3", "NC Math 3", "NC EOC Math 3 practice: polynomial, rational, exponential, logarithmic and trigonometric functions."),
      ("nc-eog-eoc", "english-ii", "English II", "NC EOC English II practice: literary and informational texts, vocabulary and language."),
      ("nc-eog-eoc", "biology", "Biology", "NC EOC Biology practice: cells, energy, molecular biology, genetics, evolution and ecosystems.")]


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
    print("catalog: us nc-eog-eoc", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
