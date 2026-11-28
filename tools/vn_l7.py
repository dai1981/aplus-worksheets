# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 7（SGK Toán 7 Kết nối tri thức với cuộc sống の順）。
Số hữu tỉ, số thực, góc và đường thẳng song song, tam giác bằng nhau, tam giác cân, biểu đồ, tỉ lệ thức,
đại lượng tỉ lệ, biểu thức đại số, đa thức một biến, biến cố và xác suất, quan hệ trong tam giác, hình khối.
"""
import math
from fractions import Fraction as Fr
import tr_g
import de_common as _D
import vn_common as _C
_D.num = _C.num   # tr_g（tr_common）が書きかえるので戻す
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, sn, par, fq, dz, pw, sup, poly,
                   rt, surd, R_sample, MINUS, dong, deg)
from vn_l5 import quat


def rq(lo=-9, hi=9, dmax=9):
    b = ri(1, dmax)
    a = ri(lo, hi)
    f = Fr(a, b)
    return f if f != 0 else None


def show(f):
    """有理数を分数か小数で"""
    f = Fr(f)
    if f.denominator in (1, 2, 4, 5, 10) and ri(0, 2) == 0:
        return dz(f)
    return fq(f)


# ------------------------------------------------------------ 1. Số hữu tỉ
def m_shs():
    k = ri(0, 3)
    if k == 0:
        f, g = rq(), rq()
        if f is None or g is None or f == g:
            return None
        sf, sg_ = show(f), show(g)
        s = "&lt;" if f < g else "&gt;"
        return M("So sánh hai số hữu tỉ: %s … %s" % (sf, sg_), s, ["&gt;" if s == "&lt;" else "&lt;", "=", "≥" if s == "&lt;" else "≤"],
                 "Viết hai số dưới dạng phân số cùng mẫu dương rồi so sánh tử số.")
    if k == 1:
        xs = []
        while len(xs) < 4:
            f = rq(-12, 12, 6)
            if f is not None and f not in xs:
                xs.append(f)
        up = ri(0, 1)
        r = sorted(xs) if up else sorted(xs, reverse=True)
        J = lambda ys: "; ".join(fq(y) for y in ys)
        return M("Sắp xếp các số hữu tỉ %s theo thứ tự %s." % (J(xs), "tăng dần" if up else "giảm dần"), J(r),
                 [J(r[::-1]), J([r[1], r[0], r[2], r[3]]), J([r[0], r[2], r[1], r[3]])], "Quy đồng mẫu rồi so sánh: %s." % J(r))
    if k == 2:
        f = rq()
        if f is None:
            return None
        return M("Số đối của số hữu tỉ %s là" % fq(f), fq(-f), [fq(f), fq(1 / f) if f != -1 / f else fq(f + 1), fq(-1 / f) if -1 / f != -f else fq(f - 1)],
                 "Số đối của a là −a.")
    rows = [("−5", "ℤ và ℚ nhưng không thuộc ℕ"), ("7", "ℕ, ℤ và ℚ"), ("0,25", "ℚ nhưng không thuộc ℤ"), ("−2/3", "ℚ nhưng không thuộc ℤ"), ("0", "ℕ, ℤ và ℚ"), ("−12", "ℤ và ℚ nhưng không thuộc ℕ"), ("3,5", "ℚ nhưng không thuộc ℤ"), ("15", "ℕ, ℤ và ℚ")]
    x, a = ch(rows)
    return M("Số %s thuộc những tập hợp số nào?" % x.replace("−2/3", fq(Fr(-2, 3))), "Thuộc " + a, ["Thuộc " + b for b in ("ℕ, ℤ và ℚ", "ℤ và ℚ nhưng không thuộc ℕ", "ℚ nhưng không thuộc ℤ") if b != a] + ["Chỉ thuộc ℕ"],
             "ℕ ⊂ ℤ ⊂ ℚ. Số %s thuộc %s." % (x.replace("−2/3", fq(Fr(-2, 3))), a))


def m_tinh_q():
    f, g = rq(-9, 9, 8), rq(-9, 9, 8)
    if f is None or g is None:
        return None
    op = ch("+−·:")
    v = {"+": f + g, "−": f - g, "·": f * g, ":": f / g}[op]
    w = {"+": [f - g, -v, Fr(f.numerator + g.numerator, f.denominator + g.denominator)], "−": [f + g, -v, g - f + 1],
         "·": [f / g, -v, f + g], ":": [f * g, 1 / v, -v]}[op]
    return M("Tính: %s %s %s" % (show(f), op, par(show(g))), fq(v), [fq(x) for x in w if x != v],
             "Đưa về phân số rồi tính; nhớ quy tắc dấu. Kết quả %s." % fq(v))


def m_luy_q():
    k = ri(0, 3)
    a, b = ri(-5, 5), ri(2, 5)
    if a == 0 or math.gcd(abs(a), b) != 1:
        return None
    x = Fr(a, b)
    n = ri(2, 3)
    if k == 0:
        return M("Tính: %s" % pw_q(x, n), fq(x ** n), [fq(-(x ** n)), fq(x * n), fq(Fr(a ** n, b))], "(a/b)ⁿ = aⁿ/bⁿ. Kết quả %s." % fq(x ** n))
    m, p = ri(2, 6), ri(2, 6)
    if k == 1:
        return M("Viết dưới dạng lũy thừa: %s · %s" % (pw_q(x, m), pw_q(x, p)), pw_q(x, m + p), [pw_q(x, m * p), pw_q(x * x, m + p), pw_q(x, m + p + 1)], "Cùng cơ số: cộng số mũ.")
    if k == 2:
        return M("Viết dưới dạng lũy thừa: (%s)%s" % (pw_q(x, m), sup(p)), pw_q(x, m * p), [pw_q(x, m + p), pw_q(x, m ** p) if m ** p != m * p else pw_q(x, m * p + 1), pw_q(x, m * p - 1)], "Lũy thừa của lũy thừa: nhân các số mũ.")
    c = Fr(ri(-9, 9), ri(1, 6))
    d = Fr(ri(-9, 9), ri(1, 6))
    if c == 0 or d == c:
        return None
    xx = d - c
    return M("Tìm x, biết x + %s = %s" % (par(fq(c)), fq(d)), fq(xx), [fq(d + c), fq(-xx), fq(c - d) if c - d != -xx else fq(xx + 1)],
             "Chuyển vế đổi dấu: x = %s − %s = %s." % (fq(d), par(fq(c)), fq(xx)))


def pw_q(x, n):
    x = Fr(x)
    s = fq(x)
    if x.denominator != 1 or x < 0:
        s = "(" + s + ")"
    return s + sup(n)


def u1():
    return U("so-huu-ti", "S",
             "Nhận biết số hữu tỉ, tập hợp ℚ; biểu diễn số hữu tỉ trên trục số; số đối; so sánh hai số hữu tỉ; thứ tự trong tập hợp số hữu tỉ.",
             "Tập hợp các số hữu tỉ", "Số hữu tỉ",
             "Phiếu bài tập Toán 7: số hữu tỉ, tập hợp ℚ, số đối, so sánh và sắp xếp số hữu tỉ, quan hệ ℕ, ℤ, ℚ. 100 câu có đáp án.",
             "Số hữu tỉ viết được dưới dạng a/b (b ≠ 0)", "ℕ ⊂ ℤ ⊂ ℚ.",
             ["Số hữu tỉ là số viết được dưới dạng phân số a/b với a, b ∈ ℤ, b ≠ 0.",
              "So sánh: viết hai số về phân số có cùng mẫu dương rồi so sánh tử.",
              "Số hữu tỉ âm nhỏ hơn 0, số hữu tỉ dương lớn hơn 0."],
             [("So sánh −0,75 và −2/3.", ["−0,75 = −9/12; −2/3 = −8/12.", "−9 &lt; −8."], "−0,75 &lt; −2/3."),
              ("Số 0,5 thuộc tập hợp nào?", ["0,5 = 1/2."], "ℚ, không thuộc ℤ.")],
             [("Cho số thập phân không phải số hữu tỉ", "0,25 = 1/4 là số hữu tỉ."),
              ("So sánh số âm theo phần số", "−3/4 &lt; −1/2 dù 3/4 &gt; 1/2.")],
             [("Số nguyên có phải số hữu tỉ không?", "Có, vì a = a/1."),
              ("Giữa hai số hữu tỉ có số hữu tỉ khác không?", "Luôn có, ví dụ trung bình cộng của hai số đó.")],
             [S("So sánh số hữu tỉ", (mkn(m_shs, "shs"), 20)),
              S("Sắp xếp, số đối", (mkn(m_shs, "shs"), 20)),
              S("Luyện tập", (mkn(m_shs, "shs"), 20)),
              S("Cộng, trừ số hữu tỉ", (mkn(m_tinh_q, "tinh_q"), 20)),
              S("Luyện tập chung", (mkn(m_shs, "shs"), 10), (mkn(m_tinh_q, "tinh_q"), 10))])


def u2():
    return U("phep-tinh-voi-so-huu-ti", "S",
             "Thực hiện các phép tính cộng, trừ, nhân, chia trong tập hợp số hữu tỉ; lũy thừa với số mũ tự nhiên của một số hữu tỉ; quy tắc dấu ngoặc và quy tắc chuyển vế.",
             "Phép tính và lũy thừa của số hữu tỉ", "Phép tính với số hữu tỉ",
             "Phiếu bài tập Toán 7: cộng, trừ, nhân, chia số hữu tỉ, lũy thừa của số hữu tỉ, quy tắc chuyển vế, tìm x. 100 câu có đáp án.",
             "xᵐ · xⁿ = xᵐ⁺ⁿ; (xᵐ)ⁿ = xᵐⁿ", "Chuyển vế một số hạng thì đổi dấu số hạng đó.",
             ["Đưa các số về dạng phân số (hoặc cùng dạng số thập phân) rồi tính.",
              "(a/b)ⁿ = aⁿ/bⁿ; xᵐ · xⁿ = xᵐ⁺ⁿ; xᵐ : xⁿ = xᵐ⁻ⁿ; (xᵐ)ⁿ = xᵐ·ⁿ.",
              "Quy tắc chuyển vế: x + a = b ⇒ x = b − a."],
             [("(−2/3)²", ["(−2)²/3² = 4/9."], "4/9."),
              ("x + 1/2 = −1/3", ["x = −1/3 − 1/2 = −5/6."], "−5/6.")],
             [("(−2/3)² = −4/9", "Lũy thừa bậc chẵn của số âm là số dương: 4/9."),
              ("Chuyển vế mà không đổi dấu", "x + 1/2 = −1/3 ⇒ x = −1/3 − 1/2.")],
             [("Lũy thừa bậc lẻ của số âm có dấu gì?", "Dấu âm, ví dụ (−1/2)³ = −1/8."),
              ("Có thể tính với số thập phân không?", "Có, nhưng thường đổi ra phân số sẽ chính xác hơn.")],
             [S("Cộng, trừ, nhân, chia", (mkn(m_tinh_q, "tinh_q"), 20)),
              S("Lũy thừa của số hữu tỉ", (mkn(m_luy_q, "luy_q"), 20)),
              S("Luyện tập", (mkn(m_tinh_q, "tinh_q"), 10), (mkn(m_luy_q, "luy_q"), 10)),
              S("Tìm x", (mkn(m_luy_q, "luy_q"), 20)),
              S("Luyện tập chung", (mkn(m_tinh_q, "tinh_q"), 10), (mkn(m_luy_q, "luy_q"), 10))])


# ------------------------------------------------------------ 3. Số thực
def m_can():
    k = ri(0, 3)
    if k == 0:
        a = ri(2, 30)
        return M("Tính √%s" % num(a * a), num(a), [num(a * a // 2) if a % 2 == 0 else num(a + 1), num(2 * a), num(a - 1)], "Vì %d² = %s và %d &gt; 0 nên √%s = %d." % (a, num(a * a), a, num(a * a), a))
    if k == 1:
        good = ch([2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15, 17, 18, 19, 20])
        bad = R_sample([1, 4, 9, 16, 25, 36, 49, 64, 81, 100], 2)
        f = Fr(ri(1, 9), ri(2, 9))
        allx = R_sample(["√%d" % good, "√%d" % bad[0], "√%d" % bad[1], fq(f)], 4)
        return M("Trong các số %s, số nào là số vô tỉ?" % ", ".join(allx), "√%d" % good, ["√%d" % bad[0], "√%d" % bad[1], fq(f)],
                 "%d không phải là bình phương của số tự nhiên nên √%d là số vô tỉ." % (good, good))
    if k == 2:
        x = Fr(ri(-99, 99), ch([1, 10, 4]))
        if x == 0:
            return None
        return M("Tính |%s|" % show_d(x), show_d(abs(x)), [show_d(-abs(x)), show_d(abs(x) + 1), "0"], "Giá trị tuyệt đối của một số luôn không âm: |%s| = %s." % (show_d(x), show_d(abs(x))))
    b = ch([3, 9, 11, 6, 7])
    a = ri(1, b - 1)
    if math.gcd(a, b) != 1:
        return None
    s = periodic(a, b)
    return M("Viết %s dưới dạng số thập phân." % fq(Fr(a, b)), s, [periodic(a + 1, b) if a + 1 < b else periodic(a - 1, b), dz(Fr(a * 10 // b, 10)) if a * 10 // b else "0,1", periodic(a, b + 1) if b + 1 not in (2, 4, 5, 8, 10) else "0,5"],
             "Chia %d cho %d được số thập phân vô hạn tuần hoàn %s." % (a, b, s))


def show_d(x):
    try:
        return dz(x)
    except ValueError:
        return fq(x)


def periodic(a, b):
    """a/b（0 < a < b）→ 0,(3) / 0,1(6)"""
    if math.gcd(a, b) > 1:
        g = math.gcd(a, b)
        a, b = a // g, b // g
    digits, seen, r = "", {}, a
    while r and r not in seen:
        seen[r] = len(digits)
        r *= 10
        digits += str(r // b)
        r %= b
    if not r:
        return "0," + digits
    i = seen[r]
    return "0," + digits[:i] + "(" + digits[i:] + ")"


def m_lam_tron7():
    n = ch([x for x in range(2, 80) if int(math.isqrt(x)) ** 2 != x])
    v = math.sqrt(n)
    p = ch([1, 2])
    f = lambda y, q=p: (("%." + str(q) + "f") % y).replace(".", ",")
    good = f(round(v, p))
    w = [f(math.floor(v * 10 ** p) / 10 ** p), f(math.ceil(v * 10 ** p) / 10 ** p), f(round(v, p + 1), p + 1), f(round(v), 0) if round(v) != v else None]
    return M("Biết √%d = %s… Làm tròn √%d đến %s." % (n, ("%.6f" % v).replace(".", ","), n, "hàng phần mười" if p == 1 else "hàng phần trăm"), good, w,
             "Xét chữ số ngay sau hàng làm tròn: ≥ 5 thì làm tròn lên. Kết quả %s." % good)


def u3():
    return U("so-thuc-can-bac-hai", "S",
             "Nhận biết số thập phân hữu hạn, vô hạn tuần hoàn; số vô tỉ, số thực; căn bậc hai số học; giá trị tuyệt đối của một số thực; làm tròn số căn cứ vào độ chính xác.",
             "Số vô tỉ. Căn bậc hai số học. Số thực", "Số thực, căn bậc hai",
             "Phiếu bài tập Toán 7: số thập phân vô hạn tuần hoàn, số vô tỉ, căn bậc hai số học, giá trị tuyệt đối, làm tròn số. 100 câu có đáp án.",
             "√a là số không âm có bình phương bằng a", "Số thực gồm số hữu tỉ và số vô tỉ.",
             ["Phân số tối giản có mẫu chỉ có ước nguyên tố 2 và 5 viết được thành số thập phân hữu hạn; còn lại là vô hạn tuần hoàn.",
              "Căn bậc hai số học của a (a ≥ 0) là số x ≥ 0 sao cho x² = a.",
              "|x| = x nếu x ≥ 0; |x| = −x nếu x &lt; 0."],
             [("√49", ["7² = 49, 7 ≥ 0."], "7."),
              ("1/3 dưới dạng số thập phân", ["1 : 3 = 0,333…"], "0,(3).")],
             [("√49 = ±7", "Căn bậc hai số học chỉ lấy giá trị không âm: 7."),
              ("|−5| = −5", "Giá trị tuyệt đối không âm: 5.")],
             [("√2 có phải số hữu tỉ không?", "Không, √2 là số vô tỉ (số thập phân vô hạn không tuần hoàn)."),
              ("0,(3) nghĩa là gì?", "Chữ số 3 lặp lại mãi: 0,333…")],
             [S("Căn bậc hai số học", (mkn(m_can, "can"), 20)),
              S("Số vô tỉ, giá trị tuyệt đối", (mkn(m_can, "can"), 20)),
              S("Làm tròn số", (mkn(m_lam_tron7, "lam_tron7"), 20)),
              S("Luyện tập", (mkn(m_can, "can"), 20)),
              S("Luyện tập chung", (mkn(m_can, "can"), 12), (mkn(m_lam_tron7, "lam_tron7"), 8))])


# ------------------------------------------------------------ 4. Góc và đường thẳng song song
def m_goc_dac_biet():
    a = ri(20, 160)
    k = ri(0, 2)
    if k == 0:
        return M("Hai góc kề bù, một góc bằng %d°. Góc còn lại bằng" % a, deg(180 - a), [deg(90 - a) if a < 90 else deg(a - 90), deg(a), deg(360 - a)], "Hai góc kề bù có tổng 180°: 180° − %d° = %d°." % (a, 180 - a))
    if k == 1:
        return M("Hai đường thẳng cắt nhau tạo thành bốn góc, trong đó một góc bằng %d°. Góc đối đỉnh với nó bằng" % a, deg(a), [deg(180 - a), deg(90), deg(2 * a) if 2 * a < 180 else deg(a // 2)],
                 "Hai góc đối đỉnh thì bằng nhau: %d°." % a)
    a = ri(10, 89) * 2
    return M("Tia Ot là tia phân giác của góc xOy, góc xOy = %d°. Góc xOt bằng" % a, deg(a // 2), [deg(a), deg(180 - a), deg(a // 4) if a % 4 == 0 else deg(a // 2 + 10)],
             "Tia phân giác chia góc thành hai góc bằng nhau: %d° : 2 = %d°." % (a, a // 2))


PAIR = {("1", "5"): "đồng vị", ("2", "6"): "đồng vị", ("3", "7"): "đồng vị", ("4", "8"): "đồng vị",
        ("3", "5"): "so le trong", ("4", "6"): "so le trong", ("3", "6"): "trong cùng phía", ("4", "5"): "trong cùng phía"}


def m_song_song():
    t = ri(35, 145)
    if 80 < t < 100:
        return None
    k = ri(0, 2)
    (a, b), kind = ch(list(PAIR.items()))
    # 角の大きさ：コード 1,3,5,7 は t、2,4,6,8 は 180 − t
    val = lambda c: t if int(c) % 2 == 1 else 180 - t
    na = ("A" if int(a) <= 4 else "B") + "₁₂₃₄"[(int(a) - 1) % 4]
    nb = ("A" if int(b) <= 4 else "B") + "₁₂₃₄"[(int(b) - 1) % 4]
    f = pic(tr_g.parallel_fig(t, {int(a): na, int(b): nb}), "hai đường thẳng song song d₁, d₂ bị cắt bởi một đường thẳng")
    if k == 0:
        return M("Trong hình, d₁ // d₂. Hai góc %s và %s là cặp góc gì?%s" % (na, nb, f), "Cặp góc " + kind,
                 ["Cặp góc " + x for x in ("đồng vị", "so le trong", "trong cùng phía", "đối đỉnh") if x != kind],
                 "Hai góc %s và %s ở vị trí %s." % (na, nb, kind))
    va = val(a)
    vb = val(b)
    return M("Trong hình, d₁ // d₂ và góc %s = %d°. Tính góc %s.%s" % (na, va, nb, f), deg(vb), [deg(180 - vb) if 180 - vb != vb else deg(vb + 10), deg(90), deg(vb + 10)],
             ("Hai góc %s bằng nhau" % kind if kind != "trong cùng phía" else "Hai góc trong cùng phía bù nhau") + ": góc %s = %d°." % (nb, vb))


GOC7 = [("Hai góc đối đỉnh thì", "Bằng nhau", ["Bù nhau", "Phụ nhau", "Kề bù"], "Hai góc đối đỉnh thì bằng nhau."),
        ("Hai góc kề bù có tổng số đo bằng", "180°", ["90°", "360°", "120°"], "Hai góc kề bù có tổng 180°."),
        ("Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc so le trong", "Bằng nhau", ["Bù nhau", "Phụ nhau", "Có tổng 90°"], "Tính chất hai đường thẳng song song."),
        ("Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc trong cùng phía", "Bù nhau", ["Bằng nhau", "Phụ nhau", "Đối đỉnh"], "Hai góc trong cùng phía có tổng 180°."),
        ("Tiên đề Euclid: qua một điểm ở ngoài một đường thẳng có", "Chỉ một đường thẳng song song với đường thẳng đó", ["Hai đường thẳng song song", "Vô số đường thẳng song song", "Không có đường thẳng song song nào"], "Đó là tiên đề Euclid."),
        ("Hai đường thẳng cùng vuông góc với một đường thẳng thứ ba thì", "Song song với nhau", ["Vuông góc với nhau", "Trùng nhau", "Cắt nhau"], "a ⊥ c, b ⊥ c ⇒ a // b."),
        ("Phần giả thiết của định lí «Nếu hai góc đối đỉnh thì hai góc đó bằng nhau» là", "Hai góc đối đỉnh", ["Hai góc bằng nhau", "Hai góc kề bù", "Hai góc phụ nhau"], "Giả thiết nằm sau chữ «Nếu»."),
        ("Tia phân giác của một góc là tia", "Nằm giữa hai cạnh và tạo với hai cạnh hai góc bằng nhau", ["Vuông góc với một cạnh", "Trùng với một cạnh", "Đối với một cạnh"], "Định nghĩa tia phân giác.")]


def u4():
    return U("goc-va-duong-thang-song-song", "H",
             "Nhận biết góc kề bù, góc đối đỉnh, tia phân giác; các góc tạo bởi một đường thẳng cắt hai đường thẳng; dấu hiệu và tính chất hai đường thẳng song song; tiên đề Euclid; định lí và chứng minh định lí.",
             "Góc ở vị trí đặc biệt. Hai đường thẳng song song", "Góc và đường thẳng song song",
             "Phiếu bài tập Toán 7: góc kề bù, góc đối đỉnh, tia phân giác, góc so le trong, đồng vị, trong cùng phía, hai đường thẳng song song. 100 câu có hình và đáp án.",
             "So le trong, đồng vị bằng nhau", "Hai góc trong cùng phía bù nhau (khi hai đường thẳng song song).",
             ["Hai góc kề bù có tổng 180°; hai góc đối đỉnh thì bằng nhau.",
              "Nếu a // b thì các góc so le trong bằng nhau, đồng vị bằng nhau, trong cùng phía bù nhau.",
              "Ngược lại, có một cặp góc so le trong (hoặc đồng vị) bằng nhau thì a // b."],
             [("Hai góc kề bù, một góc 65°.", ["180° − 65°."], "115°."),
              ("a // b, góc so le trong A₃ = 50°.", ["Góc B₅ = A₃."], "50°.")],
             [("Cho hai góc trong cùng phía bằng nhau", "Chúng bù nhau (tổng 180°)."),
              ("Dùng tính chất song song khi chưa biết a // b", "Phải có a // b mới suy ra các góc bằng nhau.")],
             [("Làm sao biết hai đường thẳng song song?", "Tìm một cặp góc so le trong hoặc đồng vị bằng nhau."),
              ("Định lí gồm những phần nào?", "Giả thiết (điều cho biết) và kết luận (điều suy ra).")],
             [S("Góc kề bù, đối đỉnh, tia phân giác", (mkn(m_goc_dac_biet, "goc_db"), 20)),
              S("Các cặp góc", (mkn(m_song_song, "song_song"), 20)),
              S("Tính chất hai đường thẳng song song", (mkn(m_song_song, "song_song"), 20)),
              S("Định lí", (mkn(bank(GOC7), "goc7"), 6), (mkn(m_goc_dac_biet, "goc_db"), 14)),
              S("Luyện tập chung", (mkn(m_song_song, "song_song"), 10), (mkn(m_goc_dac_biet, "goc_db"), 10))])


# ------------------------------------------------------------ 5–6. Tam giác
def m_tong_goc():
    a, b = ri(25, 100), ri(25, 100)
    c = 180 - a - b
    if c < 10:
        return None
    k = ri(0, 2)
    if k == 0:
        return M("Tam giác ABC có góc A = %d°, góc B = %d°. Tính góc C." % (a, b), deg(c), [deg(360 - a - b) if 360 - a - b < 360 else None, deg(90 - (a + b) % 90), deg(c + 10)], "A + B + C = 180°: C = 180° − %d° − %d° = %d°." % (a, b, c))
    if k == 1:
        return M("Tam giác ABC có góc A = %d°, góc B = %d°. Góc ngoài tại đỉnh C bằng" % (a, b), deg(a + b), [deg(c), deg(180 - a), deg(a + b + 10) if a + b + 10 < 180 else deg(abs(a - b))],
                 "Góc ngoài bằng tổng hai góc trong không kề với nó: %d° + %d° = %d°." % (a, b, a + b))
    a = ri(15, 75)
    return M("Tam giác ABC vuông tại A có góc B = %d°. Tính góc C." % a, deg(90 - a), [deg(180 - a), deg(a), deg(90 + a)], "Hai góc nhọn của tam giác vuông phụ nhau: 90° − %d° = %d°." % (a, 90 - a))


TGB = [("Tam giác ABC và DEF có AB = DE, BC = EF, CA = FD. Hai tam giác bằng nhau theo trường hợp nào?", "Cạnh – cạnh – cạnh", ["Cạnh – góc – cạnh", "Góc – cạnh – góc", "Cạnh huyền – góc nhọn"], "Ba cặp cạnh bằng nhau: c.c.c."),
       ("Tam giác ABC và DEF có AB = DE, góc B = góc E, BC = EF. Hai tam giác bằng nhau theo trường hợp nào?", "Cạnh – góc – cạnh", ["Cạnh – cạnh – cạnh", "Góc – cạnh – góc", "Cạnh góc vuông – góc nhọn"], "Hai cạnh và góc xen giữa: c.g.c."),
       ("Tam giác ABC và DEF có góc B = góc E, BC = EF, góc C = góc F. Hai tam giác bằng nhau theo trường hợp nào?", "Góc – cạnh – góc", ["Cạnh – góc – cạnh", "Cạnh – cạnh – cạnh", "Cạnh huyền – cạnh góc vuông"], "Một cạnh và hai góc kề: g.c.g."),
       ("Hai tam giác vuông có cạnh huyền và một góc nhọn tương ứng bằng nhau thì", "Bằng nhau (cạnh huyền – góc nhọn)", ["Chưa chắc bằng nhau", "Đồng dạng nhưng không bằng nhau", "Bằng nhau (c.c.c)"], "Trường hợp cạnh huyền – góc nhọn."),
       ("Nếu ΔABC = ΔMNP thì cạnh tương ứng với BC là", "NP", ["MN", "MP", "PN không có"], "Theo thứ tự đỉnh: B ↔ N, C ↔ P."),
       ("Nếu ΔABC = ΔMNP thì góc tương ứng với góc C là", "Góc P", ["Góc M", "Góc N", "Góc A"], "C ↔ P."),
       ("Hai tam giác có ba góc tương ứng bằng nhau thì", "Chưa chắc bằng nhau", ["Luôn bằng nhau", "Có ba cạnh bằng nhau", "Có chu vi bằng nhau"], "Ba góc bằng nhau không đủ để hai tam giác bằng nhau."),
       ("Tổng ba góc của một tam giác bằng", "180°", ["360°", "90°", "270°"], "Định lí tổng ba góc."),
       ("Một tam giác có thể có mấy góc tù?", "Nhiều nhất 1", ["2", "3", "Không có"], "Hai góc tù đã có tổng lớn hơn 180°."),
       ("Góc ngoài của tam giác bằng", "Tổng hai góc trong không kề với nó", ["Góc trong kề với nó", "Hiệu hai góc trong", "180°"], "Tính chất góc ngoài.")]


def m_can_tg():
    k = ri(0, 2)
    a = ri(20, 160)
    if k == 0:
        if a % 2:
            return None
        return M("Tam giác ABC cân tại A có góc A = %d°. Tính góc B." % a, deg((180 - a) // 2), [deg(180 - a), deg(a), deg(90 - a // 2 + 10)], "Hai góc ở đáy bằng nhau: (180° − %d°) : 2 = %d°." % (a, (180 - a) // 2))
    if k == 1:
        b = ri(15, 85)
        return M("Tam giác ABC cân tại A có góc B = %d°. Tính góc A." % b, deg(180 - 2 * b), [deg(180 - b), deg(b), deg(90 - b) if 90 - b != 180 - 2 * b else deg(b + 10)], "Góc C = góc B = %d°; A = 180° − 2 · %d° = %d°." % (b, b, 180 - 2 * b))
    d = ri(2, 15)
    return M("Điểm M nằm trên đường trung trực của đoạn thẳng AB, MA = %d cm. Độ dài MB là" % d, "%d cm" % d, ["%d cm" % x for x in (2 * d, d + 1, d * d)], "Điểm thuộc đường trung trực cách đều hai đầu mút: MB = MA = %d cm." % d)


TGC = [("Tam giác cân có một góc bằng 60° là tam giác gì?", "Tam giác đều", ["Tam giác vuông cân", "Tam giác tù", "Tam giác vuông"], "Tam giác cân có một góc 60° là tam giác đều."),
       ("Mỗi góc của tam giác đều bằng", "60°", ["90°", "45°", "30°"], "180° : 3 = 60°."),
       ("Hai góc nhọn của tam giác vuông cân bằng", "45°", ["60°", "30°", "90°"], "90° : 2 = 45°."),
       ("Đường trung trực của đoạn thẳng là", "Đường thẳng vuông góc với đoạn thẳng tại trung điểm của nó", ["Đường thẳng đi qua một đầu mút", "Đường thẳng song song với đoạn thẳng", "Đường phân giác"], "Định nghĩa đường trung trực."),
       ("Trong tam giác cân, hai góc ở đáy", "Bằng nhau", ["Bù nhau", "Phụ nhau", "Gấp đôi nhau"], "Tính chất tam giác cân."),
       ("Tam giác có hai góc bằng nhau là tam giác gì?", "Tam giác cân", ["Tam giác đều", "Tam giác vuông", "Tam giác tù"], "Dấu hiệu nhận biết tam giác cân.")]


def u5():
    return U("tam-giac-bang-nhau", "H",
             "Giải thích định lí tổng các góc trong một tam giác; nhận biết hai tam giác bằng nhau; các trường hợp bằng nhau của hai tam giác và của hai tam giác vuông.",
             "Tổng ba góc. Hai tam giác bằng nhau", "Tam giác bằng nhau",
             "Phiếu bài tập Toán 7: tổng ba góc của tam giác, góc ngoài, hai tam giác bằng nhau, trường hợp c.c.c, c.g.c, g.c.g, tam giác vuông. 100 câu có đáp án.",
             "Tổng ba góc của tam giác bằng 180°", "c.c.c, c.g.c, g.c.g và các trường hợp của tam giác vuông.",
             ["Tổng ba góc của một tam giác bằng 180°; góc ngoài bằng tổng hai góc trong không kề với nó.",
              "Hai tam giác bằng nhau khi có các cạnh và các góc tương ứng bằng nhau; viết các đỉnh tương ứng theo cùng thứ tự.",
              "Ba trường hợp: cạnh – cạnh – cạnh, cạnh – góc – cạnh (góc xen giữa), góc – cạnh – góc (cạnh xen giữa)."],
             [("Góc A = 50°, góc B = 70°.", ["C = 180° − 50° − 70°."], "60°."),
              ("AB = DE, góc B = góc E, BC = EF.", ["Góc B xen giữa AB và BC."], "ΔABC = ΔDEF (c.g.c).")],
             [("Dùng c.g.c với góc không xen giữa", "Góc phải nằm giữa hai cạnh."),
              ("Viết sai thứ tự đỉnh tương ứng", "ΔABC = ΔMNP thì A ↔ M, B ↔ N, C ↔ P.")],
             [("Hai tam giác có ba góc bằng nhau có bằng nhau không?", "Chưa chắc: chúng có thể to nhỏ khác nhau."),
              ("Tam giác vuông có trường hợp bằng nhau riêng nào?", "Cạnh huyền – cạnh góc vuông, cạnh huyền – góc nhọn.")],
             [S("Tổng ba góc của tam giác", (mkn(m_tong_goc, "tong_goc"), 20)),
              S("Góc ngoài, tam giác vuông", (mkn(m_tong_goc, "tong_goc"), 20)),
              S("Các trường hợp bằng nhau", (mkn(bank(TGB), "tgb"), 8), (mkn(m_tong_goc, "tong_goc"), 12)),
              S("Luyện tập", (mkn(m_tong_goc, "tong_goc"), 20)),
              S("Luyện tập chung", (mkn(m_tong_goc, "tong_goc"), 20))])


def u6():
    return U("tam-giac-can-duong-trung-truc", "H",
             "Nhận biết tam giác cân, tam giác đều và tính chất; đường trung trực của đoạn thẳng và tính chất các điểm trên đường trung trực.",
             "Tam giác cân. Đường trung trực của đoạn thẳng", "Tam giác cân, đường trung trực",
             "Phiếu bài tập Toán 7: tam giác cân, tam giác đều, tính góc trong tam giác cân, đường trung trực của đoạn thẳng. 100 câu có đáp án.",
             "Tam giác cân: hai góc ở đáy bằng nhau", "Điểm trên đường trung trực cách đều hai đầu mút đoạn thẳng.",
             ["Tam giác cân tại A: AB = AC, góc B = góc C.",
              "Góc ở đáy = (180° − góc ở đỉnh) : 2.",
              "Điểm M thuộc đường trung trực của AB khi và chỉ khi MA = MB."],
             [("Cân tại A, góc A = 40°.", ["(180° − 40°) : 2."], "Góc B = 70°."),
              ("Cân tại A, góc B = 50°.", ["A = 180° − 2 · 50°."], "80°.")],
             [("Lấy góc ở đỉnh bằng góc ở đáy", "Chỉ hai góc ở đáy bằng nhau."),
              ("Quên chia 2 khi tính góc ở đáy", "Hai góc ở đáy chia đều phần còn lại.")],
             [("Tam giác đều có phải tam giác cân không?", "Có, tam giác đều cân tại cả ba đỉnh."),
              ("Vẽ đường trung trực bằng thước và compa thế nào?", "Vẽ hai cung tròn cùng bán kính từ hai đầu mút, nối hai giao điểm.")],
             [S("Tam giác cân", (mkn(m_can_tg, "can_tg"), 20)),
              S("Tam giác đều, vuông cân", (mkn(bank(TGC), "tgc"), 6), (mkn(m_can_tg, "can_tg"), 14)),
              S("Đường trung trực", (mkn(m_can_tg, "can_tg"), 20)),
              S("Luyện tập", (mkn(m_can_tg, "can_tg"), 20)),
              S("Luyện tập chung", (mkn(m_can_tg, "can_tg"), 12), (mkn(m_tong_goc, "tong_goc"), 8))])


# ------------------------------------------------------------ 7. Biểu đồ
def m_quat7():
    from vn_l5 import m_quat
    return m_quat()


def m_bang7():
    yrs = list(range(2018, 2018 + ri(4, 6)))
    vals = [ri(20, 90) for _ in yrs]
    if len(set(vals)) < len(vals):
        return None
    tbl = "<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr><th>Năm</th>%s</tr></thead><tbody><tr><td>Sản lượng (nghìn tấn)</td>%s</tr></tbody></table>" % (
        "".join("<th>%d</th>" % y for y in yrs), "".join("<td style='text-align:center'>%d</td>" % v for v in vals))
    k = ri(0, 2)
    pre = "Bảng cho biết sản lượng cà phê của một huyện qua các năm (vẽ thành biểu đồ đoạn thẳng).%s" % tbl
    if k == 0:
        i = ri(1, len(yrs) - 1)
        d = vals[i] - vals[i - 1]
        return M(pre + " Từ năm %d đến năm %d, sản lượng tăng hay giảm bao nhiêu nghìn tấn?" % (yrs[i - 1], yrs[i]), ("Tăng %d" if d > 0 else "Giảm %d") % abs(d),
                 [("Giảm %d" if d > 0 else "Tăng %d") % abs(d), ("Tăng %d" if d > 0 else "Giảm %d") % (abs(d) + 2), "Không đổi"] if d else None, "%d − %d = %s." % (vals[i], vals[i - 1], sn(d))) if d else None
    if k == 1:
        y = yrs[vals.index(max(vals))]
        return M(pre + " Năm nào sản lượng cao nhất?", "Năm %d" % y, ["Năm %d" % x for x in yrs if x != y], "Giá trị lớn nhất là %d." % max(vals))
    return M(pre + " Tổng sản lượng các năm là bao nhiêu nghìn tấn?", num(sum(vals)), [num(sum(vals) + d) for d in (10, -10, 5)], "Cộng các giá trị: %d." % sum(vals))


def u7():
    return U("bieu-do-hinh-quat-va-bieu-do-doan-thang", "T",
             "Thu thập, phân loại, biểu diễn dữ liệu; đọc và mô tả dữ liệu ở dạng biểu đồ hình quạt tròn, biểu đồ đoạn thẳng; phát hiện vấn đề hoặc quy luật đơn giản.",
             "Biểu đồ hình quạt tròn. Biểu đồ đoạn thẳng", "Biểu đồ quạt, đoạn thẳng",
             "Phiếu bài tập Toán 7: đọc biểu đồ hình quạt tròn, tỉ lệ phần trăm, biểu đồ đoạn thẳng, xu hướng tăng giảm qua các năm. 100 câu có đáp án.",
             "Cả hình tròn ứng với 100%", "Biểu đồ đoạn thẳng cho thấy xu hướng tăng, giảm theo thời gian.",
             ["Biểu đồ hình quạt tròn: mỗi hình quạt ứng với một tỉ lệ phần trăm của toàn thể.",
              "Số lượng của một phần = tổng số · tỉ lệ phần trăm.",
              "Biểu đồ đoạn thẳng: đọc giá trị ở từng mốc thời gian, so sánh hai mốc liên tiếp để thấy tăng hay giảm."],
             [("40 bạn, 25% thích bơi.", ["40 · 25% = 10."], "10 bạn."),
              ("Năm 2020: 45, năm 2021: 52.", ["52 − 45 = 7."], "Tăng 7.")],
             [("Cộng các phần không bằng 100%", "Các hình quạt luôn cộng lại bằng 100%."),
              ("Nhầm tăng với giảm", "Lấy giá trị sau trừ giá trị trước: dương là tăng, âm là giảm.")],
             [("Khi nào dùng biểu đồ hình quạt?", "Khi muốn thấy mỗi phần chiếm bao nhiêu phần trăm của toàn thể."),
              ("Khi nào dùng biểu đồ đoạn thẳng?", "Khi theo dõi sự thay đổi của một đại lượng theo thời gian.")],
             [S("Biểu đồ hình quạt tròn", (mkn(m_quat7, "quat7"), 20)),
              S("Tính từ biểu đồ hình quạt", (mkn(m_quat7, "quat7"), 20)),
              S("Biểu đồ đoạn thẳng", (mkn(m_bang7, "bang7"), 20)),
              S("Luyện tập", (mkn(m_bang7, "bang7"), 20)),
              S("Luyện tập chung", (mkn(m_quat7, "quat7"), 10), (mkn(m_bang7, "bang7"), 10))])


# ------------------------------------------------------------ 8–9. Tỉ lệ thức, đại lượng tỉ lệ
def m_ti_le_thuc():
    k = ri(0, 2)
    if k == 0:
        a, b, c = ri(2, 15), ri(2, 15), ri(2, 15)
        if (b * c) % a or a == b:
            return None
        x = b * c // a
        return M("Tìm x trong tỉ lệ thức %s = %s" % (fx(a, b), fx(c, "x")), num(x), [num(a * c // b) if (a * c) % b == 0 and a * c // b != x else num(x + 1), num(a * b * c), num(x - 1) if x > 1 else num(x + 2)],
                 "x = %d · %d : %d = %d (tích chéo)." % (b, c, a, x))
    a, b = ri(2, 9), ri(2, 9)
    if a == b:
        return None
    t = ri(2, 12)
    if k == 1:
        s = (a + b) * t
        return M("Tìm hai số x, y biết %s và x + y = %d." % (fx("x", a) + " = " + fx("y", b), s), "x = %d; y = %d" % (a * t, b * t),
                 ["x = %d; y = %d" % (b * t, a * t), "x = %d; y = %d" % (a * t + 1, b * t - 1), "x = %d; y = %d" % (a, b)],
                 "Dãy tỉ số bằng nhau: x/%d = y/%d = (x + y)/(%d + %d) = %d/%d = %d." % (a, b, a, b, s, a + b, t))
    if a < b:
        a, b = b, a
    d = (a - b) * t
    return M("Tìm hai số x, y biết %s và x − y = %d." % (fx("x", a) + " = " + fx("y", b), d), "x = %d; y = %d" % (a * t, b * t),
             ["x = %d; y = %d" % (b * t, a * t), "x = %d; y = %d" % (a * t + t, b * t + t), "x = %d; y = %d" % (a, b)],
             "x/%d = y/%d = (x − y)/(%d − %d) = %d/%d = %d." % (a, b, a, b, d, a - b, t))


def fx(a, b):
    return "<span class='fr'><span class='fn'>%s</span><span class='fd'>%s</span></span>" % (a, b)


def m_ti_le():
    k = ri(0, 3)
    if k == 0:
        p, n = ri(5, 40) * 1000, ri(2, 9)
        m = ri(2, 12)
        return M("Mua %d quyển vở hết %s đồng. Mua %d quyển vở như thế hết bao nhiêu tiền?" % (n, num(p * n), m), dong(p * m), [dong(p * n * m), dong(p * (m + 1)), dong(p * n // m * 1) if (p * n) % m == 0 else dong(p * m + 1000)],
                 "Số tiền tỉ lệ thuận với số vở: mỗi quyển %s đồng; %d quyển: %s." % (num(p), m, dong(p * m)))
    if k == 1:
        w, d = ri(2, 12), ri(4, 30)
        w2 = ch([x for x in range(2, 31) if (w * d) % x == 0 and x != w])
        return M("%d công nhân làm xong một công việc trong %d ngày. Hỏi %d công nhân (cùng năng suất) làm xong công việc đó trong bao nhiêu ngày?" % (w, d, w2), "%d ngày" % (w * d // w2),
                 ["%d ngày" % x for x in (d * w2 // w if (d * w2) % w == 0 else d + 1, d, w * d) if x != w * d // w2], "Số người và số ngày tỉ lệ nghịch: %d · %d : %d = %d." % (w, d, w2, w * d // w2))
    if k == 2:
        kk = Fr(ri(-9, 9), ri(1, 3))
        if kk == 0:
            return None
        x = ri(2, 9)
        return M("Cho y tỉ lệ thuận với x, khi x = %d thì y = %s. Hệ số tỉ lệ của y đối với x là" % (x, sn(kk * x)), fq(kk), [fq(1 / kk), fq(kk * x), fq(-kk)],
                 "y = kx ⇒ k = y : x = %s." % fq(kk))
    a, x = ri(2, 60), ri(2, 9)
    if a % x:
        return None
    return M("Cho y tỉ lệ nghịch với x, khi x = %d thì y = %d. Hệ số tỉ lệ a là" % (x, a // x), num(a), [num(Fr(a // x, x)) if (a // x) % x == 0 else fq(Fr(a // x, x)), num(a // x + x), num(a + 1)],
             "y = a/x ⇒ a = x · y = %d · %d = %d." % (x, a // x, a))


def m_chia_tl():
    a, b, c = ri(1, 5), ri(1, 6), ri(1, 7)
    if len({a, b, c}) < 3:
        return None
    t = ri(2, 20)
    s = (a + b + c) * t
    return M("Ba lớp 7A, 7B, 7C trồng được %d cây, số cây tỉ lệ với %d; %d; %d. Lớp 7C trồng được bao nhiêu cây?" % (s, a, b, c), "%d cây" % (c * t),
             ["%d cây" % x for x in (a * t, b * t, s // 3 if s % 3 == 0 else c * t + 1, c * t + t) if x != c * t], "Mỗi phần: %d : (%d + %d + %d) = %d; lớp 7C: %d · %d = %d." % (s, a, b, c, t, c, t, c * t))


def u8():
    return U("ti-le-thuc-day-ti-so-bang-nhau", "S",
             "Nhận biết tỉ lệ thức và tính chất; tính chất của dãy tỉ số bằng nhau; vận dụng giải toán chia số theo tỉ lệ.",
             "Tỉ lệ thức. Dãy tỉ số bằng nhau", "Tỉ lệ thức",
             "Phiếu bài tập Toán 7: tỉ lệ thức, tìm số chưa biết, tính chất dãy tỉ số bằng nhau, tìm hai số biết tổng và tỉ số, chia theo tỉ lệ. 100 câu có đáp án.",
             "a/b = c/d ⇒ a · d = b · c", "x/a = y/b = (x + y)/(a + b).",
             ["Tỉ lệ thức là đẳng thức của hai tỉ số a/b = c/d; khi đó a · d = b · c (tích chéo).",
              "Dãy tỉ số bằng nhau: x/a = y/b = (x + y)/(a + b) = (x − y)/(a − b).",
              "Chia một số theo tỉ lệ a : b : c: tính giá trị một phần rồi nhân."],
             [("x/12 = 3/4", ["x = 12 · 3 : 4."], "x = 9."),
              ("x/2 = y/3, x + y = 20", ["(x + y)/5 = 4."], "x = 8; y = 12.")],
             [("Nhân thẳng thay vì nhân chéo", "a/b = c/d ⇒ a · d = b · c."),
              ("Chia tổng cho một tỉ số", "Chia cho tổng các tỉ số (a + b).")],
             [("Dãy tỉ số bằng nhau dùng để làm gì?", "Chia một số thành nhiều phần tỉ lệ với các số cho trước."),
              ("Tỉ lệ thức có mấy ngoại tỉ, mấy trung tỉ?", "Trong a/b = c/d: a, d là ngoại tỉ; b, c là trung tỉ.")],
             [S("Tỉ lệ thức", (mkn(m_ti_le_thuc, "tlt"), 20)),
              S("Dãy tỉ số bằng nhau", (mkn(m_ti_le_thuc, "tlt"), 20)),
              S("Chia theo tỉ lệ", (mkn(m_chia_tl, "chia_tl"), 20)),
              S("Luyện tập", (mkn(m_ti_le_thuc, "tlt"), 10), (mkn(m_chia_tl, "chia_tl"), 10)),
              S("Luyện tập chung", (mkn(m_ti_le_thuc, "tlt"), 10), (mkn(m_chia_tl, "chia_tl"), 10))])


def u9():
    return U("dai-luong-ti-le-thuan-ti-le-nghich", "S",
             "Nhận biết đại lượng tỉ lệ thuận, tỉ lệ nghịch và tính chất; giải một số bài toán đơn giản về đại lượng tỉ lệ thuận, tỉ lệ nghịch.",
             "Đại lượng tỉ lệ thuận, tỉ lệ nghịch", "Tỉ lệ thuận, tỉ lệ nghịch",
             "Phiếu bài tập Toán 7: đại lượng tỉ lệ thuận, tỉ lệ nghịch, hệ số tỉ lệ, bài toán mua hàng, năng suất, chia tiền theo tỉ lệ. 100 câu có đáp án.",
             "Tỉ lệ thuận y = kx; tỉ lệ nghịch y = a/x", "Tỉ lệ thuận: y/x không đổi; tỉ lệ nghịch: x · y không đổi.",
             ["y tỉ lệ thuận với x: y = kx (k ≠ 0); tỉ số y/x luôn bằng k.",
              "y tỉ lệ nghịch với x: y = a/x (a ≠ 0); tích x · y luôn bằng a.",
              "Nhận ra loại tỉ lệ trước khi lập phép tính: thêm người làm thì ít ngày hơn (tỉ lệ nghịch)."],
             [("5 kg giá 60 000 đồng. 8 kg?", ["Mỗi kg 12 000 đồng."], "96 000 đồng."),
              ("6 người làm 10 ngày. 4 người?", ["6 · 10 = 60 ngày công.", "60 : 4."], "15 ngày.")],
             [("Dùng tỉ lệ thuận cho bài số người – số ngày", "Càng nhiều người thì càng ít ngày: tỉ lệ nghịch."),
              ("Tính k = x : y", "Với y = kx thì k = y : x.")],
             [("Vận tốc và thời gian trên cùng quãng đường quan hệ thế nào?", "Tỉ lệ nghịch: đi nhanh gấp đôi thì mất một nửa thời gian."),
              ("Chu vi hình vuông và cạnh quan hệ thế nào?", "Tỉ lệ thuận với hệ số 4.")],
             [S("Tỉ lệ thuận", (mkn(m_ti_le, "ti_le"), 20)),
              S("Tỉ lệ nghịch", (mkn(m_ti_le, "ti_le"), 20)),
              S("Hệ số tỉ lệ", (mkn(m_ti_le, "ti_le"), 20)),
              S("Chia theo tỉ lệ", (mkn(m_chia_tl, "chia_tl"), 20)),
              S("Luyện tập chung", (mkn(m_ti_le, "ti_le"), 20))])


# ------------------------------------------------------------ 10–11. Đa thức một biến
def rpoly(deg_, lo=-6, hi=6):
    cs = [ri(lo, hi) for _ in range(deg_ + 1)]
    if cs[0] == 0:
        cs[0] = ch([1, -1, 2, 3, -2])
    return cs


def peval(cs, x):
    v = 0
    for c in cs:
        v = v * x + c
    return v


def padd(p, q, s=1):
    n = max(len(p), len(q))
    p = [0] * (n - len(p)) + p
    q = [0] * (n - len(q)) + q
    r = [a + s * b for a, b in zip(p, q)]
    while len(r) > 1 and r[0] == 0:
        r = r[1:]
    return r


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def m_bieu_thuc():
    k = ri(0, 3)
    if k == 0:
        cs = rpoly(ri(2, 3), -5, 5)
        x = ri(-3, 3)
        v = peval(cs, x)
        return M("Tính giá trị của đa thức P(x) = %s tại x = %s." % (poly(cs), sn(x)), sn(v), [sn(peval(cs, -x)) if peval(cs, -x) != v else sn(v + 2), sn(-v) if v else sn(1), sn(v + cs[-1]) if cs[-1] else sn(v - 1)],
                 "Thay x = %s vào P(x): P(%s) = %s." % (sn(x), sn(x), sn(v)))
    if k == 1:
        cs = rpoly(ri(2, 5), -7, 7)
        d = len(cs) - 1
        return M("Bậc của đa thức %s là" % poly(cs), num(d), [num(d + 1), num(d - 1), num(len([c for c in cs if c]))] if len([c for c in cs if c]) not in (d, d + 1, d - 1) else [num(d + 1), num(d - 1), num(d + 2)],
                 "Bậc là số mũ lớn nhất của biến có hệ số khác 0: %d." % d)
    if k == 2:
        cs = rpoly(ri(2, 4), -7, 7)
        return M("Hệ số cao nhất và hệ số tự do của đa thức %s lần lượt là" % poly(cs), "%s và %s" % (sn(cs[0]), sn(cs[-1])),
                 ["%s và %s" % (sn(cs[-1]), sn(cs[0])), "%s và %s" % (sn(len(cs) - 1), sn(cs[-1])), "%s và %s" % (sn(cs[0]), sn(len(cs) - 1))],
                 "Hệ số cao nhất là hệ số của lũy thừa bậc cao nhất; hệ số tự do là hạng tử không chứa x.")
    a = ri(1, 6) * ch([1, -1])
    b = ri(-9, 9)
    if b % a:
        return None
    r = -b // a
    return M("Nghiệm của đa thức %s là" % poly([a, b]), "x = %s" % sn(r), ["x = %s" % sn(x) for x in (-r, b, r + 1) if x != r] + ["x = %s" % sn(a)],
             "%s = 0 ⇒ x = %s." % (poly([a, b]), sn(r)))


def m_pt_da_thuc():
    k = ri(0, 3)
    p, q = rpoly(ri(2, 3), -6, 6), rpoly(ri(1, 3), -6, 6)
    if k == 0:
        r = padd(p, q)
        return M("Cho P(x) = %s và Q(x) = %s. Tính P(x) + Q(x)." % (poly(p), poly(q)), poly(r), [poly(padd(p, q, -1)), poly(padd(r, [1])), poly([-c for c in r])],
                 "Cộng các hạng tử cùng bậc.")
    if k == 1:
        r = padd(p, q, -1)
        return M("Cho P(x) = %s và Q(x) = %s. Tính P(x) − Q(x)." % (poly(p), poly(q)), poly(r), [poly(padd(p, q)), poly(padd(q, p, -1)), poly(padd(r, [2]))],
                 "Trừ các hạng tử cùng bậc (đổi dấu mọi hạng tử của Q(x)).")
    if k == 2:
        a, b = rpoly(1, -5, 5), rpoly(1, -5, 5)
        r = pmul(a, b)
        w1 = [a[0] * b[0], 0, a[1] * b[1]]
        return M("Tính: (%s)(%s)" % (poly(a), poly(b)), poly(r), [poly(w1), poly(padd(r, [0, 2 * a[0] * b[1], 0]) if a[0] * b[1] else padd(r, [1])), poly([-c for c in r])],
                 "Nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia rồi cộng.")
    a = rpoly(1, -4, 4)
    b = rpoly(ri(1, 2), -5, 5)
    pr = pmul(a, b)
    return M("Thực hiện phép chia (%s) : (%s)." % (poly(pr), poly(a)), poly(b), [poly(padd(b, [1])), poly([-c for c in b]), poly(a)],
             "Chia hạng tử bậc cao nhất, nhân ngược lại rồi trừ, lặp lại. Thương là %s." % poly(b))


def u10():
    return U("bieu-thuc-dai-so-da-thuc-mot-bien", "S",
             "Nhận biết biểu thức số, biểu thức đại số; tính giá trị biểu thức đại số; đa thức một biến, bậc, hệ số cao nhất, hệ số tự do; nghiệm của đa thức một biến.",
             "Biểu thức đại số. Đa thức một biến", "Đa thức một biến",
             "Phiếu bài tập Toán 7: biểu thức đại số, giá trị của biểu thức, đa thức một biến, bậc, hệ số cao nhất, hệ số tự do, nghiệm của đa thức. 100 câu có đáp án.",
             "Bậc của đa thức = số mũ lớn nhất của biến", "x = a là nghiệm của P(x) nếu P(a) = 0.",
             ["Tính giá trị: thay giá trị của biến vào biểu thức, chú ý dấu khi biến âm.",
              "Thu gọn và sắp xếp đa thức theo lũy thừa giảm dần của biến.",
              "x = a là nghiệm của P(x) khi P(a) = 0."],
             [("P(x) = 2x² − 3x + 1 tại x = −1", ["2 · 1 + 3 + 1."], "6."),
              ("Nghiệm của 2x − 6", ["2x − 6 = 0 ⇒ x = 3."], "x = 3.")],
             [("Thay x = −1 vào −3x được −3", "−3 · (−1) = 3."),
              ("Bậc của 5x³ + x⁵ là 3", "Bậc là số mũ lớn nhất: 5.")],
             [("Đa thức có thể không có nghiệm không?", "Có, ví dụ x² + 1 không có nghiệm."),
              ("Hệ số tự do là gì?", "Hạng tử không chứa biến, tức hệ số của x⁰.")],
             [S("Giá trị của biểu thức", (mkn(m_bieu_thuc, "bieu_thuc"), 20)),
              S("Bậc và hệ số", (mkn(m_bieu_thuc, "bieu_thuc"), 20)),
              S("Nghiệm của đa thức", (mkn(m_bieu_thuc, "bieu_thuc"), 20)),
              S("Luyện tập", (mkn(m_bieu_thuc, "bieu_thuc"), 20)),
              S("Luyện tập chung", (mkn(m_bieu_thuc, "bieu_thuc"), 20))])


def u11():
    return U("phep-tinh-voi-da-thuc-mot-bien", "S",
             "Thực hiện phép cộng, phép trừ, phép nhân đa thức một biến; phép chia đa thức một biến (chia hết và chia có dư) trong những trường hợp đơn giản.",
             "Cộng, trừ, nhân, chia đa thức một biến", "Phép tính với đa thức",
             "Phiếu bài tập Toán 7: cộng, trừ đa thức một biến, nhân đa thức, chia đa thức một biến. 100 câu có đáp án.",
             "Cộng, trừ các hạng tử cùng bậc", "Nhân: mỗi hạng tử nhân với từng hạng tử rồi cộng lại.",
             ["Cộng (trừ) đa thức: viết thẳng các hạng tử cùng bậc rồi cộng (trừ) hệ số.",
              "Trừ đa thức: đổi dấu mọi hạng tử của đa thức trừ rồi cộng.",
              "Chia đa thức: chia hạng tử bậc cao nhất, nhân ngược lại, trừ, lặp lại đến khi được dư có bậc nhỏ hơn số chia."],
             [("(x + 2)(x − 3)", ["x² − 3x + 2x − 6."], "x² − x − 6."),
              ("(x² − 4) : (x − 2)", ["x² : x = x; …"], "x + 2.")],
             [("Trừ đa thức chỉ đổi dấu hạng tử đầu", "Phải đổi dấu tất cả các hạng tử."),
              ("(x + 2)(x − 3) = x² − 6", "Còn thiếu các tích chéo −3x + 2x.")],
             [("Cộng hai đa thức bậc 3 có thể được bậc mấy?", "Bậc nhỏ hơn hoặc bằng 3 (hạng tử bậc 3 có thể triệt tiêu)."),
              ("Phép chia có dư viết thế nào?", "P(x) = Q(x) · S(x) + R(x) với bậc R nhỏ hơn bậc Q.")],
             [S("Cộng đa thức", (mkn(m_pt_da_thuc, "pt_dt"), 20)),
              S("Trừ đa thức", (mkn(m_pt_da_thuc, "pt_dt"), 20)),
              S("Nhân đa thức", (mkn(m_pt_da_thuc, "pt_dt"), 20)),
              S("Chia đa thức", (mkn(m_pt_da_thuc, "pt_dt"), 20)),
              S("Luyện tập chung", (mkn(m_pt_da_thuc, "pt_dt"), 20))])


# ------------------------------------------------------------ 12. Biến cố và xác suất
def m_xs7():
    k = ri(0, 2)
    if k == 0:
        n = ri(5, 20)
        c = ri(1, n - 1)
        col = ch(["đỏ", "xanh", "vàng", "trắng"])
        return M("Một hộp có %d quả bóng giống nhau về kích thước, trong đó có %d quả màu %s. Lấy ngẫu nhiên một quả. Xác suất lấy được quả màu %s là" % (n, c, col, col), fq(Fr(c, n)),
                 [fq(Fr(n - c, n)), fq(Fr(c, n - c)), fq(Fr(1, c)) if Fr(1, c) != Fr(c, n) else fq(Fr(1, n))], "Có %d khả năng như nhau, %d khả năng thuận lợi: %s." % (n, c, fq(Fr(c, n))))
    if k == 1:
        cond, good = ch([("số chấm chẵn", 3), ("số chấm lẻ", 3), ("số chấm chia hết cho 3", 2), ("số chấm lớn hơn 4", 2), ("số chấm nhỏ hơn 3", 2), ("số chấm là số nguyên tố", 3), ("mặt 6 chấm", 1), ("số chấm lớn hơn 1", 5)])
        return M("Gieo một con xúc xắc cân đối. Xác suất xuất hiện mặt có %s là" % cond, fq(Fr(good, 6)), [fq(Fr(6 - good, 6)) if good != 3 else fq(Fr(1, 3)), fq(Fr(1, 6)) if good != 1 else fq(Fr(1, 3)), fq(Fr(good, 5))],
                 "Có %d mặt thuận lợi trong 6 mặt: %s." % (good, fq(Fr(good, 6))))
    n = ri(10, 40)
    lo = ri(1, n - 5)
    hi = lo + ri(2, 4)
    cnt = hi - lo + 1
    return M("Chọn ngẫu nhiên một số trong các số tự nhiên từ 1 đến %d. Xác suất chọn được số từ %d đến %d là" % (n, lo, hi), fq(Fr(cnt, n)), [fq(Fr(hi - lo, n)), fq(Fr(cnt, n - cnt)), fq(Fr(1, n))],
             "Có %d số thuận lợi trong %d số: %s." % (cnt, n, fq(Fr(cnt, n))))


BC7 = [("Gieo một con xúc xắc. Biến cố «xuất hiện mặt 7 chấm» là", "Biến cố không thể", ["Biến cố chắc chắn", "Biến cố ngẫu nhiên", "Biến cố có xác suất 1/2"], "Xúc xắc không có mặt 7 chấm."),
       ("Gieo một con xúc xắc. Biến cố «số chấm nhỏ hơn 7» là", "Biến cố chắc chắn", ["Biến cố không thể", "Biến cố ngẫu nhiên", "Biến cố có xác suất 0"], "Mặt nào cũng nhỏ hơn 7."),
       ("Tung một đồng xu. Biến cố «xuất hiện mặt sấp» là", "Biến cố ngẫu nhiên", ["Biến cố chắc chắn", "Biến cố không thể", "Biến cố có xác suất 1"], "Có thể xảy ra hoặc không."),
       ("Xác suất của biến cố chắc chắn bằng", "1", ["0", "1/2", "100"], "Biến cố chắc chắn có xác suất 1."),
       ("Xác suất của biến cố không thể bằng", "0", ["1", "1/2", "−1"], "Biến cố không thể có xác suất 0."),
       ("Hộp chỉ có bóng xanh. Biến cố «lấy được bóng xanh» là", "Biến cố chắc chắn", ["Biến cố không thể", "Biến cố ngẫu nhiên", "Biến cố có xác suất 1/2"], "Chỉ có bóng xanh nên chắc chắn lấy được bóng xanh.")]


def u12():
    return U("bien-co-va-xac-suat-cua-bien-co", "T",
             "Làm quen với biến cố ngẫu nhiên, biến cố chắc chắn, biến cố không thể; làm quen với xác suất của biến cố ngẫu nhiên trong các ví dụ đơn giản.",
             "Biến cố. Xác suất của biến cố", "Biến cố và xác suất",
             "Phiếu bài tập Toán 7: biến cố chắc chắn, không thể, ngẫu nhiên, xác suất của biến cố khi gieo xúc xắc, lấy bóng, chọn số. 100 câu có đáp án.",
             "Xác suất = số khả năng thuận lợi : số khả năng", "Biến cố chắc chắn: 1; biến cố không thể: 0.",
             ["Biến cố chắc chắn luôn xảy ra, biến cố không thể không bao giờ xảy ra, biến cố ngẫu nhiên có thể xảy ra hoặc không.",
              "Khi các kết quả đồng khả năng: xác suất = số kết quả thuận lợi : số kết quả có thể.",
              "Xác suất luôn nằm trong khoảng từ 0 đến 1."],
             [("Gieo xúc xắc, xác suất mặt chẵn", ["Mặt 2, 4, 6: 3 mặt."], "3/6 = 1/2."),
              ("Hộp 3 đỏ, 5 xanh; lấy 1 quả, P(đỏ)", ["3 trong 8 quả."], "3/8.")],
             [("Chia số thuận lợi cho số không thuận lợi", "Phải chia cho tổng số kết quả."),
              ("Cho xác suất lớn hơn 1", "Xác suất không vượt quá 1.")],
             [("Đồng khả năng nghĩa là gì?", "Các kết quả có khả năng xảy ra như nhau, ví dụ xúc xắc cân đối."),
              ("Xác suất 0,5 nghĩa là gì?", "Biến cố xảy ra khoảng một nửa số lần khi thử rất nhiều lần.")],
             [S("Biến cố", (mkn(bank(BC7), "bc7"), 6), (mkn(m_xs7, "xs7"), 14)),
              S("Lấy bóng", (mkn(m_xs7, "xs7"), 20)),
              S("Gieo xúc xắc", (mkn(m_xs7, "xs7"), 20)),
              S("Chọn số", (mkn(m_xs7, "xs7"), 20)),
              S("Luyện tập chung", (mkn(m_xs7, "xs7"), 20))])


# ------------------------------------------------------------ 13. Quan hệ trong tam giác
def m_quan_he():
    k = ri(0, 3)
    if k == 0:
        a, b = ri(2, 15), ri(2, 15)
        good = ri(abs(a - b) + 1, a + b - 1)
        bad = [x for x in (a + b, a + b + 1, abs(a - b), abs(a - b) - 1, a + b + 3) if x > 0]
        return M("Một tam giác có hai cạnh dài %d cm và %d cm. Độ dài cạnh thứ ba có thể là" % (a, b), "%d cm" % good, ["%d cm" % x for x in bad],
                 "Bất đẳng thức tam giác: %d − %d &lt; c &lt; %d + %d, tức %d &lt; c &lt; %d." % (max(a, b), min(a, b), a, b, abs(a - b), a + b))
    if k == 1:
        xs = R_sample(range(2, 20), 3)
        a, b, c = sorted(xs)
        ok = a + b > c
        return M("Ba đoạn thẳng có độ dài %d cm, %d cm, %d cm có tạo thành một tam giác không?" % tuple(R_sample([a, b, c], 3)),
                 "Có" if ok else "Không", ["Không" if ok else "Có", "Chỉ khi là tam giác vuông", "Chỉ khi là tam giác cân"],
                 "So sánh: %d + %d %s %d." % (a, b, "&gt;" if ok else "≤", c))
    if k == 2:
        m = ri(2, 20) * 3
        return M("G là trọng tâm của tam giác ABC, đường trung tuyến AM = %d cm. Độ dài AG là" % m, "%d cm" % (2 * m // 3), ["%d cm" % x for x in (m // 3, m // 2 if m % 2 == 0 else m - 1, m)],
                 "AG = 2/3 · AM = %d cm." % (2 * m // 3))
    A, B = ri(30, 80), ri(30, 80)
    C = 180 - A - B
    if len({A, B, C}) < 3 or C <= 10:
        return None
    sides = {"BC": A, "CA": B, "AB": C}
    lng = max(sides, key=sides.get)
    return M("Tam giác ABC có góc A = %d°, góc B = %d°. Cạnh lớn nhất của tam giác là" % (A, B), lng, [s for s in sides if s != lng] + ["Không xác định được"],
             "Góc C = %d°. Cạnh đối diện với góc lớn nhất là cạnh lớn nhất: %s." % (C, lng))


QH7 = [("Trong một tam giác, đối diện với góc lớn hơn là", "Cạnh lớn hơn", ["Cạnh nhỏ hơn", "Cạnh bằng nhau", "Đường trung tuyến"], "Quan hệ giữa góc và cạnh đối diện."),
       ("Ba đường trung tuyến của tam giác cắt nhau tại một điểm gọi là", "Trọng tâm", ["Trực tâm", "Tâm đường tròn ngoại tiếp", "Tâm đường tròn nội tiếp"], "Giao điểm ba đường trung tuyến là trọng tâm."),
       ("Ba đường trung trực của tam giác cắt nhau tại điểm", "Cách đều ba đỉnh của tam giác", ["Cách đều ba cạnh", "Là trọng tâm", "Nằm trên một cạnh"], "Đó là tâm đường tròn ngoại tiếp."),
       ("Ba đường phân giác của tam giác cắt nhau tại điểm", "Cách đều ba cạnh của tam giác", ["Cách đều ba đỉnh", "Là trọng tâm", "Là trực tâm"], "Đó là tâm đường tròn nội tiếp."),
       ("Ba đường cao của tam giác cắt nhau tại một điểm gọi là", "Trực tâm", ["Trọng tâm", "Tâm đường tròn nội tiếp", "Trung điểm"], "Giao điểm ba đường cao là trực tâm."),
       ("Trong các đường xiên và đường vuông góc kẻ từ một điểm đến một đường thẳng, đường ngắn nhất là", "Đường vuông góc", ["Đường xiên dài nhất", "Đường trung tuyến", "Không xác định"], "Đường vuông góc ngắn hơn mọi đường xiên.")]


def u13():
    return U("quan-he-giua-cac-yeu-to-trong-tam-giac", "H",
             "Giải thích quan hệ giữa góc và cạnh đối diện; đường vuông góc và đường xiên; bất đẳng thức tam giác; sự đồng quy của ba đường trung tuyến, ba đường phân giác, ba đường trung trực, ba đường cao.",
             "Quan hệ giữa các yếu tố trong tam giác", "Quan hệ trong tam giác",
             "Phiếu bài tập Toán 7: góc và cạnh đối diện, bất đẳng thức tam giác, trọng tâm, các đường đồng quy trong tam giác. 100 câu có đáp án.",
             "Cạnh đối diện góc lớn hơn thì lớn hơn", "Bất đẳng thức tam giác: hiệu hai cạnh < cạnh thứ ba < tổng hai cạnh.",
             ["Trong tam giác, góc lớn hơn đối diện với cạnh lớn hơn và ngược lại.",
              "Ba độ dài tạo thành tam giác khi cạnh lớn nhất nhỏ hơn tổng hai cạnh còn lại.",
              "Trọng tâm G nằm trên trung tuyến AM với AG = 2/3 AM."],
             [("Hai cạnh 3 cm và 7 cm.", ["7 − 3 &lt; c &lt; 7 + 3."], "4 cm &lt; c &lt; 10 cm."),
              ("AM = 9 cm.", ["AG = 2/3 · 9."], "6 cm.")],
             [("Cho 3, 4, 7 là ba cạnh tam giác", "3 + 4 = 7 không lớn hơn 7 nên không tạo thành tam giác."),
              ("AG = AM : 2", "Trọng tâm chia trung tuyến theo tỉ lệ 2 : 1 từ đỉnh.")],
             [("Vì sao đi đường chéo qua sân lại gần hơn?", "Vì trong tam giác, một cạnh nhỏ hơn tổng hai cạnh kia."),
              ("Trọng tâm có ý nghĩa gì?", "Tấm bìa tam giác đặt lên đầu bút tại trọng tâm sẽ thăng bằng.")],
             [S("Bất đẳng thức tam giác", (mkn(m_quan_he, "quan_he"), 20)),
              S("Góc và cạnh đối diện", (mkn(m_quan_he, "quan_he"), 20)),
              S("Các đường đồng quy", (mkn(bank(QH7), "qh7"), 6), (mkn(m_quan_he, "quan_he"), 14)),
              S("Luyện tập", (mkn(m_quan_he, "quan_he"), 20)),
              S("Luyện tập chung", (mkn(m_quan_he, "quan_he"), 20))])


# ------------------------------------------------------------ 14. Hình hộp, lăng trụ đứng
def m_lang_tru():
    k = ri(0, 3)
    if k == 0:
        a, b, h = ri(3, 12), ri(3, 12), ri(3, 15)
        if (a * b) % 2:
            return None
        V = a * b * h // 2
        return M("Lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông %d cm và %d cm, chiều cao lăng trụ %d cm. Tính thể tích." % (a, b, h), "%s cm³" % num(V),
                 ["%s cm³" % num(x) for x in (a * b * h, (a + b) * h, V // 3 if V % 3 == 0 else V + h)], "V = S đáy · h = (%d · %d : 2) · %d = %s (cm³)." % (a, b, h, num(V)))
    if k == 1:
        a, b, c, h = ri(3, 10), ri(3, 10), ri(3, 10), ri(4, 15)
        if a + b <= c or a + c <= b or b + c <= a:
            return None
        return M("Lăng trụ đứng tam giác có ba cạnh đáy %d cm, %d cm, %d cm và chiều cao %d cm. Tính diện tích xung quanh." % (a, b, c, h), "%s cm²" % num((a + b + c) * h),
                 ["%s cm²" % num(x) for x in ((a + b + c) * h * 2, a * b * c, (a + b + c) + h)], "Sxq = chu vi đáy · chiều cao = %d · %d = %s (cm²)." % (a + b + c, h, num((a + b + c) * h)))
    if k == 2:
        a, b, c = ri(3, 15), ri(3, 15), ri(3, 15)
        return M("Hình hộp chữ nhật có ba kích thước %d cm, %d cm, %d cm. Tính thể tích." % (a, b, c), "%s cm³" % num(a * b * c), ["%s cm³" % num(x) for x in (2 * (a * b + b * c + c * a), a * b, (a + b) * 2 * c)],
                 "V = %d · %d · %d = %s (cm³)." % (a, b, c, num(a * b * c)))
    a, b, c, d, h = ri(4, 12), ri(2, 8), ri(3, 8), ri(3, 8), ri(4, 12)
    if b >= a:
        return None
    return M("Lăng trụ đứng có đáy là hình thang cân với hai đáy %d cm, %d cm, hai cạnh bên %d cm, chiều cao lăng trụ %d cm. Tính diện tích xung quanh." % (a, b, c, h),
             "%s cm²" % num((a + b + 2 * c) * h), ["%s cm²" % num(x) for x in ((a + b) * h, (a + b + c) * h, (a + b + 2 * c) * h * 2)], "Chu vi đáy %d cm; Sxq = %d · %d = %s (cm²)." % (a + b + 2 * c, a + b + 2 * c, h, num((a + b + 2 * c) * h)))


HK7 = [("Hình hộp chữ nhật có bao nhiêu mặt?", "6", ["8", "12", "4"], "6 mặt là các hình chữ nhật."),
       ("Hình hộp chữ nhật có bao nhiêu đỉnh?", "8", ["6", "12", "4"], "8 đỉnh."),
       ("Hình hộp chữ nhật có bao nhiêu cạnh?", "12", ["8", "6", "10"], "12 cạnh."),
       ("Các mặt bên của hình lăng trụ đứng là hình gì?", "Hình chữ nhật", ["Hình tam giác", "Hình thang", "Hình tròn"], "Mặt bên của lăng trụ đứng là các hình chữ nhật."),
       ("Hình lăng trụ đứng tam giác có bao nhiêu mặt?", "5", ["6", "3", "4"], "2 đáy và 3 mặt bên."),
       ("Hình lăng trụ đứng tứ giác có bao nhiêu đỉnh?", "8", ["6", "4", "12"], "Mỗi đáy có 4 đỉnh.")]


def u14():
    return U("hinh-hop-chu-nhat-lang-tru-dung", "H",
             "Mô tả đỉnh, cạnh, góc, đường chéo của hình hộp chữ nhật, hình lập phương; hình lăng trụ đứng tam giác, tứ giác; tính diện tích xung quanh, thể tích; giải bài toán thực tế.",
             "Hình hộp chữ nhật. Hình lăng trụ đứng", "Hình hộp, lăng trụ đứng",
             "Phiếu bài tập Toán 7: hình hộp chữ nhật, hình lập phương, lăng trụ đứng tam giác, tứ giác, diện tích xung quanh, thể tích. 100 câu có đáp án.",
             "V lăng trụ đứng = S đáy · chiều cao", "Sxq = chu vi đáy · chiều cao.",
             ["Lăng trụ đứng có hai đáy song song, bằng nhau; các mặt bên là hình chữ nhật.",
              "Diện tích xung quanh = chu vi đáy · chiều cao.",
              "Thể tích = diện tích đáy · chiều cao."],
             [("Đáy tam giác vuông 3 cm, 4 cm; cao 10 cm.", ["S đáy = 6 cm².", "V = 6 · 10."], "60 cm³."),
              ("Đáy có chu vi 12 cm, cao 5 cm.", ["Sxq = 12 · 5."], "60 cm².")],
             [("Thể tích = chu vi đáy · chiều cao", "Thể tích dùng diện tích đáy."),
              ("Quên chia 2 khi tính diện tích đáy tam giác", "S tam giác vuông = tích hai cạnh góc vuông : 2.")],
             [("Hình lập phương là lăng trụ đứng không?", "Có, là lăng trụ đứng tứ giác có mọi cạnh bằng nhau."),
              ("Diện tích toàn phần tính thế nào?", "Sxq cộng hai lần diện tích đáy.")],
             [S("Hình hộp chữ nhật", (mkn(bank(HK7), "hk7"), 6), (mkn(m_lang_tru, "lang_tru"), 14)),
              S("Diện tích xung quanh", (mkn(m_lang_tru, "lang_tru"), 20)),
              S("Thể tích", (mkn(m_lang_tru, "lang_tru"), 20)),
              S("Luyện tập", (mkn(m_lang_tru, "lang_tru"), 20)),
              S("Luyện tập chung", (mkn(m_lang_tru, "lang_tru"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
