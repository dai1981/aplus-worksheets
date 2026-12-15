"""python3 fix_any.py <入力ルート> <出力ルート> <データ.txt>
データの行：フォルダ/ページ.html|セット|番号|誤答1|誤答2|誤答3（data/*.json は c[0] が正解）"""
import json, os, re, sys
from engine import load, save, plain
src, out, data = sys.argv[1:4]
by = {}
JR = None
def jr(w):
    global JR
    if JR is None:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "juken_fix"))
        import jruby as JR_
        JR_.load(src)
        JR = JR_
    return [JR.ruby(x) for x in w]
for line in open(data, encoding="utf-8").read().strip().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    p, s, n, *w = re.split(r"\|(?![^{]*\})", line)
    assert len(w) == 3 and all(x.strip() for x in w), line
    by.setdefault(p, []).append((int(s), int(n), w))
def fix(it, a, w, tag):
    ans = it["c"][a]
    old = [x for k, x in enumerate(it["c"]) if k != a]
    assert plain(ans) not in [plain(x) for x in w], tag
    assert len(set(plain(x) for x in w)) == 3, tag
    it["c"] = [ans if k == a else w.pop(0) for k in range(4)]
    L = [len(plain(x)) for x in it["c"]]
    o = [L[k] for k in range(4) if k != a]
    r = L[a] / max(o)
    if r >= 1.3 or L[a] / min(o) < 0.6:
        print("check", tag, round(r, 2), [plain(x) for x in it["c"]])
    new = [x for k, x in enumerate(it["c"]) if k != a]
    for o, n in zip(old, new):
        if o in it["q"]:
            it["q"] = it["q"].replace(o, n)
        elif plain(o) in plain(it["q"]):
            print("stem not updated", tag, plain(o))
for p, fx in sorted(by.items()):
    dst = os.path.join(out, p)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if p.endswith(".json"):
        d = json.load(open(os.path.join(src, p), encoding="utf-8"))
        for si, n, w in fx:
            fix(d["items"][n], 0, jr(w), (p, si, n))
        open(dst, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    else:
        s, sets = load(os.path.join(src, p))
        for si, n, w in fx:
            it = sets[si]["items"][n]
            if os.environ.get("MRUBY"):
                sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "juken_fix"))
                import mruby
                w = [mruby.ruby(x) for x in w]
            fix(it, it["a"], list(w), (p, si, n))
        save(s, sets, dst)
print(len(by), "files")
if JR:
    for k, t in JR.MISS:
        print("MISS", k, "|", t)
    for k, r, t in JR.WARN:
        print("reading?", k, r, "|", t)
