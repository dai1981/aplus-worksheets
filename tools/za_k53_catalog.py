# -*- coding: utf-8 -*-
"""Adds the South African K53 Learner’s Licence Test (za/learners-licence-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "za", "learners-licence-test", "Learner’s Licence Test", 5
INTRO = ("K53 learner’s licence test practice for a light motor vehicle (Code B, often called Code 8) in South Africa, based on the National Road Traffic Act, 1996, "
         "its Regulations and the SADC Road Traffic Signs Manual: road signs, signals and markings, rules of the road, and vehicle controls and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs, Signals and Markings", "Regulatory, warning, temporary and guidance signs, robots and road markings: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Right of way at intersections and four-way stops, speed limits and following distance, overtaking and freeways, stopping, parking and towing: 1000 practice questions per topic."),
    ("vehicle-controls-and-safe-driving", "Vehicle Controls and Safe Driving", "Vehicle controls, learner’s licences and roadworthy vehicles, alcohol, drugs, fatigue and cellphones, lights, weather and collisions: 1000 practice questions per topic."),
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
