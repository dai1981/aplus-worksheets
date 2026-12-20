# -*- coding: utf-8 -*-
"""Adds the Spanish driving theory test (es/test-dgt) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "es", "test-dgt", "Test DGT", 7
INTRO = ("Preguntas de práctica para el examen teórico del permiso B: señales, normas de circulación, conductor y seguridad. "
         "Preguntas propias, no los test oficiales de la DGT. 1000 preguntas por tema, con respuestas y explicaciones.")
GRADES = [
    ("senales", "Señales", "Señales de peligro, de prioridad, de prohibición, de obligación y de indicación, semáforos, agentes y marcas viales: 1000 preguntas por tema, del nivel básico al del examen."),
    ("normas-de-circulacion", "Normas de circulación", "Prioridad e intersecciones, velocidad y distancias, adelantamiento, autopistas y autovías, parada y estacionamiento: 1000 preguntas por tema."),
    ("conductor-y-seguridad", "Conductor y seguridad", "Permiso por puntos, alcohol y distracciones, ocupantes y usuarios vulnerables, alumbrado, emergencias y vehículo: 1000 preguntas por tema."),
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
