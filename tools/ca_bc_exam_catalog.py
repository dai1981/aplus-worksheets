# -*- coding: utf-8 -*-
"""Adds the BC provincial assessments practice (ca-bc/fsa, ca-bc/graduation-assessments) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "fsa": (("FSA", 6, "FSA practice for BC students in Grade 4 and Grade 7: 1000 assessment-style questions for each skill in Reading, Writing and Numeracy, "
             "with every answer explained."), [
        ("grade-4-reading", "Grade 4 Reading", "FSA Grade 4 Reading practice: main idea and text structure, characters and theme, point of view and evidence, "
                                               "figurative language and vocabulary. Each skill has 1000 questions."),
        ("grade-4-writing", "Grade 4 Writing", "FSA Grade 4 Writing practice: capitalization and punctuation, grammar and usage, sentences and word choice, "
                                               "and spelling. Each skill has 1000 questions."),
        ("grade-4-numeracy", "Grade 4 Numeracy", "FSA Grade 4 Numeracy practice: numbers to 10 000, operations, fractions and decimals, patterns, time and "
                                                 "measurement, shapes, data and money. Each topic has 1000 questions."),
        ("grade-7-reading", "Grade 7 Reading", "FSA Grade 7 Reading practice: central idea and summary, inferences and theme, point of view, figurative "
                                               "language, vocabulary, and arguments and evidence. Each skill has 1000 questions."),
        ("grade-7-writing", "Grade 7 Writing", "FSA Grade 7 Writing practice: punctuation, phrases and clauses, pronouns and verbs, and word choice and "
                                               "spelling. Each skill has 1000 questions."),
        ("grade-7-numeracy", "Grade 7 Numeracy", "FSA Grade 7 Numeracy practice: integers, decimals and percents, ratios, equations, linear relations, circles "
                                                 "and volume, transformations, data and probability, and financial literacy. Each topic has 1000 questions."),
    ]),
    "graduation-assessments": (("Graduation Assessments", 7, "Practice for the BC graduation assessments: 1000 questions for each skill in the Graduation "
                                "Numeracy Assessment and the Graduation Literacy Assessments 10 and 12, with every answer explained."), [
        ("numeracy-10", "Graduation Numeracy Assessment", "BC Graduation Numeracy Assessment practice: budgets and interest, proportional reasoning, "
                                                          "measurement, data and statistics, linear relations, and planning and problem solving. Each skill has 1000 questions."),
        ("literacy-10", "Graduation Literacy Assessment 10", "BC Graduation Literacy Assessment 10 practice: reading informational and literary texts, "
                                                             "vocabulary, conventions and communicating ideas. Each skill has 1000 questions."),
        ("literacy-12", "Graduation Literacy Assessment 12", "BC Graduation Literacy Assessment 12 practice: analyzing arguments and literature, "
                                                             "language and style, and academic vocabulary. Each skill has 1000 questions."),
    ]),
}


def main():
    c = json.load(open(CAT))
    for subj, ((name, sort, intro), grades) in SUBJ.items():
        have = [g for g in grades if os.path.isdir(os.path.join(ROOT, "content", "ca-bc", subj, g[0]))]
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "ca-bc" and s["slug"] == subj)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == "ca-bc" and g.get("subject") == subj)]
        if have:
            c["subjects"].append({"country": "ca-bc", "slug": subj, "name": name, "intro": intro, "sort": sort})
            for i, g in enumerate(grades, 1):
                if g in have:
                    c["grades"].append({"country": "ca-bc", "subject": subj, "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
        print("catalog: ca-bc", subj, len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
