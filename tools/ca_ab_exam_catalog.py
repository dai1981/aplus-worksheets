# -*- coding: utf-8 -*-
"""Adds the Alberta provincial assessments practice (ca-ab/pat, ca-ab/diploma-exams) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "pat": (("PAT", 6, "Provincial Achievement Test practice for Alberta students in Grade 6 and Grade 9: 1000 test-style questions for each topic in "
             "Mathematics, English Language Arts, Science and Social Studies, with every answer explained."), [
        ("grade-6-mathematics", "Grade 6 Mathematics", "Grade 6 Mathematics PAT practice: whole numbers and decimals, factors, fractions and percents, "
                                                       "patterns, angles, area and volume, transformations, data and budgets. Each topic has 1000 questions."),
        ("grade-6-english-language-arts", "Grade 6 English Language Arts", "Grade 6 ELA PAT practice (reading): main idea, characters and theme, point of "
                                                                           "view, figurative language, vocabulary and editing. Each skill has 1000 questions."),
        ("grade-6-science", "Grade 6 Science", "Grade 6 Science PAT practice: investigation, air and flight, electricity, the Sun, Moon and planets, "
                                               "biodiversity, the human body and mixtures. Each topic has 1000 questions."),
        ("grade-9-mathematics", "Grade 9 Mathematics", "Grade 9 Mathematics PAT practice: powers, rational numbers, polynomials, equations and inequalities, "
                                                       "linear relations, similarity, surface area, circle geometry and statistics. Each topic has 1000 questions."),
        ("grade-9-english-language-arts", "Grade 9 English Language Arts", "Grade 9 ELA PAT practice (reading): structure, character, tone and irony, "
                                                                           "arguments, poetry, vocabulary and editing. Each skill has 1000 questions."),
        ("grade-9-science", "Grade 9 Science", "Grade 9 Science PAT practice for all five units: biological diversity, matter and chemical change, "
                                               "environmental chemistry, electrical principles and space exploration. Each topic has 1000 questions."),
        ("grade-6-social-studies", "Grade 6 Social Studies", "Grade 6 Social Studies PAT practice: democracy, rights and the Charter, local and provincial "
                                                             "government in Alberta, and ancient Athens and the Iroquois Confederacy. Each topic has 1000 questions."),
        ("grade-9-social-studies", "Grade 9 Social Studies", "Grade 9 Social Studies PAT practice: Canada's federal political system, the Charter and the "
                                                             "justice system, collective rights and immigration, and market and mixed economies."),
    ]),
    "diploma-exams": (("Diploma Exams", 7, "Alberta diploma exam practice: 1000 exam-style questions for each unit of Mathematics 30-1 and 30-2, "
                       "English Language Arts 30-1 and 30-2, Biology 30, Chemistry 30, Physics 30, Science 30 and Social Studies 30-1 and 30-2, with every answer explained."), [
        ("mathematics-30-1", "Mathematics 30-1", "Mathematics 30-1 diploma exam practice: transformations and inverses, exponential and logarithmic, "
                                                 "polynomial, radical and rational functions, trigonometry, and permutations, combinations and the binomial theorem."),
        ("mathematics-30-2", "Mathematics 30-2", "Mathematics 30-2 diploma exam practice: set theory and logic, probability, permutations and combinations, "
                                                 "rational expressions, and polynomial, exponential, logarithmic and sinusoidal functions."),
        ("english-30-1", "English Language Arts 30-1", "English 30-1 diploma exam practice for Part B (reading): narrative, irony and satire, poetry, "
                                                       "argument and rhetoric, and diction and syntax. Each skill has 1000 questions."),
        ("english-30-2", "English Language Arts 30-2", "English 30-2 diploma exam practice for Part B (reading): story and character, tone and irony, "
                                                       "informational and persuasive texts, and vocabulary. Each skill has 1000 questions."),
        ("biology-30", "Biology 30", "Biology 30 diploma exam practice: nervous and endocrine systems, reproduction and development, cell division and "
                                     "genetics, molecular genetics, and population and community dynamics."),
        ("chemistry-30", "Chemistry 30", "Chemistry 30 diploma exam practice: thermochemical changes, oxidation and reduction, electrochemical cells, "
                                         "organic chemistry, chemical equilibrium and acid–base equilibrium."),
        ("physics-30", "Physics 30", "Physics 30 diploma exam practice: momentum and impulse, electric forces and fields, magnetic forces and "
                                     "induction, electromagnetic radiation, and atomic and nuclear physics."),
        ("science-30", "Science 30", "Science 30 diploma exam practice: circulation and immunity, genetics, chemistry and the environment, "
                                     "electromagnetic energy, and energy and the environment."),
        ("social-studies-30-1", "Social Studies 30-1", "Social Studies 30-1 diploma exam practice: identity, ideology and citizenship, classical liberalism "
                                                       "and its challenges, the viability of liberalism, and the Cold War."),
        ("social-studies-30-2", "Social Studies 30-2", "Social Studies 30-2 diploma exam practice: ideologies, identity and citizenship, liberalism and its "
                                                       "alternatives, and liberalism in practice."),
    ]),
}


def main():
    c = json.load(open(CAT))
    for subj, ((name, sort, intro), grades) in SUBJ.items():
        have = [g for g in grades if os.path.isdir(os.path.join(ROOT, "content", "ca-ab", subj, g[0]))]
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "ca-ab" and s["slug"] == subj)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == "ca-ab" and g.get("subject") == subj)]
        if have:
            c["subjects"].append({"country": "ca-ab", "slug": subj, "name": name, "intro": intro, "sort": sort})
            for i, g in enumerate(grades, 1):
                if g in have:
                    c["grades"].append({"country": "ca-ab", "subject": subj, "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
        print("catalog: ca-ab", subj, len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
