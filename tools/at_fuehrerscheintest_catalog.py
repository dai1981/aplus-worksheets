# -*- coding: utf-8 -*-
"""Adds the Austrian driving theory test (at/fuehrerscheintest) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "at", "fuehrerscheintest", "Führerscheintest", 6
INTRO = ("Übungsfragen für die theoretische Führerscheinprüfung der Klasse B in Österreich nach StVO, KFG und FSG: Verkehrszeichen und Bodenmarkierungen, Verkehrsregeln und sicheres Fahren. "
         "Eigene Übungsfragen, nicht die amtlichen Prüfungsfragen. 1000 Fragen pro Thema, mit Lösungen und Erklärungen.")
GRADES = [
    ("verkehrszeichen", "Verkehrszeichen und Bodenmarkierungen", "Gefahrenzeichen, Vorschriftszeichen und Tempolimits, Vorrang- und Hinweiszeichen, Ampeln, Armzeichen der Polizei und Bodenmarkierungen: 1000 Übungsfragen pro Thema, von leicht bis Prüfungsniveau."),
    ("verkehrsregeln", "Verkehrsregeln", "Vorrang und Eisenbahnkreuzungen, Geschwindigkeit, Abstand und Anhalteweg, Überholen, Rettungsgasse und Autobahn, Halten und Parken: 1000 Übungsfragen pro Thema."),
    ("sicheres-fahren", "Sicheres Fahren", "Führerschein, L17, Probezeit und Vormerksystem, Alkohol und Ablenkung, Kinder und Radfahrer, Licht, Winter, Panne und Unfall: 1000 Übungsfragen pro Thema."),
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
