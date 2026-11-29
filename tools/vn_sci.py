# -*- coding: utf-8 -*-
"""
Việt Nam / Khoa học（Chương trình GDPT 2018）。country `vn`、subject `science`（name「Khoa học」）。
  grade: lop-1〜lop-3（Tự nhiên và Xã hội のうち理科の chủ đề）、lop-4・lop-5（Khoa học）、lop-6〜lop-9（Khoa học tự nhiên）、
         lop-10〜lop-12（Vật lí・Hóa học・Sinh học。1 つの学年ページに 3 科目が並ぶ（domain が科目名））
  単元: vn_s1（lớp 1–3）・vn_s4（4–5）・vn_s6・vn_s7・vn_s8・vn_s9・vn_s10・vn_s11・vn_s12 の UNITS(g)
  H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)（id_sci と同じ形）
  python3 vn_sci.py lop-6 [slug|番号 …]   seed は 88000 + 100 × lớp + 番号
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit
import vn_common

UPDATED = "2026-11-29"
STD_URL = vn_common.STD_URL
GRADES = {"lop-%d" % n: n for n in range(1, 13)}
MODULE = {"lop-1": "vn_s1", "lop-2": "vn_s1", "lop-3": "vn_s1", "lop-4": "vn_s4", "lop-5": "vn_s4", "lop-6": "vn_s6", "lop-7": "vn_s7",
          "lop-8": "vn_s8", "lop-9": "vn_s9", "lop-10": "vn_s10", "lop-11": "vn_s11", "lop-12": "vn_s12"}
DOM = {"T": "Thực vật và động vật", "C": "Con người và sức khỏe", "E": "Trái Đất và bầu trời",
       "Ch": "Chất", "N": "Năng lượng", "Na": "Nấm và vi khuẩn", "S": "Sinh vật và môi trường",
       "M": "Mở đầu về khoa học tự nhiên", "CB": "Chất và sự biến đổi của chất", "VS": "Vật sống",
       "NL": "Năng lượng và sự biến đổi", "TD": "Trái Đất và bầu trời",
       "P": "Vật lí", "H": "Hóa học", "B": "Sinh học"}
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space", "earths-systems", "working-scientifically"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯]")


def subject(n, dom):
    if n <= 3:
        return "Tự nhiên và Xã hội"
    if n <= 5:
        return "Khoa học"
    if n <= 9:
        return "Khoa học tự nhiên"
    return DOM[dom]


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


# ------------------------------------------------------------ số（dấu phẩy thập phân, 5 chữ số trở lên tách bằng khoảng trắng）
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
NB = "\u00a0"


def _grp(s):
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) >= 5:
        g = []
        while ip:
            g.insert(0, ip[-3:])
            ip = ip[:-3]
        ip = NB.join(g)
    return ("−" if neg else "") + ip + ("," + fp if fp else "")


def sci(x, d=3):
    m, e = (("%." + str(d - 1) + "e") % x).split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return ("%s × 10%s" % (m.replace(".", ","), str(int(e)).translate(SUP))).replace("-", "−")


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
            e = e if e.endswith(".") else e + "."
            return e[0].upper() + e[1:] if e[0].islower() else e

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
                    return it("Cặp nào sau đây đúng?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Cặp nào sau đây sai?", bk + sep + bv, [a + sep + c for a, c in w], "Cặp đúng của ‘%s’ là ‘%s’." % (bk, right[0]))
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

    def G(self, groups, pos="Đâu là {g}?", neg="Đâu không phải là {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s thuộc nhóm %s." % (a[0].upper() + a[1:], h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s thuộc nhóm %s." % (a[0].upper() + a[1:], g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["Phát biểu nào sau đây đúng về %s?", "Phát biểu nào đúng khi nói về %s?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["Phát biểu nào sau đây sai về %s?", "Phát biểu nào không đúng khi nói về %s?"]) % topic
            return it(stem, f, w, "Phát biểu ‘%s’ sai. %s" % (f.rstrip("."), c))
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
        assert s.endswith("."), (slug, s)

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
        out.append((s4 or ("Tính toán và vận dụng" if calc else "Luyện tập tổng hợp"), mix))
        out.append(("Đúng hay sai?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 88000 + 100 * n + sort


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
    body = vn_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    subj = subject(n, u["dom"])
    seo = "%s – %s lớp %d: phiếu bài tập có đáp án" % (u["short"], subj, n)
    code = "Lớp %d · %s" % (n, subj) if n >= 10 else "Lớp %d · %s · %s" % (n, subj, dom)
    write_unit("vn", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL,
        "standard_text": u["std"] + " (tóm tắt yêu cầu cần đạt môn %s lớp %d, Chương trình GDPT 2018)" % (subj, n),
        "meta_desc": "Phiếu bài tập %s lớp %d: %s – %s. 100 câu trắc nghiệm trực tuyến có lời giải và phiếu in khổ A4 có đáp án." % (subj, n, u["short"], u["what"]),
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
    import vn_sci
    vn_sci.main()
