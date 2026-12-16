# -*- coding: utf-8 -*-
"""KS2 SATs Paper 1 (arithmetic): 11 question types in the style of the test, with the usual written methods.
Wrong answers come from the mistakes children really make (missing carries, the lost zero in a quotient,
adding the denominators, working left to right ...)."""
from fractions import Fraction as Fr
from math import gcd
from sci_common import lesson
from uk_11p_ma import fr, frp, TIER
from uk_11p_vr import mcq


# ------------------------------------------------------------ number helpers
def ds(x):
    """exact decimal with thousands commas: 12,345.067 (x may be int, str or Fraction)"""
    x = Fr(x)
    neg = x < 0
    x = abs(x)
    w = x.numerator // x.denominator
    r = x - w
    s = "{:,}".format(w)
    if r:
        dg = ""
        while r and len(dg) < 6:
            r *= 10
            d = int(r)
            dg += str(d)
            r -= d
        s += "." + dg
    return ("−" if neg else "") + s


def dp(x):
    """number of decimal places of an exact decimal"""
    x, n = Fr(x), 0
    while x.denominator != 1:
        x *= 10
        n += 1
        if n > 8:
            return 99          # not a terminating decimal
    return n


def pad(x, m):
    s = ds(x)
    k = dp(x)
    return s + ("." if k == 0 and m else "") + "0" * (m - k)


def steps(a, b):
    """the steps of short or long division, showing the zeros"""
    cur, out, started = 0, [], False
    for ch in str(a):
        cur = cur * 10 + int(ch)
        q = cur // b
        if not started and q == 0:
            continue
        started = True
        r = cur - q * b
        out.append("%s ÷ %d = %d%s" % (ds(cur), b, q, " r %d" % r if r else ""))
        cur = r
    return "; ".join(out)


def D(s):
    return Fr(str(s))


def ok(*xs):
    """keep wrong answers that are positive, different and sensible"""
    out = []
    for x in xs:
        if x is None:
            continue
        if isinstance(x, (int, Fr)) and x <= 0:
            continue
        out.append(x)
    return out


def W(xs, fmt=ds):
    return [fmt(x) for x in ok(*xs)]


def digs(n):
    return [int(c) for c in str(n)][::-1]


def no_carry_add(*ns):
    L = max(len(str(n)) for n in ns)
    out = 0
    for i in range(L):
        s = sum((digs(n)[i] if i < len(str(n)) else 0) for n in ns)
        out += (s % 10) * 10 ** i
    return out


def abs_sub(a, b):
    """the 'take the smaller digit from the larger' mistake"""
    da, db = digs(a), digs(b)
    out = 0
    for i in range(len(da)):
        y = db[i] if i < len(db) else 0
        out += abs(da[i] - y) * 10 ** i
    return out


def borrow_places(a, b):
    da, db, c, out = digs(a), digs(b), 0, []
    for i in range(len(da)):
        y = (db[i] if i < len(db) else 0) + c
        c = 1 if da[i] < y else 0
        if c:
            out.append(i)
    return out


def carry_places(a, b):
    da, db, c, out = digs(a), digs(b), 0, []
    for i in range(max(len(da), len(db))):
        s = (da[i] if i < len(da) else 0) + (db[i] if i < len(db) else 0) + c
        c = s // 10
        if c:
            out.append(i)
    return out


def smul(a, b, mode="ok"):
    """short multiplication of a by one digit b, with a typical slip"""
    c, out, p10 = 0, 0, 1
    for d in digs(a):
        p = (d + c) * b if mode == "addfirst" else d * b + c
        out += (p % 10) * p10
        c = 0 if mode == "nocarry" else p // 10
        p10 *= 10
    if mode != "dropfinal":
        out += c * p10
    return out


def frac_parts(x):
    """Fraction -> (whole, num, den)"""
    w = x.numerator // x.denominator
    return w, x.numerator - w * x.denominator, x.denominator


def mx(w, n, d):
    """a mixed number written as given"""
    return ("%d " % w if w else "") + frp(n, d)


def B(s):
    return "Calculate <b>%s</b>" % s


TIERS5 = lambda lv: min(int(lv * 5), 4)


# ============================================================ 1. addition and subtraction
def add_sub(G):
    def size(R, lv, lo=None):
        k = TIER(lv, (3, 4), (4, 4), (4, 5), (5, 6), (6, 7))
        n = R.randint(*k)
        return R.randint(10 ** (n - 1) + 1, 10 ** n - 1)

    def one(R, lv):
        k = R.choice(TIER(lv, ("add", "sub", "add"), ("add", "sub", "sub0", "mental"), ("add", "sub", "sub0", "add3", "missing"),
                          ("add", "sub", "sub0", "add3", "missing", "mental"), ("add", "sub", "sub0", "add3", "missing", "sub")))
        if k in ("add", "add3"):
            ns = [size(R, lv), size(R, lv)]
            if k == "add3":
                ns.append(R.randint(10, 999))
            if R.random() < 0.3 and lv > 0.3:
                ns[1] = R.randint(100, 9999)
            if not carry_places(ns[0], ns[1]):
                return None
            ans = sum(ns)
            cps = carry_places(ns[0], ns[1])
            wr = [no_carry_add(*ns), ans - 10 ** R.choice(cps + [cps[0]]), ans + 10 ** (max(cps) + 1)]
            if len(str(ns[0])) != len(str(ns[-1])):
                big, small = ns[0], ns[-1]
                wr.append(sum(ns[:-1]) + small * 10 ** (len(str(big)) - len(str(small))) if k == "add" else None)
            wr += [ans + 100, ans - 1000, ans + 10]
            q = " + ".join(ds(n) for n in ns)
            return mcq(B(q), ds(ans), W(wr),
                       "Write the numbers in columns with the ones lined up, add from the right and carry when a column makes 10 or more: "
                       "%s = <b>%s</b>." % (q, ds(ans)))
        if k in ("sub", "sub0"):
            if k == "sub0":
                a = R.choice(TIER(lv, (1000, 2000, 5000), (10000, 20000, 50000), (100000, 60000, 300000, 10000),
                                  (100000, 500000, 1000000, 250000), (1000000, 600000, 700000, 2500000)))
                b = R.randint(a // 10 + 1, a - a // 10)
                if b % 10 == 0:
                    b += R.randint(1, 9)
            else:
                a = size(R, lv)
                b = R.randint(a // 5, a - 1)
            bp = borrow_places(a, b)
            if not bp:
                return None
            ans = a - b
            wr = [abs_sub(a, b), ans + 10 ** R.choice(bp), ans + 10 ** max(bp), ans - 10 ** min(bp), ans + 1000, ans - 100, a + b]
            return mcq(B("%s − %s" % (ds(a), ds(b))), ds(ans), W(wr),
                       "Line up the columns and subtract from the right, exchanging from the next column when the top digit is too small%s. "
                       "%s − %s = <b>%s</b>. Check: %s + %s = %s." % (
                           " (exchanging across the zeros)" if any(digs(a)[i] == 0 and i - 1 in bp for i in range(1, len(str(a)))) else "",
                           ds(a), ds(b), ds(ans), ds(ans), ds(b), ds(a)))
        if k == "mental":
            p = 10 ** R.choice(TIER(lv, (2, 3), (3, 3, 4), (3, 4, 5), (4, 5)))
            a = R.randint(11, 99) * 10 ** R.randint(1, 3) + R.randint(0, 9) * p
            b = R.randint(1, 9) * p
            if R.random() < 0.5:
                ans = a + b
                q = "%s + %s" % (ds(a), ds(b))
                wr = [a + b * 10, a + b // 10, ans + p * 10, ans - p]
            else:
                if a <= b:
                    return None
                ans = a - b
                q = "%s − %s" % (ds(a), ds(b))
                wr = [a - b * 10, a - b // 10, ans - p * 10, ans + p]
            u = {100: "hundred", 1000: "thousand", 10000: "ten thousand", 100000: "hundred thousand"}[p]
            return mcq(B(q), ds(ans), W(wr), "%s is %d %s%s, so %s %d %s%s: %s = <b>%s</b>." % (
                ds(b), b // p, u, "" if b // p == 1 else "s", "add" if "+" in q else "take away", b // p, u, "" if b // p == 1 else "s", q, ds(ans)))
        # missing number
        a = size(R, max(lv, 0.4))
        b = size(R, max(lv - 0.2, 0.3))
        form = R.choice(("x+b", "a-x", "x-b"))
        if form == "x+b":
            tot = a + b
            q, ans = "□ + %s = %s" % (ds(b), ds(tot)), a
            wr = [tot + b, a + 10, a - 100, abs_sub(tot, b)]
            e = "Use the inverse: %s − %s = <b>%s</b>." % (ds(tot), ds(b), ds(a))
        elif form == "a-x":
            big = a + b
            q, ans = "%s − □ = %s" % (ds(big), ds(b)), a
            wr = [big + b, a + 10, a - 10, abs_sub(big, b)]
            e = "The missing number is the difference: %s − %s = <b>%s</b>." % (ds(big), ds(b), ds(a))
        else:
            q, ans = "□ − %s = %s" % (ds(b), ds(a)), a + b
            wr = [abs(a - b), a + b + 10, a + b - 100, no_carry_add(a, b)]
            e = "Use the inverse: %s + %s = <b>%s</b>." % (ds(a), ds(b), ds(a + b))
        return mcq("What number goes in the box?<br><b>%s</b>" % q, ds(ans), W(wr), e)

    sets = G.sets([(6, one)] + V.addsub())
    body = lesson(
        "<p>The arithmetic paper always starts with additions and subtractions of whole numbers, some small enough to do in your head and "
        "some that need the <b>column method</b>. Line up the ones, add or subtract from the right, and carry or exchange carefully.</p>"
        "<p>When the top number has zeros (such as 10,000 − 3,452), you must exchange across the zeros. Check every subtraction by adding.</p>",
        [("48,365 + 7,958", ["Line up the ones: 8 + 5 = 13, write 3 carry 1.", "Keep going left: 6 + 5 + 1 = 12, 3 + 9 + 1 = 13, 8 + 7 + 1 = 16, 4 + 1 = 5."], "56,323"),
         ("10,000 − 3,452", ["Exchange across the zeros: 10,000 = 9 thousands, 9 hundreds, 9 tens and 10 ones.", "10 − 2 = 8, 9 − 5 = 4, 9 − 4 = 5, 9 − 3 = 6."], "6,548")],
        ["Taking the smaller digit away from the larger one instead of exchanging.",
         "Forgetting to add the carried digit.",
         "Lining the numbers up from the left when they have different numbers of digits."])
    return dict(short="Addition and Subtraction", title="KS2 SATs Arithmetic: Column Addition and Subtraction",
                meta="KS2 SATs arithmetic practice: 1000 addition and subtraction questions with column methods, exchanging across zeros and missing numbers, with every answer explained.",
                kb="Line up the ones, then carry or exchange",
                ks="Use the column method for big numbers and check each subtraction by adding the answer back on.",
                std="Add and subtract whole numbers with more than 4 digits, using formal written methods (columnar addition and subtraction) and mental methods, including missing number problems",
                body=body, sets=sets,
                faq=[("How many marks are these questions worth?", "In the arithmetic paper most calculations are worth 1 mark. A correct answer is all that counts, so check it."),
                     ("Do I have to show the column method?", "No, but writing it out stops most mistakes, especially with carrying and exchanging."),
                     ("How do I subtract from a number like 10,000?", "Exchange across the zeros: 10,000 is 9 thousands, 9 hundreds, 9 tens and 10 ones. Then subtract column by column.")])


# ============================================================ 2. x and / by 10, 100 and 1,000
PW = {10: "10", 100: "100", 1000: "1,000"}
PN = {10: 1, 100: 2, 1000: 3}


def tens(G):
    def num(R, lv, whole):
        if whole:
            return Fr(R.choice((R.randint(2, 99), R.randint(101, 999), R.randint(1001, 9999), R.randint(11, 99) * 10)))
        k = R.choice(TIER(lv, (1,), (1, 2), (1, 2, 3), (2, 3)))
        n = R.randint(1, 9999) if k > 1 else R.randint(1, 999)
        x = Fr(n, 10 ** k)
        return x if x.denominator > 1 else None

    def one(R, lv):
        k = R.choice(TIER(lv, ("mul", "div"), ("mul", "div", "mult"), ("mul", "div", "mult", "missing"), ("div", "mult", "missing", "mul")))
        p = R.choice((10, 100, 1000))
        if k in ("mul", "div"):
            x = num(R, lv, R.random() < 0.4)
            if x is None:
                return None
            ans = x * p if k == "mul" else x / p
            if dp(ans) > 3 or ans >= 10 ** 7:
                return None
            others = [x * q if k == "mul" else x / q for q in (10, 100, 1000, 10000) if q != p] + [x / p if k == "mul" else x * p]
            wr = [o for o in others if dp(o) <= 4]
            if k == "mul" and x.denominator > 1:
                wr.insert(0, None)
                bad = ds(x) + "0" * PN[p]          # the 'add zeros' mistake: 4.2 × 100 = 4.200
                wrs = [bad] + W(wr)
            else:
                wrs = W(wr)
            sym = "×" if k == "mul" else "÷"
            e = ("%s the digits %d place%s to the %s: %s %s %s = <b>%s</b>." % (
                "Multiplying by %s moves" % PW[p] if k == "mul" else "Dividing by %s moves" % PW[p], PN[p], "" if PN[p] == 1 else "s",
                "left" if k == "mul" else "right", ds(x), sym, PW[p], ds(ans)))
            if k == "mul" and x.denominator > 1:
                e += " Do not just add zeros to the end of a decimal."
            return mcq(B("%s %s %s" % (ds(x), sym, PW[p])), ds(ans), wrs, e)
        if k == "mult":
            a = R.randint(2, 12) * 10 ** R.randint(1, 3)
            b = R.randint(2, 9) * 10 ** R.randint(1, 2)
            if R.random() < 0.5:
                ans = a * b
                if ans > 10 ** 7:
                    return None
                fa, fb = a // 10 ** (len(str(a)) - len(str(a).rstrip("0"))), b // 10 ** (len(str(b)) - len(str(b).rstrip("0")))
                z = len(str(a)) - len(str(a).rstrip("0")) + len(str(b)) - len(str(b).rstrip("0"))
                return mcq(B("%s × %s" % (ds(a), ds(b))), ds(ans), W([ans // 10, ans * 10, ans // 100, fa * fb * 10 ** (z - 1)]),
                           "Multiply the non-zero parts: %d × %d = %d. Then put back the %d zeros: <b>%s</b>." % (fa, fb, fa * fb, z, ds(ans)))
            c = a * b
            if c > 10 ** 7:
                return None
            tz = lambda n: len(str(n)) - len(str(n).rstrip("0"))
            z = min(tz(b), tz(c))
            return mcq(B("%s ÷ %s" % (ds(c), ds(b))), ds(a), W([a * 10, a // 10 if a % 100 == 0 else a * 100, Fr(a, 10)]),
                       "Take %d zero%s off both numbers: %s ÷ %s = <b>%s</b>. Check: %s × %s = %s." % (
                           z, "" if z == 1 else "s", ds(c // 10 ** z), ds(b // 10 ** z), ds(a), ds(a), ds(b), ds(c)))
        # missing number
        x = num(R, lv, R.random() < 0.3)
        if x is None:
            return None
        form = R.choice(("xp", "ap", "xd", "ad"))
        if form == "xp":
            y = x * p
            q, ans, wr = "□ × %s = %s" % (PW[p], ds(y)), x, [y / 10 if p != 10 else y / 100, x * 10, y * p]
        elif form == "ap":
            y = x * p
            if dp(y) > 3:
                return None
            q, ans, wr = "%s × □ = %s" % (ds(x), ds(y)), Fr(p), [Fr(q2) for q2 in (10, 100, 1000, 10000) if q2 != p]
        elif form == "xd":
            y = x / p
            if dp(y) > 3:
                return None
            q, ans, wr = "□ ÷ %s = %s" % (PW[p], ds(y)), x, [y / p, x * 10, x / 10]
        else:
            y = x / p
            if dp(y) > 3:
                return None
            q, ans, wr = "%s ÷ □ = %s" % (ds(x), ds(y)), Fr(p), [Fr(q2) for q2 in (10, 100, 1000, 10000) if q2 != p]
        return mcq("What number goes in the box?<br><b>%s</b>" % q, ds(ans), W(wr),
                   "Count how many places the digits move, or use the inverse. The missing number is <b>%s</b>." % ds(ans))

    sets = G.sets([(6, one)] + V.tens())
    body = lesson(
        "<p>Multiplying by 10, 100 or 1,000 moves every digit 1, 2 or 3 places to the <b>left</b>, so the number gets bigger. "
        "Dividing moves the digits to the <b>right</b>. The decimal point does not move; zeros fill empty places.</p>"
        "<p>For questions like 300 × 40, multiply the non-zero digits (3 × 4 = 12) and then put back all the zeros.</p>",
        [("4.07 × 100", ["The digits move 2 places to the left.", "4.07 becomes 407."], "407"),
         ("56 ÷ 1,000", ["The digits move 3 places to the right.", "56 becomes 0.056."], "0.056"),
         ("300 × 40", ["3 × 4 = 12.", "There are 3 zeros, so 12 becomes 12,000."], "12,000")],
        ["Adding zeros to the end of a decimal (4.2 × 100 is not 4.200).",
         "Moving the digits the wrong way.",
         "Moving the digits too many or too few places."])
    return dict(short="Multiplying and Dividing by 10, 100 and 1,000", title="KS2 SATs Arithmetic: Multiplying and Dividing by 10, 100 and 1,000",
                meta="KS2 SATs arithmetic practice: 1000 questions on multiplying and dividing whole numbers and decimals by 10, 100 and 1,000 and by multiples of 10, with answers explained.",
                kb="Move the digits, not the decimal point",
                ks="× 10, 100, 1,000 moves digits 1, 2 or 3 places left; ÷ moves them right. Never just add zeros to a decimal.",
                std="Multiply and divide whole numbers and decimals by 10, 100 and 1,000, and multiply and divide by multiples of 10 using known facts",
                body=body, sets=sets,
                faq=[("Why is 4.2 × 100 not 4.200?", "4.200 is the same as 4.2. Multiplying by 100 must make the number 100 times bigger, so the digits move two places left: 420."),
                     ("How many decimal places can the answer have?", "In the tests, answers to these questions have up to three decimal places, such as 0.056."),
                     ("How do I work out 3,600 ÷ 90?", "Take one zero off both numbers: 360 ÷ 9 = 40.")])


# ============================================================ 3. short multiplication
def short_mul(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("col",), ("col", "col", "mental"), ("col", "col", "mental"), ("col", "col", "big")))
        if k == "mental":
            a, b = R.choice(((25, 4), (125, 8), (50, 2), (250, 4), (99, 1), (101, 1), (19, 1), (49, 1), (75, 4), (15, 2)))
            m = R.randint(3, 12)
            if b == 1:
                ans = a * m
                near = round(a, -1) if a % 10 else a
                q = "%d × %d" % (a, m)
                return mcq(B(q), ds(ans), W([near * m, ans + m, ans - m, ans + 10]),
                           "Round and adjust: %d × %d = %s, then %s %d × %d. %s = <b>%s</b>." % (
                               near, m, ds(near * m), "subtract" if near > a else "add", abs(near - a), m, q, ds(ans)))
            ans = a * b * m
            q = "%d × %d × %d" % (a, m, b)
            return mcq(B(q), ds(ans), W([a * m + b, ans // 10, ans * 10, a * m]),
                       "Multiply in a helpful order: %d × %d = %d, then × %d = <b>%s</b>." % (a, b, a * b, m, ds(ans)))
        n = TIER(lv, 2, 3, 3, 4, 4) if k == "col" else 4
        a = R.randint(10 ** (n - 1) + 1, 10 ** n - 1)
        b = R.randint(TIER(lv, 3, 4, 6, 6, 7), 9)
        ans = a * b
        wr = [w for w in (smul(a, b, "nocarry"), smul(a, b, "addfirst"), smul(a, b, "dropfinal"), ans + b, ans - a, ans + 10 * b, ans - 100)
              if ans / 12 <= w <= ans * 3]
        if smul(a, b, "nocarry") == ans:
            return None
        st, c, parts = digs(a), 0, []
        for i, d in enumerate(st):
            p = d * b + c
            parts.append("%d × %d%s = %d, write %d%s" % (d, b, " + %d" % c if c else "", p, p % 10, " carry %d" % (p // 10) if p // 10 and i < len(st) - 1 else ""))
            c = p // 10
        return mcq(B("%s × %d" % (ds(a), b)), ds(ans), W(wr),
                   "Short multiplication from the ones: " + "; ".join(parts) + (", and write the final %d in front" % c if c else "")
                   + ". The answer is <b>%s</b>." % ds(ans))

    sets = G.sets([(6, one)] + V.whole('mul', lambda R, lv: (R.randint(10 ** (TIER(lv, 2, 3, 3, 4, 4) - 1) + 1, 10 ** TIER(lv, 2, 3, 3, 4, 4) - 1), R.randint(3, 9))))
    body = lesson(
        "<p>Short multiplication multiplies a number by a single digit in one row. Start with the <b>ones</b>, write the ones digit of each answer "
        "and carry the tens into the next column. Add the carry <b>after</b> you multiply.</p>"
        "<p>Some questions are easier in your head: 99 × 6 is 100 × 6 − 6, and 25 × 7 × 4 is 25 × 4 × 7.</p>",
        [("3,647 × 8", ["7 × 8 = 56, write 6 carry 5.", "4 × 8 + 5 = 37, write 7 carry 3.", "6 × 8 + 3 = 51, write 1 carry 5.", "3 × 8 + 5 = 29."], "29,176")],
        ["Adding the carried digit before multiplying instead of after.",
         "Forgetting to write the last carried digit at the front.",
         "Forgetting to carry at all."])
    return dict(short="Short Multiplication", title="KS2 SATs Arithmetic: Short Multiplication",
                meta="KS2 SATs arithmetic practice: 1000 short multiplication questions (up to 4-digit by 1-digit) and mental shortcuts, with every carry explained.",
                kb="Multiply first, then add the carry",
                ks="Work from the ones. Write the ones digit, carry the tens, and add the carry after the next multiplication.",
                std="Multiply numbers up to 4 digits by a one-digit number using the formal written method of short multiplication, and multiply mentally using known facts",
                body=body, sets=sets,
                faq=[("What is short multiplication?", "A written method for multiplying by a one-digit number in a single row, carrying into the next column."),
                     ("Where do I write the carried digits?", "Write them small under the answer line in the next column, then add them after you multiply that column."),
                     ("How can I check my answer?", "Estimate first: 3,647 × 8 is about 3,600 × 8 = 28,800, so 29,176 is sensible.")])


# ============================================================ 4. long multiplication
def long_mul(G):
    def one(R, lv):
        na = TIER(lv, 2, 3, 3, 4, 4)
        a = R.randint(10 ** (na - 1) + 1, 10 ** na - 1)
        b = R.randint(TIER(lv, 12, 13, 15, 21, 24), TIER(lv, 29, 49, 79, 98, 99))
        t, u = b // 10, b % 10
        if u == 0 or t == 0 or a % 10 == 0:
            return None
        ans = a * b
        p1, p2 = a * u, a * t * 10
        wr = [p1 + a * t, p1 + smul(a, t, "nocarry") * 10, ans + 1000, ans - 100, ans + 10 ** (len(str(ans)) - 2), p1 * 10 + a * t]
        return mcq(B("%s × %d" % (ds(a), b)), ds(ans), W(wr),
                   "Long multiplication: %s × %d = %s. %s × %d0 = %s (remember the zero). Add the two rows: %s + %s = <b>%s</b>." % (
                       ds(a), u, ds(p1), ds(a), t, ds(p2), ds(p1), ds(p2), ds(ans)))

    sets = G.sets([(6, one)] + V.whole('mul', lambda R, lv: (R.randint(10 ** (TIER(lv, 2, 3, 3, 4, 4) - 1) + 1, 10 ** TIER(lv, 2, 3, 3, 4, 4) - 1), R.randint(12, TIER(lv, 29, 49, 79, 99, 99)))))
    body = lesson(
        "<p>Long multiplication multiplies by a two-digit number in two rows. First multiply by the <b>ones</b> digit. "
        "Then multiply by the <b>tens</b> digit: write a 0 in the ones column first, because you are really multiplying by a multiple of 10. "
        "Finally add the two rows.</p><p>Estimate before you start: 3,407 × 26 is about 3,400 × 25 = 85,000.</p>",
        [("3,407 × 26", ["3,407 × 6 = 20,442.", "3,407 × 20 = 68,140 (write the 0 first).", "20,442 + 68,140 = 88,582."], "88,582")],
        ["Forgetting the placeholder zero in the second row, so you add 3,407 × 2 instead of 3,407 × 20.",
         "Mixing up the carries from the two rows.",
         "Making a slip when adding the two rows together."])
    return dict(short="Long Multiplication", title="KS2 SATs Arithmetic: Long Multiplication",
                meta="KS2 SATs arithmetic practice: 1000 long multiplication questions up to 4-digit by 2-digit, with the two rows and the placeholder zero shown in every answer.",
                kb="Two rows: the ones, then the tens with a zero",
                ks="Multiply by the ones digit, then by the tens digit with a 0 in the ones column, and add the two rows.",
                std="Multiply multi-digit numbers up to 4 digits by a two-digit whole number using the formal written method of long multiplication",
                body=body, sets=sets,
                faq=[("Why do I write a zero on the second row?", "Because the tens digit is worth ten times as much. In 3,407 × 26 the second row is 3,407 × 20, not 3,407 × 2."),
                     ("How many marks is long multiplication worth?", "In the test it is usually 2 marks. You can get 1 mark for a correct method with one small slip, so show your working."),
                     ("Can I use the grid method?", "Yes, any method that gets the right answer scores, but the formal method is quicker for 4-digit numbers.")])


# ============================================================ 5. short division
def short_div(G):
    def one(R, lv):
        b = R.randint(TIER(lv, 2, 3, 4, 5, 6), TIER(lv, 6, 9, 9, 12, 12))
        if b == 10:
            return None
        n = TIER(lv, 2, 3, 3, 4, 4)
        if 10 ** (n - 1) > 9999 // b:
            n -= 1
        q = R.randint(10 ** (n - 1), min(10 ** n - 1, 9999 // b))
        if R.random() < 0.4 and n >= 2:          # a zero in the answer - the classic trap
            s = list(str(q))
            s[R.randint(1, len(s) - 1)] = "0"
            q = int("".join(s))
        mode = R.choice(TIER(lv, ("exact",), ("exact", "exact", "rem"), ("exact", "rem"), ("exact", "rem", "dec"), ("exact", "rem", "dec")))
        a = q * b
        if a < 100:
            return None
        nz = int(str(q).replace("0", "") or 0) if "0" in str(q) else None
        if mode == "exact":
            return mcq(B("%s ÷ %d" % (ds(a), b)), ds(q), W([nz, q + 1, q - 1, q * 10, q + 10]),
                       "Short division from the left: %s. %sThe answer is <b>%s</b>. Check: %s × %d = %s." % (
                           steps(a, b), "When %d does not go in, write 0 in the answer and carry the digit on. " % b if nz else "",
                           ds(q), ds(q), b, ds(a)))
        if mode == "rem":
            r = R.randint(1, b - 1)
            a += r
            ans = "%s r %d" % (ds(q), r)
            wr = ["%s r %d" % (ds(q), r + 1 if r + 1 < b else r - 1), "%s r %d" % (ds(q + 1), r), "%s r %d" % (ds(nz), r) if nz else None,
                  "%s r %d" % (ds(q - 1), r + b) if q > 1 else None, ds(q)]
            return mcq(B("%s ÷ %d" % (ds(a), b)), ans, [w for w in wr if w],
                       "%s. So %s × %d = %s and %s is left over: <b>%s</b>. The remainder must be less than %d." % (
                           steps(a, b), ds(q), b, ds(q * b), r, ans, b))
        # answer as a decimal: divide by 2, 4, 5 or 8 and carry into tenths
        b = R.choice((2, 4, 5, 8))
        r = R.randint(1, b - 1)
        a = q * b + r
        ans = Fr(a, b)
        if a < 100 or a > 9999:
            return None
        return mcq(B("%s ÷ %d" % (ds(a), b)) + "<br>Give your answer as a decimal.", ds(ans),
                   W([Fr(q) + Fr(r, 10), Fr(q) + Fr(r, 100), ans + 1, ans - Fr(1, 10) if dp(ans) == 1 else ans + Fr(1, 100)]),
                   "%s ÷ %d = %s remainder %d. Carry on dividing into the tenths: %d ÷ %d = %s, so the answer is <b>%s</b>. It is not %s." % (
                       ds(a), b, ds(q), r, r, b, ds(Fr(r, b)), ds(ans), ds(Fr(q) + Fr(r, 10))))

    sets = G.sets([(6, one)] + V.whole('div', lambda R, lv: (lambda b: (R.randint(TIER(lv, 12, 21, 101, 101, 201), 9999 // b) * b, b))(R.randint(TIER(lv, 2, 3, 4, 5, 6), TIER(lv, 6, 9, 9, 12, 12)))))
    body = lesson(
        "<p>Short division divides by a single digit (or by 11 or 12). Work from the <b>left</b>: how many times does the divisor go into the first digit? "
        "Write that above, and carry any remainder to the next digit.</p>"
        "<p>If the divisor does not go into a digit, write <b>0</b> in the answer. Forgetting this zero is the most common mistake.</p>",
        [("4,872 ÷ 8", ["8 into 4 does not go, carry 4: 48 ÷ 8 = 6.", "8 into 7 does not go: write 0, carry 7.", "72 ÷ 8 = 9."], "609"),
         ("2,159 ÷ 6", ["6 into 21 = 3 r 3; 35 ÷ 6 = 5 r 5; 59 ÷ 6 = 9 r 5."], "359 r 5")],
        ["Leaving out the 0 when the divisor does not go into a digit (609, not 69).",
         "Getting a remainder bigger than the divisor.",
         "Writing a remainder as a decimal digit (17 r 3 is not 17.3)."])
    return dict(short="Short Division", title="KS2 SATs Arithmetic: Short Division",
                meta="KS2 SATs arithmetic practice: 1000 short division questions with zeros in the answer, remainders and decimal answers, with every step explained.",
                kb="Write the 0 when it does not go",
                ks="Divide from the left and carry each remainder. A remainder is always smaller than the number you divide by.",
                std="Divide numbers up to 4 digits by a one-digit number using the formal written method of short division and interpret remainders",
                body=body, sets=sets,
                faq=[("Why is 4,872 ÷ 8 not 69?", "Because 8 does not go into 7, so you must write 0 in the tens place: the answer is 609. Check: 609 × 8 = 4,872."),
                     ("How do I write a remainder?", "Write r and the number left over, such as 359 r 5. The test may also ask for the remainder as a fraction or decimal."),
                     ("Why is 17 r 3 not 17.3?", "17 r 3 ÷ 4 means 3 quarters are left, which is 17.75. A remainder is not the decimal digit.")])


# ============================================================ 6. long division
def long_div(G):
    def one(R, lv):
        b = R.randint(TIER(lv, 11, 12, 13, 15, 18), TIER(lv, 19, 29, 39, 59, 99))
        q = R.randint(TIER(lv, 11, 21, 41, 101, 120), TIER(lv, 99, 99, 199, 399, 499))
        if q * b > 9999:
            return None
        if R.random() < 0.3 and q >= 100:
            s = list(str(q))
            s[1] = "0"
            q = int("".join(s))
        a = q * b
        mode = R.choice(TIER(lv, ("exact",), ("exact",), ("exact", "exact", "rem"), ("exact", "rem", "frac"), ("exact", "frac", "rem")))
        nz = int(str(q).replace("0", "")) if "0" in str(q) else None
        if mode == "exact":
            e = "Divide, multiply, subtract, bring down: %s. The answer is <b>%s</b>. Check: %s × %d = %s." % (steps(a, b), ds(q), ds(q), b, ds(a))
            return mcq(B("%s ÷ %d" % (ds(a), b)), ds(q), W([nz, q + 1, q - 1, q + 10, q * 10, q - 10]), e)
        r = R.randint(1, b - 1)
        a += r
        if mode == "rem":
            ans = "%s r %d" % (ds(q), r)
            return mcq(B("%s ÷ %d" % (ds(a), b)), ans,
                       ["%s r %d" % (ds(q + 1), r), "%s r %d" % (ds(q - 1), r + b), "%s r %d" % (ds(q), (r + 3) % b or 1), "%s r %d" % (ds(nz), r) if nz else "%s r %d" % (ds(q + 10), r)],
                       "%s. So %d × %s = %s and %s − %s = %d, giving <b>%s</b>." % (steps(a, b), b, ds(q), ds(b * q), ds(a), ds(b * q), r, ans))
        fx = Fr(r, b)
        ans = fr(q + fx)
        wr = ["%s r %d" % (ds(q), r), fr(q + Fr(b - r, b)) if Fr(b - r, b) != fx else None, fr(q + 1 + fx), fr(q + Fr(r, 10)) if r < 10 and Fr(r, 10) != fx else fr(q - 1 + fx)]
        return mcq(B("%s ÷ %d" % (ds(a), b)) + "<br>Give any remainder as a fraction in its simplest form.", ans, [w for w in wr if w],
                   "%s ÷ %d = %s remainder %d. The remainder is %d out of %d, so the fraction is %s%s. The answer is <b>%s</b>." % (
                       ds(a), b, ds(q), r, r, b, frp(r, b), " = %s" % fr(fx) if fx.denominator != b else "", ans))

    sets = G.sets([(6, one)] + V.whole('div', lambda R, lv: (lambda b: (R.randint(TIER(lv, 11, 21, 41, 101, 101), 9999 // b) * b, b))(R.randint(TIER(lv, 11, 12, 13, 15, 18), TIER(lv, 19, 29, 39, 59, 99)))))
    body = lesson(
        "<p>Long division divides by a two-digit number. It helps to write a short list of <b>multiples</b> of the divisor first "
        "(for 24: 24, 48, 72, 96, 120 ...). Then work from the left: divide, multiply, subtract, bring down the next digit.</p>"
        "<p>The test may ask you to give a remainder as a whole number, as a fraction or as a decimal.</p>",
        [("7,488 ÷ 24", ["24 into 74 = 3 (72), remainder 2. Bring down 8: 28.", "24 into 28 = 1, remainder 4. Bring down 8: 48.", "24 into 48 = 2."], "312"),
         ("4,621 ÷ 12 (remainder as a fraction)", ["4,621 ÷ 12 = 385 remainder 1.", "1 out of 12 is 1/12."], "385 1/12")],
        ["Forgetting a 0 in the answer when the divisor does not go in.",
         "Bringing down two digits at once.",
         "Writing the remainder over the wrong number (it goes over the divisor)."])
    return dict(short="Long Division", title="KS2 SATs Arithmetic: Long Division",
                meta="KS2 SATs arithmetic practice: 1000 long division questions dividing by 2-digit numbers, with remainders as whole numbers and fractions, and every step explained.",
                kb="Divide, multiply, subtract, bring down",
                ks="List the multiples of the divisor first. A remainder can be written as a fraction: the remainder over the divisor.",
                std="Divide numbers up to 4 digits by a two-digit whole number using the formal written method of long division, and interpret remainders as whole number remainders or fractions",
                body=body, sets=sets,
                faq=[("How many marks is long division worth?", "Usually 2 marks. A correct method with one small slip can still get 1 mark."),
                     ("How do I write a remainder as a fraction?", "Put the remainder over the number you divided by, then simplify: 385 r 4 ÷ 12 gives 385 4/12 = 385 1/3."),
                     ("Can I use short division for 2-digit divisors?", "Yes, if you can do it accurately. Long division keeps the subtractions on the page, which helps with bigger divisors.")])


# ============================================================ 7. order of operations, squares and cubes
def order_ops(G):
    def one(R, lv):
        t = R.choice(TIER(lv, ("ab_c", "a_bc", "par"), ("ab_c", "a_bc", "par", "sq", "div"), ("a_bc", "par", "sq", "cube", "div", "two"),
                          ("par", "sq", "cube", "two", "pow2", "four", "div"), ("cube", "two", "pow2", "four", "bsq", "parsq", "pdiv")))
        a, b, c, d = R.randint(2, 12), R.randint(2, 12), R.randint(2, 12), R.randint(2, 30)
        if t == "ab_c":
            a = R.randint(5, 60)
            s, v, wr = "%d + %d × %d" % (a, b, c), a + b * c, [(a + b) * c]
        elif t == "a_bc":
            a = R.randint(b * c + 1, b * c + 80)
            s, v, wr = "%d − %d × %d" % (a, b, c), a - b * c, [(a - b) * c]
        elif t == "par":
            if R.random() < 0.5:
                s, v, wr = "(%d + %d) × %d" % (a * 3, b, c), (a * 3 + b) * c, [a * 3 + b * c]
            else:
                b2 = R.randint(1, a * 3 - 1)
                s, v, wr = "%d × (%d − %d)" % (c, a * 3, b2), c * (a * 3 - b2), [c * a * 3 - b2]
        elif t == "div":
            s, v, wr = "%d + %d ÷ %d" % (d, b * c, c), d + b, [(d + b * c) / c if (d + b * c) % c == 0 else d + b * c - c]
        elif t == "pdiv":
            tot = b * c
            x = R.randint(1, tot - 1)
            s, v, wr = "(%d + %d) ÷ %d" % (x, tot - x, c), b, [x + (tot - x) / c if (tot - x) % c == 0 else tot - c]
        elif t == "sq":
            a = R.randint(2, 12)
            s, v, wr = "%d² + %d" % (a, d), a * a + d, [2 * a + d, a + d, (a + d) ** 2 if (a + d) < 20 else None]
        elif t == "cube":
            a = R.randint(2, 6)
            if R.random() < 0.5:
                s, v, wr = "%d³ + %d" % (a, d), a ** 3 + d, [3 * a + d, a * a + d, a ** 3 * d]
            else:
                d = R.randint(1, a ** 3 - 1)
                s, v, wr = "%d³ − %d" % (a, d), a ** 3 - d, [3 * a - d if 3 * a > d else None, a * a - d if a * a > d else None, a ** 3 + d, (a - d) ** 3 if a > d else None]
        elif t == "two":
            s, v, wr = "%d × %d + %d × %d" % (a, b, c, d), a * b + c * d, [(a * b + c) * d, a * (b + c) * d, a * b + c + d]
        elif t == "pow2":
            a, b = R.randint(2, 10), R.randint(2, 5)
            s, v, wr = "%d² + %d³" % (a, b), a * a + b ** 3, [2 * a + 3 * b, a * a + b * b, (a + b) ** 2]
        elif t == "four":
            x = R.randint(b * c + 5, b * c + 90)
            s, v, wr = "%d − %d × %d + %d" % (x, b, c, d), x - b * c + d, [(x - b) * c + d, x - b * c - d, x - (b * c + d)]
        elif t == "bsq":
            a = R.randint(2, 9)
            x = R.randint(b * a * a + 1, b * a * a + 150)
            s, v, wr = "%d − %d × %d²" % (x, b, a), x - b * a * a, [(x - b) * a * a, x - (b * a) ** 2, x - b * 2 * a]
        else:
            a, b = R.randint(6, 15), R.randint(1, 5)
            if a <= b:
                return None
            s, v, wr = "(%d − %d)²" % (a, b), (a - b) ** 2, [a * a - b * b, 2 * (a - b), (a - b) * 2 + 1]
        if v != int(v) or v <= 0:
            return None
        v = int(v)
        wr = [int(w) for w in wr if w is not None and w == int(w) and w > 0 and w != v]
        wr += [v + 1, v - 1, v + 10, v * 2]
        sq = "²" in s or "³" in s
        e = "Use the order of operations (BIDMAS): brackets first, then %s× and ÷, then + and −. %s = <b>%s</b>." % (
            "powers (² means × itself, ³ means × itself three times), then " if sq else "", s, ds(v))
        return mcq(B(s), ds(v), W(wr), e)

    sets = G.sets([(6, one)] + V.orderops())
    body = lesson(
        "<p>When a calculation has more than one operation, the order matters. Use <b>BIDMAS</b>: Brackets, Indices (powers), "
        "Division and Multiplication, then Addition and Subtraction.</p>"
        "<p>5² means 5 × 5 = 25 (a square number). 4³ means 4 × 4 × 4 = 64 (a cube number). It does not mean 5 × 2 or 4 × 3.</p>",
        [("50 − 15 × 3", ["Multiply first: 15 × 3 = 45.", "Then subtract: 50 − 45 = 5."], "5"),
         ("6² + 2³", ["6² = 36 and 2³ = 8.", "36 + 8 = 44."], "44")],
        ["Working from left to right: 50 − 15 × 3 is not 35 × 3.",
         "Reading 5² as 5 × 2 or 4³ as 4 × 3.",
         "Ignoring the brackets."])
    return dict(short="Order of Operations, Squares and Cubes", title="KS2 SATs Arithmetic: Order of Operations, Squares and Cubes",
                meta="KS2 SATs arithmetic practice: 1000 questions on the order of operations (BIDMAS), brackets, square numbers and cube numbers, with answers explained.",
                kb="Brackets, powers, × and ÷, then + and −",
                ks="Do not work left to right. 5² is 5 × 5 and 4³ is 4 × 4 × 4.",
                std="Use knowledge of the order of operations to carry out calculations involving the four operations, and calculate square numbers and cube numbers",
                body=body, sets=sets,
                faq=[("What does BIDMAS stand for?", "Brackets, Indices, Division and Multiplication, Addition and Subtraction. Division and multiplication have the same priority."),
                     ("What is 5²?", "5 squared, which is 5 × 5 = 25."),
                     ("What is 3³?", "3 cubed, which is 3 × 3 × 3 = 27.")])


# ============================================================ fractions helpers
def pick_frac(R, dens):
    d = R.choice(dens)
    n = R.randint(1, d - 1)
    while gcd(n, d) != 1:
        n = R.randint(1, d - 1)
    return Fr(n, d)


def fs(x):
    """a simplified fraction or mixed number"""
    return fr(x)


def FW(xs, ans):
    out, seen = [], {ans}
    for x in xs:
        if x is None:
            continue
        x = Fr(x)
        if x <= 0 or x in seen:
            continue
        seen.add(x)
        out.append(fs(x))
    return out


def shows(x):
    """a fraction or mixed number written as given (already simplest)"""
    w, n, d = frac_parts(x)
    return mx(w, n, d) if n else str(w)


# ============================================================ 8. adding and subtracting fractions
def add_frac(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("same", "rel"), ("same", "rel", "rel"), ("rel", "unrel", "whole"), ("unrel", "mixed", "whole", "rel"),
                          ("mixed", "mixed", "unrel", "three", "whole")))
        op = R.choice(("+", "−"))
        if k == "same":
            d = R.randint(5, 12)
            a, b = Fr(R.randint(1, d - 1), d), Fr(R.randint(1, d - 1), d)
            if op == "−" and a <= b:
                a, b = b, a
            if a == b:
                return None
            s = "%s %s %s" % (frp(a.numerator * d // a.denominator, d), op, frp(b.numerator * d // b.denominator, d))
            ans = a + b if op == "+" else a - b
            na, nb = a * d, b * d
            wr = [Fr(int(na + nb), 2 * d) if op == "+" else Fr(int(na + nb), d), ans + Fr(1, d), ans - Fr(1, d), ans + 1]
            e = "The denominators are the same, so %s the numerators: %s. Answer: <b>%s</b>." % ("add" if op == "+" else "subtract",
                                                                                              frp(int(na + nb) if op == "+" else int(na - nb), d), fs(ans))
        elif k in ("rel", "unrel"):
            if k == "rel":
                d1 = R.choice((2, 3, 4, 5))
                d2 = d1 * R.choice((2, 3, 4)) if d1 < 5 else 10
            else:
                d1, d2 = R.choice(((3, 4), (2, 5), (3, 5), (4, 5), (4, 6), (6, 8), (4, 10), (5, 6), (3, 8), (6, 9), (8, 12), (9, 12),
                                   (6, 10), (2, 7), (3, 7), (5, 8), (10, 12), (4, 9), (2, 9), (3, 10), (2, 3)))
            a, b = pick_frac(R, (d1,)), pick_frac(R, (d2,))
            if R.random() < 0.5:
                a, b = b, a
            if op == "−" and a <= b:
                a, b = b, a
            if a == b:
                return None
            ans = a + b if op == "+" else a - b
            L = a.denominator * b.denominator // gcd(a.denominator, b.denominator)
            s = "%s %s %s" % (frp(a.numerator, a.denominator), op, frp(b.numerator, b.denominator))
            bad1 = Fr(a.numerator + b.numerator, a.denominator + b.denominator) if op == "+" else (
                Fr(abs(a.numerator - b.numerator), abs(a.denominator - b.denominator)) if a.denominator != b.denominator and a.numerator != b.numerator else None)
            bad2 = Fr(a.numerator + b.numerator, L) if op == "+" else Fr(abs(a.numerator - b.numerator), L) if a.numerator != b.numerator else None
            wr = [bad1, bad2, ans + Fr(1, L), ans - Fr(1, L), ans + 1]
            e = "Change to a common denominator of %d: %s %s %s = %s. Answer: <b>%s</b>." % (
                L, frp(a.numerator * L // a.denominator, L), op, frp(b.numerator * L // b.denominator, L),
                frp(int((a + b) * L) if op == "+" else int((a - b) * L), L), fs(ans))
        elif k == "whole":
            w = R.randint(2, 9)
            b = Fr(R.randint(0, w - 1)) + pick_frac(R, (3, 4, 5, 6, 8, 10, 12))
            ans = w - b
            bw, bn, bd = frac_parts(b)
            s = "%d − %s" % (w, mx(bw, bn, bd))
            wr = [Fr(w - bw) + Fr(bn, bd), Fr(w - bw - 1) + Fr(bn, bd) if w - bw - 1 > 0 else None, ans + 1, ans + Fr(1, bd)]
            e = "Exchange one whole: %d = %d %s. Then %d %s − %s = <b>%s</b>." % (
                w, w - 1, frp(bd, bd), w - 1, frp(bd, bd), mx(bw, bn, bd), fs(ans))
            op = "−"
        elif k == "mixed":
            d1, d2 = R.choice(((2, 3), (3, 4), (2, 5), (4, 6), (3, 5), (4, 5), (5, 6), (3, 8), (6, 8), (4, 10), (2, 7), (3, 6), (4, 8), (5, 10), (2, 9)))
            if R.random() < 0.5:
                d1, d2 = d2, d1
            a = Fr(R.randint(2, 7)) + pick_frac(R, (d1,))
            b = Fr(R.randint(1, 5)) + pick_frac(R, (d2,))
            if op == "−" and a <= b + 1:
                a, b = a + 3, b
            ans = a + b if op == "+" else a - b
            aw, an, ad = frac_parts(a)
            bw, bn, bd = frac_parts(b)
            s = "%s %s %s" % (mx(aw, an, ad), op, mx(bw, bn, bd))
            fa, fb = Fr(an, ad), Fr(bn, bd)
            if op == "+":
                wr = [Fr(aw + bw) + Fr(an + bn, ad + bd), ans - 1, ans + 1, Fr(aw + bw) + (fa + fb - 1 if fa + fb > 1 else fa + fb + Fr(1, 2))]
            else:
                wr = [Fr(aw - bw) + abs(fa - fb) if fa < fb else None, ans + 1, ans - 1 if ans > 1 else None, Fr(aw - bw) + Fr(abs(an - bn) or 1, abs(ad - bd) or ad)]
            L = ad * bd // gcd(ad, bd)
            e = ("Use a common denominator of %d. " % L) + ("Add the wholes and the fractions, then change any improper fraction into wholes. " if op == "+" else
                                                         "If the second fraction is bigger, exchange one whole first (or change both to improper fractions). ") + \
                "%s = <b>%s</b>." % (s, fs(ans))
        else:  # three fractions
            d = R.choice((12, 24, 20, 30))
            fs3 = []
            for dd in (2, 3, 4, 5, 6, 8, 10):
                if d % dd == 0:
                    fs3.append(dd)
            ds3 = R.sample(fs3, 3)
            fr3 = [pick_frac(R, (x,)) for x in ds3]
            ans = sum(fr3)
            s = " + ".join(frp(x.numerator, x.denominator) for x in fr3)
            wr = [Fr(sum(x.numerator for x in fr3), sum(x.denominator for x in fr3)), ans + Fr(1, d), ans - Fr(1, d), ans + 1]
            e = "Use a common denominator of %d and add the numerators. Answer: <b>%s</b>." % (d, fs(ans))
        if ans <= 0:
            return None
        return mcq(B(s), fs(ans), FW(wr, ans), e)

    sets = G.sets([(6, one)] + V.frac_as())
    body = lesson(
        "<p>You can only add or subtract fractions when the <b>denominators are the same</b>. If they are different, change them into "
        "equivalent fractions with a common denominator, then add or subtract the numerators. The denominator stays the same.</p>"
        "<p>With mixed numbers, add or subtract the wholes and the fractions. If the fraction you are taking away is bigger, exchange one whole first. "
        "Give answers in their simplest form.</p>",
        [("2/3 + 1/6", ["2/3 = 4/6.", "4/6 + 1/6 = 5/6."], "5/6"),
         ("3 1/4 − 1 2/3", ["Common denominator 12: 3 3/12 − 1 8/12.", "3/12 is smaller than 8/12, so exchange: 2 15/12 − 1 8/12 = 1 7/12."], "1 7/12")],
        ["Adding the denominators as well as the numerators (1/2 + 1/3 is not 2/5).",
         "Taking the smaller fraction from the larger in a mixed number subtraction.",
         "Forgetting to turn an improper fraction into a mixed number."])
    return dict(short="Adding and Subtracting Fractions", title="KS2 SATs Arithmetic: Adding and Subtracting Fractions",
                meta="KS2 SATs arithmetic practice: 1000 questions adding and subtracting fractions with different denominators and mixed numbers, with every answer explained.",
                kb="Same denominator first, then the numerators",
                ks="Find a common denominator, then add or subtract the numerators. Never add the denominators.",
                std="Add and subtract fractions with different denominators and mixed numbers, using the concept of equivalent fractions",
                body=body, sets=sets,
                faq=[("Do I have to simplify my answer?", "In the test an unsimplified correct answer usually still gets the mark, but simplifying is good practice and these answers are shown in their simplest form."),
                     ("How do I find a common denominator?", "Find a number that both denominators divide into, such as 12 for 4 and 6. Multiplying the two denominators always works."),
                     ("What if the answer is an improper fraction?", "Change it to a mixed number: 7/4 = 1 3/4.")])


# ============================================================ 9. multiplying and dividing fractions
def mul_frac(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("fw", "fw2"), ("ff", "fw", "fw2"), ("ff", "fd", "fw2", "mw"), ("ff", "fd", "mw", "fw2"), ("ff", "fd", "mw", "fd")))
        if k == "ff":
            a, b = pick_frac(R, (2, 3, 4, 5, 6, 7, 8, 9, 10)), pick_frac(R, (2, 3, 4, 5, 6, 7, 8, 9, 10, 12))
            ans = a * b
            s = "%s × %s" % (frp(a.numerator, a.denominator), frp(b.numerator, b.denominator))
            wr = [Fr(a.numerator * b.denominator, a.denominator * b.numerator), Fr(a.numerator + b.numerator, a.denominator + b.denominator),
                  Fr(a.numerator * b.numerator, a.denominator + b.denominator), a + b, Fr(a.numerator * b.numerator, max(a.denominator, b.denominator))]
            e = "Multiply the numerators and multiply the denominators: %s%s<b>%s</b>." % (
                frp(a.numerator * b.numerator, a.denominator * b.denominator),
                ", which simplifies to " if a.numerator * b.numerator != ans.numerator else ". The answer is ", fs(ans))
        elif k == "fw":
            a = pick_frac(R, (3, 4, 5, 6, 8, 10, 12))
            n = a.denominator * R.randint(2, 15)
            ans = a * n
            s = "%s × %d" % (frp(a.numerator, a.denominator), n)
            wr = [Fr(n, a.denominator), Fr(a.numerator, a.denominator * n), Fr(n * a.denominator, a.numerator), ans + a.numerator, ans * 2]
            e = "%d ÷ %d = %d, and %d × %d = <b>%s</b>." % (n, a.denominator, n // a.denominator, n // a.denominator, a.numerator, fs(ans))
        elif k == "fw2":
            a = pick_frac(R, (3, 4, 5, 6, 7, 8, 9))
            n = R.randint(2, 9)
            if n % a.denominator == 0:
                return None
            ans = a * n
            s = "%s × %d" % (frp(a.numerator, a.denominator), n)
            wr = [Fr(a.numerator, a.denominator * n), Fr(a.numerator * n, a.denominator * n) + 1, ans + Fr(1, a.denominator), ans - Fr(1, a.denominator), ans + 1]
            e = "Multiply the numerator by %d: %s. As a mixed number this is <b>%s</b>." % (n, frp(a.numerator * n, a.denominator), fs(ans))
        elif k == "fd":
            a = pick_frac(R, (2, 3, 4, 5, 6, 7, 8, 9))
            n = R.randint(2, 6)
            ans = a / n
            s = "%s ÷ %d" % (frp(a.numerator, a.denominator), n)
            wr = [a * n, Fr(a.numerator, a.denominator + n), Fr(a.denominator * n, a.numerator) if a.numerator > 1 else Fr(n, a.denominator) + 1,
                  Fr(a.numerator, a.denominator - 1) / n if a.denominator > 2 else None]
            e = "Dividing by %d makes each part %d times smaller, so multiply the denominator by %d: %s%s<b>%s</b>." % (
                n, n, n, frp(a.numerator, a.denominator * n), ", which simplifies to " if a.numerator != ans.numerator else ". The answer is ", fs(ans))
        else:
            w = R.randint(1, 5)
            a = Fr(w) + pick_frac(R, (2, 3, 4, 5, 6, 8))
            n = R.randint(2, 6)
            ans = a * n
            aw, an, ad = frac_parts(a)
            s = "%s × %d" % (mx(aw, an, ad), n)
            wr = [Fr(aw * n) + Fr(an, ad), Fr(aw * n) + Fr(an, ad * n), ans + 1, ans - 1, Fr(aw * n + an * n)]
            e = "Multiply the whole number and the fraction separately: %d × %d = %d and %s × %d = %s. Add them: <b>%s</b>." % (
                aw, n, aw * n, frp(an, ad), n, fs(Fr(an * n, ad)), fs(ans))
        return mcq(B(s), fs(ans), FW(wr, ans), e)

    sets = G.sets([(6, one)] + V.frac_md())
    body = lesson(
        "<p>To <b>multiply two fractions</b>, multiply the numerators and multiply the denominators, then simplify. "
        "To multiply a fraction by a whole number, multiply the numerator only.</p>"
        "<p>To <b>divide a fraction by a whole number</b>, multiply the denominator by that number: 3/4 ÷ 3 = 3/12 = 1/4. "
        "For a mixed number times a whole number, multiply the whole part and the fraction part separately.</p>",
        [("3/4 × 2/5", ["3 × 2 = 6 and 4 × 5 = 20.", "6/20 = 3/10."], "3/10"),
         ("2/3 ÷ 4", ["Multiply the denominator: 2/12.", "Simplify: 1/6."], "1/6"),
         ("2 1/4 × 3", ["2 × 3 = 6 and 1/4 × 3 = 3/4.", "6 + 3/4."], "6 3/4")],
        ["Multiplying the denominator by the whole number when multiplying (2/5 × 3 is 6/5, not 2/15).",
         "Multiplying instead of dividing (3/4 ÷ 3 is not 9/4).",
         "Multiplying only the whole part of a mixed number."])
    return dict(short="Multiplying and Dividing Fractions", title="KS2 SATs Arithmetic: Multiplying and Dividing Fractions",
                meta="KS2 SATs arithmetic practice: 1000 questions multiplying fractions, multiplying by whole numbers and dividing fractions by whole numbers, with every answer explained.",
                kb="× tops and bottoms; ÷ a whole: × the bottom",
                ks="Multiply numerator by numerator and denominator by denominator. To divide by a whole number, multiply the denominator.",
                std="Multiply simple pairs of proper fractions, multiply proper fractions and mixed numbers by whole numbers, and divide proper fractions by whole numbers, writing the answer in its simplest form",
                body=body, sets=sets,
                faq=[("Why does multiplying fractions make a smaller answer?", "Taking 2/5 of 3/4 means taking part of a part, so the answer is less than both fractions."),
                     ("How do I divide 3/4 by 3?", "Split each quarter into 3 equal parts: 3/12, which simplifies to 1/4."),
                     ("Do I need to know how to divide by a fraction?", "No. At KS2 you divide fractions by whole numbers only.")])


# ============================================================ 10. fractions and percentages of amounts
def of_amounts(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("unit", "frac", "p10"), ("frac", "p10", "pc"), ("frac", "pc", "pc"), ("frac", "pc", "pcdec"), ("frac", "pc", "pcdec", "fdec")))
        if k == "unit":
            d = R.randint(2, 12)
            n = d * R.randint(3, TIER(lv, 12, 25, 60, 100, 100))
            ans = n // d
            return mcq(B("%s of %s" % (frp(1, d), ds(n))), ds(ans), W([n * d, n - d, ans + 1, ans * 2]),
                       "To find %s, divide by %d: %s ÷ %d = <b>%s</b>." % (frp(1, d), d, ds(n), d, ds(ans)))
        if k in ("frac", "fdec"):
            a = pick_frac(R, (3, 4, 5, 6, 7, 8, 9, 10, 12))
            d = a.denominator
            n = d * R.randint(TIER(lv, 3, 5, 10, 20, 20), TIER(lv, 12, 30, 90, 150, 200))
            if k == "fdec":
                n = R.randint(30, 400)
                if (n * a) .denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100) or (n * a).denominator == 1:
                    return None
            ans = a * n
            if dp(ans) > 2:
                return None
            wr = [Fr(n, d), Fr(n, a.numerator) if n % a.numerator == 0 else n * a.numerator, n * a.numerator, ans + Fr(n, d), n - ans]
            return mcq(B("%s of %s" % (frp(a.numerator, a.denominator), ds(n))), ds(ans), W(wr),
                       ("Divide by the denominator, then multiply by the numerator: %s ÷ %d = %s, and %s × %d = <b>%s</b>." % (
                           ds(n), d, ds(Fr(n, d)), ds(Fr(n, d)), a.numerator, ds(ans))) if a.numerator > 1 else
                       "To find %s, divide by %d: %s ÷ %d = <b>%s</b>." % (frp(1, d), d, ds(n), d, ds(ans)))
        if k == "p10":
            p = R.choice((10, 50, 25, 20, 1, 5))
            n = R.randint(2, 99) * 20
            ans = Fr(n * p, 100)
            wr = [Fr(n, p), Fr(n * p, 10), n - ans, ans + 10]
        else:
            p = R.choice(TIER(lv, (15, 30, 75, 40), (15, 35, 60, 45, 12), (35, 65, 85, 12, 45, 95, 2), (17, 23, 36, 85, 65, 4, 99)))
            if k == "pcdec":
                p = R.choice((12.5, 2.5, 17.5, 37.5, 7.5, 0.5, 1.5, 15, 35))
            n = R.randint(4, 99) * R.choice((10, 20, 40, 4))
            ans = Fr(str(p)) * n / 100
            if dp(ans) > 2:
                return None
            wr = [Fr(n, Fr(str(p))) if Fr(str(p)) >= 1 and dp(Fr(n, Fr(str(p)))) <= 2 else None, Fr(str(p)) * n / 10, n - ans,
                  ans + Fr(n, 10), ans - Fr(n, 20)]
        ps = ds(Fr(str(p)))
        P = Fr(str(p))
        if P == 1:
            how = "1%% is one hundredth: %s ÷ 100" % ds(n)
        elif P == 5:
            how = "10%% of %s is %s, and 5%% is half of that" % (ds(n), ds(Fr(n, 10)))
        elif P == 75:
            how = "25%% of %s is %s, so 75%% is %s × 3" % (ds(n), ds(Fr(n, 4)), ds(Fr(n, 4)))
        elif P == Fr(25, 2):
            how = "12.5%% is one eighth: %s ÷ 8" % ds(n)
        elif P == Fr(5, 2):
            how = "10%% of %s is %s, and 2.5%% is a quarter of that" % (ds(n), ds(Fr(n, 10)))
        elif P == 50:
            how = "50%% is a half: %s ÷ 2" % ds(n)
        elif P == 25:
            how = "25%% is a quarter: %s ÷ 4" % ds(n)
        elif P in (10, 20) or (P % 10 == 0 and P < 100):
            how = "10%% of %s is %s, so %s%% is %s × %s" % (ds(n), ds(Fr(n, 10)), ps, ds(Fr(n, 10)), ds(P / 10))
        elif P % 5 == 0 and P < 100:
            how = "10%% of %s is %s and 5%% is %s; build %s%% from these" % (ds(n), ds(Fr(n, 10)), ds(Fr(n, 20)), ps)
        else:
            how = "1%% of %s is %s, so %s%% is %s × %s" % (ds(n), ds(Fr(n, 100)), ps, ds(Fr(n, 100)), ps)
        return mcq(B("%s%% of %s" % (ps, ds(n))), ds(ans), W(wr), "%s = <b>%s</b>." % (how, ds(ans)))

    sets = G.sets([(6, one)] + V.of_amounts())
    body = lesson(
        "<p>To find a <b>fraction of an amount</b>, divide by the denominator and multiply by the numerator: 3/8 of 480 = 480 ÷ 8 × 3 = 180.</p>"
        "<p>To find a <b>percentage</b>, build it from easy parts: 10% (divide by 10), 5% (half of 10%), 1% (divide by 100), "
        "50% (halve) and 25% (quarter). For 35%, add 10% + 10% + 10% + 5%.</p>",
        [("3/8 of 480", ["480 ÷ 8 = 60.", "60 × 3 = 180."], "180"),
         ("35% of 260", ["10% = 26, so 30% = 78.", "5% = 13.", "78 + 13 = 91."], "91")],
        ["Only dividing by the denominator and forgetting to multiply by the numerator.",
         "Dividing by the percentage (15% of 360 is not 360 ÷ 15).",
         "Finding the part that is left instead of the part asked for."])
    return dict(short="Fractions and Percentages of Amounts", title="KS2 SATs Arithmetic: Fractions and Percentages of Amounts",
                meta="KS2 SATs arithmetic practice: 1000 questions finding fractions and percentages of amounts, such as 3/8 of 480 and 35% of 260, with every step explained.",
                kb="Divide by the bottom, times by the top",
                ks="For percentages build from 10%, 5% and 1%. For fractions divide by the denominator, then multiply by the numerator.",
                std="Calculate fractions of amounts and percentages of whole numbers, including percentages such as 15%, 35% and 12.5%",
                body=body, sets=sets,
                faq=[("How do I find 1% of a number?", "Divide it by 100: 1% of 450 is 4.5."),
                     ("What is the quickest way to find 75%?", "Find 25% (a quarter) and multiply by 3, or take 25% away from the whole amount."),
                     ("How do I find 12.5%?", "12.5% is half of 25%, which is one eighth. So 12.5% of 640 = 640 ÷ 8 = 80.")])


# ============================================================ 11. decimal calculations
def decimals(G):
    def dec(R, places, lo=1, hi=99):
        n = R.randint(lo * 10 ** places, hi * 10 ** places)
        x = Fr(n, 10 ** places)
        return x

    def one(R, lv):
        k = R.choice(TIER(lv, ("add", "sub"), ("add", "sub", "mulw"), ("add", "subw", "mulw", "divw"), ("subw", "mulw", "divw", "add"), ("subw", "mulw", "divw", "add", "sub")))
        if k in ("add", "sub"):
            p1, p2 = R.sample((1, 2, 3) if lv > 0.5 else (1, 2), 2)
            a, b = dec(R, p1, 1, TIER(lv, 20, 50, 99, 300, 900)), dec(R, p2, 1, TIER(lv, 20, 50, 99, 99, 300))
            if a.denominator == 1 or b.denominator == 1:
                return None
            if k == "sub" and a <= b:
                a, b = b, a
            m = max(dp(a), dp(b))
            ai, bi = int(a * 10 ** dp(a)), int(b * 10 ** dp(b))
            mis = Fr(ai + bi, 10 ** m) if k == "add" else (Fr(abs(ai - bi), 10 ** m) if ai != bi else None)
            ans = a + b if k == "add" else a - b
            wr = [mis, ans + Fr(1, 10), ans - Fr(1, 10 ** m), ans + 1, ans * 10]
            if k == "sub":
                A, Bb = int(a * 10 ** m), int(b * 10 ** m)
                wr.insert(0, Fr(abs_sub(A, Bb), 10 ** m))
            op = "+" if k == "add" else "−"
            return mcq(B("%s %s %s" % (ds(a), op, ds(b))), ds(ans), W(wr),
                       "Line up the decimal points%s, then %s column by column: <b>%s</b>." % (
                           " and fill the gaps with zeros (%s %s %s)" % (pad(a, m), op, pad(b, m)) if dp(a) != dp(b) else "",
                           "add" if k == "add" else "subtract", ds(ans)))
        if k == "subw":
            w = R.choice(TIER(lv, (5, 10, 20), (10, 15, 20, 25), (12, 30, 50, 100), (17, 40, 100, 250), (100, 300, 1000, 45)))
            b = dec(R, R.choice((1, 2, 2, 3)), 1, max(2, w - 1))
            if b.denominator == 1 or b >= w:
                return None
            ans = w - b
            m = dp(b)
            wr = [Fr(int(w - int(b))) + (b - int(b)), ans + 1, Fr(abs_sub(w * 10 ** m, int(b * 10 ** m)), 10 ** m), ans + Fr(1, 10 ** m) * 2, ans - Fr(1, 10)]
            return mcq(B("%s − %s" % (ds(w), ds(b))), ds(ans), W(wr),
                       "Write %s as %s so the decimal points line up, then subtract with exchanging: <b>%s</b>. Check: %s + %s = %s." % (
                           ds(w), ds(w) + "." + "0" * m, ds(ans), ds(ans), ds(b), ds(w)))
        if k == "mulw":
            a = dec(R, R.choice((1, 2, 2)), 0, TIER(lv, 9, 9, 9, 20, 40))
            n = R.randint(3, TIER(lv, 9, 9, 9, 12, 25))
            if a.denominator == 1 or a == 0:
                return None
            ans = a * n
            ip = int(a)
            wr = [ans * 10, ans / 10, Fr(ip * n) + (a - ip), ans + n * Fr(1, 10 ** dp(a)), ans - Fr(1, 10)]
            return mcq(B("%s × %d" % (ds(a), n)), ds(ans), W(wr),
                       "Ignore the decimal point: %d × %d = %s. %s has %d decimal place%s, so the answer has too: <b>%s</b>." % (
                           int(a * 10 ** dp(a)), n, ds(int(a * 10 ** dp(a)) * n), ds(a), dp(a), "" if dp(a) == 1 else "s", ds(ans)))
        # decimal divided by a whole number
        n = R.randint(2, 9)
        q = dec(R, R.choice((1, 2, 2)), 0, TIER(lv, 9, 9, 12, 30, 50))
        if q.denominator == 1 or q == 0:
            return None
        a = q * n
        if dp(a) > 2:
            return None
        wr = [q * 10, q / 10, q + Fr(1, 10), q * n / 10 if q * n / 10 != q else None, Fr(int(a), n) if int(a) % n == 0 and int(a) else None]
        return mcq(B("%s ÷ %d" % (ds(a), n)), ds(q), W(wr),
                   "Use short division and keep the decimal point in line: %s ÷ %d = <b>%s</b>. Check: %s × %d = %s." % (ds(a), n, ds(q), ds(q), n, ds(a)))

    sets = G.sets([(6, one)] + V.decimals())
    body = lesson(
        "<p>When adding or subtracting decimals, always <b>line up the decimal points</b> and fill empty places with zeros: 6.3 + 2.81 is 6.30 + 2.81. "
        "When subtracting from a whole number, write it with zeros: 15 − 3.47 is 15.00 − 3.47.</p>"
        "<p>To multiply a decimal by a whole number, multiply without the point, then put back the same number of decimal places. "
        "To divide, use short division and keep the point in line.</p>",
        [("15 − 3.47", ["15.00 − 3.47, exchanging across the zeros."], "11.53"),
         ("3.25 × 6", ["325 × 6 = 1,950.", "3.25 has 2 decimal places, so 19.50."], "19.5"),
         ("8.4 ÷ 4", ["8 ÷ 4 = 2, 0.4 ÷ 4 = 0.1."], "2.1")],
        ["Lining up the last digits instead of the decimal points (6.3 + 2.81 is not 3.44).",
         "Not exchanging when subtracting from a whole number.",
         "Putting the decimal point in the wrong place after multiplying."])
    return dict(short="Decimal Calculations", title="KS2 SATs Arithmetic: Decimal Calculations",
                meta="KS2 SATs arithmetic practice: 1000 decimal calculations, including 15 − 3.47, 3.25 × 6 and 8.4 ÷ 4, with every answer explained.",
                kb="Line up the decimal points",
                ks="Fill empty places with zeros before adding or subtracting. After multiplying, count the decimal places back in.",
                std="Add and subtract decimals with different numbers of decimal places, and multiply and divide numbers with up to two decimal places by whole numbers",
                body=body, sets=sets,
                faq=[("Why do I add zeros to 6.3?", "6.3 and 6.30 are equal. Writing 6.30 makes both numbers the same length, so the columns line up."),
                     ("How do I check a decimal answer?", "Estimate: 3.25 × 6 is about 3 × 6 = 18, so 19.5 is sensible and 1.95 or 195 are not."),
                     ("Should I write 19.50 or 19.5?", "Both are correct. In money questions write 2 decimal places, such as £19.50.")])


import uk_sats_var as V  # noqa: E402

UNITS = [("addition-and-subtraction", 1, add_sub, "Whole numbers"),
         ("multiplying-and-dividing-by-10-100-and-1000", 2, tens, "Whole numbers"),
         ("short-multiplication", 3, short_mul, "Multiplication and division"),
         ("long-multiplication", 4, long_mul, "Multiplication and division"),
         ("short-division", 5, short_div, "Multiplication and division"),
         ("long-division", 6, long_div, "Multiplication and division"),
         ("order-of-operations-squares-and-cubes", 7, order_ops, "Whole numbers"),
         ("adding-and-subtracting-fractions", 8, add_frac, "Fractions, decimals and percentages"),
         ("multiplying-and-dividing-fractions", 9, mul_frac, "Fractions, decimals and percentages"),
         ("fractions-and-percentages-of-amounts", 10, of_amounts, "Fractions, decimals and percentages"),
         ("decimal-calculations", 11, decimals, "Fractions, decimals and percentages")]
