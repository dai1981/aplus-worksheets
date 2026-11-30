# -*- coding: utf-8 -*-
"""
臺灣 / 英語. country `tw`, subject `english`（name「英語」）, grade `grade-3`〜`grade-12`（國小三年級〜高中三年級）.
  単元: en_tw_grade_N.py の UNITS（en_cn_grade_N.py を OpenCC s2twp と臺灣の語に直したもの。U・ref は en_cn_units と同じ）
    dom: G 語言知識（文法與句構） / W 語言知識（字詞） / L 閱讀理解 / K 溝通功能
  python3 en_run.py tw grade-7 [番号|slug …]     seed は 129000 + 100 × 学年 + 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
import cn_common


def lesson(think, examples, mist):
    """body_html：怎麼想 → 例題 → 常見錯誤（cn_common.lesson の見出しを繁體字に）"""
    h = cn_common.lesson(think, examples, mist)
    for a, b in (("<h2>怎么想</h2>", "<h2>怎麼想</h2>"), (">例题<", ">例題<"), ("<h2>常见错误</h2>", "<h2>常見錯誤</h2>"), ("常见错误", "常見錯誤"), ("正确的想法", "正確的想法")):
        h = h.replace(a, b)
    return h
import en_core
import en_vocab
import en_read
import en_tw
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["grade-%d" % i for i in range(3, 13)]
N = {g: int(g.split("-")[1]) for g in GRADES}
LAB = {"grade-3": "國小三年級", "grade-4": "國小四年級", "grade-5": "國小五年級", "grade-6": "國小六年級", "grade-7": "國中七年級", "grade-8": "國中八年級",
       "grade-9": "國中九年級", "grade-10": "高中一年級", "grade-11": "高中二年級", "grade-12": "高中三年級"}
DOM = {"G": "語言知識（文法與句構）", "W": "語言知識（字詞）", "L": "閱讀理解", "K": "溝通功能"}
STAGE = {3: "第二學習階段（國小3～4年級）", 4: "第二學習階段（國小3～4年級）", 5: "第三學習階段（國小5～6年級）", 6: "第三學習階段（國小5～6年級）",
         7: "第四學習階段（國中）", 8: "第四學習階段（國中）", 9: "第四學習階段（國中）",
         10: "第五學習階段（高中）· 部定必修", 11: "第五學習階段（高中）· 部定必修／加深加廣選修", 12: "第五學習階段（高中）· 加深加廣選修"}
STD_URL = "https://www.naer.edu.tw/upload/1/16/doc/812/(發布版)國民中小學暨普通型高級中等學校-語文領域-英語文課程綱要.pdf"
SRC = "（摘要；十二年國民基本教育課程綱要 語文領域—英語文，%s）"
# 英語句子中德國的地名改為臺灣的
SWAP = [("in Germany", "in Taiwan"), ("from Germany", "from Taiwan"), ("I lived in Bonn", "I lived in Tainan")]


class U:
    def __init__(self, slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets):
        self.__dict__.update(locals())
        del self.__dict__["self"]


def ref(klasse, slug, titles):
    return ("ref", klasse, slug, titles)


def plain(t):
    assert not re.search(r"<[a-zA-Z/]", t), t
    assert "<" not in t, t
    return t


def _de_sets(klasse, slug):
    mod = importlib.import_module("en_de_k%d" % int(klasse.split("-")[1]))
    for u in mod.UNITS:
        if u.slug == slug:
            return u.sets
    raise KeyError((klasse, slug))


def _swap(it):
    for k in ("q", "e"):
        for a, b in SWAP:
            it[k] = it[k].replace(a, b)
        for a in ("：", "？", "。"):
            it[k] = it[k].replace(a + " ", a)
    out = []
    for c in it["c"]:
        for a, b in SWAP:
            c = c.replace(a, b)
        out.append(c)
    it["c"] = out
    return it


def build(grade, units, only=None):
    n = N[grade]
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 129000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_tw.P)
        V = en_vocab.Vocab(R, en_tw.P)
        X = en_read.Read(R, en_tw.P)
        if isinstance(u.sets, tuple):
            _, kl, sl, titles = u.sets
            spec = _de_sets(kl, sl)(E, V, X)
            assert len(titles) == 5, u.slug
            spec = [(t, mk) for t, (_, mk) in zip(titles, spec)]
        else:
            spec = u.sets(E, V, X)
        assert len(spec) == 5, u.slug
        sets = []
        for title, makers in spec:
            try:
                its = un.take(makers, 20)
            except AssertionError as e:
                raise AssertionError("%s / %s: %s" % (u.slug, title, e))
            sets.append({"title": title, "items": [_swap(x) for x in its]})
        balance(sets, R)
        body = lesson(u.think, u.ex, u.mist)
        assert len(u.title) <= 60 and len(u.kb) <= 60 and len(u.ks) <= 150, (u.slug, len(u.title), len(u.kb), len(u.ks))
        write_unit("tw", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s｜%s英語練習題（附答案）" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "十二年國教課綱 英語文 · %s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
