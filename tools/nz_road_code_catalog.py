# -*- coding: utf-8 -*-
"""Adds the NZ Road Code Test (nz/road-code-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "nz", "road-code-test", "Road Code Test", 5
INTRO = ("Learner licence theory test practice for New Zealand, based on the official New Zealand Road Code (including the graduated licence changes from 25 January 2027): "
         "road signs, road rules and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning, road works and guide signs, traffic lights and road markings: 1000 practice questions per topic, from easy to test level."),
    ("road-rules", "Road Rules", "Giving way at intersections and roundabouts, speed limits and following distance, passing, lanes and sharing the road, parking and stopping: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Licences and demerit points, alcohol, drugs, fatigue and phones, hazards, weather and night driving, seatbelts, children and crashes: 1000 practice questions per topic."),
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
