# -*- coding: utf-8 -*-
"""
Nederland / Natuur en techniek（kerndoelen primair onderwijs, SLO）。country `nl`、subject `science`（name「Natuur en techniek」）。
  grade: groep-3〜groep-8。単元: nl_s3（groep 3–5）・nl_s6（groep 6–8）の UNITS(g)
  H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)（vn_sci と同じ形）
  python3 nl_sci.py groep-5 [slug|番号 …]   seed は 89600 + 100 × groep + 番号
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit
import nl_common

UPDATED = "2026-11-29"
STD_URL = nl_common.STD_URL
GRADES = {"groep-%d" % n: n for n in range(3, 9)}
MODULE = {"groep-%d" % n: ("nl_s3" if n <= 5 else "nl_s6") for n in range(3, 9)}
GRADES.update({"groep-1-2": 0, "klas-1": 9, "klas-2": 10, "klas-3": 11})
MODULE.update({"groep-1-2": "nl_s0", "klas-1": "nl_s9", "klas-2": "nl_s9", "klas-3": "nl_s9"})
GRADES.update({"biologie": 12, "natuurkunde": 13, "scheikunde": 14})
MODULE.update({"biologie": "nl_s12", "natuurkunde": "nl_s12", "scheikunde": "nl_s12"})
STD_URL_BV = {12: "https://www.examenblad.nl/2026/vakken/exacte-vakken/biologie", 13: "https://www.examenblad.nl/2026/vakken/exacte-vakken/natuurkunde",
              14: "https://www.examenblad.nl/2026/vakken/exacte-vakken/scheikunde"}
GNAME = {0: "groep 1–2", 9: "klas 1", 10: "klas 2", 11: "klas 3"}
STD_URL_VO = "https://www.slo.nl/publish/pages/22311/toelichtingsdocument-conceptkerndoelen-mens-natuur.pdf"
DOM = {"L": "Planten en dieren", "M": "Mens en gezondheid", "S": "Materialen en verschijnselen", "A": "Aarde en heelal", "T": "Techniek",
       "BI": "Biologie", "NK": "Natuurkunde", "SK": "Scheikunde"}
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space", "earths-systems", "working-scientifically", "engineering-design"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯]|\b(the|and)\b")


def _txt(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where):
    t = _txt(s)
    assert not BAD.search(t), ("foreign", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("space", where, t[:80])
    assert " ," not in t and " ." not in t.replace(" …", ""), ("punct", where, t[:80])
    return s


def esc(t):
    t = t.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…")
    t = t.replace("Ijzer", "IJzer").replace("Ijs", "IJs")
    return t


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


# ------------------------------------------------------------ getallen（komma, 5 cijfers en meer met een punt）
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
        ip = ".".join(g)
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
                    return it("Welk paar hoort bij elkaar?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Welk paar hoort NIET bij elkaar?", bk + sep + bv, [a + sep + c for a, c in w], "Bij ‘%s’ hoort ‘%s’." % (bk, right[0]))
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

    def G(self, groups, pos="Wat hoort in de groep ‘{g}’?", neg="Wat hoort NIET in de groep ‘{g}’?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            negname = g.startswith(("geen ", "minder ", "wat ")) or " niet " in " %s " % g
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                if negname:
                    return it("Welke hoort niet bij de andere drie?", a, R.R.sample(mine, 3),
                              "%s hoort in de groep ‘%s’, de andere drie in de groep ‘%s’." % (a[0].upper() + a[1:], h, g))
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s hoort in de groep ‘%s’." % (a[0].upper() + a[1:], h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s hoort in de groep ‘%s’." % (a[0].upper() + a[1:], g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["Welke zin over %s klopt?", "Wat is waar over %s?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["Welke zin over %s klopt NIET?", "Wat is niet waar over %s?"]) % topic
            return it(stem, f, w, "‘%s’ klopt niet. %s" % (f.rstrip("."), c))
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
        return K_.P(rows, fwd, back, extra=t[4] if len(t) > 4 else (), match=t[5] if len(t) > 5 else True)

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
        out.append((s4 or ("Rekenen en toepassen" if calc else "Alles door elkaar"), mix))
        out.append(("Waar of niet waar?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 89600 + 100 * n + sort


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
    ex = [nl_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = nl_common.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 4 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    gn = GNAME.get(n, "groep %d" % n)
    vo = n >= 9
    if n >= 12:
        vak = dom.lower()
        seo = "%s – %s havo/vwo: werkbladen met antwoorden" % (u["short"], vak)
        code = "Examenprogramma %s havo/vwo" % vak
        stext = u["std"] + " (samenvatting van de examenprogramma’s %s havo en vwo, examenblad.nl)" % vak
        meta = "Gratis werkbladen %s havo/vwo: %s – %s. 100 oefenvragen met uitleg en een A4-werkblad met antwoorden." % (vak, u["short"], u["what"])
    elif vo:
        seo = "%s – %s %s: werkbladen met antwoorden" % (u["short"], dom.lower(), gn)
        code = "Kerndoelen mens en natuur onderbouw vo · %s" % dom
        stext = u["std"] + " (samenvatting van de conceptkerndoelen mens en natuur voor de onderbouw van het voortgezet onderwijs, SLO, %s)" % gn
        meta = "Gratis werkbladen %s %s: %s – %s. 100 oefenvragen met uitleg en een A4-werkblad met antwoorden." % (dom.lower(), gn, u["short"], u["what"])
    else:
        seo = "%s – natuur en techniek %s: werkbladen met antwoorden" % (u["short"], gn)
        code = "Kerndoelen natuur en techniek · %s" % dom
        stext = u["std"] + " (samenvatting van de kerndoelen natuur en techniek voor het primair onderwijs, SLO, %s)" % gn
        meta = "Gratis werkbladen natuur en techniek %s: %s – %s. 100 oefenvragen met uitleg en een A4-werkblad met antwoorden." % (gn, u["short"], u["what"])
    write_unit("nl", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": STD_URL_BV[n] if n >= 12 else STD_URL_VO if vo else STD_URL,
        "standard_text": stext,
        "meta_desc": meta,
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
    import nl_sci
    nl_sci.main()
