# -*- coding: utf-8 -*-
"""Adds the Nigerian FRSC driving test practice (ng/frsc-driving-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "ng", "frsc-driving-test", "FRSC Driving Test", 7
INTRO = ("Practice for the FRSC computer-based driving test for a Nigerian driver’s licence: road signs, traffic lights and wardens, right of way, speed limits, "
         "overtaking and expressways, documents, alcohol, harmattan haze and first aid. Our own questions, not the official test questions. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs, Signals and Markings", "Warning, regulatory, mandatory and informatory signs, speed limits, traffic lights, traffic wardens and road markings: 1000 questions per topic, from the basics to test level."),
    ("rules-of-the-road", "Rules of the Road", "Right of way at junctions, speed and stopping distance, overtaking and expressways, parking, U-turns and reversing: 1000 questions per topic."),
    ("safe-driving", "Safe Driving and the Driver", "Licences and documents, alcohol, phones and tiredness, night, rain and harmattan haze, seatbelts, children and crashes: 1000 questions per topic."),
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
