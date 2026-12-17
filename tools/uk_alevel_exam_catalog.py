# -*- coding: utf-8 -*-
"""Adds the A level practice (uk/a-level) to content/catalog.json for the subjects that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("a-level", "A level", 8, "A level practice for Year 12 and Year 13 students in England: 1000 exam-style questions for each topic in Mathematics, "
        "Biology, Chemistry, Physics and Computer Science, from AS basics to full A level standard, with every answer explained.")
GRADES = [
    ("mathematics", "Mathematics", "A level Mathematics practice: proof, algebra and functions, coordinate geometry, sequences and series, trigonometry, "
                                   "exponentials and logarithms, differentiation, integration, numerical methods, vectors, statistics and mechanics. Each topic has 1000 questions."),
    ("biology", "Biology", "A level Biology practice: biological molecules, cells and immunity, exchange and transport, genetics and variation, photosynthesis and respiration, "
                           "response and homeostasis, populations and evolution, and gene expression. Each topic has 1000 questions."),
    ("chemistry", "Chemistry", "A level Chemistry practice: atomic structure and the mole, bonding and energetics, kinetics and equilibria, thermodynamics, acids and bases, "
                               "electrode potentials, inorganic and transition metal chemistry, and organic chemistry and analysis. Each topic has 1000 questions."),
    ("physics", "Physics", "A level Physics practice: particles and quantum phenomena, waves, mechanics and materials, electricity, circular motion and oscillations, "
                           "thermal physics, fields, capacitors and magnetism, and nuclear physics. Each topic has 1000 questions."),
    ("computer-science", "Computer Science", "A level Computer Science practice: programming, algorithms and Big O, data structures, theory of computation, data representation, "
                                             "Boolean algebra and architecture, networks, databases and SQL, and the law. Each topic has 1000 questions."),
]


def main():
    c = json.load(open(CAT))
    subj, name, sort, intro = SUBJ
    have = [g for g in GRADES if os.path.isdir(os.path.join(ROOT, "content", "uk", subj, g[0]))]
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "uk" and s["slug"] == subj)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "uk" and g.get("subject") == subj)]
    if have:
        c["subjects"].append({"country": "uk", "slug": subj, "name": name, "intro": intro, "sort": sort})
        for i, g in enumerate(GRADES, 1):
            if g in have:
                c["grades"].append({"country": "uk", "subject": subj, "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))
    print("catalog: uk a-level", len(have))


if __name__ == "__main__":
    main()
