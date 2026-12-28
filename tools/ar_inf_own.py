# -*- coding: utf-8 -*-
"""Argentina / Educación Digital: palabras de España y concordancias que quedaban en las unidades. Idempotente.
   Ejecutar después de ar_inf.py; luego python3 tools/apply_distractors.py."""
import glob, re
R = [("computadoras conectados en red que trabajan juntos", "computadoras conectadas en red que trabajan juntas"), ("computadoras conectados", "computadoras conectadas"), ("carpetas dla computadora", "carpetas de la computadora"),
     ("www.ejemplo.es", "www.museo.example"), ("la media de dos notas", "el promedio de dos notas"), ("La salida es la media", "La salida es el promedio"), ("Como la media puede tener", "Como el promedio puede tener"), ("salida: la media", "salida: el promedio"),
     ("<b>comprueba</b>: quién", "<b>comprobá</b>: quién"), ("Diseña para quien lo va a usar", "Diseñá para quien lo va a usar"), ("El cortafuegos", "El firewall"), ("el cortafuegos", "el firewall"), ("un cortafuegos", "un firewall"), ("cortafuegos", "firewall"), ("Cortafuegos", "Firewall"),
     ("una foto que he encontrado", "una foto que encontré"), ("Un modelo ha acertado", "Un modelo acertó"), ("porque se ha ejecutado", "porque se ejecutó"), ("comprueba que han llegado todos", "comprueba que llegaron todos"), ("los científicos han demostrado", "los científicos demostraron"), ("Si te lo ha enviado un amigo", "Si te lo mandó un amigo"),
     ("es un fallo al escribir", "es un error al escribir"), ("y la respuesta vuelve por el mismo camino", "y la respuesta vuelve por la red, a veces por otro camino")]
n = 0
for f in glob.glob("content/ar/educacion-digital/*/*.json"):
    s = o = open(f, encoding="utf-8").read()
    for a, b in R: s = s.replace(a, b)
    if s != o: open(f, "w", encoding="utf-8").write(s); n += 1
print("changed", n)
