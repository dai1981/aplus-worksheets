# -*- coding: utf-8 -*-
"""catalog.json に España / Inglés の教科と学年を足す（content/es/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "es", "slug": "english", "name": "Inglés",
        "intro": "Cada tema trae una explicación corta, 100 preguntas que se corrigen al instante y fichas para imprimir, de 3.º de Primaria a 2.º de Bachillerato.\nFichas de inglés con soluciones de 3.º de Primaria a 2.º de Bachillerato: cada tema tiene una explicación breve en español, 100 preguntas tipo test de gramática, vocabulario, comprensión lectora y comunicación que se corrigen al momento, y fichas en A4 para imprimir. Los temas siguen la materia Lengua Extranjera de la LOMLOE (Real Decreto 157/2022 para Primaria, 217/2022 para la ESO y 243/2022 para Bachillerato) y sirven para practicar en clase, repasar en casa y preparar los exámenes y la PAU.",
        "sort": 3}
G = [("3-primaria", "3.º de Primaria", 3, "Inglés de 3.º de Primaria: las primeras palabras y frases – saludar y presentarse, los números del 1 al 20, colores, ropa, animales, la familia y el cuerpo. Muchas imágenes y preguntas muy cortas."),
     ("4-primaria", "4.º de Primaria", 4, "Inglés de 4.º de Primaria: material escolar y asignaturas, comida y bebidas, el tiempo y las estaciones, los números hasta el 100 y la hora. Vocabulario con preguntas cortas."),
     ("5-primaria", "5.º de Primaria", 5, "Inglés de 5.º de Primaria: el verbo be, have got y can, la casa y sus habitaciones, aficiones, la ciudad y el transporte, y las compras y los precios."),
     ("6-primaria", "6.º de Primaria", 6, "Inglés de 6.º de Primaria: pronombres y be, have got, el plural, a/an y this/that, palabras interrogativas, lectura de textos cortos y diálogos cotidianos."),
     ("1-eso", "1.º de ESO", 7, "Inglés de 1.º de ESO: posesivos y ’s, present simple en afirmación, negación y pregunta, adverbios de frecuencia, can, preposiciones, la hora y las fechas, vocabulario y lectura."),
     ("2-eso", "2.º de ESO", 8, "Inglés de 2.º de ESO: present continuous, simple past (be, verbos regulares e irregulares, did), some y any, comparativos y superlativos, el futuro, pronombres, vocabulario, lectura y diálogos."),
     ("3-eso", "3.º de ESO", 9, "Inglés de 3.º de ESO: present perfect con since y for, present perfect o simple past, past continuous, condicional tipo 1, adverbios, oraciones de relativo, modales, voz pasiva, lectura y diálogos."),
     ("4-eso", "4.º de ESO", 10, "Inglés de 4.º de ESO: present perfect continuous, past perfect, condicionales tipo 2 y 3, estilo indirecto, gerundio e infinitivo, question tags, voz pasiva, participios, conectores, phrasal verbs, falsos amigos y cartas formales."),
     ("1-bachillerato", "1.º de Bachillerato", 11, "Inglés de 1.º de Bachillerato: repaso de tiempos, modales en pasado, I wish, condicionales mixtos, future perfect, It’s time y had better, verbos introductorios, colocaciones, errores frecuentes, textos argumentativos y conectores para redacciones."),
     ("2-bachillerato", "2.º de Bachillerato", 12, "Inglés de 2.º de Bachillerato: inversión, oraciones de énfasis, pasiva con verbos de opinión, vocabulario de economía, textos complejos y preparación para la PAU: gramática, vocabulario, errores a evitar y redacción.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "es" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "es" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "es" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "es", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "es", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "es" and g["subject"] == "english"}))
