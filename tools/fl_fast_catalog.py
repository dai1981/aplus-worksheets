# -*- coding: utf-8 -*-
"""Adds the Florida state assessment practice (us/fast and us/florida-eoc) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "fast": ("FAST", 8, "Florida FAST practice: 1000 test-style questions for each reporting category of the FAST Grades 3–8 Mathematics "
                        "and Grades 3–10 ELA Reading tests and the Statewide Science Assessment in Grades 5 and 8, with every answer explained."),
    "florida-eoc": ("Florida EOC", 9, "Florida end-of-course (EOC) practice for Algebra 1, Geometry, Biology 1, Civics and U.S. History: "
                                      "1000 test-style questions for each reporting category, with every answer explained."),
}
G = [("fast", "grade-%d-math" % g, "Grade %d Math" % g,
      "FAST Grade %d Mathematics practice by B.E.S.T. strand. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [("fast", "grade-%d-ela-reading" % g, "Grade %d ELA Reading" % g,
       "FAST Grade %d ELA Reading practice: vocabulary, literary and informational texts and conventions. Each topic has 1000 questions." % g)
      for g in range(3, 11)]
G += [("fast", "grade-5-science", "Grade 5 Science", "Florida Statewide Science Assessment Grade 5 practice: physical, earth and space, and life science."),
      ("fast", "grade-8-science", "Grade 8 Science", "Florida Statewide Science Assessment Grade 8 practice: physical, earth and space, and life science."),
      ("florida-eoc", "algebra-1", "Algebra 1", "Florida B.E.S.T. Algebra 1 EOC practice: expressions, functions and data, linear and non-linear relationships."),
      ("florida-eoc", "geometry", "Geometry", "Florida B.E.S.T. Geometry EOC practice: logic and theorems, congruence and similarity, measurement and coordinate geometry."),
      ("florida-eoc", "biology-1", "Biology 1", "Florida Biology 1 EOC practice: cells, heredity, classification, evolution, organisms and ecosystems."),
      ("florida-eoc", "civics", "Civics", "Florida Civics EOC practice: founding documents, the Constitution, rights, landmark cases, the three branches and elections."),
      ("florida-eoc", "us-history", "U.S. History", "Florida U.S. History EOC practice from the Civil War and Reconstruction to modern America.")]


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
    print("catalog: us fast / florida-eoc", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
