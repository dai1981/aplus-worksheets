# -*- coding: utf-8 -*-
"""ประเทศไทย / คณิตศาสตร์ มัธยมศึกษา：式の部品"""
from fractions import Fraction as F
from th_common import num, frac, mcq, fq, NB, ch, ri


def sn(n):
    """負の数はかっこ：(−3)"""
    return "(%s)" % num(n) if n < 0 else num(n)


def fs(f, par=False):
    """Fraction → 分数の HTML（負は −、par=True で負のときかっこ）"""
    f = F(f)
    if f.denominator == 1:
        s = num(f.numerator)
    else:
        s = ("−" if f < 0 else "") + frac(abs(f.numerator), f.denominator)
    return "(%s)" % s if par and f < 0 else s


def term(c, var, first=False):
    """係数 c と文字 var の項（3x、−x、+ 5）"""
    c = F(c)
    if c == 0:
        return ""
    a = abs(c)
    body = (("" if a == 1 and var else fs(a)) + var) if var else fs(a)
    if first:
        return ("−" if c < 0 else "") + body
    return (" − " if c < 0 else " + ") + body


def expr(terms):
    """[(係数, 文字)] → 2x² − 3x + 5"""
    out = ""
    for c, v in terms:
        if F(c) == 0:
            continue
        out += term(c, v, first=(out == ""))
    return out or "0"


def lin(a, b, var="x"):
    return expr([(a, var), (b, "")])


def M(q, correct, cands, e):
    """誤答が 3 つそろわないと None"""
    seen = {correct}
    w = []
    for c in cands:
        if c is None or c in seen:
            continue
        seen.add(c)
        w.append(c)
    if len(w) < 3:
        return None
    return mcq(q, correct, w[:3], e, neg=True)


def MN(q, v, cands, e, unit=""):
    """数の答え（Fraction・int）"""
    f = lambda x: fs(x) + (" " + unit if unit else "")
    return M(q, f(v), [f(x) for x in cands if x is not None and F(x) != F(v)], e)


KS = [None]


def kk(n):
    """種類 0..n を選ぶ。K() で包むと決めた種類だけ"""
    return ch(KS[0]) if KS[0] else ri(0, n)


def K(f, *ks):
    """maker f の種類を ks に限る"""
    def mk():
        KS[0] = list(ks)
        try:
            return f()
        finally:
            KS[0] = None
    mk.__name__ = "%s_%s" % (f.__name__, "".join(map(str, ks)))
    return mk
