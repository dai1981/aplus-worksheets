# -*- coding: utf-8 -*-
"""
Deutschland: Abitur. country `de`, subject `abitur`（name「Abitur」）, grades = Prüfungsfächer:
`mathematik`, `deutsch`, `englisch`, `biologie`, `chemie`, `physik`.
One unit = one Abitur topic with 1000 questions (50 sets x 20, easy -> exam level, in_exam.EGen).
Questions come from this site's DE units: Mathe (gen_de_mathe_k9/k10 = kind m, de_ober = kind o),
Naturwissenschaften (de_sci = s), Deutsch (de_deu = d), Englisch (en_de_kN = e).
Runner:  python3 de_abitur.py mathematik [slug|number ...] [--dry]      seed: 1100000 + 10000 x Fach + sort
Units are in de_abitur_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import de_common as D

UPDATED = "2026-12-15"
URL = "https://www.iqb.hu-berlin.de/abitur/"
AREA = {"mathematik": (1, "Mathematik"), "deutsch": (2, "Deutsch"), "englisch": (3, "Englisch"),
        "biologie": (4, "Biologie"), "chemie": (5, "Chemie"), "physik": (6, "Physik")}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(D.GIRLS + D.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ Zuordnungs- und Zählaufgaben aus den Tabellen einer Einheit
def _zu(t):
    return t.replace("zu dem ", "zum ").replace("zu der ", "zur ")


def zuordnung(rows):
    """Liste I (A–D) und Liste II (1–4): welche Zuordnung ist richtig?"""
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
        tab = ("<table class='sn-table'><tr><th colspan='2'>Liste I</th><th colspan='2'>Liste II</th></tr>" +
               "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (L1[i], ks[i], L2[i], lst2[i]) for i in range(4)) + "</table>")
        e = "; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Ordne jedem Eintrag aus Liste I den passenden Eintrag aus Liste II zu.%s" % tab,
                "c": [code(right)] + [code(c) for c in wrong], "a": 0, "e": e}
    return f


def wie_viele(groups):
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
        zl = lab if re.match(r"(zu|zum|zur) ", lab) else _zu("zu " + lab)
        q = "Wie viele der folgenden passen %s?<ol type='a'>%s</ol>" % (zl, "".join("<li>%s</li>" % x for x in xs))
        e = "%s passen: %s. Das sind <b>%d</b>." % (zl[0].upper() + zl[1:], ", ".join(ins), k)
        return {"q": q, "c": [str(k)] + ws[:3], "a": 0, "e": e}
    return f


def table_makers(spec, post, weight=5):
    t = in_exam.tables(spec)
    sent = lambda rows: sum(1 for r in rows if r[0].rstrip().endswith((".", "?", "!"))) * 2 >= len(rows)   # Richtig-oder-falsch-Listen
    fs = [zuordnung(r) for r in t["rows"] if not sent(r)] + [zuordnung(in_exam.group_rows(g)) for g in t["groups"]] + [wie_viele(g) for g in t["groups"]]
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


# ------------------------------------------------------------------ m: gen_de_mathe_k9 / k10 (mix() and make_unit() are caught)
_GEN = {}


def gen_source(k, slug):
    name = "gen_de_mathe_k%d_%s" % (k, slug.replace("-", "_"))
    if name in _GEN:
        return _GEN[name]
    m = importlib.import_module(name)
    got = {"parts": [], "mod": m}

    def mix(R, seen, parts):
        got["parts"].append(parts)
        return []

    def make_unit(rnd, slug_, dom, std, title, seo, short, meta, kb, ks, body, faq, sets, sort, grade=None):
        got.update(body=body, faq=faq)
    m.mix, m.make_unit = mix, make_unit
    m.main()
    _GEN[name] = got
    return got


def gen_makers(k, slug, G):
    s = gen_source(k, slug)
    m = s["mod"]
    out = []
    for i, parts in enumerate(s["parts"][:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                m.R = R
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["c"] = [str(c) for c in it["c"]]
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def gen_texts(k, slug):
    s = gen_source(k, slug)
    return s["body"], list(s["faq"])


# ------------------------------------------------------------------ o: de_ober (Oberstufe, Schweiz Gymnasium → deutsch)
_OB = {}


def ober_entry(slug):
    import de_ober
    for e in de_ober.UNITS:
        if e[2] == slug:
            return e
    raise KeyError(slug)


def ober_makers(_, slug, G):
    import de_ober
    spec = ober_entry(slug)[3](G.R)
    out = []
    for i, (t, parts) in enumerate(spec["sets"][:5]):
        if t == "Notendurchschnitt":
            parts = [(de_ober.punkte(G.R), 20)]
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = de_ober.deep(dict(it))
                it["c"] = [str(c) for c in it["c"]]
                de_ober.check(slug, it)
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def ober_texts(_, slug):
    import random
    import de_ober
    u = ober_entry(slug)[3](random.Random(1))
    body = de_ober.fix(D.lesson(u["think"], [D.example(*x) for x in u["ex"]], u["mist"]))
    return body, de_ober.deep(list(u["faq"]))


# ------------------------------------------------------------------ s: de_sci
def sci_source(grade, slug):
    import de_sci
    for u in de_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def sci_makers(grade, slug, G):
    import de_sci
    u = sci_source(grade, slug)
    spec = u["sets"](de_sci.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = de_sci.esc(it["q"]), de_sci.esc(it["e"])
                it["c"] = [de_sci.esc(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    de_sci.ok_text(t_, slug)
                return it if four(it) else None
            out.append((level_w(i, n), fn))

    def post(it):
        it["q"], it["e"] = de_sci.esc(it["q"]), de_sci.esc(it["e"])
        it["c"] = [de_sci.esc(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            de_sci.ok_text(t_, slug)
        return it if four(it) else None
    return out + table_makers(spec, post)


def sci_texts(grade, slug):
    import de_sci
    u = sci_source(grade, slug)
    e = de_sci.esc
    ex = [D.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return D.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), list(u["faq"])


# ------------------------------------------------------------------ d: de_deu
def deu_source(grade, slug):
    import de_deu
    for u in de_deu.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def deu_makers(grade, slug, G):
    import de_deu
    u = deu_source(grade, slug)
    spec = u["sets"](de_deu.KD(G.R))
    f_ = lambda s: de_deu.quotes(de_deu.esc(s))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = f_(it["q"]), f_(it["e"])
                it["c"] = [f_(c) for c in it["c"]]
                if len(set(it["c"])) < 4:
                    return None
                for t_ in [it["q"], it["e"]] + it["c"]:
                    de_deu.ok_text(t_, slug)
                return it
            out.append((level_w(i, n), fn))

    def post(it):
        it["q"], it["e"] = f_(it["q"]), f_(it["e"])
        it["c"] = [f_(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            de_deu.ok_text(t_, slug)
        return it if four(it) else None
    return out + table_makers(spec, post)


def deu_texts(grade, slug):
    import de_deu
    u = deu_source(grade, slug)
    f_ = lambda s: de_deu.quotes(de_deu.esc(s))
    ex = [D.example(f_(q), [f_(t) for t in st], f_(a)) for q, st, a in u["ex"]]
    body = D.lesson([f_(t) for t in u["think"]], ex, [(f_(a), f_(b)) for a, b in u["mist"]])
    return body, [(de_deu.quotes(q), de_deu.quotes(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ e: en_de_kN
def eng_source(k, slug):
    mod = importlib.import_module("en_de_k%d" % k)
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_de
    u = eng_source(k, slug)
    spec = u.sets(en_core.En(G.R, en_de.P), en_vocab.Vocab(G.R, en_de.P), en_read.Read(G.R, en_de.P))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return D.lesson(u.think, [D.example(q, st, a) for q, st, a in u.ex], u.mist), list(u.faq)


# ------------------------------------------------------------------ x: eigene Rechen- und Wissensaufgaben (de_abitur_own), Gewicht statt Klasse
def own_makers(w, name, G):
    import de_abitur_own
    import de_sci
    f = de_abitur_own.MAKERS[name]

    def fn(R, lv):
        it = f(R, lv)
        if not it:
            return None
        it = dict(it)
        it["q"], it["e"] = de_sci.esc(it["q"]), de_sci.esc(it["e"])
        it["c"] = [de_sci.esc(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            de_sci.ok_text(t_, name)
        return it if four(it) else None
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


# ------------------------------------------------------------------ units
KINDS = {"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "o": (ober_makers, ober_texts), "s": (sci_makers, sci_texts),
         "d": (deu_makers, deu_texts), "e": (eng_makers, eng_texts)}


TABLE_SHARE = 0.22
# Einheiten mit vielen eigenen Wissensaufgaben: weniger Zuordnungs- und Zählaufgaben (Gewicht, Obergrenze in EGen)
LOW_TABLE = {"neurobiologie-hormone-und-immunsystem": (0.12, 0.14), "sprache-und-sprachreflexion": (0.12, 0.14)}


def makers_of(src, G, table_share=TABLE_SHARE):
    """Zuordnungs- und Zählaufgaben bekommen zusammen etwa TABLE_SHARE der Gewichte"""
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


BAD = []
LEAK = re.compile(r"(\bKlasse \d+\b|\bin Klasse\b|Arbeitsbl[aä]tt|\bMSA\b|Mittleren Schulabschluss|Grundschule|\b100 (Übungs)?[Aa]ufgaben\b)")
PAIR = re.compile(r"^Welches Paar passt")


def capped(makers, cap):
    """„Welches Paar passt (nicht) zusammen?“ entstehen aus jeder Tabelle leicht; höchstens `cap` pro Einheit"""
    used = [0]

    def wrap(f):
        def g(R, lv):
            it = f(R, lv)
            if it and PAIR.search(plain(it["q"])):
                if used[0] >= cap:
                    return None
                used[0] += 1
            return it
        return g
    return [(w, wrap(f)) for w, f in makers]


def make_sets(src, seed, slug=""):
    ts, es = LOW_TABLE.get(slug, (TABLE_SHARE, 0.3))
    for cap in (150, 220, 300, 400, 10 ** 6):
        G = EGen(seed, es)
        try:
            out = G, G.sets(capped(makers_of(src, G, ts), cap))
            print("  pair cap", cap, flush=True)
            return out
        except AssertionError:
            continue
    raise AssertionError("not enough questions")


def build(area, u, sort, dry):
    n, aname = AREA[area]
    G, sets = make_sets(u["src"], 1100000 + 10000 * n + sort, u["slug"])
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
    unit = {"slug": u["slug"], "title": "Abitur %s: %s" % (aname, u["title"]),
            "seo_title": "Abitur %s: %s – 1000 Übungsaufgaben mit Lösungen" % (aname, u["title"]), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "Abitur · %s · %s" % (aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (Übungsaufgaben nach den Bildungsstandards für die Allgemeine Hochschulreife im Fach %s, KMK)" % aname,
            "meta_desc": "Abitur %s: %s – %s. 1000 Übungsaufgaben in 50 Runden mit je 20 Aufgaben, von den Grundlagen bis zum Abiturniveau, mit Lösungen und Erklärungen." % (aname, u["title"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if not dry:
        write_unit("de", "abitur", area, unit)


if __name__ == "__main__":
    import de_abitur_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    area, want = args[0], args[1:]
    for i, u in enumerate(de_abitur_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
