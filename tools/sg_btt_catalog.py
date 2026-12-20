# -*- coding: utf-8 -*-
"""Adds the Singapore Basic Theory Test (sg/btt) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "sg", "btt", "BTT (Basic Theory Test)", 7
INTRO = ("Basic Theory Test (BTT) practice for a car driving licence in Singapore, based on The Highway Code and the official BTT handbook of the Singapore Traffic Police "
         "(including the stricter demerit point thresholds from 1 January 2027): road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs, Signals and Markings", "Regulatory, warning and information signs, ERP, school and silver zones, bus lanes, traffic lights, yellow lines and zigzags: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Junctions and roundabouts, U-turns and right-turn arrows, speed limits and following distance, lanes, overtaking and expressways, parking and stopping: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving and Licences", "The BTT, provisional licence, probation and demerit points, alcohol, fatigue and phones, seat belts and child restraints, lights, weather and accidents: 1000 practice questions per topic."),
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
