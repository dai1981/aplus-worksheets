# -*- coding: utf-8 -*-
"""
España: PAU (Prueba de Acceso a la Universidad), 2.º de Bachillerato.
country `es`, subject `pau`（name「PAU」）; grades = materias: matematicas-ii, matematicas-aplicadas-ii, lengua, ingles, fisica, quimica, biologia.
Una unidad = un bloque de la materia, 1000 preguntas (50 series × 20, del calentamiento al nivel del examen, in_exam.EGen).
Fuentes (unidades ES de este sitio): m = gen_es_matematicas_<curso>_<slug>, s = es_sci, l = es_len, e = en_es_<grade>, x = es_exam_own.
  python3 es_exam.py pau fisica [slug|número …] [--dry]      seed: 1400000 + 10000 × materia + sort
Las unidades están en es_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import es_common as C

UPDATED = "2026-12-15"
URL = "https://www.boe.es/buscar/act.php?id=BOE-A-2022-5521"
AREA = {"matematicas-ii": (1, "Matemáticas II"), "matematicas-aplicadas-ii": (2, "Matemáticas Aplicadas a las CC. SS. II"),
        "lengua": (3, "Lengua Castellana y Literatura II"), "ingles": (4, "Inglés"), "fisica": (5, "Física"),
        "quimica": (6, "Química"), "biologia": (7, "Biología")}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(C.GIRLS + C.BOYS), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ relacionar y contar a partir de las tablas de una unidad
def relaciona(rows):
    """columna A (A–D) y columna B (1–4): ¿qué relación es correcta?"""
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
        tab = ("<table class='sn-table'><tr><th colspan='2'>Columna A</th><th colspan='2'>Columna B</th></tr>" +
               "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (L1[i], ks[i], L2[i], lst2[i]) for i in range(4)) + "</table>")
        e = "; ".join("%s → %s" % (ks[i], lst2[right[i]]) for i in range(4)) + "."
        return {"q": "Relaciona cada elemento de la columna A con el elemento correspondiente de la columna B.%s" % tab,
                "c": [code(right)] + [code(c) for c in wrong], "a": 0, "e": e}
    return f


def cuantos(groups):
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
        q = "¿Cuántos de los siguientes elementos pertenecen a %s?<ol type='a'>%s</ol>" % (lab, "".join("<li>%s</li>" % x for x in xs))
        e = "Pertenecen a %s: %s. Son <b>%d</b>." % (lab, ", ".join(ins), k)
        return {"q": q, "c": [str(k)] + ws[:3], "a": 0, "e": e}
    return f


def table_makers(spec, post, weight=5):
    t = in_exam.tables(spec)
    sent = lambda rows: sum(1 for r in rows if r[0].rstrip().endswith((".", "?", "!"))) * 2 >= len(rows)   # listas de verdadero/falso
    fs = [relaciona(r) for r in t["rows"] if not sent(r)] + [relaciona(in_exam.group_rows(g)) for g in t["groups"]] + [cuantos(g) for g in t["groups"]]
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


# ------------------------------------------------------------------ m : gen_es_matematicas_<curso>_<slug>（mix() y unit() interceptados）
_GEN = {}
LOG = []     # (módulo que llama, "mix"|"unit", datos): las importaciones anidadas (use_) también escriben aquí


def _caller():
    g = sys._getframe(2).f_globals
    return (g.get("__name__"), g.get("LV"))


def _cap_mix(R, seen, parts):
    LOG.append((_caller(), "mix", [(f, n, getattr(_mods(f), "LV", None)) for f, n in parts]))
    return []


def _cap_unit(*a, **k):
    a = list(a)
    # unit(lv, R, slug, dom, std, title, short, meta, kb, ks, body, faq, sets, sort) o make_unit(R, slug, …, body, faq, sets, sort)
    body, faq = (a[10], a[11]) if not hasattr(a[0], "random") else (a[9], a[10])
    LOG.append((_caller(), "unit", (body, faq)))


def _patch():
    import fr_common
    import es_common
    import es_c3
    import es_eso
    import es_bach
    import es_ccss
    for m in (fr_common, es_common, es_c3, es_eso, es_bach, es_ccss):
        if hasattr(m, "mix"):
            m.mix = _cap_mix
        if hasattr(m, "make_unit"):
            m.make_unit = _cap_unit
    for m in (es_eso, es_bach, es_ccss):
        m.unit = _cap_unit


ENTRY = {"gen_es_matematicas_2bach_distribuciones": "binomial"}


def gen_source(k, slug):
    name = "gen_es_matematicas_%s_%s" % (k, slug.replace("-", "_"))
    if name in _GEN:
        return _GEN[name]
    if not _GEN:
        _patch()
    start = len(LOG)
    m = importlib.import_module(name)
    own_build = getattr(getattr(m, "build", None), "__module__", None) == name
    ev = LOG[start:]
    if ev:                                                   # primera importación (también los envoltorios build(2))
        who = name if any(w == name for (w, _), _, _ in ev) else ev[-1][0][0]
        ev = [(t, d) for (w, _), t, d in ev if w == who]
    elif not own_build and any(w == name for (w, _), _, _ in LOG):     # ya importado antes por use_
        ev = [(t, d) for (w, _), t, d in LOG if w == name]
    else:                                                    # build(…) solo con __main__
        assert own_build, name
        m.mix, m.unit = _cap_mix, _cap_unit
        m.build(ENTRY.get(name, int(k[0])))
        ev = [(t, d) for (w, _), t, d in LOG[start:] if w == name]
    got = {"parts": [d for t, d in ev if t == "mix"], "mod": m}
    got["body"], got["faq"] = [d for t, d in ev if t == "unit"][-1]
    _GEN[name] = got
    return got


def _mods(f):
    g = getattr(f, "__globals__", None)
    return sys.modules[g["__name__"]] if g else None


def gen_makers(k, slug, G):
    s = gen_source(k, slug)
    out = []
    for i, parts in enumerate(s["parts"][:5]):
        for f, n, lv_ in parts:
            mod = _mods(f)

            def fn(R, lv, f=f, mod=mod, lv_=lv_):
                if mod is not None:
                    mod.R = R
                    if lv_ is not None:
                        mod.LV = lv_
                    if hasattr(mod, "K") and hasattr(mod.K, "R"):
                        mod.K.R = R
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AssertionError):
                    return None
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


# ------------------------------------------------------------------ s : es_sci,  l : es_len
def _source(modname, grade, slug):
    mod = importlib.import_module(modname)
    for u in mod.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((modname, grade, slug))


def _post(slug):
    import es_sci

    def post(it):
        it = dict(it)
        it["q"], it["e"] = es_sci.esc(it["q"]), es_sci.esc(it["e"])
        it["c"] = [es_sci.esc(c) for c in it["c"]]
        for t_ in [it["q"], it["e"]] + it["c"]:
            es_sci.ok_text(t_, slug)
        return it if four(it) else None
    return post


def _k_makers(spec, slug):
    post = _post(slug)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + table_makers(spec, post)


def sci_makers(grade, slug, G):
    import es_sci
    return _k_makers(_source("es_sci", grade, slug)["sets"](es_sci.K(G.R)), slug)


def len_makers(grade, slug, G):
    import es_len
    return _k_makers(_source("es_len", grade, slug)["sets"](es_len.KL(G.R)), slug)


def _texts(modname, grade, slug):
    import es_sci
    u = _source(modname, grade, slug)
    mod = importlib.import_module(modname)
    e = es_sci.esc
    ex = [es_sci.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    return mod.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]]), [(e(q), e(a)) for q, a in u["faq"]]


def sci_texts(grade, slug):
    return _texts("es_sci", grade, slug)


def len_texts(grade, slug):
    return _texts("es_len", grade, slug)


# ------------------------------------------------------------------ e : en_es_<grade>
def eng_source(k, slug):
    mod = importlib.import_module("en_es_%s" % k.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_es
    import en_es_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_es.P), en_vocab.Vocab(G.R, en_es.P), en_read.Read(G.R, en_es.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_es_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_es_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return C.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ x : ejercicios propios (es_exam_own), peso en lugar del curso
def own_makers(w, name, G):
    import es_exam_own
    f = es_exam_own.MAKERS[name]
    post = _post(name)

    def fn(R, lv):
        it = f(R, lv)
        return post(it) if it else None
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


KINDS = {"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "s": (sci_makers, sci_texts),
         "l": (len_makers, len_texts), "e": (eng_makers, eng_texts)}

TABLE_SHARE = 0.22


def makers_of(src, G, table_share=TABLE_SHARE):
    """relacionar y contar reciben juntos más o menos table_share de los pesos"""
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
LEAK = re.compile(r"(\b100 (ejercicios|preguntas)\b|\bfichas? (para imprimir|de)\b|\bficha para imprimir\b)", re.I)
PAIR = re.compile(r"^¿Qué pareja es (correcta|incorrecta)")


def capped(makers, cap):
    """«¿Qué pareja es correcta?» sale fácilmente de cada tabla: como mucho `cap` por unidad"""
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


def build(area, u, sort, dry):
    n, aname = AREA[area]
    ts, es = u.get("tab") or (TABLE_SHARE, 0.3)
    G, sets = make_sets(u["src"], 1400000 + 10000 * n + sort, ts, es)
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
    title = "PAU %s: %s" % (aname, u["title"])
    unit = {"slug": u["slug"], "title": title,
            "seo_title": "%s – 1000 ejercicios con soluciones" % title, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "PAU · %s · %s" % (aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (entrenamiento sobre los saberes básicos de %s, Real Decreto 243/2022, evaluados en la PAU)" % aname,
            "meta_desc": "%s: %s – %s. 1000 ejercicios en 50 series de 20, de lo básico al nivel de la PAU, con soluciones y explicaciones." % (title, u["short"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    tab = sum(1 for st in sets for it in st["items"] if re.match(r"(Relaciona cada|¿Cuántos de los siguientes|¿Qué pareja es)", plain(it["q"])))
    print("  table %d%%" % round(tab / 10), flush=True)
    if not dry:
        write_unit("es", "pau", area, unit)


if __name__ == "__main__":
    import es_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    assert args[0] == "pau"
    area, want = args[1], args[2:]
    for i, u in enumerate(es_exam_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
