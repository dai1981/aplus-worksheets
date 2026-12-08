# -*- coding: utf-8 -*-
"""
대한민국 / 정보。country `kr`、subject `informatics`（name「정보」）。
  grade-5・grade-6：초등학교 실과（2022 개정）의 ‘디지털 사회와 인공지능’ 영역（SW·AI 교육）
  grade-7〜grade-9：중학교 정보（2022 개정 정보과 교육과정、학교에서 보통 1~2개 학년에 배우는 내용을 3개 학년으로 나눔）
  high-school：고등학교 정보（[12정01]〜[12정05]）
  영역: CS 컴퓨팅 시스템／DA 데이터／AL 알고리즘과 프로그래밍／AI 인공지능／DC 디지털 문화
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [단계], 답)], mist[(실수, 바르게)], faq[], sets=lambda K: [(세트 이름, [(maker, n)])] × 5)
  K は kr_sci.K（P・G・TF・B・F）、問題は kr_inf_gen。単元は kr_i5（5·6학년）・kr_i7（중학교）・kr_ih（고등학교）の UNITS(grade)
  python3 kr_inf.py grade-7 [slug|番号]   seed は 240000 + 1000 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import kr_common
import kr_sci
from kr_sci import K

UPDATED = "2026-12-07"
GR = {"grade-5": (5, "초등 5학년", "kr_i5"), "grade-6": (6, "초등 6학년", "kr_i5"),
      "grade-7": (7, "중학교 1학년", "kr_i7"), "grade-8": (8, "중학교 2학년", "kr_i7"), "grade-9": (9, "중학교 3학년", "kr_i7"),
      "high-school": (10, "고등학교", "kr_ih"), "ai-basics": (11, "인공지능 기초", "kr_ihx"), "data-science": (12, "데이터 과학", "kr_ihx")}
DOM = {"CS": "컴퓨팅 시스템", "DA": "데이터", "AL": "알고리즘과 프로그래밍", "AI": "인공지능", "DC": "디지털 문화"}
STD_URL = "https://www.ncic.re.kr/"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>|<table.*?</table>)", re.S)
HAN = kr_sci.HAN


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def fix(t):
    """코드·표 밖에서만 조사·공백을 다듬는다"""
    return "".join(p if CODE_RE.fullmatch(p) else kr_sci.pct(kr_sci.fix_josa(kr_common.tidy(p))) for p in CODE_RE.split(t))


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", CODE_RE.sub(" x ", s))
    assert not HAN.search(t), ("漢字・かな", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("空白", where, t[:80])
    return s


def build(grade, u, sort):
    n, gname, _ = GR[grade]
    U_ = Unit(240000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = fix(x["q"]), fix(x["e"])
            x["c"] = [fix(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    body = kr_common.lesson([fix(t) for t in u["think"]], [(fix(q), [fix(x) for x in st], fix(a)) for q, st, a in u["ex"]], [(fix(a), fix(b)) for a, b in u["mist"]])
    faq = [(fix(q), fix(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 40 and len(u["kb"]) <= 40 and len(u["ks"]) <= 90, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    if n <= 6:
        code, band, subj = "초등학교 실과 · 디지털 사회와 인공지능 · %s" % dom, "초등학교 5~6학년군 실과", "실과(정보)"
    elif n <= 9:
        code, band, subj = "중학교 정보 · %s" % dom, "중학교 정보", "정보"
    elif n == 10:
        code, band, subj = "고등학교 정보 · %s" % dom, "고등학교 정보", "정보"
    else:
        code, band, subj = "고등학교 %s · %s" % (gname, dom), "고등학교 %s" % gname, gname
    seo = ("%s | %s 정보 학습지 (정답 포함)" % (u["title"], gname)) if n <= 10 else ("%s | 고등학교 %s 학습지 (정답 포함)" % (u["title"], gname))
    write_unit("kr", "informatics", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo, "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL, "standard_text": u["std"] + (" (2022 개정 %s 교육과정 성취기준 요약, %s 영역)" % ("실과" if n <= 6 else "정보과", dom) if n <= 10 else " (2022 개정 정보과 교육과정 ‘%s’ 성취기준 요약, %s 영역)" % (gname, dom)),
        "meta_desc": "%s %s ‘%s’ 학습지: %s. 100문제 온라인 연습과 정답·해설이 있는 인쇄용 학습지." % (gname, subj, u["title"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body, "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(importlib.import_module(GR[grade][2]).UNITS(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import kr_inf
    kr_inf.main()
