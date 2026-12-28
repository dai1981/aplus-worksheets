#!/usr/bin/env python3
"""Link the same unit in different countries with hreflang (site/worksheets/inc/hreflang/{country}.json).

Many units were made from another country's unit (UK -> IE / AU / NZ / MY, DE -> AT / CH, ES -> MX / AR,
FR -> BE-FR, NL -> BE-VL, US -> US-TX / CA / PH, CN -> TW ...). Without hreflang Google sees them as duplicates.

Two units are the same page when they share a slug, their languages match (zh-cn and zh-tw count as one) and
their lesson text (body, key idea, FAQ) overlaps a lot (3-word shingles, Jaccard >= 0.5).
Linked units form a cluster; a cluster keeps one page per hreflang code (us and us-tx are both en-us,
ca-on and ca-bc both en-ca: the page closest to the others wins, the other page gets no hreflang links).

Output: one file per country, {"subject/grade/slug": {"en-gb": "uk/maths/year-4/fractions/", ...}}
(the other pages of the cluster, not the page itself). unit.php and the sitemap read it.
Run after adding units:  python3 tools/build_hreflang.py
"""
import collections
import glob
import itertools
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "worksheets", "inc", "hreflang")
MIN = 0.5
LANGS_FL = {"spanish", "french", "german"}       # foreign-language subjects: never link Spanish to German

cat = json.load(open(os.path.join(ROOT, "content", "catalog.json")))
HL = {c["code"]: c["hreflang"] for c in cat["countries"]}
_NO = json.load(open(os.path.join(ROOT, "site", "worksheets", "inc", "noindex.json")))
SKIP = set(_NO["countries"])                      # noindex
SKIP_S = set(_NO["subjects"])
PREF = ["us", "ca-on"]                            # on a tie of hreflang code these win

try:
    import opencc
    T2S = opencc.OpenCC("t2s").convert
except Exception:
    T2S = None


def shingles(u, country):
    s = re.sub(r"<[^>]+>", " ", u.get("body_html", "")) + " " + u.get("key_big", "") + " " + \
        " ".join(f.get("q", "") + " " + f.get("a", "") for f in u.get("faq", []))
    if HL[country].startswith("zh"):
        if T2S:
            s = T2S(s)
        w = [c for c in s if not c.isspace()]
        return set(zip(w, w[1:], w[2:]))
    w = re.findall(r"\w+", s.lower())
    return set(zip(w, w[1:], w[2:]))


def main():
    groups = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "*", "*", "*", "*.json"))):
        u = json.load(open(f))
        c = u["country"]
        if c in SKIP or c not in HL or c + "/" + u["subject"] in SKIP_S:
            continue
        groups[(HL[c][:2], u["slug"])].append((c, u["subject"], u["grade"], u["slug"], f))

    sh = {}
    edges = collections.defaultdict(dict)
    for key, v in groups.items():
        if len({x[0] for x in v}) < 2:
            continue
        for a, b in itertools.combinations(v, 2):
            if a[0] == b[0]:
                continue
            if (a[1] in LANGS_FL or b[1] in LANGS_FL) and a[1] != b[1]:
                continue
            for x in (a, b):
                if x[4] not in sh:
                    sh[x[4]] = shingles(json.load(open(x[4])), x[0])
            A, B = sh[a[4]], sh[b[4]]
            if not A or not B:
                continue
            j = len(A & B) / len(A | B)
            if j >= MIN:
                edges[a][b] = j
                edges[b][a] = j

    # clusters = connected components
    seen, clusters = set(), []
    for n in edges:
        if n in seen:
            continue
        comp, stack = [], [n]
        seen.add(n)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in edges[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        clusters.append(comp)

    out = collections.defaultdict(dict)
    stats = collections.Counter()
    for comp in clusters:
        by = collections.defaultdict(list)
        for x in comp:
            by[HL[x[0]]].append(x)
        keep = []
        for hl, xs in by.items():
            def score(x):
                return (sum(edges[x].values()), x[0] in PREF)
            # one page per country first, then one per hreflang code
            best = {}
            for x in xs:
                if x[0] not in best or score(x) > score(best[x[0]]):
                    best[x[0]] = x
            xs = sorted(best.values(), key=lambda x: (x[0] in PREF, sum(edges[x].values())), reverse=True)
            keep.append(xs[0])
        if len(keep) < 2:
            continue
        paths = {HL[x[0]]: "%s/%s/%s/%s/" % (x[0], x[1], x[2], x[3]) for x in keep}
        for x in keep:
            out[x[0]]["%s/%s/%s" % (x[1], x[2], x[3])] = {hl: p for hl, p in sorted(paths.items()) if hl != HL[x[0]]}
            stats[x[0]] += 1

    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, "*.json")):
        c = os.path.basename(f)[:-5]
        if c not in out:
            out[c] = {}             # a country that lost every link: empty file (FTP never deletes the old one)
    for c, m in sorted(out.items()):
        with open(os.path.join(OUT, c + ".json"), "w") as fh:
            json.dump(dict(sorted(m.items())), fh, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    print("clusters:", sum(1 for c in clusters), " linked pages:", sum(stats.values()))
    for c, n in stats.most_common():
        print("  %-6s %d" % (c, n))


if __name__ == "__main__":
    sys.exit(main())
