# -*- coding: utf-8 -*-
"""Adds the Maryland MCAP and MISA practice (us/mcap) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'mcap': ('MCAP', 26, 'Maryland MCAP and MISA practice: 1000 test-style questions for each topic of the Maryland Comprehensive Assessment Program (ELA and Math Grades 3–8, Grade 10 ELA, Algebra I, Geometry, Algebra II, Social Studies) and the Maryland Integrated Science Assessment, with every answer explained.'),
}
S = 'mcap'
G = [('mcap', 'grade-3-ela', 'Grade 3 ELA', 'MCAP Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-4-ela', 'Grade 4 ELA', 'MCAP Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-5-ela', 'Grade 5 ELA', 'MCAP Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-6-ela', 'Grade 6 ELA', 'MCAP Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-7-ela', 'Grade 7 ELA', 'MCAP Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-8-ela', 'Grade 8 ELA', 'MCAP Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-10-ela', 'Grade 10 ELA', 'MCAP Grade 10 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('mcap', 'grade-3-math', 'Grade 3 Math', 'MCAP Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-4-math', 'Grade 4 Math', 'MCAP Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-5-math', 'Grade 5 Math', 'MCAP Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-6-math', 'Grade 6 Math', 'MCAP Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-7-math', 'Grade 7 Math', 'MCAP Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-8-math', 'Grade 8 Math', 'MCAP Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'algebra-i', 'Algebra I', 'MCAP Algebra I practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'geometry', 'Geometry', 'MCAP Geometry practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'algebra-ii', 'Algebra II', 'MCAP Algebra II practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('mcap', 'grade-5-science', 'Grade 5 Science', 'MISA Grade 5 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('mcap', 'grade-8-science', 'Grade 8 Science', 'MISA Grade 8 Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('mcap', 'high-school-science', 'High School Science', 'MISA High School Science practice: physical, life, and earth and space science. Each topic has 1000 questions.'), ('mcap', 'grade-8-social-studies', 'Grade 8 Social Studies', 'MCAP Grade 8 Social Studies practice: history, government and civics. Each topic has 1000 questions.'), ('mcap', 'government', 'Government', 'MCAP Government practice: history, government and civics. Each topic has 1000 questions.')]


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
    print("catalog: us mcap", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
