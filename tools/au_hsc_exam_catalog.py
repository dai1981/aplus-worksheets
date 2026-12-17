# -*- coding: utf-8 -*-
"""Adds the HSC practice (au/hsc) to content/catalog.json for the courses that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("hsc", "HSC", 6, "HSC practice for Year 11 and Year 12 students in New South Wales: 1000 exam-style questions for each topic in Mathematics "
        "Standard 2, Advanced, Extension 1 and Extension 2, Biology, Chemistry, Physics and Earth and Environmental Science, with every answer explained.")
GRADES = [
    ("mathematics-standard-2", "Mathematics Standard 2", "HSC Mathematics Standard 2 practice: formulas and equations, linear and non-linear relationships, trigonometry, "
                                                         "rates and scale, measurement, time zones, financial mathematics, data analysis, the normal distribution and networks. Each topic has 1000 questions."),
    ("mathematics-advanced", "Mathematics Advanced", "HSC Mathematics Advanced practice: functions and graphs, trigonometry, differentiation and its applications, integration, "
                                                     "exponentials and logarithms, series and financial mathematics, probability and statistics. Each topic has 1000 questions."),
    ("mathematics-extension-1", "Mathematics Extension 1", "HSC Mathematics Extension 1 practice: further functions, polynomials, inverse trigonometric functions, trigonometric "
                                                           "identities, rates of change, further calculus, volumes and differential equations, vectors, combinatorics and the binomial distribution. Each topic has 1000 questions."),
    ("mathematics-extension-2", "Mathematics Extension 2", "HSC Mathematics Extension 2 practice: proof, complex numbers, vectors in three dimensions, further integration and mechanics. "
                                                           "Each topic has 1000 questions."),
    ("biology", "Biology", "HSC Biology practice for all eight modules: cells, organisation of living things, biological diversity, ecosystem dynamics, heredity, genetic change, "
                           "infectious disease and non-infectious disease. Each module has 1000 questions."),
    ("chemistry", "Chemistry", "HSC Chemistry practice for all eight modules: structure of matter, quantitative chemistry, reactive chemistry, drivers of reactions, equilibrium, "
                               "acid/base reactions, organic chemistry and applying chemical ideas. Each module has 1000 questions."),
    ("physics", "Physics", "HSC Physics practice for all eight modules: kinematics, dynamics, waves and thermodynamics, electricity and magnetism, advanced mechanics, electromagnetism, "
                           "the nature of light and from the universe to the atom. Each module has 1000 questions."),
    ("earth-and-environmental-science", "Earth and Environmental Science", "HSC Earth and Environmental Science practice for all eight modules: Earth’s resources, plate tectonics, "
                                                                           "energy transformations, human impacts, Earth’s processes, hazards, climate science and resource management. Each module has 1000 questions."),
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
    print("catalog: au hsc", len(have))


if __name__ == "__main__":
    main()
