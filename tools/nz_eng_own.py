#!/usr/bin/env python3
"""NZ English: British animals, places and money -> New Zealand ones (run after nz_port.py build english, then apply_distractors.py)."""
import base64, glob, gzip, json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEEP = {"year-1/plurals-s-and-es", "year-2/spelling-patterns"}          # box / fox, squirrel: the spelling is the point
STOAT = {"year-3/prefixes-un-dis-mis-and-re", "year-2/apostrophes"}
W = [("wellies", "gumboots"), ("pounds", "dollars"), ("pound", "dollar"), ("postman", "courier"), ("corner shop", "corner dairy"),
     ("London", "Wellington"), ("Scotland", "Rarotonga"), ("Wales", "Nelson"), ("foxes", "possums"), ("fox", "possum")]


def conv(t, animal):
    for a, b in W:
        if animal == "stoat": b = b.replace("possum", "stoat")
        if a == "pounds" and re.search(r"weigh|kilo", t): continue
        t = re.sub(r"\b%s\b" % a, b, t)
        t = re.sub(r"\b%s\b" % (a[0].swapcase() + a[1:]), b[0].swapcase() + b[1:], t)
    return t


def walk(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [walk(x, f) for x in o]
    if isinstance(o, dict): return {k: (x if k in ("slug", "standard_url", "more", "standard_text") else walk(x, f)) for k, x in o.items()}
    return o


def main():
    n = 0
    for p in sorted(glob.glob(ROOT + "/content/nz/english/*/*.json")):
        u = p.split("/nz/english/")[1][:-5]
        if u in KEEP: continue
        raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        a = "stoat" if u.startswith("year-6") or u in STOAT else "possum"
        e = walk(d, lambda t: conv(t, a))
        if d.get("more"):
            m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); m2 = walk(m, lambda t: conv(t, a))
            if m2 != m: e["more"] = base64.b64encode(gzip.compress(json.dumps(m2, ensure_ascii=False, separators=(",", ":")).encode(), mtime=0)).decode()
        if e == d: continue
        for s in e["sets"]:
            for i in s["items"]:
                if len(set(i["c"])) < 4: print("DUP", u, i["q"], i["c"])
        ind = 1 if raw.startswith("{\n \"") else (2 if raw.startswith("{\n  ") else None)
        out = json.dumps(e, ensure_ascii=False, indent=ind) if ind else json.dumps(e, ensure_ascii=False, separators=(",", ":") if '","' in raw[:300] else None)
        open(p, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else "")); n += 1
    print("changed", n)


if __name__ == "__main__": main()
