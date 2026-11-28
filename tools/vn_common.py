# -*- coding: utf-8 -*-
"""
Việt Nam / Toán (Chương trình giáo dục phổ thông 2018, Thông tư 32/2018/TT-BGDĐT) の共通部品。
単元の順は SGK Toán «Kết nối tri thức với cuộc sống»。de_common の上に作る。
・文はベトナム語。子ども向けに短い文、「em」で話しかける
・数: 4 けたまではそのまま（4536）、5 けた以上はノーブレークスペースで区切る（10 000、125 600）。小数はコンマ（2,5）
・記号: 3 × 4、12 : 3（SGK と同じ）、17 : 5 = 3 (dư 2)
・お金: 5000 đồng、20 000 đồng
・HTML の属性はシングルクォート、バックスラッシュなし
"""
import random
import re
import de_common as D
from ws_common import (fig, svg_wrap, text, line, balance, write_unit, fr,   # noqa: F401
                       GREEN, FILL, GRAY, INK, RED, BLUE, FONT)

UPDATED = "2026-11-29"
STD_URL = "https://thuvienphapluat.vn/van-ban/Giao-duc/Thong-tu-32-2018-TT-BGDDT-Chuong-trinh-giao-duc-pho-thong-403454.aspx"
DOMAIN_TH = {   # Tiểu học
    "S": "Số và phép tính",
    "H": "Hình học và đo lường",
    "T": "Một số yếu tố thống kê và xác suất",
}
DOMAIN_THCS = {
    "S": "Số và đại số",
    "H": "Hình học và đo lường",
    "T": "Thống kê và xác suất",
}
DOMAIN_THPT = {
    "S": "Đại số và một số yếu tố giải tích",
    "H": "Hình học và đo lường",
    "T": "Thống kê và xác suất",
}
NAMES = ["An", "Bình", "Chi", "Dũng", "Hà", "Hải", "Hoa", "Hùng", "Lan", "Linh", "Mai", "Minh", "Nam", "Ngọc",
         "Phong", "Quân", "Tâm", "Thảo", "Trang", "Tú", "Việt", "Yến", "Khoa", "My", "Huy", "Nga", "Long", "Hằng"]
NB = " "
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
    """4536、10 000、125 600（5 けた以上はノーブレークスペース）。
    ほかの国の部品（tr_common など）が de_common.num を書きかえても影響を受けない"""
    n = int(n)
    s = str(abs(n))
    if len(s) >= 5:
        g = []
        while s:
            g.insert(0, s[-3:])
            s = s[:-3]
        s = "\u00a0".join(g)
    return ("−" if n < 0 else "") + s


def dec(v, places=None):
    """2,5 / 0,25"""
    if places is None:
        s = ("%.4f" % v).rstrip("0").rstrip(".")
    else:
        s = ("%." + str(places) + "f") % v
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    return ("−" if neg else "") + num(int(ip)) + ("," + fp if fp else "")


def dong(n):
    return num(n) + NB + "đồng"


def u(v, unit):
    return "%s%s%s" % (num(v) if isinstance(v, int) else v, NB, unit)


W1 = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]


def _two(n, inner):
    t, o = divmod(n, 10)
    if t == 0:
        if o == 0:
            return ""
        return ("linh " + W1[o]) if inner else W1[o]
    if t == 1:
        return "mười" + ("" if o == 0 else " lăm" if o == 5 else " " + W1[o])
    s = W1[t] + " mươi"
    if o == 0:
        return s
    return s + " " + ("mốt" if o == 1 else "tư" if o == 4 else "lăm" if o == 5 else W1[o])


def _three(n, full):
    """full: 先頭の組でないとき（không trăm を付ける）"""
    h, r = divmod(n, 100)
    if h == 0 and not full:
        return _two(r, False)
    s = W1[h] + " trăm"
    if r:
        s += " " + _two(r, True)
    return s


def doc(n):
    """số → chữ: 4007 → bốn nghìn không trăm linh bảy"""
    n = int(n)
    if n == 0:
        return "không"
    groups = []
    while n:
        groups.insert(0, n % 1000)
        n //= 1000
    names = ["", " nghìn", " triệu", " tỉ"]
    out = []
    k = len(groups)
    for i, g in enumerate(groups):
        if g == 0:
            continue
        out.append(_three(g, i > 0) + names[k - 1 - i])
    return " ".join(out)


def cap(s):
    return s[:1].upper() + s[1:]


# de_common の絵（数直線・棒グラフ）は D.num を使う（同じ書き方なのでそのまま）


# ------------------------------------------------------------ questions
def mcq(q, correct, cands, e, neg=False):
    return D.mcq(q, correct, cands, e, neg)


pick_unique = D.pick_unique
mix = D.mix
table = D.table
plain_text = D.plain_text


def example(q, steps, answer):
    return ("<div class='sn-ex'><span class='sn-ex-t'>Ví dụ</span><p class='sn-ex-q'>%s</p>%s"
            "<p class='sn-ex-a'>Trả lời: %s</p></div>" % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in steps), answer))


def lesson(think, examples, mist, extra=""):
    """body_html：Cách làm → Ví dụ → Lỗi thường gặp"""
    h = "<h2>Cách làm</h2>" + "".join("<p>%s</p>" % t for t in think)
    h += extra
    h += "".join(example(*e) if isinstance(e, tuple) else e for e in examples)
    h += "<h2>Lỗi thường gặp</h2>" + table(["Lỗi thường gặp", "Cách đúng"], mist)
    return h


def grade_no(grade):
    return int(grade.split("-")[1])


def domain_of(grade):
    n = grade_no(grade)
    return DOMAIN_TH if n <= 5 else (DOMAIN_THCS if n <= 9 else DOMAIN_THPT)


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
    n = grade_no(grade)
    seo_title = "%s lớp %d: phiếu bài tập Toán có đáp án" % (short_title, n)
    title, seo_title, short_title, meta_desc, key_big, key_sub = map(plain_text, (title, seo_title, short_title, meta_desc, key_big, key_sub))
    assert len(title) <= 60 and len(key_big) <= 50 and len(key_sub) <= 95, (slug, title, key_big, key_sub)
    dm = domain_of(grade)
    write_unit("vn", "toan", grade, {
        "slug": slug, "title": title, "seo_title": seo_title, "short_title": short_title,
        "domain": dm[dom], "standard_code": "Lớp %d · %s" % (n, dm[dom]), "standard_url": STD_URL,
        "standard_text": std_text + " (tóm tắt yêu cầu cần đạt của Chương trình môn Toán, GDPT 2018)",
        "meta_desc": meta_desc, "key_big": key_big, "key_sub": key_sub,
        "body_html": body_html, "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


# ------------------------------------------------------------ pictures
wrap = D.wrap


def pic(svg, label, lg=False):
    """svg の aria-label をベトナム語にして figure に入れる"""
    if svg.startswith("<div class='qfig'>") or svg.startswith("<figure"):
        svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label.replace("'", "’"), svg, count=1)
        if lg and "data-pf" not in svg:
            svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
        return svg
    svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label.replace("'", "’"), svg, count=1)
    if lg:
        svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
    return fig(svg)


def tia_so(lo, hi, step, marks=(), labels=None, every=None, width=460):
    """tia số（数直線）"""
    return pic(D.zahlenstrahl(lo, hi, step, marks, labels, "tia số", every, width), "tia số", lg=True)


def bang_hang(digits, heads):
    """bảng hàng（位の表）: heads = ['Trăm', 'Chục', 'Đơn vị']"""
    return ("<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr>%s</tr></thead>"
            "<tbody><tr>%s</tr></tbody></table>" % ("".join("<th>%s</th>" % c for c in heads),
                                                   "".join("<td style='text-align:center;min-width:40px'>%s</td>" % c for c in digits)))


def khoi(h, z, e):
    """hình vuông trăm, thanh chục, khối đơn vị"""
    return pic(D.dienes(h, z, e), "%d trăm, %d chục, %d đơn vị" % (h, z, e))


def bieu_do_cot(data, unit_label="", step=None):
    return pic(D.saeulen(data, unit_label, "biểu đồ cột", step), "biểu đồ cột", lg=True)


def dong_ho(h, m, size=170):
    from tw_common import clock as _clock
    return pic(_clock(h, m, size, label="đồng hồ"), "đồng hồ chỉ %d giờ %d phút" % (h, m))


def dat_tinh(rows, op="+", result=None):
    """đặt tính rồi tính（筆算）"""
    return pic(D.schriftlich(rows, "−" if op == "-" else op, result=result), "phép tính đặt theo cột dọc")


# tờ tiền Việt Nam（紙幣。色はおおよその色）
NOTE_COLOR = {100: "#c7a98f", 200: "#d4b483", 500: "#9fc0b0", 1000: "#c9b38a", 2000: "#b9a27e", 5000: "#a7c3d8", 10000: "#d9c37a", 20000: "#8fb0d6",
              50000: "#e0a3b5", 100000: "#9cc79a", 200000: "#d69a7e", 500000: "#9fd0d8"}


def tien_svg(notes):
    """notes: [mệnh giá]（左から順に並べる、1 行に 4 枚）"""
    s = []
    W, H, gx, gy = 120, 58, 10, 10
    for i, v in enumerate(notes):
        x, y = 6 + (i % 4) * (W + gx), 6 + (i // 4) * (H + gy)
        s.append("<rect x='%d' y='%d' width='%d' height='%d' rx='5' fill='%s' stroke='%s' stroke-width='1.5'/>"
                 % (x, y, W, H, NOTE_COLOR[v], INK))
        s.append("<rect x='%d' y='%d' width='%d' height='%d' rx='3' fill='none' stroke='#ffffff' stroke-width='1.2'/>"
                 % (x + 5, y + 5, W - 10, H - 10))
        s.append(text(x + W / 2, y + 28, num(v), 17))
        s.append(text(x + W / 2, y + 46, "đồng", 11, weight=600))
    rows = (len(notes) + 3) // 4
    cols = min(4, len(notes))
    return pic(svg_wrap(12 + cols * (W + gx) - gx, 12 + rows * (H + gy) - gy, "".join(s), "tiền"),
               "các tờ tiền: " + ", ".join(dong(v) for v in notes))
