# -*- coding: utf-8 -*-
"""
Việt Nam / Tiếng Việt – Ngữ văn（国語）。country `vn`、subject `tieng-viet`、grade `lop-1`〜`lop-9`。
Chương trình môn Ngữ văn (GDPT 2018): lớp 1–5 Tiếng Việt, lớp 6–9 Ngữ văn。
  単元は vn_tv1（1–3）・vn_tv4（4–5）・vn_tv6（6–7）・vn_tv8（8–9）の UNITS(grade)。問題関数は vn_tv_gen
  python3 vn_tv.py lop-4 [slug|số …]   seed は 390000 + 1000 × lớp + số
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import vn_common
import vn_sci
from vn_sci import it, esc

UPDATED = "2026-12-14"
GRADES = {"lop-%d" % n: n for n in range(1, 10)}
MODULE = {g: ("vn_tv1" if n <= 3 else "vn_tv4" if n <= 5 else "vn_tv6" if n <= 7 else "vn_tv8") for g, n in GRADES.items()}
DOM = {"R": "Đọc", "W": "Viết", "S": "Nói và nghe", "L": "Kiến thức tiếng Việt", "V": "Kiến thức văn học"}


def up1(s):
    return s[:1].upper() + s[1:]


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(vn_sci.K):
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
    out.append(("Câu hỏi tổng hợp", mix))
    out.append(("Đúng hay sai?", [(K_.TF(tft, tff, topic), 20)]))
    return out


def subj_name(n):
    return "Tiếng Việt" if n <= 5 else "Ngữ văn"


def build(grade, u, sort):
    n = GRADES[grade]
    assert u["dom"] in DOM, u["slug"]
    U_ = Unit(390000 + 1000 * n + sort)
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
                vn_sci.ok_text(t, u["slug"])
    ex = [vn_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = vn_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        vn_sci.ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    sn = subj_name(n)
    write_unit("vn", "tieng-viet", grade, {
        "slug": u["slug"], "title": u["title"],
        "seo_title": "%s – %s lớp %d: phiếu bài tập có đáp án" % (u["short"], sn, n),
        "short_title": u["short"], "domain": dom, "standard_code": "Lớp %d · %s · %s" % (n, sn, dom),
        "standard_url": vn_common.STD_URL,
        "standard_text": u["std"] + " (tóm tắt yêu cầu cần đạt, Chương trình môn Ngữ văn – GDPT 2018, lớp %d)" % n,
        "meta_desc": "%s lớp %d: %s – %s. 100 câu hỏi có đáp án ngay, giải thích và phiếu bài tập in được." % (sn, n, u["short"], u["what"]),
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
    import vn_tv
    vn_tv.main()
