# -*- coding: utf-8 -*-
"""SAT Math: Algebra (5 skills) and Advanced Math (3 skills)."""
from fractions import Fraction as F
from sci_common import lesson
from us_sat_h import (lcm, TIER, mcq, MI, X, Y, v, fr, N, P, E, poly, lin, W, QN, pick, nz, money, xp, tbl, grid_plot)

ALG, ADV = "Algebra", "Advanced Math"
SOLS = ["Zero", "Exactly one", "Exactly two", "Infinitely many"]


def q_count(q, ans, e):
    return mcq(q, ans, [s for s in SOLS if s != ans], e)


# ============================================================ 1. linear equations in one variable
JOBS = [("A plumber charges a %s service fee plus %s per hour of work. A bill for one job was %s. How many hours did the plumber work?", "hours"),
        ("A gym charges a %s joining fee plus %s per month. Maya paid %s in total. For how many months did she pay?", "months"),
        ("A taxi ride costs %s to start plus %s per mile. A ride cost %s. How many miles long was the ride?", "miles"),
        ("A bike rental shop charges %s plus %s per hour. Leo paid %s. For how many hours did he rent the bike?", "hours"),
        ("A phone plan costs %s per month plus %s for each gigabyte of data used. One month's bill was %s. How many gigabytes were used?", "gigabytes"),
        ("An electrician charges %s for the visit plus %s for each outlet installed. The total charge was %s. How many outlets were installed?", "outlets")]


def lin1(R, lv):
    k = pick(R, TIER(lv, ("basic", "basic", "both", "word"), ("both", "paren", "word", "scale", "frac"),
                     ("paren", "scale", "frac", "count", "word", "both"), ("nosol", "count", "scale", "frac", "paren", "word")))
    if k == "basic":
        a, x, b = R.randint(2, 12), nz(R, -12, 15), nz(R, -20, 30)
        c = a * x + b
        q = "If %s = %s, what is the value of %s?" % (E((a, X), (b, "")), N(c), X)
        return QN(q, x, [F(c + b, a), F(c, a) - b, c - b], "Subtract %s from both sides: %s = %s. Divide by %d: %s = <b>%s</b>." % (
            N(b) if b > 0 else "(" + N(b) + ")", E((a, X)), N(c - b), a, X, N(x)))
    if k == "both":
        a, c = R.sample(range(2, 13), 2)
        x = nz(R, -10, 12)
        b = nz(R, -20, 20)
        d = a * x + b - c * x
        q = "What value of %s satisfies the equation %s = %s?" % (X, E((a, X), (b, "")), E((c, X), (d, "")))
        return QN(q, x, [F(d - b, a + c), F(d + b, a - c), F(b - d, a - c) if F(b - d, a - c) != x else None],
                  "Collect the %s terms on one side and the numbers on the other: %s = %s, so %s = %s ÷ %s = <b>%s</b>." % (
                      X, E((a - c, X)), N(d - b), X, N(d - b), N(a - c), N(x)))
    if k == "paren":
        a = R.randint(2, 9)
        b = nz(R, -9, 9)
        x = nz(R, -8, 12)
        c = R.randint(2, 6)
        if c == a:
            return None
        d = a * (x + b) - c * x
        q = "What is the solution to the equation %d(%s) = %s?" % (a, E((1, X), (b, "")), E((c, X), (d, "")))
        return QN(q, x, [F(d - b, a - c), F(d - a * b, a + c), F(d + a * b, a - c)],
                  "Distribute: %s = %s. Then %s = %s, so %s = <b>%s</b>." % (
                      E((a, X), (a * b, "")), E((c, X), (d, "")), E((a - c, X)), N(d - a * b), X, N(x)))
    if k == "scale":
        a = R.randint(2, 9)
        b = nz(R, -15, 20)
        x = nz(R, -6, 10)
        c = a * x + b
        m = R.choice((2, 3, 4, 5, -1, -2)) if lv > 0.5 else R.choice((2, 3, 4))
        q = "If %s = %s, what is the value of %s?" % (E((a, X), (b, "")), N(c), E((m * a, X), (m * b, "")))
        return QN(q, m * c, [x, m * x, c, m * c + b if m * c + b != m * c else None, c * m - m],
                  "%s is %s times %s, so it equals %s × %s = <b>%s</b>. You do not need to find %s." % (
                      E((m * a, X), (m * b, "")), N(m), "(" + E((a, X), (b, "")) + ")", N(m), N(c), N(m * c), X))
    if k == "frac":
        a, b = R.sample((2, 3, 4, 5, 6, 8, 10), 2)
        x = F(R.randint(1, 40), 1) if R.random() < 0.6 else F(R.randint(1, 30), R.choice((2, 3, 5)))
        c = F(x, a) + F(x, b)
        if c.denominator > 12:
            return None
        L = lcm(a, b)
        q = "What is the solution to %s + %s = %s?" % (fr(X, a), fr(X, b), N(c))
        return QN(q, x, [c * (a + b), c * a * b, c * (a + b) / 2, F(c * a * b, a + b) * 2],
                  "Multiply every term by %d (a common denominator): %s + %s = %s, so %s = %s and %s = <b>%s</b>." % (
                      L, E((L // a, X)), E((L // b, X)), N(c * L), E((L // a + L // b, X)), N(c * L), X, N(x)))
    if k == "count":
        a = R.randint(2, 9)
        b = nz(R, -9, 9)
        t = R.choice(("inf", "zero", "one"))
        if t == "inf":
            rhs = E((a, X), (a * b, ""))
            ans, why = "Infinitely many", "Both sides simplify to %s, so every value of %s works." % (rhs, X)
        elif t == "zero":
            d = a * b + nz(R, -5, 5)
            rhs = E((a, X), (d, ""))
            ans, why = "Zero", "The left side is %s. The %s terms cancel and leave %s = %s, which is false, so there is no solution." % (E((a, X), (a * b, "")), X, N(a * b), N(d))
        else:
            c = a + nz(R, -3, 3)
            if c <= 0 or c == a:
                return None
            d = nz(R, -12, 12)
            rhs = E((c, X), (d, ""))
            ans, why = "Exactly one", "The %s terms do not cancel (%d%s and %d%s), so there is exactly one value of %s." % (X, a, X, c, X, X)
        return q_count("How many solutions does the equation %d(%s) = %s have?" % (a, E((1, X), (b, "")), rhs), ans, why)
    if k == "nosol":
        a = R.randint(2, 9)
        b = nz(R, -8, 8)
        d = a * b + nz(R, -6, 6)
        if R.random() < 0.5:
            q = "In the equation %s = %s + %s, %s is a constant. For what value of %s does the equation have no solution?" % (
                E((a, X), (b, "")), v("k") + X, N(d), v("k"), v("k"))
            return QN(q, a, [-a, b, d, F(d - b, a)],
                      "A linear equation has no solution when the %s terms match and the numbers do not. So %s = <b>%d</b> (and %s ≠ %s)." % (X, v("k"), a, N(b), N(d)))
        q = "In the equation %d(%s) = %s + %s, %s is a constant. For what value of %s does the equation have infinitely many solutions?" % (
            a, E((1, X), (b, "")), E((a, X)), v("k"), v("k"), v("k"))
        return QN(q, a * b, [b, a, -a * b, a + b],
                  "The left side is %s. For infinitely many solutions both sides must be the same, so %s = <b>%s</b>." % (E((a, X), (a * b, "")), v("k"), N(a * b)))
    # word
    t, unit = R.choice(JOBS)
    fee = R.choice((15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80))
    rate = R.choice((8, 10, 12, 15, 18, 20, 24, 25, 30, 35, 40, 45, 55, 65)) if "mile" not in unit else R.choice((2, 3))
    if "gigabyte" in unit:
        rate = R.choice((5, 8, 10, 12, 15))
    if "mile" in unit:
        fee = R.choice((3, 4, 5, 6))
    h = R.randint(2, TIER(lv, 6, 9, 12, 15))
    tot = fee + rate * h
    return QN(t % (money(fee), money(rate), money(tot)), h, [tot // rate, (tot + fee) // rate, h + 1, h - 1],
              "Write %s + %s%s = %s. Subtract %s: %s%s = %s. Divide by %s: %s = <b>%d</b> %s." % (
                  N(fee), N(rate), X, N(tot), N(fee), N(rate), X, N(tot - fee), N(rate), X, h, unit),
              f=lambda z: N(z, True))


def linear_equations(G):
    sets = G.sets([(1, lin1)])
    body = lesson(
        "<p>Do the same thing to both sides until the variable is alone: undo adding and subtracting first, then multiplying and dividing. "
        "Clear parentheses by distributing and clear fractions by multiplying every term by a common denominator.</p>"
        "<p>On the SAT you are often asked for an <b>expression</b>, not for %s. If 3%s + 5 = 17, then 6%s + 10 is just 2 × 17 = 34.</p>"
        "<p>A linear equation has <b>no solution</b> when the %s terms cancel and a false statement is left (5 = 8), and <b>infinitely many</b> when both sides are identical.</p>" % (X, X, X, X),
        [("4(%s − 3) = 2%s + 10" % (X, X), ["4%s − 12 = 2%s + 10" % (X, X), "2%s = 22" % X], "%s = 11" % X),
         ("If 5%s − 2 = 13, what is 10%s − 4?" % (X, X), ["10%s − 4 = 2(5%s − 2)" % (X, X)], "26"),
         ("For what %s does 3%s + 1 = %s%s + 7 have no solution?" % (v("k"), X, v("k"), X), ["The %s terms must match and 1 ≠ 7." % X], "%s = 3" % v("k"))],
        ["Forgetting to distribute to the second term inside the parentheses.",
         "Solving for %s when the question asks for an expression such as 6%s + 10." % (X, X),
         "Mixing up no solution (false statement) and infinitely many solutions (true statement)."])
    return dict(short="Linear Equations in One Variable", title="SAT Math: Linear Equations in One Variable",
                meta="SAT Math practice: 1000 questions on linear equations in one variable, from one-step equations to no-solution and word problems, with every answer explained.",
                kb="Do the same thing to both sides",
                ks="Distribute, clear fractions, collect the variable on one side. Watch for questions that ask for an expression, not the variable.",
                std="Create and use linear equations in one variable to solve problems; determine the number of solutions",
                body=body, sets=sets,
                faq=[("How hard are linear equations on the SAT?", "They are among the easiest questions in the module, but the harder versions ask for the number of solutions or a constant that makes no solution."),
                     ("Should I solve for x every time?", "No. If the question asks for 6x + 10 and you know 3x + 5, multiply instead. It is faster and avoids mistakes."),
                     ("When does a linear equation have no solution?", "When the variable terms are the same on both sides but the constants are different.")])


# ============================================================ 2. linear functions
CTX_F = [("The function %s gives the total cost, in dollars, of renting a kayak for %s hours.", "C", "h", "the cost per hour", "the fixed fee"),
         ("The function %s gives the height, in centimeters, of a plant %s weeks after it was measured.", "H", "w", "the growth in centimeters per week", "the height when it was first measured"),
         ("The function %s gives the amount of water, in gallons, in a tank %s minutes after it starts filling.", "A", "t", "the gallons added per minute", "the amount of water at the start"),
         ("The function %s gives the number of pages Nia has read %s days after she starts a new book plan.", "P", "d", "the pages she reads per day", "the pages already read at the start"),
         ("The function %s gives a delivery company's charge, in dollars, for a package that weighs %s pounds.", "D", "p", "the charge for each pound", "the base charge")]


def linf(R, lv):
    k = pick(R, TIER(lv, ("eval", "eval", "slope2", "solve"), ("eval", "slope2", "solve", "table", "ctx"),
                     ("table", "ctx", "solve", "two", "slope2"), ("two", "ctx", "table", "comp", "solve")))
    f = v("f")
    if k == "eval":
        m, b = nz(R, -9, 9), nz(R, -20, 20)
        a = nz(R, -8, 12)
        q = "The function %s is defined by %s(%s) = %s. What is the value of %s(%s)?" % (f, f, X, E((m, X), (b, "")), f, N(a))
        return QN(q, m * a + b, [m + a + b, m * (a + b), m * a - b, -m * a + b],
                  "Replace %s with %s: %s(%s) + %s = <b>%s</b>." % (X, N(a), N(m), N(a), P(b), N(m * a + b)))
    if k == "solve":
        m, b = nz(R, -9, 9), nz(R, -20, 20)
        a = nz(R, -10, 12)
        val = m * a + b
        q = "The function %s is defined by %s(%s) = %s. For what value of %s is %s(%s) = %s?" % (f, f, X, E((m, X), (b, "")), X, f, X, N(val))
        return QN(q, a, [m * val + b, F(val + b, m), val],
                  "Set %s = %s. Then %s = %s, so %s = <b>%s</b>." % (E((m, X), (b, "")), N(val), E((m, X)), N(val - b), X, N(a)))
    if k == "slope2":
        x1, x2 = R.sample(range(-6, 10), 2)
        m = F(nz(R, -6, 6), R.choice((1, 1, 2, 3))) if lv > 0.4 else F(nz(R, -6, 6))
        b = nz(R, -10, 10)
        y1, y2 = m * x1 + b, m * x2 + b
        if y1.denominator > 1 or y2.denominator > 1:
            return None
        q = "For the linear function %s, %s(%s) = %s and %s(%s) = %s. What is the slope of the graph of %s?" % (
            f, f, N(x1), N(y1), f, N(x2), N(y2), f)
        return QN(q, m, [1 / m, -m, (y2 - y1) + (x2 - x1), F(x2 - x1, 1) / (y2 - y1) * -1 if y2 != y1 else None],
                  "Slope = change in output ÷ change in input = (%s − %s) ÷ (%s − %s) = <b>%s</b>." % (N(y2), P(y1), N(x2), P(x1), N(m)))
    if k == "table":
        m, b = nz(R, -5, 8), nz(R, -10, 15)
        xs = sorted(R.sample(range(0, 9), 3))
        rows = [[N(x), N(m * x + b)] for x in xs]
        q = "The table shows three values of %s and the matching values of %s(%s) for a linear function %s.%sWhich equation defines %s?" % (
            X, f, X, f, tbl([X, "%s(%s)" % (f, X)], rows), f)
        ans = "%s(%s) = %s" % (f, X, E((m, X), (b, "")))
        wr = ["%s(%s) = %s" % (f, X, E((b, X), (m, ""))), "%s(%s) = %s" % (f, X, E((m, X), (m * xs[0] + b, ""))) if xs[0] else None,
              "%s(%s) = %s" % (f, X, E((-m, X), (b, ""))), "%s(%s) = %s" % (f, X, E((m + 1, X), (b - xs[0], "")))]
        return mcq(q, ans, [w for w in wr if w], "Slope = %s ÷ %s = %s. Using (%s, %s): %s = %s × %s + %s, so %s = %s. The function is <b>%s</b>." % (
            N(m * (xs[1] - xs[0])), N(xs[1] - xs[0]), N(m), N(xs[0]), N(m * xs[0] + b), N(m * xs[0] + b), N(m), P(xs[0]), v("b"), v("b"), N(b), ans))
    if k == "ctx":
        t, fn, var, sl, ic = R.choice(CTX_F)
        m, b = R.randint(2, 40), R.randint(5, 120)
        if "kayak" in t:
            m, b = R.choice((8, 10, 12, 15, 18, 20)), R.choice((10, 15, 20, 25, 30))
        fx = "%s(%s) = %s" % (v(fn), v(var), E((m, v(var)), (b, "")))
        which = R.random() < 0.5
        q = (t % (fx, v(var))) + " What is the best interpretation of %s in this context?" % (N(m) if which else N(b))
        ans = sl if which else ic
        others = [x for c in CTX_F for x in c[3:5] if x not in (ans,)]
        same = [c for c in CTX_F if c[1] == fn][0]
        wr = [same[4] if which else same[3]] + ["the total after one %s" % {"h": "hour", "w": "week", "t": "minute", "d": "day", "p": "pound"}[var],
                                                  "the number of %s needed to reach %s" % ({"h": "hours", "w": "weeks", "t": "minutes", "d": "days", "p": "pounds"}[var], N(m + b))]
        return mcq(q, ans[0].upper() + ans[1:], [w[0].upper() + w[1:] for w in wr],
                   "In %s, the number multiplied by %s (%s) is the rate of change: <b>%s</b>. The constant (%s) is the value when %s = 0: %s." % (
                       fx, v(var), N(m), sl, N(b), v(var), ic))
    if k == "two":
        g = v("g")
        m1, b1 = nz(R, -6, 6), nz(R, -10, 10)
        a = nz(R, -5, 6)
        c = nz(R, -5, 5)
        val = m1 * (a + c) + b1
        q = "The function %s is defined by %s(%s) = %s. What is the value of %s(%s %s %s)?" % (
            f, f, X, E((m1, X), (b1, "")), f, N(a), "+" if c > 0 else MI, N(abs(c)))
        return QN(q, val, [m1 * a + b1 + c, m1 * a + b1, m1 * c + b1 + a],
                  "First %s %s %s = %s. Then %s(%s) = %s(%s) + %s = <b>%s</b>." % (N(a), "+" if c > 0 else MI, N(abs(c)), N(a + c), f, N(a + c), N(m1), N(a + c), P(b1), N(val)))
    # comp: change in f when x increases by k
    m, b = nz(R, -9, 9), nz(R, -20, 20)
    d = R.randint(2, 7)
    q = "For the function %s(%s) = %s, by how much does %s(%s) change when %s increases by %d?" % (f, X, E((m, X), (b, "")), f, X, X, d)
    ans = N(m * d) if m * d < 0 else N(m * d)
    wr = [N(m), N(m + d), N(b + m * d), N(-m * d)]
    word = "It increases by" if m > 0 else "It decreases by"
    return mcq(q, "%s %s" % (word, N(abs(m * d))), ["It increases by %s" % N(abs(m)), "%s %s" % ("It decreases by" if m > 0 else "It increases by", N(abs(m * d))),
                                                    "It increases by %s" % N(abs(m + d)) if abs(m + d) != abs(m * d) else "It increases by %s" % N(abs(m * d) + 1)],
               "The slope is %s, so each increase of 1 in %s changes %s(%s) by %s. For %d: %s × %d = %s. %s <b>%s</b>." % (
                   N(m), X, f, X, N(m), d, N(m), d, N(m * d), word, N(abs(m * d))))


def linear_functions(G):
    sets = G.sets([(1, linf)])
    body = lesson(
        "<p>A linear function has the form %s(%s) = %s%s + %s. The <b>slope</b> %s is the change in output for each increase of 1 in the input, "
        "and %s is the output when %s = 0 (the %s-intercept).</p>"
        "<p>In a word problem, the slope is the <b>rate</b> (per hour, per mile, per week) and the constant is the <b>starting amount</b> or fixed fee.</p>" % (
            v("f"), X, v("m"), X, v("b"), v("m"), v("b"), X, Y),
        [("%s(%s) = 3%s − 4. Find %s(5)." % (v("f"), X, X, v("f")), ["3 × 5 − 4"], "11"),
         ("%s(2) = 7 and %s(6) = 19. Slope?" % (v("f"), v("f")), ["(19 − 7) ÷ (6 − 2) = 12 ÷ 4"], "3"),
         ("%s(%s) = 15%s + 40 is a cost in dollars after %s hours. What is 40?" % (v("C"), v("h"), v("h"), v("h")), ["It is the cost when %s = 0." % v("h")], "a fixed fee")],
        ["Dividing the change in inputs by the change in outputs (the slope upside down).",
         "Calling the constant the rate and the slope the starting amount.",
         "Finding %s(%s) when the question gives the output and asks for the input." % (v("f"), X)])
    return dict(short="Linear Functions", title="SAT Math: Linear Functions",
                meta="SAT Math practice: 1000 questions on linear functions: evaluating, finding the slope from points and tables, and interpreting slope and intercept, with explanations.",
                kb="Slope is the rate, the constant is the start",
                ks="f(x) = mx + b. m is the change for each increase of 1 in x. b is the value at x = 0. Read every context with this in mind.",
                std="Interpret and use linear functions given as equations, tables and descriptions; interpret slope and intercept in context",
                body=body, sets=sets,
                faq=[("What is the most common linear function question?", "Interpreting a number in a model, such as the 15 in C(h) = 15h + 40. The coefficient is the rate and the constant is the fixed amount."),
                     ("How do I find a linear function from a table?", "Find the slope from two rows, then use one row to find the constant."),
                     ("Can the slope be a fraction?", "Yes. A slope of 2/3 means the output rises 2 for every 3 the input rises.")])


# ============================================================ 3. linear equations in two variables
def lin2(R, lv):
    k = pick(R, TIER(lv, ("slope_si", "point", "intx"), ("std_slope", "point", "intx", "two_pts", "ctx"),
                     ("std_slope", "two_pts", "ctx", "par", "solvey"), ("par", "two_pts", "ctx", "std_slope", "perp")))
    if k == "slope_si":
        m, b = nz(R, -9, 9), nz(R, -12, 12)
        q = "What is the slope of the line %s = %s?" % (Y, E((m, X), (b, "")))
        return QN(q, m, [b, -m, F(1, m) if abs(m) > 1 else m + b], "In %s = %s%s + %s, the slope is the coefficient of %s: <b>%s</b>." % (Y, v("m"), X, v("b"), X, N(m)))
    if k == "point":
        m, b = nz(R, -6, 6), nz(R, -10, 10)
        x0 = nz(R, -5, 6)
        pt = (x0, m * x0 + b)
        wr = [(x0, m * x0 - b), (x0, m + x0 + b), (m * x0 + b, x0), (x0 + 1, m * x0 + b)]
        f = lambda p: "(%s, %s)" % (N(p[0]), N(p[1]))
        return mcq("Which point lies on the line %s = %s?" % (Y, E((m, X), (b, ""))), f(pt), [f(w) for w in wr if w != pt],
                   "Put %s = %s into the equation: %s = %s(%s) + %s = %s. So <b>%s</b> is on the line." % (X, N(x0), Y, N(m), N(x0), P(b), N(pt[1]), f(pt)))
    if k == "intx":
        a, b = R.sample((2, 3, 4, 5, 6, 8, 10, 12), 2)
        c = a * b * R.randint(1, 4)
        which = R.choice((X, Y))
        q = "The line %s = %s crosses the %s-axis at what point?" % (E((a, X), (b, Y)), N(c), which)
        if which == X:
            ans = "(%s, 0)" % N(F(c, a))
            wr = ["(0, %s)" % N(F(c, b)), "(%s, 0)" % N(F(c, b)), "(0, %s)" % N(F(c, a)), "(%s, 0)" % N(c)]
            e = "On the %s-axis, %s = 0, so %s%s = %s and %s = %s. The point is <b>%s</b>." % (X, Y, N(a), X, N(c), X, N(F(c, a)), ans)
        else:
            ans = "(0, %s)" % N(F(c, b))
            wr = ["(%s, 0)" % N(F(c, a)), "(0, %s)" % N(F(c, a)), "(%s, 0)" % N(F(c, b)), "(0, %s)" % N(c)]
            e = "On the %s-axis, %s = 0, so %s%s = %s and %s = %s. The point is <b>%s</b>." % (Y, X, N(b), Y, N(c), Y, N(F(c, b)), ans)
        return mcq(q, ans, wr, e)
    if k == "std_slope":
        a, b = nz(R, -9, 9), nz(R, -9, 9)
        c = nz(R, -30, 30)
        m = F(-a, b)
        q = "What is the slope of the line %s = %s in the %s%s-plane?" % (E((a, X), (b, Y)), N(c), X, Y)
        return QN(q, m, [F(a, b), F(b, a), F(-b, a), F(c, b)],
                  "For %s%s + %s%s = %s, the slope is −%s ÷ %s. Here that is −(%s) ÷ (%s) = <b>%s</b>." % (
                      v("A"), X, v("B"), Y, v("C"), v("A"), v("B"), N(a), N(b), N(m)))
    if k == "two_pts":
        x1, x2 = R.sample(range(-6, 9), 2)
        m = nz(R, -5, 5)
        b = nz(R, -9, 9)
        y1, y2 = m * x1 + b, m * x2 + b
        q = "A line in the %s%s-plane passes through the points (%s, %s) and (%s, %s). Which equation defines the line?" % (X, Y, N(x1), N(y1), N(x2), N(y2))
        ans = "%s = %s" % (Y, E((m, X), (b, "")))
        wr = ["%s = %s" % (Y, E((F(1, m) if abs(m) > 1 else -m, X), (b, ""))), "%s = %s" % (Y, E((m, X), (-b, ""))),
              "%s = %s" % (Y, E((m, X), (y1, ""))) if y1 != b else None, "%s = %s" % (Y, E((-m, X), (b + 2 * m * x1, "")))]
        return mcq(q, ans, [w for w in wr if w and w != ans],
                   "Slope = (%s − %s) ÷ (%s − %s) = %s. Then %s = %s(%s) + %s gives %s = %s. The equation is <b>%s</b>." % (
                       N(y2), P(y1), N(x2), P(x1), N(m), N(y1), N(m), N(x1), v("b"), v("b"), N(b), ans))
    if k == "ctx":
        items = R.choice((("adult tickets", "child tickets", 12, 7), ("large boxes", "small boxes", 9, 4), ("pounds of apples", "pounds of pears", 3, 2),
                          ("hardcover books", "paperback books", 15, 6), ("bracelets", "rings", 8, 5)))
        p, q2 = R.randint(max(2, items[2] - 3), items[2] + 6), R.randint(max(1, items[3] - 2), items[3] + 3)
        if p == q2:
            return None
        xa, yb = R.randint(2, 15), R.randint(2, 15)
        tot = p * xa + q2 * yb
        if R.random() < 0.5:
            q = ("A store sells %s for %s each and %s for %s each. The equation %s = %s shows that a customer spent %s on %s %s and %s %s. "
                 "If the customer bought %d %s, how many %s did the customer buy?" % (items[0], money(p), items[1], money(q2),
                                                                                       E((p, X), (q2, Y)), N(tot), money(tot), X, items[0], Y, items[1], xa, items[0], items[1]))
            return QN(q, yb, [F(tot - xa, q2), F(tot, q2) - xa, F(tot - p * xa, p), F(tot - q2 * xa, p)],
                      "Put %s = %d: %d + %s%s = %s, so %s%s = %s and %s = <b>%d</b>." % (X, xa, p * xa, N(q2), Y, N(tot), N(q2), Y, N(tot - p * xa), Y, yb),
                      f=lambda z: N(z, True))
        q = ("A shop sells %s for %s each and %s for %s each. Which equation shows that %s %s and %s %s cost a total of %s?" % (
            items[0], money(p), items[1], money(q2), X, items[0], Y, items[1], money(tot)))
        ans = "%s = %s" % (E((p, X), (q2, Y)), N(tot))
        wr = ["%s = %s" % (E((q2, X), (p, Y)), N(tot)), "%s = %s" % (E((p + q2, X), (0, "")) + " + " + Y if False else E((1, X), (1, Y)), N(tot)),
              "%s = %s" % (E((p, X), (q2, Y)), N(p + q2)), "%s%s = %s" % (N(p * q2), X + Y, N(tot))]
        return mcq(q, ans, wr, "Each %s costs %s, so %s of them cost %s%s. Each %s costs %s, so %s of them cost %s%s. Together: <b>%s</b>." % (
            items[0][:-1], money(p), X, N(p), X, items[1][:-1], money(q2), Y, N(q2), Y, ans))
    if k == "par":
        m = F(nz(R, -6, 6), R.choice((1, 1, 2, 3)))
        b1, b2 = R.sample(range(-9, 10), 2)
        x0, y0 = nz(R, -5, 5), nz(R, -5, 5)
        b = y0 - m * x0
        q = "Line %s is parallel to the line %s = %s and passes through the point (%s, %s). Which equation defines line %s?" % (
            v("k"), Y, E((m, X), (b1, "")), N(x0), N(y0), v("k"))
        ans = "%s = %s" % (Y, E((m, X), (b, "")))
        wr = ["%s = %s" % (Y, E((m, X), (b1, ""))) if b1 != b else None, "%s = %s" % (Y, E((-1 / m, X), (y0 + x0 / m, ""))),
              "%s = %s" % (Y, E((m, X), (y0 + m * x0, ""))) if y0 + m * x0 != b else None, "%s = %s" % (Y, E((-m, X), (y0 + m * x0, "")))]
        return mcq(q, ans, [w for w in wr if w and w != ans],
                   "Parallel lines have the same slope, %s. Then %s = %s(%s) + %s, so %s = %s. The equation is <b>%s</b>." % (
                       N(m), N(y0), N(m), N(x0), v("b"), v("b"), N(b), ans))
    if k == "perp":
        m = F(nz(R, -5, 5), R.choice((1, 2, 3)))
        b1 = nz(R, -9, 9)
        pm = -1 / m
        q = "Line %s is perpendicular to the line %s = %s. What is the slope of line %s?" % (v("p"), Y, E((m, X), (b1, "")), v("p"))
        return QN(q, pm, [m, -m, 1 / m, b1],
                  "Perpendicular slopes multiply to −1: flip %s and change its sign. The slope is <b>%s</b>." % (N(m), N(pm)))
    # solvey
    a, b = nz(R, -8, 8), R.choice((2, 3, 4, 5, 6))
    c = nz(R, -24, 24)
    q = "The equation %s = %s relates %s and %s. Which equation correctly gives %s in terms of %s?" % (E((a, X), (b, Y)), N(c), X, Y, Y, X)
    ans = "%s = %s" % (Y, E((F(-a, b), X), (F(c, b), "")))
    wr = ["%s = %s" % (Y, E((F(a, b), X), (F(c, b), ""))), "%s = %s" % (Y, E((-a, X), (c, ""))), "%s = %s" % (Y, E((F(-a, b), X), (c, ""))),
          "%s = %s" % (Y, E((F(-b, a), X), (F(c, a), "")))]
    return mcq(q, ans, [w for w in wr if w != ans], "Subtract %s from both sides, then divide every term by %d: <b>%s</b>." % (E((a, X)), b, ans))


def linear_two(G):
    sets = G.sets([(1, lin2)])
    body = lesson(
        "<p>A line can be written as %s = %s%s + %s (slope–intercept form) or %s%s + %s%s = %s (standard form). In standard form the slope is "
        "−%s ÷ %s, the %s-intercept is %s ÷ %s and the %s-intercept is %s ÷ %s.</p>"
        "<p>A point is on a line when its coordinates make the equation true. Parallel lines have equal slopes; perpendicular slopes are negative reciprocals.</p>" % (
            Y, v("m"), X, v("b"), v("A"), X, v("B"), Y, v("C"), v("A"), v("B"), X, v("C"), v("A"), Y, v("C"), v("B")),
        [("Slope of 3%s + 4%s = 12" % (X, Y), ["−3 ÷ 4"], "−3/4"),
         ("Line through (1, 5) and (3, 11)", ["slope = 6 ÷ 2 = 3", "5 = 3(1) + %s, %s = 2" % (v("b"), v("b"))], "%s = 3%s + 2" % (Y, X)),
         ("Perpendicular to %s = 2%s − 1" % (Y, X), ["flip 2 and change the sign"], "slope −1/2")],
        ["Reading the slope of 3x + 4y = 12 as 3 instead of −3/4.",
         "Swapping x and y when checking a point.",
         "Using the same slope for perpendicular lines."])
    return dict(short="Linear Equations in Two Variables", title="SAT Math: Linear Equations in Two Variables",
                meta="SAT Math practice: 1000 questions on lines in the xy-plane: slope, intercepts, points on a line, parallel and perpendicular lines and word problems, explained.",
                kb="Read the slope and intercepts from the equation",
                ks="y = mx + b gives the slope directly. In Ax + By = C, the slope is −A/B. A point is on a line if it makes the equation true.",
                std="Create, interpret and use linear equations in two variables and their graphs; parallel and perpendicular lines",
                body=body, sets=sets,
                faq=[("How do I find the slope of Ax + By = C quickly?", "It is −A/B. For 2x + 5y = 10, the slope is −2/5."),
                     ("What does a point on a line mean?", "Its x and y values make the equation true."),
                     ("How are perpendicular slopes related?", "They multiply to −1, so 2 and −1/2 are perpendicular slopes.")])


# ============================================================ 4. systems of two linear equations
SYS_CTX = [("A theater sold %d tickets for a total of %s. Adult tickets cost %s and student tickets cost %s. How many adult tickets were sold?", "adult tickets", "student tickets"),
           ("A farm stand sold %d pies for a total of %s. Apple pies cost %s and cherry pies cost %s. How many apple pies were sold?", "apple pies", "cherry pies"),
           ("A class bought %d notebooks for a total of %s. Spiral notebooks cost %s and bound notebooks cost %s. How many spiral notebooks were bought?", "spiral notebooks", "bound notebooks"),
           ("A coffee shop sold %d drinks for a total of %s. Large drinks cost %s and small drinks cost %s. How many large drinks were sold?", "large drinks", "small drinks")]


def sysq(R, lv):
    k = pick(R, TIER(lv, ("solve_x", "solve_y", "sum"), ("solve_x", "solve_y", "ctx", "sum"), ("ctx", "nosol", "inf", "sum", "solve_x"),
                     ("nosol", "inf", "ctx", "which", "sum")))
    x, y = nz(R, -7, 9), nz(R, -7, 9)
    a1, b1, a2, b2 = nz(R, -6, 6), nz(R, -6, 6), nz(R, -6, 6), nz(R, -6, 6)
    if a1 * b2 - a2 * b1 == 0:
        return None
    c1, c2 = a1 * x + b1 * y, a2 * x + b2 * y
    sysh = "<span class='sys'>%s = %s<br>%s = %s</span>" % (E((a1, X), (b1, Y)), N(c1), E((a2, X), (b2, Y)), N(c2))
    if k in ("solve_x", "solve_y"):
        want = X if k == "solve_x" else Y
        ans = x if k == "solve_x" else y
        other = y if k == "solve_x" else x
        q = "%s If (%s, %s) is the solution to the system of equations above, what is the value of %s?" % (sysh, X, Y, want)
        return QN(q, ans, [other, -ans, ans + other, F(c1, a1 if want == X else b1)],
                  "Eliminate one variable (multiply and add or subtract the equations), or substitute. The solution is %s = %s, %s = %s, so %s = <b>%s</b>." % (
                      X, N(x), Y, N(y), want, N(ans)))
    if k == "sum":
        a1, b1 = R.randint(2, 6), R.randint(2, 6)
        a2, b2 = b1, a1
        if a1 == b1:
            return None
        c1, c2 = a1 * x + b1 * y, a2 * x + b2 * y
        sysh = "<span class='sys'>%s = %s<br>%s = %s</span>" % (E((a1, X), (b1, Y)), N(c1), E((a2, X), (b2, Y)), N(c2))
        q = "%s Based on the system of equations above, what is the value of %s + %s?" % (sysh, X, Y)
        return QN(q, x + y, [c1 + c2, x - y, F(c1 + c2, a1), x * y],
                  "Add the two equations: %d%s + %d%s = %s. Divide by %d: %s + %s = <b>%s</b>." % (a1 + b1, X, a1 + b1, Y, N(c1 + c2), a1 + b1, X, Y, N(x + y)))
    if k == "ctx":
        t, a, b = R.choice(SYS_CTX)
        pa, pb = R.choice(((12, 8), (15, 9), (10, 6), (14, 9), (18, 11), (9, 5), (7, 4), (6, 4), (5, 3), (16, 10)))
        if "drinks" in a:
            pa, pb = R.choice(((5, 3), (6, 4), (4, 3), (7, 5)))
        na, nb = R.randint(10, 120), R.randint(10, 120)
        tot = pa * na + pb * nb
        q = t % (na + nb, money(tot), money(pa), money(pb))
        return QN(q, na, [nb, F(tot, pa + pb), F(tot - pb * (na + nb), pa) + nb if False else (na + nb) // 2, F(tot, pa)],
                  "Let %s = %s and %s = %s. Then %s + %s = %d and %d%s + %d%s = %s. Replace %s with %d − %s: %d%s + %d(%d − %s) = %s, so %d%s = %s and %s = <b>%d</b>." % (
                      v("a"), a, v("b"), b, v("a"), v("b"), na + nb, pa, v("a"), pb, v("b"), N(tot), v("b"), na + nb, v("a"), pa, v("a"), pb, na + nb, v("a"), N(tot),
                      pa - pb, v("a"), N(tot - pb * (na + nb)), v("a"), na), f=lambda z: N(z, True))
    if k == "nosol":
        a, b = nz(R, -6, 6), nz(R, -6, 6)
        m = R.choice((2, 3, 4, -2))
        c = nz(R, -15, 15)
        q = ("In the system of equations below, %s is a constant. For what value of %s does the system have no solution?"
             "<span class='sys'>%s = %s<br>%s + %s%s = %s</span>" % (v("k"), v("k"), E((a, X), (b, Y)), N(c), E((m * a, X)), v("k"), Y, N(m * c + nz(R, -9, 9))))
        return QN(q, m * b, [b, m * a, -m * b, m * c],
                  "No solution means parallel lines: the coefficients must be in the same ratio but the constants must not. The %s-coefficient was multiplied by %s, so %s = %s × %s = <b>%s</b>." % (
                      X, N(m), v("k"), N(m), N(b), N(m * b)))
    if k == "inf":
        a, b = nz(R, -6, 6), nz(R, -6, 6)
        m = R.choice((2, 3, 4, 5, -2, -3))
        c = nz(R, -15, 15)
        q = ("In the system of equations below, %s is a constant. For what value of %s does the system have infinitely many solutions?"
             "<span class='sys'>%s = %s<br>%s = %s</span>" % (v("k"), v("k"), E((a, X), (b, Y)), N(c), E((m * a, X), (m * b, Y)), v("k")))
        return QN(q, m * c, [c, m * a, m * b, c + m],
                  "Infinitely many solutions means the second equation is the first multiplied by %s, constant included: %s = %s × %s = <b>%s</b>." % (
                      N(m), v("k"), N(m), N(c), N(m * c)))
    # which: number of solutions of two lines given in slope form
    m1 = nz(R, -5, 5)
    b1 = nz(R, -9, 9)
    t = R.choice(("same", "par", "one"))
    if t == "same":
        mm = R.choice((2, 3, -2))
        l2 = "%s = %s" % (E((mm, Y)), E((mm * m1, X), (mm * b1, "")))
        ans, why = "Infinitely many", "Divide the second equation by %s: it is the same line as the first, so every point on it is a solution." % N(mm)
    elif t == "par":
        b2 = b1 + nz(R, -6, 6)
        l2 = "%s = %s" % (Y, E((m1, X), (b2, "")))
        ans, why = "Zero", "Both lines have slope %s but different %s-intercepts, so they are parallel and never meet." % (N(m1), Y)
    else:
        m2 = m1 + nz(R, -3, 3)
        if m2 == m1:
            return None
        l2 = "%s = %s" % (Y, E((m2, X), (nz(R, -9, 9), "")))
        ans, why = "Exactly one", "The slopes (%s and %s) are different, so the lines cross at exactly one point." % (N(m1), N(m2))
    q = "How many solutions does the system below have?<span class='sys'>%s = %s<br>%s</span>" % (Y, E((m1, X), (b1, "")), l2)
    return q_count(q, ans, why)


def systems(G):
    sets = G.sets([(1, sysq)])
    body = lesson(
        "<p>Solve a system by <b>elimination</b> (add or subtract the equations so one variable disappears) or by <b>substitution</b> "
        "(solve one equation for a variable and put it into the other). When the coefficients are swapped, adding the equations often gives %s + %s straight away.</p>"
        "<p>Two lines meet once (different slopes), never (parallel: same slope, different intercept) or everywhere (the same line).</p>" % (X, Y),
        [("%s + %s = 10, %s − %s = 4" % (X, Y, X, Y), ["Add: 2%s = 14" % X, "%s = 7, %s = 3" % (X, Y)], "(7, 3)"),
         ("3%s + 2%s = 19, 2%s + 3%s = 16" % (X, Y, X, Y), ["Add: 5%s + 5%s = 35" % (X, Y)], "%s + %s = 7" % (X, Y)),
         ("2%s + 3%s = 6, 4%s + %s%s = 9 has no solution" % (X, Y, X, v("k"), Y), ["The second must be twice the first on the left"], "%s = 6" % v("k"))],
        ["Adding when the variable has the same sign in both equations (subtract instead).",
         "Answering with %s when the question asks for %s." % (Y, X),
         "Making the constants match too when the question asks for no solution."])
    return dict(short="Systems of Two Linear Equations", title="SAT Math: Systems of Two Linear Equations",
                meta="SAT Math practice: 1000 questions on systems of two linear equations: elimination, substitution, word problems and no-solution or infinite-solution systems.",
                kb="Make one variable disappear",
                ks="Add or subtract the equations, or substitute. Parallel lines give no solution; the same line gives infinitely many.",
                std="Create, solve and interpret systems of two linear equations in two variables",
                body=body, sets=sets,
                faq=[("Which is faster, elimination or substitution?", "Elimination when the equations are in standard form; substitution when one variable is already alone."),
                     ("How can a system have no solution?", "When the two lines are parallel: the same slope with different intercepts."),
                     ("What if the SAT asks for x + y?", "Look for a shortcut: adding or subtracting the equations often gives x + y directly.")])


# ============================================================ 5. linear inequalities
INQ_CTX = [("A delivery van can carry at most %d pounds. The driver weighs %d pounds and each box weighs %d pounds. What is the greatest number of boxes the van can carry with the driver?", "boxes"),
           ("Kai has %s to spend at a fair. Entry costs %s and each ride costs %s. What is the greatest number of rides he can go on?", "rides"),
           ("An elevator can hold at most %d pounds. A cart on it weighs %d pounds and each crate weighs %d pounds. What is the greatest number of crates that can go on the elevator with the cart?", "crates"),
           ("A club needs at least %s for a trip. It already has %s and earns %s for each car it washes. What is the least number of cars it must wash?", "cars")]


def ineq(R, lv):
    k = pick(R, TIER(lv, ("solve", "value", "ctx"), ("solve", "flip", "ctx", "value"), ("flip", "ctx", "point", "build"), ("point", "build", "ctx", "flip", "comp")))
    if k in ("solve", "flip"):
        a = R.randint(2, 9) if k == "solve" else -R.randint(2, 9)
        b = nz(R, -15, 15)
        x = nz(R, -8, 10)
        c = a * x + b
        sym = R.choice(("&lt;", "&gt;", "≤", "≥"))
        flip = {"&lt;": "&gt;", "&gt;": "&lt;", "≤": "≥", "≥": "≤"}
        res = sym if a > 0 else flip[sym]
        q = "Which inequality is equivalent to %s %s %s?" % (E((a, X), (b, "")), sym, N(c))
        ans = "%s %s %s" % (X, res, N(x))
        wr = ["%s %s %s" % (X, flip[res], N(x)), "%s %s %s" % (X, res, N(-x)) if x else "%s %s %s" % (X, res, N(1)), "%s %s %s" % (X, res, N(F(c + b, a)))]
        return mcq(q, ans, wr, "%s %s, then divide by %s. %s <b>%s</b>." % (
            "Subtract" if b > 0 else "Add", N(abs(b)), N(a), "Dividing by a negative number reverses the sign:" if a < 0 else "The sign stays the same:", ans))
    if k == "value":
        a = R.randint(2, 7)
        b = nz(R, -10, 10)
        lim = R.randint(5, 30)
        bound = F(lim - b, a)
        cands = [int(bound) + d for d in (-2, -1, 1, 2, 3)]
        good = [c for c in cands if a * c + b < lim]
        bad = [c for c in cands if a * c + b >= lim]
        if not good or len(bad) < 3:
            return None
        g = max(good)
        return mcq("Which value of %s is a solution to %s &lt; %s?" % (X, E((a, X), (b, "")), N(lim)), N(g), [N(c) for c in bad[:3]],
                   "%s &lt; %s means %s &lt; %s. Of the choices, only <b>%s</b> is less than %s." % (E((a, X), (b, "")), N(lim), X, N(bound), N(g), N(bound)))
    if k == "ctx":
        t, unit = R.choice(INQ_CTX)
        if "van" in t or "elevator" in t:
            cap, base, w = R.choice((2000, 2500, 3000, 1800, 1500)), R.randint(150, 260), R.randint(35, 90)
            n = (cap - base) // w
            q = t % (cap, base, w)
            e = "%d + %d%s ≤ %s, so %s ≤ %s ≈ %s. The greatest whole number is <b>%d</b>." % (base, w, v("n"), N(cap), v("n"), N(F(cap - base, w)), N(F(cap - base, w), True) if F(cap - base, w).denominator in (1, 2, 4, 5) else "%.1f" % ((cap - base) / w), n)
            return QN(q, n, [n + 1, cap // w, (cap + base) // w], e)
        if "fair" in t:
            cash, entry, ride = R.choice((40, 50, 60, 75, 30)), R.choice((5, 8, 10, 12)), R.choice((3, 4, 5, 6, 7))
            n = (cash - entry) // ride
            return QN(t % (money(cash), money(entry), money(ride)), n, [n + 1, cash // ride, (cash + entry) // ride],
                      "%d + %d%s ≤ %d, so %s ≤ %s. He can go on at most <b>%d</b> rides." % (entry, ride, v("r"), cash, v("r"), N(F(cash - entry, ride), True) if (cash - entry) % ride == 0 else "%.2f" % ((cash - entry) / ride), n))
        need, have, per = R.choice((500, 800, 1200, 650)), R.randint(100, 300), R.choice((8, 10, 12, 15))
        n = -((have - need) // per)
        return QN(t % (money(need), money(have), money(per)), n, [n - 1, need // per, (need + have) // per],
                  "%d + %d%s ≥ %s, so %s ≥ %s. The least whole number is <b>%d</b>." % (have, per, v("c"), N(need), v("c"), "%.2f" % ((need - have) / per), n))
    if k == "point":
        m, b = nz(R, -4, 4), nz(R, -6, 6)
        sym = R.choice(("&gt;", "&lt;"))
        pts = [(R.randint(-5, 5), R.randint(-8, 8)) for _ in range(12)]
        good = [p for p in pts if (p[1] > m * p[0] + b if sym == "&gt;" else p[1] < m * p[0] + b)]
        bad = [p for p in pts if (p[1] < m * p[0] + b if sym == "&gt;" else p[1] > m * p[0] + b)]
        if not good or len(set(bad)) < 3:
            return None
        g = good[0]
        bad = list(dict.fromkeys(bad))
        f = lambda p: "(%s, %s)" % (N(p[0]), N(p[1]))
        return mcq("Which point (%s, %s) is a solution to the inequality %s %s %s?" % (X, Y, Y, sym, E((m, X), (b, ""))), f(g), [f(p) for p in bad[:3]],
                   "Test each point: for %s, %s(%s) + %s = %s, and %s %s %s is true. So <b>%s</b> works." % (
                       f(g), N(m), N(g[0]), P(b), N(m * g[0] + b), N(g[1]), sym, N(m * g[0] + b), f(g)))
    if k == "build":
        lo, hi = R.randint(60, 110), R.randint(120, 200)
        per = R.choice((3, 4, 5, 6))
        base = R.randint(10, 40)
        q = ("A bakery wants each batch of muffins to weigh between %d and %d ounces, inclusive. The pan weighs %d ounces and each muffin weighs %d ounces. "
             "Which inequality gives the possible numbers of muffins, %s, in a batch weighed in the pan?" % (lo, hi, base, per, v("m")))
        ans = "%d ≤ %d + %d%s ≤ %d" % (lo, base, per, v("m"), hi)
        wr = ["%d ≤ %d + %d%s ≤ %d" % (lo, per, base, v("m"), hi), "%d ≤ %d%s ≤ %d" % (lo, per, v("m"), hi), "%d + %d%s ≤ %d" % (lo, per, v("m"), hi)]
        return mcq(q, ans, wr, "The weight is %d + %d%s, and it must be at least %d and at most %d: <b>%s</b>." % (base, per, v("m"), lo, hi, ans))
    # comp: compound inequality
    a = R.randint(2, 5)
    lo, hi = sorted(R.sample(range(-10, 25), 2))
    b = nz(R, -6, 6)
    L, H = a * lo + b, a * hi + b
    q = "Which describes all solutions to %s ≤ %s ≤ %s?" % (N(L), E((a, X), (b, "")), N(H))
    ans = "%s ≤ %s ≤ %s" % (N(lo), X, N(hi))
    wr = ["%s ≤ %s ≤ %s" % (N(F(L, a)), X, N(F(H, a))), "%s ≤ %s ≤ %s" % (N(L - b), X, N(H - b)), "%s ≤ %s ≤ %s" % (N(lo - 1), X, N(hi + 1))]
    return mcq(q, ans, wr, "Subtract %s from all three parts, then divide all three by %d: <b>%s</b>." % (N(b), a, ans))


def inequalities(G):
    sets = G.sets([(1, ineq)])
    body = lesson(
        "<p>Solve an inequality like an equation, but <b>reverse the sign</b> when you multiply or divide by a negative number. "
        "In word problems, &quot;at most&quot; means ≤ and &quot;at least&quot; means ≥, and the answer is usually the greatest or least <b>whole</b> number.</p>"
        "<p>For an inequality in %s and %s, test a point: if it makes the inequality true, it is in the solution region.</p>" % (X, Y),
        [("−3%s + 4 &gt; 19" % X, ["−3%s &gt; 15" % X, "Divide by −3 and reverse"], "%s &lt; −5" % X),
         ("$50, entry $8, rides $6 each", ["8 + 6%s ≤ 50" % v("r"), "%s ≤ 7" % v("r")], "7 rides"),
         ("Is (2, 9) a solution of %s &gt; 3%s + 1?" % (Y, X), ["3(2) + 1 = 7, and 9 &gt; 7"], "yes")],
        ["Forgetting to reverse the sign after dividing by a negative.",
         "Rounding 7.6 up to 8 when the question asks for the greatest number that fits.",
         "Treating &quot;at most&quot; as &gt;."])
    return dict(short="Linear Inequalities", title="SAT Math: Linear Inequalities in One or Two Variables",
                meta="SAT Math practice: 1000 questions on linear inequalities: solving, reversing the sign, word problems with at most and at least, and points in a solution region.",
                kb="Reverse the sign when you divide by a negative",
                ks="Solve like an equation. At most means ≤, at least means ≥. In word problems give the greatest or least whole number that fits.",
                std="Create, solve and interpret linear inequalities in one or two variables and systems of linear inequalities",
                body=body, sets=sets,
                faq=[("When do I flip the inequality sign?", "Only when you multiply or divide both sides by a negative number."),
                     ("How do I check a point in a two-variable inequality?", "Put its x and y into the inequality. If the statement is true, the point is a solution."),
                     ("Why is the answer often rounded down?", "If you can afford 7.6 rides, you can only go on 7 whole rides.")])


# ============================================================ 6. equivalent expressions
def eqv(R, lv):
    k = pick(R, TIER(lv, ("combine", "expand", "distrib"), ("expand", "factor_gcf", "dos", "expo"), ("factor", "expo", "dos", "sq", "radexp"),
                     ("factor", "sq", "radexp", "ratl", "vertex", "expand")))
    if k == "combine":
        a, b, c, d = nz(R, -9, 9), nz(R, -12, 12), nz(R, -9, 9), nz(R, -12, 12)
        q = "Which expression is equivalent to (%s) %s (%s)?" % (E((a, X), (b, "")), R.choice(("+", MI)), E((c, X), (d, "")))
        plus = "+" in q.split(")")[1][:3]
        cc, dd = (c, d) if plus else (-c, -d)
        ans = E((a + cc, X), (b + dd, ""))
        wr = [E((a + cc, X), (b - dd, "")), E((a - cc, X), (b + dd, "")), E((a + cc + b + dd, X)), E((a + c, X), (b + d, ""))]
        return mcq(q, ans, [w for w in wr if w != ans], "%sCombine the %s terms and the numbers: <b>%s</b>." % (
            "" if plus else "Subtracting changes the sign of both terms in the second parentheses. ", X, ans))
    if k in ("expand", "sq"):
        a, b, c, d = R.randint(1, 5), nz(R, -9, 9), R.randint(1, 5), nz(R, -9, 9)
        if k == "sq":
            c, d = a, b
        ans = poly([a * c, a * d + b * c, b * d])
        wr = [poly([a * c, b * d]) if a * d + b * c else poly([a * c, 1, b * d]), poly([a * c, a * d - b * c, b * d]) if b * c else poly([a * c, a * d + b, b * d]),
              poly([a * c, a * d + b * c, -b * d]), poly([a + c, a * d + b * c, b * d]) if a + c != a * c else poly([a * c, a * d + b * c, b + d])]
        expr = ("(%s)²" % E((a, X), (b, ""))) if k == "sq" else "(%s)(%s)" % (E((a, X), (b, "")), E((c, X), (d, "")))
        return mcq("Which expression is equivalent to %s?" % expr, ans, [w for w in wr if w != ans],
                   "Multiply each term by each term: %s · %s, %s · %s, %s · %s, %s · %s. Then combine the middle terms: <b>%s</b>." % (
                       E((a, X)), E((c, X)), E((a, X)), P(d), P(b), E((c, X)), P(b), P(d), ans))
    if k == "distrib":
        a = nz(R, -7, 7)
        b, c = nz(R, -9, 9), nz(R, -9, 9)
        ans = E((a * b, X), (a * c, ""))
        wr = [E((a * b, X), (c, "")), E((a + b, X), (a + c, "")), E((a * b, X), (-a * c, "")), E((b, X), (a * c, ""))]
        return mcq("Which expression is equivalent to %s(%s)?" % (N(a), E((b, X), (c, ""))), ans, [w for w in wr if w != ans],
                   "Multiply %s by both terms inside the parentheses: <b>%s</b>." % (N(a), ans))
    if k == "factor_gcf":
        g = R.randint(2, 8)
        a, b = R.randint(1, 6), nz(R, -9, 9)
        if __import__("math").gcd(a, abs(b)) != 1:
            return None
        e1 = E((g * a, xp(2)), (g * b, X))
        ans = "%d%s(%s)" % (g, X, E((a, X), (b, "")))
        wr = ["%d(%s)" % (g, E((a, xp(2)), (b, X))) if False else "%d%s(%s)" % (g, X, E((a, X), (g * b, ""))), "%s(%s)" % (X, E((g * a, X), (b, ""))),
              "%d%s(%s)" % (g, X, E((a, xp(2)), (b, ""))), "%d(%s)" % (g, E((a, X), (b, "")))]
        return mcq("Which expression is equivalent to %s?" % e1, ans, wr, "The greatest common factor is %d%s. Divide each term by it: <b>%s</b>." % (g, X, ans))
    if k == "factor":
        r1, r2 = nz(R, -9, 9), nz(R, -9, 9)
        if r1 == -r2:
            return None
        ans = "(%s)(%s)" % (lin(-r1), lin(-r2))
        p = poly([1, r1 + r2, r1 * r2])
        wr = ["(%s)(%s)" % (lin(r1), lin(r2)), "(%s)(%s)" % (lin(-r1), lin(r2)), "(%s)(%s)" % (lin(r1), lin(-r2)),
              "(%s)(%s)" % (lin(-(r1 + r2)), lin(-1)) if r1 * r2 != r1 + r2 else None]
        return mcq("Which expression is equivalent to %s?" % p, ans, [w for w in wr if w and w != ans and w != "(%s)(%s)" % (lin(-r2), lin(-r1))],
                   "Find two numbers that multiply to %s and add to %s: %s and %s. So %s = <b>%s</b>." % (N(r1 * r2), N(r1 + r2), N(r1), N(r2), p, ans))
    if k == "dos":
        a, b = R.randint(1, 9), R.randint(1, 12)
        p = E((a * a, xp(2)), (-b * b, ""))
        ax = E((a, X))
        ans = "(%s + %d)(%s %s %d)" % (ax, b, ax, MI, b)
        wr = ["(%s %s %d)²" % (ax, MI, b), "(%s + %d)²" % (ax, b), "(%s + %d)(%s %s %d)" % (ax, b * b, ax, MI, 1) if b > 1 else "(%s + 1)(%s + 1)" % (ax, ax),
              "(%s %s %d)(%s %s %d)" % (ax, MI, b, ax, MI, b)]
        return mcq("Which expression is equivalent to %s?" % p, ans, [w for w in wr if w != ans],
                   "This is a difference of squares: %s² − %d² = (%s + %d)(%s − %d). So <b>%s</b>." % ("(" + ax + ")" if a > 1 else ax, b, ax, b, ax, b, ans))
    if k == "expo":
        m, n = R.randint(2, 9), R.randint(2, 9)
        t = R.choice(("mul", "div", "pow"))
        a, b = R.randint(2, 6), R.randint(2, 6)
        if t == "mul":
            q = "Which expression is equivalent to (%d%s)(%d%s)?" % (a, xp(m), b, xp(n))
            ans = "%d%s" % (a * b, xp(m + n))
            wr = ["%d%s" % (a * b, xp(m * n)), "%d%s" % (a + b, xp(m + n)), "%d%s" % (a * b, xp(m + n + 1))]
            e = "Multiply the numbers (%d × %d) and add the exponents (%d + %d): <b>%s</b>." % (a, b, m, n, ans)
        elif t == "div":
            if m <= n:
                m, n = n + 2, m
            q = "For %s ≠ 0, which expression is equivalent to %s?" % (X, fr("%d%s" % (a * b, xp(m)), "%d%s" % (b, xp(n))))
            ans = "%d%s" % (a, xp(m - n))
            wr = ["%d%s" % (a, xp(m + n)), "%d%s" % (a * b * b, xp(m - n)), "%d%s" % (a, xp(m // n if m % n == 0 and m // n != m - n else m - n + 1))]
            e = "Divide the numbers (%d ÷ %d) and subtract the exponents (%d − %d): <b>%s</b>." % (a * b, b, m, n, ans)
        else:
            q = "Which expression is equivalent to (%d%s)%s?" % (a, xp(m), "²" if n == 2 else ("³" if n == 3 else "<sup>%d</sup>" % n))
            if n > 4:
                return None
            ans = "%d%s" % (a ** n, xp(m * n))
            wr = ["%d%s" % (a * n, xp(m * n)), "%d%s" % (a ** n, xp(m + n)), "%d%s" % (a, xp(m * n))]
            e = "Raise the number to the power (%d to the power %d = %d) and multiply the exponents (%d × %d): <b>%s</b>." % (a, n, a ** n, m, n, ans)
        return mcq(q, ans, wr, e)
    if k == "radexp":
        n = R.choice((2, 3, 4, 5))
        m = R.randint(1, 7)
        if m % n == 0:
            return None
        root = "√" if n == 2 else "<sup>%d</sup>√" % n
        q = "For %s &gt; 0, which expression is equivalent to %s(%s)?" % (X, root, xp(m))
        ans = "%s<sup>%s</sup>" % (X, "%d/%d" % (m, n))
        wr = ["%s<sup>%d/%d</sup>" % (X, n, m), "%s<sup>%d</sup>" % (X, m * n), "%s<sup>%d</sup>" % (X, m - n) if m - n > 0 else "%s<sup>%d</sup>" % (X, m + n)]
        return mcq(q, ans, wr, "The %s root of %s is %s to the power (%d ÷ %d): <b>%s</b>." % (
            {2: "square", 3: "cube", 4: "fourth", 5: "fifth"}[n], xp(m), X, m, n, ans))
    if k == "ratl":
        r = nz(R, -8, 8)
        s = nz(R, -8, 8)
        if r == s:
            return None
        num = poly([1, -(r + s), r * s])
        q = "For %s ≠ %s, which expression is equivalent to %s?" % (X, N(r), fr(num, lin(r)))
        ans = lin(s)
        wr = [lin(-s), lin(r), E((1, X), (r * s, ""))]
        return mcq(q, ans, [w for w in wr if w != ans], "Factor the top: %s = (%s)(%s). Cancel (%s): <b>%s</b>." % (num, lin(r), lin(s), lin(r), ans))
    # vertex form
    h, kk = nz(R, -7, 7), nz(R, -15, 15)
    a = R.choice((1, 1, 2, 3, -1))
    p = poly([a, -2 * a * h, a * h * h + kk])
    ans = "%s(%s)² %s %s" % ("" if a == 1 else (MI if a == -1 else N(a)), lin(h), "+" if kk > 0 else MI, N(abs(kk)))
    wr = ["%s(%s)² %s %s" % ("" if a == 1 else (MI if a == -1 else N(a)), lin(-h), "+" if kk > 0 else MI, N(abs(kk))),
          "%s(%s)² %s %s" % ("" if a == 1 else (MI if a == -1 else N(a)), lin(h), "+" if a * h * h + kk > 0 else MI, N(abs(a * h * h + kk))) if a * h * h + kk != kk else None,
          "%s(%s)² %s %s" % ("" if a == 1 else (MI if a == -1 else N(a)), lin(2 * h), "+" if kk > 0 else MI, N(abs(kk)))]
    return mcq("Which expression is equivalent to %s?" % p, ans, [w for w in wr if w and w != ans],
               "Expand each choice or complete the square. %s = %s, which matches. So <b>%s</b>." % (ans, p, ans))


def equivalent_expressions(G):
    sets = G.sets([(1, eqv)])
    body = lesson(
        "<p>Two expressions are equivalent when they are equal for every value of the variable. To check a choice, <b>expand</b> it or <b>factor</b> the original. "
        "Know the patterns: (%s + %s)² = %s² + 2%s%s + %s², and %s² − %s² = (%s + %s)(%s − %s).</p>"
        "<p>Exponent rules: multiply → add exponents, divide → subtract, power of a power → multiply. A root is a fractional exponent: the cube root of %s² is %s<sup>2/3</sup>.</p>" % (
            v("a"), v("b"), v("a"), v("a"), v("b"), v("b"), v("a"), v("b"), v("a"), v("b"), v("a"), v("b"), X, X),
        [("(2%s + 3)(%s − 4)" % (X, X), ["2%s² − 8%s + 3%s − 12" % (X, X, X)], "2%s² − 5%s − 12" % (X, X)),
         ("%s² − 49" % X, ["difference of squares"], "(%s + 7)(%s − 7)" % (X, X)),
         ("(3%s⁴)²" % X, ["3² = 9, 4 × 2 = 8"], "9%s⁸" % X)],
        ["Writing (x + 3)² as x² + 9 (the middle term is missing).",
         "Subtracting only the first term of a bracket that is being subtracted.",
         "Adding exponents in a power of a power instead of multiplying them."])
    return dict(short="Equivalent Expressions", title="SAT Math: Equivalent Expressions",
                meta="SAT Math practice: 1000 questions on equivalent expressions: expanding, factoring, difference of squares, exponent rules, rational exponents and vertex form.",
                kb="Expand or factor until both sides match",
                ks="Multiply every term by every term, look for common factors and special patterns, and use the exponent rules.",
                std="Make strategic use of algebraic structure to rewrite polynomial, rational, radical and exponential expressions",
                body=body, sets=sets,
                faq=[("What is the fastest way to check equivalent expressions?", "Expand the choices, or put a simple number such as x = 2 into the original and each choice."),
                     ("Do I need to know rational exponents?", "Yes. x to the power m/n is the n-th root of x to the power m."),
                     ("What is vertex form?", "a(x − h)² + k. It shows the vertex (h, k) of a parabola.")])


# ============================================================ 7. nonlinear equations in one variable and systems
def nonlin(R, lv):
    k = pick(R, TIER(lv, ("fact", "sqrt_eq", "abs"), ("fact", "sum_sol", "disc", "sqrt_eq", "abs"), ("disc", "sum_sol", "sys", "ratl", "fact"),
                     ("sys", "disc_k", "ratl", "sum_sol", "sqrt_eq", "prod")))
    if k == "fact":
        r1, r2 = R.sample(range(-9, 10), 2)
        a = R.choice((1, 1, 2)) if lv > 0.3 else 1
        p = poly([a, -a * (r1 + r2), a * r1 * r2])
        pos = max(r1, r2)
        if pos <= 0:
            return None
        q = "What is the positive solution to %s = 0?" % p
        return QN(q, pos, [-pos, -min(r1, r2), r1 * r2 if r1 * r2 > 0 else r1 + r2], "Factor: %s(%s)(%s) = 0, so %s = %s or %s = %s. The positive solution is <b>%s</b>." % (
            N(a) if a != 1 else "", lin(r1), lin(r2), X, N(r1), X, N(r2), N(pos)))
    if k == "sum_sol":
        a = R.choice((1, 2, 3, 4))
        b, c = nz(R, -20, 20), nz(R, -30, 30)
        if b * b - 4 * a * c <= 0:
            return None
        q = "What is the sum of the solutions to %s = 0?" % poly([a, b, c])
        return QN(q, F(-b, a), [F(b, a), F(c, a), F(-c, a), -b], "For %s%s² + %s%s + %s = 0, the solutions add up to −%s ÷ %s = <b>%s</b>." % (
            v("a"), X, v("b"), X, v("c"), v("b"), v("a"), N(F(-b, a))))
    if k == "prod":
        a = R.choice((1, 2, 3, 5))
        b, c = nz(R, -20, 20), nz(R, -30, 30)
        if b * b - 4 * a * c <= 0:
            return None
        q = "The equation %s = 0 has two real solutions. What is their product?" % poly([a, b, c])
        return QN(q, F(c, a), [F(-c, a), F(-b, a), F(b, a), c], "The solutions of %s%s² + %s%s + %s = 0 multiply to %s ÷ %s = <b>%s</b>." % (
            v("a"), X, v("b"), X, v("c"), v("c"), v("a"), N(F(c, a))))
    if k == "disc":
        a, b, c = R.choice((1, 2, 3)), nz(R, -12, 12), nz(R, -15, 15)
        d = b * b - 4 * a * c
        ans = "Exactly two" if d > 0 else ("Exactly one" if d == 0 else "Zero")
        return q_count("How many distinct real solutions does %s = 0 have?" % poly([a, b, c]), ans,
                       "The discriminant is %s² − 4(%s)(%s) = %s. %s" % (P(b), N(a), N(c), N(d),
                                                                    "It is positive, so there are two." if d > 0 else ("It is 0, so there is one." if d == 0 else "It is negative, so there are none.")))
    if k == "disc_k":
        b = R.choice((2, 4, 6, 8, 10, 12))
        c = F(b * b, 4)
        q = "In the equation %s + %s = 0, %s is a constant. For what value of %s does the equation have exactly one real solution?" % (
            poly([1, b, 0]).replace(" + 0", ""), v("c"), v("c"), v("c"))
        q = "In the equation %s² + %d%s + %s = 0, %s is a constant. For what value of %s does the equation have exactly one real solution?" % (X, b, X, v("c"), v("c"), v("c"))
        return QN(q, c, [b, b * b, F(b, 2), -c], "One solution means the discriminant is 0: %d² − 4%s = 0, so %s = %d ÷ 4 = <b>%s</b>." % (b, v("c"), v("c"), b * b, N(c)))
    if k == "sqrt_eq":
        a = R.randint(1, 9)
        x = R.randint(0, 40)
        val = x + a
        r = R.randint(2, 9)
        c = r * r - a
        q = "What is the solution to √(%s) = %d?" % (E((1, X), (a, "")), r)
        return QN(q, c, [r - a, r * r + a, 2 * r - a, r * r], "Square both sides: %s = %d. So %s = <b>%s</b>. (Check: √%d = %d.)" % (E((1, X), (a, "")), r * r, X, N(c), r * r, r))
    if k == "abs":
        a = nz(R, -9, 9)
        b = R.randint(2, 15)
        s1, s2 = a + b, a - b
        q = "What is the sum of the solutions to |%s| = %d?" % (lin(a), b)
        return QN(q, s1 + s2, [s1, s2, 2 * b, b], "Either %s = %d or %s = −%d, so %s = %s or %s = %s. Their sum is <b>%s</b>." % (
            lin(a), b, lin(a), b, X, N(s1), X, N(s2), N(s1 + s2)))
    if k == "ratl":
        a = R.randint(2, 9)
        x = R.randint(1, 12)
        b = R.randint(1, 9)
        c = F(a, x + b)
        if c.denominator > 10:
            return None
        q = "What is the solution to %s = %s?" % (fr(a, E((1, X), (b, ""))), N(c))
        return QN(q, x, [F(a, c) + b, a - b, F(1, c)], "Multiply both sides by (%s): %d = %s(%s). So %s = %s and %s = <b>%d</b>." % (
            E((1, X), (b, "")), a, N(c), E((1, X), (b, "")), E((1, X), (b, "")), N(F(a, c)), X, x))
    # sys: line and parabola
    r1, r2 = R.sample(range(-6, 7), 2)
    m = r1 + r2
    bb = -r1 * r2
    q = ("The graphs of %s = %s² and %s = %s intersect at the points (%s, %s). What is the sum of the %s-coordinates of these points?" % (
        Y, X, Y, E((m, X), (bb, "")), X + "<sub>1</sub>", Y + "<sub>1</sub>" + ") and (" + X + "<sub>2</sub>, " + Y + "<sub>2</sub>", X))
    if m == 0 and bb == 0:
        return None
    return QN(q, m, [-m, bb, r1 * r2, m + bb], "Set %s² = %s, so %s = 0. The solutions add to <b>%s</b> (they are %s and %s)." % (
        X, E((m, X), (bb, "")), poly([1, -m, -bb]), N(m), N(r1), N(r2)))


def nonlinear_equations(G):
    sets = G.sets([(1, nonlin)])
    body = lesson(
        "<p>For a quadratic, set it equal to 0 and <b>factor</b> (or use the quadratic formula). The <b>discriminant</b> %s² − 4%s%s tells you how many real solutions there are: "
        "positive → two, zero → one, negative → none. The solutions of %s%s² + %s%s + %s = 0 add to −%s/%s and multiply to %s/%s.</p>"
        "<p>For square roots, square both sides and check the answer. For |%s| = %s, solve %s = %s and %s = −%s. For a line and a parabola, set the expressions equal.</p>" % (
            v("b"), v("a"), v("c"), v("a"), X, v("b"), X, v("c"), v("b"), v("a"), v("c"), v("a"), v("A"), v("b"), v("A"), v("b"), v("A"), v("b")),
        [("%s² − 5%s − 14 = 0" % (X, X), ["(%s − 7)(%s + 2) = 0" % (X, X)], "%s = 7 or −2" % X),
         ("%s² + 6%s + 10 = 0" % (X, X), ["36 − 40 = −4"], "no real solution"),
         ("√(%s + 3) = 5" % X, ["%s + 3 = 25" % X], "%s = 22" % X)],
        ["Forgetting the negative solution of |x − 2| = 5.",
         "Using +b/a instead of −b/a for the sum of the solutions.",
         "Not setting the quadratic equal to 0 before factoring."])
    return dict(short="Nonlinear Equations and Systems", title="SAT Math: Nonlinear Equations in One Variable and Systems",
                meta="SAT Math practice: 1000 questions on quadratic, square-root, absolute-value and rational equations, the discriminant and line-parabola systems.",
                kb="Set it to zero, then factor",
                ks="The discriminant counts the real solutions. Sum of solutions = −b/a, product = c/a. Square both sides for roots and check.",
                std="Solve quadratic, radical, absolute value and rational equations in one variable and systems of linear and nonlinear equations",
                body=body, sets=sets,
                faq=[("Do I need the quadratic formula?", "Sometimes. Factoring is faster, but the formula and the discriminant help when the numbers do not factor."),
                     ("What is the discriminant?", "b² − 4ac. It tells you if a quadratic has two, one or no real solutions."),
                     ("How do I solve a line and parabola system?", "Set the two expressions for y equal, move everything to one side and solve the quadratic.")])


# ============================================================ 8. nonlinear functions
GROW = [("The function %s models the population of a town %s years after 2010.", "P", "t", "population"),
        ("The function %s models the value, in dollars, of a savings account %s years after it was opened.", "V", "t", "value"),
        ("The function %s models the number of bacteria in a sample %s hours after an experiment began.", "B", "h", "number of bacteria"),
        ("The function %s models the number of users of an app %s months after it was launched.", "U", "m", "number of users")]
DECAY = [("The function %s models the value, in dollars, of a car %s years after it was bought.", "C", "t", "value"),
         ("The function %s models the amount, in milligrams, of a medicine in a patient's body %s hours after a dose.", "M", "h", "amount of medicine"),
         ("The function %s models the temperature difference, in degrees, between a cup of tea and the room %s minutes after it was poured.", "T", "m", "temperature difference")]


def nlf(R, lv):
    k = pick(R, TIER(lv, ("evalq", "expeval", "yint"), ("evalq", "growth", "vertex", "zeros"), ("growth", "decay", "vertex", "shift", "minval"),
                     ("shift", "decay", "comp", "growth", "zeros", "minval")))
    f = v("f")
    if k == "evalq":
        a, b, c = nz(R, -4, 4), nz(R, -9, 9), nz(R, -12, 12)
        x0 = nz(R, -5, 5)
        val = a * x0 * x0 + b * x0 + c
        return QN("The function %s is defined by %s(%s) = %s. What is the value of %s(%s)?" % (f, f, X, poly([a, b, c]), f, N(x0)), val,
                  [a * (-x0) ** 2 * -1 + b * x0 + c, a * 2 * x0 + b * x0 + c, (a * x0) ** 2 + b * x0 + c],
                  "%s(%s)² + %s(%s) + %s = %s + %s + %s = <b>%s</b>. Square %s before multiplying by %s." % (
                      N(a), P(x0), N(b), P(x0), P(c), N(a * x0 * x0), P(b * x0), P(c), N(val), P(x0), N(a)))
    if k == "expeval":
        a, b = R.randint(2, 9), R.choice((2, 3, 4, 5))
        n = R.randint(0, 4)
        return QN("The function %s is defined by %s(%s) = %d(%d)<sup>%s</sup>. What is the value of %s(%d)?" % (f, f, X, a, b, X, f, n), a * b ** n,
                  [(a * b) ** n, a * b * n, a + b ** n, a * b ** (n + 1)],
                  "%d × %d<sup>%d</sup> = %d × %d = <b>%s</b>. Find the power first, then multiply." % (a, b, n, a, b ** n, N(a * b ** n)))
    if k == "yint":
        a, b, c = nz(R, -5, 5), nz(R, -9, 9), nz(R, -15, 15)
        return mcq("What is the %s-intercept of the graph of %s = %s in the %s%s-plane?" % (Y, Y, poly([a, b, c]), X, Y), "(0, %s)" % N(c),
                   ["(%s, 0)" % N(c), "(0, %s)" % N(a), "(0, %s)" % N(b)], "At the %s-intercept, %s = 0, so %s = %s. The point is <b>(0, %s)</b>." % (Y, X, Y, N(c), N(c)))
    if k in ("growth", "decay"):
        t, fn, var, what = R.choice(GROW if k == "growth" else DECAY)
        a = R.choice((1200, 2500, 800, 15000, 4000, 650, 30000, 500)) if k == "growth" else R.choice(
            {"C": (24000, 18000, 32000, 15000), "M": (400, 250, 500, 200), "T": (60, 80, 70, 50)}[fn])
        if fn == "V":
            a = R.choice((500, 1000, 2000, 5000))
        p = R.choice((2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25))
        base = F(100 + p, 100) if k == "growth" else F(100 - p, 100)
        model = "%s(%s) = %s(%s)<sup>%s</sup>" % (v(fn), v(var), N(a), N(base, True), v(var))
        if R.random() < 0.5:
            q = (t % (model, v(var))) + " Which statement best describes how the %s changes?" % what
            ans = "It %s by %d%% each %s" % ("increases" if k == "growth" else "decreases", p, {"t": "year", "h": "hour", "m": "minute" if "tea" in t else "month"}[var])
            unitw = ans.split()[-1]
            wr = ["It %s by %d%% each %s" % ("decreases" if k == "growth" else "increases", p, unitw),
                  "It %s by %s each %s" % ("increases" if k == "growth" else "decreases", N(p), unitw),
                  "It %s by %s%% each %s" % ("increases" if k == "growth" else "decreases", N(100 + p if k == "growth" else 100 - p), unitw)]
            return mcq(q, ans, wr, "The base %s = %s, so each %s the %s is multiplied by %s: a <b>%d%% %s</b>." % (
                N(base, True), "1 + 0.%02d" % p if k == "growth" else "1 − 0.%02d" % p, unitw, what, N(base, True), p, "increase" if k == "growth" else "decrease"))
        q = (t % (model, v(var))) + " What is the best interpretation of %s in this context?" % N(a)
        ans = "The %s when %s = 0" % (what, v(var))
        wr = ["The %s after one %s" % (what, "unit of time"), "The change in the %s each %s" % (what, "unit of time"), "The greatest possible %s" % what if k == "growth" else "The least possible %s" % what]
        return mcq(q, ans, wr, "In %s, the number in front is the starting value, when %s = 0: <b>%s</b>." % (model, v(var), ans.lower()))
    if k == "vertex":
        a = R.choice((1, 2, 3, -1, -2))
        h, kk = nz(R, -8, 8), nz(R, -12, 12)
        p = poly([a, -2 * a * h, a * h * h + kk])
        f2 = lambda p_: "(%s, %s)" % (N(p_[0]), N(p_[1]))
        return mcq("What are the coordinates of the vertex of the graph of %s = %s?" % (Y, p), f2((h, kk)),
                   [f2((-h, kk)), f2((h, a * h * h + kk)) if a * h * h else f2((h, kk + 1)), f2((kk, h)) if kk != h else f2((-h, -kk))],
                   "The %s-coordinate of the vertex is −%s ÷ (2%s) = %s. Then %s = %s. The vertex is <b>%s</b>." % (
                       X, v("b"), v("a"), N(h), Y, N(kk), f2((h, kk))))
    if k == "zeros":
        r1, r2 = R.sample(range(-9, 10), 2)
        a = R.choice((1, 2, -1))
        f2 = "%s(%s) = %s(%s)(%s)" % (f, X, "" if a == 1 else (MI if a == -1 else N(a)), lin(r1), lin(r2))
        ans = "%s and %s" % (N(min(r1, r2)), N(max(r1, r2)))
        wr = ["%s and %s" % (N(-max(r1, r2)), N(-min(r1, r2))), "%s and %s" % (N(min(r1, r2)), N(-max(r1, r2))) if r1 * r2 else "%s and 1" % N(r1 or r2),
              "%s only" % N(r1 * r2) if r1 * r2 else "%s only" % N(r1 + r2), "%s and %s" % (N(a * r1 * r2), N(r1 + r2))]
        return mcq("The function %s is defined by %s. What are the %s-intercepts of the graph? (Give the %s-values.)" % (f, f2, X, X), ans, [w for w in wr if w != ans],
                   "%s(%s) = 0 when %s = 0 or %s = 0, so %s = <b>%s</b>." % (f, X, lin(r1), lin(r2), X, ans))
    if k == "minval":
        h, kk = nz(R, -8, 8), nz(R, -15, 15)
        a = R.choice((1, 2, 3, 4))
        return QN("What is the minimum value of the function %s(%s) = %s(%s)² %s %s?" % (f, X, "" if a == 1 else N(a), lin(h), "+" if kk > 0 else MI, N(abs(kk))), kk,
                  [h, -h, a * kk, kk + a], "A squared term is never negative, so the least value is when %s = %s: %s(%s) = <b>%s</b>." % (X, N(h), f, N(h), N(kk)))
    if k == "shift":
        g = v("g")
        hh, kk = nz(R, -6, 6), nz(R, -9, 9)
        a, b = nz(R, -4, 4), nz(R, -6, 6)
        x0 = nz(R, -4, 4)
        q = ("The function %s is defined by %s(%s) = %s. The function %s is defined by %s(%s) = %s(%s) %s %s. What is the value of %s(%s)?" % (
            f, f, X, poly([1, a, b]), g, g, X, f, lin(hh), "+" if kk > 0 else MI, N(abs(kk)), g, N(x0)))
        inner = x0 - hh
        val = inner * inner + a * inner + b + kk
        return QN(q, val, [(x0 + hh) ** 2 + a * (x0 + hh) + b + kk, x0 * x0 + a * x0 + b + kk, inner * inner + a * inner + b - kk],
                  "%s(%s) = %s(%s) %s %s = %s(%s) %s %s. %s(%s) = %s, so %s(%s) = <b>%s</b>." % (
                      g, N(x0), f, N(x0) + (" − " + N(hh) if hh > 0 else " + " + N(-hh)), "+" if kk > 0 else MI, N(abs(kk)), f, N(inner), "+" if kk > 0 else MI, N(abs(kk)),
                      f, N(inner), N(inner * inner + a * inner + b), g, N(x0), N(val)))
    # comp
    g = v("g")
    a, b = nz(R, -5, 5), nz(R, -9, 9)
    c = R.choice((1, 2, 3))
    x0 = nz(R, -4, 4)
    inner = a * x0 + b
    val = c * inner * inner
    return QN("If %s(%s) = %s and %s(%s) = %s, what is the value of %s(%s(%s))?" % (f, X, E((c, xp(2))), g, X, E((a, X), (b, "")), f, g, N(x0)), val,
              [a * c * x0 * x0 + b, c * x0 * x0, (c * x0 * x0) * a + b], "First %s(%s) = %s. Then %s(%s) = %s(%s)² = <b>%s</b>." % (
                  g, N(x0), N(inner), f, N(inner), N(c) if c > 1 else "", P(inner), N(val)))


def nonlinear_functions(G):
    sets = G.sets([(1, nlf)])
    body = lesson(
        "<p><b>Quadratic</b> functions make parabolas. The vertex of %s = %s%s² + %s%s + %s is at %s = −%s/(2%s); in vertex form %s(%s − %s)² + %s the vertex is (%s, %s) "
        "and %s is the minimum (or maximum) value. In factored form the %s-intercepts can be read off.</p>"
        "<p><b>Exponential</b> functions %s·%s<sup>%s</sup> start at %s and are multiplied by %s each step: a base of 1.05 means 5%% growth, 0.92 means 8%% decay.</p>" % (
            Y, v("a"), X, v("b"), X, v("c"), X, v("b"), v("a"), v("a"), X, v("h"), v("k"), v("h"), v("k"), v("k"), X, v("a"), v("b"), X, v("a"), v("b")),
        [("Vertex of %s = (%s − 3)² + 4" % (Y, X), ["read (h, k)"], "(3, 4)"),
         ("%s(%s) = 500(0.85)<sup>%s</sup>" % (v("V"), v("t"), v("t")), ["0.85 = 1 − 0.15"], "15% decrease each year"),
         ("%s(%s) = %s² and %s(%s) = %s + 1. Find %s(%s(2))." % (v("f"), X, X, v("g"), X, X, v("f"), v("g")), ["%s(2) = 3" % v("g")], "9")],
        ["Reading the vertex of (x − 3)² + 4 as (−3, 4).",
         "Calling 1.05 a 105% increase (it is 5%).",
         "Working out f(g(x)) in the wrong order."])
    return dict(short="Nonlinear Functions", title="SAT Math: Nonlinear Functions (Quadratic and Exponential)",
                meta="SAT Math practice: 1000 questions on quadratic and exponential functions: evaluating, vertex, zeros, growth and decay models, shifts and composition.",
                kb="Read the vertex, the zeros and the growth rate",
                ks="Vertex form shows the minimum or maximum. Factored form shows the x-intercepts. In a·b^x, a is the start and b is the factor each step.",
                std="Interpret and use quadratic, exponential and other nonlinear functions and their graphs, including transformations and composition",
                body=body, sets=sets,
                faq=[("How do I tell growth from decay?", "In a·b^x the function grows if b is greater than 1 and decays if b is between 0 and 1."),
                     ("What is the percent change for 0.94^t?", "A 6% decrease each time period, because 0.94 = 1 − 0.06."),
                     ("How do I find the vertex quickly?", "Use x = −b/(2a), then put that x into the function to find y.")])


UNITS = [("linear-equations-in-one-variable", 1, linear_equations, ALG, "Linear equations in one variable"),
         ("linear-functions", 2, linear_functions, ALG, "Linear functions"),
         ("linear-equations-in-two-variables", 3, linear_two, ALG, "Linear equations in two variables"),
         ("systems-of-two-linear-equations", 4, systems, ALG, "Systems of two linear equations in two variables"),
         ("linear-inequalities", 5, inequalities, ALG, "Linear inequalities in one or two variables"),
         ("equivalent-expressions", 6, equivalent_expressions, ADV, "Equivalent expressions"),
         ("nonlinear-equations-and-systems", 7, nonlinear_equations, ADV, "Nonlinear equations in one variable and systems of equations in two variables"),
         ("nonlinear-functions", 8, nonlinear_functions, ADV, "Nonlinear functions")]
