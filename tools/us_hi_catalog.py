# -*- coding: utf-8 -*-
"""Adds the Hawaii HSA practice (us/hsa) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'hsa': ('Hawaii HSA', 47, 'Hawaii HSA practice: 1000 test-style questions for each topic of the Hawaii Statewide Assessment (ELA and Math Grades 3–8 and 11, Science Grades 5 and 8, Biology 1), with every answer explained.'),
}
S = 'hsa'
G = [('hsa', 'grade-3-ela', 'Grade 3 ELA', 'Hawaii Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-4-ela', 'Grade 4 ELA', 'Hawaii Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-5-ela', 'Grade 5 ELA', 'Hawaii Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-6-ela', 'Grade 6 ELA', 'Hawaii Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-7-ela', 'Grade 7 ELA', 'Hawaii Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-8-ela', 'Grade 8 ELA', 'Hawaii Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-11-ela', 'Grade 11 ELA', 'Hawaii Grade 11 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('hsa', 'grade-3-math', 'Grade 3 Math', 'Hawaii Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-4-math', 'Grade 4 Math', 'Hawaii Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-5-math', 'Grade 5 Math', 'Hawaii Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-6-math', 'Grade 6 Math', 'Hawaii Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-7-math', 'Grade 7 Math', 'Hawaii Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-8-math', 'Grade 8 Math', 'Hawaii Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-11-math', 'Grade 11 Math', 'Hawaii Grade 11 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('hsa', 'grade-5-science', 'Grade 5 Science', 'Hawaii Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('hsa', 'grade-8-science', 'Grade 8 Science', 'Hawaii Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('hsa', 'biology', 'Biology', 'Hawaii Biology 1 practice: cells, genetics, evolution and ecology. Each topic has 1000 questions.')]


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
    print("catalog: us hsa", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
