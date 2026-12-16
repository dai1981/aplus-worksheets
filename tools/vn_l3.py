# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 3（SGK Toán 3 Kết nối tri thức với cuộc sống の順）。
1000 → 10 000 → 100 000。九九（2〜9 の段）、余りのある割り算、二段階の文章題、計算の順序、周の長さと面積（cm²）。
"""
import math
import k_pics as P
from vn_common import (ri, ch, name, two_names, num, doc, cap, mcq, pic, tia_so, dong_ho, dat_tinh, khoi, tien_svg,
                       svg_wrap, text, line, INK, GREEN, RED, FILL, BLUE, NB, dong)
from vn_p import (named, add, sub, missing_add, missing_sub, compare_expr, word_add, word_sub, thing, carries, borrows,
                  mul, div, div_rem, find_factor, word_mul, word_div, place_value, expand, doc_so, compare_big, lam_tron)
from vn_l1 import U, VAT, KINDS, v, ns, R_sample, m_dau, m_lon_nhat, m_xep, tl, THU
from vn_l2 import (_bank_h, m_bang_nhan, m_bang_chia, m_nhom_nhan, m_chia_deu, m_cot3, m_knxr, THANG, m_gio_phut, poly_svg)


def bank(rows):
    return _bank_h(rows)


# ------------------------------------------------------------ 1. Tìm thành phần trong phép cộng, phép trừ
def m_tim_tp():
    k = ri(0, 2)
    a, b = ri(100, 600), ri(50, 399)
    s = a + b
    if s > 999:
        return None
    if k == 0:
        return mcq("Tìm số hạng chưa biết: ? + %d = %d" % (b, s), num(a), [num(s + b), num(a + 10), num(a - 10), num(a + 1)],
                   "Muốn tìm số hạng chưa biết, lấy tổng trừ số hạng đã biết: %d − %d = %d." % (s, b, a))
    if k == 1:
        return mcq("Tìm số bị trừ: ? − %d = %d" % (b, a), num(s), [num(a - b) if a > b else num(b - a), num(s + 10), num(s - 10), num(s + 1)],
                   "Muốn tìm số bị trừ, lấy hiệu cộng với số trừ: %d + %d = %d." % (a, b, s))
    return mcq("Tìm số trừ: %d − ? = %d" % (s, a), num(b), [num(s + a), num(b + 10), num(b - 10), num(b + 1)],
               "Muốn tìm số trừ, lấy số bị trừ trừ đi hiệu: %d − %d = %d." % (s, a, b))


def m_tim_tp_bai():
    A = name()
    k = ri(0, 1)
    a, b = ri(120, 500), ri(30, 300)
    if k == 0:
        return mcq("%s nghĩ ra một số. Lấy số đó cộng với %d thì được %d. Hỏi %s nghĩ ra số nào?" % (A, b, a + b, A), num(a),
                   [num(a + 2 * b), num(a + 10), num(a - 1)], "Số cần tìm: %d − %d = %d." % (a + b, b, a))
    return mcq("%s nghĩ ra một số. Lấy số đó trừ đi %d thì được %d. Hỏi %s nghĩ ra số nào?" % (A, b, a, A), num(a + b),
               [num(a - b) if a > b else num(b - a), num(a + b + 10), num(a + b - 1)], "Số cần tìm: %d + %d = %d." % (a, b, a + b))


def u1():
    return U("tim-thanh-phan-trong-phep-cong-phep-tru", "S",
             "Ôn tập các số và phép cộng, phép trừ trong phạm vi 1000; tìm số hạng, số bị trừ, số trừ chưa biết.",
             "Tìm thành phần trong phép cộng, phép trừ", "Tìm số hạng, số bị trừ, số trừ",
             "Phiếu bài tập Toán lớp 3: ôn tập cộng trừ trong phạm vi 1000, tìm số hạng, số bị trừ, số trừ chưa biết. 100 câu có đáp án.",
             "Tìm số hạng: lấy tổng trừ số hạng kia", "Số bị trừ = hiệu + số trừ; số trừ = số bị trừ − hiệu.",
             ["Số hạng + số hạng = tổng. Muốn tìm một số hạng, lấy tổng trừ số hạng kia.",
              "Số bị trừ − số trừ = hiệu. Muốn tìm số bị trừ, lấy hiệu cộng với số trừ.",
              "Muốn tìm số trừ, lấy số bị trừ trừ đi hiệu."],
             [("? + 245 = 600", ["Lấy tổng trừ số hạng đã biết.", "600 − 245 = 355."], "355."),
              ("? − 128 = 350", ["Lấy hiệu cộng số trừ.", "350 + 128 = 478."], "478.")],
             [("Tìm số bị trừ mà lại trừ: ? − 128 = 350 → 222", "Số bị trừ lớn hơn hiệu: phải cộng 350 + 128."),
              ("Tìm số trừ mà lại cộng", "Số trừ = số bị trừ − hiệu.")],
             [("Làm sao kiểm tra kết quả?", "Thay số vừa tìm vào phép tính. Nếu phép tính đúng thì kết quả đúng."),
              ("Vì sao phải học tìm thành phần?", "Đây là cách giải nhiều bài toán «nghĩ ra một số», và là nền tảng của giải phương trình sau này.")],
             [("Cộng, trừ trong phạm vi 1000", [(m_cot3("+", True), 10), (m_cot3("-", True), 10)]),
              ("Tìm số hạng", [(named(m_tim_tp, "tim_tp"), 20)]),
              ("Tìm số bị trừ, số trừ", [(named(m_tim_tp, "tim_tp"), 20)]),
              ("So sánh và sắp xếp", [(m_dau(100, 999), 10), (m_xep(100, 999), 10)]),
              ("Bài toán", [(named(m_tim_tp_bai, "tim_tp_bai"), 10), (word_sub(200, 999), 10)])])


# ------------------------------------------------------------ 2-3. Bảng nhân, bảng chia
def m_dem_them(tbl):
    def mk():
        a = ch(tbl)
        st = ri(1, 6)
        seq = [a * (st + i) for i in range(5)]
        miss = ri(1, 4)
        shown = ", ".join("?" if i == miss else num(x) for i, x in enumerate(seq))
        x = seq[miss]
        return mcq("Đếm thêm %d: %s. Số nào thay cho dấu ?" % (a, shown), num(x), [num(x + 1), num(x - 1), num(x + a), num(x - a)],
                   "Mỗi số hơn số trước %d: %s." % (a, ", ".join(num(y) for y in seq)))
    return named(mk, "dem_them")


def m_bai_bang(tbl):
    def mk():
        a = ch(tbl)
        k = ri(2, 10)
        rows = [("Mỗi tuần lễ có %d ngày. Hỏi %d tuần lễ có bao nhiêu ngày?" % (a, k), "ngày", a == 7),
                ("Mỗi con mèo có %d chân. Hỏi %d con mèo có bao nhiêu chân?" % (a, k), "chân", a == 4),
                ("Mỗi chiếc xe ô tô có %d bánh xe. Hỏi %d chiếc xe ô tô có bao nhiêu bánh xe?" % (a, k), "bánh xe", a == 4),
                ("Mỗi hộp có %d cái bút. Hỏi %d hộp có bao nhiêu cái bút?" % (a, k), "cái bút", True),
                ("Mỗi túi có %d quả cam. Hỏi %d túi có bao nhiêu quả cam?" % (a, k), "quả cam", True),
                ("Mỗi bàn có %d bạn ngồi. Hỏi %d bàn có bao nhiêu bạn?" % (a, k), "bạn", a in (2, 4)),
                ("Mỗi con nhện có %d chân. Hỏi %d con nhện có bao nhiêu chân?" % (a, k), "chân", a == 8),
                ("Mỗi con kiến có %d chân. Hỏi %d con kiến có bao nhiêu chân?" % (a, k), "chân", a == 6),
                ("Mỗi bó có %d bông hoa. Hỏi %d bó có bao nhiêu bông hoa?" % (a, k), "bông hoa", True),
                ("Có %d bông hoa cắm đều vào %d lọ. Hỏi mỗi lọ có mấy bông hoa?" % (a * k, k), "bông hoa", True),
                ("Có %d cái kẹo chia đều cho %d bạn. Hỏi mỗi bạn được mấy cái kẹo?" % (a * k, a), "cái kẹo", True)]
        t, u_, ok = ch(rows)
        if not ok:
            return None
        if "chia đều cho" in t:
            r = k
        elif "cắm đều" in t:
            r = a
        else:
            r = a * k
        return mcq(t, "%d %s" % (r, u_), ["%d %s" % (x, u_) for x in (r + a if r != a * k else r + k, abs(r - 1), a + k, r + 10) if x > 0],
                   ("%d × %d = %d (%s)." % (a, k, r, u_)) if r == a * k else ("%d : %d = %d (%s)." % (a * k, a * k // r, r, u_)))
    return named(mk, "bai_bang")


def u2():
    return U("bang-nhan-3-4-bang-chia-3-4", "S",
             "Ôn tập bảng nhân 2, 5 và bảng chia 2, 5; thành lập và vận dụng bảng nhân 3, 4 và bảng chia 3, 4.",
             "Bảng nhân 3, 4 và bảng chia 3, 4", "Bảng nhân, bảng chia 3 và 4",
             "Phiếu bài tập Toán lớp 3: bảng nhân 2, 3, 4, 5 và bảng chia 2, 3, 4, 5, đếm thêm, bài toán. 100 câu có đáp án.",
             "Bảng nhân 4: mỗi lần thêm 4", "Biết 4 × 6 = 24 thì có ngay 24 : 4 = 6 và 24 : 6 = 4.",
             ["Bảng nhân 3: 3, 6, 9, 12… (mỗi lần thêm 3). Bảng nhân 4: 4, 8, 12, 16… (mỗi lần thêm 4).",
              "Phép chia là phép tính ngược của phép nhân: 3 × 7 = 21 nên 21 : 3 = 7.",
              "Đổi chỗ các thừa số, tích không thay đổi: 4 × 3 = 3 × 4."],
             [("3 × 8 = ?", ["Đếm thêm 3 tám lần: 3, 6, 9, 12, 15, 18, 21, 24."], "24."),
              ("32 : 4 = ?", ["4 × 8 = 32."], "8.")],
             [("3 × 6 = 9 (cộng thay vì nhân)", "3 × 6 là 3 lấy 6 lần: 18."),
              ("28 : 4 = 6", "Kiểm tra: 4 × 6 = 24, không phải 28. Đúng là 7.")],
             [("Học bảng nhân 3, 4 thế nào cho nhanh?", "Dùng các phép đã biết: 4 × 6 là gấp đôi 2 × 6 = 12, được 24."),
              ("Làm sao biết phép chia đúng?", "Nhân thương với số chia, nếu ra số bị chia là đúng.")],
             [("Đếm thêm", [(m_dem_them([3, 4]), 20)]),
              ("Bảng nhân 3, 4", [(m_bang_nhan([3, 4]), 20)]),
              ("Bảng chia 3, 4", [(m_bang_chia([3, 4]), 20)]),
              ("Ôn bảng 2, 5", [(m_bang_nhan([2, 5]), 10), (m_bang_chia([2, 5]), 10)]),
              ("Bài toán", [(m_bai_bang([2, 3, 4, 5]), 20)])])


def u3():
    return U("bang-nhan-6-7-8-9-bang-chia-6-7-8-9", "S",
             "Thành lập và vận dụng bảng nhân 6, 7, 8, 9 và bảng chia 6, 7, 8, 9; giải bài toán có một bước tính.",
             "Bảng nhân, bảng chia 6, 7, 8, 9", "Bảng nhân, bảng chia 6–9",
             "Phiếu bài tập Toán lớp 3: bảng nhân 6, 7, 8, 9 và bảng chia 6, 7, 8, 9, tính nhẩm, bài toán. 100 câu có đáp án.",
             "Thuộc bảng nhân thì chia nhanh", "7 × 8 = 56 nên 56 : 7 = 8 và 56 : 8 = 7.",
             ["Mỗi bảng nhân: đếm thêm bằng số đó. Bảng nhân 9: 9, 18, 27, 36…",
              "Dùng phép đã biết: 6 × 7 = 6 × 6 + 6 = 36 + 6 = 42.",
              "Bảng chia: nhớ bảng nhân tương ứng."],
             [("8 × 7 = ?", ["8 × 7 = 7 × 8.", "7 × 8 = 56."], "56."),
              ("63 : 9 = ?", ["9 × 7 = 63."], "7.")],
             [("7 × 8 = 54", "Kiểm tra: 7 × 8 = 56 (năm mươi sáu)."),
              ("9 × 6 = 56", "9 × 6 = 54. Mẹo: hai chữ số của tích bảng 9 cộng lại bằng 9.")],
             [("Có mẹo nào nhớ bảng nhân 9?", "9 × 1 đến 9 × 10: chữ số hàng chục tăng 1, hàng đơn vị giảm 1 (09, 18, 27, …, 90)."),
              ("Học sinh lớp 3 cần thuộc bảng nhân đến mấy?", "Hết lớp 3 cần thuộc các bảng nhân, bảng chia từ 2 đến 9.")],
             [("Bảng nhân 6, 7", [(m_bang_nhan([6, 7]), 20)]),
              ("Bảng nhân 8, 9", [(m_bang_nhan([8, 9]), 20)]),
              ("Bảng chia 6, 7", [(m_bang_chia([6, 7]), 20)]),
              ("Bảng chia 8, 9", [(m_bang_chia([8, 9]), 20)]),
              ("Bài toán", [(m_bai_bang([6, 7, 8, 9]), 20)])])


def u4():
    return U("tim-thanh-phan-trong-phep-nhan-phep-chia", "S",
             "Tìm thừa số, số bị chia, số chia chưa biết; vận dụng bảng nhân, bảng chia.",
             "Tìm thành phần trong phép nhân, phép chia", "Tìm thừa số, số bị chia, số chia",
             "Phiếu bài tập Toán lớp 3: tìm thừa số chưa biết, tìm số bị chia, tìm số chia, bài toán. 100 câu có đáp án.",
             "Thừa số = tích : thừa số kia", "Số bị chia = thương × số chia; số chia = số bị chia : thương.",
             ["Thừa số × thừa số = tích. Muốn tìm một thừa số, lấy tích chia cho thừa số kia.",
              "Số bị chia : số chia = thương. Muốn tìm số bị chia, lấy thương nhân với số chia.",
              "Muốn tìm số chia, lấy số bị chia chia cho thương."],
             [("? × 6 = 42", ["42 : 6 = 7."], "7."),
              ("? : 4 = 9", ["9 × 4 = 36."], "36.")],
             [("? : 4 = 9 → 9 : 4", "Số bị chia lớn hơn thương: phải nhân 9 × 4 = 36."),
              ("? × 6 = 42 → 42 − 6", "Phải chia: 42 : 6 = 7.")],
             [("Cách kiểm tra thừa số vừa tìm?", "Nhân lại với thừa số kia, nếu bằng tích là đúng."),
              ("Bài này giống tìm số hạng thế nào?", "Phép nhân và phép chia là hai phép tính ngược nhau, giống phép cộng và phép trừ.")],
             [("Tìm thừa số", [(find_factor(2, 10), 20)]),
              ("Tìm số bị chia, số chia", [(find_factor(2, 10, 3, 9), 20)]),
              ("Bảng nhân, bảng chia", [(m_bang_nhan([6, 7, 8, 9]), 10), (m_bang_chia([3, 4, 5, 6]), 10)]),
              ("Luyện tập", [(find_factor(2, 9, 2, 9), 20)]),
              ("Bài toán", [(m_bai_bang([3, 4, 6, 7, 8, 9]), 20)])])


# ------------------------------------------------------------ 5. Một phần mấy
def frac_shape(parts, shaded, kind, at=0):
    """chia hình thành các phần bằng nhau, tô màu 1 phần (phần thứ at)"""
    s = []
    if kind == "rect":
        W = 240
        w = W / parts
        for i in range(parts):
            s.append("<rect x='%.1f' y='10' width='%.1f' height='60' fill='%s' stroke='%s' stroke-width='2'/>" % (10 + i * w, w, FILL if i == at else "#ffffff", GREEN))
        return svg_wrap(W + 20, 80, "".join(s), "hình chữ nhật chia thành %d phần" % parts)
    cx, cy, r = 70, 70, 58
    for i in range(parts):
        a1, a2 = 2 * math.pi * i / parts - math.pi / 2, 2 * math.pi * (i + 1) / parts - math.pi / 2
        s.append("<path d='M%d %d L%.1f %.1f A%d %d 0 %d 1 %.1f %.1f Z' fill='%s' stroke='%s' stroke-width='2'/>"
                 % (cx, cy, cx + r * math.cos(a1), cy + r * math.sin(a1), r, r, 1 if parts == 1 else 0,
                    cx + r * math.cos(a2), cy + r * math.sin(a2), FILL if i == at else "#ffffff", GREEN))
    return svg_wrap(140, 140, "".join(s), "hình tròn chia thành %d phần" % parts)


def phan(n):
    return "<span class='fr'><span class='fn'>1</span><span class='fd'>%d</span></span>" % n


def m_phan_hinh():
    n = ri(2, 9)
    f = pic(frac_shape(n, 1, ch(["rect", "circle"]), ri(0, n - 1)), "hình chia thành %d phần bằng nhau, tô màu 1 phần" % n)
    return mcq("Đã tô màu vào một phần mấy của hình?%s" % f, phan(n), [phan(x) for x in (n + 1, n + 2, n - 1 if n > 2 else n + 3)],
               "Hình chia thành %d phần bằng nhau, tô 1 phần: %s hình." % (n, "một phần " + doc(n)))


def m_phan_so():
    n = ri(2, 9)
    q = ri(2, 10)
    tot = n * q
    t = ch(["quả cam", "cái kẹo", "viên bi", "quyển vở", "bông hoa", "học sinh", "con gà"])
    if ri(0, 1):
        return mcq("Tìm %s của %d %s." % (phan(n), tot, t), "%d %s" % (q, t), ["%d %s" % (x, t) for x in (tot - n, q + 1, n, tot // 2 if tot // 2 != q else q + 2)],
                   "Lấy %d chia cho %d: %d : %d = %d (%s)." % (tot, n, tot, n, q, t))
    return mcq("%s của %d kg là bao nhiêu?" % (phan(n), tot), "%d kg" % q, ["%d kg" % x for x in (tot - n, q + 1, n * tot if n * tot < 100 else q + 3)],
               "%d : %d = %d (kg)." % (tot, n, q))


def m_phan_bai():
    A = name()
    n = ch([2, 3, 4, 5, 6])
    q = ri(2, 9)
    tot = n * q
    rows = [("%s có %d quả táo, %s cho em %s số táo. Hỏi %s cho em mấy quả táo?" % (A, tot, A, phan(n), A), "quả táo"),
            ("Lớp có %d học sinh, %s số học sinh là học sinh giỏi. Hỏi lớp có bao nhiêu học sinh giỏi?" % (tot, phan(n)), "học sinh"),
            ("Mẹ mua %d quả trứng, đã dùng %s số trứng. Hỏi mẹ đã dùng mấy quả trứng?" % (tot, phan(n)), "quả trứng"),
            ("Một sợi dây dài %d m, cắt đi %s sợi dây. Hỏi đã cắt đi mấy mét?" % (tot, phan(n)), "m")]
    t, u_ = ch(rows)
    if u_ == "học sinh" and not 20 <= tot <= 45:
        return None
    return mcq(t, "%d %s" % (q, u_), ["%d %s" % (x, u_) for x in (tot - q, q + 1, n, tot + n) if x != q],
               "%d : %d = %d (%s)." % (tot, n, q, u_))


def u5():
    return U("mot-phan-may", "S",
             "Nhận biết một phần mấy (1/2, 1/3, …, 1/9) qua hình vẽ; tìm một phần mấy của một số.",
             "Một phần mấy: một phần hai đến một phần chín", "Một phần mấy",
             "Phiếu bài tập Toán lớp 3: nhận biết một phần hai, một phần ba… một phần chín, tìm một phần mấy của một số, bài toán. 100 câu có đáp án.",
             "Tìm 1/n của một số: lấy số đó chia cho n", "1/4 của 20 là 20 : 4 = 5.",
             ["Chia hình thành n phần bằng nhau, lấy 1 phần: được một phần n của hình.",
              "Các phần phải bằng nhau thì mới gọi là một phần mấy.",
              "Muốn tìm 1/n của một số, lấy số đó chia cho n."],
             [("Tìm 1/3 của 18 quả cam.", ["18 : 3 = 6."], "6 quả cam."),
              ("Hình tròn chia 4 phần bằng nhau, tô 1 phần.", ["Tô 1 trong 4 phần bằng nhau."], "Một phần tư hình tròn.")],
             [("Chia hình không đều rồi gọi là 1/4", "Các phần phải bằng nhau."),
              ("Tìm 1/3 của 18 bằng 18 × 3", "Phải chia: 18 : 3 = 6.")],
             [("1/2 lớn hơn hay 1/3 lớn hơn?", "Chia cùng một cái bánh: chia 2 phần thì mỗi phần to hơn chia 3 phần, nên 1/2 lớn hơn 1/3."),
              ("Đọc 1/5 thế nào?", "Đọc là «một phần năm».")],
             [("Nhận biết qua hình", [(named(m_phan_hinh, "phan_hinh"), 20)]),
              ("Tìm một phần mấy của một số", [(named(m_phan_so, "phan_so"), 20)]),
              ("Luyện tập", [(named(m_phan_so, "phan_so"), 10), (named(m_phan_hinh, "phan_hinh"), 10)]),
              ("Chia và tìm phần", [(m_bang_chia([2, 3, 4, 5, 6, 7, 8, 9]), 10), (named(m_phan_so, "phan_so"), 10)]),
              ("Bài toán", [(named(m_phan_bai, "phan_bai"), 20)])])


# ------------------------------------------------------------ 6. Trung điểm, hình tròn, góc
def tron_svg(r_cm, show="r"):
    R = 60
    s = ["<circle cx='90' cy='75' r='%d' fill='%s' stroke='%s' stroke-width='2'/>" % (R, FILL, GREEN),
         "<circle cx='90' cy='75' r='3.5' fill='%s'/>" % INK, text(84, 70, "O", 14, col=GREEN)]
    if show == "r":
        s.append(line(90, 75, 150, 75, RED, 2.2))
        s.append(text(120, 68, "%d cm" % r_cm, 13, col=RED))
        s.append(text(160, 80, "A", 14, col=GREEN))
    else:
        s.append(line(30, 75, 150, 75, RED, 2.2))
        s.append(text(90, 95, "%d cm" % (2 * r_cm), 13, col=RED))
        s.append(text(20, 80, "M", 14, col=GREEN))
        s.append(text(160, 80, "N", 14, col=GREEN))
    return pic(svg_wrap(180, 150, "".join(s), "hình tròn tâm O"), "hình tròn tâm O")


def m_tron():
    r = ri(2, 9)
    k = ri(0, 2)
    if k == 0:
        return mcq("Hình tròn tâm O có bán kính OA = %d cm. Đường kính dài bao nhiêu?%s" % (r, tron_svg(r)), "%d cm" % (2 * r),
                   ["%d cm" % x for x in (r, r + 2, 4 * r)], "Đường kính dài gấp 2 lần bán kính: %d × 2 = %d (cm)." % (r, 2 * r))
    if k == 1:
        return mcq("Hình tròn tâm O có đường kính MN = %d cm. Bán kính dài bao nhiêu?%s" % (2 * r, tron_svg(r, "d")), "%d cm" % r,
                   ["%d cm" % x for x in (2 * r, 4 * r, r + 2)], "Bán kính bằng một nửa đường kính: %d : 2 = %d (cm)." % (2 * r, r))
    a = ri(2, 30) * 2
    return mcq("Đoạn thẳng AB dài %d cm, M là trung điểm của AB. Đoạn AM dài bao nhiêu?" % a, "%d cm" % (a // 2),
               ["%d cm" % x for x in (a, 2 * a, a // 2 + 1)], "Trung điểm chia đoạn thẳng thành hai phần bằng nhau: %d : 2 = %d (cm)." % (a, a // 2))


HINH3 = [("Điểm M nằm giữa A và B, và AM = MB. M gọi là gì của đoạn AB?", "Trung điểm", ["Tâm", "Đỉnh", "Bán kính"], "M là trung điểm của AB."),
         ("Đoạn thẳng nối tâm với một điểm trên đường tròn gọi là gì?", "Bán kính", ["Đường kính", "Trung điểm", "Cạnh"], "Đó là bán kính."),
         ("Đoạn thẳng đi qua tâm, nối hai điểm trên đường tròn gọi là gì?", "Đường kính", ["Bán kính", "Cạnh", "Góc"], "Đó là đường kính."),
         ("Dụng cụ nào dùng để vẽ hình tròn?", "Com-pa", ["Ê-ke", "Thước đo độ", "Bút chì màu"], "Dùng com-pa để vẽ đường tròn."),
         ("Dụng cụ nào dùng để kiểm tra góc vuông?", "Ê-ke", ["Com-pa", "Cân đĩa", "Đồng hồ"], "Dùng ê-ke để kiểm tra góc vuông."),
         ("Góc ở mỗi đỉnh của hình chữ nhật là góc gì?", "Góc vuông", ["Góc không vuông nhọn", "Góc tù không vuông", "Không có góc"], "Hình chữ nhật có 4 góc vuông."),
         ("Một hình tròn có bao nhiêu bán kính?", "Rất nhiều, tất cả dài bằng nhau", ["Chỉ 1", "Chỉ 2", "4 bán kính khác nhau"], "Vẽ được vô số bán kính, chúng dài bằng nhau."),
         ("Hình tam giác có mấy góc?", "3 góc", ["4 góc", "2 góc", "5 góc"], "Tam giác có 3 đỉnh, 3 góc."),
         ("Hình vuông có mấy góc vuông?", "4 góc vuông", ["2 góc vuông", "3 góc vuông", "Không có góc vuông"], "Hình vuông có 4 góc vuông."),
         ("Kim giờ và kim phút lúc 3 giờ đúng tạo thành góc gì?", "Góc vuông", ["Góc không vuông", "Không tạo thành góc", "Hai góc vuông"], "Lúc 3 giờ hai kim vuông góc."),
         ("Một góc có mấy cạnh?", "2 cạnh", ["1 cạnh", "3 cạnh", "4 cạnh"], "Góc gồm 1 đỉnh và 2 cạnh."),
         ("Hình tứ giác có mấy đỉnh?", "4 đỉnh", ["3 đỉnh", "5 đỉnh", "2 đỉnh"], "Tứ giác có 4 đỉnh."),
         ("Khối lập phương có mấy mặt?", "6 mặt", ["4 mặt", "8 mặt", "12 mặt"], "Khối lập phương có 6 mặt."),
         ("Khối lập phương có mấy đỉnh?", "8 đỉnh", ["6 đỉnh", "12 đỉnh", "4 đỉnh"], "Khối lập phương có 8 đỉnh."),
         ("Khối lập phương có mấy cạnh?", "12 cạnh", ["6 cạnh", "8 cạnh", "10 cạnh"], "Khối lập phương có 12 cạnh."),
         ("Khối hộp chữ nhật có mấy mặt?", "6 mặt", ["4 mặt", "8 mặt", "5 mặt"], "Khối hộp chữ nhật có 6 mặt."),
         ("Hình chữ nhật có hai cạnh dài và hai cạnh ngắn thế nào?", "Hai cạnh dài bằng nhau, hai cạnh ngắn bằng nhau", ["Bốn cạnh bằng nhau", "Không có cạnh nào bằng nhau", "Chỉ hai cạnh ngắn bằng nhau"], "Hình chữ nhật có các cạnh đối diện bằng nhau."),
         ("Hình vuông có bốn cạnh thế nào?", "Bốn cạnh bằng nhau", ["Hai cạnh dài, hai cạnh ngắn", "Ba cạnh bằng nhau", "Không cạnh nào bằng nhau"], "Hình vuông có 4 cạnh bằng nhau.")]


def goc_svg(right):
    import vn_common as C
    a = 90 if right else ch([35, 50, 60, 120, 135, 150])
    rot = ri(0, 3) * 90 + (ri(-20, 20) if right else 0)
    L = 70
    cx, cy = 90, 80
    p1 = (cx + L * math.cos(math.radians(rot)), cy - L * math.sin(math.radians(rot)))
    p2 = (cx + L * math.cos(math.radians(rot + a)), cy - L * math.sin(math.radians(rot + a)))
    s = [line(cx, cy, p1[0], p1[1], INK, 2.5), line(cx, cy, p2[0], p2[1], INK, 2.5), "<circle cx='%d' cy='%d' r='3.5' fill='%s'/>" % (cx, cy, INK)]
    return pic(svg_wrap(180, 160, "".join(s), "một góc"), "một góc")


def m_goc():
    right = ri(0, 1)
    return mcq("Dùng ê-ke kiểm tra: góc này là góc vuông hay góc không vuông?%s" % goc_svg(right), "Góc vuông" if right else "Góc không vuông",
               ["Góc không vuông" if right else "Góc vuông", "Không phải là góc", "Hai góc vuông"],
               "Đặt ê-ke trùng một cạnh: %s." % ("cạnh kia trùng cạnh ê-ke, đó là góc vuông" if right else "cạnh kia không trùng cạnh ê-ke, đó là góc không vuông"))


def u6():
    return U("trung-diem-hinh-tron-goc-vuong", "H",
             "Nhận biết điểm ở giữa, trung điểm của đoạn thẳng; hình tròn: tâm, bán kính, đường kính; góc vuông, góc không vuông.",
             "Trung điểm, hình tròn, góc vuông", "Trung điểm, hình tròn, góc",
             "Phiếu bài tập Toán lớp 3: trung điểm của đoạn thẳng, hình tròn tâm bán kính đường kính, góc vuông và góc không vuông. 100 câu có đáp án.",
             "Đường kính dài gấp 2 lần bán kính", "Trung điểm chia đoạn thẳng thành hai phần bằng nhau.",
             ["M là trung điểm của AB khi M nằm giữa A, B và AM = MB.",
              "Hình tròn tâm O: bán kính nối tâm với một điểm trên đường tròn; đường kính đi qua tâm, dài gấp 2 lần bán kính.",
              "Dùng ê-ke để kiểm tra góc vuông."],
             [("Bán kính 4 cm. Đường kính?", ["4 × 2 = 8."], "8 cm."),
              ("AB = 12 cm, M là trung điểm. AM = ?", ["12 : 2 = 6."], "6 cm.")],
             [("Đường kính bằng bán kính", "Đường kính dài gấp 2 lần bán kính."),
              ("Điểm ở giữa nào cũng là trung điểm", "Trung điểm phải chia đoạn thẳng thành hai phần bằng nhau.")],
             [("Vẽ hình tròn bằng com-pa thế nào?", "Mở com-pa bằng độ dài bán kính, đặt mũi nhọn tại tâm rồi quay một vòng."),
              ("Góc vuông có ở đâu quanh em?", "Góc bàn, góc quyển sách, góc bảng đen đều là góc vuông.")],
             [("Trung điểm, bán kính, đường kính", [(named(m_tron, "tron"), 20)]),
              ("Góc vuông, góc không vuông", [(named(m_goc, "goc"), 20)]),
              ("Kiến thức hình học", [(named(bank(HINH3), "hinh3"), 16), (named(m_tron, "tron"), 4)]),
              ("Luyện tập", [(named(m_goc, "goc"), 10), (named(m_tron, "tron"), 10)]),
              ("Đếm cạnh", [(named(m_dem_canh, "dem_canh"), 20)])])


def m_dem_canh():
    n = ch([3, 4, 5])
    sv = poly_svg(n)
    if sv is None:
        return None
    f = pic(sv, "một hình")
    k = ri(0, 1)
    if k:
        return mcq("Hình này có mấy góc?%s" % f, "%d góc" % n, ["%d góc" % x for x in (3, 4, 5, 6) if x != n], "Mỗi đỉnh có một góc: %d góc." % n)
    return mcq("Hình này có mấy đỉnh?%s" % f, "%d đỉnh" % n, ["%d đỉnh" % x for x in (3, 4, 5, 6) if x != n], "Đếm các điểm ở góc: %d đỉnh." % n)


# ------------------------------------------------------------ 7. Nhân số có hai chữ số với số có một chữ số
def u7():
    return U("nhan-so-co-hai-chu-so-voi-so-co-mot-chu-so", "S",
             "Thực hiện phép nhân số có hai chữ số với số có một chữ số (có nhớ không quá một lần); giải bài toán.",
             "Nhân số có hai chữ số với số có một chữ số", "Nhân số có hai chữ số",
             "Phiếu bài tập Toán lớp 3: nhân số có hai chữ số với số có một chữ số, đặt tính, có nhớ, bài toán. 100 câu có đáp án.",
             "Nhân từ phải sang trái, nhớ sang hàng chục", "24 × 3: 4 × 3 = 12, viết 2 nhớ 1; 2 × 3 = 6, thêm 1 là 7. Kết quả 72.",
             ["Đặt tính: thừa số có một chữ số đặt dưới hàng đơn vị.",
              "Nhân hàng đơn vị trước. Được 10 trở lên thì viết chữ số đơn vị, nhớ số chục.",
              "Nhân hàng chục rồi cộng thêm số nhớ."],
             [("16 × 5 = ?", ["6 × 5 = 30, viết 0 nhớ 3.", "1 × 5 = 5, thêm 3 là 8."], "80."),
              ("32 × 3 = ?", ["2 × 3 = 6.", "3 × 3 = 9."], "96.")],
             [("Quên cộng số nhớ: 24 × 3 = 62", "4 × 3 = 12 nhớ 1; 2 × 3 = 6, thêm 1 là 7: 72."),
              ("Chỉ nhân hàng đơn vị: 24 × 3 = 212", "Hàng chục cũng phải nhân rồi cộng số nhớ.")],
             [("Có cần đặt tính khi nhân không?", "Với số có hai chữ số, đặt tính giúp không quên số nhớ."),
              ("Làm sao ước lượng kết quả?", "24 × 3 gần với 20 × 3 = 60, kết quả phải lớn hơn 60 một chút.")],
             [("Nhân không nhớ", [(named(_mul_nc(False), "mul_nc"), 20)]),
              ("Nhân có nhớ", [(named(_mul_nc(True), "mul_c"), 20)]),
              ("Tính nhẩm số tròn chục", [(mul(1, 9, 2, 9), 0)] if False else [(named(_mul_tc, "mul_tc"), 20)]),
              ("Luyện tập", [(mul(11, 49, 2, 6, swap=False), 20)]),
              ("Bài toán", [(word_mul(11, 49, 2, 6), 20)])])


def _mul_nc(carry):
    def mk():
        a, b = ri(11, 99), ri(2, 9)
        if a * b > 999:
            return None
        c = a % 10 * b >= 10
        if c != carry or a // 10 * b + (a % 10 * b // 10) >= 10 and not carry:
            return None
        r = a * b
        f = dat_tinh([str(a), str(b)], "×")
        w = [r - (a % 10 * b // 10) * 10 if c else r + 10, r + b, r - b, a + b]
        return mcq("Đặt tính rồi tính: %d × %d%s" % (a, b, f), num(r), [num(x) for x in w if x > 0 and x != r],
                   "%d × %d = %d%s; %d × %d = %d%s. Kết quả %d." % (a % 10, b, a % 10 * b, ", viết %d nhớ %d" % (a % 10 * b % 10, a % 10 * b // 10) if c else "",
                                                                     a // 10, b, a // 10 * b, ", thêm %d" % (a % 10 * b // 10) if c else "", r))
    return mk


def _mul_tc():
    a, b = ri(1, 9), ri(2, 9)
    return mcq("Tính nhẩm: %d × %d = ?" % (10 * a, b), num(10 * a * b), [num(a * b), num(100 * a * b), num(10 * a + b)],
               "%d chục × %d = %d chục = %d." % (a, b, a * b, 10 * a * b))


# ------------------------------------------------------------ 8. Gấp lên, giảm đi một số lần
def m_gap_giam():
    a, k = ri(2, 30), ri(2, 9)
    if ri(0, 1):
        return mcq("Gấp %d lên %d lần được bao nhiêu?" % (a, k), num(a * k), [num(a + k), num(a * k + a), num(a * (k - 1))],
                   "Gấp lên %d lần: nhân với %d. %d × %d = %d." % (k, k, a, k, a * k))
    n = a * k
    return mcq("Giảm %d đi %d lần được bao nhiêu?" % (n, k), num(a), [num(n - k), num(a + 1), num(n * k) if n * k < 1000 else num(a - 1)],
               "Giảm đi %d lần: chia cho %d. %d : %d = %d." % (k, k, n, k, a))


def m_gap_them():
    a, k = ri(3, 40), ri(2, 6)
    if ri(0, 1):
        return mcq("Số nào lớn hơn: gấp %d lên %d lần, hay thêm %d đơn vị vào %d?" % (a, k, k, a),
                   "Gấp %d lên %d lần (%d)" % (a, k, a * k), ["Thêm %d vào %d (%d)" % (k, a, a + k), "Hai số bằng nhau", "Không so sánh được"],
                   "%d × %d = %d, %d + %d = %d." % (a, k, a * k, a, k, a + k)) if a * k != a + k else None
    n = a * k
    return mcq("Giảm %d đi %d lần khác giảm %d đi %d đơn vị thế nào?" % (n, k, n, k),
               "Giảm %d lần được %d, giảm %d đơn vị được %d" % (k, a, k, n - k),
               ["Hai cách đều được %d" % a, "Giảm %d lần được %d, giảm %d đơn vị được %d" % (k, n - k, k, a), "Hai cách đều được %d" % (n - k)],
               "%d : %d = %d; %d − %d = %d." % (n, k, a, n, k, n - k))


def m_gap_bai():
    A, B = two_names()
    a, k = ri(3, 25), ri(2, 6)
    rows = [("{A} có {a} viên bi, số bi của {B} gấp {k} lần số bi của {A}. Hỏi {B} có bao nhiêu viên bi?", "viên bi", 1),
            ("Con lợn nặng {n} kg. Cân nặng của con chó bằng cân nặng của con lợn giảm đi {k} lần. Hỏi con chó nặng bao nhiêu ki-lô-gam?", "kg", -1),
            ("Thùng nhỏ có {a} l nước, thùng to chứa gấp {k} lần thùng nhỏ. Hỏi thùng to có bao nhiêu lít nước?", "l", 1),
            ("Mẹ hái được {n} quả cam, số cam của {A} bằng số cam của mẹ giảm đi {k} lần. Hỏi {A} hái được bao nhiêu quả cam?", "quả cam", -1),
            ("{A} {a} tuổi, tuổi bố gấp {k} lần tuổi {A}. Hỏi bố bao nhiêu tuổi?", "tuổi", 1)]
    t, u_, sg = ch(rows)
    if u_ == "tuổi" and not (5 <= a <= 10 and 25 <= a * k <= 50):
        return None
    r = a * k if sg > 0 else a
    return mcq(t.format(A=A, B=B, a=a, k=k, n=a * k), "%d %s" % (r, u_),
               ["%d %s" % (x, u_) for x in ((a + k, a * (k + 1), a * k - k) if sg > 0 else (a * k - k, a + 1, a * k * k if a * k * k < 1000 else a + 2))],
               ("%d × %d = %d (%s)." % (a, k, r, u_)) if sg > 0 else ("%d : %d = %d (%s)." % (a * k, k, r, u_)))


def u8():
    return U("gap-len-giam-di-mot-so-lan", "S",
             "Gấp một số lên một số lần; giảm một số đi một số lần; phân biệt với thêm, bớt một số đơn vị; giải bài toán.",
             "Gấp một số lên một số lần, giảm đi một số lần", "Gấp lên, giảm đi một số lần",
             "Phiếu bài tập Toán lớp 3: gấp một số lên một số lần, giảm một số đi một số lần, phân biệt với thêm bớt, bài toán. 100 câu có đáp án.",
             "Gấp lên thì nhân, giảm đi mấy lần thì chia", "Gấp 6 lên 3 lần: 6 × 3 = 18. Giảm 18 đi 3 lần: 18 : 3 = 6.",
             ["Gấp một số lên n lần: lấy số đó nhân với n.",
              "Giảm một số đi n lần: lấy số đó chia cho n.",
              "Thêm n đơn vị thì cộng, bớt n đơn vị thì trừ: khác với gấp, giảm."],
             [("Gấp 7 lên 4 lần.", ["7 × 4 = 28."], "28."),
              ("Giảm 36 đi 6 lần.", ["36 : 6 = 6."], "6.")],
             [("Gấp 7 lên 4 lần = 7 + 4", "Gấp lên là nhân: 7 × 4 = 28."),
              ("Giảm 36 đi 6 lần = 36 − 6", "Giảm đi mấy lần là chia: 36 : 6 = 6.")],
             [("«Gấp 3 lần» và «hơn 3» khác nhau thế nào?", "Gấp 3 lần là nhân 3; hơn 3 là cộng thêm 3."),
              ("Giảm đi 2 lần còn gọi là gì?", "Giảm đi 2 lần là lấy một nửa (một phần hai).")],
             [("Gấp lên một số lần", [(named(m_gap_giam, "gap_giam"), 20)]),
              ("Giảm đi một số lần", [(named(m_gap_giam, "gap_giam"), 20)]),
              ("Gấp, giảm hay thêm, bớt?", [(named(m_gap_them, "gap_them"), 20)]),
              ("Tính nhẩm", [(mul(11, 30, 2, 5, swap=False), 10), (div(2, 30, 2, 5), 10)]),
              ("Bài toán", [(named(m_gap_bai, "gap_bai"), 20)])])


# ------------------------------------------------------------ 9. Phép chia hết, phép chia có dư
def m_du_nho():
    d = ri(2, 9)
    r = ri(0, 9)
    ok = r < d
    return mcq("Trong phép chia cho %d, số dư có thể là %d không?" % (d, r), "Có" if ok else "Không", ["Không" if ok else "Có", "Chỉ khi số bị chia lớn", "Chỉ khi thương bằng 0"],
               "Số dư phải bé hơn số chia %d. %d %s %d." % (d, r, "&lt;" if ok else "≥", d))


def m_chia2(nlo, nhi, dlo, dhi):
    """chia số có hai, ba chữ số cho số có một chữ số (chia hết)"""
    def mk():
        d = ri(dlo, dhi)
        q = ri(max(2, nlo // d), nhi // d)
        n = q * d
        if n < nlo:
            return None
        f = ""
        w = [q + 1, q - 1, q * 10 if q * 10 < 1000 else q + 10, int(str(q)[::-1]) if q >= 10 and str(q)[::-1] != str(q) and str(q)[-1] != "0" else q + 2]
        return mcq("Tính: %d : %d = ?" % (n, d), num(q), [num(x) for x in w if x > 0],
                   "Chia từ trái sang phải, lần lượt từng hàng. Thử lại: %d × %d = %d." % (q, d, n))
    return named(mk, "chia2")


def m_du_bai():
    A = name()
    d = ri(3, 8)
    n = ri(20, 80)
    q, r = divmod(n, d)
    if r == 0:
        return None
    rows = [("Có {n} học sinh, mỗi bàn ngồi {d} bạn. Hỏi cần ít nhất bao nhiêu bàn để tất cả cùng ngồi?", q + 1, "cái bàn"),
            ("Có {n} quả cam xếp vào các túi, mỗi túi {d} quả. Hỏi xếp được nhiều nhất bao nhiêu túi đầy và còn thừa mấy quả?", None, None),
            ("Có {n} m vải, may mỗi bộ quần áo hết {d} m. Hỏi may được nhiều nhất bao nhiêu bộ quần áo?", q, "bộ")]
    t, ans, u_ = ch(rows)
    if u_ == "cái bàn" and d > 6:
        return None
    if ans is None:
        right = "%d túi, thừa %d quả" % (q, r)
        return mcq(t.format(n=n, d=d), right, ["%d túi, thừa %d quả" % (q + 1, r), "%d túi, thừa %d quả" % (q, d - r if d - r != r else r + 1), "%d túi, thừa 0 quả" % q],
                   "%d : %d = %d (dư %d)." % (n, d, q, r))
    return mcq(t.format(n=n, d=d), "%d %s" % (ans, u_), ["%d %s" % (x, u_) for x in (q if ans == q + 1 else q + 1, ans + 2, ans - 2 if ans > 2 else ans + 3)],
               "%d : %d = %d (dư %d). %s" % (n, d, q, r, "Còn %d bạn chưa có chỗ nên cần thêm 1 bàn: %d bàn." % (r, q + 1) if ans == q + 1 else "Phần dư %d m không đủ may thêm một bộ." % r))


def u9():
    return U("phep-chia-het-phep-chia-co-du", "S",
             "Nhận biết phép chia hết và phép chia có dư; số dư bé hơn số chia; chia số có hai chữ số cho số có một chữ số; giải bài toán.",
             "Phép chia hết và phép chia có dư", "Phép chia có dư",
             "Phiếu bài tập Toán lớp 3: phép chia hết, phép chia có dư, số dư bé hơn số chia, chia số có hai chữ số, bài toán. 100 câu có đáp án.",
             "Số dư luôn bé hơn số chia", "17 : 5 = 3 (dư 2) vì 5 × 3 = 15 và 17 − 15 = 2.",
             ["Chia hết: số dư bằng 0. Chia có dư: còn thừa một phần nhỏ hơn số chia.",
              "Tìm thương lớn nhất sao cho thương × số chia không vượt quá số bị chia.",
              "Số dư = số bị chia − thương × số chia, và phải bé hơn số chia."],
             [("29 : 4 = ?", ["4 × 7 = 28, 29 − 28 = 1."], "7 (dư 1)."),
              ("Có 23 bạn, mỗi bàn 4 bạn. Cần ít nhất mấy bàn?", ["23 : 4 = 5 (dư 3).", "3 bạn còn lại cần thêm 1 bàn."], "6 bàn.")],
             [("29 : 4 = 6 (dư 5)", "Số dư 5 lớn hơn số chia 4: thương phải là 7, dư 1."),
              ("Bỏ quên phần dư trong bài toán", "Đọc kỹ câu hỏi: «ít nhất bao nhiêu bàn» thì phải thêm 1 cho phần dư.")],
             [("Vì sao số dư phải bé hơn số chia?", "Nếu số dư bằng hoặc lớn hơn số chia thì còn chia thêm được một lần nữa."),
              ("Thử lại phép chia có dư thế nào?", "Thương × số chia + số dư = số bị chia. Ví dụ 7 × 4 + 1 = 29.")],
             [("Chia hết", [(m_chia2(20, 99, 2, 9), 20)]),
              ("Chia có dư", [(div_rem(10, 99, 2, 9), 20)]),
              ("Số dư và số chia", [(named(m_du_nho, "du_nho"), 10), (div_rem(10, 60, 2, 9), 10)]),
              ("Luyện tập", [(div_rem(20, 99, 3, 9), 10), (m_chia2(20, 99, 2, 9), 10)]),
              ("Bài toán", [(named(m_du_bai, "du_bai"), 20)])])


# ------------------------------------------------------------ 10. Bài toán giải bằng hai bước tính
def m_hai_buoc():
    A, B = two_names()
    k = ri(0, 4)
    if k == 0:
        a, d = ri(20, 60), ri(5, 20)
        b = a + d
        return mcq("Thùng thứ nhất có %d l dầu, thùng thứ hai có nhiều hơn thùng thứ nhất %d l. Hỏi cả hai thùng có bao nhiêu lít dầu?" % (a, d),
                   "%d l" % (a + b), ["%d l" % x for x in (b, a + d, a + b + d, 2 * a)], "Thùng thứ hai: %d + %d = %d (l). Cả hai: %d + %d = %d (l)." % (a, d, b, a, b, a + b))
    if k == 1:
        a, d = ri(30, 80), ri(5, 20)
        b = a - d
        return mcq("%s có %d nhãn vở, %s có ít hơn %s %d nhãn vở. Hỏi cả hai bạn có bao nhiêu nhãn vở?" % (A, a, B, A, d),
                   "%d nhãn vở" % (a + b), ["%d nhãn vở" % x for x in (b, a + a + d, a + b + 1, a - d)] , "%s: %d − %d = %d. Cả hai: %d + %d = %d." % (B, a, d, b, a, b, a + b))
    if k == 2:
        a, m = ri(4, 12), ri(2, 5)
        return mcq("Bao gạo nhỏ nặng %d kg, bao gạo to nặng gấp %d lần bao nhỏ. Hỏi cả hai bao nặng bao nhiêu ki-lô-gam?" % (a, m),
                   "%d kg" % (a + a * m), ["%d kg" % x for x in (a * m, a + m, a * (m - 1))], "Bao to: %d × %d = %d (kg). Cả hai: %d + %d = %d (kg)." % (a, m, a * m, a, a * m, a + a * m))
    if k == 3:
        n, s, m = ri(3, 8), ri(20, 50), 0
        p = ri(2, 9) * 1000
        give = ((n * p) // 10000 + 1) * 10000
        if give > 100000:
            return None
        return mcq("Mỗi quyển vở giá %s. %s mua %d quyển và đưa cô bán hàng %s. Hỏi cô trả lại %s bao nhiêu tiền?" % (dong(p), A, n, dong(give), A),
                   dong(give - n * p), [dong(x) for x in (n * p, give - p, give - n * p + p)], "Tiền vở: %s × %d = %s. Trả lại: %s − %s = %s." % (num(p), n, dong(n * p), num(give), num(n * p), dong(give - n * p)))
    a, g = ri(20, 60), ri(2, 5)
    rem = a - a // g
    if a % g:
        return None
    return mcq("Cửa hàng có %d kg đường, đã bán %s số đường đó. Hỏi cửa hàng còn lại bao nhiêu ki-lô-gam đường?" % (a, "<span class='fr'><span class='fn'>1</span><span class='fd'>%d</span></span>" % g),
               "%d kg" % rem, ["%d kg" % x for x in (a // g, a - g, rem + 1)], "Đã bán: %d : %d = %d (kg). Còn lại: %d − %d = %d (kg)." % (a, g, a // g, a, a // g, rem))


def u10():
    return U("bai-toan-giai-bang-hai-buoc-tinh", "S",
             "Giải bài toán có lời văn bằng hai bước tính (liên quan đến cộng, trừ, nhân, chia, gấp lên, nhiều hơn, ít hơn).",
             "Bài toán giải bằng hai bước tính", "Bài toán hai bước tính",
             "Phiếu bài tập Toán lớp 3: bài toán giải bằng hai bước tính, nhiều hơn, ít hơn, gấp lần, tiền trả lại. 100 câu có lời giải và đáp án.",
             "Bước 1 tìm số chưa biết, bước 2 trả lời", "Đọc câu hỏi trước: cần biết gì? Muốn biết cần tìm gì trước?",
             ["Đọc kỹ đề và câu hỏi.",
              "Bước 1: tìm số chưa biết mà đề chưa cho (ví dụ số của thùng thứ hai).",
              "Bước 2: dùng số vừa tìm để trả lời câu hỏi."],
             [("Thùng 1 có 25 l, thùng 2 nhiều hơn 8 l. Cả hai thùng?", ["Thùng 2: 25 + 8 = 33 (l).", "Cả hai: 25 + 33 = 58 (l)."], "58 l."),
              ("Vở giá 6000 đồng, mua 4 quyển, đưa 30 000 đồng.", ["4 quyển: 24 000 đồng.", "Trả lại: 30 000 − 24 000 = 6000 (đồng)."], "6000 đồng.")],
             [("Chỉ làm một bước: trả lời số của thùng thứ hai", "Câu hỏi hỏi cả hai thùng nên phải cộng thêm bước nữa."),
              ("Cộng ngay hai số trong đề", "Số trong đề chưa chắc là số của đối tượng cần tính; tìm số chưa biết trước.")],
             [("Làm sao biết bài toán cần hai bước?", "Nếu dữ kiện trong đề chưa đủ để trả lời ngay câu hỏi, em cần một bước tìm dữ kiện còn thiếu."),
              ("Có nên viết lời giải cho từng bước không?", "Nên. Mỗi bước một câu lời giải và một phép tính giúp em không nhầm.")],
             [("Nhiều hơn, ít hơn rồi tính tổng", [(named(m_hai_buoc, "hai_buoc"), 20)]),
              ("Gấp lần rồi tính tổng", [(named(m_hai_buoc, "hai_buoc"), 20)]),
              ("Bài toán tiền", [(named(m_hai_buoc, "hai_buoc"), 20)]),
              ("Bài toán phần", [(named(m_hai_buoc, "hai_buoc"), 20)]),
              ("Luyện tập chung", [(named(m_hai_buoc, "hai_buoc"), 20)])])


# ------------------------------------------------------------ 11. mm, g, ml, °C
def m_doi3():
    k = ri(0, 5)
    x = ri(1, 9)
    rows = [("%d cm = ? mm" % x, "%d mm" % (10 * x), ["%d mm" % (100 * x), "%d mm" % x, "%d mm" % (1000 * x)], "1 cm = 10 mm."),
            ("%d kg = ? g" % x, "%d g" % (1000 * x), ["%d g" % (100 * x), "%d g" % (10 * x), "%d g" % x], "1 kg = 1000 g."),
            ("%d l = ? ml" % x, "%d ml" % (1000 * x), ["%d ml" % (100 * x), "%d ml" % (10 * x), "%d ml" % x], "1 l = 1000 ml."),
            ("%d m = ? mm" % x, "%d mm" % (1000 * x), ["%d mm" % (100 * x), "%d mm" % (10 * x), "%d mm" % x], "1 m = 1000 mm."),
            ("%d dm = ? mm" % x, "%d mm" % (100 * x), ["%d mm" % (10 * x), "%d mm" % (1000 * x), "%d mm" % x], "1 dm = 100 mm."),
            ("%d mm = ? cm" % (10 * x), "%d cm" % x, ["%d cm" % (100 * x), "%d cm" % (10 * x), "%d cm" % (x + 10)], "10 mm = 1 cm.")]
    q, a, w, e = rows[k]
    return mcq("Đổi: " + q, a, w, e)


def m_nhiet():
    t = ri(15, 39)
    sv = ("<rect x='40' y='10' width='22' height='190' rx='11' fill='#fff' stroke='%s' stroke-width='2'/>" % INK
          + "<circle cx='51' cy='212' r='16' fill='%s' stroke='%s' stroke-width='2'/>" % (RED, INK)
          + "<rect x='46' y='%.1f' width='12' height='%.1f' fill='%s'/>" % (200 - (t - 10) * 6, (t - 10) * 6 + 8, RED))
    for v_ in range(10, 41, 5):
        y = 200 - (v_ - 10) * 6
        sv += line(62, y, 72, y, INK, 1.4) + text(76, y + 5, "%d" % v_, 12, anchor="start", weight=600)
    for v_ in range(10, 41):
        y = 200 - (v_ - 10) * 6
        sv += line(62, y, 67, y, INK, 0.8)
    sv += text(100, 22, "°C", 14, weight=700)
    f = pic(svg_wrap(130, 236, sv, "nhiệt kế"), "nhiệt kế", lg=True)
    return mcq("Nhiệt kế chỉ bao nhiêu độ C?%s" % f, "%d °C" % t, ["%d °C" % x for x in (t + 1, t - 1, t + 5, t - 5)], "Mỗi vạch nhỏ là 1 °C. Đọc vạch ở đỉnh cột đỏ: %d °C." % t)


DV3 = [("Chiều dày quyển sách khoảng 15 …", "mm", ["cm", "m", "km"]), ("Một gói mì nặng khoảng 75 …", "g", ["kg", "ml", "l"]),
       ("Một hộp sữa chua có khoảng 100 …", "ml", ["l", "g", "kg"]), ("Nhiệt độ cơ thể người khỏe mạnh khoảng 37 …", "°C", ["kg", "ml", "mm"]),
       ("Con kiến dài khoảng 5 …", "mm", ["cm", "dm", "m"]), ("Quả trứng gà nặng khoảng 50 …", "g", ["kg", "ml", "l"]),
       ("Cái thìa (muỗng) canh chứa khoảng 15 …", "ml", ["l", "g", "kg"]), ("Bao gạo nặng 25 …", "kg", ["g", "ml", "mm"]),
       ("Chai nước mắm chứa 500 …", "ml", ["l", "g", "kg"]), ("Ngày hè ở Hà Nội nóng khoảng 35 …", "°C", ["mm", "ml", "g"]),
       ("Chiếc đồng xu dày khoảng 2 …", "mm", ["cm", "m", "dm"]), ("Quyển vở nặng khoảng 150 …", "g", ["kg", "ml", "l"])]


def m_dv3():
    t, a, w = ch(DV3)
    return mcq("Chọn đơn vị thích hợp: %s" % t, a, w, "%s %s là hợp lí." % (t.replace(" …", ""), a))


def m_tinh_dv():
    u_ = ch(["mm", "g", "ml"])
    a, b = ri(50, 600), ri(20, 400)
    if ri(0, 1):
        if a + b > 1000:
            return None
        return mcq("Tính: %d %s + %d %s = ?" % (a, u_, b, u_), "%d %s" % (a + b, u_), ["%d %s" % (x, u_) for x in (a + b + 10, abs(a - b), a + b - 100)],
                   "%d + %d = %d (%s)." % (a, b, a + b, u_))
    if a <= b:
        return None
    return mcq("Tính: %d %s − %d %s = ?" % (a, u_, b, u_), "%d %s" % (a - b, u_), ["%d %s" % (x, u_) for x in (a + b, a - b + 10, a - b - 1)],
               "%d − %d = %d (%s)." % (a, b, a - b, u_))


def m_bai_dv3():
    A = name()
    rows = [("Mẹ có 1 l sữa, đã rót ra {a} ml. Hỏi còn lại bao nhiêu mi-li-lít sữa?", lambda a: 1000 - a, "ml"),
            ("Gói kẹo nặng {a} g, gói bánh nặng {b} g. Hỏi cả hai gói nặng bao nhiêu gam?", lambda a, b=0: None, "g"),
            ("Buổi sáng nhiệt độ là {t} °C, buổi trưa tăng thêm {d} °C. Hỏi buổi trưa nhiệt độ là bao nhiêu?", None, "°C"),
            ("Mỗi cốc nước có {a} ml. Hỏi 4 cốc như thế có bao nhiêu mi-li-lít nước?", None, "ml")]
    k = ri(0, 3)
    if k == 0:
        a = ri(1, 9) * 100 + ch([0, 50])
        r = 1000 - a
        return mcq(rows[0][0].format(a=a), "%d ml" % r, ["%d ml" % x for x in (a, r + 100, 1000 + a)], "1 l = 1000 ml; 1000 − %d = %d (ml)." % (a, r))
    if k == 1:
        a, b = ri(100, 500), ri(100, 450)
        return mcq(rows[1][0].format(a=a, b=b), "%d g" % (a + b), ["%d g" % x for x in (abs(a - b), a + b + 100, a + b - 10)], "%d + %d = %d (g)." % (a, b, a + b))
    if k == 2:
        t, d = ri(18, 28), ri(2, 8)
        return mcq(rows[2][0].format(t=t, d=d), "%d °C" % (t + d), ["%d °C" % x for x in (t - d, t + d + 1, d)], "%d + %d = %d (°C)." % (t, d, t + d))
    a = ri(1, 4) * 50
    return mcq(rows[3][0].format(a=a), "%d ml" % (4 * a), ["%d ml" % x for x in (a + 4, 4 * a + a, 3 * a)], "%d × 4 = %d (ml)." % (a, 4 * a))


def u11():
    return U("mi-li-met-gam-mi-li-lit-nhiet-do", "H",
             "Nhận biết mi-li-mét, gam, mi-li-lít, độ C; quan hệ cm – mm, kg – g, l – ml; đọc nhiệt kế; tính và giải bài toán với các đơn vị đo.",
             "Mi-li-mét, gam, mi-li-lít, độ C", "Mi-li-mét, gam, mi-li-lít, độ C",
             "Phiếu bài tập Toán lớp 3: mi-li-mét, gam, mi-li-lít, nhiệt độ độ C, đổi đơn vị, đọc nhiệt kế, bài toán. 100 câu có đáp án.",
             "1 cm = 10 mm; 1 kg = 1000 g; 1 l = 1000 ml", "Đọc nhiệt kế ở đỉnh cột chất lỏng, đơn vị là độ C (°C).",
             ["1 cm = 10 mm, 1 m = 1000 mm.",
              "1 kg = 1000 g. 1 l = 1000 ml.",
              "Nhiệt kế: mỗi vạch nhỏ thường là 1 °C; đọc số ở đỉnh cột màu."],
             [("3 kg = ? g", ["1 kg = 1000 g.", "3 × 1000 = 3000."], "3000 g."),
              ("1 l sữa, rót ra 350 ml. Còn lại?", ["1 l = 1000 ml.", "1000 − 350 = 650."], "650 ml.")],
             [("1 kg = 100 g", "1 kg = 1000 g."),
              ("Lấy 1 l − 350 ml = 650 l", "Đổi 1 l = 1000 ml trước rồi mới trừ: 650 ml.")],
             [("Nhiệt độ cơ thể bình thường là bao nhiêu?", "Khoảng 36,5 °C đến 37 °C."),
              ("Gam dùng để cân những vật nào?", "Những vật nhẹ như gói kẹo, quả trứng, thư từ.")],
             [("Đổi đơn vị", [(named(m_doi3, "doi3"), 20)]),
              ("Chọn đơn vị thích hợp", [(named(m_dv3, "dv3"), 12), (named(m_doi3, "doi3"), 8)]),
              ("Đọc nhiệt kế", [(named(m_nhiet, "nhiet"), 20)]),
              ("Tính với mm, g, ml", [(named(m_tinh_dv, "tinh_dv"), 20)]),
              ("Bài toán", [(named(m_bai_dv3, "bai_dv3"), 20)])])


# ------------------------------------------------------------ 12. Nhân, chia số có ba chữ số với số có một chữ số
def m_nhan3():
    a, b = ri(100, 499), ri(2, 9)
    if a * b > 999:
        return None
    r = a * b
    f = dat_tinh([str(a), str(b)], "×")
    return mcq("Đặt tính rồi tính: %d × %d%s" % (a, b, f), num(r), [num(x) for x in (r + 10, r - 10, r + b, r + 100) if x > 0],
               "Nhân lần lượt từ phải sang trái, nhớ khi cần. Kết quả %d." % r)


def m_chia3():
    d = ri(2, 9)
    q = ri(100 // d + 1, 999 // d)
    n = q * d
    if n < 100:
        return None
    w = [q + 1, q - 1, q + 10, q * 10 if q < 100 else q - 10]
    if "0" in str(q)[1:]:
        w.insert(0, int(str(q).replace("0", "", 1)))   # quên viết chữ số 0 ở thương
    return mcq("Tính: %d : %d = ?" % (n, d), num(q), [num(x) for x in w if x > 0],
               "Chia từ hàng trăm. Thử lại: %d × %d = %d." % (q, d, n))


def u12():
    return U("nhan-chia-so-co-ba-chu-so-voi-so-co-mot-chu-so", "S",
             "Nhân, chia số có ba chữ số với (cho) số có một chữ số; chia hết và chia có dư; giải bài toán.",
             "Nhân, chia số có ba chữ số với số có một chữ số", "Nhân, chia số có ba chữ số",
             "Phiếu bài tập Toán lớp 3: nhân số có ba chữ số với số có một chữ số, chia số có ba chữ số cho số có một chữ số, có dư. 100 câu có đáp án.",
             "Nhân từ phải sang trái; chia từ trái sang phải", "Chia có thương có chữ số 0: nhớ viết 0 khi không chia được.",
             ["Nhân: bắt đầu từ hàng đơn vị, nhớ sang hàng tiếp theo.",
              "Chia: bắt đầu từ hàng trăm; mỗi lần chia, nhân, trừ rồi hạ chữ số tiếp theo.",
              "Nếu hạ xuống mà nhỏ hơn số chia, viết 0 vào thương."],
             [("213 × 4 = ?", ["3 × 4 = 12, viết 2 nhớ 1.", "1 × 4 = 4, thêm 1 là 5.", "2 × 4 = 8."], "852."),
              ("824 : 4 = ?", ["8 : 4 = 2.", "Hạ 2: 2 : 4 = 0, viết 0.", "Hạ 4: 24 : 4 = 6."], "206.")],
             [("824 : 4 = 26 (bỏ sót chữ số 0)", "Hạ 2 mà không chia được thì viết 0 vào thương: 206."),
              ("Nhân quên số nhớ", "Mỗi lần nhân được 10 trở lên phải nhớ sang hàng bên trái.")],
             [("Làm sao kiểm tra phép chia?", "Nhân thương với số chia (cộng số dư nếu có) phải bằng số bị chia."),
              ("Thương có mấy chữ số?", "Nếu chữ số hàng trăm của số bị chia nhỏ hơn số chia thì thương có hai chữ số.")],
             [("Nhân số có ba chữ số", [(named(m_nhan3, "nhan3"), 20)]),
              ("Chia hết", [(named(m_chia3, "chia3"), 20)]),
              ("Chia có dư", [(div_rem(100, 999, 2, 9), 20)]),
              ("Tìm số", [(find_factor(20, 120, 2, 8), 20)]),
              ("Bài toán", [(word_mul(100, 300, 2, 3), 10), (word_div(20, 150, 2, 6), 10)])])


# ------------------------------------------------------------ 13. Biểu thức số
def m_bieu_thuc(kind):
    def mk():
        if kind == "pm":
            a, b, c = ri(100, 500), ri(10, 300), ri(10, 200)
            o1, o2 = ch("+-"), ch("+-")
            v1 = a + b if o1 == "+" else a - b
            r = v1 + c if o2 == "+" else v1 - c
            if v1 < 0 or r < 0:
                return None
            ex = "%d %s %d %s %d" % (a, "+" if o1 == "+" else "−", b, "+" if o2 == "+" else "−", c)
            wv = (b + c if o2 == "+" else b - c)
            wr = a + wv if o1 == "+" else a - wv
            return mcq("Tính giá trị của biểu thức: %s" % ex, num(r), [num(wr) if wr >= 0 and wr != r else num(r + 10), num(r + 1), num(r + 100)],
                       "Chỉ có cộng, trừ: tính từ trái sang phải. %s = %d." % (ex, r))
        if kind == "md":
            a, b, c = ri(2, 9), ri(2, 9), ri(2, 9)
            n = a * b * c
            if n > 999:
                return None
            ex = "%d : %d × %d" % (a * b, a, c) if ri(0, 1) else "%d × %d : %d" % (a, b * c, b)
            r = (a * b // a) * c if ":" in ex.split()[1] else a * (b * c) // b
            return mcq("Tính giá trị của biểu thức: %s" % ex, num(r), [num(r + 1), num(r * 2), num(max(1, r // 2))],
                       "Chỉ có nhân, chia: tính từ trái sang phải. Kết quả %d." % r)
        if kind == "mix":
            a, b, c = ri(10, 200), ri(2, 9), ri(2, 9)
            if ri(0, 1):
                ex = "%d + %d × %d" % (a, b, c)
                r = a + b * c
                w = (a + b) * c
            else:
                if a < b * c:
                    return None
                ex = "%d − %d × %d" % (a, b, c)
                r = a - b * c
                w = (a - b) * c
            return mcq("Tính giá trị của biểu thức: %s" % ex, num(r), [num(w), num(r + 1), num(r + 10)],
                       "Nhân, chia trước; cộng, trừ sau. %s = %d." % (ex, r))
        a, b, c = ri(10, 90), ri(2, 40), ri(2, 9)
        if ri(0, 1):
            ex = "(%d + %d) × %d" % (a, b, c)
            r = (a + b) * c
            w = a + b * c
        else:
            if a <= b:
                return None
            ex = "(%d − %d) × %d" % (a, b, c)
            r = (a - b) * c
            w = a - b * c
        if r > 999 or w < 0:
            return None
        return mcq("Tính giá trị của biểu thức: %s" % ex, num(r), [num(w), num(r + c), num(r - c)],
                   "Tính trong ngoặc trước. %s = %d." % (ex, r))
    return named(mk, "bieu_thuc_" + kind)


def _ev(ex):
    v = eval(ex.replace("×", "*").replace(":", "//").replace("−", "-"))
    return v


def _rand_ex(kind):
    """biểu thức có hai phép tính, giá trị là số tự nhiên"""
    if kind == "mix":
        a, b, c = ri(10, 200), ri(2, 9), ri(2, 9)
        o = ch(["+", "−"])
        ex = "%d %s %d × %d" % (a, o, b, c)
    elif kind == "par":
        a, b, c = ri(10, 90), ri(2, 40), ri(2, 9)
        o = ch(["+", "−"])
        ex = "(%d %s %d) × %d" % (a, o, b, c)
    elif kind == "div":
        b, q = ri(2, 9), ri(2, 12)
        a = ri(10, 200)
        ex = "%d + %d : %d" % (a, b * q, b) if ri(0, 1) else "%d : %d + %d" % (b * q, b, a)
    else:
        a, b, c = ri(100, 500), ri(10, 300), ri(10, 200)
        ex = "%d %s %d %s %d" % (a, ch(["+", "−"]), b, ch(["+", "−"]), c)
    v = _ev(ex)
    if v < 0 or v > 999 or ("//" in ex):
        return None
    if ":" in ex:
        parts = ex.replace("(", "").replace(")", "").split()
        i = parts.index(":")
        if int(parts[i - 1]) % int(parts[i + 1]):
            return None
    return ex, v


def _wrong_ex(ex):
    """tính sai thứ tự: từ trái sang phải, bỏ ngoặc"""
    t = ex.replace("(", "").replace(")", "").split()
    if len(t) != 5:
        return None
    x = _ev(" ".join(t[:3]))
    w = _ev("%d %s %s" % (x, t[3], t[4]))
    return w


def m_bt_more(kind):
    def mk():
        r = _rand_ex(ch(["mix", "par", "div", "pm"]) if kind != "box" else ch(["mix", "div"]))
        if not r:
            return None
        ex, v = r
        if kind == "first":
            t = ex.replace("(", "( ").replace(")", " )").split()
            if "(" in t:
                i = t.index("(")
                first = " ".join(t[i + 1:i + 4])
            else:
                ops = [j for j, x in enumerate(t) if x in ("×", ":")]
                j = ops[0] if ops else 1
                first = " ".join(t[j - 1:j + 2])
            t2 = [x for x in t if x not in "()"]
            cands = [" ".join(t2[0:3]), " ".join(t2[2:5])]
            wr = [c for c in cands if c != first]
            if not wr:
                return None
            wr += [" ".join([t2[0], t2[3], t2[4]]), " ".join([t2[2], t2[3], t2[0]])]
            return mcq("Trong biểu thức %s, phép tính nào phải làm trước?" % ex, first, wr,
                       "Ngoặc trước; nhân, chia trước cộng, trừ; còn lại từ trái sang phải. Làm %s trước, %s = %s." % (first, ex, num(v)))
        if kind == "right":
            w = _wrong_ex(ex)
            if w is None or w == v or w < 0:
                return None
            A = name()
            if ri(0, 1):
                shown = w
                good = "Sai, kết quả đúng là %s" % num(v)
                bad = ["Đúng", "Sai, kết quả đúng là %s" % num(w + 10), "Sai, kết quả đúng là %s" % num(v + 1)]
            else:
                shown = v
                good = "Đúng"
                bad = ["Sai, kết quả đúng là %s" % num(w), "Sai, kết quả đúng là %s" % num(v + 10), "Sai, kết quả đúng là %s" % num(v + 1)]
            return mcq("%s tính: %s = %s. %s tính đúng hay sai?" % (A, ex, num(shown), A), good, bad,
                       "Theo đúng thứ tự thực hiện: %s = %s." % (ex, num(v)))
        if kind == "value":
            others = []
            for _ in range(30):
                r2 = _rand_ex(ch(["mix", "par", "div", "pm"]))
                if r2 and r2[1] != v and r2[0] not in others:
                    others.append(r2[0])
                if len(others) == 3:
                    break
            t = ex.replace("(", "").replace(")", "")
            if "(" in ex and _ev(t) != v:
                others.insert(0, t)
            return mcq("Biểu thức nào có giá trị bằng %s?" % num(v), ex, others[:4],
                       "%s = %s." % (ex, num(v)))
        if kind == "cmp":
            exs = [r]
            for _ in range(40):
                r2 = _rand_ex(ch(["mix", "par", "div", "pm"]))
                if r2 and all(r2[1] != y for _, y in exs):
                    exs.append(r2)
                if len(exs) == 4:
                    break
            if len(exs) < 4:
                return None
            big = max(exs, key=lambda z: z[1])
            sm = min(exs, key=lambda z: z[1])
            if ri(0, 1):
                big, word = sm, "bé nhất"
            else:
                word = "lớn nhất"
            return mcq("Trong các biểu thức %s, biểu thức nào có giá trị %s?" % ("; ".join(z[0] for z in exs), word), big[0], [z[0] for z in exs if z is not big],
                       "Tính giá trị từng biểu thức: " + "; ".join("%s = %s" % (z[0], num(z[1])) for z in exs) + ".")
        # box: tìm số trong ô
        t = ex.split()
        idx = [0, 2, 4]
        k = ch(idx)
        ans = int(t[k])
        t[k] = "□"
        e = " ".join(t)
        wr = [ans + 1, ans - 1, ans + 10, ans * 2]
        return mcq("Số thích hợp điền vào ô □ là: %s = %s" % (e, num(v)), num(ans), [num(x) for x in wr if x > 0 and x != ans],
                   "Thay số vào: %s = %s." % (ex, num(v)))
    return named(mk, "bt_more_" + kind)


def m_bt_bai():
    A = name()
    a, b, c = ri(2, 6), ri(3, 9) * 1000, ri(5, 20) * 1000
    return mcq("%s mua %d quyển vở, mỗi quyển giá %s, và một hộp bút giá %s. Biểu thức nào tính số tiền %s phải trả?" % (A, a, dong(b), dong(c), A),
               "%d × %s + %s" % (a, num(b), num(c)), ["(%d + %s) × %s" % (a, num(b), num(c)), "%s × %s + %d" % (num(b), num(c), a), "%d + %s + %s" % (a, num(b), num(c))],
               "Tiền vở: %d × %s; cộng tiền hộp bút: %d × %s + %s = %s." % (a, num(b), a, num(b), num(c), dong(a * b + c)))


def u13():
    return U("bieu-thuc-so", "S",
             "Làm quen với biểu thức số; tính giá trị biểu thức có đến hai dấu phép tính, có hoặc không có dấu ngoặc.",
             "Biểu thức số. Tính giá trị của biểu thức", "Biểu thức số",
             "Phiếu bài tập Toán lớp 3: tính giá trị biểu thức số, thứ tự thực hiện phép tính, biểu thức có dấu ngoặc. 100 câu có đáp án.",
             "Ngoặc trước; nhân, chia trước cộng, trừ", "Chỉ có cộng, trừ (hoặc chỉ nhân, chia): tính từ trái sang phải.",
             ["Biểu thức chỉ có cộng, trừ hoặc chỉ có nhân, chia: tính từ trái sang phải.",
              "Có cả cộng, trừ và nhân, chia: làm nhân, chia trước, cộng, trừ sau.",
              "Có dấu ngoặc: tính trong ngoặc trước."],
             [("60 + 5 × 4 = ?", ["5 × 4 = 20.", "60 + 20 = 80."], "80."),
              ("(60 + 5) × 4 = ?", ["60 + 5 = 65.", "65 × 4 = 260."], "260.")],
             [("60 + 5 × 4 = 65 × 4 = 260", "Phải nhân trước: 60 + 20 = 80."),
              ("Bỏ qua dấu ngoặc", "Luôn tính trong ngoặc trước.")],
             [("Vì sao phải có quy tắc thứ tự?", "Để mọi người tính cùng một biểu thức đều ra một kết quả."),
              ("Dấu ngoặc dùng khi nào?", "Khi muốn một phép cộng, trừ được làm trước phép nhân, chia.")],
             [("Chỉ có cộng, trừ", [(m_bieu_thuc("pm"), 14), (m_bt_more("right"), 6)]),
              ("Chỉ có nhân, chia", [(m_bieu_thuc("md"), 14), (m_bt_more("first"), 6)]),
              ("Nhân, chia trước", [(m_bieu_thuc("mix"), 12), (m_bt_more("first"), 4), (m_bt_more("box"), 4)]),
              ("Biểu thức có ngoặc", [(m_bieu_thuc("par"), 12), (m_bt_more("value"), 4), (m_bt_more("cmp"), 4)]),
              ("Bài toán", [(named(m_bt_bai, "bt_bai"), 14), (m_bt_more("right"), 3), (m_bt_more("box"), 3)])])


# ------------------------------------------------------------ 14. So sánh số lớn gấp mấy lần số bé
def m_gap_may():
    b, k = ri(2, 20), ri(2, 9)
    a = b * k
    if ri(0, 1):
        return mcq("Số lớn là %d, số bé là %d. Số lớn gấp mấy lần số bé?" % (a, b), "%d lần" % k, ["%d lần" % x for x in (a - b, k + 1, k - 1 if k > 2 else k + 2)],
                   "%d : %d = %d. Số lớn gấp %d lần số bé." % (a, b, k, k))
    return mcq("Số bé bằng một phần mấy số lớn? Số lớn %d, số bé %d." % (a, b), phan_txt(k), [phan_txt(x) for x in (k + 1, k - 1 if k > 2 else k + 2, a - b if a - b < 100 else k + 3)],
               "%d : %d = %d nên số bé bằng 1/%d số lớn." % (a, b, k, k))


def phan_txt(k):
    return "<span class='fr'><span class='fn'>1</span><span class='fd'>%d</span></span>" % k


def m_gap_may_bai():
    A, B = two_names()
    b, k = ri(2, 12), ri(2, 8)
    a = b * k
    rows = [("Đoạn thẳng AB dài %d cm, đoạn CD dài %d cm. Đoạn AB dài gấp mấy lần đoạn CD?" % (a, b), "lần"),
            ("%s có %d quyển truyện, %s có %d quyển truyện. Số truyện của %s gấp mấy lần số truyện của %s?" % (A, a, B, b, A, B), "lần"),
            ("Con gà nặng %d kg, con ngỗng nặng %d kg. Con ngỗng nặng gấp mấy lần con gà?" % (b, a), "lần"),
            ("Mẹ %d tuổi, con %d tuổi. Tuổi mẹ gấp mấy lần tuổi con?" % (a, b), "lần")]
    t, _ = ch(rows)
    if "tuổi" in t and not (4 <= b <= 10 and 25 <= a <= 45):
        return None
    if "gà" in t and not (b <= 3 and a <= 9):
        return None
    return mcq(t, "%d lần" % k, ["%d lần" % x for x in (a - b, k + 1, k - 1 if k > 2 else k + 2)], "%d : %d = %d (lần)." % (a, b, k))


def u14():
    return U("so-sanh-so-lon-gap-may-lan-so-be", "S",
             "So sánh số lớn gấp mấy lần số bé; so sánh số bé bằng một phần mấy số lớn; giải bài toán.",
             "So sánh số lớn gấp mấy lần số bé", "Số lớn gấp mấy lần số bé",
             "Phiếu bài tập Toán lớp 3: số lớn gấp mấy lần số bé, số bé bằng một phần mấy số lớn, bài toán so sánh. 100 câu có đáp án.",
             "Lấy số lớn chia cho số bé", "24 : 6 = 4: 24 gấp 4 lần 6; 6 bằng 1/4 của 24.",
             ["Muốn biết số lớn gấp mấy lần số bé, lấy số lớn chia cho số bé.",
              "Số bé bằng một phần mấy số lớn: cũng lấy số lớn chia số bé, rồi viết 1/kết quả.",
              "Khác với «hơn bao nhiêu» (phép trừ)."],
             [("30 gấp mấy lần 5?", ["30 : 5 = 6."], "6 lần."),
              ("8 bằng một phần mấy của 32?", ["32 : 8 = 4."], "1/4.")],
             [("Lấy 30 − 5 = 25 lần", "«Gấp mấy lần» là phép chia: 30 : 5 = 6."),
              ("Lấy số bé chia số lớn", "Luôn lấy số lớn chia cho số bé.")],
             [("«Gấp mấy lần» và «hơn bao nhiêu» khác nhau ra sao?", "30 hơn 5 là 25 (trừ); 30 gấp 5 là 6 lần (chia)."),
              ("Kết quả có viết đơn vị không?", "Viết «lần», ví dụ 6 lần.")],
             [("Số lớn gấp mấy lần số bé", [(named(m_gap_may, "gap_may"), 20)]),
              ("Một phần mấy", [(named(m_gap_may, "gap_may"), 20)]),
              ("Gấp lên, giảm đi", [(named(m_gap_giam, "gap_giam"), 20)]),
              ("Luyện tập", [(div(2, 9, 2, 12), 20)]),
              ("Bài toán", [(named(m_gap_may_bai, "gap_may_bai"), 20)])])


# ------------------------------------------------------------ 15. Các số đến 10 000
LAMA = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def lama(n):
    s = ""
    for v_, sym in [(20, "XX")] if n == 20 else []:
        pass
    for v_, sym in LAMA:
        while n >= v_:
            s += sym
            n -= v_
    return s


def m_lama():
    n = ri(1, 20)
    if ri(0, 1):
        return mcq("Chữ số La Mã %s là số nào?" % lama(n), num(n), [num(x) for x in (n + 1, n - 1 if n > 1 else n + 2, n + 10 if n <= 10 else n - 10, n + 2) if x != n],
                   "I = 1, V = 5, X = 10. Chữ đứng trước nhỏ hơn thì trừ, đứng sau thì cộng.")
    w = [lama(x) for x in (n + 1, n - 1 if n > 1 else n + 2, n + 5 if n + 5 <= 20 else n - 5)]
    if n in (4, 9, 14, 19):
        w.insert(0, ("IIII" if n % 5 == 4 and n < 5 else lama(n - 4) + "IIII" if n == 9 else lama(n - 4) + "IIII"))
    return mcq("Số %d viết bằng chữ số La Mã là gì?" % n, lama(n), w, "%d viết là %s." % (n, lama(n)))


def u15():
    return U("cac-so-den-10-000", "S",
             "Đọc, viết, so sánh, sắp xếp các số đến 10 000; cấu tạo số có bốn chữ số; làm tròn đến hàng chục, hàng trăm; làm quen chữ số La Mã.",
             "Các số đến 10 000. Làm tròn số, chữ số La Mã", "Các số đến 10 000",
             "Phiếu bài tập Toán lớp 3: số có bốn chữ số, đọc viết so sánh số đến 10 000, làm tròn đến hàng chục, hàng trăm, chữ số La Mã. 100 câu có đáp án.",
             "Số có bốn chữ số: nghìn, trăm, chục, đơn vị", "3674 = 3000 + 600 + 70 + 4, đọc là ba nghìn sáu trăm bảy mươi tư.",
             ["Số có bốn chữ số gồm các hàng: nghìn, trăm, chục, đơn vị. 10 nghìn = 10 000.",
              "So sánh: số nào có nhiều chữ số hơn thì lớn hơn; cùng số chữ số thì so sánh từ hàng cao nhất.",
              "Làm tròn đến hàng chục: nhìn chữ số hàng đơn vị; từ 5 trở lên thì làm tròn lên.",
              "Chữ số La Mã: I = 1, V = 5, X = 10."],
             [("Làm tròn 4567 đến hàng trăm.", ["Chữ số hàng chục là 6 ≥ 5.", "Làm tròn lên."], "4600."),
              ("XIV là số nào?", ["X = 10, IV = 4."], "14.")],
             [("Đọc 4007 là bốn nghìn bảy", "Đọc là bốn nghìn không trăm linh bảy."),
              ("Làm tròn 4567 đến hàng trăm được 4500", "Chữ số hàng chục 6 ≥ 5 nên làm tròn lên: 4600.")],
             [("Chữ số La Mã còn dùng ở đâu?", "Trên mặt đồng hồ, đánh số chương sách, tên thế kỉ."),
              ("Làm tròn số để làm gì?", "Để ước lượng nhanh, ví dụ giá 4980 đồng khoảng 5000 đồng.")],
             [("Đọc, viết số", [(doc_so(1000, 9999), 20)]),
              ("Cấu tạo số", [(place_value(1000, 9999), 10), (expand(1000, 9999), 10)]),
              ("So sánh, sắp xếp", [(compare_big(1000, 9999), 10), (m_xep(1000, 9999), 10)]),
              ("Làm tròn số", [(lam_tron(100, 9999, [10, 100]), 20)]),
              ("Chữ số La Mã", [(named(m_lama, "lama"), 20)])])


# ------------------------------------------------------------ 16. Chu vi, diện tích
def rect_svg(a, b, unit="cm", grid=False):
    sc = min(200 / max(a, b), 22)
    W, H = a * sc, b * sc
    s = ["<rect x='30' y='20' width='%.1f' height='%.1f' fill='%s' stroke='%s' stroke-width='2'/>" % (W, H, FILL, GREEN)]
    if grid:
        for i in range(1, a):
            s.append(line(30 + i * sc, 20, 30 + i * sc, 20 + H, GREEN, 0.8))
        for j in range(1, b):
            s.append(line(30, 20 + j * sc, 30 + W, 20 + j * sc, GREEN, 0.8))
    if unit:
        s.append(text(30 + W / 2, 14, "%d %s" % (a, unit), 13, col=RED))
        s.append(text(30 + W + 6, 20 + H / 2 + 4, "%d %s" % (b, unit), 13, anchor="start", col=RED))
    return pic(svg_wrap(int(W) + 90, int(H) + 34, "".join(s), "hình chữ nhật"), "hình chữ nhật %d × %d" % (a, b))


def m_chu_vi():
    k = ri(0, 3)
    if k == 0:
        a, b = ri(3, 20), ri(2, 15)
        if a == b:
            return None
        return mcq("Tính chu vi hình chữ nhật có chiều dài %d cm, chiều rộng %d cm.%s" % (a, b, rect_svg(a, b)), "%d cm" % (2 * (a + b)),
                   ["%d cm" % x for x in (a + b, a * b, 2 * a + b)], "Chu vi = (dài + rộng) × 2 = (%d + %d) × 2 = %d (cm)." % (a, b, 2 * (a + b)))
    if k == 1:
        a = ri(2, 25)
        return mcq("Tính chu vi hình vuông có cạnh %d cm." % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, a * a if a * a != 4 * a else a + 4, a + 4)],
                   "Chu vi hình vuông = cạnh × 4 = %d × 4 = %d (cm)." % (a, 4 * a))
    if k == 2:
        a, b, c = ri(3, 15), ri(3, 15), ri(3, 15)
        if a + b <= c or a + c <= b or b + c <= a:
            return None
        return mcq("Tính chu vi hình tam giác có độ dài các cạnh %d cm, %d cm, %d cm." % (a, b, c), "%d cm" % (a + b + c),
                   ["%d cm" % x for x in (a + b, a * 3, a + b + c + 1)], "Chu vi = %d + %d + %d = %d (cm)." % (a, b, c, a + b + c))
    a, b, c, d = [ri(3, 15) for _ in range(4)]
    return mcq("Tính chu vi hình tứ giác có độ dài các cạnh %d cm, %d cm, %d cm, %d cm." % (a, b, c, d), "%d cm" % (a + b + c + d),
               ["%d cm" % x for x in (a + b + c, (a + b) * 2, a + b + c + d + 1)], "Chu vi = %d + %d + %d + %d = %d (cm)." % (a, b, c, d, a + b + c + d))


def m_dien_tich():
    k = ri(0, 2)
    if k == 0:
        a, b = ri(2, 9), ri(2, 6)
        return mcq("Hình chữ nhật gồm các ô vuông 1 cm². Diện tích hình là bao nhiêu?%s" % rect_svg(a, b, "", True), "%d cm²" % (a * b),
                   ["%d cm²" % x for x in (2 * (a + b), a + b, a * b + a)], "Có %d hàng, mỗi hàng %d ô: %d × %d = %d (cm²)." % (b, a, a, b, a * b))
    if k == 1:
        a, b = ri(3, 20), ri(2, 12)
        if a == b:
            return None
        return mcq("Tính diện tích hình chữ nhật có chiều dài %d cm, chiều rộng %d cm." % (a, b), "%d cm²" % (a * b),
                   ["%d cm²" % (2 * (a + b)), "%d cm" % (a * b), "%d cm²" % (a + b)], "Diện tích = dài × rộng = %d × %d = %d (cm²)." % (a, b, a * b))
    a = ri(2, 15)
    return mcq("Tính diện tích hình vuông có cạnh %d cm." % a, "%d cm²" % (a * a),
               ["%d cm²" % (4 * a) if 4 * a != a * a else "%d cm²" % (2 * a), "%d cm" % (a * a), "%d cm²" % (a + a + 1)], "Diện tích = cạnh × cạnh = %d × %d = %d (cm²)." % (a, a, a * a))


def m_cv_dt_bai():
    rows = ["Một tấm bìa hình chữ nhật dài {a} cm, rộng {b} cm. Tính {x} tấm bìa.",
            "Một mảnh vườn hình chữ nhật có chiều dài {a} m, chiều rộng {b} m. Tính {x} mảnh vườn.",
            "Một viên gạch hình vuông cạnh {a} cm. Tính {x} viên gạch."]
    t = ch(rows)
    a, b = ri(3, 30), ri(2, 20)
    u_ = "m" if " m," in t else "cm"
    x = ch(["chu vi", "diện tích"])
    if "vuông" in t:
        b = a
    elif a <= b:
        return None
    if x == "chu vi":
        r, ans = 2 * (a + b), "%d %s" % (2 * (a + b), u_)
        w = ["%d %s²" % (a * b, u_), "%d %s" % (a + b, u_), "%d %s" % (2 * a + b, u_)]
        e = "Chu vi = (%d + %d) × 2 = %d (%s)." % (a, b, r, u_)
    else:
        r, ans = a * b, "%d %s²" % (a * b, u_)
        w = ["%d %s" % (2 * (a + b), u_), "%d %s²" % (2 * (a + b), u_), "%d %s²" % (a + b, u_)]
        e = "Diện tích = %d × %d = %d (%s²)." % (a, b, r, u_)
    return mcq(t.format(a=a, b=b, x=x), ans, w, e)


def u16():
    return U("chu-vi-va-dien-tich", "H",
             "Tính chu vi hình tam giác, hình tứ giác, hình chữ nhật, hình vuông; làm quen với diện tích, xăng-ti-mét vuông; tính diện tích hình chữ nhật, hình vuông.",
             "Chu vi và diện tích hình chữ nhật, hình vuông", "Chu vi, diện tích",
             "Phiếu bài tập Toán lớp 3: chu vi hình tam giác, tứ giác, hình chữ nhật, hình vuông; diện tích, cm², diện tích hình chữ nhật, hình vuông. 100 câu có đáp án.",
             "Chu vi: tổng các cạnh. Diện tích: dài × rộng", "Chu vi hình chữ nhật = (dài + rộng) × 2; đơn vị diện tích là cm².",
             ["Chu vi là tổng độ dài các cạnh của hình.",
              "Chu vi hình chữ nhật = (dài + rộng) × 2; chu vi hình vuông = cạnh × 4.",
              "Diện tích hình chữ nhật = dài × rộng; diện tích hình vuông = cạnh × cạnh. Đơn vị: cm²."],
             [("Hình chữ nhật dài 8 cm, rộng 5 cm.", ["Chu vi: (8 + 5) × 2 = 26 (cm).", "Diện tích: 8 × 5 = 40 (cm²)."], "26 cm; 40 cm²."),
              ("Hình vuông cạnh 6 cm.", ["Chu vi: 6 × 4 = 24 (cm).", "Diện tích: 6 × 6 = 36 (cm²)."], "24 cm; 36 cm².")],
             [("Nhầm chu vi với diện tích", "Chu vi đo đường bao quanh (cm); diện tích đo phần bên trong (cm²)."),
              ("Chu vi hình chữ nhật = dài + rộng", "Phải nhân 2 vì có hai chiều dài và hai chiều rộng.")],
             [("Xăng-ti-mét vuông là gì?", "Là diện tích hình vuông có cạnh 1 cm, viết tắt cm²."),
              ("Hai hình cùng chu vi có cùng diện tích không?", "Không chắc. Hình 6 cm × 2 cm và hình 4 cm × 4 cm cùng chu vi 16 cm nhưng diện tích là 12 cm² và 16 cm².")],
             [("Chu vi", [(named(m_chu_vi, "chu_vi"), 20)]),
              ("Diện tích", [(named(m_dien_tich, "dien_tich"), 20)]),
              ("Chu vi hay diện tích?", [(named(m_cv_dt_bai, "cv_dt_bai"), 20)]),
              ("Luyện tập", [(named(m_chu_vi, "chu_vi"), 10), (named(m_dien_tich, "dien_tich"), 10)]),
              ("Bài toán", [(named(m_cv_dt_bai, "cv_dt_bai"), 20)])])


# ------------------------------------------------------------ 17. Cộng, trừ, nhân, chia trong phạm vi 10 000
def m_cot4(op):
    def mk():
        if op == "+":
            a, b = ri(1000, 8999), ri(100, 8999)
            if a + b > 9999:
                return None
            r = a + b
        elif op == "-":
            a, b = ri(2000, 9999), ri(100, 8999)
            if b >= a:
                return None
            r = a - b
        elif op == "×":
            a, b = ri(1000, 4999), ri(2, 9)
            r = a * b
            if r > 9999:
                return None
        else:
            b = ri(2, 9)
            q = ri(1000 // b + 1, 9999 // b)
            a, r = q * b, q
        w = [r + 10, r - 10, r + 100, r - 1000 if r > 1000 else r + 1000]
        if op == ":" and "0" in str(r)[1:]:
            w.insert(0, int(str(r).replace("0", "", 1)))
        q_ = "Tính: %s %s %s = ?" % (num(a), op if op != "-" else "−", num(b))
        return mcq(q_, num(r), [num(x) for x in w if x > 0], "%s %s %s = %s." % (num(a), op if op != "-" else "−", num(b), num(r)))
    return named(mk, "cot4" + op)


def u17():
    return U("cong-tru-nhan-chia-trong-pham-vi-10-000", "S",
             "Cộng, trừ các số trong phạm vi 10 000 (có nhớ không quá hai lần); nhân số có bốn chữ số với số có một chữ số; chia số có bốn chữ số cho số có một chữ số.",
             "Cộng, trừ, nhân, chia trong phạm vi 10 000", "Tính trong phạm vi 10 000",
             "Phiếu bài tập Toán lớp 3: cộng, trừ, nhân, chia số có bốn chữ số trong phạm vi 10 000, tính nhẩm, bài toán. 100 câu có đáp án.",
             "Đặt tính thẳng cột, làm lần lượt từng hàng", "Nhân, cộng, trừ: từ phải sang trái. Chia: từ trái sang phải.",
             ["Cộng, trừ: đặt tính thẳng hàng nghìn, trăm, chục, đơn vị; tính từ phải sang trái.",
              "Nhân số có bốn chữ số với số có một chữ số: nhân lần lượt từ hàng đơn vị, nhớ sang hàng trên.",
              "Chia: bắt đầu từ hàng cao nhất; hạ xuống không chia được thì viết 0 vào thương."],
             [("2456 × 3 = ?", ["6 × 3 = 18 viết 8 nhớ 1; 5 × 3 + 1 = 16 viết 6 nhớ 1; 4 × 3 + 1 = 13 viết 3 nhớ 1; 2 × 3 + 1 = 7."], "7368."),
              ("4818 : 6 = ?", ["48 : 6 = 8; hạ 1: 1 : 6 = 0; hạ 8: 18 : 6 = 3."], "803.")],
             [("4818 : 6 = 83", "Thiếu chữ số 0 ở thương: 803."),
              ("Cộng không thẳng cột", "Đặt các hàng thẳng cột, bắt đầu từ hàng đơn vị.")],
             [("Tính nhẩm số tròn nghìn thế nào?", "3000 + 4000 = 7 nghìn = 7000; 8000 : 2 = 4 nghìn = 4000."),
              ("Làm sao biết kết quả hợp lí?", "Làm tròn để ước lượng: 2456 × 3 khoảng 2500 × 3 = 7500.")],
             [("Phép cộng", [(m_cot4("+"), 20)]),
              ("Phép trừ", [(m_cot4("-"), 20)]),
              ("Phép nhân", [(m_cot4("×"), 20)]),
              ("Phép chia", [(m_cot4(":"), 20)]),
              ("Bài toán", [(word_add(1000, 5000, 9999), 7), (word_sub(2000, 9999), 7), (word_mul(1000, 2000, 2, 4), 6)])])


# ------------------------------------------------------------ 18. Các số đến 100 000
def u18():
    return U("cac-so-den-100-000", "S",
             "Đọc, viết, so sánh, sắp xếp các số đến 100 000; cấu tạo số có năm chữ số; làm tròn đến hàng nghìn, hàng chục nghìn.",
             "Các số đến 100 000. Làm tròn số", "Các số đến 100 000",
             "Phiếu bài tập Toán lớp 3: số có năm chữ số, đọc viết so sánh số đến 100 000, làm tròn đến hàng nghìn, chục nghìn. 100 câu có đáp án.",
             "Số có năm chữ số: chục nghìn đến đơn vị", "45 213 đọc là bốn mươi lăm nghìn hai trăm mười ba.",
             ["Số có năm chữ số gồm: chục nghìn, nghìn, trăm, chục, đơn vị.",
              "Đọc từ trái sang phải: phần nghìn trước, phần trăm – chục – đơn vị sau.",
              "Làm tròn đến hàng nghìn: nhìn chữ số hàng trăm; từ 5 trở lên thì làm tròn lên."],
             [("Đọc số 70 405.", ["70 nghìn: bảy mươi nghìn.", "405: bốn trăm linh năm."], "Bảy mươi nghìn bốn trăm linh năm."),
              ("Làm tròn 36 720 đến hàng nghìn.", ["Chữ số hàng trăm là 7 ≥ 5."], "37 000.")],
             [("Viết bảy mươi nghìn bốn trăm linh năm thành 7405", "Cần đủ năm chữ số: 70 405."),
              ("Làm tròn 36 720 đến hàng nghìn được 36 000", "Chữ số hàng trăm 7 ≥ 5 nên làm tròn lên: 37 000.")],
             [("Vì sao viết 45 213 có dấu cách?", "Tách thành từng nhóm ba chữ số từ phải sang trái giúp đọc nhanh hơn."),
              ("Số 100 000 đọc thế nào?", "Đọc là một trăm nghìn; đây là số nhỏ nhất có sáu chữ số.")],
             [("Đọc, viết số", [(doc_so(10000, 99999), 20)]),
              ("Cấu tạo số", [(place_value(10000, 99999), 10), (expand(10000, 99999), 10)]),
              ("So sánh số", [(compare_big(10000, 99999), 20)]),
              ("Sắp xếp và số lớn nhất", [(m_xep(10000, 99999), 10), (m_lon_nhat(10000, 99999), 10)]),
              ("Làm tròn số", [(lam_tron(10000, 99999, [1000, 10000]), 20)])])


def u19():
    return U("cong-tru-trong-pham-vi-100-000", "S",
             "Cộng, trừ các số trong phạm vi 100 000 (có nhớ không quá hai lần); tính nhẩm số tròn nghìn; giải bài toán.",
             "Phép cộng, phép trừ trong phạm vi 100 000", "Cộng, trừ trong phạm vi 100 000",
             "Phiếu bài tập Toán lớp 3: cộng, trừ số có năm chữ số trong phạm vi 100 000, tính nhẩm, tìm thành phần, bài toán. 100 câu có đáp án.",
             "Thẳng cột từng hàng, tính từ phải sang trái", "45 678 + 12 345: cộng từng hàng, nhớ 1 khi được 10 trở lên.",
             ["Đặt tính thẳng hàng: chục nghìn, nghìn, trăm, chục, đơn vị.",
              "Tính từ phải sang trái, nhớ 1 khi cộng được 10 trở lên.",
              "Trừ: không trừ được thì mượn 1 ở hàng bên trái."],
             [("36 425 + 18 307 = ?", ["5 + 7 = 12 viết 2 nhớ 1; 2 + 0 + 1 = 3; 4 + 3 = 7; 6 + 8 = 14 viết 4 nhớ 1; 3 + 1 + 1 = 5."], "54 732."),
              ("70 000 − 25 000 = ?", ["70 nghìn − 25 nghìn = 45 nghìn."], "45 000.")],
             [("Đặt số có bốn chữ số lệch hàng", "Luôn thẳng hàng đơn vị bên phải."),
              ("Quên trừ số nhớ ở hàng tiếp theo", "Mượn ở hàng nào thì hàng đó phải trừ thêm 1.")],
             [("Tính nhẩm số tròn nghìn thế nào?", "Đếm theo nghìn: 30 000 + 50 000 là 30 nghìn + 50 nghìn = 80 nghìn."),
              ("Làm sao kiểm tra phép trừ?", "Hiệu + số trừ = số bị trừ.")],
             [("Tính nhẩm", [(add(1, 9, 10, None), 0)] if False else [(named(_tron_nghin, "tron_nghin"), 20)]),
              ("Phép cộng", [(add(10000, 60000, 99999, True), 20)]),
              ("Phép trừ", [(sub(20000, 99999, True), 20)]),
              ("Tìm số", [(missing_add(99999, 20000), 10), (missing_sub(99999, 20000), 10)]),
              ("Bài toán", [(word_add(10000, 50000, 99999), 10), (word_sub(20000, 99999), 10)])])


def _tron_nghin():
    a, b = ri(1, 90), ri(1, 90)
    if ri(0, 1):
        if a + b > 100:
            return None
        return mcq("Tính nhẩm: %s + %s = ?" % (num(1000 * a), num(1000 * b)), num(1000 * (a + b)), [num(100 * (a + b)), num(1000 * (a + b) + 1000), num(1000 * abs(a - b))],
                   "%d nghìn + %d nghìn = %d nghìn." % (a, b, a + b))
    if a <= b:
        return None
    return mcq("Tính nhẩm: %s − %s = ?" % (num(1000 * a), num(1000 * b)), num(1000 * (a - b)), [num(100 * (a - b)), num(1000 * (a - b) + 1000), num(1000 * (a + b)) if a + b <= 100 else num(1000 * (a - b) - 1000)],
               "%d nghìn − %d nghìn = %d nghìn." % (a, b, a - b))


# ------------------------------------------------------------ 20. Xem đồng hồ, tháng – năm
def m_gio_phut3():
    h, m = ri(1, 12), ri(1, 59)
    txt = "%d giờ %d phút" % (h, m)
    w = ["%d giờ %d phút" % (h, (m + 5) % 60 or 5), "%d giờ %d phút" % ((h % 12) + 1, m), "%d giờ %d phút" % (m // 5 if m >= 5 else 12, h * 5 % 60 or 5)]
    return mcq("Đồng hồ chỉ mấy giờ?%s" % dong_ho(h, m), txt, [x for x in w if x != txt] + ["%d giờ %d phút" % (h, m + 1 if m < 59 else m - 1)],
               "Kim ngắn chỉ giờ (%d giờ), kim dài chỉ phút: mỗi vạch nhỏ là 1 phút, được %d phút." % (h, m))


def m_kem():
    h = ri(1, 12)
    k = ch([5, 10, 15, 20])
    return mcq("%d giờ %d phút còn gọi là mấy giờ kém mấy phút?" % (h, 60 - k), "%d giờ kém %d phút" % ((h % 12) + 1, k),
               ["%d giờ kém %d phút" % (h, k), "%d giờ kém %d phút" % ((h % 12) + 1, 60 - k), "%d giờ %d phút" % ((h % 12) + 1, k)],
               "Còn %d phút nữa là %d giờ nên là %d giờ kém %d phút." % (k, (h % 12) + 1, (h % 12) + 1, k))


def m_khoang_tg():
    A = name()
    h, m = ri(6, 16), ri(0, 3) * 15
    d = ri(1, 9) * 5
    m2 = m + d
    h2 = h + m2 // 60
    m2 %= 60
    act = ch(["xem phim", "làm bài tập", "chơi cầu lông", "đọc truyện", "học đàn"])
    return mcq("%s bắt đầu %s lúc %d giờ %d phút và kết thúc lúc %d giờ %d phút. Hỏi %s %s trong bao nhiêu phút?" % (A, act, h, m, h2, m2, A, act),
               "%d phút" % d, ["%d phút" % x for x in (d + 5, d + 10, abs(m2 - m) if abs(m2 - m) != d else d + 15)] , "Đếm từ %d giờ %d phút đến %d giờ %d phút: %d phút." % (h, m, h2, m2, d))


def m_thang_nam():
    t = ri(1, 12)
    k = ri(0, 2)
    if k == 0 and t != 2:
        return mcq("Tháng %d có bao nhiêu ngày?" % t, "%d ngày" % THANG[t], ["%d ngày" % x for x in (30, 31, 28) if x != THANG[t]] + ["29 ngày"],
                   "Tháng %d có %d ngày." % (t, THANG[t]))
    if k == 1:
        k2 = ri(1, 11)
        t2 = (t + k2 - 1) % 12 + 1
        return mcq("Bây giờ là tháng %d. Hỏi %d tháng nữa là tháng mấy?" % (t, k2), "Tháng %d" % t2,
                   ["Tháng %d" % x for x in ((t2 % 12) + 1, (t2 - 2) % 12 + 1, t + k2 if t + k2 != t2 else (t2 + 2) % 12 + 1)], "Đếm tiếp %d tháng từ tháng %d: tháng %d." % (k2, t, t2))
    rows = [("Một năm có bao nhiêu tháng?", "12 tháng", ["10 tháng", "7 tháng", "24 tháng"]),
            ("Một năm thường có bao nhiêu ngày?", "365 ngày", ["366 ngày", "360 ngày", "300 ngày"]),
            ("Tháng 2 năm thường có bao nhiêu ngày?", "28 ngày", ["29 ngày", "30 ngày", "31 ngày"]),
            ("Những tháng nào có 30 ngày?", "Tháng 4, 6, 9, 11", ["Tháng 1, 3, 5, 7", "Tháng 2, 4, 6, 8", "Tháng 8, 10, 12, 2"])]
    q, a, w = ch(rows)
    return mcq(q, a, w, "%s." % a)


def u20():
    return U("xem-dong-ho-thang-nam", "H",
             "Xem đồng hồ chính xác đến từng phút; đọc giờ kém; tính khoảng thời gian; nhận biết các tháng trong năm, số ngày trong tháng.",
             "Xem đồng hồ, tháng – năm", "Xem đồng hồ, tháng và năm",
             "Phiếu bài tập Toán lớp 3: xem đồng hồ đến từng phút, giờ kém, khoảng thời gian, các tháng trong năm, số ngày trong tháng. 100 câu có đáp án.",
             "Kim dài chỉ phút: mỗi vạch nhỏ là 1 phút", "8 giờ 50 phút còn gọi là 9 giờ kém 10 phút.",
             ["Kim ngắn chỉ giờ, kim dài chỉ phút. Mỗi số trên mặt đồng hồ cách nhau 5 phút, mỗi vạch nhỏ là 1 phút.",
              "Khi kim dài đã qua số 6, có thể đọc là «giờ sau kém … phút».",
              "Một năm có 12 tháng. Tháng 4, 6, 9, 11 có 30 ngày; tháng 2 có 28 hoặc 29 ngày; các tháng còn lại có 31 ngày."],
             [("Kim ngắn gần số 4, kim dài chỉ vạch thứ 2 sau số 7.", ["Số 7: 35 phút, thêm 2 vạch: 37 phút."], "3 giờ 37 phút."),
              ("7 giờ 45 phút còn gọi là gì?", ["Còn 15 phút nữa đến 8 giờ."], "8 giờ kém 15 phút.")],
             [("Đọc 7 giờ 45 phút là 7 giờ kém 15 phút", "Phải là giờ sau: 8 giờ kém 15 phút."),
              ("Nghĩ tháng nào cũng có 30 ngày", "Có tháng 31 ngày, tháng 2 chỉ 28 hoặc 29 ngày.")],
             [("Năm nhuận là gì?", "Năm nhuận có 366 ngày, tháng 2 có 29 ngày. Bốn năm thường có một năm nhuận."),
              ("Làm sao tính khoảng thời gian?", "Đếm từ giờ bắt đầu đến giờ kết thúc, có thể chia thành từng đoạn tròn giờ.")],
             [("Xem đồng hồ đến từng phút", [(named(m_gio_phut3, "gio_phut3"), 20)]),
              ("Giờ kém", [(named(m_kem, "kem"), 20)]),
              ("Khoảng thời gian", [(named(m_khoang_tg, "khoang_tg"), 20)]),
              ("Tháng và năm", [(named(m_thang_nam, "thang_nam"), 20)]),
              ("Luyện tập chung", [(named(m_gio_phut3, "gio_phut3"), 7), (named(m_khoang_tg, "khoang_tg"), 7), (named(m_thang_nam, "thang_nam"), 6)])])


# ------------------------------------------------------------ 21. Tiền Việt Nam (đến 100 000)
TO3 = [1000, 2000, 5000, 10000, 20000, 50000, 100000]


def m_dem_tien3():
    k = ri(2, 5)
    notes = sorted([ch(TO3[:6]) for _ in range(k)], reverse=True)
    s = sum(notes)
    if s > 100000:
        return None
    return mcq("Có tất cả bao nhiêu tiền?%s" % tien_svg(notes), dong(s), [dong(x) for x in (s + 1000, s - 1000 if s > 1000 else s + 2000, s + notes[-1], s + 10000)],
               "%s = %s." % (" + ".join(num(x) for x in notes), dong(s)))


def m_mua3():
    A = name()
    items = [("quyển truyện", 15, 40), ("hộp bút màu", 20, 60), ("chiếc bút mực", 5, 15), ("cái cặp sách", 70, 95), ("quả bóng", 30, 80), ("gói bánh", 8, 25)]
    t, lo, hi = ch(items)
    p = ri(lo, hi) * 1000
    k = ri(0, 1)
    if k == 0:
        give = ch([x for x in (20000, 50000, 100000) if x > p])
        return mcq("%s mua một %s giá %s, đưa cô bán hàng %s. Hỏi cô trả lại bao nhiêu tiền?" % (A, t, dong(p), dong(give)), dong(give - p),
                   [dong(x) for x in (give + p, give - p + 1000, give - p - 1000) if x > 0], "%s − %s = %s." % (num(give), num(p), dong(give - p)))
    n = ri(2, 4)
    if n * p > 100000:
        return None
    return mcq("Mỗi %s giá %s. Hỏi mua %d %s như thế hết bao nhiêu tiền?" % (t, dong(p), n, t), dong(n * p),
               [dong(x) for x in (n * p + p, p + n * 1000, n * p - p)], "%s × %d = %s." % (num(p), n, dong(n * p)))


def m_doi_tien3():
    big = ch([10000, 20000, 50000, 100000])
    small = ch([x for x in (1000, 2000, 5000, 10000, 20000) if x < big and big % x == 0])
    return mcq("Tờ %s đổi được bao nhiêu tờ %s?" % (dong(big), dong(small)), "%d tờ" % (big // small),
               ["%d tờ" % x for x in (big // small + 1, big // small * 2, max(1, big // small - 1)) if x != big // small], "%s : %s = %d." % (num(big), num(small), big // small))


def u21():
    return U("tien-viet-nam-den-100-000-dong", "H",
             "Nhận biết các tờ tiền Việt Nam đến 100 000 đồng; tính tiền, đổi tiền; giải bài toán mua bán.",
             "Tiền Việt Nam (đến 100 000 đồng)", "Tiền Việt Nam",
             "Phiếu bài tập Toán lớp 3: tiền Việt Nam đến 100 000 đồng, đếm tiền, đổi tiền, mua bán, tiền trả lại. 100 câu có hình và đáp án.",
             "Cộng giá trị các tờ tiền", "Tiền trả lại = tiền đưa − tiền hàng.",
             ["Các tờ tiền: 1000, 2000, 5000, 10 000, 20 000, 50 000, 100 000 đồng.",
              "Muốn biết tổng số tiền, cộng giá trị các tờ.",
              "Mua nhiều món cùng giá: nhân giá với số món."],
             [("2 tờ 20 000 đồng và 1 tờ 5000 đồng.", ["20 000 + 20 000 + 5000 = 45 000."], "45 000 đồng."),
              ("Mua sách 35 000 đồng, đưa 50 000 đồng.", ["50 000 − 35 000 = 15 000."], "15 000 đồng.")],
             [("Đếm số tờ thay vì giá trị", "Cộng giá trị của từng tờ tiền."),
              ("Tiền trả lại = tiền hàng − tiền đưa", "Lấy số lớn (tiền đưa) trừ số bé (tiền hàng).")],
             [("Tờ tiền nào có giá trị lớn nhất hiện nay?", "Tờ 500 000 đồng. Ở lớp 3 em làm quen với các tờ đến 100 000 đồng."),
              ("Làm sao giúp con dùng tiền giỏi?", "Cho con tự tính tiền khi đi chợ và kiểm tra tiền trả lại.")],
             [("Đếm tiền", [(named(m_dem_tien3, "dem_tien3"), 20)]),
              ("Đổi tiền", [(named(m_doi_tien3, "doi_tien3"), 10), (named(m_dem_tien3, "dem_tien3"), 10)]),
              ("Mua bán", [(named(m_mua3, "mua3"), 20)]),
              ("Tiền trả lại", [(named(m_mua3, "mua3"), 20)]),
              ("Bài toán hai bước", [(named(m_hai_buoc, "hai_buoc"), 20)])])


# ------------------------------------------------------------ 22. Nhân, chia trong phạm vi 100 000
def m_nhan5(op):
    def mk():
        if op == "×":
            a, b = ri(10000, 49999), ri(2, 9)
            r = a * b
            if r > 99999:
                return None
            w = [r + 10, r - 10, r + 1000, r + b]
            return mcq("Tính: %s × %d = ?" % (num(a), b), num(r), [num(x) for x in w], "%s × %d = %s." % (num(a), b, num(r)))
        b = ri(2, 9)
        q = ri(10000 // b + 1, 99999 // b)
        n = q * b
        if n < 10000:
            return None
        w = [q + 1, q - 10, q + 100, q * 10 if q * 10 < 100000 else q - 1000]
        if "0" in str(q)[1:]:
            w.insert(0, int(str(q).replace("0", "", 1)))
        return mcq("Tính: %s : %d = ?" % (num(n), b), num(q), [num(x) for x in w if x > 0], "Thử lại: %s × %d = %s." % (num(q), b, num(n)))
    return named(mk, "nhan5" + op)


def u22():
    return U("nhan-chia-trong-pham-vi-100-000", "S",
             "Nhân số có năm chữ số với số có một chữ số; chia số có năm chữ số cho số có một chữ số; giải bài toán.",
             "Nhân, chia trong phạm vi 100 000", "Nhân, chia trong phạm vi 100 000",
             "Phiếu bài tập Toán lớp 3: nhân, chia số có năm chữ số với số có một chữ số, chia có dư, bài toán. 100 câu có đáp án.",
             "Nhân từ phải sang trái, chia từ trái sang phải", "Hạ xuống mà không chia được thì viết 0 vào thương.",
             ["Nhân: lần lượt từ hàng đơn vị, nhớ sang hàng trên.",
              "Chia: lần lượt từ hàng cao nhất; mỗi lượt chia – nhân – trừ – hạ.",
              "Thử lại: thương × số chia (+ số dư) = số bị chia."],
             [("21 527 × 4 = ?", ["Nhân lần lượt từ hàng đơn vị."], "86 108."),
              ("36 408 : 6 = ?", ["36 : 6 = 6; hạ 4: 4 : 6 = 0; hạ 0: 40 : 6 = 6 dư 4; hạ 8: 48 : 6 = 8."], "6068.")],
             [("Bỏ quên chữ số 0 ở thương", "Mỗi lần hạ một chữ số phải viết một chữ số vào thương."),
              ("Quên số nhớ khi nhân", "Nhớ cộng số nhớ vào tích của hàng tiếp theo.")],
             [("Ước lượng kết quả thế nào?", "Làm tròn thừa số: 21 527 × 4 khoảng 20 000 × 4 = 80 000."),
              ("Chia có dư trong phạm vi 100 000 có khác không?", "Cách làm giống hệt; số dư vẫn phải bé hơn số chia.")],
             [("Phép nhân", [(m_nhan5("×"), 20)]),
              ("Phép chia", [(m_nhan5(":"), 20)]),
              ("Chia có dư", [(div_rem(10000, 99999, 2, 9), 20)]),
              ("Tìm thành phần", [(find_factor(1000, 9999, 2, 9), 20)]),
              ("Bài toán", [(word_mul(1000, 9000, 2, 9), 10), (word_div(1000, 9000, 2, 9), 10)])])


# ------------------------------------------------------------ 23. Bảng số liệu, khả năng xảy ra
def m_bang_so_lieu():
    kind = ch(["Số học sinh tham gia câu lạc bộ", "Số cây trồng được của các lớp", "Số quyển sách quyên góp"])
    names = R_sample(["3A", "3B", "3C", "3D", "3E"], 4) if "lớp" in kind or "sách" in kind else R_sample(["Bóng đá", "Cờ vua", "Vẽ", "Bơi", "Múa"], 4)
    vs = R_sample(range(5, 40), 4)
    head = "Lớp" if names[0][0] == "3" else "Câu lạc bộ"
    tb = ("<table class='sn-table' style='width:auto'><thead><tr><th>%s</th>%s</tr></thead><tbody><tr><td>Số lượng</td>%s</tr></tbody></table>"
          % (head, "".join("<th>%s</th>" % n for n in names), "".join("<td>%d</td>" % v_ for v_ in vs)))
    k = ri(0, 3)
    pre = "%s:%s" % (kind, tb)
    if k == 0:
        i = ri(0, 3)
        return mcq("%s %s %s có bao nhiêu?" % (pre, head, names[i]), num(vs[i]), [num(x) for x in vs if x != vs[i]], "Đọc cột %s: %d." % (names[i], vs[i]))
    if k == 1:
        t = max(vs) if ri(0, 1) else min(vs)
        return mcq("%s %s nào có số lượng %s nhất?" % (pre, head, "nhiều" if t == max(vs) else "ít"), names[vs.index(t)],
                   [x for x in names if x != names[vs.index(t)]], "So sánh các số: %d là %s nhất." % (t, "lớn" if t == max(vs) else "bé"))
    if k == 2:
        return mcq("%s Tổng số lượng của cả bốn là bao nhiêu?" % pre, num(sum(vs)), [num(sum(vs) + x) for x in (1, -1, 10)], "%s = %d." % (" + ".join(map(str, vs)), sum(vs)))
    i, j = R_sample(range(4), 2)
    if vs[i] < vs[j]:
        i, j = j, i
    return mcq("%s %s %s nhiều hơn %s bao nhiêu?" % (pre, head, names[i], names[j]), num(vs[i] - vs[j]),
               [num(x) for x in (vs[i] + vs[j], vs[i] - vs[j] + 1, vs[i])], "%d − %d = %d." % (vs[i], vs[j], vs[i] - vs[j]))


def u23():
    return U("bang-so-lieu-kha-nang-xay-ra", "T",
             "Thu thập, phân loại, ghi chép số liệu; đọc và mô tả bảng số liệu; nhận biết khả năng xảy ra của một sự kiện (chắc chắn, có thể, không thể).",
             "Bảng số liệu. Khả năng xảy ra của một sự kiện", "Bảng số liệu, khả năng xảy ra",
             "Phiếu bài tập Toán lớp 3: đọc bảng số liệu, so sánh số liệu, khả năng xảy ra của sự kiện chắc chắn, có thể, không thể. 100 câu có đáp án.",
             "Đọc bảng: tìm đúng hàng, đúng cột", "Chắc chắn: luôn xảy ra. Có thể: có lúc xảy ra. Không thể: không bao giờ.",
             ["Bảng số liệu gồm tên các đối tượng và số lượng tương ứng.",
              "So sánh, tính tổng, tính hiệu từ các số trong bảng để trả lời câu hỏi.",
              "Khả năng xảy ra: chắc chắn, có thể, không thể."],
             [("Lớp 3A: 25, 3B: 31. Lớp nào nhiều hơn và nhiều hơn bao nhiêu?", ["31 &gt; 25.", "31 − 25 = 6."], "3B, nhiều hơn 6."),
              ("Hộp có bi đỏ và bi vàng, lấy được bi vàng.", ["Có thể lấy bi đỏ hoặc bi vàng."], "Có thể.")],
             [("Đọc nhầm cột", "Dùng thước đặt dưới hàng để đọc đúng cột."),
              ("Nhầm «có thể» với «chắc chắn»", "Chắc chắn là lúc nào cũng xảy ra.")],
             [("Bảng số liệu dùng ở đâu?", "Thời khóa biểu, bảng điểm, bảng thời tiết… đều là bảng số liệu."),
              ("Làm sao giúp con thu thập số liệu?", "Cho con đếm và ghi chép, ví dụ số xe máy đi qua cổng trong 5 phút.")],
             [("Đọc bảng số liệu", [(named(m_bang_so_lieu, "bsl"), 20)]),
              ("So sánh số liệu", [(named(m_bang_so_lieu, "bsl"), 20)]),
              ("Khả năng xảy ra", [(named(m_knxr(), "knxr"), 20)]),
              ("Luyện tập", [(named(m_bang_so_lieu, "bsl"), 20)]),
              ("Luyện tập chung", [(named(m_bang_so_lieu, "bsl"), 20)])])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16, u17, u18, u19, u20, u21, u22, u23]
