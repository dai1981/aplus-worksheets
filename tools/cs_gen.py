# -*- coding: utf-8 -*-
"""
Question generators for computing worksheets (primary): robot grid, steps in order, repeats, branching trees,
spreadsheets, flowcharts. Each generator is fn(R, ...) -> item or None (None = draw again).
"""
from cs_common import it, nq, sq, up1
from ws_common import svg_wrap, text, line, GREEN, BLUE, RED, INK, FILL, GRAY
import cs_code as C

LET = "ABCD"
DIRS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
ARW = {"U": "↑", "D": "↓", "L": "←", "R": "→"}
TURN_R = {"U": "R", "R": "D", "D": "L", "L": "U"}
TURN_L = {v: k for k, v in TURN_R.items()}


# ------------------------------------------------------------ robot grid
def robot(cx, cy, s, face=None):
    h = s * 0.36
    g = ("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='6' fill='%s' stroke='%s' stroke-width='2'/>"
         % (cx - h, cy - h, 2 * h, 2 * h, "#7fb3e6", BLUE))
    g += "<circle cx='%.1f' cy='%.1f' r='3' fill='%s'/><circle cx='%.1f' cy='%.1f' r='3' fill='%s'/>" % (cx - h / 2.5, cy - h / 4, INK, cx + h / 2.5, cy - h / 4, INK)
    if face:
        dx, dy = DIRS[face]
        tx, ty = cx + dx * (h + 7), cy + dy * (h + 7)
        px, py = -dy, dx
        g += "<path d='M%.1f %.1f L%.1f %.1f L%.1f %.1f Z' fill='%s'/>" % (
            tx + dx * 6, ty + dy * 6, tx + px * 6, ty + py * 6, tx - px * 6, ty - py * 6, RED)
    return g


def star(cx, cy, r):
    import math
    p = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        p.append("%.1f %.1f" % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return "<path d='M%s Z' fill='#f2b705' stroke='#b8860b' stroke-width='1.5'/>" % " L".join(p)


def grid_svg(W, H, rb=None, face=None, goal=None, marks=None, label="robot grid"):
    s = 44
    x0, y0 = 10, 10
    b = []
    for i in range(W):
        for j in range(H):
            b.append("<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#9aa5b1' stroke-width='1.5'/>"
                     % (x0 + i * s, y0 + j * s, s, s, "#f6faf7" if (i + j) % 2 else "#ffffff"))
    for (i, j), lab in sorted((marks or {}).items()):
        b.append("<circle cx='%d' cy='%d' r='14' fill='%s'/>" % (x0 + i * s + s / 2, y0 + j * s + s / 2, FILL))
        b.append(text(x0 + i * s + s / 2, y0 + j * s + s / 2 + 6, lab, 17, col=GREEN))
    if goal:
        b.append(star(x0 + goal[0] * s + s / 2, y0 + goal[1] * s + s / 2, 15))
    if rb:
        b.append(robot(x0 + rb[0] * s + s / 2, y0 + rb[1] * s + s / 2, s, face))
    return svg_wrap(x0 * 2 + W * s, y0 * 2 + H * s, "".join(b), label)


def walk_abs(p, moves, W, H):
    x, y = p
    for m in moves:
        dx, dy = DIRS[m]
        x, y = x + dx, y + dy
        if not (0 <= x < W and 0 <= y < H):
            return None
    return (x, y)


def abs_text(moves):
    return " ".join(ARW[m] for m in moves)


def rand_abs(R, W, H, n_seg=(2, 3), seg=(1, 3)):
    for _ in range(50):
        p = (R.randrange(W), R.randrange(H))
        moves = []
        last = None
        for _ in range(R.randint(*n_seg)):
            d = R.choice([x for x in "UDLR" if x != last and (last is None or DIRS[x] != tuple(-v for v in DIRS[last]))])
            moves += [d] * R.randint(*seg)
            last = d
        e = walk_abs(p, moves, W, H)
        if e and e != p:
            return p, moves, e
    return None


def robot_where(R, W=5, H=4):
    """arrows (absolute moves): where does the robot stop? cells A-D"""
    r = rand_abs(R, W, H)
    if not r:
        return None
    p, moves, e = r
    cand = set()
    for i in range(len(moves)):                       # one arrow too few / too many / the other way
        for alt in (moves[:i] + moves[i + 1:], moves[:i] + [moves[i]] + moves[i:],
                    moves[:i] + [{"U": "D", "D": "U", "L": "R", "R": "L"}[moves[i]]] + moves[i + 1:]):
            q = walk_abs(p, alt, W, H)
            if q and q != e and q != p:
                cand.add(q)
    cand = sorted(cand)
    if len(cand) < 3:
        return None
    wrong = R.sample(cand, 3)
    cells = [e] + wrong
    R.shuffle(cells)
    marks = {c: LET[i] for i, c in enumerate(cells)}
    q = ("<div class='qfig'>%s</div>The robot follows the arrows: <b>%s</b><br>Where does it stop?"
         % (grid_svg(W, H, p, None, None, marks), abs_text(moves)))
    return it(q, "Box " + marks[e], ["Box " + marks[c] for c in wrong],
              "Move one square for each arrow: %s. The robot stops on box %s." % (abs_text(moves), marks[e]))


def shortest(p, g):
    dx, dy = g[0] - p[0], g[1] - p[1]
    return ["R" if dx > 0 else "L"] * abs(dx), ["D" if dy > 0 else "U"] * abs(dy)


def robot_which(R, W=5, H=4):
    """which arrows take the robot to the star?"""
    for _ in range(30):
        p = (R.randrange(W), R.randrange(H))
        g = (R.randrange(W), R.randrange(H))
        a, b = shortest(p, g)
        if len(a) + len(b) >= 3 and a and b:
            break
    else:
        return None
    good = a + b if R.random() < 0.5 else b + a
    wrongs = []
    for alt in (good[:-1], good + [good[-1]], [{"U": "D", "D": "U", "L": "R", "R": "L"}[m] if m in b else m for m in good],
                [{"U": "D", "D": "U", "L": "R", "R": "L"}[m] if m in a else m for m in good], a[:-1] + b + b[:1]):
        if alt and walk_abs(p, alt, W, H) != g and abs_text(alt) not in [abs_text(w) for w in wrongs]:
            wrongs.append(alt)
    if len(wrongs) < 3:
        return None
    q = "<div class='qfig'>%s</div>Which arrows take the robot to the star?" % grid_svg(W, H, p, None, g)
    return it(q, abs_text(good), [abs_text(w) for w in R.sample(wrongs, 3)],
              "Count the squares: %d %s and %d %s." % (len(a), "across" if a else "", len(b), "up or down" if b else ""))


def robot_count(R, W=5, H=4):
    """how many arrows (a straight line)?"""
    for _ in range(30):
        p = (R.randrange(W), R.randrange(H))
        d = R.choice("UDLR")
        n = R.randint(2, 4)
        g = walk_abs(p, [d] * n, W, H)
        if g:
            break
    else:
        return None
    q = "<div class='qfig'>%s</div>The robot moves %s. How many %s arrows does it need to reach the star?" % (
        grid_svg(W, H, p, None, g), {"U": "up", "D": "down", "L": "left", "R": "right"}[d], ARW[d])
    return nq(q, n, [n - 1, n + 1, n + 2, n - 2], "", "Count the squares between the robot and the star: %d." % n)


def robot_bug(R, W=5, H=4):
    """one arrow is wrong: which one?"""
    for _ in range(40):
        p = (R.randrange(W), R.randrange(H))
        g = (R.randrange(W), R.randrange(H))
        a, b = shortest(p, g)
        if a and b and 3 <= len(a) + len(b) <= 5:
            break
    else:
        return None
    good = a + b
    i = R.randrange(len(good))
    opp = {"U": "D", "D": "U", "L": "R", "R": "L"}
    bad = good[:i] + [opp[good[i]]] + good[i + 1:]
    if walk_abs(p, bad, W, H) is None:
        return None
    q = ("<div class='qfig'>%s</div>These arrows should take the robot to the star, but one arrow is wrong:<br><b>%s</b><br>Which arrow is wrong?"
         % (grid_svg(W, H, p, None, g), "　".join("%d: %s" % (k + 1, ARW[m]) for k, m in enumerate(bad))))
    nth = ["1st", "2nd", "3rd", "4th", "5th"]
    w = [nth[k] for k in range(len(bad)) if k != i]
    if len(w) < 3:
        return None
    return it(q, "the %s arrow" % nth[i], ["the %s arrow" % x for x in R.sample(w, 3)],
              "Arrow %d should be %s, not %s. Fixing a mistake in an algorithm is called debugging." % (i + 1, ARW[good[i]], ARW[bad[i]]))


# relative moves: forward n, turn left, turn right
def walk_rel(p, face, prog, W, H):
    x, y = p
    f = face
    for c in prog:
        if c == "TR":
            f = TURN_R[f]
        elif c == "TL":
            f = TURN_L[f]
        else:
            for _ in range(c):
                dx, dy = DIRS[f]
                x, y = x + dx, y + dy
                if not (0 <= x < W and 0 <= y < H):
                    return None
    return (x, y)


def rel_text(prog):
    return ", ".join("turn right" if c == "TR" else "turn left" if c == "TL" else "forward %d" % c for c in prog)


def robot_rel(R, W=5, H=4):
    """robot facing a way: forward / turn left / turn right. Where does it stop?"""
    for _ in range(60):
        p = (R.randrange(W), R.randrange(H))
        f = R.choice("UDLR")
        prog = [R.randint(1, 3)]
        for _ in range(R.randint(1, 2)):
            prog += [R.choice(["TR", "TL"]), R.randint(1, 3)]
        e = walk_rel(p, f, prog, W, H)
        if e and e != p:
            break
    else:
        return None
    cand = set()
    swap = {"TR": "TL", "TL": "TR"}
    for i, c in enumerate(prog):
        alts = [prog[:i] + [swap[c]] + prog[i + 1:]] if c in swap else [prog[:i] + [c + 1] + prog[i + 1:], prog[:i] + [max(1, c - 1)] + prog[i + 1:]]
        for alt in alts:
            q = walk_rel(p, f, alt, W, H)
            if q and q != e and q != p:
                cand.add(q)
    if len(cand) < 3:
        return None
    wrong = R.sample(sorted(cand), 3)
    cells = [e] + wrong
    R.shuffle(cells)
    marks = {c: LET[i] for i, c in enumerate(cells)}
    q = ("<div class='qfig'>%s</div>The robot is facing the red arrow. It follows this program:<br><b>%s</b><br>Where does it stop?"
         % (grid_svg(W, H, p, f, None, marks), rel_text(prog)))
    return it(q, "Box " + marks[e], ["Box " + marks[c] for c in wrong],
              "Turns change the way the robot faces; only “forward” moves it. It stops on box %s." % marks[e])


def robot_repeat(R):
    """which program with a repeat does the same as these arrows?"""
    d1 = R.choice("UDLR")
    n1 = R.randint(3, 5)
    d2 = R.choice([x for x in "UDLR" if x not in (d1, {"U": "D", "D": "U", "L": "R", "R": "L"}[d1])])
    n2 = R.randint(2, 4)
    moves = [d1] * n1 + [d2] * n2
    good = "repeat %d times: %s, then repeat %d times: %s" % (n1, ARW[d1], n2, ARW[d2])
    w = ["repeat %d times: %s, then repeat %d times: %s" % (n1 + 1, ARW[d1], n2, ARW[d2]),
         "repeat %d times: %s, then repeat %d times: %s" % (n1, ARW[d1], n2 - 1, ARW[d2]),
         "repeat %d times: %s, then repeat %d times: %s" % (n2, ARW[d1], n1, ARW[d2]),
         "repeat %d times: %s %s" % (n1 + n2, ARW[d1], ARW[d2])]
    return sq("Which program does the same as these arrows?<br><b>%s</b>" % abs_text(moves), good, R.sample(w, 3),
              "There are %d × %s and then %d × %s. A repeat (loop) makes the program shorter." % (n1, ARW[d1], n2, ARW[d2]))


# ------------------------------------------------------------ steps in order (algorithms)
ROUTINES = {
    "brush your teeth": ["Put toothpaste on the brush", "Brush all your teeth", "Rinse your mouth", "Wash the brush"],
    "wash your hands": ["Turn on the tap", "Put soap on your hands", "Rub your hands together", "Rinse off the soap", "Dry your hands"],
    "make a jam sandwich": ["Take two slices of bread", "Spread butter on the bread", "Spread jam on one slice", "Put the slices together", "Cut the sandwich in half"],
    "plant a seed": ["Fill a pot with soil", "Make a small hole", "Put the seed in the hole", "Cover the seed with soil", "Water the pot"],
    "get dressed for school": ["Put on your pants", "Put on your shirt", "Put on your socks", "Put on your shoes", "Put on your coat"],
    "post a letter": ["Write the letter", "Put it in an envelope", "Write the address", "Stick on a stamp", "Put it in the post box"],
    "make a cup of tea": ["Fill the kettle with water", "Boil the water", "Put a tea bag in the cup", "Pour in the hot water", "Take out the tea bag"],
    "cross the road": ["Stop at the kerb", "Look right and left", "Listen for cars", "Wait until it is clear", "Walk straight across"],
    "build a snowman": ["Roll a big snowball", "Roll a smaller snowball", "Put the small ball on top", "Add eyes and a nose", "Add a scarf"],
    "bake cupcakes": ["Mix the butter and sugar", "Add the eggs and flour", "Spoon the mix into cases", "Bake them in the oven", "Let them cool"],
    "draw a house": ["Draw a square", "Draw a triangle on top", "Draw a door", "Draw two windows", "Colour it in"],
    "feed a pet fish": ["Check the fish tank", "Open the food tub", "Take a small pinch of food", "Sprinkle it on the water", "Close the tub"],
}


def lc(s):
    return s[:1].lower() + s[1:]


def steps_first(R):
    name = R.choice(sorted(ROUTINES))
    st = ROUTINES[name]
    first = R.random() < 0.5
    a = st[0] if first else st[-1]
    w = [x for x in st if x != a]
    return it("You want to %s. Which step comes %s?" % (name, "first" if first else "last"), a, R.sample(w, 3),
              "The steps in order: %s." % " → ".join(lc(x) for x in st))


def steps_next(R):
    name = R.choice(sorted(ROUTINES))
    st = ROUTINES[name]
    i = R.randrange(len(st) - 1)
    w = [x for j, x in enumerate(st) if j not in (i, i + 1)]
    if len(w) < 3:
        return None
    return it("You want to %s. What comes straight after “%s”?" % (name, lc(st[i])), st[i + 1], R.sample(w, 3),
              "The steps in order: %s." % " → ".join(lc(x) for x in st))


def steps_wrong(R):
    """two steps are swapped: which step is in the wrong place?"""
    name = R.choice(sorted(ROUTINES))
    st = list(ROUTINES[name])
    i = R.randrange(len(st) - 1)
    j = i + 1
    sw = st[:]
    sw[i], sw[j] = sw[j], sw[i]
    a = sw[i]
    if R.random() < 0.5:
        a = sw[j]
    w = [x for x in sw if x not in (sw[i], sw[j])]
    if len(w) < 3:
        return None
    lst = "<br>".join("%d. %s" % (k + 1, x) for k, x in enumerate(sw))
    q = "These steps to %s have two steps swapped:<br>%s<br>Which step is one of the swapped steps?" % (name, lst)
    return it(q, a, R.sample(w, 3), "Steps %d and %d are swapped. The right order is: %s." % (i + 1, j + 1, " → ".join(lc(x) for x in st)))


# ------------------------------------------------------------ repeats (block code)
ACTS = [("clap", "claps"), ("jump", "jumps"), ("stamp", "stamps"), ("hop", "hops"), ("wave", "waves"), ("spin", "spins"), ("nod", "nods")]


def rep_count(R, nested=False):
    a, a_s = R.choice(ACTS)
    b, b_s = R.choice([x for x in ACTS if x[0] != a])
    if nested:
        n, m = R.randint(2, 4), R.randint(2, 4)
        prog = [("repeat", n, [("do", a), ("repeat", m, [("do", b)])])]
        ask = R.choice([0, 1])
        ans = n if ask == 0 else n * m
        wr = [n * m, n + m, m, n * m + n] if ask == 0 else [n + m, m, n, n * m + n]
        what = a_s if ask == 0 else b_s
        return nq("%sHow many times does the sprite %s?" % (C.html(prog, "blk"), a if ask == 0 else b), ans, wr, "",
                  "The outside loop runs %d times. The inside loop runs %d times each time, so %s happens %d × %d = %d times." % (n, m, b, n, m, n * m)
                  if ask else "“%s” is in the outside loop only, so it happens %d times." % (a, n))
    n = R.randint(2, 6)
    k = R.randint(1, 2)
    body = [("do", a)] * k + ([("do", b)] if R.random() < 0.5 else [])
    prog = [("repeat", n, body)]
    ans = n * k
    return nq("%sHow many times does the sprite %s?" % (C.html(prog, "blk"), a), ans, [n, n + k, ans + n, n + 1, ans - 1], "",
              "The loop runs %d times and does “%s” %d %s each time: %d × %d = %d." % (n, a, k, "time" if k == 1 else "times", n, k, ans))


def var_block(R, kind=None):
    """set / change / repeat / if with a variable: what does the sprite say?"""
    v = R.choice(["score", "lives", "coins", "points", "count"])
    kind = kind if kind is not None else R.randrange(4)
    s0 = R.randint(0, 10)
    if kind == 0:
        c1, c2 = R.randint(1, 9), R.randint(1, 5)
        prog = [("set", v, s0), ("set", v, C.O("+", C.V(v), c1)), ("set", v, C.O("-", C.V(v), c2)), ("print", C.V(v))]
        ans = s0 + c1 - c2
        wr = [s0 + c1 + c2, c1 - c2 if c1 > c2 else s0, s0, s0 + c1]
    elif kind == 1:
        n, c = R.randint(2, 5), R.randint(2, 5)
        prog = [("set", v, s0), ("repeat", n, [("set", v, C.O("+", C.V(v), c))]), ("print", C.V(v))]
        ans = s0 + n * c
        wr = [s0 + c, n * c, s0 + n + c, s0 + (n - 1) * c]
    elif kind == 2:
        lim = R.randint(5, 15)
        c = R.randint(2, 6)
        prog = [("set", v, s0), ("set", v, C.O("+", C.V(v), c)), ("if", C.O(">", C.V(v), lim), [("print", ("s", "You win!"))], [], [("print", ("s", "Try again"))])]
        win = s0 + c > lim
        return sq("%sWhat does the sprite say?" % C.html(prog, "blk"), "You win!" if win else "Try again",
                  ["Try again" if win else "You win!", str(s0 + c), v], "%s becomes %d + %d = %d, and %d is %s %d." % (
                      v, s0, c, s0 + c, s0 + c, "more than" if win else "not more than", lim))
    else:
        c = R.randint(1, 3)
        prog = [("set", v, s0), ("set", v, c), ("print", C.V(v))]
        ans = c
        wr = [s0 + c, s0, s0 - c if s0 > c else s0 * 2]
    return nq("%sWhat does the sprite say at the end?" % C.html(prog, "blk"), ans, wr, "",
              "Work through it one line at a time and keep track of %s. It ends as %d." % (v, ans))


# ------------------------------------------------------------ branching tree (yes/no questions)
TREES = [
    ("animals", [("Can it fly?", "Does it live in water?"), ("bird", "bat", "fish", "dog")]),
]
ANIMALS = {
    "eagle": {"fly": 1, "legs": 1, "fur": 0, "water": 0}, "bat": {"fly": 1, "legs": 1, "fur": 1, "water": 0},
    "bee": {"fly": 1, "legs": 1, "fur": 0, "water": 0}, "duck": {"fly": 1, "legs": 1, "fur": 0, "water": 1},
    "shark": {"fly": 0, "legs": 0, "fur": 0, "water": 1}, "goldfish": {"fly": 0, "legs": 0, "fur": 0, "water": 1},
    "frog": {"fly": 0, "legs": 1, "fur": 0, "water": 1}, "snake": {"fly": 0, "legs": 0, "fur": 0, "water": 0},
    "cat": {"fly": 0, "legs": 1, "fur": 1, "water": 0}, "rabbit": {"fly": 0, "legs": 1, "fur": 1, "water": 0},
    "otter": {"fly": 0, "legs": 1, "fur": 1, "water": 1}, "penguin": {"fly": 0, "legs": 1, "fur": 0, "water": 1},
    "snail": {"fly": 0, "legs": 0, "fur": 0, "water": 0}, "owl": {"fly": 1, "legs": 1, "fur": 0, "water": 0},
}
QTXT = {"fly": "Can it fly?", "legs": "Does it have legs?", "fur": "Does it have fur?", "water": "Does it live in water?"}


def tree_svg(q1, q2y, q2n, leaves):
    """q1 at the top, q2y under Yes (left), q2n under No (right), 4 leaves: yes-yes, yes-no, no-yes, no-no"""
    W, H = 520, 250
    b = []
    def box(x, y, w, t, col):
        b.append("<rect x='%d' y='%d' width='%d' height='34' rx='8' fill='%s' stroke='%s' stroke-width='2'/>" % (x - w / 2, y, w, "#ffffff" if col else FILL, GREEN))
        b.append(text(x, y + 23, t, 14 if col else 15, col=INK if col else GREEN))
    xs = [70, 195, 325, 450]
    box(260, 6, 210, q1, 1)
    box(130, 86, 200, q2y, 1)
    box(390, 86, 200, q2n, 1)
    for x0, x1, lab in ((260, 130, "Yes"), (260, 390, "No")):
        b.append(line(x0, 40, x1, 86, "#7a8a80", 2))
        b.append(text((x0 + x1) / 2 + (-16 if lab == "Yes" else 16), 66, lab, 13, col=BLUE))
    for k, x in enumerate(xs):
        px = 130 if k < 2 else 390
        b.append(line(px, 120, x, 176, "#7a8a80", 2))
        b.append(text((px + x) / 2 + (-14 if k % 2 == 0 else 14), 152, "Yes" if k % 2 == 0 else "No", 13, col=BLUE))
        box(x, 176, 112, leaves[k], 0)
    return svg_wrap(W, H, "".join(b), "branching tree")


def tree_make(R):
    for _ in range(80):
        k1, k2, k3 = R.sample(sorted(QTXT), 3)
        k3 = k2 if R.random() < 0.5 else k3
        names = sorted(ANIMALS)
        def pick(c1, c2, key2):
            xs = [a for a in names if ANIMALS[a][k1] == c1 and ANIMALS[a][key2] == c2]
            return R.choice(xs) if xs else None
        leaves = [pick(1, 1, k2), pick(1, 0, k2), pick(0, 1, k3), pick(0, 0, k3)]
        if all(leaves) and len(set(leaves)) == 4:
            return (k1, k2, k3, leaves)
    return None


def tree_where(R):
    t = tree_make(R)
    if not t:
        return None
    k1, k2, k3, leaves = t
    i = R.randrange(4)
    a = leaves[i]
    q = ("<div class='qfig'>%s</div>Use the branching tree. Which animal do you reach if you answer "
         "<b>%s</b> and then <b>%s</b>?" % (tree_svg(QTXT[k1], QTXT[k2], QTXT[k3], leaves), "Yes" if i < 2 else "No", "Yes" if i % 2 == 0 else "No"))
    return it(q, a, [x for x in leaves if x != a], "Start at the top and follow the answers: %s, then %s → %s." % (
        "Yes" if i < 2 else "No", "Yes" if i % 2 == 0 else "No", a))


def tree_path(R):
    t = tree_make(R)
    if not t:
        return None
    k1, k2, k3, leaves = t
    i = R.randrange(4)
    yn = lambda j: ("Yes" if j < 2 else "No") + ", then " + ("Yes" if j % 2 == 0 else "No")
    q = ("<div class='qfig'>%s</div>Which answers lead to the <b>%s</b>?" % (tree_svg(QTXT[k1], QTXT[k2], QTXT[k3], leaves), leaves[i]))
    return it(q, yn(i), [yn(j) for j in range(4) if j != i], "Follow the branches from the top down to the %s: %s." % (leaves[i], yn(i)))


def tree_question(R):
    """a new animal: which answer does it give at the top?"""
    t = tree_make(R)
    if not t:
        return None
    k1, k2, k3, leaves = t
    new = [a for a in sorted(ANIMALS) if a not in leaves]
    a = R.choice(new)
    yes = ANIMALS[a][k1] == 1
    q = "A branching tree starts with the question “%s” Which answer is right for a <b>%s</b>?" % (QTXT[k1], a)
    return sq(q, "Yes" if yes else "No", ["No" if yes else "Yes", "It cannot be answered with yes or no", "Both yes and no"],
              "A %s %s, so the answer is %s." % (a, {"fly": "can fly" if yes else "cannot fly", "legs": "has legs" if yes else "has no legs",
                                                    "fur": "has fur" if yes else "has no fur", "water": "lives in water" if yes else "does not live in water"}[k1],
                                                 "Yes" if yes else "No"))


# ------------------------------------------------------------ spreadsheets
def sheet(R, rows, head):
    """rows: list of lists (numbers or text), head: column titles. Columns A.., rows from 1 (titles in row 1)."""
    cols = "ABCDE"[:len(head)]
    th = "<th></th>" + "".join("<th>%s</th>" % c for c in cols)
    tr = "<tr><th>1</th>" + "".join("<td><b>%s</b></td>" % h for h in head) + "</tr>"
    for i, r in enumerate(rows):
        tr += "<tr><th>%d</th>" % (i + 2) + "".join("<td>%s</td>" % v for v in r) + "</tr>"
    return "<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (th, tr)


ITEMS = ["pencils", "rulers", "rubbers", "glue sticks", "notebooks", "crayons", "scissors", "sharpeners"]


def sheet_formula(R, level=1):
    n = R.randint(3, 5)
    names = R.sample(ITEMS, n)
    vals = [R.randint(2, 30) for _ in names]
    tab = sheet(R, [[a, v] for a, v in zip(names, vals)], ["Item", "Number"])
    last = n + 1
    kind = R.randrange(5 if level > 1 else 3)
    if kind == 0:
        i, j = R.sample(range(n), 2)
        f = "=B%d+B%d" % (i + 2, j + 2)
        ans = vals[i] + vals[j]
        wr = [vals[i], vals[j], abs(vals[i] - vals[j]), ans + 1]
        e = "B%d is %d and B%d is %d, so the answer is %d." % (i + 2, vals[i], j + 2, vals[j], ans)
    elif kind == 1:
        f = "=SUM(B2:B%d)" % last
        ans = sum(vals)
        wr = [sum(vals[:-1]), sum(vals[1:]), max(vals), ans - 1]
        e = "SUM adds every cell from B2 to B%d: %s = %d." % (last, " + ".join(map(str, vals)), ans)
    elif kind == 2:
        i = R.randrange(n)
        f = "=B%d*2" % (i + 2)
        ans = vals[i] * 2
        wr = [vals[i] + 2, vals[i], vals[i] * 3, (vals[(i + 1) % n]) * 2]
        e = "B%d is %d, and * means multiply: %d × 2 = %d." % (i + 2, vals[i], vals[i], ans)
    elif kind == 3:
        big = R.random() < 0.5
        f = "=%s(B2:B%d)" % ("MAX" if big else "MIN", last)
        ans = max(vals) if big else min(vals)
        wr = [min(vals) if big else max(vals), sum(vals), vals[0], vals[-1]]
        e = "%s finds the %s value in the range: %d." % ("MAX" if big else "MIN", "largest" if big else "smallest", ans)
    else:
        if sum(vals) % n:
            vals[-1] += n - sum(vals) % n
            tab = sheet(R, [[a, v] for a, v in zip(names, vals)], ["Item", "Number"])
        f = "=AVERAGE(B2:B%d)" % last
        ans = sum(vals) // n
        wr = [sum(vals), max(vals), min(vals), ans + 1]
        e = "AVERAGE adds the values (%d) and divides by how many there are (%d): %d." % (sum(vals), n, ans)
    return nq("%sWhat does the formula <b>%s</b> show?" % (tab, f), ans, wr, "", e)


def sheet_cell(R):
    n = R.randint(3, 5)
    names = R.sample(ITEMS, n)
    vals = [R.randint(2, 30) for _ in names]
    tab = sheet(R, [[a, v] for a, v in zip(names, vals)], ["Item", "Number"])
    i = R.randrange(n)
    if R.random() < 0.5:
        a = "B%d" % (i + 2)
        w = ["A%d" % (i + 2), "B%d" % (i + 1), "%d%s" % (i + 2, "B"), "C%d" % (i + 2)]
        return sq("%sWhich cell holds the number of %s?" % (tab, names[i]), a, R.sample(w, 3),
                  "A cell is named by its column letter and then its row number: column B, row %d → %s." % (i + 2, a))
    c = "B%d" % (i + 2)
    return nq("%sWhat number is in cell <b>%s</b>?" % (tab, c), vals[i], [vals[(i + 1) % n], vals[i - 1], i + 2, vals[i] + 10], "",
              "Go to column B and then down to row %d: %d." % (i + 2, vals[i]))


# ------------------------------------------------------------ flowcharts
def fc_svg(steps, decision, yes, no, label="flowchart"):
    """vertical flowchart: Start, input/process boxes, one decision, two outputs, End"""
    W = 420
    y = 8
    b = []
    def term(t, y):
        b.append("<rect x='160' y='%d' width='100' height='30' rx='15' fill='%s' stroke='%s' stroke-width='2'/>" % (y, FILL, GREEN))
        b.append(text(210, y + 20, t, 14))
    def arrow(x, y1, y2):
        b.append(line(x, y1, x, y2 - 7, INK, 2))
        b.append("<path d='M%d %d L%d %d L%d %d Z' fill='%s'/>" % (x, y2, x - 5, y2 - 8, x + 5, y2 - 8, INK))
    term("Start", y)
    y += 30
    for kind, t in steps:
        arrow(210, y, y + 18)
        y += 18
        if kind == "io":
            b.append("<path d='M%d %d L%d %d L%d %d L%d %d Z' fill='#fff' stroke='%s' stroke-width='2'/>" % (120, y, 310, y, 300, y + 32, 110, y + 32, BLUE))
        else:
            b.append("<rect x='115' y='%d' width='190' height='32' fill='#fff' stroke='%s' stroke-width='2'/>" % (y, INK))
        b.append(text(210, y + 21, t, 14))
        y += 32
    arrow(210, y, y + 18)
    y += 18
    b.append("<path d='M210 %d L300 %d L210 %d L120 %d Z' fill='#fff8e1' stroke='#c98f00' stroke-width='2'/>" % (y, y + 26, y + 52, y + 26))
    b.append(text(210, y + 31, decision, 14))
    dy = y + 26
    b.append(line(120, dy, 60, dy, INK, 2))
    b.append(line(300, dy, 360, dy, INK, 2))
    b.append(text(92, dy - 6, "Yes", 13, col=BLUE))
    b.append(text(328, dy - 6, "No", 13, col=BLUE))
    oy = dy + 34
    for x, t in ((60, yes), (360, no)):
        arrow(x, dy, oy)
        b.append("<path d='M%d %d L%d %d L%d %d L%d %d Z' fill='#fff' stroke='%s' stroke-width='2'/>" % (x - 55, oy, x + 60, oy, x + 55, oy + 30, x - 60, oy + 30, BLUE))
        b.append(text(x, oy + 20, t, 13))
    ey = oy + 58
    b.append(line(60, oy + 30, 60, ey + 15, INK, 2))
    b.append(line(360, oy + 30, 360, ey + 15, INK, 2))
    b.append(line(60, ey + 15, 160, ey + 15, INK, 2))
    b.append(line(360, ey + 15, 260, ey + 15, INK, 2))
    term("End", ey)
    return svg_wrap(W, ey + 34, "".join(b), label).replace("<svg ", "<svg data-pf='xl' ", 1)


def flow_out(R):
    kind = R.randrange(4)
    if kind == 0:
        lim = R.randint(5, 20)
        x = R.choice([lim - R.randint(1, 4), lim, lim + R.randint(1, 4)])
        svg = fc_svg([("io", "Input age")], "age ≥ %d?" % lim, "Output “Yes”", "Output “No”")
        ok = x >= lim
        return sq("<div class='qfig'>%s</div>The input is <b>%d</b>. What is output?" % (svg, x), "Yes" if ok else "No",
                  ["No" if ok else "Yes", str(x), "Nothing is output"], "%d %s %d, so follow the %s arrow." % (x, "is at least" if ok else "is less than", lim, "Yes" if ok else "No"))
    if kind == 1:
        x = R.randint(2, 30)
        svg = fc_svg([("io", "Input number")], "number MOD 2 = 0?", "Output “even”", "Output “odd”")
        ok = x % 2 == 0
        return sq("<div class='qfig'>%s</div>The input is <b>%d</b>. What is output?" % (svg, x), "even" if ok else "odd",
                  ["odd" if ok else "even", str(x % 2), "Nothing is output"], "MOD 2 gives the remainder after dividing by 2: %d MOD 2 = %d." % (x, x % 2))
    if kind == 2:
        a = R.randint(2, 9)
        m = R.randint(2, 4)
        lim = R.randint(10, 30)
        svg = fc_svg([("io", "Input x"), ("p", "x = x × %d" % m)], "x > %d?" % lim, "Output “big”", "Output “small”")
        ok = a * m > lim
        if a * m == lim:
            return None
        return sq("<div class='qfig'>%s</div>The input is <b>%d</b>. What is output?" % (svg, a), "big" if ok else "small",
                  ["small" if ok else "big", str(a * m), "Nothing is output"],
                  "First x becomes %d × %d = %d. %d %s %d, so the answer is “%s”." % (a, m, a * m, a * m, "is more than" if ok else "is not more than", lim, "big" if ok else "small"))
    p = R.randint(40, 90)
    lim = R.choice([50, 60, 70])
    svg = fc_svg([("io", "Input mark")], "mark ≥ %d?" % lim, "Output “pass”", "Output “try again”")
    ok = p >= lim
    return sq("<div class='qfig'>%s</div>A pupil scores <b>%d</b>. What is output?" % (svg, p), "pass" if ok else "try again",
              ["try again" if ok else "pass", str(p), "Nothing is output"], "%d %s %d, so follow the %s arrow." % (p, "is at least" if ok else "is less than", lim, "Yes" if ok else "No"))


def flow_symbol(R):
    rows = [("an oval (rounded box)", "Start or End"), ("a parallelogram", "Input or Output"), ("a rectangle", "a process (a calculation or an action)"),
            ("a diamond", "a decision (a Yes/No question)"), ("an arrow", "the direction to go next")]
    k, v = R.choice(rows)
    if R.random() < 0.5:
        return it("In a flowchart, what does %s show?" % k, v, R.sample([b for a, b in rows if b != v], 3), "%s shows %s." % (up1(k), v))
    return it("Which flowchart symbol shows %s?" % v, k, R.sample([a for a, b in rows if a != k], 3), "%s shows %s." % (up1(k), v))
