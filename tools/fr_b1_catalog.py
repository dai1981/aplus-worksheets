# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with French instructions (country fr) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "fr"
SUBJ = [
    ("dtz", "DTZ d’allemand (Deutsch-Test für Zuwanderer)",
     "Préparation au test d’allemand pour les personnes immigrées (DTZ, A2–B1), expliquée en français : lecture de panneaux, d’annonces, d’avis et de lettres, "
     "Sprachbausteine, grammaire et vocabulaire, formules toutes faites pour écrire et parler. Les tâches sont en allemand, comme à l’examen. 1000 questions corrigées par thème.",
     [("lecture", "Lecture", "Panneaux et tableaux, annonces, avis et lettres : 1000 questions de lecture en allemand par thème, expliquées en français, des plus faciles au niveau de l’examen."),
      ("sprachbausteine-grammaire-et-vocabulaire", "Sprachbausteine, grammaire et vocabulaire",
       "Lettres à trous, verbes et temps, ordre des mots et connecteurs, articles, prépositions et adjectifs, vocabulaire du quotidien : 1000 questions par thème."),
      ("expression-ecrite-et-orale", "Expression écrite et orale", "Écrire lettres et courriels, expressions du quotidien, planifier et discuter ensemble : 1000 questions par thème.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (allemand)",
     "Préparation au Goethe-Zertifikat B1 d’allemand, expliquée en français : les cinq parties du module de lecture, grammaire et vocabulaire du B1, formules toutes faites "
     "pour écrire et parler. Les tâches sont en allemand, comme à l’examen. 1000 questions corrigées par thème.",
     [("lecture", "Lecture", "Parties 1 à 5 : blogs et courriels, articles de presse, annonces, opinions et règles, et un test mélangé : 1000 questions par partie."),
      ("grammaire", "Grammaire", "Perfekt et Präteritum, subordonnées et connecteurs, relatives, passif et Konjunktiv II, verbes à préposition, adjectifs et prépositions : 1000 questions par thème."),
      ("vocabulaire", "Vocabulaire", "Logement, achats et loisirs ; travail, démarches et santé ; expressions figées et formation des mots : 1000 questions par thème."),
      ("expression-ecrite-et-orale", "Expression écrite et orale", "Courriels et lettres, planifier ensemble, présentation et discussion : 1000 questions par thème.")]),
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
