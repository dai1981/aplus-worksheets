# -*- coding: utf-8 -*-
"""Adds the Swiss driving theory test (ch/theoriepruefung) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "ch", "theoriepruefung", "Theorieprüfung", 5
INTRO = ("Übungsfragen für die Basistheorieprüfung Kategorie B in der Schweiz nach SVG, VRV und SSV: Signale und Markierungen, Verkehrsregeln und sicher fahren. "
         "Eigene Übungsfragen, nicht die amtlichen Prüfungsfragen. 1000 Fragen pro Thema, mit Lösungen und Erklärungen.")
GRADES = [
    ("signale-und-markierungen", "Signale und Markierungen", "Gefahrensignale, Vorschrift- und Vortrittssignale, Hinweissignale und blaue Zone, Lichtsignale, Polizei und Markierungen: 1000 Übungsfragen pro Thema, von leicht bis Prüfungsniveau."),
    ("verkehrsregeln", "Verkehrsregeln", "Vortritt und Bahnübergänge, Geschwindigkeit, Abstand und Anhalteweg, Überholen, Rettungsgasse und Autobahn, Halten und Parkieren: 1000 Übungsfragen pro Thema."),
    ("sicher-fahren", "Sicher fahren", "Lernfahrausweis und Führerausweis auf Probe, Alkohol und Ablenkung, Kinder und Velos, Licht, Wetter, Panne und Unfall: 1000 Übungsfragen pro Thema."),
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
