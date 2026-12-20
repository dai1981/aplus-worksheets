# -*- coding: utf-8 -*-
"""Adds the Dutch CBR car theory test (nl/theorie-examen) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "nl", "theorie-examen", "Theorie-examen auto", 8
INTRO = ("Oefenvragen voor het CBR theorie-examen auto (rijbewijs B): verkeersborden, verkeersregels, gevaarherkenning en veiligheid. "
         "Eigen vragen, geen officiële CBR-vragen. 1000 vragen per onderwerp, met antwoorden en uitleg.")
GRADES = [
    ("verkeersborden", "Verkeersborden en verkeerstekens", "Waarschuwingsborden, verbods- en gebodsborden, voorrangsborden en zones, verkeerslichten, verkeersregelaar, strepen en matrixborden: 1000 vragen per onderwerp, van de basis tot examenniveau."),
    ("verkeersregels", "Verkeersregels", "Voorrang en kruispunten, snelheid en afstand, inhalen, invoegen en autosnelweg, stilstaan en parkeren: 1000 vragen per onderwerp."),
    ("bestuurder-en-veiligheid", "Bestuurder en veiligheid", "Rijbewijs en 2toDrive, alcohol en telefoon, gevaarherkenning (remmen, gas loslaten of niets), verlichting, pech en ongevallen: 1000 vragen per onderwerp."),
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
