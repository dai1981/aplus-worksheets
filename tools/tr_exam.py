# -*- coding: utf-8 -*-
"""
Türkiye: LGS ve YKS. country `tr`, subject `lgs`（name「LGS」）ve `yks`（name「YKS」）.
  lgs grade: turkce, matematik, fen-bilimleri, ingilizce（8. sınıf kapsamı, MEB ODSGM）
  yks grade: turkce (TYT), temel-matematik (TYT), matematik (AYT), fizik, kimya, biyoloji (TYT + AYT), ingilizce (YDT)
One unit = one group of topics with 1000 questions (50 sets x 20, easy -> exam level, in_exam.EGen).
Questions come from this site's TR units: matematik (tr_run: tr_s7..tr_s12), fen (tr_sci: tr_f7, tr_l9..l12),
Türkçe (tr_tur: tr_tu4, tr_tu7), İngilizce (en_tr_7_sinif .. en_tr_12_sinif).
Runner:  python3 tr_exam.py lgs matematik [slug|number ...] [--dry]
seed: 900000 (lgs) / 950000 (yks) + 10000 x alan + sort.   Units are in tr_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import tr_common

UPDATED = "2026-12-15"
EXAM = {
    "lgs": dict(base=900000, name="LGS", url="https://odsgm.meb.gov.tr/",
                area={"turkce": (1, "Türkçe"), "matematik": (2, "Matematik"), "fen-bilimleri": (3, "Fen Bilimleri"), "ingilizce": (4, "İngilizce")}),
    "yks": dict(base=950000, name="YKS", url="https://www.osym.gov.tr/",
                area={"turkce": (1, "Türkçe"), "temel-matematik": (2, "Temel Matematik"), "matematik": (3, "Matematik"),
                      "fizik": (4, "Fizik"), "kimya": (5, "Kimya"), "biyoloji": (6, "Biyoloji"), "ingilizce": (7, "İngilizce")}),
}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(tr_common.NAMES), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def fix_i(s):
    return s.replace("i̇", "i")


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


# ------------------------------------------------------------------ matematik (tr_run)
_MD = {}


def mat_unit(g, slug):
    import tr_run
    import tr_g
    import random
    if tr_g.R is None:
        mat_setup(random.Random(1), [g])
    for f in tr_run.units(g):
        k = (g, f.__name__)
        if k not in _MD:
            try:
                _MD[k] = f()
            except Exception:
                continue
        if _MD[k]["slug"] == slug:
            return f
    raise KeyError((g, slug))


def mat_setup(R, grades):
    import tr_run
    import tr_g
    tr_run.A.setup(R)
    tr_g.setup(R)
    for g in grades:
        for m in tr_run.mods(g):
            m.setup(R)


def mat_makers(g, slug, G):
    f = mat_unit(g, slug)
    d = f()
    out = []
    for i, (t, parts) in enumerate(d["sets"][:5]):
        for m, n in parts:
            def fn(R, lv, m=m):
                it = m()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = fix_i(it["q"]), fix_i(it["e"])
                it["c"] = [fix_i(str(c)) for c in it["c"]]
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def mat_texts(g, slug):
    d = _MD[(g, mat_unit(g, slug).__name__)]
    C = tr_common
    return C.lesson(d["think"], [C.example(q, s, a) for q, s, a in d["ex"]], d["mist"]), list(d["faq"])


# ------------------------------------------------------------------ fen (tr_sci)
def sci_source(grade, slug):
    import tr_sci
    for u in tr_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def sci_makers(grade, slug, G):
    import tr_sci
    u = sci_source(grade, slug)
    spec = u["sets"](tr_sci.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = tr_sci.esc(it["q"]), tr_sci.esc(it["e"])
                it["c"] = [tr_sci.esc(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    tr_sci.ok_text(t_, slug)
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def sci_texts(grade, slug):
    import tr_sci
    u = sci_source(grade, slug)
    e = tr_sci.esc
    ex = "".join(tr_common.example(e(q), [e(t) for t in st], e(a)) for q, st, a in u["ex"])
    body = tr_common.lesson([e(t) for t in u["think"]], [ex], [(e(a), e(b)) for a, b in u["mist"]])
    return body, list(u["faq"])


# ------------------------------------------------------------------ Türkçe (tr_tur)
def tur_source(grade, slug):
    import tr_tur
    for u in tr_tur.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def tur_makers(grade, slug, G):
    import tr_tur
    from tr_sci import esc, up1
    u = tur_source(grade, slug)
    spec = u["sets"](tr_tur.K(G.R))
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
                    e = up1(e)
                q = x["q"]
                if q[:1].isalpha() and q[:1].islower():
                    q = up1(q)
                x["q"], x["e"] = esc(q), esc(e)
                x["c"] = [esc(c) for c in x["c"]]
                if len(set(x["c"])) < 4:
                    return None
                for t_ in [x["q"], x["e"]] + x["c"]:
                    tr_tur.ok_text(t_, slug)
                return x
            out.append((level_w(i, n), fn))
    return out


def tur_texts(grade, slug):
    from tr_sci import esc
    u = tur_source(grade, slug)
    ex = [tr_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = tr_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    return body, [(esc(q), esc(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ İngilizce (en_tr_N_sinif)
def eng_source(g, slug):
    mod = importlib.import_module("en_tr_%d_sinif" % g)
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((g, slug))


def eng_makers(g, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_tr
    import en_tr_units
    u = eng_source(g, slug)
    E, V, X = en_core.En(G.R, en_tr.P), en_vocab.Vocab(G.R, en_tr.P), en_read.Read(G.R, en_tr.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_tr_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_tr_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(g, slug):
    import en_tr_units
    u = eng_source(g, slug)
    return en_tr_units.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ units
def makers_of(src, G):
    mg = sorted({s[1] for s in src if s[0] == "m"})
    if mg:
        mat_setup(G.R, mg)
    out = []
    for kind, g, slug in src:
        out += {"m": mat_makers, "s": sci_makers, "t": tur_makers, "e": eng_makers}[kind](g, slug, G)
    return out


def texts_of(src):
    body, faq = None, []
    for kind, g, slug in src:
        if kind == "m":
            mat_unit(g, slug)
        b, f = {"m": mat_texts, "s": sci_texts, "t": tur_texts, "e": eng_texts}[kind](g, slug)
        body = body or b
        faq += f
    return body, faq


BAD = []
LEAK = re.compile(r"(\b\d+\. sınıf|bu sınıfta|çalışma kâğıdı|ilkokul|ortaokulda)", re.I)
PAIR = re.compile(r"eşleştirmelerden hangisi")


def capped(makers, cap):
    """eşleştirme soruları her tablodan kolayca çıkar; ünitede `cap` ile sınırla"""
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
    G, sets = make_sets(u["src"], X["base"] + 10000 * n + sort)
    balance(sets, G.R)
    npair = sum(1 for st in sets for it in st["items"] if PAIR.search(plain(it["q"])))
    print("  pairs", npair, flush=True)
    body, faq = texts_of(u["src"])
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 50 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    xn = X["name"]
    sec = u["sec"] or xn
    unit = {"slug": u["slug"], "title": "%s %s: %s" % (xn, aname, u["title"]),
            "seo_title": "%s %s: %s – 1000 Soru (Cevaplı ve Açıklamalı)" % (xn, aname, u["title"]), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s · %s · %s" % (sec, aname, u["dom"]), "standard_url": X["url"],
            "standard_text": u["std"] + " (%s %s kapsamına göre hazırlanmış alıştırma soruları)" % (sec, aname),
            "meta_desc": "%s %s: %s – %s. Temelden sınav düzeyine 20’şer soruluk 50 sette 1000 soru, cevap ve açıklamalarla." % (xn, aname, u["title"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if not dry:
        write_unit("tr", exam, area, unit)


if __name__ == "__main__":
    import tr_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, area, want = args[0], args[1], args[2:]
    for i, u in enumerate(tr_exam_units.UNITS[exam][area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(exam, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
