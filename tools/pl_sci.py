# -*- coding: utf-8 -*-
"""
Polska / Przyroda（podstawa programowa kształcenia ogólnego, Dz.U. 2026 poz. 378）。country `pl`、subject `science`（name「Przyroda」）。
  grade: klasa-1〜klasa-8。klasy 1–3: edukacja przyrodnicza、4–6: przyroda、7–8: biologia, chemia, fizyka, geografia（1 つの学年ページに 4 科目）
  単元: pl_s1（klasy 1–3）・pl_s4（4–6）・pl_s7（7–8）の UNITS(g)
  H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)（nl_sci と同じ形。topic は「o …」の後に置く前置格: o roślinach）
  python3 pl_sci.py klasa-5|liceum-1 [slug|番号 …]   seed は 90600 + 100 × klasa + 番号（liceum-N は klasa = 10 + N）。liceum は pl_sl1〜pl_sl3
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit
import pl_common as nl_common

UPDATED = "2026-11-29"
STD_URL = nl_common.STD_URL
GRADES = {"klasa-%d" % n: n for n in range(1, 9)}
GRADES.update({"liceum-%d" % k: 10 + k for k in range(1, 4)})
MODULE = {"klasa-%d" % n: ("pl_s1" if n <= 3 else "pl_s4" if n <= 6 else "pl_s7") for n in range(1, 9)}
MODULE.update({"liceum-%d" % k: "pl_sl%d" % k for k in range(1, 4)})
DOM = {"L": "Rośliny i zwierzęta", "M": "Człowiek i zdrowie", "S": "Substancje i zjawiska", "A": "Ziemia i kosmos", "K": "Pogoda, krajobraz i ochrona przyrody",
       "BI": "Biologia", "CH": "Chemia", "FI": "Fizyka", "GE": "Geografia"}
SUBJ = {"BI": "biologia", "CH": "chemia", "FI": "fizyka", "GE": "geografia"}
SUBJ_GEN = {"BI": "biologii", "CH": "chemii", "FI": "fizyki", "GE": "geografii"}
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
        ip = NB.join(g)
    return ("−" if neg else "") + ip + ("," + fp if fp else "")


def sci(x, d=3):
    m, e = (("%." + str(d - 1) + "e") % x).split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return ("%s · 10%s" % (m.replace(".", ","), str(int(e)).translate(SUP))).replace("-", "−")


def num(x, d=3):
    """d cyfr znaczących（bez zer na końcu）。≥ 10⁶ lub < 10⁻³: a · 10ⁿ"""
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
        """rows: [(k, v)] lub [(k, v, tag)]。z tagiem błędne odpowiedzi biorą się tylko z wierszy z tym samym tagiem"""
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
                    return it("Która para pasuje do siebie?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Która para NIE pasuje do siebie?", bk + sep + bv, [a + sep + c for a, c in w], "Do „%s” pasuje „%s”." % (bk, right[0]))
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

    def G(self, groups, pos="Co należy do grupy „{g}”?", neg="Co NIE należy do grupy „{g}”?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            negname = g.startswith(("nie", "bez ")) or " nie " in " %s " % g
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                if negname:
                    return it("Co nie pasuje do pozostałych trzech?", a, R.R.sample(mine, 3),
                              "„%s” należy do grupy „%s”, a pozostałe do grupy „%s”." % (a, h, g))
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "„%s” należy do grupy „%s”." % (a, h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "„%s” należy do grupy „%s”." % (a, g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["Które zdanie o %s jest prawdziwe?", "Co jest prawdą o %s?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["Które zdanie o %s jest fałszywe?", "Co NIE jest prawdą o %s?"]) % topic
            return it(stem, f, w, "„%s” – to nieprawda. %s" % (f.rstrip("."), c))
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
        out.append((s4 or ("Obliczenia i zastosowania" if calc else "Wszystko razem"), mix))
        out.append(("Prawda czy fałsz?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 90600 + 100 * n + sort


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
    lim = (50, 45, 110) if n <= 3 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    if n >= 11:
        vak = SUBJ[u["dom"]]
        k = n - 10
        seo = "%s – %s, liceum klasa %d: karty pracy z odpowiedziami" % (u["short"], vak, k)
        code = "Podstawa programowa (liceum, zakres podstawowy) · %s" % dom
        stext = u["std"] + " (streszczenie wymagań podstawy programowej kształcenia ogólnego dla liceum ogólnokształcącego, przedmiot %s, zakres podstawowy)" % vak
        meta = "Darmowe karty pracy z %s dla liceum, klasa %d: %s – %s. 100 zadań z wyjaśnieniami i karta pracy A4 z odpowiedziami." % (SUBJ_GEN[u["dom"]], k, u["short"], u["what"])
    elif n >= 7:
        vak = SUBJ[u["dom"]]
        seo = "%s – %s, klasa %d: karty pracy z odpowiedziami" % (u["short"], vak, n)
        code = "Podstawa programowa · %s" % dom
        stext = u["std"] + " (streszczenie wymagań podstawy programowej kształcenia ogólnego, przedmiot %s, klasy VII–VIII)" % vak
        meta = "Darmowe karty pracy z %s dla klasy %d: %s – %s. 100 zadań z wyjaśnieniami i karta pracy A4 z odpowiedziami." % (SUBJ_GEN[u["dom"]], n, u["short"], u["what"])
    elif n >= 4:
        seo = "%s – przyroda, klasa %d: karty pracy z odpowiedziami" % (u["short"], n)
        code = "Podstawa programowa, przyroda · %s" % dom
        stext = u["std"] + " (streszczenie wymagań podstawy programowej kształcenia ogólnego, przyroda, klasy IV–VI)"
        meta = "Darmowe karty pracy z przyrody dla klasy %d: %s – %s. 100 zadań z wyjaśnieniami i karta pracy A4 z odpowiedziami." % (n, u["short"], u["what"])
    else:
        seo = "%s – edukacja przyrodnicza, klasa %d: karty pracy z odpowiedziami" % (u["short"], n)
        code = "Podstawa programowa, edukacja przyrodnicza · %s" % dom
        stext = u["std"] + " (streszczenie wymagań podstawy programowej kształcenia ogólnego, edukacja wczesnoszkolna, klasy I–III)"
        meta = "Darmowe karty pracy z przyrody dla klasy %d: %s – %s. 100 zadań z wyjaśnieniami i karta pracy A4 z odpowiedziami." % (n, u["short"], u["what"])
    write_unit("pl", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": nl_common.STD_URL_LO if n >= 11 else STD_URL,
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
    import pl_sci
    pl_sci.main()
