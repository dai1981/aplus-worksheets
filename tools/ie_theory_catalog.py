# -*- coding: utf-8 -*-
"""Adds the Irish Driver Theory Test (ie/driver-theory-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "ie", "driver-theory-test", "Driver Theory Test", 5
INTRO = ("Driver Theory Test practice for a car (category B) learner permit in Ireland, based on the Rules of the Road from the Road Safety Authority "
         "(including the 2025 speed limits and the learner permit changes from 1 November 2026): road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning, roadworks and information signs, traffic lights and road markings: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Junctions and roundabouts, speed limits and stopping distances, overtaking, motorways and sharing the road, parking and stopping: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Learner permits and penalty points, alcohol, drugs, fatigue and phones, hazards, weather and night driving, seatbelts, children and collisions: 1000 practice questions per topic."),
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
