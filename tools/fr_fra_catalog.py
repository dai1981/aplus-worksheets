# -*- coding: utf-8 -*-
"""catalog.json に France / Français の教科と学年を足す（content/fr/francais にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "fr", "slug": "francais", "name": "Français",
        "intro": "Une courte leçon, 100 exercices corrigés aussitôt et une fiche à imprimer, du CP à la première.\nFiches de français avec corrigés de l’école au bac : orthographe et homophones, conjugaison, grammaire, la phrase, vocabulaire, lecture et littérature, poésie et figures de style, commentaire et dissertation. Pour chaque notion, une courte leçon, 100 exercices avec correction immédiate et une fiche à imprimer (A4). Conforme aux programmes de français de l’Éducation nationale.",
        "sort": 0}
G = [("cp", "CP", 1, "Français CP : les lettres et l’alphabet, les syllabes, les rimes, le nom et le déterminant, la phrase et lire pour comprendre – avec des images et des exercices très courts."),
     ("ce1", "CE1", 2, "Français CE1 : l’ordre alphabétique, masculin et féminin, singulier et pluriel, le verbe et son sujet, le présent d’être, d’avoir et des verbes en -er, les sons s et z, synonymes et contraires."),
     ("ce2", "CE2", 3, "Français CE2 : a ou à, et ou est, on ou ont, le présent, le futur et l’imparfait, le passé composé, les accords dans le groupe nominal, familles de mots et types de phrases."),
     ("cm1", "CM1", 4, "Français CM1 : les classes de mots, sujet, verbe et compléments, les compléments circonstanciels, l’attribut, le passé simple, les homophones son, sont, ces, ses, où, là, ce et le sens figuré."),
     ("cm2", "CM2", 5, "Français CM2 : l’accord du participe passé avec être, les temps composés, le conditionnel et l’impératif, la phrase complexe, les pronoms, les niveaux de langue, le schéma narratif et les genres littéraires."),
     ("6e", "6e", 6, "Français 6e : le groupe nominal, le présent des verbes du 3e groupe, imparfait et passé simple, mots d’origine grecque et latine, la mythologie, l’Odyssée, fables et contes, comparaison et métaphore."),
     ("5e", "5e", 7, "Français 5e : le subjonctif présent, la subordonnée relative, voix active et voix passive, le discours indirect, le Moyen Âge et la chevalerie, Molière et la comédie, les figures de style."),
     ("4e", "4e", 8, "Français 4e : les subordonnées circonstancielles, l’accord du participe passé, la valeur des temps, réalisme et fantastique, la versification, argumenter et l’expression de l’hypothèse."),
     ("3e", "3e", 9, "Français 3e : l’autobiographie, la littérature engagée, la tragédie, l’analyse de la phrase complexe, cause, conséquence, but et concession, et l’orthographe grammaticale pour le brevet."),
     ("seconde", "Seconde", 10, "Français seconde : les mouvements littéraires, la poésie du Moyen Âge au XVIIIe siècle, le roman, le théâtre, la littérature d’idées, les figures de style et la versification."),
     ("premiere", "Première", 11, "Français première : le commentaire et la dissertation, l’interrogation, la négation et les subordonnées pour l’oral, les registres et les objets d’étude du bac de français.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "fr" and s["slug"] == "francais" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "fr" and s["slug"] == "francais") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "fr" and g["subject"] == "francais"}
base = os.path.join(HERE, "..", "content", "fr", "francais")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "fr", "subject": "francais", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
