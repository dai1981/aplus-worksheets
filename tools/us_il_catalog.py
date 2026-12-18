# -*- coding: utf-8 -*-
"""Adds the Illinois IAR / ISA practice (us/iar-isa) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'iar-isa': ('IAR / ISA', 19, 'Illinois IAR and ISA practice: 1000 test-style questions for each topic of the Illinois Assessment of Readiness (ELA and Math Grades 3–8) and the Illinois Science Assessment (Grades 5 and 8 and high school), with every answer explained.'),
}
S = 'iar-isa'
G = [('iar-isa', 'grade-3-ela', 'Grade 3 ELA', 'IAR Grade 3 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-4-ela', 'Grade 4 ELA', 'IAR Grade 4 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-5-ela', 'Grade 5 ELA', 'IAR Grade 5 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-6-ela', 'Grade 6 ELA', 'IAR Grade 6 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-7-ela', 'Grade 7 ELA', 'IAR Grade 7 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-8-ela', 'Grade 8 ELA', 'IAR Grade 8 ELA practice: literary and informational text, vocabulary and conventions. Each topic has 1000 questions.'), ('iar-isa', 'grade-3-math', 'Grade 3 Math', 'IAR Grade 3 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-4-math', 'Grade 4 Math', 'IAR Grade 4 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-5-math', 'Grade 5 Math', 'IAR Grade 5 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-6-math', 'Grade 6 Math', 'IAR Grade 6 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-7-math', 'Grade 7 Math', 'IAR Grade 7 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-8-math', 'Grade 8 Math', 'IAR Grade 8 Math practice by domain. Each topic has 1000 questions from warm-up to test level.'), ('iar-isa', 'grade-5-science', 'Grade 5 Science', 'ISA Grade 5 Science practice: physical, life, and earth and space science.'), ('iar-isa', 'grade-8-science', 'Grade 8 Science', 'ISA Grade 8 Science practice: physical, life, and earth and space science.'), ('iar-isa', 'high-school-science', 'High School Science', 'ISA High School Science practice: biology, chemistry, physics and earth science.')]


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
    print("catalog: us iar-isa", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
