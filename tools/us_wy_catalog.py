# -*- coding: utf-8 -*-
"""Adds the WY-TOPP practice (us/wy-topp) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'wy-topp': ('WY-TOPP', 56, 'WY-TOPP practice: 1000 test-style questions for each topic of the Wyoming Test of Proficiency and Progress (ELA and Math Grades 3–10, Science Grades 4, 8 and 10).'),
}
S = 'wy-topp'
G = [('wy-topp', 'grade-3-ela', 'Grade 3 ELA', 'Wyoming Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-4-ela', 'Grade 4 ELA', 'Wyoming Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-5-ela', 'Grade 5 ELA', 'Wyoming Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-6-ela', 'Grade 6 ELA', 'Wyoming Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-7-ela', 'Grade 7 ELA', 'Wyoming Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-8-ela', 'Grade 8 ELA', 'Wyoming Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-9-ela', 'Grade 9 ELA', 'Wyoming Grade 9 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-10-ela', 'Grade 10 ELA', 'Wyoming Grade 10 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('wy-topp', 'grade-3-math', 'Grade 3 Math', 'Wyoming Grade 3 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-4-math', 'Grade 4 Math', 'Wyoming Grade 4 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-5-math', 'Grade 5 Math', 'Wyoming Grade 5 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-6-math', 'Grade 6 Math', 'Wyoming Grade 6 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-7-math', 'Grade 7 Math', 'Wyoming Grade 7 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-8-math', 'Grade 8 Math', 'Wyoming Grade 8 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-9-math', 'Grade 9 Math', 'Wyoming Grade 9 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-10-math', 'Grade 10 Math', 'Wyoming Grade 10 Math practice: every reporting category. Each topic has 1000 questions.'), ('wy-topp', 'grade-4-science', 'Grade 4 Science', 'Wyoming Grade 4 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('wy-topp', 'grade-8-science', 'Grade 8 Science', 'Wyoming Grade 8 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('wy-topp', 'grade-10-science', 'Grade 10 Science', 'Wyoming Grade 10 Science practice: physical, life and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us wy-topp", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
