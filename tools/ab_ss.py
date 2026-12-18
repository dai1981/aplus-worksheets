# -*- coding: utf-8 -*-
"""
Question makers for the Alberta Social Studies practice (PAT Grades 6 and 9, Social Studies 30-1 and 30-2 diploma exams).
A unit's data (tools/ab_ss_g6.py, ab_ss_g9.py, ab_ss_30.py) is a dict:
  T  [(term, description)]            S  [(example or scenario, term)]       F  [accurate statements]   X  [inaccurate statements]
  E  [(year, event)]                   G  {group: [examples]}                  Q  [(source text, perspective)]
  topic  "the Charter"  (Which statement about {topic} …)   slabel  "right" (Which right does this example show?)
makers(D) gives [(weight, f(R, lv))] for uk_gcse_exam.own_items: the plain forms first, then the exam forms that combine rows
(numbered statements I–III, matching lists, chronology, how many), each with a cap so they do not crowd out the rest.
"""
import itertools
from sci_common import item

ROMAN = ["I only", "II only", "III only", "I and II only", "I and III only", "II and III only", "I, II and III"]


def _near(R, pool, ref, k=3, avoid=()):
    """k choices from pool close in length to ref, so the answer is never the only long (or short) one"""
    cand = [p for p in dict.fromkeys(pool) if p != ref and p not in avoid]
    if len(cand) < k:
        return None
    L = len(ref)
    ok = [p for p in cand if L / 1.4 <= len(p) <= L * 1.6]
    if len(ok) >= k:
        ok.sort(key=lambda p: abs(len(p) - L) + R.random() * 20)
        return R.sample(ok[:max(k + 4, 7)], k)
    if len(ref.split()) >= 5 and max(len(p) for p in cand) * 1.45 < L:
        return None                                     # every other choice would be much shorter than the answer
    cand.sort(key=lambda p: abs(len(p) - L) + R.random() * 20)
    w = R.sample(cand[:max(k + 3, 6)], k)
    if len(ref.split()) >= 5 and L > 1.45 * max(len(p) for p in w):
        cand.sort(key=lambda p: abs(len(p) - L))
        w = cand[:k]
        if L > 1.45 * max(len(p) for p in w):
            return None
    return w


def _cap(f, n):
    box = [0]

    def g(R, lv):
        if box[0] >= n:
            return None
        it = f(R, lv)
        if it:
            box[0] += 1
        return it
    g.__name__ = getattr(f, "__name__", "f") + "*"
    return g


def _nm(f, n):
    f.__name__ = n
    return f


def makers(D):
    T, S, F, X = D.get("T", []), D.get("S", []), D.get("F", []), D.get("X", [])
    B = D.get("B", [])
    E, G, Q = D.get("E", []), D.get("G", {}), D.get("Q", [])
    if D.get("bce"):
        E = [(-y, ev) for y, ev in E]
    yr = lambda y: "%d BCE" % -y if y < 0 else str(y)
    near = D.get("near", {})
    topic, sl = D.get("topic", "this topic"), D.get("slabel", "idea")
    scale = D.get("scale", 1.0)
    terms = [t for t, _ in T]
    defs = {t: d for t, d in T}
    out = []

    def term_def(R, lv):
        t, d = R.choice(T)
        w = _near(R, [x for _, x in T], d)
        return w and item("Which description best fits <b>%s</b>?" % t, d, w, "<b>%s</b>: %s" % (t, d))

    def def_term(R, lv):
        t, d = R.choice(T)
        w = _near(R, terms, t)
        return w and item("Which term matches this description?<br><i>%s</i>" % d, t, w, "<b>%s</b>: %s" % (t, d))

    def scen(R, lv):
        s, t = R.choice(S)
        pool = sorted(set(x for _, x in S))
        if len(pool) < 7:
            pool = sorted(set(pool) | set(terms))
        w = _near(R, pool, t, avoid=near.get(t, ()))
        why = (" — " + defs[t]) if t in defs else ""
        return w and item("%s<br>Which %s does this example show?" % (s, sl), t, w, "<b>%s</b>%s" % (t, why))

    def tf(R, lv):
        if R.random() < 0.55:
            a = R.choice(F)
            w = _near(R, X, a)
            return w and item("Which statement about %s is accurate?" % topic, a, w, a)
        a = R.choice(X)
        w = _near(R, F, a)
        return w and item("Which statement about %s is <b>not</b> accurate?" % topic, a, w, "Not accurate: " + a)

    def roman(R, lv):
        if lv < 0.35 or len(F) < 3 or len(X) < 2:
            return None
        k = R.choice([1, 2, 2, 3])
        tr = R.sample(F, k)
        fa = R.sample(X, 3 - k)
        st = tr + fa
        R.shuffle(st)
        idx = [i for i, s in enumerate(st) if s in tr]
        lab = ["I", "II", "III"]
        if k == 1:
            ans = "%s only" % lab[idx[0]]
        elif k == 2:
            ans = "%s and %s only" % (lab[idx[0]], lab[idx[1]])
        else:
            ans = "I, II and III"
        w = R.sample([r for r in ROMAN if r != ans], 3)
        q = "Read the statements about %s.<br>%s<br>Which statements are accurate?" % (
            topic, "<br>".join("%s. %s" % (lab[i], s) for i, s in enumerate(st)))
        e = " ".join("%s is %s." % (lab[i], "accurate" if s in tr else "not accurate") for i, s in enumerate(st))
        return item(q, ans, w, e)

    def match(R, lv):
        if lv < 0.45 or len(T) < 6:
            return None
        rows = R.sample(T, 4)
        nums = list(range(4))
        R.shuffle(nums)                       # term i ↔ description number nums[i]+1
        right = {i: nums[i] + 1 for i in range(4)}
        dl = [None] * 4
        for i in range(4):
            dl[nums[i]] = rows[i][1]
        code = lambda m: ", ".join("%s%d" % ("ABCD"[i], m[i]) for i in range(4))
        ans = code(right)
        wr = set()
        perms = list(itertools.permutations(range(1, 5)))
        R.shuffle(perms)
        for p in perms:
            c = code(dict(enumerate(p)))
            if c != ans:
                wr.add(c)
            if len(wr) == 3:
                break
        q = ("Match each term with its description.<br>%s<br>%s<br>Which choice matches all four correctly?"
             % ("<br>".join("%s. %s" % ("ABCD"[i], rows[i][0]) for i in range(4)),
                "<br>".join("%d. %s" % (j + 1, dl[j]) for j in range(4))))
        return item(q, ans, sorted(wr), "; ".join("%s – %s" % (r[0], r[1]) for r in rows))

    def first(R, lv):
        ys = {}
        for y, ev in E:
            ys.setdefault(y, []).append(ev)
        if len(ys) < 4:
            return None
        yrs = R.sample(sorted(ys), 4)
        evs = [(y, R.choice(ys[y])) for y in yrs]
        late = R.random() < 0.35
        a = (max if late else min)(evs)
        q = "Which of these happened %s?" % ("most recently" if late else "first")
        return item(q, a[1], [e[1] for e in evs if e != a], "; ".join("%s (%s)" % (e, yr(y)) for y, e in sorted(evs)))

    def order(R, lv):
        ys = {}
        for y, ev in E:
            ys.setdefault(y, []).append(ev)
        if lv < 0.4 or len(ys) < 3:
            return None
        yrs = R.sample(sorted(ys), 3)
        evs = [(y, R.choice(ys[y])) for y in yrs]
        shown = evs[:]
        R.shuffle(shown)
        right = ", ".join(str(shown.index(e) + 1) for e in sorted(evs))
        opts = [", ".join(map(str, p)) for p in itertools.permutations([1, 2, 3])]
        w = R.sample([o for o in opts if o != right], 3)
        q = "Which order puts these events from earliest to latest?<br>%s" % "<br>".join("%d. %s" % (i + 1, e[1]) for i, e in enumerate(shown))
        return item(q, right, w, "; ".join("%s (%s)" % (e, yr(y)) for y, e in sorted(evs)))

    def when(R, lv):
        y, ev = R.choice(E)
        st = D.get("ystep", 5)
        cand = [y + d * st for d in (-3, -2, -1, 1, 2, 3) if y + d * st != 0]
        cand = [c for c in cand if (c < 0) == (y < 0)]
        if len(cand) < 3:
            return None
        w = R.sample(cand, 3)
        return item("In what year did this happen?<br><i>%s</i>" % ev, yr(y), [yr(x) for x in w], "%s: %s" % (ev, yr(y)))

    def pair(R, lv, good=True):
        if lv < 0.3 or len(T) < 6:
            return None
        r0 = R.choice(T)
        L = len(r0[0]) + len(r0[1])
        rest = sorted([r for r in T if r != r0], key=lambda r: abs(len(r[0]) + len(r[1]) - L) + R.random() * 25)[:7]
        rows = [r0] + R.sample(rest, 3)
        txt = lambda t, d: "%s – %s" % (t, d)
        if good:
            a = txt(*rows[0])
            ds = [r[1] for r in rows[1:]]
            w = [txt(rows[1][0], ds[1]), txt(rows[2][0], ds[2]), txt(rows[3][0], ds[0])]
            q = "Which pair is matched correctly?"
        else:
            a = txt(rows[0][0], rows[1][1])
            w = [txt(*r) for r in (rows[2], rows[3], rows[1])]
            w[2] = txt(rows[1][0], rows[1][1])
            q = "Which pair is <b>not</b> matched correctly?"
        e = "; ".join(txt(*r) for r in rows[:4])
        return item(q, a, w, e)

    def odd(R, lv):
        if len(G) < 2:
            return None
        g = R.choice(sorted(G))
        if len(G[g]) < 3:
            return None
        ins = R.sample(G[g], 3)
        others = [x for h in sorted(G) if h != g for x in G[h] if x not in G[g]]
        m = sum(len(x) for x in ins) / 3
        others = [x for x in others if m / 1.5 <= len(x) <= m * 1.5]
        if not others:
            return None
        a = R.choice(others)
        opts = ins + [a]
        R.shuffle(opts)
        q = "Which one does not belong with the others?<br>%s" % "; ".join(opts)
        return item(q, a, ins, "The other three belong to the group %s." % g)

    def group(R, lv):
        if len(G) < 2:
            return None
        g = R.choice(sorted(G))
        a = R.choice(G[g])
        others = [x for h in sorted(G) if h != g for x in G[h] if x not in G[g]]
        w = _near(R, others, a)
        return w and item("Which of these belongs to the group <b>%s</b>?" % g, a, w, "%s belongs to the group %s." % (a[0].upper() + a[1:], g))

    def howmany(R, lv):
        if lv < 0.5 or len(G) < 2:
            return None
        g = R.choice(sorted(G))
        others = [x for h in sorted(G) if h != g for x in G[h] if x not in G[g]]
        k = R.randint(1, min(4, len(G[g])))
        if 4 - k > len(others):
            return None
        sel = R.sample(G[g], k) + R.sample(others, 4 - k)
        R.shuffle(sel)
        w = [str(n) for n in (1, 2, 3, 4) if n != k][:3]
        q = "How many of the following belong to the group <b>%s</b>?<br>%s" % (g, "<br>".join("• " + s for s in sel))
        return item(q, str(k), w, "In the group %s: %s." % (g, "; ".join(s for s in sel if s in G[g])))

    def quote(R, lv):
        s, lab = R.choice(Q)
        labs = sorted(set(l for _, l in Q))
        if len(labs) < 4:
            return None
        w = R.sample([l for l in labs if l != lab], 3)
        return item("Read the source.<br><i>“%s”</i><br>Which %s does the source most closely reflect?" % (s, D.get("qlabel", "perspective")),
                    lab, w, "The source reflects %s." % lab)

    def example_of(R, lv):
        s, t = R.choice(S)
        others = [x for x, y in S if y != t]
        w = _near(R, others, s)
        return w and item("Which example shows <b>%s</b>?" % t, s, w, "This example shows %s." % t)

    def notgroup(R, lv):
        if len(G) < 2:
            return None
        g = R.choice(sorted(G))
        others = [x for h in sorted(G) if h != g for x in G[h] if x not in G[g]]
        m = sum(len(x) for x in G[g]) / len(G[g])
        others = [x for x in others if m / 1.5 <= len(x) <= m * 1.5]
        if not others:
            return None
        a = R.choice(others)
        w = _near(R, G[g], a)
        return w and item("Which of these does <b>not</b> belong to the group <b>%s</b>?" % g, a, w, "%s is not one of the %s." % (a[0].upper() + a[1:], g) if False else "%s is not in the group %s." % (a[0].upper() + a[1:], g))

    def same(R, lv):
        if len(G) < 2:
            return None
        g = R.choice(sorted(G))
        if len(G[g]) < 2:
            return None
        x, a = R.sample(G[g], 2)
        others = [y for h in sorted(G) if h != g for y in G[h] if y not in G[g]]
        w = _near(R, others, a)
        return w and item("Which of these belongs in the same group as <b>%s</b>?" % x, a, w, "Both are %s." % g)

    def year_event(R, lv):
        y, ev = R.choice(E)
        others = [e for yy, e in E if yy != y]
        w = _near(R, others, ev)
        return w and item("Which of these happened in %s?" % yr(y), ev, w, "%s: %s" % (yr(y), ev))

    def bankq(R, lv):
        q, a, w, e = R.choice(B)
        return item(q, a, list(w), e)

    def chk(f):
        def g(R, lv):
            try:
                return f(R, lv)
            except (ValueError, IndexError, AssertionError):
                return None
        g.__name__ = f.__name__
        return g

    def own(f):
        def g(R, lv):
            it = f(R, lv)
            if it:
                it["_own"] = 1                       # ca_ab_exam.ok_item: the US-source filters do not apply to these
            return it
        g.__name__ = f.__name__
        return g

    if T:
        out += [(3, term_def), (3, def_term)]
    if S:
        out += [(4, scen), (2, example_of)]
    if B:
        out.append((4, bankq))
    if F and X:
        out.append((3, tf))
        out.append((2, _cap(roman, int(140 * scale))))
    if len(T) >= 6:
        out.append((2, _cap(match, int(110 * scale))))
        out.append((2, _cap(_nm(lambda R, lv: pair(R, lv, True), 'pair'), int(100 * scale))))
        out.append((1, _cap(_nm(lambda R, lv: pair(R, lv, False), 'pairnot'), int(60 * scale))))
    if E:
        out += [(2, when), (2, year_event), (2, _cap(first, int(70 * scale))), (1, _cap(order, int(70 * scale)))]
    if G:
        out += [(3, group), (2, notgroup), (2, _cap(same, int(110 * scale))), (1, _cap(howmany, int(80 * scale))), (1, _cap(odd, int(80 * scale)))]
    if Q:
        out.append((3, quote))
    return [(w, own(chk(f))) for w, f in out]


def lesson(D):
    """the unit's lesson: how to think, examples, common mistakes"""
    from sci_common import lesson as L
    think = "<p>%s</p><ul>%s</ul>" % (D["think"][0], "".join("<li>%s</li>" % x for x in D["think"][1]))
    return L(think, [(q, [why], a) for q, a, why in D["ex"]], D["mist"])


def register(name, D):
    import uk_gcse_own
    uk_gcse_own.MAKERS[name] = makers(D)
