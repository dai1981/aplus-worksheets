# -*- coding: utf-8 -*-
"""
中国 / 语文（义务教育语文课程标准（2022年版）。单元按统编版教材的知识点安排）。country `cn`、subject `yuwen`（name「语文」）、grade `grade-N`。
  UNITS: cn_yw1（一、二年级）・cn_yw3（三、四年级）・cn_yw5（五、六年级）・cn_yw7（七〜九年级）の UNITS(g)。
  U(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)
    dom: S 识字与写字 / R 阅读与鉴赏 / E 表达与交流 / T 梳理与探究
    sets = lambda K: std5(K, [3 つの部分], 正しい文, [(まちがい, 正しくは)], topic, mix=)
      部分は ("名", rows, fwd, back[, dict]) の表・("名", {组: [..]}[, pos, neg]) のグループ・("名", [(maker, n)])
    K は cn_sci.K（P・G・TF・B・F）。問題関数は cn_yw_gen（拼音・笔画・部首・音序…）
  python3 cn_yw.py 3 [slug|番号 …]   seed は 170000 + 100 × 学年 + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
import cn_sci
import cn_common
from cn_common import lesson, write_unit

UPDATED = "2026-12-14"
STAGE = cn_sci.STAGE
DOM = {"S": "识字与写字", "R": "阅读与鉴赏", "E": "表达与交流", "T": "梳理与探究"}
GZ = cn_common.GRADE_ZH


class K(cn_sci.K):
    def TF(self, true, false, topic):
        """正しい文 / まちがいの文。問い方を 4 つにして、少ない文でも 20 問作れるように"""
        R = self
        ok = ["关于%s，下面说法正确的是哪一个？", "下面关于%s的说法，哪一句是对的？", "关于%s，哪一句话说得对？", "读一读，关于%s哪一句是正确的？"]
        ng = ["关于%s，下面说法错误的是哪一个？", "下面关于%s的说法，哪一句是错的？", "关于%s，哪一句话说得不对？", "读一读，关于%s哪一句有错误？"]

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                return cn_sci.it(R.R.choice(ok) % topic, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            return cn_sci.it(R.R.choice(ng) % topic, f, R.R.sample(true, 3), "这句话是错误的。" + c)
        return mk

    def P(self, rows, fwd, back=None, **kw):
        """問題文に出ている語を選択肢に入れない（「黑」的反义词は？ に「黑」を出さない）"""
        base = cn_sci.K.P(self, rows, fwd, back, **kw)

        def mk():
            for _ in range(8):
                x = base()
                if x and not any("“%s”" % c in x["q"] for c in x["c"]):
                    return x
            return None
        return mk


def U(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, dom
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def std5(K_, parts, tft, tff, topic, mix=None):
    """3 つの部分 → 综合练习 → 判断正误"""
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b[0][0], 7), (c[0][0], 6)]
    out.append(("综合练习", mix))
    out.append(("说法对不对", [(K_.TF(tft, tff, topic), 20)]))
    return out


def nest(t):
    """入れ子の引用符：外側は“”、内側は‘’。"""
    if not isinstance(t, str) or "“" not in t:
        return t
    out, d = [], 0
    for ch in t:
        if ch == "“":
            out.append("“‘"[d % 2]); d += 1
        elif ch == "”":
            d = max(d - 1, 0); out.append("”’"[d % 2])
        else:
            out.append(ch)
    return "".join(out) if d == 0 else t


def _nest_sets(sets):
    for st in sets:
        for it in st["items"]:
            it["q"], it["e"] = nest(it["q"]), nest(it["e"])
            it["c"] = [nest(c) for c in it["c"]]
    return sets


def _end(t):
    t = t.strip()
    return t if t[-1:] in "。！？”" else t + "。"


def auto_faq(u):
    """常见错误と例题から FAQ を足す（单元の内容に沿った 2 問）"""
    out = []
    if u["mist"]:
        out.append(("学习“%s”时最容易出什么错？" % u["title"],
                    "；".join("%s——%s" % (w.rstrip("。"), r.rstrip("。")) for w, r in u["mist"][:2]) + "。"))
    if u["ex"]:
        q, st, a = u["ex"][0]
        out.append(("“%s”的题目怎么做？" % u["title"], _end(u["think"][0]) + "例如：%s答案是“%s”。" % (q, a.rstrip("。"))))
    return out


def build(g, u, sort):
    cn_sci.LATIN[0] = False          # 拼音を使うのでラテン文字を許す
    U_ = Unit(170000 + 100 * g + sort)
    sets = _nest_sets(U_.sets(u["sets"](K(U_.R))))
    body = lesson(u["think"], u["ex"], u["mist"])
    u = dict(u, faq=list(u["faq"]) + auto_faq(u))
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        cn_sci._ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 90) if g <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    gz = GZ[g]
    write_unit("cn", "yuwen", "grade-%d" % g, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s｜%s语文练习题（附答案）" % (u["title"], gz),
        "short_title": u["short"], "domain": DOM[u["dom"]], "standard_code": "%s · %s" % (STAGE[g], DOM[u["dom"]]),
        "standard_url": cn_common.STD_URL, "standard_text": u["std"] + "（义务教育语文课程标准学段要求摘要）",
        "meta_desc": nest("%s语文“%s”练习题：%s，100题在线练习，附可打印答案和讲解。" % (gz, u["title"], u["what"])),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def module_of(g):
    return {1: "cn_yw1", 2: "cn_yw1", 3: "cn_yw3", 4: "cn_yw3", 5: "cn_yw5", 6: "cn_yw5"}.get(g, "cn_yw7")


def main():
    g = int(sys.argv[1])
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(module_of(g)).UNITS(g)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        try:
            build(g, u, i + 1)
        except AssertionError:
            print("FAILED", g, u["slug"])
            raise
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    import cn_yw
    cn_yw.main()
