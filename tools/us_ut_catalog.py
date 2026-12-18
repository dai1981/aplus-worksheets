# -*- coding: utf-8 -*-
"""Adds the RISE practice (us/rise) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'rise': ('RISE', 36, 'Utah RISE practice: 1000 test-style questions for each topic of the Utah RISE tests (ELA and Math Grades 3–8, Science Grades 4–8), with every answer explained.'),
}
S = 'rise'
G = [('rise', 'grade-3-ela', 'Grade 3 ELA', 'RISE Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-4-ela', 'Grade 4 ELA', 'RISE Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-5-ela', 'Grade 5 ELA', 'RISE Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-6-ela', 'Grade 6 ELA', 'RISE Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-7-ela', 'Grade 7 ELA', 'RISE Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-8-ela', 'Grade 8 ELA', 'RISE Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('rise', 'grade-3-math', 'Grade 3 Math', 'RISE Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-4-math', 'Grade 4 Math', 'RISE Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-5-math', 'Grade 5 Math', 'RISE Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-6-math', 'Grade 6 Math', 'RISE Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-7-math', 'Grade 7 Math', 'RISE Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-8-math', 'Grade 8 Math', 'RISE Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('rise', 'grade-4-science', 'Grade 4 Science', 'RISE Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('rise', 'grade-5-science', 'Grade 5 Science', 'RISE Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('rise', 'grade-6-science', 'Grade 6 Science', 'RISE Grade 6 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('rise', 'grade-7-science', 'Grade 7 Science', 'RISE Grade 7 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('rise', 'grade-8-science', 'Grade 8 Science', 'RISE Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us rise", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
