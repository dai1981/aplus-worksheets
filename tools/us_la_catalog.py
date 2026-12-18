# -*- coding: utf-8 -*-
"""Adds the LEAP 2025 practice (us/leap) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'leap': ('LEAP 2025', 32, 'Louisiana LEAP 2025 practice: 1000 test-style questions for each topic of LEAP 2025 (ELA, Math and Science Grades 3–8, Social Studies, and the high school tests), with every answer explained.'),
}
S = 'leap'
G = [('leap', 'grade-3-ela', 'Grade 3 ELA', 'LEAP Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-4-ela', 'Grade 4 ELA', 'LEAP Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-5-ela', 'Grade 5 ELA', 'LEAP Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-6-ela', 'Grade 6 ELA', 'LEAP Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-7-ela', 'Grade 7 ELA', 'LEAP Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-8-ela', 'Grade 8 ELA', 'LEAP Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'grade-3-math', 'Grade 3 Math', 'LEAP Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-4-math', 'Grade 4 Math', 'LEAP Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-5-math', 'Grade 5 Math', 'LEAP Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-6-math', 'Grade 6 Math', 'LEAP Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-7-math', 'Grade 7 Math', 'LEAP Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-8-math', 'Grade 8 Math', 'LEAP Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'grade-3-science', 'Grade 3 Science', 'LEAP Grade 3 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-4-science', 'Grade 4 Science', 'LEAP Grade 4 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-5-science', 'Grade 5 Science', 'LEAP Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-6-science', 'Grade 6 Science', 'LEAP Grade 6 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-7-science', 'Grade 7 Science', 'LEAP Grade 7 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-8-science', 'Grade 8 Science', 'LEAP Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('leap', 'grade-6-social-studies', 'Grade 6 Social Studies', 'LEAP Grade 6 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('leap', 'grade-7-social-studies', 'Grade 7 Social Studies', 'LEAP Grade 7 Social Studies practice: key events, people, documents and causes. Each topic has 1000 questions.'), ('leap', 'algebra-i', 'Algebra I', 'LEAP Algebra I practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'geometry', 'Geometry', 'LEAP Geometry practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('leap', 'english-i', 'English I', 'LEAP English I practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'english-ii', 'English II', 'LEAP English II practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('leap', 'biology', 'Biology', 'LEAP Biology practice: cells, heredity, evolution and ecosystems. Each topic has 1000 questions.'), ('leap', 'us-history', 'U.S. History', 'LEAP U.S. History practice: key events, people, documents and causes. Each topic has 1000 questions.')]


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
    print("catalog: us leap", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
