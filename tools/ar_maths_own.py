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
             ("unidades de millar", "unidades de mil"), ("decenas de millar", "decenas de mil"), ("centenas de millar", "centenas de mil"), ("unidad de millar", "unidad de mil"), ("decena de millar", "decena de mil"), ("centena de millar", "centena de mil"), ("millares", "miles"), ("palmos", "cuartas"), ("un palmo", "una cuarta"), ("se añade", "se agrega"), ("añadimos", "agregamos"), ("añadir", "agregar"), ("ortoedros", "prismas rectangulares"), ("ortoedro", "prisma rectangular"), ("cuántos cuartas", "cuántas cuartas"), ("cuántos pelotas", "cuántas pelotas"), ("barrilete está atada", "barrilete está atado"), ("ordenada en el origen", "ordenada al origen"), ("la desviación típica", "el desvío estándar"), ("desviación típica", "desvío estándar"), ("de el desvío", "del desvío"), ("a el desvío", "al desvío"),
             ("un piso", "un departamento"), ("ESPAÑA", "TAMAÑO"), ("Comunidad Valenciana tiene", "Un país imaginario tiene"),
             # pretérito perfecto simple
             ("se ha sacado", "se sacó"), ("ha sacado", "sacó"), ("que menos veces ha salido", "que menos veces salió"), ("que más veces ha salido", "que más veces salió"), ("ha salido", "salió"), ("se han recorrido", "se recorrieron"), ("han recorrido", "recorrieron"),
             ("se ha anotado", "se anotó"), ("se han recogido", "se juntaron"), ("ha durado", "duró"), ("ha recorrido", "recorrió"), ("se han hecho", "se hicieron"), ("han comido", "comieron"), ("ha volado", "voló"), ("ha hecho", "hizo"), ("ha ahorrado", "ahorró"),
             ("ha girado", "giró"), ("ha acertado", "acertó"), ("han pintado", "pintaron"), ("ha comprado", "compró"), ("se ha aplicado", "se aplicó"), ("ha redondeado", "redondeó"), ("hemos repartido", "repartimos"), ("se han ocupado", "se ocuparon"),
             ("han quedado", "quedaron"), ("hemos andado", "caminamos"), ("han aprobado", "aprobaron"), ("ha aprobado", "aprobó"), ("se ha movido", "se movió"), ("ha vendido", "vendió"), ("has respondido", "respondiste"), ("hemos hecho", "hicimos"),
             ("he pensado", "pensé"), ("ha ocurrido", "ocurrió"), ("ha llegado", "llegó")):
    w(a, b)
# tú que había quedado en las lecciones → voseo (solo body_html, faq, key_*; con contexto, porque «suma» o «cambia» también son 3.ª persona o sustantivo)
VOS2 = [('<th>Usá anteojos', '<th>Usa anteojos'), ('de tela. Usá ', 'de tela. Usa '), ('Medí cuánto cambia y, por t', 'Mide cuánto cambia y, por t'), ('Tipifica: z', 'Tipificá: z'), ('un trozo de ella', 'un tramo de ella'), ('Reducí al primer', 'Reducí al primer'), ('búscalas en', 'buscalas en'), ('Factorizá y tacha', 'Factorizá y tachá'), ('un trozo de la recta', 'un tramo de la recta'), ('divisor, mueve también', 'divisor, mové también'), ('Resta el descuento', 'Restá el descuento'), ('arriba y abajo entre el mismo', 'arriba y abajo por el mismo'), ('Tras sacar una bolita, quedan una menos', 'Después de sacar una bolita, queda una menos'), ('redúcelas', 'reducilas'), ('Redúcelas', 'Reducilas'), ('<b>reduce a la unidad</b>', '<b>reducí a la unidad</b>'), ('resolver, reduce a', 'resolver, reducí a'), ('entre 2, si termina en cifra par; entre 3, si la suma de sus cifras es múltiplo de 3; entre 5, si termina en 0 o 5; entre 9, si la suma de sus cifras es múltiplo de 9; entre 10,', 'por 2, si termina en cifra par; por 3, si la suma de sus cifras es múltiplo de 3; por 5, si termina en 0 o 5; por 9, si la suma de sus cifras es múltiplo de 9; por 10,'), ('convierte el divisor', 'convertí el divisor'), ('puede pedir una resta si buscas', 'puede pedir una resta si buscás'), ('después calcula.', 'después calculá.'), ('Se añaden', 'Se agregan'), ('se añaden', 'se agregan'), ('Para restar 99, resta 100', 'Para restar 99, restá 100'), ('primero cuenta las cifras', 'primero contá las cifras'), ('Multiplicá o divide los dos', 'Multiplicá o dividí los dos'), ('fracción equivalente, multiplica', 'fracción equivalente, multiplicá'), ('(amplificar) o divide', '(amplificar) o dividí'), ('a una mayor, divide.', 'a una mayor, dividí.'), ('mayor, divide.', 'mayor, dividí.'), ('1000, añade uno', '1000, agregá uno'), ('decimales, añade ceros', 'decimales, agregá ceros'), ('completo y después busca el número', 'completo y después buscá el número'), ('que falta y responde.', 'que falta y respondé.'), ('Primero redondea; ', 'Primero redondeá; '), ('resta como con números naturales y pon la coma', 'restá como con números naturales y poné la coma'), ('Suma o resta como', 'Sumá o restá como'), ('Suma o restá como con', 'Sumá o restá como con'), ('estudia el signo por trozos', 'estudiá el signo por partes'), ('La desvío estándar', 'El desvío estándar'), ('ortoedro', 'prisma rectangular'), ('si faltan minutos, pasa 1 h', 'si faltan minutos, pasá 1 h'), ('comas y separa en el', 'comas y separá en el'), ('Al final, simplifica.', 'Al final, simplificá.'), ('Después multiplica.', 'Después multiplicá.'), ('reduce a la unidad: averiguá', 'reducí a la unidad: averiguá'), ('Optimiza: deriva, igualá', 'Optimizá: derivá, igualá'), ('se factoriza y simplificá', 'se factoriza y se simplifica'), ('vuelve hacia atrás en el árbol', 'volvé hacia atrás en el árbol'), ('se separa en trozos', 'se separa en partes'), ('ampliada) añade la', 'ampliada) agrega la'), ('y sumá (o resta) sus', 'y sumá (o restá) sus')]   # frases sueltas de las lecciones
VOS = [(re.compile(a), b) for a, b in (
    (r"\bse igualá\b", "se iguala"), (r"\bse despejá\b", "se despeja"), (r"(?<!se )\biguala(?=\.| a 0 y| las cifras| el número)", "igualá"), (r"(?<=: )(<[^>]*>)?despeja (?=la misma|una inc)", r"\1despejá "), (r"\by llévala", "y llevala"), (r"(?<!se )\bdespeja(?= x²| de abajo)", "despejá"), (r"\bpásalas\b", "pasalas"), (r", cuenta(?= cuántos caben| de 2 en 2| hacia| los)", ", contá"),
    (r"(?<=y )(cuenta)(?= ha[cs])", "contá"), (r"(?<=, )suma(?= 10 | 11|<| 100 | 12| horas|\s)", "sumá"), (r"(?<=y )suma (?=1\b|10|\(o)", "sumá "), (r"(?<=y )resta 1\b", "restá 1"), (r"(?<=y )quita (?=1\b)", "sacá "), (r"\b[Ss]uma y divide\b", "Sumá y dividí"),
    (r"(?<=: )(<[^>]*>)?suma(?= todos los datos)", r"\1sumá"), (r"(?<=y )divide entre", "dividí por"), (r", divide(?= \(la coma)", ", dividí"), (r", divide entre", ", dividí por"), (r"\bdivídelo entre", "dividilo por"), (r"\bdivídela en", "dividila en"), (r"(?<=: )suma entre", "suma dividida por"),
    (r"\blee la(?= *(?:<[^>]*>)* *leyenda)", "leé la"), (r"\blee siempre", "leé siempre"), (r"\b(pon)(?= (?:la coma|el (?:dedo|signo|centro)))", "poné"), (r"\bve contando", "andá contando"), (r", empieza(?= a medir| en el| por)", ", empezá"), (r"\bcoloca(?= coma| los números)", "colocá"),
    (r"(?<=: )(<[^>]*>)?saca(?= factor)", r"\1sacá"), (r"(?<=falta c, )saca", "sacá"), (r"(?<=: )factoriza y", "factorizá y"), (r"\bsepáralo\b", "separalo"), (r"\bsepáralas\b", "separalas"), (r"(?<=: )di 8", "decí 8"), (r", haz\b", ", hacé"), (r"\bescríbelas\b", "escribilas"), (r"\bponlas una al lado\b", "ponelas una al lado"),
    (r"\bcompruébala\b", "comprobala"), (r"\b(y |, )?señálalo\b", lambda m: (m[1] or "") + ("señalalo" if m[1] else "Señalalo")), (r"\bañadiendo\b", "agregando"), (r"\bse añade\b", "se agrega"), (r"\bañadir\b", "agregar"), (r"\bañadimos\b", "agregamos"),
    (r"en el mismo sitio", "en el mismo lugar"), (r"\bpalmos\b", "cuartas"), (r"\brestar es quitar\b", "restar es sacar"))]
KEEP = ("slug", "country", "subject", "grade", "standard_url", "pdf_url", "updated")
# imperativos de tú al empezar una frase, en cualquier texto
INI = [(re.compile(r"(^|[.:;>¿¡!?] ?)" + a), b) for a, b in (
    (r"Saca(?= factor)", r"\1Sacá"), (r"Cambia(?= el signo)", r"\1Cambiá"), (r"Sumá y resta\b", r"\1Suma y resta"), (r"Trunca ", r"\1Truncá "), (r"Introduce ", r"\1Introducí "), (r"Alinea ", r"\1Alineá "), (r"Coloca ", r"\1Colocá "), (r"Continúa ", r"\1Continuá "), (r"Separa ", r"\1Separá "),
    (r"Tacha ", r"\1Tachá "), (r"Subraya ", r"\1Subrayá "), (r"Lleva (?=el valor)", r"\1Llevá "), (r"Resta (?=términos)", r"\1Restá "), (r"Traslada ", r"\1Trasladá "), (r"Amplía ", r"\1Ampliá "), (r"Quita (?=el par)", r"\1Sacá "), (r"Marca (?=d[oó]nde)", r"\1Marcá "), (r"Repasa ", r"\1Repasá "), (r"Desplaza ", r"\1Desplazá "),
    (r"Amplifica ", r"\1Amplificá "), (r"Escalona ", r"\1Escaloná "), (r"Estudia (?=aparte)", r"\1Estudiá "), (r"Lee (?=la|el|los|todo)", r"\1Leé "))] + [(re.compile(r"\bllévate\b"), "llevate"), (re.compile(r"menor, pide una"), "menor, pedí una"), (re.compile(r"\bestampas una"), "estampás una")]
# «entre» → «por» al dividir; bolitas; romboide (en la Argentina es otra figura: la cometa) → paralelogramo; ascensor: pisos
X = [(re.compile(a), b) for a, b in (
    (r"\breemplazamiento\b", "reposición"),
    (r"\b([Dd]ivisibles?) entre\b", r"\1 por"), (r"\b([Dd]ivid(?:ir|imos|ís|í|e|iendo|ida|ido|en)) entre\b", r"\1 por"), (r"\b(dividir|se divide|dividimos|dividís) (\S{1,14}|un polinomio|cada \w+|el producto|la suma) entre\b", r"\1 \2 por"),
    (r"(dividir|[Ss]e divide) ([^<.?:]{2,45}?) entre (?=x|otra|un natural|el denominador)", r"\1 \2 por "), (r"\(divide el numerador entre", "(dividí el numerador por"),
    (r"\bbolas\b", "bolitas"), (r"\bbola\b", "bolita"), (r"\bUn pastel cuesta(.*?)rebajado", r"Una torta cuesta\1rebajada"), (r"\bte llevas 3\b", "te llevás 3"), (r"\bañade (?=1, 2)", "agregá "), (r"\blo que te llevas\b", "lo que te llevás"), (r"\bLo que te llevas\b", "Lo que te llevás"),
    (r"(?<=resta, si la cifra de arriba es menor, )pide", "pedí"), (r"\bDivisión entre una cifra", "División por una cifra"), (r"\bplantas de sótano", "pisos de subsuelo"), (r"\bqué planta está", "qué piso está"), (r"\ben la planta (?=−?\d)", "en el piso "), (r"\b([Ss]ube|[Bb]aja|está) 1 planta\b", r"\1 1 piso"), (r"\b([Ss]ube|[Bb]aja|está) (\d+) plantas\b", r"\1 \2 pisos"))]
COM = False
def t(x):
    x = x.replace("Romboide", "Paralelogramo" + (" común" if COM else "")).replace("romboide", "paralelogramo" + (" común" if COM else ""))
    for r, b in X: x = r.sub(b, x)
    for r, b in R + INI: x = r.sub(b, x)
    return x.replace('Usá anteojos', 'Usa anteojos').replace('tela. Usá ', 'tela. Usa ')
def walk(o, k=None):
    if k in KEEP: return o
    if isinstance(o, dict): return {a: (o[a] if a == "more" else walk(b, a)) for a, b in o.items()}
    if isinstance(o, list): return [walk(b) for b in o]
    return t(o) if isinstance(o, str) else o
def main():
    nf = 0
    for f in sorted(glob.glob("content/ar/matematica/*/*.json")):
        global COM; COM = "area" not in f; s = open(f, encoding="utf-8").read(); d = json.loads(s); e = walk(d)
        for k in ("body_html", "key_big", "key_sub"):
            for r, b in VOS: e[k] = r.sub(b, e[k])
            for a, b in VOS2: e[k] = e[k].replace(a, b)
        for q in e["faq"]:
            for k in q:
                for r, b in VOS: q[k] = r.sub(b, q[k])
                for a, b in VOS2: q[k] = q[k].replace(a, b)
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
