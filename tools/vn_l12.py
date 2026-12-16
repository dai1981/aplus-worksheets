# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 12（SGK Toán 12 Kết nối tri thức với cuộc sống の順）。
Ứng dụng đạo hàm (đơn điệu, cực trị, GTLN–GTNN, tiệm cận, khảo sát), vectơ và tọa độ trong không gian,
số đặc trưng đo mức độ phân tán, nguyên hàm, tích phân, ứng dụng tích phân, phương trình mặt phẳng,
đường thẳng, mặt cầu, xác suất có điều kiện, công thức xác suất toàn phần và Bayes。
"""
import math
from fractions import Fraction as Fr
from vn_hs import (M, U, S, bank, mkn, ri, ch, num, sn, par, fq, dz, sup, poly, terms, lin, rt, surd, sqrt_s, R_sample)
from vn_l8 import TRIPLES, show
from vn_l7 import fx, padd, peval


def deriv(cs):
    n = len(cs) - 1
    return [c * (n - i) for i, c in enumerate(cs[:-1])] or [0]


def integ(cs):
    """∫ (hệ số giảm dần) → hệ số của nguyên hàm (Fraction), không có hằng số"""
    n = len(cs) - 1
    return [Fr(c, n - i + 1) for i, c in enumerate(cs)] + [Fr(0)]


def pfr(cs, var="x"):
    """đa thức có hệ số phân số"""
    out = []
    n = len(cs) - 1
    for i, c in enumerate(cs):
        c = Fr(c)
        if c == 0:
            continue
        e = n - i
        mono = "" if e == 0 else (var if e == 1 else var + sup(e))
        a = abs(c)
        if a.denominator != 1:
            coef = fq(a)
        elif a == 1 and mono:
            coef = ""
        else:
            coef = str(a.numerator)
        sg = ("−" if c < 0 else "") if not out else (" − " if c < 0 else " + ")
        out.append(sg + coef + mono)
    return "".join(out) or "0"


def cubic_ext():
    """y = x³ + bx² + cx + d với hai cực trị nguyên: y' = 3(x − p)(x − q)"""
    p, q = sorted(R_sample(range(-4, 5), 2))
    # y' = 3x² − 3(p + q)x + 3pq ⇒ y = x³ − 3(p+q)/2 x² + 3pq x + d
    if (p + q) % 2:
        return None
    d = ri(-5, 5)
    cs = [1, -3 * (p + q) // 2, 3 * p * q, d]
    return cs, p, q


# ------------------------------------------------------------ 1. Đơn điệu, cực trị
def m_don_dieu():
    r = cubic_ext()
    if not r:
        return None
    cs, p, q = r
    k = ri(0, 3)
    sgn = ch([1, -1])
    cs = [sgn * c for c in cs]
    f = poly(cs)
    if k == 0:
        if sgn > 0:
            ans = "(%s; %s)" % (sn(p), sn(q))
            return M("Hàm số y = %s nghịch biến trên khoảng nào?" % f, ans, ["(−∞; %s)" % sn(p), "(%s; +∞)" % sn(q), "(%s; %s)" % (sn(-q), sn(-p)) if -q != p else "(−∞; +∞)"],
                     "y' = %s = 0 ⇔ x = %s hoặc x = %s; y' &lt; 0 trên (%s; %s)." % (poly(deriv(cs)), sn(p), sn(q), sn(p), sn(q)))
        return M("Hàm số y = %s đồng biến trên khoảng nào?" % f, "(%s; %s)" % (sn(p), sn(q)), ["(−∞; %s)" % sn(p), "(%s; +∞)" % sn(q), "(%s; %s)" % (sn(-q), sn(-p)) if -q != p else "(−∞; +∞)"],
                 "y' = %s = 0 ⇔ x = %s hoặc x = %s; y' &gt; 0 trên (%s; %s)." % (poly(deriv(cs)), sn(p), sn(q), sn(p), sn(q)))
    if k == 1:
        xc = p if sgn > 0 else q   # cực đại
        return M("Điểm cực đại của hàm số y = %s là" % f, "x = %s" % sn(xc), ["x = %s" % sn(x) for x in ({p, q} - {xc}) | {-xc, xc + 1} if x != xc][:3],
                 "y' đổi dấu từ dương sang âm tại x = %s." % sn(xc))
    if k == 2:
        xc = q if sgn > 0 else p   # cực tiểu
        yc = peval(cs, xc)
        return M("Giá trị cực tiểu của hàm số y = %s là" % f, sn(yc), [sn(x) for x in (peval(cs, p + q - xc), xc, -yc) if x != yc] + [sn(yc + 1)],
                 "Cực tiểu tại x = %s; y<sub>CT</sub> = y(%s) = %s." % (sn(xc), sn(xc), sn(yc)))
    a, b = ri(1, 5), ri(1, 9)
    s_ = ch([1, -1])
    cs = [s_ * a, 0, s_ * 2 * a * b, ri(-5, 5)]
    # y = ±a x⁴ ± 2ab x² : y' = ±4a x(x² + b) → chỉ một cực trị khi cùng dấu
    return M("Hàm số y = %s có bao nhiêu điểm cực trị?" % poly([cs[0], 0, cs[2], 0, cs[3]]), "1", ["3", "2", "0"],
             "y' = %s = %sx(x² + %d); x² + %d &gt; 0 nên y' chỉ đổi dấu tại x = 0." % (poly([4 * cs[0], 0, 2 * cs[2], 0]), sn(4 * cs[0]) if abs(cs[0]) != 1 else ("4" if cs[0] > 0 else "−4"), b, b))


def u1():
    return U("tinh-don-dieu-va-cuc-tri-cua-ham-so", "S",
             "Nhận biết tính đồng biến, nghịch biến của hàm số qua dấu của đạo hàm; điểm cực trị, giá trị cực trị; lập bảng biến thiên của hàm số.",
             "Tính đơn điệu và cực trị của hàm số", "Đơn điệu và cực trị",
             "Phiếu bài tập Toán 12: khoảng đồng biến, nghịch biến, điểm cực đại, cực tiểu, giá trị cực trị của hàm số bậc ba, bậc bốn. 100 câu có đáp án.",
             "y' > 0: đồng biến; y' < 0: nghịch biến", "Cực trị tại điểm mà y' đổi dấu.",
             ["Tính y', tìm các điểm y' = 0 hoặc không xác định.",
              "Lập bảng xét dấu y': y' &gt; 0 thì hàm số đồng biến, y' &lt; 0 thì nghịch biến.",
              "y' đổi dấu từ + sang − tại x₀: cực đại; từ − sang +: cực tiểu."],
             [("y = x³ − 3x", ["y' = 3x² − 3 = 0 ⇔ x = ±1."], "Nghịch biến trên (−1; 1); cực đại tại x = −1."),
              ("Giá trị cực tiểu", ["y(1) = −2."], "y<sub>CT</sub> = −2.")],
             [("Coi mọi điểm y' = 0 là cực trị", "Chỉ khi y' đổi dấu qua điểm đó."),
              ("Nhầm điểm cực trị với giá trị cực trị", "Điểm cực trị là x₀, giá trị cực trị là f(x₀).")],
             [("Cực đại có phải giá trị lớn nhất không?", "Không nhất thiết; cực đại chỉ lớn nhất trong một lân cận."),
              ("Hàm bậc ba có tối đa mấy cực trị?", "Hai cực trị.")],
             [S("Khoảng đơn điệu", (mkn(m_don_dieu, "don_dieu"), 20)),
              S("Điểm cực trị", (mkn(m_don_dieu, "don_dieu"), 20)),
              S("Giá trị cực trị", (mkn(m_don_dieu, "don_dieu"), 20)),
              S("Luyện tập", (mkn(m_don_dieu, "don_dieu"), 20)),
              S("Luyện tập chung", (mkn(m_don_dieu, "don_dieu"), 20))])


# ------------------------------------------------------------ 2. GTLN – GTNN
def m_gtln():
    k = ri(0, 2)
    if k < 2:
        r = cubic_ext()
        if not r:
            return None
        cs, p, q = r
        a, b = p - ri(0, 2), q + ri(0, 2)
        pts = sorted({a, b, p, q})
        vals = {x: peval(cs, x) for x in pts}
        mx, mn = max(vals.values()), min(vals.values())
        if k == 0:
            return M("Giá trị lớn nhất của hàm số y = %s trên đoạn [%s; %s] là" % (poly(cs), sn(a), sn(b)), sn(mx), [sn(x) for x in sorted(set(vals.values()) - {mx})] + [sn(mx + 1), sn(-mx)],
                     "So sánh %s; lớn nhất là %s." % (", ".join("y(%s) = %s" % (sn(x), sn(vals[x])) for x in pts), sn(mx)))
        return M("Giá trị nhỏ nhất của hàm số y = %s trên đoạn [%s; %s] là" % (poly(cs), sn(a), sn(b)), sn(mn), [sn(x) for x in sorted(set(vals.values()) - {mn})] + [sn(mn - 1), sn(-mn)],
                 "So sánh %s; nhỏ nhất là %s." % (", ".join("y(%s) = %s" % (sn(x), sn(vals[x])) for x in pts), sn(mn)))
    L = ri(4, 30) * 2
    kind = ri(0, 1)
    if kind == 0:
        return M("Trong các hình chữ nhật có chu vi %d m, hình có diện tích lớn nhất có diện tích là" % L, "%s m²" % show(Fr(L * L, 16)), ["%s m²" % show(x) for x in (Fr(L * L, 4), Fr(L * L, 8), Fr(L * L, 16) - 1)],
                 "Cạnh x, cạnh kia %d/2 − x; S = x(%s − x) lớn nhất khi x = %s (hình vuông): S = %s m²." % (L, show(Fr(L, 2)), show(Fr(L, 4)), show(Fr(L * L, 16))))
    a = ri(3, 12) * 6
    # tấm tôn vuông cạnh a, cắt 4 góc x: V = x(a − 2x)² max tại x = a/6
    x = a // 6
    return M("Từ một tấm tôn hình vuông cạnh %d cm, người ta cắt ở bốn góc bốn hình vuông bằng nhau cạnh x cm rồi gập thành hộp không nắp. Để thể tích hộp lớn nhất thì x bằng" % a, "%d" % x,
             [str(v) for v in (a // 4, a // 3, a // 2 - 1 if a // 2 - 1 != x else a // 5)], "V(x) = x(%d − 2x)², V'(x) = 0 ⇔ x = %d (loại x = %d)." % (a, x, a // 2))


def u2():
    return U("gia-tri-lon-nhat-gia-tri-nho-nhat-cua-ham-so", "S",
             "Nhận biết giá trị lớn nhất, giá trị nhỏ nhất của hàm số trên một tập; tìm GTLN, GTNN trên một đoạn bằng đạo hàm; giải bài toán tối ưu thực tế.",
             "Giá trị lớn nhất và giá trị nhỏ nhất của hàm số", "GTLN và GTNN",
             "Phiếu bài tập Toán 12: giá trị lớn nhất, giá trị nhỏ nhất của hàm số trên đoạn, bài toán tối ưu: hình chữ nhật diện tích lớn nhất, hộp thể tích lớn nhất. 100 câu có đáp án.",
             "So sánh f tại đầu mút và tại điểm tới hạn", "Trên [a; b]: max, min nằm trong {f(a), f(b), f(xᵢ)} với f'(xᵢ) = 0.",
             ["Tìm các điểm xᵢ trong (a; b) mà f'(xᵢ) = 0 hoặc không xác định.",
              "Tính f(a), f(b), f(xᵢ).",
              "Số lớn nhất là GTLN, số nhỏ nhất là GTNN trên [a; b]."],
             [("y = x³ − 3x trên [0; 2]", ["y(0) = 0, y(1) = −2, y(2) = 2."], "Max 2, min −2."),
              ("Chu vi 20 m, diện tích lớn nhất", ["Hình vuông cạnh 5 m."], "25 m².")],
             [("Chỉ lấy giá trị cực trị", "Phải so sánh cả giá trị ở hai đầu mút."),
              ("Lấy điểm tới hạn nằm ngoài đoạn", "Chỉ xét các điểm thuộc đoạn [a; b].")],
             [("GTLN và cực đại khác nhau thế nào?", "GTLN là lớn nhất trên cả tập; cực đại chỉ so với lân cận."),
              ("Bài toán tối ưu giải thế nào?", "Đặt ẩn, lập hàm số, tìm GTLN hoặc GTNN trên miền xác định.")],
             [S("GTLN trên đoạn", (mkn(m_gtln, "gtln"), 20)),
              S("GTNN trên đoạn", (mkn(m_gtln, "gtln"), 20)),
              S("Bài toán tối ưu", (mkn(m_gtln, "gtln"), 20)),
              S("Luyện tập", (mkn(m_gtln, "gtln"), 20)),
              S("Luyện tập chung", (mkn(m_gtln, "gtln"), 20))])


# ------------------------------------------------------------ 3. Tiệm cận
def m_tiem_can():
    a, b, c, d = ri(1, 6) * ch([1, -1]), ri(-9, 9), ri(1, 5), ri(-9, 9)
    if a * d - b * c == 0:
        return None
    f = fx(lin(a, b), lin(c, d))
    k = ri(0, 2)
    if k == 0:
        return M("Tiệm cận đứng của đồ thị hàm số y = %s là" % f, "x = %s" % fq(Fr(-d, c)), ["x = %s" % fq(x) for x in (Fr(d, c), Fr(a, c), Fr(-b, a)) if x != Fr(-d, c)] + ["y = %s" % fq(Fr(-d, c))],
                 "Mẫu %s = 0 ⇔ x = %s." % (lin(c, d), fq(Fr(-d, c))))
    if k == 1:
        return M("Tiệm cận ngang của đồ thị hàm số y = %s là" % f, "y = %s" % fq(Fr(a, c)), ["y = %s" % fq(x) for x in (Fr(c, a), Fr(b, d) if d else Fr(a + 1, c), Fr(-d, c)) if x != Fr(a, c)] + ["x = %s" % fq(Fr(a, c))],
                 "lim<sub>x→±∞</sub> y = %s : %s = %s." % (sn(a), sn(c), fq(Fr(a, c))))
    p = ri(1, 9)
    q = ri(-9, 9)
    return M("Đồ thị hàm số y = %s có tiệm cận xiên là" % fx(poly([1, q + p, ri(1, 9)]) if False else poly([1, q, 0]) + " + " + str(p), "x") if False else
             "Đồ thị hàm số y = %s có tiệm cận xiên là" % (lin(1, q) + " + " + fx(str(p), "x")), "y = %s" % lin(1, q), ["y = x", "y = %s" % lin(1, -q) if q else "y = x + 1", "x = 0"],
             "y − (%s) = %s → 0 khi x → ±∞." % (lin(1, q), fx(str(p), "x")))


def u3():
    return U("duong-tiem-can-cua-do-thi-ham-so", "S",
             "Nhận biết đường tiệm cận ngang, tiệm cận đứng, tiệm cận xiên của đồ thị hàm số; tìm tiệm cận của hàm phân thức.",
             "Đường tiệm cận của đồ thị hàm số", "Đường tiệm cận",
             "Phiếu bài tập Toán 12: tiệm cận đứng, tiệm cận ngang, tiệm cận xiên của đồ thị hàm số phân thức y = (ax + b)/(cx + d). 100 câu có đáp án.",
             "y = (ax + b)/(cx + d): TCĐ x = −d/c, TCN y = a/c", "Tiệm cận xiên y = ax + b khi lim [f(x) − (ax + b)] = 0.",
             ["Tiệm cận đứng x = x₀ khi f(x) → ±∞ lúc x → x₀ (thường là nghiệm của mẫu).",
              "Tiệm cận ngang y = L khi lim<sub>x→±∞</sub> f(x) = L.",
              "Với y = (ax + b)/(cx + d): TCĐ x = −d/c, TCN y = a/c."],
             [("y = (2x + 1)/(x − 3)", ["Mẫu = 0 khi x = 3; tỉ số hệ số 2/1."], "TCĐ x = 3, TCN y = 2."),
              ("y = x + 1 + 2/x", ["2/x → 0."], "Tiệm cận xiên y = x + 1.")],
             [("Viết tiệm cận đứng là y = …", "Tiệm cận đứng có dạng x = x₀."),
              ("TCN y = b/d", "TCN y = a/c (tỉ số hệ số của x).")],
             [("Đồ thị có thể cắt tiệm cận ngang không?", "Có thể, tiệm cận chỉ mô tả dáng điệu khi x → ±∞."),
              ("Hàm đa thức có tiệm cận không?", "Không có tiệm cận đứng và ngang (trừ hàm hằng).")],
             [S("Tiệm cận đứng", (mkn(m_tiem_can, "tiem_can"), 20)),
              S("Tiệm cận ngang", (mkn(m_tiem_can, "tiem_can"), 20)),
              S("Tiệm cận xiên", (mkn(m_tiem_can, "tiem_can"), 20)),
              S("Luyện tập", (mkn(m_tiem_can, "tiem_can"), 20)),
              S("Luyện tập chung", (mkn(m_tiem_can, "tiem_can"), 20))])


# ------------------------------------------------------------ 4. Khảo sát hàm số
KS = [("Đồ thị hàm số bậc ba y = ax³ + bx² + cx + d (a &gt; 0) có dáng như thế nào khi x → +∞?", "Đi lên (y → +∞)", ["Đi xuống (y → −∞)", "Tiến tới 0", "Nằm ngang"], "a &gt; 0 nên y → +∞ khi x → +∞."),
      ("Đồ thị hàm số bậc ba luôn có tâm đối xứng là", "Điểm có hoành độ là nghiệm của y'' = 0", ["Gốc tọa độ", "Điểm cực đại", "Giao điểm với trục tung"], "Tâm đối xứng là điểm uốn, nơi y'' = 0."),
      ("Đồ thị hàm số y = ax⁴ + bx² + c nhận đường nào làm trục đối xứng?", "Trục tung", ["Trục hoành", "Đường y = x", "Đường x = 1"], "Hàm số chẵn nên đồ thị đối xứng qua trục tung."),
      ("Đồ thị hàm số y = (ax + b)/(cx + d) nhận điểm nào làm tâm đối xứng?", "Giao điểm của hai tiệm cận", ["Gốc tọa độ", "Giao điểm với trục hoành", "Giao điểm với trục tung"], "Tâm đối xứng là giao điểm của TCĐ và TCN."),
      ("Số giao điểm của đồ thị y = f(x) và trục hoành bằng", "Số nghiệm của phương trình f(x) = 0", ["Số điểm cực trị", "Số tiệm cận", "Bậc của đa thức"], "Giao với trục hoành: y = 0."),
      ("Phương trình f(x) = m có ba nghiệm phân biệt khi đường y = m", "Cắt đồ thị y = f(x) tại ba điểm", ["Tiếp xúc đồ thị", "Song song với trục tung", "Đi qua gốc tọa độ"], "Số nghiệm bằng số giao điểm.")]


def m_khao_sat():
    k = ri(0, 3)
    r = cubic_ext()
    if not r:
        return None
    cs, p, q = r
    if k == 0:
        x0 = ri(-4, 4)
        return M("Giao điểm của đồ thị y = %s với trục tung là" % poly(cs), "(0; %s)" % sn(cs[3]), ["(%s; 0)" % sn(cs[3]), "(0; %s)" % sn(cs[3] + 1), "(0; 0)" if cs[3] else "(0; 1)"], "Cho x = 0: y = %s." % sn(cs[3]))
    if k == 1:
        yc, yt = peval(cs, p), peval(cs, q)
        m = ri(yt + 1, yc - 1) if yc - yt > 1 else None
        if m is None:
            return None
        return M("Hàm số y = %s có y<sub>CĐ</sub> = %s, y<sub>CT</sub> = %s. Phương trình %s = %s có bao nhiêu nghiệm?" % (poly(cs), sn(yc), sn(yt), poly(cs), sn(m)), "3", ["1", "2", "0"],
                 "%s &lt; %s &lt; %s nên đường y = %s cắt đồ thị tại 3 điểm." % (sn(yt), sn(m), sn(yc), sn(m)))
    if k == 2:
        yc, yt = peval(cs, p), peval(cs, q)
        m = ch([yc + ri(1, 5), yt - ri(1, 5)])
        return M("Hàm số y = %s có y<sub>CĐ</sub> = %s, y<sub>CT</sub> = %s. Phương trình %s = %s có bao nhiêu nghiệm?" % (poly(cs), sn(yc), sn(yt), poly(cs), sn(m)), "1", ["3", "2", "0"],
                 "%s nằm ngoài [%s; %s] nên đường y = %s cắt đồ thị tại 1 điểm." % (sn(m), sn(yt), sn(yc), sn(m)))
    u = (p + q) // 2
    return M("Tâm đối xứng của đồ thị y = %s có hoành độ là" % poly(cs), sn(u), [sn(x) for x in (p, q, -u) if x != u] + [sn(u + 1)], "y'' = 6x %s = 0 ⇔ x = %s." % (("− " + str(abs(2 * cs[1]))) if cs[1] > 0 else ("+ " + str(abs(2 * cs[1]))), sn(u)) if cs[1] else "y'' = 6x = 0 ⇔ x = 0.")


def u4():
    return U("khao-sat-su-bien-thien-va-ve-do-thi-ham-so", "S",
             "Khảo sát và vẽ đồ thị hàm số bậc ba, y = (ax + b)/(cx + d), y = (ax² + bx + c)/(mx + n); đọc tính chất từ đồ thị; biện luận số nghiệm của phương trình bằng đồ thị; ứng dụng thực tế.",
             "Khảo sát sự biến thiên và vẽ đồ thị hàm số", "Khảo sát hàm số",
             "Phiếu bài tập Toán 12: khảo sát hàm số bậc ba, phân thức, tâm đối xứng, giao điểm với trục tọa độ, biện luận số nghiệm phương trình bằng đồ thị. 100 câu có đáp án.",
             "Số nghiệm của f(x) = m = số giao điểm với y = m", "yCT < m < yCĐ: hàm bậc ba có ba nghiệm phân biệt.",
             ["Các bước: tập xác định → đạo hàm, bảng biến thiên → giới hạn, tiệm cận → vẽ đồ thị.",
              "Hàm bậc ba: tâm đối xứng là điểm uốn (y'' = 0).",
              "Biện luận f(x) = m: đếm giao điểm của đồ thị với đường ngang y = m."],
             [("y = x³ − 3x, x³ − 3x = 1", ["y<sub>CĐ</sub> = 2, y<sub>CT</sub> = −2; −2 &lt; 1 &lt; 2."], "3 nghiệm."),
              ("Giao với Oy", ["Cho x = 0."], "(0; d).")],
             [("Đếm số cực trị thay cho số nghiệm", "Phải so sánh m với y<sub>CĐ</sub>, y<sub>CT</sub>."),
              ("Viết giao với Oy là (d; 0)", "Giao với Oy có hoành độ bằng 0: (0; d).")],
             [("Vì sao cần bảng biến thiên?", "Để biết hàm số tăng, giảm ở đâu và vẽ đồ thị đúng dáng."),
              ("Đồ thị giúp gì trong thực tế?", "Mô tả sự thay đổi của doanh thu, chi phí, nhiệt độ theo thời gian…")],
             [S("Tính chất đồ thị", (mkn(bank(KS), "ks"), 6), (mkn(m_khao_sat, "khao_sat"), 14)),
              S("Giao điểm", (mkn(m_khao_sat, "khao_sat"), 20)),
              S("Biện luận số nghiệm", (mkn(m_khao_sat, "khao_sat"), 20)),
              S("Luyện tập", (mkn(m_khao_sat, "khao_sat"), 20)),
              S("Luyện tập chung", (mkn(m_khao_sat, "khao_sat"), 20))])


# ------------------------------------------------------------ 5–6. Vectơ, tọa độ trong không gian
def vt(v):
    return "(%s)" % "; ".join(sn(x) for x in v)


def rv():
    return [ri(-6, 6) for _ in range(3)]


def m_vecto_kg():
    rows = [("Cho hình hộp ABCD.A'B'C'D'. Vectơ <span class='vec'>AB</span> + <span class='vec'>AD</span> + <span class='vec'>AA'</span> bằng", "<span class='vec'>AC'</span>", ["<span class='vec'>AC</span>", "<span class='vec'>BD'</span>", "<span class='vec'>A'C</span>"], "Quy tắc hình hộp."),
            ("Cho hình hộp ABCD.A'B'C'D'. Vectơ bằng <span class='vec'>AB</span> là", "<span class='vec'>D'C'</span>", ["<span class='vec'>C'D'</span>", "<span class='vec'>BA</span>", "<span class='vec'>AD</span>"], "ABC'D' là hình bình hành."),
            ("Tích vô hướng của hai vectơ vuông góc bằng", "0", ["1", "−1", "Tích hai độ dài"], "cos 90° = 0."),
            ("Cho tứ diện ABCD, G là trọng tâm tam giác BCD. Khẳng định nào đúng?", "<span class='vec'>AB</span> + <span class='vec'>AC</span> + <span class='vec'>AD</span> = 3<span class='vec'>AG</span>", ["<span class='vec'>AB</span> + <span class='vec'>AC</span> + <span class='vec'>AD</span> = <span class='vec'>AG</span>", "<span class='vec'>AB</span> + <span class='vec'>AC</span> + <span class='vec'>AD</span> = 2<span class='vec'>AG</span>", "<span class='vec'>GB</span> + <span class='vec'>GC</span> = <span class='vec'>GD</span>"], "Tính chất trọng tâm tam giác."),
            ("Cho hình lập phương ABCD.A'B'C'D'. Góc giữa hai vectơ <span class='vec'>AB</span> và <span class='vec'>A'D'</span> bằng", "90°", ["45°", "60°", "0°"], "<span class='vec'>A'D'</span> = <span class='vec'>AD</span> ⊥ <span class='vec'>AB</span>."),
            ("Cho hình lập phương ABCD.A'B'C'D'. Góc giữa hai vectơ <span class='vec'>AC</span> và <span class='vec'>A'B'</span> bằng", "45°", ["90°", "60°", "30°"], "<span class='vec'>A'B'</span> = <span class='vec'>AB</span>, góc CAB = 45°.")]
    if ri(0, 3) == 0:
        return bank(rows)()
    k = ri(0, 2)
    a = ri(1, 9)
    if k == 0:
        return M("Cho hình lập phương ABCD.A'B'C'D' cạnh %d. Tính <span class='vec'>AB</span> · <span class='vec'>AC</span>." % a, num(a * a), [num(x) for x in (0, 2 * a * a, a)] if a > 1 else ["0", "2", "√2"],
                 "|AB| · |AC| · cos 45° = %d · %s · √2/2 = %d." % (a, surd(a, 2), a * a))
    if k == 1:
        return M("Cho hình lập phương ABCD.A'B'C'D' cạnh %d. Độ dài |<span class='vec'>AC'</span>| bằng" % a, surd(a, 3), [surd(a, 2), num(3 * a), num(a)], "Đường chéo hình lập phương: a√3.")
    u, v = ri(1, 9), ri(1, 9)
    g = ch([(60, Fr(1, 2)), (120, Fr(-1, 2)), (90, Fr(0))])
    return M("Cho |<span class='vec'>a</span>| = %d, |<span class='vec'>b</span>| = %d, góc giữa hai vectơ bằng %d°. Tính <span class='vec'>a</span> · <span class='vec'>b</span>." % (u, v, g[0]), show(u * v * g[1]),
             [show(x) for x in (u * v, -u * v * g[1] if g[1] else u + v, u * v * Fr(1, 2) if g[1] != Fr(1, 2) else u * v * 2)], "a · b = |a| · |b| · cos %d° = %s." % (g[0], show(u * v * g[1])))


def m_toa_do_kg():
    k = ri(0, 4)
    a, b = rv(), rv()
    if k == 0:
        s = [x + y for x, y in zip(a, b)]
        return M("Cho <span class='vec'>a</span> = %s, <span class='vec'>b</span> = %s. Tọa độ của <span class='vec'>a</span> + <span class='vec'>b</span> là" % (vt(a), vt(b)), vt(s),
                 [vt([x - y for x, y in zip(a, b)]), vt([x * y for x, y in zip(a, b)]), vt([y - x for x, y in zip(a, b)])], "Cộng từng tọa độ tương ứng.")
    if k == 1:
        d = sum(x * y for x, y in zip(a, b))
        return M("Cho <span class='vec'>a</span> = %s, <span class='vec'>b</span> = %s. Tính <span class='vec'>a</span> · <span class='vec'>b</span>." % (vt(a), vt(b)), sn(d),
                 [sn(x) for x in (sum(a) + sum(b), d + 2 * a[0] * b[0] if a[0] * b[0] else d + 1, -d if d else 1)], "a · b = x₁x₂ + y₁y₂ + z₁z₂ = %s." % sn(d))
    if k == 2:
        p, q, r = ch([(1, 2, 2), (2, 3, 6), (1, 4, 8), (2, 6, 9), (4, 4, 7), (6, 6, 7), (2, 10, 11), (3, 4, 12)])
        tot = int(math.isqrt(p * p + q * q + r * r))
        v = [p * ch([1, -1]), q * ch([1, -1]), r * ch([1, -1])]
        R_sample(v, 3)
        return M("Độ dài của vectơ <span class='vec'>u</span> = %s là" % vt(v), num(tot), [num(x) for x in (p + q + r, tot * tot, tot + 1)], "|u| = √(%d + %d + %d) = %d." % (p * p, q * q, r * r, tot))
    if k == 3:
        m = [Fr(x + y, 2) for x, y in zip(a, b)]
        return M("Cho A%s, B%s. Tọa độ trung điểm M của AB là" % (vt(a), vt(b)), "(%s)" % "; ".join(sn(x) for x in m),
                 [vt([x + y for x, y in zip(a, b)]), "(%s)" % "; ".join(sn(Fr(y - x, 2)) for x, y in zip(a, b)), vt([y - x for x, y in zip(a, b)])], "M = ((x_A + x_B)/2; (y_A + y_B)/2; (z_A + z_B)/2).")
    c = rv()
    g = [Fr(x + y + z, 3) for x, y, z in zip(a, b, c)]
    if any(t.denominator != 1 for t in g):
        return None
    return M("Cho A%s, B%s, C%s. Tọa độ trọng tâm G của tam giác ABC là" % (vt(a), vt(b), vt(c)), vt(g), [vt([x + y + z for x, y, z in zip(a, b, c)]), vt([Fr(x + y, 2) for x, y in zip(a, b)]) if all((x + y) % 2 == 0 for x, y in zip(a, b)) else vt([t + 1 for t in g]), vt([-t for t in g]) if any(g) else vt([1, 1, 1])],
             "G = trung bình cộng tọa độ ba đỉnh.")


def u5():
    return U("vecto-va-cac-phep-toan-trong-khong-gian", "H",
             "Nhận biết vectơ trong không gian; tổng, hiệu, tích của vectơ với một số; quy tắc hình hộp; tích vô hướng của hai vectơ trong không gian.",
             "Vectơ và các phép toán trong không gian", "Vectơ trong không gian",
             "Phiếu bài tập Toán 12: vectơ trong không gian, quy tắc hình hộp, trọng tâm tứ diện, tích vô hướng, góc giữa hai vectơ. 100 câu có đáp án.",
             "Quy tắc hình hộp: AB + AD + AA' = AC'", "a · b = |a| · |b| · cos(a, b).",
             ["Các phép toán vectơ trong không gian giống trong mặt phẳng.",
              "Quy tắc hình hộp: tổng ba vectơ cạnh chung gốc bằng vectơ đường chéo.",
              "Tích vô hướng a · b = |a||b| cos(a, b); a ⊥ b ⇔ a · b = 0."],
             [("Hình hộp ABCD.A'B'C'D'", ["AB + AD + AA'."], "AC'."),
              ("|a| = 3, |b| = 4, góc 60°", ["3 · 4 · 1/2."], "6.")],
             [("Cộng độ dài thay cho cộng vectơ", "Tổng vectơ phải theo quy tắc hình bình hành, hình hộp."),
              ("Quên cos khi tính tích vô hướng", "a · b = |a||b| cos(a, b).")],
             [("Vectơ trong không gian dùng làm gì?", "Mô tả lực, vận tốc, độ dời trong không gian ba chiều."),
              ("Ba vectơ đồng phẳng là gì?", "Ba vectơ có giá cùng song song với một mặt phẳng.")],
             [S("Phép cộng vectơ", (mkn(m_vecto_kg, "vecto_kg"), 20)),
              S("Tích vô hướng", (mkn(m_vecto_kg, "vecto_kg"), 20)),
              S("Hình lập phương", (mkn(m_vecto_kg, "vecto_kg"), 20)),
              S("Luyện tập", (mkn(m_vecto_kg, "vecto_kg"), 20)),
              S("Luyện tập chung", (mkn(m_vecto_kg, "vecto_kg"), 20))])


def u6():
    return U("he-truc-toa-do-trong-khong-gian", "H",
             "Nhận biết hệ trục tọa độ Oxyz, tọa độ của điểm, của vectơ; biểu thức tọa độ của các phép toán vectơ; tích vô hướng, độ dài, trung điểm, trọng tâm; ứng dụng thực tế.",
             "Hệ trục tọa độ và tọa độ của vectơ trong không gian", "Tọa độ trong không gian",
             "Phiếu bài tập Toán 12: hệ tọa độ Oxyz, tọa độ vectơ, tổng hai vectơ, tích vô hướng, độ dài vectơ, trung điểm, trọng tâm tam giác. 100 câu có đáp án.",
             "a · b = x₁x₂ + y₁y₂ + z₁z₂", "|a| = √(x² + y² + z²); trung điểm: trung bình cộng tọa độ.",
             ["Vectơ AB = (x_B − x_A; y_B − y_A; z_B − z_A).",
              "Cộng, trừ, nhân số: thực hiện trên từng tọa độ.",
              "Tích vô hướng a · b = x₁x₂ + y₁y₂ + z₁z₂; độ dài |a| = √(x² + y² + z²)."],
             [("a = (1; 2; 3), b = (2; 0; −1)", ["a · b = 2 + 0 − 3."], "−1."),
              ("u = (2; 3; 6)", ["√(4 + 9 + 36)."], "7.")],
             [("Nhân tọa độ khi cộng vectơ", "Cộng từng tọa độ tương ứng."),
              ("Quên tọa độ z", "Trong không gian mỗi điểm có ba tọa độ.")],
             [("Hệ tọa độ Oxyz dùng ở đâu?", "Định vị máy bay, vệ tinh, đồ họa 3D…"),
              ("Hai vectơ cùng phương khi nào?", "Khi tọa độ tỉ lệ: a = kb.")],
             [S("Phép toán tọa độ", (mkn(m_toa_do_kg, "toa_do_kg"), 20)),
              S("Tích vô hướng", (mkn(m_toa_do_kg, "toa_do_kg"), 20)),
              S("Độ dài, trung điểm", (mkn(m_toa_do_kg, "toa_do_kg"), 20)),
              S("Luyện tập", (mkn(m_toa_do_kg, "toa_do_kg"), 20)),
              S("Luyện tập chung", (mkn(m_toa_do_kg, "toa_do_kg"), 20))])


# ------------------------------------------------------------ 7. Đo mức độ phân tán (ghép nhóm)
def m_phan_tan():
    w = ch([2, 5, 10])
    st = ch([0, 10, 20, 40, 150])
    k_ = 5
    fs = [ri(1, 12) for _ in range(k_)]
    groups = [(st + i * w, st + (i + 1) * w) for i in range(k_)]
    tbl = "<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr><th>Nhóm</th>%s</tr></thead><tbody><tr><td>Tần số</td>%s</tr></tbody></table>" % (
        "".join("<th>[%d; %d)</th>" % g for g in groups), "".join("<td style='text-align:center'>%d</td>" % f for f in fs))
    n = sum(fs)
    k = ri(0, 2)
    pre = "Cho mẫu số liệu ghép nhóm:%s" % tbl
    if k == 0:
        lo = next(a for (a, b), f in zip(groups, fs) if f)
        hi = next(b for (a, b), f in zip(reversed(groups), reversed(fs)) if f)
        return M(pre + " Khoảng biến thiên của mẫu số liệu là", num(hi - lo), [num(x) for x in (hi - lo - w, w, hi, k_ * w + w) if x != hi - lo], "R = đầu mút phải của nhóm cuối − đầu mút trái của nhóm đầu = %d − %d = %d." % (hi, lo, hi - lo))
    xs = [Fr(a + b, 2) for a, b in groups]
    mean = sum(f * x for f, x in zip(fs, xs)) / n
    var = sum(f * x * x for f, x in zip(fs, xs)) / n - mean * mean
    if k == 1:
        try:
            s = dz(var)
        except ValueError:
            return None
        return M(pre + " Phương sai của mẫu số liệu (dùng giá trị đại diện) là", s, [show(x) for x in (var * n / (n - 1), var + mean, var * 2)],
                 "x̄ = %s; s² = Σ fᵢxᵢ²/n − x̄² = %s." % (show(mean), s))
    sd = math.sqrt(var)
    a = "%.2f" % sd
    if a.endswith("0"):
        return None
    return M(pre + " Độ lệch chuẩn của mẫu số liệu (làm tròn đến hàng phần trăm) là", a.replace(".", ","),
             [("%.2f" % x).replace(".", ",") for x in (float(var), sd * 2, math.sqrt(var * n / (n - 1)))], "s = √s² = √%s ≈ %s." % (show(var), a.replace(".", ",")))


def m_tu_phan_vi():
    # tứ phân vị của mẫu ghép nhóm: Q = a + (n/4 − cf)/f · h
    w = ch([5, 10])
    st = ch([0, 20, 40, 150])
    fs = [ri(2, 12) for _ in range(5)]
    n = sum(fs)
    if n % 4:
        return None
    groups = [(st + i * w, st + (i + 1) * w) for i in range(5)]
    tbl = "<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr><th>Nhóm</th>%s</tr></thead><tbody><tr><td>Tần số</td>%s</tr></tbody></table>" % (
        "".join("<th>[%d; %d)</th>" % g for g in groups), "".join("<td style='text-align:center'>%d</td>" % f for f in fs))

    def q(p):
        pos = Fr(n * p, 4)
        cf = 0
        for (a, b), f in zip(groups, fs):
            if cf + f >= pos:
                return a + (pos - cf) / f * w, (a, b)
            cf += f
    q1, g1 = q(1)
    q3, g3 = q(3)
    which = ri(0, 2)
    try:
        if which == 0:
            return M("Cho mẫu số liệu ghép nhóm:%s Nhóm chứa tứ phân vị thứ nhất Q₁ là" % tbl, "[%d; %d)" % g1, ["[%d; %d)" % g for g in groups if g != g1], "n = %d; Q₁ ở vị trí n/4 = %d theo tần số tích lũy." % (n, n // 4))
        if which == 1:
            return M("Cho mẫu số liệu ghép nhóm:%s Nhóm chứa tứ phân vị thứ ba Q₃ là" % tbl, "[%d; %d)" % g3, ["[%d; %d)" % g for g in groups if g != g3], "n = %d; Q₃ ở vị trí 3n/4 = %d theo tần số tích lũy." % (n, 3 * n // 4))
        iq = q3 - q1
        s = "%.2f" % float(iq)
        return M("Cho mẫu số liệu ghép nhóm:%s Khoảng tứ phân vị Δ<sub>Q</sub> = Q₃ − Q₁ (làm tròn đến hàng phần trăm) là" % tbl, s.replace(".", ","),
                 [("%.2f" % float(x)).replace(".", ",") for x in (q3, q1, q3 + q1)], "Q₁ ≈ %s; Q₃ ≈ %s; Δ<sub>Q</sub> ≈ %s." % (("%.2f" % float(q1)).replace(".", ","), ("%.2f" % float(q3)).replace(".", ","), s.replace(".", ",")))
    except Exception:
        return None


def u7():
    return U("khoang-bien-thien-khoang-tu-phan-vi-do-lech-chuan", "T",
             "Tính khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn của mẫu số liệu ghép nhóm; ý nghĩa của các số đặc trưng đo mức độ phân tán.",
             "Số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm", "Phân tán của mẫu ghép nhóm",
             "Phiếu bài tập Toán 12: khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn của mẫu số liệu ghép nhóm. 100 câu có đáp án.",
             "s² = Σ fᵢxᵢ²/n − x̄²", "R = đầu mút phải nhóm cuối − đầu mút trái nhóm đầu; ΔQ = Q₃ − Q₁.",
             ["Khoảng biến thiên R: hiệu giữa đầu mút phải của nhóm cuối và đầu mút trái của nhóm đầu (có tần số khác 0).",
              "Tứ phân vị: Q = a + (vị trí − tần số tích lũy trước)/f · h.",
              "Phương sai s² = (Σ fᵢxᵢ²)/n − x̄² với xᵢ là giá trị đại diện; độ lệch chuẩn s = √s²."],
             [("[0; 10): 2, [10; 20): 6, [20; 30): 2", ["x̄ = 15; s² = (2 · 25 + 6 · 225 + 2 · 625)/10 − 225."], "s² = 20."),
              ("Khoảng biến thiên", ["30 − 0."], "30.")],
             [("Dùng số nhóm thay cho cỡ mẫu", "Chia cho n là tổng tần số."),
              ("Quên trừ x̄²", "s² = trung bình của x² trừ bình phương trung bình.")],
             [("Độ lệch chuẩn lớn có nghĩa gì?", "Số liệu phân tán xa giá trị trung bình."),
              ("Vì sao dùng khoảng tứ phân vị?", "Ít bị ảnh hưởng bởi các giá trị bất thường.")],
             [S("Khoảng biến thiên", (mkn(m_phan_tan, "phan_tan"), 20)),
              S("Tứ phân vị", (mkn(m_tu_phan_vi, "tu_phan_vi"), 20)),
              S("Phương sai, độ lệch chuẩn", (mkn(m_phan_tan, "phan_tan"), 20)),
              S("Luyện tập", (mkn(m_tu_phan_vi, "tu_phan_vi"), 10), (mkn(m_phan_tan, "phan_tan"), 10)),
              S("Luyện tập chung", (mkn(m_tu_phan_vi, "tu_phan_vi"), 10), (mkn(m_phan_tan, "phan_tan"), 10))])


# ------------------------------------------------------------ 8–10. Nguyên hàm, tích phân
def m_nguyen_ham():
    k = ri(0, 2)
    if k == 0:
        cs = [ri(-6, 6) for _ in range(ri(2, 4))]
        if cs[0] == 0:
            return None
        F = integ(cs)
        wrong = [pfr(deriv(cs)) + " + C", pfr([c for c in cs] + [0]) + " + C", pfr(integ(cs[:-1]) + [cs[-1]]) + " + C" if len(cs) > 1 else "x + C"]
        return M("Nguyên hàm của f(x) = %s là" % poly(cs), pfr(F) + " + C", wrong, "∫xⁿ dx = xⁿ⁺¹/(n + 1) + C.")
    rows = [("sin x", "−cos x + C", ["cos x + C", "−sin x + C", "sin x + C"]), ("cos x", "sin x + C", ["−sin x + C", "cos x + C", "−cos x + C"]),
            ("eˣ", "eˣ + C", ["x eˣ⁻¹ + C", "eˣ⁺¹/(x + 1) + C", "ln x + C"]), ("1/x (x &gt; 0)", "ln x + C", ["−1/x² + C", "eˣ + C", "x + C"]),
            ("1/cos² x", "tan x + C", ["cot x + C", "−tan x + C", "sin x + C"]), ("2ˣ", "2ˣ/ln 2 + C", ["2ˣ · ln 2 + C", "2ˣ⁺¹/(x + 1) + C", "2ˣ + C"]),
            ("e^(2x)", "e^(2x)/2 + C", ["2e^(2x) + C", "e^(2x) + C", "e^(2x + 1)/(2x + 1) + C"]), ("sin 2x", "−cos 2x / 2 + C", ["cos 2x / 2 + C", "−2 cos 2x + C", "−cos 2x + C"]),
            ("cos 3x", "sin 3x / 3 + C", ["3 sin 3x + C", "−sin 3x / 3 + C", "sin 3x + C"]), ("1/sin² x", "−cot x + C", ["cot x + C", "tan x + C", "−tan x + C"]),
            ("3ˣ", "3ˣ/ln 3 + C", ["3ˣ · ln 3 + C", "3ˣ⁺¹/(x + 1) + C", "3ˣ + C"]), ("√x", "2x√x/3 + C", ["1/(2√x) + C", "x√x + C", "3x√x/2 + C"])]
    if k == 1:
        a, ans, w = ch(rows)
        return M("Nguyên hàm của hàm số f(x) = %s là" % a, ans, w, "Dùng bảng nguyên hàm cơ bản.")
    cs = [ri(-4, 4) for _ in range(3)]
    if cs[0] == 0:
        return None
    F = integ(cs)
    x0 = ri(-2, 2)
    y0 = ri(-9, 9)
    c = y0 - sum(f * Fr(x0) ** (len(F) - 1 - i) for i, f in enumerate(F))
    Fc = F[:-1] + [c]
    return M("Tìm nguyên hàm F(x) của f(x) = %s thỏa mãn F(%s) = %s." % (poly(cs), sn(x0), sn(y0)), "F(x) = " + pfr(Fc), ["F(x) = " + pfr(F[:-1] + [c + 1]), "F(x) = " + pfr(F[:-1] + [Fr(y0)]) if Fr(y0) != c else "F(x) = " + pfr(F[:-1] + [c - 2]), "F(x) = " + pfr(F[:-1] + [-c]) if c else "F(x) = " + pfr(F[:-1] + [3])],
             "F(x) = %s + C; F(%s) = %s ⇒ C = %s." % (pfr(F), sn(x0), sn(y0), sn(c)))


def defint(cs, a, b):
    F = integ(cs)
    ev = lambda x: sum(f * Fr(x) ** (len(F) - 1 - i) for i, f in enumerate(F))
    return ev(b) - ev(a)


def m_tich_phan():
    k = ri(0, 3)
    if k == 0:
        cs = [ri(-5, 5) for _ in range(ri(2, 3))]
        a, b = sorted(R_sample(range(-3, 5), 2))
        I = defint(cs, a, b)
        return M("Tính ∫<sub>%s</sub><sup>%s</sup> (%s) dx" % (sn(a), sn(b), poly(cs)), sn(I), [sn(x) for x in (defint(cs, b, a), peval(cs, b) - peval(cs, a), I + 1)], "F(x) = %s; I = F(%s) − F(%s) = %s." % (pfr(integ(cs)), sn(b), sn(a), sn(I)))
    if k == 1:
        p, q = ri(-9, 9), ri(-9, 9)
        m, n = ri(1, 4), ri(-4, 4)
        if p == 0 or q == 0 or n == 0:
            return None
        expr = ("%sf(x)" % ("" if m == 1 else m)) + (" + " if n > 0 else " − ") + ("%sg(x)" % ("" if abs(n) == 1 else abs(n)))
        v = m * p + n * q
        return M("Biết ∫<sub>a</sub><sup>b</sup> f(x) dx = %s và ∫<sub>a</sub><sup>b</sup> g(x) dx = %s. Tính ∫<sub>a</sub><sup>b</sup> [%s] dx." % (sn(p), sn(q), expr), sn(v),
                 [sn(x) for x in (m * p - n * q, p + q, m * n * p * q, v + m) if x != v], "∫(%s) = %s · %s %s %s · %s = %s." % (expr, m, par(p), "+" if n > 0 else "−", abs(n), par(q), sn(v)))
    if k == 2:
        p, q = ri(-9, 9), ri(-9, 9)
        return M("Biết ∫<sub>1</sub><sup>3</sup> f(x) dx = %s và ∫<sub>3</sub><sup>5</sup> f(x) dx = %s. Tính ∫<sub>1</sub><sup>5</sup> f(x) dx." % (sn(p), sn(q)), sn(p + q), [sn(p - q), sn(q - p), sn(p * q)] if p - q != p + q else [sn(p * q + 1), sn(-p - q), sn(2 * p)],
                 "∫₁⁵ = ∫₁³ + ∫₃⁵ = %s." % sn(p + q))
    rows = [("∫<sub>0</sub><sup>π</sup> sin x dx", "2", ["0", "1", "−2"], "[−cos x]₀^π = 1 + 1 = 2."), ("∫<sub>0</sub><sup>π/2</sup> cos x dx", "1", ["0", "−1", "π/2"], "[sin x]₀^(π/2) = 1."),
            ("∫<sub>1</sub><sup>e</sup> (1/x) dx", "1", ["e", "e − 1", "0"], "[ln x]₁^e = 1."), ("∫<sub>0</sub><sup>1</sup> eˣ dx", "e − 1", ["e", "1", "e + 1"], "[eˣ]₀¹ = e − 1."),
            ("∫<sub>0</sub><sup>ln 2</sup> eˣ dx", "1", ["2", "ln 2", "e²"], "e^(ln 2) − 1 = 1."), ("∫<sub>0</sub><sup>π/4</sup> 1/cos² x dx", "1", ["√2/2", "0", "π/4"], "[tan x]₀^(π/4) = 1."),
            ("∫<sub>0</sub><sup>2π</sup> sin x dx", "0", ["2", "4", "−2"], "[−cos x]₀^(2π) = 0."), ("∫<sub>1</sub><sup>4</sup> √x dx", "14/3", ["7/3", "3", "2"], "[2x√x/3]₁⁴ = 16/3 − 2/3.")]
    q, a, w, e = ch(rows)
    return M("Tính %s" % q, a, w, e)


def m_ung_dung_tp():
    k = ri(0, 2)
    if k == 0:
        a = ri(1, 6)
        # diện tích giữa y = x² và y = a x (0 ≤ x ≤ a): a³/6
        return M("Diện tích hình phẳng giới hạn bởi y = x² và y = %s là" % (lin(a, 0) if a > 1 else "x"), show(Fr(a ** 3, 6)), [show(x) for x in (Fr(a ** 3, 3), Fr(a ** 3, 2), Fr(a ** 2, 6))],
                 "Hoành độ giao điểm x = 0, x = %d; S = ∫₀^%d (%s − x²) dx = %s." % (a, a, lin(a, 0) if a > 1 else "x", show(Fr(a ** 3, 6))))
    if k == 1:
        a = ri(1, 5)
        # V khi quay y = x, 0 ≤ x ≤ a quanh Ox: π a³/3 ; y = √x: π a²/2
        kind = ri(0, 1)
        if kind == 0:
            v = Fr(a ** 3, 3)
            return M("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = x, y = 0, x = 0, x = %d quanh trục Ox là" % a, "%sπ" % show(v), ["%sπ" % show(x) for x in (Fr(a ** 2, 2), Fr(a ** 3, 1), Fr(a ** 3, 6))],
                     "V = π∫₀^%d x² dx = %sπ." % (a, show(v)))
        v = Fr(a * a, 2)
        return M("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = √x, y = 0, x = %d quanh trục Ox là" % a, "%sπ" % show(v), ["%sπ" % show(x) for x in (Fr(2 * a ** 3, 3) if a > 1 else Fr(3, 2), Fr(a * a, 1), Fr(a, 2) if a > 1 else Fr(1, 3))],
                 "V = π∫₀^%d x dx = %sπ." % (a, show(v)))
    v0, a = ri(2, 20), ri(1, 5)
    t = ri(2, 8)
    s = v0 * t + Fr(a * t * t, 2)
    return M("Một vật chuyển động với vận tốc v(t) = %s (m/s). Quãng đường vật đi được từ t = 0 đến t = %d giây là" % (poly([a, v0], "t"), t), "%s m" % show(s), ["%s m" % show(x) for x in (v0 * t + a * t * t, Fr(v0 + a * t), v0 * t)],
             "s = ∫₀^%d (%s) dt = %s m." % (t, poly([a, v0], "t"), show(s)))


def _pi(v):
    return ("π" if v == 1 else "%sπ" % show(v))


def m_dt_hp():
    """Diện tích hình phẳng: nhiều dạng."""
    k = ri(0, 5)
    if k == 0:
        a = ri(1, 8)
        f = lin(a, 0) if a > 1 else "x"
        return M("Diện tích hình phẳng giới hạn bởi y = x² và y = %s là" % f, show(Fr(a ** 3, 6)),
                 [show(x) for x in (Fr(a ** 3, 3), Fr(a ** 3, 2), Fr(a ** 2, 6))],
                 "Hoành độ giao điểm x = 0, x = %d; S = ∫₀^%d (%s − x²) dx = %s." % (a, a, f, show(Fr(a ** 3, 6))))
    if k == 1:
        c = ri(1, 7)
        v = Fr(4 * c ** 3, 3)
        return M("Diện tích hình phẳng giới hạn bởi parabol y = x² và đường thẳng y = %d là" % (c * c), show(v),
                 [show(x) for x in (Fr(2 * c ** 3, 3), Fr(c ** 3, 3), Fr(2 * c ** 3, 1), Fr(4 * c ** 3, 1))],
                 "Giao tại x = ±%d; S = ∫₋%d^%d (%d − x²) dx = %s." % (c, c, c, c * c, show(v)))
    if k == 2:
        c = ri(1, 7)
        v = Fr(4 * c ** 3, 3)
        return M("Diện tích hình phẳng giới hạn bởi đồ thị y = %d − x² và trục hoành là" % (c * c), show(v),
                 [show(x) for x in (Fr(2 * c ** 3, 3), Fr(c ** 3, 3), Fr(2 * c ** 3, 1), Fr(8 * c ** 3, 3))],
                 "Đồ thị cắt Ox tại x = ±%d; S = ∫₋%d^%d (%d − x²) dx = %s." % (c, c, c, c * c, show(v)))
    if k == 3:
        a = ri(1, 6)
        v = Fr(a ** 4, 4)
        return M("Diện tích hình phẳng giới hạn bởi y = x³, trục hoành và hai đường thẳng x = 0, x = %d là" % a, show(v),
                 [show(x) for x in (Fr(a ** 4, 3), Fr(a ** 3, 3), Fr(3 * a ** 2), Fr(a ** 4, 2))],
                 "S = ∫₀^%d x³ dx = [x⁴/4]₀^%d = %s." % (a, a, show(v)))
    if k == 4:
        m, n = ri(1, 5), ri(0, 6)
        p, q = sorted(R_sample(range(0, 7), 2))
        v = Fr(m * (q * q - p * p), 2) + n * (q - p)
        f = lin(m, n) if (m, n) != (1, 0) else "x"
        return M("Diện tích hình phẳng giới hạn bởi đường thẳng y = %s, trục hoành và các đường x = %d, x = %d là" % (f, p, q), show(v),
                 [show(x) for x in (m * (q * q - p * p) + n * (q - p), Fr(m * q * q, 2) + n * q, v + q - p, Fr(m, 2) * (q - p) + n)],
                 "S = ∫_%d^%d (%s) dx = %s (hình thang vuông)." % (p, q, f, show(v)))
    a = ri(1, 6)
    v = Fr(a ** 3, 6)
    return M("Diện tích hình phẳng giới hạn bởi đồ thị y = x² − %s và trục hoành là" % (lin(a, 0) if a > 1 else "x"), show(v),
             [show(x) for x in (Fr(a ** 3, 3), -v, Fr(a ** 3, 2), Fr(a ** 2, 6))],
             "Giao Ox tại x = 0, x = %d; hàm âm trên (0; %d) nên S = ∫₀^%d |x² − %s| dx = %s." % (a, a, a, lin(a, 0) if a > 1 else "x", show(v)))


def m_v_tx():
    """Thể tích khối tròn xoay quanh Ox."""
    k = ri(0, 5)
    a = ri(1, 9)
    if k == 0:
        v = Fr(a ** 3, 3)
        return M("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = x, y = 0, x = 0, x = %d quanh trục Ox là" % a, _pi(v),
                 [_pi(x) for x in (Fr(a ** 2, 2), Fr(a ** 3, 1), Fr(a ** 3, 6))], "V = π∫₀^%d x² dx = %s." % (a, _pi(v)))
    if k == 1:
        v = Fr(a * a, 2)
        return M("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = √x, y = 0, x = %d quanh trục Ox là" % a, _pi(v),
                 [_pi(x) for x in (Fr(2 * a ** 3, 3), Fr(a * a, 1), Fr(a, 2), Fr(a * a, 3))], "V = π∫₀^%d x dx = %s." % (a, _pi(v)))
    if k == 2:
        v = Fr(a ** 5, 5)
        return M("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = x², y = 0, x = 0, x = %d quanh trục Ox là" % a, _pi(v),
                 [_pi(x) for x in (Fr(a ** 3, 3), Fr(a ** 4, 4), Fr(a ** 5, 3))], "V = π∫₀^%d x⁴ dx = %s." % (a, _pi(v)))
    if k == 3:
        r, h = ri(1, 9), ri(2, 12)
        return M("Quay hình chữ nhật giới hạn bởi y = %d, y = 0, x = 0, x = %d quanh trục Ox được một hình trụ. Thể tích hình trụ là" % (r, h), _pi(Fr(r * r * h)),
                 [_pi(x) for x in (Fr(r * h), Fr(r * r * h, 3), Fr(2 * r * h))], "V = π∫₀^%d %d² dx = %s." % (h, r, _pi(Fr(r * r * h))))
    if k == 4:
        m, h = ri(1, 4), ri(1, 6)
        v = Fr(m * m * h ** 3, 3)
        f = lin(m, 0) if m > 1 else "x"
        return M("Quay tam giác giới hạn bởi y = %s, y = 0, x = %d quanh trục Ox được một hình nón. Thể tích hình nón là" % (f, h), _pi(v),
                 [_pi(x) for x in (Fr(m * m * h ** 3), Fr(m * h * h, 2), Fr(m * h ** 3, 3))],
                 "V = π∫₀^%d (%s)² dx = %s (bằng ⅓πr²h với r = %d, h = %d)." % (h, f, _pi(v), m * h, h))
    r = ri(1, 6)
    v = Fr(4 * r ** 3, 3)
    return M("Quay nửa hình tròn giới hạn bởi y = √(%d − x²) và trục hoành quanh trục Ox được một khối cầu. Thể tích khối cầu là" % (r * r), _pi(v),
             [_pi(x) for x in (Fr(2 * r ** 3, 3), Fr(4 * r ** 2), Fr(r ** 3, 3), Fr(4 * r ** 3))],
             "V = π∫₋%d^%d (%d − x²) dx = %s = ⁴⁄₃πr³ với r = %d." % (r, r, r * r, _pi(v), r))


def m_qd():
    """Quãng đường từ vận tốc."""
    k = ri(0, 3)
    if k == 0:
        v0, a, t = ri(2, 20), ri(1, 5), ri(2, 8)
        s_ = v0 * t + Fr(a * t * t, 2)
        return M("Một vật chuyển động với vận tốc v(t) = %s (m/s). Quãng đường vật đi được từ t = 0 đến t = %d giây là" % (poly([a, v0], "t"), t),
                 "%s m" % show(s_), ["%s m" % show(x) for x in (v0 * t + a * t * t, Fr(v0 + a * t), v0 * t)],
                 "s = ∫₀^%d (%s) dt = %s m." % (t, poly([a, v0], "t"), show(s_)))
    if k == 1:
        a = ch([2, 4, 5, 8, 10])
        t0 = ri(2, 6)
        v0 = a * t0
        s_ = Fr(v0 * t0, 2)
        return M("Một ô tô đang chạy với vận tốc %d m/s thì hãm phanh, từ đó chuyển động chậm dần với v(t) = %d − %dt (m/s). Từ lúc hãm phanh đến khi dừng hẳn, ô tô đi thêm được bao nhiêu mét?" % (v0, v0, a),
                 "%s m" % show(s_), ["%s m" % show(x) for x in (v0 * t0, Fr(v0, a), Fr(v0 * v0, a), s_ + t0)],
                 "Ô tô dừng khi v = 0 ⇒ t = %d s. s = ∫₀^%d (%d − %dt) dt = %s m." % (t0, t0, v0, a, show(s_)))
    if k == 2:
        c, t = ri(1, 4), ri(1, 5)
        s_ = c * t ** 3
        return M("Một vật chuyển động với vận tốc v(t) = %st² (m/s). Quãng đường vật đi được trong %d giây đầu là" % (sn(3 * c), t),
                 "%s m" % num(s_), ["%s m" % num(x) for x in (3 * c * t * t, 6 * c * t, Fr(3 * c * t ** 3, 2), c * t * t)],
                 "s = ∫₀^%d %dt² dt = %dt³ |₀^%d = %s m." % (t, 3 * c, c, t, num(s_)))
    v0, a = ri(2, 12), ri(1, 4)
    t1, t2 = sorted(R_sample(range(1, 9), 2))
    s_ = v0 * (t2 - t1) + Fr(a * (t2 * t2 - t1 * t1), 2)
    return M("Một vật chuyển động với vận tốc v(t) = %s (m/s). Quãng đường vật đi được từ giây thứ %d đến giây thứ %d là" % (poly([a, v0], "t"), t1, t2),
             "%s m" % show(s_), ["%s m" % show(x) for x in (v0 * t2 + Fr(a * t2 * t2, 2), v0 * (t2 - t1) + a * (t2 * t2 - t1 * t1), Fr(v0 + a * t2) - Fr(v0 + a * t1), s_ + v0)],
             "s = ∫_%d^%d (%s) dt = %s m." % (t1, t2, poly([a, v0], "t"), show(s_)))


UDTP = [("Diện tích hình phẳng giới hạn bởi y = f(x), y = g(x), x = a, x = b được tính bằng công thức nào?", "S = ∫ₐᵇ |f(x) − g(x)| dx",
         ["S = ∫ₐᵇ (f(x) − g(x)) dx", "S = π∫ₐᵇ |f(x) − g(x)| dx", "S = ∫ₐᵇ (f(x) + g(x)) dx"], "Diện tích luôn dương nên lấy trị tuyệt đối của hiệu."),
        ("Thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi y = f(x), y = 0, x = a, x = b quanh Ox là", "V = π∫ₐᵇ f²(x) dx",
         ["V = ∫ₐᵇ f²(x) dx", "V = π∫ₐᵇ f(x) dx", "V = 2π∫ₐᵇ f(x) dx"], "Mỗi lát cắt là hình tròn bán kính |f(x)|, diện tích πf²(x)."),
        ("Vật có vận tốc v(t). Quãng đường đi được từ t = a đến t = b (v(t) ≥ 0) là", "∫ₐᵇ v(t) dt",
         ["v(b) − v(a)", "v'(b) − v'(a)", "∫ₐᵇ v'(t) dt"], "Quãng đường là tích phân của vận tốc."),
        ("Vật thể có diện tích thiết diện vuông góc với Ox tại x là S(x), a ≤ x ≤ b. Thể tích vật thể là", "V = ∫ₐᵇ S(x) dx",
         ["V = π∫ₐᵇ S(x) dx", "V = ∫ₐᵇ S²(x) dx", "V = S(b) − S(a)"], "Cộng các lát cắt mỏng: V = ∫S(x) dx."),
        ("Nếu f(x) ≤ 0 trên [a; b] thì diện tích hình phẳng giới hạn bởi y = f(x), Ox, x = a, x = b bằng", "−∫ₐᵇ f(x) dx",
         ["∫ₐᵇ f(x) dx", "π∫ₐᵇ f(x) dx", "0"], "Tích phân âm, diện tích là số đối của nó."),
        ("Muốn tìm cận khi tính diện tích giữa hai đồ thị y = f(x) và y = g(x), ta giải phương trình nào?", "f(x) = g(x)",
         ["f(x) = 0", "f'(x) = g'(x)", "f(x) + g(x) = 0"], "Cận là hoành độ giao điểm của hai đồ thị.")]


def u8():
    return U("nguyen-ham", "S",
             "Nhận biết khái niệm nguyên hàm; tính nguyên hàm của hàm số lũy thừa, lượng giác, mũ; các tính chất cơ bản; tìm nguyên hàm thỏa mãn điều kiện cho trước.",
             "Nguyên hàm", "Nguyên hàm",
             "Phiếu bài tập Toán 12: nguyên hàm của đa thức, hàm lượng giác, hàm mũ, bảng nguyên hàm cơ bản, tìm nguyên hàm thỏa mãn điều kiện. 100 câu có đáp án.",
             "∫xⁿ dx = xⁿ⁺¹/(n + 1) + C (n ≠ −1)", "F'(x) = f(x); các nguyên hàm sai khác một hằng số C.",
             ["F là nguyên hàm của f khi F'(x) = f(x).",
              "∫xⁿ dx = xⁿ⁺¹/(n + 1) + C; ∫sin x dx = −cos x + C; ∫cos x dx = sin x + C; ∫eˣ dx = eˣ + C.",
              "Tìm F thỏa F(x₀) = y₀: tính nguyên hàm rồi thay để tìm C."],
             [("∫(3x² − 4x) dx", ["x³ − 2x² + C."], "x³ − 2x² + C."),
              ("F(0) = 5", ["C = 5."], "F(x) = x³ − 2x² + 5.")],
             [("∫x² dx = 2x + C", "Đó là đạo hàm; nguyên hàm là x³/3 + C."),
              ("∫sin x dx = cos x + C", "∫sin x dx = −cos x + C.")],
             [("Nguyên hàm và đạo hàm liên quan thế nào?", "Là hai phép toán ngược nhau."),
              ("Vì sao có + C?", "Đạo hàm của hằng số bằng 0 nên có vô số nguyên hàm.")],
             [S("Nguyên hàm của đa thức", (mkn(m_nguyen_ham, "nguyen_ham"), 20)),
              S("Bảng nguyên hàm", (mkn(m_nguyen_ham, "nguyen_ham"), 20)),
              S("Nguyên hàm thỏa điều kiện", (mkn(m_nguyen_ham, "nguyen_ham"), 20)),
              S("Luyện tập", (mkn(m_nguyen_ham, "nguyen_ham"), 20)),
              S("Luyện tập chung", (mkn(m_nguyen_ham, "nguyen_ham"), 20))])


def u9():
    return U("tich-phan", "S",
             "Nhận biết định nghĩa và tính chất của tích phân; công thức Newton – Leibniz; tính tích phân của các hàm số sơ cấp cơ bản.",
             "Tích phân", "Tích phân",
             "Phiếu bài tập Toán 12: tích phân, công thức Newton – Leibniz, tính chất tuyến tính, tính chất cộng đoạn, tích phân của hàm lượng giác, mũ. 100 câu có đáp án.",
             "∫ₐᵇ f(x) dx = F(b) − F(a)", "∫ₐᶜ = ∫ₐᵇ + ∫ᵦᶜ; ∫ₐᵇ (kf + g) = k∫f + ∫g.",
             ["Tìm một nguyên hàm F của f.",
              "Tích phân ∫ₐᵇ f(x) dx = F(b) − F(a) (Newton – Leibniz).",
              "Tính chất: tuyến tính, cộng đoạn, đổi cận thì đổi dấu."],
             [("∫₀² 3x² dx", ["[x³]₀² = 8."], "8."),
              ("∫₁³ f = 2, ∫₃⁵ f = 4", ["2 + 4."], "∫₁⁵ f = 6.")],
             [("Tính F(a) − F(b)", "Là F(b) − F(a): cận trên trừ cận dưới."),
              ("∫(fg) = ∫f · ∫g", "Không có tính chất này.")],
             [("Tích phân có ý nghĩa hình học gì?", "Diện tích có dấu của hình phẳng dưới đồ thị."),
              ("Tích phân có cần + C không?", "Không, vì C bị triệt tiêu khi lấy F(b) − F(a).")],
             [S("Newton – Leibniz", (mkn(m_tich_phan, "tich_phan"), 20)),
              S("Tính chất tích phân", (mkn(m_tich_phan, "tich_phan"), 20)),
              S("Hàm lượng giác, mũ", (mkn(m_tich_phan, "tich_phan"), 20)),
              S("Luyện tập", (mkn(m_tich_phan, "tich_phan"), 20)),
              S("Luyện tập chung", (mkn(m_tich_phan, "tich_phan"), 20))])


def u10():
    return U("ung-dung-hinh-hoc-cua-tich-phan", "S",
             "Tính diện tích hình phẳng giới hạn bởi các đồ thị; tính thể tích vật thể, khối tròn xoay bằng tích phân; giải bài toán thực tế (quãng đường từ vận tốc).",
             "Ứng dụng hình học của tích phân", "Ứng dụng tích phân",
             "Phiếu bài tập Toán 12: diện tích hình phẳng, thể tích khối tròn xoay quanh Ox, quãng đường từ vận tốc bằng tích phân. 100 câu có đáp án.",
             "S = ∫ₐᵇ |f(x) − g(x)| dx", "Khối tròn xoay quanh Ox: V = π∫ₐᵇ f²(x) dx.",
             ["Tìm hoành độ giao điểm để có cận a, b.",
              "Diện tích S = ∫ₐᵇ |f(x) − g(x)| dx.",
              "Thể tích khi quay quanh Ox: V = π∫ₐᵇ [f(x)]² dx; quãng đường s = ∫ v(t) dt."],
             [("y = x² và y = 2x", ["Giao tại 0 và 2; ∫₀² (2x − x²) dx."], "4/3."),
              ("Quay y = x, 0 ≤ x ≤ 3", ["π∫₀³ x² dx."], "9π.")],
             [("Quên trị tuyệt đối", "Diện tích luôn dương; lấy hàm trên trừ hàm dưới."),
              ("Quên bình phương f khi tính thể tích", "V = π∫f²(x) dx.")],
             [("Tích phân dùng tính thể tích như thế nào?", "Cộng các lát cắt mỏng có diện tích S(x): V = ∫S(x) dx."),
              ("Quãng đường liên quan gì đến tích phân?", "Quãng đường là tích phân của vận tốc theo thời gian.")],
             [S("Diện tích hình phẳng", (mkn(m_dt_hp, "dt_hp"), 18), (mkn(bank([UDTP[0], UDTP[4], UDTP[5]]), "udtp1"), 2)),
              S("Thể tích khối tròn xoay", (mkn(m_v_tx, "v_tx"), 17), (mkn(bank([UDTP[1], UDTP[3]]), "udtp2"), 1), (mkn(m_dt_hp, "dt_hp"), 2)),
              S("Quãng đường", (mkn(m_qd, "qd"), 18), (mkn(bank(UDTP[2:3]), "udtp3"), 1), (mkn(m_v_tx, "v_tx"), 1)),
              S("Luyện tập", (mkn(m_dt_hp, "dt_hp"), 7), (mkn(m_v_tx, "v_tx"), 7), (mkn(m_qd, "qd"), 6)),
              S("Luyện tập chung", (mkn(m_dt_hp, "dt_hp"), 7), (mkn(m_v_tx, "v_tx"), 6), (mkn(m_qd, "qd"), 7))])


# ------------------------------------------------------------ 11–12. Mặt phẳng, đường thẳng, mặt cầu
def pl(n, d):
    """ax + by + cz + d = 0"""
    s = terms([(n[0], "x"), (n[1], "y"), (n[2], "z"), (d, "")])
    return s + " = 0"


def m_mat_phang():
    k = ri(0, 3)
    n = rv()
    if not any(n) or n.count(0) > 1:
        return None
    d = ri(-9, 9)
    if k == 0:
        return M("Một vectơ pháp tuyến của mặt phẳng (P): %s là" % pl(n, d), vt(n), [vt(n[:2] + [d]), vt([n[1], n[0], n[2]]) if n[0] != n[1] else vt([n[0], n[1], -n[2]]) if n[2] else vt([n[0], n[1], 1]), vt([n[0], n[1], n[2] + 1])],
                 "Mặt phẳng ax + by + cz + d = 0 có vectơ pháp tuyến (a; b; c).")
    if k == 1:
        p = rv()
        dd = -sum(x * y for x, y in zip(n, p))
        return M("Phương trình mặt phẳng đi qua M%s và có vectơ pháp tuyến n = %s là" % (vt(p), vt(n)), pl(n, dd), [pl(n, -dd) if dd else pl(n, 1), pl(p, -sum(x * y for x, y in zip(n, p))) if p != n and any(p) else pl(n, dd + 1), pl(n, dd + 2)],
                 "a(x − x₀) + b(y − y₀) + c(z − z₀) = 0 ⇒ %s." % pl(n, dd))
    if k == 2:
        tri = [(1, 2, 2, 3), (2, 3, 6, 7), (2, 1, 2, 3), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 2, 3, 7)]
        a, b, c, m = ch(tri)
        n = [a * ch([1, -1]), b * ch([1, -1]), c * ch([1, -1])]
        p = rv()
        val = sum(x * y for x, y in zip(n, p))
        # chọn d sao cho |val + d| chia hết cho m
        t = ri(1, 4) * m
        d = t - val if ri(0, 1) else -t - val
        dist = Fr(abs(val + d), m)
        return M("Khoảng cách từ điểm M%s đến mặt phẳng (P): %s là" % (vt(p), pl(n, d)), show(dist), [show(x) for x in (Fr(abs(val + d)), Fr(abs(val + d), m * m), dist + 1)],
                 "d = |%s| / √(%d + %d + %d) = %d/%d = %s." % (sn(val + d), a * a, b * b, c * c, abs(val + d), m, show(dist)))
    a, b, c = ri(1, 9), ri(1, 9), ri(1, 9)
    return M("Phương trình mặt phẳng đi qua ba điểm A(%d; 0; 0), B(0; %d; 0), C(0; 0; %d) là" % (a, b, c), "x/%d + y/%d + z/%d = 1" % (a, b, c),
             ["x/%d + y/%d + z/%d = 0" % (a, b, c), "%dx + %dy + %dz = 1" % (a, b, c), "x/%d + y/%d + z/%d = 1" % (b, c, a) if len({a, b, c}) > 1 else "x + y + z = %d" % (a + 1)], "Phương trình mặt phẳng theo đoạn chắn.")


def m_duong_thang():
    k = ri(0, 3)
    if k == 0:
        p, u = rv(), rv()
        if not all(u):
            return None
        return M("Đường thẳng d: (x %s)/%s = (y %s)/%s = (z %s)/%s có một vectơ chỉ phương là" % (pm(p[0]), sn(u[0]), pm(p[1]), sn(u[1]), pm(p[2]), sn(u[2])), vt(u),
                 [vt(p), vt([-x for x in p]) if any(p) else vt([1, 1, 1]), vt([u[0], u[1], -u[2]])], "Mẫu số của phương trình chính tắc là tọa độ vectơ chỉ phương.")
    if k == 1:
        p, u = rv(), rv()
        if not all(u):
            return None
        return M("Đường thẳng d: (x %s)/%s = (y %s)/%s = (z %s)/%s đi qua điểm nào?" % (pm(p[0]), sn(u[0]), pm(p[1]), sn(u[1]), pm(p[2]), sn(u[2])), "M" + vt(p),
                 ["M" + vt([-x for x in p]) if any(p) else "M(1; 1; 1)", "M" + vt(u), "M" + vt([x + 1 for x in p])], "Điểm (x₀; y₀; z₀) với x − x₀, y − y₀, z − z₀ ở tử số.")
    if k == 2:
        c = rv()
        r = ri(1, 9)
        return M("Mặt cầu tâm I%s, bán kính %d có phương trình là" % (vt(c), r), sph(c, r * r), [sph([-x for x in c], r * r) if any(c) else sph([1, 0, 0], r * r), sph(c, r), sph(c, 2 * r)], "(x − a)² + (y − b)² + (z − c)² = R².")
    c = rv()
    r2 = ri(1, 10) ** 2 * ch([1, 1, 2, 3])
    rr = int(math.isqrt(r2))
    R = num(rr) if rr * rr == r2 else sqrt_s(r2)
    return M("Mặt cầu (S): %s có tâm I và bán kính R là" % sph(c, r2), "I%s, R = %s" % (vt(c), R), ["I%s, R = %s" % (vt([-x for x in c]), R) if any(c) else "I(1; 1; 1), R = %s" % R, "I%s, R = %s" % (vt(c), num(r2)), "I%s, R = %s" % (vt([-x for x in c]), num(r2)) if any(c) else "I(0; 0; 0), R = %s" % num(r2 + 1)],
             "So sánh với (x − a)² + (y − b)² + (z − c)² = R².")


def pm(v):
    return "− %d" % v if v > 0 else ("+ %d" % -v if v < 0 else "− 0")


def sq(v, var):
    if v == 0:
        return var + "²"
    return "(%s %s)²" % (var, "− %d" % v if v > 0 else "+ %d" % -v)


def sph(c, r2):
    return "%s + %s + %s = %s" % (sq(c[0], "x"), sq(c[1], "y"), sq(c[2], "z"), num(r2))


def u11():
    return U("phuong-trinh-mat-phang", "H",
             "Nhận biết vectơ pháp tuyến của mặt phẳng; lập phương trình mặt phẳng; điều kiện hai mặt phẳng song song, vuông góc; khoảng cách từ một điểm đến mặt phẳng.",
             "Phương trình mặt phẳng", "Phương trình mặt phẳng",
             "Phiếu bài tập Toán 12: vectơ pháp tuyến, phương trình mặt phẳng qua một điểm, phương trình theo đoạn chắn, khoảng cách từ điểm đến mặt phẳng. 100 câu có đáp án.",
             "a(x − x₀) + b(y − y₀) + c(z − z₀) = 0", "d(M, (P)) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²).",
             ["Mặt phẳng ax + by + cz + d = 0 có vectơ pháp tuyến n = (a; b; c).",
              "Qua M(x₀; y₀; z₀) với pháp tuyến (a; b; c): a(x − x₀) + b(y − y₀) + c(z − z₀) = 0.",
              "Khoảng cách d = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²)."],
             [("Qua M(1; 2; 3), n = (2; −1; 1)", ["2(x − 1) − (y − 2) + (z − 3) = 0."], "2x − y + z − 3 = 0."),
              ("M(1; 1; 1) đến x + 2y + 2z − 2 = 0", ["|1 + 2 + 2 − 2| / 3."], "1.")],
             [("Lấy hệ số tự do làm tọa độ pháp tuyến", "Pháp tuyến là các hệ số của x, y, z."),
              ("Quên trị tuyệt đối ở tử số", "Khoảng cách không âm.")],
             [("Mặt phẳng song song với Oxy có dạng gì?", "z = c."),
              ("Phương trình đoạn chắn dùng khi nào?", "Khi biết ba giao điểm với ba trục tọa độ.")],
             [S("Vectơ pháp tuyến", (mkn(m_mat_phang, "mat_phang"), 20)),
              S("Lập phương trình mặt phẳng", (mkn(m_mat_phang, "mat_phang"), 20)),
              S("Khoảng cách", (mkn(m_mat_phang, "mat_phang"), 20)),
              S("Luyện tập", (mkn(m_mat_phang, "mat_phang"), 20)),
              S("Luyện tập chung", (mkn(m_mat_phang, "mat_phang"), 20))])


def u12():
    return U("phuong-trinh-duong-thang-va-mat-cau", "H",
             "Nhận biết vectơ chỉ phương của đường thẳng; phương trình tham số, chính tắc của đường thẳng; vị trí tương đối; góc; phương trình mặt cầu, tâm và bán kính.",
             "Phương trình đường thẳng và mặt cầu trong không gian", "Đường thẳng và mặt cầu",
             "Phiếu bài tập Toán 12: vectơ chỉ phương, phương trình chính tắc của đường thẳng, điểm thuộc đường thẳng, phương trình mặt cầu, tâm và bán kính. 100 câu có đáp án.",
             "(x − x₀)/a = (y − y₀)/b = (z − z₀)/c", "Mặt cầu: (x − a)² + (y − b)² + (z − c)² = R².",
             ["Đường thẳng qua M(x₀; y₀; z₀) với vectơ chỉ phương (a; b; c): x = x₀ + at, y = y₀ + bt, z = z₀ + ct.",
              "Phương trình chính tắc (khi a, b, c ≠ 0): (x − x₀)/a = (y − y₀)/b = (z − z₀)/c.",
              "Mặt cầu tâm I(a; b; c), bán kính R: (x − a)² + (y − b)² + (z − c)² = R²."],
             [("(x − 1)/2 = (y + 3)/1 = z/(−4)", ["Mẫu số (2; 1; −4)."], "u = (2; 1; −4), qua M(1; −3; 0)."),
              ("Tâm I(1; −2; 0), R = 3", ["(x − 1)² + (y + 2)² + z² = 9."], "(x − 1)² + (y + 2)² + z² = 9.")],
             [("Đọc tâm mặt cầu sai dấu", "(x + 2)² ứng với a = −2."),
              ("Viết R² thành R", "Vế phải là R² (bình phương bán kính).")],
             [("Đường thẳng trong không gian có phương trình tổng quát không?", "Thường dùng phương trình tham số hoặc chính tắc."),
              ("Mặt cầu xuất hiện ở đâu?", "Vùng phủ sóng của trạm phát, quả bóng, Trái Đất…")],
             [S("Vectơ chỉ phương", (mkn(m_duong_thang, "duong_thang"), 20)),
              S("Điểm thuộc đường thẳng", (mkn(m_duong_thang, "duong_thang"), 20)),
              S("Phương trình mặt cầu", (mkn(m_duong_thang, "duong_thang"), 20)),
              S("Luyện tập", (mkn(m_duong_thang, "duong_thang"), 20)),
              S("Luyện tập chung", (mkn(m_duong_thang, "duong_thang"), 20))])


# ------------------------------------------------------------ 13–14. Xác suất có điều kiện, Bayes
def m_xs_dk():
    k = ri(0, 2)
    if k == 0:
        pb = Fr(ri(2, 9), 10)
        pab = Fr(ri(1, int(pb * 10) - 1), 10) if pb > Fr(1, 10) else None
        if pab is None:
            return None
        return M("Cho P(B) = %s, P(AB) = %s. Tính P(A | B)." % (dz(pb), dz(pab)), show(pab / pb), [show(x) for x in (pab * pb, pb / pab, pab)] if pab / pb != pab else [show(pab * pb), show(1 - pab), show(pb)],
                 "P(A | B) = P(AB) / P(B) = %s : %s = %s." % (dz(pab), dz(pb), show(pab / pb)))
    if k == 1:
        n = ri(20, 40)
        g = ri(8, n - 8)
        gk = ri(2, g - 2)
        return M("Một lớp có %d học sinh, trong đó %d nữ. Có %d nữ và một số nam đạt loại giỏi. Chọn ngẫu nhiên một học sinh nữ. Xác suất học sinh đó đạt loại giỏi là" % (n, g, gk), show(Fr(gk, g)),
                 [show(x) for x in (Fr(gk, n), Fr(g, n), Fr(gk, n - g) if n - g > gk else Fr(g - gk, g))], "Biết đã chọn nữ: P = %d/%d." % (gk, g))
    r, w = ri(3, 8), ri(2, 7)
    return M("Hộp có %d bi đỏ và %d bi xanh. Lấy lần lượt hai bi không hoàn lại. Biết lần thứ nhất lấy được bi đỏ, xác suất lần thứ hai lấy được bi đỏ là" % (r, w), show(Fr(r - 1, r + w - 1)),
             [show(x) for x in (Fr(r, r + w), Fr(r - 1, r + w), Fr(r * (r - 1), (r + w) * (r + w - 1)))], "Còn %d bi đỏ trong %d bi: %d/%d." % (r - 1, r + w - 1, r - 1, r + w - 1))


def m_bayes():
    k = ri(0, 2)
    pa = Fr(ri(1, 9), 10)
    p1, p2 = Fr(ri(14, 19), 20), Fr(ri(14, 19), 20)
    if p1 == p2:
        return None
    tot = pa * p1 + (1 - pa) * p2
    if k == 0:
        try:
            s = dz(tot)
        except ValueError:
            return None
        return M("Nhà máy có hai dây chuyền: dây chuyền I sản xuất %s%% sản phẩm với tỉ lệ đạt chuẩn %s%%, dây chuyền II sản xuất phần còn lại với tỉ lệ đạt chuẩn %s%%. Lấy ngẫu nhiên một sản phẩm. Xác suất sản phẩm đạt chuẩn là" % (pct(pa), pct(p1), pct(p2)),
                 s, [show(x) for x in ((p1 + p2) / 2, pa * p1, p1 * p2)], "Công thức xác suất toàn phần: P = %s · %s + %s · %s = %s." % (dz(pa), dz(p1), dz(1 - pa), dz(p2), s))
    if k == 1:
        post = pa * p1 / tot
        s = "%.2f" % float(post)
        return M("Nhà máy có hai dây chuyền: dây chuyền I sản xuất %s%% sản phẩm với tỉ lệ đạt chuẩn %s%%, dây chuyền II sản xuất phần còn lại với tỉ lệ đạt chuẩn %s%%. Lấy ngẫu nhiên một sản phẩm đạt chuẩn. Xác suất sản phẩm đó do dây chuyền I sản xuất (làm tròn đến hàng phần trăm) là" % (pct(pa), pct(p1), pct(p2)),
                 s.replace(".", ","), [("%.2f" % float(x)).replace(".", ",") for x in (pa * p1, pa, 1 - post)], "Bayes: P(I | đạt) = %s · %s / %s ≈ %s." % (dz(pa), dz(p1), dz(tot) if (tot * 10000).denominator == 1 else show(tot), s.replace(".", ",")))
    prev = Fr(ch([1, 2, 5]), 100)
    sens, fp = Fr(ch([90, 95, 98]), 100), Fr(ch([2, 5, 10]), 100)
    t = prev * sens + (1 - prev) * fp
    post = prev * sens / t
    s = "%.2f" % float(post)
    return M("Một bệnh có tỉ lệ mắc %s%% trong cộng đồng. Xét nghiệm cho kết quả dương tính với %s%% người mắc bệnh và %s%% người không mắc bệnh. Một người có kết quả dương tính. Xác suất người đó mắc bệnh (làm tròn đến hàng phần trăm) là" % (pct(prev), pct(sens), pct(fp)),
             s.replace(".", ","), [("%.2f" % float(x)).replace(".", ",") for x in (sens, 1 - fp, prev * sens)], "P = %s · %s / (%s · %s + %s · %s) ≈ %s." % (dz(prev), dz(sens), dz(prev), dz(sens), dz(1 - prev), dz(fp), s.replace(".", ",")))


_URN = [("Hộp I có %d bi đỏ và %d bi xanh, hộp II có %d bi đỏ và %d bi xanh. Chọn ngẫu nhiên một hộp (mỗi hộp có xác suất ½) rồi lấy ngẫu nhiên một bi.", "bi đỏ", "hộp I"),
        ("Túi I có %d viên kẹo cam và %d viên kẹo chanh, túi II có %d viên kẹo cam và %d viên kẹo chanh. Chọn ngẫu nhiên một túi (mỗi túi có xác suất ½) rồi lấy ngẫu nhiên một viên.", "kẹo cam", "túi I"),
        ("Lớp A có %d bạn nữ và %d bạn nam, lớp B có %d bạn nữ và %d bạn nam. Chọn ngẫu nhiên một lớp (mỗi lớp có xác suất ½) rồi chọn ngẫu nhiên một bạn.", "bạn nữ", "lớp A")]


def m_bayes2():
    """Hộp bi, ba nhà máy, cây xác suất."""
    k = ri(0, 4)
    if k <= 1:
        t, what, first = ch(_URN)
        r1, g1, r2, g2 = ri(1, 8), ri(1, 8), ri(1, 8), ri(1, 8)
        p1, p2 = Fr(r1, r1 + g1), Fr(r2, r2 + g2)
        if p1 == p2:
            return None
        tot = (p1 + p2) / 2
        q = t % (r1, g1, r2, g2)
        if k == 0:
            return M(q + " Xác suất lấy được %s là" % what, fq(tot), [fq(x) for x in (p1 + p2, Fr(r1 + r2, r1 + g1 + r2 + g2) if Fr(r1 + r2, r1 + g1 + r2 + g2) != tot else p1 * p2, p1, p2)],
                     "P = ½ · %s + ½ · %s = %s." % (fq(p1), fq(p2), fq(tot)))
        post = p1 / 2 / tot
        return M(q + " Biết kết quả lấy được là %s. Xác suất đã chọn %s là" % (what, first), fq(post), [fq(x) for x in (p1, p1 / 2, tot, 1 - post)],
                 "P(%s) = %s; Bayes: (½ · %s) : %s = %s." % (what, fq(tot), fq(p1), fq(tot), fq(post)))
    if k <= 3:
        sh = ch([(50, 30, 20), (40, 35, 25), (45, 30, 25), (60, 25, 15), (20, 30, 50), (30, 30, 40)])
        df = sorted(R_sample([1, 2, 3, 4, 5, 6], 3))
        R_sh = [Fr(x, 100) for x in sh]
        D = [Fr(x, 100) for x in df]
        tot = sum(a * b for a, b in zip(R_sh, D))
        q = "Ba máy A, B, C sản xuất lần lượt %d%%, %d%%, %d%% sản phẩm của một xưởng, với tỉ lệ phế phẩm lần lượt %d%%, %d%%, %d%%. " % (sh + tuple(df))
        if k == 2:
            return M(q + "Lấy ngẫu nhiên một sản phẩm. Xác suất đó là phế phẩm là", dz(tot), [dz(x) for x in (sum(D), D[0] * R_sh[0], tot * 10, tot + Fr(1, 100)) if x < 1],
                     "P = %s = %s." % (" + ".join("%s · %s" % (dz(a), dz(b)) for a, b in zip(R_sh, D)), dz(tot)))
        i = ri(0, 2)
        post = R_sh[i] * D[i] / tot
        s_ = ("%.2f" % float(post)).replace(".", ",")
        return M(q + "Lấy được một phế phẩm. Xác suất phế phẩm đó do máy %s sản xuất (làm tròn đến hàng phần trăm) là" % "ABC"[i], s_,
                 [("%.2f" % float(x)).replace(".", ",") for x in (R_sh[i], D[i] / sum(D), R_sh[i] * D[i], 1 - post)],
                 "P(phế phẩm) = %s; P(%s | phế phẩm) = %s · %s : %s ≈ %s." % (dz(tot), "ABC"[i], dz(R_sh[i]), dz(D[i]), dz(tot), s_))
    pb = Fr(ri(2, 8), 10)
    pa_b, pa_nb = Fr(ri(5, 9), 10), Fr(ri(1, 4), 10)
    which = ri(0, 2)
    if which == 0:
        v, txt, e = (1 - pb) * pa_nb, "P(A ∩ B̄)", "P(A ∩ B̄) = P(B̄) · P(A | B̄) = %s · %s" % (dz(1 - pb), dz(pa_nb))
    elif which == 1:
        v, txt, e = pb * (1 - pa_b), "P(Ā ∩ B)", "P(Ā ∩ B) = P(B) · P(Ā | B) = %s · %s" % (dz(pb), dz(1 - pa_b))
    else:
        v, txt, e = pb * (1 - pa_b) + (1 - pb) * (1 - pa_nb), "P(Ā)", "P(Ā) = %s · %s + %s · %s" % (dz(pb), dz(1 - pa_b), dz(1 - pb), dz(1 - pa_nb))
    return M("Cho P(B) = %s, P(A | B) = %s, P(A | B̄) = %s. Tính %s." % (dz(pb), dz(pa_b), dz(pa_nb), txt), dz(v),
             [dz(x) for x in (pb * pa_b, (1 - pb) * pa_b, 1 - v, pa_nb, pb * pa_nb + Fr(1, 100))], e + " = %s." % dz(v))


def pct(f):
    return dz(f * 100)


def u13():
    return U("xac-suat-co-dieu-kien", "T",
             "Nhận biết xác suất có điều kiện; tính P(A | B) = P(AB)/P(B); công thức nhân xác suất; dùng sơ đồ hình cây, bảng thống kê hai chiều.",
             "Xác suất có điều kiện", "Xác suất có điều kiện",
             "Phiếu bài tập Toán 12: xác suất có điều kiện P(A | B), công thức nhân xác suất, lấy bi không hoàn lại, bảng số liệu hai chiều. 100 câu có đáp án.",
             "P(A | B) = P(AB) / P(B)", "Công thức nhân: P(AB) = P(B) · P(A | B).",
             ["P(A | B) là xác suất của A khi biết B đã xảy ra.",
              "P(A | B) = P(AB) / P(B) (P(B) &gt; 0).",
              "Thu hẹp không gian mẫu: chỉ xét các kết quả thuộc B."],
             [("P(B) = 0,5; P(AB) = 0,2", ["0,2 : 0,5."], "0,4."),
              ("5 đỏ, 3 xanh, lần 1 đỏ", ["Còn 4 đỏ trong 7 bi."], "4/7.")],
             [("Nhầm P(A | B) với P(AB)", "P(A | B) = P(AB) chia cho P(B)."),
              ("Chia cho tổng số ban đầu", "Biết B đã xảy ra thì chỉ xét trong B.")],
             [("P(A | B) và P(B | A) có bằng nhau không?", "Nói chung là khác nhau."),
              ("A, B độc lập thì P(A | B) bằng bao nhiêu?", "Bằng P(A).")],
             [S("Định nghĩa", (mkn(m_xs_dk, "xs_dk"), 20)),
              S("Thu hẹp không gian mẫu", (mkn(m_xs_dk, "xs_dk"), 20)),
              S("Không hoàn lại", (mkn(m_xs_dk, "xs_dk"), 20)),
              S("Luyện tập", (mkn(m_xs_dk, "xs_dk"), 20)),
              S("Luyện tập chung", (mkn(m_xs_dk, "xs_dk"), 20))])


def u14():
    return U("cong-thuc-xac-suat-toan-phan-va-bayes", "T",
             "Sử dụng công thức xác suất toàn phần và công thức Bayes để tính xác suất; dùng sơ đồ hình cây; giải bài toán thực tế (chất lượng sản phẩm, xét nghiệm y tế).",
             "Công thức xác suất toàn phần và công thức Bayes", "Xác suất toàn phần và Bayes",
             "Phiếu bài tập Toán 12: công thức xác suất toàn phần, công thức Bayes, sơ đồ hình cây, bài toán dây chuyền sản xuất, xét nghiệm y tế. 100 câu có đáp án.",
             "P(A) = P(B)P(A | B) + P(B̄)P(A | B̄)", "Bayes: P(B | A) = P(B)P(A | B) / P(A).",
             ["Chia trường hợp theo B và B̄ (vẽ sơ đồ hình cây).",
              "Xác suất toàn phần: P(A) = P(B)P(A | B) + P(B̄)P(A | B̄).",
              "Bayes: P(B | A) = P(B)P(A | B) / P(A)."],
             [("I: 60 %, đạt 90 %; II: 40 %, đạt 80 %", ["0,6 · 0,9 + 0,4 · 0,8."], "0,86."),
              ("Sản phẩm đạt do I", ["0,54 : 0,86."], "≈ 0,63.")],
             [("Cộng các tỉ lệ đạt chuẩn", "Phải nhân với tỉ lệ của mỗi trường hợp."),
              ("Nhầm P(B | A) với P(A | B)", "Bayes dùng để «đảo» điều kiện.")],
             [("Vì sao xét nghiệm dương tính chưa chắc là mắc bệnh?", "Khi bệnh hiếm, số người dương tính giả có thể nhiều hơn người bệnh thật."),
              ("Bayes dùng ở đâu?", "Lọc thư rác, chẩn đoán y tế, trí tuệ nhân tạo…")],
             [S("Xác suất toàn phần", (mkn(m_bayes, "bayes"), 10), (mkn(m_bayes2, "bayes2"), 10)),
              S("Công thức Bayes", (mkn(m_bayes, "bayes"), 10), (mkn(m_bayes2, "bayes2"), 10)),
              S("Sơ đồ hình cây", (mkn(m_bayes2, "bayes2"), 14), (mkn(m_bayes, "bayes"), 6)),
              S("Luyện tập", (mkn(m_bayes, "bayes"), 10), (mkn(m_bayes2, "bayes2"), 10)),
              S("Luyện tập chung", (mkn(m_bayes, "bayes"), 8), (mkn(m_bayes2, "bayes2"), 12))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
