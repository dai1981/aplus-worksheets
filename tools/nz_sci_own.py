# -*- coding: utf-8 -*-
"""
NZ science units about living things, rebuilt with New Zealand plants and animals (nz_port.py only removes the Australian ones).
  python3 tools/nz_sci_own.py [slug ...]        # after nz_port.py build science
The AU generator is run with the data tables below in place of its own (webs from nz_webs.py); the unit JSON in content/nz/science keeps its
address, domain, code and sort. SIMPLE: words in the other units (gum tree -> kōwhai tree, jumper -> jersey, icy pole -> ice block ...).
Sources for the facts: New Zealand Curriculum science (2026), Department of Conservation species pages.
"""
import ast, glob, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nz_webs
import nz_common as N
import nz_sci_data as D
import nz_sci_std

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(year, slug):
    o = D.OWN[slug]
    path = os.path.join(ROOT, "tools", "gen_au_science_y%d_%s.py" % (year - 1, slug.replace("-", "_")))
    src = open(path, encoding="utf-8").read()
    lines = src.split("\n")
    over = o["over"]
    names = {}
    for n in ast.parse(over).body:
        k = n.targets[0].id if isinstance(n, ast.Assign) else getattr(n, "name", None)
        names[k] = "\n".join(over.split("\n")[n.lineno - 1:n.end_lineno])
    out, last = [], 0
    for n in ast.parse(src).body:
        k = n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else getattr(n, "name", None)
        out += lines[last:n.lineno - 1]
        if k == "main":
            out += list(names.values()) + [""]
            names = {}
        out.append(names.pop(k) if k in names else "\n".join(lines[n.lineno - 1:n.end_lineno]))
        last = n.end_lineno
    code = "\n".join(out).replace("import au_webs", "import nz_webs as au_webs").replace('if __name__ == "__main__":', "if False:")
    for a, b in o.get("rep", []):
        assert a in code, a
        code = code.replace(a, b)
    import au_sci
    got = {}

    def cap(y, sl, sort, c, strand, std, title, short, meta, kb, ks, think, ex, mist, faq, sets, **kw):
        t = o["text"]
        got.update(meta=t["meta"], kb=t.get("kb", kb), ks=t.get("ks", ks), body=au_sci.sgnum(au_sci.lesson(t["think"], t["ex"], t["mist"])),
                   faq=[{"q": a, "a": b} for a, b in t["faq"]], sets=au_sci._fixnums(sets))
    au_sci.make_au = cap
    random.seed(9000 + year)
    ns = {"__name__": "nzown"}
    exec(compile(code, path, "exec"), ns)
    ns["main"]()
    f = os.path.join(ROOT, "content/nz/science/year-%d/%s.json" % (year, slug))
    u = json.load(open(f, encoding="utf-8"))
    sets = []
    for s in got["sets"]:
        items = []
        for it in s["items"]:
            x = {k: it[k] for k in ("q", "c", "a", "e")}
            right = x["c"][x["a"]]
            x["q"], x["e"] = N.nz_text(x["q"]), N.nz_text(x["e"])
            x["c"] = [N.nz_text(c) for c in x["c"]]
            x["a"] = x["c"].index(N.nz_text(right))
            items.append(x)
        sets.append({"title": N.fix_title(s["title"]), "items": items})
    u.update(meta_desc=got["meta"], key_big=got["kb"], key_sub=got["ks"], body_html=N.nz_text(got["body"]), faq=got["faq"], sets=sets, updated="2026-12-25")
    json.dump(u, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", year, slug)


def simple():
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "content/nz/science/*/*.json"))):
        key = "/".join(f.split("/")[-2:])[:-5]
        s = open(f, encoding="utf-8").read()
        t = s
        for a, b in D.UNIT.get(key, []) + D.SIMPLE:
            t = re.sub(a, b, t)
        if t != s:
            json.loads(t)
            open(f, "w", encoding="utf-8").write(t)
            n += 1
    print("simple:", n, "files")


if __name__ == "__main__":
    want = sys.argv[1:]
    if not want:
        import subprocess
        for k in D.OWN:
            subprocess.run([sys.executable, os.path.abspath(__file__), k], check=True)
        simple()
        nz_sci_std.apply(ROOT)
    for k in want:
        run(D.OWN[k]["year"], k)
