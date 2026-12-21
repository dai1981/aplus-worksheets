# -*- coding: utf-8 -*-
"""Adds the Dutch KNM (inburgeringsexamen) practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "nl", "knm", "KNM (inburgering)", 9
INTRO = ("Oefenvragen voor het examen Kennis van de Nederlandse Maatschappij (KNM) van het inburgeringsexamen: staat en samenleving, "
         "geschiedenis en geografie, werk, inkomen en wonen, gezondheid, onderwijs en omgangsvormen. 1000 vragen per onderwerp, met antwoorden en uitleg.")
GRADES = [
    ("staat-en-samenleving", "Staat en samenleving", "Staatsinrichting en verkiezingen, Grondwet en rechtsstaat, gemeente, provincie en instanties: 1000 oefenvragen per onderwerp, van makkelijk tot examenniveau."),
    ("geschiedenis-en-geografie", "Geschiedenis en geografie", "Van Republiek tot koninkrijk, Nederland in de twintigste eeuw, provincies en water: 1000 oefenvragen per onderwerp."),
    ("werk-inkomen-en-wonen", "Werk, inkomen en wonen", "Werk en arbeidsrecht, inkomen, belastingen en toeslagen, wonen en huren: 1000 oefenvragen per onderwerp."),
    ("gezondheid-onderwijs-en-omgangsvormen", "Gezondheid, onderwijs en omgangsvormen", "Gezondheid en zorg, onderwijs en opvoeding, omgangsvormen, waarden en feestdagen: 1000 oefenvragen per onderwerp."),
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
