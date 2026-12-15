# -*- coding: utf-8 -*-
"""
Polska: egzamin ósmoklasisty i matura (CKE).
country `pl`, subject `egzamin-osmoklasisty`（jezyk-polski, matematyka, jezyk-angielski）i `matura`（jezyk-polski, matematyka, jezyk-angielski, biologia, chemia, fizyka, geografia）.
Jednostka = jeden dział wymagań egzaminacyjnych, 1000 zadań (50 serii × 20, in_exam.EGen).
Źródła: m = pl_run（matematyka）, s = pl_sci, l = pl_pol, e = en_pl_<grade>, x = pl_exam_own.
  python3 pl_exam.py matura biologia [slug|numer …] [--dry]      seed: 1700000 + 10000 × przedmiot + sort
Jednostki są w pl_exam_units.
"""
import importlib
import os
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import pl_common as N

UPDATED = "2026-12-15"
URL = "https://cke.gov.pl/"
AREA = {("egzamin-osmoklasisty", "jezyk-polski"): (1, "język polski"), ("egzamin-osmoklasisty", "matematyka"): (2, "matematyka"),
        ("egzamin-osmoklasisty", "jezyk-angielski"): (3, "język angielski"),
        ("matura", "jezyk-polski"): (4, "język polski"), ("matura", "matematyka"): (5, "matematyka"), ("matura", "jezyk-angielski"): (6, "język angielski"),
        ("matura", "biologia"): (7, "biologia"), ("matura", "chemia"): (8, "chemia"), ("matura", "fizyka"): (9, "fizyka"), ("matura", "geografia"): (10, "geografia")}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(N.GIRLS + N.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c).lower() for c in it["c"]}) == 4


# ------------------------------------------------------------------ combineren en tellen uit de tabellen van een unit
def combineer(rows):
    rows, allowed = in_exam._clean_rows(rows)
    if len({k for k, _ in rows}) < 5 or len({v for _, v in rows}) < 5:
        return None
    L1, L2 = "ABCD", "1234"

    def f(R, lv):
        pick = R.sample(rows, 4)
        ks, vs = [k for k, _ in pick], [v for _, v in pick]
        if len(set(ks)) < 4 or len(set(vs)) < 4:
            return None
        order = list(range(4))
        R.shuffle(order)
        lst2 = [vs[i] for i in order]
        right = [order.index(i) for i in range(4)]
        ok = lambda c: all(lst2[c[i]] in allowed[ks[i]] for i in range(4))
        code = lambda c: ", ".join("%s–%s" % (L1[i], L2[c[i]]) for i in range(4))
        wrong, tries = [], 0
        while len(wrong) < 3 and tries < 200:
            tries += 1
            c = list(right)
            if R.random() < 0.6:
                a, b = R.sample(range(4), 2)
                c[a], c[b] = c[b], c[a]
            else:
                R.shuffle(c)
            if c != right and not ok(c) and c not in wrong:
                wrong.append(c)
        if len(wrong) < 3:
            return None
        tab = ("<table class='sn-table'><tr><th colspan='2'>Kolumna A</th><th colspan='2'>Kolumna B</th></tr>" +
               "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (L1[i], ks[i], L2[i], lst2[i]) for i in range(4)) + "</table>")
        e = "; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Połącz każde pojęcie z kolumny A z właściwym pojęciem z kolumny B.%s" % tab,
                "c": [code(right)] + [code(c) for c in wrong], "a": 0, "e": e}
    return f


def hoeveel(groups):
    labels = sorted(groups)
    if len(labels) < 2 or sum(len(v) for v in groups.values()) < 8:
        return None

    def f(R, lv):
        lab = R.choice(labels)
        mem = groups[lab]
        others = sorted({x for k in labels if k != lab for x in groups[k] if x not in mem})
        size = 5 if R.random() < 0.6 else 4
        k = R.randint(1, min(size - 1, len(mem)))
        if size - k > len(others):
            return None
        xs = R.sample(mem, k) + R.sample(others, size - k)
        R.shuffle(xs)
        ins = [x for x in xs if x in mem]
        ws = [str(x) for x in range(0, size + 1) if x != k]
        R.shuffle(ws)
        q = "Ile z podanych pojęć należy do grupy „%s”?<ol type='a'>%s</ol>" % (lab, "".join("<li>%s</li>" % x for x in xs))
        e = "Do grupy „%s” należą: %s. Jest ich <b>%d</b>." % (lab, ", ".join(ins), k)
        return {"q": q, "c": [str(k)] + ws[:3], "a": 0, "e": e}
    return f


def table_makers(spec, post, weight=5):
    t = in_exam.tables(spec)
    sent = lambda rows: sum(1 for r in rows if r[0].rstrip().endswith((".", "?", "!"))) * 2 >= len(rows)
    fs = [combineer(r) for r in t["rows"] if not sent(r)] + [combineer(in_exam.group_rows(g)) for g in t["groups"]] + [hoeveel(g) for g in t["groups"]]
    out = []
    for f in fs:
        if not f:
            continue

        def g(R, lv, f=f):
            it = f(R, lv)
            return post(it) if it else None
        g.table = True
        out.append((lambda lv, w=weight: w * (0.5 + lv), g))
    return out


# ------------------------------------------------------------------ obróbka
def _up1(t):
    return t[:1].upper() + t[1:] if t[:1].isalpha() and t[:1].islower() else t


def _post(it, pol=False):
    import pl_sci
    if not it:
        return None
    it = dict(it)
    q, e = it["q"], it["e"]
    if pol:
        e = e.replace("!.", "!").replace("?.", "?").replace("..", ".")
        q, e = _up1(q), _up1(e)
    it["q"], it["e"] = pl_sci.esc(q), pl_sci.esc(e)
    it["c"] = [pl_sci.esc(str(c)) for c in it["c"]]
    try:
        for t_ in [it["q"], it["e"]] + it["c"]:
            pl_sci.ok_text(t_, "pl-exam")
    except AssertionError:
        return None
    return it if four(it) else None


def _k_makers(spec, pol=False):
    out = []
    post = (lambda it: _post(it, True)) if pol else _post
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AttributeError, TypeError, AssertionError):
                    return None
                return post(it)
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def _src(modname, grade, slug):
    mod = importlib.import_module(modname)
    for u in mod.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((modname, grade, slug))


def sci_makers(grade, slug, G):
    import pl_sci
    return _k_makers(_src("pl_sci", grade, slug)["sets"](pl_sci.K(G.R)))


def pol_makers(grade, slug, G):
    import pl_pol
    return _k_makers(_src("pl_pol", grade, slug)["sets"](pl_pol.K(G.R)), pol=True)


def _texts(modname, grade, slug):
    import pl_sci
    u = _src(modname, grade, slug)
    e = pl_sci.esc
    ex = [N.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return N.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


def sci_texts(grade, slug):
    return _texts("pl_sci", grade, slug)


def pol_texts(grade, slug):
    return _texts("pl_pol", grade, slug)


# ------------------------------------------------------------------ m : pl_run（matematyka）
_GEN = {}
_SET = [None]


def _lv(g):
    return 10 + int(g[7:]) if g.startswith("liceum-") else int(g[6:])


def _setup(R):
    import pl_run
    if _SET[0] is not R:
        for m in pl_run.MODS:
            m.setup(R)
        _SET[0] = R


def gen_source(g, slug):
    import pl_run
    key = (g, slug)
    if key in _GEN:
        return _GEN[key]
    for fn in pl_run.units(_lv(g)):
        d = fn()
        if d["slug"] == slug:
            _GEN[key] = d
            return d
    raise KeyError(key)


def gen_makers(g, slug, G):
    import pl_run
    _setup(G.R)
    d = gen_source(g, slug)
    mods = list(pl_run.MODS)
    out = []
    for i, (t, parts) in enumerate(d["sets"][:5]):
        for f, n in parts:
            if not n:
                continue

            def fn(R, lv, f=f):
                for m in mods:
                    m.R = R
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AssertionError, TypeError, AttributeError):
                    return None
                return _post(it)
            out.append((level_w(i, n), fn))
    return out


def gen_texts(g, slug):
    d = gen_source(g, slug)
    return N.lesson(d["think"], [N.example(q, s, a) for q, s, a in d["ex"]], d["mist"]), list(d["faq"])


# ------------------------------------------------------------------ e : en_pl_<grade>
def eng_source(k, slug):
    mod = importlib.import_module("en_pl_%s" % k.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_pl
    import en_pl_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_pl.P), en_vocab.Vocab(G.R, en_pl.P), en_read.Read(G.R, en_pl.P)
    if callable(u.sets):
        spec = u.sets(E, V, X)
    else:
        _, kl, sl, titles = u.sets
        spec = en_pl_units._de_sets(kl, sl)(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_pl_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return N.lesson(u.think, [N.example(q, st, a) for q, st, a in u.ex], u.mist), list(u.faq)


# ------------------------------------------------------------------ x : własne zadania (pl_exam_own)
def own_makers(w, name, G):
    import pl_exam_own
    f = pl_exam_own.MAKERS[name]

    def fn(R, lv):
        try:
            it = f(R, lv)
        except (ValueError, ZeroDivisionError, IndexError, KeyError, TypeError, AssertionError):
            return None
        return _post(it)
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


KINDS = {"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "s": (sci_makers, sci_texts),
         "l": (pol_makers, pol_texts), "e": (eng_makers, eng_texts)}
TABLE_SHARE = 0.22


def makers_of(src, G, table_share=TABLE_SHARE):
    out = []
    for kind, g, slug in src:
        out += KINDS[kind][0](g, slug, G)
    avg = lambda w: sum((w(i / 10) if callable(w) else w) for i in range(11)) / 11
    tab = sum(avg(w) for w, f in out if getattr(f, "table", False))
    reg = sum(avg(w) for w, f in out if not getattr(f, "table", False))
    if tab:
        k = table_share / (1 - table_share) * reg / tab
        out = [((lambda lv, w=w, k=k: w(lv) * k) if getattr(f, "table", False) else w, f) for w, f in out]
    return out


def texts_of(src):
    body, faq = None, []
    for kind, g, slug in src:
        b, f = KINDS[kind][1](g, slug)
        body = body or b
        faq += f
    return body, faq


PAIR = re.compile(r"^Która para (NIE )?pasuje")
TABQ = re.compile(r"^(Połącz każde pojęcie|Ile z podanych pojęć|Która para (NIE )?pasuje)")


def capped(makers, cap):
    used = [0]

    def wrap(f):
        def g(R, lv):
            it = f(R, lv)
            if it and PAIR.search(plain(it["q"])):
                if used[0] >= cap:
                    return None
                used[0] += 1
            return it
        g.table = getattr(f, "table", False)
        return g
    return [(w, wrap(f)) for w, f in makers]


def make_sets(src, seed, ts=TABLE_SHARE, es=0.3):
    for cap in (100, 150, 220, 300, 400, 10 ** 6):
        G = EGen(seed, es)
        try:
            out = G, G.sets(capped(makers_of(src, G, ts), cap))
            print("  pair cap", cap, flush=True)
            return out
        except AssertionError:
            continue
    raise AssertionError("not enough questions")


LEAK = re.compile(r"(\b100 (zadań|pytań)\b|\bkarta pracy\b|\bkarty pracy\b)", re.I)
BAD = []
EXAM = {"egzamin-osmoklasisty": ("Egzamin ósmoklasisty", "egzamin ósmoklasisty, CKE"), "matura": ("Matura", "egzamin maturalny, poziom podstawowy, CKE")}


def build(subj, area, u, sort, dry):
    n, aname = AREA[(subj, area)]
    ename, esrc = EXAM[subj]
    ts, es = u.get("tab") or (TABLE_SHARE, 0.3)
    G, sets = make_sets(u["src"], 1700000 + 10000 * n + sort, ts, es)
    balance(sets, G.R)
    body, faq = texts_of(u["src"])
    if u.get("lesson"):
        L = u["lesson"]
        body = N.lesson(L["think"], [N.example(q, s, a) for q, s, a in L["ex"]], L["mist"])
        faq = list(L["faq"]) + faq
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 55 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    title = "%s – %s: %s" % (ename, aname, u["title"])
    unit = {"slug": u["slug"], "title": title,
            "seo_title": "%s – 1000 zadań z wyjaśnieniami" % title, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s (CKE) · %s · %s" % (ename, aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (zadania treningowe do wymagań: %s, %s)" % (esrc, aname),
            "meta_desc": "%s: %s – %s. 1000 zadań w 50 seriach po 20, od podstaw do poziomu egzaminu, z odpowiedziami i wyjaśnieniami." % (title, u["short"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    txt = plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)
    if LEAK.search(txt):
        BAD.append((u["slug"], LEAK.findall(txt)[:5]))
    tab = sum(1 for st in sets for it in st["items"] if TABQ.match(plain(it["q"])))
    print("  table %d%%" % round(tab / 10), flush=True)
    if not dry:
        write_unit("pl", subj, area, unit)
    elif os.environ.get("PLDUMP"):
        import json
        json.dump(unit, open(os.path.join(os.environ["PLDUMP"], "%s__%s__%s.json" % (subj, area, u["slug"])), "w"), ensure_ascii=False)


if __name__ == "__main__":
    import pl_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    subj, area, want = args[0], args[1], args[2:]
    for i, u in enumerate(pl_exam_units.UNITS[(subj, area)], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(subj, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
