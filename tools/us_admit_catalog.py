# -*- coding: utf-8 -*-
"""Adds PSAT/NMSQT, ISEE, SSAT and HSPT (us/psat, us/isee, us/ssat, us/hspt) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "psat": ("PSAT/NMSQT", 61, "PSAT/NMSQT practice for the National Merit Scholarship: 1000 questions for each skill area of the Math and Reading and Writing sections."),
    "isee": ("ISEE", 62, "ISEE practice for private school admission: Lower, Middle and Upper Level Verbal Reasoning, Quantitative Reasoning, Reading Comprehension and Mathematics Achievement. 1000 questions per topic."),
    "ssat": ("SSAT", 63, "SSAT practice for private school admission: Elementary, Middle and Upper Level Quantitative, Verbal and Reading. 1000 questions per topic."),
    "hspt": ("HSPT", 64, "HSPT practice for Catholic high school admission: Verbal Skills, Quantitative Skills, Reading, Mathematics and Language. 1000 questions per topic."),
}


def grades():
    out = []
    for t in SUBJ:
        os.environ["ADMIT_TEST"] = t
        import importlib, us_admit_units
        U = importlib.reload(us_admit_units)
        for s in U.ORDER:
            n = U.SECT[s][0]
            out.append((t, s, n, "%s %s practice: each topic has 1000 questions with answers and explanations, from easy to test level." % (SUBJ[t][0], n)))
    return out


def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "us" and s["slug"] in SUBJ)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "us" and g.get("subject") in SUBJ)]
    G = grades()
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
    print("catalog: us admission tests", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
