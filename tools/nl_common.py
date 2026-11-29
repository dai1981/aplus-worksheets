# -*- coding: utf-8 -*-
"""
Nederland（kerndoelen primair onderwijs, SLO）の単元生成の共通部品。de_common の絵の部品の上に作る。
・文はオランダ語。子ども向けに短い文、「je」で話しかける
・数: 4 けたはそのまま（4536）、5 けた以上は点で区切る（12.000）。小数はコンマ（2,5）
・記号: 3 × 4、12 : 3、17 : 5 = 3 rest 2
・お金: € 3,50、45 cent
・時刻: 8.15 uur、アナログは「kwart over drie」「half vier」（= 3.30）
・HTML の属性はシングルクォート、バックスラッシュなし
"""
import re
import de_common as D
from ws_common import (fig, svg_wrap, text, line, balance, write_unit, fr,   # noqa: F401
                       GREEN, FILL, GRAY, INK, RED, BLUE, FONT)
from de_common import pick_unique, mix, table  # noqa: F401

UPDATED = "2026-11-29"
STD_URL = "https://www.slo.nl/publish/pages/23186/kerndoelen-primair-onderwijs-slo-juli-2026.pdf"
DOMAIN = {
    "G": "Getallen en bewerkingen",
    "V": "Verhoudingen",
    "M": "Meten en meetkunde",
    "B": "Verbanden",
}
GIRLS = ["Emma", "Julia", "Sophie", "Tess", "Noor", "Lotte", "Fenna", "Yara", "Saar", "Eva", "Anouk", "Fatima", "Lieke", "Zoë"]
BOYS = ["Daan", "Sem", "Lucas", "Finn", "Levi", "Milan", "Bram", "Thijs", "Jesse", "Mohammed", "Ruben", "Luuk", "Gijs", "Stijn"]
NB = " "


def num(n):
    """12000 → 12.000（5 けたから点で区切る。4 けたはそのまま）"""
    n = int(n)
    s = str(abs(n))
    if len(s) >= 5:
        g = []
        while s:
            g.insert(0, s[-3:])
            s = s[:-3]
        s = ".".join(g)
    return ("−" if n < 0 else "") + s


def dec(v, places=None):
    if places is None:
        s = ("%.3f" % v).rstrip("0").rstrip(".")
    else:
        s = ("%." + str(places) + "f") % v
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    return ("−" if neg else "") + num(int(ip)) + ("," + fp if fp else "")


def eur(cents):
    """350 → € 3,50、1200 → € 12,00"""
    cents = int(cents)
    return "€%s%s,%02d" % (NB, num(cents // 100), cents % 100)


def u(v, unit):
    return "%s%s%s" % (num(v) if isinstance(v, int) else dec(v), NB, unit)


D.num = num


class Kids:
    def __init__(self, rnd):
        self.pool = [(n, "f") for n in GIRLS] + [(n, "m") for n in BOYS]
        rnd.shuffle(self.pool)
        self.i = 0

    def next(self):
        p = self.pool[self.i % len(self.pool)]
        self.i += 1
        return p

    def name(self):
        return self.next()[0]


def zij(g):
    return "zij" if g == "f" else "hij"


def Zij(g):
    return "Zij" if g == "f" else "Hij"


def haar(g):
    return "haar" if g == "f" else "zijn"


# ------------------------------------------------------------ getallen in woorden
_E = ["nul", "een", "twee", "drie", "vier", "vijf", "zes", "zeven", "acht", "negen", "tien", "elf", "twaalf",
      "dertien", "veertien", "vijftien", "zestien", "zeventien", "achttien", "negentien"]
_T = ["", "", "twintig", "dertig", "veertig", "vijftig", "zestig", "zeventig", "tachtig", "negentig"]


def woord(n):
    """345 → driehonderdvijfenveertig"""
    n = int(n)
    if n < 20:
        return _E[n]
    if n < 100:
        t, e = divmod(n, 10)
        if not e:
            return _T[t]
        return _E[e] + ("ën" if _E[e].endswith("e") else "en") + _T[t]
    if n < 1000:
        h, r = divmod(n, 100)
        return ("" if h == 1 else _E[h]) + "honderd" + (woord(r) if r else "")
    if n < 1000000:
        t, r = divmod(n, 1000)
        return ("" if t == 1 else woord(t)) + "duizend" + (woord(r) if r else "")
    raise ValueError(n)


# ------------------------------------------------------------ klok
UUR = ["twaalf", "een", "twee", "drie", "vier", "vijf", "zes", "zeven", "acht", "negen", "tien", "elf", "twaalf"]


def klok_woord(h, m):
    """'kwart over drie', 'half vier' (3.30), 'vijf voor half vier' (3.25), 'tien over half vier' (3.40)"""
    h12 = h % 12 or 12
    nx = UUR[h12 % 12 + 1]
    cur = UUR[h12]
    w = {0: cur + " uur", 5: "vijf over " + cur, 10: "tien over " + cur, 15: "kwart over " + cur,
         20: "tien voor half " + nx, 25: "vijf voor half " + nx, 30: "half " + nx, 35: "vijf over half " + nx,
         40: "tien over half " + nx, 45: "kwart voor " + nx, 50: "tien voor " + nx, 55: "vijf voor " + nx}
    return w[m]


def hm(h, m):
    return "%d.%02d uur" % (h, m)


# ------------------------------------------------------------ vragen
_NUM_RE = re.compile(r"^(.*?)(\d{1,3}(?:\.\d{3})*|\d+)([^\d]*)$")


def mcq(q, correct, cands, e, fill=True):
    """4 keuzes. Te weinig foute antwoorden: aanvullen met getallen in de buurt (fill=False → None)."""
    correct = str(correct)
    seen = {correct}
    pick = []
    for c in cands:
        if c is None:
            continue
        c = str(c)
        if c in seen or c == "":
            continue
        seen.add(c)
        pick.append(c)
        if len(pick) == 3:
            break
    if len(pick) < 3 and fill and "<" not in correct and "," not in correct:
        m = _NUM_RE.match(correct)
        if m:
            v = int(m.group(2).replace(".", ""))
            st = 1
            while v and v % (st * 10) == 0 and st < 100:
                st *= 10
            for d in (st, -st, 2 * st, -2 * st, 10 * st, 3 * st):
                nv = v + d
                if nv <= 0:
                    continue
                c = "%s%s%s" % (m.group(1), num(nv), m.group(3))
                if c not in seen:
                    seen.add(c)
                    pick.append(c)
                if len(pick) == 3:
                    break
    if len(pick) < 3:
        return None
    return {"q": q, "c": [correct] + pick, "a": 0, "e": e}


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>Voorbeeld</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>Antwoord: %s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist, extra=""):
    """body_html：Zo pak je het aan → Voorbeeld → Veelgemaakte fouten"""
    h = "<h2>Zo pak je het aan</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += extra
    h += "".join(examples)
    h += "<h2>Veelgemaakte fouten</h2>" + table(["Fout", "Goed"], mist)
    return h


plain_text = D.plain_text
GRADE_NAME = {"groep-%d" % g: "Groep %d" % g for g in range(1, 9)}
GRADE_NAME.update({"groep-1-2": "Groep 1–2", "klas-1": "Klas 1", "klas-2": "Klas 2", "klas-3": "Klas 3",
                   "wiskunde-a": "Wiskunde A", "wiskunde-b": "Wiskunde B"})
STD_URL_BV = {"wiskunde-a": "https://examenblad.nl/2026/havo/vakken/exacte-vakken/wiskunde-a-havo",
              "wiskunde-b": "https://examenblad.nl/2026/vakken/exacte-vakken/wiskunde"}
DOMAIN_BV = {"AT": "Algebra en tellen", "VB": "Verbanden", "VA": "Veranderingen", "ST": "Statistiek en kansrekening",
             "FG": "Functies, grafieken en vergelijkingen", "DI": "Differentiaal- en integraalrekening",
             "GF": "Goniometrische functies", "MC": "Meetkunde met coördinaten"}
STD_URL_VO = "https://slo.nl/publish/pages/22237/definitieve-conceptkerndoelen-rekenen-wiskunde-toelichtingsdocument_1.pdf"
DOMAIN_VO = {
    "G": "Getallen en grootheden",
    "A": "Algebra en vergelijkingen",
    "V": "Verhoudingen",
    "M": "Vorm en ruimte",
    "B": "Patronen en verbanden",
    "D": "Data en kans",
}


def make_unit(rnd, slug, dom, std_text, title, short_title, meta_desc, key_big, key_sub,
              body_html, faq, sets, sort, grade):
    sets = [{"title": t, "items": items} for t, items in sets]
    assert len(sets) == 5, slug
    allq = set()
    for s in sets:
        assert len(s["items"]) == 20, (slug, s["title"], len(s["items"]))
        for it in s["items"]:
            k = re.sub(r"\s+", " ", it["q"])
            assert k not in allq, ("duplicate question", slug, k)
            allq.add(k)
    balance(sets, rnd)
    gname = GRADE_NAME[grade]
    vo = grade.startswith("klas-")
    bv = grade.startswith("wiskunde-")
    dmap = DOMAIN_BV if bv else DOMAIN_VO if vo else DOMAIN
    url = STD_URL_BV[grade] if bv else STD_URL_VO if vo else STD_URL
    if bv:
        gl = gname[0].lower() + gname[1:]
        seo_title = "%s – %s havo/vwo: werkbladen met antwoorden" % (short_title, gl)
        code = "Examenprogramma %s havo/vwo · %s" % (gl, dmap[dom])
        tail = " (samenvatting van de examenprogramma’s %s havo en vwo, examenblad.nl)" % gl
    elif vo:
        seo_title = "%s %s: wiskundewerkbladen met antwoorden" % (short_title, gname.lower())
        code = "Kerndoelen rekenen-wiskunde onderbouw vo · %s" % dmap[dom]
        tail = " (samenvatting van de conceptkerndoelen rekenen-wiskunde voor de onderbouw van het voortgezet onderwijs, SLO, %s)" % gname.lower()
    else:
        seo_title = "%s %s: rekenwerkbladen met antwoorden" % (short_title, gname.lower())
        code = "Kerndoelen rekenen-wiskunde · %s" % dmap[dom]
        tail = " (samenvatting van de kerndoelen rekenen-wiskunde voor het primair onderwijs, SLO, %s)" % gname.lower()
    title, seo_title, short_title, meta_desc, key_big, key_sub = map(plain_text, (title, seo_title, short_title, meta_desc, key_big, key_sub))
    assert len(title) <= 70 and len(key_big) <= 40 and len(key_sub) <= 70, (slug, title, key_big, key_sub)
    write_unit("nl", "rekenen", grade, {
        "slug": slug, "title": title, "seo_title": seo_title, "short_title": short_title,
        "domain": dmap[dom], "standard_code": code, "standard_url": url,
        "standard_text": std_text + tail,
        "meta_desc": meta_desc, "key_big": key_big, "key_sub": key_sub,
        "body_html": body_html, "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


# ------------------------------------------------------------ plaatjes
wrap = D.wrap


def getallenlijn(lo, hi, step, marks=(), labels=None, every=None, width=460):
    return D.zahlenstrahl(lo, hi, step, marks, labels, "getallenlijn", every, width)


def mab(h, t, e):
    return D.dienes(h, t, e, label="%d honderdtallen, %d tientallen, %d eenheden" % (h, t, e))


def staaf(data, unit_label="", step=None):
    return D.saeulen(data, unit_label, "staafdiagram", step)


def onder_elkaar(rows, op="+", result=None):
    return D.schriftlich(rows, op, None, "cijferen onder elkaar", result)


def klok(h, m, size=170):
    from tw_common import clock as _clock
    return _clock(h, m, size, label="klok met wijzers")
