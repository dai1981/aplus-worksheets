#!/usr/bin/env python3
"""ZA Maths: words from other countries -> South African ones (run after the gen_za_maths_* scripts and more_build.py, then apply_distractors.py)."""
import base64, glob, gzip, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = [(r"a lorry", "a truck"), (r"lorries", "trucks"), (r"lorry", "truck"), (r"cuboids", "rectangular prisms"), (r"cuboid", "rectangular prism"), (r"mum", "mom"), (r"mum’s", "mom’s"),
     (r"minibeasts", "goggas"), (r"minibeast", "gogga"), (r"jumper", "jersey"), (r"durian", "mango"), (r"a beaver has 30 sticks in its dam", "a hamerkop has 30 sticks in its nest"), (r"salmon", "snoek")]
SPECIAL = [("on the barbecue", "on the braai"), ("BBQ", "BRAAI"), ("barbecue", "braai"), ("gum tree", "thorn tree"), (">gum<", ">thorn<")]


def conv(t):
    for a, b in SPECIAL: t = t.replace(a, b)
    for a, b in W:
        t = re.sub(r"\b%s\b" % a, b, t); t = re.sub(r"\b%s\b" % (a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    return re.sub(r"\b([Aa])n (?=(?:gogga|braai|truck|mango)\b)", r"\1 ", t)


def walk(o):
    if isinstance(o, str): return conv(o)
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: (v if k in ("slug", "standard_url", "country", "subject", "grade", "standard_code") else walk(v)) for k, v in o.items()}
    return o


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob(ROOT + "/content/za/maths/*/*.json")):
        s = open(f, encoding="utf-8").read(); d = json.loads(s); more = d.pop("more", None); e = walk(d); ch = e != d
        if more:
            m = json.loads(gzip.decompress(base64.b64decode(more))); k = walk(m)
            if k != m: ch = True; more = base64.b64encode(gzip.compress(json.dumps(k, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
            e["more"] = more
        if ch:
            for st in e["sets"]:
                for it in st["items"]: assert len(set(it["c"])) == len(it["c"]), (f, it["q"][-80:], it["c"])
            tail = "\n" if s.endswith("\n") else ""; ind = 1 if s[2] == " " and s[3] != " " else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + tail); n += 1
    print(n, "units changed")
