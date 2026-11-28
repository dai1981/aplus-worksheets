# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 8（SGK Toán 8 Kết nối tri thức với cuộc sống の順）。
Đa thức nhiều biến, hằng đẳng thức, phân tích thành nhân tử, tứ giác, định lí Thalès, dữ liệu, phân thức,
phương trình bậc nhất, hàm số bậc nhất, xác suất, tam giác đồng dạng, Pythagore, hình chóp đều.
"""
import math
from fractions import Fraction as Fr
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, sn, par, fq, dz, pw, sup, poly, terms,
                   lin, rt, surd, sqrt_s, R_sample, MINUS, dong, deg, plot)
from vn_l7 import padd, pmul, peval, rpoly, m_bang7, fx


def mono(ex):
    """{'x': 2, 'y': 1} → 'x²y'"""
    return "".join(v + (sup(e) if e > 1 else "") for v, e in sorted(ex.items()) if e)


def rmono():
    ex = {v: ri(0, 3) for v in "xy"}
    if not any(ex.values()):
        ex["x"] = 1
    return ex


# ------------------------------------------------------------ 1–2. Đa thức nhiều biến
def m_don_thuc():
    k = ri(0, 3)
    if k == 0:
        c = ri(-9, 9)
        ex = {"x": ri(1, 4), "y": ri(1, 4), "z": ri(0, 2)}
        if c == 0:
            return None
        d = sum(ex.values())
        return M("Bậc của đơn thức %s là" % terms([(c, mono(ex))]), num(d), [num(d + 1), num(d - 1), num(max(ex.values()))] if max(ex.values()) not in (d, d + 1, d - 1) else [num(d + 1), num(d - 1), num(d + 2)],
                 "Bậc của đơn thức là tổng số mũ của các biến: %d." % d)
    if k == 1:
        ex = rmono()
        c1, c2 = ri(-9, 9), ri(-9, 9)
        if c1 == 0 or c2 == 0 or c1 + c2 == 0:
            return None
        m = mono(ex)
        ex2 = dict(ex)
        ex2["x"] = ex2.get("x", 0) + 1
        return M("Thu gọn: %s" % terms([(c1, m), (c2, m)]), terms([(c1 + c2, m)]), [terms([(c1 * c2, m)]), terms([(c1 + c2, mono(ex2))]), terms([(c1 - c2, m)])],
                 "Cộng hệ số của hai đơn thức đồng dạng, giữ nguyên phần biến.")
    if k == 2:
        a, b = ri(-5, 5), ri(-5, 5)
        e1, e2 = rmono(), rmono()
        if a == 0 or b == 0:
            return None
        ex = {v: e1.get(v, 0) + e2.get(v, 0) for v in "xy"}
        return M("Tính: (%s) · (%s)" % (terms([(a, mono(e1))]), terms([(b, mono(e2))])), terms([(a * b, mono(ex))]),
                 [terms([(a + b, mono(ex))]) if a + b else terms([(a * b + 1, mono(ex))]), terms([(-a * b, mono(ex))]), terms([(a * b, mono({v: e1.get(v, 0) * max(1, e2.get(v, 0)) for v in "xy"}))])],
                 "Nhân các hệ số với nhau, các lũy thừa cùng biến thì cộng số mũ.")
    x, y = ri(-3, 3), ri(-3, 3)
    a, b, c = ri(-5, 5), ri(-5, 5), ri(-9, 9)
    if a == 0 or b == 0:
        return None
    v = a * x * x * y + b * x * y + c
    expr = terms([(a, "x²y"), (b, "xy"), (c, "")])
    return M("Tính giá trị của đa thức %s tại x = %s, y = %s." % (expr, sn(x), sn(y)), sn(v), [sn(v + 2 * a * x * x * y) if a * x * x * y else sn(v + 1), sn(-v) if v else sn(2), sn(a * x * y + b * x * y + c) if a * x * y + b * x * y + c != v else sn(v - 1)],
             "Thay x = %s, y = %s: kết quả %s." % (sn(x), sn(y), sn(v)))


def bpoly2(cs):
    """[(c, ex)] → 文字列"""
    return terms([(c, mono(ex)) for c, ex in cs])


def m_pt_dt8():
    k = ri(0, 3)
    if k == 0:
        a = ri(-6, 6)
        e = {"x": ri(1, 2), "y": ri(0, 1)}
        p = [(ri(-5, 5), {"x": 1}), (ri(-5, 5), {"y": 1}), (ri(-9, 9), {})]
        if a == 0 or any(c == 0 for c, _ in p):
            return None
        res = [(a * c, {v: e.get(v, 0) + ex.get(v, 0) for v in "xy"}) for c, ex in p]
        wrong = [(a * c if i == 0 else c, {v: e.get(v, 0) + ex.get(v, 0) for v in "xy"} if i == 0 else ex) for i, (c, ex) in enumerate(p)]
        return M("Tính: %s · (%s)" % (terms([(a, mono(e))]), bpoly2(p)), bpoly2(res), [bpoly2(wrong), bpoly2([(-c, ex) for c, ex in res]), bpoly2([(a * c, ex) for c, ex in p])],
                 "Nhân đơn thức với từng hạng tử của đa thức rồi cộng các kết quả.")
    if k == 1:
        a, b, c, d = ri(-5, 5), ri(-6, 6), ri(-5, 5), ri(-6, 6)
        if 0 in (a, b, c, d):
            return None
        # (ax + by)(cx + dy)
        r = [(a * c, {"x": 2}), (a * d + b * c, {"x": 1, "y": 1}), (b * d, {"y": 2})]
        return M("Tính: (%s)(%s)" % (bpoly2([(a, {"x": 1}), (b, {"y": 1})]), bpoly2([(c, {"x": 1}), (d, {"y": 1})])), bpoly2(r),
                 [bpoly2([r[0], r[2]]), bpoly2([(a * c, {"x": 2}), (a * d - b * c, {"x": 1, "y": 1}), (b * d, {"y": 2})]) if b * c else bpoly2([r[0], (r[1][0] + 1, r[1][1]), r[2]]), bpoly2([(-x, e) for x, e in r])],
                 "Nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia, rồi thu gọn các hạng tử đồng dạng.")
    if k == 2:
        a = ri(2, 6) * ch([1, -1])
        p = [(a * ri(-5, 5), {"x": 3, "y": 2}), (a * ri(-5, 5), {"x": 2, "y": 1}), (a * ri(-5, 5), {"x": 1, "y": 1})]
        if any(c == 0 for c, _ in p):
            return None
        dv = {"x": 1, "y": 1}
        res = [(c // a, {v: ex.get(v, 0) - dv.get(v, 0) for v in "xy"}) for c, ex in p]
        return M("Thực hiện phép chia: (%s) : (%s)" % (bpoly2(p), terms([(a, "xy")])), bpoly2(res), [bpoly2([(-c, e) for c, e in res]), bpoly2([(c // a, ex) for c, ex in p]), bpoly2(res[:2])],
                 "Chia từng hạng tử của đa thức cho đơn thức rồi cộng các kết quả.")
    p = [(ri(-7, 7), {"x": 2}), (ri(-7, 7), {"x": 1, "y": 1}), (ri(-7, 7), {"y": 2})]
    q = [(ri(-7, 7), {"x": 2}), (ri(-7, 7), {"x": 1, "y": 1}), (ri(-7, 7), {"y": 2})]
    if any(c == 0 for c, _ in p + q):
        return None
    s_ = ri(0, 1)
    r = [(p[i][0] + (q[i][0] if s_ else -q[i][0]), p[i][1]) for i in range(3)]
    w = [(p[i][0] + (-q[i][0] if s_ else q[i][0]), p[i][1]) for i in range(3)]
    return M("Cho P = %s và Q = %s. Tính P %s Q." % (bpoly2(p), bpoly2(q), "+" if s_ else "−"), bpoly2(r), [bpoly2(w), bpoly2([(-c, e) for c, e in r]), bpoly2([(r[0][0], r[0][1]), (r[1][0] + 1, r[1][1]), r[2]])],
             "Cộng (trừ) các hạng tử đồng dạng.")


def u1():
    return U("don-thuc-va-da-thuc-nhieu-bien", "S",
             "Nhận biết đơn thức, đa thức nhiều biến; đơn thức đồng dạng; bậc của đơn thức, đa thức; thu gọn đơn thức, đa thức; tính giá trị của đa thức.",
             "Đơn thức và đa thức nhiều biến", "Đơn thức, đa thức",
             "Phiếu bài tập Toán 8: đơn thức, đa thức nhiều biến, bậc của đơn thức, đơn thức đồng dạng, thu gọn, giá trị của đa thức. 100 câu có đáp án.",
             "Bậc của đơn thức = tổng số mũ các biến", "Đơn thức đồng dạng: hệ số khác 0, cùng phần biến.",
             ["Đơn thức là một số, một biến hoặc tích giữa các số và các biến.",
              "Đơn thức đồng dạng có cùng phần biến; cộng, trừ đơn thức đồng dạng thì cộng, trừ hệ số.",
              "Nhân hai đơn thức: nhân hệ số với nhau, nhân các lũy thừa cùng biến (cộng số mũ)."],
             [("Bậc của −3x²y³z", ["2 + 3 + 1 = 6."], "6."),
              ("(2x²y) · (−3xy²)", ["2 · (−3) = −6; x³y³."], "−6x³y³.")],
             [("Bậc của 5x²y³ là 3", "Bậc là tổng các số mũ: 2 + 3 = 5."),
              ("Cộng 3x²y + 2xy² = 5x³y³", "Hai đơn thức không đồng dạng nên không cộng được.")],
             [("Số 7 có phải đơn thức không?", "Có, đó là đơn thức bậc 0."),
              ("Bậc của đa thức là gì?", "Là bậc của hạng tử có bậc cao nhất sau khi thu gọn.")],
             [S("Đơn thức", (mkn(m_don_thuc, "don_thuc"), 20)),
              S("Đơn thức đồng dạng", (mkn(m_don_thuc, "don_thuc"), 20)),
              S("Giá trị của đa thức", (mkn(m_don_thuc, "don_thuc"), 20)),
              S("Cộng, trừ đa thức", (mkn(m_pt_dt8, "pt_dt8"), 20)),
              S("Luyện tập chung", (mkn(m_don_thuc, "don_thuc"), 10), (mkn(m_pt_dt8, "pt_dt8"), 10))])


def u2():
    return U("phep-tinh-voi-da-thuc-nhieu-bien", "S",
             "Thực hiện phép cộng, phép trừ, phép nhân các đa thức nhiều biến; phép chia hết một đa thức cho một đơn thức trong những trường hợp đơn giản.",
             "Cộng, trừ, nhân, chia đa thức nhiều biến", "Phép tính với đa thức",
             "Phiếu bài tập Toán 8: cộng, trừ đa thức nhiều biến, nhân đơn thức với đa thức, nhân hai đa thức, chia đa thức cho đơn thức. 100 câu có đáp án.",
             "A(B + C) = AB + AC", "Chia đa thức cho đơn thức: chia từng hạng tử.",
             ["Nhân đơn thức với đa thức: nhân đơn thức với từng hạng tử của đa thức.",
              "Nhân hai đa thức: nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia, rồi thu gọn.",
              "Chia đa thức cho đơn thức: chia từng hạng tử rồi cộng các kết quả."],
             [("2x(3x − y)", ["2x · 3x − 2x · y."], "6x² − 2xy."),
              ("(x + y)(x − 2y)", ["x² − 2xy + xy − 2y²."], "x² − xy − 2y².")],
             [("Chỉ nhân với hạng tử đầu", "Phải nhân với mọi hạng tử."),
              ("Sai dấu khi nhân với số âm", "(−2x)(x − y) = −2x² + 2xy.")],
             [("Khi nào đa thức chia hết cho đơn thức?", "Khi mọi hạng tử của đa thức chia hết cho đơn thức đó."),
              ("Có cần thu gọn kết quả không?", "Có, luôn cộng các hạng tử đồng dạng.")],
             [S("Nhân đơn thức với đa thức", (mkn(m_pt_dt8, "pt_dt8"), 20)),
              S("Nhân hai đa thức", (mkn(m_pt_dt8, "pt_dt8"), 20)),
              S("Chia đa thức cho đơn thức", (mkn(m_pt_dt8, "pt_dt8"), 20)),
              S("Luyện tập", (mkn(m_pt_dt8, "pt_dt8"), 20)),
              S("Luyện tập chung", (mkn(m_pt_dt8, "pt_dt8"), 20))])


# ------------------------------------------------------------ 3–4. Hằng đẳng thức, nhân tử
def ax(a, v="x"):
    return terms([(a, v)])


def m_hdt():
    k = ri(0, 5)
    a, b = ri(1, 6), ri(1, 9)
    A = ax(a) if a != 1 else "x"
    if k == 0:
        return M("Khai triển: (%s + %d)²" % (A, b), poly([a * a, 2 * a * b, b * b]), [poly([a * a, 0, b * b]), poly([a * a, a * b, b * b]), poly([a * a, -2 * a * b, b * b])],
                 "(A + B)² = A² + 2AB + B².")
    if k == 1:
        return M("Khai triển: (%s − %d)²" % (A, b), poly([a * a, -2 * a * b, b * b]), [poly([a * a, 0, -b * b]), poly([a * a, 2 * a * b, b * b]), poly([a * a, -a * b, b * b])],
                 "(A − B)² = A² − 2AB + B².")
    if k == 2:
        return M("Tính: (%s − %d)(%s + %d)" % (A, b, A, b), poly([a * a, 0, -b * b]), [poly([a * a, 0, b * b]), poly([a * a, -2 * a * b, -b * b]), poly([a, 0, -b])],
                 "(A − B)(A + B) = A² − B².")
    if k == 3:
        s = ch([1, -1])
        return M("Khai triển: (x %s %d)³" % ("+" if s > 0 else "−", b), poly([1, 3 * b * s, 3 * b * b, b ** 3 * s]), [poly([1, 0, 0, b ** 3 * s]), poly([1, 3 * b * s, 3 * b * b * s, b ** 3 * s]), poly([1, b * s, b * b, b ** 3 * s])],
                 "(A %s B)³ = A³ %s 3A²B + 3AB² %s B³." % ("+" if s > 0 else "−", "+" if s > 0 else "−", "+" if s > 0 else "−"))
    if k == 4:
        n = ch([19, 21, 29, 31, 39, 41, 49, 51, 59, 61, 69, 71, 79, 81, 89, 91, 99, 101, 98, 102])
        r = round(n, -1)
        d = n - r
        return M("Tính nhanh: %d²" % n, num(n * n), [num(r * r + d * d), num(r * r + 2 * r * d), num(n * n + 1)],
                 "%d² = (%d %s %d)² = %s %s %s + %d = %s." % (n, r, "+" if d > 0 else "−", abs(d), num(r * r), "+" if d > 0 else "−", num(2 * r * abs(d)), d * d, num(n * n)))
    s = ch([1, -1])
    return M("Viết dưới dạng tích: x³ %s %d" % ("+" if s > 0 else "−", b ** 3), "(x %s %d)(x² %s %dx + %d)" % ("+" if s > 0 else "−", b, "−" if s > 0 else "+", b, b * b),
             ["(x %s %d)(x² %s %dx + %d)" % ("+" if s > 0 else "−", b, "+" if s > 0 else "−", b, b * b), "(x %s %d)³" % ("+" if s > 0 else "−", b), "(x %s %d)(x² + %d)" % ("+" if s > 0 else "−", b, b * b)],
             "A³ %s B³ = (A %s B)(A² %s AB + B²)." % ("+" if s > 0 else "−", "+" if s > 0 else "−", "−" if s > 0 else "+"))


def m_nhan_tu():
    k = ri(0, 3)
    if k == 0:
        g = ri(2, 9)
        a, b = ri(1, 9), ri(1, 9) * ch([1, -1])
        if math.gcd(a, abs(b)) != 1:
            return None
        return M("Phân tích thành nhân tử: %s" % poly([g * a, g * b, 0]), "%dx(%s)" % (g, poly([a, b])), ["%d(%s)" % (g, poly([a, b, 0])) if False else "x(%s)" % poly([g * a, g * b]) if False else "%dx(%s)" % (g, poly([a, -b])),
                                                                                                    "%d(%s)" % (g, poly([a, b])), "x(%s)" % poly([a, g * b])],
                 "Đặt nhân tử chung %dx ra ngoài." % g)
    if k == 1:
        a, b = ri(1, 5), ri(1, 9)
        if math.gcd(a, b) > 1:
            return None
        A = ax(a) if a != 1 else "x"
        return M("Phân tích thành nhân tử: %s" % poly([a * a, 0, -b * b]), "(%s − %d)(%s + %d)" % (A, b, A, b), ["(%s − %d)²" % (A, b), "(%s + %d)²" % (A, b), "(%s − %d)(%s − %d)" % (A, b, A, b) if False else "(%s − %d)(%s + %d)" % (A, b * b, A, 1) if b > 1 else "(%s + %d)(%s + %d)" % (A, b, A, b)],
                 "Dùng hằng đẳng thức A² − B² = (A − B)(A + B).")
    if k == 2:
        a, b = ri(1, 4), ri(1, 9) * ch([1, -1])
        A = ax(a) if a != 1 else "x"
        sg = "+" if b > 0 else "−"
        return M("Phân tích thành nhân tử: %s" % poly([a * a, 2 * a * b, b * b]), "(%s %s %d)²" % (A, sg, abs(b)),
                 ["(%s %s %d)²" % (A, "−" if b > 0 else "+", abs(b)), "(%s − %d)(%s + %d)" % (A, abs(b), A, abs(b)), "(%s %s %d)²" % (A, sg, b * b)],
                 "Dùng hằng đẳng thức (A %s B)² = A² %s 2AB + B²." % (sg, sg))
    a, b = ri(1, 9), ri(1, 9) * ch([1, -1])
    # x² + ax + bx + ab = (x + a)(x + b) nhóm hạng tử: x² + bx + ax + ab
    if a == abs(b):
        return None
    return M("Phân tích thành nhân tử: %s" % terms([(1, "x²"), (b, "x"), (a, "x"), (a * b, "")]),
             "(x %s %d)(x + %d)" % ("+" if b > 0 else "−", abs(b), a), ["(x %s %d)(x − %d)" % ("−" if b > 0 else "+", abs(b), a), "(x + %d)²" % a, "x(x %s %d)" % ("+" if a + b > 0 else "−", abs(a + b))],
             "Nhóm: x(x %s %d) + %d(x %s %d) = (x %s %d)(x + %d)." % ("+" if b > 0 else "−", abs(b), a, "+" if b > 0 else "−", abs(b), "+" if b > 0 else "−", abs(b), a))


def u3():
    return U("hang-dang-thuc-dang-nho", "S",
             "Nhận biết các khái niệm đồng nhất thức, hằng đẳng thức; mô tả và vận dụng các hằng đẳng thức: bình phương của tổng và hiệu, hiệu hai bình phương, lập phương của tổng và hiệu, tổng và hiệu hai lập phương.",
             "Hằng đẳng thức đáng nhớ", "Hằng đẳng thức đáng nhớ",
             "Phiếu bài tập Toán 8: bảy hằng đẳng thức đáng nhớ, bình phương của tổng, hiệu, hiệu hai bình phương, lập phương, tính nhanh. 100 câu có đáp án.",
             "(A + B)² = A² + 2AB + B²", "A² − B² = (A − B)(A + B).",
             ["(A ± B)² = A² ± 2AB + B²; A² − B² = (A − B)(A + B).",
              "(A ± B)³ = A³ ± 3A²B + 3AB² ± B³.",
              "A³ + B³ = (A + B)(A² − AB + B²); A³ − B³ = (A − B)(A² + AB + B²)."],
             [("(2x + 3)²", ["4x² + 12x + 9."], "4x² + 12x + 9."),
              ("99²", ["(100 − 1)² = 10 000 − 200 + 1."], "9801.")],
             [("(a + b)² = a² + b²", "Thiếu hạng tử 2ab."),
              ("(x − 3)² = x² − 9", "Đúng là x² − 6x + 9; x² − 9 là (x − 3)(x + 3).")],
             [("Hằng đẳng thức dùng để làm gì?", "Khai triển nhanh, tính nhẩm và phân tích đa thức thành nhân tử."),
              ("Có cách nhớ dấu của (A − B)³ không?", "Các dấu đan xen: +, −, +, −.")],
             [S("Bình phương của tổng, hiệu", (mkn(m_hdt, "hdt"), 20)),
              S("Hiệu hai bình phương", (mkn(m_hdt, "hdt"), 20)),
              S("Lập phương", (mkn(m_hdt, "hdt"), 20)),
              S("Tính nhanh", (mkn(m_hdt, "hdt"), 20)),
              S("Luyện tập chung", (mkn(m_hdt, "hdt"), 20))])


def u4():
    return U("phan-tich-da-thuc-thanh-nhan-tu", "S",
             "Vận dụng hằng đẳng thức để phân tích đa thức thành nhân tử; phân tích bằng phương pháp đặt nhân tử chung, nhóm hạng tử.",
             "Phân tích đa thức thành nhân tử", "Phân tích thành nhân tử",
             "Phiếu bài tập Toán 8: phân tích đa thức thành nhân tử bằng đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử. 100 câu có đáp án.",
             "Đặt nhân tử chung trước, rồi dùng hằng đẳng thức", "Nhóm hạng tử để xuất hiện nhân tử chung.",
             ["Đặt nhân tử chung: tìm ƯCLN của các hệ số và lũy thừa chung của biến.",
              "Dùng hằng đẳng thức khi đa thức có dạng A² ± 2AB + B², A² − B², A³ ± B³.",
              "Nhóm các hạng tử thích hợp để mỗi nhóm có nhân tử chung."],
             [("6x² − 9x", ["Nhân tử chung 3x."], "3x(2x − 3)."),
              ("x² − 16", ["x² − 4²."], "(x − 4)(x + 4).")],
             [("6x² − 9x = 3(2x² − 3x)", "Chưa hết: còn nhân tử chung x."),
              ("x² + 16 = (x − 4)(x + 4)", "Chỉ hiệu hai bình phương mới phân tích như vậy.")],
             [("Kiểm tra kết quả thế nào?", "Nhân các nhân tử lại, phải được đa thức ban đầu."),
              ("Phân tích thành nhân tử dùng để làm gì?", "Rút gọn phân thức, giải phương trình tích, tính nhanh.")],
             [S("Đặt nhân tử chung", (mkn(m_nhan_tu, "nhan_tu"), 20)),
              S("Dùng hằng đẳng thức", (mkn(m_nhan_tu, "nhan_tu"), 20)),
              S("Nhóm hạng tử", (mkn(m_nhan_tu, "nhan_tu"), 20)),
              S("Luyện tập", (mkn(m_nhan_tu, "nhan_tu"), 20)),
              S("Luyện tập chung", (mkn(m_nhan_tu, "nhan_tu"), 12), (mkn(m_hdt, "hdt"), 8))])


# ------------------------------------------------------------ 5. Tứ giác
def m_tu_giac():
    k = ri(0, 3)
    if k == 0:
        a, b, c = ri(60, 130), ri(60, 130), ri(60, 130)
        d = 360 - a - b - c
        if not 30 <= d <= 170:
            return None
        return M("Tứ giác ABCD có góc A = %d°, góc B = %d°, góc C = %d°. Tính góc D." % (a, b, c), deg(d), [deg(180 - a - b - c + 360) if 180 - a - b - c + 360 != d else deg(d + 10), deg(d - 10), deg(540 - a - b - c) if 540 - a - b - c < 360 else deg(d + 20)],
                 "Tổng bốn góc của tứ giác bằng 360°: D = 360° − %d° = %d°." % (a + b + c, d))
    a = ri(35, 145)
    if a == 90:
        return None
    if k == 1:
        return M("Hình bình hành ABCD có góc A = %d°. Góc B bằng" % a, deg(180 - a), [deg(a), deg(360 - a), deg(90)], "Hai góc kề một cạnh của hình bình hành bù nhau: 180° − %d°." % a)
    if k == 2:
        a = ri(40, 85)
        return M("Hình thang cân ABCD (AB // CD) có góc C = %d°. Góc D bằng" % a, deg(a), [deg(180 - a), deg(90 - a), deg(2 * a)], "Hình thang cân có hai góc kề một đáy bằng nhau: D = C = %d°." % a)
    d1, d2 = ri(3, 12) * 2, ri(3, 12) * 2
    s = math.hypot(d1 / 2, d2 / 2)
    if s != int(s):
        return None
    return M("Hình thoi có hai đường chéo dài %d cm và %d cm. Độ dài cạnh hình thoi là" % (d1, d2), "%d cm" % int(s), ["%d cm" % x for x in ((d1 + d2) // 2, int(s) + 1, d1 * d2 // 4)],
             "Hai đường chéo vuông góc tại trung điểm: cạnh = √(%d² + %d²) = %d cm." % (d1 // 2, d2 // 2, int(s)))


TG8 = [("Tứ giác có các cạnh đối song song là", "Hình bình hành", ["Hình thang cân", "Hình thoi", "Hình chữ nhật"], "Dấu hiệu nhận biết hình bình hành."),
       ("Hình bình hành có một góc vuông là", "Hình chữ nhật", ["Hình thoi", "Hình vuông", "Hình thang cân"], "Dấu hiệu nhận biết hình chữ nhật."),
       ("Hình bình hành có hai cạnh kề bằng nhau là", "Hình thoi", ["Hình chữ nhật", "Hình thang", "Hình vuông"], "Dấu hiệu nhận biết hình thoi."),
       ("Hình chữ nhật có hai đường chéo vuông góc là", "Hình vuông", ["Hình thoi", "Hình bình hành", "Hình thang cân"], "Dấu hiệu nhận biết hình vuông."),
       ("Hình thang có hai đường chéo bằng nhau là", "Hình thang cân", ["Hình bình hành", "Hình thoi", "Hình thang vuông"], "Dấu hiệu nhận biết hình thang cân."),
       ("Hình bình hành có hai đường chéo bằng nhau là", "Hình chữ nhật", ["Hình thoi", "Hình thang cân", "Hình vuông"], "Dấu hiệu nhận biết hình chữ nhật."),
       ("Tứ giác có hai đường chéo cắt nhau tại trung điểm mỗi đường là", "Hình bình hành", ["Hình thang", "Hình thang cân", "Tứ giác bất kì"], "Dấu hiệu nhận biết hình bình hành."),
       ("Hình bình hành có đường chéo là phân giác của một góc là", "Hình thoi", ["Hình chữ nhật", "Hình thang cân", "Hình bình hành bất kì"], "Dấu hiệu nhận biết hình thoi."),
       ("Tổng các góc của một tứ giác bằng", "360°", ["180°", "540°", "270°"], "Chia tứ giác thành hai tam giác: 2 · 180° = 360°.")]


def u5():
    return U("tu-giac", "H",
             "Giải thích định lí tổng các góc của tứ giác; tính chất và dấu hiệu nhận biết hình thang cân, hình bình hành, hình chữ nhật, hình thoi, hình vuông.",
             "Tứ giác và các tứ giác đặc biệt", "Tứ giác",
             "Phiếu bài tập Toán 8: tổng các góc của tứ giác, hình thang cân, hình bình hành, hình chữ nhật, hình thoi, hình vuông, dấu hiệu nhận biết. 100 câu có đáp án.",
             "Tổng bốn góc của tứ giác bằng 360°", "Nắm vững dấu hiệu nhận biết từng loại tứ giác.",
             ["Tổng các góc của một tứ giác bằng 360°.",
              "Hình bình hành: các cạnh đối bằng nhau, các góc đối bằng nhau, hai góc kề một cạnh bù nhau, hai đường chéo cắt nhau tại trung điểm mỗi đường.",
              "Hình thoi có hai đường chéo vuông góc; hình chữ nhật có hai đường chéo bằng nhau; hình vuông có cả hai tính chất."],
             [("A = 80°, B = 100°, C = 70°.", ["D = 360° − 250°."], "110°."),
              ("Hình thoi có đường chéo 6 cm và 8 cm.", ["Cạnh = √(3² + 4²)."], "5 cm.")],
             [("Cho tổng bốn góc là 180°", "Tổng bốn góc là 360°."),
              ("Hình có bốn cạnh bằng nhau là hình vuông", "Mới chỉ là hình thoi; cần thêm một góc vuông.")],
             [("Hình vuông có phải hình chữ nhật không?", "Có, hình vuông vừa là hình chữ nhật vừa là hình thoi."),
              ("Hình thang cân có tâm đối xứng không?", "Không, chỉ có một trục đối xứng.")],
             [S("Tổng các góc của tứ giác", (mkn(m_tu_giac, "tu_giac"), 20)),
              S("Hình bình hành, hình thang cân", (mkn(m_tu_giac, "tu_giac"), 20)),
              S("Dấu hiệu nhận biết", (mkn(bank(TG8), "tg8"), 8), (mkn(m_tu_giac, "tu_giac"), 12)),
              S("Luyện tập", (mkn(m_tu_giac, "tu_giac"), 20)),
              S("Luyện tập chung", (mkn(m_tu_giac, "tu_giac"), 20))])


# ------------------------------------------------------------ 6. Định lí Thalès
def m_thales():
    k = ri(0, 3)
    if k == 0:
        ad, db, ae = ri(2, 12), ri(2, 12), ri(2, 15)
        ec = Fr(ae * db, ad)
        if ec.denominator != 1 or ad == db:
            return None
        return M("Tam giác ABC có DE // BC (D ∈ AB, E ∈ AC), AD = %d cm, DB = %d cm, AE = %d cm. Tính EC." % (ad, db, ae), "%d cm" % ec,
                 ["%s cm" % dz(x) if Fr(x).denominator in (1, 2, 4, 5) else None for x in (Fr(ae * ad, db), ec + 1, Fr(ae + db - ad))], "Định lí Thalès: AD/DB = AE/EC ⇒ EC = %d · %d : %d = %d cm." % (ae, db, ad, ec))
    if k == 1:
        bc = ri(3, 20) * 2
        return M("Tam giác ABC có M, N lần lượt là trung điểm của AB, AC; BC = %d cm. Độ dài MN là" % bc, "%d cm" % (bc // 2), ["%d cm" % x for x in (bc, bc * 2, bc // 2 + 1)],
                 "MN là đường trung bình nên MN = BC : 2 = %d cm." % (bc // 2))
    if k == 2:
        ab, ac, bc = ri(3, 12), ri(3, 12), ri(4, 20)
        if ab == ac or ab + ac <= bc or abs(ab - ac) >= bc:
            return None
        db = Fr(bc * ab, ab + ac)
        try:
            s = dz(db)
        except ValueError:
            return None
        return M("Tam giác ABC có AB = %d cm, AC = %d cm, BC = %d cm. AD là đường phân giác (D ∈ BC). Tính DB." % (ab, ac, bc), "%s cm" % s,
                 ["%s cm" % show(x) for x in (Fr(bc * ac, ab + ac), Fr(bc, 2), db + 1)], "DB/DC = AB/AC = %d/%d ⇒ DB = %d · %d/%d = %s cm." % (ab, ac, bc, ab, ab + ac, s))
    ad, ab, bc = ri(2, 9), 0, ri(4, 30)
    ab = ad + ri(2, 9)
    de = Fr(bc * ad, ab)
    if de.denominator not in (1, 2, 4, 5):
        return None
    return M("Tam giác ABC có DE // BC (D ∈ AB, E ∈ AC), AD = %d cm, AB = %d cm, BC = %d cm. Tính DE." % (ad, ab, bc), "%s cm" % dz(de),
             ["%s cm" % show(x) for x in (Fr(bc * ab, ad), de + 1, Fr(bc * (ab - ad), ab))], "Hệ quả định lí Thalès: DE/BC = AD/AB ⇒ DE = %d · %d/%d = %s cm." % (bc, ad, ab, dz(de)))


def show(x):
    try:
        return dz(x)
    except ValueError:
        return fq(x)


def u6():
    return U("dinh-li-thales-duong-trung-binh", "H",
             "Giải thích định lí Thalès trong tam giác (thuận và đảo); đường trung bình của tam giác; tính chất đường phân giác trong của tam giác; tính độ dài đoạn thẳng.",
             "Định lí Thalès. Đường trung bình. Đường phân giác", "Định lí Thalès",
             "Phiếu bài tập Toán 8: định lí Thalès, hệ quả, đường trung bình của tam giác, tính chất đường phân giác, tính độ dài đoạn thẳng. 100 câu có đáp án.",
             "DE // BC ⇒ AD/DB = AE/EC", "Đường trung bình song song với cạnh thứ ba và bằng nửa cạnh đó.",
             ["Định lí Thalès: nếu DE // BC thì AD/AB = AE/AC và AD/DB = AE/EC.",
              "Đường trung bình nối trung điểm hai cạnh, song song và bằng nửa cạnh thứ ba.",
              "Đường phân giác AD chia cạnh đối diện: DB/DC = AB/AC."],
             [("AD = 2, DB = 3, AE = 4.", ["2/3 = 4/EC."], "EC = 6."),
              ("BC = 10 cm, M, N là trung điểm AB, AC.", ["MN = 10 : 2."], "5 cm.")],
             [("Viết AD/AB = AE/EC", "Hai tỉ số phải cùng kiểu: AD/AB = AE/AC."),
              ("Cho DB/DC = AC/AB", "Đúng là DB/DC = AB/AC.")],
             [("Định lí Thalès dùng ở đâu trong thực tế?", "Đo chiều cao cây, chiều rộng con sông mà không cần đến tận nơi."),
              ("Đường trung bình của tam giác có mấy đường?", "Ba đường, ứng với ba cạnh.")],
             [S("Định lí Thalès", (mkn(m_thales, "thales"), 20)),
              S("Đường trung bình", (mkn(m_thales, "thales"), 20)),
              S("Đường phân giác", (mkn(m_thales, "thales"), 20)),
              S("Luyện tập", (mkn(m_thales, "thales"), 20)),
              S("Luyện tập chung", (mkn(m_thales, "thales"), 20))])


# ------------------------------------------------------------ 7. Dữ liệu
BD8 = [("Để biểu diễn tỉ lệ phần trăm các loại cây trong vườn trường, nên dùng biểu đồ nào?", "Biểu đồ hình quạt tròn", ["Biểu đồ đoạn thẳng", "Biểu đồ tranh", "Bảng số liệu"], "So sánh từng phần với toàn thể: biểu đồ hình quạt tròn."),
       ("Để biểu diễn nhiệt độ trong ngày qua các giờ, nên dùng biểu đồ nào?", "Biểu đồ đoạn thẳng", ["Biểu đồ hình quạt tròn", "Biểu đồ tranh", "Biểu đồ cột kép"], "Theo dõi thay đổi theo thời gian: biểu đồ đoạn thẳng."),
       ("Để so sánh số học sinh nam và nữ của từng lớp, nên dùng biểu đồ nào?", "Biểu đồ cột kép", ["Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ tranh"], "So sánh hai bộ dữ liệu cùng loại: biểu đồ cột kép."),
       ("Dữ liệu «chiều cao của học sinh (cm)» là loại dữ liệu nào?", "Số liệu", ["Không phải số liệu, không thứ tự", "Không phải số liệu, có thứ tự", "Dữ liệu định tính"], "Chiều cao là số đo: số liệu."),
       ("Dữ liệu «món ăn yêu thích» là loại dữ liệu nào?", "Không phải số liệu, không thể sắp thứ tự", ["Số liệu", "Không phải số liệu, có thể sắp thứ tự", "Số liệu rời rạc"], "Tên món ăn không sắp thứ tự được."),
       ("Dữ liệu «mức độ hài lòng: kém, trung bình, khá, tốt» là loại dữ liệu nào?", "Không phải số liệu, có thể sắp thứ tự", ["Số liệu", "Không phải số liệu, không thể sắp thứ tự", "Số liệu liên tục"], "Các mức có thứ tự từ thấp đến cao."),
       ("Muốn tìm hiểu thời gian ngủ của học sinh cả trường, cách thu thập phù hợp là", "Phát phiếu hỏi một nhóm học sinh đại diện", ["Hỏi một bạn thân", "Đoán theo kinh nghiệm", "Chỉ hỏi học sinh lớp mình"], "Mẫu phải đại diện cho cả trường.")]


def u7():
    return U("du-lieu-va-bieu-do", "T",
             "Thu thập, phân loại dữ liệu; chọn dạng biểu đồ phù hợp; chuyển dữ liệu từ dạng biểu diễn này sang dạng khác; phân tích dữ liệu, phát hiện vấn đề và giải quyết.",
             "Thu thập, phân loại và biểu diễn dữ liệu", "Dữ liệu và biểu đồ",
             "Phiếu bài tập Toán 8: phân loại dữ liệu, chọn biểu đồ phù hợp, đọc bảng và biểu đồ, phân tích số liệu. 100 câu có đáp án.",
             "Chọn biểu đồ theo mục đích so sánh", "Quạt tròn: tỉ lệ; đoạn thẳng: xu hướng; cột kép: so sánh hai dãy.",
             ["Phân loại dữ liệu: số liệu hay không phải số liệu; có thể sắp thứ tự hay không.",
              "Biểu đồ hình quạt cho thấy tỉ lệ; biểu đồ đoạn thẳng cho thấy xu hướng theo thời gian; biểu đồ cột (cột kép) để so sánh.",
              "Đọc kĩ đơn vị và tính toán từ số liệu trước khi kết luận."],
             [("Sản lượng 52 rồi 60 nghìn tấn.", ["60 − 52."], "Tăng 8 nghìn tấn."),
              ("Biểu diễn tỉ lệ các loại sách.", ["So sánh phần với toàn thể."], "Biểu đồ hình quạt tròn.")],
             [("Dùng biểu đồ quạt cho số liệu theo thời gian", "Theo thời gian nên dùng biểu đồ đoạn thẳng."),
              ("Kết luận từ mẫu quá nhỏ", "Mẫu cần đủ lớn và đại diện.")],
             [("Vì sao phải kiểm tra tính hợp lí của dữ liệu?", "Dữ liệu sai dẫn đến kết luận sai."),
              ("Một bộ dữ liệu có thể vẽ nhiều loại biểu đồ không?", "Có, nhưng nên chọn loại phù hợp với điều muốn so sánh.")],
             [S("Phân loại dữ liệu, chọn biểu đồ", (mkn(bank(BD8), "bd8"), 7), (mkn(m_bang7, "bang7"), 13)),
              S("Đọc bảng số liệu", (mkn(m_bang7, "bang7"), 20)),
              S("Biểu đồ hình quạt", (mkn(m_quat8, "quat8"), 20)),
              S("Luyện tập", (mkn(m_bang7, "bang7"), 10), (mkn(m_quat8, "quat8"), 10)),
              S("Luyện tập chung", (mkn(m_quat8, "quat8"), 10), (mkn(m_bang7, "bang7"), 10))])


def m_quat8():
    from vn_l5 import m_quat
    return m_quat()


# ------------------------------------------------------------ 8. Phân thức đại số
def m_phan_thuc():
    k = ri(0, 3)
    if k == 0:
        a = ri(-9, 9)
        b = ri(1, 5)
        if a == 0:
            return None
        return M("Điều kiện xác định của phân thức %s là" % fx(poly([ri(1, 5), ri(-9, 9)]), poly([b, -a * b]) if b != 1 else poly([1, -a])), "x ≠ %s" % sn(a),
                 ["x ≠ %s" % sn(-a), "x = %s" % sn(a), "x ≠ 0"], "Mẫu khác 0: %s ≠ 0 ⇒ x ≠ %s." % (poly([b, -a * b]), sn(a)))
    if k == 1:
        a, b = ri(1, 9), ri(1, 9)
        if a == b:
            return None
        return M("Rút gọn phân thức %s" % fx(poly([1, 0, -a * a]), poly([1, a])), poly([1, -a]), [poly([1, a]), poly([1, 0, -a]), poly([1, -a * a])],
                 "x² − %d = (x − %d)(x + %d); chia cả tử và mẫu cho x + %d." % (a * a, a, a, a))
    if k == 2:
        a, b = ri(1, 9), ri(1, 9)
        c = ri(1, 9)
        return M("Tính: %s + %s" % (fx(poly([1, a]), "x + %d" % c), fx(poly([1, b]), "x + %d" % c)), fx(poly([2, a + b]), "x + %d" % c),
                 [fx(poly([2, a + b]), "2x + %d" % (2 * c)), fx(poly([1, a + b]), "x + %d" % c), fx(poly([2, a * b]), "x + %d" % c)], "Cùng mẫu: cộng các tử, giữ nguyên mẫu.")
    a, b = ri(2, 9), ri(2, 9)
    return M("Tính: %s · %s" % (fx("%dx" % a, "x + 1"), fx("x + 1", "%dx²" % b)), fx(str(a), "%dx" % b) if math.gcd(a, b) == 1 else fx(str(a // math.gcd(a, b)), "%sx" % (str(b // math.gcd(a, b)) if b // math.gcd(a, b) != 1 else "")),
             [fx(str(a * b), "x"), fx("%dx" % a, "x + 1"), fx(str(b), "%dx" % a) if a != b else fx("x + 1", "x")], "Nhân tử với tử, mẫu với mẫu rồi rút gọn.")


def u8():
    return U("phan-thuc-dai-so", "S",
             "Nhận biết phân thức đại số, điều kiện xác định, hai phân thức bằng nhau; tính chất cơ bản; rút gọn; thực hiện các phép cộng, trừ, nhân, chia phân thức.",
             "Phân thức đại số và các phép tính", "Phân thức đại số",
             "Phiếu bài tập Toán 8: phân thức đại số, điều kiện xác định, rút gọn phân thức, cộng, trừ, nhân, chia phân thức. 100 câu có đáp án.",
             "Phân thức A/B xác định khi B ≠ 0", "Rút gọn: phân tích tử và mẫu thành nhân tử rồi chia cho nhân tử chung.",
             ["Điều kiện xác định: mẫu thức khác 0.",
              "Rút gọn: phân tích tử và mẫu thành nhân tử, chia cả tử và mẫu cho nhân tử chung.",
              "Cộng, trừ: quy đồng mẫu; nhân: tử nhân tử, mẫu nhân mẫu; chia: nhân với nghịch đảo."],
             [("(x² − 9)/(x + 3)", ["(x − 3)(x + 3)/(x + 3)."], "x − 3."),
              ("ĐKXĐ của 1/(x − 2)", ["x − 2 ≠ 0."], "x ≠ 2.")],
             [("Rút gọn x²/(x + x²) = 1/x", "Phải phân tích mẫu: x(1 + x), được x/(1 + x)."),
              ("Bỏ qua điều kiện xác định", "Kết quả chỉ đúng khi mẫu khác 0.")],
             [("Phân thức khác phân số thế nào?", "Tử và mẫu là đa thức, mẫu khác đa thức 0."),
              ("Có thể rút gọn các hạng tử riêng lẻ không?", "Không, chỉ được chia cho nhân tử chung của cả tử và mẫu.")],
             [S("Điều kiện xác định", (mkn(m_phan_thuc, "phan_thuc"), 20)),
              S("Rút gọn phân thức", (mkn(m_phan_thuc, "phan_thuc"), 20)),
              S("Cộng, trừ phân thức", (mkn(m_phan_thuc, "phan_thuc"), 20)),
              S("Nhân, chia phân thức", (mkn(m_phan_thuc, "phan_thuc"), 20)),
              S("Luyện tập chung", (mkn(m_phan_thuc, "phan_thuc"), 20))])


# ------------------------------------------------------------ 9–10. Phương trình, hàm số bậc nhất
def m_pt_bac_nhat():
    k = ri(0, 1)
    x = ri(-12, 12)
    if k == 0:
        a = ri(-9, 9)
        b = ri(-20, 20)
        if a == 0:
            return None
        c = a * x + b
        return M("Giải phương trình %s = %s" % (poly([a, b]), sn(c)), "x = %s" % sn(x), ["x = %s" % sn(y) for y in (-x, Fr(c + b, a) if (c + b) % a == 0 else x + 1, x + 2) if y != x] + ["x = %s" % sn(x - 1)],
                 "%dx = %s − %s = %s ⇒ x = %s." % (a, sn(c), par(b), sn(c - b), sn(x)))
    if k == 1:
        a, c = ri(-9, 9), ri(-9, 9)
        if a == c or a == 0:
            return None
        b = ri(-20, 20)
        d = a * x + b - c * x
        return M("Giải phương trình %s = %s" % (poly([a, b]), poly([c, d])), "x = %s" % sn(x), ["x = %s" % sn(y) for y in (-x, x + 1, x - 2)],
                 "Chuyển vế: %s = %s ⇒ x = %s." % (poly([a - c, 0]), sn(d - b), sn(x)))
    A, B = two_names()
    t = ri(4, 20)
    s = ri(2, 6)
    return M("Năm nay tuổi mẹ gấp %d lần tuổi %s. Sau %d năm nữa, tổng số tuổi của hai mẹ con là %d. Tính tuổi %s hiện nay." % (s, A, t, (s + 1) * (t // 2 + 6) + 2 * t, A) if False else
             "Tổng số học sinh của hai lớp 8A và 8B là %d. Lớp 8A nhiều hơn lớp 8B %d học sinh. Tính số học sinh lớp 8B." % (2 * (30 + s) + t % 6, t % 6) if t % 6 else None,
             "%d học sinh" % (30 + s), ["%d học sinh" % y for y in (30 + s + t % 6, (2 * (30 + s) + t % 6) // 2 + 1, 30 + s - 1)],
             "Gọi số học sinh lớp 8B là x: x + (x + %d) = %d ⇒ x = %d." % (t % 6, 2 * (30 + s) + t % 6, 30 + s)) if t % 6 else None


def m_pt_bai():
    k = ri(0, 2)
    if k == 0:
        v1, v2 = ri(30, 50), ri(4, 15)
        t = ch([1, 2, 3])
        s = (v1 + v2) * t
        return M("Hai xe khởi hành cùng lúc từ hai địa điểm cách nhau %d km, đi ngược chiều nhau. Xe thứ nhất đi với vận tốc %d km/h, xe thứ hai đi với vận tốc %d km/h. Sau bao lâu hai xe gặp nhau?" % (s, v1, v1 + v2),
                 "%s giờ" % dz(Fr(s, 2 * v1 + v2)), ["%s giờ" % show(Fr(s, v1)), "%s giờ" % show(Fr(s, v2)), "%s giờ" % show(Fr(s, 2 * v1 + v2) + 1)],
                 "Gọi thời gian là x (giờ): %dx + %dx = %d ⇒ x = %s." % (v1, v1 + v2, s, show(Fr(s, 2 * v1 + v2)))) if Fr(s, 2 * v1 + v2).denominator in (1, 2, 4, 5) else None
    if k == 1:
        n, extra = ri(20, 45), ri(2, 8)
        tot = 2 * n + extra
        return M("Tổng số học sinh của hai lớp 8A và 8B là %d. Lớp 8A nhiều hơn lớp 8B %d học sinh. Tính số học sinh lớp 8B." % (tot, extra), "%d học sinh" % n,
                 ["%d học sinh" % y for y in (n + extra, tot // 2, n - 1) if y != n], "Gọi số học sinh lớp 8B là x: x + (x + %d) = %d ⇒ x = %d." % (extra, tot, n))
    w, l = ri(5, 20), 0
    l = w + ri(2, 15)
    p = 2 * (w + l)
    return M("Một mảnh vườn hình chữ nhật có chu vi %d m, chiều dài hơn chiều rộng %d m. Tính chiều rộng." % (p, l - w), "%d m" % w,
             ["%d m" % y for y in (l, p // 4, (p - (l - w)) // 2) if y != w], "Gọi chiều rộng là x: 2(x + x + %d) = %d ⇒ x = %d." % (l - w, p, w))


def m_ham_so():
    a, b = ri(-5, 5), ri(-9, 9)
    if a == 0:
        return None
    k = ri(0, 4)
    f = "y = %s" % poly([a, b])
    if k == 0:
        x = ri(-4, 4)
        return M("Cho hàm số %s. Tính f(%s)." % (f.replace("y =", "f(x) ="), sn(x)), sn(a * x + b), [sn(-a * x + b), sn(a + x + b), sn(a * x - b)], "f(%s) = %s." % (sn(x), sn(a * x + b)))
    if k == 1:
        return M("Hệ số góc của đường thẳng %s là" % f, sn(a), [sn(b), sn(-a), sn(Fr(-b, a)) if Fr(-b, a).denominator == 1 else fq(Fr(-b, a))], "Đường thẳng y = ax + b có hệ số góc a = %s." % sn(a))
    if k == 2:
        xs = [ri(-4, 4) for _ in range(4)]
        good = (xs[0], a * xs[0] + b)
        bad = [(x, a * x + b + ch([1, -1, 2, -3])) for x in xs[1:]]
        P = lambda p: "(%s; %s)" % (sn(p[0]), sn(p[1]))
        return M("Điểm nào sau đây thuộc đồ thị hàm số %s?" % f, P(good), [P(p) for p in bad], "Thay hoành độ: %s · %s + %s = %s." % (sn(a), par(good[0]), par(b), sn(good[1])))
    if k == 3:
        if b % a:
            return None
        return M("Đồ thị hàm số %s cắt trục hoành tại điểm" % f, "(%s; 0)" % sn(-b // a), ["(0; %s)" % sn(b), "(%s; 0)" % sn(b // a), "(%s; 0)" % sn(b)], "y = 0 ⇒ x = %s." % sn(-b // a))
    a2 = a if ri(0, 1) else ri(-5, 5)
    b2 = ri(-9, 9)
    if a2 == 0 or (a2 == a and b2 == b):
        return None
    rel = "Song song" if a2 == a else "Cắt nhau"
    return M("Vị trí tương đối của hai đường thẳng %s và y = %s là" % (f, poly([a2, b2])), rel, [x for x in ("Song song", "Cắt nhau", "Trùng nhau", "Vuông góc") if x != rel and not (x == "Vuông góc")] + (["Vuông góc"] if a * a2 != -1 else []),
             "So sánh hệ số góc: %s." % ("bằng nhau, tung độ gốc khác nhau ⇒ song song" if rel == "Song song" else "khác nhau ⇒ cắt nhau"))


def m_do_thi():
    a, b = ri(-3, 3), ri(-4, 4)
    if a == 0:
        return None
    g = plot([(lambda x, a=a, b=b: a * x + b, "#2b6cb0", "")], (-5, 5, 1), (-6, 6, 1), label="đồ thị hàm số bậc nhất")
    cands = [(a, b), (-a, b), (a, -b) if b else (a, b + 2), (b if b else 1, a)]
    S_ = lambda p: "y = " + poly(list(p))
    return M("Đường thẳng trong hình là đồ thị của hàm số nào?%s" % g, S_((a, b)), [S_(p) for p in cands[1:]], "Đồ thị cắt trục tung tại %s và có hệ số góc %s." % (sn(b), sn(a)))


def u9():
    return U("phuong-trinh-bac-nhat-mot-an", "S",
             "Nhận biết phương trình bậc nhất một ẩn; giải phương trình bậc nhất một ẩn và phương trình đưa được về dạng ax + b = 0; giải bài toán bằng cách lập phương trình.",
             "Phương trình bậc nhất một ẩn", "Phương trình bậc nhất",
             "Phiếu bài tập Toán 8: phương trình bậc nhất một ẩn, quy tắc chuyển vế, nhân với một số, giải bài toán bằng cách lập phương trình. 100 câu có đáp án.",
             "ax + b = 0 (a ≠ 0) có nghiệm x = −b/a", "Chuyển vế đổi dấu; nhân, chia hai vế với cùng một số khác 0.",
             ["Chuyển các hạng tử chứa ẩn sang một vế, các hằng số sang vế kia (nhớ đổi dấu).",
              "Thu gọn rồi chia hai vế cho hệ số của ẩn.",
              "Lập phương trình: chọn ẩn và điều kiện, biểu diễn các đại lượng theo ẩn, lập phương trình, giải và kết luận."],
             [("3x − 5 = 7", ["3x = 12."], "x = 4."),
              ("2x + 3 = x − 4", ["2x − x = −4 − 3."], "x = −7.")],
             [("Chuyển vế không đổi dấu", "3x − 5 = 7 ⇒ 3x = 7 + 5."),
              ("Quên đối chiếu điều kiện của ẩn", "Số học sinh phải là số tự nhiên.")],
             [("Phương trình 0x = 5 có nghiệm không?", "Không có nghiệm."),
              ("Có cần thử lại nghiệm không?", "Nên thay nghiệm vào phương trình để kiểm tra.")],
             [S("Giải phương trình ax + b = c", (mkn(m_pt_bac_nhat, "pt_bn"), 20)),
              S("Phương trình đưa về dạng ax + b = 0", (mkn(m_pt_bac_nhat, "pt_bn"), 20)),
              S("Luyện tập", (mkn(m_pt_bac_nhat, "pt_bn"), 20)),
              S("Giải bài toán bằng cách lập phương trình", (mkn(m_pt_bai, "pt_bai"), 20)),
              S("Luyện tập chung", (mkn(m_pt_bai, "pt_bai"), 10), (mkn(m_pt_bac_nhat, "pt_bn"), 10))])


def u10():
    return U("ham-so-bac-nhat-va-do-thi", "S",
             "Nhận biết hàm số, đồ thị của hàm số; mặt phẳng tọa độ; hàm số bậc nhất y = ax + b; vẽ đồ thị; hệ số góc; vị trí tương đối của hai đường thẳng.",
             "Hàm số bậc nhất và đồ thị", "Hàm số bậc nhất",
             "Phiếu bài tập Toán 8: hàm số, giá trị của hàm số, hàm số bậc nhất y = ax + b, đồ thị, hệ số góc, hai đường thẳng song song, cắt nhau. 100 câu có đáp án.",
             "Đồ thị y = ax + b là một đường thẳng", "Hệ số góc a; cắt trục tung tại điểm (0; b).",
             ["Hàm số bậc nhất y = ax + b (a ≠ 0); đồ thị là đường thẳng cắt trục tung tại (0; b).",
              "Điểm (x₀; y₀) thuộc đồ thị khi y₀ = a · x₀ + b.",
              "Hai đường thẳng y = ax + b và y = a'x + b': song song khi a = a' và b ≠ b'; cắt nhau khi a ≠ a'."],
             [("y = 2x − 3, f(4)", ["2 · 4 − 3."], "5."),
              ("y = 3x + 1 và y = 3x − 2", ["Cùng hệ số góc 3, b khác nhau."], "Song song.")],
             [("Đọc hệ số góc là b", "Hệ số góc là a, hệ số của x."),
              ("Điểm cắt trục hoành là (0; b)", "(0; b) là giao với trục tung; giao với trục hoành có y = 0.")],
             [("Hệ số góc âm thì đồ thị thế nào?", "Đường thẳng đi xuống từ trái sang phải."),
              ("Hàm số bậc nhất dùng ở đâu?", "Tính tiền taxi, tiền điện theo bậc thang đơn giản, quãng đường đều.")],
             [S("Giá trị của hàm số", (mkn(m_ham_so, "ham_so"), 20)),
              S("Đồ thị", (mkn(m_do_thi, "do_thi"), 20)),
              S("Hệ số góc", (mkn(m_ham_so, "ham_so"), 20)),
              S("Vị trí tương đối", (mkn(m_ham_so, "ham_so"), 20)),
              S("Luyện tập chung", (mkn(m_do_thi, "do_thi"), 10), (mkn(m_ham_so, "ham_so"), 10))])


# ------------------------------------------------------------ 11. Xác suất
def m_xs8():
    k = ri(0, 2)
    if k == 0:
        nam, nu = ri(10, 25), ri(10, 25)
        return M("Lớp 8A có %d học sinh nam và %d học sinh nữ. Chọn ngẫu nhiên một học sinh làm lớp trưởng. Xác suất chọn được học sinh nữ là" % (nam, nu), fq(Fr(nu, nam + nu)),
                 [fq(Fr(nam, nam + nu)), fq(Fr(nu, nam)), fq(Fr(1, nam + nu))], "Có %d kết quả đồng khả năng, %d kết quả thuận lợi: %s." % (nam + nu, nu, fq(Fr(nu, nam + nu))))
    if k == 1:
        n = ri(20, 60)
        cond, test = ch([("chia hết cho 3", lambda x: x % 3 == 0), ("chia hết cho 5", lambda x: x % 5 == 0), ("là số chẵn", lambda x: x % 2 == 0), ("là số nguyên tố", lambda x: x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))), ("có chữ số tận cùng là 7", lambda x: x % 10 == 7)])
        c = sum(1 for x in range(1, n + 1) if test(x))
        return M("Một hộp có %d tấm thẻ đánh số từ 1 đến %d. Rút ngẫu nhiên một thẻ. Xác suất rút được thẻ ghi số %s là" % (n, n, cond), fq(Fr(c, n)), [fq(Fr(c + 1, n)), fq(Fr(n - c, n)), fq(Fr(c, n - c)) if n != c else fq(Fr(1, 2))],
                 "Có %d số thỏa mãn trong %d số: %s." % (c, n, fq(Fr(c, n))))
    n = ri(50, 200)
    p = Fr(ri(1, 9), 10)
    return M("Xác suất thực nghiệm của biến cố «hạt giống nảy mầm» là %s. Nếu gieo %d hạt thì ước lượng có khoảng bao nhiêu hạt nảy mầm?" % (dz(p), n * 10), "%d hạt" % (n * 10 * p),
             ["%d hạt" % y for y in (n * 10 * (1 - p), n, n * 10 * p + 10)], "Số hạt ≈ %d · %s = %d." % (n * 10, dz(p), n * 10 * p))


def u11():
    return U("xac-suat-cua-bien-co", "T",
             "Sử dụng tỉ số để mô tả xác suất của một biến cố ngẫu nhiên; mối liên hệ giữa xác suất thực nghiệm và xác suất của biến cố; ước lượng xác suất bằng tần số tương đối.",
             "Xác suất của biến cố. Xác suất thực nghiệm", "Xác suất của biến cố",
             "Phiếu bài tập Toán 8: kết quả thuận lợi, xác suất của biến cố, rút thẻ, chọn học sinh, xác suất thực nghiệm và ước lượng. 100 câu có đáp án.",
             "P(A) = số kết quả thuận lợi : số kết quả có thể", "Thử nhiều lần: xác suất thực nghiệm ≈ xác suất của biến cố.",
             ["Liệt kê hoặc đếm các kết quả có thể (đồng khả năng).",
              "Đếm các kết quả thuận lợi cho biến cố.",
              "P(A) = số kết quả thuận lợi : số kết quả có thể; dùng xác suất thực nghiệm để ước lượng khi số lần thử lớn."],
             [("Thẻ từ 1 đến 20, P(chia hết cho 5)", ["5, 10, 15, 20: 4 thẻ."], "4/20 = 1/5."),
              ("P(nảy mầm) = 0,8; gieo 500 hạt.", ["500 · 0,8."], "Khoảng 400 hạt.")],
             [("Đếm sót số 20 khi đếm số chia hết cho 5", "Liệt kê đủ: 5, 10, 15, 20."),
              ("Cho số 1 là số nguyên tố", "Số 1 không phải số nguyên tố.")],
             [("Vì sao gọi là «ước lượng»?", "Kết quả thực tế có thể lệch chút ít so với tính toán."),
              ("Xác suất thực nghiệm khác xác suất lí thuyết thế nào?", "Thực nghiệm dựa vào kết quả thử; lí thuyết dựa vào đếm các kết quả đồng khả năng.")],
             [S("Chọn ngẫu nhiên", (mkn(m_xs8, "xs8"), 20)),
              S("Rút thẻ", (mkn(m_xs8, "xs8"), 20)),
              S("Xác suất thực nghiệm", (mkn(m_xs8, "xs8"), 20)),
              S("Luyện tập", (mkn(m_xs8, "xs8"), 20)),
              S("Luyện tập chung", (mkn(m_xs8, "xs8"), 20))])


# ------------------------------------------------------------ 12–13. Đồng dạng, Pythagore
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (12, 16, 20), (20, 21, 29), (9, 40, 41), (15, 20, 25), (10, 24, 26), (12, 35, 37)]


def m_dong_dang():
    k = ri(0, 3)
    a, b, c = R_sample(range(3, 15), 3)
    t = Fr(ri(2, 5), ch([1, 2]))
    if k == 0:
        return M("ΔABC ∽ ΔDEF với tỉ số đồng dạng k = %s. Biết AB = %s cm. Tính DE." % (fq(t), show(a * t)), "%d cm" % a, ["%s cm" % show(x) for x in (a * t * t, a * t, a + 1)],
                 "AB/DE = k ⇒ DE = AB : k = %s : %s = %d cm." % (show(a * t), fq(t), a))
    if k == 1:
        return M("ΔABC ∽ ΔMNP, AB = %d cm, BC = %d cm, MN = %s cm. Tính NP." % (a, b, show(a * t)), "%s cm" % show(b * t), ["%s cm" % show(x) for x in (b / t, a * t + b - a, b * t + 1)],
                 "Tỉ số đồng dạng MN/AB = %s ⇒ NP = %d · %s = %s cm." % (fq(t), b, fq(t), show(b * t)))
    if k == 2:
        P = a + b + c
        return M("ΔABC ∽ ΔA'B'C' theo tỉ số k = %s. Chu vi ΔABC là %d cm. Chu vi ΔA'B'C' là" % (fq(1 / t), P), "%s cm" % show(P * t), ["%s cm" % show(x) for x in (P / t, P * t * t, P + t)],
                 "Tỉ số chu vi bằng tỉ số đồng dạng: chu vi ΔA'B'C' = %d : %s = %s cm." % (P, fq(1 / t), show(P * t)))
    S_ = ri(2, 30)
    tt = ri(2, 4)
    return M("ΔABC ∽ ΔDEF theo tỉ số k = %d (ΔABC lớn hơn). Diện tích ΔDEF là %d cm². Diện tích ΔABC là" % (tt, S_), "%d cm²" % (S_ * tt * tt), ["%d cm²" % x for x in (S_ * tt, S_ * tt ** 3, S_ + tt)],
             "Tỉ số diện tích bằng bình phương tỉ số đồng dạng: %d · %d² = %d cm²." % (S_, tt, S_ * tt * tt))


DD8 = [("Hai tam giác có ba cặp cạnh tương ứng tỉ lệ thì", "Đồng dạng (c.c.c)", ["Bằng nhau", "Chưa chắc đồng dạng", "Đồng dạng (g.g)"], "Trường hợp cạnh – cạnh – cạnh."),
       ("Hai tam giác có hai cặp góc tương ứng bằng nhau thì", "Đồng dạng (g.g)", ["Bằng nhau", "Chưa chắc đồng dạng", "Đồng dạng (c.g.c)"], "Trường hợp góc – góc."),
       ("Hai tam giác có hai cặp cạnh tỉ lệ và góc xen giữa bằng nhau thì", "Đồng dạng (c.g.c)", ["Bằng nhau (c.g.c)", "Chưa chắc đồng dạng", "Đồng dạng (g.g)"], "Trường hợp cạnh – góc – cạnh."),
       ("Hai tam giác đều bất kì thì", "Luôn đồng dạng", ["Luôn bằng nhau", "Không đồng dạng", "Chỉ đồng dạng khi cạnh bằng nhau"], "Mọi góc đều bằng 60°."),
       ("Tỉ số diện tích của hai tam giác đồng dạng bằng", "Bình phương tỉ số đồng dạng", ["Tỉ số đồng dạng", "Lập phương tỉ số đồng dạng", "Nghịch đảo tỉ số đồng dạng"], "S'/S = k².")]


def m_pytago():
    a, b, c = ch(TRIPLES)
    m = ch([1, 1, 2, 3]) if c <= 25 else ch([1, 2])
    a, b, c = a * m, b * m, c * m
    k = ri(0, 3)
    if k == 0:
        return M("Tam giác ABC vuông tại A có AB = %d cm, AC = %d cm. Tính BC." % (a, b), "%d cm" % c, ["%d cm" % x for x in (a + b, c + 1, abs(b - a))] + ["%d cm" % (a * b // 2)],
                 "BC² = AB² + AC² = %d + %d = %d ⇒ BC = %d cm." % (a * a, b * b, c * c, c))
    if k == 1:
        return M("Tam giác ABC vuông tại A có BC = %d cm, AB = %d cm. Tính AC." % (c, a), "%d cm" % b, ["%d cm" % x for x in (c - a, b + 1, c + a)] + ["%s cm" % sqrt_s(c * c + a * a)],
                 "AC² = BC² − AB² = %d − %d = %d ⇒ AC = %d cm." % (c * c, a * a, b * b, b))
    if k == 2:
        x, y = ri(1, 12), ri(1, 12)
        n = x * x + y * y
        return M("Tam giác vuông có hai cạnh góc vuông dài %d cm và %d cm. Cạnh huyền dài" % (x, y), "%s cm" % sqrt_s(n), ["%s cm" % sqrt_s(x * x + y * y + 1), "%d cm" % (x + y), "%s cm" % sqrt_s(abs(x * x - y * y)) if x != y else "%d cm" % (2 * x)],
                 "Cạnh huyền = √(%d² + %d²) = √%d%s cm." % (x, y, n, "" if sqrt_s(n) == "√%d" % n else " = " + sqrt_s(n)))
    h = ri(3, 12)
    d = ri(1, 4)
    L = math.hypot(h, d)
    if L != int(L):
        a, b, c = ch(TRIPLES)
        return M("Một chiếc thang dài %d m dựa vào tường, chân thang cách tường %d m. Đầu thang chạm tường ở độ cao bao nhiêu mét?" % (c, a), "%d m" % b, ["%d m" % x for x in (c - a, c + a, b + 1)],
                 "Độ cao = √(%d² − %d²) = %d m." % (c, a, b))
    return None


def u12():
    return U("tam-giac-dong-dang", "H",
             "Mô tả định nghĩa hai tam giác đồng dạng; giải thích các trường hợp đồng dạng của hai tam giác, của hai tam giác vuông; hình đồng dạng; giải bài toán thực tế.",
             "Tam giác đồng dạng", "Tam giác đồng dạng",
             "Phiếu bài tập Toán 8: hai tam giác đồng dạng, tỉ số đồng dạng, các trường hợp đồng dạng, tỉ số chu vi và diện tích. 100 câu có đáp án.",
             "Đồng dạng: góc bằng nhau, cạnh tỉ lệ", "Tỉ số chu vi = k; tỉ số diện tích = k².",
             ["ΔA'B'C' ∽ ΔABC: các góc tương ứng bằng nhau, các cạnh tương ứng tỉ lệ (tỉ số k).",
              "Ba trường hợp: c.c.c, c.g.c, g.g.",
              "Tỉ số chu vi bằng k, tỉ số diện tích bằng k²."],
             [("k = 2, AB = 6 cm (ΔABC ∽ ΔDEF).", ["DE = 6 : 2."], "3 cm."),
              ("k = 3, S nhỏ = 4 cm².", ["S lớn = 4 · 9."], "36 cm².")],
             [("Tỉ số diện tích bằng k", "Tỉ số diện tích bằng k²."),
              ("Ghép sai cặp cạnh tương ứng", "Theo đúng thứ tự đỉnh trong kí hiệu ∽.")],
             [("Hai tam giác bằng nhau có đồng dạng không?", "Có, với tỉ số k = 1."),
              ("Đo chiều cao cái cây bằng đồng dạng thế nào?", "So bóng của cây với bóng của một cây gậy cùng thời điểm.")],
             [S("Tỉ số đồng dạng", (mkn(m_dong_dang, "dong_dang"), 20)),
              S("Các trường hợp đồng dạng", (mkn(bank(DD8), "dd8"), 5), (mkn(m_dong_dang, "dong_dang"), 15)),
              S("Chu vi và diện tích", (mkn(m_dong_dang, "dong_dang"), 20)),
              S("Luyện tập", (mkn(m_dong_dang, "dong_dang"), 20)),
              S("Luyện tập chung", (mkn(m_dong_dang, "dong_dang"), 20))])


def u13():
    return U("dinh-li-pythagore", "H",
             "Giải thích định lí Pythagore và định lí đảo; tính độ dài cạnh trong tam giác vuông; nhận biết tam giác vuông; giải bài toán thực tế.",
             "Định lí Pythagore và ứng dụng", "Định lí Pythagore",
             "Phiếu bài tập Toán 8: định lí Pythagore, tính cạnh huyền, cạnh góc vuông, định lí đảo, bài toán chiếc thang. 100 câu có đáp án.",
             "BC² = AB² + AC² (vuông tại A)", "Định lí đảo: nếu BC² = AB² + AC² thì tam giác vuông tại A.",
             ["Trong tam giác vuông, bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.",
              "Tìm cạnh góc vuông: lấy bình phương cạnh huyền trừ bình phương cạnh góc vuông kia.",
              "Định lí đảo dùng để kiểm tra một tam giác có vuông hay không."],
             [("AB = 6, AC = 8 (vuông tại A).", ["BC² = 36 + 64 = 100."], "BC = 10."),
              ("Thang 5 m, chân cách tường 3 m.", ["√(25 − 9) = 4."], "4 m.")],
             [("BC = AB + AC", "Phải cộng các bình phương rồi khai căn."),
              ("Lấy cạnh góc vuông làm cạnh huyền", "Cạnh huyền đối diện góc vuông và là cạnh lớn nhất.")],
             [("Bộ ba số Pythagore là gì?", "Ba số tự nhiên thỏa a² + b² = c², ví dụ 3, 4, 5."),
              ("Thợ xây kiểm tra góc vuông thế nào?", "Đo 3 m, 4 m trên hai cạnh; nếu đoạn nối dài 5 m thì góc vuông.")],
             [S("Tính cạnh huyền", (mkn(m_pytago, "pytago"), 20)),
              S("Tính cạnh góc vuông", (mkn(m_pytago, "pytago"), 20)),
              S("Luyện tập", (mkn(m_pytago, "pytago"), 20)),
              S("Bài toán thực tế", (mkn(m_pytago, "pytago"), 20)),
              S("Luyện tập chung", (mkn(m_pytago, "pytago"), 20))])


# ------------------------------------------------------------ 14. Hình chóp đều
def m_chop():
    k = ri(0, 3)
    a, d, h = ri(3, 12), ri(4, 15), ri(3, 15)
    if k == 0:
        return M("Hình chóp tứ giác đều có cạnh đáy %d cm, trung đoạn %d cm. Tính diện tích xung quanh." % (a, d), "%s cm²" % num(2 * a * d), ["%s cm²" % num(x) for x in (4 * a * d, a * d, 2 * a * d + a * a)],
                 "Sxq = nửa chu vi đáy · trung đoạn = %d · %d = %s (cm²)." % (2 * a, d, num(2 * a * d)))
    if k == 1:
        if (a * a * h) % 3:
            return None
        return M("Hình chóp tứ giác đều có cạnh đáy %d cm, chiều cao %d cm. Tính thể tích." % (a, h), "%s cm³" % num(a * a * h // 3), ["%s cm³" % num(x) for x in (a * a * h, a * a * h // 2 if (a * a * h) % 2 == 0 else a * a * h + 1, a * h)],
                 "V = 1/3 · S đáy · h = 1/3 · %d · %d = %s (cm³)." % (a * a, h, num(a * a * h // 3)))
    if k == 2:
        if (3 * a * d) % 2:
            return None
        return M("Hình chóp tam giác đều có cạnh đáy %d cm, trung đoạn %d cm. Tính diện tích xung quanh." % (a, d), "%s cm²" % num(3 * a * d // 2), ["%s cm²" % num(x) for x in (3 * a * d, a * d, 3 * a * d // 2 + a)],
                 "Sxq = nửa chu vi đáy · trung đoạn = %s · %d = %s (cm²)." % (dz(Fr(3 * a, 2)), d, num(3 * a * d // 2)))
    S_ = ri(5, 60)
    if (S_ * h) % 3:
        return None
    return M("Hình chóp tam giác đều có diện tích đáy %d cm², chiều cao %d cm. Tính thể tích." % (S_, h), "%s cm³" % num(S_ * h // 3), ["%s cm³" % num(x) for x in (S_ * h, S_ * h // 3 + S_, S_ + h)],
             "V = 1/3 · %d · %d = %s (cm³)." % (S_, h, num(S_ * h // 3)))


CHOP = [("Hình chóp tứ giác đều có mặt đáy là hình gì?", "Hình vuông", ["Hình chữ nhật", "Tam giác đều", "Hình thoi"], "Đáy là hình vuông."),
        ("Các mặt bên của hình chóp tam giác đều là", "Các tam giác cân bằng nhau", ["Các hình vuông", "Các hình chữ nhật", "Các tam giác vuông"], "Mặt bên là các tam giác cân bằng nhau."),
        ("Hình chóp tứ giác đều có bao nhiêu mặt?", "5", ["4", "6", "8"], "1 đáy và 4 mặt bên."),
        ("Hình chóp tam giác đều có bao nhiêu cạnh?", "6", ["4", "5", "8"], "3 cạnh đáy và 3 cạnh bên."),
        ("Trung đoạn của hình chóp đều là", "Đường cao của mặt bên kẻ từ đỉnh", ["Chiều cao của hình chóp", "Cạnh bên", "Đường chéo đáy"], "Trung đoạn là đường cao của mặt bên.")]


def u14():
    return U("hinh-chop-tam-giac-deu-hinh-chop-tu-giac-deu", "H",
             "Mô tả đỉnh, mặt đáy, mặt bên, cạnh bên của hình chóp tam giác đều và hình chóp tứ giác đều; tính diện tích xung quanh, thể tích; giải bài toán thực tế.",
             "Hình chóp tam giác đều, hình chóp tứ giác đều", "Hình chóp đều",
             "Phiếu bài tập Toán 8: hình chóp tam giác đều, hình chóp tứ giác đều, trung đoạn, diện tích xung quanh, thể tích. 100 câu có đáp án.",
             "Sxq = nửa chu vi đáy · trung đoạn", "V = 1/3 · diện tích đáy · chiều cao.",
             ["Hình chóp đều có đáy là đa giác đều, các mặt bên là các tam giác cân bằng nhau.",
              "Diện tích xung quanh = nửa chu vi đáy · trung đoạn.",
              "Thể tích = 1/3 · diện tích đáy · chiều cao."],
             [("Chóp tứ giác đều: cạnh đáy 6 cm, trung đoạn 5 cm.", ["Nửa chu vi đáy 12 cm.", "12 · 5."], "60 cm²."),
              ("Cạnh đáy 6 cm, cao 4 cm.", ["1/3 · 36 · 4."], "48 cm³.")],
             [("Quên nhân 1/3 khi tính thể tích", "Thể tích hình chóp bằng 1/3 lăng trụ cùng đáy, cùng chiều cao."),
              ("Dùng chiều cao thay cho trung đoạn khi tính Sxq", "Sxq dùng trung đoạn (đường cao của mặt bên).")],
             [("Kim tự tháp Ai Cập là hình gì?", "Gần đúng là hình chóp tứ giác đều."),
              ("Trung đoạn và chiều cao khác nhau thế nào?", "Chiều cao đi từ đỉnh vuông góc xuống đáy; trung đoạn nằm trên mặt bên.")],
             [S("Nhận biết hình chóp đều", (mkn(bank(CHOP), "chop_b"), 5), (mkn(m_chop, "chop"), 15)),
              S("Diện tích xung quanh", (mkn(m_chop, "chop"), 20)),
              S("Thể tích", (mkn(m_chop, "chop"), 20)),
              S("Luyện tập", (mkn(m_chop, "chop"), 20)),
              S("Luyện tập chung", (mkn(m_chop, "chop"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
