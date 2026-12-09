# -*- coding: utf-8 -*-
"""
ประเทศไทย / วิทยาการคำนวณ（หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560
กลุ่มสาระการเรียนรู้วิทยาศาสตร์และเทคโนโลยี สาระที่ 4 เทคโนโลยี มาตรฐาน ว 4.2、หนังสือเรียน สสวท.）。
  country `th`、subject `computing`（name「วิทยาการคำนวณ」）、grade prathom-4〜6・matthayom-1〜4。
  単元は th_i4（ป.4–6）・th_i7（ม.1–4）の UNITS(grade)。I(dom, slug, title, short, std, what, kb, ks, think[], ex[(โจทย์, [ขั้นตอน], คำตอบ)], mist[(ผิด, ถูก)], faq[], sets=lambda K: …)
  K は th_sci.K（P・G・TF・B・F）。問題関数は th_inf_gen。
  python3 th_inf.py prathom-5 [slug|番号]   seed は 360000 + 1000 × n + 番号（ป.N は n = N、ม.N は n = 6 + N）
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import th_common
from th_sci import K, ok_text as _ok

UPDATED = "2026-12-08"
GR = dict([("prathom-%d" % n, (n, "th_i4")) for n in (4, 5, 6)] + [("matthayom-%d" % n, (6 + n, "th_i7")) for n in (1, 2, 3, 4)] + [("matthayom-%d" % n, (6 + n, "th_i11")) for n in (5, 6)])
DOM = {"A": "แนวคิดเชิงคำนวณและอัลกอริทึม", "P": "การเขียนโปรแกรม", "D": "ข้อมูลและสารสนเทศ", "I": "อินเทอร์เน็ตและการค้นหาข้อมูล",
       "C": "ระบบคอมพิวเตอร์และเครือข่าย", "S": "การใช้เทคโนโลยีสารสนเทศอย่างปลอดภัยและรับผิดชอบ"}
STD_URL = th_common.STD_URL
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def ok_text(s, where):
    _ok(CODE_RE.sub(" x ", s), where)
    return s


def esc(t):
    return "".join(p if p.startswith("<span class='code'>") else p.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…") for p in CODE_RE.split(t))


def gshort(n):
    return "ป.%d" % n if n <= 6 else "ม.%d" % (n - 6)


def glong(n):
    return ("ประถมศึกษาปีที่ %d" % n) if n <= 6 else ("มัธยมศึกษาปีที่ %d" % (n - 6))


def std_sets(K_, p1, p2, g, tf1, tf2, mix, names):
    """5 ชุด: ตาราง 1 · ตาราง 2（หรือกลุ่ม）· กลุ่ม（หรือโจทย์คำนวณ）· โจทย์ฝึก · ถูกหรือผิด"""
    out = []
    for nm, part in zip(names[:3], (p1, p2, g)):
        out.append((nm, part if isinstance(part, list) else [(part, 20)]))
    out.append((names[3], mix))
    out.append(("ถูกหรือผิด", [(K_.TF(*tf1), 10), (K_.TF(*tf2), 10)]))
    return out


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(360000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = th_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(u["title"]) <= 70 and len(u["kb"]) <= 70 and len(u["ks"]) <= 180, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    g = gshort(n)
    write_unit("th", "computing", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s วิทยาการคำนวณ %s – แบบฝึกหัดพร้อมเฉลย" % (u["short"], g), "short_title": u["short"], "domain": dom,
        "standard_code": "มาตรฐาน ว 4.2 วิทยาการคำนวณ · %s · %s" % (g, dom), "standard_url": STD_URL,
        "standard_text": u["std"] + " (สรุปจากตัวชี้วัดและสาระการเรียนรู้แกนกลาง สาระที่ 4 เทคโนโลยี มาตรฐาน ว 4.2 ฉบับปรับปรุง พ.ศ. 2560 ชั้น%s)" % glong(n),
        "meta_desc": "แบบฝึกหัดวิทยาการคำนวณ %s: %s – %s 100 ข้อพร้อมเฉลยและคำอธิบาย และใบงานพิมพ์ขนาด A4" % (g, u["short"], u["what"]),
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
    import th_inf
    th_inf.main()
