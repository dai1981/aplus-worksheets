# -*- coding: utf-8 -*-
"""
Nederland: eindexamen havo/vwo (centraal examen, CvTE).
country `nl`, subject `eindexamen`（name「Eindexamen」）; grades = vakken: nederlands, engels, wiskunde-a, wiskunde-b, biologie, natuurkunde, scheikunde.
Een unit = een domein van het examenprogramma, 1000 vragen (50 series × 20, van opwarmen tot examenniveau, in_exam.EGen).
Bronnen (units van deze site): m = nl_run (rekenen-wiskunde), s = nl_sci, l = nl_ned, e = en_nl_<grade>, x = nl_exam_own.
  python3 nl_exam.py eindexamen biologie [slug|nummer …] [--dry]      seed: 1600000 + 10000 × vak + sort
De units staan in nl_exam_units.
"""
import importlib
import os
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import nl_common as N

UPDATED = "2026-12-15"
URL = "https://www.examenblad.nl/"
AREA = {"nederlands": (1, "Nederlands"), "engels": (2, "Engels"), "wiskunde-a": (3, "wiskunde A"), "wiskunde-b": (4, "wiskunde B"),
        "biologie": (5, "biologie"), "natuurkunde": (6, "natuurkunde"), "scheikunde": (7, "scheikunde")}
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
        tab = ("<table class='sn-table'><tr><th colspan='2'>Kolom A</th><th colspan='2'>Kolom B</th></tr>" +
               "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (L1[i], ks[i], L2[i], lst2[i]) for i in range(4)) + "</table>")
        e = "; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Combineer elk begrip uit kolom A met het juiste begrip uit kolom B.%s" % tab,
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
        q = "Hoeveel van de volgende begrippen horen in de groep ‘%s’?<ol type='a'>%s</ol>" % (lab, "".join("<li>%s</li>" % x for x in xs))
        e = "In de groep ‘%s’ horen: %s. Dat zijn er <b>%d</b>." % (lab, ", ".join(ins), k)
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


# ------------------------------------------------------------------ nabewerking
def _post(it):
    import nl_sci
    if not it:
        return None
    it = dict(it)
    it["q"], it["e"] = nl_sci.esc(it["q"]), nl_sci.esc(it["e"])
    it["c"] = [nl_sci.esc(str(c)) for c in it["c"]]
    try:
        for t_ in [it["q"], it["e"]] + it["c"]:
            nl_sci.ok_text(t_, "nl-exam")
    except AssertionError:
        return None
    return it if four(it) else None


def _k_makers(spec):
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AttributeError, TypeError, AssertionError):
                    return None
                return _post(it)
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, _post)


def _src(modname, grade, slug):
    mod = importlib.import_module(modname)
    for u in mod.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((modname, grade, slug))


def sci_makers(grade, slug, G):
    import nl_sci
    return _k_makers(_src("nl_sci", grade, slug)["sets"](nl_sci.K(G.R)))


def ned_makers(grade, slug, G):
    import nl_ned
    return _k_makers(_src("nl_ned", grade, slug)["sets"](nl_ned.K(G.R)))


def _texts(modname, grade, slug):
    import nl_sci
    u = _src(modname, grade, slug)
    e = nl_sci.esc
    ex = [N.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return N.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


def sci_texts(grade, slug):
    return _texts("nl_sci", grade, slug)


def ned_texts(grade, slug):
    return _texts("nl_ned", grade, slug)


# ------------------------------------------------------------------ m : nl_run（wiskunde）
_GEN = {}


def gen_source(g, slug):
    import nl_run
    key = (g, slug)
    if key in _GEN:
        return _GEN[key]
    gi = nl_run.gnum(g)
    for fn in nl_run.GRADES[gi]:
        d = fn(gi)
        if d["slug"] == slug:
            _GEN[key] = d
            return d
    raise KeyError(key)


def gen_makers(g, slug, G):
    import nl_run
    d = gen_source(g, slug)
    mods = list(nl_run.MODS)
    out = []
    for i, (t, parts) in enumerate(d["sets"][:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                for m in mods:
                    m.R = R
                    if hasattr(m, "K") and hasattr(m.K, "R"):
                        m.K.R = R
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


# ------------------------------------------------------------------ e : en_nl_<grade>
def eng_source(k, slug):
    mod = importlib.import_module("en_nl_%s" % k.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_nl
    import en_nl_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_nl.P), en_vocab.Vocab(G.R, en_nl.P), en_read.Read(G.R, en_nl.P)
    _, kl, sl, titles = u.sets
    spec = en_nl_units._de_sets(kl, sl)(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_nl_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return N.lesson(u.think, [N.example(q, st, a) for q, st, a in u.ex], u.mist), list(u.faq)


# ------------------------------------------------------------------ x : eigen opgaven (nl_exam_own)
def own_makers(w, name, G):
    import nl_exam_own
    f = nl_exam_own.MAKERS[name]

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
         "l": (ned_makers, ned_texts), "e": (eng_makers, eng_texts)}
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


PAIR = re.compile(r"^Welk paar hoort")
TABQ = re.compile(r"^(Combineer elk begrip|Hoeveel van de volgende begrippen|Welk paar hoort)")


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


LEAK = re.compile(r"(\b100 oefenvragen\b|\bwerkblad\b|\bgroep [1-8]\b|\bklas [1-3]\b)", re.I)
BAD = []


def build(area, u, sort, dry):
    n, aname = AREA[area]
    ts, es = u.get("tab") or (TABLE_SHARE, 0.3)
    G, sets = make_sets(u["src"], 1600000 + 10000 * n + sort, ts, es)
    balance(sets, G.R)
    body, faq = texts_of(u["src"])
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 55 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    title = "Eindexamen %s: %s" % (aname, u["title"])
    unit = {"slug": u["slug"], "title": title,
            "seo_title": "%s – 1000 oefenvragen met uitleg (havo/vwo)" % title, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "Examenprogramma %s havo/vwo · %s" % (aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (oefening bij het examenprogramma %s havo/vwo, centraal examen, examenblad.nl)" % aname,
            "meta_desc": "%s: %s – %s. 1000 oefenvragen in 50 series van 20, van de basis tot examenniveau, met antwoorden en uitleg." % (title, u["short"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    txt = plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)
    if LEAK.search(txt):
        BAD.append((u["slug"], LEAK.findall(txt)[:5]))
    tab = sum(1 for st in sets for it in st["items"] if TABQ.match(plain(it["q"])))
    print("  table %d%%" % round(tab / 10), flush=True)
    if not dry:
        write_unit("nl", "eindexamen", area, unit)
    elif os.environ.get("NLDUMP"):
        import json
        json.dump(unit, open(os.path.join(os.environ["NLDUMP"], "%s__%s.json" % (area, u["slug"])), "w"), ensure_ascii=False)


if __name__ == "__main__":
    import nl_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    assert args[0] == "eindexamen"
    area, want = args[1], args[2:]
    for i, u in enumerate(nl_exam_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
