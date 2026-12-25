# -*- coding: utf-8 -*-
"""Own question makers for Class 3 of NCERT Maths Mela: length at a class party (Chapter 10), tiles, borders and rangoli (Chapter 14)."""
from ws_common import svg_wrap, text, fig
from in_prim import mcq, Kid

COL = [("red", "#d9534f"), ("yellow", "#f2c230"), ("green", "#3a9a5b"), ("blue", "#3b7dc4"), ("orange", "#ee8b2d"), ("white", "#ffffff")]


def named(f, n):
    f.__name__ = n
    return f


# ------------------------------------------------------------ length
LONG = [("a paper chain", 120, 480), ("a banner", 150, 390), ("a string of lights", 210, 690), ("a table", 105, 240), ("a ribbon", 105, 380), ("a mat", 110, 290), ("a skipping rope", 205, 310), ("a flower garland", 110, 260)]


def mc(v):
    return ("%d m %d cm" % divmod(v, 100)) if v % 100 else "%d m" % (v // 100)


def m_cm(r):
    t, a, b = r.choice(LONG); v = r.randint(a, b); m, c = divmod(v, 100)
    if not c: raise AssertionError
    if r.random() < .5:
        return mcq("%s is %s long. How many centimetres is that?" % (t[0].upper() + t[1:], mc(v)), "%d cm" % v, ["%d cm" % x for x in (m * 10 + c, m + c, v + 100, v - 10)], "%d m = %d cm, and %d + %d = <b>%d cm</b>." % (m, m * 100, m * 100, c, v))
    return mcq("%s is %d cm long. How long is that in metres and centimetres?" % (t[0].upper() + t[1:], v), mc(v), [mc(x) for x in (c * 100 + m if c < 10 else v + 100, v - 10, v + 10, v - 100) if x > 0], "%d cm = %d cm + %d cm = <b>%s</b>." % (v, m * 100, c, mc(v)))


def span(r):
    k, j = Kid(r).next(), None
    P = Kid(r); k = P.next(); j = P.next(); t = r.choice(["the party table", "the classroom door", "the stage", "the blackboard", "the long mat", "the bench"])
    a = r.randint(7, 15); b = a - r.randint(2, 4)
    kind = r.choice([0, 0, 0, 1, 1, 1, 1, 1, 2])
    if kind == 0:
        return mcq("%s measures %s: %d handspans. %s measures it too: %d handspans. Both measured carefully. Why are the numbers different?" % (k["n"], t, a, j["n"], b), "%s’s handspan is bigger" % j["n"], ["%s’s handspan is bigger" % k["n"], "The length has changed", "Handspans cannot be counted"], "A bigger handspan fits fewer times, so <b>%s’s handspan is bigger</b>." % j["n"])
    if kind == 1:
        s = r.choice([12, 14, 15, 16, 20]); n = r.randint(4, 9)
        return mcq("%s’s handspan is %d cm. %s is %d handspans long. About how many centimetres is that?" % (k["n"], s, t[0].upper() + t[1:], n), "%d cm" % (s * n), ["%d cm" % x for x in (s + n, s * (n - 1), s * n + 10)], "%d × %d cm = <b>%d cm</b>." % (n, s, s * n))
    return mcq("%s says that %s is %d footsteps long. What does the shopkeeper still need to know before he can cut a cloth for it?" % (k["n"], t, a), "How long one footstep is", ["How fast %s walks" % k["n"], "How many people were there", "The colour of the shoes"], "A footstep is not a standard unit. We need its length in <b>cm</b>, or we measure again with a metre scale.")


def closest(r):
    T = [("long is a new pencil", "18 cm", ["18 m", "2 cm", "180 cm"]), ("high is the door of a classroom", "2 m", ["20 cm", "20 m", "2 cm"]), ("wide is your little finger", "1 cm", ["10 cm", "1 m", "30 cm"]), ("long is a cricket bat", "85 cm", ["8 cm", "8 m", "3 m"]),
         ("long is a spoon", "15 cm", ["15 m", "1 cm", "2 m"]), ("long is a bus", "10 m", ["10 cm", "1 m", "100 m"]), ("wide is a samosa", "8 cm", ["80 cm", "1 cm", "8 m"]), ("long is a saree", "5 m", ["5 cm", "50 cm", "50 m"]),
         ("long is a school desk for two", "1 m", ["1 cm", "10 m", "10 cm"]), ("long is a matchstick", "4 cm", ["40 cm", "4 m", "1 m"]), ("long is a cricket pitch", "20 m", ["2 m", "20 cm", "200 m"]), ("tall is a child in Class 3", "125 cm", ["12 cm", "12 m", "25 cm"]),
         ("wide is a bangle", "6 cm", ["60 cm", "6 m", "1 m"]), ("tall is a coconut palm", "15 m", ["15 cm", "1 m", "150 m"]), ("tall is a storybook", "24 cm", ["2 cm", "24 m", "2 m"])]
    a, c, w = r.choice(T)
    return mcq("About how %s? Choose the best estimate." % a, c, w, "Compare it with things you know: a fingernail is about 1 cm wide and a door handle is about 1 m above the floor. The best estimate is <b>%s</b>." % c)


def tool(r):
    T = [("the length of a matchbox", "a 15 cm ruler"), ("the length of the school playground", "a long measuring tape"), ("the distance round a child’s waist", "a tailor’s tape"), ("the width of a stamp", "a 15 cm ruler"), ("the distance round your head", "a tailor’s tape"), ("the length of a kabaddi court", "a long measuring tape"),
         ("the cloth for a curtain in a shop", "a metre rod"), ("the length of a crayon", "a 15 cm ruler"), ("a piece of ribbon sold by the metre", "a metre rod")]
    a, c = r.choice(T); W = ["a 15 cm ruler", "a long measuring tape", "a tailor’s tape", "a metre rod", "a clock", "a weighing scale"]
    bad = {"a 15 cm ruler": ["a long measuring tape", "a clock", "a weighing scale"], "a long measuring tape": ["a 15 cm ruler", "a clock", "a weighing scale"], "a tailor’s tape": ["a clock", "a 15 cm ruler", "a weighing scale"], "a metre rod": ["a 15 cm ruler", "a weighing scale", "a clock"]}[c]
    return mcq("Which tool is best for measuring %s?" % a, c, bad, "Choose a tool that is long enough and that fits the shape: <b>%s</b>." % c)


def party(r):
    P = Kid(r); k = P.next(); j = P.next(); kind = r.randrange(5)
    a = r.randrange(105, 480, 5); b = r.randrange(35, 240, 5)
    if kind == 0:
        return mcq("%s makes a paper chain of %s. %s makes one of %s. They join the two. How long is the chain now?" % (k["n"], mc(a), j["n"], mc(b) if b >= 100 else "%d cm" % b), mc(a + b), [mc(x) for x in (a + b + 100, a + b - 10, abs(a - b) + 100, a + b + 20) if x >= 100], "%d cm + %d cm = %d cm = <b>%s</b>." % (a, b, a + b, mc(a + b)))
    if kind == 1:
        if b >= a - 100: raise AssertionError
        return mcq("A roll has %s of ribbon. %s cuts off %s for a gift. How much ribbon is left?" % (mc(a), k["n"], mc(b) if b >= 100 else "%d cm" % b), mc(a - b), [mc(x) for x in (a + b, a - b + 100, a - b + 10, a - b + 20)], "%d cm − %d cm = %d cm = <b>%s</b>." % (a, b, a - b, mc(a - b)))
    if kind == 2:
        n, s = r.randint(3, 9), r.choice([10, 15, 20, 25, 30, 40, 50])
        return mcq("%s hangs %d paper flags side by side. Each flag is %d cm wide. How long is the row?" % (k["n"], n, s), "%d cm" % (n * s), ["%d cm" % x for x in (n + s, n * s + s, n * s - 10, n * s + 10)], "%d × %d cm = <b>%d cm</b>." % (n, s, n * s))
    if kind == 3:
        h = r.randint(112, 134); d = r.randint(3, 11)
        return mcq("%s is %d cm tall. %s is %d cm taller. How tall is %s?" % (k["n"], h, j["n"], d, j["n"]), "%d cm" % (h + d), ["%d cm" % x for x in (h - d, h + d + 10, h + d - 1)], "%d + %d = <b>%d cm</b>." % (h, d, h + d))
    s = r.choice([20, 25, 50, 10]); n = r.randint(1, 3)
    return mcq("%s cuts a ribbon of %d m into pieces of %d cm. How many pieces does %s get?" % (k["n"], n, s, k["he"]), n * 100 // s, [n * 10 // s + 1 if n * 10 // s else n + s, n * 100 // s + 1, 100 // s if n > 1 else 100 // s + 5, n * 100 // s - 1], "%d m = %d cm. %d ÷ %d = <b>%d</b> pieces." % (n, n * 100, n * 100, s, n * 100 // s))


def order(r):
    L = r.sample([v for v in range(85, 330, 5)], 4)
    if max(L) < 200 or min(L) > 150: raise AssertionError
    T = ["%d cm" % v if (i % 2 or v < 100) else mc(v) for i, v in enumerate(L)]
    big = r.random() < .5; w = max(L) if big else min(L)
    c = T[L.index(w)]; k = Kid(r).next()
    return mcq("%s has four ropes: %s. Which is the %s?" % (k["n"], ", ".join(T), "longest" if big else "shortest"), c, [t for t in T if t != c], "Write all of them in cm: %s. The %s is <b>%s</b>." % (", ".join("%d cm" % v for v in L), "longest" if big else "shortest", c))


# ------------------------------------------------------------ tiles, borders, rangoli
def cell(x, y, c, s=34):
    return "<rect x='%s' y='%s' width='%d' height='%d' fill='%s' stroke='#444' stroke-width='1.6'/>" % (x, y, s, s, c)


def floor_hidden(r):
    w, h = r.randint(5, 8), r.randint(4, 5); a, b = r.randint(2, w - 2), r.randint(2, h - 2)
    x0, y0 = r.randint(1, w - a - 1) if w - a - 1 >= 1 else 0, r.randint(1, h - b - 1) if h - b - 1 >= 1 else 0
    A, B = r.sample(COL[:5], 2)
    s = "".join(cell(4 + 34 * i, 4 + 34 * j, A[1] if (i + j) % 2 else "#fff") for i in range(w) for j in range(h))
    s += "<rect x='%d' y='%d' width='%d' height='%d' fill='#8a6d4b' stroke='#333' stroke-width='2.5'/>" % (4 + 34 * x0, 4 + 34 * y0, 34 * a, 34 * b) + text(4 + 34 * x0 + 17 * a, 10 + 34 * y0 + 17 * b, "mat", 15, "middle", "#fff")
    return mcq(fig(svg_wrap(34 * w + 8, 34 * h + 8, s, "a floor of square tiles, a mat covers some of them")) + "The tiles go on under the mat. How many tiles does the mat cover?", a * b, [a + b, a * b + a, a * b + b, a * b - 1, a * b + 1], "Follow the rows and columns: %d in a row, %d rows. %d × %d = <b>%d</b> tiles." % (a, b, b, a, a * b))


def border(r):
    n = r.choice([2, 3, 3, 4]); C = r.sample(COL, min(n, 3)); core = C if n < 4 else [C[0], C[0], C[1], C[2]]
    if n == 3 and r.random() < .5: core = [C[0], C[0], C[1]]
    shown = n * 2 + r.randint(1, 2); t = r.randint(shown + 2, 24); a = core[(t - 1) % n]
    s = "".join(cell(4 + 34 * i, 4, core[i % n][1]) for i in range(shown)) + text(4 + 34 * shown + 14, 28, "…", 20)
    ans = a[0]; O = [c[0] for c in dict.fromkeys(core)] + [c[0] for c in COL]
    what = r.choice(["the border of a saree", "a row of floor tiles", "the edge of a dupatta", "a bead chain", "the border of a rangoli", "a woven basket"])
    w = [x for x in dict.fromkeys(O) if x != ans][:3]
    return mcq(fig(svg_wrap(34 * shown + 34, 42, s, "a row of coloured squares that repeats")) + "This is %s. The pattern goes on in the same way. What colour is square number %d?" % (what, t), ans, w, "The part that repeats has %d squares. Go on counting in %ds: square number %d is <b>%s</b>." % (n, n, t, ans))


def mirror_beads(r):
    A, B = r.sample(COL[:5], 2); a, b = r.randint(1, 5), r.randint(1, 5); mid = r.random() < .6
    row = [A[1]] * a + [B[1]] * b; L = len(row)
    s = "<path d='M2 24H%d' stroke='#777' stroke-width='2'/>" % (26 * L + (34 if mid else 6))
    s += "".join("<circle cx='%d' cy='24' r='11' fill='%s' stroke='#333' stroke-width='1.6'/>" % (18 + 26 * i, c) for i, c in enumerate(row))
    s += ("<path d='M%d 8l14 16l-14 16l-14 -16z' fill='#b58bd0' stroke='#333' stroke-width='1.8'/>" % (26 * L + 20) if mid else "") + "<path d='M%d 2V46' stroke='#c0392b' stroke-width='2' stroke-dasharray='5 4'/>" % (26 * L + (20 if mid else 6))
    tot = 2 * (a + b) + (1 if mid else 0); k = Kid(r).next(); q = r.randrange(2)
    f = fig(svg_wrap(26 * L + 40, 50, s, "the left half of a necklace"))
    if q: return mcq(f + "%s has threaded the left half of a symmetrical necklace. How many beads will the whole necklace have?" % k["n"] + (" (Count the big bead in the middle as well.)" if mid else ""), tot, [a + b, tot + 1, tot - 1, tot + 2], "%d + %d = %d beads on each side%s: <b>%d</b> beads." % (a, b, a + b, " and 1 in the middle" if mid else "", tot))
    return mcq(f + "%s has threaded the left half of a symmetrical necklace. How many %s beads will the whole necklace have?" % (k["n"], A[0]), 2 * a, [a, 2 * a + 1, 2 * b if b != a else 2 * a + 2, a + b, 2 * a + 3], "The other side is a mirror image, so it also has %d. 2 × %d = <b>%d</b>." % (a, a, 2 * a))


def bad_floor(r):
    """squares in rows: fine, with a gap, or with two tiles overlapping"""
    kind = r.choice(["gap", "over", "ok"]); w, h = r.randint(4, 6), 3; j, i = r.randrange(h), r.randrange(1, w - 1); c = r.choice(COL[:5])[1]; s = ""
    for y in range(h):
        for x in range(w):
            dx = 0
            if kind == "gap" and y == j and x > i: dx = 13
            if kind == "over" and y == j and x > i: dx = -13
            s += cell(4 + 34 * x + dx, 4 + 34 * y, c if (x + y) % 2 else "#fff")
    T = {"gap": "There is a gap", "over": "Two tiles overlap", "ok": "Nothing: the tiles fit"}
    place = r.choice(["temple floor", "kitchen floor", "school veranda", "courtyard", "bathroom wall", "shop floor", "terrace"])
    return mcq(fig(svg_wrap(34 * w + 22, 34 * h + 8, s, "square tiles in rows")) + "Tiles for a %s. What is wrong here?" % place, T[kind], [T[k] for k in T if k != kind] + ["The tiles are not square"], {"gap": "In one row there is an empty space between two tiles: <b>a gap</b>.", "over": "In one row one tile lies on part of the next one: they <b>overlap</b>.", "ok": "Every tile touches the next one. There is no gap and no overlap, so <b>nothing is wrong</b>."}[kind])


def rangoli(r):
    """a quarter of a 4-way symmetrical dot rangoli"""
    n = r.randint(2, 4); D = [(x, y) for x in range(n) for y in range(n)]; m = r.randint(2, min(7, n * n - 1)); on = r.sample(D, m); c = r.choice(COL[:5]); s = ""
    for x in range(2 * n):
        for y in range(2 * n):
            left = x < n and y < n
            s += "<circle cx='%d' cy='%d' r='%s' fill='%s'%s/>" % (16 + 26 * x + (8 if x >= n else 0), 16 + 26 * y + (8 if y >= n else 0), 9 if left and (x, y) in on else 3, c[1] if left and (x, y) in on else "#999", " stroke='#333' stroke-width='1.4'" if left and (x, y) in on else "")
    M = 26 * n + 7; W = 52 * n + 14
    s += "<path d='M%d 0V%dM0 %dH%d' stroke='#c0392b' stroke-width='2' stroke-dasharray='5 4'/>" % (M, W, M, W)
    return mcq(fig(svg_wrap(W, W, s, "a dot rangoli, one quarter is coloured")) + "The rangoli must be symmetrical along <b>both</b> dashed lines. One quarter is ready. How many %s dots will there be in all?" % c[0], 4 * m, [m, 2 * m, 4 * m + 4, 3 * m, 4 * m - 2], "Each quarter gets the same number of dots: %d + %d + %d + %d = <b>%d</b>." % (m, m, m, m, 4 * m))


def fair_thing(r):
    """things from the fair and their fold lines"""
    from math import cos, sin, pi
    O = " stroke='#333' stroke-width='2'"
    P = lambda pts, c: "<polygon points='%s' fill='%s'%s/>" % (" ".join("%.1f,%.1f" % p for p in pts), c, O)
    pet = lambda n, c: "".join("<ellipse cx='60' cy='28' rx='%d' ry='24' fill='%s'%s transform='rotate(%g 60 60)'/>" % (15 if n < 6 else 11, c, O, 360 / n * k) for k in range(n)) + "<circle cx='60' cy='60' r='9' fill='#f2c230'%s/>" % O
    sq = lambda c: "<rect x='8' y='8' width='104' height='104' fill='#fff'%s/>" % O + c
    T = [("patang (paper kite)", 1, P([(60, 6), (108, 54), (60, 110), (12, 54)], "#ee8b2d") + "<path d='M60 6V110M12 54Q60 20 108 54' fill='none'%s/>" % O + P([(60, 98), (74, 116), (46, 116)], "#3b7dc4"), "Fold it down the middle, from the top corner to the tail."),
         ("floor tile with a flower of 4 petals", 4, sq("<g transform='translate(9 9) scale(.85)'>" + pet(4, "#d9534f") + "</g>"), "Side to side, top to bottom, and two from corner to corner."), ("rangoli flower with 6 petals", 6, pet(6, "#b58bd0"), "Three lines go through the petals and three go between them."),
         ("rangoli flower with 5 petals", 5, pet(5, "#ee8b2d"), "One line for each petal: through the petal and out between the two opposite ones."), ("mango shape on a saree", 0, "<path d='M66 112C20 108 14 60 40 38C58 22 84 20 92 8C108 36 104 58 98 78C92 100 82 112 66 112Z' fill='#3a9a5b'%s/>" % O, "The tip bends to one side, so no fold makes the two halves meet."),
         ("durrie (a small rug) with 3 stripes", 2, "<rect x='6' y='24' width='108' height='72' fill='#d9534f'%s/>" % O + "".join("<rect x='%d' y='24' width='10' height='72' fill='#f2c230'%s/>" % (x, O) for x in (25, 55, 85)), "Side to side, and top to bottom. Corner to corner does not work."),
         ("bangle", "too many to count", "<circle cx='60' cy='60' r='50' fill='#f2c230'%s/><circle cx='60' cy='60' r='38' fill='#fff'%s/>" % (O, O), "Every line through the centre is a fold line."),
         ("toran flag", 3, P([(60 + 56 * sin(2 * pi * k / 3), 52 - 56 * cos(2 * pi * k / 3) + 14) for k in range(3)], "#3b7dc4"), "All three sides are equal, so there is one line from each corner."),
         ("clay pot", 1, "<path d='M40 14H80V26H74C100 34 112 56 108 76C104 98 84 110 60 110C36 110 16 98 12 76C8 56 20 34 46 26H40Z' fill='#c4703a'%s/>" % O, "Fold it down the middle, from the mouth to the bottom."),
         ("wall hanging with 4 squares, two red and two white", 2, "".join("<rect x='%d' y='%d' width='52' height='52' fill='%s'%s/>" % (8 + 52 * i, 8 + 52 * j, "#d9534f" if i == j else "#fff", O) for i in (0, 1) for j in (0, 1)), "Only the two lines from corner to corner work, because the colours must match too.")]
    n, a, s, e = r.choice(T)
    return mcq(fig(svg_wrap(120, 120, s, "a picture of a %s" % n.split(" (")[0])) + "How many fold lines does this %s have?" % n, a, [x for x in ((1, 2, 4) if a == "too many to count" else (a + 1, a - 1 if a > 1 else a + 2, a * 2 if a > 2 else a + 3)) if x != a], e + (" So the answer is <b>%s</b>." % a))


for _f in (fair_thing, m_cm, span, closest, tool, party, order, floor_hidden, border, mirror_beads, bad_floor, rangoli): named(_f, _f.__name__)
