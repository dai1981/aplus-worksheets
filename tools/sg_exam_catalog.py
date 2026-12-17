# -*- coding: utf-8 -*-
"""Adds the Singapore exam practice (sg/psle, sg/o-level) to content/catalog.json for the papers that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "psle": ("PSLE", 5, "PSLE practice for Primary 6 pupils in Singapore: 1000 questions for each topic in Mathematics, Science and English Language, "
                        "from the basics to PSLE standard, with bar-model word problems and every answer explained."),
    "o-level": ("O-Level", 6, "Singapore-Cambridge GCE O-Level practice for Secondary 3 and 4: 1000 questions for each topic in Mathematics, Additional Mathematics, "
                              "Physics, Chemistry, Biology, English Language and Computing, from the basics to O-Level standard, with every answer explained."),
}
GRADES = {
    "psle": [
        ("mathematics", "Mathematics", "PSLE Standard Mathematics practice: whole numbers, fractions, decimals, percentage, ratio, rate and average, algebra, "
                                       "measurement, area and perimeter, circles, volume, geometry and data analysis. Each topic has 1000 questions from easy to PSLE standard."),
        ("science", "Science", "PSLE Science practice on the five themes: Diversity, Cycles, Systems, Energy and Interactions, from life cycles and cells to electrical circuits, "
                               "forces and food webs. Each topic has 1000 questions from easy to PSLE standard."),
        ("english-language", "English Language", "PSLE English Language practice: grammar, verbs and tenses, sentences and clauses, word classes, punctuation, "
                                                 "vocabulary, spelling and editing, and formal language. Each topic has 1000 questions from easy to PSLE standard."),
    ],
    "o-level": [
        ("mathematics", "Mathematics", "O-Level Mathematics (4052) practice: numbers, algebra, graphs, geometry, mensuration, trigonometry, vectors, statistics and probability. Each topic has 1000 questions from easy to O-Level standard."),
        ("additional-mathematics", "Additional Mathematics", "O-Level Additional Mathematics (4049) practice: quadratics, surds, polynomials and partial fractions, binomial expansions, "
                                                             "exponential and logarithmic functions, trigonometry, coordinate geometry and calculus. Each topic has 1000 questions from easy to O-Level standard."),
        ("physics", "Physics", "O-Level Physics (6091) practice: measurement, kinematics, dynamics, energy, pressure, thermal physics, waves, light, electricity, magnetism and radioactivity. "
                               "Each topic has 1000 questions from easy to O-Level standard."),
        ("chemistry", "Chemistry", "O-Level Chemistry (6092) practice: experimental chemistry, atomic structure, bonding, the mole, acids and bases, salts, redox, the Periodic Table, "
                                   "energetics, rates, organic chemistry and air quality. Each topic has 1000 questions from easy to O-Level standard."),
        ("biology", "Biology", "O-Level Biology (6093) practice: cells, movement of substances, biological molecules, nutrition and transport in humans and plants, respiration, "
                               "homeostasis, infectious diseases, genetics, reproduction and ecology. Each topic has 1000 questions from easy to O-Level standard."),
        ("english-language", "English Language", "O-Level English Language (1184) practice: grammar, vocabulary, editing, comprehension, language for effect and writing for purpose and audience. "
                                                 "Each topic has 1000 questions from easy to O-Level standard."),
        ("computing", "Computing", "O-Level Computing (7155) practice: data representation, spreadsheets, computer architecture, logic, networks, algorithms and programming, testing and ethics. "
                                   "Each topic has 1000 questions from easy to O-Level standard."),
    ],
}


def main():
    c = json.load(open(CAT))
    for subj, (name, sort, intro) in SUBJ.items():
        have = [g for g in GRADES[subj] if os.path.isdir(os.path.join(ROOT, "content", "sg", subj, g[0]))]
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "sg" and s["slug"] == subj)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == "sg" and g.get("subject") == subj)]
        if not have:
            continue
        c["subjects"].append({"country": "sg", "slug": subj, "name": name, "intro": intro, "sort": sort})
        for i, (slug, gname, gintro) in enumerate(GRADES[subj], 1):
            if (slug, gname, gintro) in have:
                c["grades"].append({"country": "sg", "subject": subj, "slug": slug, "name": gname, "intro": gintro, "sort": i})
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))
    print("catalog: sg exams", [(s, len([g for g in c["grades"] if g["country"] == "sg" and g.get("subject") == s])) for s in SUBJ])


if __name__ == "__main__":
    main()
