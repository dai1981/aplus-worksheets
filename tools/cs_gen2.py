# -*- coding: utf-8 -*-
"""
Question generators for computing worksheets: data representation (binary, hexadecimal, units, images, sound, text),
logic, passwords, HTML, simple databases, ciphers. fn(R, ...) -> item or None.
"""
from cs_common import it, nq, sq, num, up1


def b(n, w):
    return format(n, "0%db" % w)


def flip_bits(R, s, k=1):
    i = R.randrange(len(s))
    return s[:i] + ("1" if s[i] == "0" else "0") + s[i + 1:]


# ------------------------------------------------------------ binary <-> denary
def bin2den(R, w=8):
    n = R.randint(1, 2 ** w - 1)
    s = b(n, w)
    rev = int(s[::-1], 2)
    ones = s.count("1")
    pv = [2 ** (w - 1 - i) for i in range(w)]
    parts = [str(p) for p, c in zip(pv, s) if c == "1"]
    return nq("What is the binary number <b>%s</b> in denary?" % s, n, [rev, n + 1, n - 1, ones, n + 2 ** (w - 1) if n < 2 ** (w - 1) else n - 2 ** (w - 1)], "",
              "Add the place values that have a 1: %s = %d." % (" + ".join(parts), n))


def den2bin(R, w=8):
    n = R.randint(1, 2 ** w - 1)
    s = b(n, w)
    wr = [s[::-1], b(n + 1, w) if n + 1 < 2 ** w else b(n - 2, w), b(n - 1, w), flip_bits(R, s)]
    pv = [2 ** (w - 1 - i) for i in range(w)]
    return sq("What is the denary number <b>%d</b> as a %d-bit binary number?" % (n, w), s, wr,
              "Place values %s. Take the biggest that fit: %s = %d → %s." % (
                  " ".join(map(str, pv)), " + ".join(str(p) for p, c in zip(pv, s) if c == "1"), n, s))


def bin_place(R, w=8):
    k = R.randrange(w)
    pv = 2 ** (w - 1 - k)
    return nq("In an %d-bit binary number, what is the place value of bit %d counting from the left?" % (w, k + 1) if w == 8 else
              "In a %d-bit binary number, what is the place value of bit %d counting from the left?" % (w, k + 1), pv,
              [pv * 2, pv // 2 if pv > 1 else 3, k + 1, w - k], "",
              "From the right the place values are 1, 2, 4, 8, 16, 32, 64, 128 …; bit %d from the left is %d." % (k + 1, pv))


def bin_max(R):
    w = R.randint(2, 10)
    ans = 2 ** w - 1
    if R.random() < 0.5:
        return nq("What is the largest number you can store in %d bits?" % w, ans, [2 ** w, w * 2, 2 ** (w - 1), w], "",
                  "%d bits give 2<sup>%d</sup> = %d patterns, from 0 to %d." % (w, w, 2 ** w, ans))
    return nq("How many different values can %d bits represent?" % w, 2 ** w, [ans, w * 2, 2 ** (w - 1), w ** 2 if w ** 2 != 2 ** w else w * 3], "",
              "Each extra bit doubles the number of patterns: 2<sup>%d</sup> = %d." % (w, 2 ** w))


def bits_needed(R):
    n = R.randint(3, 200)
    k = max(1, (n - 1).bit_length())
    return nq("What is the smallest number of bits needed to give a different code to each of %d items?" % n, k,
              [k + 1, k - 1 if k > 1 else k + 2, n // 2 if n // 2 not in (k, k + 1) else k + 3, 8 if k != 8 else 7], "",
              "%d bits give %d codes and %d bits give %d codes, so %d bits are needed." % (k - 1, 2 ** (k - 1), k, 2 ** k, k))


def bin_add(R, w=8, overflow=None):
    for _ in range(50):
        a, c = R.randint(1, 2 ** w - 1), R.randint(1, 2 ** w - 1)
        ov = a + c >= 2 ** w
        if overflow is None or ov == overflow:
            break
    else:
        return None
    s = a + c
    if ov and R.random() < 0.5:
        return sq("Add these %d-bit binary numbers: <b>%s + %s</b>. What happens?" % (w, b(a, w), b(c, w)), "An overflow error: the answer needs %d bits" % (w + 1),
                  ["The answer is %s with no error" % b(s % 2 ** w, w), "A carry into bit 1 is lost", "The answer is 0"],
                  "%d + %d = %d, which is more than %d, the largest %d-bit number, so there is an overflow." % (a, c, s, 2 ** w - 1, w))
    ans = b(s, w + 1) if ov else b(s, w)
    wr = [b(a | c, w), b((s + 2) % 2 ** w, w), b(a ^ c, w), b(s % 2 ** w, w) if ov else flip_bits(R, ans)]
    return sq("What is <b>%s + %s</b> in binary?" % (b(a, w), b(c, w)), ans, wr,
              "Add from the right: 1 + 1 = 10 (write 0, carry 1), 1 + 1 + 1 = 11 (write 1, carry 1). In denary %d + %d = %d%s." % (
                  a, c, s, " (it needs %d bits: overflow)" % (w + 1) if ov else ""))


def bin_shift(R, w=8):
    n = R.randint(1, 63)
    k = R.randint(1, 3)
    left = R.random() < 0.5
    if left and n << k >= 2 ** w:
        return None
    if not left:
        n = R.randint(8, 255)
    r = (n << k) if left else (n >> k)
    q = "The binary number <b>%s</b> is shifted %d place%s to the %s. What is the result in denary?" % (b(n, w), k, "" if k == 1 else "s", "left" if left else "right")
    return nq(q, r, [n * k if left else n // k, n >> k if left else n << k if n << k < 256 else n * 2, r + 1, n], "",
              "A %s shift by %d multiplies%s by 2<sup>%d</sup> = %d: %d %s %d = %d." % (
                  "left" if left else "right", k, "" if left else " (divides)", k, 2 ** k, n, "×" if left else "÷", 2 ** k, r) if left else
              "A right shift by %d divides by 2<sup>%d</sup> = %d and drops any remainder: %d ÷ %d = %d." % (k, k, 2 ** k, n, 2 ** k, r))


# ------------------------------------------------------------ hexadecimal
HEX = "0123456789ABCDEF"


def hex2den(R):
    n = R.randint(16, 255)
    h = "%02X" % n
    hi, lo = n // 16, n % 16
    return nq("What is the hexadecimal number <b>%s</b> in denary?" % h, n, [hi * 10 + lo, lo * 16 + hi, hi + lo, n + 16], "",
              "%s = %d × 16 + %d = %d." % (h, hi, lo, n))


def den2hex(R):
    n = R.randint(16, 255)
    h = "%02X" % n
    hi, lo = n // 16, n % 16
    wr = ["%X%X" % (lo, hi) if lo != hi else "%X%X" % (lo, (hi + 1) % 16), "%d%d" % (hi, lo) if lo < 10 and hi < 10 and "%d%d" % (hi, lo) != h else "%X" % (n + 1), "%02X" % ((n + 16) % 256), "%02X" % (n - 1)]
    return sq("What is the denary number <b>%d</b> in hexadecimal?" % n, h, wr, "%d ÷ 16 = %d remainder %d, so the digits are %s and %s: %s." % (n, hi, lo, HEX[hi], HEX[lo], h))


def hex2bin(R):
    n = R.randint(16, 255)
    h = "%02X" % n
    s = b(n, 8)
    wr = [b(int("%X%X" % (n % 16, n // 16), 16), 8) if n % 16 != n // 16 else flip_bits(R, s), flip_bits(R, s), b((n + 1) % 256, 8), s[4:] + s[:4] if s[4:] != s[:4] else b(n ^ 0x81, 8)]
    return sq("What is the hexadecimal number <b>%s</b> in binary?" % h, s, wr,
              "Each hex digit is 4 bits (a nibble): %s = %s and %s = %s, so %s = %s." % (h[0], s[:4], h[1], s[4:], h, s))


def bin2hex(R):
    n = R.randint(16, 255)
    s = b(n, 8)
    h = "%02X" % n
    wr = ["%X%X" % (n % 16, n // 16) if n % 16 != n // 16 else "%02X" % (n + 1), "%d" % n, "%02X" % (n ^ 1), "%02X" % ((n + 32) % 256)]
    return sq("What is the binary number <b>%s</b> in hexadecimal?" % s, h, wr,
              "Split into nibbles: %s = %s and %s = %s, so the answer is %s." % (s[:4], HEX[n // 16], s[4:], HEX[n % 16], h))


def hex_digit(R):
    v = R.randint(10, 15)
    if R.random() < 0.5:
        return sq("Which hexadecimal digit stands for the denary value %d?" % v, HEX[v], [HEX[x] for x in R.sample([x for x in range(10, 16) if x != v], 3)],
                  "A = 10, B = 11, C = 12, D = 13, E = 14 and F = 15, so %d is %s." % (v, HEX[v]))
    return nq("What is the denary value of the hexadecimal digit %s?" % HEX[v], v, [v - 1, v + 1, v - 9, v + 6], "",
              "A = 10, B = 11, C = 12, D = 13, E = 14 and F = 15.")


# ------------------------------------------------------------ units
UNITS = ["bit", "nibble", "byte", "kilobyte", "megabyte", "gigabyte", "terabyte", "petabyte"]


def units_order(R):
    i = R.randrange(2, 7)
    big = R.random() < 0.5
    ch = R.sample([u for k, u in enumerate(UNITS[2:]) if k + 2 != i], 3)
    if big:
        ans = max([UNITS[i]] + ch, key=UNITS.index)
    else:
        ans = min([UNITS[i]] + ch, key=UNITS.index)
    w = [x for x in [UNITS[i]] + ch if x != ans]
    return it("Which of these is the %s?" % ("largest" if big else "smallest"), ans, w,
              "In order from smallest: bit, nibble, byte, kilobyte, megabyte, gigabyte, terabyte, petabyte.")


def units_convert(R, base=1000):
    kind = R.randrange(4)
    if kind == 0:
        n = R.randint(2, 12)
        return nq("How many bits are in %d bytes?" % n, n * 8, [n * 4, n, n * 10, n * 16], "bits", "1 byte = 8 bits, so %d × 8 = %d bits." % (n, n * 8))
    if kind == 1:
        n = R.choice([16, 24, 32, 40, 48, 56, 64, 80, 96, 120])
        return nq("How many bytes are %d bits?" % n, n // 8, [n // 4, n * 8, n // 2, n // 10 if n % 10 == 0 else n // 16], "bytes", "Divide by 8: %d ÷ 8 = %d bytes." % (n, n // 8))
    big = UNITS[R.randint(3, 6)]
    small = UNITS[UNITS.index(big) - 1]
    n = R.randint(2, 9)
    ans = n * base
    if kind == 2:
        return nq("How many %ss are in %d %ss? (Use 1 %s = %s %ss.)" % (small, n, big, big, num(base), small), ans, [n * 8, n * (1024 if base == 1000 else 1000), n * 100, n * base * base], small + "s",
                  "%d × %s = %s %ss." % (n, num(base), num(ans), small))
    return nq("How many %ss are %s %ss? (Use 1 %s = %s %ss.)" % (big, num(ans), small, big, num(base), small), n, [n * 8, ans // 100, n * 10, n + 1], big + "s",
              "%s ÷ %s = %d %ss." % (num(ans), num(base), n, big))


def file_fit(R):
    gb = R.choice([4, 8, 16, 32, 64])
    mb = R.choice([4, 5, 8, 10, 20, 25, 40, 50])
    ans = gb * 1000 // mb
    return nq("A memory card holds %d GB. Each photo is %d MB. How many photos fit on the card? (Use 1 GB = 1,000 MB.)" % (gb, mb), ans,
              [gb * 1024 // mb, gb // mb if gb // mb else gb * mb, ans * 2, gb * mb], "photos",
              "%d GB = %s MB, and %s ÷ %d = %s photos." % (gb, num(gb * 1000), num(gb * 1000), mb, num(ans)))


# ------------------------------------------------------------ images, sound, text
def image_size(R):
    w, h = R.choice([(10, 10), (20, 10), (16, 16), (32, 32), (100, 50), (200, 100), (64, 64), (40, 30), (50, 20)])
    d = R.choice([1, 2, 4, 8, 16, 24])
    bits = w * h * d
    kind = R.randrange(2)
    if kind == 0 or bits % 8:
        return nq("An image is %d × %d pixels with a colour depth of %d bit%s. What is its file size in bits?" % (w, h, d, "" if d == 1 else "s"), bits,
                  [w * h, w * h * (2 ** d), (w + h) * d, bits // 8], "bits", "File size = width × height × colour depth = %d × %d × %d = %s bits." % (w, h, d, num(bits)))
    return nq("An image is %d × %d pixels with a colour depth of %d bits. What is its file size in bytes?" % (w, h, d), bits // 8,
              [bits, w * h * d // 4, w * h, w * h * (2 ** d) // 8], "bytes",
              "%d × %d × %d = %s bits, and ÷ 8 = %s bytes." % (w, h, d, num(bits), num(bits // 8)))


def colour_depth(R):
    d = R.randint(1, 8)
    if R.random() < 0.5:
        return nq("An image has a colour depth of %d bit%s. How many different colours can it use?" % (d, "" if d == 1 else "s"), 2 ** d,
                  [d * 2 if d * 2 != 2 ** d else d + 3, 2 ** d - 1, d, 2 ** (d + 1)], "colours", "Number of colours = 2<sup>colour depth</sup> = 2<sup>%d</sup> = %d." % (d, 2 ** d))
    return nq("An image uses %d colours. What is the smallest colour depth that can store it?" % 2 ** d, d, [2 ** d // 2, d + 1, d - 1 if d > 1 else d + 2, 2 ** d], "bits",
              "2<sup>%d</sup> = %d, so %d bits are needed." % (d, 2 ** d, d))


def sound_size(R):
    rate = R.choice([8000, 11000, 22000, 44100, 48000])
    res = R.choice([8, 16, 24])
    sec = R.randint(2, 10)
    bits = rate * res * sec
    if R.random() < 0.5:
        return nq("A sound is sampled %s times a second with a sample resolution of %d bits for %d seconds. What is the file size in bits?" % (num(rate), res, sec), bits,
                  [rate * res, rate * sec, bits // 8, rate * res * sec * 2], "bits",
                  "File size = sample rate × resolution × seconds = %s × %d × %d = %s bits." % (num(rate), res, sec, num(bits)))
    return nq("A sound is sampled %s times a second with %d-bit samples for %d seconds. What is the file size in bytes?" % (num(rate), res, sec), bits // 8,
              [bits, rate * sec, rate * res // 8, bits // 16], "bytes", "%s × %d × %d = %s bits, ÷ 8 = %s bytes." % (num(rate), res, sec, num(bits), num(bits // 8)))


def ascii_code(R):
    c = R.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    base = R.choice([("A", 65), ("a", 97)])
    up = base[0] == "A"
    ch = c if up else c.lower()
    code = ord(ch)
    off = ord(c) - 65
    return nq("In ASCII, “%s” has the code %d. What is the code for “%s”?" % (base[0], base[1], ch), code, [off + 1, code + 1, code - 1, code + 32 if up else code - 32], "",
              "Letters are in order: “%s” is %d place%s after “%s”, so %d + %d = %d." % (ch, off, "" if off == 1 else "s", base[0], base[1], off, code))


def text_size(R):
    n = R.randint(5, 60)
    bits = R.choice([7, 8, 16])
    name = {7: "7-bit ASCII", 8: "extended ASCII (8 bits per character)", 16: "a 16-bit Unicode encoding"}[bits]
    return nq("How many bits are needed to store a %d-character message in %s?" % (n, name), n * bits, [n, n * 8 if bits != 8 else n * 7, n * bits // 8, n + bits], "bits",
              "%d characters × %d bits = %d bits." % (n, bits, n * bits))


def rle(R):
    """run-length encoding of a row of pixels"""
    cs = R.choice([("B", "W"), ("R", "G"), ("0", "1")])
    runs = []
    for i in range(R.randint(3, 5)):
        runs.append((cs[i % 2], R.randint(1, 6)))
    row = "".join(c * n for c, n in runs)
    enc = " ".join("%d%s" % (n, c) for c, n in runs)
    wr = [" ".join("%s%d" % (c, n) for c, n in runs), " ".join("%d%s" % (n + 1 if i == 0 else n, c) for i, (c, n) in enumerate(runs)),
          " ".join("%d%s" % (n, cs[1] if c == cs[0] else cs[0]) for c, n in runs), " ".join("%d%s" % (n, c) for c, n in runs[:-1])]
    return sq("Which is the run-length encoding of <b>%s</b>?" % row, enc, wr, "Count each run of the same symbol: %s." % enc)


def caesar(R, enc=None):
    words = ["CAT", "DOG", "CODE", "BYTE", "DATA", "LOOP", "BUG", "MOUSE", "SAFE", "PIXEL", "ROBOT", "CLOUD", "LOGIN", "SERVER", "MEMORY"]
    w = R.choice(words)
    k = R.randint(1, 5)
    enc = R.random() < 0.5 if enc is None else enc
    sh = lambda s, k: "".join(chr((ord(c) - 65 + k) % 26 + 65) for c in s)
    if enc:
        ans = sh(w, k)
        return sq("Encrypt <b>%s</b> with a Caesar cipher, shifting each letter %d place%s forward." % (w, k, "" if k == 1 else "s"), ans,
                  [sh(w, -k), sh(w, k + 1), sh(w, k - 1) if k > 1 else sh(w, k + 2), ans[::-1] if ans[::-1] != ans else sh(w, k + 3)],
                  "Move each letter %d forward in the alphabet: %s → %s." % (k, w, ans))
    c = sh(w, k)
    return sq("This message was encrypted with a Caesar cipher (shift %d forward): <b>%s</b>. What is the plain text?" % (k, c), w,
              [sh(c, k), sh(w, 1) if k != 1 else sh(w, 2), sh(w, -1), c], "Move each letter %d back: %s → %s." % (k, c, w))


# ------------------------------------------------------------ logic
def tv(x, d="py"):
    return ("True" if x else "False") if d == "py" else ("TRUE" if x else "FALSE")


def logic_eval(R, d="py"):
    a, b_ = R.randint(1, 20), R.randint(1, 20)
    x, y = R.randint(1, 20), R.randint(1, 20)
    c1 = (x > a)
    c2 = (y < b_)
    op = R.choice(["AND", "OR"])
    neg = R.random() < 0.25
    val = (c1 and c2) if op == "AND" else (c1 or c2)
    if neg:
        val = not val
    o = op.lower() if d == "py" else op
    nt = "not " if d == "py" else "NOT "
    expr = "%s(x &gt; %d %s y &lt; %d)" % (nt if neg else "", a, o, b_) if neg else "x &gt; %d %s y &lt; %d" % (a, o, b_)
    return sq("x = %d and y = %d. What is the value of <b>%s</b>?" % (x, y, expr), tv(val, d), [tv(not val, d), str(x), "an error"],
              "x &gt; %d is %s and y &lt; %d is %s; %s gives %s%s." % (a, tv(c1, d), b_, tv(c2, d), op, tv((c1 and c2) if op == "AND" else (c1 or c2), d),
                                                                     ", and NOT flips it to %s" % tv(val, d) if neg else ""))


def compare_tf(R):
    """block-style comparison: is it true?"""
    v = R.choice(["score", "age", "temperature", "lives", "speed"])
    x = R.randint(0, 20)
    n = R.randint(0, 20)
    op = R.choice([">", "<", "="])
    val = {">": x > n, "<": x < n, "=": x == n}[op]
    return sq("%s is %d. Is <b>%s %s %d</b> true or false?" % (up1(v), x, v, op.replace(">", "&gt;").replace("<", "&lt;"), n), "true" if val else "false",
              ["false" if val else "true", "It depends on the computer", "It is neither"],
              "%d %s %d is %s." % (x, {">": "is greater than", "<": "is less than", "=": "equals"}[op], n, "true" if val else "false") if val else
              "It is false: %d %s %d." % (x, {">": "is not greater than", "<": "is not less than", "=": "does not equal"}[op], n))


# ------------------------------------------------------------ passwords
PW_WEAK = ["password", "123456", "qwerty", "football", "letmein", "abc123", "iloveyou", "monkey", "dragon", "sunshine", "admin", "welcome"]


def password_strong(R):
    words = ["Purple", "Tiger", "Rocket", "Banana", "Cloud", "Pencil", "Dragon", "Pizza", "Comet", "Wizard", "Ocean", "Turtle"]
    a, c = R.sample(words, 2)
    good = "%s%s!%d%s" % (a, c.lower(), R.randint(10, 99), R.choice("#?$&"))
    name = R.choice(["Amelia", "Oliver", "Isla", "Noah", "Freya", "Jack"])
    wr = [R.choice(PW_WEAK), name.lower() + str(R.randint(2008, 2018)), a.lower(), "%d%d%d%d" % (R.randint(1, 9), R.randint(1, 9), R.randint(1, 9), R.randint(1, 9))]
    return sq("Which of these is the strongest password?", good, R.sample(wr, 3),
              "A strong password is long and mixes upper case, lower case, numbers and symbols, and is not a real name or a common word.")


# ------------------------------------------------------------ HTML
TAGS = [("&lt;b&gt;", "makes text bold"), ("&lt;i&gt;", "makes text italic"), ("&lt;h1&gt;", "makes the biggest heading"),
        ("&lt;p&gt;", "starts a paragraph"), ("&lt;img&gt;", "shows an image"), ("&lt;a&gt;", "makes a hyperlink"),
        ("&lt;br&gt;", "starts a new line"), ("&lt;ul&gt;", "starts a bulleted list"), ("&lt;li&gt;", "is one item in a list"),
        ("&lt;title&gt;", "sets the text in the browser tab"), ("&lt;table&gt;", "makes a table"), ("&lt;body&gt;", "holds the content you see on the page"),
        ("&lt;ol&gt;", "starts a numbered list"), ("&lt;hr&gt;", "draws a horizontal line"), ("&lt;video&gt;", "plays a video"),
        ("&lt;audio&gt;", "plays a sound"), ("&lt;button&gt;", "makes a button you can click"), ("&lt;head&gt;", "holds information about the page, such as its title"),
        ("&lt;html&gt;", "wraps the whole page"), ("&lt;tr&gt;", "is one row of a table"), ("&lt;input&gt;", "makes a box where the user can type")]


def html_tag(R):
    k, v = R.choice(TAGS)
    if R.random() < 0.5:
        return sq("Which HTML tag %s?" % v, k, [a for a, _ in R.sample([t for t in TAGS if t[0] != k], 3)], "%s %s." % (k, v))
    return sq("What does the HTML tag %s do?" % k, "It " + v, ["It " + b_ for _, b_ in R.sample([t for t in TAGS if t[0] != k], 3)], "%s %s." % (k, v))


def html_close(R):
    k, v = R.choice([t for t in TAGS if t[0] not in ("&lt;img&gt;", "&lt;br&gt;")])
    inner = k[4:-4]
    ans = "&lt;/%s&gt;" % inner
    return sq("Which is the closing tag for %s?" % k, ans, ["&lt;%s/&gt;" % inner, "&lt; %s end&gt;" % inner if False else "&lt;end%s&gt;" % inner, "/%s" % inner, "&lt;%s&gt;" % inner],
              "A closing tag has a / after the &lt;: %s." % ans)


# ------------------------------------------------------------ simple databases
PETS = [("Bella", "dog", 4, "brown"), ("Max", "cat", 2, "black"), ("Coco", "rabbit", 1, "white"), ("Leo", "dog", 7, "black"),
        ("Milo", "hamster", 1, "brown"), ("Luna", "cat", 5, "white"), ("Rex", "dog", 3, "white"), ("Daisy", "rabbit", 3, "brown"),
        ("Ollie", "cat", 9, "brown"), ("Pip", "hamster", 2, "white"), ("Rosie", "dog", 1, "brown"), ("Tom", "cat", 4, "black")]


def db_table(rows):
    th = "".join("<th>%s</th>" % h for h in ("Name", "Animal", "Age", "Colour"))
    tr = "".join("<tr><td>%s</td><td>%s</td><td>%d</td><td>%s</td></tr>" % r for r in rows)
    return "<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (th, tr)


def db_query(R, sql=False):
    rows = R.sample(PETS, R.randint(6, 8))
    kind = R.randrange(4)
    if kind == 0:
        a = R.choice(sorted({r[1] for r in rows}))
        hit = [r for r in rows if r[1] == a]
        cond = "Animal = %s" % a if not sql else "Animal = '%s'" % a
    elif kind == 1:
        n = R.randint(2, 5)
        hit = [r for r in rows if r[2] > n]
        cond = "Age &gt; %d" % n
    elif kind == 2:
        c = R.choice(sorted({r[3] for r in rows}))
        hit = [r for r in rows if r[3] == c]
        cond = "Colour = %s" % c if not sql else "Colour = '%s'" % c
    else:
        a = R.choice(sorted({r[1] for r in rows}))
        c = R.choice(sorted({r[3] for r in rows}))
        hit = [r for r in rows if r[1] == a and r[3] == c]
        cond = ("Animal = %s AND Colour = %s" if not sql else "Animal = '%s' AND Colour = '%s'") % (a, c)
    n = len(hit)
    q = db_table(rows) + ("How many records match the search <b>%s</b>?" % cond if not sql else
                          "How many records does this query return?<span class='code'>SELECT Name FROM Pets WHERE %s</span>" % cond.replace(" ", " "))
    return nq(q, n, [n + 1, n - 1, len(rows) - n, len(rows)], "", "The matching records are: %s." % (", ".join(r[0] for r in hit) if hit else "none"))


def db_terms(R):
    rows = R.sample(PETS, 5)
    kind = R.randrange(3)
    tab = db_table(rows)
    if kind == 0:
        return nq(tab + "How many records are in this table?", 5, [4, 6, 20, 3], "", "Each row is one record: 5 rows, 5 records.")
    if kind == 1:
        return nq(tab + "How many fields does each record have?", 4, [5, 3, 20, 1], "", "Each column is a field: Name, Animal, Age and Colour.")
    r = R.choice(rows)
    return sq(tab + "Which field holds the value <b>%s</b> for %s?" % (r[2], r[0]), "Age", ["Name", "Animal", "Colour"], "%d is in the Age column." % r[2])
