# -*- coding: utf-8 -*-
"""
Nederland / rekenen-wiskunde groep 3–8（kerndoelen rekenen-wiskunde, SLO）。
python3 tools/nl_run.py groep [nummer…]   seed は 30000 + 100 × groep + nummer。
単元は nl_rek・nl_rek2・nl_rek3 の関数（groep を引数に取る）。GRADES が並び順。
"""
import random
import sys
import nl_rek as A
import nl_rek2 as B
import nl_rek3 as C
import nl_common as N

GRADES = {
    3: [A.getallen, A.optellen, C.geld, C.tijd, C.meten, C.vormen],
    4: [A.getallen, A.optellen, A.tafels, A.delen, C.geld, C.tijd, C.meten, C.grafieken],
    5: [A.getallen, A.optellen, A.tafels, A.vermenigvuldigen, A.delen, B.breuken, C.geld, C.tijd, C.meten, C.oppervlakte, C.grafieken, C.schatten],
    6: [A.getallen, A.optellen, A.vermenigvuldigen, A.delen, B.breuken, B.kommagetallen, B.verhoudingen, C.geld, C.tijd, C.meten, C.oppervlakte, C.vormen, C.grafieken, C.schatten],
    7: [A.getallen, A.vermenigvuldigen, A.delen, B.breuken, B.kommagetallen, B.procenten, B.verhoudingen, C.meten, C.oppervlakte, C.grafieken, C.schatten],
    8: [A.getallen, A.vermenigvuldigen, B.breuken, B.kommagetallen, B.procenten, B.verhoudingen, C.meten, C.oppervlakte, C.vormen, C.grafieken, C.negatief],
}


def build(g, i):
    rnd = random.Random(30000 + 100 * g + i)
    for m in (A, B, C):
        m.setup(rnd)
    d = GRADES[g][i - 1](g)
    seen = set()
    sets = []
    for t, parts in d["sets"]:
        try:
            sets.append((t, N.mix(rnd, seen, parts)))
        except AssertionError as e:
            raise AssertionError("%s / %s / %s: %s" % (d["slug"], t, [getattr(m, "__name__", "?") for m, _ in parts], e))
    body = N.lesson(d["think"], [N.example(q, s, a) for q, s, a in d["ex"]], d["mist"])
    faq = [{"q": q, "a": a} for q, a in d["faq"]]
    N.make_unit(rnd, d["slug"], d["dom"], d["std"], d["title"], d["short"], d["meta"], d["kb"], d["ks"], body, faq, sets, i, "groep-%d" % g)
    return d["slug"]


if __name__ == "__main__":
    g = int(sys.argv[1])
    want = sys.argv[2:]
    for i in range(1, len(GRADES[g]) + 1):
        if want and str(i) not in want:
            continue
        print(i, build(g, i), flush=True)
