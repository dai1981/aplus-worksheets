# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "de"
SUBJ = [
    ("dtz", "DTZ (Deutsch-Test für Zuwanderer)", 8,
     "Übungsaufgaben für den Deutsch-Test für Zuwanderer (DTZ, A2–B1): Lesen mit Wegweisern, Anzeigen, Aushängen und Briefen, "
     "Sprachbausteine, Grammatik und Wortschatz sowie Redemittel zum Schreiben und Sprechen. 1000 Aufgaben pro Thema, mit Lösungen und Erklärungen.",
     [("lesen", "Lesen", "Wegweiser und Tafeln, Anzeigen, Aushänge und Mitteilungen, Briefe und E-Mails: 1000 Leseaufgaben pro Thema, von leicht bis Prüfungsniveau."),
      ("sprachbausteine-grammatik-und-wortschatz", "Sprachbausteine, Grammatik und Wortschatz",
       "Lücken in Briefen, Verben und Zeitformen, Satzbau und Konnektoren, Artikel, Präpositionen und Adjektive und der Wortschatz im Alltag: 1000 Aufgaben pro Thema."),
      ("schreiben-und-sprechen", "Schreiben und Sprechen", "Briefe und E-Mails schreiben, Redemittel im Alltag, gemeinsam planen und diskutieren: 1000 Aufgaben pro Thema.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1", 9,
     "Übungsaufgaben für das Goethe-Zertifikat B1: alle fünf Teile im Modul Lesen, Grammatik und Wortschatz auf B1-Niveau und Redemittel für Schreiben und Sprechen. "
     "1000 Aufgaben pro Thema, mit Lösungen und Erklärungen.",
     [("lesen", "Lesen", "Teil 1 bis 5: Blogs und E-Mails, Zeitungsartikel, Anzeigen, Meinungen und Regeltexte, dazu ein gemischter Test: 1000 Aufgaben pro Teil."),
      ("grammatik", "Grammatik", "Perfekt und Präteritum, Nebensätze und Konnektoren, Relativsätze, Passiv und Konjunktiv II, Verben mit Präpositionen, Adjektive und Präpositionen: 1000 Aufgaben pro Thema."),
      ("wortschatz", "Wortschatz", "Wohnen, Einkaufen und Freizeit, Arbeit, Ämter und Gesundheit, Nomen-Verb-Verbindungen und Wortbildung: 1000 Aufgaben pro Thema."),
      ("schreiben-und-sprechen", "Schreiben und Sprechen", "E-Mails und Briefe, gemeinsam etwas planen, Präsentation und Diskussion: 1000 Aufgaben pro Thema.")]),
]


def main():
    c = json.load(open(CAT))
    for slug, name, sort, intro, grades in SUBJ:
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": sort})
        n = 0
        for i, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
                n += 1
        print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
