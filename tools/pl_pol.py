# -*- coding: utf-8 -*-
"""
Polska / Język polski（国語）。country `pl`、subject `polski`（name「Język polski」）、grade `klasa-1`〜`klasa-8`。
Podstawa programowa: klasy I–III edukacja polonistyczna, klasy IV–VIII język polski。
  klasy 1–3 dziedzina: C Czytanie／P Pisanie／J Kształcenie językowe／M Mówienie i słuchanie
  klasy 4–8 dziedzina: L Kształcenie literackie i kulturowe／J Kształcenie językowe／T Tworzenie wypowiedzi
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [kroki], a)], mist[(błąd, dobrze)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 części], prawdziwe[], [(fałszywe, wyjaśnienie)], temat（miejscownik: o …）, mix=)
  単元は pl_po1（1–3）・pl_po4（4–6）・pl_po7（7–8）の UNITS(grade)。問題関数は pl_pol_gen
  python3 pl_pol.py klasa-4 [slug|numer …]   seed は 380000 + 1000 × klasa + numer
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import pl_common
import pl_sci
from pl_sci import it, esc

UPDATED = "2026-12-14"
GRADES = {"klasa-%d" % n: n for n in range(1, 9)}
MODULE = {g: ("pl_po1" if n <= 3 else "pl_po4" if n <= 6 else "pl_po7") for g, n in GRADES.items()}
DOM13 = {"C": "Czytanie", "P": "Pisanie", "J": "Kształcenie językowe", "M": "Mówienie i słuchanie"}
DOM48 = {"L": "Kształcenie literackie i kulturowe", "J": "Kształcenie językowe", "T": "Tworzenie wypowiedzi"}


def up1(s):
    return s[:1].upper() + s[1:]


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(pl_sci.K):
    def F(self, fn, *a):
        R = self

        def mk():
            return fn(R.R, *a)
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
    out.append(("Pytania mieszane", mix))
    out.append(("Prawda czy fałsz?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def build(grade, u, sort):
    n = GRADES[grade]
    D = DOM13 if n <= 3 else DOM48
    assert u["dom"] in D, u["slug"]
    U_ = Unit(380000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            e = x["e"].replace("!.", "!").replace("?.", "?").replace("..", ".")
            q = x["q"]
            if q[:1].isalpha() and q[:1].islower():
                q = up1(q)
            if e[:1].isalpha() and e[:1].islower():
                e = up1(e)
            x["q"], x["e"] = esc(q), esc(e)
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                pl_sci.ok_text(t, u["slug"])
    ex = [pl_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = pl_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        pl_sci.ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = D[u["dom"]]
    if n <= 3:
        code = "Podstawa programowa, edukacja polonistyczna (klasy I–III) · %s" % dom
        tail = " (streszczenie wymagań podstawy programowej: edukacja polonistyczna, klasy I–III, klasa %d)" % n
    else:
        code = "Podstawa programowa, język polski (klasy IV–VIII) · %s" % dom
        tail = " (streszczenie wymagań podstawy programowej: język polski, klasy IV–VIII, klasa %d)" % n
    write_unit("pl", "polski", grade, {
        "slug": u["slug"], "title": u["title"],
        "seo_title": "%s – język polski, klasa %d: karty pracy z odpowiedziami" % (u["short"], n),
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": pl_common.STD_URL,
        "standard_text": u["std"] + tail,
        "meta_desc": "Język polski, klasa %d: %s – %s. 100 pytań z natychmiastową odpowiedzią, wyjaśnienia i karta pracy do druku z odpowiedziami." % (n, u["short"], u["what"]),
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
    import pl_pol
    pl_pol.main()
