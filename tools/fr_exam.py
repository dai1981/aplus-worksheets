# -*- coding: utf-8 -*-
"""
France : brevet (DNB) et baccalauréat. country `fr`, subjects `brevet`（name「Brevet」）et `bac`（name「Bac」）.
grades = épreuves : brevet → mathematiques, francais, sciences ;
bac → mathematiques (spécialité), epreuve-anticipee-de-mathematiques, physique-chimie, svt, francais (épreuve anticipée), anglais.
Une unité = un thème de l’examen, 1000 questions (50 séries × 20, de l’échauffement au niveau de l’examen, in_exam.EGen).
Sources (unités FR de ce site) : m = gen_fr_maths_<classe>_<slug>, t = fr_term (terminale), s = fr_sci, f = fr_fra, e = en_fr_<classe>, x = fr_exam_own.
  python3 fr_exam.py brevet mathematiques [slug|numéro …] [--dry]      seed : 1200000 + 10000 × épreuve + sort
Les unités sont dans fr_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import fr_common as F

UPDATED = "2026-12-15"
URL = {"brevet": "https://www.education.gouv.fr/reussir-au-college/le-diplome-national-du-brevet-dnb-11277",
       "bac": "https://www.education.gouv.fr/reussir-au-lycee/le-baccalaureat-general-10457"}
AREA = {("brevet", "mathematiques"): (1, "mathématiques"), ("brevet", "francais"): (2, "français"), ("brevet", "sciences"): (3, "sciences"),
        ("bac", "mathematiques"): (4, "mathématiques"), ("bac", "epreuve-anticipee-de-mathematiques"): (5, "épreuve anticipée de mathématiques"),
        ("bac", "physique-chimie"): (6, "physique-chimie"), ("bac", "svt"): (7, "SVT"), ("bac", "francais"): (8, "français"), ("bac", "anglais"): (9, "anglais")}
EXAM = {"brevet": "Brevet", "bac": "Bac"}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(F.GIRLS + F.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ associations et dénombrements à partir des tableaux d’une unité
def associer(rows):
    """liste I (A–D) et liste II (1–4) : quelle association est correcte ?"""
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
        e = " ; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Associe chaque élément de la liste I à l’élément qui lui correspond dans la liste II.%s" % tab,
                "c": [code(right)] + [code(c) for c in wrong], "a": 0, "e": e}
    return f


def combien(groups):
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
        q = "Combien des éléments suivants font partie %s ?<ol type='a'>%s</ol>" % (lab, "".join("<li>%s</li>" % x for x in xs))
        e = "Font partie %s : %s. Il y en a <b>%d</b>." % (lab, ", ".join(ins), k)
        return {"q": q, "c": [str(k)] + ws[:3], "a": 0, "e": e}
    return f


def table_makers(spec, post, weight=5):
    t = in_exam.tables(spec)
    sent = lambda rows: sum(1 for r in rows if r[0].rstrip().endswith((".", "?", "!"))) * 2 >= len(rows)   # listes vrai/faux
    fs = [associer(r) for r in t["rows"] if not sent(r)] + [associer(in_exam.group_rows(g)) for g in t["groups"]] + [combien(g) for g in t["groups"]]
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


# ------------------------------------------------------------------ m : gen_fr_maths_<classe>_<slug>（mix() et unit() sont interceptés）
_GEN = {}


def gen_source(k, slug):
    name = "gen_fr_maths_%s_%s" % (k, slug.replace("-", "_"))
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


# ------------------------------------------------------------------ t : fr_term（terminale）
def term_entry(slug):
    import random
    import fr_term
    for f in fr_term.UNITS:
        if f(random.Random(1))["slug"] == slug:
            return f
    raise KeyError(slug)


def term_makers(_, slug, G):
    u = term_entry(slug)(G.R)
    out = []
    for i, (t, parts) in enumerate(u["sets"][:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["c"] = [str(c) for c in it["c"]]
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def term_texts(_, slug):
    import random
    u = term_entry(slug)(random.Random(1))
    return u["body"], list(u["faq"])


# ------------------------------------------------------------------ s : fr_sci
def sci_source(grade, slug):
    import fr_sci
    for u in fr_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def _post_sci(slug):
    import fr_sci

    def post(it):
        it = dict(it)
        it["q"], it["e"] = fr_sci.esc(it["q"]), fr_sci.esc(it["e"])
        it["c"] = [fr_sci.esc(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            fr_sci.ok_text(t_, slug)
        return it if four(it) else None
    return post


def sci_makers(grade, slug, G):
    import fr_sci
    u = sci_source(grade, slug)
    spec = u["sets"](fr_sci.K(G.R))
    post = _post_sci(slug)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def sci_texts(grade, slug):
    import fr_sci
    u = sci_source(grade, slug)
    e = fr_sci.esc
    ex = [fr_sci.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return fr_sci.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ f : fr_fra
def fra_source(grade, slug):
    import fr_fra
    for u in fr_fra.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def fra_makers(grade, slug, G):
    import fr_fra
    u = fra_source(grade, slug)
    spec = u["sets"](fr_fra.KF(G.R))

    def post(it):
        it = dict(it)
        it["q"], it["e"] = fr_fra.esc(it["q"]), fr_fra.esc(it["e"])
        it["c"] = [fr_fra.esc(c) for c in it["c"]]
        if len(set(it["c"])) < 4:
            return None
        for t_ in [it["q"], it["e"]] + it["c"]:
            fr_fra.ok_text(t_, slug)
        return it
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def fra_texts(grade, slug):
    import fr_fra
    u = fra_source(grade, slug)
    e = fr_fra.esc
    ex = [fr_fra.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return fr_fra.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ e : en_fr_<classe>
def eng_source(k, slug):
    mod = importlib.import_module("en_fr_%s" % k)
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_fr
    import en_fr_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_fr.P), en_vocab.Vocab(G.R, en_fr.P), en_read.Read(G.R, en_fr.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_fr_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_fr_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return F.lesson(u.think, [F.example(q, st, a) for q, st, a in u.ex], u.mist), [(F.fp(q), F.fp(a)) for q, a in u.faq]


# ------------------------------------------------------------------ x : exercices propres (fr_exam_own), poids au lieu de la classe
def own_makers(w, name, G):
    import fr_exam_own
    import fr_sci
    f = fr_exam_own.MAKERS[name]
    post = _post_sci(name)

    def fn(R, lv):
        it = f(R, lv)
        return post(it) if it else None
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


KINDS = {"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "t": (term_makers, term_texts), "s": (sci_makers, sci_texts),
         "f": (fra_makers, fra_texts), "e": (eng_makers, eng_texts)}

TABLE_SHARE = 0.22


def makers_of(src, G, table_share=TABLE_SHARE):
    """les associations et dénombrements reçoivent ensemble environ table_share des poids"""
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
LEAK = re.compile(r"(\b100 exercices\b|\bfiches? (de|d’exercices|à imprimer)\b|\bfiche à imprimer\b)", re.I)
PAIR = re.compile(r"^Quelle association est (correcte|fausse)")


def capped(makers, cap):
    """« Quelle association est correcte ? » naît facilement de chaque tableau : au plus `cap` par unité"""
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
    for cap in (150, 220, 300, 400, 10 ** 6):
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
    G, sets = make_sets(u["src"], 1200000 + 10000 * n + sort, ts, es)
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
    title = F.fp("%s de %s : %s" % (ex, aname, u["title"])) if area != "epreuve-anticipee-de-mathematiques" else F.fp("Épreuve anticipée de maths : %s" % u["title"])
    if area == "anglais":
        title = F.fp("%s d’anglais : %s" % (ex, u["title"]))
    unit = {"slug": u["slug"], "title": title,
            "seo_title": F.fp("%s – 1000 exercices corrigés" % title), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s · %s · %s" % (ex, aname[0].upper() + aname[1:], u["dom"]), "standard_url": URL[exam],
            "standard_text": F.fp(u["std"] + (" (entraînement selon les programmes du cycle 4 évalués au diplôme national du brevet)" if exam == "brevet"
                                              else " (entraînement selon les programmes du lycée évalués au baccalauréat général)")),
            "meta_desc": F.fp("%s : %s – %s. 1000 exercices en 50 séries de 20, des bases au niveau de l’examen, avec corrigés et explications." % (title, u["short"], u["what"])),
            "key_big": F.fp(u["kb"]), "key_sub": F.fp(u["ks"]), "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if not dry:
        write_unit("fr", exam, area, unit)


if __name__ == "__main__":
    import fr_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, area, want = args[0], args[1], args[2:]
    for i, u in enumerate(fr_exam_units.UNITS[(exam, area)], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(exam, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
