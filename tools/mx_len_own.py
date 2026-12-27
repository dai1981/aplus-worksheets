# -*- coding: utf-8 -*-
"""México / Español: palabras y lugares de España que quedaban en las unidades. «Llana» → «grave», como en los libros de la SEP. Idempotente.
   Ejecutar después de mx_len.py; luego python3 tools/apply_distractors.py."""
import glob, re
R = [("El río Ebro", "El río Balsas"), ("el río Ebro", "el río Balsas"), ("Ebro", "Balsas"), ("por Zaragoza", "por Guerrero"), ("una cometa azul", "un papalote azul"), ("una cometa", "un papalote"), ("un cubo amarillo", "una cubeta amarilla"),
     ("bombill", "ventanill"), ("bombiy", "ventaniy"), ("La b tiene la barriga", "La b tiene la panza"), ("llevamos un cubo", "llevamos una cubeta"),
     ("La pastel fue hecha", "El pastel fue hecho"), ("sujeto, fue hecha, por", "sujeto, fue hecho, por"), ("pastel fue hecha", "pastel fue hecho"),
     ("los deberes deberían ser más cortos", "la tarea debería ser más corta"), ("pocos deberes", "poca tarea"), ("los deberes", "la tarea"), ("la piscina", "la alberca"),
     ("no alcanza el autobús", "no alcanza el camión"), ("perdió el autobús", "perdió el camión"), ("Se alquila apartamento", "Se renta departamento"), ("Se alquilan habitaciones", "Se rentan cuartos")]
n = 0
for f in glob.glob("content/mx/espanol/*/*.json"):
    s = o = open(f, encoding="utf-8").read()
    for a, b in R: s = s.replace(a, b)
    if "la-formacion-de-palabras" in f: s = s.replace("DNI", "ADN")
    if "los-textos-periodisticos" in f: s = s.replace("entradilla", "entrada").replace("Entradilla", "Entrada").replace("el «entrada»", "la «entrada»").replace("el <b>entrada", "la <b>entrada")
    if "4-primaria/adverbios" in f: s = s.replace('"deberes"', '"tarea"').replace("autobús", "camión")
    if "4-primaria/sujeto" in f: s = s.replace("Zaragoza", "Guerrero")
    s = s.replace("Zaragoza", "Zacatecas").replace("Málaga", "Mérida").replace("málaga", "mérida").replace("zaragoza", "zacatecas")
    s = re.sub(r"\bllana(s?)\b", lambda m: "graves" if m[1] else "grave", s); s = re.sub(r"\bLlana(s?)\b", lambda m: "Graves" if m[1] else "Grave", s)
    if s != o: open(f, "w", encoding="utf-8").write(s); n += 1
print("changed", n)
