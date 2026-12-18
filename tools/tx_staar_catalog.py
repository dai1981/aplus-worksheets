# -*- coding: utf-8 -*-
"""Adds the Texas STAAR practice (us-tx/staar) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
INTRO = ("STAAR practice for Texas students: 1000 test-style questions for each reporting category of the Grades 3–8 Math and Reading "
         "Language Arts tests, Grade 5 and 8 Science, Grade 8 Social Studies and the end-of-course assessments, with every answer explained.")
G = []
for g in range(3, 9):
    G.append(("grade-%d-math" % g, "Grade %d Math" % g, "STAAR Grade %d Math practice by reporting category: number and operations, algebraic "
              "reasoning, geometry and measurement, data and personal financial literacy. Each topic has 1000 questions." % g))
for g in range(3, 9):
    G.append(("grade-%d-reading" % g, "Grade %d Reading Language Arts" % g, "STAAR Grade %d Reading Language Arts practice: vocabulary, literary "
              "and informational texts, and revising and editing. Each skill has 1000 questions." % g))
G += [
    ("grade-5-science", "Grade 5 Science", "STAAR Grade 5 Science practice: matter and energy, force, motion and energy, Earth and space, and "
                                           "organisms and environments. Each topic has 1000 questions."),
    ("grade-8-science", "Grade 8 Science", "STAAR Grade 8 Science practice: matter and chemical reactions, forces and energy, waves, Earth and "
                                           "space, cells, genetics and ecosystems. Each topic has 1000 questions."),
    ("grade-8-social-studies", "Grade 8 Social Studies", "STAAR Grade 8 Social Studies practice: exploration and the colonies, the Revolution, "
                                                         "the Constitution, the early republic, westward expansion, the Civil War and Reconstruction."),
    ("algebra-i", "Algebra I", "STAAR Algebra I end-of-course practice: functions, linear equations and inequalities, systems, polynomials, "
                               "quadratic and exponential functions. Each topic has 1000 questions."),
    ("english-i", "English I", "STAAR English I end-of-course practice: revising and editing, vocabulary, literary texts, and rhetoric and "
                               "argument. Each skill has 1000 questions."),
    ("english-ii", "English II", "STAAR English II end-of-course practice: syntax, usage and punctuation, figurative language, literary texts, "
                                 "and argument and sources. Each skill has 1000 questions."),
    ("biology", "Biology", "STAAR Biology end-of-course practice: cells, cell division, DNA and genetics, evolution, photosynthesis and "
                           "respiration, and ecology. Each topic has 1000 questions."),
    ("us-history", "U.S. History", "STAAR U.S. History end-of-course practice from 1877 to the present: the Gilded Age, the Progressive Era, "
                                   "the world wars, the Cold War, civil rights and modern America."),
]


def main():
    c = json.load(open(CAT))
    have = [g for g in G if os.path.isdir(os.path.join(ROOT, "content", "us-tx", "staar", g[0]))]
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "us-tx" and s["slug"] == "staar")]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "us-tx" and g.get("subject") == "staar")]
    if have:
        c["subjects"].append({"country": "us-tx", "slug": "staar", "name": "STAAR", "intro": INTRO, "sort": 6})
        for i, g in enumerate(G, 1):
            if g in have:
                c["grades"].append({"country": "us-tx", "subject": "staar", "slug": g[0], "name": g[1], "intro": g[2], "sort": i})
    print("catalog: us-tx staar", len(have))
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
