# -*- coding: utf-8 -*-
"""Adds the LL Test (in/ll-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "in", "ll-test", "LL Test", 9
INTRO = ("Learner’s licence (LL) test practice for India, based on the Motor Vehicles Act, 1988, its road signs and the Motor Vehicles (Driving) Regulations, 2017: "
         "road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Mandatory, cautionary and informatory signs, number plates and milestones, traffic lights, markings and hand signals: 1000 practice questions per topic."),
    ("rules-of-the-road", "Rules of the Road", "Keeping left, overtaking and lanes, junctions and right of way, speed and following distance, parking, horn and lights: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Licences, documents and fines, helmets and seat belts, alcohol and distraction, accidents and bad weather: 1000 practice questions per topic."),
]


def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == SLUG)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == SLUG)]
    c["subjects"].append({"country": CC, "slug": SLUG, "name": NAME, "intro": INTRO, "sort": SORT})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", CC, SLUG, g)):
            c["grades"].append({"country": CC, "subject": SLUG, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog:", CC, SLUG, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
