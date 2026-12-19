# -*- coding: utf-8 -*-
"""Adds the MAP Growth practice (us/map-growth) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    'map-growth': ('MAP Growth', 59, 'NWEA MAP Growth practice: 1000 questions for each instructional area of the MAP Growth Math and Reading tests, Kindergarten–Grade 8.'),
}
S = 'map-growth'
G = [('map-growth', 'kindergarten-math', 'Kindergarten Math', 'MAP Growth Kindergarten Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-1-math', 'Grade 1 Math', 'MAP Growth Grade 1 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-2-math', 'Grade 2 Math', 'MAP Growth Grade 2 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-3-math', 'Grade 3 Math', 'MAP Growth Grade 3 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-4-math', 'Grade 4 Math', 'MAP Growth Grade 4 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-5-math', 'Grade 5 Math', 'MAP Growth Grade 5 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-6-math', 'Grade 6 Math', 'MAP Growth Grade 6 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-7-math', 'Grade 7 Math', 'MAP Growth Grade 7 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'grade-8-math', 'Grade 8 Math', 'MAP Growth Grade 8 Math practice: number, operations, measurement, data and geometry. Each topic has 1000 questions.'), ('map-growth', 'kindergarten-reading', 'Kindergarten Reading', 'MAP Growth Kindergarten Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-1-reading', 'Grade 1 Reading', 'MAP Growth Grade 1 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-2-reading', 'Grade 2 Reading', 'MAP Growth Grade 2 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-3-reading', 'Grade 3 Reading', 'MAP Growth Grade 3 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-4-reading', 'Grade 4 Reading', 'MAP Growth Grade 4 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-5-reading', 'Grade 5 Reading', 'MAP Growth Grade 5 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-6-reading', 'Grade 6 Reading', 'MAP Growth Grade 6 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-7-reading', 'Grade 7 Reading', 'MAP Growth Grade 7 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.'), ('map-growth', 'grade-8-reading', 'Grade 8 Reading', 'MAP Growth Grade 8 Reading practice: foundational skills, vocabulary, literature and informational text. Each topic has 1000 questions.')]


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
    print("catalog: us map-growth", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
