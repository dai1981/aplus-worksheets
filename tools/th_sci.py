# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-
"""
ประเทศไทย / วิทยาศาสตร์（หลักสูตรแกนกลางฯ 2551 ฉบับปรับปรุง 2560 กลุ่มสาระการเรียนรู้วิทยาศาสตร์และเทคโนโลยี、สสวท. の教科書の順）。
country `th`、subject `science`（name「วิทยาศาสตร์」）。grade prathom-1〜6、matthayom-1〜6（ม.4〜6 は ชีววิทยา・เคมี・ฟิสิกส์・โลก ดาราศาสตร์ และอวกาศ が並ぶ）
  単元: th_s1（ป.1–3）・th_s4（ป.4–6）・th_s7（ม.1–3）・th_s10（ม.4–6）の UNITS(grade)
  H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)（vn_sci と同じ形）
  python3 th_sci.py prathom-4 [slug|番号 …]   seed は 94000 + 100 × n + 番号（ม.N は n = 6 + N）
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit
import th_common

UPDATED = "2026-11-29"
STD_URL = th_common.STD_URL
GRADES = dict([("prathom-%d" % n, n) for n in range(1, 7)] + [("matthayom-%d" % n, 6 + n) for n in range(1, 7)])
MODULE = {g: ("th_s1" if n <= 3 else "th_s4" if n <= 6 else "th_s7" if n <= 9 else "th_s10") for g, n in GRADES.items()}
DOM = {"L": "วิทยาศาสตร์ชีวภาพ", "P": "วิทยาศาสตร์กายภาพ", "E": "วิทยาศาสตร์โลกและอวกาศ",
       "B": "ชีววิทยา", "C": "เคมี", "F": "ฟิสิกส์", "O": "โลก ดาราศาสตร์ และอวกาศ"}
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space", "earths-systems", "working-scientifically"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯]")


def gshort(n):
    return "ป.%d" % n if n <= 6 else "ม.%d" % (n - 6)


def glong(n):
    return ("ประถมศึกษาปีที่ %d" % n) if n <= 6 else ("มัธยมศึกษาปีที่ %d" % (n - 6))


def subject(n, dom):
    return DOM[dom] if n >= 10 else "วิทยาศาสตร์"


def _txt(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where):
    t = _txt(s)
    assert not BAD.search(t), ("CJK", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("space", where, t[:80])
    assert " ," not in t and " ." not in t.replace(" …", ""), ("punct", where, t[:80])
    return s


def esc(t):
    return t.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…")


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


# ------------------------------------------------------------ ตัวเลข（1,000 จุดทศนิยม）
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
NB = "\u00a0"


def _grp(s):
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) >= 4:
        g = []
        while ip:
            g.insert(0, ip[-3:])
            ip = ip[:-3]
        ip = ",".join(g)
    return ("−" if neg else "") + ip + ("." + fp if fp else "")


def sci(x, d=3):
    m, e = (("%." + str(d - 1) + "e") % x).split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return ("%s × 10%s" % (m, str(int(e)).translate(SUP))).replace("-", "−")


def num(x, d=3):
    """d chữ số có nghĩa（bỏ số 0 ở cuối）。≥ 10⁶ hoặc < 10⁻³ viết × 10ⁿ"""
    if x != 0 and (abs(x) >= 1e6 or abs(x) < 1e-3):
        return sci(x, d)
    if isinstance(x, int) or float(x).is_integer():
        return _grp(str(int(round(x))))
    s = ("%." + str(d) + "g") % x
    if "e" in s:
        v = float(s)
        s = str(int(v)) if v.is_integer() else repr(v)
    return _grp(s)


def nq(q, ans, wrongs, unit, e, d=3):
    a = num(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        try:
            s = num(w, d)
        except (TypeError, ValueError, OverflowError):
            continue
        if s != a and s not in out and not s.startswith("−") and s != "0":
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("°", "%") else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


# ------------------------------------------------------------ các dạng câu hỏi
class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe=None, be=None, match=True, sep=" – ", extra=()):
        """rows: [(k, v)] atau [(k, v, tag)]。dengan tag, pengecoh hanya diambil dari baris dengan tag yang sama"""
        R = self
        tag = {}
        for r in rows:
            tag[(r[0], r[1])] = r[2] if len(r) > 2 else None
        rows = [(r[0], r[1]) for r in rows]
        tk = {r[0]: tag[r] for r in rows}
        tv = {r[1]: tag[r] for r in rows}
        keys = sorted({k for k, _ in rows})
        vals = sorted({v for _, v in rows})
        good = set(rows)

        def bad_pairs(n):
            out = set()
            for _ in range(80):
                k = R.R.choice(keys)
                v = R.R.choice([x for x in vals if tv[x] == tk[k]])
                if (k, v) not in good:
                    out.add((k, v))
                if len(out) >= n:
                    break
            return sorted(out)

        def dot(e):
            return e

        def mk():
            k, v = R.R.choice(rows)
            t = tag[(k, v)]
            same = {vv for kk, vv in rows if kk == k}
            r = R.R.random()
            if match and r < 0.25 and len(rows) >= 4:
                if R.R.random() < 0.5:
                    w = bad_pairs(3)
                    if len(w) < 3 or len({a for a, _ in w} | {k}) < 4:
                        return None
                    return it("ข้อใดจับคู่ถูกต้อง", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("ข้อใดจับคู่ไม่ถูกต้อง", bk + sep + bv, [a + sep + c for a, c in w], "‘%s’ คู่กับ ‘%s’" % (bk, right[0]))
            if back and r < 0.6:
                kk = {a for a, b in rows if b == v}
                w = [x for x in keys if x not in kk and tk[x] == t]
                if len(w) < 3:
                    return None
                return it(back.format(v=v), k, R.R.sample(w, 3), dot((be or fe or "{k}: {v}").format(k=k, v=v)))
            w = [x for x in vals if x not in same and tv[x] == t] + [x for x in extra if x not in same]
            if len(w) < 3:
                return None
            return it(fwd.format(k=k), v, R.R.sample(w, 3), dot((fe or "{k}: {v}").format(k=k, v=v)))
        return mk

    def G(self, groups, pos="ข้อใดเป็น{g}", neg="ข้อใดไม่ใช่{g}"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s เป็น%s" % (a, h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s เป็น%s" % (a, g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["ข้อความใดถูกต้องเกี่ยวกับ%s", "ข้อใดกล่าวถึง%sได้ถูกต้อง"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["ข้อความใดไม่ถูกต้องเกี่ยวกับ%s", "ข้อใดกล่าวถึง%sไม่ถูกต้อง"]) % topic
            return it(stem, f, w, "ข้อความ ‘%s’ ไม่ถูกต้อง %s" % (f, c))
        return mk

    def B(self, rows):
        its = [it(*r) for r in rows]
        R = self

        def mk():
            return copy.deepcopy(R.R.choice(its))
        mk.n = len(its)
        return mk

    def F(self, fn):
        R = self

        def mk():
            return fn(R.R)
        return mk


def H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=None, bank=None, s4=None):
    assert len(T) == 3 and tp in TOPICS, slug
    for s in TFt + [a for a, _ in TFf]:
        assert not s.endswith("."), (slug, s)

    def part(K_, t):
        if isinstance(t[1], dict):
            return K_.G(t[1])
        name, rows, fwd, back = t[:4]
        return K_.P(rows, fwd, back, extra=t[4] if len(t) > 4 else ())

    def sets(K_):
        out = [(t[0], [(part(K_, t), 20)]) for t in T]
        if calc and bank:
            mix = [(K_.F(calc), 12), (K_.B(bank), min(8, len(bank) - 3))]
            mix.append((part(K_, T[0]), 20 - sum(n for _, n in mix)))
        elif calc:
            mix = [(K_.F(calc), 15), (part(K_, T[1]), 5)]
        elif bank:
            n = min(20, len(bank) - 3)
            mix = [(K_.B(bank), n)] + ([(part(K_, T[1]), 20 - n)] if n < 20 else [])
        else:
            mix = [(part(K_, T[0]), 7), (part(K_, T[1]), 7), (part(K_, T[2]), 6)]
        out.append((s4 or ("คำนวณและนำไปใช้" if calc else "ฝึกรวม"), mix))
        out.append(("ถูกหรือผิด", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 94000 + 100 * n + sort


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(seed_of(n, sort))
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = th_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 50, 120) if n <= 2 else (70, 70, 180)   # タイ文字は結合文字で長く数える
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    subj = subject(n, u["dom"])
    g = gshort(n)
    seo = "%s %s %s – แบบฝึกหัดพร้อมเฉลย" % (u["short"], subj, g)
    code = "%s · %s" % (g, subj) if n >= 10 else "%s · วิทยาศาสตร์ · %s" % (g, dom)
    for st in sets:
        for x in st["items"]:
            x["q"], x["e"] = th_common.commas(x["q"]), th_common.commas(x["e"])
            x["c"] = [th_common.commas(c) for c in x["c"]]
    write_unit("th", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL,
        "standard_text": u["std"] + " (สรุปจากตัวชี้วัดและสาระการเรียนรู้แกนกลาง กลุ่มสาระการเรียนรู้วิทยาศาสตร์และเทคโนโลยี ฉบับปรับปรุง พ.ศ. 2560 ชั้น%s)" % glong(n),
        "meta_desc": "แบบฝึกหัด%s %s: %s – %s 100 ข้อพร้อมเฉลยและคำอธิบาย และใบงานพิมพ์ขนาด A4" % (subj, g, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    m = importlib.import_module(MODULE[grade])
    return m.UNITS(grade)


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    for i, u in enumerate(units(grade)):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import th_sci
    th_sci.main()
