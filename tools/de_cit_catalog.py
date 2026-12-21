# -*- coding: utf-8 -*-
"""Adds the German Einbürgerungstest (Leben in Deutschland) practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "de", "einbuergerungstest", "Einbürgerungstest", 7
INTRO = ("Übungsfragen für den Einbürgerungstest und den Test „Leben in Deutschland“: Demokratie und Grundgesetz, "
         "Geschichte und Verantwortung, Mensch und Gesellschaft und die Bundesländer – nach den Themen des Orientierungskurses. "
         "1000 Fragen pro Thema, mit Lösungen und Erklärungen.")
GRADES = [
    ("leben-in-der-demokratie", "Leben in der Demokratie", "Grundgesetz und Grundrechte, Wahlen und Parteien, Staatsorgane und Föderalismus, Rechtsstaat und Sozialstaat: 1000 Übungsfragen pro Thema, von leicht bis Prüfungsniveau."),
    ("geschichte-und-verantwortung", "Geschichte und Verantwortung", "Kaiserreich, Weimarer Republik und Nationalsozialismus, Zweiter Weltkrieg und Holocaust, Teilung und DDR, Wiedervereinigung und Europa: 1000 Übungsfragen pro Thema."),
    ("mensch-und-gesellschaft", "Mensch und Gesellschaft", "Religion und Toleranz, Familie und Gleichberechtigung, Bildung und Arbeit, Alltag, Symbole und Einbürgerung: 1000 Übungsfragen pro Thema."),
    ("bundeslaender", "Die Bundesländer", "Die 16 Bundesländer, ihre Hauptstädte, Lage und Nachbarländer, Landesparlamente und Kommunen: 1000 Übungsfragen pro Thema."),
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
