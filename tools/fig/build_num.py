"""Number figures (site/worksheets/assets/fig-num.js): questions inside the 10-question quiz and the box to play with under it.
tools/fig/n/{language}.txt  -> site/worksheets/inc/fig/n/{language}.json   ([t] = words of the questions, [units] [line] ... = one block for each lab,
                               ideas are split by " // ", first line "@en" = a variant that writes only what is different)
tools/fig/units_num.py      -> site/worksheets/inc/fig/num-{country}.json  (unit -> question types and lab)
python3 tools/fig/build_num.py"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..", ".."); OUT = os.path.join(ROOT, "site/worksheets/inc/fig")
sys.path.insert(0, H)
def parse(lang):
    base, cur, d = None, None, {}
    for ln in open(os.path.join(H, "n", lang + ".txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip(): continue
        if ln[0] == "@": base = ln[1:].strip(); continue
        if ln[0] == "[" and ln.endswith("]"): cur = ln[1:-1]; d.setdefault(cur, {}); continue
        k, v = ln.split("|", 1)
        if k in d[cur]: sys.exit("%s [%s] %s twice" % (lang, cur, k))
        d[cur][k] = v.split(" // ") if k.startswith("i_") else v
    if lang[:2] == "fr":        # French: no-break space inside « » and before : ; ? ! %
        z = lambda x: re.sub(r"(?<=\S) (?=[:;?!»%€])", "\u00a0", x).replace("« ", "«\u00a0")
        for c in d: d[c] = {k: [z(x) for x in v] if isinstance(v, list) else v if k == "pt" else z(v) for k, v in d[c].items()}
    if lang[:2] in ("pt", "id"):        # Brazil: write thousands as 1_000 in the source (1.000 on the page; 1.5 is a decimal)
        z = lambda x: re.sub(r"(?<=\d)_(?=\d{3})", ".\u2060", x)
        for c in d: d[c] = {k: [z(x) for x in v] if isinstance(v, list) else z(v) for k, v in d[c].items()}
    if not base: return d
    b = parse(base)
    if lang[:5] == "de-ch": import swiss; b = swiss.deep(b)
    for s in d:
        for k in d[s]:
            if k not in b.get(s, {}) and not (s == "t" and k[:2] == "u_"): sys.exit("%s [%s] %s: not in %s" % (lang, s, k, base))
            f = lambda x: sorted(set(re.findall(r"\{\d\}", " ".join(x) if isinstance(x, list) else x)))
            if k in b[s] and f(b[s][k]) != f(d[s][k]): sys.exit("%s [%s] %s: other {n}" % (lang, s, k))
        b[s].update(d[s])
    return b
def dump(p, o):
    s = json.dumps(o, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    if not os.path.isfile(p) or open(p, encoding="utf-8").read() != s: open(p, "w", encoding="utf-8").write(s)
if __name__ == "__main__":
    import units_num
    os.makedirs(OUT + "/n", exist_ok=True)
    for lang in sorted({c["lang"] for c in units_num.CC.values()}):
        d = parse(lang); t = d.pop("t"); dump("%s/n/%s.json" % (OUT, lang), {"t": t, "lab": d})
    for cc, c in units_num.CC.items():
        u = units_num.for_country(cc)
        dump("%s/num-%s.json" % (OUT, cc), {"lang": c["lang"], "o": c["o"], "u": u}); print(cc, len(u), "units,", sum(1 for x in u.values() if x["q"]), "with questions,", sum(1 for x in u.values() if x.get("lab")), "with a lab")
    import packs; packs.build(dump, parse)
