"""python3 fix_ct.py <フォルダ> <出力フォルダ> [データ（data_ct_long.py か .txt）]：正解だけが長い問題の誤答を置きかえる"""
import os, re, sys
from engine import load, save, plain
src, out = sys.argv[1], sys.argv[2]
if len(sys.argv) > 3 and sys.argv[3].endswith(".txt"):
    DATA = open(sys.argv[3], encoding="utf-8").read()
else:
    from data_ct_long import DATA
by = {}
for line in DATA.strip().splitlines():
    p, s, n, *w = line.split("|")
    assert len(w) == 3, line
    by.setdefault(p, []).append((int(s), int(n), w))
for p, fx in sorted(by.items()):
    s, sets = load(os.path.join(src, p + ".html"))
    for si, n, w in fx:
        it = sets[si]["items"][n]
        ans = it["c"][it["a"]]
        assert plain(ans) not in [plain(x) for x in w], (p, si, n)
        it["c"] = [ans if k == it["a"] else w.pop(0) for k in range(4)]
        L = [len(plain(x)) for x in it["c"]]
        ratio = L[it["a"]] / max(L[k] for k in range(4) if k != it["a"])
        if ratio >= 1.3:
            print("still long", p, si, n, round(ratio, 2), [plain(x) for x in it["c"]])
    save(s, sets, os.path.join(out, p + ".html"))
print(len(by), "pages")
