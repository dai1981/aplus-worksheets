# -*- coding: utf-8 -*-
"""Adds the New Jersey NJSLA practice (us/njsla) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'njsla': ('NJSLA', 18, 'NJSLA practice: 1000 test-style questions for each topic of the New Jersey Student Learning Assessments (ELA Grades 3–9, Math Grades 3–8, Algebra I, Geometry, Algebra II and Science Grades 5, 8 and 11), with every answer explained.'),
}
S = 'njsla'
G = [('njsla', 'grade-3-ela', 'Grade 3 ELA', 'NJSLA Grade 3 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-4-ela', 'Grade 4 ELA', 'NJSLA Grade 4 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-5-ela', 'Grade 5 ELA', 'NJSLA Grade 5 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-6-ela', 'Grade 6 ELA', 'NJSLA Grade 6 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-7-ela', 'Grade 7 ELA', 'NJSLA Grade 7 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-8-ela', 'Grade 8 ELA', 'NJSLA Grade 8 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-9-ela', 'Grade 9 ELA', 'NJSLA Grade 9 ELA practice: reading literature, informational text, vocabulary, writing and language. Each topic has 1000 questions.'), ('njsla', 'grade-3-math', 'Grade 3 Math', 'NJSLA Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'grade-4-math', 'Grade 4 Math', 'NJSLA Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'grade-5-math', 'Grade 5 Math', 'NJSLA Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'grade-6-math', 'Grade 6 Math', 'NJSLA Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'grade-7-math', 'Grade 7 Math', 'NJSLA Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'grade-8-math', 'Grade 8 Math', 'NJSLA Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('njsla', 'algebra-i', 'Algebra I', 'NJSLA Algebra I practice: equations, functions, quadratics and statistics.'), ('njsla', 'geometry', 'Geometry', 'NJSLA Geometry practice: congruence, similarity, trigonometry, circles and measurement.'), ('njsla', 'algebra-ii', 'Algebra II', 'NJSLA Algebra II practice: polynomials, exponential and logarithmic functions, trigonometry and statistics.'), ('njsla', 'grade-5-science', 'Grade 5 Science', 'NJSLA Science Grade 5 practice: physical, life, and earth and space science.'), ('njsla', 'grade-8-science', 'Grade 8 Science', 'NJSLA Science Grade 8 practice: physical, life, and earth and space science.'), ('njsla', 'grade-11-science', 'Grade 11 Science', 'NJSLA Science Grade 11 practice: physical, life, and earth and space science.')]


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
    print("catalog: us njsla", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
