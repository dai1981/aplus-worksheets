# -*- coding: utf-8 -*-
"""
Sverige / Svenska（国語）。country `se`、subject `svenska`（name「Svenska」）、grade `arskurs-1`〜`arskurs-9`。
Lgr22 kursplanen i svenska（centralt innehåll åk 1–3, 4–6, 7–9）。
  områden: L Läsa och skriva・T Berättande texter och faktatexter・S Tala, lyssna och samtala・K Källkritik・R Språkbruk・G Grammatik och ordkunskap・H Språk och litteratur i samhället
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [steg], a)], mist[(fel, rätt)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 delar], sanna[], [(falsk, förklaring)], ämne, mix=)
  単元は se_sv1（åk 1–3）・se_sv4（åk 4–6）・se_sv7（åk 7–9）の UNITS(grade)。問題関数は se_sve_gen
  python3 se_sve.py arskurs-6 [slug|nummer …]   seed は 340000 + 1000 × åk + nummer
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import se_common
import se_sci
from se_sci import it, esc

UPDATED = "2026-12-14"
GRADES = {"arskurs-%d" % n: n for n in range(1, 10)}
MODULE = {g: ("se_sv1" if n <= 3 else "se_sv4" if n <= 6 else "se_sv7") for g, n in GRADES.items()}
DOM = {"L": "Läsa och skriva", "T": "Berättande texter och faktatexter", "S": "Tala, lyssna och samtala", "K": "Informationssökning och källkritik",
       "R": "Språkbruk", "G": "Grammatik och ordkunskap", "H": "Språk och litteratur i samhället"}
STD_URL = "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/svenska"
STAGE = {1: "1–3", 2: "1–3", 3: "1–3", 4: "4–6", 5: "4–6", 6: "4–6", 7: "7–9", 8: "7–9", 9: "7–9"}
BAD = se_sci.BAD


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(se_sci.K):
    def F(self, fn, *a):
        R = self

        def mk():
            return fn(R.R, *a)
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                stem = R.R.choice(["Vilket påstående om %s är sant?", "Vilken mening om %s stämmer?", "Vad är rätt om %s?"]) % topic
                return it(stem, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            stem = R.R.choice(["Vilket påstående om %s är fel?", "Vilken mening om %s stämmer inte?", "Vad är inte rätt om %s?"]) % topic
            return it(stem, f, R.R.sample(true, 3), "”%s” stämmer inte. %s" % (f.rstrip("."), c))
        return mk


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def S5(K_, parts, tft, tff, topic, mix=None):
    for s in tft + [a for a, _ in tff]:
        assert s.endswith((".", "!", "?")), s
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b[0][0], 7), (c[0][0], 6)]
    out.append(("Blandade frågor", mix))
    out.append(("Sant eller falskt?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def ok_text(s, where):
    return se_sci.ok_text(s, where)


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(340000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [se_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = se_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    gn = "årskurs %d" % n
    code = "Lgr22 Svenska åk %s · %s" % (STAGE[n], dom)
    stext = u["std"] + " (sammanfattning av det centrala innehållet i kursplanen i svenska, Lgr22, årskurs %s)" % STAGE[n]
    write_unit("se", "svenska", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s – svenska %s: arbetsblad med facit" % (u["short"], gn),
        "short_title": u["short"], "domain": dom, "standard_code": code, "standard_url": STD_URL,
        "standard_text": stext,
        "meta_desc": "Gratis arbetsblad i svenska för %s: %s – %s. 100 övningsfrågor med förklaringar och ett utskrivbart A4-blad med facit." % (gn, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": esc(q), "a": esc(a)} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import se_sve
    se_sve.main()
