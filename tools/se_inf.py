# -*- coding: utf-8 -*-
"""
Sverige / Programmering。country `se`、subject `programmering`（name「Programmering」）。
  arskurs-7〜arskurs-9：Lgr22, kursplanerna i matematik (algoritmer och programmering) och teknik (åk 7–9)
  programmering-1：Gy25, ämnet programmering, Programmering nivå 1
  単元は se_i7（åk 7・8）・se_i9（åk 9・Programmering nivå 1）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(fråga, [steg], svar)], mist[(fel, rätt)], faq[], sets=lambda K: [(titel, [(maker, n)])] × 5)
  K は se_sci.K（P・G・TF・B・F）、問題は se_inf_gen。python3 se_inf.py arskurs-8 [slug|番号]   seed は 340000 + 1000 × n + 番号（programmering-1 は n = 10）
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import se_sci
import se_common
from se_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="”{k}”: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"arskurs-7": (7, "se_i7"), "arskurs-8": (8, "se_i7"), "arskurs-9": (9, "se_i9"), "programmering-1": (10, "se_i9"), "programmering-2": (11, "se_i10")}
DOM = {  # Lgr22 åk 7–9
       "PR": ("Matematik och teknik", "Algoritmer och programmering"), "DS": ("Teknik", "Digitala system och nätverk"),
       "DI": ("Matematik och teknik", "Data och information"), "SA": ("Teknik", "Digitalisering och samhälle"),
       # Gy25 Programmering nivå 1
       "GP": ("", "Grundläggande programmering"), "OO": ("", "Objektorientering"), "AD": ("", "Algoritmer och datastrukturer"),
       "FT": ("", "Felsökning och undantagshantering"), "PM": ("", "Programmet och dess miljö")}
URL_TEKNIK = "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/teknik"
URL_PRR = "https://syllabuswebb.skolverket.se/subject/PRR/1/pdf"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(se_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    se_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(340000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [se_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = se_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    subj, dom = DOM[u["dom"]]
    if n <= 9:
        scode = "Lgr22 åk 7–9 · %s · %s" % (subj, dom)
        stext = std + " (sammanfattning av det centrala innehållet i kursplanerna i %s, Lgr22, årskurs 7–9)" % ("matematik och teknik" if subj.startswith("Matematik") else "teknik")
        url = se_common.STD_URL if subj.startswith("Matematik") else URL_TEKNIK
        gname = "årskurs %d" % n
        seo = "%s – programmering årskurs %d: arbetsblad med facit" % (short, n)
    else:
        niva = n - 9
        scode = "Gy25 Programmering nivå %d · %s" % (niva, dom)
        stext = std + " (sammanfattning av det centrala innehållet i ämnet programmering, Gy25, Programmering nivå %d)" % niva
        url = URL_PRR
        gname = "Programmering nivå %d" % niva
        seo = "%s – Programmering nivå %d: arbetsblad med facit" % (short, niva)
    write_unit("se", "programmering", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": stext,
        "meta_desc": "Öva på %s i programmering, %s: %s. 100 övningsfrågor online med förklaringar och ett arbetsblad att skriva ut, med facit." % (short.lower() if short[1:2].islower() else short, gname, what),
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
    import se_inf
    se_inf.main()
