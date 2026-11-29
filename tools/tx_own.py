# -*- coding: utf-8 -*-
"""
Texas science: self-made units for the TEKS student expectations that the reused NGSS units (tx_sci.G) do not cover.
  Units: tx_own_lo (kindergarten - grade 5), tx_own_ms (grades 6 - 8), tx_own_hs (biology, chemistry, physics, ESS),
  each with UNITS(grade) -> [H(...)]. Sort numbers follow the reused units of the grade (len(tx_sci.G[grade]) + i).
  H(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, calc=, bank=, pic=)
    T: three tables, each (set title, rows, fwd, back[, extra]) or (set title, {group: [items]})
    rows: [(key, value)] or [(key, value, tag)] (wrong answers only from rows with the same tag)
  python3 tx_own.py grade-6 [slug|n ...]    seed: 89500 + 100 * n + sort
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item, lesson, kid_lesson, make, KIDS
import sci_kids
import tx_sci

MODULE = {g: "tx_own_lo" for g in ("kindergarten", "grade-1", "grade-2", "grade-3", "grade-4", "grade-5")}
MODULE.update({g: "tx_own_ms" for g in ("grade-6", "grade-7", "grade-8")})
MODULE.update({g: "tx_own_hs" for g in ("biology", "chemistry", "physics", "earth-systems-science")})
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space",
          "earths-systems", "engineering-design", "working-scientifically"}
BAD = re.compile(r"NGSS|\bGrade \d|[Kk]indergarten|[Mm]iddle school|[Hh]igh school|colour|metre|litre|centre|behaviour|ß")


def _txt(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where):
    t = _txt(s)
    m = BAD.search(t)
    assert not m, ("bad word", where, t[max(0, m.start() - 40):m.end() + 40])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("space", where, t[:80])
    assert " ," not in t and " ." not in t, ("punct", where, t[:80])
    assert ".." not in t, ("dots", where, t[:80])
    return s


def esc(t):
    t = t.replace(" 1 half-lives", " 1 half-life").replace("= 1 half-lives", "= 1 half-life")
    t = re.sub(r"(?<![\w'-])([Aa]) (?=(?!uni|use|usu|eu|one|ura|Uni|Use|Eu|One|Ura)[aeiouAEIOU])", lambda m: m.group(1) + "n ", t)
    return t.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…")


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


def up1(s):
    return s[:1].upper() + s[1:] if s else s


# ------------------------------------------------------------ numbers (US style: 1,000 and decimal point)
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sci(x, d=3):
    m, e = (("%." + str(d - 1) + "e") % x).split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return "%s × 10%s" % (m, str(int(e)).translate(SUP).replace("-", "⁻"))


def num(x, d=3):
    """d significant figures (trailing zeros dropped); ≥ 10⁷ or < 10⁻³ in scientific notation"""
    if x != 0 and (abs(x) >= 1e7 or abs(x) < 1e-3):
        return sci(x, d).replace("-", "−")
    if isinstance(x, int) or float(x).is_integer():
        s = "{:,}".format(int(round(x)))
    else:
        s = ("%." + str(d) + "g") % x
        if "e" in s:
            v = float(s)
            s = "{:,}".format(int(v)) if v.is_integer() else repr(v)
        elif "." in s:
            ip, fp = s.split(".")
            s = "{:,}".format(int(ip)) + "." + fp if len(ip.lstrip("-")) >= 4 else s
    return s.replace("-", "−")


def nq(q, ans, wrongs, unit, e, d=3):
    a = num(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        try:
            s = num(w, d)
        except (TypeError, ValueError, OverflowError):
            continue
        if s != a and s not in out and not s.startswith("−") and s != "0":
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("°", "%", "°C") else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


# ------------------------------------------------------------ question kinds
class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe=None, match=True, sep=" – ", extra=()):
        R = self
        tag = {}
        for r in rows:
            tag[(r[0], r[1])] = r[2] if len(r) > 2 else None
        rows = [(r[0], r[1]) for r in rows]
        tk = {r[0]: tag[r] for r in rows}
        tv = {r[1]: tag[r] for r in rows}
        keys = sorted({k for k, _ in rows})
        vals = sorted({v for _, v in rows})
        good = set(rows)

        def bad_pairs(n):
            out = set()
            for _ in range(80):
                k = R.R.choice(keys)
                v = R.R.choice([x for x in vals if tv[x] == tk[k]])
                if (k, v) not in good:
                    out.add((k, v))
                if len(out) >= n:
                    break
            return sorted(out)

        def dot(e):
            e = e if e.endswith((".", "?", "!")) else e + "."
            return up1(e)

        def mk():
            k, v = R.R.choice(rows)
            t = tag[(k, v)]
            same = {vv for kk, vv in rows if kk == k}
            r = R.R.random()
            if match and r < 0.25 and len(rows) >= 4:
                if R.R.random() < 0.5:
                    w = bad_pairs(3)
                    if len(w) < 3 or len({a for a, _ in w} | {k}) < 4:
                        return None
                    return it("Which pair is matched correctly?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Which pair is NOT matched correctly?", bk + sep + bv, [a + sep + c for a, c in w], "The correct match for %s is: %s." % (bk, right[0]))
            if back and r < 0.6:
                kk = {a for a, b in rows if b == v}
                w = [x for x in keys if x not in kk and tk[x] == t]
                if len(w) < 3:
                    return None
                return it(back.format(v=v), k, R.R.sample(w, 3), dot((fe or "{k}: {v}").format(k=k, v=v)))
            w = [x for x in vals if x not in same and tv[x] == t] + [x for x in extra if x not in same]
            if len(w) < 3:
                return None
            return it(fwd.format(k=k), v, R.R.sample(w, 3), dot((fe or "{k}: {v}").format(k=k, v=v)))
        return mk

    def G(self, groups, pos="Which of these is {g}?", neg="Which of these is NOT {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s: %s." % (up1(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s: %s." % (up1(a), g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["Which statement about %s is true?", "Which sentence about %s is correct?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["Which statement about %s is false?", "Which sentence about %s is NOT correct?"]) % topic
            return it(stem, f, w, "That statement is false. %s" % c)
        return mk

    def B(self, rows):
        its = [it(*r) for r in rows]
        R = self

        def mk():
            return copy.deepcopy(R.R.choice(its))
        return mk

    def F(self, fn):
        R = self

        def mk():
            return fn(R.R)
        return mk


def H(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=None, bank=None, pic=None, s4=None):
    assert len(T) == 3 and tp in TOPICS, slug
    for s in TFt + [a for a, _ in TFf]:
        assert s.endswith("."), (slug, s)

    def part(K_, t):
        if isinstance(t[1], dict):
            return K_.G(t[1], *(t[2:4] if len(t) >= 4 else ()))
        name, rows, fwd, back = t[:4]
        return K_.P(rows, fwd, back, extra=t[4] if len(t) > 4 else (), fe=t[5] if len(t) > 5 else None)

    def sets(K_):
        out = [(t[0], [(part(K_, t), 20)]) for t in T]
        if calc and bank:
            mix = [(K_.F(calc), 12), (K_.B(bank), min(8, len(bank) - 3))]
            mix.append((part(K_, T[0]), 20 - sum(n for _, n in mix)))
        elif calc:
            mix = [(K_.F(calc), 15), (part(K_, T[1]), 5)]
        elif bank:
            n = min(20, len(bank) - 3)
            mix = [(K_.B(bank), n)] + ([(part(K_, T[1]), 20 - n)] if n < 20 else [])
        else:
            mix = [(part(K_, T[0]), 7), (part(K_, T[1]), 7), (part(K_, T[2]), 6)]
        out.append((s4 or ("Calculations and problems" if calc else "Mixed review"), mix))
        out.append(("True or false?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, code=code, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks,
                think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp, pic=pic)


def seed_of(grade, sort):
    return 89500 + 100 * tx_sci.GN[grade] + sort


def build(grade, u, sort):
    n = tx_sci.GN[grade]
    U_ = Unit(seed_of(grade, sort))
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    exs = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    mist = [esc(m) for m in u["mist"]]
    if grade in KIDS:
        lead, points = u["think"]
        body = kid_lesson(sci_kids.row(u["pic"], letters=False), esc(lead), [esc(p) for p in points], exs, mist)
    else:
        body = lesson(esc(u["think"]), exs, mist)
    faq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    lab = tx_sci.label(grade)
    course = {9: "Biology", 10: "Chemistry", 11: "Physics", 12: "Earth Systems Science"}.get(n)
    std = u["std"] + " (summary of the Texas Essential Knowledge and Skills for %s, 19 TAC §%s)" % (
        "Science, %s" % lab if course is None else course, tx_sci.SEC[n])
    if n <= 8:
        meta = "Free Texas %s science worksheets on %s (TEKS %s): %s. 100 practice questions with answers." % (
            "kindergarten" if n == 0 else lab, u["short"].lower() if u["short"][1:2].islower() else u["short"], u["code"], u["what"])
        seo = "%s Science: %s Worksheets (TEKS)" % (lab, u["title"])
    else:
        meta = "Free Texas %s worksheets on %s (TEKS %s): %s. 100 questions with answers." % (
            lab, u["short"].lower() if u["short"][1:2].islower() else u["short"], u["code"], u["what"])
        seo = "%s Worksheets (%s, TEKS)" % (u["title"], lab)
    if len(seo) > 95:
        seo = "%s Worksheets (%s, TEKS)" % (u["short"], lab)
    url = tx_sci.URL["a"] if n <= 5 else tx_sci.URL["b"] if n <= 8 else tx_sci.URL["c"]
    make(grade, u["slug"], sort, u["code"], std, u["title"], seo, u["short"], meta, u["kb"], u["ks"], body, faq, sets,
         domain=u["dom"], country="us-tx", url=url)


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    base = len(tx_sci.G[grade])
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, base + i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import tx_own
    tx_own.main()
