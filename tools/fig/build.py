"""Words and unit lists of the figure quiz (site/worksheets/assets/fig.js, fig-lab.js).
tools/fig/t/{language}.txt  -> site/worksheets/inc/fig/t/{language}.json   (key|text, blocks [t] [all] [rect3] ..., ideas are split by " // ",
                               first line "@xx" = a variant of language xx; a variant writes only what is different)
tools/fig/units.py          -> site/worksheets/inc/fig/{country}.json      (language, units, labs)
python3 tools/fig/build.py"""
import json, os, re, sys, glob
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..", ".."); OUT = os.path.join(ROOT, "site/worksheets/inc/fig")
sys.path.insert(0, H)
import units
EXTRA = {"dec", "pctl", "mul", "div", "pt", "sq", "col", "pi", "jp", "hun", "rl", "dl", "ul", "k15", "sD", "cirA", "simple", "tm", "rS", "dS",
  "qRad", "exRad", "exCube", "exSymx", "exSymy", "exSymo", "qShrink", "exMid", "qI_dia", "exI_cen", "exI_dia", "qS_iso", "qS_eq", "noS", "exS_iso", "exS_eq", "qQ_para", "qQ_rhom", "qQ_rect", "noQ_para", "noQ_rhom", "noQ_rect", "exQ_para", "exQ_rhom", "exQ_rect", "sq_a", "sq_b", "pt_x", "pt_y", "line_a", "line_b"}
def parse(lang):
    base, cur, d = None, None, {}
    for ln in open(os.path.join(H, "t", lang + ".txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip(): continue
        if ln[0] == "@": base = ln[1:].strip(); continue
        if ln[0] == "[" and ln.endswith("]"): cur = ln[1:-1]; d.setdefault(cur, {}); continue
        k, v = ln.split("|", 1)
        if k in d[cur]: sys.exit("%s [%s] %s twice" % (lang, cur, k))
        d[cur][k] = v.split(" // ") if k.startswith("i_") else v
    if base is None and lang.startswith("en-"): base = "en"
    if base:
        b = parse(base)
        for s in d:
            for k in d[s]:
                if k not in b[s] and k not in EXTRA: sys.exit("%s [%s] %s: not in %s" % (lang, s, k, base))
            b[s].update(d[s])
        return b
    return d
EN = parse("en")
def check(lang, d):
    bad = []
    for s in EN:
        for k in EN[s]:
            a, b = EN[s][k], d.get(s, {}).get(k)
            if b is None: bad.append("%s/%s missing" % (s, k)); continue
            f = lambda x: sorted(set(re.findall(r"\{\d\}", " ".join(x) if isinstance(x, list) else x)))
            if f(a) != f(b) and k not in ("qTimes",): bad.append("%s/%s %s != %s" % (s, k, f(b), f(a)))
            if not isinstance(a, list) and b.count("<b>") != b.count("</b>"): bad.append(k + " <b>")
        for k in d.get(s, {}):
            if k not in EN[s] and k not in EXTRA and k not in ("sA", "sP", "sC"): bad.append("%s/%s unknown" % (s, k))
    if bad: sys.exit(lang + ": " + "; ".join(bad))
os.makedirs(OUT + "/t", exist_ok=True)
def dump(p, o):
    s = json.dumps(o, ensure_ascii=False, indent=1) + "\n"
    if not os.path.isfile(p) or open(p, encoding="utf-8").read() != s: open(p, "w", encoding="utf-8").write(s)
langs = {}
for cc, lang in units.LANG.items():
    if not os.path.isfile(os.path.join(H, "t", lang + ".txt")): continue
    if lang not in langs:
        d = parse(lang); check(lang, d); t = d.pop("t"); d["all"].update({k: t[k] for k in ("sq",) if k in t}); langs[lang] = 1; t["un"] = d["all"]["un"]
        dump("%s/t/%s.json" % (OUT, lang), {"t": t, "lab": d})
    u, l = units.for_country(cc)
    dump("%s/%s.json" % (OUT, cc), {"lang": lang, "u": u, "labs": l}); print(cc, lang, len(u), end=" | ")
print()
