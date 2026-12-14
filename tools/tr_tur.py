# -*- coding: utf-8 -*-
"""
Türkiye / Türkçe（国語）。country `tr`、subject `turkce`（name「Türkçe」）、grade `1-sinif`〜`8-sinif`。
Türkiye Yüzyılı Maarif Modeli Türkçe Dersi Öğretim Programı（ilkokul 1–4, ortaokul 5–8）。
  beceri alanı: D Dinleme/İzleme・K Konuşma・O Okuma・Y Yazma
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [adımlar], a)], mist[(hata, doğrusu)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 bölüm], doğru[], [(yanlış, açıklama)], konu, mix=)
  単元は tr_tu1（1–3）・tr_tu4（4–6）・tr_tu7（7–8）の UNITS(grade)。問題関数は tr_tur_gen
  python3 tr_tur.py 4-sinif [slug|numara …]   seed は 360000 + 1000 × sınıf + numara
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import tr_common
import tr_sci
from tr_sci import it, esc, up1

UPDATED = "2026-12-14"
GRADES = {"%d-sinif" % n: n for n in range(1, 9)}
MODULE = {g: ("tr_tu1" if n <= 3 else "tr_tu4" if n <= 6 else "tr_tu7") for g, n in GRADES.items()}
DOM = {"D": "Dinleme/İzleme", "K": "Konuşma", "O": "Okuma", "Y": "Yazma"}
STD_URL = {"ilk": "https://tymm.meb.gov.tr/ogretim-programlari/ders/ilkokul-turkce-dersi", "orta": "https://tymm.meb.gov.tr/ogretim-programlari/ders/ortaokul-turkce-dersi"}


def okul(n):
    return "İlkokul" if n <= 4 else "Ortaokul"


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _q(x):
    return "‘%s’" % x.rstrip(".")


class K(tr_sci.K):
    def G(self, groups, pos="Aşağıdakilerden hangisi ‘{g}’ grubundadır?", neg="Aşağıdakilerden hangisi ‘{g}’ grubunda değildir?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s: %s." % (_q(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s: %s." % (_q(a), g))
        return mk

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
    out.append(("Karışık sorular", mix))
    out.append(("Doğru mu, yanlış mı?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def ok_text(s, where):
    return tr_sci.ok_text(s, where)


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(360000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            e = x["e"].replace("!.", "!").replace("?.", "?")
            if e[:1].isalpha() and e[:1].islower():
                e = up1(e)
            q = x["q"]
            if q[:1].isalpha() and q[:1].islower():
                q = up1(q)
            x["q"], x["e"] = esc(q), esc(e)
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [tr_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = tr_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    sch = okul(n)
    write_unit("tr", "turkce", grade, {
        "slug": u["slug"], "title": u["title"],
        "seo_title": "%s – %d. Sınıf Türkçe: Çalışma Kâğıdı ve Cevaplı Test" % (u["short"], n),
        "short_title": u["short"], "domain": dom, "standard_code": "Türkçe Dersi Öğretim Programı · %d. Sınıf · %s" % (n, dom),
        "standard_url": STD_URL["ilk" if n <= 4 else "orta"],
        "standard_text": u["std"] + " (Türkiye Yüzyılı Maarif Modeli %s Türkçe Dersi Öğretim Programı özeti, %d. sınıf)" % (sch, n),
        "meta_desc": "%d. sınıf Türkçe: %s – %s. Anında düzeltilen 100 soru, açıklamalar ve cevap anahtarlı yazdırılabilir çalışma kâğıdı." % (n, u["short"], u["what"]),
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
    import tr_tur
    tr_tur.main()
