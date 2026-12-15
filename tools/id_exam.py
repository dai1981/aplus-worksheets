# -*- coding: utf-8 -*-
"""
Indonesia: UTBK-SNBT dan TKA. country `id`, subject `utbk`（name「UTBK-SNBT」）dan `tka`（name「TKA」）.
  utbk grade: pengetahuan-kuantitatif, penalaran-matematika, pemahaman-bacaan-dan-menulis,
              literasi-bahasa-indonesia, literasi-bahasa-inggris（SNPMB, BPPP Kemdiktisaintek）
  tka grade:  matematika, bahasa-indonesia, bahasa-inggris, matematika-tingkat-lanjut, fisika, kimia, biologi（TKA SMA/MA, Pusmendik）
One unit = one group of topics with 1000 questions (50 sets x 20, easy -> exam level, in_exam.EGen).
Questions come from this site's ID units: matematika (id_smp: id_smp7..id_sma12), IPA (id_sci),
Bahasa Indonesia (id_bin), Bahasa Inggris (en_id_kelas_N).
Runner:  python3 id_exam.py utbk penalaran-matematika [slug|number ...] [--dry]
seed: 960000 (utbk) / 980000 (tka) + 1000 x area + sort.   Units are in id_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import id_common

UPDATED = "2026-12-15"
EXAM = {
    "utbk": dict(base=960000, name="UTBK-SNBT", url="https://snpmb.id/",
                 area={"pengetahuan-kuantitatif": (1, "Pengetahuan Kuantitatif"), "penalaran-matematika": (2, "Penalaran Matematika"),
                       "pemahaman-bacaan-dan-menulis": (3, "Pemahaman Bacaan dan Menulis"),
                       "literasi-bahasa-indonesia": (4, "Literasi dalam Bahasa Indonesia"),
                       "literasi-bahasa-inggris": (5, "Literasi dalam Bahasa Inggris"), "penalaran-umum": (6, "Penalaran Umum"),
                       "pengetahuan-dan-pemahaman-umum": (7, "Pengetahuan dan Pemahaman Umum")}),
    "tka": dict(base=980000, name="TKA", url="https://pusmendik.kemendikdasmen.go.id/",
                area={"matematika": (1, "Matematika"), "bahasa-indonesia": (2, "Bahasa Indonesia"), "bahasa-inggris": (3, "Bahasa Inggris"),
                      "matematika-tingkat-lanjut": (4, "Matematika Tingkat Lanjut"), "fisika": (5, "Fisika"), "kimia": (6, "Kimia"),
                      "biologi": (7, "Biologi"), "bahasa-indonesia-tingkat-lanjut": (8, "Bahasa Indonesia Tingkat Lanjut"),
                      "bahasa-inggris-tingkat-lanjut": (9, "Bahasa Inggris Tingkat Lanjut")}),
}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(id_common.NAMES), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ matematika (id_smp)
_MD = {}


def mat_unit(g, slug):
    import id_smp
    mod = importlib.import_module(id_smp.modname(g))
    for f in mod.UNITS:
        k = (g, f.__name__)
        if k not in _MD:
            try:
                _MD[k] = f()
            except Exception:
                continue
        if _MD[k]["slug"] == slug:
            return f
    raise KeyError((g, slug))


def mat_makers(g, slug, G):
    import id_smp
    f = mat_unit(g, slug)
    id_smp.R = G.R
    d = f()
    out = []
    for i, (t, parts) in enumerate(d["sets"][:5]):
        for m, n in parts:
            def fn(R, lv, m=m):
                try:
                    it = m()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, TypeError):
                    return None
                if not it:
                    return None
                it = dict(it)
                it["c"] = [str(c) for c in it["c"]]
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def mat_texts(g, slug):
    d = _MD[(g, mat_unit(g, slug).__name__)]
    C = id_common
    return C.lesson(d["think"], [C.example(*x) for x in d["ex"]], d["mist"]), list(d["faq"])


# ------------------------------------------------------------------ IPA (id_sci)
def sci_source(grade, slug):
    import id_sci
    for u in id_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def sci_makers(grade, slug, G):
    import id_sci
    u = sci_source(grade, slug)
    spec = u["sets"](id_sci.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = id_sci.esc(it["q"]), id_sci.esc(it["e"])
                it["c"] = [id_sci.esc(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    id_sci.ok_text(t_, slug)
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def sci_texts(grade, slug):
    import id_sci
    u = sci_source(grade, slug)
    e = id_sci.esc
    ex = [id_common.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"]]
    body = id_common.lesson([e(t) for t in u["think"]], ex, [(e(a), e(b)) for a, b in u["mist"]])
    return body, list(u["faq"])


# ------------------------------------------------------------------ Bahasa Indonesia (id_bin)
def bin_source(grade, slug):
    import id_bin
    for u in id_bin.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def bin_makers(grade, slug, G):
    import id_bin
    from id_sci import esc
    u = bin_source(grade, slug)
    spec = u["sets"](id_bin.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                x = f()
                if not x:
                    return None
                x = dict(x)
                e = x["e"].replace("!.", "!").replace("?.", "?")
                if e[:1].isalpha() and e[:1].islower():
                    e = e[0].upper() + e[1:]
                q = x["q"]
                if q[:1].isalpha() and q[:1].islower():
                    q = q[0].upper() + q[1:]
                x["q"], x["e"] = esc(q), esc(e)
                x["c"] = [esc(c) for c in x["c"]]
                if len(set(x["c"])) < 4:
                    return None
                for t_ in [x["q"], x["e"]] + x["c"]:
                    id_bin.ok_text(t_, slug)
                return x
            out.append((level_w(i, n), fn))
    return out


def bin_texts(grade, slug):
    from id_sci import esc
    u = bin_source(grade, slug)
    ex = [id_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = id_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    return body, [(esc(q), esc(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ Bahasa Inggris (en_id_kelas_N)
def eng_source(g, slug):
    mod = importlib.import_module("en_id_kelas_%d" % g)
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((g, slug))


def eng_makers(g, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_id
    import en_id_units
    u = eng_source(g, slug)
    E, V, X = en_core.En(G.R, en_id.P), en_vocab.Vocab(G.R, en_id.P), en_read.Read(G.R, en_id.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_id_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_id_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(g, slug):
    import en_id_units
    u = eng_source(g, slug)
    return en_id_units.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ buatan sendiri (id_exam_own)
def own_makers(w, name, G):
    import id_exam_own
    from id_sci import esc
    f = id_exam_own.MAKERS[name]

    def fn(R, lv):
        x = f(R, lv)
        if not x:
            return None
        x = dict(x)
        x["q"], x["e"] = esc(x["q"]), esc(x["e"])
        x["c"] = [esc(c) for c in x["c"]]
        return x if four(x) else None
    return [(w, fn)]


def own_texts(w, name):
    return None, []


def lesson_texts(_, key):
    import id_exam_own
    from id_sci import esc
    think, ex, mist, faq = id_exam_own.TEXTS[key]
    body = id_common.lesson([esc(t) for t in think], [id_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in ex], [(esc(a), esc(b)) for a, b in mist])
    return body, [(esc(q), esc(a)) for q, a in faq]


# ------------------------------------------------------------------ units
KINDS = {"m": (mat_makers, mat_texts), "s": (sci_makers, sci_texts), "b": (bin_makers, bin_texts), "e": (eng_makers, eng_texts),
         "x": (own_makers, own_texts), "t": (lambda g, s, G: [], lesson_texts)}


def makers_of(src, G):
    out = []
    for kind, g, slug in src:
        out += KINDS[kind][0](g, slug, G)
    return out


def texts_of(src):
    body, faq = None, []
    for kind, g, slug in src:
        if kind == "m":
            mat_unit(g, slug)
        b, f = KINDS[kind][1](g, slug)
        if kind == "t":
            body = b
            faq = f + faq
            continue
        body = body or b
        faq += f
    return body, faq


BAD = []
LEAK = re.compile(r"(\bkelas \d+\b|\bdi kelas ini\b|lembar kerja|\bSD\b|\bSMP\b|\bFase [A-F]\b|Capaian Pembelajaran)", re.I)
PAIR = re.compile(r"pasangan yang (benar|salah)", re.I)


def capped(makers, cap):
    """soal pasangan mudah dibuat dari tabel; batasi `cap` per unit"""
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


def make_sets(src, seed):
    for cap in (150, 220, 300, 400, 10 ** 6):
        G = EGen(seed, 0)
        try:
            out = G, G.sets(capped(makers_of(src, G), cap))
            print("  pair cap", cap, flush=True)
            return out
        except AssertionError:
            continue
    raise AssertionError("not enough questions")


def build(exam, area, u, sort, dry):
    X = EXAM[exam]
    n, aname = X["area"][area]
    G, sets = make_sets(u["src"], X["base"] + 1000 * n + sort)
    balance(sets, G.R)
    npair = sum(1 for st in sets for it in st["items"] if PAIR.search(plain(it["q"])))
    print("  pairs", npair, flush=True)
    body, faq = texts_of(u["src"])
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 55 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    xn = X["name"]
    sec = u["sec"] or xn
    unit = {"slug": u["slug"], "title": "%s %s: %s" % (xn, aname, u["title"]),
            "seo_title": "%s %s: %s – 1000 Soal dengan Pembahasan" % (xn, aname, u["title"]), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s · %s · %s" % (sec, aname, u["dom"]), "standard_url": X["url"],
            "standard_text": u["std"] + " (latihan soal disusun mengikuti cakupan %s %s)" % (sec, aname),
            "meta_desc": "%s %s: %s – %s. 1000 soal dalam 50 set berisi 20 soal, dari dasar sampai setara ujian, lengkap dengan kunci jawaban dan pembahasan." % (xn, aname, u["title"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if not dry:
        write_unit("id", exam, area, unit)


if __name__ == "__main__":
    import id_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, area, want = args[0], args[1], args[2:]
    for i, u in enumerate(id_exam_units.UNITS[exam][area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(exam, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
