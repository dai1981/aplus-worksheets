# -*- coding: utf-8 -*-
"""
日本 / 英語（アプリ用）。country `jp`, subject `english`（name「英語」）,
grade `grade-3`〜`grade-9`（小学3年生〜中学3年生）と `high-school-1`〜`high-school-3`（高校1〜3年生）.
  単元: en_ja_<grade>.py の UNITS（U のリスト、並び順が sort）。grade の「-」は「_」に（en_ja_grade_3.py, en_ja_high_school_1.py）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G 文法 / W 語彙 / L 読むこと / K 話すこと・書くこと
    sets: lambda E, V, X: [(題, [(maker, 数)]) × 5]  または  ref("klasse-5", "have-got", [5つの題])
          （ref は Deutschland の単元のセットの作り方を使い、題だけ日本語にする。問題は日本語のパックで作る）
  python3 en_run.py jp grade-7 [番号|slug …]     seed は 147000 + 100 × n + 番号（n は grade-N が N、high-school-K が 9 + K）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from kr_common import table
import en_core
import en_vocab
import en_read
import en_ja
from en_de_units import bank  # noqa: F401

UPDATED = "2026-12-02"
GRADES = ["grade-%d" % i for i in range(3, 10)] + ["high-school-%d" % i for i in range(1, 4)]
N = {g: (int(g.split("-")[1]) if g.startswith("grade-") else 9 + int(g.split("-")[2])) for g in GRADES}
STD_URL = "https://www.mext.go.jp/a_menu/shotou/new-cs/1384661.htm"
LAB = {"grade-3": "小学3年生", "grade-4": "小学4年生", "grade-5": "小学5年生", "grade-6": "小学6年生", "grade-7": "中学1年生", "grade-8": "中学2年生",
       "grade-9": "中学3年生", "high-school-1": "高校1年生", "high-school-2": "高校2年生", "high-school-3": "高校3年生"}
DOM = {"G": "文法", "W": "語彙", "L": "読むこと", "K": "話すこと・書くこと"}
STAGE = {3: "小学校学習指導要領 外国語活動（第3・4学年）", 4: "小学校学習指導要領 外国語活動（第3・4学年）",
         5: "小学校学習指導要領 外国語（第5・6学年）", 6: "小学校学習指導要領 外国語（第5・6学年）",
         7: "中学校学習指導要領 外国語（英語）", 8: "中学校学習指導要領 外国語（英語）", 9: "中学校学習指導要領 外国語（英語）",
         10: "高等学校学習指導要領 外国語（英語コミュニケーションI・論理・表現I）",
         11: "高等学校学習指導要領 外国語（英語コミュニケーションII・論理・表現II）",
         12: "高等学校学習指導要領 外国語（英語コミュニケーションIII・論理・表現III）"}
SRC = "（%sの内容の要約）"
# 英文の中のドイツの地名を日本に
SWAP = [("in Germany", "in Japan"), ("from Germany", "from Japan"), ("I lived in Bonn", "I lived in Osaka")]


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


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>例題</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>答え：%s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist):
    """body_html：考え方 → 例題 → よくあるまちがい（短い文で）"""
    h = "<h2>考え方</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(example(*e) for e in examples)
    h += "<h2>よくあるまちがい</h2>" + table(["まちがい", "正しくは"], mist)
    return h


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
        seed = 147000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_ja.P)
        V = en_vocab.Vocab(R, en_ja.P)
        X = en_read.Read(R, en_ja.P)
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
        write_unit("jp", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s｜%sの英語プリント（答えつき）" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "%s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
