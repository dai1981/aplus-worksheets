# -*- coding: utf-8 -*-
"""Adds the New York State Regents practice (us/regents) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
INTRO = ("Regents exam practice for New York high school students: 1000 test-style questions for each topic of the Algebra I, Geometry, "
         "Algebra II, Life Science: Biology, Earth and Space Sciences, Chemistry, Physics, U.S. History and Government, Global History "
         "and Geography II and English Language Arts exams, with every answer explained.")
G = [
    ("algebra-i", "Algebra I", "Regents Algebra I practice: equations and inequalities, functions, linear, quadratic and exponential "
                               "models, systems, polynomials and statistics. Each topic has 1000 questions."),
    ("geometry", "Geometry", "Regents Geometry practice: proofs, transformations, congruence and similarity, right triangle trigonometry, "
                             "coordinate geometry, circles and volume. Each topic has 1000 questions."),
    ("algebra-ii", "Algebra II", "Regents Algebra II practice: complex numbers, polynomials, rational and radical equations, exponential "
                                 "and logarithmic functions, sequences, trigonometric functions and statistics."),
    ("life-science-biology", "Life Science: Biology", "Regents Life Science: Biology practice: cells, homeostasis, cell division, DNA and "
                                                      "heredity, photosynthesis and respiration, ecosystems and evolution."),
    ("earth-and-space-sciences", "Earth and Space Sciences", "Regents Earth and Space Sciences practice: stars and the universe, the solar "
                                                             "system, Earth's history, plate tectonics, surface processes, weather and climate."),
    ("chemistry", "Chemistry", "Regents Chemistry practice: atomic structure, the periodic table, bonding, moles and stoichiometry, gases "
                               "and solutions, kinetics and equilibrium, acids and bases and nuclear chemistry."),
    ("physics", "Physics", "Regents Physics practice: kinematics, forces, projectiles and gravity, momentum, energy, electricity, "
                           "magnetism, waves and modern physics. Each topic has 1000 questions."),
    ("us-history-and-government", "U.S. History and Government", "Regents U.S. History and Government practice from the colonies to "
                                                                  "today, with civic literacy, the Constitution and landmark Supreme Court cases."),
    ("global-history-and-geography-ii", "Global History and Geography II", "Regents Global History and Geography II practice from 1750: "
                                                                            "revolutions, industrialization, imperialism, the world wars, the Cold War and globalization."),
    ("english-language-arts", "English Language Arts", "Regents English Language Arts practice: literary and informational texts, rhetoric "
                                                       "and writing strategies, vocabulary in context and language conventions."),
]


def main():
    c = json.load(open(CAT))
    have = [g for g in G if os.path.isdir(os.path.join(ROOT, "content", "us", "regents", g[0]))]
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "us" and s["slug"] == "regents")]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "us" and g.get("subject") == "regents")]
    if have:
        c["subjects"].append({"country": "us", "slug": "regents", "name": "Regents", "intro": INTRO, "sort": 7})
        for i, g in enumerate(G, 1):
            if g in have:
                c["grades"].append({"country": "us", "subject": "regents", "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
    print("catalog: us regents", len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
