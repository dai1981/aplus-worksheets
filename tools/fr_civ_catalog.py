# -*- coding: utf-8 -*-
"""Adds the French examen civique practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "fr", "examen-civique", "Examen civique", 8
INTRO = ("Questions d’entraînement pour l’examen civique, demandé pour la carte de résident et la naturalisation : principes et valeurs de la République, "
         "institutions, droits et devoirs, histoire, géographie et culture, vie en société. 1000 questions par thème, avec corrigés et explications.")
GRADES = [
    ("principes-et-valeurs-de-la-republique", "Principes et valeurs de la République", "Devise, symboles, laïcité et égalité : 1000 questions par thème, du plus simple au niveau de l’examen."),
    ("systeme-institutionnel-et-politique", "Système institutionnel et politique", "Constitution, président de la République, Parlement et lois, collectivités territoriales et Union européenne : 1000 questions par thème."),
    ("droits-et-devoirs", "Droits et devoirs", "Droits et libertés, vote, devoirs du citoyen et justice : 1000 questions par thème."),
    ("histoire-geographie-et-culture", "Histoire, géographie et culture", "De la monarchie à la République, la France contemporaine, géographie, patrimoine et culture : 1000 questions par thème."),
    ("vivre-dans-la-societe-francaise", "Vivre dans la société française", "Travail et protection sociale, santé, logement et démarches de la vie quotidienne : 1000 questions par thème."),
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
