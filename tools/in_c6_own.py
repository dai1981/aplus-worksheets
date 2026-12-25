# -*- coding: utf-8 -*-
"""Own question makers for India Class 6 (Ganita Prakash): clock and calendar numbers, the 21 game, the 3-digit Kaprekar routine,
tokens and lift buttons for integers, credits and debits, fractional units, equidistant points and split corners.
use(f) lets a maker of in_c5_own work in in_common.unit; only(f, regex, no=False) keeps or drops questions."""
import re
from in_common import T, QN, num, fr, MINUS
from ws_common import svg_wrap, fig

sn = lambda v: (MINUS + str(-v)) if v < 0 else str(v)
sg = lambda v: (MINUS if v < 0 else "+") + str(abs(v))


def use(f):
    def g(r):
        try: it = f(r)
        except AssertionError: return None
        if not it: return None
        a = it.get("a", 0); return T(it["q"], it["c"][a], [c for i, c in enumerate(it["c"]) if i != a], it["e"])
    g.__name__ = f.__name__; return g


def only(f, pat, no=False):
    def g(r):
        it = f(r); return it if it and bool(re.search(pat, it["q"])) != no else None
    g.__name__ = f.__name__; return g


def _pal(h, m): s = "%d%02d" % (h, m); return s == s[::-1]


def clock6(r):
    k = r.randrange(3)
    if k == 0:
        h, m = r.randint(1, 12), r.randint(0, 59); L = []; a, b = h, m
        while len(L) < 3:
            b += 1
            if b == 60: a, b = a % 12 + 1, 0
            if _pal(a, b): L.append("%d:%02d" % (a, b))
        x = L[0].split(":"); y = "%s:%02d" % (x[0], (int(x[1]) + 1) % 60); t = "%d:%02d" % (h, m)
        return T("A digital clock shows %s. What is the next time that reads the same forwards and backwards, like 5:35?" % t, L[0], [L[1], y, L[2]],
                 "Leave out the dots: %s reads the same both ways, and no time between %s and %s does. The answer is <b>%s</b>." % (L[0].replace(":", ""), t, L[0], L[0]))
    if k == 1:
        d = r.randint(1, 9); w = r.randrange(7); D = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(); n = r.randint(8, 19); e = d + n; v = (w + n) % 7
        return T("In a month, day %d is a %s. Which weekday is day %d of the same month?" % (d, D[w], e), D[v], [D[(v + i) % 7] for i in (1, 6, 2)],
                 "From day %d to day %d are %d days. Every 7 days the weekday comes again, and %d days are left to count: <b>%s</b>." % (d, e, n, n % 7, D[v]))
    P = [(d, m) for m in range(1, 13) for d in range(1, 29)]; d, m = r.choice(P); a = "%02d/%02d" % (d, m); y = a.replace("/", "")[::-1]; Y = lambda s: a + "/" + s
    if not 1900 <= int(y) <= 2399: return None
    w = [Y("%02d%02d" % (d, m)), Y("%02d%02d" % (m, d)), Y(str(int(y) + 1)), Y(str(int(y) + 10))]
    return T("Dates are written as day/month/year. Which date starting with %s reads the same forwards and backwards?" % a, Y(y), w, "Turn the first four digits round: %s becomes %s. The date is <b>%s</b>." % (a.replace("/", ""), y, Y(y)))


def game(r):
    k = r.choice([2, 3, 3, 4]); N = r.randint(15, 50); s = k + 1; x = r.randint(max(1, N - 3 * s), N - 2)
    if x % s == N % s: return None
    a = x + (N - x) % s; mv = ", ".join(str(i) for i in range(1, k)) + " or %d" % k
    return T("Two children start at 0 and take turns to add %s. The child who says %d wins. Your friend has just said %d. Which number should you say now, so that you can always win?" % (mv, N, x),
             str(a), [str(z) for z in (x + 1, x + 2, x + 3, x + 4) if z != a and z <= N][:3] + [str(a + s)],
             "Say %d, and the way to %d is a multiple of %d. Whatever your friend adds next, you fill it up to %d each time. So <b>%d</b>." % (a, N, s, s, a) if a != N else "You can reach %d at once: <b>%d</b>." % (N, N))


def kap3(r):
    n = r.randint(100, 999); s = "%d" % n
    if len(set(s)) < 2 or n == 495: return None
    b, c = int("".join(sorted(s, reverse=True))), int("".join(sorted(s))); k = b - c
    return QN("Kaprekar with three digits: arrange the digits of %d from greatest to smallest and from smallest to greatest, and subtract. What do you get?" % n, k, [b + c, b - n if b != n and b - n != k else k + 99, k + 90, k - 10],
              "%d − %s = <b>%d</b>. If you go on like this, you reach 495." % (b, c, k))


def _tok(p, n):
    s = ""; W = 40 * max(p, n) + 20
    for row, (c, k, col) in enumerate(((p, "+", "#1f8a4c"), (n, MINUS, "#c0392b"))):
        s += "".join("<circle cx='%d' cy='%d' r='15' fill='%s'/><text x='%d' y='%d' text-anchor='middle' font-size='22' font-weight='700' fill='#fff'>%s</text>" % (30 + 40 * i, 24 + 40 * row, col, 30 + 40 * i, 31 + 40 * row, k) for i in range(c))
    return fig(svg_wrap(W, 86, s, "%d positive tokens and %d negative tokens" % (p, n)))


def token(r):
    p, n = r.randint(1, 8), r.randint(1, 8); v = p - n; z = min(p, n)
    if r.random() < .55:
        return QNs(_tok(p, n) + "Each green token is +1 and each red token is −1. Which integer do they show together?", v, [-v if v else p, p + n, p + n if v < 0 else -(p + n), v + 1, v - 1],
                   "%d green and %d red token%s cancel in pairs, because 1 + (−1) = 0. What is left is <b>%s</b>." % (z, z, "" if z == 1 else "s", sn(v)))
    t = r.randint(-7, 7); d = t - v
    if d == 0: return None
    f = lambda q: "%d %s token%s" % (abs(q), "green" if q > 0 else "red", "" if abs(q) == 1 else "s")
    return T(_tok(p, n) + "Green is +1 and red is −1. Which tokens must be added so that they show %s?" % sn(t), f(d), [f(-d)] + [f(z) for z in (t, d + 1, d - 1, -t, d + 2) if z],
             "Now they show %s. From %s to %s it is %s, so add <b>%s</b>." % (sn(v), sn(v), sn(t), sg(d), f(d)))


def QNs(q, a, w, e): return T(q, sn(a), list(dict.fromkeys(sn(x) for x in w if x != a)) + [sn(a + 2), sn(a - 2)], e)


def lift(r):
    s, a, b = r.randint(-5, 6), r.choice([-1, 1]) * r.randint(1, 7), r.choice([-1, 1]) * r.randint(1, 7); B = "In a tall building the ground floor is 0, and the floors below it are −1, −2 and so on. "
    if r.random() < .5:
        e = s + a + b
        if a * b > 0: return None
        return QNs(B + "Bela stands on floor %s. In the lift she presses %s and then %s. Which floor does she reach?" % (sn(s), sg(a), sg(b)), e, [s + a - b, s - a + b, s + a, -e], "%s and %s take her first to %s, then to <b>%s</b>." % (sn(s), sg(a), sn(s + a), sn(e)))
    e = s + a + b
    if e == s: return None
    d = e - s; return T(B + "Bela is on floor %s and wants to go to floor %s. Which button takes her there in one go?" % (sn(s), sn(e)), sg(d), [sg(z) for z in (-d, d + 1, d - 1, s + e, d + 2) if z and z != d],
             "Target minus start: %s − %s = <b>%s</b>." % (sn(e), sn(s) if s >= 0 else "(%s)" % sn(s), sg(d)))


def order(r):
    L = r.sample(range(-15, 16), 4); j = lambda x: ", ".join(sn(i) for i in x)
    if sum(i < 0 for i in L) < 2: return None
    a = sorted(L); return T("Order from smallest to largest: %s" % j(L), j(a), [j(sorted(L, key=abs)), j(a[::-1]), j([i for i in sorted(L, reverse=True) if i < 0] + sorted(i for i in L if i >= 0)), j(sorted(L, key=lambda i: -abs(i)))],
             "On the number line from left to right: <b>%s</b>." % j(a))


def credit(r):
    k = r.choice(["shop", "shop", "heights", "leh"])
    if k == "shop":
        b = r.randint(2, 20) * 50; c, d = r.randint(1, 12) * 50, r.randint(4, 30) * 50; v = b + c - d
        if v == 0: return None
        m = lambda z: (MINUS if z < 0 else "") + "₹" + num(abs(z)); return T("A shopkeeper starts her account book with ₹%s. She writes a credit of ₹%s and then a debit of ₹%s. What does the book show now?" % (num(b), num(c), num(d)), m(v), [m(-v), m(b - c + d), m(b + c + d), m(b - c - d)],
                 "Credits are added and debits are taken away: %s + %s − %s = <b>%s</b>." % (num(b), num(c), num(d), m(v)))
    if k == "leh":
        t, u = r.randint(-18, -2), r.randint(3, 16); return T("On a winter morning it is %s°C in Leh and %d°C in Delhi. How many degrees warmer is Delhi?" % (sn(t), u), "%d" % (u - t), [str(z) for z in (abs(u + t), u - t + 2, -t, u - t - 1) if z != u - t],
                 "From %s to 0 it is %d, and from 0 to %d it is %d more: <b>%d</b>." % (sn(t), -t, u, u, u - t))
    a, b = r.randint(20, 400), r.randint(15, 300); return T("A lighthouse lamp is %d m above sea level. The sea floor below it is %d m below sea level. What is the difference in height?" % (a, b), "%d m" % (a + b), ["%d m" % abs(a - b), "%d m" % (a + b + 10), "%d m" % max(a, b)], "%d − (−%d) = %d + %d = <b>%d m</b>." % (a, b, a, b, a + b))


def F(a, b): return fr(str(a), str(b))


def unitf(r):
    k = r.randrange(4); b = r.randint(3, 12)
    if k == 0:
        a = r.randint(2, 15)
        if a == b: return None
        return T("A length is measured with the unit %s. The unit fits exactly %d times. How long is it?" % (F(1, b), a), F(a, b), [F(b, a), F(1, a * b), F(a, a + b)], "%d times %s is <b>%s</b>." % (a, F(1, b), F(a, b)))
    if k == 1:
        w = r.randint(2, 9); return T("How many pieces of %s make %d wholes?" % (F(1, b), w), str(w * b), [str(w + b), str(b), str(w * b - w), str(w * b + 1)], "One whole has %d pieces, so %d wholes have %d × %d = <b>%d</b>." % (b, w, w, b, w * b))
    if k == 2:
        a, c = r.sample(range(2, 13), 2); x, y = min(a, c), max(a, c); g = r.choice(["roti", "guava", "chikki", "paratha", "papaya", "sugar cane"])
        return T("One %s is shared equally among %d children, and an equal %s among %d children. In which group does a child get more, and how much is it?" % (g, a, g, c), "The group of %d: %s" % (x, F(1, x)), ["The group of %d: %s" % (y, F(1, y)), "The group of %d: %s" % (y, F(1, x)), "The group of %d: %s" % (x, F(1, y))], "Fewer children, larger shares: <b>%s</b> is more than %s." % (F(1, x), F(1, y)))
    a = r.randint(1, b - 1); m = r.randint(1, b - a)
    if a + m >= b: return None
    return T("An ant sits at %s on a number line and walks on by %d steps of %s. Where is it now?" % (F(a, b), m, F(1, b)), F(a + m, b), [F(a + m, b + m), F(a * m if a * m not in (a + m, 0) else a + m + 1, b), F(a + m, 2 * b)], "%d + %d = %d steps of %s: <b>%s</b>." % (a, m, a + m, F(1, b), F(a + m, b)))


def equi(r):
    a = r.randint(4, 12); k = r.randrange(4)
    if k == 0:
        return T("B and C are the top corners of the walls of a house. The point A of the roof should be %d cm from B and %d cm from C. How do you find A?" % (a, a), "Draw an arc of radius %d cm around B and one around C" % a,
                 ["Draw one circle of radius %d cm around the middle of BC" % a, "Draw a line of %d cm straight up from B" % a, "Draw an arc of radius %d cm around B only" % (2 * a)], "Every point of an arc round B is %d cm from B, and the same holds for C. A lies where <b>both arcs</b> meet." % a)
    if k == 1:
        d = r.randint(3, 2 * a - 1); return T("Points B and C are %d cm apart. Around each one a full circle of radius %d cm is drawn. In how many points do the circles meet?" % (d, a), "2", ["1", "0", "4"], "The centres are closer than %d + %d = %d cm, so the circles cross in <b>2</b> points, one on each side of BC." % (a, a, 2 * a))
    if k == 2:
        s, w = r.randint(3, 9), r.randint(10, 14); return T("A wavy line is made of half circles. Each half circle is %d cm wide. How far do you open the compass?" % (2 * s), "%d cm" % s, ["%d cm" % (2 * s), "%d cm" % (4 * s), "%d cm" % (s + 1)], "The width is the diameter, and the compass is opened to the radius: %d ÷ 2 = <b>%d cm</b>." % (2 * s, s))
    x = r.randint(12, 78)
    if x == 45: return None
    return T("The diagonal of a rectangle cuts a corner into two angles. One of them is %d°. How large is the other one?" % x, "%d°" % (90 - x), ["%d°" % x, "%d°" % (180 - x), "%d°" % (100 - x)], "The corner of a rectangle is 90°, so 90 − %d = <b>%d°</b>." % (x, 90 - x))
