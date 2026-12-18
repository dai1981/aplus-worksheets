# -*- coding: utf-8 -*-
"""Adds the DeSSA practice (us/dessa) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'dessa': ('DeSSA', 46, 'DeSSA practice: 1000 test-style questions for each topic of the Delaware System of Student Assessments (ELA and Math Grades 3–8, Science Grades 5, 8 and 11), with every answer explained.'),
}
S = 'dessa'
G = [('dessa', 'grade-3-ela', 'Grade 3 ELA', 'Delaware Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-4-ela', 'Grade 4 ELA', 'Delaware Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-5-ela', 'Grade 5 ELA', 'Delaware Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-6-ela', 'Grade 6 ELA', 'Delaware Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-7-ela', 'Grade 7 ELA', 'Delaware Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-8-ela', 'Grade 8 ELA', 'Delaware Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dessa', 'grade-3-math', 'Grade 3 Math', 'Delaware Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-4-math', 'Grade 4 Math', 'Delaware Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-5-math', 'Grade 5 Math', 'Delaware Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-6-math', 'Grade 6 Math', 'Delaware Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-7-math', 'Grade 7 Math', 'Delaware Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-8-math', 'Grade 8 Math', 'Delaware Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('dessa', 'grade-5-science', 'Grade 5 Science', 'Delaware Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('dessa', 'grade-8-science', 'Grade 8 Science', 'Delaware Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('dessa', 'grade-11-science', 'Grade 11 Science', 'Delaware Grade 11 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us dessa", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
