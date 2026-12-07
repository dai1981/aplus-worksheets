# -*- coding: utf-8 -*-
"""India CBSE Computer Science (083): Python generators (octal, strings, lists, tuples, dictionaries, modules,
exceptions, files, stack, SQL with GROUP BY). British English."""
from cs_common import it, nq, sq

NB = " "


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def code(lines):
    return "<span class='code'>" + "<br>".join(esc(l).replace("  ", NB + NB) for l in lines) + "</span>"


OUT = "What is the output of this Python code?"


def pyrepr(x):
    if isinstance(x, str):
        return "'%s'" % x
    if isinstance(x, list):
        return "[" + ", ".join(pyrepr(y) for y in x) + "]"
    if isinstance(x, tuple):
        return "(" + ", ".join(pyrepr(y) for y in x) + ("," if len(x) == 1 else "") + ")"
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (pyrepr(k), pyrepr(v)) for k, v in x.items()) + "}"
    return str(x)


def show(x):
    """what print() shows"""
    return x if isinstance(x, str) else pyrepr(x)


# ------------------------------------------------------------ number systems
def octal(R):
    kind = R.randrange(4)
    if kind == 0:
        n = R.randint(9, 511)
        o = format(n, "o")
        return nq("Convert the octal number <b>(%s)₈</b> to decimal." % o, n, [int(o), int(o, 16) if all(c in "0123456789" for c in o) else n + 8, n + 1, n - 8],
                  "", "Multiply each digit by its place value (64, 8, 1): %s = %d." % (" + ".join("%s × %d" % (d, 8 ** (len(o) - 1 - i)) for i, d in enumerate(o)), n))
    if kind == 1:
        n = R.randint(9, 511)
        o = format(n, "o")
        wr = [format(n + 1, "o"), o[::-1], format(n - 1, "o"), str(n)]
        return sq("Convert the decimal number <b>%d</b> to octal." % n, "(%s)₈" % o, ["(%s)₈" % w for w in wr if w != o],
                  "Divide by 8 repeatedly and read the remainders from bottom to top: %d = (%s)₈." % (n, o))
    if kind == 2:
        n = R.randint(9, 511)
        bn, o = format(n, "b"), format(n, "o")
        groups = []
        s = bn.zfill((len(bn) + 2) // 3 * 3)
        for i in range(0, len(s), 3):
            groups.append(s[i:i + 3])
        wr = [format(n + 8, "o"), format(int(bn[::-1], 2), "o"), format(n, "x")]
        return sq("Convert the binary number <b>(%s)₂</b> to octal." % bn, "(%s)₈" % o, ["(%s)₈" % w for w in wr if w != o],
                  "Group the bits in threes from the right: %s → %s." % (" ".join(groups), " ".join(str(int(g, 2)) for g in groups)))
    n = R.randint(17, 255)
    h, o = format(n, "X"), format(n, "o")
    wr = [format(n + 1, "o"), format(n, "d"), format(n * 2, "o")]
    return sq("Convert the hexadecimal number <b>(%s)₁₆</b> to octal." % h, "(%s)₈" % o, ["(%s)₈" % w for w in wr if w != o],
              "First convert to binary (%s), then group the bits in threes from the right: (%s)₈." % (format(n, "b"), o))


# ------------------------------------------------------------ strings
WORDS = ["COMPUTER", "PYTHON", "KEYBOARD", "NETWORK", "INTERNET", "VARIABLE", "FUNCTION", "MONITOR", "PROGRAM", "DATABASE", "BANGALORE", "CHENNAI", "MUMBAI", "KOLKATA"]


def py_string(R):
    w = R.choice(WORDS)
    kind = R.randrange(7)
    v = "s"
    if kind == 0:
        a = R.randint(0, len(w) - 3)
        b = R.randint(a + 2, len(w))
        ans = w[a:b]
        wr = [w[a:b + 1], w[a + 1:b + 1], w[a - 1:b] if a > 0 else w[a:b - 1], w[a + 1:b]]
        return sq(code(['%s = "%s"' % (v, w), "print(%s[%d:%d])" % (v, a, b)]) + OUT, ans, wr,
                  "Slicing starts at index %d and stops before index %d, so it gives %s." % (a, b, ans))
    if kind == 1:
        i = R.randint(1, len(w) - 1)
        ans = w[-i]
        wr = [w[i] if i < len(w) else w[0], w[-i - 1] if i < len(w) else w[1], w[-i + 1] if i > 1 else w[1], w[i - 1]]
        return sq(code(['%s = "%s"' % (v, w), "print(%s[-%d])" % (v, i)]) + OUT, ans, wr,
                  "Negative indexes count from the end: -1 is the last character, so -%d is %s." % (i, ans))
    if kind == 2:
        c = R.choice(sorted(set(w)))
        n = w.count(c)
        return nq(code(['%s = "%s"' % (v, w), 'print(%s.count("%s"))' % (v, c)]) + OUT, n, [n + 1, w.find(c), len(w), n - 1], "",
                  "count() returns how many times %s appears in %s: %d." % (c, w, n))
    if kind == 3:
        c = R.choice(sorted(set(w)))
        n = w.find(c)
        return nq(code(['%s = "%s"' % (v, w), 'print(%s.find("%s"))' % (v, c)]) + OUT, n, [n + 1, w.count(c), w.rfind(c) if w.rfind(c) != n else n + 2, -1], "",
                  "find() returns the index of the first %s, counting from 0: %d." % (c, n))
    if kind == 4:
        s = R.choice(["data science", "hello world", "cbse board exam", "python is fun", "india gate delhi"])
        ans = s.title()
        wr = [s.upper(), s.capitalize(), s.swapcase(), s]
        return sq(code(['%s = "%s"' % (v, s), "print(%s.title())" % v]) + OUT, ans, wr, "title() makes the first letter of every word a capital letter.")
    if kind == 5:
        s = R.choice(["red,green,blue", "Delhi,Pune,Agra,Goa", "10,20,30,40", "a,b,c"])
        p = s.split(",")
        n = len(p)
        return nq(code(['%s = "%s"' % (v, s), 'print(len(%s.split(",")))' % v]) + OUT, n, [len(s), n - 1, n + 1, s.count(",")], "",
                  "split(\",\") cuts the string at every comma and gives a list of %d items." % n)
    k = R.randint(2, 3)
    t = R.choice(["ab", "Hi", "xy", "No"])
    ans = t * k
    wr = [t + str(k), t * (k + 1), (t + " ") * k, t]
    return sq(code(['print("%s" * %d)' % (t, k)]) + OUT, ans, [x.strip() for x in wr], "* repeats a string: \"%s\" * %d = %s." % (t, k, ans))


# ------------------------------------------------------------ lists
def py_list(R):
    xs = R.sample(range(1, 40), R.randint(4, 6))
    kind = R.randrange(7)
    L = "nums = " + pyrepr(xs)
    if kind == 0:
        x = R.randint(41, 60)
        ys = xs + [x]
        return sq(code([L, "nums.append(%d)" % x, "print(nums)"]) + OUT, pyrepr(ys), [pyrepr([x] + xs), pyrepr(xs + [[x]]), pyrepr(xs)], "append() adds one item to the end of the list.")
    if kind == 1:
        i, x = R.randint(0, len(xs) - 1), R.randint(41, 60)
        ys = xs[:]
        ys.insert(i, x)
        w1 = xs[:]
        w1.insert(i + 1, x)
        w2 = xs[:]
        w2[i] = x
        return sq(code([L, "nums.insert(%d, %d)" % (i, x), "print(nums)"]) + OUT, pyrepr(ys), [pyrepr(w1), pyrepr(w2), pyrepr(xs + [x])],
                  "insert(%d, %d) puts %d at index %d and moves the later items one place to the right." % (i, x, x, i))
    if kind == 2:
        ys = xs[:]
        p = ys.pop()
        return sq(code([L, "x = nums.pop()", "print(x, len(nums))"]) + OUT, "%d %d" % (p, len(ys)), ["%d %d" % (xs[0], len(ys)), "%d %d" % (p, len(xs)), "%d %d" % (xs[0], len(xs))],
                  "pop() with no index removes and returns the last item, %d; %d items are left." % (p, len(ys)))
    if kind == 3:
        ys = sorted(xs)
        return sq(code([L, "nums.sort()", "print(nums)"]) + OUT, pyrepr(ys), [pyrepr(sorted(xs, reverse=True)), pyrepr(xs[::-1]), pyrepr(xs)], "sort() arranges the list in ascending order and changes the list itself.")
    if kind == 4:
        a = R.randint(0, len(xs) - 2)
        ys = xs[a:]
        return sq(code([L, "print(nums[%d:])" % a]) + OUT, pyrepr(ys), [pyrepr(xs[a + 1:]), pyrepr(xs[:a]), pyrepr(xs[:a + 1])], "nums[%d:] gives the items from index %d to the end." % (a, a))
    if kind == 5:
        s = sum(xs)
        return nq(code([L, "print(sum(nums) - max(nums))"]) + OUT, s - max(xs), [s, s - min(xs), max(xs), s - max(xs) + 1], "", "sum = %d and max = %d, so %d − %d = %d." % (s, max(xs), s, max(xs), s - max(xs)))
    x = R.choice(xs)
    ys = xs[:]
    ys.remove(x)
    return sq(code([L, "nums.remove(%d)" % x, "print(nums)"]) + OUT, pyrepr(ys), [pyrepr(xs), pyrepr(xs[1:]), pyrepr(xs[:-1]), pyrepr([y for j, y in enumerate(xs) if j != (xs.index(x) + 1) % len(xs)])],
              "remove(%d) deletes the first item with the value %d (not the item at index %d)." % (x, x, x))


# ------------------------------------------------------------ tuples and dictionaries
CITIES = ["Delhi", "Pune", "Agra", "Goa", "Patna", "Surat", "Kochi", "Indore"]


def py_tuple(R):
    xs = tuple(R.sample(range(1, 30), R.randint(4, 6)))
    kind = R.randrange(5)
    T = "t = " + pyrepr(xs)
    if kind == 0:
        i = R.randint(1, len(xs) - 1)
        return sq(code([T, "print(t[%d])" % i]) + OUT, str(xs[i]), [str(xs[i - 1]), str(xs[i + 1]) if i + 1 < len(xs) else str(xs[0]), str(xs[-i])], "Tuples are indexed from 0 like lists, so t[%d] is %d." % (i, xs[i]))
    if kind == 1:
        ys = xs + xs[:2]
        return nq(code([T, "u = t + t[:2]", "print(len(u))"]) + OUT, len(ys), [len(xs), len(xs) + 1, 2, len(xs) * 2], "", "t[:2] has 2 items, so the joined tuple has %d + 2 = %d items." % (len(xs), len(ys)))
    if kind == 2:
        return sq(code([T, "t[0] = 100", "print(t)"]) + "What happens when this code runs?", "TypeError: a tuple cannot be changed",
                  ["(100" + pyrepr(xs)[pyrepr(xs).index(","):], pyrepr(xs), "IndexError: index out of range"], "Tuples are immutable: their items cannot be changed, so Python raises a TypeError.")
    if kind == 3:
        a, b = R.sample(range(1, 20), 2)
        return sq(code(["a, b = %d, %d" % (a, b), "a, b = b, a", "print(a, b)"]) + OUT, "%d %d" % (b, a), ["%d %d" % (a, b), "%d %d" % (b, b), "%d %d" % (a, a)],
                  "Tuple packing and unpacking swaps the two values in one line.")
    x = R.choice(xs)
    return nq(code([T, "print(t.index(%d))" % x]) + OUT, xs.index(x), [x, xs.index(x) + 1, len(xs), xs.count(x) + 3], "", "index(%d) gives the position of %d, counting from 0." % (x, x))


def py_dict(R):
    ks = R.sample(CITIES, R.randint(3, 4))
    vs = R.sample(range(10, 99), len(ks))
    d = dict(zip(ks, vs))
    D = "d = " + pyrepr(d)
    kind = R.randrange(6)
    if kind == 0:
        k = R.choice(ks)
        return sq(code([D, "print(d['%s'])" % k]) + OUT, str(d[k]), [str(v) for v in vs if v != d[k]] + [k], "A dictionary is looked up by key: d['%s'] is %d." % (k, d[k]))
    if kind == 1:
        k, n = R.choice(ks), R.randint(1, 9)
        return nq(code([D, "d['%s'] = d['%s'] + %d" % (k, k, n), "print(d['%s'])" % k]) + OUT, d[k] + n, [d[k], n, d[k] + n + 1, d[k] * n], "", "The value for '%s' becomes %d + %d." % (k, d[k], n))
    if kind == 2:
        k = R.choice([c for c in CITIES if c not in ks])
        return nq(code([D, "d['%s'] = 5" % k, "print(len(d))"]) + OUT, len(ks) + 1, [len(ks), len(ks) + 2, 5, len(ks) * 2], "", "A new key is added, so the dictionary has %d pairs." % (len(ks) + 1))
    if kind == 3:
        k = R.choice([c for c in CITIES if c not in ks])
        return sq(code([D, "print(d.get('%s', 0))" % k]) + OUT, "0", ["None", "KeyError", str(vs[0])], "get() returns the default value 0 when the key is missing, instead of raising a KeyError.")
    if kind == 4:
        return sq(code([D, "print(list(d.keys()))"]) + OUT, pyrepr(ks), [pyrepr(vs), pyrepr(list(zip(ks, vs))[:2]), pyrepr(ks[::-1])], "keys() gives the keys in the order they were added.")
    k = R.choice([c for c in CITIES if c not in ks])
    return sq(code([D, "print(d['%s'])" % k]) + "What happens when this code runs?", "KeyError", ["0", "None", "IndexError"], "Looking up a key that is not in the dictionary with [ ] raises a KeyError.")


# ------------------------------------------------------------ flow of control
def py_loop(R):
    kind = R.randrange(4)
    if kind == 0:
        a, b, s = R.choice([(1, 10, 2), (2, 15, 3), (0, 20, 5), (10, 0, -2), (5, 30, 5), (1, 8, 1), (20, 5, -5)])
        xs = list(range(a, b, s))
        return nq(code(["for i in range(%d, %d, %d):" % (a, b, s), "  print(i, end=' ')"]) + "How many numbers are printed?", len(xs), [len(xs) + 1, len(xs) - 1, abs(b - a), abs(b - a) // abs(s) + 1 if abs(b - a) // abs(s) + 1 != len(xs) else len(xs) + 2], "",
                  "range(%d, %d, %d) gives %s: %d numbers. The stop value is never included." % (a, b, s, ", ".join(map(str, xs)), len(xs)))
    if kind == 1:
        n = R.randint(4, 9)
        f = 1
        for i in range(1, n + 1):
            f *= i
        return nq(code(["f = 1", "for i in range(1, %d):" % (n + 1), "  f = f * i", "print(f)"]) + OUT, f, [f // n, f * (n + 1), sum(range(1, n + 1)), f + 1], "", "The loop multiplies 1 × 2 × … × %d = %d (the factorial of %d)." % (n, f, n))
    if kind == 2:
        n = R.randint(1000, 99999)
        s = sum(int(c) for c in str(n))
        return nq(code(["n = %d" % n, "s = 0", "while n > 0:", "  s = s + n % 10", "  n = n // 10", "print(s)"]) + OUT, s, [len(str(n)), int(str(n)[::-1]), s + 1, n % 10], "",
                  "n %% 10 takes the last digit and n // 10 removes it, so the loop adds the digits: %d." % s)
    n = R.randint(12, 60)
    c = sum(1 for i in range(1, n + 1) if n % i == 0)
    return nq(code(["n = %d" % n, "c = 0", "for i in range(1, n + 1):", "  if n % i == 0:", "    c = c + 1", "print(c)"]) + OUT, c, [c + 1, c - 1, n // 2, c + 2], "",
              "The loop counts the factors of %d: %s." % (n, ", ".join(str(i) for i in range(1, n + 1) if n % i == 0)))


# ------------------------------------------------------------ functions and modules
def py_func(R):
    kind = R.randrange(4)
    if kind == 0:
        a, b = R.randint(2, 9), R.randint(2, 9)
        return nq(code(["def area(l, b=%d):" % b, "  return l * b", "print(area(%d) + area(%d, 1))" % (a, a)]) + OUT, a * b + a, [a * b, a * b * 2, a + b, a * b + 1], "",
                  "area(%d) uses the default b = %d, giving %d; area(%d, 1) gives %d; total %d." % (a, b, a * b, a, a, a * b + a))
    if kind == 1:
        x, y = R.randint(2, 20), R.randint(2, 20)
        return nq(code(["x = %d" % x, "def change():", "  x = %d" % y, "  return x", "change()", "print(x)"]) + OUT, x, [y, x + y, 0, y + 1], "",
                  "The x inside change() is a local variable. The global x is still %d." % x)
    if kind == 2:
        x, y = R.randint(2, 20), R.randint(2, 9)
        return nq(code(["x = %d" % x, "def add():", "  global x", "  x = x + %d" % y, "add()", "add()", "print(x)"]) + OUT, x + 2 * y, [x + y, x, 2 * y, x + 3 * y], "",
                  "global x lets the function change the global variable; it is called twice: %d + %d + %d." % (x, y, y))
    a, b = R.randint(2, 9), R.randint(2, 9)
    return sq(code(["def calc(a, b):", "  return a + b, a * b", "print(calc(%d, %d))" % (a, b)]) + OUT, "(%d, %d)" % (a + b, a * b),
              ["%d" % (a + b), "[%d, %d]" % (a + b, a * b), "%d %d" % (a + b, a * b)], "A function that returns several values returns them as a tuple.")


MODS = [("math.sqrt(49)", "7.0"), ("math.ceil(4.2)", "5"), ("math.floor(4.8)", "4"), ("math.pow(2, 3)", "8.0"), ("abs(-7)", "7"), ("round(3.567, 2)", "3.57"),
        ("statistics.mean([2, 4, 9])", "5"), ("statistics.median([3, 1, 7])", "3"), ("statistics.mode([2, 5, 5, 1])", "5"), ("math.fabs(-2.5)", "2.5"),
        ("int(7.9)", "7"), ("len('India')", "5"), ("max(3, 9, 4)", "9"), ("min('cab')", "a"), ("2 ** 5", "32"), ("17 // 5", "3"), ("17 % 5", "2"), ("-17 // 5", "-4"),
        ("math.sqrt(81)", "9.0"), ("math.ceil(7.01)", "8"), ("math.floor(-2.5)", "-3"), ("math.pi > 3.14", "True"), ("round(7.5)", "8"), ("round(2.345, 1)", "2.3"),
        ("statistics.mean([10, 20, 60])", "30"), ("statistics.median([4, 8, 6, 2])", "5.0"), ("statistics.mode(['a', 'b', 'b'])", "b"), ("math.pow(5, 2)", "25.0"),
        ("divmod(17, 5)", "(3, 2)"), ("max('apple', 'mango')", "mango"), ("sum([3, 4, 5])", "12"), ("2 ** 3 ** 2", "512"), ("10 / 4", "2.5"), ("10 // 4", "2"),
        ("str(5) + '5'", "55"), ("'5' * 3", "555"), ("bool(0)", "False"), ("bool('0')", "True")]


def py_module(R):
    if R.random() < 0.3:
        a, b = R.choice([(1, 6), (5, 10), (1, 100), (0, 9), (10, 20)])
        kind = R.choice(["randint", "randrange"])
        if kind == "randint":
            return sq("Which value can <b>random.randint(%d, %d)</b> NOT return?" % (a, b), str(b + 1), [str(a), str(b), str((a + b) // 2)], "randint(%d, %d) gives a whole number from %d to %d, both included." % (a, b, a, b))
        return sq("Which value can <b>random.randrange(%d, %d)</b> NOT return?" % (a, b), str(b), [str(a), str(b - 1), str((a + b) // 2)], "randrange(%d, %d) stops before %d, like range()." % (a, b, b))
    e, v = R.choice(MODS)
    wr = [x for _, x in MODS if x != v]
    alt = {"7.0": "7", "8.0": "8", "3.57": "3.56", "-4": "-3", "5": "6", "4": "5", "2.5": "-2.5", "3": "4"}.get(v)
    ws = ([alt] if alt else []) + R.sample(wr, 3)
    return sq("What does <b>%s</b> return?" % e, v, ws, "%s returns %s." % (e, v))


# ------------------------------------------------------------ exceptions
EXC = [("print(10 / 0)", "ZeroDivisionError", "dividing by zero"), ("int('ten')", "ValueError", "the text cannot be turned into an integer"),
       ("[1, 2, 3][5]", "IndexError", "there is no index 5"), ("{'a': 1}['b']", "KeyError", "the key 'b' does not exist"),
       ("'5' + 5", "TypeError", "a string and an integer cannot be added"), ("print(total)", "NameError", "the variable total was never created"),
       ("import mathss", "ModuleNotFoundError", "there is no module with that name"), ("open('missing.txt')", "FileNotFoundError", "the file does not exist"),
       ("len(5)", "TypeError", "an integer has no length"), ("float('3.5kg')", "ValueError", "the text is not a number"), ("(1, 2)[2]", "IndexError", "a tuple of two items has indexes 0 and 1")]
EXN = sorted({x for _, x, _ in EXC})


def py_except(R):
    kind = R.randrange(3)
    if kind < 2:
        c, x, why = R.choice(EXC)
        return sq("Which exception does this code raise?" + code([c]), x, [y for y in EXN if y != x], "%s: %s." % (x, why))
    a, b = R.randint(5, 50), R.choice([0, 0, R.randint(2, 9)])
    lines = ["try:", "  x = %d / %d" % (a, b), "  print('A')", "except ZeroDivisionError:", "  print('B')", "finally:", "  print('C')"]
    ans = "B C" if b == 0 else "A C"
    return sq(code(lines) + "What is printed? (each word on its own line)", ans, ["A B C", "B", "A", "C"] if b == 0 else ["A B C", "A", "B C", "C"],
              ("Dividing by 0 jumps straight to the except block, so A is not printed. " if b == 0 else "No error happens, so the except block is skipped. ") + "The finally block always runs.")


# ------------------------------------------------------------ files
FMODES = [("'r'", "opens a text file for reading; error if it does not exist"), ("'w'", "opens a file for writing and deletes what was in it"),
          ("'a'", "opens a file to add data at the end"), ("'r+'", "opens an existing file for reading and writing"),
          ("'rb'", "opens a binary file for reading"), ("'wb'", "opens a binary file for writing"),
          ("'w+'", "opens a file for writing and reading, deleting the old contents"), ("'ab'", "opens a binary file to add data at the end")]
FUNCS = [("read()", "reads the whole file as one string"), ("readline()", "reads one line"), ("readlines()", "reads all lines into a list"),
         ("write()", "writes one string to a file"), ("writelines()", "writes a list of strings to a file"), ("seek(0)", "moves the file pointer to the start"),
         ("tell()", "returns the position of the file pointer"), ("close()", "closes the file and saves the data"),
         ("pickle.dump()", "writes a Python object to a binary file"), ("pickle.load()", "reads a Python object from a binary file"),
         ("csv.writer()", "creates an object for writing rows to a CSV file"), ("csv.reader()", "reads a CSV file row by row as lists"),
         ("writerow()", "writes one row to a CSV file"), ("with open(...) as f:", "opens a file and closes it automatically")]
LINES = [["India is my country", "I love my country", "Jai Hind"], ["Python is easy", "Python is powerful", "Learn Python"],
         ["Red", "Green", "Blue", "Yellow"], ["The sun rises in the east", "The earth goes round the sun"], ["Rahul 45", "Meera 38", "Arjun 50", "Kavya 41"],
         ["Mango Apple Banana", "Guava", "Papaya Mango"], ["Taj Mahal is in Agra", "Qutub Minar is in Delhi", "Charminar is in Hyderabad"],
         ["We study Computer Science", "We use Python", "We write programs", "We test programs"], ["One", "Two Three", "Four Five Six"],
         ["Cricket is popular", "Hockey is the national game", "Chess was invented in India"], ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
         ["Save water", "Save trees", "Save energy"], ["Ravi scored 90", "Asha scored 85", "Ravi won the prize"]]


def py_file(R):
    ls = R.choice(LINES)
    txt = "\\n".join(ls)
    show_ = "<span class='code'>" + "<br>".join(esc(l) for l in ls) + "</span>"
    kind = R.randrange(5)
    head = "The file <b>data.txt</b> contains these lines:" + show_
    if kind == 0:
        return nq(head + code(["f = open('data.txt')", "print(len(f.readlines()))", "f.close()"]) + OUT, len(ls), [len(ls) + 1, len(ls) - 1, sum(len(l.split()) for l in ls), 1], "",
                  "readlines() returns a list with one item per line: %d lines." % len(ls))
    if kind == 1:
        n = sum(len(l.split()) for l in ls)
        return nq(head + code(["f = open('data.txt')", "print(len(f.read().split()))", "f.close()"]) + OUT, n, [len(ls), n + 1, n - 1, n + len(ls)], "",
                  "read() gives the whole text and split() cuts it at spaces and newlines: %d words." % n)
    if kind == 2:
        w = R.choice(ls[0].split())
        n = sum(1 for l in ls for x in l.split() if x == w)
        c = sum(1 for l in ls if l.startswith(ls[0][0]))
        return nq(head + code(["f = open('data.txt')", "c = 0", "for line in f:", "  if line[0] == '%s':" % ls[0][0], "    c = c + 1", "print(c)"]) + OUT, c, [c + 1, len(ls), c - 1 if c > 1 else len(ls) + 1, 0], "",
                  "The loop counts the lines that start with %s: %d." % (ls[0][0], c))
    if kind == 3:
        n = len(ls[0]) + 1
        return nq(head + code(["f = open('data.txt')", "f.readline()", "print(f.tell())", "f.close()"]) + "What is printed? (Each line ends with one newline character.)", n,
                  [n - 1, 0, len(ls), n + 1], "", "After reading the first line (%d characters plus the newline) the file pointer is at position %d." % (len(ls[0]), n))
    return sq(head + code(["f = open('data.txt', 'w')", "f.write('Hello')", "f.close()"]) + "What does data.txt contain after this code runs?", "only Hello",
              ["the old lines followed by Hello", "Hello followed by the old lines", "nothing"], "Mode 'w' deletes the old contents before writing.")


# ------------------------------------------------------------ stack with a list
def py_stack(R):
    st, ops, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop())
            ops.append("s.pop()")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append("s.append(%d)" % x)
    if not st:
        return None
    kind = R.randrange(3)
    if kind == 0:
        return sq(code(["s = []"] + ops + ["print(s)"]) + OUT, pyrepr(st), [pyrepr(st[::-1]), pyrepr(st[1:]), pyrepr(st + out[-1:]) if out else pyrepr(st[:-1])],
                  "append() pushes on top (the end of the list) and pop() removes the last item: LIFO.")
    if kind == 1:
        return sq(code(["s = []"] + ops + ["print(s[-1])"]) + "Which value is at the top of the stack?", str(st[-1]), [str(st[0])] + [str(x) for x in out[-2:]] + [str(len(st))],
                  "The top of a stack kept in a list is its last item, s[-1] = %d." % st[-1])
    return nq(code(["s = []"] + ops + ["print(len(s))"]) + OUT, len(st), [len(st) + 1, len(ops), sum(1 for o in ops if "append" in o), len(st) - 1], "",
              "Each push adds one item and each pop removes one: %d items remain." % len(st))


# ------------------------------------------------------------ SQL with aggregates
STU = [("Aarav", "XI", "Delhi", 82), ("Diya", "XII", "Pune", 91), ("Ishaan", "XI", "Pune", 67), ("Meera", "XII", "Delhi", 74), ("Kabir", "XI", "Chennai", 88),
       ("Ananya", "XII", "Chennai", 59), ("Rohan", "XII", "Delhi", 95), ("Saanvi", "XI", "Delhi", 70), ("Vihaan", "XI", "Pune", 77), ("Tara", "XII", "Pune", 84)]


def table(rows):
    h = "<table class='sn-table'><tr><th>Name</th><th>Class</th><th>City</th><th>Marks</th></tr>"
    return "<b>STUDENT</b>" + h + "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql_agg(R):
    rows = R.sample(STU, R.randint(6, 8))
    kind = R.randrange(6)
    if kind == 0:
        n = R.choice([60, 70, 75, 80, 85])
        c = sum(1 for r in rows if r[3] > n)
        q = "SELECT COUNT(*) FROM STUDENT WHERE Marks &gt; %d;" % n
        return nq(table(rows) + "What does this query return?<span class='code'>%s</span>" % q, c, [c + 1, len(rows), len(rows) - c, c - 1], "", "%d rows have Marks greater than %d." % (c, n))
    if kind == 1:
        city = R.choice(sorted({r[2] for r in rows}))
        s = sum(r[3] for r in rows if r[2] == city)
        q = "SELECT SUM(Marks) FROM STUDENT WHERE City = '%s';" % city
        return nq(table(rows) + "What does this query return?<span class='code'>%s</span>" % q, s, [sum(r[3] for r in rows), max(r[3] for r in rows if r[2] == city), s + 10, s - 10], "",
                  "The marks of students from %s add up to %d." % (city, s))
    if kind == 2:
        m = max(r[3] for r in rows)
        cl = R.choice(["XI", "XII"])
        sub = [r[3] for r in rows if r[1] == cl]
        if not sub:
            return None
        q = "SELECT MAX(Marks) FROM STUDENT WHERE Class = '%s';" % cl
        return nq(table(rows) + "What does this query return?<span class='code'>%s</span>" % q, max(sub), [min(sub), m if m != max(sub) else m + 1, sum(sub), len(sub)], "", "The highest mark in class %s is %d." % (cl, max(sub)))
    if kind == 3:
        g = {}
        for r in rows:
            g[r[2]] = g.get(r[2], 0) + 1
        return nq(table(rows) + "How many rows does this query return?<span class='code'>SELECT City, COUNT(*) FROM STUDENT GROUP BY City;</span>", len(g), [len(rows), len(g) + 1, max(g.values()), 1], "",
                  "GROUP BY City makes one row for each different city: %s." % ", ".join(sorted(g)))
    if kind == 4:
        g = {}
        for r in rows:
            g[r[2]] = g.get(r[2], 0) + 1
        k = R.choice([2, 3])
        a = sum(1 for v in g.values() if v >= k)
        return nq(table(rows) + "How many rows does this query return?<span class='code'>SELECT City FROM STUDENT GROUP BY City HAVING COUNT(*) &gt;= %d;</span>" % k, a, [len(g), a + 1, len(rows), a - 1 if a > 0 else len(g) + 1], "",
                  "HAVING keeps only the groups with at least %d students: %s." % (k, ", ".join(sorted(c for c, v in g.items() if v >= k)) or "none"))
    o = sorted(rows, key=lambda r: -r[3])
    return sq(table(rows) + "Whose name is in the first row of the result?<span class='code'>SELECT Name FROM STUDENT ORDER BY Marks DESC;</span>", o[0][0], [o[-1][0], rows[0][0], o[1][0]],
              "DESC sorts from the highest mark down, so the first row is %s with %d." % (o[0][0], o[0][3]))


def sql_where(R):
    rows = R.sample(STU, R.randint(6, 8))
    kind = R.randrange(5)
    if kind == 0:
        a = R.choice([60, 65, 70, 75])
        b = a + R.choice([10, 15, 20])
        hit = [r for r in rows if a <= r[3] <= b]
        q = "SELECT Name FROM STUDENT WHERE Marks BETWEEN %d AND %d;" % (a, b)
        e = "BETWEEN includes both ends, %d and %d." % (a, b)
    elif kind == 1:
        cs = R.sample(sorted({r[2] for r in rows}), 2)
        hit = [r for r in rows if r[2] in cs]
        q = "SELECT Name FROM STUDENT WHERE City IN ('%s', '%s');" % tuple(cs)
        e = "IN matches any value in the list."
    elif kind == 2:
        ch = R.choice(sorted({r[0][0] for r in rows}))
        hit = [r for r in rows if r[0].startswith(ch)]
        q = "SELECT Name FROM STUDENT WHERE Name LIKE '%s%%';" % ch
        e = "'%s%%' matches names that start with %s; %% stands for any number of characters." % (ch, ch)
    elif kind == 3:
        ch = R.choice(sorted({r[0][-1] for r in rows}))
        hit = [r for r in rows if r[0].endswith(ch)]
        q = "SELECT Name FROM STUDENT WHERE Name LIKE '%%%s';" % ch
        e = "'%%%s' matches names that end with %s." % (ch, ch)
    else:
        cl = R.choice(["XI", "XII"])
        n = R.choice([70, 75, 80])
        hit = [r for r in rows if r[1] == cl and r[3] >= n]
        q = "SELECT Name FROM STUDENT WHERE Class = '%s' AND Marks &gt;= %d;" % (cl, n)
        e = "Both conditions must be true."
    c = len(hit)
    return nq(table(rows) + "How many rows does this query return?<span class='code'>%s</span>" % q, c, [c + 1, c - 1, len(rows) - c, len(rows)], "",
              e + " Matching: %s." % (", ".join(r[0] for r in hit) if hit else "none"))


def rel_terms(R):
    rows = R.sample(STU, R.randint(4, 8))
    kind = R.randrange(3)
    if kind == 0:
        return nq(table(rows) + "What is the <b>degree</b> of the relation STUDENT?", 4, [len(rows), 5, 3, len(rows) + 4], "", "The degree is the number of attributes (columns): 4.")
    if kind == 1:
        return nq(table(rows) + "What is the <b>cardinality</b> of the relation STUDENT?", len(rows), [4, len(rows) + 1, len(rows) - 1, len(rows) * 4], "",
                  "The cardinality is the number of tuples (rows): %d." % len(rows))
    a, b = R.randint(3, 8), R.randint(2, 6)
    da, db = R.randint(2, 5), R.randint(2, 5)
    k = R.randrange(2)
    if k == 0:
        return nq("Table A has %d rows and %d columns. Table B has %d rows and %d columns. What is the <b>cardinality</b> of the Cartesian product A × B?" % (a, da, b, db), a * b,
                  [a + b, da * db, da + db, a * b + 1], "", "The Cartesian product pairs every row of A with every row of B: %d × %d = %d rows." % (a, b, a * b))
    return nq("Table A has %d rows and %d columns. Table B has %d rows and %d columns. What is the <b>degree</b> of the Cartesian product A × B?" % (a, da, b, db), da + db,
              [da * db, a * b, a + b, da + db + 1], "", "The columns of both tables are put side by side: %d + %d = %d columns." % (da, db, da + db))


def net_calc(R):
    kind = R.randrange(3)
    if kind == 0:
        mb = R.choice([5, 10, 20, 40, 50, 100])
        rate = R.choice([2, 4, 5, 8, 10, 20])
        t = mb * 8 / rate
        if t != int(t):
            return None
        t = int(t)
        return nq("A file of %d MB is sent over a link of %d Mbps. About how many seconds does it take? (1 byte = 8 bits; ignore overheads)" % (mb, rate), t,
                  [mb // rate if mb // rate != t else t + 1, mb * rate, t * 8, t // 2 if t // 2 != t else t + 2], "seconds", "%d MB = %d Mb, and %d ÷ %d = %d seconds." % (mb, mb * 8, mb * 8, rate, t))
    if kind == 1:
        kbps = R.choice([256, 512, 1024, 2048])
        return nq("How many bits per second is <b>%d Kbps</b>? (1 Kbps = 1024 bps)" % kbps, kbps * 1024, [kbps * 1000, kbps * 8, kbps * 1024 * 8, kbps], "bps", "%d × 1024 = %d bps." % (kbps, kbps * 1024))
    n = R.randint(4, 12)
    k = R.randrange(2)
    if k == 0:
        return nq("In a star topology, how many cables are needed to connect <b>%d</b> computers to a central switch?" % n, n, [n - 1, n * (n - 1) // 2, n + 1, 2 * n], "",
                  "Each computer has its own cable to the switch: %d cables." % n)
    return nq("In a fully connected mesh, how many links are needed between <b>%d</b> computers?" % n, n * (n - 1) // 2, [n * (n - 1), n, n - 1, n * n], "",
              "Every pair is joined once: n(n − 1)/2 = %d × %d ÷ 2 = %d." % (n, n - 1, n * (n - 1) // 2))


def ident(R):
    good = ["total_marks", "_count", "Name2", "studentAge", "roll_no", "x1", "MAX_SIZE", "sum_of_digits", "pin_code", "area"]
    bad = [("2name", "it starts with a digit"), ("roll no", "it contains a space"), ("for", "it is a keyword"), ("total-marks", "it contains a hyphen"),
           ("class", "it is a keyword"), ("marks%", "it contains the special character %"), ("True", "it is a keyword"), ("my@mail", "it contains the special character @"),
           ("import", "it is a keyword"), ("1st_rank", "it starts with a digit")]
    if R.random() < 0.5:
        b, why = R.choice(bad)
        return sq("Which of these is NOT a valid Python identifier?", b, R.sample(good, 3), "%s is not valid because %s." % (b, why))
    g = R.choice(good)
    return sq("Which of these is a valid Python identifier?", g, [b for b, _ in R.sample(bad, 3)], "%s uses only letters, digits and underscores and does not start with a digit." % g)
