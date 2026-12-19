# -*- coding: utf-8 -*-
"""Adds the Driver Knowledge Test (au/dkt) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "au", "dkt", "Driver Knowledge Test", 10
INTRO = ("Driver Knowledge Test (DKT) practice for a learner licence in Australia, based on the NSW Road User Handbook and the Australian Road Rules: "
         "road signs, road rules and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning, roadwork and guide signs, traffic lights and road markings: 1000 practice questions per topic, from easy to test level."),
    ("road-rules", "Road Rules", "Giving way at intersections and roundabouts, speed limits and following distance, overtaking and lanes, parking and stopping: 1000 practice questions per topic."),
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
