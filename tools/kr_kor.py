# -*- coding: utf-8 -*-
"""
대한민국 / 국어（2022 개정 국어과 교육과정）。country `kr`、subject `korean`（name「국어」）、grade `grade-1`〜`grade-9`。
  영역: L 듣기·말하기／R 읽기／W 쓰기／G 문법／T 문학／M 매체
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [단계], 답)], mist[(실수, 바르게)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 つの部分], 正しい文[], [(まちがい, 正しくは)], topic, mix=)
    部分は ("이름", rows, fwd, back[, dict]) の表・("이름", {그룹: [...]}[, pos, neg]) のグループ・("이름", [(maker, n)])
  単元は kr_k1（1~3학년）・kr_k4（4~6학년）・kr_k7（중학교）の UNITS(grade)。問題関数は kr_kor_gen
  python3 kr_kor.py grade-3 [slug|番号]   seed は 260000 + 1000 × 学年 + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import kr_common
import kr_sci
from kr_sci import it

UPDATED = "2026-12-14"
GR = {"grade-%d" % n: (n, ("초등 %d학년" % n) if n <= 6 else ("중학교 %d학년" % (n - 6)), "kr_k%d" % (1 if n <= 3 else 4 if n <= 6 else 7)) for n in range(1, 10)}
BAND = {1: "초등학교 1~2학년군", 2: "초등학교 1~2학년군", 3: "초등학교 3~4학년군", 4: "초등학교 3~4학년군", 5: "초등학교 5~6학년군", 6: "초등학교 5~6학년군",
        7: "중학교 1~3학년군", 8: "중학교 1~3학년군", 9: "중학교 1~3학년군"}
DOM = {"L": "듣기·말하기", "R": "읽기", "W": "쓰기", "G": "문법", "T": "문학", "M": "매체"}
STD_URL = "https://www.ncic.re.kr/"


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


class K(kr_sci.K):
    def P(self, rows, fwd, back=None, **kw):
        """問題文の ‘…’ に出ている語を選択肢に入れない"""
        base = kr_sci.K.P(self, rows, fwd, back, **kw)

        def mk():
            for _ in range(8):
                x = base()
                if x and not any("‘%s’" % c in x["q"] for c in x["c"]):
                    return x
            return None
        return mk

    def TF(self, true, false, topic):
        """正しい文／まちがいの文。問い方を 4 つずつにして少ない文でも 20 問"""
        R = self
        true = [kr_sci.polite(x) for x in true]
        false = [(kr_sci.polite(a), b) for a, b in false]
        ok = ["%s에 대한 설명으로 옳은 것은?", "다음 중 %s에 대해 바르게 말한 것은?", "%s에 대해 알맞게 설명한 것은?", "다음 중 %s에 대한 설명으로 맞는 것은?"]
        ng = ["%s에 대한 설명으로 옳지 않은 것은?", "다음 중 %s에 대해 잘못 말한 것은?", "%s에 대해 알맞지 않게 설명한 것은?", "다음 중 %s에 대한 설명으로 틀린 것은?"]

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                return it(R.R.choice(ok) % topic, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            return it(R.R.choice(ng) % topic, f, R.R.sample(true, 3), "‘%s’는 틀린 설명입니다. %s" % (f.rstrip("."), c))
        return mk


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def S5(K_, parts, tft, tff, topic, mix=None):
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b[0][0], 7), (c[0][0], 6)]
    out.append(("종합 연습", mix))
    out.append(("바르게 알기", [(K_.TF(tft, tff, topic), 20)]))
    return out


JJ = re.compile(r"‘([^‘’]*?)([ㄱ-ㅣ])’(으로|로|은|는|이|가|을|를|과|와)(?![가-힣])")
JP = {"은": ("은", "는"), "는": ("은", "는"), "이": ("이", "가"), "가": ("이", "가"), "을": ("을", "를"), "를": ("을", "를"), "과": ("과", "와"), "와": ("과", "와"),
      "으로": ("으로", "로"), "로": ("으로", "로")}


def _jj(m):
    p, c, j = m.group(1), m.group(2), m.group(3)
    if c in "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ":
        return "‘%s%s’%s" % (p, c, JP[j][1])
    if c == "ㄹ" and j in ("으로", "로"):
        return "‘%sㄹ’로" % p
    return "‘%s%s’%s" % (p, c, JP[j][0])


def fix(t):
    """자모（ㄱ=기역…）の後の助詞は読みの받침に合わせる"""
    t = JJ.sub(_jj, kr_sci.pct(kr_sci.fix_josa(kr_common.tidy(t))))
    return re.sub(r"([가-힣])\.: ", r"\1: ", t)


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s)
    assert not kr_sci.HAN.search(t), ("漢字・かな", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("空白", where, t[:80])
    return s


def auto_faq(u):
    """자주 하는 실수와 예제로 FAQ 2개를 더한다"""
    out = []
    if u["mist"]:
        out.append(("‘%s’에서 자주 하는 실수는 무엇인가요?" % u["title"],
                    " ".join("%s: %s" % (w.rstrip("."), r if r.endswith(".") else r + ".") for w, r in u["mist"][:2])))
    if u["ex"]:
        q, st, a = u["ex"][0]
        t = u["think"][0]
        out.append(("‘%s’ 문제는 어떻게 풀면 되나요?" % u["title"], "%s 예: %s → 답: %s" % (t if t.endswith(".") else t + ".", q, a)))
    return out


def build(grade, u, sort):
    n, gname, _ = GR[grade]
    U_ = Unit(260000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = fix(x["q"]), fix(x["e"])
            x["c"] = [fix(c) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    body = kr_common.lesson([fix(t) for t in u["think"]], [(fix(q), [fix(x) for x in st], fix(a)) for q, st, a in u["ex"]], [(fix(a), fix(b)) for a, b in u["mist"]])
    faq = [(fix(q), fix(a)) for q, a in list(u["faq"]) + auto_faq(u)]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in faq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 90) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    write_unit("kr", "korean", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": "%s | %s 국어 학습지 (정답 포함)" % (u["title"], gname), "short_title": u["short"],
        "domain": dom, "standard_code": "%s · %s" % (BAND[n], dom), "standard_url": STD_URL,
        "standard_text": u["std"] + " (2022 개정 국어과 교육과정 성취기준 요약, %s 영역)" % dom,
        "meta_desc": "%s 국어 ‘%s’ 학습지: %s. 100문제 온라인 연습과 정답·해설이 있는 인쇄용 학습지." % (gname, u["title"], u["what"]),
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
    import kr_kor
    kr_kor.main()
