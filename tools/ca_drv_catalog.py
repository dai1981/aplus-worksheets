# -*- coding: utf-8 -*-
"""Adds the Ontario G1 test (ca-on/g1-test) and the ICBC knowledge test (ca-bc/knowledge-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = {
    "ca-on": ("g1-test", "G1 Knowledge Test", 7,
              "Ontario G1 knowledge test practice, based on the Official MTO Driver’s Handbook: road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations."),
    "ca-bc": ("knowledge-test", "ICBC Knowledge Test", 8,
              "ICBC knowledge test practice for British Columbia, based on Learn to Drive Smart: road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations."),
}
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning, construction and information signs, traffic signals and pavement markings: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Right-of-way, speed and following distance, passing, highways, school buses, turns, signals and parking: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Graduated licensing and penalties, impaired and distracted driving, winter and night driving, sharing the road and emergencies: 1000 practice questions per topic."),
]


def main():
    c = json.load(open(CAT))
    for cc, (slug, name, sort, intro) in SUBJ.items():
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == cc and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == cc and g.get("subject") == slug)]
        c["subjects"].append({"country": cc, "slug": slug, "name": name, "intro": intro, "sort": sort})
        n = 0
        for i, (g, gn, gi) in enumerate(GRADES, 1):
            if os.path.isdir(os.path.join(ROOT, "content", cc, slug, g)):
                c["grades"].append({"country": cc, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
                n += 1
        print("catalog:", cc, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
