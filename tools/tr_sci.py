# -*- coding: utf-8 -*-
"""
Türkiye / Fen Bilimleri（Türkiye Yüzyılı Maarif Modeli）。country `tr`、subject `science`（name「Fen Bilimleri」）。
  grade: 3-sinif〜8-sinif（Fen Bilimleri Dersi Öğretim Programı 2024、1 単元 ≒ 1 ünite）、
         9-sinif〜12-sinif（Fizik・Kimya・Biyoloji。1 つの学年ページに 3 科目が並ぶ（domain が科目名））
  単元: tr_f3（3・4）・tr_f5（5・6）・tr_f7（7・8）・tr_l9〜tr_l12 の UNITS(grade)
  H(dom, un, uname, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=)
  python3 tr_sci.py 5-sinif [slug|番号 …]   seed は 92000 + 100 × sınıf + 番号
"""
import re
import sys
import copy
import importlib
from sci_common import Unit, item
from ws_common import write_unit
import tr_common

UPDATED = "2026-11-29"
GRADES = {"%d-sinif" % n: n for n in range(3, 13)}
MODULE = {"3-sinif": "tr_f3", "4-sinif": "tr_f3", "5-sinif": "tr_f5", "6-sinif": "tr_f5", "7-sinif": "tr_f7", "8-sinif": "tr_f7",
          "9-sinif": "tr_l9", "10-sinif": "tr_l10", "11-sinif": "tr_l11", "12-sinif": "tr_l12"}
DOM = {"L": "Canlılar ve Yaşam", "M": "Madde ve Doğası", "F": "Fiziksel Olaylar", "E": "Dünya ve Evren",
       "S": "Fen, Çevre ve Sürdürülebilirlik", "B": "Bilimin Doğası",
       "P": "Fizik", "K": "Kimya", "Y": "Biyoloji"}
LCODE = {"P": "FİZ", "K": "KİM", "Y": "BİY"}
LPROG = {"P": "Fizik", "K": "Kimya", "Y": "Biyoloji"}
STD_URL = "https://tymm.meb.gov.tr/upload/program/2024programfen345678Onayli.pdf"
STD_URL_L = {"P": "https://mufredat.meb.gov.tr/Dosyalar/2026518151437471-fizikdöp.pdf",
             "K": "https://mufredat.meb.gov.tr/Dosyalar/20258269501949-kimya.pdf",
             "Y": "https://mufredat.meb.gov.tr/Dosyalar/202651815105221-biyolojidöp.pdf"}
TOPICS = {"matter", "forces-and-motion", "energy", "waves-and-light", "living-things-and-ecosystems", "earth-and-space", "earths-systems", "working-scientifically"}
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯ßñãõ]")


def up1(s):
    if not s:
        return s
    c = s[0]
    c = "İ" if c == "i" else ("I" if c == "ı" else c.upper())
    return c + s[1:]


def _txt(s):
    return re.sub(r"<[^>]+>", "", s)


def ok_text(s, where):
    t = _txt(s)
    assert not BAD.search(t), ("foreign", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("space", where, t[:80])
    assert " ," not in t and " ." not in t.replace(" …", ""), ("punct", where, t[:80])
    assert ".." not in t, ("dots", where, t[:80])
    return s


def esc(t):
    return t.replace("< ", "&lt; ").replace(" >", " &gt;").replace("...", "…")


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


# ------------------------------------------------------------ sayılar（ondalık virgül, 1.000）
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def _grp(s):
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) >= 4:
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
    """d anlamlı basamak（sondaki sıfırlar atılır）。≥ 10⁶ veya < 10⁻³ ise × 10ⁿ"""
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
    if unit == "%":
        return it(q, "%" + a, ["%" + x for x in out[:3]], e)
    u = ("" if unit == "°" else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


# ------------------------------------------------------------ soru türleri
class K:
    def __init__(self, R):
        self.R = R

    def P(self, rows, fwd, back=None, fe=None, be=None, match=True, sep=" – ", extra=()):
        """rows: [(k, v)] ya da [(k, v, tag)]。tag varsa çeldiriciler yalnız aynı tag'li satırlardan alınır"""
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
            return up1(e) if e[0].islower() else e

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
                    return it("Aşağıdaki eşleştirmelerden hangisi doğrudur?", k + sep + v, [a + sep + b for a, b in w], dot((fe or "{k}: {v}").format(k=k, v=v)))
                b = bad_pairs(1)
                if not b:
                    return None
                bk, bv = b[0]
                ok = [p for p in rows if p[0] != bk]
                if len(ok) < 3:
                    return None
                w = R.R.sample(ok, 3)
                right = [vv for kk, vv in rows if kk == bk]
                return it("Aşağıdaki eşleştirmelerden hangisi yanlıştır?", bk + sep + bv, [a + sep + c for a, c in w], "‘%s’ ile doğru eşleşen: ‘%s’." % (bk, right[0]))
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

    def G(self, groups, pos="Aşağıdakilerden hangisi ‘{g}’ grubundadır?", neg="Aşağıdakilerden hangisi ‘{g}’ grubunda değildir?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s: ‘%s’ grubundadır." % (up1(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s: ‘%s’ grubundadır." % (up1(a), g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                w = [f for f, _ in R.R.sample(false, 3)]
                stem = R.R.choice(["%s hakkında aşağıdakilerden hangisi doğrudur?", "%s ile ilgili hangi ifade doğrudur?"]) % up1(topic)
                return it(stem, a, w, a)
            f, c = R.R.choice(false)
            w = R.R.sample(true, 3)
            stem = R.R.choice(["%s hakkında aşağıdakilerden hangisi yanlıştır?", "%s ile ilgili hangi ifade yanlıştır?"]) % up1(topic)
            return it(stem, f, w, "‘%s’ ifadesi yanlıştır. %s" % (f.rstrip("."), c))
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


def H(dom, un, uname, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=None, bank=None, s4=None):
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
        out.append((s4 or ("Hesaplama ve uygulama" if calc else "Karışık tekrar"), mix))
        out.append(("Doğru mu, yanlış mı?", [(K_.TF(TFt, TFf, topic), 20)]))
        return out
    return dict(dom=dom, un=un, uname=uname, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks,
                think=think, ex=ex, mist=mist, faq=faq, sets=sets, tp=tp)


def seed_of(n, sort):
    return 92000 + 100 * n + sort


def subject(n, dom):
    return "Fen Bilimleri" if n <= 8 else LPROG[dom]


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
    ex = "".join(tr_common.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"])
    body = tr_common.lesson([esc(t) for t in u["think"]], [ex], [(esc(a), esc(b)) for a, b in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b for a, b in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    subj = subject(n, u["dom"])
    gname = "%d. Sınıf" % n
    if n <= 8:
        dom = DOM[u["dom"]]
        code = "FB.%d.%d · %s" % (n, u["un"], u["uname"])
        url = STD_URL
        prog = "Fen Bilimleri Dersi Öğretim Programı"
    else:
        dom = DOM[u["dom"]]
        code = "%s.%d.%d · %s" % (LCODE[u["dom"]], n, u["un"], u["uname"])
        url = STD_URL_L[u["dom"]]
        prog = "%s Dersi Öğretim Programı" % subj
    seo = "%s %s %s: Çalışma Kâğıdı ve Cevaplı Test" % (u["short"], gname, subj)
    write_unit("tr", "science", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo,
        "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url,
        "standard_text": u["std"] + " (Türkiye Yüzyılı Maarif Modeli %s, %d. sınıf, %d. ünite: %s; özet)" % (prog, n, u["un"], u["uname"]),
        "meta_desc": "%s %s çalışma kâğıdı: %s – %s. Cevaplı 100 çevrim içi soru ve A4 yazdırılabilir çalışma kâğıdı." % (gname, subj, u["short"], u["what"]),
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
    import tr_sci
    tr_sci.main()
