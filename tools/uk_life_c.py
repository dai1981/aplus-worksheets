# -*- coding: utf-8 -*-
"""Shared makers for Life in the UK test practice (drv.py uk-life ...).
Tables:
  EVENTS  [(year, "what happened")]          years < 0 are BC
  PEOPLE  [(name, "what they did", group)]   distractors come from the same group
  PAIRS   [(key, value, group)]              generic two-way table (places, dates, symbols ...)
"""
from sci_common import item
from us_dmv import near


def yr(y):
    if y < 0:
        return "%d BC" % -y
    if y < 1000:
        return "AD %d" % y
    return str(y)


def century(y):
    if y < 0:
        c = (-y - 1) // 100 + 1
        return "%s century BC" % ordinal(c)
    c = (y - 1) // 100 + 1
    return "%s century" % ordinal(c)


def ordinal(n):
    s = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return "%d%s" % (n, s)


def balanced(a, wrong):
    """the right answer must not be the only long choice"""
    lw = max(len(w) for w in wrong)
    return len(a) < 1.4 * lw or len(a.split()) < 5


def first_of(events, gap=8):
    """Which of these happened first / last?"""
    def f(R, lv):
        last = R.random() < 0.4
        for _ in range(40):
            pick = []
            pool = list(events)
            R.shuffle(pool)
            for y, t in pool:
                if all(abs(y - y2) >= gap for y2, _ in pick):
                    pick.append((y, t))
                if len(pick) == 4:
                    break
            if len(pick) < 4:
                return None
            srt = sorted(pick, reverse=last)
            if balanced(srt[0][1], [t for _, t in srt[1:]]):
                break
        else:
            return None
        a = srt[0]
        q = "Which of these happened %s?" % ("most recently" if last else "first")
        e = "; ".join("%s: %s" % (t[:1].upper() + t[1:], yr(y)) for y, t in sorted(pick)) + "."
        it = item(q, a[1][:1].upper() + a[1][1:], [t[:1].upper() + t[1:] for _, t in srt[1:]], e)
        it["key"] = "/".join(sorted(t for _, t in pick))
        return it
    return f


def order3(events, gap=5):
    """Put three events in order, earliest first."""
    def f(R, lv):
        pool = list(events)
        R.shuffle(pool)
        pick = []
        for y, t in pool:
            if all(abs(y - y2) >= gap for y2, _ in pick):
                pick.append((y, t))
            if len(pick) == 3:
                break
        if len(pick) < 3:
            return None
        lab = dict(zip("ABC", pick))
        q = "Put these events in order, starting with the earliest.<br>A. %s<br>B. %s<br>C. %s" % tuple(t[:1].upper() + t[1:] for _, t in pick)
        right = "".join(sorted("ABC", key=lambda k: lab[k][0]))
        perms = ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"]
        w = [p for p in perms if p != right]
        R.shuffle(w)
        fmt = lambda p: ", ".join(p)
        e = "; ".join("%s: %s" % (t[:1].upper() + t[1:], yr(y)) for y, t in sorted(pick)) + "."
        return item(q, fmt(right), [fmt(p) for p in w[:3]], e)
    return f


def when(events, near_years=True):
    """In what year / which century did X happen?"""
    years = sorted({y for y, _ in events})

    def f(R, lv):
        y, t = R.choice(events)
        if R.random() < 0.5 and y > 0:
            a = century(y)
            opts = [century(y + d) for d in (-200, -100, 100, 200, 300) if y + d > 0]
            w = [o for o in opts if o != a]
            R.shuffle(w)
            if len(w) < 3:
                return None
            return item("In which century did this happen: %s?" % t, a, w[:3], "%s: %s (the %s)." % (t[:1].upper() + t[1:], yr(y), a))
        a = yr(y)
        cand = [v for v in years if v != y and abs(v - y) <= max(60, abs(y) // 6)]
        R.shuffle(cand)
        w = [yr(v) for v in cand[:3]]
        if len(w) < 3:
            for d in (R.choice([1, 2, 3, 5]) * s for s in (-10, 10, 20, -20, 50, -50)):
                v = y + d
                if v != y and yr(v) not in w and v != 0:
                    w.append(yr(v))
                if len(w) == 3:
                    break
        return item("In what year did this happen: %s?" % t, a, w[:3], "%s: %s." % (t[:1].upper() + t[1:], a))
    return f


def between(events):
    """Which happened between A and B?"""
    ev = sorted(events)

    def f(R, lv):
        if len(ev) < 6:
            return None
        i = R.randrange(0, len(ev) - 3)
        j = R.randrange(i + 2, min(len(ev), i + 8))
        a_, b_ = ev[i], ev[j]
        mid = [x for x in ev[i + 1:j] if a_[0] < x[0] < b_[0]]
        out = [x for x in ev if x[0] < a_[0] - 5 or x[0] > b_[0] + 5]
        if not mid or len(out) < 3:
            return None
        a = R.choice(mid)
        R.shuffle(out)
        out.sort(key=lambda x: abs(len(x[1]) - len(a[1])) + R.random() * 15)
        w = out[:3]
        if not balanced(a[1], [x[1] for x in w]):
            return None
        cap = lambda t: t[:1].upper() + t[1:]
        e = "%s (%s) came between %s (%s) and %s (%s)." % (cap(a[1]), yr(a[0]), a_[1], yr(a_[0]), b_[1], yr(b_[0]))
        return item("Which of these happened after %s but before %s?" % (a_[1], b_[1]), cap(a[1]), [cap(x[1]) for x in w], e)
    return f


def people(rows, who_q="Who %s?", what_q="What is %s known for?"):
    """rows: (name, 'did X' (lower-case verb phrase), group)"""
    def f(R, lv):
        n, d, g = R.choice(rows)
        same = [r for r in rows if r[2] == g and r[0] != n]
        if R.random() < 0.55:
            pool = [r[0] for r in same] or [r[0] for r in rows if r[0] != n]
            w = near(R, pool, n)
            if not w:
                return None
            return item(who_q % d, n, w, "%s %s." % (n, d))
        pool = [r[1] for r in same if r[1] != d]
        if len(pool) < 3:
            pool += [r[1] for r in rows if r[2] != g]
        w = near(R, pool, d)
        if not w:
            return None
        cap = lambda t: t[:1].upper() + t[1:]
        if not balanced(d, w):
            return None
        return item(what_q % n, cap(d), [cap(x) for x in w], "%s %s." % (n, d))
    return f


def pairs(rows, fwd, back=None, expl="%s: %s."):
    """rows (key, value[, group]); fwd 'Where is %s?' asks the value; back asks the key"""
    def f(R, lv):
        r = R.choice(rows)
        k, v = r[0], r[1]
        g = r[2] if len(r) > 2 else None
        same = [x for x in rows if (g is None or (len(x) > 2 and x[2] == g))]
        if back and R.random() < 0.45:
            pool = [x[0] for x in same if x[1] != v]
            w = near(R, pool, k)
            if not w:
                return None
            return item(back % v, k, w, expl % (k, v))
        pool = sorted({x[1] for x in same if x[1] != v})
        if len(pool) < 3:
            return None
        R.shuffle(pool)
        w = near(R, pool, v)
        if not w or not balanced(v, w):
            return None
        return item(fwd % k, v, w, expl % (k, v))
    return f


def odd_out(groups, q="Which of these is NOT %s?", e_="%s is not %s; the others are."):
    """groups {label: [members]}: three from one group and one from another (labels with ' not ' are only used for distractors)"""
    labs = sorted(groups)

    pos = [g for g in labs if " not " not in " %s " % g] or labs

    def f(R, lv):
        g = R.choice(pos)
        mem = list(groups[g])
        if len(mem) < 3:
            return None
        R.shuffle(mem)
        others = [m for h in labs if h != g for m in groups[h] if m not in groups[g]]
        if not others:
            return None
        ml = sum(len(m) for m in mem[:3]) / 3.0
        others.sort(key=lambda t: abs(len(t) - ml) + R.random() * 25)
        a = others[R.randrange(min(4, len(others)))]
        if not balanced(a, mem[:3]):
            return None
        cp = lambda t: t[:1].upper() + t[1:]
        it = item(q % g, cp(a), [cp(m) for m in mem[:3]], e_ % (cp(a), g))
        it["key"] = "/".join(sorted(mem[:3]))
        return it
    return f


def one_of(groups, q="Which of these is %s?"):
    labs = sorted(groups)

    def f(R, lv):
        g = R.choice(labs)
        a = R.choice(groups[g])
        others = sorted({m for h in labs if h != g for m in groups[h] if m not in groups[g]})
        if len(others) < 3:
            return None
        w = near(R, others, a)
        if not w or not balanced(a, w):
            return None
        cp = lambda t: t[:1].upper() + t[1:]
        it = item(q % g, cp(a), [cp(m) for m in w], "%s is %s." % (cp(a), g))
        it["key"] = "/".join(sorted(w))
        return it
    return f


def match(rows, head="Match each item with its description."):
    """rows (key, value): list three keys A–C and three values 1–3; answer like 'A–2, B–3, C–1'"""
    import itertools

    def f(R, lv):
        pool = list(rows)
        R.shuffle(pool)
        pick = []
        for k, v in pool:
            if all(k != k2 and v != v2 for k2, v2 in pick):
                pick.append((k, v))
            if len(pick) == 3:
                break
        if len(pick) < 3:
            return None
        vals = [v for _, v in pick]
        R.shuffle(vals)
        cp = lambda t: t[:1].upper() + t[1:]
        q = head + "<br>A. %s<br>B. %s<br>C. %s<br>1. %s<br>2. %s<br>3. %s" % tuple([cp(k) for k, _ in pick] + [cp(v) for v in vals])
        right = tuple(vals.index(v) + 1 for _, v in pick)
        perms = [p for p in itertools.permutations((1, 2, 3)) if p != right]
        R.shuffle(perms)
        fmt = lambda p: "A–%d, B–%d, C–%d" % p
        e = "; ".join("%s: %s" % (cp(k), v) for k, v in pick) + "."
        it = item(q, fmt(right), [fmt(p) for p in perms[:3]], e)
        it["key"] = "/".join(sorted(k for k, _ in pick)) + "|" + "/".join(vals)
        return it
    return f


def limit(mk, n):
    """stop after n different questions from this maker"""
    seen = set()

    def f(R, lv):
        it = mk(R, lv)
        if it is None:
            return None
        k = (it["q"], it.get("key", ""))
        if k not in seen and len(seen) >= n:
            return None
        seen.add(k)
        return it
    return f
