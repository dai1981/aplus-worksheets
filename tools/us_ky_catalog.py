# -*- coding: utf-8 -*-
"""Adds the KSA practice (us/ksa) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'ksa': ('KSA', 33, 'Kentucky KSA practice: 1000 test-style questions for each topic of the Kentucky Summative Assessment (Reading and Math Grades 3–8 and 10, Science and Social Studies), with every answer explained.'),
}
S = 'ksa'
G = [('ksa', 'grade-3-reading', 'Grade 3 Reading', 'KSA Grade 3 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-4-reading', 'Grade 4 Reading', 'KSA Grade 4 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-5-reading', 'Grade 5 Reading', 'KSA Grade 5 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-6-reading', 'Grade 6 Reading', 'KSA Grade 6 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-7-reading', 'Grade 7 Reading', 'KSA Grade 7 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-8-reading', 'Grade 8 Reading', 'KSA Grade 8 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-10-reading', 'Grade 10 Reading', 'KSA Grade 10 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('ksa', 'grade-3-math', 'Grade 3 Math', 'KSA Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-4-math', 'Grade 4 Math', 'KSA Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-5-math', 'Grade 5 Math', 'KSA Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-6-math', 'Grade 6 Math', 'KSA Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-7-math', 'Grade 7 Math', 'KSA Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-8-math', 'Grade 8 Math', 'KSA Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-10-math', 'Grade 10 Math', 'KSA Grade 10 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('ksa', 'grade-4-science', 'Grade 4 Science', 'KSA Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('ksa', 'grade-7-science', 'Grade 7 Science', 'KSA Grade 7 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('ksa', 'grade-11-science', 'Grade 11 Science', 'KSA Grade 11 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('ksa', 'grade-5-social-studies', 'Grade 5 Social Studies', 'KSA Grade 5 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('ksa', 'grade-8-social-studies', 'Grade 8 Social Studies', 'KSA Grade 8 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('ksa', 'grade-11-social-studies', 'Grade 11 Social Studies', 'KSA Grade 11 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.')]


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
    print("catalog: us ksa", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
