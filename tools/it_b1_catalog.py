# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Italian instructions (country it) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "it"
SUBJ = [
    ("dtz", "DTZ di tedesco (Deutsch-Test für Zuwanderer)",
     "Preparazione al test di tedesco per le persone immigrate (DTZ, A2–B1), spiegata in italiano: lettura di cartelli, annunci, avvisi e lettere, "
     "Sprachbausteine, grammatica e lessico, formule fisse per scrivere e parlare. I compiti sono in tedesco, come all’esame. 1000 domande con soluzioni per tema.",
     [("lettura", "Lettura", "Cartelli e tabelloni, annunci, avvisi e lettere: 1000 domande di lettura in tedesco per tema, spiegate in italiano, dalle più facili al livello dell’esame."),
      ("sprachbausteine-grammatica-e-lessico", "Sprachbausteine, grammatica e lessico",
       "Lettere con lacune, verbi e tempi, ordine delle parole e connettivi, articoli, preposizioni e aggettivi, lessico quotidiano: 1000 domande per tema."),
      ("produzione-scritta-e-orale", "Produzione scritta e orale", "Scrivere lettere ed e-mail, espressioni della vita quotidiana, pianificare e discutere insieme: 1000 domande per tema.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (tedesco)",
     "Preparazione al Goethe-Zertifikat B1 di tedesco, spiegata in italiano: le cinque parti del modulo di lettura, grammatica e lessico del B1, formule fisse "
     "per scrivere e parlare. I compiti sono in tedesco, come all’esame. 1000 domande con soluzioni per tema.",
     [("lettura", "Lettura", "Parti da 1 a 5: blog ed e-mail, articoli di giornale, annunci, opinioni e regole, e un test misto: 1000 domande per parte."),
      ("grammatica", "Grammatica", "Perfekt e Präteritum, subordinate e connettivi, relative, passivo e Konjunktiv II, verbi con preposizione, aggettivi e preposizioni: 1000 domande per tema."),
      ("lessico", "Lessico", "Casa, acquisti e tempo libero; lavoro, uffici e salute; espressioni fisse e formazione delle parole: 1000 domande per tema."),
      ("produzione-scritta-e-orale", "Produzione scritta e orale", "E-mail e lettere, pianificare insieme, presentazione e discussione: 1000 domande per tema.")]),
]


def main():
    c = json.load(open(CAT))
    top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
    for i, (slug, name, intro, grades) in enumerate(SUBJ):
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": top + 1 + i})
        n = 0
        for j, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": j})
                n += 1
        print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
