# -*- coding: utf-8 -*-
"""
Nederland / Nederlands（国語）。country `nl`、subject `nederlands`（name「Nederlands」）、grade `groep-3`〜`groep-8`・`klas-1`〜`klas-3`。
SLO kerndoelen Nederlands（primair onderwijs）と conceptkerndoelen Nederlands（onderbouw vo）。
  domeinen: S Spelling・G Taalbeschouwing en grammatica・W Woordenschat・L Lezen・C Schrijven・M Mondelinge taalvaardigheid・T Literatuur
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [stappen], a)], mist[(fout, goed)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 delen], ware zinnen[], [(onware zin, uitleg)], onderwerp, mix=)
    deel: ("Naam", rows, fwd, back[, dict(kw)]) | ("Naam", {groep: [...]}) | ("Naam", [(maker, n)])
  単元は nl_nd3（groep 3–5）・nl_nd6（groep 6–8）・nl_nd9（klas 1–3）の UNITS(grade)。問題関数は nl_ned_gen
  python3 nl_ned.py groep-6 [slug|nummer …]   seed は 330000 + 1000 × n + nummer（groep N → N、klas N → 8 + N）
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import nl_common
import nl_sci
from nl_sci import it, esc

UPDATED = "2026-12-14"
GRADES = {"groep-%d" % n: n for n in range(3, 9)}
GRADES.update({"klas-%d" % k: 8 + k for k in (1, 2, 3)})
MODULE = {g: ("nl_nd3" if n <= 5 else "nl_nd6" if n <= 8 else "nl_nd9") for g, n in GRADES.items()}
DOM = {"S": "Spelling", "G": "Taalbeschouwing en grammatica", "W": "Woordenschat", "L": "Lezen", "C": "Schrijven",
       "M": "Mondelinge taalvaardigheid", "T": "Literatuur"}
STD_URL = nl_common.STD_URL
STD_URL_VO = "https://www.slo.nl/thema/meer/actualisatie-kerndoelen-examenprogrammas/"
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯ßäöü]")


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(nl_sci.K):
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
                stem = R.R.choice(["Welke zin over %s klopt?", "Wat is waar over %s?", "Welke uitspraak over %s is juist?"]) % topic
                return it(stem, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            stem = R.R.choice(["Welke zin over %s klopt niet?", "Wat is niet waar over %s?", "Welke uitspraak over %s is onjuist?"]) % topic
            return it(stem, f, R.R.sample(true, 3), "‘%s’ klopt niet. %s" % (f.rstrip("."), c))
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
    out.append(("Alles door elkaar", mix))
    out.append(("Waar of niet waar?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s)
    assert not BAD.search(t), ("foreign", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("spatie", where, t[:80])
    return s


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(330000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [nl_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = nl_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 4 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    vo = n >= 9
    gn = "klas %d" % (n - 8) if vo else "groep %d" % n
    if vo:
        code = "Conceptkerndoelen Nederlands onderbouw vo · %s" % dom
        stext = u["std"] + " (samenvatting van de conceptkerndoelen Nederlands voor de onderbouw van het voortgezet onderwijs, SLO, %s)" % gn
    else:
        code = "Kerndoelen Nederlands · %s" % dom
        stext = u["std"] + " (samenvatting van de kerndoelen Nederlands voor het primair onderwijs, SLO, %s)" % gn
    write_unit("nl", "nederlands", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s – Nederlands %s: werkbladen met antwoorden" % (u["short"], gn),
        "short_title": u["short"], "domain": dom, "standard_code": code, "standard_url": STD_URL_VO if vo else STD_URL,
        "standard_text": stext,
        "meta_desc": "Gratis werkbladen Nederlands %s: %s – %s. 100 oefenvragen met uitleg en een A4-werkblad met antwoorden." % (gn, u["short"], u["what"]),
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
    import nl_ned
    nl_ned.main()
