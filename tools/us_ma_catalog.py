# -*- coding: utf-8 -*-
"""Adds the Massachusetts MCAS practice (us/mcas) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'mcas': ('MCAS', 20, 'MCAS practice: 1000 test-style questions for each topic of the Massachusetts Comprehensive Assessment System (ELA and Math Grades 3–8 and 10, Science Grades 5 and 8, Biology and Introductory Physics), with every answer explained.'),
}
S = 'mcas'
G = [('mcas', 'grade-3-ela', 'Grade 3 ELA', 'MCAS Grade 3 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-4-ela', 'Grade 4 ELA', 'MCAS Grade 4 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-5-ela', 'Grade 5 ELA', 'MCAS Grade 5 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-6-ela', 'Grade 6 ELA', 'MCAS Grade 6 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-7-ela', 'Grade 7 ELA', 'MCAS Grade 7 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-8-ela', 'Grade 8 ELA', 'MCAS Grade 8 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-10-ela', 'Grade 10 ELA', 'MCAS Grade 10 ELA practice: reading, language and writing. Each topic has 1000 questions.'), ('mcas', 'grade-3-math', 'Grade 3 Math', 'MCAS Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-4-math', 'Grade 4 Math', 'MCAS Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-5-math', 'Grade 5 Math', 'MCAS Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-6-math', 'Grade 6 Math', 'MCAS Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-7-math', 'Grade 7 Math', 'MCAS Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-8-math', 'Grade 8 Math', 'MCAS Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-10-math', 'Grade 10 Math', 'MCAS Grade 10 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcas', 'grade-5-science', 'Grade 5 Science', 'MCAS Grade 5 Science and Technology/Engineering practice: physical, life, and earth and space science.'), ('mcas', 'grade-8-science', 'Grade 8 Science', 'MCAS Grade 8 Science and Technology/Engineering practice: physical, life, and earth and space science.'), ('mcas', 'biology', 'Biology', 'MCAS Biology practice: cells, heredity, evolution and ecology.'), ('mcas', 'introductory-physics', 'Introductory Physics', 'MCAS Introductory Physics practice: motion and forces, energy and waves.')]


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
    print("catalog: us mcas", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
