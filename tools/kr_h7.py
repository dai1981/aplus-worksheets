# -*- coding: utf-8 -*-
"""
대한민국 고등학교 기하（2022 개정 진로 선택）の 9 単元。build(key)：
  para 포물선 / ellip 타원 / hyper 쌍곡선 / tang 이차곡선의 접선 / space 직선과 평면, 정사영 / coord 공간좌표
  vec 벡터의 연산 / dot 벡터의 내적 / veq 직선과 원의 벡터방정식
誤答は「포물선 y² = 4px의 초점을 (4p, 0)으로 둔다」「타원에서 c² = a² + b²로 쓴다」「쌍곡선에서 c² = a² − b²로 쓴다」
「점근선의 기울기를 a/b로 쓴다」「정사영의 길이에 sin을 쓴다」「내분점과 외분점을 바꾼다」「내적을 성분끼리의 곱의 벡터로 쓴다」
「수직 조건을 평행 조건과 바꾼다」から作る。
"""
import math
import random
import re
from fractions import Fraction as Fr
from kr_hs import M, N, neg, par, surd, W, unit

R = random.Random(83701)
G = "geometry"
TRIP = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25)]


def nz(lo=-6, hi=6):
    while True:
        v = R.randint(lo, hi)
        if v:
            return v


def sq(v):
    """√v 간단히"""
    v = Fr(v)
    if v.denominator != 1:
        return None
    return surd(1, int(v))


def pt(*c):
    return "(" + ", ".join(neg(x) for x in c) + ")"


def term(c, var, first=False):
    c = Fr(c)
    if c == 0:
        return ""
    mag = "" if abs(c) == 1 and var else neg(abs(c))
    s = mag + var
    if first:
        return ("−" if c < 0 else "") + s
    return (" − " if c < 0 else " + ") + s


def shift(var, a):
    """(x − a)² 꼴의 x − a"""
    a = Fr(a)
    if a == 0:
        return var
    return "(%s %s %s)" % (var, "−" if a > 0 else "+", neg(abs(a)))


def sq_of(var, a):
    s = shift(var, a)
    return s + "²"


# ------------------------------------------------------------------ 포물선
def p_main(kinds):
    def mk():
        how = R.choice(kinds)
        p = nz(-5, 5)
        ax = R.choice(["x", "y"])
        if how == "focus":
            eq = "y² = %sx" % neg(4 * p) if ax == "x" else "x² = %sy" % neg(4 * p)
            ok = pt(p, 0) if ax == "x" else pt(0, p)
            dr = ("x = %s" % neg(-p)) if ax == "x" else ("y = %s" % neg(-p))
            if R.random() < 0.5:
                return M("포물선 <b>%s</b>의 초점의 좌표는?" % eq, ok, [pt(4 * p, 0) if ax == "x" else pt(0, 4 * p), pt(-p, 0) if ax == "x" else pt(0, -p), pt(0, p) if ax == "x" else pt(p, 0), pt(2 * p, 0) if ax == "x" else pt(0, 2 * p)],
                         "%s = 4 × %s × %s 꼴이므로 p = %s, 초점은 <b>%s</b>" % (eq.split(" = ")[0], par(p), ax, neg(p), ok))
            return M("포물선 <b>%s</b>의 준선의 방정식은?" % eq, dr, [("x = %s" % neg(p)) if ax == "x" else ("y = %s" % neg(p)), ("y = %s" % neg(-p)) if ax == "x" else ("x = %s" % neg(-p)), ("x = %s" % neg(-4 * p)) if ax == "x" else ("y = %s" % neg(-4 * p))],
                     "p = %s이므로 준선은 <b>%s</b>" % (neg(p), dr))
        if how == "eq":
            ok = "y² = %sx" % neg(4 * p) if ax == "x" else "x² = %sy" % neg(4 * p)
            w = ["y² = %sx" % neg(p), "y² = %sx" % neg(-4 * p), "x² = %sy" % neg(4 * p)] if ax == "x" else ["x² = %sy" % neg(p), "x² = %sy" % neg(-4 * p), "y² = %sx" % neg(4 * p)]
            if R.random() < 0.5:
                return M("초점이 %s이고 준선이 %s인 포물선의 방정식은?" % (pt(p, 0) if ax == "x" else pt(0, p), ("x = %s" % neg(-p)) if ax == "x" else ("y = %s" % neg(-p))), ok, w,
                         "꼭짓점이 원점이고 p = %s이므로 <b>%s</b>" % (neg(p), ok))
            return M("꼭짓점이 원점이고 초점이 %s인 포물선의 방정식은?" % (pt(p, 0) if ax == "x" else pt(0, p)), ok, w, "y² = 4px (또는 x² = 4py)에 p = %s를 넣어요. <b>%s</b>" % (neg(p), ok))
        if how == "shift":
            a, b = R.randint(-4, 4), R.randint(-4, 4)
            eq = "%s = %s%s" % (sq_of("y", b), neg(4 * p), shift("x", a)) if True else ""
            ok = pt(a + p, b)
            if R.random() < 0.5:
                return M("포물선 <b>%s</b>의 초점의 좌표는?" % eq, ok, [pt(p, 0), pt(a, b + p), pt(a - p, b), pt(a + 4 * p, b)],
                         "y² = %sx를 x축으로 %s, y축으로 %s만큼 평행이동한 것이므로 초점 (%s, 0)도 옮겨요. <b>%s</b>" % (neg(4 * p), neg(a), neg(b), neg(p), ok))
            ok = pt(a, b)
            return M("포물선 <b>%s</b>의 꼭짓점의 좌표는?" % eq, ok, [pt(-a, -b), pt(a + p, b), pt(b, a) if a != b else pt(a, -b), pt(0, 0) if (a, b) != (0, 0) else pt(1, 1)],
                     "(y − b)² = 4p(x − a)의 꼭짓점은 (a, b)예요. <b>%s</b>" % ok)
        # 정의: 포물선 위의 점에서 초점까지의 거리 = 준선까지의 거리
        p = R.randint(1, 5)
        t = R.randint(1, 4)
        x0 = p * t * t
        y0 = 2 * p * t * R.choice([1, -1])
        d = x0 + p
        return N("포물선 y² = %dx 위의 점 P(%d, %s)에서 <b>초점까지의 거리</b>는?" % (4 * p, x0, neg(y0)), d, [x0, x0 - p if x0 != p else x0 + 2 * p, abs(y0), d + p],
                 "포물선 위의 점에서 초점까지의 거리는 준선 x = %s까지의 거리와 같아요: %d − (%s) = <b>%d</b>" % (neg(-p), x0, neg(-p), d))
    return mk


# ------------------------------------------------------------------ 타원
def e_main(kinds):
    def mk():
        how = R.choice(kinds)
        a, b = sorted(R.sample(range(2, 10), 2), reverse=True)
        A2, B2 = a * a, b * b
        cs = surd(1, A2 - B2)
        if how == "focus":
            vert = R.random() < 0.35
            eq = "x²/%d + y²/%d = 1" % ((B2, A2) if vert else (A2, B2))
            ok = "(0, ±%s)" % cs if vert else "(±%s, 0)" % cs
            w = ["(±%s, 0)" % cs if vert else "(0, ±%s)" % cs, "(±%s, 0)" % surd(1, A2 + B2), "(±%d, 0)" % a, "(±%d, 0)" % (a - b)]
            return M("타원 <b>%s</b>의 두 초점의 좌표는?" % eq, ok, w, "타원에서 c² = (큰 수) − (작은 수) = %d − %d = %d이므로 c = %s. 장축이 %s축 위에 있어요. <b>%s</b>" % (A2, B2, A2 - B2, cs, "y" if vert else "x", ok))
        if how == "axis":
            vert = R.random() < 0.3
            eq = "x²/%d + y²/%d = 1" % ((B2, A2) if vert else (A2, B2))
            k = R.choice(["major", "minor"])
            v = 2 * a if k == "major" else 2 * b
            return N("타원 <b>%s</b>의 %s의 길이는?" % (eq, "장축" if k == "major" else "단축"), v, [a if k == "major" else b, 2 * b if k == "major" else 2 * a, A2 if k == "major" else B2, a + b],
                     "분모 중 큰 수가 a² = %d, 작은 수가 b² = %d이에요. 장축의 길이는 2a = %d, 단축의 길이는 2b = %d. <b>%d</b>" % (A2, B2, 2 * a, 2 * b, v))
        if how == "sum":
            eq = "x²/%d + y²/%d = 1" % (A2, B2)
            return N("타원 <b>%s</b> 위의 한 점 P와 두 초점 F, F′에 대하여 <b>PF + PF′</b>의 값은?" % eq, 2 * a, [a, 2 * b, A2, a + b],
                     "타원 위의 점에서 두 초점까지의 거리의 합은 장축의 길이 2a와 같아요. <b>%d</b>" % (2 * a))
        # 방정식 구하기: 초점 (±c, 0), 거리의 합 2a
        c = R.randint(1, a - 1)
        B2 = A2 - c * c
        ok = "x²/%d + y²/%d = 1" % (A2, B2)
        if R.random() < 0.5:
            return M("두 초점 (%d, 0), (−%d, 0)으로부터의 거리의 합이 %d인 타원의 방정식은?" % (c, c, 2 * a), ok,
                     ["x²/%d + y²/%d = 1" % (A2, A2 + c * c), "x²/%d − y²/%d = 1" % (A2, B2), "x²/%d + y²/%d = 1" % (B2, A2), "x²/%d + y²/%d = 1" % (4 * A2, B2)],
                     "2a = %d이므로 a = %d, c = %d. b² = a² − c² = %d − %d = %d. <b>%s</b>" % (2 * a, a, c, A2, c * c, B2, ok))
        return M("두 초점이 (±%d, 0)이고 장축의 길이가 %d인 타원의 방정식은?" % (c, 2 * a), ok,
                 ["x²/%d + y²/%d = 1" % (A2, A2 + c * c), "x²/%d + y²/%d = 1" % (B2, A2), "x²/%d − y²/%d = 1" % (A2, B2), "x²/%d + y²/%d = 1" % (a, B2)],
                 "a = %d, c = %d이므로 b² = a² − c² = %d − %d = %d. <b>%s</b>" % (a, c, A2, c * c, B2, ok))
    return mk


# ------------------------------------------------------------------ 쌍곡선
def h_main(kinds):
    def mk():
        how = R.choice(kinds)
        a, b = R.randint(1, 8), R.randint(1, 8)
        A2, B2 = a * a, b * b
        eq = "x²/%d − y²/%d = 1" % (A2, B2)
        cs = surd(1, A2 + B2)
        if how == "focus":
            ok = "(±%s, 0)" % cs
            return M("쌍곡선 <b>%s</b>의 두 초점의 좌표는?" % eq, ok, ["(±%s, 0)" % surd(1, abs(A2 - B2)) if A2 != B2 else "(0, 0)", "(0, ±%s)" % cs, "(±%d, 0)" % a, "(±%d, 0)" % (a + b)],
                     "쌍곡선에서 c² = a² + b² = %d + %d = %d이므로 c = %s. <b>%s</b>" % (A2, B2, A2 + B2, cs, ok))
        if how == "asym":
            if a == b:
                return None
            g = Fr(b, a)
            ok = "y = ±%sx" % neg(g)
            return M("쌍곡선 <b>%s</b>의 점근선의 방정식은?" % eq, ok, ["y = ±%sx" % neg(1 / g), "y = ±%sx" % neg(g * g), "y = %sx" % neg(g)],
                     "x²/a² − y²/b² = 1의 점근선은 y = ±(b/a)x예요. b/a = %d/%d. <b>%s</b>" % (b, a, ok))
        if how == "diff":
            return N("쌍곡선 <b>%s</b> 위의 한 점 P와 두 초점 F, F′에 대하여 <b>|PF − PF′|</b>의 값은?" % eq, 2 * a, [a, 2 * b if b != a else 2 * a + 2, A2 if A2 != 2 * a else a + 3, a + b],
                     "쌍곡선 위의 점에서 두 초점까지의 거리의 차는 주축의 길이 2a예요. <b>%d</b>" % (2 * a))
        c = R.randint(a + 1, a + 6)
        B2 = c * c - A2
        ok = "x²/%d − y²/%d = 1" % (A2, B2)
        return M("두 초점 (±%d, 0)으로부터의 거리의 차가 %d인 쌍곡선의 방정식은?" % (c, 2 * a), ok,
                 ["x²/%d + y²/%d = 1" % (A2, B2), "x²/%d − y²/%d = 1" % (A2, A2 + c * c), "x²/%d − y²/%d = 1" % (B2, A2) if B2 != A2 else "x²/%d − y²/%d = 1" % (A2, 2 * A2), "x²/%d − y²/%d = 1" % (4 * A2, B2)],
                 "2a = %d이므로 a = %d, b² = c² − a² = %d − %d = %d. <b>%s</b>" % (2 * a, a, c * c, A2, B2, ok))
    return mk


# ------------------------------------------------------------------ 이차곡선의 접선
def t_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "para":
            p = nz(-4, 4)
            t = nz(-3, 3)
            x1, y1 = p * t * t, 2 * p * t
            # y1 y = 2p(x + x1)
            ok = "y = %sx %s %s" % (neg(Fr(1, t)) if Fr(1, t) not in (1, -1) else ("" if t == 1 else "−"), "+" if p * t > 0 else "−", neg(abs(p * t)))
            m = Fr(1, t)
            ok = "y = " + _lin(m, p * t)
            return M("포물선 y² = %sx 위의 점 %s에서의 접선의 방정식은?" % (neg(4 * p), pt(x1, y1)), ok, ["y = " + _lin(-m, p * t), "y = " + _lin(m, -p * t), "y = " + _lin(2 * m, p * t), "y = " + _lin(t, x1)],
                     "y₁y = 2p(x + x₁)에 넣으면 %sy = %s(x + %s), 정리하면 <b>%s</b>" % (neg(y1), neg(2 * p), par(x1), ok))
        if how == "ellip":
            a, b = R.choice([(2, 1), (3, 2), (4, 2), (3, 1), (2, 3), (4, 3)])
            x1, y1 = R.choice([(a, 0), (0, b)])
            # choose point (x1,y1) on x²/a²+y²/b²=1 with nice coordinates: use parametrization via triples
            u, v, w = R.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13)])
            sx, sy = R.choice([1, -1]), R.choice([1, -1])
            x1, y1 = Fr(sx * a * u, w), Fr(sy * b * v, w)
            A2, B2 = a * a, b * b
            # x1 x / a² + y1 y / b² = 1 → y = (b²/y1)(1 − x1 x/a²)
            slope = -Fr(B2, A2) * x1 / y1
            icpt = Fr(B2) / y1
            ok = "y = " + _lin(slope, icpt)
            return M("타원 x²/%d + y²/%d = 1 위의 점 (%s, %s)에서의 접선의 방정식은?" % (A2, B2, neg(x1), neg(y1)), ok,
                     ["y = " + _lin(-slope, icpt), "y = " + _lin(slope, -icpt), "y = " + _lin(1 / slope if slope else 1, icpt), "y = " + _lin(slope, icpt * 2)],
                     "x₁x/a² + y₁y/b² = 1에 넣어 y에 대하여 정리해요. <b>%s</b>" % ok)
        if how == "slope":
            a2, b2 = R.choice([(4, 3), (9, 4), (8, 1), (5, 4), (16, 9), (2, 1)])
            m = R.choice([1, 2, -1, -2, 3])
            k2 = a2 * m * m + b2
            r = sq(k2)
            if "√" in r and R.random() < 0.6:
                return None
            ok = "y = %sx ± %s" % ("" if m == 1 else ("−" if m == -1 else neg(m)), r)
            ms = "" if m == 1 else ("−" if m == -1 else neg(m))
            return M("타원 x²/%d + y²/%d = 1에 접하고 기울기가 %s인 직선의 방정식은?" % (a2, b2, neg(m)), ok,
                     ["y = %sx ± %s" % (ms, sq(a2 * m * m - b2) if a2 * m * m > b2 else sq(b2 * m * m + a2)), "y = %sx ± %s" % (ms, sq(a2 + b2)) if m * m != 1 else "y = %sx ± %s" % (ms, sq(a2 * m * m + b2 + 1)), "y = %sx ± %s" % (ms, sq(a2 * m + b2)) if a2 * m + b2 > 0 else "y = %sx" % ms, "y = %sx ± %d" % (ms, k2)],
                     "기울기 m인 접선은 y = mx ± √(a²m² + b²) = %sx ± √(%d × %d + %d). <b>%s</b>" % (ms, a2, m * m, b2, ok))
        # 쌍곡선 위의 점에서의 접선
        a, b = R.choice([(1, 1), (2, 1), (1, 2), (2, 3), (3, 2), (3, 1)])
        t = R.choice([2, 3, 4, 5])
        # x = a·(t + 1/t)/2 ... choose rational point via (a·sec, b·tan) with sec = (1+s²)/(1−s²)
        s_ = Fr(1, t)
        x1 = a * (1 + s_ * s_) / (1 - s_ * s_) * R.choice([1, -1])
        y1 = b * (2 * s_) / (1 - s_ * s_) * R.choice([1, -1])
        A2, B2 = a * a, b * b
        slope = Fr(B2, A2) * x1 / y1
        icpt = -Fr(B2) / y1
        ok = "y = " + _lin(slope, icpt)
        return M("쌍곡선 x²/%d − y²/%d = 1 위의 점 (%s, %s)에서의 접선의 방정식은?" % (A2, B2, neg(x1), neg(y1)), ok,
                 ["y = " + _lin(-slope, icpt), "y = " + _lin(slope, -icpt), "y = " + _lin(-1 / slope, icpt), "y = " + _lin(slope, 2 * icpt)],
                 "x₁x/a² − y₁y/b² = 1에 넣어 y에 대하여 정리해요. <b>%s</b>" % ok)
    return mk


def _lin(m, c):
    m, c = Fr(m), Fr(c)
    if m == 0:
        return neg(c)
    s = ("" if m == 1 else ("−" if m == -1 else neg(m))) + "x"
    if c == 0:
        return s
    return "%s %s %s" % (s, "+" if c > 0 else "−", neg(abs(c)))


# ------------------------------------------------------------------ 공간도형: 위치 관계, 삼수선, 정사영
CUBE = [("모서리 AB와 모서리 DC", "평행하다"), ("모서리 AB와 모서리 EF", "평행하다"), ("모서리 AB와 모서리 BC", "한 점에서 만난다"), ("모서리 AB와 모서리 AE", "한 점에서 만난다"),
        ("모서리 AB와 모서리 CG", "꼬인 위치에 있다"), ("모서리 AB와 모서리 FG", "꼬인 위치에 있다"), ("모서리 AE와 모서리 BC", "꼬인 위치에 있다"), ("모서리 AD와 모서리 FG", "평행하다"),
        ("모서리 BF와 모서리 DH", "평행하다"), ("모서리 EH와 모서리 CD", "꼬인 위치에 있다"), ("모서리 EF와 모서리 FG", "한 점에서 만난다"), ("모서리 AE와 모서리 EH", "한 점에서 만난다"),
        ("모서리 AD와 모서리 BC", "평행하다"), ("모서리 AD와 모서리 EH", "평행하다"), ("모서리 BC와 모서리 EH", "평행하다"), ("모서리 AD와 모서리 CG", "꼬인 위치에 있다"),
        ("모서리 BF와 모서리 EH", "꼬인 위치에 있다"), ("모서리 DH와 모서리 EF", "꼬인 위치에 있다"), ("모서리 CD와 모서리 BF", "꼬인 위치에 있다"), ("모서리 CG와 모서리 GH", "한 점에서 만난다"),
        ("모서리 DH와 모서리 GH", "한 점에서 만난다"), ("모서리 BC와 모서리 CD", "한 점에서 만난다")]
CUBE_P = [("모서리 AB와 면 EFGH", "평행하다"), ("모서리 AE와 면 ABCD", "수직이다"), ("모서리 AB와 면 ABFE", "포함된다"), ("모서리 CG와 면 EFGH", "수직이다"),
          ("모서리 EF와 면 ABCD", "평행하다"), ("모서리 BC와 면 BCGF", "포함된다"), ("모서리 DH와 면 ABFE", "평행하다"), ("모서리 FG와 면 AEHD", "평행하다"),
          ("모서리 GH와 면 ABCD", "평행하다"), ("모서리 DH와 면 EFGH", "수직이다"), ("모서리 BF와 면 ABCD", "수직이다"), ("모서리 AD와 면 BCGF", "평행하다"),
          ("모서리 EH와 면 EFGH", "포함된다"), ("모서리 CD와 면 CDHG", "포함된다")]


def s_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "pos":
            k, v = R.choice(CUBE)
            return M("%s ABCD–EFGH에서 %s는 어떤 위치 관계인가?" % (R.choice(["정육면체", "직육면체"]), k), v, [x for x in ["평행하다", "한 점에서 만난다", "꼬인 위치에 있다", "일치한다"] if x != v],
                     "ABCD는 윗면, EFGH는 아랫면이고 AE, BF, CG, DH는 옆모서리예요. 만나지도 평행하지도 않으면 꼬인 위치예요. <b>%s</b>" % v)
        if how == "plane":
            k, v = R.choice(CUBE_P)
            return M("%s ABCD–EFGH에서 %s의 위치 관계는?" % (R.choice(["정육면체", "직육면체"]), k), v, [x for x in ["평행하다", "수직이다", "포함된다", "한 점에서 만나지만 수직이 아니다"] if x != v],
                     "직선과 평면은 포함되거나, 한 점에서 만나거나, 평행해요. <b>%s</b>" % v)
        if how == "three":
            a, b, c = R.choice(TRIP)
            d = R.choice([1, 2, 3])
            if R.random() < 0.5:
                a, b = b, a
            pa, ah = a * d, b * d
            return N("평면 α 밖의 점 P에서 α에 내린 수선의 발을 A, A에서 α 위의 직선 l에 내린 수선의 발을 H라 하자. PA = %d, AH = %d일 때 <b>점 P와 직선 l 사이의 거리 PH</b>는?" % (pa, ah), c * d,
                     [pa + ah, abs(pa - ah), ah, (c + 1) * d], "삼수선의 정리로 PH ⊥ l이에요. 삼각형 PAH는 직각삼각형이므로 PH = √(%d² + %d²) = <b>%d</b>" % (pa, ah, c * d))
        if how == "proj":
            L = R.choice([4, 6, 8, 10, 12])
            ang, cosv, cs = R.choice([(30, "√3/2", None), (45, "√2/2", None), (60, "1/2", Fr(1, 2))])
            if ang == 60:
                ok = neg(L * Fr(1, 2))
                w = [neg(L), "%s√3" % neg(Fr(L, 2)), "%s√2" % neg(Fr(L, 2))]
            elif ang == 45:
                ok = "%s√2" % neg(Fr(L, 2))
                w = [neg(Fr(L, 2)), "%s√3" % neg(Fr(L, 2)), neg(L)]
            else:
                ok = "%s√3" % neg(Fr(L, 2))
                w = [neg(Fr(L, 2)), "%s√2" % neg(Fr(L, 2)), neg(L)]
            ok = ok.replace("1√", "√")
            w = [x.replace("1√", "√") for x in w]
            if R.random() < 0.5:
                return M("길이가 %d인 선분 AB가 평면 α와 이루는 각의 크기가 %d°일 때, 선분 AB의 평면 α 위로의 <b>정사영의 길이</b>는?" % (L, ang), ok, w,
                         "정사영의 길이 = AB cos θ = %d × cos %d° = %d × %s = <b>%s</b>" % (L, ang, L, cosv, ok))
            S = L * L
            okS = ok.replace(neg(Fr(L, 2)), neg(Fr(S, 2))) if ang != 60 else neg(Fr(S, 2))
            wS = [x.replace(neg(Fr(L, 2)), neg(Fr(S, 2))) if x != neg(L) else neg(S) for x in w]
            return M("넓이가 %d인 도형이 평면 α와 이루는 각의 크기가 %d°일 때, 이 도형의 평면 α 위로의 <b>정사영의 넓이</b>는?" % (S, ang), okS, wS,
                     "정사영의 넓이 = S cos θ = %d × %s = <b>%s</b>" % (S, cosv, okS))
        # 직선과 평면이 이루는 각
        a, b, c = R.choice(TRIP)
        k = R.choice([1, 2])
        if R.random() < 0.5:
            a, b = b, a
        if R.random() < 0.4:
            v = Fr(a, c)
            return N("길이가 %d인 선분 AB의 한 끝 A는 평면 α 위에 있고, B에서 α까지의 거리가 %d이다. 선분 AB와 평면 α가 이루는 각을 θ라 할 때 <b>sin θ</b>의 값은?" % (c * k, a * k), v,
                     [Fr(b, c), Fr(a, b), Fr(c, a), Fr(b, a)], "sin θ = (B에서 α까지의 거리) ÷ AB = %d/%d = <b>%s</b>" % (a * k, c * k, neg(v)))
        v = Fr(b, c)
        return N("길이가 %d인 선분 AB의 한 끝 A는 평면 α 위에 있고, B에서 α까지의 거리가 %d이다. 선분 AB와 평면 α가 이루는 각을 θ라 할 때 <b>cos θ</b>의 값은?" % (c * k, a * k), v,
                 [Fr(a, c), Fr(a, b), Fr(b, a), Fr(c, b)], "B에서 내린 수선의 발을 H라 하면 AH = √(%d² − %d²) = %d. cos θ = AH/AB = <b>%s</b>" % (c * k, a * k, b * k, neg(v)))
    return mk


# ------------------------------------------------------------------ 공간좌표
def c_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "dist":
            d = R.choice([(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9), (2, 10, 11, 15), (6, 6, 7, 11), (3, 4, 12, 13)])
            dx, dy, dz, D = d
            o = list(d[:3])
            R.shuffle(o)
            s = [R.choice([1, -1]) for _ in range(3)]
            A = [R.randint(-4, 4) for _ in range(3)]
            B = [A[i] + s[i] * o[i] for i in range(3)]
            return N("두 점 A%s, B%s 사이의 <b>거리</b>는?" % (pt(*A), pt(*B)), D, [dx + dy + dz, D * D, D + 1, abs(sum(B) - sum(A)) or D + 2],
                     "AB = √(%d² + %d² + %d²) = √%d = <b>%d</b>" % (o[0], o[1], o[2], D * D, D))
        if how == "div":
            A = [R.randint(-5, 5) for _ in range(3)]
            m, n = R.choice([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)])
            B = [A[i] + (m + n) * R.randint(-2, 2) for i in range(3)]
            if R.random() < 0.6:
                P = [Fr(m * B[i] + n * A[i], m + n) for i in range(3)]
                Q = [Fr(n * B[i] + m * A[i], m + n) for i in range(3)]
                E = [Fr(m * B[i] - n * A[i], m - n) if m != n else 0 for i in range(3)]
                return M("두 점 A%s, B%s에 대하여 선분 AB를 %d : %d로 <b>내분하는 점</b>의 좌표는?" % (pt(*A), pt(*B), m, n), pt(*P), [pt(*Q), pt(*E), pt(*[Fr(A[i] + B[i], 2) for i in range(3)])],
                         "(mx₂ + nx₁)/(m + n)을 각 좌표에 써요. <b>%s</b>" % pt(*P))
            if m == n:
                return None
            E = [Fr(m * B[i] - n * A[i], m - n) for i in range(3)]
            P = [Fr(m * B[i] + n * A[i], m + n) for i in range(3)]
            E2 = [Fr(n * B[i] - m * A[i], n - m) for i in range(3)]
            return M("두 점 A%s, B%s에 대하여 선분 AB를 %d : %d로 <b>외분하는 점</b>의 좌표는?" % (pt(*A), pt(*B), m, n), pt(*E), [pt(*P), pt(*E2), pt(*[Fr(A[i] + B[i], 2) for i in range(3)])],
                     "(mx₂ − nx₁)/(m − n)을 각 좌표에 써요. <b>%s</b>" % pt(*E))
        if how == "sym":
            P = [nz(-6, 6) for _ in range(3)]
            x, y, z = P
            pl = R.choice(["xy평면", "yz평면", "zx평면", "x축", "원점"])
            Q = {"xy평면": (x, y, -z), "yz평면": (-x, y, z), "zx평면": (x, -y, z), "x축": (x, -y, -z), "원점": (-x, -y, -z)}[pl]
            alts = [(x, y, -z), (-x, y, z), (x, -y, z), (x, -y, -z), (-x, -y, -z), (-x, -y, z)]
            return M("점 %s를 <b>%s</b>에 대하여 대칭이동한 점의 좌표는?" % (pt(*P), pl), pt(*Q), [pt(*a) for a in alts if a != Q],
                     "%s에 대한 대칭은 %s의 부호를 바꿔요. <b>%s</b>" % (pl, {"xy평면": "z좌표", "yz평면": "x좌표", "zx평면": "y좌표", "x축": "y, z좌표", "원점": "모든 좌표"}[pl], pt(*Q)))
        if how == "sphere":
            a, b, c = [R.randint(-4, 4) for _ in range(3)]
            r = R.randint(1, 6)
            k = a * a + b * b + c * c - r * r
            eq = "x² + y² + z²" + "".join(t for t in [_t(-2 * a, "x"), _t(-2 * b, "y"), _t(-2 * c, "z"), _t(k, "")]) + " = 0"
            if R.random() < 0.5:
                return M("구 <b>%s</b>의 중심의 좌표는?" % eq, pt(a, b, c), [pt(-a, -b, -c), pt(2 * a, 2 * b, 2 * c), pt(-2 * a, -2 * b, -2 * c), pt(b, a, c) if (a, b) != (b, a) else pt(a, b, -c)],
                         "완전제곱식으로 고치면 (x − a)² + (y − b)² + (z − c)² = r² 꼴이에요. 중심 <b>%s</b>" % pt(a, b, c))
            return N("구 <b>%s</b>의 반지름의 길이는?" % eq, r, [r * r, abs(k) if abs(k) != r else r + 2, r + 1, 2 * r],
                     "(x %s)² + (y %s)² + (z %s)² = %d이므로 반지름은 √%d = <b>%d</b>" % (_s(-a), _s(-b), _s(-c), r * r, r * r, r))
        # 중점과 무게중심
        A = [R.randint(-6, 6) for _ in range(3)]
        B = [R.randint(-6, 6) for _ in range(3)]
        C = [R.randint(-6, 6) for _ in range(3)]
        Gc = [Fr(A[i] + B[i] + C[i], 3) for i in range(3)]
        if any(g.denominator != 1 for g in Gc):
            return None
        return M("세 점 A%s, B%s, C%s를 꼭짓점으로 하는 삼각형 ABC의 <b>무게중심</b>의 좌표는?" % (pt(*A), pt(*B), pt(*C)), pt(*Gc),
                 [pt(*[A[i] + B[i] + C[i] for i in range(3)]), pt(*[Fr(A[i] + B[i], 2) for i in range(3)]), pt(*[Fr(A[i] + B[i] + C[i], 2) for i in range(3)])],
                 "무게중심은 세 꼭짓점의 좌표의 평균이에요. <b>%s</b>" % pt(*Gc))
    return mk


def _t(c, v):
    if c == 0:
        return ""
    return " %s %s%s" % ("+" if c > 0 else "−", "" if (abs(c) == 1 and v) else abs(c), v)


def _s(c):
    return ("+ %d" % c) if c > 0 else (("− %d" % -c) if c < 0 else "+ 0")


# ------------------------------------------------------------------ 벡터의 연산
def V(*c):
    return "(" + ", ".join(neg(x) for x in c) + ")"


def v_main(kinds):
    def mk():
        how = R.choice(kinds)
        a = (nz(-5, 5), R.randint(-5, 5))
        b = (R.randint(-5, 5), nz(-5, 5))
        if how == "comb":
            p, q = nz(-3, 3), nz(-3, 3)
            v = (p * a[0] + q * b[0], p * a[1] + q * b[1])
            w = [(p * a[0] - q * b[0], p * a[1] - q * b[1]), (a[0] + b[0], a[1] + b[1]), (p * a[0] + q * b[1], p * a[1] + q * b[0]), (q * a[0] + p * b[0], q * a[1] + p * b[1])]
            return M("<span class='vec'>a</span> = %s, <span class='vec'>b</span> = %s일 때 <b>%s</b>를 성분으로 나타내면?" % (V(*a), V(*b), _vc(p, q)), V(*v), [V(*x) for x in w],
                     "각 성분끼리 계산해요: %s × %s + %s × %s = <b>%s</b>" % (neg(p), V(*a), par(q), V(*b), V(*v)))
        if how == "norm":
            x, y, r = R.choice(TRIP)
            x, y = x * R.choice([1, -1]), y * R.choice([1, -1])
            k = R.choice([1, 2, 3])
            if R.random() < 0.5:
                return N("<span class='vec'>a</span> = %s일 때 <b>|%s<span class='vec'>a</span>|</b>의 값은?" % (V(x, y), "" if k == 1 else k), k * r, [k * (abs(x) + abs(y)), r if k != 1 else r + 1, k * r * r, k * k * r],
                         "|<span class='vec'>a</span>| = √(%d² + %d²) = %d이므로 |%sa| = <b>%d</b>" % (x, y, r, "" if k == 1 else k, k * r))
            P = (R.randint(-4, 4), R.randint(-4, 4))
            Q = (P[0] + x, P[1] + y)
            return N("두 점 A%s, B%s에 대하여 <b>|<span class='vec'>AB</span>|</b>의 값은?" % (V(*P), V(*Q)), r, [abs(x) + abs(y), r * r, r + 1, abs(Q[0] + Q[1] - P[0] - P[1]) or r + 2],
                     "<span class='vec'>AB</span> = (종점) − (시점) = %s, 크기는 √(%d² + %d²) = <b>%d</b>" % (V(x, y), x, y, r))
        if how == "par":
            p, q = nz(-4, 4), nz(-4, 4)
            t = R.choice([2, 3, -2, Fr(1, 2), -1, 3])
            k = t * q
            if Fr(k).denominator != 1:
                return None
            v = t * p
            return N("두 벡터 (%d, %s), (k, %s)가 서로 <b>평행</b>할 때 k의 값은?" % (p, neg(q), neg(k)), v, [-v, Fr(q * k, p) if p else 1, v + 1, Fr(p * q, k) if k else 2],
                     "평행하면 한 벡터가 다른 벡터의 실수배예요: (k, %s) = %s × (%d, %s). k = <b>%s</b>" % (neg(k), neg(t), p, neg(q), neg(v)))
        if how == "unit":
            x, y, r = R.choice(TRIP)
            x, y = x * R.choice([1, -1]), y * R.choice([1, -1])
            ok = "(%s, %s)" % (neg(Fr(x, r)), neg(Fr(y, r)))
            return M("<span class='vec'>a</span> = %s와 같은 방향의 <b>단위벡터</b>는?" % V(x, y), ok,
                     ["(%s, %s)" % (neg(Fr(-x, r)), neg(Fr(-y, r))), "(%s, %s)" % (neg(Fr(y, r)), neg(Fr(x, r))), "(%s, %s)" % (neg(Fr(x, abs(x) + abs(y))), neg(Fr(y, abs(x) + abs(y))))],
                     "<span class='vec'>a</span>를 크기 |<span class='vec'>a</span>| = %d로 나누어요. <b>%s</b>" % (r, ok))
        # 내분점의 위치벡터
        A = (R.randint(-6, 6), R.randint(-6, 6))
        m, n = R.choice([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2), (1, 1)])
        B = (A[0] + (m + n) * R.randint(-2, 2), A[1] + (m + n) * R.randint(-2, 2))
        P = (Fr(m * B[0] + n * A[0], m + n), Fr(m * B[1] + n * A[1], m + n))
        Q = (Fr(n * B[0] + m * A[0], m + n), Fr(n * B[1] + m * A[1], m + n))
        if P == Q:
            Q = (A[0] + B[0], A[1] + B[1])
        return M("점 A, B의 위치벡터가 %s, %s일 때, 선분 AB를 %d : %d로 내분하는 점 P의 <b>위치벡터</b>는?" % (V(*A), V(*B), m, n), V(*P), [V(*Q), V(B[0] - A[0], B[1] - A[1]), V(*[Fr(m * B[i] - n * A[i], m - n) if m != n else A[i] + B[i] for i in range(2)])],
                 "<span class='vec'>p</span> = (m<span class='vec'>b</span> + n<span class='vec'>a</span>)/(m + n) = <b>%s</b>" % V(*P))
    return mk


def _vc(p, q):
    a = ("" if p == 1 else ("−" if p == -1 else neg(p))) + "<span class='vec'>a</span>"
    b = ("" if abs(q) == 1 else neg(abs(q))) + "<span class='vec'>b</span>"
    return "%s %s %s" % (a, "+" if q > 0 else "−", b)


# ------------------------------------------------------------------ 벡터의 내적
def d_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "comp":
            a = (nz(-6, 6), R.randint(-6, 6))
            b = (R.randint(-6, 6), nz(-6, 6))
            v = a[0] * b[0] + a[1] * b[1]
            return N("<span class='vec'>a</span> = %s, <span class='vec'>b</span> = %s일 때 <b><span class='vec'>a</span> · <span class='vec'>b</span></b>의 값은?" % (V(*a), V(*b)), v,
                     [a[0] * b[1] + a[1] * b[0], a[0] * b[0] - a[1] * b[1], v + 1, a[0] + b[0] + a[1] + b[1]],
                     "성분끼리 곱해서 더해요: %d × %s + %d × %s = <b>%d</b>" % (a[0], par(b[0]), a[1], par(b[1]), v))
        if how == "angle":
            A, B = R.randint(2, 6), R.randint(2, 6)
            ang, cs = R.choice([(60, Fr(1, 2)), (120, Fr(-1, 2)), (90, Fr(0)), (0, Fr(1)), (180, Fr(-1))])
            v = A * B * cs
            return N("|<span class='vec'>a</span>| = %d, |<span class='vec'>b</span>| = %d이고 두 벡터가 이루는 각의 크기가 %d°일 때 <b><span class='vec'>a</span> · <span class='vec'>b</span></b>의 값은?" % (A, B, ang), v,
                     [A * B, -v if v else A + B, A * B * (1 - cs) if A * B * (1 - cs) != v else A + B + 1, Fr(A * B, 2) if v != Fr(A * B, 2) else A * B * 2],
                     "<span class='vec'>a</span> · <span class='vec'>b</span> = |<span class='vec'>a</span>||<span class='vec'>b</span>| cos θ = %d × %d × %s = <b>%s</b>" % (A, B, neg(cs), neg(v)))
        if how == "perp":
            p, q = nz(-5, 5), nz(-5, 5)
            r_ = nz(-5, 5)
            # (p, q) · (k, r) = 0 → k = −qr/p
            k = Fr(-q * r_, p)
            if k.denominator != 1:
                return None
            return N("두 벡터 (%d, %d), (k, %d)가 서로 <b>수직</b>일 때 k의 값은?" % (p, q, r_), k, [-k, Fr(p * r_, q), Fr(q * r_, p) if Fr(q * r_, p) != -k else k + 1, k + 1],
                     "수직이면 내적이 0이에요: %dk + %s × %s = 0. k = <b>%s</b>" % (p, par(q), par(r_), neg(k)))
        if how == "cos":
            a = (R.randint(-3, 4), R.randint(-3, 4))
            b = (R.randint(-3, 4), R.randint(-3, 4))
            if a == (0, 0) or b == (0, 0) or a[0] * b[1] == a[1] * b[0]:
                return None
            dot = a[0] * b[0] + a[1] * b[1]
            na2, nb2 = a[0] ** 2 + a[1] ** 2, b[0] ** 2 + b[1] ** 2
            m = na2 * nb2
            ok = _cosstr(dot, m)
            alt = [_cosstr(-dot, m) if dot else "1", _cosstr(dot, na2 + nb2) if dot else "1/2", neg(dot) if dot not in (0, 1) else "−1", "1" if ok != "1" else "0", "1/2"]
            return M("두 벡터 <span class='vec'>a</span> = %s, <span class='vec'>b</span> = %s가 이루는 각의 크기를 θ라 할 때 <b>cos θ</b>의 값은?" % (V(*a), V(*b)), ok,
                     alt,
                     "cos θ = (<span class='vec'>a</span> · <span class='vec'>b</span>) ÷ (|<span class='vec'>a</span>||<span class='vec'>b</span>|) = %d ÷ √(%d × %d) = <b>%s</b>" % (dot, na2, nb2, ok))
        # |a + b| 구하기
        A, B = R.randint(1, 5), R.randint(1, 5)
        dot = R.choice([-2, -1, 0, 1, 2, 3]) * R.choice([1, 2])
        if abs(dot) > A * B:
            return None
        sgn = R.choice(["+", "−"])
        s2 = A * A + B * B + (2 * dot if sgn == "+" else -2 * dot)
        if s2 <= 0:
            return None
        ok = sq(s2)
        return M("|<span class='vec'>a</span>| = %d, |<span class='vec'>b</span>| = %d, <span class='vec'>a</span> · <span class='vec'>b</span> = %s일 때 <b>|<span class='vec'>a</span> %s <span class='vec'>b</span>|</b>의 값은?" % (A, B, neg(dot), sgn), ok,
                 [sq(A * A + B * B), neg(A + B), sq(A * A + B * B - (2 * dot if sgn == "+" else -2 * dot)) if A * A + B * B - (2 * dot if sgn == "+" else -2 * dot) > 0 else neg(abs(A - B) + 1), sq(s2 + 1)],
                 "|<span class='vec'>a</span> %s <span class='vec'>b</span>|² = |<span class='vec'>a</span>|² %s 2<span class='vec'>a</span> · <span class='vec'>b</span> + |<span class='vec'>b</span>|² = %d. 따라서 <b>%s</b>" % (sgn, sgn, s2, ok))
    return mk


# ------------------------------------------------------------------ 직선과 원의 벡터방정식
def q_main(kinds):
    def mk():
        how = R.choice(kinds)
        if how == "dir":
            A = (R.randint(-5, 5), R.randint(-5, 5))
            u = (nz(-4, 4), nz(-4, 4))
            ok = "(x %s %d)/%s = (y %s %d)/%s" % ("−" if A[0] >= 0 else "+", abs(A[0]), par(u[0]), "−" if A[1] >= 0 else "+", abs(A[1]), par(u[1]))
            w = ["(x %s %d)/%s = (y %s %d)/%s" % ("+" if A[0] >= 0 else "−", abs(A[0]), par(u[0]), "+" if A[1] >= 0 else "−", abs(A[1]), par(u[1])),
                 "(x %s %d)/%s = (y %s %d)/%s" % ("−" if A[0] >= 0 else "+", abs(A[0]), par(u[1]), "−" if A[1] >= 0 else "+", abs(A[1]), par(u[0])),
                 "(x %s %d)/%s = (y %s %d)/%s" % ("−" if u[0] >= 0 else "+", abs(u[0]), par(A[0]) if A[0] else "1", "−" if u[1] >= 0 else "+", abs(u[1]), par(A[1]) if A[1] else "1")]
            if u[0] == u[1]:
                return None
            return M("점 A%s를 지나고 방향벡터가 <span class='vec'>u</span> = %s인 직선의 방정식은?" % (V(*A), V(*u)), ok, w,
                     "방향벡터 (u₁, u₂), 점 (x₁, y₁)이면 (x − x₁)/u₁ = (y − y₁)/u₂예요. <b>%s</b>" % ok)
        if how == "norm":
            A = (R.randint(-5, 5), R.randint(-5, 5))
            n = (nz(-4, 4), nz(-4, 4))
            c = n[0] * A[0] + n[1] * A[1]
            ok = _l2(n[0], n[1], c)
            return M("점 A%s를 지나고 법선벡터가 <span class='vec'>n</span> = %s인 직선의 방정식은?" % (V(*A), V(*n)), ok,
                     [_l2(n[1], n[0], c), _l2(n[0], n[1], -c) if c else _l2(n[0], n[1], 1), _l2(n[0], -n[1], c) if n[1] else _l2(1, n[0], c), _l2(-n[1], n[0], -n[1] * A[0] + n[0] * A[1])],
                     "<span class='vec'>n</span> · (<span class='vec'>p</span> − <span class='vec'>a</span>) = 0: %d(x %s) + %d(y %s) = 0. 정리하면 <b>%s</b>" % (n[0], _s(-A[0]), n[1], _s(-A[1]), ok))
        if how == "circle":
            C = (R.randint(-5, 5), R.randint(-5, 5))
            r = R.randint(1, 7)
            ok = "%s + %s = %d" % (sq_of("x", C[0]), sq_of("y", C[1]), r * r)
            return M("중심의 위치벡터가 <span class='vec'>c</span> = %s이고 |<span class='vec'>p</span> − <span class='vec'>c</span>| = %d를 만족시키는 점 P가 나타내는 도형의 방정식은?" % (V(*C), r), ok,
                     ["%s + %s = %d" % (sq_of("x", -C[0]), sq_of("y", -C[1]), r * r), "%s + %s = %d" % (sq_of("x", C[0]), sq_of("y", C[1]), r), "%s + %s = %d" % (sq_of("x", C[1]), sq_of("y", C[0]), r * r) if C[0] != C[1] else "%s + %s = %d" % (sq_of("x", C[0]), sq_of("y", C[1]), 2 * r)],
                     "점 P에서 중심까지의 거리가 %d로 일정하므로 원이에요. <b>%s</b>" % (r, ok))
        if how == "angle":
            rows = [((1, 0), (1, 1), "45°"), ((1, 1), (1, -1), "90°"), ((1, 0), (1, 3 ** 0.5), None), ((1, 2), (2, -1), "90°"), ((3, 4), (4, -3), "90°"), ((1, 1), (0, 1), "45°"),
                    ((2, 0), (1, 1), "45°"), ((1, 3), (3, -1), "90°"), ((1, 1), (2, 0), "45°"), ((1, -1), (1, 0), "45°"), ((0, 2), (3, 3), "45°"), ((2, 1), (-1, 2), "90°"),
                    ((1, 2), (3, 1), "45°"), ((2, 1), (1, 3), "45°"), ((4, 3), (1, 7), "45°"), ((1, 0), (0, 3), "90°"), ((2, 3), (3, -2), "90°")]
            u, v, ok = R.choice(rows)
            if ok is None:
                return None
            return M("방향벡터가 각각 %s, %s인 두 직선이 이루는 각의 크기는? (0° ≤ θ ≤ 90°)" % (V(*u), V(*v)), ok, [x for x in ["30°", "45°", "60°", "90°"] if x != ok],
                     "cos θ = |<span class='vec'>u</span> · <span class='vec'>v</span>| ÷ (|<span class='vec'>u</span>||<span class='vec'>v</span>|)로 구해요. <b>%s</b>" % ok)
        # 두 점을 지나는 직선
        A = (R.randint(-5, 5), R.randint(-5, 5))
        B = (A[0] + nz(-4, 4), A[1] + nz(-4, 4))
        u = (B[0] - A[0], B[1] - A[1])
        if u[0] == u[1]:
            return None
        ok = V(*u)
        return M("두 점 A%s, B%s를 지나는 직선의 방향벡터로 알맞은 것은?" % (V(*A), V(*B)), ok, [V(A[0] + B[0], A[1] + B[1]), V(u[1], u[0]), V(-u[1], u[0])],
                 "방향벡터는 <span class='vec'>AB</span> = (B − A) = <b>%s</b>예요(그 실수배도 방향벡터예요)." % ok)
    return mk


def _cosstr(dot, m):
    """dot/√m → 분수, 또는 k√r/d"""
    if dot == 0:
        return "0"
    r_ = math.isqrt(m)
    if r_ * r_ == m:
        return neg(Fr(dot, r_))
    sgrt, rad = 1, m
    k = 2
    while k * k <= rad:
        while rad % (k * k) == 0:
            sgrt *= k
            rad //= k * k
        k += 1
    f = Fr(dot, sgrt * rad)
    num_ = abs(f.numerator)
    s = ("" if num_ == 1 else str(num_)) + "√%d" % rad
    s = s if f.denominator == 1 else "%s/%d" % (s, f.denominator)
    return ("−" if f < 0 else "") + s


def _l2(a, b, c):
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(int(c))) or 1
    if a < 0 or (a == 0 and b < 0):
        g = -g
    a, b, c = a // g, b // g, Fr(c) / g
    s = ("" if a == 1 else ("−" if a == -1 else neg(a))) + "x"
    s += " %s %sy" % ("+" if b > 0 else "−", "" if abs(b) == 1 else abs(b))
    return "%s = %s" % (s, neg(c))


import re as _re


def _fix(mk):
    def g():
        it = mk()
        if not it:
            return it
        f = lambda t: _re.sub(r"\+ −(?=\d)", "− ", _re.sub(r"(?<![\w])-(?=\d)", "−", t)).replace("− −", "+ ")
        it["q"], it["e"] = f(it["q"]), f(it["e"])
        it["c"] = [f(c) for c in it["c"]]
        h = lambda t: _re.sub(r"/1(?= [+−=])", "", _re.sub(r"(?<![\d.,/])1(?=[xy](?![a-z₁²]))", "", t))
        it["q"], it["e"] = h(it["q"]), h(it["e"])
        it["c"] = [h(c) for c in it["c"]]
        if len(set(it["c"])) < 4:
            return None
        return it
    return g


def build(which):
    U = {}
    U["para"] = ("parabolas", 1, "[12기하01-01]", "포물선의 뜻과 표준형을 이해하고, 포물선의 방정식을 구할 수 있다.",
                 "포물선", "포물선",
                 "고등학교 기하 포물선 문제: 포물선 y² = 4px, x² = 4py의 초점과 준선, 포물선의 방정식 구하기, 평행이동한 포물선의 꼭짓점과 초점, 포물선의 정의를 이용한 거리까지 100문제와 정답·해설.",
                 "y² = 4px: 초점 (p, 0), 준선 x = −p", "포물선 위의 점은 초점과 준선에서 같은 거리에 있어요.",
                 ["평면 위의 한 점 F(초점)와 이 점을 지나지 않는 직선 l(준선)에 이르는 거리가 같은 점들의 집합이 포물선이에요.",
                  "y² = 4px의 초점은 (p, 0), 준선은 x = −p이고, x² = 4py의 초점은 (0, p), 준선은 y = −p예요.",
                  "(y − b)² = 4p(x − a)는 y² = 4px를 x축으로 a, y축으로 b만큼 평행이동한 것이에요. 꼭짓점 (a, b), 초점 (a + p, b)"],
                 [("y² = 12x의 초점", ["12 = 4 × 3", "p = 3"], "(3, 0)"), ("y² = 8x 위의 점 (2, 4)에서 초점까지의 거리", ["준선 x = −2", "2 − (−2)"], "4")],
                 [("y² = 12x의 초점을 (12, 0)으로 둔다", "4p = 12에서 p = 3이에요."), ("준선을 x = p로 쓴다", "준선은 x = −p예요."), ("x² = 4py를 x축 방향의 포물선으로 본다", "y축을 축으로 하는 포물선이에요.")],
                 [("포물선의 축이란?", "포물선이 대칭인 직선이에요. y² = 4px의 축은 x축이에요."), ("p가 음수이면?", "포물선이 반대 방향(왼쪽 또는 아래쪽)으로 열려요.")],
                 [("초점과 준선", [(p_main(("focus",)), 20)]), ("포물선의 방정식", [(p_main(("eq",)), 20)]), ("평행이동한 포물선", [(p_main(("shift",)), 20)]),
                  ("포물선의 정의와 거리", [(p_main(("def",)), 20)]), ("섞어서 연습", [(p_main(("focus", "eq", "shift")), 20)])], 83701)
    U["ellip"] = ("ellipses", 2, "[12기하01-02]", "타원의 뜻과 표준형을 이해하고, 타원의 방정식을 구할 수 있다.",
                  "타원", "타원",
                  "고등학교 기하 타원 문제: 타원 x²/a² + y²/b² = 1의 초점, 장축과 단축의 길이, 두 초점까지의 거리의 합, 조건으로 타원의 방정식 구하기까지 100문제와 정답·해설.",
                  "타원: c² = a² − b²", "두 초점까지의 거리의 합은 장축의 길이 2a예요.",
                  ["평면 위의 두 점 F, F′(초점)으로부터의 거리의 합이 일정한 점들의 집합이 타원이에요.",
                   "x²/a² + y²/b² = 1 (a &gt; b &gt; 0)의 초점은 (±c, 0)이고 c² = a² − b²예요. 장축의 길이 2a, 단축의 길이 2b예요.",
                   "y² 아래의 수가 더 크면 장축이 y축 위에 있고 초점은 (0, ±c)예요."],
                  [("x²/25 + y²/9 = 1의 초점", ["c² = 25 − 9 = 16"], "(±4, 0)"), ("초점 (±3, 0), 장축의 길이 10", ["a = 5", "b² = 25 − 9 = 16"], "x²/25 + y²/16 = 1")],
                  [("타원에서 c² = a² + b²로 쓴다", "타원은 c² = a² − b², 쌍곡선이 c² = a² + b²예요."), ("장축의 길이를 a로 쓴다", "2a예요."), ("어느 축이 장축인지 보지 않는다", "분모가 큰 쪽이 장축이에요.")],
                  [("원은 타원인가요?", "두 초점이 겹쳐 a = b인 특별한 경우로 볼 수 있어요."), ("타원의 꼭짓점은?", "x²/a² + y²/b² = 1이면 (±a, 0), (0, ±b)예요.")],
                  [("타원의 초점", [(e_main(("focus",)), 20)]), ("장축과 단축", [(e_main(("axis",)), 20)]), ("타원의 정의", [(e_main(("sum",)), 12), (e_main(("axis",)), 8)]),
                   ("타원의 방정식 구하기", [(e_main(("eq",)), 20)]), ("섞어서 연습", [(e_main(("focus", "eq")), 20)])], 83702)
    U["hyper"] = ("hyperbolas", 3, "[12기하01-03]", "쌍곡선의 뜻과 표준형을 이해하고, 쌍곡선의 방정식을 구할 수 있다.",
                  "쌍곡선", "쌍곡선",
                  "고등학교 기하 쌍곡선 문제: 쌍곡선 x²/a² − y²/b² = 1의 초점, 점근선, 두 초점까지의 거리의 차, 조건으로 쌍곡선의 방정식 구하기까지 100문제와 정답·해설.",
                  "쌍곡선: c² = a² + b²", "점근선은 y = ±(b/a)x예요.",
                  ["평면 위의 두 점 F, F′(초점)으로부터의 거리의 차가 일정한 점들의 집합이 쌍곡선이에요.",
                   "x²/a² − y²/b² = 1의 초점은 (±c, 0)이고 c² = a² + b²예요. 주축의 길이는 2a예요.",
                   "쌍곡선은 점근선 y = ±(b/a)x에 한없이 가까워져요."],
                  [("x²/9 − y²/16 = 1의 초점", ["c² = 9 + 16 = 25"], "(±5, 0)"), ("x²/9 − y²/16 = 1의 점근선", ["b/a = 4/3"], "y = ±(4/3)x")],
                  [("쌍곡선에서 c² = a² − b²로 쓴다", "쌍곡선은 c² = a² + b²예요."), ("점근선의 기울기를 a/b로 쓴다", "b/a예요."), ("거리의 차를 2c로 쓴다", "주축의 길이 2a예요.")],
                  [("점근선은 곡선과 만나나요?", "쌍곡선과 그 점근선은 만나지 않아요."), ("y²/a² − x²/b² = 1은?", "주축이 y축 위에 있고 초점이 (0, ±c)인 쌍곡선이에요.")],
                  [("쌍곡선의 초점", [(h_main(("focus",)), 20)]), ("점근선", [(h_main(("asym",)), 20)]), ("쌍곡선의 정의", [(h_main(("diff",)), 12), (h_main(("asym",)), 8)]),
                   ("쌍곡선의 방정식 구하기", [(h_main(("eq",)), 20)]), ("섞어서 연습", [(h_main(("focus", "eq", "asym")), 20)])], 83703)
    U["tang"] = ("tangents-to-conic-sections", 4, "[12기하01-04]", "이차곡선과 직선의 위치 관계를 이해하고, 이차곡선의 접선의 방정식을 구할 수 있다.",
                 "이차곡선의 접선", "이차곡선의 접선",
                 "고등학교 기하 이차곡선의 접선 문제: 포물선·타원·쌍곡선 위의 점에서의 접선의 방정식, 기울기가 주어진 타원의 접선까지 100문제와 정답·해설.",
                 "접점 (x₁, y₁): x²은 x₁x, y²은 y₁y로", "기울기 m인 타원의 접선: y = mx ± √(a²m² + b²)",
                 ["곡선 위의 점 (x₁, y₁)에서의 접선은 x² → x₁x, y² → y₁y, x → (x + x₁)/2, y → (y + y₁)/2로 바꾸어 구해요.",
                  "포물선 y² = 4px: y₁y = 2p(x + x₁), 타원 x²/a² + y²/b² = 1: x₁x/a² + y₁y/b² = 1, 쌍곡선: x₁x/a² − y₁y/b² = 1",
                  "타원 x²/a² + y²/b² = 1에 접하고 기울기가 m인 직선은 y = mx ± √(a²m² + b²)예요."],
                 [("y² = 4x 위의 점 (1, 2)", ["2y = 2(x + 1)"], "y = x + 1"), ("x²/4 + y² = 1, 기울기 1", ["√(4 × 1 + 1)"], "y = x ± √5")],
                 [("y² = 4px의 접선을 y₁y = 4p(x + x₁)로 쓴다", "2p(x + x₁)예요."), ("쌍곡선의 접선에서 부호를 +로 쓴다", "x₁x/a² − y₁y/b² = 1이에요."), ("±를 빠뜨린다", "기울기가 m인 접선은 2개예요.")],
                 [("판별식으로도 접선을 구할 수 있나요?", "직선을 곡선에 대입한 이차방정식의 판별식이 0이 되도록 하면 돼요."), ("접선은 왜 2개인가요?", "타원은 볼록한 닫힌 곡선이라 같은 기울기의 접선이 양쪽에 하나씩 있어요.")],
                 [("포물선의 접선", [(t_main(("para",)), 20)]), ("타원 위의 점에서의 접선", [(t_main(("ellip",)), 20)]), ("기울기가 주어진 접선", [(t_main(("slope",)), 20)]),
                  ("쌍곡선의 접선", [(t_main(("hyp",)), 20)]), ("섞어서 연습", [(t_main(("para", "ellip", "hyp")), 20)])], 83704)
    U["space"] = ("lines-and-planes-in-space", 5, "[12기하02-01] [12기하02-02] [12기하02-03]", "직선과 직선, 직선과 평면, 평면과 평면의 위치 관계를 이해한다. 삼수선의 정리를 이해하고, 이를 활용할 수 있다. 정사영의 뜻을 알고, 이를 구할 수 있다.",
                  "직선과 평면, 삼수선의 정리, 정사영", "공간도형",
                  "고등학교 기하 공간도형 문제: 정육면체에서 두 직선의 위치 관계(평행·한 점에서 만남·꼬인 위치), 직선과 평면의 위치 관계, 삼수선의 정리, 정사영의 길이와 넓이, 직선과 평면이 이루는 각까지 100문제와 정답·해설.",
                  "정사영의 길이 = l cos θ", "정사영의 넓이 = S cos θ",
                  ["공간의 두 직선은 한 점에서 만나거나, 평행하거나, 꼬인 위치에 있어요. 꼬인 위치는 한 평면 위에 있지 않은 경우예요.",
                   "<b>삼수선의 정리</b>: PA ⊥ α, AH ⊥ l이면 PH ⊥ l이에요. 그러면 PH = √(PA² + AH²)예요.",
                   "길이가 l인 선분이 평면과 이루는 각이 θ이면 정사영의 길이는 l cos θ, 넓이가 S인 도형의 정사영의 넓이는 S cos θ예요."],
                  [("PA = 3, AH = 4일 때 PH", ["PH = √(9 + 16)"], "5"), ("길이 8, 각 60°의 정사영", ["8 × cos 60°"], "4")],
                  [("꼬인 위치를 평행으로 본다", "평행한 두 직선은 한 평면 위에 있어요."), ("정사영에서 sin을 쓴다", "cos θ를 곱해요."), ("PH를 PA + AH로 구한다", "직각삼각형이므로 피타고라스 정리를 써요.")],
                  [("정사영이란?", "도형의 각 점에서 평면에 내린 수선의 발이 만드는 도형이에요."), ("두 평면이 이루는 각은?", "교선에 수직인 두 직선이 이루는 각으로 재요.")],
                  [("두 직선의 위치 관계", [(s_main(("pos",)), 12), (s_main(("plane",)), 8)]), ("삼수선의 정리", [(s_main(("three",)), 20)]), ("정사영", [(s_main(("proj",)), 20)]),
                   ("직선과 평면이 이루는 각", [(s_main(("angle",)), 20)]), ("섞어서 연습", [(s_main(("three", "proj", "angle")), 20)])], 83705)
    U["coord"] = ("coordinates-in-space", 6, "[12기하02-04] [12기하02-05] [12기하02-06]", "좌표공간에서 점의 좌표를 구할 수 있다. 좌표공간에서 두 점 사이의 거리와 선분의 내분점, 외분점의 좌표를 구할 수 있다. 구의 방정식을 구할 수 있다.",
                  "공간좌표와 구의 방정식", "공간좌표",
                  "고등학교 기하 공간좌표 문제: 좌표공간의 두 점 사이의 거리, 선분의 내분점과 외분점, 무게중심, 좌표평면과 원점에 대한 대칭점, 구의 방정식의 중심과 반지름까지 100문제와 정답·해설.",
                  "AB = √(Δx² + Δy² + Δz²)", "구: (x − a)² + (y − b)² + (z − c)² = r²",
                  ["두 점 A(x₁, y₁, z₁), B(x₂, y₂, z₂) 사이의 거리는 √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)예요.",
                   "선분 AB를 m : n으로 내분하는 점은 ((mx₂ + nx₁)/(m + n), …), 외분하는 점은 ((mx₂ − nx₁)/(m − n), …)예요.",
                   "xy평면에 대한 대칭점은 z좌표의 부호를 바꿔요. 구 x² + y² + z² + Ax + By + Cz + D = 0은 완전제곱식으로 고쳐 중심과 반지름을 구해요."],
                  [("A(1, 2, 3), B(3, 4, 4)", ["√(4 + 4 + 1)"], "3"), ("x² + y² + z² − 2x + 4z − 4 = 0", ["(x − 1)² + y² + (z + 2)² = 9"], "중심 (1, 0, −2), 반지름 3")],
                  [("외분점에 내분점의 식을 쓴다", "분모가 m − n이에요."), ("xy평면 대칭에서 x좌표를 바꾼다", "z좌표의 부호를 바꿔요."), ("구의 중심의 부호를 그대로 쓴다", "−2x는 (x − 1)²에서 나왔으니 중심은 1이에요.")],
                  [("좌표공간의 좌표축은?", "서로 수직인 x축, y축, z축이에요."), ("무게중심은?", "세 꼭짓점의 각 좌표의 평균이에요.")],
                  [("두 점 사이의 거리", [(c_main(("dist",)), 20)]), ("내분점과 외분점", [(c_main(("div",)), 20)]), ("대칭점과 무게중심", [(c_main(("sym",)), 12), (c_main(("centroid",)), 8)]),
                   ("구의 방정식", [(c_main(("sphere",)), 20)]), ("섞어서 연습", [(c_main(("dist", "div", "sphere")), 20)])], 83706)
    U["vec"] = ("vector-operations", 7, "[12기하03-01] [12기하03-02] [12기하03-03]", "벡터의 뜻을 안다. 벡터의 덧셈, 뺄셈, 실수배를 할 수 있다. 위치벡터의 뜻을 알고, 평면벡터와 좌표의 대응을 이해한다.",
                 "벡터의 연산과 성분", "벡터의 연산",
                 "고등학교 기하 벡터 문제: 성분으로 나타낸 벡터의 덧셈·뺄셈·실수배, 벡터의 크기, 평행한 두 벡터, 단위벡터, 내분점의 위치벡터까지 100문제와 정답·해설.",
                 "|(a₁, a₂)| = √(a₁² + a₂²)", "평행하면 한 벡터가 다른 벡터의 실수배예요.",
                 ["크기와 방향을 함께 가진 양이 벡터예요. 평면벡터는 성분 (a₁, a₂)로 나타낼 수 있어요.",
                  "덧셈·뺄셈·실수배는 성분끼리 계산해요. 크기는 |<span class='vec'>a</span>| = √(a₁² + a₂²)예요.",
                  "<span class='vec'>AB</span> = (B의 좌표) − (A의 좌표)이고, 선분 AB를 m : n으로 내분하는 점의 위치벡터는 (m<span class='vec'>b</span> + n<span class='vec'>a</span>)/(m + n)이에요."],
                 [("a = (2, 1), b = (−1, 3)일 때 2a − b", ["(4, 2) − (−1, 3)"], "(5, −1)"), ("(2, 3)과 (k, 6)이 평행", ["(k, 6) = 2(2, 3)"], "k = 4")],
                 [("<span class='vec'>AB</span>를 A − B로 계산한다", "(종점) − (시점)이에요."), ("크기를 |a₁| + |a₂|로 구한다", "√(a₁² + a₂²)예요."), ("평행 조건에 내적 0을 쓴다", "내적이 0이면 수직이에요.")],
                 [("영벡터란?", "크기가 0인 벡터예요. 방향은 생각하지 않아요."), ("단위벡터는?", "크기가 1인 벡터예요. <span class='vec'>a</span>/|<span class='vec'>a</span>|로 만들어요.")],
                 [("벡터의 덧셈과 실수배", [(v_main(("comb",)), 20)]), ("벡터의 크기", [(v_main(("norm",)), 20)]), ("평행한 벡터", [(v_main(("par",)), 20)]),
                  ("단위벡터", [(v_main(("unit",)), 12), (v_main(("pos",)), 8)]), ("위치벡터", [(v_main(("pos",)), 12), (v_main(("comb", "norm")), 8)])], 83707)
    U["dot"] = ("dot-product", 8, "[12기하03-04] [12기하03-05]", "두 평면벡터의 내적의 뜻을 알고, 이를 구할 수 있다. 내적을 이용하여 두 벡터가 이루는 각의 크기와 수직 조건을 구할 수 있다.",
                 "벡터의 내적", "벡터의 내적",
                 "고등학교 기하 벡터의 내적 문제: 성분으로 내적 구하기, |a||b| cos θ로 내적 구하기, 두 벡터가 수직일 조건, 두 벡터가 이루는 각의 코사인, |a + b|의 크기까지 100문제와 정답·해설.",
                 "a · b = a₁b₁ + a₂b₂", "수직 ⇔ 내적이 0",
                 ["두 벡터 <span class='vec'>a</span>, <span class='vec'>b</span>가 이루는 각이 θ이면 <span class='vec'>a</span> · <span class='vec'>b</span> = |<span class='vec'>a</span>||<span class='vec'>b</span>| cos θ예요. 내적은 벡터가 아니라 수예요.",
                  "성분이면 <span class='vec'>a</span> · <span class='vec'>b</span> = a₁b₁ + a₂b₂예요.",
                  "두 벡터가 수직이면 내적이 0이고, |<span class='vec'>a</span> + <span class='vec'>b</span>|² = |<span class='vec'>a</span>|² + 2<span class='vec'>a</span> · <span class='vec'>b</span> + |<span class='vec'>b</span>|²예요."],
                 [("(2, 3) · (4, −1)", ["8 − 3"], "5"), ("|a| = 3, |b| = 4, 60°", ["3 × 4 × 1/2"], "6")],
                 [("내적을 (a₁b₁, a₂b₂)로 쓴다", "곱해서 더한 수 a₁b₁ + a₂b₂예요."), ("120°에서 cos을 1/2로 쓴다", "cos 120° = −1/2예요."), ("|a + b| = |a| + |b|로 쓴다", "제곱해서 내적으로 전개해요.")],
                 [("내적이 음수이면?", "두 벡터가 이루는 각이 둔각이에요."), ("a · a는?", "|<span class='vec'>a</span>|²예요.")],
                 [("성분으로 내적 구하기", [(d_main(("comp",)), 20)]), ("크기와 각으로 내적 구하기", [(d_main(("angle",)), 20)]), ("수직 조건", [(d_main(("perp",)), 20)]),
                  ("두 벡터가 이루는 각", [(d_main(("cos",)), 10), (d_main(("comp",)), 10)]), ("벡터의 크기", [(d_main(("size",)), 20)])], 83708)
    U["veq"] = ("vector-equations-of-lines-and-circles", 9, "[12기하03-06]", "좌표평면에서 벡터를 이용하여 직선과 원의 방정식을 구할 수 있다.",
                 "직선과 원의 벡터방정식", "직선과 원의 방정식",
                 "고등학교 기하 벡터방정식 문제: 방향벡터가 주어진 직선의 방정식, 법선벡터가 주어진 직선의 방정식, 두 점을 지나는 직선의 방향벡터, 두 직선이 이루는 각, 벡터로 나타낸 원의 방정식까지 100문제와 정답·해설.",
                 "(x − x₁)/u₁ = (y − y₁)/u₂", "법선벡터 (a, b)이면 a(x − x₁) + b(y − y₁) = 0",
                 ["점 A를 지나고 방향벡터가 <span class='vec'>u</span>인 직선은 <span class='vec'>p</span> = <span class='vec'>a</span> + t<span class='vec'>u</span>, 즉 (x − x₁)/u₁ = (y − y₁)/u₂예요.",
                  "점 A를 지나고 법선벡터가 <span class='vec'>n</span>인 직선은 <span class='vec'>n</span> · (<span class='vec'>p</span> − <span class='vec'>a</span>) = 0이에요.",
                  "|<span class='vec'>p</span> − <span class='vec'>c</span>| = r은 중심 C, 반지름 r인 원이에요. 두 직선이 이루는 각은 방향벡터의 내적으로 구해요."],
                 [("A(1, 2), u = (3, 4)", ["(x − 1)/3 = (y − 2)/4"], "(x − 1)/3 = (y − 2)/4"), ("A(1, 2), n = (3, 4)", ["3(x − 1) + 4(y − 2) = 0"], "3x + 4y = 11")],
                 [("방향벡터와 법선벡터를 바꾼다", "방향벡터는 직선과 평행, 법선벡터는 직선과 수직이에요."), ("점의 좌표의 부호를 그대로 쓴다", "x − x₁에서 x₁이 −2이면 x + 2예요."), ("두 직선이 이루는 각을 둔각으로 답한다", "0° ≤ θ ≤ 90°로 잡아요(절댓값).")],
                 [("방향벡터는 하나인가요?", "아니요. 실수배한 벡터도 모두 방향벡터예요."), ("법선벡터로 직선의 기울기를 알 수 있나요?", "법선벡터 (a, b)이면 직선은 ax + by + c = 0 꼴이에요.")],
                 [("방향벡터와 직선", [(q_main(("dir",)), 20)]), ("법선벡터와 직선", [(q_main(("norm",)), 20)]), ("두 점을 지나는 직선", [(q_main(("two",)), 20)]),
                  ("원의 벡터방정식", [(q_main(("circle",)), 20)]), ("두 직선이 이루는 각", [(q_main(("angle",)), 8), (q_main(("dir", "norm")), 12)])], 83709)
    t = U[which]
    slug, sort, code, std, title, short, meta, kb, ks, think, ex_, mist, faq, spec, seed = t
    spec = [(n_, [(_fix(m), k) for m, k in parts]) for n_, parts in spec]
    return unit(G, slug, sort, code, std, title, short, meta, kb, ks, think, ex_, mist, faq, spec, seed)


if __name__ == "__main__":
    import sys
    for k in sys.argv[1:] or ["para", "ellip", "hyper", "tang", "space", "coord", "vec", "dot", "veq"]:
        build(k)
