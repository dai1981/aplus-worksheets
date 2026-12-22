# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with English instructions (country uk) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CCS = ["uk", "us", "au", "ca-on", "ie", "nz", "sg", "in", "za", "ng", "ph", "my", "us-tx", "ca-bc", "ca-ab"]
SUBJ = [
    ("dtz", "DTZ German Test (Deutsch-Test für Zuwanderer)", 14,
     "Practice for the German test for immigrants (DTZ, A2–B1) with instructions and explanations in English: reading with signs, adverts, notices and letters, "
     "Sprachbausteine, grammar and vocabulary, and phrases for writing and speaking. The exercises stay in German, as in the test. 1000 questions per topic, with answers.",
     [("reading", "Reading", "Signs and boards, adverts, notices and letters: 1000 German reading questions per topic with English explanations, from easy to exam level."),
      ("language-elements-grammar-and-vocabulary", "Language Elements, Grammar and Vocabulary",
       "Gap-fill letters, verbs and tenses, word order and connectors, articles, prepositions and adjectives, and everyday vocabulary: 1000 questions per topic."),
      ("writing-and-speaking", "Writing and Speaking", "Writing letters and e-mails, everyday phrases, planning and discussing: 1000 questions per topic.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (German)", 15,
     "Practice for the Goethe-Zertifikat B1 German exam with instructions and explanations in English: all five parts of the reading module, B1 grammar and vocabulary, "
     "and phrases for writing and speaking. The exercises stay in German, as in the exam. 1000 questions per topic, with answers.",
     [("reading", "Reading", "Parts 1 to 5: blogs and e-mails, newspaper articles, adverts, opinions and rules, plus a mixed test: 1000 questions per part."),
      ("grammar", "Grammar", "Perfekt and Präteritum, clauses and connectors, relative clauses, passive and subjunctive II, verbs with prepositions, adjectives and prepositions: 1000 questions per topic."),
      ("vocabulary", "Vocabulary", "Housing, shopping and free time, work, offices and health, noun-verb combinations and word formation: 1000 questions per topic."),
      ("writing-and-speaking", "Writing and Speaking", "E-mails and letters, planning something together, presentation and discussion: 1000 questions per topic.")]),
]


def main():
    c = json.load(open(CAT))
    for CC in CCS:
        top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
        add(c, CC, top)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


def add(c, CC, top):
    for i, (slug, name, sort, intro, grades) in enumerate(SUBJ):
        sort = sort if CC == "uk" else top + 1 + i
        if CC in ("us", "ph", "us-tx"):
            intro = intro.replace("favour", "favor")
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": sort})
        n = 0
        for i, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
                n += 1
        print("catalog:", CC, slug, n)


if __name__ == "__main__":
    main()
