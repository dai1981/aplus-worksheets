# -*- coding: utf-8 -*-
"""
ENEM (Exame Nacional do Ensino Médio, INEP) - country `br`, subject `enem`, grades = áreas do exame:
`matematica` (Matemática e suas Tecnologias), `ciencias-da-natureza` (Ciências da Natureza e suas Tecnologias) and
`linguagens` (Linguagens, Códigos e suas Tecnologias: Língua Portuguesa e Literatura). Ciências Humanas and the Redação
are not included. One unit = one group of topics of the Matriz de Referência with 1000 questions (50 sets x 20).
Questions come from this site's BNCC units for the 6º ano to the 3ª série (gen_br_matematica_*, br_sc6..9 / br_em1..3,
br_pp6..10); each source unit's five sets run from easy to hard, so the level of the exam set picks mostly from the
matching source set (in_exam.EGen).
Runner:  python3 br_enem.py matematica [slug|number ...] [--dry]      seed: 880000 + 10000 x área + sort
Units are in br_enem_units.
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import random
import re
import sys
from in_exam import EGen, level_w
from ws_common import write_unit

UPDATED = "2026-12-15"
URL = "https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/matrizes-de-referencia"
AREA = {"matematica": (1, "Matemática e suas Tecnologias", "Matemática"),
        "ciencias-da-natureza": (2, "Ciências da Natureza e suas Tecnologias", "Ciências da Natureza"),
        "linguagens": (3, "Linguagens, Códigos e suas Tecnologias", "Linguagens")}


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


# ------------------------------------------------------------------ Matemática: gen_br_matematica_*
_MAT = {}


def mat_source(stem):
    """capture the five sets [(title, [(maker, n)])] and the texts of a gen_br_matematica_<stem> unit"""
    if stem in _MAT:
        return _MAT[stem]
    name = "gen_br_matematica_" + stem
    sys.modules.pop(name, None)
    m = importlib.import_module(name)
    spec, got = [], {}

    def fake_mix(rnd, seen, parts):
        spec.append(list(parts))
        return [None] * 20

    def fake_unit(*a, **k):
        got["args"] = a
    m.mix = fake_mix
    for nm in ("unit", "make_unit"):
        if hasattr(m, nm):
            setattr(m, nm, fake_unit)
    m.main()
    a = got["args"]
    # unit(R, slug, dom, codes, std, title, short, meta, kb, ks, body, faq, sets, sort, grade=)
    _MAT[stem] = dict(mod=m, spec=spec, title=a[5], short=a[6], body=a[10], faq=a[11])
    return _MAT[stem]


def mat_makers(stem):
    s = mat_source(stem)
    m = s["mod"]
    out = []
    for i, parts in enumerate(s["spec"][:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                m.R = R
                return f()
            out.append((level_w(i, n), fn))
    return out


# ------------------------------------------------------------------ Ciências and Língua Portuguesa: UNITS(grade) with sets(K)
_K = {}


GR = ["3-serie", "2-serie", "1-serie", "9-ano", "8-ano", "7-ano", "6-ano"]


def find(kind, slug):
    base = importlib.import_module("br_sci" if kind == "c" else "br_por")
    for g in GR:
        if any(x["slug"] == slug for x in importlib.import_module(base.MODULE[g]).UNITS(g)):
            return g
    raise KeyError(slug)


def sci_source(kind, grade, slug):
    """kind 'c' = br_sci (Ciências), 'p' = br_por (Língua Portuguesa)"""
    if grade is None:
        grade = find(kind, slug)
    key = (kind, grade, slug)
    if key in _K:
        return _K[key]
    base = importlib.import_module("br_sci" if kind == "c" else "br_por")
    mod = importlib.import_module(base.MODULE[grade])
    u = next(x for x in mod.UNITS(grade) if x["slug"] == slug)
    _K[key] = (u, base)
    return _K[key]


def sci_makers(kind, grade, slug, G):
    u, base = sci_source(kind, grade, slug)
    K = (base.K if kind == "c" else base.KF)(G.R)
    spec = u["sets"](K)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = base.esc(it["q"]), base.esc(it["e"])
                it["c"] = [base.esc(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    base.ok_text(t_, slug)
                if len({c.strip().lower() for c in it["c"]}) < 4:
                    return None
                return it
            out.append((level_w(i, n), fn))
    return out


def sci_body(kind, grade, slug):
    u, base = sci_source(kind, grade, slug)
    ex = [base.example(base.esc(q), [base.esc(t) for t in st], base.esc(a)) for q, st, a in u["ex"]]
    body = base.lesson([base.esc(t) for t in u["think"]], ex, [(base.esc(a), base.esc(b)) for a, b in u["mist"]])
    return body, [(base.esc(q), base.esc(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ units
BAD = []
LEAK = re.compile(r"\b(BNCC|EM13\w+|EF0\d\w+|[1-9]º ano|[123]ª série|nesta série|neste ano)\b")


def build(area, u, sort, dry):
    n, aname, short_area = AREA[area]
    G = EGen(880000 + 10000 * n + sort, 0)
    makers = []
    for s in u["src"]:
        makers += mat_makers(s) if area == "matematica" else sci_makers("c" if area == "ciencias-da-natureza" else "p", None, s, G)
    first = u["src"][0]
    if area == "matematica":
        src = mat_source(first)
        body, faq0 = src["body"], src["faq"]
        faq = []
        for s in u["src"]:
            faq += mat_source(s)["faq"]
    else:
        kind = "c" if area == "ciencias-da-natureza" else "p"
        body, faq = sci_body(kind, None, first)
        for s in u["src"][1:]:
            faq += sci_body(kind, None, s)[1]
    faq = [(q, a) for q, a in faq if not LEAK.search(q + " " + a)][:5]
    title = u["title"]
    for k in (title, u["short"], u["kb"], u["ks"]):
        assert "<" not in k, k
    assert len(title) <= 70 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    sets = G.sets(makers)
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    seo = "ENEM %s: %s – 1000 questões com gabarito" % (short_area, title)
    meta = ("Questões de %s para o ENEM sobre %s: 1000 exercícios com gabarito e explicação, do básico ao nível da prova, em 50 blocos de 20."
            % (short_area, u["short"].lower() if not u["short"][:2].isupper() else u["short"]))
    unit = {"slug": u["slug"], "title": "ENEM %s: %s" % (short_area, title), "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "ENEM %s: %s" % (short_area, title), "standard_url": URL,
            "standard_text": u["std"] + " (Questões no estilo do ENEM, área de %s, segundo a Matriz de Referência do INEP.)" % aname,
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_sub"] + " " + unit["meta_desc"])):
        BAD.append((u["slug"], "leak"))
        return
    if not dry:
        _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
        write_unit("br", "enem", area, unit)


if __name__ == "__main__":
    import br_enem_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    area, want = args[0], args[1:]
    for i, u in enumerate(br_enem_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
