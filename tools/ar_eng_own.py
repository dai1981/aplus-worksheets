#!/usr/bin/env python3
"""Palabras rioplatenses en ar/english. Correr después de en_run.py ar y antes de apply_distractors.py.

  python3 tools/ar_eng_own.py
"""
import glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = [("¿Dónde vives?", "¿Dónde vivís?"), ("¿Qué dices?", "¿Qué decís?"), ("los calcetines", "las medias"), ("calcetines verdes", "medias verdes"), ("calcetines", "medias"), ("calcetín", "media"),
       ("Primero lee la", "Primero leé la"), ("lee en silencio", "leé en silencio"), ("aprende las palabras", "aprendé las palabras"),
       ("información buscas", "información buscás"), ("'>busca la ", "'>buscá la "), ("di la palabra", "decí la palabra"),
       ("pencil case (estuche)", "pencil case (cartuchera)"), ("pen (bolígrafo)", "pen (birome)"), ("ticket (billete)", "ticket (pasaje)"),
       ("comprar billetes", "comprar pasajes"), ("pero significas", "pero significan")]
TU = r"\b(buscas|sabes|dices|haces|usas|hablas|vives|piensas|necesitas|escribes|lees|debes|entiendes|recuerdas|aprendes|tú|contigo|comes|juegas|llegas|estás seguro de que tú)\b"


def walk(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [walk(x, f) for x in o]
    if isinstance(o, dict): return {k: (v if k in ("slug", "standard_url", "more") else walk(v, f)) for k, v in o.items()}
    return o


def main():
    n = 0
    def fx(s):
        for a, b in FIX: s = s.replace(a, b)
        return s
    for p in sorted(glob.glob(os.path.join(HERE, "..", "content", "ar", "english", "*", "*.json"))):
        raw = open(p, encoding="utf-8").read(); u = json.loads(raw)
        v = walk(u, fx)
        for s in v["sets"]:
            for i in s["items"]:
                if len(set(i["c"])) < 4: print("DUP", p, i["q"], i["c"])
        t = json.dumps(v)
        for m in re.finditer(TU, json.dumps(v, ensure_ascii=False)): print("TU", p[-50:], m[0], json.dumps(v, ensure_ascii=False)[max(0, m.start()-40):m.end()+20])
        if v != u:
            ind = 1 if raw.startswith("{\n \"") else None
            open(p, "w", encoding="utf-8").write(json.dumps(v, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else "")); n += 1
    print("changed", n)


if __name__ == "__main__":
    main()
