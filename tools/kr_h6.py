# -*- coding: utf-8 -*-
"""
대한민국 고등학교 미적분Ⅱ（2022 개정 진로 선택）の 8 単元。build(key)：
  seq 수열의 극한 / series 급수 / explog 지수함수와 로그함수의 미분 / trig 삼각함수의 미분 / tech 여러 가지 미분법
  dapp 도함수의 활용 / itech 여러 가지 적분법 / iapp 정적분의 활용
誤答は「∞/∞에서 상수항의 비를 쓴다」「|r| = 1도 수렴한다고 한다」「등비급수의 합에 첫째항을 빼먹는다」
「(e^(ax))′ = e^(ax)로 a를 곱하지 않는다」「(ln x)′ = 1/x를 log_a x에도 쓴다」「(sin x)′ = −cos x」
「몫의 미분에서 분자의 순서를 바꾼다」「합성함수에서 속미분을 빠뜨린다」「부분적분에서 부호를 틀린다」
「변곡점과 극점을 같게 둔다」「넓이에서 아래쪽 부분을 음수로 더한다」から作る。
"""
import random
from fractions import Fraction as Fr
from kr_hs import M, N, neg, px, pmul, peval, surd, W, unit

R = random.Random(83601)
G = "calculus-2"
E = "e"


def nz(lo=-6, hi=6):
    while True:
        v = R.randint(lo, hi)
        if v:
            return v


def lim(to, body, var="n"):
    return "lim<sub>%s→%s</sub> %s" % (var, to, body)


def fr(a, b):
    w = lambda t: "(%s)" % t if " " in t else t
    return "%s/%s" % (w(a), w(b))


def ex(k, a=1, var="x"):
    """k·e^(a·var)"""
    k, a = Fr(k), Fr(a)
    if a == 0:
        return neg(k)
    p = ("" if a == 1 else ("−" if a == -1 else neg(a))) + var
    base = "e<sup>%s</sup>" % p
    if k == 1:
        return base
    if k == -1:
        return "−" + base
    return neg(k) + base


def epow(k, n):
    """k·e^n (number)"""
    k, n = Fr(k), int(n)
    if k == 0:
        return "0"
    b = "1" if n == 0 else (E if n == 1 else ("e<sup>%d</sup>" % n if n > 0 else ("1/e" if n == -1 else "1/e<sup>%d</sup>" % -n)))
    if n == 0:
        return neg(k)
    if b.startswith("1/"):
        return ("−" if k < 0 else "") + ("%s/%s" % (neg(abs(k)), b[2:]))
    if k == 1:
        return b
    if k == -1:
        return "−" + b
    return neg(k) + b


# ------------------------------------------------------------------ 수열의 극한
def s_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "rat":
            n = R.choice([1, 2])
            m = n + R.choice([0, 0, 1, -1])
            m = max(m, 1)
            P = [R.choice([1, 2, 3, 4, -2, -3])] + [R.randint(-5, 5) for _ in range(n)]
            Q = [R.choice([1, 2, 3, -1, 5])] + [R.randint(-5, 5) for _ in range(m)]
            if n == m:
                ok = neg(Fr(P[0], Q[0]))
            elif n < m:
                ok = "0"
            else:
                ok = "∞" if P[0] * Q[0] > 0 else "−∞"
            w = [neg(Fr(P[-1], Q[-1])) if Q[-1] else "1", "0", "∞", neg(Fr(P[0], Q[0])), "−∞", "1"]
            return M("<b>%s</b>의 값은?" % lim("∞", fr(px(P, "n"), px(Q, "n"))), ok, [x for x in w if x != ok],
                     "분모의 최고차항 n<sup>%d</sup>으로 분모·분자를 나누어요. <b>%s</b>" % (m, ok))
        if how == "exp":
            a, b = R.sample([2, 3, 4, 5, 6, 7], 2)
            hi, lo = max(a, b), min(a, b)
            k = R.choice(["up", "down"])
            c = R.choice([1, 2, 3])
            if k == "up":
                v = Fr(c * hi)
                q = fr("%s%d<sup>n+1</sup> + %d<sup>n</sup>" % ("" if c == 1 else "%d × " % c, hi, lo), "%d<sup>n</sup> + %d<sup>n</sup>" % (hi, lo))
                e = "분모·분자를 %d<sup>n</sup>으로 나누면 (%d × %d + (%d/%d)<sup>n</sup>) ÷ (1 + (%d/%d)<sup>n</sup>) → <b>%s</b>" % (hi, c, hi, lo, hi, lo, hi, neg(v))
                w = [c, c * lo, v + 1, Fr(c * hi, lo)]
            else:
                v = Fr(1, hi)
                q = fr("%d<sup>n</sup> − %d<sup>n</sup>" % (hi, lo), "%d<sup>n+1</sup> + %d<sup>n</sup>" % (hi, lo))
                e = "분모·분자를 %d<sup>n</sup>으로 나누면 (1 − (%d/%d)<sup>n</sup>) ÷ (%d + (%d/%d)<sup>n</sup>) → <b>%s</b>" % (hi, lo, hi, hi, lo, hi, neg(v))
                w = [hi, 1, Fr(1, lo), 0]
            return N("<b>%s</b>의 값은?" % lim("∞", q), v, w, e)
        if how == "sqrt":
            a = nz(-8, 8)
            v = Fr(a, 2)
            return N("<b>%s</b>의 값은?" % lim("∞", "(√(n² %s %dn) − n)" % ("+" if a > 0 else "−", abs(a))), v, [0, a, 2 * a, v + 1],
                     "분자를 유리화하면 %dn ÷ (√(n² %s %dn) + n) → %d/2 = <b>%s</b>" % (a, "+" if a > 0 else "−", abs(a), a, neg(v)))
        if how == "geo":
            rs = [Fr(1, 2), Fr(-1, 3), Fr(2, 3), Fr(3, 4), Fr(-2, 5), Fr(1, 3)]
            bad = [Fr(3, 2), Fr(-1), Fr(-4, 3), Fr(2), Fr(5, 4), Fr(-3, 2)]
            if R.random() < 0.5:
                r = R.choice(rs)
                ws = R.sample(bad, 3)
                show = lambda x: "{(%s)<sup>n</sup>}" % neg(x)
                return M("다음 수열 중 수렴하는 것은?", show(r), [show(x) for x in ws],
                         "등비수열 {r<sup>n</sup>}은 −1 &lt; r ≤ 1일 때 수렴해요. r = %s이므로 수렴해요. <b>%s</b>" % (neg(r), show(r)))
            r = R.choice(rs + [Fr(1)])
            v = 1 if r == 1 else 0
            return N("<b>%s</b>의 값은?" % lim("∞", "(%s)<sup>n</sup>" % neg(r)), v, [1 - v, neg(r) and r, "∞" and 2],
                     "|r| &lt; 1이면 r<sup>n</sup> → 0, r = 1이면 1이에요. <b>%s</b>" % v)
        if how == "cond":
            a, k = R.randint(-4, 5), R.choice([2, 3, 4])
            ok = "%s &lt; x ≤ %s" % (neg(a - k), neg(a + k))
            ws = ["%s ≤ x ≤ %s" % (neg(a - k), neg(a + k)), "%s &lt; x &lt; %s" % (neg(a - k), neg(a + k)), "%s ≤ x &lt; %s" % (neg(a - k), neg(a + k)),
                  "%s &lt; x ≤ %s" % (neg(-a - k), neg(-a + k))]
            return M("수열 {(%s)<sup>n</sup>}이 수렴하도록 하는 x의 값의 범위는?" % fr(px([1, -a]), str(k)), ok, ws,
                     "−1 &lt; (x %s %d)/%d ≤ 1이므로 %d &lt; x %s %d ≤ %d. <b>%s</b>" % ("−" if a >= 0 else "+", abs(a), k, -k, "−" if a >= 0 else "+", abs(a), k, ok))
        # 수렴하는 수열의 성질
        a, b = R.randint(1, 6), R.randint(-5, 5)
        c, d = R.choice([1, 2, 3]), R.randint(1, 5)
        v = Fr(c * a + b, a + d)
        return N("lim<sub>n→∞</sub> a<sub>n</sub> = %d일 때 <b>%s</b>의 값은?" % (a, lim("∞", fr("%sa<sub>n</sub> %s %d" % ("" if c == 1 else str(c), "+" if b >= 0 else "−", abs(b)), "a<sub>n</sub> + %d" % d))),
                 v, [Fr(c, 1), Fr(c * a, a + d), v + 1, Fr(b, d)], "수렴하는 수열의 극한의 성질로 a<sub>n</sub> 대신 %d를 넣어요: (%d + %s) ÷ (%d + %d) = <b>%s</b>" % (a, c * a, neg(b) if b >= 0 else "(" + neg(b) + ")", a, d, neg(v)))
    return mk


# ------------------------------------------------------------------ 급수
def g_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "geo":
            a = R.choice([1, 2, 3, 4, 5, 6, 8, 9])
            r = R.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(-1, 2), Fr(1, 4), Fr(-1, 3), Fr(3, 4), Fr(2, 5)])
            v = a / (1 - r)
            terms = [a * r ** i for i in range(3)]
            show = " + ".join(neg(t) if t >= 0 else "(" + neg(t) + ")" for t in terms) + " + ⋯"
            return N("등비급수 <b>%s</b>의 합은?" % show, v, [a / (1 + r), r / (1 - r) * a, Fr(a) / r if r else 0, v + a], "첫째항 %d, 공비 %s이고 |r| &lt; 1이므로 합 = %d ÷ (1 − %s) = <b>%s</b>" % (a, neg(r), a, "(" + neg(r) + ")" if r < 0 else neg(r), neg(v)))
        if how == "sigma":
            p, q = R.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 2)
            p, q = min(p, q), max(p, q)
            if Fr(p, q).denominator != q:
                return None
            k = R.choice([1, 2])
            r = Fr(p, q)
            v = r ** k / (1 - r)
            st = "n" if k == 1 else "n+1"
            return N("<b>Σ<sub>n=1</sub><sup>∞</sup> (%d/%d)<sup>%s</sup></b>의 값은?" % (p, q, st), v, [1 / (1 - r), r, v + 1, Fr(p, q - p) * 2], "첫째항 %s, 공비 %s인 등비급수: %s ÷ (1 − %s) = <b>%s</b>" % (neg(r ** k), neg(r), neg(r ** k), neg(r), neg(v)))
        if how == "tele":
            k = R.choice([1, 2, 3])
            c = R.choice([1, 2, 3, 4, 5, 6])
            v = Fr(c, k) * sum(Fr(1, i) for i in range(1, k + 1))
            show = "%d/(n(n + %d))" % (c, k)
            return N("<b>Σ<sub>n=1</sub><sup>∞</sup> %s</b>의 값은?" % show, v, [2 * v, Fr(c, k + 1), v + 1, Fr(c, k * (k + 1)), c * k],
                     "%s = %s(1/n − 1/(n + %d))로 나누면 앞뒤가 지워지고 %s × (%s) = <b>%s</b>" % (show, neg(Fr(c, k)), k, neg(Fr(c, k)), " + ".join("1/%d" % i for i in range(1, k + 1)), neg(v)))
        if how == "dec":
            d = R.randint(1, 98)
            if d % 11 == 0:
                return None
            v = Fr(d, 99)
            ab = "%02d" % d
            return N("순환소수 0.<span class='ov'>%s</span>을 등비급수 0.%s + 0.00%s + ⋯로 보고 분수로 나타내면?" % (ab, ab, ab), v, [Fr(d, 100), Fr(d, 90), Fr(d, 999), v + Fr(1, 99)],
                     "첫째항 %d/100, 공비 1/100이므로 (%d/100) ÷ (99/100) = <b>%s</b>" % (d, d, neg(v)))
        if how == "cond":
            a, k = R.randint(-4, 5), R.choice([2, 3, 4, 5])
            ok = "%s &lt; x &lt; %s" % (neg(a - k), neg(a + k))
            ws = ["%s &lt; x ≤ %s" % (neg(a - k), neg(a + k)), "%s ≤ x ≤ %s" % (neg(a - k), neg(a + k)), "%s &lt; x &lt; %s" % (neg(-a - k), neg(-a + k)), "x &lt; %s" % neg(a + k)]
            return M("급수 Σ<sub>n=1</sub><sup>∞</sup> (%s)<sup>n</sup>이 수렴하도록 하는 x의 값의 범위는?" % fr(px([1, -a]), str(k)), ok, ws,
                     "등비급수는 −1 &lt; r &lt; 1일 때만 수렴해요(r = 1이면 발산). <b>%s</b>" % ok)
        # Σ(a_n − k)가 수렴하면 a_n → k
        k, b = R.randint(2, 7), R.randint(1, 5)
        v = Fr(2 * k + b, k)
        return N("급수 Σ<sub>n=1</sub><sup>∞</sup> (a<sub>n</sub> − %d)이 수렴할 때 <b>%s</b>의 값은?" % (k, lim("∞", fr("2a<sub>n</sub> + %d" % b, "a<sub>n</sub>"))), v,
                 [2, Fr(b, k), v + 1, 0], "급수가 수렴하면 lim(a<sub>n</sub> − %d) = 0, 즉 a<sub>n</sub> → %d. (2 × %d + %d) ÷ %d = <b>%s</b>" % (k, k, k, b, k, neg(v)))
    return mk


# ------------------------------------------------------------------ 지수함수와 로그함수의 미분
def x_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "lim":
            a, b = nz(-5, 6), R.choice([1, 2, 3, 4])
            k = R.choice(["e1", "e2", "ln", "pow"])
            if k == "e1":
                v = Fr(a, b)
                return N("<b>%s</b>의 값은?" % lim("0", fr("e<sup>%sx</sup> − 1" % ("" if a == 1 else neg(a)), "%sx" % ("" if b == 1 else b)), "x"), v,
                         [a, Fr(b, a), 0, v + 1], "lim (e<sup>t</sup> − 1)/t = 1을 쓰면 %s × 1/%d = <b>%s</b>" % (neg(a), b, neg(v)))
            if k == "ln":
                v = Fr(a, b)
                if a < 0:
                    return None
                return N("<b>%s</b>의 값은?" % lim("0", fr("ln(1 + %sx)" % ("" if a == 1 else a), "%sx" % ("" if b == 1 else b)), "x"), v,
                         [Fr(b, a), a, 1, v + 1], "lim ln(1 + t)/t = 1이므로 %d/%d = <b>%s</b>" % (a, b, neg(v)))
            if k == "pow":
                a = R.choice([1, 2, 3, -1, -2])
                ok = epow(1, a)
                return M("<b>%s</b>의 값은?" % lim("0", "(1 %s %sx)<sup>1/x</sup>" % ("+" if a > 0 else "−", "" if abs(a) == 1 else abs(a)), "x"), ok,
                         [E, epow(1, -a), neg(a) if a != 1 else "1", epow(1, 2 * a), "∞"],
                         "lim (1 + t)<sup>1/t</sup> = e에서 t = %sx로 보면 (1 + t)<sup>1/x</sup> = {(1 + t)<sup>1/t</sup>}<sup>%s</sup> → <b>%s</b>" % (neg(a) if abs(a) != 1 else ("−" if a < 0 else ""), neg(a), ok))
            v = Fr(a, b)
            if b == 0 or a + b == 0:
                return None
            ea, eb = ex(1, a + b), ex(1, b)
            return N("<b>%s</b>의 값은?" % lim("0", fr("%s − %s" % (ea, eb), "x"), "x"), a,
                     [a + b, b, 0, 2 * a + b], "(%s − 1)/x − (%s − 1)/x → %s − %s = <b>%s</b>" % (ea, eb, neg(a + b), "(" + neg(b) + ")" if b < 0 else neg(b), neg(a)))
        if how == "dexp":
            a, b = nz(-4, 5), R.randint(-3, 3)
            k = R.choice(["lin", "prod", "base"])
            if k == "lin":
                ok = "%se<sup>%s</sup>" % ("" if a == 1 else ("−" if a == -1 else neg(a)), px([a, b]))
                return M("함수 f(x) = e<sup>%s</sup>의 도함수는?" % px([a, b]), ok, ["e<sup>%s</sup>" % px([a, b]), "(%s)e<sup>%s</sup>" % (px([a, b]), px([a, b])), "%se<sup>%s</sup>" % (neg(a + 1) if a + 1 not in (0, 1) else "2", px([a, b])), "−" + ok if not ok.startswith("−") else ok[1:]],
                         "(e<sup>ax+b</sup>)′ = ae<sup>ax+b</sup>이에요. <b>f′(x) = %s</b>" % ok)
            if k == "prod":
                c = R.randint(-4, 4)
                v = a * c + 1
                return N("f(x) = (x %s %d)e<sup>%sx</sup>일 때 <b>f′(0)</b>의 값은?" % ("+" if c >= 0 else "−", abs(c), "" if a == 1 else ("−" if a == -1 else neg(a))), v,
                         [a * c, c, 1, v + a], "f′(x) = e<sup>%sx</sup> + %s(x %s %d)e<sup>%sx</sup>. f′(0) = 1 + %s × %s = <b>%d</b>" % (
                             "" if a == 1 else neg(a), neg(a), "+" if c >= 0 else "−", abs(c), "" if a == 1 else neg(a), neg(a), neg(c) if c >= 0 else "(" + neg(c) + ")", v))
            n = R.choice([2, 3, 5, 10])
            ok = "%d<sup>x</sup> ln %d" % (n, n)
            return M("함수 f(x) = %d<sup>x</sup>의 도함수는?" % n, ok, ["%d<sup>x</sup>" % n, "x × %d<sup>x−1</sup>" % n, "%d<sup>x</sup>/ln %d" % (n, n)],
                     "(a<sup>x</sup>)′ = a<sup>x</sup> ln a예요. <b>%s</b>" % ok)
        if how == "dlog":
            a, b = R.choice([1, 2, 3, 4, 5]), R.randint(-3, 5)
            k = R.choice(["ln", "log", "xln", "val"])
            if k == "ln":
                ok = fr(str(a), px([a, b]))
                return M("함수 f(x) = ln(%s)의 도함수는?" % px([a, b]), ok, [fr("1", px([a, b])), fr(px([a, b]), str(a)) if a != 1 else "ln(%s)" % px([a, b]), "%s ln(%s)" % (a, px([a, b])) if a != 1 else fr("1", "x")],
                         "(ln u)′ = u′/u이에요. <b>%s</b>" % ok)
            if k == "log":
                n = R.choice([2, 3, 5, 10])
                ok = "1/(x ln %d)" % n
                return M("함수 f(x) = log<sub>%d</sub> x의 도함수는?" % n, ok, ["1/x", "ln %d/x" % n, "%d/x" % n], "(log<sub>a</sub> x)′ = 1/(x ln a)예요. <b>%s</b>" % ok)
            if k == "xln":
                c = R.choice([1, 2, 3])
                ok = "%sln x + %s" % ("" if c == 1 else "%d" % c, c) if True else ""
                return M("함수 f(x) = %sx ln x의 도함수는?" % ("" if c == 1 else c), ok, ["%s/x" % c if c != 1 else "1/x", "%sln x" % ("" if c == 1 else c), "%s(ln x − 1)" % ("" if c == 1 else c)],
                         "곱의 미분법: (x ln x)′ = ln x + x × 1/x = ln x + 1. <b>%s</b>" % ok)
            x0 = R.randint(0, 4)
            if a * x0 + b <= 0:
                return None
            v = Fr(a, a * x0 + b)
            return N("f(x) = ln(%s)일 때 <b>f′(%d)</b>의 값은?" % (px([a, b]), x0), v, [Fr(1, a * x0 + b), a, Fr(a * x0 + b, a), v + 1],
                     "f′(x) = %d/(%s)이므로 f′(%d) = %d/%d = <b>%s</b>" % (a, px([a, b]), x0, a, a * x0 + b, neg(v)))
        # 그래프와 지수·로그
        a, b = R.choice([2, 3, 4, 5, 6, 7, Fr(1, 2), Fr(1, 3)]), R.choice([1, 2, 3, 4])
        if R.random() < 0.5:
            v = 1 / Fr(a)
            return N("곡선 y = ln %sx 위의 점에서 접선의 기울기가 %s일 때, 접점의 x좌표는?" % ("" if b == 1 else b, neg(a)), v, [a, b, Fr(b) / a if b != 1 else a * a, v + 1],
                     "(ln %sx)′ = 1/x이므로(b는 상관없어요) 1/x = %s, x = <b>%s</b>" % ("" if b == 1 else b, neg(a), neg(v)))
        v = Fr(b) / a
        return N("곡선 y = %sln x 위의 점에서 접선의 기울기가 %s일 때, 접점의 x좌표는?" % ("" if b == 1 else b, neg(a)), v, [Fr(a) / b, a * b, 1 / Fr(a) if b != 1 else 2 * v, v + 1],
                 "(%sln x)′ = %s/x = %s이므로 x = <b>%s</b>" % ("" if b == 1 else b, b, neg(a), neg(v)))
    return mk


# ------------------------------------------------------------------ 삼각함수의 미분
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]


def t_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "sec":
            a, b, c = R.choice(TRI)
            if R.random() < 0.5:
                a, b = b, a
            f = R.choice(["sec", "csc", "cot"])
            v = {"sec": Fr(c, b), "csc": Fr(c, a), "cot": Fr(b, a)}[f]
            if R.random() < 0.5:
                return N("0 &lt; θ &lt; π/2이고 cos θ = %d/%d일 때 <b>%s θ</b>의 값은?" % (b, c, f), v, [Fr(c, a) if f != "csc" else Fr(c, b), Fr(a, c), Fr(a, b), Fr(b, c)],
                         "sin θ = %d/%d, tan θ = %d/%d. sec θ = 1/cos θ, csc θ = 1/sin θ, cot θ = 1/tan θ. <b>%s</b>" % (a, c, a, b, neg(v)))
            return N("0 &lt; θ &lt; π/2이고 sin θ = %d/%d일 때 <b>%s θ</b>의 값은?" % (a, c, f), v, [Fr(c, a) if f != "csc" else Fr(c, b), Fr(b, c), Fr(a, b), Fr(a, c)],
                     "cos θ = %d/%d, tan θ = %d/%d. sec θ = 1/cos θ, csc θ = 1/sin θ, cot θ = 1/tan θ. <b>%s</b>" % (b, c, a, b, neg(v)))
        if how == "add":
            k = R.choice(["tan", "tan", "val"])
            if k == "tan":
                vals = [Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(1, 4), Fr(3, 4), Fr(1, 5), Fr(2, 5), Fr(3, 5), 2, 3, 4, 5]
                p, q = R.sample(vals, 2)
                p, q = Fr(p), Fr(q)
                s = R.choice(["+", "−"])
                if s == "+":
                    if p * q == 1:
                        return None
                    v = (p + q) / (1 - p * q)
                    w = [p + q, (p + q) / (1 + p * q), p * q]
                else:
                    v = (p - q) / (1 + p * q)
                    w = [p - q, (p - q) / (1 - p * q) if p * q != 1 else p + q, (p + q) / (1 - p * q) if p * q != 1 else 2]
                return N("tan α = %s, tan β = %s일 때 <b>tan(α %s β)</b>의 값은?" % (neg(p), neg(q), s), v, w,
                         "tan(α %s β) = (tan α %s tan β) ÷ (1 %s tan α tan β) = <b>%s</b>" % (s, s, "−" if s == "+" else "+", neg(v)))
            rows = [("sin 75°", "(√6 + √2)/4", ["(√6 − √2)/4", "(√3 + 1)/2", "√3/2 + √2/2"]), ("cos 75°", "(√6 − √2)/4", ["(√6 + √2)/4", "(√3 − 1)/2", "√3/2 − √2/2"]),
                    ("sin 15°", "(√6 − √2)/4", ["(√6 + √2)/4", "1/4", "(√3 − 1)/2"]), ("cos 15°", "(√6 + √2)/4", ["(√6 − √2)/4", "√3/4", "(√3 + 1)/2"]),
                    ("tan 75°", "2 + √3", ["2 − √3", "√3 + 1", "1 + √3/3"]), ("tan 15°", "2 − √3", ["2 + √3", "√3 − 1", "1 − √3/3"]),
                    ("sin 105°", "(√6 + √2)/4", ["(√2 − √6)/4", "(√6 − √2)/4", "(√3 + 1)/4"]), ("cos 105°", "(√2 − √6)/4", ["(√6 + √2)/4", "(√6 − √2)/4", "−(√3 + 1)/2"])]
            k_, ok, w = R.choice(rows)
            return M("삼각함수의 덧셈정리를 이용하여 <b>%s</b>의 값을 구하면?" % k_, ok, w, "45°, 60°, 30° 같은 특수각의 합·차로 나누어 덧셈정리를 써요. <b>%s</b>" % ok)
        if how == "lim":
            a, b = R.sample([1, 2, 3, 4, 5, 6], 2)
            k = R.choice(["ss", "ts", "cos"])
            if k == "ss":
                v = Fr(a, b)
                return N("<b>%s</b>의 값은?" % lim("0", fr("sin %sx" % ("" if a == 1 else a), "%sx" % ("" if b == 1 else b)), "x"), v, [Fr(b, a), a, 1, 0],
                         "lim sin t/t = 1을 쓰면 %d/%d = <b>%s</b>" % (a, b, neg(v)))
            if k == "ts":
                v = Fr(a, b)
                return N("<b>%s</b>의 값은?" % lim("0", fr("tan %sx" % ("" if a == 1 else a), "sin %sx" % ("" if b == 1 else b)), "x"), v, [Fr(b, a), a * b, 1, 0],
                         "tan %dx ≈ %dx, sin %dx ≈ %dx로 보고 %d/%d = <b>%s</b>" % (a, a, b, b, a, b, neg(v)))
            v = Fr(a * a, 2)
            return N("<b>%s</b>의 값은?" % lim("0", fr("1 − cos %sx" % ("" if a == 1 else a), "x²"), "x"), v, [a * a, Fr(a, 2), 0, Fr(1, 2)],
                     "1 − cos %dx = (1 − cos² %dx)/(1 + cos %dx) = sin² %dx/(1 + cos %dx) → %d² × 1/2 = <b>%s</b>" % (a, a, a, a, a, a, neg(v)))
        if how == "deriv":
            a = R.choice([2, 3, 4, 5, 6, 7, 8, 9])
            f = R.choice(["sin", "cos"])
            ok = ("%dcos %dx" % (a, a)) if f == "sin" else ("−%dsin %dx" % (a, a))
            w = [("cos %dx" % a) if f == "sin" else ("sin %dx" % a), ("−%dcos %dx" % (a, a)) if f == "sin" else ("%dsin %dx" % (a, a)), ("%dcos x" % a) if f == "sin" else ("−%dsin x" % a)]
            return M("함수 f(x) = %s %dx의 도함수는?" % (f, a), ok, w, "(sin x)′ = cos x, (cos x)′ = −sin x이고 속미분 %d를 곱해요. <b>%s</b>" % (a, ok))
        # 값 구하기
        rows = [("f(x) = sin x + cos x", "π/4", "0", ["√2", "1", "−√2"], "f′(x) = cos x − sin x이므로 f′(π/4) = √2/2 − √2/2"),
                ("f(x) = sin x − cos x", "π/2", "1", ["0", "−1", "2"], "f′(x) = cos x + sin x이므로 f′(π/2) = 0 + 1"),
                ("f(x) = x sin x", "π/2", "1", ["π/2", "0", "−1"], "f′(x) = sin x + x cos x이므로 f′(π/2) = 1 + 0"),
                ("f(x) = x cos x", "π", "−1", ["1", "π", "−π"], "f′(x) = cos x − x sin x이므로 f′(π) = −1 − 0"),
                ("f(x) = sin 2x", "π/6", "1", ["√3", "2", "1/2"], "f′(x) = 2cos 2x이므로 f′(π/6) = 2cos(π/3) = 2 × 1/2"),
                ("f(x) = cos 2x", "π/4", "−2", ["0", "2", "−1"], "f′(x) = −2sin 2x이므로 f′(π/4) = −2 × 1"),
                ("f(x) = sin² x", "π/4", "1", ["1/2", "√2", "2"], "f′(x) = 2sin x cos x = sin 2x이므로 f′(π/4) = sin(π/2)"),
                ("f(x) = 2sin x + 3cos x", "0", "2", ["3", "5", "−3"], "f′(x) = 2cos x − 3sin x이므로 f′(0) = 2 × 1 − 3 × 0"),
                ("f(x) = e<sup>x</sup> sin x", "0", "1", ["0", "e", "2"], "f′(x) = e<sup>x</sup>(sin x + cos x)이므로 f′(0) = 1 × (0 + 1)"),
                ("f(x) = tan x", "π/4", "2", ["1", "√2", "1/2"], "f′(x) = sec² x이므로 f′(π/4) = 1 ÷ (√2/2)² = 2")]
        if R.random() < 0.5:
            a, b = nz(-6, 6), nz(-6, 6)
            x0, v = R.choice([("0", a), ("π/2", -b), ("π", -a), ("3π/2", b)])
            return N("f(x) = %ssin x %s %scos x일 때 <b>f′(%s)</b>의 값은?" % ("" if a == 1 else ("−" if a == -1 else neg(a)), "+" if b > 0 else "−", "" if abs(b) == 1 else abs(b), x0), v,
                     [-v, a + b if a + b != v else a - b, b if v != b else a, v + 1], "f′(x) = %scos x %s %ssin x에 x = %s를 넣어요. <b>%s</b>" % (neg(a), "−" if b > 0 else "+", abs(b), x0, neg(v)))
        f, x0, ok, w, e = R.choice(rows)
        return M("%s일 때 <b>f′(%s)</b>의 값은?" % (f, x0), ok, w, "%s = <b>%s</b>" % (e, ok))
    return mk


# ------------------------------------------------------------------ 여러 가지 미분법
def m_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "quot":
            a, b, c = nz(-3, 4), R.randint(-4, 4), R.choice([1, 2, 3, 4])
            k = R.randint(-2, 3)
            g = k * k + c
            v = Fr(a * g - (a * k + b) * 2 * k, g * g)
            wv = Fr((a * k + b) * 2 * k - a * g, g * g)
            return N("f(x) = (%s)/(x² + %d)일 때 <b>f′(%d)</b>의 값은?" % (px([a, b]), c, k), v, [wv, Fr(a, 2 * k) if k else Fr(a), Fr(a * g, g * g), v + 1],
                     "몫의 미분법: f′(x) = {%d(x² + %d) − (%s) × 2x} ÷ (x² + %d)². x = %d를 넣으면 <b>%s</b>" % (a, c, px([a, b]), c, k, neg(v)))
        if how == "chain":
            n, a, b = R.choice([2, 3, 4]), nz(-3, 3), R.randint(-3, 3)
            k = R.randint(-2, 2)
            u = a * k + b
            v = n * a * u ** (n - 1)
            return N("f(x) = (%s)<sup>%d</sup>일 때 <b>f′(%d)</b>의 값은?" % (px([a, b]), n, k), v, [n * u ** (n - 1), a * u ** (n - 1), v + a, n * a * u ** n],
                     "합성함수의 미분법: f′(x) = %d(%s)<sup>%d</sup> × %s. x = %d이면 %d × %s × %s = <b>%s</b>" % (n, px([a, b]), n - 1, neg(a), k, n, "(" + neg(u ** (n - 1)) + ")" if u ** (n - 1) < 0 else neg(u ** (n - 1)), "(" + neg(a) + ")" if a < 0 else neg(a), neg(v)))
        if how == "param":
            a, b = R.randint(-3, 3), nz(-4, 4)
            t = nz(-3, 3)
            v = Fr(3 * t * t + b, 2 * t)
            return N("매개변수로 나타낸 곡선 x = t² %s %d, y = t³ %s %dt에서 <b>t = %d일 때 dy/dx</b>의 값은?" % ("+" if a >= 0 else "−", abs(a), "+" if b > 0 else "−", abs(b), t), v,
                     [Fr(2 * t, 3 * t * t + b) if 3 * t * t + b else 0, 3 * t * t + b, v + 1, Fr(3 * t * t, 2 * t)],
                     "dy/dx = (dy/dt) ÷ (dx/dt) = (3t² %s %d) ÷ 2t. t = %d: <b>%s</b>" % ("+" if b > 0 else "−", abs(b), t, neg(v)))
        if how == "implicit":
            rows = [(3, 4, 25), (5, 12, 169), (6, 8, 100), (1, 2, 5), (2, 1, 5), (1, 3, 10), (3, 1, 10), (2, 3, 13)]
            p, q, r2 = R.choice(rows)
            p, q = p * R.choice([1, -1]), q * R.choice([1, -1])
            if R.random() < 0.5:
                v = Fr(-p, q)
                return N("원 x² + y² = %d 위의 점 (%d, %d)에서의 접선의 기울기 <b>dy/dx</b>는?" % (r2, p, q), v, [Fr(p, q), Fr(-q, p), Fr(q, p), v + 1],
                         "양변을 x에 대하여 미분하면 2x + 2y(dy/dx) = 0, dy/dx = −x/y = <b>%s</b>" % neg(v))
            a, b = R.choice([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (1, 4)])
            c = a * p * p + b * q * q
            v = Fr(-a * p, b * q)
            return N("곡선 %sx² + %sy² = %d 위의 점 (%d, %d)에서 <b>dy/dx</b>의 값은?" % ("" if a == 1 else a, "" if b == 1 else b, c, p, q), v, [Fr(a * p, b * q), Fr(-p, q), Fr(-b * q, a * p), v + 1],
                     "음함수의 미분법: %dx + %dy(dy/dx) = 0, dy/dx = −%dx/(%dy) = <b>%s</b>" % (2 * a, 2 * b, a, b, neg(v)))
        # 역함수의 미분법
        a, b = R.choice([1, 2, 3, 4]), R.randint(-3, 3)
        t = R.randint(-2, 2)
        y = t ** 3 + a * t + b
        v = Fr(1, 3 * t * t + a)
        return N("f(x) = x³ + %sx %s %d의 역함수를 g(x)라 할 때 <b>g′(%d)</b>의 값은?" % ("" if a == 1 else a, "+" if b >= 0 else "−", abs(b), y), v, [3 * t * t + a, Fr(1, 3 * y * y + a), v + 1, Fr(1, a)],
                 "f(%d) = %d이므로 g(%d) = %d. g′(%d) = 1/f′(%d) = 1/(3 × %d + %d) = <b>%s</b>" % (t, y, y, t, y, t, t * t, a, neg(v)))
    return mk


# ------------------------------------------------------------------ 도함수의 활용
def d_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "tan":
            rows = [("y = e<sup>x</sup>", "x = 0", "y = x + 1", ["y = x", "y = ex", "y = x − 1"]),
                    ("y = e<sup>2x</sup>", "x = 0", "y = 2x + 1", ["y = x + 1", "y = 2x", "y = 2x − 1"]),
                    ("y = e<sup>−x</sup>", "x = 0", "y = −x + 1", ["y = x + 1", "y = −x", "y = −x − 1"]),
                    ("y = ln x", "x = 1", "y = x − 1", ["y = x", "y = x + 1", "y = −x + 1"]),
                    ("y = ln x", "x = e", "y = x/e", ["y = ex", "y = x − e", "y = x/e + 1"]),
                    ("y = 2ln x", "x = 1", "y = 2x − 2", ["y = 2x", "y = x − 1", "y = 2x + 2"]),
                    ("y = e<sup>x</sup>", "x = 1", "y = ex", ["y = ex + 1", "y = x + e", "y = e(x − 1)"]),
                    ("y = sin x", "x = 0", "y = x", ["y = x + 1", "y = −x", "y = 1"]),
                    ("y = cos x", "x = π/2", "y = −x + π/2", ["y = x − π/2", "y = −x", "y = 1"]),
                    ("y = x e<sup>x</sup>", "x = 0", "y = x", ["y = x + 1", "y = 2x", "y = 0"]),
                    ("y = ln(x + 1)", "x = 0", "y = x", ["y = x + 1", "y = −x", "y = 2x"]),
                    ("y = tan x", "x = 0", "y = x", ["y = 2x", "y = x + 1", "y = 0"])]
            if R.random() < 0.5:
                a = R.choice([2, 3, 4, 5, 6, -2, -3])
                k = R.choice(["e", "ln", "aln"])
                if k == "e":
                    rows = [("y = " + ex(1, a), "x = 0", "y = %sx + 1" % neg(a), ["y = %sx" % neg(a), "y = x %s %d" % ("+" if a > 0 else "−", abs(a)), "y = %sx − 1" % neg(a)])]
                elif k == "ln":
                    if a < 0:
                        return None
                    rows = [("y = ln(%dx + 1)" % a, "x = 0", "y = %dx" % a, ["y = %dx + 1" % a, "y = x", "y = %sx" % fr("1", str(a))])]
                else:
                    if a < 0:
                        return None
                    rows = [("y = %dln x" % a, "x = 1", "y = %dx − %d" % (a, a), ["y = %dx" % a, "y = x − 1", "y = %dx + %d" % (a, a)])]
            f, at, ok, w = R.choice(rows)
            return M("곡선 %s 위의 %s인 점에서의 <b>접선의 방정식</b>은?" % (f, at), ok, w, "접점의 좌표와 그 점에서의 미분계수(기울기)로 y − f(a) = f′(a)(x − a)를 써요. <b>%s</b>" % ok)
        if how == "inflect":
            a, b = R.randint(-3, 3), R.randint(-4, 4)
            c = 3 * a
            # f(x) = x³ − 3a x² + b x → f'' = 6x − 6a = 0 at x = a
            y = a ** 3 - c * a * a + b * a
            ok = "(%d, %d)" % (a, y)
            return M("곡선 y = %s의 <b>변곡점</b>의 좌표는?" % px([1, -c, b, 0]), ok, ["(%d, %d)" % (-a, -a ** 3 - c * a * a - b * a), "(%d, 0)" % a if y else "(%d, 1)" % a, "(0, 0)" if (a, y) != (0, 0) else "(1, %d)" % (1 - c + b), "(%d, %d)" % (a + 1, y)],
                     "y″ = 6x %s %d = 0에서 x = %d이고 그 좌우에서 y″의 부호가 바뀌어요. <b>%s</b>" % ("−" if c >= 0 else "+", abs(6 * a), a, ok))
        if how == "ext":
            k = R.randint(-3, 4)
            kind = R.choice(["xe", "lnx", "exa", "xlnx", "xe-"])
            if kind == "xlnx":
                a = R.choice([1, 2, 3, 4, 5, 6])
                ok = ("−1/e" if a == 1 else "−%d/e" % a)
                return M("x &gt; 0에서 함수 f(x) = %sx ln x의 <b>최솟값</b>은?" % ("" if a == 1 else a), ok, ["1/e" if a == 1 else "%d/e" % a, "−%de" % a if a != 1 else "−e", "0"],
                         "f′(x) = %s(ln x + 1) = 0에서 x = 1/e. f(1/e) = %s × (1/e) × (−1) = <b>%s</b>" % ("" if a == 1 else a, a, ok))
            if kind == "xe-":
                a = R.choice([1, 2, 3, 4, 5, 6])
                ok = "1/e" if a == 1 else "1/(%de)" % a
                return M("함수 f(x) = xe<sup>%sx</sup>의 <b>극댓값</b>은?" % ("−" if a == 1 else "−%d" % a), ok, ["e" if a == 1 else "%d/e" % a, "1" if a != 1 else "e<sup>2</sup>", ("1/%d" % a) if a != 1 else "2/e"],
                         "f′(x) = (1 − %sx)e<sup>%sx</sup> = 0에서 x = %s. 증가 → 감소이므로 극댓값 f(%s) = <b>%s</b>" % ("" if a == 1 else a, "−" if a == 1 else "−%d" % a, "1" if a == 1 else "1/%d" % a, "1" if a == 1 else "1/%d" % a, ok))
            if kind == "xe":
                # f(x) = (x − k)e^x → min at x = k − 1, value −e^(k−1)
                ok = epow(-1, k - 1)
                fx = "x" if k == 0 else "(x %s %d)" % ("−" if k > 0 else "+", abs(k))
                return M("함수 f(x) = %se<sup>x</sup>의 <b>극솟값</b>은?" % fx, ok, [epow(1, k - 1), neg(k - 1), epow(-1, k), "0"],
                         "f′(x) = (x %s %d)e<sup>x</sup> = 0에서 x = %s이고, 이 점에서 감소 → 증가해요. f(%s) = −(%s). <b>%s</b>" % (
                             "−" if k - 1 >= 0 else "+", abs(k - 1), neg(k - 1), neg(k - 1), epow(1, k - 1), ok))
            if kind == "lnx":
                a = R.choice([1, 2, 3, 4, 5, 6, 7])
                ok = "%d − %d ln %d" % (a, a, a) if a != 1 else "1"
                return M("x &gt; 0에서 함수 f(x) = x − %sln x의 <b>최솟값</b>은?" % ("" if a == 1 else a), ok, ["%d" % a if a != 1 else "0", "%d ln %d" % (a, a) if a != 1 else "e", "%d + %d ln %d" % (a, a, a) if a != 1 else "2"],
                         "f′(x) = 1 − %d/x = 0에서 x = %d. f(%d) = <b>%s</b>" % (a, a, a, ok))
            a = R.choice([2, 3, 4, 5, 6, 7, 8])
            ok = "%d − %d ln %d" % (a, a, a)
            return M("함수 f(x) = e<sup>x</sup> − %dx의 <b>최솟값</b>은?" % a, ok, ["%d ln %d" % (a, a), "1", "%d + %d ln %d" % (a, a, a)],
                     "f′(x) = e<sup>x</sup> − %d = 0에서 x = ln %d. f(ln %d) = %d − %d ln %d = <b>%s</b>" % (a, a, a, a, a, a, ok))
        if how == "concave":
            a, b = R.randint(-3, 3), R.randint(-5, 5)
            ok = "x &gt; %d" % a
            return M("곡선 y = %s가 <b>아래로 볼록</b>한 x의 값의 범위는?" % px([1, -3 * a, b, 0]), ok, ["x &lt; %d" % a, "x &gt; %d" % (-a) if a else "x &gt; 1", "x &gt; %d" % (3 * a) if a else "x &lt; 1"],
                     "y″ = 6x %s %d &gt; 0인 범위가 아래로 볼록이에요. <b>%s</b>" % ("−" if a >= 0 else "+", abs(6 * a), ok))
        # 평면 위의 운동
        p, q, r = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (4, 3, 5), (12, 5, 13), (9, 12, 15), (12, 9, 15), (8, 15, 17), (15, 8, 17), (7, 24, 25), (24, 7, 25)])
        t = R.choice([1, 2, 3])
        a = p
        b = Fr(q, 2 * t)
        return N("좌표평면 위를 움직이는 점 P의 시각 t에서의 위치가 x = %dt, y = %st²일 때, <b>t = %d에서 점 P의 속력</b>은?" % (a, neg(b) if b.denominator == 1 else "(%s)" % neg(b), t), r,
                 [p + q, abs(p - q) or 1, r * r, q], "속도 (dx/dt, dy/dt) = (%d, %st) → t = %d에서 (%d, %d). 속력 = √(%d² + %d²) = <b>%d</b>" % (a, neg(2 * b), t, p, q, p, q, r))
    return mk


# ------------------------------------------------------------------ 여러 가지 적분법
def i_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "basic":
            a = R.choice([2, 3, 4, 5, 6, 7])
            rows = [("e<sup>%dx</sup>" % a, "(1/%d)e<sup>%dx</sup> + C" % (a, a), ["%de<sup>%dx</sup> + C" % (a, a), "e<sup>%dx</sup> + C" % a, "e<sup>%dx+1</sup>/(%dx + 1) + C" % (a, a)]),
                    ("1/(%dx + 1)" % a, "(1/%d)ln|%dx + 1| + C" % (a, a), ["ln|%dx + 1| + C" % a, "%dln|%dx + 1| + C" % (a, a), "−1/(%dx + 1)² + C" % a]),
                    ("sin %dx" % a, "−(1/%d)cos %dx + C" % (a, a), ["(1/%d)cos %dx + C" % (a, a), "−%dcos %dx + C" % (a, a), "cos %dx + C" % a]),
                    ("cos %dx" % a, "(1/%d)sin %dx + C" % (a, a), ["−(1/%d)sin %dx + C" % (a, a), "%dsin %dx + C" % (a, a), "sin %dx + C" % a]),
                    ("sec² %dx" % a, "(1/%d)tan %dx + C" % (a, a), ["tan %dx + C" % a, "%dtan %dx + C" % (a, a), "(1/%d)sec %dx + C" % (a, a)]),
                    ("%d<sup>x</sup>" % a, "%d<sup>x</sup>/ln %d + C" % (a, a), ["%d<sup>x</sup> ln %d + C" % (a, a), "%d<sup>x+1</sup>/(x + 1) + C" % a, "%d<sup>x</sup> + C" % a])]
            f, ok, w = R.choice(rows)
            return M("<b>∫%s dx</b>는? (C는 적분상수)" % f, ok, w, "미분해서 %s가 되는지 확인해요. 속미분 %d로 나누는 것을 잊지 말아요. <b>%s</b>" % (f, a, ok))
        if how == "def":
            k = R.choice([1, 2, 3, 4, 5, 6, 7])
            rows = [("∫<sub>0</sub><sup>1</sup> %se<sup>x</sup> dx" % ("" if k == 1 else k), ("%s(e − 1)" % k) if k != 1 else "e − 1", ["%se" % ("" if k == 1 else k), "e" if k == 1 else "%d(e + 1)" % k, "1"]),
                    ("∫<sub>1</sub><sup>e<sup>%d</sup></sup> 1/x dx" % (k + 1), str(k + 1), ["e<sup>%d</sup>" % (k + 1), "e<sup>%d</sup> − 1" % (k + 1), str(k)]),
                    ("∫<sub>0</sub><sup>π</sup> %ssin x dx" % ("" if k == 1 else k), str(2 * k), ["0", str(k), str(4 * k)]),
                    ("∫<sub>0</sub><sup>π/2</sup> %scos x dx" % ("" if k == 1 else k), str(k), ["0", str(2 * k), "−%d" % k]),
                    ("∫<sub>0</sub><sup>ln %d</sup> e<sup>x</sup> dx" % (k + 1), str(k), [str(k + 1), "ln %d" % (k + 1), str(k + 2)])]
            f, ok, w = R.choice(rows)
            return M("<b>%s</b>의 값은?" % f, ok, w, "부정적분 F를 구해 F(위끝) − F(아래끝)을 계산해요. <b>%s</b>" % ok)
        if how == "subst":
            n, c = R.choice([1, 2, 3, 4]), R.choice([1, 2, 3, 4, 5])
            top = (1 + c) ** (n + 1) - c ** (n + 1)
            v = Fr(top, n + 1)
            pw = R.choice([2, 3])
            g = "2x" if pw == 2 else "3x²"
            return N("<b>∫<sub>0</sub><sup>1</sup> %s(x%s + %d)<sup>%d</sup> dx</b>의 값은?" % (g, "²" if pw == 2 else "³", c, n), v, [Fr((1 + c) ** (n + 1), n + 1), Fr(top, n), v * 2, Fr(top, n + 2)],
                     "x%s + %d = t로 치환하면 %s dx = dt, t는 %d에서 %d까지: ∫t<sup>%d</sup> dt = [t<sup>%d</sup>/%d] = (%d − %d)/%d = <b>%s</b>" % ("²" if pw == 2 else "³", c, g, c, c + 1, n, n + 1, n + 1, (1 + c) ** (n + 1), c ** (n + 1), n + 1, neg(v)))
        if how == "parts":
            rows = [("∫<sub>0</sub><sup>1</sup> xe<sup>x</sup> dx", "1", ["e", "e − 1", "0"], "[xe<sup>x</sup> − e<sup>x</sup>]<sub>0</sub><sup>1</sup> = 0 − (−1)"),
                    ("∫<sub>1</sub><sup>e</sup> ln x dx", "1", ["e", "e − 1", "0"], "[x ln x − x]<sub>1</sub><sup>e</sup> = 0 − (−1)"),
                    ("∫<sub>0</sub><sup>π</sup> x sin x dx", "π", ["0", "2", "2π"], "[−x cos x + sin x]<sub>0</sub><sup>π</sup> = π"),
                    ("∫<sub>0</sub><sup>π/2</sup> x cos x dx", "π/2 − 1", ["π/2", "1", "π/2 + 1"], "[x sin x + cos x]<sub>0</sub><sup>π/2</sup> = π/2 − 1"),
                    ("∫<sub>1</sub><sup>e</sup> x ln x dx", "(e² + 1)/4", ["e²/2", "(e² − 1)/4", "e²/4"], "[x²ln x/2 − x²/4]<sub>1</sub><sup>e</sup> = e²/2 − e²/4 + 1/4"),
                    ("∫<sub>0</sub><sup>1</sup> 2xe<sup>x</sup> dx", "2", ["2e", "2e − 2", "1"], "2[xe<sup>x</sup> − e<sup>x</sup>]<sub>0</sub><sup>1</sup> = 2 × 1")]
            if R.random() < 0.5:
                a = R.choice([2, 3, 4, 5, 6])
                A = "" if a == 1 else str(a)
                rows = [("∫<sub>0</sub><sup>π</sup> %sx sin x dx" % A, "%sπ" % A, ["0", str(2 * a), "%sπ" % (2 * a)], "%s[−x cos x + sin x]<sub>0</sub><sup>π</sup> = %sπ" % (A, A)),
                        ("∫<sub>0</sub><sup>1</sup> %sxe<sup>x</sup> dx" % A, str(a), ["%se" % A, "%s(e − 1)" % A, "1"], "%s[xe<sup>x</sup> − e<sup>x</sup>]<sub>0</sub><sup>1</sup> = %s × 1" % (A, A)),
                        ("∫<sub>1</sub><sup>e</sup> %sln x dx" % A, str(a), ["%se" % A, "%s(e − 1)" % A, "1"], "%s[x ln x − x]<sub>1</sub><sup>e</sup> = %s × 1" % (A, A)),
                        ("∫<sub>0</sub><sup>%d</sup> xe<sup>x</sup> dx" % a, "%se<sup>%d</sup> + 1" % ("" if a == 2 else a - 1, a), ["%se<sup>%d</sup>" % (a, a), "%se<sup>%d</sup> − 1" % ("" if a == 2 else a - 1, a), "e<sup>%d</sup> − 1" % a],
                         "[xe<sup>x</sup> − e<sup>x</sup>]<sub>0</sub><sup>%d</sup> = (%d − 1)e<sup>%d</sup> − (−1)" % (a, a, a))]
            f, ok, w, e = R.choice(rows)
            if R.random() < 0.3:
                ind = [("∫xe<sup>x</sup> dx", "(x − 1)e<sup>x</sup> + C", ["xe<sup>x</sup> + C", "(x + 1)e<sup>x</sup> + C", "x²e<sup>x</sup>/2 + C"]),
                       ("∫ln x dx", "x ln x − x + C", ["1/x + C", "x ln x + C", "x ln x + x + C"]),
                       ("∫x cos x dx", "x sin x + cos x + C", ["x sin x − cos x + C", "−x sin x + cos x + C", "x²sin x/2 + C"]),
                       ("∫x sin x dx", "−x cos x + sin x + C", ["x cos x + sin x + C", "−x cos x − sin x + C", "x²cos x/2 + C"])]
                f, ok, w = R.choice(ind)
                return M("부분적분법으로 <b>%s</b>를 구하면? (C는 적분상수)" % f, ok, w, "∫f g′ dx = fg − ∫f′g dx를 써요. 미분해서 확인하면 <b>%s</b>" % ok)
            return M("<b>%s</b>의 값은?" % f, ok, w, "부분적분법: %s. <b>%s</b>" % (e, ok))
        # 정적분과 급수의 합
        a, p, b = R.choice([1, 2, 3, 4, 6]), R.choice([1, 2, 3]), R.randint(0, 3)
        v = Fr(a, p + 1) + b
        body = "%s(k/n)%s%s" % ("" if a == 1 else a, "<sup>%d</sup>" % p if p > 1 else "", (" + %d" % b) if b else "")
        return N("<b>lim<sub>n→∞</sub> (1/n) Σ<sub>k=1</sub><sup>n</sup> {%s}</b>의 값은?" % body, v, [a + b, Fr(a, p) + b, v + 1, Fr(a, p + 2) + b],
                 "정적분과 급수의 합: ∫<sub>0</sub><sup>1</sup> (%sx%s%s) dx = %s + %s = <b>%s</b>" % ("" if a == 1 else a, "<sup>%d</sup>" % p if p > 1 else "", (" + %d" % b) if b else "", neg(Fr(a, p + 1)), b, neg(v)))
    return mk


# ------------------------------------------------------------------ 정적분의 활용
def a_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "area":
            k = R.choice([1, 2, 3, 4, 5, 6, 7])
            rows = [("곡선 y = e<sup>x</sup>와 x축, y축 및 직선 x = ln %d" % (k + 1), str(k), [str(k + 1), "ln %d" % (k + 1), "e<sup>%d</sup>" % (k + 1)], "∫<sub>0</sub><sup>ln %d</sup> e<sup>x</sup> dx = %d − 1" % (k + 1, k + 1)),
                    ("곡선 y = 1/x와 x축 및 두 직선 x = 1, x = e<sup>%d</sup>" % k, str(k), ["e<sup>%d</sup>" % k, "e<sup>%d</sup> − 1" % k, str(k + 1)], "∫<sub>1</sub><sup>e<sup>%d</sup></sup> 1/x dx = %d" % (k, k)),
                    ("곡선 y = %ssin x (0 ≤ x ≤ π)와 x축" % ("" if k == 1 else k), str(2 * k), [str(k), "0", str(4 * k)], "∫<sub>0</sub><sup>π</sup> %ssin x dx = %d" % ("" if k == 1 else k, 2 * k)),
                    ("곡선 y = %scos x (0 ≤ x ≤ π)와 x축" % ("" if k == 1 else k), str(2 * k), ["0", str(k), str(4 * k)], "x = π/2에서 나누어 위·아래를 더하면 %d + %d" % (k, k)),
                    ("곡선 y = ln x와 x축 및 직선 x = e", "1", ["e", "e − 1", "1/e"], "∫<sub>1</sub><sup>e</sup> ln x dx = [x ln x − x] = 1")]
            f, ok, w, e = R.choice(rows)
            return M("%s로 둘러싸인 부분의 <b>넓이</b>는?" % f, ok, w, "%s. <b>%s</b>" % (e, ok))
        if how == "vol":
            k, h = R.choice([1, 2, 3, 4, 5, 6]), R.choice([1, 2, 3, 4])
            kind = R.choice(["sq", "lin"])
            if kind == "sq":
                v = Fr(k * h ** 3, 3)
                return N("x축 위의 점 x (0 ≤ x ≤ %d)를 지나고 x축에 수직인 평면으로 자른 단면의 넓이가 %sx²인 입체도형의 <b>부피</b>는?" % (h, "" if k == 1 else k), v, [k * h ** 2, Fr(k * h ** 2, 2), k * h ** 3, v + 1],
                         "V = ∫<sub>0</sub><sup>%d</sup> %sx² dx = %d × %d³/3 = <b>%s</b>" % (h, "" if k == 1 else k, k, h, neg(v)))
            v = Fr(k * h * h, 2)
            return N("x축 위의 점 x (0 ≤ x ≤ %d)를 지나고 x축에 수직인 평면으로 자른 단면이 한 변의 길이가 √(%sx)인 정사각형일 때, 입체도형의 <b>부피</b>는?" % (h, "" if k == 1 else k), v, [k * h, k * h * h, Fr(k * h ** 3, 3), v + 1],
                     "단면의 넓이는 (√(%sx))² = %sx. V = ∫<sub>0</sub><sup>%d</sup> %sx dx = <b>%s</b>" % ("" if k == 1 else k, "" if k == 1 else k, h, "" if k == 1 else k, neg(v)))
        if how == "len":
            a2 = R.choice([3, 8, 15, 24])
            s = {3: 8, 8: 27, 15: 64, 24: 125}[a2]
            if R.random() < 0.3:
                v = 4 * (s - 1)
                return N("좌표평면 위를 움직이는 점의 위치가 x = 6t², y = 4t³일 때, t = 0에서 t = √%d까지 <b>점이 움직인 거리</b>는?" % a2, v, [4 * s, 2 * (s - 1), 6 * a2, v + 4],
                         "속력 = √((12t)² + (12t²)²) = 12t√(1 + t²). ∫<sub>0</sub><sup>√%d</sup> 12t√(1 + t²) dt = [4(1 + t²)<sup>3/2</sup>] = 4(%d − 1) = <b>%d</b>" % (a2, s, v))
            if R.random() < 0.5:
                v = Fr(2 * (s - 1), 3)
                return N("곡선 y = (2/3)x<sup>3/2</sup> (0 ≤ x ≤ %d)의 <b>길이</b>는?" % a2, v, [Fr(2 * s, 3), s - 1, Fr(a2 * 2, 3), v + 1],
                         "y′ = √x이므로 L = ∫<sub>0</sub><sup>%d</sup> √(1 + x) dx = (2/3){(%d)<sup>3/2</sup> − 1} = (2/3)(%d − 1) = <b>%s</b>" % (a2, a2 + 1, s, neg(v)))
            v = 2 * (s - 1)
            return N("좌표평면 위를 움직이는 점의 위치가 x = 3t², y = 2t³일 때, t = 0에서 t = √%d까지 <b>점이 움직인 거리</b>는?" % a2, v, [2 * s, s - 1, 3 * a2, v + 2],
                     "속력 = √((6t)² + (6t²)²) = 6t√(1 + t²). ∫<sub>0</sub><sup>√%d</sup> 6t√(1 + t²) dt = [2(1 + t²)<sup>3/2</sup>] = 2(%d − 1) = <b>%d</b>" % (a2, s, v))
        # 두 곡선 사이
        k = R.choice([2, 3, 4, 5, 6])
        a = R.choice([3, 4, 5, 6, 7])
        rows2 = [("두 곡선 y = e<sup>x</sup>, y = e<sup>−x</sup>와 직선 x = %d" % k, "e<sup>%d</sup> + 1/e<sup>%d</sup> − 2" % (k, k), ["e<sup>%d</sup> − 1/e<sup>%d</sup>" % (k, k), "e<sup>%d</sup> + 1/e<sup>%d</sup>" % (k, k), str(2 * k)], "∫<sub>0</sub><sup>%d</sup> (e<sup>x</sup> − e<sup>−x</sup>) dx" % k),
                 ("곡선 y = e<sup>x</sup>와 직선 y = e<sup>%d</sup> 및 y축" % k, "%se<sup>%d</sup> + 1" % ("" if k == 2 else k - 1, k), ["e<sup>%d</sup> − 1" % k, "%se<sup>%d</sup>" % (k, k), "%se<sup>%d</sup> − 1" % ("" if k == 2 else k - 1, k)], "∫<sub>0</sub><sup>%d</sup> (e<sup>%d</sup> − e<sup>x</sup>) dx" % (k, k)),
                 ("곡선 y = ln x와 x축, y축 및 직선 y = %d" % k, "e<sup>%d</sup> − 1" % k, [str(k), "e<sup>%d</sup>" % k, "%se<sup>%d</sup> + 1" % ("" if k == 2 else k - 1, k)], "y에 대하여 적분: ∫<sub>0</sub><sup>%d</sup> e<sup>y</sup> dy" % k),
                 ("곡선 y = %dsin x (0 ≤ x ≤ 2π)와 x축" % a, str(4 * a), [str(2 * a), "0", str(a)], "위쪽 %d와 아래쪽 %d를 더해요" % (2 * a, 2 * a)),
                 ("두 곡선 y = %dsin x, y = %dcos x (0 ≤ x ≤ π/4)와 y축" % (a, a), "%d(√2 − 1)" % a, ["%d√2" % a, str(a), "%d(2 − √2)" % a], "%d∫<sub>0</sub><sup>π/4</sup> (cos x − sin x) dx" % a)]
        if R.random() < 0.6:
            f, ok, w, e = R.choice(rows2)
            return M("%s로 둘러싸인 부분의 <b>넓이</b>는?" % f, ok, w, "%s. <b>%s</b>" % (e, ok))
        rows = [("두 곡선 y = e<sup>x</sup>, y = e<sup>−x</sup>와 직선 x = 1", "e + 1/e − 2", ["e − 1/e", "e + 1/e", "2"], "∫<sub>0</sub><sup>1</sup> (e<sup>x</sup> − e<sup>−x</sup>) dx = e + 1/e − 2"),
                ("두 곡선 y = sin x, y = cos x (0 ≤ x ≤ π/4)와 y축", "√2 − 1", ["√2", "1", "2 − √2"], "∫<sub>0</sub><sup>π/4</sup> (cos x − sin x) dx = √2 − 1"),
                ("곡선 y = e<sup>x</sup>와 직선 y = e 및 y축", "1", ["e − 1", "e", "e + 1"], "∫<sub>0</sub><sup>1</sup> (e − e<sup>x</sup>) dx = e − (e − 1) = 1"),
                ("곡선 y = ln x와 x축, y축 및 직선 y = 1", "e − 1", ["1", "e", "e + 1"], "y에 대하여 적분: ∫<sub>0</sub><sup>1</sup> e<sup>y</sup> dy = e − 1"),
                ("곡선 y = 2sin x (0 ≤ x ≤ 2π)와 x축", "8", ["4", "0", "2"], "위쪽 4와 아래쪽 4를 더해요")]
        f, ok, w, e = R.choice(rows)
        return M("%s로 둘러싸인 부분의 <b>넓이</b>는?" % f, ok, w, "%s. <b>%s</b>" % (e, ok))
    return mk


import re as _re


def _fix(mk):
    def g():
        it = mk()
        if not it:
            return it
        f = lambda t: _re.sub(r"\+ −(?=[\de(])", "− ", _re.sub(r"(?<![\w])-(?=\d)", "−", t)).replace("− −", "+ ")
        g = lambda t: _re.sub(r"(?<![\d.,/])1(?=[xtn](?![a-z])|y(?![a-z])|e<sup>)", "", f(t)).replace("<sup>1</sup>", "").replace("= 1(", "= (")
        it["q"], it["e"] = g(it["q"]), g(it["e"])
        it["c"] = [g(c) for c in it["c"]]
        return it
    return g


def build(which):
    U = {}
    U["seq"] = ("limits-of-sequences", 1, "[12미적Ⅱ-01-01] [12미적Ⅱ-01-02]", "수열의 수렴, 발산의 뜻을 알고, 이를 판별할 수 있다. 수열의 극한에 대한 기본 성질을 이해하고, 이를 이용하여 극한값을 구할 수 있다. 등비수열의 수렴, 발산을 판별할 수 있다.",
                "수열의 극한", "수열의 극한",
                "고등학교 미적분Ⅱ 수열의 극한 문제: ∞/∞ 꼴의 극한, 지수가 있는 수열의 극한, √가 있는 수열의 극한, 등비수열의 수렴 조건, 수렴하는 수열의 성질까지 100문제와 정답·해설.",
                "{rⁿ}은 −1 ＜ r ≤ 1일 때 수렴", "∞/∞ 꼴은 분모의 최고차항으로 분모·분자를 나누어요.",
                ["수열 {a<sub>n</sub>}에서 n이 한없이 커질 때 a<sub>n</sub>이 일정한 값 α에 가까워지면 수렴한다고 하고 lim a<sub>n</sub> = α로 써요.",
                 "∞/∞ 꼴은 분모의 최고차항으로 나누어요. 지수가 있으면 밑이 가장 큰 것으로 나누어요.",
                 "등비수열 {r<sup>n</sup>}은 −1 &lt; r &lt; 1이면 0으로, r = 1이면 1로 수렴하고, 나머지는 발산해요."],
                [("lim (2n² + 3)/(n² − 1)", ["최고차항 계수의 비 2 ÷ 1"], "2"), ("lim (√(n² + 4n) − n)", ["유리화: 4n ÷ (√(n² + 4n) + n)"], "2")],
                [("∞/∞에서 상수항의 비를 쓴다", "최고차항 계수의 비예요."), ("r = −1일 때 수렴한다고 한다", "−1, 1, −1, …로 진동해 발산해요."), ("∞ − ∞를 0이라고 한다", "유리화하거나 최고차항으로 묶어요.")],
                [("발산에는 어떤 경우가 있나요?", "양의 무한대로 발산, 음의 무한대로 발산, 진동하는 경우가 있어요."), ("lim a<sub>n</sub> = α이면 lim a<sub>n+1</sub>은?", "같은 α예요.")],
                [("∞/∞ 꼴", [(s_main(("rat",)), 20)]), ("지수가 있는 극한", [(s_main(("exp",)), 20)]), ("등비수열의 수렴", [(s_main(("geo", "cond")), 20)]),
                 ("√가 있는 극한", [(s_main(("sqrt",)), 8), (s_main(("rat",)), 12)]), ("수렴하는 수열의 성질", [(s_main(("prop",)), 14), (s_main(("exp", "geo")), 6)])], 83601)
    U["series"] = ("series", 2, "[12미적Ⅱ-01-03] [12미적Ⅱ-01-04]", "급수의 수렴, 발산의 뜻을 알고, 이를 판별할 수 있다. 등비급수의 뜻을 알고, 그 합을 구할 수 있다. 등비급수를 활용하여 여러 가지 문제를 해결할 수 있다.",
                   "급수와 등비급수", "급수",
                   "고등학교 미적분Ⅱ 급수 문제: 등비급수의 합, Σ로 나타낸 등비급수, 부분분수로 나누는 급수, 순환소수와 등비급수, 등비급수의 수렴 조건, 급수와 수열의 극한의 관계까지 100문제와 정답·해설.",
                   "등비급수의 합 = a ÷ (1 − r)", "공비가 −1 ＜ r ＜ 1일 때만 수렴해요.",
                   ["수열의 합 a<sub>1</sub> + a<sub>2</sub> + ⋯을 급수라 하고, 부분합 S<sub>n</sub>이 수렴하면 급수가 수렴한다고 해요.",
                    "첫째항 a, 공비 r인 등비급수는 |r| &lt; 1일 때 수렴하고 합은 a ÷ (1 − r)이에요.",
                    "급수 Σa<sub>n</sub>이 수렴하면 lim a<sub>n</sub> = 0이에요. 1/(n(n + k))처럼 부분분수로 나누면 앞뒤가 지워져요."],
                   [("4 + 2 + 1 + ⋯", ["a = 4, r = 1/2", "4 ÷ (1/2)"], "8"), ("Σ 1/(n(n + 1))", ["1/n − 1/(n + 1)", "부분합 1 − 1/(n + 1)"], "1")],
                   [("첫째항을 r로 쓴다", "첫째항은 n = 1일 때의 항이에요."), ("r = 1일 때 수렴한다고 한다", "등비급수는 r = 1이면 발산해요."), ("lim a<sub>n</sub> = 0이면 급수가 수렴한다고 한다", "역은 성립하지 않아요(Σ1/n은 발산).")],
                   [("Σ1/n은 수렴하나요?", "아니요. 조화급수는 발산해요."), ("순환소수를 왜 등비급수로 보나요?", "0.333⋯ = 0.3 + 0.03 + ⋯처럼 공비 1/10인 등비급수이기 때문이에요.")],
                   [("등비급수의 합", [(g_main(("geo",)), 20)]), ("Σ로 나타낸 등비급수", [(g_main(("sigma",)), 20)]), ("부분분수와 순환소수", [(g_main(("tele",)), 9), (g_main(("dec",)), 11)]),
                    ("수렴 조건", [(g_main(("cond",)), 20)]), ("급수와 수열의 극한", [(g_main(("lim",)), 12), (g_main(("geo", "sigma")), 8)])], 83602)
    U["explog"] = ("derivatives-of-exponential-and-logarithmic-functions", 3, "[12미적Ⅱ-02-01] [12미적Ⅱ-02-02]", "지수함수와 로그함수의 극한을 구할 수 있다. 지수함수와 로그함수를 미분할 수 있다.",
                   "지수함수와 로그함수의 미분", "지수·로그함수의 미분",
                   "고등학교 미적분Ⅱ 지수함수와 로그함수의 미분 문제: e의 정의와 극한, lim (eˣ − 1)/x, lim ln(1 + x)/x, (eˣ)′, (aˣ)′, (ln x)′, (logₐ x)′, 곱의 미분과 미분계수까지 100문제와 정답·해설.",
                   "(eˣ)′ = eˣ, (ln x)′ = 1/x", "(aˣ)′ = aˣ ln a, (logₐ x)′ = 1/(x ln a)",
                   ["e = lim<sub>t→0</sub> (1 + t)<sup>1/t</sup> ≈ 2.718이에요. lim (e<sup>t</sup> − 1)/t = 1, lim ln(1 + t)/t = 1을 이용해요.",
                    "(e<sup>x</sup>)′ = e<sup>x</sup>, (a<sup>x</sup>)′ = a<sup>x</sup> ln a, (ln x)′ = 1/x, (log<sub>a</sub> x)′ = 1/(x ln a)예요.",
                    "e<sup>ax+b</sup>, ln(ax + b)는 속미분 a를 곱해요: (e<sup>ax+b</sup>)′ = ae<sup>ax+b</sup>, {ln(ax + b)}′ = a/(ax + b)."],
                   [("lim (e<sup>3x</sup> − 1)/x", ["3 × lim (e<sup>3x</sup> − 1)/(3x)"], "3"), ("(x ln x)′", ["ln x + x × 1/x"], "ln x + 1")],
                   [("(e<sup>2x</sup>)′ = e<sup>2x</sup>", "속미분 2를 곱해 2e<sup>2x</sup>예요."), ("(log<sub>2</sub> x)′ = 1/x", "1/(x ln 2)예요."), ("(2<sup>x</sup>)′ = x × 2<sup>x−1</sup>", "지수함수는 2<sup>x</sup> ln 2예요.")],
                   [("ln x는 무엇인가요?", "밑이 e인 로그 log<sub>e</sub> x(자연로그)예요."), ("왜 e를 쓰나요?", "(e<sup>x</sup>)′ = e<sup>x</sup>처럼 미분이 가장 간단해지기 때문이에요.")],
                   [("지수·로그함수의 극한", [(x_main(("lim",)), 20)]), ("지수함수의 미분", [(x_main(("dexp",)), 20)]), ("로그함수의 미분", [(x_main(("dlog",)), 20)]),
                    ("미분계수 구하기", [(x_main(("dlog", "dexp")), 14), (x_main(("slope",)), 6)]), ("섞어서 연습", [(x_main(("lim", "dexp", "dlog")), 20)])], 83603)
    U["trig"] = ("derivatives-of-trigonometric-functions", 4, "[12미적Ⅱ-02-03] [12미적Ⅱ-02-04] [12미적Ⅱ-02-05]", "삼각함수의 덧셈정리를 이해한다. 삼각함수의 극한을 구할 수 있다. 사인함수와 코사인함수를 미분할 수 있다.",
                 "삼각함수의 덧셈정리와 미분", "삼각함수의 미분",
                 "고등학교 미적분Ⅱ 삼각함수의 미분 문제: sec·csc·cot, 삼각함수의 덧셈정리, tan(α ± β), lim sin x/x, lim (1 − cos x)/x², (sin x)′와 (cos x)′, 미분계수의 값까지 100문제와 정답·해설.",
                 "lim sin x/x = 1", "(sin x)′ = cos x, (cos x)′ = −sin x",
                 ["sec θ = 1/cos θ, csc θ = 1/sin θ, cot θ = 1/tan θ예요.",
                  "덧셈정리: sin(α ± β) = sin α cos β ± cos α sin β, cos(α ± β) = cos α cos β ∓ sin α sin β, tan(α ± β) = (tan α ± tan β) ÷ (1 ∓ tan α tan β)",
                  "x를 라디안으로 잴 때 lim<sub>x→0</sub> sin x/x = 1이고, 이것으로 (sin x)′ = cos x, (cos x)′ = −sin x가 나와요."],
                 [("sin 75°", ["sin(45° + 30°)", "√2/2 × √3/2 + √2/2 × 1/2"], "(√6 + √2)/4"), ("lim sin 3x/(2x)", ["3/2 × lim sin 3x/(3x)"], "3/2")],
                 [("(cos x)′ = sin x", "부호가 바뀌어 −sin x예요."), ("sin(α + β) = sin α + sin β", "덧셈정리를 써야 해요."), ("lim sin 3x/x = 1", "3이에요.")],
                 [("왜 라디안을 쓰나요?", "도로 재면 lim sin x/x가 1이 되지 않아 미분 공식이 복잡해져요."), ("(tan x)′는?", "sec² x예요(몫의 미분법으로 확인).")],
                 [("sec, csc, cot", [(t_main(("sec",)), 20)]), ("삼각함수의 덧셈정리", [(t_main(("add",)), 20)]), ("삼각함수의 극한", [(t_main(("lim",)), 20)]),
                  ("사인·코사인의 미분", [(t_main(("deriv",)), 8), (t_main(("val",)), 12)]), ("섞어서 연습", [(t_main(("lim", "add", "val")), 20)])], 83604)
    U["tech"] = ("differentiation-techniques", 5, "[12미적Ⅱ-02-06] [12미적Ⅱ-02-07] [12미적Ⅱ-02-08] [12미적Ⅱ-02-09]", "함수의 몫을 미분할 수 있다. 합성함수를 미분할 수 있다. 매개변수로 나타낸 함수를 미분할 수 있다. 음함수와 역함수를 미분할 수 있다.",
                 "여러 가지 미분법", "여러 가지 미분법",
                 "고등학교 미적분Ⅱ 여러 가지 미분법 문제: 몫의 미분법, 합성함수의 미분법, 매개변수로 나타낸 함수의 미분, 음함수의 미분법, 역함수의 미분법까지 100문제와 정답·해설.",
                 "{f(g(x))}′ = f′(g(x))g′(x)", "몫: (f/g)′ = (f′g − fg′) ÷ g²",
                 ["몫의 미분법: {f(x)/g(x)}′ = {f′(x)g(x) − f(x)g′(x)} ÷ {g(x)}²",
                  "합성함수의 미분법: y = f(u), u = g(x)이면 dy/dx = (dy/du)(du/dx)예요.",
                  "매개변수 x = f(t), y = g(t)이면 dy/dx = (dy/dt) ÷ (dx/dt)예요.",
                  "음함수는 양변을 x에 대하여 미분해요(y는 x의 함수로 보고 y′를 곱해요). 역함수는 g′(b) = 1/f′(a) (b = f(a))예요."],
                 [("y = (2x + 1)³의 도함수", ["3(2x + 1)² × 2"], "6(2x + 1)²"), ("x² + y² = 25, (3, 4)", ["2x + 2yy′ = 0", "y′ = −3/4"], "−3/4")],
                 [("몫의 미분에서 분자를 fg′ − f′g로 쓴다", "f′g − fg′예요."), ("속미분을 빠뜨린다", "(2x + 1)³의 도함수에는 ×2가 붙어요."), ("역함수의 미분계수를 f′(b)로 쓴다", "1/f′(a)예요(a = g(b)).")],
                 [("음함수란?", "x² + y² = 1처럼 x와 y의 관계식으로 주어진 함수예요."), ("매개변수는 왜 쓰나요?", "원, 사이클로이드처럼 y = f(x)로 쓰기 어려운 곡선을 나타낼 수 있어요.")],
                 [("몫의 미분법", [(m_main(("quot",)), 20)]), ("합성함수의 미분법", [(m_main(("chain",)), 20)]), ("매개변수로 나타낸 함수", [(m_main(("param",)), 20)]),
                  ("음함수의 미분법", [(m_main(("implicit",)), 20)]), ("역함수의 미분법", [(m_main(("inv",)), 20)])], 83605)
    U["dapp"] = ("applications-of-derivatives", 6, "[12미적Ⅱ-02-10] [12미적Ⅱ-02-11] [12미적Ⅱ-02-12]", "접선의 방정식을 구할 수 있다. 함수의 그래프의 개형을 그릴 수 있다. 방정식과 부등식, 속도와 가속도에 대한 문제를 해결할 수 있다.",
                 "도함수의 활용", "도함수의 활용",
                 "고등학교 미적분Ⅱ 도함수의 활용 문제: 지수·로그·삼각함수의 접선, 곡선의 오목·볼록과 변곡점, 극값과 최솟값, 평면 위를 움직이는 점의 속도와 속력까지 100문제와 정답·해설.",
                 "f″(x)의 부호가 바뀌는 점이 변곡점", "f″ ＞ 0이면 아래로 볼록, f″ ＜ 0이면 위로 볼록",
                 ["곡선 y = f(x) 위의 점 (a, f(a))에서의 접선은 y − f(a) = f′(a)(x − a)예요.",
                  "f″(x) &gt; 0인 구간에서 곡선은 아래로 볼록, f″(x) &lt; 0이면 위로 볼록이고, 부호가 바뀌는 점이 변곡점이에요.",
                  "f′(x) = 0인 점의 좌우에서 f′의 부호를 보고 극대·극소를 판정해요.",
                  "평면 위의 점 (x(t), y(t))의 속도는 (x′(t), y′(t)), 속력은 √(x′(t)² + y′(t)²)예요."],
                 [("y = e<sup>x</sup>, x = 0에서의 접선", ["접점 (0, 1), 기울기 1"], "y = x + 1"), ("y = x³ − 3x², 변곡점", ["y″ = 6x − 6 = 0", "x = 1, y = −2"], "(1, −2)")],
                 [("변곡점과 극점을 같다고 한다", "변곡점은 f″의 부호가, 극점은 f′의 부호가 바뀌는 점이에요."), ("속력에서 성분을 더한다", "√(x′² + y′²)예요."), ("접선의 기울기에 함숫값을 쓴다", "f′(a)를 써요.")],
                 [("f″(a) = 0이면 반드시 변곡점인가요?", "아니요. 그 좌우에서 f″의 부호가 바뀌어야 해요(y = x⁴의 x = 0)."), ("가속도는?", "속도를 한 번 더 미분한 (x″(t), y″(t))예요.")],
                 [("접선의 방정식", [(d_main(("tan",)), 12), (d_main(("ext",)), 8)]), ("변곡점", [(d_main(("inflect",)), 20)]), ("오목과 볼록", [(d_main(("concave",)), 20)]),
                  ("극값과 최솟값", [(d_main(("ext",)), 20)]), ("평면 위의 운동", [(d_main(("plane",)), 14), (d_main(("tan",)), 6)])], 83606)
    U["itech"] = ("integration-techniques", 7, "[12미적Ⅱ-03-01] [12미적Ⅱ-03-02] [12미적Ⅱ-03-03]", "여러 가지 함수의 부정적분과 정적분을 구할 수 있다. 치환적분법과 부분적분법을 이해하고 이를 활용할 수 있다. 정적분과 급수의 합 사이의 관계를 이해한다.",
                  "여러 가지 적분법", "여러 가지 적분법",
                  "고등학교 미적분Ⅱ 여러 가지 적분법 문제: 지수·로그·삼각함수의 부정적분, 정적분의 계산, 치환적분법, 부분적분법, 정적분과 급수의 합까지 100문제와 정답·해설.",
                  "∫1/x dx = ln|x| + C", "부분적분: ∫f g′ dx = fg − ∫f′g dx",
                  ["∫e<sup>x</sup> dx = e<sup>x</sup> + C, ∫a<sup>x</sup> dx = a<sup>x</sup>/ln a + C, ∫1/x dx = ln|x| + C, ∫sin x dx = −cos x + C, ∫cos x dx = sin x + C",
                   "치환적분법: g(x) = t로 놓으면 g′(x) dx = dt예요. 정적분이면 끝값도 t의 값으로 바꿔요.",
                   "부분적분법: ∫f(x)g′(x) dx = f(x)g(x) − ∫f′(x)g(x) dx. 미분해서 간단해지는 쪽을 f로 골라요.",
                   "lim<sub>n→∞</sub> (1/n) Σ<sub>k=1</sub><sup>n</sup> f(k/n) = ∫<sub>0</sub><sup>1</sup> f(x) dx예요."],
                  [("∫2x(x² + 1)³ dx", ["x² + 1 = t", "∫t³ dt = t⁴/4"], "(x² + 1)⁴/4 + C"), ("∫xe<sup>x</sup> dx", ["f = x, g′ = e<sup>x</sup>", "xe<sup>x</sup> − ∫e<sup>x</sup> dx"], "(x − 1)e<sup>x</sup> + C")],
                  [("∫e<sup>3x</sup> dx = e<sup>3x</sup> + C", "3으로 나누어 (1/3)e<sup>3x</sup> + C예요."), ("치환한 뒤 끝값을 그대로 둔다", "t의 범위로 바꿔야 해요."), ("∫sin x dx = cos x + C", "−cos x + C예요.")],
                  [("부분적분에서 f는 어떻게 고르나요?", "다항함수·로그함수를 f로, 지수·삼각함수를 g′로 고르면 대개 간단해져요."), ("급수의 합을 왜 정적분으로 구하나요?", "직사각형 넓이의 합의 극한이 곡선 아래 넓이이기 때문이에요.")],
                  [("여러 가지 함수의 부정적분", [(i_main(("basic",)), 20)]), ("정적분의 계산", [(i_main(("def",)), 20)]), ("치환적분법", [(i_main(("subst",)), 20)]),
                   ("부분적분법", [(i_main(("parts",)), 20)]), ("정적분과 급수의 합", [(i_main(("riemann",)), 20)])], 83607)
    U["iapp"] = ("applications-of-integrals", 8, "[12미적Ⅱ-03-04] [12미적Ⅱ-03-05]", "곡선으로 둘러싸인 도형의 넓이와 입체도형의 부피를 구할 수 있다. 속도와 거리에 대한 문제를 해결할 수 있다.",
                  "정적분의 활용", "정적분의 활용",
                  "고등학교 미적분Ⅱ 정적분의 활용 문제: 지수·로그·삼각함수의 그래프로 둘러싸인 넓이, 두 곡선 사이의 넓이, 단면의 넓이로 구하는 입체의 부피, 곡선의 길이와 평면 위의 점이 움직인 거리까지 100문제와 정답·해설.",
                  "부피 = ∫S(x) dx", "움직인 거리 = ∫√(x′² + y′²) dt",
                  ["넓이는 ∫|f(x) − g(x)| dx로, 교점에서 나누어 (위 − 아래)를 적분해요.",
                   "x축에 수직인 평면으로 자른 단면의 넓이가 S(x)이면 부피는 ∫<sub>a</sub><sup>b</sup> S(x) dx예요.",
                   "평면 위의 점이 t = a에서 t = b까지 움직인 거리는 ∫<sub>a</sub><sup>b</sup> √(x′(t)² + y′(t)²) dt, 곡선 y = f(x)의 길이는 ∫√(1 + f′(x)²) dx예요."],
                  [("y = e<sup>x</sup>, x축, y축, x = ln 3", ["∫<sub>0</sub><sup>ln 3</sup> e<sup>x</sup> dx = 3 − 1"], "2"), ("단면 넓이 2x², 0 ≤ x ≤ 3", ["∫2x² dx = 2 × 27/3"], "18")],
                  [("x축 아래 부분을 음수로 더한다", "부호를 바꿔 더해요."), ("부피에서 단면의 둘레를 적분한다", "단면의 넓이를 적분해요."), ("움직인 거리를 위치의 차로 구한다", "속력을 적분해요.")],
                  [("곡선의 길이 공식은 어디서 나오나요?", "짧은 구간의 길이를 √(dx² + dy²)로 보고 더한 것이에요."), ("회전체의 부피도 구할 수 있나요?", "단면이 원이면 S(x) = π{f(x)}²으로 같은 방법을 써요.")],
                  [("곡선과 x축 사이의 넓이", [(a_main(("area",)), 20)]), ("두 곡선 사이의 넓이", [(a_main(("between",)), 20)]), ("입체도형의 부피", [(a_main(("vol",)), 20)]),
                   ("곡선의 길이와 움직인 거리", [(a_main(("len",)), 8), (a_main(("vol",)), 12)]), ("섞어서 연습", [(a_main(("area", "vol", "len", "between")), 20)])], 83608)
    t = U[which]
    slug, sort, code, std, title, short, meta, kb, ks, think, ex_, mist, faq, spec, seed = t
    spec = [(n_, [(_fix(m), k) for m, k in parts]) for n_, parts in spec]
    return unit(G, slug, sort, code, std, title, short, meta, kb, ks, think, ex_, mist, faq, spec, seed)


if __name__ == "__main__":
    import sys
    for k in sys.argv[1:] or ["seq", "series", "explog", "trig", "tech", "dapp", "itech", "iapp"]:
        build(k)
