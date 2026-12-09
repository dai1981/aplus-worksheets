# -*- coding: utf-8 -*-
"""
Polska / Informatyka（podstawa programowa kształcenia ogólnego: szkoła podstawowa, klasy IV–VIII, i liceum ogólnokształcące, zakres podstawowy）。
  country `pl`、subject `informatyka`（name「Informatyka」）、grade klasa-6〜klasa-8・liceum-1。
  domain は podstawa programowa の 5 działów（I–V）。単元は pl_i6（klasa 6・7）・pl_i8（klasa 8・liceum 1）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(pytanie, [kroki], odpowiedź)], mist[(błąd, dobrze)], faq[], sets=lambda K: [(tytuł, [(maker, n)])] × 5)
  K は pl_sci.K（P・G・TF・B・F。TF の topic は「o …」の後の前置格）、問題は pl_inf_gen。python3 pl_inf.py klasa-7 [slug|numer]   seed は 320000 + 1000 × n + numer（liceum-1 は n = 11）
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import pl_sci
import pl_common
from pl_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="„{k}”: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"klasa-4": (4, "pl_i4"), "klasa-5": (5, "pl_i4"), "klasa-6": (6, "pl_i6"), "klasa-7": (7, "pl_i6"), "klasa-8": (8, "pl_i8"), "liceum-1": (11, "pl_i8"), "liceum-2": (12, "pl_i11"), "liceum-3": (13, "pl_i11")}
DOM = {"I": "Rozumienie, analizowanie i rozwiązywanie problemów",
       "II": "Programowanie i rozwiązywanie problemów z wykorzystaniem komputera i innych urządzeń cyfrowych",
       "III": "Posługiwanie się komputerem, urządzeniami cyfrowymi i sieciami komputerowymi",
       "IV": "Rozwijanie kompetencji społecznych",
       "V": "Przestrzeganie prawa i zasad bezpieczeństwa"}
ROMAN = {6: "VI", 7: "VII", 8: "VIII"}
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(pl_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    t = re.sub(r"<b>[^<]*\b(and|or|not)\b[^<]*</b>", "x", t)
    pl_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(320000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [pl_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = pl_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    if n <= 8:
        scode = "Podstawa programowa, informatyka · %s. %s" % (u["dom"], dom)
        stext = std + " (streszczenie wymagań podstawy programowej kształcenia ogólnego, II etap edukacyjny, informatyka, klasy IV–VIII, dział %s)" % u["dom"]
        url = pl_common.STD_URL
        gname = "w klasie %d" % n
        seo = "%s – informatyka, klasa %d: karty pracy z odpowiedziami" % (short, n)
    else:
        scode = "Podstawa programowa, informatyka (liceum, zakres podstawowy) · %s. %s" % (u["dom"], dom)
        stext = std + " (streszczenie wymagań podstawy programowej kształcenia ogólnego dla liceum ogólnokształcącego, informatyka, zakres podstawowy, dział %s)" % u["dom"]
        url = pl_common.STD_URL_LO
        gname = "w liceum (klasa %d)" % (n - 10)
        seo = "%s – informatyka, liceum klasa %d: karty pracy z odpowiedziami" % (short, n - 10)
    write_unit("pl", "informatyka", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": stext,
        "meta_desc": "Ćwiczenia z informatyki %s: %s – %s. 100 zadań online z wyjaśnieniami i karta pracy do wydruku z odpowiedziami." % (gname, short, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(GR[grade][1]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import pl_inf
    pl_inf.main()
