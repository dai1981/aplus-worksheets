# -*- coding: utf-8 -*-
"""catalog.json に France / Anglais の教科と学年を足す（content/fr/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "fr", "slug": "english", "name": "Anglais",
        "intro": "Leçon courte, 100 exercices corrigés et fiche à imprimer, du CE1 à la terminale.\nFiches d’anglais corrigées du CE1 à la terminale : pour chaque notion, une leçon courte en français, 100 exercices de grammaire, de vocabulaire, de compréhension de l’écrit et de dialogues avec correction immédiate, et une fiche à imprimer (A4). Conformes aux programmes de langues vivantes de l’Éducation nationale.",
        "sort": 3}
G = [("ce1", "CE1", 2, "Anglais CE1 : les premiers mots et les premières phrases – saluer, se présenter, compter jusqu’à 20, les couleurs, les vêtements, les animaux, la famille et le corps. Avec des images et des exercices très courts."),
     ("ce2", "CE2", 3, "Anglais CE2 : le matériel scolaire, la nourriture, la météo et les saisons, les nombres jusqu’à 100 et l’heure. Des exercices courts pour consolider le vocabulaire."),
     ("cm1", "CM1", 4, "Anglais CM1 : to be, have got et can, la maison, les loisirs, la ville et les transports, les achats et les prix – pour viser le niveau A1."),
     ("cm2", "CM2", 5, "Anglais CM2 : to be et les pronoms, have got, le pluriel, a/an et this/that, les mots interrogatifs, la lecture de petits textes et les dialogues du quotidien – avant l’entrée en 6e."),
     ("6e", "6e", 6, "Anglais 6e : les possessifs et le cas possessif, le présent simple avec questions et négation, les adverbes de fréquence, can, les prépositions, l’heure, les dates, le vocabulaire et la compréhension de l’écrit."),
     ("5e", "5e", 7, "Anglais 5e : le présent en be + -ing, le prétérit (verbes réguliers et irréguliers, did), some et any, le comparatif et le superlatif, le futur, les pronoms, le vocabulaire, la lecture et les dialogues."),
     ("4e", "4e", 8, "Anglais 4e : le present perfect avec since et for, present perfect ou prétérit, le prétérit en be + -ing, les conditionnelles de type 1, les adverbes, les relatives, les modaux, la lecture et les dialogues."),
     ("3e", "3e", 9, "Anglais 3e : le present perfect en be + -ing, le past perfect, le passif, les conditionnelles de type 2, le discours indirect, -ing ou to, les question tags, les faux amis et la compréhension de textes – pour préparer le brevet."),
     ("seconde", "Seconde", 10, "Anglais seconde : les conditionnelles de type 3, le passif à tous les temps, les questions indirectes, les participes, les mots de liaison, les phrasal verbs, la formation des mots, les textes informatifs et les e-mails formels."),
     ("premiere", "Première", 11, "Anglais première : révision des temps, les modaux au passé, I wish et if only, les conditionnelles, les collocations, les erreurs fréquentes des francophones, les textes argumentatifs et la médiation."),
     ("terminale", "Terminale", 12, "Anglais terminale : l’inversion, la mise en relief, les conditionnelles mixtes, le futur antérieur, les verbes introducteurs, le passif de rapport, les connecteurs de l’argumentation, le lexique de la mondialisation et des textes de niveau bac – pour viser le niveau B2.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "fr" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "fr" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "fr" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "fr", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "fr", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "fr" and g["subject"] == "english"}))
