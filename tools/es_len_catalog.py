# -*- coding: utf-8 -*-
"""catalog.json に España / Lengua Castellana y Literatura の教科と学年を足す（content/es/lengua にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "es", "slug": "lengua", "name": "Lengua Castellana y Literatura",
        "intro": "Una lección breve, 100 ejercicios corregidos al momento y una ficha para imprimir, de 1.º de Primaria a 2.º de Bachillerato.\nFichas de Lengua con soluciones según la LOMLOE: ortografía (b y v, g y j, h, la tilde), gramática (el sustantivo, el verbo, la oración y sus complementos), léxico, comprensión lectora y literatura. Para cada tema, una lección corta, 100 ejercicios con corrección inmediata y una ficha para imprimir (A4).",
        "sort": 0}
G = [("1-primaria", "1.º de Primaria", 1, "Lengua 1.º de Primaria: el abecedario, las sílabas, mayúsculas y punto, el nombre y el artículo, singular y plural, la oración y comprensión lectora."),
     ("2-primaria", "2.º de Primaria", 2, "Lengua 2.º de Primaria: orden alfabético, masculino y femenino, el adjetivo, el verbo en pasado, presente y futuro, c y qu, g y gu, r y rr, sinónimos y antónimos."),
     ("3-primaria", "3.º de Primaria", 3, "Lengua 3.º de Primaria: el sustantivo, los grados del adjetivo, los determinantes, los pronombres, el verbo, la sílaba tónica, la b y la v, tipos de oraciones, prefijos y sufijos."),
     ("4-primaria", "4.º de Primaria", 4, "Lengua 4.º de Primaria: sujeto y predicado, tiempos simples y compuestos, reglas de acentuación, la g y la j, la h, adverbios y preposiciones, palabras derivadas y compuestas y la narración."),
     ("5-primaria", "5.º de Primaria", 5, "Lengua 5.º de Primaria: los modos verbales, verbos irregulares, diptongo e hiato, la tilde diacrítica, la ll y la y, signos de puntuación, palabras homófonas, el poema y los géneros literarios."),
     ("6-primaria", "6.º de Primaria", 6, "Lengua 6.º de Primaria: los complementos del verbo, oraciones copulativas y predicativas, voz activa y pasiva, conjunciones, porque y por qué, recursos literarios, tipos de textos y las lenguas de España."),
     ("1-eso", "1.º de ESO", 7, "Lengua 1.º de ESO: categorías gramaticales, el sintagma, formas no personales del verbo, el sujeto, la acentuación, la formación de palabras, las funciones del lenguaje y las figuras literarias."),
     ("2-eso", "2.º de ESO", 8, "Lengua 2.º de ESO: los complementos del verbo, impersonales y pasivas reflejas, la oración simple, la métrica, relaciones semánticas, casos especiales de tilde, el texto argumentativo y los subgéneros literarios."),
     ("3-eso", "3.º de ESO", 9, "Lengua 3.º de ESO: coordinadas, yuxtapuestas y subordinadas, perífrasis verbales, cohesión y marcadores, variedades de la lengua y la literatura medieval, renacentista y barroca."),
     ("4-eso", "4.º de ESO", 10, "Lengua 4.º de ESO: subordinadas sustantivas, de relativo y adverbiales, textos periodísticos y la literatura desde la Ilustración hasta la Generación del 27 y la posguerra."),
     ("1-bachillerato", "1.º de Bachillerato", 11, "Lengua Castellana y Literatura I: la oración compuesta, los valores de se y de que, propiedades del texto, formas del discurso y la literatura del Siglo de Oro y del siglo XIX."),
     ("2-bachillerato", "2.º de Bachillerato", 12, "Lengua Castellana y Literatura II (PAU): funciones de las subordinadas, el comentario de texto, el significado y el léxico, la argumentación y la literatura del siglo XX en España e Hispanoamérica.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "es" and s["slug"] == "lengua" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "es" and s["slug"] == "lengua") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "es" and g["subject"] == "lengua"}
base = os.path.join(HERE, "..", "content", "es", "lengua")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "es", "subject": "lengua", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
