# -*- coding: utf-8 -*-
"""
Việt Nam: Thi tốt nghiệp THPT và Thi vào lớp 10. country `vn`, subject `thpt`（name「Thi tốt nghiệp THPT」）và `vao-lop-10`（name「Thi vào lớp 10」）.
  thpt grade: toan, tieng-anh, vat-li, hoa-hoc, sinh-hoc, tin-hoc     vao-lop-10 grade: toan, tieng-anh
One unit = one group of topics with 1000 questions (50 sets x 20, easy -> exam level, in_exam.EGen).
Questions come from this site's VN units: Toán (vn_lN), Khoa học (vn_sci), Tin học (vn_inf), Tiếng Anh (en_vi_lop_N),
plus THPT-style "Đúng/Sai" questions (Phần II: four statements a–d) built from each unit's true/false statements.
Runner:  python3 vn_exam.py thpt toan [slug|number ...] [--dry]
seed: 1100000 (thpt) / 1150000 (vao-lop-10) + 1000 x subject + sort.   Units are in vn_exam_units.
"""
import importlib
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import vn_common

UPDATED = "2026-12-16"
EXAM = {
    "thpt": dict(base=1100000, name="Thi tốt nghiệp THPT", short="THPT", url="https://moet.gov.vn/",
                 area={"toan": (1, "Toán"), "tieng-anh": (2, "Tiếng Anh"), "vat-li": (3, "Vật lí"), "hoa-hoc": (4, "Hóa học"),
                       "sinh-hoc": (5, "Sinh học"), "tin-hoc": (6, "Tin học")}),
    "vao-lop-10": dict(base=1150000, name="Thi vào lớp 10", short="vào lớp 10", url="https://moet.gov.vn/",
                       area={"toan": (1, "Toán"), "tieng-anh": (2, "Tiếng Anh")}),
}
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(vn_common.NAMES), key=len, reverse=True)))


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def four(it):
    return len({plain(c) for c in it["c"]}) == 4


def _safe(m):
    try:
        it = m()
    except (ValueError, ZeroDivisionError, IndexError, KeyError, TypeError, AssertionError):
        return None
    if not it:
        return None
    it = dict(it)
    it["c"] = [str(c) for c in it["c"]]
    return it if four(it) else None


# ------------------------------------------------------------------ Toán (vn_lN)
_MU = {}


def mat_spec(g, slug):
    k = (g, slug)
    if k not in _MU:
        mod = importlib.import_module("vn_l%d" % g)
        for f in mod.UNITS:
            vn_common.seed(7)
            d = f()
            _MU[(g, d["slug"])] = (f, d)
    return _MU[k]


def mat_makers(g, slug, G):
    f, _ = mat_spec(g, slug)
    vn_common.R = G.R
    d = f()
    out = []
    for i, (t, parts) in enumerate(d["sets"][:5]):
        for m, n in parts:
            def fn(R, lv, m=m):
                vn_common.R = R
                return _near_sets(_safe(m), R)
            out.append((level_w(i, n), fn))
    return out


SETRE = re.compile(r"^\{(\d+(?:; \d+)*)\}$")


def _near_sets(it, R):
    """a long set answer (a union) gets two near-miss sets of about the same size, so the length does not give it away"""
    if not it:
        return it
    c, a = it["c"], it["a"]
    mm = SETRE.match(c[a])
    if not mm:
        return it
    el = [int(x) for x in mm.group(1).split("; ")]
    if len(el) < 5 or len(c[a]) < 1.4 * max(len(x) for j, x in enumerate(c) if j != a):
        return it
    pool = [x for x in range(1, 16) if x not in el]
    fmt = lambda xs: "{" + "; ".join(str(x) for x in sorted(xs)) + "}"
    near = []
    for _ in range(20):
        xs = list(el)
        xs.remove(R.choice(xs))
        if pool and R.random() < 0.5:
            xs.append(R.choice(pool))
        f = fmt(xs)
        if f not in c and f not in near:
            near.append(f)
        if len(near) == 2:
            break
    if len(near) < 2:
        return it
    idx = sorted((j for j in range(len(c)) if j != a), key=lambda j: len(c[j]))[:2]
    c = list(c)
    for j, f in zip(idx, near):
        c[j] = f
    it = dict(it)
    it["c"] = c
    return it


def mat_texts(g, slug):
    _, d = mat_spec(g, slug)
    return vn_common.lesson(d["think"], d["ex"], d["mist"], d.get("extra", "")), list(d["faq"])


# ------------------------------------------------------------------ Khoa học (vn_sci) và Tin học (vn_inf)
import vn_sci


class KX(vn_sci.K):
    """vn_sci.K that also keeps the true/false statements (for the Đúng/Sai questions)"""
    def __init__(self, R):
        super().__init__(R)
        self.tf = []

    def TF(self, true, false, topic):
        self.tf.append((true, false, topic))
        return super().TF(true, false, topic)


def sci_source(kind, grade, slug):
    if kind == "s":
        us = vn_sci.units(grade)
    else:
        import vn_inf
        us = importlib.import_module(vn_inf.GR[grade][1]).UNITS(grade)
    for u in us:
        if u["slug"] == slug:
            return u
    raise KeyError((grade, slug))


def _esc_kind(kind):
    if kind == "s":
        return vn_sci.esc, vn_sci.ok_text
    import vn_inf
    return vn_inf.esc, vn_inf.ok_text


def sci_makers(grade, slug, G, kind="s"):
    u = sci_source(kind, grade, slug)
    K_ = KX(G.R)
    spec = u["sets"](K_)
    esc, ok = _esc_kind(kind)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = _safe(f)
                if not it:
                    return None
                it["q"], it["e"] = esc(it["q"]), esc(it["e"])
                it["c"] = [esc(c) for c in it["c"]]
                for t_ in [it["q"], it["e"]] + it["c"]:
                    ok(t_, slug)
                return it
            out.append((level_w(i, n), fn))
    for true, false, topic in K_.tf:
        out += ds_makers(true, false, topic, esc)
    return out


def inf_makers(grade, slug, G):
    return sci_makers(grade, slug, G, "i")


def _texts(kind, grade, slug):
    u = sci_source(kind, grade, slug)
    esc, _ = _esc_kind(kind)
    ex = [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = vn_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    return body, [(esc(q), esc(a)) for q, a in u["faq"]]


def sci_texts(grade, slug):
    return _texts("s", grade, slug)


def inf_texts(grade, slug):
    return _texts("i", grade, slug)


# ------------------------------------------------------------------ Đúng/Sai (THPT Phần II)
DS = re.compile(r"(Chọn đáp án đúng \(Đ|Có bao nhiêu phát biểu)")
LET = "abcd"


def ds_makers(true, false, topic, esc):
    if len(true) < 3 or len(false) < 3:
        return []

    def pick(R):
        nt = R.choice([1, 2, 2, 3, 3]) if R.random() < 0.85 else R.choice([0, 4])
        nt = min(nt, len(true))
        if 4 - nt > len(false):
            return None
        st = [(s, True, "") for s in R.sample(true, nt)] + [(f, False, c) for f, c in R.sample(false, 4 - nt)]
        R.shuffle(st)
        return st

    def expl(st):
        parts = []
        for i, (s, ok, c) in enumerate(st):
            parts.append("%s) %s" % (LET[i], "Đúng." if ok else "Sai. " + c))
        return " ".join(parts)

    def stem(st):
        return "Cho các phát biểu sau về %s:<br>%s" % (topic, "<br>".join("%s) %s" % (LET[i], s) for i, (s, _, _) in enumerate(st)))

    def pattern(R, lv):
        st = pick(R)
        if not st:
            return None
        ans = tuple(ok for _, ok, _ in st)
        show = lambda p: ", ".join("%s) %s" % (LET[i], "Đ" if x else "S") for i, x in enumerate(p))
        wr = set()
        while len(wr) < 3:
            p = list(ans)
            for j in R.sample(range(4), R.choice([1, 1, 2])):
                p[j] = not p[j]
            if tuple(p) != ans:
                wr.add(tuple(p))
        it = vn_sci.it(stem(st) + "<br>Chọn đáp án đúng (Đ: đúng, S: sai).", show(ans), [show(p) for p in sorted(wr)], expl(st))
        return _fix(it, esc)

    def count(R, lv):
        st = pick(R)
        if not st:
            return None
        n = sum(ok for _, ok, _ in st)
        ws = [str(k) for k in range(5) if k != n]
        R.shuffle(ws)
        it = vn_sci.it(stem(st) + "<br>Có bao nhiêu phát biểu đúng?", str(n), ws[:3], expl(st))
        return _fix(it, esc)
    pattern.table = count.table = True
    return [(0.8, pattern), (0.5, count)]


def _fix(it, esc):
    if not it:
        return None
    it = dict(it)
    it["q"], it["e"] = esc(it["q"]), esc(it["e"])
    it["c"] = [esc(c) for c in it["c"]]
    return it


# ------------------------------------------------------------------ Tiếng Anh (en_vi_lop_N)
def eng_source(g, slug):
    mod = importlib.import_module("en_vi_lop_%d" % g)
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((g, slug))


def eng_makers(g, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_vi
    import en_vi_units
    u = eng_source(g, slug)
    E, V, X = en_core.En(G.R, en_vi.P), en_vocab.Vocab(G.R, en_vi.P), en_read.Read(G.R, en_vi.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_vi_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = _safe(f)
                if not it:
                    return None
                return en_vi_units._swap(it)
            out.append((level_w(i, n), fn))
    return out


def eng_texts(g, slug):
    u = eng_source(g, slug)
    return vn_common.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ own calculations (vn_exam_calc)
def calc_makers(w, name, G):
    import vn_exam_calc
    f = vn_exam_calc.MAKERS[name]

    def fn(R, lv):
        try:
            x = f(R, lv)
        except (ValueError, ZeroDivisionError, IndexError, KeyError, TypeError, OverflowError, AssertionError):
            return None
        if not x:
            return None
        x = dict(x)
        x["c"] = [str(c) for c in x["c"]]
        return x if four(x) else None
    return [(w, fn)]


# ------------------------------------------------------------------ units
KINDS = {"x": (calc_makers, lambda w, n: (None, [])), "m": (mat_makers, mat_texts), "s": (sci_makers, sci_texts), "i": (inf_makers, inf_texts), "e": (eng_makers, eng_texts)}


def makers_of(src, G):
    out = []
    for kind, g, slug in src:
        out += KINDS[kind][0](g, slug, G)
    return out


def texts_of(src):
    body, faq = None, []
    for kind, g, slug in src:
        b, f = KINDS[kind][1](g, slug)
        body = body or b
        faq += [x for x in f if x[0] not in [y[0] for y in faq]]
    return body, faq


BAD = []
LEAK = re.compile(r"((?<!vào )\blớp \d+\b|phiếu bài tập|\bSGK\b|Kết nối tri thức)", re.I)
PAIR = re.compile(r"Cặp nào sau đây (đúng|sai)")


def capped(makers, cap):
    """pair questions are easy to make from tables; at most `cap` per unit"""
    used = [0]

    def wrap(f):
        def g(R, lv):
            it = f(R, lv)
            if it and PAIR.search(plain(it["q"])):
                if used[0] >= cap:
                    return None
                used[0] += 1
            return it
        g.table = getattr(f, "table", False)
        return g
    return [(w, wrap(f)) for w, f in makers]


def make_sets(src, seed):
    for cap in (150, 220, 300, 400, 10 ** 6):
        G = EGen(seed, 0.07)
        try:
            out = G, G.sets(capped(makers_of(src, G), cap))
            print("  pair cap", cap, flush=True)
            return out
        except AssertionError:
            continue
    raise AssertionError("not enough questions")


def build(exam, area, u, sort, dry):
    X = EXAM[exam]
    n, aname = X["area"][area]
    G, sets = make_sets(u["src"], X["base"] + 1000 * n + sort)
    balance(sets, G.R)
    allq = [it for st in sets for it in st["items"]]
    print("  pairs %d, đúng/sai %d" % (sum(1 for it in allq if PAIR.search(plain(it["q"]))), sum(1 for it in allq if DS.search(plain(it["q"])))), flush=True)
    body, faq = texts_of(u["src"])
    body = body.replace(" trong SGK", "").replace("SGK lớp 10 chia cho n.", "Chương trình phổ thông chia cho n.")
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a))][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    xn = X["name"]
    unit = {"slug": u["slug"], "title": "%s môn %s: %s" % (xn, aname, u["title"]),
            "seo_title": "%s – %s môn %s: 1000 câu luyện thi có đáp án" % (u["title"], xn, aname), "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s · %s · %s" % (xn, aname, u["dom"]), "standard_url": X["url"],
            "standard_text": u["std"] + " (câu hỏi luyện tập theo nội dung kì thi %s môn %s, Chương trình GDPT 2018)" % (X["short"], aname),
            "meta_desc": "Luyện thi %s môn %s: %s – %s. 1000 câu trắc nghiệm trong 50 đề nhỏ 20 câu, từ cơ bản đến mức đề thi, có đáp án và lời giải." % (X["short"], aname, u["title"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)):
        BAD.append((u["slug"], LEAK.findall(plain(body + unit["meta_desc"]))[:5]))
    if dry:
        import os
        import json
        if os.environ.get("VNDUMP"):
            json.dump(unit, open(os.path.join(os.environ["VNDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("vn", exam, area, unit)


if __name__ == "__main__":
    import vn_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, area, want = args[0], args[1], args[2:]
    us = vn_exam_units.UNITS[exam][area]
    todo = [i for i, u in enumerate(us, 1) if not want or u["slug"] in want or str(i) in want]
    if len(todo) > 1:      # one process per unit (the source modules keep state between calls)
        import subprocess
        for i in todo:
            subprocess.run([sys.executable, __file__, exam, area, str(i)] + (["--dry"] if dry else []))
        sys.exit(0)
    for i in todo:
        u = us[i - 1]
        build(exam, area, u, i, dry)
        print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
