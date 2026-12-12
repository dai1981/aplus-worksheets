# -*- coding: utf-8 -*-
"""11+ Maths (2): algebra, sequences, word problems, measures and time, area/perimeter/volume, angles and shapes, data."""
from fractions import Fraction as Fr
from sci_common import lesson
from uk_11p_vr import mcq
from uk_11p_ma import f, gb, fr, TIER, NAMES

GIRLS = {"Amy", "Chloe", "Ella", "Grace", "Isla", "Lily", "Nia", "Priya", "Ruby", "Zara", "Mia", "Aisha", "Freya", "Poppy"}


def he(n):
    return "she" if n in GIRLS else "he"


def his(n):
    return "her" if n in GIRLS else "his"


def lin(a, b, v="n"):
    s = ("%s" % v if a == 1 else "%d%s" % (a, v))
    if b > 0:
        s += " + %d" % b
    elif b < 0:
        s += " − %d" % -b
    return s


# ============================================================ 7. algebra
def algebra(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("sub", "solve1", "form"), ("sub", "solve2", "form", "solve1", "think"), ("solve2", "brk", "sub2", "form2", "think", "both")))
        if k == "sub":
            a, b, x = R.randint(2, 9), R.randint(1, 20), R.randint(2, 12)
            ans = a * x + b
            return mcq("If n = %d, what is %s?" % (x, lin(a, b)), str(ans), [str(int(str(a) + str(x)) + b), str(a + x + b), str(a * (x + b)), str(ans + a)],
                       "%dn means %d × n = %d × %d = %d. Then + %d = <b>%d</b>." % (a, a, a, x, a * x, b, ans))
        if k == "sub2":
            a, b = R.randint(2, 9), R.randint(2, 9)
            p, q = R.randint(2, 7), R.randint(1, 6)
            form = R.choice(("ab", "a2", "frac"))
            if form == "ab":
                ans = p * a + q * b
                return mcq("If a = %d and b = %d, what is %da + %db?" % (a, b, p, q), str(ans), [str(p * b + q * a) if p * b + q * a != ans else str(ans + 1), str(p + a + q + b), str(ans + p), str((p + q) * a * b)],
                           "%d × %d + %d × %d = %d + %d = <b>%d</b>." % (p, a, q, b, p * a, q * b, ans))
            if form == "a2":
                ans = a * a + q * b
                return mcq("If a = %d and b = %d, what is a² + %db?" % (a, b, q), str(ans), [str(2 * a + q * b), str(a * a + q + b), str((a + q * b) ** 2) if (a + q * b) ** 2 < 2000 else str(ans + 2), str(ans - 1)],
                           "a² = %d × %d = %d (not %d × 2). %d + %d = <b>%d</b>." % (a, a, a * a, a, a * a, q * b, ans))
            c = a * p
            ans = c // a + b
            return mcq("If a = %d and b = %d, what is %d ÷ a + b?" % (a, b, c), str(c // a + b), [str(c // (a + b)) if c % (a + b) == 0 and c // (a + b) != ans else str(ans + 2), str(c * a + b), str(ans - 1)],
                       "%d ÷ %d = %d, then + %d = <b>%d</b>. (Divide before adding.)" % (c, a, c // a, b, ans))
        if k == "solve1":
            x = R.randint(2, 30)
            op = R.choice(("+", "−", "×"))
            if op == "+":
                b = R.randint(3, 40)
                return mcq("Solve n + %d = %d" % (b, x + b), "n = %d" % x, ["n = %d" % (x + 2 * b), "n = %d" % (x + 1), "n = %d" % (x - 1)],
                           "Take %d from both sides: n = %d − %d = <b>%d</b>." % (b, x + b, b, x))
            if op == "−":
                b = R.randint(3, 40)
                return mcq("Solve n − %d = %d" % (b, x), "n = %d" % (x + b), ["n = %d" % abs(x - b) if abs(x - b) != x + b else "n = %d" % (x + b + 2), "n = %d" % x, "n = %d" % (x + b + 1)],
                           "Add %d to both sides: n = %d + %d = <b>%d</b>." % (b, x, b, x + b))
            a = R.randint(2, 12)
            return mcq("Solve %dn = %d" % (a, a * x), "n = %d" % x, ["n = %d" % (a * x - a), "n = %d" % (a * x * a) if a * x * a < 2000 else "n = %d" % (x + a), "n = %d" % (x + 1)],
                       "Divide both sides by %d: n = <b>%d</b>." % (a, x))
        if k == "solve2":
            x, a = R.randint(2, 15), R.randint(2, 9)
            b = R.randint(-20, 30)
            if b == 0:
                return None
            r = a * x + b
            return mcq("Solve %s = %s" % (lin(a, b, "x"), f(r)), "x = %d" % x, ["x = %s" % fr(Fr(r + b, a)) if (r + b) != a * x else "x = %d" % (x + 2), "x = %d" % (r - b), "x = %d" % (x + 1)],
                       "%s %d %s both sides: %dx = %d. Divide by %d: x = <b>%d</b>." % ("Take" if b > 0 else "Add", abs(b), "from" if b > 0 else "to", a, r - b, a, x))
        if k == "brk":
            x, a, b = R.randint(2, 12), R.randint(2, 6), R.randint(1, 9)
            r = a * (x + b)
            return mcq("Solve %d(x + %d) = %d" % (a, b, r), "x = %d" % x, ["x = %d" % (r - a * b + 1), "x = %d" % (r // a + b), "x = %d" % (r - b) if r - b != x else "x = %d" % (x + 2), "x = %d" % (x - 1)],
                       "Divide by %d: x + %d = %d. Take %d: x = <b>%d</b>." % (a, b, r // a, b, x))
        if k == "both":
            x = R.randint(2, 12)
            a, c = R.randint(3, 9), R.randint(1, 2)
            if a == c:
                return None
            b = R.randint(1, 15)
            d = a * x + b - c * x
            return mcq("Solve %s = %s" % (lin(a, b, "x"), lin(c, d, "x")), "x = %d" % x, ["x = %d" % (x + 1), "x = %s" % fr(Fr(d + b, a + c)), "x = %s" % fr(Fr(d - b, a + c)) if d - b != 0 else "x = 0"],
                       "Take %s from both sides: %s = %d. So %dx = %d and x = <b>%d</b>." % (lin(c, 0, "x"), lin(a - c, b, "x"), d, a - c, d - b, x))
        if k in ("form", "form2"):
            nm = R.choice(NAMES)
            if k == "form" or R.random() < 0.4:
                a, b = R.randint(2, 9), R.randint(2, 20)
                tpl = R.choice(("%s has n sweets. %s eats %d and then shares the rest equally between %d friends. How many sweets does each friend get?",
                                "Pencils cost n pence each. %s buys %d pencils and a rubber that costs %dp. How much does %s spend, in pence?"))
                if "Pencils" in tpl:
                    ans, wr = "%dn + %d" % (a, b), ["%d(n + %d)" % (a, b), "n + %d" % (a + b), "%dn" % (a + b)]
                    return mcq(tpl % (nm, a, b, he(nm)), ans, wr, "%d pencils cost %d × n = %dn pence, plus %dp: <b>%s</b>." % (a, a, a, b, ans))
                ans, wr = "(n − %d) ÷ %d" % (b, a), ["n − %d ÷ %d" % (b, a), "(n + %d) ÷ %d" % (b, a), "%dn − %d" % (a, b)]
                return mcq(tpl % (nm, he(nm).capitalize(), b, a), ans, wr, "First take away %d, then divide what is left by %d: <b>%s</b>. Brackets show which part is done first." % (b, a, ans))
            a, b = R.randint(2, 8), R.randint(1, 12)
            side = R.choice(("rectangle", "triangle"))
            if side == "rectangle":
                ans = "%dx + %d" % (4, 2 * b) if a == 1 else "%dx + %d" % (2 + 2 * a, 2 * b)
                return mcq("A rectangle is x cm long and (%dx + %d) cm wide. Which expression gives its perimeter in cm?" % (a, b), ans,
                           ["%dx + %d" % (1 + a, b), "%dx + %d" % (2 + a, 2 * b), "%dx² + %dx" % (a, b)],
                           "Perimeter = 2 × length + 2 × width = 2x + 2(%dx + %d) = <b>%s</b>." % (a, b, ans))
            ans = "%dx + %d" % (3 * a, 3 * b)
            return mcq("Each side of an equilateral triangle is (%dx + %d) cm. Which expression gives its perimeter in cm?" % (a, b), ans,
                       ["%dx + %d" % (3 * a, b), "%dx + %d" % (a + 3, b), "%dx + %d" % (a, 3 * b)],
                       "3 × (%dx + %d) = <b>%s</b>. Multiply both terms." % (a, b, ans))
        # think of a number
        nm = R.choice(NAMES)
        a, b, x = R.randint(2, 6), R.randint(3, 25), R.randint(3, 20)
        if R.random() < 0.5:
            r = a * x + b
            return mcq("%s thinks of a number, multiplies it by %d and then adds %d. The answer is %d. What number did %s think of?" % (nm, a, b, r, he(nm)), str(x),
                       [str(a * r + b) if a * r + b < 1000 else str(x + 2), str((r + b) // a) if (r + b) % a == 0 and (r + b) // a != x else str(x + 1), str(r - b)],
                       "Work backwards: %d − %d = %d, then %d ÷ %d = <b>%d</b>." % (r, b, r - b, r - b, a, x))
        r = (x + b) * a
        return mcq("%s thinks of a number, adds %d and then multiplies by %d. The answer is %d. What number did %s think of?" % (nm, b, a, r, he(nm)), str(x),
                   [str(r // a + b), str(r - b) if (r - b) != x else str(x + 3), str(r // a - b + 1) if r // a - b + 1 != x else str(x - 1)],
                   "Work backwards: %d ÷ %d = %d, then %d − %d = <b>%d</b>." % (r, a, r // a, r // a, b, x))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A letter stands for an unknown number. <b>3n</b> means 3 × n, and <b>n²</b> means n × n. "
        "To solve an equation, do the same thing to both sides until the letter is on its own: undo + with −, and undo × with ÷.</p>",
        [("Solve 4x − 7 = 21", ["Add 7: 4x = 28.", "Divide by 4: x = 7."], "x = 7"),
         ("If n = 5, what is 3n + 2?", ["3n = 3 × 5 = 15.", "15 + 2 = 17 (not 35 + 2)."], "17")],
        ["Reading 3n as thirty-something when n = 5 (3n is 15, not 35).",
         "Undoing steps in the wrong order: in 4x − 7 = 21, deal with the − 7 first.",
         "Squaring by doubling (5² is 25, not 10)."])
    return dict(short="Algebra", title="11+ Maths Algebra: Substitution, Equations and Expressions",
                meta="11+ maths algebra practice: 1000 questions on substitution, solving equations, writing expressions and think-of-a-number problems, with answers.",
                kb="Do the same to both sides",
                ks="3n means 3 × n. To solve, undo each step in reverse: + with −, × with ÷. Check by putting your answer back in.",
                std="Algebra: substitute into expressions, write expressions and formulae, and solve linear equations and number puzzles",
                body=body, sets=sets,
                faq=[("How can I check my answer to an equation?", "Put your value back into the equation. Both sides should give the same number."),
                     ("What does 2(x + 3) mean?", "Two lots of (x + 3), which is 2x + 6."),
                     ("How do I solve think-of-a-number puzzles?", "Work backwards from the answer, undoing each step in reverse order.")])


# ============================================================ 8. sequences
def sequences(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("next", "missing", "next"), ("next", "missing", "nth", "term"), ("nth", "term", "sq", "fib", "geo", "missing")))
        a, d = R.randint(-10, 30), R.choice((2, 3, 4, 5, 6, 7, 8, 9, 11, 12, -3, -4, -5, -7))
        seq = [a + d * i for i in range(7)]
        if k == "next":
            show = seq[:5]
            return mcq("What is the next number in the sequence? %s, …" % ", ".join(f(x) for x in show), f(seq[5]), [f(seq[5] + 1), f(seq[5] - d), f(seq[5] + d), f(seq[4] * 2) if seq[4] * 2 != seq[5] else f(seq[5] + 2)],
                       "The numbers go %s by %d each time: %s %s %d = <b>%s</b>." % ("up" if d > 0 else "down", abs(d), f(seq[4]), "+" if d > 0 else "−", abs(d), f(seq[5])))
        if k == "missing":
            i = R.randint(1, 4)
            show = ", ".join("□" if j == i else f(x) for j, x in enumerate(seq[:6]))
            return mcq("What number goes in the box? %s" % show, f(seq[i]), [f(seq[i] + 1), f(seq[i] - 1), f(seq[i] + d), f(seq[i] - d)],
                       "The step is %s%d, so the missing number is <b>%s</b>." % ("+" if d > 0 else "−", abs(d), f(seq[i])))
        if k == "nth":
            b = a - d
            ans = lin(d, b) if d > 0 else ("%s − %dn" % (f(b), -d))
            wr = [lin(d, a) if d > 0 else "%s − %dn" % (f(a), -d), "n + %d" % d if d > 0 else "n − %d" % -d, lin(abs(b), d) if b else "%dn + 1" % abs(d)]
            if d > 0 and b == 0:
                ans = "%dn" % d
            return mcq("What is the nth term of the sequence %s, …?" % ", ".join(f(x) for x in seq[:5]), ans, wr,
                       "The step is %s, so it starts with %sn. When n = 1, that gives %s, and the first term is %s, so adjust by %s%d: <b>%s</b>." % (
                           f(d), f(d), f(d), f(a), "+" if b >= 0 else "−", abs(b), ans))
        if k == "term":
            n = R.randint(10, 100)
            dd = abs(d)
            b = R.randint(-5, 15)
            ans = dd * n + b
            return mcq("The nth term of a sequence is %s. What is the %s term?" % (lin(dd, b), {1: "1st"}.get(n, "%dth" % n) if n % 10 not in (1, 2, 3) or 10 < n % 100 < 14 else "%d%s" % (n, {1: "st", 2: "nd", 3: "rd"}[n % 10])),
                       f(ans), [f(dd * (n + b)), f(ans + dd), f(int(str(dd) + str(n)) + b) if int(str(dd) + str(n)) + b != ans else f(ans + 1)],
                       "Put n = %d into the rule: %d × %d %s %d = <b>%s</b>." % (n, dd, n, "+" if b >= 0 else "−", abs(b), f(ans)))
        if k == "sq":
            s = R.randint(1, 5)
            q = [(s + i) ** 2 for i in range(6)]
            if R.random() < 0.5:
                q = [x + R.choice((1, -1, 2)) * 0 for x in q]
            return mcq("What is the next number in the sequence? %s, …" % ", ".join(map(str, q[:5])), str(q[5]), [str(q[4] + (q[4] - q[3])), str(q[5] + 1), str(q[5] - 2), str(q[4] * 2)],
                       "These are square numbers (%d², %d², …). The differences go up by 2 each time. Next: %d² = <b>%d</b>." % (s, s + 1, s + 5, q[5]))
        if k == "fib":
            x, y = R.randint(1, 9), R.randint(1, 9)
            q = [x, y]
            for _ in range(5):
                q.append(q[-1] + q[-2])
            return mcq("Each number is the sum of the two before it. What is the next number? %s, …" % ", ".join(map(str, q[:6])), str(q[6]), [str(q[5] + q[3]), str(q[5] * 2), str(q[6] + 1), str(q[5] + (q[5] - q[4]))],
                       "%d + %d = <b>%d</b>." % (q[4], q[5], q[6]))
        r = R.choice((2, 3, 10, Fr(1, 2)))
        s = R.randint(1, 6) * (16 if r == Fr(1, 2) else 1)
        q = [s * r ** i for i in range(6)]
        if any(x != int(x) for x in q) or q[5] > 100000:
            return None
        q = [int(x) for x in q]
        return mcq("What is the next number in the sequence? %s, …" % ", ".join(f(x) for x in q[:5]), f(q[5]), [f(q[4] + (q[4] - q[3])), f(q[5] + 1), f(q[4] * 2 if r != 2 else q[4] * 3), f(q[5] * 2)],
                   "Each number is %s the one before: <b>%s</b>." % ("half" if r == Fr(1, 2) else "%s times" % r, f(q[5])))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Find the <b>difference</b> between neighbouring terms. If it is always the same, the sequence goes up or down in equal steps, "
        "and the nth term starts with (step) × n. If the differences change, look for squares, doubling, or adding the two terms before.</p>",
        [("5, 8, 11, 14 …  nth term?", ["The step is 3, so start with 3n.", "3 × 1 = 3, but the first term is 5, so add 2."], "3n + 2"),
         ("1, 4, 9, 16 …", ["These are 1², 2², 3², 4²."], "25")],
        ["Using the first term instead of the step as the number in front of n.",
         "Counting the step wrongly when the sequence goes down or crosses zero.",
         "Assuming every sequence adds the same amount."])
    return dict(short="Sequences", title="11+ Maths Number Sequences and the nth Term",
                meta="11+ maths sequences practice: 1000 questions on next terms, missing terms, the nth term, square and doubling sequences, with answers.",
                kb="Look at the differences",
                ks="Equal steps mean the nth term starts with (step) × n. Changing steps can mean squares, doubling or adding the two before.",
                std="Sequences: continue sequences, find missing terms, generate terms from a rule and find the nth term of a linear sequence",
                body=body, sets=sets,
                faq=[("What is the nth term?", "A rule that gives any term from its position. For 3n + 2, the 10th term is 3 × 10 + 2 = 32."),
                     ("What if the differences change?", "Find the differences of the differences. If those are equal, the sequence may be linked to square numbers."),
                     ("Can sequences go below zero?", "Yes. Keep the same step: 7, 3, −1, −5 goes down by 4 each time.")])


# ============================================================ 9. word problems (money and multi-step)
def word_problems(G):
    def one(R, lv):
        nm = R.choice(NAMES)
        k = R.choice(TIER(lv, ("change", "buy", "share"), ("change", "buy", "share", "save", "tickets"), ("tickets", "save", "mix", "change", "avg", "remain")))
        if k == "change":
            items = R.sample([("pen", 85, 249), ("notebook", 120, 399), ("sandwich", 199, 450), ("drink", 65, 175), ("comic", 150, 399), ("apple", 25, 60)], 2)
            n1, n2 = R.randint(1, 4), R.randint(1, 3)
            p1, p2 = R.randint(items[0][1], items[0][2]), R.randint(items[1][1], items[1][2])
            cost = n1 * p1 + n2 * p2
            paid = R.choice([x for x in (500, 1000, 2000, 5000) if x > cost][:2])
            ans = paid - cost
            mp = lambda p: "%dp" % p if p < 100 else gb(p / 100.0)
            pl = lambda n, w, p: ("a %s for %s" % (w, mp(p)) if w[0] not in "aeiou" else "an %s for %s" % (w, mp(p))) if n == 1 else "%d %s%s at %s each" % (n, w, "es" if w == "sandwich" else "s", mp(p))
            return mcq("%s buys %s and %s. %s pays with a %s note. How much change does %s get?" % (
                nm, pl(n1, items[0][0], p1), pl(n2, items[1][0], p2), he(nm).capitalize(), gb(paid / 100.0), he(nm)),
                gb(ans / 100.0), [gb((paid - p1 - p2) / 100.0), gb(cost / 100.0), gb((ans + 10) / 100.0), gb((ans - 100) / 100.0) if ans > 100 else gb((ans + 100) / 100.0)],
                "Cost: %d × %s + %d × %s = %s. Change: %s − %s = <b>%s</b>." % (n1, gb(p1 / 100.0), n2, gb(p2 / 100.0), gb(cost / 100.0), gb(paid / 100.0), gb(cost / 100.0), gb(ans / 100.0)))
        if k == "buy":
            p = R.randint(15, 95)
            m = R.choice((5, 10, 20))
            n = m * 100 // p
            return mcq("Stickers cost %dp each. What is the greatest number of stickers %s can buy with £%d?" % (p, nm, m), str(n), [str(n + 1), str(round(m * 100.0 / p)) if round(m * 100.0 / p) != n else str(n - 1), str(m * 100 - n * p)],
                       "£%d = %dp. %d ÷ %d = %d remainder %d. There is not enough left for another sticker, so <b>%d</b>." % (m, m * 100, m * 100, p, n, m * 100 - n * p, n))
        if k == "share":
            per = R.randint(2, 6)
            ppl = R.randint(3, 9)
            if per * ppl % 12 == 0:
                return None
            have = R.randint(per * ppl - 3 * per, per * ppl - 1)
            if have <= 0:
                return None
            boxes = -(-ppl * per // 12)
            return mcq("Eggs come in boxes of 12. A café needs %d eggs for each of %d cakes. How many boxes of eggs must it buy?" % (per, ppl), str(boxes), [str(ppl * per // 12) if ppl * per // 12 != boxes else str(boxes + 1), str(ppl * per), str(boxes + 2)],
                       "%d × %d = %d eggs. %d ÷ 12 = %s, so round <b>up</b> to %d boxes." % (per, ppl, per * ppl, per * ppl, f(round(per * ppl / 12.0, 2)), boxes))
        if k == "save":
            w = R.randint(2, 9) * 50
            target = w * R.randint(12, 40) + R.choice((0, 0, 50, 120))
            start = R.choice((0, 0, 500, 1000))
            if target - start < 3 * w:
                return None
            weeks = -(-(target - start) // w)
            return mcq("%s wants a bike that costs %s. %s has saved %s and saves %s each week. How many more weeks until %s can buy it?" % (
                nm, gb(target / 100.0), he(nm).capitalize(), gb(start / 100.0) if start else "nothing", gb(w / 100.0), he(nm)),
                str(weeks), [str(weeks - 1) if weeks > 1 else str(weeks + 2), str(target // w), str(weeks + 1)],
                "%s still needed: %s − %s = %s. %s ÷ %s = %s, so it takes <b>%d weeks</b> (round up)." % ("Money", gb(target / 100.0), gb(start / 100.0), gb((target - start) / 100.0),
                                                                                                         gb((target - start) / 100.0), gb(w / 100.0), f(round((target - start) / float(w), 2)), weeks))
        if k == "tickets":
            a = R.randint(8, 30)
            c = R.randint(3, a - 2)
            na, nc = R.randint(1, 4), R.randint(1, 5)
            tot = a * na + c * nc
            if R.random() < 0.5:
                return mcq("Adult tickets cost £%d and child tickets cost £%d. How much do %d adult ticket%s and %d child ticket%s cost?" % (a, c, na, "" if na == 1 else "s", nc, "" if nc == 1 else "s"), "£%d" % tot,
                           ["£%d" % ((a + c) * (na + nc)), "£%d" % (a * nc + c * na) if a * nc + c * na != tot else "£%d" % (tot + a), "£%d" % (tot - c), "£%d" % (a + c)],
                           "%d × £%d + %d × £%d = £%d + £%d = <b>£%d</b>." % (na, a, nc, c, na * a, nc * c, tot))
            return mcq("Adult tickets cost £%d and child tickets cost £%d. A family pays £%d for %d adult ticket%s and some child tickets. How many child tickets did they buy?" % (a, c, tot, na, "" if na == 1 else "s"), str(nc),
                       [str(nc + 1), str(tot // c), str((tot - a) // c) if (tot - a) // c != nc else str(nc - 1)],
                       "Adults: %d × £%d = £%d. Left for children: £%d − £%d = £%d. £%d ÷ £%d = <b>%d</b>." % (na, a, na * a, tot, na * a, nc * c, nc * c, c, nc))
        if k == "mix":
            x = R.randint(3, 12) * 10
            y = R.randint(2, 9) * 5
            n1, n2 = R.randint(2, 6), R.randint(2, 6)
            t1 = n1 * x + y
            t2 = n2 * x + y
            if n1 == n2:
                return None
            return mcq("%d pens and a ruler cost %s. %d pens and the same ruler cost %s. How much does one pen cost?" % (n1, gb(t1 / 100.0), n2, gb(t2 / 100.0)), gb(x / 100.0),
                       [gb(abs(t2 - t1) / 100.0) if abs(n2 - n1) != 1 else gb((x + 5) / 100.0), gb(t1 / 100.0 / n1), gb(y / 100.0), gb((x - 10) / 100.0)],
                       "The difference is %d pen%s, costing %s − %s = %s. One pen: %s ÷ %d = <b>%s</b>." % (abs(n2 - n1), "" if abs(n2 - n1) == 1 else "s", gb(max(t1, t2) / 100.0), gb(min(t1, t2) / 100.0), gb(abs(t2 - t1) / 100.0), gb(abs(t2 - t1) / 100.0), abs(n2 - n1), gb(x / 100.0)))
        if k == "avg":
            n = R.randint(3, 5)
            sc = [R.randint(40, 95) for _ in range(n)]
            want = R.randint(60, 90)
            need = want * (n + 1) - sum(sc)
            if not 30 <= need <= 100:
                return None
            return mcq("%s's first %d test scores are %s. What must %s score in the next test to have a mean of %d?" % (nm, n, ", ".join(map(str, sc)), he(nm), want), str(need),
                       [str(want), str(want * n - sum(sc) + want if want * n - sum(sc) + want != need else need + 1), str(need + n), str(need - 1)],
                       "Total needed: %d × %d = %d. So far: %d. Next score: %d − %d = <b>%d</b>." % (want, n + 1, want * (n + 1), sum(sc), want * (n + 1), sum(sc), need))
        tot = R.randint(4, 20) * 12
        a = R.choice((Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(2, 3), Fr(3, 4)))
        b = R.randint(2, 15)
        left = tot - tot * a - b
        if left <= 0 or (tot * a).denominator != 1:
            return None
        return mcq("%s's family has %d eggs. They sell %s of them at the market and use %d for baking. How many eggs are left?" % (nm, tot, fr(a), b),
                   str(int(left)), [str(abs(int(tot * a - b))), str(int(tot - b)), str(int(left + b)), str(int(left) - 1)],
                   "%s of %d = %d sold. %d − %d − %d = <b>%d</b>." % (fr(a), tot, tot * a, tot, tot * a, b, left))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Read the question twice and underline the numbers. Decide what each step needs (add, take away, multiply or divide) and "
        "write down each step. Check whether the answer should be <b>rounded up</b> (boxes, buses) or <b>down</b> (how many you can buy).</p>",
        [("3 drinks at 85p and a £2.40 sandwich, paid with £5", ["3 × 85p = £2.55.", "£2.55 + £2.40 = £4.95.", "£5 − £4.95 = 5p."], "5p change"),
         ("75 people, 12 seats in each minibus", ["75 ÷ 12 = 6 r 3.", "The 3 people still need a minibus."], "7 minibuses")],
        ["Mixing pounds and pence (write them all in pence first).",
         "Rounding the wrong way for a real-life problem.",
         "Answering a middle step instead of the final question."])
    return dict(short="Word Problems", title="11+ Maths Word Problems: Money and Multi-step Questions",
                meta="11+ maths word problems practice: 1000 multi-step questions on money, change, best value, saving, tickets and averages, with answers and explanations.",
                kb="One step at a time",
                ks="Write each step down. Use pence or pounds, not both, and decide whether the answer should round up or down.",
                std="Problem solving: multi-step word problems involving money, the four operations, fractions and the mean",
                body=body, sets=sets,
                faq=[("How do I start a long word problem?", "Find what the question is asking for, then list the facts you are given. Work towards the question one step at a time."),
                     ("When do I round up?", "When everyone or everything must fit, such as people in buses or eggs in boxes."),
                     ("When do I round down?", "When you can only buy or make whole items with what you have.")])


# ============================================================ 10. measures and time
CONV = [("km", "m", 1000), ("m", "cm", 100), ("cm", "mm", 10), ("kg", "g", 1000), ("l", "ml", 1000), ("hours", "minutes", 60), ("minutes", "seconds", 60), ("days", "hours", 24)]


def mins(x):
    return "%d minute%s" % (x, "" if x == 1 else "s")


def unit(n, w):
    """2 hours, 1 hour, 1 minute"""
    return "%d %s" % (n, w if n != 1 else w[:-1])


def hm(m):
    h, mm = divmod(m % 1440, 60)
    return "%02d:%02d" % (h, mm)


def measures(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("conv", "time", "clock"), ("conv", "time", "table", "clock", "cmp"), ("table", "speed", "conv", "time", "cmp", "imp")))
        if k == "conv":
            big, small, m = R.choice(CONV)
            if R.random() < 0.5:
                x = R.randint(1, 99) / 10.0 if m in (1000, 100) else R.randint(2, 12)
                ans = x * m
                return mcq("How many %s are in %s %s?" % (small, f(x), big), f(ans), [f(x * m / 10.0), f(x * m * 10), f(x * (60 if m != 60 else 100)), f(ans + m)],
                           "1 %s = %s %s, so %s %s = %s × %s = <b>%s %s</b>." % (big[:-1] if big.endswith("s") else big, f(m), small, f(x), big, f(x), f(m), f(ans), small))
            x = R.randint(150, 9500) if m >= 100 else R.randint(20, 900)
            if m in (60, 24):
                x = R.randint(70, 500) if m == 60 else R.randint(26, 200)
                h, r = divmod(x, 60)
                if r == 0:
                    return None
                return mcq("Write %d %s in %s and %s." % (x, small, big, small), "%s %s" % (unit(h, big), unit(r, small)),
                           ["%s %s" % (f(round(x / float(m), 2)), big), "%s %s" % (unit(h, big), unit(r + 10, small)), "%s %s" % (unit(x // 100, big), unit(x % 100, small))],
                           "%d ÷ %d = %d remainder %d: <b>%s %s</b>." % (x, m, h, r, unit(h, big), unit(r, small)))
            ans = x / float(m)
            return mcq("Write %s %s in %s." % (f(x), small, big), "%s %s" % (f(ans), big), ["%s %s" % (f(ans * 10), big), "%s %s" % (f(ans / 10), big), "%s %s" % (f(x * m), big)],
                       "Divide by %s: %s ÷ %s = <b>%s %s</b>." % (f(m), f(x), f(m), f(ans), big))
        if k == "time":
            s = R.randint(6 * 60, 20 * 60) // 5 * 5
            d = R.randint(20, TIER(lv, 120, 200, 300)) // 5 * 5
            e = s + d
            nm = R.choice(NAMES)
            if R.random() < 0.5:
                return mcq("A film starts at %s and lasts %d minutes. What time does it finish?" % (hm(s), d), hm(e), [hm(e + 40) if (s % 60 + d % 60) >= 60 else hm(e + 10), hm(e - 60), hm(e + 5)],
                           "%d minutes = %d h %d min. %s + %d h %d min = <b>%s</b>." % (d, d // 60, d % 60, hm(s), d // 60, d % 60, hm(e)))
            wr = d + 40 if (s % 60) > (e % 60) else d + 10
            return mcq("%s leaves home at %s and arrives at %s. How long is the journey?" % (nm, hm(s), hm(e)), "%d h %02d min" % divmod(d, 60) if d >= 60 else "%d minutes" % d,
                       [("%d h %02d min" % divmod(x, 60) if x >= 60 else "%d minutes" % x) for x in (wr, d + 20, max(d - 15, 5))],
                       "Count on from %s to %s: <b>%s</b>." % (hm(s), hm(e), "%d h %02d min" % divmod(d, 60) if d >= 60 else "%d minutes" % d))
        if k == "clock":
            h, m = R.randint(1, 12), R.randint(0, 11) * 5
            pm = R.random() < 0.5
            t24 = (h % 12 + (12 if pm else 0)) * 60 + m
            if R.random() < 0.5:
                return mcq("Write %d:%02d %s as a 24-hour time." % (h, m, "pm" if pm else "am"), hm(t24), [hm(t24 + 720), hm(t24 + 60), "%02d:%02d" % (h + (10 if pm else 0), m)],
                           "%s add 12 to the hours (except 12 pm): <b>%s</b>." % ("For pm times," if pm else "For am times, do not", hm(t24)))
            return mcq("What is %s in 12-hour time?" % hm(t24), "%d:%02d %s" % (h, m, "pm" if pm else "am"), ["%d:%02d %s" % (h, m, "am" if pm else "pm"), "%d:%02d %s" % ((t24 // 60) % 24 or 12, m, "pm" if pm else "am"), "%d:%02d %s" % (h % 12 + 1, m, "pm" if pm else "am")],
                       "<b>%d:%02d %s</b>." % (h, m, "pm" if pm else "am"))
        if k == "table":
            st = ["Ashford", "Brookley", "Cranfield", "Dunmore", "Eastham"]
            t0 = R.randint(7 * 60, 15 * 60) // 5 * 5
            gaps = [R.randint(6, 25) for _ in range(4)]
            trains = []
            for j in range(3):
                b = t0 + j * R.choice((30, 40, 45, 60)) + (j * 7 if j else 0)
                row = [b]
                for g in gaps:
                    row.append(row[-1] + g + R.choice((0, 0, 1, 2)) * j)
                trains.append(row)
            head = "".join("<th>%s</th>" % s for s in ["Station", "Train A", "Train B", "Train C"])
            body = "".join("<tr><td>%s</td>%s</tr>" % (st[i], "".join("<td>%s</td>" % hm(trains[j][i]) for j in range(3))) for i in range(5))
            tab = "<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (head, body)
            i1, i2 = sorted(R.sample(range(5), 2))
            j = R.randrange(3)
            d = trains[j][i2] - trains[j][i1]
            if R.random() < 0.5:
                return mcq("How long does Train %s take from %s to %s?%s" % ("ABC"[j], st[i1], st[i2], tab), mins(d),
                           [mins(d + 40), mins((trains[(j + 1) % 3][i2] - trains[(j + 1) % 3][i1])) if (trains[(j + 1) % 3][i2] - trains[(j + 1) % 3][i1]) != d else mins(d + 5), mins(max(d - 5, 2))],
                           "Train %s leaves %s at %s and reaches %s at %s: <b>%s</b>." % ("ABC"[j], st[i1], hm(trains[j][i1]), st[i2], hm(trains[j][i2]), mins(d)))
            need = trains[j][i2] - R.randint(1, 15)
            jj = max([x for x in range(3) if trains[x][i2] <= need] or [None], key=lambda x: -1 if x is None else x)
            if jj is None:
                return None
            return mcq("You need to be in %s by %s. What is the latest train you can catch from %s?%s" % (st[i2], hm(need), st[i1], tab), "Train %s" % "ABC"[jj],
                       ["Train %s" % "ABC"[x] for x in range(3) if x != jj] + ["None of them"],
                       "Train %s arrives at %s, in time. Any later train arrives after %s. Answer: <b>Train %s</b>." % ("ABC"[jj], hm(trains[jj][i2]), hm(need), "ABC"[jj]))
        if k == "cmp":
            u = R.choice((("g", "kg", 1000), ("ml", "l", 1000), ("cm", "m", 100), ("m", "km", 1000)))
            vals = []
            while len(vals) < 4:
                small = R.randint(1, 30) * (u[2] // 10 if u[2] >= 100 else 1) + R.randint(0, 9) * 5
                vals.append(small)
            vals = list(dict.fromkeys(vals))
            if len(vals) < 4:
                return None
            show = []
            for v in vals:
                if R.random() < 0.5 and v % (u[2] // 100 if u[2] >= 100 else 1) == 0:
                    show.append("%s %s" % (f(v / float(u[2])), u[1]))
                else:
                    show.append("%s %s" % (f(v), u[0]))
            i = vals.index(max(vals))
            return mcq("Which is the greatest amount? %s" % ", ".join(show), show[i], [s for j, s in enumerate(show) if j != i],
                       "Change them all to %s: %s. The greatest is <b>%s</b>." % (u[0], ", ".join("%s %s" % (f(v), u[0]) for v in vals), show[i]))
        if k == "speed":
            sp = R.choice((30, 40, 48, 50, 60, 64, 70, 80))
            t = R.choice((15, 20, 30, 45, 90, 120, 150))
            dist = sp * t / 60.0
            if dist != int(dist):
                return None
            if R.random() < 0.5:
                return mcq("A car travels at %d km per hour for %d minutes. How far does it go?" % (sp, t), "%s km" % f(dist), ["%s km" % f(sp * t), "%s km" % f(sp * t / 100.0), "%s km" % f(dist + sp / 4.0)],
                           "%d minutes is %s of an hour. %d × %s = <b>%s km</b>." % (t, f(t / 60.0), sp, f(t / 60.0), f(dist)))
            return mcq("A train travels %s km in %d minutes. What is its average speed in km per hour?" % (f(dist), t), "%d km/h" % sp, ["%s km/h" % f(dist), "%s km/h" % f(sp * 2), "%d km/h" % (sp + 10), "%s km/h" % f(sp / 2.0)],
                       "Speed = distance ÷ time = %s ÷ %s hours = <b>%d km/h</b>." % (f(dist), f(t / 60.0), sp))
        u = R.choice((("inches", "cm", 2.5), ("miles", "km", 1.6), ("pounds", "kg", 0.45)))
        x = R.choice((2, 4, 5, 8, 10, 20, 40, 50, 100))
        ans = x * u[2]
        return mcq("1 %s is about %s %s. About how many %s is %d %s?" % ({"inches": "inch", "miles": "mile", "pounds": "pound"}[u[0]], f(u[2]), u[1], u[1], x, u[0]), "%s %s" % (f(ans), u[1]),
                   ["%s %s" % (f(x / u[2]), u[1]), "%s %s" % (f(ans * 10), u[1]), "%s %s" % (f(x + u[2]), u[1])],
                   "Multiply: %d × %s = <b>%s %s</b>." % (x, f(u[2]), f(ans), u[1]))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Learn the key facts: 1 km = 1,000 m, 1 m = 100 cm, 1 cm = 10 mm, 1 kg = 1,000 g, 1 l = 1,000 ml. "
        "Time is different: 1 hour = <b>60</b> minutes, so do not treat 1.5 hours as 1 hour 50 minutes.</p>"
        "<p>For times, count on to the next hour, then on to the end time.</p>",
        [("2.4 km in metres", ["× 1,000."], "2,400 m"),
         ("09:45 to 11:20", ["09:45 → 10:00 is 15 min.", "10:00 → 11:20 is 1 h 20 min."], "1 h 35 min")],
        ["Using 100 for minutes in an hour.",
         "Multiplying when you should divide (changing small units to big units makes the number smaller).",
         "Reading the wrong row or column in a timetable."])
    return dict(short="Measures and Time", title="11+ Maths Measures, Time and Timetables",
                meta="11+ maths measures practice: 1000 questions on converting units, time, the 24-hour clock, timetables and speed, with answers and explanations.",
                kb="1 hour is 60 minutes, not 100",
                ks="Know the metric conversions. Count on to the next hour for time. Read timetables one row and one column at a time.",
                std="Measures: convert metric units and units of time, calculate durations, read timetables and the 24-hour clock, and work with speed",
                body=body, sets=sets,
                faq=[("How do I remember metric units?", "kilo means 1,000, centi means 1/100 and milli means 1/1,000. So 1 km = 1,000 m and 1 m = 1,000 mm."),
                     ("How do I find a time difference?", "Count on in steps: to the next hour, then whole hours, then the minutes left."),
                     ("What is speed?", "Distance ÷ time. A car going 60 km/h travels 60 km in an hour and 30 km in half an hour.")])


# ============================================================ 11. area, perimeter and volume
def shapes_area(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("rect", "per", "sq"), ("rect", "per", "tri", "comp", "vol", "back"), ("comp", "tri", "para", "vol", "back", "circ", "cube")))
        if k == "rect":
            a, b = R.randint(3, 25), R.randint(2, 20)
            return mcq("A rectangle is %d cm long and %d cm wide. What is its area?" % (a, b), "%d cm²" % (a * b), ["%d cm²" % (2 * (a + b)), "%d cm" % (a * b), "%d cm²" % (a + b), "%d cm²" % (a * b + a)],
                       "Area = length × width = %d × %d = <b>%d cm²</b>." % (a, b, a * b))
        if k == "per":
            a, b = R.randint(3, 25), R.randint(2, 20)
            return mcq("A rectangle is %d cm long and %d cm wide. What is its perimeter?" % (a, b), "%d cm" % (2 * (a + b)), ["%d cm" % (a * b), "%d cm" % (a + b), "%d cm" % (2 * a + b), "%d cm" % (2 * (a + b) + 2)],
                       "Perimeter = %d + %d + %d + %d = <b>%d cm</b>." % (a, b, a, b, 2 * (a + b)))
        if k == "sq":
            s = R.randint(2, 15)
            if R.random() < 0.5:
                return mcq("A square has a perimeter of %d cm. What is its area?" % (4 * s), "%d cm²" % (s * s), ["%d cm²" % (4 * s), "%d cm²" % (2 * s), "%d cm²" % ((s + 1) ** 2)],
                           "Each side is %d ÷ 4 = %d cm. Area = %d × %d = <b>%d cm²</b>." % (4 * s, s, s, s, s * s))
            return mcq("A square has an area of %d cm². What is its perimeter?" % (s * s), "%d cm" % (4 * s), ["%d cm" % (s * s), "%d cm" % (2 * s), "%d cm" % (4 * s + 4)],
                       "Each side is √%d = %d cm. Perimeter = 4 × %d = <b>%d cm</b>." % (s * s, s, s, 4 * s))
        if k == "tri":
            b, h = R.randint(3, 20) * 2, R.randint(2, 15)
            return mcq("A triangle has a base of %d cm and a perpendicular height of %d cm. What is its area?" % (b, h), "%d cm²" % (b * h // 2), ["%d cm²" % (b * h), "%d cm²" % (b + h), "%d cm²" % (b * h // 2 + h)],
                       "Area = ½ × base × height = ½ × %d × %d = <b>%d cm²</b>." % (b, h, b * h // 2))
        if k == "para":
            b, h = R.randint(3, 20), R.randint(2, 15)
            s = h + R.randint(1, 5)
            return mcq("A parallelogram has a base of %d cm, a sloping side of %d cm and a perpendicular height of %d cm. What is its area?" % (b, s, h), "%d cm²" % (b * h), ["%d cm²" % (b * s), "%d cm²" % (b * h // 2) if b * h % 2 == 0 else "%d cm²" % (b * h + 1), "%d cm²" % (2 * (b + s))],
                       "Area = base × perpendicular height = %d × %d = <b>%d cm²</b>. The sloping side is not used." % (b, h, b * h))
        if k == "comp":
            A, B = R.randint(8, 20), R.randint(6, 16)
            c, d = R.randint(2, A - 3), R.randint(2, B - 3)
            area = A * B - c * d
            if R.random() < 0.5:
                return mcq("An L-shape is made by cutting a rectangle %d cm by %d cm from one corner of a rectangle that measures %d cm by %d cm. What is the area of the L-shape?" % (c, d, A, B),
                           "%d cm²" % area, ["%d cm²" % (A * B), "%d cm²" % (A * B + c * d), "%d cm²" % (2 * (A + B)), "%d cm²" % (area - c)],
                           "%d × %d = %d, take away %d × %d = %d: <b>%d cm²</b>." % (A, B, A * B, c, d, c * d, area))
            return mcq("An L-shape is made by cutting a rectangle %d cm by %d cm from one corner of a rectangle that measures %d cm by %d cm. What is the perimeter of the L-shape?" % (c, d, A, B),
                       "%d cm" % (2 * (A + B)), ["%d cm" % (2 * (A + B) - 2 * c), "%d cm" % (2 * (A + B) + 2 * c), "%d cm" % area],
                       "Cutting a corner out does not change the perimeter: the two new edges replace the edges removed. 2 × (%d + %d) = <b>%d cm</b>." % (A, B, 2 * (A + B)))
        if k == "vol":
            a, b, c = R.randint(2, 12), R.randint(2, 10), R.randint(2, 10)
            return mcq("A cuboid measures %d cm by %d cm by %d cm. What is its volume?" % (a, b, c), "%d cm³" % (a * b * c), ["%d cm³" % (a + b + c), "%d cm³" % (2 * (a * b + b * c + a * c)), "%d cm²" % (a * b * c), "%d cm³" % (a * b)],
                       "Volume = length × width × height = %d × %d × %d = <b>%d cm³</b>." % (a, b, c, a * b * c))
        if k == "back":
            a, b = R.randint(3, 20), R.randint(2, 15)
            if R.random() < 0.5:
                return mcq("A rectangle has an area of %d cm². Its length is %d cm. What is its perimeter?" % (a * b, a), "%d cm" % (2 * (a + b)), ["%d cm" % (a * b), "%d cm" % (a + b), "%d cm" % (2 * a + b)],
                           "Width = %d ÷ %d = %d cm. Perimeter = 2 × (%d + %d) = <b>%d cm</b>." % (a * b, a, b, a, b, 2 * (a + b)))
            c = R.randint(2, 10)
            return mcq("A box has a volume of %d cm³. Its base is %d cm by %d cm. How tall is it?" % (a * b * c, a, b), "%d cm" % c, ["%d cm" % (a * b * c // a), "%d cm" % (c + 1), "%d cm" % (a * b)],
                       "Base area = %d × %d = %d cm². Height = %d ÷ %d = <b>%d cm</b>." % (a, b, a * b, a * b * c, a * b, c))
        if k == "circ":
            r = R.choice((7, 14, 21, 3.5, 35))
            if R.random() < 0.5:
                return mcq("Using π = 22/7, what is the circumference of a circle with radius %s cm?" % f(r), "%s cm" % f(2 * r * 22 / 7.0), ["%s cm" % f(r * 22 / 7.0), "%s cm" % f(r * r * 22 / 7.0), "%s cm" % f(4 * r * 22 / 7.0)],
                           "Circumference = 2πr = 2 × 22/7 × %s = <b>%s cm</b>." % (f(r), f(2 * r * 22 / 7.0)))
            return mcq("Using π = 22/7, what is the area of a circle with radius %s cm?" % f(r), "%s cm²" % f(r * r * 22 / 7.0), ["%s cm²" % f(2 * r * 22 / 7.0), "%s cm²" % f(4 * r * r * 22 / 7.0), "%s cm²" % f(r * 22 / 7.0)],
                       "Area = πr² = 22/7 × %s × %s = <b>%s cm²</b>." % (f(r), f(r), f(r * r * 22 / 7.0)))
        s = R.randint(2, 6)
        n = R.randint(1, 3)
        if R.random() < 0.5:
            return mcq("How many 1 cm cubes fit exactly inside a box %d cm by %d cm by %d cm?" % (s * n, s, s), str(s * n * s * s), [str(s * n + 2 * s), str(s * s * n * 2), str(s * s * 6)],
                       "%d × %d × %d = <b>%d</b> cubes." % (s * n, s, s, s ** 3 * n))
        return mcq("A cube has edges of %d cm. What is its total surface area?" % s, "%d cm²" % (6 * s * s), ["%d cm²" % (s ** 3), "%d cm²" % (4 * s * s), "%d cm²" % (12 * s)],
                   "A cube has 6 square faces, each %d × %d = %d cm². 6 × %d = <b>%d cm²</b>." % (s, s, s * s, s * s, 6 * s * s))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p><b>Perimeter</b> is the distance around the outside (cm). <b>Area</b> is the space inside (cm²): rectangle = length × width, "
        "triangle = ½ × base × height. <b>Volume</b> is the space inside a solid (cm³): cuboid = length × width × height.</p>",
        [("Triangle, base 10 cm, height 6 cm", ["½ × 10 × 6 = 30."], "30 cm²"),
         ("L-shape: 10 × 8 rectangle with a 3 × 2 corner removed", ["80 − 6 = 74."], "74 cm²")],
        ["Mixing up area and perimeter, or writing cm instead of cm².",
         "Forgetting the ½ for a triangle.",
         "Using a sloping side instead of the perpendicular height."])
    return dict(short="Area, Perimeter and Volume", title="11+ Maths Area, Perimeter and Volume",
                meta="11+ maths area and perimeter practice: 1000 questions on rectangles, triangles, compound shapes, circles and volume of cuboids, with answers.",
                kb="Area inside, perimeter around",
                ks="Rectangle area = length × width; triangle = ½ × base × height; cuboid volume = length × width × height. Check your units.",
                std="Measurement: perimeter and area of rectangles, triangles, parallelograms and compound shapes, circles, and volume and surface area of cuboids",
                body=body, sets=sets,
                faq=[("Why is area in cm²?", "Area counts how many 1 cm by 1 cm squares fit inside."),
                     ("How do I find the area of an L-shape?", "Split it into two rectangles and add, or take the missing corner away from a big rectangle."),
                     ("What is perpendicular height?", "The height measured at a right angle to the base, straight up, not along a sloping side.")])


# ============================================================ 12. angles and shapes
POLY = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 8: "octagon", 9: "nonagon", 10: "decagon", 12: "dodecagon"}


def angles(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("line", "tri", "point", "facts"), ("line", "tri", "point", "iso", "quad", "facts", "coord"), ("iso", "quad", "poly", "ext", "coord", "facts", "tri")))
        if k == "line":
            a = R.randint(15, 165)
            return mcq("Two angles sit on a straight line. One is %d°. What is the other?" % a, "%d°" % (180 - a), ["%d°" % (360 - a), "%d°" % (90 - a) if a < 90 else "%d°" % (a - 90), "%d°" % (190 - a)],
                       "Angles on a straight line add up to 180°: 180 − %d = <b>%d°</b>." % (a, 180 - a))
        if k == "point":
            a, b = R.randint(40, 150), R.randint(40, 150)
            if a + b >= 330:
                return None
            return mcq("Three angles meet at a point. Two of them are %d° and %d°. What is the third?" % (a, b), "%d°" % (360 - a - b), ["%d°" % (180 - a - b) if a + b < 180 else "%d°" % (a + b), "%d°" % (360 - a - b + 10), "%d°" % (360 - a)],
                       "Angles at a point add up to 360°: 360 − %d − %d = <b>%d°</b>." % (a, b, 360 - a - b))
        if k == "tri":
            a, b = R.randint(20, 100), R.randint(20, 100)
            if a + b >= 170:
                return None
            return mcq("Two angles of a triangle are %d° and %d°. What is the third angle?" % (a, b), "%d°" % (180 - a - b), ["%d°" % (360 - a - b), "%d°" % (180 - a), "%d°" % (190 - a - b)],
                       "Angles in a triangle add up to 180°: 180 − %d − %d = <b>%d°</b>." % (a, b, 180 - a - b))
        if k == "iso":
            if R.random() < 0.5:
                top = R.randint(10, 160)
                if top % 2:
                    return None
                return mcq("In an isosceles triangle, the angle between the two equal sides is %d°. What is each of the other two angles?" % top, "%d°" % ((180 - top) // 2), ["%d°" % (180 - top), "%d°" % top, "%d°" % ((360 - top) // 2)],
                           "The other two angles are equal: (180 − %d) ÷ 2 = <b>%d°</b>." % (top, (180 - top) // 2))
            base = R.randint(20, 85)
            return mcq("In an isosceles triangle, the two equal angles are each %d°. What is the third angle?" % base, "%d°" % (180 - 2 * base), ["%d°" % (180 - base), "%d°" % base, "%d°" % (90 - base) if base < 90 else "%d°" % (base + 10)],
                       "180 − %d − %d = <b>%d°</b>." % (base, base, 180 - 2 * base))
        if k == "quad":
            a, b, c = R.randint(50, 130), R.randint(50, 130), R.randint(50, 130)
            d = 360 - a - b - c
            if not 30 <= d <= 170:
                return None
            return mcq("Three angles of a quadrilateral are %d°, %d° and %d°. What is the fourth angle?" % (a, b, c), "%d°" % d, ["%d°" % (d - 180) if d > 180 else "%d°" % (d + 180), "%d°" % (d + 10), "%d°" % (540 - a - b - c)],
                       "Angles in a quadrilateral add up to 360°: 360 − %d − %d − %d = <b>%d°</b>." % (a, b, c, d))
        if k == "poly":
            n = R.choice((5, 6, 8, 9, 10, 12))
            s = (n - 2) * 180
            if R.random() < 0.5:
                return mcq("What is the sum of the interior angles of %s %s?" % ("an" if POLY[n][0] in "aeiou" else "a", POLY[n]), "%s°" % f(s), ["%s°" % f(n * 180), "%s°" % f(s // n), "%s°" % f(s + 180)],
                           "%s %s splits into %d triangles from one corner: %d × 180 = <b>%s°</b>." % ("An" if POLY[n][0] in "aeiou" else "A", POLY[n], n - 2, n - 2, f(s)))
            return mcq("What is the size of each interior angle of a regular %s?" % POLY[n], "%s°" % f(s / float(n)), ["%s°" % f(360 / float(n)), "%s°" % f(s), "%s°" % f(180 - 360 / float(n) + 10)],
                       "Sum = %d × 180 = %s°. Each angle = %s ÷ %d = <b>%s°</b>." % (n - 2, f(s), f(s), n, f(s / float(n))))
        if k == "ext":
            n = R.choice((5, 6, 8, 9, 10, 12, 15, 18, 20))
            if R.random() < 0.5:
                return mcq("What is each exterior angle of a regular %s?" % (POLY.get(n) or "%d-sided shape" % n), "%s°" % f(360 / float(n)), ["%s°" % f(180 - 360 / float(n)), "%s°" % f(180 / float(n)), "%s°" % f(360 / float(n) + 10)],
                           "Exterior angles add up to 360°: 360 ÷ %d = <b>%s°</b>." % (n, f(360 / float(n))))
            return mcq("Each exterior angle of a regular polygon is %s°. How many sides does it have?" % f(360 / float(n)), str(n), [str(n + 1), str(n * 2), str(180 // (360 // n) if 360 % n == 0 else n - 1)],
                       "360 ÷ %s = <b>%d</b> sides." % (f(360 / float(n)), n))
        if k == "coord":
            x, y = R.randint(-6, 8), R.randint(-6, 8)
            t = R.choice(("tr", "rx", "ry"))
            if t == "tr":
                dx, dy = R.randint(-5, 5), R.randint(-5, 5)
                if dx == 0 or dy == 0:
                    return None
                ans = (x + dx, y + dy)
                desc = "%d %s and %d %s" % (abs(dx), "right" if dx > 0 else "left", abs(dy), "up" if dy > 0 else "down")
                wr = [(x + dy, y + dx), (x - dx, y - dy), (x + dx, y - dy)]
            elif t == "rx":
                ans = (x, -y)
                desc = "reflected in the x-axis"
                wr = [(-x, y), (-x, -y), (y, x)]
            else:
                ans = (-x, y)
                desc = "reflected in the y-axis"
                wr = [(x, -y), (-x, -y), (y, x)]
            fmt = lambda p: "(%s, %s)" % (f(p[0]), f(p[1]))
            return mcq("The point %s is %s. Where does it end up?" % (fmt((x, y)), "moved " + desc if t == "tr" else desc), fmt(ans), [fmt(w) for w in wr],
                       "%s → <b>%s</b>. %s" % (fmt((x, y)), fmt(ans), "Add to x for right, to y for up." if t == "tr" else ("The x stays, the y changes sign." if t == "rx" else "The y stays, the x changes sign.")))
        facts = [("How many lines of symmetry does a regular hexagon have?", "6", ["3", "12", "2"]),
                 ("How many lines of symmetry does a rectangle (not a square) have?", "2", ["4", "1", "0"]),
                 ("How many lines of symmetry does a parallelogram (not a rectangle or rhombus) have?", "0", ["2", "1", "4"]),
                 ("How many lines of symmetry does an equilateral triangle have?", "3", ["1", "0", "6"]),
                 ("How many lines of symmetry does a kite have?", "1", ["2", "0", "4"]),
                 ("How many faces does a triangular prism have?", "5", ["6", "9", "4"]),
                 ("How many edges does a cube have?", "12", ["8", "6", "24"]),
                 ("How many vertices does a square-based pyramid have?", "5", ["4", "8", "6"]),
                 ("How many edges does a square-based pyramid have?", "8", ["5", "6", "12"]),
                 ("How many faces does a hexagonal prism have?", "8", ["6", "12", "18"]),
                 ("How many vertices does a triangular prism have?", "6", ["5", "9", "3"]),
                 ("How many edges does a triangular prism have?", "9", ["6", "5", "12"]),
                 ("Which quadrilateral has exactly one pair of parallel sides?", "trapezium", ["parallelogram", "rhombus", "kite"]),
                 ("Which quadrilateral has four equal sides but angles that are not right angles?", "rhombus", ["square", "rectangle", "kite"]),
                 ("Which triangle has all three sides different lengths?", "scalene", ["isosceles", "equilateral", "right-angled"]),
                 ("An angle of 135° is called …", "obtuse", ["acute", "reflex", "right"]),
                 ("An angle of 250° is called …", "reflex", ["obtuse", "acute", "straight"]),
                 ("What is the order of rotational symmetry of a regular pentagon?", "5", ["1", "2", "10"]),
                 ("What is the order of rotational symmetry of a rectangle?", "2", ["4", "1", "0"]),
                 ("How many faces does a cylinder have?", "3", ["2", "1", "4"]),
                 ("Which 3D shape has one curved face, one flat face and one vertex?", "cone", ["cylinder", "sphere", "pyramid"]),
                 ("How many degrees does the minute hand turn in 20 minutes?", "120°", ["20°", "60°", "200°"]),
                 ("How many degrees are there in three quarters of a full turn?", "270°", ["75°", "180°", "300°"]),
                 ("What is the angle between the hands of a clock at 3:00?", "90°", ["30°", "180°", "45°"]),
                 ("What is the angle between the hands of a clock at 4:00?", "120°", ["40°", "90°", "160°"]),
                 ("What is the angle between the hands of a clock at 5:00?", "150°", ["50°", "120°", "180°"])]
        q, a, w = R.choice(facts)
        return mcq(q, a, w, "The answer is <b>%s</b>." % a)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Key angle facts: angles on a straight line add up to <b>180°</b>, angles at a point to <b>360°</b>, angles in a triangle to <b>180°</b> "
        "and in a quadrilateral to <b>360°</b>. An isosceles triangle has two equal angles. The exterior angles of any polygon add up to 360°.</p>",
        [("Isosceles triangle with a top angle of 40°", ["180 − 40 = 140.", "140 ÷ 2 = 70."], "70° each"),
         ("Each interior angle of a regular hexagon", ["Exterior angle = 360 ÷ 6 = 60°.", "Interior = 180 − 60."], "120°")],
        ["Using 180° for angles at a point.",
         "Forgetting to halve when finding the two equal angles of an isosceles triangle.",
         "Mixing up interior and exterior angles."])
    return dict(short="Angles and Shapes", title="11+ Maths Angles, Shapes, Symmetry and Coordinates",
                meta="11+ maths geometry practice: 1000 questions on angle facts, triangles, polygons, symmetry, 3D shapes and coordinates, with answers and explanations.",
                kb="Line 180°, point 360°, triangle 180°",
                ks="Use the angle facts to find missing angles. Exterior angles of a polygon add up to 360°.",
                std="Geometry: angle facts, properties of triangles, quadrilaterals and polygons, symmetry, 3D shapes, and translations and reflections on coordinates",
                body=body, sets=sets,
                faq=[("How do I find the angles in any polygon?", "Split it into triangles from one corner. A shape with n sides makes n − 2 triangles, so the angles add up to (n − 2) × 180°."),
                     ("What is an exterior angle?", "The angle between one side and the next side extended outwards. Interior + exterior = 180°."),
                     ("How do I reflect a point in the x-axis?", "Keep the x-coordinate and change the sign of the y-coordinate: (3, 2) becomes (3, −2).")])


# ============================================================ 13. data and probability
def data(G):
    def one(R, lv):
        k = R.choice(TIER(lv, ("mean", "range", "mode", "table"), ("mean", "median", "table", "prob", "range"), ("mean", "median", "prob", "table", "missing", "pie")))
        n = R.randint(5, TIER(lv, 6, 8, 9))
        xs = [R.randint(TIER(lv, 1, 5, 10), TIER(lv, 20, 60, 120)) for _ in range(n)]
        if k == "mean":
            m = Fr(sum(xs), n)
            if m.denominator != 1:
                xs[-1] += (n - sum(xs) % n) % n
                m = Fr(sum(xs), n)
            m = int(m)
            srt = sorted(xs)
            med = srt[n // 2] if n % 2 else Fr(srt[n // 2 - 1] + srt[n // 2], 2)
            return mcq("What is the mean of these numbers? %s" % ", ".join(map(str, xs)), str(m), [str(sum(xs)), fr(med) if med != m else str(m + 1), str(m + 1) if m + 1 != med else str(m - 1), str(sum(xs) // (n - 1)) if sum(xs) // (n - 1) != m else str(m + 2)],
                       "Add them up: %d. Divide by how many there are (%d): <b>%d</b>." % (sum(xs), n, m))
        if k == "range":
            return mcq("What is the range of these numbers? %s" % ", ".join(map(str, xs)), str(max(xs) - min(xs)), [str(max(xs)), str(abs(xs[-1] - xs[0])) if abs(xs[-1] - xs[0]) != max(xs) - min(xs) else str(max(xs) - min(xs) + 1), str(max(xs) + min(xs))],
                       "Range = largest − smallest = %d − %d = <b>%d</b>." % (max(xs), min(xs), max(xs) - min(xs)))
        if k == "mode":
            v = R.choice(xs)
            xs = xs + [v, v]
            R.shuffle(xs)
            cnt = {x: xs.count(x) for x in xs}
            mx = max(cnt.values())
            if list(cnt.values()).count(mx) > 1:
                return None
            return mcq("What is the mode of these numbers? %s" % ", ".join(map(str, xs)), str(v), [str(max(xs)), str(sorted(xs)[len(xs) // 2]) if sorted(xs)[len(xs) // 2] != v else str(min(xs)), str(mx)],
                       "The mode is the number that appears most often: <b>%d</b> (%d times)." % (v, mx))
        if k == "median":
            srt = sorted(xs)
            med = srt[n // 2] if n % 2 else Fr(srt[n // 2 - 1] + srt[n // 2], 2)
            return mcq("What is the median of these numbers? %s" % ", ".join(map(str, xs)), f(med), [str(xs[n // 2]) if xs[n // 2] != med else str(srt[0]), f(round(sum(xs) / float(n), 1)) if Fr(sum(xs), n) != med else f(med + 1), f(med + 1)],
                       "Put them in order: %s. The middle value is <b>%s</b>." % (", ".join(map(str, srt)), f(med)))
        if k == "table":
            cats = R.sample(["football", "netball", "swimming", "tennis", "cricket", "rugby", "hockey", "athletics"], 4)
            vals = [R.randint(3, 30) for _ in cats]
            if len(set(vals)) < 4:
                return None
            tab = "<div class='sn-tw'><table class='sn-table'><thead><tr><th>Sport</th><th>Number of pupils</th></tr></thead><tbody>%s</tbody></table></div>" % "".join(
                "<tr><td>%s</td><td>%d</td></tr>" % (c.capitalize(), v) for c, v in zip(cats, vals))
            t = R.choice(("diff", "tot", "frac"))
            if t == "diff":
                i, j = R.sample(range(4), 2)
                d = abs(vals[i] - vals[j])
                return mcq("The table shows pupils' favourite sports. How many more pupils chose %s than %s?%s" % (cats[i] if vals[i] > vals[j] else cats[j], cats[j] if vals[i] > vals[j] else cats[i], tab),
                           str(d), [str(vals[i] + vals[j]), str(d + 1), str(max(vals[i], vals[j]))],
                           "%d − %d = <b>%d</b>." % (max(vals[i], vals[j]), min(vals[i], vals[j]), d))
            if t == "tot":
                return mcq("The table shows pupils' favourite sports. How many pupils were asked altogether?%s" % tab, str(sum(vals)), [str(sum(vals) - vals[0]), str(sum(vals) + 10), str(max(vals) * 4)],
                           "%s = <b>%d</b>." % (" + ".join(map(str, vals)), sum(vals)))
            i = R.randrange(4)
            fz = Fr(vals[i], sum(vals))
            return mcq("The table shows pupils' favourite sports. What fraction of the pupils chose %s?%s" % (cats[i], tab), fr(fz), [fr(Fr(vals[i], sum(vals) - vals[i])), fr(Fr(1, 4)) if fz != Fr(1, 4) else fr(Fr(1, 3)), fr(Fr(sum(vals) - vals[i], sum(vals)))],
                       "%d out of %d chose %s: %s = <b>%s</b>." % (vals[i], sum(vals), cats[i], "%d/%d" % (vals[i], sum(vals)), fr(fz)))
        if k == "prob":
            cols = R.sample(["red", "blue", "green", "yellow", "white"], 3)
            ns = [R.randint(1, 9) for _ in cols]
            tot = sum(ns)
            i = R.randrange(3)
            p = Fr(ns[i], tot)
            if R.random() < 0.3:
                p2 = Fr(tot - ns[i], tot)
                return mcq("A bag has %s. One counter is taken without looking. What is the probability that it is <b>not</b> %s?" % (", ".join("%d %s" % (a, c) for a, c in zip(ns, cols)), cols[i]), fr(p2),
                           [fr(p), fr(Fr(tot - ns[i], ns[i])) if ns[i] else "0", fr(Fr(2, 3)) if p2 != Fr(2, 3) else fr(Fr(1, 3))],
                           "%d of the %d counters are not %s: <b>%s</b>." % (tot - ns[i], tot, cols[i], fr(p2)))
            return mcq("A bag has %s. One counter is taken without looking. What is the probability that it is %s?" % (", ".join("%d %s" % (a, c) for a, c in zip(ns, cols)), cols[i]), fr(p),
                       [fr(Fr(ns[i], tot - ns[i])) if tot - ns[i] else "1", fr(Fr(1, 3)) if p != Fr(1, 3) else fr(Fr(1, 2)), fr(Fr(tot - ns[i], tot)) if tot - ns[i] != ns[i] else fr(p + Fr(1, tot))],
                       "There are %d counters and %d are %s: <b>%s</b>." % (tot, ns[i], cols[i], fr(p)))
        if k == "missing":
            m = R.randint(10, 60)
            xs = [R.randint(max(1, m - 15), m + 15) for _ in range(n - 1)]
            last = m * n - sum(xs)
            if last <= 0:
                return None
            return mcq("The mean of %d numbers is %d. %d of them are %s. What is the last number?" % (n, m, n - 1, ", ".join(map(str, xs))), str(last), [str(m), str(m * (n - 1) - sum(xs)) if m * (n - 1) - sum(xs) > 0 else str(last + n), str(last + 1)],
                       "Total = %d × %d = %d. %d − %d = <b>%d</b>." % (m, n, m * n, m * n, sum(xs), last))
        tot = R.choice((24, 36, 40, 60, 72, 90, 120, 180, 360))
        part = R.choice([d for d in range(1, tot) if 360 * d % tot == 0])
        ang = 360 * part // tot
        if R.random() < 0.5:
            return mcq("In a pie chart showing %d people, how big is the angle for a group of %d people?" % (tot, part), "%d°" % ang, ["%d°" % part, "%d°" % (100 * part // tot), "%d°" % (180 * part // tot) if 180 * part % tot == 0 and 180 * part // tot != ang else "%d°" % (ang + 10)],
                       "Each person is 360 ÷ %d = %s°. %d × %s = <b>%d°</b>." % (tot, f(360 / float(tot)), part, f(360 / float(tot)), ang))
        return mcq("A pie chart shows %d people. One sector has an angle of %d°. How many people does it show?" % (tot, ang), str(part), [str(ang), str(ang * tot // 100), str(part + 1)],
                   "%d° is %s of 360°, and %s of %d = <b>%d</b>." % (ang, fr(Fr(ang, 360)), fr(Fr(ang, 360)), tot, part))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>The <b>mean</b> is the total divided by how many values. The <b>median</b> is the middle value in order. The <b>mode</b> is the most common. "
        "The <b>range</b> is largest − smallest. A probability is (number of ways it can happen) ÷ (total number of outcomes).</p>",
        [("Mean of 4, 7, 9, 12", ["4 + 7 + 9 + 12 = 32.", "32 ÷ 4 = 8."], "8"),
         ("3 red and 5 blue counters: probability of red", ["3 of 8 counters are red."], "3/8")],
        ["Finding the median without putting the values in order.",
         "Dividing by the wrong number when finding the mean.",
         "Giving a probability as red : blue (3/5) instead of red out of all (3/8)."])
    return dict(short="Data and Probability", title="11+ Maths Data Handling, Averages and Probability",
                meta="11+ maths data practice: 1000 questions on mean, median, mode, range, tables, pie charts and probability, with answers and explanations.",
                kb="Mean = total ÷ how many",
                ks="Order the data for the median. Probability = ways it can happen ÷ all outcomes. A whole pie chart is 360°.",
                std="Statistics: interpret tables and pie charts, calculate the mean, median, mode and range, and find simple probabilities",
                body=body, sets=sets,
                faq=[("What if there are two middle numbers?", "The median is halfway between them. The median of 3, 5, 8, 10 is 6.5."),
                     ("How do I find a missing value from the mean?", "Multiply the mean by how many values there are to get the total, then take away the values you know."),
                     ("Can a probability be more than 1?", "No. Probabilities go from 0 (impossible) to 1 (certain).")])


UNITS = [("algebra", 7, algebra), ("sequences", 8, sequences), ("word-problems", 9, word_problems), ("measures-and-time", 10, measures),
         ("area-perimeter-and-volume", 11, shapes_area), ("angles-and-shapes", 12, angles), ("data-and-probability", 13, data)]
