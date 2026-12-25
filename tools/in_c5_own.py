# -*- coding: utf-8 -*-
"""Own question makers for Class 5 of NCERT Maths Mela: turns and angles (Ch. 3), far and near (5), shapes and patterns (7), weight and capacity (8),
symmetrical designs (10), racing seconds (12), animal jumps (13), maps (14), and number play for We the Travellers II (4)."""
from math import cos, sin, pi, gcd
from ws_common import svg_wrap, text, fig
from in_prim import mcq, Kid

INK = "stroke='#333' stroke-width='2.2' stroke-linejoin='round' stroke-linecap='round'"
COL = [("red", "#d9534f"), ("yellow", "#f2c230"), ("green", "#3a9a5b"), ("blue", "#3b7dc4"), ("orange", "#ee8b2d")]
ABCD = ["A", "B", "C", "D"]
c_ = "{:,}".format


def pol(cx, cy, r, d):
    return cx + r * sin(pi * d / 180), cy - r * cos(pi * d / 180)


def poly(pts, c, w=2.2):
    return "<path d='M%sZ' fill='%s' stroke='#333' stroke-width='%s' stroke-linejoin='round'/>" % ("L".join("%.1f %.1f" % p for p in pts), c, w)


# ------------------------------------------------------------ Chapter 3: turns
def ang(cx, cy, R, s, d, col="#d98a1f"):
    a, b, m, n = pol(cx, cy, R, s), pol(cx, cy, R, s + d), pol(cx, cy, R * .42, s), pol(cx, cy, R * .42, s + d)
    return ("<path d='M%.1f %.1fA%.1f %.1f 0 %d 1 %.1f %.1f' fill='none' stroke='%s' stroke-width='4'/>" % (*m, R * .42, R * .42, d > 180, *n, col)
            + "<path d='M%.1f %.1fL%d %dL%.1f %.1f' fill='none' stroke='#006633' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/><circle cx='%d' cy='%d' r='4' fill='#333'/>" % (*a, cx, cy, *b, cx, cy))


def turn_name(r):
    k = r.choice(["acute", "acute", "obtuse", "obtuse", "right", "straight"])
    d = {"acute": r.randrange(20, 76, 5), "obtuse": r.randrange(105, 166, 5), "right": 90, "straight": 180}[k]; s = r.randrange(0, 360, 15)
    T = {"acute": "an acute angle", "obtuse": "an obtuse angle", "right": "a right angle", "straight": "a straight angle"}
    e = {"acute": "It is less than a quarter turn: <b>an acute angle</b>.", "obtuse": "It is more than a quarter turn, but less than half a turn: <b>an obtuse angle</b>.", "right": "It is exactly a quarter turn, like the corner of a page: <b>a right angle</b>.", "straight": "It is half a turn, both arms make one straight line: <b>a straight angle</b>."}[k]
    q = r.choice(["The marked angle shows how far one arm has turned. What kind of angle is it?", "Hold the corner of a page against this angle. What kind of angle is it?", "What do we call this angle?", "One stick stays, the other one turns. What kind of angle do they make?", "Which name fits the marked angle?"])
    return mcq(fig(svg_wrap(160, 160, ang(80, 80, 68, s, d), "an angle")) + q, T[k], [T[x] for x in T if x != k], e)


def turn_which(r):
    w = r.choice(["big", "small", "right", "obtuse", "acute"]); s = [r.randrange(0, 360, 15) for _ in range(4)]
    D = {"big": lambda: r.sample(range(30, 171, 20), 4), "small": lambda: r.sample(range(30, 171, 20), 4), "right": lambda: [90] + r.sample([40, 55, 65, 115, 125, 140, 155], 3), "obtuse": lambda: [r.choice([110, 125, 140, 155])] + r.sample([30, 45, 60, 70, 90], 3), "acute": lambda: [r.choice([30, 45, 60, 70])] + r.sample([90, 110, 125, 140, 155], 3)}[w]()
    r.shuffle(D); a = {"big": max(D), "small": min(D), "right": 90}.get(w) or [x for x in D if (x > 90 if w == "obtuse" else x < 90)][0]; i = D.index(a)
    R = [r.choice([38, 50, 58]) for _ in D]
    S = "".join(ang(66 + 132 * k, 66, R[k], s[k], D[k]) + text(66 + 132 * k, 148, ABCD[k], 20) for k in range(4))
    q = {"big": "Which angle shows the greatest turn? Do not be fooled by the length of the arms.", "small": "Which angle shows the smallest turn? Do not be fooled by the length of the arms.", "right": "Which angle is a right angle?", "obtuse": "Which angle is obtuse?", "acute": "Which angle is acute?"}[w]
    e = {"big": "Only the opening counts, not the length of the arms. <b>%s</b> opens the most." % ABCD[i], "small": "Only the opening counts, not the length of the arms. <b>%s</b> opens the least." % ABCD[i], "right": "<b>%s</b> is exactly a quarter turn." % ABCD[i], "obtuse": "<b>%s</b> is more than a quarter turn." % ABCD[i], "acute": "<b>%s</b> is less than a quarter turn." % ABCD[i]}[w]
    return dict(q=fig(svg_wrap(528, 156, S, "four angles, A to D")) + q, c=list(ABCD), a=i, e=e)


def clock_turn(r):
    k = r.randrange(4)
    if k == 0:
        h = r.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]); d = min(h, 12 - h) * 30
        s = "<circle cx='75' cy='75' r='68' fill='#fffdf5' %s/>" % INK + "".join(text(pol(75, 75, 56, 30 * i)[0], pol(75, 75, 56, 30 * i)[1] + 5, str(i), 13) for i in range(1, 13)) + "<path d='M75 75L%.1f %.1f' stroke='#c0392b' stroke-width='6' stroke-linecap='round'/><path d='M75 75V24' stroke='#333' stroke-width='4' stroke-linecap='round'/>" % pol(75, 75, 34, 30 * h)
        a = "acute" if d < 90 else "a right angle" if d == 90 else "a straight angle" if d == 180 else "obtuse"
        return mcq(fig(svg_wrap(150, 150, s, "a clock")) + "It is %d o’clock. What kind of angle do the hands make (the smaller one)?" % h, a, [x for x in ("acute", "a right angle", "obtuse", "a straight angle") if x != a], "From one number to the next is 30°. Between the hands there are %d such steps, %d°: <b>%s</b>." % (d // 30, d, a))
    if k == 1:
        s, n = r.choice([12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), r.choice([3, 6, 9]); t = (s + n - 1) % 12 + 1
        A = {3: "a quarter turn", 6: "half a turn", 9: "three quarters of a turn", 12: "a full turn"}
        return mcq("The minute hand moves from %d forward to %d. How far does it turn?" % (s, t), A[n], [A[x] for x in A if x != n], "It passes %d of the 12 numbers: <b>%s</b>." % (n, A[n]))
    if k == 2:
        m = r.choice([5, 10, 15, 20, 30, 45, 60]); d = 6 * m
        return mcq("How many degrees does the minute hand turn in %d minutes? (A full turn is 360°.)" % m, "%d°" % d, ["%d°" % x for x in (m, d // 2 if d != 2 * m else d + 15, d + 30, 360 - d if d not in (180, 360) else 270)], "In 5 minutes it turns 360° ÷ 12 = 30°. %d × 30° = <b>%d°</b>." % (m // 5, d))
    h = r.choice([1, 2, 3, 4, 5, 6]); d = 30 * h
    return mcq("How many degrees does the hour hand turn in %d hour%s?" % (h, "" if h == 1 else "s"), "%d°" % d, ["%d°" % x for x in (360 * h, 6 * h, d + 30, 15 * h)], "In 12 hours it makes a full turn of 360°, so 30° in one hour. %d × 30° = <b>%d°</b>." % (h, d))


def wheel(r):
    n = r.choice([4, 6, 8, 10, 12]); m = r.randint(1, n - 1); w = r.choice(["giant wheel at the mela", "charkha (spinning wheel)", "bullock-cart wheel", "merry-go-round"]); P = {"giant wheel at the mela": "cabins", "charkha (spinning wheel)": "spokes", "bullock-cart wheel": "spokes", "merry-go-round": "horses"}[w]
    a = "%d°" % (360 // n * m)
    if r.random() < .5 or 2 * m == n:
        g = gcd(m, n); f = lambda x, y: "%d/%d of a turn" % (x // gcd(x, y), y // gcd(x, y)) if x % y else "a full turn"
        F = lambda x, y: ("<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span> of a turn" % (x // gcd(x, y), y // gcd(x, y)))
        W = [F(x, n) for x in range(1, n) if x != m]; r.shuffle(W)
        return mcq("A %s has %d %s at equal distances. It moves on by %d of them. What part of a full turn is that?" % (w, n, P, m), F(m, n), W + [F(m, n + m)] + [F(1, n + 1)], "%d out of %d equal steps: <b>%s</b>." % (m, n, F(m, n)))
    return mcq("A %s has %d %s at equal distances. It moves on by %d of them. How many degrees does it turn?" % (w, n, P, m), a, ["%d°" % x for x in (360 // n * (n - m), 360 // n * (m + 1), 360 // n * m // 2, 10 * n * m)], "One step is 360° ÷ %d = %d°. %d × %d° = <b>%s</b>." % (n, 360 // n, m, 360 // n, a))


DIR4 = ["north", "east", "south", "west"]
DIR8 = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"]


def face(r):
    K = Kid(r).next(); i = r.randrange(4); n = r.choice([1, 1, 2, 3]); cw = r.random() < .5; j = (i + (n if cw else -n)) % 4
    T = {1: "a quarter turn", 2: "half a turn", 3: "three quarters of a turn"}[n]
    w = "clockwise" if cw else "anticlockwise"
    if r.random() < .5:
        return mcq("%s faces %s and makes %s %s. Which way does %s face now?" % (K["n"], DIR4[i], T, w, K["he"]), DIR4[j], [d for d in DIR4 if d != DIR4[j]], "%s, one quarter at a time: %s. Now it is <b>%s</b>." % (w.capitalize(), " → ".join(DIR4[(i + (k if cw else -k)) % 4] for k in range(n + 1)), DIR4[j]))
    if n == 2: raise AssertionError
    return mcq("%s faces %s and then turns %s until %s faces %s. How far did %s turn?" % (K["n"], DIR4[i], w, K["he"], DIR4[j], K["he"]), T, [x for x in ("a quarter turn", "half a turn", "three quarters of a turn", "a full turn") if x != T], "%s: that is <b>%s</b>." % (" → ".join(DIR4[(i + (k if cw else -k)) % 4] for k in range(n + 1)), T))


def turn_fact(r):
    T = [("How many right angles fit into a full turn?", "4", ["2", "3", "6"], "4 × 90° = 360°: <b>4</b>."), ("How many right angles make a straight angle?", "2", ["1", "3", "4"], "90° + 90° = 180°: <b>2</b>."), ("Two acute angles of 40° and 60° are put side by side. What kind of angle do they make together?", "obtuse", ["acute", "a right angle", "a straight angle"], "40° + 60° = 100°, more than 90°: <b>obtuse</b>."),
         ("You fold a sheet of paper once and then again, so that the fold lies on the fold. Which angle does the corner have?", "a right angle", ["an acute angle", "an obtuse angle", "a straight angle"], "Half a turn is folded in half: <b>a right angle</b>."), ("A right angle is cut into two equal parts. How big is each part?", "45°", ["30°", "60°", "90°"], "90° ÷ 2 = <b>45°</b>."),
         ("Scissors open wider. What happens to the angle between the blades?", "It becomes greater", ["It becomes smaller", "It stays the same", "The blades get longer"], "The angle measures the turn. A wider opening is a bigger turn, so <b>it becomes greater</b>."),
         ("Tara draws the arms of an angle twice as long. What happens to the angle?", "It stays the same", ["It doubles", "It becomes half", "It becomes a right angle"], "Only the opening counts: <b>it stays the same</b>."), ("How many degrees are there in a full turn?", "360°", ["100°", "180°", "90°"], "4 right angles, 4 × 90° = <b>360°</b>."), ("How many degrees are there in three quarter turns?", "270°", ["180°", "90°", "300°"], "3 × 90° = <b>270°</b>."),
         ("A door is closed. You open it until it touches the wall behind it. The wall is one straight line. How far did the door turn?", "half a turn", ["a quarter turn", "a full turn", "three quarters of a turn"], "From one side of the line to the other: <b>half a turn</b>."), ("Which letter has a right angle?", "L", ["O", "V", "S"], "The two strokes of <b>L</b> meet like the corner of a page."), ("Which letter is made of acute angles only?", "Z", ["L", "T", "H"], "Both corners of <b>Z</b> are sharper than the corner of a page."),
         ("A regulator of a fan goes from 0 to 5 in equal steps, 45° each. How far does it turn from 0 to 2?", "90°", ["45°", "135°", "60°"], "2 × 45° = <b>90°</b>, a right angle."), ("You turn a tap a quarter turn, and then a quarter turn again the same way. How much is that?", "half a turn", ["a full turn", "a quarter turn", "no turn"], "Two quarters make <b>half a turn</b>."), ("The arms of a namaste, palm on palm, open until the hands lie flat side by side. What is the angle now?", "a straight angle", ["a right angle", "an acute angle", "a full turn"], "The hands make one straight line: <b>a straight angle</b>."),
         ("A pizza-shaped chart is cut into 6 equal parts. What is the angle at the centre of one part?", "60°", ["45°", "30°", "90°"], "360° ÷ 6 = <b>60°</b>."), ("Which of these angles is obtuse?", "120°", ["90°", "60°", "180°"], "Obtuse angles lie between 90° and 180°: <b>120°</b>."), ("Which of these angles is acute?", "75°", ["90°", "105°", "180°"], "Acute angles are less than 90°: <b>75°</b>."), ("Which list goes from the smallest angle to the greatest?", "acute, right, obtuse, straight", ["right, acute, obtuse, straight", "obtuse, right, acute, straight", "acute, obtuse, right, straight"], "Less than 90°, 90°, more than 90°, 180°: <b>acute, right, obtuse, straight</b>.")]
    return mcq(*r.choice(T))


def turn_add(r):
    k = r.randrange(3)
    if k == 0:
        a, b = r.randrange(20, 80, 5), r.randrange(20, 80, 5); s = a + b; T = lambda x: "acute" if x < 90 else "a right angle" if x == 90 else "obtuse"
        return mcq("A folding fan opens %d°, and then another %d°. What kind of angle is it now?" % (a, b), T(s), [x for x in ("acute", "a right angle", "obtuse", "a straight angle") if x != T(s)], "%d° + %d° = %d°: <b>%s</b>." % (a, b, s, T(s)))
    if k == 1:
        a = r.randrange(15, 80, 5); w = r.choice(["gate", "classroom door", "window", "cupboard door", "laptop lid"])
        return mcq("A %s is open %d°. How many degrees more until it is open a right angle?" % (w, a), "%d°" % (90 - a), ["%d°" % x for x in (180 - a, 100 - a, 90 - a + 5, 90 + a)], "90° − %d° = <b>%d°</b>." % (a, 90 - a))
    a = r.randrange(100, 176, 5)
    return mcq("An angle measures %d°. How much greater than a right angle is it?" % a, "%d°" % (a - 90), ["%d°" % x for x in (180 - a, a - 100 or 25, a - 90 + 10, a - 80 + 25)], "%d° − 90° = <b>%d°</b>, so it is obtuse." % (a, a - 90))


# ------------------------------------------------------------ Chapter 5: length
def km_(v):
    k, m = divmod(v, 1000)
    return "%d m" % m if not k else "%d km" % k if not m else "%d km %d m" % (k, m)


def conv5(r):
    k = r.choice([0, 0, 1, 1, 2, 2, 3, 4]); a = r.randint(2, 19)
    if k == 0:
        b = r.choice([5, 40, 75, 80, 90, 250, 350, 500, 600, 750, 905]); v = 1000 * a + b
        return mcq("%d km %d m = ☐ m" % (a, b), c_(v) + " m", [c_(x) + " m" for x in (100 * a + b, 1000 * a + 10 * b if b < 100 else v + 1000, 10000 * a + b, v - 100)], "%d km = %s m. %s + %d = <b>%s m</b>." % (a, c_(1000 * a), c_(1000 * a), b, c_(v)))
    if k == 1:
        b = r.choice([5, 40, 75, 80, 90, 250, 350, 500, 600, 750, 905]); v = 1000 * a + b
        return mcq("%s m = ☐ km ☐ m" % c_(v), km_(v), [km_(x) for x in (1000 * a + (b * 10 if b < 100 else b // 10), v + 1000, v - 1000, v + 9)], "%s m = %s m + %d m = <b>%s</b>." % (c_(v), c_(1000 * a), b, km_(v)))
    if k == 2:
        b = r.choice([r.randint(1, 9), r.randint(10, 99)]); v = 100 * a + b
        return mcq("%d m %d cm = ☐ cm" % (a, b), c_(v) + " cm", [c_(x) + " cm" for x in (10 * a + b, 1000 * a + b, v + 100, 100 * a + 10 * b if b < 10 else v - 10)], "%d m = %s cm. %s + %d = <b>%s cm</b>." % (a, c_(100 * a), c_(100 * a), b, c_(v)))
    if k == 3:
        b = r.randint(1, 9); v = 10 * a + b
        return mcq("%d mm = ☐ cm ☐ mm" % v, "%d cm %d mm" % (a, b), ["%d cm %d mm" % x for x in ((b, a), (a + 1, b), (a, b + 1 if b < 9 else 1), (a - 1, b))], "10 mm = 1 cm. %d mm = %d mm + %d mm = <b>%d cm %d mm</b>." % (v, 10 * a, b, a, b))
    n, d, t = r.choice([(1, 2, "Half"), (1, 4, "A quarter"), (3, 4, "Three quarters")]); u = r.choice([("a kilometre", 1000, "m"), ("a metre", 100, "cm"), ("2 kilometres", 2000, "m"), ("4 metres", 400, "cm"), ("8 kilometres", 8000, "m"), ("6 kilometres", 6000, "m"), ("12 kilometres", 12000, "m")]); v = u[1] * n // d
    return mcq("%s of %s is how many %s?" % (t, u[0], {"m": "metres", "cm": "centimetres"}[u[2]]), c_(v) + " " + u[2], [c_(x) + " " + u[2] for x in (u[1] // d if n == 3 else v + u[1] // 4, u[1] - v if u[1] - v != v else v + u[1] // 8, v // 10, u[1])], "%s %s ÷ %d = %s%s. So it is <b>%s %s</b>." % (c_(u[1]), u[2], d, c_(u[1] // d), "" if n == 1 else ", and 3 of these are %s" % c_(v), c_(v), u[2]))


def feet(r):
    k = r.randrange(5); K = Kid(r).next(); ft = lambda v: "%d feet %d inches" % divmod(v, 12) if v % 12 else "%d feet" % (v // 12)
    if k in (0, 1):
        f, i = r.randint(2, 9), r.randint(1, 11); v = 12 * f + i; w = r.choice(["A shelf", "A cricket fan’s banner", "A saree box", "A cot", "A carpet", "A ladder", "A table", "A kite string"])
        if k == 0: return mcq("%s is %d feet %d inch%s long. How many inches is that? (1 foot = 12 inches)" % (w, f, i, "" if i == 1 else "es"), "%d inches" % v, ["%d inches" % x for x in (10 * f + i, 100 * f + i, v + 12, f + i)], "%d × 12 = %d, and %d more: <b>%d inches</b>." % (f, 12 * f, i, v))
        return mcq("%s is %d inches long. Write this in feet and inches. (1 foot = 12 inches)" % (w, v), ft(v).replace(" 1 inches", " 1 inch"), [ft(x).replace(" 1 inches", " 1 inch") for x in (v + 12, v - 12, v + 2, v - 1) if x > 12], "%d ÷ 12 gives %d and %d is left: <b>%s</b>." % (v, f, i, ft(v).replace(" 1 inches", " 1 inch")))
    if k == 2:
        a, b = r.randint(50, 70), r.randint(2, 9)
        return mcq("%s is %s tall. Papa is %d inches taller. How tall is Papa?" % (K["n"], ft(a).replace(" 1 inches", " 1 inch"), b), ft(a + b).replace(" 1 inches", " 1 inch"), [ft(x).replace(" 1 inches", " 1 inch") for x in (a - b, a + b + 12, a + b - 2, a + b + 1)], "%d inches + %d inches = %d inches = <b>%s</b>." % (a, b, a + b, ft(a + b).replace(" 1 inches", " 1 inch")))
    if k == 3:
        n = r.randint(2, 12)
        return mcq("An inch is about 2 and a half centimetres. About how long is a ribbon of %d inches?" % (2 * n), "%d cm" % (5 * n), ["%d cm" % x for x in (4 * n, 2 * n, 10 * n, 5 * n + 5)], "Two inches are about 5 cm. %d × 5 cm = <b>%d cm</b>." % (n, 5 * n))
    n = r.randint(2, 15)
    return mcq("A foot is about 30 cm, the length of a long ruler. About how long is a plank of %d feet?" % n, "%d cm" % (30 * n), ["%s cm" % c_(x) for x in (12 * n, 30 + n, 100 * n, 30 * n + 30)], "%d × 30 cm = <b>%d cm</b>." % (n, 30 * n))


def cmp5(r):
    k = r.randrange(3)
    if k == 0:
        L = r.sample(range(1100, 5000, 50), 4); T = [km_(v) if i % 2 else c_(v) + " m" for i, v in enumerate(L)]; big = r.random() < .5; o = sorted(range(4), key=lambda i: L[i], reverse=big); a = ", ".join(T[i] for i in o)
        W = [o[::-1], [o[1], o[0], o[2], o[3]], [o[0], o[1], o[3], o[2]]]
        return mcq("Put these %s in order, %s first: %s." % (r.choice(["distances", "cycle rides", "walks", "roads"]), "longest" if big else "shortest", "; ".join(T)), a.replace(", ", "; "), ["; ".join(T[i] for i in w) for w in W], "In metres: %s. In order: <b>%s</b>." % ("; ".join(c_(v) for v in L), a.replace(", ", "; ")))
    a, b = r.randint(2, 9), r.choice([5, 8, 40, 50, 60, 70, 80, 90]); big, small, nb, ns = r.choice([(1000, 1, "km", "m"), (100, 1, "m", "cm")]); x = a * big + b; y = a * big + r.choice([10 * b, 10 * b, b + 5, max(b - 4, 1)]) if b < 10 or big == 1000 else x + r.choice([-7, 9, 25])
    if y == x: raise AssertionError
    A, B = "%d %s %d %s" % (a, nb, b, ns), "%s %s" % (c_(y), ns); c = A if x > y else B; P = [A, B]; r.shuffle(P); K = Kid(r); p, q = K.next(), K.next()
    if k == 1: return mcq("Which is longer, %s or %s?" % tuple(P), c, [A if c == B else B, "They are equal", "They cannot be compared"], "%s = %s %s, and the other is %s %s. So <b>%s</b> is longer." % (A, c_(x), ns, c_(y), ns, c))
    d = abs(x - y); u = "%s %s" % (c_(d), ns)
    return mcq("%s %s %s, %s %s %s. What is the difference?" % (p["n"], "walks" if nb == "km" else "throws a ball", A, q["n"], "walks" if nb == "km" else "throws it", B), u, ["%s %s" % (c_(z), ns) for z in (d + 10, d + 100, abs(10 * b - d) + 5, d + 5)], "%s = %s %s. The difference between %s and %s is <b>%s</b>." % (A, c_(x), ns, c_(x), c_(y), u))


TRIPS = [("Mumbai", "Pune", 150), ("Chennai", "Puducherry", 150), ("Delhi", "Jaipur", 280), ("Kolkata", "Digha", 185), ("Bengaluru", "Mysuru", 145), ("Lucknow", "Kanpur", 90), ("Ahmedabad", "Vadodara", 110), ("Hyderabad", "Warangal", 145), ("Delhi", "Agra", 230), ("Guwahati", "Shillong", 100), ("Patna", "Gaya", 105), ("Bhopal", "Indore", 195)]


def trip5(r):
    K = Kid(r).next(); k = r.randrange(6)
    if k == 0:
        a, b = r.randrange(1150, 6000, 50), r.randrange(250, 3500, 50); v = a + b
        return mcq("%s cycles %s to the market and then %s to the river. How far is that in all?" % (K["n"], km_(a), km_(b)), km_(v), [km_(x) for x in (v + 1000, v - 100, abs(a - b) + 50, v + 50)], "%s m + %s m = %s m = <b>%s</b>." % (c_(a), c_(b), c_(v), km_(v)))
    if k == 1:
        a, b, D = r.choice(TRIPS); g = r.randint(20, D - 15)
        return mcq("The road from %s to %s is about %d km long. The bus has gone %d km. How far is left?" % (a, b, D, g), "%d km" % (D - g), ["%d km" % x for x in (D + g, D - g + 10, D - g - 5, g)], "%d − %d = <b>%d km</b>." % (D, g, D - g))
    if k == 2:
        l, n = r.choice([150, 200, 250, 400, 350]), r.randint(4, 15); v = l * n
        return mcq("Once round the pond is %d m. %s walks round it %d times. How far is that?" % (l, K["n"], n), km_(v), [km_(x) for x in (v + l, v - l, v * 10, l + n)], "%d × %d m = %s m = <b>%s</b>." % (n, l, c_(v), km_(v)))
    if k == 3:
        s = r.choice([50, 60, 75, 80]); n = r.randint(5, 30); v = s * n
        return mcq("%s takes %d steps, and each step is %d cm long. How far does %s walk?" % (K["n"], n, s, K["he"]), "%d m %d cm" % divmod(v, 100) if v % 100 else "%d m" % (v // 100), ["%d m %d cm" % divmod(x, 100) if x % 100 else "%d m" % (x // 100) for x in (v + s, v - s, v * 10, v + 100)], "%d × %d cm = %s cm = <b>%s</b>." % (n, s, c_(v), "%d m %d cm" % divmod(v, 100) if v % 100 else "%d m" % (v // 100)))
    if k == 4:
        L = r.choice([1, 2, 3]) * 1000; g = r.choice([50, 100, 200, 250]); n = L // g + 1
        return mcq("Street lamps stand along one side of a road of %d km, one every %d m. There is a lamp at both ends. How many lamps are there?" % (L // 1000, g), n, [n - 1, n + 1, L // g * 2, L // (g * 10) + 1], "%s ÷ %d = %d gaps. With a lamp at both ends that is one more: <b>%d</b>." % (c_(L), g, n - 1, n))
    a = r.randrange(300, 950, 50); n = r.choice([5, 6])
    return mcq("School is %d m away. How far does %s walk to school and back in one week of %d school days?" % (a, K["n"], n), km_(2 * a * n), [km_(x) for x in (a * n, 2 * a * (n + 1), 2 * a * (n - 1), 2 * a * n + 100)], "There and back is %s m a day. %d × %s m = %s m = <b>%s</b>." % (c_(2 * a), n, c_(2 * a), c_(2 * a * n), km_(2 * a * n)))


# ------------------------------------------------------------ Chapter 7: shapes that fit, tangram, weaving
def fit(r):
    n, na = r.choice([(3, "triangles"), (4, "squares"), (6, "hexagons")]); m = {3: 6, 4: 4, 6: 3}[n]; c = r.choice(COL)[1]; k = r.randrange(3); S = ""
    R = 46
    show = m if k != 1 else r.randint(1, m - 1)
    for i in range(show):
        t = 360 / m * i
        if n == 3: P = [(80, 80), pol(80, 80, R * 1.4, t), pol(80, 80, R * 1.4, t + 60)]
        elif n == 4: P = [(80, 80), pol(80, 80, R, t), pol(80, 80, R * 1.414, t + 45), pol(80, 80, R, t + 90)]
        else:
            s = 34; o = pol(80, 80, s, t + 60); P = [pol(o[0], o[1], s, t + 240 + 60 * j) for j in range(6)]
        S += poly(P, c if i % 2 else "#fff7e0")
    S += "<circle cx='80' cy='80' r='5' fill='#c0392b'/>"; f = fig(svg_wrap(160, 160, S, "tiles that meet at a point"))
    if k == 0: return mcq(f + "%s cover a %s without gaps. How many meet at the red point?" % ({3: "Triangles with equal sides", 4: "Squares", 6: "Regular hexagons"}[n], r.choice(["floor", "wall", "table top", "courtyard"])), m, [x for x in (3, 4, 5, 6, 8) if x != m], "Count round the point: <b>%d</b>." % m)
    if k == 1: return mcq(f + "Tiles are laid round the red point until there is no gap. How many more tiles like these are needed?", m - show, [x for x in (1, 2, 3, 4, 5, 6) if x != m - show][:4], "%d of these tiles fill the whole turn. %d − %d = <b>%d</b>." % (m, m, show, m - show))
    return mcq(f + "What is the angle of one %s at the red point? (A full turn is 360°.)" % na[:-1], "%d°" % (360 // m), ["%d°" % x for x in (60, 90, 120, 45, 72) if x != 360 // m], "%d equal angles fill 360°: 360° ÷ %d = <b>%d°</b>." % (m, m, 360 // m))


def fit_fact(r):
    T = [("Which of these shapes cannot cover a floor on its own without gaps?", "circles", ["squares", "rectangles", "triangles"], "Between <b>circles</b> there are always small gaps."), ("Which regular shape leaves gaps when you use only that one tile?", "regular pentagon", ["square", "regular hexagon", "triangle with 3 equal sides"], "Three pentagons leave a gap and a fourth one does not fit: <b>regular pentagon</b>."), ("Why do bees build cells with six sides?", "The cells fit together without gaps", ["Six is a lucky number", "Bees cannot draw squares", "Hexagons are the smallest shape"], "Hexagons tile without gaps, so no wax and no room is wasted: <b>the cells fit together without gaps</b>."),
         ("What must a tiling not have?", "gaps or overlaps", ["straight lines", "more than one colour", "more than one shape"], "A tiling covers everything exactly once: no <b>gaps or overlaps</b>."), ("Two equal right-angled triangles are put together along the longest side. Which shape can you get?", "a rectangle", ["a circle", "a hexagon", "a pentagon"], "They are the two halves of <b>a rectangle</b>."), ("Octagons with equal sides leave small gaps. Which tile fills them?", "a square", ["a pentagon", "a circle", "a hexagon"], "Four octagons leave the room for <b>a square</b>: you see it on many old floors."),
         ("A brick wall is a tiling. Which shape is used?", "rectangles", ["triangles", "hexagons", "circles"], "The front of a brick is a rectangle: <b>rectangles</b>."), ("Does every kind of triangle tile a floor?", "Yes, two of them make a parallelogram", ["No, only triangles with equal sides", "No, only right-angled ones", "No, there are always gaps"], "Turn a copy by half a turn and put it alongside. <b>Yes, two of them make a parallelogram</b>, and parallelograms fit in rows.")]
    return mcq(*r.choice(T))


def tangram_svg(hi=None):
    s = 40; Q = {"big triangle 1": [(0, 0), (4, 0), (2, 2)], "big triangle 2": [(0, 0), (0, 4), (2, 2)], "middle triangle": [(4, 4), (2, 4), (4, 2)], "small triangle 1": [(4, 0), (4, 2), (3, 1)], "small triangle 2": [(1, 3), (2, 2), (3, 3)], "square": [(2, 2), (3, 1), (4, 2), (3, 3)], "parallelogram": [(0, 4), (1, 3), (3, 3), (2, 4)]}
    C = ["#f4cf8c", "#cfe8d8", "#c7d8f0", "#f1b9b3", "#f1b9b3", "#fff3b8", "#dcc9ea"]
    return fig(svg_wrap(176, 176, "".join(poly([(8 + s * x, 8 + s * y) for x, y in p], "#c0392b" if n == hi else c) for (n, p), c in zip(Q.items(), C)), "a tangram square cut into 7 pieces"))


def tangram(r):
    U = {"big triangle": 4, "middle triangle": 2, "small triangle": 1, "square": 2, "parallelogram": 2}; k = r.randrange(5)
    if k == 0:
        a = r.choice([x for x in U if x != "small triangle"]); hi = a + " 1" if "big" in a else a
        return mcq(tangram_svg(hi) + "How many of the smallest triangles cover the red %s exactly?" % ("piece"), U[a], [x for x in (1, 2, 3, 4, 6) if x != U[a]], "Lay the small triangle on it again and again: <b>%d</b>." % U[a])
    if k == 1:
        a = r.choice(list(U)); hi = a + " 1" if a in ("big triangle", "small triangle") else a; n = 16 // U[a]; F = "<span class='fr'><span class='fn'>1</span><span class='fd'>%d</span></span>"
        return mcq(tangram_svg(hi) + "What part of the whole square is the red piece?", F % n, [F % x for x in (2, 4, 7, 8, 16) if x != n], "The whole square holds 16 smallest triangles, the red piece holds %d: <b>%s</b>." % (U[a], F % n))
    if k == 2:
        A = r.sample([("big triangle", 2), ("middle triangle", 1), ("small triangle", 2), ("square", 1), ("parallelogram", 1)], 3); v = sum(U[a] for a, _ in A)
        return mcq(tangram_svg() + "You join a %s, a %s and a %s. How many of the smallest triangles have the same area?" % tuple(a for a, _ in A), v, [v + 1, v - 1, 3, 16 - v, v + 2], "%s = <b>%d</b>." % (" + ".join(str(U[a]) for a, _ in A), v))
    if k == 3:
        a, b = r.sample(list(U), 2)
        t = "They have the same area" if U[a] == U[b] else "The %s is larger" % (a if U[a] > U[b] else b)
        return mcq(tangram_svg() + "Compare the %s and the %s. Which is true?" % (a, b), t, [x for x in ("They have the same area", "The %s is larger" % a, "The %s is larger" % b, "Shapes with different names cannot be compared") if x != t], "Measured in smallest triangles they are %d and %d: <b>%s</b>." % (U[a], U[b], t[0].lower() + t[1:]))
    T = [("How many pieces does a tangram have?", "7", ["5", "6", "8"], "5 triangles, 1 square and 1 parallelogram: <b>7</b>."), ("How many of the tangram pieces are triangles?", "5", ["3", "4", "7"], "2 big, 1 middle and 2 small ones: <b>5</b>."), ("You build a cat from all 7 tangram pieces. How does its area compare with the square?", "It is the same", ["The cat is larger", "The cat is smaller", "It depends on the tail"], "The same pieces cover the same area: <b>it is the same</b>."), ("Which two tangram pieces make the square piece when put together?", "the two small triangles", ["the two big triangles", "a big and a small triangle", "the parallelogram and a triangle"], "Each covers half of it: <b>the two small triangles</b>.")]
    q, a, w, e = r.choice(T); return mcq(tangram_svg() + q, a, w, e)


def weave(r):
    """a mat woven with two colours: the pattern shifts by one from row to row"""
    A, B = r.sample(COL, 2); core = r.choice([[1, 0], [1, 1, 0], [1, 1, 0, 0], [1, 0, 0], [1, 1, 1, 0]]); L = len(core); sh = r.choice([1, 1, 2]) if L > 2 else 1; w, h = 8, r.randint(3, 5); f = lambda x, y: core[(x + sh * y) % L]
    s = "".join("<rect x='%d' y='%d' width='28' height='28' fill='%s' stroke='#444' stroke-width='1.4'/>" % (4 + 28 * x, 4 + 28 * y, (A if f(x, y) else B)[1]) for y in range(h) for x in range(w)) + "".join("<rect x='%d' y='%d' width='28' height='28' fill='#fff' stroke='#c0392b' stroke-width='1.6' stroke-dasharray='4 3'/>" % (4 + 28 * x, 4 + 28 * h) for x in range(w))
    F = fig(svg_wrap(28 * w + 8, 28 * h + 36, s, "a woven mat of %s and %s squares, one row is missing" % (A[0], B[0]))); n = r.randint(1, w); t = r.choice(["mat", "basket", "chatai (floor mat)", "cot of coloured strips", "hand fan"])
    if r.random() < .5:
        v = sum(f(x, h) for x in range(w))
        return mcq(F + "Row by row the pattern of this %s moves on in the same way. How many %s squares will the next row have?" % (t, A[0]), v, [w - v if w - v != v else v + 1, v - 1, v + 2, v + 1], "Continue the slanting lines into the next row: <b>%d</b> of the 8 squares are %s." % (v, A[0]))
    row = [f(x, h) for x in range(w)]; W = set()
    for d in range(1, L): W.add(tuple(core[(x + sh * h + d) % L] for x in range(w)))
    W.add(tuple(1 - v for v in row)); W.add(tuple([1] * w)); W.add(tuple([1, 1, 0, 1, 1, 0, 1, 1])); W.add((1, 1, 1, 1, 0, 0, 0, 0)); W.add((0, 0, 1, 1, 0, 0, 1, 1)); W.discard(tuple(row)); W = sorted(W); r.shuffle(W); P = [tuple(row)] + W[:3]; r.shuffle(P)
    S = "".join(text(12, 26 + 38 * i, ABCD[i], 18) + "".join("<rect x='%d' y='%d' width='28' height='28' fill='%s' stroke='#444' stroke-width='1.4'/>" % (30 + 28 * x, 6 + 38 * i, (A if v else B)[1]) for x, v in enumerate(p)) for i, p in enumerate(P))
    i = P.index(tuple(row))
    return dict(q=F + "The pattern of this %s moves on in the same way. Which strip is the next row?" % t + fig(svg_wrap(262, 156, S, "four strips, A to D")), c=list(ABCD), a=i, e="Follow the slanting lines of one colour down into the empty row: strip <b>%s</b>." % ABCD[i])


def tile_grow(r):
    k = r.randrange(4); n = r.randint(4, 30)
    if k == 0: return mcq("A row of triangles is laid with sticks. 1 triangle needs 3 sticks, 2 need 5, 3 need 7. How many sticks do %d triangles need?" % n, 2 * n + 1, [3 * n, 2 * n + 3, 2 * n - 1, 2 * n], "3 for the first and 2 for each new one: 3 + 2 × %d = <b>%d</b>." % (n - 1, 2 * n + 1))
    if k == 1: return mcq("A row of squares is laid with matchsticks. 1 square needs 4, 2 need 7, 3 need 10. How many do %d squares need?" % n, 3 * n + 1, [4 * n, 3 * n, 3 * n + 4, 3 * n - 2], "4 for the first and 3 for each new one: 4 + 3 × %d = <b>%d</b>." % (n - 1, 3 * n + 1))
    if k == 2:
        n = r.randint(3, 12); return mcq("A square pattern on a jute mat has a red border one tile wide. Inside there are %d × %d white tiles. How many red tiles are in the border?" % (n, n), 4 * n + 4, [4 * n, 4 * n + 2, n * n, 4 * n + 8], "%d tiles along each side make 4 × %d = %d, and 4 for the corners: <b>%d</b>." % (n, n, 4 * n, 4 * n + 4))
    return mcq("One flower on a tiled floor has 1 yellow hexagon and 6 blue ones round it, and flowers do not share tiles. How many tiles do %d flowers need?" % n, 7 * n, [6 * n, 7 * n + 1, 6 * n + 1, 7 * n - 7], "Each flower has 7 tiles. %d × 7 = <b>%d</b>." % (n, 7 * n))


# ------------------------------------------------------------ Chapter 8: weight and capacity
def two(v, a, b):
    x, y = divmod(v, 1000)
    return "%d %s" % (y, b) if not x else "%d %s" % (x, a) if not y else "%d %s %d %s" % (x, a, y, b)


def conv_w(r):
    a, b = r.choice([("kg", "g"), ("L", "mL")]); n = r.randint(1, 15); m = r.choice([5, 20, 40, 50, 75, 80, 125, 250, 300, 450, 500, 750, 900]); v = 1000 * n + m; k = r.randrange(5)
    if k == 0: return mcq("%d %s %d %s = ☐ %s" % (n, a, m, b, b), "%s %s" % (c_(v), b), ["%s %s" % (c_(x), b) for x in (100 * n + m, 1000 * n + 10 * m if m < 100 else v + 1000, 10000 * n + m, v - 5)], "%d %s = %s %s. %s + %d = <b>%s %s</b>." % (n, a, c_(1000 * n), b, c_(1000 * n), m, c_(v), b))
    if k == 1: return mcq("%s %s = ☐ %s ☐ %s" % (c_(v), b, a, b), two(v, a, b), [two(x, a, b) for x in (1000 * n + (m * 10 if m < 100 else m // 10), v + 1000, v + 100, v - 5)], "%s %s = %s %s + %d %s = <b>%s</b>." % (c_(v), b, c_(1000 * n), b, m, b, two(v, a, b)))
    if k == 2:
        p = r.choice([100, 200, 250, 500, 50]); t = r.choice([1, 2, 3, 4, 5]); return mcq("How many %s of %d %s make %d %s?" % ("packets" if a == "kg" else "cups", p, b, t, a), 1000 * t // p, [100 * t // p or t, 1000 * t // p + 1, 1000 * t // p * 2, t * p // 10], "%d %s = %s %s. %s ÷ %d = <b>%d</b>." % (t, a, c_(1000 * t), b, c_(1000 * t), p, 1000 * t // p))
    if k == 3:
        q = r.randint(2, 30); w = r.choice(["rice", "wheat", "potatoes", "onions", "cotton", "sugar cane"]); return mcq("Farmers sell %s by the quintal. 1 quintal = 100 kg. How many kilograms are %d quintals?" % (w, q), "%s kg" % c_(100 * q), ["%s kg" % c_(x) for x in (10 * q, 1000 * q, 100 + q, 100 * q + 100)], "%d × 100 kg = <b>%s kg</b>." % (q, c_(100 * q)))
    f, d, t = r.choice([(1, 2, "Half"), (1, 4, "A quarter"), (3, 4, "Three quarters")]); u = r.choice([1, 2, 3, 4, 6]); v = 1000 * u * f // d; K = {"kg": "kilogram", "L": "litre"}[a]
    return mcq("%s of %s is how many %s?" % (t, "a " + K if u == 1 else "%d %ss" % (u, K), {"g": "grams", "mL": "millilitres"}[b]), "%s %s" % (c_(v), b), ["%s %s" % (c_(x), b) for x in (1000 * u - v if 2 * v != 1000 * u else v + 250, v // 10, v + 100, 1000 * u)], "%s %s ÷ %d%s = <b>%s %s</b>." % (c_(1000 * u), b, d, " × 3" if f == 3 else "", c_(v), b))


def about_w(r):
    T = [("heavy is a pencil", "5 g", ["500 g", "5 kg", "100 g"]), ("heavy is a full school bag for Class 5", "3 kg", ["30 g", "300 g", "30 kg"]), ("heavy is a cricket ball", "160 g", ["16 g", "2 kg", "16 kg"]), ("heavy is a brick", "3 kg", ["30 g", "30 kg", "300 g"]), ("heavy is a gas cylinder with gas", "30 kg", ["3 kg", "300 g", "300 kg"]), ("heavy is an egg", "50 g", ["5 g", "5 kg", "500 g"]), ("heavy is a full-grown buffalo", "500 kg", ["5 kg", "50 kg", "500 g"]), ("heavy is a bag of cement", "50 kg", ["5 kg", "500 g", "500 kg"]), ("heavy is a child in Class 5", "30 kg", ["3 kg", "300 kg", "300 g"]),
         ("much does a teaspoon hold", "5 mL", ["500 mL", "5 L", "100 mL"]), ("much does a steel glass hold", "200 mL", ["20 mL", "2 L", "20 L"]), ("much does a bucket hold", "15 L", ["150 mL", "1 L", "150 L"]), ("much does a pressure cooker for a family hold", "5 L", ["50 mL", "500 mL", "50 L"]), ("much water does a tank on the roof hold", "1,000 L", ["10 L", "1 L", "100 mL"]), ("much does a cup of chai hold", "100 mL", ["10 mL", "1 L", "10 L"]), ("much blood is in a grown-up’s body", "5 L", ["50 mL", "500 mL", "50 L"]), ("much does a matka hold", "10 L", ["10 mL", "100 mL", "1,000 L"])]
    q, a, w, e = (lambda t: ("About how %s? Choose the best estimate." % t[0], t[1], t[2], "Think of 1 kg (a packet of salt) and 1 L (a water bottle). The best estimate is <b>%s</b>." % t[1]))(r.choice(T))
    return mcq(q, a, w, e)


def weights(r):
    """which iron weights make a mass; or balance both pans"""
    k = r.randrange(3); W = [50, 100, 200, 500, 1000, 2000]
    f = lambda v: two(v, "kg", "g")
    if k == 0:
        A = r.sample(W, r.choice([2, 3, 3])); v = sum(A); return mcq("A shopkeeper puts these weights on one pan: %s. The scales are level. How heavy are the onions on the other pan?" % ", ".join(f(x) for x in sorted(A, reverse=True)), f(v), [f(x) for x in (v + 100, v - 50, v + 1000, v + 50)], "%s = %s<b>%s</b>." % (" + ".join(c_(x) for x in sorted(A, reverse=True)), "%s g = " % c_(v) if v >= 1000 else "", f(v)))
    if k == 1:
        a, b = sorted(r.sample([100, 200, 500, 1000, 2000], 2)); v = b - a; return mcq("The scales are level. On the left pan there is a weight of %s. On the right pan there are tomatoes and a weight of %s. How heavy are the tomatoes?" % (f(b), f(a)), f(v), [f(x) for x in (a + b, v + 100, b if b != v else v + 200, v + 50)], "The tomatoes and %s make %s: %s − %s = <b>%s</b>." % (f(a), f(b), c_(b) + " g", c_(a) + " g", f(v)))
    n = r.randint(3, 12); w = r.choice([40, 60, 75, 120, 150, 250, 350]); t = r.choice(["packets of biscuits", "bars of soap", "mangoes", "notebooks", "packets of jeera", "packets of agarbatti"])
    return mcq("%d %s weigh %d g each. How much do they weigh together?" % (n, t, w), f(n * w), [f(x) for x in (n * w + w, n * w - w, n * w * 10, n * w + 100)], "%d × %d g = %s<b>%s</b>." % (n, w, "%s g = " % c_(n * w) if n * w >= 1000 else "", f(n * w)))


def hundred(r):
    """the 100 g challenge: which things together weigh exactly 100 g"""
    T = [("an eraser", 15), ("a pencil", 5), ("an egg", 50), ("a lemon", 40), ("a ₹5 coin", 5), ("a spoon", 30), ("a chilli", 10), ("a biscuit", 10), ("a tomato", 70), ("a crayon", 5), ("a small onion", 60), ("a marble", 20), ("a potato", 90)]
    A = r.sample(T, 3); g = r.choice([100, 100, 200]); s = sum(x[1] for x in A)
    if r.random() < .5:
        if s >= g: raise AssertionError
        return mcq("The %d g challenge: %s are in the bag. They weigh %s. How much is still missing?" % (g, ", ".join(x[0] for x in A[:2]) + " and " + A[2][0], ", ".join("%d g" % x[1] for x in A[:2]) + " and %d g" % A[2][1]), "%d g" % (g - s), ["%d g" % x for x in (s, g - s + 10, g - s - 5 if g - s > 5 else g - s + 5, g - s + 15)], "%s = %d g. %d − %d = <b>%d g</b>." % (" + ".join(str(x[1]) for x in A), s, g, s, g - s))
    a = r.choice([x for x in T if g % x[1] == 0]); n = g // a[1]; W = [n + 1, n - 1, n * 2, n + 5]
    pl = {"an egg": "eggs", "a pencil": "pencils", "a lemon": "lemons", "a ₹5 coin": "₹5 coins", "a chilli": "chillies", "a biscuit": "biscuits", "a crayon": "crayons", "a marble": "marbles"}[a[0]] if a[0] in ("an egg", "a pencil", "a lemon", "a ₹5 coin", "a chilli", "a biscuit", "a crayon", "a marble") else None
    if not pl: raise AssertionError
    return mcq("The %d g challenge: %s weighs about %d g. How many %s make %d g?" % (g, a[0], a[1], pl, g), n, W, "%d ÷ %d = <b>%d</b>." % (g, a[1], n))


def story_w(r):
    K = Kid(r).next(); k = r.randrange(7); w = lambda v: two(v, "kg", "g"); l = lambda v: two(v, "L", "mL")
    if k == 0:
        a, b = r.choice([2000, 3000, 5000]), r.randrange(350, 1950, 50); return mcq("A bag has %s of rice. %s cooks %s. How much is left?" % (w(a), K["n"], w(b)), w(a - b), [w(x) for x in (a + b, a - b + 1000, a - b + 100, a - b - 50)], "%s g − %s g = %s g = <b>%s</b>." % (c_(a), c_(b), c_(a - b), w(a - b)))
    if k == 1:
        p, n = r.choice([100, 150, 200, 250]), r.randint(6, 24); return mcq("%s fills %d glasses with %d mL of lassi each. How much lassi is that?" % (K["n"], n, p), l(p * n), [l(x) for x in (p * n + p, p * n - p, p * n * 10, p + n)], "%d × %d mL = %s mL = <b>%s</b>." % (n, p, c_(p * n), l(p * n)))
    if k == 2:
        a, b, c = [r.randrange(250, 2500, 50) for _ in range(3)]; v = a + b + c; return mcq("%s buys %s of onions, %s of potatoes and %s of tomatoes. How heavy is the bag?" % (K["n"], w(a), w(b), w(c)), w(v), [w(x) for x in (v + 1000, v - 100, v + 50, a + b)], "%s + %s + %s = %s g = <b>%s</b>." % (c_(a), c_(b), c_(c), c_(v), w(v)))
    if k == 3:
        t, n = r.choice([(5, 2), (10, 4), (20, 5), (15, 3), (12, 6), (30, 6)]); m = t * 60; return mcq("A tap drips %d mL every minute. How much water is lost in %d hour%s?" % (t, n, "" if n == 1 else "s"), l(m * n), [l(x) for x in (t * n * 24, t * n * 100, m * n + m, t * n)], "In one hour: 60 × %d = %d mL. In %d hours: <b>%s</b>." % (t, m, n, l(m * n)))
    if k == 4:
        p, q = r.choice([(500, 1000), (250, 1000), (250, 500), (200, 1000)]); f = q // p; x = r.randrange(20, 90, 5); y = x * f - r.choice([5, 10, 15]); return mcq("%s of biscuits cost ₹%d. %s cost ₹%d. How much do you save on %s with the big packet?" % (w(p), x, w(q), y, w(q)), "₹%d" % (x * f - y), ["₹%d" % z for z in (y - x, x * f - y + 5, x, x * f)], "%d small packets make %s: %d × ₹%d = ₹%d. ₹%d − ₹%d = <b>₹%d</b>." % (f, w(q), f, x, x * f, x * f, y, x * f - y))
    if k == 5:
        c, u = r.choice([(500, 125), (1000, 125), (1000, 200), (750, 150), (2000, 250), (500, 50)]); return mcq("A bottle holds %s of mustard oil. %s’s family uses %d mL a day. How many days does it last?" % (l(c), K["n"], u), c // u, [c // u + 1, c // u - 1, c // u * 2, c // (u * 2) + 5], "%s ÷ %d = <b>%d</b> days." % (c_(c), u, c // u))
    a = r.randrange(26, 38); b = r.randrange(1500, 5000, 250); return mcq("%s weighs %d kg without the school bag. With the bag the scales show %s. How heavy is the bag?" % (K["n"], a, w(1000 * a + b)), w(b), [w(x) for x in (b + 1000, b + 250, b - 250, 10 * b)], "%s − %d kg = <b>%s</b>." % (w(1000 * a + b), a, w(b)))


# ------------------------------------------------------------ Chapter 10: symmetrical designs
def flower(n, kind, c, cx=60, cy=60, R=50):
    """n-fold design; kind 0 petal and 1 diamond have fold lines, 2 firki blade and 3 swirl have none"""
    s = ""
    for i in range(n):
        t = 360 / n * i
        if kind == 0: s += "<ellipse cx='%d' cy='%.1f' rx='%.1f' ry='%.1f' fill='%s' stroke='#333' stroke-width='1.8' transform='rotate(%g %d %d)'/>" % (cx, cy - R * .56, max(6, 30 / n ** .5 - 3), R * .42, c, t, cx, cy)
        elif kind == 1: s += poly([(cx, cy), pol(cx, cy, R * .6, t - 90 / n), pol(cx, cy, R, t), pol(cx, cy, R * .6, t + 90 / n)], c, 1.8)
        elif kind == 2: s += poly([(cx, cy), pol(cx, cy, R, t), pol(cx, cy, R * .62, t + 200 / n)], c, 1.8)
        else:
            a, b, d = pol(cx, cy, R, t), pol(cx, cy, R * .75, t + 70), pol(cx, cy, R * .35, t + 10)
            s += "<path d='M%d %dQ%.1f %.1f %.1f %.1fQ%.1f %.1f %d %dZ' fill='%s' stroke='#333' stroke-width='1.8'/>" % (cx, cy, *pol(cx, cy, R * .75, t + 45), *a, *d, cx, cy, c)
    return s + "<circle cx='%d' cy='%d' r='5' fill='#333'/>" % (cx, cy)


TH = {0: ["rangoli flower", "block print of a flower", "embroidered flower"], 1: ["star on a dupatta", "wooden block for printing", "tile from an old haveli"], 2: ["firki (paper windmill)", "firki made of coloured paper"], 3: ["rangoli swirl", "block print from Rajasthan"]}


def rot_n(r):
    n = r.choice([2, 3, 4, 5, 6, 8]); k = r.randrange(4)
    if k == 2 and n == 2: k = 1
    c = r.choice(COL)[1]; t = r.choice(TH[k]); f = fig(svg_wrap(120, 120, flower(n, k, c), "a design with parts round a centre")); q = r.randrange(4)
    if q == 0: return mcq(f + "Turn this %s once all the way round. How many times does it look exactly as it does now (count the end of the full turn too)?" % t, n, [n + 1, n - 1 if n > 2 else 4, 2 * n, 1], "It has %d equal parts round the centre, so it fits <b>%d</b> times." % (n, n))
    if q == 1:
        F = {2: "half a turn", 3: "a third of a turn", 4: "a quarter turn", 5: "a fifth of a turn", 6: "a sixth of a turn", 8: "an eighth of a turn"}
        W = [F[x] for x in F if x != n]; r.shuffle(W); return mcq(f + "What is the smallest turn after which this %s looks the same again?" % t, F[n], W, "%d equal parts: <b>%s</b> brings each part to the place of the next one." % (n, F[n]))
    if q == 2:
        L = n if k < 2 else 0; return mcq(f + "How many fold lines (lines of symmetry) does this %s have?" % t, L, [x for x in (n, 0, 1, 2 * n, n + 1) if x != L], ("Each half must cover the other: one line for each part, so <b>%d</b>." % L) if L else "All the blades lean the same way. Folded over they would lean the other way, so <b>0</b> lines. But it does have turning symmetry.")
    if n not in (2, 3, 4, 5, 6, 8): raise AssertionError
    return mcq(f + "By how many degrees must you turn this %s until it first looks the same? (A full turn is 360°.)" % t, "%d°" % (360 // n), ["%d°" % x for x in (180, 90, 60, 45, 120, 72, 30) if x != 360 // n], "360° ÷ %d = <b>%d°</b>." % (n, 360 // n))


def which_sym(r):
    k = r.randrange(3); c = r.choice(COL)[1]
    if k == 0:   # which looks the same after a quarter turn
        N = [r.choice([4, 8])] + r.sample([2, 3, 5, 6], 3); q = "Which design looks exactly the same after a quarter turn?"; ok = lambda n, z: n % 4 == 0; e = "4 or 8 equal parts fit after a quarter turn: <b>%s</b>."
    elif k == 1: N = [r.choice([4, 6, 8, 2])] + r.sample([3, 5, 7, 9], 3); q = "Which design looks exactly the same after half a turn?"; ok = lambda n, z: n % 2 == 0; e = "It has an even number of parts, so every part has a partner on the other side: <b>%s</b>."
    else: N = r.sample([3, 4, 5, 6, 8], 4); q = "Which design has turning symmetry, but no fold line?"; ok = None; e = "Its blades all lean the same way: <b>%s</b>."
    I = list(range(4)); r.shuffle(I); Z = [r.choice([0, 1]) for _ in N]
    if k == 2: Z[0] = r.choice([2, 3])
    s = "".join(flower(N[i], Z[i], c, 60 + 124 * p, 60) + text(60 + 124 * p, 134, ABCD[p], 19) for p, i in enumerate(I)); a = I.index(0)
    return dict(q=fig(svg_wrap(492, 142, s, "four designs, A to D")) + q, c=list(ABCD), a=a, e=e % ABCD[a])


def grid(g, x0, y0, s, c, t=""):
    n = len(g)
    return "".join("<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#555' stroke-width='1.3'/>" % (x0 + s * x, y0 + s * y, s, s, c if g[y][x] else "#fff") for y in range(n) for x in range(n)) + (text(x0 + s * n / 2, y0 + s * n + 22, t, 18) if t else "")


def turn_grid(r):
    n = 3; g = [[int(r.random() < .45) for _ in range(n)] for _ in range(n)]; c = r.choice(COL)[1]
    cw = lambda g: [[g[n - 1 - x][y] for x in range(n)] for y in range(n)]; h = cw(cw(g)); a = cw(g); b = cw(h); fl = [row[::-1] for row in g]
    k = r.randrange(3); A, W, t = [(a, [b, h, fl, g], "a quarter turn clockwise"), (h, [a, b, fl, g], "half a turn"), (fl, [a, h, b, g[::-1]], "a flip in an upright mirror line")][k]
    U = []
    for x in W:
        if x != A and x not in U: U.append(x)
    if len(U) < 3: raise AssertionError
    P = [A] + U[:3]; r.shuffle(P); i = P.index(A)
    s = grid(g, 8, 8, 24, c) + text(44, 104, "before", 15) + "".join(grid(p, 120 + 100 * j, 8, 24, c, ABCD[j]) for j, p in enumerate(P))
    q = r.choice(["A block-printing block", "A square tile", "A pattern card", "A piece of a quilt"])
    return dict(q=fig(svg_wrap(504, 112, s, "a square pattern and four answers, A to D")) + ("%s gets %s. How does it look now?" % (q, t) if k < 2 else "A mirror stands upright, right beside %s. Which picture do you see in the mirror?" % (q[0].lower() + q[1:])), c=list(ABCD), a=i, e="Follow one corner square first. Then check another one: <b>%s</b>." % ABCD[i])


def letters(r):
    H = {"H": "", "I": "", "N": "", "O": "", "S": "", "X": "", "Z": ""}; k = r.randrange(3)
    if k == 0:
        a = r.choice(list(H)); W = r.sample([x for x in "ABCDEFGJKLMPQRTUVWY"], 3); return mcq("Turn the page upside down (half a turn). Which of these capital letters still looks the same: %s?" % ", ".join(sorted([a] + W)), a, W, "Only <b>%s</b> looks the same after half a turn." % a)
    if k == 1:
        a = r.choice("NSZ"); W = r.sample("ABCDEHIMOTUVWXY", 3); return mcq("Which letter has no line of symmetry, but looks the same after half a turn: %s?" % ", ".join(sorted([a] + W)), a, W, "You cannot fold <b>%s</b> onto itself, but half a turn works." % a)
    N = ["818", "609", "906", "1001", "808", "181", "111", "101", "888", "1881", "8008", "6009", "9006", "1111", "88", "11", "69", "96", "619", "916", "689", "986", "9116", "6119"]
    B = ["66", "99", "89", "86", "616", "919", "161", "191", "6006", "9009", "168", "981", "1961", "81", "18", "118", "811", "1008", "8001", "996", "6699"]
    a = r.choice(N); W = r.sample(B, 3)
    fl = lambda s: "".join({"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}[x] for x in s[::-1])
    if any(fl(b) == b for b in W): raise AssertionError
    return mcq("Written with plain strokes, 0, 1 and 8 stay the same after half a turn, and 6 and 9 change into each other. Which number looks the same upside down: %s?" % ", ".join(sorted([a] + W)), a, W, "Read it from the last digit to the first and swap 6 and 9: <b>%s</b>." % a)


# ------------------------------------------------------------ Chapter 12: seconds
def ms(v):
    h, m = divmod(v, 3600); m, s = divmod(m, 60); P = []
    if h: P.append("%d hour%s" % (h, "" if h == 1 else "s"))
    if m: P.append("%d minute%s" % (m, "" if m == 1 else "s"))
    if s: P.append("%d second%s" % (s, "" if s == 1 else "s"))
    return " ".join(P)


def conv_s(r):
    k = r.randrange(6); m, s = r.randint(1, 9), r.randint(1, 59); v = 60 * m + s
    if k == 0: return mcq("Write %s in seconds." % ms(v), "%d seconds" % v, ["%d seconds" % x for x in (100 * m + s, m + s if m + s > 1 else 9, v + 60, v - 10)], "%d × 60 = %d, and %d more: <b>%d seconds</b>." % (m, 60 * m, s, v))
    if k == 1: return mcq("Write %d seconds in minutes and seconds." % v, ms(v), [ms(x) for x in (v + 60, v - 60 if v > 120 else v + 120, v + 20, v + 40)], "%d ÷ 60 gives %d, and %d is left: <b>%s</b>." % (v, m, s, ms(v)))
    if k == 2:
        s = r.randint(1, 59); return mcq("How many minutes are %d hour%s and %d minute%s?" % (m, "" if m == 1 else "s", s, "" if s == 1 else "s"), "%d minutes" % (60 * m + s), ["%d minutes" % x for x in (100 * m + s, 60 * m + s + 60, 24 * m + s, 60 * m + s - 10 if 60 * m + s > 10 else 5)], "%d × 60 = %d, and %d more: <b>%d minutes</b>." % (m, 60 * m, s, 60 * m + s))
    if k == 3:
        m = r.randint(1, 3); s = r.randint(1, 59); t = 60 * m + s; return mcq("A film lasts %d minutes. How long is that in hours and minutes?" % t , ms(60 * t), [ms(60 * x) for x in (t + 60, t + 40, t - 40 if t > 100 else t + 20, t + 10)], "%d ÷ 60 gives %d, and %d is left: <b>%s</b>." % (t, m, s, ms(60 * t)))
    if k == 4:
        n, d, t = r.choice([(1, 2, "half"), (1, 4, "a quarter of"), (3, 4, "three quarters of"), (1, 3, "a third of"), (1, 5, "a fifth of"), (1, 10, "a tenth of")]); u, w = r.choice([("a minute", "seconds"), ("an hour", "minutes")]); v = 60 * n // d; return mcq("How many %s are in %s %s?" % (w, t, u), v, [100 * n // d, 60 - v if v != 30 else 50, v + 10, v * 2], "60 ÷ %d%s = <b>%d</b>." % (d, " × 3" if n == 3 else "", v))
    d = r.randint(2, 7); u = r.choice([("days", "hours", 24), ("weeks", "days", 7)]); return mcq("How many %s are %d %s?" % (u[1], d, u[0]), d * u[2], [d * 12 if u[2] == 24 else d * 5, d * 60 if u[2] == 24 else d * 10, d * u[2] + u[2], d + u[2]], "%d × %d = <b>%d</b>." % (d, u[2], d * u[2]))


def race(r):
    K = Kid(r); k = r.randrange(5); p, q, z = K.next(), K.next(), K.next()
    if k == 0:
        a, b = r.sample(range(62, 175), 2); w = p if a < b else q; d = abs(a - b); return mcq("%s runs once round the field in %s, %s in %s. Who wins, and by how much?" % (p["n"], ms(a), q["n"], ms(b)), "%s, by %d second%s" % (w["n"], d, "" if d == 1 else "s"), ["%s, by %d second%s" % ((q if w is p else p)["n"], d, "" if d == 1 else "s"), "%s, by %d seconds" % (w["n"], d + 40), "%s, by %d seconds" % (w["n"], d + 10)], "%s = %d s, %s = %d s. Less time wins: <b>%s, by %d second%s</b>." % (ms(a), a, ms(b), b, w["n"], d, "" if d == 1 else "s"))
    if k == 1:
        L = sorted(r.sample(range(13, 25), 4)); s = sum(L); return mcq("Four children run a relay. Their times are %s. What is the time of the team?" % ", ".join("%d s" % x for x in r.sample(L, 4)), ms(s), [ms(x) for x in (s + 10, s - 10 if s > 70 else s + 20, s + 40, s + 1)], "Add them: %d s = <b>%s</b>." % (s, ms(s)))
    if k == 2:
        a, b = r.randrange(65, 175), r.randrange(65, 175); return mcq("%s skips for %s, rests, and then skips for %s. How long does %s skip in all?" % (p["n"], ms(a), ms(b), p["he"]), ms(a + b), [ms(x) for x in (a + b + 60, a + b - 40, a + b + 40, a + b - 10)], "%d s + %d s = %d s = <b>%s</b>." % (a, b, a + b, ms(a + b)))
    if k == 3:
        a = r.randrange(75, 240); d = r.randint(3, 25); return mcq("%s’s best time for 400 m was %s. Today %s is %d seconds faster. What is the new time?" % (p["n"], ms(a), p["he"], d), ms(a - d), [ms(x) for x in (a + d, a - d + 40, a - d + 10, a - d - 1)], "Faster means less time: %d − %d = %d s = <b>%s</b>." % (a, d, a - d, ms(a - d)))
    A = r.sample(range(118, 175), 4); T = ["%d s" % v if i % 2 else ms(v) for i, v in enumerate(A)]; i = A.index(min(A)); N = [p["n"], q["n"], z["n"], K.next()["n"]]
    if len(set(N)) < 4: raise AssertionError
    return mcq("Times in a race: %s. Who was the fastest?" % ", ".join("%s %s" % x for x in zip(N, T)), N[i], [n for n in N if n != N[i]], "In seconds: %s. The smallest is %d: <b>%s</b>." % (", ".join(str(v) for v in A), min(A), N[i]))


def feel(r):
    T = [("Which takes about 1 second?", "clapping your hands once", ["tying your shoes", "brushing your teeth", "singing Jana Gana Mana"], "A single clap: <b>clapping your hands once</b>."), ("About how long does it take to sing the full Jana Gana Mana?", "52 seconds", ["5 seconds", "5 minutes", "10 minutes"], "The full anthem lasts about <b>52 seconds</b>."), ("How long should you brush your teeth?", "2 minutes", ["2 seconds", "20 seconds", "20 minutes"], "Dentists advise <b>2 minutes</b>."), ("Which unit fits the time of a 100 m race?", "seconds", ["minutes", "hours", "days"], "A child needs about 20 of them: <b>seconds</b>."), ("Which unit fits a train journey from Delhi to Mumbai?", "hours", ["seconds", "minutes", "weeks"], "It takes about 16 or more: <b>hours</b>."),
         ("About how long do you take to blink?", "less than 1 second", ["10 seconds", "1 minute", "half a minute"], "It is over before you can say “one”: <b>less than 1 second</b>."), ("About how long does it take to boil an egg hard?", "10 minutes", ["10 seconds", "10 hours", "1 minute"], "<b>10 minutes</b> in boiling water."), ("About how many times does your heart beat in one minute at rest?", "80 times", ["8 times", "800 times", "18 times"], "A child’s heart beats about <b>80 times</b> a minute."), ("Which is the longest time?", "2 hours", ["100 minutes", "6,000 seconds", "1 hour 30 minutes"], "2 hours = 120 minutes. The others are 100, 100 and 90 minutes: <b>2 hours</b>."), ("Which is the shortest time?", "90 seconds", ["2 minutes", "1 minute 40 seconds", "110 seconds"], "In seconds: 90, 120, 100, 110. <b>90 seconds</b>."),
         ("Which hand of a clock makes a full turn in one minute?", "the second hand", ["the minute hand", "the hour hand", "none of them"], "<b>The second hand</b> goes round once in 60 seconds."), ("How many seconds pass while the second hand moves from 12 to 4?", "20", ["4", "12", "40"], "From one number to the next is 5 seconds: 4 × 5 = <b>20</b>."), ("How many seconds are in one hour?", "3,600", ["360", "600", "6,000"], "60 × 60 = <b>3,600</b>."), ("How many seconds pass while the second hand moves from 12 to 9?", "45", ["9", "36", "15"], "9 × 5 = <b>45</b>."), ("Holding your breath, listening to a song, a cricket match: which list goes from short to long?", "breath, song, match", ["song, breath, match", "match, song, breath", "breath, match, song"], "Seconds, minutes, hours: <b>breath, song, match</b>.")]
    if r.random() < .55: return mcq(*r.choice(T))
    n = r.randint(3, 15); s = r.choice([15, 20, 30, 10]); b = r.randint(9, 24); return mcq("%s counts %d heartbeats in %d seconds. How many is that in one minute?" % (Kid(r).next()["n"], b, s), b * 60 // s, [b + 60, b * s // 10 + 3, b * 60 // s + b, b * 2 if s != 30 else b * 4], "%d seconds fit %d times into a minute. %d × %d = <b>%d</b>." % (s, 60 // s, 60 // s, b, b * 60 // s))


def clk(r):
    """hours, minutes and seconds on a digital clock"""
    h, m, s = r.randint(1, 11), r.randint(0, 58), r.randint(0, 59); v = 3600 * h + 60 * m + s; d = r.choice([r.randint(15, 55), 60 * r.randint(1, 20) + r.randint(5, 55), 60 * r.randint(2, 50)]); f = lambda x: "%d:%02d:%02d" % (x // 3600, x // 60 % 60, x % 60); k = r.randrange(3)
    w = r.choice(["A 200 m race", "The turn of a spinning top", "A tongue-twister", "A skipping round"] if d < 60 else ["A dance", "A quiz round", "A song contest", "A kabaddi raid practice", "A drum solo"] if d < 1300 else ["A cycle race", "A boat race in Kerala", "A kite contest", "A chess round"])
    if v + d >= 43200: raise AssertionError
    if k == 0: return mcq("%s starts at %s and lasts %s. When does it end? (The clock shows hours, minutes, seconds.)" % (w, f(v), ms(d)), f(v + d), [f(x) for x in (v + d + 60, v + d - 40, v + d + 40, v + d - 60)], "Add the seconds first. 60 seconds make a new minute: <b>%s</b>." % f(v + d))
    if k == 1: return mcq("%s starts at %s and ends at %s. How long does it last?" % (w, f(v), f(v + d)), ms(d), [ms(x) for x in (d + 60, d + 40, d + 10, d + 5)], "Count on from %s to %s: <b>%s</b>." % (f(v), f(v + d), ms(d)))
    return mcq("%s lasts %s and ends at %s. When did it start?" % (w, ms(d), f(v + d)), f(v), [f(x) for x in (v + 60, v + 40, v - 40, v + 10)], "Count back from %s: <b>%s</b>." % (f(v + d), f(v)))


# ------------------------------------------------------------ Chapter 13: animal jumps
AN = [("rabbit", 4), ("frog", 3), ("kangaroo rat", 6), ("deer", 8), ("squirrel", 2), ("grasshopper", 5), ("langur", 7), ("hare", 6), ("goat", 4), ("cricket", 3), ("tiger", 9), ("leopard", 10), ("blackbuck", 12)]


def lcm(a, b): return a * b // gcd(a, b)


def jump(r):
    (a, x), n = r.choice([t for t in AN if t[0] != "kangaroo rat"]), r.randint(4, 15); x = r.randint(2, 12); k = r.randrange(4)
    if k == 0: return mcq("A %s starts at 0 and jumps %d steps each time. Where is it after %d jumps?" % (a, x, n), x * n, [x + n, x * n + x, x * n - x, x * n + 1], "%d jumps of %d: %d × %d = <b>%d</b>." % (n, x, n, x, x * n))
    if k == 1:
        W = [x * n + d for d in (1, -1, 2, -2, 3) if (x * n + d) % x]
        return mcq("A %s starts at 0 and jumps %d steps each time. On which of these numbers does it land?" % (a, x), x * n, W, "It lands on the multiples of %d. %d = %d × %d: <b>%d</b>." % (x, x * n, x, n, x * n))
    if k == 2: return mcq("A %s starts at 0, jumps %d steps each time and reaches %d. How many jumps is that?" % (a, x, x * n), n, [n + 1, n - 1, x * n - x if x * n - x != n else n + 2, n + x], "%d ÷ %d = <b>%d</b>." % (x * n, x, n))
    if x < 3: raise AssertionError
    v = x * n + r.randint(1, x - 1); return mcq("A %s starts at 0 and jumps %d steps each time. Which is the last number it lands on before it passes %d?" % (a, x, v), x * n, [x * n + x, x * n - x, v - 1 if v - 1 != x * n else v, x * n + 1], "%d × %d = %d, and the next jump goes to %d. So <b>%d</b>." % (x, n, x * n, x * n + x, x * n))


def meet(r):
    a, b = sorted(r.sample([2, 3, 4, 5, 6, 8, 9, 10, 12], 2)); L = lcm(a, b); k = r.randrange(5)
    if k == 0:
        p, q = r.sample(["frog", "rabbit", "squirrel", "deer", "langur", "hare", "goat"], 2); return mcq("A %s jumps %d steps and a %s jumps %d steps each time. Both start at 0. Which is the first number after 0 where both land?" % (p, a, q, b), L, [a * b if a * b != L else L * 2, a + b, L + b, b * 2 if b * 2 != L else L + a], "Multiples of %d: %s. The first one that %d divides too is <b>%d</b>." % (b, ", ".join(str(b * i) for i in range(1, L // b + 1)), a, L))
    if k == 1:
        n = r.choice([50, 60, 100]); c = n // L
        if not 1 <= c <= 12: raise AssertionError
        return mcq("How many numbers from 1 to %d are common multiples of %d and %d?" % (n, a, b), c, [c + 1, c + 2, n // b if n // b != c else c + 3, c - 1 if c > 1 else c + 4], "The common multiples are the multiples of %d: %s. That is <b>%d</b>." % (L, ", ".join(str(L * i) for i in range(1, c + 1)), c))
    if k == 2:
        v = L * r.randint(1, 4); W = [x for x in (v + a, v + b, v + a + b, v - a, v - b, v + 1) if x > 0 and (x % a or x % b)]; r.shuffle(W); return mcq("Which of these is a common multiple of %d and %d?" % (a, b), v, W, "%d = %d × %d and %d = %d × %d: <b>%d</b>." % (v, a, v // a, v, b, v // b, v))
    if k == 3:
        u = r.choice([("bus to the station leaves every %d minutes and a bus to the market every %d minutes", "minutes"), ("lamp blinks every %d seconds and another lamp every %d seconds", "seconds"), ("temple bell rings every %d minutes and another one every %d minutes", "minutes")]); return mcq(("A " + u[0] + ". They have just happened together. After how many %s do they happen together again?" % u[1]) % (a, b), L, [a + b, a * b if a * b != L else 2 * L, L + a, b], "Look for the first common multiple of %d and %d: <b>%d</b>." % (a, b, L))
    return mcq("Laddoos come in boxes of %d and candles in boxes of %d. What is the smallest number of laddoos and candles that can be bought so that both are equal?" % (a, b), L, [a + b, a * b if a * b != L else 2 * L, L + b, b], "The smallest common multiple of %d and %d is <b>%d</b>." % (a, b, L))


def factors5(r):
    n = r.choice([12, 15, 16, 18, 20, 21, 24, 27, 28, 30, 32, 35, 36, 40, 42, 45, 48, 50, 54, 56, 60]); D = [d for d in range(1, n + 1) if n % d == 0]; k = r.randrange(5)
    if k == 0:
        N = [d for d in range(2, n) if n % d]; return (lambda a, W: mcq("Which of these is a factor of %d?" % n, a, W, "%d × %d = %d, so <b>%d</b> is a factor." % (a, n // a, n, a)))(r.choice(D[1:-1]), r.sample(N, min(3, len(N))))
    if k == 1: return mcq("How many factors does %d have?" % n, len(D), [len(D) - 1, len(D) + 1, len(D) - 2, len(D) + 2], "%s: <b>%d</b> factors." % (", ".join(map(str, D)), len(D)))
    if k == 2:
        N = [d for d in range(2, n // 2 + 1) if n % d]; a = r.choice(N); return mcq("%d children stand in equal rows. Which number of rows is not possible?" % n, a, r.sample(D[1:-1], min(3, len(D) - 2)) + [1], "%d cannot be divided by %d without a remainder: <b>%d</b>." % (n, a, a))
    if k == 3:
        x, a = r.randint(3, 9), r.choice(["frog", "rabbit", "hare", "goat"]); x = r.choice(D[1:-1]); W = [d for d in range(2, 16) if n % d]; r.shuffle(W); return mcq("A %s sits at 0 and wants to land exactly on %d with equal jumps. Which length of jump works?" % (a, n), x, W, "The jump must be a factor of %d. %d × %d = %d: <b>%d</b>." % (n, x, n // x, n, x))
    m = r.choice([12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 54, 60])
    if m == n: raise AssertionError
    C = [d for d in D if m % d == 0]; g = C[-1]
    if g < 3: raise AssertionError
    if r.random() < .5: return mcq("Which is the greatest number that is a factor of both %d and %d?" % (n, m), g, [C[-2], g * 2, g + 1, g + 3], "Common factors: %s. The greatest is <b>%d</b>." % (", ".join(map(str, C)), g))
    return mcq("%d marigolds and %d roses are made into garlands that are all the same. No flower is left over. What is the greatest number of garlands?" % (n, m), g, [C[-2], g * 2, g + 1, min(n, m)], "Both numbers must be divided by it. Common factors: %s. The greatest is <b>%d</b>." % (", ".join(map(str, C)), g))


def mult_fact(r):
    k = r.randrange(5); a = r.randint(2, 12); n = r.randint(4, 14)
    if k == 0: return mcq("What is the %dth multiple of %d?" % (n, a), a * n, [a * n + a, a * n - a, a + n, a * n + 1], "%d × %d = <b>%d</b>." % (n, a, a * n))
    if k == 1:
        L = [a * i for i in range(n, n + 4)]; W = [a * n + 1, a * n + a * 2 + 1, a * (n + 1) - 1]; B = [[x + 1 for x in L], [L[0], L[0] + a + 1, L[0] + 2 * a + 2, L[0] + 3 * a + 3], [L[0] + 1, L[1], L[2], L[3]]]
        return mcq("Which list has only multiples of %d?" % a, ", ".join(map(str, L)), [", ".join(map(str, b)) for b in B], "Every number is %d times something: <b>%s</b>." % (a, ", ".join(map(str, L))))
    if k == 2:
        if a < 3: raise AssertionError
        v = a * n + r.randint(1, a - 1); return mcq("Is %d a multiple of %d?" % (v, a), "No, %d is left over" % (v % a), ["Yes, exactly", "No, %d is left over" % (v % a + 1), "Yes, because %d is smaller" % a], "%d × %d = %d. <b>No, %d is left over</b>." % (a, n, a * n, v % a))
    if k == 3:
        x = r.choice([("ends in 0 or 5", "5"), ("ends in 0", "10"), ("is even", "2")]); return mcq("A number %s. Of which number is it surely a multiple?" % x[0], x[1], [y for y in ("2", "3", "4", "5", "10") if y != x[1] and not (x[1] == "10")] if x[1] != "10" else ["3", "4", "7"], "Try some examples: every number that %s is a multiple of <b>%s</b>." % (x[0], x[1]))
    lo, hi = a * n - r.randint(1, a - 1) if a > 1 else a * n, 0
    return mcq("Which multiple of %d lies between %d and %d?" % (a, a * n - 1, a * n + a), a * n, [a * n + 1, a * n + a, a * n - a, a * n + 2 if a > 2 else a * n + 3], "%d × %d = <b>%d</b>. The next one, %d, is not between them." % (a, n, a * n, a * n + a))


# ------------------------------------------------------------ Chapter 14: maps
PL = [("school", "#c7d8f0"), ("temple", "#f4cf8c"), ("mosque", "#cfe8d8"), ("post office", "#f1b9b3"), ("market", "#fff3b8"), ("well", "#cbe5f7"), ("hospital", "#ffd9d9"), ("station", "#dcc9ea"), ("park", "#bfe3b4"), ("bank", "#e8e0c8"), ("library", "#f6d3ea"), ("bus stop", "#ffe0b3")]


def town(r, m=6):
    n = 7; P = r.sample(PL, m); C = r.sample([(x, y) for x in range(n) for y in range(5)], m); s = "".join("<rect x='%d' y='%d' width='46' height='46' fill='#fbfaf4' stroke='#bbb' stroke-width='1.2'/>" % (4 + 46 * x, 4 + 46 * y) for x in range(n) for y in range(5))
    for (t, c), (x, y) in zip(P, C):
        s += "<rect x='%d' y='%d' width='42' height='42' rx='5' fill='%s' stroke='#444' stroke-width='1.6'/>" % (6 + 46 * x, 6 + 46 * y, c); w = t.split(" ")
        s += "".join(text(27 + 46 * x, 27 + 46 * y + 4 + (13 * i - 6.5 * (len(w) - 1)), z, 10.5 if len(z) < 7 else 9.2) for i, z in enumerate(w))
    s += "<path d='M356 60V24M356 24l-7 12h14z' fill='#c0392b' stroke='#c0392b' stroke-width='3'/>" + text(356, 80, "N", 18, "middle", "#c0392b")
    return fig(svg_wrap(384, 238, s, "a map of squares with places: " + ", ".join(p[0] for p in P))), [p[0] for p in P], C


def steps(dx, dy):
    L = []
    if dx: L.append("%d %s" % (abs(dx), "east" if dx > 0 else "west"))
    if dy: L.append("%d %s" % (abs(dy), "south" if dy > 0 else "north"))
    return ", ".join(L)


def map_way(r):
    f, P, C = town(r); i, j = r.sample(range(6), 2); dx, dy = C[j][0] - C[i][0], C[j][1] - C[i][1]; k = r.randrange(4)
    if k == 0:
        if not dx or not dy: raise AssertionError
        a = "%s squares" % steps(dx, dy); return mcq(f + "Which way leads from the %s to the %s? (Count squares.)" % (P[i], P[j]), steps(dx, dy), [steps(-dx, dy), steps(dx, -dy), steps(-dx, -dy)], "East is right, west is left, north is up, south is down: <b>%s</b>." % steps(dx, dy))
    if k == 1:
        if not dx and not dy: raise AssertionError
        if dx and dy and abs(dx) != abs(dy): raise AssertionError
        d = {(0, -1): 0, (1, -1): 1, (1, 0): 2, (1, 1): 3, (0, 1): 4, (-1, 1): 5, (-1, 0): 6, (-1, -1): 7}[((dx > 0) - (dx < 0), (dy > 0) - (dy < 0))]; return mcq(f + "In which direction is the %s from the %s?" % (P[j], P[i]), DIR8[d], [DIR8[(d + 4) % 8], DIR8[(d + 2) % 8], DIR8[(d + 1) % 8]], "Stand at the %s and look to the %s: <b>%s</b>." % (P[i], P[j], DIR8[d]))
    if k == 2:
        n = abs(dx) + abs(dy); u = r.choice([100, 200, 50]); 
        if n < 2: raise AssertionError
        g = lambda v: km_(v); return mcq(f + "You may walk only north, south, east and west. Each square is %d m wide. How long is the shortest way from the %s to the %s?" % (u, P[i], P[j]), g(n * u), [g(x) for x in ((n + 1) * u, (n - 1) * u, n * u * 10, (n + 2) * u)], "%s: %d squares. %d × %d m = <b>%s</b>." % (steps(dx, dy).replace(", ", " and "), n, n, u, g(n * u)))
    if not dx and not dy: raise AssertionError
    return mcq(f + "Start at the %s and go %s. Which place do you reach?" % (P[i], steps(dx, dy).replace(", ", " and then ")), "the " + P[j], ["the " + p for m, p in enumerate(P) if m not in (i, j)][:3], "Count the squares with your finger: you reach <b>the %s</b>." % P[j])


def direction(r):
    k = r.randrange(5); K = Kid(r).next(); i = r.randrange(8)
    if k == 0: return mcq("Which direction is opposite to %s?" % DIR8[i], DIR8[(i + 4) % 8], [DIR8[(i + 2) % 8], DIR8[(i + 6) % 8], DIR8[(i + 3) % 8]], "Half a turn away: <b>%s</b>." % DIR8[(i + 4) % 8])
    if k == 1:
        i = r.choice([1, 3, 5, 7]); a, b = DIR8[i - 1], DIR8[(i + 1) % 8]; return mcq("Which direction lies exactly between %s and %s?" % (a, b), DIR8[i], [DIR8[(i + 4) % 8], DIR8[(i + 2) % 8], DIR8[(i + 6) % 8]], "North or south is always named first: <b>%s</b>." % DIR8[i])
    if k == 2:
        i = r.choice([0, 2, 4, 6]); j, t = r.choice([(6, "left"), (2, "right"), (4, "back")]); return mcq("%s stands and looks %s. Which direction is %s?" % (K["n"], DIR8[i], {"left": "on %s left" % K["his"], "right": "on %s right" % K["his"], "back": "behind %s back" % K["his"]}[t]) if "his" in K else "You stand and look %s. Which direction is %s?" % (DIR8[i], {"left": "on your left", "right": "on your right", "back": "behind you"}[t]), DIR8[(i + j) % 8], [DIR8[x] for x in (0, 2, 4, 6) if x != (i + j) % 8], "Clockwise the directions are north, east, south, west. So it is <b>%s</b>." % DIR8[(i + j) % 8])
    if k == 3:
        T = [("Early in the morning you look at the rising sun. Which direction is on your left?", "north", ["south", "west", "east"], "The sun rises in the east. Your left hand points <b>north</b>."), ("In the evening you look at the setting sun. Which direction is on your left?", "south", ["north", "east", "west"], "The sun sets in the west. Your left hand points <b>south</b>."), ("Which state lies in the far west of India?", "Gujarat", ["Assam", "Odisha", "West Bengal"], "<b>Gujarat</b> lies on the western coast."), ("Which state sees the sun first in the morning?", "Arunachal Pradesh", ["Gujarat", "Rajasthan", "Kerala"], "It lies farthest to the east: <b>Arunachal Pradesh</b>."), ("Which sea is to the west of India?", "the Arabian Sea", ["the Bay of Bengal", "the Red Sea", "the Black Sea"], "Mumbai and Goa lie on <b>the Arabian Sea</b>."), ("Which water is to the east of India?", "the Bay of Bengal", ["the Arabian Sea", "the Red Sea", "Chilika Lake"], "Puri and Chennai lie on <b>the Bay of Bengal</b>."), ("Chennai is south of Delhi. In which direction is Delhi from Chennai?", "north", ["south", "east", "west"], "Turn the direction round: <b>north</b>."), ("Mumbai is on the west coast and Kolkata is in the east. Roughly in which direction do you fly from Mumbai to Kolkata?", "east", ["west", "south", "north"], "Kolkata lies to the <b>east</b> of Mumbai."), ("What does the map key (legend) tell you?", "what the symbols mean", ["how old the map is", "who drew the map", "the weather"], "The key explains <b>what the symbols mean</b>."), ("On most maps, which direction is at the top?", "north", ["south", "east", "west"], "<b>North</b>, unless an arrow shows something else."), ("What does a map show?", "a place seen from above", ["a place seen from the front", "a photo of a street", "only mountains"], "A map is like a view from a bird: <b>a place seen from above</b>."), ("On Indian maps, what does blue usually stand for?", "water", ["forest", "roads", "railway lines"], "Rivers, lakes and the sea are blue: <b>water</b>."), ("A black line with small cross lines on a map is", "a railway line", ["a river", "a border of a state", "a footpath"], "The small lines look like sleepers: <b>a railway line</b>."), ("Why does a map need a scale?", "to find real distances", ["to find north", "to weigh things", "to colour the map"], "It tells how long 1 cm is in the real world, <b>to find real distances</b>.")]
        return mcq(*r.choice(T))
    a, b = r.randint(2, 12), r.randint(2, 12); d = r.choice([("north", "south"), ("east", "west")])
    if a == b: raise AssertionError
    w = d[0] if a > b else d[1]; return mcq("%s walks %d steps %s and then %d steps %s. Where is %s now, seen from the start?" % (K["n"], a, d[0], b, d[1], K["he"]), "%d steps %s" % (abs(a - b), w), ["%d steps %s" % (a + b, d[0]), "%d steps %s" % (abs(a - b), d[1] if w == d[0] else d[0]), "%d steps %s" % (abs(a - b) + 1, w)], "The second walk takes back a part of the first: <b>%d steps %s</b>." % (abs(a - b), w))


# ------------------------------------------------------------ Chapter 4: number play
def numplay(r):
    k = r.randrange(7)
    if k == 0:
        a, b = r.randint(100, 9999), r.randint(100, 9999); s = (a + b) % 2; A = "odd" if a % 2 else "even"; B = "odd" if b % 2 else "even"; return mcq("Without adding: is %s + %s even or odd?" % (c_(a), c_(b)), "%s, because %s + %s is %s" % (("odd" if s else "even").capitalize(), A, B, "odd" if s else "even"), ["%s, because %s + %s is %s" % (("even" if s else "odd").capitalize(), A, B, "even" if s else "odd"), "You must add to find out", "Neither"], "Look at the last digits. %s + %s is always <b>%s</b>." % (A.capitalize(), B, "odd" if s else "even"))
    if k == 1:
        n = r.choice([3, 3, 5]); m = r.randint(20, 400); L = [m + i for i in range(-(n // 2), n // 2 + 1)]; s = sum(L); return mcq("The sum of %d numbers in a row (like %s) is %s. Which number is in the middle?" % (n, "4, 5, 6" if n == 3 else "4, 5, 6, 7, 8", c_(s)), m, [m + 1, m - 1, m + 3, s // (n - 1)], "What the smaller ones miss, the larger ones have too much. %s ÷ %d = <b>%d</b>." % (c_(s), n, m))
    if k == 2:
        a, b = r.randint(1, 9), r.randint(0, 9); c = r.randint(0, 9); n = r.choice([3, 4, 5]); v = {3: "%d%d%d" % (a, b, a), 4: "%d%d%d%d" % (a, b, b, a), 5: "%d%d%d%d%d" % (a, b, c, b, a)}[n]; v = int(v); W = [v + 1, v + 10, v - 10 if v > 120 else v + 20, v + 2, v + 100 if n > 3 else v + 11]; W = [x for x in W if str(x) != str(x)[::-1]]; W = W[:3]; P = [c_(x) for x in W + [v]]; r.shuffle(P); return mcq("A palindrome reads the same from both ends, like 1331. Which of these is one: %s?" % "; ".join(P), c_(v), [c_(x) for x in W], "%s backwards is %s again: <b>%s</b>." % (str(v), str(v), c_(v)))
    if k == 3:
        a = r.randint(12, 98); b = int(str(a)[::-1]); s = a + b
        if a % 10 == 0 or a == b or str(s) != str(s)[::-1]: raise AssertionError
        return mcq("Take %d, turn its digits round and add: %d + %d. What do you get?" % (a, a, b), "%d, a palindrome" % s, ["%d, a palindrome" % (s + 11), "%d, not a palindrome" % (s + 10 if str(s + 10) != str(s + 10)[::-1] else s + 1), "%d, not a palindrome" % (s - 1)], "%d + %d = <b>%d, a palindrome</b>." % (a, b, s))
    if k == 4:
        L = r.sample(range(110, 990, 10), 4); d = 2 * r.randint(5, 40); x, y = L[0], L[1]; A = [x + d, L[2]]; B = [x + d // 2 - d // 2, L[2]]
        a, b = r.randrange(200, 900, 10), r.randrange(200, 900, 10); g = r.randrange(20, 200, 20); P, Q = a + b + g, a + b; return mcq("Two trucks carry coconuts: the first %s, the second %s. How many must be moved from the first to the second so that both carry the same?" % (c_(P), c_(Q)), g // 2, [g, g // 2 + 10, g * 2, g // 2 + 5], "The difference is %d. When one moves, the first loses 1 and the second gains 1, so move half: <b>%d</b>." % (g, g // 2))
    if k == 5:
        n = r.randrange(11, 200, 2); return mcq("%d and the next odd number are added. What is the sum?" % n, 2 * n + 2, [2 * n + 1, 2 * n, n + 2, 2 * n + 4], "The next odd number is %d. %d + %d = <b>%d</b>." % (n + 2, n, n + 2, 2 * n + 2))
    D = r.sample(range(1, 10), 4); hi = int("".join(map(str, sorted(D, reverse=True)))); lo = int("".join(map(str, sorted(D)))); return mcq("Make the greatest and the smallest number with the digits %s. What is their difference?" % ", ".join(map(str, D)), c_(hi - lo), [c_(x) for x in (hi - lo + 90, hi - lo - 9, hi - lo + 1000, hi - lo + 9)], "%s − %s = <b>%s</b>." % (c_(hi), c_(lo), c_(hi - lo)))


# ------------------------------------------------------------ Chapter 11: quilts with the same area
def quilt(r):
    n = r.choice([12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 48, 60]); D = [(a, n // a) for a in range(1, int(n ** .5) + 1) if n % a == 0]; P = [2 * (a + b) for a, b in D]; k = r.randrange(5); K = Kid(r).next()
    if k == 0:
        if len(D) < 3: raise AssertionError
        S = r.sample(D, min(4, len(D))); m = min(S, key=lambda t: t[0] + t[1]); t = lambda x: "%d by %d" % x; W = [t(x) for x in S if x != m] + ["They all need the same"]; return mcq("Grandmother sews a quilt from %d square patches. Which shape needs the shortest border?" % n, t(m), W, "%s. The shortest is <b>%s</b>." % (", ".join("%s: %d" % (t(x), 2 * sum(x)) for x in S), t(m)))
    if k == 1:
        a, b = r.choice(D[1:]); return mcq("A quilt has %d rows of %d patches. Each patch is a square with sides of 1 foot. How many feet of border does it need?" % (a, b), 2 * (a + b), [a * b, a + b, 2 * (a + b) + 4, 2 * a + b], "Go all the way round: %d + %d + %d + %d = <b>%d</b> feet." % (b, a, b, a, 2 * (a + b)))
    if k == 2:
        (a, b), (c, d) = r.sample(D, 2); x, y = 2 * (a + b), 2 * (c + d); return mcq("%s has two quilts, %d by %d and %d by %d patches. Which is true?" % (K["n"], a, b, c, d), "Same area, different borders", ["Same border, different areas", "Same area and same border", "Different areas and borders"], "%d × %d = %d and %d × %d = %d, but round them it is %d and %d: <b>same area, different borders</b>." % (a, b, n, c, d, n, x, y))
    if k == 3:
        a, b = r.randint(3, 9), r.randint(3, 9); c, d = a + 1, b - 1
        if a * b == c * d or d < 2: raise AssertionError
        w = "The second, by %d" % (c * d - a * b) if c * d > a * b else "The first, by %d" % (a * b - c * d); v = abs(a * b - c * d); return mcq("Two mats have the same border. The first is %d by %d squares, the second %d by %d. Which has more squares?" % (a, b, c, d), w, ["The first, by %d" % v if w[4] == "s" else "The second, by %d" % v, "Both have the same", "%s, by %d" % (w.split(",")[0], v + 2)], "%d × %d = %d and %d × %d = %d: <b>%s</b>." % (a, b, a * b, c, d, c * d, w[0].lower() + w[1:]))
    a, b = r.randint(4, 12), r.randint(3, 9); m = r.choice([15, 20, 25, 12]); return mcq("A quilt is %d by %d patches. One patch needs ₹%d of cloth. How much does the cloth cost?" % (a, b, m), "₹%s" % c_(a * b * m), ["₹%s" % c_(x) for x in (2 * (a + b) * m, (a + b) * m, a * b * m + m, a * b + m)], "%d × %d = %d patches. %d × ₹%d = <b>₹%s</b>." % (a, b, a * b, a * b, m, c_(a * b * m)))


# ------------------------------------------------------------ Chapters 2, 4, 6, 9, 15: fractions, travel, dairy, coconuts, pictures of data
def F(a, b): return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (a, b)


def mix(a, b): return "%d" % (a // b) if a % b == 0 else (("%d " % (a // b) if a > b else "") + F(a % b, b))


def frac_line(r):
    b = r.choice([2, 3, 4, 5, 6, 8, 10]); top = r.choice([1, 2, 3]) if b < 6 else r.choice([1, 2]); k = r.randint(1, top * b - 1); W = 440
    if k % b == 0: raise AssertionError
    g = gcd(k, b); x = lambda i: 20 + (W - 40) * i / (top * b)
    s = "<path d='M12 46H%d' stroke='#333' stroke-width='2.4'/>" % (W - 12) + "".join("<path d='M%.1f %dV%d' stroke='#333' stroke-width='%s'/>" % (x(i), 36 if i % b == 0 else 40, 56 if i % b == 0 else 52, 2.6 if i % b == 0 else 1.6) + (text(x(i), 76, str(i // b), 17) if i % b == 0 else "") for i in range(top * b + 1))
    s += "<path d='M%.1f 34l-8 -16h16z' fill='#c0392b'/>" % x(k); q = r.choice(["Which number does the red arrow show?", "An ant stops at the red arrow. At which number is it?", "Where on the number line is the arrow?"])
    C = [z for z in (mix(k + 1, b), mix(k - 1, b) if k > 1 else mix(k + 2, b), mix(k, b + 1) if k % (b + 1) else mix(k + 2, b), mix(k + b, b))]
    return mcq(fig(svg_wrap(W, 86, s, "a number line with equal parts and an arrow")) + q, mix(k, b), C, "Each whole is cut into %d equal parts, so one step is %s. The arrow is at <b>%s</b>." % (b, F(1, b), mix(k, b)))


def frac_of(r):
    a, b = r.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6), (3, 8), (5, 8), (3, 10), (7, 10)]); n = b * r.randint(2, 12); v = n // b * a; K = Kid(r).next(); k = r.randrange(5)
    if k == 0:
        t = r.choice(["mangoes in a crate", "children in a class", "marbles in a tin", "beads on a string", "bangles in a box", "stamps in an album", "pages in a book", "steps of a ghat"]); return mcq("There are %d %s. How many are %s of them?" % (n, t, F(a, b)), v, [n // b if a > 1 else n // b + 1, n - v if n - v != v else v + 2, v + b, v - 1], "%d ÷ %d = %d%s = <b>%d</b>." % (n, b, n // b, "" if a == 1 else ", and %d × %d" % (a, n // b), v) if a > 1 else "%d ÷ %d = <b>%d</b>." % (n, b, v))
    if k == 1: return mcq("%s has walked %s of the way. The whole way is %d km. How far is still left?" % (K["n"], F(a, b), n), "%d km" % (n - v), ["%d km" % x for x in (v if v != n - v else v + 1, n - v + 1, n // b if n // b != n - v else n - v + 2, n)], "%s of %d km is %d km. %d − %d = <b>%d km</b>." % (F(a, b), n, v, n, v, n - v))
    if k == 2:
        if a == 1: raise AssertionError
        return mcq("%s of a number is %d. What is the number?" % (F(a, b), v), n, [v * b, v + b, n + b, v // a if v // a != n else n + 1], "%d parts are %d, so one part is %d. %d parts: %d × %d = <b>%d</b>." % (a, v, v // a, b, b, v // a, n))
    if k == 3:
        c = r.randint(1, a) if a > 1 else 1; m = r.choice([2, 3, 4, 5]); return mcq("%s ate %s of a paratha. The same paratha is cut into %d equal pieces. How many pieces are that?" % (K["n"], F(a, b), b * m), a * m, [a, a * m + 1, b * m - a * m if b != 2 * a else a * m + 2, m], "%s = %s: <b>%d</b> pieces." % (F(a, b), F(a * m, b * m), a * m))
    w = r.randint(1, 5); c = r.randint(1, b - 1); return mcq("Rotis are cut into %s. %s has %d whole roti%s and %d piece%s more. How many pieces is that, if all are cut?" % ({2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 8: "eighths", 10: "tenths"}[b], K["n"], w, "" if w == 1 else "s", c, "" if c == 1 else "s"), w * b + c, [w + c, w * b, w * b + c + 1, w * c + b], "%d × %d + %d = <b>%d</b>: %s = %s." % (w, b, c, w * b + c, mix(w * b + c, b), F(w * b + c, b)))


def travel(r):
    K = Kid(r).next(); k = r.randrange(6)
    if k == 0:
        a, b = r.randint(1200, 18900), r.randint(1200, 9900); w = r.choice(["Vande Bharat trains", "state buses", "ferries", "metro trains"]); return mcq("In the morning %s people travel by %s, in the evening %s. How many is that in all?" % (c_(a), w, c_(b)), a + b, [a + b + 1000, a + b - 100, abs(a - b) + 10, a + b + 10], "%s + %s = <b>%s</b>." % (c_(a), c_(b), c_(a + b)))
    if k == 1:
        a = r.randint(12000, 60000); b = r.randint(1100, a - 1500); w = r.choice(["seats", "tickets", "places"]); return mcq("A long-distance service has %s %s. %s are already booked. How many are free?" % (c_(a), w, c_(b)), a - b, [a - b + 1000, a - b - 100, a + b if a + b < 99999 else a - b + 100, a - b + 10], "%s − %s = <b>%s</b>." % (c_(a), c_(b), c_(a - b)))
    if k == 2:
        a, b, c = [r.randint(180, 2400) for _ in range(3)]; return mcq("%s’s uncle drives a truck. On three trips he covers %s km, %s km and %s km. How far is that together?" % (K["n"], c_(a), c_(b), c_(c)), c_(a + b + c) + " km", [c_(x) + " km" for x in (a + b + c + 100, a + b, a + b + c - 10, a + b + c + 1000)], "%s + %s = %s, and %s + %s = <b>%s km</b>." % (c_(a), c_(b), c_(a + b), c_(a + b), c_(c), c_(a + b + c)))
    if k == 3:
        a, d = r.randint(12000, 78000), r.randint(150, 2900); return mcq("The odometer of a taxi showed %s km in the morning and %s km a few weeks later. How far did it go?" % (c_(a), c_(a + d)), c_(d) + " km", [c_(x) + " km" for x in (d + 100, d + 1000, d - 10, 2 * d)], "%s − %s = <b>%s km</b>." % (c_(a + d), c_(a), c_(d)))
    if k == 4:
        t, c, s = r.randrange(1200, 4800, 10), r.randrange(1100, 5200, 10), r.randrange(300, 1900, 10); return mcq("A family trip: train ₹%s, hotel ₹%s and food ₹%s. They have ₹15,000. How much is left?" % (c_(t), c_(c), c_(s)), "₹" + c_(15000 - t - c - s), ["₹" + c_(x) for x in (15000 - t - c, t + c + s, 15000 - t - c - s + 1000, 15000 - t - c - s - 10)], "%s + %s + %s = %s. 15,000 − %s = <b>₹%s</b>." % (c_(t), c_(c), c_(s), c_(t + c + s), c_(t + c + s), c_(15000 - t - c - s)))
    a, b = r.randint(21000, 60000), r.randint(21000, 60000); x, y = round(a, -3), round(b, -3); s = r.choice("+−"); 
    if s == "−" and x <= y: a, b, x, y = b, a, y, x
    if x == y or a % 1000 == 500 or b % 1000 == 500: raise AssertionError
    v = x + y if s == "+" else x - y; return mcq("About how much is %s %s %s? Round both numbers to the nearest thousand." % (c_(a), s, c_(b)), v, [v + 1000, v - 1000 if v > 1000 else v + 2000, v + 10000, v + 100], "%s %s %s = <b>%s</b>." % (c_(x), s, c_(y), c_(v)))


def dairy(r):
    K = Kid(r).next(); k = r.randrange(7)
    if k == 0:
        n, m = r.randint(12, 48), r.randint(11, 29); w = r.choice(["cans of milk, each with %d litres", "crates of lassi, each with %d packets", "boxes of peda, each with %d pieces", "trays of dahi cups, each with %d cups"]) % m; return mcq("The cooperative loads %d %s. How many %s is that?" % (n, w, w.split()[-1]), n * m, [n * m + n, n * m - m, n + m, n * (m // 10 + m % 10) if n * (m // 10 + m % 10) != n * m else n * m + 10], "%d × %d = %d × %d + %d × %d = %s + %s = <b>%s</b>." % (n, m, n, m // 10 * 10, n, m % 10, c_(n * (m // 10 * 10)), c_(n * (m % 10)), c_(n * m)))
    if k == 1:
        n, d = r.randint(6, 18), r.choice([7, 30, 15, 10, 28]); return mcq("A buffalo gives %d litres of milk a day. How much is that in %d days?" % (n, d), "%s litres" % c_(n * d), ["%s litres" % c_(x) for x in (n * d + n, n + d, n * d - d, n * d + 10)], "%d × %d = <b>%s litres</b>." % (n, d, c_(n * d)))
    if k == 2:
        a, b = r.choice([14, 16, 18, 12, 24, 22, 26, 28, 32, 34, 36, 46, 48]), r.choice([5, 15, 25, 35, 45]); return mcq("%s doubles and halves: %d × %d is the same as …" % (K["n"], a, b), "%d × %d" % (a // 2, 2 * b), ["%d × %d" % (a // 2, b), "%d × %d" % (2 * a, 2 * b), "%d × %d" % (a - 2, b + 2)], "One number is halved, the other one is doubled: <b>%d × %d</b> = %s." % (a // 2, 2 * b, c_(a * b)))
    if k == 3:
        a, b = r.choice([19, 29, 39, 49, 99, 21, 31, 101, 98]), r.randint(6, 48); R = round(a, -1) if a < 98 else 100; d = a - R; return mcq("Use a number close by: %d × %d = ?" % (a, b), a * b, [R * b, R * b - d * b, a * b + 10, a * b + b * 2 if d < 0 else a * b + 2 * b], "%d × %d = %s, and %s %d × %d: <b>%s</b>." % (R, b, c_(R * b), "take away" if d < 0 else "add", abs(d), b, c_(a * b)))
    if k == 4:
        m, p = r.randint(8, 45), r.choice([56, 58, 60, 62, 64, 66, 68, 72]); return mcq("A tea stall buys %d litres of milk at ₹%d a litre. What does it pay?" % (m, p), "₹%s" % c_(m * p), ["₹%s" % c_(x) for x in (m * p + p, m + p, m * p - 10, m * p + 100)], "%d × ₹%d = <b>₹%s</b>." % (m, p, c_(m * p)))
    if k == 5:
        g = r.randint(3, 20); l = r.choice([20, 22, 25, 18]); return mcq("About %d litres of cow’s milk give 1 kg of ghee. How much milk is needed for %d kg of ghee?" % (l, g), "%s litres" % c_(l * g), ["%s litres" % c_(x) for x in (l + g, l * g + l, l * g - g, l * g * 10)], "%d × %d = <b>%s litres</b>." % (g, l, c_(l * g)))
    a, b, m = r.randint(3, 9), r.randint(4, 12), r.randint(6, 15); return mcq("The milk van stops at %d villages. In each village %d families give %d litres each. How much milk is in the van at the end?" % (a, b, m), "%s litres" % c_(a * b * m), ["%s litres" % c_(x) for x in (a * b + m, (a + b) * m, a * b * m + m, b * m)], "%d × %d = %d families. %d × %d = <b>%s litres</b>." % (a, b, a * b, a * b, m, c_(a * b * m)))


def coco(r):
    K = Kid(r).next(); k = r.randrange(7); d = r.randint(3, 12); q = r.randint(12, 125)
    if k == 0:
        t = r.choice(["sacks", "baskets", "rows", "boats", "lorries", "heaps"]); return mcq("%s coconuts are shared equally among %d %s. How many go into each?" % (c_(d * q), d, t), q, [q + 1, q - 1, q + 10, q * 10 if q < 60 else q // 10], "%s ÷ %d = <b>%s</b>, because %d × %d = %s." % (c_(d * q), d, q, d, q, c_(d * q)))
    if k == 1:
        m = r.randint(1, d - 1); n = d * q + m; return mcq("%s coconuts are packed, %d to a sack. How many full sacks are there and how many coconuts are left?" % (c_(n), d), "%d sacks, %d left" % (q, m), ["%d sacks, %d left" % x for x in ((q + 1, m), (q, m + 1 if m + 1 < d else m - 1 if m > 1 else m + 2), (q - 1, m), (q + 10, m))], "%d × %d = %s, and %s − %s = %d: <b>%d sacks, %d left</b>." % (d, q, c_(d * q), c_(n), c_(d * q), m, q, m))
    if k == 2:
        m = r.randint(1, d - 1); n = d * q + m; return mcq("%d people fit into a boat on the backwaters. How many boats do %s people need at least?" % (d, c_(n)), q + 1, [q, q + 2, m if m not in (q, q + 1) else q + 3, q - 1], "%d boats carry %s people, %d still waiting. One more boat: <b>%d</b>." % (q, c_(d * q), m, q + 1))
    if k == 3:
        m = r.randint(0, d - 1); n = d * q + m; return mcq("When a number is divided by %d, the quotient is %d and the remainder is %d. What is the number?" % (d, q, m), n, [d * q - m if m else d * q + d, d * (q + m) if m else d * q - d, n + 1, q + d + m], "%d × %d + %d = <b>%s</b>." % (d, q, m, c_(n)))
    if k == 4:
        w = r.choice(["dividend", "divisor", "quotient"]); m = r.randint(1, d - 1); n = d * q + m; V = {"dividend": n, "divisor": d, "quotient": q, "remainder": m}
        if len(set(V.values())) < 4: raise AssertionError
        return mcq("%s coconuts, %d to a sack: %d sacks are full and %d coconuts are left. Which number is the %s?" % (c_(n), d, q, m, w), V[w], [V[x] for x in V if x != w], "The dividend %s is divided by the divisor %d. The quotient is %d and the remainder %d. So the %s is <b>%s</b>." % (c_(n), d, q, m, w, c_(V[w])))
    if k == 5:
        o = r.randint(12, 40); p = r.randint(12, 60); return mcq("%d × %d = %s. What is %s ÷ %d?" % (o, p, c_(o * p), c_(o * p), o), p, [o if o != p else o + 1, p + 1, p * 10, p - 1], "Division undoes multiplication: <b>%d</b>." % p)
    t, n = r.choice([(4, 12), (5, 20), (6, 15), (8, 25), (10, 12), (12, 15), (15, 20)]); y = r.randint(3, 9); return mcq("A palm gives about %d coconuts a year. %s’s family needs %s coconuts for the oil press. How many palms is that?" % (t * 10, K["n"], c_(t * 10 * y * 2)), 2 * y, [2 * y + 1, y, 2 * y - 1, 20 * y], "%s ÷ %d = <b>%d</b>." % (c_(t * 20 * y), t * 10, 2 * y))


SETS = [("Trees planted", ["neem", "peepal", "mango", "gulmohar"], "trees"), ("Books read in a month", ["Anu", "Bala", "Chitra", "Dev"], "books"), ("Kites sold on Makar Sankranti", ["red", "green", "yellow", "blue"], "kites"), ("How children come to school", ["on foot", "by cycle", "by bus", "by auto"], "children"), ("Favourite games", ["kabaddi", "cricket", "kho-kho", "football"], "votes"), ("Diyas made", ["Class 2", "Class 3", "Class 4", "Class 5"], "diyas"), ("Birds seen in one hour", ["sparrow", "myna", "crow", "parrot"], "birds"), ("Languages spoken at home", ["Hindi", "Tamil", "Bangla", "Marathi"], "families")]


def picto(r):
    t, N, u = r.choice(SETS); key = r.choice([2, 4, 5, 10, 20, 100]); H = [r.randint(3, 13) for _ in N]
    if u in ("books", "birds", "votes") and key > 10: key = 10
    if key % 2: H = [h // 2 * 2 for h in H]
    V = [h * key // 2 for h in H]
    if len(set(V)) < 4: raise AssertionError
    s = text(10, 20, t, 15, "start"); c = r.choice(COL)[1]
    for i, (n, h) in enumerate(zip(N, H)):
        s += text(112, 50 + 32 * i, n, 14, "end")
        for j in range((h + 1) // 2):
            half = j == h // 2; X = 134 + 30 * j; Y = 45 + 32 * i
            s += ("<path d='M%d %dA11 11 0 0 0 %d %dZ' fill='%s' stroke='#333' stroke-width='1.6'/>" % (X, Y - 11, X, Y + 11, c)) if half else "<circle cx='%d' cy='%d' r='11' fill='%s' stroke='#333' stroke-width='1.6'/>" % (X, Y, c)
    s += "<circle cx='130' cy='178' r='9' fill='%s' stroke='#333' stroke-width='1.5'/>" % c + text(146, 183, "= %d %s" % (key, u), 14, "start"); f = fig(svg_wrap(350, 194, s, "a pictograph: " + t)); i, j = r.sample(range(4), 2); k = r.randrange(5)
    if k == 0: return mcq(f + "How many %s does the row “%s” show?" % (u, N[i]), V[i], [H[i] // 2 + H[i] % 2, V[i] + key, V[i] + (key // 2 or 1), H[i] * key, V[i] - key if V[i] > key else V[i] + 2 * key], "%s circles × %d = <b>%d</b>." % ("%d and a half" % (H[i] // 2) if H[i] % 2 else H[i] // 2, key, V[i]))
    if k == 1:
        a, b = (i, j) if V[i] > V[j] else (j, i); return mcq(f + "How many more %s are in the row “%s” than in “%s”?" % (u, N[a], N[b]), V[a] - V[b], [V[a] + V[b], V[a] - V[b] + key, V[a], V[b] + 1], "%d − %d = <b>%d</b>." % (V[a], V[b], V[a] - V[b]))
    if k == 2: return mcq(f + "How many %s are there in all?" % u, sum(V), [sum(V) + key, sum(V) - key, sum(V) + 2 * key, sum(H)], "%s = <b>%d</b>." % (" + ".join(map(str, V)), sum(V)))
    if k == 3:
        m = max(range(4), key=lambda z: V[z]) if r.random() < .5 else min(range(4), key=lambda z: V[z]); return mcq(f + "Which row shows the %s %s?" % ("most" if V[m] == max(V) else "fewest", u), N[m], [N[z] for z in range(4) if z != m], "Count the circles, half circles too: <b>%s</b>, with %d." % (N[m], V[m]))
    n = r.randint(2, 6) * key; return mcq(f + "A new row must show %d %s. How many circles are needed?" % (n, u), n // key, [n // key + 1, n, n // key * 2, n // key + 3], "%d ÷ %d = <b>%d</b>." % (n, key, n // key))


def daychart(r):
    """how a child spends 24 hours, as a bar graph"""
    K = Kid(r).next(); T = ["sleep", "school", "play", "study", "meals", "rest"]; sl, sc = r.choice([8, 9, 10]), r.choice([5, 6, 7]); A = [sl, sc, r.choice([2, 3]), r.choice([1, 2]), r.choice([1, 2])]; A.append(24 - sum(A))
    if not 1 <= A[-1] <= 6: raise AssertionError
    s = "".join("<path d='M40 %dH372' stroke='#ddd' stroke-width='1.2'/>" % (170 - 14 * y) + text(32, 175 - 14 * y, str(y), 12, "end") for y in range(0, 11, 2)) + "".join("<rect x='%d' y='%d' width='34' height='%d' fill='#ee8b2d' stroke='#333' stroke-width='1.6'/>" % (52 + 54 * i, 170 - 14 * v, 14 * v) + text(69 + 54 * i, 188, t, 13) for i, (t, v) in enumerate(zip(T, A))) + "<path d='M40 20V170H372' stroke='#333' stroke-width='2' fill='none'/>" + text(44, 14, "hours", 13, "start")
    f = fig(svg_wrap(380, 196, s, "a bar graph of the hours of one day")) + "%s’s day in hours. " % K["n"]; i, j = r.sample(range(6), 2); k = r.randrange(5)
    if k == 0: return mcq(f + "How many hours go to %s?" % T[i], A[i], [A[i] + 1, A[i] - 1 if A[i] > 1 else A[i] + 3, A[i] + 2], "The bar for %s ends at <b>%d</b>." % (T[i], A[i]))
    if k == 1:
        if A[i] == A[j]: raise AssertionError
        a, b = (i, j) if A[i] > A[j] else (j, i); return mcq(f + "How many hours more go to %s than to %s?" % (T[a], T[b]), A[a] - A[b], [A[a] + A[b], A[a] - A[b] + 1, A[a] - A[b] + 2, A[a]], "%d − %d = <b>%d</b>." % (A[a], A[b], A[a] - A[b]))
    if k == 2: return mcq(f + "All bars together must make …", "24 hours", ["12 hours", "10 hours", "60 hours"], "%s = <b>24 hours</b>, one whole day." % " + ".join(map(str, A)))
    if k == 3: return mcq(f + "How many hours are %s and %s together?" % (T[i], T[j]), A[i] + A[j], [A[i] + A[j] + 1, abs(A[i] - A[j]) or A[i] + A[j] + 3, A[i] + A[j] + 2, A[i] + A[j] - 1], "%d + %d = <b>%d</b>." % (A[i], A[j], A[i] + A[j]))
    return mcq(f + "How many hours a week go to %s, if every day is like this one?" % T[i], 7 * A[i], [5 * A[i], A[i] + 7, 7 * A[i] + 7, 24 * A[i]], "7 × %d = <b>%d</b>." % (A[i], 7 * A[i]))


def only(f, pat, no=False):
    """keep only the questions of maker f that match a pattern (or do not match, with no=True)"""
    import re
    def g(r):
        for _ in range(60):
            x = f(r)
            if bool(re.search(pat, x["q"])) != no: return x
        raise AssertionError
    g.__name__ = f.__name__ + "_only"; return g


ALL = [frac_line, frac_of, travel, dairy, coco, picto, daychart, turn_name, turn_which, clock_turn, wheel, face, turn_fact, turn_add, conv5, feet, cmp5, trip5, fit, fit_fact, tangram, weave, tile_grow, conv_w, about_w, weights, hundred, story_w, rot_n, which_sym, turn_grid, letters, conv_s, race, feel, clk, jump, meet, factors5, mult_fact, map_way, direction, numplay, quilt]
if __name__ == "__main__":
    import random, re
    for f in ALL:
        r = random.Random(5); s = {}; bad = 0
        for _ in range(2500):
            try: x = f(r)
            except AssertionError: bad += 1; continue
            if not x: bad += 1; continue
            assert len(set(x["c"])) == 4, (f.__name__, x); s[x["q"]] = x
        print(f.__name__, len(s), bad)
