# -*- coding: utf-8 -*-
"""
Code tracing, searching and sorting, and logic gate questions. fn(R, d, ...) -> item or None.
  d: code dialect "py" | "erl" | "csp" | "java" (see cs_code)
"""
from cs_common import it, nq, sq, num, up1
from ws_common import svg_wrap, text, line, GREEN, BLUE, INK, FILL
import cs_code as C
from cs_code import V, O

NAMES = ["total", "count", "score", "x", "y", "n", "result", "num", "points", "value"]
LN = {"py": "Python", "erl": "pseudocode", "csp": "pseudocode", "java": "Java"}


def code(prog, d):
    return C.html(prog, d)


def out1(prog, d):
    o = C.run(prog, d)
    return o[-1] if o else None


def ask(prog, d, q="What is printed when this code runs?"):
    return "%s%s" % (code(prog, d), q.replace("printed", "displayed" if d == "csp" else "printed"))


BLANK_RATE = 0.3


def _int_paths(x, path=()):
    """paths to the integer literals in a program"""
    if isinstance(x, bool):
        return []
    if isinstance(x, int):
        return [path]
    if isinstance(x, (list, tuple)):
        out = []
        for i, y in enumerate(x):
            out += _int_paths(y, path + (i,))
        return out
    return []


def _put(x, path, v):
    if not path:
        return v
    i = path[0]
    ys = list(x)
    ys[i] = _put(x[i], path[1:], v)
    return tuple(ys) if isinstance(x, tuple) else ys


def blank_q(R, prog, d, target):
    """Which number goes in the blank so that the program prints target?"""
    paths = _int_paths(prog)
    R.shuffle(paths)
    for pth in paths[:6]:
        v = prog
        for i in pth:
            v = v[i]
        try:
            shown = code(_put(prog, pth, ("blank",)), d)
        except Exception:
            continue
        if shown.count("____") != 1:
            continue
        wr = []
        for c in (v + 1, v - 1, v + 2, v * 2, v - 2, v + 3, v + 10):
            if c == v or c < 0 or c in wr:
                continue
            try:
                o = C.run(_put(prog, pth, c), d)
            except Exception:
                continue
            if o and o[-1] != target:
                wr.append(c)
        if len(wr) < 3:
            continue
        what = "displays" if d == "csp" else "prints"
        return nq("%sWhich number should go in the blank (____) so that the program %s <b>%s</b>?" % (shown, what, target), v, wr, "",
                  "With %d in the blank the program %s %s. Each of the other numbers gives a different result." % (v, what, target))
    return None


def nums_q(R, prog, d, wrongs, e, q=None):
    a = out1(prog, d)
    if a is None:
        return None
    try:
        av = int(a)
    except ValueError:
        return None
    if R.random() < BLANK_RATE:
        it2 = blank_q(R, prog, d, a)
        if it2:
            return it2
    return nq(ask(prog, d, q or "What is printed when this code runs?"), av, wrongs, "", e)


# ------------------------------------------------------------ tracing
def t_assign(R, d):
    a, b_ = R.sample(["a", "b", "x", "y", "p", "q"], 2)
    x, y = R.randint(2, 12), R.randint(2, 12)
    kind = R.randrange(4)
    if kind == 0:
        prog = [("set", a, x), ("set", b_, y), ("set", a, O("+", V(a), V(b_))), ("set", b_, O("*", V(a), 2)), ("print", V(b_))]
        ans = (x + y) * 2
        wr = [y * 2, x * 2, x + y, (x + y) * 2 + 1]
        e = "%s becomes %d + %d = %d, then %s = %d × 2 = %d." % (a, x, y, x + y, b_, x + y, ans)
    elif kind == 1:
        prog = [("set", a, x), ("set", b_, y), ("set", a, V(b_)), ("set", b_, V(a)), ("print", O("+", V(a), O("*", V(b_), 10)))]
        ans = y + y * 10
        wr = [y + x * 10, x + y * 10, x + x * 10, y + x]
        e = "After %s = %s, both hold %d, so %s = %s copies %d too (this is not a swap)." % (a, b_, y, b_, a, y)
    elif kind == 2:
        prog = [("set", a, x), ("set", a, O("+", V(a), y)), ("set", a, O("-", V(a), 3)), ("print", V(a))]
        ans = x + y - 3
        wr = [x - 3, y - 3, x + y, x + y + 3]
        e = "%d + %d = %d, then − 3 = %d." % (x, y, x + y, ans)
    else:
        c = R.randint(2, 4)
        prog = [("set", a, x), ("set", b_, O("+", O("*", V(a), c), y)), ("print", V(b_))]
        ans = x * c + y
        wr = [x * (c + y), x + c + y, x * c, (x + y) * c]
        e = "Multiplication first: %d × %d = %d, then + %d = %d." % (x, c, x * c, y, ans)
    return nums_q(R, prog, d, wr, e)


def t_divmod(R, d):
    a = R.randint(10, 60)
    b_ = R.randint(3, 9)
    if a % b_ == 0:
        a += 1
    mod = R.random() < 0.5
    v = R.choice(["n", "x", "total", "items"])
    if d == "csp" and not mod:
        return None
    prog = [("set", v, a), ("print", O("MOD" if mod else "DIV", V(v), b_))]
    ans = a % b_ if mod else a // b_
    wr = [a // b_ if mod else a % b_, b_ - a % b_ if mod else a // b_ + 1, a - b_, round(a / b_, 1) if not mod else a // b_ + a % b_]
    op = {"py": ("%", "//"), "erl": ("MOD", "DIV"), "csp": ("MOD", "DIV"), "java": ("%", "/")}[d]
    e = ("%s gives the remainder: %d ÷ %d = %d remainder %d." % (op[0], a, b_, a // b_, a % b_) if mod else
         "%s gives the whole-number part of the division: %d ÷ %d = %d remainder %d, so %d." % (op[1], a, b_, a // b_, a % b_, a // b_))
    return nums_q(R, prog, d, [w for w in wr if isinstance(w, int)], e)


def t_if(R, d):
    v = R.choice(["mark", "temp", "age", "speed", "score"])
    lo, hi = sorted(R.sample(range(10, 90, 5), 2))
    x = R.choice([lo - R.randint(1, 4), lo, R.randint(lo + 1, hi - 1), hi, hi + R.randint(1, 4)])
    labs = R.choice([("high", "medium", "low"), ("gold", "silver", "bronze"), ("hot", "warm", "cold"), ("fast", "OK", "slow")])
    op = R.choice([">", ">="])
    prog = [("set", v, x), ("if", O(op, V(v), hi), [("print", ("s", labs[0]))], [(O(op, V(v), lo), [("print", ("s", labs[1]))])], [("print", ("s", labs[2]))])]
    a = out1(prog, d)
    w = [l for l in labs if l != a] + [str(x)]
    sym = "&gt;" if op == ">" else "&gt;="
    return sq(ask(prog, d), a, w, "%s is %d. Check the conditions from the top: %d %s %d is %s, so the first true branch prints “%s”." % (
        v, x, x, sym, hi, "true" if (x > hi if op == ">" else x >= hi) else "false", a))


def t_sum(R, d):
    a = R.randint(0, 3)
    b_ = R.randint(4, 8)
    step = 1
    tot = R.choice(["total", "sum", "s"])
    kind = R.randrange(3)
    if kind == 0:
        prog = [("set", tot, 0), ("for", "i", a, b_, [("set", tot, O("+", V(tot), V("i")))]), ("print", V(tot))]
        ans = sum(range(a, b_ + 1))
        wr = [sum(range(a, b_)), sum(range(a, b_ + 2)), b_ - a + 1, ans + a if a else ans + 1]
        e = "i takes the values %s, so the total is %d." % (", ".join(map(str, range(a, b_ + 1))), ans)
    elif kind == 1:
        k = R.randint(2, 5)
        prog = [("set", tot, 0), ("for", "i", 1, b_, [("set", tot, O("+", V(tot), k))]), ("print", V(tot))]
        ans = k * b_
        wr = [k * (b_ - 1), k * (b_ + 1), k + b_, b_]
        e = "The loop runs %d times and adds %d each time: %d × %d = %d." % (b_, k, b_, k, ans)
    else:
        prog = [("set", tot, 1), ("for", "i", 1, R.randint(3, 5), [("set", tot, O("*", V(tot), 2))]), ("print", V(tot))]
        nn = prog[1][3]
        ans = 2 ** nn
        wr = [2 ** (nn - 1), 2 ** (nn + 1), 2 * nn, nn * nn if nn * nn != ans else nn + 2]
        e = "Doubling %d times from 1: %s = %d." % (nn, " × ".join(["2"] * nn), ans)
    if d == "py" and kind == 0:
        e += " range(%d, %d) stops before %d." % (a, b_ + 1, b_ + 1)
    return nums_q(R, prog, d, wr, e)


def t_count(R, d):
    """how many times does the loop body run / how many lines are printed"""
    kind = R.randrange(3)
    if kind == 0:
        a, b_ = R.randint(0, 5), R.randint(6, 12)
        prog = [("for", "i", a, b_, [("print", V("i"))])]
        ans = b_ - a + 1
        wr = [b_ - a, b_ - a + 2, b_, b_ + 1 if b_ + 1 != ans else b_ - 1]
        e = "From %d to %d inclusive is %d − %d + 1 = %d values." % (a, b_, b_, a, ans)
        q = "How many numbers are printed?"
    elif kind == 1:
        x0, lim, m = R.randint(1, 3), R.choice([20, 30, 50, 64, 100]), R.choice([2, 3])
        prog = [("set", "x", x0), ("while", O("<", V("x"), lim), [("print", V("x")), ("set", "x", O("*", V("x"), m))])]
        o = C.run(prog, d)
        ans = len(o)
        wr = [ans + 1, ans - 1, lim // m, ans + 2]
        e = "x takes the values %s; the next value is %d, which is not less than %d, so the loop stops after %d prints." % (", ".join(o), int(o[-1]) * m, lim, ans)
        q = "How many numbers are printed?"
    else:
        n, m = R.randint(2, 5), R.randint(2, 5)
        prog = [("for", "i", 1, n, [("for", "j", 1, m, [("print", O("*", V("i"), V("j")))])])]
        ans = n * m
        wr = [n + m, n * m + n, max(n, m), n * (m + 1)]
        e = "The inner loop runs %d times for each of the %d outer loops: %d × %d = %d." % (m, n, n, m, ans)
        q = "How many numbers are printed?"
        if d == "csp":
            return None
    return nq(ask(prog, d, q.replace("printed", "displayed" if d == "csp" else "printed")), ans, wr, "", e)


def t_last(R, d):
    a, b_, k = R.randint(0, 4), R.randint(6, 15), R.randint(2, 4)
    if d == "csp":
        prog = [("for", "i", a, b_, [("print", O("*", V("i"), k))])]
    else:
        step = R.choice([1, 2, 3])
        prog = [("for", "i", a, b_, [("print", O("*", V("i"), k))], step)]
    o = C.run(prog, d)
    last = int(o[-1])
    return nq(ask(prog, d, "What is the last number printed?"), last, [b_ * k, (b_ + 1) * k, last - k, int(o[0]), last + k], "",
              "The values printed are %s; the last is %d." % (", ".join(o), last))


def t_while(R, d):
    kind = R.randrange(3)
    if kind == 0:
        x, lim = R.randint(1, 5), R.randint(20, 120)
        prog = [("set", "x", x), ("set", "steps", 0), ("while", O("<", V("x"), lim), [("set", "x", O("*", V("x"), 2)), ("set", "steps", O("+", V("steps"), 1))]), ("print", V("steps"))]
    elif kind == 1:
        x, s = R.randint(30, 99), R.randint(3, 9)
        prog = [("set", "n", x), ("while", O(">", V("n"), 0), [("set", "n", O("-", V("n"), s))]), ("print", V("n"))]
    else:
        x = R.randint(10, 99)
        prog = [("set", "n", x), ("set", "digits", 0), ("while", O(">", V("n"), 0), [("set", "n", O("DIV", V("n"), 10)), ("set", "digits", O("+", V("digits"), 1))]), ("print", V("digits"))]
        if d == "csp":
            return None
    o = C.run(prog, d)
    ans = int(o[-1])
    return nq(ask(prog, d), ans, [ans + 1, ans - 1, ans + 2, abs(ans) + 3], "", "Trace each pass of the loop until the condition becomes false; the value printed is %d." % ans)


def t_list(R, d):
    vals = R.sample(range(2, 40), R.randint(4, 6))
    ln = R.choice(["nums", "scores", "data", "marks"])
    kind = R.randrange(4)
    if kind == 0:
        i = R.randrange(1, len(vals) - 1)
        prog = [("set", ln, ("list", vals)), ("print", ("idx", ln, i))]
        ans = vals[i]
        wr = [vals[i - 1], vals[i + 1], i, len(vals)]
        e = ("Lists in this pseudocode start at index 1, so %s[%d] is %d." % (ln, i + 1, ans) if d == "csp" else
             "Indexes start at 0, so %s[%d] is the %s item: %d." % (ln, i, ["1st", "2nd", "3rd", "4th", "5th", "6th"][i], ans))
    elif kind == 1:
        prog = [("set", ln, ("list", vals)), ("set", "t", 0), ("foreach", "v", ln, [("set", "t", O("+", V("t"), V("v")))]), ("print", V("t"))]
        ans = sum(vals)
        wr = [sum(vals[1:]), sum(vals[:-1]), max(vals), len(vals)]
        e = "The loop adds every item: %s = %d." % (" + ".join(map(str, vals)), ans)
    elif kind == 2:
        k = R.choice(sorted(vals)[1:-1])
        prog = [("set", ln, ("list", vals)), ("set", "c", 0), ("foreach", "v", ln, [("if", O(">", V("v"), k), [("set", "c", O("+", V("c"), 1))], [], None)]), ("print", V("c"))]
        ans = sum(1 for v in vals if v > k)
        wr = [sum(1 for v in vals if v >= k), len(vals) - ans, ans + 1, len(vals)]
        e = "Count the items greater than %d: %s." % (k, ", ".join(str(v) for v in vals if v > k) or "none")
    else:
        prog = [("set", ln, ("list", vals)), ("set", "m", ("idx", ln, 0)), ("foreach", "v", ln, [("if", O(">", V("v"), V("m")), [("set", "m", V("v"))], [], None)]), ("print", V("m"))]
        ans = max(vals)
        wr = [min(vals), vals[0], vals[-1], sum(vals)]
        e = "m keeps the biggest value seen so far, so it ends as the largest item, %d." % ans
    if d == "erl" and kind in (1, 2, 3):
        pass
    return nums_q(R, prog, d, wr, e)


def t_func(R, d):
    f = R.choice(["calc", "change", "f", "process", "score", "update"])
    a, c = R.randint(2, 4), R.randint(1, 9)
    x, y = R.randint(1, 6), R.randint(1, 6)
    body = [("return", O("+", O("*", V("n"), a), c))]
    kind = R.randrange(2)
    if kind == 0:
        prog = [("func", f, ["n"], body), ("print", ("call", f, [("call", f, [x])]))]
        once = x * a + c
        ans = once * a + c
        wr = [once, x * a * a + c, ans + c, once + c]
        e = "%s(%d) = %d × %d + %d = %d, then %s(%d) = %d." % (f, x, x, a, c, once, f, once, ans)
    else:
        prog = [("func", f, ["n"], body), ("print", O("+", ("call", f, [x]), ("call", f, [y])))]
        ans = (x * a + c) + (y * a + c)
        wr = [(x + y) * a + c, ans - c, x * a + y * a, ans + 1]
        e = "%s(%d) = %d and %s(%d) = %d, so the sum is %d." % (f, x, x * a + c, f, y, y * a + c, ans)
    return nums_q(R, prog, d, wr, e)


def t_construct(R, d):
    kind = R.randrange(3)
    v = R.choice(NAMES)
    if kind == 0:
        prog = [("set", v, R.randint(1, 9)), ("set", v, O("+", V(v), R.randint(1, 9))), ("print", V(v))]
        a = "sequence"
    elif kind == 1:
        prog = [("set", v, R.randint(1, 20)), ("if", O(">", V(v), R.randint(1, 20)), [("print", ("s", "yes"))], [], [("print", ("s", "no"))])]
        a = "selection"
    else:
        prog = [("for", "i", 1, R.randint(3, 9), [("print", V("i"))])]
        if R.random() < 0.5:
            prog = [("set", v, 1), ("while", O("<", V(v), R.randint(20, 80)), [("set", v, O("*", V(v), 2))])]
        a = "iteration"
    return sq("%sWhich main programming construct does this code use?" % code(prog, d), a,
              [x for x in ["sequence", "selection", "iteration", "recursion"] if x != a],
              {"sequence": "The lines simply run one after another: sequence.", "selection": "An if statement chooses between paths: selection.",
               "iteration": "A loop repeats code: iteration."}[a])


def t_dtype(R, d):
    if d == "py":
        rows = [("42", "int"), ("-7", "int"), ("3.14", "float"), ("0.5", "float"), ('"hello"', "str"), ('"42"', "str"), ("True", "bool"), ("False", "bool"), ("7 / 2", "float"), ("7 // 2", "int")]
        opts = ["int", "float", "str", "bool"]
        q = "In Python, what is the data type of <b>%s</b>?"
    else:
        rows = [("42", "integer"), ("-7", "integer"), ("3.14", "real"), ("0.5", "real"), ('"hello"', "string"), ('"42"', "string"), ("true", "Boolean"), ("false", "Boolean"), ("'A'", "character"), ("'7'", "character")]
        opts = ["integer", "real", "string", "Boolean", "character"]
        q = "What is the data type of the value <b>%s</b>?"
    v, a = R.choice(rows)
    w = [o for o in opts if o != a]
    R.shuffle(w)
    return sq(q % v, a, w[:3], {"int": "A whole number is an int.", "float": "A number with a decimal point is a float; / always gives a float in Python.",
                                "str": "Anything in quotation marks is a string, even digits.", "bool": "True and False are Boolean values.",
                                "integer": "A whole number is an integer.", "real": "A number with a decimal part is real (float).",
                                "string": "Text in quotation marks is a string, even if it looks like a number.", "Boolean": "true or false is Boolean.",
                                "character": "A single character in quotes is a char (character)."}[a])


def t_string(R, d):
    w = R.choice(["COMPUTER", "PYTHON", "NETWORK", "BINARY", "KEYBOARD", "MONITOR", "PROGRAM", "ROUTER", "PIXEL", "ALGORITHM"])
    kind = R.randrange(4)
    v = R.choice(["word", "s", "name", "code"])
    q = None
    if d == "py":
        if kind == 0:
            i = R.randrange(1, len(w) - 1)
            line_ = "print(%s[%d])" % (v, i)
            a, wr = w[i], [w[i - 1], w[i + 1], str(i)]
            e = "Indexes start at 0, so %s[%d] is “%s”." % (v, i, w[i])
        elif kind == 1:
            line_ = "print(len(%s))" % v
            a, wr = str(len(w)), [str(len(w) - 1), str(len(w) + 1), w[-1]]
            e = "len gives the number of characters: %d." % len(w)
        elif kind == 2:
            i, j = sorted(R.sample(range(len(w)), 2))
            if j - i < 2:
                return None
            line_ = "print(%s[%d:%d])" % (v, i, j)
            a, wr = w[i:j], [w[i:j + 1], w[i + 1:j + 1], w[i - 1:j] if i else w[i:j - 1]]
            e = "A slice [%d:%d] starts at index %d and stops before index %d: “%s”." % (i, j, i, j, w[i:j])
        else:
            line_ = "print(%s.lower())" % v
            a, wr = w.lower(), [w, w.capitalize(), w[::-1].lower()]
            e = ".lower() changes every letter to lower case."
        src = '%s = "%s"<br>%s' % (v, w, line_)
    elif d == "erl":
        if kind == 0:
            i = R.randint(1, len(w) - 3)
            n = R.randint(2, 3)
            line_ = "print(%s.substring(%d, %d))" % (v, i, n)
            a, wr = w[i:i + n], [w[i - 1:i - 1 + n], w[i:i + n + 1], w[i + 1:i + 1 + n]]
            e = "substring(start, length): start at index %d (counting from 0) and take %d characters: “%s”." % (i, n, w[i:i + n])
        elif kind == 1:
            line_ = "print(%s.length)" % v
            a, wr = str(len(w)), [str(len(w) - 1), str(len(w) + 1), w[-1]]
            e = ".length gives the number of characters: %d." % len(w)
        elif kind == 2:
            n = R.randint(2, 4)
            line_ = "print(%s.left(%d))" % (v, n)
            a, wr = w[:n], [w[-n:], w[:n + 1], w[1:n + 1]]
            e = ".left(%d) gives the first %d characters." % (n, n)
        else:
            line_ = "print(%s.lower)" % v
            a, wr = w.lower(), [w, w.capitalize(), w[::-1].lower()]
            e = ".lower changes every letter to lower case."
        src = '%s = "%s"<br>%s' % (v, w, line_)
    elif d == "java":
        if kind == 0:
            i, j = sorted(R.sample(range(len(w)), 2))
            if j - i < 2:
                return None
            line_ = "System.out.println(%s.substring(%d, %d));" % (v, i, j)
            a, wr = w[i:j], [w[i:j + 1], w[i + 1:j + 1], w[i - 1:j] if i else w[i:j - 1]]
            e = "substring(%d, %d) starts at index %d and stops before index %d: “%s”." % (i, j, i, j, w[i:j])
        elif kind == 1:
            line_ = "System.out.println(%s.length());" % v
            a, wr = str(len(w)), [str(len(w) - 1), str(len(w) + 1), w[-1]]
            e = "length() gives the number of characters: %d." % len(w)
        elif kind == 2:
            c = R.choice(sorted(set(w)))
            line_ = 'System.out.println(%s.indexOf("%s"));' % (v, c)
            a, wr = str(w.index(c)), [str(w.index(c) + 1), str(w.rindex(c)) if w.rindex(c) != w.index(c) else str(len(w)), "-1"]
            e = "indexOf gives the first position of “%s”, counting from 0: %d." % (c, w.index(c))
        else:
            i = R.randint(1, len(w) - 2)
            line_ = "System.out.println(%s.substring(%d));" % (v, i)
            a, wr = w[i:], [w[i + 1:], w[i - 1:], w[:i]]
            e = "substring(%d) runs from index %d to the end: “%s”." % (i, i, w[i:])
        src = 'String %s = "%s";<br>%s' % (v, w, line_)
    else:
        return None
    return sq("<span class='code'>%s</span>What is printed?" % src.replace(" ", " ").replace("<br>", "<br>"), a, wr, e)


def t_bool(R, d):
    x, y = R.randint(1, 20), R.randint(1, 20)
    a, b_ = R.randint(1, 20), R.randint(1, 20)
    op = R.choice(["AND", "OR"])
    prog = [("set", "x", x), ("set", "y", y), ("print", O(op, O(">", V("x"), a), O("<", V("y"), b_)))]
    o = out1(prog, d)
    other = {"True": "False", "False": "True", "true": "false", "false": "true"}[o]
    return sq(ask(prog, d), o, [other, str(x), "an error message"],
              "x &gt; %d is %s and y &lt; %d is %s; %s is true only %s." % (a, "true" if x > a else "false", b_, "true" if y < b_ else "false", op,
                                                                       "when both are true" if op == "AND" else "if at least one is true"))


TRACE = [t_assign, t_divmod, t_if, t_sum, t_count, t_last, t_while, t_list, t_func]


def t_any(R, d):
    return R.choice(TRACE)(R, d)


# ------------------------------------------------------------ searching and sorting
def lst(xs):
    return "[" + ", ".join(map(str, xs)) + "]"


def linear_steps(R):
    xs = R.sample(range(1, 60), R.randint(6, 9))
    found = R.random() < 0.75
    t = R.choice(xs) if found else R.choice([v for v in range(1, 60) if v not in xs])
    n = xs.index(t) + 1 if found else len(xs)
    return nq("A linear search looks for <b>%d</b> in %s. How many items are checked?" % (t, lst(xs)), n, [n - 1, n + 1, len(xs) // 2, 1 if n != 1 else 2], "",
              ("It checks each item from the start until it finds %d in position %d." % (t, n)) if found else
              "%d is not in the list, so every one of the %d items is checked." % (t, n))


def binary_mid(R, d="erl"):
    xs = sorted(R.sample(range(1, 99), R.randint(7, 11)))
    t = R.choice(xs)
    lo, hi, seen = 0, len(xs) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        seen.append(xs[m])
        if xs[m] == t:
            break
        if xs[m] < t:
            lo = m + 1
        else:
            hi = m - 1
    kind = R.randrange(2)
    if kind == 0:
        return nq("A binary search looks for <b>%d</b> in %s. How many items are compared? (The middle item is at index (low + high) DIV 2.)" % (t, lst(xs)),
                  len(seen), [len(seen) + 1, len(seen) - 1 if len(seen) > 1 else len(seen) + 2, xs.index(t) + 1, len(xs) // 2 + 1], "",
                  "The items compared are %s." % ", ".join(map(str, seen)))
    if len(seen) < 2:
        return None
    return sq("A binary search looks for <b>%d</b> in %s. Which item is compared first? (The middle item is at index (low + high) DIV 2.)" % (t, lst(xs)),
              str(seen[0]), [str(xs[0]), str(xs[-1]), str(xs[(len(xs) + 1) // 2]) if xs[(len(xs) + 1) // 2] != seen[0] else str(xs[1])],
              "low = 0 and high = %d, so the middle index is %d and the item is %d." % (len(xs) - 1, (len(xs) - 1) // 2, seen[0]))


def bubble_pass(R):
    xs = R.sample(range(1, 50), R.randint(5, 6))
    if xs == sorted(xs):
        return None
    ys = xs[:]
    swaps = 0
    for i in range(len(ys) - 1):
        if ys[i] > ys[i + 1]:
            ys[i], ys[i + 1] = ys[i + 1], ys[i]
            swaps += 1
    if R.random() < 0.5:
        wr = [lst(sorted(xs)), lst(xs[1:] + xs[:1]), lst([xs[1], xs[0]] + xs[2:]), lst(sorted(xs, reverse=True))]
        return sq("What is the list %s after the first pass of a bubble sort into ascending order?" % lst(xs), lst(ys), wr,
                  "Compare each pair from the left and swap if they are in the wrong order. After one pass the largest item, %d, is at the end." % max(xs))
    return nq("How many swaps are made in the first pass of a bubble sort on %s (ascending)?" % lst(xs), swaps, [swaps + 1, swaps - 1, len(xs) - 1, len(xs)], "",
              "Compare each pair once, left to right, swapping when the left one is bigger: %d swaps. The list becomes %s." % (swaps, lst(ys)))


def insertion_pass(R):
    xs = R.sample(range(1, 50), 6)
    k = R.randint(2, 4)
    ys = xs[:]
    for i in range(1, k + 1):
        j = i
        while j > 0 and ys[j - 1] > ys[j]:
            ys[j - 1], ys[j] = ys[j], ys[j - 1]
            j -= 1
    wr = [lst(sorted(xs)), lst(sorted(xs[:k]) + xs[k:]), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(xs)]
    return sq("An insertion sort puts %s into ascending order. What is the list after the first %d items have been inserted? (The first item counts as already sorted, so this is after %d passes.)" % (lst(xs), k + 1, k),
              lst(ys), wr, "After %d passes the first %d items are sorted among themselves and the rest are unchanged: %s." % (k, k + 1, lst(ys)))


def merge_step(R):
    a = sorted(R.sample(range(1, 60), 3))
    b_ = sorted(R.sample([x for x in range(1, 60) if x not in a], 3))
    m = sorted(a + b_)
    wr = [lst(a + b_), lst(b_ + a), lst(sorted(a, reverse=True) + b_), lst(sorted(m[:3]) + sorted(m[3:], reverse=True))]
    return sq("In a merge sort, the sorted lists %s and %s are merged. What is the result?" % (lst(a), lst(b_)), lst(m), wr,
              "Compare the front items of the two lists and take the smaller each time: %s." % lst(m))


SORT_TF = (["A binary search only works on a sorted list.", "A linear search works on a sorted or an unsorted list.",
            "After the first pass of a bubble sort, the largest item is at the end.", "Merge sort splits the list into single items and then merges them.",
            "Insertion sort builds up a sorted section one item at a time.", "Binary search halves the number of items left to check each time.",
            "Bubble sort can stop early if a pass makes no swaps.", "Merge sort is usually faster than bubble sort on long lists."],
           [("A binary search works on an unsorted list.", "The list must be sorted first."),
            ("A linear search starts in the middle of the list.", "It starts at the first item and checks each in turn."),
            ("Bubble sort is the fastest sort for very long lists.", "Bubble sort is slow on long lists; merge sort is faster."),
            ("Merge sort never needs any extra memory.", "Merge sort needs extra memory to hold the merged lists."),
            ("Binary search always checks every item.", "It discards half of the remaining items each time."),
            ("Insertion sort compares only the first two items.", "Each new item is compared with the sorted items before it."),
            ("Searching and sorting mean the same thing.", "Searching finds an item; sorting puts items in order.")])


# ------------------------------------------------------------ logic gates
def gate_svg(kind, x, y, s=1.0):
    """gate body; inputs at left (x, y±12), output at right"""
    if kind == "AND":
        return "<path d='M%.1f %.1f L%.1f %.1f A20 20 0 0 1 %.1f %.1f L%.1f %.1f Z' fill='#fff' stroke='%s' stroke-width='2.2'/>" % (x, y - 20, x + 22, y - 20, x + 22, y + 20, x, y + 20, INK)
    if kind == "OR":
        return "<path d='M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Z' fill='#fff' stroke='%s' stroke-width='2.2'/>" % (
            x - 4, y - 20, x + 26, y - 20, x + 44, y, x + 26, y + 20, x - 4, y + 20, x + 8, y, x - 4, y - 20, INK)
    if kind == "NOT":
        return "<path d='M%.1f %.1f L%.1f %.1f L%.1f %.1f Z' fill='#fff' stroke='%s' stroke-width='2.2'/><circle cx='%.1f' cy='%.1f' r='4.5' fill='#fff' stroke='%s' stroke-width='2'/>" % (
            x, y - 16, x + 30, y, x, y + 16, INK, x + 35, y, INK)
    raise ValueError(kind)


def circuit(R):
    """two-gate circuit: Q = (A g1 B) g2 C, or NOT on one input"""
    g1 = R.choice(["AND", "OR"])
    g2 = R.choice(["AND", "OR"])
    notc = R.random() < 0.5
    b = []
    b.append(text(14, 34, "A", 16))
    b.append(text(14, 66, "B", 16))
    b.append(text(14, 118, "C", 16))
    b.append(line(24, 30, 70, 30, INK, 2))
    b.append(line(24, 62, 70, 62, INK, 2))
    b.append(gate_svg(g1, 70, 46))
    b.append(line(114 if g1 == "OR" else 112, 46, 170, 46, INK, 2))
    b.append(line(170, 46, 170, 66, INK, 2))
    b.append(line(170, 66, 200, 66, INK, 2))
    if notc:
        b.append(line(24, 114, 90, 114, INK, 2))
        b.append(gate_svg("NOT", 90, 114))
        b.append(line(130, 114, 170, 114, INK, 2))
    else:
        b.append(line(24, 114, 170, 114, INK, 2))
    b.append(line(170, 114, 170, 94, INK, 2))
    b.append(line(170, 94, 200, 94, INK, 2))
    b.append(gate_svg(g2, 200, 80))
    b.append(line(244 if g2 == "OR" else 242, 80, 280, 80, INK, 2))
    b.append(text(292, 85, "Q", 16))
    svg = svg_wrap(310, 140, "".join(b), "logic circuit").replace("<svg ", "<svg data-pf='lg' ", 1)
    A, B, Cc = R.randint(0, 1), R.randint(0, 1), R.randint(0, 1)
    p = (A & B) if g1 == "AND" else (A | B)
    c = 1 - Cc if notc else Cc
    Q = (p & c) if g2 == "AND" else (p | c)
    expr = "Q = (A %s B) %s %sC" % (g1, g2, "NOT " if notc else "")
    if R.random() < 0.3:
        w = ["Q = (A %s B) %s %sC" % (x, y, z) for x in ("AND", "OR") for y in ("AND", "OR") for z in ("", "NOT ")]
        w = [x for x in w if x != expr]
        return sq("<div class='qfig'>%s</div>Which expression matches this circuit?" % svg, expr, R.sample(w, 3),
                  "The first gate joins A and B with %s; the second joins that with %sC using %s." % (g1, "NOT " if notc else "", g2))
    return sq("<div class='qfig'>%s</div>This circuit is %s. When A = %d, B = %d and C = %d, what is the output Q?" % (svg, expr, A, B, Cc), str(Q), [str(1 - Q), "2", "It cannot be worked out"],
              "%s: A %s B = %d%s, then %s gives Q = %d." % (expr, g1, p, ", NOT C = %d" % c if notc else "", g2, Q))


def gate_table(R):
    g = R.choice(["AND", "OR", "NOT", "XOR"])
    if g == "NOT":
        rows = [(0, 1 - 0), (1, 0)]
        tab = "<div class='sn-tw'><table class='sn-table'><thead><tr><th>A</th><th>Q</th></tr></thead><tbody>%s</tbody></table></div>" % "".join("<tr><td>%d</td><td>%d</td></tr>" % r for r in [(0, 1), (1, 0)])
    else:
        f = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b}[g]
        tab = "<div class='sn-tw'><table class='sn-table'><thead><tr><th>A</th><th>B</th><th>Q</th></tr></thead><tbody>%s</tbody></table></div>" % "".join(
            "<tr><td>%d</td><td>%d</td><td>%d</td></tr>" % (a, b_, f(a, b_)) for a in (0, 1) for b_ in (0, 1))
    w = [x for x in ["AND", "OR", "NOT", "XOR"] if x != g]
    return sq("%sWhich logic gate has this truth table?" % tab, g, w, {"AND": "AND outputs 1 only when both inputs are 1.", "OR": "OR outputs 1 when at least one input is 1.",
                                                                    "NOT": "NOT flips the input.", "XOR": "XOR outputs 1 when exactly one input is 1."}[g])


def gate_out(R):
    g = R.choice(["AND", "OR", "NOT"])
    a, b_ = R.randint(0, 1), R.randint(0, 1)
    if g == "NOT":
        q = "What is the output of a NOT gate when the input is %d?" % a
        ans = 1 - a
    else:
        q = "What is the output of an %s gate when A = %d and B = %d?" % (g, a, b_) if g == "AND" else "What is the output of an OR gate when A = %d and B = %d?" % (a, b_)
        ans = (a & b_) if g == "AND" else (a | b_)
    return sq(q, str(ans), [str(1 - ans), "2", "It depends on the computer"],
              {"AND": "AND gives 1 only if both inputs are 1.", "OR": "OR gives 1 if either input is 1.", "NOT": "NOT gives the opposite of the input."}[g])
