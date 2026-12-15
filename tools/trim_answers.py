#!/usr/bin/env python3
"""Make a too-long correct answer as short as its distractors.

Hand-written banks often give a full explained sentence as the answer and short
phrases as the distractors, so the longest choice is the answer. For such items
this cuts the answer at a clause boundary (the reason or example part), keeps the
cut answer true and different from every distractor, and keeps the full sentence
in the explanation. English answers only.

  python3 tools/trim_answers.py [--dry] [path-prefix …]   (default: English-language subjects)
"""
import glob, json, re, sys

ROOT = "content/"
EN_CC = {"us", "us-tx", "uk", "au", "nz", "ca-on", "ca-bc", "sg", "my", "ng", "ph", "za", "in", "ie"}
EN_SUBJ = {"science", "computing", "computer-science", "digital-technologies", "coding-and-robotics"}

# cut points: the part that starts here is the reason / detail / example
CUTS = [". ", "; ", ": ", ", so that ", " so that ", ", so ", ", because ", " because ", ", which ",
        ", until ", " until ", ", allowing ", ", making ",
        ", e.g. ", ", for example", ", such as ", " such as ", " (", ", like "]
EXAMPLE = {", e.g. ", ", for example", ", such as ", " such as ", " (", ", like "}
WHY = re.compile(r"\b(why|cause|caused|reason|explain|explains|explanation|how does|how do|how can)\b", re.I)
# never cut if the rest would change the meaning
KEEP_REST = re.compile(r"^[\s,;:.(—–-]*(but|unless|except|only|not|if|than|as|or|nor|without|never|instead)\b", re.I)
END_BAD = re.compile(r"\b(a|an|the|of|to|and|or|with|from|in|on|by|for|at|is|are|was|were|be|its|their|his|her|very|more|less|most|than|that|this|these|those|it|they|can|will|does|do)$", re.I)
TAG = re.compile(r"<[^>]+>")


def plain(t):
    return re.sub(r"\s+", " ", TAG.sub(" ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S))).strip()


def words(t):
    return {w for w in re.findall(r"[a-z]{4,}", t.lower())}


def cuts(ans, q=""):
    out = []
    why = bool(WHY.search(q))
    for c in CUTS:
        if why and "because" in c:
            continue
        i = ans.find(c)
        while i > 0:
            head, rest = ans[:i], ans[i + len(c):]
            ok = not KEEP_REST.match(rest)
            if c in EXAMPLE:
                # the example must run to the end of the answer
                r = rest.rstrip(" .")
                if c == " (":
                    ok = ok and r.endswith(")") and r.count(")") == 1 and r.count("(") == 0
                else:
                    ok = ok and not re.search(r"[,;:]", r)
            if ok:
                out.append((head, rest))
            i = ans.find(c, i + 1)
    return out


def trim(it):
    if "<" in "".join(it["c"]) or len(it["c"]) < 4:
        return None
    ch = it["c"]; a = it["a"]; ans = ch[a]
    q = plain(it.get("q", ""))
    if re.search(r"\b(pair|match|matched|both|all of|two|differ|difference|differences|compare|comparing|contrast|versus|vs)\b", q, re.I) or re.search(r"[–—]| - ", ans):
        return None
    others = [x for i, x in enumerate(ch) if i != a]
    L = sorted(len(x) for x in others)
    if len(ans) <= L[-1] * 1.3:
        return None
    if re.search(r"\d", ans) and not re.search(r"[a-z]{3}", ans):
        return None
    best = None
    for head, rest in cuts(ans, q):
        h = head.rstrip(" ,;:—–-")
        if h.count("(") != h.count(")") or h.count("“") != h.count("”") or h.count('"') % 2:
            continue
        if len(h.split()) < 2 or END_BAD.search(h):
            continue
        if len(h) < L[0] * 0.7:
            continue
        hl = h.lower().rstrip(".")
        if any(hl == o.lower().rstrip(".") or o.lower().startswith(hl) or hl.startswith(o.lower().rstrip(".")) for o in others):
            continue
        # must still be the only one that says what the answer says
        if sum(1 for o in others if words(h) and words(h) <= words(o)) > 0:
            continue
        if ans.rstrip().endswith(".") and h[0].isupper():
            h += "."
        if best is None or len(h) > len(best):
            if len(h) <= L[-1] * 1.3 or best is None:
                best = h
    if best is None or len(best) >= len(ans) or len(best) > L[-1] * 1.45:
        return None
    return best


def fix_unit(d):
    n = 0
    for s in d["sets"]:
        for it in s["items"]:
            new = trim(it)
            if not new:
                continue
            old = it["c"][it["a"]]
            e = it.get("e", "")
            tail = old[len(new.rstrip(".")):]
            tw = words(tail)
            if tw and len(tw & words(plain(e))) < 0.6 * len(tw):
                it["e"] = (old if old.endswith(".") else old[0].upper() + old[1:] + ".") + (" " + e if e else "")
            it["c"][it["a"]] = new
            n += 1
    return n


def main():
    dry = "--dry" in sys.argv
    pre = [a for a in sys.argv[1:] if not a.startswith("--")]
    tot = 0; files = 0
    for f in sorted(glob.glob(ROOT + "*/*/*/*.json")):
        p = f[len(ROOT):]
        cc, subj = p.split("/")[:2]
        if pre:
            if not any(p.startswith(x) for x in pre):
                continue
        elif cc not in EN_CC or subj not in EN_SUBJ:
            continue
        d = json.load(open(f))
        if len(d["sets"]) > 5:
            continue
        before = json.dumps(d, ensure_ascii=False)
        n = fix_unit(d)
        if n:
            tot += n; files += 1
            if not dry:
                open(f, "w").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("trimmed", tot, "answers in", files, "units", "(dry)" if dry else "")


if __name__ == "__main__":
    main()
