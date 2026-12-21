# -*- coding: utf-8 -*-
"""Adds the Spanish CCSE practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "es", "ccse", "Prueba CCSE", 8
INTRO = ("Preguntas de práctica para la prueba CCSE (conocimientos constitucionales y socioculturales de España) del Instituto Cervantes, "
         "que se pide para la nacionalidad española: gobierno y participación, derechos y deberes, organización territorial y geografía, "
         "cultura e historia y sociedad española. 1000 preguntas por tema, con respuestas y explicaciones.")
GRADES = [
    ("gobierno-legislacion-y-participacion", "Gobierno, legislación y participación ciudadana", "Constitución y Corona, Cortes Generales y Gobierno, elecciones y participación: 1000 preguntas por tema, de fácil a nivel de examen."),
    ("derechos-y-deberes", "Derechos y deberes fundamentales", "Derechos fundamentales, deberes de los ciudadanos y servicios de ayuda: 1000 preguntas por tema."),
    ("organizacion-territorial-y-geografia", "Organización territorial y geografía", "Comunidades autónomas y provincias, ríos, montañas, islas y países vecinos: 1000 preguntas por tema."),
    ("cultura-e-historia", "Cultura e historia de España", "Historia, arte, literatura y ciencia, fiestas, tradiciones y gastronomía: 1000 preguntas por tema."),
    ("sociedad-espanola", "Sociedad española", "Trabajo e impuestos, educación y sanidad, vivienda y trámites: 1000 preguntas por tema."),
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
