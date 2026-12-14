# -*- coding: utf-8 -*-
"""catalog.json に Argentina / Lengua の教科と学年を足す（content/ar/lengua にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "ar", "slug": "lengua", "name": "Lengua",
        "intro": "Cada tema trae una explicación corta, 100 preguntas que se corrigen al instante y una ficha para imprimir, de 1.er grado a 6.º año.\nEjercicios de Lengua con respuestas: ortografía (b y v, g y j, h, tildes), gramática (el sustantivo, el verbo con voseo, la oración y sus complementos, oraciones compuestas), vocabulario, comprensión lectora, textos y literatura. Los temas siguen los Núcleos de Aprendizajes Prioritarios (NAP) de Lengua y de Lengua y Literatura, y sirven para practicar en clase y repasar en casa.",
        "sort": 0}
G = [("1-grado", "1.er grado", 1, "Lengua de 1.er grado: el abecedario, las sílabas, mayúsculas y punto, el nombre y el artículo, singular y plural, la oración y comprensión lectora."),
     ("2-grado", "2.º grado", 2, "Lengua de 2.º grado: orden alfabético, masculino y femenino, el adjetivo, el verbo, c y qu, g y gu, r y rr, sinónimos y antónimos y comprensión lectora."),
     ("3-grado", "3.er grado", 3, "Lengua de 3.er grado: el sustantivo, grados del adjetivo, determinantes, pronombres, el verbo (vos cantás), la sílaba tónica, b y v, tipos de oraciones, prefijos y sufijos."),
     ("4-grado", "4.º grado", 4, "Lengua de 4.º grado: sujeto y predicado, tiempos simples y compuestos, reglas de tildación, g y j, la h, adverbios y preposiciones, palabras derivadas y compuestas y la narración."),
     ("5-grado", "5.º grado", 5, "Lengua de 5.º grado: modos verbales (imperativo con vos), verbos irregulares, diptongo e hiato, tilde diacrítica, ll y y, signos de puntuación, palabras homófonas, el poema y los géneros literarios."),
     ("6-grado", "6.º grado", 6, "Lengua de 6.º grado: complementos del verbo, oraciones copulativas y predicativas, voz activa y pasiva, conjunciones, porque y por qué, recursos literarios y tipos de textos."),
     ("1-ano", "1.er año", 7, "Lengua de 1.er año: clases de palabras, el sintagma, formas no personales del verbo, el sujeto, la tildación, formación de palabras, funciones del lenguaje y figuras literarias."),
     ("2-ano", "2.º año", 8, "Lengua de 2.º año: complementos del verbo, impersonales y pasivas con se, la oración simple, la métrica, relaciones semánticas, casos especiales de tilde, el texto argumentativo y los subgéneros literarios."),
     ("3-ano", "3.er año", 9, "Lengua de 3.er año: oraciones coordinadas, yuxtapuestas y subordinadas, perífrasis verbales, cohesión y conectores, proposiciones sustantivas y de relativo."),
     ("4-ano", "4.º año", 10, "Lengua y Literatura de 4.º año: proposiciones adverbiales, textos periodísticos, propiedades del texto, formas del discurso y la oración compuesta."),
     ("5-ano", "5.º año", 11, "Lengua y Literatura de 5.º año: los valores de se y de que, las funciones de las proposiciones y el significado y el léxico."),
     ("6-ano", "6.º año", 12, "Lengua y Literatura de 6.º año: el comentario de texto, la argumentación y la literatura hispanoamericana.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "ar" and s["slug"] == "lengua" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "ar" and s["slug"] == "lengua") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "ar" and g["subject"] == "lengua"}
base = os.path.join(HERE, "..", "content", "ar", "lengua")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "ar", "subject": "lengua", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
