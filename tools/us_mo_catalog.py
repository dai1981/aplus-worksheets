# -*- coding: utf-8 -*-
"""Adds the Missouri MAP practice (us/missouri-map) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'missouri-map': ('Missouri MAP', 27, 'Missouri MAP practice: 1000 test-style questions for each topic of the Missouri Assessment Program (ELA and Math Grades 3–8, Science Grades 5 and 8, and the end-of-course assessments), with every answer explained.'),
}
S = 'missouri-map'
G = [('missouri-map', 'grade-3-ela', 'Grade 3 ELA', 'Missouri MAP Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-4-ela', 'Grade 4 ELA', 'Missouri MAP Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-5-ela', 'Grade 5 ELA', 'Missouri MAP Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-6-ela', 'Grade 6 ELA', 'Missouri MAP Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-7-ela', 'Grade 7 ELA', 'Missouri MAP Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-8-ela', 'Grade 8 ELA', 'Missouri MAP Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'grade-3-math', 'Grade 3 Math', 'Missouri MAP Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-4-math', 'Grade 4 Math', 'Missouri MAP Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-5-math', 'Grade 5 Math', 'Missouri MAP Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-6-math', 'Grade 6 Math', 'Missouri MAP Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-7-math', 'Grade 7 Math', 'Missouri MAP Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-8-math', 'Grade 8 Math', 'Missouri MAP Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'grade-5-science', 'Grade 5 Science', 'Missouri MAP Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('missouri-map', 'grade-8-science', 'Grade 8 Science', 'Missouri MAP Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('missouri-map', 'algebra-i', 'Algebra I', 'Missouri MAP Algebra I practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'geometry', 'Geometry', 'Missouri MAP Geometry practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'algebra-ii', 'Algebra II', 'Missouri MAP Algebra II practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('missouri-map', 'english-ii', 'English II', 'Missouri MAP English II practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('missouri-map', 'biology', 'Biology', 'Missouri MAP Biology practice: cells, heredity, evolution and ecosystems. Each topic has 1000 questions.'), ('missouri-map', 'government', 'Government', 'Missouri MAP Government practice: history, government and civics. Each topic has 1000 questions.')]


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
    print("catalog: us missouri-map", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
