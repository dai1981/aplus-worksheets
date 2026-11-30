# -*- coding: utf-8 -*-
"""catalog.json に Belgique (FWB) / Anglais の教科と学年を足す（content/be-fr/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "be-fr", "slug": "english", "name": "Anglais",
        "intro": "Chaque thème a une courte explication, 100 questions corrigées tout de suite et des fiches à imprimer, de la 3e primaire à la 6e secondaire.\nFiches d’anglais avec corrigés de la 3e primaire à la 6e secondaire : pour chaque thème, une explication courte en français, 100 questions à choix multiples de grammaire, de vocabulaire, de compréhension à la lecture et d’interaction corrigées tout de suite, et des fiches A4 à imprimer. Les thèmes suivent le référentiel de langues modernes du tronc commun et les compétences terminales en langues modernes de la Fédération Wallonie-Bruxelles, pour s’entraîner en classe, réviser à la maison et préparer le CE1D et le CESS.",
        "sort": 3}
INTRO = {
    "p3": "Anglais en 3e primaire : le matériel scolaire, la nourriture, la météo, les nombres jusqu’à 100 et l’heure, avec beaucoup d’images.",
    "p4": "Anglais en 4e primaire : to be, have got et can, la maison, les loisirs, la ville et les transports, les achats et l’argent.",
    "p5": "Anglais en 5e primaire : to be et les pronoms, have got, le pluriel, a/an et this/that, les mots interrogatifs, de courts textes et des dialogues du quotidien.",
    "p6": "Anglais en 6e primaire : les possessifs, le présent simple, les adverbes de fréquence, can, les prépositions, l’heure, les dates, le vocabulaire et la lecture.",
    "s1": "Anglais en 1re secondaire : le présent en be + -ing, le prétérit, some et any, le comparatif, le futur, les pronoms, le vocabulaire, la lecture et les dialogues.",
    "s2": "Anglais en 2e secondaire : le present perfect avec since et for, le prétérit en be + -ing, les conditionnelles de type 1, les relatives, les modaux et la préparation du CE1D.",
    "s3": "Anglais en 3e secondaire : le past perfect, le passif, les conditionnelles de type 2, le discours indirect, le gérondif, les question tags et les faux amis.",
    "s4": "Anglais en 4e secondaire : les conditionnelles de type 3, le passif à tous les temps, les participes, les mots de liaison, les verbes à particule et les e-mails formels.",
    "s5": "Anglais en 5e secondaire : révision des temps, les modaux au passé, I wish, les collocations, les erreurs fréquentes et les textes argumentatifs.",
    "s6": "Anglais en 6e secondaire : l’inversion, la mise en relief, les conditionnelles mixtes, le passif des verbes de rapport, les connecteurs et la préparation du CESS.",
}
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "be-fr" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "be-fr" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "be-fr" and g["subject"] == "english"}
ref = {g["slug"]: g for g in c["grades"] if g["country"] == "be-fr" and g["subject"] == "science"}
base = os.path.join(HERE, "..", "content", "be-fr", "english")
for slug, intro in INTRO.items():
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "be-fr", "subject": "english", "slug": slug, "name": ref[slug]["name"], "intro": intro, "sort": ref[slug]["sort"]})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "be-fr" and g["subject"] == "english"}))
