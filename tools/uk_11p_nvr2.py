# -*- coding: utf-8 -*-
"""11+ Non-verbal Reasoning (2): reflections, rotations, codes, cube nets, fold and punch."""
import itertools
import math
from sci_common import item, lesson
from uk_11p_nvrg import shape, turn, flip, same, distinct, key, board, options, LET, NAME
from uk_11p_nvr import (fig, ok, fills, chiral, pick, mk, shade, SYM, INNER, INNER_OK, ORDER, NUM, cp, an)


# ============================================================ 6. reflections
def reflections(G):
    def one(R, lv):
        F = chiral(R, lv)
        if not F:
            return None
        ax = "v" if lv < 0.35 or R.random() < 0.5 else "h"
        other = "h" if ax == "v" else "v"
        ans = flip(F, ax)
        wr = [flip(F, other), turn(F, 180), F, flip([F[0]], ax) + F[1:], F[:1] + flip(F[1:], ax), turn(ans, 90), turn(ans, -90)]
        if lv < 0.3:
            wr = [w for w in wr if not same(w, F)] + [F]
        R.shuffle(wr)
        got = pick(R, ans, wr)
        if not got:
            return None
        opts, L = got
        line = ("D", 106, -4, 106, 104) if ax == "v" else ("D", -4, 106, 104, 106)
        side = "right" if ax == "v" else "bottom"
        e = ("The mirror line is on the %s, so the figure is flipped %s. Every part stays the same distance from the line but on the other side. "
             "The reflection is <b>%s</b>." % (side, "left to right" if ax == "v" else "upside down", L))
        return mk("Which figure shows the reflection of the first figure in the dashed mirror line?",
                  [[("f", F + [line], "")], options(opts)], "a figure with a mirror line, answers A to D", L, e, key(F) + ax)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A reflection is what you would see in a mirror placed on the dashed line. The figure is <b>flipped</b>, not turned: "
        "parts near the line stay near the line, and parts far away stay far away.</p>"
        "<p>With a mirror line on the right, left and right swap but top and bottom stay the same. "
        "With a mirror line underneath, top and bottom swap but left and right stay the same.</p>",
        [("A flag on a pole points left. The mirror line is on the right.", ["Left and right swap."], "the flag points right"),
         ("A dot is in the top left corner. The mirror line is underneath.", ["Top and bottom swap; left stays left."], "the dot is in the bottom left corner")],
        ["Turning the figure round instead of flipping it.",
         "Flipping the big shape but forgetting the small parts (or the other way round).",
         "Flipping in the wrong direction (upside down instead of left to right)."])
    return dict(short="Reflections", title="Non-verbal Reasoning Reflections: Mirror Images",
                meta="11+ non-verbal reasoning reflections practice: 1000 mirror image questions from easy to exam level, with answers and explanations.",
                kb="Flip across the line - do not turn",
                ks="With the mirror on the right, left and right swap. With the mirror underneath, top and bottom swap. Every part must move.",
                std="Reflections: find the mirror image of a figure in a given mirror line",
                body=body, sets=sets,
                faq=[("How can I check a reflection?", "Pick one small part, such as a dot. Measure how far it is from the mirror line and check it is the same distance on the other side."),
                     ("Why is turning wrong?", "Turning keeps the figure the same way round. A mirror makes it the other way round, like your left and right hands."),
                     ("Does every part move?", "Yes. All parts of the figure are flipped together.")])


# ============================================================ 7. rotations
def rotations(G):
    def one(R, lv):
        F = chiral(R, lv)
        if not F:
            return None
        if lv < 0.4 and R.random() < 0.6:
            a = R.choice((90, -90, 180))
            ans = turn(F, a)
            wr = [turn(F, x) for x in (90, -90, 180) if x != a] + [flip(F, "v"), flip(F, "h"), turn(flip(F), a)]
            got = pick(R, ans, wr)
            if not got:
                return None
            opts, L = got
            say = {90: "90° clockwise (a quarter turn to the right)", -90: "90° anticlockwise (a quarter turn to the left)", 180: "180° (a half turn)"}[a]
            e = "Turn the whole figure %s. Every part moves round the centre together. The answer is <b>%s</b>." % (say, L)
            return mk("Which figure shows the first figure turned %s?" % say,
                      [[("f", F, "")], options(opts)], "a figure and answers A to D", L, e, key(F) + str(a))
        st = 45 if lv > 0.7 else 90
        a = R.choice([x for x in range(st, 360, st)])
        ans = turn(F, a)
        wr = [turn(flip(F), x) for x in R.sample(range(0, 360, st), min(6, 360 // st))]
        got = pick(R, ans, wr)
        if not got:
            return None
        opts, L = got
        e = ("<b>%s</b> is the same figure turned %d° clockwise. The other three are mirror images: however you turn them, "
             "the small parts end up on the wrong side." % (L, a))
        return mk("Which figure is the first figure turned round? (It has not been flipped over.)",
                  [[("f", F, "")], options(opts)], "a figure and answers A to D", L, e, key(F) + "r")

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>When a figure is <b>turned</b> (rotated), every part moves round the centre together. The figure is still the same way round. "
        "A <b>flipped</b> figure (a mirror image) can never be turned to match it.</p>"
        "<p>Follow one small part, such as a dot: if the dot is just clockwise of the point of a triangle in the first figure, "
        "it must be just clockwise of the point in the answer too.</p>",
        [("An L-shape with a dot to the right of its foot, turned 90° clockwise", ["The foot now points down.", "The dot is still on the same side of the foot."], "the turned L with the dot in the matching place"),
         ("Two answers look like the figure turned. One has the dot on the other side.", ["That one is a mirror image."], "the other answer")],
        ["Choosing a mirror image because it looks very similar.",
         "Turning the big shape but not moving the small parts with it.",
         "Mixing up clockwise and anticlockwise."])
    return dict(short="Rotations", title="Non-verbal Reasoning Rotations: Turned or Flipped?",
                meta="11+ non-verbal reasoning rotation practice: 1000 questions from easy to exam level. Find the figure that has been turned, not flipped, with answers.",
                kb="Turned, not flipped",
                ks="Every part turns round the centre together. Follow one small part to spot the mirror images.",
                std="Rotations: recognise a figure after it has been turned, and tell turning apart from reflecting",
                body=body, sets=sets,
                faq=[("What is the difference between turning and flipping?", "Turning moves the figure round, like a clock hand. Flipping makes a mirror image, so the figure is the other way round."),
                     ("How do I turn a figure in my head?", "Pick the longest part and turn it first. Then place the small parts in the same order around it."),
                     ("How big is a quarter turn?", "A quarter turn is 90°. Two quarter turns make a half turn (180°).")])


# ============================================================ 8. codes
CFEAT = {"m": "the big shape", "mf": "the shading", "nd": "the number of dots", "i": "the small shape inside", "dir": "the way the arrow points"}
POOLS = ["ABC", "XYZ", "LMN", "PQR", "DEF", "STU", "GHJ", "VW", "KT", "RS"]
DIRS = {0: "up", 90: "right", 180: "down", 270: "left"}


def cval(f, v):
    if f == "m":
        return NAME[v]
    if f in ("mf",):
        return shade(v)
    if f == "nd":
        return "%s dot%s" % (NUM[v], "" if v == 1 else "s")
    if f == "i":
        return NAME[v] + " inside"
    return "pointing " + DIRS[v]


def codes(G):
    def one(R, lv):
        k = 2 if lv < 0.45 else 3
        feats = ["mf", "nd", "i", "m"]
        if R.random() < 0.3:
            feats = ["dir", "mf", "nd"]
        fs = R.sample(feats, k) if "dir" not in feats else R.sample(feats, k)
        nv = 2 if lv < 0.3 else R.choice((2, 3))
        vals = {}
        for f in fs:
            if f == "m":
                vals[f] = R.sample(sorted(INNER_OK - {"rect", "trap"}), nv)
            elif f == "mf":
                vals[f] = R.sample(["w", "b", "g"] if "i" not in fs else ["w", "g", 45], nv)
            elif f == "nd":
                s = R.randint(1, 2)
                vals[f] = list(range(s, s + nv))
            elif f == "i":
                vals[f] = R.sample(INNER, nv)
            else:
                vals[f] = R.sample([0, 90, 180, 270], nv)
        pools = R.sample(POOLS[:6], k)
        lets = {f: R.sample(pools[j][:nv] if len(pools[j]) >= nv else pools[j], nv) for j, f in enumerate(fs)}
        base = {"m": "arrow" if "dir" in fs else R.choice(sorted(INNER_OK - {"rect", "trap"})), "mf": R.choice(("w", "g")), "ms": 1,
                "dk": "circ", "df": "b"}
        if "i" in fs:
            base["i"] = INNER[0]
            base["if"] = "b"
        noise = None
        if lv > 0.65 and R.random() < 0.6:
            noise = R.choice([f for f in ("mf", "nd") if f not in fs] or [None])

        def state(combo, nz=None):
            st = dict(base)
            for f, v in zip(fs, combo):
                if f == "nd":
                    st["ds"] = tuple(ORDER[:v])
                elif f == "dir":
                    st["mr"] = v
                else:
                    st[f] = v
            if nz is not None:
                if noise == "mf":
                    st["mf"] = nz
                elif noise == "nd":
                    st["ds"] = tuple(ORDER[:nz])
            if st.get("i"):
                st["if"] = "w" if st.get("mf") == "b" else "b"
            return st
        allc = list(itertools.product(*[range(nv) for _ in fs]))
        E = min(4 if k == 2 else 5, len(allc) - 1)
        for _ in range(60):
            ex = R.sample(allc, E)
            tg = R.choice([c for c in allc if c not in ex])
            if not all(any(c[j] == tg[j] for c in ex) for j in range(k)):
                continue
            parts = []
            for j in range(k):
                parts.append(frozenset(frozenset(i for i, c in enumerate(ex) if c[j] == v) for v in range(nv) if any(c[j] == v for c in ex)))
            if any(len(p) < 2 for p in parts) or len(set(parts)) < k:
                continue
            nzs = None
            if noise:
                nzv = ["w", "b", "g"] if noise == "mf" else [1, 2, 3]
                nzs = [R.choice(nzv) for _ in ex]
                pn = frozenset(frozenset(i for i in range(E) if nzs[i] == v) for v in set(nzs))
                if pn in parts or len(pn) < 2:
                    continue
            break
        else:
            return None
        sts = [state([vals[f][c[j]] for j, f in enumerate(fs)], nzs[i] if nzs else None) for i, c in enumerate(ex)]
        tst = state([vals[f][tg[j]] for j, f in enumerate(fs)], R.choice(nzs) if nzs else None)
        if not all(ok(s) for s in sts + [tst]):
            return None
        code = lambda c: "".join(lets[f][c[j]] for j, f in enumerate(fs))
        ans = code(tg)
        cands = []
        for c in allc:
            if c == tg:
                continue
            d = sum(a != b for a, b in zip(c, tg))
            cands.append((d + R.random(), code(c)))
        cands.sort()
        wr = [c for _, c in cands]
        if k == 2 and len(wr) < 3:
            # 2 x 2 has only three other codes - that is fine
            pass
        rev = ans[::-1]
        if rev not in wr and rev != ans and lv > 0.3:
            wr.insert(1, rev)
        wr = [w for w in wr if w != ans][:3]
        if len(wr) < 3:
            return None
        pics = [fig(s) for s in sts]
        row = [("f", p, code(c)) for p, c in zip(pics, ex)] + [("f", fig(tst), "?")]
        rows = [row] if len(row) <= 5 else [row[:3], row[3:]]
        say = []
        for j, f in enumerate(fs):
            seen = sorted({c[j] for c in ex})
            say.append("Letter %d is %s: %s." % (j + 1, CFEAT[f], ", ".join("%s = %s" % (lets[f][v], cval(f, vals[f][v])) for v in seen)))
        e = " ".join(say) + " The last figure has: %s. So its code is <b>%s</b>." % (
            ", ".join(cval(f, vals[f][tg[j]]) for j, f in enumerate(fs)), ans)
        if noise:
            e += " (%s does not matter here.)" % CFEAT[noise].capitalize()
        it = item("Each figure has a code. Work out the code for the last figure." + board(rows, "figures with letter codes"), ans, wr, e)
        it["key"] = key(fig(tst)) + "".join(code(c) for c in ex)
        return it

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Each letter of a code stands for one feature of the figure, such as the shape, the shading or the number of dots. "
        "Find two figures that share a letter and see what they have in common. Then do the same for the next letter.</p>"
        "<p>Some features change but have no letter. Ignore them.</p>",
        [("AX: white circle. AY: black circle. BX: white square. ? : black square", ["A and B match the shape: A = circle, B = square.", "X and Y match the shading: X = white, Y = black."], "BY"),
         ("Three letters: the first for the shape, the second for dots, the third for shading", ["Work out one letter at a time."], "one letter for each feature")],
        ["Guessing which feature a letter means without checking two figures.",
         "Writing the letters in the wrong order.",
         "Using a feature that changes but has no letter."])
    return dict(short="Codes", title="Non-verbal Reasoning Codes: Crack the Letter Code",
                meta="11+ non-verbal reasoning codes practice: 1000 questions with 2- and 3-letter codes, from easy to exam level, with answers and explanations.",
                kb="One letter = one feature",
                ks="Find two figures that share a letter and see what is the same about them. Do one letter at a time.",
                std="Codes: work out which feature each code letter stands for and write the code for a new figure",
                body=body, sets=sets,
                faq=[("Which letter should I start with?", "Start with the letter that has the fewest choices, or with two figures that share that letter."),
                     ("What if a feature has no letter?", "Then it does not matter. In hard questions some features change only to distract you."),
                     ("Do the letters keep the same order?", "Yes. The first letter is always for the same feature, and so on.")])


# ============================================================ 9. cube nets
def _norm(cells):
    mx, my = min(x for x, y in cells), min(y for x, y in cells)
    return frozenset((x - mx, y - my) for x, y in cells)


def _syms(cells):
    out = []
    c = list(cells)
    for _ in range(4):
        c = [(y, -x) for x, y in c]
        out.append(_norm(c))
        out.append(_norm([(-x, y) for x, y in c]))
    return out


def _hexominoes():
    cur = {frozenset([(0, 0)])}
    for _ in range(5):
        nxt = set()
        for s in cur:
            for x, y in s:
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    p = (x + d[0], y + d[1])
                    if p not in s:
                        nxt.add(_norm(s | {p}))
        cur = nxt
    free = {}
    for s in cur:
        free.setdefault(min(sorted(t) for t in _syms(s)).__repr__(), s)
    return list(free.values())


def neg(v):
    return tuple(-a for a in v)


def fold(cells):
    """cell -> outward normal of its cube face (net seen from outside); None if two squares meet"""
    cells = sorted(cells)
    st = {cells[0]: ((0, 0, 1), (1, 0, 0), (0, -1, 0))}
    todo = [cells[0]]
    while todo:
        c = todo.pop()
        n_, u, v = st[c]
        x, y = c
        for d, (nn, uu, vv) in (((1, 0), (u, neg(n_), v)), ((-1, 0), (neg(u), n_, v)), ((0, 1), (v, u, neg(n_))), ((0, -1), (neg(v), u, n_))):
            p = (x + d[0], y + d[1])
            if p in cells and p not in st:
                st[p] = (nn, uu, vv)
                todo.append(p)
    ns = [st[c][0] for c in cells]
    if len(set(ns)) != 6:
        return None
    return {c: st[c][0] for c in cells}


HEX = _hexominoes()
NETS = [h for h in HEX if fold(h)]
NOTS = [h for h in HEX if not fold(h)]
BLOCK = lambda h: any({(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)} <= h for x, y in h)
assert len(HEX) == 35 and len(NETS) == 11, (len(HEX), len(NETS))

SYMB = ["b", "g", "dot", "ring", "x", "plus", "sq"]
SYMN = {"b": "black", "g": "grey", "dot": "dot", "ring": "circle", "x": "cross (×)", "plus": "plus sign", "sq": "small square"}


def face(o, e1, e2, sym):
    """one face: parallelogram o, o+e1, o+e1+e2, o+e2 with a symbol on it (all symbols look the same when turned)"""
    P = lambda u, v: (o[0] + e1[0] * u + e2[0] * v, o[1] + e1[1] * u + e2[1] * v)
    out = [("P", (P(0, 0), P(1, 0), P(1, 1), P(0, 1)), sym if sym in ("b", "g") else "w")]
    if sym in ("dot", "ring"):
        r = 0.2 if sym == "dot" else 0.28
        out.append(("P", tuple(P(0.5 + r * math.cos(t * math.pi / 8), 0.5 + r * math.sin(t * math.pi / 8)) for t in range(16)), "b" if sym == "dot" else "w"))
    elif sym == "x":
        out += [("L",) + P(0.22, 0.22) + P(0.78, 0.78), ("L",) + P(0.78, 0.22) + P(0.22, 0.78)]
    elif sym == "plus":
        out += [("L",) + P(0.5, 0.18) + P(0.5, 0.82), ("L",) + P(0.18, 0.5) + P(0.82, 0.5)]
    elif sym == "sq":
        out.append(("P", (P(0.32, 0.32), P(0.68, 0.32), P(0.68, 0.68), P(0.32, 0.68)), "b"))
    return out


def net_pic(cells, syms=None, box=92):
    w = max(x for x, y in cells) + 1
    h = max(y for x, y in cells) + 1
    s = min(box / w, box / h, 30)
    ox, oy = 50 - w * s / 2, 50 - h * s / 2
    out = []
    for c in sorted(cells):
        out += face((ox + c[0] * s, oy + c[1] * s), (s, 0), (0, s), syms[c] if syms else "w")
    return out


T0, T1, T2, T3 = (50, 14), (79.4, 31), (50, 48), (20.6, 31)


def cube_pic(top, front, right):
    out = face(T3, (T0[0] - T3[0], T0[1] - T3[1]), (T2[0] - T3[0], T2[1] - T3[1]), top)
    out += face(T3, (T2[0] - T3[0], T2[1] - T3[1]), (0, 36), front)
    out += face(T2, (T1[0] - T2[0], T1[1] - T2[1]), (0, 36), right)
    return out


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def orient(R, cells):
    s = R.choice(_syms(cells))
    return s


def cube_nets(G):
    def one(R, lv):
        mode = "fold" if lv < 0.3 else ("cube" if lv < 0.65 else R.choice(("fold", "cube", "cube", "not")))
        if mode == "fold":
            good = orient(R, R.choice(NETS))
            pool = [h for h in NOTS if BLOCK(h) == (lv < 0.15)] if R.random() < 0.8 else NOTS
            bads = [orient(R, h) for h in R.sample(pool, 3)] if len(pool) >= 3 else None
            if not bads:
                return None
            pics = [net_pic(good)] + [net_pic(b) for b in bads]
            k = R.randrange(4)
            order = pics[1:]
            order.insert(k, pics[0])
            e = ("Net <b>%s</b> folds into a cube: every square becomes a different face. In the others, two squares would end up on top of each other "
                 "(for example, four squares round one corner, or five in a row)." % LET[k])
            return mk("Which net will fold to make a cube?", [options(order)], "four nets A to D", LET[k], e,
                      "|".join(sorted(repr(sorted(p)) for p in [good] + bads)) + LET[k])
        cells = orient(R, R.choice(NETS))
        N = fold(cells)
        used = R.sample(SYMB, 6)
        spare = [s for s in SYMB if s not in used][0]
        syms = dict(zip(sorted(cells), used))
        nor = {syms[c]: N[c] for c in cells}

        def valid(t):
            if any(x not in nor for x in t):
                return False
            a, b, c = (nor[x] for x in t)
            if sum(p * q for p, q in zip(a, b)) or sum(p * q for p, q in zip(a, c)) or sum(p * q for p, q in zip(b, c)):
                return False
            return cross(b, c) == a
        trip = list(itertools.permutations(SYMB, 3))
        ok3 = [t for t in trip if valid(t)]
        opp = [t for t in trip if all(x in nor for x in t) and any(nor[t[i]] == neg(nor[t[j]]) for i in range(3) for j in range(3))]
        mir = [t for t in trip if all(x in nor for x in t) and t not in ok3 and t not in opp]
        forn = [t for t in trip if spare in t and len(set(t)) == 3]
        if mode == "cube":
            ans = R.choice(ok3)
            wr = [R.choice(opp), R.choice(mir), R.choice(forn if lv > 0.4 else opp)]
        else:
            ans = R.choice(mir if R.random() < 0.6 else opp)
            wr = R.sample(ok3, 3)
        if len({ans} | set(wr)) < 4:
            return None
        got = pick(R, cube_pic(*ans), [cube_pic(*w) for w in wr])
        if not got:
            return None
        opts, L = got
        pairs = []
        for s in used:
            for t in used:
                if s < t and nor[s] == neg(nor[t]):
                    pairs.append("%s and %s" % (SYMN[s], SYMN[t]))
        why = "Opposite faces on the cube: %s. Opposite faces can never be seen together." % "; ".join(pairs)
        if mode == "cube":
            e = why + " <b>%s</b> shows three faces that meet at one corner, in the right order." % L
            q = "Which cube can be made from the net?"
        else:
            e = why + " <b>%s</b> %s." % (L, "shows two opposite faces" if any(nor.get(ans[i]) == neg(nor.get(ans[j], (9, 9, 9))) for i in range(3) for j in range(3))
                                        else "has the right faces but in the wrong order round the corner (it is a mirror image)")
            q = "Which cube could NOT be made from the net?"
        return mk(q, [[("f", net_pic(cells, syms), "")], options(opts)], "a net and four cubes A to D", L, e,
                  repr(sorted(syms.items())) + repr(ans) + mode)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A cube has 6 faces, so a net has 6 squares. When you fold it, squares that are <b>next to each other in a straight line</b> "
        "with one square between them become <b>opposite</b> faces. Opposite faces can never be seen at the same time.</p>"
        "<p>A net can never have four squares round one corner (a 2 by 2 block), or five squares in a row.</p>",
        [("A row of four squares with one square above and one below", ["In the row of four, squares 1 and 3 are opposite, and 2 and 4 are opposite.", "The square above and the one below are opposite."], "it folds into a cube"),
         ("A cube shows black on top and the dot at the front, but black and dot are opposite on the net", ["They cannot be seen together."], "that cube is impossible")],
        ["Forgetting that squares with one square between them in a line are opposite.",
         "Choosing a cube with the right three faces in the wrong order (a mirror image).",
         "Counting a 2 by 2 block of squares as a possible net."])
    return dict(short="Cube Nets", title="Non-verbal Reasoning Cube Nets: Fold the Net",
                meta="11+ non-verbal reasoning cube net practice: 1000 questions on which nets fold into cubes and which cubes a net can make, with answers.",
                kb="Squares one apart in a row are opposite",
                ks="Find the opposite faces first. Opposite faces are never seen together, and the three faces at a corner must be in the right order.",
                std="Nets of cubes: decide which nets fold to make a cube and which cubes can be made from a net",
                body=body, sets=sets,
                faq=[("How do I find opposite faces quickly?", "In a straight line of squares, skip one: the first and third are opposite. Each face has exactly one opposite face."),
                     ("How many different cube nets are there?", "There are 11 different nets of a cube (not counting turns and flips)."),
                     ("What does 'the right order round the corner' mean?", "If you go clockwise round the corner of the cube, the faces must come in the same order as on the folded net. A mirror image has them the wrong way round.")])


# ============================================================ 10. fold and punch
FOLDS = {"v": ("x", 50, -1), "V": ("x", 50, 1), "h": ("y", 50, 1), "H": ("y", 50, -1),
         "d": ("d", 0, 1), "D": ("d", 0, -1), "a": ("a", 0, 1), "A": ("a", 0, -1)}
SQ = [(10, 10), (90, 10), (90, 90), (10, 90)]


def refl(p, f):
    t, c, _ = f
    x, y = p
    if t == "x":
        return (2 * c - x, y)
    if t == "y":
        return (x, 2 * c - y)
    if t == "d":
        return (y, x)
    return (100 - y, 100 - x)


def side(p, f):
    """> 0 on the side that stays still"""
    t, c, s = f
    x, y = p
    v = {"x": x - c, "y": y - c, "d": y - x, "a": x + y - 100}[t]
    return v * s


def clip(poly, f):
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        sa, sb = side(a, f), side(b, f)
        if sa >= -1e-9:
            out.append(a)
        if (sa > 1e-9 and sb < -1e-9) or (sa < -1e-9 and sb > 1e-9):
            t = sa / (sa - sb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def fline(f, poly):
    t, c, _ = f
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    if t == "x":
        return ("D", c, min(ys) - 4, c, max(ys) + 4)
    if t == "y":
        return ("D", min(xs) - 4, c, max(xs) + 4, c)
    pts = [p for p in poly if abs(side(p, (t, c, 1))) < 1e-6]
    if len(pts) < 2:
        return None
    a, b = pts[0], pts[-1]
    return ("D", a[0], a[1], b[0], b[1])


def inside(p, poly, m=4):
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        ln = math.hypot(b[0] - a[0], b[1] - a[1])
        if cr / ln < m:
            return False
    return True


def ccw(poly):
    a = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))
    return poly if a > 0 else poly[::-1]


def holes_pic(holes, poly=SQ):
    return [("P", tuple(poly), "w")] + [("C", x, y, 4.5, "b") for x, y in sorted(holes)]


def fold_punch(G):
    def one(R, lv):
        nf = 1 if lv < 0.3 else (2 if lv < 0.8 or R.random() < 0.5 else 2)
        first = R.choice("vVhH" if lv < 0.5 else "vVhHdDaA")
        seq = [first]
        if nf == 2:
            if first in "vV":
                seq.append(R.choice("hH"))
            elif first in "hH":
                seq.append(R.choice("vV"))
            elif first in "dD":
                seq.append(R.choice("aA"))
            else:
                seq.append(R.choice("dD"))
        polys = [SQ]
        for s in seq:
            p = clip(polys[-1], FOLDS[s])
            polys.append(p)
        fin = ccw(polys[-1])
        grid = [(x, y) for x in range(20, 81, 10) for y in range(20, 81, 10) if inside((x, y), fin, 4.5)]
        nh = 1 if lv < 0.2 else R.choice((1, 2) if lv < 0.6 else (2, 2, 3))
        if len(grid) < nh:
            return None
        punched = set(R.sample(grid, nh))

        def unfold(h, fs):
            s = set(h)
            for f in reversed(fs):
                s |= {refl(p, FOLDS[f]) for p in s}
            return s
        ans = unfold(punched, seq)
        wr_sets = [set(punched), unfold(punched, seq[1:]) if len(seq) > 1 else set(punched) | {(100 - x, 100 - y) for x, y in punched}]
        alt = {"v": "h", "V": "H", "h": "v", "H": "V", "d": "a", "D": "A", "a": "d", "A": "D"}
        wr_sets.append(unfold(punched, [alt[f] for f in seq]))
        if len(seq) > 1:
            wr_sets.append(unfold(punched, seq[:1]))
        mv = sorted(ans)[0]
        wr_sets.append((ans - {mv}))
        sh = {(x + 10, y) for x, y in ans}
        if all(20 <= x <= 80 for x, y in sh):
            wr_sets.append(sh)
        R.shuffle(wr_sets)
        wr = [holes_pic(w) for w in wr_sets if w and w != ans]
        got = pick(R, holes_pic(ans), wr)
        if not got:
            return None
        opts, L = got
        row = []
        for i, s in enumerate(seq):
            cur = polys[i]
            f = FOLDS[s]
            stay = clip(cur, f)
            move = clip(cur, (f[0], f[1], -f[2]))
            ln = fline(f, cur)
            pr = [("P", tuple(stay), "w"), ("P", tuple(move), "l")]
            if ln:
                pr.append(ln)
            row.append(("f", pr, ""))
            row.append(("t", "→"))
        row.append(("f", [("P", tuple(fin), "w")] + [("C", x, y, 4.5, "b") for x, y in sorted(punched)], ""))
        e = ("Unfold one step at a time, starting with the last fold. Each fold makes a mirror copy of every hole on the other side of the fold line. "
             "%s hole%s become%s %d. The answer is <b>%s</b>." % (NUM[nh].capitalize(), "" if nh == 1 else "s", "s" if nh == 1 else "", len(ans), L))
        return mk("A square of paper is folded along the dashed lines (the grey part folds over), then holes are punched through it. "
                  "What does the paper look like when it is unfolded?",
                  [row, options(opts)], "folding steps and four unfolded papers A to D", L, e, "".join(seq) + repr(sorted(punched)))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Work <b>backwards</b>: undo the last fold first. When you unfold, every hole is copied like a reflection in the fold line. "
        "One fold doubles the number of holes; two folds make four copies of each hole.</p>"
        "<p>Holes stay the same distance from the fold line on both sides.</p>",
        [("Folded in half left to right, one hole punched near the fold", ["Unfold: the hole is copied on the other side of the fold line, also near the fold."], "two holes side by side"),
         ("Folded in half, then in half again, one hole punched", ["Undo the second fold: 2 holes.", "Undo the first fold: 4 holes."], "four holes")],
        ["Forgetting to copy the holes for every fold.",
         "Copying a hole to the wrong side (the wrong fold line).",
         "Moving a hole closer to or further from the fold line."])
    return dict(short="Fold and Punch", title="Non-verbal Reasoning Fold and Punch: Unfold the Paper",
                meta="11+ non-verbal reasoning fold and punch practice: 1000 paper folding questions with one or two folds, with answers and explanations.",
                kb="Undo the last fold first",
                ks="Each fold makes a mirror copy of every hole. One fold gives two copies, two folds give four.",
                std="Fold and punch: work out where the holes are when a folded and punched piece of paper is opened out",
                body=body, sets=sets,
                faq=[("How many holes will there be?", "Multiply: each fold doubles the holes. One hole with two folds gives four holes (unless a hole is on a fold line)."),
                     ("What about diagonal folds?", "They work the same way: the copy is a reflection in the diagonal line."),
                     ("How can I check my answer?", "Fold the answer back up in your head. All the holes should land on top of each other where the punch went through.")])


UNITS = [("reflections", 6, reflections), ("rotations", 7, rotations), ("codes", 8, codes), ("cube-nets", 9, cube_nets),
         ("fold-and-punch", 10, fold_punch)]
