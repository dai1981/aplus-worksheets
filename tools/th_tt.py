# -*- coding: utf-8 -*-
"""
ประเทศไทย / ภาษาไทย（国語）。country `th`、subject `phasa-thai`、grade prathom-1〜6・matthayom-1〜3。
หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้ภาษาไทย
  単元は th_tt1（ป.1–3）・th_tt4（ป.4–6）・th_tt7（ม.1–3）の UNITS(grade)。問題関数は th_tt_gen と vn_tv_gen の mark_find・mark_name・gap
  python3 th_tt.py prathom-4 [slug|番号 …]   seed は 430000 + 1000 × n + 番号（ป.N は n = N、ม.N は n = 6 + N）
"""
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import th_common
import th_sci
from th_sci import ok_text, esc

UPDATED = "2026-12-14"
GR = dict([("prathom-%d" % n, (n, "th_tt1" if n <= 3 else "th_tt4")) for n in range(1, 7)] + [("matthayom-%d" % n, (6 + n, "th_tt7")) for n in (1, 2, 3)])
DOM = {"R": "การอ่าน", "W": "การเขียน", "S": "การฟัง การดู และการพูด", "L": "หลักการใช้ภาษาไทย", "V": "วรรณคดีและวรรณกรรม"}


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(th_sci.K):
    def G(self, groups, pos="ข้อใดเป็น{g}", neg="ข้อใดไม่ใช่{g}"):
        """ชื่อกลุ่มที่มีคำว่า ไม่ จะไม่ถามแบบ “ไม่ใช่” (เลี่ยงปฏิเสธซ้อน)"""
        R = self
        names = sorted(groups)
        from th_sci import it

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and "ไม่" not in g and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s เป็น%s" % (a, h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s เป็น%s" % (a, g))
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
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b[0][0], 7), (c[0][0], 6)]
    out.append(("คำถามรวม", mix))
    out.append(("ถูกหรือผิด", [(K_.TF(tft, tff, topic), 20)]))
    return out


def gshort(n):
    return th_sci.gshort(n)


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(430000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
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
    write_unit("th", "phasa-thai", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s ภาษาไทย %s – แบบฝึกหัดพร้อมเฉลย" % (u["short"], g), "short_title": u["short"], "domain": dom,
        "standard_code": "หลักสูตรแกนกลางฯ ภาษาไทย · %s · %s" % (g, dom), "standard_url": th_common.STD_URL,
        "standard_text": u["std"] + " (สรุปจากตัวชี้วัดและสาระการเรียนรู้แกนกลาง กลุ่มสาระการเรียนรู้ภาษาไทย ฉบับปรับปรุง พ.ศ. 2560 ชั้น%s)" % th_sci.glong(n),
        "meta_desc": "แบบฝึกหัดภาษาไทย %s: %s – %s 100 ข้อพร้อมเฉลยและคำอธิบาย และใบงานพิมพ์ขนาด A4" % (g, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    return importlib.import_module(GR[grade][1]).UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import th_tt
    th_tt.main()
