# -*- coding: utf-8 -*-
"""Adds the Brazilian driving theory test (br/simulado-detran) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "br", "simulado-detran", "Simulado Detran", 7
INTRO = ("Questões de prática para a prova teórica do Detran (categoria B): sinalização, legislação de trânsito, direção defensiva e cidadania. "
         "Questões próprias, não as oficiais do Detran. 1000 questões por tema, com respostas e explicações.")
GRADES = [
    ("sinalizacao", "Sinalização", "Placas de regulamentação, de advertência e de indicação, semáforos, gestos e apito do agente e marcas viárias: 1000 questões por tema, do básico ao nível da prova."),
    ("legislacao-de-transito", "Legislação de trânsito", "Preferência e cruzamentos, velocidade e distância, ultrapassagem e circulação, parada e estacionamento: 1000 questões por tema."),
    ("direcao-defensiva-e-cidadania", "Direção defensiva e cidadania", "Habilitação e penalidades, Lei Seca e direção defensiva, primeiros socorros, meio ambiente e mecânica: 1000 questões por tema."),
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
