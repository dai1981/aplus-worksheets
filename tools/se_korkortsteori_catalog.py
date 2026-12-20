# -*- coding: utf-8 -*-
"""Adds the Swedish driving theory test (se/korkortsteori) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "se", "korkortsteori", "Körkortsteori", 8
INTRO = ("Övningsfrågor inför kunskapsprovet för körkort B: vägmärken, trafikregler, väjningsplikt, alkohol, vinterkörning och säkerhet. "
         "Egna frågor, inte Trafikverkets provfrågor. 1000 frågor per område, med svar och förklaringar.")
GRADES = [
    ("vagmarken-och-signaler", "Vägmärken och signaler", "Varningsmärken, förbuds- och påbudsmärken, väjningsplikt, huvudled och områden, trafiksignaler, polisens tecken och vägmarkeringar: 1000 frågor per område, från grunderna till provnivå."),
    ("trafikregler", "Trafikregler", "Väjningsregler och korsningar, hastighet och avstånd, omkörning och motorväg, att stanna och parkera: 1000 frågor per område."),
    ("foraren-och-sakerhet", "Föraren och säkerheten", "Körkort, handledare och prövotid, alkohol, mobil och trötthet, vinter, mörker och vilt, barn i bilen och olyckor: 1000 frågor per område."),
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
