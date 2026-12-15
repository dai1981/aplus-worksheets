#!/usr/bin/env python3
"""Give long correct answers a distractor of similar length.

tools/distractors/*.json maps a correct answer (plain text) to one new, wrong
choice of about the same length. In every unit where that answer appears, the
new choice replaces the distractor it expands (or else the shortest one), so the
answer is no longer the only long choice. Run after regenerating a unit, after
tools/trim_answers.py.

  python3 tools/apply_distractors.py [--dry]
"""
import glob, json, re, sys

W = lambda t: set(re.findall(r"[a-z]{3,}", t.lower()))


def load():
    m = {}
    for f in sorted(glob.glob("tools/distractors/*.json")):
        m.update(json.load(open(f)))
    return m


def apply_item(it, m):
    if len(it["c"]) < 4:
        return False
    a = it["a"]; ans = it["c"][a]
    new = m.get(ans)
    if not new:
        return False
    low = [c.lower().rstrip(".") for c in it["c"]]
    if new.lower().rstrip(".") in low:
        return False
    others = [i for i in range(len(it["c"])) if i != a]
    wn = W(new)
    sub = [i for i in others if W(it["c"][i]) and W(it["c"][i]) <= wn]
    k = sub[0] if sub else min(others, key=lambda i: len(it["c"][i]))
    it["c"][k] = new
    return True


def main():
    dry = "--dry" in sys.argv
    m = load()
    tot = files = 0
    for f in sorted(glob.glob("content/*/*/*/*.json")):
        if f.startswith("content/jp/"):
            continue
        d = json.load(open(f))
        if len(d["sets"]) > 5:
            continue
        n = sum(apply_item(it, m) for s in d["sets"] for it in s["items"])
        if n:
            tot += n; files += 1
            if not dry:
                open(f, "w").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("replaced", tot, "distractors in", files, "units", "(dry)" if dry else "")


if __name__ == "__main__":
    main()
