# -*- coding: utf-8 -*-
"""
Deutschland / Deutsch（国語）。country `de`、subject `deutsch`（name「Deutsch」）、grade `klasse-1`〜`klasse-13`。
KMK-Bildungsstandards Deutsch: Primarbereich (2022), Erster/Mittlerer Schulabschluss (2022), Allgemeine Hochschulreife (2012)。
Kompetenzbereiche: R Richtig schreiben・S Sprache und Sprachgebrauch untersuchen・L Lesen / Literarische und pragmatische Texte・
  W Schreiben・Z Sprechen und Zuhören
単元は de_dd1（Klasse 1–2）・de_dd3（3–4）・de_dd5（5–6）・de_dd7（7–8）・de_dd9（9–10）・de_dd11（11–13）の UNITS(grade)。
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [steps], a)], mist[(Fehler, richtig)], faq[(q, a)], sets=lambda K: [(Rundenname, [(maker, n)])] × 5)
  K は de_deu.KD（de_sci.K の P・G・TF・B・F に gen の関数を F で）
  python3 de_deu.py klasse-3 [slug|番号 …]   seed は 160000 + 100 × Klasse + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import de_common
from de_sci import K, esc

UPDATED = "2026-12-09"
STD_URL = {"P": "https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2022/2022_06_23-Bista-Primarbereich-Deutsch.pdf",
           "S": "https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2022/2022_06_23-Bista-ESA-MSA-Deutsch.pdf",
           "A": "https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2012/2012_10_18-Bildungsstandards-Deutsch-Abi.pdf"}
DOM = {"R": "Richtig schreiben", "S": "Sprache und Sprachgebrauch untersuchen", "L": "Lesen – mit Texten und Medien umgehen",
       "T": "Sich mit Texten und Medien auseinandersetzen", "W": "Schreiben", "Z": "Sprechen und Zuhören"}
MODULE = {"klasse-%d" % n: m for n, m in [(1, "de_dd1"), (2, "de_dd1"), (3, "de_dd3"), (4, "de_dd3"), (5, "de_dd5"), (6, "de_dd5"),
                                        (7, "de_dd7"), (8, "de_dd7"), (9, "de_dd9"), (10, "de_dd9"), (11, "de_dd11"), (12, "de_dd11"), (13, "de_dd11")]}
PHASE = {11: "Einführungsphase", 12: "Qualifikationsphase 1", 13: "Qualifikationsphase 2"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯]")


class KD(K):
    def F(self, fn, *a):
        R = self

        def mk():
            return fn(R.R, *a)
        return mk


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, dom
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _part(K, t):
    """('Name', rows, fwd, back[, dict(kw)]) | ('Name', {Gruppe: [..]}) | ('Name', [(maker, n)])"""
    if isinstance(t[1], dict):
        return [(K.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if callable(t[1]) or (isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0])):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K.P(t[1], t[2], t[3], **kw), 20)]


def std5(K, parts, tft, tff, topic, mix=None):
    """drei Teile + gemischte Übung + Richtig oder falsch?"""
    out = [(t[0], _part(K, t)) for t in parts]
    if mix is None:
        a, b_, c = (_part(K, t) for t in parts)
        mix = [(a[0][0], 7), (b_[0][0], 7), (c[0][0], 6)]
    out.append(("Gemischte Übung", mix))
    out.append(("Richtig oder falsch?", [(K.TF(tft, tff, topic), 20)]))
    return out


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s)
    assert not BAD.search(t), ("CJK", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("Leerzeichen", where, t[:80])
    assert '"' not in t and "'" not in t.replace("So geht's", "").replace("&#39;", ""), ("Anführungszeichen", where, t[:80])
    assert ".." not in t.replace("…", ""), ("Punkte", where, t[:80])
    return s


def build(grade, u, sort):
    n = int(grade.split("-")[1])
    U_ = Unit(160000 + 100 * n + sort)
    sets = U_.sets(u["sets"](KD(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = quotes(esc(x["q"])), quotes(esc(x["e"]))
            x["c"] = [quotes(esc(c)) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [de_common.example(quotes(esc(q)), [quotes(esc(t)) for t in st], quotes(esc(a))) for q, st, a in u["ex"]]
    body = de_common.lesson([quotes(esc(t)) for t in u["think"]], ex, [(quotes(esc(a)), quotes(esc(b))) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    if n <= 4:
        code, url, tail = "Bildungsstandards Deutsch (Primarbereich) · " + dom, STD_URL["P"], \
            " (Zusammenfassung nach den Bildungsstandards im Fach Deutsch für den Primarbereich, KMK 2022; die Lehrpläne der Länder setzen ähnliche Schwerpunkte)"
        seo = "%s – Deutsch Klasse %d: Arbeitsblätter mit Lösungen" % (u["short"], n)
    elif n <= 10:
        code, url, tail = "Bildungsstandards Deutsch (MSA) · " + dom, STD_URL["S"], \
            " (Zusammenfassung nach den Bildungsstandards im Fach Deutsch für den Ersten und den Mittleren Schulabschluss, KMK 2022)"
        seo = "%s – Deutsch Klasse %d: Arbeitsblätter mit Lösungen" % (u["short"], n)
    else:
        code, url, tail = "Bildungsstandards Deutsch (Abitur) · " + dom, STD_URL["A"], \
            " (Zusammenfassung nach den Bildungsstandards im Fach Deutsch für die Allgemeine Hochschulreife, KMK 2012; Oberstufe, %s)" % PHASE[n]
        seo = "%s – Deutsch Klasse %d (Oberstufe): Arbeitsblätter mit Lösungen" % (u["short"], n)
    write_unit("de", "deutsch", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": u["std"] + tail,
        "meta_desc": "Übungen zum Thema %s für Deutsch in Klasse %d: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (u["short"], n, u["what"]),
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
    import de_deu
    de_deu.main()
