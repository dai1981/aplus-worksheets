# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 6–12 の共通部品（vn_common の上）。
・M(q, đáp án, [nhiễu], lời giải)：4 択。負の数も残す。誤答が 3 つそろわないと None（作り直し）
・sn（−3、分数は HTML）、par（負の数をかっこに）、dz（分数 → 2,5）、poly（2x² − 3x + 5）、rt（√ の簡約）
・数は vn_common.num（4 けたはそのまま、5 けた以上はノーブレークスペース）、小数はコンマ
"""
import math
import re
from fractions import Fraction as Fr
import de_common as D
import vn_common as C
from vn_common import ri, ch, name, two_names, num, cap, pic, fig, svg_wrap, text, line, INK, GREEN, RED, BLUE, FILL, NB, dong  # noqa: F401
from vn_p import named  # noqa: F401
from vn_l1 import U, R_sample  # noqa: F401
from vn_l2 import _bank_h as bank  # noqa: F401

MINUS = "−"


def M(q, c, cands, e):
    c = str(c)
    seen, w = {c}, []
    for x in cands:
        if x is None:
            continue
        x = str(x)
        if x and x not in seen:
            seen.add(x)
            w.append(x)
    if len(w) < 3:
        return None
    return D.mcq(q, c, w[:3], e, True)


def fq(f):
    f = Fr(f)
    if f.denominator == 1:
        return sn(f.numerator)
    s = "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (abs(f.numerator), f.denominator)
    return (MINUS if f < 0 else "") + s


def dz(f):
    """Fraction → '2,5'（有限小数でないと ValueError）"""
    f = Fr(f)
    d = f.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        raise ValueError("not terminating")
    k = 0
    while f.denominator != 1:
        f *= 10
        k += 1
    n = int(f)
    neg = n < 0
    n = abs(n)
    s = str(n).rjust(k + 1, "0")
    ip, fp = (s[:-k], s[-k:]) if k else (s, "")
    fp = fp.rstrip("0")
    return (MINUS if neg else "") + num(int(ip)) + ("," + fp if fp else "")


def sn(x):
    """数を表示：int → −5、Fraction → 分数（HTML）、float → 小数"""
    if isinstance(x, Fr):
        return fq(x) if x.denominator != 1 else sn(x.numerator)
    if isinstance(x, float):
        return dz(Fr(str(round(x, 10))))
    x = int(x)
    return (MINUS if x < 0 else "") + num(abs(x))


def sd(x):
    """小数（Fraction か str）→ コンマ"""
    return dz(Fr(str(x)) if not isinstance(x, Fr) else x)


def par(x):
    s = sn(x) if not isinstance(x, str) else x
    return "(" + s + ")" if s.startswith(MINUS) else s


SUP = {"0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻", "n": "ⁿ"}


def sup(n):
    return "".join(SUP[c] for c in str(n))


def pw(base, e):
    b = str(base)
    if isinstance(base, int) and base < 0:
        b = "(" + sn(base) + ")"
    return b + sup(e) if e != 1 else b


def term(c, mono, first):
    """係数 c（int/Fraction）× mono（'x²' など、'' なら定数）"""
    c = Fr(c)
    if c == 0:
        return ""
    sign = MINUS if c < 0 else "+"
    a = abs(c)
    if mono and a == 1:
        body = mono
    else:
        body = (fq(a) if a.denominator != 1 else num(int(a))) + mono
    if first:
        return (MINUS if c < 0 else "") + body
    return " %s %s" % (sign, body)


def poly(cs, var="x"):
    """[a_n, …, a_0] → '2x² − 3x + 5'"""
    n = len(cs) - 1
    out = ""
    for i, c in enumerate(cs):
        e = n - i
        mono = "" if e == 0 else var + (sup(e) if e > 1 else "")
        t = term(c, mono, out == "")
        out += t
    return out or "0"


def terms(pairs):
    """[(c, 'xy²'), …] → 多変数の式"""
    out = ""
    for c, mono in pairs:
        out += term(c, mono, out == "")
    return out or "0"


def lin(a, b, var="x"):
    return poly([a, b], var)


def rt(n):
    """√n → (k, m)（k√m）"""
    k, m = 1, n
    d = 2
    while d * d <= m:
        while m % (d * d) == 0:
            m //= d * d
            k *= d
        d += 1
    return k, m


def surd(k, m):
    """k√m の表示"""
    if m == 1:
        return sn(k)
    if k == 1:
        return "√" + str(m)
    if k == -1:
        return MINUS + "√" + str(m)
    return sn(k) + "√" + str(m)


def sqrt_s(n):
    return surd(*rt(n))


def uniq(f):
    """同じ問題文を 2 回出さない maker（単元の中で共有）"""
    seen = set()

    def mk():
        it = f()
        if not it:
            return None
        k = re.sub(r"\s+", " ", it["q"])
        if k in seen:
            return None
        seen.add(k)
        return it
    mk.__name__ = getattr(f, "__name__", "u")
    return mk


def S(title, *parts):
    return (title, list(parts))


def mkn(f, n):
    f.__name__ = n
    return f


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def factor(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def fac_s(f):
    return " · ".join(pw(p, e) for p, e in sorted(f.items()))


def setstr(xs):
    return "{" + "; ".join(sn(x) for x in xs) + "}"


def deg(x):
    return sn(x) + "°" if not isinstance(x, str) else x + "°"


def plot(fs, xr, yr, pts=(), label="đồ thị", W=330, H=250):
    import de_k10
    return pic(de_k10.kurve(fs, xr, yr, pts, W, H, label), label, lg=True)


def figure(pts, segs, sides=(), right=(), W=340, H=230, ticks=(), dashed=(), label="hình vẽ"):
    import fr_c4
    return pic(fr_c4.figure(pts, segs, sides, right, W, H, label, ticks, dashed), label)
