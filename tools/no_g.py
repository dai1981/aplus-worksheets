#!/usr/bin/env python3
"""Norsk fysikk regner med g = 9,81 m/s² (Sverige 9,82). Kjør etter nordic_port no science:
bytter tallet i oppgaver og tekst i content/no/science og regner ut svaret på nytt fra forklaringen."""
import json, glob, re, math, base64, gzip
NB = "\u00a0"
def fmt(v):
    if abs(v - round(v)) < 1e-9: s = "%d" % round(v); d = ""
    else:
        n = 2 - math.floor(math.log10(abs(v))); r = round(v, n)
        s = ("%.*f" % (max(n, 0), r)); s, _, d = s.partition("."); d = d.rstrip("0")
    if len(s) > 3: s = "{:,}".format(int(s)).replace(",", NB)
    return s + ("," + d if d else "")
def ev(x):
    x = re.sub(r"<[^>]+>", "", x).replace("²", "**2").replace("·", "*").replace("−", "-").replace(",", ".")
    x = re.sub(r"(?<=\d)[ \u00a0\u202f](?=\d{3}\b)", "", x)
    x = re.sub(r"√\(", "math.sqrt(", x).replace("π", "*math.pi").replace("(*math", "(math")
    x = re.sub(r"^\s*\*", "", x)
    if not re.fullmatch(r"[\d.*/()+\-\s a-z]+", x) or re.search(r"[a-z]", x.replace("math.sqrt", "").replace("math.pi", "")): return None
    try: return eval(x)
    except Exception: return None
LOG = []
def item(it):
    t = json.dumps(it, ensure_ascii=False)
    if "9,82" not in t: return it
    old = it["c"][it["a"]]; e = it["e"]
    n = json.loads(t.replace("9,82", "9,81"))
    m = re.search(r"[=≈]\s*([^=≈]*9,82[^=≈]*?)\s*[=≈]\s*([\d,\s\u00a0]+\d|\d)(\s*\S*)", e)
    if m:
        a = ev(m[1]); b = ev(m[1].replace("9,82", "9,81"))
        if a is None: LOG.append(("?", e)); return n
        was, new = m[2].strip(), fmt(b)
        if fmt(a).replace(NB, "") != re.sub(r"\s", "", was): LOG.append(("fmt", fmt(a), was, e)); return n
        if was != new:
            n["e"] = n["e"].replace(was, new)
            if was in old: n["c"][n["a"]] = old.replace(was, new)
            else: LOG.append(("ans", old, was, new, e))
            if len(set(n["c"])) < len(n["c"]): LOG.append(("dup", n["c"]))
    else: LOG.append(("text", it["q"][-80:], e, old))
    return n
if __name__ == "__main__":
    k = 0
    for f in glob.glob("content/no/science/vg*/*.json"):
        s = open(f, encoding="utf-8").read(); u = json.loads(s)
        for S in u["sets"]: S["items"] = [item(i) for i in S["items"]]
        if u.get("more"):
            M = json.loads(gzip.decompress(base64.b64decode(u["more"])))
            N = [[item(i) for i in x] for x in M]
            if N != M: u["more"] = base64.b64encode(gzip.compress(json.dumps(N, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
        for key in ("body_html", "faq", "key_big", "key_sub", "standard_text"):
            u[key] = json.loads(json.dumps(u[key], ensure_ascii=False).replace("9,82", "9,81")) if key in u else u.get(key)
        t = json.dumps(u, ensure_ascii=False, indent=1 if s[1] == "\n" else None)
        if json.loads(s) != u: k += 1; open(f, "w", encoding="utf-8").write(t + ("\n" if s.endswith("\n") else "")); print(f, len(s), len(t))
    for x in LOG: print(x)
