# -*- coding: utf-8 -*-
"""Adds the Malaysian KPP theory test practice (my/kpp-theory-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "my", "kpp-theory-test", "KPP Theory Test (JPJ)", 5
INTRO = ("Practice for the computerised theory test of the Kurikulum Pendidikan Pemandu (KPP) for a Class D car licence in Malaysia: road signs, rules of the road and safe driving. "
         "The questions were written for this site (they are not the official test questions) and follow the Road Transport Act 1987 and the road rules of the Road Transport Department (JPJ); "
         "each topic has 1000 questions with answers and explanations.")
GRADES = [
    ("road-signs", "Road Signs, Signals and Markings", "Regulatory, warning and information signs, toll plazas and Touch 'n Go, traffic lights, yellow lines and centre lines: 1000 practice questions per topic, from easy to test level."),
    ("rules-of-the-road", "Rules of the Road", "Junctions and roundabouts, U-turns and right-turn arrows, national speed limits and following distance, lanes, overtaking and expressways, parking and stopping: 1000 practice questions per topic."),
    ("safe-driving", "Safe Driving and Licences", "LDL, P licence and CDL, KEJARA demerit points, alcohol limits, fatigue and phones, seat belts and child restraints, lights, weather and accidents: 1000 practice questions per topic."),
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
