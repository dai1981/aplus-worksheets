# -*- coding: utf-8 -*-
"""
Brasil / Língua Portuguesa（国語）。country `br`、subject `portugues`（name「Língua Portuguesa」）、grade 1-ano〜9-ano・1-serie〜3-serie。
  BNCC Língua Portuguesa（Ensino Fundamental: eixos Leitura/escuta, Produção de textos, Oralidade, Análise linguística/semiótica）
  e BNCC Ensino Médio（Linguagens e suas Tecnologias, Língua Portuguesa; campo artístico-literário）。
単元は br_pp1（1º・2º）・br_pp3（3º〜5º）・br_pp6（6º・7º）・br_pp8（8º・9º）・br_pp10（1ª〜3ª série）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [passos], a)], mist[(erro, lembre-se)], faq[(q, a)], sets=lambda K: [(série, [(maker, n)])] × 5)
  K は br_por.KF（br_sci.K の P・G・TF・B に F(fn, *args)）。std5(K, [3 partes], TFt, TFf, topic, mix=) は 3 partes + Exercícios variados + Verdadeiro ou falso?
  python3 br_por.py 3-ano [slug|番号 …]   seed は 238000 + 100 × n + 番号
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import br_sci as _bs
from br_sci import K, ok_text, example, table

UPDATED = "2026-12-14"
GRADES = _bs.GRADES
NAME = _bs.NAME
MODULE = {"1-ano": "br_pp1", "2-ano": "br_pp1", "3-ano": "br_pp3", "4-ano": "br_pp3", "5-ano": "br_pp3",
          "6-ano": "br_pp6", "7-ano": "br_pp6", "8-ano": "br_pp8", "9-ano": "br_pp8",
          "1-serie": "br_pp10", "2-serie": "br_pp10", "3-serie": "br_pp10"}
DOM = {"L": "Leitura/escuta", "P": "Produção de textos", "O": "Oralidade", "A": "Análise linguística/semiótica",
       "C": "Campo artístico-literário"}


class KF(K):
    def G2(self, groups, pos, neg=None, ex="{x}: {g}."):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return _bs.it(neg.format(g=g), a, R.R.sample(mine, 3), ex.format(x=_bs.gq(a), g=h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return _bs.it(pos.format(g=g), a, R.R.sample(ws, 3), ex.format(x=_bs.gq(a), g=g))
        return mk

    def F(self, fn, *a, **kw):
        R = self

        def mk():
            return fn(R.R, *a, **kw)
        return mk


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, dom
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _part(K_, t):
    """('Nome', rows, fwd, back[, dict(kw)]) | ('Nome', {grupo: [..]}[, pos, neg]) | ('Nome', [(maker, n)])"""
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def std5(K_, parts, tft, tff, topic, mix=None):
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b_, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b_[0][0], 7), (c[0][0], 6)]
    out.append(("Exercícios variados", mix))
    out.append(("Verdadeiro ou falso?", [(K_.TF(tft, tff, topic), 20)]))
    return out


esc = _bs.esc


def lesson(think, examples, mist):
    h = "<h2>Como pensar</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(examples)
    h += "<h2>Erros comuns</h2>" + table(["Erro comum", "Lembre-se"], mist)
    return h


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(238000 + 100 * n + sort)
    sets = U_.sets(u["sets"](KF(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    u = dict(u, title=esc(u["title"]), short=esc(u["short"]), kb=esc(u["kb"]), ks=esc(u["ks"]), std=esc(u["std"]), what=esc(u["what"]))
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s and "&lt;" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    gname = NAME[grade]
    if n <= 9:
        assert u["dom"] != "C", u["slug"]
        code = "BNCC Língua Portuguesa · %s · %s" % (gname, dom)
        tail = " (síntese das habilidades da BNCC de Língua Portuguesa para o %s do Ensino Fundamental, eixo %s)" % (gname, dom)
        url = _bs.STD_URL
        seo = "%s – Língua Portuguesa %s: atividades com gabarito" % (u["short"], gname)
        where = "Língua Portuguesa do %s" % gname
    else:
        code = "BNCC Ensino Médio · Língua Portuguesa · %s" % dom
        tail = " (síntese das habilidades da BNCC de Língua Portuguesa para o Ensino Médio, %s; %s)" % (dom.lower(), gname)
        url = _bs.STD_URL_EM
        seo = "%s – Língua Portuguesa %s do Ensino Médio: atividades com gabarito" % (u["short"], gname)
        where = "Língua Portuguesa da %s do Ensino Médio" % gname
    write_unit("br", "portugues", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": u["std"] + tail,
        "meta_desc": "%s em %s: %s. 100 exercícios corrigidos na hora, com explicações, e uma atividade para imprimir com gabarito." % (u["short"], where, u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        try:
            build(grade, u, i + 1)
        except AssertionError:
            print("FAILED", grade, u["slug"])
            raise
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import br_por
    br_por.main()
