# -*- coding: utf-8 -*-
"""Adds the Austrian Staatsbürgerschaftstest practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "at", "staatsbuergerschaftstest", "Staatsbürgerschaftstest", 7
INTRO = ("Übungsfragen für die Staatsbürgerschaftsprüfung in Österreich: Demokratie und Rechtsstaat, Geschichte Österreichs und die Bundesländer – "
         "nach den Themen der amtlichen Lernunterlagen. 1000 Fragen pro Thema, mit Lösungen und Erklärungen.")
GRADES = [
    ("demokratie-und-rechtsstaat", "Demokratie und Rechtsstaat", "Verfassung und Grundprinzipien, Parlament und Wahlen, Bundespräsident, Regierung und Gerichte, Neutralität und Staatssymbole: 1000 Übungsfragen pro Thema, von leicht bis Prüfungsniveau."),
    ("geschichte-oesterreichs", "Geschichte Österreichs", "Babenberger und Habsburger, vom Ersten Weltkrieg bis 1945, die Zweite Republik und Europa: 1000 Übungsfragen pro Thema."),
    ("bundeslaender", "Die Bundesländer", "Die neun Bundesländer und ihre Landeshauptstädte, Lage, Natur und Nachbarländer, Landtage, Geschichte und Aufgaben der Länder: 1000 Übungsfragen pro Thema."),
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
