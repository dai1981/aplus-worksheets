# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Swedish instructions (country se) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "se"
SUBJ = [
    ("dtz", "DTZ i tyska (Deutsch-Test für Zuwanderer)",
     "Förberedelse för det tyska provet för nyanlända (DTZ, A2–B1) med förklaringar på svenska: läsa skyltar, annonser, anslag och brev, "
     "Sprachbausteine, grammatik och ordförråd, fasta fraser för att skriva och tala. Uppgifterna är på tyska, som på provet. 1000 frågor med svar per ämne.",
     [("lasa", "Läsa", "Vägvisare och skyltar, annonser, anslag och brev: 1000 tyska läsfrågor per ämne med förklaringar på svenska, från lätt till provnivå."),
      ("sprachbausteine-grammatik-och-ordforrad", "Sprachbausteine, grammatik och ordförråd",
       "Brev med luckor, verb och tempus, ordföljd och bindeord, artiklar, prepositioner och adjektiv, ordförråd för vardagen: 1000 frågor per ämne."),
      ("skriva-och-tala", "Skriva och tala", "Skriva brev och mejl, fraser för vardagen, planera och diskutera tillsammans: 1000 frågor per ämne.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (tyska)",
     "Förberedelse för Goethe-Zertifikat B1 i tyska med förklaringar på svenska: läsdelens fem delar, grammatik och ordförråd på B1-nivå, fasta fraser "
     "för att skriva och tala. Uppgifterna är på tyska, som på provet. 1000 frågor med svar per ämne.",
     [("lasa", "Läsa", "Del 1 till 5: bloggar och mejl, tidningsartiklar, annonser, åsikter och regler, och ett blandat test: 1000 frågor per del."),
      ("grammatik", "Grammatik", "Perfekt och preteritum, bisatser och bindeord, relativsatser, passiv och Konjunktiv II, verb med preposition, adjektiv och prepositioner: 1000 frågor per ämne."),
      ("ordforrad", "Ordförråd", "Boende, inköp och fritid; arbete, myndigheter och hälsa; fasta uttryck och ordbildning: 1000 frågor per ämne."),
      ("skriva-och-tala", "Skriva och tala", "Mejl och brev, planera tillsammans, presentation och diskussion: 1000 frågor per ämne.")]),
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
