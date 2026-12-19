# -*- coding: utf-8 -*-
"""Adds the DMV Permit Test (us/dmv) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("dmv", "DMV Permit Test", 12,
        "DMV written knowledge (permit) test practice: road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs", "Regulatory, warning and guide signs, traffic signals and pavement markings: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Right of way, turns and lane changes, speed and following distance, passing and parking: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Sharing the road, alcohol and distraction, night, weather and emergencies, licenses, insurance and crashes: 1000 practice questions per topic."),
]


def main():
    c = json.load(open(CAT))
    slug, name, sort, intro = SUBJ
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "us" and s["slug"] == slug)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "us" and g.get("subject") == slug)]
    c["subjects"].append({"country": "us", "slug": slug, "name": name, "intro": intro, "sort": sort})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", "us", slug, g)):
            c["grades"].append({"country": "us", "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog: us dmv", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
