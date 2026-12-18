# -*- coding: utf-8 -*-
"""Adds the SC READY practice (us/sc-ready) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'sc-ready': ('SC READY', 30, 'South Carolina SC READY practice: 1000 test-style questions for each topic of SC READY (ELA and Math Grades 3–8), SCPASS (Science and Social Studies) and the EOCEP end-of-course tests, with every answer explained.'),
}
S = 'sc-ready'
G = [('sc-ready', 'grade-3-ela', 'Grade 3 ELA', 'SC READY Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-4-ela', 'Grade 4 ELA', 'SC READY Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-5-ela', 'Grade 5 ELA', 'SC READY Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-6-ela', 'Grade 6 ELA', 'SC READY Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-7-ela', 'Grade 7 ELA', 'SC READY Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-8-ela', 'Grade 8 ELA', 'SC READY Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'grade-3-math', 'Grade 3 Math', 'SC READY Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-4-math', 'Grade 4 Math', 'SC READY Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-5-math', 'Grade 5 Math', 'SC READY Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-6-math', 'Grade 6 Math', 'SC READY Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-7-math', 'Grade 7 Math', 'SC READY Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-8-math', 'Grade 8 Math', 'SC READY Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'grade-4-science', 'Grade 4 Science', 'SCPASS Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('sc-ready', 'grade-6-science', 'Grade 6 Science', 'SCPASS Grade 6 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('sc-ready', 'grade-5-social-studies', 'Grade 5 Social Studies', 'SCPASS Grade 5 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('sc-ready', 'grade-7-social-studies', 'Grade 7 Social Studies', 'SCPASS Grade 7 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('sc-ready', 'algebra-1', 'Algebra 1', 'EOCEP Algebra 1 practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('sc-ready', 'english-2', 'English 2', 'EOCEP English 2 practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sc-ready', 'biology-1', 'Biology 1', 'EOCEP Biology 1 practice: cells, heredity, evolution and ecosystems. Each topic has 1000 questions.'), ('sc-ready', 'us-history-and-the-constitution', 'U.S. History and Constitution', 'EOCEP U.S. History and Constitution practice: key events, people, documents and causes. Each topic has 1000 questions.')]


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
    print("catalog: us sc-ready", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
