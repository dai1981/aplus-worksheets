# -*- coding: utf-8 -*-
"""Nederland / wiskunde onderbouw vo (klas 1–3): gedeelde hulpjes voor nl_vo1, nl_vo2, nl_vo3.
Getallen: 4 cijfers zonder punt, 5 en meer met een punt (12.000), komma voor decimalen, negatief met −."""
from fractions import Fraction as F
from nl_common import num, dec, mcq, NB, Kids, fr, text, line, wrap, INK, GREEN, FILL, RED, BLUE  # noqa: F401

R = None
K = None
MIN = "−"


def setup(rnd):
    global R, K
    R = rnd
    K = Kids(rnd)


def ri(a, b):
    return R.randint(a, b)


def ch(xs):
    return R.choice(list(xs))


def nz(a, b):
    """willekeurig geheel getal ≠ 0 tussen a en b"""
    while True:
        v = R.randint(a, b)
        if v:
            return v


def unit(slug, dom, title, short, std, meta, kb, ks, sets, think, ex, mist, faq):
    return dict(slug=slug, dom=dom, title=title, short=short, std=std, meta=meta, kb=kb, ks=ks,
                sets=sets, think=think, ex=ex, mist=mist, faq=faq)


def sf(x):
    """Fraction/int → tekst of HTML-breuk, met − voor negatief (onechte breuk blijft onecht)"""
    x = F(x)
    if x.denominator == 1:
        return num(x.numerator)
    s = fr(abs(x.numerator), x.denominator)
    return (MIN if x < 0 else "") + s


def sn(x):
    if isinstance(x, float):
        return dd(x)
    return sf(x)


def par(x):
    s = sn(x)
    return "(%s)" % s if (x < 0) else s


def dd(x, p=None):
    """decimaal met komma; p = aantal decimalen (None: zo kort mogelijk, max 3)"""
    x = float(x)
    if p is None:
        if abs(x - round(x)) < 1e-9:
            return num(int(round(x)))
        return dec(x)
    return dec(round(x + (1e-9 if x >= 0 else -1e-9), p), p)


def wr(v, cands, fmt=sn):
    """foute antwoorden: kandidaten, aangevuld met getallen in de buurt"""
    good = fmt(v)
    out = []
    for c in list(cands) + ([v + 1, v - 1, v + 2, -v, v * 2, v + 10, v - 3] if not isinstance(v, str) else []):
        try:
            s = fmt(c)
        except Exception:
            continue
        if s != good and s not in out:
            out.append(s)
    return out


def mq(q, v, cands, e, fmt=sn):
    return mcq(q, fmt(v), wr(v, cands, fmt), e)


def term(k, var, first):
    k = F(k)
    if k == 0:
        return ""
    sgn = MIN if k < 0 else "+"
    a = abs(k)
    body = (sf(a) if a != 1 or not var else "") + var
    if first:
        return (MIN if k < 0 else "") + body
    return " %s %s" % (sgn, body)


def expr(terms):
    """[(k, 'x²'), (k, 'x'), (k, '')] → '2x² − 3x + 5'"""
    out = ""
    for k, var in terms:
        t = term(k, var, out == "")
        out += t
    return out or "0"


def lin(a, b, var="x"):
    return expr([(a, var), (b, "")])


def eq(a, b, var="x", y="y"):
    return "%s = %s" % (y, lin(a, b, var))


def kosy(lines=(), pts=(), lo=-6, hi=6, label="assenstelsel"):
    import de_k8
    return de_k8.kosy(lines, pts, lo, hi, label=label)


def rdriehoek(a, b, c, ang=None, ang_txt="", w=4, h=3, names=("A", "B", "C"), label="rechthoekige driehoek"):
    import de_k9
    return de_k9.rdreieck(a, b, c, ang, ang_txt, w, h, names, label)
