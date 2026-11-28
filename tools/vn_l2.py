# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 2（SGK Toán 2 Kết nối tri thức với cuộc sống の順）。
1000 まで。足し算・引き算は 100 まで（繰り上がりあり）→ 1000 まで。九九は 2 と 5 の段。短い文、絵を多く。
"""
import math
import k_pics as P
from vn_common import (ri, ch, name, two_names, num, doc, cap, mcq, pic, tia_so, dong_ho, dat_tinh, khoi, tien_svg,
                       svg_wrap, text, line, INK, GREEN, RED, FILL, BLUE, NB, dong)
from vn_p import (named, add, sub, missing_add, missing_sub, compare_expr, word_add, word_sub, which_op, thing, carries, borrows)
from vn_l1 import (U, VAT, KINDS, v, ns, R_sample, bank, m_doc, m_lien, m_dau, m_lon_nhat, m_xep, m_lon_hon_k, m_cot, tl, THU)


def m_ten_goi():
    k = ri(0, 1)
    if k == 0:
        a, b = ri(10, 60), ri(10, 39)
        s = a + b
        part = ch(["tổng", "số hạng 1", "số hạng 2"])
        val = {"tổng": s, "số hạng 1": a, "số hạng 2": b}[part]
        return mcq("Trong phép cộng %d + %d = %d, số %d gọi là gì?" % (a, b, s, val),
                   "Tổng" if part == "tổng" else "Số hạng", ["Tổng" if part != "tổng" else "Số hạng", "Hiệu", "Số trừ", "Số bị trừ"],
                   "Trong phép cộng: số hạng + số hạng = tổng.")
    a, b = ri(40, 99), ri(10, 39)
    d = a - b
    part = ch(["số bị trừ", "số trừ", "hiệu"])
    val = {"số bị trừ": a, "số trừ": b, "hiệu": d}[part]
    if len({a, b, d}) < 3:
        return None
    return mcq("Trong phép trừ %d − %d = %d, số %d gọi là gì?" % (a, b, d, val), cap(part),
               [cap(x) for x in ("số bị trừ", "số trừ", "hiệu", "tổng", "số hạng") if x != part],
               "Trong phép trừ: số bị trừ − số trừ = hiệu.")


def m_tong_hieu():
    a, b = ri(10, 70), ri(10, 29)
    if ri(0, 1):
        if a + b > 99:
            return None
        return mcq("Tính tổng của %d và %d." % (a, b), num(a + b), [num(a - b) if a > b else num(b - a), num(a + b + 1), num(a + b + 10)],
                   "Tổng là kết quả phép cộng: %d + %d = %d." % (a, b, a + b))
    if a <= b:
        return None
    return mcq("Tính hiệu của %d và %d." % (a, b), num(a - b), [num(a + b), num(a - b + 1), num(a - b - 10) if a - b > 10 else num(a - b + 10)],
               "Hiệu là kết quả phép trừ: %d − %d = %d." % (a, b, a - b))


def m_tia(lo_t, hi_t, step):
    def mk():
        lo = step * ri(lo_t, hi_t)
        n = 10
        hi = lo + n * step
        x = lo + ri(1, n - 1) * step
        f = tia_so(lo, hi, step, [(x, "?")], [lo, lo + 5 * step, hi])
        return mcq("Số nào ở vị trí dấu ? trên tia số?%s" % f, num(x), [num(x + step), num(x - step), num(x + 2 * step), num(x + 1)],
                   "Mỗi vạch cách nhau %d. Đếm từ %d: %d." % (step, lo, x))
    return named(mk, "tia")


def u1():
    return U("so-hang-tong-so-bi-tru-so-tru-hieu", "S",
             "Ôn tập các số đến 100; nhận biết số hạng, tổng, số bị trừ, số trừ, hiệu; đọc tia số.",
             "Số hạng, tổng. Số bị trừ, số trừ, hiệu", "Số hạng, tổng, số bị trừ, hiệu",
             "Phiếu bài tập Toán lớp 2: ôn tập số đến 100, số hạng và tổng, số bị trừ, số trừ và hiệu, tia số. 100 câu có đáp án.",
             "Số hạng + số hạng = tổng", "Số bị trừ − số trừ = hiệu.",
             ["Trong phép cộng 25 + 13 = 38: 25 và 13 là số hạng, 38 là tổng.",
              "Trong phép trừ 48 − 23 = 25: 48 là số bị trừ, 23 là số trừ, 25 là hiệu.",
              "«Tính tổng» là làm phép cộng; «tính hiệu» là làm phép trừ."],
             [("Tính tổng của 32 và 45.", ["Tổng là kết quả phép cộng.", "32 + 45 = 77."], "77."),
              ("Trong 56 − 21 = 35, số 21 gọi là gì?", ["Số đứng sau dấu trừ là số trừ."], "Số trừ.")],
             [("Tính hiệu mà làm phép cộng", "Hiệu là kết quả của phép trừ."),
              ("Gọi kết quả phép cộng là hiệu", "Kết quả phép cộng là tổng.")],
             [("Vì sao cần biết tên các thành phần phép tính?", "Lên lớp 3 em sẽ tìm số hạng, số bị trừ, số trừ chưa biết; biết tên gọi giúp hiểu cách làm."),
              ("Hiệu có thể lớn hơn số bị trừ không?", "Không. Hiệu luôn nhỏ hơn hoặc bằng số bị trừ.")],
             [("Ôn tập các số đến 100", [(m_doc(10, 99), 10), (m_lien(10, 99), 10)]),
              ("Tia số", [(m_tia(0, 9, 1), 10), (m_tia(0, 5, 5), 10)]),
              ("Số hạng, tổng", [(named(m_ten_goi, "ten_goi"), 20)]),
              ("Tính tổng, tính hiệu", [(named(m_tong_hieu, "tong_hieu"), 20)]),
              ("So sánh và sắp xếp", [(m_dau(10, 99), 10), (m_xep(10, 99), 10)])])


# ------------------------------------------------------------ 2. Bài toán về nhiều hơn, ít hơn
def m_hon_kem():
    A, B = two_names()
    cl, n = thing()
    a, d = ri(8, 60), ri(2, 25)
    more = ri(0, 1)
    if more:
        r = a + d
        if r > 99:
            return None
        q = "%s có %d %s %s, %s có nhiều hơn %s %d %s %s. Hỏi %s có bao nhiêu %s %s?" % (A, a, cl, n, B, A, d, cl, n, B, cl, n)
        w = [a - d, r + 1, d]
        e = "«Nhiều hơn» thì cộng: %d + %d = %d (%s %s)." % (a, d, r, cl, n)
    else:
        if d >= a:
            return None
        r = a - d
        q = "%s có %d %s %s, %s có ít hơn %s %d %s %s. Hỏi %s có bao nhiêu %s %s?" % (A, a, cl, n, B, A, d, cl, n, B, cl, n)
        w = [a + d, r + 1, d]
        e = "«Ít hơn» thì trừ: %d − %d = %d (%s %s)." % (a, d, r, cl, n)
    return mcq(q, "%d %s %s" % (r, cl, n), ["%d %s %s" % (x, cl, n) for x in w if x > 0], e)


def m_hon_kem_cao():
    A, B = two_names()
    a, d = ri(100, 140), ri(3, 15)
    more = ri(0, 1)
    if more:
        return mcq("%s cao %d cm, %s cao hơn %s %d cm. Hỏi %s cao bao nhiêu xăng-ti-mét?" % (A, a, B, A, d, B), "%d cm" % (a + d),
                   ["%d cm" % x for x in (a - d, a + d + 1, d)], "Cao hơn thì cộng: %d + %d = %d (cm)." % (a, d, a + d))
    return mcq("%s cao %d cm, %s thấp hơn %s %d cm. Hỏi %s cao bao nhiêu xăng-ti-mét?" % (A, a, B, A, d, B), "%d cm" % (a - d),
               ["%d cm" % x for x in (a + d, a - d - 1, d)], "Thấp hơn thì trừ: %d − %d = %d (cm)." % (a, d, a - d))


def m_hon_kem_doi():
    rows = [("Tổ Một trồng được {a} cây, tổ Hai trồng được nhiều hơn tổ Một {d} cây. Hỏi tổ Hai trồng được bao nhiêu cây?", "cây", 1),
            ("Thùng thứ nhất có {a} l nước, thùng thứ hai có ít hơn thùng thứ nhất {d} l. Hỏi thùng thứ hai có bao nhiêu lít nước?", "l", -1),
            ("Buổi sáng cửa hàng bán được {a} kg gạo, buổi chiều bán được nhiều hơn buổi sáng {d} kg. Hỏi buổi chiều bán được bao nhiêu ki-lô-gam gạo?", "kg", 1),
            ("Lớp 2A có {a} học sinh, lớp 2B có ít hơn lớp 2A {d} học sinh. Hỏi lớp 2B có bao nhiêu học sinh?", "học sinh", -1),
            ("Đàn gà có {a} con, đàn vịt có nhiều hơn đàn gà {d} con. Hỏi đàn vịt có bao nhiêu con?", "con", 1),
            ("Nhà An nuôi {a} con thỏ, nhà Bình nuôi ít hơn nhà An {d} con. Hỏi nhà Bình nuôi bao nhiêu con thỏ?", "con thỏ", -1)]
    t, unit, sg = ch(rows)
    a, d = ri(20, 70), ri(3, 25)
    r = a + sg * d
    if not 0 < r < 100:
        return None
    return mcq(t.format(a=a, d=d), "%d %s" % (r, unit), ["%d %s" % (x, unit) for x in (a - sg * d, r + 1, r - 1, d) if x > 0],
               "%s: %d %s %d = %d (%s)." % ("Nhiều hơn thì cộng" if sg > 0 else "Ít hơn thì trừ", a, "+" if sg > 0 else "−", d, r, unit))


def m_hon_bn():
    A, B = two_names()
    cl, n = thing()
    a, b = ri(10, 90), ri(10, 90)
    if a == b:
        return None
    big, small = (A, B) if a > b else (B, A)
    return mcq("%s có %d %s %s, %s có %d %s %s. Hỏi %s có nhiều hơn %s bao nhiêu %s %s?" % (A, a, cl, n, B, b, cl, n, big, small, cl, n),
               "%d %s %s" % (abs(a - b), cl, n), ["%d %s %s" % (x, cl, n) for x in (a + b, abs(a - b) + 1, abs(a - b) - 1, max(a, b)) if x > 0],
               "Lấy số lớn trừ số bé: %d − %d = %d." % (max(a, b), min(a, b), abs(a - b)))


def u2():
    return U("bai-toan-ve-nhieu-hon-it-hon", "S",
             "Giải bài toán có lời văn về nhiều hơn, ít hơn một số đơn vị (một bước tính).",
             "Bài toán về nhiều hơn, ít hơn một số đơn vị", "Bài toán nhiều hơn, ít hơn",
             "Phiếu bài tập Toán lớp 2: bài toán về nhiều hơn, ít hơn, cao hơn, thấp hơn, nhiều hơn bao nhiêu. 100 câu có lời giải và đáp án.",
             "Nhiều hơn thì cộng, ít hơn thì trừ", "Hỏi «nhiều hơn bao nhiêu» thì lấy số lớn trừ số bé.",
             ["Đọc kỹ: ai có nhiều hơn, ai có ít hơn.",
              "Tìm số của bạn có nhiều hơn: lấy số của bạn kia cộng thêm.",
              "Tìm số của bạn có ít hơn: lấy số của bạn kia trừ đi.",
              "Hỏi «nhiều hơn bao nhiêu»: lấy số lớn trừ số bé."],
             [("An có 24 viên bi, Bình có nhiều hơn An 5 viên. Bình có bao nhiêu viên bi?", ["Bình có nhiều hơn nên cộng.", "24 + 5 = 29."], "29 viên bi."),
              ("Mai có 35 nhãn vở, Lan có 28 nhãn vở. Mai có nhiều hơn Lan bao nhiêu nhãn vở?", ["35 − 28 = 7."], "7 nhãn vở.")],
             [("Thấy chữ «ít hơn» nhưng lại cộng", "Bạn có ít hơn thì số của bạn ấy nhỏ hơn: phải trừ."),
              ("«Nhiều hơn bao nhiêu» mà lại cộng hai số", "Muốn biết hơn bao nhiêu, lấy số lớn trừ số bé.")],
             [("Làm sao biết phải cộng hay trừ?", "Tự hỏi: số cần tìm lớn hơn hay nhỏ hơn số đã biết? Lớn hơn thì cộng, nhỏ hơn thì trừ."),
              ("Có cần viết lời giải không?", "Ở lớp 2 nên viết đủ ba dòng: câu lời giải, phép tính và đáp số.")],
             [("Nhiều hơn, ít hơn", [(named(m_hon_kem, "hon_kem"), 20)]),
              ("Cao hơn, thấp hơn", [(named(m_hon_kem_cao, "hon_kem_cao"), 20)]),
              ("Bài toán trong đời sống", [(named(m_hon_kem_doi, "hon_kem_doi"), 20)]),
              ("Nhiều hơn bao nhiêu?", [(named(m_hon_bn, "hon_bn"), 20)]),
              ("Luyện tập chung", [(named(m_hon_kem, "hon_kem"), 7), (named(m_hon_kem_doi, "hon_kem_doi"), 7), (named(m_hon_bn, "hon_bn"), 6)])])


# ------------------------------------------------------------ 3-4. Cộng, trừ qua 10 trong phạm vi 20
def m_lam_tron10():
    a, b = ri(6, 9), ri(3, 9)
    if a + b <= 10:
        return None
    need = 10 - a
    return mcq("Tính %d + %d bằng cách tách %d thành %d và mấy để được 10?" % (a, b, b, need), num(b - need),
               [num(b - need + 1), num(need), num(b), num(a + b - 10 + 1)],
               "%d + %d = 10. Tách %d = %d + %d. Vậy %d + %d = 10 + %d = %d." % (a, need, b, need, b - need, a, b, b - need, a + b))


def m_tru_qua10():
    a = ri(11, 18)
    b = ri(a - 9, 9)
    if a % 10 >= b:
        return None
    x = a - 10
    return mcq("Tính %d − %d bằng cách tách %d thành %d và mấy?" % (a, b, b, x), num(b - x),
               [num(b - x + 1), num(x), num(b), num(10 - (b - x))],
               "%d − %d = 10. Tách %d = %d + %d. Vậy %d − %d = 10 − %d = %d." % (a, x, b, x, b - x, a, b, b - x, a - b))


def m_khung2(op):
    def mk():
        a, b = ri(6, 9), ri(3, 9)
        if a + b <= 10:
            return None
        if op == "+":
            f = pic(P.tenframe_svg(a + b, 2), "hai khung mười ô: %d chấm và %d chấm" % (a, b))
            return mcq("%d + %d = ? Nhìn hai khung mười ô.%s" % (a, b, f), num(a + b), ns(a + b, 0, 20) + [num(a + b - 10)],
                       "Lấp đầy khung thứ nhất được 10, còn thừa %d: 10 + %d = %d." % (a + b - 10, a + b - 10, a + b))
        s = a + b
        f = pic(P.crossed_row_svg(s, ch(KINDS), b, 10), "%d đồ vật, gạch đi %d" % (s, b))
        return mcq("%d − %d = ?%s" % (s, b, f), num(a), ns(a, 0, 20) + [num(s - 10)],
                   "%d − %d = %d." % (s, b, a))
    return named(mk, "khung2")


def u3():
    return U("phep-cong-qua-10-trong-pham-vi-20", "S",
             "Thực hiện phép cộng (qua 10) trong phạm vi 20; dùng cách làm tròn 10; bảng cộng qua 10; giải bài toán.",
             "Phép cộng (qua 10) trong phạm vi 20", "Phép cộng qua 10",
             "Phiếu bài tập Toán lớp 2: phép cộng qua 10 trong phạm vi 20, cách làm tròn 10, bảng cộng, bài toán. 100 câu có đáp án.",
             "Tách số để làm tròn 10 rồi cộng tiếp", "9 + 5: tách 5 = 1 + 4; 9 + 1 = 10; 10 + 4 = 14.",
             ["Lấy số lớn, tìm xem cần thêm mấy để đủ 10.",
              "Tách số kia thành số vừa tìm và phần còn lại.",
              "Được 10, cộng tiếp phần còn lại: 10 + 4 = 14."],
             [("8 + 6 = ?", ["8 cần thêm 2 để được 10.", "Tách 6 = 2 + 4.", "10 + 4 = 14."], "14."),
              ("7 + 5 = ?", ["7 + 3 = 10, tách 5 = 3 + 2.", "10 + 2 = 12."], "12.")],
             [("8 + 6 = 13 (đếm thiếu)", "Kiểm tra lại: 8 + 2 = 10, 10 + 4 = 14."),
              ("Tách sai: 6 = 2 + 3", "6 = 2 + 4. Hai phần phải gộp lại bằng số ban đầu.")],
             [("Vì sao phải làm tròn 10?", "Cộng với 10 rất dễ: 10 + 4 = 14. Làm tròn 10 giúp tính nhanh và ít sai."),
              ("Có cần thuộc bảng cộng qua 10 không?", "Nên thuộc dần. Các phép cộng như 9 + 2, 8 + 5 sẽ dùng rất nhiều ở lớp trên.")],
             [("Làm tròn 10", [(named(m_lam_tron10, "lam_tron10"), 20)]),
              ("Khung mười ô", [(m_khung2("+"), 20)]),
              ("Bảng cộng", [(add(2, 9, 18, True), 20)]),
              ("Tìm số và so sánh", [(missing_add(18, 11), 10), (compare_expr(20, "+"), 10)]),
              ("Bài toán", [(word_add(4, 9, 18), 20)])])


def u4():
    return U("phep-tru-qua-10-trong-pham-vi-20", "S",
             "Thực hiện phép trừ (qua 10) trong phạm vi 20; bảng trừ qua 10; giải bài toán về bớt đi, còn lại.",
             "Phép trừ (qua 10) trong phạm vi 20", "Phép trừ qua 10",
             "Phiếu bài tập Toán lớp 2: phép trừ qua 10 trong phạm vi 20, cách trừ về 10, bảng trừ, bài toán. 100 câu có đáp án.",
             "Trừ về 10 trước rồi trừ tiếp", "13 − 5: tách 5 = 3 + 2; 13 − 3 = 10; 10 − 2 = 8.",
             ["Lấy số bị trừ, trừ đi phần đơn vị để về 10.",
              "Trừ tiếp phần còn lại của số trừ.",
              "Có thể nghĩ ngược lại bằng phép cộng: 8 + 5 = 13 nên 13 − 5 = 8."],
             [("14 − 6 = ?", ["Tách 6 = 4 + 2.", "14 − 4 = 10; 10 − 2 = 8."], "8."),
              ("12 − 9 = ?", ["9 + 3 = 12."], "3.")],
             [("13 − 5 = 2 (lấy 5 − 3)", "Không lấy số đơn vị bé trừ ngược lại. Tách 5 = 3 + 2: 13 − 3 − 2 = 8."),
              ("Trừ về 10 rồi quên trừ tiếp", "Phải trừ hết số trừ: 13 − 3 = 10, rồi 10 − 2 = 8.")],
             [("Cách nào nhanh hơn: trừ về 10 hay nghĩ phép cộng?", "Cả hai đều đúng. Khi đã thuộc bảng cộng, nghĩ phép cộng thường nhanh hơn."),
              ("Bảng trừ qua 10 gồm những phép tính nào?", "Là các phép tính như 11 − 2, 12 − 5, 17 − 9: số bị trừ từ 11 đến 18, số trừ là số có một chữ số.")],
             [("Trừ về 10", [(named(m_tru_qua10, "tru_qua10"), 20)]),
              ("Trừ theo hình", [(m_khung2("-"), 20)]),
              ("Bảng trừ", [(sub(11, 18, True), 20)]),
              ("Tìm số và so sánh", [(missing_sub(18, 11), 10), (compare_expr(18, "-"), 10)]),
              ("Bài toán", [(word_sub(11, 18), 20)])])


# ------------------------------------------------------------ 5. Ki-lô-gam, lít
NANG = [("bao gạo", "kg"), ("quả dưa hấu", "kg"), ("con gà", "kg"), ("túi đường", "kg"), ("bao xi măng", "kg"),
        ("can nước", "l"), ("thùng sơn", "l"), ("xô nước", "l"), ("chai nước mắm", "l"), ("bình dầu ăn", "l")]


def m_don_vi():
    t, u_ = ch(NANG)
    if u_ == "kg":
        q = "Để đo %s nặng bao nhiêu, ta dùng đơn vị nào?" % t
    else:
        q = "Để đo %s chứa được bao nhiêu nước (chất lỏng), ta dùng đơn vị nào?" % t
    return mcq(q, "%s (%s)" % ("ki-lô-gam" if u_ == "kg" else "lít", u_), ["lít (l)" if u_ == "kg" else "ki-lô-gam (kg)", "xăng-ti-mét (cm)", "giờ"],
               "Đo khối lượng (nặng, nhẹ) dùng ki-lô-gam; đo lượng chất lỏng dùng lít.")


def m_kg_tinh(u_):
    def mk():
        a, b = ri(2, 60), ri(2, 40)
        if ri(0, 1):
            if a + b > 99:
                return None
            return mcq("Tính: %d %s + %d %s = ?" % (a, u_, b, u_), "%d %s" % (a + b, u_), ["%d" % (a + b), "%d %s" % (a + b + 1, u_), "%d %s" % (abs(a - b), u_), "%d %s" % (a + b + 10, u_)],
                       "Cộng các số rồi viết đơn vị: %d %s." % (a + b, u_))
        if a <= b:
            return None
        return mcq("Tính: %d %s − %d %s = ?" % (a, u_, b, u_), "%d %s" % (a - b, u_), ["%d" % (a - b), "%d %s" % (a + b, u_), "%d %s" % (a - b + 1, u_)],
                   "Trừ các số rồi viết đơn vị: %d %s." % (a - b, u_))
    return named(mk, "kg_tinh")


def m_qua_can():
    """quả cân: vật = tổng các quả cân"""
    ws = R_sample([1, 2, 5, 1, 2, 5, 10], ri(2, 3))
    t = ch(["quả bưởi", "quả dưa hấu", "bó rau", "túi cam", "quả bí đỏ", "con cá", "túi khoai"])
    s = sum(ws)
    return mcq("Cân thăng bằng: một bên là %s, bên kia là các quả cân %s. Hỏi %s nặng bao nhiêu ki-lô-gam?" % (t, ", ".join("%d kg" % w for w in ws), t),
               "%d kg" % s, ["%d kg" % x for x in (s + 1, s - 1, max(ws), s + 2)], "Cân thăng bằng nên %s nặng bằng tổng các quả cân: %s = %d (kg)." % (t, " + ".join(map(str, ws)), s))


def m_bai_kg():
    A = name()
    rows = [("Bao gạo thứ nhất nặng {a} kg, bao gạo thứ hai nặng {b} kg. Hỏi cả hai bao gạo nặng bao nhiêu ki-lô-gam?", "kg", 1),
            ("Mẹ mua {a} kg cam và {b} kg táo. Hỏi mẹ mua tất cả bao nhiêu ki-lô-gam hoa quả?", "kg", 1),
            ("Can to có {a} l nước mắm, đã rót ra {b} l. Hỏi can còn lại bao nhiêu lít nước mắm?", "l", -1),
            ("Thùng thứ nhất có {a} l dầu, thùng thứ hai có {b} l dầu. Hỏi cả hai thùng có bao nhiêu lít dầu?", "l", 1),
            ("Cửa hàng có {a} kg đường, đã bán {b} kg. Hỏi cửa hàng còn lại bao nhiêu ki-lô-gam đường?", "kg", -1),
            ("Bể có {a} l nước, {A} đổ thêm vào {b} l. Hỏi bể có tất cả bao nhiêu lít nước?", "l", 1)]
    t, u_, sg = ch(rows)
    a, b = ri(10, 60), ri(5, 35)
    r = a + sg * b
    if not 0 < r < 100:
        return None
    return mcq(t.format(a=a, b=b, A=A), "%d %s" % (r, u_), ["%d %s" % (x, u_) for x in (a - sg * b, r + 1, r - 1) if x > 0],
               "%d %s %d = %d (%s)." % (a, "+" if sg > 0 else "−", b, r, u_))


def m_nang_nhe():
    ns_ = R_sample(range(1, 30), 3)
    ts = R_sample(["quả bí", "túi gạo", "quả mít", "con ngỗng", "bao khoai", "thùng táo"], 3)
    heavy = ri(0, 1)
    t = max(ns_) if heavy else min(ns_)
    i = ns_.index(t)
    return mcq("%s. Vật nào %s nhất?" % ("; ".join("%s nặng %d kg" % (cap(x), y) for x, y in zip(ts, ns_)), "nặng" if heavy else "nhẹ"),
               cap(ts[i]), [cap(x) for x in ts if x != ts[i]] + ["Ba vật nặng bằng nhau"],
               "So sánh %s: %d kg là %s nhất." % (", ".join(map(str, ns_)), t, "nặng" if heavy else "nhẹ"))


def u5():
    return U("ki-lo-gam-va-lit", "H",
             "Nhận biết đơn vị ki-lô-gam (kg), lít (l); cân, đong và tính với số đo khối lượng, dung tích.",
             "Ki-lô-gam và lít", "Ki-lô-gam, lít",
             "Phiếu bài tập Toán lớp 2: ki-lô-gam, lít, chọn đơn vị đo, cân thăng bằng, cộng trừ số đo kg và l. 100 câu có đáp án.",
             "Nặng, nhẹ đo bằng kg; nước, dầu đo bằng l", "Viết đơn vị sau kết quả: 5 kg + 3 kg = 8 kg.",
             ["Ki-lô-gam (kg) dùng để đo vật nặng hay nhẹ.",
              "Lít (l) dùng để đo nước, dầu, sữa… chứa trong can, chai.",
              "Cân thăng bằng: vật bên này nặng bằng tổng các quả cân bên kia."],
             [("Cân thăng bằng: quả bưởi và quả cân 1 kg, 2 kg.", ["1 + 2 = 3."], "Quả bưởi nặng 3 kg."),
              ("Can có 20 l, rót ra 5 l. Còn lại?", ["20 − 5 = 15."], "15 l.")],
             [("Dùng lít để đo bao gạo", "Gạo được cân nặng: dùng ki-lô-gam."),
              ("Quên viết đơn vị", "Kết quả cần có đơn vị: 15 l, 8 kg.")],
             [("Viết tắt của lít là gì?", "Lít viết tắt là l (chữ l thường)."),
              ("Vật to hơn có nặng hơn không?", "Không chắc. Quả bóng bay to nhưng rất nhẹ. Phải cân mới biết.")],
             [("Chọn đơn vị đo", [(named(m_don_vi, "don_vi"), 10), (named(m_nang_nhe, "nang_nhe"), 10)]),
              ("Cân thăng bằng", [(named(m_qua_can, "qua_can"), 20)]),
              ("Tính với kg", [(m_kg_tinh("kg"), 20)]),
              ("Tính với l", [(m_kg_tinh("l"), 20)]),
              ("Bài toán", [(named(m_bai_kg, "bai_kg"), 20)])])


# ------------------------------------------------------------ 6-7. Cộng, trừ có nhớ trong phạm vi 100
def m_cot_nho(op):
    def mk():
        if op == "+":
            a, b = ri(10, 89), ri(2, 89)
            if a + b > 99 or (a % 10 + b % 10) < 10:
                return None
            r = a + b
            w = [r - 10, r + 10, r + 1, r - 1]
            e = "Đơn vị: %d + %d = %d, viết %d nhớ 1. Chục: %d + %d + 1 = %d. Kết quả %d." % (a % 10, b % 10, a % 10 + b % 10, (a + b) % 10, a // 10, b // 10, r // 10, r)
        else:
            a, b = ri(20, 99), ri(2, 89)
            if b >= a or a % 10 >= b % 10:
                return None
            r = a - b
            x, y, d = a, b, 0
            w = [r + 10, r - 10 if r > 10 else r + 20, r + 1, abs(a % 10 - b % 10) + (a // 10 - b // 10) * 10]
            e = "Đơn vị: %d không trừ được %d, lấy %d − %d = %d, viết %d nhớ 1. Chục: %d + 1 = %d, %d − %d = %d. Kết quả %d." % (
                a % 10, b % 10, 10 + a % 10, b % 10, 10 + a % 10 - b % 10, 10 + a % 10 - b % 10, b // 10, b // 10 + 1, a // 10, b // 10 + 1, a // 10 - b // 10 - 1, r)
        f = dat_tinh([str(a), str(b)], op)
        return mcq("Đặt tính rồi tính: %d %s %d%s" % (a, "+" if op == "+" else "−", b, f), num(r), [num(x) for x in w if x >= 0], e)
    return named(mk, "cot_nho")


def u6():
    return U("phep-cong-co-nho-trong-pham-vi-100", "S",
             "Thực hiện phép cộng (có nhớ) trong phạm vi 100; đặt tính rồi tính; giải bài toán.",
             "Phép cộng (có nhớ) trong phạm vi 100", "Phép cộng có nhớ",
             "Phiếu bài tập Toán lớp 2: phép cộng có nhớ trong phạm vi 100, đặt tính rồi tính, tìm số hạng, bài toán. 100 câu có đáp án.",
             "Hàng đơn vị đủ 10 thì nhớ 1 sang hàng chục", "38 + 25: 8 + 5 = 13, viết 3 nhớ 1; 3 + 2 + 1 = 6. Kết quả 63.",
             ["Đặt tính thẳng cột: đơn vị dưới đơn vị, chục dưới chục.",
              "Cộng hàng đơn vị trước. Nếu được 10 trở lên, viết chữ số đơn vị và nhớ 1.",
              "Cộng hàng chục, nhớ cộng thêm 1."],
             [("47 + 36 = ?", ["7 + 6 = 13, viết 3 nhớ 1.", "4 + 3 = 7, thêm 1 là 8."], "83."),
              ("29 + 8 = ?", ["9 + 8 = 17, viết 7 nhớ 1.", "2 thêm 1 là 3."], "37.")],
             [("Quên nhớ: 47 + 36 = 73", "Hàng đơn vị 7 + 6 = 13 nên phải nhớ 1: kết quả 83."),
              ("Viết cả 13 xuống hàng đơn vị", "Chỉ viết 3, còn 1 chục nhớ sang hàng chục.")],
             [("Vì sao phải «nhớ 1»?", "10 đơn vị là 1 chục. Số chục thừa ra phải cộng vào hàng chục."),
              ("Làm sao kiểm tra kết quả?", "Lấy tổng trừ một số hạng, nếu ra số hạng kia là đúng.")],
             [("Đặt tính rồi tính", [(m_cot_nho("+"), 20)]),
              ("Tính nhẩm", [(add(10, 89, 99, True), 20)]),
              ("Tìm số hạng", [(missing_add(99, 30), 20)]),
              ("So sánh", [(compare_expr(99, "+"), 20)]),
              ("Bài toán", [(word_add(15, 60, 99), 20)])])


def u7():
    return U("phep-tru-co-nho-trong-pham-vi-100", "S",
             "Thực hiện phép trừ (có nhớ) trong phạm vi 100; đặt tính rồi tính; giải bài toán.",
             "Phép trừ (có nhớ) trong phạm vi 100", "Phép trừ có nhớ",
             "Phiếu bài tập Toán lớp 2: phép trừ có nhớ trong phạm vi 100, đặt tính rồi tính, tìm số, bài toán. 100 câu có đáp án.",
             "Không trừ được thì mượn 1 chục", "52 − 27: 12 − 7 = 5, viết 5 nhớ 1; 2 thêm 1 là 3, 5 − 3 = 2. Kết quả 25.",
             ["Đặt tính thẳng cột, trừ từ hàng đơn vị.",
              "Chữ số trên bé hơn chữ số dưới: lấy thêm 10 (12 − 7), viết kết quả và nhớ 1.",
              "Ở hàng chục, cộng số nhớ vào số trừ rồi mới trừ."],
             [("63 − 28 = ?", ["13 − 8 = 5, viết 5 nhớ 1.", "2 thêm 1 là 3; 6 − 3 = 3."], "35."),
              ("40 − 7 = ?", ["10 − 7 = 3, viết 3 nhớ 1.", "4 − 1 = 3."], "33.")],
             [("Lấy số dưới trừ số trên: 63 − 28 = 45", "Không đảo ngược. 3 không trừ được 8 thì lấy 13 − 8."),
              ("Quên nhớ ở hàng chục", "Sau khi mượn, hàng chục phải trừ thêm 1.")],
             [("«Nhớ 1» trong phép trừ nghĩa là gì?", "Em đã mượn 1 chục cho hàng đơn vị, nên ở hàng chục phải trừ thêm 1."),
              ("Làm sao kiểm tra phép trừ?", "Lấy hiệu cộng với số trừ; nếu bằng số bị trừ là đúng.")],
             [("Đặt tính rồi tính", [(m_cot_nho("-"), 20)]),
              ("Tính nhẩm", [(sub(20, 99, True), 20)]),
              ("Tìm số", [(missing_sub(99, 30), 20)]),
              ("So sánh", [(compare_expr(99, "-"), 20)]),
              ("Bài toán", [(word_sub(30, 99), 20)])])


# ------------------------------------------------------------ 8. Điểm, đoạn thẳng, đường gấp khúc, hình tứ giác
def gap_khuc(lens, labels=True):
    """đường gấp khúc ABCD… の図（各辺の長さを書く）"""
    pts = [(20, 110)]
    ang = [-40, 35, -35, 40, -30]
    sc = 18
    for i, L in enumerate(lens):
        a = math.radians(ang[i % len(ang)])
        x, y = pts[-1]
        pts.append((x + L * sc * math.cos(a), y + L * sc * math.sin(a)))
    W = max(p[0] for p in pts) + 30
    s = ["<polyline points='%s' fill='none' stroke='%s' stroke-width='2.5'/>" % (" ".join("%.1f,%.1f" % p for p in pts), BLUE)]
    for i, (x, y) in enumerate(pts):
        s.append("<circle cx='%.1f' cy='%.1f' r='3.5' fill='%s'/>" % (x, y, INK))
        s.append(text(x, y + (18 if i % 2 == 0 else -9), "ABCDEF"[i], 15, col=GREEN))
    for i, L in enumerate(lens):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        s.append(text(mx + (12 if i % 2 == 0 else 14), my + (4 if i % 2 == 0 else 12), "%d cm" % L, 13, anchor="start", col=RED))
    return pic(svg_wrap(int(W) + 40, 150, "".join(s), "đường gấp khúc"), "đường gấp khúc " + "".join("ABCDEF"[:len(lens) + 1]), lg=True)


def m_gap_khuc():
    k = ri(2, 4)
    lens = [ri(2, 9) for _ in range(k)]
    nm = "".join("ABCDE"[:k + 1])
    s = sum(lens)
    return mcq("Tính độ dài đường gấp khúc %s.%s" % (nm, gap_khuc(lens)), "%d cm" % s,
               ["%d cm" % x for x in (s - lens[-1], s + 1, max(lens) * k, s - 1) if x != s],
               "Cộng độ dài các đoạn thẳng: %s = %d (cm)." % (" + ".join(map(str, lens)), s))


def m_gap_khuc_doan():
    k = ri(2, 5)
    nm = "".join("ABCDEF"[:k + 1])
    if ri(0, 1):
        return mcq("Đường gấp khúc %s gồm mấy đoạn thẳng?" % nm, num(k), [num(k + 1), num(k - 1) if k > 2 else num(k + 2), num(2 * k)],
                   "Các đoạn thẳng: %s. Có %d đoạn." % (", ".join(nm[i:i + 2] for i in range(k)), k))
    L = ri(2, 9)
    return mcq("Đường gấp khúc %s có %d đoạn thẳng, mỗi đoạn dài %d cm. Độ dài đường gấp khúc là bao nhiêu?" % (nm, k, L), "%d cm" % (k * L),
               ["%d cm" % x for x in (k + L, (k + 1) * L, k * L - 1)], "%s = %d (cm)." % (" + ".join([str(L)] * k), k * L))


def poly_svg(n):
    """ngẫu nhiên: đa giác n cạnh (lồi)"""
    import vn_common as C
    cx, cy = 90, 68
    angs = sorted(C.R.uniform(0, 2 * math.pi) for _ in range(n))
    for i in range(n):
        if (angs[(i + 1) % n] - angs[i]) % (2 * math.pi) < 0.7:
            return None
    pts = [(cx + ri(42, 70) * math.cos(a), cy + ri(36, 56) * math.sin(a)) for a in angs]
    s = "<polygon points='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (" ".join("%.0f,%.0f" % p for p in pts), FILL, GREEN)
    s += "".join("<circle cx='%.0f' cy='%.0f' r='3' fill='%s'/>" % (x, y, INK) for x, y in pts)
    return svg_wrap(180, 136, s, "hình")


def m_tu_giac():
    n = ch([3, 4, 4, 5])
    sv = poly_svg(n)
    if sv is None:
        return None
    f = pic(sv, "một hình có %d cạnh" % n)
    if ri(0, 1):
        return mcq("Hình này có mấy cạnh?%s" % f, "%d cạnh" % n, ["%d cạnh" % x for x in (3, 4, 5, 6) if x != n],
                   "Đếm các cạnh (hoặc đếm các đỉnh): %d cạnh." % n)
    nm = {3: "Hình tam giác", 4: "Hình tứ giác", 5: "Hình có 5 cạnh"}[n]
    return mcq("Hình này là hình gì?%s" % f, nm, [x for x in ("Hình tam giác", "Hình tứ giác", "Hình có 5 cạnh", "Hình tròn") if x != nm],
               "Hình có 4 cạnh là hình tứ giác." if n == 4 else "Đếm cạnh: %d cạnh." % n)


HINHHOC = [("Ba điểm A, B, C cùng nằm trên một đường thẳng. Ta nói ba điểm đó thế nào?", "Thẳng hàng", ["Cách đều", "Song song", "Vuông góc"], "Ba điểm cùng nằm trên một đường thẳng là ba điểm thẳng hàng."),
           ("Đoạn thẳng AB có mấy điểm đầu mút?", "2 điểm", ["1 điểm", "3 điểm", "Không có điểm nào"], "Đoạn thẳng AB có hai đầu mút là A và B."),
           ("Có 3 điểm không thẳng hàng. Nối từng cặp điểm được mấy đoạn thẳng?", "3 đoạn thẳng", ["2 đoạn thẳng", "4 đoạn thẳng", "6 đoạn thẳng"], "Các đoạn: AB, BC, CA."),
           ("Có 4 điểm, không có 3 điểm nào thẳng hàng. Nối từng cặp điểm được mấy đoạn thẳng?", "6 đoạn thẳng", ["4 đoạn thẳng", "5 đoạn thẳng", "8 đoạn thẳng"], "AB, AC, AD, BC, BD, CD: 6 đoạn."),
           ("Đường nào kéo dài mãi về hai phía?", "Đường thẳng", ["Đoạn thẳng", "Đường gấp khúc", "Đường cong"], "Đoạn thẳng có hai đầu mút; đường thẳng kéo dài mãi về hai phía."),
           ("Hình tứ giác có mấy cạnh?", "4 cạnh", ["3 cạnh", "5 cạnh", "6 cạnh"], "Tứ giác: 4 cạnh, 4 góc."),
           ("Hình tứ giác có mấy đỉnh?", "4 đỉnh", ["3 đỉnh", "5 đỉnh", "2 đỉnh"], "Mỗi góc của tứ giác ứng với một đỉnh: 4 đỉnh."),
           ("Hình chữ nhật có phải là hình tứ giác không?", "Có, vì có 4 cạnh", ["Không, vì có góc vuông", "Không, vì cạnh dài bằng nhau", "Chỉ khi đặt nằm ngang"], "Hình chữ nhật có 4 cạnh nên là tứ giác."),
           ("Đường gấp khúc ABC gồm những đoạn thẳng nào?", "AB và BC", ["AB và AC", "AC và BC", "AB, BC và CA"], "Đường gấp khúc ABC: đi từ A đến B rồi đến C."),
           ("Đường gấp khúc khép kín có 3 đoạn thẳng là hình gì?", "Hình tam giác", ["Hình tứ giác", "Hình tròn", "Đường thẳng"], "3 đoạn thẳng khép kín tạo thành hình tam giác."),
           ("Đường gấp khúc khép kín có 4 đoạn thẳng là hình gì?", "Hình tứ giác", ["Hình tam giác", "Hình tròn", "Đoạn thẳng"], "4 đoạn thẳng khép kín tạo thành hình tứ giác."),
           ("Mép quyển sách là đường gì?", "Đường thẳng (một đoạn thẳng)", ["Đường cong", "Đường gấp khúc", "Đường tròn"], "Mép sách thẳng."),
           ("Vành chiếc nón lá là đường gì?", "Đường cong", ["Đoạn thẳng", "Đường gấp khúc", "Đường thẳng"], "Vành nón tròn, là đường cong."),
           ("Con đường đi lên dốc rồi rẽ nhiều lần, mỗi khúc thẳng, giống đường gì?", "Đường gấp khúc", ["Đường thẳng", "Đường cong", "Đường tròn"], "Nhiều đoạn thẳng nối tiếp nhau là đường gấp khúc.")]


def u8():
    rows = HINHHOC
    return U("diem-doan-thang-duong-gap-khuc-hinh-tu-giac", "H",
             "Nhận biết điểm, đoạn thẳng, đường thẳng, đường cong, ba điểm thẳng hàng, đường gấp khúc, hình tứ giác; tính độ dài đường gấp khúc.",
             "Đoạn thẳng, đường gấp khúc, hình tứ giác", "Đường gấp khúc, hình tứ giác",
             "Phiếu bài tập Toán lớp 2: điểm, đoạn thẳng, ba điểm thẳng hàng, đường gấp khúc, độ dài đường gấp khúc, hình tứ giác. 100 câu có đáp án.",
             "Độ dài đường gấp khúc = tổng các đoạn", "Hình tứ giác có 4 cạnh, 4 đỉnh, 4 góc.",
             ["Đoạn thẳng AB có hai đầu mút A và B. Đường thẳng kéo dài mãi về hai phía.",
              "Đường gấp khúc gồm nhiều đoạn thẳng nối tiếp nhau. Muốn tính độ dài, cộng độ dài các đoạn.",
              "Hình tứ giác có 4 cạnh. Hình vuông, hình chữ nhật cũng là tứ giác."],
             [("Đường gấp khúc ABCD có AB = 3 cm, BC = 4 cm, CD = 5 cm.", ["3 + 4 + 5 = 12."], "12 cm."),
              ("Hình có 4 cạnh, 4 góc là hình gì?", ["Đếm được 4 cạnh."], "Hình tứ giác.")],
             [("Chỉ cộng hai đoạn đầu", "Cộng tất cả các đoạn của đường gấp khúc."),
              ("Cho rằng hình vuông không phải tứ giác", "Hình vuông có 4 cạnh nên vẫn là hình tứ giác.")],
             [("Đường gấp khúc khác đường cong thế nào?", "Đường gấp khúc gồm các đoạn thẳng, có chỗ gấp. Đường cong uốn liền, không có đoạn thẳng."),
              ("Có 4 cạnh dài bằng nhau thì là tứ giác gì?", "Đó là tứ giác; nếu thêm 4 góc vuông thì là hình vuông.")],
             [("Độ dài đường gấp khúc", [(named(m_gap_khuc, "gap_khuc"), 20)]),
              ("Đếm đoạn thẳng", [(named(m_gap_khuc_doan, "gap_khuc_doan"), 20)]),
              ("Hình tứ giác", [(named(m_tu_giac, "tu_giac"), 20)]),
              ("Điểm, đoạn thẳng, đường thẳng", [(named(_bank_h(rows), "hh"), 10), (named(m_gap_khuc, "gap_khuc"), 10)]),
              ("Luyện tập chung", [(named(m_tu_giac, "tu_giac"), 10), (named(m_gap_khuc_doan, "gap_khuc_doan"), 10)])])


def _bank_h(rows):
    it = iter(R_sample(rows, len(rows)))

    def mk():
        try:
            q, a, w, e = next(it)
        except StopIteration:
            return None
        return mcq(q, a, w, e)
    return mk


# ------------------------------------------------------------ 9. Ngày – giờ, giờ – phút, ngày – tháng
def m_gio_phut():
    h = ri(1, 12)
    m = ch([0, 15, 30])
    if m == 0:
        txt = "%d giờ" % h
    elif m == 15:
        txt = "%d giờ 15 phút" % h
    else:
        txt = "%d giờ 30 phút" % h
    wr = ["%d giờ %d phút" % (h, x) if x else "%d giờ" % h for x in (0, 15, 30) if x != m]
    wr.append("%d giờ %s" % ((h % 12) + 1, "30 phút" if m else "15 phút"))
    wr.append("3 giờ %d phút" % (h * 5 % 60) if h * 5 % 60 not in (0, 15, 30) else "%d giờ 45 phút" % h)
    return mcq("Đồng hồ chỉ mấy giờ?%s" % dong_ho(h, m), txt, wr,
               "Kim ngắn gần số %d, kim dài chỉ số %d: %s." % (h, m // 5 if m else 12, txt) + (" Còn đọc là %d giờ rưỡi." % h if m == 30 else ""))


def m_buoi():
    h = ri(13, 23)
    b = "chiều" if h < 18 else "tối"
    if ri(0, 1):
        return mcq("%d giờ %s còn gọi là mấy giờ?" % (h - 12, b), "%d giờ" % h, ["%d giờ" % x for x in (h - 12 + 10, h + 1, h - 1) if x != h],
                   "%d + 12 = %d nên %d giờ %s là %d giờ." % (h - 12, h, h - 12, b, h))
    return mcq("%d giờ còn gọi là mấy giờ %s?" % (h, b), "%d giờ %s" % (h - 12, b),
               ["%d giờ %s" % (x, b) for x in (h - 10, h - 13 if h > 13 else h - 11, h % 10 if h % 10 else 10) if x != h - 12 and x > 0] + ["%d giờ sáng" % (h - 12)],
               "%d − 12 = %d nên %d giờ là %d giờ %s." % (h, h - 12, h, h - 12, b))


THANG = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}


def m_thang():
    t = ri(1, 12)
    k = ri(0, 2)
    if k == 0 and t != 2:
        return mcq("Tháng %d có bao nhiêu ngày?" % t, "%d ngày" % THANG[t], ["%d ngày" % x for x in (30, 31, 28, 29) if x != THANG[t]],
                   "Đếm trên nắm tay: tháng %d có %d ngày." % (t, THANG[t]))
    if k == 1:
        d = ri(1, THANG[t] - 7)
        k2 = ri(7, min(14, THANG[t] - d))
        return mcq("Hôm nay là ngày %d tháng %d. Hỏi %d ngày nữa là ngày nào?" % (d, t, k2), "Ngày %d tháng %d" % (d + k2, t),
                   ["Ngày %d tháng %d" % (x, t) for x in (d + k2 - 1, d + k2 + 1, d + k2 + 7) if x <= THANG[t]] + ["Ngày %d tháng %d" % (d + k2, t % 12 + 1)],
                   "%d + %d = %d." % (d, k2, d + k2))
    i = ri(0, 6)
    d = ri(1, 14)
    return mcq("Tháng %d, ngày %d là %s. Hỏi ngày %d tháng %d là thứ mấy?" % (t, d, tl(i), d + 7, t), THU[i],
               [THU[(i + x) % 7] for x in (1, -1, 2)], "Sau 7 ngày lại đến %s: ngày %d cũng là %s." % (tl(i), d + 7, tl(i)))


def m_gio_bai2():
    A = name()
    act = ch(["làm bài tập", "đọc sách", "đá bóng", "tập bơi", "vẽ tranh", "giúp mẹ nấu cơm"])
    h = ri(14, 19)
    d = ri(1, 3)
    return mcq("%s bắt đầu %s lúc %d giờ và làm trong %d giờ. Hỏi %s làm xong lúc mấy giờ chiều hoặc tối?" % (A, act, h, d, A),
               "%d giờ %s" % (h + d - 12, "chiều" if h + d < 18 else "tối"),
               ["%d giờ %s" % (h + d - 12, "sáng"), "%d giờ %s" % (h + d - 11, "chiều" if h + d - 11 < 6 else "tối"), "%d giờ %s" % (h - 12, "chiều" if h < 18 else "tối")],
               "%d + %d = %d giờ, tức là %d giờ %s." % (h, d, h + d, h + d - 12, "chiều" if h + d < 18 else "tối"))


NGAYGIO = [("Một ngày có bao nhiêu giờ?", "24 giờ", ["12 giờ", "60 giờ", "7 giờ"], "Một ngày có 24 giờ."),
           ("Một giờ có bao nhiêu phút?", "60 phút", ["100 phút", "30 phút", "24 phút"], "1 giờ = 60 phút."),
           ("Một tuần lễ có bao nhiêu ngày?", "7 ngày", ["5 ngày", "10 ngày", "30 ngày"], "Một tuần có 7 ngày."),
           ("Một năm có bao nhiêu tháng?", "12 tháng", ["10 tháng", "7 tháng", "30 tháng"], "Một năm có 12 tháng."),
           ("Nửa giờ là bao nhiêu phút?", "30 phút", ["15 phút", "50 phút", "60 phút"], "Nửa giờ = 30 phút."),
           ("Buổi sáng tính từ mấy giờ đến mấy giờ?", "Từ 1 giờ sáng đến 10 giờ sáng", ["Từ 1 giờ chiều đến 6 giờ chiều", "Từ 7 giờ tối đến 12 giờ đêm", "Từ 11 giờ trưa đến 12 giờ trưa"], "Buổi sáng: từ 1 giờ đến 10 giờ."),
           ("Tháng nào có 28 hoặc 29 ngày?", "Tháng 2", ["Tháng 1", "Tháng 4", "Tháng 12"], "Tháng 2 có 28 ngày (năm nhuận 29 ngày)."),
           ("21 giờ là mấy giờ tối?", "9 giờ tối", ["11 giờ tối", "8 giờ tối", "2 giờ chiều"], "21 − 12 = 9.")]


def u9():
    return U("ngay-gio-gio-phut-ngay-thang", "H",
             "Nhận biết một ngày có 24 giờ, một giờ có 60 phút; xem giờ (giờ đúng, 15 phút, 30 phút); đọc giờ buổi chiều, tối; xem lịch tháng.",
             "Ngày – giờ, giờ – phút, ngày – tháng", "Ngày, giờ, phút, tháng",
             "Phiếu bài tập Toán lớp 2: ngày giờ, giờ phút, xem đồng hồ 15 phút 30 phút, 13 giờ là 1 giờ chiều, xem lịch tháng. 100 câu có đáp án.",
             "1 ngày = 24 giờ, 1 giờ = 60 phút", "15 giờ là 3 giờ chiều; 8 giờ 30 phút còn gọi là 8 giờ rưỡi.",
             ["Kim ngắn chỉ giờ, kim dài chỉ phút. Kim dài chỉ số 3 là 15 phút, chỉ số 6 là 30 phút.",
              "Giờ buổi chiều, tối: trừ đi 12. 15 giờ là 3 giờ chiều, 20 giờ là 8 giờ tối.",
              "Cùng một thứ trong tháng thì ngày cách nhau 7: thứ Hai ngày 3, thứ Hai sau là ngày 10."],
             [("Kim ngắn ở giữa số 8 và 9, kim dài chỉ số 6.", ["Kim dài ở số 6: 30 phút.", "Kim ngắn đã qua số 8."], "8 giờ 30 phút."),
              ("17 giờ là mấy giờ chiều?", ["17 − 12 = 5."], "5 giờ chiều.")],
             [("Kim dài chỉ số 6 mà đọc là 6 phút", "Mỗi số trên mặt đồng hồ ứng với 5 phút: số 6 là 30 phút."),
              ("Đọc 15 giờ là 5 giờ chiều", "15 − 12 = 3: 15 giờ là 3 giờ chiều.")],
             [("Vì sao có cách gọi 13 giờ, 14 giờ?", "Một ngày có 24 giờ. Gọi 13 giờ, 14 giờ… giúp không nhầm giữa giờ sáng và giờ chiều."),
              ("Làm sao nhớ tháng nào có 31 ngày?", "Nắm tay lại, đếm các tháng trên mu bàn tay: tháng ở chỗ lồi có 31 ngày, chỗ lõm có 30 ngày (trừ tháng 2).")],
             [("Xem đồng hồ", [(named(m_gio_phut, "gio_phut"), 20)]),
              ("Giờ chiều, giờ tối", [(named(m_buoi, "buoi"), 10), (named(_bank_h(NGAYGIO), "ng"), 8), (named(m_gio_phut, "gio_phut"), 2)]),
              ("Xem lịch tháng", [(named(m_thang, "thang"), 20)]),
              ("Thời gian quanh em", [(named(m_gio_bai2, "gio_bai2"), 20)]),
              ("Luyện tập chung", [(named(m_gio_phut, "gio_phut"), 4), (named(m_thang, "thang"), 8), (named(m_buoi, "buoi"), 8)])])


# ------------------------------------------------------------ 10-11. Phép nhân, phép chia
def m_tong_nhan():
    k = ri(2, 5)
    a = ri(2, 9)
    right = "%d × %d" % (a, k)
    return mcq("Viết tổng %s thành phép nhân." % " + ".join([str(a)] * k), right,
               ["%d × %d" % (a, a) if a != k else "%d × %d" % (a, k + 1), "%d + %d" % (a, k), "%d × %d" % (a + k, k)],
               "%d được lấy %d lần: %d × %d = %d." % (a, k, a, k, a * k))


def m_nhom_nhan(tbl):
    def mk():
        a = ch(tbl)
        k = ri(2, 10)
        kd = ch(KINDS)
        f = pic(P.groups_svg([(a, kd)] * k, 18), "%d nhóm, mỗi nhóm %d %s" % (k, a, v(kd)))
        return mcq("Có %d nhóm, mỗi nhóm có %d %s. Có tất cả bao nhiêu %s?%s" % (k, a, v(kd), v(kd), f), num(a * k),
                   [num(a + k), num(a * (k + 1)), num(a * (k - 1)), num(a * k + 1)],
                   "%d được lấy %d lần: %d × %d = %d." % (a, k, a, k, a * k))
    return named(mk, "nhom_nhan")


def m_bang_nhan(tbl, hi=10):
    def mk():
        a = ch(tbl)
        b = ri(1, hi)
        if ri(0, 1):
            a, b = b, a
        r = a * b
        if ri(0, 2) == 0:
            return mcq("Tìm số thích hợp: %d × ? = %d" % (a, r), num(b), [num(b + 1), num(b - 1) if b > 1 else num(b + 2), num(r - a) if r - a != b else num(b + 3), num(a)],
                       "Vì %d × %d = %d nên số cần tìm là %d." % (a, b, r, b)) if a != b else None
        return mcq("Tính: %d × %d = ?" % (a, b), num(r), [num(r + min(a, b)), num(r - min(a, b)) if r > min(a, b) else None, num(a + b), num(r + 1)],
                   "%d × %d = %d." % (a, b, r))
    return named(mk, "bang_nhan")


def m_ten_nhan():
    a, b = ri(2, 5), ri(2, 10)
    part = ch(["thừa số", "tích"])
    if part == "tích":
        return mcq("Trong phép nhân %d × %d = %d, số %d gọi là gì?" % (a, b, a * b, a * b), "Tích", ["Thừa số", "Tổng", "Thương"],
                   "Thừa số × thừa số = tích.")
    return mcq("Trong phép nhân %d × %d = %d, số %d gọi là gì?" % (a, b, a * b, ch([a, b])), "Thừa số", ["Tích", "Số hạng", "Số chia"],
               "Thừa số × thừa số = tích.")


def m_bai_nhan(tbl):
    def mk():
        a = ch(tbl)
        k = ri(2, 10)
        rows = [("Mỗi bàn có %d bạn ngồi. Hỏi %d bàn có bao nhiêu bạn?", "bạn"),
                ("Mỗi con gà có %d chân. Hỏi %d con gà có bao nhiêu chân?", "chân"),
                ("Mỗi bông hoa có %d cánh. Hỏi %d bông hoa có bao nhiêu cánh?", "cánh"),
                ("Mỗi túi có %d quả cam. Hỏi %d túi có bao nhiêu quả cam?", "quả cam"),
                ("Mỗi hộp có %d cái bánh. Hỏi %d hộp có bao nhiêu cái bánh?", "cái bánh"),
                ("Mỗi bàn tay có %d ngón. Hỏi %d bàn tay có bao nhiêu ngón?", "ngón"),
                ("Mỗi đĩa có %d quả táo. Hỏi %d đĩa có bao nhiêu quả táo?", "quả táo"),
                ("Mỗi chiếc xe đạp có %d bánh xe. Hỏi %d chiếc xe đạp có bao nhiêu bánh xe?", "bánh xe")]
        t, u_ = ch(rows)
        if "chân" in t and a != 2 or "cánh" in t and a != 5 or "ngón" in t and a != 5 or "xe đạp" in t and a != 2 or "bàn có" in t and a != 2:
            return None
        return mcq(t % (a, k), "%d %s" % (a * k, u_), ["%d %s" % (x, u_) for x in (a + k, a * (k + 1), a * k - a)],
                   "%d × %d = %d (%s)." % (a, k, a * k, u_))
    return named(mk, "bai_nhan")


def u10():
    return U("phep-nhan-bang-nhan-2-bang-nhan-5", "S",
             "Nhận biết ý nghĩa phép nhân (tổng các số hạng bằng nhau); thừa số, tích; bảng nhân 2, bảng nhân 5; giải bài toán.",
             "Phép nhân. Bảng nhân 2, bảng nhân 5", "Phép nhân, bảng nhân 2 và 5",
             "Phiếu bài tập Toán lớp 2: phép nhân, thừa số và tích, bảng nhân 2, bảng nhân 5, bài toán nhân. 100 câu có hình và đáp án.",
             "Lấy một số nhiều lần thì làm phép nhân", "2 + 2 + 2 = 2 × 3 = 6. Thừa số × thừa số = tích.",
             ["Tổng các số hạng bằng nhau viết được thành phép nhân: 5 + 5 + 5 = 5 × 3.",
              "Số được lấy viết trước, số lần lấy viết sau.",
              "Bảng nhân 2: mỗi lần thêm 2. Bảng nhân 5: mỗi lần thêm 5."],
             [("Có 4 đĩa, mỗi đĩa 5 quả cam. Có bao nhiêu quả?", ["5 được lấy 4 lần: 5 × 4.", "5 × 4 = 20."], "20 quả cam."),
              ("2 × 7 = ?", ["2, 4, 6, 8, 10, 12, 14."], "14.")],
             [("5 + 5 + 5 viết là 5 × 5", "Đếm số lần lấy: 3 lần, nên là 5 × 3."),
              ("Nhầm phép nhân với phép cộng: 2 × 6 = 8", "2 × 6 là 2 lấy 6 lần: 12.")],
             [("2 × 5 và 5 × 2 có bằng nhau không?", "Bằng nhau, đều bằng 10. Đổi chỗ các thừa số, tích không đổi."),
              ("Học bảng nhân thế nào cho nhớ?", "Đếm thêm: 5, 10, 15, 20… và luyện với đồ vật thật như ngón tay, chân gà.")],
             [("Tổng thành tích", [(named(m_tong_nhan, "tong_nhan"), 14), (named(m_ten_nhan, "ten_nhan"), 6)]),
              ("Nhân theo hình", [(m_nhom_nhan([2, 5]), 20)]),
              ("Bảng nhân 2", [(m_bang_nhan([2]), 20)]),
              ("Bảng nhân 5", [(m_bang_nhan([5]), 20)]),
              ("Bài toán", [(m_bai_nhan([2, 5]), 20)])])


def m_chia_deu(tbl):
    def mk():
        d = ch(tbl)
        q_ = ri(1, 10)
        n = d * q_
        kd = ch(KINDS)
        f = pic(P.groups_svg([(q_, kd)] * d, 18), "%d %s chia đều thành %d nhóm" % (n, v(kd), d))
        return mcq("Chia đều %d %s vào %d nhóm. Mỗi nhóm có mấy %s?%s" % (n, v(kd), d, VAT[kd][1], f), num(q_),
                   [num(n - d), num(q_ + 1), num(q_ - 1) if q_ > 1 else num(q_ + 2), num(d)],
                   "%d : %d = %d." % (n, d, q_))
    return named(mk, "chia_deu")


def m_bang_chia(tbl):
    def mk():
        d = ch(tbl)
        q_ = ri(1, 10)
        n = d * q_
        k = ri(0, 2)
        if k == 2:
            return mcq("Tìm số thích hợp: %d : ? = %d" % (n, q_), num(d), [num(d + 1), num(n - q_) if n - q_ != d else num(d + 2), num(q_ + d), num(d + 3)],
                       "Vì %d : %d = %d nên số cần tìm là %d." % (n, d, q_, d)) if q_ != d else None
        if k == 0:
            return mcq("Tính: %d : %d = ?" % (n, d), num(q_), [num(n - d), num(q_ + 1), num(q_ + 2), num(d)],
                       "Vì %d × %d = %d nên %d : %d = %d." % (d, q_, n, n, d, q_))
        return mcq("Tính: %d : %d = ?" % (n, q_), num(d), [num(n - q_), num(d + 1), num(q_), num(d + 3)],
                   "Vì %d × %d = %d nên %d : %d = %d." % (q_, d, n, n, q_, d)) if q_ > 1 and q_ != d else None
    return named(mk, "bang_chia")


def m_nhan_chia():
    d = ch([2, 5])
    q_ = ri(2, 10)
    n = d * q_
    right = ch(["%d : %d = %d" % (n, d, q_), "%d : %d = %d" % (n, q_, d)])
    return mcq("Từ phép nhân %d × %d = %d, em viết được phép chia nào đúng?" % (d, q_, n), right,
               ["%d : %d = %d" % (n, d, q_ + 1), "%d : %d = %d" % (d, q_, n), "%d − %d = %d" % (n, d, n - d) if right.endswith(" = %d" % q_) else "%d : %d = %d" % (n, q_, d + 1)],
               "Lấy tích chia cho thừa số này được thừa số kia.")


def m_bai_chia(tbl):
    def mk():
        d = ch(tbl)
        q_ = ri(2, 10)
        n = d * q_
        rows = [("Có %d quả cam chia đều vào %d đĩa. Hỏi mỗi đĩa có mấy quả cam?", "quả cam", "share"),
                ("Có %d học sinh xếp đều thành %d hàng. Hỏi mỗi hàng có mấy học sinh?", "học sinh", "share"),
                ("Có %d cái bánh, mỗi hộp xếp %d cái. Hỏi xếp được mấy hộp?", "hộp", "group"),
                ("Có %d bông hoa cắm đều vào %d lọ. Hỏi mỗi lọ có mấy bông hoa?", "bông hoa", "share"),
                ("Có %d chiếc đũa, mỗi đôi có %d chiếc. Hỏi có mấy đôi đũa?", "đôi đũa", "group"),
                ("Có %d viên bi, chia cho mỗi bạn %d viên. Hỏi chia được cho mấy bạn?", "bạn", "group")]
        t, u_, kind = ch(rows)
        if "đôi" in t and d != 2:
            return None
        return mcq(t % (n, d), "%d %s" % (q_, u_), ["%d %s" % (x, u_) for x in (n - d, q_ + 1, n + d) if x > 0],
                   "%d : %d = %d (%s)." % (n, d, q_, u_))
    return named(mk, "bai_chia")


def u11():
    return U("phep-chia-bang-chia-2-bang-chia-5", "S",
             "Nhận biết ý nghĩa phép chia (chia đều, chia theo nhóm); số bị chia, số chia, thương; bảng chia 2, bảng chia 5; giải bài toán.",
             "Phép chia. Bảng chia 2, bảng chia 5", "Phép chia, bảng chia 2 và 5",
             "Phiếu bài tập Toán lớp 2: phép chia, chia đều, bảng chia 2, bảng chia 5, phép chia từ phép nhân, bài toán. 100 câu có đáp án.",
             "Chia đều thành các phần bằng nhau", "Vì 5 × 4 = 20 nên 20 : 5 = 4 và 20 : 4 = 5.",
             ["Chia đều 10 cái kẹo cho 2 bạn: mỗi bạn 5 cái. Viết 10 : 2 = 5.",
              "10 là số bị chia, 2 là số chia, 5 là thương.",
              "Muốn chia nhanh, nhớ bảng nhân: 2 × 5 = 10 nên 10 : 2 = 5."],
             [("15 : 5 = ?", ["5 × 3 = 15."], "3."),
              ("Có 12 quả cam xếp vào các đĩa, mỗi đĩa 2 quả. Được mấy đĩa?", ["12 : 2 = 6."], "6 đĩa.")],
             [("Lấy số chia chia số bị chia: 2 : 10", "Số lớn (số bị chia) viết trước: 10 : 2."),
              ("Chia không đều", "Chia đều nghĩa là các phần bằng nhau.")],
             [("Phép chia liên quan gì đến phép nhân?", "Phép chia là phép tính ngược của phép nhân: biết 2 × 6 = 12 thì 12 : 2 = 6."),
              ("Dấu chia viết thế nào?", "Ở tiểu học Việt Nam dùng dấu hai chấm «:», ví dụ 10 : 2 = 5.")],
             [("Chia đều theo hình", [(m_chia_deu([2, 5]), 20)]),
              ("Bảng chia 2", [(m_bang_chia([2]), 20)]),
              ("Bảng chia 5", [(m_bang_chia([5]), 20)]),
              ("Nhân và chia", [(named(m_nhan_chia, "nhan_chia"), 14), (m_bang_nhan([2, 5]), 6)]),
              ("Bài toán", [(m_bai_chia([2, 5]), 20)])])


# ------------------------------------------------------------ 12. Khối trụ, khối cầu
KHOI2 = {"cylinder": "khối trụ", "sphere": "khối cầu", "cube": "khối lập phương"}
VATK = [("quả bóng đá", "sphere"), ("hộp sữa bò hình ống", "cylinder"), ("lon nước ngọt", "cylinder"), ("quả địa cầu", "sphere"),
        ("viên bi", "sphere"), ("cái trống", "cylinder"), ("viên xúc xắc", "cube"), ("khúc gỗ tròn", "cylinder"),
        ("quả cam", "sphere"), ("cái cốc thủy tinh không quai", "cylinder"), ("khối rubik", "cube"), ("viên phấn tròn", "cylinder")]


def m_khoi2():
    k = ch(list(KHOI2))
    c = ch(["red", "blue", "yellow", "green"])
    f = pic(P.one_solid_svg(k, c), "một khối")
    return mcq("Đây là khối gì?%s" % f, cap(KHOI2[k]), [cap(x) for x in KHOI2.values() if x != KHOI2[k]] + ["Khối hộp chữ nhật", "Hình tròn"],
               {"cylinder": "Khối trụ có hai mặt đáy là hình tròn.", "sphere": "Khối cầu tròn đều, lăn được về mọi phía.",
                "cube": "Khối lập phương có 6 mặt vuông bằng nhau."}[k])


def m_vat_khoi2():
    t, k = ch(VATK)
    return mcq("%s có dạng khối gì?" % cap(t), cap(KHOI2[k]), [cap(x) for x in KHOI2.values() if x != KHOI2[k]] + ["Khối hộp chữ nhật"],
               "%s có dạng %s." % (cap(t), KHOI2[k]))


def m_dem_khoi():
    items = []
    cnt = {"cylinder": 0, "sphere": 0, "cube": 0}
    for _ in range(ri(4, 6)):
        k = ch(list(KHOI2))
        cnt[k] += 1
        items.append(("solid", k, ch(["red", "blue", "yellow", "green"]), 0))
    t = ch(list(KHOI2))
    items = items[:4]
    cnt = {k: sum(1 for it in items if it[1] == k) for k in KHOI2}
    f = pic(P.lettered_mix_svg(items, 22), "các khối A, B, C, D")
    return mcq("Trong hình có mấy %s?%s" % (KHOI2[t], f), num(cnt[t]), [num(x) for x in (cnt[t] + 1, cnt[t] - 1 if cnt[t] else 4, 4 - cnt[t] if 4 - cnt[t] != cnt[t] else cnt[t] + 2)],
               "Đếm: có %d %s." % (cnt[t], KHOI2[t]))


def m_khac_loai():
    a, b = R_sample(list(KHOI2), 2)
    i = ri(0, 3)
    items = [("solid", b if j == i else a, ch(["red", "blue", "yellow", "green"]), 0) for j in range(4)]
    f = pic(P.lettered_mix_svg(items, 22), "bốn khối A, B, C, D")
    ans = "ABCD"[i]
    return mcq("Khối nào khác ba khối còn lại?%s" % f, "Khối " + ans, ["Khối " + x for x in "ABCD" if x != ans],
               "Khối %s là %s, ba khối kia là %s." % (ans, KHOI2[b], KHOI2[a]))


TINHCHAT = [("Khối nào lăn được về mọi phía?", "Khối cầu", ["Khối trụ", "Khối lập phương", "Khối hộp chữ nhật"], "Khối cầu tròn đều nên lăn về mọi phía."),
            ("Khối nào có hai mặt đáy là hình tròn?", "Khối trụ", ["Khối cầu", "Khối lập phương", "Khối hộp chữ nhật"], "Khối trụ có hai đáy tròn."),
            ("Khối nào có 6 mặt là hình vuông bằng nhau?", "Khối lập phương", ["Khối trụ", "Khối cầu", "Khối hộp chữ nhật"], "Khối lập phương có 6 mặt vuông."),
            ("Khối nào đặt đứng thì không lăn, đặt nằm thì lăn được?", "Khối trụ", ["Khối cầu", "Khối lập phương", "Khối hộp chữ nhật"], "Khối trụ nằm ngang thì lăn được."),
            ("Khối nào không có mặt phẳng nào?", "Khối cầu", ["Khối trụ", "Khối lập phương", "Khối hộp chữ nhật"], "Khối cầu chỉ có mặt cong."),
            ("Muốn xếp chồng cao, nên dùng khối nào?", "Khối lập phương", ["Khối cầu", "Quả bóng", "Viên bi"], "Khối lập phương có mặt phẳng, xếp chồng vững.")]


def u12():
    return U("khoi-tru-khoi-cau", "H",
             "Nhận dạng khối trụ, khối cầu qua vật thật và hình vẽ; phân biệt với khối lập phương, khối hộp chữ nhật.",
             "Khối trụ, khối cầu", "Khối trụ, khối cầu",
             "Phiếu bài tập Toán lớp 2: nhận dạng khối trụ, khối cầu, khối lập phương qua đồ vật và hình vẽ, đếm khối. 100 câu có hình và đáp án.",
             "Khối trụ có 2 đáy tròn, khối cầu tròn đều", "Lon nước là khối trụ, quả bóng là khối cầu.",
             ["Khối cầu tròn đều như quả bóng, lăn được về mọi phía.",
              "Khối trụ có hai mặt đáy là hình tròn và một mặt cong, như lon nước.",
              "Khối lập phương có 6 mặt là hình vuông."],
             [("Lon sữa có dạng khối gì?", ["Có hai đáy tròn, thân cong."], "Khối trụ."),
              ("Quả bóng có dạng khối gì?", ["Tròn đều mọi phía."], "Khối cầu.")],
             [("Gọi khối cầu là hình tròn", "Hình tròn vẽ trên giấy; khối cầu cầm được, như quả bóng."),
              ("Cho rằng cái cốc có quai là khối trụ hoàn toàn", "Thân cốc có dạng khối trụ; quai cốc là phần thêm vào.")],
             [("Khối trụ và khối cầu khác nhau thế nào?", "Khối trụ có hai mặt đáy phẳng hình tròn; khối cầu không có mặt phẳng nào."),
              ("Làm sao giúp bé nhận biết khối?", "Cho bé sờ và lăn đồ vật thật: quả bóng, lon nước, hộp sữa, viên xúc xắc.")],
             [("Đây là khối gì?", [(named(m_khoi2, "khoi2"), 12), (named(_bank_h(TINHCHAT), "tc"), 6), (named(m_vat_khoi2, "vat_khoi2"), 2)]),
              ("Đồ vật quanh em", [(named(m_vat_khoi2, "vat_khoi2"), 10), (named(m_dem_khoi, "dem_khoi"), 10)]),
              ("Đếm khối", [(named(m_dem_khoi, "dem_khoi"), 20)]),
              ("Khối nào khác loại?", [(named(m_khac_loai, "khac_loai"), 20)]),
              ("Luyện tập chung", [(named(m_dem_khoi, "dem_khoi"), 10), (named(m_khac_loai, "khac_loai"), 10)])])


# ------------------------------------------------------------ 13. Các số trong phạm vi 1000
def m_khoi_so():
    h, t, o = ri(1, 9), ri(0, 9), ri(0, 9)
    n = 100 * h + 10 * t + o
    if t > 6 or o > 9:
        return None
    return mcq("Hình biểu diễn số nào?%s" % khoi(h, t, o), num(n), [num(100 * h + 10 * o + t) if o != t else num(n + 10), num(n + 100) if h < 9 else num(n - 100), num(h + t + o), num(n + 1)],
               "%d trăm, %d chục, %d đơn vị là %d." % (h, t, o, n))


def m_cau_tao(lo=100, hi=999):
    def mk():
        n = ri(lo, hi)
        h, t, o = n // 100, n // 10 % 10, n % 10
        k = ri(0, 2)
        if k == 0:
            return mcq("Số gồm %d trăm, %d chục và %d đơn vị là số nào?" % (h, t, o), num(n), [num(100 * h + o * 10 + t) if o != t else num(n + 1), num(h * 10 + t * 10 + o), num(n + 100) if h < 9 else num(n - 100)],
                       "%d trăm = %d; %d chục = %d; viết %d." % (h, 100 * h, t, 10 * t, n))
        if k == 1:
            return mcq("Viết số %d thành tổng các trăm, chục, đơn vị." % n, "%d + %d + %d" % (100 * h, 10 * t, o),
                       ["%d + %d + %d" % (h, t, o), "%d + %d + %d" % (100 * h, t, o), "%d + %d + %d" % (10 * h, 10 * t, o)],
                       "%d = %d + %d + %d." % (n, 100 * h, 10 * t, o)) if t and o else None
        d = ch([h, t, o])
        val = {h: 100 * h, t: 10 * t, o: o}
        if len({h, t, o}) < 3 or d == 0:
            return None
        return mcq("Trong số %d, chữ số %d có giá trị là bao nhiêu?" % (n, d), num(val[d]), [num(x) for x in (d, 10 * d, 100 * d, n) if x != val[d]],
                   "Chữ số %d ở hàng %s." % (d, "trăm" if d == h else "chục" if d == t else "đơn vị"))
    return named(mk, "cau_tao")


def m_tron_tram():
    h = ri(1, 9)
    if ri(0, 1):
        return mcq("%d trăm là số nào?" % h, num(100 * h), [num(10 * h), num(h), num(100 * h + 10), "1000" if h == 9 else num(100 * h + 100)],
                   "%d trăm = %d." % (h, 100 * h))
    return mcq("10 trăm bằng bao nhiêu?" if h == 9 and ri(0, 1) else "Số tròn trăm liền sau %d là số nào?" % (100 * h), "1000" if h == 9 else num(100 * h + 100),
               [num(100 * h + 10), num(100 * h + 1), num(100 * h - 100) if h > 1 else "0"], "Thêm 1 trăm: %d." % (100 * h + 100))


def u13():
    return U("cac-so-trong-pham-vi-1000", "S",
             "Đọc, viết, so sánh các số trong phạm vi 1000; nhận biết trăm, chục, đơn vị; số tròn trăm; viết số thành tổng các trăm, chục, đơn vị.",
             "Các số trong phạm vi 1000: trăm, chục, đơn vị", "Các số trong phạm vi 1000",
             "Phiếu bài tập Toán lớp 2: các số có ba chữ số, trăm chục đơn vị, đọc viết số, so sánh số, số tròn trăm. 100 câu có đáp án.",
             "Số có ba chữ số: trăm, chục, đơn vị", "456 = 400 + 50 + 6, đọc là bốn trăm năm mươi sáu.",
             ["10 đơn vị = 1 chục, 10 chục = 1 trăm, 10 trăm = 1 nghìn (1000).",
              "Số 456: chữ số 4 ở hàng trăm, 5 ở hàng chục, 6 ở hàng đơn vị.",
              "So sánh số có ba chữ số: so sánh hàng trăm trước, rồi hàng chục, rồi hàng đơn vị."],
             [("Số gồm 3 trăm, 0 chục, 7 đơn vị.", ["Viết 3 ở hàng trăm, 0 ở hàng chục, 7 ở hàng đơn vị."], "307, đọc là ba trăm linh bảy."),
              ("So sánh 528 và 582.", ["Hàng trăm bằng nhau.", "Hàng chục: 2 &lt; 8."], "528 &lt; 582.")],
             [("Viết 3 trăm 7 đơn vị thành 37", "Phải có chữ số 0 ở hàng chục: 307."),
              ("Đọc 407 là bốn trăm bảy", "Đọc là bốn trăm linh bảy (hoặc bốn trăm lẻ bảy).")],
             [("Khi nào đọc «linh»?", "Khi chữ số hàng chục là 0 và hàng đơn vị khác 0: 305 đọc là ba trăm linh năm."),
              ("Số 1000 đọc là gì?", "Đọc là một nghìn. Đây là số nhỏ nhất có bốn chữ số.")],
             [("Trăm, chục, đơn vị", [(named(m_khoi_so, "khoi_so"), 14), (named(m_tron_tram, "tron_tram"), 6)]),
              ("Cấu tạo số", [(m_cau_tao(), 20)]),
              ("Đọc và viết số", [(m_doc(100, 999), 20)]),
              ("So sánh số", [(m_dau(100, 999), 12), (m_lon_nhat(100, 999), 8)]),
              ("Sắp xếp và tia số", [(m_xep(100, 999), 10), (m_tia(10, 89, 10), 10)])])


# ------------------------------------------------------------ 14. Mét, ki-lô-mét
DOVI = [("chiều dài lớp học", "m"), ("quãng đường từ Hà Nội đến Hải Phòng", "km"), ("chiều dài cái bút chì", "cm"),
        ("chiều cao cột cờ", "m"), ("quãng đường từ nhà em đến thành phố bên cạnh", "km"), ("chiều dài quyển vở", "cm"),
        ("chiều dài sân trường", "m"), ("chiều dài con sông", "km"), ("chiều dài cái tẩy", "cm"), ("chiều cao ngôi nhà", "m"),
        ("chiều dài gang tay của em", "cm"), ("chiều dài bể bơi", "m"), ("quãng đường từ Huế đến Đà Nẵng", "km"), ("chiều dài chiếc lá", "cm"),
        ("chiều cao cái cây trong sân", "m"), ("chiều dài cây cầu bắc qua sông lớn", "m"), ("chiều dài con kiến", "cm"),
        ("quãng đường ô tô đi trong một giờ", "km"), ("chiều dài bước chân của em", "dm"), ("chiều rộng quyển sách", "cm")]
TENDV = {"cm": "xăng-ti-mét (cm)", "dm": "đề-xi-mét (dm)", "m": "mét (m)", "km": "ki-lô-mét (km)"}


def m_chon_dv():
    t, u_ = ch(DOVI)
    return mcq("Đo %s, nên dùng đơn vị nào?" % t, TENDV[u_], [TENDV[x] for x in TENDV if x != u_],
               "%s nên đo bằng %s." % (cap(t), TENDV[u_]))


def m_doi_dv():
    k = ri(0, 3)
    if k == 0:
        m = ri(1, 9)
        return mcq("%d m = ? cm" % m, "%d cm" % (100 * m), ["%d cm" % (10 * m), "%d cm" % m, "%d cm" % (1000 * m)], "1 m = 100 cm.")
    if k == 1:
        m = ri(1, 9)
        return mcq("%d m = ? dm" % m, "%d dm" % (10 * m), ["%d dm" % (100 * m), "%d dm" % m, "%d dm" % (m + 10)], "1 m = 10 dm.")
    if k == 2:
        x = ri(1, 9)
        return mcq("%d dm = ? cm" % x, "%d cm" % (10 * x), ["%d cm" % (100 * x), "%d cm" % x, "%d cm" % (x + 10)], "1 dm = 10 cm.")
    return mcq("1 km = ? m", "1000 m", ["100 m", "10 m", "10 000 m"], "1 km = 1000 m.") if ri(0, 3) == 0 else None


def m_m_tinh():
    a, b = ri(5, 500), ri(5, 400)
    u_ = ch(["m", "km"])
    if ri(0, 1):
        if a + b > 1000:
            return None
        return mcq("Tính: %d %s + %d %s = ?" % (a, u_, b, u_), "%s %s" % (num(a + b), u_), ["%s %s" % (num(x), u_) for x in (a + b + 10, abs(a - b), a + b - 1)] + [num(a + b)],
                   "%d + %d = %d (%s)." % (a, b, a + b, u_))
    if a <= b:
        return None
    return mcq("Tính: %d %s − %d %s = ?" % (a, u_, b, u_), "%s %s" % (num(a - b), u_), ["%s %s" % (num(x), u_) for x in (a + b, a - b + 10, a - b - 1)],
               "%d − %d = %d (%s)." % (a, b, a - b, u_))


def m_bai_km():
    A = name()
    rows = [("Quãng đường từ nhà {A} đến trường dài {a} m, từ trường đến thư viện dài {b} m. Hỏi quãng đường từ nhà {A} qua trường đến thư viện dài bao nhiêu mét?", "m", 1),
            ("Một cuộn dây dài {a} m, người ta cắt đi {b} m. Hỏi cuộn dây còn lại bao nhiêu mét?", "m", -1),
            ("Ô tô đi buổi sáng được {a} km, buổi chiều đi được {b} km. Hỏi cả ngày ô tô đi được bao nhiêu ki-lô-mét?", "km", 1),
            ("Quãng đường dài {a} km, đoàn xe đã đi được {b} km. Hỏi đoàn xe còn phải đi bao nhiêu ki-lô-mét nữa?", "km", -1),
            ("Tấm vải dài {a} m, cô thợ may đã dùng {b} m. Hỏi tấm vải còn lại bao nhiêu mét?", "m", -1)]
    t, u_, sg = ch(rows)
    a, b = ri(100, 600), ri(20, 300)
    r = a + sg * b
    if not 0 < r <= 1000:
        return None
    return mcq(t.format(A=A, a=a, b=b), "%s %s" % (num(r), u_), ["%s %s" % (num(x), u_) for x in (a - sg * b, r + 10, r - 100) if x > 0],
               "%d %s %d = %d (%s)." % (a, "+" if sg > 0 else "−", b, r, u_))


def u14():
    return U("met-ki-lo-met", "H",
             "Nhận biết đơn vị đo độ dài đề-xi-mét, mét, ki-lô-mét; quan hệ giữa các đơn vị; chọn đơn vị phù hợp; tính với số đo độ dài.",
             "Đề-xi-mét, mét, ki-lô-mét", "Mét, ki-lô-mét",
             "Phiếu bài tập Toán lớp 2: đề-xi-mét, mét, ki-lô-mét, đổi đơn vị đo độ dài, chọn đơn vị phù hợp, bài toán. 100 câu có đáp án.",
             "1 m = 10 dm = 100 cm; 1 km = 1000 m", "Đo vật nhỏ dùng cm, đo phòng dùng m, đo đường đi dùng km.",
             ["1 dm = 10 cm. 1 m = 10 dm = 100 cm. 1 km = 1000 m.",
              "Chọn đơn vị theo độ dài: cái bút đo bằng cm, sân trường đo bằng m, đường giữa hai tỉnh đo bằng km.",
              "Cộng, trừ số đo cùng đơn vị rồi viết đơn vị sau kết quả."],
             [("3 m = ? cm", ["1 m = 100 cm.", "3 × 100 = 300."], "300 cm."),
              ("Đường đi từ nhà đến chợ dài 350 m, từ chợ đến trường 400 m.", ["350 + 400 = 750."], "750 m.")],
             [("3 m = 30 cm", "1 m = 100 cm nên 3 m = 300 cm."),
              ("Đo quãng đường giữa hai tỉnh bằng mét", "Quãng đường dài nên dùng ki-lô-mét.")],
             [("1 bước chân dài bao nhiêu?", "Bước chân của học sinh lớp 2 dài khoảng 4 đến 5 dm."),
              ("1 km dài cỡ nào?", "Khoảng đường đi bộ chừng 12 đến 15 phút.")],
             [("Chọn đơn vị đo", [(named(m_chon_dv, "chon_dv"), 10), (named(m_doi_dv, "doi_dv"), 10)]),
              ("Đổi đơn vị", [(named(m_doi_dv, "doi_dv"), 14), (named(m_chon_dv, "chon_dv"), 6)]),
              ("Tính với m, km", [(named(m_m_tinh, "m_tinh"), 20)]),
              ("Luyện tập", [(named(m_m_tinh, "m_tinh"), 20)]),
              ("Bài toán", [(named(m_bai_km, "bai_km"), 20)])])


# ------------------------------------------------------------ 15. Cộng, trừ trong phạm vi 1000
def m_cot3(op, carry):
    def mk():
        if op == "+":
            a, b = ri(100, 899), ri(10, 899)
            if a + b > 999 or carries(a, b) != carry:
                return None
            r = a + b
        else:
            a, b = ri(200, 999), ri(10, 899)
            if b >= a or borrows(a, b) != carry:
                return None
            r = a - b
        w = [r + 100, r - 100 if r > 100 else r + 200, r + 10, r - 10 if r > 10 else r + 20]
        if carry:
            w.insert(0, r - 10 if op == "+" else r + 10)
        f = dat_tinh([str(a), str(b)], op)
        return mcq("Đặt tính rồi tính: %d %s %d%s" % (a, "+" if op == "+" else "−", b, f), num(r), [num(x) for x in w if x >= 0],
                   "Tính từ phải sang trái: đơn vị, chục, rồi trăm%s. Kết quả %d." % (" (nhớ 1 khi cần)" if carry else "", r))
    return named(mk, "cot3")


def m_tron_tram_tinh():
    a, b = ri(1, 9), ri(1, 9)
    if ri(0, 1):
        if a + b > 10:
            return None
        return mcq("Tính nhẩm: %d + %d = ?" % (100 * a, 100 * b), num(100 * (a + b)), [num(10 * (a + b)), num(a + b), num(100 * (a + b) + 100)],
                   "%d trăm + %d trăm = %d trăm." % (a, b, a + b))
    if a <= b:
        return None
    return mcq("Tính nhẩm: %d − %d = ?" % (100 * a, 100 * b), num(100 * (a - b)), [num(10 * (a - b)), num(a - b), num(100 * (a + b)) if a + b <= 10 else num(100 * (a - b) + 100)],
               "%d trăm − %d trăm = %d trăm." % (a, b, a - b))


def u15():
    return U("phep-cong-phep-tru-trong-pham-vi-1000", "S",
             "Thực hiện phép cộng, phép trừ (không nhớ và có nhớ) trong phạm vi 1000; tính nhẩm số tròn trăm; giải bài toán.",
             "Phép cộng, phép trừ trong phạm vi 1000", "Cộng, trừ trong phạm vi 1000",
             "Phiếu bài tập Toán lớp 2: cộng trừ số có ba chữ số, không nhớ và có nhớ, tính nhẩm số tròn trăm, bài toán. 100 câu có đáp án.",
             "Viết thẳng cột, tính từ phải sang trái", "456 + 237: 6 + 7 = 13, viết 3 nhớ 1… Kết quả 693.",
             ["Đặt tính: hàng trăm thẳng hàng trăm, chục thẳng chục, đơn vị thẳng đơn vị.",
              "Tính từ hàng đơn vị. Cộng được 10 trở lên thì nhớ 1 sang hàng bên trái.",
              "Trừ không được thì mượn 1 ở hàng bên trái và nhớ trừ thêm 1."],
             [("346 + 128 = ?", ["6 + 8 = 14, viết 4 nhớ 1.", "4 + 2 + 1 = 7.", "3 + 1 = 4."], "474."),
              ("725 − 318 = ?", ["15 − 8 = 7, nhớ 1.", "1 + 1 = 2; 2 − 2 = 0.", "7 − 3 = 4."], "407.")],
             [("Đặt số có hai chữ số lệch sang trái", "Luôn thẳng hàng đơn vị ở bên phải."),
              ("Quên số nhớ", "Mỗi lần nhớ 1, nhớ cộng (hoặc trừ) thêm ở hàng tiếp theo.")],
             [("Ở lớp 2 có học cộng có nhớ số có ba chữ số không?", "Có, trong phạm vi 1000, có nhớ không quá một lần."),
              ("Tính nhẩm 500 + 300 thế nào?", "5 trăm + 3 trăm = 8 trăm = 800.")],
             [("Tính nhẩm số tròn trăm", [(named(m_tron_tram_tinh, "tron_tram_tinh"), 20)]),
              ("Cộng, trừ không nhớ", [(m_cot3("+", False), 10), (m_cot3("-", False), 10)]),
              ("Phép cộng có nhớ", [(m_cot3("+", True), 20)]),
              ("Phép trừ có nhớ", [(m_cot3("-", True), 20)]),
              ("Bài toán", [(word_add(100, 500, 999), 10), (word_sub(200, 999), 10)])])


# ------------------------------------------------------------ 16. Biểu đồ tranh, khả năng xảy ra
def bieu_do_tranh(data, kind):
    """data = [(tên, số)]"""
    lw = 110
    W = lw + max(n for _, n in data) * 30 + 20
    s = []
    for i, (nm, n) in enumerate(data):
        y = 14 + i * 36
        s.append(text(10, y + 20, nm, 14, anchor="start", weight=600))
        s.append(line(lw - 6, y - 2, lw - 6, y + 32, INK, 1))
        for j in range(n):
            s.append(P.obj(kind, lw + 14 + j * 30, y + 15, 12))
    return pic(svg_wrap(W, 14 + len(data) * 36 + 6, "".join(s), "biểu đồ tranh"), "biểu đồ tranh", lg=True)


def m_bieu_do():
    kd = ch(["apple", "flower", "star", "fish", "ball"])
    names = R_sample(["Lan", "Minh", "Hoa", "Nam", "Tú", "Mai", "Hùng"], 4)
    vs = R_sample(range(1, 9), 4)
    data = list(zip(names, vs))
    f = bieu_do_tranh(data, kd)
    k = ri(0, 3)
    if k == 0:
        i = ri(0, 3)
        return mcq("Biểu đồ cho biết số %s mỗi bạn có. %s có mấy %s?%s" % (VAT[kd][1], names[i], v(kd), f), num(vs[i]),
                   [num(x) for x in vs if x != vs[i]], "Đếm hình ở hàng của %s: %d." % (names[i], vs[i]))
    if k == 1:
        t = max(vs) if ri(0, 1) else min(vs)
        word = "nhiều" if t == max(vs) else "ít"
        return mcq("Biểu đồ cho biết số %s mỗi bạn có. Bạn nào có %s %s nhất?%s" % (VAT[kd][1], word, VAT[kd][1], f), names[vs.index(t)],
                   [x for x in names if x != names[vs.index(t)]], "Hàng có %s hình nhất là của %s." % (word, names[vs.index(t)]))
    if k == 2:
        i, j = R_sample(range(4), 2)
        if vs[i] <= vs[j]:
            i, j = j, i
        return mcq("Biểu đồ cho biết số %s mỗi bạn có. %s có nhiều hơn %s mấy %s?%s" % (VAT[kd][1], names[i], names[j], v(kd), f), num(vs[i] - vs[j]),
                   [num(x) for x in (vs[i] + vs[j], vs[i], vs[i] - vs[j] + 1)], "%d − %d = %d." % (vs[i], vs[j], vs[i] - vs[j]))
    return mcq("Biểu đồ cho biết số %s mỗi bạn có. Cả bốn bạn có tất cả bao nhiêu %s?%s" % (VAT[kd][1], v(kd), f), num(sum(vs)),
               [num(sum(vs) + x) for x in (1, -1, 2)], "%s = %d." % (" + ".join(map(str, vs)), sum(vs)))


KNXR = [("Trong hộp chỉ có bi đỏ. Lấy ra 1 viên bi, viên bi đó là màu đỏ.", "Chắc chắn"),
        ("Trong hộp chỉ có bi đỏ. Lấy ra 1 viên bi, viên bi đó là màu xanh.", "Không thể"),
        ("Trong hộp có bi đỏ và bi xanh. Lấy ra 1 viên bi, viên bi đó là màu xanh.", "Có thể"),
        ("Tung một đồng xu, đồng xu xuất hiện mặt sấp.", "Có thể"),
        ("Gieo một con xúc xắc, xuất hiện mặt 7 chấm.", "Không thể"),
        ("Gieo một con xúc xắc, xuất hiện mặt có số chấm nhỏ hơn 7.", "Chắc chắn"),
        ("Ngày mai mặt trời mọc ở hướng đông.", "Chắc chắn"),
        ("Sau thứ Ba là thứ Năm.", "Không thể"),
        ("Hôm nay em được bạn tặng quà.", "Có thể"),
        ("Một tuần có 8 ngày.", "Không thể"),
        ("Rút một thẻ từ các thẻ số 1, 2, 3, được thẻ số 2.", "Có thể"),
        ("Rút một thẻ từ các thẻ số 1, 2, 3, được thẻ có số nhỏ hơn 4.", "Chắc chắn"),
        ("Rút một thẻ từ các thẻ số 1, 2, 3, được thẻ số 5.", "Không thể"),
        ("Gieo một con xúc xắc, xuất hiện mặt 6 chấm.", "Có thể"),
        ("Trong túi có 5 quả cam. Lấy ra 1 quả, đó là quả cam.", "Chắc chắn"),
        ("Trong túi có 5 quả cam. Lấy ra 1 quả, đó là quả táo.", "Không thể"),
        ("Chiều nay trời mưa.", "Có thể"),
        ("Bạn Nam cao hơn chính bạn Nam.", "Không thể"),
        ("Sau tháng 5 là tháng 6.", "Chắc chắn"),
        ("Quay một vòng quay có ô đỏ và ô vàng, kim dừng ở ô vàng.", "Có thể"),
        ("Quay một vòng quay chỉ có ô đỏ, kim dừng ở ô đỏ.", "Chắc chắn"),
        ("Quay một vòng quay chỉ có ô đỏ, kim dừng ở ô xanh.", "Không thể"),
        ("Tung đồng xu, đồng xu rơi xuống đất xuất hiện cả hai mặt cùng lúc.", "Không thể"),
        ("Lớp em có bạn sinh nhật vào tháng 3.", "Có thể")]


def m_knxr():
    it = iter(R_sample(KNXR, len(KNXR)))

    def mk():
        try:
            s, a = next(it)
        except StopIteration:
            return None
        return mcq("Sự kiện sau là chắc chắn, có thể hay không thể xảy ra? «%s»" % s, a,
                   [x for x in ("Chắc chắn", "Có thể", "Không thể") if x != a] + ["Luôn luôn sai"],
                   {"Chắc chắn": "Sự kiện này luôn xảy ra.", "Có thể": "Sự kiện này lúc xảy ra, lúc không.", "Không thể": "Sự kiện này không bao giờ xảy ra."}[a])
    return mk


def m_kiem_dem():
    """bảng kiểm đếm"""
    names = R_sample(["Táo", "Cam", "Xoài", "Chuối", "Nho"], 3)
    vs = R_sample(range(3, 12), 3)
    import vn_common as C
    rows = "".join("<tr><td>%s</td><td>%s</td></tr>" % (n, "|" * v_) for n, v_ in zip(names, vs))
    tb = "<table class='sn-table' style='width:auto'><thead><tr><th>Loại quả</th><th>Kiểm đếm</th></tr></thead><tbody>%s</tbody></table>" % rows
    i = ri(0, 2)
    return mcq("Lớp em chọn loại quả yêu thích (mỗi vạch là một bạn).%s Có bao nhiêu bạn chọn %s?" % (tb, names[i].lower()), num(vs[i]),
               [num(x) for x in vs if x != vs[i]] + [num(vs[i] + 1)], "Đếm các vạch ở hàng %s: %d." % (names[i].lower(), vs[i]))


def u16():
    return U("bieu-do-tranh-va-kha-nang-xay-ra", "T",
             "Thu thập, phân loại, kiểm đếm số liệu; đọc biểu đồ tranh; nhận biết khả năng xảy ra của sự kiện: chắc chắn, có thể, không thể.",
             "Biểu đồ tranh. Chắc chắn, có thể, không thể", "Biểu đồ tranh, khả năng xảy ra",
             "Phiếu bài tập Toán lớp 2: kiểm đếm số liệu, đọc biểu đồ tranh, sự kiện chắc chắn, có thể, không thể xảy ra. 100 câu có đáp án.",
             "Mỗi hình trên biểu đồ là một đối tượng", "Chắc chắn: luôn xảy ra. Có thể: lúc có lúc không. Không thể: không bao giờ.",
             ["Kiểm đếm: mỗi lần đếm được một bạn, vạch một vạch.",
              "Biểu đồ tranh: đếm số hình ở mỗi hàng để biết số lượng.",
              "Chắc chắn xảy ra, có thể xảy ra, không thể xảy ra: nghĩ xem sự việc có luôn đúng không."],
             [("Hộp chỉ có bi xanh, lấy ra 1 viên bi đỏ.", ["Trong hộp không có bi đỏ."], "Không thể."),
              ("Lan có 5 hình, Nam có 3 hình. Lan hơn Nam mấy?", ["5 − 3 = 2."], "2.")],
             [("Cho rằng «có thể» và «chắc chắn» giống nhau", "Chắc chắn là lúc nào cũng xảy ra; có thể là lúc xảy ra, lúc không."),
              ("Đếm sót hình trên biểu đồ", "Đếm theo từng hàng, chỉ tay vào từng hình.")],
             [("Biểu đồ tranh dùng để làm gì?", "Để so sánh số lượng nhanh bằng mắt: hàng nào nhiều hình hơn là nhiều hơn."),
              ("Vì sao tung đồng xu chỉ là «có thể» ra mặt sấp?", "Vì đồng xu cũng có thể ra mặt ngửa, ta không biết trước.")],
             [("Đọc biểu đồ tranh", [(named(m_bieu_do, "bieu_do"), 20)]),
              ("Kiểm đếm", [(named(m_kiem_dem, "kiem_dem"), 20)]),
              ("Chắc chắn, có thể, không thể", [(named(m_knxr(), "knxr"), 20)]),
              ("So sánh trên biểu đồ", [(named(m_bieu_do, "bieu_do"), 20)]),
              ("Luyện tập chung", [(named(m_bieu_do, "bieu_do"), 10), (named(m_kiem_dem, "kiem_dem"), 10)])])


# ------------------------------------------------------------ 17. Tiền Việt Nam
TO = [100, 200, 500, 1000]


def m_dem_tien():
    k = ri(2, 4)
    notes = sorted([ch(TO) for _ in range(k)], reverse=True)
    s = sum(notes)
    if s > 2000:
        return None
    return mcq("Có tất cả bao nhiêu tiền?%s" % tien_svg(notes), dong(s), [dong(x) for x in (s + 100, s - 100 if s > 100 else s + 200, s + notes[-1] if len(notes) > 2 else s + 500, len(notes) * 100)],
               "%s = %s." % (" + ".join(map(str, notes)), dong(s)))


def m_doi_tien():
    big, small = ch([(1000, 500), (1000, 200), (1000, 100), (500, 100), (200, 100), (500, 500)])
    if big == small:
        return None
    return mcq("Tờ %s đổi được mấy tờ %s?" % (dong(big), dong(small)), "%d tờ" % (big // small),
               ["%d tờ" % x for x in (big // small + 1, big // small - 1 if big // small > 2 else big // small + 2, big // 100 + 1) if x != big // small],
               "%d : %d = %d." % (big, small, big // small))


def m_mua():
    A = name()
    items = [("quyển vở", 400, 900), ("cái bút chì", 200, 600), ("cái tẩy", 100, 500), ("gói kẹo", 300, 800), ("cái thước", 200, 700)]
    t, lo, hi = ch(items)
    p = ri(lo // 100, hi // 100) * 100
    if ri(0, 1):
        give = ch([x for x in (500, 1000) if x > p])
        return mcq("%s mua một %s giá %s và đưa cô bán hàng tờ %s. Hỏi cô trả lại %s bao nhiêu tiền?" % (A, t, dong(p), dong(give), A),
                   dong(give - p), [dong(x) for x in (give + p, give - p + 100, p) if x > 0], "%d − %d = %d (đồng)." % (give, p, give - p))
    t2, lo2, hi2 = ch(items)
    if t2 == t:
        return None
    p2 = ri(lo2 // 100, hi2 // 100) * 100
    return mcq("%s mua một %s giá %s và một %s giá %s. Hỏi %s phải trả tất cả bao nhiêu tiền?" % (A, t, dong(p), t2, dong(p2), A),
               dong(p + p2), [dong(x) for x in (abs(p - p2), p + p2 + 100, p + p2 - 100) if x > 0], "%d + %d = %d (đồng)." % (p, p2, p + p2))


def u17():
    return U("tien-viet-nam", "H",
             "Nhận biết tiền Việt Nam (tờ 100 đồng, 200 đồng, 500 đồng, 1000 đồng); đổi tiền; cộng, trừ với đơn vị đồng trong tình huống mua bán.",
             "Tiền Việt Nam", "Tiền Việt Nam",
             "Phiếu bài tập Toán lớp 2: nhận biết tiền Việt Nam, đếm tiền, đổi tiền, mua bán và trả lại tiền thừa. 100 câu có hình và đáp án.",
             "Cộng giá trị các tờ tiền để biết số tiền", "Tờ 1000 đồng đổi được 2 tờ 500 đồng hoặc 10 tờ 100 đồng.",
             ["Đọc số in trên tờ tiền để biết giá trị.",
              "Muốn biết có bao nhiêu tiền, cộng giá trị các tờ tiền.",
              "Tiền trả lại = tiền đưa − giá tiền món hàng."],
             [("Có 1 tờ 500 đồng và 2 tờ 200 đồng.", ["500 + 200 + 200 = 900."], "900 đồng."),
              ("Mua bút giá 600 đồng, đưa 1000 đồng.", ["1000 − 600 = 400."], "Được trả lại 400 đồng.")],
             [("Đếm số tờ tiền thay vì giá trị", "3 tờ tiền chưa chắc là 300 đồng; phải cộng giá trị từng tờ."),
              ("Tiền trả lại = giá + tiền đưa", "Phải lấy tiền đưa trừ giá tiền.")],
             [("Tiền Việt Nam có những mệnh giá nào?", "Hiện nay có các tờ từ 100 đồng đến 500 000 đồng. Ở lớp 2 em làm quen với các tờ đến 1000 đồng."),
              ("Làm sao giúp bé biết dùng tiền?", "Cho bé chơi bán hàng với tiền giấy in ra, tập trả tiền và tính tiền thừa.")],
             [("Đếm tiền", [(named(m_dem_tien, "dem_tien"), 20)]),
              ("Đổi tiền", [(named(m_doi_tien, "doi_tien"), 4), (named(m_dem_tien, "dem_tien"), 16)]),
              ("Mua bán", [(named(m_mua, "mua"), 20)]),
              ("Tính với đồng", [(named(m_mua, "mua"), 20)]),
              ("Luyện tập chung", [(named(m_mua, "mua"), 10), (named(m_dem_tien, "dem_tien"), 10)])])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16, u17]
