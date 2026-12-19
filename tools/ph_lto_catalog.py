# -*- coding: utf-8 -*-
"""Adds the LTO Exam (ph/lto-exam) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "ph", "lto-exam", "LTO Exam", 5
INTRO = ("LTO written exam reviewer for the Philippines, based on RA 4136 (the Land Transportation and Traffic Code), the DPWH road signs and the laws on seat belts, helmets, child safety and drunk and distracted driving: "
         "road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning and guide signs, license plates, traffic lights, pavement markings and hand signals: 1000 practice questions per topic."),
    ("rules-of-the-road", "Rules of the Road", "Right of way, speed limits and following distance, overtaking, lanes and expressways, turning and parking: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Licenses, permits and documents, drunk and distracted driving, seat belts, helmets and child safety, emergencies and bad weather: 1000 practice questions per topic."),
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
