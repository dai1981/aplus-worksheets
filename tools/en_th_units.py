# -*- coding: utf-8 -*-
"""
ประเทศไทย / ภาษาอังกฤษ. country `th`, subject `english`（name「ภาษาอังกฤษ」）, grade `prathom-3`〜`prathom-6`・`matthayom-1`〜`matthayom-6`.
  単元: en_th_<grade>.py の UNITS（U・ref は en_cn_units と同じ形。slug と ref は中国の英語と同じ：ป.3 = grade-3 … ม.6 = grade-12）
    dom: G ไวยากรณ์ / W คำศัพท์ / L การอ่าน / K การสื่อสารและการเขียน
  python3 en_run.py th matthayom-1 [番号|slug …]     seed は 132000 + 100 × 学年（ป.N = N、ม.N = 6 + N）+ 番号
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from th_common import lesson
import en_core
import en_vocab
import en_read
import en_th
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
GRADES = ["prathom-%d" % i for i in range(3, 7)] + ["matthayom-%d" % i for i in range(1, 7)]
N = {g: (int(g.split("-")[1]) + (6 if g.startswith("matthayom") else 0)) for g in GRADES}
LAB = {g: ("ป.%s" if g.startswith("prathom") else "ม.%s") % g.split("-")[1] for g in GRADES}
DOM = {"G": "ไวยากรณ์", "W": "คำศัพท์", "L": "การอ่าน", "K": "การสื่อสารและการเขียน"}
STAGE = {n: ("ช่วงชั้น ป.1–3" if n <= 3 else "ช่วงชั้น ป.4–6" if n <= 6 else "ช่วงชั้น ม.1–3" if n <= 9 else "ช่วงชั้น ม.4–6") for n in range(3, 13)}
SRC = " (สรุป; หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560 กลุ่มสาระการเรียนรู้ภาษาต่างประเทศ, %s)"
STD_URL = "https://academic.obec.go.th/"
# ประโยคภาษาอังกฤษ: สถานที่ในเยอรมนีเปลี่ยนเป็นประเทศไทย
SWAP = [("in Germany", "in Thailand"), ("from Germany", "from Thailand"), ("I lived in Bonn", "I lived in Chiang Mai")]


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
        seed = 132000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_th.P)
        V = en_vocab.Vocab(R, en_th.P)
        X = en_read.Read(R, en_th.P)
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
        write_unit("th", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s ภาษาอังกฤษ %s – แบบฝึกหัดพร้อมเฉลย" % (u.short, LAB[grade])),
            "short_title": plain(u.short), "domain": DOM[u.dom],
            "standard_code": "หลักสูตรแกนกลางฯ ภาษาต่างประเทศ (ภาษาอังกฤษ) · %s · %s" % (STAGE[n], DOM[u.dom]),
            "standard_url": STD_URL,
            "standard_text": u.std + SRC % STAGE[n],
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
