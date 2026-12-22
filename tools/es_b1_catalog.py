# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Spanish instructions (country es) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "es"
SUBJ = [
    ("dtz", "DTZ de alemán (Deutsch-Test für Zuwanderer)",
     "Preparación para el examen de alemán para inmigrantes (DTZ, A2–B1) con explicaciones en español: lectura de carteles, anuncios, avisos y cartas, "
     "Sprachbausteine, gramática y vocabulario, y expresiones hechas para escribir y hablar. Las tareas están en alemán, como en el examen. 1000 preguntas con respuestas en cada tema.",
     [("lectura", "Lectura", "Carteles y paneles, anuncios, avisos y cartas: 1000 preguntas de lectura en alemán en cada tema, con explicaciones en español, de fáciles a nivel de examen."),
      ("sprachbausteine-gramatica-y-vocabulario", "Sprachbausteine, gramática y vocabulario",
       "Huecos en cartas, verbos y tiempos, orden de la frase y conectores, artículos, preposiciones y adjetivos, vocabulario del día a día: 1000 preguntas en cada tema."),
      ("expresion-escrita-y-oral", "Expresión escrita y oral", "Escribir cartas y correos, expresiones cotidianas, planificar y debatir juntos: 1000 preguntas en cada tema.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (alemán)",
     "Preparación para el Goethe-Zertifikat B1 de alemán con explicaciones en español: las cinco partes del módulo de lectura, gramática y vocabulario de B1 y expresiones hechas "
     "para escribir y hablar. Las tareas están en alemán, como en el examen. 1000 preguntas con respuestas en cada tema.",
     [("lectura", "Lectura", "Partes 1 a 5: blogs y correos, artículos de prensa, anuncios, opiniones y normas, y un test mixto: 1000 preguntas en cada parte."),
      ("gramatica", "Gramática", "Perfekt y Präteritum, subordinadas y conectores, oraciones de relativo, pasiva y Konjunktiv II, verbos con preposición, adjetivos y preposiciones: 1000 preguntas en cada tema."),
      ("vocabulario", "Vocabulario", "Vivienda, compras y tiempo libre; trabajo, trámites y salud; expresiones fijas y formación de palabras: 1000 preguntas en cada tema."),
      ("expresion-escrita-y-oral", "Expresión escrita y oral", "Correos y cartas, planificar juntos, presentación y debate: 1000 preguntas en cada tema.")]),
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
