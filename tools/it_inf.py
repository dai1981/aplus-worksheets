# -*- coding: utf-8 -*-
"""
Italia / Informatica。country `it`、subject `informatica`（name「Informatica」）、grade prima-liceo〜quinta-liceo。
  Indicazioni nazionali per i licei (DM 211/2010), liceo scientifico opzione scienze applicate, Informatica.
  単元は it_i1（primo biennio：prima・seconda）・it_i3（secondo biennio：terza・quarta）・it_i5（quinto anno）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [passi], risposta)], mist[(errore, correzione)], faq[], sets=lambda K: [(serie, [(maker, n)])] × 5)
  K は it_sci.K（P・G・TF・B・F）、問題は it_inf_gen。python3 it_inf.py terza-liceo [slug|番号]   seed は 200000 + 1000 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import it_common
import it_sci
from it_sci import K

UPDATED = "2026-12-07"
GR = {"prima-liceo": (9, "prima liceo", "it_i1"), "seconda-liceo": (10, "seconda liceo", "it_i1"), "terza-liceo": (11, "terza liceo", "it_i3"),
      "quarta-liceo": (12, "quarta liceo", "it_i3"), "quinta-liceo": (13, "quinta liceo", "it_i5")}
DOM = {"AC": "Architettura dei computer", "SO": "Sistemi operativi", "AL": "Algoritmi e linguaggi di programmazione", "DE": "Elaborazione digitale dei documenti",
       "RC": "Reti di computer", "IS": "Struttura di Internet e servizi", "CS": "Computazione, calcolo numerico e simulazione", "BD": "Basi di dati"}
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(it_sci.esc(p)) for p in parts)


def ok_text(s, where):
    it_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", CODE_RE.sub("", s)), where)
    return s


def build(grade, u, sort):
    n, gname, _ = GR[grade]
    U_ = Unit(200000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [it_sci.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = it_sci.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    code = "Indicazioni nazionali per i licei · Informatica (opzione scienze applicate) · %s" % dom
    tail = (" (sintesi degli obiettivi specifici di apprendimento di informatica del liceo scientifico, opzione scienze applicate, %s, DM 211/2010)"
            % ("primo biennio" if n <= 10 else "secondo biennio" if n <= 12 else "quinto anno"))
    seo = "%s – Informatica %s: schede ed esercizi con soluzioni" % (short, gname)
    write_unit("it", "informatica", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom, "standard_code": code,
        "standard_url": it_common.STD_URL_LICEI, "standard_text": std + tail,
        "meta_desc": "%s in informatica (%s, liceo scientifico scienze applicate): %s. 100 esercizi corretti online con spiegazioni e una scheda da stampare con le soluzioni." % (short, gname, what),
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
    import it_inf
    it_inf.main()
