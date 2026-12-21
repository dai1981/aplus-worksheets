# -*- coding: utf-8 -*-
"""Adds the Norwegian driving theory test (no/teoriprove) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "no", "teoriprove", "Teoriprøven klasse B", 5
INTRO = ("Øvingsspørsmål til teoriprøven for førerkort klasse B: trafikkskilt, vikeplikt, fart og avstand, alkohol, vinterkjøring og sikkerhet. "
         "Egne spørsmål, ikke Statens vegvesens prøvespørsmål. 1000 spørsmål per emne, med svar og forklaringer.")
GRADES = [
    ("trafikkskilt-og-oppmerking", "Trafikkskilt og oppmerking", "Fareskilt, forbuds- og påbudsskilt, vikeplikt, forkjørsvei og opplysningsskilt, trafikklys, politiets tegn og vegoppmerking: 1000 spørsmål per emne, fra det grunnleggende til prøvenivå."),
    ("trafikkregler", "Trafikkregler", "Vikeplikt og kryss, fart og avstand, forbikjøring og motorvei, stans og parkering: 1000 spørsmål per emne."),
    ("foreren-og-sikkerhet", "Føreren og sikkerheten", "Førerkort, ledsager og prøvetid, alkohol, mobil og tretthet, vinter, mørke og vilt, barn i bilen og ulykker: 1000 spørsmål per emne."),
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
