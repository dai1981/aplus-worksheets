# -*- coding: utf-8 -*-
"""Adds the EQAO practice (ca-on/eqao) to content/catalog.json for the assessments that have units."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
INTRO = ("EQAO practice for Ontario students: 1000 assessment-style questions for each skill in the Grade 3 and Grade 6 Reading, Writing and "
         "Mathematics assessments, the Grade 9 Assessment of Mathematics and the OSSLT, with every answer explained.")
GRADES = [
    ("grade-3-reading", "Grade 3 Reading", "EQAO Grade 3 Reading practice: main idea and details, characters and lessons, sequence and cause and effect, "
                                           "vocabulary in context and word parts. Each skill has 1000 questions."),
    ("grade-3-writing", "Grade 3 Writing", "EQAO Grade 3 Writing practice: capitalization and punctuation, grammar and usage, sentences and spelling. "
                                           "Each skill has 1000 questions."),
    ("grade-3-mathematics", "Grade 3 Mathematics", "EQAO Grade 3 Mathematics practice: numbers to 1000, addition and subtraction, multiplication and division, "
                                                   "fractions, patterns, data, shapes, measurement and money. Each topic has 1000 questions."),
    ("grade-6-reading", "Grade 6 Reading", "EQAO Grade 6 Reading practice: main idea and summaries, inferences and theme, point of view, figurative language, "
                                           "vocabulary, and claims and evidence. Each skill has 1000 questions."),
    ("grade-6-writing", "Grade 6 Writing", "EQAO Grade 6 Writing practice: punctuation, pronouns, verb tenses, sentence structure, and word choice and spelling. "
                                           "Each skill has 1000 questions."),
    ("grade-6-mathematics", "Grade 6 Mathematics", "EQAO Grade 6 Mathematics practice: whole numbers and decimals, fractions and percents, integers, ratios and rates, "
                                                   "algebra, data and probability, geometry, measurement and financial literacy. Each topic has 1000 questions."),
    ("grade-9-mathematics", "Grade 9 Mathematics", "EQAO Grade 9 Assessment of Mathematics practice: exponents, algebraic expressions, linear equations, slope, "
                                                   "proportional reasoning, data, angles, volume, and interest and credit. Each topic has 1000 questions."),
    ("osslt", "OSSLT (Grade 10 Literacy Test)", "OSSLT practice: reading informational and narrative texts, vocabulary, grammar, punctuation, and organizing "
                                                "ideas. Each skill has 1000 questions."),
]


def main():
    c = json.load(open(CAT))
    have = [g for g in GRADES if os.path.isdir(os.path.join(ROOT, "content", "ca-on", "eqao", g[0]))]
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "ca-on" and s["slug"] == "eqao")]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "ca-on" and g.get("subject") == "eqao")]
    if have:
        c["subjects"].append({"country": "ca-on", "slug": "eqao", "name": "EQAO", "intro": INTRO, "sort": 6})
        for i, g in enumerate(GRADES, 1):
            if g in have:
                c["grades"].append({"country": "ca-on", "subject": "eqao", "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
    print("catalog: ca-on eqao", len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
