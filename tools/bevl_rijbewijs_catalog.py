# -*- coding: utf-8 -*-
"""Adds Belgian (Flemish) driving theory test (be-vl/rijbewijs) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "be-vl", "rijbewijs", "Theorie-examen rijbewijs B", 5
INTRO = ("Oefenvragen voor het theorie-examen rijbewijs B in België volgens de wegcode: verkeersborden, verkeersregels en de bestuurder en veiligheid. "
         "Eigen oefenvragen, niet de officiële examenvragen. 1000 vragen per thema, met antwoorden en uitleg.")
GRADES = [
    ("verkeersborden", "Verkeersborden", "Gevaarsborden, verbodsborden en snelheid, voorrang- en aanwijzingsborden, lichten, politie en wegmarkeringen: 1000 oefenvragen per thema, van makkelijk tot examenniveau."),
    ("verkeersregels", "Verkeersregels", "Voorrang en kruispunten, snelheid en afstand, inhalen en autosnelweg, stilstaan en parkeren: 1000 oefenvragen per thema."),
    ("bestuurder-en-veiligheid", "Bestuurder en veiligheid", "Rijbewijs en overtredingen, alcohol en afleiding, gordel, kinderzitje en verlichting, pech en ongeval: 1000 oefenvragen per thema."),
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
