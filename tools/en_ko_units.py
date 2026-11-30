# -*- coding: utf-8 -*-
"""
대한민국 / 영어. country `kr`, subject `english`（name「영어」）, grade `grade-3`〜`grade-12`（초등 3학년〜고등학교 3학년）.
  単元: en_ko_<grade>.py の UNITS（U のリスト、並び順が sort）。grade の「-」は「_」に（en_ko_grade_3.py）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G 언어 형식 / W 어휘 / L 읽기 / K 의사소통
    sets: lambda E, V, X: [(titolo, [(maker, numero)]) × 5]  oppure  ref("klasse-5", "have-got", [5 titoli])
          （ref は Deutschland の単元のセットの作り方を使い、題だけ韓国語にする。問題は韓国語のパックで作る）
  python3 en_run.py kr grade-7 [番号|slug …]     seed は 128000 + 100 × 学年 + 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from kr_common import lesson
import en_core
import en_vocab
import en_read
import en_ko
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["grade-%d" % i for i in range(3, 13)]
N = {g: int(g.split("-")[1]) for g in GRADES}
STD_URL = "https://www.ncic.re.kr/"
LAB = {"grade-3": "초등 3학년", "grade-4": "초등 4학년", "grade-5": "초등 5학년", "grade-6": "초등 6학년", "grade-7": "중학교 1학년", "grade-8": "중학교 2학년",
       "grade-9": "중학교 3학년", "grade-10": "고등학교 1학년", "grade-11": "고등학교 2학년", "grade-12": "고등학교 3학년"}
DOM = {"G": "언어 형식", "W": "어휘", "L": "읽기", "K": "의사소통"}
STAGE = {3: "초등학교 3~4학년군", 4: "초등학교 3~4학년군", 5: "초등학교 5~6학년군", 6: "초등학교 5~6학년군",
         7: "중학교 1~3학년군", 8: "중학교 1~3학년군", 9: "중학교 1~3학년군", 10: "공통영어1·2", 11: "영어Ⅰ·영어Ⅱ", 12: "영어 독해와 작문"}
SRC = " (2022 개정 영어과 교육과정, %s 성취기준 요약)"
# 영어 문장 속 독일의 지명을 한국으로
SWAP = [("in Germany", "in Korea"), ("from Germany", "from Korea"), ("I lived in Bonn", "I lived in Busan")]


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
        seed = 128000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_ko.P)
        V = en_vocab.Vocab(R, en_ko.P)
        X = en_read.Read(R, en_ko.P)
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
        write_unit("kr", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s | %s 영어 학습지 (정답 포함)" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "2022 개정 영어과 교육과정 · %s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
