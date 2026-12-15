#!/usr/bin/env python3
"""Find correct answers that are much longer than every wrong choice.

A question gives itself away when only the right answer is long. Long = the
answer has 5 or more words and is 1.5 times the longest wrong choice or more.

  python3 tools/long_answers.py                       # count per country/subject
  python3 tools/long_answers.py us/sat [out.json]     # list the answers to fix

The list maps each answer (not yet in tools/distractors/*.json) to an example
question and its wrong choices. Write one new wrong choice of about the same
length per answer into a new tools/distractors/<name>.json ({answer: choice}),
then run tools/apply_distractors.py. Exam generators keep it on regeneration
(ws_common.balance applies the map), and check.py reports units that lost it.
"""
import collections, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")
sys.path.insert(0, HERE)
import apply_distractors as AD

T = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def is_long(it):
    c = [T(x) for x in it["c"]]
    a = c[it["a"]]
    o = [x for i, x in enumerate(c) if i != it["a"]]
    return len(a.split()) >= 5 and len(a) >= 1.5 * max(len(x) for x in o)


def main():
    want = sys.argv[1] if len(sys.argv) > 1 else None
    done = AD.load()
    count, total, todo = collections.Counter(), collections.Counter(), {}
    for f in sorted(glob.glob(os.path.join(CONTENT, "*", "*", "*", "*.json"))):
        p = os.path.relpath(f, CONTENT).split(os.sep)
        if p[0] == "jp":
            continue
        cs = p[0] + "/" + p[1]
        if want and cs != want:
            continue
        for s in json.load(open(f, encoding="utf-8"))["sets"]:
            for it in s["items"]:
                total[cs] += 1
                if not is_long(it):
                    continue
                count[cs] += 1
                ans = it["c"][it["a"]]
                if want and ans not in done and ans not in todo:
                    todo[ans] = {"q": T(it["q"])[-300:], "wrong": [it["c"][i] for i in range(len(it["c"])) if i != it["a"]],
                                 "unit": "/".join(p)[:-5]}
    if want:
        out = sys.argv[2] if len(sys.argv) > 2 else None
        txt = json.dumps(todo, ensure_ascii=False, indent=1)
        open(out, "w", encoding="utf-8").write(txt) if out else print(txt)
        print("%s: %d long, %d answers to write" % (want, count[want], len(todo)), file=sys.stderr)
        return
    for cs, n in count.most_common():
        print("%-32s %6d  %4.1f%%" % (cs, n, 100.0 * n / total[cs]))
    print("total", sum(count.values()), "of", sum(total.values()))


if __name__ == "__main__":
    main()
