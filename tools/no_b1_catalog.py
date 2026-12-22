# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Norwegian instructions (country no) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "no"
SUBJ = [
    ("dtz", "DTZ i tysk (Deutsch-Test für Zuwanderer)",
     "Forberedelse til den tyske prøven for innvandrere (DTZ, A2–B1) med forklaringer på norsk: lese skilt, annonser, oppslag og brev, "
     "Sprachbausteine, grammatikk og ordforråd, faste fraser for å skrive og snakke. Oppgavene er på tysk, som på prøven. 1000 oppgaver med svar per tema.",
     [("lese", "Lese", "Veivisere og skilt, annonser, oppslag og brev: 1000 tyske leseoppgaver per tema med forklaringer på norsk, fra lett til prøvenivå."),
      ("sprachbausteine-grammatikk-og-ordforrad", "Sprachbausteine, grammatikk og ordforråd",
       "Brev med luker, verb og tider, ordstilling og bindeord, artikler, preposisjoner og adjektiver, ordforråd for hverdagen: 1000 oppgaver per tema."),
      ("skrive-og-snakke", "Skrive og snakke", "Skrive brev og e-poster, fraser for hverdagen, planlegge og diskutere sammen: 1000 oppgaver per tema.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (tysk)",
     "Forberedelse til Goethe-Zertifikat B1 i tysk med forklaringer på norsk: de fem delene av lesedelen, grammatikk og ordforråd på B1-nivå, faste fraser "
     "for å skrive og snakke. Oppgavene er på tysk, som på prøven. 1000 oppgaver med svar per tema.",
     [("lese", "Lese", "Del 1 til 5: blogger og e-poster, avisartikler, annonser, meninger og regler, og en blandet test: 1000 oppgaver per del."),
      ("grammatikk", "Grammatikk", "Perfektum og preteritum, leddsetninger og bindeord, relativsetninger, passiv og Konjunktiv II, verb med preposisjon, adjektiver og preposisjoner: 1000 oppgaver per tema."),
      ("ordforrad", "Ordforråd", "Bolig, innkjøp og fritid; arbeid, offentlige etater og helse; faste uttrykk og orddannelse: 1000 oppgaver per tema."),
      ("skrive-og-snakke", "Skrive og snakke", "E-poster og brev, planlegge sammen, presentasjon og diskusjon: 1000 oppgaver per tema.")]),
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
