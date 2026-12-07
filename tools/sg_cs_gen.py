# -*- coding: utf-8 -*-
"""Singapore O-Level Computing (7155): own question makers and facts.
Spreadsheets (1.1 Data Management), computer architecture (2.1), parity, checksums and check digits (2.2, 4.1), ethics and Singapore law (1.3)."""
from cs_common import nq, sq
from cs_gen import sheet

ITEMS = ["notebook", "pen", "file", "ruler", "eraser", "stapler", "highlighter", "calculator", "marker", "glue"]
NAMES = ["Wei Ling", "Ahmad", "Priya", "Jun Hao", "Siti", "Ravi", "Mei", "Hafiz", "Kumar", "Xin Yi", "Daniel", "Nurul"]


def money(c):
    return "$%d.%02d" % (c // 100, c % 100)


# ------------------------------------------------------------ 1.1 spreadsheet functions
def sh_func(R):
    """ROUND, INT, MOD, SQRT, SUM, AVERAGE, MAX, MIN, COUNT on a small table"""
    kind = R.randrange(7)
    n = R.randint(4, 5)
    names = R.sample(NAMES, n)
    if kind == 0:  # ROUND (worked in hundredths so that 5 always rounds up)
        cs = [R.randint(101, 999) for _ in names]
        cs = [c + 1 if c % 10 == 0 else c for c in cs]
        i = R.randrange(n)
        c = cs[i]
        d = R.choice([0, 1])
        tab = sheet(R, [[a, "%d.%02d" % (x // 100, x % 100)] for a, x in zip(names, cs)], ["Name", "Time (s)"])
        t1 = lambda t: "%d.%d" % (t // 10, t % 10)
        v = "%d.%02d" % (c // 100, c % 100)
        if d == 1:
            at = (c + 5) // 10
            a = t1(at)
            wr = [t1(c // 10) if c // 10 != at else t1(at - 1), str((c + 50) // 100), v]
        else:
            a0 = (c + 50) // 100
            a = str(a0)
            wr = [str(c // 100) if c // 100 != a0 else str(a0 + 1), t1((c + 5) // 10), v]
        f = "=ROUND(B%d, %d)" % (i + 2, d)
        e = "ROUND(%s, %d) rounds to %s: look at the next digit; 5 or more rounds up. The answer is %s." % (v, d, "a whole number" if d == 0 else "1 decimal place", a)
        return sq("%sWhat does <b>%s</b> show?" % (tab, f), a, wr, e)
    if kind == 1:  # INT
        vals = [R.randint(11, 99) / 10 for _ in names]
        vals = [v for v in vals if not float(v).is_integer()] or [7.5]
        i = R.randrange(len(vals))
        v = vals[i]
        tab = sheet(R, [[a, "%.1f" % x] for a, x in zip(names, vals)], ["Name", "Distance (km)"])
        ans = int(v)
        return nq("%sWhat does <b>=INT(B%d)</b> show?" % (tab, i + 2), ans, [ans + 1, round(v + 0.5) if round(v + 0.5) != ans else ans + 2, int((v - ans) * 10)], "",
                  "INT removes the decimal part of a positive number (it does not round): INT(%.1f) = %d." % (v, ans))
    if kind == 2:  # MOD
        a, b = R.randint(15, 99), R.randint(3, 9)
        if a % b == 0:
            a += 1
        tab = sheet(R, [["Sweets", a], ["Children", b]], ["Item", "Number"])
        ans = a % b
        return nq("%sEach child gets the same number of sweets. What does <b>=MOD(B2, B3)</b> show?" % tab, ans, [a // b, b - ans, ans + 1], "",
                  "MOD gives the remainder: %d ÷ %d = %d remainder %d, so the answer is %d sweets left over." % (a, b, a // b, ans, ans))
    if kind == 3:  # SQRT
        r = R.randint(4, 30)
        tab = sheet(R, [["Area of square (m²)", r * r]], ["Measure", "Value"])
        return nq("%sWhat does <b>=SQRT(B2)</b> show?" % tab, r, [r * r // 2, r * 2, r + 1], "",
                  "SQRT gives the square root: %d × %d = %d, so SQRT(%d) = %d." % (r, r, r * r, r * r, r))
    vals = [R.randint(20, 99) for _ in names]
    tab = sheet(R, [[a, x] for a, x in zip(names, vals)], ["Name", "Score"])
    last = n + 1
    if kind == 4:
        f, ans = "=SUM(B2:B%d)" % last, sum(vals)
        wr = [sum(vals[:-1]), sum(vals[1:]), max(vals) * n]
        e = "SUM adds every cell from B2 to B%d: %s = %d." % (last, " + ".join(map(str, vals)), ans)
    elif kind == 5:
        if sum(vals) % n:
            vals[-1] += n - sum(vals) % n
            if vals[-1] > 99:
                return None
            tab = sheet(R, [[a, x] for a, x in zip(names, vals)], ["Name", "Score"])
        f, ans = "=AVERAGE(B2:B%d)" % last, sum(vals) // n
        wr = [sum(vals), (max(vals) + min(vals)) // 2, sum(vals) // (n - 1)]
        e = "AVERAGE adds the values (%d) and divides by how many there are (%d): %d." % (sum(vals), n, ans)
    else:
        big = R.random() < 0.5
        f = "=%s(B2:B%d)" % ("MAX" if big else "MIN", last)
        ans = max(vals) if big else min(vals)
        wr = [min(vals) if big else max(vals), sum(vals), vals[0] if vals[0] != ans else vals[-1]]
        e = "%s finds the %s value in the range: %d." % ("MAX" if big else "MIN", "largest" if big else "smallest", ans)
    return nq("%sWhat does <b>%s</b> show?" % (tab, f), ans, wr, "", e)


def sh_if(R):
    """IF with comparison, AND, OR"""
    n = 4
    names = R.sample(NAMES, n)
    kind = R.randrange(3)
    i = R.randrange(n)
    if kind == 0:
        pm = R.choice([50, 60, 75])
        vals = [R.randint(pm - 12, pm + 12) for _ in names]
        if R.random() < 0.4:
            vals[i] = pm
        tab = sheet(R, [[a, x] for a, x in zip(names, vals)], ["Name", "Mark"])
        op = R.choice([">=", ">"])
        ok = vals[i] >= pm if op == ">=" else vals[i] > pm
        f = "=IF(B%d%s%d, \"Pass\", \"Fail\")" % (i + 2, op, pm)
        a = "Pass" if ok else "Fail"
        return sq("%sWhat does <b>%s</b> show?" % (tab, f), a, ["Fail" if ok else "Pass", "TRUE" if ok else "FALSE", str(vals[i])],
                  "B%d is %d. %d %s %d is %s, so IF shows the first value if true or the second if false: %s." %
                  (i + 2, vals[i], vals[i], op.replace(">=", "≥"), pm, "true" if ok else "false", a))
    a1 = [R.randint(35, 95) for _ in names]
    a2 = [R.randint(35, 95) for _ in names]
    tab = sheet(R, [[a, x, y] for a, x, y in zip(names, a1, a2)], ["Name", "Test 1", "Test 2"])
    x, y = a1[i], a2[i]
    fn = "AND" if kind == 1 else "OR"
    ok = (x >= 50 and y >= 50) if fn == "AND" else (x >= 50 or y >= 50)
    f = "=IF(%s(B%d>=50, C%d>=50), \"Yes\", \"No\")" % (fn, i + 2, i + 2)
    a = "Yes" if ok else "No"
    return sq("%sWhat does <b>%s</b> show?" % (tab, f), a, ["No" if ok else "Yes", "TRUE" if ok else "FALSE", "%d" % (x + y)],
              "B%d is %d and C%d is %d. %s is true only when %s condition is true, so the result is %s." %
              (i + 2, x, i + 2, y, fn, "both" if fn == "AND" else "at least one", a))


def sh_countif(R):
    n = R.randint(5, 6)
    names = R.sample(NAMES, n)
    pm = R.choice([50, 60, 70])
    vals = [R.randint(pm - 20, pm + 20) for _ in names]
    vals[R.randrange(n)] = pm
    tab = sheet(R, [[a, x] for a, x in zip(names, vals)], ["Name", "Mark"])
    op = R.choice([">=", ">", "<"])
    cnt = {">=": sum(v >= pm for v in vals), ">": sum(v > pm for v in vals), "<": sum(v < pm for v in vals)}
    ans = cnt[op]
    wr = [cnt[">="] if op != ">=" else cnt[">"], n - ans, sum(v for v in vals if (v >= pm if op == ">=" else v > pm if op == ">" else v < pm)), ans + 1]
    return nq("%sWhat does <b>=COUNTIF(B2:B%d, \"%s%d\")</b> show?" % (tab, n + 1, op, pm), ans, wr, "",
              "COUNTIF counts the cells that meet the condition %s%d: %d of them. It counts cells; it does not add the values." % (op, pm, ans))


CODES = ["A01", "A02", "B07", "B11", "C03", "C05", "D10", "D12"]


def sh_vlookup(R):
    n = 5
    codes = sorted(R.sample(CODES, n))
    items = R.sample(ITEMS, n)
    prices = [R.choice(range(80, 1500, 10)) for _ in codes]
    tab = sheet(R, [[c, it, money(p)] for c, it, p in zip(codes, items, prices)], ["Code", "Item", "Price"])
    i = R.randrange(n)
    col = R.choice([2, 3])
    f = "=VLOOKUP(\"%s\", A2:C6, %d, FALSE)" % (codes[i], col)
    if col == 3:
        a = money(prices[i])
        wr = [money(prices[(i + 1) % n]), money(prices[i - 1]), items[i]]
    else:
        a = items[i]
        wr = [money(prices[i]), items[(i + 1) % n], codes[i]]
    return sq("%sWhat does <b>%s</b> show?" % (tab, f), a, wr,
              "VLOOKUP searches down the first column for %s (row %d), then returns the value in column %d of the range: %s." % (codes[i], i + 2, col, a))


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def sh_hlookup(R):
    days = R.sample(DAYS, 4)
    days = [d for d in DAYS if d in days]
    temp = [R.randint(26, 34) for _ in days]
    rain = [R.randint(0, 40) for _ in days]
    tab = sheet(R, [["Temperature (°C)"] + temp, ["Rainfall (mm)"] + rain], ["Day"] + days)
    i = R.randrange(4)
    row = R.choice([2, 3])
    v = (temp if row == 2 else rain)[i]
    other = (rain if row == 2 else temp)[i]
    f = "=HLOOKUP(\"%s\", B1:E3, %d, FALSE)" % (days[i], row)
    return nq("%sWhat does <b>%s</b> show?" % (tab, f), v, [other, (temp if row == 2 else rain)[(i + 1) % 4], (temp if row == 2 else rain)[i - 1], i + 2], "",
              "HLOOKUP searches across the first row of B1:E3 for %s, then goes down to row %d of the range: %d." % (days[i], row, v))


def sh_copy(R):
    """relative and absolute references when a formula is copied"""
    r0 = R.randint(2, 4)
    r1 = r0 + R.randint(1, 5)
    c = R.choice(["E", "F", "G"])
    k = R.randint(1, 2)
    op = R.choice(["*", "+", "/"])
    kind = R.randrange(3)
    if kind == 0:
        f = "=B%d%s$%s$%d" % (r0, op, c, k)
        a = "=B%d%s$%s$%d" % (r1, op, c, k)
        wr = ["=B%d%s$%s$%d" % (r1, op, c, k + r1 - r0), "=B%d%s$%s$%d" % (r0, op, c, k), "=B%d%s%s%d" % (r1, op, c, k + r1 - r0)]
        e = "B%d is relative, so it changes to B%d; $%s$%d is absolute, so it stays the same." % (r0, r1, c, k)
    elif kind == 1:
        f = "=B%d%s%s%d" % (r0, op, c, k)
        a = "=B%d%s%s%d" % (r1, op, c, k + r1 - r0)
        wr = ["=B%d%s%s%d" % (r1, op, c, k), "=B%d%s%s%d" % (r0, op, c, k), "=B%d%s$%s$%d" % (r1, op, c, k)]
        e = "Both references are relative, so both move down %d rows: %s." % (r1 - r0, a[1:])
    else:
        f = "=B%d%s%s$%d" % (r0, op, c, k)
        a = "=B%d%s%s$%d" % (r1, op, c, k)
        wr = ["=B%d%s%s$%d" % (r1, op, c, k + r1 - r0), "=B%d%s%s%d" % (r1, op, c, k + r1 - r0), "=B%d%s%s$%d" % (r0, op, c, k)]
        e = "In %s$%d the $ fixes the row, so copying down keeps row %d; B%d changes to B%d." % (c, k, k, r0, r1)
    return sq("Cell C%d contains <b>%s</b>. It is copied down to cell C%d. What formula is in C%d?" % (r0, f, r1, r1), a, wr, e)


SHEET_TERMS = [("a cell reference such as B4", "changes when a formula is copied to another cell (a relative reference)"),
               ("a cell reference such as $B$4", "stays the same when a formula is copied (an absolute reference)"),
               ("goal seek", "changes one input value until a formula gives the result you want"),
               ("conditional formatting", "changes the colour or style of cells that meet a condition"),
               ("VLOOKUP", "looks down the first column of a table and returns a value from the same row"),
               ("HLOOKUP", "looks across the first row of a table and returns a value from the same column"),
               ("COUNTIF", "counts the cells in a range that meet a condition"),
               ("IF", "shows one value if a condition is true and another if it is false"),
               ("a field name", "the heading at the top of a column, such as Name or Date of birth"),
               ("RANDBETWEEN", "gives a random whole number between two values"),
               ("what-if analysis", "changing input values to see how the results of formulas change")]
SHEET_TF = (["A formula in a spreadsheet starts with =.", "$B$4 does not change when the formula is copied.", "COUNTIF counts cells; it does not add them up.",
             "Goal seek works backwards from the result you want.", "VLOOKUP searches the first column of the range.", "MOD gives the remainder after division.",
             "INT(7.9) gives 7.", "Conditional formatting can highlight marks below 50 in red."],
            [("B4 stays the same when the formula is copied down.", "B4 is relative, so its row number changes."),
             ("COUNTIF adds up the cells that meet a condition.", "COUNTIF counts them; SUMIF would add them."),
             ("ROUND(3.45, 1) gives 3.", "ROUND(3.45, 1) rounds to one decimal place: 3.5."),
             ("HLOOKUP searches down the first column.", "HLOOKUP searches across the first row; VLOOKUP searches down the first column."),
             ("Goal seek changes the formula until the input is right.", "Goal seek changes an input cell until the formula gives the target."),
             ("INT(7.9) gives 8.", "INT removes the decimal part, giving 7.")])
DATA_TYPES = {"numeric data": ["a test mark", "the price of a book", "the number of students in a class", "a temperature in °C", "the height of a building in metres"],
              "text data": ["a student’s name", "a postal code such as 520123", "a phone number such as 9123 4567", "an NRIC number", "the name of a school"],
              "a date": ["a date of birth", "the date a library book is due", "the day an exam starts", "the date an order was placed"]}


# ------------------------------------------------------------ 2.1 computer architecture
ARCH = [("the processor", "carries out the instructions of programs and processes data"),
        ("main memory", "holds the programs and data that the processor is using now"),
        ("the data bus", "carries data between the processor, memory and input/output devices"),
        ("the address bus", "carries the memory location that the processor wants to read from or write to"),
        ("an input device", "lets data go into the computer, for example a keyboard or a scanner"),
        ("an output device", "shows or sends out the results, for example a monitor or a printer"),
        ("secondary storage", "keeps programs and files when the power is turned off"),
        ("RAM", "holds data that can be read and changed, and is cleared when the power is off"),
        ("ROM", "holds the start-up instructions and keeps them when the power is off"),
        ("a USB port", "connects devices such as flash drives to the computer")]
ARCH_G = {"an input device": ["a keyboard", "a mouse", "a microphone", "a barcode scanner", "a touch screen", "a webcam"],
          "an output device": ["a monitor", "a printer", "a speaker", "a projector", "headphones"],
          "a storage medium": ["a hard disk", "a solid-state drive", "a USB flash drive", "an optical disc", "a memory card"]}
ARCH_TF = (["The address bus carries memory locations.", "The data bus carries data in both directions.", "RAM loses its contents when the power is off.",
            "Secondary storage keeps files when the computer is off.", "A wider data bus can carry more bits at once.", "The processor gets instructions from main memory."],
           [("The address bus carries the data itself.", "It carries the address; the data travels on the data bus."),
            ("ROM is cleared every time the computer is turned off.", "ROM keeps its contents without power."),
            ("A printer is an input device.", "A printer is an output device."),
            ("Secondary storage is faster than main memory.", "Main memory is much faster; secondary storage is larger and keeps data without power."),
            ("The processor runs programs straight from a USB flash drive without using memory.", "Programs are loaded into main memory first.")])


def bus_width(R):
    kind = R.randrange(4)
    if kind == 0:
        w = R.choice([4, 6, 8, 10, 12, 16, 20, 24, 32])
        return nq("An address bus has <b>%d</b> lines. How many different memory locations can it address?" % w, 2 ** w, [w * 2, 2 ** (w - 1), w ** 2], "",
                  "Each line is 0 or 1, so %d lines give 2<sup>%d</sup> = %s addresses." % (w, w, "{:,}".format(2 ** w)))
    if kind == 1:
        a = R.choice([4, 5, 6, 8, 10, 12, 16])
        return nq("A computer has <b>%s</b> memory locations. What is the smallest number of address bus lines it needs?" % "{:,}".format(2 ** a), a, [2 ** a // 2, a * 2, a + 1], "",
                  "2<sup>%d</sup> = %s, so %d lines are enough to give every location its own address." % (a, "{:,}".format(2 ** a), a))
    if kind == 2:
        w = R.choice([8, 16, 32, 64])
        k = R.choice([2, 3, 4, 5, 10])
        return nq("A data bus is <b>%d bits</b> wide. How many bytes can it carry in <b>%d</b> transfers?" % (w, k), w // 8 * k, [w * k, w // 8, w // 8 + k], "",
                  "%d bits = %d bytes per transfer, and %d transfers carry %d × %d = %d bytes." % (w, w // 8, k, w // 8, k, w // 8 * k))
    a = R.choice([4, 6, 8, 10, 12])
    b = R.choice([1, 2, 4])
    return nq("A memory has <b>%d</b> address lines and each location holds <b>%d byte%s</b>. How many bytes can it store?" % (a, b, "" if b == 1 else "s"), 2 ** a * b,
              [a * b, 2 ** a, 2 ** a * b * 8], "", "2<sup>%d</sup> = %s locations × %d byte%s = %s bytes." % (a, "{:,}".format(2 ** a), b, "" if b == 1 else "s", "{:,}".format(2 ** a * b)))


# ------------------------------------------------------------ 2.2 parity, checksums, 4.1 check digits
def bits(n, w=7):
    return format(n, "0%db" % w)


def parity_bit(R):
    v = R.randrange(1, 127)
    b = bits(v)
    ones = b.count("1")
    even = R.random() < 0.5
    p = ones % 2 if even else 1 - ones % 2
    return sq("The 7-bit data <b>%s</b> is sent with <b>%s parity</b>. What is the parity bit?" % (b, "even" if even else "odd"), str(p),
              [str(1 - p), str(ones), "%d%s" % (p, b)],
              "There are %d ones. With %s parity the total number of ones must be %s, so the parity bit is %d." % (ones, "even" if even else "odd", "even" if even else "odd", p))


def parity_error(R):
    even = R.random() < 0.5
    good = []
    while len(good) < 3:
        v = R.randrange(1, 255)
        b = bits(v, 8)
        if (b.count("1") % 2 == 0) == even and b not in good:
            good.append(b)
    while True:
        v = R.randrange(1, 255)
        bad = bits(v, 8)
        if (bad.count("1") % 2 == 0) != even:
            break
    return sq("These bytes were sent with <b>%s parity</b>. Which byte has an error?" % ("even" if even else "odd"), bad, good,
              "%s has %d ones, which is %s, so it breaks %s parity. The others each have an %s number of ones." %
              (bad, bad.count("1"), "odd" if even else "even", "even" if even else "odd", "even" if even else "odd"))


def checksum(R):
    n = R.randint(3, 4)
    vals = [R.randint(40, 250) for _ in range(n)]
    s = sum(vals)
    if s < 256:
        vals[0] = 250
        s = sum(vals)
    ans = s % 256
    return nq("A checksum is the sum of the data bytes, and if the sum is more than 255 the remainder after dividing by 256 is used. What is the checksum for <b>%s</b>?" %
              ", ".join(map(str, vals)), ans, [s, s // 256, (s % 100), ans + 1], "",
              "%s = %d. %d ÷ 256 leaves a remainder of %d." % (" + ".join(map(str, vals)), s, s, ans))


def isbn(R):
    d = [9, 7, 8] + [R.randrange(10) for _ in range(9)]
    s = sum(x * (1 if i % 2 == 0 else 3) for i, x in enumerate(d))
    c = (10 - s % 10) % 10
    num_ = "".join(map(str, d))
    return nq("An ISBN-13 check digit: multiply the 12 digits by 1, 3, 1, 3, … in turn, add the results, and subtract the last digit of the total from 10 (a result of 10 gives 0). What is the check digit for <b>%s</b>?" % num_,
              c, [s % 10, (s + 1) % 10 if (s + 1) % 10 != c else (s + 3) % 10, (10 - sum(d) % 10) % 10, 9 - c if 9 - c != c else 1], "",
              "The weighted sum is %d. Its last digit is %d, and 10 − %d = %d%s." % (s, s % 10, s % 10, 10 - s % 10, ", which becomes 0" if c == 0 else ""))


def mod11(R):
    d = [R.randrange(10) for _ in range(4)]
    w = [5, 4, 3, 2]
    s = sum(a * b for a, b in zip(d, w))
    r = s % 11
    c = (11 - r) % 11
    if c == 10:
        return None
    return nq("Modulo 11 check digit: multiply the digits <b>%s</b> by the weights 5, 4, 3, 2, add the results, find the remainder after dividing by 11 and subtract it from 11 (11 gives 0). What is the check digit?" %
              " ".join(map(str, d)), c, [r, s % 10, 11 - c if 0 <= 11 - c <= 9 and 11 - c != c else (c + 2) % 10, (c + 1) % 10], "",
              "%s = %d. %d ÷ 11 leaves %d, and 11 − %d = %d." % (" + ".join("%d × %d" % (a, b) for a, b in zip(d, w)), s, s, r, r, c if c else 11))


ERRCHK = [("a parity bit", "an extra bit that makes the number of 1s in each byte odd or even"),
          ("even parity", "the total number of 1s, including the parity bit, must be even"),
          ("odd parity", "the total number of 1s, including the parity bit, must be odd"),
          ("a checksum", "a value calculated from all the data in a block and sent with it"),
          ("a check digit", "an extra digit at the end of a code, worked out from the other digits"),
          ("an automatic repeat request", "the receiver asks for data to be sent again when an error is found"),
          ("data corruption", "bits that change while data is being sent, for example because of interference")]
ERRCHK_TF = (["A parity check cannot find an error where two bits have flipped.", "A checksum is worked out again by the receiver and compared.",
              "A check digit can catch a mistyped digit in a code.", "With even parity, 1011000 is sent as 10110001.", "Interference can corrupt data on a cable."],
             [("A parity bit can correct the error it finds.", "It only shows that an error happened; the data must be sent again."),
              ("A check digit proves that a barcode belongs to a real product.", "It only checks that the digits were entered or read correctly."),
              ("Odd parity means the data itself always has an odd value.", "It is about the number of 1 bits, not the value of the number."),
              ("Checksums are only used for data stored in memory.", "They are used to check data sent over networks too.")])


# ------------------------------------------------------------ 1.3 ethics and law (Singapore)
LAW_SG = [("the Personal Data Protection Act (PDPA)", "sets rules for how organisations collect, use and share people’s personal data"),
          ("the Computer Misuse Act", "makes it a crime to access or change computer material without permission"),
          ("the Copyright Act 2021", "protects creative work such as music, images and software from being copied without permission"),
          ("the Cybersecurity Act 2018", "protects critical information infrastructure such as power and water systems from cyber attacks"),
          ("the Do Not Call Registry", "lets people stop marketing calls and messages to their Singapore phone numbers"),
          ("the Spam Control Act", "sets rules for sending bulk commercial emails and SMS messages"),
          ("the Protection from Online Falsehoods and Manipulation Act (POFMA)", "deals with false statements of fact spread online"),
          ("fair use", "allows limited use of copyrighted work, for example a short quotation for a review or for teaching")]
LICENCE = [("freeware", "software that can be used for free but whose source code is not shared"),
           ("shareware", "software that can be tried for free for a time, after which you should pay"),
           ("open source software", "software whose source code anyone can see, change and share"),
           ("open courseware", "course materials from universities and schools shared freely online"),
           ("proprietary software", "software that is paid for and used under a licence, with the source code kept secret"),
           ("a Creative Commons licence", "lets creators give permission for others to reuse their work under certain conditions"),
           ("software piracy", "copying or sharing software without a licence"),
           ("plagiarism", "presenting someone else’s work or ideas as your own")]
PROTECT = {"accidental damage to data": ["deleting a file by mistake", "a power cut while a file is being saved", "data corrupted by a faulty hard disk", "spilling water on a laptop"],
           "a malicious act": ["installing spyware on a classmate’s laptop", "copying the school’s exam files without permission", "deleting a company’s records on purpose", "spreading ransomware"],
           "a way to protect data": ["making regular backups", "using a strong password", "installing anti-malware software", "using a firewall", "encrypting a laptop’s hard disk"]}
PRIVACY = [("spam", "unwanted messages sent to many people at once, often advertising"),
           ("cookies", "small files that websites store to remember you and can be used to track what you do"),
           ("phishing", "fake messages that trick people into giving away passwords or bank details"),
           ("pharming", "redirecting people from a real website to a fake one to steal their details"),
           ("spyware", "software that secretly records what you do, such as the keys you press"),
           ("unauthorised access", "using a computer or account without permission")]
LAW_SG_TF = (["Logging into a classmate’s account without permission is a crime under the Computer Misuse Act.", "Copyright protects a work as soon as it is created.",
              "Organisations must protect the personal data they collect under the PDPA.", "Shareware is meant to be paid for after the trial.",
              "Open source software lets users change the source code.", "Copying a friend’s essay and handing it in is plagiarism.",
              "Registering with the Do Not Call Registry can reduce marketing calls."],
             [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
              ("Freeware always comes with its source code.", "Freeware is free to use, but the code is often kept secret."),
              ("The PDPA lets companies sell your data to anyone.", "Organisations need consent and a reasonable purpose to use or share personal data."),
              ("Writing malware is legal as long as you do not spread it.", "Making or using programs to access computers without permission can be an offence."),
              ("A work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically."),
              ("Using cracked software is fine if it is only for school work.", "Using unlicensed software is piracy, whatever it is used for.")])
IMPACT = {"a social impact": ["people can study online from home", "friends keep in touch through social media", "elderly people may feel left out by apps they cannot use", "cyberbullying in group chats"],
          "an economic impact": ["shops sell to customers around the world online", "self-checkout machines reduce the number of cashier jobs", "new jobs in app development and cybersecurity", "companies save money with cloud services"]}
