# -*- coding: utf-8 -*-
"""Adds the Danish driving theory test (dk/teoriproeve) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "dk", "teoriproeve", "Teoriprøve kategori B", 5
INTRO = ("Øvelsesspørgsmål til teoriprøven til kørekort kategori B: færdselstavler, vigepligt, fart og afstand, alkohol, vinterkørsel og sikkerhed. "
         "Egne spørgsmål, ikke Færdselsstyrelsens prøvespørgsmål. 1000 spørgsmål pr. emne med svar og forklaringer.")
GRADES = [
    ("faerdselstavler-og-afmaerkning", "Færdselstavler og afmærkning", "Advarselstavler, forbuds- og påbudstavler, vigepligt, hovedvej og oplysningstavler, lyskurver, politiets tegn og afmærkning på vejen: 1000 spørgsmål pr. emne, fra det grundlæggende til prøveniveau."),
    ("faerdselsregler", "Færdselsregler", "Vigepligt og kryds, hastighed og afstand, overhaling og motorvej, standsning og parkering: 1000 spørgsmål pr. emne."),
    ("foereren-og-sikkerhed", "Føreren og sikkerheden", "Kørekort, ledsager og klip, alkohol, mobil og træthed, vinter, mørke og vildt, børn i bilen og ulykker: 1000 spørgsmål pr. emne."),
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
