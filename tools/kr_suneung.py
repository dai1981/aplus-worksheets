# -*- coding: utf-8 -*-
"""
대학수학능력시험（수능）- country `kr`, subject `suneung`（name「수능」）, grades = 영역:
`korean`（국어）, `math`（수학）, `english`（영어）, `integrated-science`（통합과학）.
2028학년도 수능부터 2022 개정 교육과정에 따라 국어·수학·영어는 선택과목 없이 공통（수학은 대수·미적분Ⅰ·확률과 통계）,
탐구는 통합사회·통합과학으로 바뀐다. 한국사·통합사회는 아직 없음.
One unit = one group of topics with 1000 questions (50 sets x 20, easy -> exam level).
Questions come from this site's KR units (kr_h3..h5, kr_s10, kr_k4/k7, en_ko_grade_10..12); each source unit's
five sets run from easy to hard, so the level of the exam set picks mostly from the matching source set (in_exam.EGen).
Runner:  python3 kr_suneung.py math [slug|number ...] [--dry]      seed: 890000 + 10000 x 영역 + sort
Units are in kr_suneung_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import kr_common

UPDATED = "2026-12-15"
URL = "https://www.suneung.re.kr/"
AREA = {"korean": (1, "국어"), "math": (2, "수학"), "english": (3, "영어"), "integrated-science": (4, "통합과학")}
in_exam.NAMES = re.compile(r"(%s)" % "|".join(sorted(set(kr_common.GIRLS + kr_common.BOYS) - {"하나"}, key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


# ------------------------------------------------------------------ 수학: kr_h3 (대수), kr_h4 (미적분Ⅰ), kr_h5 (확률과 통계)
_MAT = {}


def mat_source(modname, key):
    k = (modname, key)
    if k in _MAT:
        return _MAT[k]
    m = importlib.import_module(modname)
    got = {}

    def fake(G, slug, sort, code, std, title, short, meta, kb, ks, think, ex_, mist, faq, spec, seed, **kw):
        got.update(slug=slug, code=code, std=std, title=title, think=think, ex=ex_, mist=mist, faq=faq, spec=spec)
    m.unit = fake
    m.build(key)
    got["mod"] = m
    _MAT[k] = got
    return got


def mat_makers(modname, key):
    s = mat_source(modname, key)
    m = s["mod"]
    out = []
    for i, (t, parts) in enumerate(s["spec"][:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                m.R = R
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = kr_common.tidy(it["q"]), kr_common.tidy(it["e"])
                it["c"] = [kr_common.tidy(c) for c in it["c"]]
                if len({plain(c) for c in it["c"]}) < 4:
                    return None
                return it
            out.append((level_w(i, n), fn))
    return out


# ------------------------------------------------------------------ 과학: kr_sci (kr_s10 …)
def sci_source(grade, slug):
    import kr_sci
    for u in kr_sci.units(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def sci_makers(grade, slug, G):
    import kr_sci
    u = sci_source(grade, slug)
    spec = u["sets"](kr_sci.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                fx = lambda s: kr_sci.pct(kr_sci.fix_josa(kr_common.tidy(s)))
                it["q"], it["e"] = fx(it["q"]), fx(it["e"])
                it["c"] = [fx(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    kr_sci.ok_text(t_, slug, False)
                if len({plain(c) for c in it["c"]}) < 4:
                    return None
                return it
            out.append((level_w(i, n), fn))
    return out


def sci_texts(grade, slug):
    import kr_sci
    u = dict(sci_source(grade, slug))
    p = kr_sci.pct
    body = kr_common.lesson([p(t) for t in u["think"]], [(p(q), [p(x) for x in st], p(a)) for q, st, a in u["ex"]], [(p(a), p(b)) for a, b in u["mist"]])
    return body, [(p(a), p(b)) for a, b in u["faq"]]


# ------------------------------------------------------------------ 국어: kr_kor (kr_k4, kr_k7)
def kor_source(grade, slug):
    import kr_kor
    mod = importlib.import_module(kr_kor.GR[grade][2])
    for u in mod.UNITS(grade):
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def kor_makers(grade, slug, G):
    import kr_kor
    u = kor_source(grade, slug)
    spec = u["sets"](kr_kor.K(G.R))
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = kr_kor.fix(it["q"]), kr_kor.fix(it["e"])
                it["c"] = [kr_kor.fix(c) for c in it["c"]]
                if len(set(it["c"])) < 4:
                    return None
                for t_ in [it["q"], it["e"]] + it["c"]:
                    kr_kor.ok_text(t_, slug)
                return it
            out.append((level_w(i, n), fn))
    return out


def kor_texts(grade, slug):
    import kr_kor
    u = kor_source(grade, slug)
    f = kr_kor.fix
    body = kr_common.lesson([f(t) for t in u["think"]], [(f(q), [f(x) for x in st], f(a)) for q, st, a in u["ex"]], [(f(a), f(b)) for a, b in u["mist"]])
    return body, [(f(q), f(a)) for q, a in u["faq"]]


# ------------------------------------------------------------------ 영어: en_ko_grade_10..12
def eng_source(grade, slug):
    mod = importlib.import_module("en_ko_" + grade.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((grade, slug))


def eng_makers(grade, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_ko
    import en_ko_units
    u = eng_source(grade, slug)
    E, V, X = en_core.En(G.R, en_ko.P), en_vocab.Vocab(G.R, en_ko.P), en_read.Read(G.R, en_ko.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_ko_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_ko_units._swap(dict(it))
                if len({plain(c) for c in it["c"]}) < 4:
                    return None
                return it
            out.append((level_w(i, n), fn))
    return out


def eng_texts(grade, slug):
    u = eng_source(grade, slug)
    return kr_common.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ units
def makers_of(area, src, G):
    out = []
    for s in src:
        if s[0] == "own":
            import kr_suneung_own
            out += kr_suneung_own.OWN[s[1]]
            continue
        if area == "math":
            out += mat_makers(*s)
        elif area == "integrated-science":
            out += sci_makers(s[0], s[1], G)
        elif area == "korean":
            out += kor_makers(s[0], s[1], G)
        else:
            out += eng_makers(s[0], s[1], G)
    return out


def texts_of(area, src):
    body, faq = None, []
    for s in src:
        if s[0] == "own":
            continue
        if area == "math":
            m = mat_source(*s)
            b, f = kr_common.lesson(m["think"], m["ex"], m["mist"]), m["faq"]
        elif area == "integrated-science":
            b, f = sci_texts(*s)
        elif area == "korean":
            b, f = kor_texts(*s)
        else:
            b, f = eng_texts(*s)
        body = body or b
        faq += f
    return body, faq


BAD = []
LEAK = re.compile(r"(초등|중학교 [1-3]학년|[1-3]학년|이 학년|학습지)")


PAIR = re.compile(r"^다음 중 짝 지은 것이")


def capped(makers, cap):
    """「짝 지은 것이 옳은/옳지 않은 것은?」 are easy to make from every table; keep them to `cap` per unit"""
    used = [0]

    def wrap(f):
        def g(R, lv):
            it = f(R, lv)
            if it and PAIR.search(plain(it["q"])):
                if used[0] >= cap:
                    return None
                used[0] += 1
            return it
        return g
    return [(w, wrap(f)) for w, f in makers]


def make_sets(area, src, seed):
    for cap in (150, 220, 300, 400, 10 ** 6):
        G = EGen(seed, 0)
        try:
            out = G, G.sets(capped(makers_of(area, src, G), cap))
            print("  pair cap", cap, flush=True)
            return out
        except AssertionError:
            continue
    raise AssertionError("not enough questions")


def build(area, u, sort, dry):
    n, aname = AREA[area]
    G, sets = make_sets(area, u["src"], 890000 + 10000 * n + sort)
    balance(sets, G.R)
    body, faq = texts_of(area, u["src"])
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    title = u["title"]
    for k in (title, u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(title) <= 40 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    unit = {"slug": u["slug"], "title": "수능 %s: %s" % (aname, title),
            "seo_title": "수능 %s %s | 1000문제 (정답·해설 포함)" % (aname, title), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "대학수학능력시험 · %s · %s" % (aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (2028학년도 수능부터 적용되는 2022 개정 교육과정의 %s 출제 범위에 맞춘 연습 문제)" % aname,
            "meta_desc": "수능 %s ‘%s’ 문제: %s. 기초부터 수능 수준까지 1000문제를 20문제씩 50세트로, 정답과 해설과 함께." % (aname, title, u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if not dry:
        write_unit("kr", "suneung", area, unit)


if __name__ == "__main__":
    import kr_suneung_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    area, want = args[0], args[1:]
    for i, u in enumerate(kr_suneung_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
