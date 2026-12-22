# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Dutch instructions (country nl) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "nl"
SUBJ = [
    ("dtz", "DTZ Duits (Deutsch-Test für Zuwanderer)",
     "Voorbereiding op het Duitse examen voor nieuwkomers (DTZ, A2–B1) met uitleg in het Nederlands: borden, advertenties, mededelingen en brieven lezen, "
     "Sprachbausteine, grammatica en woordenschat, vaste formules voor schrijven en spreken. De opdrachten zijn in het Duits, zoals in het examen. 1000 vragen met antwoorden per onderwerp.",
     [("lezen", "Lezen", "Wegwijzers en borden, advertenties, mededelingen en brieven: 1000 Duitse leesvragen per onderwerp met uitleg in het Nederlands, van makkelijk tot examenniveau."),
      ("sprachbausteine-grammatica-en-woordenschat", "Sprachbausteine, grammatica en woordenschat",
       "Brieven met gaten, werkwoorden en tijden, zinsbouw en verbindingswoorden, lidwoorden, voorzetsels en bijvoeglijke naamwoorden, woordenschat voor het dagelijks leven: 1000 vragen per onderwerp."),
      ("schrijven-en-spreken", "Schrijven en spreken", "Brieven en e-mails schrijven, uitdrukkingen voor het dagelijks leven, samen plannen en overleggen: 1000 vragen per onderwerp.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (Duits)",
     "Voorbereiding op het Goethe-Zertifikat B1 Duits met uitleg in het Nederlands: de vijf delen van het onderdeel lezen, grammatica en woordenschat van B1, vaste formules "
     "voor schrijven en spreken. De opdrachten zijn in het Duits, zoals in het examen. 1000 vragen met antwoorden per onderwerp.",
     [("lezen", "Lezen", "Deel 1 tot 5: blogs en e-mails, krantenartikelen, advertenties, meningen en regels, en een gemengde toets: 1000 vragen per deel."),
      ("grammatica", "Grammatica", "Perfekt en Präteritum, bijzinnen en verbindingswoorden, betrekkelijke bijzinnen, lijdende vorm en Konjunktiv II, werkwoorden met voorzetsel, bijvoeglijke naamwoorden en voorzetsels: 1000 vragen per onderwerp."),
      ("woordenschat", "Woordenschat", "Wonen, boodschappen en vrije tijd; werk, instanties en gezondheid; vaste verbindingen en woordvorming: 1000 vragen per onderwerp."),
      ("schrijven-en-spreken", "Schrijven en spreken", "E-mails en brieven, samen plannen, presentatie en discussie: 1000 vragen per onderwerp.")]),
]


def main():
    c = json.load(open(CAT))
    top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
    for i, (slug, name, intro, grades) in enumerate(SUBJ):
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": top + 1 + i})
        n = 0
        for j, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": j})
                n += 1
        print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
