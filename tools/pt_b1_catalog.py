# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Portuguese instructions (country br) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "br"
SUBJ = [
    ("dtz", "DTZ de alemão (Deutsch-Test für Zuwanderer)",
     "Preparação para a prova de alemão para imigrantes (DTZ, A2–B1), explicada em português: leitura de placas, anúncios, avisos e cartas, "
     "Sprachbausteine, gramática e vocabulário, fórmulas prontas para escrever e falar. As tarefas estão em alemão, como na prova. 1000 questões com gabarito por tema.",
     [("leitura", "Leitura", "Placas e quadros, anúncios, avisos e cartas: 1000 questões de leitura em alemão por tema, explicadas em português, das mais fáceis ao nível da prova."),
      ("sprachbausteine-gramatica-e-vocabulario", "Sprachbausteine, gramática e vocabulário",
       "Cartas com lacunas, verbos e tempos, ordem das palavras e conectores, artigos, preposições e adjetivos, vocabulário do dia a dia: 1000 questões por tema."),
      ("producao-escrita-e-oral", "Produção escrita e oral", "Escrever cartas e e-mails, expressões do dia a dia, planejar e discutir juntos: 1000 questões por tema.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (alemão)",
     "Preparação para o Goethe-Zertifikat B1 de alemão, explicada em português: as cinco partes do módulo de leitura, gramática e vocabulário do B1, fórmulas prontas "
     "para escrever e falar. As tarefas estão em alemão, como na prova. 1000 questões com gabarito por tema.",
     [("leitura", "Leitura", "Partes 1 a 5: blogs e e-mails, artigos de jornal, anúncios, opiniões e regras, e um teste misto: 1000 questões por parte."),
      ("gramatica", "Gramática", "Perfekt e Präteritum, orações subordinadas e conectores, orações relativas, voz passiva e Konjunktiv II, verbos com preposição, adjetivos e preposições: 1000 questões por tema."),
      ("vocabulario", "Vocabulário", "Moradia, compras e lazer; trabalho, órgãos públicos e saúde; expressões fixas e formação de palavras: 1000 questões por tema."),
      ("producao-escrita-e-oral", "Produção escrita e oral", "E-mails e cartas, planejar juntos, apresentação e discussão: 1000 questões por tema.")]),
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
