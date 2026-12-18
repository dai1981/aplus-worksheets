# -*- coding: utf-8 -*-
"""Adds the ISAT practice (us/isat) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'isat': ('ISAT', 45, 'Idaho ISAT practice: 1000 test-style questions for each topic of the Idaho Standards Achievement Test (ELA and Math Grades 3–8 and 10, Science), with every answer explained.'),
}
S = 'isat'
G = [('isat', 'grade-3-ela', 'Grade 3 ELA', 'ISAT Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-4-ela', 'Grade 4 ELA', 'ISAT Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-5-ela', 'Grade 5 ELA', 'ISAT Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-6-ela', 'Grade 6 ELA', 'ISAT Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-7-ela', 'Grade 7 ELA', 'ISAT Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-8-ela', 'Grade 8 ELA', 'ISAT Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-10-ela', 'Grade 10 ELA', 'ISAT Grade 10 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('isat', 'grade-3-math', 'Grade 3 Math', 'ISAT Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-4-math', 'Grade 4 Math', 'ISAT Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-5-math', 'Grade 5 Math', 'ISAT Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-6-math', 'Grade 6 Math', 'ISAT Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-7-math', 'Grade 7 Math', 'ISAT Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-8-math', 'Grade 8 Math', 'ISAT Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-10-math', 'Grade 10 Math', 'ISAT Grade 10 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('isat', 'grade-5-science', 'Grade 5 Science', 'ISAT Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('isat', 'grade-8-science', 'Grade 8 Science', 'ISAT Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('isat', 'grade-11-science', 'Grade 11 Science', 'ISAT Grade 11 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us isat", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
