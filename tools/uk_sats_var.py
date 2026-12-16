# -*- coding: utf-8 -*-
"""More question forms for the KS2 arithmetic units (also used by NAPLAN):
estimate, inverse check, missing digit, word problem (with remainders), spot the mistake, same answer.
whole(op, gen) -> [(weight, maker)] ; gen(R, lv) -> (a, b) with op "mul" (a × b) or "div" (a ÷ b, exact or with remainder)."""
from uk_11p_vr import mcq
from uk_sats_ar import ds, smul, digs

NAMES = ["Amy", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Kiran", "Lily", "Max", "Nia", "Oscar",
         "Priya", "Ruby", "Sam", "Tom", "Zara", "Leo", "Mia", "Noah", "Aisha", "Ethan", "Freya", "Omar", "Poppy"]
GIRLS = {"Amy", "Chloe", "Ella", "Grace", "Isla", "Lily", "Nia", "Priya", "Ruby", "Zara", "Mia", "Aisha", "Freya", "Poppy"}


def he(n):
    return "she" if n in GIRLS else "he"


def sf1(x):
    """round to 1 significant figure"""
    if x < 10:
        return x
    p = 10 ** (len(str(x)) - 1)
    return (x + p // 2) // p * p


def near(x):
    """sensible rounding for an estimate: 2-digit -> nearest 10, else 1 significant figure"""
    return (x + 5) // 10 * 10 if 10 <= x < 100 else sf1(x)


# word problems: (text, answer unit, max a, max b) for a × b
MUL_CTX = [
    ("A factory makes {a} toys each day. How many toys does it make in {b} days?", "toys", 9999, 99),
    ("A cinema sells {a} tickets every week. How many tickets does it sell in {b} weeks?", "tickets", 9999, 52),
    ("Each crate holds {a} bottles. How many bottles are there in {b} crates?", "bottles", 99, 99),
    ("{n} cycles {a} metres to school. How many metres does {he} cycle on {b} trips?", "metres", 9999, 40),
    ("A bag of flour weighs {a} grams. How many grams do {b} bags weigh?", "grams", 1500, 99),
    ("A train has {a} seats. How many seats are there on {b} trains?", "seats", 999, 99),
    ("A printer prints {a} pages each hour. How many pages does it print in {b} hours?", "pages", 9999, 24),
    ("A farm sends {a} eggs to the shops each day. How many eggs is that in {b} days?", "eggs", 9999, 99),
    ("A school orders {b} boxes of pencils. Each box holds {a} pencils. How many pencils is that?", "pencils", 500, 99),
    ("A theatre has {a} seats and sells every seat for {b} shows. How many tickets is that?", "tickets", 2500, 99),
    ("A stadium has {a} seats in each block. There are {b} blocks. How many seats are there?", "seats", 9999, 40),
    ("A lorry delivers {a} bricks on each trip. How many bricks does it deliver in {b} trips?", "bricks", 9999, 99),
]
DIV_CTX = [  # (text, kind, b from, b to, a up to): kind exact / up (round up) / down (round down)
    ("{a} chairs are set out in {b} equal rows. How many chairs are in each row?", "exact", 3, 60, 3000),
    ("{a} stickers are shared equally between {b} classes. How many stickers does each class get?", "exact", 2, 40, 9999),
    ("A recipe uses {b} grams of flour for each loaf. How many loaves can be made with {a} grams?", "exact", 200, 600, 9999),
    ("{a} children go on a trip. Each coach carries {b} children. How many coaches are needed?", "up", 25, 60, 2000),
    ("{a} books are packed into boxes. Each box holds {b} books. How many boxes are needed?", "up", 8, 50, 9999),
    ("A ribbon is {a} cm long. {n} cuts it into pieces {b} cm long. How many whole pieces can {he} make?", "down", 5, 99, 5000),
    ("{n} has {a} cards and puts {b} cards in each packet. How many full packets can {he} make?", "down", 3, 40, 3000),
    ("A lift can carry {b} people. {a} people are waiting. How many trips does the lift need?", "up", 8, 20, 300),
    ("{a} eggs are packed in boxes of {b}. How many boxes can be filled?", "down", 6, 30, 9999),
    ("A path is {a} cm long. Paving slabs are {b} cm long. How many slabs fit along it?", "exact", 40, 99, 9999),
    ("{a} biscuits are put into packs of {b}. How many full packs are there?", "down", 4, 24, 9999),
    ("A tent holds {b} campers. How many tents are needed for {a} campers?", "up", 2, 12, 600),
    ("{a} ml of juice is poured equally into {b} jugs. How many ml go in each jug?", "exact", 2, 20, 9999),
]


def whole(op, gen, est=True):
    sym = "×" if op == "mul" else "÷"

    def calc(a, b):
        return a * b if op == "mul" else a // b

    def get(R, lv, exact=True):
        ab = gen(R, lv)
        if ab is None:
            return None
        a, b = ab
        if op == "div" and exact and a % b:
            a -= a % b
        if a <= 0 or b <= 1:
            return None
        return a, b

    def estimate(R, lv):
        ab = get(R, lv, False)
        if not ab:
            return None
        a, b = ab
        true = a * b if op == "mul" else a / b
        if op == "mul":
            ra, rb = near(a), near(b)
            e0 = ra * rb
            how = "Round %s to %s and %s to %s: %s × %s = <b>%s</b>." % (ds(a), ds(ra), ds(b), ds(rb), ds(ra), ds(rb), ds(e0))
        else:
            rb = near(b)
            q = sf1(max(1, round(a / rb)))
            ra = q * rb
            e0 = q
            how = "Use numbers that divide easily: %s is close to %s, and %s ÷ %s = <b>%s</b>." % (ds(a), ds(ra), ds(ra), ds(rb), ds(q))
        opts = [e0, e0 * 10, e0 // 10 if e0 >= 100 else e0 * 100, e0 * 2 if e0 * 2 != e0 * 10 else e0 * 3]
        if len(set(opts)) < 4 or min(abs(o - true) for o in opts[1:]) <= abs(e0 - true):
            return None
        return mcq("Which is the best estimate of <b>%s %s %s</b>?" % (ds(a), sym, ds(b)), ds(e0), [ds(o) for o in opts[1:]],
                   how + " The exact answer is %s, which is close to this." % (ds(round(true, 2)) if op == "mul" or a % b == 0 else "about " + ds(int(true))))

    def check(R, lv):
        ab = get(R, lv)
        if not ab:
            return None
        a, b = ab
        c = calc(a, b)
        if op == "mul":
            q = "Which calculation could you use to check that <b>%s × %s = %s</b>?" % (ds(a), ds(b), ds(c))
            ans = "%s ÷ %s" % (ds(c), ds(b))
            wr = ["%s × %s" % (ds(c), ds(b)), "%s ÷ %s" % (ds(a), ds(b)), "%s − %s" % (ds(c), ds(b)), "%s ÷ %s" % (ds(b), ds(c))]
            e = "Division is the inverse of multiplication. If %s × %s = %s, then <b>%s</b> should give %s." % (ds(a), ds(b), ds(c), ans, ds(a))
        else:
            q = "Which calculation could you use to check that <b>%s ÷ %s = %s</b>?" % (ds(a), ds(b), ds(c))
            ans = "%s × %s" % (ds(c), ds(b))
            wr = ["%s ÷ %s" % (ds(c), ds(b)), "%s × %s" % (ds(a), ds(b)), "%s + %s" % (ds(c), ds(b)), "%s × %s" % (ds(c), ds(a))]
            e = "Multiplication is the inverse of division. If %s ÷ %s = %s, then <b>%s</b> should give %s." % (ds(a), ds(b), ds(c), ans, ds(a))
        return mcq(q, ans, R.sample(wr, 3), e)

    def digit(R, lv):
        ab = get(R, lv)
        if not ab:
            return None
        a, b = ab
        c = calc(a, b)
        where = R.choice(("a", "c", "c"))
        x = a if where == "a" else c
        s = str(x)
        if len(s) < 3:
            return None
        i = R.randint(1, len(s) - 1)
        d = int(s[i])

        def show(t, j):
            u = ds(int(t))
            k = -1
            out = ""
            for ch in u:
                if ch.isdigit():
                    k += 1
                    out += "□" if k == j else ch
                else:
                    out += ch
            return out

        if where == "a":
            eq = "%s %s %s = %s" % (show(a, i), sym, ds(b), ds(c))
            e = "Work out %s %s %s = %s%s, so the missing digit is <b>%d</b>." % (
                ds(c), "÷" if op == "mul" else "×", ds(b), ds(a), "" if op == "mul" else "", d)
        else:
            eq = "%s %s %s = %s" % (ds(a), sym, ds(b), show(c, i))
            e = "Work out the whole calculation: %s %s %s = %s, so the missing digit is <b>%d</b>." % (ds(a), sym, ds(b), ds(c), d)
        wr = [str((d + k) % 10) for k in (1, 9, 2, 8, 5)]
        return mcq("What is the missing digit?<br><b>%s</b>" % eq, str(d), wr, e)

    def word(R, lv):
        n = R.choice(NAMES)
        if op == "mul":
            ab = get(R, lv)
            if not ab:
                return None
            a, b = ab
            fit = [c for c in MUL_CTX if b <= c[3]]
            if not fit:
                return None
            t, unit, ma = R.choice(fit)[:3]
            if a > ma:
                a = R.randint(ma // 5, ma)
            ans = a * b
            wr = [smul(a, b, "nocarry") if b < 10 else a * (b // 10) + a * (b % 10), a + b, ans + a, ans - a, ans * 10]
            e = "Multiply: %s × %s = <b>%s</b> %s." % (ds(a), ds(b), ds(ans), unit)
            return mcq(t.format(a=ds(a), b=ds(b), n=n, he=he(n)), ds(ans), [ds(w) for w in wr if w > a and w != ans], e)
        ab = get(R, lv, exact=False)
        if not ab:
            return None
        a, b = ab
        fit = [c for c in DIV_CTX if c[2] <= b <= c[3] and c[4] >= 4 * b]
        if not fit:
            return None
        t, kind, _, _, ma = R.choice(fit)
        if a > ma:
            a = R.randint(max(2, ma // b // 4), ma // b) * b + R.randint(0, b - 1)
        if kind == "exact":
            a -= a % b
            if a <= b:
                return None
        q, r = divmod(a, b)
        if kind != "exact" and r == 0:
            a += R.randint(1, b - 1)
            q, r = divmod(a, b)
        ans = q + 1 if kind == "up" else q
        if kind == "exact":
            wr = [q + 1, q - 1, q * 10, a - b]
            e = "Share equally by dividing: %s ÷ %s = <b>%s</b>." % (ds(a), ds(b), ds(q))
        elif kind == "up":
            wr = [q, q + 2, q - 1, q * 10]
            e = "%s ÷ %s = %s remainder %d. The %d left over still need a place, so round <b>up</b> to <b>%s</b>." % (ds(a), ds(b), ds(q), r, r, ds(ans))
        else:
            wr = [q + 1, q - 1, q + 2, q * 10]
            e = "%s ÷ %s = %s remainder %d. The %d left over do not make a whole one, so the answer is <b>%s</b>." % (ds(a), ds(b), ds(q), r, r, ds(ans))
        return mcq(t.format(a=ds(a), b=ds(b), n=n, he=he(n)), ds(ans), [ds(w) for w in wr if w > 0 and w != ans], e)

    def mistake(R, lv):
        ab = get(R, lv)
        if not ab:
            return None
        a, b = ab
        n = R.choice(NAMES)
        c = calc(a, b)
        if op == "mul":
            if b < 10:
                bad, why = smul(a, b, R.choice(("nocarry", "addfirst"))), "missed or misused a carry"
            else:
                bad, why = a * (b % 10) + a * (b // 10), "forgot the zero on the second row"
        else:
            s = str(c)
            if "0" not in s[1:]:
                return None
            bad, why = int(s.replace("0", "")), "left out the zero in the answer"
        if bad == c or bad <= 0:
            return None
        wr = [bad, c + 1 if op == "div" else c + b, c - 1 if op == "div" else c - a, c * 10, c + 10]
        return mcq("%s worked out <b>%s %s %s</b> and got %s. %s %s. What is the correct answer?" % (
            n, ds(a), sym, ds(b), ds(bad), he(n).capitalize(), why), ds(c), [ds(w) for w in wr if w > 0 and w != c],
            "%s %s %s = <b>%s</b>. %s got %s because %s %s." % (ds(a), sym, ds(b), ds(c), n, ds(bad), he(n), why))

    def same(R, lv):
        ab = get(R, lv)
        if not ab:
            return None
        a, b = ab
        if op == "mul":
            if a % 2 == 0:
                good = "%s × %s" % (ds(a // 2), ds(b * 2))
                wr = ["%s × %s" % (ds(a // 2), ds(b // 2 if b % 2 == 0 else b + 2)), "%s × %s" % (ds(a * 2), ds(b * 2)),
                      "%s × %s" % (ds(a + 2), ds(b - 2)), "%s × %s" % (ds(a - 2), ds(b + 2))]
                e = "Halve one number and double the other: %s × %s = %s × %s." % (ds(a), ds(b), ds(a // 2), ds(b * 2))
            elif b % 2 == 0:
                good = "%s × %s" % (ds(a * 2), ds(b // 2))
                wr = ["%s × %s" % (ds(a * 2), ds(b * 2)), "%s × %s" % (ds(a + 2), ds(b - 2)), "%s × %s" % (ds(a - 2), ds(b + 2)),
                      "%s × %s" % (ds(a + b // 2), ds(b // 2))]
                e = "Double one number and halve the other: %s × %s = %s × %s." % (ds(a), ds(b), ds(a * 2), ds(b // 2))
            else:
                good = "%s × %s" % (ds(b), ds(a))
                wr = ["%s ÷ %s" % (ds(a), ds(b)), "%s + %s" % (ds(a), ds(b)), "%s × %s" % (ds(a + 1), ds(b - 1)), "%s × %s" % (ds(a - 1), ds(b + 1))]
                e = "You can multiply in either order: %s × %s = %s × %s." % (ds(a), ds(b), ds(b), ds(a))
            q = "Which calculation has the same answer as <b>%s × %s</b>?" % (ds(a), ds(b))
        else:
            if a % (2 * b) != 0 and b % 2 != 0:
                return None
            if b % 2 == 0 and a % 2 == 0:
                good = "%s ÷ %s" % (ds(a // 2), ds(b // 2))
                e = "Halve both numbers and the answer stays the same: %s ÷ %s = %s ÷ %s." % (ds(a), ds(b), ds(a // 2), ds(b // 2))
            else:
                good = "%s ÷ %s" % (ds(a * 2), ds(b * 2))
                e = "Double both numbers and the answer stays the same: %s ÷ %s = %s ÷ %s." % (ds(a), ds(b), ds(a * 2), ds(b * 2))
            wr = ["%s ÷ %s" % (ds(a // 2 if a % 2 == 0 else a * 2), ds(b)), "%s ÷ %s" % (ds(a), ds(b * 2)),
                  "%s ÷ %s" % (ds(b), ds(a)), "%s ÷ %s" % (ds(a + 2), ds(b + 2))]
            q = "Which calculation has the same answer as <b>%s ÷ %s</b>?" % (ds(a), ds(b))
        return mcq(q, good, R.sample(wr, 3), e + " Both give %s." % ds(calc(a, b)))

    out = [(2, word), (1, digit), (1, check), (1, mistake), (1, same)]
    if est:
        out.append((1, estimate))
    return out


# ------------------------------------------------------------ fractions: × and ÷ by whole numbers and by fractions
def frac_md():
    from fractions import Fraction as Fr
    from uk_sats_ar import pick_frac, fs, FW
    from uk_11p_ma import frp

    def F(x):
        return frp(x.numerator, x.denominator)

    FOODS = [("A jug holds {a} of a litre of juice. {n} pours out {b} of it. What fraction of a litre does {he} pour out?", "litre"),
             ("{n} has {a} of a cake. {He} eats {b} of that piece. What fraction of the whole cake does {he} eat?", "cake"),
             ("A field is {a} of a farm. Wheat grows on {b} of the field. What fraction of the farm grows wheat?", "farm"),
             ("{a} of a class walk to school. {b} of these walkers bring a scooter. What fraction of the class bring a scooter?", "class")]
    SHARE = [("{n} has {a} of a pizza and shares it equally between {k} friends. What fraction of the pizza does each friend get?", "pizza"),
             ("{a} of a litre of paint is poured equally into {k} pots. What fraction of a litre is in each pot?", "litre"),
             ("{a} of a garden is split equally into {k} beds. What fraction of the garden is each bed?", "garden")]
    TIMES = [("A recipe uses {a} of a cup of sugar for one cake. How many cups of sugar are needed for {k} cakes?", "cups"),
             ("{n} runs {a} of a kilometre every day. How many kilometres does {he} run in {k} days?", "km"),
             ("Each bottle holds {a} of a litre. How many litres do {k} bottles hold?", "litres")]

    def word(R, lv):
        n = R.choice(NAMES)
        t = R.random()
        if t < 0.4:
            a, b = pick_frac(R, (2, 3, 4, 5, 6, 8, 10)), pick_frac(R, (2, 3, 4, 5, 6))
            txt = R.choice(FOODS)[0]
            ans = a * b
            wr = [a + b, abs(a - b) or None, Fr(a.numerator * b.denominator, a.denominator * b.numerator), Fr(a.numerator * b.numerator, a.denominator + b.denominator)]
            e = "'%s of' means multiply: %s × %s = <b>%s</b>." % (fs(b), fs(b), fs(a), fs(ans))
            q = txt.format(a=F(a), b=F(b), n=n, he=he(n), He=he(n).capitalize())
        elif t < 0.7:
            a, k = pick_frac(R, (2, 3, 4, 5, 6, 8)), R.randint(2, 6)
            txt = R.choice(SHARE)[0]
            ans = a / k
            wr = [a * k, Fr(a.numerator, a.denominator + k), Fr(a.numerator + k, a.denominator * k), Fr(1, k)]
            e = "Share by dividing: %s ÷ %d. Multiply the denominator by %d: <b>%s</b>." % (fs(a), k, k, fs(ans))
            q = txt.format(a=F(a), k=k, n=n, he=he(n))
        else:
            a, k = pick_frac(R, (3, 4, 5, 8, 10)), R.randint(2, 9)
            txt = R.choice(TIMES)[0]
            ans = a * k
            wr = [Fr(a.numerator, a.denominator * k), a + k, ans + 1, Fr(a.numerator * k, a.denominator * k)]
            e = "Multiply the numerator by %d: %s × %d = %s = <b>%s</b>." % (k, fs(a), k, F(Fr(a.numerator * k, a.denominator) if False else a * k) if False else frp(a.numerator * k, a.denominator), fs(ans))
            q = txt.format(a=F(a), k=k, n=n, he=he(n))
        return mcq(q, fs(ans), FW(wr, ans), e)

    def missing(R, lv):
        t = R.choice(("ff", "fw", "fd"))
        if t == "ff":
            a, x = pick_frac(R, (2, 3, 4, 5, 6, 7, 8)), pick_frac(R, (2, 3, 4, 5, 6))
            c = a * x
            q = "%s × □ = %s" % (F(a), F(c))
            wr = [c / a * 2, c * a, a - c if a > c else c, Fr(x.denominator, x.numerator) if x.numerator > 1 else x + Fr(1, x.denominator)]
            e = "Divide: %s ÷ %s = <b>%s</b>. Check: %s × %s = %s." % (fs(c), fs(a), fs(x), fs(a), fs(x), fs(c))
        elif t == "fw":
            x, k = pick_frac(R, (3, 4, 5, 6, 8)), R.randint(2, 9)
            c = x * k
            if c.denominator == 1:
                return None
            q = "□ × %d = %s" % (k, fs(c))
            wr = [c * k, c - Fr(1, x.denominator), Fr(c.numerator, c.denominator * 2), c]
            e = "Divide by %d: %s ÷ %d = <b>%s</b>." % (k, fs(c), k, fs(x))
        else:
            x, k = pick_frac(R, (2, 3, 4, 5)), R.randint(2, 6)
            c = x / k
            q = "□ ÷ %d = %s" % (k, F(c))
            wr = [c / k, c * (k + 1), Fr(c.numerator * k, c.denominator * k), x + Fr(1, x.denominator)]
            e = "Use the inverse: %s × %d = <b>%s</b>." % (fs(c), k, fs(x))
        return mcq("What goes in the box?<br><b>%s</b>" % q, fs(x), FW(wr, x), e)

    def which(R, lv):
        a, b = pick_frac(R, (2, 3, 4, 5, 6)), pick_frac(R, (2, 3, 4, 5, 6, 8))
        ans = a * b
        good = "%s × %s" % (F(a), F(b))
        bad = ["%s + %s" % (F(a), F(b)), "%s × %s" % (F(a), F(Fr(b.denominator, b.numerator))) if b.numerator > 1 else "%s − %s" % (F(a + 1), F(b)),
               "%s ÷ %d" % (F(a), b.denominator), "%s × %d" % (F(a), b.denominator)]
        if any(eval_ok == ans for eval_ok in (a + b, a / b.denominator, a * b.denominator)):
            return None
        return mcq("Which calculation has the answer <b>%s</b>?" % fs(ans), good, R.sample(bad, 3),
                   "%s × %s: multiply the numerators and the denominators to get %s, which is <b>%s</b>." % (fs(a), fs(b), frp(a.numerator * b.numerator, a.denominator * b.denominator), fs(ans)))

    def mistake(R, lv):
        n = R.choice(NAMES)
        a, b = pick_frac(R, (2, 3, 4, 5, 6, 7)), pick_frac(R, (2, 3, 4, 5, 6, 8))
        if R.random() < 0.5:
            bad = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
            why = "added the numerators and the denominators"
            ans, s = a * b, "%s × %s" % (F(a), F(b))
        else:
            k = R.randint(2, 5)
            bad, why = a * k, "multiplied instead of dividing"
            ans, s = a / k, "%s ÷ %d" % (F(a), k)
            b = Fr(k)
        if bad == ans:
            return None
        wr = [bad, ans * 2, a + b, ans + Fr(1, ans.denominator)]
        return mcq("%s says <b>%s = %s</b>. %s %s. What is the correct answer?" % (n, s, fs(bad), he(n).capitalize(), why),
                   fs(ans), FW(wr, ans), "%s = <b>%s</b>. %s %s." % (s, fs(ans), n, why))

    def compare(R, lv):
        a, b = pick_frac(R, (2, 3, 4, 5, 6, 8)), pick_frac(R, (2, 3, 4, 5, 6, 8))
        k = R.randint(2, 5)
        cands = [("%s × %s" % (F(a), F(b)), a * b), ("%s ÷ %d" % (F(a), k), a / k), ("%s × %d" % (F(b), k), b * k), ("%s + %s" % (F(a), F(b)), a + b)]
        vals = [v for _, v in cands]
        if len(set(vals)) < 4:
            return None
        big = R.random() < 0.5
        best = max(cands, key=lambda c: c[1]) if big else min(cands, key=lambda c: c[1])
        return mcq("Which calculation gives the %s answer?" % ("largest" if big else "smallest"), best[0], [c[0] for c in cands if c is not best],
                   "Work out each one: " + "; ".join("%s = %s" % (c[0], fs(c[1])) for c in cands) + ". The %s is <b>%s</b>." % ("largest" if big else "smallest", best[0]))

    return [(3, word), (1, missing), (1, which), (1, mistake), (1, compare)]
