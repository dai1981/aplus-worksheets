# -*- coding: utf-8 -*-
"""
Polska（podstawa programowa kształcenia ogólnego dla szkoły podstawowej, Dz.U. 2026 poz. 378）の単元生成の共通部品。
de_common の絵の部品の上に作る（nl_common と同じ形）。
・文はポーランド語。子ども向けに短い文、現在形（過去形は性で変わるので使わない）
・数: 4 けたはそのまま（4536）、5 けた以上はノーブレークスペースで区切る（12 000）。小数はコンマ（2,5）
・記号: 3 · 4、12 : 3、17 : 5 = 3 r. 2
・お金: 3,50 zł、45 gr
・時刻: 8:15
・名詞の数: pl(n, "jabłko", "jabłka", "jabłek")
"""
import re
import de_common as D
from ws_common import (fig, svg_wrap, text, line, balance, write_unit, fr,   # noqa: F401
                       GREEN, FILL, GRAY, INK, RED, BLUE, FONT)
from de_common import pick_unique, mix  # noqa: F401

UPDATED = "2026-11-29"
STD_URL = "https://eli.gov.pl/eli/DU/2026/378/ogl/pol/pdf"
STD_URL_LO = "https://eli.gov.pl/eli/DU/2024/1019/ogl/pol/pdf"   # podstawa programowa dla liceum (Dz.U. 2018 poz. 467, zmiana Dz.U. 2024 poz. 1019)
DOMAIN = {
    "L": "Liczby i działania",
    "U": "Ułamki i procenty",
    "A": "Wyrażenia algebraiczne i równania",
    "G": "Geometria",
    "M": "Miary i obliczenia praktyczne",
    "D": "Dane i prawdopodobieństwo",
    "F": "Funkcje",
    "T": "Trygonometria",
    "C": "Ciągi",
}
GIRLS = ["Zuzia", "Julia", "Zosia", "Hania", "Maja", "Lena", "Ala", "Ola", "Laura", "Amelia", "Nina", "Kasia", "Basia", "Ewa"]
BOYS = ["Antek", "Janek", "Kuba", "Franek", "Olek", "Szymon", "Filip", "Mikołaj", "Wojtek", "Kacper", "Staś", "Tomek", "Igor", "Bartek"]
NB = " "


def num(n):
    """12000 → 12 000（5 けたから空白で区切る。4 けたはそのまま）"""
    n = int(n)
    s = str(abs(n))
    if len(s) >= 5:
        g = []
        while s:
            g.insert(0, s[-3:])
            s = s[:-3]
        s = NB.join(g)
    return ("−" if n < 0 else "") + s


def dec(v, places=None):
    if places is None:
        s = ("%.4f" % v).rstrip("0").rstrip(".")
    else:
        s = ("%." + str(places) + "f") % v
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    r = num(int(ip)) + ("," + fp if fp else "")
    return ("−" if neg and r.strip("0,") else "") + r


def zl(gr):
    """350 → 3,50 zł、1200 → 12 zł、45 → 45 gr"""
    gr = int(gr)
    if gr < 100:
        return "%d%sgr" % (gr, NB)
    if gr % 100 == 0:
        return "%s%szł" % (num(gr // 100), NB)
    return "%s,%02d%szł" % (num(gr // 100), gr % 100, NB)


def u(v, unit):
    return "%s%s%s" % (num(v) if isinstance(v, int) else dec(v), NB, unit)


def pl(n, f1, f2, f5):
    """1 jabłko, 2 jabłka, 5 jabłek, 22 jabłka, 12 jabłek"""
    n = abs(int(n))
    if n == 1:
        return f1
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return f2
    return f5


def npl(n, f1, f2, f5):
    return "%s%s%s" % (num(n), NB, pl(n, f1, f2, f5))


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


# ------------------------------------------------------------ liczby słownie
_J = ["zero", "jeden", "dwa", "trzy", "cztery", "pięć", "sześć", "siedem", "osiem", "dziewięć", "dziesięć", "jedenaście", "dwanaście",
      "trzynaście", "czternaście", "piętnaście", "szesnaście", "siedemnaście", "osiemnaście", "dziewiętnaście"]
_D = ["", "", "dwadzieścia", "trzydzieści", "czterdzieści", "pięćdziesiąt", "sześćdziesiąt", "siedemdziesiąt", "osiemdziesiąt", "dziewięćdziesiąt"]
_S = ["", "sto", "dwieście", "trzysta", "czterysta", "pięćset", "sześćset", "siedemset", "osiemset", "dziewięćset"]


def _w999(n):
    out = []
    h, r = divmod(n, 100)
    if h:
        out.append(_S[h])
    if r >= 20:
        out.append(_D[r // 10])
        if r % 10:
            out.append(_J[r % 10])
    elif r:
        out.append(_J[r])
    return out


def slownie(n):
    """345 → trzysta czterdzieści pięć、12 500 → dwanaście tysięcy pięćset"""
    n = int(n)
    if n == 0:
        return "zero"
    out = []
    t, r = divmod(n, 1000)
    if t >= 1000:
        raise ValueError(n)
    if t:
        if t == 1:
            out.append("tysiąc")
        else:
            out += _w999(t) + [pl(t, "tysiąc", "tysiące", "tysięcy")]
    out += _w999(r)
    return " ".join(out)


# ------------------------------------------------------------ czas
def hm(h, m):
    return "%d:%02d" % (h, m)


# ------------------------------------------------------------ pytania
_NUM_RE = re.compile(r"^(.*?)(\d{1,3}(?: \d{3})*|\d+)([^\d]*)$")


def mcq(q, correct, cands, e, fill=True):
    """4 odpowiedzi. Za mało błędnych: dopełnić liczbami w pobliżu (fill=False → None)."""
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
            v = int(m.group(2).replace(NB, ""))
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


def table(head, rows):
    h = "".join("<th>%s</th>" % c for c in head)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return ("<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead>"
            "<tbody>%s</tbody></table></div>" % (h, b))


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>Przykład</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>Odpowiedź: %s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist, extra=""):
    """body_html：Jak to zrobić → Przykład → Częste błędy"""
    h = "<h2>Jak to zrobić</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += extra
    h += "".join(examples)
    h += "<h2>Częste błędy</h2>" + table(["Błąd", "Tak jest dobrze"], mist)
    return h


plain_text = D.plain_text
GRADE_NAME = {"klasa-%d" % g: "Klasa %d" % g for g in range(1, 9)}
GRADE_NAME.update({"liceum-%d" % g: "Liceum, klasa %d" % g for g in range(1, 5)})
STAGE = {g: ("edukacja wczesnoszkolna, klasy I–III" if g <= 3 else "II etap edukacyjny, klasy IV–VIII") for g in range(1, 9)}
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}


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
    g = int(grade.split("-")[1])
    if grade.startswith("liceum-"):
        seo_title = "%s – matematyka, liceum klasa %d: karty pracy z odpowiedziami" % (short_title, g)
        code = "Podstawa programowa, matematyka (liceum, zakres podstawowy) · %s" % DOMAIN[dom]
        tail = " (streszczenie wymagań podstawy programowej kształcenia ogólnego dla liceum ogólnokształcącego, matematyka, zakres podstawowy)"
        url = STD_URL_LO
    else:
        seo_title = "%s – matematyka, klasa %d: karty pracy z odpowiedziami" % (short_title, g)
        code = "Podstawa programowa, matematyka · %s" % DOMAIN[dom]
        if g <= 3:
            code = "Podstawa programowa, edukacja matematyczna · %s" % DOMAIN[dom]
        tail = " (streszczenie wymagań podstawy programowej kształcenia ogólnego, %s, klasa %s)" % (STAGE[g], ROMAN[g])
        url = STD_URL
    title, seo_title, short_title, meta_desc, key_big, key_sub = map(plain_text, (title, seo_title, short_title, meta_desc, key_big, key_sub))
    assert len(title) <= 70 and len(key_big) <= 40 and len(key_sub) <= 70, (slug, title, key_big, key_sub)
    write_unit("pl", "matematyka", grade, {
        "slug": slug, "title": title, "seo_title": seo_title, "short_title": short_title,
        "domain": DOMAIN[dom], "standard_code": code, "standard_url": url,
        "standard_text": std_text + tail,
        "meta_desc": meta_desc, "key_big": key_big, "key_sub": key_sub,
        "body_html": body_html, "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


# ------------------------------------------------------------ obrazki
wrap = D.wrap


def os_liczbowa(lo, hi, step, marks=(), labels=None, every=None, width=460):
    return D.zahlenstrahl(lo, hi, step, marks, labels, "oś liczbowa", every, width)


def klocki(h, t, e):
    return D.dienes(h, t, e, label="%d setki, %d dziesiątki, %d jedności" % (h, t, e))


def slupki(data, unit_label="", step=None):
    return D.saeulen(data, unit_label, "diagram słupkowy", step)


def pisemnie(rows, op="+", result=None):
    return D.schriftlich(rows, op, None, "działanie pisemne", result)


def zegar(h, m, size=170):
    from tw_common import clock as _clock
    return _clock(h, m, size, label="zegar ze wskazówkami")
