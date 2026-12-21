# -*- coding: utf-8 -*-
"""French makers for the examen civique practice (drv.py fr-civ ...), same as de_cit_c. Same tables as uk_life_c:
  EVENTS [(year, "Ereignis als Nomen")], PEOPLE [(name, "Beschreibung als Nomen", group)]"""
from sci_common import item
from us_dmv import near
from uk_life_c import balanced, match, limit  # noqa: F401  (match/limit are language-neutral)

cp = lambda t: t[:1].upper() + t[1:]


ROM = {n: r for n, r in enumerate(["", "Ier", "IIe", "IIIe", "IVe", "Ve", "VIe", "VIIe", "VIIIe", "IXe", "Xe", "XIe", "XIIe", "XIIIe", "XIVe", "XVe", "XVIe", "XVIIe", "XVIIIe", "XIXe", "XXe", "XXIe", "XXIIe"])}


def jh(y):
    n = (y - 1) // 100 + 1
    return "au %s siècle" % ROM[n]


def first_of(events, gap=4):
    def f(R, lv):
        last = R.random() < 0.4
        for _ in range(40):
            pool = list(events)
            R.shuffle(pool)
            pick = []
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
        q = "Lequel de ces événements a eu lieu %s ?" % ("en dernier, donc le plus récemment" if last else "en premier, donc le plus tôt")
        e = "; ".join("%s: %d" % (cp(t), y) for y, t in sorted(pick)) + "."
        it = item(q, cp(srt[0][1]), [cp(t) for _, t in srt[1:]], e)
        it["key"] = "/".join(sorted(t for _, t in pick))
        return it
    return f


def order3(events, gap=3):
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
        q = "Remets ces événements dans l’ordre chronologique, du plus ancien au plus récent.<br>A. %s<br>B. %s<br>C. %s" % tuple(cp(t) for _, t in pick)
        right = "".join(sorted("ABC", key=lambda k: lab[k][0]))
        w = [p for p in ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"] if p != right]
        R.shuffle(w)
        fmt = lambda p: ", ".join(p)
        e = "; ".join("%s: %d" % (cp(t), y) for y, t in sorted(pick)) + "."
        return item(q, fmt(right), [fmt(p) for p in w[:3]], e)
    return f


def when(events):
    years = sorted({y for y, _ in events})

    def f(R, lv):
        y, t = R.choice(events)
        if y < 1900 and R.random() < 0.3:
            a = jh(y)
            w = [jh(y + d) for d in (-200, -100, 100) if jh(y + d) != a]
            return item("À quel siècle cela s’est-il passé : %s ?" % t, cp(a), [cp(x) for x in w[:3]], "%s : %d, donc %s." % (cp(t), y, a))
        cand = [v for v in years if v != y and abs(v - y) <= 25]
        R.shuffle(cand)
        w = [str(v) for v in cand[:3]]
        for d in (1, -1, 2, -2, 4, -4, 10, -10):
            if len(w) == 3:
                break
            if str(y + d) not in w:
                w.append(str(y + d))
        return item("En quelle année cela s’est-il passé : %s ?" % t, str(y), w[:3], "%s: %d." % (cp(t), y))
    return f


def between(events):
    ev = sorted(events)

    def f(R, lv):
        i = R.randrange(0, len(ev) - 3)
        j = R.randrange(i + 2, min(len(ev), i + 8))
        a_, b_ = ev[i], ev[j]
        mid = [x for x in ev[i + 1:j] if a_[0] < x[0] < b_[0]]
        out = [x for x in ev if x[0] < a_[0] - 2 or x[0] > b_[0] + 2]
        if not mid or len(out) < 3:
            return None
        a = R.choice(mid)
        R.shuffle(out)
        out.sort(key=lambda x: abs(len(x[1]) - len(a[1])) + R.random() * 15)
        w = out[:3]
        if not balanced(a[1], [x[1] for x in w]):
            return None
        q = "Quel événement se situe entre ces deux dates ?<br>« %s » (%d) et « %s » (%d)" % (cp(a_[1]), a_[0], cp(b_[1]), b_[0])
        e = "%s: %d. " % (cp(a[1]), a[0]) + "; ".join("%s: %d" % (cp(x[1]), x[0]) for x in w) + "."
        return item(q, cp(a[1]), [cp(x[1]) for x in w], e)
    return f


def people(rows, who_q="Qui était %s ?", what_q="Qui était %s ?"):
    """rows (name, Beschreibung als Nomen, group)"""
    def f(R, lv):
        n, d, g = R.choice(rows)
        same = [r for r in rows if r[2] == g and r[0] != n]
        if R.random() < 0.55:
            pool = [r[0] for r in same] or [r[0] for r in rows if r[0] != n]
            w = near(R, pool, n)
            if not w:
                return None
            return item(who_q % d, n, w, "%s: %s." % (n, d))
        pool = [r[1] for r in same if r[1] != d]
        if len(pool) < 3:
            pool += [r[1] for r in rows if r[2] != g]
        w = near(R, pool, d)
        if not w or not balanced(d, w):
            return None
        return item(what_q % n, cp(d), [cp(x) for x in w], "%s: %s." % (n, d))
    return f


def one_of(groups, q="Lequel de ces éléments est %s ?"):
    labs = sorted(groups)

    def f(R, lv):
        g = R.choice(labs)
        a = R.choice(groups[g])
        others = sorted({m for h in labs if h != g for m in groups[h] if m not in groups[g]})
        w = near(R, others, a)
        if not w or not balanced(a, w):
            return None
        it = item(q % g, cp(a), [cp(m) for m in w], "« %s » est %s. Les autres réponses n’en font pas partie." % (cp(a), g))
        it["key"] = "/".join(sorted(w))
        return it
    return f


def odd_out(groups, q="Lequel de ces éléments n’est PAS %s ?"):
    labs = sorted(groups)
    pos = [g for g in labs if " pas " not in " %s " % g.lower() and " aucun" not in " %s " % g.lower() and " ne " not in " %s " % g.lower()] or labs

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
        it = item(q % g, cp(a), [cp(m) for m in mem[:3]], "« %s » n’est pas %s ; les trois autres le sont." % (cp(a), g))
        it["key"] = "/".join(sorted(mem[:3]))
        return it
    return f


def grp(d, w1=10, w2=6):
    return [(w1, one_of(d)), (w2, odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


def pr(rows, fwd, back, w=16):
    return (w, pairs(px(rows), fwd, back, "%s: %s."))


def pairs(rows, fwd, back=None, expl="%s: %s."):
    """rows (key, value[, group]); fwd asks the value, back asks the key. Choices start with a capital letter."""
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
            return item(back % v, cp(k), [cp(x) for x in w], expl % (cp(k), v))
        pool = sorted({x[1] for x in same if x[1] != v})
        if len(pool) < 3:
            return None
        w = near(R, pool, v)
        if not w or not balanced(v, w):
            return None
        return item(fwd % k, cp(v), [cp(x) for x in w], expl % (cp(k), v))
    return f


def scen(rows, opts, q="%s", e="%s"):
    """rows (situation, answer[, explanation]); wrong answers from opts"""
    def f(R, lv):
        r = R.choice(rows)
        s, a = r[0], r[1]
        w = [o for o in opts if o != a]
        R.shuffle(w)
        return item(q % s, a, w[:3], (r[2] if len(r) > 2 else e % a))
    return f
