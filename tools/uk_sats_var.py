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


# ------------------------------------------------------------ addition and subtraction of whole numbers
def addsub():
    from uk_sats_ar import no_carry_add, abs_sub, carry_places, borrow_places
    ADD = [("A library has {a} fiction books and {b} non-fiction books. How many books does it have altogether?", 99999),
           ("{a} people watched a match on Saturday and {b} on Sunday. How many people watched altogether?", 99999),
           ("A shop sold {a} bottles of water in June and {b} in July. How many bottles did it sell in the two months?", 99999),
           ("{n} walked {a} steps on Monday and {b} steps on Tuesday. How many steps did {he} walk in the two days?", 30000)]
    SUB = [("A school wants to reach {a} points in a reading challenge. It has {b} points so far. How many more points does it need?", 99999),
           ("A town had {a} people. {b} people moved away. How many people were left?", 999999),
           ("A plane flew {a} km. A second plane flew {b} km. How much further did the first plane fly?", 99999),
           ("A car cost {a} pounds when new. It is now worth {b} pounds. By how many pounds has its value fallen?", 99999)]

    def size(R, lv):
        n = R.choice((3, 4, 4, 5, 5, 6)) if lv > 0.4 else R.choice((3, 4, 4))
        return R.randint(10 ** (n - 1) + 1, 10 ** n - 1)

    def word(R, lv):
        n = R.choice(NAMES)
        if R.random() < 0.5:
            t, mx = R.choice(ADD)
            a, b = size(R, lv), size(R, lv)
            if a + b > mx * 2 or not carry_places(a, b):
                return None
            ans = a + b
            wr = [no_carry_add(a, b), abs(a - b), ans + 1000, ans - 100]
            e = "Altogether means add: %s + %s = <b>%s</b>." % (ds(a), ds(b), ds(ans))
        else:
            t, mx = R.choice(SUB)
            a, b = size(R, lv), size(R, lv)
            a, b = max(a, b), min(a, b)
            if a > mx or not borrow_places(a, b):
                return None
            ans = a - b
            wr = [abs_sub(a, b), a + b, ans + 100, ans - 1000]
            e = "Find the difference by subtracting: %s − %s = <b>%s</b>." % (ds(a), ds(b), ds(ans))
        return mcq(t.format(a=ds(a), b=ds(b), n=n, he=he(n)), ds(ans), [ds(w) for w in wr if w > 0 and w != ans], e)

    def estimate(R, lv):
        a, b = size(R, max(lv, 0.5)), size(R, max(lv, 0.5))
        p = 10 ** (len(str(min(a, b))) - 1)
        if p < 100:
            return None
        op = R.choice("+−")
        if op == "−" and a < b:
            a, b = b, a
        ra, rb = (a + p // 2) // p * p, (b + p // 2) // p * p
        e0 = ra + rb if op == "+" else ra - rb
        if e0 <= 0:
            return None
        opts = [e0, e0 * 10, e0 + 10 * p, (ra - rb) if op == "+" else ra + rb]
        true = a + b if op == "+" else a - b
        if len(set(opts)) < 4 or min(abs(o - true) for o in opts[1:]) <= abs(e0 - true):
            return None
        return mcq("Round each number to the nearest %s. Which is the best estimate of <b>%s %s %s</b>?" % (ds(p), ds(a), op, ds(b)), ds(e0),
                   [ds(o) for o in opts[1:] if o > 0], "%s rounds to %s and %s rounds to %s, so the estimate is %s %s %s = <b>%s</b>." % (
                       ds(a), ds(ra), ds(b), ds(rb), ds(ra), op, ds(rb), ds(e0)))

    def check(R, lv):
        a, b = size(R, lv), size(R, lv)
        a, b = max(a, b), min(a, b)
        if a == b:
            return None
        if R.random() < 0.5:
            c = a + b
            q = "Which calculation could you use to check that <b>%s + %s = %s</b>?" % (ds(a), ds(b), ds(c))
            ans = "%s − %s" % (ds(c), ds(b))
            wr = ["%s + %s" % (ds(c), ds(b)), "%s − %s" % (ds(a), ds(b)), "%s × %s" % (ds(c), ds(b))]
        else:
            c = a - b
            q = "Which calculation could you use to check that <b>%s − %s = %s</b>?" % (ds(a), ds(b), ds(c))
            ans = "%s + %s" % (ds(c), ds(b))
            wr = ["%s − %s" % (ds(c), ds(b)), "%s + %s" % (ds(a), ds(b)), "%s − %s" % (ds(b), ds(c))]
        return mcq(q, ans, wr, "Use the inverse operation: <b>%s</b> should give back %s." % (ans, ds(a)))

    def mistake(R, lv):
        n = R.choice(NAMES)
        a, b = size(R, lv), size(R, lv)
        a, b = max(a, b), min(a, b)
        if R.random() < 0.5:
            bad, c, s, why = no_carry_add(a, b), a + b, "%s + %s" % (ds(a), ds(b)), "forgot to carry"
        else:
            bad, c, s, why = abs_sub(a, b), a - b, "%s − %s" % (ds(a), ds(b)), "took the smaller digit from the larger one in each column"
        if bad == c or bad <= 0:
            return None
        return mcq("%s worked out <b>%s</b> and got %s. %s %s. What is the correct answer?" % (n, s, ds(bad), he(n).capitalize(), why),
                   ds(c), [ds(w) for w in (bad, c + 10, c - 100, c + 1000) if w > 0], "%s = <b>%s</b>." % (s, ds(c)))

    def digit(R, lv):
        a, b = size(R, lv), size(R, lv)
        c = a + b
        s = str(c)
        i = R.randint(1, len(s) - 1)
        d = int(s[i])
        shown = ds(c)
        k = -1
        out = ""
        for ch in shown:
            if ch.isdigit():
                k += 1
                out += "□" if k == i else ch
            else:
                out += ch
        return mcq("What is the missing digit?<br><b>%s + %s = %s</b>" % (ds(a), ds(b), out), str(d),
                   [str((d + j) % 10) for j in (1, 9, 2, 8)], "%s + %s = %s, so the missing digit is <b>%d</b>." % (ds(a), ds(b), ds(c), d))

    return [(2, word), (1, estimate), (1, check), (1, mistake), (1, digit)]


# ------------------------------------------------------------ × and ÷ by 10, 100 and 1,000
def tens():
    from fractions import Fraction as Fr
    from uk_sats_ar import dp
    CONV = [("There are 100 centimetres in a metre. How many centimetres are in {x} m?", 100, "mul"),
            ("There are 1,000 grams in a kilogram. How many grams are in {x} kg?", 1000, "mul"),
            ("There are 1,000 millilitres in a litre. How many litres are {x} ml?", 1000, "div"),
            ("There are 100 pence in a pound. How many pounds is {x}p?", 100, "div"),
            ("There are 10 millimetres in a centimetre. How many centimetres is {x} mm?", 10, "div"),
            ("There are 1,000 metres in a kilometre. How many metres are in {x} km?", 1000, "mul"),
            ("A box holds 100 paper clips. How many paper clips are in {x} boxes?", 100, "mulw"),
            ("There are 1,000 millimetres in a metre. How many metres is {x} mm?", 1000, "div")]

    def num(R, whole=False):
        k = R.choice((0, 1, 2) if not whole else (0,))
        return Fr(R.randint(2, 9999), 10 ** k)

    def word(R, lv):
        t, p, k = R.choice(CONV)
        x = num(R, whole=(k == "mulw" or "p?" in t))
        ans = x * p if k.startswith("mul") else x / p
        if dp(ans) > 3 or dp(x) > 2:
            return None
        wr = [x / p if k.startswith("mul") else x * p, ans * 10, ans / 10]
        return mcq(t.format(x=ds(x)), ds(ans), [ds(w) for w in wr if w != ans],
                   "%s by %s: %s %s %s = <b>%s</b>." % ("Multiply" if k.startswith("mul") else "Divide", ds(p), ds(x), "×" if k.startswith("mul") else "÷", ds(p), ds(ans)))

    def times(R, lv):
        x = num(R)
        p = R.choice((10, 100, 1000))
        y = x * p
        if dp(y) > 2 or y > 10 ** 6:
            return None
        if R.random() < 0.5:
            q = "How many times bigger is <b>%s</b> than <b>%s</b>?" % (ds(y), ds(x))
            ans, wr = ds(p), [ds(z) for z in (10, 100, 1000, 10000) if z != p]
        else:
            q = "Which number is %s times bigger than <b>%s</b>?" % (ds(p), ds(x))
            ans, wr = ds(y), [ds(x * z) for z in (10, 100, 1000, 10000) if z != p]
        return mcq(q, ans, wr, "%s × %s = %s, so the answer is <b>%s</b>." % (ds(x), ds(p), ds(y), ans))

    def mistake(R, lv):
        n = R.choice(NAMES)
        x = Fr(R.randint(11, 999), 10)
        if x.denominator == 1:
            return None
        p = R.choice((10, 100, 1000))
        bad = ds(x) + "0" * len(str(p)[1:])
        ans = ds(x * p)
        return mcq("%s says <b>%s × %s = %s</b> because you just add zeros. What is the correct answer?" % (n, ds(x), ds(p), bad), ans,
                   [bad, ds(x * p * 10), ds(x * p / 10)], "Adding zeros to the end of a decimal does not change it. The digits move %d places left: <b>%s</b>." % (len(str(p)) - 1, ans))

    return [(2, word), (1, times), (1, mistake)]


# ------------------------------------------------------------ adding and subtracting fractions
def frac_as():
    from fractions import Fraction as Fr
    from uk_sats_ar import pick_frac, fs, FW
    from uk_11p_ma import frp

    def F(x):
        return frp(x.numerator, x.denominator)
    ADD = ["{n} ate {a} of a pizza and {m} ate {b} of it. What fraction of the pizza did they eat altogether?",
           "{n} painted {a} of a fence in the morning and {b} of it in the afternoon. What fraction did {he} paint altogether?",
           "A tank was {a} full. {n} added {b} of a tankful. How full is the tank now?"]
    SUB = ["A bottle was {a} full. {n} drank {b} of a bottle. How much is left in the bottle?",
           "{n} had {a} of a cake. {He} gave {b} of the cake to a friend. What fraction of the cake does {he} have now?",
           "A path is {a} of a kilometre long. {n} has walked {b} of a kilometre. How much further does {he} have to walk?"]

    def pair(R):
        d1 = R.choice((2, 3, 4, 5, 6, 8))
        d2 = R.choice([d for d in (2, 3, 4, 6, 8, 10, 12) if d % d1 == 0 or d1 % d == 0 or R.random() < 0.3])
        return pick_frac(R, (d1,)), pick_frac(R, (d2,))

    def word(R, lv):
        n, m = R.sample(NAMES, 2)
        a, b = pair(R)
        if R.random() < 0.5:
            ans = a + b
            if ans > 1 and "pizza" in ADD[0]:
                pass
            t = R.choice(ADD if ans <= 1 else ADD[2:])
            if ans > 1:
                return None
            wr = [Fr(a.numerator + b.numerator, a.denominator + b.denominator), abs(a - b) or None, ans + Fr(1, ans.denominator), a * b]
        else:
            a, b = max(a, b), min(a, b)
            if a == b:
                return None
            ans = a - b
            t = R.choice(SUB)
            wr = [a + b, Fr(abs(a.numerator - b.numerator), abs(a.denominator - b.denominator) or 1) if a.denominator != b.denominator else None,
                  ans + Fr(1, ans.denominator), Fr(1) - ans]
        q = t.format(a=F(a), b=F(b), n=n, m=m, he=he(n), He=he(n).capitalize())
        return mcq(q, fs(ans), FW(wr, ans), "Change to a common denominator, then %s the numerators: <b>%s</b>." % ("add" if "altogether" in q or "now?" in q and "full" in q else "subtract", fs(ans)))

    def missing(R, lv):
        a, b = pair(R)
        c = a + b
        if R.random() < 0.5:
            q = "%s + □ = %s" % (F(a), fs(c))
            wr = [c + a, Fr(c.numerator - a.numerator, abs(c.denominator - a.denominator) or 1), b + Fr(1, b.denominator), a]
        else:
            q = "□ − %s = %s" % (F(a), F(b))
            b, c = c, b
            wr = [abs(c - a) or None, c, b + Fr(1, b.denominator), a]
        return mcq("What goes in the box?<br><b>%s</b>" % q, fs(b), FW(wr, b), "Use the inverse operation. The missing fraction is <b>%s</b>." % fs(b))

    def mistake(R, lv):
        n = R.choice(NAMES)
        a, b = pair(R)
        if a.denominator == b.denominator:
            return None
        bad = Fr(a.numerator + b.numerator, a.denominator + b.denominator)
        ans = a + b
        return mcq("%s says <b>%s + %s = %s</b>. What is the correct answer?" % (n, F(a), F(b), F(bad)), fs(ans),
                   FW([bad, a * b, ans + Fr(1, ans.denominator), abs(a - b) or None], ans),
                   "%s added the denominators. Use a common denominator: %s + %s = <b>%s</b>." % (n, F(a), F(b), fs(ans)))

    def compare(R, lv):
        a, b = pair(R)
        c, d = pair(R)
        s1, s2 = a + b, c + d
        if s1 == s2:
            return None
        cands = [("%s + %s" % (F(a), F(b)), s1), ("%s + %s" % (F(c), F(d)), s2)]
        e, f = max(a, c), min(b, d)
        if e != f:
            cands.append(("%s − %s" % (F(e), F(f)), e - f) if e > f else ("%s − %s" % (F(f), F(e)), f - e))
        g = pick_frac(R, (2, 4, 8))
        cands.append(("%s + %s" % (F(g), F(g)), 2 * g))
        if len({v for _, v in cands}) < 4:
            return None
        best = max(cands, key=lambda x: x[1])
        return mcq("Which calculation gives the largest answer?", best[0], [x[0] for x in cands if x is not best],
                   "; ".join("%s = %s" % (x[0], fs(x[1])) for x in cands) + ". The largest is <b>%s</b>." % best[0])

    return [(2, word), (1, missing), (1, mistake), (1, compare)]


# ------------------------------------------------------------ fractions and percentages of amounts
def of_amounts():
    from fractions import Fraction as Fr
    from uk_sats_ar import pick_frac, dp
    from uk_11p_ma import frp
    CTX = [("A school has {n} children. {p} of them have school dinners. How many children have school dinners?", "children"),
           ("A shop has {n} T-shirts. {p} of them are sold in a sale. How many T-shirts are sold?", "T-shirts"),
           ("A farmer has {n} sheep. {p} of them are black. How many sheep are black?", "sheep"),
           ("A book has {n} pages. {m} has read {p} of it. How many pages has {he} read?", "pages"),
           ("A race is {n} metres long. {m} has run {p} of it. How many metres has {he} run?", "metres")]

    def word(R, lv):
        m = R.choice(NAMES)
        t = R.choice(CTX)[0]
        if ("pages" in t) and lv < 2:
            pass
        if R.random() < 0.5:
            a = pick_frac(R, (3, 4, 5, 8, 10))
            n = a.denominator * R.randint(6, 90)
            ans, p = a * n, frp(a.numerator, a.denominator)
            wr = [Fr(n, a.denominator), n - ans, n * a.numerator, ans + a.numerator]
        else:
            pc = R.choice((10, 20, 25, 30, 40, 5, 15, 75, 60))
            n = R.randint(4, 90) * 20
            ans, p = Fr(n * pc, 100), "%d%%" % pc
            wr = [Fr(n, pc), n - ans, Fr(n * pc, 10), ans + 10]
        if ans.denominator != 1 or ("pages" in t and n > 600):
            return None
        return mcq(t.format(n=ds(n), p=p, m=m, he=he(m)), ds(ans), [ds(w) for w in wr if w > 0 and w != ans and dp(w) <= 2],
                   "Find %s of %s: <b>%s</b>." % (p, ds(n), ds(ans)))

    def whole(R, lv):
        if R.random() < 0.5:
            a = pick_frac(R, (3, 4, 5, 6, 8))
            n = a.denominator * R.randint(3, 40)
            part = a * n
            q = "%s of a number is %s. What is the number?" % (frp(a.numerator, a.denominator), ds(part))
            wr = [part * a, part * a.denominator, Fr(part, a.numerator), n + part]
            e = "%s ÷ %d = %s is one part; there are %d parts, so the number is <b>%s</b>." % (ds(part), a.numerator, ds(Fr(part, a.numerator)), a.denominator, ds(n))
        else:
            pc = R.choice((10, 20, 25, 50, 5))
            n = R.randint(3, 60) * 20
            part = Fr(n * pc, 100)
            q = "%d%% of a number is %s. What is the number?" % (pc, ds(part))
            wr = [part * pc, Fr(part * pc, 100), part * 10 if pc != 10 else part * 100, n + part]
            e = "%d%% is 1/%d, so the number is %s × %d = <b>%s</b>." % (pc, 100 // pc, ds(part), 100 // pc, ds(n))
        return mcq(q, ds(n), [ds(w) for w in wr if w > 0 and w != n and dp(w) <= 2], e)

    def compare(R, lv):
        n = R.randint(4, 40) * 40
        opts = [("%d%% of %s" % (p, ds(n)), Fr(n * p, 100)) for p in R.sample((10, 20, 25, 30, 40, 60, 75), 2)]
        for a in R.sample([Fr(1, 2), Fr(1, 4), Fr(3, 4), Fr(2, 5), Fr(3, 8), Fr(1, 8), Fr(3, 5)], 2):
            opts.append(("%s of %s" % (frp(a.numerator, a.denominator), ds(n)), a * n))
        if len({v for _, v in opts}) < 4:
            return None
        big = R.random() < 0.5
        best = max(opts, key=lambda x: x[1]) if big else min(opts, key=lambda x: x[1])
        return mcq("Which is the %s?" % ("largest" if big else "smallest"), best[0], [o[0] for o in opts if o is not best],
                   "; ".join("%s = %s" % (o[0], ds(o[1])) for o in opts) + ". The %s is <b>%s</b>." % ("largest" if big else "smallest", best[0]))

    return [(2, word), (1, whole), (1, compare)]


# ------------------------------------------------------------ decimal calculations
def decimals():
    from fractions import Fraction as Fr

    def d(R, k, lo, hi):
        return Fr(R.randint(lo * 10 ** k, hi * 10 ** k), 10 ** k)

    def word(R, lv):
        n = R.choice(NAMES)
        t = R.randint(0, 3)
        if t == 0:
            a, b = d(R, 2, 3, 15), d(R, 2, 0, 3) + Fr(R.randint(20, 99), 100)
            ans = a + b
            q = "{n} buys a book for £{a} and a pen for £{b}. How much does {he} spend altogether?"
            wr = [ans + 1, ans - Fr(1, 10), Fr(int(a * 100) + int(b * 100), 1000)]
            e = "£%s + £%s = <b>£%s</b>." % (ds(a), ds(b), pad2(ans))
        elif t == 1:
            b = d(R, 2, 1, 19)
            a = Fr(R.choice((20, 50)))
            ans = a - b
            q = "{n} pays for a £{b} meal with a £{a} note. How much change does {he} get?"
            wr = [ans + 1, ans - Fr(1, 10), a - b - Fr(1, 100) * 10]
            e = "£%s − £%s = <b>£%s</b>." % (ds(a), pad2(b), pad2(ans))
        elif t == 2:
            a, k = d(R, 1, 1, 9), R.randint(3, 9)
            ans = a * k
            q = "A plank is {a} m long. How long are {k} planks placed end to end, in metres?"
            wr = [ans * 10, ans / 10, a + k]
            e = "%s × %d = <b>%s</b> m." % (ds(a), k, ds(ans))
            return mcq(q.format(a=ds(a), k=k), ds(ans), [ds(w) for w in wr if w != ans], e)
        else:
            k = R.randint(2, 8)
            a = d(R, 1, 2, 30) * k
            ans = a / k
            if ans.denominator not in (1, 2, 5, 10, 4, 20, 25, 50, 100):
                return None
            q = "A ribbon {a} m long is cut into {k} equal pieces. How long is each piece, in metres?"
            wr = [ans * 10, a * k, ans + Fr(1, 10)]
            e = "%s ÷ %d = <b>%s</b> m." % (ds(a), k, ds(ans))
            return mcq(q.format(a=ds(a), k=k), ds(ans), [ds(w) for w in wr if w != ans], e)
        return mcq(q.format(a=pad2(a), b=pad2(b), n=n, he=he(n)), "£" + pad2(ans), ["£" + pad2(w) for w in wr if w != ans and w > 0], e)

    def order(R, lv):
        xs = set()
        base = R.randint(1, 9)
        while len(xs) < 4:
            k = R.choice((1, 2, 3))
            xs.add(Fr(base * 10 ** k + R.randint(0, 10 ** k - 1), 10 ** k))
        xs = sorted(xs)
        big = R.random() < 0.5
        ans = xs[-1] if big else xs[0]
        return mcq("Which number is the %s?" % ("largest" if big else "smallest"), ds(ans), [ds(x) for x in xs if x != ans],
                   "Compare the digits place by place, starting with the tenths. The %s is <b>%s</b>." % ("largest" if big else "smallest", ds(ans)))

    def missing(R, lv):
        a, b = d(R, R.choice((1, 2)), 1, 50), d(R, R.choice((1, 2)), 1, 50)
        c = a + b
        return mcq("What goes in the box?<br><b>%s + □ = %s</b>" % (ds(a), ds(c)), ds(b),
                   [ds(w) for w in (c + a, b + Fr(1, 10), b - Fr(1, 100) if b > Fr(1, 100) else b * 10, b * 10) if w != b],
                   "Subtract: %s − %s = <b>%s</b>." % (ds(c), ds(a), ds(b)))

    return [(2, word), (1, order), (1, missing)]


def pad2(x):
    s = ds(x)
    if "." not in s:
        return s + ".00"
    return s + "0" * (2 - len(s.split(".")[1]))


# ------------------------------------------------------------ order of operations, squares and cubes
def orderops():
    def mistake(R, lv):
        n = R.choice(NAMES)
        a, b, c = R.randint(5, 30), R.randint(2, 9), R.randint(2, 9)
        op = R.choice("+−")
        if op == "−" and a <= b * c:
            return None
        right = a + b * c if op == "+" else a - b * c
        wrong = (a + b) * c if op == "+" else (a - b) * c
        if wrong == right:
            return None
        return mcq("%s worked out <b>%d %s %d × %d</b> from left to right and got %d. What is the correct answer?" % (n, a, op, b, c, wrong), str(right),
                   [str(wrong), str(right + c), str(abs(right - b))], "Multiply before you add or subtract: %d × %d = %d, so %d %s %d = <b>%d</b>." % (
                       b, c, b * c, a, op, b * c, right))

    def powers(R, lv):
        xs = R.sample([("%d²" % k, k * k) for k in range(2, 13)] + [("%d³" % k, k ** 3) for k in range(2, 6)], 4)
        if len({v for _, v in xs}) < 4:
            return None
        big = R.random() < 0.5
        best = max(xs, key=lambda x: x[1]) if big else min(xs, key=lambda x: x[1])
        return mcq("Which has the %s value?" % ("largest" if big else "smallest"), best[0], [x[0] for x in xs if x is not best],
                   "; ".join("%s = %d" % x for x in xs) + ". The %s is <b>%s</b>." % ("largest" if big else "smallest", best[0]))

    def which(R, lv):
        a, b, c = R.randint(2, 10), R.randint(2, 10), R.randint(2, 10)
        exprs = [("%d + %d × %d" % (a, b, c), a + b * c), ("(%d + %d) × %d" % (a, b, c), (a + b) * c),
                 ("%d × %d + %d" % (a, b, c), a * b + c), ("%d × (%d + %d)" % (a, b, c), a * (b + c))]
        if len({v for _, v in exprs}) < 4:
            return None
        g = R.choice(exprs)
        return mcq("Which calculation has the answer <b>%d</b>?" % g[1], g[0], [x[0] for x in exprs if x is not g],
                   "; ".join("%s = %d" % x for x in exprs) + ". So the answer is <b>%s</b>." % g[0])

    return [(1, mistake), (1, powers), (2, which)]
