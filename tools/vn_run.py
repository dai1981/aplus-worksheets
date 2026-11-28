# -*- coding: utf-8 -*-
"""
Việt Nam / Toán の単元を作る。
python3 tools/vn_run.py 1 [番号…]      （lớp 1。番号は sort）
単元は vn_lN.py の UNITS（U(...) の関数）。seed は 50000 + 100 × lớp + sort。
"""
import sys
import importlib
import vn_common as C

GRADES = {n: "vn_l%d" % n for n in range(1, 13)}


def build(spec, grade):
    import de_common as D
    D.num = C.num            # 絵（数直線・棒グラフ）の数もベトナム式に（他国の部品が書きかえるため）
    seen = set()
    sets = []
    for t, parts in spec["sets"]:
        try:
            sets.append((t, C.mix(C.R, seen, parts)))
        except AssertionError:
            print("FAIL", spec["slug"], t, [(m.__name__, n) for m, n in parts])
            raise
    body = C.lesson(spec["think"], spec["ex"], spec["mist"], spec.get("extra", ""))
    C.make_unit(C.R, spec["slug"], spec["dom"], spec["std"], spec["title"], spec["short"], spec["meta"],
                spec["kb"], spec["ks"], body, spec["faq"], sets, spec["sort"], "lop-%d" % grade)


def main(argv):
    g = int(argv[0])
    mod = importlib.import_module(GRADES[g])
    want = set(int(x) for x in argv[1:])
    for sort, fn in enumerate(mod.UNITS, 1):
        if want and sort not in want:
            continue
        C.seed(50000 + 100 * g + sort)
        spec = fn()
        spec["sort"] = sort
        build(spec, g)


if __name__ == "__main__":
    main(sys.argv[1:])
