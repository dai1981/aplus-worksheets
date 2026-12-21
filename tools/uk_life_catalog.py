# -*- coding: utf-8 -*-
"""Adds the Life in the UK Test (uk/life-in-the-uk-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("life-in-the-uk-test", "Life in the UK Test", 13,
        "Practice for the Life in the UK test that you take to settle in the UK or become a British citizen: British history, society and culture, and government and law. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("british-history", "British History", "From Stonehenge and the Romans to the Tudors, the Industrial Revolution, the world wars and modern Britain: 1000 practice questions per topic, from easy to test level."),
    ("society-and-culture", "Society and Culture", "The nations of the UK and British values, religion and festivals, sport and places of interest, and the arts: 1000 practice questions per topic."),
    ("government-and-law", "Government and Law", "The monarchy and Parliament, elections and devolution, the courts and the police, and everyday rights and responsibilities: 1000 practice questions per topic."),
]


def main():
    c = json.load(open(CAT))
    slug, name, sort, intro = SUBJ
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "uk" and s["slug"] == slug)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "uk" and g.get("subject") == slug)]
    c["subjects"].append({"country": "uk", "slug": slug, "name": name, "intro": intro, "sort": sort})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", "uk", slug, g)):
            c["grades"].append({"country": "uk", "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog: uk life-in-the-uk-test", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
