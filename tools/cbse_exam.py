# -*- coding: utf-8 -*-
"""
CBSE board exam practice (India): subject `cbse-class-10` (mathematics, science, english) and later `cbse-class-12`.
One unit = one NCERT chapter with 1000 questions (50 sets x 20, easy -> board level), in the question types of the
CBSE sample papers: MCQs, Assertion–Reason, statement questions ("Which of the statements are correct?",
"How many of the statements are correct?"), Match the columns, which pair is (not) matched, how many of the following,
and the chapter's own calculation and word problems.
Sources: the Class 10 chapter makers of this site (gen_in_maths_c10_*, in_sci10), the exam-style table makers of
in_exam, and per-chapter data in cbse_m10 / cbse_s10 (AR = assertion–reason rows, TF = true/false statements,
ROWS = two-column tables, GROUPS = {label: [members]}, own makers).
Runner:  python3 cbse_exam.py cbse-class-10 mathematics [slug|number ...] [--dry]
         seed: 1800000 (Class 10) / 1850000 (Class 12) + 10000 x section + sort
"""
import importlib
import random
import re
import sys
import random as _rnd
from ws_common import balance as _bal
from ws_common import write_unit
from sci_common import item, lesson
import in_exam as E
import in_common
import uk_alsci

UPDATED = "2026-12-16"
URL10 = "https://cbseacademic.nic.in/curriculum_2026.html"
EXAMS = {"cbse-class-10": ("CBSE Class 10", 1800000, URL10, 10),
         "cbse-class-12": ("CBSE Class 12", 1850000, URL10, 12)}
SECT = {"mathematics": (1, "Maths"), "science": (2, "Science"), "english": (3, "English"),
        "physics": (2, "Physics"), "chemistry": (3, "Chemistry"), "biology": (4, "Biology")}
plain = E.plain

# ------------------------------------------------------------------ sources
_M10 = {}


def m10_capture(fname):
    """sets [(title, [(maker(r), n)])] and the make() arguments of a Class 10 maths script"""
    if fname not in _M10:
        m = importlib.import_module(fname)
        got = {"sets": []}
        m.mix = lambda rnd, parts, seen: got["sets"].append(parts) or [None] * 20
        m.S = lambda t, items: t
        m.make = lambda *a: got.__setitem__("make", a)
        m.main()
        _M10[fname] = (m, got)
    return _M10[fname]


def m10_texts(fname):
    m, got = m10_capture(fname)
    a = got["make"]
    body = a[11]
    faq = a[12]
    return dict(body=body, faq=faq, std=a[7])


def m10_makers(fname, scale=1.0):
    m, got = m10_capture(fname)
    out = []
    n_sets = len(got["sets"])
    for i, parts in enumerate(got["sets"]):
        idx = round(4 * i / max(1, n_sets - 1))
        for f, n in parts:
            g = in_common.mid_ok(f)

            def fn(R, lv, g=g):
                it = g(R)
                return E.mpost(it) if it else None
            out.append((E.level_w(idx, n * scale), fn))
    return out


_S10 = {}


def s10_unit(slug):
    import in_sci10
    if not _S10:
        in_sci10.R = random.Random(1)
        uk_alsci._R[0] = in_sci10.R
        for u in in_sci10.UNITS(10):
            _S10[u["slug"]] = u
    return _S10[slug], in_sci10


def s10_makers(slug, scale=1.0):
    u, m = s10_unit(slug)
    spec = u["sets"]() if callable(u["sets"]) else u["sets"]
    out = []
    n_sets = len(spec)
    for i, (t, parts) in enumerate(spec):
        idx = round(4 * i / max(1, n_sets - 1))
        for f, n in parts:
            def fn(R, lv, f=f):
                uk_alsci._R[0] = R
                m.R = R
                it = f()
                return E.spost(dict(it)) if it else None
            out.append((E.level_w(idx, n * scale), fn))
    return out, spec, m


# ------------------------------------------------------------------ CBSE question types
AR_OPT = ["Both A and R are true, and R is the correct explanation of A.",
          "Both A and R are true, but R is not the correct explanation of A.",
          "A is true, but R is false.",
          "A is false, but R is true."]


def _ar_q(a, r):
    return ("<b>Assertion (A):</b> %s<br><b>Reason (R):</b> %s<br>Choose the correct option." % (a, r))


def ar_maker(rows):
    """rows: [(A true, A false, R true, R false)] where R explains A"""
    rows = [r for r in rows if len(r) == 4]
    n = len(rows)
    if n < 3:
        return None

    def f(R, lv):
        k = R.random()
        i = R.randrange(n)
        at, af, rt, rf = rows[i]
        if k < 0.30:
            a, r, ans, why = at, rt, 0, "Both statements are true, and R gives the reason why A is true."
        elif k < 0.55:
            j = R.choice([x for x in range(n) if x != i])
            a, r, ans = at, rows[j][2], 1
            why = "Both statements are true, but R does not explain A. A is true because: %s" % _low(rt)
        elif k < 0.78:
            a, r, ans = at, rf, 2
            why = "A is true. R is false: %s" % rt
        else:
            a, r, ans = af, rt, 3
            why = "A is false: %s R is true." % at
        others = [o for x, o in enumerate(AR_OPT) if x != ans]
        return item(_ar_q(a, r), AR_OPT[ans], others, why)
    return f


def _low(s):
    return s[0].lower() + s[1:] if s[:2] != s[:2].upper() else s


ROM = ["(i)", "(ii)", "(iii)", "(iv)"]


def _stmts(tf):
    """[(true, false)] -> pool of (text, is_true, correction)"""
    out = []
    for t, fl in tf:
        out.append((t, True, t))
        if fl:
            out.append((fl, False, t))
    return out


def st_maker(tf, topic):
    """statement questions: which of (i)–(iv) are correct / how many are correct / which one is (in)correct"""
    pool = _stmts(tf)
    trues = [p for p in pool if p[1]]
    falses = [p for p in pool if not p[1]]
    if len(trues) < 5 or len(falses) < 4:
        return None

    def pick(R, ntrue, k):
        # no true and false version of the same fact together
        ts = R.sample(trues, ntrue)
        used = {c for _, _, c in ts}
        fs = [p for p in falses if p[2] not in used]
        if len(fs) < k - ntrue:
            return None
        xs = ts + R.sample(fs, k - ntrue)
        R.shuffle(xs)
        return xs

    def f(R, lv):
        kind = R.random()
        if kind < 0.45:                                    # which are correct
            ntrue = R.choice([1, 2, 2, 3, 3])
            xs = pick(R, ntrue, 4)
            if not xs:
                return None
            good = [i for i, x in enumerate(xs) if x[1]]
            lab = lambda ids: (ROM[ids[0]] + " only") if len(ids) == 1 else (", ".join(ROM[i] for i in ids[:-1]) + " and " + ROM[ids[-1]] + (" only" if len(ids) < 4 else ""))
            import itertools
            cands = [list(c) for r in (1, 2, 3) for c in itertools.combinations(range(4), r) if list(c) != good]
            cands = [c for c in cands if len(c) == len(good) or abs(len(c) - len(good)) == 1]
            R.shuffle(cands)
            ws = [lab(c) for c in cands[:3]]
            q = "Consider the following statements about %s:<br>%s<br>Which of the above statements are correct?" % (topic, "<br>".join("%s %s" % (ROM[i], x[0]) for i, x in enumerate(xs)))
            e = " ".join("%s %s" % (ROM[i], "is correct." if x[1] else "is incorrect: " + x[2]) for i, x in enumerate(xs))
            return item(q, lab(good), ws, e)
        if kind < 0.70:                                    # how many are correct
            ntrue = R.choice([1, 2, 3, 4])
            xs = pick(R, ntrue, 4)
            if not xs:
                return None
            names = ["Only one", "Only two", "Only three", "All four"]
            ws = [w for w in names if w != names[ntrue - 1]]
            q = "Consider the following statements about %s:<br>%s<br>How many of the above statements are correct?" % (topic, "<br>".join("%s %s" % (ROM[i], x[0]) for i, x in enumerate(xs)))
            e = " ".join("%s %s" % (ROM[i], "is correct." if x[1] else "is incorrect: " + x[2]) for i, x in enumerate(xs))
            return item(q, names[ntrue - 1], ws, e)
        if kind < 0.85:                                    # which one is correct (wrong choices of about the same length)
            t = R.choice(trues)
            fs = [p for p in falses if p[2] != t[0] and len(p[0]) * 1.4 >= len(t[0])]
            if len(fs) < 3:
                return None
            fs = R.sample(fs, 3)
            if max(len(x[0]) for x in fs) * 1.4 < len(t[0]):
                return None
            return item("Which of the following statements about %s is correct?" % topic, t[0], [x[0] for x in fs],
                        "%s The other statements are false." % t[0])
        b = R.choice(falses)                               # which one is incorrect
        ts = [p for p in trues if p[0] != b[2] and len(p[0]) * 1.4 >= len(b[0])]
        if len(ts) < 3:
            return None
        ts = R.sample(ts, 3)
        return item("Which of the following statements about %s is <b>incorrect</b>?" % topic, b[0], [x[0] for x in ts],
                    "It is incorrect: %s" % b[2])
    return f


def pair_maker(rows, wrong_one):
    """which pair is (not) correctly matched? (like in_exam.pair_maker, with the four pairs of about the same length)"""
    rows, allowed = E._clean_rows(rows)
    vals = sorted({v for _, v in rows})
    if len(rows) < 5 or len(vals) < 4:
        return None
    fm = lambda p: "%s – %s" % (E._cap(p[0]), p[1])
    near = lambda a, b: max(len(a), len(b)) <= 1.4 * min(len(a), len(b))

    def bad_pair(R, avoid):
        for _ in range(60):
            k, v = R.choice(rows)
            w = R.choice(vals)
            if w in allowed[k] or k in avoid:
                continue
            return (k, w)
        return None

    def f(R, lv):
        if wrong_one:
            b = bad_pair(R, set())
            if not b:
                return None
            good = [p for p in rows if p[0] != b[0] and near(fm(p), fm(b))]
            good = list({p[0]: p for p in good}.values())
            if len(good) < 3:
                return None
            good = R.sample(good, 3)
            k, w = b
            return item("Which of the following pairs is <b>not</b> correctly matched?", fm(b), [fm(p) for p in good],
                        "%s goes with %s, not %s; the other three pairs are correct." % (E._cap(k), " / ".join(sorted(allowed[k])), w))
        g = R.choice(rows)
        bad = []
        for _ in range(80):
            b = bad_pair(R, {g[0]} | {x for x, _ in bad})
            if b and near(fm(b), fm(g)) and fm(b) not in [fm(x) for x in bad]:
                bad.append(b)
            if len(bad) == 3:
                break
        if len(bad) < 3:
            return None
        return item("Which of the following pairs is correctly matched?", fm(g), [fm(p) for p in bad],
                    "%s – %s is correct; in the other pairs the second item belongs with something else." % (E._cap(g[0]), g[1]))
    return f


def bank_maker(rows):
    """[(q, ans, [w, w, w], e)] -> each row once"""
    rows = list(rows)

    def f(R, lv):
        q, a, w, e = R.choice(rows)
        return item(q, a, list(w), e)
    return f


def data_makers(d, topic):
    """makers from a chapter data module part: dict with AR, TF, ROWS, GROUPS, BANK, OWN"""
    out = []
    ar = ar_maker(d.get("AR", []))
    tf = d.get("TF", []) + [(a[0], a[1]) for a in d.get("AR", [])]
    st = st_maker(tf, topic)
    w = d.get("W", {})
    if ar:
        out.append((lambda lv, k=w.get("ar", 1.0): k * (0.4 + lv), ar))
    if st:
        out.append((lambda lv, k=w.get("st", 0.7): k * (0.5 + lv), st))
    for rows in d.get("ROWS", []):
        for mk in (E.match_list(rows), pair_maker(rows, True), pair_maker(rows, False)):
            if mk:
                mk.table = True
                out.append((lambda lv, k=w.get("rows", 0.4): k * (0.5 + lv), mk))
    for g in d.get("GROUPS", []):
        for mk in (E.how_many(g), E.match_list(E.group_rows(g)), pair_maker(E.group_rows(g), True)):
            if mk:
                mk.table = True
                out.append((lambda lv, k=w.get("groups", 0.4): k * (0.5 + lv), mk))
    if d.get("BANK"):
        out.append((w.get("bank", 1.0), bank_maker(d["BANK"])))
    return out


# ------------------------------------------------------------------ units
def U(slug, dom, title, short, kb, ks, std, src, data=None, topic=None, chapter=None, tw=None):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, src=src, data=data or {},
                topic=topic or short, chapter=chapter, tw=tw)


def _texts(u):
    if u.get("text"):
        t = u["text"]
        return t["think"], t["ex"], t["mist"], t["faq"]
    think, ex, mist, faq = "", [], [], []
    for s in u["src"]:
        if s[0] == "m10":
            t = m10_texts(s[1])
            body, faq0 = t["body"], t["faq"]
            m = re.search(r"<h2>How it works</h2>(.*?)(<div class='sn-ex'>|<h2>Common mistakes</h2>)", body, re.S)
            think += m.group(1) if m else ""
            for exm in re.finditer(r"<div class='sn-ex'><span class='sn-ex-t'>Example</span><p class='sn-ex-q'>(.*?)</p>(.*?)<p class='sn-ex-a'>Answer: (.*?)</p></div>", body, re.S):
                ex.append((exm.group(1), re.findall(r"<p class='sn-ex-s'>(.*?)</p>", exm.group(2), re.S), exm.group(3)))
            mm = re.search(r"<h2>Common mistakes</h2><ul>(.*?)</ul>", body, re.S)
            mist += re.findall(r"<li>(.*?)</li>", mm.group(1), re.S) if mm else []
            faq += faq0
        elif s[0] == "m12":
            t = E.maths_texts(12, s[1])
            think += t["think"]
            ex += t["ex"]
            mist += t["mist"]
            faq += t["faq"]
        elif s[0] == "s12":
            x, _ = E.sci_unit(s[1], s[2])
            think += x["think"]
            ex += x["ex"]
            mist += x["mist"]
            faq += x["faq"]
        elif s[0] == "s10":
            x, _ = s10_unit(s[1])
            think += x["think"]
            ex += x["ex"]
            mist += x["mist"]
            faq += x["faq"]
    faq = [(q, a) for q, a in faq if not re.search(r"NCERT|worksheet", q + a)]
    return think, ex[:3], mist[:5], faq[:5]


def unit_makers(u):
    makers, tabs = [], []
    for s in u["src"]:
        if s[0] == "fn":
            makers += [((lambda lv, w=w: w), f) for w, f in s[1]]
        elif s[0] == "m10":
            makers += m10_makers(s[1], s[2] if len(s) > 2 else 1.0)
        elif s[0] == "m12":
            makers += E.maths_makers(12, s[1], s[2] if len(s) > 2 else 1.0)
            tspec = E.maths_spec(12, s[1])
            t = E.tables(tspec)
            for rows in t["rows"]:
                for mk in (E.match_list(rows), pair_maker(rows, True), pair_maker(rows, False)):
                    if mk:
                        mk.table = True
                        tabs.append((lambda lv: 0.5 + lv, mk))
        elif s[0] == "s12":
            mk, spec, m = E.sci_makers(s[1], s[2], s[3] if len(s) > 3 else 1.0)
            makers += mk
            t = E.tables(spec)
            fams = getattr(m, "FAM", {})
            for rows in t["rows"]:
                for mk2 in (E.match_list(rows), pair_maker(rows, True), pair_maker(rows, False)):
                    if mk2:
                        mk2.table = True
                        tabs.append((lambda lv: 0.5 + lv, mk2))
            for g in t["groups"]:
                rows = E.group_rows(g)
                for mk2 in (E.how_many(g, fams.get(id(g))), E.match_list(rows), pair_maker(rows, True)):
                    if mk2:
                        mk2.table = True
                        tabs.append((lambda lv: 0.5 + lv, mk2))
        elif s[0] == "s10":
            mk, spec, m = s10_makers(s[1], s[2] if len(s) > 2 else 1.0)
            makers += mk
            t = E.tables(spec)
            fams = getattr(m, "FAM", {})
            for rows in t["rows"]:
                for mk in (E.match_list(rows), pair_maker(rows, True), pair_maker(rows, False)):
                    if mk:
                        mk.table = True
                        tabs.append((lambda lv: 0.5 + lv, mk))
            for g in t["groups"]:
                rows = E.group_rows(g)
                for mk in (E.how_many(g, fams.get(id(g))), E.match_list(rows), pair_maker(rows, True)):
                    if mk:
                        mk.table = True
                        tabs.append((lambda lv: 0.5 + lv, mk))
    base_avg = sum(sum((w(i / 49.0) if callable(w) else w) for w, _ in makers) / 50 for i in [0]) if makers else 1.0
    base_avg = sum((w(0.5) if callable(w) else w) for w, _ in makers) or 1.0
    # CBSE-type makers (AR, statements, tables, banks, own makers) get about `share` of the unit
    for wt, fn in u["data"].get("OWN", []):
        makers.append((lambda lv, wt=wt: wt * base_avg / 6 * (0.7 + 0.6 * lv), fn))
    own = data_makers(u["data"], u["topic"]) + tabs
    own_avg = sum((w(0.5) if callable(w) else w) for w, _ in own) or 1.0
    share = u["data"].get("SHARE", 0.22)
    k = base_avg * share / (1 - share) / own_avg if makers else 1.0
    out = list(makers)
    for w, f in own:
        def g(R, lv, f=f):
            it = f(R, lv)
            return E.spost(it) if it else None
        g.table = getattr(f, "table", False)
        out.append(((lambda lv, w=w: k * (w(lv) if callable(w) else w)), g))
    return out


BAD = []


def make(exam, sect, u, sort, dry):
    ename, base, url, level = EXAMS[exam]
    n, sname = SECT[sect]
    G = E.EGen(base + 10000 * n + sort, u["data"].get("TABLES", 0.3))
    sets = G.sets(unit_makers(u))
    title = "%s %s: %s" % (ename, sname, u["title"])
    seo = "%s %s %s: 1000 Board Exam Questions (MCQ, Assertion–Reason)" % (ename, sname, u["title"])
    think, ex, mist, faq = _texts(u)
    body = lesson(think, ex, mist)
    meta = ("Free %s %s practice for the board exam: 1000 questions on %s with answers and explanations – MCQs, "
            "assertion–reason, statement and match-the-column questions, from easy to board level." % (ename, sname, u["short"]))
    for k in (title, seo, u["short"], meta, u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    blob = " ".join([title, meta, u["kb"], u["ks"], body, u["std"]] + [x for f in faq for x in f])
    if E.sleak(blob):
        BAD.append((u["slug"], plain(blob)[:200]))
        return
    ch = " (NCERT Chapter %d)" % u["chapter"] if u.get("chapter") else ""
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["title"], "domain": u["dom"],
            "standard_code": "%s %s: %s%s" % (ename, sname, u["title"], ch), "standard_url": url,
            "standard_text": u["std"] + " (Practice in the style of the CBSE board examination: sample-paper question types.)",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if not dry:
        _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))
        write_unit("in", exam, sect, unit)
    else:
        kinds = {}
        for s in sets:
            for it in s["items"]:
                k = "AR" if "Assertion (A)" in it["q"] else "ST" if "statements" in it["q"] else "LIST" if "List I" in it["q"] else "PAIR" if "pairs" in it["q"] else "HM" if "How many of the following" in it["q"] else "src"
                kinds[k] = kinds.get(k, 0) + 1
        print(u["slug"], kinds)
        import os, json
        if os.environ.get("CBDUMP"):
            json.dump(unit, open(os.path.join(os.environ["CBDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    import cbse_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, sect, want = args[0], args[1], args[2:]
    us = cbse_units.units(exam, sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(exam, sect, u, i, dry)
            print("ok", u["slug"])
    for b in BAD:
        print("BAD", b)
