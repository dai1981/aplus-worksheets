# -*- coding: utf-8 -*-
"""
Türkiye / Bilişim Teknolojileri ve Yazılım（Türkiye Yüzyılı Maarif Modeli, Bilişim Teknolojileri ve Yazılım Dersi Öğretim Programı (5 ve 6. Sınıflar), 2025）。
  country `tr`、subject `bilisim`（name「Bilişim Teknolojileri ve Yazılım」）、grade 5-sinif・6-sinif（programın kapsadığı zorunlu sınıflar）。
  domain は programın 6 teması（T1〜T6）。standard_code は「BTY.5.6.1, BTY.5.6.2 · Yazılım Tasarımı ve Programlama」
  単元は tr_i5 の UNITS(grade)
  I(tema, kodlar, slug, title, short, std, what, kb, ks, think[], ex[(soru, [adımlar], cevap)], mist[(hata, doğrusu)], faq[], sets=lambda K: [(başlık, [(maker, n)])] × 5)
  K は tr_sci.K（P・G・TF・B・F）、問題は tr_inf_gen（5–6. sınıf は blok tabanlı）。python3 tr_inf.py 5-sinif [slug|番号]   seed は 290000 + 1000 × sınıf + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import tr_sci
import tr_common
from tr_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="‘{k}’: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"5-sinif": (5, "tr_i5"), "6-sinif": (6, "tr_i5"), "7-sinif": (7, "tr_i7"), "8-sinif": (8, "tr_i7")}
TEMA = {1: "Bilişim Teknolojilerinin Hayatımızdaki Yeri", 2: "Dijital Ürün Tasarımı ve Geliştirme", 3: "Bilgisayar Ağları ve İletişim",
        4: "Bilişim Etiği ve Siber Güvenlik", 5: "Yapay Zekâ", 6: "Yazılım Tasarımı ve Programlama"}
SUBJ = "Bilişim Teknolojileri ve Yazılım"
STD_URL = "https://mufredat.meb.gov.tr/Dosyalar/202591115327350-bili%C5%9Fim%20d%C3%B6p.pdf"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(tema, codes, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert tema in TEMA, slug
    return dict(tema=tema, codes=codes, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(p if p.startswith("<span class='code'>") else quotes(tr_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    tr_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(290000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = "".join(tr_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"])
    body = tr_common.lesson([esc(t) for t in u["think"]], [ex], [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    tema = TEMA[u["tema"]]
    codes = ", ".join("BTY.%d.%s" % (n, c) for c in u["codes"])
    gname = "%d. Sınıf" % n
    if n >= 7:
        scode = "Seçmeli %s (7 ve 8. sınıf) · %s" % (SUBJ, tema)
        stext = std + " (%s seçmeli dersi, %d. sınıf; 5 ve 6. sınıf öğretim programının %d. teması üzerine kurulur: %s; özet)" % (SUBJ, n, u["tema"], tema)
    else:
        scode = "%s · %s" % (codes, tema)
        stext = std + " (Türkiye Yüzyılı Maarif Modeli %s Dersi Öğretim Programı, %d. sınıf, %d. tema: %s; özet)" % (SUBJ, n, u["tema"], tema)
    write_unit("tr", "bilisim", grade, {
        "slug": u["slug"], "title": title, "seo_title": "%s %s %s: Çalışma Kâğıdı ve Cevaplı Test" % (short, gname, SUBJ),
        "short_title": short, "domain": tema, "standard_code": scode, "standard_url": STD_URL,
        "standard_text": stext,
        "meta_desc": "%s %s çalışma kâğıdı: %s – %s. Cevaplı 100 çevrim içi soru ve A4 yazdırılabilir çalışma kâğıdı." % (gname, SUBJ, short, what),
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
    import tr_inf
    tr_inf.main()
