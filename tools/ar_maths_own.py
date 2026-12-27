# -*- coding: utf-8 -*-
"""Argentina / Matemática: lo que quedaba del español de España → español rioplatense (perfecto simple, birome, monopatín, verdulería…). También en "more". Idempotente.
   Ejecutar después de ar_run.py mat y more_build.py; luego python3 tools/apply_distractors.py."""
import base64, glob, gzip, json, re
B, N = r"(?<![\wáéíóúñÁÉÍÓÚÑ])", r"(?![\wáéíóúñ])"
R = []
def w(a, b):
    for x, y in ((a, b), (a[0].upper() + a[1:], b[0].upper() + b[1:])): R.append((re.compile(B + re.escape(x) + N), y))
for a, b in (("un bolígrafo", "una birome"), ("el bolígrafo", "la birome"), ("los bolígrafos", "las biromes"), ("cuántos bolígrafos", "cuántas biromes"), ("dos bolígrafos", "dos biromes"), ("bolígrafos", "biromes"), ("bolígrafo", "birome"),
             ("patinetes", "monopatines"), ("patinete", "monopatín"), ("una furgoneta", "una camioneta"), ("furgoneta", "camioneta"), ("conchas", "caracolas"), ("concha", "caracola"), ("frutería", "verdulería"),
             ("un instituto", "una escuela"), ("al instituto", "a la escuela"), ("el instituto", "la escuela"), ("instituto", "escuela"), ("a partes iguales", "en partes iguales"),
             ("los balones", "las pelotas"), ("un balón", "una pelota"), ("el balón", "la pelota"), ("balones", "pelotas"), ("balón", "pelota"), ("una cometa", "un barrilete"), ("la cometa", "el barrilete"), ("cometa", "barrilete"),
             ("unidades de millar", "unidades de mil"), ("decenas de millar", "decenas de mil"), ("centenas de millar", "centenas de mil"), ("unidad de millar", "unidad de mil"), ("decena de millar", "decena de mil"), ("centena de millar", "centena de mil"), ("millares", "miles"), ("cuántos pelotas", "cuántas pelotas"), ("barrilete está atada", "barrilete está atado"), ("ordenada en el origen", "ordenada al origen"), ("la desviación típica", "el desvío estándar"), ("desviación típica", "desvío estándar"), ("de el desvío", "del desvío"), ("a el desvío", "al desvío"),
             ("un piso", "un departamento"), ("ESPAÑA", "TAMAÑO"), ("Comunidad Valenciana tiene", "Un país imaginario tiene"),
             # pretérito perfecto simple
             ("se ha sacado", "se sacó"), ("ha sacado", "sacó"), ("que menos veces ha salido", "que menos veces salió"), ("que más veces ha salido", "que más veces salió"), ("ha salido", "salió"), ("se han recorrido", "se recorrieron"), ("han recorrido", "recorrieron"),
             ("se ha anotado", "se anotó"), ("se han recogido", "se juntaron"), ("ha durado", "duró"), ("ha recorrido", "recorrió"), ("se han hecho", "se hicieron"), ("han comido", "comieron"), ("ha volado", "voló"), ("ha hecho", "hizo"), ("ha ahorrado", "ahorró"),
             ("ha girado", "giró"), ("ha acertado", "acertó"), ("han pintado", "pintaron"), ("ha comprado", "compró"), ("se ha aplicado", "se aplicó"), ("ha redondeado", "redondeó"), ("hemos repartido", "repartimos"), ("se han ocupado", "se ocuparon"),
             ("han quedado", "quedaron"), ("hemos andado", "caminamos"), ("han aprobado", "aprobaron"), ("ha aprobado", "aprobó"), ("se ha movido", "se movió"), ("ha vendido", "vendió"), ("has respondido", "respondiste"), ("hemos hecho", "hicimos"),
             ("he pensado", "pensé"), ("ha ocurrido", "ocurrió"), ("ha llegado", "llegó")):
    w(a, b)
KEEP = ("slug", "country", "subject", "grade", "standard_url", "pdf_url", "updated")
def t(x):
    for r, b in R: x = r.sub(b, x)
    return x
def walk(o, k=None):
    if k in KEEP: return o
    if isinstance(o, dict): return {a: (o[a] if a == "more" else walk(b, a)) for a, b in o.items()}
    if isinstance(o, list): return [walk(b) for b in o]
    return t(o) if isinstance(o, str) else o
def main():
    nf = 0
    for f in sorted(glob.glob("content/ar/matematica/*/*.json")):
        s = open(f, encoding="utf-8").read(); d = json.loads(s); e = walk(d)
        if d.get("more"):
            m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); m2 = walk(m)
            for st in m2:
                for i in st:
                    if len(set(i["c"])) < len(i["c"]): print("DUP more", f, i["q"], i["c"])
            if m2 != m: e["more"] = base64.b64encode(gzip.compress(json.dumps(m2, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
        for st in e["sets"]:
            for i in st["items"]:
                if len(set(i["c"])) < 4: print("DUP", f, i["q"], i["c"])
        if e != d:
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if s.startswith("{\n ") else None) + ("\n" if s.endswith("\n") else "")); nf += 1
    print("changed", nf)
if __name__ == "__main__": main()
