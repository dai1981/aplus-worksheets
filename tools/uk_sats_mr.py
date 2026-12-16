# -*- coding: utf-8 -*-
"""KS2 SATs Papers 2 and 3 (reasoning), part 1: number, fractions, ratio, algebra and problem solving.
New SATs-style question kinds are mixed with the 11+ question makers (kept to the KS2 content only)."""
import re
from fractions import Fraction as Fr
from math import gcd
from sci_common import lesson
from uk_11p_ma import say, gb, TIER, PRIMES
from uk_11p_vr import mcq
from uk_sats_ar import ds, dp, W, frp, fs, FW, pick_frac
import uk_11p_ma as M1
import uk_11p_ma2 as M2

NAMES = ["Amy", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Kiran", "Lily", "Max", "Nia", "Oscar",
         "Priya", "Ruby", "Sam", "Tom", "Zara", "Leo", "Mia", "Noah", "Aisha", "Ethan", "Freya", "Omar", "Poppy"]
GIRLS = {"Amy", "Chloe", "Ella", "Grace", "Isla", "Lily", "Nia", "Priya", "Ruby", "Zara", "Mia", "Aisha", "Freya", "Poppy"}



def _pl(w):
    return w + ("es" if re.search(r"(ch|sh|s|x)$", w) else "s")

def he(n):
    return "she" if n in GIRLS else "he"


def his(n):
    return "her" if n in GIRLS else "his"


class _Stop(Exception):
    pass


def grab(unit_fn, keep=None, avoid=None):
    """take the question maker out of an 11+ unit, keeping only the KS2 questions"""
    class Cap:
        def sets(self, makers):
            self.m = makers
            raise _Stop
    c = Cap()
    try:
        unit_fn(c)
    except _Stop:
        pass
    base = c.m[0][1]

    def mk(R, lv):
        it = base(R, lv)
        if not it:
            return None
        t = re.sub(r"<[^>]+>", " ", it["q"])
        if avoid and re.search(avoid, t):
            return None
        if keep and not re.search(keep, t):
            return None
        return it
    return mk


def money(p):
    """pence -> £3.45 (or 45p under £1)"""
    return "%dp" % p if p < 100 else "£%s.%02d" % ("{:,}".format(p // 100), p % 100)


# ============================================================ 1. place value, rounding, negative numbers, Roman numerals
RN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n):
    s = ""
    for v, r in RN:
        while n >= v:
            s += r
            n -= v
    return s


def roman_add(n):
    """the 'no subtraction' mistake: 1994 -> MDCCCCLXXXXIIII"""
    s = ""
    for v, r in ((1000, "M"), (500, "D"), (100, "C"), (50, "L"), (10, "X"), (5, "V"), (1, "I")):
        while n >= v:
            s += r
            n -= v
    return s


def pv_new(R, lv):
    k = R.choice(TIER(lv, ("roman", "more", "neg", "dval"), ("roman", "more", "neg", "dval", "seq"), ("roman", "more", "neg", "dval", "seq", "neg2"),
                      ("roman", "neg2", "dval", "seq", "more")))
    if k == "roman":
        n = R.choice(TIER(lv, (R.randint(11, 99),), (R.randint(40, 400),), (R.randint(400, 1999),), (R.randint(1900, 2099), R.randint(1000, 1999))))
        rn = roman(n)
        if R.random() < 0.5:
            wr = [roman(n + 10) if n + 10 < 4000 else None, roman(n - 1), roman_add(n) if roman_add(n) != rn else roman(n + 100), roman(n + 4)]
            return mcq("Which of these is %s in Roman numerals?" % ds(n), rn, [w for w in wr if w],
                       "Split %s into thousands, hundreds, tens and ones and write each part: <b>%s</b>. Remember IV = 4, IX = 9, XL = 40, XC = 90, CD = 400 and CM = 900." % (ds(n), rn))
        wr = [n + 10, n - 2 if "IV" in rn or "IX" in rn else n + 1, n + 200 if "CM" in rn or "CD" in rn else n - 1, n + 20 if "XC" in rn or "XL" in rn else n + 5]
        return mcq("What number is %s?" % rn, ds(n), W(wr),
                   "Read from the left, adding values. When a smaller numeral comes before a bigger one, subtract it (IX = 9, XC = 90, CM = 900). %s = <b>%s</b>." % (rn, ds(n)))
    if k == "more":
        p = 10 ** R.randint(1, 5)
        n = R.randint(TIER(lv, 1000, 10000, 100000, 1000000), TIER(lv, 9999, 99999, 999999, 9999999))
        up = R.random() < 0.5
        if not up and n < p:
            return None
        ans = n + p if up else n - p
        wr = [n + p // 10 if up else n - p // 10, n + p * 10 if up else n - p * 10, n - p if up else n + p]
        return mcq("What number is %s %s than %s?" % (ds(p), "more" if up else "less", ds(n)), ds(ans), W(wr),
                   "Only the %s column changes (and the columns to its left if you cross a 9 or a 0). The answer is <b>%s</b>." % (
                       {10: "tens", 100: "hundreds", 1000: "thousands", 10000: "ten thousands", 100000: "hundred thousands"}[p], ds(ans)))
    if k == "dval":
        n = Fr(R.randint(1001, 99999), 1000)
        s = ds(n)
        dec = s.split(".")[1] if "." in s else ""
        if len(dec) < 3 or len(set(dec)) < 3 or dec[2] == "0":
            return None
        i = R.randint(0, 2)
        d = dec[i]
        if d == "0" or s.count(d) > 1:
            return None
        v = Fr(int(d), 10 ** (i + 1))
        names = ["tenths", "hundredths", "thousandths"]
        return mcq("What is the value of the digit %s in %s?" % (d, s), ds(v), W([Fr(int(d), 10 ** (j + 1)) for j in range(3) if j != i] + [int(d)]),
                   "The %s is in the %s column, so it is worth <b>%s</b>." % (d, names[i], ds(v)))
    if k == "seq":
        st = R.randint(-30, 10)
        step = R.choice((3, 4, 5, 6, 7, 8, 9, 11, 15, 25))
        down = R.random() < 0.5
        seq = [st + step * 4 - step * i for i in range(6)] if down else [st + step * i for i in range(6)]
        if not any(x < 0 for x in seq) or not any(x > 0 for x in seq):
            return None
        i = R.randint(3, 5)
        show = ", ".join("□" if j == i else ds(x) for j, x in enumerate(seq))
        ans = seq[i]
        wr = [-ans if ans else 1, ans + 1, ans - 1, ans + (step if down else -step) * 2]
        return mcq("The numbers go %s by %d each time. What number goes in the box?<br><b>%s</b>" % ("down" if down else "up", step, show), ds(ans),
                   [ds(w) for w in wr if w != ans],
                   "Count %s in steps of %d, crossing zero carefully: the missing number is <b>%s</b>." % ("back" if down else "on", step, ds(ans)))
    # negative numbers in context
    if k == "neg":
        town = R.choice(("Oslo", "Moscow", "Helsinki", "Ottawa", "Reykjavik", "Warsaw", "Stockholm", "Tallinn"))
        a, b = R.randint(-18, -1), R.randint(1, 15)
        if R.random() < 0.5:
            return mcq("At 6 am the temperature in %s was %s°C. At midday it was %d°C. By how many degrees did the temperature rise?" % (town, ds(a), b),
                       "%d°C" % (b - a), ["%d°C" % (b + a) if b + a > 0 and b + a != b - a else "%d°C" % (b - a + 2), "%d°C" % (b - a - 1), "%d°C" % (b - a + 1)],
                       "From %s up to 0 is %d degrees, then 0 up to %d is %d more: %d + %d = <b>%d°C</b>." % (ds(a), -a, b, b, -a, b, b - a))
        c = R.randint(2, 12)
        return mcq("The temperature in %s is %s°C. It falls by %d degrees. What is the new temperature?" % (town, ds(a + c if a + c < 0 else a), c),
                   "%s°C" % ds((a + c if a + c < 0 else a) - c), ["%s°C" % ds(-((a + c if a + c < 0 else a) - c)), "%s°C" % ds((a + c if a + c < 0 else a) + c), "%s°C" % ds((a + c if a + c < 0 else a) - c + 1)],
                   "Falling makes it colder, so move down the number line: <b>%s°C</b>." % ds((a + c if a + c < 0 else a) - c))
    a, b = R.randint(-40, -2), R.randint(-20, 30)
    if a == b:
        return None
    lo, hi = min(a, b), max(a, b)
    return mcq("What is the difference between %s and %s?" % (ds(a), ds(b)), ds(hi - lo), W([abs(abs(hi) - abs(lo)) if abs(abs(hi) - abs(lo)) != hi - lo else hi - lo + 2, hi - lo + 1, hi - lo - 1, abs(a + b) if abs(a + b) != hi - lo else hi - lo + 10]),
               "Count on from %s to %s on a number line%s: <b>%s</b>." % (ds(lo), ds(hi), " (through zero)" if lo < 0 < hi else "", ds(hi - lo)))


def place_value(G):
    old = grab(M1.place_value, avoid=r"significant")
    sets = G.sets([(2, old), (3, pv_new)])
    body = lesson(
        "<p>The reasoning papers test numbers up to 10,000,000 and decimals to three places. Know the value of every column, round to any power of 10, "
        "and count forwards and backwards in powers of 10, including through zero.</p>"
        "<p>For <b>negative numbers</b>, use a number line: count to zero first, then on. For <b>Roman numerals</b>, a smaller numeral before a "
        "bigger one is subtracted: IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900.</p>",
        [("What is 10,000 more than 2,594,300?", ["Only the ten thousands digit changes: 9 becomes 10, so carry into the hundred thousands."], "2,604,300"),
         ("−7°C rises to 5°C. How many degrees?", ["−7 to 0 is 7 degrees, 0 to 5 is 5 degrees."], "12 degrees"),
         ("MCMXCIV", ["M = 1,000, CM = 900, XC = 90, IV = 4."], "1,994")],
        ["Counting from −7 to 5 as 2 (taking away instead of counting through zero).",
         "Changing the wrong column when adding a power of 10.",
         "Reading XC as 110 instead of 90."])
    return dict(short="Place Value, Rounding and Negative Numbers", title="KS2 SATs Reasoning: Place Value, Rounding and Negative Numbers",
                meta="KS2 SATs maths reasoning practice: 1000 questions on place value to 10 million, rounding, decimals, negative numbers and Roman numerals, with answers explained.",
                kb="Know the value of every column",
                ks="Round by looking at the next digit. Count through zero on a number line. Roman numerals subtract when small comes before big.",
                std="Read, write, order and compare numbers up to 10,000,000, round any whole number, use negative numbers in context and read Roman numerals to 1,000 (M)",
                body=body, sets=sets,
                faq=[("How big are the numbers in KS2 SATs?", "Whole numbers go up to 10,000,000 and decimals have up to three decimal places."),
                     ("Do I need to know Roman numerals?", "Yes, up to M (1,000), and you should be able to read years such as MMXXVI (2026)."),
                     ("How do I find the difference between −8 and 5?", "Count on from −8 to 0 (8 steps) and then from 0 to 5 (5 steps): 13.")])


# ============================================================ 2. factors, multiples and primes
def np_new(R, lv):
    k = R.choice(TIER(lv, ("lcm_ctx", "between", "notmult"), ("lcm_ctx", "between", "notmult", "hcf_ctx"), ("lcm_ctx", "hcf_ctx", "between", "sum2", "notmult")))
    if k == "lcm_ctx":
        a, b = R.sample((4, 6, 8, 9, 10, 12, 14, 15, 18, 20), 2)
        L = a * b // gcd(a, b)
        if L > 120 or L == max(a, b):
            return None
        thing = R.choice((("A bus leaves every %d minutes and a train every %d minutes. Both leave at 9:00. After how many minutes will they next leave together?", "minutes"),
                          ("One light flashes every %d seconds and another every %d seconds. They flash together now. After how many seconds will they next flash together?", "seconds"),
                          ("Cups come in packs of %d and plates in packs of %d. What is the smallest number of each you can buy to have the same number of cups and plates?", "")))
        unit = " " + thing[1] if thing[1] else ""
        return mcq(thing[0] % (a, b), "%d%s" % (L, unit), ["%d%s" % (a * b, unit) if a * b != L else "%d%s" % (L * 2, unit), "%d%s" % (a + b, unit), "%d%s" % (max(a, b) * 2 if max(a, b) * 2 != L else L + max(a, b), unit)],
                       "Find the smallest common multiple of %d and %d. Multiples of %d: %s … The first one that is also a multiple of %d is <b>%d</b>." % (
                           a, b, max(a, b), ", ".join(str(max(a, b) * i) for i in range(1, L // max(a, b) + 1)), min(a, b), L))
    if k == "hcf_ctx":
        h = R.randint(3, 12)
        a, b = h * R.randint(2, 9), h * R.randint(2, 9)
        if a == b or gcd(a, b) != h:
            return None
        return mcq("%d red beads and %d blue beads are shared into bags. Every bag must have the same mix and no beads are left over. What is the greatest number of bags?" % (a, b),
                   str(h), [str(w) for w in (h * 2, a - b if a > b else b - a, gcd(a, b) // 2 if h % 2 == 0 else h + 1, min(a, b)) if w != h and w > 0],
                   "Find the highest common factor of %d and %d. Both divide by %d, and no bigger number divides both, so the answer is <b>%d</b>." % (a, b, h, h))
    if k == "between":
        lo = R.randint(10, 80)
        hi = lo + R.randint(10, 30)
        if R.random() < 0.5:
            ps = [p for p in PRIMES if lo < p < hi]
            n = len(ps)
            return mcq("How many prime numbers are there between %d and %d?" % (lo, hi), str(n), [str(n + 1), str(n - 1) if n > 0 else str(n + 2), str(n + 2)],
                       "The prime numbers between %d and %d are %s, so there are <b>%d</b>." % (lo, hi, ", ".join(map(str, ps)) or "none", n))
        sq = [i * i for i in range(1, 20) if lo < i * i < hi + 60]
        hi2 = hi + 60
        n = len(sq)
        return mcq("How many square numbers are there between %d and %d?" % (lo, hi2), str(n), [str(n + 1), str(n - 1) if n > 0 else str(n + 2), str(n + 2)],
                   "The square numbers between %d and %d are %s, so there are <b>%d</b>." % (lo, hi2, ", ".join(map(str, sq)) or "none", n))
    if k == "sum2":
        n = R.choice(range(20, 100, 2))
        pairs = [(p, n - p) for p in PRIMES if p < n - p and (n - p) in PRIMES]
        if not pairs:
            return None
        p, q = R.choice(pairs)
        wr = []
        for _ in range(20):
            x = R.randint(2, n // 2)
            y = n - x
            if not (x in PRIMES and y in PRIMES) and (x, y) not in wr:
                wr.append((x, y))
        return mcq("Which pair of numbers are both prime and add up to %d?" % n, "%d and %d" % (p, q), ["%d and %d" % w for w in wr],
                   "%d and %d are both prime (each has exactly two factors) and %d + %d = %d. In the others at least one number is not prime." % (p, q, p, q, n))
    m = R.choice((4, 6, 7, 8, 9, 12, 15))
    good = R.sample([m * i for i in range(3, 13)], 3)
    bad = R.choice([x for x in range(m * 3, m * 12) if x % m and x % 2 == m % 2 and x not in good] or [m * 5 + 1])
    return mcq("Which of these numbers is <b>not</b> a multiple of %d? %s" % (m, ", ".join(map(str, sorted(good + [bad])))), str(bad), [str(g) for g in good],
               "%s are all in the %d times table. %d ÷ %d leaves a remainder, so <b>%d</b> is not a multiple." % (", ".join(map(str, sorted(good))), m, bad, m, bad))


def number_props(G):
    old = grab(M1.number_properties, avoid=r"prime factor")
    sets = G.sets([(2, old), (2, np_new)])
    body = lesson(
        "<p><b>Factors</b> divide exactly into a number. <b>Multiples</b> are in its times table. A <b>prime number</b> has exactly two factors: "
        "1 and itself (1 is not prime). Square numbers are 1, 4, 9, 16 … and cube numbers are 1, 8, 27, 64 …</p>"
        "<p>Problems about things happening together (buses, lights) need a <b>common multiple</b>. Problems about sharing into equal groups need a <b>common factor</b>.</p>",
        [("Buses every 12 minutes and trains every 18 minutes", ["Multiples of 18: 18, 36 …", "36 is also a multiple of 12."], "36 minutes"),
         ("Common factors of 24 and 36", ["Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24.", "Which also divide 36?"], "1, 2, 3, 4, 6, 12")],
        ["Thinking 1 is a prime number.",
         "Mixing up factors and multiples.",
         "Multiplying the two numbers to find the first common multiple (12 × 18 is a common multiple, but not the smallest)."])
    return dict(short="Factors, Multiples and Primes", title="KS2 SATs Reasoning: Factors, Multiples and Prime Numbers",
                meta="KS2 SATs maths reasoning practice: 1000 questions on factors, multiples, primes, square and cube numbers and common multiples in real problems, with answers.",
                kb="Factors divide in; multiples come out",
                ks="A prime has exactly two factors. Things that happen together need a common multiple; equal sharing needs a common factor.",
                std="Identify common factors, common multiples and prime numbers, and recognise square and cube numbers",
                body=body, sets=sets,
                faq=[("Is 1 a prime number?", "No. A prime number has exactly two factors, and 1 has only one."),
                     ("Is 2 a prime number?", "Yes. It is the only even prime number."),
                     ("What prime numbers should I know?", "All the prime numbers up to 19 by heart, and how to check numbers up to 100.")])


# ============================================================ 3. fractions, decimals and percentages
FDP = [(Fr(1, 2), "0.5", "50%"), (Fr(1, 4), "0.25", "25%"), (Fr(3, 4), "0.75", "75%"), (Fr(1, 5), "0.2", "20%"), (Fr(2, 5), "0.4", "40%"),
       (Fr(3, 5), "0.6", "60%"), (Fr(4, 5), "0.8", "80%"), (Fr(1, 10), "0.1", "10%"), (Fr(3, 10), "0.3", "30%"), (Fr(7, 10), "0.7", "70%"),
       (Fr(9, 10), "0.9", "90%"), (Fr(1, 8), "0.125", "12.5%"), (Fr(3, 8), "0.375", "37.5%"), (Fr(1, 20), "0.05", "5%"), (Fr(3, 20), "0.15", "15%"),
       (Fr(7, 20), "0.35", "35%"), (Fr(1, 25), "0.04", "4%"), (Fr(9, 25), "0.36", "36%"), (Fr(1, 100), "0.01", "1%"), (Fr(17, 100), "0.17", "17%"),
       (Fr(5, 8), "0.625", "62.5%"), (Fr(11, 20), "0.55", "55%"), (Fr(13, 25), "0.52", "52%"), (Fr(1, 50), "0.02", "2%"), (Fr(9, 20), "0.45", "45%")]


def fdp_new(R, lv):
    k = R.choice(TIER(lv, ("conv", "equiv", "mixed"), ("conv", "equiv", "mixed", "order", "simp"), ("conv", "order", "simp", "between", "equiv"),
                      ("order", "between", "conv", "simp")))
    if k == "conv":
        fr_, dec, pc = R.choice(FDP)
        frm = R.choice(("f>d", "f>p", "d>f", "p>f", "d>p", "p>d"))
        show = {"f": frp(fr_.numerator, fr_.denominator), "d": dec, "p": pc}
        word = {"f": "a fraction in its simplest form", "d": "a decimal", "p": "a percentage"}
        a, b = frm.split(">")
        ans = show[b]
        x = Fr(dec)
        if b == "d":
            wr = [ds(x * 10), "0.%d" % fr_.numerator if fr_.numerator < 10 else ds(x / 10), ds(Fr(fr_.numerator, 100)) if fr_.denominator != 100 else ds(x + Fr(1, 10)), "%d.%d" % (fr_.numerator, fr_.denominator)]
        elif b == "p":
            wr = [ds(x) + "%", "%s%%" % ds(x * 1000), "%d%%" % fr_.denominator if fr_.denominator != x * 100 else "%d%%" % (fr_.denominator + 5), "%d%%" % fr_.numerator]
        else:
            ws = [Fr(int(x * 100) + 1, 100), Fr(1, fr_.denominator) if fr_.numerator > 1 else Fr(2, fr_.denominator), fr_ * 2 if fr_ < Fr(1, 2) else fr_ / 2,
                  Fr(fr_.denominator, 100) if fr_.denominator < 100 else Fr(fr_.numerator, 10)]
            wr = [frp(w.numerator, w.denominator) for w in ws if w != fr_ and w < 1]
        return mcq("Write %s as %s." % (show[a], word[b]), ans, wr,
                   "%s = %s = %s. So the answer is <b>%s</b>." % (frp(fr_.numerator, fr_.denominator), dec, pc, ans))
    if k == "equiv":
        a = pick_frac(R, (3, 4, 5, 6, 7, 8, 9, 10, 12))
        m = R.randint(2, TIER(lv, 5, 8, 12, 12))
        top = R.random() < 0.5
        if top:
            q = "%s = %s" % (frp(a.numerator, a.denominator), "<span class='fr'><span class='fn'>□</span><span class='fd'>%d</span></span>" % (a.denominator * m))
            ans = a.numerator * m
            wr = [a.numerator + m, a.denominator * m - a.numerator, ans + 1, a.numerator * m + m]
        else:
            q = "%s = %s" % (frp(a.numerator, a.denominator), "<span class='fr'><span class='fn'>%d</span><span class='fd'>□</span></span>" % (a.numerator * m))
            ans = a.denominator * m
            wr = [a.denominator + m, ans + 1, a.numerator * m + a.denominator, ans - m]
        return mcq("What number goes in the box?<br><b>%s</b>" % q, str(ans), [str(w) for w in wr if w != ans and w > 0],
                   "The %s was multiplied by %d, so multiply the %s by %d too: <b>%d</b>." % (
                       "denominator" if top else "numerator", m, "numerator" if top else "denominator", m, ans))
    if k == "mixed":
        d = R.randint(2, 12)
        w = R.randint(1, 9)
        n = R.randint(1, d - 1)
        if gcd(n, d) != 1:
            return None
        imp = w * d + n
        if R.random() < 0.5:
            return mcq("Write %s as a mixed number." % frp(imp, d), "%d %s" % (w, frp(n, d)),
                       ["%d %s" % (w + 1, frp(n, d)), "%d %s" % (w, frp(d - n, d)) if d - n != n else "%d %s" % (w - 1 if w > 1 else w + 2, frp(n, d)), "%d %s" % (imp // 10 or 1, frp(imp % 10 or 1, d)) if imp // 10 != w else "%d %s" % (w + 2, frp(n, d))],
                       "%d ÷ %d = %d remainder %d, so %s = <b>%d %s</b>." % (imp, d, w, n, frp(imp, d), w, frp(n, d)))
        return mcq("Write %d %s as an improper fraction." % (w, frp(n, d)), frp(imp, d),
                   [frp(w * n + d, d), frp(w + n, d), frp(w * d - n, d), frp(imp + d, d)],
                   "%d wholes are %d × %d = %d %s. Add %d more: <b>%s</b>." % (w, w, d, w * d, "parts" if True else "", n, frp(imp, d)))
    if k == "simp":
        a = pick_frac(R, (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12))
        m = R.randint(2, 12)
        big = (a.numerator * m, a.denominator * m)
        wr = [Fr(big[0] // 2, big[1] // 2) if big[0] % 2 == 0 and big[1] % 2 == 0 and Fr(big[0] // 2, big[1] // 2) != a else None]
        ws = [frp(*x) for x in ((a.numerator, a.denominator + 1), (a.numerator + 1, a.denominator), (big[0] - a.numerator * (m - 1) + 1, a.denominator))]
        half = "%s" % frp(big[0] // 2, big[1] // 2) if big[0] % 2 == 0 and big[1] % 2 == 0 and m != 2 else None
        return mcq("Write %s in its simplest form." % frp(*big), frp(a.numerator, a.denominator), [w for w in [half] + ws if w and w != frp(a.numerator, a.denominator)],
                   "Divide the numerator and denominator by their highest common factor, %d: <b>%s</b>." % (m * gcd(a.numerator, a.denominator), frp(a.numerator, a.denominator)))
    if k == "between":
        a = Fr(R.randint(10, 990), 100 if lv < 0.7 else 1000)
        step = Fr(1, 10) if lv < 0.7 else Fr(1, 100)
        a = a - (a % step)
        b = a + step
        ans = (a + b) / 2
        return mcq("Which number is exactly halfway between %s and %s?" % (ds(a), ds(b)), ds(ans),
                   W([a + step / 10, (a + b) / 2 + step / 10, a + step * 5, b + step / 2]),
                   "Halfway is the mean of the two numbers: (%s + %s) ÷ 2 = <b>%s</b>." % (ds(a), ds(b), ds(ans)))
    xs = R.sample(FDP, 4)
    forms = [R.choice((frp(f.numerator, f.denominator), d_, p)) for f, d_, p in xs]
    vals = [f for f, _, _ in xs]
    big = R.random() < 0.5
    i = vals.index(max(vals) if big else min(vals))
    return mcq("Which of these is the %s? %s" % ("largest" if big else "smallest", ", ".join(forms)), forms[i], [forms[j] for j in range(4) if j != i],
               "Change them all to decimals: %s. The %s is <b>%s</b>." % (", ".join(d_ for _, d_, _ in xs), "largest" if big else "smallest", forms[i]))


def fdp(G):
    old_f = grab(M1.fractions, keep=r"simplest|equivalent|larger|smaller|greater|bigger")
    old_p = grab(M1.percentages, keep=r"decimal|fraction|percentage|largest|smallest|greater")
    sets = G.sets([(4, fdp_new), (1, old_f), (1, old_p)])
    body = lesson(
        "<p>Fractions, decimals and percentages are three ways of writing the same amount: 1/4 = 0.25 = 25%. Learn the common ones by heart: "
        "halves, quarters, fifths, tenths, and eighths such as 1/8 = 0.125.</p>"
        "<p>To compare a mix of them, change them all into decimals (or all into percentages). To simplify a fraction, divide the numerator "
        "and denominator by the same number.</p>",
        [("Which is largest: 3/5, 0.55, 58%?", ["3/5 = 0.6 and 58% = 0.58.", "0.6 > 0.58 > 0.55."], "3/5"),
         ("3/8 as a percentage", ["1/8 = 12.5%.", "3 × 12.5% = 37.5%."], "37.5%")],
        ["Thinking 0.3 = 3% (it is 30%).",
         "Comparing fractions by their denominators only.",
         "Writing 1/4 as 0.4."])
    return dict(short="Fractions, Decimals and Percentages", title="KS2 SATs Reasoning: Fractions, Decimals and Percentages",
                meta="KS2 SATs maths reasoning practice: 1000 questions converting, comparing, ordering and simplifying fractions, decimals and percentages, with answers explained.",
                kb="1/4 = 0.25 = 25%",
                ks="Change everything to decimals to compare. Learn the common equivalents, and simplify by dividing top and bottom by the same number.",
                std="Recall and use equivalences between simple fractions, decimals and percentages, compare and order fractions, and simplify fractions using common factors",
                body=body, sets=sets,
                faq=[("What is 1/8 as a decimal?", "0.125, which is 12.5%. Then 3/8 = 0.375 and 5/8 = 0.625."),
                     ("How do I change a decimal to a percentage?", "Multiply by 100: 0.35 = 35% and 0.4 = 40%."),
                     ("How do I compare 2/3 and 5/8?", "Use a common denominator (16/24 and 15/24) or change to decimals (0.67 and 0.625). 2/3 is larger.")])


# ============================================================ 4. ratio and proportion
def ratio_new(R, lv):
    k = R.choice(TIER(lv, ("map", "recipe", "scale"), ("map", "recipe", "scale", "unequal"), ("map", "unequal", "recipe", "scale", "pct")))
    if k == "map":
        km = R.choice((2, 3, 4, 5, 10, 20, 25, 50))
        cm = Fr(R.randint(3, 30), 2)
        ans = cm * km
        return mcq("On a map, 1 cm represents %d km. Two towns are %s cm apart on the map. How far apart are they in real life?" % (km, ds(cm)),
                   "%s km" % ds(ans), ["%s km" % ds(x) for x in ok_list((cm + km, ans * 10, ans / 10, ans + km))],
                   "Each centimetre is %d km, so %s × %d = <b>%s km</b>." % (km, ds(cm), km, ds(ans)))
    if k == "recipe":
        item, unit = R.choice((("flour", "g"), ("sugar", "g"), ("butter", "g"), ("milk", "ml"), ("oats", "g"), ("rice", "g")))
        n1 = R.choice((2, 3, 4, 5, 6, 8))
        n2 = R.choice([x for x in (3, 4, 6, 9, 10, 12, 15, 20) if x != n1])
        per = R.randint(3, 40) * 5
        amt = per * n1
        ans = Fr(amt * n2, n1)
        if ans.denominator != 1:
            return None
        return mcq("A recipe for %d people uses %d %s of %s. How much %s is needed for %d people?" % (n1, amt, unit, item, item, n2),
                   "%s %s" % (ds(ans), unit), ["%s %s" % (ds(x), unit) for x in ok_list((amt + (n2 - n1), amt * n2, amt + per, ans + per))],
                   "Find the amount for 1 person: %d ÷ %d = %d %s. Then × %d = <b>%s %s</b>." % (amt, n1, per, unit, n2, ds(ans), unit))
    if k == "scale":
        f_ = R.choice((2, 3, 4, 5))
        a, b = R.randint(2, 12), R.randint(2, 12)
        if a == b:
            return None
        return mcq("A rectangle is %d cm by %d cm. It is enlarged by scale factor %d. What is the length of the longer side of the new rectangle?" % (a, b, f_),
                   "%d cm" % (max(a, b) * f_), ["%d cm" % x for x in (max(a, b) + f_, min(a, b) * f_, max(a, b) * f_ * f_ if max(a, b) * f_ * f_ < 400 else max(a, b) * f_ + 10) if x != max(a, b) * f_],
                   "Multiply every length by %d: %d × %d = <b>%d cm</b>." % (f_, max(a, b), f_, max(a, b) * f_))
    if k == "unequal":
        nm1, nm2 = R.sample(NAMES, 2)
        t = R.randint(2, 5)
        small = R.randint(4, 40)
        tot = small * (t + 1)
        return mcq("%s and %s share %d stickers. %s gets %d times as many as %s. How many stickers does %s get?" % (nm1, nm2, tot, nm1, t, nm2, nm1),
                   str(small * t), [str(x) for x in (small, tot // t if tot % t == 0 and tot // t != small * t else small * t + t, tot - t, small * (t - 1)) if x != small * t and x > 0],
                   "Think of it as %d + 1 = %d equal parts. One part is %d ÷ %d = %d. %s has %d parts: %d × %d = <b>%d</b>." % (
                       t, t + 1, tot, t + 1, small, nm1, t, t, small, small * t))
    p = R.choice((10, 20, 25, 30, 40, 50))
    price = R.randint(2, 40) * 100 if p != 30 else R.randint(1, 20) * 1000
    ans = price * (100 - p) // 100
    item = R.choice(("coat", "bike", "game", "pair of trainers", "tent", "scooter", "watch"))
    return mcq("A %s costs %s. In a sale the price is reduced by %d%%. What is the sale price?" % (item, money(price), p), money(ans),
               [money(x) for x in (price * p // 100, price - p * 100, ans + price // 10) if x != ans and x > 0],
               "%d%% of %s is %s. Take it away: %s − %s = <b>%s</b>." % (p, money(price), money(price * p // 100), money(price), money(price * p // 100), money(ans)))


def ok_list(xs):
    out = []
    for x in xs:
        if x is not None and x > 0 and x not in out:
            out.append(x)
    return out


def ratio(G):
    old_r = grab(M1.ratio, avoid=r"inverse|machines|workers|painters")
    old_p = grab(M1.percentages, keep=r"sale|discount|reduced|save|score|test|out of")
    sets = G.sets([(3, old_r), (2, ratio_new), (1, old_p)])
    body = lesson(
        "<p>Ratio compares parts with parts: in 2 : 3, for every 2 of one there are 3 of the other, so there are 5 parts altogether. "
        "To share an amount, find the value of <b>one part</b> first.</p>"
        "<p>Proportion problems (recipes, maps, scale factors) are solved the same way: work out the value for one, then scale up. "
        "Scale factor 3 means every length is multiplied by 3.</p>",
        [("Share 45 sweets in the ratio 2 : 3", ["2 + 3 = 5 parts.", "45 ÷ 5 = 9 in each part.", "2 × 9 = 18 and 3 × 9 = 27."], "18 and 27"),
         ("A recipe for 4 uses 300 g of flour. How much for 6?", ["300 ÷ 4 = 75 g for one person.", "75 × 6 = 450 g."], "450 g")],
        ["Dividing by one number in the ratio instead of the total number of parts.",
         "Adding the difference in people instead of scaling (6 people is not 300 + 2 grams).",
         "Multiplying only one side of a shape by the scale factor."])
    return dict(short="Ratio and Proportion", title="KS2 SATs Reasoning: Ratio, Proportion and Scale",
                meta="KS2 SATs maths reasoning practice: 1000 questions on ratio, sharing, recipes, maps, scale factors and percentage problems, with every step explained.",
                kb="Find one part, then scale up",
                ks="Add the parts of the ratio to share an amount. For recipes and maps, work out the value for one first.",
                std="Solve problems involving relative sizes, scale factors, unequal sharing and grouping, and percentages for comparison",
                body=body, sets=sets,
                faq=[("What is the difference between a ratio and a fraction?", "In 2 : 3 the ratio compares the two parts; as fractions of the whole they are 2/5 and 3/5."),
                     ("How do I use a map scale?", "Multiply the map distance by the real distance that 1 cm represents."),
                     ("What does scale factor mean?", "How many times bigger the new shape is. Every length is multiplied by it.")])


# ============================================================ 5. algebra
def alg_new(R, lv):
    k = R.choice(TIER(lv, ("formula", "pair", "words"), ("formula", "pair", "words", "two"), ("two", "pair", "formula", "words", "two")))
    if k == "formula":
        a, b = R.randint(2, 9), R.randint(3, 20)
        h = R.randint(2, 12)
        thing = R.choice((("hiring a bike", "hours", "£", ""), ("a taxi ride", "miles", "£", ""), ("hiring a boat", "hours", "£", ""), ("a party at a soft play centre", "children", "£", "")))
        letter = thing[1][0]
        ans = b + a * h
        return mcq("The cost in pounds of %s is worked out with the formula <b>cost = %d + %d%s</b>, where %s is the number of %s. What is the cost for %d %s?" % (
            thing[0], b, a, letter, letter, thing[1], h, thing[1]), "£%d" % ans, ["£%d" % x for x in ok_list(((b + a) * h, b + a + h, a * h, int(str(a) + str(h)) + b)) if x != ans],
                   "%d%s means %d × %s. %d × %d = %d, then add %d: <b>£%d</b>." % (a, letter, a, letter, a, h, a * h, b, ans))
    if k == "pair":
        s = R.randint(9, 30)
        d = R.randint(1, s - 1)
        if (s + d) % 2:
            return None
        a, b = (s + d) // 2, (s - d) // 2
        if b <= 0:
            return None
        return mcq("<b>a + b = %d</b> and <b>a − b = %d</b>. What is the value of a?" % (s, d), str(a), [str(x) for x in ok_list((b, s - d, a + 1, s // 2 if s // 2 != a else a + 2)) if x != a],
                   "Try pairs that add to %d until the difference is %d: %d + %d = %d and %d − %d = %d. So a = <b>%d</b>." % (s, d, a, b, s, a, b, d, a))
    if k == "words":
        nm = R.choice(NAMES)
        n = R.randint(3, 15)
        a, b = R.randint(2, 6), R.randint(3, 25)
        if R.random() < 0.5:
            return mcq("%s has n marbles. %s friend has %d times as many, plus %d more. Which expression shows how many marbles %s friend has?" % (nm, his(nm).capitalize(), a, b, his(nm)),
                       "%dn + %d" % (a, b), ["%d(n + %d)" % (a, b), "n + %d" % (a + b), "%dn" % (a + b), "%dn − %d" % (a, b)],
                       "%d times as many is %dn. Then add %d: <b>%dn + %d</b>." % (a, a, b, a, b))
        r = a * n - b
        if r <= 0:
            return None
        return mcq("%s thinks of a number. %s multiplies it by %d and subtracts %d. The answer is %d. What was the number?" % (nm, he(nm).capitalize(), a, b, r),
                   str(n), [str(x) for x in ok_list(((r - b) // a if (r - b) % a == 0 else n + 1, r + b, n - 1, (r + b) % 100 + 1)) if x != n],
                   "Work backwards with the inverse operations: %d + %d = %d, then ÷ %d = <b>%d</b>." % (r, b, r + b, a, n))
    # two unknowns: find all possible pairs
    t = R.randint(20, 60)
    a, b = R.randint(2, 9), R.randint(2, 9)
    if a == b:
        return None
    sols = [(x, (t - a * x) // b) for x in range(1, t) if a * x < t and (t - a * x) % b == 0 and (t - a * x) > 0]
    if not 1 <= len(sols) <= 4:
        return None
    n = len(sols)
    return mcq("<b>%dx + %dy = %d</b>. x and y are whole numbers greater than 0. How many different pairs of values could x and y have?" % (a, b, t), str(n),
               [str(x) for x in (n + 1, n - 1 if n > 1 else n + 2, n + 2)],
               "Try each value of x in turn: the pairs that work are %s, so there %s <b>%d</b>." % (
                   ", ".join("x = %d, y = %d" % s for s in sols), "is" if n == 1 else "are", n))


def algebra(G):
    old_a = grab(M2.algebra, avoid=r"\d\(x|\(\d+x|x\s*[+−-]\s*\d+\s*=\s*\d+x|=\s*\d*x\s*[+−-]|perimeter")
    old_s = grab(M2.sequences, avoid=r"nth|term")
    sets = G.sets([(2, old_a), (1, old_s), (2, alg_new)])
    body = lesson(
        "<p>In algebra a letter stands for a number. <b>3n</b> means 3 × n, and <b>n + 5</b> means 5 more than n. To use a formula, "
        "put the number in place of the letter and follow the order of operations.</p>"
        "<p>To find a missing number, work <b>backwards</b> with inverse operations. When there are two unknowns, list the pairs that work, systematically.</p>",
        [("cost = 5 + 3h, h = 4", ["3h = 3 × 4 = 12.", "5 + 12 = 17."], "£17"),
         ("a + b = 15 and a − b = 3", ["Pairs that add to 15: 14 and 1, 13 and 2 …", "9 and 6 have a difference of 3."], "a = 9")],
        ["Reading 3n as 30-something instead of 3 × n.",
         "Doing the operations in the wrong order when working backwards.",
         "Stopping after finding one pair when the question asks for all of them."])
    return dict(short="Algebra", title="KS2 SATs Reasoning: Algebra, Formulae and Sequences",
                meta="KS2 SATs maths reasoning practice: 1000 algebra questions on formulae, missing numbers, sequences and pairs of unknowns, with every answer explained.",
                kb="A letter stands for a number",
                ks="3n means 3 × n. Use inverse operations to work backwards, and list pairs of values systematically.",
                std="Use simple formulae, generate and describe linear number sequences, express missing number problems algebraically and find pairs of numbers that satisfy an equation with two unknowns",
                body=body, sets=sets,
                faq=[("What does 4n mean?", "4 × n. If n = 6, 4n = 24."),
                     ("How do I solve a 'think of a number' problem?", "Start from the answer and undo each step in reverse order: add instead of subtract, divide instead of multiply."),
                     ("What is a linear sequence?", "A sequence that goes up or down by the same amount each time, such as 3, 7, 11, 15 …")])


# ============================================================ 6. problem solving
def ps_new(R, lv):
    k = R.choice(TIER(lv, ("boxes", "money", "change"), ("boxes", "money", "change", "compare"), ("boxes", "compare", "money", "multi")))
    nm = R.choice(NAMES)
    if k == "boxes":
        per = R.choice((6, 8, 12, 15, 24, 30, 36, 45, 52))
        n = per * R.randint(3, 30) + R.randint(1, per - 1)
        thing, box = R.choice((("eggs", "boxes"), ("pupils", "minibuses"), ("cakes", "trays"), ("books", "shelves"), ("chairs", "rows"), ("pencils", "packs")))
        q = n // per
        if R.random() < 0.6:
            return mcq("%d %s are put into %s. Each one holds %d %s. How many %s are needed so that all the %s fit?" % (n, thing, box, per, thing, box, thing),
                       str(q + 1), [str(q), "%d r %d" % (q, n - q * per), str(q + 2)],
                       "%d ÷ %d = %d remainder %d. The %d left over still need one more, so round <b>up</b> to <b>%d</b>." % (n, per, q, n - q * per, n - q * per, q + 1))
        return mcq("%d %s are put into %s of %d. How many %s can be completely filled?" % (n, thing, box, per, box),
                   str(q), [str(q + 1), "%d r %d" % (q, n - q * per), str(q - 1)],
                   "%d ÷ %d = %d remainder %d. Only full ones count, so round <b>down</b> to <b>%d</b>." % (n, per, q, n - q * per, q))
    if k == "money":
        PR = {"cinema ticket": (650, 1199), "sandwich": (225, 495), "notebook": (85, 349), "bus ticket": (150, 420), "ice cream": (99, 275),
              "football": (499, 1499), "paintbrush": (45, 195), "jigsaw": (399, 999), "comic": (199, 450), "drink": (65, 199)}
        ia, ib = R.sample(sorted(PR), 2)
        a, b = R.randint(*PR[ia]), R.randint(*PR[ib])
        na, nb = R.randint(2, 5), R.randint(2, 4)
        tot = a * na + b * nb
        paid = (tot // 1000 + 1) * 1000 if tot % 1000 else tot + 1000
        return mcq("%s buys %d %s at %s each and %d %s at %s each. %s pays with %s. How much change does %s get?" % (
            nm, na, _pl(ia), money(a), nb, _pl(ib), money(b), he(nm).capitalize(), money(paid), he(nm)),
                   money(paid - tot), [money(x) for x in ok_list((paid - a - b, paid - tot + b, paid - (a * na + b), abs(paid - tot - 100) or 5))],
                   "%d × %s = %s and %d × %s = %s. Total: %s. Change: %s − %s = <b>%s</b>." % (
                       na, money(a), money(a * na), nb, money(b), money(b * nb), money(tot), money(paid), money(tot), money(paid - tot)))
    if k == "change":
        start = R.randint(200, 3000)
        g, s = R.randint(50, 900), R.randint(50, 900)
        if start - s < 0:
            return None
        thing = R.choice(("visitors", "books", "people", "cars", "tickets"))
        place = {"visitors": "a museum", "books": "a library", "people": "a stadium", "cars": "a car park", "tickets": "a box office"}[thing]
        end = start + g - s
        return mcq("There were %s %s at %s. Then %s more arrived and %s left. How many %s were there at the end?" % (ds(start), thing, place, ds(g), ds(s), thing),
                   ds(end), W([start + g + s, start - g + s, end + 100, end - 10]),
                   "%s + %s = %s, then %s − %s = <b>%s</b>." % (ds(start), ds(g), ds(start + g), ds(start + g), ds(s), ds(end)))
    if k == "compare":
        n1, n2 = R.choice((3, 4, 5, 6)), R.choice((8, 10, 12))
        c1, c2 = R.randint(12, 60), R.randint(12, 60)
        if c1 == c2:
            return None
        p1, p2 = c1 * n1, c2 * n2
        thing = R.choice(("pens", "pencils", "rubbers", "glue sticks", "batteries", "bread rolls", "apples"))
        better = "Pack A" if c1 < c2 else "Pack B"
        other = "Pack B" if better == "Pack A" else "Pack A"
        return mcq("Pack A has %d %s for %s. Pack B has %d %s for %s. Which pack is better value, and how much is one in that pack?" % (n1, thing, money(p1), n2, thing, money(p2)),
                   "%s, %s each" % (better, money(min(c1, c2))),
                   ["%s, %s each" % (other, money(max(c1, c2))), "%s, %s each" % (better, money(max(c1, c2))), "%s, %s each" % (other, money(min(c1, c2)))],
                   "Find the cost of one in each pack: %s ÷ %d = %s and %s ÷ %d = %s. The cheaper one is in <b>%s</b>." % (
                       money(p1), n1, money(c1), money(p2), n2, money(c2), better))
    # multi-step
    w = R.randint(3, 9)
    per = R.randint(12, 45)
    days = R.randint(3, 7)
    used = R.randint(5, per * w // 3)
    tot = w * per * days - used
    if tot <= 0:
        return None
    return mcq("A bakery makes %d trays of %d rolls every day for %d days. %d rolls are dropped and thrown away. How many rolls are left to sell?" % (w, per, days, used),
               ds(tot), W([w * per * days + used, w * per - used, w * per * days - used * days, tot + per]),
               "%d × %d = %d rolls a day. %d × %d = %s rolls in total. %s − %d = <b>%s</b>." % (w, per, w * per, w * per, days, ds(w * per * days), ds(w * per * days), used, ds(tot)))


def problems(G):
    old = grab(M2.word_problems, avoid=r"mean|average")
    sets = G.sets([(2, old), (3, ps_new)])
    body = lesson(
        "<p>The reasoning papers have many <b>multi-step</b> problems. Read the question twice, underline the numbers and decide what to do first. "
        "Write down each step so you can check it.</p>"
        "<p>With division in a real problem, think about the remainder: sometimes you round <b>up</b> (enough boxes for everything) and sometimes "
        "<b>down</b> (only full boxes count). Always check the answer makes sense.</p>",
        [("125 pupils, minibuses hold 16", ["125 ÷ 16 = 7 remainder 13.", "The 13 pupils still need a bus."], "8 minibuses"),
         ("4 tickets at £3.75 and 2 at £1.80, paid with £20", ["4 × £3.75 = £15.00, 2 × £1.80 = £3.60.", "£20 − £18.60 = £1.40."], "£1.40")],
        ["Giving a remainder as the answer to a real-life problem.",
         "Using only some of the numbers in a multi-step problem.",
         "Mixing pounds and pence (write £3.75 as 375p if it helps)."])
    return dict(short="Problem Solving", title="KS2 SATs Reasoning: Multi-step Problem Solving",
                meta="KS2 SATs maths reasoning practice: 1000 multi-step word problems with money, remainders, best buys and large numbers, with every step explained.",
                kb="Read twice, plan the steps",
                ks="Write each step down. With remainders, decide whether to round up or down for the real situation.",
                std="Solve multi-step problems in contexts, deciding which operations and methods to use and why, and interpret remainders according to the context",
                body=body, sets=sets,
                faq=[("How do I know which operation to use?", "Picture what is happening: putting together (add), taking away or comparing (subtract), equal groups (multiply), sharing or grouping (divide)."),
                     ("Why is the answer 8 minibuses, not 7 r 13?", "Every pupil must travel, so the 13 left over need another minibus."),
                     ("How many marks are the long problems worth?", "Usually 2 or 3 marks. Show your working: you can earn a mark for a correct method.")])


UNITS = [("place-value-rounding-and-negative-numbers", 1, place_value, "Number"),
         ("factors-multiples-and-primes", 2, number_props, "Number"),
         ("fractions-decimals-and-percentages", 3, fdp, "Fractions, decimals and percentages"),
         ("ratio-and-proportion", 4, ratio, "Ratio and algebra"),
         ("algebra", 5, algebra, "Ratio and algebra"),
         ("problem-solving", 6, problems, "Number")]
