# -*- coding: utf-8 -*-
"""
Deutschland / Informatik。country `de`、subject `informatik`（name「Informatik」）、grade `klasse-5`〜`klasse-10`。
GI-Bildungsstandards Informatik für die Sekundarstufe I（2008）の Inhaltsbereiche：
  I Information und Daten・A Algorithmen・S Sprachen und Automaten・IS Informatiksysteme・G Informatik, Mensch und Gesellschaft
単元は de_i5（Klasse 5–6）・de_i7（7–8）・de_i9（9–10）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[], mist[(Fehler, richtig)], faq[], sets=lambda K: [(Rundenname, [(maker, n)])] × 5)
  K は de_sci.K（P・G・TF・B・F）、問題の生成は de_inf_gen
  python3 de_inf.py klasse-7 [slug|番号 …]   seed は 150000 + 100 × Klasse + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import de_common
from de_sci import K, esc

UPDATED = "2026-12-07"
STD_URL = "https://informatikstandards.de/"
DOM = {"I": "Information und Daten", "A": "Algorithmen", "S": "Sprachen und Automaten", "IS": "Informatiksysteme", "G": "Informatik, Mensch und Gesellschaft"}
MODULE = {"klasse-5": "de_i5", "klasse-6": "de_i5", "klasse-7": "de_i7", "klasse-8": "de_i7", "klasse-9": "de_i9", "klasse-10": "de_i9", "klasse-11": "de_io", "klasse-12": "de_io", "klasse-13": "de_io"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯]|\b(the|and|is|of|which|what)\b")


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    """gerade Anführungszeichen im Text (nicht in Tags) als Zeichenreferenz"""
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def ok_text(s, where, code_ok=False):
    t = re.sub(r"<[^>]+>", "", s)
    assert not BAD.search(re.sub(r"<span class='code'>.*?</span>|<b>[^<]*</b>|„[^“]*“", "", s).replace("&#39;", "'")) or code_ok, ("Wort", where, t[:120])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("Leerzeichen", where, t[:80])
    assert '"' not in t and "'" not in t.replace("So geht's", ""), ("Anführungszeichen", where, t[:80])
    return s


def build(grade, u, sort):
    n = int(grade.split("-")[1])
    U_ = Unit(150000 + 100 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = quotes(esc(x["q"])), quotes(esc(x["e"]))
            x["c"] = [quotes(esc(c)) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"], True)
    ex = [de_common.example(quotes(esc(q)), [quotes(esc(t)) for t in st], quotes(esc(a))) for q, st, a in u["ex"]]
    body = de_common.lesson([quotes(esc(t)) for t in u["think"]], ex, [(quotes(esc(a)), quotes(esc(b))) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    if n >= 11:
        stext = u["std"] + " (Zusammenfassung nach den Bildungsstandards Informatik für die Sekundarstufe II der Gesellschaft für Informatik, 2016; die Lehrpläne der Länder für die gymnasiale Oberstufe setzen ähnliche Schwerpunkte)"
        scode = "Bildungsstandards Informatik Sek II (GI) · " + dom
        seo = "%s – Informatik Klasse %d (Oberstufe): Arbeitsblätter mit Lösungen" % (u["short"], n)
    else:
        stext = u["std"] + " (Zusammenfassung nach den Grundsätzen und Standards für die Informatik in der Schule der Gesellschaft für Informatik, Sekundarstufe I, 2008; die Lehrpläne der Länder setzen ähnliche Schwerpunkte)"
        scode = "Bildungsstandards Informatik (GI) · " + dom
        seo = "%s – Informatik Klasse %d: Arbeitsblätter mit Lösungen" % (u["short"], n)
    write_unit("de", "informatik", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": scode,
        "standard_url": STD_URL,
        "standard_text": stext,
        "meta_desc": "Übungen zum Thema %s für Informatik in Klasse %d: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (u["short"], n, u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": quotes(q), "a": quotes(a)} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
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
    import de_inf
    de_inf.main()
