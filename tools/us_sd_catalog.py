# -*- coding: utf-8 -*-
"""Adds the SD-SAA practice (us/sd-saa) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'sd-saa': ('SD-SAA', 55, 'SD-SAA practice: 1000 test-style questions for each topic of the South Dakota Smarter Balanced Assessment (ELA and Math Grades 3–8 and 11) and the South Dakota Science Assessment (Grades 5, 8 and 11).'),
}
S = 'sd-saa'
G = [('sd-saa', 'grade-3-ela', 'Grade 3 ELA', 'South Dakota Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-4-ela', 'Grade 4 ELA', 'South Dakota Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-5-ela', 'Grade 5 ELA', 'South Dakota Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-6-ela', 'Grade 6 ELA', 'South Dakota Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-7-ela', 'Grade 7 ELA', 'South Dakota Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-8-ela', 'Grade 8 ELA', 'South Dakota Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-11-ela', 'Grade 11 ELA', 'South Dakota Grade 11 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('sd-saa', 'grade-3-math', 'Grade 3 Math', 'South Dakota Grade 3 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-4-math', 'Grade 4 Math', 'South Dakota Grade 4 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-5-math', 'Grade 5 Math', 'South Dakota Grade 5 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-6-math', 'Grade 6 Math', 'South Dakota Grade 6 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-7-math', 'Grade 7 Math', 'South Dakota Grade 7 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-8-math', 'Grade 8 Math', 'South Dakota Grade 8 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-11-math', 'Grade 11 Math', 'South Dakota Grade 11 Math practice: every reporting category. Each topic has 1000 questions.'), ('sd-saa', 'grade-5-science', 'Grade 5 Science', 'South Dakota Grade 5 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('sd-saa', 'grade-8-science', 'Grade 8 Science', 'South Dakota Grade 8 Science practice: physical, life and earth and space science. Each topic has 1000 questions.'), ('sd-saa', 'grade-11-science', 'Grade 11 Science', 'South Dakota Grade 11 Science practice: physical, life and earth and space science. Each topic has 1000 questions.')]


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
    print("catalog: us sd-saa", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
