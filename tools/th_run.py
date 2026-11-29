# -*- coding: utf-8 -*-
"""
ประเทศไทย / คณิตศาสตร์ の単元を作る。
python3 tools/th_run.py p4 [番号…]      （ป.4。m1 は ม.1。番号は sort）
単元は th_pN.py・th_mN.py の UNITS（U(...) を返す関数のリスト）。seed は 60000 + 100 × 学年（ม.N は 6 + N）+ sort。
"""
import importlib
import sys
import th_common as C


def U(slug, dom, std, title, short, meta, kb, ks, think, ex, mist, faq, sets):
    return dict(slug=slug, dom=dom, std=std, title=title, short=short, meta=meta, kb=kb, ks=ks,
                think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def grade_of(key):
    n = int(key[1:])
    return ("prathom-%d" % n, n) if key[0] == "p" else ("matthayom-%d" % n, 6 + n)


def build(spec, grade):
    import de_common as D
    D.num = C.num            # 絵（数直線・棒グラフ）の数もタイ式に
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
                spec["kb"], spec["ks"], body, spec["faq"], sets, spec["sort"], grade)


def main(argv):
    key = argv[0]
    grade, n = grade_of(key)
    mod = importlib.import_module("th_" + key)
    want = set(int(x) for x in argv[1:])
    for sort, fn in enumerate(mod.UNITS, 1):
        if want and sort not in want:
            continue
        C.seed(60000 + 100 * n + sort)
        spec = fn()
        spec["sort"] = sort
        build(spec, grade)
        print("wrote", grade, spec["slug"])


if __name__ == "__main__":
    main(sys.argv[1:])
