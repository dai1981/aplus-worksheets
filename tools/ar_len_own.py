# -*- coding: utf-8 -*-
"""Argentina / Lengua: palabras y lugares de España que quedaban en las unidades; términos de la escuela argentina (grave, objeto directo e indirecto, copete); voseo en las lecciones. Idempotente.
   Ejecutar después de ar_len.py; luego python3 tools/apply_distractors.py."""
import glob, json, re
R = [("cometa azul", "@@"), ("una @@", "un barrilete azul"), ("la @@", "el barrilete azul"), ("para hacer una cometa", "para hacer un barrilete"), ("Para hacer una cometa", "Para hacer un barrilete"), ("Vuela la cometa", "Vuela el barrilete"), ("una cometa", "un barrilete"), ("la cometa", "el barrilete"),
     ("El río Ebro", "El río Paraná"), ("el río Ebro", "el río Paraná"), ("«Ebro»", "«Paraná»"), ('"Ebro"', '"Paraná"'), ("pasa por Zaragoza", "pasa por Corrientes"), ("por Zaragoza", "por Corrientes"), ("Zaragoza", "Corrientes"), ("zaragoza", "corrientes"), ("Málaga", "Neuquén"), ("málaga", "neuquén"),
     ("un plátano", "una banana"), ("Un plátano", "Una banana"), ("está enfadado", "está triste"), ("Vuelan las Cometas", "Vuelan los Barriletes"),
     ("La entradilla", "El copete"), ("la entradilla", "el copete"), ("una entradilla", "un copete"), ("entradilla", "copete"), ("Entradilla", "Copete"),
     ("omplementos directos", "@o directos"), ("omplementos indirectos", "@o indirectos"), ("omplemento directo", "@d"), ("omplemento indirecto", "@i"),
     ("tiene la barriga a", "tiene la panza a")]
VOS = [("y busca la palabra", "y buscá la palabra"), ("añade -s", "agregá -s"), ("añadimos", "agregamos"), ("Vuelve a leer", "Volvé a leer"), ("fíjate en", "fijate en"), ("Primero cuenta los verbos y separa", "Primero contá los verbos y separá"), ("Después mira el nexo", "Después mirá el nexo"),
       ("Aplica las reglas y, si dudas, usa el", "Aplicá las reglas y, si dudás, usá el"), ("Usa palabras propias", "Usá palabras propias"), ("Para elegir, piensa en", "Para elegir, pensá en"), ("Para saber el infinitivo de una forma, piensa en", "Para saber el infinitivo de una forma, pensá en"), ("conjúgalos en", "conjugalos en"),
       ("Pon la coma", "Poné la coma"), ("«Pedro ven aquí»", "«Pedro vení acá»"), ("Pedro, ven aquí", "Pedro, vení acá"), ("Lucía, ven.", "Lucía, vení."), ("Ana, ven.", "Ana, vení."), ("Cuando puedes decir", "Cuando podés decir"), ("Primero localiza la", "Primero localizá la"), ("para encontrar el sujeto, pregunta al", "para encontrar el sujeto, preguntale al"),
       ("Para encontrar el sujeto, pregunta al", "Para encontrar el sujeto, preguntale al"), ("Pregunta al verbo «", "Preguntale al verbo «"), ("tilde: ¿Por qué lloras?", "tilde: ¿Por qué llorás?"), ("¿Por qué lloras?", "¿Por qué llorás?"), ("¿Porque lloras?", "¿Porque llorás?"), ("conquista", "conquista")]
# ejemplos con tú → vos (si la cadena habla de tú/tu, queda como está)
TU = [(re.compile(a), b) for a, b in ((r"\bVienes\b", "Venís"), (r"\bQuieres\b", "Querés"), (r"\bte quedas\b", "te quedás"), (r"\bte ríes\b", "te reís"), (r"\bespérame\b", "esperame"), (r"Primero, une las", "Primero, uní las"), (r"\bvienes\b", "venís"), (r"\bquieres\b", "querés"), (r"\btienes\b", "tenés"), (r"\b([Pp])uedes\b", r"\1odés"), (r"\bsabes\b", "sabés"), (r"\bestudias\b", "estudiás"), (r"\btrabajas\b", "trabajás"), (r"\bcocinas\b", "cocinás"), (r"\bllegas\b", "llegás"), (r"\bnecesitas\b", "necesitás"),
      (r"\bvives\b", "vivís"), (r"\blees\b", "leés"), (r"\bcantas\b", "cantás"), (r"\bcallas\b", "callás"), (r"\bcierra la ventana\b", "cerrá la ventana"), (r"\bCierra la puerta\b", "Cerrá la puerta"), (r"\babre la ventana\b", "abrí la ventana"), (r"\bayúdame\b", "ayudame"), (r"\bDime\b", "Decime"), (r"\bdime\b", "decime"), (r"\bPregúntale\b", "Preguntale"),
      (r"\bDebes\b", "Debés"), (r"\bdebes\b", "debés"), (r"\bSiéntate\b", "Sentate"), (r"\bRecoge tus\b", "Juntá tus"), (r"\bLávate\b", "Lavate"), (r"\bCompra ya y llévate\b", "Comprá ya y llevate"), (r"\bCome (?=\S+ quieras)", "Comé "), (r"\bque has entendido\b", "que entendiste"), (r"\b(que|como) tú\.", r"\1 vos."), (r"\blloras\b", "llorás"))]
FIX = [("abrígate", "abrigate"), ("¡Vota por", "¡Votá por"), ("¡Vota ", "¡Votá "), ("; ponte el", "; ponete el"), ("avísame", "avisame"), ("¿Me oyes", "¿Me oís"), ("¿me oyes", "¿me oís"), ("llámame", "llamame"), ("¡canta! (imperativo)", "¡cantá! (imperativo)"), ("«Primero bate los huevos", "«Primero batí los huevos"), (">¿Quieres un ___", ">¿Querés un ___"), (">Cambiá de palabra", ">Cambia de palabra"), (">Compará dos cosas", ">Compara dos cosas"), (">Indicá lejanía", ">Indica lejanía"), (">Uní vivo y Rosario", ">Une vivo y Rosario"), (">Reemplazá a un nombre", ">Reemplaza a un nombre"), ("Para encontrarla, llama a la palabra", "Para encontrarla, llamá a la palabra"), ("proposiciones, indica el nexo", "proposiciones, indicá el nexo"),
       ("Ojalá tú ___", "Ojalá vos ___"), ("sobre todo tú y ustedes", "sobre todo vos y ustedes"), ("Pablo y tú → ustedes", "Pablo y vos → ustedes"), ("Segunda: tú, ustedes", "Segunda: vos (o tú), ustedes"), ("(yo, tú, él…)", "(yo, vos, él…)")]
KEEP = ("slug", "country", "subject", "grade", "standard_url", "standard_text", "pdf_url", "updated", "standard_code")
def t(x):
    y = re.sub(r"\b(que|como) tú\.", "", x)
    if not re.search(r"\b[Tt]ú\b|\bTu (siempre|lo)\b|sabes tu", y) or "<h2>" in x and "Vienes tú" not in x:
        for r, b in TU: x = r.sub(b, x)
    for a, b in FIX: x = x.replace(a, b)
    for a, b in R: x = x.replace(a, b)
    x = re.sub(r"([Cc])@o", lambda m: ("O" if m[1] == "C" else "o") + "bjetos", x); x = re.sub(r"([Cc])@d", lambda m: ("O" if m[1] == "C" else "o") + "bjeto directo", x); x = re.sub(r"([Cc])@i", lambda m: ("O" if m[1] == "C" else "o") + "bjeto indirecto", x)
    x = re.sub(r"\bCD\b", "OD", x); x = re.sub(r"\bCI\b", "OI", x)
    x = re.sub(r"\bllana(s?)\b", lambda m: "graves" if m[1] else "grave", x); return re.sub(r"\bLlana(s?)\b", lambda m: "Graves" if m[1] else "Grave", x)
def walk(o, k=None):
    if k in KEEP: return o
    if isinstance(o, dict) and "c" in o and re.search(r"(Tú|«tu»|«tú»), (con|sin) tilde|Aquí va «t[uú]»", o.get("e", "")): return o
    if isinstance(o, dict): return {a: walk(b, a) for a, b in o.items()}
    if isinstance(o, list): return [walk(b) for b in o]
    return t(o) if isinstance(o, str) else o
n = 0
for f in sorted(glob.glob("content/ar/lengua/*/*.json")):
    s = open(f, encoding="utf-8").read(); d = json.loads(s); e = walk(d)
    for k in ("body_html", "key_big", "key_sub"):
        for a, b in VOS: e[k] = e[k].replace(a, b)
    for q in e["faq"]:
        for k in q:
            for a, b in VOS: q[k] = q[k].replace(a, b)
    for st in e["sets"]:
        for i in st["items"]:
            for j, c in enumerate(i["c"]):  # «complemento directo» y «objeto directo» ahora son lo mismo
                if c in i["c"][:j] and j != i["a"]: i["c"][j] = c.replace("objeto directo", "sujeto")
            if len(set(i["c"])) < 4: print("DUP", f, i["q"], i["c"])
            if "banana" in str(i) and re.search(r"\b(el|un) banana", str(i)): print("GEN", f, i)
    if e != d: open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if s.startswith("{\n ") else None) + ("\n" if s.endswith("\n") else "")); n += 1
print("changed", n)
