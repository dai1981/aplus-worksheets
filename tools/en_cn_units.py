# -*- coding: utf-8 -*-
"""
中国 / 英语. country `cn`, subject `english`（name「英语」）, grade `grade-3`〜`grade-12`（三年级〜高三）.
  単元: en_cn_<grade>.py の UNITS（U のリスト、並び順が sort）。grade の「-」は「_」に（en_cn_grade_3.py）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G 语法 / W 词汇 / L 阅读理解 / K 交际与表达
    sets: lambda E, V, X: [(titolo, [(maker, numero)]) × 5]  oppure  ref("klasse-5", "have-got", [5 titoli])
          （ref は Deutschland の単元のセットの作り方を使い、題だけ中国語にする。問題は中国語のパックで作る）
  python3 en_run.py cn grade-7 [番号|slug …]     seed は 127000 + 100 × 学年 + 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from cn_common import lesson, STD_URL, STD_URL_HS
import en_core
import en_vocab
import en_read
import en_cn
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["grade-%d" % i for i in range(3, 13)]
N = {g: int(g.split("-")[1]) for g in GRADES}
LAB = {"grade-3": "三年级", "grade-4": "四年级", "grade-5": "五年级", "grade-6": "六年级", "grade-7": "七年级", "grade-8": "八年级",
       "grade-9": "九年级", "grade-10": "高一", "grade-11": "高二", "grade-12": "高三"}
DOM = {"G": "语法知识", "W": "词汇知识", "L": "阅读理解", "K": "交际与表达"}
STAGE = {3: "一级（3～4年级）", 4: "一级（3～4年级）", 5: "二级（5～6年级）", 6: "二级（5～6年级）", 7: "三级（7～9年级）", 8: "三级（7～9年级）", 9: "三级（7～9年级）"}
SRC_JH = "（摘要；义务教育英语课程标准（2022年版），%s）"
SRC_HS = "（摘要；普通高中英语课程标准（2017年版2020年修订），%s）"
HS_PART = {10: "必修课程", 11: "选择性必修课程", 12: "选择性必修课程"}
# 英语句子中德国的地名改为中国的
SWAP = [("in Germany", "in China"), ("from Germany", "from China"), ("I lived in Bonn", "I lived in Hangzhou")]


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
    hs = n >= 10
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 127000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_cn.P)
        V = en_vocab.Vocab(R, en_cn.P)
        X = en_read.Read(R, en_cn.P)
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
        write_unit("cn", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s｜%s英语练习题（附答案）" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": ("普通高中英语课程标准 · %s · %s" % (HS_PART[n], DOM[u.dom])) if hs else ("义务教育英语课程标准 · %s · %s" % (STAGE[n], DOM[u.dom])),
            "standard_url": STD_URL_HS if hs else STD_URL,
            "standard_text": u.std + (SRC_HS % HS_PART[n] if hs else SRC_JH % STAGE[n]),
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
