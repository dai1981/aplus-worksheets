# -*- coding: utf-8 -*-
"""A level generators (OCR H446 style): number representation, Boolean algebra, data structures, LMC,
complexity, graphs, trees, hashing, recursion, RPN, regular expressions, finite state machines, functional programming, OOP, Vernam."""
import re
from fractions import Fraction
from cs_common import it, nq, sq, num
from ws_common import svg_wrap, text, line, GREEN, BLUE, INK, FILL
from cs_gen4 import codeblock

M = "−"


def b8(n, w=8):
    return format(n & ((1 << w) - 1), "0%db" % w)


def sg(n):
    return (M + str(-n)) if n < 0 else str(n)


def fr(x):
    """Fraction -> 6.5, −0.375"""
    x = Fraction(x)
    neg = x < 0
    x = abs(x)
    s = ("%.10f" % float(x)).rstrip("0").rstrip(".") if x.denominator != 1 else str(x.numerator)
    return (M if neg else "") + s


def tbl(head, rows):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return "<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (th, tr)


# ------------------------------------------------------------ number representation
def twos_to_den(R):
    n = R.choice([R.randint(-128, -1), R.randint(-128, -1), R.randint(1, 127)])
    bits = b8(n)
    uns = int(bits, 2)
    sm = (-1 if bits[0] == "1" else 1) * int(bits[1:], 2)
    return sq("What is the 8-bit two’s complement number <b>%s</b> in denary?" % bits, sg(n),
              [sg(uns), sg(sm), sg(-n), sg(n + 1 if n < 0 else n - 1), sg(n - 128), sg(n + 128)],
              "The most significant bit is worth %s128. %s" % (M, "Here it is 1, so start at −128 and add the other bits: −128 + %d = %s." % (uns - 128, sg(n)) if n < 0 else "Here it is 0, so the number is positive: %d." % n))


def den_to_twos(R):
    n = R.randint(-120, -1)
    bits = b8(n)
    sm = "1" + format(-n, "07b")
    ones = b8(~(-n))
    pos = b8(-n)
    return sq("What is %s as an 8-bit two’s complement binary number?" % sg(n), bits, [sm, ones, pos],
              "Write %d in binary (%s), flip every bit (%s) and add 1: %s." % (-n, pos, ones, bits))


def sign_mag(R):
    n = R.randint(-127, 127)
    if n == 0:
        n = -5
    bits = ("1" if n < 0 else "0") + format(abs(n), "07b")
    tc = int(bits, 2) - 256 if bits[0] == "1" else int(bits, 2)
    return sq("What is the 8-bit sign and magnitude number <b>%s</b> in denary?" % bits, sg(n),
              [sg(int(bits, 2)), sg(tc), sg(-n)],
              "The first bit is the sign (%s means %s); the other 7 bits give %d, so the number is %s." % (bits[0], "negative" if n < 0 else "positive", abs(n), sg(n)))


def twos_range(R):
    w = R.choice([4, 6, 8, 10, 12, 16])
    lo, hi = -(1 << (w - 1)), (1 << (w - 1)) - 1
    kind = R.randrange(2)
    if kind == 0:
        return sq("What is the range of numbers that %d-bit two’s complement can represent?" % w, "%s to %s" % (sg(lo), num(hi)),
                  ["0 to %s" % num((1 << w) - 1), "%s to %s" % (sg(-hi), num(hi)), "%s to %s" % (sg(lo), num(-lo))],
                  "With %d bits the most negative number is %s(2<sup>%d</sup>) = %s and the largest is 2<sup>%d</sup> − 1 = %s." % (w, M, w - 1, sg(lo), w - 1, num(hi)))
    return sq("What is the range of numbers that %d-bit sign and magnitude can represent?" % w, "%s to %s" % (sg(-hi), num(hi)),
              ["0 to %s" % num((1 << w) - 1), "%s to %s" % (sg(lo), num(hi)), "%s to %s" % (sg(lo), num(-lo))],
              "One bit is the sign, so %d bits are left for the size: up to %s either way (and zero has two forms)." % (w - 1, num(hi)))


def twos_sub(R):
    a, b = R.randint(5, 60), R.randint(5, 60)
    if a == b:
        b += 3
    r = a - b
    return sq("Using 8-bit two’s complement, %d − %d is worked out as %s + %s. What is the 8-bit result?" % (a, b, b8(a), b8(-b)), b8(r),
              [b8(a + b), b8(b - a), "1" + b8(r)[1:] if b8(r)[0] == "0" else "0" + b8(r)[1:]],
              "Add the binary numbers and ignore any carry out of the 8th bit: the result is %s, which is %s." % (b8(r), sg(r)))


def fixed_point(R):
    ip = R.randint(1, 7)
    fp = R.randint(1, 15)
    bits = format(ip, "04b") + "." + format(fp, "04b")
    v = Fraction(ip) + Fraction(fp, 16)
    wr = [Fraction(int(format(ip, "04b") + format(fp, "04b"), 2)), Fraction(ip) + Fraction(fp, 10), Fraction(ip) + Fraction(int(format(fp, "04b")[::-1], 2), 16)]
    return sq("This unsigned fixed point binary number has 4 bits before the binary point: <b>%s</b>. What is it in denary?" % bits, fr(v),
              [fr(w) for w in wr], "Before the point: %d. After it the bits are worth ½, ¼, ⅛ and 1/16: %s. Total %s." % (ip, fr(Fraction(fp, 16)), fr(v)))


def float_den(R):
    """8-bit two's complement mantissa (point after the first bit) and 4-bit two's complement exponent"""
    while True:
        neg = R.random() < 0.35
        if neg:
            mbits = "10" + "".join(R.choice("01") for _ in range(4)) + "00"
        else:
            mbits = "01" + "".join(R.choice("01") for _ in range(4)) + "00"
        e = R.choice([1, 2, 3, 4, 5, 6, 7, -1, -2])
        m = Fraction(int(mbits, 2) - (256 if neg else 0), 128)
        v = m * (Fraction(2) ** e)
        if v.denominator <= 64:
            break
    ebits = b8(e, 4)
    wr = [m * Fraction(2) ** (e + 1), m * Fraction(2) ** (e - 1), -v, Fraction(int(mbits, 2), 128) * Fraction(2) ** e if neg else m * Fraction(2) ** (-e)]
    return sq("A floating point number has an 8-bit two’s complement mantissa and a 4-bit two’s complement exponent.<br>Mantissa <b>%s.%s</b> &nbsp; Exponent <b>%s</b><br>What is the number in denary?" % (mbits[0], mbits[1:], ebits),
              fr(v), [fr(w) for w in wr],
              "The exponent %s is %s, so move the binary point %d place%s %s. The mantissa is %s, so the value is %s × 2<sup>%s</sup> = %s." % (
                  ebits, sg(e), abs(e), "" if abs(e) == 1 else "s", "right" if e > 0 else "left", fr(m), fr(m), sg(e), fr(v)))


def normalised(R):
    pos = R.random() < 0.6
    good = ("01" if pos else "10") + "".join(R.choice("01") for _ in range(6))
    bad = set()
    while len(bad) < 3:
        bad.add(R.choice(["00", "11"]) + "".join(R.choice("01") for _ in range(6)))
    bad = sorted(bad)
    return sq("Which 8-bit two’s complement mantissa is <b>normalised</b>? (The binary point is after the first bit.)",
              good[0] + "." + good[1:], [b[0] + "." + b[1:] for b in bad],
              "A normalised mantissa starts 0.1 for a positive number or 1.0 for a negative number, giving the most precision for the bits available.")


def bitmask(R):
    a = R.randint(1, 255)
    op = R.choice(["AND", "OR", "XOR"])
    m = R.choice(["00001111", "11110000", "10101010", "01010101", "11000011", "00111100", "10000001"])
    mi = int(m, 2)
    r = {"AND": a & mi, "OR": a | mi, "XOR": a ^ mi}[op]
    others = [a & mi, a | mi, a ^ mi, ~a & 255]
    use = {"AND": "keeps only the bits where the mask has a 1", "OR": "sets to 1 the bits where the mask has a 1", "XOR": "flips the bits where the mask has a 1"}[op]
    return sq("What is <b>%s %s %s</b>?" % (b8(a), op, m), b8(r), [b8(x) for x in others],
              "%s %s, giving %s." % (op, use, b8(r)))


# ------------------------------------------------------------ Boolean algebra
BOOL_ID = [("A ∧ A", "A"), ("A ∨ A", "A"), ("A ∧ 1", "A"), ("A ∨ 0", "A"), ("A ∧ 0", "0"), ("A ∨ 1", "1"),
           ("A ∧ ¬A", "0"), ("A ∨ ¬A", "1"), ("¬¬A", "A"), ("A ∨ (A ∧ B)", "A"), ("A ∧ (A ∨ B)", "A"),
           ("¬(A ∧ B)", "¬A ∨ ¬B"), ("¬(A ∨ B)", "¬A ∧ ¬B"), ("(A ∧ B) ∨ (A ∧ ¬B)", "A"), ("A ∨ (¬A ∧ B)", "A ∨ B"),
           ("A ∧ (B ∨ C)", "(A ∧ B) ∨ (A ∧ C)"), ("(A ∨ B) ∧ (A ∨ C)", "A ∨ (B ∧ C)"), ("A ∧ (¬A ∨ B)", "A ∧ B")]
BOOL_LAW = [("De Morgan’s law", "¬(A ∧ B) ≡ ¬A ∨ ¬B"), ("double negation", "¬¬A ≡ A"), ("the distributive law", "A ∧ (B ∨ C) ≡ (A ∧ B) ∨ (A ∧ C)"),
            ("the absorption law", "A ∨ (A ∧ B) ≡ A"), ("the commutative law", "A ∧ B ≡ B ∧ A"), ("the associative law", "A ∨ (B ∨ C) ≡ (A ∨ B) ∨ C"),
            ("the complement law", "A ∨ ¬A ≡ 1")]


def _bexpr(R, depth):
    if depth == 0:
        return R.choice(["A", "B", "C"])
    k = R.randrange(5)
    if k == 0:
        return ("¬", _bexpr(R, depth - 1))
    return (R.choice(["∧", "∨", "⊻"]) if k == 4 else R.choice(["∧", "∨"]), _bexpr(R, depth - 1), _bexpr(R, depth - 1))


def _bstr(e, top=True):
    if isinstance(e, str):
        return e
    if e[0] == "¬":
        s = _bstr(e[1], False)
        return "¬" + (s if isinstance(e[1], str) or e[1][0] == "¬" else "(" + s + ")") if not isinstance(e[1], str) and e[1][0] != "¬" else "¬" + s
    s = "%s %s %s" % (_bstr(e[1], False), e[0], _bstr(e[2], False))
    return s if top else "(" + s + ")"


def _beval(e, v):
    if isinstance(e, str):
        return v[e]
    if e[0] == "¬":
        return 1 - _beval(e[1], v)
    a, b = _beval(e[1], v), _beval(e[2], v)
    return {"∧": a & b, "∨": a | b, "⊻": a ^ b}[e[0]]


def bool_eval(R):
    while True:
        e = _bexpr(R, R.choice([2, 2, 3]))
        if not isinstance(e, str) and len(set(c for c in _bstr(e) if c in "ABC")) >= 2:
            break
    v = {k: R.randint(0, 1) for k in "ABC"}
    r = _beval(e, v)
    used = [k for k in "ABC" if k in _bstr(e)]
    return sq("What is the value of <b>%s</b> when %s?" % (_bstr(e), ", ".join("%s = %d" % (k, v[k]) for k in used)), str(r),
              [str(1 - r), "It cannot be worked out", "2"],
              "Work from the innermost brackets out. ∧ is AND, ∨ is OR, ¬ is NOT and ⊻ is XOR. The result is %d." % r)


def bool_rows(R):
    n = R.choice([2, 3, 4, 5])
    return nq("How many rows (not counting the heading) does a truth table with %d inputs need?" % n, 2 ** n, [2 * n, n * n, 2 ** (n - 1), 2 ** n + 1], "",
              "Each input can be 0 or 1, so there are 2<sup>%d</sup> = %d combinations." % (n, 2 ** n))


# ------------------------------------------------------------ stacks and queues
ITEMS = ["A", "B", "C", "D", "E", "F", "G", "H", "K", "M", "P", "Q", "R", "S", "T", "X"]


def stack_q(R):
    st = []
    ops = []
    popped = []
    for _ in range(R.randint(6, 9)):
        if st and R.random() < 0.4:
            popped.append(st.pop())
            ops.append("pop()")
        else:
            x = R.choice([c for c in ITEMS if c not in st])
            st.append(x)
            ops.append("push(%s)" % x)
    if not st:
        return None
    kind = R.randrange(3)
    seq = ", ".join(ops)
    if kind == 0:
        wr = [st[0], st[-2] if len(st) > 1 else (popped[-1] if popped else "nothing"), popped[-1] if popped else "the stack is empty", "the stack is empty"]
        return sq("An empty stack has these operations in order: %s. Which item is at the top of the stack?" % seq, st[-1], wr,
                  "A stack is last in, first out (LIFO). After the operations the stack is [%s] from bottom to top, so %s is on top." % (", ".join(st), st[-1]))
    if kind == 1 and popped:
        wr = [popped[0], st[0], st[-1], "nothing"]
        return sq("An empty stack has these operations in order: %s. Which item did the last pop() return?" % seq, popped[-1], wr,
                  "pop() always removes the item on top (LIFO). The last pop() returned %s." % popped[-1])
    return nq("An empty stack has these operations in order: %s. How many items are now on the stack?" % seq, len(st),
              [sum(1 for o in ops if o.startswith("push")), len(ops), len(st) + 1, len(st) - 1], "",
              "Count pushes minus pops: %d − %d = %d." % (sum(1 for o in ops if o.startswith("push")), len(popped), len(st)))


def queue_q(R):
    qu = []
    ops = []
    out = []
    for _ in range(R.randint(6, 9)):
        if qu and R.random() < 0.4:
            out.append(qu.pop(0))
            ops.append("dequeue()")
        else:
            x = R.choice([c for c in ITEMS if c not in qu and c not in out])
            qu.append(x)
            ops.append("enqueue(%s)" % x)
    if not qu:
        return None
    seq = ", ".join(ops)
    kind = R.randrange(2)
    if kind == 0:
        return sq("An empty queue has these operations in order: %s. Which item is at the front of the queue?" % seq, qu[0],
                  [qu[-1], out[-1] if out else (qu[1] if len(qu) > 1 else "nothing"), "the queue is empty", qu[1] if len(qu) > 1 else "nothing"],
                  "A queue is first in, first out (FIFO). It now holds [%s] from front to back, so %s is at the front." % (", ".join(qu), qu[0]))
    if not out:
        return None
    return sq("An empty queue has these operations in order: %s. Which item did the last dequeue() return?" % seq, out[-1],
              [qu[-1], qu[0], "nothing", out[0]] if out[0] != out[-1] else [qu[-1], qu[0], "nothing", "the queue is empty"],
              "dequeue() removes the item at the front (FIFO). The last dequeue() returned %s." % out[-1])


def circ_queue(R):
    size = R.choice([5, 6, 8])
    front = R.randrange(size)
    count = R.randint(1, size - 2)
    add = R.randint(1, size - count)
    rear = (front + count - 1) % size
    new_rear = (rear + add) % size
    return nq("A circular queue is stored in an array with indexes 0 to %d. The front pointer is %d and the rear pointer is %d. %d more item%s added. What is the new rear pointer?" % (
        size - 1, front, rear, add, " is" if add == 1 else "s are"), new_rear, [rear + add, new_rear + 1 if new_rear + 1 < size else 0, (front + add) % size, rear], "",
        "Each item moves the rear pointer on by one and it wraps round from %d to 0: (%d + %d) MOD %d = %d." % (size - 1, rear, add, size, new_rear))


# ------------------------------------------------------------ Little Man Computer
LMC_OPS = [("LDA", "loads a value from memory into the accumulator"), ("STA", "stores the accumulator’s value in memory"),
           ("ADD", "adds a value from memory to the accumulator"), ("SUB", "subtracts a value in memory from the accumulator"),
           ("INP", "takes an input and puts it in the accumulator"), ("OUT", "outputs the value in the accumulator"),
           ("BRA", "always branches to a given address"), ("BRZ", "branches if the accumulator is zero"),
           ("BRP", "branches if the accumulator is zero or positive"), ("HLT", "stops the program"), ("DAT", "marks a memory location that holds data")]


def lmc(R):
    kind = R.randrange(4)
    a, b = R.randint(3, 40), R.randint(3, 40)
    if a == b:
        b += 1
    if kind == 0:
        k = R.randint(1, 9)
        code = ["        INP", "        STA num1", "        INP", "        ADD num1", "        SUB five", "        OUT", "        HLT",
                "num1    DAT", "five    DAT %d" % k]
        ans = a + b - k
        q = "The inputs are %d then %d." % (a, b)
        wr = [a + b, a + b + k, a - b - k]
        e = "The accumulator holds %d, then %d + %d = %d, then − %d = %d, which is output." % (a, b, a, a + b, k, ans)
    elif kind == 1:
        code = ["        INP", "        STA a", "        INP", "        STA b", "        SUB a", "        BRP bbig", "        LDA a", "        OUT", "        HLT",
                "bbig    LDA b", "        OUT", "        HLT", "a       DAT", "b       DAT"]
        ans = max(a, b)
        q = "The inputs are %d then %d." % (a, b)
        wr = [min(a, b), b - a, a + b]
        e = "b − a is %s, so BRP %s. The program outputs the larger number, %d." % (sg(b - a), "branches to bbig" if b >= a else "does not branch", ans)
    elif kind == 2:
        n = R.randint(2, 6)
        code = ["        INP", "loop    OUT", "        SUB one", "        BRZ end", "        BRA loop", "end     HLT", "one     DAT 1"]
        q = "The input is %d. How many numbers are output?" % n
        code_html = codeblock(code)
        return nq(code_html + q, n, [n - 1, n + 1, 1], "", "It outputs %s, subtracting 1 each time and stopping when the accumulator reaches 0." % ", ".join(str(x) for x in range(n, 0, -1)))
    else:
        n = R.randint(2, 5)
        code = ["        INP", "        STA count", "        LDA zero", "loop    ADD step", "        STA total", "        LDA count", "        SUB one", "        STA count",
                "        BRZ done", "        LDA total", "        BRA loop", "done    LDA total", "        OUT", "        HLT",
                "count   DAT", "total   DAT", "zero    DAT 0", "one     DAT 1", "step    DAT %d" % a]
        ans = n * a
        q = "The input is %d." % n
        wr = [(n - 1) * a, (n + 1) * a, n + a]
        e = "The loop adds %d to total each time until count reaches 0: %d × %d = %d." % (a, n, a, ans)
    return nq(codeblock(code) + q + " What is output?", ans, wr, "", e)


# ------------------------------------------------------------ complexity
BIGO = [("a linear search", "O(n)"), ("a binary search", "O(log n)"), ("a bubble sort (worst case)", "O(n²)"),
        ("a merge sort", "O(n log n)"), ("an insertion sort (worst case)", "O(n²)"), ("reading one item of an array by its index", "O(1)"),
        ("looking up a key in a hash table (no collisions)", "O(1)"), ("a quick sort (average case)", "O(n log n)"),
        ("a quick sort (worst case)", "O(n²)"), ("trying every possible password of length n", "O(2ⁿ)")]


def code_bigo(R):
    kind = R.randrange(5)
    n = "n"
    if kind == 0:
        c, a, e = ["for i = 1 to n", "    total = total + i", "next i"], "O(n)", "One loop that runs n times: linear time."
    elif kind == 1:
        c, a, e = ["for i = 1 to n", "    for j = 1 to n", "        print(i * j)", "    next j", "next i"], "O(n²)", "A loop inside a loop, each running n times: n × n steps."
    elif kind == 2:
        c, a, e = ["while n > 1", "    n = n DIV 2", "endwhile"], "O(log n)", "n is halved each time, so the number of steps grows with log n."
    elif kind == 3:
        c, a, e = ["x = items[0]", "print(x)"], "O(1)", "The same number of steps whatever the size of the list: constant time."
    else:
        c, a, e = ["for i = 1 to n", "    print(i)", "next i", "for j = 1 to n", "    print(j)", "next j"], "O(n)", "Two loops one after the other: 2n steps, which is still O(n)."
    return sq(codeblock(c) + "What is the time complexity of this code?", a, [x for x in ["O(1)", "O(n)", "O(n²)", "O(log n)", "O(2ⁿ)"] if x != a], e)


def growth(R):
    t = R.choice([2, 3, 4, 5, 6, 8, 10])
    f = R.choice([2, 3, 4, 10])
    kind = R.choice(["O(n)", "O(n²)", "O(n³)"])
    p = {"O(n)": 1, "O(n²)": 2, "O(n³)": 3}[kind]
    ans = t * f ** p
    return nq("An algorithm with time complexity %s takes %d seconds for a list of 1,000 items. About how long would it take for %s items?" % (kind, t, num(1000 * f)),
              ans, [t * f, t * f * f if p != 2 else t * f ** 3, t * f ** p * 2, t + f], "seconds",
              ("%s: multiplying n by %d multiplies the time by %d, so %d × %d = %d seconds." % (kind, f, f, t, f, ans)) if p == 1 else
              "%s: multiplying n by %d multiplies the time by %d<sup>%d</sup> = %d, so %d × %d = %d seconds." % (kind, f, f, p, f ** p, t, f ** p, ans))


def partition(R):
    xs = R.sample(range(1, 60), R.randint(6, 8))
    p = xs[0]
    left = [x for x in xs[1:] if x < p]
    right = [x for x in xs[1:] if x > p]
    if not left or not right:
        return None
    lst = lambda a: "[" + ", ".join(map(str, a)) + "]"
    return sq("A quick sort uses the first item as the pivot. After the first partition of %s, which items are on the left of the pivot (in their original order)?" % lst(xs),
              lst(left), [lst(right), lst(sorted(left, reverse=True)) if sorted(left, reverse=True) != left else lst(left + [p]), lst([x for x in xs[1:] if x <= p + 5 and x != p]) if [x for x in xs[1:] if x <= p + 5 and x != p] != left else lst(xs[1:len(left) + 1])],
              "The pivot is %d. Items smaller than it go to the left: %s; larger items go to the right: %s." % (p, lst(left), lst(right)))


# ------------------------------------------------------------ graphs
POS = {"A": (60, 50), "B": (190, 30), "C": (320, 60), "D": (70, 170), "E": (200, 150), "F": (330, 180)}
EDGES = [("A", "B"), ("A", "D"), ("B", "C"), ("B", "E"), ("A", "E"), ("C", "E"), ("C", "F"), ("D", "E"), ("E", "F")]


def _graph(R):
    while True:
        es = R.sample(EDGES, R.randint(6, 8))
        adj = {k: set() for k in POS}
        for a, b in es:
            adj[a].add(b)
            adj[b].add(a)
        seen, st = {"A"}, ["A"]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        if len(seen) == 6:
            return es, {k: sorted(v) for k, v in adj.items()}


def _gsvg(es, w=None):
    b = []
    for i, (x, y) in enumerate(es):
        (x1, y1), (x2, y2) = POS[x], POS[y]
        b.append(line(x1, y1, x2, y2, INK, 2.2))
        if w:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            b.append("<rect x='%.1f' y='%.1f' width='26' height='20' rx='4' fill='#fff' stroke='%s'/>" % (mx - 13, my - 11, BLUE))
            b.append(text(mx, my + 5, str(w[i]), 14, col=BLUE))
    for k, (x, y) in POS.items():
        b.append("<circle cx='%d' cy='%d' r='17' fill='%s' stroke='%s' stroke-width='2.2'/>" % (x, y, FILL, GREEN))
        b.append(text(x, y + 6, k, 17))
    return svg_wrap(390, 215, "".join(b), "graph").replace("<svg ", "<svg data-pf='lg' ", 1)


def graph_traverse(R):
    es, adj = _graph(R)
    bfs, q, seen = [], ["A"], {"A"}
    while q:
        x = q.pop(0)
        bfs.append(x)
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    dfs, seen = [], set()

    def go(x):
        seen.add(x)
        dfs.append(x)
        for y in adj[x]:
            if y not in seen:
                go(y)
    go("A")
    kind = R.choice(["breadth-first", "depth-first"])
    ans, other = (bfs, dfs) if kind == "breadth-first" else (dfs, bfs)
    j = lambda a: ", ".join(a)
    wr = [j(other), j(sorted(ans)), j(["A"] + ans[:0:-1])]
    if j(sorted(ans)) == j(ans):
        wr[1] = j(["A"] + ans[2:] + ans[1:2])
    return sq(_gsvg(es) + "A %s traversal starts at A and visits neighbours in alphabetical order. In what order are the nodes visited?" % kind, j(ans), wr,
              ("Breadth-first visits all of a node’s neighbours before going deeper (it uses a queue)." if kind == "breadth-first"
               else "Depth-first goes as deep as possible along one branch before backtracking (it uses a stack or recursion).") + " Order: %s." % j(ans))


def dijkstra(R):
    es, adj = _graph(R)
    w = [R.randint(1, 9) for _ in es]
    g = {k: {} for k in POS}
    for (a, b), x in zip(es, w):
        g[a][b] = x
        g[b][a] = x
    t = R.choice(["C", "E", "F"])
    dist = {k: 10 ** 9 for k in POS}
    dist["A"] = 0
    done = set()
    while len(done) < 6:
        x = min((k for k in POS if k not in done), key=lambda k: dist[k])
        done.add(x)
        for y, c in g[x].items():
            dist[y] = min(dist[y], dist[x] + c)
    ans = dist[t]
    # fewest-edges path weight
    prev, q, seen = {}, ["A"], {"A"}
    while q:
        x = q.pop(0)
        for y in sorted(g[x]):
            if y not in seen:
                seen.add(y)
                prev[y] = x
                q.append(y)
    p, c = t, 0
    while p != "A":
        c += g[prev[p]][p]
        p = prev[p]
    return nq(_gsvg(es, w) + "Use Dijkstra’s algorithm. What is the length of the shortest path from A to %s?" % t, ans,
              [c, ans + 1, ans - 1, g["A"].get(t), sum(w) // 3], "",
              "Dijkstra’s algorithm always takes the unvisited node with the smallest distance so far and updates its neighbours. The shortest distance from A to %s is %d." % (t, ans))


# ------------------------------------------------------------ trees
def _bst(R):
    xs = R.sample(range(10, 99), R.randint(6, 7))
    root = None

    def ins(t, v):
        if t is None:
            return [v, None, None]
        if v < t[0]:
            t[1] = ins(t[1], v)
        else:
            t[2] = ins(t[2], v)
        return t
    for x in xs:
        root = ins(root, x)
    return xs, root


def _depth(t):
    return 0 if t is None else 1 + max(_depth(t[1]), _depth(t[2]))


def _tsvg(root):
    b = []
    W = 420

    def draw(t, x, y, dx):
        if t is None:
            return
        for k, sx in ((1, -1), (2, 1)):
            if t[k]:
                b.append(line(x, y, x + sx * dx, y + 52, INK, 2))
                draw(t[k], x + sx * dx, y + 52, dx / 2)
        b.append("<circle cx='%.1f' cy='%d' r='17' fill='%s' stroke='%s' stroke-width='2'/>" % (x, y, FILL, GREEN))
        b.append(text(x, y + 5, str(t[0]), 14))
    draw(root, W / 2, 24, 100)
    h = 24 + 52 * (_depth(root) - 1) + 24
    return svg_wrap(W, h, "".join(b), "binary tree").replace("<svg ", "<svg data-pf='lg' ", 1)


def tree_traverse(R):
    xs, root = _bst(R)
    if _depth(root) > 4:
        return None
    out = {"pre": [], "in": [], "post": []}

    def go(t):
        if t is None:
            return
        out["pre"].append(t[0])
        go(t[1])
        out["in"].append(t[0])
        go(t[2])
        out["post"].append(t[0])
    go(root)
    kind = R.choice(["pre", "in", "post"])
    name = {"pre": "pre-order", "in": "in-order", "post": "post-order"}[kind]
    j = lambda a: ", ".join(map(str, a))
    rule = {"pre": "visit the node, then the left subtree, then the right subtree",
            "in": "left subtree, then the node, then the right subtree (for a binary search tree this gives the items in order)",
            "post": "left subtree, then the right subtree, then the node"}[kind]
    return sq(_tsvg(root) + "Which list is the <b>%s</b> traversal of this tree?" % name, j(out[kind]),
              [j(out[k]) for k in ("pre", "in", "post") if k != kind] + [j(xs)], "%s: %s. Output: %s." % (name[:1].upper() + name[1:], rule, j(out[kind])))


def bst_insert(R):
    xs, root = _bst(R)
    if _depth(root) > 4:
        return None
    v = R.choice([x for x in range(10, 99) if x not in xs])
    path, t = [], root
    while True:
        path.append(t[0])
        k = 1 if v < t[0] else 2
        if t[k] is None:
            side = "left" if k == 1 else "right"
            break
        t = t[k]
    ans = "the %s child of %d" % (side, path[-1])
    other = "the %s child of %d" % ("right" if side == "left" else "left", path[-1])
    wr = [other] + ["the %s child of %d" % (s, p) for p in path[:-1] for s in ("left", "right")]
    wr = [w for w in wr if w != ans]
    return sq(_tsvg(root) + "%d is added to this binary search tree. Where does it go?" % v, ans, wr[:1] + R.sample(wr[1:], min(2, len(wr) - 1)) if len(wr) > 3 else wr + ["the root"],
              "Compare with each node: smaller goes left, larger goes right. The path is %s, so %d becomes %s." % (" → ".join(map(str, path)), v, ans))


# ------------------------------------------------------------ linked lists and hash tables
NAMES = ["Ali", "Bea", "Cal", "Dee", "Eve", "Fay", "Gus", "Hal", "Ivy", "Jo"]


def linked_list(R):
    n = R.randint(4, 5)
    names = R.sample(NAMES, n)
    order = R.sample(range(n), n)       # order[k] = array index of the k-th item in the list
    data = [None] * n
    nxt = [None] * n
    for k, idx in enumerate(order):
        data[idx] = names[k]
        nxt[idx] = order[k + 1] if k + 1 < n else "null"
    rows = [(i, data[i], nxt[i]) for i in range(n)]
    lst = ", ".join(names)
    q = tbl(["Index", "Data", "Pointer"], rows) + "This linked list has a start pointer of <b>%d</b>. In what order are the items read?" % order[0]
    wr = [", ".join(data), ", ".join(names[::-1]), ", ".join(sorted(names))]
    return sq(q, lst, wr, "Start at index %d and follow each pointer until it is null: %s." % (order[0], lst))


def hash_q(R):
    size = R.choice([7, 10, 11, 13])
    keys = R.sample(range(10, 200), 4)
    kind = R.randrange(2)
    if kind == 0:
        k = keys[0]
        return nq("A hash table has %d slots (0 to %d). The hash function is key MOD %d. In which slot is key %d stored?" % (size, size - 1, size, k), k % size,
                  [k // size, (k % size + 1) % size, size - k % size, k % 10 if k % 10 != k % size else (k + 2) % size], "",
                  "%d MOD %d = %d (the remainder after dividing)." % (k, size, k % size))
    table = {}
    for k in keys[:3]:
        h = k % size
        while h in table:
            h = (h + 1) % size
        table[h] = k
    k = keys[3]
    h0 = k % size
    if h0 not in table:
        k = keys[0] + size * R.randint(1, 3)
        h0 = k % size
    h = h0
    while h in table:
        h = (h + 1) % size
    return nq("A hash table has %d slots (0 to %d) and uses key MOD %d with linear probing. Keys %s are already stored in slots %s. Key %d is added. Which slot does it go in?" % (
        size, size - 1, size, ", ".join(map(str, keys[:3])), ", ".join(str(x) for x in sorted(table)), k),
        h, [h0, (h0 + 1) % size if (h0 + 1) % size != h else (h0 + 2) % size, (h + 1) % size, 0], "",
        "%d MOD %d = %d, which is taken, so try the next slots in turn until a free one is found: slot %d." % (k, size, h0, h))


# ------------------------------------------------------------ recursion
def recursion(R):
    kind = R.randrange(4)
    n = R.randint(3, 7)
    if kind == 0:
        c = ["function f(n)", "    if n <= 1 then", "        return 1", "    else", "        return n * f(n - 1)", "    endif", "endfunction"]
        ans = 1
        for i in range(2, n + 1):
            ans *= i
        wr = [ans // n, ans * (n + 1), sum(range(1, n + 1))]
        e = "f(%d) = %s = %d (n factorial)." % (n, " × ".join(str(i) for i in range(n, 0, -1)), ans)
    elif kind == 1:
        c = ["function f(n)", "    if n == 0 then", "        return 0", "    else", "        return n + f(n - 1)", "    endif", "endfunction"]
        ans = n * (n + 1) // 2
        wr = [ans - n, ans + n + 1, n * n]
        e = "f(%d) = %s = %d." % (n, " + ".join(str(i) for i in range(n, 0, -1)), ans)
    elif kind == 2:
        b = R.choice([2, 3])
        c = ["function p(b, e)", "    if e == 0 then", "        return 1", "    else", "        return b * p(b, e - 1)", "    endif", "endfunction"]
        ans = b ** n
        wr = [b * n, b ** (n - 1), b ** (n + 1)]
        e = "p(%d, %d) multiplies %d by itself %d times: %d." % (b, n, b, n, ans)
        return nq(codeblock(c) + "What does p(%d, %d) return?" % (b, n), ans, wr, "", e)
    else:
        c = ["function f(n)", "    if n <= 0 then", "        return 0", "    else", "        return 1 + f(n - 2)", "    endif", "endfunction"]
        n = R.randint(5, 12)
        ans = (n + 1) // 2
        wr = [n // 2 if n // 2 != ans else ans + 1, n, ans + 1 if ans + 1 != n // 2 else ans - 1]
        e = "Each call takes 2 off n and adds 1, until n is 0 or less: %d calls add 1, so f(%d) = %d." % (ans, n, ans)
    return nq(codeblock(c) + "What does f(%d) return?" % n, ans, wr, "", e)


def recursion_calls(R):
    n = R.randint(3, 12)
    c = ["function f(n)", "    if n == 0 then", "        return 0", "    else", "        return n + f(n - 1)", "    endif", "endfunction"]
    return nq(codeblock(c) + "How many times is f called in total (including the first call) when f(%d) runs?" % n, n + 1, [n, n - 1, 2 * n], "",
              "f(%d), f(%d) … down to f(0): that is %d calls, each one waiting on the stack until the base case returns." % (n, n - 1, n + 1))


# ------------------------------------------------------------ reverse Polish notation
def _rexpr(R, d):
    if d == 0:
        return R.randint(2, 9)
    return (R.choice("+-*"), _rexpr(R, d - 1) if R.random() < 0.7 else R.randint(2, 9), _rexpr(R, d - 1) if R.random() < 0.6 else R.randint(2, 9))


def _rpn(e):
    return str(e) if isinstance(e, int) else "%s %s %s" % (_rpn(e[1]), _rpn(e[2]), e[0])


def _inf(e, top=True):
    if isinstance(e, int):
        return str(e)
    s = "%s %s %s" % (_inf(e[1], False), {"*": "×", "-": "−", "+": "+"}[e[0]], _inf(e[2], False))
    return s if top else "(" + s + ")"


def _rval(e):
    if isinstance(e, int):
        return e
    a, b = _rval(e[1]), _rval(e[2])
    return {"+": a + b, "-": a - b, "*": a * b}[e[0]]


def rpn(R):
    while True:
        e = _rexpr(R, 2)
        if not isinstance(e, int) and _rpn(e).count(" ") >= 4 and 0 <= _rval(e) < 500:
            break
    kind = R.randrange(2)
    r = _rpn(e).replace("*", "×").replace("-", "−")
    if kind == 0:
        v = _rval(e)
        alt = e[0], e[2], e[1]
        return nq("What is the value of this reverse Polish expression?<br><b>%s</b>" % r, v,
                  [_rval(alt), v + 1, abs(v - 2), v * 2], "",
                  "Push numbers onto a stack; each operator pops two values, works them out and pushes the result. In infix this is %s = %d." % (_inf(e), v))
    a = r
    wr = []
    toks = a.split(" ")
    ops = [t for t in toks if t in "+−×"]
    nums = [t for t in toks if t not in "+−×"]
    wr.append(" ".join(nums + ops))
    wr.append(" ".join(toks[::-1]))
    wr.append(_inf(e).replace("(", "").replace(")", ""))
    return sq("Which is the reverse Polish form of <b>%s</b>?" % _inf(e), a, wr,
              "In reverse Polish notation each operator comes straight after its two operands, so no brackets are needed: %s." % a)


# ------------------------------------------------------------ regular expressions and FSMs
REGEX = ["ab*c", "bo?at", "a(b|c)d", "(ab)+", "[0-9]+", "a+b?", "x(yz)*", "(0|1)*1", "[A-Z][a-z]+", "go+d", "1(01)*", "ca[rt]s?"]


def _cands(R, pat):
    alpha = sorted(set(c for c in pat if c.isalnum())) or ["a"]
    out = set()
    while len(out) < 60:
        out.add("".join(R.choice(alpha) for _ in range(R.randint(1, 6))))
    if "[0-9]" in pat:
        out |= {"7", "42", "305", "4a", "x9", "", "12b"}
    if "[A-Z]" in pat:
        out |= {"Tom", "tom", "TOM", "T", "Bea", "bEA", "Jo"}
    return sorted(out)


def regex_q(R):
    pat = R.choice(REGEX)
    cs = _cands(R, pat)
    yes = [s for s in cs if s and re.fullmatch(pat, s)]
    no = [s for s in cs if s and not re.fullmatch(pat, s)]
    if len(yes) < 3 or len(no) < 3:
        return None
    if R.random() < 0.5:
        a = R.choice(yes)
        return sq("Which string matches the whole regular expression <b>%s</b>?" % pat, a, R.sample(no, 3),
                  "* means zero or more, + one or more, ? zero or one, | or, and [ ] any one of the characters listed. “%s” matches." % a)
    a = R.choice(no)
    return sq("Which string does NOT match the whole regular expression <b>%s</b>?" % pat, a, R.sample(yes, 3),
              "* means zero or more, + one or more, ? zero or one, | or, and [ ] any one of the characters listed. “%s” does not match." % a)


def fsm(R):
    st = ["S0", "S1", "S2"]
    tr = {(s, c): R.choice(st) for s in st for c in "01"}
    acc = R.choice(st[1:])
    rows = [(s + (" (accepting)" if s == acc else ""), tr[(s, "0")], tr[(s, "1")]) for s in st]
    w = "".join(R.choice("01") for _ in range(R.randint(3, 5)))
    cur, path = "S0", ["S0"]
    for c in w:
        cur = tr[(cur, c)]
        path.append(cur)
    q = tbl(["State", "Input 0", "Input 1"], rows) + "This finite state machine starts in S0. "
    if R.random() < 0.5:
        return sq(q + "Which state is it in after the input <b>%s</b>?" % w, cur, [s for s in st if s != cur] + ["S3"],
                  "Follow the table one input at a time: %s." % " → ".join(path))
    ok = cur == acc
    return sq(q + "Is the input <b>%s</b> accepted?" % w, "Yes" if ok else "No", ["No" if ok else "Yes", "Only if it is read twice", "It cannot be worked out"],
              "The path is %s. It ends in %s, %s the accepting state, so the input is %s." % (" → ".join(path), cur, "which is" if ok else "not", "accepted" if ok else "rejected"))


# ------------------------------------------------------------ functional programming
def functional(R):
    xs = R.sample(range(1, 12), R.randint(4, 5))
    L = "[" + ", ".join(map(str, xs)) + "]"
    kind = R.randrange(5)
    j = lambda a: "[" + ", ".join(map(str, a)) + "]"
    if kind == 0:
        k = R.choice([2, 3, 10])
        a = [x * k for x in xs]
        return sq("What is the result of <b>map (*%d) %s</b>?" % (k, L), j(a), [j([x + k for x in xs]), str(sum(a)), j(a[:-1])],
                  "map applies the function to every item: %s." % j(a))
    if kind == 1:
        k = R.randint(3, 8)
        a = [x for x in xs if x > k]
        if not a or len(a) == len(xs):
            return None
        return sq("What is the result of <b>filter (&gt;%d) %s</b>?" % (k, L), j(a), [j([x for x in xs if x <= k]), j([x for x in xs if x >= k]) if [x for x in xs if x >= k] != a else j(xs), str(len(a))],
                  "filter keeps only the items for which the condition is true: %s." % j(a))
    if kind == 2:
        a = sum(xs)
        return nq("What is the result of <b>fold (+) 0 %s</b>?" % L, a, [a - xs[0], len(xs), max(xs)], "",
                  "fold (reduce) combines the items with + starting from 0: %d." % a)
    if kind == 3:
        return sq("What is <b>head %s</b>?" % L, str(xs[0]), [j(xs[1:]), str(xs[-1]), j(xs[:1])],
                  "head returns the first item of a list; tail returns the rest of the list.")
    return sq("What is <b>tail %s</b>?" % L, j(xs[1:]), [str(xs[0]), j(xs[:-1]), str(xs[-1])],
              "tail returns the list without its first item: %s." % j(xs[1:]))


# ------------------------------------------------------------ OOP trace
def oop(R):
    cls = R.choice([("Counter", "count"), ("Account", "balance"), ("Score", "points")])
    start = R.randint(0, 20)
    a, b = R.randint(2, 9), R.randint(2, 9)
    ops = R.choice([[("add", a), ("add", b)], [("add", a), ("take", b)], [("add", a), ("add", a), ("take", b)]])
    v = start
    for o, x in ops:
        v = v + x if o == "add" else v - x
    if v < 0:
        return None
    c = ["class %s" % cls[0], "    private %s" % cls[1], "    public procedure new(start)", "        %s = start" % cls[1], "    endprocedure",
         "    public procedure add(n)", "        %s = %s + n" % (cls[1], cls[1]), "    endprocedure", "    public procedure take(n)",
         "        %s = %s - n" % (cls[1], cls[1]), "    endprocedure", "    public function get()", "        return %s" % cls[1], "    endfunction", "endclass", "",
         "x = new %s(%d)" % (cls[0], start)] + ["x.%s(%d)" % (o, n) for o, n in ops] + ["print(x.get())"]
    return nq(codeblock(c).replace("<br><br>", "<br>&nbsp;<br>") + "What is printed?", v, [start, v + 1, sum(x for _, x in ops), v - start if v != start else v + 2], "",
              "new creates an object with %s = %d; each method call changes the private attribute: the final value is %d." % (cls[1], start, v))


# ------------------------------------------------------------ Vernam cipher
def vernam(R):
    p = format(R.randint(1, 255), "08b")
    k = format(R.randint(1, 255), "08b")
    c = format(int(p, 2) ^ int(k, 2), "08b")
    kind = R.randrange(2)
    if kind == 0:
        return sq("A Vernam cipher XORs the plaintext with the key. Plaintext <b>%s</b>, key <b>%s</b>. What is the ciphertext?" % (p, k), c,
                  [format(int(p, 2) & int(k, 2), "08b"), format(int(p, 2) | int(k, 2), "08b"), format((int(p, 2) + int(k, 2)) & 255, "08b")],
                  "XOR gives 1 where the bits are different and 0 where they are the same: %s." % c)
    return sq("A Vernam cipher was used. Ciphertext <b>%s</b>, key <b>%s</b>. What was the plaintext?" % (c, k), p,
              [format(int(c, 2) & int(k, 2), "08b"), format(int(c, 2) | int(k, 2), "08b"), format(~int(c, 2) & 255, "08b")],
              "XOR the ciphertext with the same key again to get the plaintext back: %s." % p)


def recursion_print(R):
    n = R.randint(2, 9)
    before = R.random() < 0.5
    c = ["procedure show(n)", "    if n > 0 then"]
    c += (["        print(n)", "        show(n - 1)"] if before else ["        show(n - 1)", "        print(n)"]) + ["    endif", "endprocedure"]
    down = ", ".join(str(i) for i in range(n, 0, -1))
    up = ", ".join(str(i) for i in range(1, n + 1))
    ans, other = (down, up) if before else (up, down)
    return sq(codeblock(c) + "What is printed when show(%d) is called?" % n, ans, [other, down + ", 0" if before else "0, " + up, str(n)],
              ("print comes before the recursive call, so each value is printed on the way down: %s." % down) if before else
              ("print comes after the recursive call, so nothing is printed until the base case is reached; the values are printed as the calls return: %s." % up))


def digit_sum(R):
    n = R.randint(12, 9999)
    c = ["function ds(n)", "    if n < 10 then", "        return n", "    else", "        return n MOD 10 + ds(n DIV 10)", "    endif", "endfunction"]
    ans = sum(int(x) for x in str(n))
    return nq(codeblock(c) + "What does ds(%d) return?" % n, ans, [n % 10, n // 10, ans + 1, len(str(n))], "",
              "Each call adds the last digit (n MOD 10) and passes on the rest (n DIV 10): %s = %d." % (" + ".join(str(n)), ans))
