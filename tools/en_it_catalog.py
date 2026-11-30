# -*- coding: utf-8 -*-
"""catalog.json に Italia / Inglese の教科と学年を足す（content/it/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "it", "slug": "english", "name": "Inglese",
        "intro": "Lezione breve, 100 esercizi corretti subito e scheda da stampare, dalla primaria al liceo.\nSchede di inglese con le soluzioni, dalla classe prima della primaria alla quinta del liceo: per ogni argomento una lezione breve in italiano, 100 esercizi di grammatica, lessico, comprensione scritta e dialoghi corretti subito, e una scheda da stampare (A4). Secondo le Indicazioni nazionali per il curricolo e per i licei.",
        "sort": 3}
G = [("classe-prima", "Classe prima", 1, "Inglese classe prima: le prime parole e le prime frasi – salutare, presentarsi, i numeri fino a 20, i colori, i vestiti, gli animali, la famiglia e il corpo. Con immagini ed esercizi brevissimi."),
     ("classe-seconda", "Classe seconda", 2, "Inglese classe seconda: il materiale scolastico e le materie, il cibo, il tempo e le stagioni, i numeri fino a 100 e le ore. Esercizi brevi per fissare il lessico."),
     ("classe-terza", "Classe terza", 3, "Inglese classe terza: to be, have got e can, la casa, il tempo libero, la città e i trasporti, gli acquisti e i prezzi."),
     ("classe-quarta", "Classe quarta", 4, "Inglese classe quarta: to be e i pronomi, have got, il plurale, a/an e this/that, le parole interrogative, la lettura di testi brevi e i dialoghi di ogni giorno."),
     ("classe-quinta", "Classe quinta", 5, "Inglese classe quinta: i possessivi e il genitivo sassone, il present simple con domande e negazione, gli avverbi di frequenza, can, le preposizioni, le ore, le date, il lessico e la comprensione scritta – per arrivare al livello A1."),
     ("prima-media", "Prima media", 6, "Inglese prima media: il present continuous, il past simple (verbi regolari e irregolari, did), some e any, comparativi e superlativi, il futuro, i pronomi, il lessico, la lettura e i dialoghi."),
     ("seconda-media", "Seconda media", 7, "Inglese seconda media: il present perfect con since e for, present perfect o past simple, il past continuous, il periodo ipotetico di primo tipo, gli avverbi, le relative, i modali, la lettura e i dialoghi."),
     ("terza-media", "Terza media", 8, "Inglese terza media: il present perfect continuous, il past perfect, il passivo, il periodo ipotetico di secondo tipo, il discorso indiretto, -ing o to, le question tags, i falsi amici e la comprensione di testi – verso il livello A2 e la prova INVALSI."),
     ("prima-liceo", "Prima liceo", 9, "Inglese prima liceo: il periodo ipotetico di terzo tipo, il passivo in tutti i tempi, le domande indirette, i participi, i connettivi, i phrasal verbs, la formazione delle parole, i testi informativi e le e-mail formali."),
     ("seconda-liceo", "Seconda liceo", 10, "Inglese seconda liceo: ripasso dei tempi, i modali al passato, I wish e if only, il periodo ipotetico, le collocazioni, gli errori tipici degli italiani, i testi argomentativi e la mediazione – livello B1."),
     ("terza-liceo", "Terza liceo", 11, "Inglese terza liceo: future perfect e future continuous, il periodo ipotetico misto, It’s time e I’d rather, i verbi introduttivi, il lessico della globalizzazione e i connettivi del testo argomentativo."),
     ("quarta-liceo", "Quarta liceo", 12, "Inglese quarta liceo: l’inversione, le frasi scisse, il passivo con i verbi dichiarativi, il lessico dell’economia, i testi complessi di livello B2, la mediazione e l’argomentazione."),
     ("quinta-liceo", "Quinta liceo", 13, "Inglese quinta liceo: ripasso di tempi verbali, periodo ipotetico, sintassi, discorso indiretto e passivo, il lessico per l’esame, gli errori da evitare, la mediazione e la produzione scritta – per l’esame di Stato e il livello B2.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "it" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "it" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "it" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "it", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "it", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "it" and g["subject"] == "english"}))
