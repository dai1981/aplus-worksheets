# -*- coding: utf-8 -*-
"""AP Computer Science A (Java): question generators and fact tables. Generators: fn(R) -> item or None."""
from cs_common import it, nq, sq

NB = "\u00a0"
IND = NB * 4


def code(lines):
    return "<span class='code'>" + "<br>".join(x.replace("<", "&lt;").replace(">", "&gt;") for x in lines) + "</span>"


def jd(x):
    """a double as Java prints it"""
    s = repr(float(x))
    return s


def jl(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def arr(xs):
    return "{" + ", ".join(str(x) for x in xs) + "}"


def P(line):
    return "System.out.println(%s);" % line


# ------------------------------------------------------------ types, division and casting
def divcast(R):
    a = R.randint(7, 40)
    b = R.choice([2, 4, 5, 8])
    if a % b == 0:
        a += 1
    kind = R.randrange(9)
    if kind >= 7:
        exprs = {"%d / %d" % (a, b): str(a // b), "%d %% %d" % (a, b): str(a % b), "(double) %d / %d" % (a, b): jd(a / b),
                 "(double) (%d / %d)" % (a, b): jd(a // b), "%d / %d * 1.0" % (a, b): jd(a // b * 1.0), "%d.0 / %d" % (a, b): jd(a / b)}
        target = R.choice([str(a // b), str(a % b), jd(a // b)] if kind == 7 else [jd(a / b)])
        good = [e for e, v in exprs.items() if v == target]
        bad = [e for e, v in exprs.items() if v != target]
        if not good or len(bad) < 3:
            return None
        g = R.choice(good)
        R.shuffle(bad)
        return sq("Which statement prints <b>%s</b>?" % target, P(g), [P(x) for x in bad[:3]],
                  "%s: %s." % (P(g), target))
    if kind == 0:
        return sq(code([P("%d / %d" % (a, b))]) + "What is printed?", str(a // b), [jd(a / b), str(a // b + 1), str(a % b)],
                  "Both operands are int, so this is integer division: the decimal part is dropped and %d / %d is %d." % (a, b, a // b))
    if kind == 1:
        return sq(code([P("%d %% %d" % (a, b))]) + "What is printed?", str(a % b), [str(a // b), jd(a / b), str(b - a % b)],
                  "%% gives the remainder: %d = %d × %d + %d." % (a, a // b, b, a % b))
    if kind == 2:
        return sq(code([P("(double) %d / %d" % (a, b))]) + "What is printed?", jd(a / b), [str(a // b), jd(a // b), "%d.%d" % (a // b, a % b)],
                  "The cast happens first, so %d.0 / %d is a double division: %s." % (a, b, jd(a / b)))
    if kind == 3:
        return sq(code([P("(double) (%d / %d)" % (a, b))]) + "What is printed?", jd(a // b), [jd(a / b), str(a // b), "%d.%d" % (a // b, a % b)],
                  "The brackets are worked out first with integer division (%d), then cast to a double: %s." % (a // b, jd(a // b)))
    if kind == 4:
        x = R.randint(2, 30) + R.choice([0.25, 0.5, 0.75, 0.2, 0.9, 0.4])
        return sq(code(["double d = %s;" % jd(x), P("(int) d")]) + "What is printed?", str(int(x)), [str(int(x) + 1), jd(x), str(round(x)) if round(x) != int(x) else str(int(x) - 1)],
                  "Casting a double to an int truncates: the decimal part is dropped, so %s becomes %d." % (jd(x), int(x)))
    if kind == 5:
        x = R.randint(2, 30) + R.choice([0.25, 0.5, 0.75, 0.2, 0.9, 0.4, 0.6])
        r = int(x + 0.5)
        return sq(code(["double d = %s;" % jd(x), P("(int) (d + 0.5)")]) + "What is printed?", str(r), [str(int(x)) if int(x) != r else str(r + 1), jd(x + 0.5), str(r - 1) if r - 1 != int(x) else str(r + 1) if str(r + 1) != str(int(x)) else str(r + 2)],
                  "Adding 0.5 and then truncating rounds to the nearest whole number: %s + 0.5 = %s, which truncates to %d." % (jd(x), jd(x + 0.5), r))
    c = R.randint(2, 4)
    v = a // b * c
    return sq(code([P("%d / %d * %d" % (a, b, c))]) + "What is printed?", str(v), [jd(a / b * c), str(a // (b * c)), str(v + c)],
              "Work left to right with integer division: %d / %d = %d, then × %d = %d." % (a, b, a // b, c, v))


def compound(R):
    x = R.randint(2, 12)
    ops = R.sample(["+=", "-=", "*=", "%=", "++", "--"], R.randint(2, 4))
    lines = ["int x = %d;" % x]
    vals = [x]
    for o in ops:
        if o in ("++", "--"):
            lines.append("x%s;" % o)
            x = x + 1 if o == "++" else x - 1
        else:
            n = R.randint(2, 5)
            lines.append("x %s %d;" % (o, n))
            x = {"+=": x + n, "-=": x - n, "*=": x * n, "%=": x % n}[o]
        vals.append(x)
    lines.append(P("x"))
    return nq(code(lines) + "What is printed?", x, [vals[-2], vals[-2] + 1, x + 1, x - 1], "",
              "Trace x: %s." % " → ".join(str(v) for v in vals))


def overflow(R):
    k = R.randint(1, 5)
    return sq(code(["int big = Integer.MAX_VALUE;", "big = big + %d;" % k, P("big < 0")]) + "What is printed?", "true", ["false", "an error message", "%d" % k],
              "Adding to Integer.MAX_VALUE overflows: the int wraps around to a very negative number, so big &lt; 0 is true.")


# ------------------------------------------------------------ Math class
def math_q(R):
    kind = R.randrange(5)
    if kind == 0:
        return _abs(R)
    if kind == 1:
        a, b = R.randint(2, 5), R.randint(2, 4)
        return sq(code([P("Math.pow(%d, %d)" % (a, b))]) + "What is printed?", jd(a ** b), [str(a ** b), jd(a * b), jd(b ** a) if b ** a != a ** b else jd(a ** b + 1)],
                  "Math.pow returns a double, so %d<sup>%d</sup> = %d is printed as %s." % (a, b, a ** b, jd(a ** b)))
    if kind == 2:
        r = R.randint(2, 12)
        return sq(code([P("Math.sqrt(%d)" % (r * r))]) + "What is printed?", jd(r), [str(r), jd(r * r / 2), jd(r + 1)],
                  "Math.sqrt returns a double: the square root of %d is %s." % (r * r, jd(r)))
    if kind == 3:
        n, k = R.randint(3, 20), R.randint(0, 10)
        e = "(int) (Math.random() * %d)%s" % (n, " + %d" % k if k else "")
        return sq(code(["int r = %s;" % e]) + "Which values can r take?", "%d to %d" % (k, k + n - 1), ["%d to %d" % (k, k + n), "%d to %d" % (k + 1, k + n), "%d to %d" % (k - 1 if k else k + 2, k + n - 1)],
                  "Math.random() gives a double from 0.0 up to (but not including) 1.0. Times %d gives 0 up to %d (not including %d); the cast truncates to 0 to %d; then add %d." % (n, n, n, n - 1, k))
    lo, hi = R.randint(1, 10), R.randint(12, 30)
    good = "(int) (Math.random() * %d) + %d" % (hi - lo + 1, lo)
    return sq("Which expression gives a random int from %d to %d, inclusive?" % (lo, hi), good,
              ["(int) (Math.random() * %d) + %d" % (hi - lo, lo), "(int) (Math.random() * %d) + %d" % (hi, lo), "(int) Math.random() * %d + %d" % (hi - lo + 1, lo)],
              "There are %d − %d + 1 = %d possible values, so multiply by %d and add the smallest value, %d." % (hi, lo, hi - lo + 1, hi - lo + 1, lo))


def _abs(R):
    a, b = R.randint(2, 30), R.randint(2, 30)
    if a == b:
        return None
    return sq(code([P("Math.abs(%d - %d)" % (a, b))]) + "What is printed?", str(abs(a - b)), [str(a - b), jd(abs(a - b)), str(a + b)],
              "%d − %d = %d, and Math.abs gives the distance from zero: %d." % (a, b, a - b, abs(a - b)))


# ------------------------------------------------------------ String methods
WORDS = ["COMPUTER", "SCIENCE", "PROGRAM", "KEYBOARD", "NETWORK", "VARIABLE", "BOOLEAN", "INTEGER", "MONITOR", "LIBRARY", "PIXELATE", "DATABASE", "ALGEBRA"]


def string_q(R):
    w = R.choice(WORDS)
    n = len(w)
    kind = R.randrange(8)
    if kind == 6:
        a = R.randint(0, n - 3)
        b = R.randint(a + 2, n)
        t = w[a:b]
        opts = ["s.substring(%d, %d)" % (a, b)]
        for x, y in ((a, b + 1), (a + 1, b + 1), (a - 1, b), (a, b - 1), (a + 1, b), (a - 1, b - 1)):
            if 0 <= x < y <= n and w[x:y] != t and "s.substring(%d, %d)" % (x, y) not in opts:
                opts.append("s.substring(%d, %d)" % (x, y))
        if len(opts) < 4:
            return None
        return sq(code(['String s = "%s";' % w]) + "Which expression gives the string “%s”?" % t, opts[0], opts[1:],
                  "“%s” starts at index %d and ends just before index %d, so it is s.substring(%d, %d)." % (t, a, b, a, b))
    if kind == 7:
        ch = R.choice(sorted(set(w)))
        i = w.index(ch)
        ex = 's.indexOf("%s")' % ch
        others = []
        for c2 in sorted(set(w) - {ch}):
            others.append('s.indexOf("%s")' % c2)
        R.shuffle(others)
        good = [o for o in others if w.index(o[11]) != i][:2] + ["s.length()" if n != i else "s.substring(%d)" % i]
        return sq(code(['String s = "%s";' % w]) + "Which expression has the value %d?" % i, ex, good,
                  "indexOf gives the first index of “%s”: %d (counting from 0)." % (ch, i))
    if kind == 0:
        return sq(code(['String s = "%s";' % w, P("s.length()")]) + "What is printed?", str(n), [str(n - 1), str(n + 1), w[-1]],
                  "length() counts the characters: %d." % n)
    if kind == 1:
        a = R.randint(0, n - 3)
        b = R.randint(a + 2, n)
        return sq(code(['String s = "%s";' % w, P("s.substring(%d, %d)" % (a, b))]) + "What is printed?", w[a:b],
                  [w[a:b + 1] if b < n else w[a - 1:b], w[a + 1:b + 1] if b < n else w[a + 1:b], w[a:a + b] if a + b <= n and w[a:a + b] != w[a:b] else w[a - 1:b - 1] if a else w[a:b - 1]],
                  "substring(%d, %d) starts at index %d and stops before index %d: “%s”." % (a, b, a, b, w[a:b]))
    if kind == 2:
        a = R.randint(1, n - 2)
        return sq(code(['String s = "%s";' % w, P("s.substring(%d)" % a)]) + "What is printed?", w[a:], [w[a + 1:], w[a - 1:], w[:a]],
                  "substring(%d) goes from index %d to the end: “%s”." % (a, a, w[a:]))
    if kind == 3:
        ch = R.choice(sorted(set(w)))
        i = w.index(ch)
        return sq(code(['String s = "%s";' % w, P('s.indexOf("%s")' % ch)]) + "What is printed?", str(i), [str(i + 1), str(w.rindex(ch)) if w.rindex(ch) != i else str(i - 1 if i else i + 2), "-1"],
                  "indexOf gives the index of the first “%s”, counting from 0: %d." % (ch, i))
    if kind == 4:
        ch = R.choice([c for c in "QXZJ" if c not in w])
        return sq(code(['String s = "%s";' % w, P('s.indexOf("%s")' % ch)]) + "What is printed?", "-1", ["0", str(n), "an error message"],
                  "“%s” is not in the string, so indexOf returns −1." % ch)
    a, b = R.sample(["apple", "banana", "cherry", "grape", "melon", "kiwi", "lemon", "Zebra", "zebra", "apple"], 2)
    c = (a > b) - (a < b)
    ans = "a negative number" if c < 0 else "a positive number" if c > 0 else "0"
    return sq(code(['String a = "%s";' % a, 'String b = "%s";' % b, P("a.compareTo(b)")]) + "What kind of value is printed?", ans,
              [x for x in ["a negative number", "a positive number", "0", "true"] if x != ans][:3],
              "compareTo compares in dictionary (Unicode) order: “%s” comes %s “%s”%s." % (a, "before" if c < 0 else "after" if c > 0 else "at the same place as", b,
                                                                                    " (capital letters come before lowercase)" if a[0].isupper() != b[0].isupper() else ""))


def concat(R):
    a, b, c = R.randint(1, 9), R.randint(1, 9), R.randint(1, 9)
    kind = R.randrange(3)
    if kind == 0:
        e, ans, why = '"%d" + %d + %d' % (a, b, c), "%d%d%d" % (a, b, c), "The left operand is a String, so each + joins text."
        w = ["%d%d" % (a, b + c), str(a + b + c), "%d %d %d" % (a, b, c)]
    elif kind == 1:
        e, ans, why = '%d + %d + "%d"' % (a, b, c), "%d%d" % (a + b, c), "Left to right: %d + %d = %d is int addition, then + \"%d\" joins text." % (a, b, a + b, c)
        w = ["%d%d%d" % (a, b, c), str(a + b + c), "%d%d" % (a, b + c)]
    else:
        e, ans, why = '"%d" + (%d + %d)' % (a, b, c), "%d%d" % (a, b + c), "The brackets are added first (%d), then joined to the String." % (b + c)
        w = ["%d%d%d" % (a, b, c), str(a + b + c), "%d%d" % (a + b, c)]
    return sq(code([P(e)]) + "What is printed?", ans, w, why)


# ------------------------------------------------------------ Boolean logic
def logic(R):
    x, y = R.randint(0, 12), R.randint(0, 12)
    a, b = R.randint(1, 12), R.randint(1, 12)
    kind = R.randrange(4)
    if kind == 0:
        v = (x > a) and (y < b)
        e = "x > %d && y < %d" % (a, b)
    elif kind == 1:
        v = (x > a) or (y < b)
        e = "x > %d || y < %d" % (a, b)
    elif kind == 2:
        v = not ((x >= a) and (y != b))
        e = "!(x >= %d && y != %d)" % (a, b)
    else:
        if x == 0:
            return sq(code(["int x = 0;", "int y = %d;" % y, P("x != 0 && y / x > 1")]) + "What is printed?", "false", ["true", "an ArithmeticException", "0"],
                      "x != 0 is false, so && stops there (short-circuit evaluation) and y / x is never calculated.")
        v = (x != 0) and (y // x > 1)
        e = "x != 0 && y / x > 1"
    return sq(code(["int x = %d;" % x, "int y = %d;" % y, P(e)]) + "What is printed?", "true" if v else "false",
              ["false" if v else "true", "an error message", str(x)],
              "Evaluate each comparison with x = %d and y = %d, then combine them: the result is %s." % (x, y, "true" if v else "false"))


def demorgan(R):
    a, b = R.randint(1, 20), R.randint(1, 20)
    ops = [(">", "<="), ("<", ">="), ("==", "!="), (">=", "<")]
    (o1, n1), (o2, n2) = R.sample(ops, 2)
    j = R.choice(["&&", "||"])
    nj = "||" if j == "&&" else "&&"
    e = "!(x %s %d %s y %s %d)" % (o1, a, j, o2, b)
    good = "x %s %d %s y %s %d" % (n1, a, nj, n2, b)
    w = ["x %s %d %s y %s %d" % (n1, a, j, n2, b), "x %s %d %s y %s %d" % (o1, a, nj, o2, b), "!x %s %d %s !y %s %d" % (o1, a, j, o2, b)]
    q = "Which expression is equivalent to <b>%s</b>?" % e.replace("<", "&lt;").replace(">", "&gt;")
    f = lambda s: s.replace("<", "&lt;").replace(">", "&gt;")
    return sq(q, f(good), [f(x) for x in w], "De Morgan’s law: !(A %s B) is the same as !A %s !B, and the opposite of %s is %s, of %s is %s." % (f(j), f(nj), f(o1), f(n1), f(o2), f(n2)))


def equals_q(R):
    w = R.choice(["hello", "java", "code", "array", "loop", "class"])
    kind = R.randrange(3)
    pre = ['String a = new String("%s");' % w, 'String b = new String("%s");' % w]
    if kind == 0:
        return sq(code(pre + [P("a == b")]) + "What is printed?", "false", ["true", w, "an error message"],
                  "== compares references. a and b are two different objects, so == is false even though the text is the same. Use equals to compare text.")
    if kind == 1:
        return sq(code(pre + [P("a.equals(b)")]) + "What is printed?", "true", ["false", w, "an error message"],
                  "equals compares the characters, which are the same.")
    return sq(code(pre + ["b = a;", P("a == b")]) + "What is printed?", "true", ["false", w, "an error message"],
              "After b = a, both variables refer to the same object, so == is true.")


# ------------------------------------------------------------ loops
def loop_count(R):
    kind = R.randrange(4)
    if kind == 0:
        a, b, s = R.randint(0, 5), R.randint(10, 30), R.randint(2, 5)
        n = len(range(a, b, s))
        return nq(code(["int count = 0;", "for (int i = %d; i < %d; i += %d)" % (a, b, s), "{", IND + "count++;", "}", P("count")]) + "What is printed?",
                  n, [n + 1, n - 1, (b - a) // s + 1 if (b - a) // s + 1 != n else n + 2], "",
                  "i takes the values %s, so the loop body runs %d times." % (", ".join(str(i) for i in range(a, b, s)), n))
    if kind == 1:
        a, b = R.randint(1, 4), R.randint(6, 12)
        n = b - a + 1
        return nq(code(["for (int i = %d; i <= %d; i++)" % (a, b), "{", IND + 'System.out.print("*");', "}"]) + "How many stars are printed?",
                  n, [n - 1, n + 1, b], "", "i goes from %d to %d inclusive: %d − %d + 1 = %d." % (a, b, b, a, n))
    if kind == 2:
        n, m = R.randint(2, 6), R.randint(2, 6)
        return nq(code(["for (int i = 0; i < %d; i++)" % n, "{", IND + "for (int j = 0; j < %d; j++)" % m, IND + "{", IND * 2 + 'System.out.print("*");', IND + "}", "}"]) +
                  "How many stars are printed?", n * m, [n + m, n * m + n, (n - 1) * (m - 1)], "",
                  "The inner loop runs %d times for each of the %d outer repeats: %d × %d = %d." % (m, n, n, m, n * m))
    n = R.randint(3, 7)
    t = n * (n + 1) // 2
    return nq(code(["int count = 0;", "for (int i = 1; i <= %d; i++)" % n, "{", IND + "for (int j = 1; j <= i; j++)", IND + "{", IND * 2 + "count++;", IND + "}", "}", P("count")]) +
              "What is printed?", t, [n * n, t - n, n * (n - 1) // 2 if n * (n - 1) // 2 != t else t + 1], "",
              "The inner loop runs 1, 2, …, %d times: 1 + 2 + … + %d = %d." % (n, n, t))


def while_q(R):
    n = R.randint(20, 200)
    kind = R.randrange(3)
    if kind == 0:
        k, steps = n, 0
        while k > 1:
            k //= 2
            steps += 1
        return nq(code(["int n = %d;" % n, "int steps = 0;", "while (n > 1)", "{", IND + "n = n / 2;", IND + "steps++;", "}", P("steps")]) + "What is printed?",
                  steps, [steps + 1, steps - 1, n // 2], "", "n is halved (integer division) until it is 1: that takes %d steps." % steps)
    if kind == 1:
        k, s = n, 0
        while k > 0:
            s += k % 10
            k //= 10
        return nq(code(["int n = %d;" % n, "int sum = 0;", "while (n > 0)", "{", IND + "sum += n % 10;", IND + "n /= 10;", "}", P("sum")]) + "What is printed?",
                  s, [s + 1, len(str(n)), int(str(n)[::-1])], "", "n %% 10 gives the last digit and n /= 10 removes it, so the loop adds the digits of %d: %s = %d." % (n, " + ".join(str(n)), s))
    a = R.randint(1, 5)
    lim = R.randint(30, 150)
    k, c = a, 0
    while k < lim:
        k *= 3
        c += 1
    return nq(code(["int x = %d;" % a, "while (x < %d)" % lim, "{", IND + "x *= 3;", "}", P("x")]) + "What is printed?",
              k, [k // 3, k * 3, lim], "", "x goes %s and stops at the first value that is not less than %d." % (", ".join(str(a * 3 ** i) for i in range(c + 1)), lim))


def string_loop(R):
    w = R.choice(["BANANA", "MISSISSIPPI", "BOOKKEEPER", "COMMITTEE", "ADDRESS", "BALLOON", "PEPPER", "ASSESSMENT"])
    kind = R.randrange(3)
    if kind == 0:
        ch = R.choice(sorted(set(w)))
        n = w.count(ch)
        return nq(code(['String s = "%s";' % w, "int count = 0;", "for (int i = 0; i < s.length(); i++)", "{",
                        IND + 'if (s.substring(i, i + 1).equals("%s"))' % ch, IND + "{", IND * 2 + "count++;", IND + "}", "}", P("count")]) + "What is printed?",
                  n, [n + 1, n - 1 if n > 1 else 3, len(w)], "", "The loop looks at each one-letter substring and counts the “%s”s: %d." % (ch, n))
    if kind == 1:
        r = w[::-1]
        return sq(code(['String s = "%s";' % w, 'String r = "";', "for (int i = 0; i < s.length(); i++)", "{", IND + "r = s.substring(i, i + 1) + r;", "}", P("r")]) + "What is printed?",
                  r, [w, w[1:] + w[0], r[1:] + r[0]], "Each letter is added to the front of r, so the string is reversed.")
    k = R.randint(2, 3)
    out = "".join(w[i] for i in range(0, len(w), k))
    return sq(code(['String s = "%s";' % w, 'String r = "";', "for (int i = 0; i < s.length(); i += %d)" % k, "{", IND + "r += s.substring(i, i + 1);", "}", P("r")]) + "What is printed?",
              out, ["".join(w[i] for i in range(1, len(w), k)), w[:len(out)], out + w[-1] if out[-1] != w[-1] else out[:-1]],
              "i takes the values 0, %d, %d, …, so the letters at those indexes are joined: “%s”." % (k, 2 * k, out))


# ------------------------------------------------------------ classes and objects
def counter_q(R):
    a, b, c = R.randint(0, 9), R.randint(1, 9), R.randint(1, 9)
    cls = ["public class Counter", "{", IND + "private int count;", "", IND + "public Counter(int start)", IND + "{", IND * 2 + "count = start;", IND + "}", "",
           IND + "public void add(int n)", IND + "{", IND * 2 + "count += n;", IND + "}", "", IND + "public int getCount()", IND + "{", IND * 2 + "return count;", IND + "}", "}"]
    kind = R.randrange(3)
    if kind == 0:
        main = ["Counter c = new Counter(%d);" % a, "c.add(%d);" % b, "c.add(%d);" % c, P("c.getCount()")]
        v = a + b + c
        return nq(code(cls) + code(main) + "What is printed?", v, [b + c, a + b, v + 1], "", "count starts at %d, then add(%d) and add(%d) give %d." % (a, b, c, v))
    if kind == 1:
        main = ["Counter c = new Counter(%d);" % a, "Counter d = c;", "d.add(%d);" % b, P("c.getCount()")]
        v = a + b
        return nq(code(cls) + code(main) + "What is printed?", v, [a, b, v + 1], "",
                  "d = c copies the reference, so c and d are the same object. Adding %d through d changes the count that c sees: %d." % (b, v))
    main = ["Counter c = new Counter(%d);" % a, "Counter d = new Counter(%d);" % a, "d.add(%d);" % b, P("c.getCount()")]
    return nq(code(cls) + code(main) + "What is printed?", a, [a + b, b, 0 if a else a + 1], "",
              "c and d are separate objects, each with its own count. Changing d does not change c, so c's count is still %d." % a)


def static_q(R):
    n = R.randint(2, 6)
    if R.random() < 0.45:
        vals = [R.choice([1, 5, 10, 25]) for _ in range(R.randint(2, 5))]
        cls = ["public class Coin", "{", IND + "private static int total = 0;", IND + "private int value;", "", IND + "public Coin(int v)", IND + "{",
               IND * 2 + "value = v;", IND * 2 + "total += v;", IND + "}", "", IND + "public static int getTotal() { return total; }", "}"]
        lines = ["Coin c%d = new Coin(%d);" % (i + 1, v) for i, v in enumerate(vals)]
        t = sum(vals)
        return nq(code(cls) + code(lines + [P("Coin.getTotal()")]) + "What is printed?", t, [vals[-1], len(vals), t - vals[0]], "",
                  "total is static, so every Coin adds to the same shared total: %s = %d." % (" + ".join(map(str, vals)), t))
    cls = ["public class Ticket", "{", IND + "private static int made = 0;", IND + "private int number;", "", IND + "public Ticket()", IND + "{",
           IND * 2 + "made++;", IND * 2 + "number = made;", IND + "}", "", IND + "public int getNumber() { return number; }", IND + "public static int getMade() { return made; }", "}"]
    lines = ["Ticket t%d = new Ticket();" % (i + 1) for i in range(n)]
    if R.random() < 0.5:
        return nq(code(cls) + code(lines + [P("Ticket.getMade()")]) + "What is printed?", n, [1 if n > 2 else 0, n - 1, n + 1], "",
                  "made is static, so there is one copy shared by every Ticket. Each constructor call adds 1: %d." % n)
    k = R.randint(1, n)
    w = [x for x in [n, 1, k + 1, k - 1, 0] if x != k]
    return nq(code(cls) + code(lines + [P("t%d.getNumber()" % k)]) + "What is printed?", k, w, "",
              "When t%d was made, made had just become %d, and that value was stored in its own number." % (k, k))


def default_q(R):
    rows = [("int[] a = new int[%d];", "a[%d]", "0"), ("double[] a = new double[%d];", "a[%d]", "0.0"), ("boolean[] a = new boolean[%d];", "a[%d]", "false"),
            ("String[] a = new String[%d];", "a[%d]", "null")]
    d, e, v = R.choice(rows)
    n = R.randint(3, 8)
    i = R.randint(0, n - 1)
    return sq(code([d % n, P(e % i)]) + "What is printed?", v, [x for x in ["0", "0.0", "false", "null", "an error message"] if x != v][:3],
              "A new array is filled with default values: 0 for int, 0.0 for double, false for boolean and null for objects such as String.")


# ------------------------------------------------------------ arrays
def array_q(R):
    xs = [R.randint(1, 30) for _ in range(R.randint(4, 7))]
    kind = R.randrange(6)
    pre = "int[] nums = %s;" % arr(xs)
    if kind == 0:
        return nq(code([pre, P("nums.length")]) + "What is printed?", len(xs), [len(xs) - 1, len(xs) + 1, xs[-1]], "", "length is the number of elements: %d. (No brackets after length for arrays.)" % len(xs))
    if kind == 1:
        i = R.randint(0, len(xs) - 1)
        return nq(code([pre, P("nums[%d]" % i)]) + "What is printed?", xs[i], [xs[i - 1] if i else xs[1], xs[i + 1] if i + 1 < len(xs) else xs[0], i], "",
                  "Indexes start at 0, so nums[%d] is the element in position %d: %d." % (i, i + 1, xs[i]))
    if kind == 2:
        return sq(code([pre, P("nums[nums.length]")]) + "What happens?", "An ArrayIndexOutOfBoundsException is thrown",
                  ["%d is printed" % xs[-1], "0 is printed", "null is printed"], "The last index is nums.length − 1 = %d, so index %d is outside the array." % (len(xs) - 1, len(xs)))
    if kind == 3:
        lines = [pre, "for (int i = 1; i < nums.length; i++)", "{", IND + "nums[i] = nums[i - 1];", "}", P("nums[nums.length - 1]")]
        return nq(code(lines) + "What is printed?", xs[0], [xs[-2], xs[-1], xs[1]], "",
                  "Each element is copied from the one before it, which has already been changed, so the first value, %d, spreads to every position." % xs[0])
    if kind == 4:
        lines = [pre, "int m = 0;", "for (int i = 1; i < nums.length; i++)", "{", IND + "if (nums[i] > nums[m])", IND + "{", IND * 2 + "m = i;", IND + "}", "}", P("m")]
        m = xs.index(max(xs))
        return nq(code(lines) + "What is printed?", m, [max(xs), m + 1, len(xs) - 1 if len(xs) - 1 != m else 0], "",
                  "m keeps the index of the largest element so far. The largest is %d, at index %d." % (max(xs), m))
    lines = [pre, "for (int v : nums)", "{", IND + "v = v * 2;", "}", P("nums[0]")]
    return nq(code(lines) + "What is printed?", xs[0], [xs[0] * 2, 0, xs[-1] * 2], "",
              "In an enhanced for loop, v is a copy of each element. Changing v does not change the array, so nums[0] is still %d." % xs[0])


def alist_q(R):
    xs = [R.randint(1, 30) for _ in range(R.randint(3, 4))]
    lines = ["ArrayList<Integer> list = new ArrayList<Integer>();"] + ["list.add(%d);" % x for x in xs]
    a = list(xs)
    wrong1 = list(xs)        # 1-based indexes by mistake
    for _ in range(R.randint(2, 3)):
        op = R.choice(["add", "addi", "remove", "set"])
        v = R.randint(1, 40)
        if op == "add":
            lines.append("list.add(%d);" % v)
            a.append(v)
            wrong1.append(v)
        elif op == "addi":
            i = R.randint(0, len(a) - 1)
            lines.append("list.add(%d, %d);" % (i, v))
            a.insert(i, v)
            wrong1.insert(min(i + 1, len(wrong1)), v)
        elif op == "remove":
            if len(a) < 3:
                return None
            i = R.randint(0, len(a) - 2)
            lines.append("list.remove(%d);" % i)
            a.pop(i)
            if i + 1 < len(wrong1):
                wrong1.pop(i + 1)
        else:
            i = R.randint(0, len(a) - 1)
            lines.append("list.set(%d, %d);" % (i, v))
            a[i] = v
            if i + 1 < len(wrong1):
                wrong1[i + 1] = v
    kind = R.randrange(3)
    if kind == 0:
        return sq(code(lines + [P("list")]) + "What is printed?", jl(a), [jl(wrong1), jl(list(reversed(a))), jl(xs)],
                  "Indexes start at 0. add(i, v) inserts at index i and shifts the rest right; remove(i) deletes index i and shifts the rest left. The list ends as %s." % jl(a))
    if kind == 1:
        return nq(code(lines + [P("list.size()")]) + "What is printed?", len(a), [len(a) + 1, len(a) - 1, len(xs)], "",
                  "size() is the number of elements. The list ends as %s." % jl(a))
    i = R.randint(0, len(a) - 1)
    return nq(code(lines + [P("list.get(%d)" % i)]) + "What is printed?", a[i], [x for x in [a[i - 1] if i else None, a[i + 1] if i + 1 < len(a) else None, wrong1[i] if i < len(wrong1) else None, i] if x is not None and x != a[i]], "",
              "The list ends as %s; index %d holds %d." % (jl(a), i, a[i]))


def alist_remove(R):
    xs = [R.randint(1, 9) for _ in range(R.randint(5, 7))]
    t = R.choice(xs)
    if xs.count(t) < 2 or all(xs[i] != t or xs[i + 1] != t for i in range(len(xs) - 1)):
        xs.insert(R.randrange(len(xs)), t)
        i = xs.index(t)
        xs.insert(i, t)
    lines = ["// list contains %s" % jl(xs), "for (int i = 0; i < list.size(); i++)", "{", IND + "if (list.get(i) == %d)" % t, IND + "{", IND * 2 + "list.remove(i);", IND + "}", "}", P("list")]
    a = list(xs)
    i = 0
    while i < len(a):
        if a[i] == t:
            a.pop(i)
        i += 1
    good = [x for x in xs if x != t]
    if a == good:
        return None
    return sq(code(lines) + "What is printed?", jl(a), [jl(good), jl(xs), jl([x for x in xs if x == t])],
              "After remove(i), the next element slides into index i, but i++ skips over it. When two %ds are next to each other, the second one is missed. Loop backwards (or do not increase i after a removal) to fix it." % t)


def grid_q(R):
    r, c = R.randint(2, 4), R.randint(3, 4)
    g = [[R.randint(1, 20) for _ in range(c)] for _ in range(r)]
    dec = "int[][] grid = {" + ", ".join(arr(row) for row in g) + "};"
    kind = R.randrange(7)
    if kind == 5:
        i, j = R.randint(0, r - 1), R.randint(0, c - 1)
        v = g[i][j]
        if sum(row.count(v) for row in g) != 1:
            return None
        opts = []
        for x, y in ((j, i), (i + 1, j), (i, j + 1), (i - 1, j), (i, j - 1), (i + 1, j + 1)):
            if 0 <= x < r and 0 <= y < c and (x, y) != (i, j) and "grid[%d][%d]" % (x, y) not in opts:
                opts.append("grid[%d][%d]" % (x, y))
        if len(opts) < 3:
            return None
        return sq(code([dec]) + "Which expression has the value %d?" % v, "grid[%d][%d]" % (i, j), opts,
                  "%d is in row %d and column %d (both counted from 0), so it is grid[%d][%d]." % (v, i, j, i, j))
    if kind == 6:
        i, j = R.randint(0, r - 1), R.randint(0, c - 1)
        nv = R.randint(0, 9)
        s0 = sum(g[i])
        s1 = s0 - g[i][j] + nv
        lines = [dec, "grid[%d][%d] = %d;" % (i, j, nv), "int sum = 0;", "for (int v : grid[%d])" % i, "{", IND + "sum += v;", "}", P("sum")]
        return nq(code(lines) + "What is printed?", s1, [s0, s0 + nv, s1 + g[i][j] - nv + 1 if s0 + 1 != s1 else s1 - 1], "",
                  "After the assignment, row %d is %s, so the sum is %d." % (i, ", ".join(str(nv if k == j else x) for k, x in enumerate(g[i])), s1))
    if kind == 0:
        i, j = R.randint(0, r - 1), R.randint(0, c - 1)
        w = [g[j][i] if j < r and i < c else None, g[i][j - 1] if j else g[i][j + 1], g[i - 1][j] if i else g[i + 1][j] if i + 1 < r else None]
        return nq(code([dec, P("grid[%d][%d]" % (i, j))]) + "What is printed?", g[i][j], [x for x in w if x is not None and x != g[i][j]] + [g[i][j] + 1], "",
                  "The first index is the row and the second is the column, both from 0: row %d, column %d is %d." % (i, j, g[i][j]))
    if kind == 1:
        if r == c:
            return None
        if R.random() < 0.5:
            return nq(code([dec, P("grid.length")]) + "What is printed?", r, [c, r * c, r + 1], "", "grid.length is the number of rows: %d." % r)
        return nq(code([dec, P("grid[0].length")]) + "What is printed?", c, [r, r * c, c - 1], "", "grid[0] is the first row, and its length is the number of columns: %d." % c)
    if kind == 2:
        i = R.randint(0, r - 1)
        s = sum(g[i])
        lines = [dec, "int sum = 0;", "for (int c = 0; c < grid[%d].length; c++)" % i, "{", IND + "sum += grid[%d][c];" % i, "}", P("sum")]
        return nq(code(lines) + "What is printed?", s, [sum(row[i] for row in g) if i < c else s + 1, s - g[i][-1], sum(map(sum, g))], "",
                  "The loop adds every element of row %d: %s = %d." % (i, " + ".join(map(str, g[i])), s))
    if kind == 3:
        j = R.randint(0, c - 1)
        s = sum(row[j] for row in g)
        lines = [dec, "int sum = 0;", "for (int r = 0; r < grid.length; r++)", "{", IND + "sum += grid[r][%d];" % j, "}", P("sum")]
        return nq(code(lines) + "What is printed?", s, [sum(g[j]) if j < r else s + 1, s - g[-1][j], sum(map(sum, g))], "",
                  "The loop goes down column %d: %s = %d." % (j, " + ".join(str(row[j]) for row in g), s))
    t = R.randint(5, 15)
    n = sum(1 for row in g for x in row if x > t)
    lines = [dec, "int count = 0;", "for (int[] row : grid)", "{", IND + "for (int v : row)", IND + "{", IND * 2 + "if (v > %d)" % t, IND * 2 + "{", IND * 3 + "count++;", IND * 2 + "}", IND + "}", "}", P("count")]
    return nq(code(lines) + "What is printed?", n, [n + 1, n - 1, r * c - n], "", "The nested loops visit every element in row-major order and count those greater than %d: %d." % (t, n))


# ------------------------------------------------------------ searching and sorting
def selection_pass(R):
    xs = R.sample(range(1, 60), 6)
    k = R.randint(1, 3)
    ys = list(xs)
    for i in range(k):
        m = min(range(i, len(ys)), key=lambda j: ys[j])
        ys[i], ys[m] = ys[m], ys[i]
    if ys == sorted(xs) and k < 3:
        return None
    w = [jl(sorted(xs)), jl(sorted(xs[:k + 1]) + xs[k + 1:]), jl(xs)]
    if jl(ys) in w:
        w = [x for x in w if x != jl(ys)] + [jl(list(reversed(ys)))]
    return sq("A selection sort puts %s into ascending order. What is the array after %d pass%s of the outer loop?" % (jl(xs), k, "" if k == 1 else "es"), jl(ys), w,
              "Each pass finds the smallest element in the unsorted part and swaps it into the next position: %s." % jl(ys))


def binary_trace(R):
    xs = sorted(R.sample(range(1, 99), R.randint(7, 12)))
    t = R.choice(xs) if R.random() < 0.8 else R.choice([v for v in range(1, 99) if v not in xs])
    lo, hi, seen = 0, len(xs) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        seen.append(m)
        if xs[m] == t:
            break
        if xs[m] < t:
            lo = m + 1
        else:
            hi = m - 1
    pre = "int[] arr = %s; binary search for %d, with mid = (low + high) / 2." % (arr(xs), t)
    if R.random() < 0.5 or len(seen) < 2:
        return nq(pre + " How many times is arr[mid] compared with the target?", len(seen), [len(seen) + 1, len(seen) - 1 if len(seen) > 1 else 3, xs.index(t) + 1 if t in xs else len(xs)], "",
                  "The indexes checked are %s%s." % (", ".join(map(str, seen)), "" if t in xs else "; then low > high, so the search stops: −1"))
    return sq(pre + " Which values of mid are used, in order?", ", ".join(map(str, seen)),
              [", ".join(map(str, seen[:-1])), ", ".join(map(str, [s + 1 for s in seen])), ", ".join(str(xs[s]) for s in seen)],
              "Start with low = 0 and high = %d; each step moves low or high past mid. The mids are %s." % (len(xs) - 1, ", ".join(map(str, seen))))


# ------------------------------------------------------------ recursion
def recursion_q(R):
    kind = R.randrange(6)
    n = R.randint(3, 7)
    if kind == 0:
        f = [1]
        for i in range(1, n + 1):
            f.append(f[-1] * i)
        return nq(code(["public static int f(int n)", "{", IND + "if (n <= 1)", IND + "{", IND * 2 + "return 1;", IND + "}", IND + "return n * f(n - 1);", "}"]) +
                  "What is returned by f(%d)?" % n, f[n], [f[n - 1], n * n, f[n] // 2 if f[n] // 2 != f[n - 1] else f[n] + n], "",
                  "f(%d) = %s = %d (this is the factorial)." % (n, " × ".join(str(i) for i in range(n, 0, -1)), f[n]))
    if kind == 1:
        k = R.randint(2, 4)
        s = 0
        for i in range(1, n + 1):
            s += i * k
        return nq(code(["public static int sum(int n)", "{", IND + "if (n == 0)", IND + "{", IND * 2 + "return 0;", IND + "}", IND + "return %d * n + sum(n - 1);" % k, "}"]) +
                  "What is returned by sum(%d)?" % n, s, [s - k * n, k * n, s + k], "",
                  "sum(%d) = %s = %d." % (n, " + ".join(str(k * i) for i in range(n, 0, -1)), s))
    if kind == 2:
        m = R.randint(20, 900)
        d = sum(int(c) for c in str(m))
        return nq(code(["public static int digits(int n)", "{", IND + "if (n < 10)", IND + "{", IND * 2 + "return n;", IND + "}", IND + "return n % 10 + digits(n / 10);", "}"]) +
                  "What is returned by digits(%d)?" % m, d, [len(str(m)), d - int(str(m)[0]), int(str(m)[::-1])], "",
                  "Each call takes the last digit and recurses on the rest: %s = %d." % (" + ".join(str(m)), d))
    if kind == 3:
        body = ["public static void show(int n)", "{", IND + "if (n > 0)", IND + "{"]
        first = R.random() < 0.5
        body += ([IND * 2 + "System.out.print(n);", IND * 2 + "show(n - 1);"] if first else [IND * 2 + "show(n - 1);", IND * 2 + "System.out.print(n);"]) + [IND + "}", "}"]
        down, up = "".join(str(i) for i in range(n, 0, -1)), "".join(str(i) for i in range(1, n + 1))
        ans = down if first else up
        return sq(code(body) + "What is printed by show(%d)?" % n, ans, [up if first else down, ans[:-1], ans + "0"],
                  "The print happens %s the recursive call, so the numbers come out %s." % ("before" if first else "after", "from %d down to 1" % n if first else "from 1 up to %d (as the calls return)" % n))
    if kind == 4:
        b, e = R.randint(2, 3), R.randint(2, 5)
        return nq(code(["public static int power(int b, int e)", "{", IND + "if (e == 0)", IND + "{", IND * 2 + "return 1;", IND + "}", IND + "return b * power(b, e - 1);", "}"]) +
                  "How many times is power called in total (including the first call) for power(%d, %d)?" % (b, e), e + 1, [e, b ** e, e + 2], "",
                  "Calls are made with e = %s: that is %d calls." % (", ".join(str(i) for i in range(e, -1, -1)), e + 1))
    m = R.randint(10, 100)
    k, c = m, 1
    while k > 1:
        k //= 2
        c += 1
    return nq(code(["public static int halve(int n)", "{", IND + "if (n <= 1)", IND + "{", IND * 2 + "return 1;", IND + "}", IND + "return 1 + halve(n / 2);", "}"]) +
              "What is returned by halve(%d)?" % m, c, [c - 1, c + 1, m // 2], "",
              "n goes %s, adding 1 for each call: %d." % (", ".join(str(m >> i) for i in range(c)), c))


# ------------------------------------------------------------ files
def file_q(R):
    xs = [R.randint(1, 20) for _ in range(R.randint(3, 6))]
    lines = ["Scanner in = new Scanner(new File(\"data.txt\"));", "int total = 0;", "while (in.hasNextInt())", "{", IND + "total += in.nextInt();", "}", "in.close();", P("total")]
    if R.random() < 0.5:
        return nq("The file <b>data.txt</b> contains: %s" % " ".join(map(str, xs)) + code(lines) + "What is printed?", sum(xs), [sum(xs) - xs[-1], len(xs), xs[-1]], "",
                  "nextInt reads each number in turn while hasNextInt is true: %s = %d." % (" + ".join(map(str, xs)), sum(xs)))
    lines = ["Scanner in = new Scanner(new File(\"data.txt\"));", "int count = 0;", "while (in.hasNext())", "{", IND + "String w = in.next();", IND + "if (w.length() > 3)", IND + "{", IND * 2 + "count++;", IND + "}", "}", P("count")]
    ws = R.sample(["cat", "river", "tree", "sky", "planet", "dog", "music", "sun", "garden", "map", "window", "pen"], R.randint(4, 6))
    n = sum(1 for w in ws if len(w) > 3)
    return nq("The file <b>data.txt</b> contains: %s" % " ".join(ws) + code(lines) + "What is printed?", n, [n + 1, len(ws), len(ws) - n], "",
              "next() reads one word at a time. The words longer than 3 letters are: %s." % (", ".join(w for w in ws if len(w) > 3) or "none"))


# ------------------------------------------------------------ fact tables
OBJ = [("a class", "a blueprint that defines the attributes and behaviors of objects"),
       ("an object", "a specific instance of a class"), ("a constructor", "code that runs when an object is created with new and sets its starting state"),
       ("an instance variable", "an attribute that each object of a class has its own copy of"),
       ("a method signature", "the method name and its list of parameter types"),
       ("a void method", "a method that does not return a value"), ("null", "a reference that does not point to any object"),
       ("a static method", "a method that belongs to the class and is called with the class name"),
       ("an API", "documentation that tells you what the classes and methods of a library do")]
OBJ_TF = (["A String is an object, but an int is a primitive value.", "Calling a method on a null reference throws a NullPointerException.",
           "Math methods are static, so they are called with the class name, as in Math.sqrt(9).", "A void method does not return a value.",
           "Two methods in the same class can have the same name if their parameter lists are different.", "new creates an object and calls a constructor."],
          [("A method signature includes the return type.", "In Java the signature is the name and the parameter types."),
           ("Strings can be changed in place.", "String objects are immutable; methods such as substring return a new String."),
           ("A primitive int variable can hold null.", "Only reference variables can be null."),
           ("You must create a Math object before using Math.abs.", "Math methods are static."),
           ("A void method returns 0 when it ends.", "A void method returns nothing.")])
CLASS = [("private", "can only be used inside the class itself"), ("public", "can be used from any other class"),
         ("encapsulation", "keeping instance variables private and giving access through methods"),
         ("an accessor method", "returns the value of an instance variable without changing it"),
         ("a mutator method", "changes the value of an instance variable"),
         ("this", "refers to the object whose method or constructor is running"),
         ("a static variable", "one variable shared by every object of the class"),
         ("a local variable", "a variable declared inside a method that only exists while the method runs"),
         ("an overloaded constructor", "one of several constructors with different parameter lists")]
CLASS_TF = (["Instance variables are usually declared private.", "A class can have more than one constructor.", "If no constructor is written, Java provides a default one.",
             "this.x = x; sets the instance variable x to the parameter x.", "A static method cannot use instance variables directly.", "Each object has its own copy of the instance variables."],
            [("A constructor has a return type of void.", "Constructors have no return type at all."),
             ("A static variable has a separate copy in every object.", "There is only one copy, shared by all objects."),
             ("A local variable keeps its value after the method ends.", "It only exists while the method runs."),
             ("Private instance variables can be changed from any class.", "Only code inside the class can use them."),
             ("An accessor method always changes the object's state.", "An accessor only returns a value; a mutator changes it.")])
DATA = [("an ArrayList", "a list that can grow and shrink, which holds objects such as Integer"),
        ("an array", "a fixed-size list of elements of one type"),
        ("a wrapper class", "a class such as Integer or Double that stores a primitive value as an object"),
        ("autoboxing", "the automatic conversion of an int to an Integer"),
        ("unboxing", "the automatic conversion of an Integer to an int"),
        ("Integer.MAX_VALUE", "the largest value an int can hold"),
        ("a Scanner", "an object that reads input, such as the words and numbers in a text file"),
        ("hasNext()", "returns true while there is more input to read"),
        ("a data set", "a collection of related data, often stored in a file or an array")]
DATA_TF = (["An ArrayList cannot hold primitive int values directly; it holds Integer objects.", "An array's length cannot change after it is created.",
            "ArrayList indexes start at 0, like array indexes.", "Programs that use personal data should keep it secure and private.",
            "Data from a file is read in order, one item at a time.", "Biased data can make an algorithm produce unfair results."],
           [("arr.length() gives the length of an array.", "For arrays, length has no brackets: arr.length."),
            ("list.length gives the size of an ArrayList.", "Use list.size()."),
            ("remove(i) leaves a gap in an ArrayList.", "The later elements shift left to fill it."),
            ("An enhanced for loop can be used to change the values stored in an array.", "The loop variable is a copy, so assignments to it do not change the array."),
            ("Collecting data never raises ethical questions.", "Privacy, consent and bias all matter.")])
SORT = (["Binary search only works on sorted data.", "Selection sort swaps the smallest remaining element into the next position.",
         "Insertion sort builds a sorted section at the start of the array.", "Merge sort splits the array in half, sorts each half and merges them.",
         "Linear search works on unsorted data.", "Merge sort usually makes fewer comparisons than selection sort on large arrays.",
         "Every recursive method needs a base case."],
        [("Binary search checks every element in turn.", "It halves the part left to search each step."),
         ("Selection sort is the fastest way to sort a large array.", "Merge sort is usually much faster on large arrays."),
         ("A recursive method without a base case stops after 100 calls.", "It keeps calling itself until the program runs out of memory."),
         ("Merge sort does not use recursion.", "Merge sort is usually written recursively."),
         ("Insertion sort only compares the first two elements.", "Each new element is compared with the sorted ones before it.")])
REC = [("recursion", "a method calling itself"), ("a base case", "the condition where a recursive method stops calling itself"),
       ("a recursive call", "the place where the method calls itself with a smaller problem"),
       ("a stack overflow", "the error when recursion never reaches a base case"),
       ("binary search", "can be written recursively by searching the left or right half")]

OBJ_TF[0].extend(["A class can be used to create many objects.", "The same method can return different values for different objects.",
                  "Strings can be created without new, by writing the text in quotes.", "An object's methods can change its instance variables."])
OBJ_TF[1].extend([("b = a; makes a new copy of the object a refers to.", "It copies the reference, so both names refer to the same object.")])
CLASS_TF[0].extend(["Accessor methods usually start with get.", "A mutator method is often void.", "A constructor has the same name as its class.",
                    "Encapsulation lets a class check values before changing its data."])
CLASS_TF[1].extend([("this refers to the class, not to an object.", "this refers to the current object.")])
SORT[0].extend(["Binary search on 1,000 sorted elements needs at most about 10 comparisons.", "Selection sort makes the same number of comparisons whatever the order of the data."])
SORT[1].extend([("Linear search needs the array to be sorted first.", "Linear search works on any array.")])
DATA_TF[0].extend(["list.size() gives the number of elements in an ArrayList.", "Integer.MIN_VALUE is the smallest value an int can hold.",
                   "Data from sensors and surveys can be stored in arrays and ArrayLists."])
DATA_TF[1].extend([("An ArrayList's size is fixed when it is created.", "An ArrayList grows and shrinks as elements are added and removed.")])
