# -*- coding: utf-8 -*-
"""Adds the DC CAPE practice (us/dc-cape) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'dc-cape': ('DC CAPE', 58, 'DC CAPE practice: 1000 test-style questions for each topic of the DC Comprehensive Assessment of Readiness for Excellence (ELA and Math Grades 3–8, English II, Algebra I and Geometry) and the DC Science Assessment (Grades 5 and 8, Biology).'),
}
S = 'dc-cape'
G = [('dc-cape', 'grade-3-ela', 'Grade 3 ELA', 'DC Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-4-ela', 'Grade 4 ELA', 'DC Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-5-ela', 'Grade 5 ELA', 'DC Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-6-ela', 'Grade 6 ELA', 'DC Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-7-ela', 'Grade 7 ELA', 'DC Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-8-ela', 'Grade 8 ELA', 'DC Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'grade-3-math', 'Grade 3 Math', 'DC Grade 3 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-4-math', 'Grade 4 Math', 'DC Grade 4 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-5-math', 'Grade 5 Math', 'DC Grade 5 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-6-math', 'Grade 6 Math', 'DC Grade 6 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-7-math', 'Grade 7 Math', 'DC Grade 7 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-8-math', 'Grade 8 Math', 'DC Grade 8 Math practice: every reporting category. Each topic has 1000 questions.'), ('dc-cape', 'grade-5-science', 'Grade 5 Science', 'DC Grade 5 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('dc-cape', 'grade-8-science', 'Grade 8 Science', 'DC Grade 8 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('dc-cape', 'english-ii', 'English II', 'DC English II practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('dc-cape', 'algebra-i', 'Algebra I', 'DC Algebra I practice: equations, functions and data. Each topic has 1000 questions.'), ('dc-cape', 'geometry', 'Geometry', 'DC Geometry practice: congruence, similarity, trigonometry and circles. Each topic has 1000 questions.'), ('dc-cape', 'biology', 'Biology', 'DC Biology practice: cells, genetics, evolution and ecology. Each topic has 1000 questions.')]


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
    print("catalog: us dc-cape", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
