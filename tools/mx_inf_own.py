# -*- coding: utf-8 -*-
"""México / Cultura Digital: palabras de España y concordancias que quedaban en las unidades. Idempotente.
   Ejecutar después de mx_inf.py; luego python3 tools/apply_distractors.py."""
import glob, re
R = [("computadoras conectados en red que trabajan juntos", "computadoras conectadas en red que trabajan juntas"), ("computadoras conectados", "computadoras conectadas"), ("carpetas dla computadora", "carpetas de la computadora"),
     ("la gobierno digital", "el gobierno digital"), ("www.ejemplo.es", "www.museo.example"), ("ejemplo.es", "museo.example"), ("fáciles de pulsar", "fáciles de tocar"), ("&#39;ordenador&#39;", "&#39;guardador&#39;"),
     ("El cortafuegos", "El firewall"), ("el cortafuegos", "el firewall"), ("un cortafuegos", "un firewall"), ("cortafuegos", "firewall"), ("Cortafuegos", "Firewall"),
     ("los fallos", "las fallas"), ("un fallo al escribir", "un error al escribir"), ("habitación", "recámara"), ("calificación&nbsp;", "calificación ")]
n = 0
for f in glob.glob("content/mx/cultura-digital/*/*.json"):
    s = o = open(f, encoding="utf-8").read()
    for a, b in R: s = s.replace(a, b)
    if s != o: open(f, "w", encoding="utf-8").write(s); n += 1
print("changed", n)
