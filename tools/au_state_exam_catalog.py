# -*- coding: utf-8 -*-
"""Adds the QCE (au/qce) and WACE (au/wace) practice to content/catalog.json for the courses that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
EES = ("earth-and-environmental-science", "Earth and Environmental Science",
       "%s Earth and Environmental Science practice: Earth systems and resources, plate tectonics, energy for Earth processes, human impacts, "
       "the rock cycle, hazards, climate change and resource management. Each topic has 1000 questions.")
SUBJ = {
    "qce": (("QCE", 8, "QCE practice for Year 11 and Year 12 students in Queensland: 1000 exam-style questions for each topic in General Mathematics, "
             "Mathematical Methods, Specialist Mathematics, Biology, Chemistry, Physics and Earth and Environmental Science, with every answer explained."), [
        ("general-mathematics", "General Mathematics", "QCE General Mathematics practice: consumer arithmetic, measurement, linear equations, trigonometry, matrices, "
                                                       "data analysis, time series, sequences, Earth geometry, loans and annuities, and networks. Each topic has 1000 questions."),
        ("mathematical-methods", "Mathematical Methods", "QCE Mathematical Methods practice: surds and quadratics, functions, probability, exponential and logarithmic functions, "
                                                         "differentiation, integrals, random variables, trigonometric functions and sampling. Each topic has 1000 questions."),
        ("specialist-mathematics", "Specialist Mathematics", "QCE Specialist Mathematics practice: combinatorics, proof, vectors, matrices, complex numbers, trigonometry, "
                                                             "integration, differential equations and statistical inference. Each topic has 1000 questions."),
        ("biology", "Biology", "QCE Biology practice for Units 1 to 4: cells, multicellular organisms, homeostasis, infectious disease, biodiversity, ecosystems, DNA, "
                               "inheritance and evolution. Each topic has 1000 questions."),
        ("chemistry", "Chemistry", "QCE Chemistry practice for Units 1 to 4: atoms, materials, the mole, gases, solutions, rates and equilibrium, acids and bases, redox, "
                                   "and organic chemistry and synthesis. Each topic has 1000 questions."),
        ("physics", "Physics", "QCE Physics practice for Units 1 to 4: heating, nuclear physics, circuits, linear motion, waves, gravity, electromagnetism, special relativity, "
                               "quantum theory and the Standard Model. Each topic has 1000 questions."),
        (EES[0], EES[1], EES[2] % "QCE")]),
    "wace": (("WACE", 9, "WACE ATAR practice for Year 11 and Year 12 students in Western Australia: 1000 exam-style questions for each topic in Mathematics "
              "Applications, Mathematics Methods, Mathematics Specialist, Biology, Chemistry, Physics and Earth and Environmental Science, with every answer explained."), [
        ("mathematics-applications", "Mathematics Applications", "WACE Mathematics Applications practice: consumer arithmetic, algebra, matrices, measurement, data analysis, "
                                                                 "trigonometry, sequences, networks, time series, and loans and annuities. Each topic has 1000 questions."),
        ("mathematics-methods", "Mathematics Methods", "WACE Mathematics Methods practice: functions, trigonometry, probability, exponential and logarithmic functions, sequences, "
                                                       "differentiation, integrals, random variables and interval estimates. Each topic has 1000 questions."),
        ("mathematics-specialist", "Mathematics Specialist", "WACE Mathematics Specialist practice: combinatorics, vectors, geometry and proof, trigonometry, matrices, complex "
                                                             "numbers, functions, integration, differential equations and statistical inference. Each topic has 1000 questions."),
        ("biology", "Biology", "WACE Biology practice for Units 1 to 4: ecosystems, biodiversity, cells, photosynthesis and respiration, DNA, inheritance, biotechnology, "
                               "homeostasis, infectious disease and evolution. Each topic has 1000 questions."),
        ("chemistry", "Chemistry", "WACE Chemistry practice for Units 1 to 4: atomic structure, bonding, the mole, gases, solutions, equilibrium, acids and bases, redox, "
                                   "organic chemistry and synthesis. Each topic has 1000 questions."),
        ("physics", "Physics", "WACE Physics practice for Units 1 to 4: heating, nuclear physics, circuits, motion, waves, gravity, electromagnetism, special relativity, "
                               "quantum theory and the Standard Model. Each topic has 1000 questions."),
        (EES[0], EES[1], EES[2] % "WACE")]),
}


def main():
    c = json.load(open(CAT))
    for subj, ((name, sort, intro), grades) in SUBJ.items():
        have = [g for g in grades if os.path.isdir(os.path.join(ROOT, "content", "au", subj, g[0]))]
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "au" and s["slug"] == subj)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == "au" and g.get("subject") == subj)]
        if have:
            c["subjects"].append({"country": "au", "slug": subj, "name": name, "intro": intro, "sort": sort})
            for i, g in enumerate(grades, 1):
                if g in have:
                    c["grades"].append({"country": "au", "subject": subj, "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
        print("catalog: au", subj, len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
