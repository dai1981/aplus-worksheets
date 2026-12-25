# -*- coding: utf-8 -*-
"""Own question makers for India Class 8 (Ganita Prakash Parts 1 and 2): number pyramids, calendar grids, digit tricks, line graphs,
fair-share means, spreadsheets, maps, longer ratios, pie charts, doubling squares, shortest paths on boxes, block plans, GST,
digital roots, sums of odd numbers, triangles between parallels, slips in expansions, similar rectangles."""
import re
from math import gcd, isqrt
from in_common import T as _T, QN, num, comma, inr, MINUS, fr
from ws_common import svg_wrap, fig

NM = "Asha Bilal Chitra Dev Farida Gopal Hema Irfan Jaya Kiran Lata Manoj".split()


def T(q, a, w, e):
    """like in_common.T, but double wrong answers are taken out first (None if fewer than three are left)"""
    w = [x for x in dict.fromkeys(w) if x != a]
    return _T(q, a, w, e) if len(w) >= 3 else None


def swap(f, pairs=(), drop=()):
    """use a maker with some words replaced, and without the questions that match one of the patterns in drop"""
    def g(r):
        it = f(r)
        if not it or any(re.search(d, it["q"]) for d in drop): return None
        for a, b in pairs: it["q"] = it["q"].replace(a, b); it["e"] = it["e"].replace(a, b)
        return it
    g.__name__ = f.__name__; return g


SHOP = [("a pair of runners", "a pair of chappals"), ("pair of runners", "pair of chappals"), ("a gym membership", "a library membership"), ("gym membership", "library membership"),
        ("a skateboard", "a carrom board"), ("skateboard", "carrom board"), ("a pair of jeans", "a kurta"), ("a hoodie", "a kurta")]


# ---------- algebra play ----------
def _pyr(rows):
    o = []; H = len(rows)
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            x = 150 - len(row) * 38 + j * 76; y = 8 + i * 40
            o.append("<rect x='%d' y='%d' width='76' height='40' fill='%s' stroke='#333' stroke-width='1.6'/><text x='%d' y='%d' font-size='17' text-anchor='middle' fill='#222'>%s</text>" % (x, y, "#fdf1d8" if v == "?" else "#eef6f1", x + 38, y + 26, v))
    return fig(svg_wrap(300, 16 + 40 * H, "".join(o), "number pyramid"))


def pyramid(r):
    k = r.randrange(4); a, b, c = (r.randint(2, 15) for _ in range(3)); R = "In this pyramid each brick is the sum of the two bricks below it. "
    m = [a + b, b + c]; t = sum(m)
    if k == 0: return QN(_pyr([["?"], ["", ""], [a, b, c]]) + R + "What is the top brick?", t, [a + b + c, t + b, t - 1, t + 2], "Second row: %d and %d. The middle brick counts twice: %d + 2 × %d + %d = <b>%d</b>." % (m[0], m[1], a, b, c, t))
    if k == 1: return QN(_pyr([[t], ["", ""], [a, "?", c]]) + R + "Which number is missing?", b, [t - a - c, b + 1, b + 2, abs(a - c) or b + 3], "%d + 2x + %d = %d, so 2x = %d and <b>x = %d</b>." % (a, c, t, t - a - c, b))
    if k == 2: return QN(_pyr([[t], [m[0], ""], ["?", b, ""]]) + R + "Which number stands in place of the question mark?", a, [t - b, t - m[0], m[0] + b, a + 1], "The brick above it is %d, and its neighbour is %d: %d − %d = <b>%d</b>." % (m[0], b, m[0], b, a))
    p, q, s = r.sample("abcmnpxyz", 3)
    p, q, s = sorted((p, q, s)); return T(_pyr([["?"], ["", ""], [p, q, s]]) + R + "Which expression belongs on top?", "%s + 2%s + %s" % (p, q, s), ["%s + %s + %s" % (p, q, s), "2%s + %s + 2%s" % (p, q, s), "2%s + 2%s + 2%s" % (p, q, s)],
             "(%s + %s) + (%s + %s) = <b>%s + 2%s + %s</b>." % (p, q, q, s, p, q, s))


def calgrid(r):
    k = r.randrange(5); d = r.randint(1, 23)
    if k == 0:
        if (d - 1) % 7 == 6: return None
        s = 4 * d + 16; return QN("On a calendar page you mark a 2 by 2 block of dates. The smallest date is %d. What is the sum of the four dates?" % d, s, [4 * d + 4, 4 * d + 14, 4 * d + 18, 4 * d], "The dates are d, d + 1, d + 7 and d + 8. Sum: 4d + 16 = <b>%d</b>." % s)
    if k == 1:
        s = 4 * d + 16; return QN("The four dates in a 2 by 2 block of a calendar add up to %d. Which is the smallest date?" % s, d, [d + 4, s // 4, d + 1, d + 8], "4d + 16 = %d, so 4d = %d and <b>d = %d</b>." % (s, 4 * d, d))
    if k == 2:
        m = r.randint(9, 23); return QN("In a calendar a 3 by 3 block of dates has %d in the middle. What is the sum of all nine dates?" % m, 9 * m, [3 * m, 9 * m + 9, 8 * m, 9 * m - 9], "For every date above the middle there is a partner just as far below it. Sum: 9 × %d = <b>%d</b>." % (m, 9 * m))
    if k == 3:
        n = r.randint(1, 60); w = r.choice([5, 6, 8, 9, 10, 12]); return QN("Numbers are written in rows of %d. The number n = %d has the number n + %d straight below it. What do these two and the next one below add up to?" % (w, n, w), 3 * n + 3 * w, [3 * n + w, 3 * n + 2 * w, 2 * n + 3 * w, 3 * n], "n + (n + %d) + (n + %d) = 3n + %d = <b>%d</b>." % (w, 2 * w, 3 * w, 3 * n + 3 * w))
    m = r.randint(2, 27); s = 3 * m; return QN("Three dates that follow each other add up to %d. What is the middle date?" % s, m, [m - 1, m + 1, s // 2, m + 7], "(d − 1) + d + (d + 1) = 3d, so d = %d ÷ 3 = <b>%d</b>." % (s, m))


def digits(r):
    k = r.randrange(6); a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    if k == 0:
        if a == b: return None
        s = 11 * (a + b); return QN("Take the two-digit number %d%d, turn its digits round and add both numbers. By which number do you divide the sum to get %d, the sum of the digits?" % (a, b, a + b), 11, [9, 10, 99, a + b], "(10a + b) + (10b + a) = 11a + 11b = 11(a + b). Here %d ÷ <b>11</b> = %d." % (s, a + b))
    if k == 1:
        if a <= b: return None
        v = 9 * (a - b); return QN("Without writing it out: what is %d%d − %d%d?" % (a, b, b, a), v, [11 * (a - b), a - b, 9 * (a + b), v + 9], "(10a + b) − (10b + a) = 9(a − b) = 9 × %d = <b>%d</b>." % (a - b, v))
    if k == 2:
        if a <= c: return None
        v = 99 * (a - c); return QN("Without writing it out: what is %d%d%d − %d%d%d?" % (a, b, c, c, b, a), v, [9 * (a - c), 100 * (a - c), 99 * (a + c), v + 99], "The tens cancel. What is left is 99(a − c) = 99 × %d = <b>%d</b>." % (a - c, v))
    if k == 3:
        n = 100 * a + 10 * b + c; return QN("Write %d twice, one after the other: %s. What do you get when you divide this by 7, then by 11 and then by 13?" % (n, comma(n * 1001)), n, [n * 7, n * 10, 1001, n + 1], "Writing a number twice multiplies it by 1,001, and 7 × 11 × 13 = 1,001. So you get <b>%d</b> back." % n)
    if k == 4:
        t = r.choice([("abab", 101, "two-digit"), ("aaa", 37, "one-digit"), ("abcabc", 1001, "three-digit"), ("aa", 11, "one-digit")])
        n = {"abab": 10 * a + b, "aaa": a, "abcabc": 100 * a + 10 * b + c, "aa": a}[t[0]]; m = {"abab": 101, "aaa": 111, "abcabc": 1001, "aa": 11}[t[0]]
        return QN("Which number do you multiply %d by to get %s?" % (n, comma(n * m)), m, [m - 1, 101 if m != 101 else 110, 111 if m != 111 else 110, 11 if m != 11 else 10, 1001 if m != 1001 else 1010], "%d × <b>%s</b> = %s." % (n, comma(m), comma(n * m)))
    n = 10 * a + b; s = a + b; return QN("Take %d and subtract the sum of its digits. What do you get?" % n, 9 * a, [n - a, n - b, 9 * a + b, 9 * b], "10a + b − (a + b) = 9a: always a multiple of 9. Here 9 × %d = <b>%d</b>." % (a, 9 * a))


def bigprod(r):
    d = sorted(r.sample(range(1, 10), 3)); a, b, c = d
    ps = sorted({(10 * x + y) * z for x, y, z in [(a, b, c), (b, a, c), (a, c, b), (c, a, b), (b, c, a), (c, b, a)]})
    k = r.randrange(2); L = "%d, %d and %d" % tuple(r.sample(d, 3))
    if len(ps) < 4: return None
    if k == 0: return QN("Fill □□ × □ with the digits %s, each used once. What is the largest product you can make?" % L, ps[-1], [ps[-2], ps[-3], (10 * c + b) * a], "Put the largest digit alone, because it multiplies both others: %d%d × %d = <b>%d</b>." % (b, a, c, ps[-1]))
    return QN("Fill □□ × □ with the digits %s, each used once. What is the smallest product you can make?" % L, ps[0], [ps[1], ps[2], (10 * a + b) * c], "Put the smallest digit alone: %d%d × %d = <b>%d</b>." % (b, c, a, ps[0]))


def trickback(r):
    k = r.randrange(4); n = r.randint(2, 40); m = r.randint(2, 6); a = r.randint(3, 25); w = r.choice(NM)
    if k == 0:
        v = m * n + a; return QN("%s thinks of a number, multiplies it by %d and adds %d. The result is %d. What was the number?" % (w, m, a, v), n, [v // m, (v + a) // m, v - a, n + 1], "%dx + %d = %d. Take away %d, then divide by %d: <b>%d</b>." % (m, a, v, a, m, n))
    if k == 1:
        v = m * (n + a); return QN("%s thinks of a number, adds %d and multiplies the result by %d. It gives %d. What was the number?" % (w, a, m, v), n, [v // m, (v - a) // m, v // m + a, n + 1], "%d(x + %d) = %d, so x + %d = %d and <b>x = %d</b>." % (m, a, v, a, v // m, n))
    if k == 2:
        mo, da = r.randint(1, 12), r.randint(1, 28); v = 100 * mo + da + 165
        return T("Birthday trick: month × 5, + 6, × 4, + 9, × 5, + day. %s gets %s. On which date is the birthday?" % (w, comma(v)), "day %d of month %d" % (da, mo), ["day %d of month %d" % x for x in {(mo if mo != da else mo + 1, min(12, da) if da != mo else mo), (da, mo % 12 + 1), (min(28, da + 5), mo)}],
                 "The steps give 100 × month + day + 165. %s − 165 = %d, so <b>day %d of month %d</b>." % (comma(v), v - 165, da, mo))
    p = r.randint(2, 6); q = r.randint(1, 9)
    return T("Think of a number x. Multiply by %d, add %d, and subtract the number you began with. Which expression is the result?" % (p, q), "%sx + %d" % ("" if p == 2 else p - 1, q), ["%dx + %d" % (p, q), "%dx + %d" % (p + 1, q), str(p - 1 + q)], "%dx + %d − x = <b>%sx + %d</b>." % (p, q, "" if p == 2 else p - 1, q))


# ---------- data ----------
_LG = [("Temperature on one day (°C)", ["6 am", "9 am", "noon", "3 pm", "6 pm", "9 pm"], 5, "°C", "temperature"), ("Water in a school tank (in 100 litres)", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], 2, "", "amount of water"),
       ("Visitors at a fort", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], 50, "", "number of visitors"), ("Height of a bean plant (cm)", ["wk 1", "wk 2", "wk 3", "wk 4", "wk 5", "wk 6"], 4, " cm", "height"), ("Runs by a team, match by match", ["1", "2", "3", "4", "5", "6"], 20, "", "number of runs")]


def linegraph(r):
    t, L, u, un, wd = r.choice(_LG); v = [r.randint(1, 8) for _ in L]
    if t.startswith("Height"): v = sorted(r.sample(range(1, 9), 6))
    if un == "°C":
        v = [r.randint(2, 4)]
        for d in (r.randint(1, 2), r.randint(1, 2), r.randint(0, 1), -r.randint(1, 2), -r.randint(1, 2)): v.append(min(8, v[-1] + d))
    o = []
    for i in range(9):
        y = 170 - i * 17; o.append("<line x1='40' y1='%d' x2='292' y2='%d' stroke='#ddd'/>" % (y, y))
        if i % 2 == 0: o.append("<text x='35' y='%d' font-size='11' text-anchor='end' fill='#333'>%d</text>" % (y + 4, i * u))
    P = [(58 + i * 44, 170 - x * 17) for i, x in enumerate(v)]
    o.append("<polyline points='%s' fill='none' stroke='#2a78b5' stroke-width='2.6'/>" % " ".join("%d,%d" % p for p in P))
    for (x, y), l in zip(P, L): o.append("<circle cx='%d' cy='%d' r='4.5' fill='#e08a1e'/><text x='%d' y='187' font-size='11' text-anchor='middle' fill='#333'>%s</text>" % (x, y, x, l))
    s = fig(svg_wrap(300, 194, "".join(o), "line graph")) + "The line graph shows: %s. " % (t[0].lower() + t[1:]); k = r.randrange(4); i = r.randrange(5); pre = "match " if t.startswith("Runs") else ""
    if k == 0: return QN(s + "What is the %s at %s%s?" % (wd, pre, L[i]) if un == "°C" else s + "What is the value for %s%s?" % (pre, L[i]), v[i] * u, [v[i + 1] * u, v[i], (v[i] + 1) * u, (v[i] - 1) * u], "Go up from %s%s to the point and then left to the scale: <b>%d</b>." % (pre, L[i], v[i] * u))
    df = [b - a for a, b in zip(v, v[1:])]
    if k == 1:
        g = max(df)
        if g <= 0 or df.count(g) > 1: return None
        j = df.index(g); N = ["%s%s to %s" % (pre, a, b) for a, b in zip(L, L[1:])]; return T(s + "Between which two points does the line rise most steeply?", N[j], r.sample([x for x in N if x != N[j]], 3), "The steepest climb is <b>%s</b>, a rise of %d." % (N[j], g * u))
    if k == 2:
        if v[i] == v[i + 1]: return None
        up = v[i + 1] > v[i]; d = abs(df[i]) * u; return QN(s + "By how much does the value %s from %s%s to %s?" % ("rise" if up else "fall", pre, L[i], L[i + 1]), d, [v[i + 1] * u, v[i] * u, (v[i] + v[i + 1]) * u, d + u], "%d and %d: the difference is <b>%d</b>." % (v[i] * u, v[i + 1] * u, d))
    n = sum(1 for x in df if x < 0)
    if t.startswith("Height"): return None
    return QN(s + "In how many of the five steps does the line go down?", n, [5 - n, n + 1, n + 2, max(0, n - 1)], "Follow the line from left to right and count the pieces that fall: <b>%d</b>." % n)


def balance(r):
    k = r.randrange(5); m = r.randint(8, 40); n = r.choice([4, 5, 6])
    if k == 0:
        a, b, c = r.randint(1, 7), r.randint(1, 7), r.randint(1, 7); d = a + b - c; v = [m - a, m - b, m + c, m + d]
        if d <= 0: return None
        return QN("The mean of four numbers is %d. Three of them are %d, %d and %d. What is the fourth?" % (m, v[0], v[1], v[2]), v[3], [m, m - d, v[3] + 1, m + a + b], "Below the mean: %d + %d = %d. Above it so far: %d. The fourth has to be %d above: <b>%d</b>." % (a, b, a + b, c, d, v[3]))
    if k == 1:
        x = m + (n + 1) * r.randint(1, 4); a = (n * m + x) // (n + 1); return QN("The mean of %d scores is %d. A new score of %d is added. What is the new mean?" % (n, m, x), a, [m, (m + x) // 2, a + 1, m + (x - m) // n], "The new score brings %d extra, shared by %d scores: %d + %d = <b>%d</b>." % (x - m, n + 1, m, a - m, a))
    if k == 2:
        f = [r.randint(1, 6) for _ in range(4)]; N = sum(f); s = sum(i * x for i, x in enumerate(f, 1))
        if s % N: return None
        L = "; ".join("%d (%d time%s)" % (i, x, "" if x == 1 else "s") for i, x in enumerate(f, 1)); return QN("A spinner showed these numbers: %s. What is the mean?" % L, s // N, [N, s, 10 // 4, s // N + 1], "Total %d, number of spins %d: %d ÷ %d = <b>%d</b>." % (s, N, s, N, s // N))
    if k == 3:
        c = r.randint(2, 6); return QN("The mean of %d numbers is %d. Each number is multiplied by %d. What is the new mean?" % (n, m, c), m * c, [m, m + c, m * c * n, m * c + n], "Every share becomes %d times as large, and so does the mean: <b>%d</b>." % (c, m * c))
    x = r.randint(2, 9); return QN("%d friends have ₹%d each on average. One of them gives ₹%d to another of them. What is the average now, in rupees?" % (n, m * 10, x * n), m * 10, [m * 10 - x, m * 10 + x, m * 10 - x * n, m * 10 * n], "The total has not changed, so the average is still <b>%d</b>." % (m * 10))


def sheet(r):
    k = r.randrange(4); a = r.randint(1, 4); n = r.randint(3, 6); C = r.choice("ABCDE"); b = a + n - 1; v = [r.randint(2, 30) for _ in range(n)]; L = ", ".join(map(str, v)); R = "%s%d:%s%d" % (C, a, C, b)
    if k == 0: return T("In a spreadsheet the values %s are in the cells %s%d to %s%d. Which formula gives their mean?" % (L, C, a, C, b), "=AVERAGE(%s)" % R, ["=SUM(%s)" % R, "=MEDIAN(%s)" % R, "=%s%d+%s%d/2" % (C, a, C, b)], "AVERAGE adds the cells and divides by their number: <b>=AVERAGE(%s)</b>." % R)
    if k == 1:
        s = sorted(v); md = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2])
        if n % 2 == 0:
            if md % 2: return None
            md //= 2
        return QN("The cells %s%d to %s%d hold %s. What does =MEDIAN(%s) show?" % (C, a, C, b, L, R), md, [v[n // 2], sum(v) // n, max(v), md + 1], "In order: %s. The middle is <b>%d</b>." % (", ".join(map(str, s)), md))
    if k == 2: return QN("The cells %s%d to %s%d hold %s. What does =SUM(%s) show?" % (C, a, C, b, L, R), sum(v), [sum(v) - v[0], sum(v) - v[-1], v[0] + v[-1], sum(v) + 10], "SUM adds every cell from %s%d to %s%d: <b>%d</b>." % (C, a, C, b, sum(v)))
    return QN("How many cells are in the range %s of a spreadsheet?" % R, n, [n - 1, n + 1, b, a + b], "Count both ends: %d − %d + 1 = <b>%d</b>." % (b, a, n))


# ---------- proportional reasoning ----------
def mapq(r):
    k = r.randrange(4); km = r.choice([1, 2, 5, 10, 20, 50]); cm = r.randint(2, 15); S = "1 : " + comma(km * 100000); A, B = r.choice([("Rampur", "Sonpur"), ("Lakshmipur", "Nayagaon"), ("the school", "the river"), ("the temple", "the fort"), ("Bhimtal", "Devgaon")])
    if k == 0: return QN("On a map with the ratio %s, %s and %s are %d cm apart. How many kilometres is that in reality?" % (S, A, B, cm), cm * km, [cm * km * 10, cm * km * 100, cm + km, cm * km + km], "1 cm stands for %s cm = %d km. %d × %d = <b>%d km</b>." % (comma(km * 100000), km, cm, km, cm * km), unit=" km")
    if k == 1: return QN("%s and %s are %d km apart. How far apart are they on a map with the ratio %s?" % (A, B, cm * km, S), cm, [cm * km, cm * 10, cm + 1, cm + 2], "%d km is 1 cm on this map. %d ÷ %d = <b>%d cm</b>." % (km, cm * km, km, cm), unit=" cm")
    if k == 2: return T("On a map 1 cm stands for %d km. Which ratio is printed on it?" % km, S, ["1 : %s" % comma(km * 1000), "1 : %s" % comma(km * 10000), "1 : %s" % comma(km * 1000000)], "%d km = %s m = %s cm: <b>%s</b>." % (km, comma(km * 1000), comma(km * 100000), S))
    q = r.choice([(50, "m"), (20, "m"), (100, "m"), (200, "m")]); return QN("A town plan has the ratio 1 : %s. A lane is %d cm long on it. How many metres is it in reality?" % (comma(q[0] * 100), cm), cm * q[0], [cm * q[0] * 10, cm * q[0] // 10, cm * q[0] + q[0], cm * q[0] * 100], "1 cm stands for %s cm = %d m. %d × %d = <b>%d m</b>." % (comma(q[0] * 100), q[0], cm, q[0], cm * q[0]), unit=" m")


_MX = [("Concrete is mixed from cement, sand and gravel", "buckets", ("cement", "sand", "gravel")), ("A garam masala is mixed from cumin, coriander and pepper", "spoons", ("cumin", "coriander", "pepper")),
       ("Laddoos need besan, sugar and ghee", "cups", ("besan", "sugar", "ghee")), ("A field is shared between wheat, mustard and gram", "bighas", ("wheat", "mustard", "gram")), ("Potting soil is mixed from earth, compost and sand", "baskets", ("earth", "compost", "sand"))]


def longratio(r):
    s, u, (x, y, z) = r.choice(_MX); a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6); g = gcd(gcd(a, b), c)
    if g > 1 or len({a, b, c}) < 3: return None
    t = r.randint(2, 12); S = s + " in the ratio %d : %d : %d. " % (a, b, c); k = r.randrange(3)
    if k == 0: return QN(S + "You take %d %s of %s. How many %s of %s belong to it?" % (a * t, u, x, u, z), c * t, [a * t + c - a, b * t, c * t + t, a * t], "%d is %d × %d, so every part is %d %s. %d × %d = <b>%d</b>." % (a * t, a, t, t, u, c, t, c * t))
    if k == 1:
        N = (a + b + c) * t; return QN(S + "Altogether there are %d %s. How many of them are %s?" % (N, u, y), b * t, [N // 3, N // b if N % b == 0 else b * t + b, c * t, a * t], "%d parts are %d %s, so one part is %d. %d × %d = <b>%d</b>." % (a + b + c, N, u, t, b, t, b * t))
    return QN(S + "There are %d more %s of %s than of %s. How many %s of %s are there?" % (abs(c - a) * t, u, z if c > a else x, x if c > a else z, u, y), b * t, [abs(c - a) * t * b, t, c * t, a * t], "The difference is %d part%s, so one part is %d. %d × %d = <b>%d</b>." % (abs(c - a), "" if abs(c - a) == 1 else "s", t, b, t, b * t))


_PIE = [("sleep", "in the day of a child"), ("school", "in the day of a child"), ("play", "in the day of a child"), ("travel", "in the day of a bus driver"), ("reading", "in the day of a grandmother")]


def pieq(r):
    k = r.randrange(4)
    if k == 0:
        h = r.randint(2, 11); w, d = r.choice(_PIE); return QN("A pie chart shows how the 24 hours %s are used. %s takes %d hours. How large is its angle?" % (d, w.capitalize(), h), h * 15, [h * 10, h * 24, h * 360 // 100, h * 15 + 15], "24 hours are 360°, so an hour is 15°. %d × 15° = <b>%d°</b>." % (h, h * 15), unit="°")
    if k == 1:
        N = r.choice([30, 36, 40, 60, 72, 90, 120, 180]); x = r.randint(2, N // 2); o = 360 // N if 360 % N == 0 else None
        if not o: return None
        return QN("%d people chose their favourite season, and %d chose the monsoon. How large is the angle for the monsoon in a pie chart?" % (N, x), x * o, [x, x * 100 // N, x * o + o, 360 - x * o], "360° ÷ %d = %d° for each person. %d × %d° = <b>%d°</b>." % (N, o, x, o, x * o), unit="°")
    if k == 2:
        a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5); s = a + b + c
        if 360 % s or gcd(gcd(a, b), c) > 1: return None
        return QN("A pie chart is divided into three sectors in the ratio %d : %d : %d. How large is the angle of the largest one?" % (a, b, c), max(a, b, c) * 360 // s, [360 // s, min(a, b, c) * 360 // s, 120 if max(a, b, c) * 3 != s else 100, max(a, b, c) * 100 // s], "360° ÷ %d = %d° for one part. %d × %d° = <b>%d°</b>." % (s, 360 // s, max(a, b, c), 360 // s, max(a, b, c) * 360 // s), unit="°")
    d = r.choice([30, 36, 40, 45, 60, 72, 90, 120, 144]); n = 360 // gcd(360, d) * r.randint(2, 8); x = n * d // 360
    return QN("In a pie chart about %d families, the sector “goes by bus” has an angle of %d°. How many families are those?" % (n, d), x, [d, n - x, x * 2, x + 5], "%d° out of 360° is the same share as x out of %d: x = %d × %d ÷ 360 = <b>%d</b>." % (d, n, n, d, x))


def invtab(r):
    k = r.randrange(3)
    if k == 0:
        p = r.choice([24, 36, 48, 60, 72, 90, 120]); D = [x for x in range(2, 21) if p % x == 0]; a, b, c = sorted(r.sample(D, 3)); return QN("x and y are in inverse proportion. For x = %d, y = %d, and for x = %d, y = %d. What is y for x = %d?" % (a, p // a, b, p // b, c), p // c, [p // b - (p // a - p // b), p // c + 1, p // a * c // a if (p // a * c) % a == 0 else p, c], "The product is always %d. %d ÷ %d = <b>%d</b>." % (p, p, c, p // c))
    if k == 1:
        n = r.choice([20, 30, 40, 50, 60]); d = r.choice([12, 15, 18, 20, 24, 30]); e = r.choice([10, 20, 30, 40]); t = n * d
        if t % (n + e): return None
        return QN("A hostel has rice for %d students for %d days. %d more students arrive. For how many days will the rice last?" % (n, d, e), t // (n + e), [d + e // 10 if e // 10 else d, d - e // 10, (n + e) * d // n if (n + e) * d % n == 0 else d + 5, t // e if t % e == 0 else d - 1], "%d × %d = %s student-days. %s ÷ %d = <b>%d days</b>." % (n, d, comma(t), comma(t), n + e, t // (n + e)), unit=" days")
    a = r.randint(2, 9); b = r.randint(2, 9); f = r.choice([2, 3, 4, 5]); return T("Which pair keeps the product the same as %d × %d?" % (a, b * f), "%d and %d" % (a * f, b), ["%d and %d" % (a + f, b * f - f), "%d and %d" % (a * f, b * f), "%d and %d" % (a * f, b * f * f)], "One factor became %d times as large, so the other has to be a %s of it: <b>%d and %d</b>." % (f, {2: "half", 3: "third", 4: "quarter", 5: "fifth"}[f], a * f, b))


def simrect(r):
    a, b = r.randint(2, 12), r.randint(2, 12); g = gcd(a, b)
    if a == b: return None
    p, q = a // g, b // g; k = r.sample([2, 3, 4, 5, 6, 7], 2); W = r.choice(["photo", "flag", "poster", "picture", "banner"])
    if r.random() < .5:
        t = r.randint(2, 6); return QN("A %s is %d cm wide and %d cm high. It is enlarged without being squashed, so that it is %d cm wide. How high is it now?" % (W, a, b, a * t), b * t, [b + a * t - a, a * t, b * t + b, b + t], "The width became %d times as large, so the height does too: <b>%d cm</b>." % (t, b * t), unit=" cm")
    d = r.randint(2, 7); return T("A %s is %d cm wide and %d cm high. Which size has the same shape?" % (W, a, b), "%d cm by %d cm" % (p * k[0] * g, q * k[0] * g), ["%d cm by %d cm" % (a + d, b + d), "%d cm by %d cm" % (a * k[1], b * k[1] + b), "%d cm by %d cm" % (a * k[0] + 1, b * k[0])], "Both sides are multiplied by %d: <b>%d cm by %d cm</b>. Adding the same length to both changes the shape." % (k[0], p * k[0] * g, q * k[0] * g))


# ---------- Baudhayana ----------
def dsq(r):
    k = r.randrange(6); a = r.randint(2, 30)
    if k == 0: return QN("A square has an area of %d cm². A new square is drawn on its diagonal. What is the area of the new square?" % (a * a), 2 * a * a, [4 * a * a, 3 * a * a, a * a + a, 2 * a], "Baudhayana: the square on the diagonal is twice as large, <b>%s cm²</b>." % num(2 * a * a), unit=" cm²")
    if k == 1: return QN("The sides of a square of side %d cm are all doubled. How many times as large is the area?" % a, 4, [2, 8, 3, a], "Twice as long and twice as wide: <b>4</b> times. To double the area, build on the diagonal.")
    if k == 2:
        n = isqrt(2 * a * a)
        if a < 4: return None
        return T("The equal sides of an isosceles right triangle are %d cm long. Between which two whole numbers does its hypotenuse (in cm) lie?" % a, "%d and %d" % (n, n + 1), ["%d and %d" % (2 * a - 1, 2 * a), "%d and %d" % (a, a + 1) if n != a else "0 and 1", "%d and %d" % (n + 1, n + 2)], "c² = %d + %d = %s. %d² = %s and %d² = %s, so c lies between <b>%d and %d</b>." % (a * a, a * a, num(2 * a * a), n, num(n * n), n + 1, num((n + 1) ** 2), n, n + 1))
    if k == 3:
        b = r.randint(2, 20)
        if a == b: return None
        return QN("One square has an area of %d cm² and another one of %d cm². They are placed on the two legs of a right triangle. What is the area of the square on the hypotenuse?" % (a * a, b * b), a * a + b * b, [(a + b) ** 2, abs(a * a - b * b), a + b, a * a + b * b + 1], "Just add both squares: %d + %d = <b>%d cm²</b>." % (a * a, b * b, a * a + b * b), unit=" cm²")
    if k == 4: return QN("Paper folding: a square of area %d cm² has its four corners folded to the centre. What is the area of the smaller square?" % (4 * a), 2 * a, [a, 3 * a, 4 * a, 2 * a + 1], "The folded corners cover the inside exactly, so half is left: <b>%d cm²</b>." % (2 * a), unit=" cm²")
    if a < 5: return None
    return T("Which length is closest to the diagonal of a square with a side of %d cm? (√2 ≈ 1.414)" % a, "%.1f cm" % (1.414 * a), ["%.1f cm" % (1.5 * a + 1), "%.1f cm" % (2.0 * a), "%.1f cm" % (1.2 * a)], "%d × 1.414 ≈ <b>%.1f cm</b>." % (a, 1.414 * a))


# ---------- geometric themes ----------
_TR = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20), (7, 24, 25), (15, 20, 25), (10, 24, 26), (20, 21, 29)]


def path(r):
    p, q, c = r.choice(_TR); f = r.choice([1, 1, 2]); p, q, c = p * f, q * f, c * f
    if r.random() < .5: p, q = q, p
    b = r.randint(1, q - 1); d = q - b; w = r.choice(["ant", "lizard", "snail", "ladybird beetle"]); k = r.randrange(2)
    if k == 0: return QN(
        "%s %s crawls from one corner of a box to another over two faces that share an edge %d cm long. The faces are %d cm and %d cm wide. How long is the shortest path?" % ("An" if w == "ant" else "A", w, p, b, d), c, [p + b + d, c + 1, p + b, c + 2],
        "Unfold the two faces: a rectangle of %d cm by %d cm. Its diagonal is √(%d² + %d²) = <b>%d cm</b>." % (p, q, p, q, c), unit=" cm")
    return T("A cube has edges of %d cm. An ant walks from one corner to the opposite corner over two faces. What is the square of the length of its shortest path?" % p, num(5 * p * p), [num(3 * p * p), num(2 * p * p), num(9 * p * p)], "Unfolded, the two faces are %d cm by %d cm. %d² + %d² = <b>%s</b>." % (p, 2 * p, p, 2 * p, num(5 * p * p)))


def koch(r):
    k = r.randrange(5); n = r.randint(1, 5)
    if k == 0: return QN("A Koch snowflake begins as a triangle. At every step each side is replaced by 4 shorter ones. How many sides are there after step %d?" % n, 3 * 4 ** n, [4 ** n, 3 + 4 * n, 12 * n if n > 1 else 9, 3 ** (n + 1)], "3 × 4<sup>%d</sup> = <b>%s</b>." % (n, num(3 * 4 ** n)))
    if k == 1:
        a = 3 ** r.randint(n, 5); return QN("The first triangle of a Koch snowflake has sides of %d cm. At every step the new sides are a third as long as the old ones. How long is one side after step %d?" % (a, n), a // 3 ** n, [a // 3 if n > 1 else a // 3 + 1, a * 3, a // 3 ** n + 2, a - 3 * n if a > 3 * n else 2], "%d ÷ 3<sup>%d</sup> = <b>%d cm</b>." % (a, n, a // 3 ** n), unit=" cm")
    if k == 2:
        L = 3 ** r.randint(2, 4) * r.randint(1, 4); return QN("The outline of a Koch figure is %d cm long. After one more step, how long is it?" % L, L * 4 // 3, [L * 4, L + 4, L, L * 3 // 4 if L % 4 == 0 else L + 1], "Each side becomes 4 pieces of a third: × 4 ÷ 3. %d × 4 ÷ 3 = <b>%d cm</b>." % (L, L * 4 // 3), unit=" cm")
    if k == 3:
        m = r.randint(2, 5); return QN("Every twig of a tree fractal ends in %d new twigs. It begins with one stem. How many of the newest twigs are there after step %d?" % (m, n), m ** n, [m * n if n > 1 else m + 2, m ** (n + 1), m ** n + 1, m + n], "%d<sup>%d</sup> = <b>%s</b>." % (m, n, num(m ** n)))
    m = r.randint(2, 4); return T("In a tree fractal, each twig ends in %d smaller twigs. Which expression gives the number of the newest twigs after step n?" % m, "%d<sup>n</sup>" % m, ["%dn" % m, "n<sup>%d</sup>" % m, "%d + n" % m], "The number is multiplied by %d at each step: <b>%d<sup>n</sup></b>." % (m, m))


def blockplan(r):
    R_, C = r.choice([(2, 2), (2, 3), (3, 2), (3, 3)]); g = [[r.randint(0 if R_ * C > 4 else 1, 4) for _ in range(C)] for _ in range(R_)]; t = sum(map(sum, g))
    if any(sum(x) == 0 for x in g) or any(sum(x[i] for x in g) == 0 for i in range(C)): return None
    o = []; s = 38; X = 150 - C * s // 2
    for i in range(R_):
        for j in range(C): o.append("<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#333' stroke-width='1.6'/><text x='%d' y='%d' font-size='18' text-anchor='middle' fill='#222'>%s</text>" % (X + j * s, 6 + i * s, s, s, "#eef6f1" if g[i][j] else "#fff", X + j * s + s // 2, 6 + i * s + 25, g[i][j] or ""))
    o.append("<text x='150' y='%d' font-size='13' text-anchor='middle' fill='#333'>FRONT</text>" % (R_ * s + 24)); f = fig(svg_wrap(300, R_ * s + 32, "".join(o), "block plan")) + "This is a building of cubes seen from above. The numbers tell how many cubes stand on each square. "
    fr_ = [max(x[j] for x in g) for j in range(C)]; k = r.randrange(4)
    if k == 0: return QN(f + "How many cubes are used?", t, [R_ * C, sum(fr_), t + 1, t - 1], "Add all numbers: <b>%d</b>." % t)
    if k == 1: return QN(f + "How many squares does the front view show?", sum(fr_), [t, sum(max(x) for x in g) if sum(max(x) for x in g) != sum(fr_) else sum(fr_) + 1, sum(g[-1]), C], "From the front you see the highest tower of each column: %s = <b>%d</b>." % (" + ".join(map(str, fr_)), sum(fr_)))
    if k == 2:
        sd = [max(x) for x in g]; return QN(f + "How many squares does the view from the right side show?", sum(sd), [t, sum(fr_) if sum(fr_) != sum(sd) else sum(sd) + 1, R_, sum(sd) + 2], "From the side you see the highest tower of each row: %s = <b>%d</b>." % (" + ".join(map(str, sd)), sum(sd)))
    m = max(map(max, g)); v = m * R_ * C - t; return QN(f + "How many cubes are missing for a solid block %d by %d by %d?" % (R_, C, m), v, [t, m * R_ * C, v + 1, v + 2], "The block needs %d × %d × %d = %d cubes. %d − %d = <b>%d</b>." % (R_, C, m, m * R_ * C, m * R_ * C, t, v))


# ---------- percentages ----------
def gst(r):
    k = r.randrange(5); p = 100 * r.randint(2, 60); g = r.choice([5, 18]); it = r.choice(["a table fan", "a school bag", "a pressure cooker", "a mixer", "a raincoat", "a bicycle pump", "a wall clock", "a steel almirah"])
    if g == 18 and k == 1 and p % 50: return None
    if k == 0: return T("The price of %s is %s before tax. GST at %d%% is added. How much do you pay?" % (it, inr(p), g), inr(p * (100 + g) // 100), [inr(p + g), inr(p * g // 100), inr(p * (100 - g) // 100)], "%d%% of %s is %s. Together <b>%s</b>." % (g, inr(p), inr(p * g // 100), inr(p * (100 + g) // 100)))
    if k == 1: return T("With %d%% GST, %s costs %s. What was the price before tax?" % (g, it, inr(p * (100 + g) // 100)), inr(p), [inr(round(p * (100 + g) * (100 - g) / 10000)), inr(p * (100 + g) // 100 - g), inr(p * g // 100)], "%s is %d%% of the old price. %s ÷ 1.%02d = <b>%s</b>." % (inr(p * (100 + g) // 100), 100 + g, inr(p * (100 + g) // 100), g, inr(p)))
    if k == 2:
        a, b = r.choice([(10, 10), (20, 10), (20, 20), (50, 20), (25, 20), (30, 10), (40, 25)]); t = 100 - (100 - a) * (100 - b) // 100
        if (100 - a) * (100 - b) % 100: return None
        return T("A shop takes %d%% off, and at the counter another %d%% off the new price. %s was marked %s. Which single discount is that?" % (a, b, it[0].upper() + it[1:], inr(p)), "%d%%" % t, ["%d%%" % (a + b), "%d%%" % (t + 3), "%d%%" % (t - 4), "%d%%" % (100 - t)], "What is left is %d%% of %d%% = %d%% of the marked price, so the discount is <b>%d%%</b>." % (100 - b, 100 - a, 100 - t, t))
    if k == 3:
        a = r.choice([10, 20, 25, 50]); q = p * (100 + a) * (100 - a) // 10000
        if p * (100 + a) * (100 - a) % 10000: return None
        return T("The price of %s, %s, goes up by %d%% and later down by %d%%. What is the price now?" % (it, inr(p), a, a), inr(q), [inr(p), inr(p * (100 + a) // 100), inr(p * (100 - a) // 100)], "Up: %s. The second %d%% is taken from this larger price: <b>%s</b>." % (inr(p * (100 + a) // 100), a, inr(q)))
    a, b = r.choice([(1, 4), (2, 5), (3, 8), (1, 8), (3, 20), (7, 20), (4, 25), (5, 8), (3, 4), (3, 5), (9, 25), (7, 8)]); n = b * r.randint(3, 40); return T("%d of %d seeds have sprouted. What percentage is that?" % (a * n // b, n), num(100 * a / b) + "%", [num(a * n // b) + "%", num(100 - 100 * a / b) + "%", num(100 * a / b + 10) + "%"], "%s = %s = <b>%s%%</b>." % (fr(str(a * n // b), str(n)), fr(str(a), str(b)), num(100 * a / b)))


# ---------- numbers ----------
def digroot(r):
    k = r.randrange(5); n = r.randint(100, 99999); dr = 1 + (n - 1) % 9; ds = sum(map(int, str(n)))
    if k == 0: return QN("Add the digits of %s. Go on adding until one digit is left. What is this digital root?" % comma(n), dr, [ds if ds > 9 else dr + 3, dr % 9 + 1, (dr + 3) % 9 + 1, n % 10 or 5], "%s = %d%s. The digital root is <b>%d</b>." % (" + ".join(str(n)), ds, "" if ds < 10 else ", and then the digits of %d" % ds, dr))
    if k == 1:
        m = r.randint(2, 40); return QN("What is the digital root of %d × 9?" % (m * 11), 9, [m % 9 + 1 if m % 9 != 8 else 3, 1, 0, 3], "Every multiple of 9 (apart from 0) has the digital root <b>9</b>.")
    if k == 2:
        a = 1 + (n * 10 - 1) % 9; return QN("The number %s has the digital root %d. What is the digital root of %s?" % (comma(n), dr, comma(n * 10)), dr, [dr + 1 if dr < 9 else 1, 10 * dr, (dr * 2 - 1) % 9 + 1 if (dr * 2 - 1) % 9 + 1 != dr else 4, 0], "A zero adds nothing to the digit sum: <b>%d</b>." % dr)
    if k == 3:
        q = dr % 9; return QN("The digital root of a number is %d. What is the remainder when the number is divided by 9?" % dr, q, [9 - q if 9 - q != q else 1, q + 1, dr + 9, 3 if q != 3 else 6], "The digital root shows the remainder; 9 means remainder 0. Here <b>%d</b>." % q)
    a, b, w, v = r.choice([(4, 6, "24", "12"), (8, 12, "96", "24"), (6, 9, "54", "18"), (6, 10, "60", "30"), (9, 12, "108", "36"), (6, 8, "48", "24"), (10, 15, "150", "30"), (12, 18, "216", "36"), (4, 10, "40", "20"), (6, 15, "90", "30")])
    return T("A number is divisible by %d and by %d. By which of these is it surely divisible?" % (a, b), v, [w, str(int(v) * 3), str(int(v) * 5), str(int(v) * 7)], "It is divisible by the LCM of %d and %d, and that is <b>%s</b>. %s itself shows that %s need not divide it." % (a, b, v, v, w))


def sometimes(r):
    A = [("The sum of two multiples of {k} is a multiple of {k}.", "Always"), ("A multiple of {m} is also a multiple of {k}.", "Always"), ("A multiple of {k} is also a multiple of {m}.", "Sometimes"), ("The sum of a multiple of {k} and a number that is not a multiple of {k} is a multiple of {k}.", "Never"),
         ("The sum of two numbers that are not multiples of {k} is a multiple of {k}.", "Sometimes"), ("The difference of two multiples of {m} is a multiple of {k}.", "Always")]
    s, a = r.choice(A); k = r.randint(3, 15); m = k * r.randint(2, 5); s = s.format(k=k, m=m)
    why = {"Always": "All the parts can be put in groups of %d without a rest" % k, "Never": "One part always leaves a remainder", "Sometimes": "You can find an example for it and another one against it"}[a]
    return T("Always, sometimes or never true? “%s”" % s, a, [x for x in ("Always", "Sometimes", "Never") if x != a] + ["Only for odd numbers"], "%s: <b>%s</b>." % (why, a.lower()))


def oddsum(r):
    k = r.randrange(5); n = r.randint(4, 30)
    if k == 0: return QN("What is the sum of the first %d odd numbers, 1 + 3 + 5 + …?" % n, n * n, [n * (n + 1), 2 * n - 1, n * n - 1, 2 * n * n], "The first n odd numbers add up to n²: %d² = <b>%d</b>." % (n, n * n))
    if k == 1: return QN("%d² = %s. How much do you have to add to get %d²?" % (n, num(n * n), n + 1), 2 * n + 1, [2 * n, 2 * n - 1, n + 1, 2 * n + 3], "One more row, one more column and the corner: %d + %d + 1 = <b>%d</b>." % (n, n, 2 * n + 1))
    if k == 2: return QN("How many whole numbers lie between %d² and %d²?" % (n, n + 1), 2 * n, [2 * n + 1, 2 * n - 1, n, 2 * n + 2], "%s − %s − 1 = <b>%d</b>, which is 2n." % (num((n + 1) ** 2), num(n * n), 2 * n))
    if k == 3: return QN("1 + 3 + 5 + … + %d: what is the sum?" % (2 * n - 1), n * n, [(2 * n - 1) ** 2, n * (n + 1), n * n - 1, (n - 1) ** 2], "These are (%d + 1) ÷ 2 = %d odd numbers, so the sum is %d² = <b>%d</b>." % (2 * n - 1, n, n, n * n))
    N = n * n + r.choice([-1, 1]) * r.randint(1, n - 1); a = isqrt(N); return QN("What is the smallest number that must be subtracted from %s to leave a perfect square?" % num(N), N - a * a, [(a + 1) ** 2 - N, a, N - a * a + 1, N - a * a + 2], "%d² = %s is the largest square up to it. %s − %s = <b>%d</b>." % (a, num(a * a), num(N), num(a * a), N - a * a)) if N != a * a else None


# ---------- area ----------
def parallels(r):
    k = r.randrange(5); b = 2 * r.randint(2, 15); h = r.randint(3, 20)
    if k == 0: return QN("Two triangles stand on the same base of %d cm between the same parallel lines. One has an area of %d cm². What is the area of the other?" % (b, b * h // 2), b * h // 2, [b * h, b * h // 4, h, b * h // 2 + b], "Same base and same height: the same area, <b>%d cm²</b>." % (b * h // 2), unit=" cm²")
    if k == 1: return QN("A triangle and a parallelogram stand on the same base between the same parallels. The parallelogram has an area of %d cm². What is the area of the triangle?" % (b * h), b * h // 2, [b * h, 2 * b * h, b * h // 2 + h, h * h], "The triangle is half of it: <b>%d cm²</b>." % (b * h // 2), unit=" cm²")
    if k == 2:
        c = r.randint(1, b // 2 - 1) * 2 if b > 4 else 2; A = b * h // 2
        if c >= b: return None
        return QN("In triangle ABC, D lies on BC with BD = %d cm and DC = %d cm. Triangle ABC has an area of %d cm². What is the area of triangle ABD?" % (c, b - c, A), c * h // 2, [A // 2 if A // 2 != c * h // 2 else A // 4, (b - c) * h // 2 if b - c != c else A, c * h, A - c], "Both parts have the same height, so the areas are in the ratio %d : %d. ABD: <b>%d cm²</b>." % (c, b - c, c * h // 2), unit=" cm²")
    if k == 3:
        L = r.choice([12, 16, 20, 24, 28, 36, 40]); a = r.randint(1, L // 4 - 1); return T("With %d matchsticks you build a rectangle. Which one encloses the largest area?" % L, "%d by %d" % (L // 4, L // 4), ["%d by %d" % x for x in {(a, L // 2 - a), (max(1, a - 1) if a > 1 else a + 1 if a + 1 != L // 4 else 1, 0)} if x[1]] + ["All are equal, because the border is equal", "%d by 1" % (L // 2 - 1) if a != 1 else "%d by 2" % (L // 2 - 2)], "The border stays %d, but the area does not. The square is best: <b>%d by %d</b>." % (L, L // 4, L // 4))
    f = r.choice([2, 3, 4, 5]); A = b * h // 2; return QN("A triangle has an area of %d cm². Its base becomes %d times as long and its height stays the same. What is the area now?" % (A, f), A * f, [A * f * f, A + f, A, A * f + f], "The area grows as the base does: %d × %d = <b>%d cm²</b>." % (A, f, A * f), unit=" cm²")


# ---------- expansions ----------
def slipx(r):
    k = r.randrange(6); a, b = r.randint(2, 9), r.randint(2, 9); x = r.choice("xymnp")
    if k == 0: return T("Which line shows the slip in the expansion of (%s + %d)²?" % (x, a), "%s² + %d" % (x, a * a), ["%s² + %d%s + %d" % (x, 2 * a, x, a * a), "%s² + %d%s + %d%s + %d" % (x, a, x, a, x, a * a), "(%s + %d)(%s + %d)" % (x, a, x, a)], "The two middle rectangles, %d%s each, are missing in <b>%s² + %d</b>." % (a, x, x, a * a))
    if k == 1: return T("−%d(%s − %d) was expanded. Which result is right?" % (a, x, b), "−%d%s + %d" % (a, x, a * b), ["−%d%s − %d" % (a, x, a * b), "−%d%s − %d" % (a, x, b), "%d%s + %d" % (a, x, a * b)], "−%d × −%d is positive: <b>−%d%s + %d</b>." % (a, b, a, x, a * b))
    if k == 2:
        n = r.randint(11, 60); d = r.randint(1, 9); return QN("By how much is %d × %d larger than %d × %d?" % (n + 1, d + 20, n, d + 20), d + 20, [n, n + 1, n + d + 21, 1], "One more group of %d: <b>%d</b>." % (d + 20, d + 20))
    if k == 3:
        p, q = r.randint(11, 40), r.randint(11, 40)
        if p == q: return None
        return QN("Both factors of %d × %d are made larger by 1. By how much does the product grow?" % (p, q), p + q + 1, [1, 2, p + q, p + q + 2], "(a + 1)(b + 1) = ab + a + b + 1, so it grows by %d + %d + 1 = <b>%d</b>." % (p, q, p + q + 1))
    if k == 4:
        p, q = r.randint(12, 40), r.randint(5, 40)
        if p == q: return None
        v = p - q - 1; return T("In %d × %d the first factor is made larger by 1 and the second smaller by 1. How does the product change?" % (q, p), "It grows by %d" % v if v > 0 else "It stays the same" if v == 0 else "It shrinks by %d" % -v, ["It stays the same" if v else "It grows by 1", "It grows by %d" % (p + q), "It shrinks by %d" % (abs(v) + 2)], "(a + 1)(b − 1) = ab − a + b − 1. Change: −%d + %d − 1 = <b>%s</b>." % (q, p, str(v).replace("-", MINUS)))
    n = r.choice([11, 101, 99, 9]); m = r.randint(12, 98); return QN("Use the distributive property: %d × %d = ?" % (m, n), m * n, [m * (n - 1), m * (n + 1), m * n + 10, m * n - 10], "%d × (%s) = %s %s %d = <b>%s</b>." % (m, "%d + 1" % (n - 1) if n in (11, 101) else "%d − 1" % (n + 1), num(m * (n - 1 if n in (11, 101) else n + 1)), "+" if n in (11, 101) else "−", m, num(m * n)))


def landmark(r):
    """Chapter 3: writing a number with the landmark numbers of a base, and the Egyptian and Mesopotamian ideas"""
    k = r.randrange(4); b = r.choice([3, 4, 5, 6, 7, 8]); d = [r.randint(1, b - 1), r.randint(0, b - 1), r.randint(0, b - 1)]; n = d[0] * b * b + d[1] * b + d[2]
    if k == 0: return QN("In base %d the landmark numbers are 1, %d and %d. How many times does %d fit into %d?" % (b, b, b * b, b * b, n), d[0], [d[0] + 1, n // b, d[0] + 2, max(0, d[0] - 1)], "%d × %d = %d, and the rest is smaller than %d: <b>%d</b>." % (d[0], b * b, d[0] * b * b, b * b, d[0]))
    if k == 1: return T("Write %d with digits in base %d." % (n, b), "%d%d%d" % tuple(d), ["%d%d%d" % x for x in {(d[2] or 1, d[1], d[0]), (d[0], d[1], (d[2] + 1) % b), (d[0], (d[1] + 1) % b, d[2]), (d[0] % (b - 1) + 1, d[1], d[2])} if x != tuple(d)][:4], "%d = %d × %d + %d × %d + %d: <b>%d%d%d</b>." % ((n, d[0], b * b, d[1], b, d[2]) + tuple(d)))
    if k == 2:
        t = [r.randint(1, 9) for _ in range(3)]; n = 100 * t[0] + 10 * t[1] + t[2]; s = sum(t); return QN("The Egyptians had one sign each for 1, 10 and 100 and repeated it as often as needed. How many signs does the number %d need?" % n, s, [3, s + 1, s - 1, s + 2], "%d + %d + %d = <b>%d</b> signs. With place value 3 digits are enough." % (t[0], t[1], t[2], s))
    p = r.randint(1, 6); return T("Egyptian signs: every sign is worth 10 times the one before. You have 10 signs worth %s each. Which exchange is right?" % comma(10 ** p), "one sign worth %s" % comma(10 ** (p + 1)), ["one sign worth %s" % comma(10 ** (p + 2)), "two signs worth %s" % comma(5 * 10 ** p), "ten signs worth %s" % comma(10 ** (p + 1))], "10 × %s = <b>%s</b>, and this number has a sign of its own." % (comma(10 ** p), comma(10 ** (p + 1))))
