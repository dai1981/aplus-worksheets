# -*- coding: utf-8 -*-
"""US ELA generator runner.  python3 ela_run.py grade-3 [slug|number ...]   seed: 610000 + 1000 x grade + sort"""
import importlib
import sys
import ela_common as C

FILES = {"grades-11-12": ["ela_g11a", "ela_g11b"], "grades-9-10": ["ela_g9a", "ela_g9b"], "grade-8": ["ela_g8a", "ela_g8b"], "grade-7": ["ela_g7a", "ela_g7b"], "grade-6": ["ela_g6a", "ela_g6b"], "kindergarten": ["ela_gka", "ela_gkb"], "grade-1": ["ela_g1a", "ela_g1b"], "grade-2": ["ela_g2a", "ela_g2b"], "grade-3": ["ela_g3a", "ela_g3b", "ela_g3c", "ela_g3d"], "grade-4": ["ela_g4a", "ela_g4b", "ela_g4c"], "grade-5": ["ela_g5a", "ela_g5b"]}
GN = {"kindergarten": 0, "grade-1": 1, "grade-2": 2, "grade-3": 3, "grade-4": 4, "grade-5": 5, "grade-6": 6, "grade-7": 7, "grade-8": 8,
      "grades-9-10": 9, "grades-11-12": 11}


def units(grade):
    out = []
    for f in FILES[grade]:
        try:
            m = importlib.import_module(f)
        except ModuleNotFoundError:
            continue
        out += m.UNITS
    return out


def build(grade, slug, sort, fn):
    U = C.Unit(610000 + 1000 * GN[grade] + sort)
    P = C.People(U.R)
    d = fn(U, P)
    C.make(grade, slug, sort, d["code"], d["std"], d["title"], d["short"], d["meta"], d["kb"], d["ks"], d["body"], d["faq"], d["sets"],
           domain=d.get("domain"))


if __name__ == "__main__":
    g = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn in units(g):
        if not want or slug in want or str(sort) in want:
            build(g, slug, sort, fn)
