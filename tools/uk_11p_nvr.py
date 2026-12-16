# -*- coding: utf-8 -*-
"""11+ Non-verbal Reasoning (1): series, odd one out, analogies, similarities, complete the grid.
Every picture is drawn here as SVG from a small 'state' (main shape, shading, inner shape, dots)."""
from sci_common import item, lesson
from uk_11p_nvrg import (shape, turn, flip, same, distinct, key, board, options, LET, NAME, SIDES, CONVEX,
                         INNER_OK, ASYM)

POS = [(15, 15), (85, 15), (15, 85), (85, 85), (50, 9), (50, 91)]       # TL TR BL BR, top middle, bottom middle
CWO = [0, 1, 3, 2]                                                      # corners clockwise
ORDER = [0, 1, 3, 2, 4, 5]
CORNER = ["top left", "top right", "bottom left", "bottom right", "top middle", "bottom middle"]
DR = {"circ": 6, "sq": 7.2, "tri": 8}
SYM = ["circ", "tri", "sq", "pent", "hex", "dia", "rect", "star", "plus", "trap", "oct"]
INNER = ["circ", "tri", "sq", "dia", "star", "plus"]
SHADE = {"w": "white", "b": "black", "g": "grey"}
NUM = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight"]


DK = {"circ": ("dot", "dots"), "sq": ("small square", "small squares"), "tri": ("small triangle", "small triangles")}


def dots(st, k=2):
    return DK[st.get("dk", "circ")][0 if k == 1 else 1]


def shade(f):
    return SHADE[f] if isinstance(f, str) else "striped"


def fig(st):
    R = 30 if st.get("ms", 1) else 19
    pr = [shape(st["m"], 50, 50, R, st.get("mr", 0), st.get("mf", "w"))]
    if st.get("i"):
        pr.append(shape(st["i"], 50, 50, R * 0.36, 0, st.get("if", "b")))
    dk = st.get("dk", "circ")
    for p in st.get("ds", ()):
        x, y = POS[p]
        pr.append(shape(dk, x, y, DR[dk], 0, st.get("df", "b")))
    for g in st.get("geo", ()):
        pr = turn(pr, g[1]) if g[0] == "t" else flip(pr, g[1])
    return pr


def ok(st):
    """inner shape fits and can be seen"""
    m, mf, i = st["m"], st.get("mf", "w"), st.get("i")
    if not isinstance(mf, str) and m not in CONVEX:
        return False
    if i:
        if m not in INNER_OK:
            return False
        f = st.get("if", "b")
        if f == mf:
            return False
    return True


def fills(R, kind, lv, k=3):
    fs = ["w", "b", "g"]
    if kind in CONVEX and lv > 0.25:
        fs += [45, 135]
    R.shuffle(fs)
    return fs[:k]


def rand_state(R, lv, kinds=None, inner=None, dots=None):
    for _ in range(200):
        m = R.choice(kinds or SYM)
        st = {"m": m, "mf": R.choice(fills(R, m, lv, 5)), "ms": 1}
        if inner is None:
            inner = R.random() < 0.5
        if inner and m in INNER_OK:
            st["i"] = R.choice(INNER)
            st["if"] = "w" if st["mf"] == "b" else R.choice(("b", "w"))
        if dots is None:
            dots = R.random() < 0.5
        if dots:
            st["ds"] = tuple(ORDER[:R.randint(1, 4)])
            st["dk"] = R.choice(("circ", "circ", "sq", "tri"))
            st["df"] = R.choice(("b", "w"))
        if ok(st):
            return st
    return None


def cp(st, **kw):
    d = dict(st)
    d.update(kw)
    return d


def pick(R, ans, wrongs):
    """ans + 3 different wrong pictures -> (pictures in A-D order, answer letter) or None"""
    out = [ans]
    for w in wrongs:
        if all(not same(w, o) for o in out):
            out.append(w)
        if len(out) == 4:
            break
    if len(out) < 4:
        return None
    k = R.randrange(4)
    figs = out[1:]
    figs.insert(k, ans)
    return figs, LET[k]


def mk(q, figs_rows, aria, letter, e, kx):
    others = [x for x in LET if x != letter]
    it = item(q + board(figs_rows, aria), letter, others, e)
    it["key"] = kx
    return it


def desc(st):
    s = "a %s %s" % (shade(st.get("mf", "w")), NAME[st["m"]])
    if st.get("i"):
        s += " with a %s %s inside" % (shade(st.get("if", "b")), NAME[st["i"]])
    nd = len(st.get("ds", ()))
    if nd:
        s += " and %s %s %s%s" % (NUM[nd], shade(st.get("df", "b")), {"circ": "dot", "sq": "small square", "tri": "small triangle"}[st.get("dk", "circ")], "" if nd == 1 else "s")
    return s.replace("a white arrow", "a white arrow")


def an(s):
    import re
    return re.sub(r"\ba ([aeiou])", r"an \1", s)


# ============================================================ 1. series
def series(G):
    def one(R, lv):
        nr = 1 if lv < 0.3 else (2 if lv < 0.72 else R.choice((2, 3, 3)))
        pool = ["rot", "count", "move", "fill", "inner", "size", "ifill"]
        R.shuffle(pool)
        rules = []
        for r in pool:
            if len(rules) == nr:
                break
            if r == "move" and "count" in rules or r == "count" and "move" in rules:
                continue
            if r in ("inner", "ifill") and ("rot" in rules or "inner" in rules or "ifill" in rules):
                continue
            if r == "rot" and ("inner" in rules or "ifill" in rules):
                continue
            rules.append(r)
        N = 5
        miss = N - 1 if (lv < 0.4 or R.random() < 0.5) else R.randint(1, N - 2)
        if "rot" in rules:
            m = R.choice(ASYM)
        else:
            m = R.choice(SYM)
        base = {"m": m, "ms": 1, "mf": R.choice(fills(R, m, lv)), "mr": 0}
        if "rot" in rules:
            base["mr"] = R.choice((0, 45, 90, 180, 270)) if lv > 0.3 else R.choice((0, 90, 180, 270))
        want_inner = ("inner" in rules or "ifill" in rules) or (m in INNER_OK and R.random() < 0.4 and "rot" not in rules)
        if want_inner and m not in INNER_OK:
            return None
        if want_inner:
            base["i"] = R.choice(INNER)
            base["if"] = "w" if base["mf"] == "b" else "b"
        if "count" not in rules and "move" not in rules and R.random() < 0.35:
            base["ds"] = tuple(ORDER[:R.randint(1, 2)])
        base["dk"] = R.choice(("circ", "circ", "sq", "tri"))
        base["df"] = "b" if lv < 0.4 else R.choice(("b", "w"))
        seqs, says, bads = {}, [], []
        for r in rules:
            if r == "rot":
                st = R.choice((90, -90) if lv < 0.25 else (90, -90, 45, -45, 135, -135))
                seqs["mr"] = [base["mr"] + st * i for i in range(N)]
                says.append("the %s turns %d° %s each time" % (NAME[m], abs(st), "clockwise" if st > 0 else "anticlockwise"))
                a = seqs["mr"][miss]
                bads += [("mr", a - 2 * st), ("mr", a + st), ("mr", a + 180), ("mr", a - st if miss == N - 1 else a + 2 * st)]
            elif r == "count":
                d = R.choice((1, 1, -1)) if lv < 0.6 else R.choice((1, -1, 2))
                c0 = 0 if d > 0 else N - 1
                cnts = [c0 + d * i for i in range(N)]
                if max(cnts) > 6 or min(cnts) < 0:
                    return None
                seqs["ds"] = [tuple(ORDER[:c]) for c in cnts]
                says.append("%s each time" % ("one %s is added" % dots(base, 1) if d == 1 else ("one %s is taken away" % dots(base, 1) if d == -1 else "two %s are added" % dots(base))))
                c = cnts[miss]
                bads += [("ds", tuple(ORDER[:c + 1])), ("ds", tuple(ORDER[:max(c - 1, 0)])), ("ds", tuple(ORDER[:c + 2]) if c + 2 <= 6 else tuple(ORDER[:max(c - 2, 0)]))]
            elif r == "move":
                s = R.choice((1, -1)) if lv < 0.5 else R.choice((1, -1, 2))
                p0 = R.randrange(4)
                seqs["ds"] = [(CWO[(p0 + s * i) % 4],) for i in range(N)]
                says.append("the %s moves %s %s each time" % (dots(base, 1), "one corner" if abs(s) == 1 else "two corners", "clockwise" if s > 0 else "anticlockwise"))
                for k in range(4):
                    bads.append(("ds", (CWO[k],)))
            elif r == "fill":
                k = 2 if lv < 0.5 else R.choice((2, 3))
                fs = fills(R, m, lv, 4)
                cyc = fs[:k]
                seqs["mf"] = [cyc[i % k] for i in range(N)]
                says.append("the shading goes %s, then starts again" % ", ".join(shade(f) for f in cyc))
                for f in fs:
                    bads.append(("mf", f))
            elif r == "inner":
                k = 2 if lv < 0.55 else 3
                ks = R.sample(INNER, 4)
                cyc = ks[:k]
                seqs["i"] = [cyc[i % k] for i in range(N)]
                says.append("the small shape inside goes %s, then starts again" % ", ".join(NAME[x] for x in cyc))
                for x in ks:
                    bads.append(("i", x))
            elif r == "ifill":
                cyc = ["b", "w"] if base["mf"] != "b" else None
                if not cyc:
                    return None
                R.shuffle(cyc)
                seqs["if"] = [cyc[i % 2] for i in range(N)]
                says.append("the small shape inside is %s, then %s, and so on" % (shade(cyc[0]), shade(cyc[1])))
                bads += [("if", "b"), ("if", "w")]
            elif r == "size":
                cyc = [1, 0]
                R.shuffle(cyc)
                seqs["ms"] = [cyc[i % 2] for i in range(N)]
                says.append("the %s is big, then small, and so on" % NAME[m] if cyc[0] else "the %s is small, then big, and so on" % NAME[m])
                bads += [("ms", 0), ("ms", 1)]
        states = []
        for i in range(N):
            st = dict(base)
            for a, v in seqs.items():
                st[a] = v[i]
            if not ok(st):
                return None
            states.append(st)
        pics = [fig(s) for s in states]
        if same(pics[0], pics[1]) or same(pics[-1], pics[-2]):
            return None
        ans_st = states[miss]
        # one more kind of mistake: change something that stays the same
        for a, v in (("mf", R.choice([f for f in fills(R, m, lv, 4) if f != base["mf"]])), ("dk", R.choice([d for d in DR if d != base["dk"]])),
                     ("df", "w" if base["df"] == "b" else "b")):
            if a not in seqs and (a != "dk" and a != "df" or ans_st.get("ds")):
                bads.append((a, v))
        R.shuffle(bads)
        bads.sort(key=lambda b: b[0] not in seqs)
        wr = []
        for a, v in bads:
            st = cp(ans_st, **{a: v})
            if ok(st):
                wr.append(fig(st))
        got = pick(R, pics[miss], wr)
        if not got:
            return None
        opts, L = got
        row = [("?",) if i == miss else ("f", pics[i], "") for i in range(N)]
        e = "Look at what changes: %s. So the missing figure is <b>%s</b>." % ("; ".join(says), L)
        return mk(("Which figure comes next in the series?" if miss == N - 1 else "Which figure should go at the start of the series?" if miss == 0 else "Which figure is missing from the series?"), [row, options(opts)], "series of figures, answers A to D",
                  L, e, "|".join(key(p) for p in pics))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Look at the figures from left to right and ask: <b>what changes each time?</b> Check one thing at a time: "
        "the way a shape is turned, the number of dots, the shading, the small shape inside, and the size.</p>"
        "<p>Easy questions change one thing. Harder ones change two or three things at once, so check every part of the answer.</p>",
        [("An arrow points up, right, down, left, then ?", ["It turns 90° clockwise each time.", "After left comes up again."], "an arrow pointing up"),
         ("Dots: 1, 2, 3, 4 and the shading goes white, black, white, black …", ["One dot is added each time.", "The shading takes turns."], "five dots, white")],
        ["Finding one change and choosing the first answer that fits it - another answer may fit both changes.",
         "Mixing up clockwise and anticlockwise.",
         "Forgetting that a pattern can start again (white, black, white, black)."])
    return dict(short="Series", title="Non-verbal Reasoning Series: Complete the Pattern",
                meta="11+ non-verbal reasoning series practice: 1000 picture questions from easy to exam level. Find the figure that completes the series, with answers and explanations.",
                kb="Check one change at a time",
                ks="Look for turning, counting, shading, inner shapes and size. Harder series change two or three things at once.",
                std="Series: find the figure that continues or completes a sequence of figures",
                body=body, sets=sets,
                faq=[("What changes in a series?", "Usually one or more of these: the shape turns, dots are added or move, the shading changes, the small shape inside changes, or the size changes."),
                     ("How do I check my answer?", "Put your answer in the gap and read the whole series again. Every change you found must still work."),
                     ("What if the gap is in the middle?", "Use the figures on both sides. The figure in the gap must fit the step before it and the step after it.")])


# ============================================================ helpers for 'shared feature' questions
def props(st):
    m = st["m"]
    d = {"m": m, "mf": shade(st.get("mf", "w")),
         "i": st.get("i") or "-", "if": st.get("if", "b") if st.get("i") else "-", "nd": len(st.get("ds", ())),
         "dk": st.get("dk", "circ") if st.get("ds") else "-", "df": st.get("df", "b") if st.get("ds") else "-",
         "ms": st.get("ms", 1)}
    return d


def bins(st):
    p = props(st)
    return {"same": p["i"] == p["m"], "dots=sides": p["nd"] == SIDES.get(p["m"], -1),
            "curved": p["m"] in ("circ", "half", "pac"), "hasdots": p["nd"] > 0, "hasinner": p["i"] != "-"}


def odd_candidates(sts):
    cand = set()
    P = [props(s) for s in sts]
    B = [bins(s) for s in sts]
    for k in P[0]:
        vals = [p[k] for p in P]
        for v in set(vals):
            if vals.count(v) == len(sts) - 1:
                cand.add([i for i, x in enumerate(vals) if x != v][0])
    for k in B[0]:
        vals = [b[k] for b in B]
        t = vals.count(True)
        if t == len(sts) - 1:
            cand.add(vals.index(False))
        elif t == 1 and len(sts) > 2:
            cand.add(vals.index(True))
    return cand


RULES = {"m": "is the same shape", "mf": "has the same shading", "nd": "has the same number of small shapes round the edge", "i": "has the same small shape inside",
         "same": "has a small shape inside that matches the big shape", "sides": "has as many small shapes round the edge as the big shape has sides"}


def shared_set(R, lv, rule, nf, nb):
    """returns (follow, break) states with the rule"""
    if rule == "m":
        m = R.choice(SYM)
        others = [k for k in SYM if k != m]
        f = [rand_state(R, lv, kinds=[m]) for _ in range(nf)]
        b = [rand_state(R, lv, kinds=[R.choice(others)]) for _ in range(nb)]
    elif rule == "mf":
        fl = R.choice(("w", "b", "g", 45))
        f, b = [], []
        for _ in range(nf):
            k = R.choice([x for x in SYM if isinstance(fl, str) or x in CONVEX])
            s = rand_state(R, lv, kinds=[k])
            if s:
                s = cp(s, mf=fl)
                if s.get("i"):
                    s["if"] = "w" if fl == "b" else R.choice(("b", "w"))
            f.append(s)
        for _ in range(nb):
            s = rand_state(R, lv)
            if s and shade(s["mf"]) == shade(fl):
                s = None
            b.append(s)
    elif rule == "nd":
        c = R.randint(1, 4 if lv < 0.6 else 6)
        f, b = [], []
        for _ in range(nf):
            s = rand_state(R, lv, dots=True)
            if s:
                s["ds"] = tuple(R.sample(range(6), c)) if lv > 0.5 else tuple(ORDER[:c])
            f.append(s)
        for _ in range(nb):
            s = rand_state(R, lv, dots=True)
            if s:
                c2 = R.choice([x for x in range(1, 7) if x != c and abs(x - c) <= (1 if lv > 0.5 else 2)])
                s["ds"] = tuple(R.sample(range(6), c2)) if lv > 0.5 else tuple(ORDER[:c2])
            b.append(s)
    elif rule == "i":
        ik = R.choice(INNER)
        f = []
        for _ in range(nf):
            s = rand_state(R, lv, kinds=sorted(INNER_OK), inner=True)
            if s:
                s["i"] = ik
            f.append(s)
        b = []
        for _ in range(nb):
            s = rand_state(R, lv, kinds=sorted(INNER_OK), inner=True)
            if s and s["i"] == ik:
                s = None
            b.append(s)
    elif rule == "same":
        ks = [k for k in INNER if k in INNER_OK]
        f, b = [], []
        for _ in range(nf):
            k = R.choice(ks)
            s = rand_state(R, lv, kinds=[k], inner=True)
            if s:
                s["i"] = k
            f.append(s)
        for _ in range(nb):
            k = R.choice(ks)
            s = rand_state(R, lv, kinds=[k], inner=True)
            if s:
                s["i"] = R.choice([x for x in INNER if x != k])
            b.append(s)
    else:                               # dots = sides
        ks = ["tri", "sq", "pent", "hex", "dia", "rect", "trap"]
        f, b = [], []
        for _ in range(nf):
            k = R.choice(ks)
            s = rand_state(R, lv, kinds=[k], dots=True)
            if s:
                s["ds"] = tuple(R.sample(range(6), SIDES[k]))
            f.append(s)
        for _ in range(nb):
            k = R.choice(ks)
            s = rand_state(R, lv, kinds=[k], dots=True)
            if s:
                s["ds"] = tuple(R.sample(range(6), SIDES[k] + (-1 if SIDES[k] == 6 else R.choice((1, -1)))))
            b.append(s)
    if any(x is None or not ok(x) for x in f + b):
        return None
    return f, b


def rule_pick(R, lv):
    if lv < 0.25:
        return R.choice(("m", "mf", "nd"))
    if lv < 0.55:
        return R.choice(("m", "mf", "nd", "i", "same"))
    return R.choice(("mf", "nd", "i", "same", "sides", "mirror", "mirror"))


def chiral(R, lv, inner=None):
    """a figure that looks different when it is flipped and when it is turned"""
    for _ in range(100):
        parts = []
        m = R.choice(ASYM + SYM)
        mf = R.choice(fills(R, m, lv, 3))
        parts.append(shape(m, 50, 50, 26, R.choice((0, 90, 180, 270, 45)) if lv > 0.5 else R.choice((0, 90, 180, 270)), mf))
        k = R.choice(("circ", "sq", "tri"))
        import math
        ang = R.choice(range(0, 360, 45))
        x, y = 50 + 39 * math.cos(math.radians(ang)), 50 + 39 * math.sin(math.radians(ang))
        parts.append(shape(k, x, y, DR[k] if k != "sq" else 6.5, 0, R.choice(("b", "w"))))
        if lv > 0.45 or m in SYM:
            ang2 = R.choice([a for a in range(0, 360, 45) if a != ang])
            x2, y2 = 50 + 39 * math.cos(math.radians(ang2)), 50 + 39 * math.sin(math.radians(ang2))
            k2 = R.choice(("circ", "sq", "tri"))
            parts.append(shape(k2, x2, y2, DR[k2] if k2 != "sq" else 6.5, 0, R.choice(("b", "w", "g"))))
        F = parts
        rots = [turn(F, a) for a in range(0, 360, 45)]
        if any(same(F, r) for r in rots[1:]):
            continue
        if any(same(flip(F), r) for r in rots):
            continue
        return F
    return None


# ============================================================ 2. odd one out
def odd_one_out(G):
    def one(R, lv):
        rule = rule_pick(R, lv)
        if rule == "mirror":
            F = chiral(R, lv)
            if not F:
                return None
            angs = R.sample(range(0, 360, 90 if lv < 0.8 else 45), 4)
            pics = [turn(F, a) for a in angs]
            k = R.randrange(4)
            pics[k] = turn(flip(F), angs[k])
            if not distinct(pics):
                return None
            e = "The other three are the same figure turned round. <b>%s</b> is a mirror image of it, so it cannot be turned to match them." % LET[k]
            return mk("Which figure is the odd one out?", [options(pics)], "figures A to D", LET[k], e, "|".join(key(p) for p in pics))
        got = shared_set(R, lv, "sides" if rule == "sides" else rule, 3, 1)
        if not got:
            return None
        f, b = got
        k = R.randrange(4)
        sts = f[:]
        sts.insert(k, b[0])
        if odd_candidates(sts) != {k}:
            return None
        pics = [fig(s) for s in sts]
        if not distinct(pics):
            return None
        e = "In the other three figures, each one %s. <b>%s</b> does not." % (RULES[rule], LET[k])
        if rule == "m":
            e = "The other three figures all have a %s as the big shape. <b>%s</b> has a %s." % (NAME[f[0]["m"]], LET[k], NAME[b[0]["m"]])
        elif rule == "mf":
            e = "The big shape is %s in the other three figures. In <b>%s</b> it is %s." % (shade(f[0]["mf"]), LET[k], shade(b[0]["mf"]))
        elif rule == "nd":
            e = "The other three figures have %s small shapes round the edge. <b>%s</b> has %s." % (NUM[len(f[0]["ds"])], LET[k], NUM[len(b[0]["ds"])])
        elif rule == "i":
            e = "The other three figures have a %s inside. <b>%s</b> has a %s." % (NAME[f[0]["i"]], LET[k], NAME[b[0]["i"]])
        elif rule == "same":
            e = "In the other three figures the small shape inside is the same shape as the big one. In <b>%s</b> it is not." % LET[k]
        elif rule == "sides":
            e = "In the other three figures the number of small shapes round the edge is the same as the number of sides of the big shape. <b>%s</b> has %s small shapes but %s sides." % (
                LET[k], NUM[len(b[0]["ds"])], NUM[SIDES[b[0]["m"]]])
        return mk("Which figure is the odd one out?", [options(pics)], "figures A to D", LET[k], an(e), "|".join(key(p) for p in pics))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Three of the figures share something. Find what they have in common, then find the one that does not have it.</p>"
        "<p>Check the shape, the shading, the number of dots, the small shape inside, and how the parts go together "
        "(for example, the same number of dots as sides). In hard questions, three figures are the same picture turned round "
        "and the odd one is a <b>mirror image</b>.</p>",
        [("A black circle, a black square, a white triangle, a black star", ["Three of them are black."], "the white triangle"),
         ("Squares with 4 dots, a triangle with 3 dots, a pentagon with 4 dots, a hexagon with 6 dots", ["Dots usually match the sides.", "The pentagon has 5 sides but 4 dots."], "the pentagon")],
        ["Choosing a figure because it looks different in a small way that the others do not share.",
         "Not counting dots and sides carefully.",
         "Thinking a turned figure is a mirror image (turn it in your head first)."])
    return dict(short="Odd One Out", title="Non-verbal Reasoning: Odd One Out",
                meta="11+ non-verbal reasoning odd one out practice: 1000 picture questions from easy to exam level, with answers and explanations.",
                kb="Find what three figures share",
                ks="Check the shape, shading, dots and inside shape. Hard questions hide a mirror image among figures that are turned.",
                std="Odd one out: find the figure that does not share a feature with the others",
                body=body, sets=sets,
                faq=[("How do I start?", "Compare the first two figures and list what is the same. Then check which of those things the other figures have."),
                     ("What if two figures look odd?", "Look for a rule that three figures follow exactly. Only one figure breaks it."),
                     ("How can I spot a mirror image?", "Pick one part, such as a dot, and see which side of the shape it is on when you turn the figure to match the others.")])


# ============================================================ 3. analogies
GEO = [("t", 90, "turns 90° clockwise"), ("t", -90, "turns 90° anticlockwise"), ("t", 180, "turns half a turn (180°)"),
       ("f", "v", "is flipped left to right"), ("f", "h", "is flipped upside down")]
STT = ["inv", "swap", "dot", "grow", "noin", "sides", "fill"]
SIDE_UP = {"tri": "sq", "sq": "pent", "pent": "hex", "hex": "oct"}


def st_apply(st, t):
    if t == "inv":
        if st.get("mf") not in ("w", "b"):
            return None
        d = cp(st, mf="b" if st["mf"] == "w" else "w")
        if st.get("i"):
            d["if"] = "w" if st.get("if", "b") == "b" else "b"
        if st.get("ds"):
            d["df"] = "w" if st.get("df", "b") == "b" else "b"
        return d
    if t == "swap":
        if not st.get("i") or st["m"] not in INNER or st["i"] not in INNER_OK:
            return None
        return cp(st, m=st["i"], i=st["m"], mf=st.get("if", "b"), **{"if": st.get("mf", "w")})
    if t == "dot":
        ds = tuple(st.get("ds", ()))
        free = [p for p in ORDER if p not in ds]
        return cp(st, ds=ds + (free[0],)) if free else None
    if t == "grow":
        return cp(st, ms=0 if st.get("ms", 1) else 1)
    if t == "noin":
        if not st.get("i"):
            return None
        d = cp(st)
        d.pop("i", None)
        return d
    if t == "sides":
        if st["m"] not in SIDE_UP:
            return None
        return cp(st, m=SIDE_UP[st["m"]])
    if t == "fill":
        if st.get("mf") not in ("w", "b", "g"):
            return None
        return cp(st, mf={"w": "g", "g": "b", "b": "w"}[st["mf"]])
    return None


ST_SAY = {"inv": "black and white swap over", "swap": "the big shape and the small shape swap places", "dot": "one more dot is added",
          "grow": "the big shape changes size", "noin": "the small shape inside is taken away", "sides": "the big shape gets one more side",
          "fill": "the shading changes (white becomes grey, grey becomes black, black becomes white)"}


def apply_all(st, ts):
    for t in ts:
        if st is None:
            return None
        if isinstance(t, tuple):
            st = cp(st, geo=tuple(st.get("geo", ())) + ((t[0], t[1]),))
        else:
            st = st_apply(st, t)
    return st


def asym_state(R, lv, need_geo):
    if need_geo:
        for _ in range(50):
            m = R.choice(ASYM)
            st = {"m": m, "mf": R.choice(fills(R, m, lv)), "mr": R.choice((0, 90, 180, 270)), "ms": 1}
            if R.random() < 0.6:
                st["ds"] = (R.choice(range(4)),)
                st["dk"] = R.choice(("circ", "sq", "tri"))
                st["df"] = R.choice(("b", "w"))
            if m == "trap" and R.random() < 0.5:
                st["i"] = R.choice(INNER)
                st["if"] = "w" if st["mf"] == "b" else "b"
            if ok(st):
                return st
        return None
    return rand_state(R, lv)


def analogies(G):
    def one(R, lv):
        two = lv > 0.55 and R.random() < 0.75
        if two:
            g = R.choice(GEO)
            ts = [(g[0], g[1], g[2]), R.choice(STT)]
        elif R.random() < 0.5:
            g = R.choice(GEO)
            ts = [(g[0], g[1], g[2])]
        else:
            ts = [R.choice(STT)]
        geo = any(isinstance(t, tuple) for t in ts)
        need_in = "swap" in ts or "noin" in ts
        A = C = None
        for _ in range(30):
            A = asym_state(R, lv, geo)
            C = asym_state(R, lv, geo)
            if A and C and need_in:
                for S in (A, C):
                    if S["m"] in INNER_OK and not S.get("i"):
                        S["i"] = R.choice(INNER)
                        S["if"] = "w" if S["mf"] == "b" else "b"
            if "inv" in ts and A and C:
                A["mf"] = R.choice(("w", "b"))
                C["mf"] = R.choice(("w", "b"))
                for S in (A, C):
                    if S.get("i"):
                        S["if"] = "w" if S["mf"] == "b" else "b"
            if A and C and ok(A) and ok(C) and A["m"] != C["m"]:
                break
        else:
            return None
        Bs, Ds = apply_all(A, ts), apply_all(C, ts)
        if not Bs or not Ds or not ok(Bs) or not ok(Ds):
            return None
        pa, pb, pc, pd = fig(A), fig(Bs), fig(C), fig(Ds)
        if same(pa, pb) or same(pc, pd):
            return None
        wr = []
        alts = [[g] for g in GEO] + [[t] for t in STT]
        if two:
            alts += [[ts[0]], [ts[1]]] + [[g, ts[1]] for g in GEO] + [[ts[0], t] for t in STT]
        R.shuffle(alts)
        for a in alts:
            s1, s2 = apply_all(A, a), apply_all(C, a)
            if not s1 or not s2 or not ok(s2):
                continue
            if same(fig(s1), pb):
                continue                      # this change also fits the first pair
            wr.append(fig(s2))
        wr.append(pc)
        got = pick(R, pd, wr[:2] + [pc] + wr[2:] if R.random() < 0.4 else wr)
        if not got:
            return None
        opts, L = got
        say = []
        for t in ts:
            say.append("the figure " + t[2] if isinstance(t, tuple) else ST_SAY[t])
        e = "In the first pair, %s. Do the same to the third figure: the answer is <b>%s</b>." % (" and ".join(say), L)
        row = [("f", pa, ""), ("t", "→"), ("f", pb, ""), ("t", ":"), ("f", pc, ""), ("t", "→"), ("?",)]
        return mk("The first two figures go together. Which figure goes with the third figure in the same way?",
                  [row, options(opts)], "pair of figures, answers A to D", L, e,
                  "|".join(key(p) for p in (pa, pb, pc)))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Work out exactly how the first figure changes into the second. Then make the <b>same change</b> to the third figure.</p>"
        "<p>Changes can be turning, flipping, swapping colours, swapping the big and small shapes, adding a dot, or adding a side. "
        "Hard questions make two changes at once.</p>",
        [("A white square with a black circle inside → a black square with a white circle inside. A white triangle with a black star inside → ?",
          ["Black and white swap over."], "a black triangle with a white star inside"),
         ("An arrow pointing up → an arrow pointing right. A flag pointing left → ?", ["The figure turns 90° clockwise."], "the flag pointing up")],
        ["Doing the change to the wrong figure, or doing it the wrong way round.",
         "Noticing only one of two changes.",
         "Turning a figure when it was really flipped (a mirror image)."])
    return dict(short="Analogies", title="Non-verbal Reasoning Analogies: Do the Same Change",
                meta="11+ non-verbal reasoning analogies practice: 1000 picture questions from easy to exam level. Find how the first figure changes and do the same, with answers.",
                kb="Copy the change exactly",
                ks="Find how the first figure becomes the second - turning, flipping, colours, swaps or dots - then do the same to the third.",
                std="Analogies: identify how one figure changes into another and apply the same change to a new figure",
                body=body, sets=sets,
                faq=[("How do I tell a turn from a flip?", "Pick one part, like a dot, and follow it. A turn moves every part round the centre; a flip makes a mirror image."),
                     ("What if the figures are different shapes?", "That is normal. You copy the change, not the shape."),
                     ("Why are two answers close?", "One answer usually makes only one of the two changes. Check both.")])


# ============================================================ 4. similarities
def similarities(G):
    def one(R, lv):
        rule = rule_pick(R, lv)
        if rule == "mirror":
            F = chiral(R, lv)
            if not F:
                return None
            st = 90 if lv < 0.8 else 45
            angs = R.sample(range(0, 360, st), 4)
            ex = [turn(F, a) for a in angs[:3]]
            ans = turn(F, angs[3])
            wr = [turn(flip(F), a) for a in R.sample(range(0, 360, st), 3)]
            got = pick(R, ans, wr)
            if not got or not distinct(ex + got[0]):
                return None
            opts, L = got
            e = "The three figures on the top row are the same figure turned round. <b>%s</b> is that figure turned again; the others are mirror images." % L
            return mk("Which figure on the bottom row is most like the three figures on the top row?",
                      [[("f", p, "") for p in ex], options(opts)], "three figures, answers A to D", L, e,
                      "|".join(key(p) for p in ex))
        got = shared_set(R, lv, rule, 4, 3)
        if not got:
            return None
        f, b = got
        ex, ans = f[:3], f[3]
        # what the three examples share
        P = [props(s) for s in ex]
        B = [bins(s) for s in ex]
        common = [(k, P[0][k]) for k in P[0] if all(p[k] == P[0][k] for p in P)]
        commonb = [(k, B[0][k]) for k in B[0] if all(x[k] == B[0][k] for x in B)]

        def fits(s):
            p, bb = props(s), bins(s)
            return sum(p[k] == v for k, v in common) + sum(bb[k] == v for k, v in commonb)
        full = len(common) + len(commonb)
        if fits(ans) != full or any(fits(s) >= full for s in b):
            return None
        if len(common) + len(commonb) > 3:
            return None
        pics = [fig(s) for s in ex]
        got = pick(R, fig(ans), [fig(s) for s in b])
        if not got or not distinct(pics + got[0]):
            return None
        opts, L = got
        e = "Every figure on the top row %s. Only <b>%s</b> does too." % (RULES[rule], L)
        if rule == "m":
            e = "Every figure on the top row has a %s as the big shape. Only <b>%s</b> does too." % (NAME[ex[0]["m"]], L)
        elif rule == "mf":
            e = "The big shape is %s in every figure on the top row. Only <b>%s</b> is the same." % (shade(ex[0]["mf"]), L)
        elif rule == "nd":
            e = "Every figure on the top row has %s small shapes round the edge. Only <b>%s</b> has %s too." % (NUM[len(ex[0]["ds"])], L, NUM[len(ex[0]["ds"])])
        elif rule == "i":
            e = "Every figure on the top row has a %s inside. Only <b>%s</b> does too." % (NAME[ex[0]["i"]], L)
        e = an(e)
        return mk("Which figure on the bottom row is most like the three figures on the top row?",
                  [[("f", p, "") for p in pics], options(opts)], "three figures, answers A to D", L, e,
                  "|".join(key(p) for p in pics))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>The figures on the top row all share something, even though they look different. Find the thing that is the same "
        "in <b>every</b> top figure, then choose the answer that has it too.</p>"
        "<p>Things that differ between the top figures cannot be the rule. Cross them off.</p>",
        [("Top: a black circle, a black hexagon, a black star", ["The shapes differ, so the shape is not the rule.", "All three are black."], "the black answer"),
         ("Top: shapes with 3 dots each, in different places", ["The dots move about, but there are always 3."], "the answer with 3 dots")],
        ["Picking an answer that matches one top figure very closely but breaks the shared rule.",
         "Forgetting to check the answer against all three top figures.",
         "Missing a mirror image when the top figures are the same shape turned round."])
    return dict(short="Similarities", title="Non-verbal Reasoning: Which Figure Is Most Like the Others?",
                meta="11+ non-verbal reasoning similarities practice: 1000 picture questions. Find the figure most like a group of figures, with answers and explanations.",
                kb="Find what every top figure has",
                ks="Cross off what changes between the top figures. The thing that stays the same is the rule the answer must follow.",
                std="Similarities: find the figure that shares the same features as a group of figures",
                body=body, sets=sets,
                faq=[("How is this different from odd one out?", "Here you find the rule from three examples and pick the answer that follows it. In odd one out, you find the figure that breaks a rule."),
                     ("Can the rule be about turning?", "Yes. In hard questions the top figures are one shape turned round, and only one answer is not a mirror image."),
                     ("What if two answers seem right?", "Check every feature the top figures share. Only one answer has all of them.")])


# ============================================================ 5. complete the grid
FEAT = {"m": "big shape", "mf": "shading", "nd": "number of dots", "i": "small shape inside"}


def grid(G):
    def one(R, lv):
        if lv < 0.3 or (lv < 0.55 and R.random() < 0.4):
            # 2 x 2: across = a change, down = another change
            g = R.choice(GEO)
            t1 = [(g[0], g[1], g[2])] if R.random() < 0.6 else [R.choice(STT)]
            t2 = [R.choice([t for t in STT if [t] != t1])]
            geo = isinstance(t1[0], tuple)
            A = asym_state(R, lv, geo)
            if not A:
                return None
            if "swap" in t1 + t2 or "noin" in t1 + t2:
                if A["m"] not in INNER_OK:
                    return None
                A.setdefault("i", R.choice(INNER))
                A["if"] = "w" if A["mf"] == "b" else "b"
            if "inv" in t1 + t2:
                A["mf"] = R.choice(("w", "b"))
                if A.get("i"):
                    A["if"] = "w" if A["mf"] == "b" else "b"
            B, C = apply_all(A, t1), apply_all(A, t2)
            D = apply_all(C, t1) if C else None
            D2 = apply_all(B, t2) if B else None
            if not all((B, C, D, D2)) or not all(ok(x) for x in (A, B, C, D)):
                return None
            pa, pb, pc, pd = fig(A), fig(B), fig(C), fig(D)
            if not same(pd, fig(D2)) or not distinct([pa, pb, pc, pd]):
                return None
            wr = [pc, pb, pa]
            for t in STT + [x[:2] for x in GEO]:
                s = apply_all(C, [t] if not isinstance(t, tuple) else [(t[0], t[1], "")])
                if s and ok(s):
                    wr.insert(R.randint(0, len(wr)), fig(s))
            got = pick(R, pd, wr)
            if not got:
                return None
            opts, L = got
            a1 = t1[0][2] if isinstance(t1[0], tuple) else ST_SAY[t1[0]]
            e = "Going across, %s. Going down, %s. Do both to the top left figure: <b>%s</b>." % (
                ("the figure " + a1) if isinstance(t1[0], tuple) else a1, ST_SAY[t2[0]], L)
            rows = [[("f", pa, ""), ("f", pb, "")], [("f", pc, ""), ("?",)], options(opts)]
            return mk("Which figure completes the grid?", rows, "grid of figures, answers A to D", L, e,
                      "|".join(key(p) for p in (pa, pb, pc)))
        # 3 x 3: one feature changes across, another changes down
        fs = R.sample(["m", "mf", "nd", "i"], 2)
        latin = lv > 0.7 and R.random() < 0.6
        base = rand_state(R, lv, kinds=sorted(INNER_OK - {"rect"}), inner="i" in fs, dots="nd" in fs)
        if not base:
            return None

        def vals(f):
            if f == "m":
                return R.sample(sorted(INNER_OK - {"rect", "trap"}), 3)
            if f == "mf":
                return R.sample(["w", "g", 45] if base.get("i") else ["w", "b", "g"], 3)
            if f == "nd":
                s = R.randint(1, 3)
                return [s, s + 1, s + 2]
            return R.sample(INNER, 3)
        v1, v2 = vals(fs[0]), vals(fs[1])

        def cell(r, c):
            a = v1[(c + r) % 3] if latin else v1[c]
            b = v2[r]
            st = cp(base)
            for f, v in ((fs[0], a), (fs[1], b)):
                if f == "nd":
                    st["ds"] = tuple(ORDER[:v])
                else:
                    st[f] = v
            if st.get("i"):
                st["if"] = "w" if st.get("mf") == "b" else "b"
            return st
        cells = [[cell(r, c) for c in range(3)] for r in range(3)]
        if not all(ok(cells[r][c]) for r in range(3) for c in range(3)):
            return None
        mr, mc = (2, 2) if lv < 0.6 or R.random() < 0.5 else (R.randrange(3), R.randrange(3))
        ans = cells[mr][mc]
        wr = []
        for f, vv in ((fs[0], v1), (fs[1], v2)):
            for v in vv:
                st = cp(ans)
                if f == "nd":
                    st["ds"] = tuple(ORDER[:v])
                else:
                    st[f] = v
                if st.get("i"):
                    st["if"] = "w" if st.get("mf") == "b" else "b"
                if ok(st):
                    wr.append(fig(st))
        other = [x for x in ("mf", "nd", "i") if x not in fs]
        for f in other:
            st = cp(ans)
            if f == "nd":
                st["ds"] = tuple(ORDER[:len(ans.get("ds", ())) + 1])
            elif f == "mf" and ans.get("mf") in ("w", "g"):
                st["mf"] = "g" if ans["mf"] == "w" else "w"
            if ok(st):
                wr.append(fig(st))
        R.shuffle(wr)
        got = pick(R, fig(ans), wr)
        if not got:
            return None
        opts, L = got
        pics = [[fig(cells[r][c]) for c in range(3)] for r in range(3)]
        rows = [[("?",) if (r, c) == (mr, mc) else ("f", pics[r][c], "") for c in range(3)] for r in range(3)]
        rows.append(options(opts))
        how = "each row has the same three" if latin else "the same %s is in each column" % FEAT[fs[0]]
        e = "The %s changes across each row (%s). The %s is the same along each row and changes down. So the missing figure is <b>%s</b>." % (
            FEAT[fs[0]], how, FEAT[fs[1]], L)
        if latin:
            e = "Each row and each column has one of each %s, and the %s is the same along each row. So the missing figure is <b>%s</b>." % (
                FEAT[fs[0]], FEAT[fs[1]], L)
        return mk("Which figure completes the grid?", rows, "grid of figures, answers A to D", L, e,
                  "|".join(key(p) for r in pics for p in r))

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Read the grid <b>across</b> the rows and <b>down</b> the columns. Usually one thing changes across and another thing changes down. "
        "The missing figure must fit both its row and its column.</p>"
        "<p>In harder grids each row and column has one of each kind (like a sudoku), so find which one is missing.</p>",
        [("Row 1: circle, square, triangle (all white). Row 2: the same shapes, grey. Row 3: circle, square, ?",
          ["Across: the shape changes.", "Down: the shading changes - row 3 is black."], "a black triangle"),
         ("Each row has 1, 2 and 3 dots in a different order. Row 3 has 2 and 3 dots.", ["The missing figure has 1 dot."], "1 dot")],
        ["Only checking the row and not the column (or the other way round).",
         "Copying the figure above the gap without making the change.",
         "Forgetting that the order can change from row to row."])
    return dict(short="Complete the Grid", title="Non-verbal Reasoning: Complete the Grid (Matrices)",
                meta="11+ non-verbal reasoning matrices practice: 1000 picture grids from 2 by 2 to 3 by 3. Find the missing figure, with answers and explanations.",
                kb="Check the row and the column",
                ks="Find what changes across and what changes down. The missing figure must fit both.",
                std="Matrices: complete a grid of figures by finding the patterns across the rows and down the columns",
                body=body, sets=sets,
                faq=[("Where do I start in a 3 by 3 grid?", "Look at a full row first, then a full column. Write down what changes in each."),
                     ("What is a sudoku-style grid?", "Each row and each column has one of each kind, such as one circle, one square and one triangle. The gap is the one that is missing."),
                     ("Do 2 by 2 grids work the same way?", "Yes. The change across the top row is the same as across the bottom row.")])


UNITS = [("series", 1, series), ("odd-one-out", 2, odd_one_out), ("analogies", 3, analogies),
         ("similarities", 4, similarities), ("complete-the-grid", 5, grid)]
