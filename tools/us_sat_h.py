# -*- coding: utf-8 -*-
"""Small helpers for the SAT generators (us_sat_*.py): numbers, expressions, answer choices and simple pictures."""
from fractions import Fraction as F
from math import gcd
from uk_11p_ma import TIER   # noqa: F401
from uk_11p_vr import mcq    # noqa: F401  (q, ans, [wrong], e) -> item, None if fewer than 3 different wrong answers

MI = "−"
X = "<i>x</i>"
Y = "<i>y</i>"


def v(s):
    return "<i>%s</i>" % s


def fr(a, b):
    return "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s</span></span>" % (a, b)


def com(n):
    return "{:,}".format(int(n))


def N(x, dec=False):
    """a number: 12, −3, 1,250, a fraction 3/4 (or a decimal when dec=True and it ends within 3 places)"""
    x = F(x)
    s = MI if x < 0 else ""
    a = abs(x)
    if a.denominator == 1:
        return s + com(a.numerator)
    if dec:
        d = D(a)
        if d is not None:
            return s + d
    return s + fr(a.numerator, a.denominator)


def D(x, places=3):
    """exact decimal with commas, or None if it needs more than `places` decimal places"""
    x = F(x)
    for k in range(places + 1):
        y = x * 10 ** k
        if y.denominator == 1:
            n = abs(y.numerator)
            ip, fp = divmod(n, 10 ** k)
            out = com(ip) + ("." + str(fp).rjust(k, "0") if k else "")
            return (MI if x < 0 else "") + out
    return None


def R2(x, places=2):
    """rounded decimal (for money and measurements)"""
    s = "{:,.%df}" % places
    t = s.format(abs(float(x)))
    return (MI if float(x) < 0 else "") + t


def money(x):
    x = F(x)
    if x.denominator == 1:
        return "$" + com(x)
    return "$" + "{:,.2f}".format(float(x))


def P(x):
    """number in parentheses if negative"""
    s = N(x)
    return "(%s)" % s if F(x) < 0 else s


def term(c, var, first):
    c = F(c)
    if c == 0:
        return ""
    a = abs(c)
    if var and a == 1:
        body = var
    elif a.denominator == 1:
        body = com(a.numerator) + var
    else:
        body = fr(a.numerator, a.denominator) + var
    if first:
        return (MI if c < 0 else "") + body
    return (" %s " % (MI if c < 0 else "+")) + body


def E(*terms):
    """E((3, X), (-2, "")) -> 3x − 2"""
    out = ""
    for c, var in terms:
        out += term(c, var, out == "")
    return out or "0"


SUP = {2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹"}


def xp(k, var=X):
    if k == 0:
        return ""
    if k == 1:
        return var
    return var + (SUP[k] if k in SUP else "<sup>%d</sup>" % k)


def poly(cs, var=X):
    """coefficients from the highest power down"""
    n = len(cs) - 1
    return E(*[(c, xp(n - i, var)) for i, c in enumerate(cs)])


def lin(a, var=X):
    """(x − a) without parentheses"""
    a = F(a)
    if a == 0:
        return var
    return "%s %s %s" % (var, MI if a > 0 else "+", N(abs(a)))


def W(xs, ans, f=N):
    """format numeric wrong answers, dropping the answer and repeats"""
    out = []
    for x in xs:
        if x is None:
            continue
        try:
            s = f(x)
        except (ZeroDivisionError, TypeError, ValueError):
            continue
        if s is None or s == f(ans) or s in out:
            continue
        out.append(s)
    return out


def QN(q, ans, wrongs, e, f=N, unit="", near=(1, -1, 2, -2, 3)):
    ans = F(ans)
    ws = W(list(wrongs) + [ans + d for d in near], ans, f)
    return mcq(q, f(ans) + unit, [w + unit for w in ws], e)


def pick(R, xs):
    return xs[R.randrange(len(xs))]


def nz(R, lo, hi):
    while True:
        k = R.randint(lo, hi)
        if k:
            return k


def lcm(a, b):
    return a * b // gcd(a, b)


# ------------------------------------------------------------ pictures
def svg(w, h, body, label):
    return ("<svg data-pf='lg' viewBox='0 0 %d %d' width='%d' role='img' aria-label='%s' xmlns='http://www.w3.org/2000/svg' "
            "font-family='Arial, sans-serif'>%s</svg>" % (w, h, min(w, 360), label, body))


def grid_plot(xmax, ymax, pts=(), lines=(), xl="x", yl="y", label="graph", xstep=1, ystep=1, curve=None):
    """first-quadrant grid. pts [(x, y)], lines [(x1, y1, x2, y2)], curve [(x, y), ...] (polyline)"""
    W0, H0, L, B = 320, 260, 40, 30
    gw, gh = W0 - L - 12, H0 - B - 12
    sx, sy = gw / float(xmax), gh / float(ymax)

    def X0(x):
        return L + x * sx

    def Y0(y):
        return H0 - B - y * sy
    b = ""
    i = 0
    while i <= xmax + 1e-9:
        b += "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='#dde' />" % (X0(i), Y0(0), X0(i), Y0(ymax))
        b += "<text x='%.1f' y='%d' font-size='11' text-anchor='middle'>%s</text>" % (X0(i), H0 - B + 14, N(i, True))
        i += xstep
    j = 0
    while j <= ymax + 1e-9:
        b += "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='#dde' />" % (X0(0), Y0(j), X0(xmax), Y0(j))
        b += "<text x='%d' y='%.1f' font-size='11' text-anchor='end'>%s</text>" % (L - 4, Y0(j) + 4, N(j, True))
        j += ystep
    b += "<line x1='%d' y1='%.1f' x2='%.1f' y2='%.1f' stroke='#333' stroke-width='1.5'/>" % (L, Y0(0), X0(xmax), Y0(0))
    b += "<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='#333' stroke-width='1.5'/>" % (L, Y0(0), L, Y0(ymax))
    b += "<text x='%.1f' y='%d' font-size='12' text-anchor='end' font-style='italic'>%s</text>" % (X0(xmax), H0 - 2, xl)
    b += "<text x='%d' y='12' font-size='12' font-style='italic'>%s</text>" % (4, yl)
    for (x1, y1, x2, y2) in lines:
        b += "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='#1565c0' stroke-width='2'/>" % (X0(x1), Y0(y1), X0(x2), Y0(y2))
    if curve:
        b += "<polyline fill='none' stroke='#1565c0' stroke-width='2' points='%s'/>" % " ".join("%.1f,%.1f" % (X0(x), Y0(y)) for x, y in curve)
    for (x, y) in pts:
        b += "<circle cx='%.1f' cy='%.1f' r='3.5' fill='#c62828'/>" % (X0(x), Y0(y))
    return svg(W0, H0, b, label)


def tbl(head, rows):
    h = "<table class='sn-table'><tr>%s</tr>" % "".join("<th>%s</th>" % x for x in head)
    for r in rows:
        h += "<tr>%s</tr>" % "".join("<td>%s</td>" % x for x in r)
    return h + "</table>"
