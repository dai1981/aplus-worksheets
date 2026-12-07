# -*- coding: utf-8 -*-
"""
台灣 / 資訊科技（十二年國民基本教育課程綱要 科技領域：資訊科技。國中 7〜9 年級為部定課程，高中為部定必修「資訊科技」）。
  country `tw`、subject `informatics`（name「資訊科技」）、grade grade-7〜grade-10。
  domain は課綱の 6 個學習內容（A 演算法、P 程式設計、S 系統平台、D 資料表示、處理及分析、T 資訊科技應用、H 資訊科技與人類社會）。
  単元は tw_i7（grade-7・8）・tw_i9（grade-9・10）の UNITS(grade)、I(dom, slug, title, short, std, what, kb, ks, think[], ex[(題目, [步驟], 答案)], mist[(錯誤, 正確)], faq[], sets=lambda K: [(題組名, [(maker, n)])] × 5)
  python3 tw_inf.py grade-8 [slug|番号]   seed は 330000 + 1000 × 学年 + 番号
"""
import re
import sys
import copy
import importlib
import opencc
from sci_common import Unit, item
from ws_common import write_unit
import tw_common

UPDATED = "2026-12-07"
GR = {"grade-7": (7, "tw_i7"), "grade-8": (8, "tw_i7"), "grade-9": (9, "tw_i9"), "grade-10": (10, "tw_i9")}
GNAME = {7: "國中七年級", 8: "國中八年級", 9: "國中九年級", 10: "高中"}
DOM = {"A": "演算法", "P": "程式設計", "S": "系統平台", "D": "資料表示、處理及分析", "T": "資訊科技應用", "H": "資訊科技與人類社會"}
STD_URL = "https://www.naer.edu.tw/upload/1/16/doc/816/十二年國民基本教育課程綱要國民中學暨普通型高級中等學校-科技領域.pdf"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)
_S2T = opencc.OpenCC("s2tw")
ALLOW = set("台干里占布只才祕")


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _txt(s):
    return re.sub(r"<[^>]+>", "", CODE_RE.sub(" ", s))


def ok_text(s, where):
    t = _txt(s)
    bad = [a for a in set(t) if "\u4e00" <= a <= "\u9fff" and a not in ALLOW and _S2T.convert(a) != a]
    if bad:
        raise AssertionError(("簡體字", where, "".join(bad), t[:80]))
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("space", where, t[:80])
    return s


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe="「{k}」：{v}。", match=True, sep="——"):
        R = self
        keys = sorted({k for k, _ in rows})
        vals = sorted({v for _, v in rows})
        good = set(rows)

        def bad_pairs(n):
            out = set()
            for _ in range(80):
                k, v = R.R.choice(keys), R.R.choice(vals)
                if (k, v) not in good:
                    out.add((k, v))
                if len(out) >= n:
                    break
            return sorted(out)

        def mk():
            k, v = R.R.choice(rows)
            r = R.R.random()
            if match and r < 0.25 and len(rows) >= 4:
                if R.R.random() < 0.5:
                    w = bad_pairs(3)
                    if len(w) < 3 or len({a for a, _ in w} | {k}) < 4:
                        return None
                    return it("下面哪一組配對是正確的？", k + sep + v, [a + sep + c for a, c in w], fe.format(k=k, v=v))
                bk, bv = bad_pairs(1)[0]
                ok = [p for p in rows if p[0] != bk]
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("下面哪一組配對是錯誤的？", bk + sep + bv, [a + sep + c for a, c in w], "「%s」應該是：%s。" % (bk, right[0]))
            if back and r < 0.6:
                kk = {a for a, c in rows if c == v}
                w = [x for x in keys if x not in kk]
                return it(back.format(v=v), k, R.R.sample(w, 3), fe.format(k=k, v=v))
            same = {vv for kk, vv in rows if kk == k}
            w = [x for x in vals if x not in same]
            return it(fwd.format(k=k), v, R.R.sample(w, 3), fe.format(k=k, v=v))
        return mk

    def G(self, groups, pos="下面哪一個屬於「{g}」？", neg="下面哪一個不屬於「{g}」？"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "「%s」不屬於「%s」，屬於「%s」。" % (a, g, h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "「%s」屬於「%s」。" % (a, g))
        return mk

    def TF(self, true, false, topic):
        R = self
        if topic[:1].isascii():
            topic = " " + topic
        if topic[-1:].isascii():
            topic = topic + " "

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                return it(R.R.choice(["關於%s，下面哪一個說法是正確的？", "下面關於%s的說法，哪一個是對的？"]) % topic, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            return it(R.R.choice(["關於%s，下面哪一個說法是錯誤的？", "下面關於%s的說法，哪一個是錯的？"]) % topic, f, w, "「%s」是錯的。%s" % (f.rstrip("。"), c))
        return mk

    def B(self, rows):
        its = [it(*r) for r in rows]
        R = self

        def mk():
            return copy.deepcopy(R.R.choice(its))
        return mk

    def F(self, fn):
        R = self

        def mk():
            return fn(R.R)
        return mk


def esc(t):
    def q(h):
        return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))
    return "".join(q(p) if p.startswith("<span class='code'>") else q(p.replace("...", "…")) for p in CODE_RE.split(t))


def build(grade, u, sort):
    n, _ = GR[grade]
    U_ = Unit(330000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [tw_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = tw_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    title, short, kb, ks, std, what = (esc(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(title) <= 40 and len(kb) <= 40 and len(ks) <= 80, (u["slug"], len(title), len(kb), len(ks))
    dom = DOM[u["dom"]]
    stage = "第四學習階段（國中）" if n <= 9 else "第五學習階段（高中）"
    gname = GNAME[n]
    write_unit("tw", "informatics", grade, {
        "slug": u["slug"], "title": title, "seo_title": "%s｜%s資訊科技練習題（附答案）" % (short, gname), "short_title": short, "domain": dom,
        "standard_code": "十二年國教課綱 資訊科技 · %s · %s" % (stage, dom), "standard_url": STD_URL,
        "standard_text": std + "（十二年國民基本教育課程綱要 科技領域：資訊科技，%s，學習內容「%s」摘要）" % (stage, dom),
        "meta_desc": "%s資訊科技練習：%s——%s。線上 100 題附詳解，另有可列印的 A4 學習單與答案。" % (gname, short, what),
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
    import tw_inf
    tw_inf.main()
