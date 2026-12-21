# -*- coding: utf-8 -*-
"""Adds the Mexican driving licence theory test practice (mx/examen-de-manejo) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "mx", "examen-de-manejo", "Examen de manejo", 6
INTRO = ("Práctica para el examen teórico de la licencia de manejo de automovilista: señales de tránsito, reglas de tránsito y manejo seguro. "
         "Las preguntas se escribieron para este sitio (no son las del examen oficial de tu estado) y se basan en la Ley General de Movilidad y Seguridad Vial "
         "y en la NOM-034-SCT2-2011; cada tema tiene 1000 preguntas con respuestas y explicaciones. Revisa también el reglamento de tránsito de tu estado.")
GRADES = [
    ("senales-de-transito", "Señales de tránsito", "Señales preventivas, restrictivas, informativas y de obra, semáforos, agentes y marcas en el pavimento: 1000 preguntas por tema, de lo básico al nivel del examen."),
    ("reglas-de-transito", "Reglas de tránsito", "Velocidad y distancia, preferencia y glorietas, rebase y carreteras, vueltas y estacionamiento: 1000 preguntas por tema."),
    ("manejo-seguro", "Manejo seguro y responsabilidad", "Licencia y documentos, alcohol y celular, cinturón y niños, emergencias, clima y mantenimiento: 1000 preguntas por tema."),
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
