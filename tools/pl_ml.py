# -*- coding: utf-8 -*-
"""Polska / matematyka, liceum ogólnokształcące, zakres podstawowy（podstawa programowa dla liceum, Dz.U. 2018 poz. 467 z późn. zm., Dz.U. 2024 poz. 1019）。
共通部品と単元。liceum-1（pl_ml1）・liceum-2（pl_ml2）・liceum-3〜4（pl_ml3）の units(lv)（lv = 1〜4）。
"""
import math
from fractions import Fraction as F
from pl_common import num, dec, mcq, NB, Kids  # noqa: F401
import pl_m1 as M1
from pl_m4 import fr, fi  # noqa: F401
from pl_m6 import expr  # noqa: F401

R = None
K = None


def setup(rnd):
    global R
    R = rnd      # Kids は使わない（乱数を消費しないので klasy 1–8 の既存の単元は変わらない）


def ri(a, b):
    return R.randint(a, b)


def ch(xs):
    return R.choice(list(xs))


cap = M1.cap
unit = M1.unit
MI = "−"


def n(v):
    """liczba całkowita lub ułamek (Fraction) → tekst"""
    v = F(v)
    return num(v.numerator) if v.denominator == 1 else fi(v)


def sgn(v):
    """liczba w nawiasie, gdy ujemna"""
    v = F(v)
    return "(" + n(v) + ")" if v < 0 else n(v)


def FR(t, b):
    return "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s</span></span>" % (t, b)


def poly(cs, v="x"):
    """[a, b, c] (od najwyższej potęgi) → 'ax² + bx + c'"""
    d = len(cs) - 1
    sup = {0: "", 1: "", 2: "²", 3: "³", 4: "⁴", 5: "⁵"}
    terms = []
    for i, c in enumerate(cs):
        p = d - i
        terms.append((c, (v + sup[p]) if p else ""))
    return expr(terms)


def lin(a, b, v="x"):
    """y = ax + b（a, b mogą być ułamkami）"""
    a, b = F(a), F(b)
    out = ""
    if a != 0:
        aa = abs(a)
        out = ("" if aa == 1 else n(aa)) + v
        if a < 0:
            out = MI + out
    if b != 0 or not out:
        if not out:
            return n(b)
        out += (" − " if b < 0 else " + ") + n(abs(b))
    return out


def surd(k, m):
    """k√m（po uproszczeniu）"""
    if m == 1:
        return num(k)
    if k == 1:
        return "√%d" % m
    if k == -1:
        return MI + "√%d" % m
    return "%s√%d" % (num(k), m)


def simp(s):
    """√s → (k, m), s = k²·m"""
    k = 1
    for d in range(2, int(math.isqrt(s)) + 1):
        while s % (d * d) == 0:
            s //= d * d
            k *= d
    return k, s


def sq(s):
    k, m = simp(s)
    return surd(k, m)


def W(q, ans, cands, e):
    """mcq bez dopełniania liczbami（za mało błędnych → None）"""
    return mcq(q, ans, [c for c in cands if c is not None], e, fill=False)


def sysx(a, b):
    return "<span class='sys'>%s<br>%s</span>" % (a, b)


LO, LC, RO, RC = "(", "⟨", ")", "⟩"
INF = "+∞"
NINF = MI + "∞"


def iv(a, b, lc=False, rc=False):
    sa = NINF if a is None else n(a)
    sb = INF if b is None else n(b)
    return "%s%s; %s%s" % (LC if lc and a is not None else LO, sa, sb, RC if rc and b is not None else RO)


TRIP = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 12, 15), (12, 16, 20), (20, 21, 29), (9, 40, 41), (15, 20, 25)]
