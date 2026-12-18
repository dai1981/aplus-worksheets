# -*- coding: utf-8 -*-
"""Adds the VCE practice (au/vce) to content/catalog.json for the courses that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("vce", "VCE", 7, "VCE practice for Year 11 and Year 12 students in Victoria: 1000 exam-style questions for each area of study in General Mathematics, "
        "Mathematical Methods, Specialist Mathematics, Biology, Chemistry and Physics, with every answer explained.")
GRADES = [
    ("general-mathematics", "General Mathematics", "VCE General Mathematics practice: data distributions, associations and regression, time series, recursion and financial "
                                                   "modelling, loans and annuities, matrices, and networks and decision mathematics. Each topic has 1000 questions."),
    ("mathematical-methods", "Mathematical Methods", "VCE Mathematical Methods practice: functions and graphs, transformations and inverses, polynomials, exponential, logarithmic "
                                                     "and circular functions, differentiation, integration, probability distributions and confidence intervals. Each topic has 1000 questions."),
    ("specialist-mathematics", "Specialist Mathematics", "VCE Specialist Mathematics practice: logic and proof, complex numbers, rational and reciprocal functions, vectors, lines and "
                                                         "planes, integration, differential equations, kinematics and dynamics, and statistical inference. Each topic has 1000 questions."),
    ("biology", "Biology", "VCE Biology practice for Units 1 to 4: cells and membranes, homeostasis, genetics, reproduction and adaptations, nucleic acids and proteins, "
                           "biotechnology, photosynthesis and respiration, immunity, and evolution. Each topic has 1000 questions."),
    ("chemistry", "Chemistry", "VCE Chemistry practice for Units 1 to 4: atomic structure, bonding, water and solutions, acids, bases and redox, fuels and thermochemistry, "
                               "electrochemical cells, rates and equilibrium, and organic chemistry and analysis. Each topic has 1000 questions."),
    ("physics", "Physics", "VCE Physics practice for Units 1 to 4: thermal physics, circuits, nuclear physics, motion and forces, gravity and circular motion, fields, "
                           "electromagnetic induction, special relativity, and light and matter. Each topic has 1000 questions."),
]


def main():
    c = json.load(open(CAT))
    subj, name, sort, intro = SUBJ
    have = [g for g in GRADES if os.path.isdir(os.path.join(ROOT, "content", "au", subj, g[0]))]
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "au" and s["slug"] == subj)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "au" and g.get("subject") == subj)]
    if have:
        c["subjects"].append({"country": "au", "slug": subj, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate(GRADES, 1):
            if g in have:
                c["grades"].append({"country": "au", "subject": subj, "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))
    print("catalog: au vce", len(have))


if __name__ == "__main__":
    main()
