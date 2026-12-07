# -*- coding: utf-8 -*-
"""GCSE-level generators: test data, validation, 2D arrays, random numbers, casting, trace tables, clock speed, storage choice."""
from cs_common import it, nq, sq, num
import cs_code as C
from cs_code import V, O

NB = " "


def codeblock(lines):
    return "<span class='code'>" + "<br>".join(C.esc(l).replace(" ", NB) for l in lines) + "</span>"


def test_data(R):
    lo, hi = R.choice([(1, 100), (0, 10), (13, 19), (1, 31), (18, 65), (0, 255), (1, 12), (5, 50)])
    what = R.choice(["an age", "a mark", "a quantity", "a value", "a number"])
    kind = R.randrange(4)
    if kind == 0:
        x, a = R.randint(lo + 1, hi - 1), "normal"
    elif kind == 1:
        x, a = R.choice([lo, hi]), "boundary"
    elif kind == 2:
        x, a = R.choice([lo - R.randint(1, 5), hi + R.randint(1, 20)]), "invalid"
    else:
        x, a = R.choice(['"ten"', '"abc"', '"7.5kg"', '""']), "erroneous"
    q = "A program accepts %s from %d to %d inclusive. What type of test data is <b>%s</b>?" % (what, lo, hi, x)
    e = {"normal": "%s is inside the range, so it is normal data that should be accepted." % x,
         "boundary": "%s is right on the edge of the allowed range: boundary data. It should be accepted." % x,
         "invalid": "%s is the right data type but outside the range: invalid data that should be rejected." % x,
         "erroneous": "%s is the wrong data type (not a number): erroneous data that should be rejected." % x}[a]
    return sq(q, a, [t for t in ["normal", "boundary", "invalid", "erroneous"] if t != a], e)


VALID = [("a range check", "the number is between 1 and 100"), ("a type check", "the input is a whole number, not text"),
         ("a length check", "the password has at least 8 characters"), ("a presence check", "the name box has not been left empty"),
         ("a format check", "the postcode matches a pattern such as AA9 9AA"), ("a lookup check", "the day entered is one of Monday to Sunday")]


def clock(R):
    ghz = R.choice([1.5, 2, 2.4, 3, 3.2, 3.5, 4])
    cores = R.choice([1, 2, 4, 8])
    kind = R.randrange(2)
    if kind == 0:
        n = int(ghz * 1000)
        return nq("A CPU has a clock speed of %s GHz. How many million cycles is that each second?" % num(ghz), n, [int(ghz * 1024), int(ghz * 100), int(ghz), n * 2], "million",
                  "1 GHz = 1,000 million (1 billion) cycles per second, so %s GHz = %s million." % (num(ghz), num(n)))
    return sq("Which change would most likely make a CPU run several programs at once faster?", "Adding more cores", ["Using a bigger monitor", "Adding a faster printer", "Using a larger hard disk"],
              "More cores can process several instructions at the same time; clock speed and cache size also matter.")


def arr2d(R, d="erl"):
    r, c = R.randint(2, 4), R.randint(3, 4)
    g = [[R.randint(1, 30) for _ in range(c)] for _ in range(r)]
    i, j = R.randrange(r), R.randrange(c)
    name = R.choice(["grid", "scores", "board", "temps"])
    rows = ["[" + ", ".join(map(str, row)) + "]" for row in g]
    head = ("%s = [" if d == "py" else "array %s = [") % name
    pad = " " * len(head)
    decl = "\n".join((head if k == 0 else pad) + rw + ("," if k < r - 1 else "]") for k, rw in enumerate(rows))
    acc = ("%s[%d][%d]" if d == "py" else "%s[%d,%d]") % (name, i, j)
    ans = g[i][j]
    wr = [g[j][i] if j < r and i < c else g[i][(j + 1) % c], g[(i + 1) % r][j], g[i][(j + 1) % c], g[i - 1][j - 1]]
    return nq(codeblock(decl.split("\n") + ["print(%s)" % acc]) + "What is printed? (The first index is the row and the second is the column, both counting from 0.)", ans, wr, "",
              "Row %d is [%s]; position %d in that row is %d." % (i, ", ".join(map(str, g[i])), j, ans))


def rand_range(R, d="erl"):
    a, b_ = R.randint(0, 5), R.randint(6, 20)
    if d == "py":
        line = "n = random.randint(%d, %d)" % (a, b_)
        note = "random.randint includes both end values"
    else:
        line = "n = random(%d, %d)" % (a, b_)
        note = "random(a, b) can give a, b or any whole number in between"
    kind = R.randrange(2)
    if kind == 0:
        return nq(codeblock([line]) + "How many different values could n be?", b_ - a + 1, [b_ - a, b_, b_ - a + 2, b_ + 1 if b_ + 1 != b_ - a + 1 else b_ + 2], "",
                  "%s: from %d to %d is %d values." % (note[:1].upper() + note[1:], a, b_, b_ - a + 1))
    x = R.choice([a - 1, b_ + 1, R.randint(a, b_)])
    ok = a <= x <= b_
    return sq(codeblock([line]) + "Could n be %d?" % x, "Yes" if ok else "No", ["No" if ok else "Yes", "Only if the program runs twice", "Only on some computers"],
              "%s, so %d %s." % (note[:1].upper() + note[1:], x, "is possible" if ok else "is impossible"))


def casting(R, d="erl"):
    kind = R.randrange(4)
    a, b_ = R.randint(2, 9), R.randint(2, 9)
    if d == "py":
        rows = [('print("%d" + "%d")' % (a, b_), "%d%d" % (a, b_), [str(a + b_), "an error", "%d %d" % (a, b_)], "Both are strings, so + joins them."),
                ('print(int("%d") + %d)' % (a, b_), str(a + b_), ["%d%d" % (a, b_), "an error", str(a * b_)], "int() turns the string into a number, so they are added."),
                ('print(str(%d) + "%d")' % (a, b_), "%d%d" % (a, b_), [str(a + b_), "an error", str(a * b_)], "str() turns the number into a string, so + joins them."),
                ('print(float(%d))' % a, "%d.0" % a, [str(a), "an error", "%d.00" % a], "float() turns the integer into a real number.")]
    else:
        rows = [('print("%d" + "%d")' % (a, b_), "%d%d" % (a, b_), [str(a + b_), "an error", "%d %d" % (a, b_)], "Both are strings, so + concatenates (joins) them."),
                ('print(int("%d") + %d)' % (a, b_), str(a + b_), ["%d%d" % (a, b_), "an error", str(a * b_)], "int() casts the string to an integer, so they are added."),
                ('print(str(%d) + "%d")' % (a, b_), "%d%d" % (a, b_), [str(a + b_), "an error", str(a * b_)], "str() casts the number to a string, so + concatenates."),
                ('print(%d ^ %d)' % (a, min(b_, 3)), str(a ** min(b_, 3)), [str(a * min(b_, 3)), str(a ^ min(b_, 3)) if (a ^ min(b_, 3)) != a ** min(b_, 3) else str(a + min(b_, 3)), "an error"], "^ means “to the power of” in OCR pseudocode.")]
    c, ans, wr, e = rows[kind]
    return sq(codeblock([c]) + "What is printed?", ans, wr, e)


def trace_iter(R, d="erl"):
    """value of a variable after k passes of a loop (trace table)"""
    x0, add, mul = R.randint(0, 5), R.randint(1, 5), R.choice([1, 2])
    n = R.randint(4, 6)
    k = R.randint(2, n - 1)
    v = R.choice(["x", "total", "count"])
    body = [("set", v, O("+", O("*", V(v), mul), add) if mul > 1 else O("+", V(v), add))]
    prog = [("set", v, x0), ("for", "i", 1, n, body)]
    vals = []
    cur = x0
    for i in range(n):
        cur = cur * mul + add
        vals.append(cur)
    ans = vals[k - 1]
    q = C.html(prog, d) + "In a trace table, what is the value of %s when i = %d, after the line inside the loop has run?" % (v, k)
    return nq(q, ans, [vals[k - 2] if k >= 2 else x0, vals[k], ans + add, vals[-1]], "",
              "%s takes the values %s for i = 1, 2, 3 …; when i = %d it is %d." % (v, ", ".join(map(str, vals)), k, ans))


WORDS = ["Ava", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Leo", "Maya", "Noah", "Olivia", "Ruby", "Sam", "Zara"]


def file_read(R, d="erl"):
    """trace a loop that reads a text file line by line"""
    fn = R.choice(["names.txt", "team.txt", "club.txt", "register.txt"])
    lines = R.sample(WORDS, R.randint(4, 6))
    kind = R.randrange(3)
    k = R.randint(3, 5)
    if d == "py":
        head = ['f = open("%s", "r")' % fn, "count = 0", "for line in f:", "    line = line.strip()"]
        cond = {0: "len(line) > %d" % k, 1: None, 2: None}[kind]
        if kind == 0:
            body = ["    if %s:" % cond, "        count = count + 1"]
            tail = ["f.close()", "print(count)"]
        elif kind == 1:
            body = ["    count = count + 1"]
            tail = ["f.close()", "print(count)"]
        else:
            head[1] = 'last = ""'
            body = ["    last = line"]
            tail = ["f.close()", "print(last)"]
        code = head + body + tail
    else:
        head = ['myFile = open("%s")' % fn, "count = 0", "while NOT myFile.endOfFile()", "    line = myFile.readLine()"]
        if kind == 0:
            body = ["    if line.length > %d then" % k, "        count = count + 1", "    endif"]
            out = "count"
        elif kind == 1:
            body = ["    count = count + 1"]
            out = "count"
        else:
            head[1] = 'last = ""'
            body = ["    last = line"]
            out = "last"
        code = head + body + ["endwhile", "myFile.close()", "print(%s)" % out]
    q = "The file <b>%s</b> contains these lines:<br>%s<br>" % (fn, ", ".join(lines)) + codeblock(code) + "What is printed when this code runs?"
    if kind == 0:
        ans = sum(1 for w in lines if len(w) > k)
        return nq(q, ans, [len(lines), sum(1 for w in lines if len(w) >= k), len(lines) - ans, ans + 1], "",
                  "Names with more than %d letters: %s, so the count is %d." % (k, ", ".join(w for w in lines if len(w) > k) or "none", ans))
    if kind == 1:
        return nq(q, len(lines), [len(lines) - 1, len(lines) + 1, 0, 1], "", "The loop runs once for each of the %d lines until the end of the file." % len(lines))
    return sq(q, lines[-1], [lines[0], lines[1], lines[-2]], "Each pass overwrites last, so after the final line it holds %s." % lines[-1])
