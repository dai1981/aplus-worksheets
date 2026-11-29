# -*- coding: utf-8 -*-
"""
ประเทศไทย / คณิตศาสตร์（หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560、単元の順は สสวท. の教科書）の共通部品。
de_common の上に作る。
・文はタイ語。子ども向けに短い文
・数: 1,000 以上はカンマ（4,536、125,600）、小数は点（2.5）。お金は 25 บาท・50 สตางค์。時刻は 9.30 น.
・記号: 3 × 4、12 ÷ 3、17 ÷ 5 = 3 เศษ 2
・物の数え方は「名詞 数 類別詞」（ส้ม 5 ผล）
・HTML の属性はシングルクォート、バックスラッシュなし
"""
import random
import re
import de_common as D
from ws_common import (fig, svg_wrap, text, line, balance, write_unit, fr,   # noqa: F401
                       GREEN, FILL, GRAY, INK, RED, BLUE, FONT)

UPDATED = "2026-11-29"
STD_URL = "https://www.ipst.ac.th/curriculum"
DOMAIN = {
    "N": "จำนวนและพีชคณิต",
    "M": "การวัดและเรขาคณิต",
    "S": "สถิติและความน่าจะเป็น",
}
STRAND = {"N": "สาระที่ 1", "M": "สาระที่ 2", "S": "สาระที่ 3"}
NAMES = ["กานต์", "ก้อง", "ข้าวหอม", "ชมพู่", "ต้นกล้า", "น้ำฝน", "ปิติ", "พลอย", "ฟ้าใส", "ภูมิ", "มะลิ", "วิน", "ใบเตย", "เก่ง",
         "แก้ว", "ดาว", "ภูผา", "เมฆ", "มานะ", "ชูใจ", "วีระ", "ดวงแก้ว", "ต้นน้ำ", "ปลายฟ้า", "ขิม", "ป่าน"]
NB = " "
R = random.Random(0)


def seed(s):
    global R
    R = random.Random(s)
    return R


def ri(a, b):
    return R.randint(a, b)


def ch(xs):
    return R.choice(list(xs))


def name():
    return ch(NAMES)


def two_names():
    a = name()
    b = name()
    while b == a:
        b = name()
    return a, b


# ------------------------------------------------------------ numbers
def num(n):
    """4,536、125,600（1,000 以上はカンマ）"""
    n = int(n)
    return ("−" if n < 0 else "") + "{:,}".format(abs(n))


def dec(v, places=None):
    """2.5 / 0.25 / 1,250.75"""
    if places is None:
        s = ("%.4f" % v).rstrip("0").rstrip(".")
    else:
        s = ("%." + str(places) + "f") % v
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    return ("−" if neg else "") + num(int(ip)) + ("." + fp if fp else "")


def baht(n):
    return num(n) + " บาท"


def u(v, unit):
    return "%s %s" % (num(v) if isinstance(v, int) else v, unit)


def hm(h, m):
    """9.30 น.、13.05 น."""
    return "%d.%02d น." % (h, m)


W1 = ["ศูนย์", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
UNITS_TH = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน"]


def _below_million(n):
    s = str(n)
    out = []
    L = len(s)
    for i, c in enumerate(s):
        d = int(c)
        pos = L - 1 - i
        if d == 0:
            continue
        if pos == 1:
            out.append("สิบ" if d == 1 else ("ยี่สิบ" if d == 2 else W1[d] + "สิบ"))
        elif pos == 0:
            out.append("เอ็ด" if d == 1 and L > 1 else W1[d])
        else:
            out.append(W1[d] + UNITS_TH[pos])
    return "".join(out)


def say(n):
    """จำนวน → ตัวหนังสือ: 4,007 → สี่พันเจ็ด、21 → ยี่สิบเอ็ด、101 → หนึ่งร้อยเอ็ด"""
    n = int(n)
    if n == 0:
        return "ศูนย์"
    if n < 1000000:
        return _below_million(n)
    m, r = divmod(n, 1000000)
    return say(m) + "ล้าน" + (_below_million(r) if r else "")


TH_DIGITS = "๐๑๒๓๔๕๖๗๘๙"


def thai_digits(n):
    return "".join(TH_DIGITS[int(c)] if c.isdigit() else c for c in num(n))


# ------------------------------------------------------------ questions
def mcq(q, correct, cands, e, neg=False):
    """誤答が 3 つそろわないときは None（作り直し）"""
    try:
        return D.mcq(q, correct, cands, e, neg)
    except AssertionError:
        return None


pick_unique = D.pick_unique
mix = D.mix
table = D.table
plain_text = D.plain_text


def named(f, n):
    f.__name__ = n
    return f


def bank(rows, nm="bank"):
    """[(問題, 正解, [誤答 3], 解説)] から 1 問ずつ"""
    def mk():
        q, a, w, e = ch(rows)
        return mcq(q, a, w, e)
    return named(mk, nm)


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>ตัวอย่าง</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>ตอบ: %s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist, extra=""):
    """body_html：วิธีคิด → ตัวอย่าง → ข้อผิดพลาดที่พบบ่อย"""
    h = "<h2>วิธีคิด</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += extra
    h += "".join(example(*e) if isinstance(e, tuple) else e for e in examples)
    h += "<h2>ข้อผิดพลาดที่พบบ่อย</h2>" + table(["ข้อผิดพลาดที่พบบ่อย", "วิธีที่ถูกต้อง"], mist)
    return h


GRADE_NAME = {"prathom": "ป.", "matthayom": "ม."}


def gshort(grade):
    k, n = grade.rsplit("-", 1)
    return GRADE_NAME[k] + n


def glong(grade):
    k, n = grade.rsplit("-", 1)
    return ("ประถมศึกษาปีที่ " if k == "prathom" else "มัธยมศึกษาปีที่ ") + n


_BIG = re.compile(r"(?<![\d.,/])(\d{4,})(?![\d,]|\.\d)")


def commas(html):
    """タグと SVG の外の 4 けた以上の整数にカンマを付ける（文中の書き忘れを直す）"""
    out = []
    for part in re.split(r"(<svg.*?</svg>|<[^>]+>)", html, flags=re.S):
        if part.startswith("<"):
            out.append(part)
        else:
            out.append(_BIG.sub(lambda m: num(int(m.group(1))), part))
    return "".join(out)


def make_unit(rnd, slug, dom, std_text, title, short_title, meta_desc, key_big, key_sub,
              body_html, faq, sets, sort, grade):
    sets = [{"title": t, "items": items} for t, items in sets]
    for st in sets:
        for it in st["items"]:
            it["q"], it["e"] = commas(it["q"]), commas(it["e"])
            it["c"] = [commas(c) for c in it["c"]]
    assert len(sets) == 5, slug
    allq = set()
    for s in sets:
        assert len(s["items"]) == 20, (slug, s["title"], len(s["items"]))
        for it in s["items"]:
            k = re.sub(r"\s+", " ", it["q"])
            assert k not in allq, ("duplicate question", slug, k)
            allq.add(k)
    balance(sets, rnd)
    g = gshort(grade)
    seo_title = "%s %s – แบบฝึกหัดคณิตศาสตร์พร้อมเฉลย" % (short_title, g)
    title, seo_title, short_title, meta_desc, key_big, key_sub = map(plain_text, (title, seo_title, short_title, meta_desc, key_big, key_sub))
    assert len(title) <= 60 and len(key_big) <= 50 and len(key_sub) <= 95, (slug, title, key_big, key_sub)
    write_unit("th", "math", grade, {
        "slug": slug, "title": title, "seo_title": seo_title, "short_title": short_title,
        "domain": DOMAIN[dom], "standard_code": "%s · %s" % (g, DOMAIN[dom]), "standard_url": STD_URL,
        "standard_text": std_text + " (สรุปจากตัวชี้วัดและสาระการเรียนรู้แกนกลาง กลุ่มสาระการเรียนรู้คณิตศาสตร์ ฉบับปรับปรุง พ.ศ. 2560 ชั้น%s)" % glong(grade),
        "meta_desc": meta_desc, "key_big": key_big, "key_sub": key_sub,
        "body_html": body_html, "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


# ------------------------------------------------------------ pictures
wrap = D.wrap


def pic(svg, label, lg=False):
    """svg の aria-label をタイ語にして figure に入れる"""
    if svg.startswith("<div class='qfig'>") or svg.startswith("<figure"):
        svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label.replace("'", "’"), svg, count=1)
        if lg and "data-pf" not in svg:
            svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
        return svg
    svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label.replace("'", "’"), svg, count=1)
    if lg:
        svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
    return fig(svg)


def numline(lo, hi, step, marks=(), labels=None, every=None, width=460):
    """เส้นจำนวน（数直線）"""
    return pic(D.zahlenstrahl(lo, hi, step, marks, labels, "เส้นจำนวน", every, width), "เส้นจำนวน", lg=True)


def place_table(digits, heads):
    """ตารางหลัก（位の表）: heads = ['หลักร้อย', 'หลักสิบ', 'หลักหน่วย']"""
    return ("<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr>%s</tr></thead>"
            "<tbody><tr>%s</tr></tbody></table>" % ("".join("<th>%s</th>" % c for c in heads),
                                                   "".join("<td style='text-align:center;min-width:40px'>%s</td>" % c for c in digits)))


def blocks(h, z, e):
    return pic(D.dienes(h, z, e), "%d ร้อย %d สิบ %d หน่วย" % (h, z, e))


def bar_chart(data, unit_label="", step=None):
    return pic(D.saeulen(data, unit_label, "แผนภูมิแท่ง", step), "แผนภูมิแท่ง", lg=True)


def clock(h, m, size=170):
    from tw_common import clock as _clock
    return pic(_clock(h, m, size, label="นาฬิกา"), "นาฬิกาบอกเวลา %d.%02d น." % (h, m))


def column(rows, op="+", result=None):
    """การบวก ลบ คูณ ในแนวตั้ง（筆算）"""
    return pic(D.schriftlich(rows, "−" if op == "-" else op, result=result), "การคำนวณในแนวตั้ง")


def fq(f):
    """Fraction → 分数の HTML（整数ならそのまま）"""
    from fractions import Fraction as F
    f = F(f)
    if f.denominator == 1:
        return num(f.numerator)
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (f.numerator, f.denominator)


def frac(a, b):
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (a, b)


def mixed(w, a, b):
    """จำนวนคละ 2 1/3"""
    return "%d%s%s" % (w, NB, frac(a, b))


# ธนบัตรและเหรียญไทย（色はおおよその色）
MONEY_COLOR = {1: "#d9d9d9", 2: "#e6c35c", 5: "#d9d9d9", 10: "#e6c35c", 20: "#9cc79a", 50: "#8fb0d6", 100: "#e08f8f", 500: "#c3a4d6", 1000: "#c9b38a"}


def money_svg(items):
    """items: [ราคา]（1・2・5・10 はเหรียญ、20 以上はธนบัตร。左から順に）"""
    s = []
    x, y, rowh = 6, 6, 0
    for v in items:
        if v <= 10:
            r = 26 if v in (5, 10) else 22
            if x + 2 * r > 560:
                x, y = 6, y + rowh + 10
                rowh = 0
            cx, cy = x + r, y + r
            s.append("<circle cx='%d' cy='%d' r='%d' fill='%s' stroke='%s' stroke-width='1.5'/>" % (cx, cy, r, MONEY_COLOR[v], INK))
            if v == 10:
                s.append("<circle cx='%d' cy='%d' r='%d' fill='#d9d9d9' stroke='%s' stroke-width='1'/>" % (cx, cy, r - 9, INK))
            s.append(text(cx, cy + 6, str(v), 16))
            x += 2 * r + 10
            rowh = max(rowh, 2 * r)
        else:
            W, H = 112, 56
            if x + W > 560:
                x, y = 6, y + rowh + 10
                rowh = 0
            s.append("<rect x='%d' y='%d' width='%d' height='%d' rx='5' fill='%s' stroke='%s' stroke-width='1.5'/>" % (x, y, W, H, MONEY_COLOR[v], INK))
            s.append("<rect x='%d' y='%d' width='%d' height='%d' rx='3' fill='none' stroke='#ffffff' stroke-width='1.2'/>" % (x + 5, y + 5, W - 10, H - 10))
            s.append(text(x + W / 2, y + 27, num(v), 17))
            s.append(text(x + W / 2, y + 45, "บาท", 11, weight=600))
            x += W + 10
            rowh = max(rowh, H)
    w = 560 if y > 6 else x
    return pic(svg_wrap(max(w, 60), y + rowh + 6, "".join(s), "เงิน"), "เงิน: " + ", ".join(baht(v) for v in items), lg=len(items) > 3)
