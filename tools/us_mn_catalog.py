# -*- coding: utf-8 -*-
"""Adds the Minnesota MCA practice (us/mca) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'mca': ('MCA', 29, 'Minnesota MCA practice: 1000 test-style questions for each topic of the Minnesota Comprehensive Assessments (Reading and Math Grades 3–8, Grade 10 Reading, Grade 11 Math, and Science), with every answer explained.'),
}
S = 'mca'
G = [('mca', 'grade-3-reading', 'Grade 3 Reading', 'MCA Grade 3 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-4-reading', 'Grade 4 Reading', 'MCA Grade 4 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-5-reading', 'Grade 5 Reading', 'MCA Grade 5 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-6-reading', 'Grade 6 Reading', 'MCA Grade 6 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-7-reading', 'Grade 7 Reading', 'MCA Grade 7 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-8-reading', 'Grade 8 Reading', 'MCA Grade 8 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-10-reading', 'Grade 10 Reading', 'MCA Grade 10 Reading practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mca', 'grade-3-math', 'Grade 3 Math', 'MCA Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-4-math', 'Grade 4 Math', 'MCA Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-5-math', 'Grade 5 Math', 'MCA Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-6-math', 'Grade 6 Math', 'MCA Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-7-math', 'Grade 7 Math', 'MCA Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-8-math', 'Grade 8 Math', 'MCA Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-11-math', 'Grade 11 Math', 'MCA Grade 11 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mca', 'grade-5-science', 'Grade 5 Science', 'MCA Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('mca', 'grade-8-science', 'Grade 8 Science', 'MCA Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('mca', 'high-school-science', 'High School Science', 'MCA High School Science practice: physical, life, and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us mca", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
