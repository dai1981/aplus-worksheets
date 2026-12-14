# -*- coding: utf-8 -*-
"""catalog.json に México / Español の教科と学年を足す（content/mx/espanol にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "mx", "slug": "espanol", "name": "Español",
        "intro": "Cada tema trae una explicación corta, 100 preguntas que se califican al instante y una hoja para imprimir, de 1.er grado de primaria a bachillerato.\nEjercicios de Español con respuestas: ortografía (b y v, g y j, h, acentos), gramática (el sustantivo, el verbo, la oración y sus complementos, oraciones compuestas), vocabulario, comprensión lectora, textos y literatura. Los temas siguen el campo formativo Lenguajes de los Programas sintéticos de la Nueva Escuela Mexicana y Lengua y Comunicación del MCCEMS, y sirven para practicar en clase y repasar en casa.",
        "sort": 0}
G = [("1-primaria", "1.er grado de primaria", 1, "Español de 1.er grado de primaria: el abecedario, las sílabas, mayúsculas y punto, el nombre y el artículo, singular y plural, la oración y comprensión lectora."),
     ("2-primaria", "2.º grado de primaria", 2, "Español de 2.º grado de primaria: orden alfabético, masculino y femenino, el adjetivo, el verbo, c y qu, g y gu, r y rr, sinónimos y antónimos y comprensión lectora."),
     ("3-primaria", "3.er grado de primaria", 3, "Español de 3.er grado de primaria: el sustantivo, grados del adjetivo, determinantes, pronombres, el verbo, la sílaba tónica, b y v, tipos de oraciones, prefijos y sufijos."),
     ("4-primaria", "4.º grado de primaria", 4, "Español de 4.º grado de primaria: sujeto y predicado, tiempos simples y compuestos, reglas de acentuación, g y j, la h, adverbios y preposiciones, palabras derivadas y compuestas y la narración."),
     ("5-primaria", "5.º grado de primaria", 5, "Español de 5.º grado de primaria: modos verbales, verbos irregulares, diptongo e hiato, acento diacrítico, ll y y, signos de puntuación, palabras homófonas, el poema y los géneros literarios."),
     ("6-primaria", "6.º grado de primaria", 6, "Español de 6.º grado de primaria: complementos del verbo, oraciones copulativas y predicativas, voz activa y pasiva, conjunciones, porque y por qué, recursos literarios y tipos de textos."),
     ("1-secundaria", "1.er grado de secundaria", 7, "Español de 1.er grado de secundaria: categorías gramaticales, el sintagma, formas no personales del verbo, el sujeto, la acentuación, formación de palabras, funciones del lenguaje y figuras literarias."),
     ("2-secundaria", "2.º grado de secundaria", 8, "Español de 2.º grado de secundaria: complementos del verbo, impersonales y pasivas reflejas, la oración simple, la métrica, relaciones semánticas, acentuación especial, el texto argumentativo y los subgéneros literarios."),
     ("3-secundaria", "3.er grado de secundaria", 9, "Español de 3.er grado de secundaria: oraciones coordinadas, yuxtapuestas y subordinadas (sustantivas, de relativo y adverbiales), perífrasis verbales, cohesión y marcadores, y textos periodísticos."),
     ("lengua-y-comunicacion-1", "Lengua y Comunicación I", 10, "Lengua y Comunicación I (bachillerato, MCCEMS): propiedades del texto, formas del discurso y la oración compuesta."),
     ("lengua-y-comunicacion-2", "Lengua y Comunicación II", 11, "Lengua y Comunicación II (bachillerato, MCCEMS): los valores de se y de que, las funciones de las subordinadas y el significado y el léxico."),
     ("lengua-y-comunicacion-3", "Lengua y Comunicación III", 12, "Lengua y Comunicación III (bachillerato, MCCEMS): el comentario de texto, la argumentación y la literatura hispanoamericana.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "mx" and s["slug"] == "espanol" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "mx" and s["slug"] == "espanol") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "mx" and g["subject"] == "espanol"}
base = os.path.join(HERE, "..", "content", "mx", "espanol")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "mx", "subject": "espanol", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
