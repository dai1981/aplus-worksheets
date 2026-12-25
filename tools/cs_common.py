# -*- coding: utf-8 -*-
"""
Computing / computer science worksheets (apu2): shared parts.
  U(slug, dom, title, short, what, kb, ks, think, ex, mist, faq, sets, pic=None)
    sets: lambda K, L: [(set title, [(maker, n), ...]) x 5]   K: question kinds (P, G, TF, B, F), L: level (L.d code dialect)
  build(cfg, grade, u, sort, code, std)   cfg: country settings (uk_cs.CFG, us_cs.CFG)
  Questions are written in British English; us_text() turns a US unit into American spelling.
"""
import re
import copy
from sci_common import Unit, item, lesson, kid_lesson, write_unit
import sci_kids

UPDATED = "2026-12-07"


def up1(s):
    return s[:1].upper() + s[1:] if s else s


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


def dot(e):
    e = e if e.endswith((".", "?", "!", ")")) else e + "."
    return up1(e)


# ------------------------------------------------------------ spelling
US = [("colour", "color"), ("Colour", "Color"), ("favourite", "favorite"), ("behaviour", "behavior"), ("Behaviour", "Behavior"),
      ("organis", "organiz"), ("Organis", "Organiz"), ("recognis", "recogniz"), ("Recognis", "Recogniz"), ("analyse", "analyze"), ("Analyse", "Analyze"), ("minimis", "minimiz"), ("maximis", "maximiz"), ("optimis", "optimiz"), ("Optimis", "Optimiz"),
      ("prioritis", "prioritiz"), ("summaris", "summariz"), ("categoris", "categoriz"), ("authoris", "authoriz"),
      ("Authoris", "Authoriz"), ("customis", "customiz"), ("visualis", "visualiz"), ("standardis", "standardiz"),
      ("normalis", "normaliz"), ("Normalis", "Normaliz"), ("serialis", "serializ"), ("initialis", "initializ"),
      ("Initialis", "Initializ"), ("digitis", "digitiz"), ("synchronis", "synchroniz"), ("memoris", "memoriz"),
      ("centre", "center"), ("Centre", "Center"), ("licence", "license"), ("Licence", "License"), ("grey", "gray"),
      ("labelled", "labeled"), ("labelling", "labeling"), ("travelling", "traveling"), ("cancelled", "canceled"),
      ("modelling", "modeling"), ("catalogue", "catalog"), ("programmes", "programs"), ("programme", "program"), ("Programme", "Program"),
      ("defence", "defense"), ("offence", "offense"), ("Mum", "Mom"), ("mum", "mom"), ("maths", "math"), ("Maths", "Math"),
      ("pupils", "students"), ("pupil", "student"), ("practise", "practice"), ("judgement", "judgment"),
      ("enrol", "enroll"), ("fulfil ", "fulfill "), ("Year ", "Grade ")]
UK_BAD = re.compile(r"\b(color|favorite|behavior|organiz|recogniz|analyz|center|gray|Mom|math\b|Grade \d)")
US_BAD = re.compile(r"\b(colour|favourite|behaviour|organis|recognis|analys(e|ed|ing)\b|centre|grey|Mum\b|maths|pupils?|Year \d)")


WHOLE = {"programmes", "programme", "Programme", "Mum", "mum", "grey", "maths", "Maths", "pupils", "pupil", "enrol", "practise"}


def us_text(s):
    for a, b in US:
        s = re.sub(r"\b" + re.escape(a) + (r"\b" if a in WHOLE else ""), b, s)
    return s


def a_an(t):
    return re.sub(r"(?<![\w'-])([Aa]) (?=(?!uni|use|usu|eu|one|ura|Uni|Use|Eu|One|Ura|URL|USB|OR\b|AND\b|NOT\b|XOR\b|and\b|or\b|is\b|in\b|at\b|of\b|if\b|as\b)[aeiouAEIOU8])",
                  lambda m: m.group(1) + "n ", t)


def esc(t):
    return a_an(t).replace("...", "…")


# ------------------------------------------------------------ numbers
def num(x):
    if isinstance(x, float) and not x.is_integer():
        s = ("%.3f" % x).rstrip("0").rstrip(".")
        return s
    return "{:,}".format(int(x))


def nq(q, ans, wrongs, unit, e, fmt=num):
    """number answer with wrong answers from real mistakes (duplicates and negatives dropped). None when fewer than 3."""
    a = fmt(ans)
    out = []
    for w in wrongs:
        if w is None:
            continue
        try:
            if w < 0:
                continue
            s = fmt(w)
        except (TypeError, ValueError, OverflowError):
            continue
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = ((" " if unit[:1].isalnum() else "") + unit) if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def sq(q, ans, wrongs, e):
    """text answer: wrong answers that differ from the answer and from each other"""
    out = []
    for w in wrongs:
        w = str(w)
        if w.strip().lower() != str(ans).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(ans), out[:3], e)


# ------------------------------------------------------------ question kinds
class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe="{k}: {v}", match=True, sep=" – ", extra=()):
        """rows [(key, value[, tag])]: fwd 'What is {k}?' -> value, back '... {v}?' -> key, and matching pairs"""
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

        def mk():
            k, v = R.R.choice(rows)
            t = tag[(k, v)]
            same = {vv for kk, vv in rows if kk == k}
            r = R.R.random()
            if match and r < 0.2 and len(rows) >= 5:
                if R.R.random() < 0.5:
                    w = bad_pairs(3)
                    if len(w) < 3 or len({a for a, _ in w} | {k}) < 4:
                        return None
                    return it("Which pair is matched correctly?", k + sep + v, [a + sep + b for a, b in w], dot(fe.format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Which pair is NOT matched correctly?", bk + sep + bv, [a + sep + c for a, c in w],
                          dot(fe.format(k=bk, v=right[0])))
            if back and r < 0.6:
                kk = {a for a, b in rows if b == v}
                w = [x for x in keys if x not in kk and tk[x] == t]
                if len(w) < 3:
                    return None
                return it(back.format(v=v), k, R.R.sample(w, 3), dot(fe.format(k=k, v=v)))
            w = [x for x in vals if x not in same and tv[x] == t] + [x for x in extra if x not in same]
            if len(w) < 3:
                return None
            return it(fwd.format(k=k), v, R.R.sample(w, 3), dot(fe.format(k=k, v=v)))
        return mk

    def G(self, groups, pos="Which of these is {g}?", neg="Which of these is NOT {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3 and not g.startswith("not "):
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
        for s in true + [a for a, _ in false]:
            assert s.endswith("."), s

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

    def F(self, fn, *a, **kw):
        R = self

        def mk():
            return fn(R.R, *a, **kw)
        return mk


class Level:
    """what the generators need to know about the class: code dialect, kids, country"""
    def __init__(self, d="py", kids=False, cc="uk", n=0):
        self.d, self.kids, self.cc, self.n = d, kids, cc, n


# ------------------------------------------------------------ unit
def U(slug, dom, title, short, what, kb, ks, think, ex, mist, faq, sets, pic=None, tfx=None):
    return dict(slug=slug, dom=dom, title=title, short=short, what=what, kb=kb, ks=ks, think=think, ex=ex,
                mist=mist, faq=faq, sets=sets, pic=pic)


def _plain(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where, bad):
    t = _plain(s)
    m = bad.search(t)
    assert not m, ("bad word", where, t[max(0, m.start() - 40):m.end() + 40])
    assert "\\" not in s, where
    assert ".." not in t.replace("…", ""), ("dots", where, t[:80])
    assert " ," not in t and " ." not in t.replace(" .length", "").replace(" .append", ""), ("punct", where, t[:80])
    return s


def build(cfg, grade, u, sort, code, std, seed, L):
    """cfg: dict(country, subject, kids (grades with picture lessons), us (bool), url(grade), label(grade), domain(dom),
    seo(label, title), meta(label, u, code), std_tail(grade))"""
    us = cfg["us"]
    fix = cfg.get("fix") or (lambda s: s)
    conv = (lambda s: fix(us_text(s))) if us else fix
    bad = cfg.get("bad") or (UK_BAD if not us else US_BAD)
    bad = re.compile(bad.pattern + "|" + cfg["leak"]) if cfg.get("leak") else bad
    U_ = Unit(seed)
    sets = U_.sets(u["sets"](K(U_.R), L))
    for s in sets:
        s["title"] = conv(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = conv(esc(x["q"])), conv(esc(x["e"]))
            x["q"] = re.sub(r"Which law or licen[cs]e software whose", "What is the name for software whose", x["q"])
            x["c"] = [conv(esc(c)) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"], bad)
            assert len({c.strip().lower() for c in x["c"]}) == 4, x
    exs = [(conv(esc(q)), [conv(esc(t)) for t in st], conv(esc(a))) for q, st, a in u["ex"]]
    mist = [conv(esc(m)) for m in u["mist"]]
    kids = grade in cfg["kids"]
    if kids:
        lead, points = u["think"]
        body = kid_lesson(u["pic"], conv(esc(lead)), [conv(esc(p)) for p in points], exs, mist)
    else:
        body = lesson(conv(esc(u["think"])), exs, mist)
    faq = [(conv(esc(q)), conv(esc(a))) for q, a in u["faq"]]
    title, short, kb, ks, what = (conv(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["what"]))
    std = conv(std)
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"], bad)
    for s in (title, short, kb, ks, what):
        assert "<" not in s, s
    if kids:
        assert len(title) <= 40 and len(kb) <= 40 and len(ks) <= 90, (u["slug"], len(title), len(kb), len(ks))
    else:
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    lab = cfg["label"](grade)
    seo = cfg["seo"](grade, title, short)
    assert len(seo) <= 95, seo
    meta = cfg["meta"](grade, short, what, code)
    unit = {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short,
        "domain": cfg["domain"](u["dom"], grade),
        "standard_code": code, "standard_url": cfg["url"](grade), "standard_text": std + cfg["std_tail"](grade),
        "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    }
    write_unit(cfg["country"], cfg["subject"], grade, unit)
    return lab
