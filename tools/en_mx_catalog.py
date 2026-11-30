# -*- coding: utf-8 -*-
"""catalog.json に México / Inglés の教科と学年を足す（content/mx/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "mx", "slug": "english", "name": "Inglés",
        "intro": "Cada tema trae una explicación corta, 100 preguntas que se califican al instante y hojas para imprimir, de 3.er grado de primaria a bachillerato.\nEjercicios de inglés con respuestas de 3.er grado de primaria a 3.er año de bachillerato: cada tema tiene una explicación breve en español, 100 preguntas de opción múltiple de gramática, vocabulario, comprensión lectora y comunicación que se revisan al momento, y hojas de trabajo tamaño carta para imprimir. Los temas siguen el campo formativo Lenguajes (inglés) de los Programas sintéticos de la Nueva Escuela Mexicana y el MCCEMS, y sirven para practicar en clase, repasar en casa y preparar exámenes de egreso y de ingreso a la universidad.",
        "sort": 3}
G = [("3-primaria", "3.er grado de primaria", 3, "Inglés de 3.er grado de primaria: las primeras palabras y frases – saludar y presentarse, los números del 1 al 20, colores, ropa, animales, la familia y el cuerpo. Muchas imágenes y preguntas muy cortas."),
     ("4-primaria", "4.º grado de primaria", 4, "Inglés de 4.º grado de primaria: útiles escolares y materias, comida y bebidas, el clima y las estaciones, los números hasta el 100 y la hora. Vocabulario con preguntas cortas."),
     ("5-primaria", "5.º grado de primaria", 5, "Inglés de 5.º grado de primaria: el verbo be, have got y can, la casa y sus cuartos, pasatiempos, la ciudad y el transporte, y las compras y los precios."),
     ("6-primaria", "6.º grado de primaria", 6, "Inglés de 6.º grado de primaria: pronombres y be, have got, el plural, a/an y this/that, palabras interrogativas, lectura de textos cortos y diálogos cotidianos."),
     ("1-secundaria", "1.er grado de secundaria", 7, "Inglés de 1.er grado de secundaria: posesivos y ’s, present simple en afirmación, negación y pregunta, adverbios de frecuencia, can, preposiciones, la hora y las fechas, vocabulario y lectura."),
     ("2-secundaria", "2.º grado de secundaria", 8, "Inglés de 2.º grado de secundaria: present continuous, simple past (be, verbos regulares e irregulares, did), some y any, comparativos y superlativos, el futuro, pronombres, vocabulario, lectura y diálogos."),
     ("3-secundaria", "3.er grado de secundaria", 9, "Inglés de 3.er grado de secundaria: present perfect con since y for, present perfect o simple past, past continuous, condicional tipo 1, adverbios, oraciones de relativo, modales, voz pasiva, lectura y diálogos."),
     ("1-bachillerato", "1.er año de bachillerato", 10, "Inglés de 1.er año de bachillerato: present perfect continuous, past perfect, condicionales tipo 2 y 3, estilo indirecto, gerundio e infinitivo, question tags, voz pasiva, participios, conectores, phrasal verbs, falsos amigos y cartas formales."),
     ("2-bachillerato", "2.º año de bachillerato", 11, "Inglés de 2.º año de bachillerato: repaso de tiempos, modales en pasado, I wish, condicionales mixtos, future perfect, It’s time y had better, verbos introductorios, colocaciones, errores frecuentes, textos argumentativos y conectores para ensayos."),
     ("3-bachillerato", "3.er año de bachillerato", 12, "Inglés de 3.er año de bachillerato: inversión, oraciones de énfasis, pasiva con verbos de opinión, vocabulario de economía, textos complejos y preparación para exámenes de egreso y de ingreso a la universidad: gramática, vocabulario, errores a evitar y escritura.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "mx" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "mx" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "mx" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "mx", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "mx", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "mx" and g["subject"] == "english"}))
