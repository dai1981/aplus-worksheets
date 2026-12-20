# -*- coding: utf-8 -*-
"""Adds the Italian driving theory test (it/quiz-patente) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "it", "quiz-patente", "Quiz patente", 7
INTRO = ("Domande di esercitazione per l’esame di teoria della patente B: segnaletica, norme di comportamento, conducente e sicurezza. "
         "Domande originali, non i quiz ministeriali ufficiali. 1000 domande per argomento, con risposte e spiegazioni.")
GRADES = [
    ("segnaletica", "Segnaletica", "Segnali di pericolo, di precedenza, di divieto, di obbligo e di indicazione, semafori, segnali degli agenti e segnaletica orizzontale: 1000 domande per argomento, dal livello base a quello dell’esame."),
    ("norme-di-comportamento", "Norme di comportamento", "Precedenza e incroci, velocità e distanze, sorpasso e autostrada, fermata e sosta: 1000 domande per argomento."),
    ("conducente-e-sicurezza", "Conducente e sicurezza", "Patente e punti, alcol e distrazioni, passeggeri e utenti vulnerabili, luci, incidenti ed equipaggiamento: 1000 domande per argomento."),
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
