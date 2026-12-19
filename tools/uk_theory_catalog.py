# -*- coding: utf-8 -*-
"""Adds the Driving Theory Test (uk/theory-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = ("theory-test", "Driving Theory Test", 12,
        "Car driving theory test practice for Great Britain, based on The Highway Code: road signs, rules of the road and safe driving. 1000 questions per topic, with answers and explanations.")
GRADES = [
    ("road-and-traffic-signs", "Road and Traffic Signs", "Signs giving orders, warning signs, direction signs, road markings and traffic lights: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Junctions and roundabouts, speed limits and stopping distances, motorways, overtaking and parking: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving", "Alertness, hazard awareness and vulnerable road users, vehicle safety, documents, incidents and emergencies: 1000 practice questions per topic."),
]


def main():
    c = json.load(open(CAT))
    slug, name, sort, intro = SUBJ
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "uk" and s["slug"] == slug)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "uk" and g.get("subject") == slug)]
    c["subjects"].append({"country": "uk", "slug": slug, "name": name, "intro": intro, "sort": sort})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", "uk", slug, g)):
            c["grades"].append({"country": "uk", "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog: uk theory-test", n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
