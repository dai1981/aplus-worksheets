# -*- coding: utf-8 -*-
"""
Polska / matematyka, klasy 1–8（podstawa programowa, Dz.U. 2026 poz. 378）。
python3 tools/pl_run.py klasa|liceum-N [numer…]   seed は 33000 + 100 × klasa + numer（liceum-N は klasa = 10 + N）。
単元は pl_m1（klasy 1–3）・pl_m4（4–5）・pl_m6（6–8）の units(lv)。並び順が sort。
"""
import random
import sys
import pl_m1 as M1
import pl_common as N

MODS = [M1]
try:
    import pl_m4 as M4
    MODS.append(M4)
except ImportError:
    M4 = None
try:
    import pl_m6 as M6
    MODS.append(M6)
except ImportError:
    M6 = None
import pl_ml
MODS.append(pl_ml)


def units(lv):
    if lv >= 11:
        import importlib
        return importlib.import_module({11: "pl_ml1", 12: "pl_ml2", 13: "pl_ml3", 14: "pl_ml3"}[lv]).units(lv - 10)
    if lv <= 3:
        return M1.units(lv)
    if lv <= 5:
        return M4.units(lv)
    return M6.units(lv)


def grade_of(lv):
    return "liceum-%d" % (lv - 10) if lv >= 11 else "klasa-%d" % lv


def build(lv, i):
    rnd = random.Random(33000 + 100 * lv + i)
    units(lv)
    for m in MODS:
        m.setup(rnd)
    d = units(lv)[i - 1]()
    seen = set()
    sets = []
    for t, parts in d["sets"]:
        try:
            sets.append((t, N.mix(rnd, seen, [(m, n) for m, n in parts if n])))
        except AssertionError as e:
            raise AssertionError("%s / %s / %s: %s" % (d["slug"], t, [getattr(m, "__name__", "?") for m, _ in parts], e))
    body = N.lesson(d["think"], [N.example(q, s, a) for q, s, a in d["ex"]], d["mist"])
    faq = [{"q": q, "a": a} for q, a in d["faq"]]
    N.make_unit(rnd, d["slug"], d["dom"], d["std"], d["title"], d["short"], d["meta"], d["kb"], d["ks"], body, faq, sets, i, grade_of(lv))
    return d["slug"]


if __name__ == "__main__":
    a = sys.argv[1]
    lv = int(a.replace("liceum-", "")) + 10 if a.startswith("liceum-") else int(a.replace("klasa-", ""))
    want = sys.argv[2:]
    for i in range(1, len(units(lv)) + 1):
        if want and str(i) not in want:
            continue
        print(i, build(lv, i), flush=True)
