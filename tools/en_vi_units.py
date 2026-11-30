# -*- coding: utf-8 -*-
"""
Việt Nam / Tiếng Anh. country `vn`, subject `english`（name「Tiếng Anh」）, grade `lop-3`〜`lop-12`.
  単元: en_vi_lop_N.py の UNITS（U・ref は en_cn_units と同じ形。slug と ref は中国の英語と同じ）
    dom: G Ngữ pháp / W Từ vựng / L Đọc hiểu / K Giao tiếp và viết
  python3 en_run.py vn lop-7 [番号|slug …]     seed は 131000 + 100 × 学年 + 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from vn_common import lesson, STD_URL
import en_core
import en_vocab
import en_read
import en_vi
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["lop-%d" % i for i in range(3, 13)]
N = {g: int(g.split("-")[1]) for g in GRADES}
LAB = {g: "lớp %d" % N[g] for g in GRADES}
DOM = {"G": "Ngữ pháp", "W": "Từ vựng", "L": "Đọc hiểu", "K": "Giao tiếp và viết"}
STAGE = {n: ("Tiểu học (bậc 1)" if n <= 5 else "Trung học cơ sở (bậc 2)" if n <= 9 else "Trung học phổ thông (bậc 3)") for n in range(3, 13)}
SRC = " (tóm tắt; Chương trình môn Tiếng Anh, Chương trình GDPT 2018, %s)"
# Câu tiếng Anh: địa danh của Đức đổi thành Việt Nam
SWAP = [("in Germany", "in Vietnam"), ("from Germany", "from Vietnam"), ("I lived in Bonn", "I lived in Da Nang")]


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
        seed = 131000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_vi.P)
        V = en_vocab.Vocab(R, en_vi.P)
        X = en_read.Read(R, en_vi.P)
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
        write_unit("vn", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Tiếng Anh %s: phiếu bài tập có đáp án" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "Chương trình môn Tiếng Anh (GDPT 2018) · %s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
