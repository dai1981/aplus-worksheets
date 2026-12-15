# Builds tools/ng_lex.json (WordNet synonyms and antonyms for WAEC/JAMB lexis). Needs: pip install nltk; NLTK_ALLOW_PROXIED_URLOPEN=1 python3 -c "import nltk; nltk.download('wordnet')"
import json, re
from nltk.corpus import wordnet as wn
from wordfreq import zipf_frequency as z
POS = {"a": "adj", "s": "adj", "v": "verb", "n": "noun", "r": "adv"}
BAD = set("damn hell sex sexy kill drunk gay bitch satanic devil nude naked drug drugs horny randy funky fell center color favor behavior theater meter gray revenge equal thirsty".split())
def ok(w, lo, hi):
    return bool(re.fullmatch(r"[a-z]{3,14}", w)) and lo <= z(w, "en") <= hi and w not in BAD
def base(w):
    for p in "nvar":
        m = wn.morphy(w, p)
        if m and m != w:
            return False
    return True
def heads(ss):
    if ss.pos() == "s":
        return ss.similar_tos()
    return [ss]
out = {}
for p in "avsnr":
    for ss in wn.all_synsets(p):
        for l in ss.lemmas():
            w = l.name()
            if w in out or not ok(w, 2.9, 4.6) or not base(w):
                continue
            sy = wn.synsets(w)
            if not sy or sy[0] != ss:
                continue
            P = POS[ss.pos()]
            syn = []
            if P != "noun":
                syn = sorted({m.name() for m in ss.lemmas() if m.name() != w and ok(m.name(), 3.6, 6) and m.name()[:4] != w[:4] and base(m.name()) and ss in wn.synsets(m.name(), ss.pos())[:2]}, key=lambda x: -z(x, "en"))[:2]
            ant = {a.name() for m in ss.lemmas() if m.name() == w for a in m.antonyms()}
            ant = sorted([a for a in ant if ok(a, 3.3, 6) and any(x in wn.synsets(a)[:2] for m in ss.lemmas() if m.name() == w for x in [aa.synset() for aa in m.antonyms() if aa.name() == a]) and a[:4] != w[:4] and base(a)], key=lambda x: -z(x, "en"))[:2]
            if not syn and not ant:
                continue
            exs = [e for e in ss.examples() if re.search(r"\b%s\b" % w, e) and 25 <= len(e) <= 110 and "(" not in e and '"' not in e and ";" not in e]
            rel = set()
            for s3 in sy:
                for h in [s3] + s3.similar_tos() + s3.hypernyms() + s3.also_sees() + s3.hyponyms():
                    for m in h.lemmas():
                        rel.add(m.name())
                        rel.update(a.name() for a in m.antonyms())
            out[w] = {"p": P, "syn": syn, "ant": ant, "ex": exs[:2], "rel": sorted(x for x in rel if re.fullmatch(r"[a-z]+", x)), "z": round(z(w, "en"), 2)}
print(len(out), sum(1 for v in out.values() if v["syn"]), sum(1 for v in out.values() if v["ant"]), sum(1 for v in out.values() if v["ex"]))
from collections import Counter
print(Counter(v["p"] for v in out.values() if v["syn"]), Counter(v["p"] for v in out.values() if v["ant"]))
allw = set(out)
for v in out.values():
    allw.update(v["syn"] + v["ant"])
out["_pos"] = {w: POS[wn.synsets(w)[0].pos()] for w in sorted(allw) if wn.synsets(w)}
json.dump(out, open("/home/claude/aplus-worksheets/tools/ng_lex.json", "w"), ensure_ascii=False, separators=(",", ":"))
import random
for w in []:
    print(w, out[w]["p"], out[w]["syn"], out[w]["ant"], out[w]["ex"][:1])
