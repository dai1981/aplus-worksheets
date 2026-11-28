# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 11（SGK Toán 11 Kết nối tri thức với cuộc sống の順）。
Góc lượng giác, công thức lượng giác, hàm số và phương trình lượng giác, dãy số, cấp số cộng, cấp số nhân,
mẫu số liệu ghép nhóm, quan hệ song song, giới hạn, hàm số liên tục, lũy thừa và lôgarit, hàm số mũ và lôgarit,
quan hệ vuông góc, quy tắc tính xác suất, đạo hàm。
"""
import math
from fractions import Fraction as Fr
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, sn, par, fq, dz, pw, sup, poly, terms,
                   lin, rt, surd, sqrt_s, R_sample, MINUS, dong, deg, plot)
from vn_l8 import TRIPLES, show
from vn_l7 import fx, padd, pmul, peval
from vn_l10 import th, iv, C_


def pis(f):
    """Fraction × π → '2π/3' の HTML"""
    f = Fr(f)
    if f == 0:
        return "0"
    s = MINUS if f < 0 else ""
    a = abs(f)
    top = ("" if a.numerator == 1 else str(a.numerator)) + "π"
    if a.denominator == 1:
        return s + top
    return s + fx(top, str(a.denominator))


# 0 ≤ góc < 2π の特別角：度 → (sin, cos)
def sincos(d):
    d %= 360
    base = {0: ("0", "1"), 30: ("1/2", "√3/2"), 45: ("√2/2", "√2/2"), 60: ("√3/2", "1/2"), 90: ("1", "0")}
    if d <= 90:
        return base[d]
    if d <= 180:
        s, c = base[180 - d]
        return s, neg(c)
    if d <= 270:
        s, c = base[d - 180]
        return neg(s), neg(c)
    s, c = base[360 - d]
    return neg(s), c


def neg(s):
    return s if s == "0" else (s[1:] if s.startswith("−") else "−" + s)


ANGLES = [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330, 90, 180, 270]


# ------------------------------------------------------------ 1–3. Lượng giác
def m_goc_lg():
    k = ri(0, 3)
    if k == 0:
        d = ch([15, 18, 20, 30, 36, 45, 60, 72, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330, 360, 540, 720])
        f = Fr(d, 180)
        return M("Đổi %d° sang radian." % d, pis(f), [pis(x) for x in (Fr(d, 360), Fr(180, d) if d else 1, f * 2)], "%d° = %d · π/180 = %s." % (d, d, pis(f)))
    if k == 1:
        f = Fr(ri(1, 23), ch([2, 3, 4, 6, 12]))
        d = f * 180
        if d.denominator != 1:
            return None
        return M("Đổi %s rad sang độ." % pis(f), "%d°" % d, ["%d°" % x for x in (d / 2 if (d / 2).denominator == 1 else d + 30, 2 * d, d + 90) if x != d], "π rad = 180°: %s · 180°/π = %d°." % (pis(f), d))
    if k == 2:
        d = ch(ANGLES)
        fn = ri(0, 1)
        v = sincos(d)[fn]
        allv = sorted({x for a in ANGLES for x in sincos(a)} - {v})
        return M("Giá trị của %s %s là" % (["sin", "cos"][fn], pis(Fr(d, 180))), th(v), [th(x) for x in R_sample(allv, 6)],
                 "%s = %d°; %s %d° = %s." % (pis(Fr(d, 180)), d, ["sin", "cos"][fn], d, th(v)))
    a, b, c = ch(TRIPLES)
    q = ch([2, 3, 4])
    s = Fr(a, c) * (1 if q in (2,) else -1 if q in (3, 4) else 1)
    # sin α = ±a/c ở góc phần tư q; cos α?
    sv = Fr(a, c) if q == 2 else Fr(-a, c)
    cv = Fr(-b, c) if q in (2, 3) else Fr(b, c)
    rng = {2: "π/2 &lt; α &lt; π", 3: "π &lt; α &lt; 3π/2", 4: "3π/2 &lt; α &lt; 2π"}[q]
    return M("Cho sin α = %s với %s. Giá trị của cos α là" % (fq(sv), rng), fq(cv), [fq(-cv), fq(Fr(a, b)), fq(Fr(c, b))],
             "cos²α = 1 − sin²α = %s; ở góc phần tư thứ %s, cos α %s 0 ⇒ cos α = %s." % (fq(Fr(b * b, c * c)), {2: "II", 3: "III", 4: "IV"}[q], "&lt;" if cv < 0 else "&gt;", fq(cv)))


def m_cong_thuc():
    k = ri(0, 4)
    a, b, c = ch(TRIPLES)
    if k == 0:
        cv = Fr(b, c) * ch([1, -1])
        return M("Cho cos α = %s. Tính cos 2α." % fq(cv), fq(2 * cv * cv - 1), [fq(2 * cv), fq(1 - 2 * cv * cv), fq(cv * cv)], "cos 2α = 2cos²α − 1 = %s." % fq(2 * cv * cv - 1))
    if k == 1:
        sv, cv = Fr(a, c) * ch([1, -1]), Fr(b, c) * ch([1, -1])
        return M("Cho sin α = %s, cos α = %s. Tính sin 2α." % (fq(sv), fq(cv)), fq(2 * sv * cv), [fq(sv * cv), fq(2 * sv), fq(cv * cv - sv * sv)], "sin 2α = 2 sin α cos α = %s." % fq(2 * sv * cv))
    if k == 2:
        rows = [("sin 75°", "(√6 + √2)/4", ["(√6 − √2)/4", "(√3 + 1)/2", "√3/4"], "sin(45° + 30°) = sin 45° cos 30° + cos 45° sin 30°."),
                ("cos 75°", "(√6 − √2)/4", ["(√6 + √2)/4", "(√3 − 1)/2", "1/4"], "cos(45° + 30°) = cos 45° cos 30° − sin 45° sin 30°."),
                ("sin 15°", "(√6 − √2)/4", ["(√6 + √2)/4", "(√3 − 1)/2", "1/4"], "sin(45° − 30°) = sin 45° cos 30° − cos 45° sin 30°."),
                ("cos 15°", "(√6 + √2)/4", ["(√6 − √2)/4", "(√3 + 1)/2", "√3/4"], "cos(45° − 30°) = cos 45° cos 30° + sin 45° sin 30°."),
                ("tan 15°", "2 − √3", ["2 + √3", "√3 − 1", "1 − √3/3"], "tan(45° − 30°) = (1 − √3/3)/(1 + √3/3) = 2 − √3."),
                ("tan 75°", "2 + √3", ["2 − √3", "√3 + 1", "1 + √3/3"], "tan(45° + 30°) = 2 + √3."),
                ("cos 105°", "(√2 − √6)/4", ["(√6 + √2)/4", "(√6 − √2)/4", "−1/4"], "cos(60° + 45°) = cos 60° cos 45° − sin 60° sin 45°."),
                ("sin 105°", "(√6 + √2)/4", ["(√6 − √2)/4", "(√2 − √6)/4", "√3/2"], "sin(60° + 45°) = sin 60° cos 45° + cos 60° sin 45°.")]
        q, ans, w, e = ch(rows)
        return M("Tính %s (dùng công thức cộng)." % q, ans, w, e)
    if k == 3 and ri(0, 1):
        (a1, b1, c1), (a2, b2, c2) = R_sample(TRIPLES[:6], 2)
        s1, c1_, s2, c2_ = Fr(a1, c1), Fr(b1, c1), Fr(a2, c2), Fr(b2, c2)
        if ri(0, 1):
            return M("Cho α, β là góc nhọn với sin α = %s, sin β = %s. Tính cos(α + β)." % (fq(s1), fq(s2)), fq(c1_ * c2_ - s1 * s2), [fq(c1_ * c2_ + s1 * s2), fq(s1 * c2_ + c1_ * s2), fq(c1_ + c2_ - 1) if c1_ + c2_ - 1 != c1_ * c2_ - s1 * s2 else fq(c1_ * c2_)],
                     "cos α = %s, cos β = %s; cos(α + β) = cos α cos β − sin α sin β = %s." % (fq(c1_), fq(c2_), fq(c1_ * c2_ - s1 * s2)))
        return M("Cho α, β là góc nhọn với cos α = %s, cos β = %s. Tính sin(α − β)." % (fq(c1_), fq(c2_)), fq(s1 * c2_ - c1_ * s2), [fq(s1 * c2_ + c1_ * s2), fq(c1_ * c2_ + s1 * s2), fq(s1 - s2) if s1 - s2 != s1 * c2_ - c1_ * s2 else fq(s1 * s2)],
                 "sin α = %s, sin β = %s; sin(α − β) = sin α cos β − cos α sin β = %s." % (fq(s1), fq(s2), fq(s1 * c2_ - c1_ * s2)))
    if k == 3:
        a, b, c = ch(TRIPLES)
        sv, cv = Fr(a, c) * ch([1, -1]), Fr(b, c) * ch([1, -1])
        kk = ri(0, 2)
        if kk == 0:
            return M("Cho sin α = %s, cos α = %s. Tính tan 2α." % (fq(sv), fq(cv)), fq(2 * sv * cv / (cv * cv - sv * sv)), [fq(2 * sv / cv), fq(sv / cv), fq((cv * cv - sv * sv) / (2 * sv * cv))],
                     "tan 2α = sin 2α / cos 2α = %s : %s." % (fq(2 * sv * cv), fq(cv * cv - sv * sv)))
        if kk == 1:
            return M("Cho sin α = %s. Tính cos 2α." % fq(sv), fq(1 - 2 * sv * sv), [fq(2 * sv * sv - 1), fq(1 - sv * sv), fq(2 * sv)], "cos 2α = 1 − 2sin²α = %s." % fq(1 - 2 * sv * sv))
        return M("Cho cos α = %s. Tính sin²(α/2)." % fq(cv), fq((1 - cv) / 2), [fq((1 + cv) / 2), fq(1 - cv), fq(cv / 2)], "Hạ bậc: sin²(α/2) = (1 − cos α)/2 = %s." % fq((1 - cv) / 2))
    x = ch([15, 22.5, 75])
    rows = {15: ("2 sin 15° cos 15°", "1/2", ["√3/2", "1", "1/4"], "2 sin 15° cos 15° = sin 30° = 1/2."),
            22.5: ("cos² 22,5° − sin² 22,5°", "√2/2", ["1/2", "√3/2", "1"], "cos²a − sin²a = cos 2a = cos 45° = √2/2."),
            75: ("1 − 2sin² 75°", "−√3/2", ["√3/2", "−1/2", "1/2"], "1 − 2sin²a = cos 2a = cos 150° = −√3/2.")}
    q, ans, w, e = rows[x]
    return M("Rút gọn rồi tính: %s" % q, th(ans), [th(y) for y in w], e)


def m_pt_lg():
    k = ri(0, 3)
    if k == 0:
        fn = ch(["sin", "cos"])
        kk = ri(1, 6)
        f = Fr(2, kk)
        return M("Chu kì của hàm số y = %s %sx là" % (fn, kk if kk > 1 else ""), pis(f), [pis(x) for x in (Fr(1, kk), 2 * f, Fr(2 * kk)) if x != f] + [pis(f / 2)],
                 "Hàm y = %s(kx) có chu kì 2π/|k| = %s." % (fn, pis(f)))
    if k == 1:
        a, b = ri(1, 5), ri(-5, 5)
        fn = ch(["sin", "cos"])
        return M("Tập giá trị của hàm số y = %s %s x %s %d là" % (a if a > 1 else "", fn, "+" if b >= 0 else "−", abs(b)), "[%s; %s]" % (sn(b - a), sn(b + a)),
                 ["[%s; %s]" % (sn(-a), sn(a)), "[%s; %s]" % (sn(b - 1), sn(b + 1)), "[%s; %s]" % (sn(-a - b), sn(a - b)) if b else "[0; %d]" % a],
                 "−1 ≤ %s x ≤ 1 ⇒ %s ≤ y ≤ %s." % (fn, sn(b - a), sn(b + a)))
    if k == 2:
        rows = [("sin x = 1/2", "x = π/6 + k2π hoặc x = 5π/6 + k2π (k ∈ ℤ)", ["x = π/6 + kπ (k ∈ ℤ)", "x = ±π/6 + k2π (k ∈ ℤ)", "x = π/3 + k2π hoặc x = 2π/3 + k2π (k ∈ ℤ)"]),
                ("cos x = 1/2", "x = ±π/3 + k2π (k ∈ ℤ)", ["x = π/3 + kπ (k ∈ ℤ)", "x = π/6 + k2π hoặc x = 5π/6 + k2π (k ∈ ℤ)", "x = ±π/6 + k2π (k ∈ ℤ)"]),
                ("tan x = 1", "x = π/4 + kπ (k ∈ ℤ)", ["x = π/4 + k2π (k ∈ ℤ)", "x = ±π/4 + k2π (k ∈ ℤ)", "x = π/2 + kπ (k ∈ ℤ)"]),
                ("sin x = 0", "x = kπ (k ∈ ℤ)", ["x = k2π (k ∈ ℤ)", "x = π/2 + kπ (k ∈ ℤ)", "x = π/2 + k2π (k ∈ ℤ)"]),
                ("cos x = 0", "x = π/2 + kπ (k ∈ ℤ)", ["x = kπ (k ∈ ℤ)", "x = k2π (k ∈ ℤ)", "x = π/2 + k2π (k ∈ ℤ)"]),
                ("sin x = −1", "x = −π/2 + k2π (k ∈ ℤ)", ["x = π/2 + k2π (k ∈ ℤ)", "x = −π/2 + kπ (k ∈ ℤ)", "x = π + k2π (k ∈ ℤ)"]),
                ("cos x = −1", "x = π + k2π (k ∈ ℤ)", ["x = kπ (k ∈ ℤ)", "x = −π/2 + k2π (k ∈ ℤ)", "x = π + kπ (k ∈ ℤ)"]),
                ("tan x = √3", "x = π/3 + kπ (k ∈ ℤ)", ["x = π/6 + kπ (k ∈ ℤ)", "x = π/3 + k2π (k ∈ ℤ)", "x = ±π/3 + kπ (k ∈ ℤ)"]),
                ("cos x = √2/2", "x = ±π/4 + k2π (k ∈ ℤ)", ["x = π/4 + kπ (k ∈ ℤ)", "x = π/4 + k2π hoặc x = 3π/4 + k2π (k ∈ ℤ)", "x = ±π/3 + k2π (k ∈ ℤ)"]),
                ("sin x = √3/2", "x = π/3 + k2π hoặc x = 2π/3 + k2π (k ∈ ℤ)", ["x = ±π/3 + k2π (k ∈ ℤ)", "x = π/6 + k2π hoặc x = 5π/6 + k2π (k ∈ ℤ)", "x = π/3 + kπ (k ∈ ℤ)"]),
                ("cot x = 1", "x = π/4 + kπ (k ∈ ℤ)", ["x = π/4 + k2π (k ∈ ℤ)", "x = −π/4 + kπ (k ∈ ℤ)", "x = ±π/4 + k2π (k ∈ ℤ)"]),
                ("tan x = −1", "x = −π/4 + kπ (k ∈ ℤ)", ["x = π/4 + kπ (k ∈ ℤ)", "x = −π/4 + k2π (k ∈ ℤ)", "x = 3π/4 + k2π (k ∈ ℤ)"])]
        q, a, w = ch(rows)
        return M("Nghiệm của phương trình %s là" % q, a, w, "Dùng công thức nghiệm của phương trình lượng giác cơ bản.")
    if ri(0, 2):
        kk = ri(2, 5)
        fn, base = ch([("sin", None), ("cos", None), ("tan", None)])
        if fn == "tan":
            al = ch([Fr(1, 4), Fr(1, 3), Fr(1, 6)])
            v = {Fr(1, 4): "1", Fr(1, 3): "√3", Fr(1, 6): "√3/3"}[al]
            ans = "x = %s + k%s (k ∈ ℤ)" % (pis(al / kk), pis(Fr(1, kk)))
            w = ["x = %s + k%s (k ∈ ℤ)" % (pis(al), pis(Fr(1, kk))), "x = %s + kπ (k ∈ ℤ)" % pis(al / kk), "x = %s + kπ (k ∈ ℤ)" % pis(al * kk)]
        elif fn == "cos":
            al = ch([Fr(1, 3), Fr(1, 4), Fr(1, 6)])
            v = {Fr(1, 3): "1/2", Fr(1, 4): "√2/2", Fr(1, 6): "√3/2"}[al]
            ans = "x = ±%s + k%s (k ∈ ℤ)" % (pis(al / kk), pis(Fr(2, kk)))
            w = ["x = ±%s + k2π (k ∈ ℤ)" % pis(al / kk), "x = ±%s + k%s (k ∈ ℤ)" % (pis(al), pis(Fr(2, kk))), "x = %s + k%s (k ∈ ℤ)" % (pis(al / kk), pis(Fr(1, kk)))]
        else:
            al = ch([Fr(1, 2), Fr(-1, 2)])
            v = "1" if al > 0 else "−1"
            ans = "x = %s + k%s (k ∈ ℤ)" % (pis(al / kk), pis(Fr(2, kk)))
            w = ["x = %s + k2π (k ∈ ℤ)" % pis(al / kk), "x = %s + k%s (k ∈ ℤ)" % (pis(al), pis(Fr(2, kk))), "x = %s + k%s (k ∈ ℤ)" % (pis(-al / kk), pis(Fr(2, kk)))]
        return M("Nghiệm của phương trình %s %dx = %s là" % (fn, kk, th(v)), ans, w, "Giải theo t = %dx rồi chia cả nghiệm và chu kì cho %d." % (kk, kk))
    a = ch([2, 3, 4])
    return M("Phương trình sin x = %d có bao nhiêu nghiệm?" % a if ri(0, 1) else "Phương trình cos x = %s có bao nhiêu nghiệm?" % sn(-a), "Vô nghiệm", ["1 nghiệm", "2 nghiệm", "Vô số nghiệm"],
             "Vì −1 ≤ sin x, cos x ≤ 1.")


def u1():
    return U("goc-luong-giac-va-gia-tri-luong-giac", "S",
             "Nhận biết góc lượng giác, số đo theo độ và radian; đường tròn lượng giác; giá trị lượng giác của góc lượng giác; hệ thức cơ bản sin²α + cos²α = 1.",
             "Góc lượng giác. Giá trị lượng giác", "Góc lượng giác",
             "Phiếu bài tập Toán 11: đổi độ sang radian, giá trị lượng giác của góc lượng giác, dấu theo góc phần tư, hệ thức sin²α + cos²α = 1. 100 câu có đáp án.",
             "180° = π rad", "sin²α + cos²α = 1; dấu của cos, sin theo góc phần tư.",
             ["Đổi độ sang radian: nhân với π/180; radian sang độ: nhân với 180/π.",
              "Trên đường tròn lượng giác: cos α là hoành độ, sin α là tung độ của điểm biểu diễn.",
              "Từ sin α tìm cos α: cos²α = 1 − sin²α, chọn dấu theo góc phần tư."],
             [("120° sang radian", ["120 · π/180."], "2π/3."),
              ("sin α = 3/5, π/2 &lt; α &lt; π", ["cos²α = 16/25, cos α &lt; 0."], "cos α = −4/5.")],
             [("Quên xét dấu khi lấy căn", "Góc phần tư II thì cos âm."),
              ("Nhầm π rad = 360°", "π rad = 180°.")],
             [("Vì sao dùng radian?", "Radian làm công thức độ dài cung, đạo hàm của hàm lượng giác gọn hơn."),
              ("Góc lượng giác có thể âm không?", "Có, khi quay theo chiều kim đồng hồ.")],
             [S("Độ và radian", (mkn(m_goc_lg, "goc_lg"), 20)),
              S("Giá trị lượng giác", (mkn(m_goc_lg, "goc_lg"), 20)),
              S("Hệ thức cơ bản", (mkn(m_goc_lg, "goc_lg"), 20)),
              S("Luyện tập", (mkn(m_goc_lg, "goc_lg"), 20)),
              S("Luyện tập chung", (mkn(m_goc_lg, "goc_lg"), 20))])


def u2():
    return U("cong-thuc-luong-giac", "S",
             "Mô tả các phép biến đổi lượng giác cơ bản: công thức cộng, công thức góc nhân đôi, công thức biến đổi tích thành tổng và tổng thành tích.",
             "Công thức lượng giác", "Công thức lượng giác",
             "Phiếu bài tập Toán 11: công thức cộng, công thức nhân đôi, tính sin 75°, cos 15°, tan 15°, rút gọn biểu thức lượng giác. 100 câu có đáp án.",
             "sin 2α = 2 sin α cos α", "cos 2α = cos²α − sin²α = 2cos²α − 1 = 1 − 2sin²α.",
             ["Công thức cộng: sin(a ± b) = sin a cos b ± cos a sin b; cos(a ± b) = cos a cos b ∓ sin a sin b.",
              "Nhân đôi: sin 2a = 2 sin a cos a; cos 2a = 2cos²a − 1 = 1 − 2sin²a.",
              "Viết góc lạ thành tổng, hiệu của các góc đặc biệt: 75° = 45° + 30°."],
             [("cos α = 3/5, cos 2α", ["2 · 9/25 − 1."], "−7/25."),
              ("sin 75°", ["sin 45° cos 30° + cos 45° sin 30°."], "(√6 + √2)/4.")],
             [("cos(a + b) = cos a + cos b", "Dùng công thức cộng: cos a cos b − sin a sin b."),
              ("sin 2a = 2 sin a", "sin 2a = 2 sin a cos a.")],
             [("Có cần nhớ hết công thức?", "Nhớ công thức cộng là đủ để suy ra các công thức khác."),
              ("Công thức hạ bậc là gì?", "cos²a = (1 + cos 2a)/2; sin²a = (1 − cos 2a)/2.")],
             [S("Công thức cộng", (mkn(m_cong_thuc, "cong_thuc"), 20)),
              S("Công thức nhân đôi", (mkn(m_cong_thuc, "cong_thuc"), 20)),
              S("Luyện tập", (mkn(m_cong_thuc, "cong_thuc"), 20)),
              S("Rút gọn biểu thức", (mkn(m_cong_thuc, "cong_thuc"), 20)),
              S("Luyện tập chung", (mkn(m_cong_thuc, "cong_thuc"), 20))])


def u3():
    return U("ham-so-luong-giac-va-phuong-trinh-luong-giac", "S",
             "Nhận biết hàm số chẵn, lẻ, tuần hoàn; các hàm số y = sin x, cos x, tan x, cot x: tập xác định, tập giá trị, chu kì, đồ thị; giải phương trình lượng giác cơ bản.",
             "Hàm số lượng giác. Phương trình lượng giác cơ bản", "Phương trình lượng giác",
             "Phiếu bài tập Toán 11: chu kì, tập giá trị của hàm số lượng giác, phương trình sin x = a, cos x = a, tan x = a, cot x = a. 100 câu có đáp án.",
             "sin x = sin α ⇔ x = α + k2π hoặc x = π − α + k2π", "cos x = cos α ⇔ x = ±α + k2π; tan x = tan α ⇔ x = α + kπ.",
             ["sin, cos có chu kì 2π, tập giá trị [−1; 1]; tan, cot có chu kì π.",
              "sin x = sin α ⇔ x = α + k2π hoặc x = π − α + k2π; cos x = cos α ⇔ x = ±α + k2π.",
              "tan x = tan α ⇔ x = α + kπ; cot x = cot α ⇔ x = α + kπ (k ∈ ℤ)."],
             [("sin x = 1/2", ["sin x = sin π/6."], "x = π/6 + k2π hoặc x = 5π/6 + k2π."),
              ("Chu kì y = cos 3x", ["2π/3."], "2π/3.")],
             [("Viết nghiệm của tan x = 1 với k2π", "tan có chu kì π: x = π/4 + kπ."),
              ("Giải sin x = 2", "Vô nghiệm vì |sin x| ≤ 1.")],
             [("Hàm số y = sin x là chẵn hay lẻ?", "Lẻ, vì sin(−x) = −sin x."),
              ("Dao động nào mô tả bằng hàm lượng giác?", "Sóng âm, dòng điện xoay chiều, con lắc lò xo…")],
             [S("Chu kì, tập giá trị", (mkn(m_pt_lg, "pt_lg"), 20)),
              S("Phương trình sin x = a, cos x = a", (mkn(m_pt_lg, "pt_lg"), 20)),
              S("Phương trình tan x = a, cot x = a", (mkn(m_pt_lg, "pt_lg"), 20)),
              S("Luyện tập", (mkn(m_pt_lg, "pt_lg"), 20)),
              S("Luyện tập chung", (mkn(m_pt_lg, "pt_lg"), 20))])


# ------------------------------------------------------------ 4–5. Dãy số, cấp số
def m_csc():
    k = ri(0, 3)
    u1, d = ri(-10, 15), ri(-6, 8)
    if d == 0:
        return None
    n = ri(5, 30)
    if k == 0:
        return M("Cấp số cộng có u₁ = %s, công sai d = %s. Số hạng u%s bằng" % (sn(u1), sn(d), sub(n)), sn(u1 + (n - 1) * d), [sn(u1 + n * d), sn(u1 * n * d), sn(u1 + (n - 2) * d)],
                 "uₙ = u₁ + (n − 1)d = %s + %d · %s = %s." % (sn(u1), n - 1, par(d), sn(u1 + (n - 1) * d)))
    if k == 1:
        S_ = n * (2 * u1 + (n - 1) * d) // 2
        return M("Cấp số cộng có u₁ = %s, d = %s. Tổng %d số hạng đầu là" % (sn(u1), sn(d), n), sn(S_), [sn(n * (u1 + (n - 1) * d)), sn(S_ + d), sn(n * (2 * u1 + n * d) // 2)],
                 "Sₙ = n(2u₁ + (n − 1)d)/2 = %s." % sn(S_))
    if k == 2:
        a, b = ri(2, 6), ri(-5, 5)
        m = ri(2, 12)
        return M("Cho dãy số uₙ = %s. Số hạng u%s bằng" % (lin(a, b, "n"), sub(m)), sn(a * m + b), [sn(a * (m + 1) + b), sn(a + m + b), sn(a * m - b) if b else sn(a * m + 1)], "Thay n = %d: %s." % (m, sn(a * m + b)))
    u3, u7 = u1 + 2 * d, u1 + 6 * d
    return M("Cấp số cộng có u₃ = %s và u₇ = %s. Công sai d bằng" % (sn(u3), sn(u7)), sn(d), [sn(Fr(u7 - u3, 7 - 3 + 1)) if Fr(u7 - u3, 5).denominator == 1 else sn(-d), sn(u7 - u3), sn(-d)],
             "u₇ − u₃ = 4d ⇒ d = %s : 4 = %s." % (sn(u7 - u3), sn(d)))


def sub(n):
    return "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] for c in str(n))


def m_csn():
    k = ri(0, 3)
    u1, q = ri(-6, 6), ch([2, 3, -2, -3, Fr(1, 2), Fr(-1, 2)])
    if u1 == 0:
        return None
    n = ri(3, 7)
    if k == 0:
        return M("Cấp số nhân có u₁ = %s, công bội q = %s. Số hạng u%s bằng" % (sn(u1), sn(q), sub(n)), sn(u1 * q ** (n - 1)), [sn(u1 * q ** n), sn(u1 + (n - 1) * q), sn(-u1 * q ** (n - 1))],
                 "uₙ = u₁ · qⁿ⁻¹ = %s · %s = %s." % (sn(u1), pw_q(q, n - 1), sn(u1 * q ** (n - 1))))
    if k == 1:
        if q == 1:
            return None
        S_ = u1 * (1 - q ** n) / (1 - q)
        return M("Cấp số nhân có u₁ = %s, q = %s. Tổng %d số hạng đầu là" % (sn(u1), sn(q), n), sn(S_), [sn(u1 * q ** (n - 1)), sn(S_ + u1), sn(u1 * (q ** n - 1))], "Sₙ = u₁(1 − qⁿ)/(1 − q) = %s." % sn(S_))
    if k == 2:
        a = ri(1, 9)
        qq = ri(2, 4)
        return M("Ba số %d; x; %d theo thứ tự lập thành cấp số nhân với x &gt; 0. Giá trị của x là" % (a, a * qq * qq), num(a * qq), [num((a + a * qq * qq) // 2) if (a + a * qq * qq) % 2 == 0 else num(a * qq + 1), num(a * qq * qq // 2) if (a * qq * qq) % 2 == 0 else num(a * qq + 2), num(qq)],
                 "x² = %d · %d = %d ⇒ x = %d." % (a, a * qq * qq, (a * qq) ** 2, a * qq))
    qq = Fr(1, ch([2, 3, 4, 5]))
    u = ri(1, 12)
    return M("Tính tổng của cấp số nhân lùi vô hạn có u₁ = %d, q = %s." % (u, fq(qq)), sn(u / (1 - qq)), [sn(u / (1 + qq)), sn(u * (1 - qq)), sn(u / qq)], "S = u₁/(1 − q) = %d : %s = %s." % (u, fq(1 - qq), sn(u / (1 - qq))))


def pw_q(x, n):
    x = Fr(x)
    s = sn(x)
    if x.denominator != 1 or x < 0:
        s = "(" + s + ")"
    return s + sup(n) if n != 1 else s


def u4():
    return U("day-so-cap-so-cong", "S",
             "Nhận biết dãy số, dãy số tăng, giảm, bị chặn; cấp số cộng, số hạng tổng quát, tổng n số hạng đầu; giải bài toán thực tế.",
             "Dãy số. Cấp số cộng", "Cấp số cộng",
             "Phiếu bài tập Toán 11: dãy số, số hạng tổng quát, cấp số cộng, công sai, số hạng thứ n, tổng n số hạng đầu. 100 câu có đáp án.",
             "uₙ = u₁ + (n − 1)d", "Sₙ = n(u₁ + uₙ)/2.",
             ["Cấp số cộng: mỗi số hạng bằng số hạng đứng trước cộng với công sai d.",
              "Số hạng tổng quát uₙ = u₁ + (n − 1)d.",
              "Tổng n số hạng đầu Sₙ = n(u₁ + uₙ)/2 = n(2u₁ + (n − 1)d)/2."],
             [("u₁ = 3, d = 4, u₁₀", ["3 + 9 · 4."], "39."),
              ("u₁ = 1, d = 2, S₁₀", ["10(2 + 18)/2."], "100.")],
             [("uₙ = u₁ + nd", "Đúng là u₁ + (n − 1)d."),
              ("Quên chia 2 khi tính tổng", "Sₙ = n(u₁ + uₙ)/2.")],
             [("Gauss tính 1 + 2 + … + 100 thế nào?", "Ghép cặp đầu – cuối: 50 cặp, mỗi cặp 101, được 5050."),
              ("Cấp số cộng có trong thực tế?", "Tiền tiết kiệm thêm đều mỗi tháng, số ghế mỗi hàng tăng đều…")],
             [S("Dãy số", (mkn(m_csc, "csc"), 20)),
              S("Số hạng tổng quát", (mkn(m_csc, "csc"), 20)),
              S("Tổng n số hạng đầu", (mkn(m_csc, "csc"), 20)),
              S("Luyện tập", (mkn(m_csc, "csc"), 20)),
              S("Luyện tập chung", (mkn(m_csc, "csc"), 20))])


def u5():
    return U("cap-so-nhan", "S",
             "Nhận biết cấp số nhân, số hạng tổng quát, tổng n số hạng đầu; tổng của cấp số nhân lùi vô hạn; giải bài toán thực tế (lãi kép, tăng trưởng).",
             "Cấp số nhân", "Cấp số nhân",
             "Phiếu bài tập Toán 11: cấp số nhân, công bội, số hạng thứ n, tổng n số hạng đầu, cấp số nhân lùi vô hạn. 100 câu có đáp án.",
             "uₙ = u₁ · qⁿ⁻¹", "Sₙ = u₁(1 − qⁿ)/(1 − q) (q ≠ 1); lùi vô hạn: S = u₁/(1 − q).",
             ["Cấp số nhân: mỗi số hạng bằng số hạng đứng trước nhân với công bội q.",
              "Số hạng tổng quát uₙ = u₁qⁿ⁻¹; ba số a, b, c lập cấp số nhân khi b² = ac.",
              "Tổng Sₙ = u₁(1 − qⁿ)/(1 − q); nếu |q| &lt; 1 thì tổng vô hạn S = u₁/(1 − q)."],
             [("u₁ = 3, q = 2, u₅", ["3 · 2⁴."], "48."),
              ("u₁ = 4, q = 1/2, tổng vô hạn", ["4 : (1 − 1/2)."], "8.")],
             [("uₙ = u₁ · qⁿ", "Số mũ là n − 1."),
              ("Dùng tổng vô hạn khi |q| ≥ 1", "Chỉ dùng khi |q| &lt; 1.")],
             [("Lãi kép liên quan gì?", "Số tiền sau mỗi kì lập thành cấp số nhân với q = 1 + lãi suất."),
              ("0,(3) = 1/3 giải thích thế nào?", "0,3 + 0,03 + … là cấp số nhân lùi vô hạn với u₁ = 0,3; q = 0,1.")],
             [S("Số hạng tổng quát", (mkn(m_csn, "csn"), 20)),
              S("Tổng n số hạng đầu", (mkn(m_csn, "csn"), 20)),
              S("Cấp số nhân lùi vô hạn", (mkn(m_csn, "csn"), 20)),
              S("Luyện tập", (mkn(m_csn, "csn"), 20)),
              S("Luyện tập chung", (mkn(m_csn, "csn"), 20))])


# ------------------------------------------------------------ 6. Mẫu số liệu ghép nhóm
def m_ghep_nhom():
    w = ch([5, 10, 2, 4])
    st = ch([0, 10, 20, 40, 150]) if w in (5, 10) else ch([0, 2, 10, 20])
    k_ = ri(4, 5)
    fs = [ri(2, 12) for _ in range(k_)]
    groups = [(st + i * w, st + (i + 1) * w) for i in range(k_)]
    tbl = "<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr><th>Nhóm</th>%s</tr></thead><tbody><tr><td>Tần số</td>%s</tr></tbody></table>" % (
        "".join("<th>[%d; %d)</th>" % g for g in groups), "".join("<td style='text-align:center'>%d</td>" % f for f in fs))
    n = sum(fs)
    k = ri(0, 3)
    pre = "Cho mẫu số liệu ghép nhóm:%s" % tbl
    if k == 0:
        mean = Fr(sum(f * (a + b) for f, (a, b) in zip(fs, groups)), 2 * n)
        try:
            s = dz(mean)
        except ValueError:
            return None
        return M(pre + " Số trung bình của mẫu số liệu là", s, [show(x) for x in (Fr(sum(a for a, b in groups) * 1, k_) + w / 2 if False else Fr(sum(f * a for f, (a, b) in zip(fs, groups)), n), mean + w, Fr(sum(a + b for a, b in groups), 2 * k_))],
                 "Dùng giá trị đại diện (trung điểm) của mỗi nhóm: x̄ = Σ fᵢxᵢ / n = %s." % s)
    if k == 1:
        j = fs.index(max(fs))
        if fs.count(max(fs)) > 1:
            return None
        return M(pre + " Nhóm chứa mốt của mẫu số liệu là", "[%d; %d)" % groups[j], ["[%d; %d)" % g for g in groups if g != groups[j]], "Nhóm có tần số lớn nhất (%d) chứa mốt." % fs[j])
    if k == 2:
        half = Fr(n, 2)
        cum = 0
        for i, f in enumerate(fs):
            if cum + f >= half:
                break
            cum += f
        return M(pre + " Nhóm chứa trung vị là", "[%d; %d)" % groups[i], ["[%d; %d)" % g for g in groups if g != groups[i]], "n = %d; trung vị ở vị trí thứ n/2 = %s, thuộc nhóm [%d; %d)." % (n, show(half), *groups[i]))
    return M(pre + " Cỡ mẫu là", num(n), [num(n + d) for d in (1, -1, 2, k_)], "Cộng các tần số: %d." % n)


def u6():
    return U("mau-so-lieu-ghep-nhom", "T",
             "Đọc và giải thích mẫu số liệu ghép nhóm; tính số trung bình, trung vị, tứ phân vị, mốt của mẫu số liệu ghép nhóm; ý nghĩa thực tiễn.",
             "Số đặc trưng đo xu thế trung tâm của mẫu số liệu ghép nhóm", "Mẫu số liệu ghép nhóm",
             "Phiếu bài tập Toán 11: mẫu số liệu ghép nhóm, giá trị đại diện, số trung bình, nhóm chứa mốt, nhóm chứa trung vị. 100 câu có đáp án.",
             "Giá trị đại diện = trung điểm của nhóm", "x̄ = Σ fᵢxᵢ / n với xᵢ là giá trị đại diện.",
             ["Giá trị đại diện của nhóm [a; b) là (a + b)/2.",
              "Số trung bình: x̄ = (f₁x₁ + f₂x₂ + …) : n.",
              "Nhóm chứa mốt có tần số lớn nhất; nhóm chứa trung vị chứa vị trí thứ n/2 theo tần số tích lũy."],
             [("[0; 10): 3, [10; 20): 5, [20; 30): 2", ["(5 · 3 + 15 · 5 + 25 · 2) : 10."], "14."),
              ("Nhóm tần số lớn nhất", ["[10; 20) có tần số 5."], "Nhóm chứa mốt [10; 20).")],
             [("Dùng đầu mút trái làm giá trị đại diện", "Dùng trung điểm của nhóm."),
              ("Chia cho số nhóm", "Chia cho cỡ mẫu n.")],
             [("Vì sao ghép nhóm?", "Khi số liệu nhiều và rời rạc, ghép nhóm giúp nhìn tổng quát hơn."),
              ("Số trung bình ghép nhóm có chính xác không?", "Chỉ là giá trị xấp xỉ vì dùng giá trị đại diện.")],
             [S("Đọc bảng ghép nhóm", (mkn(m_ghep_nhom, "ghep_nhom"), 20)),
              S("Số trung bình", (mkn(m_ghep_nhom, "ghep_nhom"), 20)),
              S("Mốt và trung vị", (mkn(m_ghep_nhom, "ghep_nhom"), 20)),
              S("Luyện tập", (mkn(m_ghep_nhom, "ghep_nhom"), 20)),
              S("Luyện tập chung", (mkn(m_ghep_nhom, "ghep_nhom"), 20))])


# ------------------------------------------------------------ 7, 12. Quan hệ song song, vuông góc
SS11 = [("Qua ba điểm không thẳng hàng xác định được bao nhiêu mặt phẳng?", "Một mặt phẳng", ["Hai mặt phẳng", "Vô số mặt phẳng", "Không có mặt phẳng nào"], "Ba điểm không thẳng hàng xác định duy nhất một mặt phẳng."),
        ("Hai đường thẳng không có điểm chung và không cùng nằm trong một mặt phẳng gọi là", "Hai đường thẳng chéo nhau", ["Hai đường thẳng song song", "Hai đường thẳng cắt nhau", "Hai đường thẳng trùng nhau"], "Định nghĩa hai đường thẳng chéo nhau."),
        ("Đường thẳng a song song với mặt phẳng (P) khi", "a và (P) không có điểm chung", ["a có đúng một điểm chung với (P)", "a nằm trong (P)", "a vuông góc với (P)"], "Định nghĩa đường thẳng song song với mặt phẳng."),
        ("Nếu đường thẳng a không nằm trong (P) và song song với một đường thẳng trong (P) thì", "a song song với (P)", ["a cắt (P)", "a nằm trong (P)", "a vuông góc với (P)"], "Dấu hiệu đường thẳng song song với mặt phẳng."),
        ("Hai mặt phẳng song song khi", "Một mặt phẳng chứa hai đường thẳng cắt nhau cùng song song với mặt phẳng kia", ["Chúng có một điểm chung", "Chứa hai đường thẳng song song", "Chúng cùng vuông góc với một đường thẳng cắt nhau"], "Dấu hiệu hai mặt phẳng song song."),
        ("Hình chóp tứ giác S.ABCD có mấy mặt bên?", "4", ["5", "3", "6"], "Các mặt bên SAB, SBC, SCD, SDA."),
        ("Hình lăng trụ có các cạnh bên như thế nào?", "Song song và bằng nhau", ["Cắt nhau tại một điểm", "Vuông góc với nhau", "Chéo nhau"], "Tính chất hình lăng trụ."),
        ("Hình hộp có bao nhiêu mặt là hình bình hành?", "6", ["4", "2", "8"], "Mọi mặt của hình hộp là hình bình hành."),
        ("Phép chiếu song song biến hai đường thẳng song song thành", "Hai đường thẳng song song hoặc trùng nhau", ["Hai đường thẳng cắt nhau", "Hai đường thẳng chéo nhau", "Một điểm"], "Tính chất phép chiếu song song."),
        ("Giao tuyến của hai mặt phẳng phân biệt có điểm chung là", "Một đường thẳng", ["Một điểm", "Hai đường thẳng", "Một đoạn thẳng"], "Hai mặt phẳng phân biệt có điểm chung thì cắt nhau theo một đường thẳng.")]

VG11 = [("Đường thẳng a vuông góc với mặt phẳng (P) khi a vuông góc với", "Hai đường thẳng cắt nhau nằm trong (P)", ["Một đường thẳng nằm trong (P)", "Hai đường thẳng song song nằm trong (P)", "Mọi đường thẳng không nằm trong (P)"], "Điều kiện đường thẳng vuông góc với mặt phẳng."),
        ("Hai mặt phẳng vuông góc khi", "Mặt phẳng này chứa một đường thẳng vuông góc với mặt phẳng kia", ["Chúng không có điểm chung", "Chúng chứa hai đường thẳng vuông góc", "Chúng cắt nhau"], "Điều kiện hai mặt phẳng vuông góc."),
        ("Góc giữa hai đường thẳng có số đo trong khoảng", "Từ 0° đến 90°", ["Từ 0° đến 180°", "Từ 90° đến 180°", "Từ 0° đến 360°"], "Góc giữa hai đường thẳng không vượt quá 90°."),
        ("Góc giữa đường thẳng và mặt phẳng là góc giữa đường thẳng đó và", "Hình chiếu của nó trên mặt phẳng", ["Một đường thẳng bất kì trong mặt phẳng", "Pháp tuyến của mặt phẳng", "Giao tuyến bất kì"], "Định nghĩa góc giữa đường thẳng và mặt phẳng."),
        ("Thể tích khối chóp bằng", "1/3 · diện tích đáy · chiều cao", ["Diện tích đáy · chiều cao", "1/2 · diện tích đáy · chiều cao", "3 · diện tích đáy · chiều cao"], "V = 1/3 · S · h."),
        ("Thể tích khối lăng trụ bằng", "Diện tích đáy · chiều cao", ["1/3 · diện tích đáy · chiều cao", "Chu vi đáy · chiều cao", "1/2 · diện tích đáy · chiều cao"], "V = S · h."),
        ("Hình chóp S.ABCD có SA ⊥ (ABCD). Khi đó SA vuông góc với", "Mọi đường thẳng nằm trong (ABCD)", ["Chỉ AB", "Chỉ AC", "Đường thẳng SC"], "Đường thẳng vuông góc với mặt phẳng thì vuông góc với mọi đường thẳng nằm trong mặt phẳng đó."),
        ("Khoảng cách giữa hai mặt phẳng song song bằng", "Khoảng cách từ một điểm bất kì của mặt phẳng này đến mặt phẳng kia", ["Độ dài giao tuyến", "0", "Khoảng cách giữa hai điểm bất kì"], "Định nghĩa khoảng cách giữa hai mặt phẳng song song.")]


def m_ss11():
    a = ri(2, 20) * 2
    k = ri(0, 1)
    if k == 0:
        return M("Hình chóp S.ABCD có đáy là hình bình hành, AB = %d cm. M, N lần lượt là trung điểm của SA, SB. Độ dài MN là" % a, "%d cm" % (a // 2), ["%d cm" % x for x in (a, 2 * a, a // 2 + 1)],
                 "MN là đường trung bình của tam giác SAB nên MN // AB và MN = AB : 2 = %d cm." % (a // 2))
    if ri(0, 2) == 0:
        n = ri(3, 10)
        kind = ri(0, 2)
        if kind == 0:
            return M("Hình chóp có đáy là đa giác %d cạnh có bao nhiêu cạnh?" % n, num(2 * n), [num(x) for x in (n + 1, 3 * n, 2 * n + 1)], "%d cạnh đáy và %d cạnh bên." % (n, n))
        if kind == 1:
            return M("Hình lăng trụ có đáy là đa giác %d cạnh có bao nhiêu mặt?" % n, num(n + 2), [num(x) for x in (n, n + 1, 2 * n)], "%d mặt bên và 2 mặt đáy." % n)
        return M("Hình lăng trụ có đáy là đa giác %d cạnh có bao nhiêu đỉnh?" % n, num(2 * n), [num(x) for x in (n, n + 2, 3 * n)], "Mỗi đáy có %d đỉnh." % n)
    if ri(0, 1):
        a, b = ri(2, 15), ri(2, 15)
        return M("Hình chóp S.ABCD có đáy là hình thang, AB // CD, AB = %d cm, CD = %d cm. Giao tuyến của (SAB) và (SCD) là đường thẳng d qua S. Khẳng định nào đúng?" % (a, b),
                 "d song song với AB và CD", ["d cắt AB", "d vuông góc với AB", "d chéo với AB"], "Hai mặt phẳng chứa hai đường thẳng song song thì giao tuyến song song với hai đường thẳng đó.") if a != b else None
    p, q = ri(1, 4), ri(5, 9)
    return M("Hình lăng trụ ABC.A'B'C' có cạnh bên AA' = %d cm. Độ dài cạnh bên CC' là" % (p * q), "%d cm" % (p * q), ["%d cm" % x for x in (p * q * 2, p * q // 2 if (p * q) % 2 == 0 else p * q + 1, p + q)],
             "Các cạnh bên của hình lăng trụ song song và bằng nhau.")


def m_vg11():
    k = ri(0, 3)
    if k == 0:
        a = ri(1, 9)
        g = ch([(1, "45°"), (3, "60°")])
        # SA = a√g, AB = a ⇒ tan = √g
        return M("Hình chóp S.ABC có SA ⊥ (ABC), SA = %s cm, AB = %d cm. Góc giữa đường thẳng SB và mặt phẳng (ABC) bằng" % (surd(a, g[0]), a), g[1],
                 [x for x in ("30°", "45°", "60°", "90°") if x != g[1]], "Hình chiếu của SB là AB; tan(SBA) = SA/AB = %s ⇒ góc %s." % ("1" if g[0] == 1 else "√3", g[1]))
    if k == 1:
        a, b, c = ch(TRIPLES)
        return M("Hình chóp S.ABC có SA ⊥ (ABC), SA = %d cm, AB = %d cm. Độ dài SB là" % (a, b), "%d cm" % c, ["%d cm" % x for x in (a + b, abs(b - a), c + 1)], "SA ⊥ AB nên SB = √(SA² + AB²) = %d cm." % c)
    if k == 2:
        a, h = ri(2, 9), ri(2, 12)
        if (a * a * h) % 3:
            return None
        return M("Hình chóp S.ABCD có đáy là hình vuông cạnh %d cm, SA ⊥ (ABCD), SA = %d cm. Thể tích khối chóp là" % (a, h), "%d cm³" % (a * a * h // 3), ["%d cm³" % x for x in (a * a * h, a * h, a * a * h // 3 + a)],
                 "V = 1/3 · %d · %d = %d cm³." % (a * a, h, a * a * h // 3))
    a, b, h = ri(2, 9), ri(2, 9), ri(2, 12)
    return M("Khối lăng trụ đứng có đáy là hình chữ nhật kích thước %d cm × %d cm, chiều cao %d cm. Thể tích là" % (a, b, h), "%d cm³" % (a * b * h), ["%d cm³" % x for x in (a * b * h // 3 if (a * b * h) % 3 == 0 else a * b * h + 1, 2 * (a + b) * h, a * b + h)],
             "V = S đáy · h = %d · %d = %d cm³." % (a * b, h, a * b * h))


def u7():
    return U("quan-he-song-song-trong-khong-gian", "H",
             "Nhận biết điểm, đường thẳng, mặt phẳng trong không gian; hình chóp, hình tứ diện; hai đường thẳng song song, chéo nhau; đường thẳng song song với mặt phẳng; hai mặt phẳng song song; hình lăng trụ, hình hộp; phép chiếu song song.",
             "Quan hệ song song trong không gian", "Quan hệ song song",
             "Phiếu bài tập Toán 11: điểm, đường thẳng, mặt phẳng trong không gian, hai đường thẳng chéo nhau, đường thẳng song song với mặt phẳng, hình lăng trụ. 100 câu có đáp án.",
             "a // b, b ⊂ (P), a ⊄ (P) ⇒ a // (P)", "Hai đường thẳng chéo nhau: không cùng nằm trong một mặt phẳng.",
             ["Ba điểm không thẳng hàng xác định một mặt phẳng.",
              "Hai đường thẳng trong không gian có thể cắt nhau, song song, trùng nhau hoặc chéo nhau.",
              "Tìm giao tuyến: tìm hai điểm chung của hai mặt phẳng (hoặc một điểm chung và phương song song)."],
             [("M, N là trung điểm SA, SB.", ["MN là đường trung bình."], "MN // AB, MN = AB/2."),
              ("Cạnh bên lăng trụ", ["Song song và bằng nhau."], "AA' = BB' = CC'.")],
             [("Cho hai đường thẳng không cắt nhau thì song song", "Trong không gian chúng có thể chéo nhau."),
              ("Cho giao tuyến của hai mặt phẳng là một điểm", "Hai mặt phẳng phân biệt có điểm chung thì cắt nhau theo một đường thẳng.")],
             [("Tứ diện có bao nhiêu mặt?", "4 mặt, đều là tam giác."),
              ("Bóng nắng của cột song song là gì?", "Hình ảnh của phép chiếu song song.")],
             [S("Điểm, đường thẳng, mặt phẳng", (mkn(bank(SS11[:5]), "ss11a"), 5), (mkn(m_ss11, "ss11"), 15)),
              S("Hai đường thẳng song song", (mkn(m_ss11, "ss11"), 20)),
              S("Song song với mặt phẳng", (mkn(bank(SS11[5:]), "ss11b"), 5), (mkn(m_ss11, "ss11"), 15)),
              S("Luyện tập", (mkn(m_ss11, "ss11"), 20)),
              S("Luyện tập chung", (mkn(m_ss11, "ss11"), 20))])


def u12():
    return U("quan-he-vuong-goc-trong-khong-gian", "H",
             "Nhận biết góc giữa hai đường thẳng, đường thẳng vuông góc với mặt phẳng, hai mặt phẳng vuông góc; góc giữa đường thẳng và mặt phẳng; khoảng cách; thể tích khối chóp, khối lăng trụ.",
             "Quan hệ vuông góc trong không gian", "Quan hệ vuông góc",
             "Phiếu bài tập Toán 11: đường thẳng vuông góc với mặt phẳng, góc giữa đường thẳng và mặt phẳng, khoảng cách, thể tích khối chóp, khối lăng trụ. 100 câu có đáp án.",
             "a ⊥ hai đường cắt nhau trong (P) ⇒ a ⊥ (P)", "V chóp = 1/3 · S · h; V lăng trụ = S · h.",
             ["Đường thẳng vuông góc với mặt phẳng khi vuông góc với hai đường thẳng cắt nhau nằm trong mặt phẳng đó.",
              "Góc giữa đường thẳng và mặt phẳng là góc giữa đường thẳng và hình chiếu của nó.",
              "Thể tích: khối chóp V = 1/3 Sh; khối lăng trụ V = Sh."],
             [("SA ⊥ (ABC), SA = AB.", ["tan(SBA) = 1."], "Góc (SB, (ABC)) = 45°."),
              ("Chóp đáy vuông cạnh 3, cao 4", ["1/3 · 9 · 4."], "12.")],
             [("Lấy góc giữa SB và một cạnh bất kì của đáy", "Phải dùng hình chiếu của SB trên đáy."),
              ("Quên 1/3 khi tính thể tích khối chóp", "V chóp = 1/3 · S · h.")],
             [("Vì sao cột nhà phải vuông góc với nền?", "Để chịu lực tốt và nhà không nghiêng."),
              ("Khoảng cách từ điểm đến mặt phẳng là gì?", "Độ dài đoạn vuông góc kẻ từ điểm đó đến mặt phẳng.")],
             [S("Đường thẳng vuông góc với mặt phẳng", (mkn(bank(VG11[:4]), "vg11a"), 4), (mkn(m_vg11, "vg11"), 16)),
              S("Góc giữa đường thẳng và mặt phẳng", (mkn(m_vg11, "vg11"), 20)),
              S("Thể tích khối chóp, lăng trụ", (mkn(bank(VG11[4:]), "vg11b"), 4), (mkn(m_vg11, "vg11"), 16)),
              S("Luyện tập", (mkn(m_vg11, "vg11"), 20)),
              S("Luyện tập chung", (mkn(m_vg11, "vg11"), 20))])


# ------------------------------------------------------------ 8–9. Giới hạn, liên tục
def m_gioi_han():
    k = ri(0, 3)
    if k == 0:
        a, b, c, d = ri(1, 9) * ch([1, -1]), ri(-9, 9), ri(1, 9), ri(-9, 9)
        return M("Tính lim %s" % fx(lin(a, b, "n"), lin(c, d, "n")), fq(Fr(a, c)), [fq(Fr(b, d)) if d and Fr(b, d) != Fr(a, c) else fq(Fr(a + 1, c)), fq(Fr(a, c) + 1), "+∞"],
                 "Chia cả tử và mẫu cho n: lim = %s." % fq(Fr(a, c)))
    if k == 1:
        a = ri(-9, 9)
        return M("Tính lim<sub>x→%s</sub> %s" % (sn(a), fx(poly([1, 0, -a * a]), poly([1, -a]))), sn(2 * a), [sn(a), "0", sn(a * a)] if a else ["1", sn(2), "+∞"],
                 "%s = (%s)(%s); rút gọn được %s → %s." % (poly([1, 0, -a * a]), poly([1, -a]), poly([1, a]), poly([1, a]), sn(2 * a)))
    if k == 2:
        cs = [ri(-5, 5) for _ in range(3)]
        x0 = ri(-3, 3)
        if cs[0] == 0:
            return None
        return M("Tính lim<sub>x→%s</sub> (%s)" % (sn(x0), poly(cs)), sn(peval(cs, x0)), [sn(peval(cs, -x0)) if peval(cs, -x0) != peval(cs, x0) else sn(peval(cs, x0) + 1), "0", sn(peval(cs, x0) + cs[0])],
                 "Hàm đa thức liên tục: thay x = %s được %s." % (sn(x0), sn(peval(cs, x0))))
    a = ri(1, 9) * ch([1, -1])
    return M("Tính lim<sub>x→+∞</sub> %s" % fx(poly([a, ri(-9, 9), ri(-9, 9)]), poly([ri(1, 5), 0, ri(1, 9)])) if False else "Tính lim<sub>x→+∞</sub> (%s)" % poly([a, ri(-9, 9), ri(-9, 9)]),
             "+∞" if a > 0 else "−∞", ["−∞" if a > 0 else "+∞", "0", sn(a)], "Bậc cao nhất có hệ số %s %s 0 nên giới hạn là %s." % (sn(a), "&gt;" if a > 0 else "&lt;", "+∞" if a > 0 else "−∞"))


def m_lien_tuc():
    k = ri(0, 2)
    a = ri(-9, 9)
    if k == 0:
        return M("Cho hàm số f(x) = %s nếu x ≠ %s và f(%s) = m. Tìm m để f liên tục tại x = %s." % (fx(poly([1, 0, -a * a]), poly([1, -a])), sn(a), sn(a), sn(a)), "m = %s" % sn(2 * a),
                 ["m = %s" % sn(x) for x in (a, 0, a * a, -2 * a) if x != 2 * a][:3], "lim<sub>x→%s</sub> f(x) = %s nên m = %s." % (sn(a), sn(2 * a), sn(2 * a)))
    if k == 1:
        p, q = sorted(R_sample(range(-9, 10), 2))
        return M("Hàm số y = %s gián đoạn tại những điểm nào?" % fx(poly([1, ri(-5, 5)]), poly([1, -(p + q), p * q])), "x = %s và x = %s" % (sn(p), sn(q)),
                 ["x = %s và x = %s" % (sn(-q), sn(-p)), "x = %s" % sn(p), "Không có điểm gián đoạn"], "Mẫu bằng 0 khi x = %s hoặc x = %s." % (sn(p), sn(q)))
    b = ri(-9, 9)
    c = ri(-5, 5)
    # f(x) = x + b (x ≤ a), = 2x + m (x > a)  ⇒ a + b = 2a + m ⇒ m = b − a
    return M("Cho f(x) = %s khi x ≤ %s và f(x) = 2x + m khi x &gt; %s. Tìm m để f liên tục tại x = %s." % (lin(1, b), sn(a), sn(a), sn(a)), "m = %s" % sn(b - a),
             ["m = %s" % sn(x) for x in (a + b, b, a - b) if x != b - a] + ["m = %s" % sn(b - a + 1)], "Cần %s + %s = 2 · %s + m ⇒ m = %s." % (sn(a), par(b), par(a), sn(b - a)))


def u8():
    return U("gioi-han-cua-day-so-va-ham-so", "S",
             "Nhận biết giới hạn của dãy số, giới hạn hữu hạn và vô cực; tổng của cấp số nhân lùi vô hạn; giới hạn của hàm số tại một điểm, một phía, tại vô cực; các quy tắc tính giới hạn.",
             "Giới hạn của dãy số và hàm số", "Giới hạn",
             "Phiếu bài tập Toán 11: giới hạn của dãy số dạng phân thức, giới hạn hàm số tại một điểm, khử dạng 0/0, giới hạn tại vô cực. 100 câu có đáp án.",
             "Dạng ∞/∞: chia cho lũy thừa cao nhất", "Dạng 0/0: phân tích nhân tử rồi rút gọn.",
             ["lim (an + b)/(cn + d) = a/c: chia cả tử và mẫu cho n.",
              "Hàm đa thức, phân thức xác định tại x₀: lim<sub>x→x₀</sub> f(x) = f(x₀).",
              "Dạng 0/0: phân tích tử và mẫu thành nhân tử, rút gọn nhân tử chung rồi thay x₀."],
             [("lim (2n + 1)/(3n − 5)", ["Chia cho n."], "2/3."),
              ("lim<sub>x→3</sub> (x² − 9)/(x − 3)", ["= lim (x + 3)."], "6.")],
             [("Thay trực tiếp x = 3 được 0/0 rồi kết luận bằng 0", "0/0 là dạng vô định, phải rút gọn."),
              ("lim (2n + 1)/(3n − 5) = 1/(−5)", "Lấy tỉ số hệ số của n: 2/3.")],
             [("Dạng vô định là gì?", "Các dạng 0/0, ∞/∞, ∞ − ∞, 0 · ∞ chưa thể kết luận ngay."),
              ("Giới hạn một phía dùng khi nào?", "Khi hàm số có biểu thức khác nhau ở hai phía của x₀.")],
             [S("Giới hạn của dãy số", (mkn(m_gioi_han, "gioi_han"), 20)),
              S("Giới hạn hàm số tại một điểm", (mkn(m_gioi_han, "gioi_han"), 20)),
              S("Dạng 0/0", (mkn(m_gioi_han, "gioi_han"), 20)),
              S("Giới hạn tại vô cực", (mkn(m_gioi_han, "gioi_han"), 20)),
              S("Luyện tập chung", (mkn(m_gioi_han, "gioi_han"), 20))])


def u9():
    return U("ham-so-lien-tuc", "S",
             "Nhận biết hàm số liên tục tại một điểm, trên một khoảng, một đoạn; tính liên tục của các hàm số sơ cấp; tìm tham số để hàm số liên tục; ứng dụng chứng minh phương trình có nghiệm.",
             "Hàm số liên tục", "Hàm số liên tục",
             "Phiếu bài tập Toán 11: hàm số liên tục tại một điểm, tìm m để hàm số liên tục, điểm gián đoạn của hàm phân thức. 100 câu có đáp án.",
             "f liên tục tại x₀ ⇔ lim f(x) = f(x₀)", "Hàm phân thức gián đoạn tại các điểm làm mẫu bằng 0.",
             ["f(x) liên tục tại x₀ khi lim<sub>x→x₀</sub> f(x) = f(x₀).",
              "Hàm số cho bởi hai biểu thức: cần giới hạn trái = giới hạn phải = f(x₀).",
              "Đa thức liên tục trên ℝ; phân thức liên tục trên từng khoảng của tập xác định."],
             [("f(x) = (x² − 4)/(x − 2), f(2) = m", ["lim = 4."], "m = 4."),
              ("y = 1/(x² − 1)", ["x² − 1 = 0."], "Gián đoạn tại x = ±1.")],
             [("Chỉ xét một phía", "Phải xét cả giới hạn trái và phải."),
              ("Cho hàm phân thức liên tục trên ℝ", "Chỉ liên tục trên tập xác định.")],
             [("Liên tục có ý nghĩa trực quan gì?", "Đồ thị là một nét liền, không bị đứt."),
              ("Định lí giá trị trung gian dùng để làm gì?", "Nếu f liên tục trên [a; b] và f(a) · f(b) < 0 thì phương trình f(x) = 0 có nghiệm trong (a; b).")],
             [S("Liên tục tại một điểm", (mkn(m_lien_tuc, "lien_tuc"), 20)),
              S("Tìm tham số", (mkn(m_lien_tuc, "lien_tuc"), 20)),
              S("Điểm gián đoạn", (mkn(m_lien_tuc, "lien_tuc"), 20)),
              S("Luyện tập", (mkn(m_lien_tuc, "lien_tuc"), 20)),
              S("Luyện tập chung", (mkn(m_lien_tuc, "lien_tuc"), 20))])


# ------------------------------------------------------------ 10–11. Mũ, lôgarit
def lg(b, x):
    return "log<sub>%s</sub> %s" % (b, x)


def m_luy_thua11():
    k = ri(0, 4)
    if k == 0:
        b = ch([2, 3, 5, 10])
        e = ri(-3, 5)
        if b == 10 and e > 4:
            return None
        x = Fr(b) ** e
        return M("Tính %s" % (lg(b, fq(x)) if b != 10 else "log " + fq(x)), sn(e), [sn(-e) if e else "1", show(x), sn(e + 1)], "%s = %s nên kết quả là %s." % (pw(b, e) if e >= 0 else "%d<sup>%s</sup>" % (b, sn(e)), fq(x), sn(e)))
    if k == 1:
        a = ch([4, 8, 9, 16, 25, 27, 32, 64, 81])
        root = {4: (2, 2), 8: (2, 3), 9: (3, 2), 16: (2, 4), 25: (5, 2), 27: (3, 3), 32: (2, 5), 64: (2, 6), 81: (3, 4)}[a]
        p, q = ri(1, 3), ch([2, 3])
        # a^(p/q) with a = r^n
        r, n = root
        e = Fr(n * p, q)
        if e.denominator != 1:
            return None
        return M("Tính %d<sup>%s</sup>" % (a, fx(str(p), str(q))), num(r ** e), [num(int(a * p / q)), num(r ** (e + 1)), num(a ** p)], "%d<sup>%d/%d</sup> = (%d<sup>%d</sup>)<sup>%d/%d</sup> = %d<sup>%d</sup> = %s." % (a, p, q, r, n, p, q, r, e, num(r ** e)))
    if k == 2:
        b = ch([2, 3, 5])
        m, n = ri(1, 5), ri(1, 5)
        return M("Tính %s + %s" % (lg(b, num(b ** m)), lg(b, num(b ** n))), num(m + n), [num(m * n), num(b ** (m + n)), num(abs(m - n))], "log(xy) = log x + log y: %d + %d = %d." % (m, n, m + n))
    if k == 3:
        e = ri(-4, 6)
        return M("Tính ln e<sup>%s</sup>" % sn(e), sn(e), [sn(-e) if e else "1", "e", sn(e + 1)], "ln eˣ = x.")
    a, b = ri(2, 9), ri(2, 4)
    return M("Biết %s = a. Tính %s theo a." % (lg(a, "x"), lg(a, "x" + sup(b))), "%da" % b, ["a" + sup(b), "a + %d" % b, "%sa" % fx("1", str(b))], "log<sub>a</sub>(xⁿ) = n log<sub>a</sub> x.")


def m_pt_mu():
    k = ri(0, 3)
    b = ch([2, 3, 5])
    if k == 0:
        a, c = ri(1, 3), ri(-4, 4)
        x = ri(-3, 4)
        e = a * x + c
        if e < 0 or b ** e > 10 ** 5:
            return None
        return M("Giải phương trình %d<sup>%s</sup> = %s" % (b, poly([a, c]), num(b ** e)), "x = %s" % sn(x), ["x = %s" % sn(y) for y in (e, x + 1, -x if x else 2) if y != x],
                 "%s = %d<sup>%d</sup> ⇒ %s = %d ⇒ x = %s." % (num(b ** e), b, e, poly([a, c]), e, sn(x)))
    if k == 1:
        x = ri(1, 30)
        e = ri(1, 5)
        c = b ** e - x
        if c == 0:
            return None
        return M("Giải phương trình %s = %d" % (lg(b, "(" + poly([1, c]) + ")"), e), "x = %s" % sn(x), ["x = %s" % sn(y) for y in (e - c, b * e - c, x + 1) if y != x],
                 "Điều kiện x + %s &gt; 0; %s = %d<sup>%d</sup> = %d ⇒ x = %s." % (par(c), poly([1, c]), b, e, b ** e, sn(x)))
    if k == 2:
        e = ri(1, 5)
        rel = ch(["&gt;", "&lt;", "≥", "≤"])
        return M("Giải bất phương trình %d<sup>x</sup> %s %s" % (b, rel, num(b ** e)), "x %s %d" % (rel, e), ["x %s %d" % ({"&gt;": "&lt;", "&lt;": "&gt;", "≥": "≤", "≤": "≥"}[rel], e), "x %s %s" % (rel, num(b ** e)), "x %s %d" % (rel, e + 1)],
                 "Cơ số %d &gt; 1 nên giữ chiều: x %s %d." % (b, rel, e))
    a = ri(-9, 9)
    return M("Tập xác định của hàm số y = %s là" % lg(b, "(" + poly([1, -a]) + ")"), "(%s; +∞)" % sn(a), ["[%s; +∞)" % sn(a), "(−∞; %s)" % sn(a), "(%s; +∞)" % sn(-a) if a else "ℝ"],
             "Điều kiện: %s &gt; 0 ⇔ x &gt; %s." % (poly([1, -a]), sn(a)))


def u10():
    return U("luy-thua-va-logarit", "S",
             "Nhận biết lũy thừa với số mũ nguyên, hữu tỉ, thực; lôgarit cơ số a, lôgarit thập phân, lôgarit tự nhiên; các tính chất của phép tính lũy thừa và lôgarit.",
             "Lũy thừa với số mũ thực. Lôgarit", "Lũy thừa và lôgarit",
             "Phiếu bài tập Toán 11: lũy thừa với số mũ hữu tỉ, lôgarit, lôgarit thập phân, lôgarit tự nhiên, tính chất lôgarit. 100 câu có đáp án.",
             "logₐ b = c ⇔ aᶜ = b", "logₐ(xy) = logₐ x + logₐ y; logₐ xⁿ = n logₐ x.",
             ["a<sup>m/n</sup> = ⁿ√(aᵐ) với a &gt; 0.",
              "logₐ b là số mũ c sao cho aᶜ = b (a &gt; 0, a ≠ 1, b &gt; 0).",
              "logₐ(xy) = logₐ x + logₐ y; logₐ(x/y) = logₐ x − logₐ y; logₐ xⁿ = n logₐ x."],
             [("log₂ 32", ["2⁵ = 32."], "5."),
              ("8<sup>2/3</sup>", ["(2³)<sup>2/3</sup> = 2²."], "4.")],
             [("logₐ(x + y) = logₐ x + logₐ y", "Chỉ có logₐ(xy) = logₐ x + logₐ y."),
              ("log₂ 8 = 4 (lấy 8 : 2)", "2³ = 8 nên log₂ 8 = 3.")],
             [("log và ln khác nhau thế nào?", "log là lôgarit cơ số 10, ln là lôgarit cơ số e ≈ 2,718."),
              ("Độ pH dùng lôgarit thế nào?", "pH = −log[H⁺].")],
             [S("Lũy thừa", (mkn(m_luy_thua11, "luy_thua11"), 20)),
              S("Lôgarit", (mkn(m_luy_thua11, "luy_thua11"), 20)),
              S("Tính chất lôgarit", (mkn(m_luy_thua11, "luy_thua11"), 20)),
              S("Luyện tập", (mkn(m_luy_thua11, "luy_thua11"), 20)),
              S("Luyện tập chung", (mkn(m_luy_thua11, "luy_thua11"), 20))])


def u11():
    return U("ham-so-mu-ham-so-logarit-phuong-trinh-mu", "S",
             "Nhận biết hàm số mũ, hàm số lôgarit, tập xác định, đồ thị, tính đồng biến, nghịch biến; giải phương trình, bất phương trình mũ và lôgarit đơn giản.",
             "Hàm số mũ, lôgarit. Phương trình mũ, lôgarit", "Phương trình mũ và lôgarit",
             "Phiếu bài tập Toán 11: hàm số mũ, hàm số lôgarit, tập xác định, phương trình mũ, phương trình lôgarit, bất phương trình mũ. 100 câu có đáp án.",
             "aˣ = aᵇ ⇔ x = b", "logₐ f(x) = b ⇔ f(x) = aᵇ (với f(x) > 0).",
             ["Đưa hai vế về cùng cơ số rồi cho số mũ bằng nhau.",
              "Phương trình lôgarit: đặt điều kiện cho biểu thức dưới lôgarit dương, rồi mũ hóa.",
              "Bất phương trình: cơ số a &gt; 1 giữ chiều, 0 &lt; a &lt; 1 đổi chiều."],
             [("2<sup>x + 1</sup> = 16", ["16 = 2⁴."], "x = 3."),
              ("log₃(x − 1) = 2", ["x − 1 = 9."], "x = 10.")],
             [("Quên điều kiện xác định của lôgarit", "Biểu thức dưới lôgarit phải dương."),
              ("Đổi chiều bất phương trình khi cơ số lớn hơn 1", "a &gt; 1 thì giữ chiều.")],
             [("Hàm số mũ tăng nhanh thế nào?", "2ˣ tăng gấp đôi khi x tăng 1, nên tăng rất nhanh."),
              ("Lãi kép liên tục dùng hàm số gì?", "Hàm số mũ cơ số e: A = P · e^(rt).")],
             [S("Phương trình mũ", (mkn(m_pt_mu, "pt_mu"), 20)),
              S("Phương trình lôgarit", (mkn(m_pt_mu, "pt_mu"), 20)),
              S("Bất phương trình mũ", (mkn(m_pt_mu, "pt_mu"), 20)),
              S("Tập xác định", (mkn(m_pt_mu, "pt_mu"), 20)),
              S("Luyện tập chung", (mkn(m_pt_mu, "pt_mu"), 20))])


# ------------------------------------------------------------ 13. Quy tắc tính xác suất
def m_quy_tac_xs():
    k = ri(0, 3)
    p, q = Fr(ri(1, 9), 10), Fr(ri(1, 9), 10)
    if k == 0:
        return M("Hai xạ thủ bắn độc lập vào một mục tiêu với xác suất bắn trúng lần lượt là %s và %s. Xác suất cả hai cùng bắn trúng là" % (dz(p), dz(q)), dz(p * q),
                 [dz(p + q - p * q), dz((1 - p) * (1 - q)), dz(p + q) if p + q <= 1 else dz(p * q + Fr(1, 10))], "A, B độc lập: P(AB) = P(A) · P(B) = %s." % dz(p * q))
    if k == 1:
        return M("Hai xạ thủ bắn độc lập với xác suất bắn trúng lần lượt là %s và %s. Xác suất có ít nhất một người bắn trúng là" % (dz(p), dz(q)), dz(1 - (1 - p) * (1 - q)),
                 [dz(p * q), dz((1 - p) * (1 - q)), dz(p + q) if p + q <= 1 else dz(1 - p * q)], "P = 1 − P(cả hai trượt) = 1 − %s · %s = %s." % (dz(1 - p), dz(1 - q), dz(1 - (1 - p) * (1 - q))))
    if k == 2:
        a, b = Fr(ri(2, 7), 10), Fr(ri(2, 7), 10)
        ab = Fr(ri(1, int(min(a, b) * 10)), 10)
        return M("Cho P(A) = %s, P(B) = %s, P(AB) = %s. Tính P(A ∪ B)." % (dz(a), dz(b), dz(ab)), dz(a + b - ab), [dz(a + b) if a + b <= 1 else dz(a + b - 2 * ab), dz(a * b), dz(a + b - ab + Fr(1, 10))],
                 "Công thức cộng: P(A ∪ B) = P(A) + P(B) − P(AB) = %s." % dz(a + b - ab))
    a, b = Fr(ri(1, 5), 10), Fr(ri(1, 4), 10)
    return M("A, B là hai biến cố xung khắc với P(A) = %s, P(B) = %s. Tính P(A ∪ B)." % (dz(a), dz(b)), dz(a + b), [dz(a * b), dz(a + b - a * b), dz(1 - a - b)], "Xung khắc: P(A ∪ B) = P(A) + P(B) = %s." % dz(a + b))


def u13():
    return U("quy-tac-cong-va-quy-tac-nhan-xac-suat", "T",
             "Nhận biết biến cố hợp, biến cố giao, biến cố xung khắc, biến cố độc lập; công thức cộng xác suất, công thức nhân xác suất cho hai biến cố độc lập; sơ đồ hình cây.",
             "Quy tắc cộng và quy tắc nhân xác suất", "Quy tắc tính xác suất",
             "Phiếu bài tập Toán 11: biến cố hợp, giao, xung khắc, độc lập, công thức cộng xác suất, công thức nhân xác suất, bài toán xạ thủ. 100 câu có đáp án.",
             "P(A ∪ B) = P(A) + P(B) − P(AB)", "A, B độc lập: P(AB) = P(A) · P(B).",
             ["A, B xung khắc (không cùng xảy ra): P(A ∪ B) = P(A) + P(B).",
              "Tổng quát: P(A ∪ B) = P(A) + P(B) − P(AB).",
              "A, B độc lập: P(AB) = P(A) · P(B); «ít nhất một» thường tính qua biến cố đối."],
             [("P(A) = 0,6; P(B) = 0,7 độc lập", ["P(AB) = 0,42."], "0,42."),
              ("Ít nhất một trúng", ["1 − 0,4 · 0,3 = 0,88."], "0,88.")],
             [("Cộng xác suất của hai biến cố không xung khắc", "Phải trừ P(AB)."),
              ("Nhân xác suất khi hai biến cố không độc lập", "Công thức nhân P(A) · P(B) chỉ dùng cho biến cố độc lập.")],
             [("Xung khắc và độc lập khác nhau thế nào?", "Xung khắc: không cùng xảy ra; độc lập: việc xảy ra của biến cố này không ảnh hưởng đến xác suất của biến cố kia."),
              ("Khi nào dùng sơ đồ hình cây?", "Khi phép thử gồm nhiều bước nối tiếp.")],
             [S("Biến cố hợp, giao", (mkn(m_quy_tac_xs, "quy_tac_xs"), 20)),
              S("Công thức cộng", (mkn(m_quy_tac_xs, "quy_tac_xs"), 20)),
              S("Công thức nhân", (mkn(m_quy_tac_xs, "quy_tac_xs"), 20)),
              S("Luyện tập", (mkn(m_quy_tac_xs, "quy_tac_xs"), 20)),
              S("Luyện tập chung", (mkn(m_quy_tac_xs, "quy_tac_xs"), 20))])


# ------------------------------------------------------------ 14. Đạo hàm
def deriv(cs):
    n = len(cs) - 1
    d = [c * (n - i) for i, c in enumerate(cs[:-1])]
    return d or [0]


def m_dao_ham():
    k = ri(0, 4)
    if k == 0:
        cs = [ri(-5, 5) for _ in range(ri(3, 4))]
        if cs[0] == 0:
            return None
        d = deriv(cs)
        return M("Đạo hàm của hàm số y = %s là" % poly(cs), "y' = %s" % poly(d), ["y' = %s" % poly(x) for x in (deriv(cs[:-1]) if len(cs) > 2 else [1], [c for c in cs[:-1]], padd(d, [1]))],
                 "(xⁿ)' = n · xⁿ⁻¹; đạo hàm của hằng số bằng 0.")
    if k == 1:
        cs = [ri(-4, 4) for _ in range(3)]
        x0 = ri(-3, 3)
        if cs[0] == 0:
            return None
        d = deriv(cs)
        return M("Cho f(x) = %s. Tính f'(%s)." % (poly(cs), sn(x0)), sn(peval(d, x0)), [sn(peval(cs, x0)), sn(peval(d, -x0)) if peval(d, -x0) != peval(d, x0) else sn(peval(d, x0) + 1), sn(peval(d, x0) + cs[-1]) if cs[-1] else sn(peval(d, x0) - 2)],
                 "f'(x) = %s ⇒ f'(%s) = %s." % (poly(d), sn(x0), sn(peval(d, x0))))
    if k == 2:
        rows = [("y = sin x", "y' = cos x", ["y' = −cos x", "y' = −sin x", "y' = sin x"]), ("y = cos x", "y' = −sin x", ["y' = sin x", "y' = cos x", "y' = −cos x"]),
                ("y = eˣ", "y' = eˣ", ["y' = x eˣ⁻¹", "y' = ln x", "y' = 1/x"]), ("y = ln x", "y' = 1/x", ["y' = eˣ", "y' = ln x", "y' = x"]),
                ("y = √x", "y' = 1/(2√x)", ["y' = 2√x", "y' = 1/√x", "y' = √x/2"]), ("y = tan x", "y' = 1/cos² x", ["y' = −1/sin² x", "y' = 1/sin² x", "y' = cos² x"]),
                ("y = 2ˣ", "y' = 2ˣ ln 2", ["y' = x · 2ˣ⁻¹", "y' = 2ˣ", "y' = 2ˣ/ln 2"]), ("y = sin 2x", "y' = 2 cos 2x", ["y' = cos 2x", "y' = −2 cos 2x", "y' = 2 sin 2x"]),
                ("y = e^(3x)", "y' = 3e^(3x)", ["y' = e^(3x)", "y' = 3x e^(3x − 1)", "y' = e^(3x)/3"]), ("y = ln(2x)", "y' = 1/x", ["y' = 2/x", "y' = 1/(2x)", "y' = 2 ln x"]),
                ("y = x · eˣ", "y' = (x + 1)eˣ", ["y' = eˣ", "y' = x eˣ", "y' = (x − 1)eˣ"]), ("y = x sin x", "y' = sin x + x cos x", ["y' = cos x", "y' = x cos x", "y' = sin x − x cos x"])]
        q, a, w = ch(rows)
        return M("Đạo hàm của hàm số %s là" % q, a, w, "Dùng bảng đạo hàm và quy tắc tính đạo hàm (tích, hàm hợp).")
    if k == 3:
        cs = [ri(-3, 3) for _ in range(3)]
        x0 = ri(-3, 3)
        if cs[0] == 0:
            return None
        m = peval(deriv(cs), x0)
        y0 = peval(cs, x0)
        return M("Hệ số góc của tiếp tuyến với đồ thị y = %s tại điểm có hoành độ x₀ = %s là" % (poly(cs), sn(x0)), sn(m), [sn(y0) if y0 != m else sn(m + 2), sn(-m) if m else sn(1), sn(m + cs[0])],
                 "k = f'(x₀) = %s." % sn(m))
    a, b = ri(1, 5), ri(1, 20)
    t = ri(1, 6)
    return M("Một vật chuyển động theo phương trình s(t) = %s (t tính bằng giây, s tính bằng mét). Vận tốc tức thời của vật tại t = %d giây là" % (poly([a, b, 0], "t"), t), "%d m/s" % (2 * a * t + b),
             ["%d m/s" % x for x in (a * t * t + b * t, a * t + b, 2 * a * t)], "v(t) = s'(t) = %s ⇒ v(%d) = %d m/s." % (poly([2 * a, b], "t"), t, 2 * a * t + b))


def u14():
    return U("dao-ham", "S",
             "Nhận biết định nghĩa đạo hàm, ý nghĩa hình học và vật lí; tính đạo hàm của hàm số sơ cấp cơ bản; quy tắc tính đạo hàm của tổng, hiệu, tích, thương, hàm hợp; đạo hàm cấp hai.",
             "Đạo hàm và các quy tắc tính đạo hàm", "Đạo hàm",
             "Phiếu bài tập Toán 11: định nghĩa đạo hàm, quy tắc tính đạo hàm, đạo hàm của hàm số lượng giác, mũ, lôgarit, hệ số góc tiếp tuyến, vận tốc tức thời. 100 câu có đáp án.",
             "(xⁿ)' = n · xⁿ⁻¹", "Hệ số góc tiếp tuyến tại x₀ là f'(x₀); vận tốc tức thời v = s'(t).",
             ["(xⁿ)' = nxⁿ⁻¹; (sin x)' = cos x; (cos x)' = −sin x; (eˣ)' = eˣ; (ln x)' = 1/x.",
              "(u ± v)' = u' ± v'; (uv)' = u'v + uv'; (u/v)' = (u'v − uv')/v².",
              "Tiếp tuyến tại M(x₀; y₀): y = f'(x₀)(x − x₀) + y₀."],
             [("y = x³ − 2x² + 5", ["3x² − 4x."], "y' = 3x² − 4x."),
              ("s = 4,9t², v(2)", ["v = 9,8t."], "19,6 m/s.")],
             [("(x³)' = x²", "(x³)' = 3x²."),
              ("(uv)' = u'v'", "(uv)' = u'v + uv'.")],
             [("Đạo hàm có ý nghĩa gì?", "Đo tốc độ thay đổi tức thời của hàm số."),
              ("Đạo hàm cấp hai của quãng đường là gì?", "Là gia tốc của chuyển động.")],
             [S("Đạo hàm của đa thức", (mkn(m_dao_ham, "dao_ham"), 20)),
              S("Đạo hàm của hàm số sơ cấp", (mkn(m_dao_ham, "dao_ham"), 20)),
              S("Giá trị đạo hàm", (mkn(m_dao_ham, "dao_ham"), 20)),
              S("Tiếp tuyến, vận tốc", (mkn(m_dao_ham, "dao_ham"), 20)),
              S("Luyện tập chung", (mkn(m_dao_ham, "dao_ham"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
