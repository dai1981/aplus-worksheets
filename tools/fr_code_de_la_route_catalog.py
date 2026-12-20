# -*- coding: utf-8 -*-
"""Adds the French driving theory test (fr/code-de-la-route) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "fr", "code-de-la-route", "Code de la route", 7
INTRO = ("Questions d’entraînement pour l’épreuve théorique générale (ETG) du permis B : signalisation, règles de circulation, conducteur et sécurité. "
         "Questions originales, pas les questions officielles de l’examen. 1000 questions par thème, avec corrigés et explications.")
GRADES = [
    ("signalisation", "Signalisation", "Panneaux de danger, de prescription, d’indication et de direction, feux, gestes des agents et marquages au sol : 1000 questions par thème, du plus simple au niveau de l’examen."),
    ("regles-de-circulation", "Règles de circulation", "Priorités et intersections, vitesses et distances, dépassement et autoroute, arrêt et stationnement : 1000 questions par thème."),
    ("conducteur-et-securite", "Conducteur et sécurité", "Permis probatoire et points, alcool et distractions, passagers et usagers vulnérables, météo, nuit, accidents et équipements : 1000 questions par thème."),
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
