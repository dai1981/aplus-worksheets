# -*- coding: utf-8 -*-
"""
Nederland / Informatica。country `nl`、subject `informatica`（name「Informatica」）。
  klas-1〜klas-3：conceptkerndoelen digitale geletterdheid voor de onderbouw vo（SLO 2025、9 kerndoelen in 3 domeinen）
  klas-4：examenprogramma informatica havo/vwo（kern A–F en keuzethema's）
  単元は nl_i1（klas 1・2）・nl_i3（klas 3・4）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(vraag, [stappen], antwoord)], mist[(fout, goed)], faq[], sets=lambda K: [(titel, [(maker, n)])] × 5)
  K は nl_sci.K（P・G・TF・B・F）、問題は nl_inf_gen。python3 nl_inf.py klas-2 [slug|番号]   seed は 310000 + 1000 × klas + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import nl_sci
import nl_common
from nl_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="‘{k}’: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"klas-1": (1, "nl_i1"), "klas-2": (2, "nl_i1"), "klas-3": (3, "nl_i3"), "klas-4": (4, "nl_i3")}
DOM = {  # conceptkerndoelen digitale geletterdheid (onderbouw vo)
       "DS": ("1", "Digitale systemen"), "MI": ("2", "Digitale media en informatie"), "VP": ("3", "Veiligheid en privacy"), "DA": ("4", "Data"),
       "AI": ("5", "Artificiële intelligentie"), "CR": ("6", "Creëren met digitale technologie"), "PR": ("7", "Programmeren"),
       "ZA": ("8", "Digitale technologie, jezelf en de ander"), "SW": ("9", "Digitale technologie, de samenleving en de wereld"),
       # examenprogramma informatica havo/vwo
       "A": ("A", "Vaardigheden"), "B": ("B", "Grondslagen"), "C": ("C", "Informatie"), "D": ("D", "Programmeren"), "E": ("E", "Architectuur"),
       "F": ("F", "Interactie"), "H": ("H", "Databases"), "I": ("I", "Cognitive computing")}
DG_DOMEIN = {"DS": "A", "MI": "A", "VP": "A", "DA": "A", "AI": "A", "CR": "B", "PR": "B", "ZA": "C", "SW": "C"}
DG_DOMEIN_NAAM = {"A": "Praktische kennis en vaardigheden", "B": "Ontwerpen en maken", "C": "Wisselwerking tussen digitale technologie, digitale media, de mens en de samenleving"}
STD_URL_DG = "https://www.slo.nl/publish/pages/22576/functionele_kerndoelen_digitale_geletterdheid_concept_incl_toelichtingsdocument.pdf"
STD_URL_INF = "https://zoek.officielebekendmakingen.nl/stcrt-2016-52085.pdf"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(nl_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    t = re.sub(r"<b>[^<]*\b(and|or|not)\b[^<]*</b>", "x", t)
    nl_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(310000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [nl_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = nl_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    code, dom = DOM[u["dom"]]
    if n <= 3:
        d = DG_DOMEIN[u["dom"]]
        scode = "Conceptkerndoelen digitale geletterdheid · kerndoel %s %s" % (code, dom)
        stext = std + " (samenvatting van de conceptkerndoelen digitale geletterdheid voor de onderbouw vo, SLO 2025, domein %s %s, kerndoel %s %s)" % (d, DG_DOMEIN_NAAM[d], code, dom)
        url = STD_URL_DG
        gname = "klas %d" % n
        seo = "%s – informatica klas %d: werkbladen met antwoorden" % (short, n)
    else:
        scode = "Examenprogramma informatica havo/vwo · %s %s" % (code, dom)
        stext = std + " (samenvatting van het examenprogramma informatica havo/vwo, %s %s %s)" % ("keuzethema" if code in "HI" else "domein", code, dom)
        url = STD_URL_INF
        gname = "klas 4 (havo/vwo)"
        seo = "%s – informatica klas 4 havo/vwo: werkbladen met antwoorden" % short
    write_unit("nl", "informatica", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": stext,
        "meta_desc": "Oefenen met %s voor informatica in %s: %s. 100 oefenvragen online met uitleg en een werkblad om te printen, met antwoorden." % (short.lower() if short[1:2].islower() else short, gname, what),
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
    import nl_inf
    nl_inf.main()
