# -*- coding: utf-8 -*-
"""Adds Belgian (French) driving theory test (be-fr/permis-de-conduire) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "be-fr", "permis-de-conduire", "Examen théorique permis B", 5
INTRO = ("Questions d’entraînement à l’examen théorique du permis B en Belgique selon le Code de la route : signalisation, règles de circulation, conducteur et sécurité. "
         "Questions propres, pas les questions officielles de l’examen. 1000 questions par thème, avec corrigés et explications.")
GRADES = [
    ("signalisation", "Signalisation", "Signaux de danger, interdictions et vitesse, priorité et indication, feux, police et marquages : 1000 questions par thème, du plus simple au niveau de l’examen."),
    ("regles-de-circulation", "Règles de circulation", "Priorité et carrefours, vitesse et distances, dépassement et autoroute, arrêt et stationnement : 1000 questions par thème."),
    ("conducteur-et-securite", "Conducteur et sécurité", "Permis et infractions, alcool et distraction, ceinture, siège enfant et éclairage, panne et accident : 1000 questions par thème."),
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
