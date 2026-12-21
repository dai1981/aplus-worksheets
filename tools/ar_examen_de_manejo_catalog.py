# -*- coding: utf-8 -*-
"""Adds the Argentine driving licence theory test practice (ar/examen-de-manejo) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "ar", "examen-de-manejo", "Examen de manejo", 6
INTRO = ("Práctica para el examen teórico de la Licencia Nacional de Conducir clase B: señales de tránsito, reglas de tránsito y manejo seguro. "
         "Las preguntas se escribieron para este sitio (no son las del examen oficial de tu municipio) y se basan en la Ley Nacional de Tránsito 24.449, "
         "su reglamentación y la Ley 27.714 de alcohol cero; cada tema tiene 1000 preguntas con respuestas y explicaciones.")
GRADES = [
    ("senales-de-transito", "Señales de tránsito", "Señales preventivas, reglamentarias, informativas y transitorias, semáforos, agentes y marcas en el pavimento: 1000 preguntas por tema, de lo básico al nivel del examen."),
    ("reglas-de-transito", "Reglas de tránsito", "Velocidad y distancia, prioridad de paso y rotondas, adelantamiento y rutas, giros y estacionamiento: 1000 preguntas por tema."),
    ("manejo-seguro", "Manejo seguro y responsabilidad", "Licencia y documentos, alcohol cero y celular, cinturón y niños, emergencias, clima y mantenimiento: 1000 preguntas por tema."),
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
