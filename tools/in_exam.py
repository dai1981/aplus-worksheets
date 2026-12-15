# -*- coding: utf-8 -*-
"""
India entrance exams: JEE Main (subject `jee-main`: physics, chemistry, mathematics) and NEET (UG) (subject `neet`: physics,
chemistry, biology). One unit = one unit of the NTA syllabus with 1000 questions (50 sets x 20, easy -> exam level).
Questions come from the Class 11-12 makers of this site (NCERT chapters: gen_in_maths_c11_*/c12_*, in_s11p/c/b, in_s12p/c/b),
from exam-style questions built from their tables (Match List I with List II, which pair is (not) matched, how many of the
following ...), and from extra makers in in_exam_phys / in_exam_chem / in_exam_math.
Each source chapter's five sets run from easy to hard, so the level of the exam set picks mostly from the matching chapter set.
Runner:  python3 in_exam.py jee-main physics [slug|number ...] [--dry]
         seed: 840000 (JEE) / 870000 (NEET) + 10000 x section + sort
Units are in in_exam_units (JEE[section], NEET[section]).
"""
import random as _rnd
from ws_common import balance as _bal
import glob
import importlib
import math
import re
import sys
import random
from sci_common import item
from ws_common import write_unit
import uk_alsci
import uk_sci
import in_common
import in_sci

UPDATED = "2026-12-15"
EXAMS = {"jee-main": ("JEE Main", 840000, "https://jeemain.nta.nic.in/"),
         "neet": ("NEET (UG)", 870000, "https://neet.nta.nic.in/")}
SECT = {"physics": (1, "Physics"), "chemistry": (2, "Chemistry"), "mathematics": (3, "Mathematics"), "biology": (3, "Biology")}
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(in_common.GIRLS + in_common.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


# ------------------------------------------------------------------ the generator
class EGen:
    """50 sets x 20 different questions; makers [(weight or weight(lv), fn(R, lv))]"""

    def __init__(self, seed, share=0.3):
        self.R = random.Random(seed)
        self.seen = set()
        self.share = share

    def sets(self, makers):
        """each maker may give at most about twice its share (so one big maker cannot fill the last sets), unless a set gets stuck"""
        out = []
        avg = [sum((w(i / 49.0) if callable(w) else w) for i in range(50)) / 50 for w, _ in makers]
        tot_avg = sum(avg)
        cap = [int(1000 * a / tot_avg * 2.2) + 30 for a in avg]
        used = [0] * len(makers)
        istab = [getattr(f, "table", False) for _, f in makers]
        tcap = int(1000 * (self.share + 0.08))
        tused = 0
        for si in range(50):
            lv = si / 49.0
            ws = [(w(lv) if callable(w) else w) for w, _ in makers]
            items, tries = [], 0
            while len(items) < 20:
                tries += 1
                assert tries < 40000, ("not enough questions", si, len(items))
                free = tries > 4000
                act = [w if (free or used[i] < cap[i]) and (not istab[i] or tused < tcap or tries > 15000) else 0 for i, w in enumerate(ws)]
                tot = sum(act)
                if not tot:
                    act, tot = ws, sum(ws)
                r = self.R.random() * tot
                for i, w in enumerate(act):
                    r -= w
                    if r <= 0:
                        break
                fn = makers[i][1]
                try:
                    it = fn(self.R, lv)
                except (AssertionError, TypeError, ValueError, ZeroDivisionError, IndexError, KeyError, OverflowError):
                    it = None
                if not it:
                    continue
                k = NAMES.sub("N", plain(it["q"])) + "|" + plain(str(it["c"][it.get("a", 0)]))
                k = re.sub(r"\b(he|she|his|her|him)\b", "P", k)
                if k in self.seen:
                    continue
                self.seen.add(k)
                used[i] += 1
                tused += istab[i]
                items.append(it)
            out.append({"title": "%s %d" % (TIERS[si // 10], si % 10 + 1), "items": items})
        return out


def level_w(idx, n, spread=0.3):
    """weight of a chapter set idx (0..4) at exam level lv"""
    c = idx / 4.0
    return lambda lv: n * (math.exp(-((c - lv) ** 2) / (2 * spread ** 2)) + 0.08)


# ------------------------------------------------------------------ text fixes
def _mfix(t):
    """Class 11-12 maths: what in_common.make does to every item"""
    parts = re.split(r"(<svg.*?</svg>)", t, flags=re.S)
    parts = [p if p.startswith("<svg") else re.sub(r"(?<=[\s=(>])-(?=\d)", in_common.MINUS, p) for p in parts]
    t = in_common.indify(re.sub(r"(?<![\d.,/])\b1 (hour|minute|second|day|week|year|rupee|litre|metre)s\b", r"1 \1", "".join(parts)))
    return t


def mpost(it):
    m = re.match(r"(<svg.*?</svg>)(.*)$", it["q"], re.S)
    if m:
        it["q"] = m.group(2) + in_common.fig(m.group(1))
    it["q"] = re.sub(r"<svg (?!data-pf)", "<svg data-pf='lg' ", it["q"])
    it["q"], it["e"] = _mfix(it["q"]), _mfix(it["e"])
    it["c"] = [_mfix(c) for c in it["c"]]
    return it if in_common.ok(it) else None


_UNIT = re.compile(r"\s?(°|%|g\b|kg\b|mg\b|t\b|m\b|cm|mm|km|m²|m³|Pa\b|kPa|N\b|J\b|kJ|W\b|kW|V\b|A\b|s\b|K\b|min\b|h\b|days|years|people|ml\b|mL|L\b|m/s|km/h|breaths|times)")


def _com1(m):
    n, rest, prev = int(m.group()), m.string[m.end():m.end() + 10], m.string[max(0, m.start() - 7):m.start()]
    year = re.search(r"(\byear |\bsince |\buntil |\bby |\bfrom |\bof |\()$", prev, re.I) or re.match(r"(\)| was\b)", rest)
    if 1000 <= n <= 2500 and year and not _UNIT.match(rest):
        return m.group()
    return "{:,}".format(n)


def _sfix(t):
    """Class 11-12 science: what in_sci.build does (TRIM, G98, a/an)"""
    trim = lambda x: re.sub(r"(?<![\d.])(\d[\d,]*)\.(\d*?)0+(?![\d.])", lambda m: m.group(1) + ("." + m.group(2) if m.group(2) else ""), x)
    com = lambda x: re.sub(r"(?<![\d.,])(?<!in )(\d{4,})(?![\d.,])", _com1, x)
    t = re.sub(r"(^|>)([^<]*)", lambda m: m.group(1) + com(trim(m.group(2))), t)
    t = re.sub(r"(?<=[\s(=])-(?=\d)", "−", t)
    t = re.sub(r"9\.81(?!\d)", "9.8", t)
    t = re.sub(r"(?<![\d.,/])\b1 (hour|minute|second|day|week|year)s\b", r"1 \1", t)
    return re.sub(r"\b([Aa]) (alpha|electron|oxygen|ion\b|atom\b|object\b|α)", r"\1n \2", t)


SLEAK = [w for w in in_sci.LEAKS]


def sleak(t):
    if uk_sci.LEAK_RE.search(uk_sci._text_of(t)):
        return True
    txt = plain(t)
    return any((re.search(r"(?<![A-Za-z])%s(?![a-z])" % re.escape(w), txt) if w[0].isalpha() else w in txt) for w in SLEAK)


def spost(it):
    it["q"], it["e"] = _sfix(it["q"]), _sfix(it["e"])
    it["c"] = [_sfix(c) for c in it["c"]]
    if len(set(it["c"])) != 4 or "\\" in it["q"] + it["e"]:
        return None
    if sleak(it["q"] + " " + " ".join(it["c"]) + " " + it["e"]):
        return None
    return it


# ------------------------------------------------------------------ sources
_MATHS = {}


def maths_spec(level, slug):
    """the five sets of a Class 11/12 maths unit: [(title, [(maker(r), n)])]"""
    import in_sr
    if level not in _MATHS:
        got = {}
        orig = in_sr.U
        in_sr.U = lambda *a: got.__setitem__(a[2], a)
        try:
            for f in sorted(glob.glob("gen_in_maths_c%d_*.py" % level)):
                sys.modules.pop(f[:-3], None)
                importlib.import_module(f[:-3])
        finally:
            in_sr.U = orig
        _MATHS[level] = got
    return _MATHS[level][slug][-2]


def maths_texts(level, slug):
    maths_spec(level, slug)
    a = _MATHS[level][slug]
    return dict(think=a[11], ex=a[12], mist=a[13], faq=a[14], kb=a[9], ks=a[10], std=a[7], title=a[5])


def maths_makers(level, slug, scale=1.0):
    import in_sr
    out = []
    for i, (t, parts) in enumerate(maths_spec(level, slug)):
        for f, n in parts:
            g = in_common.mid_ok(in_sr.tidy(f))

            def fn(R, lv, g=g):
                it = g(R)
                return mpost(it) if it else None
            out.append((level_w(i, n * scale), fn))
    return out


_SCI = {}


def sci_unit(mod, slug):
    if mod not in _SCI:
        m = importlib.import_module(mod)
        m.R = random.Random(1)
        uk_alsci._R[0] = m.R
        _SCI[mod] = {u["slug"]: (u, m) for u in m.UNITS()}
    return _SCI[mod][slug]


def sci_spec(mod, slug):
    u, m = sci_unit(mod, slug)
    return (u["sets"]() if callable(u["sets"]) else u["sets"]), m


def sci_makers(mod, slug, scale=1.0):
    spec, m = sci_spec(mod, slug)
    out = []
    for i, (t, parts) in enumerate(spec):
        for f, n in parts:
            def fn(R, lv, f=f):
                uk_alsci._R[0] = R
                m.R = R
                it = f()
                return spost(dict(it)) if it else None
            out.append((level_w(i, n * scale), fn))
    return out, spec, m


# ------------------------------------------------------------------ exam-style makers from tables
def _walk(f, out, seen):
    if id(f) in seen:
        return
    seen.add(id(f))
    for c in getattr(f, "__closure__", None) or ():
        try:
            v = c.cell_contents
        except ValueError:
            continue
        if callable(v):
            _walk(v, out, seen)
        elif isinstance(v, list) and len(v) >= 4 and all(isinstance(r, tuple) and len(r) >= 2 and isinstance(r[0], str) and isinstance(r[1], str) for r in v):
            if id(v) not in {id(x) for x in out["rows"]}:
                out["rows"].append(v)
        elif isinstance(v, dict) and v and all(isinstance(k, str) and isinstance(x, list) and all(isinstance(y, str) for y in x) for k, x in v.items()):
            if id(v) not in {id(x) for x in out["groups"]}:
                out["groups"].append(v)


def tables(spec):
    out = {"rows": [], "groups": []}
    seen = set()
    for t, ps in spec:
        for f, n in ps:
            _walk(f, out, seen)
    return out


def _cap(s):
    """capital letter only for an ordinary lower-case word (not k (kilo), pH, mRNA, x-axis)"""
    w = re.match(r"[a-z]+", s or "")
    if not w or (len(w.group()) < 3 and w.group() not in ("a", "an")) or s[len(w.group()):len(w.group()) + 1] not in (" ", "", ",", ";"):
        return s
    return s[0].upper() + s[1:]


def _ok_cell(s):
    return len(plain(s)) <= 90 and "%" not in s


def _clean_rows(rows):
    """(key, value) pairs; a key may have several allowed values"""
    rows = [(r[0], r[1]) for r in rows if _ok_cell(r[0]) and _ok_cell(r[1])]
    allowed = {}
    for k, v in rows:
        allowed.setdefault(k, set()).add(v)
    # values shared by several keys are fine in a list, but a key must not match another listed value
    return rows, allowed


def match_list(rows):
    rows, allowed = _clean_rows(rows)
    if len({k for k, _ in rows}) < 5 or len({v for _, v in rows}) < 5:
        return None
    R_ = "ABCD"
    RN = ["I", "II", "III", "IV"]

    def f(R, lv):
        pick = R.sample(rows, 4)
        ks = [k for k, _ in pick]
        vs = [v for _, v in pick]
        if len(set(ks)) < 4 or len(set(vs)) < 4:
            return None
        order = list(range(4))
        R.shuffle(order)                      # List II order
        lst2 = [vs[i] for i in order]
        right = [order.index(i) for i in range(4)]        # key i -> position in List II

        def ok_code(code):
            return all(lst2[code[i]] in allowed[ks[i]] for i in range(4))
        code_s = lambda c: ", ".join("%s–%s" % (R_[i], RN[c[i]]) for i in range(4))
        wrong = []
        tries = 0
        while len(wrong) < 3 and tries < 200:
            tries += 1
            c = list(right)
            if R.random() < 0.6:
                a, b = R.sample(range(4), 2)
                c[a], c[b] = c[b], c[a]
            else:
                R.shuffle(c)
            if c != right and not ok_code(c) and c not in wrong:
                wrong.append(c)
        if len(wrong) < 3:
            return None
        tab = ("<table class='sn-table'><tr><th colspan='2'>List I</th><th colspan='2'>List II</th></tr>" +
               "".join("<tr><td>%s.</td><td>%s</td><td>%s.</td><td>%s</td></tr>" % (R_[i], _cap(ks[i]), RN[i], _cap(lst2[i])) for i in range(4)) + "</table>")
        q = "Match List I with List II.%s Choose the correct answer." % tab
        e = "; ".join("%s → %s" % (_cap(ks[i]), lst2[right[i]]) for i in range(4)) + "."
        return item(q, code_s(right), [code_s(c) for c in wrong], e)
    return f


def pair_maker(rows, wrong_one):
    """which pair is (not) correctly matched?"""
    rows, allowed = _clean_rows(rows)
    vals = sorted({v for _, v in rows})
    if len(rows) < 5 or len(vals) < 4:
        return None

    def f(R, lv):
        n_bad = 1 if wrong_one else 3
        good = R.sample(rows, 4 - n_bad)
        bad = []
        tries = 0
        while len(bad) < n_bad and tries < 100:
            tries += 1
            k, v = R.choice(rows)
            w = R.choice(vals)
            if w in allowed[k] or (k, w) in bad or k in [x for x, _ in good + bad]:
                continue
            bad.append((k, w))
        if len(bad) < n_bad or len({k for k, _ in good}) < len(good):
            return None
        fm = lambda p: "%s – %s" % (_cap(p[0]), p[1])
        if wrong_one:
            k, w = bad[0]
            return item("Which of the following pairs is <b>not</b> correctly matched?", fm(bad[0]), [fm(p) for p in good],
                        "%s goes with %s, not %s; the other three pairs are correct." % (_cap(k), " / ".join(sorted(allowed[k])), w))
        k, v = good[0]
        return item("Which of the following pairs is correctly matched?", fm(good[0]), [fm(p) for p in bad],
                    "%s – %s is correct; in the other pairs the second item belongs with something else." % (_cap(k), v))
    return f


def how_many(groups, fams=None):
    labels = sorted(groups)
    fams = fams or [labels]
    if sum(len(v) for v in groups.values()) < 8:
        return None

    def f(R, lv):
        lab = R.choice(labels)
        fam = [k for fm in fams if lab in fm for k in fm] or labels
        near = sorted({x for k in fam if k != lab for x in groups[k]})
        far = sorted({x for k in labels if k not in fam for x in groups[k]})
        others = near if len(near) >= 4 else near + far
        mem = groups[lab]
        size = 5 if R.random() < 0.6 else 4
        k = R.randint(1, min(size - 1, len(mem)))
        if size - k > len(others):
            return None
        xs = R.sample(mem, k) + R.sample(others, size - k)
        R.shuffle(xs)
        lst = "".join("<li>%s</li>" % _cap(x) for x in xs)
        q = "How many of the following fit the description “%s”?<ol type='a'>%s</ol>" % (lab, lst)
        ws = [str(x) for x in range(0, size + 1) if x != k]
        R.shuffle(ws)
        ins = [x for x in xs if x in mem]
        names = [_cap(x) for x in ins]
        lst_e = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        e = "%s %s %s: <b>%d</b>." % (lst_e, "fits" if len(ins) == 1 else "fit", "“%s”" % lab, k)
        return item(q, str(k), ws[:3], e)
    return f


def group_rows(groups):
    return [(x, lab) for lab, xs in groups.items() for x in xs]


def table_makers(spec, mod, weight):
    """exam-style makers from the tables of a chapter (weights spread over all levels, a little more at the top)"""
    t = tables(spec)
    fams = getattr(mod, "FAM", {}) if mod else {}
    out = []
    w = lambda lv: weight * (0.5 + lv)
    for rows in t["rows"]:
        for mk in (match_list(rows), pair_maker(rows, True), pair_maker(rows, False)):
            if mk:
                out.append(mk)
    for g in t["groups"]:
        mk = how_many(g, fams.get(id(g)))
        if mk:
            out.append(mk)
        rows = group_rows(g)
        mk = match_list(rows)
        if mk:
            out.append(mk)
        mk = pair_maker(rows, True)
        if mk:
            out.append(mk)
    def wrap(f):
        def g(R, lv):
            it = f(R, lv)
            return spost(it) if it else None
        return g
    return [(w, wrap(f)) for f in out]


# ------------------------------------------------------------------ units
def unit_makers(src, share=None):
    """src: [("m", 11, slug) | ("s", mod, slug) | ("x", [(weight, fn)])]; exam-style table questions get about `share` of the unit"""
    makers, tabs = [], []
    for s in src:
        if s[0] == "m":
            makers += maths_makers(s[1], s[2], s[3] if len(s) > 3 else 1.0)
        elif s[0] == "s":
            mk, spec, m = sci_makers(s[1], s[2], s[3] if len(s) > 3 else 1.0)
            makers += mk
            tabs += table_makers(spec, m, 1.0)
        else:
            for w, f in s[1]:
                def g(R, lv, f=f):
                    it = f(R, lv)
                    return spost(it) if it else None
                makers.append((w, g))
    if tabs:
        share = 0.3 if share is None else share
        base = lambda lv: sum((w(lv) if callable(w) else w) for w, _ in makers)
        k = share / (1 - share) / len(tabs)
        tabs = [(lambda lv, w=w: k * base(lv) * w(lv) / (0.5 + lv) * (0.7 + 0.6 * lv), f) for w, f in tabs]
        for _, f in tabs:
            f.table = True
    return makers + tabs


BAD = []


def make(exam, sect, u, sort, dry):
    ename, base, url = EXAMS[exam]
    n, sname = SECT[sect]
    assert len("%s %s: %s" % (ename, sname, u["title"])) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    G = EGen(base + 10000 * n + sort, 0.3 if u.get("tw") is None else u["tw"])
    sets = G.sets(unit_makers(u["src"], u.get("tw")))
    title = "%s %s: %s" % (ename, sname, u["title"])
    short = u["short"]
    seo = "%s %s: %s – 1000 Practice Questions" % (ename, sname, u["title"])
    for k in (title, seo, short, u["meta"], u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    from sci_common import lesson
    body = lesson(u["think"], u["ex"], u["mist"])
    blob = " ".join([title, u["meta"], u["kb"], u["ks"], body, u["std"]] + [x for f in u["faq"] for x in f])
    if sleak(blob):
        BAD.append((u["slug"], plain(blob)[:200]))
        return
    meta = u["meta"]
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": u["dom"],
            "standard_code": "%s %s: %s" % (ename, sname, u["code"]), "standard_url": url,
            "standard_text": u["std"] + " (Practice in the style of %s, the national entrance test run by the NTA.)" % ename,
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if not dry:
        _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
        write_unit("in", exam, sect, unit)


if __name__ == "__main__":
    import in_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, sect, want = args[0], args[1], args[2:]
    us = in_exam_units.units(exam, sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(exam, sect, u, i, dry)
            print("ok", u["slug"])
    for b in BAD:
        print("BAD", b)
