# -*- coding: utf-8 -*-
"""
France Maths Terminale (spécialité, programme 2026 : BO n° 14 du 2 avril 2026, MENE2602919A, à partir de la rentrée 2027).
Les unités sont dans fr_term_a (analyse) et fr_term_b (intégrales, dénombrement, espace, probabilités).
  build(slug)  ← gen_fr_maths_terminale_<slug>.py      seed : 60700 + sort
"""
import random
from fr_ly1 import mix, unit
import fr_term_a as A
import fr_term_b as B

UNITS = A.UNITS_A + B.UNITS_B


def build(slug):
    for i, f in enumerate(UNITS, 1):
        R = random.Random(60700 + i)
        u = f(R)
        if u["slug"] != slug:
            continue
        seen = set()
        sets = [(t, mix(R, seen, parts)) for t, parts in u["sets"]]
        unit("terminale", R, u["slug"], u["dom"], u["std"], u["title"], u["short"], u["meta"], u["kb"], u["ks"], u["body"], u["faq"], sets, i)
        return
    raise KeyError(slug)
