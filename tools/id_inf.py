# -*- coding: utf-8 -*-
"""
Indonesia / Informatika（Kurikulum Merdeka、Capaian Pembelajaran Informatika、Keputusan Kepala BSKAP No. 046/H/KR/2025）。
  country `id`、subject `informatika`（name「Informatika」）、grade kelas-7〜kelas-9（SMP、Fase D）・kelas-10（SMA、Fase E）・kelas-11〜12（SMA、Fase F、pilihan）。
  domain は CP の elemen：BK Berpikir Komputasional／TIK Teknologi Informasi dan Komunikasi／SK Sistem Komputer／
  JKI Jaringan Komputer dan Internet／AD Analisis Data／AP Algoritma dan Pemrograman／DSI Dampak Sosial Informatika／PLB Praktik Lintas Bidang
  単元は id_i7（kelas 7・8）・id_i9（kelas 9・10）・id_i11（kelas 11・12）の UNITS(grade)
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(soal, [langkah], jawaban)], mist[(kesalahan, yang benar)], faq[], sets=lambda K: [(judul, [(maker, n)])] × 5)
  K は id_sci.K（P・G・TF・B・F）、問題は id_inf_gen。python3 id_inf.py kelas-8 [slug|番号]   seed は 280000 + 1000 × kelas + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import id_sci
import id_common
from id_sci import K as _K


class K(_K):
    def P(self, rows, fwd, back=None, fe="‘{k}’: {v}", **kw):
        return _K.P(self, rows, fwd, back, fe=fe, **kw)


UPDATED = "2026-12-07"
GR = {"kelas-7": (7, "Fase D", "SMP", "id_i7"), "kelas-8": (8, "Fase D", "SMP", "id_i7"),
      "kelas-9": (9, "Fase D", "SMP", "id_i9"), "kelas-10": (10, "Fase E", "SMA", "id_i9"),
      "kelas-11": (11, "Fase F", "SMA", "id_i11"), "kelas-12": (12, "Fase F", "SMA", "id_i11")}
DOM = {"BK": "Berpikir Komputasional", "TIK": "Teknologi Informasi dan Komunikasi", "SK": "Sistem Komputer",
       "JKI": "Jaringan Komputer dan Internet", "AD": "Analisis Data", "AP": "Algoritma dan Pemrograman",
       "DSI": "Dampak Sosial Informatika", "PLB": "Praktik Lintas Bidang"}
STD_URL = id_common.STD_URL
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    parts = CODE_RE.split(t)
    return "".join(quotes(p) if p.startswith("<span class='code'>") else quotes(id_sci.esc(p)) for p in parts)


def ok_text(s, where):
    t = CODE_RE.sub(" x", s)
    t = re.sub(r"<table.*?</table>", " x", t, flags=re.S)
    id_sci.ok_text(re.sub(r" \.(?=[a-z])", " x", t), where)
    return s


def build(grade, u, sort):
    n, fase, sch, _ = GR[grade]
    U_ = Unit(280000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [id_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = id_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    seo = "%s – Informatika Kelas %d %s: Latihan Soal dengan Kunci Jawaban" % (short, n, sch)
    write_unit("id", "informatika", grade, {
        "slug": u["slug"], "title": title, "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": "Capaian Pembelajaran Informatika · %s · %s" % (fase, dom),
        "standard_url": STD_URL, "standard_text": std + " (ringkasan Capaian Pembelajaran Informatika Kurikulum Merdeka, %s, elemen %s)" % (fase, dom),
        "meta_desc": "Latihan soal Informatika Kelas %d %s tentang %s: %s. 100 soal online dengan pembahasan dan lembar kerja siap cetak dengan kunci jawaban." % (n, sch, short, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(GR[grade][3]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import id_inf
    id_inf.main()
