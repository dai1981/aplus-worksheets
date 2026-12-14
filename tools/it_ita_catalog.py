# -*- coding: utf-8 -*-
"""catalog.json に Italia / Italiano の教科と学年を足す（content/it/italiano にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "it", "slug": "italiano", "name": "Italiano",
        "intro": "Una breve lezione, 100 esercizi corretti subito e una scheda da stampare, dalla classe prima alla quinta liceo.\nSchede di italiano con soluzioni dalla primaria al liceo: ortografia, grammatica, analisi grammaticale, logica e del periodo, lessico, testi, poesia e figure retoriche, letteratura da Dante al Novecento e prima prova dell’esame di Stato. Per ogni argomento una breve lezione, 100 esercizi con correzione immediata e una scheda da stampare (A4). Secondo le Indicazioni nazionali.",
        "sort": 0}
G = [("classe-prima", "Classe prima", 1, "Italiano classe prima: alfabeto, vocali e consonanti, le sillabe, c e g dolci e duri, gn, gl e sc, le doppie, maiuscole e punto, con esercizi brevissimi."),
     ("classe-seconda", "Classe seconda", 2, "Italiano classe seconda: l’articolo, maschile e femminile, singolare e plurale, l’h del verbo avere, è ed e, c’è e ci sono, l’apostrofo, cu, qu e cqu."),
     ("classe-terza", "Classe terza", 3, "Italiano classe terza: i nomi, gli aggettivi qualificativi, il presente indicativo, passato, presente e futuro, l’accento, soggetto e predicato, sinonimi e contrari."),
     ("classe-quarta", "Classe quarta", 4, "Italiano classe quarta: le parti del discorso, i pronomi, i tempi dell’indicativo, avverbi e preposizioni, i complementi, nomi alterati, derivati e composti, il testo narrativo e descrittivo."),
     ("classe-quinta", "Classe quinta", 5, "Italiano classe quinta: congiuntivo e condizionale, forma attiva, passiva e riflessiva, l’analisi logica, discorso diretto e indiretto, i tipi di testo, la poesia, lessico e dizionario."),
     ("prima-media", "Prima media", 6, "Italiano prima media: analisi grammaticale, modi e tempi del verbo, aggettivi e pronomi, dubbi ortografici, mito ed epica, favola e fiaba, formazione delle parole."),
     ("seconda-media", "Seconda media", 7, "Italiano seconda media: analisi logica, tempi composti e passato remoto, pronomi relativi, figure retoriche, metrica, testo espositivo e letteratura dalle origini al Settecento."),
     ("terza-media", "Terza media", 8, "Italiano terza media: analisi del periodo, proposizioni subordinate, periodo ipotetico, testo argomentativo, connettivi e la letteratura e la poesia dell’Ottocento e del Novecento."),
     ("prima-liceo", "Prima liceo", 9, "Italiano prima liceo: fonologia e ortografia, morfologia del verbo, analisi logica, l’epica classica, fabula e intreccio, comunicazione e registri."),
     ("seconda-liceo", "Seconda liceo", 10, "Italiano seconda liceo: analisi del periodo, I promessi sposi, il testo poetico, le figure retoriche, le origini della letteratura italiana, il testo argomentativo."),
     ("terza-liceo", "Terza liceo", 11, "Italiano terza liceo: Dante e l’Inferno, Petrarca, Boccaccio e il Decameron, Umanesimo e Rinascimento, Machiavelli, Ariosto e Tasso, la storia della lingua italiana."),
     ("quarta-liceo", "Quarta liceo", 12, "Italiano quarta liceo: il Purgatorio, il Seicento e Galileo, l’Illuminismo, Goldoni e Parini, Foscolo, Manzoni e il Romanticismo, Leopardi."),
     ("quinta-liceo", "Quinta liceo", 13, "Italiano quinta liceo: il Paradiso, Verga, Pascoli e D’Annunzio, Pirandello e Svevo, la poesia e il romanzo del Novecento, le tipologie della prima prova.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "it" and s["slug"] == "italiano" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "it" and s["slug"] == "italiano") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "it" and g["subject"] == "italiano"}
base = os.path.join(HERE, "..", "content", "it", "italiano")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "it", "subject": "italiano", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
