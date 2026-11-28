# -*- coding: utf-8 -*-
"""
Sverige / NO（biologi, fysik och kemi）。country `se`、subject `science`（name「NO」）。
  grade: arskurs-1〜arskurs-9（Lgr22：åk 1–3 är NO gemensamt（centralt innehåll i årskurs 1–3）、åk 4–9 är kursplanerna i biologi, fysik och kemi）、
         biologi-1・fysik-1b・kemi-1・biologi-2・fysik-2・kemi-2（Gy25：ämnesplanerna i biologi (BIOG), fysik (FYSK) och kemi (KEMI)）
  単元: se_sn1（åk 1–3）・se_sn4（4–6）・se_sn7（7–9）・se_sgy（gymnasiet）の UNITS(grade)
  H(dom, area, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)
    dom は B（biologi）・F（fysik）・K（kemi）、area は centralt innehåll の見出し（AREA）
    T は 3 つの表：(namn, rows, fwd, back[, extra[, match[, fe]]]) か (namn, {grupp: [saker]})。grupp は「växtätarna」の形（hör till {g}）
    TFt は正しい文、TFf は (falsk mening, rättelse)、topic は「Vilket påstående om … är sant?」の「…」
  数は 1 000（4 けたからノーブレークスペース）、小数はコンマ、6,02 · 10²³
  python3 se_sci.py arskurs-5 [slug|番号 …]   seed は 77000 + 100 × n + 番号
"""
import re
import sys
import math
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit

UPDATED = "2026-11-29"
NB = " "
GRADES = {"arskurs-%d" % i: i for i in range(1, 10)}
GRADES.update({"biologi-1": 10, "fysik-1b": 11, "kemi-1": 12, "biologi-2": 13, "fysik-2": 14, "kemi-2": 15})
NAME = {"arskurs-%d" % i: "Årskurs %d" % i for i in range(1, 10)}
NAME.update({"biologi-1": "Biologi nivå 1", "fysik-1b": "Fysik nivå 1b", "kemi-1": "Kemi nivå 1",
             "biologi-2": "Biologi nivå 2", "fysik-2": "Fysik nivå 2", "kemi-2": "Kemi nivå 2"})
MODULE = {"arskurs-1": "se_sn1", "arskurs-2": "se_sn1", "arskurs-3": "se_sn1", "arskurs-4": "se_sn4", "arskurs-5": "se_sn4", "arskurs-6": "se_sn4",
          "arskurs-7": "se_sn7", "arskurs-8": "se_sn8", "arskurs-9": "se_sn9",
          "biologi-1": "se_sgb", "biologi-2": "se_sgb", "fysik-1b": "se_sgf", "fysik-2": "se_sgf", "kemi-1": "se_sgk", "kemi-2": "se_sgk"}
DOM = {"B": "Biologi", "F": "Fysik", "K": "Kemi"}
AREA = {
    # åk 1–3（NO）
    "AR": "Året runt i naturen", "KH": "Kropp och hälsa", "KR": "Kraft och rörelse", "MA": "Material och ämnen", "SU": "Systematiska undersökningar",
    # åk 4–9
    "NM": "Natur och miljö", "BK": "Kropp och hälsa", "FN": "Fysiken i naturen och samhället", "KN": "Kemin i naturen, i samhället och i människokroppen",
    # gymnasiet: biologi
    "EE": "Ekologi och evolution", "CG": "Cellbiologi och genetik", "FA": "Fysiologi, anatomi och hälsa",
    # gymnasiet: kemi
    "ME": "Materia och energi", "RJ": "Reaktioner och jämvikt", "KA": "Kemisk analys", "LK": "Livets kemi",
    # gymnasiet: fysik（domänen är en rubrik för gruppering）
    "RK": "Rörelse och krafter", "EL": "Energi och elektromagnetism", "ST": "Strålning och materia", "VA": "Vågor och svängningar", "UN": "Universum",
}
SUBJ_URL = {"B": "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/biologi",
            "F": "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/fysik",
            "K": "https://www.skolverket.se/undervisning/grundskolan/laroplan-och-kursplaner-for-grundskolan/kursplaner-i-grundskolan/kemi"}
GY_URL = {"B": "https://syllabuswebb.skolverket.se/subject/BIOG/1/pdf", "F": "https://syllabuswebb.skolverket.se/subject/FYSK/1/pdf",
          "K": "https://syllabuswebb.skolverket.se/subject/KEMI/1/pdf"}
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space", "earths-systems", "working-scientifically", "engineering-design"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯ßœìòùîû¿¡ãõçñâêô]")


def _txt(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where):
    t = _txt(s)
    assert not BAD.search(t), ("tecken", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("mellanslag", where, t[:80])
    assert " ," not in t and " ." not in t.replace(" …", ""), ("skiljetecken", where, t[:80])
    assert "\"" not in t and "'" not in t, ("citattecken", where, t[:80])
    assert not re.search(r"\w [?!;:]", t), ("mellanslag före tecken", where, t[:80])
    assert not re.search(r"\b([a-zåäöé]{2,}) \1\b", t, re.I), ("upprepat ord", where, t[:80])
    return s


def esc(t):
    t = re.sub(r"(?<![\d,])(\d{1,3}) (\d{3})(?!\d)", r"\1" + NB + r"\2", t)
    return t.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…")


def it(q, a, wrong, e):
    if len({x.strip().lower() for x in [a] + list(wrong)}) < 4:
        return None
    return item(q, a, list(wrong), e)


# ------------------------------------------------------------ tal（decimalkomma, mellanrum från 1 000）
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def _se(s):
    neg = s.startswith("-")
    s = s.lstrip("-")
    a, _, b = s.partition(".")
    if len(a) >= 4:
        g = []
        while a:
            g.insert(0, a[-3:])
            a = a[:-3]
        a = NB.join(g)
    return ("−" if neg else "") + a + ("," + b if b else "")


def sci(x, d=3):
    m, e = (("%." + str(d - 1) + "e") % x).split("e")
    m = m.rstrip("0").rstrip(".") if "." in m else m
    return "%s · 10%s" % (_se(m), str(int(e)).translate(SUP))


def num(x, d=3):
    """d värdesiffror（utan nollor på slutet）。≥ 10⁶ eller < 10⁻³ i grundpotensform"""
    if x != 0 and (abs(x) >= 1e6 or abs(x) < 1e-3):
        return sci(x, d)
    if isinstance(x, int) or float(x).is_integer():
        s = str(int(round(x)))
    elif abs(x) >= 10 ** (d - 1):
        e = int(math.floor(math.log10(abs(x))))
        s = str(int(round(x, d - 1 - e)))
    else:
        s = ("%." + str(d) + "g") % x
        if "e" in s:
            s = (("%." + str(d) + "f") % x).rstrip("0").rstrip(".")
    return _se(s)


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    """svar med tal。wrongs = typiska fel（lika, negativa och noll tas bort）。färre än 3 → None"""
    a = num(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        try:
            s = num(w, d)
        except (TypeError, ValueError, OverflowError, ZeroDivisionError):
            continue
        if s != a and s not in out and (neg or not s.startswith("−")) and s != "0":
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit == "°" else NB) + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def gq(s):
    return "”" + s + "”"


# ------------------------------------------------------------ delar
class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe=None, be=None, match=True, sep=" – ", extra=()):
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
            e = e if e.endswith((".", "!", "?")) else e + "."
            tok = e.split(" ")[0]
            word = (tok == "i" or re.match(r"^[a-zåäöé][a-zåäöé-]+[,:]?$", tok)) and not (len(tok) == 2 and tok[0] == tok[1])
            if word and not e.split(" ")[1:2] == ["="]:
                return e[0].upper() + e[1:]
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
                    return it("Vilket par stämmer?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Vilket par är fel?", bk + sep + bv, [a + sep + c for a, c in w], dot("Rätt par är: %s – %s" % (bk, right[0])))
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

    def G(self, groups, pos="Vilket av dessa hör till {g}?", neg="Vilket av dessa hör inte till {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s hör till %s." % (gq(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s hör till %s." % (gq(a), g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["Vilket påstående om %s är sant?", "Vilken mening om %s stämmer?"]) % topic
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["Vilket påstående om %s är falskt?", "Vilken mening om %s stämmer inte?"]) % topic
            return it(stem, f, w, "Meningen %s är falsk. %s" % (gq(f.rstrip(".")), c))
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


def H(dom, area, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=None, bank=None, s4=None):
    assert len(T) == 3 and tp in TOPICS and dom in DOM and area in AREA, slug
    for s in TFt + [a for a, _ in TFf]:
        assert s.endswith("."), (slug, s)

    def part(K_, t):
        if isinstance(t[1], dict):
            return K_.G(t[1])
        name, rows, fwd, back = t[:4]
        return K_.P(rows, fwd, back, extra=t[4] if len(t) > 4 else (), match=t[5] if len(t) > 5 else True, fe=t[6] if len(t) > 6 else None)

    def sets(K_):
        out = [(t[0], [(part(K_, t), 20)]) for t in T]
        if calc:
            mix = [(K_.F(calc), 15), (part(K_, T[1]), 5)]
        elif bank:
            n = min(20, len(bank) - 3)
            mix = [(K_.B(bank), n)] + ([(part(K_, T[1]), 20 - n)] if n < 20 else [])
        else:
            mix = [(part(K_, T[0]), 7), (part(K_, T[1]), 7), (part(K_, T[2]), 6)]
        out.append((s4 or ("Räkna och använd" if calc else "Blandade uppgifter"), mix))
        out.append(("Sant eller falskt?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, area=area, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 77000 + 100 * n + sort


def table(head, rows):
    h = "".join("<th>%s</th>" % c for c in head)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return ("<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead>"
            "<tbody>%s</tbody></table></div>" % (h, b))


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>Exempel</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>Svar: %s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist):
    h = "<h2>Så tänker du</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += "".join(examples)
    h += "<h2>Vanliga fel</h2>" + table(["Vanligt fel", "Tänk på"], mist)
    return h


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(seed_of(n, sort))
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    u = dict(u, title=esc(u["title"]), short=esc(u["short"]), kb=esc(u["kb"]), ks=esc(u["ks"]), std=esc(u["std"]), what=esc(u["what"]))
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s and "&lt;" not in s and "&gt;" not in s, s
    lim = (40, 40, 100) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    d, ar = u["dom"], u["area"]
    gname = NAME[grade]
    sj = DOM[d]
    if n <= 3:
        assert ar in ("AR", "KH", "KR", "MA", "SU"), u["slug"]
        dom = AREA[ar]
        code = "Lgr22 NO åk 1–3 · %s" % AREA[ar]
        tail = " (sammanfattning av det centrala innehållet i årskurs 1–3 i kursplanerna i biologi, fysik och kemi, Lgr22: %s)" % AREA[ar]
        url = SUBJ_URL[d]
        seo = "%s – NO %s: arbetsblad med facit" % (u["short"], gname.lower())
        where = "NO i %s" % gname.lower()
    elif n <= 9:
        assert ar in ("NM", "BK", "FN", "KN", "SU"), u["slug"]
        assert (d, ar) in (("B", "NM"), ("B", "BK"), ("F", "FN"), ("K", "KN")) or ar == "SU", u["slug"]
        st = "4–6" if n <= 6 else "7–9"
        dom = sj
        code = "Lgr22 %s åk %s · %s" % (sj, st, AREA[ar])
        tail = " (sammanfattning av det centrala innehållet i kursplanen i %s, Lgr22, årskurs %s: %s)" % (sj.lower(), st, AREA[ar])
        url = SUBJ_URL[d]
        seo = "%s – %s %s: arbetsblad med facit" % (u["short"], sj.lower(), gname.lower())
        where = "%s i %s" % (sj.lower(), gname.lower())
    else:
        assert gname.startswith(sj), u["slug"]
        dom = AREA[ar]
        lv = gname.split("nivå ")[1]
        code = "Gy25 %s nivå %s · %s" % (sj, lv, AREA[ar]) if d != "F" else "Gy25 %s nivå %s" % (sj, lv)
        tail = " (sammanfattning av det centrala innehållet i ämnesplanen i %s för gymnasieskolan, Gy25, nivå %s)" % (sj.lower(), lv)
        url = GY_URL[d]
        seo = "%s – %s: uppgifter med facit" % (u["short"], gname)
        where = "%s på gymnasiet" % gname.lower()
    write_unit("se", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": u["std"] + tail,
        "meta_desc": "%s i %s: %s. 100 uppgifter som rättas direkt, med förklaringar, och ett arbetsblad att skriva ut med facit." % (u["short"], where, u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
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
    import se_sci
    se_sci.main()
