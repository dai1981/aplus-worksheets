# -*- coding: utf-8 -*-
"""Adds the Wisconsin Forward Exam practice (us/wisconsin-forward) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'wisconsin-forward': ('Wisconsin Forward', 28, 'Wisconsin Forward Exam practice: 1000 test-style questions for each topic of the Forward Exam (ELA and Math Grades 3–8, Science Grades 4 and 8, Social Studies Grades 8 and 10), with every answer explained.'),
}
S = 'wisconsin-forward'
G = [('wisconsin-forward', 'grade-3-ela', 'Grade 3 ELA', 'Forward Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-4-ela', 'Grade 4 ELA', 'Forward Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-5-ela', 'Grade 5 ELA', 'Forward Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-6-ela', 'Grade 6 ELA', 'Forward Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-7-ela', 'Grade 7 ELA', 'Forward Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-8-ela', 'Grade 8 ELA', 'Forward Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-3-math', 'Grade 3 Math', 'Forward Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-4-math', 'Grade 4 Math', 'Forward Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-5-math', 'Grade 5 Math', 'Forward Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-6-math', 'Grade 6 Math', 'Forward Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-7-math', 'Grade 7 Math', 'Forward Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-8-math', 'Grade 8 Math', 'Forward Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('wisconsin-forward', 'grade-4-science', 'Grade 4 Science', 'Forward Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-8-science', 'Grade 8 Science', 'Forward Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-8-social-studies', 'Grade 8 Social Studies', 'Forward Grade 8 Social Studies practice: history, government and civics. Each topic has 1000 questions.'), ('wisconsin-forward', 'grade-10-social-studies', 'Grade 10 Social Studies', 'Forward Grade 10 Social Studies practice: history, government and civics. Each topic has 1000 questions.')]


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
    print("catalog: us wisconsin-forward", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
