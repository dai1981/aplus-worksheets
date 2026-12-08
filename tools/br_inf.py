# -*- coding: utf-8 -*-
"""
Brasil / Computação。country `br`、subject `computacao`（name「Computação」）、grade 6-ano〜9-ano・1-serie〜3-serie。
  BNCC Computação (complemento à BNCC: Parecer CNE/CEB nº 2/2022, Resolução CNE/CEB nº 1/2022)。
  eixos: PC Pensamento computacional／MD Mundo digital／CD Cultura digital。コードは EF06CO01〜EF09CO10、EM13CO01〜EM13CO26
  単元は br_i6（6º・7º）・br_i8（8º・9º）・br_iem（1ª〜3ª série）の UNITS(grade)
  I(dom, slug, codes, title, short, std, what, kb, ks, think[], ex[(q, [passos], resposta)], mist[(erro, correção)], faq[], sets=lambda K: [(série, [(maker, n)])] × 5)
  K は br_sci.K（P・G・TF・B・F）、問題は br_inf_gen。python3 br_inf.py 8-ano [slug|番号]   seed は 220000 + 1000 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import br_sci
from br_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="“{k}”: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)

UPDATED = "2026-12-07"
GR = {"1-ano": (1, "1º ano", "br_i1"), "2-ano": (2, "2º ano", "br_i1"), "3-ano": (3, "3º ano", "br_i1"), "4-ano": (4, "4º ano", "br_i1"), "5-ano": (5, "5º ano", "br_i1"),
      "6-ano": (6, "6º ano", "br_i6"), "7-ano": (7, "7º ano", "br_i6"), "8-ano": (8, "8º ano", "br_i8"), "9-ano": (9, "9º ano", "br_i8"),
      "1-serie": (10, "1ª série", "br_iem"), "2-serie": (11, "2ª série", "br_iem"), "3-serie": (12, "3ª série", "br_iem")}
DOM = {"PC": "Pensamento computacional", "MD": "Mundo digital", "CD": "Cultura digital"}
STD_URL = "https://www.gov.br/mec/pt-br/escolas-conectadas/AnexoaoParecerCNECEBn22022BNCCComputao.pdf"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, codes, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    assert codes and all(re.match(r"^(EF0[1-9]CO(0[1-9]|1[01])|EM13CO([01]\d|2[0-6]))$", c) for c in codes), (slug, codes)
    return dict(dom=dom, slug=slug, codes=codes, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(br_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    br_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, gname, _ = GR[grade]
    U_ = Unit(220000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [br_sci.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = br_sci.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    code = "BNCC Computação · %s" % ", ".join(u["codes"])
    stage = "%s do Ensino Fundamental" % gname if n <= 9 else "Ensino Médio"
    tail = " (síntese das habilidades da BNCC Computação, %s, eixo %s)" % (stage, dom)
    seo = "%s – Computação %s: atividades com gabarito" % (short, gname)
    write_unit("br", "computacao", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom, "standard_code": code,
        "standard_url": STD_URL, "standard_text": std + tail,
        "meta_desc": "%s em computação (%s, BNCC Computação): %s. 100 exercícios corrigidos na hora, com explicações, e uma folha para imprimir com gabarito." % (short, gname, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(GR[grade][2]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import br_inf
    br_inf.main()
