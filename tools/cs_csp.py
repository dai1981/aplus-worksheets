# -*- coding: utf-8 -*-
"""AP Computer Science Principles: question generators in the exam reference sheet pseudocode, and fact tables.
Generators: fn(R) -> item or None. Lists in AP CSP pseudocode start at index 1."""
import math
import itertools
from cs_common import it, nq, sq
from ws_common import svg_wrap, text, line, GREEN, INK, FILL
import cs_gen as G

NB = "\u00a0"
IND = NB * 4


def code(lines):
    return "<span class='code'>" + "<br>".join(lines) + "</span>"


def show(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


# ------------------------------------------------------------ robot (MOVE_FORWARD, ROTATE_LEFT, ROTATE_RIGHT)
def robot_code(prog, use_repeat):
    out = []
    for c in prog:
        if c == "TR":
            out.append("ROTATE_RIGHT()")
        elif c == "TL":
            out.append("ROTATE_LEFT()")
        elif use_repeat and c > 1:
            out += ["REPEAT %d TIMES" % c, "{", IND + "MOVE_FORWARD()", "}"]
        else:
            out += ["MOVE_FORWARD()"] * c
    return code(out)


def robot(R, W=5, H=5):
    for _ in range(80):
        p = (R.randrange(W), R.randrange(H))
        f = R.choice("UDLR")
        prog = [R.randint(1, 3)]
        for _ in range(R.randint(1, 2)):
            prog += [R.choice(["TR", "TL"]), R.randint(1, 3)]
        e = G.walk_rel(p, f, prog, W, H)
        if e and e != p:
            break
    else:
        return None
    cand = set()
    sw = {"TR": "TL", "TL": "TR"}
    for i, c in enumerate(prog):
        alts = [prog[:i] + [sw[c]] + prog[i + 1:]] if c in sw else [prog[:i] + [c + 1] + prog[i + 1:], prog[:i] + [max(1, c - 1)] + prog[i + 1:]]
        for a in alts:
            q = G.walk_rel(p, f, a, W, H)
            if q and q != e and q != p:
                cand.add(q)
    if len(cand) < 3:
        return None
    wrong = R.sample(sorted(cand), 3)
    cells = [e] + wrong
    R.shuffle(cells)
    mk = {c: "ABCD"[i] for i, c in enumerate(cells)}
    q = ("<div class='qfig'>%s</div>The robot is in the square with the triangle pointing the way it faces. It runs this code:%s"
         "Where is the robot after the code runs?" % (G.grid_svg(W, H, p, f, None, mk), robot_code(prog, R.random() < 0.5)))
    return it(q, "Square " + mk[e], ["Square " + mk[c] for c in wrong],
              "ROTATE_LEFT() and ROTATE_RIGHT() only turn the robot; each MOVE_FORWARD() moves it one square. It ends in square %s." % mk[e])


def robot_count(R, W=5, H=5):
    """how many times does MOVE_FORWARD (or ROTATE_RIGHT) run?"""
    n = R.randint(2, 6)
    k = R.randint(2, 5)
    m = R.randint(1, 2)
    lines = ["REPEAT %d TIMES" % n, "{", IND + "REPEAT %d TIMES" % k, IND + "{"] + [IND * 2 + "MOVE_FORWARD()"] * m + [IND + "}", IND + "ROTATE_RIGHT()", "}"]
    if R.random() < 0.3:
        return nq(code(lines) + "How many times is ROTATE_RIGHT() called when this code runs?", n, [n * k, k, n + 1], "",
                  "ROTATE_RIGHT() is inside the outer loop only, so it runs %d times." % n)
    return nq(code(lines) + "How many times is MOVE_FORWARD() called when this code runs?", n * k * m, [n + k, n * k * m + n, n * m, k * m], "",
              "The inner loop runs %d times for each of the %d outer repeats%s: %d × %d%s = %d." % (k, n, ", with %d calls each time" % m if m > 1 else "", n, k, " × %d" % m if m > 1 else "", n * k * m))


# ------------------------------------------------------------ lists (index from 1)
def list_ops(R):
    xs = [R.randint(1, 20) for _ in range(R.randint(3, 5))]
    name = R.choice(["nums", "aList", "scores", "data"])
    lines = ["%s ← %s" % (name, show(xs))]
    a = list(xs)
    z = list(xs)            # what you get if you count from 0
    k2 = list(xs)           # what you get if you forget the last step
    steps = R.randint(2, 3)
    for s in range(steps):
        k2 = list(a)
        op = R.choice(["APPEND", "INSERT", "REMOVE", "SET"])
        v = R.randint(1, 30)
        if op == "APPEND":
            lines.append("APPEND(%s, %d)" % (name, v))
            a.append(v)
            z.append(v)
        elif op == "INSERT":
            i = R.randint(1, len(a))
            lines.append("INSERT(%s, %d, %d)" % (name, i, v))
            a.insert(i - 1, v)
            z.insert(min(i, len(z)), v)
        elif op == "REMOVE":
            if len(a) < 3:
                return None
            i = R.randint(1, len(a) - 1)
            lines.append("REMOVE(%s, %d)" % (name, i))
            a.pop(i - 1)
            if i < len(z):
                z.pop(i)
        else:
            i = R.randint(1, len(a) - 1)
            lines.append("%s[%d] ← %d" % (name, i, v))
            a[i - 1] = v
            if i < len(z):
                z[i] = v
    kind = R.randrange(3)
    if kind == 0:
        lines.append("DISPLAY(%s)" % name)
        w = [show(z), show(k2), show(list(reversed(a)))]
        return sq(code(lines) + "What is displayed?", show(a), w,
                  "In AP pseudocode the first element is at index 1. INSERT(list, i, v) puts v at index i and moves the rest along; REMOVE(list, i) deletes the element at i. The list ends as %s." % show(a))
    if kind == 1:
        lines.append("DISPLAY(LENGTH(%s))" % name)
        return nq(code(lines) + "What is displayed?", len(a), [len(a) + 1, len(a) - 1, len(xs)], "",
                  "Count the elements after every step: the list ends as %s, so LENGTH is %d." % (show(a), len(a)))
    i = R.randint(1, len(a))
    lines.append("DISPLAY(%s[%d])" % (name, i))
    w = [a[i - 2] if i >= 2 else None, a[i] if i < len(a) else None, z[i - 1] if i - 1 < len(z) else None, xs[i - 1] if i - 1 < len(xs) else None]
    return nq(code(lines) + "What is displayed?", a[i - 1], [x for x in w if x is not None and x != a[i - 1]], "",
              "The list ends as %s. Counting from 1, element %d is %d." % (show(a), i, a[i - 1]))


def list_loop(R):
    """FOR EACH with a condition"""
    xs = [R.randint(1, 20) for _ in range(R.randint(4, 6))]
    t = R.randint(5, 15)
    kind = R.randrange(3)
    if kind == 0:
        lines = ["count ← 0", "FOR EACH item IN myList", "{", IND + "IF (item > %d)" % t, IND + "{", IND * 2 + "count ← count + 1", IND + "}", "}", "DISPLAY(count)"]
        a = sum(1 for x in xs if x > t)
        return nq("myList ← %s" % show(xs) + code(lines) + "What is displayed?", a, [sum(1 for x in xs if x >= t), len(xs) - a, len(xs)], "",
                  "Count the elements greater than %d: %s." % (t, ", ".join(str(x) for x in xs if x > t) or "none"))
    if kind == 1:
        lines = ["total ← 0", "FOR EACH item IN myList", "{", IND + "IF (item MOD 2 = 0)", IND + "{", IND * 2 + "total ← total + item", IND + "}", "}", "DISPLAY(total)"]
        a = sum(x for x in xs if x % 2 == 0)
        return nq("myList ← %s" % show(xs) + code(lines) + "What is displayed?", a, [sum(x for x in xs if x % 2), sum(xs), sum(1 for x in xs if x % 2 == 0)], "",
                  "Add only the even elements (MOD 2 = 0): %s." % (" + ".join(str(x) for x in xs if x % 2 == 0) or "none, so 0"))
    lines = ["max ← myList[1]", "FOR EACH item IN myList", "{", IND + "IF (item > max)", IND + "{", IND * 2 + "max ← item", IND + "}", "}", "DISPLAY(max)"]
    return nq("myList ← %s" % show(xs) + code(lines) + "What is displayed?", max(xs), [min(xs), xs[0], xs[-1]], "",
              "The code keeps the biggest value seen so far, so it displays the maximum, %d." % max(xs))


# ------------------------------------------------------------ random values and simulations
def random_q(R):
    kind = R.randrange(4)
    a = R.randint(0, 5)
    b = a + R.randint(3, 12)
    if kind == 0:
        n = b - a + 1
        return nq("x ← RANDOM(%d, %d)<br>How many different values could x have?" % (a, b), n, [n - 1, n + 1, b], "",
                  "RANDOM(a, b) gives a whole number from a to b, including both ends: %d − %d + 1 = %d values." % (b, a, n))
    if kind == 1:
        k = R.randint(2, 3)
        lo, hi = k * 1, k * 6
        q = "DISPLAY(%s)" % " + ".join(["RANDOM(1, 6)"] * k)
        if R.random() < 0.5:
            return nq(code([q]) + "What is the largest value that could be displayed?", hi, [6, hi - 1, hi + 1], "",
                      "Each RANDOM(1, 6) can be 6, so the largest total is %d × 6 = %d." % (k, hi))
        return nq(code([q]) + "What is the smallest value that could be displayed?", lo, [0, 1 if lo != 1 else 2, k + 1], "",
                  "Each RANDOM(1, 6) is at least 1, so the smallest total is %d." % lo)
    if kind == 2:
        n = R.choice([4, 5, 10, 20])
        k = R.randint(1, n - 1)
        p = 100 * k // n
        if 100 * k % n:
            return None
        lines = ["IF (RANDOM(1, %d) ≤ %d)" % (n, k), "{", IND + "DISPLAY(\"rain\")", "}", "ELSE", "{", IND + "DISPLAY(\"sun\")", "}"]
        return sq(code(lines) + "What is the probability that “rain” is displayed?", "%d%%" % p,
                  ["%d%%" % (100 * (k - 1) // n), "%d%%" % (100 - p), "%d%%" % (100 * (k + 1) // n)],
                  "%d of the %d equally likely values (1 to %d) are ≤ %d, so the chance is %d/%d = %d%%." % (k, n, n, k, k, n, p))
    m = R.randint(2, 5)
    lo, hi = a * m, b * m
    v = R.choice([x for x in range(lo, hi + 1) if x % m])
    good = R.sample([x for x in range(lo, hi + 1, m)], 3)
    return sq(code(["DISPLAY(RANDOM(%d, %d) * %d)" % (a, b, m)]) + "Which value could NOT be displayed?", str(v), [str(x) for x in good],
              "The result is a whole number from %d to %d multiplied by %d, so it is always a multiple of %d. %d is not." % (a, b, m, m, v))


# ------------------------------------------------------------ algorithmic efficiency
def search_count(R):
    n = R.choice([R.randint(10, 99), R.randint(100, 999), R.randint(1000, 9999), R.randint(10000, 99999), R.choice([7, 15, 31, 63, 127, 255, 1023, 4095])])
    kind = R.randrange(2)
    lg = int(math.floor(math.log2(n))) + 1
    if kind == 0:
        return nq("A sorted list has %s elements. What is the greatest number of elements a <b>binary search</b> examines to find a value (or find that it is not there)?" % "{:,}".format(n),
                  lg, [n, n // 2, lg + 2, lg - 2], "",
                  "Each step halves the part of the list that is left, so it takes at most %d steps (2<sup>%d</sup> = %s is the first power of 2 above %s)." % (lg, lg, "{:,}".format(2 ** lg), "{:,}".format(n)))
    return nq("A list has %s elements in no particular order. In the worst case, how many elements does a <b>linear search</b> examine?" % "{:,}".format(n),
              n, [lg, n // 2, n - 1], "",
              "A linear search may have to check every element, so the worst case is all %s." % "{:,}".format(n))


def steps_growth(R):
    rows = [("n", "polynomial (reasonable)"), ("n²", "polynomial (reasonable)"), ("5n + 3", "polynomial (reasonable)"), ("n³", "polynomial (reasonable)"),
            ("log n", "reasonable"), ("2<sup>n</sup>", "exponential (unreasonable)"), ("n!", "factorial (unreasonable)"), ("3<sup>n</sup>", "exponential (unreasonable)"),
            ("100n", "polynomial (reasonable)"), ("n² + n", "polynomial (reasonable)"), ("n⁴", "polynomial (reasonable)"), ("2n", "polynomial (reasonable)"),
            ("10<sup>n</sup>", "exponential (unreasonable)"), ("2<sup>n</sup> + n", "exponential (unreasonable)"), ("n · 2<sup>n</sup>", "exponential (unreasonable)")]
    f, kind = R.choice(rows)
    if "unreasonable" in kind:
        return sq("An algorithm takes about <b>%s</b> steps for an input of size n. Does it run in a reasonable amount of time?" % f,
                  "No: it grows too fast, so it is unreasonable", ["Yes: it is polynomial", "Yes: every algorithm is reasonable", "It depends only on the computer's speed"],
                  "%s grows %s, so even a small increase in n makes it far slower." % (f, "exponentially" if "exponential" in kind else "factorially"))
    return sq("An algorithm takes about <b>%s</b> steps for an input of size n. Does it run in a reasonable amount of time?" % f,
              "Yes: its steps grow no faster than a polynomial", ["No: it is exponential", "No: only constant-time algorithms are reasonable", "It cannot be decided"],
              "%s is polynomial (or slower-growing), which counts as reasonable time." % f)


# ------------------------------------------------------------ parallel computing
def speedup(R):
    for _ in range(40):
        ts = [R.choice([10, 15, 20, 25, 30, 40, 45, 50, 60]) for _ in range(R.randint(3, 5))]
        p = 2
        best = min(max(sum(t for t, s in zip(ts, sides) if s == 0), sum(t for t, s in zip(ts, sides) if s == 1))
                   for sides in itertools.product([0, 1], repeat=len(ts)))
        seq = sum(ts)
        if best < seq:
            break
    else:
        return None
    lst = ", ".join("%d" % t for t in ts)
    pre = "A program has %d independent tasks that take %s seconds. " % (len(ts), lst)
    kind = R.randrange(3)
    if kind == 0:
        return nq(pre + "How long does it take on <b>one</b> processor (sequential computing)?", seq, [max(ts), best, seq // 2], " seconds",
                  "Sequentially the tasks run one after another: %s = %d seconds." % (" + ".join(str(t) for t in ts), seq))
    if kind == 1:
        return nq(pre + "Two processors run tasks at the same time. What is the shortest time to finish all the tasks?", best,
                  [seq // 2 if seq // 2 != best else seq // 2 + 5, max(ts), seq], " seconds",
                  "Split the tasks between the two processors as evenly as possible; the busier processor needs %d seconds. Parallel time is set by the slowest processor." % best)
    if seq % best and (10 * seq) % best:
        return None
    s = seq / best
    sp = ("%g" % s)
    return sq(pre + "Two processors finish all the tasks in %d seconds at best. What is the speedup?" % best, sp,
              ["%g" % round(best / seq, 2), "2", "%d" % (seq - best)],
              "Speedup = sequential time ÷ parallel time = %d ÷ %d = %s." % (seq, best, sp))


# ------------------------------------------------------------ fault tolerance
POS = [(70, 30), (190, 30), (250, 110), (190, 190), (70, 190), (10, 110)]


def _connected(n, edges, a, b, cut=()):
    adj = {i: set() for i in range(n)}
    for e in edges:
        if e in cut:
            continue
        x, y = e
        adj[x].add(y)
        adj[y].add(x)
    seen, st = {a}, [a]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return b in seen


def _net_svg(n, edges):
    b = []
    for x, y in edges:
        b.append(line(POS[x][0] + 20, POS[x][1] + 20, POS[y][0] + 20, POS[y][1] + 20, col=INK, w=2.5))
    for i in range(n):
        cx, cy = POS[i][0] + 20, POS[i][1] + 20
        b.append("<circle cx='%d' cy='%d' r='17' fill='%s' stroke='%s' stroke-width='2'/>" % (cx, cy, FILL, GREEN))
        b.append(text(cx, cy + 6, "ABCDEF"[i], 17, col=GREEN))
    return svg_wrap(310, 250, "".join(b), "network of devices A to F")


def fault(R):
    n = 6
    for _ in range(60):
        ring = [(i, (i + 1) % n) for i in range(n)]
        extra = [e for e in itertools.combinations(range(n), 2) if e not in ring and (e[1], e[0]) not in ring and abs(e[0] - e[1]) != n - 1]
        edges = sorted(set((min(a, b), max(a, b)) for a, b in ring + R.sample(extra, R.randint(0, 3))))
        if R.random() < 0.3:
            edges.remove(R.choice(edges))
        a, b = R.sample(range(n), 2)
        if not _connected(n, edges, a, b):
            continue
        k = None
        for r in range(1, 4):
            if any(not _connected(n, edges, a, b, set(c)) for c in itertools.combinations(edges, r)):
                k = r
                break
        if k:
            break
    else:
        return None
    L = "ABCDEF"
    fig = "<div class='qfig'>%s</div>" % _net_svg(n, edges)
    if R.random() < 0.55:
        return nq(fig + "Each line is a connection between two devices. What is the smallest number of connections that must fail before device %s can no longer send data to device %s?" % (L[a], L[b]),
                  k, [k + 1, k - 1 if k > 1 else 3, len([e for e in edges if a in e])], "",
                  "Find the fewest connections whose removal leaves no path from %s to %s. Here %d %s enough; with fewer, another path is always left. Extra paths make a network fault-tolerant." % (L[a], L[b], k, "is" if k == 1 else "are"))
    paths = []

    def dfs(x, seen):
        if x == b:
            paths.append(1)
            return
        for e in edges:
            if x in e:
                y = e[1] if e[0] == x else e[0]
                if y not in seen:
                    dfs(y, seen | {y})
    dfs(a, {a})
    np_ = len(paths)
    if np_ < 2 or np_ > 9:
        return None
    return nq(fig + "How many different paths without repeated devices are there from %s to %s?" % (L[a], L[b]), np_, [np_ + 1, np_ - 1, np_ + 2], "",
              "List every route from %s to %s that never visits a device twice: there are %d. More paths mean more redundancy." % (L[a], L[b], np_))


# ------------------------------------------------------------ binary and overflow
def bits_values(R):
    kind = R.randrange(3)
    n = R.randint(3, 10)
    if kind == 0:
        return nq("How many different values can be represented with <b>%d bits</b>?" % n, 2 ** n, [2 * n, 2 ** n - 1, n * n], "",
                  "Each extra bit doubles the number of patterns: 2<sup>%d</sup> = %d." % (n, 2 ** n))
    if kind == 1:
        return nq("A program stores whole numbers in <b>%d bits</b> (no negative numbers). What is the largest number it can store?" % n, 2 ** n - 1, [2 ** n, 2 ** (n - 1), 2 * n], "",
                  "%d bits can make 2<sup>%d</sup> = %d patterns, from 0 up to %d. A bigger result causes an overflow error." % (n, n, 2 ** n, 2 ** n - 1))
    m = R.randint(20, 1000)
    k = m.bit_length()
    return nq("A school wants to give each of its %d students a different binary ID number. What is the fewest bits each ID needs?" % m, k, [k + 1, k - 1, m // 8], "",
              "2<sup>%d</sup> = %d is not enough, but 2<sup>%d</sup> = %d is, so %d bits are needed." % (k - 1, 2 ** (k - 1), k, 2 ** k, k))


def overflow(R):
    n = R.choice([3, 4, 5, 6, 8])
    mx = 2 ** n - 1
    a = R.randint(mx // 2, mx)
    b = R.randint(1, mx)
    s = a + b
    if R.random() < 0.5 or s <= mx:
        b = R.randint(1, mx - a) if a < mx else 0
        if b == 0:
            return None
        s = a + b
        return sq("A computer stores whole numbers using %d bits. It calculates %d + %d. What happens?" % (n, a, b), "It stores the answer %d correctly" % s,
                  ["An overflow error happens", "A round-off error happens", "It stores %d" % (s - 2 ** n if s >= 2 ** n else s + 1)],
                  "%d bits can store 0 to %d, and %d fits." % (n, mx, s))
    return sq("A computer stores whole numbers using %d bits. It calculates %d + %d. What happens?" % (n, a, b), "An overflow error happens",
              ["It stores the answer %d correctly" % s, "A round-off error happens", "A syntax error happens"],
              "%d bits can only store 0 to %d, so %d is too big: overflow." % (n, mx, s))


# ------------------------------------------------------------ errors in code
ERR_EX = [("DISPLAY(total / 0)", "a run-time error", "dividing by zero can only fail while the program runs"),
          ("x ← (3 + 4", "a syntax error", "a closing bracket is missing"),
          ("REPEAT UNTIL (count = 10)<br>{<br>" + IND + "DISPLAY(count)<br>}  (count never changes)", "a logic error", "the loop never ends, so the program does not do what was intended"),
          ("avg ← a + b / 2  (meant to average a and b)", "a logic error", "it divides only b by 2; it should be (a + b) / 2"),
          ("IF (age > 18)  (18-year-olds should be allowed)", "a logic error", "it should be age ≥ 18"),
          ("DISPLAY(myList[7])  (myList has 4 elements)", "a run-time error", "the index is outside the list"),
          ("PROCEDURE double(n)<br>{<br>" + IND + "RETURN(n * 2)<br>  (no closing brace)", "a syntax error", "a brace is missing"),
          ("total ← total + price  (the loop should add every price, but total is reset to 0 inside the loop)", "a logic error", "the running total is lost each time round"),
          ("DISPALY(score)", "a syntax error", "DISPLAY is misspelled"),
          ("x ← 2147483647 + 1  (on a system that stores whole numbers in 32 bits)", "an overflow error", "the result is too big for the number of bits"),
          ("DISPLAY(0.1 + 0.2)  (shows 0.30000000000000004)", "a round-off error", "0.1 and 0.2 cannot be stored exactly in binary")]


def err_kind(R):
    if R.random() < 0.6:
        v = R.choice(["total", "score", "count", "sum", "points", "price", "speed", "age"])
        n = R.randint(2, 9)
        kind = R.randrange(5)
        if kind == 0:
            c, k, why = "%s ← %d<br>DISPLAY(%s / (%s − %d))" % (v, n, v, v, n), "a run-time error", "%s − %d is 0, and dividing by zero fails while the program runs" % (v, n)
        elif kind == 1:
            xs = [R.randint(1, 9) for _ in range(R.randint(2, 5))]
            i = len(xs) + R.randint(1, 3)
            c, k, why = "myList ← %s<br>DISPLAY(myList[%d])" % (show(xs), i), "a run-time error", "the list has only %d elements, so index %d does not exist" % (len(xs), i)
        elif kind == 2:
            c, k, why = "%s ← (%d + %d" % (v, n, n + 1), "a syntax error", "a closing bracket is missing"
        elif kind == 3:
            c, k, why = "IF (%s > %d)  (it should include %d)" % (v, n * 10, n * 10), "a logic error", "it should be %s ≥ %d" % (v, n * 10)
        else:
            c, k, why = ("%s ← 1<br>REPEAT UNTIL (%s = %d)<br>{<br>" + IND + "%s ← %s + 2<br>}") % (v, v, n * 2, v, v), "a logic error", "%s goes 1, 3, 5, … and is never %d, so the loop never ends" % (v, n * 2)
    else:
        c, k, why = R.choice(ERR_EX)
    w = [x for x in ["a syntax error", "a logic error", "a run-time error", "an overflow error", "a round-off error"] if x != k]
    return sq("What kind of error is this?<span class='code'>%s</span>" % c, k, R.sample(w, 3), "%s: %s." % (k[0].upper() + k[1:], why))


# ------------------------------------------------------------ fact tables
DEV = [("iterative development", "refines and revises a program through repeated cycles of feedback, testing and reflection"),
       ("incremental development", "breaks a problem into smaller pieces and makes sure each piece works before adding it to the whole"),
       ("program documentation", "a written description of how a program, code segment or procedure works"),
       ("a comment", "documentation written in the code that is ignored when the program runs"),
       ("pair programming", "two programmers work at one computer: one writes the code while the other reviews it"),
       ("program requirements", "describe how a program should behave and what a user should be able to do"),
       ("a user interface", "the inputs and outputs that let a user interact with a program"),
       ("an event", "an action, such as a key press or a mouse click, that makes some code run"),
       ("a prototype", "an early version of a program built to test ideas and get feedback"),
       ("a code segment", "a collection of program statements that is part of a program")]
DEV_TF = (["Collaboration that includes diverse perspectives helps avoid bias in a program.", "Iterative development uses feedback, testing and reflection to improve a program.",
           "Documentation helps others understand and maintain a program.", "A program's inputs can come from the user, from sensors or from other programs.",
           "Events such as mouse clicks can trigger code in an event-driven program.", "Investigating what users need is part of designing a program.",
           "Comments are ignored when the program runs.", "Programs are often developed in small, testable pieces."],
          [("Documentation is only useful after a program is finished.", "Documenting while you develop helps the whole team."),
           ("Working alone always produces better programs than working in a team.", "Collaboration brings different skills and perspectives."),
           ("A program's purpose and its function are always the same thing.", "The purpose is the problem it solves; the function is how it behaves when it runs."),
           ("Comments change how a program runs.", "Comments are ignored when the program runs."),
           ("Incremental development means writing the whole program before testing anything.", "Each piece is tested before it is added."),
           ("Using code written by someone else never needs acknowledgment.", "You should credit the code and its author.")])
ERRS = [("a syntax error", "the rules of the programming language are not followed"), ("a logic error", "the program runs but behaves incorrectly"),
        ("a run-time error", "a mistake that only shows up while the program is running"), ("an overflow error", "a number is too large for the fixed number of bits"),
        ("a round-off error", "a decimal is stored only approximately because of a limited number of bits")]
DEBUG = (["Test cases should include values at the limits of what the program accepts.", "Adding DISPLAY statements is a way to find where a program goes wrong.",
          "Hand tracing means following the code step by step with paper and pencil.", "Visualizations and debuggers can help find errors.",
          "A program can run without crashing and still contain a logic error.", "Testing with many different inputs makes errors more likely to be found."],
         [("If a program runs, it has no errors.", "It may still contain logic errors."), ("Testing one input is enough to show a program is correct.", "Use many inputs, including edge cases."),
          ("Syntax errors are found only after the program has been used for a long time.", "They stop the program from running at all, so they are found quickly."),
          ("Overflow errors happen when a program divides by zero.", "Dividing by zero is a run-time error; overflow is a number too big for its bits.")])

DATA = [("a bit", "a binary digit, 0 or 1"), ("a byte", "8 bits"), ("analog data", "values that change smoothly and continuously, such as the pitch of a sound"),
        ("sampling", "measuring an analog signal at regular intervals so it can be stored digitally"),
        ("abstraction", "reducing complexity by focusing on the main idea and hiding details"),
        ("an overflow error", "the result of a calculation is too big for the number of bits used"),
        ("a round-off error", "a real number is stored only approximately because of a limited number of bits"),
        ("binary", "the base-2 number system, which uses only the digits 0 and 1"),
        ("decimal", "the base-10 number system, which uses the digits 0 to 9")]
DATA_TF = (["The same sequence of bits can represent different kinds of data, such as a number or a color.", "Adding one bit doubles the number of values that can be represented.",
            "Digital data is an approximation of analog data.", "Some languages store whole numbers with a fixed number of bits, which limits their range.",
            "In binary, each place is worth twice the place to its right.", "Real numbers stored in a computer can have round-off errors."],
           [("A bit can hold any digit from 0 to 9.", "A bit is only 0 or 1."), ("Analog data can be stored exactly in a computer.", "It is sampled, so the digital copy is an approximation."),
            ("Adding one bit adds just one more value that can be represented.", "It doubles the number of values."),
            ("Overflow errors only happen with decimals.", "They happen when a value needs more bits than are available."),
            ("8 bits can represent 8 different values.", "8 bits can represent 2<sup>8</sup> = 256 values.")])
COMP_CSP = {"lossy compression": ["permanently removes some data", "is often used for photos, music and video", "can make files much smaller",
                                   "cannot rebuild the original file exactly", "is used by most video streaming services", "can lower the quality of a photo"],
            "lossless compression": ["lets the original data be rebuilt exactly", "is needed when the data must be exact, such as text or code",
                                     "uses methods such as run-length encoding", "usually gives a smaller reduction in size", "is used for ZIP files",
                                     "is the right choice for medical scans that must keep every detail"]}
COMP_TF = (["Lossless compression lets the original data be restored exactly.", "Images with large areas of one color compress well with run-length encoding.",
            "Streaming video usually uses lossy compression.", "A ZIP file uses lossless compression.", "Lossy compression usually makes files smaller than lossless compression.",
            "Choosing lossy compression trades some quality for a smaller size.", "Run-length encoding is a lossless method.",
            "Smaller files can be sent across a network more quickly."],
           [("Lossy compression keeps every bit of the original.", "Lossy compression removes data for good."),
            ("A bank should compress its account records with lossy compression.", "Account data must be exact, so lossless is needed."),
            ("Compression always makes files bigger.", "It makes them smaller."),
            ("Lossless compression always reduces a file to half its size.", "How much it shrinks depends on the data."),
            ("Lossy compression is best for a program's code.", "Code must be exact, so lossless is used."),
            ("Run-length encoding works best when no value is ever repeated.", "It saves space only when there are runs of repeated values.")])
INFO = [("metadata", "data about data, such as the date and place a photo was taken"),
        ("data cleaning", "making data uniform without changing its meaning, such as fixing different spellings of the same city"),
        ("filtering", "keeping only the data that meet a condition"),
        ("a correlation", "a relationship between two variables that does not prove one causes the other"),
        ("a biased data set", "data that do not fairly represent the whole group being studied"),
        ("a data visualization", "a chart, graph or map that helps people see trends in data"),
        ("a trend", "a pattern in data, such as a value going up over time"),
        ("scalability", "how well a process still works when the amount of data grows")]
INFO_TF = (["Metadata can be changed without changing the data it describes.", "Cleaning data makes it more consistent and easier to process.",
            "A correlation in data does not prove that one thing causes another.", "Large data sets may need many computers working together to process them.",
            "Data that are incomplete or biased can lead to wrong conclusions.", "Combining data from different sources can reveal new information."],
           [("If two variables are correlated, one must cause the other.", "Correlation does not prove causation."),
            ("Collecting more data always removes bias.", "If the way the data are collected is biased, more of it stays biased."),
            ("Metadata is the main content of a file, such as the pixels of a photo.", "Metadata is data about the data."),
            ("Cleaning data means deleting all the data you do not agree with.", "Cleaning makes data uniform without changing its meaning.")])

PROC = [("a procedure", "a named group of programming instructions that may have parameters and return values"),
        ("a parameter", "an input variable of a procedure"), ("an argument", "the value passed to a parameter when a procedure is called"),
        ("RETURN", "ends the procedure and sends a value back to where it was called"),
        ("procedural abstraction", "using a procedure by knowing what it does, without needing to know how it does it"),
        ("a software library", "a collection of procedures that can be used to create new programs"),
        ("an API", "describes how the procedures in a library behave and can be used"),
        ("modularity", "dividing a program into separate parts, such as procedures"),
        ("data abstraction", "giving a collection of data a name, such as a list, without the details of how it is stored")]
PROC_TF = (["Procedures with parameters can be reused for different values.", "Procedural abstraction lets you change how a procedure works without changing the code that calls it.",
            "A library and its API let programmers use code without writing it themselves.", "RETURN sends a value back to the place the procedure was called.",
            "Using a list instead of many separate variables is a form of data abstraction."],
           [("A procedure can only be called once.", "A procedure can be called as many times as needed."),
            ("You must read every line of a library before you can use it.", "The API tells you what each procedure does."),
            ("Code after RETURN in the same procedure still runs.", "RETURN ends the procedure straight away."),
            ("Parameters and arguments mean exactly the same thing.", "A parameter is the variable in the definition; an argument is the value passed in.")])

ALG = [("an algorithm", "a finite set of instructions that accomplish a specific task", "a"),
       ("sequencing", "running steps in the order they are written", "a"), ("selection", "choosing which part of an algorithm runs based on a condition", "a"),
       ("iteration", "repeating part of an algorithm a set number of times or until a condition is met", "a"),
       ("a linear search", "checks each element of a list in order until the value is found", "s"),
       ("a binary search", "starts at the middle of a sorted list and removes half of the remaining data each step", "s"),
       ("a reasonable time algorithm", "has a number of steps that grows no faster than a polynomial of the input size", "t"),
       ("an unreasonable time algorithm", "has a number of steps that grows exponentially or factorially with the input size", "t"),
       ("a heuristic", "an approach that finds a good enough answer when finding the best one would take too long", "t"),
       ("a decision problem", "a problem with a yes or no answer", "p"), ("an optimization problem", "a problem that asks for the best answer among many", "p"),
       ("an undecidable problem", "a problem for which no algorithm can always give a correct yes or no answer", "p")]
ALG_TF = (["Binary search only works on sorted data.", "Some problems cannot be solved in a reasonable amount of time, so heuristics are used.",
           "The halting problem is an example of an undecidable problem.", "Different algorithms can be written to solve the same problem.",
           "Binary search is usually more efficient than linear search on large sorted lists.", "Efficiency can be measured by the number of steps an algorithm takes as the input grows."],
          [("Binary search works on any list.", "The list must be sorted."),
           ("An undecidable problem can be solved by a faster computer.", "No algorithm can decide it for every input, however fast the computer."),
           ("A heuristic always finds the best possible answer.", "It finds an answer that is good enough."),
           ("Linear search is always faster than binary search.", "On large sorted lists binary search takes far fewer steps."),
           ("An algorithm that takes 2<sup>n</sup> steps runs in reasonable time.", "Exponential time is unreasonable.")])

SIM = [("a simulation", "an abstraction of a more complex object or event that is used to make predictions"),
       ("an assumption", "something a simulation treats as true to keep the model simple"),
       ("a variable in a model", "a quantity, such as the number of cars, that the simulation changes and tracks"),
       ("a trial", "one run of a simulation"),
       ("a random number generator", "produces values that cannot be predicted, used to model chance in a simulation"),
       ("a model", "a simplified representation of something real, keeping only the details that matter"),
       ("a bias in a simulation", "an error caused by details that were left out or assumptions that were wrong")]
SIM_TF = (["Simulations can test ideas that would be too dangerous, slow or expensive to test in real life.", "Simulations leave out some details, which can make results less accurate.",
           "RANDOM(a, b) can be used to model chance events such as rolling a die.", "Running a simulation many times gives a better picture of likely results.",
           "A simulation can be changed and run again much more easily than a real experiment."],
          [("A simulation always gives exactly the same result as the real world.", "It is an abstraction, so results can differ."),
           ("Simulations must include every detail of the real world.", "They keep only the details that matter."),
           ("RANDOM(1, 6) can display 0.", "It gives a whole number from 1 to 6."),
           ("A simulation that uses random numbers can only be run once.", "It can be run many times, giving different results.")])

NET = [("a computer network", "a group of connected computing devices that can send and receive data"),
       ("a path", "a sequence of directly connected devices from the sender to the receiver"),
       ("routing", "finding a path from the sender to the receiver"),
       ("bandwidth", "the maximum amount of data that can be sent in a fixed amount of time, usually in bits per second"),
       ("a protocol", "an agreed set of rules that say how data is sent"),
       ("IP (Internet Protocol)", "gives each device an address and is used to route packets"),
       ("TCP", "splits data into packets, puts them back in order and asks for missing packets again"),
       ("UDP", "sends packets quickly without checking that every packet arrives"),
       ("HTTP", "the protocol used to request and send web pages"),
       ("DNS", "translates domain names into IP addresses"),
       ("a packet", "a chunk of data with metadata such as the address it is going to"),
       ("the World Wide Web", "a system of linked pages, programs and files that uses the internet")]
NET_TF = (["Packets can arrive at the destination in a different order from the one they were sent in.", "The internet uses open protocols, so any device can connect if it follows them.",
           "The World Wide Web runs on the internet but is not the same thing as the internet.", "Routing on the internet is dynamic: paths are not fixed in advance.",
           "Bandwidth is measured in bits per second.", "IP addresses are used to send packets to the right device."],
          [("The internet and the World Wide Web are the same thing.", "The web is one service that runs on the internet."),
           ("All packets in a message must take the same path.", "Packets can take different paths."),
           ("The internet is owned and controlled by one company.", "It is made of many networks that agree on open protocols."),
           ("UDP checks that every packet arrives.", "That is TCP; UDP is faster but does not check."),
           ("DNS sends web pages to your browser.", "DNS turns domain names into IP addresses; HTTP sends web pages.")])
FAULT = [("fault tolerance", "a system's ability to keep working when some of its parts fail"),
         ("redundancy", "including extra components so that a system keeps working if one fails"),
         ("a single point of failure", "a part whose failure stops the whole system working"),
         ("scalability", "the ability of a system to grow to meet new demands")]
FAULT_TF = (["Having more than one path between devices makes a network more fault-tolerant.", "The internet was designed so it keeps working when some connections fail.",
             "Redundancy costs more but makes a system more reliable.", "If a router fails, packets can often be sent along another path."],
            [("Adding redundant connections makes a network less reliable.", "Extra paths let data get through when one fails."),
             ("If any one connection on the internet fails, the whole internet stops.", "Data is routed around the failure."),
             ("A network with one path between every pair of devices is fault-tolerant.", "Any failed connection on that path cuts the devices off.")])
PAR = [("sequential computing", "operations are carried out in order, one at a time"),
       ("parallel computing", "a program is split into smaller operations, some of which run at the same time"),
       ("distributed computing", "a program runs on several computers that work together"),
       ("speedup", "the time to finish a task sequentially divided by the time to finish it in parallel")]
PAR_TF = (["Parallel computing can be limited by the parts of a program that must run in order.", "Distributed computing lets problems be solved that are too big for one computer.",
           "Adding more processors does not always make a program faster.", "Speedup compares sequential time with parallel time."],
          [("Doubling the processors always halves the running time.", "Some tasks must still wait for others."),
           ("Parallel computing runs every operation one after another.", "That describes sequential computing."),
           ("Distributed computing only uses one computer.", "It uses many computers working together.")])

EFFECT = {"a beneficial effect": ["video calls that let families keep in touch across the world", "online learning for students who cannot get to school",
                                  "apps that help doctors find disease earlier", "maps that help people find the fastest route",
                                  "crowdfunding that helps small projects get started"],
          "a harmful effect": ["spending too much time on screens", "online harassment and cyberbullying", "fake news spreading quickly on social media",
                               "jobs lost to automation", "e-waste from old devices"]}
IMPACT = [("the digital divide", "differing access to computing devices and the internet, based on factors such as income, location or education"),
          ("computing bias", "unfair results from computing systems, often because of biased data or design"),
          ("crowdsourcing", "getting information or input from a large number of people over the internet"),
          ("citizen science", "scientific research in which ordinary people help collect or analyze data"),
          ("an unintended consequence", "an effect of a technology that its creators did not plan or expect"),
          ("machine learning", "a way of finding patterns in data so a program can make predictions")]
IMPACT_TF = (["An innovation can be useful for one group of people and harmful for another.", "Bias in training data can lead to biased results from a machine learning program.",
              "The digital divide can be affected by income, location and education.", "Crowdsourcing lets many people contribute to solving a problem.",
              "Programmers should test their programs with users from different groups to reduce bias.", "Some effects of a new technology are not known until it is widely used."],
             [("Computing innovations only ever have beneficial effects.", "Most innovations have both beneficial and harmful effects."),
              ("Computers cannot be biased because they only follow instructions.", "They can repeat the bias in their data or design."),
              ("The digital divide is only about which phone brand people own.", "It is about access to devices and the internet."),
              ("Citizen science must only be done by professional scientists.", "It relies on members of the public.")])
LEGAL = [("intellectual property", "work that is the result of someone's creativity, such as music, writing or software"),
         ("copyright", "the legal right that protects a creator's work from being copied without permission"),
         ("a Creative Commons license", "lets creators choose how others may use and share their work"),
         ("open source software", "software whose code is freely available and can be changed and shared"),
         ("open access", "research that anyone can read online without paying"),
         ("plagiarism", "using someone else's work without giving them credit"),
         ("a software license", "the rules for how a piece of software may be used and shared")]
LEGAL_TF = (["Material created by someone else should be credited when you use it.", "Open source code can be studied, changed and shared.",
             "A Creative Commons license can allow reuse as long as the creator is credited.", "Using copyrighted material without permission can be illegal.",
             "Digital content is easy to copy, which makes protecting intellectual property harder."],
            [("Anything found online is free to use without credit.", "Most online material is protected by copyright."),
             ("Open source software must always be bought.", "Open source code is freely available."),
             ("Giving credit means you never need permission.", "Some uses still need the creator's permission."),
             ("Open access research can only be read by paying members.", "Open access research is free to read.")])
SAFE = [("PII (personally identifiable information)", "information about a person that identifies them, such as a Social Security number"),
        ("multifactor authentication", "requires at least two kinds of evidence, such as a password and a code sent to a phone"),
        ("encryption", "encoding data so that only authorized people can read it"),
        ("symmetric key encryption", "uses the same key to encrypt and decrypt"),
        ("public key encryption", "uses a public key to encrypt and a matching private key to decrypt"),
        ("a certificate authority", "issues digital certificates that confirm who owns an encryption key"),
        ("a computer virus", "malicious code that attaches to a program and spreads when that program runs"),
        ("malware", "software written to damage a computer or take control of it"),
        ("phishing", "tricking someone into giving personal information, often with a fake email or website"),
        ("keylogging", "recording every key a user presses to steal passwords and other information"),
        ("a rogue access point", "a wireless access point that lets an attacker see network traffic")]
SAFE_TF = (["Multifactor authentication makes a stolen password less useful.", "In public key encryption, only the private key can decrypt the message.",
            "Data you share online can be used to build a picture of your life.", "Keeping software up to date fixes known security holes.",
            "Strong passwords are long and hard to guess.", "Cookies can be used to track which websites you visit."],
           [("Public key encryption uses the same key to encrypt and decrypt.", "That is symmetric encryption."),
            ("Phishing emails always contain spelling mistakes, so they are easy to spot.", "Many look exactly like real messages."),
            ("Once data is deleted from a website, no copy can exist anywhere.", "Copies may already have been made or shared."),
            ("A virus can only spread through USB drives.", "It can spread through downloads, email attachments and more."),
            ("Using public Wi-Fi is always completely safe.", "A rogue access point can see traffic on public Wi-Fi.")])


# ------------------------------------------------------------ more statements (each true-or-false set needs a large pool)
DEV_TF[0].extend(["A program can be developed by a team in which each person works on a different part.", "Asking users for feedback is part of iterative development.",
                  "Programs should credit code that was written by someone else."])
DEV_TF[1].extend([("A program can only take input from a keyboard.", "Input can also come from sensors, files and other programs."),
                  ("Iterative development ends after the first version is written.", "It keeps improving the program through repeated cycles.")])
DEBUG[0].extend(["A test case gives an input and the output the program should produce.", "Fixing one bug and testing again is better than changing many things at once.",
                 "Logic errors can be found by comparing the actual output with the expected output.", "An empty list is a useful test case for a list algorithm."])
DEBUG[1].extend([("A logic error stops the program from running at all.", "That is a syntax error; a logic error gives wrong results."),
                 ("Hand tracing is only for programs with no loops.", "Loops can be traced too, one repeat at a time.")])
COMP_TF[1].extend([("Compressed data can never be sent over the internet.", "Compression makes data quicker to send.")])
INFO_TF[0].extend(["A filter can keep only the rows of a data set that meet a condition.", "Visualizations such as charts can make trends easier to see.",
                   "Data collected from only one group may not represent everyone.", "Metadata can help find and organize data."])
INFO_TF[1].extend([("A chart can never be misleading.", "Charts can mislead, for example with a stretched axis."),
                   ("Data cleaning changes what the data means.", "Cleaning keeps the meaning but makes the format uniform.")])
PROC_TF[0].extend(["A procedure can call another procedure.", "Procedures make a program easier to test, because each one can be tested on its own.",
                   "The same procedure can return different values for different arguments.", "A procedure does not have to return a value."])
PROC_TF[1].extend([("Procedures make programs longer and harder to read.", "They remove repeated code and give parts clear names."),
                   ("Changing how a procedure works always means changing every place it is called.", "If what it does stays the same, the calls do not change.")])
ALG_TF[0].extend(["A linear search works on unsorted lists.", "Every algorithm can be written using sequencing, selection and iteration.",
                  "A heuristic can be useful for finding a route through many cities."])
ALG_TF[1].extend([("Sorting a list is never needed before a binary search.", "Binary search needs the list to be sorted.")])
SIM_TF[0].extend(["Weather forecasts are made with computer simulations.", "Simulations can model events that would take years, such as the spread of a forest.",
                  "Changing the assumptions of a simulation can change its results.", "A simulation of rolling a die can use RANDOM(1, 6)."])
SIM_TF[1].extend([("Simulations cannot use random numbers.", "Random numbers are often used to model chance.")])
NET_TF[0].extend(["TCP asks for missing packets to be sent again.", "A router forwards packets toward their destination."])
FAULT_TF[0].extend(["A network with redundant paths can still deliver data when one router fails.", "Fault tolerance usually needs extra hardware.",
                    "Data can be sent along a longer path if the shortest one is broken.", "Cloud services copy data to several places so it is not lost."])
FAULT_TF[1].extend([("Fault tolerance means that no part of a system ever fails.", "Parts do fail; the system keeps working anyway."),
                    ("Redundancy is free.", "Extra paths and devices cost money."), ("Packets that cannot use one path are always lost.", "They can be routed another way.")])
PAR.extend([("a processor", "the part of a computer that carries out instructions"), ("the parallel portion", "the part of a program whose tasks can run at the same time"),
            ("the sequential portion", "the part of a program whose steps must run one after another")])
PAR_TF[0].extend(["The time a parallel solution takes depends on the slowest processor.", "Splitting work evenly between processors gives a shorter parallel time.",
                  "Distributed computing can use the computers of volunteers around the world.", "Sequential time is the sum of the times of all the tasks.",
                  "A speedup of 2 means the parallel solution is twice as fast."])
PAR_TF[1].extend([("Speedup is the parallel time divided by the sequential time.", "Speedup is sequential time ÷ parallel time."),
                  ("A task can always be split between two processors.", "Some tasks cannot be split."),
                  ("Parallel computing makes every program finish instantly.", "It can only run independent tasks at the same time.")])
EFFECT["a beneficial effect"].extend(["translation apps that help travelers talk to local people", "online banking that saves people a trip to the bank",
                                      "smart thermostats that cut energy use"])
EFFECT["a harmful effect"].extend(["personal data leaked in a security breach", "facial recognition that makes more mistakes for some groups",
                                   "games designed to keep players spending money"])
IMPACT_TF[0].extend(["People in rural areas may have slower internet access than people in cities.", "Crowdfunding lets many people each give a small amount of money to a project.",
                     "Technology can widen the digital divide if only some people can afford it."])
IMPACT_TF[1].extend([("Bias in computing can only come from the programmer's intentions.", "It often comes from biased data, even when nobody intended it."),
                     ("Everyone in the United States has fast internet at home.", "Many households still lack fast access.")])
LEGAL_TF[0].extend(["Copyright protects a work as soon as it is created.", "Plagiarism means presenting someone else's work as your own.",
                    "Open access makes research available to people who cannot pay for journals.", "Some Creative Commons licenses do not allow commercial use."])
LEGAL_TF[1].extend([("Changing a few words of someone's essay makes it your own work.", "That is still plagiarism without credit."),
                    ("Software licenses only apply to paid software.", "Free software also comes with a license.")])
SAFE_TF[0].extend(["A certificate authority helps you trust that a website's key really belongs to it.", "Phishing messages often try to make you act quickly.",
                   "A virus can spread to other computers when infected files are shared."])
