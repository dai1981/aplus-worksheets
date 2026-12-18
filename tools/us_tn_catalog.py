# -*- coding: utf-8 -*-
"""Adds the Tennessee TCAP practice (us/tcap) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'tcap': ('TCAP', 21, 'TCAP practice: 1000 test-style questions for each topic of the Tennessee Comprehensive Assessment Program (ELA, Math and Science Grades 3–8, Social Studies Grades 6–8 and the end-of-course tests), with every answer explained.'),
}
S = 'tcap'
G = [('tcap', 'grade-3-ela', 'Grade 3 ELA', 'TCAP Grade 3 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-4-ela', 'Grade 4 ELA', 'TCAP Grade 4 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-5-ela', 'Grade 5 ELA', 'TCAP Grade 5 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-6-ela', 'Grade 6 ELA', 'TCAP Grade 6 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-7-ela', 'Grade 7 ELA', 'TCAP Grade 7 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-8-ela', 'Grade 8 ELA', 'TCAP Grade 8 ELA practice: literature, informational text, vocabulary and language. Each topic has 1000 questions.'), ('tcap', 'grade-3-math', 'Grade 3 Math', 'TCAP Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-4-math', 'Grade 4 Math', 'TCAP Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-5-math', 'Grade 5 Math', 'TCAP Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-6-math', 'Grade 6 Math', 'TCAP Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-7-math', 'Grade 7 Math', 'TCAP Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-8-math', 'Grade 8 Math', 'TCAP Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('tcap', 'grade-3-science', 'Grade 3 Science', 'TCAP Grade 3 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-4-science', 'Grade 4 Science', 'TCAP Grade 4 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-5-science', 'Grade 5 Science', 'TCAP Grade 5 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-6-science', 'Grade 6 Science', 'TCAP Grade 6 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-7-science', 'Grade 7 Science', 'TCAP Grade 7 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-8-science', 'Grade 8 Science', 'TCAP Grade 8 Science practice: physical, life, and earth and space science.'), ('tcap', 'grade-6-social-studies', 'Grade 6 Social Studies', 'TCAP Grade 6 Social Studies practice: early humans and the ancient civilizations.'), ('tcap', 'grade-7-social-studies', 'Grade 7 Social Studies', 'TCAP Grade 7 Social Studies practice: the medieval world from the Islamic world to the Reformation.'), ('tcap', 'grade-8-social-studies', 'Grade 8 Social Studies', 'TCAP Grade 8 Social Studies practice: U.S. history from the colonies to Reconstruction.'), ('tcap', 'algebra-i', 'Algebra I', 'TCAP Algebra I end-of-course practice.'), ('tcap', 'geometry', 'Geometry', 'TCAP Geometry end-of-course practice.'), ('tcap', 'algebra-ii', 'Algebra II', 'TCAP Algebra II end-of-course practice.'), ('tcap', 'english-i', 'English I', 'TCAP English I end-of-course practice: literature, informational text and language.'), ('tcap', 'english-ii', 'English II', 'TCAP English II end-of-course practice: literature, informational text and language.'), ('tcap', 'biology', 'Biology', 'TCAP Biology end-of-course practice: cells, heredity, evolution and ecosystems.'), ('tcap', 'us-history', 'U.S. History', 'TCAP U.S. History end-of-course practice: Reconstruction to the present.')]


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
    print("catalog: us tcap", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
