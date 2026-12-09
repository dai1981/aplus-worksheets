# -*- coding: utf-8 -*-
"""
Việt Nam / Tin học（Chương trình môn Tin học, Chương trình GDPT 2018（Thông tư 32/2018/TT-BGDĐT）。単元は SGK Tin học «Kết nối tri thức với cuộc sống» の順）。
  country `vn`、subject `tin-hoc`（name「Tin học」）、grade lop-3〜lop-10。単元は vn_i3（lớp 3–5）・vn_i6（lớp 6–10）の UNITS(grade)。
  K は vn_sci.K、問題関数は vn_inf_gen。python3 vn_inf.py lop-7 [slug|番号]   seed は 370000 + 1000 × lớp + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import vn_common
from vn_sci import K, ok_text as _ok

UPDATED = "2026-12-08"
GR = {"lop-%d" % n: (n, "vn_i3" if n <= 5 else "vn_i6" if n <= 10 else "vn_i11") for n in range(3, 13)}
DOM = {"A": "Máy tính và cộng đồng", "B": "Mạng máy tính và Internet", "C": "Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin",
       "D": "Đạo đức, pháp luật và văn hóa trong môi trường số", "E": "Ứng dụng tin học", "F": "Giải quyết vấn đề với sự trợ giúp của máy tính", "G": "Hướng nghiệp với tin học"}
STD_URL = vn_common.STD_URL
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def ok_text(s, where):
    _ok(CODE_RE.sub(" x ", s), where)
    return s


def esc(t):
    return "".join(p if p.startswith("<span class='code'>") else p.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…") for p in CODE_RE.split(t))


def std_sets(K_, p1, p2, g, tf1, tf2, mix, names):
    """5 bộ: bảng 1 · bảng 2 (hoặc nhóm) · bộ thứ 3 (một maker hoặc danh sách) · luyện tập · đúng hay sai"""
    out = []
    for nm, part in zip(names[:3], (p1, p2, g)):
        out.append((nm, part if isinstance(part, list) else [(part, 20)]))
    out.append((names[3], mix))
    out.append(("Đúng hay sai", [(K_.TF(*tf1), 10), (K_.TF(*tf2), 10)]))
    return out


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(370000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = vn_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    write_unit("vn", "tin-hoc", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s – Tin học lớp %d: phiếu bài tập có đáp án" % (u["short"], n), "short_title": u["short"], "domain": dom,
        "standard_code": "Chương trình môn Tin học (GDPT 2018) · Lớp %d · Chủ đề %s: %s" % (n, u["dom"], dom), "standard_url": STD_URL,
        "standard_text": u["std"] + " (tóm tắt yêu cầu cần đạt môn Tin học lớp %d, chủ đề %s: %s, Chương trình GDPT 2018)" % (n, u["dom"], dom),
        "meta_desc": "Phiếu bài tập Tin học lớp %d: %s – %s. 100 câu trắc nghiệm trực tuyến có lời giải và phiếu in khổ A4 có đáp án." % (n, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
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
    import vn_inf
    vn_inf.main()
