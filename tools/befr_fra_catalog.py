# -*- coding: utf-8 -*-
"""catalog.json に Belgique (FWB) / Français の教科と学年を足す（content/be-fr/francais にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "be-fr", "slug": "francais", "name": "Français", "sort": 0,
        "intro": "Une courte leçon, 100 exercices corrigés tout de suite et une fiche à imprimer, de la 1re primaire à la 5e secondaire.\nFiches de français avec corrigés : orthographe et homophones, conjugaison, grammaire, la phrase, vocabulaire, lecture et littérature, poésie et figures de style, commentaire et dissertation. Pour chaque notion, une courte leçon, 100 exercices avec correction immédiate et une fiche à imprimer (A4). Conformes au référentiel de français et de langues anciennes du tronc commun de la Fédération Wallonie-Bruxelles, pour préparer le CEB, le CE1D et le CESS."}
c = json.load(open(P, encoding="utf-8"))
c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "be-fr" and s["slug"] == "francais")] + [SUBJ]
c["grades"] = [g for g in c["grades"] if not (g["country"] == "be-fr" and g["subject"] == "francais")]
ref = {g["slug"]: g for g in c["grades"] if g["country"] == "be-fr" and g["subject"] == "science"}
base = os.path.join(HERE, "..", "content", "be-fr", "francais")
for slug in ["p1", "p2", "p3", "p4", "p5", "p6", "s1", "s2", "s3", "s4", "s5"]:
    d = os.path.join(base, slug)
    if not os.path.isdir(d):
        continue
    us = sorted((json.load(open(os.path.join(d, f), encoding="utf-8")) for f in os.listdir(d)), key=lambda u: u["sort"])
    nm = ref[slug]["name"]
    intro = "Français en %s : %s. Pour chaque notion, 100 exercices corrigés et une fiche à imprimer." % (nm, ", ".join((u["short_title"][:1].lower() if u["short_title"][1:2].islower() or u["short_title"][1:2] == "’" else u["short_title"][:1]) + u["short_title"][1:] for u in us))
    c["grades"].append({"country": "be-fr", "subject": "francais", "slug": slug, "name": nm, "intro": intro, "sort": ref[slug]["sort"]})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "be-fr" and g["subject"] == "francais"}))
