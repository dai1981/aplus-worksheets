# -*- coding: utf-8 -*-
"""11+ Maths (1): arithmetic, place value and rounding, number properties, fractions, decimals and percentages, ratio."""
from fractions import Fraction as Fr
from math import gcd
from sci_common import lesson
from uk_11p_vr import mcq

NAMES = ["Amy", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Kiran", "Lily", "Max", "Nia", "Oscar",
         "Priya", "Ruby", "Sam", "Tom", "Zara", "Leo", "Mia", "Noah", "Aisha", "Ethan", "Freya", "Omar", "Poppy"]


def f(n):
    """number with commas, decimals without trailing zeros; negatives with a real minus"""
    if isinstance(n, Fr):
        n = float(n)
    if isinstance(n, float):
        if abs(n - round(n)) < 1e-9:
            n = int(round(n))
        else:
            s = ("%.4f" % abs(n)).rstrip("0").rstrip(".")
            a, _, b = s.partition(".")
            s = "{:,}".format(int(a)) + ("." + b if b else "")
            return ("−" if n < 0 else "") + s
    return ("−" if n < 0 else "") + "{:,}".format(abs(n))


def gbp(p):
    """pence -> £3.45 or 45p"""
    if p < 100 and p % 1 == 0 and p >= 0:
        return "%dp" % p
    return "£" + "{:,.2f}".format(p / 100.0)


def fr(x):
    x = Fr(x)
    if x.denominator == 1:
        return f(x.numerator)
    w = abs(x.numerator) // x.denominator
    r = abs(x.numerator) % x.denominator
    s = "−" if x < 0 else ""
    if w:
        return "%s%d <span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (s, w, r, x.denominator)
    return "%s<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (s, r, x.denominator)


def gb(x):
    """pounds: £12 or £12.50"""
    x = round(float(x), 2)
    return "£" + ("{:,}".format(int(round(x))) if abs(x - round(x)) < 1e-9 else "{:,.2f}".format(x))


def frp(n, d):
    """a fraction written as it is (not simplified)"""
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (n, d)


def near(a, R, k=4, step=None):
    step = step or max(1, abs(a) // 10)
    out = []
    for d in (step, -step, 2 * step, 10 * step, -10 * step, 1, -1):
        out.append(a + d)
    R.shuffle(out)
    return out


def TIER(lv, *xs):
    return xs[min(int(lv * len(xs)), len(xs) - 1)]


# ============================================================ 1. arithmetic
def arithmetic(G):
    def one(R, lv):
        t = R.random()
        if lv < 0.3:
            k = R.choice(("add", "sub", "mul", "div"))
        elif lv < 0.65:
            k = R.choice(("add", "sub", "mul", "div", "mul", "div", "order"))
        else:
            k = R.choice(("mul", "div", "order", "order", "missing", "dec"))
        if k == "add":
            a, b = R.randint(*TIER(lv, (120, 900), (1200, 9800), (12000, 98000))), R.randint(*TIER(lv, (120, 900), (1200, 9800), (12000, 98000)))
            ans = a + b
            return mcq("Work out %s + %s" % (f(a), f(b)), f(ans), [f(ans - 10), f(ans + 100), f(ans - 100), f(ans + 1000), f(ans - 1)],
                       "%s + %s = <b>%s</b>. Line up the units and carry when a column makes 10 or more." % (f(a), f(b), f(ans)))
        if k == "sub":
            a = R.randint(*TIER(lv, (300, 999), (3000, 9999), (30000, 99999)))
            b = R.randint(a // 4, a - 11)
            ans = a - b
            wr = [f(ans + 10), f(ans - 10), f(ans + 100), f(a + b)]
            # the 'take the smaller digit from the larger' mistake
            sa, sb = str(a), str(b).rjust(len(str(a)), "0")
            bad = int("".join(str(abs(int(x) - int(y))) for x, y in zip(sa, sb)))
            if bad != ans:
                wr.insert(0, f(bad))
            return mcq("Work out %s − %s" % (f(a), f(b)), f(ans), wr,
                       "%s − %s = <b>%s</b>. Check by adding: %s + %s = %s." % (f(a), f(b), f(ans), f(ans), f(b), f(a)))
        if k == "mul":
            a = R.randint(*TIER(lv, (12, 99), (112, 999), (1012, 4999)))
            b = R.randint(*TIER(lv, (3, 9), (12, 49), (13, 99)))
            ans = a * b
            wr = [f(ans + a), f(ans - a), f(ans + 10), f(a * (b % 10) + a * (b // 10))] if b >= 10 else [f(ans + a), f(ans - a), f(ans + 10), f(ans + 100)]
            return mcq("Work out %s × %s" % (f(a), f(b)), f(ans), wr,
                       "%s × %s = <b>%s</b>." % (f(a), f(b), f(ans)) + (" Split it: %s × %d + %s × %d." % (f(a), b // 10 * 10, f(a), b % 10) if b >= 10 else ""))
        if k == "div":
            b = R.randint(*TIER(lv, (3, 9), (6, 12), (12, 25)))
            q = R.randint(*TIER(lv, (12, 99), (34, 499), (45, 999)))
            r = 0 if lv < 0.5 or R.random() < 0.6 else R.randint(1, b - 1)
            a = b * q + r
            if r:
                ans = "%s remainder %d" % (f(q), r)
                wr = ["%s remainder %d" % (f(q), r + 1 if r + 1 < b else r - 1), "%s remainder %d" % (f(q + 1), r), "%s remainder %d" % (f(q - 1), r), "%s" % f(q)]
                return mcq("Work out %s ÷ %d" % (f(a), b), ans, wr, "%d × %s = %s, and %s − %s = %d left over, so the answer is <b>%s</b>." % (b, f(q), f(b * q), f(a), f(b * q), r, ans))
            return mcq("Work out %s ÷ %d" % (f(a), b), f(q), [f(q + 1), f(q - 1), f(q + 10), f(q * 10)],
                       "%s ÷ %d = <b>%s</b>. Check: %s × %d = %s." % (f(a), b, f(q), f(q), b, f(a)))
        if k == "order":
            a, b, c = R.randint(2, 12), R.randint(2, 12), R.randint(2, 12)
            d = R.randint(2, 20)
            form = R.choice(("a + b × c", "a × b − c", "(a + b) × c", "a × (b + c) − d", "d + a × b − c", "a² + b × c"))
            ex = form.replace("a", str(a)).replace("b", str(b)).replace("c", str(c)).replace("d", str(d))
            lr = ex.replace("×", "*").replace("²", "**2").replace("−", "-")
            val = eval(lr)
            # wrong: work left to right
            import re
            toks = re.findall(r"\d+|\*\*2|[+\-*]", lr.replace("(", "").replace(")", ""))
            acc = None
            try:
                acc = int(toks[0])
                i = 1
                while i < len(toks):
                    op = toks[i]
                    if op == "**2":
                        acc = acc ** 2
                        i += 1
                        continue
                    n = int(toks[i + 1])
                    acc = acc + n if op == "+" else acc - n if op == "-" else acc * n
                    i += 2
            except Exception:
                acc = val + 7
            return mcq("Work out %s" % ex.replace("-", "−"), f(val), [f(acc), f(val + 1), f(val - 2), f(val + 10)],
                       "Do brackets first, then powers, then × and ÷, then + and − (BIDMAS). %s = <b>%s</b>." % (ex.replace("-", "−"), f(val)))
        if k == "missing":
            a, b = R.randint(11, 99), R.randint(3, 15)
            op = R.choice(("×", "+", "−", "÷"))
            if op == "×":
                q, ans = "□ × %d = %s" % (b, f(a * b)), a
            elif op == "+":
                q, ans = "%s + □ = %s" % (f(a * 7), f(a * 7 + b * 13)), b * 13
            elif op == "−":
                q, ans = "%s − □ = %s" % (f(a * 9), f(a * 9 - b * 7)), b * 7
            else:
                q, ans = "□ ÷ %d = %d" % (b, a), a * b
            return mcq("What number goes in the box?<br><b>%s</b>" % q, f(ans), [f(ans + 1), f(ans - b), f(ans + 10), f(ans * 2)],
                       "Use the inverse operation. The missing number is <b>%s</b>." % f(ans))
        a = R.randint(12, 999) / 10.0
        b = R.choice((2, 3, 4, 5, 6, 7, 8, 9)) if R.random() < 0.5 else R.randint(11, 99) / 10.0
        if R.random() < 0.5:
            ans = round(a * b, 2)
            return mcq("Work out %s × %s" % (f(a), f(b)), f(ans), [f(ans * 10), f(round(ans / 10, 3)), f(ans + 1), f(round(ans + 0.1, 2))],
                       "Multiply without the decimal points, then put back the same number of decimal places. %s × %s = <b>%s</b>." % (f(a), f(b), f(ans)))
        ans = round(a + b, 2)
        return mcq("Work out %s + %s" % (f(a), f(b)), f(ans), [f(round(ans + 1, 2)), f(round(ans - 0.1, 2)), f(round(ans * 10, 1)), f(round(ans + 0.01, 2))],
                   "Line up the decimal points. %s + %s = <b>%s</b>." % (f(a), f(b), f(ans)))

    import uk_sats_var as V
    gm = lambda R, lv: (R.randint(12, 999), R.randint(3, 9) if lv < 0.5 else R.randint(12, 49))
    gd = lambda R, lv: (lambda b: (R.randint(12, 400) * b, b))(R.randint(3, 9) if lv < 0.5 else R.randint(11, 25))
    sets = G.sets([(8, one)] + V.whole("mul", gm)[:3] + V.whole("div", gd)[:3] + V.addsub()[:2] + V.orderops()[:1])
    body = lesson(
        "<p>11+ tests expect quick, accurate written methods: column addition and subtraction, short and long multiplication, "
        "and short division. Always <b>estimate first</b> so you can spot an answer that is far too big or too small.</p>"
        "<p>When a calculation has several steps, use <b>BIDMAS</b>: brackets, indices (powers), division and multiplication, addition and subtraction.</p>",
        [("4,307 − 1,869", ["Estimate: 4,300 − 1,900 ≈ 2,400.", "Column subtraction with exchanging: 2,438."], "2,438"),
         ("6 + 4 × 3", ["Multiply first: 4 × 3 = 12.", "Then add: 6 + 12 = 18 (not 30)."], "18")],
        ["Taking the smaller digit from the larger in subtraction instead of exchanging.",
         "Working left to right and ignoring BIDMAS.",
         "Losing track of the decimal point when multiplying decimals."])
    return dict(short="Arithmetic", title="11+ Maths Arithmetic: Written and Mental Methods",
                meta="11+ maths arithmetic practice: 1000 questions on adding, subtracting, multiplying, dividing, BIDMAS and decimals, with answers and explanations.",
                kb="Estimate first, then calculate",
                ks="Use column methods and BIDMAS. A quick estimate shows when an answer is far too big or too small.",
                std="Arithmetic: the four operations with whole numbers and decimals, remainders, missing numbers and the order of operations",
                body=body, sets=sets,
                faq=[("Do I need to know times tables?", "Yes. Knowing every fact up to 12 × 12 makes multiplication and division much faster."),
                     ("What is BIDMAS?", "The order to do a calculation: Brackets, Indices, Division and Multiplication, Addition and Subtraction."),
                     ("How do I check a division?", "Multiply your answer by the number you divided by and add any remainder. You should get back to where you started.")])


# ============================================================ 2. place value and rounding
WORDS = {0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
         11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen",
         19: "nineteen", 20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}


def say(n):
    if n < 20:
        return WORDS[n]
    if n < 100:
        return WORDS[n // 10 * 10] + ("-" + WORDS[n % 10] if n % 10 else "")
    if n < 1000:
        return WORDS[n // 100] + " hundred" + (" and " + say(n % 100) if n % 100 else "")
    if n < 1000000:
        return say(n // 1000) + " thousand" + ((" and " if n % 1000 < 100 else " ") + say(n % 1000) if n % 1000 else "")
    return say(n // 1000000) + " million" + ((" and " if n % 1000000 < 100 else " ") + say(n % 1000000) if n % 1000000 else "")


PLACES = ["ones", "tens", "hundreds", "thousands", "ten thousands", "hundred thousands", "millions"]


def place_value(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("value", "round", "words"), ("value", "round", "words", "neg", "order"),
                          ("round", "dround", "neg", "order", "words", "value", "sf")))
        if k == "value":
            n = R.randint(*TIER(lv, (1000, 99999), (10000, 999999), (100000, 9999999)))
            s = str(n)
            uniq = [j for j in range(len(s)) if s[j] != "0" and s.count(s[j]) == 1]
            if not uniq:
                return None
            i = R.choice(uniq)
            p = len(s) - 1 - i
            v = int(s[i]) * 10 ** p
            hi = s[:i] + "<b><u>" + s[i] + "</u></b>" + s[i + 1:]
            hi = f(n)
            return mcq("What is the value of the digit %s in %s?" % (s[i], f(n)), f(v),
                       [f(v * 10), f(max(v // 10, 1) if v >= 10 else v * 100), s[i], f(v * 100)],
                       "The %s is in the %s column, so it is worth <b>%s</b>." % (s[i], PLACES[p], f(v)))
        if k == "round":
            n = R.randint(*TIER(lv, (100, 9999), (1000, 99999), (10000, 999999)))
            to = R.choice(TIER(lv, (10, 100), (10, 100, 1000), (100, 1000, 10000)))
            if n < to:
                return None
            ans = (n + to // 2) // to * to
            down = n // to * to
            up = down + to
            wr = [f(down if ans == up else up), f(ans + to), f((n + 5) // 10 * 10) if to != 10 else f(ans + 100)]
            return mcq("Round %s to the nearest %s." % (f(n), f(to)), f(ans), wr,
                       "%s is between %s and %s. Look at the digit after the %s: it is %s, so round %s. Answer: <b>%s</b>." % (
                           f(n), f(down), f(up), {10: "tens", 100: "hundreds", 1000: "thousands", 10000: "ten thousands"}[to],
                           str(n % to * 10 // to), "up" if ans == up else "down", f(ans)))
        if k == "dround":
            n = R.randint(1000, 99999) / 1000.0
            dp = R.choice((1, 2))
            ans = round(n + 1e-9, dp)
            return mcq("Round %s to %d decimal place%s." % (f(n), dp, "" if dp == 1 else "s"), ("%." + str(dp) + "f") % ans,
                       [("%." + str(dp) + "f") % (ans + 10 ** -dp), ("%." + str(dp) + "f") % (ans - 10 ** -dp), ("%." + str(dp + 1) + "f") % n if len(f(n).split(".")[-1]) > dp + 1 else f(round(n)), "%d" % round(n)],
                       "Look at the next decimal place to decide whether to round up or down: <b>%s</b>." % (("%." + str(dp) + "f") % ans))
        if k == "words":
            n = R.randint(*TIER(lv, (101, 9999), (1001, 99999), (10001, 2999999)))
            if R.random() < 0.5:
                return mcq("Write %s in figures." % say(n), f(n), [f(n * 10 if n < 100000 else n + 90000), f(int(str(n)[:-1] + "0") + 1 if n % 10 else n + 1), f(n + 1000), f(n - 100)],
                           "%s = <b>%s</b>." % (say(n).capitalize(), f(n)))
            return mcq("Which is %s in words?" % f(n), say(n), [say(n + 1000), say(n + 10), say(n - 100 if n > 200 else n + 100)],
                       "%s is <b>%s</b>." % (f(n), say(n)))
        if k == "neg":
            a = R.randint(-15, 10)
            b = R.randint(3, 20)
            c = R.choice(("rise", "fall", "diff"))
            if c == "rise":
                ans = a + b
                q = "The temperature is %s°C. It rises by %d°C. What is the new temperature?" % (f(a), b)
            elif c == "fall":
                ans = a - b
                q = "The temperature is %s°C. It falls by %d°C. What is the new temperature?" % (f(a), b)
            else:
                lo = a - b
                q = "At night it was %s°C. By lunchtime it was %s°C. How many degrees warmer was it at lunchtime?" % (f(lo), f(a))
                ans = b
                return mcq(q, "%d°C" % ans, ["%d°C" % abs(a + lo) if abs(a + lo) != ans else "%d°C" % (ans + 2), "%d°C" % (ans + 1), "%d°C" % (ans - 1)],
                           "Count up from %s to %s on a number line: <b>%d°C</b>." % (f(lo), f(a), ans))
            return mcq(q, "%s°C" % f(ans), ["%s°C" % f(-ans) if ans else "1°C", "%s°C" % f(ans + 1), "%s°C" % f(ans - 1), "%s°C" % f(ans + 2)],
                       "Use a number line: %s %s %d = <b>%s°C</b>." % (f(a), "+" if c == "rise" else "−", b, f(ans)))
        if k == "order":
            base = R.randint(1000, 9000) / 1000.0
            if lv > 0.5:
                xs = sorted({round(base + R.choice((-1, 1)) * R.choice((0.1, 0.01, 0.001, 0.09, 0.2)), 3) for _ in range(6)} | {base})
            else:
                b0 = R.randint(1000, 9000)
                xs = sorted({b0 + R.choice((-1, 1)) * R.choice((1, 10, 100, 9, 90)) for _ in range(6)} | {b0})
            if len(xs) < 4:
                return None
            xs = R.sample(xs, 4)
            big = max(xs) if R.random() < 0.5 else min(xs)
            word = "largest" if big == max(xs) else "smallest"
            return mcq("Which number is the %s? %s" % (word, ", ".join(f(x) for x in xs)), f(big), [f(x) for x in xs if x != big],
                       "Compare the digits from the left, place by place. The %s is <b>%s</b>." % (word, f(big)))
        n = R.randint(1000, 99999) if R.random() < 0.6 else R.randint(1000, 99999) / 1000.0
        sf = R.choice((1, 2))
        from math import floor, log10
        e = floor(log10(abs(n)))
        ans = round(n, -int(e) + sf - 1)
        return mcq("Round %s to %d significant figure%s." % (f(n), sf, "" if sf == 1 else "s"), f(ans),
                   [f(round(n, -int(e) + sf)), f(round(n, -int(e) + sf - 2)), f(ans + 10 ** (e - sf + 1))],
                   "Count significant figures from the first non-zero digit. Answer: <b>%s</b>." % f(ans))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Each column is worth ten times the column to its right: ones, tens, hundreds, thousands … and to the right of the decimal point, "
        "tenths, hundredths, thousandths.</p>"
        "<p>To <b>round</b>, find the two numbers it lies between and look at the next digit: 5 or more rounds up, 4 or less rounds down.</p>",
        [("Round 46,512 to the nearest thousand", ["It is between 46,000 and 47,000.", "The hundreds digit is 5, so round up."], "47,000"),
         ("−4°C, then the temperature rises 9°C", ["Count up on a number line: −4 → 0 is 4, then 5 more."], "5°C")],
        ["Rounding to the wrong column.",
         "Thinking 3.45 is bigger than 3.5 because 45 is bigger than 5.",
         "Counting from −4 to 5 as 1 step instead of 9."])
    return dict(short="Place Value and Rounding", title="11+ Maths Place Value, Rounding and Negative Numbers",
                meta="11+ maths place value practice: 1000 questions on digit values, rounding, ordering decimals, numbers in words and negative numbers, with answers.",
                kb="Each column is ten times the next",
                ks="Find the right column, then look at the digit after it to round. Use a number line for negative numbers.",
                std="Place value: read, write, order and round whole numbers and decimals, and calculate with negative numbers",
                body=body, sets=sets,
                faq=[("How do I compare decimals?", "Line up the decimal points and compare digit by digit from the left. Add zeros if it helps: 3.5 = 3.50, which is more than 3.45."),
                     ("What is a significant figure?", "The first non-zero digit is the first significant figure. 0.0483 to 1 significant figure is 0.05."),
                     ("How do I add negative numbers?", "Use a number line. Adding moves right, subtracting moves left.")])


# ============================================================ 3. number properties
PRIMES = [p for p in range(2, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def factors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def number_properties(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("prime", "factor", "multiple", "square", "both"), ("prime", "factor", "hcf", "lcm", "square", "both", "both"),
                          ("hcf", "lcm", "pf", "both", "cube", "nfac", "prime", "both")))
        if k == "both":
            k1 = R.randint(3, 9)
            N = R.choice((24, 36, 48, 60, 72, 84, 90, 96, 100, 120))
            P = {"a square number": lambda x: int(x ** 0.5) ** 2 == x, "a prime number": lambda x: x in PRIMES,
                 "a multiple of %d" % k1: lambda x: x % k1 == 0, "a factor of %d" % N: lambda x: N % x == 0,
                 "an even number": lambda x: x % 2 == 0, "an odd number": lambda x: x % 2 == 1, "a cube number": lambda x: round(x ** (1 / 3.0)) ** 3 == x}
            a, b = R.sample(sorted(P), 2)
            if {a, b} == {"an even number", "an odd number"}:
                return None
            pool = list(range(2, 101))
            yes = [x for x in pool if P[a](x) and P[b](x)]
            one_only = [x for x in pool if P[a](x) != P[b](x)]
            if not yes or len(one_only) < 3:
                return None
            ans = R.choice(yes)
            ws = R.sample(one_only, 3)
            return mcq("Which number is both %s and %s? %s" % (a, b, ", ".join(map(str, sorted(ws + [ans])))), str(ans), [str(x) for x in ws],
                       "<b>%d</b> is %s and %s. Each of the others is only one of these." % (ans, a, b))
        if k == "prime":
            hi = TIER(lv, 50, 100, 200)
            p = R.choice([x for x in PRIMES if x < hi and x > 10])
            comp = [x for x in range(11, hi) if x not in PRIMES and x % 2 and x % 5]
            w = R.sample(comp, 3)
            return mcq("Which of these numbers is a prime number? %s" % ", ".join(sorted([str(p)] + [str(x) for x in w], key=int)), str(p), [str(x) for x in w],
                       "%s. <b>%d</b> has only two factors, 1 and itself." % ("; ".join("%d = %d × %d" % (x, min(d for d in range(3, x) if x % d == 0), x // min(d for d in range(3, x) if x % d == 0)) for x in w), p))
        if k == "factor":
            n = R.choice([x for x in range(24, TIER(lv, 60, 120, 200)) if len(factors(x)) >= 6])
            fs = factors(n)
            ans = R.choice(fs[1:-1])
            wr = [x for x in range(2, n) if n % x and abs(x - ans) < 12]
            if len(wr) < 3:
                return None
            ws = R.sample(wr, 3)
            return mcq("Which of these is a factor of %d? %s" % (n, ", ".join(map(str, sorted(ws + [ans])))), str(ans), [str(x) for x in ws],
                       "%d ÷ %d = %d exactly, so <b>%d</b> is a factor. The factors of %d are %s." % (n, ans, n // ans, ans, n, ", ".join(map(str, fs))))
        if k == "multiple":
            a = R.randint(3, 12)
            ans = a * R.randint(6, 15)
            wr = R.sample([ans + d for d in (1, 2, -1, a + 1, -2, 3, -3, a - 1) if (ans + d) % a], 3)
            return mcq("Which of these is a multiple of %d? %s" % (a, ", ".join(map(str, sorted(wr + [ans])))), str(ans), [str(x) for x in wr],
                       "%d = %d × %d, so <b>%d</b> is in the %d times table." % (ans, a, ans // a, ans, a))
        if k == "hcf":
            g = R.randint(2, 15)
            a, b = g * R.randint(2, 9), g * R.randint(2, 9)
            if a == b or gcd(a, b) != g:
                return None
            return mcq("What is the highest common factor of %d and %d?" % (a, b), str(g), [str(x) for x in (a * b // g, g * 2, max(1, g // 2), min(a, b), g + 1)],
                       "Factors of %d: %s. Factors of %d: %s. The highest in both lists is <b>%d</b>." % (a, ", ".join(map(str, factors(a))), b, ", ".join(map(str, factors(b))), g))
        if k == "lcm":
            a, b = R.randint(3, 15), R.randint(3, 15)
            if a == b:
                return None
            l = a * b // gcd(a, b)
            if R.random() < 0.4:
                q = "One bell rings every %d minutes and another every %d minutes. They ring together at 9:00. After how many minutes do they next ring together?" % (a, b)
                return mcq(q, "%d minutes" % l, ["%d minutes" % x for x in (a * b if a * b != l else l * 2, a + b, l + a, max(a, b))],
                           "Find the lowest common multiple of %d and %d: <b>%d minutes</b>." % (a, b, l))
            return mcq("What is the lowest common multiple of %d and %d?" % (a, b), str(l), [str(x) for x in (a * b if a * b != l else l * 2, l + a, l - 1, a + b, gcd(a, b))],
                       "Multiples of %d: %s … Multiples of %d: %s … The first number in both lists is <b>%d</b>." % (
                           a, ", ".join(str(a * i) for i in range(1, l // a + 1)), b, ", ".join(str(b * i) for i in range(1, l // b + 1)), l))
        if k == "square":
            n = R.randint(4, TIER(lv, 12, 15, 20))
            if R.random() < 0.5:
                return mcq("What is %d²?" % n, str(n * n), [str(2 * n), str(n * n + n), str((n - 1) * (n + 1) if n > 4 else n * n + 1), str(n * n - n)],
                           "%d² means %d × %d = <b>%d</b>." % (n, n, n, n * n))
            return mcq("What is the square root of %d?" % (n * n), str(n), [str(n * n // 2), str(n + 1), str(n - 1), str(n * 2)],
                       "%d × %d = %d, so √%d = <b>%d</b>." % (n, n, n * n, n * n, n))
        if k == "cube":
            n = R.randint(2, TIER(lv, 5, 6, 10))
            return mcq("What is %d³?" % n, str(n ** 3), [str(3 * n), str(n * n), str((n + 1) ** 3), str(n ** 3 + n)],
                       "%d³ = %d × %d × %d = <b>%d</b>." % (n, n, n, n, n ** 3))
        if k == "pf":
            ps = sorted(R.choice(PRIMES[:5]) for _ in range(R.randint(3, 4)))
            n = 1
            for p in ps:
                n *= p
            if n > 400:
                return None
            ans = " × ".join(map(str, ps))
            alt = sorted(ps[:-1] + [ps[-1] + 1])
            wr = [" × ".join(map(str, alt)), " × ".join(map(str, ps[1:])) + " × 2" if ps[0] != 2 else " × ".join(map(str, ps)) + " × 2",
                  "%d × %d" % (ps[0], n // ps[0])]
            return mcq("Which is %d written as a product of prime factors?" % n, ans, wr,
                       "Keep dividing by primes: %d = <b>%s</b>. Every factor in the answer must be prime." % (n, ans))
        n = R.choice([x for x in range(12, 100) if len(factors(x)) >= 4])
        c = len(factors(n))
        return mcq("How many factors does %d have?" % n, str(c), [str(c + 1), str(c - 1), str(c + 2)],
                   "Find them in pairs: %s. That is <b>%d</b> factors." % (", ".join("%d × %d" % (d, n // d) for d in factors(n) if d * d <= n), c))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A <b>factor</b> divides into a number exactly; a <b>multiple</b> is in its times table. A <b>prime</b> has exactly two factors (1 is not prime). "
        "Square numbers are n × n and cube numbers are n × n × n.</p>"
        "<p>The <b>highest common factor</b> (HCF) is the biggest factor two numbers share; the <b>lowest common multiple</b> (LCM) is the first multiple they share.</p>",
        [("HCF of 24 and 36", ["Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24.", "Factors of 36 include 12. 12 is the highest in both."], "12"),
         ("LCM of 6 and 8", ["Multiples of 6: 6, 12, 18, 24 …", "Multiples of 8: 8, 16, 24 …"], "24")],
        ["Thinking 1 is a prime number.", "Mixing up factors and multiples.", "Multiplying two numbers for the LCM when they share a factor (6 × 8 = 48, but the LCM is 24)."])
    return dict(short="Number Properties", title="11+ Maths Factors, Multiples, Primes, Squares and Cubes",
                meta="11+ maths number properties practice: 1000 questions on factors, multiples, primes, HCF, LCM, square and cube numbers, with answers.",
                kb="Factors divide in; multiples are times tables",
                ks="Primes have exactly two factors. HCF is the biggest shared factor; LCM is the first shared multiple.",
                std="Number properties: factors, multiples, prime numbers, prime factors, HCF, LCM, square and cube numbers",
                body=body, sets=sets,
                faq=[("Which primes should I know?", "Learn the primes up to 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47."),
                     ("Why is 1 not prime?", "A prime has exactly two different factors. 1 has only one factor, itself."),
                     ("How do I find prime factors?", "Divide by the smallest prime that works, again and again, until you reach 1. Use a factor tree.")])


# ============================================================ 4. fractions
def fractions(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("of", "simp", "equiv", "cmp"), ("of", "add", "sub", "simp", "mixed", "cmp", "word"),
                          ("add", "sub", "mul", "div", "word", "mixed", "of")))
        if k == "of":
            d = R.randint(2, 12)
            n = R.randint(1, d - 1)
            if gcd(n, d) != 1:
                return None
            amt = d * R.randint(3, TIER(lv, 12, 30, 90))
            ans = amt // d * n
            unit = R.choice(("", "£", "kg", "cm", "m"))
            fmt = (lambda v: "£%s" % f(v)) if unit == "£" else (lambda v: f(v) + (" " + unit if unit else ""))
            return mcq("What is %s of %s?" % (frp(n, d), fmt(amt)), fmt(ans), [fmt(amt // d), fmt(amt * n), fmt(amt - ans) if amt - ans != ans else fmt(ans + 1), fmt(ans + amt // d)],
                       "Divide by the denominator, then multiply by the numerator: %s ÷ %d = %s, × %d = <b>%s</b>." % (f(amt), d, f(amt // d), n, fmt(ans)))
        if k == "simp":
            d0 = R.randint(3, 12)
            n0 = R.randint(1, d0 - 1)
            if gcd(n0, d0) != 1:
                return None
            m = R.randint(2, 9)
            return mcq("Write %s in its simplest form." % frp(n0 * m, d0 * m), fr(Fr(n0, d0)),
                       [frp(n0 * m // 2, d0 * m // 2) if m % 2 == 0 and m > 2 else frp(n0 + 1, d0), frp(n0, d0 + 1), frp(d0, n0) if n0 > 1 else frp(n0 + 1, d0 + 1)],
                       "Divide the top and bottom by %d: <b>%s</b>." % (m, fr(Fr(n0, d0))))
        if k == "equiv":
            d = R.randint(3, 10)
            n = R.randint(1, d - 1)
            m = R.randint(2, 8)
            return mcq("Find the missing number: %s = <span class='fr'><span class='fn'>□</span><span class='fd'>%d</span></span>" % (frp(n, d), d * m),
                       str(n * m), [str(n + m), str(n * m + 1), str(d * m - n), str(n * (m + 1))],
                       "%d × %d = %d, so multiply the top by %d too: <b>%d</b>." % (d, m, d * m, m, n * m))
        if k == "cmp":
            xs = set()
            while len(xs) < 4:
                d = R.randint(2, 12)
                xs.add(Fr(R.randint(1, d - 1), d))
            xs = list(xs)
            big = max(xs) if R.random() < 0.6 else min(xs)
            w = "largest" if big == max(xs) else "smallest"
            return mcq("Which fraction is the %s? %s" % (w, ", ".join(fr(x) for x in xs)), fr(big), [fr(x) for x in xs if x != big],
                       "Change them to decimals (or a common denominator): %s. The %s is <b>%s</b>." % (", ".join("%s ≈ %.2f" % (fr(x), float(x)) for x in xs), w, fr(big)))
        if k in ("add", "sub"):
            d1, d2 = R.randint(2, 10), R.randint(2, 10)
            a, b = Fr(R.randint(1, d1 - 1), d1), Fr(R.randint(1, d2 - 1), d2)
            if lv > 0.6 and R.random() < 0.5:
                a += R.randint(1, 3)
            if k == "sub" and a < b:
                a, b = b, a
            ans = a + b if k == "add" else a - b
            if ans <= 0:
                return None
            bad = Fr(a.numerator + b.numerator, a.denominator + b.denominator) if k == "add" else Fr(abs(a.numerator - b.numerator) or 1, abs(a.denominator - b.denominator) or 1)
            wr = [fr(bad), fr(ans + Fr(1, ans.denominator)), fr(ans - Fr(1, ans.denominator)) if ans - Fr(1, ans.denominator) > 0 else fr(ans * 2), fr(ans + 1)]
            return mcq("Work out %s %s %s. Give your answer in its simplest form." % (fr(a), "+" if k == "add" else "−", fr(b)), fr(ans), wr,
                       "Use a common denominator, then %s the numerators: <b>%s</b>." % ("add" if k == "add" else "subtract", fr(ans)))
        if k == "mul":
            a, b = Fr(R.randint(1, 8), R.randint(2, 9)), Fr(R.randint(1, 8), R.randint(2, 9))
            if a >= 1 or b >= 1:
                return None
            ans = a * b
            return mcq("Work out %s × %s" % (fr(a), fr(b)), fr(ans), [fr(a + b) if a + b != ans else fr(ans * 2), fr(Fr(a.numerator * b.numerator, a.denominator + b.denominator)), fr(a / b) if a / b != ans else fr(ans + Fr(1, 10))],
                       "Multiply the tops and multiply the bottoms, then simplify: <b>%s</b>." % fr(ans))
        if k == "div":
            a = Fr(R.randint(1, 8), R.randint(2, 9))
            b = Fr(1, R.randint(2, 8)) if R.random() < 0.5 else R.randint(2, 6)
            if a >= 1:
                return None
            ans = a / b
            return mcq("Work out %s ÷ %s" % (fr(a), fr(b)), fr(ans), [fr(a * b) if a * b != ans else fr(ans + 1), fr(1 / ans) if 1 / ans != ans else fr(ans * 2), fr(ans + Fr(1, 2))],
                       "Dividing by a fraction is the same as multiplying by it turned upside down: <b>%s</b>." % fr(ans))
        if k == "mixed":
            d = R.randint(2, 9)
            w = R.randint(1, 6)
            n = R.randint(1, d - 1)
            if gcd(n, d) != 1:
                return None
            if R.random() < 0.5:
                return mcq("Write %s as an improper fraction." % fr(Fr(w * d + n, d)), frp(w * d + n, d),
                           [frp(w + n, d), frp(w * n + d, d), frp(w * d - n, d), frp(w * d + n, d + 1)],
                           "%d × %d = %d, plus %d = %d. So it is <b>%s</b>." % (w, d, w * d, n, w * d + n, frp(w * d + n, d)))
            return mcq("Write %s as a mixed number." % frp(w * d + n, d), fr(Fr(w * d + n, d)),
                       [fr(Fr((w + 1) * d + n, d)), fr(Fr((w - 1) * d + n, d)) if w > 1 else fr(Fr(w * d + n + 1, d)), "%d %s" % (w, frp(n + 1, d)) if n + 1 < d else "%d %s" % (w, frp(n, d + 1))],
                       "%d ÷ %d = %d remainder %d, so it is <b>%s</b>." % (w * d + n, d, w, n, fr(Fr(w * d + n, d))))
        nm = R.choice(NAMES)
        tot = R.randint(4, 30) * 12
        a, b = Fr(1, R.choice((3, 4, 6))), Fr(1, R.choice((2, 3, 4)))
        spent = tot * a
        rest = (tot - spent) * b
        left = tot - spent - rest
        if left <= 0 or spent.denominator != 1 or rest.denominator != 1:
            return None
        return mcq("%s has £%d. She spends %s of it on a book and then %s of what is left on a game. How much money does she have left?" % (nm, tot, fr(a), fr(b)) if nm in ("Amy", "Chloe", "Ella", "Grace", "Isla", "Lily", "Nia", "Priya", "Ruby", "Zara", "Mia", "Aisha", "Freya", "Poppy")
                   else "%s has £%d. He spends %s of it on a book and then %s of what is left on a game. How much money does he have left?" % (nm, tot, fr(a), fr(b)),
                   "£%s" % f(left), ["£%s" % f(tot - tot * a - tot * b), "£%s" % f(rest), "£%s" % f(spent), "£%s" % f(left + 2)],
                   "Book: %s of £%d = £%s, leaving £%s. Game: %s of £%s = £%s. Left: <b>£%s</b>." % (fr(a), tot, f(spent), f(tot - spent), fr(b), f(tot - spent), f(rest), f(left)))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>To find a fraction of an amount, <b>divide by the denominator and multiply by the numerator</b>. "
        "To add or subtract fractions, first give them the same denominator. To multiply, multiply tops and bottoms. "
        "To divide, turn the second fraction upside down and multiply.</p>",
        [("¾ of 48", ["48 ÷ 4 = 12.", "12 × 3 = 36."], "36"),
         ("⅔ + ¼", ["Common denominator 12: 8/12 + 3/12."], "11/12")],
        ["Adding the denominators (1/2 + 1/3 is not 2/5).",
         "In two-step problems, taking the second fraction of the whole amount instead of what is left.",
         "Not simplifying the answer."])
    return dict(short="Fractions", title="11+ Maths Fractions: Amounts, Calculations and Word Problems",
                meta="11+ maths fractions practice: 1000 questions on fractions of amounts, simplifying, comparing, adding, multiplying, dividing and word problems, with answers.",
                kb="Divide by the bottom, times by the top",
                ks="Use a common denominator to add or subtract. In two-step problems, the second fraction is of what is left.",
                std="Fractions: equivalent fractions, simplifying, comparing, mixed numbers, the four operations and fractions of amounts",
                body=body, sets=sets,
                faq=[("How do I compare fractions quickly?", "Change them to the same denominator, or to decimals. ⅗ = 0.6 and ⅝ = 0.625, so ⅝ is bigger."),
                     ("What is an improper fraction?", "A fraction whose top is bigger than its bottom, such as 7/4. As a mixed number it is 1¾."),
                     ("Why turn the fraction upside down to divide?", "Dividing by ½ asks how many halves fit in, which is the same as multiplying by 2.")])


# ============================================================ 5. decimals and percentages
def percentages(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("pof", "conv", "conv", "cmp"), ("pof", "conv", "chg", "word", "cmp", "find"),
                          ("chg", "word", "find", "rev", "pof", "inc")))
        if k == "pof":
            p = R.choice(TIER(lv, (10, 50, 25, 20, 75), (5, 15, 30, 40, 60, 35), (12.5, 17.5, 45, 65, 85, 2.5)))
            amt = R.randint(2, TIER(lv, 40, 80, 120)) * 20
            ans = amt * p / 100.0
            return mcq("What is %s%% of %s?" % (f(p), f(amt)), f(ans), [f(amt * p / 10.0), f(amt - ans), f(ans + amt / 10.0), f(p)],
                       "%s%% of %s: find 10%% (%s) or 1%% (%s) and build up. Answer: <b>%s</b>." % (f(p), f(amt), f(amt / 10.0), f(amt / 100.0), f(ans)))
        if k == "conv":
            pairs = [(Fr(1, 2), "0.5", "50%"), (Fr(1, 4), "0.25", "25%"), (Fr(3, 4), "0.75", "75%"), (Fr(1, 5), "0.2", "20%"), (Fr(2, 5), "0.4", "40%"),
                     (Fr(3, 5), "0.6", "60%"), (Fr(4, 5), "0.8", "80%"), (Fr(1, 10), "0.1", "10%"), (Fr(3, 10), "0.3", "30%"), (Fr(7, 10), "0.7", "70%"),
                     (Fr(9, 10), "0.9", "90%"), (Fr(1, 8), "0.125", "12.5%"), (Fr(3, 8), "0.375", "37.5%"), (Fr(1, 20), "0.05", "5%"), (Fr(3, 20), "0.15", "15%"),
                     (Fr(1, 25), "0.04", "4%"), (Fr(7, 20), "0.35", "35%"), (Fr(9, 25), "0.36", "36%"), (Fr(1, 100), "0.01", "1%"), (Fr(5, 8), "0.625", "62.5%")]
            x = R.choice(pairs)
            a, b = R.sample((0, 1, 2), 2)
            show = [fr(x[0]), x[1], x[2]]
            names = ["a fraction in its simplest form", "a decimal", "a percentage"]
            others = [p for p in pairs if p != x]
            R.shuffle(others)
            wr = [(fr(p[0]), p[1], p[2])[b] for p in others[:2]]
            if b == 1:
                wr.append(x[2].rstrip("%"))
            elif b == 2:
                wr.append(x[1] + "%")
            else:
                wr.append(frp(int(x[2].rstrip("%").split(".")[0]), 10) if "." not in x[2] and int(x[2].rstrip("%")) < 10 else frp(x[0].numerator + 1, x[0].denominator))
            return mcq("Write %s as %s." % (show[a], names[b]), show[b], wr, "%s = %s = %s. The answer is <b>%s</b>." % tuple(show + [show[b]]))
        if k == "cmp":
            vals = R.sample([(0.4, "40%"), (0.45, "0.45"), (Fr(3, 8), fr(Fr(3, 8))), (0.38, "38%"), (Fr(2, 5), fr(Fr(2, 5))), (0.6, "0.6"), (0.55, "55%"),
                             (Fr(4, 7), fr(Fr(4, 7))), (0.07, "7%"), (0.7, "0.7"), (Fr(2, 3), fr(Fr(2, 3))), (0.65, "65%"), (Fr(1, 3), fr(Fr(1, 3))), (0.3, "0.3")], 4)
            vv = [float(v) for v, _ in vals]
            if len(set(vv)) < 4:
                return None
            i = vv.index(max(vv))
            return mcq("Which is the largest? %s" % ", ".join(s for _, s in vals), vals[i][1], [s for j, (_, s) in enumerate(vals) if j != i],
                       "Change them all to decimals: %s. The largest is <b>%s</b>." % (", ".join("%s = %s" % (s, f(round(v, 3))) for v, s in zip(vv, [s for _, s in vals])), vals[i][1]))
        if k in ("chg", "inc"):
            p = R.choice((5, 10, 15, 20, 25, 30, 40, 12.5))
            price = R.randint(4, 60) * (8 if p == 12.5 else 4)
            up = k == "inc" or R.random() < 0.4
            new = price * (100 + (p if up else -p)) / 100.0
            word = R.choice(("coat", "bike", "game", "pair of trainers", "tablet", "tent"))
            q = "A %s costs £%s. %s What is the new price?" % (word, f(price), ("The price goes up by %s%%." % f(p)) if up else ("In a sale it is %s%% off." % f(p)))
            return mcq(q, gb(new), [gb(price * p / 100.0), gb(price * (100 + (-p if up else p)) / 100.0), gb(price + (p if up else -p)) if price > p else gb(price * 2), gb(new + 1)],
                       "%s%% of £%s is %s. %s: <b>%s</b>." % (f(p), f(price), gb(price * p / 100.0), "Add it on" if up else "Take it off", gb(new)))
        if k == "word":
            tot = R.choice((20, 25, 40, 50, 80, 200, 300, 400, 500))
            part = tot * R.randint(1, 19) // 20
            if part == 0 or part * 100 % tot:
                return None
            pc = part * 100 // tot
            thing = R.choice(("pupils in a school year walk to school", "seeds in a tray grew", "people in a survey chose football", "questions in a test were answered correctly"))
            return mcq("%d out of %d %s. What percentage is this?" % (part, tot, thing), "%d%%" % pc, ["%d%%" % part if part != pc else "%d%%" % (pc + 5), "%d%%" % (100 - pc), "%d%%" % (pc + 10), "%d%%" % max(pc - 5, 1)],
                       "%d/%d = %s. Multiply by 100: <b>%d%%</b>." % (part, tot, f(part / float(tot)), pc))
        if k == "find":
            p = R.choice((10, 20, 25, 50, 5, 40))
            whole = R.randint(3, 40) * 20
            part = whole * p // 100
            return mcq("%d%% of a number is %d. What is the number?" % (p, part), f(whole), [f(part * 10) if part * 10 != whole else f(part * 5), f(part + p), f(whole // 2), f(whole * 2)],
                       "%d%% is %d, so 1%% is %s and 100%% is <b>%s</b>." % (p, part, f(part / float(p)), f(whole)))
        p = R.choice((10, 20, 25, 50))
        orig = R.randint(4, 50) * 4
        sale = orig * (100 - p) // 100
        return mcq("In a sale everything is %d%% off. A jumper now costs £%d. What was the price before the sale?" % (p, sale), "£%d" % orig,
                   [gb(sale * (100 + p) / 100.0), "£%d" % (sale + p), gb(sale * p / 100.0)],
                   "£%d is %d%% of the old price. 1%% = %s, so 100%% = <b>£%d</b>. (Adding %d%% of £%d does not work.)" % (sale, 100 - p, gb(sale / float(100 - p)), orig, p, sale))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Per cent means 'out of 100'. Find <b>10%</b> by dividing by 10, and <b>1%</b> by dividing by 100, then build any percentage from those. "
        "Know the common equivalents: ½ = 0.5 = 50%, ¼ = 0.25 = 25%, ⅕ = 0.2 = 20%, ⅛ = 0.125 = 12.5%.</p>",
        [("35% of 80", ["10% = 8, so 30% = 24.", "5% = 4.", "24 + 4 = 28."], "28"),
         ("A £60 coat is 15% off", ["15% of £60 = £9.", "£60 − £9 = £51."], "£51")],
        ["Finding the percentage but forgetting to add it on or take it off.",
         "Working out a 'before the sale' price by adding the percentage to the sale price.",
         "Writing 0.5% for one half instead of 50%."])
    return dict(short="Decimals and Percentages", title="11+ Maths Decimals, Percentages and Equivalent Fractions",
                meta="11+ maths percentages practice: 1000 questions on percentages of amounts, conversions, discounts, increases and reverse percentages, with answers.",
                kb="Build percentages from 10% and 1%",
                ks="Know that ½ = 0.5 = 50% and the other common equivalents. For a sale, find the discount and take it off.",
                std="Fractions, decimals and percentages: convert between them, compare them, find percentages of amounts and solve percentage problems",
                body=body, sets=sets,
                faq=[("How do I find 15%?", "Find 10%, halve it to get 5%, and add them."),
                     ("How do I change a fraction to a percentage?", "Make the denominator 100 if you can (3/20 = 15/100 = 15%), or divide and multiply by 100."),
                     ("What is a reverse percentage?", "You know the amount after a change and need the original. If 80% is £40, then 1% is £0.50 and 100% is £50.")])


# ============================================================ 6. ratio and proportion
def ratio(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("share", "recipe", "simp", "part"), ("share", "recipe", "best", "scale", "part", "three"),
                          ("share", "best", "scale", "three", "diff", "inverse")))
        if k == "share":
            a, b = R.randint(1, 7), R.randint(1, 7)
            if a == b or gcd(a, b) != 1:
                return None
            unit = R.randint(3, TIER(lv, 10, 30, 60))
            tot = (a + b) * unit
            n1, n2 = R.sample(NAMES, 2)
            return mcq("%s and %s share £%d in the ratio %d : %d. How much does %s get?" % (n1, n2, tot, a, b, n1), "£%d" % (a * unit),
                       ["£%d" % (b * unit), "£%s" % f(tot / float(a)) if tot % a == 0 else "£%d" % (a * unit + unit), "£%d" % (tot // 2) if tot // 2 != a * unit else "£%d" % (a * unit + 2), "£%d" % (tot - a)],
                       "There are %d + %d = %d parts. One part is £%d ÷ %d = £%d, so %s gets %d × £%d = <b>£%d</b>." % (a, b, a + b, tot, a + b, unit, n1, a, unit, a * unit))
        if k == "recipe":
            base = R.choice((2, 3, 4, 5, 6))
            want = R.choice([x for x in (3, 4, 6, 8, 9, 10, 12, 15) if x != base])
            ing, amt, u = R.choice((("flour", 50, "g"), ("milk", 40, "ml"), ("sugar", 30, "g"), ("butter", 25, "g"), ("oats", 60, "g")))
            q0 = amt * base
            ans = q0 * want / float(base)
            if ans != int(ans):
                return None
            return mcq("A recipe for %d people uses %d %s of %s. How much %s is needed for %d people?" % (base, q0, u, ing, ing, want), "%s %s" % (f(ans), u),
                       ["%s %s" % (f(q0 + want - base), u), "%s %s" % (f(q0 * want), u), "%s %s" % (f(ans + amt), u), "%s %s" % (f(q0 / base * (want - 1)), u)],
                       "For 1 person: %d ÷ %d = %s %s. For %d people: × %d = <b>%s %s</b>." % (q0, base, f(q0 / float(base)), u, want, want, f(ans), u))
        if k == "simp":
            a, b = R.randint(1, 9), R.randint(1, 9)
            if gcd(a, b) != 1 or a == b:
                return None
            m = R.randint(2, 12)
            return mcq("Write %d : %d in its simplest form." % (a * m, b * m), "%d : %d" % (a, b), ["%d : %d" % (b, a), "%d : %d" % (a * 2, b * 2) if m > 2 else "%d : %d" % (a + 1, b + 1), "%d : %d" % (a, b + 1)],
                       "Divide both parts by %d: <b>%d : %d</b>." % (m, a, b))
        if k == "part":
            a, b = R.randint(1, 6), R.randint(2, 9)
            if gcd(a, b) != 1:
                return None
            n = R.randint(2, 9) * a
            red = R.choice(("red", "blue", "green"))
            return mcq("In a bag, the ratio of %s beads to white beads is %d : %d. There are %d %s beads. How many white beads are there?" % (red, a, b, n, red),
                       str(n // a * b), [str(n + b), str(n * b), str(n // a * (a + b)), str(n // a * b + 1)],
                       "%d %s beads is %d part%s, so one part is %d. White: %d × %d = <b>%d</b>." % (n, red, a, "" if a == 1 else "s", n // a, b, n // a, n // a * b))
        if k == "best":
            items = []
            for _ in range(3):
                q = R.choice((100, 200, 250, 300, 400, 500, 750, 1000))
                items.append((q, R.randint(q // 10, q // 3)))
            per = [p / float(q) for q, p in items]
            if len(set(round(x, 4) for x in per)) < 3:
                return None
            i = per.index(min(per))
            lab = ["%d g for %s" % (q, gbp(p)) for q, p in items]
            return mcq("Which is the best value for money? %s" % ", ".join(lab), lab[i], [l for j, l in enumerate(lab) if j != i] + ["They are all the same"],
                       "Find the cost of 1 g (or 100 g): %s. The cheapest per gram is <b>%s</b>." % (", ".join("%s → %.2fp per g" % (l, x) for l, x in zip(lab, per)), lab[i]))
        if k == "scale":
            s = R.choice((10, 20, 25, 50, 100, 200, 500, 1000))
            cm = R.randint(2, 15) + R.choice((0, 0.5))
            real = cm * s
            if real >= 100:
                ans = "%s m" % f(real / 100.0)
                wr = ["%s m" % f(real), "%s m" % f(real / 10.0), "%s cm" % f(cm + s)]
            else:
                ans = "%s cm" % f(real)
                wr = ["%s m" % f(real), "%s cm" % f(real / 10.0), "%s cm" % f(cm + s)]
            return mcq("A map has a scale of 1 : %s. Two places are %s cm apart on the map. How far apart are they in real life?" % (f(s), f(cm)), ans, wr,
                       "1 cm on the map is %s cm in real life. %s × %s = %s cm = <b>%s</b>." % (f(s), f(cm), f(s), f(real), ans))
        if k == "three":
            a, b, c = R.randint(1, 5), R.randint(1, 5), R.randint(1, 5)
            u = R.randint(2, 15)
            tot = (a + b + c) * u
            n = R.sample(NAMES, 3)
            return mcq("%s, %s and %s share %d sweets in the ratio %d : %d : %d. How many sweets does %s get?" % (n[0], n[1], n[2], tot, a, b, c, n[2]), str(c * u),
                       [str(a * u) if a != c else str(c * u + u), str(tot // 3) if tot // 3 != c * u else str(c * u - 1), str(c * u + 1), str(tot - c)],
                       "%d + %d + %d = %d parts. One part = %d ÷ %d = %d. %s gets %d × %d = <b>%d</b>." % (a, b, c, a + b + c, tot, a + b + c, u, n[2], c, u, c * u))
        if k == "diff":
            a, b = R.randint(2, 9), R.randint(2, 9)
            if a == b or gcd(a, b) != 1:
                return None
            u = R.randint(3, 20)
            hi, lo = max(a, b), min(a, b)
            n1, n2 = R.sample(NAMES, 2)
            return mcq("The ratio of %s's stickers to %s's stickers is %d : %d. %s has %d more stickers than %s. How many stickers does %s have?" % (n1, n2, a, b, n1 if a > b else n2, (hi - lo) * u, n2 if a > b else n1, n1),
                       str(a * u), [str(b * u), str((a + b) * u), str(a * (hi - lo)), str(a * u + hi - lo)],
                       "The difference is %d − %d = %d part%s, which is %d, so one part is %d. %s has %d × %d = <b>%d</b>." % (hi, lo, hi - lo, "" if hi - lo == 1 else "s", (hi - lo) * u, u, n1, a, u, a * u))
        w = R.choice((2, 3, 4, 5, 6))
        d = R.choice((4, 6, 8, 10, 12, 15))
        w2 = R.choice([x for x in (2, 3, 4, 5, 6, 8, 10, 12) if x != w and w * d % x == 0])
        dd = lambda x: "%d day%s" % (x, "" if x == 1 else "s")
        return mcq("%d builders take %d days to build a wall. How long would %d builders take, working at the same speed?" % (w, d, w2), dd(w * d // w2),
                   [dd(x) for x in (d * w2 // w if d * w2 % w == 0 and d * w2 // w != w * d // w2 else d + w2, d + w - w2 if d + w - w2 > 0 and d + w - w2 != w * d // w2 else d * 2, w * d, d)],
                   "The whole job takes %d × %d = %d builder-days. With %d builders: %d ÷ %d = <b>%s</b>. More builders means fewer days." % (w, d, w * d, w2, w * d, w2, dd(w * d // w2)))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A ratio compares parts. To share in a ratio, <b>add the parts</b>, find what <b>one part</b> is worth, then multiply. "
        "For proportion problems (recipes, prices), find the value for <b>one</b> first, then scale up.</p>",
        [("Share £45 in the ratio 2 : 3", ["2 + 3 = 5 parts.", "One part = £45 ÷ 5 = £9.", "2 parts = £18, 3 parts = £27."], "£18 and £27"),
         ("4 people need 300 g. How much for 6 people?", ["1 person: 75 g.", "6 people: 450 g."], "450 g")],
        ["Dividing by one part of the ratio instead of the total number of parts.",
         "Adding the same amount instead of multiplying in a recipe.",
         "In 'more workers' problems, making the time longer instead of shorter."])
    return dict(short="Ratio and Proportion", title="11+ Maths Ratio and Proportion: Sharing, Recipes and Best Buys",
                meta="11+ maths ratio practice: 1000 questions on sharing in a ratio, simplifying, recipes, map scales, best buys and proportion, with answers.",
                kb="Add the parts, find one part",
                ks="To share in a ratio, find the value of one part. For recipes and prices, find the amount for one, then scale.",
                std="Ratio and proportion: simplify ratios, share in a ratio, scale recipes and maps, compare best buys and solve proportion problems",
                body=body, sets=sets,
                faq=[("What does 3 : 2 mean?", "For every 3 of the first thing there are 2 of the second. Out of every 5, 3 are the first thing."),
                     ("How do I find the best buy?", "Work out the price of the same amount for each, such as the cost of 100 g, and compare."),
                     ("What is inverse proportion?", "When one amount goes up, the other goes down. Twice as many builders take half as long.")])


UNITS = [("arithmetic", 1, arithmetic), ("place-value-and-rounding", 2, place_value), ("number-properties", 3, number_properties),
         ("fractions", 4, fractions), ("decimals-and-percentages", 5, percentages), ("ratio-and-proportion", 6, ratio)]
