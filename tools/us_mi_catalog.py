# -*- coding: utf-8 -*-
"""Adds the Michigan M-STEP practice (us/m-step) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "m-step": ("M-STEP", 17, "Michigan M-STEP practice: 1000 test-style questions for each topic of the Michigan Student Test of Educational Progress "
                             "(ELA and Math Grades 3–8, Science Grades 5, 8 and 11, Social Studies Grades 8 and 11), with every answer explained."),
}
S = "m-step"
G = [(S, "grade-%d-ela" % g, "Grade %d ELA" % g, "M-STEP Grade %d ELA practice: reading, writing and language. Each topic has 1000 questions." % g) for g in range(3, 9)]
G += [(S, "grade-%d-math" % g, "Grade %d Math" % g, "M-STEP Grade %d Math practice by domain. Each topic has 1000 questions from warm-up to test level." % g) for g in range(3, 9)]
G += [(S, "grade-5-science", "Grade 5 Science", "M-STEP Grade 5 Science practice: physical, earth and space, and life science."),
      (S, "grade-8-science", "Grade 8 Science", "M-STEP Grade 8 Science practice: physical, earth and space, and life science."),
      (S, "grade-11-science", "Grade 11 Science", "M-STEP Grade 11 Science practice: biology, chemistry, physics and earth science."),
      (S, "grade-8-social-studies", "Grade 8 Social Studies", "M-STEP Grade 8 Social Studies practice: U.S. history to Reconstruction and the foundations of government."),
      (S, "grade-11-social-studies", "Grade 11 Social Studies", "M-STEP Grade 11 Social Studies practice: U.S. history since Reconstruction and civics.")]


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
    print("catalog: us m-step", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
