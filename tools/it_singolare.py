# -*- coding: utf-8 -*-
"""Singular after 1 in the Italian maths units («Ne scoppiano 1» -> «Ne scoppia 1»), questions and "more". Run after gen_it_matematica_* / more_build:  python3 tools/it_singolare.py [--dry]"""
import base64, glob, gzip, json, re, sys
COL = {"rosse": "rossa", "blu": "blu", "nere": "nera", "gialle": "gialla", "verdi": "verde", "bianche": "bianca", "arancioni": "arancione", "viola": "viola"}
V = {"scoppiano": "scoppia", "partono": "parte", "scendono": "scende", "salgono": "sale", "arrivano": "arriva", "cadono": "cade", "volano": "vola", "restano": "resta", "mancano": "manca", "avanzano": "avanza"}


def fix(t):
    t = re.sub(r"\b(" + "|".join(V) + r")( via)? 1(?= ?€|\. | " + "|".join(["ross", "blu", "ner"]) + ")", lambda m: V[m[1]] + (m[2] or "") + " 1", t, flags=0)
    t = re.sub(r"\b([Cc])i sono 1 cerchio", r"\1’è 1 cerchio", t); t = re.sub(r"\bci sono 1 gradi\b", "c’è 1 grado", t)
    t = re.sub(r"(?<![\d,.])1 palline (%s)" % "|".join(COL), lambda m: "1 pallina " + COL[m[1]], t)
    return re.sub(r"\bne sono 1: ", "ne è 1: ", t)


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob("content/it/matematica/*/*.json")):
        src = open(f, encoding="utf-8").read(); d = json.loads(src); k = n
        def item(i):
            global n
            for a in ("q", "e"):
                if i.get(a) and fix(i[a]) != i[a]: i[a] = fix(i[a]); n += 1
            c = [fix(x) for x in i["c"]]
            if c != i["c"] and len(set(c)) == 4: i["c"] = c; n += 1
        for s in d["sets"]:
            for i in s["items"]: item(i)
        if d.get("more"):
            m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); j = n
            for s in m:
                for i in s: item(i)
            if n > j: d["more"] = base64.b64encode(gzip.compress(json.dumps(m, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
        if n > k and "--dry" not in sys.argv:
            t = json.dumps(d, ensure_ascii=False, indent=1 if src[1] == "\n" else None) + ("\n" if src.endswith("\n") else "")
            open(f, "w", encoding="utf-8").write(t)
    print(n, "texts")
