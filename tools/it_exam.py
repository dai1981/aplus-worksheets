# -*- coding: utf-8 -*-
"""
Italia: prove INVALSI di terza media (grado 8) e maturità (esame di Stato del liceo scientifico).
country `it`, subjects `invalsi`（name「INVALSI」）e `maturita`（name「Maturità」）.
grades = prove: invalsi → italiano, matematica, inglese; maturita → italiano (prima prova), matematica, fisica (seconda prova).
Un’unità = un ambito della prova, 1000 domande (50 serie × 20, dal riscaldamento al livello dell’esame, in_exam.EGen).
Fonti (unità IT di questo sito): m = gen_it_matematica_<classe>_<slug>, s = it_sci, i = it_ita, e = en_it_<classe>, x = it_exam_own.
  python3 it_exam.py invalsi matematica [slug|numero …] [--dry]      seed: 1300000 + 10000 × prova + sort
Le unità sono in it_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import it_common as C

UPDATED = "2026-12-15"
URL = {"invalsi": "https://invalsi-areaprove.cineca.it/",
       "maturita": "https://www.mim.gov.it/esami-di-stato-secondo-ciclo"}
AREA = {("invalsi", "italiano"): (1, "Italiano"), ("invalsi", "matematica"): (2, "Matematica"), ("invalsi", "inglese"): (3, "Inglese"),
        ("maturita", "italiano"): (4, "Italiano"), ("maturita", "matematica"): (5, "Matematica"), ("maturita", "fisica"): (6, "Fisica")}
EXAM = {"invalsi": "INVALSI", "maturita": "Maturità"}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(C.GIRLS + C.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ abbinamenti e conteggi dalle tabelle di un’unità
def abbina(rows):
    """colonna A (A–D) e colonna B (1–4): quale abbinamento è corretto?"""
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
        tab = ("<table class='sn-table'><tr><th colspan='2'>Colonna A</th><th colspan='2'>Colonna B</th></tr>" +
               "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (L1[i], ks[i], L2[i], lst2[i]) for i in range(4)) + "</table>")
        e = "; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Collega ogni elemento della colonna A con l’elemento corrispondente della colonna B.%s" % tab,
                "c": [code(right)] + [code(c) for c in wrong], "a": 0, "e": e}
    return f


def quanti(groups):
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
        q = "Quanti dei seguenti elementi appartengono a %s?<ol type='a'>%s</ol>" % (lab, "".join("<li>%s</li>" % x for x in xs))
        e = "Appartengono a %s: %s. Sono <b>%d</b>." % (lab, ", ".join(ins), k)
        return {"q": q, "c": [str(k)] + ws[:3], "a": 0, "e": e}
    return f


def table_makers(spec, post, weight=5):
    t = in_exam.tables(spec)
    sent = lambda rows: sum(1 for r in rows if r[0].rstrip().endswith((".", "?", "!"))) * 2 >= len(rows)   # liste vero/falso
    fs = [abbina(r) for r in t["rows"] if not sent(r)] + [abbina(in_exam.group_rows(g)) for g in t["groups"]] + [quanti(g) for g in t["groups"]]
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


# ------------------------------------------------------------------ m : gen_it_matematica_<classe>_<slug>（mix() e unit() intercettati）
_GEN = {}


def gen_source(k, slug):
    name = "gen_it_matematica_%s_%s" % (k, slug.replace("-", "_"))
    if name in _GEN:
        return _GEN[name]
    m = importlib.import_module(name)
    got = {"parts": [], "mod": m}

    def mix(R, seen, parts):
        got["parts"].append(parts)
        return []

    def unit(grade, R, slug_, dom, std, title, short, meta, kb, ks, body, faq, sets, sort):
        got.update(body=body, faq=faq)
    m.mix, m.unit = mix, unit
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
                if hasattr(m, "K") and hasattr(m.K, "R"):
                    m.K.R = R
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


# ------------------------------------------------------------------ s : it_sci
def sci_source(grade, slug):
    import it_sci
    for u in it_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def _post(slug):
    import it_sci

    def post(it):
        it = dict(it)
        it["q"], it["e"] = it_sci.esc(it["q"]), it_sci.esc(it["e"])
        it["c"] = [it_sci.esc(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            it_sci.ok_text(t_, slug)
        return it if four(it) else None
    return post


def sci_makers(grade, slug, G):
    import it_sci
    u = sci_source(grade, slug)
    spec = u["sets"](it_sci.K(G.R))
    post = _post(slug)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def sci_texts(grade, slug):
    import it_sci
    u = sci_source(grade, slug)
    e = it_sci.esc
    ex = [it_sci.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return it_sci.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ i : it_ita
def ita_source(grade, slug):
    import it_ita
    for u in it_ita.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def ita_makers(grade, slug, G):
    import it_ita
    u = ita_source(grade, slug)
    spec = u["sets"](it_ita.KF(G.R))
    post = _post(slug)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def ita_texts(grade, slug):
    import it_ita
    u = ita_source(grade, slug)
    e = it_ita.esc
    ex = [it_ita.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return it_ita.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ e : en_it_<classe>
def eng_source(k, slug):
    mod = importlib.import_module("en_it_%s" % k.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_it
    import en_it_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_it.P), en_vocab.Vocab(G.R, en_it.P), en_read.Read(G.R, en_it.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_it_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_it_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return C.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ x : esercizi propri (it_exam_own), peso al posto della classe
def own_makers(w, name, G):
    import it_exam_own
    f = it_exam_own.MAKERS[name]
    post = _post(name)

    def fn(R, lv):
        it = f(R, lv)
        return post(it) if it else None
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


KINDS = {"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "s": (sci_makers, sci_texts),
         "i": (ita_makers, ita_texts), "e": (eng_makers, eng_texts)}

TABLE_SHARE = 0.22


def makers_of(src, G, table_share=TABLE_SHARE):
    """abbinamenti e conteggi ricevono insieme circa table_share dei pesi"""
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
LEAK = re.compile(r"(\b100 esercizi\b|\bschede? (da stampare|di)\b|\bscheda da stampare\b)", re.I)
PAIR = re.compile(r"^Quale coppia è (corretta|sbagliata)")


def capped(makers, cap):
    """«Quale coppia è corretta?» nasce facilmente da ogni tabella: al massimo `cap` per unità"""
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


def build(exam, area, u, sort, dry):
    n, aname = AREA[(exam, area)]
    ts, es = u.get("tab") or (TABLE_SHARE, 0.3)
    G, sets = make_sets(u["src"], 1300000 + 10000 * n + sort, ts, es)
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
    ex = EXAM[exam]
    title = "%s %s: %s" % (ex, aname.lower(), u["title"])
    tail = (" (allenamento sui traguardi delle Indicazioni nazionali valutati dalle prove INVALSI di terza media)" if exam == "invalsi"
            else " (allenamento sugli obiettivi delle Indicazioni nazionali per i licei valutati all’esame di Stato del liceo scientifico)")
    unit = {"slug": u["slug"], "title": title,
            "seo_title": "%s – 1000 esercizi con soluzioni" % title, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s · %s · %s" % (ex, aname, u["dom"]), "standard_url": URL[exam],
            "standard_text": u["std"] + tail,
            "meta_desc": "%s: %s – %s. 1000 esercizi in 50 serie da 20, dalle basi al livello della prova, con soluzioni e spiegazioni." % (title, u["short"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    tab = sum(1 for st in sets for it in st["items"] if re.match(r"(Collega ogni|Quanti dei seguenti|Quale coppia è)", plain(it["q"])))
    print("  table %d%%" % round(tab / 10), flush=True)
    if not dry:
        write_unit("it", exam, area, unit)


if __name__ == "__main__":
    import it_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, area, want = args[0], args[1], args[2:]
    for i, u in enumerate(it_exam_units.UNITS[(exam, area)], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(exam, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
