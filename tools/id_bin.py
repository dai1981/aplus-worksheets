# -*- coding: utf-8 -*-
"""
Indonesia / Bahasa Indonesia（国語）。country `id`、subject `bahasa-indonesia`（name「Bahasa Indonesia」）、grade `kelas-1`〜`kelas-12`。
Capaian Pembelajaran Bahasa Indonesia, Kurikulum Merdeka（BSKAP No. 046/H/KR/2025）。Fase A（1–2）, B（3–4）, C（5–6）, D（7–9）。
  elemen: M Menyimak・B Membaca dan Memirsa・P Berbicara dan Mempresentasikan・T Menulis
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [langkah], a)], mist[(salah, benar)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 bagian], benar[], [(salah, penjelasan)], topik, mix=)
  単元は id_bi1（kelas 1–3）・id_bi4（4–6）・id_bi7（7–9）・id_bi10〜12 の UNITS(grade)。問題関数は id_bin_gen
  python3 id_bin.py kelas-4 [slug|nomor …]   seed は 350000 + 1000 × kelas + nomor
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import id_common
import id_sci
from id_sci import it, esc

UPDATED = "2026-12-14"
GRADES = {"kelas-%d" % n: n for n in range(1, 13)}
MODULE = {g: ("id_bi1" if n <= 3 else "id_bi4" if n <= 6 else "id_bi7" if n <= 9 else "id_bi%d" % n) for g, n in GRADES.items()}
DOM = {"M": "Menyimak", "B": "Membaca dan Memirsa", "P": "Berbicara dan Mempresentasikan", "T": "Menulis"}
STD_URL = id_common.STD_URL


def fase(n):
    return "Fase A" if n <= 2 else "Fase B" if n <= 4 else "Fase C" if n <= 6 else "Fase D" if n <= 9 else "Fase E" if n == 10 else "Fase F"


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _q(x):
    return "‘%s’" % x.rstrip(".") if " " in x else x[0].upper() + x[1:]


class K(id_sci.K):
    def G(self, groups, pos="Manakah yang termasuk {g}?", neg="Manakah yang tidak termasuk {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s termasuk %s." % (_q(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s termasuk %s." % (_q(a), g))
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
    out.append(("Soal campuran", mix))
    out.append(("Benar atau salah?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def ok_text(s, where):
    return id_sci.ok_text(s, where)


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(350000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            e = x["e"].replace("!.", "!").replace("?.", "?")
            if e[:1].isalpha() and e[:1].islower():
                e = e[0].upper() + e[1:]
            q = x["q"]
            if q[:1].isalpha() and q[:1].islower():
                q = q[0].upper() + q[1:]
            x["q"], x["e"] = esc(q), esc(e)
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [id_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = id_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    sch = "SD" if n <= 6 else "SMP" if n <= 9 else "SMA"
    write_unit("id", "bahasa-indonesia", grade, {
        "slug": u["slug"], "title": u["title"],
        "seo_title": "%s – Bahasa Indonesia Kelas %d %s: Latihan Soal dengan Kunci Jawaban" % (u["short"], n, sch),
        "short_title": u["short"], "domain": dom, "standard_code": "Capaian Pembelajaran Bahasa Indonesia · %s · %s" % (fase(n), dom),
        "standard_url": STD_URL,
        "standard_text": u["std"] + " (ringkasan Capaian Pembelajaran Bahasa Indonesia Kurikulum Merdeka, %s)" % fase(n),
        "meta_desc": "Latihan soal Bahasa Indonesia Kelas %d %s: %s – %s. 100 soal online dengan pembahasan dan lembar kerja siap cetak dengan kunci jawaban." % (n, sch, u["short"], u["what"]),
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
    import id_bin
    id_bin.main()
