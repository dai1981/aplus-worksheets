# -*- coding: utf-8 -*-
"""Adds the Indiana ILEARN practice (us/ilearn) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'ilearn': ('ILEARN', 22, 'Indiana ILEARN practice: 1000 test-style questions for each topic of ILEARN ELA and Math (Grades 3–8), Science (Grades 4 and 6), Social Studies (Grade 5) and the Biology and U.S. Government end-of-course assessments, with every answer explained.'),
}
S = 'ilearn'
G = [('ilearn', 'grade-3-ela', 'Grade 3 ELA', 'ILEARN Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-4-ela', 'Grade 4 ELA', 'ILEARN Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-5-ela', 'Grade 5 ELA', 'ILEARN Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-6-ela', 'Grade 6 ELA', 'ILEARN Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-7-ela', 'Grade 7 ELA', 'ILEARN Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-8-ela', 'Grade 8 ELA', 'ILEARN Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ilearn', 'grade-3-math', 'Grade 3 Math', 'ILEARN Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-4-math', 'Grade 4 Math', 'ILEARN Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-5-math', 'Grade 5 Math', 'ILEARN Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-6-math', 'Grade 6 Math', 'ILEARN Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-7-math', 'Grade 7 Math', 'ILEARN Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-8-math', 'Grade 8 Math', 'ILEARN Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ilearn', 'grade-4-science', 'Grade 4 Science', 'ILEARN Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('ilearn', 'grade-6-science', 'Grade 6 Science', 'ILEARN Grade 6 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('ilearn', 'grade-5-social-studies', 'Grade 5 Social Studies', 'ILEARN Grade 5 Social Studies practice: Native Americans, exploration, the colonies, the Revolution and the Constitution. Each topic has 1000 questions.'), ('ilearn', 'biology', 'Biology', 'ILEARN Biology practice: cells, heredity, evolution and ecology. Each topic has 1000 questions.'), ('ilearn', 'us-government', 'U.S. Government', 'ILEARN U.S. Government practice: foundations, functions of government, citizens and political processes. Each topic has 1000 questions.')]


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
    print("catalog: us ilearn", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
